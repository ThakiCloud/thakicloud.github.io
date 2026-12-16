---
title: "ThakiEdu 1.7B에서 힌트·채점·출제 어댑터를 나눈 이유"
seo_title: "ThakiEdu 1.7B에서 힌트·채점·출제 어댑터를 나눈 이유 | ThakiCloud"
seo_description: "세 과제를 분리한 모델과 하나로 학습한 모델이 모두 평가 기준을 통과했습니다. 과제별 교체가 필요한 경우 두 구성이 어떻게 달라지는지 비교합니다."
excerpt: "세 과제를 분리한 모델과 하나로 학습한 모델이 모두 평가 기준을 통과했습니다. 과제별 교체가 필요한 경우 두 구성이 어떻게 달라지는지 비교합니다."
date: 2026-12-07
tags:
  - lora
  - multi-adapter
  - distillation
  - small-language-model
  - korean
  - education
  - answer-leakage
  - research-preview
permalink: /ko/research/thakiedu-1p7b-v02-task-adapters/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-1p7b-v02-task-adapters/"
audiobook: "https://drive.google.com/file/d/1NGKsR_b97yqHKdcaaUp7op5VxW3nFaGM/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
---

수학 튜터의 힌트를 고치면서 기존 채점 결과까지 바뀌면 이미 검수한 답안을 다시 확인해야 합니다. ThakiEdu 1.7B v0.2는 힌트 생성, 채점, 출제용 가중치를 따로 배포합니다.

## 같은 기반 모델에 세 가지 어댑터를 붙입니다

저장소의 `tutor/`는 풀이 힌트, `assessment/`는 채점, `exam/`은 문제 출제에 씁니다. 앱이 요청의 종류를 정한 뒤 해당 폴더의 어댑터를 불러옵니다. 과제별로 버전을 관리할 수 있지만 앱에서 잘못 선택하면 다른 형식의 응답이 돌아옵니다.

![과제별로 어댑터를 선택하는 과정](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-fig-io.webp)

## 채점 결과의 편차가 가장 컸습니다

각 과제에서 평가 문항 120개를 따로 두고 세 번씩 학습했습니다. 채점은 합성 평가 기준과 일치한 문항 수가 76개에서 86개까지 달라졌습니다. 출제는 세 번 모두 119개 이상이 검증을 통과했습니다.

| 어댑터 | 지표 (/120) | s28 · s29 · s30 | 평균 · 표준편차 | 통과 기준 |
|---|---|---|---|---|
| tutor | 힌트 검증 통과 | 102 · 100 · 102 | 101.33 · 1.155 | ≥ 94.3 |
| assessment | 합성 루브릭 라벨 일치 | 86 · 76 · 85 | 82.33 · 5.508 | ≥ 79.7 |
| exam | 문항 검증 통과 | 120 · 119 · 119 | 119.33 · 0.577 | ≥ 113.7 |
| 전체 (세 어댑터 합 / 360) | 평가 문항 통과율 | 0.8556 · 0.8194 · 0.85 | 0.8417 (최소 0.8194) | 평균 ≥ 0.81, 최소 ≥ 0.70 |

## 하나로 학습하면 얼마나 달라질까

같은 데이터로 세 과제를 함께 학습한 어댑터도 평가 기준을 통과했습니다. 대표 모델끼리 비교하면 과제별 어댑터가 360문항 중 306개, 통합 어댑터가 297개를 통과했습니다.

![과제별 어댑터와 통합 어댑터의 검증 통과 문항 수](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-fig-arch.webp)

차이는 아홉 문항이었습니다. 학습 초기값에 따라 점수가 달라지는 폭을 고려하면 분리 자체가 성능을 높였다고 말하기 어렵습니다. 채점 기준만 자주 바뀌는 서비스라면 다른 과제의 가중치를 그대로 둘 수 있다는 점이 더 직접적인 선택 이유입니다.

## 참고 자료

- [ThakiEdu-1.7B 증류 글](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/)
- [ThakiCloud/ThakiEdu-1.7B-v0.2](https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.2)
- [정답을 알려주지 않는 수학 힌트, 어디까지 학생에게 보여줄까?](/tech-blog/ko/research/thakiedu-tutor-1p7b-hint-without-answer-leak/)
- [행정 도구 호출 1.7B](/tech-blog/ko/research/thakiedu-admin-1p7b-school-tool-calling/)
- [문서 필드 추출 1.7B](/tech-blog/ko/research/thakiedu-document-1p7b-school-forms/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [인포그래픽 1](/tech-blog/assets/images/posts/news/thakiedu-1p7b-v02-task-adapters/nlm-infographic-1.webp)
- [슬라이드 1](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-slide-01.webp)
- [성능 비교](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-fig-bars.webp)
- [성능 비교](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-fig-bars2.webp)
- [슬라이드 2](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-slide-02.webp)
- [슬라이드 3](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/thakiedu-1p7b-v02-task-adapters-slide-04.webp)
- [인포그래픽 2](/tech-blog/assets/images/posts/news/thakiedu-1p7b-v02-task-adapters/nlm-infographic-2.webp)

</details>
