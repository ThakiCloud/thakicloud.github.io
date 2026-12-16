---
title: "HappyWan의 45초 영상 생성, 공개된 기능과 아직 모르는 비용"
excerpt: "fal에 공개된 HappyWan은 한 장면을 최대 45초까지 생성하고 오디오도 함께 만듭니다. 실제 제작비를 좌우하는 건 채택한 장면 하나에 몇 번의 생성이 필요하느냐입니다."
seo_title: "HappyWan의 45초 영상 생성, 공개된 기능과 아직 모르는 비용 | ThakiCloud"
seo_description: "fal에 공개된 HappyWan은 한 장면을 최대 45초까지 생성하고 오디오도 함께 만듭니다. 실제 제작비를 좌우하는 건 채택한 장면 하나에 몇 번의 생성이 필요하느냐입니다."
date: 2026-12-09
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - happywan
  - wan
  - video-generation
  - alibaba
  - fal
  - ai-video
  - text-to-video
  - gpu-scheduling
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/ko/news/happywan-wan4-fal-launch/"
---

한 배우가 방 안을 걸어 창문을 열고 밖을 내다보는 장면을 짧은 영상 여러 개로 만들면 컷을 바꿀 때마다 손 위치와 시선이 달라질 수 있습니다. HappyWan이 내세운 45초 연속 생성은 이런 연결 작업을 줄일 여지가 있습니다.

## 45초 동안 같은 장면이 유지되는가

12월 7일 fal에 올라온 제품 소개에는 최대 45초의 단일 촬영 장면과 오디오 생성이 명시돼 있습니다. 최대 길이는 마지막 프레임까지 인물과 소품이 유지된다는 보장이 아닙니다.

![여러 클립을 연결하는 편집과 한 장면을 길게 생성하는 방식](/tech-blog/assets/images/happywan-wan4-fal-launch-slide-03.webp)

## 참고 자료는 최대 70개까지

제품 사진과 인물의 여러 각도, 배경처럼 역할이 다른 자료를 함께 넣을 수 있습니다. 입력 한도를 확인한 뒤에는 같은 소품이 화면에서 사라졌다 돌아올 때도 형태가 유지되는지 살펴볼 만합니다.

![참고 자료 입력과 생성 결과의 관계](/tech-blog/assets/images/happywan-wan4-fal-launch-fig-io.webp)

## 완성본 한 편의 비용을 계산하려면

긴 장면의 끝부분만 어색해도 전체를 다시 만들어야 한다면 생성 횟수가 늘어납니다. 같은 대본으로 짧은 클립을 이어 붙인 경우와 비교할 때는 버린 결과물의 요금과 편집 시간도 포함해야 합니다.

공개 당시 확인할 수 있던 자료는 서비스 소개와 시연 중심이었습니다. 가중치와 기술 보고서가 공개되지 않아 자체 서버에서의 처리량이나 메모리 요구량은 아직 비교할 수 없습니다.

## 참고 자료

- [HappyWan 모델 페이지(발표, 2026-12-07)](https://fal.ai/models/fal-ai/happy-wan)
- [Alibaba's HappyWan generates 45 seconds of video with native dialogue and sound, now live on fal](https://dev.to/paullovelace/alibabas-happywan-generates-45-seconds-of-video-with-native-dialogue-and-sound-now-live-on-fal-53g)
- [HappyWan의 fal 출시를 알린 X 게시글](https://x.com/hjguyhan/status/2130259281534656875)

<details markdown="1">
<summary>그림 더 보기</summary>

- [슬라이드 2](/tech-blog/assets/images/happywan-wan4-fal-launch-slide-02.webp)
- [슬라이드 5](/tech-blog/assets/images/happywan-wan4-fal-launch-slide-05.webp)
- [성능 비교](/tech-blog/assets/images/happywan-wan4-fal-launch-fig-bars.webp)
- [구조도](/tech-blog/assets/images/happywan-wan4-fal-launch-fig-arch.webp)
- [슬라이드 8](/tech-blog/assets/images/happywan-wan4-fal-launch-slide-08.webp)
- [슬라이드 9](/tech-blog/assets/images/happywan-wan4-fal-launch-slide-09.webp)
- [슬라이드 10](/tech-blog/assets/images/happywan-wan4-fal-launch-slide-10.webp)

</details>
