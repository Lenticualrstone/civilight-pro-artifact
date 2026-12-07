# 먹 흑백 (`mono-ink`)

순수 흑백 테마이자 **강조 테마의 바탕 층**. 캐릭터·작품 테마는 이 테마를 `extends`로 물려받고 강조 역할 7개만 덮어쓴다 ([`tokens/README.md`](../../README.md) "흑백 층 + 강조 층").

## 출처
- 회색 12단계: **Radix Colors gray** — Copyright (c) 2022 WorkOS, MIT License (https://github.com/radix-ui/colors). 값은 그대로, `neutral.json`에 저작권 표시.
- 단계 의미와 배치 규칙: [`research/monochrome-accent.md`](../../../research/monochrome-accent.md)

## 역할 배치
| 역할 | 라이트 | 다크 |
| --- | --- | --- |
| 바탕 `background` | N2 `#f9f9f9` | N1 `#111111` (순검정 아님) |
| 카드·시트 `surface` | N1 `#fcfcfc` | N2 `#191919` (올라갈수록 밝게) |
| 컨테이너 `surfaceContainer` | N3 | N3 |
| 머리카락 선 `outlineVariant` / 선 `outline` | N6 / N8 | N6 / N8 |
| 보조 글자 / 글자·제목 | N11 / N12 | N11 / N12 |
| 주색 `primary` | N12 — 보내기 버튼·화자 링 같은 **작은 요소에만** | N12 |
| 선택 표시 `primaryContainer` | N4 | N4 |
| 반전 면 `inverseSurface` | N12 — 스낵바 같은 작고 일시적인 것에만 | N12 |

반전 블록(검은 앱바·장면 띠)·글래스는 쓰지 않는다. 면 배치는 `_base`의 전부 `surface`.

## 고치는 법
회색 값은 `neutral.json`, 어느 단계를 어디에 쓸지는 `light.json`/`dark.json`. 고친 뒤 `python3 tools/theme/build.py`.
