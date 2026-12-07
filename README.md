# Civilight Pro · Artifact

Civilight Pro(안드로이드 폴더블용 세계관 구축·시나리오 제작 앱)의 **설계 문서, 디자인 시안, 리서치, 대화 기록, 노트**를 모아 두는 저장소입니다.
앱 코드는 별도 저장소 [`civilight-pro`](https://github.com/Lenticualrstone/civilight-pro)에 있습니다.

여러 에이전트(Claude Code, 다른 코딩 에이전트, 클라우드 세션)가 같은 맥락에서 일할 수 있도록, **결정된 것과 결정되지 않은 것**을 이 저장소에 글로 남깁니다.

## 폴더 구조

| 경로 | 내용 |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | 모든 에이전트가 먼저 읽는 협업 지침 |
| [`docs/`](docs/) | 제품·설계 문서 (범위, 디자인 브리프, 아키텍처, 파일 형식, 테마/플러그인) |
| [`design/`](design/) | 디자인 시안. 시안 하나당 폴더 하나 (`design/<draft-id>/`) |
| [`tokens/`](tokens/) | 테마 토큰(JSON). 앱이 재빌드 없이 불러오는 형식 그대로 |
| [`research/`](research/) | 외부 자료 조사 요약과 출처 |
| [`logs/`](logs/) | 대화 기록·세션 기록 (개인정보 제거본) |
| [`notes/`](notes/) | 개선 노트, 패치 노트 |

## 현재 상태 (2026-12-07)

- [x] 요구사항 정리, 외부 자료 조사
- [x] 설계 문서 초안 (아키텍처·파일 형식·테마 플러그인은 **제안** 상태)
- [ ] 디자인 시안 여러 개 → 사용자 확정
- [ ] 확정 시안 기준 디자인 시스템 고정
- [ ] 앱 구현 시작

자세한 진행 상황은 [`notes/patch-notes.md`](notes/patch-notes.md)를 봅니다.
