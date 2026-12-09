# 적응형 주사율 · 셰이더 비용 (2026-12-10)

0.4.0.1을 Z 폴드8에서 써 보니 홈 모래시계 무대와 녹음 · 전환 연출이 심하게 끊기고 발열이 났다. 이 문서는 실기기에서 잰 결과와, 주사율을 고르는 공식 방법을 정리한다.

## 실기기 측정 (Z 폴드8 · SM8850 · Adreno · Android 17)

- **화면**
  - 펼친 화면: 2448×1848, 120Hz
  - ARR(적응형 주사율): 지원
  - 주사율 범주 값: normal = 60, high = 90
  - 지원 주사율: 120 · 80 · 60 · 48 · 40 · 30 … 20
- **측정 방법**
  - 2초 동안 그린 프레임 수로 fps를 쟀다. 무대는 60fps 상한이다.
  - `gfxinfo` 가운데값은 지연이라 쓰지 않았다. 첫 측정표는 이 때문에 틀려 버렸다.
  - 홈 무대(빈 홈의 모래시계, 커버 화면)를 쟀다. 피부 온도는 40–42°C였다.

| 밀도(px/dp) | fps |
| --- | --- |
| 0.4 | 62 |
| 0.67 (0.4.0.0) | 62 |
| 1.34 (0.4.0.1 낮음) | 39–42 |
| 2.0 (0.4.0.1 높음) | 19 |

- **결론**
  - 0.4.0.0 해상도는 폴드8에서 60fps로 돈다.
  - 0.4.0.1에서 밀도를 2.0으로 올린 것이 끊김 · 발열 · 「정지 그림까지 내려감」의 원인이다.
  - 녹음 · 전환은 자동으로 내려가지 않아서 같은 밀도 그대로 끊긴다(재지는 않음).
- **아직 재지 못한 것**
  - 펼친 화면
  - 빛이 켜진 무대
  - 녹음을 진행 중간에 멈춰 둔 화면
  - 전환 효과(`LiqOverlay`)
- **무대 상자 없음**
  - 모래시계 무대는 감싸는 상자(`Lq3Frame.box`)를 쓰지 않아 화면의 모든 점이 3D 걷기를 한다.
  - 다만 매달린 실이 화면 위쪽 끝까지 닿아 있어 상자 하나로는 줄일 수 없다.
- **유리 점무늬**
  - 0.4.0.0에도 있었다(사용자 확인).
  - 실기기에서는 유리가 우윳빛 흰색이고 점이 박힌다. 에뮬레이터에서는 맑고 어둡게 비친다.
  - 밀도를 올리면 점이 더 촘촘해진다. 점이 화소 단위로 생긴다는 뜻이다.
  - 「유리 안 걷기」를 꺼도 켜도 같다. 원인은 그 뒤 단계(벽을 나간 뒤 안쪽 걷기 `march(p2,o,9.)` 또는 환경 조회)로 좁혀진다.

## 주사율 — 공식 방법

- **Android 15+ ARR**
  - View는 `setRequestedFrameRate(범주 | 숫자)`로 주사율을 요청한다.
  - 범주: NO_PREFERENCE · LOW · NORMAL · HIGH
  - 요청은 그 View가 다시 그려지는 동안만 유효하다.
  - 출처: https://developer.android.com/develop/ui/views/animations/adaptive-refresh-rate (Apache 2.0 코드 예시 · CC BY 4.0 문서)
- **Compose**
  - `Modifier.preferredFrameRate(FrameRateCategory.High | Normal | Default)` 또는 `preferredFrameRate(30f)` 같은 숫자를 쓴다.
  - 앱의 Compose UI 1.13.1에 있다.
  - 출처: https://developer.android.com/reference/kotlin/androidx/compose/ui/preferredFrameRate.modifier
- **앱 현황**: 지금은 아무 주사율도 요청하지 않는다.
- **사용자 결정(2026-12-10)**: 게임 그래픽 옵션처럼 「평소 무대 주사율」과 「전환 주사율」을 각각 고르게 한다.

## AGSL 정밀도

- `float`(highp)은 상대 정밀도 2^-16만 보장된다. `half`(mediump)는 2^-10이다.
- 레이마칭처럼 거리를 여러 번 쌓는 계산에는 기기마다 차이가 날 수 있다.
- 출처: https://developer.android.com/develop/ui/views/graphics/agsl/agsl-quick-reference
