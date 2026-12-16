---
title: "딥시크 정책 문서가 사라진 뒤, 모델 도입 기록에는 무엇이 남을까"
excerpt: "공급사 웹페이지가 바뀌어도 어떤 모델을 어떤 조건에서 채택했는지 확인하려면 버전별 자료가 필요합니다."
seo_title: "딥시크 정책 문서가 사라진 뒤, 모델 도입 기록에는 무엇이 남을까 | ThakiCloud"
seo_description: "공급사 웹페이지가 바뀌어도 어떤 모델을 어떤 조건에서 채택했는지 확인하려면 버전별 자료가 필요합니다."
date: 2026-12-06
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - deepseek
  - ai-governance
  - open-models
  - gpu-costs
  - hbm-supply
  - audit-logs
  - policy-gates
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/ko/news/deepseek-safety-policy-retraction-vendor-variables/"
---

딥시크가 12월 4일 웹사이트에서 AI 시스템 위험 관리 정책의 요약문을 내렸다는 보도가 나왔습니다. 지난달 검토 보고서에 해당 페이지의 주소만 남겼다면 당시 어떤 내용을 읽고 판단했는지 확인하기 어려워집니다.

## 페이지 삭제와 이용 조건 변경은 다른 사건입니다

문서가 보이지 않는다는 사실만으로 이미 받은 모델의 이용 조건이 바뀌었는지 알 수 없습니다. 정책에 관한 보도, 공급사의 공식 설명, 개별 모델에 첨부된 라이선스는 각각 확인할 자료입니다.

![공급사 자료를 버전별로 보관해야 하는 이유](/tech-blog/assets/images/deepseek-safety-policy-retraction-vendor-variables-hero.webp)

## 검토 시점을 기록합니다

모델 카드와 라이선스의 리비전, 확인한 날짜, 배포한 가중치의 해시를 함께 보관합니다. 별도 계약으로 서비스를 이용한다면 계약서가 가리키는 버전도 연결해 둡니다. 이후 공지가 바뀌었을 때 어느 서비스부터 재검토할지 찾을 수 있습니다.

## 운영 비용의 근거도 날짜가 필요합니다

GPU 견적은 지역과 계약 기간, 확보한 물량에 따라 달라집니다. 도입 당시의 단가와 현재 갱신 견적을 같은 표에 두면 모델을 바꿔서 비용이 늘었는지, 같은 장비의 가격이 달라졌는지 분리할 수 있습니다.

## 참고 자료

- [DeepSeek Retracts AI Safety Policy That Prompted Open-Source Limit Reports](https://huggingnews.com/ai/deepseek-retracts-ai-safety-policy-that-prompted-open-source-limit-repor-73e7ed8d)
- [Elon Musk Says Large-Block GPU Rental Prices Are Rising Significantly](https://huggingnews.com/ai/elon-musk-says-large-block-gpu-rental-prices-are-rising-significantly-714a6db5)
