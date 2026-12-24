KEY, NAME, IDEA = "desk", "지구본", "책상 위의 지구본 · 팔에 걸린 세계 하나가 빛 · 직접 지은 세계"
MOVE = "받침에서 팔이 한 획으로 휘어 오르고, 그 안에 세계가 돌며 들어와 멎음"
NEAR = ["GLOBE Observer — 지구와 돋보기", "지도 없는 빛의 공 · 받침과 팔이 있는 책상 위의 물건"]
# 팔 = 가운데 (60.2, 50.3) 반지름 23.7의 호(굵기 8), 공 반지름 14, 둘 사이 5.7. 오른쪽 위로 열린 팔
ARM = "M60.2 74.00A23.7 23.7 0 1 1 65.13 27.12"
def _g(i, l): return f'<g data-p="base"><rect x="37.700" y="75.900" width="33" height="8" rx="4" fill="{i}"/></g><g data-p="arm"><path d="{ARM}" stroke="{i}" stroke-width="8" stroke-linecap="round" fill="none"/></g><g data-p="ball"><circle cx="60.200" cy="50.300" r="14" fill="{l}"/></g>'
LIGHT_AXIS = (50, 60, 70, 40)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "vi", ["ball"], (60, 57)
PLAY = r"""
const at = (e, x, y) => { e.style.transformBox = 'view-box'; return S.org(e, `${x}px ${y}px`); };
const b = at(S.p('base'), 54.5, 84), a = S.p('arm'), g = at(S.p('ball'), 60.2, 50.3); S.hide(a, g); K.set(b, { y: -12, sx: .5, o: 0 }); K.to(b, { o: 1 }, 'fast'); K.to(b, { y: 0, sx: 1 }, 'drop'); await S.wait(120);
await S.draw(a, 280, { ease: K.ease.io }); K.set(g, { x: 9, y: -9, s: .3, r: -120, o: 0 }); S.show(g); K.to(g, { x: 0, y: 0, s: 1, r: 0, o: 1 }, [1, 420]); Object.assign(S.lamp, { x: 65, y: 45, r: 8 }); S.light({ x: 60, y: 50, r: 24, a: 1 }, 300); await S.wait(360);
"""
