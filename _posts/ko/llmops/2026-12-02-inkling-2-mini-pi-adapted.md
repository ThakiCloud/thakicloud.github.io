---
title: "자기 사무실에서 일하는 속도를 배운 모델: Inkling-2-Mini-pi-adapted"
seo_title: "Inkling-2-Mini-pi-adapted: 에이전트 하네스에 맞춘 RL LoRA 어댑터"
seo_description: "Hugging Face가 pi 코딩 에이전트에 맞춘 LoRA 어댑터를 공개했습니다. 같은 1시간 예산에서 Terminal-Bench 2.1 pass@3가 56.2%에서 70.8%로 올랐고, 툴 호출은 22~33% 줄었습니다. UltraTerminal 2,597개 RL 환경과 AsyncGRPO 훈련 레시피까지 정리했습니다."
excerpt: "베이스 모델 가중치는 동결한 채, 그 모델이 실제로 일하는 에이전트 하네스 안에서 RL로 훈련한 LoRA 어댑터가 나왔습니다. 같은 시간 예산에서 점수는 오르고 툴 호출은 줄었습니다. 올랐지만 똑똑해지진 않았다는 점도 함께 기록합니다."
date: 2026-12-02
lang: ko
tags:
  - harness-adapter
  - rl
  - grpo
  - lora
  - terminal-bench
  - agent
  - pi
  - inkling
permalink: /ko/llmops/inkling-2-mini-pi-adapted/
categories: [llmops, product]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/inkling-2-mini-pi-adapted/"
---

![Inkling-2-Mini-pi-adapted 공개 요약입니다. 같은 1시간 예산에서 pass@3가 56.2%에서 70.8%로 올랐고 툴 호출은 22~33% 줄었습니다.](/assets/images/posts/llmops/inkling-2-mini-pi-adapted/inkling-2-mini-pi-adapted-fig-title.webp)
*Inkling-2-Mini-pi-adapted 공개 요약 · 같은 정확도, 더 적은 일*

오픈 모델을 코딩 에이전트에서 돌리다 보면 같은 고민을 하게 됩니다. 작업 하나에 드는 시간과 토큰이 생각보다 크고, 모델을 바꾸자니 일반 성능에서는 아깝다는 말입니다. 이 글은 그 고민을 하는 팀을 위한 것입니다. 결론부터 말하면, 베이스 모델 가중치를 하나도 건드리지 않고 그 모델이 실제로 일하는 환경 안에서 RL(강화학습)로 훈련한 얇은 어댑터 하나면 같은 1시간 예산에서 pass@3를 14.6포인트 올리고 툴 호출을 22~33% 줄일 수 있습니다.

주인공은 2026년 11월 30일 Hugging Face의 harness-hub 조직이 공개한 LoRA 어댑터 Inkling-2-Mini-pi-adapted입니다. 베이스는 thinkingmachines의 Inkling-2-Mini이고, pi 코딩 에이전트의 기본 환경에 맞춘 버전입니다. 모델과 함께 학습 데이터(UltraTerminal)·훈련 레시피·평가 트라우제토리를 전부 공개했습니다. 이 글은 모델 카드, 데이터셋 카드, Hugging Face 방법론 블로그라는 실제 소스 세 개를 근거로 그 내용을 뜯어 봅니다.

## 쉽게 말하면, 회사 단축키를 외운 신입

신입 사원은 일반 능력은 훌륭한데 첫 주는 사무실 단축키에 사라집니다. 프린터 위치, 파일 명명 규칙, 보고서 받는 사람. 같은 회사에서 10년 일한 선배는 바로 일합니다. 회사 단축키를 외웠기 때문입니다.

하네스 어댑터(harness adapter)가 모델 버전으로 하면 바로 이것입니다. 하네스(harness)는 모델이 일하는 환경을 말합니다. 코딩 에이전트, 툴 호출 방식, 검증 절차까지 포함합니다. 베이스 모델은 여러 하네스, 여러 과제의 평균을 겨냥해 훈련됩니다. 그래서 특정 사무실에서 일할 때 쓸 데 없이 토큰을 쓰고 툴을 부릅니다. 어댑터는 그 사무실 단축키를 모델이 외우게 하는 얇은 층입니다.

Hugging Face 블로그의 한 줄 요약은 "모델은 모든 하네스와 모든 과제에 대해 완전히 최적화되어 있지 않다"는 것입니다. 그래서 모델과 하네스를 결합할 때 성능과 효율이 테이블 위에 남겨진다는 것이 핵심 주장입니다. RL로 하네스 어댑터를 훈련하면 자기 모델, 자기 하네스, 자기 과제 조합에 맞춘 모델을 만들 수 있다는 것입니다.

![일반 모델 그대로와 하네스 어댑터가 붙은 모델이 과제를 푸는 경로 차이입니다. 베이스 가중치는 동결된 채 RL로 하네스 적응을 학습합니다.](/assets/images/posts/llmops/inkling-2-mini-pi-adapted/inkling-2-mini-pi-adapted-fig-arch.webp)
*일반 모델 그대로 vs 하네스 어댑터 · 툴 호출 22~33% 감소, 타임아웃 124→67회*

## 같은 점수, 60분이 아니라 25분

모델 카드의 결과를 숫자로 보면 이렇습니다. Terminal-Bench 2.1에서 과제당 1시간 예산을 주면 avg@3가 44.2%에서 56.9%로, pass@3가 56.2%에서 70.8%로 올라갑니다. 95% 페어드 신뢰구간은 각각 +12.7 ± 6.4, +14.6 ± 8.0으로 0을 배제합니다. 카드는 이 1시간 결과만 유의하다고 명시합니다.

![Terminal-Bench 2.1 1시간 예산 기준 avg@3와 pass@3 비교입니다. 어댑터가 12.7, 14.6포인트 높습니다.](/assets/images/posts/llmops/inkling-2-mini-pi-adapted/inkling-2-mini-pi-adapted-fig-bars.webp)
*Terminal-Bench 2.1 · 1시간 예산, avg@3 / pass@3 (모델 카드 공개 수치)*

더 직관적인 서사는 도달 시간입니다. 어댑터는 베이스 모델이 60분 타임아웃 끝에 만드는 최종 pass@3 수준을 25분 만에 만듭니다. 같은 정확도에 도달하는 시간이 2.4배 빨라진 것입니다. 예산이 넉넉해지면 이야기가 달라집니다. 4시간 예산에서는 avg@3가 58.1%에서 61.0%로만 올라(+3.0 ± 4.7, 유의하지 않음) pass@3도 69.7%에서 73.0%로만 상승합니다(+3.4 ± 7.3). 1시간에서 타임아웃된 시도가 4시간을 주면 베이스가 다시 풀기 때문입니다. 컨텍스트를 256k로 늘리고 4시간을 주면 정확도는 사실상 동급(avg@3 57.3 vs 56.2)이고, 어댑터의 중위 풀이 시간은 12분에서 8분으로(−36%) 줄어듭니다.

즉 어댑터는 무제한 시간에서는 똑똑해지지 않습니다. 값어치가 있는 곳은 시간·컴퓨트 예산이 있는 현장입니다. 실제 마감, 크론 스케줄, 비용 상한이 있는 에이전트 워크로드입니다.

## 올랐지만 똑똑해지진 않았다

1시간 상승의 출처를 카드는 세 갈래로 분리합니다. 첫째, 상승은 55개 medium 난이도 과제에서(+14.5 ± 8.3) 나오고 hard 과제는 +6.7 ± 9.6으로 노이즈 안에 있습니다. 둘째, 에이전트 타임아웃이 267회 시도 중 124회에서 67회로 줄었습니다. 셋째, pass@3 기준으로 어댑터만 푼 과제가 14개, 베이스만 푼 과제는 1개입니다.

Hugging Face 블로그는 학습 내용을 더 짧게 압축합니다. "모델이 덜 추론하고, 툴을 덜 부르고, 첫 시도에서 더 잘합니다." 같은 과제를 푸는 데 드는 툴 호출이 22%(Terminal-Bench 2.1)·33%(SWE-bench Pro hard), 출력 토큰이 38%·40% 줄었습니다. SWE-bench Pro는 실제 저장소를 대상으로 한 소프트웨어 엔지니어링 벤치마크이며, hard 51개는 그중 풀이가 확인된 어려운 하위집합입니다. 이 하위집합(2시간, 1회)에서는 66.7%에서 70.6%로(+3.9 ± 14.5, 유의 범위 아님) 올라갑니다.

![두 모델이 모두 푼 Terminal-Bench 4.1 과제 하나(embedding-drift-monitor)의 실측 예시입니다. 툴 호출 45→16회, 35→19분.](/assets/images/posts/llmops/inkling-2-mini-pi-adapted/inkling-2-mini-pi-adapted-fig-io.webp)
*과제 한 건의 입출력 · 툴 호출 45→16회, 출력 토큰 78.7k→18.4k, 소요 35→19분*

이 예시는 카드 스스로 "전형적인 케이스가 아니라 일러스트"라고 밝힙니다. 같은 과제 6회 시도로 보면 베이스가 5번, 어댑터가 3번 씁니다. 개별 과제는 뒤집히지만, 스위트 전체에서는 툴 호출·토큰·타임아웃 축소가 일관됩니다.

## 훈련 레시피: 2,597개 환경, 동결된 베이스, LoRA

레시피는 세 층으로 나뉩니다. 첫째, 환경. UltraTerminal이라는 2,597개 실행 가능 에이전트 작업의 데이터셋입니다. 각 작업은 Harbor 번들로, 작업 지시·샌드박스 환경·비공개 채점기·참고 풀이가 함께 들어 있습니다. 둘째, 하네스. 훈련은 합성 프롬프트가 아니라 pi 코딩 에이전트 안에서 실제로 일어납니다. 모델은 진짜 툴 호출을 보내고, 진짜 환경 상태를 보고, 채점기에 점수를 받습니다. 셋째, 최적화. TRL의 AsyncGRPO를 씁니다. AsyncGRPO는 GRPO(그룹 상대 정책 최적화)의 비동기 버전으로, 한 그룹의 다수 롤아웃을 서로 비교해 상대적 우월도로 보상을 분배합니다. 보상에는 성공 여부에 더해 "효율적인가"가 들어갑니다. 툴을 적게 부르고 토큰을 적게 쓴 해에 보너스가 붙는 구조입니다.

비동기라는 점도 의도적입니다. 에이전트 트라우제토리는 길고, 동기식 GRPO라면 롤아웃이 끝날 때까지 다른 워커가 가만히 기다려야 합니다. AsyncGRPOTrainer는 롤아웃 생성과 가중치 업데이트를 분리해, 실제 하네스 안에서 오래 걸리는 실행을 기다리는 동안 GPU가 놀지 않게 합니다. 하네스 안 RL에서는 이것이 훈련 비용의 큰 축입니다.

```mermaid
flowchart TB
    E["UltraTerminal<br/>2,597개 RL 환경"] --> P["pi 코딩 에이전트<br/>베이스 + LoRA가 과제 실행"]
    P --> V["환경 검증<br/>성공/실패 · 툴 호출 수 · 토큰 수"]
    V --> R{"AsyncGRPO 보상 계산"}
    R -->|"성공 + 효율적인 작업"| U["LoRA 가중치 업데이트<br/>(베이스 모델은 동결)"]
    R -->|"실패 · 남는 작업"| U
    U --> P
```

베이스 모델 가중치는 동결하고 LoRA만 업데이트합니다. 그래서 산출물은 거대한 모델이 아니라 얇은 어댑터입니다. Apache-2.0 라이선스로 공개됐고, PEFT로 로드하거나 베이스에 머지할 수 있습니다. GGUF 변환본도 함께 나와 llama.cpp 환경에서 돌릴 수 있습니다. vLLM 서빙에는 speculative decoding 드래프터로 2.1배 속도 향상을 공개했습니다. 훈련은 B300 GPU에서, 평가는 HF Sandboxes 안에서 같은 조건(temperature 1.0, 컨텍스트 131k, 턴당 출력 32k, 100스텝 상한)에서 베이스와 어댑터를 과제 단위로 페어링해 진행했습니다.

블로그의 다른 결과도 참고할 만합니다. Qwen3.8-27B를 pi 하네스에서 돌리면 pass@1이 39%에서 55%로, 과제당 평균 토큰 사용이 2.9k에서 1.5k로 줄었습니다. 이 레시피는 pi 하나에만 국한하지 않고 Pi·OpenCode·Hermes Agent 세 하네스에 걸쳐 검증했고, 여러 하네스 어댑터를 하나의 슈퍼 어댑터로 머지하는 실험도 포함합니다.

## UltraTerminal: 공개된 2,597개 RL 환경

데이터셋의 구성은 표 하나로 정리할 수 있습니다.

| 스플릿 | 풀 | 작업 수 | 출처 | 기록된 검증 |
|---|---|---:|---|---|
| coding | coding_baseline | 871 | SWE-smith Python 490 · Go 227 · SWE-Gym 130 · Tasksmith 24 (Harbor 변환) | 소스가 quarantine_only 라벨 (training_admissible=false) |
| coding | coding_additions | 14 | Python 10개 프로젝트의 머지된 PR 기반 Tasksmith | 역사적 검증 통과 (참조·no-op·리플레이 컨트롤) |
| cyber | cyber_authorization | 1,000 | Cedar 610 · OpenFGA 390 정책 리뷰 (Apache-2.0 픽스처 기반) | OpenEnv 컨트롤 |
| knowledge_work | knowledge_work | 502 | 계약(MAUD, CUAD) · 금융(FinQA, ConvFinQA, TAT-QA, TAT-DQA, MultiHiertt) · 스프레드시트 · SEC 문서 | 9점 검증 통과 (nine_point_qualified) |
| knowledge_work | business_automation | 210 | 10개 분야 (위탁·이행·현장 서비스·리드 인계·공급사 청구·HR·마케팅·지원 등) | 3테스트 검증 |

비공개 채점기가 붙어 있는 것이 이 데이터셋의 핵심 가치입니다. RL에서는 보상이 검증 가능해야 훈련이 성립하는데, 각 번들이 자기 답을 채점하는 구조라 외부 라벨 없이 보상 신호를 만들 수 있습니다. 전체 라이선스는 mixed-per-task(과제별 소스 라이선스가 다름)입니다. 2,597개 중 9점 검증을 통과한 것은 502개뿐이고, coding 베이스라인 871개는 quarantine_only라 이 데이터셋의 학습 적법성에 주의가 필요합니다. 공개된 검증 기록(validation_record)이 있으므로 어떤 과제가 어떤 기준으로 통과했는지 추적 가능합니다.

## Metis·Paxis 관점에서 읽기

Metis는 모델 서빙과 양자화, 라우팅을 맡는 추론 제품입니다. 하네스 어댑터는 Metis의 서빙 경로에 새로울 것이 없습니다. 베이스 모델을 그대로 서빙하고 LoRA를 얹는 형태이므로 vLLM·GGUF·speculative decoding 어느 경로에서나 같은 방식으로 붙습니다. 변하는 것은 같은 GPU 한 장의 시간당 통과율입니다. 1시간 예산 워크로드에서 pass@3가 14.6포인트 오르고 타임아웃이 절반으로 줄면, 같은 카드로 완수하는 작업 수가 늘어납니다. 서빙 비용 관점에서는 어댑터 하나 값으로 시간 예산을 살 수 있는 셈입니다.

Paxis 관점은 더 직접적입니다. Paxis는 Skills·Tools·Policies·Audit Logs를 일급 리소스로 다루는 에이전트 네이티브 클라우드입니다. 여기에서 "모델 + 하네스" 결합은 선택 사항이 아니라 운영 비용의 단위입니다. 에이전트가 일하는 환경(하네스)과 자주 맡는 과제 분포를 알고 있다면, 하네스 어댑터는 그 분포에 맞춘 모델 커스터마이제이션의 가장 가벼운 경로입니다. 새 모델을 사지 않고, 거대한 데이터를 다시 학습하지도 않고, LoRA 하나면 됩니다.

이 레시피가 Paxis에서 반복 가능해지려면 필요한 것은 "우리 하네스에서 과제를 채점할 환경"입니다. Audit Logs는 이미 그 원재료입니다. 에이전트가 실제로 밟은 트라우제토리, 툴 호출 수, 실패 지점이 기록으로 쌓이면, 그것을 Harbor 번들처럼 실행 가능한 환경으로 변환하는 작업이 시작됩니다. UltraTerminal이 보여 주듯, 채점기가 붙은 샌드박스 환경이 쌓이는 순간 그 환경은 RL의 대상이 됩니다. 모델이 일하는 사무실을 데이터로 복제하는 순간, 그 사무실에 맞는 모델을 만들 수 있다는 것이 이번 공개의 의미입니다.

## 쓰기 전에 알아둘 다섯 가지

첫째, 무제한 시간에서는 똑똑해지지 않습니다. 유의한 상승은 1시간 예산에서만 나오고, 256k 컨텍스트 + 4시간에서는 정확도가 동급입니다. 값어치는 예산이 있는 현장에서만 성립합니다.

둘째, 하네스와 버전에 묶입니다. 이 어댑터는 pi 1.7.0, reasoning effort high 전용입니다. effort none은 이전부터 나온 preview 어댑터가 따로 있고, 다른 하네스에는 다른 어댑터가 필요합니다.

셋째, 버전 민감도를 기억하세요. 카드의 베이스 점수(44.2%)는 공식 Inkling-2-Mini 카드의 71.6%(pi v0.83.0 기준)보다 낮습니다. pi 버전·HF Sandboxes·vLLM nightly 차이 때문입니다. 카드는 "베이스와 어댑터는 이 카드 안에서만 비교하라"고 명시합니다.

넷째, 데이터셋 라이선스가 혼합입니다. mixed-per-task이고, coding 베이스라인 871개는 quarantine_only 라벨이 붙어 있습니다.

다섯째, "정확히 무엇을 배웠는지는 아직 열려 있는 질문"입니다. 블로그가 스스로 남긴 open question이기도 합니다. 덜 추론하고 덜 부르는 것이 효율인지, 아니면 특정 과제의 패턴인지에 대한 해석은 여전히 진행 중입니다.

## 끝으로

에이전트 워크로드에 시간·비용 상한이 있는 팀이라면, "모델 + 하네스" 결합 자체가 이제 최적화 대상입니다. 오늘 할 수 있는 첫 실험은 단순합니다. 자기 하네스에서 대용 과제를 5개 골라 툴 호출 수·출력 토큰·풀이 시간을 baseline으로 재는 것입니다. 그 숫자가 있으면 이 레시피의 기대 효과가 자기 환경의 언어로 환산됩니다.

다만 바로 써보고 싶다면 경로는 열려 있습니다. GGUF 변환본으로 단일 머신에서 시작할 수 있고, reasoning effort none 환경에는 preview 어댑터가 이미 나와 있습니다. 여러 하네스 어댑터를 하나로 합치는 슈퍼 어댑터가 다음에 지켜볼 방향입니다.

사무실 단축키로 돌아가면, 어댑터는 신입을 선배로 만들지 않습니다. 같은 사람이 같은 회사에서 더 빠르고 더 절제 있게 일하게 할 뿐입니다. 다만 마감과 예산이 있는 사무실에서는 그 차이가 전부입니다.

- 모델: [harness-hub/Inkling-2-Mini-pi-adapted](https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted)
- GGUF: [harness-hub/Inkling-2-Mini-pi-adapted-GGUF](https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF)
- 데이터셋: [harness-hub/UltraTerminals](https://huggingface.co/datasets/harness-hub/UltraTerminals)
- 방법론: [Introducing harness adapters (Hugging Face Blog)](https://huggingface.co/blog/harness-adapters-at-scale)
- pi: [github.com/earendil-works/pi](https://github.com/earendil-works/pi)
