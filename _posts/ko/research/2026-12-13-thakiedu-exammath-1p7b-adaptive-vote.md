---
title: "수학 시험 문항을 만들 때 세 답이 같으면 투표를 멈춰도 될까?"
seo_title: "수학 시험 문항을 만들 때 세 답이 같으면 투표를 멈춰도 될까? | ThakiCloud"
seo_description: "ThakiEdu-ExamMath에서 조기 종료로 생성 토큰을 39.7% 줄였습니다. 대신 한 문항의 평균 응답 시간은 0.75초에서 1.03초로 늘었습니다."
excerpt: "ThakiEdu-ExamMath에서 조기 종료로 생성 토큰을 39.7% 줄였습니다. 대신 한 문항의 평균 응답 시간은 0.75초에서 1.03초로 늘었습니다."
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

ThakiEdu-ExamMath는 한국어 시험 문항과 정답, 풀이를 함께 생성합니다. 문제를 대량으로 만들 때와 교사가 한 문항의 결과를 기다릴 때는 유리한 설정이 다릅니다. 같은 모델로 답을 여덟 번 생성하는 과정에서 언제 멈출지를 바꿔 봤습니다.

## 세 번 만에 답이 일치한 문항

기본 설정인 `full_vote`는 답 여덟 개를 한 번에 생성합니다. `adaptive_vote`는 먼저 세 개만 만듭니다. 셋이 모두 같으면 그 답을 채택하고, 하나라도 다르면 나머지 표를 받습니다.

```mermaid
flowchart TB
    A[문항 프롬프트] --> M{모드}
    M -->|full_vote 기본값| F[8표 한 번에 표집]
    F --> V[다수결 규칙 적용<br/>동률 또는 유효 표 4 미만이면 기권]
    M -->|adaptive_vote| K[먼저 3표 표집]
    K --> C{3표 모두 유효하고<br/>값이 같은가}
    C -->|예| E[그 값으로 종료<br/>1라운드]
    C -->|아니오| P[5표 추가 표집<br/>2라운드]
    P --> V
    V --> O[문항 출력 또는 기권]
    E --> O
```

세 답이 일치해도 같은 오답을 반복했을 수 있습니다. 그래서 줄어든 토큰과 함께 여덟 표를 끝까지 받았을 때보다 얼마나 더 틀렸는지 확인했습니다.

## 한꺼번에 처리할 때 절약한 비용

| `adaptive_vote` 대 `full_vote` | 값 |
|---|---|
| 정확도 손실 (full − adaptive) | 0.13%p (95% CI 0.03~0.26%p) |
| 문항당 생성 횟수 | 8.0 → 4.751 (−40.6%) |
| 문항당 생성 토큰 | 2,446.5 → 1,476.4 (−39.7%) |
| 배치 wall 시간 (vLLM 오프라인 배치) | 약 0.49~0.58배 |
| 단일 요청 평균 지연 (48문항) | 0.75초 → 1.03초 (1.38배) |

새로 만든 1,008문항에서 생성 토큰은 약 40% 줄었고 정확도는 0.13%포인트 낮아졌습니다. 문항을 미리 만들어 검수하는 작업이라면 배치가 끝나는 시간이 짧아진다는 점이 유용합니다.

## 한 명이 기다릴 때는 여덟 표가 더 빠릅니다

기본 모드는 여덟 답을 병렬로 만듭니다. 조기 종료 모드는 앞선 세 답이 다르면 첫 실행이 끝난 뒤에야 다음 실행을 요청할 수 있습니다. 단일 요청 48개에서 관찰한 지연 차이는 이 두 번째 대기 때문에 생깁니다.

실시간 요청은 기본값을 유지하고, 오프라인 처리에서 토큰 예산이 빠듯할 때 다음 옵션을 비교할 수 있습니다.

아래 명령에서 `ADAPTER_DIR`은 내려받은 어댑터의 디렉터리입니다.

```bash
# 기본값: full_vote
python examples/adaptive_vote_example.py --adapter "$ADAPTER_DIR" --kind mcq

# 대량 생성용: adaptive_vote
python examples/adaptive_vote_example.py --adapter "$ADAPTER_DIR" --mode adaptive_vote --kind short

# 모델 없이 투표 논리만 점검
python examples/adaptive_vote_example.py --selftest
```

## 참고 자료

- [ThakiEdu-1.7B 증류](/tech-blog/ko/research/thakiedu-1p7b-structured-distillation/)
- [정답을 알려주지 않는 수학 힌트, 어디까지 학생에게 보여줄까?](/tech-blog/ko/research/thakiedu-tutor-1p7b-hint-without-answer-leak/)
- [ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1](https://huggingface.co/ThakiCloud/ThakiEdu-ExamMath-1.7B-v0.1)
- [ThakiEdu 생태계 소개](/tech-blog/ko/research/building-thakiedu-model-ecosystem/)
- [ThakiEdu 1.7B에서 힌트·채점·출제 어댑터를 나눈 이유](/tech-blog/ko/research/thakiedu-1p7b-v02-task-adapters/)
