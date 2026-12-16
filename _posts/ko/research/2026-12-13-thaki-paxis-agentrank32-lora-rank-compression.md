---
title: "LoRA를 rank 96에서 32로 줄인 뒤 달라진 코드 수리 결과"
seo_title: "LoRA를 rank 96에서 32로 줄인 뒤 달라진 코드 수리 결과 | ThakiCloud"
seo_description: "행렬 근사 오차는 작았지만 실패한 작업을 완료했다고 보고한 비율은 5.6%에서 8.2%로 늘었습니다."
excerpt: "행렬 근사 오차는 작았지만 실패한 작업을 완료했다고 보고한 비율은 5.6%에서 8.2%로 늘었습니다."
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

LoRA를 압축한 뒤 가중치 변화량의 제곱합은 원본의 99.9%였습니다. 코드 수리 에이전트가 종전처럼 동작하는지 확인하려고 같은 개발 과제를 다시 풀게 했습니다. 결과를 집계한 실행 건수는 원본 160건, 압축본 159건입니다.

## 99.9%가 가리키는 것

Super GSPO의 LoRA 모듈 256개에 각각 특잇값 분해를 적용해 큰 성분 32개를 남겼습니다. 별도 학습 없이 원래 행렬에 가깝게 만드는 방법입니다. 여기서 보존율은 업데이트 행렬 원소의 제곱합을 기준으로 계산합니다.

![각 모듈에서 큰 특잇값을 남기는 압축 과정](/tech-blog/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-arch.webp)

```python
def compress(b, a, rank):
    qb, rb = torch.linalg.qr(b.float(), mode='reduced')
    qa, ra = torch.linalg.qr(a.float().T, mode='reduced')
    u, s, vh = torch.linalg.svd(rb @ ra.T, full_matrices=False)
    k = min(rank, len(s)); root = s[:k].sqrt()
    return (qb @ u[:, :k]) * root[:, None].T, root[:, None] * (vh[:k] @ qa.T)
```

## 테스트를 통과했는지와 완료했다고 말했는지

| | HF Super (rank 96) | Super GSPO (rank 96, 원본) | AgentRank32 (rank 32) |
|---|---|---|---|
| 성공률 | 76.9% (123/160) | 88.1% (141/160) | 84.9% (135/159) |
| 거짓 완료 | 카드에 없음 | 5.6% | 8.2% |
| 에피소드당 도구 호출 | 카드에 없음 | 9.3 | 9.4 |
| 성공 1건당 총 토큰 | 카드에 없음 | 46k | 49k |

개발 세트 성공률은 원본 88.1%, 압축본 84.9%였습니다. 두 모델의 차이에 대한 95% 신뢰구간에는 0이 포함됩니다. 이 표본만으로 압축 때문에 성공률이 떨어졌다고 단정하기 어렵습니다.

![테스트가 실패했는데도 완료했다고 답한 비율](/tech-blog/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-fc.webp)

사람이 결과를 다시 확인하지 않는 작업이라면 거짓 완료가 더 부담스럽습니다. 작업 상태를 모델의 마지막 문장으로 바꾸지 않고 테스트 결과와 연결하면 이 오류를 별도로 잡을 수 있습니다.

## 압축본을 적용하기 전에

아래 명령으로 공개 체크포인트를 내려받을 수 있습니다. 서버를 시작한 뒤 예제 클라이언트는 별도 터미널에서 실행합니다. 운영 전에는 같은 저장소와 테스트를 사용해 원본과 비교해야 합니다. 개발 세트에 여러 번 맞춰 본 결과는 새로운 과제에서의 성능과 다를 수 있습니다.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

## 참고 자료

- [ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1)
- [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1)
- [코드 수정 에이전트용 Thaki-Paxis Lite와 Super 비교](/tech-blog/ko/agentops/thaki-paxis-lite-super-27b-adapters/)
- [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)

<details markdown="1">
<summary>그림 더 보기</summary>

- [입출력 예시](/tech-blog/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-io.webp)
- [성능 비교](/tech-blog/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-bars.webp)

</details>
