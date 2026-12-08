# 시안 12 · 확인할 것 — 참고안

2026-12-08. 0.1.2.0 에뮬레이터 화면을 본 사용자의 답:
- 표지 비율: 「따로 지정 가능하게 하는 것도 좋지」
- 즐겨찾기(고정 별): 「시안에 있는 건데 왜 안 만들었지?」
- 메뉴: 「길게 누르는 것 이외에도 점 3개가 있는 버튼을 눌러서 팝업으로 하는 방법도 있지. 블록 편집 기능도 마찬가지」
- 다크에서 링크를 누를 때 깔리는 옅은 면: 「시안에서 안 보여서 잘 모르겠다」
- 이어서 「일단 내가 확인해 줘야 하는 것만 시안으로 만들어서 보여 줘 봐」

## 1. 참고안 (검색 요약만 확인, 본문은 열지 않음)

| 참고안 | 요점 | 시안에서 |
| --- | --- | --- |
| Android Compose 메뉴 문서 | `IconButton`(MoreVert, 「More options」) + `DropdownMenu`가 기본 모양. 메뉴 지침은 M3 Expressive 메뉴 문서를 따른다 | 표지 · 블록의 ⋮ = 같은 모양의 팝업 메뉴 |
| Material 메뉴(1판, mdui 번역) | 메뉴는 연 항목 곁에 붙고 화면 끝에 가까우면 위치를 옮긴다 | 팝업을 ⋮ 바로 아래에 |
| Cegid 디자인 시스템(참고만) | ⋮는 「더 있는 동작」의 표시. 덜 중요하거나 지우는 동작을 넣는다 | 지우기 · 보관은 ⋮ 안에 |
| Google Drive 모바일(TechRepublic 안내, 오래된 글) | 파일 ⋮ 메뉴에서 별(즐겨찾기)을 켜고 끄며, 메인 메뉴의 「별표」에서 모아 본다 | 별은 ⋮ 메뉴에서 켜고, 사이드 패널에서 모아 본다 |
| Dropbox 도움말 · Files by Google | 별표 = 자주 쓰는 파일을 빨리 찾는 표시(「즐겨찾기」라고도 부름) | 이름은 「즐겨찾기」, 표시는 금 별 |
| Twill 토론 · UploadKit · CKBox | 사진 하나에서 쓰임마다 다른 비율로 자르고, 한 비율이 안 맞으면 그 비율만 따로 맞춘다. CKBox는 16:9 · 3:4 같은 비율 프리셋 | 표지 = 넓은 16:9 + 선반 3:4, 3:4는 따로 맞추지 않으면 가운데 자동 |

## 2. 시안의 원칙
- 길게 누르기는 그대로 두고 ⋮를 「보이는 입구」로 더한다(둘 다 같은 메뉴).
- 즐겨찾기는 새 화면 없이 ⋮ 메뉴 한 줄 + 금 별 표식 + 맨 앞 정렬 + 사이드 패널 묶음.
- 다크의 누름 면은 세 진하기를 나란히(대비는 남보라 글자 `#8FB2F2` 기준).

## 3. 2차 (사용자 답 뒤, 2026-12-08)

| 참고안 | 요점 | 시안에서 |
| --- | --- | --- |
| Android Compose 「밀어서 닫기 · 바꾸기」(SwipeToDismissBox) | 왼쪽 · 오른쪽 방향을 따로 켜고, 뒤에 드러나는 배경 칸에 동작을 그린다. 확인 뒤 되돌리기(reset)도 된다. 버튼을 열어 둔 채 머무는 「밀어서 보이기」는 Wear의 SwipeToReveal(주 동작 + 보조 동작 최대 2) | 왼쪽으로 밀면 수정 · 지우기 두 칸이 열린 채 머문다 |
| Reorderable(Calvin-LL, 오픈소스) · Compose `detectDragGesturesAfterLongPress` | 길게 누른 뒤 끌어 옮기기, 짧은 진동(LocalHapticFeedback). 길게 누르기 전에 누르기가 먼저 반응하거나 끄는 동안 물결이 남는 함정 | 길게 누르면 들리고 놓을 자리에 보라 선. 구현 때 라이선스 확인(Apache-2.0으로 알려짐, 채택 전 확인) |
| FLAG_SECURE · BiometricPrompt(가리기 제안) | FLAG_SECURE는 창 단위: 최근 앱 미리보기 · 화면 캡처 · 녹화를 막고, 나갈 때 꺼야 다음 화면이 안 막힌다. 생체 인증의 유효 시간은 앱이 직접 정해야 한다 | 가리기는 범위 밖 제안으로 기록하고 질문부터(아래 개선 노트) |

## 출처

| 출처 | 발행 | 비고 |
| --- | --- | --- |
| https://developer.android.com/develop/ui/compose/components/menu | Google | 문서 CC-BY 4.0, 검색 요약만 |
| https://www.mdui.org/en/design/1/components/menus.html | Material 1판 번역 | 검색 요약만 |
| https://composedesign.ila.cegid.com/development/components/overflow-menu/ | Cegid | 참고만, 검색 요약만 |
| https://www.techrepublic.com/article/quick-tip-star-files-on-google-drive/ | TechRepublic | 2차 출처, 검색 요약만 |
| https://help.dropbox.com/fr-ca/organize/star-doc-file-folder | Dropbox | 도움말, 검색 요약만 |
| https://9to5google.com/2024/05/06/google-files-favorites-starred/ | 9to5Google | 2차 출처, 검색 요약만 |
| https://www.github.com/area17/twill/discussions/998 | Twill | 토론, 검색 요약만 |
| https://getuploadkit.com/products/set-up-different-aspect-ratios-for-different-variants | UploadKit | 검색 요약만 |
| https://ckeditor.com/docs/ckbox/latest/features/images/editing/cropping.html | CKEditor | 문서, 검색 요약만 |
| https://developer.android.com/develop/ui/compose/touch-input/user-interactions/swipe-to-dismiss | Google | 문서 CC-BY 4.0, 검색 요약만 |
| https://developer.android.com/reference/kotlin/androidx/wear/compose/material3/SwipeToReveal.composable | Google | 문서, 검색 요약만 |
| https://www.github.com/Calvin-LL/Reorderable | Calvin-LL | 오픈소스, 라이선스 채택 전 확인, 검색 요약만 |
| https://proandroiddev.com/securing-your-android-app-in-jetpack-compose-from-flag-secure-to-keystore-encryption-8f9a8386996d | ProAndroidDev | 2차 출처, 검색 요약만 |
| https://android-developers.googleblog.com/2020/09/lockscreen-and-authentication.html | Google | 블로그, 검색 요약만 |
