"""원고 쓰기: 보내기 · 아래에 추가 · 삭제와 되돌리기 · 화자 바꾸기 · 화자 줄 · 종류 전환. 화면 여섯이 같은 엔진(ENG)을 쓰므로 어느 화면에서나 모두 만질 수 있다."""
from anim.kit import *
import extra as x, flow as w_
ALL = ("하늬", "무진", "라온", "미르", "소라", "사샤")
B48 = "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none; "
# ── 화면 ─────────────────────────────────────────────────
def say(n, t):
    """대사. 얼굴이 화자를 바꾸는 버튼이다(누르는 자리 48, 보이는 자리는 그대로)."""
    return s.say(n, t).replace(face(n, 36), btn(face(n, 36), B48 + "margin: -6px", f"{n} · 화자 변경"), 1)
def bk(k, who, x_): return f'<div class="bk hold" data-k="{k}" data-who="{who}" style="flex: none">{x_}</div>'
def talk(n, t): return bk("say", n, say(n, t))
LINES = [lambda: talk("하늬", "아니요. 그런데 목소리가 제 이름을 알고 있었어요."), lambda: talk("무진", f'그러니까 더더욱 대답하지 마. {lk("유리등")}이 꺼지면 우리도 길을 잃는다.'),
 lambda: bk("note", "", s.note("하늬, 발자국을 따라 무릎을 꿇는다.")), lambda: talk("하늬", "이건… 제 발자국이 아니에요."), lambda: talk("무진", "알아. 그래서 문을 잠갔어.")]
SLOTS = 5   # 얼굴 줄의 칸 = (본문 폭 − 모드 셋의 폭 − 8) ÷ 48. 접은 화면은 다섯
def comp(val="", ps=ALL[:2]):
    """입력 막대. 고른 표시 둘(밑줄 · 얼굴 테두리)만 떼어 내 미끄러지게 한다. 얼굴과 페이지 링크는 세 모드 모두 제자리. 화자가 칸보다 많으면 마지막 칸이 나머지 수."""
    tabs = '<div style="position: relative; display: flex; margin-left: -10px">' + "".join(btn(t, f"width: 48px; height: 48px; text-align: center; font-size: 15px; font-weight: 600; color: var(--{'sub' if i else 'on'})", extra=f' class="tab" aria-pressed="{"true" if i == 0 else "false"}"') for i, t in enumerate(("대사", "지침", "장면"))) + '<span class="ul" aria-hidden="true" style="position: absolute; left: 10px; bottom: 8px; width: 28px; height: 2px; border-radius: 1px; background: var(--on)"></span></div>'
    cut = ps if len(ps) <= SLOTS else ps[:SLOTS - 1]
    fs = "".join(btn(face(n, 36), B48, f"지금 화자 {n}" if i == 0 else f"화자를 {n}{'으로' if n in ('무진', '라온') else '로'} 전환", extra=f' data-n="{n}"') for i, n in enumerate(cut))
    fs = f'<span class="st" style="position: relative; display: flex; flex: none"><span class="rg" aria-hidden="true" style="position: absolute; left: 6px; top: 6px; width: 36px; height: 36px"><i style="display: block; height: 100%; border-radius: 50%; box-shadow: 0 0 0 2px var(--bg), 0 0 0 4px var(--accent)"></i></span>{fs}</span>'
    if len(ps) > SLOTS: fs += btn(f'<span style="width: 36px; height: 36px; border-radius: 50%; background: var(--fill); font-size: 13px; font-weight: 600; display: flex; align-items: center; justify-content: center">+{len(ps) - SLOTS + 1}</span>', B48, "화자 전체 보기", extra=' class="all"')
    lead = f'<div style="position: absolute; right: -6px; top: 0; display: flex">{fs}</div>'
    line_ = row(s.field(ps[0] + "의 대사", val, end=s.clip()) + s.sendb(val).replace("<button", '<button class="sd"', 1), 8)
    return f'<footer class="cmp" style="flex: none; padding: 4px 24px 16px"><div style="position: relative">{tabs}{lead}</div>{line_}</footer>'
def floats():
    """원고 위에 떠 있는 둘. 기준선은 입력 막대의 윗선, 아래 12."""
    dn = '<button type="button" class="dn" inert aria-label="맨 아래로" style="visibility: hidden; position: absolute; right: 24px; bottom: 128px; width: 48px; height: 48px; border: 0; padding: 0; font: inherit; color: inherit; cursor: pointer; border-radius: 24px; background: var(--menu); box-shadow: 0 2px 12px #0000002e; overflow: hidden"><span class="dt" style="position: absolute; right: 40px; top: 0; font-size: 15px; line-height: 48px; white-space: nowrap; opacity: 0">대사 추가됨</span><span class="di" style="position: absolute; right: 14px; top: 14px; display: flex">' + I("todown", 20) + "</span></button>"
    return s.floating("추가할 자리", "toup", "left: 24px; bottom: 128px; visibility: hidden; ", "추가할 자리 해제").replace("<div ", '<div class="up" inert ', 1) + dn
def sheet(ps):
    """화자 전체. 시안 「화자 전환」과 같은 시트."""
    ck = '<span class="ck" style="display: flex; visibility: hidden">' + I("check", 20) + "</span>"
    r = "".join(item(face(n, 40), n, d, ck, h=64).replace("<button", f'<button data-n="{n}"', 1) for n, d in zip(ps, ("견습 항해사", "「여름별」의 선장", "밀수선 선장", "안개 속의 목소리", "조합의 서기", "늦봄호의 기관사")))
    h = x.sheet("화자", row(s.field("이름으로 검색", id="sp"), 0) + col(sub("이 장의 화자") + r) + quiet("새 인물", "plus", edge="left"), "").replace("<section ", '<section class="sh" role="dialog" inert ', 1).replace('style="position: absolute; left: 0', 'style="visibility: hidden; position: absolute; left: 0', 1)
    return h.replace("<div ", '<div class="dim" ', 1).replace("background: #00000066", "background: #00000066; visibility: hidden", 1)
def page(xs=None, ps=ALL[:2], **k):
    end = lambda c: f'<div class="{c}" style="flex: none; height: 0"></div>'; k["ps"] = ps
    return (s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기")) + scroll(end("head") + "".join(f() for f in xs or LINES) + end("tail"), st="padding-top: 0; padding-bottom: 0", cls="list") + comp(**k) + floats()) + (sheet(ps) if len(ps) > SLOTS else ""))
def parts():
    """새로 생기는 것들의 틀. 화면과 같은 부품으로 그려 둔다."""
    menu = x.menu([("pen", "편집", "sub", 0), ("text", "지침으로 전환", "sub", 0), ("plus", "아래에 추가", "sub", 0), ("swap", "옮기기", "sub", 0), ("trash", "삭제", "danger", 0)], "").replace("240px", "232px")
    who = w_.panel("".join(w_.mrow(face(n, 32), n, True, 56).replace("<button", f'<button data-n="{n}"', 1) for n in ALL[:3]) + w_.mrow('<span style="width: 32px; height: 32px; border-radius: 50%; background: var(--fill); display: flex; align-items: center; justify-content: center; flex: none">' + I("user", 20, "sub") + "</span>", "다른 인물", h=56))
    return json.dumps(dict(say={n: say(n, "") for n in ALL}, note=s.note(""), scene=s.scene(""), menu=menu, who=who, line=s.line("여기에 추가", x=True), toast=s.toast("대사 삭제됨", "되돌리기", "position: absolute; left: 24px; right: 24px; bottom: 128px; ")), ensure_ascii=False)
CSS_ = """
.list{position:relative}.head{margin-top:auto}.bk{position:relative;isolation:isolate}.bk.out{position:absolute;left:24px;right:24px;pointer-events:none}
.hi{position:absolute;inset:-8px -12px;border-radius:16px;background:var(--fill);z-index:-1}
.stage input::placeholder{opacity:var(--ph,1)}.w0 .tx{background:var(--fill)}
[data-n]:not([aria-checked=true])>.ic-check{opacity:0}
.fly{position:absolute;left:0;top:0;overflow:hidden;background:var(--bg);border-radius:4px 20px 20px 20px}.fly>b{position:absolute;inset:0}.fly>p{position:absolute!important;left:16px;top:0;padding:0!important;margin:0!important;background:none!important;transform-origin:0 0}.fly>p::before{display:none}.fly>.scn{border:0}
.mk{position:absolute;left:0;top:0;z-index:-1;border-radius:4px 20px 20px 20px}.mo .tx{background:none!important}.mo .nt::before{opacity:0}.mo .scn{border-color:transparent!important}
.was{position:absolute;inset:0;pointer-events:none}.was .tx{visibility:hidden}
"""
ENG = ASK() + "const T = " + sep.on(parts)() + r""";
const sc = K.$('.list'), top = K.$('main'), tail = K.$('.tail'), inp = K.$('input'), sd = K.$('.sd'), tabs = K.$$('.tab'), rg = K.$('.rg'), faces = K.$$('.st [data-n]');
const mk = (h, c) => { const d = document.createElement('div'); d.innerHTML = h; if (c) { d.className = c; return d; } return d.firstElementChild; }, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const WHO = { 하늬: 1, 무진: 2, 라온: 3, 미르: 4 }, NAME = { say: '대사', note: '지침', scene: '장면' }, KIND = Object.keys(NAME), ro = n => n + ((n.charCodeAt(n.length - 1) - 44032) % 28 ? '으로' : '로'), body = b => K.$(':scope > .say, :scope > .nt, :scope > .scn', b), P = b => b.dataset.k === 'say' ? K.$('.tx', body(b)) : body(b);
const block = (k, who, html) => { const b = mk(k === 'say' ? T.say[who] : T[k], 'bk hold'); b.dataset.k = k; b.dataset.who = who; b.style.flex = 'none'; P(b).innerHTML = html; return b; };
/* 색을 지금 보이는 색에서 이어 바꾼다. 도중에 또 바꿔도 끊기지 않고, 끝나면 부품의 색(home)으로 돌아간다 */
const mix = (paint, v = 0) => { const e = document.createElement('i'); let n = 0, off = 0; K.set(e, { s: v }); const now = () => paint(K.get(e).s); now(); return { set(a) { K.set(e, { s: a }); now(); }, to(a, c) { const me = ++n; off = off || K.every(now); const p = K.to(e, { s: a }, c); now(); return p.then(() => { if (me === n) { off && off(); off = 0; now(); } }); } }; };
const seen = (e, prop) => getComputedStyle(e).getPropertyValue(prop), tint = (e, prop, from, ms = 200, end) => { const t = e.tint || (e.tint = {}), q = t[prop] || (t[prop] = { home: e.style.getPropertyValue(prop) }), k = q.key = {}; if (end) q.home = end; e.style.setProperty(prop, q.home); const to = seen(e, prop);
 K.tween(ms, p => { if (q.key === k) p < 1 ? e.style.setProperty(prop, `color-mix(in srgb, ${to} ${p * 100}%, ${from})`, 'important') : e.style.setProperty(prop, q.home); }); }, hue = (e, prop, end) => tint(e, prop, seen(e, prop), 150, end), QUICK = [1, 4000];
/* ── 배치가 바뀌는 모든 일의 한 길. 위의 블록은 제자리에 두고, 줄어든 만큼은 맨 아래에 빈 곳(hole)으로 남겼다가 다음에 먼저 쓴다 ── */
let hole = 0;
const span = () => tail.offsetTop - K.$('.head').offsetTop;
const relay = (mut, end, put) => { const h = span(), y = sc.scrollTop; return K.flip([...sc.children].filter(e => e.style.visibility !== 'hidden'), () => { mut(); const d = span() - h, use = Math.min(hole, d); hole -= use; sc.style.paddingBottom = hole + 'px'; sc.scrollTop = end ? 1e6 : y + d - use; if (put) sc.scrollTop += Math.min(0, K.box(put).y - K.box(sc).y - 8); /* 줄어드는 순간 브라우저가 당겨 놓은 스크롤도 되돌림 */ }, 'base'); };
/* ── 떠서 옮겨 가는 네모. 목적지와의 차이만 스프링으로 0이 되므로 목적지가 움직여도 따라간다. f(남은 몫 1 → 0) ── */
const glide = (e, to, a, f) => { const p = mk('<i></i>'), w = mk('<i></i>'), t0 = to(), W = a.y - t0.y || 1; K.set(p, { x: a.x - t0.x, y: a.y - t0.y }); K.set(w, { x: a.w - t0.w, y: a.h - t0.h });
 const draw = () => { const t = to(), q = K.get(p), d = K.get(w); e.style.transform = `translate3d(${t.x + q.x}px,${t.y + q.y}px,0)`; e.style.width = t.w + d.x + 'px'; e.style.height = t.h + d.y + 'px'; f(clamp(q.y / W, 0, 1)); };
 const done = Promise.all([K.to(p, { x: 0, y: 0 }, 'base'), K.to(w, { x: 0, y: 0 }, 'base')]), stop = K.every(draw); draw(); return done.then(stop); };
/* ── 입력 막대 ── */
let md = 0, who = faces[0].dataset.n, ho = 1, hk;
const hint = (t = md ? NAME[KIND[md]] : who + '의 대사', wait = 0) => { if (inp.placeholder === t && !wait) return; const k = hk = {}, a = wait ? 0 : ho, go = (ms, f) => K.tween(ms, p => { if (hk === k) inp.style.setProperty('--ph', ho = f(p)); }); go(60, p => a * (1 - p)).then(() => K.calm ? 0 : K.wait(wait)).then(() => { if (hk !== k) return; inp.placeholder = t; K.$('label').textContent = t; go(140, p => p); }); };
const ready = () => { const on = !!inp.value.trim(); if (sd.disabled !== on) return; sd.disabled = !on; hue(sd, 'background-color', `var(--${on ? 'on' : 'fill'})`); hue(sd, 'color', `var(--${on ? 'inv' : 'sub'})`); };
const mode = i => { if (i === md) return; md = i; tabs.forEach((b, j) => { b.setAttribute('aria-pressed', String(j === i)); hue(b, 'color', `var(--${j === i ? 'on' : 'sub'})`); }); K.to(K.$('.ul'), { x: 48 * i }, 'base'); K.to(rg.firstElementChild, { o: i ? 0 : 1 }, 'fast'); names(); hint(); K.say('밑줄과 테두리만 바뀜 · 얼굴과 링크는 제자리', ro(NAME[KIND[i]]) + ' 바뀜'); };
const names = () => faces.forEach(b => { const n = b.dataset.n; b.setAttribute('aria-label', md ? n + '의 대사로 전환' : n === who ? '지금 화자 ' + n : '화자를 ' + ro(n) + ' 전환'); });
const speak = n => { const was = md, at = () => 48 * faces.findIndex(b => b.dataset.n === n); if (n === who && !was) { sh ? full() : K.say('지금 화자를 누르면 전체 목록'); return; } if (was) { if (n !== who) K.set(rg, { x: at() }); mode(0); } who = n; names(); K.to(rg, { x: at() }, 'base'); hint(); K.say(was ? '한 번에 ' + n + '의 대사로 · 쓰던 글은 그대로' : '테두리만 ' + ro(n) + ' 옮겨 감 · 얼굴 순서는 그대로', '화자가 ' + ro(n) + ' 바뀜'); };
tabs.forEach((b, i) => K.on(b, 'click', () => mode(i))); faces.forEach(b => K.on(b, 'click', () => speak(b.dataset.n))); K.on(inp, 'input', ready);
/* ── 화자 전체. 고른 사람은 나머지 수 바로 앞 두 자리 가운데 먼저 앉은 쪽에 앉는다. 다른 얼굴은 그대로 ── */
const sh = K.$('.sh'), dim = K.$('.dim'); let seat = faces.length - 2;
const shut = () => { if (!sh || sh.inert) return; sh.inert = true; top.inert = false; K.to(dim, { o: 0 }, 'fast'); K.to(sh, { y: K.calm ? 0 : sh.offsetHeight, o: K.calm ? 0 : 1 }, [1, 380]).then(() => { if (sh.inert) sh.style.visibility = dim.style.visibility = 'hidden'; }); };
const full = () => { close(); K.$$('.it', sh).forEach(r => { K.$('.ck', r).style.visibility = !md && r.dataset.n === who ? '' : 'hidden'; }); if (sh.style.visibility !== 'visible') { K.set(sh, { y: K.calm ? 0 : sh.offsetHeight, o: K.calm ? 0 : 1 }); K.set(dim, { o: 0 }); } sh.style.visibility = dim.style.visibility = 'visible'; sh.inert = false; top.inert = true; K.to(sh, { y: 0, o: 1 }, 'slow'); K.to(dim, { o: 1 }, 'fast'); K.say('이 장의 화자 전부'); };
const seated = (n, from) => { const b = faces[seat], old = b.firstElementChild; seat = seat === faces.length - 1 ? seat - 1 : seat + 1; b.dataset.n = n; const nu = K.$('button', mk(T.say[n])).firstElementChild; const g0 = K.ghost(old); K.to(g0, { o: 0, s: K.calm ? 1 : .8 }, 'fast').then(() => g0.remove()); old.replaceWith(nu); if (K.calm) { K.set(nu, { o: 0 }); K.to(nu, { o: 1 }, 'fast'); return; } const g = K.ghost(from), a = K.box(from), z = K.box(b); K.set(nu, { o: 0 }); K.to(g, { x: z.cx - a.cx, y: z.cy - a.cy, s: 36 / 40 }, 'base').then(() => { K.set(nu, { o: 1 }); g.remove(); }); };
if (sh) { K.on(K.$('.all'), 'click', full); K.on(dim, 'click', shut); K.$$('.it', sh).forEach(r => K.on(r, 'click', () => { const n = r.dataset.n, inn = faces.some(b => b.dataset.n === n); if (!inn) seated(n, r.firstElementChild); shut(); if (n !== who || md) speak(n); K.say(inn ? '이미 보이는 얼굴 · 테두리만 옮겨 감' : n + ' = 끝의 두 자리 가운데 하나로 · 다른 얼굴은 그대로'); }));
 let y0 = 0; K.drag(sh, { axis: 'y', skip: 'input', when: () => !sh.inert, start: () => { y0 = K.get(sh).y; }, move: g => K.set(sh, { y: K.rub(y0 + g.dy, 0, sh.offsetHeight, 20) }), cancel: () => K.to(sh, { y: 0 }, 'base'), end: g => { g.vy > 400 || K.get(sh).y > sh.offsetHeight * .4 && g.vy > -200 ? shut() : K.to(sh, { y: 0 }, 'base', { y: g.vy }); } }); }
/* ── 메뉴. 한 번에 하나, 누른 블록에 붙는다 ── */
let pop = null;
const close = () => { if (!pop) return; const { m, b } = pop, h = K.$(':scope > .hi', b); pop = null; h.style.height = h.offsetHeight + 'px'; h.style.bottom = 'auto'; m.inert = true; b.removeAttribute('data-anchor'); K.to(m, { s: .96 }, 'fast'); K.to(m, { o: 0 }, QUICK).then(() => m.remove()); K.to(h, { o: 0 }, QUICK).then(() => { if (!pop || pop.b !== b) h.remove(); }); };
const show = (b, html, left) => { close(); const m = top.appendChild(mk(html)), y = sc.offsetTop + b.offsetTop - sc.scrollTop, H = m.offsetHeight, up = y - 16 - H >= 68; Object.assign(m.style, { left: left + 'px', top: (up ? y - 16 - H : y + b.offsetHeight + 16) + 'px', transformOrigin: up ? '24px 100%' : '24px 0' });
 const h = K.$(':scope > .hi', b) || b.insertBefore(K.set(mk('<i class="hi"></i>'), { o: 0 }), b.firstChild); h.style.height = h.style.bottom = ''; K.to(h, { o: 1 }, 'fast'); K.set(m, { s: .92, o: 0 }); K.to(m, { s: 1 }, 'fast'); K.to(m, { o: 1 }, QUICK); b.dataset.anchor = ''; pop = { m, b }; return m; };
const menu = b => { K.buzz(); const m = show(b, T.menu, 68), k = b.dataset.k, nx = KIND[(KIND.indexOf(k) + 1) % 3], [ed, tr, ad, mv, rm] = K.$$('button', m); K.$('span', tr).textContent = ro(NAME[nx]) + ' 전환'; K.say('꾹 누르면 그 블록에서 메뉴가 나옴', '메뉴가 나타남');
 const on = (e, f) => K.on(e, 'click', () => { close(); f(); }), no = () => K.say('이 시안에서는 전환 · 추가 · 삭제만 움직임'); on(ed, no); on(mv, no); on(tr, () => turn(b, nx)); on(ad, () => here(b)); on(rm, () => ask(`${NAME[b.dataset.k]} 「${cut14(P(b).textContent)}」 삭제`, '휴지통에 30일 보관', '삭제').then(v => v && del(b))); };
K.drag(sc, { from: '.bk', hold: true, skip: 'a', start: g => menu(g.el), tap: g => { if (line()) { unline(); return; } if (g.target.closest('button')) return; g.e.pointerType === 'mouse' ? menu(g.el) : K.say('꾹 누르면 메뉴'); } });
K.on(stage, 'pointerdown', e => { if (pop && !pop.m.contains(e.target)) close(); }, true); K.on(document, 'keydown', e => { if (e.key === 'Escape') { if (sh && !sh.inert) { shut(); return; } close(); unline(); } });
/* ── 추가할 자리의 선 ── */
const line = () => K.$('.ln:not([inert])', sc), bars = l => K.$$('.ln > div > span', l.parentElement).filter(e => l.contains(e));
const unline = () => { const l = line(); if (!l) return; l.inert = true; const [a, t, z] = bars(l); [a, z].forEach(e => K.to(e, { sx: 0 }, 'fast')); K.to(l.lastElementChild, { o: 0 }, QUICK); K.to(l.firstElementChild, { o: 0 }, QUICK).then(() => l.remove()); look(); };   /* 투명도는 안쪽 줄에: 높이가 0인 .ln에 주면 사파리가 그리지 않는다 */
const here = b => { unline(); const l = mk(T.line); l.classList.add('ln'); b.after(l); const [a, t, z] = bars(l); a.style.transformOrigin = '100% 50%'; z.style.transformOrigin = '0 50%'; [a, z].forEach(e => { K.set(e, { sx: 0 }); K.to(e, { sx: 1 }, 'base'); }); [...l.children].forEach(w => { K.set(w, { o: 0 }); K.to(w, { o: 1 }, 'fast'); }); K.on(l, 'click', e => { e.stopPropagation(); if (l.inert) return; unline(); K.say('그만둠 · 다음 글은 맨 아래로'); }); K.say('블록 사이에 선이 나타남 · 오른쪽 끝의 ×로 그만두기', '블록 사이에 선이 나타남'); look(); };
/* ── 원고 위에 떠 있는 둘. 왼쪽 아래 = 화면 밖의 추가할 자리, 오른쪽 아래 = 맨 아래로(보낸 뒤 4초는 오른쪽 끝을 고정한 채 왼쪽으로 늘어남) ── */
const up = K.$('.up'), dn = K.$('.dn'), dt = K.$('.dt'), DW = dt.offsetWidth + 60; let wide = false, four, gone = 0;
const rest = () => sc.scrollHeight - sc.clientHeight - sc.scrollTop, stretch = mix(p => { dn.style.width = 48 + (DW - 48) * p + 'px'; dt.style.opacity = clamp((p - .4) / .5, 0, 1); K.$('.di').style.transform = `translateX(${-2 * p}px) scale(${1.1 - .1 * p})`; });
const float = (e, on) => { if (e.inert === !on) return; e.inert = !on; if (on && e.style.visibility !== 'visible') { e.style.visibility = 'visible'; K.set(e, { o: 0, s: K.calm ? 1 : .8 }); } K.to(e, { o: on ? 1 : 0, s: on || K.calm ? 1 : .8 }, 'fast').then(() => { if (e.inert) e.style.visibility = 'hidden'; }); };
const look = () => { const l = line(), y = l ? l.offsetTop - sc.scrollTop : 0, a = !!l && y < 12, z = !!l && y > sc.clientHeight - 12; if (a || z) K.$('svg', up).style.transform = z ? 'rotate(180deg)' : ''; float(up, a || z); if (wide && rest() <= 56) { wide = false; four && four(); } if (dn.inert && !wide && rest() > sc.clientHeight) { stretch.set(0); dn.setAttribute('aria-label', '맨 아래로'); } float(dn, wide || rest() > sc.clientHeight); };
const added = k => { dt.textContent = NAME[k] + ' 추가됨'; dn.setAttribute('aria-label', NAME[k] + ' 추가됨 · 맨 아래로'); dn.inert ? stretch.set(1) : stretch.to(1, 'base'); wide = true; look(); four && four(); four = K.after(4000, () => { wide = false; dn.setAttribute('aria-label', '맨 아래로'); if (rest() > sc.clientHeight) stretch.to(0, 'base'); look(); }); };
const roll = y => { const me = ++gone, a = sc.scrollTop, b = clamp(y, 0, sc.scrollHeight - sc.clientHeight); return K.tween(420, p => { if (me === gone) { sc.scrollTop = a + (b - a) * p; look(); } }, K.ease.io); };
K.on(sc, 'scroll', look, { passive: true }); ['wheel', 'pointerdown'].forEach(t => K.on(sc, t, () => { gone++; }, { passive: true })); K.on(dn, 'click', () => roll(1e6)); { const [a, z] = K.$$('button', up); K.on(a, 'click', () => { const l = line(); l && roll(l.offsetTop - sc.clientHeight / 2); }); K.on(z, 'click', () => { unline(); K.say('그만둠 · 다음 글은 맨 아래로'); }); }
/* ── 보내기. 입력란의 글이 그대로 떠올라 블록의 글이 된다. 얼굴과 이름은 글이 닿을 무렵 나타난다 ── */
const send = () => { const text = inp.value.trim(); if (!text) return; const k = KIND[md], l = line(), high = !l && rest() > 56, b = block(k, k === 'say' ? who : '', ''), p = P(b), I0 = K.box(inp), say_ = k === 'say'; p.textContent = text; inp.value = ''; ready(); hint(undefined, 160); K.buzz(); close();
 if (high) { const y = sc.scrollTop, h = span(); tail.before(b); const use = Math.min(hole, span() - h); hole -= use; sc.style.paddingBottom = hole + 'px'; sc.scrollTop = y; added(k); K.say('읽던 자리 그대로 · 오른쪽 아래에 4초'); return; }
 relay(() => l ? l.after(b) : tail.before(b), !l, l && b); unline(); K.say(l ? '선이 있던 틈이 벌어지고 글이 그 자리로 들어감' : `입력란의 글이 그대로 떠올라 ${say_ ? '말풍선이' : '블록이'} 됨`, l ? '선이 있던 자리에 추가됨' : '맨 아래에 추가됨');
 if (K.calm) { K.set(b, { o: 0 }); K.to(b, { o: 1 }); return; }
 const cs = getComputedStyle(p), lh = parseFloat(cs.lineHeight), fs = parseFloat(cs.fontSize), f = K.over.appendChild(mk('<b></b>', 'fly')), t = f.appendChild(p.cloneNode(true)), bg = f.firstChild, dx = k === 'note' ? 32 : say_ ? 0 : -16, dy = say_ ? 0 : k === 'note' ? -8 : 5, c0 = p.style.color, late = say_ ? [K.$('button', b).firstChild, K.$('.nm', b)] : [p];
 t.style.width = p.clientWidth - (say_ ? 32 : k === 'note' ? 48 : 0) + 1 + 'px'; bg.style.background = say_ ? cs.backgroundColor : 'var(--bg)'; if (say_) p.style.visibility = 'hidden'; else p.style.setProperty('color', 'transparent', 'important');
 K.set(bg, { o: 0 }); K.to(bg, { o: 1 }, 'fast'); late.forEach(e => K.set(e, { o: 0, s: say_ && e === late[0] ? .8 : 1 })); K.after(say_ ? 170 : 110, () => late.forEach(e => K.to(e, { o: 1, s: 1 }, say_ ? 'base' : QUICK)));
 const goal = () => { const q = K.box(p); return { x: q.x + dx, y: q.y + dy, w: q.w - dx, h: say_ ? q.h : q.h - (k === 'note' ? 0 : 13) + 16 }; }, S = 17 / fs - 1;
 glide(f, goal, { x: I0.x + 5, y: I0.y + 1, w: I0.w - 6, h: I0.h - 2 }, q => { const z = 1 + S * q; t.style.transform = `translateY(${8 + lh / 2 + (16 - lh / 2) * q - lh / 2 * z}px) scale(${z})`; }).then(() => { p.style.visibility = ''; if (!say_) p.style.setProperty('color', c0); f.remove(); }); };
K.on(sd, 'click', send); K.on(inp, 'keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) send(); });
/* ── 삭제와 되돌리기. 지운 블록은 이웃 사이에 실제로 남은 틈만큼만 보인다(이웃도 접히는 중이면 보이는 끝까지, cut). 접히던 중에 되돌리면 그 자리에서 다시 벌어진다 ── */
const near = (e, d) => { while ((e = e[d]) && e.matches('.out,.ln')); return e; }, below = b => { let y = 1e6; while ((b = near(b, 'nextElementSibling'))) y = Math.min(y, K.box(b).y); return y; };
const seam = (b, moved) => { b.stop && b.stop(); let still = false; const draw = () => { const q = K.box(b), a = near(b, 'previousElementSibling'), t = Math.max(0, K.box(a).b - (a.cut || 0) + 16 - q.y), u = b.cut = Math.max(0, q.b + 16 - below(b)), v = clamp(1 - (t + u) / q.h, 0, 1), out = b.classList.contains('out'); b.style.clipPath = v < .998 ? `inset(${t}px -12px ${u}px)` : ''; K.set(b, { o: Math.min(1, v * 1.25) });
 if (still && (out ? v < .01 : v >= .998)) { b.stop(); b.stop = null; b.cut = 0; if (out) b.style.visibility = 'hidden'; } }; b.stop = K.every(draw); draw(); const me = b.stop; moved.then(() => { if (b.stop === me) { still = true; draw(); } }); };
let bin = [], tst = null, tmr;
const toast = () => { [up, dn].forEach(e => K.to(e, { y: bin.length ? -64 : 0 }, 'base')); tmr && tmr(); if (!bin.length) { if (tst) { const t = tst; tst = null; t.inert = true; K.to(t, { y: 8 }, 'fast'); K.to(t, { o: 0 }, QUICK).then(() => t.remove()); } return; }
 if (!tst) { tst = top.appendChild(mk(T.toast)); tst.setAttribute('role', 'status'); K.on(K.$('button', tst), 'click', undo); K.set(tst, { y: 24, o: 0 }); K.to(tst, { y: 0, o: 1 }, 'base'); } K.$('span', tst).textContent = bin.length > 1 ? `블록 ${bin.length}개 삭제됨` : NAME[bin[0].dataset.k] + ' 삭제됨'; tmr = K.after(8000, () => { bin.forEach(b => b.remove()); bin = []; toast(); }); };
const del = b => { bin.push(b); seam(b, relay(() => { const y = b.offsetTop; b.classList.add('out'); b.style.top = y + 'px'; })); toast(); K.buzz(); K.say('그 블록만 접히고 아래가 메움 · 위는 제자리', '블록이 사라지고 알림이 나타남'); };
const undo = () => { const b = bin.pop(); if (!b) return; const m = relay(() => { b.classList.remove('out'); b.style.top = ''; }); if (b.style.visibility) { b.style.visibility = ''; K.set(b, { y: 0 }); } seam(b, m); toast(); K.buzz(); K.say('같은 자리에서 다시 펼쳐짐', '같은 자리에 다시 나타남'); };
const foot = () => { sc.scrollTop = 1e6; if (sc.scrollTop > 2) sc.dataset.scroll = 'up'; }; foot(); K.after(1, foot);   /* 처음 켤 때는 아직 문서에 붙기 전이라 한 장면 뒤에 */
/* ── 쓴 대사의 화자. 고른 얼굴이 목록에서 대사로 옮겨 가고, 이름과 말풍선 색이 그 자리에서 바뀐다 ── */
K.on(sc, 'click', e => { const f = e.target.closest('.bk > .say button'); if (!f) return; const b = f.closest('.bk'), m = show(b, T.who, 24); K.say('얼굴을 누르면 화자 목록'); K.$$('button', m).forEach(r => { r.setAttribute('aria-checked', String(r.dataset.n === b.dataset.who)); K.on(r, 'click', () => { const n = r.dataset.n, a = r.firstElementChild; if (n && n !== b.dataset.who) voice(b, n, a); else K.say(n ? '같은 화자 · 바뀐 것 없음' : '다른 인물은 5쪽 「화자 전환」의 목록에서'); close(); }); }); });
const voice = (b, n, from) => { const f = K.$('button', b), nm = K.$('.nm', b), tx = P(b), old = [nm, tx].map(e => getComputedStyle(e)), c0 = old[0].color, c1 = old[1].backgroundColor, w = mk(T.say[n]), key = b.key = {}, seat = () => { if (b.key === key) f.replaceChildren(K.$('button', w).firstChild); }; b.dataset.who = n; body(b).className = w.className; tint(nm, 'color', c0); tint(tx, 'background-color', c1, 260); f.setAttribute('aria-label', n + ' · 화자 변경'); K.say('얼굴은 목록에서 옮겨 오고 이름과 색은 그 자리에서 바뀜', '얼굴 · 이름 · 색이 바뀜');
 const o0 = K.get(nm).o; K.tween(70, p => { if (b.key === key) K.set(nm, { o: o0 * (1 - p) }); }).then(() => { if (b.key !== key) return; nm.textContent = n; K.to(nm, { o: 1 }, 'base'); });
 const g0 = b.fly; if (g0) K.to(g0, { o: 0 }, QUICK).then(() => g0.remove()); if (K.calm) { seat(); return; } const g = b.fly = K.ghost(from), a = K.box(from), z = K.box(f); K.to(g, { x: z.cx - a.cx, y: z.cy - a.cy, s: 36 / 32 }, 'base').then(() => { seat(); g.remove(); }); };
/* ── 종류 전환. 말풍선 하나가 지침의 세로줄이 되고 장면의 가로줄이 된다. 글은 새 자리로 이어서 옮겨 간다 ── */
const ink = p => { const g = document.createRange(); g.selectNodeContents(p); const r = g.getClientRects()[0], o = p.getBoundingClientRect(), b = K.box(p), z = o.width / b.w || 1; return { x: b.x + (r.left - o.left) / z, y: b.y + (r.top - o.top) / z, h: r.height / z }; };
const form = b => { const p = P(b); return b.dataset.k === 'say' ? { x: 48, y: 22, w: p.offsetWidth, h: p.offsetHeight } : b.dataset.k === 'note' ? { x: 17, y: 0, w: 2, h: p.offsetHeight } : { x: 0, y: 0, w: b.offsetWidth, h: 1 }; };
const turn = (b, k) => { const from = b.dataset.k, n0 = ink(P(b)), html = P(b).innerHTML, c0 = getComputedStyle(P(b)).color, s0 = form(b), n = b.dataset.who = b.dataset.who || who, old = body(b);
 K.buzz(); K.say({ note: '말풍선이 세로줄로 좁아지고 글이 옮겨 감', scene: '세로줄이 위의 가로줄로 펴짐', say: '가로줄이 다시 말풍선이 됨' }[k], ro(NAME[k]) + ' 바뀜');
 relay(() => { const w = mk(k === 'say' ? T.say[n] : T[k]); old.replaceWith(w); b.dataset.k = k; P(b).innerHTML = html; }); const p = P(b);
 if (K.calm) { K.set(p, { o: 0 }); K.to(p, { o: 1 }); return; }
 const n1 = ink(p), B = K.box(p), s = n0.h / n1.h; p.style.transformOrigin = '0 0'; K.set(p, { x: n0.x - B.x - s * (n1.x - B.x), y: n0.y - B.y - s * (n1.y - B.y), s }); K.to(p, { x: 0, y: 0, s: 1 }, 'base'); tint(p, 'color', c0);
 if (from === 'say') { const w = b.appendChild(mk('', 'was')); w.inert = true; w.append(old); K.to(w, { o: 0 }, QUICK).then(() => w.remove()); }
 if (k === 'say') { const f = K.$('button', b).firstChild, nm = K.$('.nm', b); K.set(f, { o: 0, s: .8 }); K.set(nm, { o: 0 }); K.after(150, () => { K.to(f, { o: 1, s: 1 }, 'base'); K.to(nm, { o: 1 }, 'base'); }); }
 b.classList.add('mo'); const m = b.m || (b.m = { e: b.appendChild(mk('<i class="mk"></i>')), a: K.set(mk('<i></i>'), { x: s0.x, y: s0.y, o: from === 'scene' ? 1 : 0 }), w: K.set(mk('<i></i>'), { x: s0.w, y: s0.h }) }), z = form(b), key = m.key = {}, thin = from !== 'say' && k !== 'say', ways = [];
 const go = () => { if (m.key !== key) return; ways.push(K.to(m.a, { x: z.x, y: z.y }, 'base'), K.to(m.w, k === 'note' && thin ? { y: z.h } : { x: z.w }, 'base')); };
 K.to(m.a, { o: k === 'scene' ? 1 : 0 });
 if (thin) { ways.push(k === 'note' ? K.to(m.w, { x: z.w }, 'base') : K.to(m.w, { y: z.h }, 'fast'), K.wait(k === 'note' ? 110 : 70).then(() => { go(); return Promise.all(ways.slice(2)); })); } else ways.push(K.to(m.a, { x: z.x, y: z.y }, 'base'), K.to(m.w, { x: z.w }, k === 'say' ? 'base' : 'slow'), K.to(m.w, { y: z.h }, k === 'say' ? 'fast' : 'slow'));
 m.stop && m.stop(); const draw = () => { const a = K.get(m.a), w = K.get(m.w), W = Math.max(1, w.x), H = Math.max(1, w.y), pale = clamp((Math.min(W, H) - 2) / 4, 0, 1); Object.assign(m.e.style, { transform: `translate3d(${a.x}px,${a.y}px,0)`, width: W + 'px', height: H + 'px', background: `color-mix(in srgb, ${WHO[n] ? `var(--p${WHO[n]})` : 'var(--fill)'} ${pale * 100}%, color-mix(in srgb, var(--on) ${clamp(a.o, 0, 1) * 100}%, var(--edge)))` }); };
 m.stop = K.every(draw); draw(); Promise.all(ways).then(() => { if (m.key !== key) return; m.stop(); m.e.remove(); b.m = null; b.classList.remove('mo'); }); };
"""
TYPE = r"""
const inp = K.$('input'), at = t => K.$$('.bk').find(b => b.textContent.includes(t)), item = t => K.$$('[role=menu]:not([inert]) button').find(b => b.textContent.includes(t)), face = n => K.$(`.st [data-n="${n}"]`);
const type = async (t, ms = 34) => { for (const c of t) { inp.value += c; inp.dispatchEvent(new Event('input', { bubbles: true })); await D.wait(ms); } }, hold = async b => { await D.hold(b); await D.up(); };
"""
SEND_D = TYPE + r"""
D.say('쓴 글 보내기'); await D.wait(300); await D.tap('.sd'); await D.wait(700); D.mark('보냄');
await D.tap(face('무진')); await D.wait(250); await type('이 배에 우리 말고 누가 또 있지?'); await D.tap('.sd'); await D.wait(500);
D.say('앞의 글이 앉기 전에 이어서 보내도 됨'); await D.tap(face('하늬')); await type('등을 꺼 볼게요.', 24); await D.go('.sd', 200); await D.tap('.sd'); inp.value = '아무것도 안 보여요.'; inp.dispatchEvent(new Event('input', { bubbles: true })); await D.down(); await D.up(); await D.wait(900);
await D.scroll('.list', -260, 500); await D.wait(300); await type('바람이 멎었어요.', 24); await D.tap('.sd'); await D.wait(900); D.mark('위를 보며'); await D.tap('.dn'); await D.wait(900);
await D.scroll('.list', -900, 700); await D.wait(500); D.mark('맨 아래로'); await type('들려요?', 24); await D.tap('.sd'); await D.wait(4900); D.mark('돌아감'); await D.tap('.dn'); await D.wait(700);
"""
INSERT_D = TYPE + r"""
await D.wait(200); await hold(at('제 발자국')); await D.wait(200); await D.tap(item('추가')); await D.wait(600); D.mark('선'); await D.tap('.ln button'); await D.wait(600); D.mark('그만두기');
await hold(at('제 발자국')); await D.tap(item('추가')); await D.wait(300); await D.scroll('.list', -620, 700); await D.wait(500); D.mark('화면 밖'); await D.tap(K.$('.up button')); await D.wait(800);
await D.tap(K.$$('.tab')[1]); await D.wait(200); await type('등불이 한 번 깜빡인다.'); await D.tap('.sd'); await D.wait(900); D.mark('들어감');
await hold(at('깜빡인다')); await D.tap(item('추가')); await D.tap(K.$$('.tab')[0]); await type('그럼 누구 거지?'); await D.tap('.sd'); await D.wait(900); await D.scroll('.list', 900, 500); await D.wait(300);
"""
UNDO_D = TYPE + r"""
const back = () => K.$('[role=status] button', stage), yes = async () => { """ + YES + r""" };
await D.wait(200); await hold(at('제 발자국')); await D.tap(item('삭제')); await D.wait(500); D.mark('확인'); await yes(); await D.wait(900); D.mark('접힘'); await D.tap(back()); await D.wait(800); D.mark('펼쳐짐');
await hold(at('제 발자국')); await D.tap(item('삭제')); await yes(); await D.go(at('문을'), 200); await hold(at('문을')); await D.tap(item('삭제')); await yes(); await D.go(back(), 60); await D.down(); await D.up(); D.say('접히는 도중에 되돌려도 그 자리에서 이어짐'); await D.wait(90); await D.down(); await D.up(); await D.wait(900);
"""
VOICE_D = TYPE + r"""
const who = b => K.$('.say button', b); const b = at('제 발자국');
await D.wait(200); await D.tap(who(b)); await D.wait(350); await D.tap(item('무진')); await D.wait(900); D.mark('무진'); await D.tap(who(b)); await D.tap(item('라온')); await D.wait(700); D.mark('라온');
const quick = async (a, ms) => { await D.go(a, ms); await D.down(); await D.up(); }; await D.tap(who(b)); await quick(item('무진'), 260); await quick(who(b), 60); await quick(item('하늬'), 200); D.say('바뀌는 도중에 다시 바꿔도 이어짐'); await D.wait(1000);
"""
MANY_D = TYPE + r"""
const pick = n => K.$(`.sh [data-n="${n}"]`); await D.wait(300); await D.tap(face('미르')); await D.wait(600); D.mark('넷은 그대로');
await D.tap('.all'); await D.wait(700); D.mark('전체'); await D.tap(pick('소라')); await D.wait(1000); D.mark('소라'); await D.tap(face('하늬')); await D.wait(500);
await D.tap('.all'); await D.wait(600); await D.tap(pick('사샤')); await D.wait(1000); D.mark('사샤'); await D.tap(face('소라')); await D.wait(700); await D.tap('.all'); await D.wait(600); await D.tap(pick('무진')); await D.wait(900);
"""
MODE_D = TYPE + r"""
const t = K.$$('.tab'), b = at('제 발자국'); await D.wait(300); await D.tap(t[1]); await D.wait(400); await D.tap(t[2]); await D.wait(500); D.mark('제자리'); await D.tap(face('무진')); await D.wait(700); D.mark('무진의 대사');
await hold(b); await D.tap(item('전환')); await D.wait(800); D.mark('지침'); await hold(b); await D.tap(item('전환')); await D.wait(800); D.mark('장면'); await hold(b); await D.tap(item('전환')); await D.wait(900);
"""
def one(id, t, demo, note, xs=None, **k): return board(id, t, lambda: page(xs, **k), ENG, demo, css=CSS_, note=note)
LONG = [lambda: bk("scene", "", s.scene("선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다.")), lambda: talk("무진", "대답했니?"), lambda: talk("하늬", "아니요. 물소리만 들었어요."), lambda: talk("무진", "그럼 됐어. 창문은 닫아 둬."), lambda: bk("note", "", s.note("무진, 등불을 창가로 옮긴다.")), lambda: talk("하늬", "선장님도 들으셨죠?"), lambda: talk("무진", "안개 낀 밤에는 다들 뭔가를 들어."), lambda: talk("하늬", "이름을 불렀어요. 제 이름을요."),
 lambda: bk("scene", "", s.scene("갑판. 안개가 난간까지 올라와 있다.")), lambda: talk("무진", "처음부터 말해 봐.")] + LINES
RAON = LINES[:3] + [lambda: talk("라온", "발자국 주인을 알아.")] + LINES[4:]
BOARDS = [("원고 쓰기 · 보내기와 블록", [one("Send", "보내기", SEND_D, "글을 쓰고 보내기 · 위를 보며 보내면 읽던 자리 그대로", LONG, val="그럼 누구 거지?"), one("Insert", "아래에 추가", INSERT_D, "블록을 꾹 눌러 아래에 추가 · 선의 ×로 그만두기", LONG),
  one("Undo", "삭제와 되돌리기", UNDO_D, "블록을 꾹 눌러 삭제 · 확인 창 · 알림에서 되돌리기"), one("Mode", "대사 · 지침 · 장면", MODE_D, "막대에서 고르기 · 얼굴은 한 번에 그 사람의 대사로 · 쓴 블록은 꾹 눌러 전환")]),
 ("원고 쓰기 · 화자", [one("Revoice", "쓴 대사의 화자 바꾸기", VOICE_D, "대사의 얼굴을 눌러 화자 고르기"), one("Voices", "화자가 많을 때", MANY_D, "나머지 수를 눌러 고르기 · 고른 두 사람은 끝의 두 자리", RAON, ps=ALL)])]
