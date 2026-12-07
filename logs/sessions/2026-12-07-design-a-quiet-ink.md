# 2026-12-07 · 디자인 시안 A `a-quiet-ink` (조용한 잉크)

클라우드 세션 기록. 개인정보·로컬 경로·토큰 제거.

## 요청

`design/briefs/a-quiet-ink.md` 브리프대로 시안 A를 만든다: 라이트 우선, 보랏빛 종이 + 짙은 남색 잉크 + 은색 머리카락 선, 에너지 효과는 화자 전환·저장 순간에만. 세 자세(커버/펼침/테이블탑) × 5화면, 라이트/다크, 펼친 화면 Medium·Expanded 두 너비 등급. 가능하면 Claude 디자인 아티팩트로 게시. 브랜치 `design/a-quiet-ink`.

## 한 일

1. 읽음: `AGENTS.md`, `docs/00-scope.md`, `docs/01-design-brief.md`, `docs/04-theme-plugin.md`, `research/google-ai-era-identity-m3-expressive.md`, `research/oc-wiki-and-namu.md`, `tokens/themes/civilight-default.json`. 이전 `civilight` 저장소는 보지 않음.
2. `design/a-quiet-ink/index.html` — 단일 HTML(인라인 CSS/SVG/JS, 웹폰트만 외부). 자세 4개(커버, 펼침 Expanded, 펼침 Medium, 테이블탑) × 화면 5개 × 라이트/다크 + 테마 3종 전환. 동작: 모드 전환, 화자 선택, 블록 추가, 스와이프/길게 누르기 → 입력란 수정 → 저장, 노드 끌기·선택·각주/분기점 추가, 지도 이동, 파일 탐색기 목록↔노드, 위키 필터·섹션 접기·관계 이동, 테마 적용.
3. Playwright로 상태별 스크린샷을 찍어 레이아웃 점검(스와이프 직후 저장 클릭이 무시되던 버그, 툴바 아이콘 깨짐, 위키 인포박스 정렬, 지도 라벨 겹침 등 수정). 콘솔 오류 없음.
4. 아티팩트 게시 (둘 다 소유자 전용):
   - 인터랙티브 시안: https://claude.ai/artifact/8RP7fdNFxAFYPctmU2nBND
   - 디자인 캔버스(화면별 비교 보드 6장, 스크린샷 29장): https://claude.ai/artifact/NB2jxvdzx4LJX1gahtHE83
5. `tokens/themes/a-quiet-ink.json` (기본 토큰과 같은 형식, `outlineVariant`·`readingFamily` 추가), `design/a-quiet-ink/README.md`.

## 결정

- 종이색 `#F4F2FA`(기본보다 덜 붉게), primaryContainer `#DFE4F8`, 머리카락 선 `#DDE0E8`(새 역할 `outlineVariant`), 다크 잉크 `#E4E9FF`, 다크 글로우 `#7F95FF → #B1A6FF`. 나머지는 기본값 유지.
- 장면 블록·위키 본문에 명조(Noto Serif KR)를 쓴다 — 이 안의 "읽기 좋음" 차별점.
- 블록 종류는 모양으로 구분: 대사 = 원형 프로필, 지침 = 점선 둥근 상자, 장면 = 위아래 은색 선 + `S#n`. 입력란 테두리도 모드를 따라 바뀐다.
- 에너지 효과: 화자 전환 = 프로필 링, 저장 = 블록 위로 지나가는 빛, 각 0.9초. 그 외 없음.
- Expanded 마인드맵에서는 사이드 패널을 레일로 자동 접는다(지도 폭 확보). Medium은 항상 아이콘 레일 + 단일 패널(위키는 뒤로가기).
- 테이블탑 에디터는 화자 선택 팝오버 대신 아래 절반에 화자 줄을 항상 보여 준다.
- 디자인 캔버스는 인터랙티브 HTML을 그대로 옮길 수 없어(캔버스 고유 형식) 스크린샷 보드로 만들고, 인터랙티브 시안은 별도 아티팩트로 게시했다.

## 남은 일

- 사용자: 세 시안(A/B/C) 비교 후 방향 확정.
- README의 "남은 문제": 명조 웹폰트 용량, 커버에서 지침 들여쓰기, 마인드맵 핀치 줌, 다크 머리카락 선 OLED 확인.
