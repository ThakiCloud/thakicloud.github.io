---
title: "Qwen-Audio-Jev: 전사도 파싱도 없는, 확률로 답하는 오디오 판정"
seo_title: "Qwen-Audio-Jev: 전사도 파싱도 없는, 확률로 답하는 오디오 판정"
seo_description: "Qwen이 오픈웨이트로 공개한 오디오 판정 모델 Qwen-Audio-Jev. 자유 문장을 생성해 파싱하는 대신 전용 decision head가 choice/noul/score 확률을 단일 포워드 패스로 돌려줍니다. 0.9B Jev-Tiny를 H100 1장으로 31개 템플릿·스트리밍 160ms 판정까지 실측했습니다."
excerpt: "음성 판단을 ASR로 전사하고 LLM으로 답을 받아 파싱하던 파이프라인이 확률 벡터 한 줄로 바뀝니다. Qwen-Audio-Jev-Tiny(0.9B, bf16 1.9GB)는 H100 1장에서 판정당 12~14초(프로세스 시작·모델 로딩 포함), 스트리밍 SNR은 160ms×73스텝으로 level 9에 수렴했습니다."
date: 2026-12-01
last_modified_at: 2026-12-01
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "flask"
tags:
  - qwen-audio
  - jev
  - audio-decision
  - open-weight
  - huggingface
  - metis
categories:
  - owm
canonical_url: "https://thakicloud.com/tech-blog/ko/owm/qwen-audio-jev/"
---

콜센터 녹취를 매 순간 다시 평가해야 하고 음성 어시스턴트의 의도를 토큰 단위로 판별해야 하며 회의 녹음에서 화자 전환을 감지해야 하는 사람이 있습니다. 이 글은 그들에게 씁니다. 세 사람이 지금 공유하는 파이프라인은 하나입니다. ASR로 텍스트를 뽑고 LLM에 질문을 던지고 돌아온 자유 문장을 규칙으로 파싱합니다. 전사 오차가 판단에 스며들고 파싱이 실패하면 판단 자체가 사라집니다.

2026년 11월 30일 Qwen이 오픈웨이트로 낸 Qwen-Audio-Jev는 이 파이프라인의 마지막 두 단계를 지웁니다. Jev(라틴어 judicāre, '판단하다')는 오디오와 질문, 답의 공간을 받아 **전용 decision head**가 확률이나 점수를 직접 내는 모델입니다. 자기회귀 텍스트 생성도, 자유 문장 파싱도 없습니다.

이 글은 Jev의 작은 변종 Jev-Tiny(총 0.9B 파라미터, bf16로 1,884MB)를 H100 1장에 올려 31개 태스크 템플릿 중 8개를 실행해본 실측 보고서입니다. 핵심 결론부터 말하면, 판정 1회당 12~14초(프로세스 시작과 모델 로딩 포함)였고, 스트리밍 SNR 판정은 160ms씩 73스텝을 거쳐 level 9(확률 0.999999)에 수렴했습니다. 0.9B가 카드 1장에 들어오는 크기라는 점을 잊지 말아야 합니다.

![Qwen-Audio-Jev-Tiny 타이틀 카드, 판정 1회 12~14초](/assets/images/qwen-audio-jev-fig-title.webp)
*H100 1장에서 Jev-Tiny를 실행한 실측 보고서의 헤드라인 수치입니다. 판정 1회 12~14초에는 프로세스 시작과 모델 로딩이 포함되어 있습니다.*

## 자유 문장 파싱이 죽는 자리, 확률 벡터가 들어오는 자리

Jev가 "오디오 판정"을 정의하는 방식은 기존과 다릅니다. 질문과 오디오를 입력하면, 출력은 문장이 아니라 **구조화된 확률**입니다.

```mermaid
flowchart TB
  A["오디오 입력"] --> B["오디오 인코더<br/>160M (Jev-Tiny)"]
  B --> C["오디오-언어 어댑터"]
  C --> D["언어 백본<br/>Qwen3.5-0.8B"]
  D --> E["Decision Head<br/>전용 판정 헤더"]
  E --> F["choice: 후보 확률 벡터<br/>noul: 예/아니오 단일 확률<br/>score: 레벨 확률 + 기댓값"]
```

아키텍처는 오디오 인코더, 오디오-언어 어댑터, 언어 백본, 그리고 decision head로 구성됩니다. 여기서 결정적인 차이가 하나 있습니다. Jev와 Jev-Tiny 둘 다 **자기회귀 텍스트 출력 헤더를 제외**합니다. 텍스트를 내지 않는 모델이므로, 파싱할 문장이 없으며, 토큰이 길어질수록 판단이 흐려지는 현상도 구조적으로 없습니다. 판정의 종류는 네 가지입니다. choice(후보별 확률), noul(명제 하나에 대한 예/아니오 확률), score(레벨별 확률에서 기댓값을 계산), streaming(160ms 스텝마다 갱신되는 롤링 판정).

기존 방식과 구조를 나란히 놓으면 차이가 드러납니다.

![기존 ASR+LLM 파이프라인과 Jev의 단일 포워드 구조 비교](/assets/images/qwen-audio-jev-fig-arch.webp)

## 35B MoE와, 카드 1장에 들어오는 0.9B

Jev는 두 변종으로 나옵니다.

| | Qwen-Audio-3.1-Jev | Qwen-Audio-3.1-Jev-Tiny |
|---|---|---|
| 오디오 인코더 | ~636M | ~160M |
| 언어 백본 | Qwen3.5-35B-A3B MoE (총 ~35B, 토큰당 활성 ~3B) | Qwen3.5-0.8B dense |
| 총 파라미터 | ~35B | ~0.9B |
| 가중치 크기 | 수십 GB (bf16) | 1,884MB (bf16, 실측) |
| 최소 GPU | 다수 카드 | 16~24GB 1장 |
| 스트리밍 판정 | 지원 | 지원 (speech activity + rolling SNR, 160ms) |

Jev의 본체를 뽑으려면 MoE 서빙 스택이 필요하지만, 판정의 **형식** 자체를 검증하고 프로토타입을 돌리는 데는 Tiny가 충분합니다. 두 변종이 공유하는 것은 decision head의 출력 계약입니다. 확률 벡터를 돌려주는 방식이 같으므로, Tiny에서 파이프라인을 검증한 뒤 Jev로 백본만 바꾸는 경로가 열려 있습니다.

레포에 번들된 태스크 템플릿은 31개입니다. choice 13, noul 8, score 10. 악기 분류(instrument), 방언 판별(dialect), 감정(emotion), 언어 식별(language), 풍자 탐지(sarcasm), 합성 음성 감지(synthetic_speech), 화자 검증(speaker_verification), 대화 턴 완료(turn_completion), 그리고 quality·noisiness·discontinuity 등 품질 계열 score 템플릿, 스트리밍 2종(streaming_vad, streaming_snr)까지입니다.

## 질문에 따라 바뀌는 세 가지 출력 모양

같은 모델이라도 템플릿에 따라 출력 모양이 달라집니다. 실측한 세 가지 케이스를 카드에 담았습니다.

![Jev-Tiny의 세 가지 판정 출력: choice(bass 0.9973), noul(0.9963), score(quality 4.18/5)](/assets/images/qwen-audio-jev-fig-io.webp)

choice는 후보 목록 전체에 대한 확률 분포를 돌려줍니다. 악기 분류에서는 bass가 0.9973, 다음 후보 guitar가 0.0020에 그쳐 사실상 일점 분포입니다. noul은 명제 하나에 대한 단일 확률로, 화자 검증 템플릿이 0.9963을 냈습니다. score는 레벨별 확률에서 기댓값을 계산한 값과, 1~5 점수로 매핑한 값(mapped_score)을 함께 돌려주는데, quality는 4.18/5(Good 33.8% + Excellent 47.0%)였습니다.

중요한 것은 이 세 출력 모두 **그냥 숫자**라는 점입니다. 워크플로가 "if noul > 0.9 then ..."으로 바로 연결됩니다. LLM의 답변이 "네, 같습니다"에서 "아마 같은 사람으로 보입니다만"으로 흔들리는 문제를 코드 레벨에서 없앱니다.

## 설치와 실행: 에디터블 인스톨과 ffmpeg가 전부

H100 잡(pytorch 2.11.0-cuda13.0 이미지)에서 실제로 통과시킨 설치 경로입니다.

```bash
git clone https://github.com/QwenAudio/Qwen-Audio-Jev
cd Qwen-Audio-Jev
pip install -e .                 # 에디터블 필수, 일반 pip install . 은 안 됨
pip install soundfile einops psutil
pip install imageio-ffmpeg        # ffmpeg 바이너리가 없는 환경용
```

```python
from huggingface_hub import snapshot_download
snapshot_download("FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny",
                  local_dir="./jev-tiny", max_workers=1)
```

```bash
JEV_CHECKPOINT=./jev-tiny python examples/task_demo.py --task instrument
JEV_CHECKPOINT=./jev-tiny python examples/task_demo.py --list
```

![실전 배포를 위한 에디터블 인스톨과 세 가지 필수 우회로](/assets/images/qwen-audio-jev-slide-09.webp)
*Jev-Tiny를 실제로 돌려 보려면 에디터블 인스톨, ffmpeg 바이너리 심블링크, transformers 버전 충돌 회피 세 가지가 필요합니다. 하단 숫자는 24Mbps 환경 기준 1.8GB 모델 다운로드 실측 소요 시간입니다.*

7회 재제출 끝에 정리된 함정은 셋입니다. 첫째, `pip install .` 대신 `-e .`(에디터블)이 필요합니다. 프로세서의 프론트엔드(멜 필터, 오디오 코드)가 체크아웃 경로를 참조하는데, 일반 인스톨은 패키지를 복사해 버려 "Keep the code checkout and install it with pip install -e ."로 거부됩니다. 둘째, ffmpeg가 PATH에 있어야 합니다. FunASR의 load_audio가 `ffmpeg` 바이너리를 직접 호출하는데, pytorch 이미지에는 없습니다. imageio-ffmpeg 휠에 번들된 바이너리를 `~/.local/bin/ffmpeg`로 심블링크하면 됩니다. 셋째, 레포의 requirements가 고정하는 `transformers==5.3.0`을 강제할 필요가 없습니다. 이미지의 transformers 5.16.1과 kernels 0.16.1이 함께 동작하는데, 5.3.0으로 내리면 kernels API 충돌이 납니다.

모델 다운로드 1,884MB는 24Mbps 네트워크 상한에서 552초(약 9.2분)가 걸렸습니다.

## H100 1장, 판정당 12~14초

8개 템플릿을 실행한 실측 시간입니다. 조건을 먼저 정직하게 붙입니다. 각 태스크마다 `task_demo.py`를 새 프로세스로 돌렸고, 따라서 이 wall time에는 프로세스 시작, 모델 로딩(1.9GB bf16 GPU 업로드 포함), 단일 포워드 판정이 **모두** 들어 있습니다. 순수 추론 지연이 아니며, 단일 런입니다.

![Jev-Tiny 8개 태스크 wall time (H100 NVL, 프로세스 시작+모델 로딩 포함, 단일 런)](/assets/images/qwen-audio-jev-fig-bars.webp)

| 태스크 | 유형 | 판정 | wall (초) |
|---|---|---|---|
| instrument | choice | bass, p=0.9973 | 12.7 |
| speaker_verification | noul | 0.9963 | 13.7 |
| quality | score | 3.18 → mapped 4.18/5 | 12.5 |
| noisiness | score | 2.56 → mapped 3.56/5 | 12.7 |
| audio_qa | choice | (B) She has decided..., p=0.9995 | 12.2 |
| speech_understanding | choice | (C) benefits for everyone, p=0.9994 | 12.6 |
| intent | choice | address, p=0.3363 (top-1) | 12.4 |
| streaming_snr | streaming | 73스텝, level 8→9 수렴 | 13.3 |

판정 값의 모양에 주목할 것이 두 군데 있습니다. 하나는 intent(은행 서비스 의도 인식)입니다. top-1 확률이 0.3363에 그치고, card issues 0.184, latest transactions 0.077로 확률이 분산됐습니다. audio_qa의 일점 분포와 달리, 의도 인식에서는 확신 자체가 나뉘어 담길 수 있다는 뜻입니다. 데모 1건이므로 일반화할 수는 없지만, choice 출력이 라벨이 아니라 분포라는 점을 보여주는 좋은 예시입니다.

다른 하나는 audio_qa와 speech_understanding입니다. 모두 4지선다인데, 정답 후보가 0.9994~0.9995로 나머지를 0.0002 이하로 누르고 있습니다. Tiny(0.9B)가 이 두 템플릿에서 일점 분포를 낸다는 뜻입니다.

![라벨이 아닌 분포를 반환하여 확신의 정도를 보여준다](/assets/images/qwen-audio-jev-slide-06.webp)
*choice 출력이 라벨이 아니라 분포라는 점을 실측으로 확인한 두 케이스. audio_qa는 0.9B 모델임에도 0.9995의 일점 분포를 냈고, intent는 0.336/0.184/0.077로 확신이 분산돼 담겼습니다.*

## 160ms씩 73번, 소리 나는 동안 판정이 갱신된다

streaming_snr 템플릿은 16kHz 오디오 185,760샘플(11.61초)을 2,560샘플(160ms) 단위로 쪼개며 스텝마다 SNR 레벨 판정을 갱신합니다. 처음 스텝에서는 level 8, 마지막 스텝에서는 level 9(확률 0.999999)로 수렴했습니다. 73스텝 전체를 벽시계 13.3초 안에 처리했는데, 이는 앞에서 본 대로 모델 로딩까지 포함한 시간입니다.

![160ms마다 전체 문장 생성 없이 갱신되는 롤링 판정](/assets/images/qwen-audio-jev-slide-07.webp)
*streaming_snr 실측 결과의 시간 축 시각화. 73스텝마다 레벨 확률이 갱신되며 level 8에서 level 9로 수렴합니다. 문장 단위의 판단이 아니라 시간 축 위의 확률 시계열이 되는 자리입니다.*

여기가 Jev의 "결정형" 아키텍처가 빛나는 자리입니다. 스트리밍 판정은 매 160ms마다 **전체 문장을 다시 생성**하는 것이 아니라, 현재까지의 오디오에 대한 레벨 확률을 한 번씩 계산하는 구조입니다. rolling SNR과 speech activity(streaming_vad) 두 템플릿이 이 모드를 다루고, README에 따르면 Tiny의 스트리밍 출력이 바로 "160ms마다 갱신되는 speech activity 확률 + rolling SNR 레벨"입니다. 실시간 모니터링, 화자 전환 감지, 녹음 품질 가드레일 같은 일은 "문장 단위의 판단"이 아니라 "시간 축 위의 확률 시계열"로 소비되는데, Jev가 돌려주는 것이 후자의 형식 그 자체입니다.

## Metis Serve에서는 잡이 아니라 작은 서빙 엔드포인트

ThakiCloud 관점에서 Tiny의 체감은 "서빙 대상이 되는 크기"입니다. bf16 1,884MB는 Metis Serve의 16GB 카드를 아예 쓸 수 있게 해주고, decision head는 토큰 단위의 디코드 루프가 없으므로 요청당 GPU 점유가 포워드 한 번으로 끝납니다. ASR+LLM 파이프라인을 "전사 엔드포인트 + 추론 엔드포인트 + 파싱 코드" 세 조각으로 서빙하던 것과 비교하면, 엔드포인트 하나가 판정 확률을 돌려주는 작은 서빙으로 수렴합니다.

Paxis 워크플로에서는 이 확률이 에이전트의 도구 출력으로 바로 들어갑니다. "이 녹음의 품질을 LLM에게 물어봐" 대신 "quality score decision head를 호출하고 mapped_score가 3.0 미만이면 재녹음 태스크를 생성한다"는 식으로, 판단의 판정 조건이 워크플로 코드 위에 명시적으로 올라갑니다. 확률이 숫자이므로 판정 로직은 결정론적이고, 테스트도 확률 임계값 한 줄로 됩니다.

![흔들리는 텍스트 대신 명확한 숫자로 결정되는 서빙 엔드포인트](/assets/images/qwen-audio-jev-slide-10.webp)
*Paxis 워크플로에서 decision head 출력을 조건문으로 쓰는 예시. 품질 점수 4.18이 반환되면 if score &lt; 3.0 조건을 통과해 재녹음 태스크를 트리거하지 않습니다. 숫자 기반 결정론 로직이 워크플로 위에 올라오는 자리입니다.*

다만 이 글의 실측은 Tiny 기준이며, 35B Jev까지 동일한 서빙 경제성이 성립하는지는 별개의 측정 문제입니다.

## 쓰기 전에 알아둘 네 가지

1. **이 시간 수치는 단일 런이고, 프로세스 시작+모델 로딩이 포함된 wall time입니다.** 서빙 지연으로 인용하면 안 되며, 상주 엔드포인트 기준 재측정이 필요합니다.
2. **베이스라인이 없습니다.** "ASR+LLM보다 빠르다"는 주장을 이 글에서 하지 못합니다. 대조 파이프라인의 비용·지연을 측정한 기록이 없어서입니다.
3. **판정 품질은 검증되지 않았습니다.** 실행한 오디오는 레포 번들 데모(깨끗한 단일 샘플)이며, 벤치마크 점수가 아닙니다. intent의 분산 확률처럼 실제 배포 오디오에서의 확률 모양은 다릅니다.
4. **측정된 변종은 Tiny뿐입니다.** Jev(35B MoE)의 성능·서빙 특성은 이 글의 범위 밖이며, MIT 라이선스는 레포 코드를 가리키고 가중치는 HF(FunAudioLLM)에 실려 있습니다.

## 끝으로

오디오를 "판단"해야 하는 자리에 LLM의 자유 문장을 세우던 설계에서, 그 문장 단계를 통째로 빼는 모델이 오픈웨이트로 나왔습니다. Qwen-Audio-Jev의 decision head는 확률 벡터를 돌려주므로, 파싱 코드가 사라지고 판정 조건이 워크플로 위에 올라갑니다. 오늘 할 수 있는 첫 실험은 하나입니다. 16GB 이상의 GPU가 1장 있다면, `snapshot_download("FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny")`를 내리고 `task_demo.py --task instrument`를 돌려 확률 벡터 한 줄을 직접 받아보는 것입니다. 0.9B가 판정의 **형식**을 어떻게 바꾸는지, 카드 한 장에서 체감할 수 있습니다.

- 레포: [QwenAudio/Qwen-Audio-Jev](https://github.com/QwenAudio/Qwen-Audio-Jev)
- 모델: [FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) · [FunAudioLLM/Qwen-Audio-3.1-Jev](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev)
- 소식: [@wokalski의 트윗 (2026-11-30)](https://x.com/wokalski/status/2127364697682755676)
