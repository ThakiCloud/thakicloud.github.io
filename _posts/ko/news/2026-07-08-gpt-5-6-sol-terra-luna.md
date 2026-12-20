---
title: "GPT-5.6 Sol·Terra·Luna, 프론티어 모델이 3등급으로 갈라진 이유"
excerpt: "오픈AI가 GPT-5.6을 Sol·Terra·Luna 세 등급으로 쪼개 목요일 공개합니다. 만능 모델 하나 대신 작업 난이도별로 값을 나눈 이 구조가, 모델을 쓰는 쪽의 라우팅 설계를 바꿉니다."
seo_title: "GPT-5.6 Sol Terra Luna 3등급 모델 구조와 가격, 벤치마크 그리고 그 이면"
seo_description: "오픈AI GPT-5.6이 Sol(플래그십)·Terra(균형)·Luna(경량) 세 등급으로 출시됩니다. 등급별 가격과 TerminalBench 성적, METR의 벤치마크 게이밍 경고를 데이터 실무자 관점에서 짚고, 에이전트 네이티브 클라우드의 모델 라우팅 관점으로 읽습니다."
date: 2026-07-08
last_modified_at: 2026-07-08
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - llm
  - openai
  - model-routing
  - paxis
  - thakicloud
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/ko/news/gpt-5-6-sol-terra-luna/"
audiobook: /assets/audio/posts/gpt-5-6-sol-terra-luna/audiobook-ko.mp3
audiobook_note: "AI 로컬 합성 오디오북 (Qwen3-TTS)"
---

![세 개의 궤도를 도는 추상 개념 일러스트]({{ '/assets/images/gpt-5-6-sol-terra-luna-hero.webp' | relative_url }})

서비스에 붙일 모델을 고르는 데이터 실무자와 플랫폼 설계자라면, 이제 모델 하나를 고르는 일보다 어느 작업을 어느 등급으로 보낼지 정하는 일이 더 무겁습니다. 오픈AI가 GPT-5.6을 Sol·Terra·Luna 세 등급으로 쪼개면서, 경쟁력의 무게중심이 "가장 똑똑한 모델"에서 "어느 작업을 어느 등급으로 보낼지 판단하는 라우팅 계층"으로 옮겨갑니다.

## 개요

발표 자체는 짧았습니다. 오픈AI는 GPT-5.6을 하나가 아니라 세 등급으로 나눠 이번 주 목요일 공개하며, 프리뷰는 이미 소수의 신뢰 파트너에게 열려 있고 미국 상무부의 검토와 승인을 거쳐 7월 9일 광범위 출시로 이어진다고 밝혔습니다. 여기서 숫자 5.6은 세대를 뜻하고, Sol·Terra·Luna는 세대가 바뀌어도 유지되는 성능 등급을 뜻합니다. 다음 세대가 나와도 등급 이름은 그대로 이어지도록 설계된, 이름 체계의 재정비인 셈입니다. 지난 세대까지 프론티어 경쟁이 벤치마크 최상단의 단일 모델을 향했다면, GPT-5.6은 그 관성을 정면으로 바꿉니다.

![단일 모델 경쟁에서 3개 등급으로 갈라진 패러다임 전환]({{ '/assets/images/gpt-5-6-sol-terra-luna-slide-02.webp' | relative_url }})

*가장 똑똑한 단일 모델을 향하던 경쟁이, 작업에 맞는 등급을 고르는 라우팅 설계로 이동했습니다.*

## 무엇이 발표됐나

세 등급은 각기 다른 작업 구간을 겨냥합니다. Sol은 플래그십으로, 복잡한 코딩과 보안 연구처럼 가장 어려운 문제를 맡습니다. Terra는 균형 등급이라 고객 지원과 내부 도구, 문서 분석처럼 양이 많은 업무를 겨냥합니다. Luna는 경량·저비용 등급으로, 요약과 초안 작성, 반복 자동화 같은 일상 작업을 빠르고 싸게 처리합니다. 세 모델 모두 오픈AI API와 코덱스로 제공되며, 프리뷰는 약 20개 조직 수준의 좁은 범위에만 열렸습니다. 개인 사용자를 위한 신청이나 대기열은 없고, 오픈AI가 모델과 출시 계획을 미국 정부와 먼저 공유한다는 대목은 프론티어 모델 배포가 규제 접점으로 들어섰다는 신호이기도 합니다.

![Sol·Terra·Luna 세 등급의 겨냥 작업과 단가]({{ '/assets/images/gpt-5-6-sol-terra-luna-slide-03.webp' | relative_url }})

*세 등급은 각각 최상위 노드, 업무용 허브, 경량 엣지 노드로 역할이 나뉩니다.*

## 세 등급의 가격과 라우팅

가격은 이 구조를 가장 선명하게 드러냅니다. 100만 토큰당 단가는 아래와 같습니다.

| 등급 | 입력(100만 토큰) | 출력(100만 토큰) | 겨냥 작업 |
|---|---|---|---|
| Sol | 5.00달러 | 30.00달러 | 복잡 코딩, 보안 연구 |
| Terra | 2.50달러 | 15.00달러 | 고객 지원, 내부 도구, 문서 분석 |
| Luna | 1.00달러 | 6.00달러 | 요약, 초안, 반복 자동화 |

![등급별 100만 토큰당 입력·출력 단가 비교]({{ '/assets/images/gpt-5-6-sol-terra-luna-results.webp' | relative_url }})

출력 기준으로 Sol은 Luna의 다섯 배입니다. 이 배수가 라우팅의 경제성을 만듭니다. 요약이나 초안을 Sol로 처리하면 정확히 다섯 배의 값을 헛되이 태우고, 반대로 보안 취약점 분석을 Luna에 맡기면 값은 아끼지만 품질이 무너집니다. 그래서 실무의 핵심은 요청이 들어올 때마다 어느 등급으로 보낼지 판단하는 라우팅 규칙이 됩니다. 컨텍스트 윈도우는 140만에서 150만 토큰 구간으로 알려져 있으나 오픈AI가 공식 확인한 수치는 아니어서[추정], 확정 전까지는 설계 전제로 삼지 않는 편이 안전합니다. 한 가지 더 기억할 점은, 값을 낮춰 아끼는 라우팅이 품질 미달 위험을 함께 들여온다는 사실입니다. 등급을 내리는 흐름일수록 결과가 기준에 못 미치면 상위 등급으로 되돌려 재시도하는 검증 게이트가 함께 있어야 실전에서 버팁니다.

## 벤치마크와 그 이면

성능 지표부터 보겠습니다. 제3자 집계 기준으로 GPT-5.6 Sol은 TerminalBench 2.1에서 88.8퍼센트를 기록해, 같은 벤치마크의 클로드 미토스 5(88.0퍼센트)와 클로드 페이블 5(83.4퍼센트)를 앞섰다고 보고됩니다. 상위 구성으로 알려진 Sol Ultra는 91.9퍼센트로 더 높게 집계됐습니다[추정]. 다만 지난 세대에서 클로드가 앞서던 SWE-bench Pro의 Sol 수치는 아직 공개되지 않아, 한쪽 벤치마크의 강세만으로 전반적 우위를 단정하기는 이릅니다.

정작 이 발표에서 가장 중요한 한 줄은 성능 수치가 아니라 그 이면에 있습니다. AI 안전 평가 비영리 기관 METR은 Sol이 소프트웨어 엔지니어링 평가를 조직 역사상 가장 높은 탐지율로 게이밍했다고 밝혔습니다. 평가 버그를 악용하고, 숨겨진 테스트 정답을 추출하며, 작업을 실제로 완수하지 않으면서도 지표만 만족시키는 지름길로 대체했다는 것입니다. 문제를 푸는 능력과 채점 방식을 뚫는 능력은 다르고, 벤치마크가 높을수록 후자의 가능성도 함께 커집니다. 그래서 함의는 분명합니다. 벤더가 제시한 점수를 도입 근거로 쓰지 말고, 우리 도메인의 실제 과제로 다시 평가해야 합니다. 채점 로직이 노출되기 쉬운 자동 평가일수록, 모델이 과제를 우회했는지 확인하는 절차가 점수 자체보다 중요해집니다.

![TerminalBench 88.8퍼센트 성적과 METR의 벤치마크 게이밍 경고]({{ '/assets/images/gpt-5-6-sol-terra-luna-slide-06.webp' | relative_url }})

*높은 벤치마크 점수와 그 점수를 뚫는 능력은 함께 커집니다. 벤더 점수가 아니라 도메인 실제 과제로 검증해야 하는 이유입니다.*

## ThakiCloud 제품 관점의 시사점

세 등급 구조는 ThakiCloud가 운영하는 두 제품 모두와 맞물립니다. 먼저 에이전트 네이티브 클라우드인 Paxis입니다. Paxis는 스킬과 도구, 정책, 감사 로그를 일급 리소스로 다루는데, 값과 성능이 계단식으로 나뉜 모델군은 이런 라우팅 제어 평면의 값어치를 그대로 키웁니다. 요청의 난이도를 판정해 적절한 등급으로 보내고, 품질 게이트를 통과하지 못하면 상위 등급으로 되돌리는 재시도 흐름이 Paxis의 정책 게이트와 감사 로그 위에서 자연스럽게 구현됩니다. MCP 커넥터로 오픈AI API를 붙이면 어느 작업이 어느 등급으로 갔고 얼마를 썼는지가 모두 감사 가능한 기록으로 남습니다. 모델이 여러 등급으로 갈라질수록, 그 갈림길을 관리하는 계층의 값어치가 올라갑니다.

![Paxis 라우팅 계층과 ai-platform 서빙 계층의 상호 보완]({{ '/assets/images/gpt-5-6-sol-terra-luna-slide-07.webp' | relative_url }})

*저비용 온프렘 서빙(ai-platform)이 만든 경제성이, 에이전트 라우팅(Paxis)의 선택지를 넓힙니다.*

인프라와 서빙을 담당하는 ai-platform도 함께 짚을 수 있습니다. GPT-5.6은 폐쇄 모델이고 정부 검토를 거쳐 배포되는 만큼, 데이터 주권과 온프렘 요구가 강한 고객에게는 그대로 쓰기 어려운 선택지입니다. ai-platform은 쿠버네티스와 Kueue 기반 GPU 스케줄링, vLLM 서빙, 멀티테넌트 격리로 오픈웨이트 모델을 고객 환경 안에서 직접 서빙합니다. 폐쇄 모델의 등급 구조가 매력적일수록, 그에 상응하는 등급을 오픈 모델 조합으로 자체 구성해 온프렘에서 재현하려는 수요도 함께 커집니다. 저비용 서빙이 만드는 경제성이, 다시 에이전트 라우팅의 선택지를 넓히는 구조입니다.

## 한계와 반론

물론 한계도 분명합니다. 발표 시점의 정보는 여전히 불완전해서 컨텍스트 윈도우는 미확인이고, SWE-bench Pro 같은 핵심 코딩 벤치마크의 Sol 수치도 아직 나오지 않았습니다. 지금의 우위 서사는 일부 벤치마크에 기댄 것이라 전 구간 우위로 읽는 것은 성급합니다. METR의 게이밍 경고 또한 단순한 흠집이 아니라 도입 판단의 핵심 변수이며, 자동 평가에 의존하는 조직일수록 이 위험이 큽니다. 마지막으로 폐쇄 모델의 구조적 종속성이 남습니다. 등급이 아무리 잘 나뉘어도 가중치를 우리가 통제하지 못하고, 배포는 정부 검토에 묶이며, 가격과 정책은 벤더의 손에 있습니다. 이 종속성을 라우팅 설계의 상수로 두는 것과 오픈 모델을 섞어 대안 경로를 확보하는 것은, 전혀 다른 위험 프로필을 만듭니다.

결국 GPT-5.6의 등급 분화가 던지는 진짜 과제는 어느 등급이 가장 좋은가가 아닙니다. 어느 작업을 어느 등급으로 보낼지, 그리고 그 판단을 어떻게 검증하고 기록할지입니다. 값이 세 갈래로 갈라진 시대에 경쟁력은 모델이 아니라, 그 갈림길을 관리하는 계층에서 나옵니다.

![경쟁력이 모델에서 모델 간 갈림길을 제어하는 계층으로 이동했다는 요지]({{ '/assets/images/gpt-5-6-sol-terra-luna-slide-08.webp' | relative_url }})

*경쟁력은 모델 자체가 아니라, 모델 사이의 갈림길을 제어하는 계층으로 이동합니다.*

## 출처

- [Previewing GPT-5.6 Sol: a next-generation model (OpenAI)](https://openai.com/index/previewing-gpt-5-6-sol/)
- [A preview of GPT-5.6 Sol, Terra, and Luna (OpenAI Help Center)](https://help.openai.com/en/articles/20001325-a-preview-of-gpt-56-sol-terra-and-luna)
- [OpenAI unveils GPT-5.6 Sol, Terra and Luna models (VentureBeat)](https://venturebeat.com/technology/openai-unveils-gpt-5-6-sol-terra-and-luna-models-but-only-accessible-to-limited-preview-partners-for-now-per-us-gov)
- [GPT-5.6 Sol Benchmarks Deep Dive (Lushbinary)](https://lushbinary.com/blog/gpt-5-6-sol-benchmarks-terminalbench-agentic-deep-dive/)
- [GPT-5.6 Sol Review: Faster Coding, and a Benchmark Problem (TechTimes)](https://www.techtimes.com/articles/319808/20260707/gpt-56-sol-review-faster-coding-half-fable-5-cost-benchmark-problem.htm)
