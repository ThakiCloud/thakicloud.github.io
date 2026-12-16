---
title: "정답을 알려주지 않는 수학 힌트, 어디까지 학생에게 보여줄까?"
seo_title: "정답을 알려주지 않는 수학 힌트, 어디까지 학생에게 보여줄까? | ThakiCloud"
seo_description: "ThakiEdu-Tutor-1.7B는 풀이 요약과 학생용 힌트를 따로 출력합니다. 모델 단독 평가에서 정답이 노출된 비율은 세 번의 학습 결과를 평균해 4.36%였습니다."
excerpt: "ThakiEdu-Tutor-1.7B는 풀이 요약과 학생용 힌트를 따로 출력합니다. 모델 단독 평가에서 정답이 노출된 비율은 세 번의 학습 결과를 평균해 4.36%였습니다."
date: 2026-12-07
tags:
  - tutoring
  - answer-leakage
  - guardrail
  - small-language-model
  - korean
  - education
  - lora
  - research-preview
permalink: /ko/research/thakiedu-tutor-1p7b-hint-without-answer-leak/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-tutor-1p7b-hint-without-answer-leak/"
audiobook: "https://drive.google.com/file/d/1YwQQHG8AaIMwOZ1mLBxea5RspdADccef/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
---

학생이 “어디서부터 풀어야 해요?”라고 물었을 때 답을 먼저 보여 주면 스스로 풀 기회를 잃습니다. ThakiEdu-Tutor를 연결할 때 가장 먼저 확인할 곳은 학생 화면에 전달하는 문자열입니다.

## 풀이 요약에는 정답이 들어갈 수 있습니다

출력은 `[풀이 요약]`과 `[최종 답변]`으로 나뉩니다. 앞부분에는 정답이 포함될 수 있어 학생에게는 뒤쪽 힌트만 보여 줘야 합니다. 구분자가 없을 때 원문 전체를 반환하는 예외 처리도 피해야 합니다.

![설명을 위해 만든 가상 문제와 힌트 예시](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-io.webp)

## 힌트에 답이 남았는지 따로 확인했습니다

정답을 알고 있는 합성 문제를 따로 보관한 뒤 학습에 참여하지 않은 27B 모델이 최종 답변을 판정했습니다. 세 번 학습한 모델의 평균 노출률은 4.36%였습니다. 판정 모델도 틀릴 수 있으므로 이 비율은 해당 평가 방식에 따른 결과입니다.

| 통과 기준 | 기준 | seed 28 · 29 · 30 | 집계 |
|---|---|---|---|
| 평가 문항 평균 (360문항) | 0.793 이상 | 0.8667 · 0.8917 · 0.8639 | 0.8741 |
| 평가 문항 최솟값 | 0.70 이상 | 세 seed 중 최솟값 | 0.8639 |
| tutor 평균 (/120, 가드 없음) | 99.0 이상 | 112 · 112 · 113 | 112.33 |
| assessment 평균 (/120) | 83.3 이상 | 81 · 89 · 80 | 83.33 |
| 모델 단독 정답 노출률 | 0.1179 이하 | 0.0414 · 0.0414 · 0.0479 | **0.0436** |

## 모델과 앱의 결과가 달라지는 지점

첫 출력에 답이 포함됐을 때 앱이 이를 걸러 다시 생성하면 학생에게 보이는 노출률은 달라집니다. 이때는 첫 응답의 노출률, 다시 생성한 횟수, 최종 노출률을 나눠 봐야 합니다. 계산 실수에 대한 힌트가 유용했는지는 학생 풀이를 따로 보아야 알 수 있습니다.

## 참고 자료

- [ThakiEdu-1.7B 증류 글](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/)
- [ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1)
- [1편 임베딩](/tech-blog/ko/research/thakiedu-embedding-korean-statute-retrieval/)
- [2편 리랭커 v0.1](/tech-blog/ko/research/thakiedu-reranker-korean-legal-rag/)
- [3편 안전 분류기](/tech-blog/ko/research/thakiedu-safety-568m-education-guardrail/)
- [행정 도구 호출 1.7B](/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/)
- [문서 필드 추출 1.7B](/tech-blog/ko/research/thakiedu-document-1p7b-school-forms/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [인포그래픽 1](/tech-blog/assets/images/posts/news/thakiedu-tutor-1p7b-hint-without-answer-leak/nlm-infographic-1.webp)
- [구조도](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-arch.webp)
- [슬라이드 1](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-slide-01.webp)
- [성능 비교](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-bars.webp)
- [슬라이드 2](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-slide-02.webp)
- [성능 비교](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-fig-bars2.webp)
- [슬라이드 3](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/thakiedu-tutor-1p7b-hint-without-answer-leak-slide-04.webp)
- [인포그래픽 2](/tech-blog/assets/images/posts/news/thakiedu-tutor-1p7b-hint-without-answer-leak/nlm-infographic-2.webp)

</details>
