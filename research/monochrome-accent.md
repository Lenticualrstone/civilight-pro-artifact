# 리서치 · 흑백 먼저, 강조색은 나중에 (무채색 바탕 + 강조 층)

조사일: 2026-12-07. 계기: 라일락 레이븐의 반전 흑백 블록·글래스가 어색하다는 사용자 피드백 → "흑백으로 먼저 만들고 강조색을 첨가"하는 방식을 실제 디자인 시스템에서 확인.

## 출처별 요약

| 출처 | 라이선스 | 가져올 것 |
| --- | --- | --- |
| **Radix Colors** ([radix-ui/colors](https://github.com/radix-ui/colors)) | MIT | 12단계 의미: 1 앱 배경 · 2 은은한 배경 · 3 컴포넌트 · 4 hover · 5 선택 · 6 비대화형 선 · 7 대화형 선 · 8 강한 선·포커스 · 9 순색 · 10 9의 hover · 11 낮은 대비 글자 · 12 높은 대비 글자. **gray 값을 그대로 채용.** 착색 회색은 강조 hue와 가장 가까운 것 하나(mauve↔violet, slate↔indigo, sand↔노랑·갈색). 색 있는 요소가 여럿이면 순수 gray가 안전 |
| **Vercel Geist** ([vercel.com/geist](https://vercel.com/geist/colors)) | 확인 못 함 (값 채용 안 함) | "Design in monochrome." 색은 의미가 있을 때만, 다른 단서와 함께. 장식용 그라디언트·글로우 금지. 반전 면은 지정된 밴드 컴포넌트에만 |
| **shadcn/ui** ([theming](https://ui.shadcn.com/docs/theming)) | MIT | 기본은 chroma 0 neutral. 브랜드 색은 `primary`·`ring` 등 몇 개 역할만 바꿔서 넣는다. ※ 기본 primary가 거의 검정(다크는 흰색) = 기각된 v0.3.0 배치와 비슷한 모양 → 그 부분은 따르지 않음 |
| **IBM Carbon** | Apache-2.0 | 회색 테마 4종(White/Gray 10/90/100), 대화형 색은 Blue 60 하나. "추가 색은 아껴서, 목적 있게". 다크 레이어는 올라갈수록 한 단계 밝게 |
| **Material** `SchemeMonochrome` | Apache-2.0 | chroma 0. primary가 순검정/순백 → **넓은 면에 그대로 쓰면 기각된 v0.3.0 배치와 비슷해진다.** 다크 모드 `tonalElevation`이 primary를 넓은 면에 번지게 하므로 0으로 둔다 |
| Nothing | 공식 가이드 없음 | 흑·백·헤어라인 + 제한된 빨강. 도트 글꼴은 라벨 전용 (참고만) |
| Figma Community | 검색 403 | 결과 없음 |

## Civilight Pro에 적용한 규칙

1. **중립 12단계가 화면의 대부분**: 라이트 background = N2·surface(카드) = N1, 다크 background = N1·surface = N2(올라갈수록 밝게), 컨테이너 = N3–N5, outlineVariant = N6, outline = N8, 보조 글자 = N11, 글자 = N12.
2. **반전 면은 아껴서**: 검은/흰 면을 넓게 여러 곳에 동시에 쓰지 않는다(v0.3.0 배치 기각). 라일락 레이븐 배치 시안에서 사용자가 **가(흰 종이 + 검은 띠: 장면 블록·독바 두 곳)**를 골랐다(2026-12-07). 흑백 테마(`mono-ink`)에서 inverse 면은 스낵바 같은 작은 것에만.
3. **강조색이 나와도 되는 곳 (작은 면·선만)**: 주 버튼, 보내기, 커서·선택 핸들, 포커스 링, 켜진 토글·체크·슬라이더, 진행바, 선택 표시(옅은 3–4단계 배경 또는 얇은 막대), 링크·각주 번호, 상태 배지, 화자 링.
4. **강조색이 나오면 안 되는 곳**: 앱바·내비게이션 면, 카드·시트 배경, 본문·제목 글자, 큰 띠. `secondary`는 중립.
5. **강조색은 최대 2개**: 주(primary) 1 + 보조(tertiary, 표식 전용) 1. error는 별도. 면적 약 5–10% 이하.
6. **다크 모드**: 단계 의미 그대로 다크 스케일로. 배경은 순검정이 아닌 N1(`#111111`). 강조 9단계는 그대로, 글자용 11단계만 밝게.
7. **중립 선택**: 강조 hue가 하나면 그 짝 착색 회색, 서로 먼 hue(바이올렛+금)를 섞으면 **순수 gray**.

## 채용한 값 (Radix Colors gray, MIT)
- 라이트 1–12: `#fcfcfc #f9f9f9 #f0f0f0 #e8e8e8 #e0e0e0 #d9d9d9 #cecece #bbbbbb #8d8d8d #838383 #646464 #202020`
- 다크 1–12: `#111111 #191919 #222222 #2a2a2a #313131 #3a3a3a #484848 #606060 #6e6e6e #7b7b7b #b4b4b4 #eeeeee`
- 저작권 표시: Copyright (c) 2022 WorkOS (Radix Colors, MIT) — `tokens/themes/mono-ink/neutral.json`에 명시.

## 읽은 자료
radix-ui/colors `src/light.ts`·`src/dark.ts`·LICENSE · radix-ui.com/colors 문서(understanding-the-scale, composing-a-palette) · vercel.com/geist/colors · vercel.com/design.md · ui.shadcn.com/docs/theming · shadcn LICENSE · carbondesignsystem.com color overview · carbon colors.tokens.json · material-color-utilities `SchemeMonochrome.java`·`ColorSpec2021.java` · material-components-android Color.md · developer.android.com Compose Material 3
