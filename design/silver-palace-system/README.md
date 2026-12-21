# 시안 · 은빛 궁전 모티브 디자인 시스템 (4판 확인 대기)

《실버 팰리스》 출시판 UI를 모티브로 한 인터페이스 개편 시안. **앱에는 아무것도 반영하지 않았다** — 시안 → 컨펌 → 반영(AGENTS.md 2-8).

- 아티팩트(비공개): https://claude.ai/artifact/AxCFX4U6swLLxj235XrnqW
- 생성기: `gen/build.py` → `index.html`. 화면 모듈 하나만 볼 때 `python3 gen/build.py --only v3_board` → `preview-v3_board.html`(무시됨).
- 시안 토큰: `tokens.draft.json`(무대 팔레트 · 모션 스프링 · 글꼴 · 장식 단계). 앱 `tokens/`에는 넣지 않았다(`tokens/dist`는 앱 에셋으로 복사되므로 확인 전 반영 금지).

## 4판 — 지금 확인할 판 (2026-12-21)

3판은 「왜 기능 하나에만 꽂혀서 그걸 테마로 한정지은거야? 게임의 전반적인 인터페이스...라니까?」로 기각. 4판은 **게임 화면 세 곳 이상에서 되풀이되는 부품만** 공통 문법으로 쓰고(근거 `research/sp-v4-whole-ui-grammar.md`), 한 화면 부품은 그 기능의 앱 화면에만 둔다. 화면 구성 · 누르는 순서 · 글은 앱 그대로.

- 메인 페이지 `#v4`: 문법 판 18개 + 서재 견본(`gen/v4_kit.py` · `v4_grammar.py` · `v4_library.py`).
- 변형(사용자: 「다양한 시안을 계속 뽑아봐. 내가 중단하라고 할때까지」): `python3 gen/variant.py <v>` → `variants/<v>/index.html`, 정의 `gen/var_<v>.py`(MODULES · 정해 주실 것 · 검토 표), 모듈 `gen/v<v>_parts · _motion · _s1 · _s2`. 변형마다 따로 연 아티팩트(비공개, 글꼴 파일 함께):
  - A 「남흑 밤하늘」 https://claude.ai/artifact/QCUbFgGMHPp5mUrvyYa9vj
  - B 「먹과 아이보리」 https://claude.ai/artifact/SmqmNnZ9AnDRAaJzqwSyFz
  - C 「의뢰 서류철」 https://claude.ai/artifact/9dHK2hkU8JRfBGTuVoV6BL
  - D 「밝은 종이 우세」 https://claude.ai/artifact/Hd4biWtp5SECP4aXw4aWxw
  - E 「화면마다 제 장면」 https://claude.ai/artifact/NkwKVLb6FarPo3Uofy9q1m
  - F 「깊이 있는 판」 https://claude.ai/artifact/4s3F2nhB7HMQcAEfo1GQSr
  - G 「가장 가벼운 손길」 https://claude.ai/artifact/GC3Xx7RQEAXJhgvAbjNomB
  - H 「움직이는 은빛」 https://claude.ai/artifact/YVCT7HxGKNZjsJTF7hb5gj
  - I 「활자와 괘선」 https://claude.ai/artifact/AxXTYdt7kwYrZiDwQXiJFd
  - J 「또렷한 판」 https://claude.ai/artifact/HNPs7v5jGf8K47EZK5usMj
- 로컬 미리보기는 `variants/<v>/fonts` → `../../fonts` 연결(생성기가 만듦, 저장소 제외).

## 3판 — 기각 (2026-12-21)

2판은 「난잡한 판타지 테마」로 기각. 3판은 **게임 실물 프레임에 실제로 보이는 문법만** 가져오고, **화면 구성 · 요소 · 누르는 순서 · 글은 지금 앱 코드를 따른다**(사용자: 「기존 앱의 사용성을 잃지 않는 방향으로」).

- 화면: 사무소 · 서재 · 개요 · 원고 · 추리 보드 · 위키 (`gen/v3_*.py`, 공통 부품 `gen/v3_kit.py`)
- 근거: `research/sp-v3-frame-map.md`(화면 ↔ 게임 프레임 ↔ 가져온 것 ↔ 앱에서 그대로 둔 것)
- 앱과 다르게 그린 곳 · 아직 안 한 것 · 정해 주실 것은 페이지 3판 탭 맨 위에 모음.
- 페이지는 판별 탭: 안내판 `#start` · 4판 `#v4` · 3판(기각) `#v3` · 2판(기각) `#v2` · 1판(기록) `#v1` · 바탕 자료 `#base`.

## 2판 — 깊이 · 실제 효과 (기각, 기록)

1판은 「겉보기만 가져오고 평평하며, 지금 앱보다 효과가 죽어 있다」는 평을 받았다. 2판은 **지금 앱의 효과(3D 유리 모래시계 · 액체 은 전환 · 밀랍 봉인 · 아크릴 액자 · 기울기)를 바닥**으로 두고, 화면을 무대 여섯 층으로 다시 쌓는다.

| 층 | 내용 |
| --- | --- |
| z0 | 바탕 판(펠트 · 리넨 · 양피지 · 남색 · 먹) + 결 |
| z1 | 무대 장식(장미창 · 천문 고리 · 아치) — 천천히 돎 |
| z2 | 빛 하나(원뿔 · 웅덩이 · 블라인드) + 그 안의 먼지 |
| z2.5 | LS 흐름 · 연결선 |
| z3 | 종이 · 사진(핀 · 테이프 · 들림 e0–e3) |
| z4 | 음각 금속 테 · 유리 가장자리 |
| z5 | 조작 — 깨끗한 먹 그대로 |

- 공통 부품 `gen/depth.py`, 지금 앱 효과 불러오기 `gen/dm.py`(`design/detective-motion/gen/`을 따로 불러옴).
- 정밀 시안 모듈: `doc_depth`(깊이 체계) · `hero_board`(추리 보드, 본보기) · `hero_home` · `hero_library` · `hero_manuscript` · `hero_wiki` · `hero_overview` · `hero_motion`. 하나만 볼 때 `python3 gen/build.py --only hero_home`.
- 휴대폰은 포인터 시차 · 끌어 놓기 · 눌러 재생이 되고, 「층 펼쳐 보기」로 층을 벌려 볼 수 있다.
- 근거: `research/sp-depth-material-light.md`.

## 의도

지금 앱 「조용한 잉크」(시안 A)의 규칙 — 흑백 주색, 넓은 면은 먹, 강조색은 작은 표식, 광택 금지 — 을 그대로 두고, 게임에서 반복되는 **문법**만 가져온다: 금 괘선 · 메달, 네 갈래 별, 끝 원 점선, 찢긴 종이 · 사진 카드, 깎인 알약, 상자 없는 자막, 천문 시계 문자판, 기억 금고의 스포트라이트. 흔한 빅토리아 소품(양피지 · 톱니 · 증기)은 쓰지 않는다 — 게임 개발자도 뺐고, 메타포 UI 팀도 같은 이유로 초안을 버렸다.

## 페이지 구성

| 절 | 내용 |
| --- | --- |
| 00 | 표지 · 2판에서 달라진 것 · 읽는 법 · 글꼴 라이선스 경고 |
| 2판 1–8 | 깊이 체계 · 정밀 시안 일곱(추리 보드 · 홈 · 서재 · 원고 · 위키 · 개요 · 전환) |
| 01 | 조사 요약 — 여섯 무대, 공통 문법, 플레이어 반응 → 규칙, 조사 문서 13개 |
| 02 | 원칙 10 |
| 03 | 세기 다이얼 — 개요 화면 하나를 L0(지금)–L4(게임에 가장 가까움)로 |
| 04 | 색 — 무대 여섯 × 밝게 · 어둡게 × 역할 19, 대비 숫자 |
| 05 | 글꼴 — 실버니아 견본, 빠진 글자, 대체 글꼴(송명 · 함렛 · 본명조), 크기 사다리, 짝 |
| 06 | 장식 24종(선 굵기 0.75 · 1 · 2) |
| 07 | 부품 — 같은 부품을 무대 여섯에 |
| 08 | 모션 — 성격별 스프링 토큰(시뮬레이션해 CSS `linear()`로), 데모 21개, 화면별 배정 |
| 09 | 1판 화면 시안 — 홈 · 서재 · 개요 · 원고 · 노드 · 위키 · 설정 · 시스템, 화면마다 3–6 변형 + 펼친 화면 |
| 10 | 적용 순서(확인 뒤) |
| 11 | 정해 주실 것 · 확인 못 한 것 · 라이선스 |

페이지 위 막대: 장식 세기(조용히 · 기본 · 풍부 = 클래스 `o2` · `o3` 숨김), 모든 휴대폰 밝게/어둡게, 제목체 바꾸기, 동작 줄이기.

## 무대

| id | 이름 | 게임 근거 | 쓰는 곳 |
| --- | --- | --- | --- |
| `ink` | 조용한 잉크 | 지금 앱 탐정 테마 | 전부 |
| `board` | 숯빛 단서판 | 단서판 · 증거 저장소 | 노드 · 개요 · 위키 목록 |
| `brass` | 황동 진열장 | 메인 메뉴 · 천문 시계 | 홈 · 패널 (다크 = 규칙 예외) |
| `vault` | 기억 금고 | Memory Vault | 서재 · 보관 · 빈 화면 |
| `lilac` | 라일락 선화 | 관찰 모드 · 사고 공간 | 찾기 · 장면 집중 |
| `book` | 동화책 · 왕궁 | 오프닝 · 왕궁 | 시작 장면 · 표지 · 위키 머리 (다크 = 규칙 예외) |

## 글꼴

`fonts/SilverniaDisplay-Regular.ttf`(실버니아 제목체)는 **저장소에 넣지 않는다**(`.gitignore`). 개인 · 비영리 팬 작품 전용 · 재배포 금지 글꼴이라 비공개 아티팩트에 별도 파일로만 붙였다. 아티팩트를 공유하면 재배포가 된다. 앱 후보는 송명 · 함렛 · 본명조(OFL). 근거 `research/sp-typography.md`.

## 남은 문제

- 정해 주실 것은 페이지 11절.
- 실버 팰리스 한국어판 화면 용어 · 설정 · 지도 화면은 직접 보지 못했다.
- 무대 바탕(장미창 · 문자판)과 먹 번짐 전환의 폴드8 프레임 시간 미측정.
- Design System 아티팩트 형식(토큰 · 컴포넌트 파일 구조)으로도 옮길 수 있다 — 확인되면 검토.

## 근거

`research/sp-visual-survey.md` · `sp-launch-ui-screens.md` · `sp-player-reception.md` · `sp-typography.md` · `sp-motion-vfx.md` · `sp-ls-and-mind-palace.md` · `victorian-nouveau-steampunk-ornament.md` · `mind-palace-evidence-board-ui.md` · `bioshock-and-victorian-game-ui.md` · `kindred-aesthetic-ui-survey.md` · `reverse1999-ui.md`
