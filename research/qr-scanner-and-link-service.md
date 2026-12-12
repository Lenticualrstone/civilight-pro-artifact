# QR 찍기(구글 코드 스캐너) · 연결 유지(포그라운드 서비스) 조사

2026-12-12. QR 무선 연결 7절 6번(설정 › 「웹에 연결」 QR 찍기) · 7번(앱을 닫아도 연결 유지)에 넣기 전에 공식 문서로 확인한 것.
앱 저장소 브랜치 `claude/youthful-ramanujan-llu9hv`(초안 PR #7). 둘 다 **디버그 빌드에만** 넣는다(`debugImplementation` · `src/debug` 매니페스트).

## 1. 구글 코드 스캐너 `com.google.android.gms:play-services-code-scanner` 16.1.0

| 항목 | 값 | 출처 |
| --- | --- | --- |
| 최신판 | 16.1.0(2023-08-01, 그 뒤 새 판 없음) | https://dl.google.com/dl/android/maven2/com/google/android/gms/play-services-code-scanner/maven-metadata.xml |
| 라이선스 | **오픈소스가 아님.** POM 표기 「ML Kit Terms of Service」 → ML Kit 약관은 「Google APIs Terms of Service」를 포함 | POM `<licenses>`, https://developers.google.com/ml-kit/terms |
| 카메라 권한 | 필요 없음. 「without requiring your app to request camera permission … delegating the task of scanning the code to Google Play services and returning only the scan results to your app」 | https://developers.google.com/ml-kit/vision/barcode-scanning/code-scanner |
| 이미지 처리 | 「All image processing occurs on the device and Google doesn't store the results or image data.」 | 〃 |
| 설치 | 스캐너 모듈은 Google Play 서비스가 따로 내려받음(unbundled). 매니페스트 `com.google.mlkit.vision.DEPENDENCIES` = `barcode_ui`면 Play 스토어 설치 때 받아 두고, 아니면 **처음 쓸 때** 받음(`ModuleInstallClient`로 미리 확인 · 요청 가능) | 〃 |
| 최소 API | 문서 본문은 API 23 이상(요약은 21). 앱은 minSdk 29라 상관없음 | 〃 |
| 앱 크기 | 「The implementation resides entirely within Google Play services, ensuring minimal impact on the size of your app」. AAR 자체 약 322 KB | 〃, AAR 내려받아 잼 |
| 쓰는 법 | `GmsBarcodeScannerOptions.Builder().setBarcodeFormats(Barcode.FORMAT_QR_CODE).enableAutoZoom().build()` → `GmsBarcodeScanning.getClient(context, options).startScan()` → 성공 `barcode.rawValue` · 취소 · 실패 리스너 | 〃 |
| Play 서비스 없는 기기 | 문서에 따로 적힌 것 없음 — 스캔이 실패로 끝날 것으로 봄(확인 안 됨). 그래서 화면에 「연결 코드 붙여 넣기」도 남긴다(연결 시험 화면과 같은 길) | — |

### 약관 · 개인정보에서 지킬 것
- ML Kit 약관: 「you may not reverse engineer or attempt to extract the source code or any related software」.
- 입력(카메라 영상)과 결과는 기기 안에서만 처리하고 구글 서버로 보내지 않음. 다만 **API 사용 지표는 구글로 보냄**: 「The ML Kit APIs also send metrics about the performance and utilization of the APIs in your app to Google」 — 그리고 「You are responsible for informing users of your app about Google's processing of ML Kit metrics data as required by applicable law.」
- 보내는 지표(데이터 공개 문서, 모든 기능 공통): 기기 정보(제조사 · 모델 · OS 판 · 빌드, ML 가속기) · 앱 정보(패키지 이름 · 앱 판) · 설치별 식별자(사용자 · 기기를 가리키려는 것 아님, 「thin」 기능은 기기 식별자) · 성능(지연) · API 설정 · 입출력 크기 · 기능 판 · 사건 종류 · 오류 코드. HTTPS로 보내고 제3자에게 넘기지 않음. https://developers.google.com/ml-kit/android-data-disclosure
- POM 의존성에 `com.google.android.datatransport`(transport-api · backend-cct · runtime)가 들어 있음 — 위 지표를 보내는 통로로 보임(추정).

### 정한 것 · 남은 것
- 디버그 빌드에만: 릴리스 앱은 지금처럼 인터넷 권한 · 구글 지표 전송이 없다.
- **정식(릴리스)에 넣기 전에 정할 것**: 개인정보 처리방침 · Play 「데이터 보안」 양식에 ML Kit 지표(기기 정보 · 앱 정보 · 설치별 식별자 · 진단)를 적어야 함. 앱이 처음으로 구글에 무언가를 보내게 되는 것이라 사용자 결정 필요. 싫으면 대안은 카메라 권한 + 오픈소스 디코더(예: ZXing, Apache-2.0)로 직접 찍기.

## 2. 포그라운드 서비스 `connectedDevice`

| 항목 | 값 | 출처 |
| --- | --- | --- |
| 쓰임 | 「Interactions with external devices that require a Bluetooth, NFC, IR, USB, or network connection」 — 네트워크로 이어진 바깥 기기(여기서는 웹 브라우저가 열린 컴퓨터)와 주고받기 | https://developer.android.com/develop/background-work/services/fgs/service-types |
| 매니페스트 권한 | `FOREGROUND_SERVICE` + `FOREGROUND_SERVICE_CONNECTED_DEVICE`, 서비스에 `android:foregroundServiceType="connectedDevice"` | 〃, …/fgs/declare |
| 실행 전 조건(하나 이상) | 매니페스트에 `CHANGE_NETWORK_STATE` · `CHANGE_WIFI_STATE` · `CHANGE_WIFI_MULTICAST_STATE` · `NFC` · `TRANSMIT_IR` 중 하나 선언, 또는 블루투스 · UWB 런타임 권한, 또는 USB 권한 요청 → **`CHANGE_NETWORK_STATE`(일반 권한, 설치 때 자동 허용)를 선언**한다 | service-types |
| 시작 | `startForegroundService()` → 서비스가 곧바로 `ServiceCompat.startForeground(id ≠ 0, 알림, FOREGROUND_SERVICE_TYPE_CONNECTED_DEVICE)`. 늦으면 앱이 강제 종료(`ForegroundServiceDidNotStartInTimeException`). 매니페스트에 없는 타입이면 예외 | …/fgs/launch, Context 참조 |
| 백그라운드에서 시작 | Android 12+는 백그라운드에서 포그라운드 서비스를 못 띄움 → **화면에서 연결이 열릴 때(앱이 앞에 있을 때)** 시작한다 | …/fgs/launch |
| 시간 제한 | 6시간 제한은 `dataSync` · `mediaProcessing`만. connectedDevice는 제한 없음 | …/fgs/timeout |
| 알림 | Android 8+ 알림은 채널이 있어야 보임. 알림 권한(`POST_NOTIFICATIONS`, 13+)이 없어도 서비스는 돌고 작업 관리자에만 보임: 「Apps don't need to request the POST_NOTIFICATIONS permission in order to launch a foreground service. However, apps must include a notification.」 Android 14+는 진행 중 알림도 사용자가 밀어 지울 수 있음 | …/notifications/notification-permission, Android 14 동작 변경 |
| Play 정책 | Android 14+ 대상이면 Play Console 「앱 콘텐츠」에서 타입마다 신고: 기능 설명 · 지연 · 중단될 때의 영향 · **시연 영상 링크**. connectedDevice 쓰임 「Continuous Data Transfer to an External Device … that require a … network connection」, 영상은 「앱 안에서 기기를 짝지어 잇는 과정」 | https://support.google.com/googleplay/android-developer/answer/13392821 |

### 정한 것 · 남은 것
- 디버그 빌드 매니페스트(`app/src/debug/AndroidManifest.xml`)에만 서비스 · 권한을 둔다. 릴리스 매니페스트에는 들어가지 않음(빌드 뒤 확인).
- 알림 권한: 연결할 때(「연결」을 누른 뒤) 13+에서 한 번 묻는다. 거절해도 연결은 되고 알림 막대에만 안 보임.
- **정식에 넣기 전에 정할 것**: Play Console 신고(설명 · 영향 · 시연 영상). 「웹 브라우저(컴퓨터)를 네트워크로 이은 바깥 기기」로 보는 것이 정책 문구에 맞는지는 심사에서 갈릴 수 있음 — 거절되면 대안은 앱이 앞에 있을 때만 연결(서비스 없이).
