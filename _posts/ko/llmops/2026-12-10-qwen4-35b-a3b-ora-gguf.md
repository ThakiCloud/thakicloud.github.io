---
title: "Qwen4-35B-A3B, GGUF 두 빌드: 24GB 카드엔 99.7%, 16GB 카드엔 97.9%"
excerpt: "Ora Computing의 Qwen4-35B-A3B 양자화 2종(3.5bpw/2.6bpw). 같은 하니스 기준 벤치별 유지율, GSQ-RCO·Unsloth과의 4양자화 교차 비교, 공유 n-gram 테이블까지 더한 총 다운로드와 RAM 수치."
seo_title: "Qwen4-35B-A3B Ora GGUF, 24GB 카드 99.7% 16GB 카드 97.9% | ThakiCloud"
seo_description: "Ora Computing의 Qwen4-35B-A3B GGUF 두 빌드. 24GB 카드용 3.5bpw(유지율 99.7%), 16GB 카드용 2.6bpw(97.9%), 같은 하니스 GSQ-RCO·Unsloth 교차 비교와 서빙 실측·총 다운로드·RAM 수치를 모델카드로 정리합니다."
date: 2026-12-10
last_modified_at: 2026-12-10
lang: ko
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
tags:
  - qwen4
  - quantization
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - llm-serving
  - self-hosting
categories:
  - llmops
permalink: /ko/llmops/qwen4-35b-a3b-ora-gguf/
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-ora-gguf/"
header:
  teaser: /assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-title.webp
audiobook: "https://drive.google.com/file/d/1xIXQOI6dadreKZf-bbDW2TaVx__I3rqo/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

![Qwen4-35B-A3B Ora GGUF 두 빌드 타이틀 카드](/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-title.webp)
*Qwen4-35B-A3B Ora GGUF 두 빌드 요약. 71.8GB의 BF16을 24GB 카드용 3.5bpw와 16GB 카드용 2.6bpw로 나누고, n-gram 테이블 11.5GB는 두 빌드가 공유합니다.*

단일 24GB나 16GB 카드로 Qwen4-35B-A3B를 돌리려는데 어느 빌드를 받을지 정해야 하는 팀이라면, 부족한 정보는 용량이 아니라 벤치마크별 유지율입니다. Ora Computing이 12월 9일 이 모델의 GGUF 두 빌드를 공개했습니다. 헤드라인은 3.5bpw 빌드 99.7%, 2.6bpw 빌드 97.9%인데, 모델카드의 벤치별 표가 이 1.8pp 차이가 어디에 앉는지 보여 줍니다. 수학입니다. AIME25가 3.5 빌드에서 92.9이고, 2.6 빌드에서 87.9입니다.

결론부터 말합니다. 수학 중심 워크로드가 있다면 24GB 카드여도 3.5bpw 빌드를 고르는 것이 맞습니다. 2.6bpw 빌드는 수학에서 6.3pp를 내어 주는 대신 16GB 카드를 여는 빌드이고, 도구 호출 중심 에이전트 워크로드라면 그 대가도 감당할 만합니다. BFCL 멀티턴이 54.2로, 원본(56.5) 대비 2.3pp 이내입니다.

베이스 모델 구조(약 57B MoE, 활성 3B, 1M 컨텍스트, 멀티모달)는 [Qwen4 오픈소스 라인, 35B-A3B로 왔다](/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/)에서, GSQ-RCO 양자화는 [57B MoE를 12GB에 넣고 99.6%를 남긴 GSQ-RCO](/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/)에서 다뤘습니다. 이 글은 이번 공개만 따릅니다. 두 빌드와 공유 n-gram 테이블, 그리고 같은 하니스에서 잰 4개 양자화의 벤치별 교차 비교까지.

## 두 빌드, 한 공유 테이블

![두 빌드가 같은 공유 n-gram 테이블(11.5GB, IQ4_NL)을 씁니다. 3.5bpw 빌드는 24GB 카드, 2.6bpw 빌드는 16GB 카드로 가며, n-gram 테이블은 --lazy-mode off로 시스템 RAM에 두면 12GB 안팎의 자유 RAM이 필요합니다.](/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-arch.webp)
*두 빌드, 한 공유 테이블. 3.5bpw 빌드는 24GB 카드(A10G 실측)로, 2.6bpw 빌드는 16GB 카드(T4 실측)로 가며, 총 다운로드는 각각 27.0GB와 23.4GB입니다.*

릴리스는 빌드마다 가중치 GGUF(15.49GB/11.87GB)와 공용 n-gram 임베딩 테이블(11.5GB, IQ4_NL)로 구성됩니다. 베이스 모델의 20B n-gram 임베딩은 컨슈머 카드에 풀 정밀도로 넣을 수 없어, 두 빌드가 같은 파일로 공유하는 구조입니다. 이 테이블은 Unsloth 원본 파일을 그대로 씁니다. `--lazy-mode off`면 테이블이 시스템 RAM에 잔존하고, GPU는 가중치(11.1GB/14.0GB)와 컨텍스트(토큰당 약 14kB)만 집니다. 16GB 카드에 올라가는 이유가 여기에 있습니다.

![Qwen4-35B-A3B 24GB vs 16GB의 선택이라는 제목과 턱을 괴고 생각하는 인물 사진](/assets/images/qwen4-35b-a3b-ora-gguf-slide-01.webp)

제조 과정은 네 단계입니다. 레이어별 양자화 민감도 측정(imatrix), 고정 크기 예산 안에서의 레이어별 GGUF 포맷 배분, 보정 데이터 기반 post-training quantization, 그리고 출력 정합을 위한 스케일 튜닝. 마지막 단계는 3.5bpw 빌드에서만 했습니다. 기본 파일은 Unsloth의 GGUF이며, Ora는 조직(Ora Computing)의 이름이지 양자화 기법의 이름이 아닙니다.

아래는 제조부터 서빙까지의 흐름입니다.

```mermaid
flowchart TB
  A["BF16 원본<br/>71.79GB"] --> B["레이어별 민감도 측정<br/>imatrix"]
  B --> C["예산 안 포맷 배분<br/>+ 보정 데이터 PTQ"]
  C --> D["3.5bpw 빌드<br/>15.49GB"]
  C --> E["2.6bpw 빌드<br/>11.87GB"]
  D --> F["공유 n-gram 테이블<br/>11.5GB · IQ4_NL"]
  E --> F
  F --> G["시스템 RAM에 잔존<br/>--lazy-mode off"]
  G --> H["T4 16GB · A10G 24GB · M6 32GB<br/>50~128 tok/s (MTP on)"]
```

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 1](/assets/images/posts/news/qwen4-35b-a3b-ora-gguf/nlm-infographic-1.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 쉽게 말하면

방 하나에 들어가지 않는 큰 도서관을 떠올려 보십시오. 71.8GB의 원본 도서관이 BF16입니다. 양자화는 "책을 얼마나 자주 쓰는지"에 따라 서고를 다시 짠 작업입니다. 자주 쓰는 책은 상세한 서가 표기를, 덜 쓰는 책은 축약 표기를 하는 것이지요.

이어서 두 판본이 나옵니다. 24GB 카드용 완간(3.5bpw)과 16GB 카드용 절간(2.6bpw). 두 판본은 같은 카탈로그, n-gram 테이블(11.5GB)을 공유합니다. 카탈로그는 창고(시스템 RAM)에 두고, 서가(GPU)에는 책만 올리는 구조입니다. 그래서 트윗의 15.5GB나 11.9GB는 가중치 파일만이며, 카탈로그를 더한 총 다운로드는 27.0GB와 23.4GB가 됩니다.

## 99.7과 97.9, 1.8pp가 앉는 자리

![같은 하니스 기준 정확도 유지율 비교. 모든 GGUF는 같은 layout으로 BF16 dequantize하고 vLLM nightly(0.35.0rc1)로 평가했습니다 (카드 자기 보고값).](/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-bars.webp)
*네 양자화, 한 자. 원본(BF16) 대비 정확도 유지율. Ora 3.5bpw가 99.7%로 가장 높고, 2.6bpw는 97.9%입니다.*

카드는 4개 양자화를 같은 하니스로 평가합니다. 원본 BF16, Unsloth UD-IQ2_XXS, ISTA GSQ-RCO IQ3_XXS, 그리고 Ora 두 빌드. 모든 GGUF를 같은 layout으로 BF16 dequantize하고, 평가 엔진은 vLLM nightly(0.35.0rc1)입니다. 모델 간 차이는 paired difference로 기록하고 95% 구간도 함께 제시합니다.

![99.7%와 97.9% 숫자 강조와 벤치마크별 유지율의 필요성을 설명한 텍스트](/assets/images/qwen4-35b-a3b-ora-gguf-slide-02.webp)

| 벤치마크 | 원본 | Unsloth 2.5 | Ora 2.6 | GSQ-RCO 3.5 | Ora 3.5 |
|---|---:|---:|---:|---:|---:|
| IFEval | 77.8 | 80.4 | 79.7 | 80.2 | 78.4 |
| AIME25 | 94.2 | 82.9 | 87.9 | 92.9 | 92.9 |
| MBPP+ | 87.0 | 84.4 | 84.9 | 88.9 | 86.2 |
| BFCL 단일턴 | 79.3 | 80.3 | 79.2 | 79.5 | 79.9 |
| BFCL 멀티턴 | 56.5 | 50.7 | 54.2 | 49.2 | 56.1 |
| 유지율 | 100% | 95.9% | 97.9% | 98.3% | 99.7% |

읽는 포인트가 셋입니다.

첫째, 어느 빌드도 모든 벤치마크에서 이기는 것이 없다는 점입니다. IFEval(지시 따르기)은 Unsloth 2.5 빌드가 80.4로 가장 높고, MBPP+(코드)는 GSQ-RCO가 88.9로 가장 높습니다. 유지율은 종합 지표이고 그 집계 방식은 카드에 명시되지 않으므로, 실제로 판단의 근거가 되는 것은 이 벤치별 표입니다.

둘째, 3.5급 두 빌드의 대결입니다. 수학(AIME25)은 92.9로 동점이고, 도구 호출(BFCL 멀티턴)은 Ora 3.5가 56.1로 GSQ-RCO(49.2)보다 6.9pp 높습니다. 12월 7일 GSQ-RCO 글의 결론을 숫자로 갱신해 주는 부분입니다. 당시 글은 GSQ-RCO의 헤드라인 주장과 카드 실측을 대조한 것이지, 다른 양자화와 같은 하니스 비교는 아니었습니다.

셋째, 2.6 빌드의 위치입니다. AIME25에서 6.3pp 내려가지만, IFEval은 79.7로 원본(77.8)보다 1.9pp 높고, BFCL 단일턴은 79.2로 원본(79.3)에 0.1pp 차이입니다. 2.6 빌드는 "원본보다 약한 빌드"가 아니라, 수학을 내어 주고 크기를 산 빌드입니다.

## 다운로드량, 자유 RAM, 명령어

![다운로드를 누르기 전에 정할 세 숫자. 총 다운로드량, 자유 시스템 RAM, MTP 속도 향상입니다 (카드 자기 보고값).](/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-io.webp)
*다운로드 전, 세 가지 숫자. 3.5bpw 빌드 총 다운로드 27.0GB, 2.6bpw 빌드 자유 RAM 약 12GB, MTP 0.49GB에 18~36% 속도 향상.*

트윗의 15.5GB와 11.9GB는 가중치 파일만입니다. 공유 테이블을 더한 총 다운로드는 27.0GB와 23.4GB입니다. 16GB 카드에서는 GPU가 가중치 11.1GB를 집고, n-gram 테이블은 시스템 RAM에 두며, 자유 RAM 약 12GB가 필요합니다(토큰 임베딩+테이블 합계 11.8GB). 긴 컨텍스트 워크로드는 토큰당 약 14kB가 더해지므로, 이 여유가 있어야 합니다.

![BF16 원본에서 두 빌드로 나뉘어 VRAM과 시스템 RAM에 할당되는 구조 다이어그램](/assets/images/qwen4-35b-a3b-ora-gguf-slide-03.webp)

latency는 카드 실측, 단일 요청, 모델 전체 GPU 상주 기준입니다.

| 빌드 | 디바이스 | MTP off | MTP on | 프롬프트 처리 | 최대 컨텍스트 |
|---|---|---:|---:|---:|---:|
| 2.6bpw | T4 16GB | 50 tok/s | 59 tok/s | 975 tok/s | 224K |
| 2.6bpw | M6 32GB | 54 tok/s | 67 tok/s | 959 tok/s | 768K |
| 3.5bpw | A10G 24GB | 94 tok/s | 128 tok/s | 3,304 tok/s | 448K |
| 3.5bpw | M6 32GB | 49 tok/s | 64 tok/s | 852 tok/s | 640K |

MTP(멀티토큰 예측)는 GPU 0.49GB에 생성 속도를 18~36%(4K 컨텍스트 기준) 올립니다. T4와 A10G 행은 카드의 샘플링 설정, M6 행은 greedy입니다. MTP가 3.5 빌드(94→128, +36%)에서 2.6 빌드(50→59, +18%)보다 크게 먹는 점은, 컨텍스트·작업형에 따라 다시 재야 할 수치입니다.

서빙 명령어(llama.cpp b13045+, 카드 예시 그대로):

```bash
llama-server -hf oracomputing/Qwen4-35B-A3B-Ora-GGUF:2.6bpw -ngl 999 -fa on -c 65536 -ctk q8_0 -ctv q8_0 \
  --spec-type draft-mtp --lazy-mode off --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --presence-penalty 0.0
```

3.5 빌드라면 태그를 `:3.5bpw`로 바꾸면 됩니다. 이미지 입력에는 `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf`를 추가합니다. 카드에는 vLLM·Ollama·Docker model run 예시(BF16 태그)도 있습니다.

## Metis 서빙에서는, Paxis 실행 경제에서는

Metis 관점에서는 이번 릴리스가 Qwen4-35B-A3B 서빙 카탈로그에 "단일 컨슈머 카드" 티어를 추가합니다. T4·A10G급 하드웨어에서 57B급 MoE를 50~128 tok/s로 서빙하고, 16GB급 카드에는 97.9% 빌드를 얇은 워크로드 노드로 올릴 수 있습니다. 카탈로그가 두 빌드를 다 든다면, 24GB급에는 3.5bpw, 16GB급에는 2.6bpw를 기본으로 두고, 워크로드의 벤치마크 프로필로 라우팅하는 것이 숫자가 가리키는 다음 단계입니다.

Paxis 관점에서는 실행 경제입니다. 에이전트 스텝은 도구 호출과 구조화 출력에 쏠려 있습니다. 그 벤치마크에서 Ora 두 빌드는 원본 대비 0.1~2.3pp 이내에 유지됩니다(BFCL 단일턴 79.2/79.9, 원본 79.3, 멀티턴 54.2/56.1, 원본 56.5). 2.6 빌드가 6.3pp를 내어 주는 자리는 수학 중심 추론 스텝입니다. Paxis는 도구 중심 스텝을 2.6 빌드의 16GB 카드 노드로, 수학 중심 추론 스���을 3.5 빌드로 나누면, 에이전트 스텝 품질을 크게 깎지 않고 하드웨어 비용을 낮추는 옵션을 얻습니다. 같은 추론 비용으로 더 많은 스텝을 돌리는 실행 경제가, 서빙 비용에서 생기는 이야기입니다.

![3.5bpw 완간과 2.6bpw 절간의 대상 카드와 다운로드 용량 및 핵심 워크로드 비교](/assets/images/qwen4-35b-a3b-ora-gguf-slide-04.webp)

다만 이 모든 수치는 카드의 자기 보고값입니다. ThakiCloud 하드웨어에서 재측정하지 않았으므로, 실제 서빙에 넣기 전에는 우리 워크로드와 우리 샘플링 설정으로 다시 재야 합니다. 12월 10일 MTP 글도 같은 주의사항을 달았습니다.

## 실행 전에 알아둘 세 가지

첫째, **유지율은 릴리스 주체의 자기 보고 지표**입니다. 벤치는 같은 하尼斯·paired difference로 제시되지만, 유지율의 집계 방식은 카드에 명시되지 않고 제3자의 독립 재현도 아직 없습니다. 2.6 빌드의 AIME25 6.3pp 하락은 표 안에서 가장 큰 편차이므로, 워크로드가 수학 중심이라면 우리 프롬프트로 재측정은 선택이 아니라 필수입니다.

둘째, **이 공개는 4부작의 1부입니다.** 트윗은 스레드의 (1/4)이며, 나머지 편에 수치가 더해질 수 있습니다. 이 글은 모델카드 내용만을 기준으로 합니다.

셋째, **산출물은 HF 단일입니다.** 공개 GitHub 저장소가 없고, 추론은 llama.cpp(b13045+)로 합니다. n-gram 테이블과 비전 프젝터는 Unsloth 원본 파일이며, NOTICE에 third-party 구성품이 나열됩니다. 라이선스는 Apache-2.0으로 베이스 모델과 동일합니다.

<!-- nlm-visual -->
![핵심 개념 요약 인포그래픽 2](/assets/images/posts/news/qwen4-35b-a3b-ora-gguf/nlm-infographic-2.webp)
*NotebookLM이 소스를 종합해 생성한 인포그래픽입니다.*

## 끝으로

두 빌드, 한 자. 24GB 카드용 3.5bpw 빌드는 원본의 0.3%를 내어 주는 빌드(99.7%, 수학 동점)이고, 16GB 카드용 2.6bpw 빌드는 수학을 6.3pp 내어 주고 크기를 사는 빌드(97.9%)이며, 그마저 2.5급에서는 도구 호출로 우위를 지킵니다. 판단 변수는 크기가 아니라 bpw가 아니라, 자기 워크로드가 어떤 벤치마크에 앉는가의 문제입니다.

오늘 할 수 있는 첫 실험은 하나입니다. 자기 카드에 맞는 빌드를 받아, 카드 명령대로 서빙하고, 자기 워크로드가 가장 의존하는 벤치마크 하나를 스스로 재는 것입니다. 그 수치가 자기 용량 계획 안에 들어오면, 다음 세대 플래그십 MoE를 어느 빌드로 서빙할지 헤드라인을 믿을 필요가 없어집니다.

- 트윗: [@oracomputing 공개 (1/4)](https://x.com/oracomputing/status/2130718145732280438) (RT [@hjguyhan](https://x.com/hjguyhan/status/2130899007107129782))
- 모델카드: [oracomputing/Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF) (Apache-2.0)
- 베이스 모델: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- GSQ-RCO 글: [57B MoE를 12GB에 넣고 99.6%를 남긴 GSQ-RCO](/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/)
- MTP 글: [Qwen4-35B-A3B, MTP만 바꾼 12월 7일](/tech-blog/ko/llmops/qwen4-35b-a3b-mtp-refresh/)
- 베이스 서빙 글: [Qwen4-35B-A3B: 57B가 토큰당 3.8B로](/tech-blog/ko/llmops/qwen4-35b-a3b-day-zero-inference/)
