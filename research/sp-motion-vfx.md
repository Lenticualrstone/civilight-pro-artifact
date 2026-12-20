# 실버 팰리스 모티브 개편 — 모션 · VFX 레퍼런스와 구현 기법 (조사, 2026-12-20)

- **작성일**: 2026-12-20
- **범위**: 《실버 팰리스》 트레일러 · 뽑기 · 전환 연출 묘사, 액체 금속 · 수은 · 페로플루이드 레퍼런스와 「조용한」 변형, 스팀펑크 · 기계 모션, 아르누보 모션, 웹 시안 · Compose/AGSL 구현 기법, 접근성, 모션 토큰 · 효과 목록 제안.
- **겹치지 않게 한 것**: smin · 메타볼 · 구이(gooey) · 크롬 반사 · 밀랍 봉인 원전은 [`detective-blur-chrome-seal.md`](detective-blur-chrome-seal.md) 4절 · 6절, 셰이더 비용 · 폴드8 실측은 [`adaptive-refresh-and-shader-cost.md`](adaptive-refresh-and-shader-cost.md) · [`hourglass-liquid-rendering.md`](hourglass-liquid-rendering.md), 게임 UI 언어 전반은 [`silver-palace-ui.md`](silver-palace-ui.md), 시작 화면 모션은 [`splash-motion.md`](splash-motion.md) · [`splash-motion-graphics.md`](splash-motion-graphics.md)에 있다. 여기서는 링크만 건다.
- **표기 규칙**
  - **[열람]** 페이지를 직접 받아 읽음.
  - **[검색 요약만]** 검색 결과 요약으로만 봄. 원문 미확인.
  - **[막힘]** 403 등으로 못 읽음.
  - **[자체 정리]** 출처를 이번에 열지 못한, 널리 알려진 기법 · 계산. 시안 전에 확인 필요.
  - **(계산)** 이 문서에서 직접 계산한 값. **(추정)** 근거가 약한 판단. **신뢰 낮음** 은 별도 표시.
  - **(규칙 예외)** 확정 시안 A 「조용한 잉크」(광택 · 상시 발광 · 넓은 은빛 금지)와 부딪히는 효과. 판단은 하지 않고 표시만 하며, 각각 조용한 변형을 함께 적는다.
- **알림 — 검색 예산 소진**: 이번 작업 중간에 세션 전체의 웹 검색 한도(200회, 모든 에이전트 공유)가 다 찼다. 그 뒤로는 이미 알고 있는 공식 문서 · 위키 URL만 직접 받아 읽었다. 그래서 아래 주제는 **검색하지 못했다**: 리버스:1999 · 바이오쇼크 인피니트 UI 모션, 압력계 바늘 애니메이션 사례, 페로플루이드 셰이더 데모, T-1000 기법 해설(fxguide 등), bilibili 영상 설명, 레딧 반응, 금고 다이얼 · 레코드 · 커튼 · 사진 현상 UI 사례. 9절에 정리했다.

---

## 0. 요약 — 시안 제작자가 먼저 알 것

1. **《실버 팰리스》 트레일러에서 확인된 액체 은 전환은 하나다.** 게임스컴 2026 트레일러에서 실버리움 시체가 깨지며 은 방울이 흩어지고, 은이 수술실 전체를 덮으며 다음 장면으로 넘어간다. 그 뒤 수술실로 되돌아오는 교차 편집과 짧은 정지 화면, 진홍 제목 카드가 이어진다(RPG Site [열람]). **탈색 · 시간 정지 · 음악 박자에 맞춘 컷은 글 자료에서 확인하지 못했다**(1절).
2. **출시 후 확인된 새 동작: 뽑기(Revelation)는 「리볼버 실린더를 위로 밀어 돌리기」로 시작한다.** 결과 카드는 한 장씩 나오고, 10회 뽑기는 부채꼴로 펼친 요약으로 끝난다(allthings.how [열람]). 뽑기 자체는 앱 범위 밖이므로 **회전 · 멈춤 모션만** 가져온다.
3. **앱의 기존 길이 150/300/450/900ms는 Compose 기본 강성 상수와 거의 정확히 맞물린다.** 질량 1인 스프링의 고유 주기 2π/√k로 계산하면 `StiffnessMedium`(1500) ≈ 162ms, `MediumLow`(400) ≈ 314ms, `Low`(200) ≈ 444ms, `VeryLow`(50) ≈ 889ms다(계산). 그래서 「같은 길이 사다리 위에 성격별 감쇠비만 바꾸는」 토큰 설계가 가능하다(6절).
4. **M3 공식 스프링 토큰을 androidx 소스에서 직접 확인했다**(Apache-2.0 [열람]). 표준: 공간 0.9 감쇠 · 강성 1400/700/300, 효과 1.0 · 3800/1600/800. 표현(Expressive): 공간 0.6/800 · 0.8/380 · 0.8/200. 6절 제안 토큰 가운데 M3 값을 그대로 쓴 것은 `liquid.merge`(표현 공간 기본 0.8/380)뿐이다. 나머지는 같은 강성 사다리 위에 감쇠비만 성격에 맞게 고른 **자체 값**이다.
5. **「조용한 액체 은」은 크롬 반사 대신 등고선으로 그릴 수 있다.** Inigo Quilez의 거리 추정 |f−c|/|∇f|로 메타볼 장의 등고선을 **두께가 일정한 먹선**으로 그린다([열람]). 시안 A 규칙 안에서 액체 은을 표현하는 가장 확실한 길이다.
6. **비용은 「계층 변환 < 경로 다시 그리기 < 작은 면적 셰이더 < 전체 화면 셰이더」 순서다(추정).** 유일한 실측은 기존 문서의 **커버 화면 홈 모래시계 무대(3D 레이마칭, 60fps 상한)**: 0.67 px/dp일 때 62fps, 2.0일 때 19fps. 펼친 화면 · 120Hz · 2D 전환 셰이더는 **아직 잰 적이 없다.** 그러니 이 문서의 비용 등급은 비관적 기준에서 짐작한 값이다. 새 효과는 **짧게 한 번만, 작은 면적에서** 쓰고 전체 화면 셰이더는 전환 순간에만 쓴다.
7. **동작 줄이기는 셰이더에 명시적으로 분기해야 한다(확인 필요).** Compose `MotionDurationScale`은 애니메이션 길이를 늘이고 줄인다([열람]). 하지만 프레임 시간으로 직접 돌리는 셰이더 시간 값까지 줄인다는 근거는 찾지 못했다. Compose가 시스템 배율을 따르는지에 대한 보고도 엇갈린다([검색 요약만]).
8. **깜빡임은 밝기 대신 위치로 표현한다.** WCAG 2.3.1의 기준은 1초에 3번 넘는 밝기 왕복(최대 상대 휘도의 10% 이상, 어두운 쪽이 0.80 미만)이다([열람]). 필름 · 키네토스코프 느낌은 게이트 흔들림(1dp 안팎의 위치 지터), 고정 그레인, 비네트로 낸다. 밝기 깜빡임은 쓰지 않는다.

---

## 1. 《실버 팰리스》 트레일러 · 뽑기 · 전환 연출

### 1.1 확인한 것

| # | 장면 · 동작 | 근거 | 상태 |
| --- | --- | --- | --- |
| S1 | **게임스컴 2026 ONL 트레일러.** 어두운 수술실에서 피르토 박사가 실버리움 시체를 살핀다. 시체가 갑자기 **깨지고**, 반짝이는 **방울이 공중으로 흩어진다**. 은 물질이 **수술실 전체를 덮으며 다음 장면(멀티플레이 구간)으로 넘어간다** | RPG Site (기존 `silver-palace-ui.md` E7과 같은 글을 이번에 다시 읽음) | [열람] |
| S2 | 같은 트레일러에서 액션 구간 사이사이 **카메라가 수술실로 되돌아오는 교차 편집**. 전투가 끝나면 수술실로 돌아와 **짧은 정지 화면** 뒤 멀티플레이를 공개 | RPG Site | [열람] |
| S3 | 마지막에 「House of Greed」가 **진홍색**으로 뜨고, 크레디트 뒤 15초 짧은 예고 | RPG Site · Gamespace | [열람] |
| S4 | **뽑기(Revelation) 시작 = 은색 리볼버.** 화면에 「위로 밀어 실린더 돌리기」 안내(PC는 스페이스). 결과 카드는 **한 장씩** 나오고, 탭하면 다음 장으로 넘어간다. 4·5성은 전신 그림 공개와 짧은 장면으로 흐름을 끊는다. 10회 뽑기는 열 장을 **부채꼴로 펼친** 요약으로 끝난다 | allthings.how (2026-12, 출시 후 가이드) | [열람] · 이미지 URL만 (아래) |
| S5 | PV 오프닝: 「하바네라」 피아노 편곡에서 「아이다」 곡으로 넘어감. 레드 로즈의 춤은 《카르멘》에 맞춤. 컷 연출은 효과보다 **인물 배치 · 구도 · 다양한 카메라 각도**에 기댐. 살짝 열린 문틈으로 리볼버를 겨누는 **1인칭 시점** | Inven Global PV · 테스트 분석 기사 (출시 트레일러가 아니라 이전 PV 기준) | [열람] |
| S6 | 체험 서버 리뷰: UI는 양피지 질감 · 짙은 보라와 금 · 금속 장식 테두리. 회중시계 · 톱니 · 돋보기 · 밀랍 봉인 소재. **패널을 열 때마다 수사 노트를 펼치는 느낌**. 「기억의 궁전」 방식으로 흩어진 단서를 시각 연출로 재구성 | 17173 (2026-12-14) | [열람] |
| S7 | 1.0 출시 트레일러 「Burned to Cinders」(영 · 일 · 한 · 번체 중문판) | Gematsu | 제목만 [검색 요약만] · 본문 [막힘](403) |

이미지 URL(내려받지 않음, 화면 참고용 · 저작권 Elementa Games):
- 실린더 안내 화면: https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-reveal-cylinder.webp
- 10회 요약(부채꼴): https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-x10-summary.webp

### 1.2 찾지 못한 것 (요청 항목 중)

- **탈색 · 시간 정지 연출**: 기사 · 리뷰 어디에도 묘사가 없다. 「정지 화면」(S2)만 확인. 기존 `silver-palace-ui.md` J3의 「계속 주시하면 드러남」이 가장 가까운 근거다.
- **피아노 · 오케스트라 박자에 맞춘 컷**: 음악 구성(S5)은 확인했지만 컷이 박자에 맞는다는 서술은 없다. 영상을 직접 봐야 한다(브라우저 사용 금지 조건이라 이번에는 못 봄).
- **공식 유튜브 URL**: 채널(@SilverPalace-Official)만 [검색 요약만]. 개별 영상 ID는 확인 못 함.
- **bilibili · 레딧 반응**: 검색 결과에 해당 글이 없었다. 이후 검색 예산이 소진됐다.

### 1.3 앱으로 옮길 때 (원리만)

| 실버 팰리스 장면 | 앱에서의 모션 원리 | 쓸 곳(후보) | 범위 메모 |
| --- | --- | --- | --- |
| S1 은이 방을 덮는 전환 | **물질이 화면을 채우며 장면이 바뀐다** — 점에서 퍼지는 불규칙 가장자리 마스크 | 큰 화면 전환 1곳(예: 장 · 세계관 바꾸기) | 넓은 은빛은 (규칙 예외) → 먹 번짐으로 |
| S1 방울 흩어짐 | **깨짐 → 방울 → 다시 모임** | 삭제 · 되돌리기 같은 드문 순간 | 기존 「삭제 — 흩어져 증발」과 같은 계열 |
| S2 교차 편집 · 정지 화면 | **기준 장면으로 돌아오는 리듬, 공개 직전 한 박 멈춤** | 단서 연결 확정 직전 80–150ms 정지 | 길이는 6절 토큰 |
| S4 실린더 돌리기 | **밀면 한 칸(60°)씩 걸리는 회전 · 멈춤** | 장 · 버전 고르기 다이얼(후보) | 뽑기 기능은 범위 밖 |
| S4 한 장씩 → 부채꼴 요약 | **순차 공개 뒤 전체를 한눈에** | 여러 항목 가져오기 · 저장 결과 | — |
| S6 노트를 펼치듯 열리는 패널 | **왼쪽 경첩으로 열리는 회전 + 그림자** | 측면 패널 · 문서 열기 | — |

---

## 2. 액체 금속 · 수은 · 페로플루이드, 그리고 조용한 버전

### 2.1 레퍼런스

- **T-1000(《터미네이터 2》, 1991)** — ILM(데니스 뮤렌 감독)의 CG는 약 42–43컷뿐이고 실물 효과 50–60개와 섞었다. 15초 렌더에 최대 10일이 걸려 CG를 아껴 썼다(Wikipedia [열람]). 시안에 주는 교훈은 **액체 금속은 드물게 쓸 때 강하다**는 점이다. 반사 · 모핑의 구체적 기법은 이 문서에 없다 → 검색 못 함(9절).
- **페로플루이드** — 강한 수직 자기장에서 표면이 규칙적인 봉우리와 골로 솟는다(로젠스바이크 불안정). 일정 세기를 넘어야 봉우리가 생긴다. 소리에 맞춰 반응하는 전시 · 조각(코다마 사치코)도 있다(Wikipedia [열람]). → **「문턱을 넘으면 솟는다」는 임계 동작**이 UI의 「확정」 감각과 맞는다. 육각 배열 여부는 이 글에서 확인 못 함.
- **크롬 · 메타볼 · 구이 원전** — [`detective-blur-chrome-seal.md`](detective-blur-chrome-seal.md) 4절 · 6.1절(IQ smin, Codrops 메타볼, Paper Shaders Liquid Metal 등). 다시 적지 않는다.

### 2.2 조용한 버전 — 반사 없이 액체 은을 그리는 법

| 기법 | 원리 | 근거 | 시안 A 적합 |
| --- | --- | --- | --- |
| **흑백 실루엣 메타볼** | smin으로 합친 거리장을 `smoothstep`으로 한 번 잘라 먹색 면으로만 | 기존 6.1(IQ smin, MIT) | 적합 |
| **등고선(선화)** | 같은 장을 여러 높이에서 잘라 **일정 두께의 먹선**으로: 거리 추정 `de = |f−c| / |∇f|` 뒤 `smoothstep(eps, 2eps, de)` | IQ 「distance」 글 [열람] — 그 페이지에는 라이선스 표기가 없다. MIT 표기는 IQ 글 목록 페이지(기존 문서 근거)에 있다 | 적합 — **추천 1순위** |
| **은필 · 해칭** | 장의 기울기 방향으로 짧은 선(판화 해칭), 반사 대신 선 밀도로 둥근 느낌 | [자체 정리] | 적합 |
| **한 줄 하이라이트** | 크롬 대신 가장자리 안쪽에 얇은 흰 선 하나 | [자체 정리], 기존 6.4절 「밝은 종이 위 크롬」 논의와 같은 방향 | 적합 |
| 매트캡 · 환경 반사 크롬 | 법선 → 반사 텍스처 | 기존 4절 | **(규칙 예외)** |

등고선은 여러 개를 그릴 때 `fract(f·N)`로 반복한 값에 같은 거리 추정을 쓴다. 기울기는 해석적으로 구하거나 중앙 차분으로 구한다(중앙 차분은 장 계산이 2–4번 더 듦 — IQ 글).

---

## 3. 스팀펑크 · 기계 모션

| 동작 | 물리 · 원리 | 근거 | 앱 모션 제안 |
| --- | --- | --- | --- |
| **톱니 맞물림** | 맞물린 두 톱니의 회전 속도 비는 톱니 수의 반비례(ω₁N₁ = ω₂N₂), 방향은 반대 | [자체 정리] | 불확정 진행 표시(로딩)에만. 선형 회전, 화면 밖이면 멈춤 |
| **탈진기 틱** | 앵커(되튐) 탈진기는 주기 일부에서 탈진 바퀴를 **뒤로 밀고**, 데드비트 탈진기는 되튐을 없앴다. 손목시계는 초당 6–8박(3–4Hz) | Wikipedia 「Escapement」 [열람] — 다만 **초침이 눈에 보이게 되튄다**는 서술은 없음 | 초 단위 「딱」 이동 + 아주 작은 되튐(0.5°)은 **디자인 선택**(신뢰 낮음). 데드비트 = 되튐 없는 딱 멈춤 |
| **CSS 초침** | `steps(60)` 회전으로 1초마다 점프. `steps()`는 단계 안에 곡선을 못 넣어서, 바깥 요소는 계단, 안쪽 요소는 6°짜리 짧은 ease를 겹친다 | CSS 시계 튜토리얼들 · W3C CSSWG 스레드 [검색 요약만] | 웹 시안에서 같은 방법 |
| **압력계 · 검류계 바늘** | 계기는 코일 · 바늘의 공진을 **감쇠시켜** 진동 없이 빨리 자리 잡게 만든다. 웨스턴 계기는 전도성 금속 틀이 감쇠기 역할 | Wikipedia 「Galvanometer」 [열람] — 임계 감쇠 · 오버슈트라는 말은 없음 | 「정확한 계기」 = ζ≈0.8 (오버슈트 1.5%), 「낡은 증기 계기」 = ζ≈0.45 (약 21%) — 6절 |
| **증기 · 연기** | Perlin 잡음을 속도장으로 쓰면 입자가 몰리는 곳이 생긴다. 잠재장의 **curl**을 쓰면 발산이 없는 흐름이 된다(Bridson 외 2007). 바이탄젠트 잡음은 같은 성질에 더 싸다고 함 | SIGGRAPH 논문 목록 [검색 요약만] · `atyuwen/bitangent_noise` **MIT** [열람] | 입자 연기는 비싸다. 조용한 버전: 흐린 알파 스프라이트 2–3겹이 천천히 떠오름 |
| **황동 셔터 · 조리개** | 날개(blade) N장이 각자 축을 중심으로 돌며 다각형 구멍이 열림. 어려운 점은 축 위치와 겹침 | CodePen 사례 · POV-Ray 포럼 [검색 요약만] | 다각형 구멍(6–8각)을 **회전 + 확대**하는 것만으로도 조리개로 읽힘 → graphics-shapes `RoundedPolygon` |
| **금고 다이얼** | 한 칸(360°/N)씩 걸리는 멈춤(디텐트) | [자체 정리] | 리볼버 실린더(S4)와 같은 「칸 걸림 회전」 |
| **회전 레코드** | 33⅓rpm = 200°/s, 45rpm = 270°/s | (계산) | 녹음 재생 중에만, 작은 원판 |
| **필름 · 키네토스코프** | 밝기 깜빡임은 WCAG 2.3.1 위험 | W3C [열람] | **게이트 흔들림**(±0.5–1dp, 12–16Hz 계단) + **고정 그레인**(알파 ≤4%) + 비네트. 밝기 왕복 금지 |

WCAG 2.3.1 정리([열람]):
- 깜빡임 1회 = 서로 반대인 밝기 변화 한 쌍. 크기는 최대 상대 휘도(1.0)의 **10% 이상**, 어두운 쪽이 **0.80 미만**일 때만 센다.
- 빨간 깜빡임은 채도 높은 빨강(R/(R+G+B) ≥ 0.8)이 낀 변화 쌍을 따로 센다.
- 면적 한도는 10° 시야의 25%다. 참고 크기는 341×256 CSS px.
- **1초에 3번 이하**이거나 면적 한도 안이면 통과한다.

---

## 4. 아르누보 모션

| 동작 | 원리 | 근거 | 구현 메모 |
| --- | --- | --- | --- |
| **덩굴 · 선이 자라는 stroke-draw** | 경로 길이를 1로 정규화(`pathLength="1"`)하고 `stroke-dasharray: 1`, `stroke-dashoffset: 1→0` | [자체 정리] — MDN 미열람 | Compose: `PathMeasure.getSegment(0, L·t, dst)` 또는 대시 효과. **큰 경로를 매 프레임 고치지 말라**(Android 렌더링 문서 「Animating large Paths」 [열람]) → 짧은 선, 한 번만 |
| **꽃 문양이 피는 전개** | 원 → 꽃잎 N개 별 모양으로 형태 보간 + 살짝 회전 | Compose graphics-shapes `Morph(RoundedPolygon, RoundedPolygon.star(n))` [열람], 버전 1.0.1 | 공식 예제의 누름 효과 스프링은 감쇠 0.4 · `StiffnessMedium`. 시안 A에서는 감쇠 0.8 이상 권장 |
| **무대 막(커튼)** | 가운데서 양쪽으로 갈라지며 열림. 무게감 = 처음엔 무겁고 끝은 부드럽게 | [자체 정리]. 극장 은유 근거는 `silver-palace-ui.md` E6 · 7.1 | 두 판 `translationX` + 접힌 주름은 작은 사인 음영 셰이더(선택) |
| **카드 · 종이 뒤집기** | `rotationY` 0→180°, 90°에서 앞뒤 내용 교체, 원근 거리 | Compose `graphicsLayer`(`rotationY` · `transformOrigin` · `cameraDistance`) [열람] | 웹: `perspective` + `backface-visibility: hidden` [자체 정리] |
| **노트 펼치기(S6)** | 왼쪽 가장자리 경첩 `transformOrigin(0, 0.5)` 회전 | `graphicsLayer` 문서 [열람] | — |
| **잉크 번짐** | ① 스프라이트 시트 마스크(25프레임, `steps(24)`, 0.8초) ② 잡음으로 흔든 원형 마스크 | ① CodyHouse 「Ink transition」 [열람] — **라이선스 미확인 → 원리만**, Codrops 2016 CSS 마스크 글 [검색 요약만] ② Codrops feTurbulence 글 [열람] | 웹: feTurbulence(`fractalNoise`, `baseFrequency` 0.02–0.2) → feDisplacementMap으로 마스크 가장자리 흔들기. Compose: AGSL fbm 문턱 |
| **사진 현상** | 빈 인화지에서 **어두운 부분부터** 떠오르고 밝은 부분은 끝까지 흰색으로 남음. 단조 변화라 깜빡임이 아님 | [자체 정리] | AGSL: `smoothstep(t−w, t, 1−luma)`로 픽셀별 등장. 웹: CSS `filter` 또는 WebGL. 세피아는 (규칙 예외 아님 — 흑백 계조 안) |

---

## 5. 구현 기법

### 5.1 웹 시안 (단일 HTML)

| 기법 | 쓰임 | 상태 · 지원 | 근거 |
| --- | --- | --- | --- |
| **CSS `linear()` 곡선** | 스프링 · 되튐을 표본점으로 근사. 점을 약 2배로 늘리면 매끈해짐. 되튐 예시는 약 30점 | Chrome/Edge 113, Firefox 112, Safari 17.2 | Chrome 문서 [열람]. Jake Archibald · Adam Argyle의 생성기 |
| **같은 문서 View Transitions** | `document.startViewTransition()`으로 이전 · 새 상태 스냅샷 사이를 CSS 애니메이션 | Chrome 111+, Firefox 144+, Safari 18+. 없으면 DOM만 바꾸는 대체 경로 필수 | Chrome 개요 [열람] |
| 문서 간 View Transitions | 여러 페이지 시안일 때 `@view-transition` | Chrome 126, Safari 18.2, Firefox 일부 | [검색 요약만] |
| **SVG feTurbulence + feDisplacementMap** | 종이 결 · 잉크 가장자리 · 열 아지랑이 | `type="fractalNoise"`는 부드러운 구름, `turbulence`는 물결선. `numOctaves` 5 넘으면 차이 미미. **`baseFrequency`를 애니메이트하면 비싸다** — 작은 면적에서만, 모바일에서 과하게 쓰지 말 것 | Codrops [열람] (데모 MIT) |
| **SVG stroke-dashoffset** | 덩굴 · 선 그리기 | — | [자체 정리] |
| **CSS `@property`** | 사용자 정의 속성(마스크 반지름, 각도)을 타입 있는 값으로 보간 | — | [자체 정리] — MDN 미열람, 시안 전 지원 확인 |
| **WebGL2 프래그먼트 셰이더** | 액체 퍼짐 · 등고선 · 사진 현상 | 기존 시안은 **컨텍스트 하나를 나눠 씀**(Android Chrome 활성 컨텍스트 한도) | 기존 `detective-blur-chrome-seal.md` 4절 |
| curtains.js | DOM 이미지를 WebGL 평면으로 | **MIT** [열람]. 단일 파일 · 외부 스크립트 없음 원칙이라 라이브러리는 안 쓰고 원리만 | — |

**스프링을 웹 시안에 그대로 옮기는 법** (계산 · 직접 작성 코드):

```js
// 질량 1 스프링(ζ, k)을 표본점으로 만들어 CSS linear()로. Compose spring(ζ, k)와 같은 궤적.
// ζ ≤ 1만 지원(과감쇠 ζ > 1은 처리 안 함).
function springLinear(zeta, k, stops = 40) {
  const w = Math.sqrt(k), T = (zeta >= 1 ? 6.6 : 4.6 / zeta) / w; // 1% 안착 시간(근사)
  const x = t => zeta < 1
    ? 1 - Math.exp(-zeta*w*t) * (Math.cos(w*Math.sqrt(1-zeta*zeta)*t)
        + zeta/Math.sqrt(1-zeta*zeta) * Math.sin(w*Math.sqrt(1-zeta*zeta)*t))
    : 1 - Math.exp(-w*t) * (1 + w*t);
  const pts = Array.from({length: stops + 1}, (_, i) => x(T*i/stops).toFixed(4));
  pts[stops] = '1'; // 1% 안착에서 끊기므로 마지막 점을 1로 고정(끝에서 튀는 것 방지)
  return { easing: `linear(${pts.join(', ')})`, ms: Math.round(T * 1000) };
}
```

### 5.2 안드로이드 (Compose · AGSL)

| 도구 | 핵심 | 근거 |
| --- | --- | --- |
| `spring(dampingRatio, stiffness)` | 기본값은 감쇠 1.0 · `StiffnessMedium`. 상수: 감쇠 0.2/0.5/0.75/1.0, 강성 50/200/400/1500. `MediumLow`(400)은 등장 · 퇴장 전환의 기본 강성. **중간에 목표가 바뀌어도 속도가 이어져** 손 조작에 맞음 | Compose 문서 · `Spring` 참조 [열람] |
| `tween` · `keyframes` · `keyframesWithSpline` · `PathEasing` | 정해진 연출. `ArcMode`로 2D 이동을 호로. 여러 구간 곡선은 `PathEasing` | Compose 문서 [열람] |
| `MotionScheme` 토큰 | 표준 · 표현 스프링 6종씩(6절 표) | androidx 소스 `StandardMotionTokens.kt` · `ExpressiveMotionTokens.kt` **Apache-2.0** [열람] |
| `SharedTransitionLayout` + `sharedElement` / `sharedBounds` | 같은 내용이면 `sharedElement`(영웅 전환), 모양이 다르면 `sharedBounds`(컨테이너 변환, 글자 굵기 · 색 바뀜 포함). **모디파이어 순서가 다르면 튄다.** View · `Dialog` · `ModalBottomSheet`와는 안 섞이고, **도형 클립 보간이 자동이 아니다** | Compose 공유 요소 문서 [열람] |
| `graphicsLayer { }` | 변환 · 투명도 · `renderEffect` · 합성 전략. 애니메이션은 **람다형**으로(재구성 없이 그리기 단계만). 투명도 < 1이나 RenderEffect가 있으면 화면 밖 버퍼가 생김. 겹치지 않는 내용은 `ModulateAlpha`로 버퍼 생략. `LayerOutsets`(1.12.0-alpha01+)로 그림자 잘림 방지 | Compose 그래픽 모디파이어 문서 [열람] |
| `drawWithCache` | 셰이더 · 브러시 · 경로를 크기가 같은 동안 캐시 | 같은 문서 [열람] |
| AGSL `RuntimeShader` | **API 33부터.** 좌표 원점은 왼쪽 위, 결과는 premultiplied. `layout(color)` 유니폼은 색 공간 변환. `uniform shader`는 `eval()`로 표본. `setInputBuffer`는 색 관리 없이(법선 · 높이맵용) | `RuntimeShader` 참조 [열람] |
| `RenderEffect.createRuntimeShaderEffect(shader, "name")` | 부모와 **자식 전체**에 셰이더 적용(전환 효과용). 커스텀 View에 그리는 것보다 비쌈 | AGSL 사용 문서 [열람] |
| graphics-shapes `Morph` | 다각형끼리만 보간. 임의 경로는 AnimatedVectorDrawable + shapeshifter | Compose 도형 문서 [열람] |
| Lottie vs Rive | Rive Android 런타임 **MIT**, 최소 SDK 21, 4개 ABI 기본. 위키미디어 실험: Rive를 넣으면 AAB **약 14.8MB**(네이티브 12.3MB) 증가, arm64 기기 설치 크기 약 11–12MB 증가. 시스템 글자 크기를 자동으로 따르지 않음. 성능 일반론은 내리지 않음. Lottie는 JSON | rive-android [열람] · Wikimedia T433250 (2026-07~09) [열람] |
| LottieFiles 무료 파일 | Lottie Simple License: 상업 사용 · 수정 가능, 표시 권장. **수정본도 같은 조건으로 배포**, 파일을 모아 경쟁 서비스 금지 | LottieFiles 라이선스 [열람] |

**판단(추정)**: 이번 개편 효과는 대부분 Compose 기본 API + 작은 AGSL로 된다. Rive는 크기 비용이 크고, Lottie JSON은 「테마 · 템플릿은 데이터 플러그인으로」 원칙(AGENTS.md 2-4)과 맞을 **가능성**이 있다(실행 코드가 아닌 데이터). 플러그인 형식으로 받을지는 사용자 결정 사항이라 `notes/improvement-notes.md` 후보로만 남긴다.

### 5.3 120Hz 프레임 예산 · 배터리

- 프레임 창은 60fps 16ms, 90fps 11ms, **120fps 8ms**. 창을 1ms라도 넘기면 그 프레임은 통째로 버려진다(Android 렌더링 문서 [열람]).
- 그 문서가 권하는 것:
  - 애니메이션은 레이아웃 속성 말고 **그리기 속성**(이동 · 회전 · 투명도)으로.
  - `clipPath`는 피하고 도형 그리기로 바꾼다.
  - 큰 경로는 매 프레임 고치지 않는다.
- 폴드8 기존 실측:
  - 화면 사양: 펼친 화면 2448×1848, 지원 주사율 120 · 80 · 60 · 48 ….
  - 셰이더 실측은 **커버 화면 홈 무대(3D SDF 레이마칭, 60fps 상한)** 하나뿐이다: 0.67 px/dp 62fps, 2.0 px/dp 19fps. 발열은 피부 40–42°C.
  - **펼친 화면 · 120Hz · 2D 전환 셰이더(`LiqOverlay` 포함)는 측정 없음.** 아래 등급은 이 비관적 기준에서 짐작한 것이다.
- **비용 등급** (이 문서 효과 목록에서 씀, 추정):
  - **A** 계층 변환(`graphicsLayer` 이동 · 회전 · 크기 · 투명도). 120Hz에서 사실상 무료.
  - **B** 경로 다시 그리기(stroke-draw, Morph, 대시). 짧은 경로는 무난, 긴 경로 · 매 프레임 변경은 위험.
  - **C** 작은 면적 AGSL(카드 · 아이콘 크기, 화면의 10% 미만). 짧게 쓰면 무난.
  - **D** 전체 화면 RenderEffect · AGSL. 전환 순간(≤ 900ms)에만. **이 문서의 제안(미측정)**: 0.5–0.67 px/dp로 낮춰 그린 뒤 키워 붙이기. 기존 `hourglass-liquid-rendering.md`는 업스케일보다 **가장자리 AA를 먼저** 하라고 적었으니 그 순서를 따른다.
- 배터리 원칙(추정): 무한 반복(톱니 · 레코드 · 연기)은 **보일 때만** 돌린다. 정지 상태에서는 프레임을 요청하지 않는다. 주사율 제어는 기존 `adaptive-refresh-and-shader-cost.md`를 따른다.

### 5.4 접근성 — 동작 줄이기

- **웹**: `@media (prefers-reduced-motion: reduce)`에서 이동 · 확대 · 회전은 끄고 투명도 변화만 150ms 이하로 남긴다([자체 정리], 기존 `splash-motion.md` 원칙과 같음).
- **Compose**: `MotionDurationScale.scaleFactor`가 0이면 모션은 다음 프레임 콜백에서 끝나고, 10이면 100ms가 1000ms가 된다([열람]). 시스템 「애니메이션 삭제」와의 연결에는 다음 보고가 있다(모두 [검색 요약만], 엇갈림).
  - 1.2.0-alpha05부터 Compose가 애니메이터 배율을 따른다는 Compose 팀원 발언(Kotlin Slack).
  - 실제로는 안 된다는 개발자 보고.
  - 무한 애니메이션이 일부 기기에서 멈췄다는 보고.
  - iOS용 Compose Multiplatform은 모든 길이를 0으로 만든다는 보고.
- **결론**: 셰이더 시간 유니폼을 `withFrameNanos`로 직접 돌리는 효과는 **명시적으로 분기**한다. `Settings.Global.ANIMATOR_DURATION_SCALE == 0`을 읽어 정지 그림이나 투명도 전환으로 바꾼다. **확인 필요**: 폴드8 실기기에서 「애니메이션 삭제」를 켜고 `animate*` · `Animatable` · `rememberInfiniteTransition`이 각각 어떻게 되는지 재 볼 것.
- **깜빡임**: 3절 WCAG 2.3.1. 이 문서의 모든 효과는 **밝기 왕복이 없다**(단조 변화만).

---

## 6. 모션 토큰 제안

### 6.1 기존 기준과의 관계

앱 기존 기준(유지):
- **곡선**: 표준 `cubic-bezier(0.2, 0, 0, 1)` · 강조 감속 `(0.05, 0.7, 0.1, 1)` · 강조 가속 `(0.3, 0, 0.8, 0.15)`.
- **길이**: 150 / 300 / 450 / 900ms.

이 곡선 세 개는 Material 3의 표준 · 강조 감속 · 강조 가속과 같은 값이다(기존 `splash-motion.md` 5항 — MDC-Android Motion.md, `detective-apply-v6.md` — androidx `MotionTokens.kt`). 새 토큰은 **이 사다리를 바꾸지 않고**, 같은 길이 칸에 **성격별 스프링 감쇠비**를 붙인다.

강성과 길이의 대응(질량 1, 계산):
- 고유 주기 2π/√k
- 안착 시간(1%): 감쇠 부족(ζ<1)은 약 4.6/(ζ√k), 임계(ζ=1)는 약 6.6/√k
- 오버슈트: exp(−ζπ/√(1−ζ²))

| 기존 길이 | 맞는 강성(ζ=1) | 2π/√k | 1% 안착 | Compose 상수 |
| --- | --- | --- | --- | --- |
| 150ms | 1500 | 162ms | 170ms | `StiffnessMedium` |
| 300ms | 400 | 314ms | 330ms | `StiffnessMediumLow` |
| 450ms | 200 | 444ms | 467ms | `StiffnessLow` |
| 900ms | 50 | 889ms | 933ms | `StiffnessVeryLow` |

M3 공식 스프링(androidx 소스, Apache-2.0 [열람])과 계산한 안착 시간:

| 토큰 | 표준 ζ / k | 안착(계산) | 표현 ζ / k | 안착 · 오버슈트(계산) |
| --- | --- | --- | --- | --- |
| 공간 빠름 | 0.9 / 1400 | ≈137ms | 0.6 / 800 | ≈271ms · 9.5% |
| 공간 기본 | 0.9 / 700 | ≈193ms | 0.8 / 380 | ≈295ms · 1.5% |
| 공간 느림 | 0.9 / 300 | ≈295ms | 0.8 / 200 | ≈407ms · 1.5% |
| 효과 빠름 | 1.0 / 3800 | ≈107ms | (같음) | — |
| 효과 기본 | 1.0 / 1600 | ≈165ms | (같음) | — |
| 효과 느림 | 1.0 / 800 | ≈233ms | (같음) | — |

**Apple의 길이 · 되튐 표기**(WWDC23 「Animate with springs」 [열람]):
- 강성은 (2π/길이)²다. 위 2π/√k와 같은 정의다.
- 되튐 0이 기본, 0.15는 거의 안 튐, 0.3은 눈에 띔, 0.4를 넘으면 UI에는 과함.
- 페이지가 준 감쇠 공식은 받아 온 형태가 깨져 있어서 옮기지 않는다. 「되튐 ≈ 1 − ζ」는 **(추정)** 이다.

### 6.2 성격별 토큰 (제안)

| 성격 | 토큰 이름(후보) | 값 | 길이 칸 | 쓰임 | 동작 줄이기 |
| --- | --- | --- | --- | --- | --- |
| **기계적** | `mech.tick` | spring ζ0.6 · k2500 (안착 ≈153ms, 오버슈트 9.5%, 계산) | 150 | 초 틱, 칸 걸림 한 칸 | 즉시 이동 |
| | `mech.detent` | spring ζ0.7 · k1500 (≈170ms, 4.6%) | 150 | 금고 다이얼 · 토글 손잡이 | 즉시 |
| | `mech.cylinder` | spring ζ0.55 · k800 (≈296ms, 12.6%) + 놓을 때 속도 이어받기 | 300 | 60° 실린더 회전(S4) | 즉시 |
| | `mech.gauge` | spring ζ0.8 · k300 (≈330ms, 1.5%) | 300 | 진행 · 수치 바늘(정확한 계기) | 즉시 |
| | `mech.gauge.worn` | spring ζ0.45 · k300 (≈590ms, 20.5%) | 450 | 「낡은 증기 계기」 연출 한 번 | `mech.gauge`로 |
| | `mech.shutter` | tween 300 · 표준 곡선 | 300 | 조리개 · 셔터 열림 | 투명도 150 |
| | `mech.gear` | 선형 회전, 톱니비 유지 | 무한 | 로딩 중에만 | 정지 그림 |
| **액체** | `liquid.merge` | spring ζ0.8 · k380 (M3 표현 공간 기본) | 300 | 방울 합쳐짐 · 선택 표시 이동 | 투명도 |
| | `liquid.wobble` | spring ζ0.3 · k800 (≈542ms, 37%) — **진폭 2–4% 크기만** | 450 | 작은 수은 방울의 떨림(표면 장력) | 없음 |
| | `liquid.spread` | tween 450 · 강조 감속 | 450 | 퍼지는 마스크 · 번짐 | 교차 페이드 150 |
| | `liquid.flood` | tween 900 · 강조 감속 | 900 | 은 · 먹이 화면을 덮는 장 전환(S1) | 교차 페이드 150 |
| | `liquid.fall` | tween 300 · 강조 가속 | 300 | 떨어짐(중력) — 착지 뒤 `liquid.wobble` | 없음 |
| **종이** | `paper.flip` | tween 450 · 표준 / 손 조작은 spring ζ0.85 · k400 (≈271ms, 0.6%) | 450 | 카드 뒤집기 · 노트 펼치기 | 교차 페이드 150 |
| | `paper.draw` | tween, **길이 비례** 600–1200ms 범위 · 표준 곡선 | 900 | 덩굴 stroke-draw | 다 그린 상태로 |
| | `paper.develop` | tween 900 · 선형에 가까운 감속(강조 감속) | 900 | 사진 현상 · 잉크 번짐 | 투명도 300 |
| **무대** | `stage.curtain.open` | tween 900 · 강조 감속 (또는 spring ζ1 · k50) | 900 | 막이 열림 | 교차 페이드 150 |
| | `stage.curtain.close` | tween 450 · 강조 가속 | 450 | 막이 닫힘 | 교차 페이드 150 |
| | `stage.hold` | 정지 80–150ms | — | 공개 직전 한 박(S2 정지 화면) | 그대로 |
| | `stage.stagger` | 항목 간격 40–60ms, 최대 6개까지 | — | 부채꼴 펼침(S4) · 목록 등장 | 간격 0 |

- **새 곡선은 하나만 후보로**: 무대 막의 무게감을 위한 대칭 `cubic-bezier(0.65, 0, 0.35, 1)`. 기존 세 곡선 밖이므로 시안에서 비교한 뒤 결정한다.
- **웹 시안 ↔ Compose 일치**: 스프링 토큰은 5.1의 `springLinear(ζ, k)`로 만든 `linear()` 값과 계산된 ms를 그대로 CSS에 쓴다.
- 오버슈트 15% 넘는 토큰(`mech.gauge.worn`, `liquid.wobble`)은 **한 화면에 하나**, 드문 순간에만.

---

## 7. 효과 목록

비용 등급은 5.3절(A 계층 변환 · B 경로 · C 작은 셰이더 · D 전체 화면 셰이더). 비용은 모두 **추정**이고 폴드8 실측은 아직 없다.

### E1. 은이 덮는 장 전환 (S1) — (규칙 예외: 넓은 은빛) / 조용한 변형: 먹 번짐
- **원리**: 시작점(누른 곳)에서 반지름 r(t)가 자라는 원형 거리장에 fbm 잡음을 더해 가장자리를 흔든다. 안쪽은 새 화면, 경계 띠는 은(또는 먹) 테두리.
- **웹**: WebGL2 프래그먼트 셰이더(두 화면 텍스처), 또는 `@property --r` + `mask-image: radial-gradient()` + SVG feDisplacementMap으로 마스크 가장자리 흔들기.
- **Compose/AGSL**: `graphicsLayer { renderEffect = RenderEffect.createRuntimeShaderEffect(sh, "content").asComposeRenderEffect() }`, 유니폼 `progress` · `origin`. 이전 화면은 `rememberGraphicsLayer()`로 찍어 `uniform shader`로 넘김.
- **토큰**: `liquid.flood` 900ms.
- **비용**: D(추정, 미측정). 낮은 밀도로 그리는 안은 제안일 뿐, 900ms 한 번.
- **동작 줄이기**: 교차 페이드 150ms.

### E2. 방울 흩어짐 → 다시 모임
- **원리**: 깨짐 순간 방울 N(24–48)개에 바깥 속도 + 중력. 되돌리기 때 smin 메타볼로 모임.
- **웹**: Canvas2D 원 + 마지막에 SVG 구이 필터, 또는 WebGL 메타볼.
- **Compose/AGSL**: 작은 면적 AGSL(방울 좌표 배열 유니폼 `float[]`) 또는 `Canvas.drawCircle` N개.
- **토큰**: `liquid.fall` → `liquid.wobble`, 모임은 `liquid.merge`.
- **비용**: C(카드 크기), 원만 쓰면 A–B.
- **동작 줄이기**: 투명도로 사라짐 · 나타남.

### E3. 등고선 액체 (조용한 액체 은) — 시안 A 적합
- **원리**: 메타볼 장 f의 등고선을 |f−c|/|∇f|로 일정 두께 먹선(2절).
- **웹**: WebGL2 셰이더.
- **Compose/AGSL**: `ShaderBrush(RuntimeShader)`로 `drawRect`. 기울기는 해석적으로.
- **토큰**: 형태 변화는 `liquid.merge`.
- **비용**: C. 정지 상태면 그리지 않음.
- **동작 줄이기**: 정지 그림.

### E4. 정지 · 탈색 (시간 정지 느낌) — 게임 근거 없음, 기존 「주시하면 드러남」 계열
- **원리**: 배경 채도 1→0, 공개 대상만 원색. 동시에 `stage.hold`.
- **웹**: 배경 레이어 `filter: grayscale()` 전환, 또는 `backdrop-filter`.
- **Compose**: `RenderEffect.createColorFilterEffect(ColorMatrixColorFilter(채도 0))`. 누른 점에서 원형으로 퍼지면 AGSL.
- **토큰**: 300 표준, 해제는 150.
- **비용**: 균일 탈색 C–D(화면 밖 버퍼 1개), 원형 퍼짐 D.
- **동작 줄이기**: 즉시 바뀜(밝기 변화가 아니므로 유지 가능).

### E5. 실린더 · 금고 다이얼 칸 걸림 (S4)
- **원리**: 끌기 → 놓을 때 속도를 넘겨받아 가장 가까운 360°/N으로 스프링.
- **웹**: Pointer Events + JS 스프링(같은 ζ, k).
- **Compose**: `Modifier.draggable` + `Animatable.animateTo(target, spring(0.55f, 800f), initialVelocity)`, `graphicsLayer.rotationZ`.
- **토큰**: `mech.cylinder` / `mech.detent`.
- **비용**: A.
- **동작 줄이기**: 즉시 칸 이동.

### E6. 압력계 바늘
- **원리**: 값 변화 = 목표각, 감쇠 스프링.
- **웹**: JS 스프링 → `transform: rotate()`.
- **Compose**: `animateFloatAsState(spring(0.8f, 300f))` → `rotationZ`.
- **토큰**: `mech.gauge` / `.worn`.
- **비용**: A.
- **동작 줄이기**: 즉시.

### E7. 탈진기 초침 틱
- **원리**: 초당 1칸, 칸마다 작은 오버슈트(되튐은 디자인 선택).
- **웹**: 바깥 `steps(60)` + 안쪽 6° 짧은 ease(3절).
- **Compose**: `LaunchedEffect` 1초 루프마다 `Animatable.animateTo(+6°, mech.tick)`.
- **토큰**: `mech.tick`.
- **비용**: A.
- **동작 줄이기**: 계단 이동만.

### E8. 톱니 맞물림 로딩
- **원리**: ω₁N₁ = ω₂N₂, 서로 반대 방향.
- **웹**: CSS `animation: spin linear infinite`, 속도 비 적용.
- **Compose**: `rememberInfiniteTransition` → `rotationZ`.
- **토큰**: `mech.gear`.
- **비용**: A. 화면 밖이면 멈춤.
- **동작 줄이기**: 정지 그림 + 「불러오는 중」 글자.

### E9. 조리개 열림
- **원리**: 6–8각 둥근 다각형 구멍을 회전(30°) + 확대.
- **웹**: SVG `<mask>`의 다각형 `transform`, 또는 같은 꼭짓점 수의 `clip-path: polygon()` 보간.
- **Compose**: graphics-shapes `RoundedPolygon(8)` → `RoundedPolygonShape` 클립 + 행렬 회전 · 크기.
- **토큰**: `mech.shutter` 300.
- **비용**: A–B.
- **동작 줄이기**: 투명도 150.

### E10. 증기 · 연기
- **원리**: curl(또는 바이탄젠트) 잡음 속도장 입자. 조용한 버전은 흐린 스프라이트 2–3겹.
- **웹**: Canvas 입자, 또는 정적 feTurbulence 한 장을 천천히 이동(**baseFrequency 애니메이트 금지**).
- **Compose**: 스프라이트 `graphicsLayer` 이동 · 투명도. 입자 AGSL은 바이탄젠트 잡음(MIT) 원리.
- **토큰**: 1.5–3초 느린 상승(장식) — 기존 사다리 밖이므로 **장식 전용**.
- **비용**: 스프라이트 A, 입자 C–D.
- **동작 줄이기**: 정지.

### E11. 필름 게이트 흔들림 + 그레인 (깜빡임 대체)
- **원리**: 밝기는 고정. 위치만 ±0.5–1dp 계단 지터(12–16Hz) + 고정 그레인 + 비네트.
- **웹**: `steps()` keyframes로 `translate`, 그레인은 정적 feTurbulence.
- **Compose**: `graphicsLayer.translationX/Y` 계단값, 그레인은 `drawWithCache` 비트맵.
- **토큰**: 장식(회상 · 기록 보기 화면 한정).
- **비용**: A.
- **동작 줄이기**: 지터 끔, 그레인만.

### E12. 덩굴 stroke-draw
- **원리**: 대시 오프셋 1→0.
- **웹**: SVG `pathLength="1"`.
- **Compose**: `PathMeasure.getSegment` 또는 대시 `PathEffect`. 짧은 경로, 한 번만.
- **토큰**: `paper.draw`.
- **비용**: B.
- **동작 줄이기**: 완성 상태.

### E13. 꽃 문양 피기
- **원리**: 원 → 별(n=5–8, 둥근 꼭짓점) 형태 보간 + 회전 15°.
- **웹**: SVG 경로 보간(같은 점 수) 또는 `clip-path`.
- **Compose**: `Morph(circle, RoundedPolygon.star(n, rounding))`.
- **토큰**: `liquid.merge` 또는 300 표준.
- **비용**: B.
- **동작 줄이기**: 투명도.

### E14. 무대 막 (장 열기 · 닫기)
- **원리**: 두 판이 가운데서 갈라짐. 위쪽 장식띠(valance)는 고정.
- **웹**: 두 `div` `translateX`, 필요하면 같은 문서 View Transitions(세부 문법은 [자체 정리]).
- **Compose**: 두 `Box` `graphicsLayer.translationX`. 주름 음영은 선택(작은 AGSL).
- **토큰**: `stage.curtain.open/close`.
- **비용**: A(음영 넣으면 C).
- **동작 줄이기**: 교차 페이드.

### E15. 카드 뒤집기 · 노트 펼치기 (S6)
- **원리**: `rotationY` 0→180°(90°에서 내용 교체), 노트는 `transformOrigin(0, .5)`.
- **웹**: `perspective` · `backface-visibility`.
- **Compose**: `graphicsLayer { rotationY; cameraDistance = 12f * density }` (값은 추정).
- **토큰**: `paper.flip`.
- **비용**: A.
- **동작 줄이기**: 교차 페이드.

### E16. 잉크 번짐 전환 — E1의 조용한 형태
- **원리**: 잡음 문턱이 자라는 먹 면.
- **웹**: feTurbulence + feDisplacementMap 마스크(Codrops 원리), 또는 스프라이트 `steps()`(CodyHouse 원리, 라이선스 미확인 → 직접 만든 스프라이트만).
- **Compose**: AGSL fbm 문턱.
- **토큰**: `liquid.spread` / `paper.develop`.
- **비용**: C–D.
- **동작 줄이기**: 교차 페이드.

### E17. 사진 현상
- **원리**: 어두운 계조부터 픽셀별 등장(단조).
- **웹**: WebGL, 또는 `filter: contrast() brightness()` 조합 근사.
- **Compose**: AGSL `smoothstep(t − w, t, 1 − luma)` + `uniform shader image`.
- **토큰**: `paper.develop` 900.
- **비용**: C(이미지 크기).
- **동작 줄이기**: 투명도 300.

### E18. 부채꼴 펼침 요약 (S4)
- **원리**: 겹친 카드 → 회전각 −20°…+20°로 펼침, 순차 지연.
- **웹**: CSS 변수 `--i`로 각도 · 지연.
- **Compose**: 항목별 `animateFloatAsState` + `graphicsLayer.rotationZ` · `transformOrigin(0.5, 1.2)`.
- **토큰**: `stage.stagger` + `liquid.merge`.
- **비용**: A.
- **동작 줄이기**: 간격 0, 투명도.

### E19. 공유 요소 · 컨테이너 변환 (문서 카드 → 문서)
- **원리**: 같은 내용이면 `sharedElement`, 모양이 다르면 `sharedBounds`.
- **웹**: View Transitions `view-transition-name`([자체 정리] — 받아 본 Chrome 개요에는 이 속성 설명이 없었음).
- **Compose**: `SharedTransitionLayout` (클립 모양 보간 없음 → `sharedBounds` + `animateEnterExit`).
- **토큰**: 기존 컨테이너 변환 500/400ms(기존 6.3절, MDC) 또는 450 표준.
- **비용**: A–B.
- **동작 줄이기**: 교차 페이드.

---

## 8. 시안 A 「조용한 잉크」와의 충돌 표시

| 효과 | 충돌 | 조용한 변형 |
| --- | --- | --- |
| E1 은이 덮는 전환 | 넓은 은빛 면 **(규칙 예외)** | E16 먹 번짐, 경계 띠만 얇은 은선 |
| 매트캡 · 환경 반사 크롬(2.2) | 광택 **(규칙 예외)** | E3 등고선 · 한 줄 하이라이트 |
| 상시 반짝임 · 발광(실버 팰리스 단서 하이라이트) | 상시 발광 금지(기존 7.4) | 드러날 때 한 번 선이 그려짐(E12) |
| `liquid.wobble`, `mech.gauge.worn` | 장난감 느낌 위험(오버슈트 20–37%) | 진폭을 작게, 한 화면 하나 |
| E10 입자 연기 | 상시 움직임 · 배터리 | 정지 그림 또는 스프라이트 2겹 |

판단은 하지 않는다. 시안에서 쌍으로 보여 주고 사용자가 고른다(AGENTS.md 2-8).

---

## 9. 찾지 못한 것 · 남은 일

**검색 예산 소진으로 못 한 것**:
- 리버스:1999 · 바이오쇼크 인피니트 UI 모션(요청 참고작).
- 압력계 바늘 UI 사례.
- 페로플루이드 · T-1000 기법 해설(fxguide, Cinefex 등).
- Houdini FLIP 액체 금속 광고 모션.
- bilibili PV 설명 · 레딧 반응.
- 금고 다이얼 · 레코드 · 커튼 · 사진 현상 앱 사례.
- MDN `@property` · `pathLength` · `prefers-reduced-motion` 문서.
- Codrops 「Creative WebGL Image Transitions」 라이선스.
- Material 모션 지침 본문(JS 페이지).

**확인이 필요한 것**:
1. 폴드8에서 「애니메이션 삭제」를 켰을 때 Compose 애니메이션 종류별 동작(5.4).
2. E1 · E4 · E16의 실측 프레임 시간(밀도 0.5 / 0.67 px/dp).
3. 실버 팰리스 트레일러를 직접 보고 탈색 · 정지 · 박자 컷 여부를 확인. 이번에는 브라우저 사용 금지 조건이라 못 함.
4. Apple 스프링 감쇠 공식 원문(받아 온 요약이 깨짐).
5. `Spring.StiffnessHigh` 값(참조 페이지에 숫자가 안 보임).

**개선 아이디어 후보(범위 밖, `notes/improvement-notes.md` 감)**: Lottie JSON을 테마 플러그인 데이터로 받는 안.

---

## 10. 출처 표

| 출처 | URL | 상태 | 라이선스 | 본 것 |
| --- | --- | --- | --- | --- |
| RPG Site 게임스컴 2026 트레일러 | https://www.rpgsite.net/news/21206-silver-palace-gamescom-2026-trailer-showcases-house-greed-multiplayer-mode-confirms-ps5-release | 열람 | 기사 | S1–S3 |
| Gamespace ONL 트레일러 | https://gamespace.com/all-articles/news/silver-palace-new-trailer-debuted-at-opening-night-live/ | 열람 | 기사 | S3 |
| allthings.how 뽑기 방법 | https://allthings.how/silver-palace-how-to-pull-on-revelation-banners-and-check-your-pity/ | 열람 | 기사 · 이미지 Elementa | S4 |
| Inven Global PV · 테스트 분석 | https://www.invenglobal.com/articles/23395/silver-palace-a-mystery-drama-packed-with-substance | 열람 | 기사 | S5 |
| 17173 체험 서버 리뷰 | https://news.17173.com/content/12142026/132126215.shtml | 열람 | 기사 | S6 |
| Gematsu 1.0 트레일러 | https://www.gematsu.com/2026/12/silver-palace-version-1-0-burned-to-cinders-launch-trailer-details | 막힘(403) | 기사 | 제목만 |
| Inven Global TGA 트레일러 | https://www.invenglobal.com/articles/29871/silver-palace-passes-35m-pre-registrations-and-shows-new-trailer-at-the-game-awards | 열람 | 기사 | 연출 묘사 없음 |
| ifeng 1.0 PV | https://tech.ifeng.com/c/8ydYy4SCzgT | 열람 | 기사 | 연출 묘사 없음 |
| Wikipedia 「Terminator 2」 | https://en.wikipedia.org/wiki/Terminator_2:_Judgment_Day | 열람(앞 100k자) | CC BY-SA | CG 컷 수 · 제작 |
| Wikipedia 「Ferrofluid」 | https://en.wikipedia.org/wiki/Ferrofluid | 열람 | CC BY-SA | 로젠스바이크 불안정 |
| Wikipedia 「Escapement」 | https://en.wikipedia.org/wiki/Escapement | 열람(앞 100k자) | CC BY-SA | 되튐 · 데드비트 · 박 수 |
| Wikipedia 「Galvanometer」 | https://en.wikipedia.org/wiki/Galvanometer | 열람 | CC BY-SA | 바늘 감쇠 |
| IQ 「distance」 | https://iquilezles.org/articles/distance/ | 열람 | 페이지 표기 없음(목록 페이지는 코드 조각 MIT) | 등고선 거리 추정 |
| Codrops feTurbulence | https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/ | 열람 | 데모 MIT · 글 재게시 금지 | 매개변수 · 비용 경고 |
| Codrops 라이선스 | https://tympanus.net/codrops/licensing/ | 열람 | — | 데모 MIT(항목별 예외), 글 발췌만 |
| codrops/LiquidDistortion | https://github.com/codrops/LiquidDistortion/ | 열람 | **README 자체 조건**(그대로 재배포 · 판매 금지) → 원리만 | PixiJS 변위 슬라이드 |
| Codrops 이미지 왜곡 · WebGL 전환 | https://tympanus.net/codrops/2019/03/12/image-distortion-effects-with-svg-filters · https://tympanus.net/codrops/2019/11/05/creative-webgl-image-transitions/ | 검색 요약만 | 미확인 | 왜곡 전환 목록 |
| CodyHouse Ink transition | https://codyhouse.co/gem/ink-transition-effect | 열람 | **미확인** → 원리만 | 25프레임 스프라이트 · `steps(24)` · 0.8s |
| Codrops CSS 마스크 전환(2016) | https://tympanus.net/codrops/2016/09/29/transition-effect-with-css-masks/ | 검색 요약만 | 미확인(같은 시기 LiquidDistortion은 제한 조건) | 스프라이트 마스크 |
| curtains.js | https://github.com/martinlaxenaire/curtainsjs | 열람 | MIT | DOM → WebGL 평면 |
| bitangent noise | https://github.com/atyuwen/bitangent_noise | 열람 | MIT | 발산 없는 잡음, GLSL |
| Curl-noise(Bridson 외 2007) | https://history.siggraph.org/?p=115355 | 검색 요약만 | 논문 | curl 원리 |
| The Book of Shaders | https://thebookofshaders.com/ | 열람 | **All rights reserved** → 원리만 | 잡음 11장 · fbm 13장 |
| Chrome `linear()` | https://developer.chrome.com/docs/css-ui/css-linear-easing-function | 열람 | CC BY 4.0 · 코드 Apache-2.0(Google 개발자 문서 기본 조건, 이번 페이지에서 표기 미확인) | 문법 · 지원 · 생성기 |
| Chrome View Transitions 개요 | https://developer.chrome.com/docs/web-platform/view-transitions | 열람 | 위와 같음 | 같은 문서 지원 버전 |
| Chrome 문서 간 View Transitions | https://developer.chrome.com/docs/web-platform/view-transitions/cross-document | 검색 요약만 | 위와 같음 | Chrome 126 · Safari 18.2 |
| W3C WCAG 2.3.1 이해 문서 | https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html | 열람 | W3C 문서 | 깜빡임 정의 |
| Apple WWDC23 「Animate with springs」 | https://developer.apple.com/videos/play/wwdc2023/10158/ | 열람(공식 일부 깨짐) | 영상 · 글 | 길이 · 되튐 표기 |
| Compose 애니메이션 맞춤 | https://developer.android.com/develop/ui/compose/animation/customize | 열람 | CC BY 4.0 · 코드 Apache-2.0(Google 개발자 문서 기본 조건, 미확인) | spring · tween · keyframes · PathEasing |
| Compose `Spring` 참조 | https://developer.android.com/reference/kotlin/androidx/compose/animation/core/Spring | 열람 | 위와 같음 | 상수 값 |
| androidx `StandardMotionTokens.kt` | https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/StandardMotionTokens.kt | 열람 | Apache-2.0 | 표준 스프링 토큰 |
| androidx `ExpressiveMotionTokens.kt` | https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ExpressiveMotionTokens.kt | 열람 | Apache-2.0 | 표현 스프링 토큰 |
| Compose 공유 요소 | https://developer.android.com/develop/ui/compose/animation/shared-elements | 열람 | CC BY 4.0 | 범위 · 순서 · 제한 |
| Compose 그래픽 모디파이어 | https://developer.android.com/develop/ui/compose/graphics/draw/modifiers | 열람 | 위와 같음 | graphicsLayer · 합성 전략 |
| Compose 도형(graphics-shapes) | https://developer.android.com/develop/ui/compose/graphics/draw/shapes | 열람 | 위와 같음 | RoundedPolygon · Morph |
| AGSL 사용 | https://developer.android.com/develop/ui/views/graphics/agsl/using-agsl | 열람 | 위와 같음 | ShaderBrush · RenderEffect |
| `RuntimeShader` 참조 | https://developer.android.com/reference/android/graphics/RuntimeShader | 열람 | 위와 같음 | API 33, 유니폼 · 색 공간 |
| `MotionDurationScale` 참조 | https://developer.android.com/reference/kotlin/androidx/compose/ui/MotionDurationScale | 열람 | 위와 같음 | 배율 의미 |
| Kotlin Slack · dev.to 동작 줄이기 | https://slack-chats.kotlinlang.org/t/34023010/hi-when-the-system-reduce-motion-accessibility-setting-is-en · https://dev.to/eevajonnapanula/android-animations-and-reduced-motion-2em2 | 검색 요약만 | — | 엇갈린 보고 |
| Android 렌더링 성능 | https://developer.android.com/topic/performance/vitals/render | 열람 | CC BY 4.0 | 8ms 예산 · 큰 경로 · clipPath |
| rive-android | https://github.com/rive-app/rive-android | 열람 | MIT | SDK 21 · ABI |
| Wikimedia T433250 | https://phabricator.wikimedia.org/T433250 | 열람 | — | Rive 크기 비용 · 권고 |
| LottieFiles 라이선스 | https://lottiefiles.com/page/license | 열람 | Lottie Simple License | 사용 조건 |
| CSS 시계 · steps() | https://cssanimation.rocks/clocks/ · https://lists.w3.org/Archives/Public/public-css-archive/2025Jun/0252.html | 검색 요약만 | — | 초침 계단 |
| 조리개 CodePen | https://codepen.io/davechiu/pen/gOPPEBe | 검색 요약만 | CodePen 공개 펜 기본 MIT(기존 문서 근거) | 날개 회전 |
