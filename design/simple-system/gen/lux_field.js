 /* 층 · 얼룩 · 마루의 짜임과 색은 voice-glow(libraries.dev)에서 옮김. MIT License, Copyright (c) 2026 Jakub Antalik (전문은 LICENSE-voice-glow.txt)
    넓게 겹친 일곱 얼룩이 한 몸으로 번지고(색마다 제 봉우리가 없다), 그 위를 굽은 마루 한 줄이 지난다. 마루는 폭 방향으로 색이 갈린다(바깥 분홍 · 가운데 흰빛 · 안쪽 하늘).
    kind 'voice' = 자료처럼 가운데의 언덕 하나 · 'flow' = 넓이와 빠르기가 다른 봉우리 셋이 흘러 다니며 만나면 합쳐지고 멀어지면 갈라진다. 다른 것은 마루의 높이뿐이다 */
 const Field = (() => {
 const { sin, cos, exp, sqrt, abs, min, max, round, atan2, PI } = Math, T = PI * 2, cl = v => v < 0 ? 0 : v > 1 ? 1 : v, sm = (a, b, x) => { x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x); }, mx = (a, b, f) => a + (b - a) * f;
 const LOB = [[0, 74, 46], [-36, 54, 40], [36, 54, 40], [-72, 48, 32], [72, 48, 32], [-108, 42, 26], [108, 42, 26]];   // 얼룩의 자리 · 폭 · 높이
 const PAL = [[[255, 188, 110], [240, 104, 160], [255, 140, 150], [180, 80, 235], [214, 120, 240], [154, 160, 255], [126, 196, 255]], [[255, 70, 120], [60, 190, 255], [175, 70, 255], [60, 220, 130], [255, 150, 40], [90, 100, 255], [40, 200, 190]]];
 const BAND = [[[197, 139, 255], [255, 122, 182], [126, 196, 255], [70, 232, 205]], [[255, 255, 255], [255, 70, 80], [90, 255, 150], [80, 140, 255]]];   // 마루: 가운데 · 위 · 사이 · 아래
 const turn = (deg, br, st) => { const c = cos(deg * T / 360), s = sin(deg * T / 360), l = [.213, .715, .072], H = [[l[0] + c * .787 - s * .213, l[1] - c * .715 - s * .715, l[2] - c * .072 + s * .928], [l[0] - c * .213 + s * .143, l[1] + c * .285 + s * .14, l[2] - c * .072 - s * .283], [l[0] - c * .213 - s * .787, l[1] - c * .715 + s * .715, l[2] + c * .928 + s * .072]];
  return p => { const h = H.map(r => (r[0] * p[0] + r[1] * p[1] + r[2] * p[2]) / 255 * br), g = l[0] * h[0] + l[1] * h[1] + l[2] * h[2]; return h.map(v => cl(g + (v - g) * st)); }; };   // 색조 돌림 · 밝기 · 채도
 /* 흘러 다니는 봉우리: [몇 번째 물결 사이의 거리(화면 폭의 배), 뾰족함, 높이, 화면을 가로지르는 초(음수면 왼쪽으로), 첫 자리] */
 const PEAK = [[1.25, 2.9, .92, 13, .30], [1.7, 3.4, .84, 23, .92], [2.3, 5.0, .66, -31, 1.35]];
 const frame = u => { const { W, H, tm, dk, lv, k } = u, w = (p, f) => sin(T * tm / p + f), z = W / 475, m = u.mv, m1 = 1 - (1 - m) ** 2.4;
  const br = .5 + .24 * w(6.1, 0) + .16 * w(9.7, 1.9) + .10 * w(15.3, 4), Rv = min(56, W / 4), La = W / 2 - Rv, Lc = PI * Rv / 2, Lb = H - 2 * Rv, P = 2 * La + 2 * Lc + Lb, rho = min(130, W * .28, H * .28);
  const hue = dk ? 14 * w(12, 0) + 9 * w(19.7, 2) : 20 + 13 * w(17, 0) + 7 * w(10.6, 2), M = [-14, 14].map(d => turn(hue + d, dk ? 1.2 : .95, dk ? 1.5 : 1.6)), M0 = turn(dk ? hue : (hue - 20) * .7, dk ? 1.2 : .95, dk ? 1.5 : 1.35);
  const span = 651 * z, flow = 24 * z * tm + 16 * z * w(11.3, 1) + 22 * z * w(18.1, 3), n = 7, c = new Float64Array(n), ix = new Float64Array(n), ih = new Float64Array(n), q = new Float64Array(n * 3);
  LOB.forEach(([x, a, b], i) => { let v = x / 36 * 93 * z + flow; v -= span * round(v / span); c[i] = v; ix[i] = 1 / ((a * .55 + 30) * 2.15 * z); ih[i] = 1 / (mx(.5 + .5 * cos(v / span * PI) ** 2, 1, m) * (b / 46 * .6 + .75)); M0(PAL[dk][i]).forEach((t, j) => { q[i * 3 + j] = t * t; }); });
  const A = mx(mx(28, 54, u.kind === 'voice' ? br : .62 + .3 * br), mx(80, 94, br), lv) * k, sg = mx(mx(9.5, 13, lv), 8, m), Ry = mx(mx(126, 222, lv) * (.35 + .65 * k), 60, m);
  u.F = { m, m1, n, c, ix, ih, q, span, A, B: 14 + .25 * A, cx: W * (.07 * w(23, 0) + .05 * w(14.3, 1.2)), sk: .12 + .1 * w(27, 2), pk: PEAK.map(([d, s, a, v, p], i) => ({ f: T / d, s, a2: (a * (.9 + .1 * w(17 + 5 * i, i * 2))) ** 2, p: T * (p + tm / v + .02 * w(13 + 4 * i, i)) / d })), B0: M.map(f => BAND[dk].map(f)), sg, s2: 1 / (2 * sg * sg), dy: mx(mx(10, 16, lv), 7.5, m), Ry, hf: W * .34, La, Lc, P, Rv, rho, Ls: (Lc + 2 * rho - 2 * Rv) * 2 / PI,
   wv: mx(PI / (W * 1.15), T / P, m1), qs: mx(1, span / (2 * P), m1), wp: T * tm / 21, wr: T * max(1, round(.022 * P / T)) / (2 * P), /* 위에서 만나는 두 끝의 값이 같도록 한 바퀴에 정수 번 */ e: mx(.46 + .2 * br, .9 + .1 * br, lv) * (1 - m) + .5 * m, bw: 1 / (u.bw * W), bx: (u.bx - .5) * W, ba: 46 * u.ba * k, loc: u.loc };
  u.reach = m > .999 ? 60 : Ry; u.side = m > 0 || u.loc ? 60 : 0; };
 const frag = (x, y, u, Z) => { const f = u.F, { W, H, dk } = u, m = f.m, Y = H - y; Z[3] = 0;
  /* 자리: v = 변에서 안쪽으로, q = 둘레를 따라(아래 가운데 0). 진입 때는 화면 좌표에서 둘레 좌표로 매끈하게 옮겨 간다 */
  let v = Y, q = x - W / 2, cq = q, gs = 0, win = 1, up = m; if (m > 0 || f.loc) { const { Rv, La, Lc, P, rho } = f, sd = x < W / 2 ? -1 : 1, X = abs(x - W / 2), hi = y < H / 2, V = hi ? y : Y, dx = X - W / 2 + rho, dy = rho - V; let n, s;
   if (dx > 0 && dy > 0) { const a = dx * dx, b = dy * dy; n = rho - sqrt(sqrt(a * a + b * b)); s = W / 2 - rho + atan2(dx, dy) * f.Ls; } else if (dx > 0) { n = W / 2 - X; s = La + Lc + V - Rv; } else { n = V; s = X; } if (hi) s = P - s;   /* 모서리는 둥근 네모(넷째 제곱)로 돈다. 깊이도 둘레 자리도 끊기지 않는다 */
   const g = f.loc ? 1 : f.m1; v += (n - Y) * g; q += (sd * s - q) * g; gs = s / P; cq = f.loc && s > La ? sd * (La + (s - La) * .34) : q;
   /* 모서리 가까이에서는 낮고 가늘게. 두 변의 빛이 만나 꺾이는 금이 생기지 않는다 */
   up = 1 - (1 - m) * (1 - sm(La * .3, La + Lc * .25, s) * (f.loc ? 1 : sm(0, .3, m))); if (v > 16) v += (v - 16) ** 2 / (v + 30) * 1.7 * up * (1 - m);
   win = sm(u.tail, u.tail + .3, gs) * (1 - sm(u.head - .26, u.head, gs)); }
  if (u.open < 1) win *= 1 - sm(u.open * 1.5 - .5, u.open * 1.5, abs(q) / (W / 2)); if (v > f.Ry || win < .004) return;
  /* 마루의 높이 r와 기울기 sl */
  let r, sl, P1; if (u.kind === 'voice') { const t = (q - f.cx) / f.hf, si = 1 / (1 + (t < 0 ? -f.sk : f.sk)), z = t * t * si * si + .02, bell = exp(-Math.pow(z, .78)), ed = cl((abs(q) / (W / 2) - .5) / .5); r = -f.B + (f.A + f.B) * bell * 1.048 + ed * ed * ed * f.A * .42; sl = -(f.A + f.B) * bell * 1.56 * Math.pow(z, -.22) * t * si * si / f.hf + 1.26 * f.A * ed * ed * Math.sign(q) / (W / 2); P1 = bell; }
  else { let S = .05, D = 0; for (const p of f.pk) { const a = q / W * p.f - p.p, e = exp(p.s * (cos(a) - 1)), g = p.a2 * e * e; S += g; D -= g * p.s * sin(a) * p.f / W; } P1 = sqrt(S); r = -f.B * .6 + (f.A + f.B * .6) * 1.1 * P1; sl = (f.A + f.B * .6) * 1.1 * D / P1; P1 = P1 > 1 ? 1 : P1; }
  if (f.ba > .1) { const t = (q - f.bx) * f.bw, b = f.ba * exp(-t * t); r += b; sl -= 2 * t * f.bw * b; }
  r = mx(r, 10 + 2.5 * sin(q * f.wr - u.tm * .9), up); sl *= 1 - up;
  const nn = 1 / sqrt(1 + sl * sl), d = (v - r) * nn;
  /* 번진 층: 얼룩 일곱을 빛의 세기(제곱)에서 섞는다 */
  let R = 0, G = 0, B = 0, S = 0; const flow = u.kind !== 'voice', vy = v / mx(flow ? f.Ry * (.52 + .48 * P1) : f.Ry, 60, up); if (vy >= 1.35) return; for (let i = 0; i < 7; i++) { let a = cq * f.qs - f.c[i]; a = (a - f.span * round(a / f.span)) * f.ix[i]; const b = vy * f.ih[i], o = 1 - a * a - b * b; if (o > 0) { const p = o * o; R += f.q[i * 3] * p; G += f.q[i * 3 + 1] * p; B += f.q[i * 3 + 2] * p; S += p; } }
  const mq = (q - f.cx) / (W * .72), ms = cl(1 - (flow ? 0 : mq * mq * (1 - up)) - vy * vy); let a = S > 0 ? (dk ? .74 - .3 * (1 - up) * (1 - sm(-24, 4, d)) : .42) * ms * ms * (S / (S + .35)) * (.4 + .6 * f.e) : 0; const n = S > 0 ? 1 / S : 0, hr = sqrt(R * n), hg = sqrt(G * n), hb = sqrt(B * n); R = hr * a; G = hg * a; B = hb * a;
  /* 밝은 바탕: 마루 아래는 종이빛 */
  if (!dk) { const wq = (q - f.cx) / (W * .40), wa = (1 - up) * (flow ? sm(.3, .85, P1) : cl(1.25 - wq * wq)) * .8 * (1 - sm(-22, 2, d)); R *= 1 - wa; G *= 1 - wa; B *= 1 - wa; a *= 1 - wa; }
  /* 마루: 위 결 · 사이 결 · 아래 결 · 가운데 빛을 차례로 얹는다 */
  const ho = .5 + .5 * sin(cq * f.wv - f.wp), al = (dk ? .44 : .42) * cl(f.e * 1.35), C0 = f.B0[0], C1 = f.B0[1], dy = f.dy * nn, ti = S > 0 ? 1 : 0;
  for (let j = 0; j < 4; j++) { const i = j < 3 ? j + 1 : 0, o = j === 0 ? dy : j === 1 ? dy * .35 : j === 2 ? -dy : 0, k = j === 1 ? .5 : j === 3 ? .8 : 1, e = d - o, s = j === 3 ? 1.7 : j === 0 && e > 0 ? .42 : j === 2 && e <= 0 ? .7 : 1, p = al * k * exp(-e * e * f.s2 * s); if (p < .001) continue; const t = (j === 3 ? dk ? .4 : .25 : .2) * ti, c0 = C0[i], c1 = C1[i], z = 1 - p; R = R * z + mx(mx(c0[0], c1[0], ho), hr, t) * p; G = G * z + mx(mx(c0[1], c1[1], ho), hg, t) * p; B = B * z + mx(mx(c0[2], c1[2], ho), hb, t) * p; a = a * z + p; }
  if (a < .002) return; const ia = 1 / a; R *= ia; G *= ia; B *= ia;
  /* 맞은편 색이 겹쳐 잿빛이 되는 자리: 색기를 살리고, 밝은 화면에서는 종이 쪽으로 옅게 */
  const g = (R + G + B) / 3, w = 1 - sm(.04, .42, max(R, G, B) - min(R, G, B)), b = 1 + (dk ? .8 : 1.7) * w, l = dk ? 0 : .34 * w; Z[0] = mx(g + (R - g) * b, 1, l); Z[1] = mx(g + (G - g) * b, 1, l); Z[2] = mx(g + (B - g) * b, 1, l); Z[3] = a * win * (dk ? 1 : 1 - .3 * w); };
 return { frame, frag }; })();
