# 표지 · 프로필 그림 (사진 자르기 · 아이콘 + 색)

2026-12-08. 사용자 요청: 「프로젝트 표지 이미지, 캐릭터 프로필 이미지, 페이지별 프로필 이미지를 부여하는 기능 … 사진 첨부 후 사진 자르기/다듬기 기능과, 사진 대신 아이콘(색상 선택 가능)」. 웹 자료만 보고 정했고, 실기기 확인은 0.1.0.0 에뮬레이터 확인뿐.

## 1. 참고안

| 참고안 | 무엇을 보나 | 우리에게 |
| --- | --- | --- |
| Android Photo Picker (`PickVisualMedia`) | 저장소 권한 없이 사진 하나 고르기, API 29 이하 백포트(매니페스트 항목) | 사진 고르기 그대로 채용 |
| Notion 페이지 아이콘 · 표지 | 문서마다 **아이콘 또는 그림**, 표지는 따로 | 「사진 \| 아이콘」 두 갈래, 프로젝트 표지는 넓은 틀 |
| WhatsApp 사진 편집 | 자르기 · 버튼으로 90° 돌리기 | 돌리기 버튼 + 미세 기울기 |
| Discord 프로필 사진 | 원 틀 안에서 끌기 · 확대 기대(사용자 요청 글) | 프로필 = 원 틀, 그림이 늘 틀을 덮게 |
| uCrop (Yalantis, Apache-2.0) · Compose-Cropper (SmartToolFactory, **MIT**) | 자르기 화면 구성 · 제스처 | **방식만 참고**, 코드 · 의존성 없음 |

## 2. 정한 것 (앱 0.1.0.0)

- 모델 `Portrait(image | icon + color)`: `ProjectMeta.cover`, `WikiPage.portrait`(모든 분류). 대사 아바타는 인물 문서의 프로필을 쓴다.
- 사진: 고르기 → 자르기 화면(두 손가락 확대 · 끌기 · 90° 돌리기 · ±15° 기울기 · 「다듬기」 밝기/대비) → **잘린 결과만** 프로젝트 `media/<sha256>.webp`(손실 85)로 저장. 프로필 512×512(원으로 보여 줌), 표지 1200×675(16:9). 큰 사진은 줄여 읽고 EXIF 방향 반영.
- 아이콘: 분류 아이콘 + 몇 개(성 · 숲 · 닻 · 해 · 달 · 불꽃 · 음표 · 열쇠), 바탕색 8개 = **채도 낮은 톤**(먹 · 보라 · 자두 · 장미 · 호박 · 올리브 · 청록 · 회청), 라이트/다크 값 따로 — 「조용한 잉크」 과한 색 금지.
- 아무것도 없으면 이름 첫 글자.
- 남은 일: 쓰지 않게 된 옛 그림 정리(지금은 `.cvlt`에 남음), 접고 펼 때 자르기 위치 초기화.

## 출처

| 출처 | 발행 | 비고 |
| --- | --- | --- |
| https://developer.android.com/training/data-storage/shared/photo-picker | Google | 문서 CC-BY 4.0, 예제 Apache-2.0 |
| https://www.notion.com/help/guides/page-icons-and-covers | Notion | 도움말, 방식만 |
| https://whatsapp.com/faq/en/iphone/26000023 | WhatsApp | 도움말, 방식만 |
| https://support.discord.com/hc/it/community/posts/360055704352 | Discord 커뮤니티 | 사용자 기대 확인용 |
| https://github.com/Yalantis/uCrop | Yalantis | Apache-2.0, 참고만 |
| https://github.com/SmartToolFactory/Compose-Cropper | SmartToolFactory | MIT, 참고만 |
