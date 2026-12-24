KEY, NAME, IDEA = "stroke", "한 붓 불꽃", "한 줄로 쓴 글이 그대로 솟아 불꽃이 됨 · 지금 아이콘을 한 획으로 다시 씀"
A = "M36.4 77.09L55.43 77.09C66.41 77.09 72.62 69.92 72.62 60.85C72.62 48.44 59.73 44.14 59.25 30.29"
B = "M59.250 30.290C51.130 36.020 41 44.500 41 54.200C41 60 45.400 63.400 50.180 63.400C54.200 63.400 56.900 61.400 58 58.700"
def _g(i, l): p = lambda n, d, c: f'<g data-p="{n}"><path d="{d}" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>'; return p("line", A, i) + p("curl", B, l)
LIGHT_AXIS = (40, 66, 62, 30)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "sk", ["curl"], (52, 66)
PLAY = r"""
const a = S.p('line'), b = S.p('curl'); S.hide(a, b); await S.draw(a, 380, { ease: K.ease.io }); S.light({ x: 56, y: 36, r: 16, a: .9 }, 160); S.light({ x: 48, y: 58, r: 20, a: 1 }, 380); await S.draw(b, 320, { ease: K.ease.out }); await S.wait(140);
"""
