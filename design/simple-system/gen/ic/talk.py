KEY, NAME, IDEA = "talk", "주고받는 말", "앱 안의 말풍선 모양 그대로 · 한 사람이 묻고 한 사람이 답함"
A = "M31 31.5H56.500A10.500 10.500 0 0 1 56.500 52.500H38.500A10.500 10.500 0 0 1 28 42V34.500A3 3 0 0 1 31 31.500Z"
B = "M77 55.500H51.500A10.500 10.500 0 0 0 51.500 76.500H69.500A10.500 10.500 0 0 0 80 66V58.500A3 3 0 0 0 77 55.500Z"
def _g(i, l): return f'<g data-p="a"><path d="{A}" fill="{i}"/></g><g data-p="b"><path d="{B}" fill="{l}"/></g>'
LIGHT_AXIS = (41, 0, 80, 0)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
LIT, DROP = ["b"], (60, 76)
PLAY = r"""
const a = S.org(S.p('a'), '0% 0%'), b = S.org(S.p('b'), '100% 100%'); S.hide(b); K.set(a, { s: .5, y: 5, o: 0 }); K.to(a, { s: 1, y: 0, o: 1 }, 'drop'); await S.wait(330);
K.set(b, { s: .5, y: 5, o: 0 }); S.show(b); K.to(b, { s: 1, y: 0, o: 1 }, 'drop'); S.light({ x: 60, y: 66, r: 24, a: 1 }, 340); await S.wait(500);
"""
