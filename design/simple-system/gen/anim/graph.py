"""관계도 만지기: 카드 끌기 · 연결 · 선 고치기 · 판 옮기기. 모양은 screens.nodes()와 같고, 선은 카드의 지금 자리에서 다시 그린다."""
from anim.kit import *
import more, flow as fl, extra as x
def world(pts, edges, ox, oy, on="하늬", dots=False):
    """판과 그 위의 카드. pts는 원래 시안의 좌표, ox · oy는 판의 왼쪽 위."""
    lb = "".join(f'<span class="lb" data-a="{a}" data-b="{b}" data-dir="{0 if t in s.TWOWAY else 1}" style="transform: translate({(pts[a][0] + pts[b][0]) / 2 - ox}px, {(pts[a][1] + pts[b][1]) / 2 - oy}px)"><span>{t}</span></span>' for a, b, t in edges)
    nd = "".join(btn((face(n, 32) if n in WHO else I(ic, 20, "sub")) + col(f'<span style="font-size: 15px; line-height: 20px; font-weight: 600">{n}</span>' + sub(d, "white-space: nowrap"), 0),
        f"position: absolute; left: {x - ox}px; top: {y - oy}px; width: max-content; min-height: 56px; padding: 4px 16px 4px 12px; box-sizing: border-box; border: 1px solid var(--edge); border-radius: 28px; background: var(--bg); display: flex; align-items: center; gap: 12px; cursor: grab",
        extra=f' class="nd{" on" if n == on else ""}" aria-pressed="{"true" if n == on else "false"}" data-n="{n}" data-x="{x - ox}" data-y="{y - oy}" data-hue="{HUE.get(n, "sk vi sk")}"') for n, (x, y, d, ic) in pts.items())
    pt = "".join(f'<i class="pt" data-side="{k}" aria-hidden="true" style="transform: translate({pts[on][0] - ox + 78 * k}px, {pts[on][1] - oy}px)"></i>' for k in (-1, 1)) if dots else ""
    return f'<div class="pl" style="position: absolute; left: {ox}px; right: 12px; top: {oy}px; bottom: 12px; overflow: hidden; border-radius: 28px"><div class="wd"><svg class="sv" aria-hidden="true" width="1" height="1" fill="none"></svg>{lb}{nd}{pt}</div></div>'
def cls(x, c): return re.sub(r"^<(\w+)", rf'<\1 class="{c}"', x, count=1)
def away(x, c): return re.sub(r'style="', 'inert style="visibility: hidden; ', cls(x, c), count=1)   # 처음에 숨겨 둘 것
# 판의 바탕은 빛(.fx)보다 뒤에 있어야 테두리 빛이 보인다. 그래서 판이 아니라 .frame에 칠한다
def css(l=12, t=64): return f'.frame::before{{content:"";position:absolute;left:{l}px;right:12px;top:{t}px;bottom:12px;border-radius:28px;background:var(--side)}}' + """
.pl{touch-action:none;isolation:isolate}.wd{position:absolute;left:0;top:0;width:0;height:0;transform-origin:0 0}
.nd{translate:-50% -50%}.nd.on,.nd.tg{border-color:var(--accent)!important;box-shadow:inset 0 0 0 1px var(--accent)}
.nd::after{content:"";position:absolute;inset:-1px;border-radius:28px;box-shadow:0 4px 24px #0000002e;opacity:0;transition:opacity .15s linear;z-index:-1}.nd.up::after{opacity:1}
.sv{position:absolute;left:0;top:0;overflow:visible}.sv path{stroke-linecap:round;stroke-linejoin:round}
.ln{stroke:var(--edge)}.ln.hot{stroke:var(--accent)}.tmp{stroke:var(--accent);stroke-width:2;stroke-dasharray:4 6;stroke-linecap:butt!important}
.gd{stroke:var(--accent);stroke-width:1;vector-effect:non-scaling-stroke;visibility:hidden}.gd.on{visibility:visible}
.lb{position:absolute;left:0;top:0;width:0;height:0}.lb>span{position:absolute;translate:-50% -50%;padding:2px 8px;font-size:13px;line-height:20px;white-space:nowrap;background:var(--side)}.lb.hot>span{color:var(--accent)}
"""
GRAPH = r"""
/* 판. 자리는 판의 왼쪽 위에서 잰다. 카드의 자리 = 처음 자리 + K가 움직인 만큼. 선 · 화살촉 · 이름은 언제나 draw()가 카드의 지금 자리에서 그린다 */
const pl = K.$('.pl'), wd = K.$('.wd'), sv = K.$('.sv'), PB = K.box(pl), V = { x: 0, y: 0, z: 1 }, before = [], after = [], hist = [];
const num = v => K.set({ style: {} }, { x: v }), val = o => K.get(o).x, lim = (v, a, b) => Math.max(a, Math.min(b, v)), here = g => ({ x: (g.x - PB.x - V.x) / V.z, y: (g.y - PB.y - V.y) / V.z });   // num = 요소 없이 스프링만 쓰는 값
const path = c => { const p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.setAttribute('class', c); sv.appendChild(p); return p; };
const all = K.$$('.nd').map(el => ({ el, n: el.dataset.n, x: +el.dataset.x, y: +el.dataset.y, hw: el.offsetWidth / 2 })), of = n => all.find(m => m.n === n), at = n => { const v = K.get(n.el); return { x: n.x + v.x, y: n.y + v.y }; };
const rimOf = (n, u, v) => { const a = n.hw - 28; u = Math.abs(u); v = Math.abs(v); return 28 * u <= a * v ? 28 / v : a * u + Math.sqrt(784 - a * a * v * v); };   // 가운데에서 (u, v) 쪽 테두리까지. 카드의 양 끝은 반지름 28의 반원
const way = (A, B) => { const x = B.x - A.x, y = B.y - A.y, L = Math.hypot(x, y) || 1; return { L, u: x / L, v: y / L }; };
/* 선 하나. hot 고름 · cut 가운데에서 갈라진 만큼 · gr 그어진 만큼 · hd 양 끝의 화살촉 (모두 0–100) */
const E = [], link = (a, b, dir, lb) => { if (!lb) { lb = document.createElement('span'); lb.className = 'lb'; lb.innerHTML = '<span></span>'; sv.after(lb); K.set(lb.firstChild, { o: 0 }); } const e = { a, b, dir, lb, tx: lb.firstElementChild, ln: path('ln'), hp: [path('ln'), path('ln')], hot: num(0), cut: num(0), gr: num(100), hd: [num(dir < 0 ? 100 : 0), num(dir > 0 ? 100 : 0)] }; E.push(e); return e; };
const drop = e => { E.splice(E.indexOf(e), 1); [e.ln, ...e.hp, e.lb].forEach(x => x.remove()); };
const turn = (e, d) => { e.dir = d; K.to(e.hd[0], { x: d < 0 ? 100 : 0 }); K.to(e.hd[1], { x: d > 0 ? 100 : 0 }); wake(); };
const heat = (e, on) => { [e.ln, ...e.hp, e.lb].forEach(x => x.classList.toggle('hot', on)); K.to(e.hot, { x: on ? 100 : 0 }); wake(); };
const line = e => { const A = at(e.a), B = at(e.b), { L, u, v } = way(A, B), ka = rimOf(e.a, u, v), kb = rimOf(e.b, u, v), P = (k, s = 0) => `${(A.x + u * k + v * s).toFixed(1)} ${(A.y + v * k - u * s).toFixed(1)}`, m = L / 2, c = lim(val(e.cut) / 94, 0, 1), a = ka - 4, b = L - kb + 4, w = 1.5 + val(e.hot) / 100 * 1.5;
 e.ln.setAttribute('d', L < ka + kb || c > .995 ? '' : c > .002 ? `M${P(a)}L${P(m - (m - a) * c)}M${P(b)}L${P(m + (b - m) * c)}` : `M${P(a)}L${P(a + (b - a) * val(e.gr) / 100)}`); e.ln.style.strokeWidth = w;
 e.hp.forEach((p, i) => { const h = val(e.hd[i]) / 100 * Math.min(1, (1 - c) * 2.5), t = i ? L - kb - 4 : ka + 4, k = (i ? -9 : 9) * h; p.setAttribute('d', h > .05 && L > ka + kb + 12 ? `M${P(t + k, 5 * h)}L${P(t)}L${P(t + k, -5 * h)}` : ''); p.style.strokeWidth = w; });
 e.lb.style.opacity = lim((L - ka - kb - Math.abs(u) * e.tx.offsetWidth - Math.abs(v) * 24) / 12, 0, 1); e.lb.style.transform = `translate(${(A.x + u * m).toFixed(1)}px,${(A.y + v * m).toFixed(1)}px)`; };
const draw = () => { for (const n of all) n.hw = n.el.offsetWidth / 2; E.forEach(line); after.forEach(f => f()); };
/* 그리는 고리. 스프링이 모두 움직인 다음에 그려야 선이 늦지 않으므로 장면마다 맨 뒤로 다시 선다. 마지막으로 깨운 뒤 2초면 쉰다 */
let loop = null, left = 0; const again = () => { const old = loop; loop = left > 0 ? K.every(step) : null; old && old(); }, step = dt => { before.forEach(f => f(dt)); draw(); left -= dt; again(); }, wake = () => { left = 2; again(); };
/* 붙음. 목표가 바뀌는 순간의 차이만 스프링으로 줄인다. 그 밖에는 손가락과 1:1 */
const glue = () => { const r = { style: {} }, key = {}, was = {}; return { start: p => { K.set(r, { x: 0, y: 0 }); for (const a of 'xy') { key[a] = null; was[a] = p[a]; } }, to: (a, goal, k) => { if (k !== key[a]) { K.set(r, { [a]: K.get(r)[a] + was[a] - goal }); K.to(r, { [a]: 0 }, 'fast'); key[a] = k; } was[a] = goal; return goal + K.get(r)[a]; } }; };
/* 고르기 · 나타남 */
let sel = of((K.$('.nd.on') || { dataset: {} }).dataset.n), front = 1; const picked = [], pick = n => { if (n === sel) return; sel = n; all.forEach(m => { m.el.classList.toggle('on', m === n); m.el.setAttribute('aria-pressed', String(m === n)); }); picked.forEach(f => f(n)); wake(); };
const show = (e, on, off = { y: 8 }) => { e.__on = on; e.toggleAttribute('inert', !on); if (on) e.style.visibility = ''; return K.to(e, on ? { o: 1, x: 0, y: 0, s: 1 } : { o: 0, ...off }, 'fast').then(() => { if (!e.__on) e.style.visibility = 'hidden'; }); };
/* 테두리 빛. 카드의 모양 그대로. 둥근 카드에서 바깥으로 멀리 튕기면 물결로 보여 6만 */
const glow = (n, x, y, p) => { K.ring(n.el, { p, x, y, pad: [1, 1], r: 29 * V.z, out: 6 }); K.buzz(); };
/* 카드 끌기. foot = 아래 버튼이 차지한 높이 */
const cards = ({ foot = 16, lift } = {}) => { let d = null; const gl = glue(), gd = { x: path('gd'), y: path('gd') };
 const room = n => ({ x: [(16 - V.x) / V.z + n.hw, (PB.w - 16 - V.x) / V.z - n.hw], y: [(16 - V.y) / V.z + 28, (PB.h - foot - V.y) / V.z - 28] }), size = (m, a) => a === 'x' ? m.hw : 28;
 const guide = (a, b) => { gd[a].classList.toggle('on', !!b); if (!b) return; const o = a === 'x' ? 'y' : 'x', r = all.filter(m => m === d.n || Math.abs(at(m)[a] + b.k * size(m, a) - b.l) < .5).flatMap(m => [at(m)[o] - size(m, o), at(m)[o] + size(m, o)]), p = Math.min(...r) - 12, q = Math.max(...r) + 12; gd[a].setAttribute('d', a === 'x' ? `M${b.l} ${p}V${q}` : `M${p} ${b.l}H${q}`); };
 const place = () => { const { n, g, p } = d, T = 8 / V.z, R = room(n), v = {}; for (const a of 'xy') { const raw = p[a] + g['d' + a] / V.z, free = K.rub(raw, ...R[a], 40); let b = null; if (Math.abs(raw - p[a]) > T) d.out[a] = true;   /* 떠나온 자리에는 한 번 벗어난 뒤에만 붙는다 */
   if (d.out[a]) for (const m of all) if (m !== n) for (const k of [0, -1, 1]) { const t = at(m)[a] + k * (size(m, a) - size(n, a)), q = Math.abs(t - free); if (q < T && (!b || q < b.q - .5)) b = { t, q, k, l: at(m)[a] + k * size(m, a) }; }
   const key = b ? b.k + ' ' + b.l.toFixed(0) : ''; if (key !== d.key[a]) { d.key[a] = key; if (b) { K.buzz(); K.say(b.k ? '끝이 맞는 자리에 살짝 붙음' : '가운데가 맞는 자리에 살짝 붙음'); } } d.to[a] = lim(b ? b.t : free, ...R[a]); d.on[a] = b; v[a] = gl.to(a, b ? b.t : free, key); }
  K.set(n.el, { x: v.x - n.x, y: v.y - n.y }); guide('x', d.on.x); guide('y', d.on.y); };
 const done = () => { d.n.el.classList.remove('up'); guide('x'); guide('y'); d = null; wake(); };
 before.push(() => d && place());
 K.drag(pl, { from: '.nd', start: g => { const n = of(g.el.dataset.n); d = { n, g, p: at(n), out: {}, key: { x: '', y: '' }, on: {}, to: {} }; gl.start(d.p); lift && lift(n); pick(n); n.el.style.zIndex = ++front; n.el.classList.add('up'); K.to(n.el, { s: 1.04 }, 'fast'); K.buzz(); K.say('선이 카드를 바로 따라옴'); wake(); }, move: () => { place(); draw(); left = 2; },
  end: g => { place(); const { n, to, on, p } = d, v = a => on[a] ? 0 : lim(g['v' + a], -1400, 1400) / V.z; hist.push([n, p]); K.to(n.el, { x: to.x - n.x, y: to.y - n.y }, 'drop', { x: v('x'), y: v('y') }); glow(n, g.x, g.y, K.power(g)); K.land(n.el, K.power(g)); done(); K.say('놓은 자리의 카드 테두리가 한 바퀴 빛남', '새 자리에 놓임'); },
  cancel: () => { const { n, p } = d; K.to(n.el, { x: p.x - n.x, y: p.y - n.y, s: 1 }); done(); K.say('취소 · 원래 자리로'); } });
 K.on(pl, 'click', e => { const c = e.target.closest('.nd'); if (c) { lift && lift(); pick(of(c.dataset.n)); } }); };
K.$$('.lb').forEach(l => link(of(l.dataset.a), of(l.dataset.b), +l.dataset.dir, l)); draw();
"""
CARDS3 = {n: more.PTS[n] for n in ("무진", "하늬", "라온")}
# ── 카드 끌기 ────────────────────────────────────────────
def node_html(): return s.main(more.gbar() + world(more.PTS, s.EDGES, 12, 64) + cls(s.pick("left: 28px; bottom: 28px"), "pk") + more.ADD())
NODE = GRAPH + r"""
const bar = K.$('.pk'); cards({ foot: 84 }); picked.push(n => show(bar, !!n));
K.drag(pl, { skip: '.nd', tap: () => pick(null) });
"""
NODE_DEMO = r"""
const n = t => K.$(`[data-n="${t}"]`), B = K.box(K.$('.pl')), X = t => K.box(n(t)).cx, Y = t => K.box(n(t)).cy;
await D.wait(300); D.say('카드를 바로 끌기'); await D.down(n('미르')); await D.move([404, 470], 420); await D.move([330, 596], 520); await D.move([X('하늬') + 5, 600], 460); await D.wait(420); D.mark('정렬선');
await D.by(-24, -6, 260); D.say('떼면 바로 풀림'); await D.wait(260); await D.by(22, 4, 300); await D.wait(300); await D.up(); await D.wait(1000);
D.say('빠르게 옮겨 놓기'); await D.down(n('라온')); await D.move([392, 400], 300); await D.move([374, Y('북항') + 5], 260, K.ease.out); await D.wait(400); D.mark('가로 정렬선'); await D.by(6, -40, 120, K.ease.lin); await D.up(); await D.wait(1000);
"""
# ── 연결 ────────────────────────────────────────────────
def link_html():
    sh = s.scrim(col(h1("하늬와 라온의 관계", 22) + x.relform("하늬", "라온") + primary("연결", st="width: 100%; box-sizing: border-box"), 16), None, "관계")
    return s.main(more.gbar() + world(CARDS3, s.EDGES[:1], 12, 64, dots=True)) + away(f'<div style="position: absolute; inset: 0">{sh}</div>', "sh")
LCSS = css() + """.pt{position:absolute;left:0;top:0;width:48px;height:48px;margin:-24px 0 0 -12px;cursor:crosshair;z-index:99}.pt{transform-origin:12px 24px}.pt[data-side="-1"]{margin-left:-36px;transform-origin:36px 24px}
.pt::after{content:"";position:absolute;left:6px;top:18px;width:12px;height:12px;box-sizing:border-box;border-radius:50%;background:var(--accent);box-shadow:0 0 0 2px var(--bg)}.pt[data-side="-1"]::after{left:30px}
.sh button{transition:background-color .15s,color .15s}
"""
LINK = GRAPH + r"""
const dots = K.$$('.pt'), tmp = path('tmp'), sh = K.$('.sh'), [dim, sheet] = sh.children, inp = K.$('input', sh), title = K.$('h1', sh), used = K.$$('button', sh).slice(0, -4), [ab, ba, both, ok] = K.$$('button', sh).slice(-4), gl = glue(); let L = null, ask = null;
/* 점은 고른 카드의 양 끝에 붙어 있다가, 잡으면 선의 끝이 되어 손가락을 따라온다 */
const home = d => { const p = at(sel); return { x: p.x + d.dataset.side * sel.hw, y: p.y }; }, back = () => { dots.forEach(d => { d.__off = false; sel && K.to(d, { o: 1, s: 1 }, 'fast'); }); wake(); }, joined = (a, b) => E.some(e => e.a === a && e.b === b || e.a === b && e.b === a);
after.push(() => { dots.forEach(d => { if (sel && !d.__off && !(L && L.dot === d)) K.set(d, home(d)); }); if (!L) { tmp.setAttribute('d', ''); return; }
 const a = at(L.n), t = K.get(L.dot), { L: len, u, v } = way(a, t), k = rimOf(L.n, u, v) - 4; tmp.setAttribute('d', len > k + 4 ? `M${a.x + u * k} ${a.y + v * k}L${t.x} ${t.y}` : ''); tmp.style.strokeDashoffset = k - len; });   // 점선의 마디를 끝점에 묶어, 카드에서 풀려 나오고 되감겨 들어간다
const aim = t => { if (t === L.to) return; if (L.to) L.to.el.classList.remove('tg'); if (t) { t.el.classList.add('tg'); K.buzz(); } L.to = t; K.say(t ? '카드 가까이에서 선이 붙음' : '선이 손가락을 따라옴'); };
const pull = () => { const f = here(L.g); let t = null, q = 24 / V.z; L.no = null; for (const m of all) if (m !== L.n) { const p = at(m), d = Math.hypot(Math.max(Math.abs(f.x - p.x) - m.hw, 0), Math.max(Math.abs(f.y - p.y) - 28, 0)); if (d > q) continue; if (joined(L.n, m)) L.no = m; else { q = d; t = m; } }
 aim(t); let p = f; if (t) { const c = at(t), { u, v } = way(at(L.n), c), k = rimOf(t, u, v); p = { x: c.x - u * k, y: c.y - v * k }; } const key = t ? t.n : ''; K.set(L.dot, { x: gl.to('x', p.x, key), y: gl.to('y', p.y, key) }); };
before.push(() => L && L.g && pull());
const rewind = (g, t) => { const me = L; aim(null); L.g = null; K.say(t, t.split(' · ')[0] + ' · 연결 안 됨'); K.to(L.dot, { ...home(L.dot), s: 1 }, [1, 260], g && { x: lim(g.vx, -900, 900), y: lim(g.vy, -900, 900) }).then(() => { if (L === me) { L = null; back(); } }); draw(); wake(); };
const join = () => { const { n, to: t, dot } = L, e = link(n, t, 0), me = L; L.g = null; K.set(e.gr, { x: 0 }); heat(e, true); K.say('선이 그어지고 이어진 카드의 테두리가 빛남', '이어짐');
 K.tween(150, p => K.set(e.gr, { x: p * 100 }), K.ease.in).then(() => { const b = K.box(dot), x = b.x + (dot.dataset.side < 0 ? 36 : 12), y = b.cy; dot.__off = true; if (L === me) L = null; t.el.classList.remove('tg'); glow(t, x, y, 1); K.to(dot, { o: 0, s: .4 }, 'fast').then(back); const go = () => K.active ? K.after(150, go) : open(e); K.after(700, go); wake(); }); wake(); };
cards({ lift: () => dots.forEach(d => d.__off || K.to(d, { o: 1, s: 1 }, 'fast')) }); picked.push(n => dots.forEach(d => { d.toggleAttribute('inert', !n); d.style.pointerEvents = n ? '' : 'none'; if (n) { K.set(d, { o: 0, s: .4 }); K.to(d, { o: 1, s: 1 }, 'fast'); } else K.to(d, { o: 0, s: .4 }, 'fast'); }));
K.drag(pl, { from: '.pt', slop: 2, start: g => { L = { n: L ? L.n : sel, dot: g.el, g, to: null }; gl.start(K.get(g.el)); dots.forEach(d => d !== g.el && K.to(d, { o: 0, s: .4 }, 'fast')); K.to(g.el, { s: 1.2 }, 'fast'); K.buzz(); K.say('선이 손가락을 따라옴'); wake(); }, move: () => { pull(); draw(); left = 2; },
 end: g => { pull(); L.to ? join() : rewind(g, L.no ? '이미 이어진 카드 · 선이 되감김' : '빈 곳 · 선이 온 길로 감겨 돌아감'); }, cancel: () => rewind(null, '취소 · 선이 감겨 돌아감') });
K.drag(pl, { skip: '.nd,.pt', tap: () => pick(null) });
/* 관계 시트. 연결을 눌러야 남고, 밖을 누르면 선이 감겨 돌아간다 */
const way3 = d => { ask.d = d;[[ab, 1], [ba, -1], [both, 0]].forEach(([b, k]) => { b.setAttribute('aria-pressed', String(k === d)); b.style.background = `var(--${k === d ? 'on' : 'fill'})`; b.style.color = `var(--${k === d ? 'inv' : 'on'})`; }); turn(ask.e, d); };
const open = e => { const a = e.a.n, b = e.b.n; ask = { e }; title.textContent = `${a}${(a.charCodeAt(a.length - 1) - 0xAC00) % 28 ? '과' : '와'} ${b}의 관계`; ab.textContent = `${a} → ${b}`; ba.textContent = `${b} → ${a}`; inp.value = ''; way3(0); sh.style.visibility = ''; sh.removeAttribute('inert'); K.set(sheet, { y: sheet.offsetHeight }); K.set(dim, { o: 0 }); K.to(sheet, { y: 0 }); K.to(dim, { o: 1 }, 'fast'); K.say('이름과 방향'); };
const close = keep => { if (!ask) return; const { e } = ask; ask = null; sh.setAttribute('inert', ''); inp.blur(); K.to(dim, { o: 0 }, 'fast'); K.to(sheet, { y: sheet.offsetHeight }, [1, 900]).then(() => { if (!ask) sh.style.visibility = 'hidden'; }); heat(e, false);
 if (keep) { const t = inp.value.trim(); e.tx.textContent = t; if (t) { K.set(e.tx, { o: 0, s: .8 }); K.to(e.tx, { o: 1, s: 1 }, 'fast'); } K.say(t ? '이름이 선의 가운데에 앉음' : '이름 없이 연결됨'); } else { K.say('취소 · 선이 감겨 돌아감', '취소 · 연결 안 됨'); turn(e, 0); K.to(e.gr, { x: 0 }, [1, 260]).then(() => { drop(e); draw(); }); wake(); } };
used.forEach(b => K.on(b, 'click', () => { const t = b.textContent; if (inp.value !== t) { inp.value = t; K.say('쓰던 이름이 칸에 들어감'); } }));   /* 다시 눌러도 비지 않는다 */
K.on(ab, 'click', () => way3(1)); K.on(ba, 'click', () => way3(-1)); K.on(both, 'click', () => way3(0)); K.on(ok, 'click', () => close(true)); K.on(dim, 'click', () => close(false));
K.on(inp, 'keydown', e => { if (e.key === 'Enter' && !e.isComposing) close(true); }); K.on(document, 'keydown', e => { if (e.key === 'Escape') close(false); });
draw();
"""
LINK_DEMO = r"""
const r = K.$('.pt[data-side="1"]'), edge = () => { const b = K.box(r); return [b.x + 12, b.cy]; }, c = K.box(K.$('[data-n="라온"]'));
await D.wait(300); D.say('가장자리의 점에서 끌기'); await D.down(edge()); await D.move([392, 470], 420); await D.move([300, 560], 520); await D.wait(200); D.mark('따라옴'); await D.up(); await D.wait(800);
D.say('다른 카드로 끌기'); await D.down(edge()); await D.move([400, 330], 380); await D.move([c.cx - 6, c.b + 14], 420); await D.wait(420); D.mark('붙음'); await D.up(); await D.wait(1500);
await D.tap(K.$$('.sh button').find(b => b.textContent === '옛 친구')); await D.wait(500); D.mark('이름'); await D.tap(K.$$('.sh button').at(-1)); await D.wait(900);
"""
# ── 선 고치기 ────────────────────────────────────────────
def edge_html():
    M = fl.mrow
    m = fl.panel(M(I("pen", 20, "sub"), "이름 변경") + s.SEPR + "".join(M(I(i, 20, "sub"), t, True) for i, t in (("fwd", "무진 → 하늬"), ("back", "하늬 → 무진"), ("swap", "서로"))) + s.SEPR + M(I("x", 20, "danger"), "연결 끊기").replace("font-size: 15px", "font-size: 15px; color: var(--danger)", 1))
    ed = '<div style="position: absolute; left: 0; top: 0"><input aria-label="관계 이름" maxlength="12" style="width: 100%; height: 100%; box-sizing: border-box; border: 2px solid var(--accent); border-radius: 24px; background: var(--bg); color: var(--on); font: inherit; text-align: center; padding: 0 16px; display: block"></div>'
    return s.main(more.gbar() + world(more.PTS, s.EDGES, 12, 64, None).replace("</div></div>", away(ed, "ed") + "</div></div>") + more.ADD()) + away(m, "mn") + away(s.toast("연결 끊김", "되돌리기", "position: absolute; left: 28px; right: 28px; bottom: 96px; "), "ts")
ECSS = css() + ".ed{translate:-50% -50%;z-index:98}.ed input{transition:border-color .15s,background-color .15s}.ed.flat input{border-color:transparent!important;background:var(--side)!important}.mn button>*,.mn [role=separator]{opacity:var(--t,0)}\n"
EDGE = ASK() + GRAPH + r"""
const mn = K.$('.mn'), [bName, bTo, bFrom, bBoth, bCut] = K.$$('button', mn), WAYS = [[bTo, 1], [bFrom, -1], [bBoth, 0]], ed = K.$('.ed'), inp = K.$('input', ed), ts = K.$('.ts'), H = stage.offsetHeight, W = stage.offsetWidth; let cur = null, edit = null, last = null, tm = null;
const mid = e => { const a = at(e.a), b = at(e.b); return { x: PB.x + (a.x + b.x) / 2, y: PB.y + (a.y + b.y) / 2 }; };
/* 누른 자리에서 22 안의 가장 가까운 선. 이름을 눌러도 된다 */
const hit = g => { const f = here(g); let q = 22, r = null; for (const e of E) if (!e.off) { const a = at(e.a), { L, u, v } = way(a, at(e.b)), k = lim((f.x - a.x) * u + (f.y - a.y) * v, 0, L), b = K.box(e.tx), d = g.x > b.x && g.x < b.r && Math.abs(g.y - b.cy) < 24 ? 0 : Math.hypot(a.x + u * k - f.x, a.y + v * k - f.y); if (d < q) { q = d; r = e; } } return r; };
const open = e => { cur = e; pick(null); heat(e, true); e.lb.firstElementChild.setAttribute('data-anchor', ''); K.$('span', bTo).textContent = `${e.a.n} → ${e.b.n}`; K.$('span', bFrom).textContent = `${e.b.n} → ${e.a.n}`; WAYS.forEach(([b, k]) => { b.setAttribute('role', 'menuitemradio'); b.setAttribute('aria-checked', String(k === e.dir)); b.lastElementChild.style.visibility = k === e.dir ? '' : 'hidden'; }); const m = mid(e), h = mn.offsetHeight, x = lim(m.x - 120, 24, W - 264), y = m.y + 24 + h < (ts.__on ? K.box(ts).y - 8 : H - 28) ? m.y + 24 : m.y - 24 - h;   // 선의 가운데 아래, 자리가 없거나 알림이 떠 있으면 위. 이름은 덮지 않는다
 Object.assign(mn.style, { left: x + 'px', top: y + 'px', transformOrigin: `${m.x - x}px ${m.y - y}px` }); mn.__on = true; mn.style.visibility = ''; mn.removeAttribute('inert'); K.set(mn, K.calm ? { s: 1, o: 0 } : { s: .2, o: 1 }); K.to(mn, { s: 1 }, [1, 700]); K.to(mn, { o: 1 }, 'fast'); K.buzz(); K.say('메뉴가 선의 가운데에서 펼쳐짐', '선의 가운데에 메뉴가 나타남'); };
const shut = keep => { const e = cur; if (!e) return; cur = null; e.tx.removeAttribute('data-anchor'); keep ? wake() : heat(e, false); return show(mn, false, { s: K.calm ? 1 : .2 }); };
/* 이름표가 그 자리에서 입력란으로 커졌다가 다시 이름표로 줄어든다 */
const grow = (w0, w1, on) => K.tween(200, p => { const q = on ? p : 1 - p, w = on ? w0 : w1; ed.style.width = w + (200 - w) * q + 'px'; ed.style.height = 24 + 24 * q + 'px'; inp.style.fontSize = 13 + 4 * q + 'px'; inp.style.padding = `0 ${6 + 10 * q}px`; });
after.push(() => { if (edit) { const h = ed.offsetWidth / 2 + 8; K.set(ed, { x: lim((at(edit.a).x + at(edit.b).x) / 2, h, PB.w - h), y: (at(edit.a).y + at(edit.b).y) / 2 }); } const m = K.get(mn); mn.style.setProperty('--t', mn.__on ? lim(Math.min((m.s - .6) / .3, (m.o - .6) / .4), 0, 1) : 0); });   // 입력란은 판 밖으로 나가지 않는다. 메뉴의 글은 면이 거의 펼쳐진 뒤에 보이고, 접힐 때는 먼저 사라진다
const rename = (e, real) => { shut(true); edit = e; inp.value = e.tx.textContent; draw(); ed.classList.add('flat'); ed.style.visibility = ''; ed.removeAttribute('inert'); const w = e.tx.offsetWidth; e.tx.style.visibility = 'hidden'; grow(w, 0, true); ed.offsetWidth; ed.classList.remove('flat'); if (real) { inp.focus({ preventScroll: true }); inp.select(); } K.say('이름표가 그 자리에서 입력란으로 바뀜'); wake(); };
const commit = keep => { const e = edit; if (!e || e.busy) return; e.busy = true; const t = inp.value.trim(), neu = keep && t && t !== e.tx.textContent; if (neu) e.tx.textContent = t; else inp.value = e.tx.textContent; inp.blur(); ed.setAttribute('inert', ''); ed.classList.add('flat'); heat(e, false); K.say(neu ? '새 이름으로 바뀜' : keep ? '이름 그대로' : '취소 · 이름 그대로'); grow(0, e.tx.offsetWidth, false).then(() => { e.busy = false; e.tx.style.visibility = ''; ed.style.visibility = 'hidden'; edit = null; }); wake(); };
const cut = e => { shut(true); last = e; e.off = true; K.after(90, () => { if (!e.off) return; K.to(e.tx, { o: 0, s: .8 }, 'fast'); K.to(e.cut, { x: 100 }, [1, 90]).then(() => e.off && heat(e, false)); K.buzz(); K.say('선이 가운데에서 갈라져 두 카드로 감겨 들어감', '연결 끊김'); wake(); }); tm && tm(); tm = K.after(200, () => { show(ts, true); tm = K.after(8000, () => show(ts, false)); }); };
const undo = () => { const e = last; if (!e || !e.off) return; e.off = false; last = null; tm && tm(); show(ts, false); K.to(e.cut, { x: 0 }, [1, 200]).then(() => { if (!e.off) { K.to(e.tx, { o: 1, s: 1 }, 'fast'); heat(e, false); } }); K.say('두 끝이 다시 만남', '연결 되돌림'); wake(); };
K.set(ts, { o: 0, y: 8 }); cards({ foot: 84, lift: () => { shut(); commit(true); } });
K.drag(pl, { skip: '.nd,.ed', tap: g => { if (edit) return commit(true); if (cur) return shut(); const e = hit(g); e ? open(e) : pick(null); } });
K.on(bName, 'click', e => cur && rename(cur, e.isTrusted)); WAYS.forEach(([b, k]) => K.on(b, 'click', () => { const e = cur; if (!e) return; const was = e.dir; shut(); if (was === k) return; turn(e, k); K.say(!k ? '화살촉 없이 서로' : was ? '화살촉이 반대쪽으로 옮겨 감' : '고른 쪽에 화살촉이 생김'); })); K.on(bCut, 'click', () => { const e = cur; if (!e) return; shut(true); ask(`${e.a.n} · ${e.b.n} 연결 끊기`, `관계 「${e.tx.textContent}」도 함께 삭제 · 두 페이지는 그대로`, '연결 끊기').then(v => v ? cut(e) : heat(e, false)); }); K.on(K.$('button', ts), 'click', undo);
K.on(stage, 'pointerdown', e => { if (!e.target.closest('.pl,.mn')) { shut(); commit(true); } });
K.on(inp, 'keydown', e => { if (e.key === 'Enter' && !e.isComposing) commit(true); }); K.on(document, 'keydown', e => { if (e.key === 'Escape') { shut(); commit(false); } });
"""
EDGE_DEMO = r"""
const lb = (a, b) => K.$(`.lb[data-a="${a}"][data-b="${b}"] span`), M = K.$$('.mn button'), inp = K.$('.ed input'), p = K.box(lb('무진', '하늬'));
await D.wait(300); D.say('선을 누름'); await D.tap([p.cx - 18, p.cy - 20]); await D.wait(700); D.mark('메뉴'); await D.tap(M[0]); await D.wait(450);
for (const t of ['', '선', '선배']) { inp.value = t; await D.wait(130); } await D.wait(300); D.mark('이름'); D.say('빈 곳을 눌러 마침'); await D.tap([400, 640]); await D.wait(600);
const pick = async i => { const q = K.box(lb('무진', '하늬')); await D.tap([q.cx - 18, q.cy - 20]); await D.wait(500); await D.tap(M[i]); await D.wait(700); }; await pick(3); D.mark('서로'); await pick(2); D.mark('반대쪽');
await D.tap(lb('하늬', '미르')); await D.wait(550); await D.tap(M[4]); await D.wait(400); D.mark('확인'); """ + YES + r""" await D.wait(1100); D.mark('끊김'); await D.tap('.ts button'); await D.wait(1000);
"""
# ── 판 옮기기 ────────────────────────────────────────────
OPTS = {"무진": (104, 280, "선장", ""), "하늬": (342, 280, "견습 항해사", ""), "라온": (580, 280, "밀수선 선장", ""), "북항": (222, 470, "장소", "pin"), "미르": (462, 470, "안개 목소리", "")}
def pan_html():
    b = s.bar(s.crumb("관계도"), s.saved() + icon("undo", "되돌리기") + icon("fit", "화면에 맞추기") + icon("word", "리스트로 보기") + icon("more", "더 보기"))
    return s.side("board") + s.omain(b + world(OPTS, s.EDGES, 12, 72) + cls(s.pick("left: 0; top: 0"), "pk") + primary("페이지 추가", "plus", "position: absolute; right: 28px; bottom: 28px"))
PAN = GRAPH + r"""
const bar = K.$('.pk'), MX = K.box(K.$('main')).x, bw = bar.offsetWidth, W = PB.w, H = PB.h, gl = glue(), A = { style: {} }, Z = num(0); let w = { x: 0, y: 0 }, zt = 1, tap = null, off = null, mv = 0, held = false;
/* 보기. 판의 한 점 w를 화면의 한 점 A에 붙들어 둔다. 끌면 A가 손가락, 확대하면 배율만 바뀌어 누른 자리가 움직이지 않는다. Z = 배율의 로그 × 1000 */
const view = () => { const a = K.get(A), z = Math.exp(val(Z) / 1000), x = a.x - w.x * z, y = a.y - w.y * z; mv = z === V.z ? Math.hypot(x - V.x, y - V.y) : 0; Object.assign(V, { x, y, z }); wd.style.transform = `translate(${V.x.toFixed(2)}px,${V.y.toFixed(2)}px) scale(${V.z.toFixed(4)})`; };
const pin = (x, y) => { w = { x: (x - V.x) / V.z, y: (y - V.y) / V.z }; K.set(A, { x, y }); };
const span = () => { const p = all.map(n => [at(n), n.hw]); return { x: [Math.min(...p.map(([q, h]) => q.x - h)), Math.max(...p.map(([q, h]) => q.x + h))], y: [Math.min(...p.map(([q]) => q.y)) - 28, Math.max(...p.map(([q]) => q.y)) + 28] }; };
const ends = z => { const s = span(), f = ([a, b], S) => [S / 2 - b * z, S / 2 - a * z]; return { x: f(s.x, W), y: f(s.y, H) }; };   // 끝: 마지막 카드가 판의 가운데에 올 때까지
const zoom = (x, y, z, c) => { zt = lim(z, .25, 2); pin(x, y); const e = ends(zt), f = (p, k) => p - k * zt; K.to(Z, { x: Math.log(zt) * 1000 }, c); K.to(A, { x: x + lim(f(x, w.x), ...e.x) - f(x, w.x), y: y + lim(f(y, w.y), ...e.y) - f(y, w.y) }, c); wake(); };
const settle = (vx = 0, vy = 0) => { const e = ends(V.z), go = (a, v) => { const now = V[a], out = now < e[a][0] || now > e[a][1], to = lim(now + (out ? 0 : K.toss(v, .992)), ...e[a]); K.to(A, { [a]: w[a] * V.z + to }, out ? 'slow' : [1, 110], { [a]: out ? 0 : v }); return out || to !== now + K.toss(v, .992); }; const p = go('x', vx), q = go('y', vy); wake(); return p || q; };
const pct = () => Math.round(zt * 100) + '%', fit = () => { const s = span(), cx = (s.x[0] + s.x[1]) / 2, cy = (s.y[0] + s.y[1]) / 2; zt = lim(Math.min((W - 64) / (s.x[1] - s.x[0]), (H - 64) / (s.y[1] - s.y[0])), .5, 1); w = { x: cx, y: cy }; K.set(A, { x: V.x + cx * V.z, y: V.y + cy * V.z }); K.to(Z, { x: Math.log(zt) * 1000 }, [1, 240]); K.to(A, { x: W / 2, y: H / 2 }, [1, 240]); K.say('모든 카드가 보이는 크기로'); wake(); };
before.unshift(view); cards();
const dbl = g => { const t = g.fake ? K.t : performance.now(), p = tap; tap = { t, x: g.x, y: g.y }; if (!p || t - p.t > 320 || Math.hypot(g.x - p.x, g.y - p.y) > 24) return false; tap = null; zoom(g.x - PB.x, g.y - PB.y, zt > 1.9 ? 1 : zt * 1.6, [1, 260]); K.buzz(); K.say(`누른 자리를 중심으로 ${pct()}`); return true; };
K.on(pl, 'pointerdown', e => { if (!K.active) { held = mv > .5; const g = pt(e); pin(g.x - PB.x, g.y - PB.y); wake(); } }, true);   // 미끄러지는 판은 손이 닿으면 바로 멈춘다. 멈추려고 댄 손은 누름으로 치지 않는다
K.drag(pl, { skip: '.nd', start: () => { K.say('판이 손가락을 따라옴'); }, move: g => { const x = g.x - PB.x, y = g.y - PB.y, e = ends(V.z), f = (p, k, r) => { const v = p - k * V.z; return p + K.rub(v, ...r, 160) - v; }; K.set(A, { x: f(x, w.x, e.x), y: f(y, w.y, e.y) }); view(); draw(); left = 2; },
 end: g => { K.say(settle(g.vx, g.vy) ? '끝에서는 늘어났다가 돌아옴' : '놓은 속도로 조금 더 미끄러짐', '놓은 자리에 멈춤'); }, cancel: g => { const e = ends(V.z), f = (p, k, r) => lim(p - k * V.z, ...r) + k * V.z; K.to(A, { x: f(g.x0 - PB.x, w.x, e.x), y: f(g.y0 - PB.y, w.y, e.y) }); K.say('취소 · 보던 자리로'); wake(); }, tap: g => { off && off(); off = null; if (held) return settle(); if (!dbl(g)) { settle(); off = K.after(320, () => pick(null)); } } });   // 한 번 누름인지 두 번 누름인지 가려진 뒤에 고름을 푼다
K.on(pl, 'click', e => { if (e.target.closest('.nd') && e.detail) { const p = pt(e); dbl({ ...p, fake: false }); } });
K.on(pl, 'wheel', e => { e.preventDefault(); if (K.active) return; const p = pt(e); zoom(p.x - PB.x, p.y - PB.y, zt * Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0016)), 'base'); K.say(`가리킨 자리를 중심으로 ${pct()}`); }, { passive: false });
/* 고른 카드의 버튼 묶음은 확대와 상관없이 같은 크기로 카드 위에 붙어 다닌다. 위가 좁으면 아래로 */
let on = null, jump = true; const follow = () => { const n = sel || on; if (!n) return; on = n; const p = at(n), x = V.x + p.x * V.z, y = V.y + p.y * V.z, h = 28 * V.z, up = y - h - 20 - 56 > 8, seen = !!sel && x > -n.hw * V.z + 24 && x < W + n.hw * V.z - 24 && y > -h + 24 && y < H + h - 24; const to = up ? y - h - 76 : y + h + 20; if (jump) { gl.start({ y: to }); jump = false; } K.set(bar, { x: PB.x - MX + lim(x - bw / 2, 16, W - bw - 16), y: PB.y + gl.to('y', to, up) }); if (seen !== bar.__on) { bar.__on = seen; bar.toggleAttribute('inert', !seen); if (seen) bar.style.visibility = ''; K.to(bar, { o: seen ? 1 : 0 }, 'fast').then(() => { if (!bar.__on) bar.style.visibility = 'hidden'; }); } };
bar.__on = true; picked.push(n => { if (n) { K.set(bar, { o: 0 }); bar.__on = null; jump = true; } }); after.push(follow); view(); follow(); K.set(bar, { o: 1 });
K.on(K.$('[aria-label="화면에 맞추기"]'), 'click', fit); K.on(K.$('[aria-label="되돌리기"]'), 'click', () => { const h = hist.pop(); if (h) { K.to(h[0].el, { x: h[1].x - h[0].x, y: h[1].y - h[0].y }); K.say('카드가 원래 자리로'); wake(); } });
"""
PAN_DEMO = r"""
const wheel = async (x, y, dy, n) => { for (let i = 0; i < n; i++) { const r = stage.getBoundingClientRect(), z = r.width / stage.offsetWidth, X = r.left + x * z, Y = r.top + y * z; document.elementFromPoint(X, Y).dispatchEvent(new WheelEvent('wheel', { bubbles: true, cancelable: true, deltaY: dy, clientX: X, clientY: Y })); await D.wait(50); } };
await D.wait(300); D.say('빈 곳을 끌기'); await D.down([420, 590]); await D.by(110, 24, 170, K.ease.lin); await D.up(); D.mark('관성'); await D.wait(900);
D.say('끝까지 끌기'); await D.down([840, 590]); await D.move([300, 600], 680); await D.wait(300); D.mark('고무줄'); await D.up(); await D.wait(800);
const m = K.box(K.$('[data-n="미르"]')); D.say('두 번 누르기'); await D.tap([m.r + 28, m.y - 20]); await D.tap(); await D.wait(900); D.mark('확대');
D.say('휠 굴리기'); const u = K.box(K.$('[data-n="라온"]')), wx = u.x + 20, wy = u.b + 40; await D.go([wx, wy], 400); await wheel(wx, wy, -60, 5); await D.wait(500); await wheel(wx, wy, 90, 5); await D.wait(600);
await D.tap('[aria-label="화면에 맞추기"]'); await D.wait(1000);
"""
BOARDS = [("관계도 만지기", [board("Node", "카드 끌기", node_html, NODE, NODE_DEMO, css(), note="카드를 바로 끌기 · 가운데나 끝이 맞으면 붙음"), board("Link", "점에서 끌어 연결", link_html, LINK, LINK_DEMO, LCSS, note="하늬의 가장자리 점을 다른 카드로 끌기"),
  board("Edge", "선 고치기", edge_html, EDGE, EDGE_DEMO, ECSS, note="선이나 이름을 누르기"), board("Pan", "판 옮기기와 확대, 펼친 화면", pan_html, PAN, PAN_DEMO, css(260, 72), "open", note="빈 곳을 끌기 · 두 번 누르기 · 휠")])]
