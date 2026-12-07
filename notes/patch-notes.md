# 패치 노트

앱 버전이 생기기 전까지는 문서·시안 변경을 기록합니다. 최신이 위.

## 2026-12-07
- 테마를 **모듈 구조**로 재편: `tokens/themes/_base` + 테마별 `palette/light/dark/effects` 모듈, 병합·검증기 `tools/theme/build.py`, 병합본·미리보기 `tokens/dist/`
- 글꼴 채택: **명조·프리텐다드·고딕** — 카탈로그 `tokens/fonts/catalog.json`(전부 OFL), 프리셋 5종 `tokens/fonts/presets/`, 역할 5개(ui·heading·body·script·scene) 검증
- 새 테마 **라일락 레이븐**(`lilac-raven`): 사용자가 준 탐정 캐릭터 일러스트의 색에서 추출
- `AGENTS.md`: 모든 답변·문서는 한국어 (최우선 규칙)
- 저장소 생성: `civilight-pro`, `civilight-pro-artifact`
- 문서 초안: 범위(00), 디자인 브리프(01), 아키텍처(02), 파일 형식(03), 테마·플러그인(04)
- 기본 테마 토큰 초안 (라이트/다크) — 이후 `tokens/themes/civilight-default/` 모듈로 이동
- 리서치 요약 3건 (`research/`)
- 디자인 시안 3종 브리프 (`design/briefs/`: a-quiet-ink, b-night-lumen, c-silver-expressive) — 클라우드 세션 3개 시작 요청
