---
title: "공공 GPU 활용률 51.8%로는 알 수 없는 것"
excerpt: "할당 시간, 실제 연산 시간, 대기 중인 작업을 나눠 보면 GPU를 추가하기 전에 확인할 병목이 보입니다."
seo_title: "공공 GPU 활용률 51.8%로는 알 수 없는 것 | ThakiCloud"
seo_description: "할당 시간, 실제 연산 시간, 대기 중인 작업을 나눠 보면 GPU를 추가하기 전에 확인할 병목이 보입니다."
date: 2026-12-10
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
  - news
audiobook: "https://drive.google.com/file/d/1JKnzDJbh2F7Ep61GWt8TBYETeD9nYpXH/view"
audiobook_label: "▶ 5분 브리핑으로 듣기"
audiobook_note: "초판 기준 AI 생성 오디오입니다. 수정된 내용은 본문을 참고해 주세요."
canonical_url: "https://thakicloud.com/tech-blog/ko/news/the-bottleneck-is-idle/"
---

12월 9일 행사에서 공공 GPU 활용률이 51.8%라는 수치가 소개됐습니다. 이 숫자만 보고 장비의 절반을 다른 팀에 줄 수 있다고 판단하기는 어렵습니다. 무엇을 분모로 삼았는지에 따라 남는 자원이 달라집니다.

## 예약한 시간과 계산한 시간

한 팀이 GPU 여덟 장을 한 시간 동안 예약하고 데이터 준비에 30분을 썼다고 해 보겠습니다. 예약 기준으로는 여덟 장이 모두 사용 중입니다. 연산 시간만 합치면 가능한 시간의 절반입니다. 같은 상황을 두 지표가 다르게 표현합니다.

![GPU 공급과 실제 사용 사이에 영향을 주는 요소](/tech-blog/assets/images/posts/news/the-bottleneck-is-idle/nlm-infographic-1.webp)

## 빈 카드가 있는데도 작업이 기다리는 이유

서로 다른 노드에 한 장씩 남은 카드 여덟 장은 한 노드에 여덟 장이 필요한 작업에 배정할 수 없습니다. 이 경우에는 클러스터 평균보다 노드별 여유 카드 수와 대기 중인 작업의 요청 형태가 더 유용합니다.

## 증설을 결정하기 전에

작업이 큐에 들어간 시각, 자원을 받은 시각, 첫 학습 단계가 끝난 시각을 나란히 놓습니다. 할당 전 대기가 길면 배치 조건을, 할당 이후 지연이 길면 이미지와 학습 데이터를 읽는 경로를 먼저 확인할 수 있습니다.

| 오래 걸린 구간 | 함께 볼 기록 |
|---|---|
| 작업 제출부터 GPU 할당까지 | 요청한 카드 수, 노드별 여유분, 할당량 |
| 할당부터 첫 학습 단계까지 | 이미지 다운로드와 데이터 로딩 시간 |
| 첫 단계 이후 | 단계별 처리량, 통신 대기, 저장 시간 |

## 참고 자료

- [데이터·인프라 역량 모은 에스넷그룹…내년 풀스택 AI 사업 본격화](https://www.itdaily.kr/news/articleView.html?idxno=243580)
- [아크릴, GPU 이어 스토리지까지…AI 데이터센터 운영 강화](https://www.thebell.co.kr/free/content/ArticleView.asp?key=202612091134217680102511)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 1](/tech-blog/assets/images/the-bottleneck-is-idle-slide-01.webp)
- [슬라이드 2](/tech-blog/assets/images/the-bottleneck-is-idle-slide-02.webp)
- [슬라이드 3](/tech-blog/assets/images/the-bottleneck-is-idle-slide-03.webp)
- [슬라이드 4](/tech-blog/assets/images/the-bottleneck-is-idle-slide-04.webp)
- [인포그래픽 2](/tech-blog/assets/images/posts/news/the-bottleneck-is-idle/nlm-infographic-2.webp)

</details>
