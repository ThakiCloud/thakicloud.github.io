---
title: "같은 설정으로 만든 Qwen3.8 4비트 모델이 서로 다른 답을 냈습니다"
excerpt: "문서에 답이 없는 질문 240개에서 두 GPTQ 빌드가 답을 지어낸 비율은 각각 9.17%와 36.25%였습니다."
seo_title: "같은 설정으로 만든 Qwen3.8 4비트 모델이 서로 다른 답을 냈습니다 | ThakiCloud"
seo_description: "문서에 답이 없는 질문 240개에서 두 GPTQ 빌드가 답을 지어낸 비율은 각각 9.17%와 36.25%였습니다."
date: 2026-12-13
tags:
  - 양자화
  - W4A16
  - GPTQ
  - AWQ
  - NVFP4
  - Qwen3.8
  - 재현성
author_profile: true
toc: true
toc_label: "목차"
lang: ko
permalink: /ko/llmops/qwen38-27b-four-bit-builds/
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen38-27b-four-bit-builds/"
categories:
  - llmops
  - product
---

조달 문서에 적혀 있지 않은 내용을 물으면 검색 서비스는 근거가 없다고 답해야 합니다. Qwen3.8-27B에 같은 GPTQ 설정을 두 번 적용하고 이 질문들만 따로 살펴보니 한쪽은 22건, 다른 쪽은 87건에서 없는 답을 만들었습니다.

![답이 없는 질문 240건에 대한 빌드별 응답 차이](/tech-blog/assets/images/qwen38-27b-four-bit-builds-fig-io.webp)

## 양자화 방법을 비교하기 전에

두 결과의 차이는 약 27%포인트입니다. 같은 설정으로 다시 만든 파일끼리도 이만큼 차이가 났습니다. GPTQ와 AWQ를 한 번씩만 비교하면 어떤 차이가 방식에서 왔고 어떤 차이가 개별 파일에서 왔는지 분리하기 어렵습니다.

| 과제 | 지표 | 두 빌드의 차이 |
|---|---|---|
| GSM8K 영어 | strict | 3.56%p |
| GSM8K 영어 | flexible | 2.27%p |
| GSM8K 한국어 | strict / flexible | 2.13pp / 1.37%p |
| RAG 부재 정보 | 날조율 | 27.08%p |

두 번의 결과로 모든 빌드의 변동 폭을 정할 수는 없습니다. 다만 큰 차이가 난 질문을 회귀 테스트로 남겨 둘 이유는 충분합니다.

## 정답을 맞혀도 채점 형식에 따라 점수가 달라집니다

수학 문제에서는 지정한 형식을 정확히 지켰는지와 최종 숫자가 맞았는지를 따로 봤습니다. 답을 파싱해 다음 프로그램에 전달하는 서비스라면 두 점수가 모두 중요합니다.

| | 영어 strict | 영어 flexible | 한국어 strict | 한국어 flexible |
|---|---|---|---|---|
| bf16 | 0.5542 | 0.5550 | 0.6149 | 0.6315 |
| W4A16 GPTQ | 0.5133 | 0.5641 | 0.5686 | 0.6505 |
| W4A16 AWQ | 0.4147 | 0.5299 | 0.5921 | 0.6156 |

## 배포 단위는 실제 사용할 파일입니다

같은 B200 한 장에서도 파일이 작은 W4A16 GPTQ 쪽의 첫 토큰은 더 늦게 나왔습니다. 가중치 저장 공간을 아끼는 것이 목표인지, 기다리는 시간을 줄이는 것이 목표인지에 따라 선택이 달라집니다.

| 빌드 | 최대 처리량(tok/s) | 첫 토큰 지연 | 크기 |
|---|---|---|---|
| NVFP4 (`-NVFP4-GPTQ-txt`) | 3,597.9 | 2.09초 | 30.14GB |
| W4A16 GPTQ | 1,022.8 | 10.66초 | 18.59GB |

서비스에 올릴 체크포인트의 해시, 추론 설정, 평가 질문을 함께 보관하면 다음 빌드에서 답변 거부율이 달라졌을 때 같은 조건으로 재확인할 수 있습니다.

## 참고 자료

- [quantization-rebuild-noise-floor 데이터셋](https://huggingface.co/datasets/ThakiCloud/quantization-rebuild-noise-floor)
- [W4A16 GPTQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-GPTQ)
- [W4A16 AWQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-AWQ)
- [Human-KO-Safety-W4A16](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16)
- [Human-KO-Safety-NVFP4](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4)
- [한국어 안전 정렬 글](/tech-blog/ko/research/humanko-korean-safety-alignment-beats-exaone/)
- [Qwen3.8 NVFP4 글](/tech-blog/ko/research/qwen38-nvfp4-fp8attn/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [구조도](/tech-blog/assets/images/qwen38-27b-four-bit-builds-fig-arch.webp)
- [성능 비교](/tech-blog/assets/images/qwen38-27b-four-bit-builds-fig-bars.webp)

</details>
