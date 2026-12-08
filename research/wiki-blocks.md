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

## 2. 고르지 않은 것

- 마크다운 원문 편집(Obsidian 원문 모드): 작가가 기호를 외워야 한다 → 읽는 모양 그대로 편집.
- 표 · 인용 · 목록 블록: 범위 밖(기능 늘리지 않기). 사용자가 원하면 `notes/improvement-notes.md`.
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
| https://www.notion.com/releases/2021-07-14 | Notion | 모바일 서식 막대 다시 만듦(시안 14), 검색 요약만 |
