---
title: "한컴의 평정 업무 자동화, 500명의 학습 이력을 어떻게 처리했나"
excerpt: "해양경찰청 시범 사례에서 학습 이력 정리와 보고서 작성에 걸린 시간을 구분하고, 기존 시스템에 에이전트를 연결할 때 확인할 조건을 살펴봅니다."
seo_title: "한컴의 평정 업무 자동화, 500명의 학습 이력을 어떻게 처리했나 | ThakiCloud"
seo_description: "해양경찰청 시범 사례에서 학습 이력 정리와 보고서 작성에 걸린 시간을 구분하고, 기존 시스템에 에이전트를 연결할 때 확인할 조건을 살펴봅니다."
date: 2026-12-09
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - agentic-os
  - agent-orchestration
  - legacy-integration
  - agent-governance
  - audit-logging
  - enterprise-ai
  - agent-native-cloud
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/ko/agentops/the-agents-first-product-is-a-power-strip/"
---

한컴이 소개한 해양경찰청 시범 사업에서 약 500명의 학습 이력을 정리하는 상시학습 평정 업무가 30일에서 60분으로 줄었다고 합니다. 한 사람의 서류를 읽는 데 걸리는 시간보다 여러 시스템에서 기록을 모으는 작업에 눈길이 갑니다.

## 같은 사례에서도 업무별 차이가 큽니다

보도에 따르면 직장훈련 평정은 60분에서 5분, 보고서 작성은 60분에서 10분으로 줄었습니다. 상시학습 평정의 30일이 실제 투입한 근무 시간인지 대기를 포함한 기간인지는 구분해야 합니다. 이 수치들을 단순히 합쳐 인건비 절감률을 계산할 수는 없습니다.

## 원래 시스템을 유지하는 조건

한컴의 에이전틱 OS 베타는 기존 업무 시스템에 에이전트를 연결하는 방식을 택했습니다. 이런 구성에서는 한 사람의 이력이 여러 곳에 저장돼 있을 때 어느 기록을 최종 기준으로 삼을지 먼저 정해야 합니다.

## 자동으로 처리하지 않을 사례

동명이인이 있거나 교육 수료일이 평가 기간 경계에 걸린 경우를 생각해 볼 수 있습니다. 자동 집계한 점수에 원본 이력과 적용 규정을 연결하면 담당자가 예외 건만 다시 확인할 수 있습니다. 다음 시범 운영에서 처리 시간과 함께 볼 지표는 담당자가 수정한 건수와 그 사유입니다.

**출처**

- ["기존 시스템 교체 없이 AI 에이전트 연결"…한컴, '에이전틱 OS' 베타 출시](http://digitalchosun.dizzo.com/site/data/html_dir/2026/12/08/2026120880129.html)
