---
title: "Qwen4 35B를 24GB GPU에 올릴 때 필요한 시스템 메모리"
seo_title: "Qwen4 35B를 24GB GPU에 올릴 때 필요한 시스템 메모리 | ThakiCloud"
seo_description: "Ora 3.5bpw의 가중치 파일은 15.49GB지만 전체 다운로드는 27GB입니다. GPU와 시스템 메모리에 각각 무엇을 올리는지 살펴봅니다."
excerpt: "Ora 3.5bpw의 가중치 파일은 15.49GB지만 전체 다운로드는 27GB입니다. GPU와 시스템 메모리에 각각 무엇을 올리는지 살펴봅니다."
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
audiobook_note: "NotebookLM 오디오 개요 (AI 생성)"
---

Qwen4-35B-A3B의 Ora GGUF는 가중치 외에 연속된 토큰 조합을 조회하는 n-gram 테이블을 함께 씁니다. 두 파일의 합이 GPU 메모리보다 커도 실행할 수 있는 이유는 데이터 일부를 CPU 쪽 메모리에 두기 때문입니다.

## 파일 크기와 실행 중 메모리 구분하기

| 관점 | 3.5bpw | 2.6bpw |
|---|---|---|
| 다운로드 (가중치 + 테이블) | 27.0 GB | 23.4 GB |
| weights 파일 (첫 GGUF) | 15.49 GB | 11.87 GB |
| GPU 상주 | 14.0 GB | 11.1 GB |
| 시스템 RAM (테이블 + 임베딩) | 12.6 GB | 11.8 GB |
| 컨텍스트 1토큰당 추가 | ~14 kB | ~14 kB |

3.5bpw 구성에서는 GPU에 약 14GB가 올라가고 테이블과 임베딩이 시스템 RAM을 약 12.6GB 차지합니다. 여기에 실행 프로그램과 운영체제가 쓸 공간도 남겨야 합니다.

## 긴 문서를 넣으면 얼마나 더 필요할까

표의 토큰당 약 14kB를 적용하면 10만 토큰에 약 1.4GB가 추가됩니다. 단일 요청에 대한 단순 계산입니다. 동시에 여러 요청을 처리할 때는 각 요청이 유지하는 문맥과 실행기의 캐시 설정에 따라 달라집니다. 서버 용량은 목표 문맥 길이와 동시 요청 수를 함께 적용해 확인하세요.

## 참고 자료

- [Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF)
- [Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
