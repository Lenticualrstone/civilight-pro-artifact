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
- 사용자가 고를 것: 웹의 브라우저 저장(지금 웹 서재)을 남길지 — 시안의 「결정할 것」 참고.

## 4. 구현 전제
- 웹 코드는 앱 main에서 되돌려 뺐다(앱 PR #5). 만들기로 하면 웹 이식(PR #1 · #2 · #4)을 되살린 뒤 붙인다.
- 범위: `docs/00-scope.md` 밖 기능이므로 확정되면 범위 문서를 고친다.
