---
title: "35B MoE가 24GB GPU에 들어가는 법"
seo_title: "Qwen4-35B-A3B Ora GGUF 양자화: 3.5bpw에서 99.7% 복구와 실제 기억장소 분리"
seo_description: "Ora Computing의 3단계 레시피(Allocation + PTQ + Scale tuning)가 Qwen4-35B-A3B를 3.5bpw GGUF로 압축해 99.7%를 남겼습니다. 광고된 15.5GB는 weights 파일뿐이고, n-그램 테이블을 시스템 RAM으로 내린 기억장소 분리, GSQ-RCO 대비 동일 크기 우위, MTP 18~36% 가속과 다키클라우드 서빙 계층 시사점까지 모델카드 공개 수치로 정리합니다."
excerpt: "3.5bpw에서 정확도 99.7%, 2.6bpw에서 97.9%. 그런데 '15.5GB'는 weights 파일 크기뿐입니다. 그 기가바이트가 런타임에 어디에 앉는지가 24GB·16GB GPU의 성패를 가릅니다."
date: 2026-12-10
lang: ko
tags:
  - qwen4
  - quantization
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - mtp
  - self-hosting
categories: [llmops]
permalink: /ko/llmops/qwen4-35b-a3b-ora-gguf-quant/
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-ora-gguf-quant/"
header:
  teaser: /assets/images/qwen4-35b-a3b-ora-gguf-quant-hero.webp
audiobook: "https://drive.google.com/file/d/1vtz5ZLHG_2Yw6DjVV51BQ8RlPG_Q42BT/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

자기 GPU로 35B MoE(전문가 혼합) 모델을 서빙하는 인프라·ML 엔지니어라면 이번 주에 두 질문을 마주합니다. Qwen4-35B-A3B라는 MoE를 어디까지 양자화해도 품질이 안 무너지는가, 그리고 발표 헤드라인의 "15.5GB"가 정확히 무엇을 가리키는가. BF16으로는 코어 가중치만 71.79GB라 24GB 카드 한 장에 안 들어가고, 표준 오프더셀프 GGUF 양자화로는 같은 크기에서 품질을 얼마나 남기고 누가 이기나를 직접 대조해야 했습니다.

Ora Computing이 이 모델의 3단계 양자화 레시피를 공개했고, 수치는 탄탄합니다. 3.5bpw에서 원본 모델의 5개 벤치마크 정확도를 99.7% 유지하고, 2.6bpw에서 97.9%를 유지합니다. 핵심 결론은 한 문장입니다. 광고된 "15.5GB·11.9GB"는 weights 파일 크기뿐이고, "24GB GPU·16GB GPU에 들어간다"는 말은 그 기가바이트가 런타임에 GPU가 아니라 시스템 RAM으로 일부 빠진다는 전제에서야 성립합니다.

이 글은 Ora의 양자화를 모델카드 공개 수치로 뜯어 읽습니다. 크기의 실제 의미, 지난주에 다룬 GSQ-RCO보다 왜 같은 크기에서 더 잘 맞는 3단계 레시피, 99.7%가 특히 어디서 나오는가, MTP를 켜면 몇 퍼센트나 붙는지, 그리고 다키클라우드의 서빙 계층에는 어디에 들어가는지. 베이스 모델의 아키텍처와 H200 서빙 수치는 [Qwen4 오픈소스 라인, 35B-A3B로 왔다](/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/)에서 다뤘고, 이 글은 양자화 경로만 따릅니다.

![35B MoE가 24GB GPU에 들어가는 법. Ora Computing의 3단계 레시피가 Qwen4-35B-A3B를 3.5bpw GGUF로 압축했고, 5개 벤치 정확도는 99.7%를 유지합니다.](/assets/images/qwen4-35b-a3b-ora-gguf-quant-fig-title.webp)
*35B MoE가 24GB GPU에 들어가는 법. Ora Computing의 3단계 레시피가 Qwen4-35B-A3B를 3.5bpw GGUF로 압축했고, 5개 벤치 정확도는 99.7%를 유지합니다.*

## Qwen4는 n-그램 테이블을 함께 짊어지는 35B MoE

Qwen4-35B-A3B는 총 35B, 토큰당 활성 3B의 MoE입니다. 그런데 이 모델을 이해하려면 함께 짊어지는 n-그램 룩업 테이블인 Engram을 봐야 합니다. 테이블에는 N-그램 패턴마다 미리 학습된 임베딩 벡터가 들어 있고, 모델은 그 패턴을 만났을 때 행렬곱을 하지 않고 룩업으로만 임베딩을 가져옵니다. 계산량은 극히 작지만 용량은 큽니다. IQ4_NL 형태로는 11.5GB, 20B급 용량입니다.

이 구조가 "VRAM이 얼마 필요한가"라는 질문을 바꿉니다. 모델의 기억이 "GPU에 통째로 올려야 하는 가중치 한 덩어리"가 아니라, "계산 가중치(GPU 필수)"와 "룩업 테이블(시스템 RAM으로 넘길 수 있는 것)"으로 분리됩니다. 2.6bpw·3.5bpw 두 빌드에서 이 테이블은 같은 파일을 공유하고, Unsloth의 GGUF에서 그대로 빌려옵니다. Ora의 양자화는 이 분리를 그대로 실행에 옮긴 것입니다.

![Qwen4-35B-A3B 양자화의 6배 용량 축소와 99.7% 정확도, MoE 3B 활성화, 백만 토큰 지원 및 MTP 추론 속도 향상 요약](/assets/images/qwen4-35b-a3b-ora-gguf-quant-slide-08.webp)

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/qwen4-35b-a3b-ora-gguf-quant/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## "15.5GB"는 weights 파일 크기뿐이다

모델카드는 두 수치를 나열합니다. Qwen4-35B-A3B가 BF16로 71.79GB이고, Ora의 3.5bpw GGUF가 15.49GB, 2.6bpw가 11.87GB라는 것입니다. 그런데 이 숫자는 "첫 번째 GGUF 파일", 즉 모델 가중치(35.9B 파라미터) 크기일 뿐입니다.

모델은 가중치 파일 하나로 끝나지 않습니다. 각 빌드마다 "두 번째 파일"인 n-그램 임베딩 테이블(11.5GB)이 따라옵니다. 그러므로 실제 다운로드 크기는 27.0GB(3.5bpw)와 23.4GB(2.6bpw)가 됩니다. 런타임에서는 n-그램 테이블과 토큰 임베딩이 시스템 RAM에 머물고, 가중치만 GPU에 올라갑니다. 그래서 GPU 상주 메모리는 14.0GB(3.5bpw)·11.1GB(2.6bpw)이고, 시스템 RAM은 12.6GB·11.8GB가 필요합니다.

![같은 Qwen4-35B-A3B를 두 빌드로 양자화하면, 런타임에 그 기가바이트가 어디에 앉는지(GPU vs 시스템 RAM)가 달라집니다.](/assets/images/qwen4-35b-a3b-ora-gguf-quant-fig-io.webp)
*같은 Qwen4-35B-A3B를 두 빌드로 양자화하면, 런타임에 그 기가바이트가 어디에 앉는지(GPU vs 시스템 RAM)가 달라집니다. 3.5bpw는 GPU 14.0GB + RAM 12.6GB, 2.6bpw는 GPU 11.1GB + RAM 11.8GB입니다.*

여기가 "24GB GPU"와 "16GB GPU"의 성패를 가르는 지점입니다. 3.5bpw의 GPU 상주 14.0GB는 A10G 24GB에, 2.6bpw의 11.1GB는 T4 16GB에 들어갑니다. 하지만 전제는 n-그램 테이블을 위한 시스템 RAM 약 12GB를 여울 수 있다는 것입니다. `--lazy-mode off` 옵션이 테이블을 시스템 RAM에 고정하는데, 이걸 안 하면 프롬프트 처리가 더뎌집니다. "16GB GPU에서 돈다"는 말은 곧 "16GB GPU + 시스템 RAM 12GB"라는 조건부 진술입니다.

| 관점 | 3.5bpw | 2.6bpw |
|---|---|---|
| 다운로드 (가중치 + 테이블) | 27.0 GB | 23.4 GB |
| weights 파일 (첫 GGUF) | 15.49 GB | 11.87 GB |
| GPU 상주 | 14.0 GB | 11.1 GB |
| 시스템 RAM (테이블 + 임베딩) | 12.6 GB | 11.8 GB |
| 컨텍스트 1토큰당 추가 | ~14 kB | ~14 kB |

토큰당 14 kB는 컨텍스트가 길어질수록 VRAM을 추가로 먹는 값입니다. 그래서 24GB 카드에서도 컨텍스트를 무한대로 기대할 수는 없습니다. 카드가 보고 있는 224K·448K 컨텍스트는 MTP를 끄고 재 측정한 "가장 긴" 값이지, 실사용 상한이 아닙니다.

## 같은 크기에서 GSQ-RCO보다 잘 맞는 이유, 3단계

Ora의 레시피는 세 단계입니다. 첫 단계 Allocation은 각 레이어가 양자화에 얼마나 민감한지 재고, 고정 크기 예산 안에서 레이어마다 GGUF 포맷(몇 비트 스킴을 쓸지)을 배분합니다. 두 번째 양자화(PTQ, 학습 후 양자화)는 원본 모델의 가중치를 칼리브레이션 데이터로 양자화합니다. 세 번째 Scale tuning은 양자화 스케일을 조절해 모델의 출력 분포가 원본과 맞게 되도록 조정합니다. 이 세 번째 단계는 3.5bpw에만 거쳤습니다.

![오프더셀프 GGUF는 imatrix로 칼리브레이션한 뒤 단일 포맷을 대입하고, Ora 3단계는 Allocation + PTQ + Scale tuning을 거칩니다.](/assets/images/qwen4-35b-a3b-ora-gguf-quant-fig-arch.webp)
*오프더셀프 GGUF는 imatrix로 칼리브레이션한 뒤 단일 포맷을 대입하고, Ora 3단계는 Allocation + PTQ + Scale tuning을 거칩니다. 3.5bpw는 99.7% 복구입니다.*

오프더셀프 양자화와 다른 것도 이 마지막 단계입니다. Unsloth의 UD-IQ2_XXS와 ISTA의 GSQ-RCO IQ3_XXS는 imatrix로 민감도를 잰 뒤 포맷을 대입합니다. GSQ-RCO는 Gumbel-Softmax로 그리드와 스케일을 배우고, 리만 다양체에서 비트 예산을 정확히 지키는 "배우는" 레시피입니다. Ora의 Scale tuning은 양자화 이후 출력 분포를 원본에 맞게 다듬는 단계로, 비트를 어디에 쓸지는 그대로 두고 최종 출력을 끌어오는 방식입니다.

```mermaid
flowchart TB
    A["BF16 가중치<br/>71.79 GB"] --> B["① Allocation<br/>레이어별 민감도 재기 → GGUF 포맷 배분"]
    B --> C["② PTQ<br/>칼리브레이션 데이터로 양자화"]
    C --> D{"타깃 빌드"}
    D -->|"3.5bpw"| E["③ Scale tuning<br/>출력을 원본과 정합"]
    D -->|"2.6bpw"| F["Scale tuning 미적용"]
    E --> G["GGUF 3.5bpw<br/>99.7% 복구"]
    F --> H["GGUF 2.6bpw<br/>97.9% 복구"]
```

그래서 2.6bpw가 97.9%, 3.5bpw가 99.7%입니다. 같은 "3.5bpw급" 크기에서 오프더셀프 GSQ-RCO IQ3_XXS가 98.3%인데, Ora 3.5bpw(Scale tuning 적용)는 99.7%입니다. 1.4포인트 차이인데, 한 쪽은 비트를 배운 레시피이고 한 쪽은 출력을 정합한 레시피라, 어떤 쪽이 근본적으로 우월하다는 판단이 아니라 "같은 크기에 출력 정합 단계를 얹은 것이 실적으로 돌아왔다"는 기록입니다.

| 특성 | Ora 3단계 | GSQ-RCO | 오프더셀프 (UD) |
|---|---|---|---|
| 레이어별 민감도 측정 (imatrix) | ✅ | ✅ | ✅ |
| 비트 배분 학습 | ⚠️ (Allocation) | ✅ (GSQ+RCO) | ⚠️ (고정 포맷) |
| 출력 정합 (Scale tuning) | ✅ | ⚠️ | ⚠️ |
| 동일 크기 복구율 | 99.7% (3.5bpw) | 98.3% | 95.9% (2.6bpw) |

## 99.7%가 특히 멀티턴 도구 호출에서 나온다

복구율은 5개 벤치마크의 점수를 원본 점수로 나눈 값의 평균입니다. IFEval은 지시 준수, AIME25는 수학 추론, MBPP+는 코딩, BFCL 단일턴·멀티턴은 도구(함수) 호출을 잰다. 평균만 보면 3.5bpw가 99.7%, 2.6bpw가 97.9%입니다.

![5개 벤치 정확도 복구율. Ora의 두 빌드가 모두 같은 크기의 오프더셀프 GGUF를 상회합니다.](/assets/images/qwen4-35b-a3b-ora-gguf-quant-fig-bars.webp)
*5개 벤치 정확도 복구율. Ora의 두 빌드가 모두 같은 크기의 오프더셀프 GGUF를 상회합니다. 3.5bpw는 99.7%, 2.6bpw는 97.9%입니다.*

하지만 평균은 분포를 가립니다. Ora 양자화가 가장 강하게 나오는 곳은 BFCL 멀티턴, 즉 멀티턴 도구 호출입니다. 3.5bpw는 원본 점수의 99%(56.5 대비 56.1)를 유지하는데, 같은 크기의 GSQ-RCO IQ3_XXS는 87%(49.2)에 그칩니다. +6.9 ± 1.6포인트 차이입니다. 2.6bpw도 96%(54.2)를 유지해, Unsloth UD-IQ2_XXS(90%, 50.7)보다 +3.5 ± 1.6포인트 앞섭니다.

IFEval과 MBPP+에서는 양자화 모델이 원본과 같거나 약간 높지만, 모델카드 자체가 노이즈 범위라고 밝힙니다. AIME25(수학 추론)는 3.5bpw가 1.3, 2.6bpw가 6.3포인트 내려갑니다. 즉 "추론은 조금 빠지고, 지시 준수와 도구 호출은 온다"는 패턴입니다.

| 벤치마크 | BF16 (원본) | Ora 2.6bpw | Ora 3.5bpw | 동일 크기 기준 |
|---|---|---|---|---|
| IFEval | 77.8 | 79.7 | 78.4 | 노이즈 범위 |
| AIME25 (avg@8) | 94.2 | 87.9 | 92.9 | 92.9 (ISTA) |
| MBPP+ (pass@1) | 87.0 | 84.9 | 86.2 | 88.9 (ISTA) |
| BFCL 단일턴 | 79.3 | 79.2 | 79.9 | 79.5 (ISTA) |
| BFCL 멀티턴 | 56.5 | 54.2 | 56.1 | 49.2 (ISTA) |

± 값은 페어차의 표준오차이며, 모든 수치는 모델카드에서 가져왔습니다.

![BFCL 멀티턴 도구 호출에서 Ora 3.5bpw가 56.1(원본 56.5 대비 99% 유지)로, 동일 크기의 GSQ-RCO(49.2, 87% 수준)보다 +6.9 포인트 앞서나갑니다. AIME25 추론은 미세하게 감소하되 IFEval·BFCL은 온전히 유지됩니다.](/assets/images/qwen4-35b-a3b-ora-gguf-quant-slide-05.webp)
*BFCL 멀티턴 도구 호출. Ora 3.5bpw가 +6.9 포인트 차이로 GSQ-RCO를 앞서고, 추론은 미세하게 감소하되 지시 준수·도구 호출은 온전히 유지됩니다.*

## 이번 주 Qwen4, 세 갈래 양자화 경로

이번 주 Qwen4-35B-A3B는 저비트 양자화의 기준 무대가 됐습니다. 공개 직후 [첫날 추론](/tech-blog/ko/llmops/qwen4-35b-a3b-day-zero-inference/)이었고, 며칠 뒤 ISTA의 GSQ-RCO(3.25bpw, 99.6%)가 나왔고, 7일에는 Qwen 팀이 MTP 가중치만 교체했고, 이번엔 Ora의 3단계(3.5bpw, 99.7%)가 도착했습니다.

재미있는 것은 세 경로가 "같은 크기"에서 경쟁한다는 것입니다. GSQ-RCO는 3.25bpw, Ora는 3.5bpw, 비트수가 달라도 둘 다 "24GB급에 맞는 클래스"를 노립니다. Ora가 세운 비교 대상은 정확히 ISTA의 GSQ-RCO IQ3_XXS(3.5bpw급)였고, 결과는 Ora의 99.7% 대 98.3%였습니다. 그래서 이 글은 "새 양자화가 나왔다"가 아니라 "같은 크기에, 다른 레시피가 이겼다"는 기록입니다.

## MTP를 켜면 18~36%가 붙는다

Qwen4-35B-A3B는 MTP(Multi-Token Prediction) 모듈을 갖고 있고, Qwen 팀의 12월 7일 MTP 가중치 업데이트는 [오늘 다른 글](/tech-blog/ko/llmops/qwen4-35b-a3b-mtp-refresh/)에서 다뤘습니다. llama.cpp에서는 `--spec-type draft-mtp`로 이걸 켜는데, 모델이 다음 1~3개 토큰을 드래프트로 내밀고 메인 모델이 한 번의 forward로 검증합니다.

MTP 헤드는 GPU 메모리 0.49GB, 4K 컨텍스트 기준 모델의 3~4%를 대가로, 생성을 18~36% 빠르게 합니다. 모델카드는 Spec-Bench의 채팅 프롬프트 60개로 측정했습니다.

| 모델 | 장치 | MTP 없이 | MTP 켠 | 프롬프트 처리 |
|---|---|---|---|---|
| 2.6bpw | T4 16GB | 50 tok/s | 59 tok/s | 975 tok/s |
| 2.6bpw | M6 32GB | 54 tok/s | 67 tok/s | 959 tok/s |
| 3.5bpw | A10G 24GB | 94 tok/s | 128 tok/s | 3,304 tok/s |
| 3.5bpw | M6 32GB | 49 tok/s | 64 tok/s | 852 tok/s |

A10G는 94에서 128 tok/s로 36%, T4는 50에서 59로 18%입니다. "18~36%"는 이 하드웨어별 범위를 뜻합니다. 2.6bpw와 3.5bpw의 프롬프트 처리 속도 차이(975 vs 3,304 tok/s)는 장치와 디코딩 방식 차이(T4·A10G 행은 샘플링, M6 행은 그리디)라 직접 비교할 수 없습니다.

![MTP는 메모리의 단 3~4%(0.49GB)를 추가로 투자해, 1~3개 드래프트 토큰을 메인 모델이 단 한 번의 forward로 검증합니다. A10G 3.5bpw 기준 +36%, T4 2.6bpw 기준 +18% 속도 향상입니다.](/assets/images/qwen4-35b-a3b-ora-gguf-quant-slide-06.webp)
*MTP 물리적 가속. 0.49GB VRAM 투자로 A10G에서 +36%, T4에서 +18% 생성 속도 향상을 냅니다.*

## 다키클라우드 서빙 계층에서는 이렇게 들어간다

이 양자화에서 서빙 인프라에 가장 직접적인 신호는 비트수가 아니라 "기억장소 분리"입니다. Qwen4의 n-그램 테이블은 "토큰당 한 번 참조되고, 계산은 작지만 용량은 11.5GB"인 구조로, 시스템 RAM으로 내립니다. 이는 KV 캐시나 큰 임베딩 테이블을 VRAM 밖으로 두는 것과 같은 패턴입니다.

ai-platform(Metis) 관점에서는, 제한된 VRAM으로 큰 MoE 모델을 서빙할 때의 설계 신호입니다. 35B MoE를 돌리는 조건이 "VRAM ≥ 전체 파라미터 용량"이 아니라 "VRAM ≥ 활성 계산 + 오프로드 가능한 구조"가 됩니다. "무조건 GPU에 있어야 하는 것"과 "시스템 RAM으로 넘길 수 있는 것"을 분리해 서빙 스펙을 짜면, 기존에 안 들어갔던 모델을 현재 카드로 맞출 수 있습니다. 멀티테넌트 환경에서는 이것이 곧 1카드당 몇 개의 동시 추론을 넣을 수 있는가로 바뀝니다.

Paxis(에이전트 플랫폼) 관점에서는 멀티턴 도구 호출 유지치가 핵심입니다. 에이전트는 도구를 여러 턴에 걸쳐 부르고, 양자화가 가장 무너지기 쉬운 지점이 바로 이 멀티턴 도구 호출입니다. Ora 3.5bpw가 99%(동일 크기 GSQ-RCO는 87%)를 유지한다는 것은, "모델 서빙 비용을 내리면서도 에이전트 루프가 계속 돌아간다"는 뜻입니다. "저렴한 로컬 하드웨어에서 에이전트를 돌릴 것인가, 도구 호출 신뢰성을 살릴 것인가" 중 하나를 고르던 지점에서, 둘 다 고르는 양자화 경로가 생긴 것입니다.

![서빙 인프라 관점의 아키텍처 시사점. Metis 플랫폼은 기억장소 분리 설계로 제한된 VRAM에서 1카드당 동시 추론 밀도를 극대화하고, Paxis 플랫폼은 멀티턴 도구 호출의 신뢰성(99% 유지)을 확보해 에이전트 루프 중단 없는 생존을 보장합니다.](/assets/images/qwen4-35b-a3b-ora-gguf-quant-slide-07.webp)
*서빙 인프라 관점의 시사점 종합. Metis는 기억장소 분리로 서빙 밀도를, Paxis는 멀티턴 도구 호출 신뢰성으로 에이전트 생존을 담당합니다.*

## 쓰기 전에 알아둘 네 가지

첫째, 이 수치는 전부 텍스트 전용입니다. 비전은 평가하지 않았고, 이미지를 쓰려면 Unsloth의 비전 인코더(mmproj)를 별도로 붙여야 합니다. 둘째, "24GB GPU·16GB GPU"는 "GPU + 시스템 RAM 12GB" 전제의 진술입니다. 시스템 RAM을 여울 수 없으면 `--lazy-mode off`가 성립하지 않고 프롬프트 처리가 더뎌집니다. 셋째, Scale tuning은 3.5bpw에만 적용했습니다. 2.6bpw의 97.9%는 Allocation과 PTQ만으로 낸 값이라, 이 단계를 얹으면 개선 여지가 있습니다. 넷째, 비교 대상은 "같은 크기의 오프더셀프 GGUF"입니다. 같은 예산 안에서의 상대적 우위이지, 절대적 최적이라는 주장이 아닙니다. 복구율 또한 5개 특정 벤치의 평균이라, 자기 작업에서는 직접 확인해야 합니다.

![비전 확장 제약과 레이지 모드 해제 필수 요건, 2.6bpw 잠재력 및 도입 전 교차 검증 등 배포 전 4가지 체크리스트](/assets/images/posts/news/qwen4-35b-a3b-ora-gguf-quant/nlm-infographic-2.webp)


*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 끝으로

Ora Computing의 양자화는 "35B MoE를 어디까지 양자화해도 되는가"에 실제 수치로 답한 레시피입니다. 3.5bpw에서 99.7%, 2.6bpw에서 97.9%, 특히 멀티턴 도구 호출에서 강합니다. 하지만 비트수보다 기억해야 할 것은 기억장소 분리입니다. 광고된 크기는 weights 파일이었고, n-그램 테이블은 시스템 RAM으로 빠졌기에 "24GB GPU에서 돈다"는 말은 "24GB GPU + 12GB RAM"이라는 조건부였습니다.

오늘 바로 해 볼 첫 실험은 이겁니다. llama.cpp b13045 이상과 24GB GPU가 있다면 3.5bpw 빌드를 받아 `--lazy-mode off`로 n-그램 테이블을 시스템 RAM에 고정하고, MTP 온/오프로 프롬프트 처리 속도를 재보세요. 생성 속도가 체감되는 그 차이가 모델카드가 보고한 18~36%입니다.

- [oracomputing/Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF)
- [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Qwen4 오픈소스 라인, 35B-A3B로 왔다](/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/)
- [57B MoE를 12GB에 넣고 99.6%를 남긴 GSQ-RCO](/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/)
- [Qwen4-35B-A3B, MTP만 바꾼 12월 7일](/tech-blog/ko/llmops/qwen4-35b-a3b-mtp-refresh/)
