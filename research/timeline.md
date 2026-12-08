# 사건(역사) 분류 + 연표 — 참고안

2026-12-08. 사용자: 「역사/사건 카테고리를 세부적으로 만들어두진 않았던 것 같네?」 → 「연표까지 조사」.

목적: 사건 분류와 연표를 앱에 넣을지, 넣는다면 얼마나 작게 넣을지 정하기 전에 공개 자료를 모은다. 설계 제안은 하지 않고 최소안 후보와 열린 질문까지만 쓴다. 앱은 고치지 않는다.

지금 앱의 전제(`docs/00-scope.md`): 기본 분류는 인물 · 국가 · 세력 · 장소 · 용어. 사건 · 종족 같은 분류는 사용자가 「분류 추가」로 만든다(이름 · 아이콘만 있는 데이터). 분류별 칸 묶음(페이지 템플릿)은 데이터 파일 플러그인으로 넣기로 했지만 아직 없다.

표기: **[본문]** = 문서 본문을 직접 열어 읽음. **[요약]** = 검색 결과 요약만 봄. **[못 엶]** = 403 · 404 · 시간 초과 등으로 열지 못함. 출처 표에도 같은 표시를 단다.

## 1. 참고안

| 참고안 | 요점 | 우리 앱에 주는 뜻 |
| --- | --- | --- |
| **Kanka** — Timelines · Calendars · Events | 연표 = 시대(era) → 그 안의 요소(element) 두 단계 [본문]. 요소 칸: 이름 또는 연결 문서(둘 중 하나는 필수), 본문, **날짜는 45자까지의 자유 글**, 색, 아이콘, 순서(position), 접힘 여부, 공개 범위, 「연결 문서의 본문을 대신 보이기」, 「연결 사건의 달력 날짜를 대신 보이기」 [본문 · API 문서]. 연표는 큰 사건을 보는 곳이고 날짜 단위 추적은 달력이 맡는다 [본문]. 달력은 사건과 따로 있고 「알림(reminder)」으로 이어 붙인다. 알림 하나는 최대 두 달까지만 이어서 보인다(전쟁 같은 긴 일은 주요 날짜마다 따로) [본문]. 시대 칸(이름 · 약칭 · 시작/끝 연도 · 순서)은 [요약]. 연결된 문서에 「이 문서가 나오는 연표」 하위 페이지가 생긴다 [요약, 2020 릴리스 글] | 가장 단순한 길의 근거: **날짜를 정렬용이 아니라 보이는 글로만 두고, 순서는 손으로 정한다.** 사건 문서와 연표 줄을 분리하되 줄이 문서를 가리킬 수 있게 한 구조도 참고할 만함. 달력까지 붙이면 「연표 + 달력 + 알림」 세 겹이 된다 |
| **World Anvil** — Timelines · Chronicles | 새 연표는 **목록 모드**(가까운 사건)와 **시간 비례 모드**(시간 = 거리, 여러 레인)를 같은 연표에서 바꿔 본다. 긴 연표에는 미니맵 · 빠른 이동 화살표 [본문, 블로그]. 사건 칸: 시작 · 끝 날짜, 중요도(「중요하지 않음」~「시대를 바꿈」, 단계마다 핀 모양이 다름), 종류(아이콘), 짧은 설명(연표에 보임) + 긴 설명, 인물 · 단체 등 연결, 「대신 보일 날짜」(정확한 날짜를 숨김 — 공식 문서 표기는 display date, 사용자 글은 Display Name으로 엇갈림) [요약]. **장소 칸은 확인 못 함.** 주 연표 아래 「병렬 연표」, 병렬 연표에 시대 오프셋을 줬을 때 연도가 어긋나 보인다는 사용자 보고 [요약]. Chronicles = 연표 + 지도, 사건을 고르면 지도가 그 자리로 이동 [요약]. 모바일 모양은 **확인 못 함**(모바일에서 쓰기 불편하다는 사용자 글만 [요약]) | 목록 ↔ 시간 비례 전환은 큰 화면용. 「대신 보일 날짜」는 정확한 날짜를 모르는 작가에게 유용한 장치. 중요도 · 병렬 연표 · 지도 연동은 기능이 늘어나는 쪽 |
| **Campfire** — Timeline · Calendar 모듈 | 사건 카드 + 편집기(노트 · 역사 · 「속성」 칸), 끌어 놓기, 흐름도처럼 잇기. 간트 보기(색 구간), 자유 캔버스, 줄(row)과 구분선 — 막(act)별로 또는 인물마다 한 줄 [본문, 제품 소개]. 사용자 달력: 달 · 윤일 · 요일 · 시대(앞/뒤로 세기) · 달(moon) 여럿 · 계절 · 기념일 [본문, 제품 소개]. 달력 ↔ 연표 양방향 동기화 [본문]. 무료 모바일 앱이 있다는 것까지만 확인, 모바일 연표 모양은 **확인 못 함**. 확장 연표가 잘 동작하지 않는다는 지원 답변, 사용이 어렵다는 기능 요청 글 [요약] | 줄(레인)을 인물별로 나누는 발상은 있지만 설정할 것이 많다. 달력 설정 항목 수가 「복잡해지는 지점」의 좋은 예 |
| **LegendKeeper** — Timelines | 보기 셋: 간트(가로 · 확대/축소), 목록(연대순으로 스크롤), 달력(한 달씩), 언제든 전환 [본문, 블로그]. 분 단위~수십억 년 범위는 0.17 변경 기록 [요약]. 사건 칸: 이름 · 시작 날짜(달력에서 고르거나 입력) · 끝 날짜(선택) · 아이콘 · 색 또는 그림 · 묶음. **사건 하나에 위키 문서 하나만 연결**, 이름 · 아이콘을 그 문서와 맞출 수 있음 [본문]. 사용자 달력: 하루 시간 수 · 시간당 분 · 주당 일 · 연당 달 · 연당 일 · 윤일 · 시대 이름, 미리 만든 달력(그레고리력, D&D 세계 등) [본문]. 모바일은 **문서에 언급 없음** | 「사건 ↔ 위키 문서 1:1」은 단순하다. 같은 자료를 목록/간트로 바꿔 보는 방식은 공통 패턴 |
| **Aeon Timeline** | 사건 칸: 제목 · 색 · 날짜 · 기간 + 노트 · 태그 · 사용자 속성 · 개체(인물 · 장소 · 줄거리 등) 연결 [본문, iPad 도움말]. **연결에 역할**이 붙는다(참여자 · 목격자 등, 다대다) [본문]. 장소는 날짜가 없고 사건 카드에 이름표로 붙는다 [요약, 3.4 안내]. 템플릿이 날짜 방식을 고른다: 절대 날짜 / 상대 날짜 / 숫자(예: 「1일째 오후 5시」) [본문]. **연대순과 서술 순서(장 · 막 폴더)를 따로 둔다** — 서술에서 옮겨도 날짜는 그대로, 회상 · 시간 건너뛰기용 [본문]. 개체에 생몰 날짜가 있으면 나이를 계산 [본문]. iOS: 길게 눌러 편집 모드로 들어가야 끌 수 있고, 막대 끝을 끌어 기간을 바꿀 수 없어 검사창에서 날짜를 고친다 [본문]. Scrivener와 양방향 동기화(요약 · 색 · 날짜 · 태그 대응) [요약] | 「작중 시간 ↔ 장」 연결의 가장 분명한 사례. 역할 붙은 연결은 강력하지만 칸이 하나 더 는다. 모바일에서 가로 막대 편집이 어렵다는 근거 |
| **Plottr** | 연표 = 가로로 장(chapter), 세로로 플롯라인, 교차점에 장면 카드 [요약]. 카드 칸: 제목 · 설명 · 인물 · 장소 · 태그 · 색 · 템플릿 속성 [본문]. **날짜 칸은 문서에 언급 없음** — 위치는 장 × 플롯라인과 수동 순서로만 정함 [본문] | 「순서만」 방식의 대표. 이 앱의 원고(장)가 이미 순서를 갖고 있으므로 장 순서 자체가 하나의 연표가 될 수 있다 |
| **Notion** — 타임라인 보기 | 데이터베이스의 날짜 속성(기간)이 있어야 그려진다. 시간~연 단위 확대, 왼쪽에 표를 펼치고 접기 [본문]. 모바일 지원은 **문서에 언급 없음** | 실제 날짜(그레고리력) 전제라 가상 연호에는 맞지 않음. 「표 + 띠」 두 칸은 폴더블 참고 |
| **Obsidian 플러그인** | **Chronos**(MIT): 코드 블록 한 줄 = 한 항목. `-` 사건, `@` 기간, `*` 점, `=` 표식. 날짜는 연도만 써도 됨, 범위는 `~`, 음수 = 기원전, 색 · 묶음 `{이름}` [본문]. **Automatic Timelines**(MIT): 노트 머리말(`aat-event-start-date` 등)을 모아 **세로 연표**를 만듦, 날짜 해석 정규식을 바꿔 가상 달력 지원, 기원전/후 같은 표시 규칙 [본문]. **Calendarium**(MIT, javalent): 판타지 달력 플러그인, 사건 칸 · 머리말 키는 **확인 못 함**(문서 사이트로 안내만). 옛 Fantasy Calendar 저장소는 유지 중단 [요약]. 그 밖에 `date`/`endDate` 같은 머리말 키를 쓰는 연표 플러그인 여럿 [요약] | 「문서(노트)에 날짜 칸을 두고, 연표는 그것을 모아 보여 주는 보기」라는 구조가 Obsidian 쪽 공통. 연도 숫자(음수 허용)만으로도 연표가 된다는 근거 |
| **Scrivener · novelWriter** | Scrivener는 연표 기능이 없고 제작진이 우선순위가 아니라고 답함, Aeon 연동으로 대신 [요약]. novelWriter: 「Timeline」 종류의 최상위 폴더에 노트를 두고 장면에서 `@time` 키워드로 가리킴 — 날짜 칸이 아니라 **줄거리 시간선(병렬 시간 · 시간 건너뛰기)에 대한 참조** [요약, 문서 판마다 표기가 다름] | 원고 쪽에서 「이 장은 어느 시점/시간선」만 표시하는 가벼운 방식의 예 |
| **위키백과** — Infobox event · Infobox military conflict | 사건 틀: 이름 · 상위 사건(part_of) · 날짜 · 시간 · 기간 · 장소(venue, location) · 종류 · 원인 · 동기 · 참여자 · 결과(outcome) · 사상자 등 수십 칸 [본문]. 전쟁 틀: 이름 · 상위 사건 · 날짜 · 장소 · 결과(result) · 영토 변화 · 교전 측 1~3 · 지휘관 · 부대 · 병력 · 피해 [본문]. 전쟁 틀에는 `cause`가 없고 장소 칸 이름은 `location` | 칸 후보 목록으로 쓸 수 있지만 대부분 비운다. 공통 뼈대는 **날짜 · 장소 · 참여자(측) · 결과 · 상위 사건** |
| **한국어 위키백과** 「임진왜란」(나무위키 대체 사례) | 문단: 명칭 · 배경 · 경과 · 같이 보기 · 각주. 정보 상자: 날짜 · 장소 · 결과 · 교전국 · 지휘관 [본문] | 한 사례일 뿐(문서 하나만 봄): 문단은 배경 → 경과, 「결과」는 문단이 아니라 정보 상자에 있음 |
| **나무위키** 사건 문서 | **확인 못 함** — 본문 · 미러 모두 열지 못함(403, 권한 거부). 편집지침에 「사건 사고 관련 서술」 항목이 있다는 것만 [요약] | 사건 문서 문단 순서는 OC Wiki 템플릿과 위키백과로 대신한다 |
| **OC Wiki**(앞선 조사 `oc-wiki-and-namu.md`) | 고정 분류에 「사건」이 있고, 사건 템플릿 문단 = 개요 · 배경 · 전개 · 결과. 장소 템플릿에 「관련 사건」 문단 | 이 앱의 페이지 템플릿(데이터 플러그인) 초안으로 바로 쓸 수 있는 형태. OC Wiki의 **연표 페이지는 확인 못 함** |
| **Android 캐노니컬 레이아웃** — 목록-세부 | 넓은 창(확장 너비 — 840dp 기준은 [요약])은 목록과 세부를 나란히, 좁은 창은 하나씩 — 세부만 보일 때 뒤로 가기로 목록. 창이 넓어지면 목록에 고른 항목 표시. Compose `ListDetailPaneScaffold` [본문] | 폴더블 펼침 = 연표 목록 + 사건 문서, 접음 = 목록 → 문서 |
| **Material 3 연표 컴포넌트** | Compose Material 3 릴리스 · 패키지 목록에서 **타임라인 컴포넌트를 찾지 못함** [요약, 검색 한 번] | 세로 연표는 `LazyColumn` + 선 그리기로 직접 만드는 것이 일반적일 것(추정) |
| **실제 앱의 세로 목록** | Google 캘린더 Android: 「일정(Schedule)」 보기 = 날짜별 일정 목록, 일 · 3일 · 주 · 월 보기와 전환 [요약, 공식 도움말 검색 결과]. Day One: 「Timeline」(macOS · Android) = 글을 날짜순 목록, 연도로 좁히기, 달력 보기는 글 있는 날에 표시 [요약, 정렬 방향은 요약끼리 엇갈림]. Google 지도 타임라인: 옛판은 하루 지도 + 아래 시간순 장소 목록 [요약, 오래된 기사] | 찾은 휴대폰 사례는 **세로 목록 + 날짜 머리** 계열뿐이고 달력 등은 전환 보기로 붙음. 모두 검색 요약이라 앱을 열면 처음 보이는 모양인지는 확인 못 함 |

## 2. 사건 하나가 가진 칸

| 칸 | Kanka 요소 | World Anvil | LegendKeeper | Aeon | Plottr 카드 | 위키백과 틀 | OC Wiki 사건 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 이름 | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| 날짜(시작) | 자유 글 45자 | ○ | ○ | ○ | 언급 없음(장 위치) | ○ | 확인 못 함 |
| 끝 날짜 · 기간 | 언급 없음 | ○ | 선택 | 기간 | — | duration | — |
| 짧은 설명 / 본문 | 본문 | 짧은 + 긴 설명 | 언급 없음(연결 문서) | 노트 | 설명 | — | 문단 |
| 장소 | 연결 문서 하나(`entity_id`, 종류 구분 없음) | **확인 못 함** | 연결 문서 하나 | 개체 연결 | ○ | location | 확인 못 함 |
| 참여자(인물 · 세력) | (위와 같은 연결 하나) | 연결 | 연결 문서 하나 | 역할 붙은 연결 | 인물 | participants / 교전 측 | 확인 못 함 |
| 결과 | — | 확인 못 함 | — | 확인 못 함(사용자 속성으로 만들 수는 있음, 추정) | — | outcome / result | 「결과」 문단 |
| 상위 사건 · 시대 | 시대(era) | 시대 · 병렬 연표 | 묶음 · 시대 | 줄거리(arc) | 플롯라인 | part_of | — |
| 색 · 아이콘 · 종류 | ○ | 종류 · 중요도 | ○ | 색 | 색 · 태그 | type | 분류 아이콘 |
| 순서(수동) | position | — | — | 서술 순서 따로 | ○ | — | — |

**공통으로 꼭 있는 칸(근거가 받쳐 주는 것)**
1. **이름** — 모든 사례.
2. **때** — 시작 날짜 하나가 거의 모두, 끝 날짜/기간은 선택. 단, 그 「날짜」가 정렬 가능한 값인지(Aeon · LegendKeeper · Chronos), 보이는 글인지(Kanka · World Anvil 「대신 보일 날짜」)는 갈린다.
3. **설명** — 짧은 한 줄(연표에 보임) + 문서 본문. 이 앱의 위키 문서 머리(한 줄 설명) + 본문 블록과 그대로 맞는다.
4. **연결된 문서(인물 · 세력 · 장소)** — 모든 세계관 도구에 있음. 칸을 따로 두는 곳(위키백과, Plottr)과 「연결」 하나로 뭉뚱그리는 곳(Kanka · LegendKeeper · Aeon 개체)이 있다.
5. **묶음(시대 · 상위 사건)** — Kanka · World Anvil · TimelineJS · LegendKeeper에 있음. 선택 칸으로 둘 만함.

「결과」 칸은 위키백과 틀과 사건 문서 문단(OC Wiki · 한국어 위키백과)에는 있지만 **세계관 도구의 사건 칸으로는 확인되지 않았다.** 이 앱이라면 인포박스 행이 아니라 본문 문단(개요 · 배경 · 전개 · 결과)으로 두는 쪽이 사례와 맞는다.

## 3. 날짜 체계 비교

| 방식 | 사례 | 장점 | 단점 |
| --- | --- | --- | --- |
| **정확한 실제 날짜**(그레고리력) | Notion, Google 캘린더, Day One | 구현 쉬움(표준 라이브러리) | 가상 세계 연호 · 기원전 · 다른 달력에 안 맞음 |
| **사용자 달력**(달 수 · 요일 · 윤일 · 시대 · 달(moon)) | LegendKeeper, Campfire, Kanka 달력, Fantasy Calendar 웹 · Calendarium | 판타지 세계의 날짜를 그대로 셀 수 있음, 요일 · 나이 계산 | 설정 항목이 많다(LegendKeeper만 해도 하루 시간 수~시대 이름까지 7가지). 작가가 달력을 먼저 만들어야 사건을 넣을 수 있음 |
| **연호(시대) + 연도** | Kanka 시대 · 달력 접미사(시대마다 달력을 따로 만들고 접미사 칸을 씀), Fantasy Calendar 「연도 다시 세기」(시대 연도 + 절대 연도 둘 다 추적), World Anvil 시대 | 「무슨 왕 3년」식 표기 가능 | 시대 경계에서 연도 환산이 필요. World Anvil에서 시대 오프셋으로 연도가 어긋나 보인다는 보고 [요약] |
| **연도 숫자만**(음수 = 기원전) | Chronos(연도만 써도 됨, 음수), TimelineJS 시대(`year`만), EDTF 음수 연도 | 정렬 · 비교가 바로 됨, 입력 칸 하나 | 「몇 월 며칠」이 필요한 이야기엔 부족. 「건국 전 300년」 같은 기준점 표시는 표시 규칙이 따로 필요 |
| **대략 · 불확실 표시** | EDTF `1984~`(대략) · `1984?`(불확실) · `201X`(끝자리 모름) · `1985/..`(끝이 열림) [본문, LoC 사본], World Anvil 「대신 보일 날짜」, Kanka 자유 글 날짜 | 「~년경」, 「언젠가」를 정직하게 적을 수 있음 | EDTF 자체는 그레고리력 전제(가상 달력에 그대로 쓰기 어렵다는 것은 **추론**). 표기 문법을 사용자에게 보이면 어렵다 |
| **상대 날짜 · 일차** | Aeon 상대 날짜 · 숫자(「1일째」) | 짧은 이야기(며칠간의 사건)에 딱 맞음 | 세계사 규모엔 안 맞음 |
| **순서만** | Plottr(장 × 플롯라인), Kanka `position`(시대 안에서 손으로 순서), novelWriter `@time` | 날짜를 정하지 않아도 됨, 끌어서 순서 바꾸기 | 사건 사이 간격(몇 년 차이)이 안 보임, 같은 때 일어난 일 표시가 어려움 |

**단순한 앱이 고르기 쉬운 최소안 후보(근거 있는 조합만)**
- **후보 A — 「보이는 글 + 손 순서」**(Kanka 요소 방식): 날짜 칸은 자유 글(「제국력 312년 겨울」, 「건국 전후」), 연표 순서는 끌어서 정함. 달력 설정 없음. 단점은 자동 정렬이 없고, 다른 연표 · 문서에서 같은 사건 순서를 다시 맞춰야 할 수 있음.
- **후보 B — 「연도 숫자 + 보이는 글(선택)」**(Chronos · TimelineJS 시대 · World Anvil 「대신 보일 날짜」 조합): 정렬용 연도 정수 하나(음수 허용, 같은 해 안에선 손 순서), 비워 두면 「대신 보일 글」만. 「~년경」은 체크 하나(EDTF `~`의 뜻만 빌림). 달 · 일은 없음.
- 사용자 달력 · 연호 환산은 두 후보 모두에서 빼고 `notes/improvement-notes.md` 후보로 남기는 것이 범위 원칙(`docs/00-scope.md`)과 맞음.

## 4. 연표 보기 모양 (모바일 · 폴더블 기준)

| 모양 | 사례 | 휴대폰(접음) | 폴더블 펼침 | 비고 |
| --- | --- | --- | --- | --- |
| **세로 목록**(날짜 머리 + 항목) | World Anvil 목록 모드, LegendKeeper 목록, Automatic Timelines 세로, Google 캘린더 일정, Day One Timeline(뒤 둘은 [요약]) | 가장 자연스러움(스크롤 한 방향) | 목록 + 사건 문서 두 칸(`ListDetailPaneScaffold`) | 시대를 접는 머리로 두면 긴 연표도 짧게(Kanka 요소에 `is_collapsed` 칸이 있음 — Kanka 화면 모양 자체는 확인 못 함). 간격(몇 년 차이)은 안 보임 |
| **가로 띠 · 간트**(시간 = 거리, 확대 단계) | World Anvil 시간 비례, LegendKeeper 간트, Campfire 간트, Notion 타임라인(TimelineJS 화면은 확인 못 함) | 좁고, 끌기 · 확대 몸짓이 스크롤과 겹침. Aeon iOS는 막대 끝 끌기를 못 해 검사창에서 날짜를 고침 [본문] | 넓어서 볼 만함 | 사건이 몰린 곳 · 빈 시기가 한눈에 보이는 장점. 모바일 모양 자체는 각 도구 문서에서 **확인 못 함** |
| **다중 레인**(인물 · 세력 · 줄거리별 줄) | World Anvil 시간 비례 레인, Campfire 줄, Aeon 묶음(group by), Plottr 플롯라인, Chronos `{묶음}`(화면 모양 확인 못 함) | 레인 2개 넘으면 읽기 어려울 것(추정) | 가능 | 레인을 정하는 일이 사용자 몫이 됨 |
| **달력**(월 격자) | LegendKeeper 달력, Kanka 달력, Campfire 달력, Day One 달력 | 휴대폰에 익숙한 모양 | 가능 | 일 단위 날짜가 있어야 의미 있음 → 최소안 후보와는 맞지 않음 |
| **지도 연동** | World Anvil Chronicles | — | — | 범위 밖 |

정리: 사례 대부분이 **같은 자료를 목록 ↔ 띠로 바꿔 보는** 구조(World Anvil, LegendKeeper, Notion 표 + 띠)이고, 찾은 휴대폰 사례(모두 검색 요약)는 세로 목록 계열뿐이다. 휴대폰에서 처음 보이는 모양인지는 확인 못 함.

## 5. 원고 · 인물 · 장소와의 연결

| 연결 | 사례 | 방식 |
| --- | --- | --- |
| 사건 → 문서 하나 | LegendKeeper | 사건 하나에 문서 하나, 이름 · 아이콘을 맞출 수 있음, 사건에서 새 문서 만들기 [본문] |
| 연표 줄 → 문서(본문 빌려 쓰기) | Kanka | 요소가 문서를 가리키고, 원하면 그 문서 본문 · 사건 날짜를 대신 보임 [본문]. 문서 쪽에 「나오는 연표」 하위 페이지 [요약] |
| 사건 ↔ 개체 다대다 + 역할 | Aeon | 인물은 참여자 · 목격자 등 역할, 장소는 카드 이름표, 개체 생몰일로 나이 계산 [본문] |
| 사건 → 인물 · 단체 등 | World Anvil | 사건 칸에서 연결 [요약]. 장소 칸 **확인 못 함** |
| 카드 → 인물 · 장소 · 태그, 그걸로 거르기 | Plottr | [본문] |
| 문서 → 연표(문서의 날짜 칸을 모아 보기) | Obsidian 플러그인들(Automatic Timelines 등) | 노트 머리말의 날짜 → 연표 [본문] |
| **작중 시간 ↔ 원고 장** | Aeon 「서술」 | 장 · 막 폴더에 사건을 넣고 순서를 정함. 서술 순서를 바꿔도 날짜는 그대로 → 회상 · 시간 건너뛰기 [본문]. Scrivener 원고와 동기화 [요약] |
| 장 = 시간축 | Plottr | 장이 곧 가로축 [요약] |
| 장면 → 시간선 참조 | novelWriter | 장면에 `@time` 키워드 [요약] |
| 원고 장 연결 | World Anvil · Kanka · LegendKeeper | **확인 못 함** |

이 앱에 이미 있는 것과 겹치는 곳: 위키 문서의 「관계」, 인포박스 링크 행, `[[` 링크. 사건 문서가 인물 · 장소를 링크하면 Kanka식 「이 문서가 나오는 사건」 역링크는 따로 칸 없이 만들 수 있다(추정 — 앱의 링크 저장 방식에 달림).

## 6. 「복잡해지는 지점」과 피하는 법

| 복잡해지는 지점 | 사례 근거 | 피하는 법(사례에서 본 것) |
| --- | --- | --- |
| **사용자 달력을 먼저 만들어야 함** | LegendKeeper 사용자 달력 설정 7가지, Campfire 달 · 요일 · 윤일 · 시대 · 달(moon) · 계절 · 기념일 [본문] | Kanka처럼 자유 글 날짜, Chronos처럼 연도만. 달력은 넣지 않음 |
| **연표 · 달력 · 사건 문서가 세 겹** | Kanka: 사건은 달력과 따로, 알림으로 잇고, 알림은 두 달까지만 이어 보임 [본문]. Campfire 달력 ↔ 연표 양방향 동기화 [본문] | 자료는 사건 문서 하나, 연표는 그것을 모아 보여 주는 **보기**로만(Obsidian 플러그인 방식) |
| **병렬 연표 · 시대 오프셋** | World Anvil 병렬 연표에서 연도 표시가 어긋난다는 보고 [요약], 확장 연표가 잘 동작하지 않는다는 Campfire 지원 답변 [요약] | 연표 하나, 시대는 접는 머리 정도로만 |
| **레인 · 간트 편집 몸짓** | Aeon iOS: 편집 모드 진입 필요, 막대 끝 끌기 불가 [본문] | 휴대폰에선 세로 목록, 띠는 보기 전용 또는 펼침 화면에서만 |
| **사건 칸이 너무 많음** | 위키백과 사건 틀 수십 칸, 전쟁 틀 교전 측 1~3 × 지휘관 · 병력 · 피해 [본문] | 칸은 3~5개, 나머지는 본문 문단(개요 · 배경 · 전개 · 결과) — 분류 템플릿 데이터로 |
| **중요도 · 종류 · 색 같은 장식 칸** | World Anvil 중요도(핀 모양), 종류 아이콘 [요약] | 분류 아이콘 하나로 충분(앱의 흑백 절제 원칙과도 맞음) |

## 7. 열린 질문 (사용자가 정할 것)

1. **사건을 어디에 둘까** — 기본 분류(인물 · 국가 · 세력 · 장소 · 용어)에 「사건」을 더할까, 지금처럼 사용자가 「분류 추가」로 만들고 사건 템플릿(데이터 플러그인)만 제공할까?
2. **연표는 무엇을 보여 줄까** — 사건 문서만 모아 보는 보기(문서마다 「때」 칸)인가, Kanka처럼 문서 없이 이름 한 줄만 있는 연표 항목도 허용하나?
3. **날짜를 어떻게 적을까** — 후보 A(보이는 글 + 끌어서 순서) / 후보 B(연도 숫자 + 대신 보일 글 + 「~경」 표시) / 그 밖(달 · 일까지, 사용자 달력). 연호(「제국력」 같은 이름)를 연표 전체에 하나만 붙일지도.
4. **원고 장과 이을까** — 장에 「작중 시점」(어느 사건 무렵) 한 칸을 둘지, 아니면 연결하지 않을지. 잇는다면 Aeon처럼 「장 순서 ≠ 사건 순서」(회상)를 허용해야 함.
5. **시대 묶음이 필요한가** — 연표를 시대(접는 머리)로 나눌지, 한 줄 목록으로 둘지.
6. **폴더블 펼침에서 띠 보기를 줄까** — 접음 = 세로 목록 고정, 펼침 = 목록 + 사건 문서(두 칸)만으로 충분한지, 가로 띠(간격이 보이는 보기)도 원하는지.

## 8. 화면 구조 제안 (2026-12-09, 확인 대기 — 시안 전)

위 사례 중 **가장 작은 조합**만 고른 제안. 확인받은 뒤에 시안(캔버스)을 그린다.

- **사건 = 여섯 번째 기본 분류**(인물 · 국가 · 세력 · 장소 · 용어 · 사건). 사건 문서는 다른 위키 문서와 같은 모양(머리 · 인포박스 · 본문 블록 · 각주 · 관계).
- **「때」 한 칸**(후보 B — Chronos · TimelineJS 시대 · World Anvil 「대신 보일 날짜」): 연도 숫자(선택, 음수 = 기준 이전) + 「~경」 체크 + 대신 보일 글(선택, 예 「제국력 312년 겨울」). 비워 두면 연표 맨 아래 「때 모름」. 달 · 일 · 사용자 달력 없음.
- **상위 사건 = 지금 있는 「소속」 칸을 그대로**(「○○ 전쟁 › △△ 전투」). 새 칸을 만들지 않는다(Kanka 시대 · 위키백과 `part_of`의 뜻만).
- **사건 템플릿(데이터)**: 인포박스 행 「장소」 · 「관련 인물 · 세력」(링크), 본문 섹션 개요 · 배경 · 전개 · 결과(OC Wiki 사건 템플릿). 「결과」는 칸이 아니라 본문.
- **연표 = 사건 분류 페이지**: 다른 분류처럼 소속별 묶음이 아니라 **때 순서 세로 목록**(연도 머리, 상위 사건은 행 아래 작은 글). 새 탭 · 새 화면 없음. 펼친 화면은 목록 + 사건 문서 두 칸(Android 목록-세부).
- 만들기 흐름: + → 알약 「사건」 → 이름 → (때) → 만들기. 연표 보기: 개요 › 사건 한 번.
- 넣지 않는 것: 사용자 달력 · 연호 환산, 가로 띠 · 레인, 중요도 · 색, 문서 없는 연표 항목, 원고 장 연결(열린 질문 4는 다음 단계로).

## 오픈소스 · 데이터 형식 (참고용)

| 형식 · 라이브러리 | 저장 모양 | 라이선스 | 메모 |
| --- | --- | --- | --- |
| EDTF(LoC, ISO 8601-2에 프로필로 포함된다고 밝힘) | 글자열: `1990-07`, `2010/2015-06`, `-1985`, `Y170000002`, `1999-23`(가을), `1984~`, `1984?`, `1984%`, `201X`, `1985/..` | 페이지에 라이선스 표시 없음(LoC 관리) | 「~년경」 · 「모름」을 한 글자로 적는 문법만 빌릴 만함 |
| TimelineJS3 JSON | `title`, `eras[{start_date{year}, end_date, text{headline}}]`, `events[{start_date{year, month, day}, end_date, text{headline, text}, media, background}]` [본문, 예시 파일]. `group` · `display_date`는 [요약] | MPL-2.0 | 시대 = 시작/끝 연도 + 이름. 연도만 있어도 됨 |
| Chronos 문법 | 한 줄 = `기호 [날짜~날짜] #색 {묶음} 이름 \| 설명` | MIT | 가장 짧은 사람-읽기 형식 |
| Automatic Timelines | 노트 머리말 `aat-event-start-date` 등 + 정규식 날짜 해석 | MIT | 가상 달력 표시 규칙(토큰) 사례 |
| Kanka API 요소 | `era_id`, `name`/`entity_id`, `entry`, `date`(자유 글 45자), `colour`, `icon`, `position`, `is_collapsed`, `use_entity_entry`, `use_event_date`, `visibility_id` | API 문서(라이선스 표시는 확인 못 함) | 후보 A의 직접 참고안 |
| Calendarium(Obsidian) | **확인 못 함** | MIT | 판타지 달력 |
| Fantasy Calendar(웹) 시대 | 이름 · 시작 날짜 · 「연도 다시 세기」 · 「사건으로 보이기」 · 「한 해 끝내기」, 연도 머리 자리표시(`{{era_year}}`, `{{era_name}}` 등) [본문] | 확인 못 함 | 연호 표시의 사례. 데이터 내보내기 형식은 **확인 못 함** |

## 출처

| 출처 URL | 발행 | 라이선스/비고 |
| --- | --- | --- |
| https://docs.kanka.io/en/latest/_sources/entries/timelines.md.txt | Kanka | 본문 읽음(짧은 개요) |
| https://app.kanka.io/api-docs/1.0/timeline-elements | Kanka | 본문 읽음, 라이선스 표시 확인 못 함 |
| https://app.kanka.io/api-docs/1.0/timeline-eras | Kanka | 검색 요약만 |
| https://docs.kanka.io/en/latest/entries/calendars.html | Kanka | 본문 읽음 |
| https://docs.kanka.io/en/latest/entries/events.html | Kanka | 본문 읽음(칸 목록 없음) |
| https://blog.kanka.io/2020/08/16/release-0-40-timelines-and-new-text-editor/ | Kanka 블로그 | 검색 요약만 |
| https://blog.worldanvil.com/learn/timelines | World Anvil | 본문 읽음 |
| https://www.worldanvil.com/learn/timelines/timelines | World Anvil | 못 엶(403) |
| https://www.worldanvil.com/learn/timelines/create-event-era | World Anvil | 못 엶(403) |
| https://www.worldanvil.com/learn/timelines/events | World Anvil | 검색 요약만(중요도 · 시작/끝 · 대신 보일 날짜) |
| https://www.worldanvil.com/w/WorldAnvilCodex/a/timelines | World Anvil | 못 엶(403), 검색 요약만(오래된 문서로 표시됨) |
| https://www.worldanvil.com/learn/chronicles/chronicles | World Anvil | 검색 요약만 |
| https://www.worldanvil.com/learn/timelines/time-gaps | World Anvil | 검색 요약만 |
| https://www.worldanvil.com/community/voting/suggestion/ad771b7d-f6f6-4eef-96f0-41656cf09a8d/view | World Anvil 커뮤니티 | 검색 요약만(다중 시대 요청 글). 병렬 시대 연도 어긋남 보고 글의 URL은 요약에서 특정 못 함 |
| https://www.worldanvil.com/community/voting/suggestion/d9059528-ec5f-48a9-8d2e-b5438a618fcf/view | World Anvil 커뮤니티 | 검색 요약만(간단한 연대순 목록 요청 글). 모바일 불만 글의 URL은 요약에서 특정 못 함 |
| https://www.campfirewriting.com/timeline-maker | Campfire | 본문 읽음(제품 소개) |
| https://campfirewriting.com/calendar-creator | Campfire | 본문 읽음(제품 소개) |
| https://campfiretechnology.upvoty.com/b/feature-requests/improve-timeline-sections-and-expand-timeline | Campfire 기능 요청 게시판 | 검색 요약만 |
| https://legendkeeper.com/how-to-use-legendkeepers-timeline-feature | LegendKeeper | 본문 읽음 |
| https://www.legendkeeper.com/legendkeeper-0-17-0-0 | LegendKeeper | 검색 요약만(간트 · 목록 · 달력 보기) |
| https://help.aeontimeline.com/article/95-key-concepts-parts-of-a-timeline-ipad | Aeon Timeline | 본문 읽음 |
| https://www.aeontimeline.com/guides/story/getting-started | Aeon Timeline | 본문 읽음 |
| https://www.aeontimeline.com/guides/story/outline-your-story | Aeon Timeline | 본문 읽음 |
| https://www.aeontimeline.com/3-4-guides/item-types | Aeon Timeline | 검색 요약만(3.4판) |
| https://www.aeontimeline.com/guides/sync-with-scrivener | Aeon Timeline | 검색 요약만 |
| https://docs.plottr.com/article/57-timeline-scene-cards | Plottr | 본문 읽음 |
| https://docs.plottr.com/article/54-timeline-overview | Plottr | 검색 요약만 |
| https://www.notion.com/help/timelines | Notion | 본문 읽음 |
| https://forum.literatureandlatte.com/t/timeline-feature-for-future-versions/123558 | Literature & Latte 포럼 | 검색 요약만 |
| https://vkbo.github.io/novelWriter.io/docs/project_references.html | novelWriter | 검색 요약만(다른 판 문서 주소는 404) |
| https://github.com/clairefro/obsidian-plugin-chronos | Chronos | 본문 읽음, MIT |
| https://github.com/April-Gras/obsidian-auto-timelines | Automatic Timelines | 본문 읽음, MIT |
| https://github.com/javalent/calendarium | Calendarium | 본문 읽음(칸 설명 없음), MIT |
| https://github.com/javalent/fantasy-calendar | Fantasy Calendar 플러그인 | 못 엶(404) |
| https://github.com/fantasycalendar/obsidian-fantasy-calendar | Fantasy Calendar 플러그인 | 검색 요약만(유지 중단 안내) |
| https://community.obsidian.md/plugins/vault-timeline | Obsidian 커뮤니티 | 검색 요약만(그 밖 연표 플러그인 머리말 키) |
| https://helpdocs.fantasy-calendar.com/topic/eras | Fantasy Calendar | 본문 읽음, 라이선스 확인 못 함 |
| https://en.wikipedia.org/wiki/Template:Infobox_event | 위키백과 | 본문 읽음, CC BY-SA 4.0 |
| https://en.wikipedia.org/wiki/Template:Infobox_military_conflict | 위키백과 | 본문 읽음, CC BY-SA 4.0 |
| https://ko.wikipedia.org/wiki/임진왜란 | 한국어 위키백과 | 본문 읽음(목차 · 정보 상자만), CC BY-SA 4.0 |
| https://namu.wiki/w/임진왜란 | 나무위키 | 못 엶(403). 본문 CC BY-NC-SA 2.0 KR(앞선 조사) |
| https://namu.moe/w/나무위키:편집지침/일반 문서 | 나무위키 미러 | 검색 요약만(「사건 사고 관련 서술」 항목 존재) |
| https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts | Android 개발자 | 본문 읽음. 라이선스는 사이트 공통 표시(문서 CC BY 4.0 · 코드 Apache 2.0)로 알려져 있으나 이 페이지에서 확인 못 함 |
| https://developer.android.com/jetpack/androidx/releases/compose-material3 | Android 개발자 | 검색 요약만(타임라인 컴포넌트 찾지 못함) |
| https://support.google.com/calendar/answer/6110849 | Google 캘린더 도움말 | 검색 요약만 |
| https://dayoneapp.com/guides/calendar-view-in-day-one | Day One | 검색 요약만 |
| https://support.google.com/maps/answer/6258979 | Google 지도 도움말 | 검색 요약만 |
| https://androidcentral.com/google-maps-new-timeline-feature-lets-you-keep-track-your-location-history | Android Central | 검색 요약만(오래된 기사) |
| https://lcnetdev.github.io/standards/datetime/edtf.html | Library of Congress(GitHub 사본, 2018–2019) | 본문 읽음, 라이선스 표시 없음 |
| https://www.loc.gov/standards/datetime/ | Library of Congress | 못 엶(시간 초과) |
| https://en.wikipedia.org/wiki/ISO_8601 | 위키백과 | 본문 일부 읽음(ISO 8601-2 · EDTF 부분), CC BY-SA 4.0 |
| https://cdn.jsdelivr.net/npm/timelinejs3@3.4.0/compiled/examples/eras.json | Knight Lab(TimelineJS3 예시 파일) | 본문 읽음 |
| https://timeline.knightlab.com/docs/json-format.html | Knight Lab | 못 엶(403), 검색 요약만(`display_date` · `group`) |
| https://github.com/NUKnightLab/TimelineJS3 | Knight Lab | 본문 읽음, MPL-2.0 |

이 저장소의 앞선 조사 `research/oc-wiki-and-namu.md`(OC Wiki 사건 템플릿 개요 · 배경 · 전개 · 결과)도 함께 참고했다.

검색 결과에 나온 StudyRaid 안내 글(Aeon 관련)은 자동 생성 글로 보여 출처로 쓰지 않았다.
