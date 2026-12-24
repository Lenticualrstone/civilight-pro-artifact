// 글자 대비를 셈할 빛의 화소를 모은다. 여러 장면을 실제로 그려, 글이 놓이는 자리의 (색, 짙기, 가림)을 거칠게 묶어 적는다.
// 가림 = glow.py의 mask와 같은 식에서 한도(cap)를 뺀 값. 글이 놓이는 자리 = 양옆 24px · 위 24px 안쪽 · 맨 아래 빈칸 위. 출력: { stay: [밝게, 어둡게], pass: [밝게, 어둡게] } — stay는 머무는 빛, pass는 1초 안에 지나가는 빛
const fs = require('fs'), path = require('path'), rd = f => fs.readFileSync(path.join(__dirname, f), 'utf8');
const Lux = new Function(rd('lux.js').replace('/*FIELD*/', () => rd('lux_field.js')) + '\nreturn Lux')();
const W = 475, H = 752, q = 8, out = { stay: [new Set(), new Set()], pass: [new Set(), new Set()] }, cl = v => Math.max(0, Math.min(1, v));
const add = (k, dk, z, free, o) => { const r = Lux.raster({ W, H, dk, ...o }, q); for (let j = 0; j < r.h; j++) for (let i = 3; i < r.w - 3; i++) { const p = (j * r.w + i) * 4, a = r.px[p + 3], Y = (r.h - j - .5) * q; if (a < 12 || Y < free || H - Y < 24) continue;
  const x = (i + .5) * q, side = v => 1 - cl((v - 6) / 18), m = 1 - (1 - (1 - cl((Y - z) / 48))) * (1 - side(x)) * (1 - side(W - x)) * (1 - side(H - Y)); out[k][dk].add([...[0, 1, 2].map(c => Math.min(255, Math.round(r.px[p + c] / 12) * 12)), Math.min(255, Math.ceil(a / 8) * 8), Math.ceil(m * 20)].join()); } };
for (const dk of [0, 1]) for (const kind of ['flow', 'voice']) for (let t = 0; t < 120; t += 3) { const n = (t % 21) / 21, r = .3 + n * .6;
  add('stay', dk, 64, 112, { kind, tm: t }); add('pass', dk, 64, 112, { kind, tm: t, lv: .12, ba: .9, bx: n });
  for (const top of [false, true]) add('stay', dk, 20, 72, { kind, tm: t, loc: 1, head: .24 + .5 * n, tail: -1, lv: .3 * n, top });
  add('pass', dk, 64 - 112 * cl((r - .1) / .2), 24, { kind, tm: t, mv: cl(r / .3), head: r + .34, tail: r * 1.45 - .52 }); }
process.stdout.write(JSON.stringify(Object.fromEntries(Object.entries(out).map(([k, v]) => [k, v.map(s => [...s].map(e => e.split(',').map(Number)))]))));
