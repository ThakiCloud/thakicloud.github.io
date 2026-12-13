---
title: "Thaki-Paxis 코드 수리 어댑터 두 종: 봉인 평가가 확인해 준 것과 확인해 주지 않은 것"
seo_title: "Thaki-Paxis-Super-27B-GSPO-v0.1·Thaki-Paxis-Lite-27B-RFT-v0.1 공개: 봉인 평가 결과와 한계"
seo_description: "Qwen3.8-27B용 버그 수리 에이전트 LoRA 두 종을 공개했습니다. Super GSPO는 봉인 평가 성공률 81.3%로 출발점 HF Super 77.3%보다 4.0pp 높았지만 사전 등록한 우월성 기준은 넘지 못했습니다. rank 32 Lite는 72.7%로 base 37.0%를 크게 앞섰지만 HF Super보다는 낮습니다."
excerpt: "직접 띄운 Qwen3.8-27B로 코드 저장소의 버그를 고치는 에이전트를 돌리는 팀을 위한 글입니다. 공개한 어댑터 두 종의 봉인 평가 수치와, 그 수치가 말해 주지 않는 범위를 함께 정리합니다."
date: 2026-12-13
tags:
  - paxis
  - Qwen3.8-27B
  - LoRA
  - GSPO
  - 에이전트
  - tool calling
  - vLLM
  - Hugging Face
  - AgentOps
permalink: /ko/agentops/thaki-paxis-lite-super-27b-adapters/
categories: [agentops, product]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/agentops/thaki-paxis-lite-super-27b-adapters/"
---

![공개한 어댑터 두 종과 Super GSPO의 봉인 평가 성공률입니다.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-title.webp)
*공개한 어댑터 두 종과 Super GSPO의 봉인 평가 성공률입니다.*

직접 띄운 Qwen3.8-27B에 도구를 쥐여 주고 코드 저장소의 버그를 고치게 하는 팀이라면, 어댑터 하나가 성공률을 몇 포인트 올렸다는 말보다 그 차이를 믿어도 되는지가 더 궁금할 것입니다. 다키클라우드가 Hugging Face에 공개한 [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1)은 한 번만 연 봉인 평가에서 성공률 81.3%로 출발점인 HF Super 어댑터(77.3%)보다 4.0pp 높았지만 미리 정해 둔 우월성 기준은 넘지 못했습니다.

절반 크기의 [Thaki-Paxis-Lite-27B-RFT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1)은 72.7%로 base 모델(37.0%)을 크게 앞섰지만 HF Super보다는 낮았습니다.

이 글은 두 어댑터가 어떤 과제에서 어떻게 평가됐는지, 수치를 어디까지 읽어야 하는지, 서빙할 때 무엇을 조심해야 하는지를 모델 카드에 적힌 내용만으로 정리합니다.

## 두 어댑터는 같은 과제를 다른 무게로 풉니다

두 어댑터 모두 Qwen3.8-27B에 붙이는 LoRA이고 목표도 같습니다. 격리된 샌드박스에서 Python 라이브러리에 심어 둔 버그를 `bash`, `read_file`, `write_file`, `claim` 네 도구로 찾아 고치는 일입니다. 성공 여부는 에이전트가 보지 못하는 숨은 테스트가 정합니다. 에이전트가 "다 고쳤다"고 `claim`해도 테스트가 실패하면 실패로 셉니다.

![네 모델에 같은 버그 수리 과제를 주고 숨은 테스트로 성공 여부를 가린 봉인 평가 결과입니다. 분모는 400 에피소드이고 Lite만 399입니다.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-io.webp)
*네 모델에 같은 버그 수리 과제를 주고 숨은 테스트로 성공 여부를 가린 봉인 평가 결과입니다. 분모는 400 에피소드이고 Lite만 399입니다.*

차이는 무게와 출발점에 있습니다. Super는 rank 96 어댑터인 [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)(이하 HF Super)에서 시작해 실제 실행 환경에서 GSPO 강화학습을 더 했습니다. Lite는 rank 32로, 어댑터 파일 크기가 Super의 절반 정도입니다. 이름에 RFT가 붙어 있지만 카드에 따르면 강화학습은 아직 하지 않았습니다. HF Super가 성공한 궤적 485개로 base 모델에서부터 지도 학습만 한 단계입니다.

아래 표는 두 카드에 적힌 봉인 평가 결과를 한자리에 모은 것입니다. 두 카드 모두 같은 조건(30개 저장소의 100개 과제, 과제당 4회 시도)을 적었고 HF Super의 수치도 309/400으로 같습니다.

| | Qwen3.8-27B base | Lite (rank 32) | HF Super (rank 96) | Super GSPO (rank 96) |
|---|---|---|---|---|
| 성공률 | 37.0% (148/400) | 72.7% (290/399) | 77.3% (309/400) | 81.3% (325/400) |
| 거짓 완료 (완료 주장, 테스트 실패) | 39.0% | 22.3% | 17.3% | 13.0% |
| 에피소드당 도구 호출 | 19.1 | 9.8 | 9.8 | 10.7 |
| 성공 1건당 총 토큰 | 232k | 54k | 54k | 60k |

평가는 BF16 base에 LoRA를 붙이고 thinking을 끈 상태에서, temperature 0.8, 최대 20번의 도구 턴, vLLM 0.29.0으로 했습니다. 이 조건 밖의 성능은 두 카드 모두 주장하지 않습니다.

## Super는 4.0pp 앞섰지만 우월성 기준은 넘지 못했습니다

![봉인 평가 성공률. base 37.0%, Lite 72.7%, HF Super 77.3%, Super GSPO 81.3%입니다. Super GSPO와 HF Super의 차이 +4.0pp는 95% 신뢰구간이 0을 포함해 우월성이 입증되지 않았습니다.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-bars.webp)
*봉인 평가 성공률. base 37.0%, Lite 72.7%, HF Super 77.3%, Super GSPO 81.3%입니다. Super GSPO와 HF Super의 차이 +4.0pp는 95% 신뢰구간이 0을 포함해 우월성이 입증되지 않았습니다.*

Super의 봉인 평가는 사전 등록한 설계를 따랐습니다. 과제 100개에서 모델마다 400 에피소드를 돌렸습니다. HF Super와 짝지어 비교한 성공률 차이는 +4.0pp였습니다. 95% 신뢰구간은 과제 단위 부트스트랩으로 [-1.0, +9.0], 저장소 단위 군집으로 [-1.2, +9.0]입니다. 사전 등록한 우월성 기준은 "차이 +5pp 이상, 두 구간의 하한이 모두 0보다 큼"이었는데 이 기준은 충족하지 못했습니다. 그래서 이 모델이 HF Super보다 낫다고 말할 수는 없습니다.

통과한 기준도 있습니다. -5pp 여유를 둔 비열등성 기준과 행동 점검은 통과했습니다. 거짓 완료 비율은 17.3%에서 13.0%로 낮아졌습니다. 대신 성공 1건당 토큰이 54k에서 60k로 약 11% 늘었고 에피소드당 도구 호출도 9.8에서 10.7로 조금 많아졌습니다.

![봉인 평가의 거짓 완료 비율. base 39.0%, Lite 22.3%, HF Super 17.3%, Super GSPO 13.0%입니다. Super GSPO는 대신 성공 1건당 토큰을 54k에서 60k로 약 11% 더 씁니다.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-fc.webp)
*봉인 평가의 거짓 완료 비율. base 39.0%, Lite 22.3%, HF Super 17.3%, Super GSPO 13.0%입니다. Super GSPO는 대신 성공 1건당 토큰을 54k에서 60k로 약 11% 더 씁니다.*

반복해서 들여다본 개발 세트(40개 과제, 160 에피소드)에서는 88.1% 대 76.9%로 차이가 훨씬 컸습니다. 하지만 봉인 세트는 이 차이를 재현하지 못했습니다. 카드는 개발 세트 수치를 탐색용으로만 두고 봉인 수치를 쓰라고 적었습니다. 이 글도 봉인 수치를 기준으로 삼습니다.

학습은 GSPO로 24회 반복했고 반복마다 과제 4개에 롤아웃 8개씩을 썼습니다. 학습률은 2e-5, clip 범위는 [0.8, 1.28]이며 에피소드 단위 가중치를 줬습니다. 보상은 숨은 테스트 통과 여부이며 거짓 완료에는 0.25의 벌점을 줬습니다. 학습 대상은 `q/k/v/o/gate/up/down_proj` 256개 모듈이고 rank 96, alpha 192입니다. 벌점과 거짓 완료 하락 사이의 인과는 카드가 따로 검증하지 않았습니다.

평가 중 샌드박스가 시작되지 못한 에피소드 3개는 같은 평가기와 같은 시드로 동시 요청 수를 낮춰 다시 돌렸습니다.

## Lite는 base를 크게 앞섰지만 HF Super보다는 낮습니다

Lite는 base 모델과 비교하면 거의 모든 지표가 나아졌습니다. 성공률은 37.0%에서 72.7%로 올랐고 거짓 완료는 39.0%에서 22.3%로 줄었습니다. 에피소드당 도구 호출은 19.1에서 9.8로, 성공 1건당 토큰은 232k에서 54k로 내려갔습니다. base 모델이 헤매며 쓰던 호출과 토큰이 크게 줄었다는 뜻입니다.

하지만 비교 대상을 HF Super로 바꾸면 결론이 달라집니다. 짝지은 차이는 -4.6pp입니다. 95% 신뢰구간은 과제 단위 [-9.1, -0.5], 저장소 단위 [-8.3, -1.1]로 두 구간 모두 0 아래에 있습니다. 카드는 이 세트에서 Lite가 HF Super보다 낮다고 분명히 적었습니다. 이 비교는 사전 등록 연구의 보조 팔이었고 다중 비교 보정은 하지 않았습니다. 인프라 장애로 잃은 에피소드 1건은 다시 돌리지 않아 분모가 399입니다.

Lite의 학습 설정은 이렇습니다. 학습 데이터는 HF Super가 성공한 궤적 485개이고 검증용 30개가 따로 있습니다. 어시스턴트 턴에만 손실을 걸었고 Mamba 투영층을 포함한 선형층 496개 모듈에 rank 32, alpha 64, dropout 0.05, 학습률 1e-4로 LoRA를 붙였습니다. 3에포크 중 검증 NLL이 가장 낮았던 1에포크를 골랐습니다.

그래서 Lite를 고를 이유는 성능 우위가 아니라 크기입니다. rank 32 어댑터로 HF Super에 가까운 행동(도구 호출 9.8, 성공당 토큰 54k)을 내지만, 성공률은 4.6pp 낮다는 점을 감수해야 합니다.

## 서빙할 때 놓치기 쉬운 것

![두 저장소 모두 vLLM용 파일과 Transformers+PEFT용 폴더를 따로 둡니다. 텐서는 같고 키 이름만 다릅니다. 키 배치가 맞지 않으면 vLLM은 오류 없이 어댑터를 건너뛰고 base 모델이 돕니다.](/assets/images/thaki-paxis-lite-super-27b-adapters-fig-arch.webp)
*두 저장소 모두 vLLM용 파일과 Transformers+PEFT용 폴더를 따로 둡니다. 텐서는 같고 키 이름만 다릅니다. 키 배치가 맞지 않으면 vLLM은 오류 없이 어댑터를 건너뛰고 base 모델이 돕니다.*

가장 조용하게 틀리는 지점은 키 이름입니다. 두 저장소 모두 vLLM용 `adapter_model.safetensors`(키에 `language_model`이 들어감)와 Transformers용 `peft-causal-lm/`(같은 텐서, 키 이름만 다름)을 따로 둡니다. 평가에 쓴 것은 vLLM용 파일이며 Super의 경우 평가한 바이트 그대로입니다. 키 배치가 맞지 않으면 vLLM은 오류 없이 어댑터를 건너뜁니다. 그러면 base 모델을 돌리는 셈입니다. 성공률이 base 수준(37.0%)에 가깝게 나온다면 이것부터 의심해야 합니다.

평가 조건도 좁습니다. 두 어댑터 모두 BF16 base에서만 평가했고, NVFP4 같은 양자화 서빙은 평가하지 않았습니다. thinking을 켠 상태도 평가하지 않았습니다. 이 하이브리드 구조에 LoRA를 붙여 vLLM으로 돌리면 동시 요청에서 순차 요청과 다른 출력이 나오는 현상도 관찰됐습니다. Lite는 Mamba 계층까지 어댑터에 포함하므로 카드가 이 점을 따로 짚습니다.

오염 가능성도 카드에 적혀 있습니다. HF Super가 공개 에이전트 과제 세트로 학습됐기 때문에, 평가 저장소 일부를 이미 봤을 수 있습니다. Lite는 HF Super의 궤적으로 학습했으니 같은 제약을 이어받습니다. 평가 범위는 위와 같은 Python 버그 수리뿐이며 다른 언어나 긴 작업, 대화 품질, 안전성에 대해서는 아무것도 주장하지 않습니다.

## 직접 띄워 확인하는 방법

평가와 같은 조건으로 띄우려면 저장소에 든 스크립트를 그대로 쓰면 됩니다. Lite를 쓰려면 저장소 이름만 `ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1`로 바꿉니다.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

어댑터가 실제로 적재됐는지는 두 가지로 확인할 수 있습니다. 먼저 어댑터 파일의 키 이름을 출력해 `language_model`이 들어 있는지 봅니다. 서빙한 뒤에는 같은 프롬프트를 temperature 0으로 base와 어댑터에 각각 보내 응답이 실제로 다른지 비교합니다.

```python
from safetensors import safe_open

with safe_open("paxis-adapter/adapter_model.safetensors", "pt") as f:
    keys = list(f.keys())
print(len(keys), keys[:3])
```

## Paxis에서 보면

Paxis로 업무를 자동화할 때 가장 비싼 실패는 에이전트가 끝났다고 보고했는데 실제로는 끝나지 않은 경우입니다. 사람이 결과를 믿고 다음 단계로 넘어가기 때문입니다. 그런 점에서 이 카드들이 성공률과 별도로 거짓 완료 비율을 적은 것은 실무에 쓸모 있는 정보입니다. Super는 이 비율을 13.0%까지 낮췄지만 성공당 토큰을 11% 더 썼습니다. Lite는 base보다 성공당 토큰을 크게 줄였지만 거짓 완료가 22.3%로 남아 있습니다.

어느 쪽이 맞는지는 작업마다 다릅니다. 검증 비용이 큰 작업이라면 토큰을 조금 더 쓰더라도 거짓 완료가 낮은 쪽이 낫고, 숨은 테스트처럼 결과를 기계적으로 확인할 수 있는 작업이라면 가벼운 어댑터로 더 많이 돌리는 편이 나을 수 있습니다. 두 어댑터는 그 선택을 직접 재 볼 수 있는 출발점입니다.

## 끝으로

두 어댑터는 Apache-2.0으로 공개했으며 저장소에 vLLM 실행 스크립트와 클라이언트 예시, 체크섬이 함께 들어 있습니다. 수치는 모두 각 모델 카드에 적힌 봉인 평가 결과입니다. Super가 HF Super보다 낫다는 결론은 이 평가로 입증되지 않았습니다. 직접 쓰실 때는 키 배치와 BF16, thinking off라는 평가 조건부터 맞춰 보시기 바랍니다.
