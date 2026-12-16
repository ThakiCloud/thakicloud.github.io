---
title: "같은 설정으로 양자화한 Qwen3.8 두 버전, 왜 오답률을 다시 재야 할까"
excerpt: "조달 문서에 답이 없는 질문 240개에서 두 4비트 모델이 답을 지어낸 비율은 9.17%와 36.25%였습니다. 차이의 원인은 아직 확인되지 않았습니다."
seo_title: "같은 설정으로 양자화한 Qwen3.8 두 버전, 왜 오답률을 다시 재야 할까 | ThakiCloud"
seo_description: "조달 문서에 답이 없는 질문 240개에서 두 4비트 모델이 답을 지어낸 비율은 9.17%와 36.25%였습니다. 차이의 원인은 아직 확인되지 않았습니다."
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

한국어 조달 문서에서 근거를 찾지 못했을 때 모델은 답변을 보류해야 합니다. Qwen3.8-27B를 같은 설정으로 두 번 양자화하고 바로 이 상황을 시험했습니다.

## 같은 질문에서 22건과 87건

공개한 GPTQ 버전은 240개 중 22개, 다시 만든 버전은 87개 질문에 근거 없는 답을 냈습니다. 같은 평가에서 BF16 원본의 비율은 3.33%였습니다.

| 과제 | 지표 | 두 빌드의 차이 |
|---|---|---|
| GSM8K 영어 | strict | 3.56%p |
| GSM8K 영어 | flexible | 2.27%p |
| GSM8K 한국어 | strict / flexible | 2.13%p / 1.37%p |
| RAG 부재 정보 | 날조율 | 27.08%p |

## 양자화 방식의 차이와 재빌드 차이 구분하기

GPTQ와 AWQ를 한 번씩만 만들어 비교하면 그 차이가 알고리즘에서 왔는지, 같은 방법으로 다시 만들 때도 생기는지 구별하기 어렵습니다. 이번 두 번의 결과로 변동의 일반적인 크기나 원인까지 확정할 수는 없습니다.

다음 비교에서는 보정 데이터와 순서, 라이브러리 버전, 생성 설정을 기록하고 각 방식으로 여러 번 빌드해야 합니다. 일반 정답률과 근거가 없을 때 답변을 보류하는 비율도 따로 집계할 필요가 있습니다.

## 참고 자료

- [quantization-rebuild-noise-floor](https://huggingface.co/datasets/ThakiCloud/quantization-rebuild-noise-floor)
- [Qwen3.8-27B-W4A16-GPTQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-GPTQ)
- [Qwen3.8-27B-W4A16-AWQ](https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-AWQ)
- [Qwen3.8-27B-Human-KO-Safety-W4A16](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16)
- [Qwen3.8-27B-Human-KO-Safety-NVFP4](https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4)
