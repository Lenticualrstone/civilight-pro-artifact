# QR 무선 연결: 웹에서 휴대폰 파일을 바로 고치기

2026-12-10. 사용자 제안: 웹에서 QR을 띄우고, 스마트폰으로 인식해 무선으로 연결한 뒤, 스마트폰의 파일을 웹에서 바로 편집한다.
같은 날 Google 로그인 · Drive 동기화는 기각했다(앱 main은 0.4.0.4 상태). 이 방식은 계정도 서버 저장도 없이 휴대폰을 원본으로 둔다.

## 1. 실제 앱 사례

### WhatsApp 웹 · 데스크톱(연결된 기기)
- 웹(새 기기)이 QR을 띄우고, 휴대폰이 설정 › 연결된 기기 › 기기 연결에서 찍는다. QR에는 새 기기의 공개 키와 일회용 연결 비밀이 들어 있고, 그 비밀은 서버로 보내지 않는다. 연결 뒤에는 기기끼리 종단 간 암호화.
- QR이 어려운 사람을 위해 「휴대폰 번호 → 일회용 코드」 연결도 있다.
- 위험: 남의 QR을 찍게 하는 공격이 알려져 있다. 그래서 휴대폰에서 연결된 기기 목록을 보고 끊을 수 있게 한다.
  - https://engineering.fb.com/2021/07/14/security/whatsapp-multi-device/
  - https://www.whatsapp.com/security/WhatsApp-Security-Whitepaper.pdf
  - https://spies.engr.tamu.edu/wp-content/uploads/sites/239/2025/04/On-the-Security-of-E2EE-Device-Linking-Protocols.pdf

### AirDroid 웹
- web.airdroid.com이 QR을 띄우고 휴대폰 앱이 찍으면 바로 연결된다. 같은 와이파이면 「LAN 연결」, 다른 망이면 「원격 연결」로 바뀌고 화면에 지금 방식을 표시한다. 연결되면 브라우저에서 휴대폰 파일을 본다.
  - https://www.airdroid.com/file-transfer/how-to-use-airdroid-web/
  - https://help.airdroid.com/hc/articles/360008018253

**배울 것:** 웹이 QR을 띄우고 휴대폰이 찍는 방향(우리 제안과 같음), 휴대폰 쪽 입구는 설정 안 「연결된 기기」, 연결 방식(같은 와이파이 · 원격) 표시, 휴대폰에서 언제든 끊기.

## 2. 기술 방안

### QR은 한 방향뿐 — 처음 서로 찾을 때 다리가 필요
휴대폰은 QR을 읽어 웹을 알지만 웹은 휴대폰을 모른다. 처음 연결 정보(SDP)를 돌려줄 길이 필요하다.

| 방안 | 내용 | 판단 |
| --- | --- | --- |
| **가. WebRTC + 공개 신호 중계 (추천)** | QR = 일회용 방 번호 + 비밀. 양쪽이 공개 중계(Nostr 릴레이 · MQTT 브로커 등)에서 암호화된 연결 정보만 주고받고, 그 뒤는 WebRTC 데이터 채널로 직접 통신. | 우리 서버 없음. 파일 내용은 중계를 지나지 않음(DTLS 암호화). 같은 와이파이는 거의 확실, 다른 망은 STUN으로 대부분 · 일부 NAT는 실패(TURN 없이). |
| 나. 휴대폰이 와이파이 안 작은 서버 | 앱이 LAN에서 서버를 열고 웹이 휴대폰 주소로 접속. | Chrome 142+ 「로컬 네트워크 접근」 허용 + `targetAddressSpace: "local"`이면 https 페이지에서 http 로컬 요청이 허용됨. Chrome 계열만, 휴대폰 주소를 웹에 알릴 방법이 따로 필요. 예비안. |
| 다. QR 양방향 | 웹 QR → 휴대폰, 휴대폰 QR → 노트북 카메라. | 중계 전혀 없음. 번거롭고 노트북 카메라 필요. |

- 공개 중계를 쓰는 라이브러리 예: Trystero(웹). 신호는 처음 찾기에만 쓰고 이후 데이터는 직접. 신호 내용은 앱 id · 방 id로 만든 키로 암호화, 비밀번호를 더하면 중계 운영자도 못 읽음. 기본 전략 Nostr, MQTT · BitTorrent 등도 있음. 스스로 중계를 둘 수도 있음.
  - https://github.com/dmotz/trystero
- SDP는 QR에 그대로 넣기엔 크다(수천 자). 그래서 QR에는 방 번호 · 비밀만 넣는다.
  - https://docs.vdo.ninja/guides/serverless-connections · https://magarcia.github.io/qwbp/spec.html
- Chrome 로컬 네트워크 접근(나안 근거):
  - https://developer.chrome.com/blog/local-network-access · https://developer.chrome.com/docs/modern-web-guidance/guides/security/local-network-access

### 안드로이드 쪽
- QR 읽기: Google 코드 스캐너 — 앱에 카메라 권한이 필요 없다(Play 서비스가 찍고 결과만 넘김), 기기에서만 처리.
  - https://developers.google.com/ml-kit/code-scanner
- WebRTC: 안드로이드용 WebRTC 라이브러리(수 MB)를 넣는다. 신호 중계는 Kotlin으로 같은 규약(예: Nostr 릴레이 웹소켓)을 구현하거나 웹과 같은 중계를 쓴다.
- 연결을 백그라운드에서 유지: Android 14부터 포그라운드 서비스 종류 선언 필수(`connectedDevice` 또는 `dataSync` + 권한, Play Console 신고). 알림 막대에 「웹과 연결됨」. `connectedDevice`의 실행 조건 · `dataSync`의 시간 제한은 구현 전에 다시 확인.
  - https://developer.android.com/develop/background-work/services/fgs/service-types

## 3. 제안 (확인 전)
- 방식: 가안(WebRTC + 공개 신호 중계), 같은 와이파이 우선. 다른 망에서 안 붙으면 「같은 와이파이에서 다시 시도」로 안내.
- 원본은 휴대폰 하나. 웹은 연결된 동안만 휴대폰 파일을 열어 고치는 창. 고친 내용은 바로 휴대폰에 저장.
- 연결 중 휴대폰은 「웹에서 고치는 중」 화면(읽기만) — 같은 문서를 양쪽에서 동시에 고치는 충돌을 막는다.
- 보안: QR은 몇 분 뒤 만료 · 한 번만. 휴대폰에서 「이 브라우저와 연결할까요?」를 한 번 더 확인. 휴대폰에서 언제든 끊기.
- 앱 입구: 설정 › 「웹에 연결」(WhatsApp 「연결된 기기」 위치를 따름) + 앱 패널 바로 가기.
- 기밀 서고(가린 프로젝트): 휴대폰에서 기기 인증으로 풀면 연결된 웹에도 보임, 웹 사용 기준 5분 · 휴대폰 잠금 · 연결 끊김에 다시 잠김. 웹은 화면 캡처를 막을 수 없으므로(안드로이드 FLAG_SECURE에 해당하는 것이 브라우저에 없음) 안내 문구를 둔다. — 사용자 결정(가안), 2026-12-10.
- 웹의 브라우저 저장: **연결 전용**으로 확정(2026-12-10, 아래 5절).

## 4. 구현 전제
- 웹 코드는 앱 main에서 되돌려 뺐다(앱 PR #5). 만들기로 하면 웹 이식(PR #1 · #2 · #4)을 되살린 뒤 붙인다.
- 범위: `docs/00-scope.md`에 「웹에서 휴대폰 파일 고치기」 절을 넣었다(2026-12-10 확정).

## 5. 만든 것 — 웹 시험판 (2026-12-10, 앱 저장소 브랜치 `claude/qr-wireless-web`, main 반영 · 배포 안 함)
사용자 「제작하고」. 결정할 것 1–3은 답을 받지 않아 **추천안으로 두고** 만들었다: ① 연결 전용(브라우저 서재는 지우지 않고 화면에서만 뺌 — 되돌릴 수 있음) ② 공개 중계 + WebRTC ③ 휴대폰 입구는 안드로이드 차례.
- **확정**(2026-12-10, 사용자 「추천안대로 확정」): 시안 9판과 결정 1–3을 추천안 그대로 확정 — ① 연결 전용 ② 공개 중계 + WebRTC ③ 설정 › 웹에 연결 + 앱 패널 바로 가기.

- 앱 main(0.4.0.4)은 건드리지 않았다. 브랜치는 되돌리기 전 커밋(웹 이식 PR #1 · #2 · #4가 있는 상태)에서 시작.
- 연결 층 `web/src/wasmJsMain/resources/link.js` — 외부 라이브러리 없이 직접 씀(아래 규약).
- QR 그리기 `QrCode.kt` — 바이트 방식 · 오류 정정 M · 버전 1–9. 연결 코드(44자)는 버전 4(33칸). 브라우저 BarcodeDetector로 읽어 원문과 같음을 확인.
- 공개 중계 시험(이 맥 · 2026-12-10): `wss://broker.emqx.io:8084/mqtt` 1.2초 · `wss://broker.hivemq.com:8884/mqtt` 1.3초 연결됨, `wss://test.mosquitto.org:8081`은 시간 초과 → 앞의 둘을 함께 쓴다(하나만 붙어도 됨). 둘 다 계정 없이 쓰는 공개 시험용 브로커라 **언제든 막힐 수 있다** — 막히면 다른 중계를 추가하거나 자체 중계를 둔다.
- STUN: `stun:stun.l.google.com:19302`(Google). 공유기 넘어 연결할 때 바깥 주소를 알아내는 데만 쓴다. 파일은 지나가지 않지만 Google이 접속 주소를 보게 된다.
- 시험(브라우저 탭 둘, 한쪽은 휴대폰 역할 `web/tools/phone-sim.html`): 연결 · 서재 받기 · 고친 파일 저장 확인(ack) · 설정 파일 거절(nak) · 큰 파일 나눠 보내기(20만 자) · 기밀 서고 열기 · 웹/휴대폰 양쪽에서 잠그기 · 휴대폰이 갑자기 사라짐(15초 뒤 끊김 화면, 닿지 않은 파일 표시) · 다시 연결하면 닿지 않은 것을 먼저 보낸 뒤 서재 받기 · 좁은 화면 연결 띠 · 웹에서 끊기.
- **증명하지 못한 것**: 탭 둘은 같은 기기 · 같은 브라우저라 규약만 증명한다. 실제 휴대폰과 노트북이 같은 와이파이에서 붙는지(브라우저는 mDNS로 로컬 주소를 숨김 — 안드로이드 WebRTC가 이를 풀어야 함), 다른 망에서 STUN만으로 붙는 비율은 **실제 휴대폰을 붙여 봐야** 안다. 그 전에는 「동작한다」고 하지 않는다.
- 시안과 다른 점: 기밀 서고는 시안처럼 사이드바에 남은 시간이 보이는 칸이 아니라, 앱의 기존 「기밀 서고」 화면을 그대로 쓰고 안내 문구만 웹용으로 바꿨다(「웹에서는 화면 캡처를 막지 못해요」). 시안 9가 확정됐으므로 main에 넣기 전에 시안대로(사이드바 남은 시간 · 지금 잠그기) 맞춘다.
- 사이드바 아래 칸: 「Google 드라이브 연결은 준비 중이에요」 문구를 지우고 연결 칸(휴대폰 이름 · 저장 상태 · 기밀 서고 잠그기 · 연결 끊기)으로 바꿈.

### main에 넣기 전에 고칠 것 · 확인 못 한 것
- 연결 중 멈춤: 20초 안에 채널이 안 열리거나 실패하면 새 코드 + 「같은 와이파이에서 다시 찍어 주세요」(고침). 휴대폰 쪽도 30초 무응답 · 50초 미연결이면 알림.
- 끊김 화면은 기밀 서고 파일의 경로를 보이지 않고 개수만(고침). 웹 설정에서 `hiddenProjects` · 가린 `lastProjectId` · `homeOrder` 속 가린 id는 저장하지 않음(고침).
- 시험용 값(`CivLink.debug`)은 주소에 `?linkdebug`가 있을 때만(고침).
- 웹에서 「기밀로 숨기기 · 기밀 해제」는 막음 — 「휴대폰에서 해 주세요」(웹 설정은 휴대폰에 닿지 않으므로, 2026-12-11 고침).
- 웹 기밀 서고를 확정 시안 9대로(2026-12-11 고침): 닫혀 있으면 사이드바에 칸 자체가 없고, 휴대폰에서 열면 금 머리 「기밀 서고 · 열림 4:59」 · 가린 프로젝트 · 캡처 안내 · 「지금 잠그기」. 웹에서는 따로 인증하지 않고 바로 열린다(휴대폰 인증으로 대신). 프로젝트 안에서도 남은 시간 · 지금 잠그기.
- 5분 무사용 잠금은 웹 연결 쪽 보통 타이머가 센다 — 탭이 뒤에 있어 화면이 멈춰도 잠그고 휴대폰에 알린다. 시험(2026-12-11): 기밀 서고 프로젝트 안에서 탭을 뒤로 보내고 5분 → 휴대폰 역할 쪽에 「잠금(웹에서)」, 돌아오니 「잠겼어요」 안내.
- 시안 9와 다른 점: 시안은 열린 문서 자리가 「잠겼어요」로 바뀌지만, 시험판은 서재로 돌아가며 안내 창을 띄운다. 또 휴대폰에서 기밀 서고를 열거나 잠그면 웹이 서재를 새로 띄워 보던 화면이 서재로 돌아간다(그대로 두려면 앱 저장소를 다시 띄우지 않고 파일만 더하고 빼야 함 — 나중에).
- **확인 못 함**: 5분마다 새 코드.

### QR 만들기 출처
- ISO/IEC 18004(QR 표준)의 구조, Project Nayuki 「QR Code generator library」 설명(MIT, https://www.nayuki.io/page/qr-code-generator-library)을 따라 Kotlin으로 다시 씀(코드 복사 아님). 마스크 고르기 벌점은 셋(같은 색 줄 · 2×2 · 흑백 비율)만 — 표준의 넷째(찾기 무늬 닮은 꼴)는 뺐다. 어느 마스크든 표준에 맞는 QR이라 읽기에는 지장 없다.
- 다른 길(쓰지 않음, Gradle 내려받기 필요): `io.github.goquati:qr`(MIT, wasm 지원) · QRose(MIT, Compose). 나중에 바꿔도 된다.

## 6. 규약 (웹 ↔ 휴대폰) — 안드로이드는 이것만 맞추면 된다
### QR
`CVL1.<방 12바이트 base64url>.<비밀 16바이트 base64url>` — 예: `CVL1.qMBgdb70AIEtqVh4.fNW8uOaiuyUHlLL9k0ievQ`. 5분마다 새로, 한 번 들어오면 그 방은 닫는다.

### 처음 찾기(중계)
- MQTT 3.1.1, QoS 0, 주제 `civilight/link/v1/<방 hex>`. 웹 · 휴대폰 모두 중계 둘에 붙고 같은 쪽지를 둘 다에 보낸다(받는 쪽은 `id`로 한 번만).
- 쪽지 = `IV(12) ‖ AES-256-GCM(JSON)`, 열쇠 = HKDF-SHA256(비밀, salt = 방 바이트, info = `civilight-link-v1`). 못 여는 쪽지 · 2분 넘은 쪽지는 버린다.
- JSON 공통: `from`(`web`|`phone`), `id`(무작위), `ts`(밀리초).
  1. 휴대폰 → `{t:"join", peer, device}` (2초마다, 응답 올 때까지 최대 30초)
  2. 웹 → `{t:"offer", to: peer, sdp}` (ICE 모두 모은 뒤, 최대 2.5초)
  3. 휴대폰 → `{t:"answer", peer, sdp}`
  - 휴대폰이 「취소」하면 → `{t:"decline", peer}` (웹은 새 코드)
- 데이터 채널(웹이 만듦, 이름 `civ`, 순서 보장)이 열리면 둘 다 중계를 끊는다.

### 데이터 채널(JSON 글)
- 큰 내용(`b`, base64)은 48,000자씩 나눠 `more: true …, 마지막 false`. 이어 붙이는 열쇠 = `t` + (`s` 또는 `p`).
- 생존: 4초마다 `{t:"ping"}` → `{t:"pong"}`, 15초 동안 아무것도 안 오면 끊김.
- 웹 → 휴대폰
  - `{t:"put", s, p, b}` 파일 쓰기 · `{t:"del", s, p}` 지우기 — `s`는 번호, 휴대폰은 저장한 **뒤에** `{t:"ack", s}`, 거절하면 `{t:"nak", s, why}`.
  - `{t:"ready"}` — 끊기기 전 닿지 않은 put/del을 다 보낸 뒤. 휴대폰은 이것을 받은 뒤 서재를 보낸다.
  - `{t:"vaultLock"}` — 웹에서 「지금 잠그기」.
  - `{t:"bye"}`
- 휴대폰 → 웹
  - `{t:"hello", device}`
  - 서재: `{t:"file", p, b}` 여러 개 → `{t:"snapEnd"}`. **휴대폰에서 거른다**: `settings.json`(가린 프로젝트 목록이 들어 있음)과 가린 프로젝트 폴더 `projects/<id>/`는 보내지 않는다.
  - 기밀 서고 열기: `{t:"vaultOpen", ids}` → `{t:"file", p, b, v:1}` 여러 개 → `{t:"vaultEnd"}`. 잠금: `{t:"vaultClose"}`.
  - 휴대폰은 잠긴 동안 가린 프로젝트 경로 · `settings.json`에 오는 put/del을 `nak`.
- 웹은 받은 파일을 메모리에만 두고 끊기면 비운다. 웹 설정(테마 등)은 브라우저 저장소 `web-link/settings.json`에 따로, 가린 프로젝트 목록은 저장하지 않는다.

## 7. 안드로이드에 넣는 계획
> **1 · 3단계 초안 있음**(1단계 2026-12-10 · 3단계 2026-12-11, 클라우드 세션 — 3단계는 아래 「진행」): 앱 저장소 브랜치 `claude/youthful-ramanujan-llu9hv` · 초안 PR #7. main(0.4.0.4)에서 갈라 **가안(단독 모듈 `:core:link`)** 쪽으로 만들었다 — 사용자가 가 · 나를 아직 고르지 않아 되돌리기 쉬운 쪽. 순서 1(연결만 해 보기)과 2의 연결 부분(MQTT · HKDF/AES-GCM · WebRTC 피어 · ping/pong)까지, 쪽지 나누기/잇기 · 파일은 아직. 디버그 빌드 전용 화면 「연결 시험」. 암호 · MQTT 바이트가 웹과 같음은 단위 테스트로 확인, **실기기 연결은 미확인** — 다음은 맥에서 빌드해 폴드8로. WebRTC 라이브러리 고른 기록: [`webrtc-android-library.md`](webrtc-android-library.md).

### 먼저 사용자가 고를 것 — 코드를 어디에 둘까
- **가. 단독 모듈(추천)**: 지금 main(0.4.0.4, 안드로이드 전용 구조)에 `:core:link` 하나를 더한다. 웹 쪽은 `link.js` 그대로, 안드로이드는 같은 규약을 Kotlin으로 따로 구현. 되돌린 멀티플랫폼 구조를 다시 들이지 않아도 된다.
- 나. 공통 코드: 앱을 다시 멀티플랫폼으로 바꾸고(되돌린 웹 이식) 규약 코드를 한 벌로. 이번 주에 되돌린 구조라 사용자 결정이 필요.

### 순서
1. **연결만 해 보기(가장 먼저, Z 폴드8에서)**: 숨은 개발 화면에서 QR 글을 붙여 넣고 연결 → 데이터 채널 → ping/pong. 같은 와이파이 · 휴대폰 데이터(다른 망) 둘 다 기록. 여기서 막히면 방식(나안: 로컬 서버)을 다시 본다.
2. **`:core:link` 모듈**: MQTT 최소 클라이언트(OkHttp 웹소켓, `link.js`를 옮김) · HKDF/AES-GCM(`javax.crypto`) · WebRTC 피어(웹 쪽이 만든 채널을 받음) · 쪽지 나누기/잇기. 앱 자료형을 모른다(파일 경로 · 바이트만).
3. **파일 연결**: `ProjectRepository`가 쓰는 폴더(`files/`)를 그대로 읽어 서재를 보내고, put/del은 같은 원자적 쓰기로 저장한 뒤 ack. 경로 검사(`..` · 절대 경로 거절).
4. **휴대폰은 읽기만**: 연결된 동안 `ProjectStore.readOnly`를 `repo.isReadOnly(id) || LinkLock.active`로 넓힌다(지금 읽기 전용 가져오기와 같은 길). 웹이 고친 파일은 저장소가 다시 읽게 알린다.
5. **기밀 서고**: 기존 `HiddenSession` · `rememberDeviceAuth`(BiometricPrompt) 재사용. 「웹에서도 열기」 = 인증 성공 → vaultOpen 보냄. 휴대폰 화면 잠금 · 5분 · 연결 끊김 · 웹 vaultLock에 vaultClose.
6. **화면**: 설정 › 「웹에 연결」(QR 찍기 → 「이 브라우저와 연결할까요?」 → 연결된 브라우저 · 끊기) + 앱 패널 바로 가기, 「웹에서 고치는 중」 화면 — 시안 `design/qr-wireless`(2026-12-10 확정)대로.
7. **포그라운드 서비스**: 앱을 닫아도 알림 막대 「웹과 연결됨 · 끊기」.

### 넣을 것(내려받기 · 라이선스는 넣기 전에 확인)
| 무엇 | 후보 | 확인할 것 |
| --- | --- | --- |
| QR 찍기 | Google 코드 스캐너 `com.google.android.gms:play-services-code-scanner` — 카메라 권한 불필요 | Play 서비스 약관 |
| WebRTC | **골랐음: `io.github.webrtc-sdk:android` 150.7871.10(BSD-3, arm64 `.so` 12.3 MB) — [기록](webrtc-android-library.md)**. 후보였던 것: `io.github.webrtc-sdk:android`(Maven Central, LiveKit 등이 사용, https://github.com/webrtc-sdk/android) · 대안 `io.getstream:stream-webrtc-android`(https://github.com/GetStream/webrtc-android) · Google 공식 `org.webrtc:google-webrtc`는 오래전에 멈춤 | 라이선스 파일(원본 WebRTC는 BSD 계열) · 용량(수 MB, 앱 크기 증가) |
| 웹소켓 | OkHttp(Apache-2.0) | 이미 쓰는지 |
| 암호 | `javax.crypto`(기본) | — |

### 매니페스트 · Play
- `INTERNET`(지금 없음 — 처음으로 인터넷 권한이 생긴다는 점을 사용자에게 알림), `ACCESS_NETWORK_STATE`. → 1단계 초안은 `:core:link` 매니페스트에 선언하고 앱이 `debugImplementation`으로만 써서 **디버그 빌드에만** 들어간다(릴리스 매니페스트에 없음 확인).
- 포그라운드 서비스: `FOREGROUND_SERVICE` + 종류 하나.
  - `connectedDevice` + `FOREGROUND_SERVICE_CONNECTED_DEVICE` — 실행 조건 목록(네트워크 · 블루투스 권한 중 하나 등)을 넣기 전에 공식 문서에서 확인. https://developer.android.com/develop/background-work/services/fgs/service-types
  - `dataSync` — 실행 조건 없음, 대신 Android 15부터 하루 6시간 제한(`onTimeout`). https://developer.android.com/develop/background-work/services/fgs/timeout
  - 추천: `connectedDevice`(긴 편집에 6시간 제한이 걸리지 않게). Play Console에 종류 · 이유 신고.
- 빌드는 맥에서, 초안은 클라우드 세션(사용자 지시) — 1번 「연결만 해 보기」부터.

### 진행 (2026-12-11)
- 사용자 「일단 폰도 업데이트가 필요하니까, 둘다 진행」.
- 맥 빌드: 1단계 초안(PR #7) 그대로 `:core:link:testDebugUnitTest :app:assembleDebug` 통과 — 테스트 10개 성공, 디버그 APK 생성. **폴드8에는 아직 안 올림**(기기가 맥에 붙어 있지 않았음).
- 3번(파일 연결) 초안을 같은 클라우드 세션에 요청: `LinkFiles`(앱이 채움) · 경로 규칙 · 나눠 온 것 잇기/나누기 · 서재 보내기 · 저장한 뒤 ack, 연결 시험 화면이 디버그 앱의 서재를 쓰게. `:core:link`는 계속 `debugImplementation`(릴리스에 인터넷 권한 없음).
- 코드 위치는 가(단독 모듈)로 진행 중 — 사용자가 따로 고르지는 않았다.
- **3번(파일 연결) 초안 올림**(같은 브랜치 · PR #7, 클라우드 빌드 · 단위 테스트 20개 통과, 맥 재빌드 · 폴드8 미시험):
  - `LinkFiles`(앱이 채움: `list` · `hiddenIds` · `write(경로, 바이트?)` — null = 지움, 원자적, 실패하면 던짐). `FolderLinkFiles(filesDir, hidden)`는 `projects/` · `notes/` · `themes/`만, 점으로 시작하는 임시 파일은 빼고, 쓸 때 실제 경로가 저장 폴더 안인지 한 번 더 본다.
  - 경로 규칙 `LinkPaths`: `..` · `.` · 절대 경로 · 빈 칸 · `\` · 널 거절, 휴대폰 전용(`settings.json` · `web-link/`), 가린 프로젝트(`projects/<id>/`, 앞부분만 같은 id는 아님). 거절 이유: `path` · `locked` · `data`(base64 아님) · `write`(저장 실패).
  - `ready` → 서재(`file` … `snapEnd`, 설정 · 가린 프로젝트 뺌). put/del은 저장한 **뒤에** ack. 쓰기와 서재 보내기는 온 순서대로 하나씩(Mutex). 48,000자 나누기 · 잇기는 `link.js`와 같게, 보낼 칸이 1MB 넘게 밀리면 쉼.
  - 기밀 서고는 아직 — 가린 프로젝트 쓰기는 늘 `locked`. `files`를 안 넘기면 1단계 연결 시험 그대로.
  - 「연결 시험」 화면이 **디버그 앱의 저장 폴더**를 씀(applicationId `.debug`라 정식 앱과 따로). 앱 화면이 떠 있으면 웹이 고친 파일을 바로 다시 읽지는 않는다 — 4번(읽기 전용 · 다시 읽기 알림)에서.
  - 남은 것: 서재 보내기는 파일을 한꺼번에 메모리에 읽는다(사진이 많으면 나눠 읽기 필요).

### 폴드8 실기기 시험 (2026-12-12)
- 3번 초안(PR #7 `6e24eaa`)을 맥에서 빌드 — 단위 테스트 20개 통과. 디버그 APK를 폴드8(Android 17)에 USB로 설치(정식 앱과 따로 깔림).
- 웹 시험판(`?linkdebug`)은 맥 브라우저, 코드는 adb로 「연결 시험」 화면에 넣음.
- **결과: 같은 와이파이 · 휴대폰 데이터 둘 다 실패.**
  - 중계 · join · offer · answer는 됨 — 웹에 휴대폰 이름이 뜨고 「연결하는 중」까지 감(실기기에서 처음 확인).
  - 휴대폰이 ICE 후보를 하나도 내지 않음(`내 후보: 없음`, offer 뒤 30~40ms에 모으기 끝). STUN 바깥 주소(srflx)도 없음 → 약 18초 뒤 `failed`.
  - 와이파이를 꺼도 같음 → 와이파이 · Android 17 근거리 네트워크 권한(https://developer.android.com/privacy-and-security/local-network-permission) 문제가 아님. 휴대폰 앱의 WebRTC 후보 모으기 자체 문제로 봄. 원인 미확인.
- 진단 패치(네이티브 로그 · 후보 · 후보 오류 기록)를 클라우드 세션에 요청. 받으면 맥에서 빌드해 다시 시험.
- **다시 시험(같은 날, PR #7 `aebb12e`): 둘 다 연결됨.**
  - 클라우드 세션 진단(`5a2af40`): 네이티브 로그 · 후보 · 후보 오류 · Java 망 목록 기록. 대응(`aebb12e`): `GATHER_CONTINUALLY`, 연결 준비 중 버릴 PeerConnection으로 모으기 미리 데우기, answer 전 후보가 실제로 생길 때까지 최대 6초 기다리기. 근거: 안드로이드가 망 목록을 늦게 넘기면 첫 모으기가 「망 없음」으로 바로 끝난다는 보고(react-native-webrtc PR #79 등).
  - 휴대폰 데이터: 후보 4개(host 2 · srflx 2), 경로 srflx ↔ srflx, 데이터 채널 4.5초. 웹 「예시 세계 만들기」 → 폴드8에 저장 81번 · 거절 0.
  - 같은 와이파이: 후보 5개(host 2 · srflx 3), 경로 srflx ↔ srflx, 데이터 채널 3.8초. 폴드8 서재 15개 파일을 웹에 보냄 → 웹에 예시 세계가 뜸.
  - 같은 와이파이인데 host ↔ host가 아니라 srflx ↔ srflx로 붙음(웹 host 후보가 mDNS라 휴대폰이 못 푸는 듯). 중계(TURN) 없이 직접 연결이라 지금은 문제 아님.
  - 세 가지 대응 중 어느 것이 풀었는지는 따로 가르지 않음. 확인 못 한 것: QR 5분 바뀜, 긴 연결 · 화면 꺼짐, 기밀 서고(4 · 5단계 전).


### 4–7번 초안 (2026-12-12, 클라우드 세션 · 실기기 미확인)
맥 세션 요청(폴드8 재시험 성공 뒤): 4–7번을 차례로, 단계마다 커밋 하나 · 푸시. 모두 **디버그 빌드만**(core:link · 새 화면 · 서비스 · 권한은 `debugImplementation` · `src/debug`), 버전 올리지 않음. 단계마다 단위 테스트 · `assembleDebug`, 릴리스 병합 매니페스트에 INTERNET 없음 확인.

| 번 | 커밋 | 한 것 |
| --- | --- | --- |
| 4 | `ecdc949` | `core:data` `WebEditLock`: 데이터 채널이 열리면 휴대폰은 읽기만(프로젝트 · 조사 노트 · 테마 저장 막음, `ProjectStore.readOnly` · 서재 만들기/지우기/가져오기 · 메모 보내기 · 테마 불러오기/지우기). 잠금이 걸리거나 풀릴 때 Root가 화면을 한 번 내렸다(쓰던 글 저장) 다시 그림. 잠글 때 · 풀 때 · 웹이 저장할 때(0.8초 모아) 열린 저장소를 디스크에서 다시 읽음. 「웹에서 고치는 중」 화면(시안 PhoneConnected) · 「읽기 전용으로 둘러보기」 · 「연결 끊기」. 연결은 앱에 하나(`WebLink`, 연결 시험 화면도 같은 것). |
| 5 | `f7ed1c1` | 기밀 서고: 「웹에 보이는 것」 카드(시안 PhoneHidden) → 「웹에서도 기밀 서고를 열까요?」 + 기기 인증(가린 항목과 같은 `authenticateDevice`, 성공하면 `HiddenSession.unlock`) → `vaultOpen{ids}` · 가린 프로젝트 파일 `v:1` · `vaultEnd`. 그 뒤로만 가린 프로젝트 put/del을 받음. `vaultClose`: 화면 꺼짐 · 카드 「잠그기」 · 웹 `vaultLock` · 끊김. 웹 link.js · phone-sim과 같은 순서. |
| 6 | `aa6916c` | 설정 맨 위 「연결」 › 「웹에 연결」(시안 PhoneSettings) → 구글 코드 스캐너로 QR 찍기 → 「이 브라우저와 연결할까요?」(시안 PhoneConfirm) → 「연결」. 이어지면 「연결된 브라우저」 · 「끊기」. 설정에는 `core:ui` `LocalWebLinkSlots`(릴리스 null)로 끼움. 스캐너 조사: [`qr-scanner-and-link-service.md`](qr-scanner-and-link-service.md) 1절. |
| 7 | `eecbd42` | 포그라운드 서비스 connectedDevice: 알림 「웹과 연결됨」 · 「<브라우저>에서 고치는 중」 · 「끊기」, 앱을 닫아도 연결 유지. `FOREGROUND_SERVICE` · `FOREGROUND_SERVICE_CONNECTED_DEVICE` · 실행 전 조건 `CHANGE_NETWORK_STATE` · `POST_NOTIFICATIONS`(「연결」 누를 때 물음). 조사: 같은 문서 2절. |

**질문(추측하지 않고 남김 — 커밋 설명과 같음)**
1. 앱 패널 바로 가기 자리: 시안 README는 「설정 › 웹에 연결 + 앱 패널 바로 가기」뿐 판이 없음. 서재 패널 「설정」 위 / 프로젝트 패널 「앱 설정」 위 / 둘 다? — 정해지기 전이라 **넣지 않음**.
2. 브라우저 이름: 웹(link.js)이 자기 이름을 보내지 않아 시안의 「Chrome · macOS」를 휴대폰이 모름 → 「웹 브라우저」로 보임. 웹이 `offer`에 `device`를 붙여 주면 휴대폰은 바로 씀(받을 준비 됨, `LinkStatus.browser`).
3. 「· 같은 와이파이」: 같은 와이파이도 srflx↔srflx로 붙어 휴대폰이 경로를 확실히 말할 수 없음 → 뺌. 뺄지 다른 말로 할지?
4. 시안에 없는 문구: 「연결하는 중…」 · 실패/끊김 이유 · 열린 기밀 서고 카드(「열림 · 웹에도 보여요」 · 「잠그기」) · 알림 제목(시스템이 머리에 앱 이름을 붙여 「웹과 연결됨」만).
5. 기밀 서고 5분: 웹이 입력 기준으로 세어 `vaultLock`을 보냄 → 휴대폰은 `vaultClose`. 휴대폰은 웹 입력을 볼 수 없어 따로 세지 않음. 휴대폰 가린 항목 자물쇠 · 휴대폰 5분 잠금에도 같이 닫을지?
6. 잠긴 동안 「공유하기」로 받은 메모는 저장되지 않음(조사 노트도 잠김). 받기를 미룰지 안내만 할지?
7. Google Play 서비스가 없거나 스캐너 모듈을 못 받은 기기: 「QR을 찍지 못했어요」만. 설정에도 연결 코드 붙여 넣기를 둘지?
8. 정식(릴리스)에 넣기 전에 정할 것: ML Kit 사용 지표 전송(개인정보 처리방침 · Play 데이터 보안), Play 포그라운드 서비스 신고(설명 · 영향 · 시연 영상).

**폴드8에서 볼 것**: 연결 → 「웹에서 고치는 중」 · 앱의 고치기 막힘 · 웹 저장이 휴대폰 화면에 바로 반영 · 끊으면 풀림 / 기밀 서고 열기 · 화면 끄면 잠김 · 웹 「서고 잠그기」 / 설정에서 QR 찍기(스캐너 모듈 내려받기) / 알림 막대 「끊기」 · 앱을 최근 앱에서 밀어 닫아도 이어지는지(One UI 절전).
