KEY, NAME, IDEA = "dawn", "새벽", "어두운 세계의 아래 가장자리에 번지는 첫 빛 · 메인 홈의 일렁임과 같은 원리"
RIM = "M30.370 33.940A31 31 0 1 0 77.630 33.940A27.500 27.500 0 1 1 30.370 33.940Z"
def _g(i, l): return f'<g data-p="ball"><circle cx="54" cy="46.500" r="22.500" fill="{i}"/></g><g data-p="rim"><path d="{RIM}" fill="{l}"/></g>'
LIGHT_AXIS = (24, 0, 84, 0)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
LIT, DROP = ["rim"], (54, 84)
PLAY = r"""
const b = S.p('ball'), r = S.p('rim'); S.hide(r); K.set(b, { s: .7, o: 0 }); K.to(b, { s: 1, o: 1 }, 'drop'); await S.wait(300);
K.set(r, { y: -14, s: .82, o: 0 }); S.show(r); K.to(r, { y: 0, s: 1, o: 1 }, 'slow'); S.light({ x: 54, y: 74, r: 24, a: 1 }, 420); await S.wait(520);
"""
