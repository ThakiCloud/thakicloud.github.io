---
title: "15.5GB짜리 Qwen4 GGUF를 받는데 왜 27GB가 필요할까"
seo_title: "15.5GB짜리 Qwen4 GGUF를 받는데 왜 27GB가 필요할까 | ThakiCloud"
seo_description: "Ora의 Qwen4 가중치와 공통 n-gram 테이블이 디스크, 시스템 메모리, GPU 메모리를 각각 얼마나 차지하는지 구분했습니다."
excerpt: "Ora의 Qwen4 가중치와 공통 n-gram 테이블이 디스크, 시스템 메모리, GPU 메모리를 각각 얼마나 차지하는지 구분했습니다."
date: 2026-12-10
lang: ko
tags:
  - qwen4
  - quantization
  - gguf
  - moe
  - low-bit
  - llama-cpp
  - mtp
  - self-hosting
categories: [llmops]
permalink: /ko/llmops/qwen4-35b-a3b-ora-gguf-quant/
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-ora-gguf-quant/"
header:
  teaser: /assets/images/qwen4-35b-a3b-ora-gguf-quant-hero.webp
audiobook: "https://drive.google.com/file/d/1vtz5ZLHG_2Yw6DjVV51BQ8RlPG_Q42BT/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
---

Qwen4-35B-A3B의 3.5bpw 버전에서 가장 먼저 보이는 파일은 15.49GB입니다. 실행에는 약 11.5GB짜리 n-gram 테이블이 더 필요합니다. 두 파일을 합치면 다운로드는 27GB에 이르지만 GPU가 이 전체를 담을 필요는 없습니다.

## 저장 공간과 실행 메모리를 따로 계산합니다

| 관점 | 3.5bpw | 2.6bpw |
|---|---|---|
| 다운로드 (가중치 + 테이블) | 27.0 GB | 23.4 GB |
| weights 파일 (첫 GGUF) | 15.49 GB | 11.87 GB |
| GPU 상주 | 14.0 GB | 11.1 GB |
| 시스템 RAM (테이블 + 임베딩) | 12.6 GB | 11.8 GB |
| 컨텍스트 1토큰당 추가 | ~14 kB | ~14 kB |

테이블과 임베딩 일부를 시스템 메모리에 두는 배치입니다. 16GB 카드에서 작은 버전을 선택하더라도 호스트에 남은 RAM이 부족하면 디스크에서 데이터를 자주 읽느라 응답이 느려질 수 있습니다.

![두 빌드에서 GPU와 시스템 메모리에 올라가는 데이터](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-quant-fig-io.webp)

## 긴 입력을 넣으면 얼마나 더 필요할까

표에 제시한 토큰당 약 14kB를 적용하면 3만 2천 토큰에 약 448MB가 더 필요합니다. 이는 한 요청의 단순 계산입니다. 동시에 여러 요청을 처리할 때는 각 요청의 캐시와 실행 중 임시 버퍼가 추가됩니다.

## 처음 띄울 때 기록할 수치

모델만 불러온 직후와 긴 입력을 처리할 때의 GPU 메모리를 각각 확인합니다. 동시에 시스템 RAM과 디스크 읽기량을 보면 메모리 부족이 어느 쪽에서 시작됐는지 알 수 있습니다. 마지막으로 실제 사용할 동시 요청 수에서 첫 토큰까지 걸리는 시간을 비교합니다.

| 모델 | 장치 | MTP 없이 | MTP 사용 | 프롬프트 처리 |
|---|---|---|---|---|
| 2.6bpw | T4 16GB | 50 tok/s | 59 tok/s | 975 tok/s |
| 2.6bpw | M6 32GB | 54 tok/s | 67 tok/s | 959 tok/s |
| 3.5bpw | A10G 24GB | 94 tok/s | 128 tok/s | 3,304 tok/s |
| 3.5bpw | M6 32GB | 49 tok/s | 64 tok/s | 852 tok/s |

## 참고 자료

- [Qwen4-35B-A3B의 이름에 없는 파라미터까지 세면 왜 57B일까?](/tech-blog/ko/owm/qwen4-35b-a3b-open-weight/)
- [Qwen4-35B-A3B 서빙 환경별 가중치 선택 가이드](/tech-blog/ko/llmops/qwen4-35b-a3b-day-zero-inference/)
- [Qwen4의 MTP 업데이트, 코드보다 긴 JSON에서 효과가 컸습니다](/tech-blog/ko/llmops/qwen4-35b-a3b-mtp-refresh/)
- [oracomputing/Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF)
- [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Qwen4를 12GB에 올린 빌드와 원본 점수 99.6%를 유지한 빌드](/tech-blog/ko/llmops/qwen4-35b-a3b-gsq-rco-quant/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 8](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-quant-slide-08.webp)
- [인포그래픽 1](/tech-blog/assets/images/posts/news/qwen4-35b-a3b-ora-gguf-quant/nlm-infographic-1.webp)
- [구조도](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-quant-fig-arch.webp)
- [성능 비교](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-quant-fig-bars.webp)
- [슬라이드 5](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-quant-slide-05.webp)
- [슬라이드 6](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-quant-slide-06.webp)
- [슬라이드 7](/tech-blog/assets/images/qwen4-35b-a3b-ora-gguf-quant-slide-07.webp)
- [인포그래픽 2](/tech-blog/assets/images/posts/news/qwen4-35b-a3b-ora-gguf-quant/nlm-infographic-2.webp)

</details>
