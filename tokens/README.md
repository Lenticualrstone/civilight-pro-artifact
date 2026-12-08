# tokens · 테마와 글꼴

테마는 **편집할 때는 작은 모듈 여러 개**, **앱에 넣을 때는 병합본 하나**다.
고친 뒤에는 항상 아래 명령으로 병합·검증한다.

```bash
python3 tools/theme/build.py
```
→ `tokens/dist/<id>.theme.json`(병합본), `tokens/dist/index.json`(테마 목록 + 기본 테마 id)과 `tokens/dist/preview.html`(모든 테마의 라이트/다크 + 글꼴 미리보기)이 생긴다. 오류가 있으면 실패하고 이유를 한국어로 알려준다.

## 폴더

```
tokens/
  fonts/
    catalog.json            # 쓸 수 있는 글꼴 목록 (이름·분류·라이선스·배포처)
    presets/*.json          # 글꼴 프리셋: 화면 역할 → 글꼴 묶음
  themes/
    _base/                  # 모든 테마가 물려받는 공통 (모양, 글꼴 묶음, 기본 글꼴 프리셋)
    lilac-raven/            # 탐정(이전 이름 라일락 레이븐) = mono-ink + 강조 층 — **앱 기본 테마**
    mono-ink/               # 먹 흑백 — 강조 테마의 바탕 층 (Radix gray)
    civilight-navy/         # 시빌라이트 네이비 (시안 A 색, 사용자 지정 #031C35 계열)
    <id>.json               # (선택) 단일 파일 테마 — _base를 자동으로 물려받음
  dist/                     # 생성물. 직접 고치지 않는다
```

## 테마 하나의 모듈

| 파일 | 내용 | 언제 고치나 |
| --- | --- | --- |
| `theme.json` | 이름·버전·`extends`·`modules` 목록 | 이름 바꾸기, 모듈 추가/교체 |
| `palette.json` (흑백 층은 `neutral.json`, 강조 층은 `accent.json`) | 이름 붙은 원색 | **색을 바꿀 때는 보통 여기만** — 참조하는 모든 역할이 따라 바뀜 |
| `light.json` / `dark.json` | M3 색 역할(primary, surface …) → `{palette.이름}` | 어떤 원색을 어디에 쓸지 바꿀 때 |
| `effects.json` | 순간 효과(glow, 0.9초), 장식선(ornament) | 발광 색 조정. 금속·광택 효과는 넣지 않는다 ([디자인 원칙](../docs/01-design-brief.md)) |
| `surfaces.json` | **면 배치**: 상단 바·내비게이션·장면 블록·인포박스 머리·카드·입력란을 `surface`(일반) / `container`(옅은 면) / `inverse`(반전) / `glass` / `glassInverse` 중 무엇으로 칠할지, 모드별. 기본은 전부 `surface`. 글래스는 쓰지 않는다(검증기 지원만 남김). 반전 면은 흰 종이 위 검은 띠 두 곳까지([라일락 레이븐 배치 시안](https://claude.ai/artifact/PhHxFTqUzhHVGazSJZHfZM) 가 확정) | 흑백 면 배치 바꾸기 |
| `@fonts/presets/<id>.json` | 글꼴 프리셋 연결 | 글꼴 분위기 바꾸기 |

- 필수 색 역할 19개(`outlineVariant` = 머리카락 선, `inverseSurface`·`inverseOnSurface`·`inversePrimary` = 반전 면 포함)가 라이트·다크 **둘 다** 있어야 한다. 대비는 WCAG AA(본문 4.5:1)를 검사한다.
- `extends`: 다른 테마를 물려받고, `modules`에 적은 것만 덮어쓴다. 예) 기본 테마를 물려받아 `palette.json`만 다른 테마.
- **모드**: 기본은 `light`·`dark` 둘 다. `theme.json`의 `modes`로 바꿀 수 있지만, 둘 다가 아니면 `plugin.experimental: true`일 때만 허용(경고). 실험 테마 `lilac-raven-glass`는 기각되어 삭제, 커밋 `0ba9c69`에 기록.
- **글래스**: `effects.<모드>.glass`/`glassInverse`(`tint` 8자리 hex, `border`, `blur`)와 비쳐 보일 배경 `effects.<모드>.backdrop`(`base`, `art`, `shapes`, `frame`)이 필요. 대비는 배경과 합성한 최악값으로 검사. 광택·반사 효과는 넣지 않는다.
- **반전 면**: 라이트에서는 검은 면, 다크에서는 흰 면. 쓸 때는 흰 종이 위 검은 띠, 장면 블록과 내비게이션까지(라일락 레이븐: 장면 블록·사이드 패널). 4곳을 한꺼번에 쓴 v0.3.0 배치는 기각.
- `@`로 시작하는 경로는 `tokens/` 기준 공용 모듈이다.

## 글꼴

화면 역할 5개에 글꼴 묶음(stack)을 하나씩 정한다.

| 역할 | 쓰이는 곳 |
| --- | --- |
| `ui` | 버튼·탭·내비게이션·설정 |
| `heading` | 페이지 제목, 카드 제목 |
| `body` | 위키 본문, 인포박스 |
| `script` | 시나리오의 대사·지침 블록 |
| `scene` | 장면 블록, 장 제목 |

글꼴 묶음 (`_base/typography.json`):
| 묶음 | 글꼴 (앞에서부터 시도) |
| --- | --- |
| `pretendard` | 프리텐다드 → 본고딕 → sans-serif |
| `gothic` | 나눔고딕 → 본고딕 → sans-serif |
| `myeongjo` | 본명조 → 나눔명조 → serif |
| `myeongjoSoft` | 고운바탕 → 본명조 → serif |
| `latinDisplay` | Google Sans Flex → 프리텐다드 → sans-serif |

프리셋 (`fonts/presets/`):
| id | 이름 | ui | heading | body | script | scene |
| --- | --- | --- | --- | --- | --- | --- |
| `reading-myeongjo` | **읽기 명조 (기본, 시안 A)** | 프리텐다드 | 프리텐다드 | 명조 | 프리텐다드 | 명조 |
| `pretendard` | 프리텐다드 | 프리텐다드 | 프리텐다드 | 프리텐다드 | 프리텐다드 | 프리텐다드 |
| `gothic` | 고딕 | 고딕 | 고딕 | 고딕 | 고딕 | 고딕 |
| `myeongjo` | 명조 | 프리텐다드 | 명조 | 명조 | 명조 | 명조 |
| `myeongjo-heading` | 명조 제목 + 프리텐다드 본문 | 프리텐다드 | 명조 | 프리텐다드 | 프리텐다드 | 명조 |
| `batang-body` | 고운바탕 본문 | 프리텐다드 | 명조 | 고운바탕 | 고운바탕 | 명조 |

- UI는 작은 크기에서 읽히도록 명조 프리셋에서도 프리텐다드를 유지한다.
- 앱 설정에서 테마와 별개로 글꼴 프리셋을 고를 수 있게 한다 (테마의 프리셋은 기본값).
- 새 글꼴은 **라이선스를 확인한 뒤** `catalog.json`에 먼저 추가한다. 재배포 가능한 글꼴(OFL 등)만. 카탈로그에 없는 글꼴을 묶음 맨 앞에 쓰면 검증이 실패한다.
- 앱 배포: 프리텐다드는 앱에 포함(`bundle`), Google Fonts에 있는 글꼴은 Android 내려받기 글꼴(`google-fonts`)로 필요할 때 받는다.

## 흑백 층 + 강조 층 (캐릭터·작품 테마의 기본 구조)
[리서치](../research/monochrome-accent.md): Radix Colors·Geist·Carbon처럼 **무채색이 화면 대부분, 강조색은 작은 면·선에만.**

- **흑백 층** = [`mono-ink`](themes/mono-ink/): Radix gray 12단계(MIT). 바탕·표면·선·글자·제목(`secondary`)까지 전부 회색.
- **강조 층** = `extends: "mono-ink"` + 아래 7개 역할만 덮어쓴다.
  | 역할 | 쓰는 곳 |
  | --- | --- |
  | `primary`·`onPrimary` | 버튼·보내기·화자 링·켜진 상태·링크·각주 번호 |
  | `primaryContainer`·`onPrimaryContainer` | 선택 표시(옅은 3단계 바탕) |
  | `inversePrimary` | 스낵바 안 동작 |
  | `accent`·`onAccent` (선택) | 강조색: 링크 · 각주 번호 · 화자 링 · 보낸 직후 표시처럼 작은 곳만. 없으면 `primary`. 탐정 = 보라, 주 버튼 · 선택(`primary`)은 먹 |
  | `accentContainer` · `link` · `linkContainer` · `subtle` · `subtleContainer` · `meta` · `glow` · `markLine` · `markContainer` (선택) | 탐정 테마의 강조 여섯 역할(2026-12-08). 없으면 기존 역할로 대체(link→accent, subtle · meta→onSurfaceVariant, glow→accent, markLine→tertiary, …Container→surfaceContainer / primaryContainer) |
  | `accentOnBand` · `linkOnBand` · `markOnBand` · `subtleOnBand` · `bandSelection` (선택) | 반대 색 띠 위 강조와 지금 항목의 옅은 면. 없으면 inversePrimary · inverseOnSurface · inverseSurface. 8자리 hex는 쓰지 말고 섞은 불투명 값으로 |
  | `tertiary`·`onTertiary` | 표식 전용(북마크·별표·고정) |
- 강조색은 **최대 2개**(주 + 표식). 원본에서 뽑은 나머지 색은 팔레트의 `reserve`에만 보관.
- 원본 배경이 무채색이면 순수 gray, 강조 hue가 하나뿐이면 그 짝 착색 회색(Radix mauve↔violet, slate↔indigo, sand↔노랑)도 가능.
- 금속·광택·글래스는 넣지 않는다.

## 새 테마 만들기 (가장 쉬운 방법)
1. `themes/lilac-raven/`을 복사해 `themes/<새-id>/`로 이름을 바꾼다.
2. `theme.json`의 `plugin.id`·`name`을 바꾸고 `plugin.default`를 지운다 (기본 테마는 하나뿐).
3. `accent.json`의 색만 바꾼다 (주색 3·9·11단계 + 표식 색). 흑백 층은 건드리지 않는다.
4. `python3 tools/theme/build.py` → `tokens/dist/preview.html`로 확인.
