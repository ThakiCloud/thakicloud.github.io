---
title: "Claude Code Desktop이 만든 CLAUDE.md에서 먼저 지울 것"
excerpt: "자동 생성된 프로젝트 지침에서 오래된 실행 명령과 개인 경로를 걸러내고, 팀 규칙과 개인 설정을 나누는 방법입니다."
seo_title: "Claude Code Desktop이 만든 CLAUDE.md에서 먼저 지울 것 | ThakiCloud"
seo_description: "자동 생성된 프로젝트 지침에서 오래된 실행 명령과 개인 경로를 걸러내고, 팀 규칙과 개인 설정을 나누는 방법입니다."
date: 2026-12-06
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "settings"
tags:
  - claude-code
  - desktop-app
  - claude-md
  - agentops
  - ai-coding
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/ko/dev/claude-code-desktop-claude-md-draft/"
---

저장소에 예전 패키지 관리자의 잠금 파일이 남아 있다면 Claude가 작성한 실행 안내에도 낡은 명령이 들어갈 수 있습니다. 초안을 받으면 설명이 매끄러운지 읽기 전에 설치와 테스트 명령부터 현재 CI와 대조하는 편이 빠릅니다.

## 앱에서 바꿀 수 있는 세 가지

12월 4일 공개된 데스크톱 앱 시연에서는 프로젝트를 읽어 `CLAUDE.md` 초안을 만들고, 프로젝트 지침과 메모리, `settings.json`을 앱 안에서 편집하는 모습을 보여 줍니다.

![프로젝트 지침 초안 작성과 폴더 없는 세션 시작 화면](/tech-blog/assets/images/claude-code-desktop-claude-md-draft-fig-io.webp)

## 팀원이 그대로 실행할 수 있는 명령만 남깁니다

예를 들어 초안이 저장소 최상위에서 전체 테스트를 실행하라고 안내하지만 CI가 패키지별로 실행된다면, 어떤 디렉터리에서 어떤 명령을 써야 하는지 실제 경로를 적습니다. 개인 홈 디렉터리나 한 번의 장애를 피하려고 썼던 임시 옵션은 팀 지침에서 뺍니다.

## 새 세션에서 한 번 더 확인합니다

개인적으로 선호하는 답변 방식은 개인 설정에 남기고 팀 공통 지침에는 빌드·검증 절차와 변경하면 안 되는 파일처럼 반복해서 필요한 규칙만 둡니다. 새 세션에서 작은 변경을 요청해 의도한 테스트를 고르는지 보면 어느 설명이 모호한지 드러납니다.

![프로젝트 지침과 개인 설정을 편집하는 위치](/tech-blog/assets/images/claude-code-desktop-claude-md-draft-fig-arch.webp)

## 참고 자료

- [Claude Code on desktop](https://code.claude.com/docs/en/desktop)
- [Overview](https://code.claude.com/docs/en/overview)
- [@ClaudeDevs](https://x.com/ClaudeDevs)

<details markdown="1">
<summary>그림 더 보기</summary>

- [성능 비교](/tech-blog/assets/images/claude-code-desktop-claude-md-draft-fig-bars.webp)

</details>
