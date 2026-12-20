# 깊이 · 재질 · 빛 — 실버 팰리스 모티브 2판 시안용 조사

- 작성: 2026-12-20 · 시안 [`design/silver-palace-system/`](../design/silver-palace-system/) 2판용
- **요청**: 1판을 본 사용자 평 — 「겉보기만 가져온 느낌」 「지나치게 평면 레이어」 「이펙트가 많이 죽어 단조로운 미니멀리즘」 「현재 앱 인터페이스도 저것보단 화려하다」. 그래서 2판은 **깊이 층 · 재질 · 빛 · 늘 살아 있는 은은한 움직임**을 수치로 설계한다. 단, 억지 은빛 광택 · 서리유리 남발 · 색 과다 · 토글/스위치/버튼 테두리 광택은 금지. 풍부함은 **무대 · 배경 · 카드 재질 · 조명 · 순간 효과 · 전환**에 싣는다.
- **범위**: ① 《실버 팰리스》 UI의 깊이 · 재질 · 빛 묘사 ② 같은 계열 게임의 깊이 표현 ③ 웹 · 모바일에서 깊이를 싸게 내는 기법과 Compose 대응 ④ Material 3 · Apple HIG의 깊이 · 재질 원칙.
- **이미 있는 문서(되풀이하지 않음)**: [`sp-visual-survey.md`](sp-visual-survey.md) · [`sp-gap-fill-browser.md`](sp-gap-fill-browser.md)(프레임 직접 열람) · [`sp-launch-ui-screens.md`](sp-launch-ui-screens.md) · [`sp-motion-vfx.md`](sp-motion-vfx.md)(모션 토큰 · 비용 등급 A–D · 120Hz 예산) · [`ui-depth.md`](ui-depth.md)(앱 0.1.1.0의 표면/떠 있는 것 2단계) · [`3d-interface.md`](3d-interface.md)(유사 3D · 센서 시차 · 접근성) · [`adaptive-refresh-and-shader-cost.md`](adaptive-refresh-and-shader-cost.md) · [`reverse1999-ui.md`](reverse1999-ui.md) · [`bioshock-and-victorian-game-ui.md`](bioshock-and-victorian-game-ui.md) · [`kindred-aesthetic-ui-survey.md`](kindred-aesthetic-ui-survey.md).
- **방법**: 주 조사자가 기법 · 공식 문서를 직접 열람(3 · 4절). 1절(실버 팰리스 글 자료)과 2절(다른 게임)은 하위 조사 둘이 웹 검색 · 열람한 결과를 옮기고, 기존 문서의 프레임 열람 기록과 맞춰 보았다.
- **표기**
  - **[열람]**: 글을 열어 읽음. 모든 인용은 WebFetch 요약 모델을 거쳤으므로 원문 글자와 조금 다를 수 있다.
  - **[열람·하위]**: 하위 조사가 열람한 것. 주 조사자는 다시 열지 않았다.
  - **[검색 요약만]**: 검색 결과 요약만 봄.
  - **[이미지 열람·기존]**: 기존 문서에서 프레임을 직접 본 기록.
  - **[자체 정리]**: 출처 없이 이 문서가 정리한 일반 원리.
  - **출처값**: 출처에 적힌 수치. **제안값**: 이 문서가 정한 시작값으로, 화면에서 눈으로 맞춘다.
- **저작권**: 게임 화면 · UI · 캐릭터는 각 게임사 소유다. 이미지는 내려받거나 저장소에 넣지 않았고 주소와 묘사만 남긴다.

---

## 0. 2판 시안에 바로 쓸 규칙

1. **빛은 화면마다 하나, 왼쪽 위에서 비춘다.** 그림자 오프셋은 x:y = 1:2로 둔다(연직에서 약 27°). 근거는 Comeau의 「빛은 위 · 살짝 왼쪽, 세로 오프셋 = 가로 × 2」(출처값)와 실버 팰리스 편지 화면의 「왼쪽 위 비스듬한 스포트라이트」[이미지 열람·기존]. 한 화면에서 그림자 방향을 섞지 않는다.
2. **어두운 무대에서는 그림자보다 「빛 웅덩이」가 깊이를 만든다.** 먹 바탕(#0B–#15)에서는 Comeau · Ahlin의 검정 7–20% 그림자가 거의 안 보인다. 깊이는 네 겹으로 낸다(제안값).
   - ① 카드 밑에 무대 조명 웅덩이: 방사형, 바탕보다 명도 +6–10%.
   - ② 화면 가장자리 비네팅: 35–55% 어둡게.
   - ③ 카드 면: 바탕보다 명도 한 단계(+4–6%) 밝게.
   - ④ 위 가장자리 1px 밝은 선(흰 6–10%) + 짧고 진한 접지 그림자(검정 45–60%).
3. **그림자는 겹쳐 쌓고, 오프셋은 겹마다 두 배, 단계가 오를 때마다 바깥에 한 겹을 더한다.** Ahlin · Comeau의 겹친 그림자 구조(1·2·4·8·16px, 출처값)를 쓰되, 어두운 바탕에 맞게 알파를 올린다. 안쪽(접지) 겹이 가장 진하고 바깥으로 갈수록 옅다(Ahlin의 「또렷한 그림자」 배치). 쉬는 종이(e1) 세 겹의 제안값: `0.5px 1px 1px α.60, 1px 2px 3px α.35, 2px 4px 8px α.25`. e2는 네 겹, e3는 다섯 겹이며 전체 값은 3.1절 표.
4. **종이 들림은 네 단계(e0 바닥 · e1 놓임 · e2 들림 · e3 떠 있는 판).** 끌어 들면 카드는 `translateY −2dp`, `scale 1.02`, `rotate ±0.6°`(제안값)로 움직이고, 그림자는 **미리 그려 둔 e1 세트와 e2 세트의 알파를 교차 페이드**한다. 그림자의 오프셋 · 흐림 값 자체는 애니메이트하지 않는다. Comeau는 겹 그림자 애니메이트를 비권장하고, Compose 공식 예제도 그림자의 알파 · 색만 보간한다(출처). 「높이 오를수록 오프셋 · 흐림은 커지고 진하기는 낮아진다」는 Comeau의 원리(출처)는 두 세트의 값을 정할 때 쓴다. 버튼 · 토글에는 쓰지 않고 카드 · 종이에만 쓴다.
5. **층은 셋에서 다섯.** 무대 그림(뒤) / 소품 · 장식(중) / 종이 카드(UI 본체) / 빛줄기 · 먼지(앞) / 떠 있는 판(필요할 때만). 근거는 tvOS 겹 이미지 「2–5층, 앞 = 주인공 · 글, 중 = 보조 · 그림자, 뒤 = 불투명 바탕」(출처값). **글은 늘 앞 · 불투명 층에 둔다.**
6. **시차는 「거의 알아채지 못할 만큼」.** tvOS의 「almost unnoticeable」(출처)이 기준이다. 제안값은 다음과 같다.
   - 시간에 따른 표류: 뒤 ±4dp · 앞 ±8dp, 주기 24–40초, 리사주 곡선.
   - 손으로 끌 때: 뒤 −6dp · 앞 +10dp, 카드 기울기 최대 3°.
   - 비교: web.dev 3D 메뉴는 ±10°/±15°로 제한하고(출처값), vanilla-tilt 기본값은 15°(출처값)다. 둘 다 글 앱에는 크므로 3° 이내로 줄인다.
   - **센서(자이로) 시차는 기본 꺼짐**, 설정에서만 켠다. 기존 `3d-interface.md`가 「상시 센서 시차」를 금지했기 때문이다(충돌 표시).
7. **먼지는 빛 안에서만 보인다.** 제안값은 다음과 같다.
   - 펼친 화면 14–20개, 커버 화면 8–12개.
   - 지름 1–2.5dp, 불투명도 8–25%.
   - 위로 4–10dp/초씩 흔들리며 떠오르고, 한 알의 수명은 12–25초.
   - 먼 층 · 가까운 층 2–3겹으로 나눈다. 가까운 층은 크고 흐리고 빠르다.
   - 빛줄기 원뿔 밖에서는 불투명도를 0으로 둔다.
   - 카드를 끌면 반경 40dp 안의 먼지가 비켜 간다. 명일방주 분석이 「입자가 조작에 반응하지 않는다」를 약점으로 꼽은 것에 대한 답이다.
8. **빛줄기는 화면당 최대 하나, 아주 옅게.** 왼쪽 위 → 오른쪽 아래 원뿔, 불투명도 3–6%, 20–40초 주기로 ±2° 흔들림(제안값). 깜빡이지 않는다.
9. **종이 질감은 정지 타일로 한 번만 굽는다.** Codrops 양피지 조리법을 출발점으로 쓴다: `fractalNoise baseFrequency 0.04, numOctaves 5` + 확산 조명 `surfaceScale 2, azimuth 45, elevation 60`(출처값).
   - **빛 방향(방위각)은 1번 규칙의 왼쪽 위에 맞춘다.**
   - 섬유 결은 `baseFrequency 0.8–0.9, numOctaves 3–4`를 불투명도 3–5%로 겹친다(제안값).
   - 애니메이트하지 않는다(Codrops: 「SVG 필터 애니메이션은 비싸다」).
10. **금속 테는 그라디언트 없이 선 세 줄로 그린다.**
    - 바깥 1px 황동 α.55 → 2px 틈 → 안쪽 0.5px α.30.
    - 빛 쪽(위 · 왼쪽) 변에만 0.5px 밝은 선을 둔다(양각). 음각 홈은 반대로 아래 · 오른쪽 변이 밝다.
    - 모서리에만 작은 장식 한 점.
    - [자체 정리 · 제안값] 카드 · 액자 · 판 머리에만 쓰고, 토글 · 스위치 · 버튼에는 쓰지 않는다.
11. **늘 살아 있는 움직임은 셋만, 보일 때만 돈다.** 먼지 표류 · 빛줄기 흔들림 · 배경 시차 표류.
    - 무대 조명 「숨」: 명도 ±2%, 10초 주기(제안값).
    - 화면이 가려지거나 동작 줄이기가 켜지면 멈춘다.
    - 비용 등급은 `sp-motion-vfx.md` 5.3절의 A(계층 변환) · C(작은 면 AGSL) 안에서만 쓴다.
12. **전환은 관계를 말한다.** 근거는 명일방주(출처, 수치 없음)다.
    - 관련 화면 사이(서랍 → 문서): 확대.
    - 독립 기능 사이: 먹으로 어두워졌다가 밝아짐.
    - 떠 있는 판 뒤: 어둡게 덮음 35%. HIG 「밝은 콘텐츠 위 투명 유리에는 35% 어두운 덮개」가 출처값이다.
    - 지속 시간은 `sp-motion-vfx.md` 6절 토큰을 따른다.

> **주의 — 하한은 검증 안 됨.** 빛줄기 3–6% · 그레인 2–5% · 조명 숨 ±2% · 시차 ±4–8dp는 「넘지 말 것」 쪽에서 정한 값이고, **어두운 화면에서 보이기 시작하는 하한은 확인하지 않았다.** 1판의 문제가 「이펙트가 죽었다」였으므로 시안은 **범위의 위쪽 끝에서 시작해 눈으로 낮춘다.**

---

## 1. 《실버 팰리스》 UI의 깊이 · 재질 · 빛

### 1.0 먼저 알 것

- **글 자료에는 깊이 · 빛을 묘사한 리뷰 · 인터뷰가 사실상 없다.** 하위 조사가 약 30쪽을 열었다. 리뷰 · 공략은 기능 설명이 대부분이고, 시각 정보는 스크린샷 캡션에만 있다. 깊이 · 빛 정보의 주된 근거는 **기존 문서의 프레임 직접 열람**(`sp-visual-survey.md`, `sp-gap-fill-browser.md`)이다. 아래 표는 그 기록에서 깊이 · 빛만 뽑고, 이번에 찾은 글 자료를 보탠다.
- **이름**: 중국어 간체 정식명은 《白银之城》, 일본어는 『白銀の城』다. 기존 `silver-palace-ui.md`와 일치하며, 「银色宫殿」으로 검색하면 다른 게임만 나온다. 뽑기는 중국어 「破幕」, 일본어 「撃幕」, 영어 Revelation이다.
- **근거로 쓰지 않는 것**: TapTap 리뷰 44958223의 「거울면 반사 · 먼 조명 렌즈 플레어」. 「银色宫殿」 검색에서 나온 결과라 **어느 게임의 글인지 불명**이다.

### 1.1 화면별 — 층 · 빛 · 재질 · 움직임

| 화면 | 층(앞 · 뒤)과 빛 · 재질 | 근거 | 상태 |
| --- | --- | --- | --- |
| **메인 메뉴(Esc)** | 층 셋: 뒤 = 남색 · 금 아르누보 물결 그림 + 아래 흰 구름 바닥 / 중 = 위 가운데 거대한 천문 시계 문자판(가는 선 기하) / 앞 = 가로로 긴 **황동 진열장 막대**, 안에 정사각 아이콘 칸 두 줄, 막대 가운데에 주인공이 서 있음. 물체가 진열장 「안」에 들어 있는 무대 구성 | `sp-visual-survey.md` V2 | [이미지 열람·기존] |
| 〃 | 베타 체험기: 메뉴가 「gorgeous」하나 반응이 늦음 | playday.one | [열람·하위] |
| 〃 (엇갈림) | 시계 다이얼은 Esc 메뉴가 아니라 Tab 「Function Wheel」의 **Time 화면**이라는 공략(「다이얼을 돌려 시각을 고름」). 기존 V2 묘사(메뉴 위 큰 문자판)와 엇갈림. **둘 다 있을 수 있음 — 사람 확인 필요** | allthings.how time-of-day | [열람·하위] |
| **단서판** | 층: 뒤 = 짙은 숯빛 판 + 아주 옅은 장미창 · 별 기하 문양 여러 겹(트레이서리) / 중 = 줄기선 · 점선 연결 / 앞 = 종이 카드(흰 종이 테 사진 카드, 찢긴 회백 메모, 겹친 종이). 아래 띠는 **찢긴 종이 가장자리**가 판과 쟁반을 나눔 | `sp-visual-survey.md` I1 | [이미지 열람·기존] |
| 〃 | 결론이 나면 **「판이 어두워지고 삽화 결과가 뜬다」** — 빛 · 층에 관한 유일한 글 묘사. 앞 판이 뜰 때 뒤를 **어둡게 깔아 떼어 내는** 방식 | nerdschalk 「Journalist's Death」 | [열람·하위] |
| 〃 | 맞는 카드는 「제자리에 고정」, 틀린 카드는 저장소로. 저장소는 **오른쪽에서 판 위로 겹쳐 열림** | allthings.how 「Stolen Silver」 | [열람·하위] |
| 〃 | 튜토리얼 창 = **짙은 반투명 판 + 황동 가는 테**, 제목에서 금 덩굴 장식이 위로 솟음 | `sp-visual-survey.md` | [이미지 열람·기존] |
| **기억 금고** | 검은 공간에 깨진 종이 · 은 · 남색 조각 덩어리가 **떠 있고 스포트라이트**, 바닥에 빛나는 원, 탐정은 작게 서 있음. 「기억의 궁전」 은유가 가장 분명한 화면. **글 자료에서는 이 화면 이름 · 묘사를 찾지 못함**(Memory Vault라는 이름도 글에서는 미확인) | `sp-visual-survey.md` V2 | [이미지 열람·기존] / 글: 확인 못 함 |
| **사고 공간 · 재현** | 「기억의 궁전」식으로 흩어진 단서를 시각 연출로 다시 엮음. 재현은 「Cognito」로 시작. 빛나는 큐브 · 창백한 인물(기존 `sp-launch-ui-screens.md` 8절) | 17173 · nerdschalk | [열람·하위] |
| 〃 | 필드에서 가로등 빛이 **따뜻한 노랑 → 차가운 흰빛**으로 바뀜. 핵심 대사에 2D 손그림 애니를 끼움 | gcores 217458 | [열람·하위] |
| 〃 | 관찰 모드: 장면 전체가 흰 · 라일락으로 **탈색, 물건만 또렷** — 「주시 = 나머지를 빼는 빛」 | `sp-visual-survey.md` V1 40:00 | [이미지 열람·기존] |
| **캐릭터 상세** | 검은 바탕, 왼쪽 원형 아이콘 레일(지금 칸 = 원 + 빛), 스킬 트리는 **짙은 회색 → 아래로 밝아지는 바탕** 위 거대한 원형 다이얼 고리, 노드 사이 **빛나는 가는 줄기** | `sp-visual-survey.md` V2 | [이미지 열람·기존] |
| **뽑기(Revelation · 破幕)** | 실린더: 은빛 리볼버 · 장갑 손 클로즈업, 라벤더 · 남보라 **안개** 바탕, 보라 결정. 탄환이 **유리를 산산조각**(금 · 흰 섬광, 방사 파편) → 무대 조명 기둥 속 등장 | `sp-visual-survey.md` V3, `sp-gap-fill-browser.md` 1.4 | [이미지 열람·기존] |
| 〃 | 10연 요약: **부채처럼 펼친 세로 띠 열 장**(가운데가 높고 양 끝이 기울어 원근), 띠 아래는 남색 유리처럼 투명하게 사라짐, 고등급은 보라 · 흰 빛 + 반짝이 가루 | `sp-gap-fill-browser.md` 1.4 | [이미지 열람·기존] |
| **기록 · 표 창** | 남색 머리 띠 + **밝은 아이보리 종이 몸**, 창 뒤 화면은 **강하게 흐림** — 어두운 무대 위 「종이 한 장」 | `sp-gap-fill-browser.md` 1.4 | [이미지 열람·기존] |
| **편지(테스트판)** | 흩어진 설계도 · 지도 · 사진 책상을 **흐리고 어둡게** 깔고, **왼쪽 위에서 비스듬한 스포트라이트**가 종이를 비춤. 봉투에서 편지지가 쓱 올라옴 | `sp-gap-fill-browser.md` 1.15 | [이미지 열람·기존] 〔출시 전〕 |
| **신문 발행** | 아이보리 신문 한 면이 **살짝 기울고 뒤에 종이 한 장 더 겹침** — 종이 두께를 겹침과 기울기로 | `sp-gap-fill-browser.md` 1.16 | [이미지 열람·기존] |
| **토스트 · 보상** | 괘선 두 줄 사이 글, **뒤는 흐림**. 효과 팝업 = 짙은 반투명 그라디언트 판이 오른쪽으로 사라짐 | `sp-visual-survey.md` | [이미지 열람·기존] |
| **장 전환** | 구름 하늘 위 구리빛 달 + 별자리 바퀴, 그 위로 **신문 · 설계도 조각이 비스듬히 겹쳐 지나감**(시차 있는 층 이동) | `sp-gap-fill-browser.md` 1.14 | [이미지 열람·기존] |
| **전체 아트 방향** | 발표회: 「아르누보적 빛과 그림자 표현으로 화려한 실재감과 환상적 공기감을 함께」 | Automaton 2026-12-12 | [열람·하위] |
| 〃 | 퍼블리싱 담당(白水 씨): 빅토리아 양식 · 아르누보 연구와 유럽 현지 취재, 「밝고 청결한 환상 도시」, 2D 일러스트의 섬세한 질감을 3D로 | Automaton · GameWith | [열람·하위] |
| 〃 | 2차 테스트 뒤 「UI 가독성」 중심으로 조정, 장면마다 조명을 맞춤 | Famitsu 96677 | [열람·하위] |
| 〃 | UI 장식: 복고 양피지 질감 · 짙은 보라 + 도금 · 금속 조각 테두리, 패널을 열 때마다 「조사 노트를 펼치는」 느낌 | 17173 출시 기사 | [열람] (기존 문서와 같은 출처) |
| 〃 | 색조 「cold hues」, 「subdued and dream-like」 | simulationdaily 프리뷰 | [열람·하위] |

### 1.2 실버 팰리스에서 뽑은 깊이 문법 (위 표에서 정리)

1. **어두운 무대 + 빛 받은 종이 한 장.** 편지 · 기록 창 · 기억 금고가 같은 문법을 쓴다. 뒤는 흐리고 어둡게, 앞 종이는 밝게, 빛은 한쪽에서 비스듬히 들어온다.
2. **앞 판이 뜨면 뒤를 어둡게 깐다.** 단서판의 결론 화면, 기록 창 뒤 흐림, 토스트 뒤 흐림이 그렇다.
3. **종이 두께는 겹침 · 기울기 · 찢긴 가장자리로 낸다.** 신문, 단서판 메모, 아래 띠가 그렇다. 테두리 그림자보다 **겹친 두 번째 종이**가 두께를 말한다.
4. **진열장 · 액자 속에 물건을 둔다.** 메인 메뉴의 황동 막대와 문자판, 아치형 액자 배너가 그렇다. 금속은 **가는 테 · 장식 선**으로만 쓰고 넓은 면을 금속으로 칠하지 않는다.
5. **층 이동이 있는 전환.** 장 전환에서는 조각들이 비스듬히 겹쳐 지나가고, 10연 결과는 부채꼴 원근으로 펼쳐진다.
6. **확인 못 함(글 · 프레임 모두)**:
   - 마우스 · 자이로 시차가 있는지
   - 상시 먼지 · 입자 · 빛줄기(갓 레이)가 있는지
   - 피사계 심도 수치, 비네팅 강도
   - 종이 그림자의 방향 · 세기
   - 메뉴 대기 화면의 반복 모션
   - 사람이 영상으로 확인할 곳: 7절 「남은 확인」

---

## 2. 같은 계열 게임 UI의 깊이 표현

| 게임 | 층(무엇을 어떤 층으로) | 빛 · 재질 | 움직임 | 출처 · 상태 |
| --- | --- | --- | --- | --- |
| **페르소나 5** (UI 리드 須藤正喜) | 3D 모델이 움직이다 마지막 포즈에 멈추면 그 포즈에 맞춘 **2D 일러스트(キメカット)가 위에 얹힘**. 하위 계층으로 가면 **레이아웃과 앵글 자체가 바뀜** | 메뉴 가운데 **흰 선**으로 시선 유도, **중요한 칸은 명도를 높이고 덜 중요한 칸은 낮춤**. 서브 컬러는 거의 쓰지 않음. 그라데이션을 피하고 면을 꽉 채움 | 날짜 전환 12초(0–6초 현재 · 6–8초 전환 · 8–12초 유지) — 숨 돌리기. 기울기 각도 수치는 확인 못 함. 감독은 「처음엔 읽을 수 없었다」고 말함 | Famitsu 2017-11 [열람·하위] · segabits [열람·하위] · itch.io 팬 분석 [열람·하위] · PC Gamer [검색 요약만] |
| (참고) 페르소나 3 리로드 | 메뉴 전용 3D 모델(머리카락 흔들림 · 그림자 · 표정 조정) | 유리 같은 반짝임 | 물속처럼 떠 있는 흔들림. 메뉴가 뜨는 속도는 P5 수준 | Famitsu 2023-11 [열람·하위] |
| **디스코 엘리시움** | 3D 렌더 위에 그린 배경. 대화는 **아래에서 위로 쌓이는 세로 단**, 초상과 체력은 왼쪽 아래 | 4K 환경 텍스처 193장마다 **height · normal · shadow 맵** — **그린 면이 빛에 반응** | Thought Cabinet: 이름만 보이는 엎은 카드 → 그림 그려진 닫힌 상자 → 상자가 열리며 결론 | MCV/Develop [열람·하위] · 80.lv [열람·하위] · gamebanshee [열람·하위] |
| **Hades / Hades II** | Hades II UI 일러스트레이터 공고: 레이어 파일을 **「모션 그래픽에 바로 쓸 수 있게」** 나눔 — UI 그림 자체를 층으로 그림 | 페인터리 → **펜과 잉크**로 전환(Mignola, 19세기 포스터 작가 참고) | 확인 못 함 | MCV/Develop [열람·하위] · Supergiant 공고 [열람·하위] |
| **원신 · 붕괴: 스타레일** | 1차 자료 확인 못 함. 스타레일 메뉴는 휴대폰을 꺼내는 애니 · 배경화면 교체 | — | — | game8 · primagames [검색 요약만] · Interface In Game [열람·하위] (화면 목록만) |
| **명일방주** | 카드 + 그림자로 층, **붙잡아야 할 요소일수록 앞으로**. 인물 앞뒤에 장식 텍스트를 둬 입체감. 보조 시스템은 떠 있는 창 | 아크릴 반투명 흐림이 주 재질. 챕터 · 모집 화면에 **비네트**. 바탕에 **노이즈 · 스크린톤 그레인**(밀도 낮고 입자 굵음). 후광 · 빛 고리는 **정적 이미지로 구움**. 앞쪽 흐림 + 가장자리 초점 흐림 | 메인 캐릭터가 **자이로에 따라 통째로 이동**(수치 없음). 연기 · 먼지 · 눈 입자 — **조작에 반응하지 않음**이 약점으로 지적됨. 전환: 독립 시스템 사이 = 어둡게 페이드, 관련 화면 = 줌 | gcores 112810 [열람·하위] · 텐센트게임학원 원문 전재 [열람·하위] |
| **리버스:1999** | (기존) 배경 미세 움직임, 자이로 시차, 비 등 환경 효과 | — | 자이로 이동량 수치는 확인 못 함 | `reverse1999-ui.md` |
| **림버스 컴퍼니** | 확인 못 함 | — | — | — |
| **바이오쇼크 인피니트** | 메뉴 자료 확인 못 함. 초기 아르누보(「어둡고 소용돌이치는 유기적 형태」)가 너무 어두워 1893년 시카고 박람회풍으로 바꿈 | — | — | Engadget [열람·하위] |
| **Pentiment** | 원고의 여백이 열리며 책 형태 메뉴로. 「극단적 평면화」 | 잉크가 번지는 가장자리, 휜 세로획, 서툰 손 질감을 그대로 | 대사를 **한 획씩 씀**: 첫머리는 잉크가 넘쳐 번지고 → 쓸수록 옅어지고 → 멈춰 다시 찍음. 이해가 바뀌면 인물 글꼴이 바뀜 | Lettermatic [열람·하위] · Game Developer · Inverse [열람·하위] · RPS 미러 [열람·하위, 신뢰 낮음] |
| **Sunless Skies** | 배경을 **여러 시차 층**으로. 빅토리아 철공 + 아르누보(Mucha, Mackintosh) | UI 개편: **3D 버튼을 걷어 내고 색 · 들여쓰기 · 구분선으로 누를 곳 표시**. 프레임은 채도를 낮춘 낡은 질감, 밝은 글자색은 상호작용에만 | 지난 글을 페이드로 남기는 기록 | Failbetter · Game Developer [열람·하위] |
| 레이튼 vs 역전재판 | 법정의 숨 막힘을 **입체시 시차**로, 입체감은 「계속 조정」 | — | — | Iwata Asks [열람·하위] |
| 일반 — Miriam Bellard GDC (Rockstar) | **전경 · 중경 · 배경이 서로 다른 속도**로 움직이고, 같은 요소를 크기만 달리해 반복하면 깊이가 생김(속도 수치 없음) | — | — | 80.lv [열람·하위] |
| 일반 — Fagerholt & Lorentzon 「Beyond the HUD」(2009) | UI를 diegetic · non-diegetic · spatial · meta로 나눔. 몰입에는 **게임 주제와 UI 주제의 일관성**이 표시 방식보다 큼 | — | — | Chalmers 학위논문 [검색 요약만] |

**2절에서 옮길 것 (정리)**
- **명도가 위계다**(P5 · 명일방주). 색 대신 빛의 세기로 무엇이 중요한지 말한다. 이것은 시안 A 「조용한 잉크」(흑백이 주색)와 그대로 맞는다.
- **그린 면이 빛에 반응한다**(디스코의 normal 맵). 앱에서는 종이 질감을 「확산 조명」으로 구워 빛 방향과 맞추면(3.3절) 평면이 아니라 표면이 된다.
- **반짝이는 빛은 구워 둔다**(명일방주의 정적 후광). 매 프레임 계산하지 않는다.
- **입자는 손에 반응해야 산다**(명일방주의 약점).
- **버튼은 납작하게, 무대는 깊게**(Sunless Skies UI 개편). 사용자의 「토글 · 버튼 광택 금지」와 같은 결론이다.
- **잉크 쓰기는 드문 순간에만**(Pentiment). 제목 · 빈 화면 · 저장 완료.

---

## 3. 웹 · 모바일에서 깊이를 싸게 내는 기법

### 3.1 여러 겹 그림자

| 무엇 | 값 · 원리 | 출처 · 상태 |
| --- | --- | --- |
| 빛 하나 | 「빛은 페이지 전체에 하나, 보통 위 · 살짝 왼쪽」, 세로 오프셋은 가로의 2배(예: `4px 8px 8px`) | Comeau 「Designing Beautiful Shadows in CSS」 [열람] |
| 높이 | 올라갈수록 **오프셋 ↑ · 흐림 ↑ · 진하기 ↓**, 필요하면 요소도 살짝 키움 | 같음 [열람] |
| 겹 그림자(출처값) | 작음 `0.5px 1px 1px /.7` · 중간 `1px 2px 2px, 2px 4px 4px, 3px 6px 6px` 각 `/.333` · 큼 `1·2·4·8·16px` 다섯 겹 각 `/.2` (`hsl(var(--shadow-color))`) | 같음 [열람] |
| 그림자 색 | 투명 검정은 바탕을 바랜 듯 만듦 → **바탕 색상(hue)을 유지하고 채도 · 명도를 낮춘 색** | 같음 [열람] |
| 비용 | 겹 그림자는 그리기 비용이 커서 **애니메이트 비권장**. `filter: drop-shadow()`는 모양을 따름 | 같음 [열람] |
| Ahlin 겹 그림자 | 1·2·4·8·16px로 오프셋 · 흐림을 늘림, 겹이 늘면 겹마다 알파를 낮춤. **알파가 바깥으로 줄면 또렷한 그림자, 늘면 퍼진 그림자**. 흐림을 오프셋보다 빨리 키우면 「꿈같은」 그림자 | Tobias Ahlin [열람] |

**어두운 무대용으로 바꾼 단계표 (제안값, CSS 표기 · x:y = 1:2 · 그림자 색 = 바탕 색상의 아주 어두운 톤)**

| 단계 | 쓰임 | 면 명도(바탕 대비) | 그림자 겹 | 위 가장자리 빛 | 움직임 |
| --- | --- | --- | --- | --- | --- |
| e0 바닥 | 무대 · 판 | 0 (비네팅 · 빛 웅덩이로만) | 없음 | 없음 | 표류 시차(뒤 층) |
| e1 놓임 | 종이 카드 · 목록 칸 | +4–6% | `0.5px 1px 1px α.60, 1px 2px 3px α.35, 2px 4px 8px α.25` | 1px 흰 α.06 | 없음 |
| e2 들림 | 끌기 · 고른 카드 | +6–8% | `1px 2px 2px α.45, 2px 4px 6px α.35, 4px 8px 16px α.28, 8px 16px 32px α.22` | 1px 흰 α.10 | 카드: `translateY −2dp · scale 1.02 · rotate ±0.6°`, 스프링(`sp-motion-vfx.md` 토큰). 그림자: e1 ↔ e2 세트 알파 교차 페이드(값 자체는 보간 안 함) |
| e3 떠 있는 판 | 시트 · 대화상자 · 저장소 | +8–10% (또는 아이보리 종이로 뒤집기) | e2 + `16px 32px 48px α.30` | 1px 흰 α.10 | 뒤 덮개 35–55% + 뒤 흐림(선택) |

- 아이보리 종이(밝은 면)를 어두운 무대에 올릴 때는 그림자 대비가 커지므로 e1 알파를 0.7배로 줄인다(제안값).
- 「눌림」(탭)은 들림의 반대로 둔다: 오프셋 · 흐림을 절반으로 줄이고 `scale 0.99`. 버튼에도 쓸 수 있는 유일한 깊이 표현이며, 광택은 넣지 않는다.

### 3.2 비네팅 · 스포트라이트 · 빛 웅덩이

| 무엇 | 값 · 원리 | 출처 · 상태 |
| --- | --- | --- |
| Compose 「손전등」 예제 | `drawWithContent { drawContent(); drawRect(Brush.radialGradient(listOf(Transparent, Black), center, radius)) }` — 내용 위에 방사형 어둠을 덮어 한 곳만 보이게 함 | Android 「Graphics modifiers」 [열람] |
| 스포트라이트 배치 | 중심 (x 35%, y 25–30%), 반지름 = 화면 대각선의 70–90%, 가장자리 35–55% 어둡게. 카드 밑 빛 웅덩이는 카드 중심에서 오른쪽 아래로 4–8dp 밀린 타원 | [자체 정리 · 제안값] |
| 숨 | 빛 웅덩이 명도 ±2%, 10초 주기 sine. 깜빡임 · 촛불 떨림 없음 | [제안값] |
| 탈색으로 주시 | 실버 팰리스 관찰 모드처럼 나머지를 탈색 · 어둡게, 대상만 또렷 | 1.1절 [이미지 열람·기존] |

### 3.3 종이 · 양피지 질감

| 무엇 | 값 · 원리 | 출처 · 상태 |
| --- | --- | --- |
| 거친 종이 | `feTurbulence type=fractalNoise baseFrequency=0.04 numOctaves=5` → `feDiffuseLighting surfaceScale=2 lighting-color=white` + `feDistantLight azimuth=45 elevation=60`. elevation을 40으로 낮추면 언덕 대비가 커짐. fractalNoise가 turbulence보다 부드러움 | Codrops 2019 [열람] |
| 비용 | SVG 필터 애니메이트는 비권장, 움직이는 면적은 작게, 모바일에서 무거운 데모는 피함 | 같음 [열람] |
| 그레인 | `baseFrequency 0.65, numOctaves 3` + CSS 대비 · 밝기 + `mix-blend-mode` | CSS-Tricks 「Grainy Gradients」 [검색 요약만] |
| 〃 | numOctaves를 올리면 여러 feTurbulence를 겹치지 않아도 좋은 노이즈. `baseFrequency ≈0.97, numOctaves 4, color-interpolation-filters=sRGB` | Frontend Masters (Ana Tudor) [검색 요약만] |
| 앱 쪽 방향 | 섬유 결(0.8–0.9) 3–5% + 요철(0.04 확산 조명) 4–6%를 **한 장의 타일로 구워** 카드 면에 깔기. 무대 바탕은 그레인 2–3%만. 방위각은 왼쪽 위 빛에 맞춤 — SVG `azimuth`는 x축에서 시계 방향 각이므로 **왼쪽 위 ≈ 225°**(화면 좌표, y 아래 방향) | [자체 정리 · 제안값] — 방위각 해석은 SVG 명세 미열람, 시안에서 눈으로 확인 |

### 3.4 먼지 · 빛줄기

| 무엇 | 값 · 원리 | 출처 · 상태 |
| --- | --- | --- |
| 먼지 깊이 층 | 공중 먼지를 **먼 · 중간 · 가까운 3층**으로 나눠 크기 · 양 · 불투명도 조절 | Live2D nizima LIVE 효과 문서 [검색 요약만] |
| 빛줄기 CSS | `repeating-conic-gradient`를 **mask**로, 방사형 마스크로 가장자리를 흐림. 단순한 방법은 conic 층 몇 개를 **다른 속도로 회전**(그라디언트 정지점을 애니메이트하지 않음) | CSS-Tricks · Chokcoco CodePen [검색 요약만] |
| AGSL 기성품 | Paper Shaders 안드로이드 포팅 — `god-rays`, `paper-texture`, `grain-gradient`, `perlin-noise`, `dithering` 등 29종, **API 33+**, **Apache-2.0**(포팅 · 원본 paper-design/shaders 모두) | GitHub [열람] · 원본 LICENSE [열람] |
| 앱 쪽 수치 | 0절 7 · 8번. 먼지는 빛줄기 원뿔 안에서만 보이게(원뿔 마스크 × 입자) — 물리적으로도 맞음(빛 산란) | [자체 정리 · 제안값] |

### 3.5 시차 · 기울기

| 무엇 | 값 · 원리 | 출처 · 상태 |
| --- | --- | --- |
| tvOS 겹 이미지 | **2–5층**. 앞 = 주인공 · 글, 중 = 보조 · 그림자 같은 효과, 뒤 = 불투명 바탕. 초점을 받으면 앞으로 올라와 **살짝 흔들리며 표면이 빛남**. 「시차는 **거의 알아채지 못하게** 설계」, 「층은 단순 · 은은하게, 과한 3D는 비현실적이고 거슬림」, 확대 · 이동 시 잘릴 수 있으니 안전 여백 | Apple HIG 「Images」 [열람] |
| visionOS 아이콘 | 2–3층이 **초점일 때 조금씩 다른 속도**로 움직여 깊이 | 같음 [열람] |
| web.dev 3D 메뉴 | `perspective: 40vw`, 포인터 시차 `rotateY ±10°` · `rotateX ±15°`로 clamp, 포인터 거리 ÷20으로 감쇠, 대기 회전 5초. 동작 줄이기면 시차 스크립트 · 무한 애니를 붙이지 않고 정적 원근만 | web.dev (Adam Argyle) [열람] |
| vanilla-tilt.js | 기본 `max 15°`, `perspective 1000`, `speed 300ms`, 자이로 각도 범위 ±45°, glare 기본 꺼짐. **MIT** | GitHub [열람] |
| 센서 | `TYPE_GAME_ROTATION_VECTOR`(지자기 안 씀), onPause에서 해제 — 기존 `3d-interface.md` | 기존 문서 |
| 앱 쪽 수치 | 0절 6번. 시간 표류는 동작 줄이기에서 끄고, 손 끌기 시차는 끌기 중에만 | [제안값] |

### 3.6 금속 테 — 그라디언트 없이

| 무엇 | 값 · 원리 | 출처 · 상태 |
| --- | --- | --- |
| 선 세 줄 테 | 바깥 1px 황동 α.55 → 2px 틈 → 안쪽 0.5px α.30. 빛 쪽(위 · 왼쪽) 변 0.5px 밝은 선 = 양각, 아래 · 오른쪽 변 밝은 선 = 음각 홈 | [자체 정리 · 제안값] — 「빛 하나」 원칙(Comeau)을 테에 적용 |
| Compose 「금속 테」 예제 | `innerShadow()` 여러 겹(검정 α.8 · 흰 · 흰 α.25 등)으로 가장자리 금속 테를 만드는 공식 「Realistic shadows」 예제 | Android 「Shadows」 [열람] — **카드 · 액자 가장자리에만**, 버튼 · 토글 금지(사용자 지시) |
| 뉴모피즘 예제 | 같은 문서에 있으나 **쓰지 않음**(장난감 · 광택 느낌, 대비 부족) | 같음 [열람] |
| 실버 팰리스 실례 | 튜토리얼 창 = 짙은 반투명 판 + **황동 가는 테**, 선택 = **금빛 이중 테 + 모서리 꺾쇠** | 1.1절 [이미지 열람·기존] |

### 3.7 Compose 대응 · 비용

| 효과 | Compose 도구 | 최소 버전 · 비용 | 출처 · 상태 |
| --- | --- | --- | --- |
| 기울기 · 들림 · 시차 이동 | `Modifier.graphicsLayer { translationX/Y, rotationX/Y/Z, scaleX/Y, cameraDistance }` — **람다형**으로(그리기 단계만) | 비용 A | 「Graphics modifiers」 [열람] |
| 플랫폼 그림자 | `Modifier.shadow(elevation)`, `graphicsLayer { shadowElevation; ambientShadowColor; spotShadowColor }` — **머리 위 광원 모델**, 반지름 · 번짐 · 오프셋을 못 바꿈 | 쌈. 단, **왼쪽 위 광원을 표현 못 함** | 「Shadows」 [열람] |
| 방향 있는 겹 그림자 | `Modifier.dropShadow(shape, Shadow(radius, spread, color, offset, alpha / brush))` 여러 번 체인, 배경은 그 뒤에 | **Compose 1.9(2025-08)부터** | 「Shadows」 [열람] · 버전은 Android Developers Blog [검색 요약만] |
| 안쪽 그림자 · 음각 | `Modifier.innerShadow(...)` — 배경 **뒤에** 체인해야 보임 | 1.9+ | 같음 [열람] |
| 그림자 애니 | `updateTransition` + `animateFloat/Color`로 그림자 알파 · 색 보간(예제는 tween 400ms EaseInOut) | — | 같음 [열람] |
| 그림자 잘림 | 투명도 < 1이나 RenderEffect면 화면 밖 버퍼가 생기고 레이아웃 경계에서 그림자가 잘림 → `graphicsLayer(outsets = LayerOutsets(24.dp), clip = false)` | **1.12.0-alpha01+** | 「Graphics modifiers」 [열람] |
| 투명도 비용 | 겹치지 않는 내용은 `CompositingStrategy.ModulateAlpha`로 버퍼 생략 | 1.4+ | 같음 [열람] |
| 스포트라이트 · 비네팅 | `drawWithContent` + `Brush.radialGradient`, 브러시는 `drawWithCache`로 캐시 | 비용 A–B | 같음 [열람] |
| 흐림(떠 있는 판 뒤) | `Modifier.blur(radiusX, radiusY, BlurredEdgeTreatment(shape))` | **Android 12+**, 그 아래에서는 무시 | 「Customize an image」 [열람] |
| 종이 · 그레인 · 빛줄기 | AGSL `RuntimeShader` → `ShaderBrush`로 Canvas에 그리기(값싼 쪽), 또는 `RenderEffect.createRuntimeShaderEffect`(자식 전체, **더 비쌈**) | **API 33+**. 질감은 정지 타일로 구워 재사용 | 「Using AGSL」 [열람] |
| 먼지 입자 | Canvas에서 `drawCircle` 20개 이하 + `withFrameNanos` — 보일 때만 | 비용 A–B [자체 정리] | — |
| 120Hz 예산 · 비용 등급 | 8ms 프레임 창, 등급 A–D | — | `sp-motion-vfx.md` 5.3절 |

- **판단**: 1번 규칙(왼쪽 위 빛)을 지키려면 그림자는 `dropShadow`로 직접 그려야 한다. `shadowElevation`은 위에서 비추는 고정 광원이라 방향이 어긋난다. 앱 저장소 `gradle/libs.versions.toml`의 `composeBom = "2026.12.00"`(읽기만 함)이므로 1.9 이상 조건은 맞는다 — `dropShadow` · `innerShadow`를 쓸 수 있다. `LayerOutsets`(1.12.0-alpha01+)가 이 BOM에 들었는지는 확인하지 않았다.
- 폴드8은 Android 17(기존 `adaptive-refresh-and-shader-cost.md` 실측 기록)이므로 API 33(AGSL) · 12(blur) 조건은 맞는다.

---

## 4. Material 3 · Apple HIG의 깊이 · 재질 원칙 (이 작업에 쓸 것)

| 원칙 | 내용 | 이 작업에 | 출처 · 상태 |
| --- | --- | --- | --- |
| M3 엘리베이션 단계 | Level0–5 = **0 · 1 · 3 · 6 · 8 · 12dp** | e0–e3 넷으로 줄여 대응(e1 ≈ L1, e2 ≈ L3, e3 ≈ L5) | androidx `ElevationTokens.kt` [열람] (Apache-2.0) |
| M3 고도 표현 | 「주로 **톤 색 오버레이**로 고도를 나타내고 그림자는 보조」, 다크 테마 오버레이 색은 primary에서 옴. `Surface(tonalElevation, shadowElevation)` 따로 | **톤 오버레이(보라 기운)는 쓰지 않고**, 명도 단계(무채)로 대신 — 기존 `ui-depth.md` 결정과 같음 | Android 「Material Design 3 in Compose」 [열람] |
| M3 카드 고도 | `CardDefaults.cardElevation(defaultElevation, pressedElevation, focusedElevation)` — 문서 예시는 눌림이 **더 낮음**(8 → 2dp) | 「눌림 = 가라앉음」(3.1절)과 같은 방향 | 같음 [열람] |
| HIG 재질의 목적 | 재질은 **앞(글 · 컨트롤)과 뒤(콘텐츠 · 단색)를 시각적으로 떼어 놓는 것**, 위계와 「지금 어디인지」 감각 | 떠 있는 판(e3)에만 흐림 | Apple HIG 「Materials」 [열람] |
| HIG Liquid Glass | **컨트롤 · 내비게이션 층 전용, 콘텐츠 층에 쓰지 말 것**, 「아껴 쓸 것」, 가장 중요한 기능 요소에만. 밝은 콘텐츠 위 투명 유리에는 **35% 어두운 덮개** | 서리유리 남발 금지와 일치. 덮개 35%는 e3 뒤 덮개 하한 | 같음 [열람] |
| HIG 두께 | 두꺼울수록 불투명 → 글 대비 ↑, 얇을수록 → 맥락 유지. 얇은 재질 위 가장 옅은 글(quaternary)은 금지 | 판 뒤 흐림을 쓸 때 판은 「두껍게」(불투명 85% 이상, 제안값) | 같음 [열람] |
| HIG 겹 이미지 | 2–5층, 시차는 거의 알아채지 못하게, 층은 단순 · 은은하게 | 0절 5 · 6번 | HIG 「Images」 [열람] |
| HIG 모션 | 「움직임을 위한 움직임 금지」, **자주 일어나는 상호작용에는 모션을 피함**, 모션만으로 정보를 전하지 말 것, 애니가 끝날 때까지 기다리게 하지 말 것. visionOS: 주변 전체가 움직이면 멀미 | 늘 살아 있는 움직임은 **배경 층에만** 두고, 글 · 목록 · 자주 누르는 것은 정지. 전환은 중간에 끊을 수 있게 | HIG 「Motion」 [열람] |
| Comeau(웹) | 광원 하나 · 일관된 오프셋 비율 | 0절 1번 | 3.1절 |

---

## 5. 1판 → 2판 차이 (요약 표)

| 1판에서 죽어 있던 것 | 2판에서 살릴 것 | 근거 절 |
| --- | --- | --- |
| 같은 명도의 판이 나란히 놓임(평면 레이어) | 무대(e0) / 놓인 종이(e1) / 들린 종이(e2) / 떠 있는 판(e3) 명도 · 그림자 단계 | 3.1, 4 |
| 빛이 없음 | 왼쪽 위 광원 하나 + 비네팅 + 카드 밑 빛 웅덩이 + 옅은 빛줄기 | 0-1 · 0-2 · 3.2 · 3.4 |
| 단색 면 | 종이 결 · 그레인 · 확산 조명 요철(정지 타일) | 3.3 |
| 정지 화면 | 먼지 · 빛줄기 흔들림 · 배경 시차 표류 · 조명 숨(보일 때만) | 0-6 · 0-7 · 0-11 |
| 테두리만 있는 판 | 겹친 두 번째 종이 · 찢긴 가장자리 · 살짝 기운 종이, 금속은 선 세 줄 테 | 1.2 · 3.6 |
| 전환이 자르기 | 관계에 따라 확대 / 먹 페이드, 떠 있는 판 뒤 덮개 | 0-12 · 2 |

---

## 6. 시안 A 「조용한 잉크」 · 기존 결정과의 충돌 표시

| 항목 | 충돌 | 제안 |
| --- | --- | --- |
| 상시 센서 시차 | `3d-interface.md`가 「계속 흔들리는 대기 카메라 · 상시 센서 시차」를 피할 것으로 둠 | 센서 시차는 **기본 꺼짐, 설정에서 켬**. 늘 살아 있는 움직임은 시간 표류(±4–8dp)로 — **사용자 확인 필요** |
| 그림자 방향 | 앱 0.1.1.0은 플랫폼 그림자(위 광원) 기준(`ui-depth.md`) | 2판은 왼쪽 위 광원(`dropShadow`) — 앱 BOM 2026.12.00이라 가능 |
| 금속 테 | 「억지 은빛 · 광택 금지」 | 선 세 줄 · 그라디언트 없음 · 카드/액자/판 머리에만 |
| 흐림 | 「서리유리 남발 금지」 | e3 뒤에만, 판 자체는 두꺼운 불투명 |
| 빛줄기 · 먼지 | 「과한 이펙트」로 보일 위험 | 불투명도 상한(빛줄기 6%, 먼지 25%) · 개수 상한(20) · 동작 줄이기에서 끔 |

---

## 7. 확인 못 함 · 남은 확인

- **실버 팰리스(글 · 프레임 모두 미확인)**:
  - 마우스 · 자이로 시차가 있는지
  - 메뉴 대기 화면의 상시 입자 · 빛줄기
  - 종이 그림자의 방향 · 세기, 피사계 심도 수치, 비네팅 강도
  - 로딩 화면 디자인
  - 아트 디렉터 · UI 디자이너 인터뷰. 확인된 사람은 퍼블리싱 담당뿐이다.
  - GDC · 腾讯游戏学院 · 站酷 · UI中国 · ArtStation · Behance UI 사례는 검색 결과가 없었다.
- **사람이 영상으로 볼 곳**: 기존 V2(C0hyZBXbsv4) 메인 메뉴와 기억 금고 구간을 **마우스를 움직이며** 보는 장면이 있는지, 배경 층이 따로 움직이는지 확인한다.
- **사람이 볼 이미지 URL**(주소만, 내려받지 않음):
  - 단서판 드래그 중 카드의 들림 · 그림자: https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eb-drag-rich-man.webp
  - 저장소 판이 단서판 위에 겹친 모습: https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eb-plus-repository.webp
  - 사고 공간 범죄 현장: https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-premise-mind-palace.webp
  - Esc 메뉴: https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-esc-menu-revelation.webp
  - Time 다이얼: https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-time-screen-dawn-to-daytime.webp
  - 17173 「양피지 · 도금 · 조각 테두리」 문단 바로 뒤 그림: https://i.17173cdn.com/2fhnvk/YWxqaGBf/cms3/bzVFpKbujzqciCa.png
- **다른 게임**:
  - 스타레일 · 림버스 컴퍼니 · 리버스:1999 자이로 이동량 · 바이오쇼크 인피니트 메뉴 · Lies of P · 대역전재판 UI는 1차 자료를 찾지 못했다.
  - P5 기울기 각도 수치는 확인 못 함.
- **기법**:
  - M3 웹 문서(m3.material.io)는 본문이 열리지 않았다. 단계 값은 androidx 소스로 확인했다.
  - `dropShadow` 도입 버전은 블로그 검색 요약만 보았다.
  - SVG `azimuth` 방향 해석은 명세를 열람하지 않았다.
  - 폴드8에서 dropShadow 여러 겹 · AGSL 그레인 · 먼지 20개의 실측은 없다.
- **앱 저장소**: Compose BOM은 2026.12.00(dropShadow 가능). `LayerOutsets` 포함 여부는 미확인.
- **기존 문서와 엇갈림**: `sp-motion-vfx.md`는 Codrops 데모를 「MIT」로 적었지만, 이번 열람에서는 글에 라이선스 표기를 찾지 못했다. 데모 코드를 그대로 가져오지 말고 원리만 쓴다.

---

## 8. 출처 표

| URL | 내용 | 라이선스 · 이용 조건 | 상태 |
| --- | --- | --- | --- |
| https://www.joshwcomeau.com/css/designing-shadows/ | 광원 하나 · 1:2 오프셋 · 겹 그림자 값 · 그림자 색 | © Joshua Comeau, All Rights Reserved — 원리 · 수치만 참고, 글 · 코드 복제 안 함 | [열람] |
| https://tobiasahlin.com/blog/layered-smooth-box-shadows/ | 겹 그림자 예제 · 알파 규칙 | 라이선스 표기 없음 — 원리 · 수치만 | [열람] |
| https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/ | 종이 질감 조리법 · 비용 | 글에 데모 라이선스 표기 없음(기존 문서의 MIT 표기와 엇갈림) — 원리만 | [열람] |
| https://css-tricks.com/?p=351302 (Grainy Gradients) | 그레인 노이즈 값 | 확인 못 함 | [검색 요약만] |
| https://frontendmasters.com/blog/grainy-gradients/ | numOctaves · sRGB | 확인 못 함 | [검색 요약만] |
| https://css-tricks.com/?p=269088 | conic 마스크 빛줄기 | 확인 못 함 | [검색 요약만] |
| https://web.dev/articles/building/a-3d-game-menu-component | 3D 메뉴 원근 · 시차 clamp · 동작 줄이기 | 페이지에 표기 없음. web.dev 일반 정책은 글 CC BY 4.0 · 코드 Apache-2.0(사이트 정책, 이번에 미열람) | [열람] |
| https://github.com/micku7zu/vanilla-tilt.js | 기울기 기본값 | MIT | [열람] |
| https://github.com/AndreFrelicot/paper-shaders-android | AGSL 셰이더 29종(god-rays · paper-texture · grain) | Apache-2.0 | [열람] |
| https://github.com/paper-design/shaders (LICENSE) | 원본 Paper Shaders | Apache-2.0 | [열람] |
| https://developer.android.com/develop/ui/compose/graphics/draw/shadows | shadow · dropShadow · innerShadow · 금속 테 예제 | 문서 CC BY 4.0 · 예제 Apache-2.0 (Android 문서 일반 조건) | [열람] |
| https://developer.android.com/develop/ui/compose/graphics/draw/modifiers | graphicsLayer · CompositingStrategy · LayerOutsets · 손전등 예제 | 같음 | [열람] |
| https://developer.android.com/develop/ui/compose/graphics/images/customize | Modifier.blur(Android 12+) | 같음 | [열람] |
| https://developer.android.com/develop/ui/views/graphics/agsl/using-agsl | RuntimeShader · ShaderBrush · RenderEffect 비용 | 같음 | [열람] |
| https://developer.android.com/develop/ui/compose/designsystems/material3 | M3 톤 고도 · Surface · cardElevation | 같음 | [열람] |
| https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ElevationTokens.kt | M3 단계 0·1·3·6·8·12dp | Apache-2.0 | [열람] |
| https://android-developers.googleblog.com/2025/08/whats-new-in-jetpack-compose-august-25-release.html | dropShadow · innerShadow 도입(Compose 1.9) | Google 블로그 | [검색 요약만] |
| https://developer.apple.com/design/human-interface-guidelines/materials (JSON 본문) | 재질 목적 · Liquid Glass 규칙 · 35% 덮개 · 두께 | Apple 이용 약관 — 원리만 | [열람] |
| https://developer.apple.com/design/human-interface-guidelines/images (JSON 본문) | tvOS 겹 이미지 2–5층 · 시차 | 같음 | [열람] |
| https://developer.apple.com/design/human-interface-guidelines/motion (JSON 본문) | 움직임 원칙 | 같음 | [열람] |
| https://nerdschalk.com/case-of-journalists-death-answers-silver-palace/ | 「판이 어두워지고 삽화 결과」 | 사이트 약관, 인용 짧게 | [열람·하위] |
| https://allthings.how/silver-palace-how-to-solve-the-evidence-board-in-the-stolen-silver-mystery/ | 저장소 겹침 · 고정 | 같음 | [열람·하위] |
| https://allthings.how/silver-palace-how-to-change-the-time-of-day/ | Time 다이얼 화면 | 같음 | [열람·하위] |
| https://automaton-media.com/articles/reportjp/20261212-484595/ | 아르누보적 빛과 그림자 · 현지 취재 | 같음 | [열람·하위] |
| https://gamewith.jp/gamedb/13482/articles/66919 | 2D 질감을 3D로 | 같음 | [열람·하위] |
| https://www.famitsu.com/article/202612/96677 | UI 가독성 조정 · 장면별 조명 | 같음 | [열람·하위] |
| https://news.17173.com/content/12142026/132126215.shtml | 양피지 · 도금 · 조각 테두리, 노트를 펼치는 느낌 | 같음 | [열람] (기존) |
| https://www.gcores.com/articles/217458 | 가로등 빛 따뜻함 → 차가움 | 같음 | [열람·하위] |
| https://simulationdaily.com/previews/silver-palace-preview/ | cold hues · dream-like | 같음 | [열람·하위] |
| https://playday.one/2026/08/10/silver-palace-dichotomy-test-impressions/ | 베타 메뉴 · 칠판 | 같음 | [열람·하위] |
| https://news.qq.com/rain/a/20260723A0B43A00 | 2차 테스트 단서 하이라이트 · 사고 공간 복원 | 같음 | [열람·하위] |
| https://www.taptap.cn/review/44958223 | (게임 불명 — 근거로 쓰지 않음) | — | [열람·하위] |
| https://www.famitsu.com/news/201711/13145540.html | P5 UI 명도 위계 · 흰 선 · 계층마다 앵글 | 사이트 약관 | [열람·하위] |
| https://www.famitsu.com/news/202311/29325647.html | P3R 메뉴 모델 · 떠 있는 흔들림 | 같음 | [열람·하위] |
| https://segabits.com/?p=54918 | P5 파미통 번역 | 확인 못 함 | [열람·하위] |
| https://itch.io/blog/533534/making-ui-come-to-life-study-of-persona-5 | P5 날짜 전환 12초 | 개인 블로그 | [열람·하위] |
| https://www.pcgamer.com/games/rpg/persona-series-director-says-atluss-flashy-menus-are-actually-really-annoying-to-design | P5 가독성 조정 | 확인 못 함 | [검색 요약만] |
| https://mcvuk.com/business-news/we-knew-immediately-that-we-needed-to-make-a-game-with-a-striking-and-unique-look-to-accompany-the-writing-a-look-that-would-balance-the-mundane-with-the-unfamiliar-and-strange-the-art/ | 디스코 텍스처 · normal 맵 | 확인 못 함 | [열람·하위] |
| https://80.lv/articles/disco-elysium-working-on-ui-design | 디스코 UI | 확인 못 함 | [열람·하위] |
| http://www.gamebanshee.com/39hc9 | Thought Cabinet | 확인 못 함 | [열람·하위] |
| https://mcvuk.com/business-news/behind-the-art-of-hades-we-value-artistic-integrity-and-excellence-in-artistic-craft-at-supergiant-however-were-first-and-foremost-a-game-design-lead-team/ | Hades 펜 · 잉크 | 확인 못 함 | [열람·하위] |
| https://supergiantgames.com/blog/job-opportunity-ui-illustrator-for-hades-ii | UI 그림을 모션용 층으로 | 확인 못 함 | [열람·하위] |
| https://interfaceingame.com/games/honkai-star-rail/ | 스타레일 화면 목록 | 스크린샷 저작권은 게임사 | [열람·하위] |
| https://www.gcores.com/articles/112810 | 명일방주 층 · 비네트 · 그레인 · 자이로 · 전환 | 확인 못 함 | [열람·하위] |
| https://m.163.com/dy/article/EL89O4QK0526DPBA.html | 명일방주 분석(텐센트게임학원 전재) | 원저작 텐센트게임학원 | [열람·하위] |
| https://lettermatic.com/custom/pentiment | Pentiment 획 순서 글꼴 | 확인 못 함 | [열람·하위] |
| https://www.gamedeveloper.com/art/deep-dive-the-art-of-pentiment | Pentiment 평면화 · 원고 메뉴 | 확인 못 함 | [열람·하위] |
| https://inverse.com/gaming/pentiment-game-art-interview | 같음 | 확인 못 함 | [열람·하위] |
| https://www.gamedeveloper.com/design/reading-by-gaslight-a-look-inside-sunless-skies-ui-redesign | Sunless Skies UI 개편 | 확인 못 함 | [열람·하위] |
| https://www.failbettergames.com/news/sunless-skies-pre-production-looking-to-the-skies | 시차 층 · 아르누보 | 확인 못 함 | [열람·하위] |
| https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Professor-Layton-vs-Phoenix-Wright-Ace-Attorney/Professor-Layton-vs-Phoenix-Wright-Ace-Attorney/4-Things-Like-That-/4-Things-Like-That--850437.html | 입체시 시차 | Nintendo 약관 | [열람·하위] |
| https://www.engadget.com/2011-06-10-lead-artist-shawn-robertson-talks-the-aesthetic-evolution-of-bio.html | 바이오쇼크 인피니트 아르누보 → 박람회 | 확인 못 함 | [열람·하위] |
| https://80.lv/articles/the-gdc-talk-about-visual-development-in-games | Bellard 층별 속도 | 확인 못 함 | [열람·하위] |
| https://publications.lib.chalmers.se/records/fulltext/111921.pdf | Beyond the HUD | 학위논문 | [검색 요약만] |
| https://docs.live2d.com/nizimalive/en/manual/effect | 먼지 3층 | 확인 못 함 | [검색 요약만] |
