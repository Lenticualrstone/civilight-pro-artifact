# 원천 미학 — 빅토리아 · 아르누보 · 스팀펑크 장식을 UI로 옮기는 법

- 작성: 2026-12-20 · 《실버 팰리스》 모티브 인터페이스 개편(시안 준비) 자료 조사
- 범위: 게임 화면 자체가 아니라 **그 게임이 빌려 온 원천** — 빅토리아 인쇄물 · 아르누보 · 빅토리아 과학 기구(스팀펑크) · 빅토리아 범죄학 시각 자료 — 과, 그것을 웹 · 앱 UI로 옮긴 사례 · 기법 · 공개 도메인 소스. 게임 UI 관찰은 [`silver-palace-ui.md`](silver-palace-ui.md)에 있다.
- 표기
  - **[열람]** = 페이지(또는 공개 API 응답)를 직접 열어 읽음
  - **[검색 요약만]** = 검색 결과 요약만 봄(페이지는 열지 않음)
  - **[막힘]** = 403 · 429 등으로 열지 못함
  - **[일반 지식]** = 이번 조사에서 출처를 열어 확인하지 못한 통상 지식. 시안에 쓰기 전 재확인
  - **[계산]** = 출처의 공식 · 값으로 직접 계산한 수치
  - **신뢰 낮음** = 출처끼리 어긋나거나 2차 블로그 하나뿐
- 한계: 이번 세션의 웹 검색 한도가 도중에 다 차서(여러 작업자 공유), 인쇄용 괘선 이름(옥스퍼드 괘 등) · 한국어 명조 비교 · Dribbble/Behance 사례는 **검색하지 못했다**(Dribbble/Behance는 한 번 검색했으나 결과 없음). 해당 항목은 [일반 지식]으로 표시하거나 "못 찾음"으로 남겼다.
- 저작권: 이 문서에는 이미지를 넣지 않는다. URL · 캡션만. 시안은 원리만 가져와 직접 그린 SVG/CSS로 만든다. 공개 도메인 자료를 시안에 직접 넣을 때는 아래 6절의 라이선스 열을 먼저 본다.

---

## 0. 한눈에 — 핵심 발견

1. **현재 UI 가이드들은 「장식은 테두리 · 모서리에, 가운데는 조용히」를 권한다.** (빅토리아 원전이 아니라 2020년대 UI 스타일 가이드의 해석이다.) daisyUI의 아르누보 UI 가이드는 세부를 틀과 모서리에 모으고 가운데를 고요히 두라고 하고, 스팀펑크 가이드도 장식 밀도는 높이되 "읽는 양피지 면"은 지키라고 한다(A1 · A2). 우리 앱의 「조용한 잉크」 원칙과 그대로 겹친다.
2. **스팀펑크 가이드가 권하는 재료감(황동 · 그을음 · 두꺼운 베벨 · 리벳)은 사용자가 이미 거절한 쪽이다.** 가져올 것은 재료가 아니라 **인과적인 움직임**("조작에 무게와 원인이 있는 반응")과 **계기의 눈금 · 바늘 문법**이다(A1).
3. **아르누보의 채찍 곡선(whiplash)은 「비대칭 S + 한쪽 닻(anchor)」이다.** 위키백과는 이전 곡선 장식과의 차이를 비대칭과 고정점에서 찾는다(B2). 대칭 축이 있는 빅토리아 카르투슈와 달리, 아르누보 선은 한 점에서 뿌리내려 한쪽으로 휘어 나간다 → UI에서는 "모서리 하나에 뿌리를 둔 덩굴"이 된다.
4. **기마르의 메트로 입구는 "곡선 장식을 표준 부품으로" 만든 선례다.** 같은 주철 부품(「M」 카르투슈, 방패꼴 장식판)을 조합해 여러 입구 크기에 맞췄다(B3). → 장식은 9조각(모서리 4 · 변 4 · 가운데 1) 부품으로 설계해 어느 카드 크기에도 붙인다(CSS `border-image`, 안드로이드 9-patch와 같은 원리).
5. **빅토리아 조판의 위계는 "크기 · 서체 · 괘선"으로 만든다.** 플레이빌은 가운데 정렬, 줄마다 다른 서체, 중요한 말일수록 크게, 굵은 괘 · 겹괘로 구획을 나눈다(C4, 신뢰 낮음 — CSS 테마 문서). 우리 앱엔 "서체 섞기"는 2종까지로 줄이고 **괘선 위계**를 주로 가져온다.
6. **움직임 수치의 뿌리가 있다.** 옛 무브먼트는 18,000 vph = 초당 5틱(200 ms 간격), 현대 고급 무브먼트는 28,800 vph = 초당 8틱(D1). 맞물린 톱니는 각속도가 잇수에 반비례하고 방향이 반대다(ω1/ω2 = −N2/N1, D3). 바늘의 감쇠 진동은 감쇠비 ζ로 조절한다(ζ<1 넘침, ζ=1 임계, D5).
7. **공개 도메인 원천 중 "바로 써도 되는" 것이 확인된 곳**: The Met(공개 API로 `isPublicDomain: true` 직접 확인 — 베르티옹 카드 · 담배 카드 · 《장식의 문법》), 클리블랜드 미술관(무하 《장식 자료집》 도판 41, Public Domain), Internet Archive(페이지 사의 1874 색 목활자 견본집 "제한 없음"), 하켈 《자연의 예술 형태》 100장(PDM 1.0). 리크스뮤지엄 · BHL은 공개 도메인/CC0 정책을 공식 페이지에서 확인.
8. **장식 폰트 라이선스는 함정이 많다.** IM Fell Flowers는 폰트 스쿼럴은 OFL이라 하나 원 배포처 README는 "거의 자유" — 수정 금지 · 판매 금지 · 표기 필수(G3). → 꽃 장식(플러롱)은 폰트로 받지 말고 **직접 SVG로 그리는 것**이 안전하다.

---

## 1. 빅토리아 인쇄물 · 에피메라

### 1.1 활자 계통

| 계통 | 무엇 | UI에서 쓸 곳 | 근거 |
| --- | --- | --- | --- |
| 팻 페이스(Fat face) · 디돈(Didone) | 굵기 대비가 극단적인 근대 로만. 팻 페이스는 1805–1810년 무렵 런던에 등장, 디돈은 19세기 중반 인쇄를 지배. "Didone"은 1954년 Vox-ATypI 분류에서 만든 말 | 큰 제목 한 줄(프로젝트 이름 · 위키 문서 제목) | C1 [검색 요약만] |
| 투스칸(Tuscan) | 획 가운데 · 끝이 갈라지고 부푼 장식 활자. 목활자 투스칸은 에드윈 앨런이 1838년 처음 선보임 | 장 번호 · 작은 장식 머리글자(한두 글자) | C3 [검색 요약만] |
| 슬랩(이집션) · 프렌치 앤티크 | 두꺼운 사각 세리프. 프렌치 앤티크(세리프가 줄기보다 굵음)는 1930년대 「Playbill」로 되살아남 | 숫자 · 표지 꼬리표(배지) | C5 [검색 요약만] |
| 목활자(Wood type) | 큰 크기를 금속 대신 나무로 — 가볍고 쌈. 포스터의 큰 글자는 나무, 작은 글자는 금속을 섞음 | "크기마다 다른 서체"라는 빅토리아 조판 습관의 물리적 원인 | C6 [검색 요약만] |
| 색 목활자(Chromatic wood type) | 두 색 이상을 겹쳐 찍도록 나뉜 활자. 1841년 처음 선보였고 1874년 페이지 사 견본집이 정점 | **강하게** 단계의 제목: 같은 글자를 두 겹(선 + 그림자 획)으로 겹쳐 찍는 효과 | C7 [열람] |
| 아르누보 활자 「Arnold Böcklin」(1904, 오토 바이세르트 활자 주조소) | 로만 골격에 언셜 · 블랙레터 기운(H · N · M, 홑층 g), 아래가 무거운 특이한 굵기 대비, 식물 장식 | 큰 크기 전용. 본문 · 라벨 금지 | B6 [열람] |

**빅토리아 조판의 규칙(플레이빌 · 전단)** — C4는 실제 역사 문헌이 아니라 "빅토리아 플레이빌 풍" CSS 테마의 문서라 신뢰 낮음. 다만 C1 · C5 · C6과 내용이 맞는다.
- 가운데 정렬, 줄마다 판 너비를 채움 → 결과적으로 빽빽함
- 인쇄소가 서체마다 크기를 한두 개만 가졌기에 **크기마다 서체가 달라짐** — "여러 서체 섞기"는 미학이라기보다 재고의 결과
- 중요한 말 = 더 크게 · 붉게 · 다른 서체. 머리줄은 대문자 + 넓은 자간
- 굵은 괘 · 겹괘로 구획. 출연자 목록 · 표는 점선 지시선(leader dots)
- 구획의 마지막 단락엔 아래 괘를 넣지 않음 — 다음 구획의 위 괘가 구분선 역할

**신문 1면** — 1880년대 《더 타임스》 1면은 기사 없이 제호 · 날짜 · 값 · 광고(부고 · 결혼 · 구인)만 있었고 기사는 7면쯤부터 시작했다는 2차 서술(C8, [검색 요약만], 신뢰 낮음). 단 폭 · 괘선 수치는 확인 못함. → UI 교훈: "1면 = 색인"(빽빽한 작은 칸들이 차례대로) — 서재 목록의 빽빽한 칸 배열에 맞다.

**담배 카드 · 트레이드 카드** — 영국 표준 소형 평균 65 × 38 mm(대영박물관 기록), 미국 듀크 사 1891년 무렵 배우 카드 6.8 × 3.5 cm, 크기는 담뱃갑이 정함(C9 [검색 요약만]; The Met 649671 [열람]). 비율 약 1.7–1.9 : 1의 세로 카드 + 번호 매긴 연작(series). → 위키 인물 카드 · 단서 카드의 비율 후보(세로 1 : 1.75).

**《스트랜드 매거진》** — 1891년 1월 창간. 조지 찰스 헤이테의 펜 · 잉크 표지: 동쪽을 바라보는 스트랜드 거리, 제호를 전신줄에 매단 구성, 모서리 명판에 사무실 주소(버얼리 가). 홈스 연재는 1891년 7월호부터(E3 [검색 요약만]). 시드니 패짓(1908년 사망)의 홈스 삽화는 350여 장, 원화는 펜 · 잉크 + 담채(wash), 잡지엔 망판(halftone)으로 실림(E2 [검색 요약만]). → 교훈: **제목을 줄에 매단다**(괘선이 글자를 받치는 게 아니라 매다는 구조) · 모서리 명판(작은 사각 꼬리표에 메타 정보).

### 1.2 장식 요소 어휘

| 요소 | 형태 | 근거 · 상태 |
| --- | --- | --- |
| 괘선(rule) | 홑괘 · 겹괘 · 굵은+가는 겹괘 · 점선 지시선 · 가운데가 부푼 괘 | C4(신뢰 낮음) + [일반 지식] — 활자 괘 이름(옥스퍼드 괘 · 스카치 괘 · 부푼 괘)은 검색 한도로 확인 못함 |
| 플러롱(fleuron) · 딩뱃 | 꽃 · 잎 모양 활자 조각. 유니코드에 ❦ U+2766 · ❧ U+2767 · ☙ U+2619 · ⁂ U+2042 | [일반 지식] — 글리프 유무는 쓰는 폰트에 달림 |
| 장식 머리글자(drop cap) | 사각 틀 안의 큰 첫 글자 + 덩굴 바탕 | URW판 Arnold Böcklin에 "틀 두른 머리글자" 포함(Fonts In Use 검색 요약만 — 페이지 403) |
| 카르투슈(cartouche) | 이름 · 숫자를 담는 액자 테. 좌우 대칭, 위아래에 두루마리 끝 | 기마르 메트로 난간의 「M」 카르투슈(B3 [열람]) |
| 기요셰(guilloché) | 기계로 새긴 정밀 반복 곡선. 지폐 · 여권 · 증권의 위조 방지, 회중시계 문자판. 수학적으로는 하이포트로코이드(원 안에서 구르는 원 위의 한 점) | F1 [열람] |
| 나침반 장미 | 4 → 8 → 16 → 32방위로 이등분. 14세기 포르톨라노 해도는 8주풍 검정 · 8반풍 초록 · 16사분풍 빨강. 북쪽은 백합(플뢰르 드 리스), 옛 장미는 동쪽에 십자 | D8 [열람] |

---

## 2. 아르누보

| 주제 | 내용 | 근거 |
| --- | --- | --- |
| 채찍 곡선의 기원 | 헤르만 오브리스트의 1895년 자수 벽걸이 「시클라멘」(줄기 · 뿌리) → 비평가들이 「Coup de Fouet(채찍질)」이라 부름 | B2 [열람] |
| 형태 | 비대칭의 구불거리는 S 곡선, 움직임과 힘. 비틀림 · 두루마리와 엮임. 앙리 반 데 벨데: "선은 힘이다" | B1 · B2 [열람] |
| 이전 곡선과의 차이 | **비대칭**과 **닻(고정점)** — 한 점에 뿌리내린 채 휘어 나감 | B2 [검색 요약만] — 열람한 본문 요약엔 닻 언급 없음 |
| 무하 | 인물을 원형 아치 · **후광** 안에 두고 식물 요소로 둘러쌈(「Gismonda」 이후 「무하 양식」). 사라 베르나르의 머리카락이 채찍 곡선 덩어리. 《Au Quartier Latin》은 이름이 머리 둘레를 후광처럼 돎 | B4 [검색 요약만] · B2 |
| 무하 《장식 자료집(Documents décoratifs)》 1902 | 도판 72장(검색 요약)의 석판화 자료집 — 무하 양식의 원천 교본. 클리블랜드 도판 41: 네 칸 식물 패널(분홍 꽃 띠 · 보라 스위트피 · 세로 꽃 테두리 · 길쭉한 초록 잎) | B5 [열람] |
| 기마르 메트로 입구 | 주철을 식물 모양으로. 표준 부품 조합(난간 카르투슈 「M」, 금속 막대 틀에 끼우는 방패꼴 장식판). 유형: 앙투라주(지붕 없는 울타리, 가장 흔함) · 에디퀼(유리 지붕, 별명 「잠자리」) · 파빌리온. 간판 글자는 기마르가 직접 그림(1902년 확정). 철은 **녹청(verdigris)을 흉내 낸 초록**으로 칠함. 등은 붉은 주황 구슬 — 눈 · 꽃에 비유 | B3 [열람]. 수량은 출처마다 다름: 141(아크데일리 · 스미소니언) / 167(RATP) / 앙투라주 154(위키) — 신뢰 낮음 |
| 비어즐리 | 《살로메》(1894) — 음영 없이 선과 **검은 덩어리 · 빈 면**으로만. 중기엔 검은 덩어리 · 음각 공간이 강하고, 후기(《머리타래의 겁탈》)엔 가는 선 밀도가 높아짐(디지털 분석 논문) | B7 [검색 요약만] |
| 티파니 유리 | 티파니는 동박(copper foil) 기법으로 유명하나 납 케임도 씀. 납선은 옷 솔기 · 팔 모양을 따라감. 선은 "가능한 한 가늘게", 구조상 필요할 때만 굵게. 같은 굵기도 큰 판에선 더 가늘어 보임 | B8 [검색 요약만] |
| 아르누보 UI 가이드(daisyUI) | 색: 크림 · 세이지 · 탁한 청록 · 자두색 · 먼지 낀 장미 · 앤티크 금(밝은 원색 아님). 서체: 장식 서체는 이름 · 짧은 제목만, 본문은 행간 넉넉한 세리프. 모양: 채찍 곡선 · 덩굴 · 꽃잎 · 긴 아치 · 타원 틀, 직선 모서리 적게. **세부는 틀과 모서리에, 가운데는 고요히**. 밀도 중간. 모션: 덩굴 · 곡선은 경로를 따라 그리고, 꽃 틀이 열리고, 이미지는 겹친 인쇄처럼 서서히 | A2 [열람] |

---

## 3. 빅토리아 과학 기구 · 스팀펑크

| 기구 | UI에 쓸 원리 | 근거 |
| --- | --- | --- |
| 회중시계 무브먼트 | 18,000 / 21,600 vph(옛 · 저가) → 28,800 vph(현대 표준, 4 Hz = 초당 8틱). 한 번 진동 = 2틱. 밸런스 진폭 270–310°(완전히 감았을 때) — 한쪽 기준인지 전체인지는 출처마다 다름 | D1 · D2 [검색 요약만] |
| 톱니 열 | 맞물린 두 톱니: ω1/ω2 = −N2/N1(반대 방향). 맞물림을 맞추려면 종동 톱니에 반 피치 위상을 더함(수동 조정 필요할 수 있음). 회전 중심 = `transform-origin` 톱니 중심 | D3 [검색 요약만] |
| 오러리 | 1764년 벤저민 마틴: 동심 관(coaxial tubes)에 꽂힌 황동 팔에 행성. 톱니 열이 공전 주기 정확도를 정함. 19세기 중반 런던 뉴턴 사 오러리(황동 · 종이 · 나무 · 상아) | D4 [검색 요약만]. 실제 잇수 표는 못 찾음 |
| 압력계 바늘 | 감쇠비 ζ: 0 무감쇠 · <1 넘침 진동 · 1 임계(넘침 없이 가장 빠름) · >1 과감쇠. 임계 감쇠 c = 2√(mk). 스프링은 시간 대신 강성 · 감쇠 · 질량으로 정하고 지속 시간은 결과로 나옴 | D5 [검색 요약만] |
| 버니어 | 버니어 10눈 = 본척 9눈 → 최소 눈금 0.1눈. 일반식: (N+1) 버니어 눈 = N 본척 눈 | D6 [검색 요약만] |
| 나침반 장미 · 경위도 | 1.2절 표 참고 | D8 [열람] |
| 박물학 도판 | 하켈 《자연의 예술 형태》(1899–1904) 석판 100장 — 방사 대칭 · 반복 단위의 교과서 | G6 [열람] |
| 스팀펑크 UI 가이드(daisyUI) | 기계로서의 화면(발명가 진열장 · 제어반), 틀 안의 틀, 경첩 · 죔쇠까지 장치의 일부. 재료: 황동 · 구리 · 철 · 어두운 나무 · 양피지 · 그을음. 라벨은 각인된 작은 대문자 + **고정폭 숫자**(계기 · 좌표). 모션: 단추는 눌려 들어가고, 레버는 버티다 풀리고, 연결된 톱니가 같이 돌고, 바늘이 쓸고, 밸브가 차례로 켜짐 — "조작에 무게와 인과를" | A1 [열람] |

> 재료감 경고: A1이 권하는 두꺼운 베벨 · 단단한 그림자 · 그을음 · 녹 · 노이즈는 사용자가 거절한 "광택 · 금속 그라디언트 · 장난감 느낌"과 같은 쪽이다. **채택하지 않는다.** 채택: 고정폭 숫자, 작은 대문자 라벨, 인과적인 연쇄 모션.

---

## 4. 빅토리아 탐정 · 범죄학 시각 자료

| 자료 | 형태 | UI 대응 | 근거 |
| --- | --- | --- | --- |
| 베르티옹 신원 카드 | 1879년 파리 경찰 서기 알퐁스 베르티옹 고안. 앞면 = 정면 · 옆얼굴 사진 나란히, 뒷면 = 이름 · 14개 고정 측정값 · 얼굴 · 몸 특징 분류 · 흉터 · 문신. 복잡한 색인법으로 정리 | **위키 인물 카드 = 앞(초상 둘) / 뒤(고정 항목 표)** — 뒤집기 전환. 고정 항목 수가 정해진 서식 | E1 [열람] · The Met 306804(1893 신원 사진 — 알부민 인화, 공개 도메인) [열람] |
| 베르티옹 「인상 특징 일람표(portrait parlé)」 ca.1909 | 귀 말림 · 이마 주름 · 턱 기울기 같은 특징을 한 장에 모은 경찰 서기용 요약표 | 위키 문서의 "특징 비교표" · 노드 보드의 범례 판 | E4 [열람]. The Met 289245 API `isPublicDomain: true` [열람] — 다만 검색 요약은 "권리 제한으로 확대 불가"라 했음(어긋남, 신뢰 낮음 → 사용 전 개별 페이지 확인) |
| 《스트랜드》 · 패짓 삽화 | 1.1절 | 원고 화면의 삽화 자리 · 장 머리 | E2 · E3 |
| 신문 사건 기사 | 1면 = 색인형 | 서재 목록 · 타임라인 | C8 (신뢰 낮음) |

범죄 현장 사진 · 지문 카드 · 스코틀랜드 야드 기록은 이번엔 검색 한도로 1차 자료를 찾지 못했다(남은 일).

---

## 5. UI · 웹 · 앱에 옮긴 사례와 주의점

| 사례 · 논의 | 요지 | 근거 |
| --- | --- | --- |
| daisyUI 스팀펑크 / 아르누보 트렌드 페이지 | 위 2 · 3절. 두 가이드 모두 "읽는 면은 지킨다"는 단서를 단다 | A1 · A2 [열람] |
| 스큐어모피즘 비판(2012년 전후 애플 논쟁) | 실물처럼 생긴 컨트롤이 **불가능한 조작을 암시**(돌릴 수 없는 손잡이), 기대대로 안 움직이면 좌절, 겉모습에 끌려 기능을 놓침, 일관성 포기. 옹호: 지각된 행위 지원성(노먼), 재미, 익숙한 정신 모델 | A3 [검색 요약만] (Fast Company · Scientific American · ustwo · Tate) |
| 스팀펑크 UI의 사용성 연구 | **못 찾음.** 스팀펑크 한정 비판은 일반 스큐어모피즘 논의에서 미루어 짐작한 것 | — |
| Dribbble · Behance 아르누보 / 빅토리아 UI 사례 | **못 찾음**(검색 한 번에 결과 없음, 이후 한도 소진). 다음 세션에서 "Art Nouveau dashboard", "Mucha UI"로 직접 탐색 필요 | — |
| CSS 「빅토리아 플레이빌」 테마(mxtxt) | 괘선 위계(굵은 · 겹괘), 점선 지시선, 마지막 단락 아래 괘 생략 — **역사 자료가 아니라 구현 사례**로 읽음 | C4 [열람] |
| CSS `border-image` · 9조각(9-slice) | 이미지 하나를 3×3으로 잘라 모서리는 고정, 변은 늘이거나 반복. SVG 원본 가능(조각 값은 SVG 좌표). 모서리 장식이 크면 테두리도 두꺼워짐. **`border-radius`와 같이 쓰면 둥근 모서리가 무시됨**. `fill` 키워드로 가운데도 채움. 인라인 SVG보다 외부 파일이 안전 | F2 [검색 요약만] — 안드로이드의 9-patch와 같은 원리 |
| 기요셰 생성기 | 톰 베다드의 오래된 웹 생성기, 로제트 · 띠 · 틀 · 바탕을 골라 SVG/PDF로 내려받는 무료 생성기(베지어 경로라 확대 가능), Framer 컴포넌트, React/Svelte 「Guilloche Shader」. 원리: 하이포트로코이드 · 에피트로코이드 · 사인파, 안 · 밖 포락선 사이를 채움. SymmetryWorks는 가는 곡선 하나를 복제 · 이동해 만듦 | F3 [검색 요약만] |
| SVG 선 그리기 | `pathLength="1"` + `stroke-dasharray="1"` + `stroke-dashoffset` 1→0. 경로 길이와 무관하게 같은 값으로 "그려지는" 효과 | F4 [열람] (MDN; 기법 예시는 페이지 밖 일반 지식으로 보충됨) |

---

## 6. 장식 문법 — SVG/CSS로 그리는 구성 규칙

원천의 공통 규칙부터. 오웬 존스 《장식의 문법》(1856)의 명제 8 · 9: 모든 장식은 **기하학적 구성**에 바탕을 두고, 면 장식의 모든 선은 **부모 줄기에서 흘러나와** 가지 · 뿌리까지 거슬러 갈 수 있어야 한다(A4 [검색 요약만]). 아래 규칙은 이 두 명제 + 위 사례를 우리 앱의 단위로 옮긴 **제안**이다(수치는 [제안], 출처 아님).

### 6.1 공통 단위

- 기준 격자 4 dp. 장식 선 굵기 3단: **머리카락 0.75 dp · 가는 1 dp · 굵은 2 dp**(굵은 : 가는 = 2 : 1, 겹괘 간격 = 굵은 선 굵기). 3 dp 이상은 쓰지 않는다(티파니 원칙 "가능한 한 가늘게" — B8).
- 색 [제안 — 토큰 이름은 tokens/themes에서 확인 안 됨]: 장식 선은 먹 회색 70% 또는 본문 글자색 30–45% 투명도. 강조색(보라 · 남보라 · 금 · 라일락 은)은 **선 하나 · 점 하나** 단위로만.
- 곡률: 원호보다 **3차 베지어**. 채찍 곡선은 두 손잡이 길이를 다르게(예: 0.6 : 0.25) — 비대칭이 아르누보, 같으면 빅토리아 두루마리.
- 끝 처리: 장식 선 끝은 `stroke-linecap: round` + 끝에 지름 = 선 굵기 × 2.5 의 점(「열매」) 하나. 강하게 단계에서만 끝을 가늘어지게(외곽선 채우기로 그림).

### 6.2 요소별 규칙

| 요소 | 대칭 축 | 반복 단위 | 선 굵기 · 비율 | 곡률 · 기타 | 구현 |
| --- | --- | --- | --- | --- | --- |
| **테두리(frame)** | 상하 · 좌우 2축(빅토리아) / 대각 1축(아르누보: 한 모서리에서 뿌리) | 모서리 조각 1개를 회전 · 반전해 4개. 변은 반복 단위(예: 24 dp 마다 점 하나)나 단순 직선 | 바깥 굵은 2 + 안쪽 가는 1, 간격 3 dp("굵고 가는 겹괘") | 모서리 반지름 0(직각) 또는 안쪽으로 파인 오목 모서리(r = 8 dp) — 둥근 볼록 모서리는 「장난감」 느낌이라 피함 | 9조각: 웹 `border-image`(radius 금지), 컴포즈 `drawBehind`로 모서리 SVG 4개 + 변 선 |
| **모서리(corner)** | 대각선(45°) 축 대칭 | 기본 L자 + 장식 1개(점 · 작은 마름모 · 잎) | L자 다리 길이 = 모서리 장식 크기 × 1.5 | 아르누보형: L자 대신 모서리에서 출발한 S 곡선 하나가 한 변을 따라 1/4쯤 가다 사라짐 | SVG 24 × 24 viewBox, 4방향 `transform: scale(-1,1)` 등 |
| **괘선(rule)** | 가운데 수직 축 | 가운데 메달 1 + 좌우로 뻗는 선 | 홑괘 1 · 겹괘(1+1, 간격 2) · 굵고 가는 겹괘(2+1) · 점선 지시선(점 1, 간격 4) | 끝으로 갈수록 가늘어짐(1→0.5) 또는 끝에 점 | 웹: `linear-gradient` 배경 · SVG. 컴포즈: `Canvas` |
| **메달(medallion)** | 방사 대칭 n = 4 · 6 · 8 · 12 | 꽃잎 · 톱니 1개를 360/n 도씩 회전 | 바깥 고리 1, 안쪽 고리 0.75, 고리 간격 = 지름의 8% | 《실버 팰리스》 자막 틀의 "꽃 · 톱니 원형 메달" 대응(silver-palace-ui.md K1). 톱니 수는 12(시계 문자판) 권장 | `<use>` 회전 복제 |
| **카르투슈(cartouche)** | 좌우 대칭 1축 | 좌측 반쪽을 그려 반전 | 테 1 + 안쪽 머리카락 0.75 | 양 끝 오목(안으로 파인 반원) 또는 두루마리 말림. 안에 글자 하나 · 숫자 | 기마르 「M」 카르투슈처럼 **한 부품을 여러 크기에** — 가로만 늘어나는 3조각(좌 끝 · 가운데 반복 · 우 끝) |
| **덩굴(vine)** | 없음(비대칭) | 줄기 하나 + 잎 · 덩굴손을 줄기 위 일정 간격(길이의 15–25%)마다 교대로 | 줄기 1, 잎맥 0.75. 줄기에서 멀어질수록 가늘게 | 존스 명제 9: 모든 잎은 줄기에서 나와야 함(떠 있는 잎 금지). 채찍 곡선 = 비대칭 S + 한쪽 닻 | 경로 1개 + `pathLength=1` 그리기 모션 |
| **기요셰(guilloché)** | 방사(로제트) · 평행 이동(띠) | 로제트: 하이포트로코이드 x = (R−r)cos t + d·cos((R−r)t/r), y = (R−r)sin t − d·sin((R−r)t/r). R/r = p/q(기약분수)면 꼭짓점 p개, q바퀴 돌고 닫힘 [일반 지식 — 공식은 F1이 말한 하이포트로코이드의 표준식]. 띠: 사인파 N개, 위상 2π·i/N씩 밀기 | 0.5 dp 머리카락 · 투명도 15–30% — 면 전체가 회색 결로 보여야 함 | 곡선 수가 많을수록 "돈 같은" 무게. 바탕 결로만 쓰고 글자 뒤엔 두지 않음 | 생성은 빌드 때(파이썬 · JS)로 SVG 경로 미리 만들기 — 앱 안에서 매 프레임 계산 금지 |
| **나침반 장미** | 8 · 16 · 32 방사 | 4 → 8 → 16 → 32 이등분, 차수가 낮을수록 길고 진함 | 주방위 1, 반풍 0.75, 사분풍 0.5 | 북쪽에만 장식(백합 대신 작은 별 · 마름모) — 방향 하나가 특별함을 보여 줌 | 노드 보드의 "중심 단서" 표식 · 로딩 |
| **눈금(scale)** | 원호 · 직선 | 큰 눈 10칸마다, 중간 5칸, 작은 1칸 | 길이 비 1 : 0.6 : 0.35, 굵기 1 : 0.75 : 0.5 | 버니어(10 : 9)를 겹치면 "정밀함"의 장식이 됨 | 진행률 · 슬라이더 · 시간 선 |

### 6.3 서체 · 글자 장식

- 서체 섞기는 **2종 + 숫자 1종**까지(빅토리아식 4–5종 혼합은 앱엔 과함): 제목 장식 서체 1(사용자 첨부 Silvernia Display — 라이선스 확인 필요), 본문 명조 1, 고정폭 숫자 1.
- 큰 제목만 넓은 자간 대문자(+0.12–0.2 em), 작은 라벨은 작은 대문자 + 자간 +0.08 em.
- 장식 머리글자는 **위키 문서 첫 문단 · 장(章) 첫 메시지**에만, 한 화면에 1개.
- 색 목활자 효과(강하게): 같은 글자를 선 획(outline) + 1 dp 아래 · 오른쪽으로 밀린 면 획 두 겹 — 금속 그라디언트 대신 "두 번 찍힌 인쇄"로 깊이를 냄.

---

## 7. 움직임 문법 — 원리와 수치

모든 수치 옆에 근거를 단다. **[출처]** = 위 출처표에 있는 값, **[계산]** = 그 공식으로 계산, **[제안]** = UI용으로 고른 값.

### 7.1 시계 — 틱과 스윕

| 항목 | 값 | 근거 |
| --- | --- | --- |
| 빅토리아 시대풍 틱 | 18,000 vph = 초당 5틱 → **200 ms 간격** | [출처] 옛 무브먼트 18,000 · 21,600 vph(D1) → [계산] 18,000/3,600 = 5 |
| 현대 "부드러운 스윕" | 28,800 vph = 초당 8틱 → 125 ms 간격 | [출처] D1 |
| 틱 한 번의 모양 | 각 틱은 60–80 ms 안에 이동 + 잠깐 정지. 이동 끝에 1–2° 되튐 | [제안] — 이스케이프먼트가 톱니를 "잡았다 놓는" 느낌 |
| 밸런스 바퀴 "숨쉬기" | 실제는 한 진동 = 2틱 → 2.5 Hz(400 ms). UI에선 10배 느리게 **4 s 주기**, 진폭 ±12°(실제 270–310°를 축소) | [출처] D1 · D2 → [제안] |
| 적용 | 로딩 표식 · 홈 모래시계 주변 링 · 저장 중 표시. 초당 5틱은 시각적으로 "째깍"이 분명하면서 120 Hz 화면에서도 부드럽다 | [제안] |

### 7.2 톱니

| 항목 | 값 | 근거 |
| --- | --- | --- |
| 속도비 | ω1/ω2 = −N2/N1 — 예: 구동 12잇 · 종동 30잇 → 종동은 2.5배 느리게 반대 방향 | [출처] D3 · [계산] |
| 맞물림 위상 | 종동 톱니 초기 각 = 반 피치(180°/N2)만큼 밀기 | [출처] D3(수동 조정 필요할 수 있음) |
| 잇수 선택 | 서로소(예 12 : 29)면 같은 이가 늦게 다시 만남 — 반복이 덜 눈에 띔 | [일반 지식] 「헌팅 투스」 |
| 오러리 비(행성 링) | 금성 : 지구 = 1.6255 ≈ **13 : 8**(1.625) · 수성 4.152 ≈ 54 : 13 · 화성 0.5317 ≈ 8 : 15 · 달(삭망월) 235 : 19 = 12.368 / 년 | [계산] 공전 주기(일) 87.97 · 224.70 · 365.26 · 686.98 — 공전 주기 값과 메톤 주기(235삭망월 ≈ 19년)는 [일반 지식] |
| 속도 기준 | 가장 바깥 링 1바퀴 = 60 s(배경), 사용자 조작 중엔 정지 | [제안] — 장식 회전이 읽기를 방해하지 않게 |

### 7.3 밸브 · 압력계 바늘 — 감쇠 진동

질량 m = 1 로 두고 강성 k · 감쇠비 ζ에서 계산: ω0 = √k, 진동 주기 Td = 2π / (ω0·√(1−ζ²)), 넘침 = exp(−ζπ/√(1−ζ²)), 2% 정착 ≈ 4/(ζ·ω0). ζ 구간과 c = 2√(mk)는 [출처] D5, 주기 · 넘침 · 정착 공식은 표준 2차계 결과 [일반 지식], 수치는 [계산].

| 용도 | k | ζ | 진동 주기 | 넘침 | 정착 | 느낌 |
| --- | --- | --- | --- | --- | --- | --- |
| 기본(값 바뀜 · 진행률) | 200 | 0.7 | 622 ms | 4.6% | 404 ms | 바늘이 살짝 지나쳤다 돌아옴. **선으로만** 기본값 |
| 확인(저장 · 단서 연결) | 400 | 0.5 | 363 ms | 16% | 400 ms | 또렷한 한 번 출렁. 강하게 단계 |
| 경고 · 과부하(오류 토스트의 표식) | 170 | 0.3 | 505 ms | 37% | 1,023 ms | 두세 번 떨림. 드물게만 |
| 시트 · 패널 이동 | 1,500 | 0.5 이상 | 187 ms | ≤16% | 207 ms | 빠름. 넘침 없애려면 ζ=1 |

> 참고: 컴포즈 `spring()`의 상수(예: `DampingRatioMediumBouncy` = 0.5, `StiffnessMediumLow` = 400, `StiffnessLow` = 200)와 위 표가 그대로 맞물린다 — 상수 값은 [일반 지식], 코드에 넣기 전 문서 확인.

### 7.4 증기

- 원리: 증기는 **위로 가며 퍼지고 옅어짐**. 입자 하나 = 원(지름 4→16 dp), 투명도 0.35→0, 수직 상승 24–40 dp, 좌우 흔들림 ±4 dp(사인 1주기), 수명 1.2–1.8 s, 0.2 s 간격으로 3–5개. [제안] — 이번 조사에서 증기 모션 1차 자료는 못 찾음.
- 쓸 곳: "열이 남"(동기화 중 · 내보내는 중)을 알리는 아주 작은 표식. 화면 전체 연기 효과는 금지.

### 7.5 덩굴 자람(아르누보)

- 원리: 줄기가 먼저 그려지고, 잎 · 덩굴손이 줄기의 해당 지점을 지나간 직후 피어남(존스 명제 9의 "줄기에서 나온다"를 시간으로 옮김).
- 수치 [제안]: 줄기 `stroke-dashoffset` 1→0, **600–900 ms**, 감속(ease-out, 예: cubic-bezier(0.2, 0.7, 0.2, 1)). 잎은 줄기 지점 통과 후 60–80 ms 간격 순차, 각 잎 크기 0→1 · 180 ms. 끝 "열매" 점은 마지막에 120 ms.
- 기법: `pathLength="1"`(F4).

### 7.6 인쇄 · 종이

- "겹친 인쇄처럼 서서히"(A2): 이미지 · 카드가 나타날 때 **선 층 → 면 층** 순서로 80–120 ms 차이를 두고 나타남 — 색 목활자의 두 번 찍기(C7)와 같은 원리. [제안]
- 카드 뒤집기(베르티옹 앞/뒤): Y축 회전 180°, 360–420 ms, 90°에서 내용 교체. 원근(perspective)은 약하게(카메라 거리 = 카드 폭 × 8). [제안]

### 7.7 줄여야 할 때

- 시스템 "애니메이션 줄이기"가 켜지면: 회전 · 진동 · 증기 · 덩굴 그리기 → 모두 끔, 투명도 전환 150 ms만.
- 장식 반복 모션(톱니 · 링 · 숨쉬기)은 **한 화면에 하나**. 사용자가 입력 중이면 멈춤.

---

## 8. Civilight에 옮길 원리

두 단계로 나눈다.

- **선으로만**: 장식은 머리카락 · 가는 선과 점 · 작은 메달뿐. 면 채움 없음. 강조색은 선 하나 · 점 하나 단위. 모션은 7절 기본값(ζ 0.7)과 틱만.
- **강하게**: 선 밀도를 올리고(겹괘 · 기요셰 바탕 결 · 덩굴), **검은 덩어리**(비어즐리식 먹 면)와 큰 장식 제목, 모션(덩굴 자람 · 톱니 · 바늘 출렁 ζ 0.5)을 더한다. **그래도 금속 그라디언트 · 광택 · 베벨 · 그을음 질감 · 과한 색은 없다.** "강함"은 재료가 아니라 **선의 양 · 먹의 면적 · 움직임의 양**으로 낸다.

| 화면 | 선으로만 | 강하게 |
| --- | --- | --- |
| **홈(모래시계 무대)** | 모래시계 둘레에 가는 원 하나 + 12눈금(큰 눈 4개). 초당 5틱으로 한 눈금씩 움직이는 점 하나 | 둘레에 동심 링 2–3개(오러리 13 : 8 속도비로 같은 방향 회전 — 반대 방향은 맞물린 톱니일 때만, 바깥 링 60 s/바퀴) + 하이포트로코이드 기요셰 로제트 바탕(투명도 15%). 모래시계 아래 나침반 장미 16방위 |
| **서재** | 카드 사이 홑괘. 각 카드 오른쪽 위에 작은 번호 카르투슈(담배 카드 연작 번호) | 신문 1면처럼 빽빽한 칸 + 겹괘(2+1) 구획, 칸 머리에 작은 대문자 라벨. 카드 비율 1 : 1.75(담배 카드) |
| **프로젝트 개요** | 제목 아래 "가운데 메달 + 좌우 괘선"(실버 팰리스 자막 틀) | 제목을 줄에 매단 구성(《스트랜드》 표지) + 모서리 명판에 메타(만든 날 · 장 수). 제목은 색 목활자식 두 겹 |
| **원고(채팅형)** | 장 구분 = 가운데 ❦ 하나 + 좌우 머리카락 괘. 메시지 틀 없음 | 장 첫 메시지에 장식 머리글자(틀 두른 사각 + 덩굴 바탕). 삽화 자리는 패짓식 펜 선 테두리 |
| **노드(추리 보드)** | 연결선은 가는 1 dp 직선 · 베지어. 노드 연결 순간 바늘 출렁(ζ 0.7) 대신 선이 0→1로 그려짐(300 ms) | 중심 단서에 나침반 장미 표식, 연결선은 덩굴 문법(줄기에서 잎이 나듯 하위 단서가 피어남). 배경에 베르티옹 일람표식 옅은 격자 |
| **위키 문서** | 문서 머리 = 겹괘 + 작은 메달. 인물 카드 = 베르티옹 앞면(초상 칸 2 나란히 · 빈 칸이면 실루엣 선) | 인물 카드 뒤집기(앞 초상 / 뒤 고정 항목 표, 360–420 ms). 첫 문단 장식 머리글자. 표는 점선 지시선 |
| **사이드 패널** | 패널 안쪽 가장자리에 세로 겹괘(1+1) 하나 | 패널 위 모서리 하나에 뿌리를 둔 채찍 곡선 덩굴이 가장자리를 1/4쯤 따라 내려옴(열릴 때 덩굴 자람 600 ms). 반대 모서리는 비움(아르누보 비대칭) |
| **설정** | 항목 사이 점선 지시선(이름 ……… 값). 스위치는 그대로 | 묶음 머리에 작은 카르투슈. 숫자 값은 고정폭 + 버니어 눈금 슬라이더 |
| **시트** | 시트 위 손잡이 대신 짧은 괘 + 점 하나 | 시트 윗변 = 9조각 테두리(굵고 가는 겹괘, 오목 모서리). 올라올 때 스프링 k 1,500 · ζ 1 |
| **토스트** | 왼쪽에 2 dp 강조색 세로선 하나 | 왼쪽에 작은 압력계 바늘 표식 — 성공 ζ 0.7, 경고 ζ 0.3(드물게) |
| **빈 화면** | 가운데 플러롱 하나 + 한 줄 안내(빈 면이 주인공) | 비어즐리식: 화면 아래 1/3을 먹 면으로 채우고 위에 흰 선 덩굴 하나 — 검은 덩어리 + 빈 면의 대비 |
| **로딩** | 12눈금 원 + 초당 5틱 점 | 맞물린 톱니 2개(12 : 29, 반 피치 위상) 머리카락 선, 또는 기요셰 로제트가 선 그리기로 완성되어 가는 진행 표시 |

### 8.1 하지 말 것(원천에서 온 함정)

- 황동 · 구리 재질 그라디언트, 리벳, 베벨, 그을음 · 녹 텍스처(A1의 재료 권고) — 사용자가 거절한 방향.
- 돌릴 수 없는데 돌릴 것처럼 생긴 손잡이 · 레버(A3 비판) — 장식 톱니는 **절대 누를 수 있어 보이면 안 됨**(그림자 · 입체 없음, 선만).
- 본문 · 라벨에 장식 서체(A2, B6).
- 한 화면에 반복 모션 둘 이상.
- 기요셰 결을 글자 바로 뒤에(읽기 방해).

---

## 9. 공개 도메인 · 자유 라이선스 소스

### 9.1 기관별

| 기관 | 라이선스 | 확인 방법 | 검색 키워드(제안) | 상태 |
| --- | --- | --- | --- | --- |
| The Met Open Access | 공개 도메인 작품 이미지 = CC0(2017-02부터) | 작품 페이지의 OA 표시 · API `isPublicDomain` | `trade card`, `Bertillon`, `Grammar of Ornament`, `Mucha`, `type specimen`, `watch movement` | 정책 [검색 요약만](허브 페이지 429) · 개별 작품 API [열람] |
| 리크스뮤지엄 | 공개 도메인 · CC0, 저작권 남은 것 일부 CC BY 4.0. 출처 표기 요청(의무 아님) | 작품별 저작권 표시 | `ornament`, `ornamentprent`, `boekband`, `instrument` | [열람] |
| 스미소니언 Open Access | CC0. 2020-02-25 약 280만 점으로 시작, 이후 450만 점(2차 보도) | 항목별 CC0 표시 | `orrery`, `pocket watch`, `trade card`, `cigarette card` | [검색 요약만] · 공식 페이지 [막힘](403) |
| Biodiversity Heritage Library | 공개 도메인 항목은 상업 이용 포함 자유. 저작권 남은 항목은 대개 CC BY-NC-SA 4.0. 메타데이터 CC0 | 항목의 Copyright Status | `Haeckel`, `botanical plates`, `ornament plants` | [열람] |
| Internet Archive | 항목마다 다름(PDM 1.0 · "no restrictions" 등) | 항목의 Rights · Usage 필드 | `specimens of printing types`, `wood type`, `grammar of ornament` | 항목 [열람] |
| Wikimedia Commons | 파일마다 다름 — 1856년 도판에 CC BY-SA를 붙인 업로드도 있음 | 파일 페이지 라이선스 틀 | `Guimard Métro`, `Mucha`, `Sidney Paget` | [검색 요약만] — 사진(기마르 입구 등)은 촬영자 저작권이 따로 있을 수 있음 |
| Old Book Illustrations | 그림 사용 제한 안 함, 다만 **공개 도메인 판정은 "추정"이며 권위 없음**. 글은 CC BY-NC-SA 4.0 | — | `Paget`, `ornament` | [열람] |
| fromoldbooks.org | **그림마다 다름** — 일부는 비상업 한정 | 그림별 상태 줄 | `Victorian border` | [검색 요약만] |
| Public Domain Review · PD Image Archive | 원 소장처 권리 표시를 그대로 붙임(2023년부터 기관별 "개방 순위"). PD Image Archive는 "의심 없이 재사용 가능한 것"만 1만여 장 | 글마다 권리 상자 | `wood type`, `Bertillon`, `ornament` | [열람](개별 글) |
| NYPL Digital Collections | 2016-01 공개 도메인 18만여 점 고해상도, "허가 필요 없음" — 단 미국 저작권 기준 "알려진 제한 없음" | 항목별 표시 | `trade cards`, `theatre programs` | [검색 요약만] |
| 미 의회도서관(LoC) | 공연 포스터 = "알려진 출판 제한 없음" — **CC0 아님**, 판단 책임은 이용자 | 항목 Rights Advisory | `Strobridge`, `theatrical poster 189*` | [검색 요약만] · 배경 페이지 [막힘] |
| 클리블랜드 미술관 | Public Domain 표시(“허가 없이 복사 · 수정 · 배포”) | 작품 페이지 | `Mucha Documents decoratifs` | [열람] |

### 9.2 바로 쓸 수 있는 자료(개별 확인)

| # | 자료 | URL | 라이선스 · 확인 | 쓸 곳 |
| --- | --- | --- | --- | --- |
| P1 | 페이지 사 《색 목활자 · 테두리 견본집》 1874 | https://archive.org/details/ldpd_10147342_000 | "제한 없음"(컬럼비아대 도서관) [열람] · PDR도 PD Worldwide | 테두리 반복 단위 · 두 겹 제목 |
| P2 | 같은 책 PDR 선별 | https://publicdomainreview.org/collection/specimens-of-chromatic-wood-type-and-borders-1874/ | PD Worldwide · No Additional Rights [열람] | 위와 같음 |
| P3 | 오웬 존스 《장식의 문법》 1856(크로모리소그래프) | https://www.metmuseum.org/art/collection/search/814025 | Met API `isPublicDomain: true` + 이미지 있음 [열람] (검색 요약 하나는 "제한"이라 했음 — 페이지에서 재확인) | 장식 문법 원리 · 도판 |
| P4 | 오웬 존스 《중국 장식 예》 1867 | https://www.metmuseum.org/art/collection/search/739504 | Met API PD [열람] | 반복 무늬 |
| P5 | 무하 《장식 자료집》 도판 41 | https://www.clevelandart.org/art/1969.239 | Public Domain [열람] | 아르누보 패널 구성 |
| P6 | 베르티옹 신원 사진(1893, 알부민 인화 — 카드 앞면의 정면 · 옆얼굴 사진) | https://www.metmuseum.org/art/collection/search/306804 | Met API PD + 이미지 있음 [열람] | 위키 인물 카드 앞면 |
| P7 | 베르티옹 인상 특징 일람표 ca.1909 | https://www.metmuseum.org/art/collection/search/289245 | Met API PD [열람] · PDR "PD Worldwide"(어긋나는 검색 요약 있음) | 특징 비교표 |
| P8 | 듀크 사 담배 카드 「Vesta Victoria」 ca.1891(알부민 사진 카드) | https://www.metmuseum.org/art/collection/search/649671 | Met API PD + 이미지 있음 [열람] | 카드 비율 · 연작 번호 |
| P9 | 하켈 《자연의 예술 형태》 100장 | https://archive.org/details/KunstformenDerNaturErnstHaeckel | Public Domain Mark 1.0 [열람] | 방사 대칭 메달 · 로딩 |
| P10 | 하켈 원본(BHL) | https://www.biodiversitylibrary.org/bibliography/102214 | BHL "저작권 보호 끝남" [검색 요약만] | 위와 같음 |
| P11 | 맥켈러 · 스미스 · 조던 《인쇄 활자 견본: 장식 · 테두리 · 모서리 · 괘 · 머리글자》(1892) | https://archive.org/details/specimensofprint00mackrich | [검색 요약만] — 권리 필드 미확인 | 모서리 · 괘 · 머리글자 |
| P12 | 패짓 삽화 모음 | https://www.oldbookillustrations.com/artists/paget-sidney | 사이트 판단 "추정" [검색 요약만] | 삽화 선 질감 참고 |
| P13 | LoC 1898 질레트 포스터 「Held by the enemy」 | https://www.loc.gov/resource/var.2060/ | "알려진 제한 없음" [검색 요약만] | 플레이빌 조판 |

### 9.3 폰트(OFL · 자유 라이선스)

Google Fonts 저장소(`github.com/google/fonts`)의 `ofl/<이름>/METADATA.pb`가 있는지만 확인했다([열람] — 폴더가 `ofl/`이면 OFL 배포). 글리프 · 품질은 안 봄.

| 역할 | 후보 | 확인 |
| --- | --- | --- |
| 한글 명조(본문 · 제목) | **Hahmlet**(Hypertype, OFL, 굵기 축 100–900 — 제목은 굵게 대비를 키워 디돈 느낌), Gowun Batang, Song Myung, Nanum Myeongjo | Hahmlet 메타데이터 [열람], 나머지 폴더 존재만 |
| 디돈 · 팻 페이스 | Bodoni Moda, Abril Fatface, Playfair Display, Libre Caslon Display, Old Standard TT | 폴더 존재 |
| 목활자 · 투스칸 · 장식 | Rye, Sancreek, Ewert, Limelight | 폴더 존재 |
| 펠 활자(17세기 복각, 빅토리아 책 느낌) | IM Fell English SC, IM Fell DW Pica | 폴더 존재 |
| 아르누보 | Elsie, Poiret One, Cormorant Infant, Marcellus, Cinzel Decorative | 폴더 존재. Arnold Böcklin 무료 복각 「Böcklins Universe」(페터 비겔)는 OFL이라는 검색 요약만 있음 — **신뢰 낮음** |
| 블랙레터(쓰지 말 것 권장, 참고만) | UnifrakturCook, Pirata One, Grenze Gotisch | 폴더 존재 |
| 플러롱 · 딩뱃 | **IM Fell Flowers 1 · 2** — 폰트 스쿼럴: OFL / CTAN README: "거의 자유" · 수정 금지 · 판매 금지 · 표기 필수 → **신뢰 낮음, 앱에 넣지 않음**. FivefoldOrnamentsEtc(fontlibrary, OFL + 모양은 공개 도메인이라는 검색 요약) — 페이지 내용 확인 못함 | 권장: 플러롱은 직접 SVG로 그림 |
| 제목(사용자 제공) | Silvernia Display Regular | 사용자 첨부. 라이선스 · 배포 가능 여부를 사용자에게 확인해야 저장소에 넣을 수 있음 |

---

## 10. 출처 표

| ID | 출처 | URL | 상태 | 라이선스 | 본 것 |
| --- | --- | --- | --- | --- | --- |
| A1 | daisyUI 「Steampunk」 트렌드 | https://trends.daisyui.com/trend/steampunk/ | [열람] | 웹 페이지(인용만) | 재료 · 서체 · 장식 배치 · 모션("무게와 인과") |
| A2 | daisyUI 「Art Nouveau」 트렌드 | https://trends.daisyui.com/trend/art-nouveau/ | [열람] | 〃 | 세부는 틀 · 모서리, 가운데 고요, 덩굴 경로 모션 |
| A3 | 스큐어모피즘 논쟁(Fast Company · Scientific American · ustwo · Tate) | https://www.fastcompany.com/1669879/can-we-please-move-past-apples-silly-faux-real-uis · https://www.scientificamerican.com/article/apple-shouldnt-make-software-look-like-real-objects/ · https://ustwo.com/blog/the-s--word/ · https://www.tate.org.uk/about-us/projects/transforming-artist-books/reflections/suspending-disbelief | [검색 요약만] | 〃 | 불가능한 조작 암시 · 일관성 · 옹호론 |
| A4 | 오웬 존스 37명제(명제 8 · 9) | https://www.readingdesign.org/grammar-of-ornament · https://library.unimelb.edu.au/teachingobjects/objects/the-grammar-of-ornament | [검색 요약만] | 원서 1856 PD | 기하 구성 · 부모 줄기 |
| B1 | V&A 「The whiplash」 | https://www.vam.ac.uk/articles/the-whiplash | [열람] | 웹 | S 곡선 · 호르타 · 기마르 · 비어즐리 |
| B2 | 위키백과 Whiplash (decorative art) | https://en.wikipedia.org/wiki/Whiplash_(decorative_art) | [열람] | CC BY-SA(글) | 오브리스트 1895 · 비대칭 · 닻 |
| B3 | 위키백과 Paris Métro entrances by Hector Guimard | https://en.wikipedia.org/wiki/Paris_M%C3%A9tro_entrances_by_Hector_Guimard | [열람](앞 10만 자) | CC BY-SA(글) · 사진은 Commons 개별 | 유형 · 표준 부품 · 녹청 초록 · 글자 |
| B3b | RATP · 아크데일리 · 스미소니언 매거진 · MoMA | https://www.ratp.fr/en/discover/heritage/hector-guimard · https://www.archdaily.com/870687 · https://www.smithsonianmag.com/smithsonian-institution/meet-the-designer-of-the-fanciful-subway-entrances-to-the-paris-metro-180981369/ · https://www.moma.org/collection/works/2393 | [검색 요약만] | 웹 | 모듈 5유형, 수량 어긋남 |
| B4 | 무하 후광 — Google Arts & Culture · madegooddesigns | https://artsandculture.google.com/story/twXhz2r4ORCOKA · https://madegooddesigns.com/art-nouveau-graphic-design/ | [검색 요약만] · 신뢰 낮음(후자) | 웹 | 후광 · 「Style Mucha」 |
| B5 | 클리블랜드 미술관 무하 도판 41 | https://www.clevelandart.org/art/1969.239 | [열람] | Public Domain | 4칸 식물 패널 |
| B6 | 위키백과 Arnold Böcklin (typeface) | https://en.wikipedia.org/wiki/Arnold_B%C3%B6cklin_(typeface) | [열람] | CC BY-SA(글) | 1904 · 골격 · 무료 복각 존재 |
| B7 | 비어즐리 — V&A · Victorian Web · Atlantis Press 논문 | https://www.vam.ac.uk/articles/aubrey-beardsley-decadence-desire · https://victorianweb.org/art/illustration/beardsley/taylor13.html · https://www.atlantis-press.com/article/126026610.pdf | [검색 요약만] | 웹 | 흑백 · 빈 면 · 시기별 선 밀도 |
| B8 | 티파니 · 납선 — 모스 박물관 · VMFA · 시러큐스(오디) | https://www.morsemuseum.org/on-exhibit/secrets-of-tiffany-glassmaking · https://vmfa.museum/tours/?p=642 · https://surface.syr.edu/istpub/159 | [검색 요약만] | 웹 | 선은 가늘게 · 구조일 때만 굵게 |
| C1 | 위키백과 Didone · Fat face | https://en.wikipedia.org/wiki/Didone_(typography) · https://en.wikipedia.org/wiki/Fat_face | [검색 요약만] | CC BY-SA | 연대 |
| C3 | 텍사스대 Rob Roy Kelly 목활자 컬렉션(투스칸) | https://rrk.finearts.utexas.edu/?p=1044 · https://rrk.finearts.utexas.edu/woodtype/antique/tuscan/antique-tuscan-6-line/ | [검색 요약만] | 웹 | 1838 앨런 · 1849 웰스 · 웹 |
| C4 | 「Victorian Playbill」 CSS 테마 문서(mxtxt) | https://mxtxt.github.io/pages/documentation/doctheme2.html | [열람] · 신뢰 낮음(역사 자료 아님) | 웹 | 조판 규칙 · 괘선 위계 |
| C5 | Fonts In Use 「Holloway's travelling theatre」 | https://www.fontsinuse.com/uses/29899/holloways-travelling-theatre | [검색 요약만] | 웹 | 프렌치 앤티크 → Playbill |
| C6 | 위키백과 Wood type | https://en.wikipedia.org/wiki/Wood_type | [검색 요약만] | CC BY-SA | 큰 크기는 나무 |
| C7 | PDR 색 목활자 견본집 1874 | https://publicdomainreview.org/collection/specimens-of-chromatic-wood-type-and-borders-1874/ | [열람] | PD Worldwide | 두 색 이상 겹침, 1841 · 1874 |
| C8 | 《더 타임스》 1면 — britishempire.co.uk 등 | https://britishempire.co.uk/resource/historicnewspapers.htm | [검색 요약만] · 신뢰 낮음 | 웹 | 1면 = 광고 · 색인 |
| C9 | 담배 카드 — 대영박물관 · CSGB | https://www.britishmuseum.org/collection/object/P_2006-0201-1 · https://csgb.co.uk/collecting/what-do-we-collect | [검색 요약만] | 웹 | 65 × 38 mm, 갑 크기가 정함 |
| D1 | 비트 수 — Gear Patrol 등 | https://www.gearpatrol.com/watches/a225365/a-guide-to-the-accurate-mesmerizing-high-beat-watch/ | [검색 요약만] | 웹 | 28,800 = 8틱/s, 옛 18,000 · 21,600 |
| D2 | 밸런스 진폭 — SJX | https://watchesbysjx.com/2020/02/positional-error-and-accuracy.html | [검색 요약만] | 웹 | 270–310° |
| D3 | 톱니비 · 반 피치 — microsims · 위키 AnimatedGears | https://dmccreary.github.io/microsims/sims/rotating-gears · https://commons.wikimedia.org/wiki/File:AnimatedGears.gif | [검색 요약만] | 웹 | ω1/ω2 = −N2/N1 |
| D4 | 오러리 — 과학박물관 그룹 · 옥스퍼드 과학사박물관 | https://collection.sciencemuseumgroup.org.uk/objects/co56210 · https://mhs.web.ox.ac.uk/orrery | [검색 요약만] | 웹 | 동심 관 구조 |
| D5 | 스프링 물리 — Josh Comeau · Motion | https://joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/ · https://motion.dev/dom/spring | [검색 요약만] | 웹 | ζ 구간 · c = 2√(mk) |
| D6 | 버니어 — 위키백과 · 더럼대 | https://en.wikipedia.org/wiki/Vernier_scale · https://www.durham.ac.uk/departments/academic/physics/labs/skills/vernier-scales/ | [검색 요약만] | 웹 | 10 : 9 |
| D8 | 위키백과 Compass rose | https://en.wikipedia.org/wiki/Compass_rose | [열람] | CC BY-SA | 4 · 8 · 16 · 32, 색 순서, 백합 · 십자 |
| E1 | NLM 「Visible Proofs」 베르티옹 | https://www.nlm.nih.gov/exhibition/visibleproofs/galleries/artifacts/bertillon.html | [열람] | 이미지 출처 표기: NYC Municipal Archives(라이선스 명시 없음) | 앞뒤 구성 · 14 측정 |
| E2 | 시드니 패짓 — 위키백과 · Victorian Web | https://en.wikipedia.org/wiki/Sidney_Paget · https://victorianweb.org/victorian/art/illustration/pagets/index.html | [검색 요약만] | PD(1908 사망) | 펜 · 담채, 망판 |
| E3 | 조지 찰스 헤이테 · 《스트랜드》 | https://en.wikipedia.org/wiki/George_Charles_Hait%C3%A9 · https://en.wikipedia.org/wiki/The_Strand_Magazine | [검색 요약만] | CC BY-SA | 표지 구성 |
| E4 | PDR 베르티옹 일람표 | https://publicdomainreview.org/collection/alphonse-bertillon-s-synoptic-table-of-physiognomic-traits-ca-1909/ | [열람] | PD Worldwide · Met CC0 | 용도 |
| F1 | 위키백과 Guilloché | https://en.wikipedia.org/wiki/Guilloch%C3%A9 | [열람] | CC BY-SA | 하이포트로코이드 · 쓰임 |
| F2 | `border-image` — MDN 블로그 · Smashing | https://developer.mozilla.org/en-US/blog/border-images-interop-2023 · https://www.smashingmagazine.com/2024/01/css-border-image-property | [검색 요약만] | 웹 | 9조각 · radius 충돌 |
| F3 | 기요셰 생성기 · 수학 | https://mathworld.wolfram.com/GuillochePattern.html · https://www.shadcn.io/shaders/guilloche-shader · https://www.framer.com/marketplace/components/guilloche/ | [검색 요약만] | 웹 | 곡선 종류 · 도구 |
| F4 | MDN `stroke-dashoffset` | https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-dashoffset | [열람] | CC BY-SA(글) | pathLength 기준 |
| G1 | The Met 공개 API(개별 작품) | https://collectionapi.metmuseum.org/public/collection/v1/objects/289245 (306804 · 649671 · 739504 · 814025 같은 방식) | [열람] | CC0(PD 작품) | `isPublicDomain` 확인 |
| G2 | 리크스뮤지엄 데이터 정책 | https://data.rijksmuseum.nl/policy | [열람] | — | PD · CC0 · CC BY |
| G3 | CTAN IM Fell Flowers README | https://tug.ctan.org/fonts/imfellflowers/README | [열람] | "거의 자유" | 수정 · 판매 금지 |
| G4 | BHL 저작권 · 재사용 | https://about.biodiversitylibrary.org/help/copyright-and-reuse/ | [열람] | — | PD · CC BY-NC-SA |
| G5 | Old Book Illustrations 이용 약관 | https://www.oldbookillustrations.com/terms-of-use/ | [열람] | — | 판정은 "추정" |
| G6 | Internet Archive 하켈 100장 | https://archive.org/details/KunstformenDerNaturErnstHaeckel | [열람] | PDM 1.0 | 300 dpi(메타는 600) |
| G7 | Internet Archive 페이지 견본집 | https://archive.org/details/ldpd_10147342_000 | [열람] | 제한 없음 | 1874 · 컬럼비아 |
| G8 | 스미소니언 OA 발표 · CC 블로그 | https://www.si.edu/newsdesk/releases/smithsonian-releases-28-million-free-images-broader-public-use · https://creativecommons.org/2020/02/27/smithsonian-releases-2-8-million-images-data-into-the-public-domain-using-cc0/ | [검색 요약만] · 공식 OA 페이지 [막힘] | CC0 | 280만(2020) → 450만(2차 보도) |
| G9 | NYPL 공개 도메인 공개(2016) | https://publicdomainreview.org/collections/nypl-release-187k-public-domain-images-in-hi-res | [검색 요약만] | PD | 18만여 점 |
| G10 | PDR 권리 표시 | https://www.publicdomainreview.org/rights-labelling-on-our-site | [검색 요약만] | — | 기관별 개방 순위 |
| G11 | LoC 공연 포스터 | https://www.loc.gov/pictures/collection/var/background.html | [막힘] · 항목은 [검색 요약만] | "알려진 제한 없음" | 1879–1910 중심 |
| G12 | Google Fonts 저장소 | https://github.com/google/fonts/tree/main/ofl | [열람](폴더 존재 확인) | OFL | 9.3절 |
| — | The Met OA 허브 · 스미소니언 OA · 폰트 스쿼럴 라이선스 · Fonts In Use 서체 페이지 · fontlibrary | 각 페이지 | [막힘](429 · 403 · 내용 없음) | — | — |

---

## 11. 남은 일

- 인쇄 괘선 이름 · 비율(옥스퍼드 괘 · 스카치 괘 · 부푼 괘)의 1차 자료(활자 견본집 P11 페이지 직접 열람).
- Dribbble · Behance의 아르누보 · 빅토리아 UI 실제 사례 수집.
- 범죄 현장 사진 · 지문 카드 · 스코틀랜드 야드 기록의 공개 도메인 원본.
- 한글 명조 4종 실제 렌더 비교(굵기 대비 · 세리프 끝).
- Silvernia Display 라이선스 확인(사용자에게).
- 컴포즈 `spring()` 상수 값 확인 후 7.3절 표와 연결.
