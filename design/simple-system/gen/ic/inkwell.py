KEY, NAME, IDEA = "inkwell", "잉크병", "두꺼운 유리벽 속에 찰랑이는 잉크가 빛 · 아직 쓰지 않은 이야기의 샘"
MOVE = "병이 묵직하게 앉고, 입으로 들어간 빛이 바닥부터 잉크로 차오름"
NEAR = ["Plotten · Writer Companion — 병에 꽂힌 깃", "깃 없이 병 하나 · 넓은 입술과 짧은 목 · 빛은 고인 잉크의 높이로만"]
JAR = "M43 28.700H65A4.500 4.500 0 0 1 65 37.700H64.500V40.700C64.500 42.200 65.200 43.200 66.500 43.800L75.500 47.900C79.200 49.700 81 52.500 81 56.500V67.700C81 74.900 76.500 79.700 69.300 79.700H38.700C31.500 79.700 27 74.900 27 67.700V56.500C27 52.500 28.800 49.700 32.500 47.900L41.500 43.800C42.800 43.200 43.500 42.200 43.500 40.700V37.700H43A4.500 4.500 0 0 1 43 28.700Z"
WELL = "M35.500 59.900C35.500 58.500 36 57.600 37.200 57C41.900 54.900 47.200 55.200 52.500 57.400C58.200 59.700 64.300 60.200 70.200 57.900C71.700 57.300 72.500 57.800 72.500 59.400V66C72.500 69.400 70.700 71.200 67.300 71.200H40.700C37.300 71.200 35.500 69.400 35.500 66Z"
LIGHT_AXIS = (35, 0, 73, 0)
# 빛은 병 뒤에 깔고 병에 진짜 구멍을 냄: 맞닿은 자리에 실금이 없고, 차오르는 동안 구멍으로만 보임
def _j(i): return f'<g data-p="jar"><path d="{JAR}{WELL}" fill="{i}" fill-rule="evenodd"/></g>'
def art(c): return f'<g data-p="all"><g data-p="ink"><path d="{WELL}" fill="{c.L}" stroke="{c.L}" stroke-width="2"/></g>{_j(c.ink)}</g>'
def mono(): return _j("currentColor")
HUE, LIT, DROP = "sk", ["ink"], (54, 64)
PLAY = r"""
const at = (e, x, y) => { e.style.transformBox = 'view-box'; return S.org(e, `${x}px ${y}px`); };
const a = at(S.p('all'), 54, 80), i = at(S.p('ink'), 54, 72.2); S.hide(i); K.set(a, { y: -14, s: .86, o: 0 }); Object.assign(S.lamp, { x: 54, y: 18, r: 9, a: 0 });
K.to(a, { o: 1 }, 'fast'); K.to(a, { y: 0, s: 1 }, 'drop'); await S.wait(120); S.light({ y: 60, r: 16, a: .9 }, 260); await S.wait(170);
K.set(i, { sy: 0 }); S.show(i); K.to(i, { sy: 1 }, [.72, 200]); S.light({ x: 54, y: 63, r: 25, a: 1 }, 260); await S.wait(430);
"""
