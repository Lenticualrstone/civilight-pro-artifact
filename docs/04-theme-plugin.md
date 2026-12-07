# 04 · 테마 · 플러그인 (제안)

목표: **테마 추가 같은 단순한 변경은 앱을 다시 빌드하지 않고** 파일을 불러오거나 내려받아 반영한다.

## 1. 원칙
- 플러그인은 **데이터만** 담는다 (JSON, 이미지, 폰트). 실행 코드(dex, so, 스크립트)를 내려받아 실행하지 않는다 — Google Play의 "기기·네트워크 악용" 정책상 앱 밖에서 받은 실행 코드는 금지.
- 앱은 플러그인을 **검증 → 설치(앱 내부 저장소에 복사) → 적용**한다. 깨진 플러그인은 거부하고 기본값으로 돌아간다.

## 2. 플러그인 종류 (처음에는 1~2개만)
| type | 내용 | 시작 시점 |
| --- | --- | --- |
| `theme` | 색(라이트/다크), 모양(코너), 글꼴 프리셋, 그라디언트 | v1 |
| `font-preset` | 화면 역할별 글꼴 (명조·프리텐다드·고딕 등, `tokens/fonts/presets`) | v1 |
| `page-template` | 위키 페이지 섹션 구성(인물/용어/설정 등) | v1 |
| `icon-pack` | 캐릭터 기본 아이콘·노드 아이콘 (SVG/PNG) | 나중 |

## 3. 패키지 형식 `.cvlx`
`.cvlt`과 같은 zip 규칙 (첫 엔트리 `mimetype` = `application/vnd.civilight.plugin+zip`).
```
mimetype
plugin.json        # id, type, name, version, minAppSchema
theme.json         # type=theme 일 때: tools/theme/build.py가 만든 병합본 (tokens/dist/<id>.theme.json)
fonts/…            # 선택, OFL 등 재배포 가능한 폰트만
```
단일 테마는 zip 없이 `theme.json` 파일 하나만 불러와도 된다.

## 4. 테마 토큰 형식
- **DTCG 스타일**: [W3C Design Tokens Community Group 형식](https://www.designtokens.org/) 2025.10판의 `$type`/`$value`/참조(`{palette.navyBlue}`)/`$extensions` 구조를 빌리되, 손으로 쓰기 쉽게 **단순화**했다 — 색은 hex 문자열, 크기는 `"8dp"` 문자열, 그라디언트는 색 배열. 정식 DTCG(색 객체 `{colorSpace, components}`, 크기 `{value, unit}`)와의 변환은 `core:plugin` 로더(가져오기)와 Style Dictionary(내보내기)에서 처리한다. (2026-09 편집 초안은 "구현 금지" 표시이므로 따르지 않음)
- Material Theme Builder JSON(도구는 보관 상태)은 **가져오기 형식으로만** 지원.
- 의미 이름은 **Material 3 색 역할**(primary, onPrimary, surface, surfaceContainer, outline …)과 1:1 → Compose `ColorScheme`에 바로 매핑.
- `light`와 `dark` 두 스킴이 **둘 다 있어야** 설치된다 (모든 테마 다크 모드 대응 요구사항).
- 빠진 역할은 [MaterialKolor](https://github.com/jordond/MaterialKolor)(MIT, material-color-utilities 기반)로 시드 색(primary)에서 계산해 채운다 → 최소 테마 팩 = 시드 색 + 몇 개 덮어쓰기.
- 기본 테마: [`tokens/themes/lilac-raven/`](../tokens/themes/lilac-raven/) → 병합본 [`tokens/dist/lilac-raven.theme.json`](../tokens/dist/lilac-raven.theme.json). 기본 테마는 `plugin.default: true`로 표시하고 정확히 하나여야 한다. 빌드가 테마 목록 [`tokens/dist/index.json`](../tokens/dist/index.json)(`default`, `themes`)을 만든다 — 앱은 이 목록으로 내장 테마와 기본값을 읽는다.

## 4-1. 모듈 구조 (편집용)
테마는 **편집할 때는 여러 모듈 파일, 앱에 넣을 때는 병합본 하나**다. 자세한 편집법은 [`tokens/README.md`](../tokens/README.md).
```
tokens/themes/
  _base/                 # 모든 테마가 물려받는 공통 모듈 (abstract)
    theme.json  shape.json  typography.json
  <theme-id>/
    theme.json           # 매니페스트: plugin 정보, extends, modules 목록
    palette.json         # 원색(이름 붙은 색). 여기만 바꾸면 참조하는 모든 역할이 따라 바뀜
    light.json           # 라이트 스킴: M3 색 역할 → {palette.*} 참조
    dark.json            # 다크 스킴
    effects.json         # 순간 발광·장식선 (라이트/다크)
    surfaces.json        # 면 배치: 부분별 surface | container | inverse (라이트/다크)
    (shape.json …)       # 필요하면 _base 모듈을 덮어쓰기
tokens/dist/<id>.theme.json   # 병합·참조 해석·검증 완료본 (앱·.cvlx가 읽는 것)
```
- `extends`로 다른 테마를 물려받고, `modules`에 적은 파일만 덮어쓴다 (깊은 병합, 뒤가 이김).
- `tools/theme/build.py`: 병합 → 참조 해석 → 검증(라이트·다크 필수 역할, hex, WCAG 대비) → `tokens/dist/`에 병합본과 `preview.html` 생성. 오류가 있으면 실패.
- 앱의 `core:plugin` 로더도 같은 규칙(병합본만 읽음)을 쓴다. 모듈형 폴더를 그대로 넣고 싶으면 나중에 로더에 병합 단계를 추가한다.

## 5. 앱 쪽 구조
- `core:designsystem` — 토큰 → `ColorScheme`/`Shapes`/`Typography` 변환, `CivilightTheme { }` 컴포저블
- `core:plugin` — 플러그인 파일 검증·설치·목록·제거 (형식 버전 확인, 크기 제한, 필수 필드)
- `feature:settings` — 설정 > 테마 화면 (미리보기, 불러오기, 다운로드 URL 입력)
- 적용은 런타임 상태(`StateFlow<ThemeTokens>`)로, 재시작 없이 바뀐다.
