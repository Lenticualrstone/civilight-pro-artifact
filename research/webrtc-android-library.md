# 안드로이드 WebRTC 라이브러리 고르기(QR 무선 연결)

2026-12-10. QR 무선 연결 1단계 「연결만 해 보기」(`research/qr-wireless-edit.md` 7절)에 넣을 WebRTC를 고른 기록. 앱 저장소 브랜치 `claude/youthful-ramanujan-llu9hv`(초안 PR #7)의 `:core:link`가 쓴다.

## 고른 것: `io.github.webrtc-sdk:android` 150.7871.10

| 항목 | 값 | 출처 |
| --- | --- | --- |
| 저장소 | Maven Central(설정 추가 없음) | https://repo1.maven.org/maven2/io/github/webrtc-sdk/android/ |
| 원본 | https://github.com/webrtc-sdk/android — 구글 WebRTC(libwebrtc)를 안드로이드용으로 빌드해 올림. LiveKit 등이 씀 | POM `<scm>` |
| 라이선스 | **BSD-3-Clause**(POM 표기). 원본 WebRTC 코드도 BSD 계열 + 특허 허여(PATENTS 파일) | POM `<licenses>`, AAR 안 매니페스트 머리말 |
| 마지막 배포 | 2026-12-08(조사 이틀 전) | `maven-metadata.xml` `lastUpdated` |
| AAR 크기 | 49.3 MB(ABI 네 개 묶음) | 내려받아 잼 |
| `classes.jar` | 1.1 MB(`org.webrtc.*`) | 〃 |
| 네이티브 `libjingle_peerconnection_so.so` | arm64-v8a **12.3 MB** · armeabi-v7a 6.8 MB · x86 12.8 MB · x86_64 16.2 MB | 〃 |
| arm64 압축하면 | 약 5.9 MB(gzip -9) | 〃 |
| 권한 | 라이브러리 매니페스트에 권한 없음(minSdk 21). 우리가 `INTERNET` · `ACCESS_NETWORK_STATE`를 직접 선언 | 〃 |

### 앱 크기에 미치는 것
- 디버그 APK: ABI 네 개가 모두 들어가 약 48 MB 늘어남(AGP 기본값으로 `.so`는 압축하지 않고 넣음). 지금 디버그 APK 전체 약 124 MB.
- 릴리스: 아직 넣지 않음(디버그 전용). 넣게 되면 Play(AAB)는 기기 ABI만 내려보내므로 폴드8(arm64-v8a)은 `.so` 12.3 MB가 늘고, 내려받는 양은 압축된 약 6 MB.
- 줄이는 길(나중에, 정식으로 넣을 때 판단): APK를 직접 배포하면 `abiFilters`로 arm64-v8a만(에뮬레이터 x86_64를 못 쓰게 됨) · 또는 ABI별 APK 나누기.

## 안 고른 것

| 후보 | 이유 |
| --- | --- |
| `io.getstream:stream-webrtc-android` 1.3.10 | 래퍼 라이선스 Apache-2.0(속은 같은 WebRTC). AAR 20.6 MB로 더 작지만 마지막 배포가 2025-09-11로 1년 넘게 멈춤 — 브라우저 쪽 WebRTC(Chrome)는 계속 바뀌므로 오래된 판은 맞물림 위험이 큼. https://github.com/GetStream/webrtc-android |
| `org.webrtc:google-webrtc` | 구글 공식 배포가 오래전에 멈춤(조사 문서 7절). |
| 직접 빌드 | 맥에서 libwebrtc를 빌드하는 수고가 큼. 1단계 목적(붙는지 보기)에 맞지 않음. |

## 함께 넣은 것
- OkHttp 5.5.1(Apache-2.0, https://square.github.io/okhttp/) — MQTT over WSS 웹소켓. 앱이 쓰던 것은 없었음(처음 넣음).
- 암호는 `javax.crypto`(플랫폼 기본) — 라이브러리 없음.

## 확인 못 한 것
- 이 판의 libwebrtc가 브라우저가 숨긴 로컬 주소(`….local` mDNS 후보)를 푸는지. 같은 와이파이 직접 연결이 이것에 달렸다 — 폴드8 실기기 시험에서 「연결 시험」 화면 기록의 「웹 후보: host n(mDNS n)」과 경로(host ↔ host인지)를 보고 판단한다.
