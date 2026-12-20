---
title: "주권형 멀티테넌트 AI의 증명된 기밀 추론"
excerpt: "온프렘 AI 플랫폼을 쓰는 병원이나 은행, 정부기관은 데이터가 엔클레이브 밖으로 새지 않았다는 것과 서빙된 모델 가중치가 감사받은 그 파일이 맞다는 것, 이 두 가지를 규제기관에게 증명해야 합니다. GPU 기밀 컴퓨팅의 원격 증명과 모델 프로버넌스는 지금까지 따로 발전해 온 두 기술입니다. ThakiCloud AI Research가 이 둘을 요청 단위로 암호학적으로 묶어 Kubernetes 스케줄러 admission 단계에서 강제하는 프로토콜 ACI(Attested Confidential Inference)를 제안합니다."
seo_title: "주권형 멀티테넌트 AI의 증명된 기밀 추론"
seo_description: "ThakiCloud AI Research가 발표한 Attested Confidential Inference(ACI) 논문을 소개합니다. GPU TEE 원격 증명과 서명된 모델 프로버넌스 레코드를 요청 단위로 암호학적으로 결합하고 Kueue admission 게이트에서 강제해, 주권형 온프렘 AI 플랫폼이 규제기관에게 데이터 기밀성과 모델 무결성을 동시에 증명할 수 있게 하는 설계와 위협 모델, 오버헤드 분석을 다룹니다."
date: 2026-07-08
last_modified_at: 2026-07-08
tags:
  - research
  - confidential-computing
  - gpu-tee
  - remote-attestation
  - model-provenance
  - multi-tenant-isolation
  - sovereign-ai
  - kubernetes-inference
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "flask"
categories:
  - research
canonical_url: "https://thakicloud.com/tech-blog/ko/research/attested-confidential-sovereign-inference/"
audiobook: /assets/audio/posts/attested-confidential-sovereign-inference/audiobook-ko.mp3
audiobook_note: "AI 로컬 합성 오디오북 (Qwen3-TTS)"
---

## 이 글을 누가 읽으면 좋은가

이 글은 온프렘 또는 에어갭 환경에서 LLM 추론 서비스를 운영하거나, 병원·은행·정부기관처럼 데이터를 외부로 내보낼 수 없는 규제 산업 고객을 위한 AI 플랫폼을 설계하는 엔지니어를 위해 씁니다. GPU 기밀 컴퓨팅(confidential computing)과 원격 증명(remote attestation)이 무엇을 보장하고 무엇을 보장하지 않는지, 그리고 그 보장을 "어떤 모델 가중치가 실제로 서빙되었는가"라는 질문과 어떻게 연결해야 규제기관이 납득할 증거가 되는지를 다룹니다. Kubernetes와 Kueue 위에서 멀티테넌트 GPU 클러스터를 운영하는 조직이라면 특히 관련이 깊습니다.

## 문제의식: "우리를 믿어달라"는 규제기관에게 통하지 않는다

병원이나 정부기관, 은행이 자체 서버에 LLM을 올리려는 이유는 단순합니다. 데이터를 외부로 내보내지 않기 위해서입니다. 그런데 온프렘 배포의 진짜 목적은 제3자를 배제하는 데서 그치지 않습니다. 갈수록 요구되는 것은 플랫폼을 운영하는 회사 자신조차 테넌트의 데이터를 들여다보지 못하고, 몰래 모델을 바꿔치기하지 못한다는 보장입니다. 문제는 플랫폼 운영자가 클러스터의 root 권한을 쥐고 스케줄러를 통제하며 모델 이미지를 직접 배포한다는 사실입니다. 규제받는 워크로드 앞에서 "저희를 믿어주세요"는 컴플라이언스 근거가 될 수 없습니다. 규제기관이 원하는 것은 약속이 아니라 증명입니다.

구체적으로 주권형 플랫폼은 어떤 추론 요청에 대해서든 사후에, 그리고 운영자를 신뢰하지 않는 제3자에게 두 가지를 증명할 수 있어야 합니다. 첫째는 데이터 기밀성 주장으로, 테넌트의 입력값과 모델 활성화값, 출력값이 GPU 기밀 컴퓨팅 엔클레이브 밖으로 평문 상태로 나간 적이 없다는 것입니다. 호기심 많은 운영자든 같은 클러스터를 쓰는 다른 테넌트든 네트워크 공격자든 이 값을 들여다볼 수 없어야 합니다. 둘째는 모델 프로버넌스 주장으로, 출력을 만들어낸 가중치가 조직의 감사·릴리스 게이트를 통과한 바로 그 아티팩트였다는 것이며, 백도어가 심어졌거나 몰래 파인튜닝되었거나 다른 버전으로 치환된 것이 아니라는 뜻입니다.

이 두 문제는 각각 튼튼한 선행 연구를 갖고 있지만 서로 따로 발전해 왔습니다. NVIDIA Hopper와 Blackwell 세대의 GPU TEE는 하드웨어 신뢰 루트와 원격 증명을 제공해 첫 번째 주장을 뒷받침할 수 있고, 모델 프로버넌스와 공급망 증명에 관한 연구는 학습·릴리스 주장을 모델 아티팩트에 묶어 두 번째 주장을 뒷받침할 수 있습니다. 상용 TEE 위에서 기밀 LLM 서빙을 구현한 시스템도 이미 존재합니다. 그러나 우리가 아는 한 어떤 시스템도 증명 근거 체인을 서명된 모델 프로버넌스 레코드에 암호학적으로 묶어 멀티테넌트 GPU 스케줄러 내부에서 강제하지는 않습니다. 원격 증명은 계산이 어디서 일어났는지를 말해주고, 프로버넌스는 어떤 코드와 가중치가 릴리스되었는지를 말해주지만, 어느 쪽도 "이 요청에 대해 감사받은 그 가중치가 증명된 그 엔클레이브 안에서 돌았다"는 것을 규제기관에게 말해주지 못합니다. 바로 이 이음매가 비어 있습니다.

![attested-confidential-sovereign-inference 슬라이드 1](/assets/images/attested-confidential-sovereign-inference-slide-01.webp)

## 핵심 기여: 증명과 프로버넌스를 요청 단위로 묶는 ACI 프로토콜

ThakiCloud AI Research가 제안하는 **ACI(Attested Confidential Inference)**는 RATS 스타일의 원격 증명 근거를 서명된 모델 프로버넌스 레코드에 묶고, 그 결합을 Kubernetes job admission 경계에서 강제하는 프로토콜입니다. 핵심 아이디어는 다섯 개의 논리적 컴포넌트로 나뉩니다. 먼저 **프로버넌스 등록기(Provenance Registrar)**는 릴리스 시점에 감사받은 가중치의 다이제스트와 학습 계보, 빌드 환경, 스캔 결과 같은 릴리스 주장을 서명해 프로버넌스 레코드 $P$를 만듭니다. 다음으로 **증명 브로커(Attestation Broker)**는 RATS Verifier 역할을 맡습니다. 매 요청마다 신선한 nonce를 발급하고 GPU/CPU TEE로부터 증거를 받아 검증한 뒤, 엔클레이브 측정값을 담은 증명 결과 $A$를 만듭니다.

이 둘이 만나는 지점이 논문의 핵심 객체인 **바인딩 원장(Binding Ledger)**입니다. $A$의 해시와 $P$의 해시, 테넌트 식별자, 요청 ID를 함께 서명해 결합 레코드 $B$를 만들고 append-only 원장에 기록합니다. 이 결합이 곧 "증명된 그 엔클레이브 안에서 감사받은 그 가중치가 서빙되었다"는 단일 서명 증거입니다. 이 검증은 **Kueue admission 게이트**에서 GPU job을 실제로 스케줄링하기 전에 강제되어, 유효한 결합이 없으면 테넌트 신원과 매칭되는 GPU job이 admit되지 않습니다. 마지막으로 규제기관이 요청 ID만으로 $\{A, P, B\}$ 전체를 조회하고 서명과 엔클레이브 측정값을 운영자와 독립적으로 재검증할 수 있는 읽기 전용 **규제기관 검증 API**가 놓입니다.

![ACI 프로토콜 시퀀스 흐름]({{ '/assets/images/posts/research/attested-confidential-sovereign-inference/aci-protocol-flow.webp' | relative_url }})
*ACI의 요청 단위 결합 과정을 개념적으로 나타낸 그림입니다. 증명 결과 $A$와 프로버넌스가 검증된 가중치 다이제스트 $P$가 Kueue admission 게이트에서 만나 서명된 결합 $B$를 만듭니다. 실측 하드웨어가 아닌 프로토콜 설계를 시각화한 예시입니다.*

여기서 짚어야 할 정직한 지점이 있습니다. 실행 중인 다이제스트를 서명된 참조값과 비교하는 것 자체는 새로운 암호학적 기법이 아닙니다. measured boot나 DICE, TPM quote-vs-golden-value 같은 이미 확립된 measured-launch 패턴과 같은 종류이고, 서명된 릴리스 주장을 아티팩트에 묶는 일도 선행 연구가 이미 하고 있습니다. 이 논문이 정직하게 방어할 수 있는 기여는 새로운 암호 기법이 아니라 **합성(composition)**입니다. GPU TEE 원격 증명을 서명된 모델 프로버넌스 검증과 결합해, 멀티테넌트 Kubernetes+Kueue 시스템 안에서 스케줄러 admission 시점에 강제되는 요청 단위·규제기관 검증 가능 게이트로 만든 것은 우리가 아는 한 이 작업이 처음입니다.

논문은 취약점 하나를 숨기지 않고 정면으로 다룹니다. 증거가 생성되는 시점(3단계)과 가중치가 로드되어 실제로 요청이 서빙되는 시점(4~6단계) 사이에는 없앨 수 없는 TOCTOU(time-of-check-to-time-of-use) 간극이 존재합니다. 논문은 로드와 다이제스트 검사를 증명 이후로 순서화하고 둘을 하나의 결합 $B$에 함께 묶어 이 창을 좁히지만 완전히 없애지는 못한다고 명시합니다. 이 게이트가 root 권한을 쥔 운영자 자체를 막을 수는 없다는 점도 정직하게 인정합니다. 운영자가 게이트를 우회해 그림자 요청을 처리하면 유효한 결합 $B$가 생성되지 않고, 그 결과 원장에 기록이 남지 않는다는 사실 자체가 규제기관이 이후 청구 로그나 API 게이트웨이 요청 수와 원장을 대조해 발견할 수 있는 증거가 됩니다. 즉 이 게이트는 악의적 운영자를 사전에 막는 예방(prevention)이 아니라, 우회 시 검증 가능한 공백을 남기는 탐지(detection) 메커니즘으로 설계되었습니다.

![attested-confidential-sovereign-inference 슬라이드 2](/assets/images/attested-confidential-sovereign-inference-slide-02.webp)

## 오버헤드는 얼마나 되나: 실제 H200 클러스터에서 측정한 소프트웨어 비용

이 논문에서 가장 정직했던 지점은 원래 성능 주장이었습니다. 저자들은 GPU TEE(CC 모드)가 켜진 하드웨어에 접근할 수 없었기 때문에 전체 지연 시간을 $L_{\text{ACI}} = L_{\text{base}} + L_{\text{TEE}} + L_{\text{att}}/N + L_{\text{ledger}}$라는 가산 모델로 분해하고, 각 항목의 값을 오직 인용된 선행 연구 범위로만 채웠습니다. 이후 ThakiCloud의 실제 데모 클러스터 tkai-prod-compute-h200에서 이 모델을 다시 들여다봤습니다. 이 클러스터는 NVIDIA H200-NVL 4장(Hopper, 드라이버 580.65.06, CUDA 13.0)과 AMD EPYC 9335 32코어 CPU를 갖추고 있지만, `nvidia-smi conf-compute -f`로 확인한 CC 상태는 OFF이고 SEV나 TDX 기반 기밀 VM도 구성돼 있지 않습니다. 즉 $L_{\text{TEE}}$, 다시 말해 GPU 기밀 컴퓨팅 자체의 처리량 페널티는 이 클러스터에서 여전히 측정할 수 없습니다. 하지만 ACI가 새로 추가하는 소프트웨어 경로, 즉 서명 원장 append와 프로버넌스 검증과 attestation 흐름은 CC 모드 여부와 무관하게 실제 vLLM 서빙 파이프라인 위에서 측정할 수 있었습니다.

베이스라인부터 실측했습니다. 같은 H200 클러스터에서 vLLM으로 Qwen3.6-35B-A3B를 서빙했을 때 요청당 종단 지연 시간($L_{\text{base}}$)은 평균 4286ms, 처리량은 평균 초당 29.9토큰이었습니다.

![Measured ACI software overhead]({{ '/assets/images/posts/research/attested-confidential-sovereign-inference/fig-measured-overhead.webp' | relative_url }})
*H200 vLLM 베이스라인(약 4286ms/요청) 대비 ACI 소프트웨어 바인딩 경로가 추가하는 오버헤드를 실측한 결과입니다. 서명 원장 append, 프로버넌스 검증, 소프트웨어 attestation 흐름을 모두 더해도 요청당 약 0.01ms로, 베이스라인의 0.0002% 수준입니다.*

이 베이스라인 위에 ACI가 얹는 항목들을 각각 측정했습니다. 서명 원장에 결합 레코드 $B$를 append하는 비용($L_{\text{ledger}}$)은 3000회 반복 측정에서 평균 0.0037ms였고, 이 가운데 서명 자체에 드는 비용은 0.0014ms였습니다. 프로버넌스 쪽은 두 단계로 나뉩니다. 512MB 샤드 전체의 SHA-256 다이제스트를 계산하는 작업은 2.15GB/s의 처리량이 나왔는데, 이는 모델이 로드될 때 한 번만 수행하고 모델 수명 전체에 걸쳐 상각되는 비용입니다. 반면 요청마다 실제로 검증하는 비용은 2만 회 측정에서 평균 0.00014ms에 불과했습니다. 마지막으로 소프트웨어 attestation 핸드셰이크 흐름 전체는 요청당 평균 0.0062ms였지만, 같은 증명 세션으로 128개 요청을 처리하도록 상각하면 요청당 약 0.00005ms까지 떨어졌습니다.

![Attestation amortization]({{ '/assets/images/posts/research/attested-confidential-sovereign-inference/fig-att-amortization.webp' | relative_url }})
*증명 세션을 상각하는 요청 수 $N$이 늘어날수록 요청당 attestation 비용이 어떻게 줄어드는지 보여줍니다. $N$=1일 때 0.0062ms였던 비용이 $N$=128에서는 0.00005ms로, $N$=512에서는 0.000012ms까지 떨어집니다.*

이 항목들을 합치면 결론은 명확합니다. ACI의 소프트웨어 바인딩 경로 전체, 즉 서명 원장 append와 요청당 프로버넌스 검증과 소프트웨어 attestation 흐름을 모두 더해도 요청당 약 0.01ms가 추가될 뿐이며, 이는 4286ms 베이스라인의 0.0002% 수준으로 0.001%에도 미치지 못합니다. 실무적으로는 사실상 무시해도 되는 비용입니다.

![Cost split]({{ '/assets/images/posts/research/attested-confidential-sovereign-inference/fig-cost-split.webp' | relative_url }})
*요청당 약 0.01ms인 ACI 소프트웨어 오버헤드가 원장 append, 프로버넌스 검증, attestation 흐름 세 항목으로 어떻게 나뉘는지를 보여줍니다. 512MB 샤드 다이제스트 계산은 모델 수명에 걸쳐 상각되는 일회성 비용이라 이 분해에서는 제외했습니다.*

물론 이 측정이 전체 그림을 다 채우지는 못합니다. GPU 기밀 컴퓨팅 자체의 처리량 페널티($L_{\text{TEE}}$)는 이 클러스터에서 CC 모드가 꺼져 있어 여전히 측정하지 못했고, 선행 연구가 보고한 4~8% 범위(chrapek2025confidential, zhu2024hopperbenchmark)를 인용값으로만 남겨둡니다. 하드웨어 증명 근거 생성 자체도 CC 모드 Hopper/Blackwell 환경이 있어야 측정할 수 있어 아직 실측하지 못했습니다. 다시 말해 이번 실측으로 좁혀진 것은 ACI가 새로 추가하는 소프트웨어 비용이고, 남은 미지수는 GPU TEE 하드웨어 자체의 비용 하나로 줄었습니다.

논문은 다섯 가지 요구사항(증명 신선도, 프로버넌스 결합, 부인 방지, 스케줄러 수준 격리, 수용 가능한 오버헤드)에 대해 세 종류의 공격자(호기심 많은 운영자, 악의적 공동 테넌트, 네트워크 공격자)를 각각 대입해 논증합니다.

![보안 요구사항 대 공격자 매트릭스]({{ '/assets/images/posts/research/attested-confidential-sovereign-inference/req-adversary-matrix.webp' | relative_url }})
*다섯 가지 ACI 요구사항이 각각 어떤 공격자 유형에 대응하는지 정리한 매트릭스입니다. 스케줄러 격리 요구사항(R4)은 공동 테넌트와 운영자 두 유형 모두를 커버합니다. 실측이 아닌 위협 모델 분석 결과입니다.*

## 운영자를 믿는 대신 증거로 넘기는 방법

멀티테넌트 격리를 이미 굴리고 있는 조직이라면 새로운 격리 장치를 깔 필요가 없습니다. Keycloak 기반 테넌트 신원, Kueue GPU admission, ArgoCD GitOps 릴리스는 이미 격리 메커니즘으로 작동합니다. ACI는 그 위에 암호학적 결합 하나만 얹어, 지금 갖고 있는 멀티테넌트 격리를 규제기관이 검증 가능한 증거로 바꿉니다. 국내 공공·금융 부문이 요구하는 망분리·감사 가능성 요건과 2026년 하반기 보안·셀프호스팅 방향이 만나는 지점입니다.

이 결합의 가치는 신뢰 장벽을 낮춘다는 데 있습니다. 병원이나 정부기관, 금융권처럼 프라이버시가 절대적인 조직이 "플랫폼 운영자를 신뢰해야만" LLM을 쓸 수 있다면 채택은 늦어질 수밖에 없습니다. 증명이 운영자의 정직함에 의존하지 않고 성립한다는 사실은 그 장벽을 실질적으로 낮춥니다.

![attested-confidential-sovereign-inference 슬라이드 3](/assets/images/attested-confidential-sovereign-inference-slide-03.webp)

## 한계: 이 논문이 스스로 인정하는 것들
![attested-confidential-sovereign-inference 슬라이드 4](/assets/images/attested-confidential-sovereign-inference-slide-04.webp)

이 논문은 어디까지 측정했고 어디부터는 여전히 인용인지를 감추지 않습니다. ACI가 새로 추가하는 소프트웨어 바인딩 경로, 즉 서명 원장 append와 요청당 프로버넌스 검증과 소프트웨어 attestation 흐름은 실제 H200 클러스터(tkai-prod-compute-h200)에서 측정했고, 요청당 약 0.01ms로 베이스라인 대비 무시할 수준임을 확인했습니다. 다만 이 클러스터는 CC 모드가 꺼져 있어 GPU 기밀 컴퓨팅 자체의 처리량 페널티($L_{\text{TEE}}$)와 하드웨어 증명 근거 생성만큼은 여전히 측정하지 못했습니다. Hopper/Blackwell CC 모드 위에서 이 두 항목을 직접 측정하는 일이 이후 과제로 남아 있으며, 이는 지금 가진 클러스터에서 CC 모드를 켤 수 없기 때문이라고 명시합니다.

그 외에도 논문은 몇 가지 미해결 지점을 스스로 짚습니다. 여러 클러스터에 걸친 배포(MultiKueue)에서 단일 클러스터의 바인딩 원장만으로는 일관된 크로스 클러스터 감사 뷰를 만들 수 없다는 점, 증명 핸드셰이크를 여러 요청에 걸쳐 상각하는 정책이 엔클레이브를 세션 중간에 폐기해야 하는 상황(취약점 공개 등)과 상충한다는 점, 그리고 RAG 배포에서는 기밀성 주장이 모델 가중치뿐 아니라 검색 시점의 컨텍스트로도 확장되어야 한다는 점입니다. 또한 ACI는 서빙된 가중치가 서명된 프로버넌스 레코드와 일치함을 증명할 뿐, 그 프로버넌스 레코드 자체가 신뢰할 만한 모델을 기술하는지, 또는 릴리스 서명 키의 보관이 안전한지는 별개의 공급망 문제로 남겨둡니다.

논문에 관한 더 자세한 내용은 [HuggingFace 데이터셋 페이지](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-07-08-attested-confidential-sovereign-inference)에서 확인하실 수 있습니다.
