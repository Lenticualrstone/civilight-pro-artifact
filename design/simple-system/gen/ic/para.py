KEY, NAME, IDEA = "para", "불 켜진 문단", "문단 기호 ¶ · 글이 새로 시작되는 자리에 불이 켜짐"
BOWL = "M46.500 29H44A14 14 0 0 0 44 57H46.500A3.500 3.500 0 0 0 50 53.500V32.500A3.500 3.500 0 0 0 46.500 29Z"
def _g(i, l): return f'<g data-p="bowl"><path d="{BOWL}" fill="{l}"/></g><g data-p="s1"><path d="M60 33V75" stroke="{i}" stroke-width="8" stroke-linecap="round" fill="none"/></g><g data-p="s2"><path d="M74 33V75" stroke="{i}" stroke-width="8" stroke-linecap="round" fill="none"/></g>'
LIGHT_AXIS = (32, 57, 50, 29)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "vi", ["bowl"], (43, 58)
PLAY = r"""
const a = S.p('s1'), b = S.p('s2'), w = S.org(S.p('bowl'), '100% 50%'); S.hide(a, b, w); S.draw(a, 300, { ease: K.ease.io }); await S.wait(110); S.draw(b, 300, { ease: K.ease.io }); await S.wait(190);
K.set(w, { sx: .1, o: 0 }); S.show(w); K.to(w, { sx: 1, o: 1 }, 'drop'); S.light({ x: 42, y: 43, r: 22, a: 1 }, 320); await S.wait(400);
"""
