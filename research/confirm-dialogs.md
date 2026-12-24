# 확인 창: 삭제 · 복원 · 숨기기 (2026-12-25)

사용자 요청: 삭제/복원, 가리기/가리기 해제는 모두 팝업으로 다시 확인. 시안 「18 확인 창」의 근거. 방법만 참고했고 채용한 코드는 없다.
「확인」 칸이 「요약」인 것은 도구가 줄여 준 본문으로 읽은 것이라, 글자 그대로 옮기기 전에 원문 대조가 필요하다.

| 참고 | 무엇을 따랐나 | 확인 |
| --- | --- | --- |
| [Apple 사진 · 삭제한 항목 복구](https://support.apple.com/en-us/124460) | 복원에도 확인을 두는 선례. 고르기 → 복구 → 확인 | 요약 |
| [Android MediaProvider 문구](https://android.googlesource.com/platform/packages/providers/MediaProvider/+/refs/heads/main/res/values/strings.xml) | 휴지통으로 보내기 · 꺼내기 · 삭제를 모두 묻고, 여러 개는 한 문장으로 묶음 | 요약 |
| [삼성 갤러리 휴지통](https://www.samsung.com/ca/support/mobile-devices/use-the-trash-feature-of-the-gallery-app-on-your-samsung-galaxy-device/) | 「휴지통으로 이동」을 한 번 더 누름 · 30일 보관 · 모두 고르면 「모두 복원」 | 요약 |
| [NN/g 확인 창](https://www.nngroup.com/articles/confirmation-dialog/) | 버릇처럼 눌리는 것을 막는 법: 대상 이름과 결과를 적고, 예/아니요 대신 하는 일을 버튼에 적음. 되돌리기는 확인과 별개로 필요 | 요약 |
| [Apple HIG · Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts.md) | 제목 두 줄 안, 설명은 필요할 때만, 버튼은 한두 낱말의 동사, 취소는 늘 「취소」 | 원문 |
| [Material 3 · Dialogs](https://m3.material.io/components/dialogs/guidelines) · [치수](https://m3.material.io/components/dialogs/specs) · [접근성](https://m3.material.io/components/dialogs/accessibility) | 버튼 둘까지, 실행은 오른쪽. 폭 280–560, 모서리 28, 안쪽 24, 설명과 버튼 사이 24. 글자 200%에서도 제목이 보여야 함 | 원문 |
| [W3C 대화상자 패턴](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | 초점은 가장 덜 위험한 버튼(취소)부터. 닫히면 누른 자리로, 그 자리가 없으면 다음 줄로 | 원문 |
| [Compose DialogProperties](https://developer.android.com/reference/kotlin/androidx/compose/ui/window/DialogProperties) | 뒤로 가기와 바깥 누르기는 취소. 숨긴 화면의 캡처 금지는 창에도 이어짐 | 원문 |
| [Google 사진 · 잠긴 폴더](https://support.google.com/photos/answer/10694388?hl=ko) · [Apple 사진 가리기](https://support.apple.com/ko-kr/104987) | 가릴 때 어디서 안 보이는지 밝힘. 기기 화면 잠금이 먼저 있어야 함 | 요약 |
| [Fossify 갤러리](https://raw.githubusercontent.com/FossifyOrg/Gallery/main/app/src/main/res/values/strings.xml) (GPL-3.0, 문구만 읽음) | 복원도 개수를 넣어 확인 | 요약 |

반대 의견도 있다. Apple과 Material은 흔하고 되돌릴 수 있는 일에는 창을 아끼라고 한다. 이 앱은 사용자의 결정(모두 확인)을 따르고, 대신 창을 짧게 하고 색과 글로 구분한다.

## 정한 것
- **대상**: 삭제 · 영구 삭제 · 복원 · 숨기기 · 숨김 해제. 원고 블록, 관계선, 속성, 각주까지 예외 없음(`docs/00-scope.md`와 지금 앱도 블록 · 관계 · 속성 삭제에 확인을 둔다).
- **예외 둘**: 글쇠로 글자를 지우는 것, 알림의 「되돌리기」(방금 한 일을 무르는 것이라 다시 묻지 않음).
- **글**: 제목 = 「이름」 + 동작. 설명 = 결과 한두 줄(며칠 보관, 어디로 돌아감, 어디서 안 보임). 버튼 = 취소 · 제목과 같은 동작. 「확인」 「예」 「정말」 없음.
- **색**: 빨강은 삭제에만, 복원 · 숨기기 · 숨김 해제는 먹. 지금 앱의 규칙과 같다.
- **뒤**: 삭제는 알림에 되돌리기(8초), 복원은 「열기」. 숨기기 알림에는 이름도 되돌리기도 두지 않음(잠금 없이 다시 드러나는 길이 됨).
- **숨기기는 스위치가 아니다**: 스위치는 누르는 즉시 저장이라는 규격과 부딪힘 → 누르는 줄 + 창.
- 「다시 묻지 않기」 없음. 낱말을 입력하게 하는 확인도 없음.

## 지금 앱에서 확인이 없는 곳 (확정 뒤에 고침)
- 프로젝트 설정 › 분류 삭제: 묻지 않고 지우는 유일한 삭제(`ProjectSettings.kt`). 개요의 같은 동작에는 창이 있다.
- 복원 다섯 자리: 보관한 문서의 「되돌리기」(`Archive.kt`, 바로 옆이 영구 삭제), 위키 문서의 보관 해제 둘(`PageDetailScreen.kt`, 결과 안내도 없음), 서재의 보관 책장(`Library.kt`), 프로젝트 설정(`ProjectSettings.kt`).
- 선 이름을 이미 있는 선과 같게 바꾸면 묻지 않고 한쪽 선과 관계가 합쳐짐(`NodesScreen.kt`).
- 컴퓨터의 웹 화면에서 지우는 것은 휴대폰이 묻지 않고 적용함(`PhoneLink.kt`) → 웹 화면이 같은 창을 띄워야 함.

## 정하지 않은 것
- 보관함으로 이동 · 즐겨찾기 빼기 · 웹 연결 끊기에도 창을 둘지. 사용자가 말한 네 가지에 없어 그대로 두었다.

## 미확인
- Google 드라이브 · Keep · 노션 · 삼성 노트의 복원 확인 창과 복원 위치: 공식 문서에서 찾지 못함.
- Compose 기본 창에서 첫 초점이 어디로 가는지: 기기 시험 필요.
