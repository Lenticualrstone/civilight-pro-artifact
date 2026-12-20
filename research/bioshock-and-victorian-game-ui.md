# 바이오쇼크 인피니트와 빅토리아 · 스팀펑크 계열 게임 UI — 참고안 조사

- **작성일**: 2026-12-20
- **요청 맥락**: 《실버 팰리스》 인터페이스를 주 모티브로 하는 Civilight 개편. 사용자가 같은 계열 참고로 《바이오쇼크 인피니트》를 들었다. 이 문서는 그 **같은 계열 게임**의 UI · 그래픽 디자인 · 모션을 모은 것이다. 실버 팰리스 자체는 `silver-palace-ui.md` · `sp-typography.md` · `sp-player-reception.md`를 본다.
- **범위**: 바이오쇼크 인피니트(중심), 바이오쇼크 1 · 2, 프로스트펑크(필수), 선리스 스카이 · 선리스 시 · 폴른 런던, 디스아너드 1 · 2, P의 거짓, 블러드본, 디 오더: 1886, 셜록 홈즈 챕터 원, 대역전재판, 레이튼 교수, 제5인격.
- **아직 조사 단계다.** 디자인 결정은 없다. 마지막 「Civilight에 옮길 원리」는 제안이며, 시안 → 컨펌 → 반영 순서를 따른다.

## 표기 규칙

| 표기 | 뜻 |
| --- | --- |
| **[열람]** | 이번에 본문을 직접 열어 확인함 |
| **[검색 요약만]** | 검색 결과 요약으로만 봄. 본문은 확인 못 함 |
| **[막힘]** | 403 · 401 · 402 · 404 응답으로 본문을 못 엶 |
| **신뢰 낮음** | 학생 과제 · 팬 사이트 · 조사자 사전 지식 등 1차 근거가 아님. **시안 전에 영상 · 실물로 확인 필요** |
| (사전 지식) | 이번 조사에서 출처를 못 찾고 조사자 기억에 기댄 내용. 모두 신뢰 낮음 |

- **이미지는 하나도 직접 보지 않았다.** 「무엇이 보이는지」는 모두 원문 캡션 · 대체 텍스트 · 파일 이름에서 옮겼다.
- 직접 인용은 15단어 미만으로 한 번만 썼고(프로스트펑크 2), 나머지는 한국어로 풀어 썼다.
- 아래 16.2 표의 「근거」 칸 번호는 **14절 출처 표 번호**다. 이미지는 「이미지 n」으로 따로 적었다.

## 조사 한계 (먼저 읽기)

- **웹 검색 한도가 작업 중간에 바닥났다**(여러 작업자가 함께 쓰는 한도). 그 뒤로는 이미 아는 주소만 열었다. 레딧 · 유튜브 댓글 · 아트스테이션 포트폴리오 검색은 **하지 못했다**.
- **막힌 곳**: Game UI Database(사이트 전체 403), Fonts In Use(403), 바이오쇼크 팬덤 위키(402), madegooddesigns(401), Unreal Engine 개발자 인터뷰(403), StrategyWiki · TechRaptor · WeGotThisCovered(403).
- **Interface In Game에는 바이오쇼크 · 바이오쇼크 인피니트 · 셜록 홈즈 · 선리스 항목이 없다.** 프로스트펑크 · 디스아너드 2 · P의 거짓 · 블러드본만 있다.
- tcrf.net의 바이오쇼크 인피니트 문서는 내용 대신 AI 대상 지시문이 섞인 페이지를 돌려줬다. 지시는 따르지 않았고 자료로도 쓰지 않았다.
- 2K 공식 매뉴얼(엑스박스 원판 PDF)은 본문 텍스트를 뽑아 HUD 항목 이름을 확인했다. 그림은 보지 못했다.

---

## 0. 핵심 발견 요약

1. **바이오쇼크 인피니트 HUD는 「작고 흩어진」 HUD다.** 공식 매뉴얼의 HUD 항목은 일곱 개다: 체력 · 실드, 선택한 바이거, 솔트, 선택한 무기, 탄약, 조준점, 피격 방향 표시. 솔트 막대는 **눈금 한 칸이 바이거 1회**다. 전작보다 크게 줄였지만 「전투 중에 읽기 어렵다, 세 모서리에 흩어져 시선을 빼앗는다」는 비판이 있다. 화면 꾸밈은 HUD가 아니라 **세계(포스터 · 간판 · 자판기 · 병 라벨)**에 몰려 있다.
2. **인피니트의 미술 방향은 「1912년 7월 4일」이다.** 1893 시카고 만국박람회, 미국 예외주의, 1900년 전후 뉴욕 거리 사진(간판 · 교통 · 옷차림), 시어스 카탈로그, 영국 1차대전 모병 포스터를 참고했다. 처음엔 아르누보로 갔다가 「랩처와 너무 비슷하고 답답해서」 밝은 쪽으로 틀었다.
3. **선리스 스카이 UI 개편(2018)이 Civilight에 가장 직접 맞는 본보기다.** 버튼을 지우고 **색 · 들여쓰기 · 구분선**으로 누를 곳을 알렸다. 팔레트를 줄이고 **밝은 색은 상호작용과 중요 지점에만** 썼다. 읽기 패널은 가운데에 두고 사이드 패널은 옆에 붙였으며, 지난 글을 다시 볼 수 있는 로그를 더했다. 서체는 Vollkorn.
4. **프로스트펑크는 「원」이 디자인 언어다.** 발전기를 중심으로 도시 · 길 · 열 구역이 동심원이고, UI도 큰 원 둘레에 작은 원을 단 방사형 허브다. 후속작 쪽 표현으로는 원이 「거의 신성하다」. 라디얼 메뉴를 열면 **시간이 멈추고 HUD는 흐린 배경 뒤로 숨는다**. 2편에서는 굵은 선의 기계 바퀴와 닳은 질감에 **금색을 대비색**으로 썼다.
5. **같은 계열 게임들은 서로를 참고한다.** P의 거짓 아트 디렉터는 영향작으로 바이오쇼크와 디스아너드를 꼽았다. 핵심어는 「기묘하지만 아름답다」, 스스로 붙인 장르 이름은 「벨 에포크 펑크」다. 디스아너드는 스팀펑크라는 꼬리표를 피하고 그림쇼 · 도레 · 카날레토 같은 회화와 판화를 참고했다.
6. **비판받는 지점이 공통으로 보인다.** 반입체(세미 3D) 버튼 · 과한 장식 프레임 · 화면 가운데를 덮는 큰 표시는 「싸 보인다 · 몰입을 깬다 · 산만하다」는 평을 받았다. 칭찬은 **절제 + 세계관 소재 한 겹**에 모인다. 예: 디스아너드 2의 로딩 화면과 UI 설정, 선리스 스카이의 평면화. (블러드본 메뉴의 수수함도 흔히 꼽히지만 이번엔 출처를 못 찾았다 — 신뢰 낮음.) Civilight 사용자가 「과하다」며 거절해 온 방향과 같다.
7. **추리 · 사고 공간 UI는 문서 근거가 얇다.** 대역전재판 「추리 대결」은 호평, 셜록 홈즈 챕터 원 「마인드 팰리스」는 위키에 설명이 없었다. 프로스트펑크 「법전」은 법이 연쇄로 이어지는 체계이고(위키 [열람]) 화면 · 전환 영상이 Interface In Game에 있다. 화면이 나무 모양인지는 **추정**이며, 그렇다면 **노드(추리 보드)**와 형태가 가깝다. 영상 확인이 필요하다.

---

## 1. 바이오쇼크 인피니트 (Irrational Games · 2K, 2013)

### 1.1 HUD — 화면 배치

- **[열람: 2K 공식 매뉴얼 PDF 텍스트]** HUD 절의 번호 목록은 1 체력 · 실드 표시, 2 선택한 바이거, 3 솔트 표시, 4 선택한 무기, 5 탄약, 6 조준점, 7 피격 표시다. 솔트는 바이거를 쓸 때 줄고 **막대의 눈금 하나가 바이거 1회**다. 따로 「현재 목표」와 길 안내(Nav Aid) 버튼이 있다. 조작표에서 「바이거 바꾸기」 버튼을 누르면 바이거가 바뀌고, 누르고 있으면 **라디얼 바이거 메뉴**가 열린다(바이거 발사는 별도 버튼).
- **[열람: gurusability 블로그, 2014, 신뢰 중간 — 개인 사용성 블로그]**
  - 1 · 2편보다 UI를 크게 줄여서 막대가 모두 작아졌다.
  - 바이거 아이콘은 왼쪽 아래, 장착 무기는 오른쪽 아래, 탄약은 무기 옆이다. 체력 · 실드 · 솔트 막대는 서로 떨어져 있고 솔트가 특히 멀다.
  - **색**: 실드가 살아 있을 때는 **밝은 노랑**, 체력은 **짙은 빨강**이다. 막대 왼쪽 아이콘이 지금 깎이는 자원을 가리키고, 그 막대에 강조가 들어간다.
  - **피격 연출**: 실드가 맞으면 **노란 유리가 깨지는 효과**가 나온다(매번은 아님). 체력이 깎이면 **화면 가장자리가 붉어지며 흐려진다**. 공격 방향은 화면 가운데 나침반에 **붉은 호**로 뜬다.
  - **비판**: 작아서 전투 중에 읽기 어렵다. 세 모서리에 흩어져 시선이 화면 가운데를 떠난다. HUD 크기 조절 옵션이 없다. 좋은 예로는 **디스아너드의 넓은 UI 설정**을 들었다.
- **[열람: New School 학생 포트폴리오, 신뢰 낮음]** 체력과 솔트가 왼쪽 위에 있다고 적었다. 다만 같은 글에 바이오쇼크 1의 머리 그림 · 해킹 화면 · 아르데코 설명이 섞여 있어 **인피니트 설명인지 불분명하다.**
- **충돌(정리 안 됨)**: gurusability는 막대들이 **서로 다른 모서리에 흩어지고 솔트가 특히 멀다**고 했다. New School 글은 체력 · 솔트가 **함께 왼쪽 위**, 탄약이 왼쪽 아래라고 했다. 두 글이 맞지 않는다. 매뉴얼은 항목 이름만 있고 그림 위치는 텍스트로 뽑히지 않았다. **게임 영상으로 확정할 것.**

### 1.2 바이거 휠 · 메뉴

- **[열람: gurusability]** 바이거 선택 휠을 열면 **게임이 멈춘다.** 그래서 같은 방식이 콘솔 · PC 둘 다에서 통한다. PC는 숫자키로도 바꾼다.
- **[열람: 매뉴얼 텍스트]** 시작 메뉴 항목은 게임 시작 · 옵션 · 애드온 · 제작진이다. 난이도는 쉬움 · 보통 · 어려움 · 「1999 모드」다. 일시정지에서 저장 · 불러오기 · 게임플레이 메뉴로 간다.
- **[검색 요약만: PCGamesN]** ESC 메뉴에 화면 모드 · 해상도 · 프레임 · 밝기 · HUD 표지 옵션이 있다.
- 메인 메뉴 · 로딩 화면 · 일시정지의 시각 연출(구름 · 컬럼비아 풍경 등)은 **글로 된 근거를 찾지 못했다**. 영상 확인이 필요하다.

### 1.3 미술 방향

- **[열람: Engadget, 2011, 리드 아티스트 Shawn Robertson 인터뷰]**
  - 처음엔 **아르누보**(그의 표현으로 어둡고 유기적인 양식)로 갔다. 초기 맵은 랩처나 다름없었고 구름도 초록빛이 돌아 답답했다.
  - 그래서 구름을 밀어내고 **1893 시카고 만국박람회 · 미국 예외주의 · 디즈니랜드 「메인 스트리트 USA」**에서 낙관을 가져왔다. 이 시대의 희망찬 분위기를 이야기에서 뒤집으려는 의도다.
  - **1900년 전후 뉴욕 거리 사진**에서 간판 · 교통 · 사람 · 옷을 연구했다. 그대로 베끼지 않고 고쳐 썼다.
  - 원칙은 「형태를 위한 형태」를 피하고, 방 하나가 더 큰 공간과 역사를 암시하게 하는 것이다.
- **[열람: 위키백과 「Development of BioShock Infinite」]**
  - 1893 시카고 만국박람회가 이야기와 컬럼비아 디자인에 큰 영향을 줬다. 열린 하늘 덕분에 전작보다 **훨씬 밝은 색**을 쓸 수 있었다.
  - 미술 콘셉트의 한 줄 요약은 「1912년 7월 4일」이다. 뮤지컬 《뮤직 맨》 · 《세인트루이스에서 만나요》 같은 밝음을 쓰되, 《샤이닝》 · 《블루 벨벳》에서 섬뜩함을 빌렸다.
  - 1906 샌프란시스코 지진 전후 사진과 **시어스 · 로벅 카탈로그**를 참고했다.
  - 컬럼비아 선전물의 상당 부분은 **영국 1차대전 모병 포스터**에서 왔다.
  - 엘리자베스 의상은 멀리서도 알아보게 단순한 색으로 만들었다.
  - **체력 관련 효과음과 퀘스트 획득음은 1편 것을 그대로 썼다.** 플레이어가 이미 그 뜻을 알기 때문이다. Civilight에 주는 교훈: 익숙한 신호음 · 모션은 바꾸지 않는다.
  - 아트 디렉터는 Nate Wells였고 2012년 8월 떠난 뒤 1편 아트 디렉터 Scott Sinclair가 이었다. 매뉴얼 제작진 목록에도 Scott Sinclair가 아트 디렉터로 올라 있다 [열람].
- **[검색 요약만: Game Informer 2011 인터뷰]** Nate Wells는 아르누보가 건축이 아니라 **장식 미술**이라 드물지만 아름답다고 말했다. 역사에서 게임 개념이나 시각적 실마리를 끌어낼 수 있는 것만 골랐다고도 했다.
- **[열람: Alternative Magazine, 콘셉트 아티스트 Ben Lo 인터뷰]** 1900년대 초 미국 사진, 1893 만국박람회, 프라하 국립박물관 건축을 참고했다. 그가 공개한 핀크턴 포스터는 그 시대 광고 · 포스터를 서툴게 흉내 낸 창작이라고 직접 말했다.

### 1.4 선전 포스터 · 광고 · 자판기 · 바이거 병

- **[열람: 매뉴얼 텍스트]**
  - 자판기 이름이 곧 그래픽 정체성이다: 「Dollar Bill」, 「Veni! Vidi! Vigor!」, 「Minuteman's Armory」, 그리고 기어 자판기. 이름 자체가 광고 문구 말투다.
  - 바이거 절 머리에는 핀크 제조사 광고 문구를 달았다. 매뉴얼마저 **세계관 속 광고 말투**로 쓴 셈이다.
- **[검색 요약만: GamesRadar · 크리에이티브 언컷 · 팬덤 위키 요약]**
  - 세계관 속 광고(바이거 광고, 연발 소총 광고 등)는 Irrational의 **Mike Swiderek**이 그렸고, 창시자(Founder) 선전 포스터는 **Jorge Lacera**(뒤에 리드 콘셉트 아티스트)가 그렸다.
  - 벽화 · 포스터 일부는 외부 업체 **West Studio**가 맡았다.
  - Game Informer 2010년 10월호 표지는 20세기 초 잡지 양식으로 Robb Waters가 그렸다(위키백과 [열람]).
  - GamesRadar 「포스터와 선전물」 기사 본문은 열리지 않았다 [막힘: 메뉴만 반환].
- **[열람: 크리에이티브 언컷 갤러리 목록]** 공식 포스터의 제목이 확인된다: 전쟁 선전, 「Columbia Calls You」, 「Protect Columbia」, 「Weapons for Liberty」, 송버드, 스카이훅, 「Murder of Crows」(바이거), 「Bucking Bronco」(바이거), 롤스턴 화기, 가족 포스터. 바이거 광고와 체제 선전이 **같은 포스터 문법**을 쓴다.
- **[검색 요약만]** 바이거 병 디자인 과정은 Mauricio Tejerina(매뉴얼 제작진에 콘셉트 아티스트로 있음 [열람])의 아트스테이션에 있다고 한다. 실물 한정판 병 포장은 Zoe Brookes(매뉴얼 마케팅 그래픽 디자이너 [열람])가 맡았다는 보도가 있다.
- **(사전 지식 · 신뢰 낮음)** 바이거 병은 아르누보 곡선 유리병에 바이거마다 색이 다른 액체와 장식 라벨을 둔다. 포스터는 석판화풍 평면 색면, 리본 배너, 별 · 독수리 · 성조기 모티프, 굵은 세리프 · 슬랩 · 장식 대문자를 쓴다. **영상 확인 필요.**

### 1.5 보이소폰 · 키네토스코프

- **[열람: 매뉴얼 텍스트]** 목차에 「보이소폰」 · 「키네토스코프」 절이 있다. 키네토스코프 절의 머리 문구는 「보고 배워라」 정도의 뜻이다. 보이소폰은 따로 다시 듣기 버튼이 있다.
- **[막힘: 팬덤 위키 402]** 시각 연출 세부는 확인하지 못했다.
- **(사전 지식 · 신뢰 낮음)** 키네토스코프는 손잡이를 돌리는 들여다보기 상자로, 세피아 톤의 깜빡이는 무성 영화 같은 짧은 필름이 나온다. 보이소폰은 축음기 모양의 음성 기록이고, 재생 중 화면 구석에 자막이 뜨며 일시정지 메뉴에서 목록으로 다시 듣는다. 둘 다 **「정보를 세계 속 기계로 감싸는」 디제틱 장치**다.

### 1.6 서체

- **확인된 사실 없음.** Fonts In Use는 [막힘]이다. 로고가 Century Gothic 계열이라는 말은 팬 사이트의 「아마도」 수준이다 [검색 요약만 · 신뢰 낮음]. 대체 무료 서체(Limelight, Poiret One 등) 추천도 팬 사이트 의견이다.
- Civilight는 이미 실버 팰리스 계열 디스플레이 서체(사용자 제공 SilverniaDisplay)를 쓴다. 이 문서의 서체 조언은 「위계 · 쓰임」에 한정한다.

### 1.7 UI 담당

- **[검색 요약만: MobyGames 엑스박스 360 제작진]** Irrational 사용자 인터페이스 팀은 UI 프로그래머 2명, UX 디자이너 Joshua M. Davis, UI 아티스트 Michael Swiderek이다. 광고 그림도 Swiderek이 그렸다는 보도(GamesRadar, 역시 [검색 요약만])와 합치면 **세계 속 광고와 화면 UI를 같은 사람이 맡았을 수 있다.** 두 근거 모두 본문 미확인이라 **추정**으로만 둔다.
- **[열람: 매뉴얼 텍스트 추출본]** 엑스박스 원판 매뉴얼 제작진에서는 Swiderek 이름과 Irrational UI 팀 항목을 찾지 못했다(추출 누락 가능). 대신 다른 협력 스튜디오 쪽 「사용자 인터페이스 팀」(시니어 UI 아티스트 1명)과 「추가 UI」 2명이 있다.

### 1.8 평가

- **좋다는 평**: 시각 디자인 · 미술 방향은 출시 당시 크게 호평받았다(위키백과 [열람]). 「컬럼비아 때문에 시리즈 중 최애」라는 평도 있다(gurusability [열람]).
- **나쁘다는 평**: HUD가 작고 흩어졌으며 크기 조절이 없다(gurusability). 실드 재생 방식은 전투를 평범한 엄폐 사격으로 만들었다는 비판을 받았다(Kotaku · Gameranx [검색 요약만]). 바이거 표시가 어긋난다는 지적도 있으나, 입체 3D 화면 리뷰(MTBS3D [검색 요약만])라 일반 화면 이야기인지 불분명하다.

---

## 2. 바이오쇼크 1 · 2 (랩처, 아르데코)

- **[열람: 팰머스 대학 학생 「Redesigning Rapture」 과제 연재, 2022, 신뢰 낮음 — 학생 분석이지만 원본 캡처 캡션이 정확함]**
  - **체력 · EVE 막대**: 위 막대가 아래보다 길게 나온 **엇갈린 배치**다. 과제는 이를 살리고 끝을 45도로 자르고 반쪽 마름모로 장식했다. **마름모 · 각진 선**을 아르데코의 핵심으로 봤다.
  - **적 체력**: 화면 위쪽 가운데의 **큰 초승달**이다. 과제는 게임에서 가장 산만한 표시 중 하나라고 비판했다.
  - **줍기 안내**: 위치와 구성은 좋지만 **너무 크고 반입체라 몰입을 깬다**는 평이다. 색 구분은 회복 빨강 · EVE 파랑 · 돈 갈색이다.
  - **새 목표 알림**: 과제는 글자 위에 **꽉 찬 마름모 하나**를 얹어 시선을 고정했다.
  - **해킹**: 매우 양식화된 반입체 화면이다. 위에 강화제, 아래 버튼 묶음, 오른쪽에 돈이 있다. 「재미없고 경험에서 끌어낸다」, 난이도 막대가 모호하다는 비판이다.
  - **무기 선택**: 엄지스틱에 맞는 라디얼이고 잘 동작한다. 다만 아이콘이 커서 휠 안이 비어 보인다.
  - **불러오기**: 저장 시각 · 레벨 · 자동저장 여부를 보여 줘 정보가 좋다는 평이다. 반면 둥근 반입체 버튼은 낡았다고 봤다.
  - **일시정지**: UI 묶음이 너무 많다. 건물 실루엣을 검게 오려 대비를 높인 판은 「싸 보인다」는 평이다.
  - **[검색 요약만: 같은 연재 10주차]** 1편 화면 하나(메인 메뉴 또는 로딩)가 **필름 사진처럼 꾸민 질감(스큐어모피즘)**이라 살릴 가치가 있다고 봤고, 메인 메뉴는 로고가 가운데라는 평이다. 어느 화면 이야기인지는 본문으로 확인하지 못했다.
  - **로딩(과제의 원칙)**: 들어갈 장소의 그림 + 장소 이름 + 짧은 설명을 넣고, 설명은 그 구역의 방송 광고 문구로 채워 몰입을 지킨다. 영화처럼 위아래를 레터박스로 가리고, 진행 막대는 오른쪽 아래에 둔다. 참고작은 **디스아너드 2 로딩 화면**과 FF15다.
  - 과제가 인용한 이론: Omer Younas GDC 2018 「AAA UI의 아트 디렉션」(게슈탈트 묶기, 한 화면 UI 묶음 7개 이하). [검색 요약만]
- **[열람: SUPERJUMP]** 랩처의 아르데코는 **쇠락과 짝을 이룬다.** 화려함이 무너지는 모습 자체가 객관주의 비판이다. 아르데코 UI는 낙관 · 혁신 이미지(문명 5), 도금 시대 불평등 풍자(아우터 월드)에도 쓰인다.
- **[열람: WhatCulture]** 랩처는 아르데코에 스팀펑크 몇 점을 더했다. 크라이슬러 빌딩 · 후버 댐 · 엠파이어 스테이트 빌딩을 참고했고, 「기능과 화려함」의 규칙을 따른다.
- **(사전 지식 · 신뢰 낮음)** 플라스미드 광고는 1950년대 잡지 광고풍(웃는 인물 + 과장된 문구)이다. 자판기 「Circus of Values」는 광대 얼굴과 서커스 간판 글씨, 유전자 강화 자판기 「Gatherer's Garden」은 아르데코 금속 장식이다. 해킹은 **파이프 잇기 퍼즐**이다. **영상 확인 필요.**

---

## 3. 프로스트펑크 1 · 2 (11 bit studios) — 필수

- **[열람: Xbox Wire 2019, 리드 디자이너 Kuba Stokalski]**
  - 발전기가 생존의 중심이라 도시가 발전기 둘레에 지어진다. 큰 분화구, 동심원 건물, 원형 길, 방사형 열 구역이 있다.
  - 콘솔판 UI는 이 원형 철학에서 처음부터 다시 만들었다. 주 메뉴 「커맨드 허브」는 **큰 원 하나 + 둘레의 작은 원들**이고, 작은 원이 도시 정보 같은 다른 탭으로 이어진다. 건물 분류(의료 · 석탄 · 주거)도 각자 원 위에 있는 하위 메뉴다.
  - 목표는 게임 시각 디자인과 UI의 **일관성**, 그리고 중요한 선택지를 엄지가 닿는 곳에 두는 것이다.
- **[열람: Game Developer, 콘솔 이식 글(작성자 이름 미확인)]**
  - 조작 방식을 다섯 가지쯤 시험했지만 다 실패했다. 이후 **활동 중심 설계**로 바꿨다. 짓기 · 법 · 연구 · 배치 같은 단순 활동이 게임의 약 80%를 차지하기 때문이다.
  - 왼쪽 트리거는 전역 행동(짓기 · 연구 · 법 통과 · 알기), 오른쪽 트리거는 고른 건물의 맥락 행동이다. 모든 선택 패널을 **「X를 하고 싶다」 대 「X를 알고 싶다」**로 나눴다.
  - 버튼 하나로 어떤 창이든 닫고, 버튼 하나로 무엇이든 확정한다.
- **[열람: Xbox Wire 2025, Frostpunk 2 게임패드, 제작 코디네이터 Igor Skibiński]**
  - "Circles are practically sacred in Frostpunk's design language." (원은 디자인 언어에서 거의 신성하다)
  - 두 라디얼(명령 · 빠른)을 열면 **시간이 자동으로 멈춘다.** 명령 라디얼은 HUD 대부분을 **흐린 배경 뒤로 숨기되**, 연구 · 의회 · 탐험의 진행 표시는 남긴다. 빠른 라디얼은 구역을 색으로 구분한다.
  - 시각 양식은 **굵은 선의 기계 바퀴, 닳은 질감**이다. 2편의 새 자원인 석유의 칙칙함에 맞서 **금색을 대비색**으로 쓴다.
- **[열람: 위키백과 Frostpunk]** 화면에 나오는 체계는 온도(점점 추워짐), 발전기(석탄이 떨어지면 꺼지고, 과부하면 폭발해 게임 끝), 희망 · 불만 게이지(오래 기울면 반란으로 게임 끝), 법전(비슷한 법이 연쇄로 이어져 작은 양보가 큰 타협이 됨)이다. 미술은 **미니멀하고 음울하며 눈 위의 드문 온기**로 평가받았다. 비판은 멀리서 건물을 알아보기 어렵다는 것과 몇몇 체계 설명이 부족하다는 것이다.
- **[열람: Interface In Game 프로스트펑크 목록]** 화면 이름으로 구성을 볼 수 있다: 법전, **법전 전환(영상)**, 메뉴 전환(영상), 기술 트리(영상), 난방, 법 서명, 「추방당했다」, 신호소, 「우리의 길을 택하라」, 무한 모드 전환(영상) 등. 모션은 영상 페이지에서 직접 봐야 한다.
- **(사전 지식 · 신뢰 낮음)** 위쪽 가운데 온도계형 온도 표시, 아래쪽 희망(파랑 계열)과 불만(주황 · 빨강 계열) 막대. 추워지면 **화면 가장자리에 서리가 번진다.** 법전은 가죽 장정 책을 펼친 모양에 법이 가지로 이어지고, 서명할 때 도장 · 펜 연출이 들어간다. 건물 아이콘은 단색 실루엣이다. **반드시 영상 확인.**

---

## 4. 선리스 스카이 · 선리스 시 · 폴른 런던 (Failbetter Games)

- **[열람: Game Developer 「Reading by Gaslight」, 2018-12-19, Failbetter 아티스트 Tobias Cook]** ← **이 문서 전체에서 Civilight에 가장 직접 맞는 근거**
  - **목표**: 글이 많은 게임이라 읽기가 분위기 있고 직관적이어야 했다. 점점 어두워지는 세계에 UI 톤을 맞췄다. 몇 달 안에 기존 기술을 고쳐 썼다.
  - **옛 UI의 문제**: 좌우 두 패널 탓에 읽기 패널이 가운데에서 밀려났다. 프레임 · 글자 크기를 제각각 조절하게 해서 일관된 UI를 만들기 어려웠다. **입체 버튼이 많아 글에서 주의를 빼앗았다.** 구형 체력 표시 · 곡선 연료 표시가 읽기 어려웠다. 선택하면 이전 글이 지워져 되돌아볼 수 없었다.
  - **고친 법**:
    - 읽기 패널은 **가운데로 크게**, 인벤토리는 **옆에 붙는 사이드 패널**로 옮겼다. 사이드 패널이 열리면 읽기 패널이 살짝 비키고, 닫히면 다시 가운데로 온다.
    - **버튼 대신 색 · 들여쓰기 · 구분선**으로 누를 곳을 알린다.
    - 글자 팔레트를 제한하고, **밝은 색은 상호작용 요소와 중요 지점에만** 쓴다.
    - 프레임 질감 · 채도를 조정해 더 낡은 느낌을 냈다(얼마나 바꿨는지는 글에 없음).
    - Failbetter는 본문 서체로 대부분 **Vollkorn**을 골랐다. 대체역사 빅토리아풍에 어울리면서 세리프의 가독성 문제를 피했다는 이유다. (Civilight는 한글 본문이고 서체 방향은 사용자 첨부 서체를 따르므로, 서체 이름이 아니라 「읽기용 본문 서체와 장식용 표제 서체를 나눈다」는 원리만 가져온다.)
    - **내용 로그**를 더해 현재 구역의 지난 선택 · 사건을 스크롤로 다시 본다. 많은 글은 **부드러운 페이드**로 바뀌고, 스크롤 막대는 새 글에 맞춰 늘어난다.
    - HUD는 화면 아래쪽 **평범한 막대**로 바꾸고 대비 · 크기 · 색을 다시 맞췄다. 작은 아이콘은 50% 키웠다.
    - 자유 크기 조절 대신 **글자 크기 두 단계**만 두고, 큰 글자를 우선했다.
- **[검색 요약만: Failbetter 공지 · 커뮤니티]** 폴른 런던 웹 개편(2018)은 2009년 이후 첫 외형 변경이다. 반응형, 「나 · 소지품 · 바자」 재정리, 이전 판으로 돌아갈 수 없음. 일부 플레이어는 **검정 대신 회색 위주로 바꾼 점과 어수선함**을 비판했고 **이전의 양피지 같은 모습**을 더 좋아했다.
- **[열람: 위키백과 Fallen London]** 원래 순수 텍스트 게임으로 기획했다가 그림이 더해지면 좋겠다고 판단해 Paul Arendt를 삽화가로 들였다. 행동 횟수는 시간이 지나면 다시 찬다(10분에 1회).
- **(사전 지식 · 신뢰 낮음)** 폴른 런던은 「스토리렛」 카드를 세로로 쌓는 텍스트 중심 UI이고, 카드마다 작은 정사각 삽화 + 제목 + 본문 + 행동 버튼이 있다. 선리스 시는 바다 지도 위 등불 반경(빛 = 안전)과 「공포」 게이지를 쓴다.

---

## 5. 디스아너드 1 · 2 (Arkane Studios · Bethesda)

- **[열람: 위키백과 Dishonored]**
  - 시각 디자인 디렉터 Viktor Antonov(하프라이프 2의 시티 17)와 아트 디렉터 Sébastien Mitton이 이끌었다.
  - 분위기는 **존 앳킨슨 그림쇼의 런던 밤 그림**, 그리고 **카날레토 · 귀스타브 도레**에서 왔다. 던월은 19세기 말~20세기 초 런던 · 에든버러이고, Antonov는 **스팀펑크가 아닌 미래감**을 원했다.
  - 인물 디자인은 모험 삽화 · 찰스 데이나 깁슨 · 에드워드 시대 범인 사진을 참고해 모두 손으로 그렸다. 연료인 **고래기름**이 외형을 만든다.
  - **룬**은 고래뼈를 새긴 유물로 능력을 산다. **뼈 부적**은 40종이고 처음엔 3개, 나중엔 6개까지 낀다.
  - **심장**은 기술과 초자연으로 고친 인간 심장이다. 수집품을 찾게 하고 장소 · 인물을 낮게 읊는다. 원래 진동 · 소리로만 표적을 찾는 장치였다가, 시험해 보니 더 직접적인 길 안내가 필요해 기능을 더했다. **정보를 세계 속 물건 + 목소리로 주는** 사례다.
- **[열람: Inverse, Dishonored 2 Mitton 인터뷰]** 굵은 선 · 각진 형태를 쓰는 데는 이유가 있다(힘든 시대의 표현). 카르나카는 바르셀로나의 거리 생활에서 왔다. 목표는 디자인 교육 없이도 「방이 뭔가 이상하다」를 느끼게 하는 **「옳게 느껴지는 디자인」**이다.
- **[검색 요약만: 하비 스미스 인터뷰]** HUD 없는 콘셉트로 시작했지만 잠입 게임이라 인지 · 체력 피드백이 곧 필요해졌다. 옛 팀에서는 미니맵의 붉은 점만 보며 하는 플레이를 「HUD를 플레이한다」고 불렀고, 이를 피하려 했다.
- **[열람: gurusability]** 디스아너드의 **넓은 UI 사용자 설정**이 좋은 예로 인용됐다.
- **[열람: 팰머스 과제]** **디스아너드 2 로딩 화면**이 「정보를 묶고 환경을 주제로 한 UI」의 본보기로 인용됐다.
- **[열람: Interface In Game 디스아너드 2 목록]** 메인 메뉴(영상 있음), 능력(스킬 트리), 뼈 부적, 임무, 임무 완료 통계, 「죽음이 당신을 데려갔다」, 암시장, 지식과 지도, 캠페인 슬롯, 경보 등.
- **(사전 지식 · 신뢰 낮음)** HUD는 왼쪽 위 체력(빨강) · 마나(파랑) 막대만 둔 얇은 선이다. 메뉴는 검은 바탕에 **목판 · 동판화풍** 그림과 「아웃사이더의 표식」 같은 손그림 기호를 쓴다. 능력 화면은 표식을 중심으로 한 원형 배치다. 로딩 화면은 판화풍 삽화 + 짧은 세계관 글이다. **영상 확인 필요.**

---

## 6. P의 거짓 (Round8 Studio · NEOWIZ, 2023)

- **[열람: Game*Spark, G-STAR 2022, 아트 디렉터 노창규(일본어 기사)]**
  - 핵심어는 「기묘하지만 아름답다」. 고딕 호러와 SF를 섞어 스스로 「벨 에포크 펑크」라고 이름 붙였다.
  - 영향작은 《프랑켄슈타인》 · 《슬리피 할로우》 같은 고딕 호러 영화, 그리고 **바이오쇼크 · 디스아너드**다.
  - 이탈리아 대신 고딕 파리를 택했고, 도시 크라트는 파리의 화려함과 어두운 면(기계화 실업 · 기형 쇼)을 함께 담았다.
  - 상징: 2019 키 아트에서 여러 개의 붉은 팔은 인간성, 검은 눈물은 감정, 기계 심장을 뜻한다.
  - 날씨 · 조명 · 앤티크 가구 · 보스전 조명에 신경 썼다.
- **[검색 요약만: TV Tropes]** 레벨 업할 만큼 모이면 화폐(에르고) 카운터가 **빛난다.** 빠른 이동 메뉴는 퀘스트가 진행될 수 있는 근처 지점을 표시한다.
- **[열람: Interface In Game P의 거짓 목록]** 로고(시작 화면 여러 장), 메인 메뉴, HUD, 능력치, 인벤토리, 무기, 사망 화면, 확인 창, 로딩, 튜토리얼 등. 메인 메뉴 이미지 주소는 아래 목록에 있다.
- **(사전 지식 · 신뢰 낮음)** 메뉴는 검정 · 짙은 갈색 바탕에 **가는 금색 괘선과 장식 모서리**를 두고, 세리프 대문자 제목을 단다. 화려하지만 면적은 작다.

---

## 7. 블러드본 (FromSoftware · SIE, 2015)

- **[열람: 위키백과]** 무대는 쇠락한 고딕 도시 야남이다. 《드라큘라》와 루마니아 · 체코 건축에서 왔다. 거점 「사냥꾼의 꿈」에서 사고 · 강화 · 이동하고, 등불이 체크포인트다. 미술 · 분위기는 크게 호평받았고, 출시 초 긴 로딩이 비판받았다.
- **[열람: Interface In Game 블러드본 목록]** 화면 이름: 밝기, 몸짓, 인벤토리, 소모품, 대화, 로딩, 지명, 레벨 업, 「먹잇감 처치」, 「사망」, 쪽지 쓰기, 악몽의 안개 통과 등.
- **[검색 요약만]** 메뉴 서체는 공식 발표가 없다. 로고는 기성 서체가 아닌 맞춤 레터링이고, 블랙레터와 빅토리아 각인 세리프 사이로 보인다는 팬 분석이 있다.
- **(사전 지식 · 신뢰 낮음)** 메뉴는 거의 검정 바탕에 가는 회색 테두리와 작은 세리프만 쓰는, 계열에서 가장 수수한 UI다. 큰 사건(사망 · 보스 처치)만 화면 가운데에 **크게 · 천천히 페이드**한다. 로딩 화면은 검정 위에 아이템 설명 한 줄. **절제의 본보기**로 자주 언급된다.

## 8. 디 오더: 1886 (Ready at Dawn · SIE, 2015)

- **[열람: 위키백과]** 대체역사 1886 런던 + 스팀펑크 기술. 「더 영화 같게」 하려고 **2.40:1 화면비(레터박스)**를 썼다. 시각 · 영화적 연출은 호평, 화면비와 카메라 각도는 비판받았다(IGN · 디스트럭토이드).
- **(사전 지식 · 신뢰 낮음)** HUD를 거의 지우고 필름 그레인 · 렌즈 왜곡을 넣었다.

## 9. 셜록 홈즈 챕터 원 (Frogwares, 2021)

- **[열람: 위키백과]** 홈즈 가문 저택이 있는 섬 코르도나가 무대인 시리즈 첫 오픈 월드다. 추리 선택이 결말을 정한다. 추리 게임성은 호평, 오픈 월드와 다듬음 부족은 비판받았다. **UI 설명은 위키에 없다.**
- **(사전 지식 · 신뢰 낮음)** 「마인드 팰리스」 화면에서 모은 단서를 둘 · 셋 묶어 추론을 만든다. 시리즈 전작 《죄와 벌》의 「추리 공간」은 단서가 **뉴런처럼 선으로 이어지는** 그림이다. 사건 파일과 지도는 종이 · 잉크 질감이다. Civilight 노드(추리 보드)에 가장 가까운 참고안이라 **영상 확인 우선순위가 높다.**

## 10. 대역전재판 1 · 2 (캡콤)

- **[열람: 위키백과]**
  - 메이지 시대 느낌을 지키려고 증거 그림을 다시 그리지 않고, 영어 자막을 증거 위에 얹는 **새 UI 체계**를 만들었다.
  - 「추리 대결(Dance of Deduction)」은 게임성으로 호평받았다. 「최종 변론 심문」은 아주 웃기다는 평을 받았다.
  - 반면 손으로 추리하는 방식 때문에 증거를 한 아름 들고 법정에 서는 느낌이 줄었다는 비판도 있다.
  - 애기 어워드 그래픽 부문 독자 투표 2위.

## 11. 레이튼 교수와 이상한 마을 (레벨 파이브)

- **[열람: 위키백과]** 유럽 애니메이션풍이다. 수수께끼는 위 화면에 지시, 아래 터치 화면에 답을 둔다. 수수께끼마다 힌트 3개를 힌트 코인으로 열고, 교수의 **트렁크**에서 미니게임 3개(장치 조립 · 가구 · 초상 조각)를 연다. 연출은 호평받았다.
- **(사전 지식 · 신뢰 낮음)** 종이 · 수채 질감, 손글씨풍 제목, 수수께끼 번호 · 피카라 값을 작은 인장처럼 표시한다.

## 12. 제5인격 (넷이즈)

- **[열람: 위키백과]** 오레타스 저택이 무대다. 기억을 잃은 탐정 오르페우스가 **일기**를 증거로 모아 게임을 재구성한다는 액자 구조다. 미술 · UI 설명과 평가 항목은 위키에 없다.
- **(사전 지식 · 신뢰 낮음)** 고딕 동화풍(팀 버튼을 닮았다는 말이 흔함)이고, 메뉴는 낡은 종이 · 편지 · 신문 조각을 콜라주한다.

## 13. 공통 이론 · 강연

- **[검색 요약만]** Steph Chow, GDC 2018 UX 서밋 「창작 세계를 쓰기 좋은 UI에 담기」. 세계의 미학 · 문화 · 시각 규칙을 UI에 반영하되, 몰입과 사용성의 균형을 맞추는 법을 다룬다. 무료 영상은 아래 목록에 있다.
- **[열람: Unity 블로그]** 디제틱(세계 속) 대 비디제틱 UI 구분. 필요한 정보만 보여 주고, 장르 관습(익숙한 위치)을 지키며, 강한 경험에는 「나가는 길」(일시정지)을 둔다. 참고 사이트로 Game UI Database · Interface In Game을 든다.
- **[열람: Game Developer, Declan Kolakowski 「메뉴 디자인으로 주제 이야기하기」]** 메뉴를 중립 관문으로만 보지 말라는 주장이다. 킬러7의 기록 카드식 임무 선택, 체력을 눈으로 보여 주는 일시정지, 감시 테이프 저장 같은 예를 든다. 반대로 스카이림은 주제와 따로 노는 메뉴의 예다.

---

## 14. 출처 표

모든 출처의 권리는 각 저자 · 매체 · 권리자에 있다. 이 문서는 **링크와 요약만** 쓰고 그림 · 글을 복제하지 않는다.

| # | 출처 | URL | 상태 | 본 것 | 권리 · 라이선스 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2K 바이오쇼크 인피니트 엑스박스 원 매뉴얼(PDF) | https://cdn.2kgames.com/manuals/bioshockinfinite/2KGMKT_BIOSHOCK_INFINITE_XBOX_ONE_EXT_MNL.pdf | [열람] 텍스트만 | HUD 7항목, 솔트 눈금, 라디얼 메뉴, 자판기 이름, 제작진 | Take-Two / 2K, 저작권 보호 |
| 2 | gurusability 「BioShock Infinite HUD and UI customisation」 | https://gurusability.wordpress.com/2014/03/27/bioshock-infinite-hud-and-ui-customisation/ | [열람] | HUD 배치 · 색 · 피격 연출 · 비판, 이미지 4장 캡션 | 블로그 저자, 저작권 보호 |
| 3 | New School 학생 포트폴리오 「bioshock ui elements」 | https://portfolio.newschool.edu/onygox/2018/04/28/bioshock-ui-elements/ | [열람] 신뢰 낮음 | 1편 · 인피니트 혼재 | 저자 |
| 4 | Engadget, Shawn Robertson 인터뷰(2011) | https://www.engadget.com/2011-06-10-lead-artist-shawn-robertson-talks-the-aesthetic-evolution-of-bio.html | [열람] | 아르누보 → 1893 박람회 · 거리 사진 | Engadget |
| 5 | 위키백과 「Development of BioShock Infinite」 | https://en.wikipedia.org/wiki/Development_of_BioShock_Infinite | [열람] 앞부분 | 「1912년 7월 4일」, 모병 포스터, 시어스 카탈로그, 효과음 재사용 | CC BY-SA 4.0 |
| 6 | Game Informer, 「Reimagining History」 인터뷰 | https://gameinformer.com/b/features/archive/2011/08/05/reimagining-history-irrational-games-interview | [검색 요약만] | Wells 아르누보 발언 | Game Informer |
| 7 | Alternative Magazine, Ben Lo 인터뷰 | https://alternativemagazineonline.co.uk/2013/05/08/interview-in-conversation-with-ben-lo-concept-artist-bioshock-infinite/ | [열람] | 참고 자료, 핀크턴 포스터 | 매체 |
| 8 | GamesRadar 「The art of BioShock Infinite: Posters and propaganda」 | https://www.gamesradar.com/art-bioshock-infinite-posters-and-propaganda/ | [막힘] 메뉴만 반환 | — | GamesRadar |
| 9 | GamesRadar 「Retro BioShock Infinite posters…」 | https://gamesradar.com/retro-bioshock-infinite-posters-are-an-old-fashioned-tease | [검색 요약만] | Swiderek 광고 · Lacera 선전 | GamesRadar |
| 10 | Creative Uncut 바이오쇼크 인피니트 아트 | https://creativeuncut.com/art_bioshock-infinite_a.html | [열람] 목록 | 포스터 제목 · 작가 이름 | 이미지 권리 2K |
| 11 | MobyGames 제작진(엑스박스 360) | https://mobygames.com/game/60152/bioshock-infinite/credits/xbox360 | [검색 요약만] | UI 팀 구성 | MobyGames |
| 12 | 팰머스 「Redesigning Rapture」 3주차 HUD | https://journal.falmouth.ac.uk/sc247065/?p=926 | [열람] 신뢰 낮음 | 1편 HUD 원본 · 비판 | 학생 저자 |
| 13 | 팰머스 4주차 로딩 · 일시정지 | https://journal.falmouth.ac.uk/sc247065/?p=930 | [열람] 신뢰 낮음 | 로딩 원칙, 디스아너드 2 인용 | 학생 저자 |
| 14 | 팰머스 7주차 해킹 · 무기 선택 | https://journal.falmouth.ac.uk/sc247065/?p=957 | [열람] 신뢰 낮음 | 해킹 · 라디얼 비판 | 학생 저자 |
| 15 | SUPERJUMP 「What Does It Mean When a Game Uses Art Deco?」 | https://www.superjumpmagazine.com/what-does-it-mean-when-a-game-uses-art-deco/ | [열람] | 아르데코의 의미 | 매체 |
| 16 | WhatCulture 「Art Perspective: BIOSHOCK & Art Deco」 | https://whatculture.com/gaming/art-perspective-bioshock-art-deco | [열람] | 참고 건축 | 매체 |
| 17 | Xbox Wire, 프로스트펑크 콘솔판 라디얼(2019) | https://news.xbox.com/en-us/2019/09/20/frostpunk-console-edition-radial-driven-design-of-gameplay-and-controls/ | [열람] | 원형 허브 · 일관성 | Microsoft / 11 bit |
| 18 | Xbox Wire, 프로스트펑크 2 게임패드(2025) | https://news.xbox.com/en-us/2025/09/18/adapting-frostpunk-2s-depth-to-a-gamepad/ | [열람] | 원 · 시간 정지 · 흐림 · 금색 대비 | Microsoft / 11 bit |
| 19 | Game Developer, 프로스트펑크 콘솔 이식 | https://gamedeveloper.com/design/the-simple-most-difficult-challenge-of-bringing-frostpunk-to-consoles | [열람] | 활동 중심 설계, 하기 · 알기 구분 | Informa |
| 20 | 위키백과 Frostpunk | https://en.wikipedia.org/wiki/Frostpunk | [열람] | 체계 · 평가 | CC BY-SA 4.0 |
| 21 | Interface In Game — Frostpunk | https://interfaceingame.com/games/frostpunk/ | [열람] 목록만 | 화면 24개 이름 · 영상 5개 | 화면 권리 11 bit |
| 22 | Game Developer 「Reading by Gaslight」(Sunless Skies) | https://gamedeveloper.com/design/reading-by-gaslight-a-look-inside-sunless-skies-ui-redesign | [열람] | 개편 전후 전부 | Informa / Failbetter |
| 23 | Failbetter 「Fallen London Redesign FAQ」 | https://www.failbettergames.com/news/fallen-london-redesign-faq | [검색 요약만] | 개편 이유 | Failbetter |
| 24 | Failbetter 커뮤니티 「Website redesign peek」 | https://community.failbettergames.com/t/website-redesign-peek/18251 | [검색 요약만] | 회색 · 어수선함 비판 | 게시자 |
| 25 | 위키백과 Fallen London | https://en.wikipedia.org/wiki/Fallen_London | [열람] | 텍스트 우선 기원 | CC BY-SA 4.0 |
| 26 | 위키백과 Dishonored | https://en.wikipedia.org/wiki/Dishonored | [열람] 앞부분 | 회화 참고, 심장 · 룬 · 뼈 부적 | CC BY-SA 4.0 |
| 27 | Inverse, Mitton 인터뷰 | https://www.inverse.com/article/23269-dishonored-2-sebastien-mitton-art-director-arkane-studios-interview | [열람] | 굵은 선 · 옳게 느껴지는 디자인 | Inverse |
| 28 | Inverse, Harvey Smith 인터뷰 | https://www.inverse.com/article/21284-dishonored-2-harvey-smith-interview | [검색 요약만] | HUD 철학 | Inverse |
| 29 | Interface In Game — Dishonored 2 | https://interfaceingame.com/games/dishonored-2/ | [열람] 목록만 | 화면 24개 이름 | 화면 권리 ZeniMax |
| 30 | Game*Spark, P의 거짓 노창규 인터뷰 | https://www.gamespark.jp/article/2022/11/20/124601.html | [열람] | 벨 에포크 펑크, 영향작 | IID |
| 31 | Interface In Game — Lies of P | https://interfaceingame.com/games/lies-of-p/ | [열람] 목록만 | 화면 이름 | 화면 권리 NEOWIZ |
| 32 | TV Tropes Lies of P | https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/LiesofP | [검색 요약만] | 에르고 빛남 | CC BY-NC-SA |
| 33 | 위키백과 Bloodborne | https://en.wikipedia.org/wiki/Bloodborne | [열람] | 미술 · 거점 · 평가 | CC BY-SA 4.0 |
| 34 | Interface In Game — Bloodborne | https://interfaceingame.com/games/bloodborne/ | [열람] 목록만 | 화면 이름 | 화면 권리 SIE |
| 35 | 위키백과 The Order: 1886 | https://en.wikipedia.org/wiki/The_Order:_1886 | [열람] | 2.40:1 | CC BY-SA 4.0 |
| 36 | 위키백과 Sherlock Holmes: Chapter One | https://en.wikipedia.org/wiki/Sherlock_Holmes:_Chapter_One | [열람] | UI 설명 없음 | CC BY-SA 4.0 |
| 37 | 위키백과 The Great Ace Attorney Chronicles | https://en.wikipedia.org/wiki/The_Great_Ace_Attorney_Chronicles | [열람] | 자막 UI · 추리 대결 평 | CC BY-SA 4.0 |
| 38 | 위키백과 Professor Layton and the Curious Village | https://en.wikipedia.org/wiki/Professor_Layton_and_the_Curious_Village | [열람] | 두 화면 구성 · 트렁크 | CC BY-SA 4.0 |
| 39 | 위키백과 Identity V | https://en.wikipedia.org/wiki/Identity_V | [열람] | 일기 액자 구조 | CC BY-SA 4.0 |
| 40 | Game Developer, Steph Chow GDC 2018 영상 소개 | https://www.gamedeveloper.com/design/video-designing-great-ui-that-helps-immerse-players-in-your-game | [열람] | 강연 요지 · 영상 링크 | Informa |
| 41 | Unity 블로그 몰입형 UI | https://unity.com/blog/games/how-to-immerse-your-players-through-effective-ui-and-game-design | [열람] | 디제틱 원칙 | Unity |
| 42 | Game Developer, Kolakowski 메뉴 글 | https://gamedeveloper.com/design/thematic-storytelling-through-menu-design | [열람] | 주제형 메뉴 | 저자 |
| 43 | Game UI Database | https://www.gameuidatabase.com/ | [막힘] 403 | — | — |
| 44 | Fonts In Use | https://fontsinuse.com/ | [막힘] 403 | — | — |
| 45 | 바이오쇼크 팬덤 위키(바이거 · 키네토스코프 · 보이소폰) | https://bioshock.fandom.com/wiki/Vigors | [막힘] 402 | — | CC BY-SA |
| 46 | Unreal Engine, P의 거짓 개발자 인터뷰 | https://www.unrealengine.com/en-US/developer-interviews/lies-of-p-takes-inspiration-from-pinocchio-french-history-and-marries-them-with-soulslike-combat | [막힘] 403 | — | Epic |

---

## 15. 이미지 · 영상 목록 (사람이 직접 볼 것)

모두 **보지 않고** 캡션 · 대체 텍스트 · 파일 이름만 옮겼다. ★ 표시 10개가 우선순위 상위다.

| | URL | 무엇(원문 캡션 기준) |
| --- | --- | --- |
| ★1 | https://www.youtube.com/watch?v=ONYmBBZiBj8 | Steph Chow, GDC 2018 「Immersing a Creative World into a Usable UI」 강연 영상 |
| ★2 | https://gurusability.wordpress.com/wp-content/uploads/2014/03/maxresdefault-1.jpg | 바이오쇼크 인피니트 기본 HUD |
| ★3 | https://gurusability.wordpress.com/wp-content/uploads/2014/03/468px-bioshock_inf_vigor_wheel-mp4-still001.jpg | 바이거 선택 휠 |
| ★4 | https://gurusability.wordpress.com/wp-content/uploads/2014/03/shields_down.jpg | 실드가 깨질 때(노란 유리 깨짐) |
| ★5 | https://lh5.googleusercontent.com/jtYojMDhh-wYYbMidHyshLd_B2oSeo-Umsc_HSPWRwg2CzYR26FhQWACLBvo9QgtXO7a7KftFrQJGRrSR7hq6mbVk4UybMwTeT9_REhgA1fG3dLVT2Yz_jt1gRZ5HGmTJe88vukk | 선리스 스카이 개편 **전** UI(2017 앞서 해보기) |
| ★6 | https://lh3.googleusercontent.com/UjUDaBxr-d0R1LS2NWfYvRbKeFSbIRWjwLSRDIXfHE4n_xFi7K8bWgviJ5qkS3pMIofSlfMjzeLdU77f6XC59tBxNA75tgRBPd4g6CUvQJxkTMR70hlymAEItTHCpWHJ83hd9S_6 | 선리스 스카이 개편 **후**: 가운데 · 옆 패널 배치 |
| 7 | https://lh6.googleusercontent.com/_MM_rk3mcfFyjIxHr2OHVZnMna_YtekdDczNXKw7dtkrcoYmyKzPtgMpg_dF6LRnEk2gM0CCtTehU20VzMpkh5lrJlR5_ny-LF0QvHl13Bigl1HPfR_52pvyTziNWbtZiMZz5XTt | 선리스 스카이 내용 로그 |
| ★8 | https://interfaceingame.com/wp-content/uploads/frostpunk/frostpunk-book-of-laws.jpg | 프로스트펑크 법전 화면 |
| ★9 | https://interfaceingame.com/screenshots/frostpunk-book-of-laws-transition/ | 프로스트펑크 법전 **전환 모션**(영상 페이지) |
| 10 | https://interfaceingame.com/screenshots/frostpunk-menu-transition/ | 프로스트펑크 메뉴 전환(영상 페이지) |
| 11 | https://interfaceingame.com/wp-content/uploads/frostpunk/frostpunk-heating.jpg | 프로스트펑크 난방 화면 |
| 12 | https://interfaceingame.com/screenshots/frostpunk-technology-tree/ | 프로스트펑크 기술 트리(영상 페이지) |
| ★13 | https://interfaceingame.com/wp-content/uploads/dishonored-2/dishonored-2-main-menu.mp4 | 디스아너드 2 메인 메뉴 · 설정(영상) |
| 14 | https://interfaceingame.com/screenshots/dishonored-2-powers/ | 디스아너드 2 능력 화면 |
| 15 | https://interfaceingame.com/screenshots/dishonored-2-bonecharms/ | 디스아너드 2 뼈 부적 |
| 16 | https://journal.falmouth.ac.uk/sc247065/files/2022/11/dishonored-2-loading-1024x576.jpg | 디스아너드 2 로딩 화면(과제 그림 5) |
| 17 | https://interfaceingame.com/wp-content/uploads/lies-of-p/lies-of-p-main-menu.png | P의 거짓 메인 메뉴 |
| 18 | https://interfaceingame.com/screenshots/lies-of-p-hud-2/ | P의 거짓 HUD |
| 19 | https://interfaceingame.com/screenshots/bloodborne-main-menu/ | 블러드본 메인 메뉴 |
| 20 | https://interfaceingame.com/screenshots/bloodborne-loading/ | 블러드본 로딩 |
| 21 | https://interfaceingame.com/screenshots/bloodborne-prey-slaughtered/ | 블러드본 「먹잇감 처치」 큰 글자 알림 |
| ★22 | https://journal.falmouth.ac.uk/sc247065/files/2022/11/image-4.png | 바이오쇼크 1 원본 체력 · EVE 막대(엇갈림 배치) |
| 23 | https://journal.falmouth.ac.uk/sc247065/files/2022/11/image-5.png | 바이오쇼크 1 적 체력 초승달(비판 대상) |
| 24 | https://journal.falmouth.ac.uk/sc247065/files/2022/11/image-6.png | 바이오쇼크 1 「새 목표」 알림 |
| 25 | https://journal.falmouth.ac.uk/sc247065/files/2022/11/D6B90A07-C9A9-42F1-BB30-9B6BCC10DD4E-1024x576.jpg | 바이오쇼크 1 해킹 화면 |
| 26 | https://journal.falmouth.ac.uk/sc247065/files/2022/11/image-2-1024x576.png | 바이오쇼크 1 일시정지(건물 실루엣 오림) |
| 27 | https://journal.falmouth.ac.uk/sc247065/files/2022/11/image-1-1024x576.png | 바이오쇼크 1 로딩 |
| 28 | https://creativeuncut.com/gallery-22/bi-propaganda-poster2.html | 인피니트 포스터 「Columbia Calls You」 |
| 29 | https://creativeuncut.com/gallery-22/bi-propaganda-murder-of-crows.html | 바이거 「Murder of Crows」 광고 포스터 |
| 30 | https://creativeuncut.com/gallery-22/bi-propaganda-bucking-bronco.html | 바이거 「Bucking Bronco」 광고 포스터 |
| 31 | https://creativeuncut.com/gallery-22/bi-propaganda-weapons-for-liberty.html | 「Weapons for Liberty」 포스터 |
| 32 | https://conceptartworld.com/news/bioshock-infinite-concept-art-by-west-studio | West Studio 벽화 · 포스터 콘셉트(검색 요약만) |
| 33 | https://mauricioteje.artstation.com/projects/JvYz80 | 바이거 병 디자인 과정(검색 요약만) |

**아직 주소가 없는 것(영상으로 찾아볼 것)**: 인피니트 메인 메뉴 · 로딩 · 일시정지 · 키네토스코프 재생 · 보이소폰 목록, 바이오쇼크 1 플라스미드 광고 · Circus of Values 자판기, 프로스트펑크 서리 비네트, 셜록 홈즈 챕터 원 마인드 팰리스, 대역전재판 추리 대결.

---

## 16. Civilight에 옮길 원리

### 16.1 먼저 지킬 것 — 이 계열이 칭찬 · 비판받은 지점

1. **장식은 세계에, 정보는 평평하게.** 인피니트는 HUD를 줄이고 장식을 포스터 · 간판 · 병에 몰았다. 선리스 스카이는 입체 버튼을 걷어냈다. → Civilight도 **조작 요소는 평평한 먹 · 선**으로 두고, 시대 느낌은 **제목 활자 · 괘선 · 작은 표식** 한 겹에만 싣는다.
2. **반입체 · 광택 · 큰 장식 프레임은 이 계열에서도 「싸 보인다 · 몰입을 깬다」는 평을 받았다**(바이오쇼크 1 줍기 안내 · 일시정지, 선리스 옛 UI). Civilight의 「억지 은빛 · 광택 금지」와 같은 결론이다.
3. **밝은 색은 상호작용과 중요 지점에만**(선리스 스카이). Civilight의 「흑백 주색 + 강조색은 작은 표식」 원칙과 같다.
4. **익숙한 신호는 바꾸지 않는다**(인피니트는 1편 효과음을 그대로 썼다). 개편하더라도 저장 · 삭제 · 되돌리기 피드백의 모양과 타이밍은 지금 것을 유지한다.
5. **깊은 메뉴를 열면 뒤를 멈추고 흐린다**(인피니트 바이거 휠, 프로스트펑크 2 라디얼).
6. 이 문서의 제안은 **기존 화면의 표현만** 바꾼다. 새 기능(예: 자원 게이지, 업적, 퀘스트)은 범위 밖이다.

### 16.2 화면별 대응

「조용하게」는 기본 테마 「탐정」 안에서 바로 시안화할 수 있는 수준이다. 「강하게」는 별도 시안(테마 플러그인 후보)으로만 보여 준다.

| 화면 | 조용하게 가져오기 | 강하게 가져오기 | 근거 |
| --- | --- | --- | --- |
| **홈(모래시계 무대)** | 모래시계를 중심으로 **가는 동심원 1–2줄**(헤어라인, 먹 30%). 최근 프로젝트 진입점은 원주 위 작은 점 · 마름모. 움직임은 모래만 | 프로스트펑크식 **방사형 허브**: 큰 원 둘레에 작은 원 버튼, 원주를 따라 도는 선택 강조. 위쪽에 「1912」식 장식 대문자 표제 리본 | 프로스트펑크 원형 허브 · 원은 「신성」(17 · 18), 발전기 중심 도시(20) |
| **서재** | 프로젝트 카드에 **자판기 이름판 · 병 라벨 같은 작은 이름표**: 이중 헤어라인 + 모서리 45도 컷, 이름은 디스플레이 서체. 카드 몸은 평평한 먹 | 아르누보 곡선 라벨 프레임, 프로젝트마다 다른 강조색 라벨(바이거 병처럼 색 = 정체성) | 인피니트 자판기 이름(1), 바이오쇼크 1 각진 마름모 문법(12). 바이거 병 색 · 곡선 라벨은 신뢰 낮음(사전 지식) |
| **프로젝트 개요** | 상단 커버를 **2.40:1 레터박스** 비율로, 아래에 「장소 이름 + 한 줄 소개」(로딩 화면 원칙). 진행 정보는 오른쪽 아래 | 1912 포스터식 커버: 평면 색면 2–3색 + 리본 배너 제목 + 별 · 괘선 장식. **포스터 레이아웃 템플릿을 데이터로** 제공 | 디 오더 2.40:1(35), 팰머스 로딩 원칙(13), 모병 포스터 참고(5), 포스터 목록(10). 리본 · 별 등 포스터 세부는 신뢰 낮음 |
| **원고(채팅형)** | 선리스 스카이 그대로: **가운데 읽기 기둥**, 지난 글은 위로 쌓이는 로그, 새 글은 **페이드로만** 등장. 누를 곳은 버튼 대신 **색 · 들여쓰기 · 구분선**. 본문은 읽기용 서체 하나로 고정(표제만 디스플레이 서체), 강조색은 화자 표식에만 | 보이소폰처럼 화자 머리에 **작은 기록 카드 헤더**(이름 · 시각을 타자기 활자로), 장면 바뀜에 키네토스코프식 **짧은 깜빡임 1회** | 선리스 스카이(22). 보이소폰 · 키네토스코프는 존재만 확인(1), 시각 연출은 신뢰 낮음 |
| **노드(추리 보드)** | 선은 **가는 먹선**, 확정 결론 노드만 금 테두리. 노드를 고르면 연결된 가지만 진해지고 나머지는 흐려짐 | 프로스트펑크 **법전 펼침 전환**(책이 열리며 가지가 자라남), 셜록 홈즈 「추리 공간」식 뉴런 연결 애니메이션, 결론에 **인장 찍기** | 프로스트펑크 법전 · 전환 영상(21, 이미지 8 · 9), 대역전재판 추리 대결(37). 셜록 홈즈 뉴런 연결은 신뢰 낮음(36에 설명 없음) |
| **위키 문서** | 문서 머리에 **작은 대문자 라벨(분류) + 큰 디스플레이 제목 + 헤어라인 괘선 하나**. 본문은 원고와 같은 읽기용 서체. 장식은 머리에만 | 신문 · 포스터식 **마스트헤드**(이중 괘선, 발행 정보 줄), 첫 글자 장식 대문자 | 선리스 텍스트 우선(22), 폴른 런던 양피지 선호(24). 포스터 활자 위계는 신뢰 낮음 |
| **사이드 패널** | 패널이 열리면 본문 기둥이 **살짝 비키고**, 닫히면 다시 가운데로. 패널 경계는 그림자 없이 헤어라인 | 패널 머리를 **법전 책등**처럼(세로 띠 + 각인 제목) | 선리스 스카이 사이드 패널(22) |
| **설정** | **장식 0**. 블러드본처럼 수수한 목록. 그룹 머리만 작은 대문자 라벨 | 디스아너드식 판화풍 그룹 아이콘 몇 개 | 디스아너드 UI 설정 칭찬(2), 인피니트 HUD 크기 조절 없음 비판(2). 블러드본 수수함은 신뢰 낮음 |
| **시트** | 시트가 열리면 뒤 화면은 **어둡게 + 약한 흐림**, 시트 머리에 작은 마름모 표식 | 반원형 **라디얼 시트**(엄지 위치에 선택지가 원주로 배치), 열 때 바퀴가 1/8 돌며 맞물림 | 인피니트 바이거 휠 정지(2), 프로스트펑크 2 흐림 · 엄지 배치(17 · 18) |
| **토스트** | 글 위에 **꽉 찬 작은 마름모 하나** + 한 줄. 위치는 고정, 짧은 페이드 | 전보 · 티커테이프 띠처럼 아래에서 밀려 올라오는 가는 종이 띠, 타자기 활자 | 바이오쇼크 1 「새 목표」(12, 이미지 24), 에르고 빛남(32) |
| **빈 화면** | 가운데 **한 줄 문구 + 가는 괘선 하나**. 말투는 세계관 속 안내문(인피니트 매뉴얼의 광고 말투를 아주 약하게) | 포스터식 「모집」 안내판 일러스트 한 장(평면 2색) | 인피니트 매뉴얼 광고 말투(1), 폴른 런던 텍스트 우선(25) |
| **로딩** | 1초 미만은 표시 없이, 그 이상은 **모래시계 하나 + 장소 이름**. 전환은 페이드 | 키네토스코프식 **필름 깜빡임 · 프레임 테두리**(동작 줄이기에서는 끔), 장소 그림 + 레터박스 + 오른쪽 아래 진행 | 팰머스 로딩 원칙(13, 이미지 16 · 27). 키네토스코프 깜빡임은 신뢰 낮음 |

### 16.3 모션 · 효과 원칙(이 계열에서 고른 것)

- **멈춤 = 집중**: 깊은 메뉴 · 시트는 뒤를 멈추고 흐린다(인피니트 · 프로스트펑크 2).
- **글은 페이드로만**: 많은 글이 바뀔 때 미끄러뜨리지 않고 부드럽게 바꾼다(선리스 스카이).
- **큰 사건만 크게 · 천천히**: 블러드본은 평소엔 수수하고 큰 사건에만 화면 가운데 큰 글자를 쓴다(사전 지식 · 신뢰 낮음). Civilight에서는 「프로젝트 완성」 같은 드문 순간에만 쓴다.
- **피하기**: 화면 가장자리 붉은 비네트(인피니트 피격), 깨진 유리 효과, 화면 가운데를 덮는 큰 호(바이오쇼크 1 적 체력). 오류 표시에도 쓰지 않는다. 오류는 문구 + 작은 표식으로 충분하다.
- **강하게 판에서만**: 법전 펼침, 기어 맞물림, 필름 깜빡임, 서리 번짐(프로스트펑크, 신뢰 낮음). 모두 **동작 줄이기에서 꺼지는** 장식 층으로 둔다.

### 16.4 색 대응

- 인피니트의 실드 노랑 · 체력 빨강, 바이오쇼크 1의 빨강 · 파랑 · 갈색 구분은 **기능 색**이다. Civilight에는 기능 게이지가 없으므로 옮기지 않는다.
- 프로스트펑크 2의 「칙칙한 바탕 위 **금 대비**」는 Civilight의 먹 + 금 강조와 같은 구조다. **금은 결정 · 확정에만** 쓴다.
- 선리스 스카이의 「프레임 질감 · 채도 조정」과 「제한 팔레트」 → 장식 괘선은 강조색 대신 **먹 농도 차이**로 그린다.

---

## 17. 저작권 표기

- 《BioShock》, 《BioShock 2》, 《BioShock Infinite》 © Take-Two Interactive Software, Inc. / 2K. 개발 Irrational Games(외 2K 스튜디오).
- 《Frostpunk》, 《Frostpunk 2》 © 11 bit studios S.A.
- 《Fallen London》, 《Sunless Sea》, 《Sunless Skies》 © Failbetter Games Ltd.
- 《Dishonored》, 《Dishonored 2》 © ZeniMax Media Inc. 개발 Arkane Studios, 배급 Bethesda Softworks.
- 《Lies of P》 © NEOWIZ. 개발 Round8 Studio.
- 《Bloodborne》 © Sony Interactive Entertainment Inc. 개발 FromSoftware.
- 《The Order: 1886》 © Sony Interactive Entertainment Inc. 개발 Ready at Dawn.
- 《Sherlock Holmes Chapter One》 © Frogwares.
- 《The Great Ace Attorney Chronicles》 © CAPCOM CO., LTD.
- 《Professor Layton》 시리즈 © LEVEL-5 Inc.
- 《Identity V》 © NetEase, Inc.
- 각 기사 · 블로그 · 학생 과제의 글과 그림은 각 저자 · 매체에 권리가 있다. 위키백과 글은 CC BY-SA 4.0이다.
- 이 문서는 링크 · 요약 · 짧은 인용만 쓴다. **게임 그래픽 · 로고 · 포스터를 Civilight에 복제하거나 트레이싱하지 않는다.** 원리(배치 · 위계 · 모션 타이밍)만 가져온다.

## 18. 남은 일

1. **영상 확인**(우선순위 순): 프로스트펑크 법전 전환 · 서리 비네트, 셜록 홈즈 챕터 원 마인드 팰리스, 인피니트 메인 메뉴 · 키네토스코프 · 보이소폰, 디스아너드 2 메인 메뉴 영상, 블러드본 메뉴.
2. **검색 한도가 다시 차면**: 레딧(r/gamedesign · r/UI_Design · r/Bioshock · r/Frostpunk)의 UI 칭찬 · 비판 글, 아트스테이션 UI 아티스트 포트폴리오(프로스트펑크 · 디스아너드 2 · P의 거짓), Omer Younas GDC 2018 영상 주소.
3. 인피니트 HUD 막대 배치(한 모서리인지, 흩어졌는지)는 영상으로 확정할 것.
