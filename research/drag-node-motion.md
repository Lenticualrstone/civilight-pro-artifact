# 끌어 놓기 · 노드 · 전환의 움직임 (2026-12-24)

시안 「16 애니메이션」과 「15 배경 빛」의 근거. 값과 생각만 가져오고 코드는 새로 썼다. 「검색으로만 봄」은 원문을 직접 읽지 못한 것.

## 끌어 놓기
| 참고안 | 가져온 것 | 라이선스 · 주소 |
| --- | --- | --- |
| hello-pangea/dnd | 비켜남 0.2초, 놓기 0.33–0.55초(거리에 비례), 가장자리 자동 스크롤은 끝에 가까울수록 빠르게, 끄는 것의 가운데로 판정 | Apache-2.0 · [animation.ts](https://raw.githubusercontent.com/hello-pangea/dnd/main/src/animation.ts), [auto-scroll config](https://raw.githubusercontent.com/hello-pangea/dnd/main/src/state/auto-scroller/fluid-scroller/config.ts), [design principles](https://raw.githubusercontent.com/hello-pangea/dnd/main/docs/about/design-principles.md) |
| Atlassian Pragmatic drag and drop | 원본 40%, 놓을 자리 2px 선, 놓은 뒤 **그 블록 자체를 잠깐 밝힘**(약 0.7초), 접힌 가지는 0.5초 머물면 펼침, 여럿은 겹친 묶음 + 개수, 메뉴로도 옮길 수 있게 | [디자인 안내](https://atlassian.design/components/pragmatic-drag-and-drop/design-guidelines) |
| Apple HIG | 드는 순간의 반응, 놓을 수 있는 곳만 표시, 실패하면 온 길로 돌아감 | [Drag and drop](https://developer.apple.com/design/human-interface-guidelines/drag-and-drop) |
| Calvin-LL Reorderable | Compose 목록의 순서 바꾸기, 진동 세 가지(잡음 · 칸 넘음 · 놓음), 화면 읽기에서 위 · 아래로 옮기기 | Apache-2.0 · [저장소](https://github.com/Calvin-LL/Reorderable) |
| Android 문서 | `animateItem`, `HapticFeedbackConstants`(DRAG_START · SEGMENT_TICK은 API 34부터), 길게 누르기 400ms · 여유 8dp, `MotionDurationScale` | [animateItem](https://developer.android.com/develop/ui/compose/lists), [진동](https://developer.android.com/reference/android/view/HapticFeedbackConstants), [배율](https://developer.android.com/reference/kotlin/androidx/compose/ui/MotionDurationScale) |
| dnd-kit | 손가락은 시간, 마우스는 거리로 시작 | MIT · [Touch sensor](https://docs.dndkit.com/api-documentation/sensors/touch) |
| FLIP (Paul Lewis) | 자리가 바뀐 뒤 앞 자리에서 이어서 옮김 | [글](https://aerotwist.com/blog/flip-your-animations/) |
| Notion | ⋮⋮ 손잡이, 놓을 자리의 파란 선 | [도움말](https://www.notion.com/help/writing-and-editing-basics) |

못 읽음: M3의 끌림 값, Things · Linear · Trello의 안쪽 값.

## 노드 · 확대
| 참고안 | 가져온 것 | 라이선스 |
| --- | --- | --- |
| [React Flow](https://reactflow.dev/api-reference/react-flow) | 연결 자석, 부드러운 곡선, 확대 0.5–2, 화면 맞춤의 여백 | MIT |
| [tldraw snapping](https://tldraw.dev) | 정렬선은 확대와 상관없이 화면에서 8px | 자체 라이선스(코드 안 씀) |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | 선이 카드를 따라다님 | MIT |
| [d3-zoom](https://d3js.org/d3-zoom) | 확대 전환 250ms | ISC |
| [Obsidian Canvas](https://help.obsidian.md/canvas) | 가장자리 점에서 끌어 연결 | 도움말만 읽음 |

규칙: 선은 끄는 동안 지연 없이 따라오고 놓은 뒤에만 탄성 · 자동 정렬은 스프링으로 모두 함께 · 이웃만 밝히기는 투명도만.

## 화면 전환
[Android 예측 뒤로 가기](https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back)(끄는 동안 지금 화면은 작아질 뿐 남아 있음, 35%에서 교대), [Material Components 움직임](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)(Apache-2.0, 스프링 0.9/1400 · 700 · 300), [NN/g 지속 시간](https://www.nngroup.com/articles/animation-duration/), [WCAG 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html).

## 가장자리 빛 · 스크롤 오로라
| 참고안 | 가져온 것 | 비고 |
| --- | --- | --- |
| [Gemini 전체 화면 빛 (9to5Google, 2025-11-24)](https://9to5google.com/2025/11/24/gemini-overlay-fullscreen/) | 빛이 화면 둘레를 따라 달림 | 지속 시간은 안 나옴 |
| [AuroraStrip (Framer)](https://www.framer.com/marketplace/components/aurorastrip/) | 스크롤 속도가 밝기를 움직이고 스프링으로 부드럽게 오르내림, 누르는 것을 막지 않음 | 무료 부품 · 라이선스 문구 없음 · 생각만 |
| [Motion: 스크롤 속도](https://motion.dev/tutorials/react-scroll-velocity-linked-offset) | 속도에 비례하는 물결의 세기 | 본문은 유료라 못 읽음 |
| [Compose OverscrollEffect](https://developer.android.com/reference/kotlin/androidx/compose/foundation/OverscrollEffect) | `applyToScroll`이 이동량을, `applyToFling`이 던진 속도를 줌 · 1.8.0부터 `node`로 직접 그림 | 앱에서 만들 길 |
| [Android 12 늘어짐](https://developer.android.com/develop/ui/views/touch-and-input/gestures/scroll) | 끝에 닿으면 내용이 늘어났다 돌아옴 | 앱은 기본 동작을 씀 |

못 읽음: Android Authority의 Gemini 애니메이션 기사(403). 검색으로만 봄: Siri · 삼성 엣지 라이팅의 모양.

## 정한 것
- 빛은 언제나 **둘레**를 탄다. 화면의 둘레(홈 · 진입 · 스크롤)와 블록의 둘레(내려앉은 자리).
- 놓은 자리의 표시는 둥근 물결이 아니라 **그 블록의 테두리**(사용자 정정, 2026-12-24). 손가락에 가까운 변에서 시작해 0.24초에 한 바퀴, 만나는 순간 16px 바깥으로 한 번 튕기고 0.72초에 꺼짐.
- 스크롤 오로라는 초당 1900px에서 가장 밝고, 천천히 읽을 때는 없다.
