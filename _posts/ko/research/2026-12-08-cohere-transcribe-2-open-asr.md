---
title: "Cohere Transcribe 2로 한국어 음성 382개를 받아쓴 결과"
seo_title: "Cohere Transcribe 2로 한국어 음성 382개를 받아쓴 결과 | ThakiCloud"
seo_description: "FLEURS 한국어 테스트에서 글자 오류율은 3.49%였습니다. 코히어가 공개한 2.28%와 얼마나 차이가 나고, 실제 녹취 업무에는 어떤 평가가 더 필요한지 살펴봅니다."
excerpt: "FLEURS 한국어 테스트에서 글자 오류율은 3.49%였습니다. 코히어가 공개한 2.28%와 얼마나 차이가 나고, 실제 녹취 업무에는 어떤 평가가 더 필요한지 살펴봅니다."
date: 2026-12-08
tags:
  - speech-recognition
  - asr
  - cohere
  - transcribe-2
  - open-weight
  - word-timestamps
  - vllm-serving
  - forced-alignment
  - fleurs
canonical_url: "https://thakicloud.com/tech-blog/ko/research/cohere-transcribe-2-open-asr/"
categories: [research]
author_profile: true
toc: true
---

코히어의 Transcribe 2를 H100 한 장에서 실행해 한국어 음성 382개와 영어 음성 647개를 전사했습니다. 두 언어 모두 코히어가 공개한 FLEURS 결과보다 오류율이 높았습니다.

## 한국어는 글자, 영어는 단어로 셌습니다

| 언어 | 평가 단위 | 다키클라우드 | 코히어 공개값 |
|---|---|---:|---:|
| 한국어 | 글자 오류율(CER) | 3.49% | 2.28% |
| 영어 | 단어 오류율(WER) | 3.67% | 2.98% |

한국어 차이는 1.21%포인트, 영어 차이는 0.69%포인트입니다. 두 언어는 오류를 세는 단위가 다르므로 숫자만 보고 한국어를 더 잘 인식한다고 판단할 수 없습니다.

## 같은 음성에서도 점수가 달라지는 이유

‘삼십 분’과 ‘30분’을 같은 표현으로 처리하는지에 따라 글자 오류 수가 달라집니다. 띄어쓰기와 문장부호, 디코딩 설정도 영향을 줍니다. 두 평가의 세부 조건을 맞춰 다시 계산하기 전에는 어느 요인이 차이를 만들었는지 알 수 없습니다.

![전사와 단어별 시간 정보를 함께 출력하는 구조](/tech-blog/assets/images/posts/research/cohere-transcribe-2-open-asr/fig2-io.webp)

## 회의나 상담 전화에도 적용할 수 있을까

FLEURS는 낭독 음성 중심입니다. 대화가 겹치는 회의나 통신 잡음이 섞인 전화에서는 같은 결과를 기대하기 어렵습니다. 업무에서 중요한 인명, 제품명, 숫자를 별도로 채점하고 오류가 난 녹음 구간을 찾아 듣는 편이 도입 판단에 유용합니다.

예를 들어 상담원이 “십오만 원”이라고 말했는데 “오십만 원”으로 적혔다면 틀린 글자 수는 적어도 업무상 오류는 큽니다. 금액을 별도 필드로 추출해 원래 값과 대조하면 이런 오류가 전체 글자 수에 묻히지 않습니다.

## 참고 자료

- [한국어 음성인식 모델과 에이전트 연동](/tech-blog/ko/agentops/thaki-asr-paxis-voice-to-mission/)
- [모델 (Hugging Face)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- [Nano (Hugging Face)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [vLLM 서빙 레포](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm)
- [Cohere 공식 블로그](https://cohere.com/blog/transcribe-2)
- [기술 리포트](https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07)

<details markdown="1">
<summary>그림 더 보기</summary>

- [도표 1](/tech-blog/assets/images/posts/research/cohere-transcribe-2-open-asr/fig1-title.webp)
- [도표 2](/tech-blog/assets/images/posts/research/cohere-transcribe-2-open-asr/fig3-arch.webp)
- [도표 3](/tech-blog/assets/images/posts/research/cohere-transcribe-2-open-asr/fig4-bars.webp)

</details>
