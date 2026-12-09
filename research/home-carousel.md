# 홈 — 가운데 물체 하나 + 좌우로 넘기는 프로젝트 (조사)

요청(2026-12-09, 코디네이터를 통해 사용자):
「홈(서재)에서, 좌우 슬라이드로 프로젝트를 바꿀 수 있으면 좋을 것 같은데, 저 유리시계가 떠있고, 좌우 스와이프하면 색상과 프로젝트 텍스트만 은은하게 바뀌는거야. 끝까지 넘겼는데도 안나오면, 그건 회색빛(빛나지 않음)이 되어 가운데 + 버튼을 띄우는거지. 뭐, 프로젝트가 많아지면 관리하기 힘들 수 있으니까, 지금의 서재 항목을 '서재'로 빼고, 새로 구축할걸 '홈'으로 만들면 되겠네.」

시안: [`design/detective-motion/`](../design/detective-motion/) 「홈 — 프로젝트 넘기기」 절. 이미지는 넣지 않았다(글로만 적음).

## 1. 비슷한 화면 — 실제 앱 · 공식 문서

| 참고안 | 확인한 것(2026-12-09) | 시안에 가져온 것 | 출처 · 라이선스 |
| --- | --- | --- | --- |
| Apple 날씨(iPhone 사용 설명서, iOS 16) | 한 곳을 보는 중에 화면을 왼쪽 · 오른쪽으로 쓸면 목록의 다른 곳으로 넘어간다. 오른쪽 아래 「즐겨찾는 위치」 버튼으로 목록을 열어 고르고, 추가 · 길게 눌러 순서 바꾸기는 목록에서 한다 | **넘기기는 홈, 관리는 서재.** 한 장씩 넘기는 화면과 「목록 · 추가 · 정리」 화면을 나누는 구조가 사용자 말(「관리하기 힘들 수 있으니 서재로 빼고」)과 같다. 홈에서 서재로 가는 버튼을 늘 보이게 둔다 | https://support.apple.com/guide/iphone/check-the-weather-in-other-locations-ipha39110aad/16.0/ios/16.0 · Apple 도움말(설명만 인용) |
| iOS 16 잠금 화면 모음(MacRumors 사용법 글) | 잠금 화면 모음에서 「파란 + 단추를 누르거나, 왼쪽으로 끝까지 쓸어 「새로 추가」를 누른다」 | **끝 다음 칸 = 「새로 만들기」.** 마지막 프로젝트 다음에 + 칸을 둔다. 사용자 말과 같은 자리 | https://www.macrumors.com/how-to/create-a-new-lock-screen-ios/ · 기사(설명만) |
| YouTube Music · Spotify 지금 재생(기사 · 커뮤니티) | 앨범 그림을 좌우로 쓸면 곡이 바뀐다. Spotify는 공식 도움말이 없고 사용자 글에서 방향이 엇갈리며, **Android 뒤로 가기 제스처가 막대 쓸기로 잡혀 곡이 넘어간 사례**가 있다 | 가운데 그림은 그대로 두고 그 위를 쓸어 「항목」을 바꾸는 손동작. 그리고 **화면 가장자리는 피한다** — 쓸기 영역을 시스템 제스처 영역(좌우 가장자리) 안쪽으로, 화살표 단추를 함께 | https://www.androidpolice.com/2020/06/24/youtube-music-now-lets-you-swipe-on-album-artwork-to-change-songs/ (기사) · https://community.spotify.com/t5/Desktop-Windows/Swipe-and-next-previous-song-are-broken-on-iOS/td-p/5229382 (사용자 글, 공식 아님) |
| Jetpack Compose `HorizontalPager` 문서 | 기본은 한 번에 한 쪽만 넘어감, `currentPage` · `settledPage` · `targetPage`, **`currentPageOffsetFraction`으로 쪽 사이 거리만큼 투명도 등을 바꾸는 예**, 점 표시는 직접 그림 | 앱에서는 쪽을 실제로 밀지 않고(사용자: 「색상과 텍스트만」) `HorizontalPager`의 상태만 쓴다 — 쪽 내용은 비워 두고 `currentPage + currentPageOffsetFraction`(실수 위치)로 글자 교차 페이드 · 빛 색 보간을 그림. 놓으면 기본 스냅(한 쪽) | https://developer.android.com/develop/ui/compose/layouts/pager · 문서 CC BY 4.0, 코드 Apache-2.0 |
| Material Components Android 「Carousel」 문서 | 여러 장 훑기(multi-browse) · 히어로 · 꽉 찬 화면(full-screen, 한 번에 한 장) · 담기지 않음(uncontained) 넷. 꽉 찬 화면은 한 항목만 채움 | 홈은 「꽉 찬 화면 · 한 장」 쪽. 여러 장을 옆에 보이게 하는 히어로 · 여러 장 훑기는 쓰지 않는다(가운데 모래시계 하나만 두라는 요청) | https://github.com/material-components/material-components-android/blob/master/docs/components/Carousel.md · Apache-2.0 |

## 2. 접근성 — 쓸기만으로 두지 않기

| 자료 | 요점 | 시안에서 |
| --- | --- | --- |
| WCAG 2.2 이해 문서 2.5.1 「포인터 제스처」(수준 A) | 쓸기 같은 경로 제스처로 하는 일은 **한 점 조작(누르기)으로도** 되어야 한다. 캐러셀 예: 쓸기는 두고 가장자리에 앞 · 뒤 단추를 둔다. 키보드만 되는 것으로는 부족 | 모래시계 양옆 **‹ › 단추**(48dp 누름 영역). 점 표시는 누름 대상이 아님(작아서) — 위치만 알림 |
| Compose 「Semantics」 문서 — Custom actions | 쓸어서 지우기 같은 복잡한 제스처는 `customActions`로 TalkBack 동작 메뉴에 올린다. `collectionInfo` · `collectionItemInfo`로 몇 번째인지, `liveRegion`(Polite)으로 바뀐 내용을 알림(자주 바뀌는 값엔 쓰지 말 것) | 모래시계 · 이름 묶음 하나에 동작 셋 「다음 프로젝트」 · 「이전 프로젝트」 · 「열기」. 읽는 말 「유리등 항로, 4개 가운데 1번째, 두 번 눌러 열기」. 넘긴 뒤(놓은 뒤 한 번) 이름만 Polite로 알림 |

출처: https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html (W3C 문서 라이선스) · https://developer.android.com/develop/ui/compose/accessibility/semantics (문서 CC BY 4.0)

## 3. 정한 것(시안 · 컨펌 대기)

- **홈 = 앱의 첫 화면.** 가운데 6판 빛나는 수정 모래시계(실시간 렌더 · 기울기 따라감)가 떠 있고, 좌우로 넘기면 **빛 색 · 이름 · 한 줄 소개만** 은은하게 바뀐다. 모래시계는 제자리(쪽 밀기 없음).
- **빛 색 = 프로젝트 표지 바탕색**(아이콘 + 바탕색 표지에서 고른 색, `docs/00-scope.md` 「표지 · 프로필 그림」). 사진 표지면 가장 가까운 강조색 하나로. 색 후보는 탐정 테마 강조 계열 다크 값(남보라 `#8FB2F2` · 보라 발광 `#8F72E6` · 금 `#C2AE98` · 라일락 `#BDB6CF` · 은 `#ADB0B7`) — 빛은 늘 어두운 무대 위라 다크 값을 쓴다. 두 색 사이는 **밝기를 1로 맞춘 RGB 선형 보간**(셰이더 `TN()`이 원래 밝기를 지키고 색만 바꿈) — 넘기는 도중에 빛이 어두워지지 않는다.
- **끝 다음 칸 = 회색 + 칸.** 빛이 꺼지고(굳은 은회색 수은 · 모래 멈춤 · 빛줄기 · 먼지 없음) 모래시계 가운데에 + 단추. 프로젝트가 없으면 처음부터 이 칸.
- **순서 = 최근 수정순**(서재 「이어 쓰기」와 같은 기준). 보관 · 기밀 서고 프로젝트는 홈에 나오지 않는다.
- **열기 = 모래시계를 누르거나 「이어 쓰기」** (배치마다 다름 — 시안 표). **서재로** = 사이드 패널 + 홈 안의 서재 단추 하나.
- 홈의 이름(용어 셋마다)은 제안만 — 시안 표.

## 3-2. 전체 화면(엣지 투 엣지) — 사용자 추가 요청(2026-12-09)

사용자: 「그 홈화면 말인데, 세이브마진 없이 전역으로 확장해도 안되려나? 그래도 멋있을 것 같은데.」

- **G28 Android 개발자 문서 「Window insets」(Compose)** — https://developer.android.com/develop/ui/compose/system/insets · 문서 CC BY 4.0, 예제 코드 Apache-2.0.
  - Android 15(API 35)를 대상으로 하면 엣지 투 엣지가 강제된다 — 앱이 시스템 바 · 카메라 구멍 아래까지 그린다. 그래서 홈 전체 화면은 「추가 작업」이 아니라 어차피 할 인셋 처리의 한 경우.
  - `WindowInsets.safeDrawing` = 시스템 UI 아래에 그리면 안 되는 내용(글자 · 단추)에. `safeGestures` = 캐러셀 · 시트처럼 손동작이 있는 내용이 시스템 손동작과 부딪히지 않게. `displayCutout` = 노치 · 펀치홀. `systemBarsIgnoringVisibility` = 몰입 모드로 바를 숨겨도 자리를 알 때.
  - `safeContent` = `safeDrawing` + `safeGestures`(겹침도 손동작 부딪힘도 없게). 둥근 모서리는 인셋 종류에 없다 → 최소 여백을 따로 둔다.
  - 채용: 무대(캔버스)만 인셋 없이 `fillMaxSize`, 글자 · 단추 열은 `windowInsetsPadding(WindowInsets.safeContent)` + 최소 여백 16dp, 넘기기 쓸기 영역은 `safeGestures` 안쪽(옆 가장자리 뒤로 가기에 양보).
- **G29 Android 개발자 문서 「Hide system bars for immersive mode」** — https://developer.android.com/develop/ui/views/layout/immersive · 문서 CC BY 4.0, 예제 코드 Apache-2.0.
  - `WindowCompat.getInsetsController(window, window.decorView)` → `hide(WindowInsetsCompat.Type.systemBars())`. `BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE` = 가장자리에서 쓸면 바가 잠깐 내용 위에 겹쳐 나왔다가 스스로 사라짐.
  - 문서는 몰입 모드를 영상 · 게임 · 책처럼 화면을 넓게 쓰는 것 이상의 이득이 있을 때만 쓰라고 한다(알림 확인 등이 불편해짐) → 앱 첫 화면인 홈에는 (ㄱ)을 추천하는 근거.
- 비슷한 실제 화면(말로만): 날씨 앱 · 잠금 화면 · 음악 앱 전체 화면 재생처럼 배경 그림이 상태 표시줄 아래까지 가고 시계 · 글자만 안전 영역에 있는 구성(G22 · G23 · G24와 같은 사례).
- 결정 제안: (ㄱ) 투명 시스템 바(시계 · 배터리는 보임, 아이콘 색은 무대 밝기에 맞춤) 추천. (ㄴ) 몰입 모드는 앱 첫 화면으로는 낯섦. 라이트 테마는 ① 홈만 늘 먹 무대(규칙 예외 — 반대 색 면 두 곳까지) 추천, ② 밝은 무대는 빛이 약해짐.
- 성능: 가장자리까지 그리면 픽셀이 늘어(카드 무대 11만 px 대비 커버 16만 · 약 1.45배, 펼침 23만 · 약 2.1배 — 상한 값) 픽셀 상한 + 60fps. 이 데스크톱 잰 값 커버 8.8ms · 펼침 9.5ms · 카드 8.4ms(16.7ms 안).

## 4. 남은 것
- 120Hz 폰에서 모래시계(60fps)와 손가락을 따라가는 글자 · 색(120fps)이 어긋나 보이지 않는지 — 앱에 넣은 뒤 실제 기기로.
- 프로젝트가 20개를 넘으면 점 표시가 길어진다 → 점은 최대 7개(가운데 창 이동)로, 그 이상은 「3 / 24」 숫자.
