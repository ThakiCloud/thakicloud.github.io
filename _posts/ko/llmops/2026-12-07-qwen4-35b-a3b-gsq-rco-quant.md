---
title: "57B MoE를 12GB에 넣고 99.6%를 남긴 GSQ-RCO"
excerpt: "IST Austria 연구팀이 Qwen4-35B-A3B에 적용한 3.25bpw 비균일 GGUF 양자화 GSQ-RCO. '12GB 이하'와 '99%'가 다른 빌드를 가리키는 이유를 모델카드 실측으로 나눕니다."
seo_title: "Qwen4-35B-A3B GSQ-RCO, 3.25bpw에서 99.6% 복구 | ThakiCloud"
seo_description: "GSQ-RCO 비균일 GGUF 양자화로 Qwen4-35B-A3B를 12GB 아래로. 3.25bpw에서 BF16 대비 99.6% 복구, imatrix + Gumbel-Softmax + 리만 다양체 예산, 빌드별 on-GPU·복구율 실측과 ThakiCloud 서빙 계층 시사점."
date: 2026-12-07
last_modified_at: 2026-12-07
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - qwen4
  - quantization
  - gsq-rco
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - self-hosting
categories:
  - llmops
permalink: /ko/llmops/qwen4-35b-a3b-gsq-rco-quant/
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/"
header:
  teaser: /assets/images/qwen4-35b-a3b-gsq-rco-quant-hero.webp
---

자기 하드웨어로 플래그십 모델을 돌려야 하는 인프라·ML 엔지니어가 이번 주에 마주한 질문은 하나입니다. 12GB VRAM의 단일 카드로 Qwen4-35B-A3B를 돌리려면, 얼마나 양자화해도 품질이 무너지지 않는지를 알아야 합니다. BF16으로는 코어 가중치만 on-GPU 69GB입니다. 표준 2.5~3.5bpw 양자화는 그 한가운데서 품질을 얼마나 남기는가, 그리고 마케팅에서 흔히 쓰는 "12GB 이하"라는 말은 정확히 어떤 빌드를 가리키는가, 이 두 가지가 답 없었습니다.

GSQ-RCO는 이 질문에 숫자로 답한 공개 양자화입니다. IST Austria의 Michael Helcig과 Alireza Dadgarnia가 Qwen4-35B-A3B에 적용해 GGUF로 공개했고, 3.25bpw에서 기반 모델(BF16) 대비 99.6%의 복구를 냈습니다. 핵심 결론은 한 문장입니다. "12GB 이하"와 "99%"는 같은 빌드가 아닙니다. 이 글은 그 두 문구가 가리키는 빌드를 모델카드 실측으로 나누고, 3.25bpw라는 숫자가 왜 성립하는지를 두 기법인 GSQ와 RCO로 풀어 읽습니다.

베이스 모델 아키텍처(57B MoE, 하이브리드 어텐션, 1M 컨텍스트)와 H200 서빙 수치는 [Qwen4 오픈소스 라인, 35B-A3B로 왔다](/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/)에서 다뤘습니다. 이 글은 그 모델의 **양자화 경로**만 따릅니다. 헤드라인과 카드가 어긋나는 지점, on-GPU와 파일 크기의 차이, 그리고 이 양자화가 ThakiCloud의 서빙 계층에 어떻게 들어가는가까지 함께 다룹니다.

![Qwen4-35B-A3B GSQ-RCO GGUF. 57B MoE를 12GB에 넣고 성능은 99.6%를 남긴다는 주장과, 3.25bpw에서 BF16 대비 99.6% 복구라는 실측을 나란히 놓고 대조합니다.](/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-title.webp)
*Qwen4-35B-A3B GSQ-RCO GGUF (ISTA-DASLab). 57B MoE를 12GB에 넣고 성능은 99.6%를 남긴다는 주장과, 3.25bpw에서 BF16 대비 99.6% 복구라는 실측을 나란히 놓고 대조합니다.*

## GSQ와 RCO, 두 기법이 만나야 3.25bpw가 성립한다

GSQ-RCO는 이름 그대로 두 논문의 기법을 이어 붙인 것입니다. GSQ는 "GSQ: Highly-Accurate Low-Precision Scalar Quantization for LLMs via Gumbel-Softmax Sampling"(arXiv 2604.18556)으로, 좌표별 그리드 할당과 그룹별 스케일을 Gumbel-Softmax 완화(relaxation)로 함께 학습합니다. RCO는 "Model Compression with Exact Budget Constraints via Riemannian Manifolds"(arXiv 2605.00649)로, 곡률 인지 업데이트로 지출 수준(비트 예산)을 정확히 유지하면서 실제 성능 오차를 줄입니다.

두 기법이 같은 양자화에 들어가는 이유가 여기서 보입니다. GSQ가 "어디에 어떤 정밀도를 쓸지"를 배운다면, RCO는 "전체 합산이 정확히 3.25bpw가 되도록"을 지킵니다.

이 공개는 표준 GGUF 양자화와 세 점에서 다릅니다. 첫째, **비균일(non-uniform) per-tensor**입니다. 모든 텐서에 같은 비트가 아니라, imatrix로 잰 텐서별 감도에 따라 비트를 배분합니다. imatrix는 1,000chunk에 4,096토큰씩 공급해, 어떤 텐서가 더 민감한지 추정하는 재료입니다. 둘째, **MTP 15텐서**를 따로 두어 +0.35GB를 더합니다. 베이스 모델의 멀티토큰 예측 헤드까지 양자화 범위에 넣는 것입니다. 셋째, 이 모델은 라우트 익스퍼트가 레이어당 256개인 MoE라, "어느 익스퍼트에 몇 비트를 쓸지"의 결정 공간이 dense 모델보다 훨씬 큽니다.

```mermaid
flowchart TB
  A["BF16 가중치<br/>코어 34.53B + 임베딩"] --> B["imatrix<br/>1000×4096 토큰으로 텐서 감도 측정"]
  B --> C["GSQ<br/>Gumbel-Softmax로 grid + scale 학습"]
  C --> D["RCO<br/>리만 다양체에서 3.25bpw 정확 예산"]
  D --> E["비균일 GGUF<br/>텐서별 비트 배분 + MTP 15텐서"]
  E --> F["출력<br/>99.6% recovery · on-GPU 14.03GB"]
```

![같은 3.25bpw를 쓰는 두 경로. 표준 UD 양자화는 전체 텐서에 고정 그리드로 라운딩하고, GSQ-RCO는 imatrix로 감도를 잰 뒤 GSQ가 그리드와 스케일을 학습하고 RCO가 정확한 비트 예산을 지킵니다.](/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-arch.webp)
*같은 3.25bpw를 쓰는 두 경로. 표준 UD 양자화는 전체 텐서에 고정 그리드로 라운딩하고, GSQ-RCO는 imatrix로 감도를 잰 뒤 GSQ가 그리드와 스케일을 학습하고 RCO가 정확한 비트 예산을 지킵니다.*

## 12GB는 2.75bpw 빌드고, 99.6%는 3.25bpw 빌드

공개 헤드라인은 "12GB 이하, 3.25bpw에서 기반 모델의 99% 이상"입니다. 모델카드를 열면 이 두 수치가 **다른 빌드**에서 나옵니다. 카드의 실측은 빌드 네 개를 제공합니다.

| 빌드 | bpw | 파일 크기 | on-GPU | task avg | BF16 대비 | AIME25 | GPQA-D | LCB v6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_S | 2.75 | 13.39GB | 11.88GB | 82.25 | 96.8% | 92.33 | 86.03 | 68.38 |
| Q2_K_XL | 3.00 | 14.46GB | 12.96GB | 83.05 | 97.7% | 92.67 | 87.54 | 68.95 |
| IQ3_XXS | 3.25 | 15.54GB | 14.03GB | 84.59 | 99.6% | 95.00 | 87.54 | 71.24 |
| IQ3_S | 3.50 | 16.61GB | 15.11GB | 84.24 | 99.1% | 94.33 | 86.20 | 72.19 |
| Base (BF16) | 16 | n/a | 69.06GB | 84.97 | 100.0% | 95.33 | 88.72 | 70.86 |

"12GB 이하"가 성립하는 빌드는 **IQ2_S(2.75bpw)** 입니다. on-GPU가 11.88GB라 12GB 아래에 떨어지지만, 복구는 96.8%이고 AIME25는 92.33으로 베이스(95.33)보다 3.00 낮습니다. "99.6%"가 성립하는 빌드는 **IQ3_XXS(3.25bpw)** 입니다. 복구가 99.6%이고 AIME25 95.00으로 베이스와 0.33 차이인데, on-GPU는 14.03GB입니다. 즉 두 문장을 한 문장으로 묶으면, "12GB 이하에서 99.6%"는 이 카드에는 존재하지 않는 조합입니다. 12GB 아래로 가려면 복구율을 96.8%로 내려야 하고, 99.6%를 유지하려면 on-GPU 14GB가 필요합니다.

![빌드별 BF16 복구율. 3.25bpw(IQ3_XXS)가 99.6%로 가장 높고, 12GB 아래에 들어가는 2.75bpw(IQ2_S)는 96.8%입니다. 가로축은 90%부터 시작합니다.](/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-bars.webp)
*빌드별 BF16 복구율. 3.25bpw(IQ3_XXS)가 99.6%로 가장 높고, 12GB 아래에 들어가는 2.75bpw(IQ2_S)는 96.8%입니다.*

![빌드별 돌려주는 값. 같은 BF16 입력에 비트 예산을 달리하면 12GB 빌드(복구 96.8%)와 99.6% 빌드(on-GPU 14.03GB)가 각각 나옵니다. AIME25는 코딩 추론이 얼마나 남는지를 봅니다.](/assets/images/qwen4-35b-a3b-gsq-rco-quant-fig-io.webp)
*빌드별 돌려주는 값. 같은 BF16 입력에 비트 예산을 달리하면 12GB 빌드(복구 96.8%)와 99.6% 빌드(on-GPU 14.03GB)가 각각 나옵니다.*

on-GPU 69.06GB라는 베이스 수치는 별도 산술로 읽어야 합니다. 57B 전체가 아닙니다. 토큰 임베딩을 제외한 코어 가중치(약 34.53B)를 BF16(가중치당 2바이트)으로 둔 값입니다(34.53 × 2 = 69.06). PLE와 임베딩 테이블은 이 숫자 밖에 있고, oMLX 경로는 이 테이블을 SSD로 빼서 돌립니다. 그래서 "12GB"는 **서빙의 전체 footprint가 아니라 코어 가중치의 footprint**입니다.

## 쉽게 말하면

GSQ-RCO는 16비트 오디오 CD를 MP3로 돌리는 방식과 같습니다. 그냥 파일만 작게 줄이면, 귀에 잘 안 들리는 성분을 무작정 자릅니다. GSQ-RCO는 먼저 **어느 밴드가 중요한지**를 잽니다(imatrix). 그리고 밴드마다 다른 압축률을 씁니다(GSQ). 마지막으로 **정해진 파일 크기**(3.25bpw) 안에서 원음을 최대한 남기도록 전체를 조율합니다(RCO). 원음 보존률이 99.6%라는 말은, 그 파일이 원곡과 거의 들리지 않을 만큼 비슷하다는 뜻입니다.

이 비유를 끝까지 씁니다. "12GB 이하"는 같은 트랙의 **더 작은 파일**(2.75bpw) 버전이고, 그 파일의 보존률은 96.8%입니다. "99.6%"는 **그보다 큰 파일**(3.25bpw)이 원음을 얼마나 남겼는지를 잰 값입니다. 파일 크기와 보존률은 같은 축이 아닙니다. 트레이드오프를 이르는 축입니다.

## ThakiCloud 제품에서 이 양자화가 들어가는 자리

ai-platform 렌즈에서 이 카드가 주는 것은 서빙 메타데이터의 모양입니다. 첫째, **양자화 래더를 등급별로 등록**할 수 있게 됩니다. 모델 등록소에 "이 빌드는 몇 bpw이고, on-GPU 몇 GB이고, BF16 대비 몇 %인지"를 1급 필드로 두면, 고객이 하드웨어를 골랐을 때 맞는 빌드를 자동으로 제시할 수 있습니다. 이 카드가 바로 그 형식의 표를 이미 보여 줍니다.

둘째, **on-GPU와 파일 크기를 구분하는 것**이 용량 계획에 실질적입니다. 파일 크기는 15.54GB인데 on-GPU는 14.03GB이고, 둘 다 코어 가중치 기준입니다. 임베딩이 메모리에 잔존하면 실제 서빙 footprint는 이보다 커집니다. 서빙 플랫폼의 사이징은 파일 크기가 아니라 on-GPU, 그리고 임베딩을 어디에 두느냐(메모리 vs SSD)로 해야 합니다.

셋째, **12GB 티어**는 온프렘·엣지의 경계가 됩니다. 코어 가중치가 12GB 아래로 들어가면 기존 워크스테이션 카드에서도 플래그십 MoE의 96.8%를 서빙할 수 있습니다. self-hosting에서 "어떤 카드로 무엇을 서빙할 것인가"의 선택지가 한 줄 늘어나는 것입니다.

Paxis 렌즈에서는 실행 경제성입니다. 코어 가중치 12~14GB면 에이전트 워크로드의 모델 티어를 샌드박스·엣지에 둘 수 있습니다. Paxis는 ThakiCloud의 Agent-Native Cloud로, 스킬과 도구를 격리 샌드박스에서 실행하고 모든 행동을 정책 게이트와 감사로그로 통과시킵니다. 이 양자화가 바꿔 주는 것은, 그 샌드박스에 들어가는 모델의 **하드웨어 하한**입니다. 모델 하한이 내려가면, 같은 워크플로가 더 싼 노드에서 도는 실행 경제성이 생깁니다.

## 실행 전에 알아둘 세 가지

첫째, **복구율은 카드의 자기 보고 지표**입니다. task avg이 BF16 대비 몇 %인지를 나타내는 집계치이고, 그보다 각 태스크(AIME25·GPQA-D·LCB v6)의 퍼센트가 더 중요합니다. IQ3_XXS에서 AIME25는 베이스와 0.33 차이인데, GPQA-D는 87.54로 베이스(88.72)보다 1.18 낮고, LCB v6는 71.24로 오히려 0.38 높습니다. 평균 99.6% 뒤에 이런 편차가 숨어 있습니다.

둘째, **"12GB"는 코어 가중치의 footprint**입니다. on-GPU 숫자는 토큰 임베딩과 PLE 테이블을 뺀 값입니다. 이 테이블이 메모리에 잔존하면 전체 서빙 footprint는 더 커지고, oMLX처럼 SSD로 빼는 경로를 고르면 다시 달라집니다. "12GB 카드에서 돌린다"는 말을 인용할 때는, 이 12GB가 무엇을 포함하고 무엇을 뺀 숫자인지부터 명시해야 합니다.

셋째, **이 수치는 llama.cpp GGUF 경로**입니다. GSQ-RCO GGUF는 로컬·엣지 추론에 최적화된 형식이고, H200에서 vLLM·SGLang으로 서빙하는 데이터센터 경로는 다른 양자화(FP8·BF16)를 씁니다. 베이스 모델의 데이터센터 서빙 수치는 이전 글에서 다룬 바 있고, 이 글의 99.6%는 그 경로의 99.6%가 아닙니다.

## 끝으로

GSQ-RCO가 보여주는 것은 "12GB에서 99%"가 아닙니다. 같은 트랙의 파일 크기를 바꾸면 보존률이 어떻게 바뀌는지를, 두 기법(GSQ가 그리드를 배우고 RCO가 예산을 지킨다)으로 수치로 나눠 보여주는 것입니다. 12GB 이하로 가려면 96.8%, 99.6%를 유지하려면 on-GPU 14GB. 이 트레이드오프를 숫자로 확인해야, 자기 카드에 맞는 빌드를 고를 수 있습니다.

오늘 할 수 있는 첫 실험은 하나입니다. IQ3_XXS(3.25bpw) GGUF를 받아, 12~16GB 카드에서 llama.cpp로 서빙한 뒤 task avg과 첫 토큰 지연을 스스로 재는 것입니다. 그 수치가 자기 용량 계획 안에 들어오면, 다음 세대 플래그십 MoE를 자기 하드웨어로 서빙할지 말지는 더 이상 헤드라인을 믿을 필요가 없습니다.

- 모델카드: [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) (Apache-2.0)
- 공개: [Michael Helcig @mhelcig](https://x.com/mhelcig/status/2129493071955972108)
- GSQ: [GSQ: Highly-Accurate Low-Precision Scalar Quantization for LLMs via Gumbel-Softmax Sampling](https://arxiv.org/abs/2604.18556)
- RCO: [Model Compression with Exact Budget Constraints via Riemannian Manifolds](https://arxiv.org/abs/2605.00649)
- 베이스 모델: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)