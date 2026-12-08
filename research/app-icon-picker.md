# 앱 아이콘 고르기 · 아이콘별 스플래시 — 참고안과 기술 조사

2026-12-08. 범위 결정 「설정 › 테마 › 앱 아이콘」(`docs/00-scope.md`)의 화면 구조와 구현 방식을 정하기 위한 조사. 웹 · 공개 소스만 봤고 실기기 시험은 하지 않았다.

근거 표시: **[소스]** 공개 소스 코드에서 직접 확인 · **[공식]** 공식 문서 · 도움말 · **[3자]** 외부 기사 · **미확인** 확인 못 함 · **(추론)** 코드를 따라가 얻은 결론, 실기기 미확인.

## 1. 화면 참고안

| 앱 | 위치 · 이름 | 배치 | 고른 표시 | 누르면 | 기본값 | 스플래시 |
| --- | --- | --- | --- | --- | --- | --- |
| **Signal** (Android) [소스 · 공식] | 설정 › 모양 › 앱 아이콘 | 별도 화면. 위에 안내문(홈 화면 · 앱 서랍에만 바뀌고 알림은 기본 아이콘). **격자 2~4열**(화면 폭 · 가장 긴 이름 폭으로 계산, 글자 크면 줄어듦), 64dp 원형, 아래 이름. 12종 | 고른 아이콘이 64 → 48dp로 줄고 바깥 3dp 원 테 | **확인 대화상자**: 미리보기 + "바꾸려면 앱이 닫혀야 함, 알림은 기본 아이콘" · 확인/취소 | 첫 칸. 배지 없음 | 아이콘마다 없음(스플래시 아이콘 고정) |
| **DuckDuckGo** (Android) [소스] | 설정 › 모양 › 앱 아이콘 · 행 오른쪽에 **지금 아이콘 썸네일** | 별도 화면, **격자**(폭에 맞춰 열 수 자동), 64dp 원형, 이름 없음, **정확히 8종** | 바깥 테(2dp 선 + 2dp 간격) | **확인 대화상자** "새 아이콘을 적용할까요? 앱이 닫힐 수 있어요" · 적용/취소 | 첫 칸. 표시 없음 | 아이콘마다 없음 |
| **Firefox** (Android 147~) [소스] | 설정 › 사용자 지정 › 앱 아이콘 | **목록**(행 56dp, 썸네일 40dp) + 묶음 3개(추천 · 단색 · 그라디언트), 이름 · 부제 | 라디오 버튼 | **확인 대화상자** "앱 아이콘을 바꿀까요?" · 「아이콘 바꾸기」/취소. 앱이 닫힐 수 있음 + 홈 화면 바로가기가 지워진다는 경고. 실패하면 스낵바 | 단색 묶음 첫 칸 | 아이콘마다 없음 |
| **Telegram** (Android) [소스] | 설정 › 채팅 설정 안의 「App Icon」 칸(별도 화면 아님) | **가로 스크롤 한 줄**, 58dp 둥근 사각, 이름. 6종(3종 유료, 자물쇠) | 테 0.5 → 2dp + 강조색 | **바로 적용**, 아래 알림 띠 "앱 아이콘을 ○○(으)로 바꿨어요" | 첫 칸 | 따로 지정 안 함 |
| **Todoist** [공식] | 둘러보기 › 설정 › 앱 아이콘 | 미확인 | 미확인 | 옛 Android · 다른 런처에선 홈 화면 아이콘이 사라질 수 있다는 경고 | 로그아웃하면 기본으로 | 미확인 |
| **Discord** [공식] | 사용자 설정 › 앱 설정 › 앱 아이콘 (Nitro 전용, 기기마다 따로) | 미확인 | 미확인 | iOS는 시스템 알림. Android 미확인 | 구독이 끝나면 기본 | 미확인 |
| **Firefox** (iOS) [소스] | 설정 › 앱 아이콘 | 목록 + 섹션, 이름 | 체크 표시 | iOS 시스템 알림 | — | 해당 없음 |

공통 패턴
- 위치는 거의 모두 **설정 › 모양(테마) › 앱 아이콘**. 행에 지금 아이콘을 보여 주는 앱도 있다(DuckDuckGo).
- 8~12개는 **별도 화면 격자**(Signal · DuckDuckGo), 20개 넘으면 목록 + 묶음(Firefox), 6개 안팎은 가로 한 줄(Telegram).
- 마스크는 앱마다 **한 모양으로 통일**해 보여 준다(원 또는 둥근 사각). 사용자 런처 모양을 흉내 낸 앱은 없음.
- 격자는 **바깥 테**, 목록은 라디오 · 체크로 고른 것을 표시.
- Android는 **확인 대화상자가 다수**(Signal · DuckDuckGo · Firefox): 공통 문구는 "앱이 닫힐 수 있다". Telegram만 바로 적용 + 알림 띠.
- 기본 아이콘은 그냥 **첫 칸**. 「기본값으로 되돌리기」 버튼이나 「기본」 배지는 없었다.
- **고른 아이콘에 맞춰 스플래시를 바꾸는 앱은 찾지 못했다.** 소스를 본 Signal · DuckDuckGo · Firefox는 스플래시 아이콘이 하나로 고정.

## 2. 기술 사실

### 아이콘 바꾸기 (`activity-alias`)
- 실제 Activity 하나 + 아이콘마다 `activity-alias`, 기본만 켜 둠(Signal 구조). 바꿀 땐 **새 것을 먼저 켜고 이전 것을 끈다**(진입점 0개인 순간 방지). API 33+는 `setComponentEnabledSettings`로 한꺼번에. 앱 시작 때 켜진 진입점이 없으면 기본을 다시 켜는 복구 루틴(Signal · Telegram 모두). [소스 · 공식]
- **지금 쓰는 alias를 끄면 앱 화면(태스크)이 닫힌다.** `DONT_KILL_APP`은 프로세스만 살리고, 꺼진 컴포넌트로 시작한 태스크는 `RecentTasks`가 지운다(AOSP Android 12~main 같은 코드). → 확인 대화상자에서 "앱이 닫혀요"를 알려야 한다. (추론, AOSP 코드 기준)
- 런처 반영은 최소 1초 뒤(부팅 직후 10초, `BROADCAST_DELAY`), 그다음은 제조사마다 다름. [소스] 런처별 지연 수치는 미확인.
- 홈 화면 아이콘: AOSP Launcher3는 새 alias로 바꿔 같은 자리에 둔다(13~16). Pixel · Samsung One UI는 **미확인**(실기기 확인). [소스]
- 최근 앱 화면에 이전 아이콘이 남을 수 있다는 개발자 보고. [3자]
- 아이콘마다 적응형 아이콘(전경 · 배경 · 단색). Signal은 단색 레이어 하나를 모든 아이콘이 같이 씀. Android 16 QPR2부터는 단색이 없어도 시스템이 자동으로 테마 색을 입힘. [공식]

### 아이콘별 스플래시
- **alias는 자기 테마를 가질 수 없다**(속성: enabled · exported · icon · intentMatchingFlags · label · name · permission · targetActivity). 그래서 alias마다 `windowSplashScreenAnimatedIcon`을 다르게 줄 수 없다. [공식 · 소스]
- 움직이는 아이콘을 지정하지 않으면 시스템 스플래시는 **alias의 아이콘**을 쓴다 → 정지 화면은 코드 없이 고른 아이콘을 따라감. (추론, 실기기 미확인)
- 시스템 스플래시 애니메이션은 API 31+에서만 움직이고, 앱이 빨리 준비되면 **0.4~0.5초에서 잘린다**(끝까지 보이려면 `setKeepOnScreenCondition`). cold · warm start에만 나오고, 13+에서 알림으로 열면 아이콘 없이 단색일 수 있다. 권장 길이 1초 이하, 시작 지연 166ms 이하, 배경은 불투명 단색. 별도 스플래시 Activity는 Android 12+에서 두 번 뜨므로 쓰지 말라는 공식 권고. [공식 · 소스]
- 방법 세 가지:
  - **(가) 앱 안에서 그림**: 시스템 스플래시는 배경 + 고른 아이콘 정지 화면, 이어서 첫 화면에서 아이콘별 움직임(1초 이하)을 앱이 그림. 모든 Android 버전에서 같고, 생략 규칙(동작 줄이기 · 누르면 건너뛰기)을 앱이 정함. 위험: 시작이 최대 1초 늘고 "스플래시 두 번"처럼 보일 수 있음 → 시스템 아이콘 위치에서 그대로 이어 받아 이음매를 없앤다.
  - **(나) `SplashScreen.setSplashScreenTheme`**(API 31+): 아이콘을 바꿀 때 그 아이콘의 스플래시 테마를 저장. 가볍고 시스템과 매끄럽지만 API 26~30은 움직이지 않고, 저장 · 리소스 이름 유지는 실기기 확인 필요.
  - (다) 아이콘마다 진짜 Activity + 테마: 복잡도에 비해 얻는 게 적어 제외.

### Google Play
- 스토어 아이콘은 하나(512 × 512). 대체 아이콘을 따로 다루는 정책은 못 찾음. 다른 앱 · 브랜드를 흉내 내지 않을 것(사칭 정책). [공식]

## 3. Civilight Pro에 채용하는 것

- 위치 · 이름: 설정 › 테마 › **앱 아이콘**, 행 오른쪽에 지금 아이콘(DuckDuckGo).
- 별도 화면, **격자**, 열 수는 폭과 이름 길이로(Signal), 한 모양 마스크(원), 아래 이름(Signal — 우리 아이콘은 이름으로 구분해야 함).
- 고른 표시는 **바깥 테**(Signal · DuckDuckGo), 색은 선택 역할(바이올렛).
- 기본은 **첫 칸**, 배지 없음(모든 참고안).
- 누르면 **확인 대화상자**(Signal · DuckDuckGo · Firefox) + "앱이 닫혀요" 안내. 실패하면 스낵바(Firefox).
- 스플래시 미리보기와 아이콘별 스플래시는 참고안에 없는 **우리 쪽 추가**: 방법 (가)를 기본안으로, minSdk가 31 이상으로 정해지면 (나)를 다시 검토.
- 실기기 확인 목록: Pixel · Samsung에서 홈 화면 아이콘 자리 유지 · 앱 닫힘 · 반영 시간, alias 아이콘이 시스템 스플래시에 반영되는지, 13+ 알림으로 열 때 단색인지, **시스템 스플래시 아이콘을 투명으로 두면 바탕만 보이는지**(모션그래픽 「빈 바탕」 안의 전제, [`splash-motion-graphics.md`](splash-motion-graphics.md)).

## 출처

| 출처 | 발행 | 라이선스 · 비고 |
| --- | --- | --- |
| https://github.com/signalapp/Signal-Android (`feature/app-settings/.../appicon/`, `AndroidManifest.xml`, `values-v31/themes.xml`) | Signal | AGPL-3.0-only, 참고만 · 코드 복사 안 함 |
| https://support.signal.org/hc/en-us/articles/6325632279834 | Signal | 도움말 |
| https://github.com/duckduckgo/Android (`app/icon/ui/ChangeIconActivity.kt`, `app/icon/api/AppIconModifier.kt`) | DuckDuckGo | Apache-2.0, 참고만 |
| https://github.com/mozilla-firefox/firefox (`mobile/android/fenix/.../iconpicker/`) | Mozilla | MPL-2.0, 참고만 |
| https://github.com/mozilla-mobile/firefox-ios (`Settings/AppIconSelection/`) | Mozilla | MPL-2.0, 참고만 |
| https://bugzilla.mozilla.org/show_bug.cgi?id=1955887 | Mozilla | 버그 기록 |
| https://github.com/DrKLO/Telegram (`ui/Cells/AppIconsSelectorCell.java`, `ui/LauncherIconController.java`) | Telegram | GPL-2.0, 참고만 |
| https://todoist.com/help/articles/change-your-todoist-app-icon-OKOgdhG9 | Doist | 도움말 |
| https://support.discord.com/hc/en-us/articles/17503907209239 | Discord | 도움말 |
| https://9to5google.com/2023/09/15/discord-app-icon-nitro · https://9to5mac.com/2023/07/18/reddit-ios-app-ugly-icon | 9to5 | 3자 기사 |
| https://developer.android.com/guide/topics/manifest/activity-alias-element | Google | 공식 문서 |
| https://developer.android.com/reference/android/content/pm/PackageManager · https://developer.android.com/reference/android/content/pm/LauncherApps | Google | 공식 문서 |
| https://developer.android.com/develop/ui/views/launch/splash-screen · …/splash-screen/migrate | Google | 공식 문서 |
| https://developer.android.com/reference/kotlin/android/window/SplashScreen · https://developer.android.com/reference/kotlin/androidx/core/splashscreen/SplashScreen | Google | 공식 문서 |
| https://developer.android.com/develop/ui/views/launch/icon_design_adaptive | Google | 공식 문서 |
| https://developer.android.com/google-play/resources/icon-design-specifications · https://support.google.com/googleplay/android-developer/answer/9898842 | Google | 공식 문서 · 정책 |
| https://android.googlesource.com/platform/frameworks/base (`RecentTasks.java`, `Task.java`, `PackageManagerService.java`, `SplashscreenContentDrawer.java` 등) | AOSP | Apache-2.0, 동작 확인용 |
| https://android.googlesource.com/platform/packages/apps/Launcher3 (`model/PackageUpdatedTask.java`) | AOSP | Apache-2.0, 동작 확인용 |
| https://developer.apple.com/design/human-interface-guidelines/app-icons · `setAlternateIconName` 문서 | Apple | iOS 비교용 |
| https://xckevin.github.io/en/blog/dynamic-launcher-icon-entry-switching/ · https://blog.famapp.in/blog/change-app-icon-dynamically-in-android | 개인 · 기업 블로그 | 2차 출처(전환 순서 · 복구 루틴) |
