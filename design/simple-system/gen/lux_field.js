 /* 봉우리와 둘레 타기는 여기서 새로 지었고, 짜임(넓게 겹친 일곱 얼룩 · 옅은 안개 위의 마루 한 줄 · 가운데의 언덕)은 voice-glow(libraries.dev)에서 옮김. MIT License, Copyright (c) 2026 Jakub Antalik (전문은 LICENSE-voice-glow.txt)
    자료의 CSS처럼 안개는 옅고 높게, 색기는 낮게. 색은 자료가 아니라 기본 아이콘 「열리는 책」의 띠를 따른다: 하늘 → 남 → 보라 → 분홍 → 살구 → 장미 → 자주 → 다시 하늘. 이웃끼리 닮아 어디서 섞여도 탁하지 않다
    kind 'voice' = 자료처럼 가운데의 언덕 하나 · 'flow' = 넓이와 빠르기가 다른 봉우리 셋이 흘러 다니며 만나면 합쳐지고 멀어지면 갈라진다. 다른 것은 마루의 높이뿐이다 */
 const Field = (() => {
 const { sin, cos, exp, sqrt, abs, min, max, round, atan2, PI } = Math, T = PI * 2, cl = v => v < 0 ? 0 : v > 1 ? 1 : v, sm = (a, b, x) => { x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x); }, mx = (a, b, f) => a + (b - a) * f;
 const LOB = [[-108, 42], [-72, 48], [-36, 54], [0, 74], [36, 54], [72, 48], [108, 42]];   // 얼룩의 자리 · 폭
 const PAL = [[[33, 144, 197], [66, 82, 209], [101, 72, 215], [206, 72, 151], [232, 132, 49], [218, 72, 106], [135, 66, 202]], [[53, 173, 224], [84, 104, 238], [122, 95, 240], [229, 100, 176], [255, 159, 69], [240, 96, 130], [160, 88, 230]]];   // 밝은 화면은 한 단계 깊은 색. 옅은 색을 칠하면 흰 바탕에서 형광으로 뜬다
 const HAZE = [0.3, .42], BODY = [.92, .48], LOW = [0.46, .5], EDGE = [0.05, .27], WHITE = [0, .45];   // 안개 · 마루 아래의 몸 · 몸의 위쪽 비율 · 마루 · 마루에 섞는 흰빛
 const turn = (deg, br, st) => { const c = cos(deg * T / 360), s = sin(deg * T / 360), l = [.213, .715, .072], H = [[l[0] + c * .787 - s * .213, l[1] - c * .715 - s * .715, l[2] - c * .072 + s * .928], [l[0] - c * .213 + s * .143, l[1] + c * .285 + s * .14, l[2] - c * .072 - s * .283], [l[0] - c * .213 - s * .787, l[1] - c * .715 + s * .715, l[2] + c * .928 + s * .072]];
  return p => { const h = H.map(r => (r[0] * p[0] + r[1] * p[1] + r[2] * p[2]) / 255 * br), g = l[0] * h[0] + l[1] * h[1] + l[2] * h[2]; return h.map(v => cl(g + (v - g) * st)); }; };   // 색조 돌림 · 밝기 · 채도
 /* 흘러 다니는 봉우리: [몇 번째 물결 사이의 거리(화면 폭의 배), 뾰족함, 높이, 화면을 가로지르는 초(음수면 왼쪽으로), 첫 자리] */
 const PEAK = [[1.25, 2.9, .92, 13, .30], [1.7, 3.4, .84, 23, .92], [2.3, 5.0, .66, -31, 1.35]];
 const frame = u => { const { W, H, tm, dk, lv, k } = u, w = (p, f) => sin(T * tm / p + f), z = W / 475, m = u.mv, m1 = 1 - (1 - m) ** 2.4;
  const br = .5 + .24 * w(6.1, 0) + .16 * w(9.7, 1.9) + .10 * w(15.3, 4), Rv = min(56, W / 4), La = W / 2 - Rv, Lc = PI * Rv / 2, Lb = H - 2 * Rv, P = 2 * La + 2 * Lc + Lb, rho = min(130, W * .28, H * .28);
  const M = turn((dk ? .5 : .35) * (14 * w(12, 0) + 9 * w(19.7, 2)), dk ? 1.12 : 1, dk ? 1.15 : 1.05);   // 색조는 거의 제자리에서 숨만 쉰다
  const span = 651 * z, flow = 24 * z * tm + 16 * z * w(11.3, 1) + 22 * z * w(18.1, 3), n = 7, c = new Float64Array(n), ix = new Float64Array(n), q = new Float64Array(n * 3);
  LOB.forEach(([x, a], i) => { let v = x / 36 * 93 * z + flow; v -= span * round(v / span); c[i] = v; ix[i] = 1 / ((a * .55 + 30) * 2.62 * z); M(PAL[dk][i]).forEach((t, j) => { q[i * 3 + j] = t * t; }); });
  const A = mx(mx(28, 54, u.kind === 'voice' ? br : .62 + .3 * br), mx(80, 94, br), lv) * k, Ry = mx(mx(132, 222, lv) * (.35 + .65 * k), 60, m);
  u.F = { m, m1, n, c, ix, q, span, A, B: 14 + .25 * A, cx: W * (.07 * w(23, 0) + .05 * w(14.3, 1.2)), sk: .12 + .1 * w(27, 2), pk: PEAK.map(([d, s, a, v, p], i) => ({ f: T / d, s, a2: (a * (.9 + .1 * w(17 + 5 * i, i * 2))) ** 2, p: T * (p + tm / v + .02 * w(13 + 4 * i, i)) / d })), so: mx(mx(20, 28, lv), 9, m), Ry, hf: W * .34, La, Lc, P, Rv, rho, Ls: (Lc + 2 * rho - 2 * Rv) * 2 / PI,
   qs: mx(1, span / (2 * P), m1), wr: T * max(1, round(.022 * P / T)) / (2 * P), /* 위에서 만나는 두 끝의 값이 같도록 한 바퀴에 정수 번 */ e: mx(.46 + .2 * br, .9 + .1 * br, lv) * (1 - m) + .5 * m, bw: 1 / (u.bw * W), bx: (u.bx - .5) * W, ba: 46 * u.ba * k, loc: u.loc };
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
  /* 색: 일곱 얼룩을 빛의 세기(제곱)에서 섞은 한 줄. 깊이만큼 비껴 읽어 색결이 마루를 따라 휜다 */
  const flow = u.kind !== 'voice', vy = v / mx(flow ? f.Ry * (.52 + .48 * P1) : f.Ry, 60, up); if (vy >= 1) return; const cd = cq + .9 * (1 - up) * max(-40, min(40, d)) / nn; let R = 0, G = 0, B = 0, S = 0;
  for (let i = 0; i < 7; i++) { let a = cd * f.qs - f.c[i]; a = (a - f.span * round(a / f.span)) * f.ix[i]; const o = 1 - a * a; if (o > 0) { const p = o * o; R += f.q[i * 3] * p; G += f.q[i * 3 + 1] * p; B += f.q[i * 3 + 2] * p; S += p; } }
  /* 짙기: 높고 옅은 안개 + 마루 아래를 채운 몸(바닥으로 갈수록 짙음, 밝은 화면에서 둘레를 탈 때는 덜어 냄) + 부드러운 마루 */
  const so = mx(f.so, 9, up), mq = (q - f.cx) / (W * .72), ms = cl(1 - (flow ? 0 : mq * mq * (1 - up)) - vy * vy), en = .45 + .55 * f.e, lo = LOW[dk], cr = EDGE[dk] * exp(-d * d / 162) * en;
  const a = 1 - (1 - HAZE[dk] * ms * ms * en) * (1 - BODY[dk] * (dk ? 1 : 1 - .3 * up) * (1 - sm(-so, so * 1.15, d)) * (lo + (1 - lo) * exp(-v / (dk ? 16 : 24))) * en) * (1 - cr); if (a < .002) return;
  const n = 1 / S, k = WHITE[dk] * cr / a; Z[0] = mx(sqrt(R * n), 1, k); Z[1] = mx(sqrt(G * n), 1, k); Z[2] = mx(sqrt(B * n), 1, k); Z[3] = a * win; };
 return { frame, frag }; })();
