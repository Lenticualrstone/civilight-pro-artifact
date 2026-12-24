KEY, NAME, IDEA = "match", "성냥", "막 켜진 성냥 한 개비 · 머리를 고르게 감싼 불"
MOVE = "대가 한 획으로 그어지고, 머리에서 불이 일어섬"
NEAR = ["Novel Writing: Candlelight — 초 위의 주황 불꽃 하나", "둥근 머리와 기운 대가 또렷한 성냥 · 불은 머리를 감쌈"]
STICK, HEAD = "M45 81.6L54.6 54.4", "M56.21 61.85A4 4 0 0 1 57.89 59.77A6.3 6.3 0 1 0 48.67 56.51A4 4 0 0 1 48.67 59.19Z"
FIRE = "M56.34 23.26C56.78 22.11 58.25 21.76 59.09 22.66C64.64 28.62 74.4 39.05 74.4 52C74.4 55.36 73.84 58.58 72.71 61.42C72.31 62.41 71.33 63 70.27 63L69.8 63C66.94 63 65.58 59.81 66.21 57.01C66.98 53.58 66.22 49.86 63.86 46.93C59.98 42.12 53.07 41.08 47.94 44.54C44.18 47.08 42.31 51.42 42.77 55.69C43.01 57.92 41.68 60.2 39.44 60.2L38.26 60.2C37.24 60.2 36.27 59.65 35.9 58.7C35.17 56.85 34.8 54.79 34.8 52.6C34.8 40.14 50.84 37.48 56.34 23.26Z"
def _g(i, l): return f'<g data-p="fire"><path d="{FIRE}" fill="{l}"/></g><g data-p="stick"><path d="{STICK}" stroke="{i}" stroke-width="8" stroke-linecap="round" fill="none"/></g><g data-p="head"><path d="{HEAD}" fill="{i}"/></g>'
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
LIGHT_AXIS = (46, 66, 62, 26)
HUE, LIT, DROP = "vi", ["fire"], (70, 60)
PLAY = r"""
const t = S.p('stick'), h = S.p('head'), f = S.org(S.p('fire'), '50% 79%'); S.hide(f); K.set(h, { s: 0 }); await S.draw(t, 250, { ease: K.ease.io }); K.to(h, { s: 1 }, 'fast'); await S.wait(50);
K.set(f, { s: .2, sy: .7, r: -14, o: 0 }); S.show(f); K.to(f, { s: 1, sy: 1, r: 0, o: 1 }, 'drop'); S.light({ x: 55, y: 45, r: 25, a: 1 }, 380); await S.wait(460);
"""
