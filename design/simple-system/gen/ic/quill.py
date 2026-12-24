KEY, NAME, IDEA = "quill", "깃펜", "파낸 촉과 매끈한 바깥 깃은 먹 · 깃대 너머로 갓 펴진 안쪽 깃 한 갈래가 빛"
MOVE = "깃펜이 살랑 내려와 촉으로 서고, 접혀 있던 안쪽 깃이 빛으로 펴짐"
NEAR = ["Lite Writer — 비스듬히 누운 검은 통깃 · 뮤블 — 연보라 그러데이션 깃 · Fabula — 곧게 선 흰 깃펜과 아래 획", "곧게 선 자세 · 먹 반 빛 반 · 파낸 촉이 달린 맨 깃대"]
# 촉(41.6, 83.7)에서 깃 끝까지 한 붓. 먹 = 깃대 + 바깥 갈래, 빛 = 안쪽 갈래(깃 결을 따라 갈라진 자리 하나). 두 갈래 사이의 틈이 곧 깃대
PEN = "M41.05 83.38C40.05 79.29 39.93 75.13 40.86 71.04C41.60 67.67 41.62 64.50 40.24 61.95C36.98 56.91 36.17 50.95 38.29 43.98C41.53 33.27 50.68 26.23 63.41 25.27C57.76 34.43 53.21 47.70 50.46 61.42L48.48 72.46C45.56 74.90 43.26 78.36 41.05 83.38Z"
VANE = "M57.36 67.27C59.16 54.28 62.63 42.66 68.50 32.59C72.23 38.81 73.03 45.25 71.27 51.53L62.80 56.62L68.90 57.19C66.17 61.98 62.06 65.37 57.36 67.27Z"
def _g(i, l): p = lambda n, d, c: f'<g data-p="{n}"><path d="{d}" fill="{c}" stroke="{c}" stroke-width="2" stroke-linejoin="round"/></g>'; return f'<g data-p="all">{p("vane", VANE, l)}{p("pen", PEN, i)}</g>'
LIGHT_AXIS = (57, 67, 71, 33)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "vi", ["vane"], (42, 82)
PLAY = r"""
const at = (e, x, y) => { e.style.transformBox = 'view-box'; return S.org(e, `${x}px ${y}px`); };
const a = at(S.p('all'), 42, 84), v = at(S.p('vane'), 57, 67); K.set(v, { r: -30, s: .82, o: 0 }); K.set(a, { x: 9, y: -15, r: 22, o: 0 }); K.to(a, { o: 1 }, 'fast'); K.to(a, { x: 0, y: 0, r: 0 }, [.72, 210]); await S.wait(260);
K.to(v, { r: 0, s: 1, o: 1 }, [.8, 260]); Object.assign(S.lamp, { x: 60, y: 62, r: 8 }); S.light({ x: 68, y: 50, r: 22, a: 1 }, 300); await S.wait(310); S.light({ x: 43, y: 78, r: 14, a: .9 }, 170); await S.wait(170);
"""
