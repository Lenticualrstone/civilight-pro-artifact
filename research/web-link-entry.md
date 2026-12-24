# 웹 연결의 입구와 흐름 (2026-12-25)

사용자 요청: 웹 연결이 힘듦(스캔하려면 매번 설정으로 들어가야 함), 그래서 배경 빛의 웹 연결 애니메이션도 쓸 자리가 없음 → 이를 보완하는 화면. 시안 「19 웹 연결」의 근거. 앞의 조사는 [`web-link-and-settings.md`](web-link-and-settings.md). 채용한 코드는 없다.

## 지금 앱이 힘든 까닭 (코드로 읽음)
- 접은 화면에서 **네 번 누르고 한 번 겨눈다**: 사이드바 열기 → 「웹에 연결」 → 설정의 「웹에 연결」 → 스캔 → 「연결」. 처음에는 권한 창 둘이 더 뜬다. 사이드바의 줄은 스캐너가 아니라 설정을 연다(`ProjectPanel.kt`).
- 프로젝트 안에는 입구가 없다. 홈으로 나와야 한다.
- 스캔 뒤의 확인 창은 설정 화면 안에서만 그려진다(`WebLinkSettings.kt`). 설정을 벗어나면 보이지 않는다.
- 연결하는 동안은 설정 줄의 작은 글 하나뿐이고 취소할 길이 없다. 빛을 얹을 화면이 없던 까닭. 단계 값(찾는 중 · 확인 · 연결하는 중 · 연결됨 · 끊김)은 이미 있어 그대로 쓸 수 있다(`PhoneLink.kt`).
- 이은 브라우저를 기억하지 않아 끊기면 매번 다시 스캔한다. QR은 5분, 한 번만.
- 연결의 범위는 앱의 모든 프로젝트(숨긴 것 제외)다. 한 화면이나 한 프로젝트만 잇지 않는다.

## 참고

| 참고 | 무엇을 따랐나 | 확인 |
| --- | --- | --- |
| [카카오톡 QR 로그인](https://cs.kakao.com/helps_html/1073203914?locale=ko) | 스캐너를 설정이 아니라 첫 화면의 위쪽에 둠 | 요약 |
| [WhatsApp 연결된 기기](https://faq.whatsapp.com/1317564962315842/?cms_platform=android) · [유지 기간](https://faq.whatsapp.com/378279804439436/?cms_platform=android) | 첫 화면의 메뉴에서 시작. 한 번 이으면 다시 스캔하지 않고, 안 쓰면 저절로 끊김 | 요약 |
| [Discord QR 로그인](https://support.discord.com/hc/en-us/articles/360039213771-QR-Code-Login-FAQ) | 스캔 뒤 휴대폰에서 한 번 더 승인 | 요약 |
| [Signal 연결된 기기](https://support.signal.org/hc/en-us/articles/360007320551-Linked-Devices) | 기억한 기기의 수와 기간 제한 | 요약 |
| [PairDrop 짝짓기](https://raw.githubusercontent.com/schlagmichdoch/PairDrop/master/docs/technical-documentation.md) (GPL-3.0, 문서만 읽음) | 로그인 없이 긴 비밀을 양쪽에 두고 다시 만나는 방식 | 요약 |
| [OWASP QRLjacking](https://community.owasp.org/attacks/Qrljacking) · [Signal 연결 링크 공격 사례](https://cloud.google.com/blog/topics/threat-intelligence/russia-targeting-signal-messenger) | 확인 창은 어떤 길에서도 빼지 않음. 「직접 띄운 QR이 아니면 취소」 | 요약 |
| [Google 코드 스캐너](https://developers.google.com/ml-kit/vision/barcode-scanning/code-scanner) | 스캔 화면은 시스템의 것이라 꾸밀 수 없음 → 빛은 스캔한 뒤부터 | 원문 |
| [WebKit 저장 기간](https://webkit.org/tracking-prevention/) | Safari는 7일 안 쓰면 저장한 것을 지움 → 기억이 없어지면 QR로 | 원문 |
| [Android 절전](https://developer.android.com/training/monitoring-device-state/doze-standby) · [뒤에서 서비스 시작 제한](https://developer.android.com/develop/background-work/services/fgs/restrictions-bg-start) | 휴대폰이 뒤에서 늘 기다리는 방식은 쓰지 않음 → 시작은 늘 휴대폰에서 한 번 누름 | 요약 |

## 정한 것 (시안)
- **입구**: 메인 홈의 위 막대에 「웹 연결」 하나, 프로젝트 안에서는 더 보기의 맨 위. 설정에는 연결 방법과 권한만.
- **누름 네 번 → 두 번**: 웹 연결 → 스캔 → 연결.
- **판 하나**: 어느 화면에서든 아래에서 올라오는 판에서 찾는 중 → 확인 → 연결하는 중 → 「웹에서 편집 중」이 이어짐. 연결된 뒤에는 낮은 막대로 남고, 원고에서는 읽기 전용이라 비는 입력 막대의 자리에 앉음.
- **빛의 자리**: 스캔한 뒤부터 이 판의 바닥. 찾는 동안 좌우로 훑고, 이어지는 순간 둘레를 한 번 타고, 편집 중에는 가라앉음.

## 고를 것 · 이 컴퓨터 기억
한 번 이은 브라우저를 기억하면 다음부터 **한 번 누름, 스캔 없음**. 서버 없이 가능하지만 조건이 있다.
- 앱과 웹을 함께 고쳐야 한다: 새 열쇠를 이어진 채널로 주고받아 양쪽에 두고, 연결할 때마다 바꾼다. QR의 비밀을 그대로 두지 않는다.
- 컴퓨터에서 웹 버전이 열려 있어야 한다. 웹이 휴대폰을 깨울 수는 없다.
- 웹 첫 화면의 「이 브라우저에는 남기지 않아요」와 부딪힌다 → 처음에는 꺼 두고, 켤 때만 남긴다. 공용 컴퓨터에서는 켜지 않는다.
- 휴대폰의 열쇠는 백업에서 빼고, 기억한 컴퓨터를 지울 수 있어야 하며, 30일 안 쓰면 저절로 지운다.
- 숨긴 프로젝트는 기억해도 매번 기기 잠금으로 연다.

## 앱에서 찾은 것 (확정 뒤에 고침)
- 끊긴 사이 웹에 밀린 글이 다시 이어질 때 먼저 와서, 그동안 휴대폰에서 고친 글을 덮을 수 있음(`link.js` · `PhoneLink.kt`, 코드로 읽음 · 재현 안 함). 다시 잇기를 쉽게 만들기 전에 막아야 한다.
- 두 기기의 시계가 2분 넘게 어긋나면 까닭을 알리지 않고 실패함(`RelayRoom.kt`).

## 미확인
- 기억한 컴퓨터와 다시 잇는 데 걸리는 시간과 성공률, 공개 중계가 계속 열려 있을지.
- 화면을 끈 채 오래 두었을 때, 와이파이와 모바일 데이터가 바뀔 때 연결이 버티는지.
- 폴드8 펼친 화면이 사이드바가 늘 보이는 폭인지.
