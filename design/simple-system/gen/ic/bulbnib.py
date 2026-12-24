KEY, NAME, IDEA = "bulbnib", "펜촉 전구", "필라멘트 자리에 펜촉이 켜진 전구"
MOVE = "전구가 꼭지쇠에 내려앉고, 그 속에 펜촉이 내려서며 켜짐"
NEAR = ["Writing Prompts — 꼭지 아래가 연필로 이어진 기운 전구", "온전한 전구 · 펜촉은 유리 속의 빛으로만"]
GLASS, BASE = "M54 21.5C68 21.5 79.4 32.8 79.4 46.8C79.4 54.8 76 60.1 71.2 64.1C68.74 66.17 66.93 67.95 66.05 70.25C65.57 71.49 64.51 72.5 63.18 72.5L44.82 72.5C43.49 72.5 42.43 71.49 41.95 70.25C41.07 67.95 39.26 66.17 36.8 64.1C32 60.1 28.6 54.8 28.6 46.8C28.6 32.8 40 21.5 54 21.5Z", "M46.8 82.1L61.2 82.1"
NIB = "M48.16 30.25C48.37 29.55 48.95 29 49.67 29L58.33 29C59.05 29 59.63 29.55 59.84 30.25C61.39 35.62 69.2 37.32 69.2 44.4C69.2 52.35 62.92 55.97 58.6 63.92C58.12 64.81 56.75 64.53 56.75 63.51L56.75 48.81C58.4 47.62 59.1 45.5 58.47 43.56C57.85 41.61 56.04 40.3 54 40.3C51.96 40.3 50.15 41.61 49.53 43.56C48.9 45.5 49.6 47.62 51.25 48.81L51.25 63.51C51.25 64.53 49.88 64.81 49.4 63.92C45.08 55.97 38.8 52.35 38.8 44.4C38.8 37.32 46.61 35.62 48.16 30.25Z"   # 틈은 숨구멍에서 끝까지 열림
def _base(i): return f'<g data-p="base"><path d="{BASE}" stroke="{i}" stroke-width="8" stroke-linecap="round" fill="none"/></g>'
def art(c): return f'<g data-p="glass"><path d="{GLASS}" fill="{c.ink}"/></g>' + _base(c.ink) + f'<g data-p="nib"><path d="{NIB}" fill="{c.L}"/></g>'
def mono(): return f'<path d="{GLASS}{NIB}" fill="currentColor" fill-rule="evenodd"/>' + _base("currentColor")
LIGHT_AXIS = (44, 62, 64, 32)
HUE, LIT, DROP = "sk", ["nib"], (54, 66)
PLAY = r"""
const g = S.org(S.p('glass'), '50% 100%'), b = S.p('base'), f = S.p('nib'); S.hide(f, b); K.set(g, { y: -9, s: .92, o: 0 }); S.draw(b, 180, { ease: K.ease.out }); await S.wait(60); K.to(g, { y: 0, s: 1, o: 1 }, 'drop'); await S.wait(210);
S.org(f, '50% 100%'); K.set(f, { y: -8, s: .7, o: 0 }); S.show(f); K.to(f, { y: 0, s: 1, o: 1 }, 'drop'); S.light({ x: 54, y: 48, r: 26, a: 1 }, 380); await S.wait(480);
"""
