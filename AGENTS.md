# 에이전트 협업 지침 (Civilight Pro)

이 문서는 Civilight Pro 작업에 참여하는 **모든 에이전트**(Claude Code 로컬/클라우드 세션, 기타 코딩 에이전트)가 작업 전에 읽습니다.

## 1. 두 저장소

- `civilight-pro` — 앱 코드 (Android, Kotlin + Jetpack Compose 제안)
- `civilight-pro-artifact` — 이 저장소. 문서·시안·리서치·기록

규칙: **코드는 앱 저장소, 그 밖의 모든 산출물은 이 저장소.** 앱 저장소의 `AGENTS.md`는 이 문서를 가리킵니다.

## 2. 작업 원칙

0. **모든 답변·문서·커밋 설명·세션 기록·UI 문구는 한국어로 쓴다.** (사용자 최우선 지시, 2026-12-07) 코드 식별자·파일 경로는 그대로 둔다.
1. **처음부터 새로 만들지 않는다.** 먼저 공개된 자료·오픈소스를 조사하고, 부분 채용·각색·개선한다. 채용한 출처와 라이선스는 `research/`에 남긴다.
2. **기능을 늘리지 않는다.** 사용자는 간단한 시나리오를 쓸 때 신경 쓸 것이 많아지는 것을 원하지 않는다. 범위는 [`docs/00-scope.md`](docs/00-scope.md)의 핵심 기능으로 제한한다. 범위 밖 아이디어는 `notes/improvement-notes.md`에 적기만 한다.
3. **모듈 단위로 일한다.** 기능 추가·수정은 해당 모듈만 읽고 고칠 수 있어야 한다. 모듈 경계는 [`docs/02-architecture.md`](docs/02-architecture.md).
4. **데이터로 확장한다.** 테마·아이콘 세트·페이지 템플릿 같은 단순한 추가는 재빌드 없이 플러그인 파일(JSON 등 데이터)로 넣는다. 실행 코드를 내려받는 플러그인은 만들지 않는다 (Google Play 정책).
5. **결정은 글로 남긴다.** 결정이 바뀌면 해당 문서를 고치고 `notes/patch-notes.md`에 한 줄 추가한다.
6. **기존 `civilight` 저장소(이전 앱)는 열어보거나 참고하지 않는다.** (사용자 지시, 2026-12-07)
7. **디자인은 확정 시안 A 「조용한 잉크」를 따른다.** 억지 은빛·광택, 과한 색 사용은 금지 — [`docs/01-design-brief.md`](docs/01-design-brief.md) 0절 "하지 말 것".

## 3. 산출물을 남기는 곳

| 산출물 | 위치 | 이름 규칙 |
| --- | --- | --- |
| 디자인 시안 | `design/<draft-id>/` | `index.html` + `README.md`(의도·화면 목록·남은 문제) |
| 테마 토큰 | `tokens/themes/<theme-id>/` (모듈형) 또는 `tokens/themes/<theme-id>.json` (단일 파일) | [`tokens/README.md`](tokens/README.md). 고친 뒤 `python3 tools/theme/build.py`로 검증 |
| 리서치 | `research/<주제>.md` | 출처 URL·라이선스 필수 |
| 세션 기록 | `logs/sessions/YYYY-MM-DD-<요약>.md` | 개인정보·로컬 경로·토큰 제거 |
| 개선 아이디어 | `notes/improvement-notes.md` | 날짜 + 한 줄 |
| 변경 기록 | `notes/patch-notes.md` | 날짜 + 무엇이 바뀌었나 |

## 4. 브랜치와 커밋

- 시안·큰 문서 변경은 브랜치(`design/<draft-id>`, `docs/<topic>`)에서 작업하고 푸시한다. 클라우드 세션은 결과를 직접 보고하지 못하므로 **푸시된 브랜치가 유일한 인계 수단**이다.
- 커밋 메시지는 한국어/영어 자유, 첫 줄에 무엇을 했는지.
- 공개 저장소다. 이메일·로컬 경로·토큰·개인정보를 커밋하지 않는다.

## 5. 세션을 끝낼 때

1. 산출물 커밋·푸시
2. `logs/sessions/`에 세션 기록 (요청 / 한 일 / 결정 / 남은 일)
3. `notes/patch-notes.md`에 한 줄
