/* 빛. 화면 둘레를 타는 색 띠 하나로 홈의 일렁임 · 진입 · 스크롤을 모두 그린다. 글과 버튼의 뒤(.lx)에만 놓인다.
   둘레의 자리 u = 아래(또는 위) 가운데에서 잰 거리. 왼쪽과 오른쪽을 똑같이 비춘다 */
/* 빛이 타는 둘레 = 본문. 접은 화면은 화면 전체, 펼친 화면은 사이드바를 뺀 종이 한 장 */
const host = K.box(K.$('main')), lx = an.querySelector('.lx'), LW = host.w, LH = host.h, LR = host.x > 0 ? 20 : 28, La = LW / 2 - LR, Lc = Math.PI * LR / 2, Lb = LH - 2 * LR;
K.P = 2 * La + 2 * Lc + Lb; K.half = La + Lc;                              // 둘레의 절반 · 아래 모서리까지
Object.assign(lx.style, { inset: 'auto', left: host.x + 'px', top: host.y + 'px', width: LW + 'px', height: LH + 'px', borderRadius: LR + 'px' });
const dotOf = {}, spr = n => dotOf[n] || (dotOf[n] = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); for (let i = 0; i <= 10; i++) g.addColorStop(i / 10, `rgba(${n},${(Math.exp(-((i / 10) ** 2) * 3.6) * (1 - (i / 10) ** 4)).toFixed(3)})`); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return c; })());
const at = u => { if (u < La) return [LW / 2 + u, LH, 0]; u -= La; if (u < Lc) { const a = u / LR; return [LW - LR + Math.sin(a) * LR, LH - LR + Math.cos(a) * LR, -a]; } u -= Lc; if (u < Lb) return [LW, LH - LR - u, -Math.PI / 2]; u -= Lb; if (u < Lc) { const a = Math.PI / 2 + u / LR; return [LW - LR + Math.sin(a) * LR, LR + Math.cos(a) * LR, -a]; } return [LW - LR - (u - Lc), 0, -Math.PI]; };
const ORD = ['sk', 'gr', 'vi', 'pk', 'am', 'vi'], sm = (a, b, x) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
K.sm = sm;
/* 띠 하나. top = 위에서 시작, t · h = 꼬리와 머리의 자리, d(w, 쪽) = 안쪽으로 번지는 깊이, a = 밝기, core = 가장자리의 가는 선, drift = 색이 흐른 거리, ht · hh = 꼬리와 머리의 흐림 */
K.band = ({ top = false, t = 0, h = K.half, d, a = 1, core = 0, drift = 0, ht = 1, hh = 90 }) => { if (a < .01 || h - t < 4) return; const c = lx.getContext('2d'), dk = an.classList.contains('cv-dark') ? 1 : 0, STEP = 18;
 for (const side of [1, -1]) for (let u = Math.max(0, t) + (side < 0 && t <= 0 ? STEP : 0); u <= Math.min(K.P, h); u += STEP) { const w = (u - t) / (h - t), e = (t > 0 ? sm(0, ht, u - t) : 1) * sm(0, hh, h - u) * a; if (e < .01) continue;
  const [x, y, r] = at(u), X = side > 0 ? x : LW - x, Y = top ? LH - y : y, hue = (((.5 + side * w * .5) * 5 + drift) % 6 + 6) % 6, i = Math.floor(hue), f = hue - i, D = Math.max(6, d(w, side, u));
  const ang = (side > 0 ? r : -r) * (top ? -1 : 1) , put = (n, al, tx, ny) => { if (al < .01) return; c.globalAlpha = Math.min(1, al); c.setTransform(Math.cos(ang) * tx, Math.sin(ang) * tx, -Math.sin(ang) * ny, Math.cos(ang) * ny, X, Y); c.drawImage(spr(n), -1, -1, 2, 2); };
  const A = HUES[ORD[i]], B = HUES[ORD[(i + 1) % 6]], tx = 46 + D * .35; put(A[dk], e * .5 * (1 - f), tx, D); put(B[dk], e * .5 * f, tx, D); if (core > .01) { put(A[1 - dk], e * core * .7 * (1 - f), 26, 5); put(B[1 - dk], e * core * .7 * f, 26, 5); } }
 c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; };
K.wipe = () => { if (lx.width !== LW) { lx.width = LW; lx.height = LH; } lx.getContext('2d').clearRect(0, 0, LW, LH); };
/* 잔잔한 일렁임의 높이. 여섯 줄기가 저마다의 박자로 오르내린다 */
K.plume = (w, side, tm) => { const x = .5 + side * w * .5; return .52 + .2 * Math.sin(x * 9 + tm * .9) + .16 * Math.sin(x * 17 - tm * 1.3 + 1.7) + .12 * Math.sin(x * 5 - tm * .6 + 4); };
/* 스크롤에서 속도와 방향을 뽑는다. 스크롤 이벤트를 기다리지 않고 장면마다 자리를 잰다. down · up = 아래 · 위의 세기(0–1), v = 부드러운 속도(px/s), run = 흐른 거리, hit = 끝에 닿은 순간 */
K.flow = sc => { const m = { v: 0, down: 0, up: 0, run: 0, y: sc.scrollTop, raw: 0, hit: 0 }; m.step = dt => { const y = sc.scrollTop, max = sc.scrollHeight - sc.clientHeight, r = (y - m.y) / Math.max(dt, .001); m.hit = 0; if (y !== m.y && (y >= max - .5 || y <= .5) && Math.abs(m.raw) > 500) m.hit = Math.sign(r) * Math.min(1, Math.abs(m.raw) / 2600); m.run += y - m.y; m.y = y; m.raw = r;
  m.v += (r - m.v) * Math.min(1, dt * (Math.abs(r) > Math.abs(m.v) ? 16 : 7)); const g = Math.min(1, Math.abs(m.v) / 1900); for (const k of ['down', 'up']) { const T = (k === 'down') === (m.v > 0) ? g : 0; m[k] += (T - m[k]) * Math.min(1, dt * (T > m[k] ? 14 : 3.2)); } if (m.hit) m[m.hit > 0 ? 'down' : 'up'] = Math.max(m[m.hit > 0 ? 'down' : 'up'], .55 + .45 * Math.abs(m.hit)); return m; }; return m; };
/* 스크롤 오로라. 내리면 아래에서, 올리면 위에서 일어나 속도만큼 양옆을 기어오른다. 멈추면 온 길로 돌아간다 */
K.aurora = (m, tm, k = 1) => { for (const [n, top] of [['down', false], ['up', true]]) { const g = m[n] * k; if (g > .02) K.band({ top, h: K.calm ? K.half : K.half * (.55 + .45 * sm(0, .35, g)) + LH * .62 * g * g, d: (w, s, u) => u < K.half ? (26 + 64 * g) * K.plume(w, s, tm * 1.6 + m.run / 260) + 8 : (14 + 26 * g) * (1 - w * .5), a: sm(0, .3, g), core: K.calm ? 0 : g * .8, drift: m.run / 420, hh: 60 + 180 * g }); } };
/* 스크롤의 손맛. 손가락에서 먼 블록일수록 살짝 늦게 따라온다(최대 7). 멈추면 제자리 */
K.lag = (els, m, fy) => { const v = Math.max(-1, Math.min(1, m.v / 2600)); els.forEach(e => { if (K.calm) { if (K.get(e).y) K.set(e, { y: 0 }); return; } const y = v * 7 * Math.min(1, Math.abs(e.__cy - m.y - fy) / (LH * .7)); if (Math.abs(y - K.get(e).y) > .02) K.set(e, { y: Math.abs(y) < .05 ? 0 : y }); }); };
