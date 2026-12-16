---
title: "코드 수정 에이전트용 Thaki-Paxis Lite와 Super 비교"
seo_title: "코드 수정 에이전트용 Thaki-Paxis Lite와 Super 비교 | ThakiCloud"
seo_description: "같은 저장소 수리 과제에서 Lite는 72.7%, Super GSPO는 81.3%를 해결했습니다. 완료했다고 답한 뒤 테스트에 실패한 비율도 비교했습니다."
excerpt: "같은 저장소 수리 과제에서 Lite는 72.7%, Super GSPO는 81.3%를 해결했습니다. 완료했다고 답한 뒤 테스트에 실패한 비율도 비교했습니다."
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

코드 에이전트가 “수정했습니다”라고 답했는데 테스트가 실패하면 사람이 다시 저장소를 열어야 합니다. Qwen3.8-27B용 어댑터 두 종을 공개하면서 과제를 해결한 비율과 잘못된 완료 보고를 함께 집계했습니다.

## 같은 버그를 네 설정으로 고쳤습니다

평가에는 코드 수리 과제 100개를 사용했습니다. 모델이 패치를 만들고 나면 미리 보여 주지 않은 테스트로 판정했습니다. 아래 표의 HF Super는 새로 공개한 Super GSPO와 비교하기 위한 기존 모델입니다.

| | Qwen3.8-27B base | Lite (rank 32) | HF Super (rank 96) | Super GSPO (rank 96) |
|---|---|---|---|---|
| 성공률 | 37.0% (148/400) | 72.7% (290/399) | 77.3% (309/400) | 81.3% (325/400) |
| 거짓 완료 (완료 주장, 테스트 실패) | 39.0% | 22.3% | 17.3% | 13.0% |
| 에피소드당 도구 호출 | 19.1 | 9.8 | 9.8 | 10.7 |
| 성공 1건당 총 토큰 | 232k | 54k | 54k | 60k |

![모델별 거짓 완료 비율](/tech-blog/assets/images/thaki-paxis-lite-super-27b-adapters-fig-fc.webp)

## Super의 4%포인트 차이를 읽는 법

Super GSPO는 기존 HF Super보다 성공률이 4%포인트 높았습니다. 과제별로 추정한 차이의 95% 신뢰구간은 -1.0에서 +9.0%포인트입니다. 이 결과만으로 두 모델의 우열을 확정할 수는 없습니다.

Lite는 기본 모델보다 성공률이 크게 올랐지만 기존 HF Super에는 미치지 못했습니다. 여러 어댑터를 한 장비에 싣는다면 이 차이와 어댑터 메모리를 함께 비교할 수 있습니다.

## vLLM에서 어댑터 적용 여부를 확인하는 방법

두 저장소에는 같은 텐서를 서로 다른 키 이름으로 저장한 파일이 있습니다. vLLM용 키에는 `language_model`이 들어갑니다. 형식이 맞지 않으면 오류 없이 기본 모델이 응답할 수 있으므로 키를 먼저 확인합니다. 서버를 띄우고 나서 아래 예제 클라이언트는 별도 터미널에서 실행합니다.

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
- [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)

<details markdown="1">
<summary>그림 더 보기</summary>

- [입출력 예시](/tech-blog/assets/images/thaki-paxis-lite-super-27b-adapters-fig-io.webp)
- [성능 비교](/tech-blog/assets/images/thaki-paxis-lite-super-27b-adapters-fig-bars.webp)
- [구조도](/tech-blog/assets/images/thaki-paxis-lite-super-27b-adapters-fig-arch.webp)

</details>
