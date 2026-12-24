"""위키 페이지 편집: 블록 끌기 · 블록 전환 · 블록 추가 · 글자 서식 · 속성 · 프로필 자르기 · 각주."""
import flow   # kit보다 먼저. flow · home · glow · sep이 서로를 부르므로 순서가 바뀌면 빈 sep을 읽는다
from anim.kit import *
import extra as x, more as m
ACT = lambda: s.saved() + icon("undo", "되돌리기") + icon("more", "더 보기")
H = HUE["하늬"]
RELS = lambda: col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + s.rels(), st="flex: none")
SEEN = lambda: col(h2("백링크") + s.seen(), st="flex: none")
# 0–1 사이의 값 하나를 스프링으로 움직인다. 도중에 to를 다시 불러도 지금 값 · 지금 속도에서 이어진다
MIX = r"""
const mix = (paint, v = 0) => { const e = document.createElement('i'); let n = 0, off = 0; K.set(e, { s: v }); paint(v); const now = () => paint(K.get(e).s);
 return { get v() { return K.get(e).s; }, set(a) { K.set(e, { s: a }); now(); }, to(a, c, vel) { const me = ++n; off = off || K.every(now); const p = K.to(e, { s: a }, c, vel == null ? undefined : { s: vel }); now(); return p.then(() => { if (me !== n) return false; off && off(); off = 0; now(); return true; }); } }; };
const L = (a, b, p) => a + (b - a) * p, S = (a, b, p) => { p = Math.max(0, Math.min(1, (p - a) / (b - a))); return p * p * (3 - 2 * p); };
"""
# ── 1 블록 끌기 ─────────────────────────────────────────
def bk(k, inner, tight=False, top="0"):
    """본문 블록. 손잡이는 오른쪽 끝, 첫 줄의 가운데."""
    return f'<div class="bk" data-hue="{H}" style="flex: none; position: relative; min-height: 28px"><div style="{"padding-right: 48px" if tight else ""}">{inner}</div><div style="position: absolute; right: 0; top: {"-10px" if tight else top}">{handle(k + " 옮기기")}</div></div>'
QUOTE = lambda t, by="": row('<span style="width: 3px; align-self: stretch; border-radius: 2px; background: var(--on); flex: none"></span>' + col(para(t) + (sub(by) if by else ""), 2), 12)
def wb_html():
    rel = col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px").replace("margin: 0 -14px 0 auto", "margin: 0 36px 0 auto") + s.rels())
    b = bk("제목", h2("소개")) + bk("글", para(s.INTRO), True) + bk("인용", QUOTE("이건… 제 발자국이 아니에요.", "1장 · 첫 번째 등"), True) + bk("관계", rel, top="8px") + bk("백링크", col(h2("백링크") + s.seen()))
    return s.main(s.cbar("", ACT()) + scroll(s.person() + s.props() + b + '<div class="ln" aria-hidden="true"></div>', cls="list", st="position: relative"))
WB_CSS = """
.ln{position:absolute;left:8px;right:16px;top:-1px;height:2px;border-radius:1px;background:var(--accent);opacity:0;z-index:4;pointer-events:none}.ln::before{content:"";position:absolute;left:-4px;top:-3px;width:8px;height:8px;border-radius:50%;background:var(--accent)}
.bk.lifted::before{inset:-8px}.shade{position:absolute!important;left:24px;right:24px;pointer-events:none}
"""
WB = r"""
const sc = K.$('.list'), ln = K.$('.ln'); let held = null, base, all, i0, n, s0, y0, g, shade, stop;
const gap = k => k === 0 ? base[0].t - 8 : k === all.length ? base[k - 1].b + 8 : (base[k - 1].b + base[k].t) / 2;
const point = k => { if (k === n) return; const idle = q => q === i0 || q === i0 + 1, was = idle(n); n = k; if (idle(k)) { K.to(ln, { o: 0 }, 'fast'); return; } K.buzz(); if (was) K.set(ln, { y: gap(k) }); K.to(ln, { y: gap(k), o: 1 }, 'shift'); K.say('선 = 놓일 자리 · 이웃은 그대로'); };
const place = () => { const B = base[i0], ds = sc.scrollTop - s0; let v = K.rub(y0 + g.dy + ds, base[0].t - B.t, base[all.length - 1].b - B.b, 60); v = Math.max(sc.scrollTop + 12 - B.t, Math.min(v, sc.scrollTop + sc.clientHeight - 12 - B.b)); K.set(held, { y: v });
 const top = B.t + v, bot = top + B.h; let k = i0; for (let j = i0 + 1; j < all.length; j++) if (bot > (base[j].t + base[j].b) / 2) k = j + 1; for (let j = i0 - 1; j >= 0; j--) if (top < (base[j].t + base[j].b) / 2) k = j; point(k); };
const done = () => { stop(); K.to(ln, { o: 0 }, 'fast'); };
const settle = (e, sh) => { K.after(90, () => { if (held !== e) e.classList.remove('up'); }); return p => p.then(() => { sh.remove(); if (held !== e) e.classList.remove('lifted'); }); };
K.drag(sc, { from: '.grab', slop: 2,
 start: q => { g = q; held = q.el.closest('.bk'); all = K.$$('.bk'); base = all.map(e => ({ t: e.offsetTop, h: e.offsetHeight, b: e.offsetTop + e.offsetHeight })); i0 = all.indexOf(held); n = i0; s0 = sc.scrollTop; y0 = K.get(held).y;
  shade = held.cloneNode(true); shade.className = 'shade'; shade.inert = true; shade.setAttribute('aria-hidden', 'true'); shade.style.transform = ''; shade.style.top = base[i0].t + 'px'; sc.appendChild(shade); K.set(shade, { o: .4 });
  held.classList.add('lifted', 'up'); K.to(held, { s: 1.02 }, 'fast'); K.buzz(); K.say('들어 올림 · 원래 자리에 옅은 사본'); stop = K.every(dt => { if (K.edge(sc, g.y, dt)) place(); }); },
 move: place,
 end: q => { const e = held, k = n, sh = shade, t = k > i0 ? k - 1 : k, pw = K.power(q), moved = t !== i0; done(); held = null; K.buzz(); if (moved) sh.remove(); const fin = settle(e, sh);
  const p = K.flip(all, () => { if (moved) sc.insertBefore(e, k < all.length ? all[k] : all[k - 1].nextSibling); }, 'base', new Map([[e, { y: q.vy }]])); fin(Promise.all([p, K.to(e, { y: 0 }, 'base', { y: q.vy })])); K.land(e, pw);
  const b = K.box(e); K.ring(e, { p: pw, x: q.x, y: q.y, pad: [8, 8] }); K.jolt(b.cx, b.cy, all.filter(z => z !== e), pw); K.say(moved ? '떨어진 자리의 테두리가 한 바퀴 빛남' : '제자리로 돌아감', moved ? '새 자리에 놓임' : '제자리'); },
 cancel: () => { const e = held, sh = shade; done(); held = null; settle(e, sh)(K.to(e, { y: 0, s: 1 }, 'base')); K.say('취소 · 원래 자리로'); } });
"""
WB_DEMO = r"""
const h = i => K.$$('.bk .grab')[i], at = i => K.box(K.$$('.bk')[i]);
await D.wait(300); D.say('손잡이를 잡으면 바로 들림'); await D.down(h(1)); await D.wait(160); await D.by(0, 150, 700); await D.wait(300); D.mark('선'); await D.by(0, 60, 300); await D.wait(250); await D.up(); D.mark('놓음'); await D.wait(1200);
D.say('관계 묶음도 같은 방법'); await D.down(h(2)); await D.wait(160); const a = at(0), b = at(2); await D.by(0, a.y - b.y - 6, 800); await D.wait(400); await D.up(); await D.wait(1300);
"""
# ── 2 블록 전환 ─────────────────────────────────────────
KIND = [("text", "텍스트", "text"), ("h1", "제목 1", "text"), ("h2", "제목 2", "text"), ("quote", "인용", "quote"), ("call", "콜아웃", "call")]
def tb(t):
    """전환할 수 있는 글 블록. 낱말마다 따로 옮겨 가므로 줄이 바뀌어도 글자가 찌그러지지 않는다. 종류의 모양은 CSS 한 벌뿐."""
    w = " ".join(f'<span class="wd">{q}</span>' for q in t.split())
    return f'<div class="tb" data-kind="text" role="button" tabindex="0" aria-haspopup="menu" style="flex: none"><i class="hl"></i><i class="cb"></i><i class="qb"></i><span class="ci">{I("call", 20, "sub")}</span><b class="ct">메모</b><p class="tx" style="margin: 0">{w}</p></div>'
def tn_html():
    menu = x.menu([(ic, t, "sub", 1) for _, t, ic in KIND], "").replace("position: absolute; ", "").replace("; box-shadow: 0 4px 24px #0000002e", "")
    for k, _, _ in KIND: menu = menu.replace('<button type="button" style', f'<button type="button" data-k="{k}" style', 1)
    menu = f'<div class="mn" inert style="position: absolute; left: 24px; top: 0">{menu}</div>'
    return s.main(s.cbar("", ACT()) + scroll(s.person() + s.props(2) + h2("소개") + tb("처음 배에 오른 날") + tb(s.INTRO) + RELS() + SEEN() + menu, cls="list", st="position: relative"))
TN_CSS = """
.tb{position:relative;font-size:17px;line-height:28px;cursor:pointer;outline:0}.tb i,.tb .ci,.tb .ct{position:absolute;opacity:0}.wd{display:inline-block;transform-origin:0 50%}
.tb .hl{inset:-8px -12px;border-radius:16px;background:var(--fill)}.tb .cb{inset:0;border-radius:24px;background:var(--fill)}.tb .qb{left:0;top:0;bottom:0;width:3px;border-radius:2px;background:var(--on);transform-origin:0 0}
.tb .ci{left:20px;top:20px}.tb .ct{left:52px;top:16px;font-size:15px;line-height:22px;font-weight:600}.tb .tx{position:relative}
.tb[data-kind=h1]{font-size:22px;line-height:29px;font-weight:700}.tb[data-kind=h2]{font-weight:700}.tb[data-kind=quote]{padding-left:15px}.tb[data-kind=call]{font-size:15px;line-height:24px;padding:40px 20px 16px 52px}
.mn{visibility:hidden;z-index:3;filter:drop-shadow(0 4px 12px #0000002e)}
"""
TN = MIX + r"""
const sc = K.$('.list'), mn = K.$('.mn'), FS = { text: 17, h1: 22, h2: 17, quote: 17, call: 15 }, face = mn.firstElementChild, rows = K.$$('button', mn); let cur = null, own = null, up = false;
K.$$('.tb').forEach(b => { K.$$('i,.ci,.ct', b).forEach(e => K.set(e, { o: 0 })); K.set(K.$('.qb', b), { sy: .2 }); b.grow = 0; b.mx = mix(v => { K.$('.hl', b).style.bottom = b.grow * (1 - v) - 8 + 'px'; ['.cb', '.qb'].forEach(q => { K.$(q, b).style.bottom = b.grow * (1 - v) + 'px'; }); }, 1); });   /* 바탕의 아래 끝은 이웃과 같은 스프링으로 늘고 줆 */
/* 메뉴. v: 0 = 블록의 가장자리, 1 = 다 펼침. 면은 처음부터 불투명해서 뒤의 글이 비치지 않는다 */
const mm = mix(v => { const q = K.calm ? 1 : Math.max(0, Math.min(1, v)), h = face.offsetHeight, c = h * (1 - q); if (!K.calm) mn.style.opacity = S(0, .08, q); mn.style.transform = q < 1 ? `translateY(${(up ? 8 : -8) * (1 - q)}px)` : ''; face.style.clipPath = q < 1 ? `inset(${up ? c : 0}px ${L(48, 0, q)}px ${up ? 0 : c}px 0 round 24px)` : ''; rows.forEach((e, i) => { const n = up ? rows.length - 1 - i : i; e.style.opacity = S(.2 + n * .1, .6 + n * .1, q); }); });
const mark = (k, f = 'set') => rows.forEach(e => { const on = e.dataset.k === k; e.setAttribute('role', 'menuitemradio'); e.setAttribute('aria-checked', String(on)); K[f](e.lastElementChild, { o: on ? 1 : 0 }, 'fast'); }); mark('text');
const close = () => { if (!cur) return; const b = cur; cur = null; mn.inert = true; b.removeAttribute('data-anchor'); K.to(K.$('.hl', b), { o: 0 }, 'base'); Promise.all([K.calm && K.to(mn, { o: 0 }, 'fast'), mm.to(0, [1, 1500])]).then(() => { if (!cur) mn.style.visibility = 'hidden'; }); };
const open = b => { if (cur === b) { close(); return; } close(); cur = b; if (own !== b) mm.set(0); own = b; const h = mn.offsetHeight, y = b.offsetTop + b.offsetHeight + 16; up = y + h > sc.scrollTop + sc.clientHeight - 8;
 b.setAttribute('data-anchor', ''); mark(b.dataset.kind); mn.style.top = (up ? b.offsetTop - 16 - h : y) + 'px'; mn.style.visibility = 'visible'; mn.inert = false; if (K.calm) { K.set(mn, { o: 0 }); K.to(mn, { o: 1 }, 'fast'); } mm.to(1, [1, 620]); K.to(K.$('.hl', b), { o: 1 }, 'fast'); K.say('누른 블록에서 메뉴가 펼쳐짐'); };
const turn = (b, k) => { const was = b.dataset.kind; if (was === k) return; const h0 = b.offsetHeight - b.grow * (1 - b.mx.v); const W = K.$$('.wd', b), a = W.map(e => ({ ...K.box(e), f: FS[was] * K.get(e).s, d: K.vel(e) })), below = [...sc.children].filter(e => e !== mn && e.compareDocumentPosition(b) & 2);
 K.flip(below, () => { b.dataset.kind = k; }, 'base'); b.grow = b.offsetHeight - h0; b.mx.set(0); b.mx.to(1, 'base'); W.forEach(e => K.set(e, { x: 0, y: 0, s: 1 }));
 const to = W.map(e => K.box(e)); W.forEach((e, i) => { const n = to[i], q = a[i]; if (Math.abs(q.x - n.x) < 90) { K.set(e, { x: q.x - n.x, y: q.cy - n.cy, s: q.f / FS[k] }); K.to(e, { x: 0, y: 0, s: 1, o: 1 }, 'base', { x: q.d.x, y: q.d.y }); } else { K.set(e, { o: 0 }); K.after(80, () => K.to(e, { o: 1 }, 'fast')); } });   /* 줄이 바뀐 낱말은 가로질러 날지 않고 새 자리에서 나타남 */
 const on = (q, v, more = {}) => K.to(K.$(q, b), { o: v ? 1 : 0, ...more }, 'base'); on('.cb', k === 'call'); K.after(k === 'call' ? 110 : 0, () => { const c = b.dataset.kind === 'call'; ['.ci', '.ct'].forEach(q => K[K.calm && !c ? 'set' : 'to'](K.$(q, b), { o: c ? 1 : 0 }, c ? 'base' : [1, 6000])); }); on('.qb', k === 'quote', { sy: k === 'quote' ? 1 : .2 }); };
K.$$('.tb').forEach(b => { K.on(b, 'click', e => { e.stopPropagation(); open(b); }); K.on(b, 'keydown', e => { if (e.key === 'Enter') open(b); }); });
rows.forEach(e => K.on(e, 'click', q => { q.stopPropagation(); if (!cur) return; const b = cur; mark(e.dataset.k, 'to'); K.buzz(); turn(b, e.dataset.k); K.say('글은 그대로, 크기와 자리만 이어서 바뀜', '종류만 바로 바뀜'); close(); }));
K.on(mn, 'click', e => { e.stopPropagation(); const r = rows.find(q => { const b = q.getBoundingClientRect(); return e.clientY >= b.top && e.clientY < b.bottom; }); if (r) r.click(); });   /* 아직 덜 펼쳐진 줄을 먼저 눌러도 그 줄이 눌린다 */
K.on(stage, 'click', close); K.on(document, 'keydown', e => { if (e.key === 'Escape') close(); });
"""
TN_DEMO = r"""
const b = K.$$('.tb'), k = n => K.$(`.mn [data-k=${n}]`), go = async (e, n, ms = 900) => { await D.tap(e); await D.wait(320); D.mark(n); await D.tap(k(n)); await D.wait(ms); };
await D.wait(300); await go(b[0], 'h1'); await go(b[1], 'quote'); await go(b[1], 'call', 1000); await go(b[1], 'text');
"""
# ── 3 블록 추가 ─────────────────────────────────────────
TOOLS = (("plus", "블록"), ("link", "링크"), ("note", "각주"), ("text", "전환"), ("down", "닫기"))
def tool(i, t): return I(i, 20) + f'<span style="font-size: 13px; line-height: 18px">{t}</span>'
TB = "flex: 1 1 0; height: 56px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px"
def ghost(t, st=""): return f'<p style="margin: 0; font-size: 17px; line-height: 28px; color: var(--sub); {st}"><i class="crt"></i>{t}</p>'
BOX = "background: var(--fill); border-radius: 24px; "
NEW = {   # 새로 생긴 빈 블록. 모양은 「위키 페이지」 규격 그대로. .ic는 고른 칸의 아이콘이 가서 앉을 자리, .fd는 앉은 뒤에 나타날 글
 "text": lambda: ghost("내용 입력"), "h1": lambda: ghost("제목 1", "font-size: 22px; line-height: 29px; font-weight: 700"), "h2": lambda: ghost("제목 2", "font-weight: 700"),
 "quote": lambda: row('<span style="width: 3px; align-self: stretch; border-radius: 2px; background: var(--on); flex: none"></span>' + ghost("인용"), 12),
 "call": lambda: row(f'<span class="ic">{I("call", 20, "sub", "margin-top: 4px; ")}</span>' + col('<b style="font-size: 15px; line-height: 22px; font-weight: 600">메모</b>' + ghost("내용 입력", "font-size: 15px; line-height: 24px"), 2, "flex: 1 1 0").replace("<div style", '<div class="fd" style', 1), 12, "align-items: flex-start; padding: 16px 20px; " + BOX),
 "image": lambda: f'<div style="height: 120px; {BOX}display: flex; align-items: center; justify-content: center"><span class="ic">{I("image", 28, "sub")}</span></div>',
 "graph": lambda: f'<div style="position: relative; height: 96px; border-radius: 24px; background: var(--side); overflow: hidden"><div class="fd">' + s.nodes(427, 96, {"무진": (96, 48, "선장", ""), "하늬": (330, 48, "견습 항해사", "")}, [("무진", "하늬", "스승")], "") + "</div></div>",
 "color": lambda: row('<span style="width: 40px; height: 40px; border-radius: 20px; background: var(--press); flex: none"></span>' + ghost("색 이름", "font-size: 15px; line-height: 22px"), 12)}
def ad_html():
    foot = '<footer class="cmp" style="flex: none; padding: 4px 8px; display: flex; justify-content: space-between">' + "".join(btn(tool(i, t), TB, extra=' class="add"' if j == 0 else ' class="etc"') for j, (i, t) in enumerate(TOOLS)) + "</footer>"
    nb = lambda k: f'<div class="nb" data-k="{k}" style="flex: none">{NEW[k]()}</div>'
    grid = '<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px">' + "".join(btn(I(i, 22) + f'<span style="font-size: 13px; line-height: 18px">{t}</span>', "height: 80px; border-radius: 16px; background: var(--fill); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px", extra=f' class="tile" data-k="{k}"') for (i, t), k in zip(x.BLK, NEW)) + "</div>"
    sh = f'<div class="dim" style="position: absolute; inset: 0; background: #00000066"></div><section class="sh" role="dialog" aria-label="블록 추가" inert style="position: absolute; left: 0; right: 0; bottom: 0; background: var(--sheet)"><div class="shin" style="box-sizing: border-box; padding: 8px 24px 24px"><div style="width: 36px; height: 4px; border-radius: 2px; background: var(--edge); margin: 0 auto 12px"></div>' + col(row(h1("블록 추가", 22), 0) + grid, 12) + f'</div><div class="shb" aria-hidden="true" style="position: absolute; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px">{tool(*TOOLS[0])}</div></section>'
    return s.main(s.cbar("하늬", ACT()) + scroll(h2("소개") + para(s.INTRO, "flex: none") + nb("text") + RELS() + SEEN(), cls="list", st="position: relative") + foot) + sh + '<div class="tps" style="display: none">' + "".join(nb(k) for k in NEW) + "</div>"
AD_CSS = """
.crt{display:none;width:2px;height:20px;background:var(--accent);vertical-align:-4px;margin:0 1px 0 -3px}.list .nb.now .crt{display:inline-block}.nb .ic{display:block}
.list>.h2:first-child{border-color:transparent}.sh,.dim{visibility:hidden}.shb{pointer-events:none}.tile,.add{touch-action:none}
.fly{position:absolute;left:0;top:0}.fly i{position:absolute;inset:0;background:var(--fill)}.fly svg{position:absolute;left:0;top:0;transform-origin:0 0;color:var(--sub)}
"""
AD = MIX + r"""
const sc = K.$('.list'), sh = K.$('.sh'), inn = K.$('.shin'), shb = K.$('.shb'), dim = K.$('.dim'), add = K.$('.add'), W = stage.offsetWidth, H = stage.offsetHeight; let here = K.$('.list .nb'), G = null, on = false; here.classList.add('now');
/* 시트는 버튼의 네모에서 시작해 제 크기까지 펼쳐진다. v: 0 = 버튼, 1 = 시트 */
const mx = mix(v => { if (!G) return; const q = Math.max(0, Math.min(1, v)), r = L(16, 28, q), z = L(16, 0, q); sh.style.clipPath = `inset(${L(G.t, 0, v)}px ${L(G.r, 0, q)}px ${L(G.b, 0, q)}px ${L(G.l, 0, q)}px round ${r}px ${r}px ${z}px ${z}px)`; dim.style.opacity = q; inn.style.opacity = S(.12, .5, q); shb.style.opacity = 1 - S(0, .25, q); });   /* 버튼의 글과 시트의 글이 맞물려, 가운데에 빈 면이 보이지 않음 */
const show = () => { if (on) return; on = true; dim.style.pointerEvents = ''; const b = K.box(add), y = H - sh.offsetHeight; G = { t: b.y - y, l: b.x, r: W - b.r, b: H - b.b }; Object.assign(shb.style, { left: b.x + 'px', top: G.t + 'px', width: b.w + 'px', height: b.h + 'px' }); sh.style.visibility = dim.style.visibility = 'visible'; sh.inert = false; K.say('버튼이 그 자리에서 시트로 펼쳐짐', '시트 열림');
 mx.to(1, [.95, 420]); if (K.calm) [sh, dim].forEach(e => { K.set(e, { o: 0 }); K.to(e, { o: 1 }, 'base'); }); };
const hide = vel => { if (!on) return; on = false; sh.inert = true; dim.style.pointerEvents = 'none'; /* 접히는 도중에도 막대가 눌린다 */ const end = ok => { if (ok && !on) { sh.style.visibility = dim.style.visibility = 'hidden'; K.set(sh, { o: 1 }); } }; if (K.calm) K.set(dim, { o: Math.max(0, Math.min(1, mx.v)) }); K.calm ? Promise.all([sh, dim].map(e => K.to(e, { o: 0 }, 'base'))).then(() => { if (!on) mx.set(0); end(true); }) : mx.to(0, 'base', vel).then(end); };
const drop = tile => { const k = tile.dataset.k, T = K.box(tile), old = tile.firstElementChild, i0 = K.box(old), nb = K.$(`.tps [data-k=${k}]`).cloneNode(true), rep = here.dataset.k === 'text', was = here; hide(); K.buzz();
 K.flip([...sc.children].filter(e => !(rep && e === was)), () => { was.classList.remove('now'); rep ? was.replaceWith(nb) : was.after(nb); const more = nb.offsetTop + nb.offsetHeight + 16 - sc.scrollTop - sc.clientHeight; if (more > 0) sc.scrollTop += more; }, 'shift');
 here = nb; nb.classList.add('now'); const N = K.box(nb), box = ['call', 'image', 'graph'].includes(k), slot = K.$('.ic svg', nb), i1 = slot && K.box(slot), fd = K.$$('.fd', nb), fly = document.createElement('div'), bg = document.createElement('i'), ic = old.cloneNode(true); fly.className = 'fly'; fly.append(bg, ic); K.over.appendChild(fly); if (box) nb.style.visibility = 'hidden'; fd.forEach(e => K.set(e, { o: 0 }));
 const p = mix(v => { const q = Math.min(1, v), x = L(T.x, N.x, v), y = L(T.y, N.y, v); Object.assign(fly.style, { transform: `translate(${x}px,${y}px)`, width: L(T.w, N.w, q) + 'px', height: L(T.h, N.h, q) + 'px' }); bg.style.borderRadius = L(16, box ? 24 : 12, q) + 'px'; if (!box) { bg.style.opacity = 1 - S(.4, .9, q); nb.style.opacity = S(.55, 1, q); }
  const f = i1 ? L(i0.x, i1.x, v) : i0.x - T.x + x, g = i1 ? L(i0.y, i1.y, v) : L(i0.cy - T.cy, 0, q) + y + L(T.h, N.h, q) / 2 - i0.h / 2; ic.style.transform = `translate(${f - x}px,${g - y}px) scale(${i1 ? L(1, i1.w / i0.w, q) : 1})`; ic.style.opacity = i1 ? 1 : 1 - S(.2, .6, q); });
 p.to(1, [.92, 460]).then(() => { fly.remove(); nb.style.visibility = nb.style.opacity = ''; fd.forEach(e => K.to(e, { o: 1 }, 'base')); K.say('커서 자리에 생김 · 커서는 새 블록 안으로'); }); };
K.on(add, 'click', show); K.on(dim, 'click', () => hide()); K.$$('.tile').forEach(e => K.on(e, 'click', () => on && drop(e))); K.$$('.etc').forEach(e => K.on(e, 'click', () => K.say('이 시안에서는 블록만 열림')));
K.on(document, 'keydown', e => { if (e.key === 'Escape' && !K.active) hide(); }); let v0 = 1;
K.drag(sh, { axis: 'y', slop: 6, start: () => { v0 = mx.v; K.say('끄는 만큼 버튼으로 접힘'); }, move: g => mx.set(v0 - K.rub(g.dy, 0, 1e4, 24) / G.t), end: g => { const u = -g.vy / G.t; mx.v + K.toss(u) > .5 ? mx.to(1, 'base', u) : hide(u); }, cancel: () => mx.to(1, 'base') });
"""
AD_DEMO = r"""
const go = async (k, ms) => { await D.tap('.add'); await D.wait(650); await D.tap(`.sh [data-k=${k}]`); await D.wait(ms); };
await D.wait(300); await go('call', 1300); D.mark('콜아웃');
await D.tap('.add'); await D.wait(500); await D.go([238, 520], 300); await D.down(); await D.by(0, 90, 500); await D.wait(150); await D.by(0, 60, 160); await D.up(); await D.wait(700); D.mark('접음');
await go('quote', 1200);
"""
# ── 4 글자 서식 ─────────────────────────────────────────
def words(t): return f'<p style="margin: 0; font-size: 17px; line-height: 28px">' + "".join(f'<span class="w"><span class="g">{q}</span><span class="sp"> </span></span>' for q in t.split()) + "</p>"
def fm_html():
    S_ = lambda st: f'<span aria-hidden="true" style="font-size: 17px; line-height: 20px; {st}">가</span>'
    T = (("b", S_("font-weight: 800"), "굵게"), ("i", S_("font-style: italic"), "기울임"), ("s", S_("text-decoration: line-through"), "취소선"), ("p", I("eye", 20), "스포일러"), ("a", I("link", 20), "링크"))
    bar = '<div class="fb" role="toolbar" aria-label="글자 서식" inert style="position: absolute; left: 0; top: 0; display: flex; padding: 4px; border-radius: 20px; background: var(--menu); box-shadow: 0 4px 24px #0000002e">' + "".join(btn(i + f'<span style="font-size: 13px; line-height: 18px">{t}</span>', "width: 64px; height: 56px; border-radius: 16px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px", extra=f' data-f="{f}" aria-pressed="false"') for f, i, t in T) + "</div>"
    kb = '<i class="kb grab" aria-hidden="true"></i>' * 2
    return s.main(s.cbar("", ACT()) + scroll(s.person() + s.props(2) + h2("소개") + f'<div class="tx hold" style="flex: none; display: flex; flex-direction: column; gap: 12px">{words(s.INTRO)}{words("318년경 「여름별」이 떠나던 날 처음 배에 올랐다.")}</div>' + RELS() + SEEN() + kb + bar, cls="list", st="position: relative"))
FM_CSS = """
.w{display:inline-block;cursor:text}.sp{white-space:pre}.on:not(.end){background:var(--p1);box-shadow:1px 0 0 var(--p1)}.on.end{background:linear-gradient(var(--p1),var(--p1)) 0 0/calc(100% - var(--sp,4px)) 100% no-repeat}.f-b{font-weight:700}.f-i .g{font-style:italic}.f-s .g,.n-s .sp{text-decoration:line-through}.f-a .g,.n-a .sp{color:var(--link);text-decoration:underline;text-underline-offset:3px}.f-s.f-a .g{text-decoration:underline line-through}
.f-p .g{background:var(--on);color:var(--on);border-radius:4px}.n-p .g{border-radius:4px 0 0 4px}.f-p+.f-p .g{border-top-left-radius:0;border-bottom-left-radius:0}.n-p .sp{background:var(--on)}.on.f-p .g{color:var(--inv)}
.fb{visibility:hidden;z-index:4}.fb button{--q:0%;background:color-mix(in srgb,var(--on) var(--q),var(--menu))!important;color:color-mix(in srgb,var(--inv) var(--q),var(--on))!important}
.kb{position:absolute;left:0;top:0;width:48px;height:48px;visibility:hidden;z-index:3}.kb::before{content:"";position:absolute;left:23px;top:-10px;width:2px;height:30px;background:var(--accent)}.kb::after{content:"";position:absolute;left:18px;top:18px;width:12px;height:12px;border-radius:50%;background:var(--accent)}
"""
FM = MIX + r"""
const sc = K.$('.list'), tx = K.$('.tx'), fb = K.$('.fb'), kb = K.$$('.kb'), ws = K.$$('.w'), W = stage.offsetWidth, F = ['b', 'i', 's', 'p', 'a']; let an = -1, fo = -1, fk = kb[1], ak = kb[0], on = false, me = 0;
K.$$('button', fb).forEach(e => { e.mx = mix(v => e.style.setProperty('--q', Math.max(0, Math.min(1, v)) * 100 + '%')); });   /* 버튼의 색도 글과 같은 순간에 */
const at = i => { const e = ws[i], g = e.firstElementChild; return { l: e.offsetLeft, r: e.offsetLeft + g.offsetWidth, t: e.offsetTop, b: e.offsetTop + e.offsetHeight }; }, has = (e, f) => e.classList.contains('f-' + f), range = () => ws.slice(Math.min(an, fo), Math.max(an, fo) + 1);
const mark = () => { const a = Math.min(an, fo), b = Math.max(an, fo); ws.forEach((e, i) => { e.classList.toggle('on', on && i >= a && i <= b); e.classList.toggle('end', on && i === b); if (i === b) e.style.setProperty('--sp', e.lastElementChild.offsetWidth + 'px'); F.forEach(f => e.classList.toggle('n-' + f, has(e, f) && !!e.nextElementSibling && has(e.nextElementSibling, f))); }); K.$$('button', fb).forEach(e => { const v = on && range().every(q => has(q, e.dataset.f)); if (on) { e.setAttribute('aria-pressed', String(v)); e.mx.to(v ? 1 : 0, [1, 2400]); } }); };
/* 막대와 손잡이의 자리. 막대는 고른 글의 가운데 위, 자리가 없으면 아래 */
const place = (how, free) => { const a = Math.min(an, fo), b = Math.max(an, fo), A = at(a), B = at(b), all = range().map((_, i) => at(a + i)), l = Math.min(...all.map(q => q.l)), r = Math.max(...all.map(q => q.r)), w = fb.offsetWidth, h = fb.offsetHeight, x = Math.max(8, Math.min(W - 8 - w, (l + r) / 2 - w / 2)); let y = A.t - 12 - h; const low = y < sc.scrollTop + 8; if (low) y = B.b + 28;
 const P = (i, first) => { const q = at(i); return { x: (first ? q.l - 1 : q.r + 1) - 24, y: q.b - 18 }; }, pf = P(fo, fo < an), pa = P(an, fo >= an); if (free != null) { K.set(fk, { x: free - 24 }); delete pf.x; } K[how](fk, pf, 'fast'); K[how](ak, pa, 'fast'); fb.style.transformOrigin = `${(l + r) / 2 - x}px ${low ? 0 : 100}%`; return { x, y, low }; };
const pick = (a, f, free) => { const same = on && a === an && f === fo; an = a; fo = f; if (!on) { on = true; me++; mark(); const q = place('set', free); [fb, ...kb].forEach(e => { e.style.visibility = 'visible'; e.inert = false; }); K.set(fb, { x: q.x, y: q.y + (q.low ? -16 : 16), s: .9, o: 0 }); K.to(fb, { y: q.y, s: 1 }, 'base'); K.to(fb, { o: 1 }, [1, 3600]); /* 뒤의 글이 비쳐 겹치지 않게 면은 빨리 찬다 */ kb.forEach(e => { K.set(e, { o: 0 }); K.to(e, { o: 1 }, 'fast'); }); return; } if (same && free == null) return; mark(); const q = place('to', free); K.to(fb, { x: q.x, y: q.y }, 'base'); };
const clear = () => { if (!on) return; on = false; const id = ++me; mark(); [fb, ...kb].forEach(e => { e.inert = true; }); K.to(fb, { s: .94, y: K.get(fb).y + 8 }, 'fast'); K.to(fb, { o: 0 }, [1, 3600]); Promise.all(kb.map(e => K.to(e, { o: 0 }, 'fast'))).then(() => K.wait(60)).then(() => { if (id === me) [fb, ...kb].forEach(e => { e.style.visibility = 'hidden'; }); }); K.say('막대가 글 속으로 가라앉음'); };
const near = (x, y) => { const q = K.box(sc), X = x - q.x, Y = y - q.y + sc.scrollTop; let m = 1e9, n = 0; ws.forEach((_, i) => { const c = at(i), d = Math.max(c.t - Y, 0, Y - c.b) * 20 + Math.max(c.l - X, 0, X - c.r); if (d < m) { m = d; n = i; } }); return n; };
const reach = n => { if (n !== fo) K.buzz(); };
K.drag(tx, { from: '.w', hold: true, start: g => { const i = ws.indexOf(g.el); if (on) { on = false; } fk = kb[1]; ak = kb[0]; K.buzz(); pick(i, i); K.say('고른 글 위로 막대가 솟음', '막대가 나타남'); }, move: g => { const n = near(g.x, g.y); reach(n); pick(an, n); }, end: () => {}, cancel: clear });
K.drag(sc, { from: '.kb', slop: 1, start: g => { if (g.el !== fk) { fk = g.el; ak = kb.find(e => e !== fk); [an, fo] = [fo, an]; } g.off = g.x - (K.get(fk).x + 24); K.say('범위를 바꾸면 막대가 가운데로 따라옴', '막대가 따라옴'); }, move: g => { const n = near(g.x - g.off, g.y - 24); reach(n); pick(an, n, Math.max(at(n).l - 12, Math.min(at(n).r + 12, g.x - g.off))); }, end: () => { place('to'); }, cancel: () => { place('to'); } });
K.$$('button', fb).forEach(e => K.on(e, 'click', q => { q.stopPropagation(); if (!on) return; const f = e.dataset.f, sel = range(), v = !sel.every(z => has(z, f)), a = ws.map(z => ({ x: z.offsetLeft + K.get(z).x, y: z.offsetTop })), low = [...sc.children].filter(z => z !== fb && !kb.includes(z) && tx.compareDocumentPosition(z) & 4); K.buzz();
 K.flip(low, () => { sel.forEach(z => z.classList.toggle('f-' + f, v)); mark(); }, 'shift'); ws.forEach((z, i) => { const d = a[i].x - z.offsetLeft; if (z.offsetTop !== a[i].y) { K.set(z, { x: 0, o: 0 }); K.to(z, { o: 1 }, 'base'); } else if (Math.abs(d) > .3) { K.set(z, { x: d }); K.to(z, { x: 0 }, 'fast'); } });
 const p = place('to'); K.to(fb, { x: p.x, y: p.y }, 'base'); K.say(v ? '버튼 색과 글이 함께 바뀜' : '다시 누르면 함께 풀림'); }));
K.on(stage, 'click', clear); K.on(document, 'keydown', e => { if (e.key === 'Escape' && !K.active) clear(); });
"""
FM_DEMO = r"""
const b = f => K.$(`.fb [data-f=${f}]`), wd = q => K.$$('.w').find(e => e.textContent.startsWith(q)), kb = i => K.$$('.kb')[i], to = (q, r) => { const c = K.box(wd(q).firstElementChild); return [r ? c.r - 4 : c.x + 4, c.b + 6]; };
await D.wait(300); D.say('글을 꾹 눌러 고르기'); await D.hold(wd('처음')); await D.wait(200); await D.move(wd('배에'), 450); await D.up(); await D.wait(400);
await D.tap(b('b')); D.mark('굵게'); await D.wait(650);
await D.down(kb(0)); await D.move(to('「여름별」이'), 900); await D.wait(150); await D.up(); D.mark('넓힘'); await D.wait(400);
await D.tap(b('s')); await D.wait(600); await D.tap(b('s')); await D.wait(400);
await D.down(kb(0)); await D.move(to('올랐다'), 1000); await D.wait(150); await D.up(); D.mark('넘어감'); await D.wait(500); await D.tap([240, 700]); await D.wait(500);
"""
# ── 5 속성 ──────────────────────────────────────────────
KNOWN = ["등불조합", "밀수선단", "북항", "안개해", "여름별", "하늬", "무진", "라온", "미르"]   # 이 이름이면 페이지 링크로 앉는다
PC = "width: 4.8em; flex: none; color: var(--sub); font-size: 15px"
def pr(k, v): return f'<div class="pr" role="button" tabindex="0" style="flex: none; display: flex; align-items: center; gap: 12px; min-height: 40px"><span class="k" style="{PC}">{k}</span><span class="v" style="font-size: 15px">{v}</span></div>'
def pp_html():
    have = "".join(pr(k, lk(v) if v in KNOWN else v) for k, v in s.PROPS)
    more_ = "".join(item(I(i, 20, "sub"), t, "", n, h=48).replace("<button", f'<button data-k="{t}"', 1).replace('class="it"', 'class="it sg"', 1) for i, t, n in (("text", "별명", "3"), ("time", "생일", "2"), ("pin", "사는 곳", "2"), ("link", "스승", "1")))
    # 버튼과 판은 같은 자리의 하나. 판의 첫 줄이 곧 버튼이고, 나머지가 그 아래로 펼쳐진다
    pan = f'<div class="pan" style="position: relative; height: 48px; flex: none"><section class="ps" aria-label="속성 추가" style="position: absolute; left: -16px; top: 0; width: 320px; z-index: 3; overflow: hidden; border-radius: 24px"><button type="button" class="ab" aria-expanded="false" style="{B}height: 48px; {pad(20, 1)}border-radius: 24px; color: var(--sub); font-size: 15px; display: flex; align-items: center; gap: 8px"><span class="pl" style="display: block">{I("plus", 20)}</span><span>속성 추가</span></button><div class="pb" inert style="padding: 4px 24px 8px; box-sizing: border-box">' + row(s.field("속성 이름", id="pa"), 0) + col(sub("이 프로젝트에서 쓰는 속성") + more_, 0, "margin-top: 12px") + "</div></section></div>"
    ed = '<div class="ed" style="position: absolute; left: 88px; top: 0; height: 48px; box-sizing: border-box; box-shadow: inset 0 0 0 2px var(--accent); border-radius: 24px; background: var(--bg); overflow: hidden"><input class="in" aria-label="속성 값" autocomplete="off" style="border: 0; background: transparent; color: var(--on); font: inherit; font-size: 15px; line-height: 22px; height: 48px; padding: 0 20px; width: 363px; box-sizing: border-box; outline: 0; display: block"></div>'
    return s.main(s.cbar("", ACT()) + scroll(s.person() + f'<div class="pt" style="flex: none">{have}</div>' + pan + col(h2("소개") + para(s.INTRO), st="flex: none") + RELS() + SEEN() + ed, cls="list", st="position: relative"))
PP_CSS = """
.pr{outline:0;cursor:text}.pan{z-index:3}.ed{visibility:hidden;z-index:2}.pb{visibility:hidden}.pl{transform-origin:50% 50%}.gl{position:absolute;color:var(--sub);font-size:15px;line-height:22px;white-space:nowrap}
.ps::before{content:"";position:absolute;inset:0;border-radius:24px;background:var(--menu);opacity:var(--q,0);z-index:-1}
"""
PP = MIX + r"""
const sc = K.$('.list'), pt = K.$('.pt'), ed = K.$('.ed'), inp = K.$('.in'), pan = K.$('.pan'), ps = K.$('.ps'), ab = K.$('.ab'), pb = K.$('.pb'), pl = K.$('.pl'), nm = K.$('.pb input'), known = KNOWN_; let cur = null, open = false, w0 = 60;
const text = r => K.$('.v', r).textContent, wide = q => { const c = document.createElement('span'); c.className = 'gl'; c.style.visibility = 'hidden'; c.textContent = q; sc.appendChild(c); const w = c.offsetWidth; c.remove(); return w; };
/* 값 칸. 글은 제자리에 있고 테두리만 글의 폭에서 줄 끝까지 열린다 */
const ex = mix(v => { ed.style.width = L(w0, 363, v) + 'px'; if (!K.calm) ed.style.opacity = S(0, .2, v); }), edit = r => { if (cur === r) return; commit(); cur = r; const none = r.classList.contains('nil'), q = none ? '' : text(r); inp.value = q; inp.placeholder = '비어 있음'; inp.setAttribute('aria-label', K.$('.k', r).textContent + ' 값'); w0 = Math.max(48, wide(q || '비어 있음') + 40); ed.style.top = r.offsetTop + r.offsetHeight / 2 - 24 + 'px'; ed.style.visibility = 'visible'; K.$('.v', r).style.visibility = 'hidden'; ex.set(0); if (K.calm) { K.set(ed, { o: 0 }); K.to(ed, { o: 1 }); } ex.to(1, 'base'); inp.focus({ preventScroll: true }); inp.setSelectionRange(q.length, q.length); K.say('값 칸이 그 자리에서 입력으로 열림'); };
const put = (r, q) => { const v = K.$('.v', r); v.textContent = ''; r.classList.toggle('nil', !q); if (!q) { v.textContent = '비어 있음'; v.style.color = 'var(--sub)'; return; } v.style.color = ''; if (known.includes(q)) { const a = document.createElement('a'); a.href = '#'; a.textContent = q; v.appendChild(a); } else v.textContent = q; };
const commit = (keep = true) => { if (!cur) return; const r = cur; cur = null; const q = keep ? inp.value.trim() : r.classList.contains('nil') ? '' : text(r); put(r, q); w0 = Math.max(48, wide(q || '비어 있음') + 40); inp.blur(); inp.value = q; ex.to(0, 'base').then(ok => { if (ok && !cur) ed.style.visibility = 'hidden'; }); K.after(K.calm ? 0 : 110, () => { if (cur !== r) K.$('.v', r).style.visibility = ''; }); K.say(keep ? '글의 폭으로 다시 닫힘' : '취소 · 원래 값 그대로', keep ? '값 바뀜' : '취소'); };
/* 추가 판. v: 0 = 버튼, 1 = 판 */
let bw = ab.offsetWidth, dusk = .35 /* 판의 글이 다 꺼지는 자리 */; const full = () => 48 + pb.offsetHeight, px = mix(v => { const q = Math.max(0, Math.min(1, v)); ps.style.width = L(bw, 320, v) + 'px'; ps.style.height = L(48, full(), v) + 'px'; ps.style.setProperty('--q', S(0, .15, q)); ps.style.boxShadow = `0 4px 24px rgba(0,0,0,${.18 * q})`; if (!K.calm) pb.style.opacity = S(dusk, .95, q); });
const swing = (v, vel) => { open = v; ab.setAttribute('aria-expanded', String(v)); pb.inert = !v; K.to(pl, { r: v ? 45 : 0 }, 'base'); if (v) { dusk = .35; bw = ab.offsetWidth; pb.style.visibility = 'visible'; nm.value = ''; if (K.calm) { K.set(pb, { o: 0 }); K.to(pb, { o: 1 }); } } px.to(v ? 1 : 0, v ? [.95, 520] : 'base').then(ok => { if (ok && !open) pb.style.visibility = 'hidden'; }); };
const append = (name, from) => { const r = pt.lastElementChild.cloneNode(true), k = K.$('.k', r); r.style.transform = ''; k.textContent = name; r.classList.add('nil'); put(r, ''); K.$('.v', r).style.visibility = 'hidden'; const low = [...sc.children].filter(e => e !== ed && e !== pt && pt.compareDocumentPosition(e) & 4); dusk = .85; /* 고른 이름이 지나갈 길의 글이 먼저 비켜 줌 */ swing(false); K.buzz();
 K.flip(low, () => { pt.appendChild(r); }, 'shift'); wire(r); const z = K.box(k), f = from ? K.box(from) : z, g = document.createElement('span'); g.className = 'gl'; g.textContent = name; g.style.left = z.x + 'px'; g.style.top = z.cy - 11 + 'px'; K.over.appendChild(g); k.style.opacity = 0; if (from && from !== nm) from.style.visibility = 'hidden'; K.set(g, { x: f.x - z.x, y: f.cy - z.cy }); K.say('고른 이름이 표의 끝에 앉음');
 K.to(ab, { o: .12 }, 'fast'); /* 이름이 버튼을 지나는 동안만 버튼의 글이 비켜 줌 */ const past = K.every(() => { if (K.get(g).y < 30) { past(); K.to(ab, { o: 1 }, 'base'); } }); K.to(g, { x: 0, y: 0 }, [.9, 420]).then(() => { g.remove(); k.style.opacity = ''; if (open) K.$('.v', r).style.visibility = ''; else edit(r); }); };
const wire = r => { K.on(r, 'click', e => { e.preventDefault(); e.stopPropagation(); if (open) { swing(false); return; } edit(r); }); K.on(r, 'keydown', e => { if (e.key === 'Enter' && e.target === r) edit(r); }); };
K.$$('.pr').forEach(wire); K.on(ab, 'click', e => { e.stopPropagation(); commit(); swing(!open); K.say(open ? '버튼이 그 자리에서 판으로 펼쳐짐' : '판이 버튼으로 돌아감'); }); K.on(ps, 'click', e => e.stopPropagation()); K.on(ed, 'click', e => e.stopPropagation());
K.$$('.sg').forEach(b => K.on(b, 'click', () => { if (!open) return; const sp = K.$$('span', b).find(e => !e.children.length && e.textContent === b.dataset.k); append(b.dataset.k, sp); K.after(300, () => b.remove()); }));
K.on(inp, 'keydown', e => { if (e.isComposing) return; if (e.key === 'Enter') { e.preventDefault(); commit(); } if (e.key === 'Escape') { e.stopPropagation(); commit(false); } }); K.on(nm, 'keydown', e => { if (e.key === 'Enter' && !e.isComposing && nm.value.trim()) append(nm.value.trim(), nm); });
K.on(stage, 'click', () => { commit(); if (open) swing(false); }); K.on(document, 'keydown', e => { if (e.key === 'Escape' && open) swing(false); });
"""
PP = PP.replace("KNOWN_", json.dumps(KNOWN, ensure_ascii=False))
PP_DEMO = r"""
const inp = K.$('.in'), type = async (q, ms = 90) => { for (const c of q) { inp.value += c; await D.wait(ms); } }, key = k => inp.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true })), at = r => { const b = K.box(K.$('.v', r)); return [b.x + 24, b.cy]; };
const rs = K.$$('.pr'); await D.wait(300); await D.tap(at(rs[3])); await D.wait(500); inp.value = '1'; await D.wait(140); await type('8'); await D.wait(300); key('Enter'); D.mark('닫힘'); await D.wait(700);
await D.tap('.ab'); await D.wait(650); D.mark('판'); await D.tap('.sg[data-k=별명]'); await D.wait(900); D.mark('앉음'); await type('막내 항해사', 80); await D.wait(300); key('Enter'); await D.wait(800);
await D.tap(at(rs[0])); await D.wait(450); inp.value = '항해사'; await D.wait(450); key('Escape'); D.mark('취소'); await D.wait(600);
"""
# ── 6 프로필 자르기 ─────────────────────────────────────
PIC = """<svg class="pt0" aria-hidden="true" viewBox="0 0 480 600" width="480" height="600" style="display: block"><path fill="#AEB7D2" d="M0 0h480v600H0z"/><path fill="#BEC6DC" d="M0 214c110-34 190 26 300-6 80-22 130-10 180 4v182H0z"/><path fill="#7482A8" d="M0 392h480v208H0z"/><path fill="#8995B8" d="M0 392h480v16c-130 14-300-12-480 8z"/>
<path fill="#3A4366" d="M356 390h92l-14 24h-66zM394 304h12v88h-12zM386 276h28l-4-12h-20z"/><path fill="#FFD9A0" d="M388 278h24v26h-24z"/><circle cx="134" cy="500" r="92" fill="#FFCF94" opacity=".2"/>
<path fill="#2A3050" d="M108 600c2-122 40-196 96-216h72c56 20 94 94 96 216z"/><path fill="#7561B0" d="M282 392c28 32 38 74 32 118l-32-6c4-38-4-70-24-92z"/><path fill="#8A74C4" d="M190 366c30 20 70 20 100 0l12 38c-36 28-88 28-124 0z"/><path fill="#E2CBBD" d="M212 320h56v58h-56z"/><path fill="#1C2036" d="M176 262c0-44 26-72 64-72s64 28 64 72c0 30 4 58 14 80-20 14-46 20-78 20s-58-6-78-20c10-22 14-50 14-80z"/><path fill="#EEF1F8" d="M160 214c0-34 34-56 80-56s80 22 80 56c0 8-6 12-14 12H174c-8 0-14-4-14-12z"/><path fill="#3A4366" d="M170 214h140v24H170z"/>
<path fill="none" stroke="#1C2036" stroke-width="6" d="M118 466v-10a16 16 0 0 1 32 0v10"/><rect x="108" y="470" width="52" height="66" rx="10" fill="#FFCF94"/><path fill="#1C2036" d="M102 462h64v12h-64zM102 530h64v12h-64z"/></svg>"""
def cr_html():
    a = s.main(s.cbar("프로필 자르기") + f'<div data-free class="pic" style="position: relative; flex: 1 1 0; min-height: 0; overflow: hidden; background: var(--press)"><div class="im">{PIC}</div><i class="rim"></i></div>'
        + f'<footer class="cmp" style="flex: none; padding: 16px 24px; display: flex; gap: 8px">{second("취소", st="flex: 1 1 0").replace("<button", """<button class="no" """, 1)}{primary("완료", st="flex: 1 1 0").replace("<button", """<button class="ok" """, 1)}</footer>')
    head = row(f'<div class="fw" style="position: relative; width: 48px; height: 48px; flex: none">{face("하늬", 48)}<button type="button" class="fc" aria-label="프로필 변경" style="{B}position: absolute; left: 0; top: 0; width: 48px; height: 48px; border-radius: 50%; overflow: hidden"></button></div>' + col(h1("하늬") + sub("인물"), 0), 16)
    b = s.main(s.cbar("", ACT()) + scroll(head + s.props() + col(h2("소개") + para(s.INTRO), st="flex: none") + RELS() + SEEN()))
    return f'<div class="pg" data-pg="a">{a}</div><div class="pg" data-pg="b" inert style="visibility: hidden">{b}</div>'
CR_CSS = """
.pg{position:absolute;inset:0;display:flex}.pic{touch-action:none;cursor:grab}.im{position:absolute;left:-2.5px;top:3.5px;width:480px;height:600px}.rim{position:absolute;left:48px;top:114px;width:379px;height:379px;border-radius:50%;box-shadow:0 0 0 999px #00000099,inset 0 0 0 2px #FFFFFF;pointer-events:none}.rim.off{background:#00000099;box-shadow:0 0 0 999px #00000099}
.cut{position:absolute;left:0;top:0;width:379px;height:379px;border-radius:50%;overflow:hidden;transform-origin:50% 50%}.cut .im{left:-50.5px;top:-110.5px}
"""
CR = MIX + r"""
const A = K.$('[data-pg=a]'), B = K.$('[data-pg=b]'), pic = K.$('.pic'), im = K.$('.im', pic), fc = K.$('.fc'), D = 379, MIN = D / 480, MAX = 3; let pts = new Map(), base = null, was = null, goal = { x: 0, y: 0, s: 1 }, hist = [], shot = false, cut = null, side = 0; K.set(B, { o: 0 });
const lim = k => [Math.max(0, (480 * k - D) / 2), Math.max(0, (600 * k - D) / 2)], cl = (v, l) => Math.max(-l, Math.min(l, v)), clock = id => id === 77 || id === 78 ? K.t : performance.now();
const P = e => { const r = stage.getBoundingClientRect(), z = r.width / stage.offsetWidth || 1, c = K.box(pic); return { x: (e.clientX - r.left) / z - c.cx, y: (e.clientY - r.top) / z - c.cy }; };   /* 틀의 가운데가 0 */
const mid = () => { const q = [...pts.values()], a = q[0], b = q[1] || a; return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, d: Math.hypot(a.x - b.x, a.y - b.y) }; };
const grab = () => { const g = K.get(im), [lx, ly] = lim(g.s); K.set(im, { x: g.x, y: g.y, s: g.s }); /* 돌아가던 그림을 잡으면 그 자리에 선다 */ base = { ...g, m: mid(), ex: Math.max(0, Math.abs(g.x) - lx), ey: Math.max(0, Math.abs(g.y) - ly) }; hist = []; };
const move = t => { const m = mid(), k = pts.size > 1 ? K.rub(base.s * m.d / Math.max(24, base.m.d), MIN, MAX, .5) : base.s, f = k / base.s, [lx, ly] = lim(k), X = lx + base.ex, Y = ly + base.ey; K.set(im, { x: K.rub(m.x - (base.m.x - base.x) * f, -X, X, 110), y: K.rub(m.y - (base.m.y - base.y) * f, -Y, Y, 110), s: k }); hist.push([t, m.x, m.y]); while (hist.length > 2 && t - hist[0][0] > 90) hist.shift(); };
const rest = (vx, vy) => { const g = K.get(im), k = Math.max(MIN, Math.min(MAX, g.s)), [lx, ly] = lim(k), far = Math.abs(g.x) > lim(g.s)[0] + 1 || Math.abs(g.y) > lim(g.s)[1] + 1 || k !== g.s; goal = { x: cl(g.x * k / g.s + K.toss(vx), lx), y: cl(g.y * k / g.s + K.toss(vy), ly), s: k }; K.to(im, goal, 'slow', { x: vx, y: vy }); if (far) { K.buzz(); K.say('놓으면 틀 안에 꽉 차게 돌아옴'); } };
const up = (e, dead) => { if (!pts.has(e.pointerId)) return; const t = clock(e.pointerId); pts.delete(e.pointerId); if (dead && e.pointerId === 77) { pts.delete(78); K.over.querySelectorAll('.fg').forEach(z => z.remove()); } if (pts.size) { grab(); return; } const a = hist[0], b = hist[hist.length - 1], dt = a && b && t - b[0] < 80 ? Math.max(8, b[0] - a[0]) / 1000 : 0; rest(dt && !dead ? (b[1] - a[1]) / dt : 0, dt && !dead ? (b[2] - a[2]) / dt : 0); };
K.on(pic, 'pointerdown', e => { if (e.button || pts.size > 1) return; if (!pts.size) was = { ...goal }; pts.set(e.pointerId, P(e)); grab(); K.say(pts.size > 1 ? '두 손가락 사이가 그대로 붙어 커짐' : '손가락을 그대로 따라옴 · 끝에서는 고무줄'); });
K.on(document, 'pointermove', e => { if (pts.has(e.pointerId)) { pts.set(e.pointerId, P(e)); move(clock(e.pointerId)); } }); K.on(document, 'pointerup', e => up(e)); K.on(document, 'pointercancel', e => up(e, true));
K.on(document, 'keydown', e => { if (e.key === 'Escape' && pts.size) { pts.clear(); goal = was; K.to(im, goal, 'slow'); K.say('취소 · 끌기 전 자리로'); } });
K.on(pic, 'wheel', e => { e.preventDefault(); const g = K.get(im), m = P(e), k = Math.max(MIN, Math.min(MAX, g.s * Math.exp(-e.deltaY * .0015))), f = k / g.s, [lx, ly] = lim(k); goal = { x: cl(m.x - (m.x - g.x) * f, lx), y: cl(m.y - (m.y - g.y) * f, ly), s: k }; K.set(im, goal); }, { passive: false });
/* 자르기(0)와 페이지(1) 사이. 동그란 그림 하나가 틀에서 얼굴 자리까지 이어진다. 옛 화면이 먼저 빠지고 새 화면이 들어온다 */
const rim = K.$('.rim'), slice = () => { const e = document.createElement('div'), i = im.cloneNode(true); e.className = 'cut'; e.appendChild(i); K.set(i, K.get(im)); return e; };
const mx = mix(v => { const q = Math.max(0, Math.min(1, v)); if (!K.calm) { A.style.opacity = 1 - S(0, .4, q); B.style.opacity = S(.42, .85, q); } if (cut) { const a = K.box(pic), b = K.box(fc); cut.style.transform = `translate(${L(a.cx, b.cx, v) - D / 2}px,${L(a.cy, b.cy, v) - D / 2}px) scale(${Math.exp(Math.log(48 / D) * v)})`; } });
const go = n => { if (side === n) return; side = n; A.inert = !!n; B.inert = !n; A.style.visibility = B.style.visibility = 'visible'; if (shot && !cut && !K.calm) { cut = slice(); K.over.appendChild(cut); K.to(cut.firstElementChild, goal, 'slow'); } if (cut) { fc.style.opacity = 0; /* 보이지 않아도 눌린다: 도중에 되돌리기 */ rim.classList.add('off'); }
 const end = ok => { if (!ok || side !== n) return; if (cut) { cut.remove(); cut = null; } fc.style.opacity = ''; rim.classList.remove('off'); (n ? A : B).style.visibility = 'hidden'; }; if (K.calm) { mx.set(n); K.to(n ? A : B, { o: 0 }, 'base').then(() => side === n && K.to(n ? B : A, { o: 1 }, 'base').then(() => end(true))); } else mx.to(n, [.92, 200]).then(end); };
const keep = () => { K.set(im, K.get(im)); K.to(im, goal, 'slow'); shot = true; fc.previousElementSibling.style.visibility = 'hidden'; /* 옛 얼굴이 먼저 보였다가 바뀌지 않게, 자리는 날아온 그림만 앉는다 */ const h = D / 2 / goal.s, q = K.$('svg', im).cloneNode(true); q.setAttribute('xmlns', 'http://www.w3.org/2000/svg'); q.setAttribute('viewBox', [240 - goal.x / goal.s - h, 300 - goal.y / goal.s - h, 2 * h, 2 * h].join(' ')); fc.style.background = `url("data:image/svg+xml,${encodeURIComponent(q.outerHTML)}") 0 0 / 48px 48px`; };   /* 얼굴에는 자른 자리만 그린 그림이 앉는다 */
K.on(K.$('.ok'), 'click', () => { if (side) return; keep(); K.buzz(); go(1); K.say('둥근 얼굴로 줄어들어 페이지의 얼굴 자리로', '페이지의 얼굴이 바뀜'); }); K.$$('.no, [data-pg=a] [aria-label=뒤로]').forEach(e => K.on(e, 'click', () => { go(1); K.say('취소 · 얼굴 그대로'); }));
K.on(fc, 'click', () => { go(0); K.say('얼굴이 다시 틀로 커짐', '자르기로 돌아옴'); });
"""
CR_DEMO = r"""
const pic = K.$('.pic'), c = K.box(pic), at = (x, y) => [c.cx + x, c.cy + y], r = stage.getBoundingClientRect(), z = r.width / stage.offsetWidth, two = document.createElement('div'); two.className = 'fg'; K.over.appendChild(two);
const send = (t, x, y) => { K.set(two, { x: c.cx + x - 22, y: c.cy + y - 22 }); (t === 'pointerdown' ? pic : document).dispatchEvent(new PointerEvent(t, { bubbles: true, cancelable: true, pointerId: 78, pointerType: 'touch', button: t === 'pointermove' ? -1 : 0, clientX: r.left + (c.cx + x) * z, clientY: r.top + (c.cy + y) * z })); };
const pinch = async (x0, y0, x1, y1, ms) => { await D.go(at(-x0, -y0), 350); await D.down(); K.set(two, { o: 0 }); K.to(two, { o: 1 }, 'fast'); send('pointerdown', x0, y0); await Promise.all([D.move(at(-x1, -y1), ms), K.tween(ms, p => { if (two.isConnected) send('pointermove', x0 + (x1 - x0) * p, y0 + (y1 - y0) * p); }, K.ease.io)]); await D.wait(160); send('pointerup', x1, y1); K.to(two, { o: 0 }, 'fast'); await D.up(); };
await D.wait(300); await D.go(at(-60, 40), 200); await D.down(); await D.move(at(120, 110), 700); await D.wait(200); D.mark('고무줄'); await D.up(); await D.wait(900);
await pinch(90, 110, 34, 42, 700); D.mark('너무 작게'); await D.wait(900);
await pinch(44, 50, 84, 96, 800); D.mark('확대'); await D.wait(400);
await D.go(at(60, -30), 300); await D.down(); await D.move(at(34, 6), 260, K.ease.lin); await D.up(); await D.wait(800);
await D.tap('.ok'); D.mark('완료'); await D.wait(1300);
"""
# ── 7 각주 ──────────────────────────────────────────────
SU = lambda n: f'<a class="su" role="button" tabindex="0" data-n="{n}" aria-label="각주 {n}">{n}</a>'
def ft_html():
    p = para(f"등대선 「여름별」{SU(1)}의 막내. 안개 속에서 들리는 목소리{SU(2)}에 가장 먼저 대답하고 싶어 한다.")
    r = lambda n, t: btn(f'<i class="hi"></i><span style="width: 20px; flex: none; font-size: 15px; line-height: 24px; color: var(--link); font-weight: 600; position: relative">{n}</span><span style="font-size: 15px; line-height: 24px; position: relative">{t}</span>', "position: relative; display: flex; gap: 12px; padding: 12px; margin: 0 -12px; border-radius: 16px; min-height: 48px; box-sizing: border-box; width: calc(100% + 24px)", extra=f' class="fr" data-n="{n}"')
    img = col(f'<div style="height: 120px; {BOX}display: flex; align-items: center; justify-content: center">{I("image", 28, "sub")}</div>' + sub("여름별의 갑판"), 4, "flex: none")
    say_ = "".join(f'<div class="nt0" data-n="{n}" style="grid-area: 1 / 1">{sub(f"각주 {n}")}<p style="margin: 0; font-size: 15px; line-height: 24px">{t}</p></div>' for n, t in m.FN)
    bl = f'<section class="bl" role="dialog" aria-label="각주" inert style="position: absolute; left: 0; top: 0; width: 320px; box-sizing: border-box; background: var(--menu); border-radius: 24px; padding: 16px 24px 12px; filter: drop-shadow(0 4px 12px #00000033)"><i class="tl"></i><div style="display: grid; position: relative">{say_}</div><div style="display: flex; justify-content: space-between; position: relative">{quiet("편집", "pen", edge="left").replace("<button", """<button class="ed0" """, 1)}{quiet("목록에서 보기", edge="right").replace("<button", """<button class="ls" """, 1)}</div></section>'
    return s.main(s.cbar("", ACT()) + scroll(s.person() + s.props() + col(h2("소개") + p, st="flex: none") + QUOTE("이건… 제 발자국이 아니에요.", "1장 · 첫 번째 등") + img + col(h2("각주") + "".join(r(*f) for f in m.FN), st="flex: none") + RELS() + SEEN() + bl, cls="list", st="position: relative"))
FT_CSS = """
.su{position:relative;font-size:13px;line-height:0;vertical-align:super;color:var(--link);font-weight:600;text-decoration:none;cursor:pointer;border-radius:4px;padding:2px}.su::after{content:"";position:absolute;left:50%;top:50%;width:48px;height:48px;margin:-24px 0 0 -24px}.su{background:color-mix(in srgb,var(--p1) calc(var(--q,0)*100%),transparent)}
.bl{visibility:hidden;z-index:3}.tl{position:absolute;left:-7px;top:-6px;width:14px;height:14px;border-radius:4px;background:var(--menu)}.bl.lo .tl{top:auto;bottom:-6px}.hi{position:absolute;inset:0;border-radius:16px;background:var(--p1);opacity:0}
"""
FT = MIX + r"""
const sc = K.$('.list'), bl = K.$('.bl'), tl = K.$('.tl'), W = stage.offsetWidth, num = n => K.$(`.su[data-n="${n}"]`), line = n => K.$(`.fr[data-n="${n}"]`), body = K.$$('.nt0'); let cur = 0, id = 0, tk = 0; body.forEach(e => K.set(e, { o: 0 }));
const where = n => { const q = K.box(sc), b = K.box(num(n)); return { cx: b.cx - q.x, t: b.y - q.y + sc.scrollTop, b: b.b - q.y + sc.scrollTop }; };
const glow = K.$$('.su').map(e => [e, mix(v => e.style.setProperty('--q', Math.max(0, Math.min(1, v)).toFixed(3)))]), lit = n => glow.forEach(([e, q]) => q.to(+e.dataset.n === n ? 1 : 0, 'base'));
const open = n => { if (cur === n) { close(); return; } const was = cur, a = where(n), w = bl.offsetWidth, h = bl.offsetHeight, x = Math.max(12, Math.min(W - 12 - w, a.cx - w / 2)), up = a.b + 14 + h > sc.scrollTop + sc.clientHeight - 8, y = up ? a.t - 14 - h : a.b + 14; cur = n; id++; lit(n); bl.classList.toggle('lo', up); bl.inert = false; bl.setAttribute('aria-label', '각주 ' + n);
 body.forEach(e => K[was && !K.calm ? 'to' : 'set'](e, { o: +e.dataset.n === n ? 1 : 0 }, 'fast'));
 if (was) { K.to(bl, { x, y }, 'base'); K.to(tl, { x: a.cx - x }, 'base'); K.say('같은 풍선이 옆 번호로 옮겨 감', '각주 바뀜'); return; }
 const hid = bl.style.visibility !== 'visible'; bl.style.visibility = 'visible'; K.set(tl, { x: a.cx - x, r: 45 }); bl.style.transformOrigin = `${a.cx - x}px ${(a.t + a.b) / 2 - y}px`; K.set(bl, hid ? { x, y, s: .2, o: 0 } : { x, y }); K.to(bl, { s: 1 }, 'base'); K.to(bl, { o: 1 }, [1, 2600]); K.say('번호에서 풍선이 펼쳐짐 · 본문은 그대로'); };
const close = () => { if (!cur) return; cur = 0; lit(0); const me = ++id; bl.inert = true; K.to(bl, { s: .4, o: 0 }, 'fast').then(() => { if (me === id) bl.style.visibility = 'hidden'; }); };
const glide = y => { const me = ++tk, a = sc.scrollTop, b = Math.max(0, Math.min(sc.scrollHeight - sc.clientHeight, y)); return (Math.abs(a - b) < 2 ? Promise.resolve() : K.tween(420, p => { if (me === tk) sc.scrollTop = L(a, b, p); }, K.ease.io)).then(() => me === tk); };
const flash = (e, n) => { const h = K.$('.hi', e), me = h.me = (h.me || 0) + 1; K.to(h, { o: 1 }, 'base'); K.after(900, () => { if (h.me !== me) return; let t = 0; const stop = K.every(dt => { t += dt / .6; if (h.me !== me) { stop(); return; } K.set(h, { o: Math.max(0, 1 - t) }); if (t >= 1) stop(); }); }); };
const list = n => { close(); const e = line(n); K.say('목록의 그 줄이 잠깐 밝아짐'); glide(e.offsetTop - sc.clientHeight * .45).then(ok => { if (ok) { K.buzz(); flash(e); } }); };
const back = n => { close(); K.say('본문의 번호로 돌아옴'); glide(where(n).t - sc.clientHeight * .45).then(ok => { if (!ok) return; lit(n); const me = id; K.after(1200, () => { if (me === id && !cur) lit(0); }); }); };
K.$$('.su').forEach(e => { K.on(e, 'click', q => { q.stopPropagation(); open(+e.dataset.n); }); K.on(e, 'keydown', q => { if (q.key === 'Enter') open(+e.dataset.n); }); }); K.$$('.fr').forEach(e => K.on(e, 'click', q => { q.stopPropagation(); back(+e.dataset.n); }));
K.on(bl, 'click', e => e.stopPropagation()); K.on(K.$('.ls'), 'click', () => cur && list(cur)); K.on(K.$('.ed0'), 'click', () => K.say('이 시안에서는 편집이 열리지 않음'));
K.on(stage, 'click', close); K.on(document, 'keydown', e => { if (e.key === 'Escape') close(); }); ['wheel', 'pointerdown'].forEach(t => K.on(sc, t, () => { tk++; }, { passive: true }));
"""
FT_DEMO = r"""
await D.wait(300); await D.tap('.su[data-n="1"]'); D.mark('풍선'); await D.wait(900); await D.tap('.su[data-n="2"]'); D.mark('옮김'); await D.wait(1000);
await D.tap('.ls'); await D.wait(1900); D.mark('목록'); await D.tap('.fr[data-n="1"]'); await D.wait(1500); D.mark('본문'); await D.tap('.su[data-n="1"]'); await D.wait(700); await D.tap([400, 90]); await D.wait(500);
"""
BOARDS = [("위키 페이지 편집 · 블록", [board("WBlock", "위키 블록 끌기", wb_html, WB, WB_DEMO, WB_CSS, note="오른쪽 손잡이를 잡아 끌기 · Esc는 취소"),
  board("Turn", "블록 전환", tn_html, TN, TN_DEMO, TN_CSS, note="글 블록을 눌러 종류 고르기"),
  board("Add", "블록 추가", ad_html, AD, AD_DEMO, AD_CSS, note="아래 막대의 블록을 누르기 · 시트는 끌어 내려 닫기")]),
 ("위키 페이지 편집 · 글 · 속성 · 프로필", [board("Format", "글자 서식", fm_html, FM, FM_DEMO, FM_CSS, note="글을 꾹 누르거나 마우스로 끌어 고르기"),
  board("Foot", "각주", ft_html, FT, FT_DEMO, FT_CSS, note="글 속의 작은 번호를 누르기"),
  board("Prop", "속성 추가 · 편집", pp_html, PP, PP_DEMO, PP_CSS, note="값을 눌러 고치기 · 속성 추가 누르기"),
  board("Crop", "프로필 자르기", cr_html, CR, CR_DEMO, CR_CSS, note="끌기 · 두 손가락이나 마우스 휠로 확대")])]
