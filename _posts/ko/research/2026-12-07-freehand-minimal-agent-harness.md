---
title: "Microsoft Freehand는 에이전트에게 어떤 결정을 맡겼나"
seo_title: "Microsoft Freehand는 에이전트에게 어떤 결정을 맡겼나 | ThakiCloud"
seo_description: "프롬프트와 도구 구성을 줄인 Freehand가 11개 평가 설정에서 기록한 결과와 업무 자동화에 적용하기 어려운 조건을 살펴봅니다."
excerpt: "프롬프트와 도구 구성을 줄인 Freehand가 11개 평가 설정에서 기록한 결과와 업무 자동화에 적용하기 어려운 조건을 살펴봅니다."
date: 2026-12-07
tags:
  - freehand
  - agent-harness
  - minimal-harness
  - bitter-lesson
  - microsoft-agentopt
  - context-self-management
  - per-turn-metering
  - cost-optimization
  - terminal-bench
  - osworld
canonical_url: "https://thakicloud.com/tech-blog/ko/research/freehand-minimal-agent-harness/"
categories: [research]
author_profile: true
toc: true
---

긴 작업을 하다 대화 기록이 쌓이면 어느 시점에 무엇을 요약해야 할까요? Microsoft의 Freehand는 에이전트를 실행하는 프로그램이 정해진 시점에 요약하는 대신 모델이 직접 필요한 정보를 파일에 남기도록 했습니다.

## 모델이 직접 관리하는 작업 기록

짧은 시스템 프롬프트와 셸 도구를 제공하고 매 단계에서 남은 시간과 사용량을 알립니다. 모델은 이전 작업에서 다시 읽을 내용을 저장하고, 실행 중인 명령을 얼마나 더 기다릴지 결정합니다.

![Freehand가 제공하는 도구와 작업 상태 정보](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-05.webp)

## 연구진이 보고한 11개 설정의 결과

연구진은 다섯 분야와 세 모델 계열에 걸친 11개 설정에서 비교했습니다. 논문에 따르면 Freehand는 각 설정에서 가장 높은 점수를 받았습니다. 벤더별 실행 환경과 비교한 평균 점수 차이는 5.1점이었고 비용은 평균 49% 낮았습니다.

![작업 기록과 실행 시간을 관리하는 주체의 차이](/tech-blog/assets/images/freehand-minimal-agent-harness-fig-arch.webp)

어떤 요소 하나가 비용 절감을 만들었는지는 전체 구성 간 비교만으로 분리하기 어렵습니다. 특히 다른 모델이나 사내 작업에서도 같은 폭으로 개선된다고 예상하기는 이릅니다.

## 사내 작업에서는 요약 방식부터 비교할 수 있습니다

같은 과제를 주고 고정 길이 요약과 모델이 직접 남긴 작업 기록을 바꿔 봅니다. 중단한 뒤 다시 시작했을 때 해결한 문제를 반복하는지, 원래 요청의 제약을 잊는지 확인합니다. 파일 접근 범위와 외부 작업 승인 같은 권한은 두 조건에서 동일하게 유지해야 합니다.

## 참고 자료

- [github.com/microsoft/FreeHand](https://github.com/microsoft/FreeHand)
- [Google Drive에서 다운로드](https://drive.google.com/file/d/1FtiJbyjORARmKHZHOKCM9GeQkIzPiAxy/view)
- [Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv:2612.02442)](https://arxiv.org/abs/2612.02442)
- [FreeHand 프로젝트 페이지 (Microsoft)](https://microsoft.github.io/FreeHand/)
- [MLQ.ai: Microsoft's minimalist Freehand harness beats Claude Code and Codex at 49% lower cost](https://mlq.ai/news/microsofts-minimalist-freehand-harness-beats-claude-code-and-codex-at-49-lower-cost/)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 3](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-03.webp)
- [입출력 예시](/tech-blog/assets/images/freehand-minimal-agent-harness-fig-io.webp)
- [슬라이드 6](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-06.webp)
- [슬라이드 7](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-07.webp)
- [슬라이드 8](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-08.webp)
- [슬라이드 9](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-09.webp)
- [슬라이드 2](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-02.webp)
- [성능 비교](/tech-blog/assets/images/freehand-minimal-agent-harness-fig-bars.webp)
- [슬라이드 10](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-10.webp)
- [슬라이드 11](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-11.webp)
- [슬라이드 12](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-12.webp)
- [슬라이드 13](/tech-blog/assets/images/freehand-minimal-agent-harness-slide-13.webp)

</details>
