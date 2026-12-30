# 노션 · 안드로이드 디자인 가이드 · 애플 HIG (2026-12-31)

[`notes/design-philosophy.md`](../notes/design-philosophy.md)의 근거. 원문을 읽고 뜻만 옮겼다. 글과 그림의 권리는 원저작자에게 있고 채용한 코드는 없다.

## 노션
| 자료 | 본 것 |
| --- | --- |
| [페이지 디자인을 고치며(2026-03)](https://www.notion.com/blog/updating-the-design-of-notion-pages) | 좋은 도구는 비켜서 있다. 블록마다 달랐던 여백을 하나의 규칙으로. 이웃한 같은 줄은 좁게, 문단 사이는 넓게 |
| [데이터 모델](https://www.notion.com/blog/data-model-behind-notion) | 보이는 것은 모두 블록. 종류를 바꿔도 속의 것을 잃지 않음 |
| [블록이란](https://www.notion.com/help/what-is-a-block) | 어느 블록이든 같은 손잡이로 옮기고 바꿈 |
| [꾸미기](https://www.notion.com/help/customize-and-style-your-content) | 글꼴 셋, 작은 글씨, 전체 너비. 블록의 손잡이는 가리킬 때만 나타남 |
| [배치](https://www.notion.com/help/layouts) | 속성은 제목 아래 또는 여닫는 오른쪽 칸. 속성마다 숨기기. 데이터베이스의 페이지에만 해당, 배치 바꾸기는 주로 컴퓨터에서 |
| [모바일](https://www.notion.com/help/workspaces-on-mobile) | 홈 · 검색 · 받은 편지함 · 새 페이지가 늘 아래 막대에. 키보드 위의 +가 「/」를 대신 |

## 안드로이드
| 자료 | 본 것 |
| --- | --- |
| [배치와 이동](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns) | 아래 막대(목적지 셋에서 다섯)와 서랍이 모두 으뜸 방식. 서랍은 더 담지만 위까지 손을 뻗어야 해 덜 좋음. 큰 화면은 레일 |
| [배치의 바탕](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics) | 자주 쓰는 것은 손이 닿는 곳에. 한 화면에 동작을 너무 많이 두지 않음. 키보드가 떠도 입력란이 보임 |
| [표준 배치](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts) | 넓은 폭은 본문 70 : 보조 30. 폭이 바뀌어도 상태를 지킴 |
| [접근성](https://developer.android.com/design/ui/mobile/guides/foundations/accessibility) | 누르는 자리 48dp, 글자 12sp 이상. 손짓에만 기대지 말고 보이는 길도 |
| [적응형 품질 2단계](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality/tier-2) | 되돌리기 · 다시 실행 단축키(앞선 조사에서 읽음) |
| [설정](https://developer.android.com/design/ui/mobile/guides/patterns/settings) | 적게. 자주 하는 일은 그 기능 옆에 |

## 애플 HIG
| 자료 | 본 것 |
| --- | --- |
| [원칙](https://developer.apple.com/design/human-interface-guidelines/design-principles) | 스스로 정하게, 잘못을 쉽게 되돌리게, 어느 크기에서나 있던 자리에, 단순하게 |
| [배치](https://developer.apple.com/design/human-interface-guidelines/layout) | 중요한 것이 위와 앞. 나머지는 필요할 때 드러냄 |
| [사이드바](https://developer.apple.com/design/human-interface-guidelines/sidebars) | 숨길 수 있게. 처음부터 숨기지는 않음. 담을 것을 사람이 고르게 |
| [도구 막대](https://developer.apple.com/design/human-interface-guidelines/toolbars) | 골라서 담음. 묶음은 셋쯤까지. 덜 쓰는 것은 더 보기로 |
| [검색](https://developer.apple.com/design/human-interface-guidelines/searching) | 찾는 자리는 하나로. 찾는 범위를 보임. 기록을 보이면 지울 수 있게 |
| [메뉴](https://developer.apple.com/design/human-interface-guidelines/menus) · [꾹 누르는 메뉴](https://developer.apple.com/design/human-interface-guidelines/context-menus) | 메뉴는 못 쓰는 줄을 흐리게, 꾹 누르는 메뉴는 숨김. 꾹 눌러서 하는 일은 화면에서도 할 수 있게 |
| [되돌리기](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo) | 여러 번 되돌리게. 무엇을 되돌리는지 이름으로. 결과를 보임 |
| [입력](https://developer.apple.com/design/human-interface-guidelines/entering-data) · [모달](https://developer.apple.com/design/human-interface-guidelines/modality) | 알 수 있는 것은 묻지 않고 채움. 창은 뚜렷한 까닭이 있을 때만 |
| [피드백](https://developer.apple.com/design/human-interface-guidelines/feedback) · [움직임](https://developer.apple.com/design/human-interface-guidelines/motion) | 사람이 뜻하고 지운 것에는 경고하지 않음. 자주 하는 일에는 움직임을 얹지 않음 |

## 확인하지 못한 것
- 노션은 「가리킬 때만 보인다」를 원칙으로 적어 두지 않았다. 도움말에 있는 동작이다.
- 한 줄의 글자 수, 애플의 가장 작은 누르는 자리: 읽은 글에 숫자가 없었다.
- 애플 배치 · 도구 막대 · 메뉴 · 글자 페이지의 뒷부분은 간추린 것으로 읽었다.
- 머티리얼 3 사이트는 읽히지 않아, 구글 쪽은 developer.android.com만 썼다.
- 폴더블을 다룬 애플의 말은 없었다.
