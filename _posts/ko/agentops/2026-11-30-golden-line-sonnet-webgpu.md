---
title: "에셋 하나 없이 달리는 시네마틱 열차"
excerpt: "Claude Sonnet이 three.js on WebGPU로 끝없는 증기열차 세계 'The Golden Line'을 만들었습니다. 이미지 파일도, 3D 모델도, 오디오 파일도 없이 전부 코드로. 더 흥미로운 것은 에이전트가 성능 측정 도구를 스스로 쓰고, '황혼은 측정하지 않았다'는 한 줄까지 남긴 점입니다. 라이브 데모와 리포지토리를 결정론 감사로 검증했습니다."
seo_title: "에셋 제로 웹GPU 열차 세계, 코드만으로 만든 시네마틱 | The Golden Line"
seo_description: "Claude Sonnet Next가 만든 에셋 제로 three.js WebGPU 열차 여행 'The Golden Line'. 25,969줄의 코드, 에이전트가 스스로 쓴 성능 측정, median 6.8ms와 솔직한 한계까지 코드로 검증했습니다."
date: 2026-11-30
last_modified_at: 2026-11-30
author_profile: true
toc: true
toc_label: "목차"
toc_icon: "robot"
tags:
  - claude-code
  - webgpu
  - three.js
  - procedural-generation
  - coding-agent
  - agent-verification
categories:
  - agentops
canonical_url: "https://thakicloud.com/tech-blog/ko/agentops/golden-line-sonnet-webgpu/"
---

화면에는 황금빛 들판을 달리는 증기열차가 있습니다. 연기가 치고, 밀밭이 흔들리고, 다음 역 이름이 흐릅니다. 그런데 이 장면 뒤에는 이미지 파일이 하나도 없고, 3D 모델도, 녹음한 소리도 없습니다. 지형이 코드로 만들어지고, 텍스처는 부동소수점 배열에서 태어나며, 기적 소리는 Web Audio 노드로 합성됩니다.

이 글은 인터랙티브·크리에이티브 작업을 코딩 에이전트에 맡기려는 엔지니어를 위한 것입니다. 그리고 결론을 먼저 말합니다. 에이전트 산출물의 병목은 생성이 아니라 검증으로 넘어갔고, 이 사례는 그 답을 스스로 쓴 측정 도구와 함께 제시했습니다.

## 쉽게 말하면

한 사람의 영화 촬영 크루가 하루 만에 세트를 짓고, 조명과 사운드를 다 하고, 스스로 품질 검사까지 해간 이야기를 생각하면 됩니다. 감독(사람)은 시나리오 초안을 한 장 줬고, 그 나머지 세팅·조명·사운드·QC는 전부 한 명의 조감독(코딩 에이전트)이 밤새 끝냈습니다. 그리고 아침에 받은 것은 완성품이 아니라, 완성품과 품질 검사 성적표였습니다.

## 자산이 전혀 없는 세계는 어떻게 도는지

이 프로젝트의 이름은 The Golden Line입니다. Prasenjit Nayak이 11월 29일 올린 트윗 하나가 바이럴이 되면서 시작됐습니다. 트윗의 본문을 그대로 보면 이렇습니다. "can't believe a claude sonnet model made this / got routed to sonnet next in claude code and asked it for an endless cinematic train ride in three.js / no images. no 3d models. all code." 확인 시점 13만 뷰를 넘었고, 첨부된 영상은 유럽 시골을 달리는 끝없는 증기열차였습니다.

![13만 뷰를 기록한 트윗의 진실을 정리한 슬라이드. 바이너리 에셋 0개, 총 파일 134개, 순수 코드 라인 25,969개](/assets/images/golden-line-sonnet-webgpu-slide-02.webp)

저희는 이 주장을 코드로 확인했습니다. MIT 라이선스의 리포지토리를 내려받아 결정론 감사를 돌린 결과, 파일은 134개이고 그중 장면 소스는 JavaScript 108개 파일, 비어 있지 않은 코드 25,969줄입니다. 장면 파이프라인에 바이너리 에셋이 들어가는 통로는 0개였습니다.

GLTFLoader, OBJLoader, TextureLoader, AudioLoader, fetch, XMLHttpRequest, new Image 어느 것도 src/ 안에서 한 번도 등장하지 않습니다. 지형은 200미터 단위의 청크로 웹 워커가 만들고, 열차 앞 2.5킬로미터까지 미리 스트리밍해 옵니다. 텍스처는 DataTexture 8개, DataArrayTexture 1개, CanvasTexture 3개, 그리고 부동소수점 배열 125번의 사용으로 코드가 직접 그려냅니다.

![데이터로 그려낸 절차적 세계 슬라이드. 지형은 200m 청크 사전 스트리밍, 텍스처는 부동소수점 배열 125회, 사운드는 Web Audio 노드 직접 합성](/assets/images/golden-line-sonnet-webgpu-slide-03.webp)

리포지토리의 media/ 폴더에 웹P 이미지 6장이 있지만, 그것도 장면의 입력이 아니라 출력입니다. 드라이버 시트, 다리 위, 터널 출구, 해질녘 같은 장면을 렌더링해서 저장한 스틸과 릴 영상입니다. README의 표현을 빌리면, media/의 사진은 "이 탈것의 출력이지 입력이 아니다"입니다.

![무엇을 넣으면 무엇이 나오나. 사람 한 장의 브리프가 들어가고, 25,969줄의 코드와 장면 에셋 0개, median 6.8ms가 돌아옵니다](/assets/images/golden-line-sonnet-webgpu-fig-io.webp)
*사람이 넣은 것은 제약이 붙은 한 장의 브리프입니다. 돌아온 것은 25,969줄의 코드, 장면 에셋 0개, 그리고 에이전트가 스스로 재어 붙인 median 6.8ms입니다.*

## 브리프는 짧고 제약은 까다롭습니다

흥미로운 부분은 사람의 개입량이 적은 것입니다. 리포지토리에 PROMPT.md라는 파일이 있습니다. 첫 메시지의 개요와, 만드는 도중에 덧붙인 지시들이 그대로 보존돼 있는 세션 기록입니다. 첫 개요의 제약 목록을 원문으로 옮기면 이렇습니다.

- everything made in code: train, terrain, trees, water, sky, sound
- no image files / no 3d model files
- realism over cartoon
- it must look beautiful in the first second
- keep 60fps on an RTX 4060
- max 5 rounds
- no UI at all

"max 5 rounds"가 이 문서에서 가장 중요한 줄입니다. 브리프 자체가 비평 루프의 예산을 선언하고 있는 것입니다. 실제로 만드는 도중에 덧붙인 지시에는 "이 수정 라운드를 마치면 비평 루프를 멈춰라", "내 첫 메시지(샷 스킵 건)는 무시하고 두 번째 지시를 따라라" 같은 문장이 쌓여 있고, README는 "사람이 실제 사진과 비교하는 비평 루프를 최대 5라운드까지 요구했으나, 소유자의 요청으로 2라운드에서 멈췄다"라고 기록합니다.

아트 디렉팅은 세계관 스킬 하나에 맡겼습니다. world-taste라는 공개 스킬인데, "golden-hour rail"이라는 방향과 realism 9, density 8, life 7 같은 다이얼 값으로 세계의 맛을 조정합니다. 사람이 장면 하나하나를 지시한 게 아니라, 스킬이라는 일급 리소스에 취향의 좌표계를 맡긴 구조입니다.

![취향을 좌표계로 번역하다 슬라이드. world-taste 스킬의 Direction(Golden-hour rail), Realism 9, Density 8, Life 7 다이얼](/assets/images/golden-line-sonnet-webgpu-slide-05.webp)

```mermaid
flowchart TB
    A["사람의 브리프<br/>에셋 제로 · 60fps · max 5 rounds"] --> B["Claude Code 세션<br/>Claude Sonnet Next"]
    B --> C["world-taste 스킬<br/>아트 디렉팅 좌표계"]
    C --> D["코드만으로 된 세계<br/>지형·텍스처·오디오 전부 프로시저럴"]
    D --> E["에이전트가 쓴 자체 QA<br/>비평 루프 · 성능 측정 · 프레임별 영상 렌더"]
    E --> F["오픈소스 발행<br/>MIT · README · 측정 테이블"]
    F --> G["24시간 뒤 커뮤니티 PR<br/>Linux 렌더링 수정"]
```

## 에이전트가 직접 QA를 쓰는 시대

이 사례에서 진짜로 새로운 것은 렌더링이 아니라, 에이전트가 자신의 산출물을 검증하는 도구를 함께 만들었다는 점입니다. tools/ 폴더에는 7개의 스크립트가 있습니다.

- perf.mjs: 헤드리스 크로미움으로 150초를 돌리고 프레임 간격을 측정하는 벤치마크 (`pnpm perf --seconds 150`)
- world-check.mjs: 399줄짜리 세계 무결성 체크. 지형이 끊기거나 레일이 비틀리면 잡아야 하는 검증기
- render-video.mjs: 320줄. 스크린 녹화가 아니라 프레임 하나하나를 렌더링해서 영상으로 조립하는 파이프라인
- shot.mjs, gpu.mjs, probe.mjs: 장면 스틸, GPU 정보, 성능 탐침

![에이전트가 스스로 검증 도구를 짓는 시대 슬라이드. perf.mjs 150초 벤치마크, world-check.mjs 399줄 무결성 검증기, render-video.mjs 320줄 프레임별 영상 조립](/assets/images/golden-line-sonnet-webgpu-slide-07.webp)

사람이 "영상 하나도 만들어줘"라고 하자, 에이전트는 스크린 캡처 대신 프레임 단위 렌더링 도구를 새로 짓고, 그 도구로 1920×1080 60fps 영상 파일을 직접 만들어 제출했습니다. "no screen recording"이라는 지시가 PROMPT.md에 그대로 남아 있습니다. 지시문의 샷 리스트를 보면 이렇습니다. 가장 아름다운 골든아워 와이드 샷으로 열고, 차창, 계곡 위의 다리, 레일 바깥, 터널 출구를 지나, 열차 불이 켜진 황혼으로 끝내라고 적혀 있습니다. 영상까지 포함해 한 세션의 산출물 범위를 사람이 시나리오 수준으로 설계한 것입니다.

## 실측: median 6.8ms, 그리고 스스로 남긴 한 줄

README의 성능 테이블은 RTX 4060에서 헤드리스 크로미움으로 150초간 돌린 결과입니다. 총 21,985프레임을 측정했고, 중앙값 6.8ms, 95퍼센타일 9.0ms, 99퍼센타일 11.9ms, 최악 48.8ms였습니다. 20ms를 넘은 프레임은 7개. GPU 시간은 중앙값 4.9ms, 95퍼센타일 7.0ms이고, 실행 중 피크가 400 드로우 콜, 550만 삼각형, 18컷이었습니다.

| 샷 | 프레임 수 | median (ms) | p95 (ms) | p99 (ms) | 최악 (ms) |
|---|---:|---:|---:|---:|---:|
| Drone chase | 5,484 | 7.6 | 9.6 | 10.3 | 16.7 |
| Trackside | 5,201 | 6.2 | 8.2 | 13.2 | 19.6 |
| Viaduct | 3,906 | 6.9 | 8.5 | 10.2 | 39.2 |
| Window seat | 4,937 | 6.0 | 8.1 | 13.3 | 21.2 |
| Tunnel exit | 2,457 | 7.0 | 8.6 | 10.2 | 48.8 |
| **전체** | **21,985** | **6.8** | **9.0** | **11.9** | **48.8** |

![샷별 프레임 시간 중앙값 막대 차트. 전체 샷 median 6.8ms가 강조되어 있고, 가로축은 5ms부터 시작합니다](/assets/images/golden-line-sonnet-webgpu-fig-bars.webp)
*샷별 프레임 시간 중앙값입니다. 전체 median 6.8ms는 60fps가 허용하는 16.7ms의 절반도 채 안 됩니다.*

![여유 자체가 품질을 증명하다 슬라이드. 6.8ms median이 16.7ms 허용치 안에서 완성되고, 황혼은 측정 범위 밖이라는 에이전트의 정직한 기록까지 담김](/assets/images/golden-line-sonnet-webgpu-slide-08.webp)

60fps가 허용하는 16.7ms 안에 99퍼센타일이 들어옵니다. 중앙값 6.8ms라는 것은 프레임 예산의 절반도 채 안 쓴다는 뜻이니까, 여유 자체가 품질입니다. README는 또 "34ms를 넘긴 프레임은 3개였고, 최악의 12프레임은 어느 것도 카메라 컷 전환 때 발생하지 않았다"고 적어 둡니다. 전환 지점에서 드랍이 없어야 영화처럼 보이는 것인데, 에이전트가 그 지점을 따로 확인한 것입니다. 그런데 이 테이블 바로 뒤에는 에이전트가 스스로 쓴 한 줄이 있습니다. "이 실행은 황금빛 시간부터 이른 해질녘까지이므로, 황혼은 이 숫자의 범위 밖에 없다"는 내용입니다. 측정하지 않은 구간을 측정된 것처럼 내세우지 않은 것입니다.

저희도 macOS에서 헤드리스 크로미움으로 라이브 데모를 띄워 확인했습니다. 로딩 화면이 사라진 뒤의 장면은 실제로 렌더링됐고, HUD까지 살아 있었습니다. 화면 왼쪽 위에는 18:37과 GOLDEN HOUR, 오른쪽 위에는 다음 역 Thorncombe까지 3.4km, 오른쪽 아래에는 65km/h가 보입니다. 픽셀 분산도 단순 검은 화면이 아님을 확인했고, 이는 WebGPU가 Apple 실리콘에서도 실제로 동작한다는 뜻입니다.

![macOS 헤드리스 크로미움에서 캡처한 The Golden Line 화면. 증기기관차와 탄약차, 자주색 객차가 프로시저럴 지형과 연기와 함께 렌더링되어 있고 HUD가 살아 있습니다](/assets/images/golden-line-sonnet-webgpu-render.webp)

## 오픈소스로 나온 뒤 24시간

리포지토리는 11월 29일 06:59 UTC에 첫 커밋으로 시작해 같은 날 19:40 UTC까지 4개의 기능 커밋을 더 쌓았습니다. 로딩 화면, README 재작성과 라이선스, 드라이버 시트 카메라까지 순서대로 들어갔습니다. 그리고 11월 30일 08:19 UTC, 한 번도 이 프로젝트에 참여한 적 없는 다른 기여자(lomolomo2)의 PR이 들어옵니다. "Render the film on Linux: Vulkan flags, adapter retry, GPU frame readback."

24시간 만에 커뮤니티가 코드를 읽고, 자신의 환경에서 안 되는 부분을 찾아, PR까지 올린 것입니다. 바이럴의 반향도 같은 방향입니다. YouTube에는 "Claude Code Makes Cinematic TikTok Shorts" 같은 튜토리얼이 올라왔고, 같은 컨셉을 재현하는 포크 리포지토리도 생겼습니다.

## ThakiCloud 제품 적용 시사점

Paxis는 ThakiCloud의 Agent-Native Cloud로, 스킬·정책·감사 로그를 일급 리소스로 다룹니다. 이 사례는 그 세 가지를 한 화면에 보여줍니다.

첫째, 예산이 붙은 루프입니다. "max 5 rounds"는 비평 루프에 비용 상한을 둔 것입니다. 그리고 "소유자의 요청으로 2라운드에서 멈췄다"는, 사람이 루프의 정지를 결정했다는 증거입니다. Paxis에서 에이전트 실행에 거는 정책 게이트와 감사 로그가 하는 일과 같은 구조입니다. 에이전트를 무한히 스스로 고치도록 방두면 비용만 소진됩니다. 예산과 정지 지점이 없는 루프는 운영 대상이 아닙니다.

둘째, 취향을 스킬로 옮긴 것입니다. world-taste는 "이 세계는 realism 9, density 8, life 7이다"라고 쓰는 좌표계입니다. Paxis가 스킬을 BM25로 골라서 격리 샌드박스에서 실행하는 이유도 같은 것입니다. 취향·규칙·문법을 개별 세션에 붙이는 순간, 그 세션이 끝나면 사라집니다. 리소스로 올리면 재사용되고, 감사되고, 버전이 붙습니다.

셋째, 검증 산출물입니다. perf.mjs와 world-check.mjs는 산출물과 함께 커밋된 증거입니다. Paxis에서 에이전트의 모든 행동이 정책 게이트와 감사 로그를 통과하는 것과 같이, 크리에이티브 산출물에도 "이걸 어떻게 검증했는지"가 기록으로 따라야 합니다. 에이전트가 산출물을 만들 때 측정 도구까지 남기면, 다음 세션이 그 도구를 다시 써서 회귀를 잡을 수 있습니다. Golden Line은 이미 그 다음 세션, 즉 Linux 수정 PR을 받았습니다.

## 한계와 반론

이 사례를 읽을 때 가드가 필요합니다.

첫째, 세션 하나, 기계 하나, 브리프 하나입니다. RTX 4060에서 사람이 한 장의 개요를 준 특정 세션의 결과이며, "이제 코딩 에이전트가 3D 아티스트를 대체한다"는 일반화의 근거가 아닙니다.

둘째, WebGPU 지원은 여전히 고르지 않습니다. 이 프로젝트가 발행 24시간 만에 Linux 렌더링 수정 PR을 받은 것 자체가 그 증거입니다. 브라우저마다, 운영체제마다, GPU마다 동작이 다르기 때문에, "크로스 플랫폼"이라는 말이 실제로 무엇을 보장하는지 확인해야 합니다.

셋째, "에셋 없음"은 런타임의 주장입니다. 설계 단계에서는 위키미디어 코먼스의 CC 라이선스 사진 7장을 로컬 시각 목표로 삼아 비평 루프를 돌렸습니다. refs/는 커밋되지도 배포되지도 않지만, 만드는 동안은 사진을 보며 만들었다는 사실은 기록에 남습니다.

넷째, 성능 테이블은 황금빛 시간에서 이른 해질녘까지입니다. 에이전트 자신이 측정하지 않았다고 쓴 구간은 숫자가 없습니다. 저희 macOS 검증은 렌더링과 HUD 동작 확인에 그쳤고, 프레임 시간을 재는 것은 아니었습니다.

다섯째, 비평 루프는 5라운드 중 2라운드에서 멈췄습니다. 품질의 천장이 사람에 의해 2라운드에서 정해졌다는 뜻입니다.

![한계와 반론 슬라이드. 3D 아티스트 완전 대체가 아니라 단일 기기의 단일 세션 결과, WebGPU 지원은 파편화, 런타임은 에셋 프리이나 설계 중 참조 사진 7장 사용, 품질 천장은 소유자가 2라운드에서 결정](/assets/images/golden-line-sonnet-webgpu-slide-10.webp)

## 끝으로

에이전트에 크리에이티브 작업을 맡길 때 묻어야 하는 질문이 "이걸 만들 수 있어?"에서 "어떻게 증명할 거야?"로 바뀌었습니다. Golden Line의 답은 스스로 쓴 성능 측정 도구와, 스스로 쓴 world-check 검증기와, 스스로 남긴 "이것은 측정하지 않았다"는 한 줄이었습니다.

다음에 코딩 에이전트에 브리프를 쓸 때, 검증 예산(라운드 수, 임계값, 측정 도구)을 함께 선언해 보세요. 그리고 결과물을 받을 때 산출물과 검증 기록을 같이 확인하세요. 이 글의 사례가 보여주듯, 검증이 기록으로 붙는 순간 에이전트의 산출물은 데모가 아니라 운영 대상이 됩니다.

데모는 [여기](https://starknightt.github.io/golden-line)에서, 코드는 [StarKnightt/golden-line](https://github.com/StarKnightt/golden-line)에서 확인하실 수 있습니다.

## 출처

- [@prasenx 원 트윗](https://x.com/prasenx/status/2127035541594296533) (2026-11-29, 131,701 views)
- [StarKnightt/golden-line](https://github.com/StarKnightt/golden-line) (MIT, README, PROMPT.md)
- [StarKnightt/world-taste](https://github.com/StarKnightt/world-taste) (아트 디렉팅 스킬)
- [The Golden Line 라이브 데모](https://starknightt.github.io/golden-line)
- [YouTube: Claude Code Makes Cinematic TikTok Shorts](https://www.youtube.com/watch?v=xKINg1a74Tg) (동일 트렌드 커버리지)
