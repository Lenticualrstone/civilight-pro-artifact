# 창의 크기 · 키보드 · 큰 글자 (2026-12-24)

시안 「12 기기와 글자」의 근거. 모두 방법만 참고했고 채용한 코드는 없다. 글자 확대 표의 숫자만 시험용으로 옮겨 썼다.

| 참고 | 무엇을 따랐나 |
| --- | --- |
| [창 크기 등급](https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes) | 폭 600 · 840 경계. 기기가 아니라 앱이 받은 창으로 판단하고, 접고 펴고 돌릴 때마다 다시 판단 |
| [삼성 큰 화면 배치](https://developer.samsung.com/one-ui/largescreen-and-foldable/large_screen_layout.html) | Z 폴드는 펼쳐서 세로로도 **가로로도** 중간 폭(600–839)으로 분류 |
| [표준 배치](https://developer.android.com/develop/ui/views/layout/canonical-layouts) | 중간 폭에서는 목록과 상세 중 하나만, 보조 내용은 아래 시트로 |
| [키보드 움직임](https://developer.android.com/develop/ui/compose/system/keyboard-animations) | 입력 막대만이 아니라 본문 칸 전체가 키보드와 함께 움직임 |
| [androidx `FontScaleConverterFactory`](https://github.com/androidx/androidx/blob/androidx-main/compose/ui/ui-unit/src/androidMain/kotlin/androidx/compose/ui/unit/fontscaling/FontScaleConverterFactory.android.kt) (Apache-2.0) | 1.15 · 1.3 · 1.5 · 1.8 · 2배의 확대 표. 큰 글자일수록 덜 커진다(200%에서 14 → 26, 20 → 34, 30 → 38) |

## 200%에서 재어 찾은 것
- 모드 이름(대사 · 지침 · 장면)이 폭 48에 갇혀 서로 붙음 → 폭은 최소값으로만, 글에 맞춰 늘어남
- 타임라인의 연도 칸(64)에서 「318년경」이 잘림 → 폭을 글자 크기의 4.2배로
- 관계도 카드와 메뉴 줄의 높이가 고정이라 글이 넘침 → 최소 높이로
- 블록 메뉴가 누른 블록을 덮음 → 메뉴는 블록의 위 끝에 맞춰 붙음

## 폴드8의 폭
삼성의 표는 폴드를 가로로 펼쳐도 중간 폭이라고 적는다. 시안의 932는 배율 420으로 계산한 값이라, 기기의 화면 크기 설정에 따라 840보다 좁을 수 있다. 그러면 사이드바가 늘 보이는 틀이 아니라 「12 기기와 글자」의 한 칸 틀(704)이 펼친 화면의 기본이 된다. 기기를 연결해 `wm size` · `wm density`로 재면 정해진다.

## 확인하지 못한 것
- 폴드8에서 실제 키보드 높이, 큰 글자 설정에서의 앱 화면. 시안의 키보드 높이(300 · 220)는 그림을 위한 가정값이다.
- 낮은 창(높이 480 미만)의 한 줄 입력 막대는 이 시안의 제안이다. 따로 따른 참고안은 없다.
