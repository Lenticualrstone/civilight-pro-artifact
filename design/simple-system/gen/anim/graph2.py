"""관계도 보기: 자동 정렬 · 이어진 카드만 보기 · 사이드 보기 · 리스트로 보기. 카드는 원래 시안의 nodes()로 그리고, 선은 카드를 따라 장면마다 다시 잇는다."""
from anim.kit import *
import more as m, extra as x
# ── 함께 쓰는 틀 ─────────────────────────────────────────
def graph(w, h, pts, edges):
    """카드와 관계 이름을 크기 0인 점(.nd · .lb)에 매단다. K는 점만 옮기므로 카드의 가운데 맞춤이 그대로다."""
    ns = iter(pts)
    def f(k): n = next(ns); return f'<span class="nd" data-n="{n}" style="display: block; position: absolute; left: {k[2]}px; top: {k[3]}px; width: 0; height: 0"><button type="button" class="cd"' + (f' data-hue="{HUE[n]}"' if n in HUE else "") + f' style="{k[1]}position: absolute; width: max-content; transform: translate(-50%, -50%);'
    c = re.sub(r'<button type="button" style="([^"]*?)position: absolute; left: (\d+)px; top: (\d+)px; transform: translate\(-50%, -50%\);', f, s.nodes(w, h, pts, edges, None)).replace("</button>", "</button></span>")
    c = c[c.index('<span class="nd"'):]
    g = "".join(f'<g data-a="{a}" data-b="{b}" data-one="{int(t not in s.TWOWAY)}"><path/></g>' for a, b, t in edges)
    lb = "".join(f'<span class="lb" style="display: block; position: absolute; left: {(pts[a][0] + pts[b][0]) / 2}px; top: {(pts[a][1] + pts[b][1]) / 2}px; width: 0; height: 0"><span style="position: absolute; transform: translate(-50%, -50%); width: max-content; padding: 2px 8px; font-size: 13px; line-height: 20px">{t}</span></span>' for a, b, t in edges)
    return f'<svg class="eg" aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position: absolute; left: 0; top: 0; color: var(--edge)" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{g}</svg>{lb}{c}'
def cl(x, n, a=""): return re.sub(r" style=", f' class="{n}"{a} style=', x, count=1)
PLATE = cl(m.PLATE, "pl")
GCSS = """.eg,.lb{pointer-events:none}.cd.up{box-shadow:0 4px 24px #0000002e}
.cd::after{content:"";position:absolute;inset:-1px;border:2px solid var(--accent);border-radius:28px;opacity:0;pointer-events:none}.cd.pk::after{opacity:1}
"""
G = r"""
const N = {}, watch = [], jobs = [], FAR = [.92, 190] /* 화면을 가로지르는 이동: 약 0.4초 */, sm = (a, b, v) => { v = Math.max(0, Math.min(1, (v - a) / (b - a))); return v * v * (3 - 2 * v); }, mix = (a, b, v) => a + (b - a) * v;
K.$$('.nd').forEach(e => { const b = e.firstElementChild; N[e.dataset.n] = { n: e.dataset.n, e, b, x: parseFloat(e.style.left), y: parseFloat(e.style.top), face: b.children[0], name: b.children[1].children[0] }; watch.push(e); });
const all = Object.values(N), E = K.$$('.eg g').map((g, i) => { const t = K.$$('.lb')[i]; return { g, p: g.firstElementChild, t, tx: t.firstElementChild, a: N[g.dataset.a], b: N[g.dataset.b], one: g.dataset.one === '1', x: parseFloat(t.style.left), y: parseFloat(t.style.top) }; });
const size = () => { all.forEach(n => { n.w = n.b.offsetWidth / 2; }); E.forEach(e => { e.w = e.tx.offsetWidth / 2; }); };
/* 움직이는 것이 있는 동안만 장면마다 다시 그린다. 스프링보다 늦게 돌아야 선이 카드에 한 장면도 뒤처지지 않는다 */
let loop = null, rest = 0;
const wake = () => { loop && loop(); rest = 0; loop = K.every(() => { jobs.forEach(f => f()); rest = !K.active && watch.every(e => Object.values(K.vel(e)).every(v => !v)) ? rest + 1 : 0; if (rest > 8) { loop(); loop = null; } }); };
/* 0에서 1로 가는 진행. 도중에 방향을 바꾸면 온 길로 돌아간다. 동작 줄이기에서는 투명도의 빠른 전환만 남는다 */
const prog = () => { const e = document.createElement('i'); watch.push(e); K.set(e, { x: 0, o: 0 }); return { to: (n, c = FAR) => { K.to(e, { x: n * 1000, o: n }, c); wake(); }, set: n => K.set(e, { x: n * 1000, o: n }), get v() { const g = K.get(e); return K.calm ? g.o : g.x / 1000; } }; };
/* 둥근 네모(반 폭 w, 반 높이이자 둥글기 h)의 가운데에서 (u, v) 쪽으로 테두리까지의 거리 */
const edge = (w, h, u, v) => { u = Math.abs(u); v = Math.abs(v); const t = Math.min(u ? w / u : 1e9, v ? h / v : 1e9), c = w - h; if (u * t <= c) return t; const k = u * c; return k + Math.sqrt(Math.max(0, k * k - c * c + h * h)); };
/* 선 하나: 카드 가장자리에서 가장자리까지, 이름 자리는 비운다. A · B = [가운데 x, y, 반 폭, 반 높이] */
const wire = (e, A, B) => { const dx = B[0] - A[0], dy = B[1] - A[1], L = Math.hypot(dx, dy) || 1, u = dx / L, v = dy / L, a = edge(A[2], A[3], u, v), z = L - edge(B[2], B[3], u, v) - (e.one ? 4 : 0), k = edge(e.w, 12, u, v), P = (d, n = 0) => `${(A[0] + u * d - v * n).toFixed(1)} ${(A[1] + v * d + u * n).toFixed(1)}`;
 e.p.setAttribute('d', (a < L / 2 - k ? `M${P(a)}L${P(L / 2 - k)}` : '') + (L / 2 + k < z ? `M${P(L / 2 + k)}L${P(z)}` : '') + (e.one && z > a ? `M${P(z - 9, -5)}L${P(z)}L${P(z - 9, 5)}` : '')); };
const at = n => { const v = K.get(n.e); return [n.x + v.x, n.y + v.y, n.w, 28]; };
const draw = () => E.forEach(e => { const A = at(e.a), B = at(e.b); wire(e, A, B); K.set(e.t, { x: (A[0] + B[0]) / 2 - e.x, y: (A[1] + B[1]) / 2 - e.y }); });
const show = (e, on) => { e.toggleAttribute('inert', !on); }, see = (e, on) => { e.style.visibility = on ? 'visible' : 'hidden'; };
size(); draw(); document.fonts.ready.then(() => { if (all[0].e.isConnected) { size(); draw(); } });
"""
# ── 자동 정렬 ────────────────────────────────────────────
MESS = {"무진": (204, 318, "선장", ""), "하늬": (103, 556, "견습 항해사", ""), "라온": (139, 180, "밀수선 선장", ""), "북항": (398, 588, "장소", "pin"), "미르": (377, 222, "안개 목소리", "")}   # 쉴 때도 가는 길에도 카드끼리 겹치지 않는 자리
TIDY_ = {"무진": (112, 210), "라온": (363, 210), "하늬": (238, 350), "북항": (112, 490), "미르": (363, 490)}   # more.g_sorted의 자리
def tidy_html():
    mn = x.menu([("board", "자동 정렬", "sub", 0), ("search", "페이지 검색", "sub", 0), ("plus", "페이지 추가", "sub", 0)], "").replace("position: absolute; ", "").replace("box-shadow: 0 4px 24px #0000002e", "")
    ts = cl(s.toast('<i>자동 정렬됨</i><i>자동 정렬 되돌림</i>', "되돌리기", "position: absolute; left: 24px; right: 24px; bottom: 24px; visibility: hidden; "), "ts", ' role="status" inert')
    return s.main(m.gbar(True) + PLATE + graph(475, 751, MESS, s.EDGES) + cl(m.ADD(), "add") + ts) + f'<div class="mn" inert style="position: absolute; right: 12px; top: 64px; width: 240px; visibility: hidden">{mn}</div>'
TIDYCSS = GCSS + """.pl{background:transparent!important}.frame::before{content:"";position:absolute;left:12px;right:12px;top:64px;bottom:12px;border-radius:28px;background:var(--side)}
.mn{filter:drop-shadow(0 4px 12px #0000002e)}.cd{touch-action:none}
.ts>span{display:grid}.ts i{grid-area:1/1;font-style:normal}.ts i+i{opacity:0}
"""
TIDY = G + "const SORTED = " + json.dumps(TIDY_, ensure_ascii=False) + r""";
const mn = K.$('.mn'), sheet = mn.firstElementChild, dots = K.$('[data-anchor]'), ts = K.$('.ts'), add = K.$('.add'), pm = prog(), pt = prog(), pu = prog(), [said, undid] = K.$$('i', ts), undoB = K.$('button', ts), SLOW = [.9, 150]; let open = false, back = null, off = null;
all.forEach(n => { n.to = [n.x, n.y]; });
jobs.push(draw,
 () => { const v = pm.v, k = K.calm ? 0 : 1 - v; see(mn, v > .002); mn.style.opacity = K.calm ? v : Math.min(1, v * 4); mn.style.transform = `translate(${4 * k}px,${-56 * k}px)`; sheet.style.clipPath = `inset(0 0 ${(sheet.offsetHeight - 48) * k}px ${192 * k}px round 24px)`; [...sheet.children].forEach(e => { e.style.opacity = K.calm ? 1 : sm(.18, .6, v); }); },   /* 면만 비어 보이는 순간이 없게 글이 일찍 따라온다 */
 () => { const v = pt.v; see(ts, v > .002); ts.style.opacity = sm(0, .7, v); ts.style.transform = K.calm ? '' : `translateY(${24 * (1 - v)}px)`; add.style.opacity = 1 - sm(0, .5, v); const u = pu.v; said.style.opacity = undoB.style.opacity = 1 - sm(0, .5, u); undid.style.opacity = sm(.5, 1, u); });
const menu = on => { if (open === on) return; open = on; show(mn, on); pm.to(on ? 1 : 0, on ? 'base' : 'fast'); };
const tell = (undone, ms) => { pt.v < .1 ? pu.set(undone ? 1 : 0) : pu.to(undone ? 1 : 0, 'base'); show(ts, !undone); show(add, false); pt.to(1, 'base'); off && off(); off = K.after(ms, () => { show(ts, false); show(add, true); pt.to(0, 'base'); }); };
const place = P => { all.forEach(n => { n.to = P[n.n]; K.to(n.e, { x: n.to[0] - n.x, y: n.to[1] - n.y, s: 1 }, SLOW); }); wake(); };
K.on(dots, 'click', () => menu(!open));
K.on(stage, 'click', e => { if (open && !e.target.closest('.mn,[data-anchor]')) menu(false); });
K.on(document, 'keydown', e => { if (e.key === 'Escape') menu(false); });
const [sortB, ...others] = K.$$('button', sheet); others.forEach(b => K.on(b, 'click', () => menu(false)));
K.on(sortB, 'click', () => { menu(false); K.buzz(); if (all.some(n => n.to + '' !== SORTED[n.n] + '')) back = Object.fromEntries(all.map(n => [n.n, n.to])); K.after(60, () => place(SORTED)); tell(false, 6000); K.say('모두 함께 제자리로 · 선이 카드를 따라감', '제자리로 바로 바뀜'); });
K.on(undoB, 'click', () => { if (!back) return; K.buzz(); K.after(61, () => place(back)); tell(true, 1400); K.say('온 길로 되돌아감', '앞의 자리로 바로 바뀜'); });
/* 직접 흩뜨리기: 카드는 손가락을 1:1로 따르고, 놓으면 그 자리의 테두리가 빛난다 */
let h = null, o = null; const X = [76, 399], Y = [104, 699];
K.drag(stage, { from: '.cd', start: g => { h = N[g.el.parentElement.dataset.n]; o = K.get(h.e); h.e.style.zIndex = 4; h.b.classList.add('up'); K.buzz(); K.to(h.e, { s: 1.03 }, 'fast'); wake(); K.say('카드를 옮기는 중'); },
 move: g => K.set(h.e, { x: K.rub(h.x + o.x + g.dx, ...X, 60) - h.x, y: K.rub(h.y + o.y + g.dy, ...Y, 60) - h.y }),
 end: g => { const n = h, v = K.get(n.e), c = (a, [p, q]) => Math.max(p, Math.min(q, a)), pw = K.power(g); n.to = [c(n.x + v.x + g.vx * .05, X), c(n.y + v.y + g.vy * .05, Y)]; n.b.classList.remove('up'); K.buzz(); K.to(n.e, { x: n.to[0] - n.x, y: n.to[1] - n.y }, 'drop', { x: g.vx, y: g.vy }).then(() => { n.e.style.zIndex = ''; }); K.land(n.e, pw); K.ring(n.b, { p: pw, x: g.x, y: g.y, pad: [0, 0], r: 28 }); wake(); K.say('놓은 자리의 테두리가 빛남'); },
 cancel: () => { const n = h; n.b.classList.remove('up'); K.to(n.e, { x: n.to[0] - n.x, y: n.to[1] - n.y, s: 1 }, 'base').then(() => { n.e.style.zIndex = ''; }); wake(); K.say('취소 · 원래 자리로'); } });
"""
TIDY_DEMO = r"""
const more = '[data-anchor]', item = '.mn button', undo = '.ts button';
await D.wait(300); D.say('카드를 직접 옮겨도 됨'); await D.drag('[data-n=무진] .cd', [296, 452], 420); await D.wait(800);
await D.tap(more); await D.wait(350); await D.tap(item); D.mark('정렬'); await D.go(undo, 170); await D.down(); await D.up(); D.mark('도중에 되돌림'); await D.wait(1300);
await D.tap(more); await D.wait(300); await D.tap(item); await D.wait(1500); D.mark('정렬됨');
await D.tap(undo); await D.wait(1900);
"""
# ── 이어진 카드만 ────────────────────────────────────────
WIDE = {"등불조합": (132, 124, "세력", "shield"), "밀수선단": (343, 124, "세력", "shield"), "무진": (108, 262, "선장", ""), "라온": (367, 262, "밀수선 선장", ""), "하늬": (238, 392, "견습 항해사", ""), "북항": (108, 536, "장소", "pin"), "미르": (367, 536, "안개 목소리", "")}
MOREE = s.EDGES + [("무진", "등불조합", "소속"), ("라온", "밀수선단", "소속")]
def bar_(st): return cl(s.pick(st + "visibility: hidden; "), "tb", " inert")
def focus_html(): return s.main(m.gbar() + PLATE + graph(475, 751, WIDE, MOREE) + bar_("left: 28px; bottom: 28px; ") + m.ADD())
FOCUS = G + r"""
const tb = K.$('.tb'); let on = null; K.set(tb, { y: 12, o: 0 });
const pick = n => { if (n === on) n = null; on = n; const mine = E.filter(e => e.a === n || e.b === n), near = new Set(mine.flatMap(e => [e.a, e.b])), dim = (e, ok) => K.to(e, { o: !n || ok ? 1 : .24 }, 'base');
 all.forEach(c => { dim(c.e, near.has(c)); c.b.classList.toggle('pk', c === n); c.b.setAttribute('aria-pressed', String(c === n)); }); E.forEach(e => { dim(e.g, mine.includes(e)); dim(e.t, mine.includes(e)); });
 show(tb, !!n); if (n) see(tb, true); K.to(tb, { y: n ? 0 : 12, o: n ? 1 : 0 }, 'base').then(() => { if (!on) see(tb, false); }); if (n) K.buzz();
 K.say(n ? `${n.n} · 이어진 카드 ${near.size - 1}장만 또렷함` : '모두 다시 또렷함 · 자리는 그대로'); };
all.forEach(n => K.on(n.b, 'click', () => pick(n)));
K.on(stage, 'click', e => { if (on && !e.target.closest('button, a')) pick(null); });
K.on(document, 'keydown', e => { if (e.key === 'Escape' && on) pick(null); });
"""
FOCUS_DEMO = r"""
const c = n => `[data-n=${n}] .cd`;
await D.wait(500); await D.tap(c('무진')); await D.wait(1100); D.mark('무진');
await D.tap(c('라온')); await D.wait(1100); D.mark('라온'); await D.tap(c('미르')); await D.go(c('하늬'), 160); await D.down(); await D.up(); D.mark('도중에 옮김'); await D.wait(1100);
await D.tap([238, 640]); await D.wait(900);
"""
# ── 사이드 보기 ──────────────────────────────────────────
PEEK = {"무진": (112, 280, "선장", ""), "하늬": (338, 280, "견습 항해사", ""), "라온": (564, 280, "밀수선 선장", ""), "북항": (222, 470, "장소", "pin"), "미르": (462, 470, "안개 목소리", "")}
def relof(n):
    """그 카드에서 본 관계. 방향은 선에서 읽는다(온 관계 →, 간 관계 ←, 서로면 화살표 없음)."""
    return [(b if a == n else a, t, "" if t in s.TWOWAY else "out" if a == n else "in") for a, b, t in s.EDGES if n in (a, b) and (n != "하늬" or {a, b} & {"무진", "라온"})]
def leaf(n):
    """옆 칸의 페이지. 내용은 접은 화면의 인물 페이지(motion.PP)와 같다."""
    one = {p[0]: p for p in mo.PP}.get(n); lead = cl(face(n, 48), "tf") if one else f'<span class="tf" aria-hidden="true" style="width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none">{I("pin", 28, "sub")}</span>'
    top = row(lead + col(h1(n, 22).replace("<h1", '<h1 class="tn"') + sub("인물" if one else "장소"), 0), 16)
    gone = '<span style="color: var(--sub)">비어 있음</span>'; body = (box("".join(s.prop(a, b) for a, b in (("역할", one[1]), ("소속", gone if one[2] == "소속 없음" else lk(one[2])), ("고향", one[3]))), "display: flex; flex-direction: column") + para(one[4], "font-size: 15px; line-height: 24px")) if one else ""
    return f'<div class="pn" data-p="{n}" style="position: absolute; inset: 0; display: flex; flex-direction: column; visibility: hidden">' + s.body(top + body + col(h2("관계") + "".join(s.rel(a, t, w, split=False, me=n) for a, t, w in relof(n))) + col(h2("백링크") + (s.seen() if one else item(I("pen", 20, "sub"), "3장 · 북항의 밤"))), 16, 16, go="down") + "</div>"
def peek_html():
    a = '<aside aria-label="사이드 보기" inert style="position: absolute; left: 8px; top: 8px; bottom: 8px; width: 240px; display: flex; flex-direction: column; visibility: hidden">' + s.bar(icon("full", "전체 페이지"), icon("x", "닫기"), "padding: 8px;") + '<div style="flex: 1 1 0; position: relative">' + "".join(map(leaf, PEEK)) + "</div></aside>"
    pan = f'<div style="position: absolute; left: 12px; right: 12px; top: 72px; bottom: 12px; border-radius: 28px; background: var(--side); overflow: hidden"><div class="pan" style="position: absolute; left: -12px; top: -72px; width: 652px; height: 692px">{graph(652, 692, PEEK, s.EDGES)}{bar_("left: 0; top: 0; ")}</div></div>'
    return s.side("board") + a + s.omain(s.bar(s.crumb("관계도"), s.saved() + icon("undo", "되돌리기") + icon("fit", "화면에 맞추기") + icon("word", "리스트로 보기") + icon("more", "더 보기")) + pan + primary("페이지 추가", "plus", "position: absolute; right: 28px; bottom: 28px"))
PEEKJS = G + r"""
const nav = K.$('nav'), aside = K.$('aside'), pan = K.$('.pan'), tb = K.$('.tb'), all0 = prog(), W = 684; let on = null, tp = null; watch.push(pan, tb);
const leaf = all.map(n => { const p = K.$(`[data-p=${n.n}]`), top = K.$('.tf', p).parentElement; return { n, p, top, f: K.$('.tf', p), t: K.$('.tn', p), late: [top.children[1].children[1], ...[...top.parentElement.children].slice(1)], q: prog(), g: null }; });
/* 카드의 사본이 얼굴 · 이름 · 카드 면으로 나뉘어 제목까지 간다. 원본은 사본이 비켜난 뒤에 40%로 드러난다 */
const lift = l => { const f = K.box(l.f), t = K.box(l.t), c = K.box(l.n.b), sk = K.ghost(l.n.b); sk.classList.remove('pk'); sk.children[0].style.visibility = sk.children[1].children[0].style.visibility = 'hidden'; [...sk.children].forEach(e => { e.style.opacity = 1; }); l.g = { sk, c, a: K.ghost(l.f), b: K.ghost(l.t), f, t, k: l.n.face.tagName === 'svg' ? 20 / 28 : 32 / 48 }; l.g.b.style.transformOrigin = '0 50%'; l.g.b.style.whiteSpace = 'nowrap'; [l.g.a, l.g.b].forEach(e => { e.style.visibility = 'visible'; e.style.opacity = 1; }); };
const drop = l => { if (l.g) { l.g.sk.remove(); l.g.a.remove(); l.g.b.remove(); l.g = null; } };
const fly = l => { const v = l.q.v, k = 1 - v, go = !K.calm && v > .002 && v < .998, late = sm(K.calm ? .5 : .93, 1, v); see(l.p, v > .002); if (go && !l.g) lift(l); if (!go) drop(l);
 l.top.style.visibility = l.p.style.visibility; [l.f, l.t].forEach(e => { e.style.visibility = go || v <= .002 ? 'hidden' : 'visible'; e.style.opacity = K.calm ? late : 1; }); l.late.forEach((e, i) => { e.style.opacity = K.calm || i ? late : sm(.98, 1, v); }); l.n.b.style.opacity = go ? sm(.08, .35, v) : 1; /* 떠나거나 돌아오는 동안 같은 카드가 두 겹으로 보이지 않게 */ const dim = go ? 1 - .6 * (1 - sm(.8, 1, v)) : 1; [...l.n.b.children].forEach(e => { e.style.opacity = dim; });
 if (!l.g) return; const { sk, c, a, b, f, t, k: s0 } = l.g, F = K.box(l.n.face), T = K.box(l.n.name), C = K.box(l.n.b);
 K.set(a, { x: (F.cx - f.cx) * k, y: (F.cy - f.cy) * k, s: mix(s0, 1, v) }); K.set(b, { x: (T.x - t.x) * k, y: (T.cy - t.cy) * k, s: mix(15 / 22, 1, v) }); K.set(sk, { x: mix(C.x, f.x - 8, v) - c.x, y: mix(C.cy, f.cy, v) - c.cy, o: 1 - sm(.7, .95, v) }); sk.style.width = mix(c.w, Math.max(c.w, t.r - f.x + 24), v) + 'px'; sk.children[1].children[1].style.opacity = 1 - sm(.1, .4, v); sk.style.boxShadow = `0 4px 24px rgba(0,0,0,${(.18 * sm(0, .15, v)).toFixed(3)})`; };
jobs.push(() => { const v = all0.v; [...nav.children].forEach(e => { e.style.opacity = 1 - sm(0, K.calm ? .5 : .35, v); e.style.visibility = v < .998 ? '' : 'hidden'; }); see(aside, v > .002); aside.firstElementChild.style.opacity = sm(.5, 1, v); leaf.forEach(fly);
 const a = Math.max(...leaf.map(l => sm(.8, 1, l.q.v))); if (tp && !a) { K.set(tb, tp); tp = null; } see(tb, a > .002); tb.style.opacity = a; });   /* 막대는 카드 사이를 가로지르지 않는다. 앞 카드에서 꺼지고 새 카드에서 켜진다 */
const open = n => { if (n === on) return; const was = on; on = n; K.buzz(); leaf.forEach(l => { l.n.b.classList.toggle('pk', l.n === n); l.n.b.setAttribute('aria-pressed', String(l.n === n)); l.p.toggleAttribute('inert', l.n !== n); l.q.to(l.n === n ? 1 : 0); });
 show(nav, !n); show(aside, !!n); show(tb, !!n); all0.to(n ? 1 : 0);
 const d = n ? W / 2 - n.x : 0; K.to(pan, { x: Math.abs(d) < 100 ? 0 : Math.sign(d) * 32 }, FAR);
 if (n) { const w = tb.offsetWidth, p = { x: Math.max(28, Math.min(W - 28 - w, n.x - w / 2)), y: n.y > 382 ? n.y + 48 : n.y - 104 }; tp = p; } wake();
 K.say(!n ? '얼굴과 이름이 카드로 돌아감' : was ? '앞의 것은 카드로, 새 것은 제목으로' : '카드의 얼굴과 이름이 옆 칸의 제목으로', n ? `${n.n} · 사이드 보기` : '사이드바로 돌아옴'); };
all.forEach(n => K.on(n.b, 'click', () => open(n))); K.on(K.$('[aria-label="닫기"]', aside), 'click', () => open(null)); K.on(document, 'keydown', e => { if (e.key === 'Escape') open(null); });
"""
PEEK_DEMO = r"""
const c = n => `[data-n=${n}] .cd`, x = 'aside [aria-label="닫기"]';
await D.wait(400); await D.tap(c('라온')); D.mark('열림'); await D.wait(1500); await D.tap(c('하늬')); D.mark('다른 카드로'); await D.wait(1500);
await D.tap(x); D.mark('닫힘'); await D.wait(1200); D.say('가던 도중에 닫기'); await D.tap(c('무진')); await D.go(x, 90); await D.down(); await D.up(); D.mark('도중에 닫음'); await D.wait(1100);
"""
# ── 리스트로 보기 ────────────────────────────────────────
def list_html():
    av = lambda n: f'<span class="av" style="display: flex; position: relative">{face(n, 32)}</span>' if n in WHO else '<span class="av" style="width: 32px; height: 32px; display: flex; align-items: center; justify-content: center; flex: none; position: relative"><span class="cb" style="position: absolute; inset: 0; border-radius: 16px; background: var(--fill)"></span><span style="position: relative">' + I("pin", 20, "sub") + "</span></span>"
    nm = lambda n: f'<span class="nm" style="display: inline-block">{n}</span>'
    r = lambda a, b, t: item(row(av(a) + f'<span class="ar">{I("swap" if t in s.TWOWAY else "fwd", 16, "sub")}</span>' + av(b), 4), f'{nm(a)}<span class="ar"> · </span>{nm(b)}', t, h=64).replace("overflow: hidden; text-overflow: ellipsis; ", "")
    ls = f'<div class="ls" inert style="position: absolute; left: 0; right: 0; top: 64px; bottom: 0; visibility: hidden; padding: 12px 24px; box-sizing: border-box; display: flex; flex-direction: column">' + "".join(r(*e) for e in s.EDGES) + "</div>"
    two = lambda n: f'<span class="ti" style="position: absolute; left: 13px; top: 13px">{I(n, 22)}</span>'
    tg = btn(two("word") + two("board"), "width: 48px; height: 48px; border-radius: 24px; position: relative; flex: none", "리스트로 보기", extra=' class="tg"')
    top = s.cbar("관계도", s.undo() + tg + icon("more", "더 보기"), menu=True)
    return s.main(top + PLATE + graph(475, 751, m.PTS, s.EDGES) + cl(m.ADD(), "add") + ls)
LISTCSS = GCSS + ".it::before{opacity:var(--ln,1)}.ti+.ti{opacity:0}\n"
LIST = G + r"""
const ls = K.$('.ls'), tg = K.$('.tg'), [i0, i1] = K.$$('.ti', tg), aux = [K.$('.pl'), K.$('.add')]; let to = 0, late = [];
const rows = K.$$('.it', ls).map((r, i) => { const [a, b] = K.$$('.av', r), [c, d] = K.$$('.nm', r), ds = r.children[1].children[1]; return { r, e: E[i], a, b, c, d, ds, ar: K.$$('.ar', r), cb: K.$('.cb', r), q: prog(), fly: null }; });
all.forEach(n => { n.rows = rows.filter(w => w.e.a === n || w.e.b === n); });
/* 선 하나가 한 줄: 바깥쪽 카드는 얼굴과 이름이, 가운데 하늬는 얼굴이 네 줄로 나뉘어 간다. 나머지 글은 얼굴이 앉은 뒤에 나타난다. 판과 줄의 자리 차이를 한 번 잰다 */
const measure = () => rows.forEach(w => { const go = (t, s, mid) => { const T = K.box(t), S = K.box(s); return { t, x: mid ? S.cx - T.cx : S.x - T.x, y: S.cy - T.cy }; }; const { a, b } = w.e, A = K.box(w.a), B = K.box(w.b); w.fly = [go(w.a, a.face, 1), go(w.b, b.face, 1), a.rows[1] ? go(w.d, b.name) : go(w.c, a.name)]; w.A = [A.cx, A.cy]; w.B = [B.cx, B.cy]; });
jobs.push(() => { if (!rows[0].fly) return; const c = K.calm, V = rows[0].q.v; see(ls, rows.some(w => w.q.v > .002));
 rows.forEach(w => { const v = w.q.v, k = c ? 0 : 1 - v, on = v > .002, end = sm(c ? .5 : .95, 1, v) /* 동작 줄이기에서는 하나가 꺼진 뒤에 다른 하나가 켜진다 */, { a, b } = w.e; see(w.r, on); const [, , nm] = w.fly, fc = w.fly[a.rows[1] ? 1 : 0], j = c ? 0 : 1 - sm(.3, 1, v); w.fly.forEach(f => { K.set(f.t, f === nm ? { x: fc.x * k + (f.x - fc.x) * j, y: fc.y * k + (f.y - fc.y) * j } : { x: f.x * k, y: f.y * k }); f.t.style.opacity = c ? end : 1; }); [...w.ar, w.ds, a.rows[1] ? w.c : w.d].forEach(e => { e.style.opacity = end; }); if (w.cb) w.cb.style.opacity = end; w.r.style.setProperty('--ln', end);
  const z = c ? 0 : v, end2 = (n, T) => [mix(n.x, T[0], z), mix(n.y, T[1], z), mix(n.w, 16, z), mix(28, 16, z)]; const P = end2(a, w.A), Q = end2(b, w.B); wire(w.e, P, Q); K.set(w.e.t, { x: (P[0] + Q[0]) / 2 - w.e.x, y: (P[1] + Q[1]) / 2 - w.e.y }); w.e.g.style.opacity = 1 - sm(0, c ? .5 : .35, v); w.e.tx.style.opacity = 1 - sm(0, c ? .5 : .25, v); });
 all.forEach(n => { const v = Math.max(...n.rows.map(w => w.q.v)), gone = !c && n.rows.every(w => w.q.v > .002); see(n.face, !gone); if (!n.rows[1]) see(n.name, !gone); see(n.b, v < .998); n.b.style.opacity = 1 - sm(0, .5, v); if (n.rows.length === 1 && !c) { const w = n.rows[0], f = w.fly[w.e.a === n ? 0 : 1]; K.set(n.e, { x: -f.x * v, y: -f.y * v }); } else K.set(n.e, { x: 0, y: 0 }); });
 aux.forEach(e => { e.style.opacity = 1 - sm(0, .5, V); }); i0.style.opacity = 1 - sm(.1, .6, V); i1.style.opacity = sm(.4, .9, V); });
const go = n => { to = n; if (!rows[0].fly) measure(); K.buzz(); late.forEach(f => f()); late = rows.map((w, i) => K.after(K.calm ? 0 : i * 22, () => w.q.to(n))); show(ls, n); [...all.map(c => c.b), aux[1]].forEach(e => show(e, !n)); tg.setAttribute('aria-label', n ? '관계도로 보기' : '리스트로 보기'); K.say(n ? '선 하나가 한 줄로 · 양 끝의 카드가 그 줄에 앉음' : '줄에서 제자리로 · 선이 다시 이어짐', n ? '리스트로 바뀜' : '관계도로 바뀜'); };
K.on(tg, 'click', () => go(1 - to));
"""
LIST_DEMO = r"""
await D.wait(500); await D.tap('.tg'); D.mark('리스트로'); await D.wait(1700); await D.tap('.tg'); D.mark('관계도로'); await D.wait(1500);
D.say('가던 도중에 다시 누름'); await D.tap('.tg'); await D.wait(110); await D.down(); await D.up(); D.mark('도중에 되돌림'); await D.wait(1300);
"""
BOARDS = [("관계도 보기", [
 board("Tidy", "자동 정렬", tidy_html, TIDY, TIDY_DEMO, TIDYCSS, note="더 보기에서 자동 정렬 · 카드를 끌어 흩뜨리기"),
 board("Focus", "이어진 카드만", focus_html, FOCUS, FOCUS_DEMO, GCSS, note="카드 누르기 · 빈 곳을 누르면 풀림"),
 board("GPeek", "카드에서 사이드 보기로", peek_html, PEEKJS, PEEK_DEMO, GCSS, "open", note="카드 누르기 · 닫으면 카드로"),
 board("GList", "관계도와 리스트", list_html, LIST, LIST_DEMO, LISTCSS, note="위의 리스트로 보기 누르기")])]
