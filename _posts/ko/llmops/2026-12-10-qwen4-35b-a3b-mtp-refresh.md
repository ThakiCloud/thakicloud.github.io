---
title: "Qwen4-35B-A3B, MTP만 바꾼 12월 7일"
seo_title: "Qwen4-35B-A3B MTP 추리 가속: 12월 7일 가중치 업데이트와 실측 온/오프"
seo_description: "Qwen이 12월 7일 Qwen4-35B-A3B의 MTP 모듈만 바꿔 추리 가속을 올렸습니다. 메인 모델은 그대로, 이미 받은 GGUF는 다시 받아야 하는 이유, 그리고 MTP speculative decoding이 코딩에선 +4%·긴 JSON에선 1.35배로 갈리는 실측 온/오프와 다키클라우드 Metis·Paxis 서빙 경제 관점을 정리합니다."
excerpt: "메인 모델은 그대로 두고 MTP 사이카만 바꿨습니다. 이미 받은 GGUF는 다시 받아야 하는 이유, MTP 추리 가속이 실제로 어디서 몇 배를 가져오는지 실측 온/오프로 봅니다."
date: 2026-12-10
lang: ko
tags:
  - qwen4
  - mtp
  - speculative-decoding
  - llm-serving
  - gguf
  - llama.cpp
  - inference-optimization
permalink: /ko/llmops/qwen4-35b-a3b-mtp-refresh/
categories: [llmops]
author_profile: true
toc: true
toc_label: "목차"
toc_sticky: true
reading_time: true
canonical_url: "https://thakicloud.com/tech-blog/ko/llmops/qwen4-35b-a3b-mtp-refresh/"
---

![Qwen4-35B-A3B MTP 가중치 업데이트와 실측 온/오프 요약](/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-title.webp)
*Qwen4-35B-A3B MTP 가중치 업데이트와 실측 온/오프 요약*

모델을 서빙하거나 llama.cpp으로 로컬 추론을 돌리는 팀이라면, 같은 하드웨어에서 속도를 무료로 올리는 레버 중 하나인 MTP 추리 가속(speculative decoding)을 켤지 말지, 그리고 켜면 몇 배를 기대할지를 판단해야 하는 상황에 처했을 겁니다. Qwen4-35B-A3B는 그런 판단을 요구하는 모델입니다. 약 57B의 MoE(전문가 혼합)지만 토큰당 활성은 3B 안팎이고, 다음 토큰을 미리 예상하는 MTP 모듈을 붙여 추리 가속을 노립니다.

결론부터 말하면, Qwen 팀은 12월 7일 메인 모델 가중치를 그대로 두고 MTP 모듈만 바꿔 추리 가속 품질을 올렸습니다. 그 효과는 작업형에 따라 갈립니다. 코딩 생성은 +4%에 그치고, 긴 구조화 JSON 생성은 1.35배(27초에서 20초)까지 오릅니다. 이미 12월 4일부터 6일 사이에 GGUF를 받은 팀은, 이 가속을 다 못 쓰고 있을 수 있습니다.

이 글은 MTP가 토큰 생성의 어디에 끼어드는지, 12월 7일 업데이트가 무엇인지, 실측 온/오프로 가속 폭이 어디에서 몇 배인지, 그리고 다키클라우드 Metis 서빙과 Paxis 실행 경제에 어떻게 닿는지 차례로 봅니다.

## MTP가 토큰 생성에 끼어드는 자리

MTP는 Multi-Token Prediction, 즉 한 번에 다음 토큰을 여러 개 예상하는 예측 디코딩입니다. Qwen4-35B-A3B의 MTP는 1층으로 멀티스텝을 거쳐 학습되며, 최대 3개까지 토큰을 드래프트로 냅니다.

![MTP 헤드는 다음 최대 3개 토큰을 드래프트로 내고, 메인 모델이 한 번에 검증해 맞은 토큰만 받아들이며 생성을 앞당깁니다.](/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-arch.webp)
*MTP 헤드는 다음 최대 3개 토큰을 드래프트로 내고, 메인 모델이 한 번에 검증해 맞은 토큰만 받아들이며 생성을 앞당깁니다.*

작동은 두 단계입니다. MTP 헤드가 컨텍스트를 보고 다음 3개 토큰을 후보로 던지면, 메인 모델이 한 번의 forward에서 그 후보들을 일괄 검증합니다. 검증에서 맞는 토큰은 그대로 받아들이고, 첫 번째로 틀린 지점에서는 본래 생성으로 돌아갑니다. 이렇게 한 단계에 1개 대신 여러 개를 만들 수 있어서, 출력이 잘 예측되는 구간에서는 같은 하드웨어로 더 많은 토큰을 내는 것입니다. MTP가 내는 드래프트는 품질이 보장된 것이 아니라, 메인 모델이 검증해서 받아들이는 만큼만 이익이 되는 구조입니다.

아래는 이 검증 루프를 세로 흐름으로 그린 것입니다.

```mermaid
flowchart TB
    A["컨텍스트"] --> B["MTP 헤드<br/>다음 최대 3개 토큰 드래프트"]
    B --> C["메인 모델 1회 forward<br/>드래프트 일괄 검증"]
    C --> D{"검증 결과"}
    D -->|"수락 토큰 있음"| E["수락한 만큼 생성 앞당김<br/>평균 2.76개/패스"]
    D -->|"전부 거절"| F["본래 1개만 생성"]
    E --> A
    F --> A
```

## 12월 7일, 메인 모델은 그대로 두고 MTP만 바꿨다

Qwen 공식 모델카드에는 "Update (2026/12/07)" 항목이 있고, 내용은 MTP 모듈을 개선해서 생성 속도를 올렸다는 것입니다. 중요한 것은 메인 모델 가중치가 바뀌지 않았다는 점입니다. 모델 자체의 지식과 능력은 그대로이고, 바뀐 것은 추리 가속을 담당하는 MTP 사이카(sidecar) 가중치뿐입니다. 사이카는 메인 모델 옆에 얹는 별도 파일로, 이 모델에서는 MTP 헤드의 가중치를 담습니다.

GGUF 저장소(ggml-org)는 이 MTP 사이카를 BF16, Q8_0, Q4_0 세 정밀도로 함께 묶어 제공합니다. llama.cpp로 돌릴 때 메인 모델과 이 사이카를 함께 적재하면 speculative decoding이 켜집니다. 12월 4일부터 6일 사이에 받은 GGUF는 12월 7일 이전의 사이카를 담고 있으므로, 같은 모델이라도 추리 가속 품질이 한 단계 아래일 수 있습니다. 저장소를 다시 받아야 최신 사이카를 쓸 수 있습니다.

## 같은 프롬프트에 MTP를 켜고 끄면

가속 폭은 어디까지나 실측입니다. 아래는 MindStudio가 3-bit GGUF로 48GB 카드에서 64K 윈도우로 측정한 온/오프 결과입니다.

![출력이 예측 가능한 정도에 따라 가속 폭이 갈립니다. 코딩 생성은 +4%에 그치고, 긴 구조화 JSON은 1.35배까지 오릅니다. 드래프트 수락률은 약 59%입니다.](/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-io.webp)
*출력이 예측 가능한 정도에 따라 가속 폭이 갈립니다. 코딩 생성은 +4%에 그치고, 긴 구조화 JSON은 1.35배까지 오릅니다. 드래프트 수락률은 약 59%입니다.*

코딩 스타일 프롬프트에서는 112에서 116 tok/s로, +4%에 그칩니다. 반면 긴 구조화 JSON 프롬프트에서는 110에서 149 tok/s로, 1.35배(27초에서 20초)까지 오릅니다. 같은 하드웨어, 같은 모델인데 왜 이렇게 갈리는지는 드래프트 수락률에서 답이 나옵니다. MTP가 내는 드래프트가 실제로 채택되는 비율은 약 59%이고, 한 패스당 평균 2.76개 토큰이 생성됩니다.

![같은 하드웨어에서 MTP를 켜고 끄면, 코딩 생성은 +4%에 그치고 긴 JSON 생성은 1.35배로 오릅니다.](/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-bars.webp)
*같은 하드웨어에서 MTP를 켜고 끄면, 코딩 생성은 +4%에 그치고 긴 JSON 생성은 1.35배로 오릅니다.*

이유는 간단합니다. MTP는 다음 3개를 맞추면 이익이 나는 구조인데, 출력이 예측 가능할수록 드래프트가 맞을 가능성이 올라갑니다. 긴 JSON은 키와 구조가 반복되고 패턴이 정해져 있어, 다음 토큰을 미리 맞추기 쉽습니다. 코딩은 문맥이 빠르게 바뀌어 드래프트가 잘 틀리므로, 이익이 작아집니다.

<figure class="fig-video"><video src="/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-race.mp4" poster="/assets/images/posts/llmops/qwen4-35b-a3b-mtp-refresh/qwen4-35b-a3b-mtp-refresh-fig-race.webp" autoplay muted loop playsinline preload="metadata" aria-label="긴 JSON 프롬프트를 초당 110개 vs 149개 토큰으로 생성하면, 8초 동안 MTP 켠 쪽이 약 35% 많은 토큰을 냅니다 (오른쪽 숫자 = 8초 내 생성 토큰)."></video><figcaption>긴 JSON 프롬프트를 초당 110개 vs 149개 토큰으로 생성하면, 8초 동안 MTP 켠 쪽이 약 35% 많은 토큰을 냅니다 (오른쪽 숫자 = 8초 내 생성 토큰).</figcaption></figure>

같은 긴 JSON을 초당 110개 대 149개 토큰으로 생성하면, 8초 동안 MTP를 켠 쪽이 약 35% 많은 토큰을 냅니다. 가속이 무료인 것은 아니라서, MTP 헤드의 추가 계산은 드래프트가 틀리면 버려집니다. 다만 메인 모델이 이미 한 번의 forward에서 여러 토큰을 검증하는 비용이므로, 드래프트가 맞을 확률이 높은 구간에서는 이 비용이 이익보다 작습니다.

## 이미 받은 GGUF는 다시 받아야 하는가

12월 7일 이전에 GGUF를 받았다면, 최신 사이카를 받으려면 저장소를 다시 받아야 합니다. 메인 모델 가중치는 그대로이므로, 다시 받는 것은 작은 MTP 사이카 파일뿐입니다. 전체 35B를 다시 내리지는 않아도 됩니다.

```bash
# MTP 사이카가 담긴 GGUF (ggml-org). 다시 받으면 12/7 업데이트를 반영합니다.
huggingface-cli download ggml-org/Qwen4-35B-A3B-GGUF

# llama.cpp에서 메인 모델 + MTP 사이카를 함께 적재하면 speculative decoding이 켜집니다.
# (구체적 플래그는 llama.cpp MTP 문서와 저장소 README를 따릅니다.)
```

저장소의 사이카가 실제로 12월 7일 이후에 다시 만들어졌는지는 각 빌드 날짜를 확인해야 합니다. 커뮤니티에서는 이 사이카를 최신 MTP에 맞춰 다시 양자화할지를 묻는 논의가 이어지고 있습니다. 그래서 "다시 받아야 하는가"의 답은, 내 GGUF의 MTP 사이카가 12월 7일 이전 빌드인지 먼저 보는 것에서 시작합니다.

## Metis 서빙에서는, Paxis 실행 경제에서는

다키클라우드의 Metis는 K8s 위에서 모델을 서빙하는 추론 제품입니다. Metis 관점에서 MTP 추리 가속은 같은 GPU로 더 많은 요청을 받는 레버입니다. 다만 이번 실측이 말하는 것은, 그 레버가 무조건 1.35배가 아니라는 점입니다. 출력이 구조화되고 예측 가능한 워크로드는 크게 오르고, 자유로운 생성은 +4%에 그칩니다. 그래서 Metis 서빙에서 MTP를 켤 때의 판단 기준은 모든 요청에 켠다가 아니라, 이 워크로드의 출력이 얼마나 예측 가능한가가 됩니다.

Paxis는 그 위에서 도는 에이전트-네이티브 클라우드입니다. Paxis가 실행하는 에이전트 스텝 중, 도구 호출이나 구조화 출력처럼 패턴이 정해진 단계는 MTP 추리 가속이 1.35배까지 이익을 줄 수 있는 구간입니다. 코딩처럼 자유로운 단계는 +4%입니다. Paxis의 실행 경제, 즉 같은 추론 비용으로 더 많은 에이전트 스텝을 돌리는 것 관점에서는, 예측 가능한 스텝을 MTP 켜진 서빙으로, 자유로운 스텝은 기본 디코딩으로 나누는 것이 합리적입니다. 저비용 서빙이 에이전트 실행의 경비를 낮추는 것입니다.

다만 이 두 적용 모두 MindStudio의 3-bit GGUF, 48GB, 64K 실측과 모델카드 수치에 기반합니다. 다키클라우드 하드웨어에서 재측정하지 않았으므로, 실제 워크로드에 넣기 전에는 아래처럼 온/오프를 직접 재야 합니다.

## 쓰기 전에 알아둘 것

첫째, 이번 온/오프 수치는 MindStudio의 실측입니다. 3-bit GGUF, 48GB 카드, 64K 윈도우 조건이므로, 내 하드웨어와 컨텍스트에서는 달라질 수 있습니다.

둘째, 가속 폭은 출력이 예측 가능한 정도에 달려 있습니다. +4%라는 코딩 수치를 근거로 MTP는 소용없다고 결론짓지 말아야 하고, 반대로 1.35배라는 JSON 수치를 근거로 모든 워크로드가 1.35배라고 가정하지도 말아야 합니다.

셋째, 12월 7일 업데이트는 MTP 사이카 가중치입니다. 메인 모델 가중치는 바뀌지 않았습니다. 전체 모델의 품질이 오른 것이 아니라, 추리 가속의 품질이 오른 것입니다.

넷째, 12월 5일 데이지 서빙 글에서 제시한 MTP 22%는 Apple M5의 4-bit 조건입니다. 이번 1.35배는 3-bit GGUF의 48GB 조건이라, 둘은 같은 수치가 아닙니다.

## 끝으로

MTP 추리 가속은 같은 하드웨어로 더 많은 토큰을 내는, 품질을 유지하면서 속도를 올리는 서빙 레버입니다. Qwen4-35B-A3B는 12월 7일 이 레버의 품질을 MTP 사이카 하나만으로 조용히 올렸고, 그 효과는 출력이 예측 가능한 정도에 따라 코딩 +4%에서 긴 JSON 1.35배까지 갈립니다.

바로 해 볼 수 있는 첫 실험은 이렇습니다. 12월 7일 이후에 다시 만든 GGUF를 받아 MTP 사이카를 적재한 뒤, 내 워크로드에서 코딩형과 JSON형 두 프롬프트로 온/오프 tok/s를 직접 재어 보십시오. 그 두 숫자가 내 서빙에서 MTP를 언제 켤지 정합니다.

- 모델: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (Apache-2.0)
- GGUF: [ggml-org/Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) (MTP 사이카 포함)
- 온/오프 수치: [MindStudio Qwen4 35B-A3B MTP speedup](https://www.mindstudio.ai/blog/qwen4-35b-a3b-mtp-speedup-gguf)
- 데이지 서빙 글: [Qwen4-35B-A3B day-zero inference](/tech-blog/ko/llmops/qwen4-35b-a3b-day-zero-inference/)
