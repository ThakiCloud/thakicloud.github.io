---
title: "Freehand: 하네스가 덜 결정할수록 프론티어 모델은 더 높은 점수를 낸다"
seo_title: "Freehand: shell과 자기 메모리, 미터만 주는 초경량 에이전트 하네스가 11개 설정 전부에서 벤더 하네스를 이긴 Microsoft 논문"
seo_description: "Microsoft AgentOpt의 Freehand는 모델에게 shell과 자신의 메모리, 미터만 주고 나머지는 전부 모델의 결정에 맡깁니다. 약 200자 프롬프트, bash 단일 도구, 트랜스크립트 파일 기반 자기 메모리 관리, 턴별 비용 미터로 구성된 이 하네스는 Terminal-Bench 4, OSWorld 2.1, Agents' Last Exam 등 5개 도메인의 11개 설정 전부에서 Codex, Claude Code, Gemini CLI보다 높은 점수를 내며 비용은 49%를 줄였습니다. 프롬프트 전략과 고정 타임아웃, 임계값 압축은 약한 모델에는 도움이지만 프론티어 모델에는 우리가 됩니다. weaker 모델에서는 반대로 벤더 하네스가 5.1~6.7점 앞서며, 하네스 두께의 최적점은 모델 능력에 따라 움직입니다."
excerpt: "3,000자 시스템 프롬프트와 고정 타임아웃, 임계값 압축. 주류 하네스가 모델 대신 내리는 결정은 약한 모델에는 도움이지만 프론티어 모델에는 우리가 됩니다. Microsoft의 Freehand는 shell과 자신의 메모리, 미터만 줍니다. 11개 설정 전부에서 최고 점수, 49% 낮은 비용, 그리고 가장 빠른 시간."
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

프론티어 모델을 에이전트 루프에 넣거나, 그 루프를 플랫폼으로 쓰는 개발자를 위한 글입니다. Microsoft AgentOpt 팀의 논문 Freehand가 12월 1일에 결과를 공개했습니다. 모델에게 shell과 자신의 메모리, 미터만 주면 11개 설정 전부에서 벤더 하네스보다 높은 점수를 내고 비용은 49%가 줄어듭니다. 이 글은 그 하네스의 설계, 대표 사례 세 개, Paxis와 ai-platform에 남은 교훈을 다룹니다.

에이전트 하네스는 모델이 과제를 보기 전에 이미 많은 것을 결정해 둡니다. 시스템 프롬프트가 접근법을 지시하고 도구 스위트와 타임아웃이 행동 방식을 고정합니다. 임계값 압축이 무엇을 기억할지 정합니다. 이 논문이 보여주는 것은, 그 결정이 모델이 강해질수록 자산에서 부채로 바뀐다는 사실입니다.

![Freehand 타이틀 카드: 11/11 설정 최고 점수, 비용 49% 절감](/assets/images/freehand-minimal-agent-harness-fig-title.webp)

## 쉽게 말하면

자주 가는 식당의 헤드 셰프에게 레시피 카드를 건네면 어떨까요. 온도와 시간부터 칼 번호, 어떤 팬을 쓸지까지 전부 지정된 카드입니다. 초보 요리사에게는 그 카드가 안전장치입니다. 경험 많은 셰프에게는 같은 카드가 발목을 잡습니다. 셰프가 진정으로 필요한 것은 주방, 재료, 스톱워치뿐입니다.

Freehand 논문은 이 비유의 에이전트 버전입니다. 3,000자 시스템 프롬프트와 고정 타임아웃은 약한 모델에게는 족집게입니다. 프론티어 모델에게는 같은 장치가 우리(cage)가 됩니다. 논문의 표현대로면, 사전 프리셋은 약한 모델에겐 지팡이(crutch), 프론티어 모델에겐 우리(cage)입니다. Freehand는 shell과 자신의 메모리, 미터 이 세 가지만을 모델에게 주고 나머지는 전부 모델의 결정에 맡기는 것입니다.

![지팡이 vs 우리: 초보 요리사의 레시피 카드는 약한 모델의 안전장치, 마스터 셰프의 주방은 오직 shell·재료·스톱워치뿐](/assets/images/freehand-minimal-agent-harness-slide-03.webp)

## 하네스의 한 가지 규칙: shell, 메모리, 미터

Freehand의 설계는 네 줄이면 끝납니다.

첫째, 프롬프트는 약 200자뿐입니다. 런타임 환경의 기계적 설명만 담고 과제 전략, 행동 제약, 런타임 권고는 전부 빠집니다. 3,000자를 넘기는 Codex 프롬프트와 대비되는 지점입니다.

둘째, 도구는 bash 하나뿐입니다. 수십 개 프리셋 도구 대신 shell을 주면 모델이 스크립트와 도구를 과제마다 스스로 만듭니다. 커맨드 타임아웃은 하네스가 아니라 모델이 정합니다.

셋째, 메모리는 모델 자신이 가집니다. 대화 트랜스크립트가 편집 가능한 파일로 존재하고 모델은 오래된 출력을 스스로 덜어냅니다. 임계값에 도달하면 하네스가 강제 압축하는 방식은 없습니다.

넷째, 미터가 매 턴 노출됩니다. 컨텍스트 크기, 토큰 수, 경과 시간, 화폐 비용이 미터에 전부 표시됩니다. 모델은 자신의 지출을 보며 다음 행동을 조정합니다.

![설계 4요소: 약 200자 프롬프트·bash 단일 도구·파일 기반 자기 메모리·매 턴 미터](/assets/images/freehand-minimal-agent-harness-slide-05.webp)

```mermaid
flowchart TB
    A["과제 + 약 200자 런타임 환경 설명<br/>전략 지시·행동 제약 없음"] --> B["모델이 스스로 계획<br/>도구 선택·순서·타임아웃 전부 모델 몫"]
    B --> C["bash 단일 도구 호출<br/>타임아웃은 모델이 직접 설정"]
    C --> D["트랜스크립트 파일<br/>모델이 읽고 스스로 압축·편집"]
    D --> E["미터<br/>컨텍스트 크기 · 토큰 · 경과 시간 · 비용"]
    E --> B
```

주류 하네스와 Freehand의 구조 차이를 한 장으로 보면 이렇습니다.

![주류 벤더 하네스와 Freehand의 구조 비교: 사전 결정 3종 vs 한 가지 규칙](/assets/images/freehand-minimal-agent-harness-fig-arch.webp)

Freehand가 돌려주는 값의 모양은 세 대표 과제에서 같습니다. 입력은 과제 지시와 약 200자 런타임 환경 설명뿐이고, 출력은 완수 궤적의 호출 수·시간·비용·결과입니다.

![Freehand 입출력: 세 대표 과제의 과제·결과 값](/assets/images/freehand-minimal-agent-harness-fig-io.webp)

## 3,000자 프롬프트가 모델의 과업을 거부하게 만든 사례

Agents' Last Exam의 zdock 과제는 구조 공학 시뮬레이션으로, Codex의 3,000자 초과 프롬프트에는 과업에 필요한 biosecurity 문구가 빠져 있었고 모델은 10번 중 10번 모두 과업을 거부했습니다. 같은 과업을 Freehand의 약 200자 프롬프트로 주자, 모델 호출 5번에 10번 중 10번 통과했습니다.

이 사례가 보여주는 것은, 프롬프트가 길어질수록 규칙이 과업보다 먼저 모델의 주의를 차지한다는 점입니다. 벤더 하네스의 시스템 프롬프트는 안전과 브랜드 톤, 도구 사용 가이드를 한 데 담습니다. 그 규칙 덩어리 속에서 과제 특유의 제약 한 줄이 사라지면, 11개 설정 중 하나의 점수 차이가 아니라 0과 1의 차이로 이어집니다.

![주의력 차점: Codex 3,000자 프롬프트는 규칙에 매몰돼 과업 자체를 거부(0%), Freehand 200자 프롬프트는 단 5번의 호출로 10/10 완수](/assets/images/freehand-minimal-agent-harness-slide-06.webp)

OSWorld 2.1의 task 065도 같은 그림을 보여줍니다. GPT-6-astra 기준으로 Codex는 430회 도구를 호출하고 76분을 쓰며 50.7M 토큰, $57.45를 쓰고 실패했습니다. Freehand는 139회 호출, 21분, 2.86M 토큰, $9.95로 통과했습니다. 둘 다 같은 모델, 같은 과제입니다. 차이가 나는 곳은 하네스가 모델 대신 몇 가지를 정해 뒀느냐입니다.

![프리셋의 비용: OSWorld 2.1 task 065에서 도구 호출 430회 대 139회, 소요 시간 76분 대 21분, 비용 $57.45 실패 대 $9.95 성공](/assets/images/freehand-minimal-agent-harness-slide-07.webp)

## 디스크에 100개 PDF를 쓰고 컨텍스트는 73K 토큰 이하로 유지

sec_10k_financial_parsing 과제는 78페이지 PDF를 파싱하는 작업으로, OpenCode는 PDF를 청크로 읽어 컨텍스트에 올렸습니다. 3번째 호출에서 138K 토큰이 더해져, 44번째 호출에서는 260K 토큰에 달했습니다. 총 입력 9.09M 토큰, $13.09, 점수 0.914입니다.

Freehand는 100개 PDF를 먼저 디스크의 텍스트 파일로 변환해 두고 27회 호출 동안 컨텍스트를 73K 토큰 이하로 유지했습니다. 총 토큰 1.16M, 비용 $2.66, 점수 0.915를 기록합니다. 점수는 동급이고 비용은 5분의 1로 줄어듭니다.

![컨텍스트 자율: 100개 PDF를 컨텍스트에 올리는 대신 디스크에 두고 필요할 때만 읽기. OpenCode 9.09M 토큰 대 Freehand 1.16M 토큰, 점수 동급](/assets/images/freehand-minimal-agent-harness-slide-08.webp)

메모리 관리의 주체가 바뀐 것이 핵심입니다. 임계값 압축 하네스는 모델이 알지 못하는 순간에 컨텍스트를 편집합니다. Freehand에서는 트랜스크립트 파일이 모델의 작업 메모이고 모델이 언제 무엇을 덜어내는지 결정합니다. 문서처럼 큰 자원은 컨텍스트에 올리는 대신 디스크에 쓰고 필요할 때만 읽습니다.

타임아웃 자기 결정의 효과는 Terminal-Bench 4의 ctr-optimization 과제에서 가장 선명합니다. mini-swe-agent는 커맨드당 30초 한도를 적용했고 그 대가는 334번의 폴링 스텝, 403회 호출, 60.32M 토큰, $70.77이었습니다. Freehand는 24분짜리 대기 호출 하나를 스스로 정해, 42회 호출, 0.72M 토큰, $2.28로 같은 과제를 끝냈습니다.

![시간 자기 결정: mini-swe-agent 30초 강제 한도는 403회 호출·$70.77, Freehand는 24분 대기 호출 1개로 42회·$2.28, 토큰 1/80](/assets/images/freehand-minimal-agent-harness-slide-09.webp)

## 11/11 최고 점수, 비용 49% 절감

평가 범위는 5개 도메인, 3개 프론티어 모델 패밀리, 11개 설정입니다. Freehand는 11개 설정 전부에서 최고 점수를 냈고 11개 설정 전부에서 가장 적은 비용을 썼습니다.

![11/11 설정 최고 점수, 비용 −49%: 벤더 하네스(Codex·Claude Code·Gemini CLI) 대비 평균 +5.1점](/assets/images/freehand-minimal-agent-harness-slide-02.webp)

벤더 하네스(Codex, Claude Code, Gemini CLI)와 비교하면 평균 +5.1점, 비용 −49%입니다. 설정별 우위는 2.5~7.6점 범위입니다. 속도도 평균적으로 가장 빨랐습니다. 같은 과제를 통제된 재실행으로 나란히 돌리면, 나머지 하네스들은 17~62% 더 오래 걸립니다. OpenCode, Pi, DeepSeek Harness, 워크플로와 타임아웃을 고정한 bash 전용 하네스에도 우위입니다.

각 벤더의 하네스는 그 벤더의 모델과 가장 잘 맞는 하네스라는 전제 아래 읽어야 합니다. GPT-6-astra는 Codex와, Claude Opus 5.5는 Claude Code와, Gemini 4 Carbon은 Gemini CLI와 짝을 이룹니다. 짝이 된 상대에게 평균 5.1점 차이를 내는 것은, 하네스의 두께가 아니라 결정의 주체가 누구냐의 차이임을 가리킵니다.

![대표 과제당 총비용: Freehand가 소수 달러에 통과한 사이 벤더 하네스는 수십 달러](/assets/images/freehand-minimal-agent-harness-fig-bars.webp)

## Bitter Lesson이 하네스에 왔다

이 논문의 제목은 Rich Sutton의 Bitter Lesson을 인용합니다. AI 시스템에 사람의 지식을 넣으면 처음에는 도움이 되지만, 결국 일반적 방법(computation)에 이기게 된다는 교훈입니다. 그 교훈이 이제 에이전트 하네스 계층에도 도착했다는 것이 논문의 주장입니다.

사람의 결정이 담긴 프리셋, 프롬프트 전략과 도구 스위트와 타임아웃과 압축 임계값은 모델이 과제를 보기도 전에 고정됩니다. 모델이 약하면 그 고정이 안전장치입니다. 모델이 강해지면 그 고정이 상한선이 됩니다. 논문의 결론 문장은 "모델이 강해질수록, 가장 좋은 하네스는 가장 적게 결정하는 하네스다"입니다.

한 박자 더 들어가면, 하네스의 두께는 상수가 아니라 모델 능력의 함수라는 것입니다. 같은 Freehand를 weaker 모델에 쓰면 결과가 뒤집힙니다. lower-tier 모델에서는 벤더 하네스가 5.1~6.7점 앞서고 first-party 하네스가 다시 이깁니다. 그래서 정확한 표현은 "덜 주는 것이 좋다"가 아니라, 모델이 스스로 결정할 수 있는 만큼만 빼앗지 않는 것입니다.

![능력 대 하네스 행렬: lower-tier에서는 지팡이가 필요해 벤더 하네스가 5.1~6.7점 우위, frontier에서는 간섭 없는 순수 추론력이 발휘된다](/assets/images/freehand-minimal-agent-harness-slide-10.webp)

## Paxis에는 미터를 모델 앞으로 놓는 교훈이 됩니다

Paxis는 ThakiCloud의 Agent-Native Cloud로, 스킬·도구·정책·감사 로그를 일급 리소스로 다룹니다. Skill Harness가 BM25로 스킬을 고르고 샌드박스가 실행을 격리하며 정책 게이트가 행동을 통과시킵니다. Freehand의 결과에서 Paxis가 받아볼 수 있는 교훈은 세 개입니다.

첫째, 하네스 두께는 모델 티어별로 달라져야 합니다. 프론티어 모델에는 200자 수준의 런타임 설명과 단일 shell만, weaker 모델에는 구조화된 프롬프트와 프리셋 도구를 주는 이분화 설계입니다. 현재 Paxis 루프가 모든 모델에 같은 프리셋을 쓰고 있다면, 그 프리셋이 모델별로 자산인지 부채인지를 측정하는 실험이 이번 논문의 직접적 파생 과제입니다.

둘째, 컨텍스트 압축의 주체를 모델로 옮길 여지가 있습니다. 임계값 도달 시 하네스가 강제 압축하는 지금 방식은, 모델이 알지 못하는 순간에 작업 메모를 편집하는 행위입니다. 트랜스크립트 파일을 모델이 편집할 수 있게 하고 압축 대신 파일로 내려 보내는 전략을 허용하는 것은 메모리 계층의 설계 문제입니다.

셋째, 미터를 모델이 보는 자원으로 올려야 합니다. Paxis의 비용 가시성은 현재 운영자가 보는 대시보드 지표입니다. Freehand의 ctr-optimization 사례에서 모델이 자신의 폴링 비용이 보이자 스스로 대기 호출로 바꾸었고 토큰은 1/80으로 줄었습니다. 컨텍스트 크기와 경과 시간, 비용이 매 턴 프롬프트에 노출되면 운영 지표가 모델의 행동 변수가 됩니다.

![플랫폼 경제학: ① 모델 티어별 하네스 이분화 ② 압축 주체를 모델로 이동 ③ 미터를 모델의 행동 변수로 올려 서빙 부하 조정](/assets/images/freehand-minimal-agent-harness-slide-11.webp)

ai-platform 관점에서는 서빙 경제학이 바뀝니다. 334번의 폴링은 334번의 요청입니다. 모델이 24분짜리 대기 호출을 스스로 정하면, 서빙 레이어가 받는 요청 빈도와 토큰 처리량이 동시에 내려갑니다. 같은 GPU 위에서 더 많은 에이전트 세션을 돌릴 수 있는 여지가 생기는 지점입니다.

## 결론을 내리기 전, 세 가지 경계

첫째, 이 결과는 프론티어 모델 조건부입니다. lower-tier 모델에서는 벤더 하네스가 5.1~6.7점 앞서고 Freehand의 "적게 결정"은 그 구간에서 발목을 잡습니다. 모델 교체 시마다 하네스 두께를 다시 고르는 비용이 들어갑니다.

둘째, 벤더 자보고 벤치마크입니다. Microsoft가 자신의 하네스를 각 벤더의 first-party 하네스와 비교했습니다. 짝이 된 상대에게 이겼다는 점은 강력하지만, 독립 재현은 아직 필요합니다. 코드와 프롬프트가 MIT 라이선스로 공개된 github.com/microsoft/FreeHand에 있으니, 재현의 장벽은 낮습니다.

셋째, 5개 도메인은 코딩과 OS 조작, 에이전트 과업입니다. 기업 환경에는 모델의 주의를 빼앗지 않으면서도 정말로 필요한 정책 계층이 존재합니다. zdock 사례는 정책 부풀림의 위험을 보여주지만, 합리적 제약이 모델의 과업 이해를 돕는 경우도 있습니다. 경계는 "정책을 넣지 말라"가 아니라, 정책이 과업에 필요한 것만큼만 주의를 차지하는지 확인하는 것입니다.

![세 가지 경계: ① 프론티어 조건부 우위 ② 독립 재현 필요 ③ 기업 환경의 합리적 정책 계층](/assets/images/freehand-minimal-agent-harness-slide-12.webp)

## 끝으로

Freehand는 하네스 계층의 Bitter Lesson을 실증한 논문입니다. 모델에게 shell과 자신의 메모리, 미터를 주고 나머지를 모델의 결정에 맡기는 것이 그 한 가지 규칙입니다. 그 규칙이 11개 설정 전부에서 최고 점수와 가장 낮은 비용, 동시에 가장 빠른 시간을 냈습니다.

이번 주에 할 수 있는 첫 실험은 두 개입니다. 지금 돌리고 있는 에이전트 루프의 고정 폴링을 모델이 스스로 정하는 타임아웃으로 바꾸고 문서 자원은 컨텍스트에 올리는 대신 디스크의 텍스트로 변환해 두십시오. 그 다음, 컨텍스트 크기와 토큰 수, 비용이 매 턴 모델에게 보이는 미터를 하나 붙여 보십시오.

![핵심 결론 "모델이 강해질수록 가장 좋은 하네스는 가장 적게 결정하는 하네스"와 개발자 액션: 고정 폴링을 자율 타임아웃으로, 문서를 디스크 텍스트로, 미터를 프롬프트로](/assets/images/freehand-minimal-agent-harness-slide-13.webp)

코드와 프롬프트는 [github.com/microsoft/FreeHand](https://github.com/microsoft/FreeHand)에서 MIT 라이선스로 공개되어 있습니다. PyPI의 freehand-ai로 설치할 수 있고 터미널·웹·데스크톱(베타) 인터페이스가 함께 제공됩니다.

> 📄 **심층 리뷰 전문(DOCX)**: 이 논문의 상세 피어리뷰를 [Google Drive에서 다운로드](https://drive.google.com/file/d/1FtiJbyjORARmKHZHOKCM9GeQkIzPiAxy/view)할 수 있습니다.

## 출처

- [Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv:2612.02442)](https://arxiv.org/abs/2612.02442)
- [FreeHand 프로젝트 페이지 (Microsoft)](https://microsoft.github.io/FreeHand/)
- [microsoft/FreeHand (GitHub, MIT)](https://github.com/microsoft/FreeHand)
- [MLQ.ai: Microsoft's minimalist Freehand harness beats Claude Code and Codex at 49% lower cost](https://mlq.ai/news/microsofts-minimalist-freehand-harness-beats-claude-code-and-codex-at-49-lower-cost/)

> 📄 **심층 리뷰 전문(DOCX)**: 이 논문의 상세 피어리뷰를 [Google Drive에서 다운로드](https://drive.google.com/file/d/1FtiJbyjORARmKHZHOKCM9GeQkIzPiAxy/view)할 수 있습니다.
