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
- 그다음: 쪽지 나누기/잇기 · 파일 연결(7절 3번) · 읽기 전용 · 기밀 서고 · 정식 화면 · 포그라운드 서비스. → 나누기/잇기 · 파일 연결은 2026-12-11에 초안(아래).
- 정식으로 넣을 때 APK 크기(WebRTC ABI 네 개 약 48 MB) 줄이는 방법 판단.

## 이어서 (2026-12-11) — 3단계 파일 연결 초안
요청: 맥 쪽 세션이 전함 — 맥에서 1단계 초안 빌드 · 테스트 통과(폴드8 미시험), 사용자 「일단 폰도 업데이트가 필요하니까, 둘다 진행」. 7절 3번 하나만 같은 브랜치 · PR #7에.

한 일
- `:core:link`: `LinkFiles` · `FolderLinkFiles` · `LinkPaths`(순수 규칙) · 나누기(`chunked`)/잇기(`Reassembler`) · `PhoneLink(context, files)`(서재 보내기 · put/del 저장 뒤 ack/nak · Mutex로 온 순서대로 · 보낼 칸 1MB 넘으면 쉼) · `WebRtcPeer.buffered()`.
- 「연결 시험」: 디버그 앱 저장 폴더를 넘김(가린 프로젝트는 `settings.json`의 `hiddenProjects`에서 읽음), 서재 보낸 수 · 저장 · 거절 표시.
- 확인: 클라우드 `:core:link:testDebugUnitTest :app:assembleDebug` 통과, 단위 테스트 20개(새 10개: 경로 규칙, 폴더 목록 · 원자적 쓰기 · 나쁜 경로 · 폴더 밖 링크 거절, 나누기 ↔ 잇기 왕복).
- PR #7 설명 · 조사 문서 7절 「진행」 · 패치 노트 갱신.

결정
- 거절 이유(`why`)에 `data`(base64 아님) · `write`(저장 실패)를 더함 — 웹은 `why`를 그대로 보이기만 하므로 규약을 바꾸지 않는다.
- `FolderLinkFiles`가 받지 않는 폴더(`projects/` · `notes/` · `themes/` 밖)는 `path`로 거절.

남은 일
- 맥에서 다시 빌드 · 폴드8 시험(연결 + 파일: 서재가 뜨는지 · 저장되는지 · 가린 프로젝트 · 설정이 안 가는지 · 큰 파일).
- 4번(휴대폰 읽기 전용 · 다시 읽기 알림) · 기밀 서고 · 정식 화면 · 포그라운드 서비스.

## 이어서 (2026-12-12) — 폴드8 후보 0개 진단 · 대응
요청: 맥 쪽 세션이 전함 — 폴드8(Android 17)에서 신호는 되지만 휴대폰 ICE 후보 0개(와이파이 · 데이터 모두). 진단 패치 + 원인 짐작이 되면 따로 커밋.

한 일(PR #7)
- `5a2af40` 진단: 네이티브 로그(`Logging.enableLogToDebugOutput(LS_INFO)`) · 모으기/신호/ICE 상태 · 후보 · 후보 오류 · Java 쪽 망 목록을 기록과 Logcat `CivLink`에.
- `aebb12e` 대응(추정, 따로 커밋): `GATHER_CONTINUALLY` · 미리 데우기 PeerConnection · answer 전 후보 기다리기. 근거 · 다른 가능성은 조사 문서 7절 「폴드8 실기기 시험」.
- 클라우드 빌드 · 단위 테스트 20개 통과. artifact는 `docs/qr-wireless`를 이 브랜치에 합침(7절 충돌은 두 쪽 다 살림).

남은 일: 맥에서 다시 빌드 · 폴드8 재시험 → 기록으로 원인 가르기.

## 이어서 (2026-12-12 오후) — 4–7번 초안
요청: 맥 쪽 세션이 전함 — 폴드8 재시험 성공(`aebb12e`, 데이터 4.5초 · 와이파이 3.8초 · 저장 81번 거절 0 · 서재 15개). 7절 4–7번을 차례로, 단계마다 커밋 하나 · 푸시. 모두 디버그 빌드만, 버전 올리지 않음, 다른 시안 건드리지 않음, UI 문구는 확정 시안대로, 애매하면 추측하지 말고 커밋 · 세션 기록에 질문.

한 일(PR #7, 단계마다 커밋 · 푸시)
- `ecdc949` 4번 읽기만 잠금 + 「웹에서 고치는 중」. `core:data` `WebEditLock`(+ 단위 테스트 4개).
- `f7ed1c1` 5번 기밀 서고 vaultOpen/vaultEnd/vaultClose/vaultLock(+ 경로 규칙 테스트 1개, core:link 21개).
- artifact `e903fff` 조사: 구글 코드 스캐너 약관 · 지표 전송, connectedDevice 포그라운드 서비스 조건(공식 문서 — `developers.google.com` · `support.google.com`을 이 세션 환경에 허용해 읽음).
- `aa6916c` 6번 설정 › 「웹에 연결」(QR 찍기 → 확인 시트 → 연결된 브라우저 · 끊기).
- `eecbd42` 7번 포그라운드 서비스 「웹과 연결됨 · 끊기」.
- 매번 `:core:data:testDebugUnitTest :core:link:testDebugUnitTest :app:assembleDebug` 통과, 릴리스 병합 매니페스트에 INTERNET 없음(7번 뒤 FOREGROUND_SERVICE · POST_NOTIFICATIONS · CHANGE_NETWORK_STATE도 없음), `compileReleaseKotlin` 통과.

결정
- 릴리스에서 빠지게: 화면 · 서비스 · 스캐너는 `src/debug` · `debugImplementation`. 메인 코드는 빈 연결 고리만 — `src/release`의 같은 이름 `WebLinkHooks`(빈 것), 설정은 `core:ui` `LocalWebLinkSlots`(릴리스 null), 잠금 `WebEditLock`은 `core:data`에 있지만 릴리스에는 부르는 곳이 없음.
- 잠그는 순간 쓰던 글이 버려지지 않게 「바람(wanted) → 화면을 내림 → 잠금(active)」 두 걸음.
- 휴대폰 쪽 기밀 서고 5분은 따로 세지 않음(웹이 입력 기준으로 세어 `vaultLock`) — 질문으로 남김.
- 앱 패널 바로 가기는 자리가 정해지지 않아 넣지 않음 — 질문으로 남김.

질문 — 조사 문서 7절 「4–7번 초안」에 8개(앱 패널 자리 · 브라우저 이름 · 「같은 와이파이」 · 시안에 없는 문구 · 5분 · 잠긴 동안 공유 받기 · 스캐너 못 쓰는 기기 · 정식 넣기 전 신고들).

남은 일: 맥에서 빌드 · 폴드8 확인(7절 「폴드8에서 볼 것」), 질문 답 받기, 앱 패널 바로 가기.
