KEY, NAME, IDEA = "globe", "글줄 세계", "대본의 글줄이 모여 둥근 세계 하나가 됨"
# 줄마다 (높이, 토막의 처음과 끝). 반지름 28.5의 원 안에 맞춤
BARS = [(28, [(42.3, 65.7)]), (41, [(28.6, 35), (48, 79.4)]), (54, [(25.5, 58), (71, 82.5)]), (67, [(28.6, 50), (63, 79.4)]), (80, [(42.3, 65.7)])]
HOT = (3, 0)
def _g(i, l): return "".join(f'<g data-p="b{n}{k}"><path d="M{a} {y}.001L{b} {y}" stroke="{l if (n, k) == HOT else i}" stroke-width="9" stroke-linecap="round" fill="none"/></g>' for n, (y, xs) in enumerate(BARS) for k, (a, b) in enumerate(xs))
LIGHT_AXIS = (25, 0, 54, 0)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
LIT, DROP = ["b30"], (39, 72)
PLAY = r"""
const N = ['b00', 'b10', 'b11', 'b20', 'b21', 'b31', 'b40'].map(S.p), l = S.p('b30'); S.hide(l, ...N); N.forEach((e, i) => S.wait(i * 60).then(() => S.draw(e, 240))); await S.wait(400);
S.light({ x: 40, y: 67, r: 20, a: 1 }, 320); await S.draw(l, 280); await S.wait(170);
"""
