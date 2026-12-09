---
title: "llama.cpp을 Strata로 바꿨을 때, 12GB 카드에서 무엇이 4배가 되는가"
excerpt: "같은 3080 Ti 12GB, 같은 Qwen4-35B-A3B, 같은 GSQ-RCO 양자. 엔진만 llama.cpp에서 Strata로 바꾸자 decode가 3~4배(최대 282.7 tok/s)로 올랐다는 커뮤니티 실측. expert 상주, prefetch, MTP 드래프트가 바꾸는 구조와 prefill 한계까지 공개 벤치마크로 정리합니다."
seo_title: "Strata vs llama.cpp: 12GB 카드 Qwen4-35B-A3B decode 2.3~4배 실측"
seo_description: "MoE 특화 로컬 추론 엔진 Strata가 llama.cpp 대비 decode 2.3~4배를 내는 구조. expert residency·prefetch·MTP 드래프트와 5090 공개 벤치마크(prefill 0.55배), 3080 Ti 튜닝 실측(66.3→239.85 tok/s)으로 검증했습니다."
date: 2026-12-09
last_modified_at: 2026-12-09
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "rocket"
tags:
  - strata
  - llama-cpp
  - qwen4
  - moe
  - local-inference
  - quantization
  - self-hosting
categories:
  - dev
permalink: /ko/dev/strata-qwen4-35b-a3b-12gb/
canonical_url: "https://thakicloud.com/tech-blog/ko/dev/strata-qwen4-35b-a3b-12gb/"
header:
  teaser: /assets/images/strata-qwen4-35b-a3b-12gb-hero.webp
---

중고 RTX 3080 Ti 12GB짜리 PC로 Qwen4-35B-A3B를 돌리던 개발자가 있었습니다. 같은 기기에, 같은 모델에, 같은 GSQ-RCO 양자 버전. 바꾼 것은 추론 엔진 하나. llama.cpp에서 Strata로. 답이 나오던 속도가 3~4배 빨라졌고, decode 최대치는 282.7 tok/s였습니다.

이 글은 소비자 GPU로 로컬 LLM을 돌리고 llama.cpp을 바꿀지 고르는 개발자, 그리고 온프레미스·엣지 서빙의 경제성을 따지는 인프라 엔지니어를 위한 글입니다. 결론을 먼저 둡니다. 엔진을 바꾼다고 모델이 빨라지는 것이 아니라, MoE expert가 어디에 사는가와 한 번에 몇 토큰을 검증하는지가 바뀝니다. decode는 3~4배 빨라지고, prefill은 0.55배가 됩니다. 둘 다 실측입니다.

트윗은 12월 8일, 로컬 LLM 커뮤니티의 @parkgo_dev가 올렸습니다. "추론 엔진을 llama.cpp에서 Strata로 바꾸니 로컬 Qwen4-35B-A3B가 완전히 이륙했다"는 내용입니다. RTX 3080 Ti 12GB + Ryzen 5 5600 + 16GB RAM의 오래된 기기에 그대로 같은 양자 버전이었고, decode가 282.7 tok/s까지 올랐습니다. 이 글은 그 수치 뒤의 구조를 따져 봅니다. Strata가 무엇이고, llama.cpp과 무엇이 다르고, 어디에서 이기고 어디에서 지는지를 공개된 벤치마크와 팩 문서를 기준으로 정리합니다.

![엔진 하나 바꿨을 때, 12GB 카드에서 무엇이 4배가 되는가](/assets/images/strata-qwen4-35b-a3b-12gb-fig-title.webp)
*같은 기기에 같은 모델을 넣었을 때, 엔진만 바꿨다는 것의 값. 282.7 tok/s는 decode 최대치입니다.*

## 쉽게 말하면

이 구조는 도서관입니다.

Qwen4-35B-A3B는 전체 서가가 10,240개인 도서관입니다. 전문 서적(expert)이 10,240권 있고, 정독자(토큰)마다 실제로 꺼내 읽는 것은 active 3B 규모뿐입니다. llama.cpp은 서가를 한 묶음으로 만들어서, 정독자마다 필요한 책을 그때그때 서가에서 찾습니다. Strata는 서점 구조를 바꿉니다. 자주 쓰는 책의 일부는 데스크 옆(VRAM)에 미리 놓아 두고, 0.16GiB짜리 대출 목록(prefetch 가이드)을 보고 다음에 쓸 책을 미리 가져옵니다. 그리고 필기병(MTP 드래프트)을 둬서, 다음 문장 몇 줄을 미리 써 놓으면 관장이(메인 모델) 한 번의 도장찍기로 그중 맞는 부분만 인정합니다.

책 한 권의 정밀도를 낮추는 양자화와는 다릅니다. 단순 반올림이 아니라 학습으로 정밀도를 낮추는 것도 다릅니다. 책은 그대로고, 책이 있는 곳과 꺼내는 절차, 인정하는 횟수가 바뀐 것입니다. 이 글에서는 expert를 "책", VRAM 상주를 "데스크 옆 책", MTP 드래프트를 "필기병의 초안"이라 부릅니다.

## 35B MoE를 400달러 카드에 올린 팩 구조

Strata는 MIT 라이선스의 C++/CUDA 로컬 추론 엔진입니다. 계정도 없이 Windows, Linux, Mac에서 돌아가며, 공식 모델 팩은 Hugging Face의 strata-engine 조직에서 배포됩니다. Qwen4-35B-A3B 팩은 세 단계입니다.

| 팩 | 추천 카드 | 크기 |
|---|---|---|
| Compact | 12GB | 11.49GB |
| Balanced | 24GB | 22.64GB |
| Ultra | 32GB | 28.08GB |

팩 하나만 내려받는 것이 아닙니다. 모델의 "lookup table"(PLE 테이블)이 추가로 필요하고, Q4 버전(11.52GB)은 카드에, Q8_0 버전(21.76GB)은 RAM에 둡니다. RAM이 넉넉한 기기는 VRAM을 전혀 쓰지 않는 더 정밀한 Q8 테이블로 expert를 조회합니다. MTP 드래프트 파일(0.38GB)이 optional로 있고, reasoning을 다시 점검하는 Loop 추가팩(0.15GB)과 Vision 팩(0.89GB)도 있습니다. 공식 문서의 표현을 그대로 쓰면, 6GB 그래픽카드나 16GB Mac에서 "시작"한다고 합니다.

정밀도의 핵심은 expert마다 bits를 다르게 배분한다는 것입니다. Compact 팩은 expert 평균 2.13bpw, Balanced는 4.85bpw, Ultra는 6.21bpw로, 원본 16bpw의 일부만 씁니다. 그리고 단순 반원이 아니라 양자화 인지 학습(QAT)으로 "trained, not only rounded"라는 표현을 씁니다. 팩 문서의 품질 실측(36개 프롬프트 × 160 토큰 = 5,760 토큰, BF16 대비)은 이렇습니다.

| 지표 | Ultra | Balanced | Compact |
|---|---|---|---|
| 다음 말 1위 일치율 | 97.6% | 96.8% | 89.3% |
| 상위 5위 일치율 | 100.0% | 99.98% | 99.51% |
| KL drift | 0.013 | 0.027 | 0.213 |

한 조건은 "one test set"이라는 팩 문서 자신의 고지입니다. 36개 프롬프트가 모든 작업에서 팩이 어떻게 움직이는지는 보여주지 못합니다.

GSQ-RCO 양자 자체는 이 글의 주인공이 아닙니다. 트윗에서 쓰인 그 양자가 어떤 기법인지, 3.25bpw에서 99.6%를 남기는 구조를 지난 12월 7일 [GSQ-RCO 포스트](https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/)에서 다뤘습니다. IST Austria의 DASLab(GPTQ를 만든 팀)이 공개한 저비트 압축 기법이고, Strata는 그 양자를 실행하는 엔진 중 하나입니다.

## 엔진이 바꾼 두 가지: expert의 거처와 검증 횟수

llama.cpp과의 차이가 숫자에서 나오는 곳은 MoE expert를 다루는 방식입니다. 3080 Ti 12GB 기준으로, 4-bit expert 전체(16.25GB)는 물리적으로 카드에 들어가지 않습니다. 커뮤니티 튜닝 레포의 실측을 보면 약 33%, 3,424개 슬롯만 VRAM에 상주하고 나머지는 RAM과 드라이브에 둡니다.

여기서 Strata 특유의 세 장치가 작동합니다.

1. **expert residency(상주 라우팅)**: `STRATA_ROUTE_RESIDENT` 계열 환경변수로 어떤 expert를 VRAM에 계속 두는지 정합니다. rank-0(가장 자주 불리는) expert가 빠지면 품질이 무너진다는 실측이 붙어 있습니다(아래 섹션).
2. **prefetch 가이드**: 0.16GiB짜리 지도가 "다음에 어떤 expert가 필요할 확률이 높은지"를 알려 줍니다. RAM이나 드라이브에서 기다리지 않고 미리 끌어옵니다.
3. **MTP 드래프트 검증**: 모델에 딸린 MTP 헤드가 다음 토큰 여러 개를 미리 쓰고, 메인 모델이 한 번의 forward로 그중 맞는 부분을 인정합니다. 96GB Blackwell 실측에서 MTP 수용률은 50~59%였고, 한 라운드당 2.56 토큰이 나왔습니다.

KV 메모리도 얇습니다. 토큰당 10,560바이트로, 32K 컨텍스트 채팅 기억이 약 0.32GiB에 그칩니다. 이것이 "12GB 카드에 512K까지"가 가능한 체력입니다.

![토큰 하나 생성까지, 두 엔진의 경로](/assets/images/strata-qwen4-35b-a3b-12gb-fig-arch.webp)
*llama.cpp은 단일 정밀도 전체 forward이고, Strata는 상주 expert + prefetch + MTP 드래프트 검증입니다.*

decode가 실제로 흐르는 경로는 이렇습니다.

```mermaid
flowchart TB
    P["프롬프트 토큰"] --> R["MoE 라우팅<br/>토큰마다 active 3B 규모의 expert만 선택"]
    R --> C{"expert가 VRAM에<br/>상주하고 있는가?"}
    C -->|"예, 약 33% 슬롯"| F["active expert 전산"]
    C -->|"아니면"| G["prefetch 가이드 0.16GiB<br/>RAM, 드라이브에서 미리 가져옴"]
    G --> F
    F --> M["MTP 드래프트<br/>다음 토큰 여러 개를 미리 생성"]
    M --> V["메인 모델이 한 번의 forward로 검증<br/>인정된 수만큼 출력"]
    V --> O["출력 토큰<br/>3080 Ti 282.7 tok/s 실측"]
```

여기서 "모델에 딸린" 표현은 오해의 여지가 있습니다. MTP 드래프트는 모델이 아니라 0.38GB짜리 별도 파일입니다. Qwen4-35B-A3B의 MTP 헤드를 담은 팩이 따로 내려오며, 안 쓰면 decode는 residency·prefetch 두 장치만으로 돌아갑니다.

## decode 2.3~2.5배, prefill 0.55배: 같은 5090에서 둘 다 실측

![카드 두 대의 입출력](/assets/images/strata-qwen4-35b-a3b-12gb-fig-io.webp)
*같은 모델에 엔진만 바꿨을 때의 값. 12GB에서는 decode가 3~4배, 5090에서는 prefill이 0.55배라는 대목이 한눈에 보입니다.*

트윗의 3080 Ti 수치만으로는 "엔진이 잘한다"와 "조건이 잘 맞다"를 분리가 안 됩니다. 같은 기기에 두 엔진을 놓고 prefill·decode를 따로 잰 공개 벤치가 있습니다. RTX 5090 32GB, Qwen4-35B-A3B, llama.cpp b12977(UD-Q4_K_XL) 대 Strata 0.2.26(Ultra 팩 + Q8_0 테이블).

| 구분 | llama.cpp | Strata | 배율 |
|---|---|---|---|
| prefill · 44K | 3,520 tok/s | 약 3,120 tok/s | 0.89× |
| prefill · 176K | 3,488 tok/s | 약 1,920 tok/s | 0.55× |
| decode · 44K | 62.8 tok/s | 약 157 tok/s | 2.5× |
| decode · 176K | 57.7 tok/s | 약 133 tok/s | 2.3× |

![RTX 5090 32GB, decode 대결](/assets/images/strata-qwen4-35b-a3b-12gb-fig-bars.webp)
*decode만 본 대결. 컨텍스트가 길수록 배율이 2.5×에서 2.3×로 조금 낮아집니다.*

조건 한 가지를 짚고 넘어가야 합니다. 양자가 서로 달라서, 벤치 저자도 "엔진 경험 비교"이지 "양자 대결"이 아니라고 읽으라고 했습니다. 모델이 같고 기기가 같은 것만 사실입니다.

전체 응답 시간(end-to-end)으로는 그림이 반전됩니다. 44K 프롬프트 + 256 토큰 출력에서 llama.cpp 17.2초, Strata 16.0초로 근소하게 Strata 우세. 176K + 256에서는 55.0초 대 94초로 llama.cpp이 압승입니다. prefill이 0.55배인 대가를 그대로 치르는 장면입니다.

<figure class="fig-video"><video src="/assets/images/strata-qwen4-35b-a3b-12gb-fig-race.mp4" poster="/assets/images/strata-qwen4-35b-a3b-12gb-fig-race.webp" autoplay muted loop playsinline preload="metadata" aria-label="llama.cpp는 prefill에서 1.8배 빠르지만, decode가 긴 응답 생성의 본체인 코딩 에이전트 루프에서는 Strata가 2.3배입니다."></video><figcaption>llama.cpp는 prefill에서 1.8배 빠르지만, decode가 긴 응답 생성의 본체인 코딩 에이전트 루프에서는 Strata가 2.3배입니다.</figcaption></figure>

코딩 에이전트 루프는 어느 쪽에 가까운가. 질문은 짧고 답이 긴 구조라면 decode입니다. diff 리뷰, 버그 수정, 테스트 작성은 모두 "짧은 프롬프트 + 긴 출력"이고, 이 구간은 Strata가 2.3~2.5배를 이깁니다. 반대로 거대한 코드베이스를 한 번에 read-in 하고 짧은 판단만 필요한 구조라면 prefill이 병목이라 llama.cpp이 유리합니다.

## 600 tok/s는 환상이다

"엔진 바꾸면 4배"의 뒤에 더 중요한 실측이 있습니다. 3080 Ti 12GB에서 Strata를 튜닝한 커뮤니티 레포(xinhi6716)의 결과입니다. UD-IQ4_XS 양자 기준, 기본 설정 baseline은 66.3 tok/s였습니다. expert residency 설정(`RANKS=2-7`)과 MTP 드래프트 정리를 거치자 512K 컨텍스트에서 196.95 tok/s, 64K에서 239.85 tok/s까지 올랐습니다. baseline의 3.62배.

같은 레포의 "toy" 설정이 주는 교훈이 큽니다. expert를 67%나 evict 하면서까지 스펙을 올리면, 수치상 627.7~684.6 tok/s가 나옵니다. MTP 수용률도 97~99%로 아름답습니다. 그런데 uniq4(반복 다양도)가 0.02~0.23으로 무너지고, 실제 JSON 추출과 버그 리뷰, `ast.parse` 검증은 전부 실패합니다. expert를 빼면 모델이 반복 루프에 들어가는데, MTP는 그 반복을 "정확한 예측"으로 인정해 수용률이 오히려 부풀려진다고 레포가 설명합니다.

speed의 본질은 엔진이 아니라 "어디까지 expert를 놓아 둘 수 있는가"의 라인을 그리는 것입니다. 같은 레포의 결론은 rank-0 expert를 정확히 VRAM에 두는 것이 일관된 코드 생성의 바닥선(약 225~240 tok/s)이라고 합니다. 96GB Blackwell에서는 MTP 드래프트 꼬리 제거(`MTP_DROP_TAIL`) 하나만으로 385.56 → 405.52 tok/s, 수용률 +9.2pp가 나왔습니다.

## ThakiCloud 관점: 데스크 끝과 데이터센터 끝

Metis가 서빙하는 모델 종류가 소비자 카드에도 들어온다는 뜻입니다. Qwen4-35B-A3B는 ThakiCloud의 데이터센터 GPU에서도 서빙되는 MoE 모델이고, 이번 실측은 같은 모델이 12GB 카드에서 코딩 에이전트 루프에 쓸 만한 decode 속도(225~282 tok/s)를 낸다는 것을 보여 줍니다. 온프레미스·self-hosting 스펙트럼의 한쪽 끝이 datacenter이고, 다른 끝이 이 3080 Ti입니다. 모델은 그 사이에서 같은 것이고, 바뀌는 것은 expert가 사는 구조일 뿐입니다.

Paxis의 관점에서는 더 직접적입니다. 커뮤니티 튜닝 레포는 Strata 위에 zero-dependency MCP 서브에이전트 서버를 함께 올렸습니다. 로컬 12GB 카드에서 코딩 에이전트가 MTP 드래프트로 다음 토큰을 한 번에 여러 개 인정받는 구조는, 에이전트 루프의 한 스텝 비용을 "API 호출 단위"에서 "자기 카드의 전기료 단위"로 바꿉니다. 282.7 tok/s의 decode에서 짧은 프롬프트 + 긴 출력이 반복되는 agent loop는 시간당 백만 토큰 가까운 처리량을 뽑아도, 하드웨어 비용은 이미 상환된 중고 카드 하나입니다. Paxis의 샌드박스·스킬 실행 경로에 로컬 엔진이 붙으면, 에이전트의 실행 경제성은 GPU 수가가 아니라 서빙 구조의 문제가 됩니다.

한 줄로 좁히면, 저비용 서빙이 에이전트 경제성을 만들고, 그 경계가 데이터센터 한쪽 끝에서 소비자 카드 한쪽 끝으로 넓어지고 있다는 것입니다.

## 쓰기 전에 알아둘 세 가지

1. **prefill은 여전히 llama.cpp 편입니다.** 176K 컨텍스트에서 0.55배, end-to-end로는 94초 대 55초. 긴 문서를 한 번에 넣고 짧게 답하는 워크로드라면 엔진 교체 효과가 음수입니다.
2. **수치는 조건이 달라 비교의 성격이 다릅니다.** 트윗의 282.7 tok/s는 GSQ-RCO 양자, 5090 벤치는 Ultra 팩, 3080 Ti 튜닝은 UD-IQ4_XS. "Strata는 항상 4배"가 아니라, MoE expert를 얇게 놓고 MTP 드래프트를 쓰는 구조에서 2.3~4배입니다.
3. **생태계가 아직 젊습니다.** 엔진 버전은 0.2.26~0.2.27 구간이고, `STRATA_*` 환경변수(residency rank, MTP drop-tail)가 릴리스마다 바뀝니다. M5 Max에서는 Loop 추가팩이 약 1/3을 늦추는 실측도 있습니다. 12GB 카드는 expert의 33%만 상주하는 구조라, 16GB RAM 기기의 swap 체력이 decode 속도의 숨은 변수입니다.

라이선스는 걱정 없이 쓸 수 있습니다. 엔진은 MIT, 모델은 Apache 2.0, 팩은 계정 없이 내려받습니다.

## 끝으로

llama.cpp을 Strata로 바꾼 개발자의 3080 Ti에서 decode는 60~70 tok/s 구간에서 282.7 tok/s까지 올랐습니다. 그 값을 만드는 것은 모델이 아니라 expert의 거처(33% 상주 + 0.16GiB prefetch)와 검증의 묶음(MTP 드래프트)입니다. 그리고 decode 2.3배의 반대편에는 prefill 0.55배가 있습니다.

오늘 할 수 있는 첫 실험은 작습니다. 12~16GB 카드가 있는 PC에서 Strata를 깔고(`strata launch`), Compact 팩과 MTP 드래프트 파일을 내려받은 뒤, 지금 llama.cpp에서 돌리던 모델과 같은 프롬프트 세트로 decode만 재보세요. 두 수치가 2배 안팎으로 벌어진다면, 그 격차는 엔진이 아니라 expert가 사는 구조에서 온 것입니다.

- 모델 팩: [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- 엔진: [Niko1221/Strata](https://github.com/Niko1221/Strata)
- 5090 벤치마크: [mykolaaleksandrov.dev](https://www.mykolaaleksandrov.dev/posts/2026/12/strata-vs-llamacpp-qwen4/)
- 3080 Ti 튜닝: [xinhi6716/strata-qwen4-12gb-tuning](https://github.com/xinhi6716/strata-qwen4-12gb-tuning)
- GSQ-RCO 원본: [arXiv 2604.18556](https://arxiv.org/abs/2604.18556) · [IST-DASLab/GSQ](https://github.com/IST-DASLab/GSQ)
