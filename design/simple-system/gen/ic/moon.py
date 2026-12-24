KEY, NAME, IDEA = "moon", "달과 글줄", "그믐달의 품에 놓인 두 줄 · 지금 막 쓰는 아랫줄이 빛"
MOVE = "달이 호를 그리며 떠오르고, 품 안에 짧은 줄과 긴 줄이 차례로 써짐"
NEAR = ["Temenos Dream — 달 아래로 짧아지는 가로줄 셋", "줄은 달의 오목한 품 안에 · 두 줄뿐 · 빛은 아랫줄에만"]
# 바깥 원 (55, 52) R30에서 안쪽 원 (68.5, 40) r24.5를 뺀 초승달. 두 뿔은 반지름 3의 원으로 둥글림
MOON = "M80.84 67.23A30 30 0 1 1 42.9 24.55A3 3 0 0 1 46.77 28.68A24.5 24.5 0 0 0 77.2 62.9A3 3 0 0 1 80.84 67.23Z"
def _l(n, d, c): return f'<g data-p="{n}"><path d="{d}" stroke="{c}" stroke-width="8.500" stroke-linecap="round" fill="none"/></g>'
def _g(i, l): return f'<g data-p="moon"><path d="{MOON}" fill="{i}"/></g>' + _l("one", "M60.500 33.500L70 33.500", i) + _l("two", "M61.500 48L80 48", l)
LIGHT_AXIS = (57, 0, 85, 0)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "sk", ["two"], (71, 49)
PLAY = r"""
const at = (e, x, y) => { e.style.transformBox = 'view-box'; return S.org(e, `${x}px ${y}px`); };
const m = at(S.p('moon'), 55, 99), p = S.p('one'), q = S.p('two'); S.hide(p, q); K.set(m, { r: -30, s: .86, o: 0 }); K.to(m, { r: 0, s: 1, o: 1 }, 'slow'); await S.wait(280);
await S.draw(p, 130); Object.assign(S.lamp, { x: 62, y: 48, r: 8 }); S.light({ x: 73, y: 48, r: 22, a: 1 }, 260); await S.draw(q, 250, { ease: K.ease.io }); await S.wait(100);
"""
