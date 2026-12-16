---
title: "What a rank-32 LoRA kept from a rank-96 coding agent"
seo_title: "What a rank-32 LoRA kept from a rank-96 coding agent | ThakiCloud"
seo_description: "Compression preserved 99.9% of the squared weight update. We checked the patches against tests and counted premature claims of success."
excerpt: "Compression preserved 99.9% of the squared weight update. We checked the patches against tests and counted premature claims of success."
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
permalink: /en/research/thaki-paxis-agentrank32-lora-rank-compression/
categories: [research]
author_profile: true
toc: true
toc_label: "Contents"
toc_sticky: true
reading_time: true
lang: en
canonical_url: "https://thakicloud.com/tech-blog/en/research/thaki-paxis-agentrank32-lora-rank-compression/"
---

The original Super GSPO adapter passed 141 of 160 development runs. The compressed adapter passed 135 of 159. Those denominators matter when comparing two closely matched systems.

## What survived compression

For each of 256 LoRA modules, we kept the 32 largest singular components of the rank-96 update. This approximates the original matrix without additional training. The 99.9% figure describes its squared Frobenius norm.

```python
def compress(b, a, rank):
    qb, rb = torch.linalg.qr(b.float(), mode='reduced')
    qa, ra = torch.linalg.qr(a.float().T, mode='reduced')
    u, s, vh = torch.linalg.svd(rb @ ra.T, full_matrices=False)
    k = min(rank, len(s)); root = s[:k].sqrt()
    return (qb @ u[:, :k]) * root[:, None].T, root[:, None] * (vh[:k] @ qa.T)
```

![Keeping the largest singular components of each LoRA module](/tech-blog/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-arch-en.webp)

## Did the patch pass?

Success went from 88.1% to 84.9%. The 95% confidence interval for the difference includes zero, so these runs leave the effect of compression uncertain.

| | HF Super (rank 96) | Super GSPO (original rank 96) | AgentRank32 (rank 32) |
|---|---|---|---|
| Success rate | 76.9% (123/160) | 88.1% (141/160) | 84.9% (135/159) |
| False completion | Unreported | 5.6% | 8.2% |
| Tool calls per episode | Unreported | 9.3 | 9.4 |
| Total tokens per success | Unreported | 46k | 49k |

![Development results and completion claims](/tech-blog/assets/images/thaki-paxis-agentrank32-lora-rank-compression-fig-fc-en.webp)

The share of runs where the agent declared success despite failing tests rose from 5.6% to 8.2%. Record the test exit status independently of the final message. Then inspect those disagreements before switching adapters, even if the overall pass rates look close.

```bash
hf download ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1 --local-dir paxis-adapter
bash paxis-adapter/serve/serve_vllm.sh paxis-adapter
python paxis-adapter/serve/example_client.py
```

## Sources and further reading

- [Thaki-Paxis-Super-27B-AgentRank32-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-AgentRank32-v0.1)
- [Thaki-Paxis-Super-27B-GSPO-v0.1](https://huggingface.co/ThakiCloud/Thaki-Paxis-Super-27B-GSPO-v0.1)
- [Comparing Thaki-Paxis Lite and Super on 100 bug fixes](/tech-blog/en/agentops/thaki-paxis-lite-super-27b-adapters/)
- [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)
