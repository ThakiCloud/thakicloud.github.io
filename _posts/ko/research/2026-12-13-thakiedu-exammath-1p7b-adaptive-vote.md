---
title: "수학 답안 투표를 일찍 끝냈더니 토큰은 줄고 응답은 늦어졌습니다"
seo_title: "수학 답안 투표를 일찍 끝냈더니 토큰은 줄고 응답은 늦어졌습니다 | ThakiCloud"
seo_description: "ThakiEdu-ExamMath에서 처음 세 답이 같으면 생성을 멈춰 토큰을 39.7% 줄였습니다. 단일 요청은 평균 0.75초에서 1.03초로 늘었습니다."
excerpt: "ThakiEdu-ExamMath에서 처음 세 답이 같으면 생성을 멈춰 토큰을 39.7% 줄였습니다. 단일 요청은 평균 0.75초에서 1.03초로 늘었습니다."
date: 2026-12-13
tags:
  - self-consistency
  - majority-voting
  - inference-efficiency
  - exam-item-generation
  - math
  - small-language-model
  - korean
  - education
  - lora
  - research-preview
permalink: /ko/research/thakiedu-exammath-1p7b-adaptive-vote/
categories: [research]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
lang: ko
canonical_url: "https://thakicloud.com/tech-blog/ko/research/thakiedu-exammath-1p7b-adaptive-vote/"
---

## 여덟 번을 한꺼번에 뽑을까, 세 번만 먼저 뽑을까

기본 설정인 `full_vote`는 답을 여덟 개 동시에 생성해 투표합니다. `adaptive_vote`는 세 개를 먼저 생성합니다. 세 답이 모두 유효하고 같은 값이면 바로 끝내고, 하나라도 다르거나 읽을 수 없으면 다섯 개를 더 생성해 여덟 표를 모두 셉니다.

## 문항 1,008개에서 확인한 차이

| `adaptive_vote` 대 `full_vote` | 값 |
|---|---|
| 정확도 손실 (full − adaptive) | 0.13%p (95% CI 0.03~0.26%p) |
| 문항당 생성 횟수 | 8.0 → 4.751 (−40.6%) |
| 문항당 생성 토큰 | 2,446.5 → 1,476.4 (−39.7%) |
| 배치 처리 시간 (vLLM 오프라인 배치) | 약 0.49~0.58배 |
| 단일 요청 평균 지연 (48문항) | 0.75초 → 1.03초 (1.38배) |

정확도는 평균 0.13%포인트 낮아졌습니다. 대량 생성에서는 두 번째 단계가 필요 없는 문항이 빠지면서 전체 처리 시간이 줄었습니다. 반면 단일 요청 48개를 따로 재보면 추가 생성이 필요한 요청은 첫 세 답이 끝날 때까지 기다려야 했습니다.

문제 은행을 일괄 생성할 때는 전체 처리 시간을, 학생이 화면에서 답을 기다릴 때는 요청별 지연을 기준으로 고르는 편이 좋습니다.

## 두 모드 실행하기

```bash
# 기본값: full_vote
python examples/adaptive_vote_example.py --adapter "./adapter" --kind mcq

# 대량 생성용: adaptive_vote
python examples/adaptive_vote_example.py --adapter "./adapter" --mode adaptive_vote --kind short

# 모델 없이 투표 논리만 점검
python examples/adaptive_vote_example.py --selftest
```

## 참고 자료

- [ThakiEdu-ExamMath-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1)
