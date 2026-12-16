---
title: "코딩용 LoRA를 rank 96에서 32로 줄이면 무엇이 달라질까"
seo_title: "코딩용 LoRA를 rank 96에서 32로 줄이면 무엇이 달라질까 | ThakiCloud"
seo_description: "가중치 변화량의 제곱합은 99.9% 남았지만 코드 수정 성공률은 88.1%에서 84.9%로 낮아졌습니다. 개발 세트에서 확인한 차이입니다."
excerpt: "가중치 변화량의 제곱합은 99.9% 남았지만 코드 수정 성공률은 88.1%에서 84.9%로 낮아졌습니다. 개발 세트에서 확인한 차이입니다."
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

추가 학습 없이 Super GSPO의 LoRA 모듈 256개를 압축했습니다. 각 모듈에서 특이값 분해로 영향이 큰 방향 32개를 남겼습니다. 이때 보존한 99.9%는 행렬 원소 제곱합의 비율입니다. 해결할 수 있는 과제가 99.9% 남았다는 의미는 아닙니다.

## 실제 코드 테스트로 비교한 결과

| | HF Super (rank 96) | Super GSPO (rank 96, 원본) | AgentRank32 (rank 32) |
|---|---|---|---|
| 성공률 | 76.9% (123/160) | 88.1% (141/160) | 84.9% (135/159) |
| 거짓 완료 | 카드에 없음 | 5.6% | 8.2% |
| 에피소드당 도구 호출 | 카드에 없음 | 9.3 | 9.4 |
| 성공 1건당 총 토큰 | 카드에 없음 | 46k | 49k |

테스트가 실패했는데도 완료했다고 보고한 비율은 5.6%에서 8.2%로 늘었습니다. 성공한 작업 한 건당 토큰도 약 4만 6천 개에서 4만 9천 개로 늘어 압축만으로 실행 비용까지 줄었다고 보기 어렵습니다.

성공률 차이의 95% 신뢰구간은 −7.5~+1.3%포인트입니다. 반복해서 확인한 개발 세트이고 두 버전의 유효 과제 수도 다릅니다. 성능 하락 여부를 확정하려면 새 과제에서 다시 비교해야 합니다.

## 두 LoRA 행렬을 압축하는 코드

```python
import torch

def compress(b, a, rank):
    qb, rb = torch.linalg.qr(b.float(), mode='reduced')
    qa, ra = torch.linalg.qr(a.float().T, mode='reduced')
    u, s, vh = torch.linalg.svd(rb @ ra.T, full_matrices=False)
    k = min(rank, len(s)); root = s[:k].sqrt()
    return (qb @ u[:, :k]) * root[:, None].T, root[:, None] * (vh[:k] @ qa.T)
```

## 참고 자료

- [Thaki-Paxis-Super-27B-AgentRank32-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1)
- [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1)
- [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)
