# tokens · 테마와 글꼴

테마는 **편집할 때는 작은 모듈 여러 개**, **앱에 넣을 때는 병합본 하나**다.
고친 뒤에는 항상 아래 명령으로 병합·검증한다.

```bash
python3 tools/theme/build.py
```
→ `tokens/dist/<id>.theme.json`(병합본)과 `tokens/dist/preview.html`(모든 테마의 라이트/다크 + 글꼴 미리보기)이 생긴다. 오류가 있으면 실패하고 이유를 한국어로 알려준다.

## 폴더

```
tokens/
  fonts/
    catalog.json            # 쓸 수 있는 글꼴 목록 (이름·분류·라이선스·배포처)
    presets/*.json          # 글꼴 프리셋: 화면 역할 → 글꼴 묶음
  themes/
    _base/                  # 모든 테마가 물려받는 공통 (모양, 글꼴 묶음, 기본 글꼴 프리셋)
    civilight-default/      # 기본 테마
    lilac-raven/            # 라일락 레이븐
    <id>.json               # (선택) 단일 파일 테마 — _base를 자동으로 물려받음
  dist/                     # 생성물. 직접 고치지 않는다
```

## 테마 하나의 모듈

| 파일 | 내용 | 언제 고치나 |
| --- | --- | --- |
| `theme.json` | 이름·버전·`extends`·`modules` 목록 | 이름 바꾸기, 모듈 추가/교체 |
| `palette.json` | 이름 붙은 원색 | **색을 바꿀 때는 보통 여기만** — 참조하는 모든 역할이 따라 바뀜 |
| `light.json` / `dark.json` | M3 색 역할(primary, surface …) → `{palette.이름}` | 어떤 원색을 어디에 쓸지 바꿀 때 |
| `effects.json` | 순간 효과(glow, 0.9초), 장식선(ornament) | 발광 색 조정. 금속·광택 효과는 넣지 않는다 ([디자인 원칙](../docs/01-design-brief.md)) |
| `surfaces.json` | **면 배치**: 상단 바·내비게이션·장면 블록·인포박스 머리·카드·입력란을 `surface`(일반) / `container`(옅은 면) / `inverse`(반전) / `glass`(흰 서리유리) / `glassInverse`(검은 서리유리) 중 무엇으로 칠할지, 모드별 | 흑백 대비·글래스 구성 바꾸기 |
| `@fonts/presets/<id>.json` | 글꼴 프리셋 연결 | 글꼴 분위기 바꾸기 |

- 필수 색 역할 19개(`outlineVariant` = 머리카락 선, `inverseSurface`·`inverseOnSurface`·`inversePrimary` = 반전 면 포함)가 라이트·다크 **둘 다** 있어야 한다. 대비는 WCAG AA(본문 4.5:1)를 검사한다.
- `extends`: 다른 테마를 물려받고, `modules`에 적은 것만 덮어쓴다. 예) 기본 테마를 물려받아 `palette.json`만 다른 테마.
- **모드**: 기본은 `light`·`dark` 둘 다. `theme.json`의 `modes`로 바꿀 수 있지만, 둘 다가 아니면 `plugin.experimental: true`일 때만 허용(경고). 예: [`lilac-raven-glass`](themes/lilac-raven-glass/)의 `mixed`.
- **글래스**: `effects.<모드>.glass`/`glassInverse`(`tint` 8자리 hex, `border`, `blur`)와 비쳐 보일 배경 `effects.<모드>.backdrop`(`base`, `art`, `shapes`, `frame`)이 필요. 대비는 배경과 합성한 최악값으로 검사. 광택·반사 효과는 넣지 않는다.
- **반전 면**: 라이트에서는 검은 면, 다크에서는 흰 면. 어디에 쓸지는 `surfaces.json`이 정한다. 기본 테마(시안 A)는 전부 일반 면.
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

## 캐릭터·작품에서 테마를 뽑을 때
- 바탕·표면·선·글자(전역)는 원본의 배경 톤을 따른다. 원본 배경이 무채색이면 **무채색**으로 — 캐릭터 색을 전역에 섞지 않는다.
- 캐릭터 색은 강조(주색·보조색·장식선·순간 발광)에만. 금속·광택 효과는 넣지 않는다.
- 예: [`themes/lilac-raven/`](themes/lilac-raven/)

## 새 테마 만들기 (가장 쉬운 방법)
1. `themes/lilac-raven/`을 복사해 `themes/<새-id>/`로 이름을 바꾼다.
2. `theme.json`의 `plugin.id`·`name`을 바꾼다.
3. `palette.json`의 색만 바꾼다. 필요하면 `light.json`/`dark.json`의 연결을 손본다.
4. `python3 tools/theme/build.py` → `tokens/dist/preview.html`로 확인.
