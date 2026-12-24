KEY, NAME, IDEA = "candle", "촛대", "손에 들고 걷는 촛불 하나 · 어두운 세계를 조금씩 밝혀 나감"
MOVE = "받침 위에 초가 올라서고, 심지에 불이 붙음"
NEAR = ["Novel Writing: Candlelight — 책 모양 초 위의 주황 불꽃", "손잡이 달린 받침 · 먹색 초"]
BODY = "M41.500 53.500A4.500 4.500 0 0 1 46 49H55A4.500 4.500 0 0 1 59.500 53.500V70H41.500Z"
DISH = "M29.700 68.500H65.200C66.600 64.300 70 61.700 73.800 61.700C78.500 61.700 82.200 65.400 82.200 70C82.200 74.600 78.500 78.300 73.800 78.300H65.500C63.900 80 61.700 81 59.300 81H43.500C37.800 81 32.700 77.500 29.600 72.300L28.200 71C27.300 70.100 28 68.500 29.700 68.500Z"
FIRE = "M51 23.500C52.900 29 59.500 32 59.500 37.300C59.500 41.200 56.400 43.500 50.500 43.500C44.800 43.500 41.500 40.900 41.500 36.800C41.500 31.200 49.200 29.200 51 23.500Z"
def _g(i, l): return f'<g transform="translate(-1.200 0)"><g data-p="dish"><path fill-rule="evenodd" d="{DISH}M73.800 67.100A2.900 2.900 0 1 0 73.800 72.900A2.900 2.900 0 1 0 73.800 67.100Z" fill="{i}"/></g><g data-p="wax"><path d="{BODY}" fill="{i}"/></g><g data-p="fire"><path d="{FIRE}" fill="{l}"/></g></g>'
LIGHT_AXIS = (46, 43, 57, 23)
def art(c): return _g(c.ink, c.L)
def mono(): return _g("currentColor", "currentColor")
HUE, LIT, DROP = "am", ["fire"], (50, 42)
PLAY = r"""
const d = S.p('dish'), w = S.org(S.p('wax'), '50% 100%'), f = S.org(S.p('fire'), '50% 100%'); S.hide(f); K.set(d, { x: -8, o: 0 }); K.to(d, { x: 0, o: 1 }, 'drop'); K.set(w, { sy: 0, o: 0 }); await S.wait(120); K.to(w, { sy: 1, o: 1 }, 'drop'); await S.wait(240);
K.set(f, { s: 0, o: 0 }); S.show(f); K.to(f, { s: 1, o: 1 }, 'drop'); S.light({ x: 50, y: 34, r: 24, a: 1 }, 320); await S.wait(380);
"""
