# 《실버 팰리스》 출시판 UI — 화면별 정리 (출시 이후 자료)

- 작성: 2026-12-20 · 앞선 조사 [`silver-palace-ui.md`](silver-palace-ui.md)(출시 전 자료)의 **후속**이다. 거기 있는 내용은 되풀이하지 않고, **2026-12-14 출시 이후** 공략 · 리뷰 · 기사에서 읽은 화면 정보만 모았다.
- 조사 범위: 영문 공략 사이트(allthings.how · nerdschalk · games.gg · gaming.net · pocketgamer · bluestacks · roonby · metacritic), 일본 4Gamer 출시 · 입문 기사, 중국 17173 · 机核 출시 기사, TapTap 국제판. **이번 세션의 웹 검색 한도(전체 공유 200회)가 조사 중간에 바닥나**, YouTube 영상 목록 · bilibili · 한국 커뮤니티(아카라이브 · 디시 · 루리웹) · ArtStation/Behance · Game UI Database는 찾지 못했다(아래 「못 한 것」 절).
- 표기
  - **[열람]** = 페이지를 WebFetch로 직접 읽음(요약 모델을 거친 글이라 세부는 원문과 다를 수 있음)
  - **[검색 요약만]** = 검색 결과 요약만 봄 · **[막힘]** = 403/429/451 등으로 못 엶
  - **신뢰 낮음** = 팬 위키 · SEO 공략 · 출처 불명
  - **〔출시 전〕** = 출시판이 아닐 수 있는 자료(테스트 서버 · CBT · 사전 기사)
  - **〔캡션 기준 · 미열람〕** = 이미지 자체는 **아무도 열어 보지 않았다.** 이미지 줄은 모두 페이지가 붙인 alt 텍스트 · 캡션을 옮긴 것이고 URL도 열어 확인하지 않았다. 사람이 직접 봐야 한다.
- 용어: 게임 안 영문 표기를 그대로 쓰고, 일본어는 4Gamer 표기, 한국어 뜻풀이는 **(비공식)**. 한국어판 공식 UI 문구는 이번에 확인하지 못했다.
- 저작권: 게임 화면 · 로고 · UI · 캐릭터는 © ELEMENTA GAMES. 이 저장소에는 이미지를 넣지 않고 출처 · 캡션 목록만 둔다. 인용은 15단어 미만.
- 개인정보 · 로컬 경로 · 토큰 없음.

---

## 0. 한눈에 — 이번에 새로 알게 된 것

1. **관찰(Inspect) 모드에서 화면이 어두워지고 흐려진다(블러).** 미니맵 · 목표 추적이 사라지고, 가운데 작은 흰 고리 + 점, 길게 누르면 **금색 호(arc)**가 점 둘레를 채운다. 정체가 드러나면 **붉은 번쩍임 + 「WARNING」** 판과 붉은 「Expose」 단추(N9). → 앞선 문서 8절의 「블러를 글 자료로 못 찾음」에 대한 **첫 글 근거**.
2. **출시판 단서판(Evidence Board)의 동작이 구체적으로 확인됐다.** 질문 카드 → 사슬(chain) → 각 자리 옆 「+」 → 오른쪽 **Evidence Repository** 패널이 열림 → 카드를 끌어 「Place the Evidence Here」 자리에 놓음 → 맞으면 자리에 「안착」하고 사슬 끝에 **Hypothesis 카드**가 생김 → 모두 차면 오른쪽에 **「Key Deduction Complete」** 띠. **체크 · 엑스 표시가 없다** — 맞음은 카드가 남는 것과 탐정의 한마디로, 틀림은 **붉은 번쩍임 후 저장소로 되돌아감**으로 알린다(A1, A2, N1, N2, N3, N4).
3. **뽑기(Revelation) 연출 = 은빛 리볼버의 실린더를 위로 쓸어 돌림.** 결과는 카드 한 장씩, 4·5성은 전신 일러스트 + 짧은 장면, 10연차 뒤 요약 화면(A5). 「극장 · 탄환」 은유가 출시판에서 그대로 확인됨(배너 이름 「A New Curtain Rises」 「Beyond the Curtain」, 재화 「Shot」).
4. **메인 메뉴는 「휴대폰형」이 아니라 Esc로 여는 타일 격자**다. 왼쪽 위 내 초상(→ 명함 「S.T.A.T.S Business Card」), 오른쪽 위 톱니(설정), 타일 Store · Revelation · Truthfinder's Warrant · Map · Agenda · Characters · City Affairs · Commissions · Acquaintances · Mail 등(A5, N5, N7, X6). 「휴대폰형 메뉴」는 **근거 없음**.
5. **UI 장식에 대한 첫 출시판 평론(중국 17173, 12-14):** 「복고 양피지 질감 · 짙은 보라 + 도금 · 금속 조각 테두리, 회중시계 · 톱니 · 돋보기 · 밀랍 봉인 소품」. 다만 그 기사의 그림은 **체험 서버** 것이라고 스스로 밝힘 → 앞선 문서의 「거의 흑백 단서판(I2)」 관찰과 **엇갈린다**. 둘 다 남기고 사람이 확인(C1).
6. **사용자 평 — 하지 말 것:** 「UI는 보기 좋지만 메뉴가 너무 복잡하고 로딩 화면이 너무 많다」(Metacritic 사용자 평, X3). 「단서가 큰 눈 아이콘으로 표시돼 수사가 탭 한 번」 「손을 잡고 끌려가는 느낌 · 글이 너무 많다」(TapTap 국제판, X4). 「흰 자막에 외곽선이 약해 밝은 배경에서 묻힘」(roonby, X5).
7. **사고 공간(Mind Palace) 출시판:** 침실의 「유령 같은 사본」 안에서 **시작 수정(start crystal)**을 조사하면 시작, 시간 이름이 붙은 표지(「Twelve Noon」 「After the Crime Occurred」…)를 **시간 순서대로** 조사하는 것이 퍼즐, 각 표지가 과거 장면을 재생(A3). 다른 공략은 「빛나는 흰 사건 파일」에 다가가 들어간다고 씀(N6). 공간 안 단서는 **빛나는 큐브**, 과거 인물은 **창백한 형체**, 출구도 큐브(N19).

---

## 1. 타이틀 · 로그인 · 로딩

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| N10 | nerdschalk 「Download: PC, PS5, Mobile」 — https://nerdschalk.com/silver-palace-pre-download/ | 열람 | PC 런처: 오른쪽 아래 **Start Game** 옆 **Game Settings**, 사이드바에 Player Support. 로그인 수단: Elementa 계정 · Google · PlayStation · Facebook · Apple ID. 서버: Americas · Asia · Europe · HK/MO/TW. PS5는 시작 후 「Link Elementa Account」. **타이틀 · 로딩 화면 생김새 묘사 없음** |
| A7 | allthings.how PC 가이드 — https://allthings.how/silver-palace-pc-guide-system-requirements-and-best-settings/ | 열람 | 런처 Game Settings > Basic Info(용량 40GB · 설치 경로) · More(Quick Fix 파일 복구 · 다운로드 캐시 삭제 · 크래시 로그). 런처 이미지 2장(캡션 기준 · 미열람) |
| N8 | nerdschalk 프롤로그 「The Peak」 — https://nerdschalk.com/peak-walkthrough-prologue-silver-palace/ | 열람 | 시작하면 **「The chosen Detective is…」 화면**에서 쌍둥이 중 여/남 선택 → 이름 입력 → 형제(파트너) 이름. 임무 시작 때 **「Prologue」 + 「The Peak」 제목 카드** |
| A8 | allthings.how 「What the game is about」 — https://allthings.how/silver-palace-story-premise-setting-and-gameplay-what-the-game-is-about/ | 열람 | 쌍둥이 Munin · Hugin 선택 화면 이미지, 초반 **편지(letter)** 이미지(캡션 기준 · 미열람) |
| X3 | Metacritic — https://www.metacritic.com/game/silver-palace/ | 열람 | 사용자 평 「로딩 화면이 너무 많다」. 로딩 화면 생김새는 없음 |
| (앞 문서 I6) | 공식 사이트 | 앞 문서 | 검은 화면 + 작은 은청색 말 로고 + 「NOW LOADING」(웹사이트 로딩, 게임 안 로딩 아님) |

- **찾지 못함:** 게임 안 타이틀 화면 · 로그인 창 · 로딩 화면(그림 · 팁 문구 · 진행 표시)의 생김새. 영상으로 확인해야 한다.

## 2. 메인 로비 — 탐정 사무소 「S.T.A.T.S.」

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| A1 | allthings.how 「Stolen Silver Mystery 단서판」 — https://allthings.how/silver-palace-how-to-solve-the-evidence-board-in-the-stolen-silver-mystery/ | 열람 | 사무소 **위층 동쪽 방, 기둥 옆**에 단서판. 나선 계단 → 위층 회랑 → 문 → 오른쪽. 가까이 가면 「[F] Evidence Board」. 사무소 이미지(캡션 기준 · 미열람) |
| N2 | nerdschalk 「Stolen Silver Mystery Answers」 — https://nerdschalk.com/stolen-silver-mystery-answers-silver-palace/ | 열람 | 목표 문구 「위층 서재로 가서 생각을 정리」. 위층 서재에 **받침대 위 큰 핀보드**(= 단서판 실물 소품) |
| N11 | nerdschalk 「Thought Experiment」 — https://nerdschalk.com/thought-experiment-works-silver-palace/ | 열람 | 사무소 정면 계단 · 정문 · **휘어진 계단** · 두 번째 계단 → 침실 **아치 창가 책상** = 사고 실험(Thought Experiment). 사무소 위치는 Riverside, Morgue Street |
| N12 | nerdschalk 「First Step to Becoming an Acquaintance」 — https://nerdschalk.com/first-step-to-becoming-acquaintance-guide-silver-palace/ | 열람 | **Invite to Visit** = 사무소 **평면도(층 GF …)**가 열리고 「Window」 같은 자리 표지를 골라 방문객을 배치(실험대 → 창가로 옮김). 키 큰 창 옆에서 Talk → 대화 패널(Give Gift · Switch Visitor · Leave). Interact → Emote 패널 → 「Keep Company」(동행 모드) |
| A9 | allthings.how 엔드게임 — https://allthings.how/silver-palace-endgame-what-to-do-after-the-story/ | 열람 | S.T.A.T.S. **대리석 현관 · 파란 꽃 · 거리로 열린 문**(관련 글 표지 캡션). 「평판이 낮아 사고 실험을 열 수 없음」 안내 |
| A10 | allthings.how 「Resurrection Mystery」 — https://allthings.how/silver-palace-the-resurrection-mystery-walkthrough-and-evidence-board-answers/ | 열람 | S.T.A.T.S. 라운지 **파란 소파 위 신문 읽기 프롬프트**, 부엌에서 케이크 굽는 Alf(캡션 기준 · 미열람) |
| N5 | nerdschalk 「How to Increase Reputation」 — https://nerdschalk.com/increase-reputation-silver-palace/ | 열람 | 평판 Lv.26 뒤 의뢰 목록에 「Return to the Detective's Office」 |

- 사무소는 **메뉴 화면이 아니라 걸어 다니는 3D 공간**이고, 단서판 · 사고 실험 · 손님 초대가 **방마다 물건으로** 붙어 있다. 단서판은 나중에 메인 메뉴에서도 바로 열 수 있다(A1, N2).

## 3. 메인 메뉴 (Esc 메뉴) — 「휴대폰형」 근거 없음

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| A5 | allthings.how 「How to Pull on Revelation Banners」 — https://allthings.how/silver-palace-how-to-pull-on-revelation-banners-and-check-your-pity/ | 열람 | Esc 메뉴에 **Revelation 타일이 Store와 Truthfinder's Warrant 사이**. Alt를 누르면 커서가 나오고 **오른쪽 위 메뉴 막대**의 Revelation 아이콘(필드 HUD 위 바로 가기). 단축키 F3 |
| N7 | nerdschalk 「Change Your Name」 — https://nerdschalk.com/change-your-name-silver-palace/ | 열람 | Menu **왼쪽 위 내 초상** → **「S.T.A.T.S Business Card」**(명함) → 이름 옆 「…」 → Edit Name / Edit Sibling's Name. 이름 14자, 72시간에 한 번 |
| N13 | nerdschalk 「Code Redeem」 — https://nerdschalk.com/silver-palace-code-redeem/ | 열람 | Menu **오른쪽 위 톱니** → 설정 Account 탭 → Redemption Code 「Go」 |
| X6 | silverpalacemeta.com 「translated texts」 — https://www.silverpalacemeta.com/lore/silver-palace-translated-texts | **검색 요약만**(403) · 신뢰 낮음 | 메인 메뉴 = **기능 단추 격자**(Store · Revelation · Map · Crisis Level …), Revelation과 Map 사이 단추 하나는 글자가 너무 작다는 언급 |
| N5 | (위) | 열람 | 메인 메뉴의 **평판 숫자**를 누르면 **Vestigia**(평판 레벨 보상 화면). 평판 옆 Crisis Level 표시, 흰 EXP풍 아이콘 |
| A11 | allthings.how 「Recreational Pursuits」 — https://allthings.how/silver-palace-recreational-pursuits-all-4-activities/ | 열람 | Esc → **City Affairs**(Property · Recreational Pursuits · Curio Exchange), 오른쪽 위 Free Time 300/300 + 「+」 |
| J1 | 4Gamer 「序盤ガイド」(2026-12-18) — https://www.4gamer.net/games/908/G090896/20261218025/ | 열람 | 일본어 메뉴 이름: **街の動向**(City Affairs) · **撃幕**(뽑기) · **捜査ボード** · **注視モード** · **フェーズ計画** · **名声ランク** · 메일(1절 「帰還」 뒤 열림) · 데일리(3절 뒤) |

- 확인된 메뉴 항목(영문, 출처 섞임): Store · Revelation · Truthfinder's Warrant · Map · Agenda(Phase Plan 포함) · Characters · Partners · Acquaintances · Commissions · City Affairs · City Events · Mail · Achievements · Evidence Board · Crisis Level · Settings(톱니) · 명함(초상).
- **「휴대폰형 메뉴」는 출시판 자료에서 근거를 찾지 못했다.** 게임 속 「전화」는 소품(호텔 무작위 이벤트의 탁자 위 전화기, 붉은 전화 부스)으로만 나온다(N14, N6).
- 하지 말 것: 「메뉴가 너무 복잡」(X3).

## 4. 필드 HUD

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| A12 | allthings.how 「Lock the Minimap」 — https://allthings.how/how-to-lock-the-minimap-in-silver-palace/ | 열람 | **둥근 미니맵 왼쪽 위**, 바로 아래 **퀘스트 추적**. 기본은 캐릭터 방향으로 회전, 설정 Other 탭 「Lock Minimap」 → Lock Orientation(재시작 불필요) |
| N9 | nerdschalk 「Expose the Werewolf」 — https://nerdschalk.com/expose-werewolf-hidden-amongst-crowd-silver-palace/ | 열람 | 숨은 적 방향으로 **미니맵 테두리에 붉은 점**, 가까이 가면 점이 사라지고 **테두리 전체가 붉게 번쩍이며 맥박을 바깥으로** 내보냄. 「Danger Radar」 도해 |
| N6 | nerdschalk 「Burned to Cinders Case File」 — https://nerdschalk.com/burned-to-cinders-walkthrough-case-file-silver-palace/ | 열람 | 왼쪽 위 추적은 **목표 한 줄씩**, 끝나면 **회색 + 금빛 번쩍임 + 체크**. 일부 목표에 「(0/3)」 카운터 |
| N8 | (위 프롤로그) | 열람 | 목표 문구가 화면 위쪽. 보스 체력 막대(가는 노란 채움 → 큰 타격 때 붉게 + 붉은 표시). 게이지: Activation Energy · Reactor Energy · Stamina. 처형 가능한 적에 붉은 표시. 고리형 타이밍 프롬프트 1.5–3초 |
| X7 | BlueStacks 전투 가이드 — https://www.bluestacks.com/blog/game-guides/silverpalace/srp-combat-guide-en.html | 열람 · **〔출시 전〕**(그림 2026-09-28) | **자원 막대 아래 가운데**(기본 · 강공격으로 채우고 스킬이 씀). **Reactor Energy는 로마 숫자 I · II · III**로 최대 3칸. 적 체력 바로 아래 **기절(Stun) 게이지**. 공격 예고 **색 원**: 노랑 = 패리, 빨강 = 회피, 파랑 = 끊기 |
| X8 | thegameswiki 「Silverdrip system」 — https://thegameswiki.com/silver-palace/wiki/silverdrip-system | **검색 요약만**(429) · **신뢰 낮음** | 리액터 = **원형 게이지**, 실버드립 = **체력 막대와 스킬 막대 사이의 삼각형 칸**, 칸 하나 = 1스택(교대 때 기습 스킬) |
| N15 | nerdschalk 「Bounty Writs」 — https://nerdschalk.com/bounty-writs-they-work-silver-palace/ | 열람 | 맞힌 수치에 「BLOCK」 「0」 표시, 왼쪽 위 「Defeat all enemies 0/1」 |
| N16 | nerdschalk 「Informant」 — https://nerdschalk.com/informant-walkthrough-silver-palace/ | 열람 | 전투 추적에 **원형 레이더(적 점)**, 「Defeat all enemies 0/20」. 피아노 · 춤 장면의 고리 프롬프트 약 1초 |
| N17 | nerdschalk 「Constabulary」 — https://nerdschalk.com/burned-to-cinders-constabulary-walkthrough-silver-palace/ | 열람 | 보스 막대 「Rex \| Superintendent」(이름 \| 직함), 막을 수 없는 공격 = 붉은 번쩍임 + Dodge 프롬프트. 잠입: 경비 감지 구역, 가까울수록 빨리 차는 **Alert 게이지**, 「Stealth Mode」 띠 |
| N4 | nerdschalk 「Safe Codes, Reputation…」 — https://nerdschalk.com/silver-palace-safe-codes-reputation-evidence-board-and-puzzles/ | 열람 | 보스전: 공유 체력 막대 · **금색 게이지** · 붉은/금색 번쩍임 프롬프트 |
| J2 | Automaton(2026-01-21) — https://automaton-media.com/articles/reportjp/shiro-20260121-409565/ | 열람 · **〔출시 전〕** | 패리 타이밍에 **노란 원 효과** |

- 서로 다름: 패리 신호를 「노랑」(X7, J2)과 「금색」(N4)으로 다르게 씀 — 같은 것일 가능성. 리액터를 「로마 숫자 칸」(X7)과 「원형 게이지」(X8)로 다르게 씀 → 영상 확인.

## 5. 대화 · 선택지 · 대화 기록

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| N8 | (프롤로그) | 열람 | 선택지 목록, **오른쪽 위 재생 · 건너뛰기**. 이야기 장면 중 여는 **「Interaction Log」**(지난 대사 + 내가 고른 답) |
| A10 | (Resurrection) | 열람 | 신문을 두고 **선택 휠(wheel)**(「Sounds exciting」 / 「What a bore」). 주제 메뉴에 「(Investigate to unlock)」 꼬리표 |
| N16 / N18 | nerdschalk Informant · Trust — https://nerdschalk.com/trust-walkthrough-silver-palace/ | 열람 | 질문 4개 메뉴, 쓴 주제는 **회색**으로 돌아옴. 특정 선택지에 **다른 말풍선 아이콘** |
| A13 | allthings.how 「Act II Crime」 — https://allthings.how/silver-palace-act-ii-crime-walkthrough-high-heeled-shoe-and-office-riddle-answer/ | 열람 | 사무소 수수께끼: 대답 선택지 3개, **틀린 답은 거절되고 회색** |
| X5 | roonby 리뷰(2026-12-16) — https://roonby.com/2026/12/16/is-silver-palace-worth-playing-review-pros-cons-and-first-impressions/ | 열람 | **흰 자막 외곽선이 약해 밝은 배경에서 읽기 어렵다** |
| X4 | TapTap 국제판 — https://www.taptap.io/app/33837861 | 열람 | 「글이 지나치게 많다」 |

## 6. 관찰(Inspect · 注視モード) 모드

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| N9 | (늑대인간 폭로) | 열람 | **켜면 화면이 어두워지고 흐려짐(블러), 미니맵 · 목표 사라짐.** 가운데 **작은 흰 고리 + 점**, 진행되면 더 큰 흰 고리들. 누르고 있으면 **점 둘레에 금색 호가 참**. 판정 패널은 **붉은 번쩍임 + 「WARNING」**, 아래 **붉은 Expose 단추**와 Cancel. 패널에 관찰 문장 다섯(「Coarse hair」 등 짧은 특징) |
| N6 | (Case File) | 열람 | 현장 조사: 이름 없는 **눈(eye) 표지**에 **가운데 고리를 겹쳐** 맞춤. 화면 단추 Move Camera · Zoom · Collect Evidence · End Inspection. 「Press to collect evidence」 패널 0/3 → 「All evidence gathered.」. **「Unknown Info」 항목이 증거를 모을수록 채워짐** |
| A13 | (Act II) | 열람 | 눈 표지는 3–5m 안에서만, **우클릭 약 1.5초 길게** 눌러야 조사(짧게 누르면 안 됨). 신발: 「You've collected all the evidence concerning this target.」 → **Record Evidence** |
| A10 | (Resurrection) | 열람 | **흰 눈 아이콘**, 2–3m. 고정 카메라 지점 |
| N18 | (Trust) | 열람 | 클로즈업 + 0/1 + 「Unknown Info」 + **붉은 화살표** 안내 + 눈 아이콘 + Record Evidence / End Inspection |
| N8 | (프롤로그) | 열람 | 샹들리에 조사 때 **Revealer Light가 금빛 중심을 쓸고 지나가며 붉게 빛나는 문양**이 드러남 |
| X4 | TapTap 국제판 | 열람 | 비판: 단서가 **「거대한 눈 아이콘」**으로 표시돼 수사가 탭 한 번 |

## 7. 단서판(Evidence Board) · 증거 저장소(Evidence Repository)

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| A1 | (Stolen Silver, allthings) | 열람 | 처음 열면 **6쪽 튜토리얼**. 질문 「How were the silver coins stolen?」에서 **질문 카드 셋으로 가지**, 카드와 빈 자리 사이에 「+」. 「+」 → **오른쪽에 저장소**, 자리 글자가 「Place the Evidence Here」로. 맞으면 고정, 틀리면 저장소로. 카드를 **누르면 상세 보기**(놓기와 구분). **자리마다 한 줄 해설**이 붙음. 다 차면 「Key Deduction Complete」 → 장면 → 「Agenda feature unlocked」. 나중엔 메인 메뉴 → **Case Overview** → Main Cases · Chapter I |
| A2 | allthings.how 「Journalist's Death」 — https://allthings.how/how-to-solve-the-silver-palace-evidence-board-journalist-s-death-case/ | 열람 | **G**로 열기. **오른쪽 위 「Switch Cases」**, 저장소는 오른쪽 아래. 사건 그림 카드 → 「+」 → 빈 자리. 진행 중 **글 노드**(「증거를 더 모아야 한다」)가 생기고 그 뒤에 새 「+」. 나중엔 **세로 한 줄로 빈 자리 다섯**. 끌기는 「누르고 · 들고 · 천천히 놓기」, 빠르게 던지면 실패 |
| A3 | allthings.how 「Resurrection Mystery」 — 위 A10 URL | 열람 | 카드는 **그 자리에 맞을 때만 들림**, 아니면 큰 미리 보기. 다 차면 옆 아이콘 → 「KEY DEDUCTION COMPLETE」. **「Review」는 판을 비움(실수면 Cancel)**. 마지막 「Disclose Deductions」 → 「Confirm」. **「Collected Endings 0/3」** 카운터. 결말 카드 「The Shadow Lurking Behind the Scenes」 |
| N1 | nerdschalk 「Theft at the Royal Bank」 — https://nerdschalk.com/theft-at-royal-bank-evidence-board-answers-silver-palace/ | 열람 | 「+」 → **물음표 빈 자리 셋(위 · 가운데 · 아래)** → 다 차면 기둥이 이어지고 **오른쪽에 Hypothesis 카드**. 근처 **「Main Stage」 패널**에 사건 이름. 저장소 머리말 「Place the Evidence into the Evidence Slot.」, 카드를 고르면 **왼쪽에 설명**, 기둥이 완성되면 **저장소가 저절로 닫힘**. **체크 · 엑스 없음, 틀리면 붉은 번쩍임 후 되돌아감**. 「Confirm and Continue」, **오른쪽 위 Close**. 카드 하나는 **밀랍 봉인 편지** |
| N3 | nerdschalk 「Journalist's Death」 — https://nerdschalk.com/case-of-journalists-death-answers-silver-palace/ | 열람 | 사건이 **왼쪽 위 「Main Cases」** 아래. 카드는 **아래에서 위로 쌓임**. 실험실 추론: 자리 셋을 채우면 저장소가 닫히고 **판이 어두워지며 삽화 결과**가 나옴 → 결과 글 아래 「Confirm and Continue」 |
| N2 | (Stolen Silver, nerdschalk) | 열람 | Case Overview 위쪽에 「Evidence Board」 「Main Cases」 표지, 가운데 사건 카드에 **「New」** 표시. 카드 → 자리로 **화살표**(튜토리얼). 「Final Hypothesis」 |
| X1 | PocketGamer 입문 — https://www.pocketgamer.com/silver-palace/beginners-guide/ | 열람 | 「빈칸 채우기 퍼즐」, 새 가설이 열림. 이 기사만 「Deduction Board」라고 씀 — 게임 안 표기는 모든 출시판 공략에서 **「Evidence Board」**(앞 문서의 용어 주의 유지) |
| C1 | 17173 출시 기사(2026-12-14) — https://news.17173.com/content/12142026/132126215.shtml | 열람 · **〔출시 전 그림〕**(기사가 체험 서버 그림이라고 밝힘) | UI 전체를 「조사 노트를 넘기는 느낌」으로 평. 단서판 자체 묘사는 없음 |

- **엇갈림(사람 확인 필요):**
  - 틀린 카드: 「붉은 번쩍임 후 되돌아감」(N1) / 「들리지 않고 큰 미리 보기」(A3) / 「저장소로 돌아감」(A1). 상황마다 다를 수 있음.
  - 판의 생김새: 앞 문서 I2(프리뷰 방송 캡처)는 **거의 흑백 칠판**, C1은 UI 전체를 **양피지 · 짙은 보라 · 도금**으로 설명. 단서판 화면만 무채색일 가능성이 있다. 출시판 캡처(아래 이미지 목록 IMG-1~4)로 확인.
  - 연결선: 앞 문서 I2는 「양 끝 원이 달린 가는 직선」. 이번 자료는 「기둥이 이어진다(link)」로만 씀.

## 8. 사고 공간(Mind Palace) · 재현

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| A3 | (Resurrection) | 열람 | 침실의 **「유령 같은 사본(ghostly copy)」**. **시작 수정**에 「F Investigate」 → 걸으며 장면 재생. 제목 「Uncover the truth in chronological order」. **시간 이름 표지**(「Twelve Noon」 「After the Crime Occurred」 「Three O'Clock in the Afternoon」)를 **순서대로** 조사하는 것이 퍼즐, 각 표지가 과거 한 장면을 재생. 두 번째는 묘지 — 「…Attack」 꼬리표가 붙은 **유령 인물**들 |
| N6 | (Case File) | 열람 | **빛나는 흰 사건 파일**에 다가가 Investigate → 공장 폐허 재구성. 「Recall the details of the case file」 프롬프트 |
| N19 | nerdschalk 「All Becomes Clear」 — https://nerdschalk.com/all-becomes-clear-walkthrough-silver-palace/ | 열람(본문 + 캡션 목록) | 사고 공간에서 신발 · 방염제 · 포도주병 · 실버리움 잔여물 · 환영 · 소지품 · **잔상(afterimage)**을 차례로 조사. 캡션: 단서마다 **「빛나는 큐브(glowing cube)」**, **「창백한 두 인물(pale figures)」 위의 표지**, **나가는 곳에도 빛나는 큐브**. 실험실 탁자 「Use」 → 단서판의 **법의학 카드(forensic cards)** |
| N3 | (Journalist) | 열람 | 「Reconstruct the scene with Cognito」 단계에서 실험실 탁자의 「Start Deduction」 |
| N16 | (Informant) | 열람 | 목표 문구 「Organise your thoughts」(생각 정리) |
| J3 | 4Gamer 체험회(2026-12-12) — https://www.4gamer.net/games/908/G090896/20261202056/ | 열람 | 마인드 팰리스 = **정보 정리용**, 추리를 대신하지 않음. 분기점으로 돌아가 다시 하기 가능 |

- **찾지 못함:** 사고 공간의 색 · 빛 · 전환 효과의 글 묘사(「탈색된 라일락 흰빛」은 앞 문서 I3의 출시 전 캡처뿐).

## 9. 캐릭터 목록 · 상세 · 레벨업 · 모티브(Motive) 카드

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| A14 | allthings.how 「Detective build」 — https://allthings.how/silver-palace-detective-build-best-motive-and-team-for-munin-and-hugin-mc/ | 열람 | Esc > Characters. **왼쪽 세로 탭 넷**: Psyche · Character Methods · Character Motive · Character Identity. 오른쪽 아래 Custom Training. Identity = 레벨 · 별 · 정체성(Hero) · 역할(Skill Striker) · 능력치, 「…」로 전체 능력치. **Methods = 스킬 다섯이 바퀴(wheel)**로(1/10 같은 레벨/상한). Motive 탭 = 장착 카드 + Switch · Amplify. Psyche = 노드 I–VI. Training = 「Materials Still Needed」 세 줄 + 「Set as training target」 |
| N20 | nerdschalk 「Lorin」 — https://nerdschalk.com/lorin-skills-psyche-get-him-silver-palace/ | 열람 | Partners → 빈 자리 → **Character List(초상 세로 열)** → 오른쪽 미리 보기 → 확인. Psyche = **가지(branch)형 노드** I–VI. 획득 **「New」 카드에 별 · 정체성(Guardian)**. 교대 때 전투 초상 |
| N6 | (Case File) | 열람 | **Switch Motive** 화면: 모티브 카드 + Use · 「In Use」. 강화 화면 탭 Amplify · Attune |
| N4 | (Safe codes 허브) | 열람 | Identity 화면에 **Acquaintances** 단추(신뢰 · 선물), Potential Break 진입. 아이템 상세에 **「Source」(획득처)** |
| X9 | games.gg 뽑기 — https://games.gg/silver-palace/guides/silver-palace-gacha-system/ | 열람 | 모티브 정체성 6종: Hero · Guardian · Outlaw · Witness · Saviour · Victim. 강화 Resonate(1–5) · Amplify |

- 이름 붙이기 방식이 일관되게 **연극 · 심리 · 추리 어휘**: Psyche(정신) · Methods(수법) · Motive(동기) · Identity(정체) · Potential Break.

## 10. 뽑기(Revelation · 撃幕) — Repertoire · Monologue

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| A5 | (How to Pull) | 열람 | **왼쪽 세로 배너 탭**, 가운데 배너 그림 · 제목 · 보장 문구, **오른쪽 아래 Revelation x1 / x10**, **위 막대**에 Shot 수 · Reactor Crystal · 세 번째 재화(각각 「+」), **왼쪽 아래 (i) View Details · 기록 · Mind Shard Exchange**. 배너: 「Beyond the Curtain」 「The Ant's Revenge」 「Her Heart, the Flames Within」 「A New Curtain Rises」 「Hidden Pages」. **연출: 은빛 리볼버 + 「Swipe up to turn the cylinder」(PC는 Space)** → 결과 카드 한 장씩, 아무 곳이나 눌러 넘김 · 오른쪽 위 건너뛰기, 4·5성은 **전신 일러스트 + 짧은 장면 + 「New」**, 10연차 뒤 **요약 화면**(아래에 Bonus Rewards). 기록 화면 「Revelation Records」(종류 드롭다운, 6개월) |
| A15 | allthings.how 「Which to pull first」 — https://allthings.how/silver-palace-banners-which-to-pull-first-on-all-seven-launch-banners/ | 열람 | 배너마다 남은 시간 · 「Remaining pulls until a 5-star」 카운터 · View Details. 배너 썸네일 5장(캡션 기준 · 미열람) |
| X9 | games.gg | 열람 | Revelations 메뉴 Cinderella 한정 배너, 입문 배너 캐릭터 5명 그림 |
| A8 | (premise) | 열람 | 「Select Revelation」 이미지가 **탐정 사무소**를 배경으로 찍힘(캡션) |

## 11. 지도 · 퀘스트 · 의뢰 분류

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| N21 | nerdschalk 「Cognito Pins」 — https://nerdschalk.com/cognito-pins-locations-of-lost-packages-finance-quarter-silver-palace/ | 열람 | 지도 머리에 **구역 이름 + 「Exploration Progress」 %**, **City Exploration 패널**(Cognito Pin 2/2 · Lost Package 10/10). 아이콘: 날개 탈것 · 해골 · 「?」 · 육각형 · **파란 원 + 흰 성**, 흰 곡선 경로. Cognito Pin = **고리 달린 표지**, 고르면 **장소 카드**(구역 · 거리 · 지역) + Fast Travel. 발견 때 「Cognito Pin Located」 띠. 옥상에서 갈고리 지점은 **보라 표지** |
| N15 | (Bounty) | 열람 | 표지 = **고리 달린 파란 마름모 + 흰 별**. 지도 패널 Fast Travel, 오른쪽 아래 「Pathfinding… 0/2」. **Civic Commissions Board**: 카드마다 **큰 등급 글자(B 등)**, 수락하면 어두운 「???」 카드 + 「Resets in」 타이머. 조사 결과 화면 「Complete」 **도장** |
| N6, N5 | (Case File · Reputation) | 열람 | **Commissions → All Commissions → Major Cases → 사건 → 단계**. 항목마다 Go, Optional 꼬리표 |
| X10 | achievements(아래 N22) | 열람 | 의뢰 분류 이름: Major Cases · Private Requests · Curious Deductions · City Errands · Business Expansion · Anecdote |
| A8 | (premise) | 열람 | 지역 구조: High Peers · Morgue Street(Riverside · Felix · Meadow · Bridgehead) · Four Crowns Street · Dayfair Way |
| X11 | gaming.net 탐험 — https://www.gaming.net/silver-palace-exploration-map-guide/ | 열람 | 지도 화면 생김새 묘사 없음 |

- 장(章) · 단계 카드: 「Act IV, Into Darkness」(N16), 「Prologue / The Peak」(N8). 완료 때 초록 체크 · 「Achievement Unlocked」 띠.

## 12. 인벤토리 · 수집품(신문 · 문서)

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| N17 | (Constabulary) | 열람 | 메모를 Inspect → **「Memo From the Archive Constable」** 문서(뷰어 배치 묘사 없음). 금고 = **다이얼 릴 넷**(Select a Password · Swap) |
| N23 | nerdschalk 「Find the Shop in a Photo」 — https://nerdschalk.com/find-shop-shown-photo-silver-palace/ | 열람 | **사진 모드 과제**: 왼쪽 위 「Check Target」 → 맞추면 「Find Target」 + **번쩍임 + 금색 모서리 틀**, 오른쪽 아래 **둥근 카메라 단추**, 결과 「Target has been photographed」 + Save |
| N18 / N24 | Trust · Toroid Spine — https://nerdschalk.com/toroid-spine-street-recordings-puzzle-solution-silver-palace/ | 열람 | **참고 사진**: 전체 크기로 뜬 뒤 저절로 닫히고 **오른쪽 아래 썸네일(View Details)**로 남음, 사진에 **금색 원 번호 넷**. 물건을 들면 목표 면에 **흰 고리**, 맞으면 **파란 빛기둥** |
| N25 | nerdschalk 「Free Pulls」 — https://nerdschalk.com/free-pulls-get-5-star-character-silver-palace/ | 열람 | 메일 보상 중 **폴더 · 책 아이콘**(Studio 선물), 아이템 상세(Item Details)에서 선택형 보상 목록 |
| N19 | (All Becomes Clear) | 열람 | 보상에 **Book ×5 · Bookmark ×5** — 책 수집 요소가 있음을 시사 |

- **찾지 못함:** 가방(인벤토리) 화면 · 신문 · 수집 문서 열람 화면의 생김새.

## 13. 상점

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| N25 | (Free Pulls) | 열람 | Store → **Mind Shard Exchange**: 탭 셋(Mind Shard · Mind Grain · Reactor Crystal). Shot 카드마다 가격, 「Limited 5/5」, 붉은 Shot 카드 「Sold Out」. 교환 창: 「Exchange amount」 + 수량 선택 + Cancel · Confirm |
| A11 | (Recreational) | 열람 | Curio Exchange Materials 탭(앤티크 코인으로 교환) |
| (참고) | gurugamer 상점 분석 — https://gurugamer.com/mobile-games/silver-palace-pull-economy-rates-pity-duplicates-and-shop-breakdown-27611 | 검색 결과 제목만 | — |

## 14. 설정

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| A7 | (PC 가이드) | 열람 | **위쪽에 탭 아이콘이 한 줄**(Q/E로 넘김). Graphics 탭 맨 위 **「Current device load」 측정기**(예: Smooth), 품질 4단계 프리셋, 표시 · 프레임 · 색(밝기 · 채도 · 대비 · 군중 밀도) · 개별 항목 · Advanced(업스케일러). Controller(스킴 1/2 + 패드 도해) · Keyboard & Mouse · Controls(감도 슬라이더) · Combat(Casual/Classic · 보조 기능 · 화면 흔들림 100) · Language |
| A12 | (Minimap) | 열람 | **Other 탭 = 끝에서 두 번째, 점 세 개 아이콘**, 첫 줄 Lock Minimap |
| N13 | (Code) | 열람 | **Account 탭** — Redemption Code 「Go」 |
| J1 | (4Gamer 입문) | 열람 | **シンプルモード**: 쉬운 조작으로 콤보, 시간이 느려짐, 피해량 감소 |
| C2 | 17173(2026-12-06) — https://news.17173.com/content/12062026/125024416.shtml | 열람 | 모바일 **「한 손 간소화 모드」**(单手简化模式) |

## 15. 알림 · 토스트 · 보상 팝업

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| N5 | (Reputation) | 열람 | **「Reputation Increase」 띠**: 숫자가 **약 1초 동안 올라감**, 레벨이 오르면 **원 안 숫자가 바뀜**. 메뉴에서 받은 것은 필드로 돌아갈 때 **한꺼번에 합쳐** 뜸. 「Quest Start」 「Quest Successful」 띠. 승급 시험 화면(Rewards Earned · Possible Rewards). Phase Plan 카드: Go / Claim, 받으면 **회색 + 체크**, 7/7이면 맨 위 Claim Rewards. Agenda 보상 상자 **붉은 점 → 체크** |
| A10 | (Resurrection) | 열람 | **보상 토스트**(Reactor Crystal x150 · 장비 · Ounce), **「New Story Acquired」 토스트** |
| N6 | (Case File) | 열람 | 튜토리얼 팝업(Eye of Insight 등), 「Cognito Pin Located」, **「Time Flies」**, 「Reputation Increase」 |
| N21 | (Cognito) | 열람 | **「Lost Package x1」 알림이 화면 오른쪽**. 소포 = 빛나는 갈색 꾸러미 + 흰 날개, 잡으면 **금빛 줄기**로 끌려옴 |
| A11 | (Recreational) | 열람 | Free Time 보충 창: 「Recovers in」 · 「Full recovery」 + Time Itinerary |
| N25 | (Free Pulls) | 열람 | 메일: 「Silver Palace Operations Team」, 상대 시간(「29d」), Claim · Claim All. 출석 카드 상태 Claim · Claimed · Sign In · Tomorrow |
| N22 | nerdschalk 업적 — https://nerdschalk.com/achievements-all-253-unlock-conditions-rewards-silver-palace/ | 열람 | 업적 화면: 왼쪽 「Search Achievements」 + 분류, 오른쪽 분류 이름 + % + 목록(배지 · 이름 · 조건 · 금색 크리스털 보상), 맨 오른쪽 진행 → 달성 날짜. 탭 이름이 **극작 용어**: Hero's Journey · World-Building · Flashbacks & Subplots · Dramatic Conflict · Character Arc |
| N11 | (Thought Experiment) | 열람 | 결과 「Challenge Completed」(Leave for Now · Try Again · Continue), 보상 줄마다 Claim → 「Claimed」 |
| N14 | nerdschalk 「Hilbert's Hotel」 — https://nerdschalk.com/hilberts-hotel-unlock-run-works-silver-palace/ | 열람 | 「Select Catalysts」 카드 셋 중 하나, 「Select Privilege Cards」, 「Select Memento」, 체크아웃 요약 |

## 16. 전환 · 로딩 연출

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| N16 | (Informant) | 열람 | **「Target Time」 다이얼**로 시각을 정함(「In 1d at Nighttime」), 그 뒤 **「Time Flies」 화면**이 새 시각을 보여 줌 |
| A9 | (Endgame) | 열람 | 「Time 화면 다이얼이 Daytime」 이미지 캡션 |
| N8 | (프롤로그) | 열람 | 붉은 도관에 다가가면 **화면이 서서히 어두워짐(fade)**, 목표 줄은 묘지까지 사라짐 |
| N3 | (Journalist) | 열람 | 추론 확정 때 **판이 어두워지고 삽화 결과**가 나타남 |
| N11, N14 | (Thought Experiment · Hotel) | 열람 | 회백색 마당의 **빛나는 모래시계(Cognito Hourglass)** → Start Battle → 04:00.00 카운트다운. 끝나면 **빛나는 Cognito Gate**로 나감 |
| X3 | Metacritic | 열람 | 「로딩 화면이 너무 많다」 |

- **찾지 못함:** 장면 전환의 효과음 · 화면 효과(와이프 · 디졸브 등)의 글 묘사. 영상 필요.

## 17. 모바일판 차이

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| C2 | 17173(12-06) | 열람 | 한 손 간소화 모드, 보조 항목 고르기, 클래식 모드 유지 |
| J3 | 4Gamer 체험회 | 열람 | iPhone 13 Pro까지 최적화 |
| A5 | (Pull) | 열람 | 리볼버 실린더 = **위로 쓸기**(PC는 Space) — 모바일 제스처가 기본인 연출 |
| X12 | dtgre · tposegaming(패드 문제) | 검색 요약만 | 모바일 패드 지원 불완전, 리매핑 없음 |
| X13 | 17173 사용자 평 · TapTap(중국) | 검색 요약만 | 게임 속 모델이 일러스트보다 **잿빛**이라는 불만 |

- **찾지 못함:** 모바일 터치 단추 배치 · 화면 비율별 HUD.

## 18. 장식 · 색 · 서체 (출시 이후 글 근거)

| # | 출처 | 상태 | 본 것 |
| --- | --- | --- | --- |
| C1 | 17173(12-14) | 열람 · 〔그림은 체험 서버〕 | 「탐정 + 빅토리아」 두 주제에 맞춘 UI, 흔한 평면 기술풍을 버림. **복고 양피지 질감 · 짙은 보라 + 도금 · 금속 조각 테두리**, 회중시계 · 톱니 · 돋보기 · 밀랍 봉인 |
| J3 | 4Gamer 체험회 | 열람 | 빅토리아 + **아르누보**, 「기름때 없는 **밝고 깨끗한** 환상 도시」가 목표 |
| X2 | gaming.net 표지 캡션 | 열람 | 「빛나는 **파랑과 금** 환상 도시 일러스트」 |
| X3 | Metacritic | 열람 | 「UI는 보기 좋다」, 그래픽 · 아트 디렉션 칭찬 |

- **서체 · 자간 · 대문자 · 아이콘 선 굵기**에 대한 출시판 글 묘사는 찾지 못했다(앞 문서 I5의 넓은 자간 대문자 세리프 「DETECTIVE」만 있음).

---

## 19. 이미지 · 영상 목록 (사람이 직접 볼 것)

모두 **〔캡션 기준 · 미열람〕**, © ELEMENTA GAMES. 공략 사이트 캡처라 워터마크가 있을 수 있다. nerdschalk 줄은 이미지 URL 대신 **페이지 URL + 캡션**으로 적었다(긴 파일명을 옮기다 틀릴 위험).

### 19.1 우선순위 높음 — 글로는 풀리지 않는 시각 질문

| ID | URL | 무엇이 보일 것인가(캡션) | 풀 질문 |
| --- | --- | --- | --- |
| IMG-1 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eb-empty-slots.webp | Stolen Silver 단서판, 빈 자리들 | 출시판 단서판 바탕이 흑백 칠판인가 양피지 · 보라인가 |
| IMG-2 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eb-plus-repository.webp | 「+」 뒤 오른쪽에 열린 Evidence Repository | 저장소 패널 테두리 · 카드 모양 |
| IMG-3 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-board-key-deduction.webp | 「Key Deduction Complete」 띠 | 완료 띠의 장식 · 글꼴 |
| IMG-4 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-board-five-cards.webp | 세로 다섯 카드 기둥 | 카드 간 연결선 모양 |
| IMG-5 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eb-card-detail.webp | 카드 누르면 열리는 상세 보기 | 확대 카드 레이아웃 |
| IMG-6 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-esc-menu-revelation.webp | **Esc 메뉴 타일 격자**(Store · Revelation · Truthfinder's Warrant) | 메인 메뉴 격자 · 타일 장식 |
| IMG-7 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-reveal-cylinder.webp | **은빛 리볼버 + 「Swipe up to turn the cylinder」** | 뽑기 연출 첫 화면 |
| IMG-8 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-standard-banner-buttons.webp | 배너 화면 + x1 / x10 단추 | 단추 모양(알약? 장식 테?) |
| IMG-9 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-x10-summary.webp | 10연차 요약 화면 | 결과 카드 틀 |
| IMG-10 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-premise-mind-palace.webp | 사고 공간 범죄 현장 | 출시판 사고 공간 색조 |
| IMG-11 | https://allthings.how/silver-palace-the-resurrection-mystery-walkthrough-and-evidence-board-answers/ — 파일 `silver-palace-rm-33.webp` · `-rm-34.webp` · `-rm-32.webp` (경로 `static.allthings.how/wp-content/uploads/2026/12/`) | 사고 공간 「Three O'Clock in the Afternoon」, 묘지 사고 공간, 결말 카드 + Disclose Deductions | 시간 표지 · 유령 인물 · 결말 카드 |
| IMG-11b | https://nerdschalk.com/all-becomes-clear-walkthrough-silver-palace/ — 캡션 「The glowing cube for the high-heeled shoe clue」 「The marker above the shorter of the two pale figures」 「The glowing cube at the Mind Palace exit」 「The forensic cards on the Evidence Board」 | 사고 공간 단서 큐브 · 유령 인물 · 출구, 실험실 단서판 | 사고 공간 색조 · 큐브 모양 |
| IMG-12 | https://nerdschalk.com/expose-werewolf-hidden-amongst-crowd-silver-palace/ — 캡션 「The inspection ring」 「The Expose prompt」 「The red point on the minimap rim」 | 관찰 모드 고리 · WARNING 패널 · 미니맵 붉은 점 | **블러 정도**, 금색 호 |
| IMG-13 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-mc-methods-wheel.webp | 캐릭터 Methods **바퀴** | 원형 스킬 배치 |
| IMG-14 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-mc-character-identity.webp | Character Identity 탭(별 · 정체성 · 능력치) | 상세 화면 배치 |
| IMG-15 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-lm-settings-graphics-tab.webp | 설정 Graphics 탭, 위쪽 탭 아이콘 줄 | 설정 탭 아이콘 모양 |
| IMG-16 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-lm-hud-minimap.webp | 왼쪽 위 둥근 미니맵 | 미니맵 테두리(나침반 고리?) |
| IMG-17 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eg-detectives-gauntlets-tab.webp | Agenda > Detective's Gauntlets(왼쪽 분류) | 목록형 메뉴 |
| IMG-18 | https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-rp-city-affairs.webp | City Affairs 세 갈래 | 카드형 하위 메뉴 |

### 19.2 그 밖의 캡처

| URL / 페이지 | 캡션 |
| --- | --- |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eb-tutorial.webp | 단서판 튜토리얼 쪽 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eb-office-board.webp | 사무소 단서판 프롬프트 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eb-agenda-unlocked.webp | 「Agenda feature unlocked」 알림 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-board-place-evidence.webp | 저장소 + 「Place the Evidence Here」 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-revelation-records.webp | Revelation Records |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-pull-view-details-rates.webp | View Details(확률) |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-cover-how-to-pull.webp | 10연차 중 결과 카드 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-mc-psyche-nodes.webp | Psyche 노드 I–VI |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-mc-motive-coin-mystery.webp | Character Motive 탭 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-mc-character-training.webp | Character Training |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-lm-settings-other-tab.webp | 설정 Other 탭 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-fps-graphics-device-load-smooth.webp | 기기 부하 측정기 「Smooth」 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-rp-recreational-pursuits-cards.webp | 오락 활동 카드 넷 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-rp-replenish-free-time.webp | Free Time 보충 창 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eg-crisis-level-help.webp | 평판 · 위기 단계 도움말 창 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-eg-city-roaming-steps.webp | City Roaming 걸음 100 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-cover-time-of-day-1080x608.webp | 시간 다이얼 Daytime |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-premise-twins.webp | 쌍둥이 선택 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-premise-letter.webp | 초반 편지 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-act2-all-evidence-gathered.webp | 「All evidence gathered」 + End Inspection |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-act2-shoe-evidence.webp | 신발 단서 셋 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-act2-office-riddle.webp | 사무소 수수께끼 선택지 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-act2-interrogation.webp | 심문 선택지 |
| https://static.allthings.how/wp-content/uploads/2026/12/silver-palace-launcher-game-settings-size.webp | PC 런처 |
| https://nerdschalk.com/theft-at-royal-bank-evidence-board-answers-silver-palace/ | 「Three empty slots beside the Evidence Repository」, 「Wax-sealed letter in the top slot」, 「Both evidence chains joined」 |
| https://nerdschalk.com/case-of-journalists-death-answers-silver-palace/ | 「Five linked evidence cards and the new note」, 「Key Deduction Complete on the right side」 |
| https://nerdschalk.com/change-your-name-silver-palace/ | 「The Menu shows the player portrait in the top left corner」(메인 메뉴 전경) |
| https://nerdschalk.com/increase-reputation-silver-palace/ | 「Reputation Increase banner」, Phase Plan Claim |
| https://nerdschalk.com/cognito-pins-locations-of-lost-packages-finance-quarter-silver-palace/ | 지도 Exploration 머리말, City Exploration 패널 |
| https://nerdschalk.com/bounty-writs-they-work-silver-palace/ | 등급 글자 카드, 「Complete」 도장 |
| https://nerdschalk.com/first-step-to-becoming-acquaintance-guide-silver-palace/ | 사무소 평면도(GF), 대화 패널, 선물 창 |
| https://nerdschalk.com/thought-experiment-works-silver-palace/ | 가설 카드(자물쇠), 빛나는 모래시계 |
| https://nerdschalk.com/find-shop-shown-photo-silver-palace/ | 사진 모드 둥근 카메라 단추 |
| https://nerdschalk.com/toroid-spine-street-recordings-puzzle-solution-silver-palace/ | 금색 원 번호 참고 사진, 파란 빛기둥 |
| https://nerdschalk.com/achievements-all-253-unlock-conditions-rewards-silver-palace/ | 업적 화면 |
| https://nerdschalk.com/peak-walkthrough-prologue-silver-palace/ | 선택지 + 재생/건너뛰기, 보스 체력 막대 |
| https://www.pocketgamer.com/silver-palace/beginners-guide/ | `media.pocketgamer.com/.../silver-palace-deduction-screen_jpg_820.jpg`(단서판), `...additional-screens-1-_jpg_820.jpg`(현장 단서 아이콘), `...screenshots-3-_jpg_820.jpg`(관계 상호작용 메뉴), `...screenshots-2-_jpg_820.jpg`(부동산 지도) |
| https://games.gg/silver-palace/guides/silver-palace-gacha-system/ | Revelations 배너 메뉴(Cinderella), 입문 배너 |
| https://news.17173.com/content/12142026/132126215.shtml | 본문 그림 12장(그림 설명 없음, 체험 서버) — 이 중 UI 화면이 있을 가능성 |
| https://www.4gamer.net/games/908/G090896/20261218025/ | 입문 가이드 그림 20장(소제목 「注視モード」 「捜査ボード」 근처) |
| https://www.bluestacks.com/blog/game-guides/silverpalace/srp-combat-guide-en.html | 전투 HUD 그림 5장 〔출시 전〕 |
| https://www.rpgfan.com/gallery/silver-palace-screenshots/ | 25장(023–025는 2026-12 올림, 나머지 2025-07 〔출시 전〕) |

### 19.3 영상

| URL | 상태 | 내용 |
| --- | --- | --- |
| https://www.youtube.com/watch?v=HzGn6Ywz0Sk | 열람(제목만) | 「Silver Palace \| Official Launch Special Preview」. 설명 · 챕터는 페이지에서 읽히지 않음 |
| https://www.youtube.com/@SilverPalace-Official/videos | 열람(목록 안 읽힘) | — |

- **YouTube 타임스탬프는 한 건도 모으지 못했다**(검색 한도 소진 + 페이지가 목록을 내주지 않음).

---

## 20. Civilight에 옮길 원리

규칙: 앞 문서 7.3 · 7.4의 구분을 따른다 — 「규칙 안」(시안 A 「조용한 잉크」: 흑백 주색 · 금은 선 · 강조는 작은 표식 · 글로우 · 광택 금지)과 「(규칙 예외)」. 뽑기 · 전투는 **모양 · 움직임만** 가져오고 기능은 범위 밖.

| 실버 팰리스 원리 (근거) | 앱 화면 | 가져오는 모양 | 구분 |
| --- | --- | --- | --- |
| 사무소 = 걸어 다니는 공간, 방마다 기능이 물건으로 붙음(§2: A1, N11, N12) | **홈 모래시계 · 서재** | 서재를 「사무소 평면도」처럼 — 책장(프로젝트) · 책상(최근 원고) · 판(추리 보드) 자리. 평면 위 **자리 표지를 눌러 들어감**(N12의 「Invite to Visit」 평면도) | 규칙 안(선화 평면도) |
| 명함 「S.T.A.T.S Business Card」(N7) | **설정 › 프로필 · 프로젝트 개요 머리** | 프로젝트 개요 맨 위를 **명함 한 장**(이름 · 부제 · 「…」 메뉴)으로 | 규칙 안 |
| Esc 타일 격자 + 왼쪽 위 초상 + 오른쪽 위 톱니(§3: A5, N7, N13) | **사이드 패널** | 패널 위 왼쪽 = 프로젝트 표지, 오른쪽 = 설정 톱니, 아래 = **같은 크기 타일 격자**(원고 · 위키 · 노드 · 타임라인). 단, **타일 수를 적게**(X3 「메뉴가 너무 복잡」을 반면교사) | 규칙 안 |
| 단서판: 질문 → 사슬 → 「+」 → 오른쪽 저장소 → 놓으면 안착 · 끝에 가설 카드(§7: A1, A2, N1) | **노드(추리 보드)** | 노드 옆 **「+」 → 오른쪽 시트에 위키 문서 · 장면 카드 목록** → 끌어 놓으면 빈 자리(점선)에 딸깍. 기둥이 완성되면 **오른쪽에 「가설」 카드 자동 생성**, 시트는 **저절로 닫힘**(N1) | 규칙 안(점선 · 머리카락 선) |
| 맞음 = 카드가 남음 + 한마디, 체크 · 엑스 없음(N1, N3) | **노드 · 토스트** | 연결 성공에 ✓ 아이콘 대신 **카드가 자리에 내려앉는 0.2초 움직임 + 한 줄 해설**(A1 「자리마다 한 줄 해설」) | 규칙 안 |
| 틀림 = 붉은 번쩍임 후 되돌아감(N1) | **노드 · 확인 창** | 놓을 수 없는 곳에 놓으면 카드가 **원래 자리로 미끄러져 돌아감**(색 번쩍임 없이 — 빨강은 위험 행동 전용) | 규칙 안 / 붉은 번쩍임은 (규칙 예외) |
| 「Review」로 판 비우기 + Cancel, 「Restart Deduction」, 「Collected Endings 0/3」(A3) | **노드 · 확인 창** | 보드 되감기는 **확인 창**(「판을 비울까요?」 + 취소)으로. 갈래 수 카운터는 **작은 숫자 표식** | 규칙 안 |
| 확정 때 판이 어두워지고 삽화 결과 + 「Confirm and Continue」(N3) | **노드 → 원고 연결** | 가설 확정 때 **보드가 한 단계 어두워지고** 가운데 결과 카드 + 「원고에 넣기」 | 규칙 안(어둡게 = 먹 면) |
| 「Key Deduction Complete」 띠(A1) | **토스트** | 오른쪽에 **가는 금선 밑줄 + 작은 메달**이 붙은 한 줄 띠(앞 문서 자막 틀과 같은 문법) | 규칙 안 |
| 관찰 = 배경이 어두워지고 흐려짐 · HUD 사라짐 · 가운데 고리 · 길게 누르면 금색 호(§6: N9) | **위키 문서 · 원고 찾기, 길게 눌러 미리 보기** | 길게 누르면 **배경 흐림 + 크롬(막대) 숨김**, 손가락 아래 **금색 호가 0.8초 동안 참** → 미리 보기 카드. 블러는 「초점」 은유로만 | 블러 = 앞 문서 (가) 「규칙 안」 범주, 금색 호 = 규칙 안(선) |
| 「Unknown Info」가 모을수록 채워짐(N6, N18) | **위키 문서 인포박스** | 빈 필드를 「미상」으로 두고, 채우면 **한 칸씩 드러나는** 움직임 | 규칙 안 |
| 참고 사진이 크게 떴다가 오른쪽 아래 썸네일로 줄어듦(N24) | **원고 채팅 에디터 · 사이드 패널** | 참고 이미지 · 위키 카드를 붙이면 **크게 보였다가 구석 썸네일로 접힘**(「View Details」로 다시 엶) | 규칙 안 |
| 사진 모드 「Check Target → Find Target」 + 금색 모서리 틀(N23) | **원고 장면 블록 선택** | 블록을 고르면 **네 모서리에만 금색 꺾쇠**(전체 테두리 아님) | 규칙 안 |
| Case Overview: 「Main Cases › Chapter I › 사건」 + 「New」 표지(N2) | **프로젝트 개요** | 장 · 사건 계층을 그대로 — 개요 = 「사건 목록」, 새 항목에 작은 「New」 | 규칙 안 |
| 업적 탭 이름이 극작 용어(N22) · 배너 이름이 막 · 커튼(A5) | **설정 · 빈 화면 문구** | 서재 분류 · 빈 화면 문구에 극작 어휘(「막이 오르기 전」 「이야기의 갈래」) — 단, 용어 제안은 사용자 확인 | 문구 제안만 |
| 「Reputation Increase」 숫자가 1초 동안 올라가고, 메뉴에서 받은 것은 돌아올 때 합쳐서(N5) | **토스트 · 저장 알림** | 여러 저장 · 동기화 알림을 **한 번에 합쳐** 하나의 토스트로, 숫자는 짧게 올라감 | 규칙 안 |
| 목표 줄 완료 = 회색 + 금빛 번쩍임 + 체크(N6) | **원고 할 일 · 체크리스트** | 완료 항목이 **회색으로 물러나고 금선이 한 번 지나감** | 금빛 번쩍임은 0.9초 순간 효과 2곳 제한 → (규칙 예외) |
| 리볼버 실린더를 위로 쓸어 돌림(A5) | **홈 모래시계** | 새 프로젝트 · 무작위 영감에 **실린더가 한 칸씩 딸깍 도는** 다이얼 움직임(위로 쓸기) | 모양만 · (규칙 예외 — 은 광택 금지, 선화로만) |
| 「Time Flies」 · Target Time 다이얼(N16) | **타임라인 · 장면 전환** | 장면 시각을 바꾸면 **원형 다이얼이 돌아가고 새 시각 한 줄**이 잠시 뜸 | 규칙 안 |
| 사고 공간 = 시간 이름 표지를 순서대로(A3) | **노드(타임라인 보기)** | 노드를 시간 순서로 다시 놓는 「재현」 보기, 표지마다 **시각 꼬리표** | 규칙 안 |
| 설정: 위쪽 탭 아이콘 한 줄 + 기기 부하 측정기(A7, A12) | **설정** | 위 탭 아이콘 줄(Q/E 대신 좌우 쓸기). 성능 항목 맨 위에 **한 단어 상태(「부드러움」)** | 규칙 안 |
| 등급 글자 카드 · 「Complete」 도장(N15) | **위키 문서 상태** | 문서 상태(초안 · 확정)를 **작은 도장 표식**으로 | 앞 문서: 도장은 장르 관습 → 출시판에서 근거 생김. 크기는 작은 표식 |
| 양피지 · 보라 + 도금 · 금속 조각 테두리 · 회중시계 · 톱니 · 돋보기 · 밀랍 봉인(C1) | **시트 · 확인 창 머리** | 장식은 **모서리 선 문양 한 점**만 | 질감 면 · 도금 면 = (규칙 예외) |

### 따라 하지 말 것

- 메뉴 층이 깊고 많음, 로딩 화면이 잦음(X3).
- 단서를 큰 눈 아이콘으로 다 알려 줌 · 글이 지나치게 많음(X4).
- 흰 자막에 외곽선이 약해 밝은 배경에서 묻힘(X5) — 원고 위 떠 있는 글자는 대비 확보.
- 빠르게 끌면 놓기가 안 먹힘(A1, A2) — 노드 끌기는 빠른 플링도 받아야 함.
- 「Ask about the pendant」가 찾은 뒤에도 「(Investigate to unlock)」으로 남음(A10) — 잠금 표시는 상태와 즉시 맞출 것.

---

## 21. 못 한 것 · 다음 조사

- **검색 한도 소진**으로 아래는 시도하지 못했다. 다음 세션에서 돌릴 검색어:
  - YouTube: `Silver Palace UI tour`, `Silver Palace first 2 hours`, `Silver Palace evidence board gameplay`, `白銀の城 実況 序盤`, `白银之城 公测 实况`, `실버 팰리스 초반 플레이` — 영상 설명의 챕터 · 타임스탬프 수집
  - bilibili: `白银之城 UI`, `白银之城 线索板`, `白银之城 抽卡 动画`
  - 한국: 아카라이브 실버팰리스 채널(직접 열기 403), 디시 실버팰리스 마이너 갤, 루리웹, 인벤 「실버 팰리스 UI」, 나무위키(403)
  - ArtStation · Behance: `Silver Palace UI`, `白银之城 UI设计`, `Elementa UI artist`
  - Game UI Database(gameuidatabase.com)에 등록됐는지 — 첫 화면이 **403**, **확인 못 함**
  - GameWith(2026-12-15 갱신, https://gamewith.jp/gamedb/13482/articles/66919) — 열람했으나 그림이 자리표시자뿐이고 UI 묘사 없음
  - Interface In Game: 추측 URL(`/games/silver-palace/`)이 404였을 뿐, 「등록 안 됨」이 확인된 것은 아니다.
- **막힘:** icy-veins · prydwen · mobalytics · game8.co 리뷰 · dotesports(451) · silverpalacemeta · thegameswiki(429) · Epic 스토어 블로그 · arca.live — 모두 403/429/451.
- **화면 묘사 공백:** 타이틀 · 로그인 · 로딩, 인벤토리 · 신문 · 문서 뷰어, 사고 공간 색, 서체 · 아이콘 선, 효과음, 모바일 터치 배치. → 모두 영상 · 실기로 확인할 일.
- **앞 문서와 엇갈림(둘 다 남김):** (1) 단서판 무채색(I2) ↔ UI 전반 양피지 · 보라 · 도금(C1). (2) 「Deduction Board」(X1) ↔ 게임 안 「Evidence Board」. (3) 틀린 카드 피드백 세 가지(§7).
