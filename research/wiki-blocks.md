# 위키 문서 입력 2안 — 참고안

2026-12-08. 사용자(시안 14를 보고): 「원래 긴 캡슐이 있었지 않나?」, 「새 문서 팝업 모양이 왜 두 종류지?」, 「국가/세력/장소/인물 위계가 반영 안 된 모양」, 「각주는 자동으로 툴바가 키보드 위에 붙어서 나타나는 형태로」, 「이미지나 노드 같은 것들을 중간에 첨부(임베드)하는 게 사실상 불가능하게 설계」, 「본문과 섹션 제목은 하나의 섹션으로 묶여 있는 건가?」 → 「임베드까지 전부」.

→ 시안 15 「위키 문서 입력 2안」(`design/features/gen/wikiblocks.py`). 앱은 아직 고치지 않음(시안 → 확인 → 반영).

## 1. 시안이 따른 참고안

| 시안 15의 결정 | 따른 참고안 | 비고 |
| --- | --- | --- |
| 새 문서 종류 = 긴 캡슐 하나(확정 시안 `gen/flow.py add_sheet`의 6칸), 7번째 「그 밖 ▾」은 사용자 분류용 | 세그먼트 버튼 권장 칸 수: Flutter `SegmentedButton` 문서 2–5개 권장, eBay 2–4개(4개 넘기지 말 것), Telerik 2–5개, Apple HIG 아이폰 약 5개 | 6칸은 권장보다 많다 → 「확인해 주실 것」로 남김. 줄이면 「장」을 캡슐에서 빼는 안이 있음 |
| 글쇠판 위 도구 막대(블록 · 링크 · 각주 · 바꾸기 · 내리기) | Notion 모바일(제3자 안내서): 글쇠판 위 막대에 블록 더하기(+) · 「바꾸기(Turn into)」 · 글쇠판 내리기. Obsidian 모바일 1.16.0 변경 기록(시안 14에서 확인): 글쇠판 자리를 떠나지 않고 서식 · 링크 · 각주. 위키백과 안드로이드 편집 막대 보고 | Notion 내용은 공식 도움말이 아닌 제3자 글 — 지금 모습과 다를 수 있음 |
| 막대를 글쇠판에 붙이는 구현 | Android Compose 문서 「키보드 IME 애니메이션」 · 「인셋 UI」: `imePadding()`, `WindowInsets.ime`, `windowInsetsBottomHeight(WindowInsets.ime)` | 구현 메모. 막대에 `imePadding()`을 주는 방식은 검색 요약을 바탕으로 짠 것이라 앱에서 시험 필요 |
| 블록 본문(문단 · 섹션 제목 · 소제목 · 이미지 · 노드) | Notion의 블록 단위 편집(블록 넣기 · 바꾸기), 나무위키 문단 문법(`== ==` 단계 ↔ 목차, 시안 14) | 섹션 = 제목 블록 + 다음 같은 단계 제목 전까지 — 묶음 상자를 따로 두지 않는다 |
| 섹션 제목을 들면 아래 블록이 함께 옮겨짐 | 아웃라이너에서 항목을 옮기면 아래 항목이 함께 따라가는 방식(일반적 관례 — Obsidian Outliner 토론 #438은 제목만 봄), Notion 모바일 블록 손잡이(GitHub 기능 요청 글에서 본 설명, 검색 요약) | 길게 눌러 들기: 모바일 끌기 관례(Obsidian 플러그인 설명에서도 확인) |
| 노드 임베드 = 지도를 그대로 보여 주는 창, 카드 글자도 보임 | Obsidian `![[캔버스]]` 임베드: 도형은 보이지만 카드 안 글자는 숨겨짐 → 포럼에서 오래된 불만 | 그래서 시안은 노드 이름을 다 보이게, 「노드 화면에서 열기」로 이어지게 함 |
| 링크를 문서 id로 저장(이름 바꿔도 안 끊김) | Notion `[[` 링크는 이름을 바꾸면 따라감(시안 14 · 블로그 사본), Obsidian 이름 바꾸기 링크 갱신 실패 보고 | 시안 14 걸리는 곳 E · J |

## 2. 이어서 더한 것 (같은 날 사용자)

1. 「굵게, 취소선, 기울기, 스포일러 처리 같은 것도 있어야 되는 거 아닌가? 인용/콜아웃 블록이나 그런 것도」 → 시안 15의 4부.
2. 「블록을 밀어서 지우는 건 … 모서리가 둥글어서 옆으로 밀려나서 나타나는 인터페이스가 썩 좋아 보이진 않아. 차라리 꾹 눌러서 수정이나 지우기」 → 5부, 원고 블록(시안 12 3부)도 같게.
3. 「편집 모드에서는 블록을 터치하면 바로 수정(이미지 · 블록 유형 변경은 제외, 텍스트만), 보기 모드(페이지 상단 잠금 표시)면 꾹 눌러서만 편집」 → 2부 · 5부, 연필 대신 자물쇠.
4. 「가리기/가리기 해제에도 삭제와 마찬가지로 확인 매커니즘」 → 시안 13의 3부.

| 결정 | 따른 참고안 | 비고 |
| --- | --- | --- |
| 서식은 글자를 고르면 뜨는 선택 메뉴에(잘라내기 · 복사 · 붙여넣기 앞) — 사용자 제안 | 카카오톡 v26.9.0(2026-10-21 카카오 발표): 입력창에서 글을 고르면 굵게 · 기울임 · 취소선 · 목록. 블로그 정리로는 선택 메뉴의 화살표로 넘기면 나옴. 안드로이드 Compose는 선택 메뉴에 항목을 더하는 길이 있음(`LocalTextContextMenuToolbarProvider` · 옛 `LocalTextToolbar`) — 바텀 시트 안 입력칸에서는 안 됐다는 보고(Reddit) | 처음 안(글쇠판 위 막대가 서식 막대로 바뀜, Notion 방식)은 버림. 앱에 넣을 때 Compose 버전에서 메뉴 항목 순서 · 넘침을 시험 |
| 서식 넷 = 굵게 · 기울임 · 취소선 · 스포일러, 밑줄 없음 | 나무위키 문법: 굵게 `'''` · 기울임 `''` · 취소선 `~~`/`--`. 밑줄은 이 앱에서 링크 표시라 헷갈림 | 글자 색 · 형광은 범위 밖 |
| 스포일러 `||글||`, 읽기에서 먹 막대 · 눌러 보기 | Discord 도움말: `||글||`로 가리고 누르면 보임, 모바일도 같은 표기 | Obsidian은 플러그인(inline spoilers)으로만 |
| 콜아웃 = 종류 셋 + 접어 두기 | Obsidian 콜아웃: 종류 표식(`[!note]` 등, 종류마다 색 · 아이콘), `+`/`-`로 접기. Notion 콜아웃: 팁 · 주의 상자 | 종류를 열두 개에서 셋(메모 · 주의 · 미정)으로 줄임, 색은 선과 아이콘에만 |
| 인용 = 왼쪽 선 + 출처 한 줄 | Notion 인용 블록, 마크다운 `>` | |
| 밀기 빼고 꾹 누르기 | NN/g 「Contextual Swipe」: 밀기 동작은 잘 안 보이고 실수로 지우기 쉬움. 꾹 누르기 메뉴를 대안으로 드는 것은 LogRocket 글 · 접근성 컨설턴트 글(검색 요약) | 사용자 지적과 같은 방향 |
| 꾹 = 메뉴, 누른 채 움직이면 끌기 | Material(옛 m1/m2) 몸짓 안내: 꾹 눌러 들어 끌기로 순서 바꾸기. 안드로이드 런처의 아이콘 꾹 → 바로가기 메뉴, 움직이면 옮기기(흔한 방식, 공식 문서로는 확인 못 함) | 옛 Material 안내는 「꾹을 메뉴에 쓰지 말라」고도 함 → 두 동작을 한 몸짓에 겹친 것은 확인 대기 |
| 연필(편집 모드) 대신 자물쇠(보기 모드) | Notion 「Lock page」: 켜면 실수로 고치지 않게 읽기 전용, 같은 메뉴로 끔. 모바일 페이지 메뉴에도 있음(도움말 검색 요약) | Notion은 ••• 메뉴 안, 이 시안은 위 막대에 바로 |
| 가리기 · 풀기 확인 창, 버튼은 먹 | 지우기 확인(시안 12 · 15)과 같은 모양. 되돌릴 수 있는 일이라 빨강은 지우기에만 | |

## 2-1. 커서 자리 (같은 날 사용자)

「입력 커서의 높이와 키보드의 높이가 알맞게 조정되어야 하는데, 예전에 글쇠를 칠 때마다 입력 커서 · 팝업의 위치가 멋대로 위아래로 움직이는 현상까지」 → 시안 15 2-1부.

| 확인한 것 | 출처 | 시안 규칙 |
| --- | --- | --- |
| Android 15(API 35)부터 화면 끝까지 그리기(edge-to-edge)가 기본, 그래도 `adjustResize`로 IME 인셋을 받아 패딩을 준다 | Android 개발자 문서 「Set up edge-to-edge」 | 인셋은 한 곳에서만 |
| `WindowInsetsAnimationCompat`로 글쇠판이 올라오는 움직임에 맞춰 앱을 같이 움직일 수 있다(Android 11+) | Android 개발자 문서 「Control and animate the software keyboard」 | 글쇠판이 다 올라온 뒤 한 번만 커서 자리를 맞춤 |
| `imePadding`을 트리 위쪽에 두면 앱 전체가 밀려 올라간다, `bringIntoView`는 글쇠판 애니메이션 중에 부르면 어긋나고 스크롤 부모가 여럿이면 문제 | Kotlin Slack 스레드들(개발자 경험담, 검색 요약) | 움직이는 것은 문서 하나, 애니메이션이 끝난 뒤 |
| 커서가 글쇠마다 흔들리는 원인을 다룬 공식 문서는 **찾지 못함** | — | 원인 추정(조합 중 글자 바뀜마다 스크롤 · 팝업 높이 변화)에 맞춘 규칙. 앱에서 화면 녹화로 확인 |

## 3. 고르지 않은 것

- 마크다운 원문 편집(Obsidian 원문 모드): 작가가 기호를 외워야 한다 → 읽는 모양 그대로 편집.
- 표 · 목록 블록, 글자 색 · 형광 · 밑줄: 범위 밖. 사용자가 원하면 `notes/improvement-notes.md`.
- 왼쪽으로 밀기(수정 · 지우기): 사용자가 뺌.
- 노드 복사본(그림으로 굳히기): 노드가 바뀌면 문서와 어긋난다 → 창으로.

## 출처

| 출처 | 발행 | 비고 |
| --- | --- | --- |
| https://api.flutter.dev/flutter/material/SegmentedButton-class.html | Google(Flutter) | 검색 요약만, BSD-3 문서 |
| https://playbook.ebay.com/design-system/components/segmented-button | eBay | 검색 요약만, 인용만 |
| https://www.telerik.com/design-system/docs/components/segmentedcontrol/usage | Progress Telerik | 검색 요약만, 인용만 |
| https://developer.apple.com/design/human-interface-guidelines/segmented-controls | Apple | 검색 요약만(검색 결과는 developer-mdn 사본 주소), 인용만 |
| https://www.sap.com/design-system/fiori-design-ios/v26-4/components/segmented-control/usage | SAP | 검색 요약만, 인용만 |
| https://getinflow.io/post/notion-for-overwhelmed-beginners-mobile-phone-advice | Inflow(제3자) | Notion 모바일 글쇠판 위 막대 · + · 바꾸기 · 글쇠판 내리기, 검색 요약만 |
| https://subscription-non-live.prod.packtpub.com/book/business-and-other/9781803232089/2/ch02lvl1sec06/using-notion-on-multiple-devices | Packt(책) | 블록을 눌러 막대 열기, 검색 요약만 |
| https://developer.android.com/develop/ui/compose/system/keyboard-animations | Google | 검색 요약만, 문서 CC BY 4.0 · 코드 Apache 2.0 |
| https://developer.android.com/develop/ui/compose/system/insets-ui | Google | 검색 요약만, 문서 CC BY 4.0 · 코드 Apache 2.0 |
| https://obsidian.md/help/plugins/canvas | Obsidian | 캔버스 임베드 글자 숨김, 검색 요약만, 인용만 |
| https://obsidian.md/help/embeds | Obsidian | `![[ ]]` 임베드, 검색 요약만, 인용만 |
| https://forum.obsidian.md/t/show-a-complete-preview-of-the-canvas-including-text-when-a-canvas-is-embedded-in-a-note/51614 | Obsidian 포럼 | 사용자 요청, 검색 요약만 |
| https://www.github.com/vslinko/obsidian-outliner/discussions/438 | GitHub 토론 | 검색 결과 제목만 — 본문 확인 안 함 |
| https://developer.android.com/develop/ui/compose/system/setup-e2e | Google | 검색 요약만, 문서 CC BY 4.0 · 코드 Apache 2.0 |
| https://developer.android.com/develop/ui/views/layout/sw-keyboard | Google | 검색 요약만, 문서 CC BY 4.0 · 코드 Apache 2.0 |
| https://slack-chats.kotlinlang.org/t/24789200/how-do-i-fix-a-textfield-above-the-ime-during-its-opening-an | Kotlin Slack(사용자 대화) | 검색 요약만 |
| https://slack-chats.kotlinlang.org/t/10274420/i-m-a-little-confused-on-how-the-modifier-imepadding-is-supp | Kotlin Slack(사용자 대화) | 검색 요약만 |
| https://www.kakaocorp.com/page/detail/12174 | 카카오 | 입력창 글자 서식, 검색 요약만, 인용만 |
| https://funissu.com/kakaotalk-bold-text/ | 블로그 | 카카오톡 서식 메뉴 쓰는 법, 검색 요약만 |
| https://developer.android.com/reference/kotlin/androidx/compose/foundation/text/contextmenu/provider/package-summary | Google | 선택 메뉴 제공자, 검색 요약만, Apache 2.0 |
| https://obsidian.md/help/callouts | Obsidian | 콜아웃 종류 · 접기, 검색 요약만, 인용만 |
| https://support.discord.com/hc/en-us/articles/360022320632 | Discord | 스포일러 `||`, 검색 요약만, 인용만 |
| https://classroom-physicists.physics.mcgill.ca/documentation/notes/quick-guide-to-using-notion/styles-customization | McGill(제3자 안내서) | Notion 모바일 글자 골라 서식, 검색 요약만 |
| https://www.notion.com/help/customize-and-style-your-content | Notion | 콜아웃 · 인용 블록, 검색 요약만 |
| https://www.notion.com/help/workspaces-on-mobile | Notion | 모바일 페이지 메뉴의 Lock page, 검색 요약만 |
| https://www.notion.com/help/lock-pages-and-databases | Notion | 잠그면 읽기 전용, 검색 요약만 |
| https://namu.moe/w/나무위키:문법%20도움말 | 나무위키 미러 | 굵게 · 기울임 · 취소선 문법, 검색 요약만, CC BY-NC-SA 2.0 KR |
| https://www.nngroup.com/articles/contextual-swipe/ | Nielsen Norman Group | 밀기 동작의 문제, 검색 요약만, 인용만 |
| https://m2.material.io/design/interaction/gestures | Google(Material 2) | 꾹 눌러 끌어 순서 바꾸기, 검색 요약만 |
| https://www.notion.com/releases/2021-07-14 | Notion | 모바일 서식 막대 다시 만듦(시안 14), 검색 요약만 |
