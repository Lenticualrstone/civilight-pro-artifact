# 실용적인 사용성 조사 (2026-12-31)

[`notes/usability-plan.md`](../notes/usability-plan.md)의 근거. 앱 1.0.1.0의 코드를 읽고 센 것과, 바깥 자료에서 가져온 것을 나누어 적는다.

방법: 코드 읽기만. 기기와 에뮬레이터에서 눌러 보지 않았다. 앞의 [`app-improvement-audit.md`](app-improvement-audit.md)는 0.5.0.0의 것이라 숫자를 옮기지 않고 다시 세었다.

## 1. 글이 앉는 폭 (계산)

폴드8의 크기는 앞선 시안과 같이 접은 화면 475 × 751, 펼친 화면 932 × 704dp로 가정(배율 420). 시스템 막대와 화면 구멍은 빼지 않았다.

| 화면 | 셈 | 본문 폭 | 17sp 한 줄(전각) |
| --- | --- | --- | --- |
| 접은 화면, 위키 · 원고 | 475 − 24×2 | 427 | 약 25자 |
| 펼친 화면, 원고 | 932 − 264 − 48×2 | 572 | 약 33자 |
| **펼친 화면, 위키 페이지** | 572 − 속성 232 − 틈 32 | **308** | **약 18자** |
| **펼친 화면, 위키 목록 옆 칸** | 668 − 목록 300 − 32×2 | **304** | **약 18자** |
| 펼친 화면, 사이드 보기 | 240 − 8×2 − 8×2 | 208 | 약 12자 |

264 = 바깥 8 + 사이드바 240 + 틈 8 + 오른쪽 8. 자리: `Frame.kt:79-82,166,197`, `PageScreen.kt:100-103,311,319`, `WikiPanes.kt:40`, `Theme.kt:198`.

**펼치면 위키 본문이 접었을 때보다 28% 좁다.** 옆 칸을 켜는 기준(`SideFrom` 520)이 본문에 남는 폭을 보지 않기 때문이다.

바꾸었을 때(같은 가정):

| 화면 | 기준만 704로(사이드바 보임) | 기준 704 + 사이드바 접음 |
| --- | --- | --- |
| 위키 페이지 | 572(속성은 제목 아래) | 820 − 264 = 556(속성은 옆) |
| 위키 목록 옆 칸 | 304 그대로 | 616 − 64 = 552 |

사이드바만 접고 기준을 그대로 두면 옆 칸의 552가 520을 넘어 속성이 옆에 서고 본문이 288로 더 좁아진다. 기준은 혼자 올려도 되지만, 사이드바 접기는 기준과 함께 넣어야 한다.

## 2. 한 화면에 보이는 양 (계산)

| 자리 | 셈 | 결과 |
| --- | --- | --- |
| 펼친 사이드바의 줄 | (704 − 16 − 16) ÷ 48 | 많아야 14줄. 고정 8줄을 빼면 장과 종류는 6줄 |
| 접은 화면의 원고(키보드 없음) | 751 − 위 막대 64 − 입력 막대 116 | 571 |
| 접은 화면의 원고(키보드 300으로 가정) | 571 − 300 | 271. 화자가 바뀌는 한 줄 대사(82)로 세 줄 남짓 |

## 3. 누름 수 (접은 화면, 손가락, 글자 입력은 빼고 셈)

| 일 | 지금 | 근거 |
| --- | --- | --- |
| 쓴 줄 고치기 | 꾹 누름 → 편집 → 편집 완료 = 3 | `BlockItem.kt:117`: 짧은 누름은 「추가할 자리」만 거둔다. `BlockList.kt:192` |
| 쓴 대사의 화자 바꾸기 | 얼굴 → 인물 = 2, 이어진 대사는 3 | `BlockList.kt:194` |
| 쓰다가 인물 확인하고 돌아오기 | 뒤로 → 종류 → 페이지, 뒤로 → 뒤로 → 장 = 6 | 프로젝트 홈에서 들어온 경우. 장 화면에는 검색도 사이드바도 없음(`ChapterScreen.kt:244-268`, `Screens.kt:93-96`) |
| 이어서 새 장 | 제목 → 새 장 → 만들기 = 3 | 이름은 비워도 되는데 시트를 거침(`core/ui`의 `NewPage.kt:96`) |
| 다음 장 | 더 보기 → 다음 장 = 2 | `ChapterScreen.kt:258` |
| 위키 링크 따라가기 | 링크 → 이름 = 2 | 링크는 늘 사이드 보기로 열림(`PageScreen.kt:138`) |
| 문단을 소제목으로 | 전환 → 소제목 = 2 | `EditorBar.kt:85` |
| 자주 보는 페이지 열기 | ≡ → 종류 → 페이지 = 3 | 사이드바에 즐겨찾기가 없음(`SideBar.kt:110-159`) |

## 4. 없는 것 (코드에서 찾지 못함)
- 접은 화면의 장과 페이지: 검색으로 가는 길. 물리 키보드의 Ctrl+K만 있음(`Root.kt`)
- 사이드바: 즐겨찾기, 바로 만들기, 꾹 눌러 고치기, 접기(펼친 화면)
- 위키 종류 목록: 거르기. 정렬 둘(이름 · 최근 편집)뿐(`WikiOrder.kt:11`). 범위 문서는 「정렬과 필터는 메뉴 안에」라고 적고 있음
- 대사의 얼굴에서 그 인물의 페이지로 가는 길
- 다시 실행, 블록 여럿 고르기, 복제, 페이지 안에서 찾기
- 원고의 되돌리기 버튼. 위키와 관계도에는 있음

## 5. 따른 자료

모두 2026-12-31에 읽음. 글과 그림은 옮기지 않고 방법만 참고했다. 각 페이지의 권리는 원저작자에게 있고 채용한 코드는 없다.

| 자료 | 본 것 | 쓴 곳 |
| --- | --- | --- |
| [노션 · 사이드바](https://www.notion.com/help/navigate-with-the-sidebar) | 접고 펴기, 폭 조절, 즐겨찾기, 줄 위의 바로 만들기 | 1 · 4 |
| [노션 · 모바일](https://www.notion.com/help/workspaces-on-mobile) | 홈 · 검색 · 새 페이지가 늘 아래 막대에 | 3 |
| [노션 · 쓰기 기본](https://www.notion.com/help/writing-and-editing-basics) | 줄 머리의 `#` · `>` · `-`로 종류 바꾸기. 모바일은 「/」 대신 키보드 위의 + | 9 |
| [노션 · 단축키](https://www.notion.com/help/keyboard-shortcuts) | Ctrl+N 새 페이지, Ctrl+K 찾기, Ctrl+[ 뒤로 | 9 |
| [노션 · 검색](https://www.notion.com/help/search) | 열면 최근에 본 페이지가 먼저 | 3 |
| [노션 · 보기](https://www.notion.com/help/views-filters-and-sorts) | 옆에서 열어도 왼쪽은 계속 쓸 수 있음, 속성으로 거르기 | 8 · 10 |
| [Obsidian · 빠른 전환](https://obsidian.md/help/plugins/quick-switcher) | 빈 칸이면 최근 것, 없는 이름이면 바로 만들기 | 3 |
| [Final Draft SmartType](https://www.finaldraft.com/blog/using-final-draft-smarttype-maximizing-efficiency-and-consistency-in-your-final-draft-workflow) | 둘의 대화에서 다음 화자를 번갈아 내놓음 | 범위 밖 후보 |
| [안드로이드 표준 배치](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts) | 넓은 폭은 본문 70 : 보조 30 | 1 · 10 |
| [안드로이드 적응형 품질 2단계](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality/tier-2) | 되돌리기 · 다시 실행 단축키, 누르는 자리 48dp | 9, 하지 않을 것 |
| [안드로이드 단축키 도우미](https://developer.android.com/develop/ui/compose/touch-input/keyboard-input/keyboard-shortcuts-helper) | Meta+/로 앱의 단축키 보이기 | 9 |
| [NN/g 심미–사용성 효과](https://www.nngroup.com/articles/aesthetic-usability-effect/) | 아름다움은 작은 불편만 덮고 큰 불편은 덮지 못함 | 방향 |
| [NN/g 열 가지 원칙](https://www.nngroup.com/articles/ten-usability-heuristics/) | 외우지 말고 보고 고르게, 익숙한 사람의 지름길 | 방향 |

「쓴 곳」의 번호는 개선안의 번호.

## 6. 움직임과 응답 (세부)

[`notes/usability-details.md`](../notes/usability-details.md)의 근거. 1.0.1.0의 코드에서 읽은 값.

| 자리 | 값 | 근거 |
| --- | --- | --- |
| 메뉴 · 창 · 앞으로 가는 화면 | 나타남 80ms, 사라짐 50ms(화면은 뒤로 갈 때 0) | `Motion.kt`, `Screens.kt` |
| 시트 · 서랍 | 160 · 120ms | `Overlay.kt:445`, `Frame.kt:113` |
| 누름 | 50ms에 짙어짐, 떼면 80ms | `Press.kt:67` |
| 알림 | 4초, 되돌리기가 있으면 8초 | `Overlay.kt:834` |
| 새 화면이 누름을 버림 | 230ms | `Screens.kt` |
| 찾아온 줄 짚기 | 원고 1400 / 위키 900 / 홈 1000 + 400ms | `BlockList.kt`, `Pointing.kt:31`, `Arrival.kt:41` |
| 관계도 던진 뒤 | 스프링 110(감쇠 1) → 1% 안에 0.63초 | `ViewState.kt:174`, 셈: 6.64 ÷ √110 |

| 자료 | 본 것 | 쓴 곳 |
| --- | --- | --- |
| [NN/g 움직임의 길이](https://www.nngroup.com/articles/animation-duration/) | 단순한 응답은 0.1초쯤, 자주 볼수록 더 짧고 옅게, 나갈 때 더 짧게 | 그대로 둘 것, 다1 · 다2 |
| [NN/g 응답 시간의 세 한계](https://www.nngroup.com/articles/response-times-3-important-limits/) | 0.1초 안이면 바로 일어난 것으로 느낌 | 라1 |
| [안드로이드 누름 다루기](https://developer.android.com/develop/ui/compose/touch-input/user-interactions/handling-interactions) | 아주 짧은 누름은 표시가 깜빡이므로 잠깐 붙들어 두기 | 라1 |
| [안드로이드 진동 원칙](https://developer.android.com/develop/ui/views/haptics/haptics-principles) | 적을수록 좋음, 비슷한 일에는 같은 것을 | 그대로 둘 것 |
| [안드로이드 뒤로 가기 미리 보기](https://developer.android.com/design/ui/mobile/predictive-back) | 미는 동안 앞 화면을 미리 보임 | 따르지 않음(2026-12-27 결정) |

머티리얼의 움직임 값과 알림 지침은 페이지가 읽히지 않아 근거로 쓰지 않았다. 새 화면에서 키보드를 바로 띄울지는 안드로이드 문서가 권하지도 말리지도 않는다. 가1 · 가2는 우리의 판단이다. 읽은 노션 도움말에는 움직임이나 커서에 대한 말이 없어, 이 절에는 노션을 근거로 쓴 것이 없다.

## 확인하지 못한 것
- 폴드8의 실제 dp와 키보드 높이. 위의 셈은 모두 가정값에서 나온다
- 노션 앱의 줄 높이와 여백(공개되지 않음). 노션의 누름 수도 재지 않았으므로 견주지 않는다
- 노션 사이드 보기 안에서 고칠 수 있는지(도움말에 적혀 있지 않음)
- 노션 모바일에서 줄 머리 기호가 되는지(도움말에 적혀 있지 않음)
