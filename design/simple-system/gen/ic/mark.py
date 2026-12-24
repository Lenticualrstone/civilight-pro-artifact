KEY, NAME, IDEA = "mark", "따옴표 불꽃", "여는 따옴표 둘 · 꼬리가 불꽃처럼 솟음"
MOVE = "따옴표 하나가 솟고, 둘째가 불꽃으로 켜짐"
NEAR = ["Motivation — 검은 바탕의 흰 겹따옴표", "여는 따옴표 · 한쪽만 색 불꽃"]   # 닮은 것, 다른 점. 출처는 research/app-icon-splash-2026-12.md
def q(x, y=65): return f"M{x-12.5} {y}C{x-12.5} {y-16} {x-5} {y-27} {x+8} {y-34}C{x+5.500} {y-26} {x+5.500} {y-18} {x+8} {y-9.600}A12.500 12.500 0 1 1 {x-12.5} {y}Z"
def _g(i, l): return f'<g data-p="a"><path d="{q(38.5)}" fill="{i}"/></g><g data-p="b"><path d="{q(69.5)}" fill="{l}"/></g>'
LIGHT_AXIS = (58, 78, 80, 34)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "sk", ["b"], (69.5, 76)
PLAY = r"""
const a = S.org(S.p('a'), '46% 74%'), b = S.org(S.p('b'), '46% 74%'); S.hide(b); K.set(a, { s: 0, r: -30, o: 0 }); K.to(a, { s: 1, r: 0, o: 1 }, 'drop'); await S.wait(200);
K.set(b, { s: 0, r: -30, o: 0 }); S.show(b); K.to(b, { s: 1, r: 0, o: 1 }, 'drop'); S.light({ x: 68, y: 60, r: 22, a: 1 }, 360); await S.wait(390);
"""
