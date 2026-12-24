KEY, NAME, IDEA = "caret", "C와 커서", "Civi 다음에 켜진 커서 · 지금 쓰고 있는 자리가 곧 light의 l"
MOVE = "C가 한 획으로 써지고, 커서가 켜짐"
NEAR = ["Essay Writer — 낱말 끝의 보라 커서", "C 한 글자 · 굵은 막대"]   # 닮은 것, 다른 점. 출처는 research/app-icon-splash-2026-12.md
C_ = "M59.66 42.02A17.25 17.25 0 1 0 59.66 65.98"
def _g(i, l): return f'<g data-p="c"><path d="{C_}" stroke="{i}" stroke-width="10" stroke-linecap="round" fill="none"/></g><g data-p="l"><path d="M77 38.500V69.500" stroke="{l}" stroke-width="10" stroke-linecap="round" fill="none"/></g>'
LIGHT_AXIS = (77, 74, 77.5, 34)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "sk", ["l"], (77, 72)
PLAY = r"""
const c = S.p('c'), l = S.org(S.p('l'), '50% 50%'); S.hide(l); await S.draw(c, 400, { ease: K.ease.io }); K.set(l, { sy: .2, o: 0 }); S.show(l); K.to(l, { sy: 1, o: 1 }, 'drop'); S.light({ x: 77, y: 54, r: 20, a: 1 }, 280); await S.wait(380);
"""
