KEY, NAME, IDEA = "quote", "낫표", "「 」 사이에 놓인 한마디 · 대사가 시작되는 자리"
A, B = "M47 31.5H42A10.5 10.5 0 0 0 31.5 42V63", "M61 76.5H66A10.5 10.5 0 0 0 76.5 66V45"
def _g(i, l): return f'<g data-p="open"><path d="{A}" stroke="{i}" stroke-width="10" stroke-linecap="round" fill="none"/></g><g data-p="close"><path d="{B}" stroke="{i}" stroke-width="10" stroke-linecap="round" fill="none"/></g><g data-p="word"><path d="M48 54.001L60 54" stroke="{l}" stroke-width="10" stroke-linecap="round" fill="none"/></g>'
LIGHT_AXIS = (43, 0, 65, 0)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "vi", ["word"], (54, 58)
PLAY = r"""
const a = S.p('open'), b = S.p('close'), w = S.p('word'); S.hide(w); K.set(a, { x: 3, y: 3 }); K.set(b, { x: -3, y: -3 }); S.hide(a, b); S.draw(a, 380, { rev: true }); S.draw(b, 380, { rev: true }); await S.wait(180); K.to(a, { x: 0, y: 0 }, 'drop'); K.to(b, { x: 0, y: 0 }, 'drop'); await S.wait(110);
S.light({ x: 54, y: 54, r: 20, a: 1 }, 320); await S.draw(w, 220); await S.wait(150);
"""
