# 2026-12-10 · QR 무선 연결 안드로이드 1단계 초안(연결만 해 보기)

## 요청
앞 세션에서 넘긴 일: main(0.4.0.4)에서 새 브랜치를 갈라 「연결만 해 보기」 1단계 초안. 단독 모듈 `:core:link`(앱 자료형을 모름)에 웹 `link.js`와 같은 규약(최소 MQTT 3.1.1 · HKDF-SHA256 → AES-256-GCM · join → offer → answer · WebRTC 데이터 채널 `civ` · 4초 ping/15초 끊김) + 숨은 개발 화면(QR 글 붙여넣기 → 연결 → 채널 열림 · 왕복 시간). 파일 · 잠금 · 기밀 서고 · 정식 화면 · 포그라운드 서비스 · 버전 올림 · 릴리스는 하지 않음.

## 한 일
- 앱 저장소 브랜치 `claude/youthful-ramanujan-llu9hv`, 초안 PR #7.
  - `:core:link`: `LinkCode` · `NoteKey`(HKDF/AES-GCM) · `MqttCodec`/`MqttRelay`(OkHttp 웹소켓) · `RelayRoom`(중계 둘, 겹친 · 2분 넘은 쪽지 버림) · `WebRtcPeer` · `PhoneLink`(단계 · 시간 제한 · ping/pong). 연결 시험이라 웹 `ready`에는 빈 서재, `put`/`del`은 `nak`.
  - 디버그 전용 「연결 시험」 화면(`app/src/debug` `LinkLabActivity`, adb로 엶) — 기존 「연출 확인」과 같은 방식.
  - 인터넷 권한: 모듈 매니페스트에 선언, 앱은 `debugImplementation` → 디버그 빌드에만. 릴리스 병합 매니페스트에 `INTERNET` 없음 확인.
- 확인: `:app:assembleDebug` 통과, 단위 테스트 10개 통과. 규약 예시 코드의 열쇠 · 봉한 쪽지를 Node 22 Web Crypto로 `link.js`와 같은 호출을 돌려 만들고, Kotlin 쪽이 바이트까지 같게 열고 · 봉함을 확인.
- 이 저장소(브랜치 `docs/qr-wireless-android`, `docs/qr-wireless` 위): `research/webrtc-android-library.md`(라이브러리 · 라이선스 · 크기), 조사 문서 7절에 초안 있음 표시, 패치 노트 한 줄.
- 클라우드 빌드 환경: SDK · `google()` 저장소가 있는 호스트가 막혀 있어, 이 두 저장소용 개인 환경 「Civilight Pro (Android)」를 만들어(사용자 승인) 그 호스트만 더 허용.

## 결정
- 단독 모듈 / 멀티플랫폼은 사용자 결정 전 → 되돌리기 쉬운 단독 모듈 쪽으로 초안(앞 세션 지시).
- WebRTC: `io.github.webrtc-sdk:android` 150.7871.10(BSD-3). `stream-webrtc-android`는 1년 넘게 배포가 멈춰 뺌.

## 남은 일
- **맥에서 빌드해 폴드8로 실제 연결 확인**: 같은 와이파이 · 휴대폰 데이터 둘 다, 열림 · 걸린 시간 · 경로 · 왕복 시간 기록. 같은 와이파이에서 안 붙으면 기록의 「웹 후보 mDNS」를 보고 판단.
- 그다음: 쪽지 나누기/잇기 · 파일 연결(7절 3번) · 읽기 전용 · 기밀 서고 · 정식 화면 · 포그라운드 서비스.
- 정식으로 넣을 때 APK 크기(WebRTC ABI 네 개 약 48 MB) 줄이는 방법 판단.
