# 평면 장난감 느낌 없이 깊이 내기 (흑백 주색 · 보라/금 강조)

2026-12-08. 사용자 피드백(앱 0.1.0.0 검토):
- 「보라색 악센트가 너무 과도 — 검은색 · 하얀색이 메인 컬러이고, 회색(은색) · 보라 · 금은 보조/강조」
- 「캡슐 바가 반쯤 잘린 캡슐」
- 「Material 특유의 단순하고 단색/단면 스타일은 지양 — 크레파스로 그린 애들 장난감 같다」

단, 앞서 금지한 광택 · 금속 · 글래스 · 상시 글로우는 그대로 금지. 서브에이전트가 웹 자료를 조사했다(직접 연 문서와 못 연 문서를 구분).

## 1. 참고안

| 참고안 | 무엇을 보나 | 우리에게 |
| --- | --- | --- |
| Vercel Geist — Materials | 면을 「표면」과 「떠 있는 것」 두 단계로 나눔. 단계마다 반경 · 채움 · 테 · 그림자를 한 묶음으로 고정(반경 6 · 12 · 16). 높을수록 반경 · 그림자가 함께 커짐 | 카드 = 표면 단계(테 + 거의 없는 그림자), 메뉴 · 시트만 떠 있는 단계 |
| Linear — UI 재설계 글 | 테마를 기준색 · 강조색 · 대비 세 변수로 줄임. 배경 · 패널 · 대화상자를 높이로 구분. 표현은 글자(제목 Display, 본문 Inter)가 맡음 | 강조색 하나(`accent`)만 따로, 위계는 글자 크기 · 굵기 · 세리프 제목으로 |
| iA Writer — 글꼴 글 | UI 장식 대신 글꼴로 정체성 | 장식을 더하지 않고 명조 제목 · 본문 글자로 |
| Android 문서 — Compose M3 | 고도 = 톤 오버레이(주) + 그림자(보조). `Surface(tonalElevation, shadowElevation)` 따로. 버튼 강조 단계 FAB > Filled > Text | 톤 오버레이(보라 기운) 대신 테 + 아주 옅은 그림자. 채운 버튼은 화면당 주 동작 하나 |
| Apple HIG — Materials (본문 미확인) | 깊이는 콘텐츠 위 컨트롤에만, 콘텐츠 면은 평평 | 원리만(글래스는 쓰지 않음) |

## 2. 정한 것 (앱 0.1.1.0)

- **색 역할**: 탐정 테마 = 먹 흑백(`mono-ink`) 위에 `accent`(보라) · `tertiary`(금)만 덮어씀. 주 버튼 · 보내기 · 선택 · FAB = 먹. 보라 = 링크 · 각주 번호 · 화자 링 · 보낸 직후 표시.
- **고르기 막대**: 회색 홈(`surfaceContainer`) 위 흰 알약(머리카락 테 + 그림자 1dp), 글자 먹. `CvSegmented`.
- **카드 · 떠 있는 것**: 표면 단계(카드)는 머리카락 테 + 아주 옅은 그림자, 떠 있는 것(FAB · 시트)만 조금 더 그림자. 넓은 단색 면은 쓰지 않음.
- 수치(테 알파 · 그림자)는 출처 값이 아니라 제안값 — 화면에서 눈으로 맞춘다.

## 3. 남은 일
- Things 3 · Bear · Craft · Notion · Day One 실제 화면 확인 못 함.
- 캔버스 시안(`design/features`)의 주 버튼 색(`--act` 보라)도 먹으로 맞출지 확인 필요.

## 출처

| 출처 | 발행 | 비고 |
| --- | --- | --- |
| https://vercel.com/geist/materials | Vercel | 공식 문서, 방식만 참고 |
| https://linear.app/now/how-we-redesigned-the-linear-ui | Linear | 블로그, 참고만 |
| https://ia.net/topics/in-search-of-the-perfect-writing-font | iA | 블로그, 참고만 |
| https://developer.android.com/develop/ui/compose/designsystems/material3 | Google | 문서 CC-BY 4.0, 예제 Apache-2.0 |
| https://developer.apple.com/design/human-interface-guidelines/materials | Apple | 본문 미확인, 원리만 |
