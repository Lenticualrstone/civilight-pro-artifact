"""index.html 안의 모든 hex 색이 탐정 테마 토큰(tokens/dist/lilac-raven.theme.json)에 있는지 검사한다.

색 팔레트 · 조합 변경 금지(사용자 지시) — 토큰 밖 hex가 하나라도 있으면 실패. rgb()/hsl() 직접 값도 실패.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
theme = json.loads((ROOT / "tokens/dist/lilac-raven.theme.json").read_text(encoding="utf-8"))
allowed = set()


def walk(x):
    if isinstance(x, dict):
        for v in x.values():
            walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)
    elif isinstance(x, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", x):
        allowed.add(x.lower())


walk(theme["schemes"])
walk(theme["palette"])
walk(theme["effects"])

html = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")

# 규칙 예외 블록(사용자 허락, 2026-12-09)만 검사에서 뺀다: HTML <!--rx:begin--> … <!--rx:end-->, CSS · JS /*rx:begin*/ … /*rx:end*/.
# 안에 든 것: 액체 은 · 밀랍 봉인 셰이더와 그 무대 CSS(float 색 · 문양 텍스처의 흑백 · 진홍 밀랍), (나) 서리유리 대비 표의 합성 색.
# 짝이 안 맞거나 겹치면 실패한다. 나머지는 계속 토큰 색만.
TOK = re.compile(r"<!--rx:(begin|end)-->|/\*rx:(begin|end)\*/")
depth, start, kept, n_blocks, last = 0, 0, [], 0, 0
for m in TOK.finditer(html):
    kind = m.group(1) or m.group(2)
    if kind == "begin":
        if depth:
            print("규칙 예외 블록이 겹침:", m.start()); sys.exit(1)
        kept.append(html[last:m.start()]); depth = 1
    else:
        if not depth:
            print("짝 없는 rx:end:", m.start()); sys.exit(1)
        depth = 0; last = m.end(); n_blocks += 1
if depth:
    print("닫히지 않은 rx:begin"); sys.exit(1)
kept.append(html[last:])
print(f"규칙 예외 블록 {n_blocks}개를 검사에서 뺌")
html = "".join(kept)
found = {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", html)}
bad = sorted(found - allowed)
raw = re.findall(r"\b(?:rgba?|hsla?)\(", html)
# 짧은 hex(#fff · #ffff) · 8자리 hex · 이름 색(white · black …)도 잡는다
raw += re.findall(r"#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{8})\b(?![0-9a-fA-F])", html)
raw += re.findall(r"(?:fill|stroke|stop-color|color|background)\s*[:=]\s*[\"']?(?:white|black|gray|grey|silver|gold|red|blue|green)\b", html, re.I)
print(f"hex {len(found)}개, 토큰 밖 {len(bad)}개, 직접 값(rgb · hsl · 짧은/8자리 hex · 이름 색) {len(raw)}개")
if bad or raw:
    print("토큰 밖:", bad, "직접 값:", raw[:10])
    sys.exit(1)
print("통과 — 모든 색이 탐정 테마 토큰")
