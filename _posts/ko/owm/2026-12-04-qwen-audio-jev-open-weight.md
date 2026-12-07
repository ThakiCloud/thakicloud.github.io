---
title: "Qwen-Audio-Jev 오픈웨이트: 문장 대신 확률로 답하는 오디오 판단"
excerpt: "Qwen이 오디오 판단 모델 2종을 오픈웨이트로 공개했습니다. 생성과 파싱을 걷어낸 decision head가 choice·noul·score를 하나의 포워드 패스로 돌려주고, 0.9B Tiny는 160ms마다 스트리밍 판단을 갱신합니다."
seo_title: "Qwen-Audio-Jev 오픈웨이트, 확률로 답하는 오디오 판단 2종"
seo_description: "Qwen-Audio-Jev와 Jev-Tiny 오픈웨이트 공개. decision head 아키텍처, 32개 dataset-task 벤치, 160ms 스트리밍, 가중치 CC BY-NC-SA 4.0과 추론 코드 MIT 라이선스, 온프렘 서빙 요구를 정리합니다."
date: 2026-12-04
last_modified_at: 2026-12-04
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - qwen-audio
  - jev
  - audio-decision
  - open-weight
  - voice-agent
  - onprem
categories:
  - owm
canonical_url: "https://thakicloud.com/tech-blog/ko/owm/qwen-audio-jev-open-weight/"
---

콜센터 녹음의 품질을 매 시간 점검하고, 보이스 에이전트가 고객이 말을 끝냈는지 100밀리초 단위로 알아야 하며, 두 통화가 같은 사람의 목소리인지 검증해야 하는 사람이 있습니다. 지금 그 판단은 대부분 같은 길을 갑니다. ASR로 텍스트를 뽑고, LLM에 질문을 던지고, 돌아온 자유 문장을 규칙으로 파싱합니다. 전사 오차가 판단에 스며들고, 파싱이 어긋나면 판단 자체가 사라집니다.

2026년 12월 1일, QwenAudio(FunAudioLLM)가 이 파이프라인의 마지막 두 단계를 걷어낸 모델 두 개를 오픈웨이트로 공개했습니다. Qwen-Audio-3.1-Jev와 Qwen-Audio-3.1-Jev-Tiny입니다. 전용 decision head가 오디오와 질문, 답의 공간을 받아 확률과 점수를 하나의 포워드 패스로 돌려줍니다. 답을 문장으로 쓰고 파싱하는 대신, 미리 찍힌 칸의 값을 읽는 방식입니다. 논문은 arXiv 2610.21614이고, 12월 1일 3차 개정입니다.

이 글은 음성 판단 파이프라인을 설계하는 엔지니어, 그리고 오픈웨이트 모델을 온프렘에 올릴지를 결정하는 사람이 읽으면 됩니다. 핵심 결론은 한 줄입니다. 판단이 구조화된 출력으로 정의되는 과제라면 Jev는 생성 비용과 파싱 리스크를 구조에서 지우지만, 가중치가 비상업 라이선스라 상업 서비스로 쓰려면 제약을 먼저 확인해야 합니다.

![Qwen-Audio-Jev 오픈웨이트 공개. 핵심 수치는 논문이 보고한 MMAU Full choice 정확도입니다.](/assets/images/qwen-audio-jev-open-weight-fig-title.webp)
*Qwen-Audio-Jev 오픈웨이트 공개. 핵심 수치는 논문이 보고한 MMAU Full choice 정확도입니다.*

## 시험지처럼 생긴 문제, 산출 과제가 하나도 없다

Jev가 판단을 다루는 방식은 문제지의 형식에서 시작합니다. 입력 순서는 네 가지입니다. 질문, 답의 공간(후보 목록, 명제, 또는 스케일), 오디오, 그리고 decision token. 이 순서로 인코딩이 끝나면 모델은 답을 쓰지 않습니다. decision token 위치의 디코더 상태를 그대로 읽고, 세 가지 선형 투영(affine projection)으로 바꿔 출력을 만듭니다. choice 투영은 64개, noul은 1개, score는 10개 차원의 로짓을 냅니다. 백본의 hidden이 2048이면 64×2048, 1×2048, 10×2048인 셈입니다.

세 가지 판정 원어(primitive)가 전체입니다. choice는 후보 2~64개 중 하나를 고르는 문제로, 후보별 확률 분포(softmax)와 함께 argmax 선택지를 돌려줍니다. noul은 참/거짓 명제 하나로, 시그모이드를 거른 0~1 확률을 돌려주고 임계값은 모델 밖에서 정합니다. score는 순서 있는 2~10단계 스케일로, 레벨별 확률에서 기댓값을 계산합니다. 1~5점 스케일이라면 기댓값을 1~5 사이의 점수로 그대로 쓸 수 있습니다.

출력 토큰은 0개입니다. 생성할 문장이 없으니 파싱할 것도 없고, 답이 길어질수록 흐려지던 자기회귀 생성의 문제가 구조에서 사라집니다. 다만 질문이 여러 개면 각 질문마다 별도의 포워드 패스가 필요합니다. 한 번에 한 질문, 이게 지금의 계약입니다.

![세 가지 판정 원어(choice·noul·score)가 돌려주는 값의 모양. 레포의 실제 태스크 예시 형식이며, 확률 값은 예시입니다.](/assets/images/qwen-audio-jev-open-weight-fig-io.webp)
*세 가지 판정 원어(choice·noul·score)가 돌려주는 값의 모양. 레포의 실제 태스크 예시 형식이며, 확률 값은 예시입니다.*

## 쉽게 말하면

Jev는 산출 과제가 하나도 없는 시험지입니다. 객관식(choice), 참/거짓(noul), 채점(score)만 있고, 답을 문장으로 써야 하는 서술형은 없습니다. 채점자도 문장을 다시 읽지 않습니다. 답안지에 미리 찍혀 있는 칸의 값을 그대로 읽습니다. 기존 파이프라인은 산출 과제를 쓰게 하고 그 문장을 사람이 다시 읽어 판정하던 시험이라면, Jev는 문제지를 객관식·참거짓·채점용으로만 설계하고 답안지의 칸에서 값을 읽는 시험입니다.

이 비유는 이 글에서 계속 나옵니다. "칸의 값"은 choice의 후보 확률이고, noul의 참일 확률이며, score의 기댓값입니다.

## 35B 가운데 3B만 깨우는 백본, 텍스트 헤더를 떼어낸 구조

두 모델은 같은 부품으로 짜여 있습니다. 오디오 인코더, 오디오-언어 어댑터, 언어 백본, decision head. 차이가 크기와 어텐션 방식, 서빙 모드에 있습니다.

```mermaid
flowchart TB
  A["오디오 입력<br/>16kHz"] --> B["오디오 인코더<br/>Jev ~636M(전체 어텐션)<br/>Tiny ~160M(160ms 로컬 어텐션)"]
  B --> C["오디오-언어 어댑터<br/>프레임 그룹핑 + 투영"]
  D["질문 + 답의 공간<br/>choice · noul · score 스펙"] --> E
  C --> E["언어 백본<br/>Jev: Qwen3.5-35B-A3B MoE(활성 ~3B)<br/>Tiny: Qwen3.5-0.8B dense"]
  E --> F["decision token<br/>전체 녹음: decide · 스트리밍: decide_streaming(160ms)"]
  F --> G["decision head<br/>선형 투영 3개"]
  G --> H["choice<br/>후보 확률(softmax)"]
  G --> I["noul<br/>명제 확률(sigmoid)"]
  G --> J["score<br/>레벨 기댓값"]
```

Jev는 오디오 인코더 약 636M(전체 어텐션)에 Qwen3.5-35B-A3B MoE 백본을 씁니다. 40층, hidden 2048, expert 256개 중 토큰마다 8개를 활성으로 쓰니 전체는 약 35B, 활성은 토큰당 약 3B입니다. 전체 녹음 판단 전용이고 스트리밍은 지원하지 않습니다. Jev-Tiny는 인코더 약 160M에 Qwen3.5-0.8B dense 백본(24층, hidden 1024)을 쓰고, 전체 녹음과 스트리밍을 모두 지원합니다. Tiny의 인코더 어텐션이 160ms 단위의 로컬 어텐션인 것이 스트리밍의 핵심입니다.

두 모델에서 가장 큰 구조적 선택은 자기회귀 텍스트 출력 헤더를 제외한 것입니다. 텍스트를 내지 않는 모델이므로 파싱할 문장이 존재하지 않습니다. decision head의 실체도 3개 선형 투영이 전부입니다. "모델이 문장 대신 판정한다"는 말의 실질적 내용이 이 한 줄입니다. 학습은 두 단계입니다. 먼저 오디오 이해용 SFT(캡셔닝,개방형 질의응답, audio grounding, 객관식)로 백본을 준비하고, decision head를 붙인 뒤 인코더·어댑터·백본·헤드를 함께 SFT합니다. 각 예제는 요구하는 primitive의 손실만 활성화합니다.

## 전사, 생성, 파싱 세 단계를 지우면 무엇이 남나

기존 파이프라인의 비용은 세 단계에 나눠 있습니다. ASR 전사의 오차가 판단에 스며드는 것, LLM이 답 문장을 생성하는 출력 토큰, 그 문장을 규칙으로 파싱하는 실패 처리. Jev는 이 세 단계를 오디오 인코더와 decision head로 압축합니다.

![기존 방식은 전사한 텍스트로 답 문장을 생성하고 다시 파싱합니다. Jev는 오디오와 질문, 답의 공간을 받아 decision head에서 확률과 점수를 직접 읽습니다.](/assets/images/qwen-audio-jev-open-weight-fig-arch.webp)
*기존 방식은 전사한 텍스트로 답 문장을 생성하고 다시 파싱합니다. Jev는 오디오와 질문, 답의 공간을 받아 decision head에서 확률과 점수를 직접 읽습니다.*

그 대가는 답의 공간을 미리 명시해야 한다는 것입니다. 문제지에 없던 답은 고를 수 없습니다. "이 소리는 뭐라고 느껴져?" 같은개방형 질문은 후보를 먼저 정해 주어야 choice 판단으로 바뀝니다. 판단을 구조화할 수 있는 과제라면 이 구조가 이롭고,개방형의 탐문이어야 할 과제는 그렇지 않습니다.

레포의 README는 판단 지연의 실측 예시를 줍니다. 상주(resident) 추론에서 median 지연은 Jev가 0.320~0.346초, Jev-Tiny가 0.046~0.048초이고, 대조로 Gemini 3.1 Pro API 호출은 4.372~15.718초(네트워크 오버헤드 포함)입니다. 값이 의미하는 바를 붙이면, 판단 1건당 수십 밀리초에서 300밀리초대라면 에이전트 루프의 대기 시간에서 이 비용이 사라진다는 뜻입니다.

## 논문이 32개 dataset-task에서 보고한 수치

전체 녹음 평가는 32개 dataset-task 구성으로 이뤄졌습니다. choice 15개, noul 7개, score 10개. 스트리밍 평가(AISHELL-4 음성 활동, Rolling SNR)는 이 32개와 별도로 진행했습니다.

![choice 두 개(MMAU Full, MMSU)와 noul 하나(VoxCeleb1-O 화자 검증). 세 값 모두 정확도(%)이며 논문이 보고한 수치입니다.](/assets/images/qwen-audio-jev-open-weight-fig-bars.webp)
*choice 두 개(MMAU Full, MMSU)와 noul 하나(VoxCeleb1-O 화자 검증). 세 값 모두 정확도(%)이며 논문이 보고한 수치입니다.*

| 벤치마크(유형) | 지표 | Jev | Jev-Tiny |
|---|---|---|---|
| MMAU Full(choice, 10,000문항) | 정확도 | 79.23 | 71.79 |
| MMSU(choice) | 정확도 | 82.38 | 66.58 |
| MMAR(choice) | 정확도 | 67.70 | 52.90 |
| FLEURS-20(choice, 언어 식별) | 정확도 | 99.10 | 40.10 |
| VoxCeleb1-O(noul, 화자 검증) | 정확도 / EER | 94.20 / 5.66 | 93.23 / 6.85 |
| Smart Turn(noul, 턴 완료, 31,527클립) | 정확도 | 96.39 | 95.49 |
| NISQA overall(score) | NMAE / Pearson | 0.1110 / 0.8164 | 0.1090 / 0.8057 |
| MELD(choice, 감정) | 정확도 / macro-F1 | 56.85 / 38.84 | 53.93 / 33.24 |

숫자 뒤의 뉘앙스가 더 중요합니다. Jev의 MMAU 79.23은 공개 정답 1,000문항(MMAU-mini)과 숨겨진 정답 9,000문항을 합쳐 10,000으로 나누는 값입니다. NISQA overall의 NMAE 0.1110은 MOS 점수로 바꾸면 0.4439점 오차에 해당합니다. 또 choice 후보의 순서를 바꿨을 때의 안정성도 잰데, Jev는 네이티브 순서와 64슬롯 순회 사이 평균 정확도 차이가 0.3점 미만이고 의미 일관성은 91% 이상입니다. 후보 순서에 편향되지 않는다는 뜻입니다. Jev-Tiny는 같은 조건에서 5.9~8.5점 떨어집니다.

## 160ms마다 판단을 갱신하는 Tiny

Jev-Tiny의 스트리밍은 16kHz 오디오를 160ms(샘플 2,560개) 덩어리로 잘라 진행합니다. 각 덩어리 뒤에 decide_streaming 토큰을 넣고, 그 위치의 상태로 판단을 한 번 더 만듭니다. 각 판단은 현재와 이전 오디오만 쓰므로 인과(causal)입니다. 평가는 녹음 재방으로 했고, 실시간 지연 측정이 아닙니다. 이 점을 구분해야 합니다.

AISHELL-4 음성 활동(VAD)에서는 1,441개 오디오에서 286,310번의 판단을 읽었습니다. 정확도 92.03, F1 95.67, recall 97.35, EER 18.35, 임계값 0.20(검증 F1로 고른 뒤 고정). Rolling SNR에서는 360개 오디오에서 29,736번의 판단으로 직전 1.28초 창을 10단계(마이너스 10dB에서 30dB)로 추정했습니다. 단계 MAE 0.6348, 정확 단계 적중 53.13, 인접 단계 이내 88.79.

이 두 태스크가 바로 보이스 에이전트 파이프라인의 "귀"입니다. 고객이 말을 하고 있는지(VAD), 소음이 끼고 있는지(rolling SNR), 턴이 끝났는지는 전부 160ms 간격의 noul/score 판단으로 표현됩니다. Smart Turn 턴 완료 정확도 96.39%(논문 보고)가 같은 부류의 과제입니다.

## 서빙 경제학: 80GB 카드 한 장이 어디까지를 가리나

여기서 다루는 GPU 구성은 Linux, Python 3.10~3.12, CUDA용 PyTorch와 TorchAudio, Transformers 5.3.0, FFmpeg, 그리고 프로세스에서 보이는 GPU 한 장을 사용합니다.

**12월 7일 업데이트.** Jev-Tiny는 기본 Hugging Face 백엔드에서 CPU로도 판단을 수행합니다. 연산 정밀도는 float32입니다. [Tiny CPU 설정 안내](https://github.com/QwenAudio/Qwen-Audio-Jev/blob/d8e6060e33ad4b343cfa898734869b07887d684b/docs/environment.md#run-jev-tiny-on-cpu)에 따라 환경과 가중치를 준비한 뒤, SDK 저장소에서 다음 명령으로 예제 녹음의 악기 종류를 분류할 수 있습니다.

```bash
qwen-audio-jev --backend hf --gpus 0 --checkpoint "$JEV_CHECKPOINT" --input examples/choice.json
```

vLLM 경로는 FunASR 통합을 통합니다. 레포의 검증 기록은 81,559MiB(약 80GB) GPU 1장에서 max_model_len 2048, max_num_seqs 2로 official 예시를 돌린 것이고, gpu memory utilization은 base가 0.88, Tiny가 0.30이었습니다. 약 72GB와 약 24GB, 즉 base는 80GB 카드 한 장이 거의 전부이고 Tiny는 24GB 카드로 서빙이 시작됩니다. Tiny의 0.9B 파라미터 bf16 가중치는 약 2GB 안팎이라([이전의 실측 보고](https://thakicloud.com/tech-blog/ko/owm/qwen-audio-jev/)에서 1,884MB) 카드 한 장의 남는 공간에서 돌리기에 충분한 크기입니다.

35B-A3B MoE의 서빙 프로파일은 기억에 남습니다. 토큰당 연산은 3B 수준이지만 메모리는 35B 전체를 잡습니다. FLOPs가 아니라 용량이 병목인, 전형적인 MoE 서빙 프로필입니다. 그래서 "3B만 깨우니까 저렴하다"는 말은 연산은 맞고 메모리는 틀린 문장입니다. vLLM 관점에서는 decision head가 커스텀 헤더라 공식 백엔드가 FunASR vLLM 통합이며, 멀티 퀘스천은 질문별로 별도 패스라 배치 단위가 질문이 됩니다. SGLang 경로는 공식 검증이 없습니다.

다키클라우드의 ai-platform 관점에서 보면, 고객 온프렘 환경에서 음성 판단 엔드포인트를 올릴 때 base는 80GB GPU 1장, Tiny는 24GB 카드 1장이 현실적인 진입점입니다. 24GB 카드 한 장에 Tiny 판단과 다른 소형 모델을 함께 올리는 조합도 가능합니다.

## 가중치는 비상업, 코드는 MIT: 라이선스를 읽다

이 공개에서 가장 중요한 한 줄은 라이선스에 있습니다. HF 모델 카드 두 장(3.1-Jev, 3.1-Jev-Tiny)은 "가중치는 CC BY-NC-SA 4.0, 동반 코드는 원 라이선스를 유지한다"고 명시합니다. GitHub 레포의 LICENSE는 MIT입니다. 논문 자체는 CC BY 4.0.

| 구분 | 라이선스 | 온프렘·내부 | 상업 이용 |
|---|---|---|---|
| 모델 가중치(Jev, Tiny) | CC BY-NC-SA 4.0 | ✅ 가능 | ⚠️ NC: 상업 이용 불가, 파생 가중치도 SA |
| 추론 코드(GitHub) | MIT | ✅ 가능 | ✅ 가능 |
| 논문(arXiv 2610.21614) | CC BY 4.0 | ✅ 가능 | ✅ 가능 |

NC(NonCommercial) 조항이 서빙 결정을 가릅니다. 사내 운영과 R&D에서 돌리는 것은 가능하고, 외부 고객에게 판단 결과를 파는 상업 서비스로 쓰려면 제약을 해결해야 합니다. 해결책은 라이선스 자체가 아니라 권리자와의 별도 협의일 테고, 그 전에 "내부 사용"과 "상업 이용"의 경계를 법무와 확인해야 합니다. SA(ShareAlike) 조항도 잊지 말아야 합니다. 가중치를 fine-tune해 파생 모델을 만들면 그 파생 가중치도 같은 라이선스가 됩니다. 코드가 MIT라 파이프라인을 마음대로 고칠 수 있어도, 그 파이프라인이 싣는 가중치의 범위는 그대로입니다.

## Paxis와 ai-platform에 이 모델이 들어가는 자리

Paxis 렌즈에서 이 모델의 자리는 세 개입니다. 첫째, choice·noul·score는 에이전트가 필요한 구조화 출력을 그대로입니다. 에이전트 워크플로에서 "LLM이 JSON을 쓰고 validator가 검사한다"는 구조화 출력 게이트는 이미 다키클라우드가 쓰는 패턴이고, decision head는 그 설계 계열의 끝단입니다. 확률을 직접 읽으면 파싱 실패라는 장애 경로 자체가 사라집니다. 둘째, 160ms 스트리밍 VAD와 rolling SNR은 보이스 에이전트 파이프라인의 감각 계층입니다. "사용자가 말을 끝냈는가"는 noul이고, "소음이 끼는가"는 score이며, 두 판단을 하나의 모델이 같은 간격으로 갱신합니다. 셋째, 세 primitive가 게이트 설계의 재사용 인터페이스가 됩니다. choice는 후보 라우팅, noul은 정책 게이트의 이진 판단, score는 품질 점수.

ai-platform 렌즈에서는 두 가지가 남습니다. 3B 활성 MoE의 온프렘 서빙 경제성(위 섹션)과, 비상업 라이선스가 제품 제약으로 들어온다는 점입니다. 모델 등록소에서 가중치 라이선스를 독립 필드로 올려 "이 모델을 상업 고객에 서빙할 수 있는가"를 플랫폼이 먼저 답하게 하는 것이, NC 가중치를 붙인 오픈웨이트 시대의 관행이 돼야 합니다.

## 아직 답하지 못한 것들

다섯 가지가 남습니다. 첫째, 가중치의 비상업 라이선스는 위에서 다뤘습니다. 둘째, 단일 포워드 패스 판단의 일반화 한계입니다. 멀티 퀘스천은 질문별 별도 패스이고,개방형 판단은 인터페이스 밖이며, 답의 공간을 미리 못 정하면 판단으로 바꿀 수 없습니다. 셋째, 벤치 자체의 한계입니다. MMAU·MMSU는 큐레이션된 객관식 형식이라 실전 판단의 분포와 다를 수 있고, 멀티 큐어 통합(MMAR 67.70)과 감정(MELD 56.85)은 확실히 낮은 편입니다. Jev-Tiny는 언어 식별(FLEURS-20 40.10)에서 큰 격차를 냅니다. 넷째, 스트리밍 평가는 녹음 재방이며 실시간 지연이 아닙니다. 논문에는 지연·처리량 수치가 없고, README의 median 지연이 공개된 수치로선 전부입니다. 다섯째, 임계값 의존성입니다. In-the-Wild 합성 음성 탐지에서 Jev의 0.5 임계값 위 거짓 음성률(FNR)은 59.31%이고 ROC AUC는 72.55%입니다. 하나의 임계값으로 판정하면 안 되는 과제가 실제로 존재합니다.

## 끝으로

이번 공개의 가치는 벤치 점수보다 판단의 "형식"에 있습니다. choice·noul·score로 정의할 수 있는 판단은, 생성과 파싱이라는 두 단계를 구조에서 지울 수 있게 됐습니다. 출력 토큰 0개, 파싱 실패 0건, 대신 답의 공간 명시의 의무. 이 교환이 이롭기는 과제입니다.

기억할 것은 두 가지입니다. 가중치는 비상업이라 상업 서비스로 쓰려면 라이선스부터 확인하고, 멀티 퀘스천은 아직 질문별 패스입니다. 오늘 할 수 있는 첫 실험은 하나입니다. 자기 파이프라인에서 반복되는 판단 하나를 고르고, 답의 공간을 choice 후보나 noul 명제로 씌우고, Tiny를 24GB 카드로 올려 160ms 스트리밍 턴 감지부터 돌리는 것입니다.

- 논문: [Qwen-Audio-Jev: A Unified Interface for Audio Decisions](https://arxiv.org/abs/2610.21614) (arXiv 2610.21614, CC BY 4.0)
- 코드(MIT): [github.com/QwenAudio/Qwen-Audio-Jev](https://github.com/QwenAudio/Qwen-Audio-Jev)
- 가중치(CC BY-NC-SA 4.0): [Qwen-Audio-3.1-Jev](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev) · [Qwen-Audio-3.1-Jev-Tiny](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) · [ModelScope](https://modelscope.cn/models/FunAudioLLM/Qwen-Audio-3.1-Jev)
