# 리서치 · Google AI 시대 비주얼 아이덴티티 → Material 3 Expressive

조사일: 2026-12-07. 목적: 디자인 기조 정리, Compose 폴더블 앱으로 옮길 방법.

## 1. 핵심 원칙 (design.google, 요약)
- **에너지 하나로 통일.** 반투명 레이어, 빛나는 색, 상태에 반응하는 그라디언트가 "듣는 중 / 생각 중 / 준비됨"을 보여준다.
- **실용 앱에서는 절제.** 에너지 효과는 쓸모 있을 때만, 콘텐츠가 중심.
- **조용한 바탕 위의 에너지.** 표면 컨테이너는 적게, 아이콘은 가볍게, 무채색 바탕 → 효과가 돋보임.
- **하나의 살아 있는 시스템.** 하드웨어 곡선·소프트웨어·브랜드를 함께 설계.
- **색이 빠져도 실루엣으로 읽혀야** 한다 (개인화로 팔레트가 바뀔 수 있으므로).

## 2. 시각 장치
- **그라디언트**: 각 브랜드 색의 밝은 짝은 수학이 아닌 **손으로 고른 값**(토큰으로 저장). 밝아질수록 색상이 이동(파랑 → 시안/페리윙클). 겹침은 **더하기(additive)** — 겹친 곳이 더 밝은 제3의 색, 절대 탁해지지 않음. 앞쪽 가장자리는 선명, 꼬리는 부드럽게 사라짐. 방향 규칙은 공개 안 됨.
- **모양**: 원 기반, 둥근 모서리. "생각 중" 모양은 흐릿하게 부드러워진 점·도형. 원형 컨테이너가 에너지를 모았다가 바깥으로 내보냄.
- **글꼴**: Google Sans Flex (SIL OFL 1.1, Google Fonts 가변 폰트: `wght` 1–1000, `wdth` 25–151, `opsz` 1–144, `slnt` −10–0, `ROND` 0–100). **폰트는 써도 되지만 "Google Sans" 이름을 우리 브랜딩에 쓰면 안 됨(상표).** 한글은 별도 폰트 필요 → Pretendard(OFL) 제안.
- **모션**: 대기 중 은은히 맥동 → 입력 중 모임 → 처리 중 변화 → 완료 시 물러남. 모든 애니메이션은 시작과 끝이 분명, 속도로 기대감을 만들고 풀어줌.
- **아이콘**: 도구별 대표 색 하나 + 고유 모티프(실루엣)로 식별.
- **레이아웃·간격**: 공개된 규칙 없음. "컨테이너 최소화, 콘텐츠 중심"만.

## 3. Compose로 옮기기 (Material 3 Expressive)
- `androidx.compose.material3:material3` **1.5.0 stable (2026-11-18)**. Views용 MDC-Android는 유지보수 모드 → **Compose로 구축**.
- 테마: `MaterialExpressiveTheme(colorScheme, motionScheme, shapes, typography)`, 모션은 `MaterialTheme.motionScheme`.
- 모션 스프링 (stiffness / damping):

| 토큰 | Expressive | Standard |
| --- | --- | --- |
| Spatial fast | 800 / 0.6 | 1400 / 0.9 |
| Spatial default | 380 / 0.8 | 700 / 0.9 |
| Spatial slow | 200 / 0.8 | 300 / 0.9 |
| Effects fast / default / slow | 3800 / 1600 / 800, 1.0 | 동일 |

- 모양: `MaterialShapes`(35개 `RoundedPolygon`: Circle, Pill, Sunny, Cookie, Clover, Burst, Flower, Puffy …) + `Morph` — `androidx.graphics:graphics-shapes` 1.1.0. (1.5.0에서 아직 experimental)
- 글자: 강조 스타일 15종(`displayLargeEmphasized` 등), `Typography(defaultFontFamily = …)`.
- 1.5.0 stable 컴포넌트: `ButtonGroup`, `SplitButton`, 모양이 바뀌는 토글 버튼, **`HorizontalFloatingToolbar`**, `FloatingActionButtonMenu`, 물결 진행 표시, 유연한 앱 바, **`ShortNavigationBar` / `WideNavigationRail`**, 캐러셀.
- experimental: `LoadingIndicator`(다각형 모핑).

### Civilight Pro에 쓰는 법 (제안)
| 요구 | M3 Expressive 대응 |
| --- | --- |
| 독바 (좁은 화면) | `ShortNavigationBar` 또는 `HorizontalFloatingToolbar` |
| 사이드 패널 (넓은 화면) | `WideNavigationRail` (펼침/접힘) |
| 좁/넓 자동 전환 | `NavigationSuiteScaffold` (adaptive) |
| 채팅 입력 모드 3개 | `ButtonGroup` / 세그먼트 토글 |
| 저장·생성 중 | `LoadingIndicator` + 은은한 glow (에너지 표현은 여기만) |
| 캐릭터 아이콘 | `MaterialShapes` 모양 프레임 (원·쿠키·클로버), 선택 시 `Morph` |

## 4. 채용할 라이브러리
- Compose Material 3 (Apache-2.0)
- `androidx.graphics:graphics-shapes` 1.1.0 (Apache-2.0)
- [material-color-utilities](https://github.com/material-foundation/material-color-utilities) (Apache-2.0) — HCT·톤 팔레트. Kotlin은 소스만 → 대신 [MaterialKolor](https://github.com/jordond/MaterialKolor) (MIT, Maven 배포)로 시드 색 → `ColorScheme`.
- `androidx.compose.material3.adaptive` 1.3.0 (`NavigationSuiteScaffold`, list-detail/supporting pane), `androidx.window:window` 1.5.1 (힌지·자세)
- 에이전트 스킬: [android/skills](https://github.com/android/skills) (Apache-2.0) — `jetpack-compose/adaptive`(테이블탑 자세, 멀티 패널, 폼팩터 프리뷰 테스트), `navigation-3`, `edge-to-edge`
- 아이콘: [Material Symbols](https://github.com/google/material-design-icons) (Apache-2.0), 벡터 드로어블로 받기
- Gemini식 그라디언트는 공개 구현 없음 → `Brush.linear/radial/sweepGradient` + 손으로 고른 색 정지점, `BlendMode.Plus/Screen`(더하기 겹침), API 31+ `Modifier.blur` / AGSL `RuntimeShader`로 직접 구현.

## 5. 주의
- 그라디언트 토큰 값·각도·Gemini 모션 곡선·간격 그리드는 비공개.
- M3에는 공식 그라디언트/글로우 토큰이 없음 (브랜드 층에서 직접 정의).
- 표현적 디자인 연구: 일부 사용자는 차분한 디자인을 선호, 익숙한 패턴을 깨면(라벨 제거 등) 사용성 저하 → **강조는 핵심 동작에만.**
- m3.material.io는 JS 렌더링이라 직접 읽지 못했고, 모션 수치는 androidx 소스에서 확인.

## 읽은 자료
- https://design.google/library/google-ai-era-visual-identity
- https://design.google/library/google-sans-flex-font
- https://design.google/library/gemini-ai-visual-design
- https://design.google/library/expressive-material-design-google-research
- https://blog.google/inside-google/company-announcements/gradient-g-logo-design/
- https://developer.android.com/jetpack/androidx/releases/compose-material3
- androidx 소스: `ExpressiveMotionTokens.kt`, `StandardMotionTokens.kt`, `MaterialTheme.kt`, `MotionScheme.kt`, `MaterialShapes.kt`, `Typography.kt`
- google/fonts `ofl/googlesansflex` (METADATA, OFL, TRADEMARKS)
- material-color-utilities, android/skills, compose-samples, snippets, material-design-icons, MaterialKolor (README)
