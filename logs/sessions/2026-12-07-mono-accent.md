# 세션 기록 · 흑백 층 + 강조 층 (2026-12-07)

## 요청
글래스·반전 블록 구성이 어색함 → 흑백으로 먼저 만들고 강조색을 첨가. 관련 GitHub/Figma 프로젝트를 조사해서.

## 한 일
- 조사(서브에이전트): Radix Colors, Vercel Geist, shadcn/ui, IBM Carbon, Material `SchemeMonochrome`, Nothing. Figma Community는 403. → `research/monochrome-accent.md`
- `tokens/themes/mono-ink/` 신설: Radix gray 12단계(MIT 표시), 역할 배치, 무채색 순간 효과.
- `tokens/themes/lilac-raven/` v0.4.0: `extends: mono-ink` + `accent.json`·`accent-roles.json`(역할 7개)·`effects.json`. 예전 `palette/light/dark/surfaces.json` 삭제.
- `tokens/themes/lilac-raven-glass/` 삭제.
- 미리보기: 카드 머리 표식(★, `tertiary`), 본문 각주 번호(`primary`) 추가. 브라우저로 라이트·다크 확인.
- 문서: 디자인 브리프 0절 5·6번, `tokens/README.md`(흑백 층 + 강조 층), 두 테마 README, 패치 노트, 대화 기록.

## 결정
- 강조색 최대 2개(주 + 표식), 면적 약 5–10% 이하. 제목(`secondary`)은 중립.
- 반전 블록·글래스는 쓰지 않는다. 검증기의 지원 코드는 남김.
- 원본 배경이 무채색이고 강조 hue가 서로 멀면 순수 gray.

## 이어서 (같은 날)
- 사용자: 라일락 레이븐 시안 작업 중에는 라이트/다크 구분 무시 유지, 디자인 아티팩트로.
- 라일락 레이븐 v0.5.0(혼합 모드) + 시안 테마 `lilac-raven-mix-b`·`-c`, 디자인 아티팩트 캔버스(시안 3종 × 흑백만/강조 추가), 원본 `design/lilac-raven-mix/`.
- 규칙 정정: 반전 블록 전면 금지 → 글래스 금지 + v0.3.0 배치 기각.

- 사용자 선택: **가 · 흰 종이 + 검은 띠** → 라일락 레이븐 v0.6.0, 나·다 테마 삭제, 디자인 원칙 6번 확정.

- 사용자: 이걸 기본 테마로, 라이트·다크 둘 다 → 라일락 레이븐 v1.0.0 기본 테마, 기존 기본은 `civilight-navy`로 이름 변경, `tokens/dist/index.json` 추가.

- 사용자: 앱 기능별 시안을 디자인 아티팩트로(라이트/다크 전환, 기능마다 페이지, 구성 컴포넌트 + 세부 화면·모션) → 캔버스 게시, 원본 `design/features/`. 다크 순간 빛 색 수정.

- 사용자 검토: `.cvlt`, 사이드 패널 띠, 마인드맵 끌어 이동 기본 결정. 파일 탐색기·프로젝트 홈·독·사용성 지적 → 화면 구조 제안(서재 / 프로젝트 독 4칸: 개요·원고·지도·위키), 흐름 보드 먼저.

- 사용자: 새 화면 구조 승인 → 범위·브리프·아키텍처 문서 수정, 캔버스에 단색 「화면 구조 · 과업 흐름」 페이지(보드 7장) 게시.

## 남은 일
- 과업 흐름 보드 확인 → 기능 페이지를 새 구조로 다시 그리기(5번 파일 구조 페이지 삭제, 개요 페이지 추가).
- 위키 관계 행/칩 확정.
- 앱 저장소 모듈 스캐폴드(시안 A 모양 언어 + 라일락 레이븐 기본 테마) — 사용자 확인 전 시작하지 않음.
