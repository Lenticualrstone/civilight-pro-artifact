# 웹 연결과 설정 (2026-12-24)

시안 「11 설정」에 더한 화면의 근거. 방법만 참고했고 채용한 코드는 없다.

| 참고 | 무엇을 따랐나 | 확인 |
| --- | --- | --- |
| [Android 권한 요청](https://developer.android.com/training/permissions/requesting) | 권한이 왜 필요한지 먼저 알리고 취소할 길을 둠. 거절해도 막지 않고, 줄어든 부분을 그 자리에서 알림 | 원문의 해당 부분 |
| [Android 근거리 네트워크 권한](https://developer.android.com/privacy-and-security/local-network-permission) | Android 17부터 필요. 「주변 기기」 묶음 | 원문의 해당 부분 |
| [Google 코드 스캐너](https://developers.google.com/ml-kit/vision/barcode-scanning/code-scanner) | 카메라 권한 없이 스캔. 취소와 실패가 따로 옴. 스캐너를 처음 한 번 내려받을 수 있음 → 「스캐너를 받는 중」 | 원문의 해당 부분 |
| [Google 오픈소스 고지](https://developers.google.com/android/guides/opensource) | 앱에 든 라이브러리의 고지는 만든 사람의 책임 | 검색 요약 |
| [WebRTC 라이선스](https://github.com/webrtc-sdk/webrtc/blob/m137_release/LICENSE) (BSD 3-Clause) | 앱을 나눠 줄 때 저작권 표시와 전문을 함께 넣어야 함 → 줄을 누르면 전문 | 원문 |
| [OkHttp 라이선스](https://github.com/square/okhttp/blob/master/LICENSE.txt) (Apache 2.0) | 목록에 추가 | 원문 |
| [WCAG 1.4.3](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum) | 글자 대비 4.5:1 | 검색 요약 |
| [`app-icon-picker.md`](app-icon-picker.md) | 바꾸기 전 확인 창, 격자, 테두리 | 이전 조사 |

## 앱에서 찾은 것(확정 뒤에 고침)
- 연결하는 동안 취소할 길이 없다. 「웹에 연결」 줄이 눌리지 않을 뿐이다(`WebLinkSettings.kt`).
- 웹 연결 화면에 웹 버전 주소가 없다.
- 실패 문구에 `answer`, `WebRTC`, 연결 상태의 영어 이름이 그대로 나온다(`PhoneLink.kt`).
- 라이선스 목록에 WebRTC, OkHttp, 코드 스캐너가 없다(`Common.kt`).
