# 4판 변형 J 「또렷한 판」 — 접근성 근거

2026-12-21. 변형 J(잘 보이고 잘 눌리는 쪽)의 값이 어디서 왔는지 적는다. 시안 생성기 `design/silver-palace-system/gen/vj_parts.py`가 이 값을 쓴다.

## 1. 글자 대비 · 색만으로 구분하지 않기 — WCAG 2.2 (W3C)

| 기준 | 내용 | J에서 |
| --- | --- | --- |
| 1.4.3 Contrast (Minimum), AA | 본문 글 4.5 : 1, 큰 글 3 : 1 | 3단 글(메타) 4.5 : 1 이상 |
| 1.4.6 Contrast (Enhanced), AAA | 본문 글 7 : 1, 큰 글 4.5 : 1 | 1 · 2단 글 7 : 1 이상(J의 목표) |
| 1.4.11 Non-text Contrast, AA | 누르는 것의 경계 · 상태 표시 · 뜻 있는 그림 3 : 1 | 누르는 칸 테 · 고른 칸 테 · 아이콘 3 : 1 |
| 1.4.1 Use of Color, A | 색만으로 뜻을 전하지 않는다 | 칩 고름 ✓ · 지금 항목 막대 + 굵게 · 링크 밑줄 · 오류 아이콘 + 글 |
| 1.4.4 Resize Text, AA | 글을 200%까지 키워도 내용 · 기능을 잃지 않는다 | 130% 판에서 줄바꿈 · 잘림을 재서 확인 |
| 2.4.7 Focus Visible, AA · 2.4.13 Focus Appearance, AAA | 키보드 포커스가 보여야 하고, 2 CSS px 두께 둘레 이상 · 포커스 전후 3 : 1 | 포커스 고리 2dp + 2dp 띄움, 1단 글색 |
| 2.5.8 Target Size (Minimum), AA | 누르는 칸 24 × 24 CSS px 이상(또는 간격) | 하한. J는 아래 48dp를 따른다 |
| 2.5.5 Target Size (Enhanced), AAA | 44 × 44 CSS px | 48dp가 이보다 큼 |
| 2.3.3 Animation from Interactions, AAA | 동작으로 생기는 움직임을 끌 수 있어야 | 앱 「동작 줄이기」 그대로(새 효과 없음) |

- 대비 계산식(상대 휘도): https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- 7 : 1: https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html
- 3 : 1(누르는 것 · 그림): https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- 색만으로 구분 금지: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html
- 글 키우기: https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html
- 포커스: https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html · https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html (예: 2px 실선 둘레는 통과)
- 누르는 크기: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html · https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html
- 움직임: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html

라이선스: W3C 문서(인용 · 수치만 씀, 문장을 옮기지 않음).

## 2. 누르는 크기 — Android · Material

- Android 개발자 문서 「Make apps more accessible」: 누르는 것마다 **48dp × 48dp 이상**, 크면 더 좋다. Compose의 Button · IconButton 등은 이미 48dp 누르는 자리를 지킨다(그림이 40dp여도 둘레까지 48).
  https://developer.android.com/guide/topics/ui/accessibility/apps
- 같은 문서: 글 대비 — 18sp 미만(굵으면 14sp 미만) 4.5 : 1, 그 밖 3 : 1.
- Android 접근성 도움말 「Touch target size」: 48 × 48dp, 그림이 24dp여도 둘레 여백까지 48. https://support.google.com/accessibility/android/answer/7101858
- Compose `minimumInteractiveComponentSize()` — 누를 수 있는 부품은 48dp 자리를 잡는다. https://developer.android.com/develop/ui/compose/accessibility/api-defaults
- Material(이전 판) 밀도 문서: 48 × 48dp, **누르는 칸 사이 8dp 이상**. https://material.io/design/layout/applying-density.html
- 앱이 지금 지키는 것: 시트 단추 heightIn(min = 48dp), 아이콘 단추 48dp, 보내기 48dp. 그림이 48dp보다 작은 것(확인 창 글 단추 40 · 칩 32 · 종류 칸 40 · 책 ⋮ 28 · 패널 네모 40 · 패널 문서 줄 40 · 원고 모드 막대 36)은 **J에서 그림부터 48dp**로 키운다(앱보다 커짐).
- 포커스 고리 두께(2dp + 2dp 띄움)는 Material 문서에서 확인한 값이 아니다 — **브리프 값**이고 근거는 WCAG 2.4.13(2px 둘레)이다. 앱(M3 Compose)은 키보드 포커스를 상태층(옅은 면)으로만 보여 준다.

## 3. 글꼴 크기 — Android 설정

- Android 14부터 글꼴 크기는 **비선형**으로 커진다(큰 글은 덜 커짐). 표: AOSP `FontScaleConverterFactory`(Apache-2.0).
  https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/content/res/FontScaleConverterFactory.java
  - 기준 sp: 8 · 10 · 12 · 14 · 18 · 20 · 24 · 30 · 100
  - 1.15배: 9.2 · 11.5 · 13.8 · 16.4 · 19.8 · 21.8 · 25.2 · 30 · 100
  - 1.3배: 10.4 · 13 · 15.6 · 18.8 · 21.6 · 23.6 · 26.4 · 30 · 100
  - (1.5 · 1.8 · 2.0배 표도 있음. 30sp 이상은 거의 그대로.)
  - 사이 값은 선형 보간. 줄 높이(sp)도 같은 표로 바뀐다.
- 기능 소개: https://developer.android.com/about/versions/14/features#non-linear-font-scaling
- J는 「앱 글 × 1.15 표」를 기본 크기로 그리고, 사용자가 한 단계 더 키운 경우를 「1.3 표」로 그려 줄바꿈 · 잘림을 잰다.
- 「폴드8에서 글꼴 크기 한 단계 = 115%」는 **브리프의 말**이다(삼성 One UI 단계 값의 공식 출처는 찾지 못함).

## 4. 앱에서 확인한 것(앱 저장소 · 읽기만)

- 대비가 J 기준에 못 미치는 앱 값: 밝게 2단 글 #646464(칸 면 #f0f0f0 위 5.19 : 1 < 7), 밝게 3단 글 #6F727A(칸 면 위 4.22 : 1 < 4.5), 테 outline #606060(판 #191919 위 2.80 : 1) · #bbbbbb(1.68 : 1) — 누르는 칸 경계로 쓰면 3 : 1 미달, 고르기 막대 고른 칸의 머리카락 테 #3a3a3a / #d9d9d9(1.40 / 1.24 : 1), 패널 보조 글(띠 글 68%) 어둡게 6.13 : 1.
- 색만으로 구분하던 곳: 위키 분류 칩 고름(라일락 면 · 글만 — AccentColors.kt 41–61), 패널 문서 줄 지금(글 색만 — ProjectPanel.kt 342–375), 링크 글 일부(밑줄 없음 — PageParts.kt 572 · EditorChrome.kt 172), 헥스 칸 오류(테 색 + 아래 글, 아이콘 없음 — ColorPicker.kt 500–525). 이미 색 + 모양인 곳: 패널 지금 항목(막대 + 굵게), 본문 링크(밑줄, RichText.kt 107), 저장 실패(아이콘 + 글), 설정 라디오 줄(2dp 테 + 점).
