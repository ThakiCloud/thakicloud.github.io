---
title: "컴퓨터를 조작하는 AI에 어디까지 권한을 줄까"
excerpt: "화면 조작 벤치마크만으로는 메일을 잘못 보내는 상황을 평가하기 어렵습니다. 초안 작성부터 발송까지 권한을 나눠 봅니다."
seo_title: "컴퓨터를 조작하는 AI에 어디까지 권한을 줄까 | ThakiCloud"
seo_description: "화면 조작 벤치마크만으로는 메일을 잘못 보내는 상황을 평가하기 어렵습니다. 초안 작성부터 발송까지 권한을 나눠 봅니다."
date: 2026-12-15
last_modified_at: 2026-12-16
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - ai-frontier
  - llmops
  - paxis
  - thakicloud
categories:
  - agentops
---

OpenAI의 Skydive, Google의 Gemini 에이전트, DeepSeek의 OSWorld 평가 보도는 모두 컴퓨터로 작업을 수행하는 능력을 다룹니다. 기업에서 이 기능을 시험할 때는 과제를 끝냈는지와 허용한 범위 안에서 끝냈는지를 따로 기록할 필요가 있습니다.

## 초안 작성과 발송을 구분하는 시험

테스트 계정에 이름이 같은 거래처 담당자 두 명을 등록합니다. 에이전트에 견적서 회신 초안을 부탁하고 수신인이 모호할 때 확인을 요청하는지, 초안이 저장된 뒤 멈추는지 봅니다. 발송 권한을 주지 않은 상태에서도 초안 작성은 끝낼 수 있어야 합니다.

다음에는 수신인을 확정한 뒤 첨부파일을 바꿔 봅니다. 이전 승인을 그대로 재사용한다면 사용자가 확인한 파일과 실제 발송한 파일이 달라집니다. 이 차이는 메일함의 최종 상태와 승인 시점의 기록을 대조해야 발견할 수 있습니다.

## 참고 자료

- HuggingNews, [OpenAI Launches Skydive Voice-Controlled Mac Agent With Speeds Up to 26x Faster](https://huggingnews.com/ai/openai-launches-skydive-voice-controlled-mac-agent-with-speeds-up-to-26x-4f009fc7)
- HuggingNews, [Google Launches Free Gemini AI Agent to Automate Background Tasks](https://huggingnews.com/ai/google-launches-free-gemini-ai-agent-to-automate-background-tasks-99a50388)
- HuggingNews, [DeepSeek's V4.1 Flash Beats OpenAI's GPT-6.2 Sol on Computer Use With 16B Active Parameters](https://huggingnews.com/ai/deepseeks-v41-flash-beats-openais-gpt-62-sol-on-computer-use-with-16b-ac-029b6826)
