# 앱 0.5.0.0 개선점 · 개편 조사 (2026-12-24)

사용자용 정리는 비공개 문서 「Civilight Pro 개선점 · 개편안 조사」에 있다. 여기에는 근거와 코드 자리를 남긴다. 그림은 [`design/stage-and-paper/`](../design/stage-and-paper/).

방법: 코드 읽기 + 에뮬레이터(폴드8의 접은 · 펼친 크기로 맞춤). 실기기 확인은 하지 않았다.

## 1. 글 · 데이터 유실

| 경우 | 코드 자리 | 확인 |
| --- | --- | --- |
| 대사 수정 중 접고 펴면 고친 글이 사라짐 | `Root.kt:364`(내용을 두 자리에서 부름) | 재현 |
| 앱 종료 뒤 입력란 초안이 사라짐 | `ComposerState.kt:12` | 재현 |
| 앱 종료 뒤 홈에서 다시 시작 | `Root.kt:197` | 재현 |
| 수정 중 뒤로 가기 · 다른 대사 수정 때 고친 글을 버림 | `ComposerState.kt:83,105` | 코드 |
| 저장 실패가 「저장됨」으로 덮임 | `ProjectStore.kt:104` | 코드 |
| 웹 연결 중 공유받은 글 · 새 메모가 사라짐 | `ShareToNote.kt:42`, `Notes.kt:194` | 코드 |
| 못 읽은 줄 · 문서를 건너뛰고 다음 저장이 덮음 | `ProjectFolder.kt:32,59,79` | 코드 |
| 설정 파일이 깨지면 가린 작품이 드러남 | `Settings.kt:25` | 코드 |
| 이미지 블록 「유형 변경」이 그림을 지움 | `EditorChrome.kt:94` | 코드 |
| 밖에서 연 파일을 두 번 가져옴 | `MainActivity.kt:44` | 코드 |

고치는 방향: 화면 내용을 `movableContentOf`로 한 번만 두기, 초안과 마지막 자리를 저장하기, 실패 상태를 남기고 다시 저장하기, 못 읽은 원본을 따로 두기. 「코드」로 적은 것은 고치기 전에 재현부터 한다.

## 2. 누름 수(지금)

화자 바꾸기 2 · 이미 쓴 대사의 화자 바꾸기 5 · 이어 쓰기 접힘 2 / 펼침 1 · 작품 안에서 메모 5 · 에디터에서 새 장 3 / 2 · 12장을 3장 자리로 18.

## 3. 펼친 화면
- 늘 보이는 패널 280dp 때문에 내용 폭이 약 652dp로 줄어, 840dp · 700dp를 기준으로 켜지는 두 칸 배치(에디터 장 목록, 노드 오른쪽 칸)가 켜지지 않는다(폭은 420dpi 가정).
- 밝은 테마에서 검은 패널 위 상태 막대 글자가 검은색이라 보이지 않는다.
- 개요에서 새 문서 버튼이 목록을 가리고, 작품 이름이 세 번, 검색칸이 두 번 나온다.
- 보드의 선이 다른 카드 뒤로 지나간다.

## 4. 참고안

모두 2026-12-24에 열어 확인했다. 글 · 화면을 옮기지 않고 방법만 참고했다. 각 페이지의 권리는 원저작자에게 있고, 채용한 코드는 없다.

| 참고 | 무엇을 따랐나 |
| --- | --- |
| [안드로이드 표준 배치](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts) | 넓은 폭 본문 70 : 보조 30, 중간 폭 50:50 |
| [창 크기 등급](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes) | 600dp · 840dp 경계 |
| [자동 백업](https://developer.android.com/identity/data/autobackup) | 앱마다 25MB, 넘으면 클라우드 백업 멈춤 |
| [Compose 접근성 기본값](https://developer.android.com/develop/ui/compose/accessibility/api-defaults) | 누르는 자리 48dp |
| [화면 사이 공유 요소](https://developer.android.com/develop/ui/compose/animation/shared-elements/navigation) | 표지 · 얼굴이 이어지는 전환 |
| [Google 표현형 디자인 연구](https://design.google/library/expressive-material-design-google-research) | 핵심 요소를 최대 4배 빨리 찾음(Google 자체 수치). 익숙한 방식을 깨면 사용성이 떨어짐 |
| [NN/G 심미–사용성 효과](https://www.nngroup.com/articles/aesthetic-usability-effect/) | 아름다움은 작은 불편만 덮음 |
| [Final Draft SmartType](https://www.finaldraft.com/blog/using-final-draft-smarttype-maximizing-efficiency-and-consistency-in-your-final-draft-workflow) · [Slugline](https://sluglineapp.squarespace.com/how-to) | 두 사람 대화의 다음 화자 추천 |
| [Scrivener](https://www.literatureandlatte.com/scrivener/features) · [iOS 글자 수](https://www.literatureandlatte.com/blog/word-character-counts-in-scrivener-for-ios) | 되돌림 지점, 글자 수 자리 |
| [Notion 휴지통](https://www.notion.com/help/duplicate-delete-and-restore-content) | 30일 보관 |
| [Obsidian 역링크](https://obsidian.md/help/plugins/backlinks) | 「나온 장면」 |
| [iA Writer](https://ia.net/writer) | 집중해서 쓰기 |

[Kanka 연결](https://docs.kanka.io/en/latest/features/connections.html)도 열었으나 양쪽 이름을 다루는 방법은 그 페이지에 없어 근거로 쓰지 않았다.
