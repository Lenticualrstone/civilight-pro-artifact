# Google 로그인 · 웹 버전(github.io) 연동 — 조사

2026-12-10. 사용자: 「이 앱에 Google 로그인 등을 사용하고, 이 앱을 기반으로 한 웹 버전(github.io)과 연동해서 사용해 볼 수는 없을까?」 → 세 가지 방법 설명 → 사용자: 「일단 기록. 2번이 가장 괜찮을 것 같은데. 3번은 이상적이긴 하지만 서버 유지비용 같은 게 발생할 수 있으니까.」

**상태: 진행 중(2026-12-10 사용자: 「한번 구축해볼래? 자연스럽게 이식해보는거야. 우선 웹버전부터, 그 다음에 연동시스템을 안드로이드 앱에 이식하자」).** `docs/00-scope.md`에 「웹 버전 · Google Drive 연동」 절을 더함.

## 1. 지금 앱 (코드 확인, 0.4.0.4)

- **인터넷 권한이 없다.** `AndroidManifest.xml`에는 `USE_BIOMETRIC`만 있다. 완전 오프라인 앱.
- 프로젝트 = `.cvlt`(zip 안에 JSON 항목 + `media/`). 열 때 앱 안 작업 폴더로 풀고, 저장할 때 SAF로 원래 URI에 다시 묶어 쓴다(`docs/02-architecture.md` 3절).
- `core:model` — kotlinx.serialization만 씀. Kotlin Multiplatform으로 옮기기 쉽다.
- `core:format` — `java.util.zip` · `java.io.File` · `java.nio.file.Files`에 묶여 있다. 웹에서 같이 쓰려면 zip · 파일 읽기 부분을 갈아 끼울 수 있게 나눠야 한다.

## 2. 세 가지 방법

| | 방법 | 서버 | 앱 코드 | 비고 |
| --- | --- | --- | --- | --- |
| 1 | 로그인 없이 SAF로 Drive 폴더에 `.cvlt` 저장, 웹은 파일을 직접 열기 | 없음 | 0 | 지금도 됨. 자동 동기화 없음, Drive 쪽 파일 제공 기능이 가끔 불안정 |
| **2** | **Google 로그인 + Drive API(`drive.file`)로 양쪽이 같은 파일을 읽고 씀** | **없음** | 새 모듈 + 웹 앱 | **사용자가 가장 괜찮다고 봄** |
| 3 | Firebase 로그인 + 실시간 DB | Firebase | 큼 | 실시간 · 협업까지 되지만 서버 의존 · 유지 비용 · 개인정보 부담 (사용자: 이상적이지만 비용 걱정) |

## 3. 2번에 필요한 것 (공식 문서)

### 안드로이드
- **로그인은 Credential Manager, Drive 권한은 `AuthorizationClient`로 따로 받는다.** 예전 Google Sign-In(`play-services-auth`의 GoogleSignIn)은 지원 중단 예정. Drive 권한은 사용자가 처음 동기화를 켤 때 `AuthorizationClient.authorize()`로 `DriveScopes.DRIVE_FILE`을 받고, 끊을 때 `revokeAccess()`. — 검색 요약으로 확인.
  - https://developer.android.com/identity/authorization
  - https://developer.android.com/identity/sign-in/legacy-gsi-migration
- 인터넷 권한 추가 → Play 데이터 보안 양식 고침.

### 웹 (github.io, 정적 페이지)
- **Google Identity Services 토큰 모델**(`initTokenClient` → `requestAccessToken`). 서버에 갱신 토큰을 둘 필요가 없어 정적 사이트에 맞다. 토큰 수명이 짧고 자동 갱신이 없어서, 만료되면 사용자 동작(누르기)으로 다시 받아야 한다. — 검색 요약으로 확인, 정확한 수명은 문서에서 다시 볼 것.
  - https://developers.google.com/identity/oauth2/web/guides/use-token-model
  - https://developers.google.com/identity/oauth2/web/guides/overview
- Google Cloud 콘솔에 `https://<사용자>.github.io`를 허용된 JavaScript 출처로 등록.

### Drive 권한 고르기
- **`drive.file`**: 앱이 만들었거나 사용자가 고른 파일만. **민감하지 않은 범위**라 기본 앱 확인만 거친다. 사용자 Drive에 보이는 폴더(예: 「Civilight」)에 `.cvlt`를 그대로 두면 사용자가 직접 백업 · 옮기기도 할 수 있다.
- `drive.appdata`: 숨은 앱 전용 폴더. 역시 민감하지 않음. 사용자 눈에 안 보여서 「내 파일」 느낌이 약하다.
- 안드로이드 · 웹 클라이언트를 **같은 Cloud 프로젝트**에 만들어야 서로가 만든 파일을 `drive.file`로 볼 수 있을 것으로 보인다 — **확인 필요**.
  - https://developers.google.com/workspace/drive/api/guides/api-specific-auth
  - https://developers.google.com/workspace/drive/api/guides/appdata
  - https://support.google.com/cloud/answer/13807380

## 4. 참고 앱 (서버 없이 사용자 Drive에 저장하는 웹 앱)

| 앱 | 무엇을 볼까 | 라이선스 | 확인 |
| --- | --- | --- | --- |
| **draw.io (diagrams.net)** | 「자기 저장소 가져오기」 모델 — 앱은 저장하지 않고 사용자의 Drive에 파일을 둔다. Drive 파일을 앱으로 열기 | Apache-2.0 (https://github.com/jgraph/drawio) | 공식 문서 검색 요약. 라이선스는 저장소 기준, 본문 다시 확인 필요 |
| **StackEdit** | 브라우저 IndexedDB에 작업본, 파일을 Drive에 연결하면 3분마다 동기화 + 「지금 동기화」. 서버 없는 포크(stackedit-serverless)가 정적 페이지로 돈다 | Apache-2.0 (https://github.com/benweet/stackedit) | 검색 요약 |

- draw.io: https://www.drawio.com/docs/integrations/google/google-drive-diagrams/ · https://www.drawio.com/docs/security/secure-diagramming-storage/
- StackEdit 서버 없는 포크: https://github.com/privapps/stackedit-serverless

채용 시 가져올 것: 「앱은 저장소를 갖지 않고 사용자 Drive가 원본」(draw.io), 「로컬 작업본 + 주기 동기화 + 수동 동기화 단추」(StackEdit). 코드는 아직 채용하지 않음.

## 5. 2번을 한다면 — 최소 구조 제안 (확인 전)

- **동기화 단위 = 프로젝트 `.cvlt` 한 파일.** 지금 저장 흐름(작업 폴더 → `.cvlt`로 묶기)을 그대로 두고, 묶은 결과를 SAF 대신 Drive에 올린다. 파일 형식은 바꾸지 않는다.
- **새 모듈 하나**(예: `core:sync`)에 로그인 · Drive 올리기/받기를 가둔다. 다른 기능은 「저장 대상」 공개 API만 본다.
- **충돌**: 올리기 전에 Drive 파일의 수정 시각/판 번호를 비교, 다른 기기에서 바뀌었으면 「이 기기 것 / Drive 것 / 둘 다 남기기」를 묻는다. 실시간 합치기는 하지 않는다(3번 영역).
- **켜는 곳**: 설정 › 동기화 한 줄(꺼짐이 처음 값). 로그인하지 않아도 앱은 지금처럼 다 된다.
- **가린 프로젝트**: 동기화에서 빼는 게 맞아 보인다(가림은 이 기기 설정이고 암호화가 아님) — 결정 필요.
- **웹 버전**: 처음에는 **읽기 전용 뷰어**(개요 · 위키 · 원고 읽기). `core:model` · `core:format`을 Kotlin Multiplatform으로 나눠 Compose Multiplatform(Wasm) 또는 Kotlin/JS에서 같이 쓰면 형식 읽기를 두 번 만들지 않는다. 편집은 그 뒤.

## 6. 남은 질문

- 범위를 바꿀지(동기화를 핵심 기능 밖 「선택 모듈」로 둘지).
- `drive.file`(보이는 폴더) vs `drive.appdata`(숨은 폴더).
- 웹은 뷰어만인지, 편집까지인지.
- 같은 Cloud 프로젝트에서 안드로이드 · 웹이 `drive.file` 파일을 공유하는지 실험으로 확인.

## 7. 도구 확인 (2026-12-10, 버리는 시험 프로젝트)

Kotlin 2.4.21 + Compose Multiplatform 1.13.0 + wasmJs로 빌드됨: material3 1.13.0 · navigation3-ui 1.2.0(JetBrains) · material3-adaptive 1.3.0 · material-icons-extended 1.7.3 · Skia `RuntimeEffect`(SkSL — 앱의 AGSL과 거의 같은 문법이라 `core:effects`도 옮길 길이 있음). 결과 크기: skiko.wasm 7MB + 앱 wasm 2MB.
- https://kotlinlang.org/docs/multiplatform/compose-navigation-3.html
- https://kotlinlang.org/docs/multiplatform/multiplatform-project-agp-9-migration.html (AGP 9에서는 `com.android.kotlin.multiplatform.library` 플러그인)
- https://developer.android.com/kotlin/multiplatform/plugin

## 8. 웹 이식 진행 (2026-12-10, 앱 저장소 브랜치 `claude/google-login-web-integration-6356f8`)

앱 모듈을 차례로 멀티플랫폼(안드로이드 + wasmJs)으로 바꿈: model · plugin · format · data → navigation · designsystem · brand · 기능 api → core:ui · core:effects → 기능 다섯(home · wiki · mindmap · scenario · settings) → 앱 껍데기 `:shell` → 웹 앱 `:web`.

- **나눈 방법**: 공통 코드 + 플랫폼마다 다른 부분만 `expect`/`actual`(정렬 · 날짜, 파일 열기 · 내보내기, 알림, 화면 보호, 키보드 높이, 클립보드). 안드로이드 쪽은 원래 코드 그대로.
- **웹 저장**: 안드로이드 작업 폴더와 같은 경로 · 같은 파일을 브라우저 저장소(IndexedDB)에 한 파일씩 저장. 시작할 때 다 읽어 메모리에 두고, 바뀐 파일만 다시 씀. 나중에 Drive 동기화는 이 「바뀐 파일」 알림을 그대로 받으면 됨.
- **웹 효과**: 셰이더 연출은 안드로이드 10~12와 같은 정지 그림 대체(동작 줄이기와 같은 시간). SkSL로 옮기는 것은 다음.
- **로컬 확인**(브라우저 미리보기): 새 프로젝트 만들기 · 개요 · 새 문서 시트 · 검색(한글 포함) · 원고에 블록 쓰기 → 새로고침 뒤에도 남음 · Esc 뒤로(바닥 시트 · 메뉴 닫기 포함). 배포용 빌드도 같은 화면이 뜸. 안드로이드 빌드 · 단위 시험 34개 통과.
- **아직 확인 안 함**: `.cvlt` 열기 · 내보내기(브라우저 내려받기), 테마 가져오기, 실제 한글 자판의 조합 입력(시험 도구는 글자를 바로 넣음), 깊은 화면 위 대화 상자의 Esc.
- **시안 없이 들어간 웹 전용 화면**: 알림(화면 아래 작은 글 상자) · 「불러오는 중…」 첫 화면. 둘 다 임시 — 시안 → 컨펌 대상.
- **아직 웹에 없음**: 한글 글꼴(내려받기 허락 대기 — 지금은 브라우저 대체 글꼴), 사진 색 뽑기 · 사진 자르기, 숨긴 항목 기기 인증, 앱 아이콘 바꾸기(웹엔 해당 없음 · 숨김), 셰이더 연출.
- **빌드 메모**: settings가 `FAIL_ON_PROJECT_REPOS`라 Kotlin 플러그인이 받는 Node.js · Yarn · Binaryen 주소를 settings에 직접 둠. wasm 링크 단계는 Kotlin 데몬 메모리 3g 필요. 결과 크기: 개발 빌드 45MB, 배포용 빌드 17MB(압축 전송 시 약 5MB — 앱 wasm 2.1MB + skiko 2.9MB + js 0.1MB).

## 9. 배포 (2026-12-10)

- 방법: 앱 저장소 `civilight-pro`에서 GitHub Actions로 Pages 배포(사용자 결정, 새 저장소 안 만듦). 주소 https://lenticualrstone.github.io/civilight-pro/ — `main`에 올리면 자동.
- 워크플로: `.github/workflows/web-pages.yml` (빌드 `:web:wasmJsBrowserDistribution` → `actions/upload-pages-artifact` → `actions/deploy-pages`).
  - https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
  - https://medium.com/@schott12521/deploy-kotlin-mutliplatform-wasmjs-to-github-pages-fe295d8b420f
- 첫 배포: PR #1을 `main`에 합침 → 빌드 · 배포 성공, 실제 주소에서 화면 · 한글 입력 확인. 남은 오류는 한글 글꼴 파일 404 하나(글꼴 허락 대기).
- 주의: GitHub 사용자 이름을 바꾸면 Pages 주소도 바뀌고 예전 주소는 넘겨 주지 않음 → 브라우저 저장소(출처별)와 OAuth 허용 출처가 끊김. 고정하려면 개인 도메인. https://docs.github.com/en/account-and-profile/concepts/username-changes
