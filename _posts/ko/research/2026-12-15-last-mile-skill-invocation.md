---
title: "에이전트가 맞는 도구를 찾고도 작업에 실패하는 이유"
seo_title: "에이전트가 맞는 도구를 찾고도 작업에 실패하는 이유 | ThakiCloud"
seo_description: "도구 검색과 선택, 인자 입력, 실행을 나눠 가정값으로 계산했습니다. 검색 후보에 정답이 있는 비율 86.7%와 작업 완료율은 어떻게 다를까요?"
excerpt: "도구 검색과 선택, 인자 입력, 실행을 나눠 가정값으로 계산했습니다. 검색 후보에 정답이 있는 비율 86.7%와 작업 완료율은 어떻게 다를까요?"
date: 2026-12-15
tags:
  - skill-invocation-correctness
  - end-to-end-success-decomposition
  - routing-invocation-execution-factors
  - invocation-context-policy
  - skill-documentation-handoff
  - tool-argument-filling
  - cost-quality-frontier
  - unattended-agent-harness
  - sra-bench
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/ko/research/last-mile-skill-invocation/"
categories: [research]
author_profile: true
toc: true
---

기차표 조회 도구가 검색 결과에 있어도 에이전트가 예약 도구를 고르면 실패합니다. 조회 도구를 골랐더라도 날짜를 잘못 넘기면 원하는 열차를 찾지 못합니다.

## 후보 다섯 개에서 완료까지

아래는 스킬 2,029개를 둔 환경을 가정한 **계산 예시**입니다. 이번 분석에서 새로 실행해 측정한 성공률은 없습니다.

| 단계 | 비율 | 의미 |
|---|---:|---|
| 검색 | 86.7% | 후보 다섯 개 안에 정답이 있음 |
| 선택 | 48.9% | 첫 번째로 고른 도구가 맞음 |
| 호출 및 실행 | 58.62% | 올바른 도구를 고른 경우 중 작업까지 마친 비율로 가정 |

첫 번째 도구만 쓰고 설명서 전체를 제공하는 조건에서 예상 완료율은 48.9% × 58.62% ≈ **28.7%**입니다. 86.7%와의 차이 중 37.8%포인트는 선택 단계에서, 약 20.2%포인트는 그 이후에 생깁니다.

## 어디를 먼저 고칠까

실제 요청 기록에서 정답이 후보에 있었는데 다른 도구를 고른 경우와, 맞는 도구에 잘못된 인자를 넘긴 경우를 따로 세면 됩니다. 전자가 많으면 후보 정렬을, 후자가 많으면 필수 인자 설명과 호출 예시를 먼저 시험할 근거가 생깁니다.

## 참고 자료

- [논문 및 분석 자료](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-15-last-mile-skill-invocation)
