"""17 아이콘과 스플래시: 한눈에 비교 · 방향마다 견본 한 장 + 접은 화면 · 펼친 화면의 스플래시. 그림은 ic/<이름>.py, 움직임의 틀은 anim/splash.py."""
from lib import *; import lib, spec as d, net as n_, ic
from ic.base import *
b = d.b
MOVE = {"mark": "따옴표 하나가 솟고, 둘째가 불꽃으로 켜짐", "stroke": "한 줄이 그대로 솟아 불꽃을 그리고 끝이 말림", "dawn": "어두운 원 뒤에서 빛이 아래로 떠오름",
        "quote": "두 낫표가 그어지며 벌어지고, 그 사이에 한마디가 써짐", "caret": "C가 한 획으로 써지고, 커서가 켜짐",
        "globe": "글줄이 한 줄씩 채워져 세계가 되고, 한 줄에 불이 들어옴"}
# 방향: (닮은 것, 다른 점). 출처와 확인 방법은 research/app-icon-splash-2026-12.md
NEAR = {"mark": ("Motivation — 검은 바탕의 흰 겹따옴표", "여는 따옴표 · 한쪽만 색 불꽃"), "stroke": ("PyTorch — 선으로 그린 불꽃과 점", "바닥 글줄에서 이어진 한 획"),
        "dawn": ("Firefox — 공을 아래에서 감싸는 빛", "검은 원과 초승달뿐 · 꼬리 없음"), "quote": ("Google 렌즈 — 둥근 모서리 틀과 가운데 점", "모서리 둘 · 세로로 긴 낫표"),
        "caret": ("Essay Writer — 낱말 끝의 보라 커서", "C 한 글자 · 굵은 막대"),
        "globe": ("Descript — 끊긴 가로줄의 덩이", "둥근 윤곽 · 한 줄만 색")}
cap = lambda t, st="": sub(t, "line-height: 20px; " + st)
def now(size): return n_.mark(n_._IC[0], size)
def small(f): return row("".join(f(s) for s in (48, 32, 24, 16)), 12)
def look(m):
    """비교 표의 한 줄."""
    return (col(b(m.NAME) + sub(m.IDEA, "line-height: 20px"), 4, "padding-right: 8px"), tile(m, LIGHT, 72), tile(m, DARK, 72), tile(m, LIGHT, 72, one=True), row("".join(themed(m, f, g, 48) for _, f, g in TINT[:2]), 8), small(lambda s: tile(m, LIGHT, s)))
def wall(bg, t, mask):
    g = "".join(f'<span style="width: 33.33%; display: flex; justify-content: center">{tile(m, t, 72, mask, line=False)}</span>' for m in ic.all())
    return f'<div style="flex: 1 1 0; border-radius: 28px; background: {bg}; padding: 32px; display: flex; flex-wrap: wrap; justify-content: center; gap: 32px 0">{g}</div>'
def strip(m):
    """스플래시의 다섯 순간. 화면 한 장을 작게 그린 도식."""
    W, H = 176, 266; body = lambda x: f'<svg data-free aria-hidden="true" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display: block; border-radius: 20px; background: var(--bg); box-shadow: 0 0 0 1px var(--line)">{x}</svg>'
    ic_ = lambda x, y, s: f'<svg x="{x - s/2}" y="{y - s/2}" width="{s}" height="{s}" viewBox="18 18 72 72">{inner(m, LIGHT)}</svg>'
    word = '<text x="92" y="53" font-size="16" font-weight="700" letter-spacing="-.4" fill="#1F1F22" text-anchor="middle" font-family="Pretendard, sans-serif">Civilight</text>'; hue = lambda i, x, r, a: f'<radialGradient id="ig{i}"><stop offset="0" stop-color="{LIGHT.hues[i]}" stop-opacity="{a}"/><stop offset="1" stop-color="{LIGHT.hues[i]}" stop-opacity="0"/></radialGradient><ellipse cx="{x}" cy="{H}" rx="{r}" ry="30" fill="url(#ig{i})"/>'
    glow = "".join(hue(i, x, 52, .7) for i, x in enumerate((24, 64, 104, 144))); hint = "".join(f'<rect x="16" y="{y}" width="{W - 32}" height="{h}" rx="{r}" fill="#EFEFF0"/>' for y, h, r in ((74, 22, 11), (112, 26, 10), (150, 34, 10), (192, 34, 10)))
    F = [("0초", "빈 바탕", ""), ("0.1 – 0.6초", "아이콘이 그려짐", ic_(84, 133, 76)), ("0.8초", "아이콘은 위로, 빛 한 방울은 아래로", ic_(60, 74, 34) + f'<ellipse cx="86" cy="186" rx="3" ry="8" fill="{LIGHT.hues[0]}"/>'), ("1초", "이름 옆에 앉고, 빛은 바닥에 고임", ic_(44, 47, 22) + word + glow), ("1.3초", "메인 홈", ic_(44, 47, 22) + word + hint + glow)]
    return '<div style="display: flex; gap: 48px">' + "".join(col(body(x) + col(b(t) + cap(s), 0), 12, f"width: {W}px; flex: none") for t, s, x in F) + "</div>"
def spec():
    head = ("방향", "흰 바탕", "검은 바탕", "빛을 한 색으로", "테마 아이콘", "48 · 32 · 24 · 16")
    cur = (col(b("지금 아이콘") + sub("한 색 펜촉 불꽃", "line-height: 20px"), 4), now(72), "", "", "", small(now))
    near = [(b(m.NAME), NEAR[m.KEY][0], NEAR[m.KEY][1]) for m in ic.all() if m.KEY in NEAR]
    return d.doc("아이콘과 스플래시", "모양은 먹 한 색 · 빛은 한 곳에만 · 메인 홈의 일렁임과 같은 네 색",
      d.sec("한눈에", d.table(head, [cur] + [look(m) for m in ic.all()], "minmax(0, 1fr) 96px 96px 112px 120px 176px")),
      d.sec("홈 화면에서", row(wall("#D5D9E2", LIGHT, "squircle") + wall("#23262E", DARK, "circle"), 24, "align-items: stretch"), "왼쪽은 밝은 배경 · 둥근 네모, 오른쪽은 어두운 배경 · 원"),
      d.sec("스플래시의 흐름", strip(ic.load("mark")), "방향마다 다른 것은 아이콘이 그려지는 장면뿐 · 끝은 모두 메인 홈으로 이어짐"),
      d.sec("규칙", d.table(("", ""), [
        (b("크기"), "108 캔버스 · 그림은 지름 66의 원 안 · 어떤 모양으로 잘려도 그대로"),
        (b("색"), "먹과 바탕 + 빛 하나 · 빛을 한 색으로 바꾼 판도 함께"),
        (b("테마 아이콘"), "한 색으로도 읽히도록 겹치지 않고 틈으로 나눔"),
        (b("아이콘이 앉는 자리"), "메인 홈의 이름 옆 · 고른 아이콘이 그대로 남음"),
        (b("길이"), "창이 열린 뒤 1.3초 안팎 · 한 번만 · 반복과 번쩍임 없음"),
        (b("동작 줄이기"), "장면 없이 바로 메인 홈"),
        (b("펼친 화면"), "같은 장면 · 빛은 본문 종이의 바닥에 고임")], "200px minmax(0, 1fr)")),
      *([d.sec("닮은 로고", d.table(("방향", "닮은 것", "다른 점"), near, "160px minmax(0, 1fr) minmax(0, 1fr)"), "헷갈릴 만한 것만 · 상표 확인은 고른 뒤 따로")] if near else []),
      d.sec("앱에서", d.table(("", ""), [
        (b("시스템 스플래시"), "빈 바탕만 · 그림은 앱의 첫 화면이 이어서 그림 · 아이콘을 바꿔도 같은 방식"),
        (b("구글의 권장과 다른 점"), "권장은 1초 이하 · 건너뛰기 가능 — 앞서 정한 대로 끝까지 한 번 재생")], "200px minmax(0, 1fr)")))
def card(m):
    """방향 하나의 견본. 접은 화면의 스플래시와 높이가 같다."""
    big = row(tile(m, LIGHT, 256, "circle") + tile(m, DARK, 256, "squircle"), 32, "justify-content: center; align-items: flex-start")
    one = lambda t, x: col(x + cap(t, "text-align: center"), 8, "align-items: center")
    mid = row(one("한 색", tile(m, LIGHT, 72, "squircle", one=True)) + one("한 색", tile(m, DARK, 72, "squircle", one=True)) + "".join(one(t, themed(m, f, g, 72)) for t, f, g in TINT), 0, "justify-content: space-between; align-items: flex-start")
    sm = row(small(lambda s: tile(m, LIGHT, s)) + small(lambda s: tile(m, DARK, s)) + small(lambda s: themed(m, TINT[0][1], TINT[0][2], s)), 0, "justify-content: space-between")
    return f'<div style="width: 100%; height: 100%; box-sizing: border-box; padding: 40px; display: flex; flex-direction: column; justify-content: space-between">' + col(h1(m.NAME, 28) + para(m.IDEA, "font-size: 16px; line-height: 26px; color: var(--sub)"), 4) + big + mid + sm + col(b("스플래시") + cap(MOVE[m.KEY], "font-size: 15px; line-height: 24px"), 2) + "</div>"
def boards(SP):
    import anim.splash as sp
    out = [("", [SP("icon/Rule", "아이콘과 스플래시", spec)])]
    for m, (name, bs) in zip(ic.all(), sp.BOARDS): out.append((name, [(f"icon/{m.KEY.capitalize()}", name, (lambda m=m: card(m)), {}, (640, 879))] + bs))
    return out
