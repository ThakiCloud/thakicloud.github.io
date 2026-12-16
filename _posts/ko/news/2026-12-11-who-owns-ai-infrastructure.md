---
title: "GPU 임대 계약에서 놓치기 쉬운 데이터센터 공급 일정"
excerpt: "예약한 GPU를 제때 쓰려면 칩 공급과 데이터센터 가동 일정을 따로 확인해야 합니다. 엔비디아와 엔스케일 관련 보도를 살펴봤습니다."
seo_title: "GPU 임대 계약에서 놓치기 쉬운 데이터센터 공급 일정 | ThakiCloud"
seo_description: "예약한 GPU를 제때 쓰려면 칩 공급과 데이터센터 가동 일정을 따로 확인해야 합니다. 엔비디아와 엔스케일 관련 보도를 살펴봤습니다."
date: 2026-12-11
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
canonical_url: "https://thakicloud.com/tech-blog/ko/news/who-owns-ai-infrastructure/"
---

엔비디아가 일부 GPU의 소유권을 유지하는 방안을 다룬 보도와 영국 클라우드 업체 엔스케일의 미국 공사 자금난 보도가 나왔습니다. 두 사안의 관련성이 확인된 것은 아닙니다. 다만 GPU를 빌리는 고객은 서로 다른 두 약속을 구분할 필요가 있습니다.

## GPU 인도와 서비스 개시는 언제인가

공급자가 칩을 확보했더라도 전력과 냉각 설비를 갖춘 공간이 준비돼야 고객이 쓸 수 있습니다. 계약서에 적힌 날짜가 장비 입고일인지, 고객이 실제로 학습을 시작할 수 있는 날인지 확인해야 하는 이유입니다.

## 일정이 밀리면 무엇을 옮길 수 있나

예를 들어 대체 리전에 같은 GPU가 있어도 학습 데이터 복사에 일주일이 걸린다면 바로 작업을 재개할 수 없습니다. 대체 용량을 협의할 때 마지막 체크포인트의 크기, 전송 시간, 옮길 수 있는 데이터 범위도 함께 확인하는 편이 좋습니다.

## 참고 자료

- 이데일리, ["빼돌려져서 유감"…엔비디아, 칩 밀수 막으려 '소유권' 쥔다](https://www.edaily.co.kr/News/Read?newsId=01249686645677536&mediaCodeNo=257)
- 머니투데이, ['英네오클라우드' 엔스케일, 자금난에 발목…美 데이터센터 공사 중단](https://www.mt.co.kr/world/2026-12-10/2026121009541814339)
- 동아사이언스, [[사이언스얼라이브2026] "AI데이터센터는 '물 먹는 하마'…인프라 기술 격차"](https://www.dongascience.com/news/view/81359)
