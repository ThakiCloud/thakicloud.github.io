---
title: "NVIDIA, 지상용 슈퍼컴퓨터를 궤도로 올려보냈다"
excerpt: "Vera Rubin NVL72를 SpaceX와 공동 설계한 우주 데이터센터 Kyber Galaxy. 72개 Rubin GPU와 36개 Vera CPU를 지상 랙의 1/3 크기에 담고, 100% 태양광과 방열판 냉각으로 2027년 LEO 배치를 노립니다. 추론 인프라의 물리적 병목인 전력과 냉각이 다음 프런티어를 가르는 이유를 정리했습니다."
seo_title: "Kyber Galaxy, NVIDIA와 SpaceX의 우주 데이터센터. 1/3 크기의 NVL72"
seo_description: "NVIDIA가 GTC Washington DC에서 발표한 우주 데이터센터 Kyber Galaxy. Vera Rubin NVL72의 우주 인증 버전으로 72개 Rubin GPU와 36개 Vera CPU를 지상 랙 대비 1/3 크기에 재설계했습니다. 100% 태양광, 방열판 냉각, 2027년 발사."
date: 2026-12-04
last_modified_at: 2026-12-04
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - nvidia
  - kyber-galaxy
  - space-computing
  - vera-rubin
  - spacex
  - datacenter
  - ai-infrastructure
  - inference
categories:
  - news
canonical_url: "https://thakicloud.com/tech-blog/ko/news/nvidia-kyber-galaxy-space-datacenter/"
---

모든 추론 요청은 결국 데이터센터 안에서 돌아갑니다. 그리드 전력 대금, 수냉 배관, 랙이 차지하는 물리적 공간. 이 세 가지 제약이 지금까지 회사가 지상에서 얼마나 많은 컴퓨트를 돌릴 수 있는지 결정해 왔습니다.

12월 1일(미국 시간), GTC Washington DC에서 NVIDIA의 hyperscale·HPC 부사장 Ian Buck은 같은 슈퍼컴퓨터를 하늘로 올렸습니다. SpaceX와 공동 설계한 우주 데이터센터 플랫폼 Kyber Galaxy는 Vera Rubin NVL72를 지상 랙의 1/3 크기로 줄인 것입니다. Rubin GPU 72개와 Vera CPU 36개, 100% 태양광 전력, 방열판으로 우주로 배출되는 열. 첫 발사는 2027년으로 예정되어 있습니다.

이 글은 다음 추론 용량을 어디에 둘지 결정하는 인프라 계획자와 기술 의사결정자를 대상으로 합니다. 핵심 결론을 먼저 말합니다. Kyber Galaxy는 "새 칩이 우주로 간다"는 이야기가 아닙니다. 데이터센터의 물리적 제약, 곧 전력·냉각·공간을 새 환경에 맞춰 다시 설계한 결과이며, 추론 인프라의 병목이 칩이 아니라 물리라는 점을 보여 줍니다.

{% include video id="RqZM1E16sDc" provider="youtube" %}
NVIDIA 공식 채널의 GTC Washington DC 스포트라이트 세션 라이브 스트림(2026-12-01).

![NVIDIA Kyber Galaxy 타이틀 카드](/assets/images/nvidia-kyber-galaxy-space-datacenter-fig-title.webp)
*NVIDIA Kyber Galaxy. 지상 NVL72와 같은 컴퓨트 밀도를 1/3 크기로 담는 우주 데이터센터.*

## 1/3 크기로 줄인 슈퍼컴퓨터

먼저 무엇이 발표됐는지부터. NVIDIA는 12월 1일 GTC Washington DC에서 우주 컴퓨팅 플랫폼 "NVIDIA Space Computing"을 내놓았고, 그 핵심이 궤도 데이터센터용 AI 인프라 Kyber Galaxy입니다. 시스템은 SpaceX와 공동 설계됐으며, Vera Rubin NVL72의 우주 인증(space-qualified), 고밀도, 컴팩트 버전입니다.

Vera Rubin NVL72는 GPU 72개를 하나의 랙에 묶은 랙 스케일 시스템입니다. NVL72란 GPU 72개를 하나로 묶는 '노드 72' 랙을 가리키는 명명입니다. Kyber Galaxy에도 Rubin GPU 72개와 Vera CPU 36개가 "하나의 가속 시스템"으로 들어가고, 랙 내부 GPU끼리는 고속 인터커넥트 NVLink로 연결합니다. 들어가는 컴퓨트는 지상 데이터센터에서 도는 것과 같습니다.

바뀐 것은 껍데기입니다. 공식 발표는 "지상판과 같은 컴퓨트 밀도를 1/3 크기에"라고 표현합니다. NVIDIA는 랙 안의 컴퓨트 트레이 18개를 따로 재설계했습니다. 트레이란 GPU와 전력을 실어 나르는 카드 단위 모듈입니다. 발사체 페이로드에 들어야 하므로 트레이를 컴팩트하게 재배치했고, 트레이를 잇던 무거운 케이블 어셈블리를 회로보드 형태의 중판(midplane) 하나로 바꿨습니다. NVIDIA는 이 구조를 케이블리스(cableless) 설계라고 부릅니다.

우주 환경 강화도 재설계의 일부입니다. 공식 발표에는 방사선 내성, 단일 이벤트 업셋(single event upset, SEU) 복구, 저가스 방출(low outgas) 소재가 나옵니다. SEU란 우주 방사선 입자가 칩에 충돌해 메모리 값이 뒤집히는 현상이고, 가스 방출은 진공 환경에서 소재가 가스를 내뿜어 다른 부품을 오염시키는 문제입니다. 방사선 환경에서도 오류를 복구하고, 소재끼리 서로를 손상시키지 않는 것이 설계 목표입니다.

CNBC 보도는 열·기계·전기 시스템 전체가 재설계됐다고 덧붙입니다. 칩 몇 장을 위성에 싣는 문제가 아니라, 데이터센터에 들어갈 랙 스케일 시스템 전체를 발사체 페이로드로 재설계한 형태입니다.

Ian Buck은 기자 통화에서 Kyber Galaxy가 작아야 하는 이유를 "상업 발사에서 페이로드로 작동해야 해서"라고 설명했습니다(CNBC).

![지상 Vera Rubin NVL72와 우주 Kyber Galaxy 비교](/assets/images/nvidia-kyber-galaxy-space-datacenter-fig-arch.webp)
*지상 Vera Rubin NVL72와 우주 Kyber Galaxy. 같은 GPU·CPU 구성이지만, 전원·냉각·구조가 우주 제약에 맞게 재설계됐습니다.*

## 우주에서는 전력·냉각의 규칙이 달라진다

데이터센터 비용의 대부분을 차지하는 두 요소의 규칙이 우주에서는 완전히 달라집니다. 전력은 100% 태양광입니다. 위성 위 태양광 배열이 전류를 만듭니다. 냉각은 액체 냉각(liquid cooling) 루프와 전개식 방열판(deployable radiator)으로, 주변 공기로 열을 뺄 수 없으므로 적외선으로 우주 진공에 내보냅니다.

Ian Buck은 궤도 컴퓨터를 "태양광 패널로 광자를 넣고, 방열판으로 광자를 내보내는 시스템"이라고 설명하며 "우주에 들어가면 완전히 깨끗하다"고 말했습니다(NVIDIA 블로그). 지상에서 전력과 냉각은 지불하는 비용이라면, 궤도에서는 패널과 방열판의 물리적 제약이 됩니다.

경제적 전제는 발사체입니다. 공식 발표에는 Starship의 완전 재사용(full rocket reuse)이 전제 조건으로 나옵니다. Musk는 수년 내 우주가 컴퓨트를 놓는 가장 경제적인 곳이 될 것이라고 수차례 주장해 왔습니다. Starship 완전 재사용이 페이로드 1kg당 발사 비용을 한 등급 낮추는다는 계산이 깔려 있습니다. 질량이 싸지면 데이터센터 제약이 '땅, 그리드, 물'에서 '태양광 배열 면적과 방열판 면적'으로 이동합니다.

Buck은 통화에서 "우주에서 데이터센터를 돌리면 무한한 태양광 전력과 확장 공간이 있다"고 했고, "새로운 궤도 데이터센터가 지상 수요를 충족하기 위한 추론 용량을 추가할 것"이라고 했습니다. 지상의 추론 수요에 궤도의 컴퓨트가 응답하고, 지구관측 위성 데이터는 원천에 가깝게 처리하는 것이 목적입니다. NVIDIA가 든 용례는 재난 대응, 기후 모니터링, 지리공간 연구, 산불 감지입니다.

## 지상과 공유하는 소프트웨어 기반

눈에 띄는 부분은 소프트웨어입니다. 플랫폼은 지상과 궤도 시스템을 관통하는 하나의 CUDA 플랫폼을 씁니다. 그 위에 지리공간(geospatial) AI 툴킷 GeoNeMo와 CUDA-X 라이브러리 cuGeo·cuRF가 올라가고, 추론 스택은 지상과 같은 TensorRT-LLM과 cuDNN입니다.

공식 발표는 Kyber Galaxy를 "우주 인증 NVIDIA 시스템의 레퍼런스 아키텍처"로 규정합니다. 이 구조에서 파트너사가 우주선·태양광 배열·냉각·통신·발사 운영을 맡고, NVIDIA가 가속 컴퓨트 시스템을 제공합니다. 제품 페이지의 생태계는 SpaceX에 국한되지 않습니다. Planet Labs, Kepler Communications, Cowboy Space, EnduroSat, Firefly Aerospace 등이 이미 NVIDIA의 임베디드 AI 모듈인 Jetson과 IGX Thor를 위성·우주선에 넣었습니다.

SpaceX와의 연결도 이번이 처음이 아닙니다. 8월 24일 SpaceXAI는 Vera CPU를 도입해 에이전틱 AI를 가속하겠다고 발표했고, 최적화된 Vera Rubin NVL72 랙 스케일 시스템 기반의 1세대 Starmind AI 위성을 개발 중이라고 밝혔습니다. Vera CPU 자체는 NVIDIA가 직접 설계한 Olympus 코어 88개에 LPDDR5X 메모리로 1.2TB/s 대역폭을 내고, 에이전틱 AI와 데이터 처리 워크로드에서 x86 CPU 대비 최대 1.8배 빠릅니다.

데이터센터급 Kyber Galaxy와 별도로, 위성 자체의 온보드 처리용 임베디드 모듈도 배치합니다. Jetson Orin이 비전·항법·센서 데이터를 맡고, IGX Thor가 실시간 추론과 원격 감시를 맡습니다. 하나의 CUDA 소프트웨어 기반이 궤도의 데이터센터급 시스템에서 개별 위성의 센서 계층까지 걸친다는 뜻입니다.

제품 페이지의 한 줄이 인상적입니다. "원본 데이터가 아니라 처리된 인사이트만 지상국으로 보낸다." 위성이 모은 센서 데이터를 그 자리에 처리하고, 결과만 내려보내는 형태입니다. 다운링크 비용과 지연을 동시에 줄입니다.

![Kyber Galaxy의 입력과 출력](/assets/images/nvidia-kyber-galaxy-space-datacenter-fig-io.webp)
*Kyber Galaxy의 입력과 출력. 지상의 추론 요청과 위성 센서 데이터가 들어가면, 추론 결과와 사전 처리된 인사이트만 지상국으로 전송됩니다.*

## 지상 데이터센터 vs 우주 데이터센터, 표 한 장으로

| | 지상 데이터센터 | 우주 데이터센터 (Kyber Galaxy) |
|---|---|---|
| 전원 | ✅ 그리드 전력. 성숙하고 풍부하나 비용·제약은 지상에서 | ✅ 100% 태양광. 무한하나 배열 면적으로 한정 |
| 냉각 | ✅ 수냉. 성숙하나 물 사용과 열 관리가 비용 | ⚠️ 방열판. 물은 없으나 패널 면적으로 한계 |
| 확장성 | ⚠️ 토지·전력·인가 제약, 물리적 천장이 보임 | ✅ 확장 공간. 단 발사 용량이 상한 |
| 지연 | ✅ 밀리초 단위, 로컬 연결 | ⚠️ LEO 경유 왕복 물리적 지연, 위성 내 처리로 완화 |
| 성숙도 | ✅ 양산. Vera Rubin 월 1,000대+ 랙 출하 | ⚠️ 2027년 첫 발사, 계획 단계 |

표의 LEO(low Earth orbit)는 수백 km 고도, 약 90분 주기로 지구 주위를 도는 저궤도입니다. Kyber Galaxy의 배치 목표도 LEO입니다.

## 병목은 칩이 아니라 전력+냉각

ThakiCloud는 이 뉴스를 추론 인프라의 물리적 제약이라는 각도로 봅니다. 같은 GTC 행사에서 NVIDIA는 Vera Rubin이 이전 세대 Grace Blackwell 대비 "메가와트당 10배 많은 토큰"을 낸다고 발표했습니다. 가속 컴퓨트 시스템 사이의 경쟁 단위가 '칩 몇 장'에서 '전력 1당 컴퓨트'로 이동하고 있다는 뜻입니다.

ThakiCloud의 AI 플랫폼 Metis를 쓰는 고객에게 이것은 남의 이야기가 아닙니다. 온프렘이든 소버린이든 셀프호스팅이든, 추론 용량의 천장은 GPU 수가 아니라 데이터센터의 전력·냉각 용량입니다. Metis는 Kubernetes 위에 Kueue GPU 큐를 놓고 같은 모델을 고객 환경별로 서빙하는데, 그 구성의 운영 비용을 가르는 효율이 곧 메가와트당 토큰입니다. Kyber Galaxy는 같은 물리적 제약, 전력이 완전히 다른 형태로 풀린 첫 사례라고 읽을 수 있습니다.

한 단계 더 가면 에이전트 워크의 경제성으로 이어집니다. NVIDIA는 궤도 데이터센터의 역할을 "지상 수요를 충족하는 추론 용량을 추가"하는 것으로 못 박았습니다. 에이전트 워크의 실행 범위는 추론 용량의 한계 비용이 결정합니다. 용량의 한계 비용이 새 전력원과 효율 높은 랙으로 낮아지면, 돌릴 수 있는 에이전트 워크의 규모가 바뀝니다. 이것이 ThakiCloud의 에이전트 네이티브 클라우드 Paxis가 이 뉴스를 보는 각도입니다.

## 발사 전에 남은 질문

가장 큰 변수는 성숙도입니다. 뉴스룸 발표 자체에 "이용 가능 시기와 여부가 보장되지 않는다"는 선제 조건이 붙어 있고, 2027년 첫 발사는 계획이지 사실이 아닙니다. SpaceX의 Starmind 컨스텔레이션(보도에 따르면 최대 100만 기)도 계획 단계입니다.

발사 용량이 전제 조건입니다. Starship 완전 재사용이 페이로드 1kg당 비용을 낮추지 못하면, "확장 공간"은 이론에 머물습니다.

방사선 내성은 설계 목표이지 실적이 아닙니다. SEU 복구와 저가스 방출 소재는 LEO의 실제 방사선 환경에서 장기 운영을 통해 입증해야 할 항목이며, 아직 신뢰성 데이터가 없습니다.

유지보수 문제는 더 현실적입니다. 지상에서는 트레이 하나를 고치면 교체합니다. 궤도에서 트레이가 고나고, 방열판이 열화되고, 태양광 패널이 손상되면 어떻게 하는지는 현재 발표 어디에도 없습니다. 우주 쓰레기와 궤도 충돌 리스크도 보도에서 언급됩니다.

금융 구조도 지켜볼 부분입니다. CNBC는 Financial Times 보도를 인용해 SpaceX의 약 400억 달러 규모 GPU 대출 딜의 대출 기관들이 GPU 담보가 우주로 보내지는 데 대한 보호 조항을 구하고 있다고 전했습니다. 대출을 담보하는 자산과 그 자산이 놓일 장소가 더 이상 같은 지도에 없습니다.

## 끝으로

Kyber Galaxy는 컴퓨트 용량의 프런티어가 새 환경에서 결정되기 시작했음을 알리는 신호입니다. 12월 1일에 나온 것은 같은 Rubin GPU 72개와 Vera CPU 36개를 1/3 크기에 넣고, 100% 태양광과 방열판 냉각으로 2027년 Starmind 위성에 올라탈 계획인 시스템입니다.

독자에게 남길 것은 하나입니다. 다음 추론 용량을 계획할 때 GPU 스펙만 보지 마세요. 진짜 천장은 데이터센터의 전력·냉각·공간 제약이며, 우주 옵션은 그 제약을 다른 형태로 푸는 첫 구체적 후보입니다. 당장 첫 번째 선택지는 여전히 지상이지만, 2027년부터 옵션 목록에 우주 한 칸이 들어옵니다. 다음 용량 결정은 칩 고르기가 아니라 물리 문제입니다.

## 출처

- [NVIDIA 뉴스룸: NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership with SpaceX (2026-12-01)](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)
- [NVIDIA Space Computing 제품 페이지](https://www.nvidia.com/en-us/edge-computing/space-computing/)
- [NVIDIA 블로그: Ian Buck GTC Washington DC 회고 (2026-12-01)](https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/)
- [CNBC: Nvidia Kyber Galaxy space AI system to launch with SpaceX (2026-12-01)](https://cnbc.com/2026/12/01/nvidia-kyber-galaxy-spacex-space.html)
- [Engadget: NVIDIA's Kyber Galaxy GPUs are designed for Elon Musk's orbiting AI data centers (2026-12-02)](https://www.engadget.com/2331927/nvidias-kyber-galaxy-gpus-are-designed-for-elons-orbiting-ai-data-centers/)
- [NVIDIA 뉴스룸: SpaceXAI Adopts NVIDIA Vera CPU to Accelerate Agentic AI at Massive Scale (2026-08-24)](https://nvidianews.nvidia.com/news/spacexai-adopts-nvidia-vera-cpu-to-accelerate-agentic-ai-at-massive-scale)
- [cb_doge X 게시: Kyber Galaxy 상세 (2026-12-01)](https://x.com/cb_doge/status/2127859649085104336)
- [cb_doge X 게시: Kyber Galaxy 영상 (2026-12-01)](https://x.com/cb_doge/status/2127863012442902609)
