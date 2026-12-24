/* 빛. 그리는 식은 lux.js 하나(메인 홈의 일렁임 · 진입 · 스크롤 · 스플래시가 모두 같은 식). 글과 버튼의 뒤(.lx)에만 놓인다.
   빛이 타는 둘레 = 본문. 접은 화면은 화면 전체, 펼친 화면은 사이드바를 뺀 종이 한 장 */
/*LUX*/
const host = K.box(K.$('main')), lx = an.querySelector('.lx'), LW = host.w, LH = host.h, LR = host.x > 0 ? 20 : 28; let glow = [];
Object.assign(lx.style, { inset: 'auto', left: host.x + 'px', top: host.y + 'px', width: LW + 'px', height: LH + 'px', borderRadius: LR + 'px' });
const sm = (a, b, x) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
K.sm = sm;
/* 이번 장면의 빛 한 장을 더한다. 값의 뜻은 lux.js 맨 위 */
K.light = o => { if ((o.a ?? 1) > .01) glow.push(o); };
/* 장면을 시작할 때 비우고, 다 더한 뒤 그린다 */
K.wipe = () => { glow = []; };
K.shine = tm => { const key = glow.length ? 1 : 0; if (!key && !lx.lit) return; lx.lit = key; Lux.paint(lx, { W: LW, H: LH, R: LR, tm, dk: an.classList.contains('cv-dark') ? 1 : 0, kind: K.kind || 'flow', pal: K.pal || 0, list: glow }); };
/* 메인 홈 → 프로젝트. r = 0 바닥의 일렁임, 1 위에서 만나 사라짐. 바닥의 빛이 그대로 양옆으로 옮겨 가 변을 탄다 */
K.enter = (r, o = {}) => { lx.style.setProperty('--z', 64 - 112 * sm(.06, .34, o.seen ?? r) + 'px'); /* 프로젝트의 글이 바닥에 나타나기 전에 가림을 내린다 */ K.light({ ...o, mv: sm(0, .3, r), head: r + .34, tail: r * 1.45 - .52, a: (o.a ?? 1) * (1 - sm(.82, 1, r)), ba: (o.ba || 0) * (1 - sm(0, .3, r)) }); };
/* 스크롤에서 속도와 방향을 뽑는다. 스크롤 이벤트를 기다리지 않고 장면마다 자리를 잰다. down · up = 아래 · 위의 세기(0–1), v = 부드러운 속도(px/s), run = 흐른 거리, hit = 끝에 닿은 순간 */
K.flow = sc => { const m = { v: 0, down: 0, up: 0, run: 0, y: sc.scrollTop, raw: 0, hit: 0 }; m.step = dt => { const y = sc.scrollTop, max = sc.scrollHeight - sc.clientHeight, r = (y - m.y) / Math.max(dt, .001); m.hit = 0; if (y !== m.y && (y >= max - .5 || y <= .5) && Math.abs(m.raw) > 500) m.hit = Math.sign(r) * Math.min(1, Math.abs(m.raw) / 2600); m.run += y - m.y; m.y = y; m.raw = r;
  m.v += (r - m.v) * Math.min(1, dt * (Math.abs(r) > Math.abs(m.v) ? 16 : 7)); const g = Math.min(1, Math.abs(m.v) / 1900); for (const k of ['down', 'up']) { const T = (k === 'down') === (m.v > 0) ? g : 0; m[k] += (T - m[k]) * Math.min(1, dt * (T > m[k] ? 14 : 3.2)); } if (m.hit) m[m.hit > 0 ? 'down' : 'up'] = Math.max(m[m.hit > 0 ? 'down' : 'up'], .55 + .45 * Math.abs(m.hit)); return m; }; return m; };
/* 스크롤 오로라. 내리면 아래에서, 올리면 위에서 일어나 속도만큼 양옆을 기어오른다. 멈추면 온 길로 돌아간다 */
K.aurora = (m, k = 1) => { for (const [n, top] of [['down', false], ['up', true]]) { const g = m[n] * k; if (g > .02) K.light({ top, loc: 1, lv: .3 * g, head: K.calm ? .3 : .24 + .5 * g, a: sm(0, .3, g) }); } };
/* 스크롤의 손맛. 손가락에서 먼 블록일수록 살짝 늦게 따라온다(최대 7). 멈추면 제자리 */
K.lag = (els, m, fy) => { const v = Math.max(-1, Math.min(1, m.v / 2600)); els.forEach(e => { if (K.calm) { if (K.get(e).y) K.set(e, { y: 0 }); return; } const y = v * 7 * Math.min(1, Math.abs(e.__cy - m.y - fy) / (LH * .7)); if (Math.abs(y - K.get(e).y) > .02) K.set(e, { y: Math.abs(y) < .05 ? 0 : y }); }); };
