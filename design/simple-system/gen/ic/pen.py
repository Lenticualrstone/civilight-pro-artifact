KEY, NAME, IDEA = "pen", "만년필", "몸통의 잉크 창에 잉크 대신 빛이 찬 만년필"
MOVE = "펜이 짧은 획을 긋고, 그 빛이 촉으로 빨려 올라가 몸통의 창을 채움"
NEAR = ["Writerly — 왼쪽 아래를 향한 먹 몸통과 빛나는 촉", "촉까지 모두 먹 · 빛은 몸통 속의 창에만 · 더 곧추선 자세"]
# 곧게 세워 그린 펜을 35도 기울인 것. 창은 한 색 그림에서 구멍(WINDOW), 색 그림에서 빛의 획(INK)
BARREL = "M71.73 28.03C78.35 32.67 77.56 41.01 72.02 48.92L63.88 60.54C63.32 61.34 62.22 61.53 61.41 60.97L44.31 49C43.51 48.43 43.31 47.33 43.87 46.53L52.01 34.91C57.55 27 65.11 23.4 71.73 28.03Z"
WINDOW, INK = "M54.9 44.87L61.45 35.51C62.76 33.63 65.34 33.18 67.21 34.49C69.08 35.8 69.54 38.38 68.23 40.25L61.67 49.61C60.36 51.48 57.78 51.94 55.91 50.63C54.04 49.32 53.59 46.74 54.9 44.87Z", "M58.28 47.24L64.84 37.88"
NIB = "M41.68 55.76C42.31 55.23 43.22 55.09 43.9 55.56L55.38 63.6C56.06 64.08 56.24 64.98 55.96 65.76C54.93 68.56 55.71 71.19 53.46 74.4C49.91 79.47 43.59 78.02 36.7 80.87C35.41 81.4 34.01 80.42 34.07 79.03C34.38 71.58 30.86 66.14 34.41 61.07C36.66 57.85 39.4 57.68 41.68 55.76ZM41 69.01C40.26 67.56 40.61 65.79 41.84 64.73C43.07 63.67 44.86 63.57 46.19 64.51C47.53 65.44 48.05 67.16 47.47 68.68C46.89 70.19 45.35 71.12 43.74 70.93L40.9 74.99C40.37 75.74 39.32 75.93 38.57 75.4C37.81 74.87 37.63 73.82 38.16 73.07L41 69.01Z"
def _g(i, b, ink=""): return f'<g data-p="pen"><g data-p="barrel"><path d="{b}" fill="{i}" fill-rule="evenodd"/></g><g data-p="nib"><path d="{NIB}" fill="{i}" fill-rule="evenodd"/></g>{ink}</g>'
def art(c): return _g(c.ink, BARREL, f'<g data-p="ink"><path d="{INK}" stroke="{c.L}" stroke-width="8.27" stroke-linecap="round" fill="none"/></g>')
def mono(): return _g("currentColor", BARREL + WINDOW)
LIGHT_AXIS = (55.9, 50.6, 67.2, 34.5)
HUE, LIT, DROP = "sk", ["ink"], (35.0, 80.5)
PLAY = r"""
const p = S.p('pen'), k = S.p('ink'), q = document.createElementNS('http://www.w3.org/2000/svg', 'path'), X = 35.0, Y = 79.0; S.hide(k); q.setAttribute('d', `M${X - 34} ${Y - 1}c5 -8 10 -7 11 -1s6 6 9 1s8 -5 14 1`); q.setAttribute('fill', 'none'); q.setAttribute('stroke', 'var(--h0)'); q.setAttribute('stroke-width', 5); q.setAttribute('stroke-linecap', 'round'); S.sv.insertBefore(q, p);
const L = q.getTotalLength(), dash = (a, b) => { q.style.strokeDasharray = `${Math.max(.01, b - a)} ${L * 3}`; q.style.strokeDashoffset = -a; }, put = f => { const a = q.getPointAtLength(L * f); K.set(p, { x: a.x - X, y: a.y - Y }); S.lamp.x = a.x; S.lamp.y = a.y; };
K.set(p, { o: 0 }); K.to(p, { o: 1 }, 'fast'); S.light({ r: 12, a: .8 }, 160); await S.tween(330, f => { put(f); dash(0, L * f); }, K.ease.io); K.set(p, { x: 0, y: 0 });
S.tween(200, f => { dash(L * f, L); q.style.opacity = Math.min(1, (1 - f) * 5); }, K.ease.io).then(() => q.remove()); await S.wait(90); S.light({ x: 61, y: 43, r: 24, a: 1 }, 280); await S.draw(k, 290, { ease: K.ease.out }); await S.wait(50);
"""
