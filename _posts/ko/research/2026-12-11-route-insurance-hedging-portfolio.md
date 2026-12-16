---
title: "에이전트의 도구 선택 오류를 줄이려면 어떤 검사를 먼저 할까"
seo_title: "에이전트의 도구 선택 오류를 줄이려면 어떤 검사를 먼저 할까 | ThakiCloud"
seo_description: "두 선택기의 판단을 대조하고 실행 전에 규칙을 검사하는 조합을 분석했습니다. 예상 절감액은 오류 비용을 어떻게 가정하느냐에 따라 달라집니다."
excerpt: "두 선택기의 판단을 대조하고 실행 전에 규칙을 검사하는 조합을 분석했습니다. 예상 절감액은 오류 비용을 어떻게 가정하느냐에 따라 달라집니다."
date: 2026-12-11
tags:
  - routing-risk-hedging
  - dual-router-agreement
  - deterministic-pre-verification
  - ambiguity-gated-tier-escalation
  - stop-loss-abstention
  - fault-injection-miss-cost
  - expected-value-frontier
  - unattended-agent-harness
  - sra-bench
  - h200-serving
canonical_url: "https://thakicloud.com/tech-blog/ko/research/route-insurance-hedging-portfolio/"
categories: [research]
author_profile: true
toc: true
---

잘못된 도구를 골라도 즉시 오류가 나면 한 번 더 시도하면 됩니다. 반대로 폐기된 도구가 그럴듯한 결과를 돌려주면 다음 단계까지 잘못 진행할 수 있습니다. 두 실패를 한 건씩 똑같이 세면 두 번째 문제에 드는 비용을 놓칩니다.

## 네 가지 검사를 비교한 방법

스킬 2,029개를 가정하고 두 선택기의 결과 대조, 실행 전 규칙 검사, 모호한 요청을 상위 모델에 넘기기, 손실이 커지기 전 중단하기를 비교했습니다. 각 검사의 비용과 오류를 잡을 확률은 가정값입니다.

기준 시나리오에서 앞의 두 검사를 함께 쓰면 하룻밤에 1.29달러를 들여 복구하지 못한 오류로 인한 예상 지출의 약 74%를 줄이는 것으로 계산됐습니다. 실제 서비스에서 확인한 절감률은 아닙니다.

## 검사를 더 붙일 때 생기는 중복

두 검사가 같은 오류를 잡으면 두 번째 검사에도 비용은 들지만 이미 막은 손실을 다시 줄일 수는 없습니다. 운영 기록에서는 각 검사가 단독으로 잡은 건수와 앞선 검사를 통과한 뒤 새로 잡은 건수를 구분해야 합니다.

## 참고 자료

- [논문 및 분석 자료](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-11-route-insurance-hedging-portfolio)
