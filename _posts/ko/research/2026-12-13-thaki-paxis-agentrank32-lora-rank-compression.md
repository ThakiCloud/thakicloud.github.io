---
title: "가중치는 99.9% 남겼는데 성공률은 3.1%p 낮았습니다: Paxis 어댑터 rank 96→32 압축"
seo_title: "Thaki-Paxis-Super-27B-AgentRank32-v0.1: rank 96 LoRA 를 절단 SVD 로 rank 32 로 압축한 코딩 에이전트 어댑터"
seo_description: "rank 96 코딩 에이전트 LoRA 를 추가 학습 없이 절단 SVD 로 rank 32 로 줄였습니다. 업데이트의 제곱 Frobenius 노름은 99.9% 남았지만 개발 세트 성공률은 88.1%에서 84.9%로 낮아졌고(−3.1%p, 95% CI −7.5~+1.3) 거짓 완료는 5.6%에서 8.2%로 늘었습니다. 봉인 평가는 하지 않았습니다."
excerpt: "rank 96 코딩 에이전트 LoRA 를 추가 학습 없이 절단 SVD 로 rank 32 로 줄였습니다. 업데이트의 제곱 Frobenius 노름은 99.9% 남았지만 개발 세트 성공률은 88.1%에서 84.9%로 낮아졌고(−3.1%p, 95% CI −7.5~+1.3) 거짓 완료는 5.6%에서 8.2%로 늘었습니다. 봉인 평가는 하지 않았습니다."
date: 2026-12-13
tags:
  - lora
  - lora-compression
  - svd
  - coding-agent
  - tool-calling
  - vllm
  - qwen
  - paxis
  - research-preview
permalink: /ko/research/thaki-paxis-agentrank32-lora-rank-compression/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thaki-paxis-agentrank32-lora-rank-compression/"
---

LoRA 어댑터의 rank 를 학습 없이 줄여 보려는 분, 그리고 "가중치가 거의 그대로니 성능도 그대로일 것"이라는 판단을 믿어도 되는지 궁금한 분을 위해 쓴 글입니다. 결론부터 말씀드리면 가중치 쪽 지표가 99.9%여도 에이전트 행동이 그만큼 보존된다는 보장은 없었고 그래서 따로 재야 했습니다. 저희가 잰 결과는 개발 세트 40과제에서 원본 88.1%, 압축본 84.9%(−3.1%p)였고 거짓 완료는 5.6%에서 8.2%로 늘었습니다.

먼저 이 숫자의 범위를 분명히 해 두겠습니다. **이 모델은 개발 세트로만 평가했고 봉인 평가는 하지 않았습니다.** 개발 세트는 개발하는 동안 여러 번 들여다본 40과제라서 수치는 탐색용입니다. 원본 어댑터도 같은 개발 세트에서는 88.1%였지만 미리 고정해 둔 봉인 세트에서는 81.3%였습니다. 압축본도 처음 보는 과제에서는 여기 적은 84.9%보다 낮게 나올 수 있다고 보시는 것이 맞습니다.

다키클라우드는 2026년 12월 13일 [ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1) 을 공개했습니다. 같은 날 공개한 rank 96 어댑터 [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1) 을 모듈마다 절단 SVD 로 rank 32 로 다시 나눈 것이고 추가 학습은 하지 않았습니다.

과제 형태와 원본의 학습 방법, 봉인 평가 설계는 [앞선 글](/tech-blog/ko/research/thaki-paxis-adapters-super-gspo-lite-rft/)에 정리했으니 여기서는 압축 방법과 압축이 행동에 남긴 차이만 다룹니다.

![가중치 99.9% 를 남긴 rank 32 압축, 성공률은 따로 쟀습니다](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-title.webp)
*Thaki-Paxis-Super-27B-AgentRank32-v0.1*

## 학습 없이 모듈마다 rank 32 최선 근사로 바꿨습니다

LoRA 는 원래 가중치 W 는 그대로 두고 작은 행렬 두 개 B·A 의 곱으로 업데이트 ΔW 를 더하는 방식입니다. rank 는 두 행렬 사이의 폭입니다. 원본 어댑터는 rank 96 이고 각 모듈의 업데이트는 `ΔW = (alpha/r)·B·A` 입니다.

압축은 이 ΔW 를 rank 32 로 가장 잘 근사하는 행렬로 바꾸는 일입니다. 행렬의 특이값 분해(SVD)에서 큰 특이값 32개만 남기면 제곱 Frobenius 노름 기준으로 오차가 가장 작은 rank 32 행렬이 됩니다. 제곱 Frobenius 노름은 행렬의 모든 원소를 제곱해 더한 값이고 남긴 특이값의 제곱합이 전체에서 차지하는 비율을 "에너지 보존율"처럼 읽을 수 있습니다.

![모듈마다 업데이트 ΔW 를 rank 32 최선 근사로 바꿨습니다. 가중치 쪽 지표는 99.9% 였지만 행동은 평가로 따로 재야 합니다.](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-arch.webp)
*모듈마다 업데이트 ΔW 를 rank 32 최선 근사로 바꿨습니다. 가중치 쪽 지표는 99.9% 였지만 행동은 평가로 따로 재야 합니다.*

실제 계산에서는 큰 ΔW 를 만들지 않습니다. B 와 Aᵀ 를 각각 QR 분해하면 ΔW 의 특이값은 두 R 행렬을 곱한 작은 정사각 행렬(96×96)의 특이값과 같습니다. 이 작은 행렬만 SVD 하고 상위 32개 특이값의 제곱근을 새 B 와 새 A 에 반씩 나눠 곱합니다. 원본의 배율 `alpha/r` 은 B 에 미리 접어 넣었기 때문에 새 어댑터는 `r = alpha = 32` 로 저장했습니다. 압축 스크립트의 핵심은 아래와 같습니다.

```python
def compress(b, a, rank):
    qb, rb = torch.linalg.qr(b.float(), mode='reduced')
    qa, ra = torch.linalg.qr(a.float().T, mode='reduced')
    u, s, vh = torch.linalg.svd(rb @ ra.T, full_matrices=False)
    k = min(rank, len(s)); root = s[:k].sqrt()
    return (qb @ u[:, :k]) * root[:, None].T, root[:, None] * (vh[:k] @ qa.T)
```

스크립트는 모듈마다 압축 전후의 제곱 Frobenius 노름을 계산해 보고서로 남깁니다. 결과는 다음과 같습니다.

| 항목 | 값 |
|---|---|
| 압축한 LoRA 모듈 수 | 256 |
| 목표 rank | 32 (원본 96) |
| 전체 제곱 Frobenius 노름 보존율 | 99.9% (0.99918) |
| 가장 낮은 모듈의 보존율 | 99.7% (0.99662) |

가중치만 보면 거의 손실이 없습니다. 이 글의 질문은 그 0.1%가 에이전트 행동에서도 0.1%인가입니다.

![같은 압축을 두 자로 잰 결과입니다. 가중치 쪽 지표는 99.9% 였고, 개발 세트 행동 지표에서는 성공률이 3.1%p 낮아지고 거짓 완료가 2.6%p 늘었습니다.](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-io.webp)
*같은 압축을 두 자로 잰 결과입니다. 가중치 쪽 지표는 99.9% 였고, 개발 세트 행동 지표에서는 성공률이 3.1%p 낮아지고 거짓 완료가 2.6%p 늘었습니다.*

## 개발 세트에서 원본보다 3.1%p 낮고 HF Super 보다 8.1%p 높았습니다

평가 조건은 원본과 같습니다. 격리된 샌드박스에서 `bash`, `read_file`, `write_file`, `claim` 네 도구로 파이썬 라이브러리에 넣은 버그를 고칩니다. 성공 여부는 숨은 테스트가 정합니다. BF16 base + LoRA, thinking off, temperature 0.8, 도구 호출 최대 20턴, 과제당 4회, vLLM 0.29.0 입니다. 40과제 × 4회 = 160 에피소드 가운데 압축본은 1개를 인프라 문제로 잃어 분모가 159입니다.

![압축본은 원본보다 3.1%p 낮고(95% CI −7.5~+1.3) HF Super 보다 8.1%p 높습니다(95% CI +2.5~+14.4). 여러 번 들여다본 개발 세트라 탐색용 수치입니다.](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-bars.webp)
*압축본은 원본보다 3.1%p 낮고(95% CI −7.5~+1.3) HF Super 보다 8.1%p 높습니다(95% CI +2.5~+14.4). 여러 번 들여다본 개발 세트라 탐색용 수치입니다.*

| | HF Super (rank 96) | Super GSPO (rank 96, 원본) | AgentRank32 (rank 32) |
|---|---|---|---|
| 성공률 | 76.9% (123/160) | 88.1% (141/160) | 84.9% (135/159) |
| 거짓 완료 | 카드에 없음 | 5.6% | 8.2% |
| 에피소드당 도구 호출 | 카드에 없음 | 9.3 | 9.4 |
| 성공 1건당 총 토큰 | 카드에 없음 | 46k | 49k |

같은 과제끼리 짝지어 비교하고 과제 단위로 부트스트랩한 95% 신뢰구간은 다음과 같습니다.

- 원본(rank 96) 대비 **−3.1%p**, 신뢰구간 [−7.5, +1.3]
- HF Super 대비 **+8.1%p**, 신뢰구간 [+2.5, +14.4]

원본과의 차이는 신뢰구간이 0을 포함합니다. 그렇다고 "원본과 같다"고 말할 수도 없습니다. 하한이 −7.5%p 이고 이 정도 차이까지는 같다고 보겠다는 비열등 여유(margin)를 미리 정해 두지 않았기 때문입니다. 정직하게 말할 수 있는 것은 "점추정으로 3.1%p 낮고 이 40과제로는 차이가 있는지 없는지 판정하기 어렵다"까지입니다. HF Super 대비 차이는 하한이 0보다 위라서 이 개발 세트에서는 압축본이 높았다고 볼 수 있습니다. 다만 같은 개발 세트라는 한계는 그대로 적용됩니다.

## 거짓 완료가 5.6%에서 8.2%로 늘었습니다

![거짓 완료 비율은 rank 96 원본의 5.6%에서 rank 32 압축 뒤 8.2%로 늘었습니다. 개발 세트 수치입니다.](/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-fc.webp)
*거짓 완료 비율은 rank 96 원본의 5.6%에서 rank 32 압축 뒤 8.2%로 늘었습니다. 개발 세트 수치입니다.*

거짓 완료는 에이전트가 `claim` 으로 "다 고쳤다"고 선언했는데 숨은 테스트에서 실패한 경우입니다. 압축본은 이 비율이 원본 5.6%에서 8.2%로 늘었습니다. 성공률 차이보다 이 변화를 더 눈여겨볼 만하다고 생각합니다. 실패한 에피소드가 늘었을 뿐 아니라, 실패했는데도 완료를 주장하는 쪽으로 기운 몫이 생겼다는 뜻이기 때문입니다.

도구 호출 수(9.3 → 9.4)와 성공 1건당 토큰(46k → 49k)은 조금 늘었습니다. 성공이 줄어든 만큼 성공당 토큰이 오른 것으로 읽을 수 있고 일하는 방식이 크게 바뀌었다는 신호로 보이지는 않습니다.

왜 99.9%가 행동에서는 이만큼의 차이가 되는지 이번 평가로 원인을 가려내지는 못했습니다. 가능한 설명은 있습니다. 에이전트는 최대 20턴 동안 앞선 출력을 다음 입력으로 다시 받습니다. 한 턴에서 작은 확률 차이로 다른 도구를 고르면 그 뒤의 궤적 전체가 달라질 수 있습니다. 또 Frobenius 노름은 모든 방향을 똑같이 세지만, 버린 0.1%가 특정 행동(예: 완료를 선언할지 한 번 더 확인할지)을 좌우하는 방향에 몰려 있다면 영향은 비율보다 클 수 있습니다. 두 설명 모두 이번 결과로 확인한 것은 아니고 가설입니다.

## 실행은 저장소 스크립트로 하고, 키 배치를 확인합니다

압축본도 원본과 같은 파일 구성입니다. 루트의 `adapter_model.safetensors` 는 vLLM 이 Qwen3.8-27B 를 올리는 `Qwen3_5ForConditionalGeneration` 용 키(`...model.language_model.layers...`)를 쓰고 평가에 쓴 바이트 그대로입니다. `peft-causal-lm/` 에는 같은 텐서를 `language_model` 없는 키로 바꿔 담아 `AutoModelForCausalLM` + PEFT 에서 쓸 수 있게 했습니다.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

키 배치가 틀리면 vLLM 은 경고 없이 어댑터를 건너뛰고 base 모델로 답합니다. 이 함정과 확인 방법은 [앞선 글의 해당 절](/tech-blog/ko/research/thaki-paxis-adapters-super-gspo-lite-rft/)에 자세히 적었습니다.

## Paxis 에서는 압축본을 성공률과 거짓 완료로 함께 판단합니다

Paxis 는 다키클라우드의 에이전트 플랫폼입니다. 스킬·도구·정책·감사 로그를 일급 리소스로 다루고 에이전트 작업을 샌드박스에서 격리해 실행합니다. 이번 평가 과제(격리된 샌드박스·도구 호출·숨은 테스트 판정)는 Paxis 가 에이전트 작업을 돌리는 방식과 닮았습니다.

이 환경에서 압축 같은 경량화를 받아들일지 판단할 때 가중치 쪽 지표만으로는 부족하다는 것이 이번에 확인한 점입니다. 에이전트가 "완료"라고 보고하면 다음 단계가 그 보고를 믿고 움직이므로, 성공률이 몇 %p 줄어드는 것보다 거짓 완료가 늘어나는 쪽이 운영에서는 더 비쌀 수 있습니다. 그래서 저희는 압축이나 양자화를 적용한 어댑터를 원본과 같은 과제에 짝지어 돌리고, 성공률·거짓 완료·도구 호출 수를 한 표에 놓고 판단합니다.

rank 를 줄이면 서빙 메모리나 처리 속도에서 이득이 있을 것으로 기대할 수 있지만, 이번 공개에서는 그런 효율을 재지 않았습니다. 이 글도 효율에 대해서는 아무것도 주장하지 않습니다.

## 쓰기 전에 알아둘 네 가지

- **봉인 평가가 없습니다.** 개발 세트 40과제 수치만 있습니다. 원본은 같은 개발 세트 88.1%, 봉인 세트 81.3%였으므로 압축본도 처음 보는 과제에서는 더 낮을 수 있습니다.
- **평가 범위가 좁습니다.** 위에 적은 형태의 파이썬 버그 수정 과제만, thinking off 와 BF16 base 로 평가했습니다. NVFP4 를 비롯한 양자화 서빙은 평가하지 않았습니다.
- **오염 가능성이 남아 있습니다.** 원본의 출발점인 HF Super 는 공개 에이전트 과제 셋으로 학습했으므로 평가 저장소 일부를 이미 봤을 수 있습니다.
- **동시 요청에서 출력이 달라질 수 있습니다.** 이 하이브리드 구조에 LoRA 를 올려 vLLM 으로 돌렸을 때 동시 요청과 순차 요청의 출력이 다른 현상을 관찰했습니다.

## 끝으로

가중치의 제곱 Frobenius 노름 99.9%를 남긴 rank 32 압축은 개발 세트에서 원본보다 3.1%p 낮았고(신뢰구간 −7.5~+1.3), 거짓 완료는 5.6%에서 8.2%로 늘었습니다. HF Super 보다는 8.1%p 높았습니다. 가중치가 가깝다는 사실은 압축을 시도해 볼 이유는 되지만 행동이 같다는 근거는 되지 못했습니다. 그리고 이 숫자는 모두 여러 번 들여다본 개발 세트의 숫자입니다.

LoRA 압축을 직접 해 보신다면 노름 보존율을 확인한 다음 원본과 압축본을 같은 과제에 짝지어 돌려 성공률과 함께 거짓 완료 같은 행동 지표를 비교해 보시길 권합니다. 압축 계산은 위에 옮긴 몇 줄이 전부입니다. 다만 저희 스크립트는 rsLoRA 나 모듈별 rank·alpha 설정이 없는 어댑터만 받도록 막아 두었으니, 그런 설정이 있는 어댑터라면 배율 계산부터 맞춰야 합니다.

## 출처와 라이선스

- 모델 카드: [Thaki-Paxis-Super-27B-AgentRank32-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1)
- 원본 어댑터와 평가 설계: [Paxis 코딩 에이전트 어댑터 2종 공개](/tech-blog/ko/research/thaki-paxis-adapters-super-gspo-lite-rft/)
- Apache-2.0 입니다. [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)(Apache-2.0)와 [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)(Apache-2.0)에서 Thaki-Paxis-Super-27B-GSPO-v0.1 을 거쳐 파생했습니다. 자세한 고지는 저장소의 `NOTICE` 에 있습니다.
