---
title: "에이전트가 다음 작업에 넘길 기록은 대화 전문일까, 변경 내역일까"
seo_title: "에이전트가 다음 작업에 넘길 기록은 대화 전문일까, 변경 내역일까 | ThakiCloud"
seo_description: "스킬이 매일 10%씩 바뀐다면 과거 기록의 절반가량이 일주일 안에 낡습니다. 대화 전체와 확인된 변경 내역을 넘기는 비용을 계산했습니다."
excerpt: "스킬이 매일 10%씩 바뀐다면 과거 기록의 절반가량이 일주일 안에 낡습니다. 대화 전체와 확인된 변경 내역을 넘기는 비용을 계산했습니다."
date: 2026-12-12
tags:
  - cross-session-memory
  - agent-memory-policies
  - memory-staleness-half-life
  - unattended-agent-loops
  - overnight-automation
  - context-compaction
  - cost-quality-frontier
  - self-evolving-harness
  - sra-bench
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/ko/research/night-keeper-cross-session-memory/"
categories: [research]
author_profile: true
toc: true
---

어제 대화에는 ‘배포 도구가 실패한다’고 적혀 있지만 밤사이에 수정이 끝났다면 어떻게 될까요? 오늘 에이전트가 어제의 대화만 읽으면 이미 해결한 문제를 다시 조사할 수 있습니다.

## 기록이 얼마나 빨리 낡는지 계산하기

각 항목이 하루에 10% 확률로 독립적으로 바뀐다고 가정하면 7일 동안 한 번도 바뀌지 않을 확률은 0.9의 7제곱, 약 48%입니다. 절반에 도달하는 시점은 약 6.6일입니다. 실제 서비스에서 관찰한 메모리 수명은 아닙니다.

## 네 가지 전달 방법의 차이

기록 없이 현재 상태를 다시 조회하면 매번 조회 비용이 듭니다. 대화 전문은 맥락이 풍부하지만 오래된 판단도 남습니다. 요약은 짧아져도 그 판단이 아직 유효한지 알려 주지 않습니다.

네 번째 방법은 실제 반영된 변경과 버전을 남기는 것입니다. 예컨대 ‘배포 실패’라는 요약 대신 어느 버전에서 실패했고 어떤 수정이 반영됐는지 기록합니다. 이 분석의 비용 가정에서는 시간이 지날수록 변경 내역을 넘기는 쪽이 유리했습니다. 실제 선택은 변경 빈도와 잘못된 기억 때문에 발생한 재작업 비용에 달려 있습니다.

## 참고 자료

- [논문 및 분석 자료](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-12-night-keeper-cross-session-memory)
