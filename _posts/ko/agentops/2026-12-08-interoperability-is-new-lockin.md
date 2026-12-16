---
title: "에이전트의 대화 기록을 옮기면 하던 일도 이어질까?"
excerpt: "에이전트 데이터 교환 표준을 논의하는 기업들이 늘고 있습니다. 실제 이전에는 대화 외에 도구 실행 상태와 승인 기록이 필요합니다."
seo_title: "에이전트의 대화 기록을 옮기면 하던 일도 이어질까? | ThakiCloud"
seo_description: "에이전트 데이터 교환 표준을 논의하는 기업들이 늘고 있습니다. 실제 이전에는 대화 외에 도구 실행 상태와 승인 기록이 필요합니다."
date: 2026-12-08
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - agentops
  - paxis
  - enterprise-ai
  - thakicloud
categories:
  - agentops
audiobook: "https://drive.google.com/file/d/1NFH64w43G-H8bdamYgGKKpm73qu1OKpl/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
canonical_url: "https://thakicloud.com/tech-blog/ko/agentops/interoperability-is-new-lockin/"
---

출장 신청을 작성하던 에이전트를 다른 서비스로 옮겼습니다. 새 에이전트가 기존 대화에서 항공편을 찾았더라도 이미 예약한 건지 후보만 골랐는지 모르면 결제를 다시 요청할 수 있습니다.

## 교환 형식이 해결해 주는 부분

엔비디아와 마이크로소프트, 오픈AI, 노션 등이 에이전트 데이터 호환을 논의하기 시작했다는 보도가 나왔습니다. 공통 형식이 있으면 서비스마다 메시지와 첨부 파일을 다시 변환하는 수고를 줄일 수 있습니다.

![에이전트 사이에서 주고받을 데이터의 범위](/tech-blog/assets/images/posts/news/interoperability-is-new-lockin/nlm-infographic-1.webp)

## 대화와 별도로 남겨야 하는 정보

위 사례에서 필요한 것은 항공편 번호, 예약 시스템이 돌려준 거래 번호, 사용자가 승인한 금액과 시각입니다. 결제 요청이 시간 초과로 끝났다면 성공 여부를 다시 조회할 수 있는 식별자도 있어야 합니다.

## 이전 시험은 진행 중인 작업으로

완료된 대화 하나를 불러오는 시험만으로는 중복 실행을 발견하기 어렵습니다. 승인 대기 중인 작업과 외부 응답을 받지 못한 작업을 각각 옮겨 보면 어느 상태에서 다시 확인이 필요한지 드러납니다. 기존 서비스의 접근 권한까지 자동으로 승계하지 않는지도 확인할 항목입니다.

**출처**

- [엔비디아, MS·오픈AI와 AI 에이전트 데이터 호환 컨소시엄 구성](https://biz.sbs.co.kr/article_hub/20000351318?division=NAVER)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 1](/tech-blog/assets/images/interoperability-is-new-lockin-slide-01.webp)
- [슬라이드 2](/tech-blog/assets/images/interoperability-is-new-lockin-slide-02.webp)
- [슬라이드 3](/tech-blog/assets/images/interoperability-is-new-lockin-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/interoperability-is-new-lockin-slide-04.webp)
- [인포그래픽 2](/tech-blog/assets/images/posts/news/interoperability-is-new-lockin/nlm-infographic-2.webp)

</details>
