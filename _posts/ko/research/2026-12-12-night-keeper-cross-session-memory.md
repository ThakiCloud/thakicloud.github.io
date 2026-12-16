---
title: "에이전트가 어제의 작업을 이어갈 때 무엇을 기억해야 할까"
seo_title: "에이전트가 어제의 작업을 이어갈 때 무엇을 기억해야 할까 | ThakiCloud"
seo_description: "도구 이름과 설정이 바뀌는 환경에서 전체 대화, 요약, 변경 기록을 다음 세션에 넘기는 비용과 오류 가능성을 비교했습니다."
excerpt: "도구 이름과 설정이 바뀌는 환경에서 전체 대화, 요약, 변경 기록을 다음 세션에 넘기는 비용과 오류 가능성을 비교했습니다."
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

어제 배포에 쓴 도구가 오늘 아침에는 사라졌습니다. 대화를 통째로 넘겨받은 에이전트는 어제 성공했던 명령까지 정확히 기억합니다. 정작 그 명령을 다시 쓸 수 있는지는 모릅니다.

## 네 가지 방식으로 이어서 작업한다면

| 다음 세션으로 넘기는 자료 | 남는 정보 | 다시 확인할 부분 |
|---|---|---|
| 없음 | 현재 환경에서 조회한 값 | 이전에 실패한 시도와 이유 |
| 전체 대화 | 판단 과정과 명령 이력 | 더는 유효하지 않은 설정 |
| 대화 요약 | 목표와 남은 일 | 요약 과정에서 빠진 제약 |
| 변경 기록 | 적용한 변경과 버전 | 변경을 결정한 배경 |

## 시간이 지나도 남겨야 할 정보

사용자가 왜 이전 버전으로 되돌리려 했는지는 대화에 남습니다. 지금 어떤 버전이 배포돼 있는지는 실행 환경에서 다시 조회할 수 있습니다. 두 정보를 같은 방식으로 저장하면 이미 바뀐 설정이 다음 작업의 출발점이 될 수 있습니다.

## 매일 10%씩 바뀐다고 가정하면

어떤 항목이 매일 독립적으로 10% 확률로 바뀐다면 일주일 뒤에도 그대로일 확률은 0.9의 7제곱, 약 48%입니다. 절반이 남는 데 걸리는 6.6일은 이 가정에서 계산한 값입니다. 실제 서비스에서 확인한 메모리의 유효기간은 아닙니다.

![변경 빈도와 경과 일수에 따른 메모리 보관 방식별 예상 효과](/tech-blog/assets/images/posts/research/night-keeper-cross-session-memory/fig1-net-benefit-vs-age.webp)

## 대화 기록과 변경 기록을 나눠 보관하는 방법

바로 이어서 하는 작업에는 방금 시도한 명령과 실패 이유가 유용합니다. 며칠 뒤 재개한다면 목표, 완료한 변경, 남은 질문만 넘기고 도구 목록은 새로 읽는 방법이 있습니다.

한꺼번에 여러 도구의 이름을 바꾸는 환경에서는 독립적으로 변경된다는 계산이 맞지 않습니다. 이런 경우에는 경과 일수보다 목록의 버전이 달라졌는지 먼저 확인하는 편이 낫습니다.

**논문 원문**

- [Hugging Face에서 논문과 부록 보기](https://huggingface.co/datasets/thaki-AI/daily-paper-2026-12-12-night-keeper-cross-session-memory)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 1](/tech-blog/assets/images/night-keeper-cross-session-memory-slide-01.webp)
- [슬라이드 2](/tech-blog/assets/images/night-keeper-cross-session-memory-slide-02.webp)
- [슬라이드 3](/tech-blog/assets/images/night-keeper-cross-session-memory-slide-03.webp)
- [도표 4](/tech-blog/assets/images/posts/research/night-keeper-cross-session-memory/fig2-cost-quality-frontier.webp)
- [슬라이드 4](/tech-blog/assets/images/night-keeper-cross-session-memory-slide-04.webp)

</details>
