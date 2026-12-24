KEY, NAME, IDEA = "globe", "글줄 세계", "대본의 글줄이 모여 둥근 세계 하나가 됨"
MOVE = "글줄이 한 줄씩 채워져 세계가 되고, 한 줄에 불이 들어옴"
NEAR = ["Descript — 끊긴 가로줄의 덩이", "둥근 윤곽 · 한 줄만 색"]   # 닮은 것, 다른 점. 출처는 research/app-icon-splash-2026-12.md
# 줄마다 (높이, 토막의 처음과 끝). 반지름 28.5의 원 안에 맞추고 틈은 6 이상
BARS = [(28.5, [(41.3, 66.7)]), (45.5, [(26.8, 45), (60, 81.2)]), (62.5, [(26.8, 57.5), (72.5, 81.2)]), (79.5, [(41.3, 66.7)])]
HOT = (1, 1)
def _g(i, l): return "".join(f'<g data-p="b{n}{k}"><path d="M{a} {y}L{b} {y}" stroke="{l if (n, k) == HOT else i}" stroke-width="9" stroke-linecap="round" fill="none"/></g>' for n, (y, xs) in enumerate(BARS) for k, (a, b) in enumerate(xs))
LIGHT_AXIS = (56, 0, 86, 0)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "pk", ["b11"], (71, 52)
PLAY = r"""
const N = ['b00', 'b10', 'b20', 'b21', 'b30'].map(S.p), l = S.p('b11'); S.hide(l, ...N); N.forEach((e, i) => S.wait(i * 85).then(() => S.draw(e, 240))); await S.wait(400);
S.light({ x: 71, y: 46, r: 20, a: 1 }, 300); await S.draw(l, 240); await S.wait(170);
"""
