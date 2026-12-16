---
title: "Qwen4 파생 모델의 다운로드가 원본보다 많았던 이유를 읽는 법"
excerpt: "12월 6일 Hugging Face의 저장소별 집계에는 여러 양자화 파일과 행동이 달라진 파생 모델이 섞여 있습니다. 숫자만으로 사용자 수나 선호도를 비교하기 어렵습니다."
seo_title: "Qwen4 파생 모델의 다운로드가 원본보다 많았던 이유를 읽는 법 | ThakiCloud"
seo_description: "12월 6일 Hugging Face의 저장소별 집계에는 여러 양자화 파일과 행동이 달라진 파생 모델이 섞여 있습니다. 숫자만으로 사용자 수나 선호도를 비교하기 어렵습니다."
date: 2026-12-06
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - qwen4
  - uncensored
  - abliteration
  - open-weight
  - huggingface
  - gguf
  - self-hosting
  - model-provenance
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/ko/news/qwen4-35b-a3b-uncensored-takeover/"
---

Qwen4 공개 이틀 뒤 Hugging Face에서 공식 저장소의 다운로드는 약 10만 건, 한 커뮤니티 GGUF 저장소는 약 1,125만 건이었습니다. 이 수치만 보면 사용자가 원본보다 파생 모델을 압도적으로 선호하는 것처럼 보입니다.

## 집계 단위는 저장소입니다

| 리포지토리 | 성격 | 누적 다운로드 (12-06) |
|---|---|---|
| unsloth/Qwen4-35B-A3B-GGUF | 양자화 래더 | 11,246,009 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | abliterated | 1,876,298 |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | abliterated | 228,587 |
| Qwen/Qwen4-35B-A3B | 공식 가중치 | 102,783 |

원본 가중치를 직접 변환하지 않고도 기기에 맞는 파일을 고를 수 있는 저장소에는 여러 용량의 빌드가 함께 올라옵니다. 같은 사람이 서로 다른 파일을 받거나 여러 장비에서 반복해 내려받을 수 있으므로 다운로드 건수를 고유 사용자 수로 바꿀 수 없습니다.

## 같은 모델 이름이 같은 동작을 보장하지 않습니다

일부 배포자는 메모리 절약을 위해 정밀도만 바꾸고, 다른 배포자는 거절 행동에 영향을 주는 변경까지 적용합니다. 제한된 질문으로 확인한 커뮤니티 시연은 전체 모델의 품질과 안전성을 대표하지 않습니다.

![원본에서 파생된 배포 파일의 변경 범위](/tech-blog/assets/images/qwen4-35b-a3b-uncensored-takeover-fig-arch.webp)

## 서비스에 남겨야 할 모델 이름

배포 이력에 Qwen4라고만 적으면 문제가 생겼을 때 같은 파일을 찾기 어렵습니다. 저장소 소유자와 리비전, 실제 파일명과 해시를 남기고 변환 과정에서 무엇이 달라졌는지 확인해야 이전 응답을 재현할 수 있습니다.

## 참고 자료

- [Qwen4-35B-A3B의 이름에 없는 파라미터까지 세면 왜 57B일까?](/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/)
- [Qwen4-35B-A3B 서빙 환경별 가중치 선택 가이드](/tech-blog/ko/llmops/qwen4-35b-a3b-day-zero-inference/)
- [Abliteration: 방향 하나를 빼서 만든 무검열 모델](/tech-blog/ko/research/abliteration-refusal-direction-explained/)
- [27B를 16GB에 넣는 수학](/tech-blog/ko/llmops/qwen4-27b-16gb/)
- [반도체에는 원산지 증명서가 있고, 모델에는 없습니다](/tech-blog/ko/agentops/model-provenance-and-audit-trail/)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [x.com/hjguyhan/status/2129425996537536674](https://x.com/hjguyhan/status/2129425996537536674)

<details markdown="1">
<summary>그림 더 보기</summary>

- [성능 비교](/tech-blog/assets/images/qwen4-35b-a3b-uncensored-takeover-fig-bars.webp)
- [입출력 예시](/tech-blog/assets/images/qwen4-35b-a3b-uncensored-takeover-fig-io.webp)

</details>
