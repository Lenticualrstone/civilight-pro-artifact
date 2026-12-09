# 탐정 모션 — 앱 반영안(6 · 7판) 조사

요청(2026-12-09, 코디네이터를 통해 사용자 답):
- 블러는 설정 옵션으로 둔다. 서리유리는 「너무 반투명」하니 보완한다.
- 순간 효과 넷(스플래시 · 저장 · 사건 해결 · 연결 · 새 단서 도착)을 넣는다. 연결 줄이 지나치게 두꺼워지는 것은 고친다.
- 화면 전환은 시안을 더 만든다. 은빛 액체 소용돌이 안을 새로 만들고, 「카드가 녹아 펼쳐짐」은 다시 만든다(지금은 점멸처럼 보임).
- 큰 연출 셋(밀랍 봉인 · 빛나는 모래시계 · 금 액체 리본)은 실시간으로 렌더한다. 모래시계는 자이로를 따라 기운다.

시안: [`design/detective-motion/`](../design/detective-motion/) 「앱 반영안 (6판)」 절. 이미지는 넣지 않았다.

## 1. 서리유리 · 블러 옵션

| 자료 | 무엇을 가져왔나 |
| --- | --- |
| Microsoft Learn 「Acrylic material」 https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic (문서) | 재료 순서: 배경 → 흐림 → 명도 보정(exclusion) → 색 덧칠 → 잡음. 배터리 절약 · 투명 효과 끔 · 저사양이면 **단색으로 바뀜**. 강조색 글자는 아크릴 위에 두지 말 것. 큰 바탕 면에는 쓰지 말 것 → 서리유리는 창 · 시트에만, 불투명도를 올리고 잡음을 더하고, 꺼지면 불투명 종이 |
| Apple HIG Materials · AOSP 창 블러(앞 조사 G9, `research/detective-blur-chrome-seal.md`) | 재료는 두께 단계(얇음 → 두꺼움)로 고른다. 글자가 올라가는 면은 두꺼운 쪽. AOSP는 블러가 꺼질 때 어둡게(dim)로 대체 |
| `research/terminology-settings.md`(시안 18) | 여럿 중 하나는 **하위 화면 + 위 미리보기 + 라디오 줄**, 목록 행에는 지금 값 — 같은 틀로 「설정 › 화면 효과」 |

결정: 서리유리는 종이 비율 58% → **88%** · 흐림 18 → **32px** · 채도 1.6 → 1.15 · 밝기 1.04, 가장자리 위 하이라이트 1px, 잡음 2%(Acrylic 레시피). 88%는 본문 · 보조 글자가 어느 뒤(바탕 · 종이 · 낮은 면 · 먹 단추, 스크림 10%)에서도 4.5:1을 넘는 가장 낮은 값이다(84% 보조 4.19 · 86% 4.36 · **88% 4.57** · 90% 4.74). 메타 글자는 불투명 종이에서도 4.69라 반투명이면 어느 값에서도 미달 → 서리유리 위 메타는 보조 글자색. 5판 58%는 먹 단추 뒤에서 보조 2.26 · 메타 1.84였다.

## 2. 길이 · 곡선 — 「점멸처럼 보이지 않게」

| 자료 | 무엇을 가져왔나 |
| --- | --- |
| androidx `MotionTokens.kt` https://github.com/androidx/androidx/blob/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/MotionTokens.kt (Apache-2.0) | 길이 토큰 Long1–4 = 450–600ms, ExtraLong1–4 = 700–1000ms. 강조 감속 (0.05, 0.7, 0.1, 1) · 강조 가속 (0.3, 0, 0.8, 0.15) |
| Material container transform 기본값(앞 조사 G7) | 앞 500 · 뒤 400ms. 시안은 이 값에 **곡선을 한 번 더** 씌워(시간 전체에 강조 감속 + 안에서 또 강조 감속) 첫 두세 프레임에 대부분이 끝났다 → 점멸로 보인 원인 |
| gl-transitions 「Swirl」 https://github.com/gl-transitions/gl-transitions (MIT, 전환마다 머리말에 라이선스) | 화면을 소용돌이로 비틀어 다음 화면으로 넘기는 전환이 흔한 관습이라는 것만. 코드는 옮기지 않았다(우리는 액체 은 띠를 거리장으로 그림) |

결정: 전환 시간은 **선형 시간**으로 받고, 단계(녹기 → 퍼짐 → 드러남 등)마다 따로 곡선을 준다. 화면 전환은 ExtraLong(700–1000ms), 소용돌이는 1000–1200ms. 뒤로 가기는 같은 길을 거꾸로, 길이 75%.

## 3. 자이로 기울기

| 자료 | 무엇을 가져왔나 |
| --- | --- |
| MDN 「DeviceOrientationEvent」 https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent (CC BY-SA) | beta(앞뒤, −180–180) · gamma(좌우, −90–90), 보안 연결(HTTPS)에서만, `requestPermission()`은 사용자가 누를 때 불러야 함(iOS Safari). 다른 출처의 iframe은 `allow="accelerometer; gyroscope"`가 있어야 이벤트가 옴 |
| Android 「Position sensors」 https://developer.android.com/develop/sensors-and-location/sensors/sensors_position (Apache-2.0 코드 · CC BY 글) | `TYPE_GAME_ROTATION_VECTOR`(자기장 안 씀 → 상대 회전이 정확), `getRotationMatrixFromVector` → `remapCoordinateSystem` → `getOrientation`(pitch −90–90 · roll −180–180) |
| Android `Display.getRotation()` https://developer.android.com/reference/android/view/Display#getRotation() | 화면이 돌아가 있으면(가로) 축을 바꿔야 함 → `remapCoordinateSystem` 인자 |

결정: 기울기 범위는 유리 ±18° · 중력 ±35°, 스프링(강성 60 · 감쇠비 0.7)으로 따라간다. 동작 줄이기면 0°로 고정. 웹 시안은 끌기를 늘 함께 둔다(센서가 안 오면 끌기만).

## 4. 실시간 렌더 · AGSL

| 자료 | 무엇을 가져왔나 |
| --- | --- |
| Android 「Using AGSL in your Android app」 https://developer.android.com/develop/ui/views/graphics/agsl/using-agsl | `RuntimeShader`(API 33+), `setFloatUniform`, Compose `ShaderBrush`, `RenderEffect.createRuntimeShaderEffect`는 뷰 전체를 다시 그려 더 비쌈 → 무대는 **따로 그린 Canvas + ShaderBrush** |
| MDN WebGL best practices(앞 조사 T13) | 해상도 배율 · 보이는 칸만 · 셰이더 병렬 컴파일 |

결정: 품질 셋(높음 · 보통 · 낮음) = 해상도 배율 + 레이마칭 걸음 수 + 효과 단계(유리 안 굴절 · 바닥 반사 · 금 먼지 · 판 꼭짓점 반짝임). 시안 페이지의 비용은 데스크톱에서 잰 값이고, 폰 값은 **앱에 넣은 뒤 실제 기기로 확인할 조건**으로 반영 계획에 넣는다(추정치를 확정값처럼 쓰지 않음).

목표 기기 바꿈(사용자, 2026-12-09): 개인용 앱이고 기기는 **갤럭시 Z 폴드8**(최신 플래그십 GPU · 120Hz). 그래서 기본은 **품질 높음**이고 품질을 눈에 띄게 깎는 최적화는 하지 않는다. 픽셀이 많은 펼친 화면(정사각형에 가까움)에서만 해상도 상한(높음 56만 px)을 건다. 120Hz 예산은 약 8.3ms — 늘 도는 모래시계 · 리본은 60fps(16.7ms)로 내려도 흐름이 느려 차이가 거의 안 보이고, 봉인 · 리본 감기처럼 짧고 빠른 움직임만 120fps를 노린다. 「낮음」은 발열 · 배터리 절약용 선택지.

폴드 자세(Jetpack WindowManager `FoldingFeature` · 경첩 각 센서): 회전 벡터는 센서가 있는 몸체 기준이라, 반쯤 펼친 테이블 자세에서는 서 있는 위 반쪽의 기울기 = 기기 자세 + 경첩 각으로 보정해야 한다. 펼친 화면을 가로로 쓰면 `Display.getRotation()`마다 `remapCoordinateSystem` 축을 바꾼다. 제안: 테이블 자세에서 모래시계는 위 반쪽(서 있는 화면), 조작은 아래 반쪽.

## 5. 남은 것
- Z 폴드8 실측 — 커버 · 펼친 화면 둘 다(AGSL 포팅 뒤).
- 이 데스크톱(노트북 GPU)에서는 높음이 모래시계 커버 폭 22–31ms · 펼친 폭 56–59ms · 리본 23–25ms · 봉인 2.4–2.8ms(GPU 동기화 포함, 21프레임 가운데값을 세 번). 폰에서 8ms를 넘으면 늘 도는 것만 60fps, 그래도 넘으면 보통.
- 아티팩트 화면이 센서 이벤트를 받는지(iframe 권한)는 이 세션에서 확인하지 못했다.

## 6. 7판(2026-12-09) — 사용자 확정에 따른 고침

요청: 사용자가 항목마다 직접 고름(「추천대로 하지말고」). 결정은 시안 「앱 반영안 (7판 확정)」 맨 위 확정 요약표.

### 6-1. 서리유리 — 1절 결정 뒤집음
- 사용자 원래 말은 「너무 **안** 비친다」였다. 1절의 88% 결정은 이 말을 거꾸로 받은 것이라 철회한다.
- **원인 조사(미리보기 브라우저에서 확인):** 시트의 계산된 `backdrop-filter`는 `blur(18px) saturate(1.6)`로 걸려 있었고, 시트와 뒤 화면 사이에 뒤를 끊는 조상(`filter` · `opacity` < 1 · `will-change` · `mask` · `clip-path` · `mix-blend-mode`)은 없었다. 5판에서도 먹 + 단추는 흐린 얼룩으로 비쳤다. 즉 렌더 실패가 아니라 값의 문제: 흐림 18px는 11–13px 글자와 1px 선을 종이색으로 펴 버리고, 종이 58%가 그 위를 다시 덮어 남는 차이가 몇 %뿐이다. 게다가 시트가 뒤 화면의 빈 곳(보드 빈 판 · 목록 끝)에 놓였다. 채도 1.6은 흑백 UI에서 효과가 없다.
- 참고: Apple HIG Materials의 두께 단계(ultraThin → thick)와 Microsoft Acrylic의 「배경 → 흐림 → 색 덧칠 → 잡음」 순서(1절 표, 같은 출처)를 그대로 따르되, 단계를 사용자가 고르게 했다. 흐림이 클수록 형태가 사라진다는 것은 미리보기에서 확인(14px에서는 카드 테두리가 안 보임 → 10px).
- 결정: 세기 셋 — 강하게 44% · 10px · 채도 1.2 · 밝기 1.04 / 적당히 34% · 6px · 1.15 · 1.02(처음 값 제안) / 약하게 24% · 4px · 1.1 · 1.0. 잡음 2% · 위 가장자리 빛 1px는 그대로.
- 대비: 이 비율에서 글자만으로는 먹 단추 면 뒤 본문 2.0–3.2라 미달. 글자 둘레에 종이색 halo(text-shadow 1 · 2 · 4 · 8px)를 깔고, 메타는 보조 글자색. halo가 글자 바로 뒤에 종이색 85%를 깐다고 보면 가장 낮은 값이 본문 11.54 · 보조(=메타) 4.61(약하게)로 모두 통과. 85%는 근사라 앱에서 다시 잰다. 글자 halo는 WCAG가 따로 정하지 않지만, 「글자 뒤 배경색」을 바꾸는 방식으로 1.4.3 대비를 맞추는 흔한 방법(이미지 위 글자 그림자)과 같다.

### 6-2. 연결 줄 두께 — 옵션
- 「이것도 옵션으로」 → 얇게 · 보통 · 굵게. 부푸는 몫(자라는 끝 반지름 · 이음매 smin · 흐르는 구슬)에 0.4 · 1 · 2.1배. 잰 값은 시안 2절 표.

### 6-3. 전환 · 성능 · 폴드
- 전환은 물결 · 검은 태양 · 수은 막만. 서재 → 개요는 Material 「컨테이너 변환」을 제안. 출처: Material Components for Android 「Motion」 문서 https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md (Apache-2.0, 2026-12-09 확인) — 컨테이너 변환은 카드 · FAB가 상세로 열리는 「컨테이너가 있는」 요소 사이, 공유 축은 공간 · 위아래 관계가 있는 화면, 건너뛰는 페이드(fade through)는 관계가 약한 화면(아래 내비게이션 목적지 바꾸기). 그래서 수은 막은 패널 목적지 바꾸기(건너뛰는 페이드 자리), 서재 → 개요는 컨테이너 변환.
- 「60fps로 낮춤」: 늘 도는 모래시계 · 금 리본만, 품질 그대로. 출처: Android 개발자 문서 「Frame rate」 https://developer.android.com/media/optimize/performance/frame-rate (2026-12-09 확인) — `setFrameRate()`는 API 30+, 「60Hz보다 높게 돌 생각이 없는 게임」이 `Surface.setFrameRate(60, FRAME_RATE_COMPATIBILITY_DEFAULT)`를 부르는 예가 있고, 스케줄러가 꼭 따른다는 보장은 없다. 모래시계는 앱 창과 같은 표면에 그리므로 창 전체를 60Hz로 묶지 않고, 그리기 쪽에서 한 프레임씩 거르는 방식(웹 시안의 `cap60`과 같음)을 기본으로 한다. 따로 `SurfaceView`로 떼면 그 표면에만 `setFrameRate(60f)`.
- 플렉스 모드(반쯤 펼침)는 사용자 기기가 지원하지 않아 뺀다. 커버 · 펼친 화면만.

