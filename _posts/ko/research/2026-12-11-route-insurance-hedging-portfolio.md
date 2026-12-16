---
title: "도구를 잘못 고른 에이전트, 언제 한 번 더 확인해야 할까"
seo_title: "도구를 잘못 고른 에이전트, 언제 한 번 더 확인해야 할까 | ThakiCloud"
seo_description: "두 번째 모델에 재확인을 맡기는 비용과 잘못된 선택 뒤에 이어지는 작업 비용을 비교하는 방법입니다."
excerpt: "두 번째 모델에 재확인을 맡기는 비용과 잘못된 선택 뒤에 이어지는 작업 비용을 비교하는 방법입니다."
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

에이전트가 잘못된 검색 도구를 골라도 빈 결과를 받고 바로 다시 시도할 수 있습니다. 반면 폐기된 도구가 그럴듯한 결과를 돌려주면 뒤의 여러 단계가 잘못된 전제에서 진행됩니다. 둘 다 선택 오류 한 건으로 집계되지만 복구 비용은 다릅니다.

## 한 번 더 묻는 비용

검토 한 번에 드는 비용이 1이고 잘못된 실행을 복구하는 비용이 20이라면, 같은 요청 100건 중 오류를 5건 막아야 본전입니다. 이미 끝낸 작업을 다시 해야 할수록 확인의 가치가 커집니다.

![실패 뒤에 다시 수행할 작업량에 따라 달라지는 손익분기점](/tech-blog/assets/images/posts/research/route-insurance-hedging-portfolio/fig2.webp)

## 규칙으로 걸러낼 오류와 판단이 필요한 오류

목록에서 삭제한 도구인지, 필수 인자가 비었는지는 코드로 확인할 수 있습니다. 설명이 비슷한 도구 둘 중 어느 쪽이 요청에 맞는지는 별도 판단이 필요합니다. 이번 분석은 두 모델의 선택을 비교하거나, 모호한 요청만 상위 모델에 넘기거나, 실행을 보류하는 경우까지 비교했습니다.

![검토 방법을 조합했을 때의 예상 비용과 효과](/tech-blog/assets/images/posts/research/route-insurance-hedging-portfolio/fig1.webp)

## 같은 원인으로 틀리면 두 번 물어도 소용이 없습니다

두 모델이 모두 오래된 목록을 읽는다면 같은 오답을 낼 수 있습니다. 예를 들어 논문은 한 번 잘못 고르면 이후 작업 12단계를 낭비하는 상황을 가정했습니다. 이 비용과 복구 확률은 운영 데이터에 맞춰 다시 계산해야 합니다. 운영 로그에서는 두 모델이 함께 틀린 건수와 최초 오류부터 복구까지 실제 진행한 단계 수를 먼저 세어야 합니다.

**논문 원문**

- [Hugging Face에서 논문과 부록 보기](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-11-route-insurance-hedging-portfolio)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 1](/tech-blog/assets/images/route-insurance-hedging-portfolio-slide-01.webp)
- [슬라이드 2](/tech-blog/assets/images/route-insurance-hedging-portfolio-slide-02.webp)
- [슬라이드 3](/tech-blog/assets/images/route-insurance-hedging-portfolio-slide-03.webp)
- [도표 4](/tech-blog/assets/images/posts/research/route-insurance-hedging-portfolio/fig3.webp)
- [슬라이드 4](/tech-blog/assets/images/route-insurance-hedging-portfolio-slide-04.webp)

</details>
