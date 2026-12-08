# 안드로이드 빌드 · 서명 · 프리릴리즈

2026-12-08. 사용자 요청: 「지금 그대로 안드로이드 앱을 빌드해서 프리릴리즈」, 버전 규칙 `a.b.c.d` + 코드 작성 에이전트 이름. 공식 문서 기준으로 정하고, 실제 빌드에서 확인한 것만 「확인」으로 적는다.

## 1. 버전

| 항목 | 정한 것 | 근거 |
| --- | --- | --- |
| versionName | `a.b.c.d-에이전트` 예 `0.1.0.0-Claude` | 사용자 규칙. 태그 · 파일 이름에 띄어쓰기를 쓸 수 없어 `-`로 붙임(사용자 승인) |
| versionCode | `a·10⁹ + b·10⁶ + c·10³ + d` (각 0~999) → 0.1.0.0 = 1000000 | versionCode는 양의 정수, 새 버전이 더 커야 업데이트 설치, 최댓값 2100000000(Android 문서). 1.999.999.999 < 2.1×10⁹ 이라 정식 버전까지 들어감 |
| 값 위치 | 앱 저장소 `gradle.properties`의 `civilight.version`, `civilight.agent` | 빌드 스크립트가 읽어 계산 — 한 곳만 고치면 됨 |

- a: 프리릴리즈 0 / 정식 1 · b: 중대 기능 업데이트 · c: 사소한 기능 추가, 중대 버그 · 크래시 · 오류 수정 · d: 사소한 버그 · 오류 수정.
- 에이전트 이름: Claude / Antigravity / Codex / Cursor / Grok Build / Grok Bot — **코드를 쓴 에이전트**(빌드한 에이전트와 다를 수 있음).
- SemVer(3자리)와는 다른 사용자 규칙이다. SemVer의 「앞자리 0 = 불안정」 관례만 같다.

## 2. 서명

- 공식 문서: 업데이트는 같은 키로 서명해야 덮어 설치된다. 키를 잃으면 같은 앱으로 업데이트할 수 없다(Play 앱 서명을 쓰면 업로드 키는 재설정 가능).
- 결정(사용자): **새 릴리스 키**. 키스토어와 비밀번호 파일은 두 저장소 **밖** 홈 폴더에 두고, 빌드는 `CIVILIGHT_SIGNING` 환경 변수 또는 기본 위치에서 읽는다. 공개 저장소에는 경로 · 비밀번호가 들어가지 않는다. 인증서 이름은 개인정보 없이 `CN=Civilight Pro`.
- **사용자가 키를 따로 백업해야 한다.** (잃으면 다음 버전부터 지우고 새로 설치해야 함)
- 확인: `apksigner verify --print-certs` 로 서명자 확인, `aapt dump badging`으로 versionName · versionCode 확인.

## 3. 배포 = GitHub 프리릴리즈

- `gh release create <태그> <파일> --prerelease --title … --notes-file …` (GitHub CLI 문서). 프리릴리즈 표시는 저장소의 「최신 릴리스」로 잡히지 않는다.
- 태그 `v0.1.0.0-Claude`, 첨부 `civilight-pro-0.1.0.0-Claude.apk`.
- 릴리스 노트: 들어간 것 · 빠진 것 · 확인한 기기(에뮬레이터) · 알려진 문제.

## 4. 빌드 도구 (실제 확인)

- AGP 9.4.1 · Kotlin 2.4.21 · Gradle 9.6.0 · Compose BOM 2026.12.00 · Navigation 3 1.2.2 · compileSdk 37.2 · targetSdk 37 · minSdk 29.
- AGP 9은 Kotlin을 내장해서 `kotlin-android` 플러그인을 쓰지 않는다. 순수 JVM 모듈(`core:model` · `core:format` · `core:plugin`)만 `kotlin-jvm`.
- 시스템 JDK 27은 Gradle이 지원하지 않아 Gradle이 받아 둔 JDK 21로 빌드(경로는 저장소에 넣지 않음).
- R8(축소)을 켠 릴리스 빌드로 확인한다 — 디버그에서 되던 것이 깨질 수 있다.

## 5. 채용한 출처

| 출처 | 라이선스 | 무엇에 |
| --- | --- | --- |
| [Now in Android](https://github.com/android/nowinandroid) | Apache-2.0 | 모듈 구조(core · feature api/impl) — 구조만 |
| [Jetchat](https://github.com/android/compose-samples/tree/main/Jetchat) | Apache-2.0 | 채팅형 에디터 각색(쓴 경우 파일 머리에 출처) |
| [JSON Canvas 1.0](https://jsoncanvas.org) | MIT | 노드 맵 저장 형식 |
| AndroidX · Compose · Material 3 · Navigation 3 · core-splashscreen | Apache-2.0 | 라이브러리 |
| kotlinx.serialization · kotlinx.coroutines | Apache-2.0 | 라이브러리 |

글꼴은 넣지 않았다(시스템 명조 · 고딕 사용) — 프리텐다드 · Noto Serif KR(OFL)는 다음 버전에서 검토.

## 출처

| 출처 | 발행 | 비고 |
| --- | --- | --- |
| https://developer.android.com/studio/publish/versioning | Google | versionCode · versionName |
| https://developer.android.com/studio/publish/app-signing | Google | 서명 · 키 보관 |
| https://developer.android.com/build/building-cmdline | Google | 명령줄 빌드 |
| https://developer.android.com/build/releases/agp-9-0-0-release-notes | Google | AGP 9 내장 Kotlin |
| https://developer.android.com/guide/navigation/navigation-3 | Google | Navigation 3 |
| https://developer.android.com/develop/ui/views/launch/splash-screen | Google | 시스템 스플래시 |
| https://developer.android.com/guide/topics/manifest/activity-alias-element | Google | 앱 아이콘 별칭 |
| https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository | GitHub | 릴리스 · 프리릴리즈 |
| https://cli.github.com/manual/gh_release_create | GitHub | `gh release create` |
| https://semver.org | SemVer | 비교용 |
