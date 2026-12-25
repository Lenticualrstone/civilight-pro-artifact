# 02 · 아키텍처 (제안)

목표: **기능을 고치거나 추가할 때 해당 모듈만 읽으면 되는 구조.** 디자인 시스템 교체·버그 수정이 다른 모듈을 건드리지 않게 한다.
기준: [Now in Android](https://github.com/android/nowinandroid)(Apache-2.0)의 `core/*` + `feature/<x>/{api,impl}` + `build-logic` 컨벤션 플러그인 구조를 채용하고, Civilight Pro의 5개 기능에 맞게 줄인다.

> 상태: **구현 시작(2026-12-08, 0.1.0.0 프리릴리즈).** 아래 지도대로 만들었고, 실제와 다른 점은 「1-1. 실제 구현에서 바뀐 것」에 적는다.
> 이전 상태: 제안. 디자인 시안 확정 후 스캐폴딩 시작. 기술 스택(Kotlin · Jetpack Compose · Material 3 Expressive)은 폴더블 지원과 최신 M3 컴포넌트 때문에 고른 제안이며, 확정 전에 바꿀 수 있다.

## 1. 모듈 지도

```
app/                         # 진입점: 내비게이션 조립, DI 연결만. 기능 코드 없음
build-logic/convention/      # 공통 Gradle 설정 (android-library, compose, feature-api/impl, jvm)

core/
  model/          # 순수 Kotlin 데이터 타입 (Page, Scenario, Block, MapGraph, ThemeTokens …)
  format/         # .cvlt 읽기/쓰기, manifest, 마이그레이션 (순수 JVM, 테스트 집중)
  data/           # 저장소(Repository) — 작업본 폴더 ↔ 모델, SAF 연동
  plugin/         # 플러그인(.cvlx / theme.json) 검증·설치·목록
  designsystem/   # 토큰 → MaterialExpressiveTheme, 공용 컴포넌트(블록, 카드, 인포박스, 캐릭터 아바타)
  ui/             # 화면 프레임, 폴더블 자세 감지(WindowInfo), 적응형 스캐폴드 래퍼
  navigation/     # 목적지 키 (Navigation 3)
  testing/        # 테스트 픽스처

feature/
  home/       {api, impl}   # 서재(이어 쓰기·프로젝트 목록·보관) · 프로젝트 개요
  scenario/   {api, impl}   # 채팅형 시나리오 에디터
  mindmap/    {api, impl}   # 노드 마인드맵 + 노드형 파일 탐색
  wiki/       {api, impl}   # 카드 목록 + 세부 페이지
  settings/   {api, impl}   # 설정 · 테마
```

### 1-1. 실제 구현에서 바뀐 것 (2026-12-08)
- `build-logic/` 대신 루트 `build.gradle.kts`의 `subprojects { }` 공통 설정 — 모듈이 적어 컨벤션 플러그인까지는 필요 없었다. 모듈이 늘면 다시 나눈다.
- `core:brand` 추가: 앱 아이콘 8개(적응형 아이콘 자원) · 시작 장면 「먹 한 방울」. 설정(아이콘 고르기)과 앱(별칭 · 시작 장면)이 함께 쓴다.
- `core:testing` 은 아직 없음 — 순수 JVM 테스트는 `core:format` · `core:plugin` 안에.
- DI 라이브러리 없이 `AppContainer`(core:data) 하나를 `LocalAppContainer`(core:ui)로 내려 준다.
- Navigation 3: 키는 기능 `api` 모듈, 화면 함수는 `impl`, 조립은 `app`(`Root.kt`). 쌓인 화면은 앱이 가진 목록(서재가 맨 아래). 접고 펼 때 액티비티를 다시 만들지 않아(`configChanges`) ViewModel 없이 상태를 유지한다.
- 사이드 패널은 `app`의 `ProjectPanel`(목적지 4개 · 찾기 · 장 · 최근 위키 문서 · 설정). 화면은 `ProjectNavButton`으로 ≡/←만 정한다.
- 버전 · 서명: [`research/android-release.md`](../research/android-release.md).
- **목록-상세 두 칸**(2026-12-09, 시안 16 · 17): 기능 모듈끼리 impl을 부르지 않게 앱(`Root.kt`)이 `LocalDetailPane`(core:ui, 화면 키 → 화면)을 넣어 준다. 연표(home) → 사건 문서(wiki), 조사 노트 목록(home) → 메모(wiki). 칸 안 화면은 `LocalInPane`이라 위 막대 ←를 그리지 않는다.
- **조사 노트 저장소**(2026-12-09, 시안 17): `ProjectRepository.open("notes")`가 앱 안 `files/notes/` 폴더를 프로젝트와 같은 `ProjectStore`로 연다(서재 목록에서는 뺌). 메모 화면 = wiki의 문서 편집기 메모 모드(`PageEditor(note = true)`), 노드 노트 = mindmap의 노드 화면 노트 모드(`NodesContent(mapId = …)`), 목록 = home `NotesContent`. 보내기 시트 · 공유 받기는 core:ui(`SendNoteSheet`, `ShareToNote`).
- **페이지 템플릿**(2026-12-09, 시안 16): `core:data` assets `templates/*.template.json`을 `core:plugin` `TemplateParser`로 읽어 `ProjectStore.createPage`가 채운다(데이터 확장 — 재빌드 없이 바꿀 템플릿은 다음 단계에서 플러그인 폴더로).

### 1-2. 1.0.0.0의 짜임 (2026-12-25)
0.5.0.0까지의 화면을 새 디자인 시스템으로 모두 새로 썼다. 위 1-1의 「사이드 패널 `ProjectPanel`」 · 「연표(home) → 사건 문서(wiki)」 같은 옛 이름은 아래로 바뀌었다.

| 모듈 | 하는 일 |
| --- | --- |
| `core:designsystem` | 색 · 글자 · 폭의 역할(`Cv`), 움직임 값(`CvMotion`), 부품(버튼 · 줄 · 입력 · 막대 · 메뉴 · 시트 · 확인 창 · 알림 · 끌어서 순서 바꾸기). Material 부품은 쓰지 않는다 |
| `core:ui` | 여러 화면이 함께 쓰는 것: 얼굴과 페이지 표식, 저장 표시, 새 페이지, 휴지통의 확인 창(`Trasher`), 용어(`AppCopy`), 껍데기의 문(`Shell`) |
| `core:effects` | 종이 둘레의 빛(`light` 패키지). 셰이더 하나로 그리고 API 33 미만은 같은 식의 멈춘 그림 |
| `core:data` | 프로젝트 저장소, 휴지통, 이어 쓰기 자리(`SessionStore`), 검색 · 셈 · 백링크, 설정 |
| `core:link` | 웹과의 무선 연결. 단계는 순수한 셈(`LinkMachine`)이고 바깥(WebRTC · 소켓)은 `LinkPorts` 뒤에 있어 가짜로 시험한다 |
| `app` | 껍데기: 사이드바 · 서랍 · 사이드 보기 · 화면 전환 · 웹 연결의 판과 막대 |

- **글자 그대로 웹에도 간다**: 공통 소스는 `android.*` · `java.*`를 쓰지 않고, 안드로이드에만 있는 것은 이름이 `…Android.kt`인 파일로 뺀다. 웹 브랜치(`claude/qr-wireless-web`)는 `tools/sync-app.py`로 앱의 소스를 베껴 오고 `…Android.kt` 자리만 제 것으로 채운다.
- **지우는 길은 하나**: 화면은 직접 지우지 않고 `rememberTrasher`를 부른다. 확인 창 · 휴지통 · 되돌리기 알림이 거기 모여 있다.
- 화면이 다시 만들어지지 않으므로(접기 · 회전 · 어둡게) 폭이 바뀌어도 같은 자리의 같은 화면이 남게 짠다.

### 의존 규칙
| 모듈 | 의존해도 되는 것 | 금지 |
| --- | --- | --- |
| `feature:*:impl` | 자기 `api`, `core:*`, **다른 기능의 `api`만** | 다른 기능의 `impl` |
| `feature:*:api` | `core:model`, `core:navigation` | UI 구현 |
| `core:designsystem` | `core:model`(ThemeTokens) | `feature:*`, `core:data` |
| `core:format` | `core:model` | Android 프레임워크 (순수 JVM) |
| `app` | 전부 (조립만) | 비즈니스 로직 |

→ 예) "마인드맵에 새 노드 종류 추가" = `core:model`(타입) + `core:format`(저장) + `feature:mindmap:impl`(UI). 다른 기능은 열지 않는다.
→ 예) "디자인 시스템 교체" = `core:designsystem`만. 기능 모듈은 `CivilightTheme`·공용 컴포넌트만 쓰고 색·모양을 직접 지정하지 않는다.

## 2. 기능별 채용 출처
| 기능 | 채용 (라이선스) | 직접 만들 것 |
| --- | --- | --- |
| 적응형 내비게이션 | `ModalNavigationDrawer`, `PermanentNavigationDrawer` (Apache-2.0) | 사이드 패널 하나: 커버는 덮개(≡), 넓은 화면은 고정. 독바 없음 |
| 목록-상세 | 구조만 참고(`ListDetailPaneScaffold`, Apache-2.0) | 목록 300 + 상세 두 칸 |
| 폴더블 자세 | `currentWindowAdaptiveInfoV2()`, `collectFoldingFeaturesAsState()` | 테이블탑 분할 레이아웃 |
| 채팅형 에디터 | Jetchat `Conversation.kt` / `UserInput.kt` (Apache-2.0) 복사·각색 | 3모드 입력, 화자 선택, 스와이프 → 입력란 수정 |
| 블록 모델 | Fountain 요소 모델 (MIT 도구 참고) | Kotlin 모델 |
| 마인드맵 | KotlinFlow (MIT) 포크/벤더링, 패턴은 React Flow | 각주·분기 노드, 페이지 연결 |
| 맵 저장 | JSON Canvas 1.0 (MIT) + 사이드카 | — |
| 위키 페이지 | OC Wiki·나무위키 **구조만** 참고 | 카드·인포박스·섹션·각주 컴포넌트 |
| 테마 | DTCG 2025.10 형식, MaterialKolor (MIT) | 토큰 로더 |
| 모양·모션 | 스프링 값은 M3 · Apple 공개 자료 참고, 빛의 식은 [voice-glow](https://libraries.dev/voice)(MIT) 각색 | 종이 둘레의 빛, 테두리 빛 |

## 3. 데이터 흐름
- 단방향: `Repository(Flow) → ViewModel(UiState) → Composable`, 이벤트는 반대로.
- 프로젝트를 열면 `.cvlt`을 앱 내부 작업 폴더로 풀고, 편집은 항목 파일 단위로 즉시 저장, "저장/내보내기" 때 `.cvlt`로 묶어 원래 URI에 쓴다.
- 테마: `core:plugin` → `ThemeRepository: StateFlow<ThemeTokens>` → `CivilightTheme`. 재시작 없이 반영.

## 4. 에이전트 작업 단위
- 작업 하나 = 모듈 하나(필요하면 `core:model` 포함). 브랜치 이름 `feat/<module>-<요약>`.
- 각 모듈 루트에 `MODULE.md`(역할, 공개 API, 의존, 테스트 방법)를 둔다 → 에이전트는 이 파일과 해당 모듈만 읽고 작업.
- `core:format`·`core:plugin`은 순수 JVM 단위 테스트 필수 (파일 손상 방지).
