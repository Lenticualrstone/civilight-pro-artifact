"""스플래시: 홈 화면의 아이콘을 누름 → 빈 바탕 → 아이콘이 그려짐(방향마다 다름) → 빛 한 방울이 떨어져 메인 홈 아래의 일렁임이 됨(모두 같음).
방향마다 다른 것은 ic/<이름>.py의 PLAY와 LIT, DROP뿐이다. 무대 · 창이 열리는 모습 · 빛방울 · 메인 홈은 여기서 똑같이 그린다."""
from anim.kit import *
import anim.light as li, ic
from ic.base import *
CSS = ".an.cv-light{--wall:#D5D9E2;--lab:#1F1F22}.an.cv-dark{--wall:#23262E;--lab:#F4F4F5}" + """
.sx{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;opacity:0}
.sc{position:absolute;left:50%;top:50%;width:314px;height:314px;margin:-157px 0 0 -157px;overflow:visible;pointer-events:none;opacity:0}
.sc [data-p]{transform-box:fill-box;transform-origin:50% 50%}
.win{position:absolute;background:var(--bg);visibility:hidden;overflow:hidden}
.lz{position:absolute;inset:0;background:var(--wall)}.lz .nb{border-radius:30%;background:#7F8696;opacity:.28}
.ti .dk{display:none}.cv-dark .ti .dk{display:block}.cv-dark .ti .lt{display:none}
"""
def launcher(m, size):
    n, k, me = (5, 6, 17) if size == "cover" else (8, 5, 27); g = ""
    for i in range(n * k):
        g += btn(f'<span class="ti" style="display: block"><span class="lt">{tile(m, LIGHT, 64, "squircle", line=False)}</span><span class="dk">{tile(m, DARK, 64, "squircle", line=False)}</span></span><span style="font-size: 13px; line-height: 16px; color: var(--lab)">Civilight</span>', "display: flex; flex-direction: column; align-items: center; gap: 8px; padding: 8px", "Civilight 열기", extra=' class="app"') if i == me else '<span data-free class="nb" aria-hidden="true" style="width: 64px; height: 64px"></span>'
    return f'<div class="lz"><div style="position: absolute; inset: {"32px 16px" if size == "cover" else "48px"}; display: grid; grid-template-columns: repeat({n}, minmax(0, 1fr)); grid-template-rows: repeat({k}, 104px); justify-items: center; align-content: space-between">{g}</div></div><div class="win" data-free aria-hidden="true"></div>'
def scene(m):
    return f'<canvas data-free class="sx" aria-hidden="true"></canvas><svg data-free class="sc" aria-hidden="true" viewBox="0 0 108 108">{inner(m, VAR)}</svg>'
def html(m, size):
    h = (li.c_enter if size == "cover" else li.o_enter)(seat(m)).split('<div class="pg" data-pg="b"')[0].replace('<div class="pg hm" data-pg="a">', '<div class="pg hm" data-pg="a" inert style="visibility: hidden">', 1)
    assert 'data-pg="a" inert' in h
    return launcher(m, size) + h + scene(m)
STAGE = r"""
const H = K.$('[data-pg=a]'), lz = K.$('.lz'), app = K.$('.app'), win = K.$('.win'), sv = K.$('.sc'), sx = K.$('.sx'), W = stage.offsetWidth, T = stage.offsetHeight, sc = K.$('.bd', H), flow = K.flow(sc), U = 314 / 108; K.$$('.bl').forEach(e => { e.style.display = 'none'; });
let tm = 2, going = false; const lamp = { x: 54, y: 54, r: 0, a: 0 }, drop = { on: false, x: 0, y: 0, v: 0 }, sp = { p: 0, on: false, t: 9 };
const px = (x, y) => [W / 2 + (x - 54) * U, T / 2 + (y - 54) * U];
/* S = 방향마다의 PLAY가 쓰는 것. 좌표는 108 캔버스 */
const S = { p: n => K.$(`.sc [data-p="${n}"]`), lamp, sv, U,
 org: (e, o) => { e.style.transformOrigin = o; return e; },
 hide: (...es) => es.forEach(e => { e.style.visibility = 'hidden'; }), show: (...es) => es.forEach(e => { e.style.visibility = 'visible'; }),
 wait: ms => K.wait(ms), tween: (ms, f, e = K.ease.std) => K.tween(ms, f, e),
 /* 획 긋기. 요소 안의 모든 path를 처음부터 끝까지. rev면 끝에서부터 */
 draw: (e, ms, { ease = K.ease.std, rev = false, from = 0, to = 1 } = {}) => { const ps = e.tagName === 'path' ? [e] : [...e.querySelectorAll('path')], L = ps.map(p => p.getTotalLength()); const put = q => ps.forEach((p, i) => { p.style.strokeDasharray = `${L[i]} ${L[i] + 60}`; p.style.strokeDashoffset = (rev ? -1 : 1) * L[i] * (1 - q); }); put(from); S.show(e); return K.tween(ms, p => { put(from + (to - from) * p); if (p >= 1 && to === 1) ps.forEach(q => { q.style.strokeDasharray = q.style.strokeDashoffset = ''; }); }, ease); },
 /* 빛무리. 작은 빛 하나의 둘레만 밝힌다(r ≤ 26) */
 light: (o, ms = 260) => { const a = { ...lamp }; return K.tween(ms, p => { for (const k in o) lamp[k] = a[k] + (o[k] - a[k]) * p; }, K.ease.std); } };
const scenePlay = async (S, K) => {
/*PLAY*/
};
const dotOf = {}, spr = n => dotOf[n] || (dotOf[n] = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); for (let i = 0; i <= 10; i++) g.addColorStop(i / 10, `rgba(${n},${(Math.exp(-((i / 10) ** 2) * 3.6) * (1 - (i / 10) ** 4)).toFixed(3)})`); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return c; })());
const blob = (c, n, x, y, rx, ry, a) => { c.globalAlpha = Math.min(1, a); c.drawImage(spr(n), x - rx, y - ry, rx * 2, ry * 2); };
/* 빛무리 하나. 색 넷을 따로 찍지 않고, 매끈한 색 고리를 비스듬히 읽으며 천천히 돌린다 */
const TAB = {}, tab = dk => TAB[dk] || (TAB[dk] = Tint.ring(['sk', 'vi', 'pk', 'am', 'pk', 'vi'].map(k => HUES[k][dk].split(',').map(v => v / 255)), 96)), orbC = document.createElement('canvas'), ON = 40, orbD = new ImageData(ON, ON); orbC.width = orbC.height = ON;
const orb = (c, x, y, r, a, dk) => { const T = tab(dk), d = orbD.data, cs = Math.cos(tm * .5), sn = Math.sin(tm * .5); for (let j = 0; j < ON; j++) for (let i = 0; i < ON; i++) { const X = (i + .5) / ON * 2 - 1, Y = (j + .5) / ON * 2 - 1, q = X * X + Y * Y, p = (j * ON + i) * 4, z = (((X * cs + Y * sn) * .2 + .12 * Math.sin(Y * 2 - X + tm * .8) + tm * .035 + .06 * q) % 1 + 1) % 1 * 96, n = Math.floor(z) % 96, m = (n + 1) % 96, f = z % 1; for (let k = 0; k < 3; k++) d[p + k] = 255 * (T[n * 3 + k] + (T[m * 3 + k] - T[n * 3 + k]) * f); d[p + 3] = q < 1 ? 255 * Math.exp(-q * 2.4) * (1 - q) ** 1.2 : 0; } orbC.getContext('2d').putImageData(orbD, 0, 0); c.globalAlpha = Math.min(1, a); c.drawImage(orbC, x - r, y - r, r * 2, r * 2); };
const paintS = () => { const c = sx.getContext('2d'); if (sx.width !== W) { sx.width = W; sx.height = T; } c.clearRect(0, 0, W, T); const dk = an.classList.contains('cv-dark') ? 1 : 0;
 if (lamp.a > .01 && lamp.r > 0) { const [x, y] = px(lamp.x, lamp.y); orb(c, x, y, lamp.r * U * 1.3, lamp.a * .95, dk); }
 if (drop.on) { const l = Math.min(1, Math.abs(drop.v) / 1800), w = 10 - 3 * l, h = 10 + 16 * l; blob(c, HUES[DROPHUE][dk], drop.x, drop.y - h * .5, w * 3.2, h * 2.2, .4); blob(c, HUES[DROPHUE][dk], drop.x, drop.y - h * .2, w * 2.2, h * 1.7, .5); c.globalAlpha = 1; c.fillStyle = `rgb(${HUES[DROPHUE][1 - dk]})`; c.beginPath(); c.ellipse(drop.x, drop.y, w * .55, h * .5, 0, 0, 7); c.fill(); } c.globalAlpha = 1; };
/* 빛방울: 살짝 솟았다가 떨어져 본문 바닥에 닿으면 양쪽으로 번진다 */
const fall = (x, y) => new Promise(done => { [drop.x, drop.y] = px(x, y); const X0 = drop.x, X1 = host.x + host.w / 2; drop.v = -170; drop.on = true; const Y0 = drop.y, stop = K.every(dt => { drop.v += 7600 * dt; drop.y += drop.v * dt; const f = Math.max(0, Math.min(1, (drop.y - Y0) / (base - Y0))); drop.x = X0 + (X1 - X0) * f * f; if (drop.y >= base - 6) { stop(); drop.on = false; done(); } }); });
const seat = K.$('.seat', H), word = seat.nextElementSibling, base = host.y + host.h, box0 = K.box(seat);
const kids = () => [K.$('.bar', H), ...(K.$('nav', H) ? K.$('nav', H).children : []), K.$('.fs', H), ...K.$$('.mb', H), K.$('.res', H), ...K.$$('.h2,.tl', sc)].filter(e => e && e.offsetHeight);
const home = () => { H.style.visibility = ''; H.removeAttribute('inert'); lz.style.visibility = 'hidden'; lz.toggleAttribute('inert', true);
 /* 하얀 창이 그대로 줄어들어 본문 종이가 된다. 접은 화면은 크기가 같다 */
 K.tween(K.calm ? 1 : 300, p => { Object.assign(win.style, { left: host.x * p + 'px', top: host.y * p + 'px', width: W + (host.w - W) * p + 'px', height: T + (host.h - T) * p + 'px', borderRadius: 28 + (LR - 28) * p + 'px' }); if (p >= 1) win.style.visibility = 'hidden'; }, K.ease.std); };
/* 아이콘은 가운데서 홈의 이름 옆 자리로 옮겨 앉고, 이름은 그 뒤에서 나온다 */
const sit = () => { const s = 44 * 108 / 72 / 314, b = box0; K.to(sv, { x: b.x + b.w / 2 - W / 2, y: b.y + b.h / 2 - T / 2, s }, 'shift'); K.set(word, { x: -14, o: 0 }); K.after(190, () => K.to(word, { x: 0, o: 1 }, 'slow')); };
const land = () => { sp.on = true; sp.t = 0; K.buzz(); kids().forEach((e, i) => { const d = K.calm ? 0 : Math.min(180, i * 15); K.set(e, { o: 0, y: K.calm ? 0 : 18 }); K.after(d, () => K.to(e, { o: 1, y: 0 }, 'slow')); }); return K.tween(K.calm ? 160 : 460, p => { sp.p = p; }, K.ease.out); };
const open = () => { if (K.calm) { win.style.visibility = 'hidden'; return Promise.resolve(); } const b = K.box(K.$('.ti', app)), g = K.ghost(K.$('.ti', app)); win.style.visibility = 'visible'; app.style.visibility = 'hidden'; const f = K.to(g, { o: 0, s: 1.3 }, 'fast'); return K.tween(K.calm ? 1 : 280, p => { Object.assign(win.style, { left: b.x * (1 - p) + 'px', top: b.y * (1 - p) + 'px', width: b.w + (W - b.w) * p + 'px', height: b.h + (T - b.h) * p + 'px', borderRadius: 20 + 8 * p + 'px', opacity: Math.min(1, p * 5) }); }, K.ease.std).then(() => { win.style.opacity = 1; lz.style.visibility = 'hidden'; return f; }).then(() => { g.remove(); }); };
K.done = null; K.go = () => { if (going) return K.done; going = true; K.buzz(); return K.done = (async () => { const f = open(); await K.wait(K.calm ? 1 : 250);
 if (K.calm) { K.say('장면 없이 바로 메인 홈'); home(); await land(); return; }
 K.say('빈 바탕에서 아이콘이 그려짐'); seat.style.visibility = 'hidden'; const t0 = K.t, pr = scenePlay(S, K); sv.style.opacity = sx.style.opacity = 1; await pr; K.scene = Math.round(K.t - t0); K.say('아이콘은 이름 옆으로, 빛 한 방울은 아래로');
 kids().forEach(e => K.set(e, { o: 0 })); K.set(word, { o: 0 }); home(); S.light({ a: 0, r: 6 }, 200); const D0 = DROPXY, dr = fall(D0[0], D0[1]); K.after(120, sit); await dr; await land();
 K.total = Math.round(K.t - t0 + 250); await K.wait(260); seat.style.visibility = ''; sv.style.visibility = sx.style.visibility = 'hidden'; sv.style.opacity = sx.style.opacity = 0; K.say('메인 홈'); })(); };
K.on(app, 'click', () => K.go());
K.every(dt => { if (!K.calm) tm += dt; sp.t += dt; flow.step(dt); paintS();K.wipe(); if (sp.on) { const p = sp.p, j = K.calm ? 0 : Math.exp(-sp.t * 4.2), g = Math.min(1, flow.down + flow.up);
 K.light({ open: K.calm ? 1 : .2 + 1.05 * p, lv: .12 * g, ba: 1.1 * j, bw: .16 + .2 * p, a: K.calm ? p : Math.min(1, .5 + p) }); if (p >= 1) K.aurora(flow, .9); } K.shine(tm); });
"""
DEMO = "D.say('홈 화면에서 앱을 누름'); await D.wait(400); await D.tap('.app'); await D.hide(); await K.done; D.mark('scene ' + K.scene + ' total ' + K.total); await D.wait(1500);"
def play(m, size="cover"):
    p, t, f, q, z = li.lit(m.KEY.capitalize() + ("Open" if size == "open" else ""), f"{m.NAME} · 스플래시" + (", 펼친 화면" if size == "open" else ""), lambda: html(m, size), STAGE.replace("/*PLAY*/", m.PLAY).replace("DROPXY", json.dumps(list(m.DROP))).replace("DROPHUE", json.dumps(m.HUE)), DEMO, (li.LCSS if size == "cover" else li.OCSS) + CSS, size, "시연을 누르거나 아이콘을 누르기")
    return (p.replace("glow/", "splash/"), t, f, q, z)
BOARDS = [(m.NAME, [play(m), play(m, "open")]) for m in ic.all() if hasattr(m, "PLAY")]
