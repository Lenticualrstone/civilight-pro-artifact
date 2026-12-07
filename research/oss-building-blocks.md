# 리서치 · 재사용할 오픈소스·스펙

조사일: 2026-12-07. "최근 푸시"는 GitHub 저장소 기준(릴리스 날짜 아님).
원칙: **MIT / Apache-2.0은 코드 채용 가능, GPL·Commons Clause·무라이선스는 개념만 참고.**

## 1. 노드 마인드맵
| 선택 | 라이선스 / 최근 | 쓰는 법 | 위험 |
| --- | --- | --- | --- |
| **JSON Canvas 1.0** ([jsoncanvas.org](https://jsoncanvas.org), obsidianmd/jsoncanvas) | MIT / 2026-07 | 맵 저장 형식. 노드(text/file/link/group, x/y/w/h, color), 엣지(fromSide/toSide, fromEnd/toEnd, **label**, color) | 확장 규칙 없음 → 앱 전용 정보는 **같은 id로 묶인 사이드카 JSON**에 |
| **KotlinFlow** (joaonart/KotlinFlow) | MIT / 2026-09, Maven Central | React Flow 계열 Compose 구현: 팬/줌, fitView, 엣지 라벨, 베지어/계단선, 스냅, 미니맵, 자동 배치 | 별 10개·1인 → 의존 대신 **포크/벤더링** |
| 대안: usuiat/Zoomable 위에 직접 | Apache-2.0 / 2026-12 | 제스처 층만 | 직접 작성량 많음 |
| 패턴 참고: xyflow/xyflow (React Flow) | MIT / 2026-12 | 뷰포트·핸들·연결 모델, 제어형 상태 API | 웹 전용 → 패턴만 |
- 피할 것: Martmists-GH/compose-node-editor ("BSD NON-AI" 라이선스 — AI 보조 개발과 충돌), minabox(2025-02 이후 정지).

## 2. 채팅 UI
- **Jetchat** (android/compose-samples, Apache-2.0, 2026-12): `Conversation.kt`(역방향 LazyColumn, 맨 아래로), `UserInput.kt`(선택 패널 달린 입력란 → 3모드 전환·캐릭터 선택 패널의 기반), `MessageFormatter.kt`. **복사 후 각색.**
- Stream Chat: 독점 라이선스·백엔드 종속 → 참고만.

## 3. 대본·분기 형식
| 선택 | 라이선스 | 쓰는 법 |
| --- | --- | --- |
| **Fountain** + wildwinter/screenplay-tools | MIT / 2026-11 | 요소 모델(장면 제목, 지문, 인물, 괄호, 대사, 전환, 섹션, 메모)을 Kotlin으로 이식. **유지되는 JVM 파서 없음** |
| amith153/page-one-screenwriter-android `core/Fountain.kt` | MIT / 2026-10 | 작은 Kotlin 파서 + 테스트, 출발점. betterfountain(MIT)과 대조 |
| **Yarn Spinner** | MIT / 2026-11 | `title:` 헤더 + `Name: text` 화자 줄 + `->` 선택지. 시나리오 작가에게 가장 가까움 |
| ink + blade-ink-java | MIT | 분기 실행기(선택적 "플레이 테스트" 내보내기). 화자 개념 없음 |
| Twee 3 (스펙) | 스펙 (Twine 본체는 GPL-3) | 패시지별 캔버스 위치 저장 → 노드맵과 대응, 내보내기 대상 |
- 권장: 내부 모델 = **Fountain식 요소 + Yarn식 노드**. 내보내기(Fountain/Yarn/Twee)는 범위 밖 → 나중 플러그인 후보.
- 블록 3종 대응: 대사 = Character+Dialogue, 지침 = Parenthetical/Action, 장면 = Scene Heading.

## 4. 세계관 데이터 모델 (개념만)
| 출처 | 라이선스 | 가져올 개념 |
| --- | --- | --- |
| novelWriter | GPL-3.0 | 항목 분류(NOVEL·PLOT·CHARACTER·WORLD·OBJECT·ENTITY·CUSTOM·ARCHIVE·TRASH), `manifest.json` + **문서 하나 = 파일 하나** |
| Kanka | Commons Clause (OSI 아님) | **하나의 범용 Entity** + 타입 있는 관계·언급(mention)·속성 |
| Manuskript | GPL-3.0 | 인물(POV), 플롯, 세계(트리) |

## 5. 컨테이너 파일
- 참고 스펙: EPUB OCF / ODF / **OpenRaster**.
- 규칙: `mimetype` 첫 엔트리·무압축·ASCII·줄바꿈 없음 / `manifest.json`(formatVersion, 앱 버전, 파일 목록) / `thumbnail.png`(≤256px) / 엔티티당 파일 하나 / 맵당 `.canvas` / 버전별 마이그레이션 / **임시 파일에 쓴 뒤 교체**.
- Android: SAF + `takePersistableUriPermission`. `CREATE_DOCUMENT`는 덮어쓰지 않음(같은 이름은 "name(1)"). `content://`에서는 확장자 패턴 매칭이 안 됨 → ACTION_VIEW 인텐트 필터에 독자 MIME **와** `application/zip`, `application/octet-stream`을 함께 등록하고, 연 뒤 `mimetype` 엔트리로 판별.

## 6. 테마·플러그인
| 선택 | 라이선스 | 쓰는 법 |
| --- | --- | --- |
| **DTCG 디자인 토큰 형식 2025.10** | W3C CG | 테마 파일: `$value`/`$type`/`$description`, `{참조}`, `$extensions`. 2026-09 초안은 구현 금지 표시 → 2025.10 기준 |
| **MaterialKolor** | MIT / 2026-12 | 런타임에 시드 색 → 전체 M3 ColorScheme. 테마 팩 = 시드 + 몇 개 덮어쓰기 |
| material-color-utilities | Apache-2.0 | HCT·스킴 알고리즘. Material Theme Builder는 보관(archived) → 그 JSON은 **가져오기 형식으로만** |
| Style Dictionary | Apache-2.0 | 빌드 시 기본 테마 생성(Node, 기기 밖) |
- Google Play(기기·네트워크 악용): 외부에서 dex/JAR/.so 다운로드 금지. 인터프리터 코드도 정책 위반 가능성이 없어야 함. → **데이터 전용 플러그인은 안전.** 스크립트가 꼭 필요하면 최후 수단으로 `androidx.javascriptengine`(JavaScriptSandbox, 프로세스 분리).

## 7. 모듈 구조·폴더블
- **Now in Android** (Apache-2.0): `core/{common,data,database,datastore,designsystem,domain,model,navigation,ui,testing}`, `feature/<x>/{api,impl}`, `build-logic/convention` 컨벤션 플러그인 → 그대로 채용.
- **compose-material3-adaptive** 1.3.0 stable (1.4.0-alpha03): `ListDetailPaneScaffold`(엔티티 목록), `SupportingPaneScaffold`(에디터 + 맵), `PaneExpansionState`(드래그 핸들), `adaptive-navigation3`.
- 폴더블 자세: `currentWindowAdaptiveInfoV2()`(windowSizeClass, `windowPosture.isTabletop`), `collectFoldingFeaturesAsState()`(FoldingFeature: state, orientation, isSeparating, bounds). 북 자세 = HALF_OPENED + 세로 힌지. 힌지 각도는 제공 안 됨.

## 8. 글래스(배경 블러) — 2026-12-07 추가
- **Haze** (chrisbanes/haze, Apache-2.0, v2.2.0 2026-12-02, 별 2.7k): Compose 배경 블러. `haze-blur`(블러·틴트)만 채용, `haze-glass`(굴절·하이라이트)는 광택 금지 원칙으로 제외. 저사양 대체: 불투명 틴트.

## 주요 위험
- 성숙한 Compose 노드 에디터·JVM Fountain 파서 없음 → 둘 다 직접 소유 계획.
- JSON Canvas 확장 규칙 없음, GPL·Commons Clause 코드 복사 불가, 독자 확장자 인텐트 매칭 불안정, DTCG 스펙 변동, 런타임 스크립트는 Play 정책 위험.

## 읽은 자료
jsoncanvas.org/spec/1.0 · Google Play 정책 answer/9888379 · developer.android.com(jsengine, compose-material3-adaptive 릴리스, foldables, documents-files, data-element) · designtokens.org/tr/drafts/format · openraster.org 파일 구조 · docs.yarnspinner.dev · inkle/ink WritingWithInk.md · twine-specs twee-3 · wildwinter/screenplay-tools · gh로 README·LICENSE 확인(KotlinFlow, compose-node-editor, Kanka, Stream, novelWriter storage.rst, nowinandroid, Jetchat, Manuskript)
