KEY, NAME, IDEA = "book", "열리는 책", "표지가 막 들린 책 · 벌어진 틈의 책장이 통째로 빛"
MOVE = "세워 둔 책이 비스듬히 기대며 표지가 들리고, 책등에서 책장 끝까지 빛이 번짐"
NEAR = ["Apple Books · Tale — 앞에서 본 펼친 책", "비스듬히 기댄 한 권 · 한쪽만 벌어진 표지 · 빛은 그 틈에만"]
SEAT = "translate(54.300 54.500) rotate(-11) scale(.96) translate(-54 -54)"
FRONT = "M42.500 23H67A6.500 6.500 0 0 1 73.500 29.500V53.500A6 6 0 0 1 68.500 59.400L45 63.200A4.700 4.700 0 0 0 40.500 68H33.500V32A9 9 0 0 1 42.500 23Z"
BACK = "M33.500 67H40.500A7.500 7.500 0 0 0 48 74.500H69.250A4.300 4.300 0 0 1 69.250 83.100H46A12.500 12.500 0 0 1 33.500 70.600Z"
PAGE = "M39 62L70.300 56V76H39Z"   # 표지 뒤에 깔아 두 표지가 잘라 냄
def _g(i, l=None): return f'<g data-p="book"><g transform="{SEAT}">' + (f'<g data-p="page"><path d="{PAGE}" fill="{l}"/></g>' if l else "") + f'<g data-p="back"><path d="{BACK}" fill="{i}"/></g><g data-p="front"><path d="{FRONT}" fill="{i}"/></g></g></g>'
LIGHT_AXIS = (40, 0, 72, 0)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor")   # 한 색에서는 표지 사이의 틈이 곧 빛
HUE, LIT, DROP = "am", ["page"], (66, 66)
PLAY = r"""
const at = (e, x, y) => { e.style.transformBox = 'view-box'; return S.org(e, `${x}px ${y}px`); };
const b = at(S.p('book'), 47, 86), f = at(S.p('front'), 33.5, 23), g = at(S.p('page'), 39, 68); S.hide(g); K.set(b, { r: 14, y: -8, o: 0 }); K.set(f, { sy: 1.1 }); K.to(b, { r: 0, y: 0, o: 1 }, 'drop'); await S.wait(250);
K.to(f, { sy: 1 }, 'drop'); K.set(g, { sx: 0 }); S.show(g); K.to(g, { sx: 1 }, [1, 260]); Object.assign(S.lamp, { x: 48, y: 68, r: 8 }); S.light({ x: 64, y: 65, r: 24, a: 1 }, 380); await S.wait(450);
"""
