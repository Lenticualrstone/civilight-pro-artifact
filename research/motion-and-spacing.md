# 이어지는 모션과 여백 검사 (2026-12-24)

사용자 지적(글자 버튼의 좌우 여백, 막대와 사이드바의 위아래 균형)과 요청(상태가 바뀔 때 이어지는 모션)에 맞춰 조사하고 `design/simple-system/`에 반영했다.

## 채용한 것

| 가져온 것 | 출처 | 라이선스 | 쓴 곳 |
| --- | --- | --- | --- |
| 스프링 값(감쇠 0.9, 강성 1400 · 700 · 300)과 시간 단계 | [Material Components Android · Motion](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md) | Apache-2.0 | 움직임의 값 |
| 관계에 따라 전환을 고르는 방식(이어지는 면, 공간 이동, 교대) | 위와 같음 | Apache-2.0 | 「무엇이 어떻게」 표 |
| 같은 내용은 `sharedElement`, 다른 내용이 같은 자리면 `sharedBounds` | [Compose 공유 요소](https://developer.android.com/develop/ui/compose/animation/shared-elements) | 문서 CC BY 4.0 | 목록 → 페이지, 버튼 → 메뉴 |
| 폭이 내용을 따라가는 `AnimatedContent` + `SizeTransform`, `animateContentSize` | [Compose 애니메이션](https://developer.android.com/develop/ui/compose/animation/composables-modifiers) | 문서 CC BY 4.0 | 글이 바뀌는 버튼, 칩 |
| 누른 버튼이 넓어지고 이웃이 그만큼 비켜 주는 묶음 | [Compose ButtonGroup 소개](https://joebirch.co/android/exploring-jetpack-compose-buttongroup/) | 생각만 참고 | 칩 누름(+12, −12) |
| 버튼 폭이 글을 따라가고 상태끼리 이어지는 변형 | [Figma 상호작용 버튼](https://help.figma.com/hc/en-us/articles/20953528101783-Design-an-interactive-button-component) | 생각만 참고 | 버튼 상태 |
| 도중에 바뀌면 화면의 현재 폭에서 이어 가기 | [onyx PR 16852](https://github.com/onyx-dot-app/onyx/pull/16852) | 생각만 참고 | 폭을 재서 움직이기 |
| 버튼 · 펼친 판 · 알림이 한 면으로 이어지기 | [Lumeo PR 614](https://github.com/Brain2k-0005/Lumeo/pull/614) | MIT, 생각만 참고 | 추가 버튼 → 메뉴 |
| 아이콘이 있는 쪽 여백을 4 적게 | [Compose Button](https://developer.android.com/reference/kotlin/androidx/compose/material3/ButtonDefaults) | Apache-2.0 | 버튼 여백 |
| 값이 아니라 그려진 화면을 재는 검사 | [deterministic-design-skill](https://github.com/connerkward/deterministic-design-skill) `88658fe` | MIT, 방법만 참고 | `tools/ui-check/` |

## 채용하지 않은 것

- 튀는 스프링(감쇠 0.9 미만)과 쉬지 않는 장식: 조용한 화면에 맞지 않는다.
- 옛 글이 다 사라진 뒤 새 글을 보이는 순서(onyx): 버튼이 잠깐 텅 빈다. 우리는 50ms 뒤부터 겹친다.
- 폭 움직임을 아예 금하는 규칙(설치돼 있던 모션 스킬): 큰 면과 목록에는 따르고, 작은 버튼에는 따르지 않는다. 글자를 찌그러뜨리는 `scale`보다 낫기 때문이다.

## 스킬

| 스킬 | 한 일 | 까닭 |
| --- | --- | --- |
| `compose-animations` · `compose-performance` · `compose-state-and-effects` ([chrisbanes/skills](https://github.com/chrisbanes/skills) `0403f21`, Apache-2.0) | 설치 | 확정 뒤 앱에 옮길 때 쓴다. 전부 읽음, 실행 코드 없음 |
| `ui-check` | 직접 만들어 설치 | 화면을 그려서 재고 어긋나면 실패한다 |
| [deterministic-design-skill](https://github.com/connerkward/deterministic-design-skill) | 설치 안 함 | 방법만 빌림 |
| [design-engineer-skill](https://github.com/dannyjpwilliams/design-engineer-skill) `76a95ed` | 설치 안 함 | 색 · 폭 규칙이 우리 결정과 어긋남 |

간격 · 모션 · 전환을 다루는 글 스킬은 이번 오류가 났을 때도 이미 설치돼 있었다. 글로 된 규칙만으로는 막지 못했고, 막는 것은 실패하는 검사다.

## 겪은 것

- 검사 스크립트가 문법 오류로 죽었는데 도구가 「어긋남 0곳」으로 읽은 일이 있었다. 그 뒤로 틀린 견본을 규칙마다 하나씩 매번 함께 재고, 하나라도 못 잡으면 멈춘다.
- CSS 격자 두 칸을 `0fr ↔ 1fr`로 맞바꾸면 폭이 도중에 움츠러든다(212 → 175 → 228). 앞뒤 폭을 재서 움직이면 곧다(124 → 131 → 137 → 140).
- 숨은 창에서 웹킷은 전환을 멈춘다. 애니메이션을 순간마다 세워 놓고 쟀다.
