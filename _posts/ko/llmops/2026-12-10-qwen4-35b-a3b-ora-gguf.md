---
title: "Qwen4-35B-A3B용 Ora GGUF 두 버전, 어떤 작업에서 차이가 날까"
excerpt: "3.5비트와 2.6비트 버전의 평균 점수는 비슷하지만 수학 문제에서는 차이가 커집니다. 도구 호출과 생성 속도도 함께 비교했습니다."
seo_title: "Qwen4-35B-A3B용 Ora GGUF 두 버전, 어떤 작업에서 차이가 날까 | ThakiCloud"
seo_description: "3.5비트와 2.6비트 버전의 평균 점수는 비슷하지만 수학 문제에서는 차이가 커집니다. 도구 호출과 생성 속도도 함께 비교했습니다."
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
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
---

Ora의 3.5bpw 버전은 원본 평균 점수의 99.7%, 2.6bpw 버전은 97.9%를 유지했습니다. 이 수치는 문제의 99.7%를 맞혔다는 뜻이 아닙니다. 같은 방식으로 평가한 원본 점수에 대한 비율입니다.

## 수학 문제에서는 평균보다 차이가 큽니다

| 벤치마크 | 원본 | Unsloth 2.5 | Ora 2.6 | GSQ-RCO 3.5 | Ora 3.5 |
|---|---:|---:|---:|---:|---:|
| IFEval | 77.8 | 80.4 | 79.7 | 80.2 | 78.4 |
| AIME25 | 94.2 | 82.9 | 87.9 | 92.9 | 92.9 |
| MBPP+ | 87.0 | 84.4 | 84.9 | 88.9 | 86.2 |
| BFCL 단일턴 | 79.3 | 80.3 | 79.2 | 79.5 | 79.9 |
| BFCL 멀티턴 | 56.5 | 50.7 | 54.2 | 49.2 | 56.1 |
| 유지율 | 100% | 95.9% | 97.9% | 98.3% | 99.7% |

수학 평가인 AIME25에서 원본은 94.2점, 3.5bpw는 92.9점, 2.6bpw는 87.9점이었습니다. 두 Ora 버전 사이에 5점 차이가 났습니다. 반면 여러 차례 도구를 호출하는 과제에서는 빌드 간 순서가 달라집니다. 계산이 많은 요청과 도구 호출이 많은 요청을 섞어 한 점수로 만들면 이 차이가 사라집니다.

![평가 항목별 원본과 양자화 버전의 점수](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-bars.webp)

## 속도를 비교할 때는 같은 장비의 두 열을 봅니다

| 빌드 | 디바이스 | MTP off | MTP on | 프롬프트 처리 | 최대 컨텍스트 |
|---|---|---:|---:|---:|---:|
| 2.6bpw | T4 16GB | 50 tok/s | 59 tok/s | 975 tok/s | 224K |
| 2.6bpw | M6 32GB | 54 tok/s | 67 tok/s | 959 tok/s | 768K |
| 3.5bpw | A10G 24GB | 94 tok/s | 128 tok/s | 3,304 tok/s | 448K |
| 3.5bpw | M6 32GB | 49 tok/s | 64 tok/s | 852 tok/s | 640K |

장비가 다른 행을 바로 비교하면 양자화 효과와 GPU 성능이 섞입니다. 한 행에서 다음 토큰을 여러 개 예측하는 MTP를 켜고 끈 차이부터 확인하는 편이 정확합니다.

## 모델을 받을 때 빠뜨리기 쉬운 파일

두 버전은 약 11.5GB의 n-gram 테이블을 공유합니다. 먼저 사용할 가중치와 공통 파일을 준비하고, 같은 질문 목록으로 출력과 지연을 비교할 수 있습니다.

```bash
llama-server -hf oracomputing/Qwen4-35B-A3B-Ora-GGUF:2.6bpw -ngl 999 -fa on -c 65536 -ctk q8_0 -ctv q8_0 \
  --spec-type draft-mtp --lazy-mode off --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --presence-penalty 0.0
```

## 참고 자료

- [Qwen4-35B-A3B의 이름에 없는 파라미터까지 세면 왜 57B일까?](/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/)
- [Qwen4를 12GB에 올린 빌드와 원본 점수 99.6%를 유지한 빌드](/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/)
- [@oracomputing 공개 (1/4)](https://x.com/oracomputing/status/2130718145732280438)
- [@hjguyhan](https://x.com/hjguyhan/status/2130899007107129782)
- [oracomputing/Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Qwen4의 MTP 업데이트, 코드보다 긴 JSON에서 효과가 컸습니다](/tech-blog/ko/llmops/qwen4-35b-a3b-mtp-refresh/)
- [Qwen4-35B-A3B 서빙 환경별 가중치 선택 가이드](/tech-blog/ko/llmops/qwen4-35b-a3b-day-zero-inference/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-arch.webp)
- [슬라이드 1](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-slide-01.webp)
- [인포그래픽 1](/tech-blog/assets/images/posts/news/qwen4-35b-a3b-ora-gguf/nlm-infographic-1.webp)
- [슬라이드 2](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-slide-02.webp)
- [입출력 예시](/tech-blog/assets/images/posts/llmops/qwen4-35b-a3b-ora-gguf/qwen4-35b-a3b-ora-gguf-fig-io.webp)
- [슬라이드 3](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-slide-04.webp)
- [인포그래픽 2](/tech-blog/assets/images/posts/news/qwen4-35b-a3b-ora-gguf/nlm-infographic-2.webp)

</details>
