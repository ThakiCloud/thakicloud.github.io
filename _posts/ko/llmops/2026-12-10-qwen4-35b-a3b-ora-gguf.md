---
title: "Qwen4 GGUF 두 버전, 수학과 도구 호출 성능은 얼마나 달랐나"
excerpt: "Ora의 2.6비트와 3.5비트 버전은 코딩보다 수학 문제에서 더 큰 차이를 보였습니다. 용도별 평가 점수를 비교했습니다."
seo_title: "Qwen4 GGUF 두 버전, 수학과 도구 호출 성능은 얼마나 달랐나 | ThakiCloud"
seo_description: "Ora의 2.6비트와 3.5비트 버전은 코딩보다 수학 문제에서 더 큰 차이를 보였습니다. 용도별 평가 점수를 비교했습니다."
date: 2026-12-10
last_modified_at: 2026-12-16
lang: ko
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
tags:
  - qwen4
  - quantization
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - llm-serving
  - self-hosting
categories:
  - llmops
permalink: /ko/llmops/qwen4-35b-a3b-ora-gguf/
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-ora-gguf/"
header:
  teaser: /assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-title.webp
audiobook: "https://drive.google.com/file/d/1xIXQOI6dadreKZf-bbDW2TaVx__I3rqo/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

Qwen4-35B-A3B를 16GB GPU에 맞추려는 경우 Ora 2.6bpw가 후보입니다. 24GB를 쓸 수 있다면 3.5bpw도 검토할 수 있습니다. bpw는 가중치 하나를 저장하는 데 쓰는 평균 비트 수입니다.

## 평균 점수가 가리는 차이

원본 대비 점수 유지율은 2.6bpw가 97.9%, 3.5bpw가 99.7%입니다. 이 비율을 실제 요청의 정답률로 읽으면 안 됩니다. 수학 평가 AIME25에서 두 버전은 87.9점과 92.9점으로 5점 차이지만 코드 작성 평가 MBPP+에서는 1.3점 차이입니다.

| 벤치마크 | 원본 | Unsloth 2.5 | Ora 2.6 | GSQ-RCO 3.5 | Ora 3.5 |
|---|---:|---:|---:|---:|---:|
| IFEval | 77.8 | 80.4 | 79.7 | 80.2 | 78.4 |
| AIME25 | 94.2 | 82.9 | 87.9 | 92.9 | 92.9 |
| MBPP+ | 87.0 | 84.4 | 84.9 | 88.9 | 86.2 |
| BFCL 단일턴 | 79.3 | 80.3 | 79.2 | 79.5 | 79.9 |
| BFCL 멀티턴 | 56.5 | 50.7 | 54.2 | 49.2 | 56.1 |
| 유지율 | 100% | 95.9% | 97.9% | 98.3% | 99.7% |

여러 차례 도구를 호출하는 작업이라면 BFCL 멀티턴 행을 먼저 보세요. 같은 3.5bpw라도 GSQ-RCO와 Ora의 점수는 49.2와 56.1입니다. 압축률을 맞춰도 같은 성능을 기대하기 어렵습니다.

## 2.6bpw 실행 예시

공유 n-gram 테이블까지 포함한 다운로드 용량은 약 23.4GB입니다. 실행 전에 디스크와 시스템 메모리도 확인하세요.

```bash
llama-server -hf oracomputing/Qwen4-35B-A3B-Ora-GGUF:2.6bpw -ngl 999 -fa on -c 65536 -ctk q8_0 -ctv q8_0 \
  --spec-type draft-mtp --lazy-mode off --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --presence-penalty 0.0
```

## 참고 자료

- [oracomputing 발표](https://x.com/oracomputing/status/2130718145732280438)
- [hjguyhan 발표](https://x.com/hjguyhan/status/2130899007107129782)
- [Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF)
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
