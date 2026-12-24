/* 움직임 부품. 끌기 · 스프링 · 자리 바꿈 · 시연 손가락. 모든 움직임은 K의 시계 하나로 흐른다(느리게 · 필름 촬영이 그대로 통한다).
   화면 코드는 .stage 안의 요소만 만진다. 처음으로를 누르면 .stage를 처음 HTML로 되돌리고 init을 다시 부른다. */
const an = root, stage = an.querySelector('.stage'), frame = an.querySelector('.frame'), over = an.querySelector('.over'), fg = an.querySelector('.fg'), fx = an.querySelector('.fx'), say = an.querySelector('.cap'), dot = an.querySelector('.dot');
const saved = stage.innerHTML, note = say.textContent, live = new Set(), rm = matchMedia('(prefers-reduced-motion: reduce)');
const K = { t: 0, slow: 1, calm: rm.matches, active: null, stage, over, root: stage };
let raf = 0, last = 0, manual = false, offs = [], M = new WeakMap(), tok = null;
/* ── 시계 ── */
const tick = dt => { K.t += dt * 1000; for (const f of [...live]) if (live.has(f) && f(dt) === true) live.delete(f); };
const frameFn = now => { raf = 0; const dt = Math.min(.05, (now - last) / 1000) / K.slow; last = now; tick(dt); if (live.size) kick(); };
const kick = () => { if (!raf && !manual) { if (!live.kicked) last = performance.now(); raf = requestAnimationFrame(frameFn); } };
const run = f => { if (!live.size) last = performance.now(); live.add(f); kick(); return () => live.delete(f); };
K.every = f => run(dt => { f(dt); });                                   // 매 장면마다. 돌려받은 함수를 부르면 멈춤
K.after = (ms, f) => { let n = 0; return run(dt => { n += dt * 1000; if (n >= ms) { f(); return true; } }); };
K.wait = ms => new Promise(r => K.after(ms, r));
const bez = (x1, y1, x2, y2) => p => { let a = 0, b = 1, m = p; for (let i = 0; i < 20; i++) { m = (a + b) / 2; const x = 3 * (1 - m) * (1 - m) * m * x1 + 3 * (1 - m) * m * m * x2 + m * m * m; x < p ? a = m : b = m; } return 3 * (1 - m) * (1 - m) * m * y1 + 3 * (1 - m) * m * m * y2 + m * m * m; };
K.ease = { std: bez(.2, 0, 0, 1), out: bez(.16, 1, .3, 1), in: bez(.3, 0, .8, .15), io: bez(.45, 0, .35, 1), lin: p => p };
K.tween = (ms, f, ease = K.ease.std) => new Promise(r => { if (K.calm) { f(1); r(); return; } let n = 0; f(0); run(dt => { n += dt * 1000; const p = Math.min(1, n / ms); f(p >= 1 ? 1 : ease(p)); if (p >= 1) { r(); return true; } }); });
/* ── 스프링: [감쇠비, 강성]. 가던 도중에 목표를 바꿔도 지금 자리 · 지금 속도에서 이어진다 ── */
K.cfg = { fast: [.9, 1400], base: [.9, 700], slow: [.9, 300], shift: [1, 900], drop: [.8, 420], soft: [1, 180] };
const D0 = { x: 0, y: 0, s: 1, sx: 1, sy: 1, r: 0, o: 1 };
const st = e => { let m = M.get(e); if (!m) M.set(e, m = { v: { ...D0 }, d: { x: 0, y: 0, s: 0, sx: 0, sy: 0, r: 0, o: 0 }, to: {}, c: {}, on: false, w: [], fo: false }); return m; };
const paint = (e, m) => { const v = m.v, X = v.s * v.sx, Y = v.s * v.sy; e.style.transform = v.x || v.y || X !== 1 || Y !== 1 || v.r ? `translate3d(${v.x.toFixed(2)}px,${v.y.toFixed(2)}px,0)${v.r ? ` rotate(${v.r.toFixed(2)}deg)` : ''}${X !== 1 || Y !== 1 ? ` scale(${X.toFixed(4)},${Y.toFixed(4)})` : ''}` : ''; if (m.fo) e.style.opacity = v.o >= .999 ? '1' : Math.max(0, v.o).toFixed(3); };
K.get = e => ({ ...st(e).v });
K.vel = e => ({ ...st(e).d });
K.set = (e, p) => { const m = st(e); for (const k in p) { m.v[k] = p[k]; m.d[k] = 0; delete m.to[k]; if (k === 'o') m.fo = true; } paint(e, m); return e; };
K.to = (e, p, c = 'base', vel) => { const m = st(e); const cf = typeof c === 'string' ? K.cfg[c] : c; for (const k in p) { m.to[k] = p[k]; m.c[k] = cf; if (vel && vel[k] != null) m.d[k] = vel[k]; if (k === 'o') m.fo = true; if (K.calm && k !== 'o') { m.v[k] = p[k]; m.d[k] = 0; delete m.to[k]; } }
 paint(e, m); return new Promise(r => { m.w.push(r); if (m.on) return; m.on = true; run(dt => { const n = Math.max(1, Math.ceil(dt / .004)), h = dt / n; let busy = false;
  for (const k in m.to) { const [z, q] = k === 'o' ? [1, K.calm ? 1600 : Math.max(m.c[k][1], 600)] : m.c[k], c2 = 2 * z * Math.sqrt(q), T = m.to[k], px = k === 'x' || k === 'y' || k === 'r'; for (let i = 0; i < n; i++) { m.d[k] += (q * (T - m.v[k]) - c2 * m.d[k]) * h; m.v[k] += m.d[k] * h; }
   if (Math.abs(T - m.v[k]) < (px ? .2 : .002) && Math.abs(m.d[k]) < (px ? 6 : .04)) { m.v[k] = T; m.d[k] = 0; delete m.to[k]; } else busy = true; }
  paint(e, m); if (!busy) { m.on = false; const w = m.w; m.w = []; w.forEach(f => f()); return true; } }); }); };
/* ── 자리 ── */
K.$ = (q, r = stage) => r.querySelector(q); K.$$ = (q, r = stage) => [...r.querySelectorAll(q)];
const Z = () => { const r = stage.getBoundingClientRect(); return [r.left, r.top, r.width / stage.offsetWidth || 1]; };
K.box = e => { const [l, t, z] = Z(), b = e.getBoundingClientRect(), x = (b.left - l) / z, y = (b.top - t) / z, w = b.width / z, h = b.height / z; return { x, y, w, h, cx: x + w / 2, cy: y + h / 2, r: x + w, b: y + h }; };   // 화면(.stage) 좌표
const pt = e => { const [l, t, z] = Z(); return { x: (e.clientX - l) / z, y: (e.clientY - t) / z }; };
K.flip = (els, mutate, c = 'base', vel) => { const a = els.map(e => K.box(e)); mutate(); return Promise.all(els.map((e, i) => { if (!e.isConnected) return; const b = K.box(e), v = st(e).v, dx = a[i].x - b.x, dy = a[i].y - b.y; if (Math.abs(v.x + dx) + Math.abs(v.y + dy) < .5) { K.set(e, { x: 0, y: 0 }); return; } const m = st(e); m.v.x += dx; m.v.y += dy; delete m.to.x; delete m.to.y; return K.to(e, { x: 0, y: 0 }, c, vel && vel.get && vel.get(e)); })); };   // 자리가 바뀌는 요소들을 앞 자리에서 이어지게
K.ghost = (e, cls = '') => { const b = K.box(e), g = e.cloneNode(true); g.removeAttribute('id'); g.querySelectorAll('[id]').forEach(x => x.removeAttribute('id')); g.className += ' gh ' + cls; Object.assign(g.style, { position: 'absolute', left: b.x + 'px', top: b.y + 'px', width: b.w + 'px', height: b.h + 'px', margin: '0', boxSizing: 'border-box', transform: '' }); over.appendChild(g); return g; };   // 화면 맨 위에 뜬 사본
K.rub = (v, a, b, d = 160) => v < a ? a - (a - v) * d * .55 / (d + .55 * (a - v)) : v > b ? b + (v - b) * d * .55 / (d + .55 * (v - b)) : v;   // 끝에서 늘어지는 고무줄
K.toss = (v, dec = .99) => v / 1000 * dec / (1 - dec);                    // 던진 속도(px/s)로 더 갈 거리
/* ── 내려앉은 자리의 테두리 빛. 놓은 손가락에 가까운 변에서 불이 붙어 양쪽으로 테두리를 돌고, 만나는 순간 같은 모양으로 한 번 바깥으로 튕기며 꺼진다.
   글과 버튼의 뒤(.fx)에만 그린다. p = 세기 0–1, c = 색 이름들, pad = 테두리까지의 바깥 여백 [세로, 가로], r = 모서리 ── */
const HUES = { vi: ['165,146,245', '122,98,230'], pk: ['245,163,211', '200,88,172'], am: ['255,201,138', '196,132,58'], sk: ['134,210,242', '52,150,190'], gr: ['149,224,188', '52,156,118'] }, rings = [];
const rim = (b, py, px, r, g) => { const x = b.x - px - g, y = b.y - py - g, w = b.w + 2 * (px + g), h = b.h + 2 * (py + g), R = Math.min(r + g, w / 2, h / 2), a = w - 2 * R, c = h - 2 * R, q = Math.PI * R / 2, P = 2 * (a + c) + 4 * q; return { P, at: u => { u = (u % P + P) % P; if (u < a) return [x + R + u, y]; u -= a; if (u < q) { const t = u / R; return [x + w - R + Math.sin(t) * R, y + R - Math.cos(t) * R]; } u -= q; if (u < c) return [x + w, y + R + u]; u -= c; if (u < q) { const t = u / R; return [x + w - R + Math.cos(t) * R, y + h - R + Math.sin(t) * R]; } u -= q; if (u < a) return [x + w - R - u, y + h]; u -= a; if (u < q) { const t = u / R; return [x + R - Math.sin(t) * R, y + h - R + Math.cos(t) * R]; } u -= q; if (u < c) return [x, y + h - R - u]; u -= c; const t = u / R; return [x + R - Math.cos(t) * R, y + R - Math.sin(t) * R]; } }; };
/*TINT*/
/* 색 이름 몇 개를 고리로 잇는 띠의 마디 n개. 'r,g,b' */
const loop = (names, dk, n) => { const T = Tint.ring(names.map(k => HUES[k][dk].split(',').map(v => v / 255)), n); return Array.from({ length: n }, (_, i) => [0, 1, 2].map(k => Math.round(T[i * 3 + k] * 255)).join(',')); }, s01 = (a, b, x) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
const wpaint = () => { const c = fx.getContext('2d'), W = stage.offsetWidth, H = stage.offsetHeight, Q = 2; if (fx.width !== W * Q) { fx.width = W * Q; fx.height = H * Q; } c.setTransform(Q, 0, 0, Q, 0, 0); c.clearRect(0, 0, W, H); const dk = an.classList.contains('cv-dark') ? 1 : 0;
 for (const w of rings) { if (!w.el.isConnected) continue; const b = K.box(w.el), t = w.t, run = K.calm ? 1 : K.ease.std(Math.min(1, t / RUN)), off = K.calm ? 1 - s01(120, 520, t) : 1 - s01(RUN + 60, RING, t), hit = K.calm ? 0 : Math.max(0, (t - RUN * .62) / (RING - RUN * .62)), o = rim(b, w.pad[0], w.pad[1], w.r, 0);
  if (w.u == null) { let m = 1e9; for (let u = 0; u < o.P; u += 6) { const [x, y] = o.at(u), d = Math.hypot(x - w.x, y - w.y); if (d < m) { m = d; w.u = u; } } }
  /* 한 바퀴를 한 획으로 긋는다. 둘레의 자리마다 밝기와 색을 재서 가운데를 도는 그러데이션(conic)의 마디로 옮긴다 */
  const N = 96, band = (w.band || (w.band = {}))[dk] || (w.band[dk] = loop(w.c, 1 - dk, N)), col = f => band[Math.floor(f * N) % N];
  const pass = (g, width, al, front) => { const q = g ? rim(b, w.pad[0], w.pad[1], w.r, g) : o, k = q.P / o.P, G = c.createConicGradient(0, b.cx, b.cy), S = []; for (let i = 0; i < N; i++) { const f = i / N, far = Math.min(f, 1 - f) * 2, z = run * 1.12 - far, lit = front ? s01(0, .1, z) * (1 + 1.4 * Math.exp(-(((z - .07) / .08) ** 2)) * (1 - run)) : 1, [x, y] = q.at(w.u * k + f * q.P); S.push([(Math.atan2(y - b.cy, x - b.cx) / Math.PI / 2 + 1) % 1, `rgba(${col(f)},${Math.min(1, al * lit).toFixed(3)})`]); }
   S.sort((m, n) => m[0] - n[0]); G.addColorStop(0, S[0][1]); S.forEach(m => G.addColorStop(m[0], m[1])); G.addColorStop(1, S[0][1]); c.strokeStyle = G; c.lineWidth = width; c.beginPath(); c.roundRect(b.x - w.pad[1] - g, b.y - w.pad[0] - g, b.w + 2 * (w.pad[1] + g), b.h + 2 * (w.pad[0] + g), w.r + g); c.stroke(); };
  const p = w.p; [[26, .05], [20, .06], [14, .08], [9, .12], [5, .2]].forEach(([n, a]) => pass(0, n, a * off * (.6 + .4 * p), true)); pass(0, 2.5, .95 * off, true);
  if (hit > 0 && hit < 1) { const e = K.ease.out(hit), g = 2 + w.out * p * e, a = (1 - hit) ** 1.5 * p; pass(g, 14 - 6 * e, .1 * a); pass(g, 8 - 4 * e, .2 * a); pass(g, 3.5 - 2 * e, .7 * a); } } };
const RUN = 240, RING = 720; let wrun = null;
K.ring = (el, { p = 1, c, x, y, pad = [8, 12], r = 20, out = 8 } = {}) => { const b = K.box(el); rings.push({ el, p, c: c || (el.dataset.hue || 'vi pk sk').split(' '), x: x ?? b.cx, y: y ?? b.b, pad, r, out, t: 0 }); if (!wrun) wrun = run(dt => { for (const w of rings) w.t += dt * 1000; for (let i = rings.length; i--;) if (rings[i].t >= RING) rings.splice(i, 1); wpaint(); if (!rings.length) { wrun = null; return true; } }); };
/* 놓은 충격. 이웃이 거리만큼 늦게, 가까울수록 크게 밀렸다가 제자리로 돌아온다(끝 자리는 그대로). 스프링이 달리는 중이면 속도만 더한다 */
K.jolt = (x, y, els, p = 1, reach = 150) => { if (K.calm) return; els.forEach(e => { const b = K.box(e), nx = Math.max(b.x, Math.min(x, b.r)), ny = Math.max(b.y, Math.min(y, b.b)), vx = b.cx - x, vy = b.cy - y, L = Math.hypot(vx, vy) || 1, d = Math.hypot(nx - x, ny - y); if (d > reach) return; const f = Math.pow(1 - d / reach, 1.5) * 280 * p; K.after(d * .45, () => { if (K.active && K.active.el === e) return; const m = st(e), nxv = m.d.x, t = { x: m.to.x ?? m.v.x, y: m.to.y ?? m.v.y }; K.to(e, t, 'drop', { x: nxv, y: m.d.y + Math.sign(vy) * f * Math.abs(vy) / L }); }); }); };
K.land = (e, p = 1) => K.to(e, { s: 1 }, 'drop', { s: -1.5 * p });   // 착지: 살짝 눌렸다가 1배로
K.power = g => Math.min(1, .55 + Math.hypot(g.vx, g.vy) / 2400);     // 놓은 속도 → 빛의 세기
/* ── 듣기 ── */
K.on = (e, t, f, o) => { e.addEventListener(t, f, o); offs.push(() => e.removeEventListener(t, f, o)); };
K.say = (t, calm) => { if (K.calm && calm) t = calm; if (say.textContent !== t) { say.textContent = t; say.animate && !K.calm && say.animate([{ opacity: .2 }, { opacity: 1 }], { duration: 160 }); } };
K.buzz = () => { try { navigator.vibrate && navigator.userActivation && navigator.userActivation.hasBeenActive && navigator.vibrate(8); } catch (_) { } dot.classList.remove('bz'); void dot.offsetWidth; dot.classList.add('bz'); };   // 진동. 기기에서는 진동, 시안에서는 아래 점이 반짝임
/* 끌기. from = 잡을 수 있는 것, hold = 손가락은 400ms 꾹 눌러야(마우스는 4px 움직이면) 시작, skip = 잡지 않을 것.
   start · move · end · cancel · tap(끌지 않고 뗌)에 g = { el, x, y, x0, y0, dx, dy, vx, vy, target, fake } */
K.drag = (box, o) => K.on(box, 'pointerdown', e => {
 if (e.button || K.active || (o.skip && e.target.closest(o.skip))) return; const el = o.from ? e.target.closest(o.from) : box; if (!el || !box.contains(el) || (o.when && !o.when(el))) return;
 const p = pt(e), id = e.pointerId, fake = id === 77, g = { el, target: e.target, x: p.x, y: p.y, x0: p.x, y0: p.y, dx: 0, dy: 0, vx: 0, vy: 0, fake, e }; let on = false, dead = false, h = [[K.t, performance.now(), p.x, p.y]], tm;
 const touch = fake || e.pointerType === 'touch', slop = o.slop ?? (o.hold && touch ? 8 : 4);
 const begin = () => { if (dead || on) return; on = true; K.active = g; if (!fake) try { box.setPointerCapture(id); } catch (_) { } o.start && o.start(g); };
 const move = v => { if (v.pointerId !== id || dead) return; const q = pt(v); g.x = q.x; g.y = q.y; g.dx = q.x - g.x0; g.dy = q.y - g.y0; g.e = v; const now = fake ? K.t : performance.now(); h.push([now, now, q.x, q.y]); while (h.length > 2 && now - h[0][fake ? 0 : 1] > 90) h.shift();
  if (!on) { const far = Math.hypot(g.dx, g.dy) > slop; if (!far) return; if (o.hold && touch) { stop(); return; } if (o.axis === 'x' && Math.abs(g.dy) > Math.abs(g.dx) || o.axis === 'y' && Math.abs(g.dx) > Math.abs(g.dy)) { stop(); return; } begin(); }
  const a = h[0], s = Math.max(8, now - a[fake ? 0 : 1]) / 1000; g.vx = (q.x - a[2]) / s; g.vy = (q.y - a[3]) / s; v.cancelable && v.preventDefault(); o.move && o.move(g); };
 const stop = () => { dead = true; tm && tm(); document.removeEventListener('pointermove', move); document.removeEventListener('pointerup', up); document.removeEventListener('pointercancel', no); document.removeEventListener('keydown', key); if (K.active === g) K.active = null; };
 const up = v => { if (v.pointerId !== id) return; const was = on, now = fake ? K.t : performance.now(); if (now - h[h.length - 1][fake ? 0 : 1] > 80) g.vx = g.vy = 0; stop(); if (was) { const eat = c => { c.stopPropagation(); c.preventDefault(); }; if (!fake) { box.addEventListener('click', eat, { capture: true, once: true }); setTimeout(() => box.removeEventListener('click', eat, true), 60); } K.ate = K.t; o.end && o.end(g); } else o.tap && o.tap(g); };
 const no = v => { if (v.pointerId !== id) return; const was = on; stop(); was && (o.cancel || o.end) && (o.cancel || o.end)(g); };
 const key = v => { if (v.key === 'Escape' && on) no({ pointerId: id }); };
 g.cancel = () => no({ pointerId: id });
 document.addEventListener('pointermove', move, { passive: false }); document.addEventListener('pointerup', up); document.addEventListener('pointercancel', no); document.addEventListener('keydown', key); offs.push(stop);
 if (o.now) begin(); else if (o.hold && touch) { if (fake) tm = K.after(400, begin); else { const i = setTimeout(begin, 400); tm = () => clearTimeout(i); } }
});
/* 가장자리 자동 스크롤. y = 손가락(화면 좌표). 끝 72px 안에서 가까울수록 빠르다. 움직인 만큼 돌려준다 */
K.edge = (sc, y, dt) => { const b = K.box(sc), z = 72, a = Math.max(0, 1 - (y - b.y) / z), c = Math.max(0, 1 - (b.b - y) / z), p = Math.min(1, Math.max(a, c)); if (!p) return 0; const t = sc.scrollTop; sc.scrollTop = t + (a > c ? -1 : 1) * 900 * p * p * dt; return sc.scrollTop - t; };
/* 세로 목록의 순서 바꾸기. 든 것은 손가락을 따르고 이웃은 비켜 준다. 놓으면 던진 속도 그대로 제자리에 가라앉는다.
   o: items, handle(있으면 바로 잡힘, 없으면 꾹 누름), scroller, onPick, onMove(n, from), onDrop(el, from, to), onCancel, skip */
K.sort = (list, o) => { let el, all, base, i0, i1, H, s0, stop, g, far;
 const place = () => { const ds = o.scroller ? o.scroller.scrollTop - s0 : 0, y = g.dy + ds, B = base[i0], L = base[base.length - 1]; far = Math.max(far, Math.abs(y)); let vis = K.rub(y, base[0].y - B.y, L.b - B.b, 60); if (o.scroller) { const c = K.box(o.scroller); vis = Math.max(c.y + 12 - B.y + ds, Math.min(vis, c.b - 12 - B.b + ds)); } K.set(el, { y: vis }); const top = B.y + vis, bot = top + B.h; let n = i0; for (let j = i0 + 1; j < all.length; j++) if (bot > base[j].cy) n = j; for (let j = i0 - 1; j >= 0; j--) if (top < base[j].cy) n = j;
  if (n !== i1) { i1 = n; K.buzz(); all.forEach((e, j) => { if (e !== el) K.to(e, { y: j > i0 && j <= n ? -H : j < i0 && j >= n ? H : 0 }, 'shift'); }); o.onMove && o.onMove(n, i0); } };
 const done = () => { stop && stop(); el.classList.remove('up'); };
 K.drag(list, { from: o.handle || o.items, hold: !o.handle, slop: o.handle ? 2 : undefined, skip: o.skip, when: o.when,
  start: q => { g = q; far = 0; el = q.el.closest(o.items); all = K.$$(o.items, list).filter(e => e.parentElement === el.parentElement); base = all.map(e => K.box(e)); i0 = i1 = all.indexOf(el); s0 = o.scroller ? o.scroller.scrollTop : 0; const nx = all[i0 + 1], pv = all[i0 - 1]; H = base[i0].h + (nx ? base[i0 + 1].y - base[i0].b : pv ? base[i0].y - base[i0 - 1].b : 0); el.classList.add('up', 'lifted'); K.to(el, { s: 1.02 }, 'fast'); K.buzz(); stop = o.scroller && K.every(dt => { if (K.edge(o.scroller, g.y, dt)) place(); }); o.onPick && o.onPick(el, i0); },
  move: place,
  end: q => { done(); K.buzz(); const e = el, f = i0, t = i1, v = new Map([[e, { y: q.vy }]]); K.flip(all, () => { if (t !== f) e.parentElement.insertBefore(e, t > f ? all[t].nextSibling : all[t]); }, 'base', v).then(() => K.active && K.active.el === e || e.classList.remove('lifted')); K.to(e, { y: 0 }, 'base', { y: q.vy }); K.land(e, K.power(q)); if (o.ring !== false && (t !== f || far > 8)) { const pw = K.power(q), b = K.box(e); K.ring(e, { p: pw, x: q.x, y: q.y, c: o.hue && o.hue(e), ...o.ring }); K.jolt(b.cx, b.cy, all.filter(x => x !== e), pw); } o.onDrop && o.onDrop(e, f, t, q); },
  cancel: () => { done(); const e = el; all.forEach(x => K.to(x, { y: 0 }, 'base')); K.to(e, { s: 1 }, 'base').then(() => e.classList.remove('lifted')); o.onCancel && o.onCancel(e); } }); };
/* ── 시연 손가락. 진짜와 같은 길(포인터 이벤트)로 화면을 만진다. 사람이 화면을 누르면 바로 멈춘다 ── */
const F = { x: 0, y: 0, down: false, el: null };
const spot = a => typeof a === 'string' ? spot(K.$(a)) : Array.isArray(a) ? { x: a[0], y: a[1] } : a.nodeType ? (b => ({ x: b.cx, y: b.cy }))(K.box(a)) : a;
const fire = (t, el) => { const [l, r, z] = Z(); el.dispatchEvent(new PointerEvent(t, { bubbles: true, cancelable: true, composed: true, pointerId: 77, pointerType: 'touch', isPrimary: true, button: t === 'pointermove' ? -1 : 0, buttons: t === 'pointerup' ? 0 : 1, clientX: l + F.x * z, clientY: r + F.y * z })); };
const fpaint = () => { K.set(fg, { x: F.x - 22, y: F.y - 22 }); };
const mkD = me => { const ok = () => { if (tok !== me) throw 'stop'; }; const D = {
  say: (t, c) => { ok(); K.say(t, c); }, wait: async ms => { ok(); await K.wait(ms); ok(); },
  go: async (a, ms = 450, ease = K.ease.io) => { ok(); const p = spot(a), x = F.x, y = F.y; let n = 0; if (!F.shown) { F.shown = true; F.x = p.x; F.y = p.y; fpaint(); K.to(fg, { o: 1 }, 'fast'); await K.wait(120); ok(); return; } await new Promise(r => run(dt => { if (tok !== me) { r(); return true; } n += dt * 1000; const q = Math.min(1, n / ms), k = q >= 1 ? 1 : ease(q); F.x = x + (p.x - x) * k; F.y = y + (p.y - y) * k; fpaint(); if (F.down) fire('pointermove', F.el); if (q >= 1) { r(); return true; } })); ok(); },
  down: async a => { if (a) await D.go(a); ok(); const [l, t, z] = Z(); F.el = document.elementFromPoint(l + F.x * z, t + F.y * z) || stage; F.down = true; K.to(fg, { s: .8 }, 'fast'); fire('pointerdown', F.el); await K.wait(40); ok(); },
  up: async () => { ok(); if (F.down) { F.down = false; const n = K.ate; fire('pointerup', F.el); K.to(fg, { s: 1 }, 'fast'); if (n === K.ate && F.el.isConnected && !F.moved) F.el.click ? F.el.click() : F.el.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true })); } F.moved = false; await K.wait(40); ok(); },
  hold: async a => { await D.down(a); await D.wait(420); },                       // 꾹 누르기
  move: async (a, ms = 600, ease) => { F.moved = true; await D.go(a, ms, ease); },    // 누른 채 옮기기
  by: async (dx, dy, ms = 600, ease) => D.move([F.x + dx, F.y + dy], ms, ease),
  tap: async a => { await D.down(a); await D.wait(60); await D.up(); },
  drag: async (a, b, ms = 700, o = {}) => { await (o.hold ? D.hold(a) : D.down(a)); await D.move(b, ms, o.ease); if (o.rest) await D.wait(o.rest); await D.up(); },
  scroll: async (sc, dy, ms = 600) => { ok(); const e = typeof sc === 'string' ? K.$(sc) : sc, y = e.scrollTop; await K.tween(ms, p => { e.scrollTop = y + dy * p; }, K.ease.io); ok(); },
  hide: async () => { F.shown = false; await K.to(fg, { o: 0 }, 'fast'); }, at: () => ({ x: F.x, y: F.y }), mark: n => { ok(); (K.marks = K.marks || []).push([n, K.t]); } }; return D; };
const btn = n => an.querySelector(`[data-ctl="${n}"]`), press = (n, v) => { const b = btn(n); b.setAttribute('aria-pressed', String(v)); b.classList.toggle('on', v); };
const halt = () => { if (!tok) return; tok = null; if (F.down) { F.down = false; fire('pointercancel', F.el && F.el.isConnected ? F.el : document.body); } F.shown = F.moved = false; K.to(fg, { o: 0, s: 1 }, 'fast'); press('play', false); };
const reset = () => { halt(); offs.forEach(f => f()); offs = []; live.clear(); if (raf) cancelAnimationFrame(raf); raf = 0; M = new WeakMap(); K.active = null; K.ate = 0; rings.length = 0; wrun = null; wpaint(); over.textContent = ''; stage.innerHTML = saved; K.set(fg, { o: 0, s: 1 }); F.shown = F.down = F.moved = false; say.textContent = note;
 K.on(stage, 'touchmove', e => { if (K.active && e.cancelable) e.preventDefault(); }, { passive: false }); K.on(stage, 'dragstart', e => e.preventDefault()); K.on(stage, 'click', e => { const a = e.target.closest('a'); if (a) e.preventDefault(); }); init(K, stage); };
const play = async () => { reset(); const me = tok = {}; press('play', true); try { await demo(K, mkD(me), stage); if (tok === me) { await K.wait(900); halt(); } } catch (e) { if (e !== 'stop') { console.error(e); K.err = String(e && e.stack || e); halt(); } } };
stage.addEventListener('pointerdown', e => { if (e.isTrusted && tok) halt(); }, true);
btn('play').onclick = () => tok ? halt() : play(); btn('reset').onclick = reset;
btn('slow').onclick = () => { K.slow = K.slow === 1 ? 4 : 1; press('slow', K.slow !== 1); an.classList.toggle('slowmo', K.slow !== 1); };
btn('calm').onclick = () => { K.calm = !K.calm; press('calm', K.calm); an.classList.toggle('rm', K.calm); };
btn('dark').onclick = () => { const d = an.classList.toggle('cv-dark'); an.classList.toggle('cv-light', !d); press('dark', d); };
if (K.calm) { press('calm', true); an.classList.add('rm'); }
const mc = new MessageChannel(), yq = []; mc.port1.onmessage = () => { const f = yq.shift(); f && f(); }; const yieldNow = () => new Promise(r => { yq.push(r); mc.port2.postMessage(0); });
/* 촬영 · 검사용: 시계를 손으로 넘긴다 */
K.test = { play, reset, busy: () => !!tok, manual: () => { manual = true; if (raf) cancelAnimationFrame(raf); raf = 0; }, run: async ms => { for (let n = 0; n < ms; n += 1000 / 60) { tick(1 / 60 / K.slow); await yieldNow(); } return K.t; } };
K.end = () => { halt(); offs.forEach(f => f()); live.clear(); if (raf) cancelAnimationFrame(raf); };
reset(); window.__an = K; return K;
