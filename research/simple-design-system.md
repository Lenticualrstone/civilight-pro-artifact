# 단순한 디자인 시스템 조사 (2026-12-24)

`design/simple-system/` 시안을 그리기 전에 모은 자료다. 따른 것과 확인하지 못한 것을 함께 적는다. 자료의 글은 옮기지 않고 뜻만 적었다.

## 노션
| 본 것 | 출처 | 시안에 쓴 곳 |
| --- | --- | --- |
| 글꼴 셋, 작은 글씨, 전체 너비 | https://www.notion.com/help/customize-and-style-your-content | 글꼴 기본 · 세리프 · 고딕, 글자 크기 셋 |
| 사이드바 하나에 검색 · 홈 · 페이지 | https://www.notion.com/help/navigate-with-the-sidebar | 사이드바 |
| 속성은 제목 아래에 고정 | https://www.notion.com/help/layouts | 위키 페이지 |
| 옆에서 여는 보기 | https://www.notion.com/releases/2022-07-20 | 사이드 보기 |
| 모바일 이동 | https://www.notion.com/help/workspaces-on-mobile | 접은 화면 |
| 사이드바 재편 · 홈 탭 | https://www.notion.com/releases/2026-03-26 · https://www.notion.com/releases/2026-05-04 | 홈 |

용어는 노션 한국어 도움말의 말을 따랐다: https://www.notion.com/ko/help/ 아래 `navigate-with-the-sidebar` · `writing-and-editing-basics` · `customize-and-style-your-content` · `views-filters-and-sorts` · `database-properties` · `duplicate-delete-and-restore-content` · `search` · `workspaces-on-mobile`. 바뀌는 말 전체는 시안 「1 바탕 › 용어」.

## 다른 앱 (모두 요약으로 읽음)
- Things https://culturedcode.com/things/features/ — 목록 한 줄의 단순함
- Linear https://linear.app/now/how-we-redesigned-the-linear-ui · https://linear.app/now/behind-the-latest-design-refresh — 테두리 줄이기, 사이드바 정돈
- iA Writer https://ia.net/topics/writer-for-ipad — 쓰는 자리에 글만
- Obsidian https://obsidian.md/help/sidebar · Craft https://support.craft.do/en/introduction/navigation — 사이드바
- Google Keep 폴더블 두 칸 https://9to5google.com/2024/09/09/google-keep-dual-pane-resize-tablet-foldable/ — 목록 + 상세

## 화면 틀 · 색 · 글자
- 창 폭 등급 https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes — 600 · 840에서 틀을 바꿈
- 목록과 상세 https://m3.material.io/foundations/layout/canonical-examples/list-detail · 드로어 https://m3.material.io/components/navigation-drawer/guidelines
- 색 역할 https://m3.material.io/styles/color/roles · Compose 글자 https://developer.android.com/develop/ui/compose/designsystems/material3 (원문 확인)
- Radix 회색 12단계 https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale (MIT) — 이미 쓰는 `mono-ink` 그대로
- Geist https://vercel.com/geist/colors · Primer https://primer.style/product/getting-started/foundations/color-usage/ (MIT) — 역할로 이름 붙이기
- 한글 글자 크기 · 줄 간격: KRDS https://www.krds.go.kr/html/site/style/style_03.html , 대비 `style_02.html`, 모서리 `style_04.html`. **출처: 범정부 UI/UX 디자인 시스템(KRDS), 공공누리 제1유형** https://www.krds.go.kr/html/site/utility/utility_06.html
- 한글 줄바꿈 https://www.w3.org/TR/klreq/ · Pretendard(SIL OFL) https://github.com/orioncactus/pretendard

## 접근성
- WCAG 2.2: 글자 4.5:1 https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum , 테두리 · 아이콘 3:1 https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast , 한 줄 40자 https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation
- Android 누르는 자리 48dp, 사이 8dp https://support.google.com/accessibility/android/answer/7101858

## 계산해서 안 것
- 회색 11단계 글자는 밝은 5단계 위에서 4.48:1이라 모자란다 → 고른 줄에는 4단계를 쓴다.
- 회색 8단계 테두리는 바탕 위에서 1.87:1이라 모자란다 → 입력란 테두리는 10단계.
- 어두운 화면에서는 그림자가 안 보인다 → 메뉴와 시트를 한 단계 밝은 면으로 둔다.

## 확인하지 못한 것
- 노션 앱의 실제 크기와 색값(공개되지 않음), Bear · Apple Notes, M3가 권하는 줄 길이
- 폴드8의 실제 dp. 시안은 화면 배율 420으로 계산한 475 × 751, 932 × 704를 쓴다.
