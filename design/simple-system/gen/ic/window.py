KEY, NAME, IDEA = "window", "불 켜진 창", "늦은 밤 혼자 켜진 창 한 칸 · 이야기를 쓰는 사람의 방"
MOVE = "창살이 세워지고, 한 칸에 불이 켜짐"
NEAR = ["Lantern Tales — 창살 있는 금빛 아치 창", "네 칸으로 나뉜 먹 · 한 칸만 빛"]
# 아치 창을 네 칸으로 나눔. 칸 사이 6
def _p(): return {"tl": "M51 26V53H32.500V47C32.500 35.500 40.300 27.400 51 26Z", "tr": "M57 26C67.700 27.400 75.500 35.500 75.500 47V53H57Z", "bl": "M32.500 59H51V81H39.500A7 7 0 0 1 32.500 74Z", "br": "M57 59H75.500V74A7 7 0 0 1 68.500 81H57Z"}
def _g(i, l): return "".join(f'<g data-p="{n}"><path d="{d}" fill="{l if n == "br" else i}"/></g>' for n, d in _p().items())
LIGHT_AXIS = (57, 81, 76, 59)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "am", ["br"], (66, 78)
PLAY = r"""
const o = [['tl', 6, 6], ['tr', -6, 6], ['bl', 6, -6]], b = S.p('br'); S.hide(b); o.forEach(([n]) => K.set(S.p(n), { o: 0, s: .8 })); o.forEach(([n, x, y], i) => { K.set(S.p(n), { x, y }); K.after(i * 60, () => K.to(S.p(n), { x: 0, y: 0, s: 1, o: 1 }, 'drop')); }); await S.wait(320);
K.set(b, { o: 0 }); S.show(b); K.to(b, { o: 1 }, 'base'); S.light({ x: 66, y: 70, r: 24, a: 1 }, 320); await S.wait(380);
"""
