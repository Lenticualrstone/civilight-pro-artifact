# 패치 노트

앱 버전이 생기기 전까지는 문서·시안 변경을 기록합니다. 최신이 위.

## 2026-12-07
- **기능별 시안** 디자인 아티팩트: 기능마다 페이지(홈·에디터·마인드맵·위키·파일 구조·설정 › 테마), 위에 구성 컴포넌트, 아래에 눌러 볼 수 있는 세부 화면과 모션, 보드마다 라이트/다크 전환. 원본·생성기 `design/features/`. 라일락 레이븐 다크 순간 빛의 첫 색을 `violet.dark.11`로 고침(먹색 위에서 안 보이던 문제)
- **기본 테마를 라일락 레이븐으로** (v1.0.0, 라이트·다크 두 모드: 흰 종이 위 검은 띠 / 먹색 위 흰 띠). 기존 기본 테마는 `civilight-navy`(시빌라이트 네이비)로 이름을 바꿔 선택 테마로. 빌드가 `tokens/dist/index.json`(테마 목록 + 기본값)을 만들고 기본 테마가 정확히 하나인지 검사
- 라일락 레이븐 v0.6.0: 배치 시안 **가 · 흰 종이 + 검은 띠**(장면 블록·독바) 확정. 시안 나·다 테마 삭제. 디자인 원칙 6번: 반전 면은 흰 종이 위 검은 띠 두 곳까지
- 라일락 레이븐 v0.5.0: 시안 작업 동안 라이트/다크 구분 없는 혼합 모드(사용자 지시). 흑백 면 배치 시안 3종(가·나·다)을 디자인 아티팩트로 게시, 원본 `design/lilac-raven-mix/`. 어제 쓴 "반전 블록 금지"를 "글래스 금지 + v0.3.0 배치 기각, 반전 배치는 시안에서 검토"로 좁힘
- **흑백 먼저, 강조색은 나중에**: 새 테마 `mono-ink`(Radix gray 12단계, MIT) = 강조 테마의 바탕 층. 라일락 레이븐 v0.4.0 = `mono-ink` + 강조 층(바이올렛 주색 + 금색 표식, 역할 7개만 덮어씀). 반전 흑백 블록·남보라·금색 장식선 제거. 실험 테마 `lilac-raven-glass` 삭제(기각). 디자인 원칙에 5·6번(흑백 먼저, 반전 블록·글래스 금지) 추가, 리서치 `research/monochrome-accent.md`, 미리보기에 표식(★)·각주 번호 추가
- 실험 테마 **라일락 레이븐 · 글래스**(`lilac-raven-glass`): 라이트/다크 구분 없는 `mixed` 모드, 프로스트 블러·반투명 글래스(흰·검은 서리유리), 배경 레이어. 검증기에 글래스 대비(배경 합성 최악값)·모드 선언·실험 플래그 추가
- 반전 면 역할(`inverseSurface`·`inverseOnSurface`·`inversePrimary`)과 면 배치 모듈(`surfaces.json`) 추가. 라일락 레이븐 v0.3.0: 라이트·다크 모두 흑백 동시 사용. 기본 테마는 반전 없음(시안 A 유지)
- 라일락 레이븐 v0.2.0: 바탕·표면·선·글자를 무채색으로 (원본 배경이 무채색), 캐릭터 색은 강조에만. `tokens/README.md`에 캐릭터 테마 규칙 추가
- **디자인 방향 확정: 시안 A 조용한 잉크.** B·C는 참고용으로 브랜치에만 둠. 사용자 피드백(억지 은빛·광택, 과한 색)을 디자인 원칙 "하지 말 것"으로 반영, 기본 테마에 A의 색 병합, 금속 그라디언트 제거, 기본 글꼴 프리셋 `reading-myeongjo`
- 테마를 **모듈 구조**로 재편: `tokens/themes/_base` + 테마별 `palette/light/dark/effects` 모듈, 병합·검증기 `tools/theme/build.py`, 병합본·미리보기 `tokens/dist/`
- 글꼴 채택: **명조·프리텐다드·고딕** — 카탈로그 `tokens/fonts/catalog.json`(전부 OFL), 프리셋 5종 `tokens/fonts/presets/`, 역할 5개(ui·heading·body·script·scene) 검증
- 새 테마 **라일락 레이븐**(`lilac-raven`): 사용자가 준 탐정 캐릭터 일러스트의 색에서 추출
- `AGENTS.md`: 모든 답변·문서는 한국어 (최우선 규칙)
- 시안 A `a-quiet-ink`(조용한 잉크) 추가: `design/a-quiet-ink/`(index.html + README), 테마 토큰 `tokens/themes/a-quiet-ink.json`, 디자인 아티팩트 게시 (브랜치 `design/a-quiet-ink`)
- 저장소 생성: `civilight-pro`, `civilight-pro-artifact`
- 문서 초안: 범위(00), 디자인 브리프(01), 아키텍처(02), 파일 형식(03), 테마·플러그인(04)
- 기본 테마 토큰 초안 (라이트/다크) — 이후 `tokens/themes/civilight-default/` 모듈로 이동
- 리서치 요약 3건 (`research/`)
- 디자인 시안 3종 브리프 (`design/briefs/`: a-quiet-ink, b-night-lumen, c-silver-expressive) — 클라우드 세션 3개 시작 요청
