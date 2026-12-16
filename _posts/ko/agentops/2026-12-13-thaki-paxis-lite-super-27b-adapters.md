---
title: "코드 수정 과제 400개로 비교한 Paxis Super와 Lite"
seo_title: "코드 수정 과제 400개로 비교한 Paxis Super와 Lite | ThakiCloud"
seo_description: "400개 중 Super GSPO는 325개, 비교 모델은 309개를 해결했습니다. 4%포인트 차이만으로 우월성을 확정하기 어려운 이유를 살펴봅니다."
excerpt: "400개 중 Super GSPO는 325개, 비교 모델은 309개를 해결했습니다. 4%포인트 차이만으로 우월성을 확정하기 어려운 이유를 살펴봅니다."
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

Qwen3.8-27B에 코드 수정용 어댑터를 붙이고, 에이전트가 작업을 끝냈다고 보고한 뒤 실제 테스트도 통과했는지 확인했습니다. 비교 대상으로 기본 모델과 기존 공개 어댑터인 HF Super를 사용했습니다.

| | Qwen3.8-27B base | Lite (rank 32) | HF Super (rank 96) | Super GSPO (rank 96) |
|---|---|---|---|---|
| 성공률 | 37.0% (148/400) | 72.7% (290/399) | 77.3% (309/400) | 81.3% (325/400) |
| 거짓 완료 (완료 주장, 테스트 실패) | 39.0% | 22.3% | 17.3% | 13.0% |
| 에피소드당 도구 호출 | 19.1 | 9.8 | 9.8 | 10.7 |
| 성공 1건당 총 토큰 | 232k | 54k | 54k | 60k |

## 테스트가 실패했는데 완료했다고 보고한 비율

HF Super에서 17.3%였던 비율은 Super GSPO에서 13.0%였습니다. 반면 과제당 도구 호출은 9.8회에서 10.7회로 늘었습니다. 성공률 차이의 95% 신뢰구간에는 0이 포함돼 이번 결과로 우월성을 입증하지는 못했습니다. Lite는 평가 가능한 399개 중 290개를 해결했습니다.

## 실행 전에 어댑터 적용 여부 확인하기

vLLM에서는 키 이름에 `language_model`이 들어간 최상위 `adapter_model.safetensors`를, Transformers와 PEFT에서는 `peft-causal-lm/`을 사용합니다. 파일을 혼동하면 기본 모델로 실행될 수 있으므로 적용된 모듈을 확인하세요.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

```python
from safetensors import safe_open

with safe_open("paxis-adapter/adapter_model.safetensors", "pt") as f:
    keys = list(f.keys())
print(len(keys), keys[:3])
```

## 참고 자료

- [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1)
- [Thaki-Paxis-Lite-27B-RFT-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Lite-27B-RFT-v0.1)
- [Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)
