KEY, NAME, IDEA = "paren", "괄호 등불", "대본의 지문을 싸는 괄호 ( ) · 사이에 불꽃 하나"
A, B, F = "M37.500 32C28.500 45 28.500 63 37.500 76", "M70.500 32C79.500 45 79.500 63 70.500 76", "M56.500 31C56 40 67 45 67 57.500A13 13 0 0 1 41 57.500C41 51 44 47 46.500 42.500C48 45 49 46 51 46.700C50.500 40.500 52.500 35 56.500 31Z"
def _g(i, l): return f'<g data-p="open"><path d="{A}" stroke="{i}" stroke-width="9.500" stroke-linecap="round" fill="none"/></g><g data-p="close"><path d="{B}" stroke="{i}" stroke-width="9.500" stroke-linecap="round" fill="none"/></g><g data-p="flame"><path d="{F}" fill="{l}"/></g>'
LIGHT_AXIS = (44, 70, 62, 34)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
LIT, DROP = ["flame"], (54, 68)
PLAY = r"""
const a = S.p('open'), b = S.p('close'), f = S.org(S.p('flame'), '50% 100%'); S.hide(f); K.set(a, { x: 12, o: 0 }); K.set(b, { x: -12, o: 0 }); K.to(a, { o: 1 }, 'fast'); K.to(b, { o: 1 }, 'fast'); await S.wait(200);
K.to(a, { x: 0 }, 'drop'); K.to(b, { x: 0 }, 'drop'); await S.wait(150); K.set(f, { s: .2, o: 0 }); S.show(f); K.to(f, { s: 1, o: 1 }, 'drop'); S.light({ x: 54, y: 56, r: 24, a: 1 }, 320); await S.wait(420);
"""
