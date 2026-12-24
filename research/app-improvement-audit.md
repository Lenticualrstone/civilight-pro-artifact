# 앱 0.5.0.0 개선점 · 개편 조사 (2026-12-24)

사용자용 정리는 비공개 문서 「Civilight Pro 개선점 · 개편안 조사」에 있다. 여기에는 근거와 코드 자리를 남긴다. 시안은 [`design/plain/`](../design/plain/).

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
| [노션 옆 보기](https://www.notion.com/help/views-filters-and-sorts) | 문서를 오른쪽에 띄우고 왼쪽은 계속 씀 |
| [노션 옆 목록](https://www.notion.com/help/navigate-with-the-sidebar) | 접고 펴는 묶음, 안에 든 문서 펼치기 |
| [Google 표현형 디자인 연구](https://design.google/library/expressive-material-design-google-research) | 핵심 요소를 최대 4배 빨리 찾음(Google 자체 수치). 익숙한 방식을 깨면 사용성이 떨어짐 |
| [NN/G 심미–사용성 효과](https://www.nngroup.com/articles/aesthetic-usability-effect/) | 아름다움은 작은 불편만 덮음 |
| [Final Draft SmartType](https://www.finaldraft.com/blog/using-final-draft-smarttype-maximizing-efficiency-and-consistency-in-your-final-draft-workflow) · [Slugline](https://sluglineapp.squarespace.com/how-to) | 두 사람 대화의 다음 화자 추천 |
| [Scrivener](https://www.literatureandlatte.com/scrivener/features) · [iOS 글자 수](https://www.literatureandlatte.com/blog/word-character-counts-in-scrivener-for-ios) | 되돌림 지점, 글자 수 자리 |
| [Notion 휴지통](https://www.notion.com/help/duplicate-delete-and-restore-content) | 30일 보관 |
| [Obsidian 역링크](https://obsidian.md/help/plugins/backlinks) | 「나온 장면」 |
| [iA Writer](https://ia.net/writer) | 집중해서 쓰기 |

[Kanka 연결](https://docs.kanka.io/en/latest/features/connections.html)도 열었으나 양쪽 이름을 다루는 방법은 그 페이지에 없어 근거로 쓰지 않았다.

## 5. 나머지 발견 목록

따로 적지 않은 것은 코드로 확인했다. 고치기 전에 재현한다.

### 원고
- 읽기 전용 작품을 보관하거나 이름을 바꾸면 성공한 것처럼 보이지만 저장되지 않음 (`Library.kt:189`)
- 블록 파일이 비면 안내 없이 쓰기가 막힘 (`Editor.kt:165`)
- 종류를 바꾸면 화자를 잃음
- 고칠 블록이 글쇠판에 가려질 수 있음
- 이미 쓴 대사의 화자를 바꾸는 길이 다섯 번 (`Pickers.kt:67`)
- 장 순서는 한 칸씩만 옮기고, 다음 장으로 바로 가는 길이 없음
- 지침에 그림을 붙이는 기능이 범위 문서에는 있으나 없음
- Ctrl+Enter 같은 키보드 단축키가 없음
- 맨 위로 가기가 없음

### 위키
- 그림 설명 등에 링크를 넣으면 `[[page:…]]` 원문이 그대로 보임 (`Blocks.kt:329`)
- 접기나 자물쇠만 눌러도 「최근 고친」 순서가 바뀜
- 블록을 나누거나 합칠 수 없음
- 편집이 풀린 문서에서 관계 이름과 각주가 눌리지 않음
- 접은 화면에서 기본 정보 표를 눌러도 반응이 없음
- 블록을 끌 때 화면이 저절로 넘어가지 않음
- 각주 번호가 글의 순서와 어긋날 수 있음
- 물리 키보드를 쓰면 편집 막대가 나오지 않을 수 있음(확인 필요)
- 긴 문서에서 글자마다 전체를 다시 해석함 (`PageDetailScreen.kt:469`)
- 쓰지 않는 그림 파일이 남음
- 위키 목록의 찾기가 링크로 된 글자를 찾지 못함 (`WikiLogic.kt:37`)
- 넓은 화면에서 이름이 세 번 나오고, 관계 편집이 무거운 입력칸 모양임 (화면에서 확인)

### 보드
- 화면을 나갔다 오면 보던 자리와 배율을 잃음
- 흩어진 카드를 다시 정렬할 수 없음
- 먼저 고른 카드만 끌 수 있음
- 목록에서 고른 문서의 카드 자리로 갈 수 없음
- 관계의 방향을 뒤집을 수 없음
- 관계 하나를 더하는 데 네 번 누름

### 홈 · 서재 · 메모
- 공유받기가 쓰던 화면을 닫음 (`ShareToNote.kt:42`)
- 최근 작품만 서재에 ⋮ 메뉴가 없음
- 빈 홈의 안내가 화면에 없는 별을 가리킴
- 이어 쓰기 카드의 글이 잠깐 번쩍이며 바뀜
- 작품 패널에 메모로 가는 길이 없음
- 메모 찾기가 제목과 둘째 줄만 봄
- 메모를 내보낼 수 없음
- 시작 화면이 약 2초

### 펼친 화면
- 늘 보이는 패널이 280dp를 차지해, 840dp부터 켜지는 장 목록과 700dp부터 켜지는 보드 오른쪽 칸이 폴드8에서 켜지지 않음
- 넓은 연표에서 새 사건을 만들면 두 칸 보기를 떠남
- 패널의 최근 문서 목록이 아래에서 잘림 (화면에서 확인)
- 원고가 아래로 몰려 위 절반이 빔 (화면에서 확인)

### 파일 · 가져오기
- 작품 정보 파일이 깨지면 작품이 목록에서 사라짐 (`ProjectRepository.kt:56`)
- 가져온 파일이 온전한지 검사하지 않음 (`CvltArchive.kt:131`)
- 읽기 전용 표시가 풀리지 않고, 내보내면 사라짐
- 저장 직후 전원이 꺼질 때를 막는 처리가 없음
- 앱을 지울 때 자료를 남길지 묻지 않음

### 설정 · 웹 · 접근성 · 품질
- 웹 연결을 도중에 취소할 수 없고, 오류가 개발자용 말로 나옴
- 홈 배치 설정이 「화면 효과」 맨 아래에 있음
- 템플릿 파일을 불러오는 화면이 없음
- 불러온 테마의 글자 대비를 검사하지 않음
- 라이선스 목록에 WebRTC, OkHttp, QR 스캐너가 빠짐
- 「동작 줄이기」를 앱을 켤 때 한 번만 읽음
- 화면 시험과 자동 빌드 시험이 없음
- 앱 아이콘 바로 가기, 위젯, 여러 장 한꺼번에 공유가 없음(넣을지는 범위 결정이 필요함)
