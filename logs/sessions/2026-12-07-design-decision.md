# 2026-12-07 · 디자인 방향 확정 (시안 A)

## 요청
세 시안 중 A가 가장 좋음. B·C는 억지 은빛·광택 효과, 과한 색 사용이 문제.

## 한 일
- `origin/design/a-quiet-ink` → main 병합 (노트 충돌 정리). 시안 토큰은 `design/a-quiet-ink/tokens-draft.json`으로 옮겨 기록용으로 보관.
- 기본 테마(`tokens/themes/civilight-default/`) v0.3.0: A의 색, `outlineVariant`(머리카락 선), 다크 잉크 `#E4E9FF`, 다크 글로우, 금속 그라디언트 제거, `effects.moment.duration = 900ms`.
- `_base/shape.json`: A의 블록 모양 치수(`blockScene` 0dp, `blockNote` 14dp), `cornerLarge` 24dp.
- 글꼴 프리셋 `reading-myeongjo`를 기본으로.
- 라일락 레이븐: 금속 그라디언트 제거, `outlineVariant` 추가.
- `tools/theme/build.py`: `outlineVariant`를 필수 역할로, 미리보기를 A 모양 언어로.
- 문서: 디자인 브리프 0절(확정 방향 + 하지 말 것), 범위 문서 색 표, `AGENTS.md` 7번, `design/README.md`.

## 결정
- 디자인 기준 = 시안 A. 은색은 선으로만, 강조색은 동작에만, 발광은 두 순간 0.9초만.
- B·C 브랜치는 지우지 않고 참고용으로 둔다.

## 남은 일
- A README의 남은 문제: 명조 웹폰트 용량(앱은 서브셋), 커버 화면 지침 들여쓰기, 마인드맵 핀치 줌, 다크 머리카락 선 OLED 확인.
- 앱 저장소 모듈 스캐폴딩 (사용자 확인 후).
