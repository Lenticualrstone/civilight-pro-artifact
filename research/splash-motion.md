# 아이콘별 시작 화면(스플래시) 움직임 — 참고 원칙과 기법

> 이어짐(2026-12-08): 사용자가 1~2초 강제 재생 모션그래픽으로 방향을 바꿈 → [`splash-motion-graphics.md`](splash-motion-graphics.md). 아래 원칙 2(건너뛰기) · 3절 시간 틀(0.85초)은 짧은 안 기준이다. 번쩍임 금지 · 동작 줄이기 · 곡선 토큰은 그대로.

2026-12-08. 앱 아이콘 8개(추린 후보)마다 시작 움직임을 정하기 위한 조사. 웹만 봤고 실기기 시험은 하지 않았다. 앱 아이콘 고르기 · 별칭 제약은 [`app-icon-picker.md`](app-icon-picker.md).

## 0. 전제가 기법을 정한다

- 별칭(`activity-alias`)은 테마를 못 가져서 시스템 스플래시 애니메이션은 아이콘마다 다르게 할 수 없다. → 시스템 스플래시는 **움직이는 아이콘 없이**(기본값 = 런처 아이콘 정지 화면), 움직임은 **앱이 같은 자리에서 이어서** 그린다(`setOnExitAnimationListener` → `SplashScreenViewProvider.iconView` 위치, 끝나면 `remove()`).
- 그래서 **0프레임 = 정지 아이콘**(같은 자리 · 크기 · 색). 아이콘 전체를 빈 화면에서 다시 그리는 기법(선 그리기 · 마스크 드러내기)은 이미 보이던 아이콘이 사라졌다 다시 나타나므로 **부분 요소에만** 쓴다.
- 미확인: 움직이는 아이콘을 비워 두면 시스템이 별칭마다 그 별칭 아이콘을 보여 주는지(문서는 "기본값은 런처 아이콘"까지만, AOSP 코드 추적으로는 그렇다). 실기기 확인.

## 1. 원칙

1. 시스템 스플래시 아이콘 애니메이션은 휴대폰에서 1,000ms 이하 권장, 시작 지연 166ms 이하. 앱 안 이어받는 부분은 체감 시작 시간에 더해지므로 0.6~0.9초 안(추론). [Android 스플래시]
2. 앱 준비가 빠르면 건너뛸 수 있게. 추가 스피너 없음. 덜 그려진 화면을 보여 주지 않는다. [Android 스플래시]
3. 바꿀 수 있는 것은 아이콘 구간과 퇴장뿐. 문서 예시 퇴장은 200ms. 배경은 불투명 단색, 아래쪽 브랜드 이미지 권하지 않음. [Android 스플래시]
4. 시작 화면은 예술적 표현의 자리가 아니고, 첫 화면과 맞추며 번쩍임을 피한다(iOS 지침이지만 「조용한 잉크」와 맞음). [Apple HIG Launching]
5. 곡선 · 시간 토큰: 들어옴 강조 감속 `(0.05, 0.7, 0.1, 1)`, 나감 강조 가속 `(0.3, 0, 0.8, 0.15)`, 표준 `(0.2, 0, 0, 1)`. Short 50~200ms, Medium 250~400ms, Long 450~600ms. [MDC-Android Motion.md]
6. 번쩍임: 1초에 3번 넘게 번쩍이면 안 된다(WCAG 2.3.1, A). 불꽃 일렁임은 **밝기 · 투명도 깜빡임이 아니라 모양 · 흔들림**으로. 글로우 · 번짐 점화 없음. [W3C 2.3.1]
7. 동작 줄이기: Android에는 직접 API가 없고 `ANIMATOR_DURATION_SCALE` = 0(애니메이션 삭제)으로 판단. Compose 1.2+ 애니메이션은 이를 따른다. 켜져 있으면 고유 동작 없이 바로 첫 화면. [Settings.Global] [Panula]

## 2. 기법 → 채용

| 기법 | 모양 · 시간 | 채용한 아이콘 |
| --- | --- | --- |
| 예비 동작 · 안착 | 1.0 → 0.97 → 1.0, 0.3~0.45초 | 먹 바탕이 아닌 다섯 |
| 불꽃 흔들림 | 아래를 축으로 ±3° 한 번(반복 없음) | 불꽃이 있는 여덟 모두 |
| 두 색 엇갈림 | 속불이 0.06초 늦게 같은 흔들림(색은 그대로) | 펜촉 불꽃 · 책에서 오르는 불 |
| 부분 선 그리기 | 펜촉 틈만 위에서 아래로 다시 그어짐 | 불꽃 펜촉 · 펜촉 불꽃 · 먹 바탕 불꽃 펜촉 · 한 색 펜촉 불꽃 |
| 숨(구멍 오므림) | 심지 구멍이 0.78배로 오므렸다 펴짐 | 두 색 불꽃 · 먹 바탕 한 색 불꽃 |
| 책장 안착 | 책등을 축으로 2.5° 벌어졌다 닫힘(3D 넘김은 평면 아이콘에 안 맞음) | 책에서 오르는 불 · 먹 바탕 책 불꽃 |
| 불꽃 다시 오름 | 살짝 낮아졌다(3dp, 0.9배) 다시 오름 | 책 두 개 |
| 먹 번짐 바탕 | 아이콘 바탕 원이 0.97배에서 퍼지듯 안착 | 먹 바탕 셋 |
| 펜 대기 | 한 색 실루엣이 2dp 내려앉았다 돌아옴 | 한 색 펜촉 불꽃 |
| 줄어들며 사라짐(퇴장) | 아이콘 0.9배 + 사라짐 0.2초, 바탕 0.25초, 첫 화면 1.02 → 1배 | 여덟 모두(기본 퇴장) |
| 확대 통과(Twitter식) · 섬광 | 큰 마스크 확대 · 빛 번쩍임 | **채용 안 함**(크고 번쩍임 — 「조용한 잉크」 · 2.3.1과 어긋남) |

실제 앱에서 불꽃 점화 · 먹 붓 드러내기 · 책장 넘기기를 시작 화면에 쓴 사례는 찾지 못했다(미확인). 기법 이름과 원리만 참고했고 다른 사람의 애니메이션 파일(Lottie 등)은 가져오지 않았다.

## 3. 시간 틀 (앱 안 부분, t=0 = 이어받는 순간)

| 구간 | 초 | 내용 |
| --- | --- | --- |
| 이어받기 | 0 | 정지 아이콘과 같은 프레임을 겹침 |
| 예비 동작 · 고유 동작 | 0 ~ 0.6 | 아이콘마다 위 기법 한두 개 |
| 퇴장 | 0.6 ~ 0.85 | 아이콘 0.9배 + 사라짐(강조 가속 0.2초), 바탕 0.25초, 서재 1.02 → 1배(강조 감속 0.25초) |
| 정리 | 0.85 ~ | `remove()` |

앱이 늦게 준비되면 다 그린 모습으로 멈춰 기다린다(반복 없음).

## 출처

| 출처 | 발행 | 비고 |
| --- | --- | --- |
| https://developer.android.com/develop/ui/views/launch/splash-screen | Google | 공식 문서 |
| https://developer.android.com/reference/kotlin/androidx/core/splashscreen/SplashScreenViewProvider | Google | 공식 문서 |
| https://developer.android.com/guide/topics/manifest/activity-alias-element | Google | 공식 문서 |
| https://developer.android.com/reference/android/provider/Settings.Global | Google | 공식 문서 |
| https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md | Material Components | 토큰 값만 인용(저장소 라이선스 미확인, Apache-2.0 추정) |
| https://m1.material.io/patterns/launch-screens.html · https://m1.material.io/motion/duration-easing.html | Google Material 1 | 유지 중단 문서, 원칙만 |
| https://developer.apple.com/design/human-interface-guidelines/launching | Apple | 원칙만(검색 요약으로 확인) |
| https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html | W3C | W3C 문서 라이선스 |
| https://dev.to/eevajonnapanula/android-animations-and-reduced-motion-2em2 | DEV · 개인 글 | 기법만 참고 |
| https://www.androiddesignpatterns.com/2016/11/introduction-to-icon-animation-techniques.html | Alex Lockwood | 기법 이름만 참고 |
| https://reactnative.dev/blog/2018/01/18/implementing-twitters-app-loading-animation-in-react-native | React Native 블로그 | Twitter 시작 애니메이션 비공식 재구성, 참고용 |
| https://help.lottiefiles.com/animation-licensing-basics- | LottieFiles | 라이선스 확인용, 파일은 쓰지 않음 |
