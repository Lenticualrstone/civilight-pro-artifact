KEY, NAME, IDEA = "corner", "들린 종이", "다음 장으로 넘기려는 순간 · 들린 모서리 밑의 빛"
SHEET = "M44 24H64A13 13 0 0 1 77 37V60C64.500 60 55 70 55 84H44A13 13 0 0 1 31 71V37A13 13 0 0 1 44 24Z"
GLOW = "M77 66V71A13 13 0 0 1 64 84H61C61 74 68 66 77 66Z"
def _g(i, l): return f'<g data-p="glow"><path d="{GLOW}" fill="{l}"/></g><g data-p="sheet"><path d="{SHEET}" fill="{i}"/></g>'
LIGHT_AXIS = (61, 84, 79, 66)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
LIT, DROP = ["glow"], (68, 80)
PLAY = r"""
const s = S.p('sheet'), g = S.org(S.p('glow'), '100% 100%'), e = s.querySelector('path'), D = e.getAttribute('d'), R = r => `M44 24H64A13 13 0 0 1 77 37V${82 - r}C${77 - 12.5 * r / 22} ${82 - r} ${77 - r} ${84 - 14 * r / 22} ${77 - r} 84H44A13 13 0 0 1 31 71V37A13 13 0 0 1 44 24Z`;
S.hide(g); e.setAttribute('d', R(6)); K.set(s, { y: -10, s: .94, o: 0 }); K.to(s, { y: 0, s: 1, o: 1 }, 'drop'); await S.wait(300); K.set(g, { s: .1, o: 0 }); S.show(g); K.to(g, { s: 1, o: 1 }, 'slow'); S.light({ x: 70, y: 76, r: 20, a: 1 }, 360); await S.tween(360, p => e.setAttribute('d', R(6 + 16 * p))); e.setAttribute('d', D); await S.wait(160);
"""
