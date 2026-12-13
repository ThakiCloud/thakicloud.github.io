---
title: "개발 평가 +11.2%p, 봉인 평가 +4.0%p: Paxis 코딩 에이전트 어댑터 2종 공개"
seo_title: "Thaki-Paxis-Super-27B-GSPO-v0.1 · Thaki-Paxis-Lite-27B-RFT-v0.1: Qwen3.8-27B 코딩 에이전트 LoRA 봉인 평가 결과"
seo_description: "Qwen3.8-27B 위의 코딩 에이전트 LoRA 2종을 공개했습니다. GSPO 강화학습 어댑터는 개발 평가에서 +11.2%p였지만 사전등록 봉인 평가에서는 +4.0%p로 우월 기준을 넘지 못했고 비열등만 통과했습니다. rank 32 경량 어댑터는 base 37.0%를 72.7%로 올렸지만 출발점인 HF Super보다 낮습니다."
excerpt: "Qwen3.8-27B 위의 코딩 에이전트 LoRA 2종을 공개했습니다. GSPO 강화학습 어댑터는 개발 평가에서 +11.2%p였지만 사전등록 봉인 평가에서는 +4.0%p로 우월 기준을 넘지 못했고 비열등만 통과했습니다. rank 32 경량 어댑터는 base 37.0%를 72.7%로 올렸지만 출발점인 HF Super보다 낮습니다."
date: 2026-12-13
tags:
  - coding-agent
  - tool-calling
  - lora
  - reinforcement-learning
  - gspo
  - rejection-sampling-fine-tuning
  - pre-registration
  - vllm
  - qwen
  - paxis
permalink: /ko/research/thaki-paxis-adapters-super-gspo-lite-rft/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thaki-paxis-adapters-super-gspo-lite-rft/"
---

코딩 에이전트에 강화학습을 붙여 보려는 분, 공개 LoRA 어댑터를 받아 vLLM 에 올리려는 분, 그리고 "개발 셋에서 잘 나왔다"는 수치를 얼마나 믿어야 할지 판단해야 하는 분을 위해 쓴 글입니다. 결론부터 말씀드리면 개발 평가에서 +11.2%p였던 강화학습 효과는 사전에 등록해 둔 봉인 평가 100과제에서 +4.0%p로 줄었고 우월하다고 말할 수 있는 기준은 넘지 못했습니다. 주장할 수 있는 것은 "출발점보다 나쁘지 않다(비열등)"까지입니다.

다키클라우드는 2026년 12월 13일 Qwen3.8-27B 위의 LoRA 어댑터 두 개를 Hugging Face 에 공개했습니다. 하나는 공개 어댑터 HF Super 에 GSPO 강화학습을 더한 rank 96 모델이고 다른 하나는 HF Super 가 성공한 궤적만 모아 지도학습한 rank 32 경량 모델입니다. 둘 다 격리된 샌드박스에서 도구를 불러 파이썬 라이브러리의 버그를 고치는 에이전트용입니다.

이 글에서는 두 모델이 무엇인지, 봉인 평가에서 어떤 숫자가 나왔는지, 그 숫자가 왜 개발 평가보다 작은지, 그리고 vLLM 에 올릴 때 경고 없이 base 모델로 돌아가 버리는 함정을 차례로 다룹니다.

- 컬렉션: [Thaki Paxis Adapters](https://huggingface.co/collections/ThakiCloud/thaki-paxis-adapters-6b1df7761be747ba0bffaa0b)
- [ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1)
- [ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1)

![Thaki-Paxis-Super-27B-GSPO-v0.1 · Thaki-Paxis-Lite-27B-RFT-v0.1](/assets/images/thaki-paxis-adapters-super-gspo-lite-rft-fig-title.webp)
*Thaki-Paxis-Super-27B-GSPO-v0.1 · Thaki-Paxis-Lite-27B-RFT-v0.1*

## 두 어댑터는 같은 과제를 다른 방식으로 배웠습니다

과제는 하나입니다. 파이썬 라이브러리에 일부러 넣은 버그를 에이전트가 `bash`, `read_file`, `write_file`, `claim` 네 도구로 찾아 고칩니다. `claim` 은 "다 고쳤다"고 선언하는 도구입니다. 성공 여부는 에이전트가 볼 수 없는 숨은 테스트가 정합니다. 학습과 평가에 쓴 과제는 MIT·BSD·Apache-2.0 라이선스의 공개 파이썬 라이브러리로 만들었고 사내 데이터나 고객 데이터는 쓰지 않았습니다.

![에이전트는 도구를 불러 버그를 고치고 claim 으로 완료를 선언합니다. 성공 여부는 숨은 테스트가 정하고, 실패했는데 완료를 주장하면 거짓 완료로 셉니다.](/assets/images/thaki-paxis-adapters-super-gspo-lite-rft-fig-io.webp)
*에이전트는 도구를 불러 버그를 고치고 claim 으로 완료를 선언합니다. 성공 여부는 숨은 테스트가 정하고, 실패했는데 완료를 주장하면 거짓 완료로 셉니다. 그림 속 메시지는 저장소 예시 클라이언트의 문장이고 판정 흐름은 설명용입니다.*

출발점은 공개 어댑터 [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)(이 글에서는 HF Super 로 부릅니다, revision `3358a715`, Apache-2.0)입니다. 두 모델은 여기서 서로 다른 길로 갈라졌습니다.

```mermaid
flowchart TB
  B["Qwen3.8-27B base<br/>봉인 평가 37.0%"]
  S["HF Super 어댑터<br/>rank 96 · 77.3%"]
  G["GSPO 강화학습<br/>24회 반복 · 4과제 × 8롤아웃"]
  T["HF Super 성공 궤적 485개<br/>검증용 30개 별도"]
  SG["Super-27B-GSPO-v0.1<br/>rank 96 · 81.3%"]
  LR["Lite-27B-RFT-v0.1<br/>rank 32 · 72.7%"]
  B --> S
  S --> G --> SG
  S --> T
  B --> LR
  T -. 지도학습 데이터 .-> LR
```

**Super-27B-GSPO-v0.1** 은 HF Super 를 그대로 이어받아 실제 실행 환경에서 강화학습을 더 했습니다. GSPO(Group Sequence Policy Optimization)는 같은 과제에서 여러 번 굴린 결과를 묶어 서로 비교하고, 토큰 단위가 아니라 시퀀스 단위로 정책을 고치는 방식입니다. 모델 카드에 적힌 설정은 다음과 같습니다.

- 24회 반복, 반복마다 4과제 × 8롤아웃, 학습률 2e-5, clip 범위 [0.8, 1.28], 에피소드 단위 가중치
- 보상: 숨은 테스트를 통과하면 성공. 통과하지 못했는데 `claim` 으로 완료를 주장하면 0.25를 깎습니다.
- 대상 모듈 256개(`q/k/v/o/gate/up/down_proj`), rank 96, alpha 192

**Lite-27B-RFT-v0.1** 은 이름의 RFT 가 가리키듯 거절 표집 미세조정(rejection sampling fine-tuning) 방식입니다. 교사 모델을 여러 번 돌려 성공한 궤적만 남기고, 그 궤적으로 지도학습을 합니다. 강화학습은 아직 하지 않았습니다.

- HF Super 가 만든 성공 궤적 485개로 base 에서 바로 학습(검증용 30개 별도)
- 손실은 어시스턴트 턴에만 걸었습니다.
- Mamba 투영층을 포함한 모든 선형층 496개 모듈에 LoRA, rank 32, alpha 64, dropout 0.05, 학습률 1e-4
- 3에포크 중 검증 NLL 이 가장 낮았던 1에포크를 골랐습니다.

어댑터 파일 크기는 Lite 가 Super 의 절반 정도입니다.

## 봉인 평가에서 GSPO 는 +4.0%p, 우월 기준에는 못 미쳤습니다

봉인 평가는 학습을 시작하기 전에 과제 목록, 판정 기준, 판정 코드를 고정해 둔 평가입니다. 결과를 보고 기준을 바꿀 수 없도록 묶어 두기 때문에 "봉인"이라고 부릅니다. 이번에는 30개 저장소에서 뽑은 100과제를 모델마다 4번씩, 즉 400 에피소드를 돌렸습니다. 공통 조건은 BF16 base + LoRA, thinking off, temperature 0.8, 도구 호출 최대 20턴, vLLM 0.29.0 입니다.

![Super-GSPO 가 가장 높지만 HF Super 와의 차 +4.0%p 는 사전에 정한 우월 기준(+5%p, CI 하한 > 0)에 못 미칩니다. Lite 는 base 의 두 배 가까이지만 HF Super 보다 낮습니다.](/assets/images/thaki-paxis-adapters-super-gspo-lite-rft-fig-bars.webp)
*Super-GSPO 가 가장 높지만 HF Super 와의 차 +4.0%p 는 사전에 정한 우월 기준(+5%p, CI 하한 > 0)에 못 미칩니다. Lite 는 base 의 두 배 가까이지만 HF Super 보다 낮습니다.*

Super-GSPO 는 325/400(81.3%), 출발점 HF Super 는 309/400(77.3%)였습니다. 같은 과제끼리 짝지어 비교한 차이는 +4.0%p 이고 95% 신뢰구간은 과제 단위 부트스트랩으로 [−1.0, +9.0], 저장소 단위로 묶어 다시 뽑으면 [−1.2, +9.0] 입니다.

사전등록한 우월 기준은 "평균 차 +5%p 이상, 그리고 두 신뢰구간 하한이 모두 0보다 큼"이었습니다. 평균도 모자라고 하한도 0 아래라서 두 조건 모두 통과하지 못했습니다. 미리 정해 둔 다른 두 조건, 즉 −5%p 여유를 둔 비열등 기준과 행동 지표 점검은 통과했습니다. 그래서 이 모델에 대해 저희가 할 수 있는 말은 "HF Super 보다 나쁘지 않다"이고 "HF Super 보다 낫다"는 아닙니다.

평가 도중 샌드박스가 시작되지 않은 에피소드 3개는 같은 평가기와 같은 시드로 다시 돌렸습니다. 다시 돌릴 때는 동시 요청 수를 낮췄고 원래 결과는 지우지 않고 병합본을 따로 만들었습니다.

## 개발 평가의 +11.2%p 는 봉인 평가에서 재현되지 않았습니다

학습하는 동안에는 40과제(160 에피소드) 개발 셋을 계속 봤습니다. 여기서 Super-GSPO 는 88.1%, HF Super 는 76.9%로 차이가 +11.2%p 였습니다. 봉인 평가의 +4.0%p 와 비교하면 세 배 가까운 차이입니다.

이유를 하나로 단정할 수는 없지만 구조적으로 예상할 수 있는 결과입니다. 개발 셋은 체크포인트를 고르고 설정을 바꿀 때마다 들여다본 데이터입니다. 여러 번 보고 고른 숫자는 그 40과제에 맞춰진 몫을 포함합니다. 그래서 모델 카드에도 개발 셋 수치는 "탐색용, 여러 번 들여다봄"이라고 표시했고 판단에는 봉인 수치를 쓰라고 적었습니다.

평가 저장소 일부가 학습 쪽과 겹친 것이 차이를 만들었는지도 따로 확인했습니다. 레포 원장에 남긴 민감도 분석을 보면 겹칠 가능성이 있는 저장소 6개를 빼고 남은 78과제에서도 차이는 +3.8%p 로 전체(+4.0%p)와 비슷했습니다. 겹친 저장소가 차이를 끌어올린 것으로 보이지는 않습니다. 다만 이 분석은 보조 자료이고 판정을 바꾸지 않습니다.

이 경험에서 저희가 얻은 교훈은 단순합니다. 개발 셋 수치는 방향을 잡는 데 쓰고 공개 문구에는 봉인 수치만 씁니다. 이번 100과제도 이제 결과를 봤으므로 다음 모델의 우월성을 주장할 때는 새 봉인 세트를 만들어야 합니다.

## 거짓 완료는 줄고 성공당 토큰은 11% 늘었습니다

성공률만 보면 놓치는 것이 있어서 행동 지표도 함께 쟀습니다. 거짓 완료는 `claim` 으로 완료를 주장했는데 숨은 테스트에서 실패한 경우입니다. 에이전트가 사람에게 "끝났습니다"라고 보고했는데 실제로는 고쳐지지 않은 상황이라 운영에서는 성공률만큼 중요합니다.

| 지표 | Qwen3.8-27B base | Lite-RFT v0.1 | HF Super | Super-GSPO v0.1 |
|---|---|---|---|---|
| 성공률 | 37.0% (148/400) | 72.7% (290/399) | 77.3% (309/400) | 81.3% (325/400) |
| 거짓 완료 | 39.0% | 22.3% | 17.3% | 13.0% |
| 에피소드당 도구 호출 | 19.1 | 9.8 | 9.8 | 10.7 |
| 성공 1건당 총 토큰 | 232k | 54k | 54k | 60k |

Super-GSPO 는 거짓 완료를 17.3%에서 13.0%로 줄였습니다. 보상에 거짓 완료 감점 0.25를 넣은 것과 방향이 맞습니다. 대신 에피소드당 도구 호출이 9.8회에서 10.7회로 늘었고 성공 1건을 얻는 데 드는 토큰이 54k에서 60k로 약 11% 늘었습니다. 더 오래 확인하고 끝내는 쪽으로 움직였다고 읽을 수 있지만 토큰 비용으로 보면 공짜가 아닙니다. 성공률 +4.0%p 와 토큰 +11% 중 무엇을 더 무겁게 볼지는 쓰는 쪽의 비용 구조에 달려 있습니다.

## rank 32 경량 모델은 base 를 크게 넘지만 HF Super 보다 낮습니다

Lite-RFT 는 base 의 37.0%를 72.7%로 올렸습니다. 거짓 완료는 39.0%에서 22.3%로, 성공 1건당 토큰은 232k에서 54k로 줄었습니다. 교사인 HF Super 의 궤적만으로 학습했는데도 도구 호출 횟수(9.8회)와 성공당 토큰(54k)은 교사와 같은 수준이 됐습니다.

그러나 교사를 넘지는 못했습니다. HF Super 와 짝지어 비교한 차이는 −4.6%p, 95% 신뢰구간은 과제 단위 [−9.1, −0.5], 저장소 단위 [−8.3, −1.1] 입니다. 두 구간 모두 0 아래이므로 이 평가 세트에서는 HF Super 보다 낮다고 보는 것이 맞습니다. 거짓 완료도 22.3%로 교사(17.3%)보다 높습니다.

이 비교는 사전등록 연구의 보조 팔이었고 다중비교 보정은 하지 않았습니다. 인프라 문제로 잃은 에피소드 1개는 다시 돌리지 않아 분모가 399입니다.

Lite 를 따로 공개한 이유는 크기입니다. 어댑터 파일이 Super 의 절반 정도라서 한 base 위에 여러 어댑터를 올려 두는 서빙에 부담이 적습니다. 지금 버전은 강화학습을 거치지 않은 단계라는 점을 카드에도 적었습니다.

## vLLM 에서 키 이름이 틀리면 경고 없이 base 모델이 답합니다

공개 저장소에는 같은 텐서를 키 이름만 다르게 담은 파일이 두 벌 있습니다.

| 경로 | 키 배치 | 쓰는 곳 |
|---|---|---|
| `adapter_model.safetensors` (루트) | `...model.language_model.layers...` | vLLM, `Qwen3_5ForConditionalGeneration`. 평가에 쓴 배치입니다. |
| `peft-causal-lm/` | `language_model` 없음 | `AutoModelForCausalLM` + PEFT |
| `serve/` | | vLLM 실행 스크립트와 클라이언트 예시 |
| `checksums.sha256` | | 파일 체크섬 |

vLLM 은 Qwen3.8-27B 를 `Qwen3_5ForConditionalGeneration` 클래스로 올리고 이 클래스에서는 모듈 이름 앞에 `language_model` 이 붙습니다. 이 이름이 맞지 않는 어댑터를 넘기면 vLLM 은 해당 LoRA 가중치를 건너뜁니다. 서버는 정상으로 뜨고 요청에 어댑터 이름을 넣어도 응답이 옵니다. 그런데 그 응답은 base 모델이 만든 것입니다. 오류도 경고도 없어서 성능이 이상하게 낮게 나온 뒤에야 알아차리게 됩니다.

![어댑터가 적재된 것처럼 보여도 키 배치가 틀리면 응답은 base 모델이 만듭니다. vLLM 에는 루트의 language_model 배치를, PEFT 에는 peft-causal-lm/ 을 씁니다.](/assets/images/thaki-paxis-adapters-super-gspo-lite-rft-fig-arch.webp)
*어댑터가 적재된 것처럼 보여도 키 배치가 틀리면 응답은 base 모델이 만듭니다. vLLM 에는 루트의 language_model 배치를, PEFT 에는 peft-causal-lm/ 을 씁니다.*

이 함정은 이 어댑터만의 문제가 아닙니다. 하이브리드·멀티모달 구조 모델에 LoRA 를 올릴 때는 다음 두 가지를 확인하는 습관이 도움이 됩니다.

1. 서빙 전에 어댑터 파일의 키 이름을 직접 출력해 보고 vLLM 이 올리는 모델 클래스의 모듈 이름과 앞부분이 맞는지 봅니다.
2. 서빙 후에는 같은 프롬프트를 temperature 0 으로 base 이름과 어댑터 이름에 각각 보내 응답이 실제로 다른지 확인합니다.

키 이름은 아래처럼 확인할 수 있습니다.

```python
from safetensors import safe_open

with safe_open("paxis-adapter/adapter_model.safetensors", "pt") as f:
    keys = list(f.keys())
print(len(keys))
print(keys[:3])  # vLLM 용이면 'model.language_model.layers' 가 들어 있어야 합니다
```

## 실행은 저장소의 스크립트 그대로 하면 됩니다

평가와 같은 조건으로 띄우려면 저장소에 들어 있는 스크립트를 쓰시면 됩니다. vLLM 0.29.0 기준입니다.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

`serve_vllm.sh` 는 base 를 `base` 라는 이름으로, 어댑터를 `paxis` 라는 이름으로 올립니다. `--enable-lora --max-loras 4 --max-lora-rank 128` 로 LoRA 를 켜고 도구 호출 파서는 `qwen3_coder` 를 씁니다. 예시 클라이언트는 평가와 같이 thinking off(`enable_thinking: False`), temperature 0.8 로 `bash` 도구 하나를 넘겨 호출합니다. Lite 를 쓰려면 저장소 이름만 `ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1` 로 바꾸면 됩니다.

## Paxis 에서는 거짓 완료가 성공률만큼 중요합니다

Paxis 는 다키클라우드의 에이전트 플랫폼입니다. 스킬·도구·정책·감사 로그를 일급 리소스로 다루고 에이전트 작업을 샌드박스에서 격리해 실행합니다. 이번 어댑터의 과제 형태(격리된 샌드박스, 도구 호출, 숨은 테스트로 판정)는 Paxis 가 에이전트 작업을 돌리는 방식과 닮았습니다.

이 환경에서 거짓 완료는 단순한 오답보다 비쌉니다. 에이전트가 "완료"라고 보고하면 다음 단계가 그 보고를 믿고 움직이기 때문입니다. 이번 학습에서 보상에 거짓 완료 감점을 넣고 봉인 평가에서도 성공률과 따로 보고한 것은 이 때문입니다. 성공률 차이는 우월 기준에 못 미쳤지만 거짓 완료가 17.3%에서 13.0%로 내려간 것은 이 설계가 의도한 방향입니다.

LoRA 형태라는 점도 운영에 유리합니다. base 하나를 띄워 두고 과제에 따라 어댑터를 바꿔 끼우면 모델마다 GPU 를 따로 잡지 않아도 됩니다. 실행 스크립트가 `--max-loras 4` 로 여러 어댑터를 받을 수 있게 되어 있는 이유입니다.

## 쓰기 전에 알아둘 다섯 가지

- **평가 범위가 좁습니다.** 파이썬 버그 수정 과제에서만 쟀습니다. 다른 언어, 긴 작업, 대화 품질, 안전성에 대해서는 아무것도 주장하지 않습니다.
- **BF16 base 에서만 평가했습니다.** NVFP4 를 비롯한 양자화 서빙은 평가하지 않았습니다. thinking 을 켠 상태도 평가하지 않았습니다.
- **오염 가능성이 남아 있습니다.** HF Super 는 공개 에이전트 과제 셋으로 학습했으므로 평가 저장소 일부를 이미 봤을 수 있습니다. Lite 는 그 HF Super 의 궤적으로 학습했으니 같은 문제를 물려받습니다.
- **동시 요청에서 출력이 달라질 수 있습니다.** 이 하이브리드 구조에 LoRA 를 올려 vLLM 으로 돌렸을 때, 동시 요청과 순차 요청의 출력이 다른 현상을 관찰했습니다. Lite 는 Mamba 층까지 LoRA 를 걸었습니다. 재시도한 에피소드 3개도 동시 요청 수를 낮춰 돌렸기 때문에 원래 조건과 완전히 같다고 보장할 수는 없습니다.
- **공개본 재적재 확인은 아직 진행 중입니다.** 공개한 파일을 새로 내려받아 GPU 에서 다시 올려 보는 확인은 아직 끝나지 않았습니다. 모델 카드의 수치는 평가 시점의 어댑터로 잰 것입니다.

## 끝으로

이번 공개의 핵심 숫자는 +11.2%p 가 아니라 +4.0%p 입니다. GSPO 어댑터는 사전등록한 봉인 평가에서 HF Super 대비 비열등을 통과했지만 우월성은 입증하지 못했고 거짓 완료를 줄이는 대신 성공당 토큰을 11% 더 씁니다. rank 32 Lite 는 base 를 크게 넘어서지만 교사인 HF Super 보다 낮습니다.

직접 써 보신다면 먼저 `serve_vllm.sh` 로 띄운 뒤, 같은 프롬프트를 temperature 0 으로 `base` 와 `paxis` 에 보내 응답이 다른지부터 확인하시길 권합니다. 이 확인 하나가 "base 모델을 어댑터로 착각한 평가"를 막아 줍니다. 코딩 에이전트 하네스 구조에 관심이 있으시면 [Harness Engineering 논문 리뷰](/tech-blog/ko/research/harness-engineering-coding-agents/)도 함께 읽어 보시기 바랍니다.

## 출처와 라이선스

- 모델 카드: [Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1) · [Lite-27B-RFT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1)
- 두 어댑터 모두 Apache-2.0 입니다. [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)(Apache-2.0)와 [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)(Apache-2.0)에서 파생했습니다. 자세한 고지는 각 저장소의 `NOTICE` 에 있습니다.
- 학습·평가 과제는 MIT·BSD·Apache-2.0 공개 파이썬 라이브러리로 만들었습니다. 사내 데이터와 고객 데이터는 쓰지 않았습니다.
