# 같은 계열 게임 · 앱 UI 서베이 (모바일 가챠 · 서사 게임 중심)

- 작성일: 2026-12-20
- 목적: 《실버 팰리스》 모티브 인터페이스 개편을 위해, 빅토리아 · 벨에포크 · 아르누보 · 서고 · 탐정 계열 미학을 쓴 **다른** 게임 · 앱의 UI를 모아 Civilight Pro 화면(홈 · 서재 · 원고 · 노드 · 위키 · 패널 · 설정 · 시트 · 토스트)에 대응시킨다.
- 범위: 리버스:1999 · 바이오쇼크 · 프로스트펑크 · 디스아너드 · 라이즈 오브 P · 블러드본 · 펜티먼트는 다른 조사자 담당이라 **제외**.
- 함께 볼 문서: 같은 폴더의 다른 실버 팰리스 조사 문서들(다른 조사자 작성).

## 표기 규칙

| 표기 | 뜻 |
| --- | --- |
| **[열람]** | 원문 페이지를 직접 불러와 읽음(요약 도구를 거친 의역이므로 인용이 아니라 요지로 적음) |
| **[검색 요약만]** | 검색 결과 요약으로만 확인. 원문은 못 엶 |
| **[막힘]** | 403 · 404 · 접속 불가로 원문을 못 엶 |
| **[배경 지식]** | 이번 조사에서 출처를 확인하지 못한, 조사자의 일반 지식. 시안 근거로 쓰기 전에 사람이 확인할 것 |
| **신뢰 낮음** | 출처가 하나뿐이거나 공신력이 낮거나 출처끼리 엇갈림 |
| **미확인** | 비교표 등에서 확인된 값이 없음 (추측으로 채우지 않음) |

## 조사 한계 (먼저 읽을 것)

1. **공유 검색 예산이 조사 도중 바닥났다.** 같은 턴의 모든 에이전트가 웹 검색 200회를 나눠 쓰는데, 이 조사의 검색 약 30회째에서 소진됐다. 이후는 이미 알던 주소를 직접 여는 방식(WebFetch)으로만 진행했다.
2. **막힌 곳**: Game UI Database(403), GamesRadar · PC Gamer 상세 본문(본문 잘림), The Verge(접속 불가), Reddit(접속 불가), ArtStation 매거진(403), Unreal Engine 인터뷰(403), Dribbble(빈 페이지 — 자바스크립트 렌더링), 할로우 나이트 위키 두 곳(402 · 403), Siliconera · progameguides(403), dotesports(451), TCRF(도메인 조회 실패), Paradox 포럼(로딩 실패).
3. **이번 문서에서 다루지 못한 것** — 다른 조사자에게 다시 맡길 후보:
   - 게임: Path to Nowhere(검색 1회, 관련 결과 없음), 퍼니싱: 그레이 레이븐, Ash Echoes, Ender Magnolia, 제5인격의 **UI 자체**(세계관만 확인), 명조 메뉴 모션의 1차 자료, 원신 폰타인 **UI 전용** 자료.
   - 디자인 플랫폼: Dribbble · Behance 「Victorian UI」 「Art Nouveau app」 「steampunk dashboard」 상위 작업.
   - 웹사이트: 시계 · 향수 브랜드, 박물관 웹(파텍 필립 등). 열어 보지 못함.
   - 커뮤니티 · 영상: Reddit 칭찬 스레드, **YouTube UI 분석 영상은 하나도 확보하지 못함**.
   - 실제 앱: 타로 · 일기 · 빈티지 지도 앱 스토어 페이지(시도한 주소는 404 또는 빈 응답).

---

## 0. 핵심 발견 (요약)

1. **장식 · 모션은 가독성을 깎는다 — 이번 조사에서 가장 근거가 많은 결론.** 페르소나 5는 초기 메뉴가 너무 요란하게 움직여 화면을 가려서 애니메이션 · 그래픽 요소를 줄였다(위키백과). 메타포는 「메뉴가 과자극」이라는 소수 의견에 UI 디자이너가 앞으로 간소 모드를 검토하겠다고 답했다(PC Gamer 제목 · 부제). 클레르 옵스퀴르는 작은 글자 · 아이콘 · 장식 서체 가독성 불만이 나왔고, 라이브러리 오브 루이나는 스위치판 글자가 「거의 안 읽힌다」는 평을 받았다. → Civilight 「조용한 잉크」 원칙과 같은 방향.
2. **「색을 셋으로 묶는다」가 강한 UI의 바탕이었다.** 페르소나 5는 HP · SP 막대를 빼면 빨강 · 검정 · 흰색만 쓴다. 글자색을 여럿 시험한 끝에 빨강 위에서 가장 잘 보이는 검정 · 흰색으로 정했다. 화려함은 색 수가 아니라 구도 · 모션에서 나왔다.
3. **메타포의 핵심은 「상징 하나 + 이 작품만의 표현」.** 주인공이 누운 머리 주위에 메뉴 글자가 왕관처럼 내려앉는 구성이 대표 예다. 물감 물결은 감정의 흐름, 기하학 선은 생각의 경로, 서체는 겉으로 드러난 속마음을 뜻한다. 초기 시안 다섯 개(양피지 판타지 등)를 「너무 흔하다」는 이유로 모두 버렸다. → **양피지 · 톱니 같은 흔한 빅토리아 장식을 그대로 쓰면 실패한다**는 직접 근거.
4. **클레르 옵스퀴르는 아트 디렉터가 곧 UI 아티스트였다.** 아르누보 · 상징주의 · 아르데코를 섞은 세계와 UI 프레임의 장식이 한 손에서 나왔다. 대화 중에는 UI를 최소로 줄여 「화면을 인물 표정에 양보」한다(블로그 1건 · 신뢰 낮음).
5. **명일방주가 내비게이션 구조의 모범.** 부가 시스템(우편 · 설정 등)은 새 화면이 아니라 현재 화면 위 오버레이로 띄운다. 흐린 배경으로 「아래에 이전 층이 있다」를 보여 주고, 전환은 화면 사이의 관계에 맞춘다(무관하면 어두운 페이드, 상하위면 확대 · 축소). → Civilight 시트 · 패널 규칙에 바로 옮길 수 있음.
6. **단서판은 「실의 색 · 굵기 = 의미」로 설계해야 장식이 아니라 정보가 된다.** Shadows of Doubt의 코르크판은 실 색(흰색→빨강)으로 혐의 강도, 굵기로 신뢰도, 실 위 움직임으로 흐름 방향을 표시한다. → 노드 화면의 연결선 문법 후보.
7. **디에제틱(세계 안 물건) 은유가 과업을 방해하면 버려진다.** 젠레스 존 제로의 TV 칸 탐색(Array Mode)은 부정적 반응 끝에 1.2 이후 단계적으로 걷혔다. 원신 · 스타레일도 휴대폰 · 메뉴는 결국 평범한 목록이다. → 「서재」「단서판」 은유는 겉옷으로만 입히고 과업 흐름은 표준을 지킨다.
8. **Project Moon(루이나 · 림버스)의 UI는 칭찬보다 비판이 많았다**(글자 크기 · 둔한 메뉴 · 정보 과밀). 쓸 만한 것은 화면 표현이 아니라 **구조 은유**다: 십진분류 층으로 나눈 도서관, 책 등급(보급판 · 양장 · 한정판 · 오브제). 팬이 만든 Obsidian 테마 「Ruined Library」가 그 분위기를 노트 앱에 옮긴 실례(MIT).

---

## 1. 사례별 조사

### 1.1 메타포: 리판타지오 (Metaphor: ReFantazio, 아틀러스 스튜디오 제로, 2024) — **꼭 포함**

**판정: UI 평가가 가장 높은 사례. 단 「강하게」 단계에서만 참고.**

- **누가 · 어떻게** [열람: Game*Spark · gcores의 GDC 2025 세션 보도, GDC Vault 소개]
  - 리드 UI 디자이너 이세 고지(伊勢 幸治)는 광고 웹디자인 출신으로 2018년 입사했고, 메타포가 첫 게임 작업이다. 타이틀 로고도 맡았다.
  - 초기 목표 셋: 새 아트 스타일 확립, **UI가 게임의 비주얼을 이끈다**, 이 작품만의 UI.
  - **버린 초기안 다섯**(gcores): ① 양피지풍 판타지 UI, ② 패미컴풍 레트로, ③ 불안 · 혼란을 시각화한 심리 UI, ④ 「생각의 바다」 컬러풀 UI, ⑤ 컬러 잉크 패션 UI. 디자인이 나빠서가 아니라 **흔하고 유행을 타서** 버렸다고 한다. Game*Spark에 따르면 초기 모티프는 「여행 도구」였다.
  - 페르소나 시리즈와 주변 의견에 휘둘려 방향을 잃자, 감독 하시노 가츠라가 「밖의 의견은 잠시 받지 말고 UI 팀이 정하라」고 했다.
  - 채택 콘셉트 「超(하이) 스타일리시」와 네 기준: 첫눈에 멋짐 · 몰입시킴 · 더 알고 싶게 함 · 공유하고 싶게 함.
  - 모든 UI 시안을 A3로 출력해 회의실 벽에 붙여 놓고 통일성을 함께 검토했다.
- **모티프의 의미** [열람: gcores]
  - 물감 물결 = 감정의 흐름 / 기하학 선 = 생각의 경로 / 서체 = 겉으로 드러난 속마음.
  - 메인 메뉴: 주인공의 머리가 화면에 누워 있고 메뉴 글자가 그 주위에 놓인다. NYT 보도(The Star 재게재)는 이를 「글자가 왕관처럼 머리 위로 내려앉는다」, 배경은 「춤추는 물감 얼룩」, 서체는 날카로운 세리프라고 묘사했다 [열람].
  - 전투 UI는 「살의」가 주제다. 물감 튀김(그래피티)과 짧은 감정 문구로 생사가 걸린 긴장을 표현한다. 화면 위쪽의 「선왕의 얼굴」이 주인공들을 지켜본다.
  - 액션 전투→커맨드 전투로 넘어갈 때 컷인으로 감정을 끌어올린다. 지역 이동 애니메이션은 「낯선 도시를 불안하게 걷는 느낌」을 목표로 했다.
  - **엇갈림(신뢰 낮음)**: 전투 결과 화면을 Game*Spark는 「위에서 내려다보는 구도 대신 하늘의 왕 얼굴 쪽을 택했다」고, gcores는 「하늘의 왕이 늘 지켜본다는 뜻의 탑다운 구도」라고 전한다. 둘 중 무엇이 맞는지 원 발표 영상으로 확인할 것.
- **페르소나와 다르게** [열람: gameranx, 이세의 Eurogamer GDC 인터뷰 재인용] 최근 아틀러스 게임보다 **덜 화려하게** 갔다고 한다. 메뉴를 옮길 때마다 인물 **몸의 다른 부분**을 보여 주는 단순한 발상을 썼고, 한 화면은 다빈치 「비트루비우스적 인간」으로 「완전한 인간」 요소를 강조한다(NYT 기사 제목의 다빈치 언급이 이것으로 보임). UI를 작품의 어조 · 서사와 엮는 것이 「멋」의 조건이라고 했다.
- **제작 비용** [열람: 80.lv] 메뉴마다 고유 디자인이고, 상점 · 메인 메뉴 등 메뉴 하나하나가 **별도 프로그램**이다. 하시노는 이를 「정말 귀찮은 일」이라 했고 시간이 많이 든다. 미감과 사용성의 균형을 강조했다.
- **비판** [검색 요약만: PC Gamer 제목 · 부제] 소수 플레이어는 메뉴를 과자극으로 느낀다. 이세는 간소 표시 옵션을 「앞으로 다뤄야 할 일」로 인정했다. 처음부터 그걸 염두에 두고 만들지 않아 지금 넣기는 쉽지 않다는 보도도 있다.
- **수상** [열람: 위키백과] 더 게임 어워드 2024 최우수 아트 디렉션 수상(UI 단독 상은 아님). Game*Spark에 따르면 메인 화면 디자인은 굿즈로도 나왔다.
- **보스(Bosch)** [열람: 위키백과] 적 「인간」 디자인은 보스 「쾌락의 정원」 세부에서 영향을 받았다(UI와는 별개).

| 항목 | 내용 |
| --- | --- |
| 메뉴 구조 | 메인 메뉴 = 주인공 머리 + 방사형 글자 배치. 메뉴마다 고유 레이아웃 |
| 전환 | 글자가 떨어져 맞춰지는 조립, 물감 번짐, 컷인 |
| 장식 밀도 | 5/5 |
| 색 | 시안 · 노랑 · 검정 계열 물감(화면 관찰 기반 [배경 지식]) |
| 서체 | 날카로운 세리프(NYT 묘사). 정확한 서체명은 미확인 |
| 칭찬받는 점 | 「UI가 게임의 얼굴」, 공유 욕구, 메뉴 자체가 볼거리 |
| Civilight 대응 | **홈**: 작품 하나를 상징하는 중심 이미지 + 메뉴를 그 주위에 배치 / **전환**: 세계관 입장 시 짧은 컷인 1회 |

**옮길 것**: 「흔한 시대 장식(양피지)은 버렸다」는 판단, 모티프마다 의미를 정해 둔 것, 시안을 벽에 붙여 통일성을 보는 방식. **옮기지 말 것**: 메뉴마다 다른 프로그램(1인 · 소규모 앱에선 감당 불가), 상시 물감 모션.

### 1.2 페르소나 5 (아틀러스, 2016) — 비교용 「강한 UI」

[열람: 위키백과 영문]
- 아트 디렉터 스도 마사요시는 이전에도 주로 UI 디스플레이를 맡았다. 캐릭터는 소에지마 시게노리.
- UI 목표는 「시점 하나를 바꾸면 지루한 일상이 짜릿해진다」를 보여 주는 것.
- **초기 시안은 너무 요란하게 움직여 화면에서 무슨 일이 일어나는지 가렸다.** 그래서 애니메이션을 낮추고, 글자 방향을 바꾸고, 그래픽 요소를 줄여 사용성과 스타일의 균형을 맞췄다.
- **색 제한**: P3 · P4는 파랑 · 노랑, P5는 거친 느낌의 빨강. 글자색을 여럿 시험해 빨강 위에서 잘 보이는 검정 · 흰색을 택했다. HP · SP 막대 외엔 빨강 · 검정 · 흰색만 쓰고, 이전작의 보조색은 없앴다.
- 메뉴 뒤 조커 3D 모델이 고른 메뉴에 따라 움직인다.
- 클레르 옵스퀴르 감독 기욤 브로슈와 사쿠라이 마사히로가 좋아하는 UI로 꼽았다. 메타포 · 클레르 옵스퀴르에 영향을 줬다는 평이 있다.

**Civilight 대응**: **설정 · 테마 원칙** — 「주색 1 + 흑백」 제한이 강한 인상을 만든다는 근거. Civilight의 먹 흑백 + 작은 강조 표식과 같은 구조다. 반대로 「요란한 첫 시안을 깎아 냈다」는 과정 자체가 교훈이다.

### 1.3 클레르 옵스퀴르: 33원정대 (Clair Obscur: Expedition 33, Sandfall Interactive, 2025) — **꼭 포함**

- **미술 방향** [열람: 위키백과 영문]
  - 벨에포크를 다크 판타지로 비튼 세계. **처음엔 스팀펑크 · 빅토리아풍 프로토타입이었다가** 더 개성 있고 팀이 잘 아는 벨에포크로 세계와 이야기를 다시 짰다. → 실버 팰리스 계열(빅토리아 스팀펑크)과 바로 이웃한 선택지라 참고 가치가 큼.
  - 아르누보 · 상징주의(벨에포크 시대 사조)에 아르데코 · 초현실주의 · 다크 로맨티시즘을 섞었다.
  - **아트 디렉터 니콜라스 맥슨-프랑콤(Nicholas Maxson-Francombe)이 UI 아티스트 · 세트 드레서 · 캐릭터 공동 디자이너를 겸했다**(ArtStation에서 영입). 세계 미술과 UI 장식이 같은 손에서 나왔다는 뜻이다.
  - 그림 속 세계(화가 가문 데상드르, 「페인트리스」가 매년 숫자를 칠하고 그 나이 이상이 사라지는 「고마주」)가 세계관의 뼈대다.
- **UI** 
  - [열람: 블로그 1건 · 신뢰 낮음] 아르누보의 곡선 · 꽃무늬 · 표면 장식이 UI 테두리에도 들어갔다. 스킬 메뉴 배경은 반투명이라 장면 위에 「얹히지」 않고 녹아든다. 전투 UI는 카메라 컷을 방해하지 않게 배치 · 타이밍을 맞췄다. NPC 대화 중엔 UI를 최소로 줄인다.
  - [검색 요약만: TweakTown] 미니맵 없음, 화면 군더더기 최소. (위키백과는 미니맵 부재로 가끔 길을 잃는다는 평도 함께 전한다.)
  - [열람: PCGamesN] 감독 브로슈는 페르소나 5를 UI · 전투 연출의 최고 참고로 꼽았고, UI를 지금도 다듬고 있다고 했다.
  - [검색 요약만: The Nerd Stash 프리뷰] 「메타포 다음으로 좋아하는 UI」라는 호평.
- **비판** 
  - [열람: 접근성 리뷰] 메뉴 · HUD가 작은 글자 · 아이콘에 의존하고, 크기 조절은 자막만 된다. 흰 자막이 눈 덮인 배경에서 안 보인다. 캐릭터별 아이콘이 너무 작다. 고대비 모드 · 자막 배경 · 대화 기록을 요청했다.
  - [검색 요약만: Steam 토론] 장식 서체가 「보기엔 아름답지만 읽기는 어렵다」, 1080p TV에서 글자가 작다는 의견. 글자 크기를 키우는 비공식 모드가 있다.
- **배급사 표기 엇갈림**: Interface In Game은 505 Games, 검색 결과 다수는 Kepler Interactive로 적는다(실물판 유통 차이로 보이나 미확인).
- **화면 자료** [열람: Interface In Game 목록] 결과 화면, 캐릭터 선택, HUD, 로고, 인벤토리, 스킬 트리, 상점, 대화, 일시정지, 게임 오버, 튜토리얼 등.

| 항목 | 내용 |
| --- | --- |
| 장식 밀도 | 4/5 (테두리 장식 + 반투명 배경, 화면 밀도는 낮게) |
| 색 | 미확인(화면 확인 필요) |
| 서체 | 장식 세리프 계열(이용자 불만 기준), 서체명 미확인 |
| 대표 전환 | 미확인 |
| 칭찬받는 점 | 세계와 UI가 한 몸, 몰입 우선 |
| Civilight 대응 | **원고**: 쓰는 동안 장식을 거의 걷어 「화면을 글에 양보」 / **패널 · 시트**: 반투명으로 아래 화면과 이어지게(단, 글자 대비는 지킬 것) |

### 1.4 원신 · 폰타인 (HoYoverse, 4.0~, 2023) — **꼭 포함, 단 UI 전용 자료 없음**

**솔직한 판정: 폰타인 「UI」에 관한 1차 · 2차 자료를 찾지 못했다.** 확인된 건 지역 미술 방향뿐이다.
- [열람: 위키백과 영문] 산업혁명기 서유럽(주로 프랑스 · 영국)이 바탕이고, 스팀펑크 요소를 넣었다. 도시 건축은 **바로크 + 아르데코**다. 시계태엽 기계 「태엽 메카」, 시계 · 톱니가 흔하고, 브장송 대성당 천문시계를 참고했다. 수도에는 재판이 열리는 오페라 하우스가 있다. 야외 식생은 18세기 유럽 유화 속 식물을 참고했다. 음악은 르네상스~낭만주의, 생상스 · 포레 · 라벨, 유리 하모니카를 썼다.
- [열람: 공식 보도자료(gamespress)] 물 · 톱니 · 시계태엽을 바로크 양식과 합쳐 건물을 만들었다고 한다. 콘셉트 스케치 60여 점을 전시했다.
- [검색 요약만: HoYoLAB 게시글 · 스포츠키다] 벨에포크 파리를 많이 빌렸다는 **팬 · 매체 해석**이 있다. 공식 문구에서는 「벨에포크」「아르누보」를 확인하지 못했다 → **신뢰 낮음**.
- **재판 미니게임** [검색 요약만: 여러 공략] 4.0 「리니 재판」은 「반박」 단계(상대 주장에 맞는 증거 고르기)와 「논리 사슬」 단계로 나뉜다. 역전재판 · 단간론파와 비슷하다는 평이 많다. 화면 연출 상세는 미확인.
- **화면 자료**: Interface In Game에 원신 모바일 화면(업적 · 기록 · 캐릭터 기록 · 기원 · 로딩 · 상점 등)이 있다. 폰타인 시기 화면인지는 미확인.

| Civilight 대응 | **단서판 · 노드**: 「증거 고르기 → 주장 반박」의 2단 구조는 노드 연결 화면의 「주장 카드 + 근거 카드」 시안 재료. **위키**: 「태엽 · 물 · 바로크」처럼 지역마다 장식 세트 하나를 정하는 방식은 테마 플러그인(데이터) 단위와 맞는다 |
| --- | --- |

### 1.5 붕괴: 스타레일 (HoYoverse, 2023) — 휴대폰 메뉴 · 페나코니

- **휴대폰 = 메인 메뉴 허브** [열람: ludo.guide] 오른쪽 아래 휴대폰 아이콘으로 열린다. 캐릭터 · 가방 · 임무 · 지도 · 자료실 · 여정 기록(지난 이야기 다시 보기) · 설정 · 친구 · 우편 · 이벤트 · 합성 · 파견 등이 있다. 자주 쓰는 화면은 휴대폰 옆에 상황별 바로 가기로 놓는다. 빨간 점 · 숫자로 새 소식을 알린다.
- [검색 요약만: Siliconera 프리뷰] 원신보다 깔끔해 메뉴 탐색이 쉽다는 평.
- **서체** [열람: gcores 서체 분석 · 일부 내부 모순 있음 → 신뢰 낮음] 간체 중국어는 HYQiHei 65 + 라틴 · 숫자 DIN. 한 언어 안에서는 모든 글자 역할에 **같은 서체 하나**를 쓰고, 위계는 크기 · 색으로만 만든다. 기울임은 기계적 사선, 굵게는 별도 굵기가 아니다. 한국어는 「a드림고딕4 + DIN」으로 적혀 있다. 번체 서체 제작사 표기가 요약 안에서 엇갈려 확인이 필요하다.
- **페나코니** [검색 요약만] 재즈 에이지 · 광란의 20년대 · 고전 할리우드 미술. 꿈/현실 이중 세계. 팬 감상글 하나가 전환 연출을 역전재판에 비유했다(개인 의견). UI 전용 분석은 못 찾음.
- **화면 자료** [열람: Interface In Game] 로고, HUD, 캐릭터 목록 · 상세, 자료(Data), 지도, 여정 기록, 업적, 대화, 채팅 기록, 확인 창, 임무 기록 등.

| Civilight 대응 | **홈 · 패널**: 모든 시스템을 휴대폰 하나에 모으고 자주 쓰는 것만 밖으로 꺼내는 구조 → Civilight 앱 패널 바로 가기. **설정**: 「서체 하나 + 크기 · 색으로 위계」는 실버니아 디스플레이(제목 전용) + 본문 서체 하나 규칙과 맞는다. **원고 기록**: 「여정 기록」= 원고 되짚기 |
| --- | --- |

### 1.6 젠레스 존 제로 (HoYoverse, 2024) — 대비용

[열람: 위키백과 영문]
- 미래 도시인데 **레트로 · 아날로그 미학**이다. 2000~2010년대 폴더폰, 비디오 대여점, CRT TV가 나온다.
- **TV 모드(Array Mode)**: 탐색을 TV 화면 칸 격자로 보여 줬지만 부정적 반응 끝에 1.2(2024년 9월) 이후 단계적으로 걷혔다. Paste는 「지루하다」고 평했다.
- 파벌 「빅토리아 하우스키핑」은 빅토리아풍 집사 · 메이드에 호러 영화 문법을 섞었다(캐릭터 디자인).
- **교훈**: 세계 안 물건(TV)을 과업 화면으로 삼은 은유가 반복 과업을 느리게 만들면 버려진다. → Civilight의 「단서판」「서재 책장」 은유는 **겉모습**에만 쓰고, 목록 · 검색 · 편집 동작은 표준 그대로 둔다.

### 1.7 명일방주 (Arknights, Hypergryph, 2019) — 미니멀 산업 디자인 대비

[열람: 텐센트 게임학원 분석글(넷이즈 전재, 작성 연도 미확인)]
- **디에제틱 몰입**: 메인 화면은 PRTS 시스템에 원격 접속한 듯한 홀로그램 투영이다. 배터리 · 신호 · 시간 패널이 자이로에 따라 흔들려 깊이감을 준다. 터치 화면이라 디에제틱 표현에 한계가 있다는 점도 짚었다.
- **재질**: 마이크로소프트 Fluent 계열이다. 반투명(블러) 배경으로 층을 나누고, 아래에 이전 페이지가 있음을 보여 준다. 그림자 + 둥근 모서리 카드로 높이(중요도)를 나타낸다. 비네트로 시선을 중앙에 모은다.
- **전환이 계층을 줄인다**: 무관한 시스템 사이는 어두운 페이드, 챕터↔스테이지는 확대 · 축소다. 무거운 화면(기지)은 로딩 중 일러스트를 보여 기다림을 덜 느끼게 한다. **부가 시스템(출석 · 우편 · 설정)은 새 화면이 아니라 현재 화면 위 오버레이**로 띄운다. 오퍼레이터 화면은 대부분의 동작이 같은 「캔버스」 안에서 밀기 · 페이드 · 겹치기로 처리된다.
- **전역 내비 버튼**(왼쪽 위)으로 뒤로 가기를 반복하지 않고 어디든 이동한다. 재료 아이콘에서 획득처로 바로 가는 전역 연결이 있다.
- **서체(신뢰 낮음)**: 「세리프가 주를 이룬다」는 서술은 실제 게임 인상(산세리프 위주)과 어긋날 수 있어 확인이 필요하다. 후기 챕터 타이틀은 Trajan 계열 고전 서체로 자간을 조정했고, 기지 시스템엔 Bender 서체를 쓴다는 지적은 구체적이다.
- **질감**: 망점 · 노이즈 · 줄무늬로 산업 정체성을 만든다. 빛 효과는 실시간이 아니라 대부분 정적 텍스처다.
- **개선 제안(필자)**: 드래그에 반응하는 먼지 입자, 탭 외의 제스처(드래그 편성 · 다이얼 수량).
- (별도) 2026년 후속작 《엔드필드》의 UI 평론이 중국어 매체에 여럿 있다 [검색 요약만]. 원작 분석과 섞지 말 것.

| Civilight 대응 | **시트 · 패널**: 「부가 기능은 오버레이, 아래 층은 흐리게 보이기」를 기본 규칙으로. **전환 문법**: 형제 화면 = 페이드, 부모↔자식(서재→원고) = 확대 · 축소. **홈**: 전역 이동 버튼 하나 |
| --- | --- |

### 1.8 Project Moon — 라이브러리 오브 루이나 · 림버스 컴퍼니 · 로보토미 코퍼레이션

- **라이브러리 오브 루이나 (2021)** [열람: 위키백과 영문]
  - 도서관은 **열 개 층**이고, 각 층은 **한국십진분류법(KDC)** 분류(총류 · 역사 · 기술과학 · 문학 · 예술 · 자연과학 · 언어 · 사회과학 · 철학 · 종교)에 대응한다. 각 층마다 담당 사서가 있다.
  - 「손님」이 이기면 책을 가져가고, 지면 **책이 되어** 도서관 지식에 더해진다. 책을 태우면 장비 페이지가 나온다.
  - **책 등급**: 초록(페이퍼백) · 파랑(하드커버) · 보라(한정판) · 금(오브제 다르), 보유 한도 5 · 4 · 3 · 1.
  - **비판이 압도적**: 스위치판 글자가 「거의 읽을 수 없다」(Nintendo Life), 메뉴가 둔하고 투박하다, 정보가 과밀하다. 콘솔판 평가는 엇갈림~부정, PC판은 대체로 긍정.
- **림버스 컴퍼니 (2023)** [열람: 위키백과] 플레이어는 시계 머리의 관리자 「단테」로 버스 부서를 이끈다. 이야기는 「칸토」 단위 비주얼 노벨이다. UI 평가는 메타크리틱 이용자 평 · 집계 사이트 모두 「불친절한 UI/UX」 쪽이다 [검색 요약만]. 초기 UI의 위험 등급 색이 로보토미 코퍼레이션과 같았다는 TCRF 기록이 있다 [검색 요약만 · TCRF 직접 열람은 막힘].
- **팬 테마 「Ruined Library」(Obsidian, MIT)** [열람: 테마 페이지 · GitHub]
  - 따뜻한 검은 종이 배경, 양피지색 글자, **가는 금선**, 틀 있는 패널.
  - 제목 Cinzel(설치된 경우, SIL OFL) → 없으면 Optima · Palatino · Georgia, 본문 Palatino · Georgia. 웹 폰트를 내려받지 않는다.
  - 홈 메뉴 버튼: 모서리 꺾쇠 + 마름모 표식, 누르면 **금빛이 가로로 훑고 살짝 밀려 들어옴**. 키보드 초점 외곽선이 있고, 폰 폭에선 줄어들고, **동작 줄이기 설정이면 모션을 끈다**.
  - 게임 아트 · 로고 · 서체를 쓰지 않았다고 밝힘.

| Civilight 대응 | **서재**: 「분류 = 층」 은유(세계관 · 인물 · 장소 · 사건…을 층처럼), 책 등급 = 작품 상태(초안 · 정리본 · 완결 · 보관)에 대응해 볼 만함. 등급 색은 **작은 표식**으로만. **홈 메뉴**: 꺾쇠 + 마름모 + 금선 훑기(Ruined Library) = 「조용하게」 단계의 상한선 예시. **반면교사**: 작은 글자 · 정보 과밀 |
| --- | --- |

### 1.9 단서 · 법정 계열 — 눈물의 테미스 · (원신 재판) · Shadows of Doubt · The Operator

- **눈물의 테미스 (Tears of Themis, HoYoverse, 2020)** [열람: 위키백과 · 검색 요약]
  - 비주얼 노벨 본편 + **현장 조사**(증거 찾기, NPC 심문) + 챕터 끝 **법정**(증거 제시)으로 이뤄진다. 「토론」은 직감 · 논리 · 공감 속성의 카드 배틀이다.
  - [검색 요약만: 공략] 조사 화면의 「탐색」 버튼이 중요한 물건을 강조 표시한다. 증거는 「연결」 목록으로 엮고, 분석 단계에서 증언과 모순 단서를 대조한다. 진행도는 오른쪽 아래에 표시된다.
  - UI 미술 자료는 못 찾음.
- **Shadows of Doubt — 사건 파일 · 코르크판** [열람: 개발 블로그 4편, 2018]
  - 증거는 사건 파일 모양의 창이다. 창은 이동 · 크기 조절 · 최소화가 되고, 바탕화면 역할의 코르크판에 **꽂을 수 있다**.
  - **실**: 애니메이션으로 혐의가 흐르는 방향을, **색(흰색→빨강)**으로 혐의 강도를, **굵기**로 연결 신뢰도를 나타낸다.
  - 1초쯤 머무르면 작은 설명 팝업이 뜬다. 종이 바스락 · 도장 소리 같은 촉감형 소리. 목표는 「거의 의식하지 않게 되는 UI」.
- **The Operator** [열람: Game Developer] 수사 전체를 가짜 운영체제 UI로 전달한다. 데이터베이스가 진술을 반박하는 방식으로 단서를 숨긴다. MS-DOS풍 키보드 전용 구간이 있다.

| Civilight 대응 | **노드(단서판)**: 연결선에 의미 셋(방향 = 움직임 1회, 강도 = 색 농도, 확실성 = 실선 · 점선 또는 굵기). 강조색은 캐릭터 표식색 하나만. **위키**: 「탐색」 버튼 = 미연결 항목 강조. **토스트**: 도장 찍는 소리 · 모양은 「강하게」 단계 후보 |
| --- | --- |

### 1.10 제5인격 (Identity V, NetEase, 2018)

- [열람: 위키백과] 오레투스 장원, 기억을 잃은 탐정 오르페우스가 「일기」 등 기록을 읽어 과거 게임을 재구성한다. 2.0 이후 주인공은 기자 앨리스 드로스.
- [검색 요약만: 모에위키 · TV Tropes] 빅토리아 시대 배경 + 팀 버튼풍 고딕 미술.
- **UI 자체 자료는 못 찾음.** 「탐정이 일기를 읽어 사건을 재구성한다」는 구조는 Civilight의 원고 · 위키 관계와 닮았다.

### 1.11 명조: 워더링 웨이브 (Kuro Games, 2024)

- [검색 요약만] UI가 깔끔 · 직관적이라는 이용자 평(TapTap), 원신 UI를 많이 따랐다는 비판(Anime Corner), 아이템 메뉴 문구가 어색하다는 지적(Siliconera), UI 숨김 옵션 요청(GamingBolt).
- uxcel의 「명조 macOS 런처」는 **팬 콘셉트**이지 공식 UI가 아니다.
- 메뉴 모션의 1차 자료는 확보하지 못함.

### 1.12 할로우 나이트 (Team Cherry, 2017) — 지도 · 메뉴 장식

- [열람: 위키백과] 아리 깁슨의 손그림 스케치를 그대로 스캔해 엔진에 넣었다. **가장 큰 설계 난제가 지도 시스템**이었다고 한다(비밀을 드러내지 않으면서 좌절시키지 않기).
- [배경 지식] 지도 제작자 코르니퍼에게 지역 지도를 사고, 깃펜이 있어야 다녀온 길이 지도에 기록되며, 벤치에서 쉴 때 지도가 갱신된다. 위키 두 곳이 막혀 확인하지 못함.
- **화면 자료** [열람: Interface In Game] 시작 화면(영상), 지도, 인벤토리, 부적(Charms), 대화, 메인 메뉴, 게임 메뉴, 옵션, 프로필 선택, 휴식(영상) 등.

| Civilight 대응 | **위키 · 노드**: 「돌아다닌 기록은 쉬는 순간에 정서(淨書)된다」 → 편집 중엔 연필 상태, 저장 · 동기화 순간에 먹으로 확정되는 표현(「강하게」 후보). **메뉴 장식**: 가는 선 장식 + 넓은 여백 |
| --- | --- |

### 1.13 엘든 링 (FromSoftware, 2022) — 조용한 메뉴

- [열람: Interface In Game 목록] 메인 메뉴, 장비, 은총(Grace), 게임 내 메뉴, 레벨 업, 설정, 대장간, 메시지 읽기, 팁, 새 지역, 로딩 화면.
- [배경 지식] 반투명 검은 띠 위 가는 세리프, 금 · 회색 소량, 거의 정지한 전환. 분석 글은 검색 예산 소진으로 찾지 못함.

| Civilight 대응 | **설정 · 시트**: 「검은 바탕 + 가는 세리프 + 금은 선 하나」가 「조용하게」 단계의 기준선 |
| --- | --- |

### 1.14 블라스퍼머스 (The Game Kitchen, 2019)

- [열람: Interface In Game 목록] 대화, 수집품, 능력, 메인 메뉴, 옵션, 크레딧, 저장 선택, 세계 지도, 전승(Lore), 유물, 기도, 새 지역 · 물건 획득 알림.
- 장식 밀도 높은 종교 고딕 미술. UI 분석 1차 자료는 없음. 「전승」 오버레이(물건마다 짧은 설명문)는 위키 항목 미리보기에 대응.

### 1.15 GRIS (Nomada Studio, 2018)

- [열람: Interface In Game 목록] 메멘토(영상), 메인 메뉴, 일시정지, 설정, 종료 확인, 크레딧 등. 메뉴가 장면 그림 위에 거의 글자만 놓이는 극소 UI다([배경 지식]).

| Civilight 대응 | **원고 · 빈 화면**: 수채 번짐 같은 배경 위 글자 하나 — 빈 서재 · 첫 실행 화면 후보 |
| --- | --- |

### 1.16 엔더 릴리즈 (Adglobe · Live Wire, 2021)

- [열람: 위키백과] 끝나지 않는 비에 무너진 왕국을 다룬 다크 판타지 동화. 미술 · 분위기가 「쓸쓸하고 아름답다」는 호평을 받았다. 음악은 Mili(피아노 중심). UI 자료는 못 찾음(Interface In Game에도 없음).

### 1.17 빅토리아 3 (Paradox, 2022) — 「빅토리아 UI」의 정면 사례

- [검색 요약만: 개발 일지 30 「UI 개요」] 빅토리아 시대 상류층의 사치에서 영감을 받았고, 패널에 **아르누보 요소**를 넣었다. 장식은 **패널의 틀 · 테두리와 메뉴 제목이 있는 머리 띠에 집중**했다. 원문(포럼)은 로딩 실패로 못 엶.
- 교훈(요약 기준): 장식을 **틀과 제목에만** 몰아주고 내용 영역은 비워 둔다.

| Civilight 대응 | **시트 · 패널 · 카드**: 장식은 머리 띠(제목 줄)와 모서리에만, 본문은 장식 0 |
| --- | --- |

### 1.18 앱 · 웹 — 노트 앱 테마 (실제로 쓰이는 「빈티지 미학 앱」)

타로 · 일기 · 지도 앱 스토어 페이지와 Dribbble은 열지 못했다. 대신 **Obsidian 커뮤니티 테마**가 「노트 · 글쓰기 앱에 빅토리아 · 서고 · 스팀펑크 미학을 실제로 입힌 사례」로 가장 가깝고, 라이선스도 명확하다.

| 테마 | 확인 | 핵심 | 라이선스 |
| --- | --- | --- | --- |
| Ruined Library (ZombieAce) | [열람] | 1.8절 참조. 금선 · 꺾쇠 · 마름모, 금빛 훑기, 동작 줄이기 대응 | MIT |
| Scriptorium (SigiL) | [열람] | 종이 톤 따뜻한 바탕, 낮은 대비. 8가지 강조색을 「필사본 안료」로 바꾸되 **모두 글자 대비 4.5:1 이상**. 제목 밑 편집 괘선, Phosphor 선 아이콘, 장문 CJK 첫 줄 들여쓰기 | MIT |
| Steampunk Foundry (yuri55448) | [열람] | 밝은 황동(H1) · 황동(테두리) · 구리(H2) · 녹청(H3 · 링크). 콜아웃 = 계기판, 표 = 천공 테이프, 체크박스 = 다이얼, 폴더 = 리벳 구리 상자. 톱니가 스크롤에 따라 돈다. **성능 단계(고품질 · 균형 · 절전)와 배경 모션 총 스위치**가 있다 | 미확인 |
| Book and Quill (smit4450) | [열람] | 가죽 표지 · 쌓인 종이 단면 · 접힌 모서리, 폴더 = 상자(펼치면 열림). 픽셀 서체라 빅토리아와는 거리가 있음 | MIT |
| 이름만 확인 | [열람: 공식 테마 목록] | Gothic, Old World, Papyrus Nox, Vellum, Ink Paper, Antique Flowers, Ravenloft, Quest Journal, Lectern, Neutral Academia, Hogwarts Library, Ink Journal, Settled Ink, Inkstone, Book and Quill, Warm Paper, Carta Calda, Noir Void 등 | 각자 |

**교훈**: Steampunk Foundry처럼 모든 부품을 은유로 바꾸면 화려하지만 「장난감」에 가까워진다(Civilight 금지 항목). Scriptorium처럼 **장식은 종이 · 괘선 · 안료색 정도로, 대비 4.5:1을 지키는** 쪽이 시안 A에 맞는다. Steampunk Foundry의 **모션 총 스위치 + 성능 단계**는 그대로 가져올 만한 설정 구조다.

### 1.19 메뉴 디자인 일반론 (게임 개발 칼럼 2편)

- [열람: Game Developer 「메뉴 디자인을 통한 주제적 스토리텔링」] 메뉴를 「진짜 게임으로 가는 중립 관문」으로 두는 관행을 비판한다. 킬러7은 임무 선택을 1980년대 기록 카드로, 저장을 감시 테이프로 처리해 메뉴 동작 자체가 세계관을 말하게 했다. 단, 미로 같은 메뉴는 경계한다.
- [열람: Game Developer 「메인 메뉴가 곧 게임이다」] 메뉴를 첫 장으로 보고, 앞날을 예고하며, 살아 있게(모션 · 빛 · 소리) 만들고, 메뉴 안에서 가르치라고 권한다.
- → Civilight에서는 「저장 = 원고를 서고에 꽂는 것」「내보내기 = 봉랍 찍기」처럼 **동작 이름 · 확인 표현**에만 세계관을 입히는 정도가 적당하다(범위 · 사용성 원칙).

---

## 2. 비교표

장식 밀도: 1 = 거의 없음, 5 = 화면 전체가 장식. 확인 못 한 칸은 「미확인」.

| 사례 | 장식 밀도 | 주색 | 서체 | 대표 전환 | Civilight 대응 화면 |
| --- | --- | --- | --- | --- | --- |
| 메타포: 리판타지오 | 5 | 물감 다색 + 검정 (미확인) | 날카로운 세리프(NYT 묘사) | 글자 조립 · 물감 번짐 · 컷인 | 홈(상징 중심 배치), 세계관 입장 컷인 |
| 페르소나 5 | 5 | 빨강 · 검정 · 흰색만 | 미확인(흑백 글자) | 조커 모델이 메뉴 따라 움직임, 초기 요란한 애니 축소 | 테마 색 제한 원칙 |
| 클레르 옵스퀴르 | 4 | 미확인 | 장식 세리프(가독성 불만) | 미확인 | 원고(대화 중 UI 최소), 반투명 패널 |
| 원신 폰타인 | 미확인 | 미확인 | 미확인 | 미확인 | 단서판(반박 2단), 테마 장식 세트 |
| 붕괴: 스타레일 | 2 | 미확인 | HYQiHei + DIN, 한국어 a드림고딕4 (신뢰 낮음) | 미확인 | 홈 · 패널(휴대폰 허브), 서체 1종 위계 |
| 젠레스 존 제로 | 4 | 원색 · 강한 대비(위키 「선명한 색」) | 미확인 | TV 격자(폐기) | 반면교사: 은유가 과업을 방해 |
| 명일방주 | 2 | 흑백 + 경고색 강조 | Trajan(챕터 타이틀) · Bender(기지), 「세리프 위주」는 신뢰 낮음 | 페이드(무관) · 확대 · 축소(상하위) · 오버레이 | 시트 · 패널 · 전환 문법 |
| 라이브러리 오브 루이나 | 4 | 미확인 | 미확인(작은 글자 비판) | 미확인 | 서재(층 = 분류, 책 등급) |
| Ruined Library 테마 | 2 | 검은 종이 · 양피지 · 금선 | Cinzel / Palatino · Georgia | 금빛 훑기 + 밀려 들어옴, 동작 줄이기 시 정지 | 홈 메뉴 버튼 |
| 눈물의 테미스 | 미확인 | 미확인 | 미확인 | 미확인 | 위키(탐색 강조), 노드(연결 목록) |
| Shadows of Doubt | 3 | 코르크 · 종이, 실은 흰→빨강 | 비트맵 픽셀 서체 | 창 꽂기, 실 흐름 애니 | 노드(단서판) 선 문법 |
| 할로우 나이트 | 3 | 미확인 | 미확인 | 미확인 | 위키 · 노드(쉬는 순간 확정) |
| 엘든 링 | 1 | 검정 + 금 소량([배경 지식]) | 미확인 | 미확인 | 설정 · 시트 기준선 |
| 블라스퍼머스 | 4 | 미확인 | 미확인 | 미확인 | 위키 미리보기(전승) |
| GRIS | 1 | 미확인 | 미확인 | 미확인 | 빈 화면 · 첫 실행 |
| 빅토리아 3 | 4 | 미확인 | 미확인 | 미확인 | 시트 · 카드(장식은 틀 · 제목만) |
| Scriptorium 테마 | 1 | 종이 + 필사본 안료(대비 4.5:1) | IBM Plex Serif · Sans | 미확인 | 원고 · 위키 본문 |
| Steampunk Foundry 테마 | 5 | 황동 · 구리 · 녹청 | 사용자 지정 | 톱니 회전 · 증기 | 설정(모션 스위치 · 성능 단계)만 |

---

## 3. 이미지 · 영상 목록

모두 **링크만** 둔다(이미지를 저장소에 내려받지 않음). Interface In Game은 화면별 페이지 주소다. 직접 이미지 주소는 확인된 1건만 적었다.

**영상**: YouTube 분석 영상은 검색 예산 소진으로 **하나도 확보하지 못했다**. 확인된 발표 영상은 아래 GDC Vault 1건뿐이다(무료 표시, 재생 여부는 미확인).

| # | 주소 | 무엇이 보이나 |
| --- | --- | --- |
| 1 | https://gdcvault.com/play/1035332/From-Persona-to-Metaphor-ReFantazio | GDC 2025 이세 고지 발표 「페르소나에서 메타포로」 — 버린 초기안 다섯, 메인 메뉴 · 전투 결과 화면 의도. **결과 화면 구도 엇갈림을 여기서 확인** |
| 2 | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-inventory-2/ | 클레르 옵스퀴르 인벤토리(캐릭터 화면) |
| 3 | https://interfaceingame.com/wp-content/uploads/clair-obscur-expedition-33/clair-obscur-expedition-33-inventory-2.png | 위 화면의 원본 이미지 |
| 4 | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-skill-tree/ | 클레르 옵스퀴르 스킬 트리(반투명 배경 확인용) |
| 5 | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-pause/ | 클레르 옵스퀴르 일시정지 메뉴 |
| 6 | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-dialogue-2/ | 클레르 옵스퀴르 대화(UI 최소화 확인용) |
| 7 | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-result-screen/ | 클레르 옵스퀴르 결과 화면 |
| 8 | https://interfaceingame.com/games/clair-obscur-expedition-33/ | 클레르 옵스퀴르 전체 화면 목록(2쪽: …/page/2/) |
| 8a | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-main-menu/ | 클레르 옵스퀴르 메인 메뉴 |
| 8b | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-journal/ | 클레르 옵스퀴르 일지(원고 · 위키 대응 참고) |
| 8c | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-chapter/ | 클레르 옵스퀴르 장(章) 표지 화면(세계관 입장 컷 참고) |
| 8d | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-rest-point/ | 클레르 옵스퀴르 휴식 지점(원정대 깃발) |
| 8e | https://interfaceingame.com/screenshots/clair-obscur-expedition-33-settings/ | 클레르 옵스퀴르 설정 |
| 9 | https://interfaceingame.com/screenshots/honkai-star-rail-hud-5/ | 스타레일 HUD · 휴대폰 진입 |
| 10 | https://interfaceingame.com/screenshots/honkai-star-rail-travel-log/ | 스타레일 여정 기록 |
| 11 | https://interfaceingame.com/screenshots/honkai-star-rail-chat-log/ | 스타레일 채팅 기록(휴대폰 메시지) |
| 12 | https://interfaceingame.com/screenshots/honkai-star-rail-data/ | 스타레일 자료실 |
| 13 | https://interfaceingame.com/screenshots/honkai-star-rail-confirmation/ | 스타레일 확인 창(시트 · 대화상자 참고) |
| 14 | https://interfaceingame.com/screenshots/genshin-impact-mobile-archive/ | 원신 모바일 기록(위키 대응) |
| 15 | https://interfaceingame.com/screenshots/genshin-impact-mobile-character-archive/ | 원신 캐릭터 기록(인물 위키) |
| 16 | https://interfaceingame.com/screenshots/genshin-impact-mobile-loading/ | 원신 로딩 |
| 17 | https://interfaceingame.com/screenshots/hollow-knight-map/ | 할로우 나이트 지도 |
| 18 | https://interfaceingame.com/screenshots/hollow-knight-inventory/ | 할로우 나이트 인벤토리 |
| 19 | https://interfaceingame.com/screenshots/hollow-knight-main-menu/ | 할로우 나이트 메인 메뉴(가는 선 장식) |
| 20 | https://interfaceingame.com/screenshots/hollow-knight-start-game/ | 할로우 나이트 시작(영상) |
| 21 | https://interfaceingame.com/screenshots/hollow-knight-rest/ | 할로우 나이트 벤치 휴식(영상, 「쉬는 순간 확정」) |
| 22 | https://interfaceingame.com/screenshots/elden-ring-main-menu/ | 엘든 링 메인 메뉴 |
| 23 | https://interfaceingame.com/screenshots/elden-ring-menu-in-game/ | 엘든 링 게임 내 메뉴 |
| 24 | https://interfaceingame.com/screenshots/elden-ring-grace/ | 엘든 링 은총 메뉴 |
| 25 | https://interfaceingame.com/screenshots/blasphemous-lore/ | 블라스퍼머스 전승 오버레이 |
| 26 | https://interfaceingame.com/screenshots/blasphemous-main-menu/ | 블라스퍼머스 메인 메뉴 |
| 27 | https://interfaceingame.com/screenshots/blasphemous-world-map/ | 블라스퍼머스 세계 지도 |
| 28 | https://interfaceingame.com/screenshots/gris-main-menu/ | GRIS 메인 메뉴 |
| 29 | https://interfaceingame.com/screenshots/gris-memento/ | GRIS 메멘토(영상) |
| 30 | https://raw.githubusercontent.com/ZombieAce/Obsidian-Library-of-Ruina-Theme/refs/heads/master/img/preview1.png | Ruined Library 테마 미리보기 1 |
| 31 | https://raw.githubusercontent.com/ZombieAce/Obsidian-Library-of-Ruina-Theme/refs/heads/master/img/preview2.png | Ruined Library 테마 미리보기 2 |
| 32 | https://raw.githubusercontent.com/ZombieAce/Obsidian-Library-of-Ruina-Theme/refs/heads/master/img/preview3.png | Ruined Library 테마 미리보기 3 |
| 33 | https://github.com/ouatis/obsidian-scriptorium/raw/main/img/dark-window.png | Scriptorium 어두운 읽기 화면 |
| 34 | https://github.com/ouatis/obsidian-scriptorium/raw/main/img/promo-merged.png | Scriptorium 폰 + 데스크톱 |
| 35 | https://github.com/yuri55448/Steampunk-Foundry | Steampunk Foundry 저장소(README에 미리보기 이미지 다수) |
| 36 | https://github.com/smit4450/book-and-quill-theme/raw/main/screenshots/dark-book.png | Book and Quill 어두운 책 화면 |

---

## 4. Civilight에 옮길 원리

전제: 시안 A 「조용한 잉크」를 따른다 — 먹 흑백이 주색, 넓은 면은 먹, 강조색(보라 · 남보라 · 금 · 라일락 은)은 작은 표식으로만, 광택 · 장난감 느낌은 금지. 아래는 **시안 재료**이고, 반영은 시안 → 컨펌 → 반영 순서를 따른다.

### 4.1 조용하게 (기본값 후보)

| # | 원리 | 근거 사례 | 대응 화면 |
| --- | --- | --- | --- |
| Q1 | **색은 셋으로 묶는다.** 먹 · 종이 · 강조 하나. 캐릭터 강조색은 점 · 가는 선 크기에만 | 페르소나 5 색 제한, Scriptorium 안료색 4.5:1 | 전체 |
| Q2 | **장식은 틀과 제목 줄에만.** 본문 · 입력 영역은 장식 0 | 빅토리아 3(검색 요약), Ruined Library 틀 패널 | 시트 · 패널 · 위키 카드 |
| Q3 | **쓰는 화면은 비워 둔다.** 원고 편집 중엔 장식 · 크롬을 거의 걷는다 | 클레르 옵스퀴르 대화 중 UI 최소(신뢰 낮음), GRIS | 원고 |
| Q4 | **부가 기능은 오버레이, 아래 층은 흐리게 보이기.** 새 화면으로 보내지 않는다 | 명일방주 | 시트 · 설정 일부 · 패널 |
| Q5 | **전환은 화면 관계를 말한다.** 형제 = 짧은 페이드, 부모↔자식 = 확대 · 축소(서재→원고) | 명일방주 | 서재 · 원고 · 노드 |
| Q6 | **서체는 제목 하나 + 본문 하나.** 위계는 크기 · 색으로. 실버니아 디스플레이는 제목 · 표지에만, 작은 글자에는 금지 | 스타레일 서체 1종 운용, 클레르 옵스퀴르 · 루이나 가독성 비판 | 전체 |
| Q7 | **금은 선 한 줄.** 가는 금 괘선 · 모서리 꺾쇠 · 마름모 표식 정도까지 | Ruined Library, 엘든 링([배경 지식]) | 홈 메뉴 · 서재 머리 띠 |
| Q8 | **모션은 누를 때 한 번.** 상시 루프 금지, 동작 줄이기 설정이면 즉시 정지 | Ruined Library(동작 줄이기 대응), 페르소나 5 초기 애니 축소 | 버튼 · 토스트 |
| Q9 | **은유는 겉옷, 과업은 표준.** 서재 · 단서판은 보이는 모습일 뿐, 목록 · 검색 · 편집 동작은 평범하게 | 젠레스 TV 모드 폐기, 스타레일 휴대폰 허브 | 서재 · 노드 |
| Q10 | **글자 크기 · 대비 설정을 처음부터.** 장식 UI는 나중에 간소 모드를 넣기 어렵다 | 메타포 이세 인터뷰, 클레르 옵스퀴르 접근성 리뷰 | 설정 |

### 4.2 강하게 (테마 플러그인 · 특별한 순간 한정)

| # | 원리 | 근거 사례 | 대응 화면 |
| --- | --- | --- | --- |
| S1 | **상징 하나를 중심에.** 홈에 현재 세계관의 문장 · 인장 하나를 두고 메뉴를 그 둘레에 배치 | 메타포 메인 메뉴 | 홈 |
| S2 | **세계관 입장 컷인 1회.** 서재에서 작품을 열 때만 0.5초 안팎의 먹 번짐 · 표지 넘김 | 메타포 전투 진입 컷인, 아크나이츠 확대 전환 | 서재→원고 |
| S3 | **단서판 선 문법.** 방향(흐름 애니 1회) · 강도(먹 농도) · 확실성(실선 · 점선) | Shadows of Doubt | 노드 |
| S4 | **확정의 의식.** 저장 · 동기화 순간 연필선이 먹선으로 바뀌거나 봉랍이 찍힘 | 할로우 나이트 벤치 갱신([배경 지식]), Shadows of Doubt 도장 소리 | 위키 · 노드 · 토스트 |
| S5 | **층과 등급.** 서재를 분류별 「층」으로, 작품 상태를 책 등급(초안 · 정리본 · 완결 · 보관)으로 | 라이브러리 오브 루이나 | 서재 |
| S6 | **반박 카드.** 주장 노드 + 근거 노드를 짝지어 모순 표시 | 원신 재판, 눈물의 테미스 | 노드 · 위키 |
| S7 | **모티프마다 뜻을 정한다.** 예: 톱니 = 진행, 증기 = 동기화, 금선 = 확정. 뜻 없는 장식은 넣지 않는다 | 메타포(물감 = 감정, 선 = 생각) | 디자인 시스템 문서 |
| S8 | **모션 총 스위치 + 성능 단계.** 강한 테마일수록 설정에서 한 번에 끌 수 있어야 함 | Steampunk Foundry | 설정 |

### 4.3 하지 말 것 (이번 조사에서 확인된 실패 패턴)

- 양피지 · 톱니 같은 **흔한 시대 장식을 그대로** 쓰기 — 메타포가 같은 이유로 초기안을 버렸다.
- 메뉴마다 다른 레이아웃 · 프로그램 — 소규모 팀이 감당할 수 없다(메타포도 「귀찮다」고 인정).
- 장식 서체로 본문 · 작은 글자 쓰기 — 클레르 옵스퀴르 · 루이나 비판.
- 세계 안 물건(TV · 휴대폰 · 책장)을 **과업 자체**로 만들기 — 젠레스 TV 모드.
- 모든 부품을 은유로 바꾸기(체크박스 = 다이얼 등) — Steampunk Foundry는 화려하지만 시안 A의 「장난감 금지」에 걸린다.

---

## 5. 출처 표

| 출처 | 주소 | 상태 | 라이선스 · 비고 |
| --- | --- | --- | --- |
| Game*Spark GDC 2025 메타포 UI 세션 보도(일본어) | https://www.gamespark.jp/article/2025/03/21/150591.html | [열람] | 기사 저작권, 요지만 |
| gcores GDC 2025 메타포 UI 보도(중국어) | https://www.gcores.com/articles/196442 | [열람] | 감독 이름을 「Katsuhiro」로 오기 — 정확히는 하시노 가츠라 |
| GDC Vault 세션 소개 | https://gdcvault.com/play/1035332/From-Persona-to-Metaphor-ReFantazio | [열람] | 무료 표시 |
| 80.lv 하시노 메뉴 발언 | https://80.lv/articles/persona-director-says-making-stylish-ui-is-really-annoying/ | [열람] | 원 인터뷰는 The Verge(막힘) |
| The Star(NYT 전재) 다빈치 메뉴 기사 | https://www.thestar.com.my/tech/tech-news/2024/10/20/exuberant-video-game-menus-designed-with-da-vinci-in-mind | [열람] | 제목의 다빈치 언급은 본문 요약에서 설명 없음 |
| gameranx 메타포 UI 차별화(Eurogamer 재인용) | https://gameranx.com/updates/id/533158/article/metaphor-refantazio-team-worked-hard-to-make-games-ui-different/ | [열람] | 2차 보도 |
| GamesRadar 이세 고지 기사들 | https://www.gamesradar.com/games/jrpg/the-lead-ui-designer-on-metaphor-refantazio-had-never-designed-for-a-game-before-he-just-rolled-up-and-made-some-of-the-best-ui-ive-ever-seen-in-a-jrpg | [검색 요약만] | 본문 잘림 |
| PC Gamer 이세 접근성 발언 | https://www.pcgamer.com/games/rpg/persona-and-metaphor-refantazios-ui-designer-is-open-to-accessibility-options-for-players-who-find-the-stylish-menus-overstimulating-that-is-something-we-understand-well-need-to-work-on-and-provide-in-the-future | [검색 요약만] | 제목 · 부제만 |
| 위키백과 Metaphor: ReFantazio | https://en.wikipedia.org/wiki/Metaphor:_ReFantazio | [열람] | CC BY-SA |
| 위키백과 Persona 5 | https://en.wikipedia.org/wiki/Persona_5 | [열람] | CC BY-SA |
| 위키백과 Clair Obscur: Expedition 33 | https://en.wikipedia.org/wiki/Clair_Obscur:_Expedition_33 | [열람] | CC BY-SA |
| 클레르 옵스퀴르 시각 분석 블로그 | https://halabaojia.pages.dev/collection/20260317-clair-obscur-expedition-33-visual-design-analysis | [열람] · 신뢰 낮음 | 출처 불명 블로그 |
| PCGamesN 브로슈 · 페르소나 5 | https://www.pcgamesn.com/clair-obscur-expedition-33/persona-5-influence | [열람] | |
| TweakTown 클레르 옵스퀴르 UI | https://www.tweaktown.com/news/104172/clair-obscur-expedition-33s-stripped-back-ui-puts-immersion-first/index.html | [검색 요약만] · [막힘] | |
| 클레르 옵스퀴르 접근성 리뷰 | https://lizard-elephant-f8fx.squarespace.com/reviews/clair-obscur-expedition-33s-biggest-area-to-improve-accessibility | [열람] | 개인 리뷰 |
| Interface In Game 클레르 옵스퀴르 | https://interfaceingame.com/games/clair-obscur-expedition-33/ | [열람] | 화면 저작권은 각 개발사 |
| 위키백과 Fontaine (Genshin Impact) | https://en.wikipedia.org/wiki/Fontaine_(Genshin_Impact) | [열람] | CC BY-SA |
| 원신 아트 전시 보도자료 | https://www.gamespress.com/Genshin-Impact-Game-Art-Exhibition-Reveals-the-Making-of-Its-New-Fanta | [열람] | |
| HoYoLAB 폰타인 미술 게시글 | https://www.hoyolab.com/article/21024993 | [검색 요약만] · 신뢰 낮음 | 팬 게시글 |
| ludo.guide 스타레일 UI | https://www.ludo.guide/guide/honkai-star-rail/understanding-the-ui | [열람] | |
| gcores 스타레일 서체 분석 | https://www.gcores.com/articles/175983 | [열람] · 신뢰 낮음(요약 내부 모순) | |
| Interface In Game 스타레일 | https://interfaceingame.com/games/honkai-star-rail/ | [열람] | |
| Interface In Game 원신 모바일 | https://interfaceingame.com/games/genshin-impact-mobile/ | [열람] | |
| 위키백과 Zenless Zone Zero | https://en.wikipedia.org/wiki/Zenless_Zone_Zero | [열람] | CC BY-SA |
| 텐센트 게임학원 명일방주 UI 분석(넷이즈 전재) | https://m.163.com/dy/article/EL89O4QK0526DPBA.html | [열람] · 서체 부분 신뢰 낮음 | |
| 위키백과 Library of Ruina | https://en.wikipedia.org/wiki/Library_of_Ruina | [열람] | CC BY-SA |
| 위키백과 Limbus Company | https://en.wikipedia.org/wiki/Limbus_Company | [열람] | CC BY-SA |
| Ruined Library 테마 | https://community.obsidian.md/themes/ruined-library · https://github.com/ZombieAce/Obsidian-Library-of-Ruina-Theme | [열람] | MIT, Cinzel은 SIL OFL |
| 위키백과 Tears of Themis | https://en.wikipedia.org/wiki/Tears_of_Themis | [열람] | CC BY-SA |
| Shadows of Doubt 개발 블로그 4 | https://colepowered.com/?p=33958 | [열람] | |
| Game Developer — The Operator | https://www.gamedeveloper.com/design/the-operator-is-a-crime-solving-game-delivered-entirely-with-ui | [열람] | |
| 위키백과 Identity V | https://en.wikipedia.org/wiki/Identity_V | [열람] | CC BY-SA |
| 위키백과 Hollow Knight | https://en.wikipedia.org/wiki/Hollow_Knight | [열람] | CC BY-SA |
| Interface In Game 할로우 나이트 · 엘든 링 · 블라스퍼머스 · GRIS | https://interfaceingame.com/games/hollow-knight/ 외 3 | [열람] | |
| 위키백과 Ender Lilies | https://en.wikipedia.org/wiki/Ender_Lilies:_Quietus_of_the_Knights | [열람] | CC BY-SA |
| 빅토리아 3 개발 일지 30 UI 개요 | https://forum.paradoxplaza.com/forum/developer-diary/victoria-3-dev-diary-30-user-interface-overview.1507166/ | [검색 요약만] · [막힘] | |
| Obsidian 커뮤니티 테마 목록 | https://raw.githubusercontent.com/obsidianmd/obsidian-releases/master/community-css-themes.json | [열람] | |
| Scriptorium 테마 | https://github.com/ouatis/obsidian-scriptorium | [열람] | MIT |
| Steampunk Foundry 테마 | https://github.com/yuri55448/Steampunk-Foundry | [열람] | 라이선스 종류 미확인 |
| Book and Quill 테마 | https://github.com/smit4450/book-and-quill-theme | [열람] | MIT |
| Game Developer — 메뉴 디자인 주제적 스토리텔링 | https://www.gamedeveloper.com/design/thematic-storytelling-through-menu-design | [열람] | |
| Game Developer — 메인 메뉴가 곧 게임 | https://www.gamedeveloper.com/design/setting-the-tone-main-menus-are-the-game | [열람] | |

---

## 6. 저작권 표기

- 이 문서의 게임 화면 · 아트 · 로고에 대한 권리는 각 개발 · 배급사(ATLUS/SEGA, Sandfall Interactive, HoYoverse, Hypergryph, Project Moon, NetEase, Kuro Games, Team Cherry, FromSoftware, The Game Kitchen, Nomada Studio, Adglobe · Live Wire, Paradox Interactive, ColePowered Games 등)에 있다. 이 문서는 **링크와 의역 요지만** 싣고 이미지를 복제하지 않는다.
- 기사 · 블로그 내용은 요약 도구를 거친 **의역**이며 직접 인용이 아니다.
- Obsidian 테마의 코드 · 이미지는 각 저장소 라이선스(MIT 등)를 따른다. Civilight에 코드를 가져올 일이 생기면 저장소 라이선스 파일을 다시 확인하고 `research/`에 기록한다. Cinzel 서체는 SIL Open Font License.
- 위키백과 내용은 CC BY-SA 4.0이다(요지만 옮김).
