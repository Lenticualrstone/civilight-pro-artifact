"""목록 · 메모 · 검색 · 타임라인. 줄 하나가 생기고, 자리를 찾아가고, 떠나는 움직임."""
from anim.kit import *
import extra as x
def roll(h): return h.replace('class="bd" style="flex: 1 1 0; min-height: 0; overflow: hidden; ', 'class="bd scroll" data-scroll="down" style="flex: 1 1 0; min-height: 0; ')
def cls(h, c, attr=""): return h.replace('class="it"', f'class="it {c}" {attr}'.rstrip(), 1)
def js(v): return json.dumps(v, ensure_ascii=False)
DIM = '<div class="dim" style="position: absolute; inset: 0; background: #00000066; visibility: hidden"></div>'
# 줄이 들리면 줄의 모양 그대로 종이가 된다. 틀의 ::before는 줄 사이의 선이 쓰고 있어 ::after로 그린다
CSS_ = """.bd.scroll{padding-bottom:24px!important}
.lifted.lifted.up::before{opacity:0}.it.lifted::after{content:"";position:absolute;inset:0;border-radius:16px;background:var(--menu);box-shadow:0 4px 24px #0000002e;opacity:0;transition:opacity .15s linear;z-index:-1}.it.up::after{opacity:1}
"""
JS = r"""
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }, mix = (a, b, p) => a + (b - a) * p, see = (e, on) => { e.style.visibility = on ? '' : 'hidden'; };
const mk = h => { const t = document.createElement('div'); t.innerHTML = h; return t.firstElementChild; }, spr = v => K.set({ style: {} }, v), words = e => K.$$('span', e).filter(s => !s.children.length && !s.matches('[aria-hidden]'));
const swap = (e, t) => { if ((e.next ?? e.textContent) === t) return; e.next = t; K.to(e, { o: 0 }, 'fast').then(() => { if (e.next !== t) return; e.textContent = t; K.to(e, { o: 1 }, 'fast'); }); };
/* 버튼의 켜짐 · 꺼짐. 자리와 크기는 그대로, 색만 교대한다 */
const tone = (e, on, off = 'sub') => { if (e.lit === on) return; e.lit = on; const c = getComputedStyle(e), was = [c.backgroundColor, c.color], to = [on ? 'on' : 'fill', on ? 'inv' : off], id = e.hue = {}; K.tween(150, p => { if (e.hue === id) ['background', 'color'].forEach((k, i) => { e.style[k] = p < 1 ? `color-mix(in srgb, var(--${to[i]}) ${p * 100}%, ${was[i]})` : `var(--${to[i]})`; }); }, K.ease.lin); };
const chip = (all, one) => all.forEach(b => { b.setAttribute('aria-pressed', String(b === one)); tone(b, b === one, 'on'); });
/* 값 하나를 스프링으로 굴리고 화면은 그 값만 보고 그린다. 어느 순간에 되돌려도 그 자리에서 이어진다 */
const dial = (v0, paint) => { const P = spr(v0), show = () => paint(K.get(P)); let off = 0;
 return { get v() { return K.get(P); }, draw: show, hold: v => { K.set(P, v); show(); }, go: (v, c, vel) => { const p = K.to(P, v, c, vel); off = off || K.every(show); return p.then(() => { off && off(); off = 0; show(); }); } }; };
"""
# 글을 실은 종이가 제 줄로 가서 앉는다(메모 추가 · 새 사건)
SIT = r"""
/* from = 떠나는 네모 {x, y, w, h, r}, list = [[줄 안의 글, 떠나는 x, 떠나는 가운데 y]], old = 종이에 실려 가다 사라지는 것 */
const sit = (row, from, list, cfg, old) => { row.inert = true; const done = () => { row.inert = false; K.set(row, { o: 1 }); }; if (K.calm) { K.set(row, { o: 0 }); return K.to(row, { o: 1 }).then(done); }
 const p = over.appendChild(mk('<div class="ppr"></div>')), P = spr({ x: 0 }); if (old) p.append(old); K.set(row, { o: 0 });
 const w = list.map(([e, x, y]) => { const c = getComputedStyle(e), t = p.appendChild(mk('<span></span>')); t.textContent = e.textContent; Object.assign(t.style, { fontSize: c.fontSize, fontWeight: c.fontWeight, color: c.color }); return { e, t, x, y, k: 17 / parseFloat(c.fontSize) }; });
 const draw = () => { const q = Math.max(0, K.get(P).x / 1000), R = K.box(row), X = mix(from.x, R.x, q), Y = mix(from.y, R.y, q), a = sm(0, .12, q) * (1 - sm(.85, 1, q)); if (old) K.set(old, { o: 1 - sm(0, .2, q) });
  Object.assign(p.style, { transform: `translate3d(${X}px,${Y}px,0)`, width: mix(from.w, R.w, q) + 'px', height: Math.max(8, mix(from.h, R.h, q)) + 'px', borderRadius: mix(from.r, 16, q) + 'px', background: `color-mix(in srgb, var(--menu) ${100 * a}%, var(--bg))`, boxShadow: `0 4px 24px rgba(0,0,0,${.18 * a})` });
  w.forEach(o => { const b = K.box(o.e); o.t.style.transform = `translate(${mix(o.x, b.x, q) - X}px,${mix(o.y, b.cy, q) - Y}px) scale(${mix(o.k, 1, q)}) translateY(-50%)`; }); };
 const stop = K.every(draw); draw(); return K.to(P, { x: 1000 }, cfg).then(() => { done(); return K.tween(120, q => { p.style.opacity = 1 - q; }, K.ease.lin); }).then(() => { stop(); p.remove(); }); };   // 종이가 옅어지며 줄 사이의 선이 드러난다
"""
SIT_CSS = ".ppr{position:absolute;left:0;top:0;overflow:hidden;background:var(--bg)}.ppr>span{position:absolute;left:0;top:0;transform-origin:0 0;white-space:nowrap;line-height:22px}\n"
# 누른 것에서 창이 펼쳐지고 같은 길로 접힌다(영구 삭제 확인 · 프로젝트로 보내기)
UNFOLD = r"""
/* win 안의 .sf가 면, [data-in]은 면이 그 자리까지 펼쳐진 뒤에 나타나는 것(값이 있으면 적어도 그만큼 펼쳐진 뒤). 누른 것의 글 a가 창의 글 b로 이어진다. gone이면 접히면서 사라진다 */
const unfold = (win, face, dim) => { const sf = K.$('.sf', win), rest = K.$$('[data-in]', win), U = { on: false, gone: false }; let own, a, b, k, A, B, W, r, old;
 const d = dial({ x: 0, o: 0 }, v => { const c = K.calm, q = c ? 1 : Math.max(0, v.x / 1000), p = c ? v.o : clamp(q), up = p > .002, g = U.gone && !c ? sm(0, .5, q) : 1; see(win, up); if (dim) { see(dim, up); dim.inert = !U.on; K.set(dim, { o: p }); } if (!own) return;
  see(own, !up || c); if (!up) { K.set(b, { x: 0, y: 0, s: 1 }); if (!U.on) own = null; return; }
  Object.assign(sf.style, { left: mix(A.x - W.x, 0, q) + 'px', top: mix(A.y - W.y, 0, q) + 'px', width: mix(A.w, W.w, q) + 'px', height: mix(A.h, W.h, q) + 'px', borderRadius: mix(r, 28, q) + 'px', background: `color-mix(in srgb, var(--${face[1]}) ${clamp(q) * 100}%, var(--${face[0]}))`, boxShadow: `0 4px 24px rgba(0,0,0,${.18 * sm(0, .3, q)})`, opacity: g });
  K.set(win, { o: c ? v.o : 1 }); K.set(old, { o: c || U.gone ? 0 : 1 - sm(0, .3, q) }); rest.forEach(e => { const o = c ? 1 : sm(e.need, e.need + (1 - e.need) * .9, q); K.set(e, { o, y: 6 * (1 - o) }); });
  K.set(b, { x: mix(a.x - B.x, 0, q), y: mix(a.cy - B.y - B.h * k / 2, 0, q), s: mix(k, 1, q), o: g }); });
 U.open = (e, from, to, radius) => { if (own && own !== e) d.hold({ x: 0, o: 0 }); U.on = true; U.gone = false; win.inert = false; if (own !== e) { own = e; r = radius; b = to; K.set(b, { x: 0, y: 0, s: 1 }); b.style.transformOrigin = '0 0'; W = K.box(win); A = K.box(e); a = K.box(from); B = K.box(b); rest.forEach(n => { K.set(n, { y: 0 }); const N = K.box(n); n.need = clamp(Math.max(+n.dataset.in || .4, (N.b - A.b) / (W.b - A.b || 1), (A.y - N.y) / (A.y - W.y || 1)), 0, .9); }); k = parseFloat(getComputedStyle(from).fontSize) / parseFloat(getComputedStyle(b).fontSize);
   old = e.cloneNode(true); old.inert = true; K.$$('*', old)[K.$$('*', e).indexOf(from)].style.visibility = 'hidden'; old.setAttribute('aria-hidden', 'true'); Object.assign(old.style, { position: 'absolute', left: 0, top: 0, margin: 0, width: A.w + 'px', height: A.h + 'px', background: 'none', boxSizing: 'border-box' }); sf.replaceChildren(old); }
  d.go({ x: 1000, o: 1 }, 'base'); };
 U.shut = (c = 'base') => { if (!U.on) return Promise.resolve(); U.on = false; win.inert = true; return d.go({ x: 0, o: 0 }, c); };
 U.drop = () => { U.on = false; win.inert = true; d.hold({ x: 0, o: 0 }); }; U.q = () => K.calm ? 0 : d.v.x / 1000; return U; };
"""
SF = '<i class="sf" data-free aria-hidden="true"></i>'
WIN_CSS = ".win{z-index:1}.sf{position:absolute;z-index:-1;overflow:hidden;font-style:normal}\n"
def fade(h): return re.sub(r"^<(\w+)", r"<\1 data-in", h, count=1)

# ── 메모: 입력란의 글이 맨 위 줄이 된다. 첫 줄이 제목, 둘째 줄이 줄의 설명. 고정은 메모 안의 버튼 ──
NOTE_WHEN = ["오늘 고침", "12월 24일 고침", "12월 21일 고침", "12월 18일 고침"]
def area(ph, id): return f'<label for="{id}" style="position: absolute; width: 1px; height: 1px; overflow: hidden">{ph}</label><textarea id="{id}" rows="1" placeholder="{ph}" style="flex: 1 1 0; min-width: 0; width: 100%; height: 48px; box-sizing: border-box; border: 0; box-shadow: inset 0 0 0 1px var(--edge); border-radius: 24px; background: var(--bg); color: var(--on); font: inherit; font-size: 17px; line-height: 28px; padding: 10px 20px; resize: none; display: block; overflow: hidden; word-break: keep-all; outline: none"></textarea>'
PIC = '<div style="height: 120px; border-radius: 16px; background: var(--fill); display: flex; align-items: center; justify-content: center">' + I("image", 24, "sub") + "</div>"
DOC = [para("여름별, 겨울섬, 늦봄. 조합이 배를 띄운 달에서 따온 것이라면, 이름이 없는 배는 언제 떠났을까.") + para("2장에서 라온이 먼저 묻게 하기."), para(lk("안개 속의 종소리")) + para(lk("등대의 무적 소리")) + PIC, para("「문은 안에서 잠겨 있었어」")]
def nr(t, d, w="", k=""): return cls(item("", t, d, row(f'<i class="pin" aria-hidden="true" style="opacity: 0; display: flex">{I("tack", 16, "sub")}</i>' + sub(w, "flex: none"), 4) if w else "", h=64), "nr", f'data-k="{k}"')
def memo_html():
    a = s.main(s.cbar("", icon("search", "검색") + icon("more", "더 보기"), menu=True) + roll(s.body(h1("메모") + box("".join(nr(*n, i) for i, n in enumerate(s.NOTES)), "display: flex; flex-direction: column", extra=' class="nl"'), 24, 12)) + f'<footer style="flex: none; padding: 16px">{row(area("메모 추가", "memo") + s.sendb("", "메모 저장").replace("<button", "<button class=\"sv\"", 1), 8, "align-items: flex-end")}</footer>')
    b = s.main(s.cbar("", s.acts(pin="tack")) + roll(s.body(col(h1("메모") + s.when(NOTE_WHEN[0]).replace("<span", '<span class="wh"', 1), 4) + '<div class="rest" style="display: flex; flex-direction: column; gap: 16px"></div>', 24, 16)))
    return f'<div class="pg" data-pg="a">{a}</div><div class="pg" data-pg="b" inert style="visibility: hidden"><div data-free class="paper" style="position: absolute; inset: 0; background: var(--bg); pointer-events: none"></div>{b}</div>'
MEMO_CSS = CSS_ + SIT_CSS + """.pg{position:absolute;inset:0;display:flex}[data-pg=b] .bd{overflow:visible}.stage textarea::placeholder{color:var(--sub);opacity:1}
[data-pg=b] .ic-tack path{transition:fill .15s}[aria-pressed=true] .ic-tack path{fill:currentColor}
"""
def memo_js(): return "const DOC = " + js(DOC) + ", WH = " + js(NOTE_WHEN[:3]) + ", PARA = " + js(para("본문")) + ", ROW = " + js([nr("새 메모", "", "방금", 3), nr("새 메모", "둘째 줄", "방금", 3)]) + ";"
MEMO = JS + SIT + r"""
const A = K.$('[data-pg=a]'), B = K.$('[data-pg=b]'), list = K.$('.nl'), sc = K.$('.scroll', A), inp = K.$('textarea'), wh = K.$('.wh'), sv = K.$('.sv'), pin = K.$('[aria-label="상단에 고정"]'), paper = K.$('.paper'), tb = K.$('h1', B), rest = K.$('.rest'), bar = [...K.$('.bar', B).children], rows = () => K.$$('.nr', list);
let clock = 0, to = 0, row, ta, from, above = []; rows().forEach((e, i) => { e.when = -i; e.pin = false; });
/* ── 메모 추가. 입력란이 종이째 떠올라 맨 위의 새 줄이 된다(고정한 메모가 있으면 그 아래) ── */
/* 한 줄 48에서 다섯 줄 160까지. 버튼은 아래 끝에 맞춘 채 그대로 */
const tall = dial({ y: 48 }, v => { inp.style.height = v.y + 'px'; }); let H = 48;
const ready = () => { const on = !!inp.value.trim(); sv.disabled = !on; tone(sv, on); const h0 = inp.style.height; inp.style.height = '48px'; const n = clamp(Math.round((inp.scrollHeight - 20) / 28), 1, 5) * 28 + 20; inp.style.height = h0; inp.style.overflowY = n === 160 ? 'auto' : 'hidden'; if (n !== H) { H = n; tall.go({ y: n }, [1, 1400]); if (n > 48) K.say('Enter = 줄바꿈 · 칸만 위로 자라고 버튼은 제자리'); } };
const add = () => { const text = inp.value.trim(); if (!text || to) return; const [l0, ...more] = text.split('\n').map(x => x.trim()).filter(Boolean), r = mk(ROW[+!!more.length]), W = words(r), t = W[0], date = W.at(-1), I0 = K.box(inp), first = rows().find(e => !e.pin); t.textContent = l0; if (more.length) W[1].textContent = more.join(' '); r.lines = more; r.when = ++clock; r.pin = false; inp.value = ''; ready(); K.buzz();
 K.flip(rows(), () => { list.insertBefore(r, first || null); sc.scrollTop = 0; }, 'shift'); K.set(date, { o: 0 }); K.say(rows()[0] === r ? '입력란의 글이 맨 위의 새 줄이 됨' : '고정한 메모 바로 아래의 새 줄이 됨', '목록 위쪽에 새 줄이 나타남');
 sit(r, { x: I0.x, y: I0.y, w: I0.w, h: I0.h, r: 24 }, [[t, I0.x + 20, I0.y + 24], ...(more.length ? [[W[1], I0.x + 20, I0.y + 52]] : [])], 'slow').then(() => K.to(date, { o: 1 }, 'fast')); };
K.on(inp, 'input', ready); K.on(inp, 'keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) add(); }); K.on(sv, 'click', add);
/* ── 줄 ↔ 메모. 줄의 제목이 그대로 커져 메모의 제목이 된다 ── */
const d = dial({ x: 0, o: 0 }, v => { const c = K.calm, q = c ? v.o : clamp(v.x / 1000), on = q > .001; see(B, on); see(A, q < .999); if (!row) return; const near = c ? 1 : sm(.001, .007, q); K.set(ta, { o: on && !c ? 1 - near : 1 }); if (!on) return above.forEach(([e]) => K.set(e, { o: 1 })); K.set(paper, { o: sm(0, c ? .5 : .45, q) });
 K.set(tb, c ? { x: 0, y: 0, s: 1, o: sm(.5, 1, q) } : { x: mix(from.x, 0, q), y: mix(from.y, 0, q), s: mix(15 / 28, 1, q), o: near }); const top = K.box(tb).y; above.forEach(([e, b]) => K.set(e, { o: c ? 1 : sm(0, 16, top - b) }));   /* 제목이 지나는 줄은 제목이 다 지나간 뒤에만 보인다. 글이 겹쳐 읽히지 않는다 */
 [...bar, wh, ...rest.children].forEach((e, i) => { const top = i < bar.length, o = c ? sm(.5, 1, q) : top ? sm(.42, .9, q) : sm(.9, .995, q); K.set(e, { o, y: top || c ? 0 : 8 * (1 - o) }); }); }); // 본문은 제목이 지나간 뒤에
const state = () => { pin.setAttribute('aria-pressed', String(row.pin)); pin.setAttribute('aria-label', row.pin ? '고정 해제' : '상단에 고정'); };
const open = e => { if (e.inert) return; if (row !== e) { if (d.v.x) d.hold({ x: 0, o: 0 }); row = e; ta = words(e)[0]; tb.textContent = ta.textContent; wh.textContent = WH[e.dataset.k] || '오늘 고침'; rest.innerHTML = DOC[e.dataset.k] || (e.lines || []).map(() => PARA).join(''); if (e.lines) [...rest.children].forEach((p, i) => { p.textContent = e.lines[i]; }); state(); K.set(tb, { x: 0, y: 0, s: 1 }); tb.style.transformOrigin = '0 0'; } const s0 = K.get(tb); K.set(tb, { x: 0, y: 0, s: 1 }); const a = K.box(ta), b = K.box(tb); from = { x: a.x - b.x, y: a.cy - b.y - b.h * 15 / 56 }; K.set(tb, { x: s0.x, y: s0.y, s: s0.s }); above = [K.$('h1', A), ...rows().slice(0, rows().indexOf(e)).filter(r => !r.inert)].map(r => [r, K.box(r).b - 8]);
 to = 1; A.inert = true; B.inert = false; d.go({ x: 1000, o: 1 }, [1, 320]); K.say('줄의 제목이 메모의 제목이 됨', '메모가 겹쳐 나타남'); };
const back = () => { if (!to) return; to = 0; A.inert = false; B.inert = true; d.go({ x: 0, o: 0 }, [1, 420]).then(() => to || arrange()); K.say('제목이 제 줄로 돌아감', '목록으로 돌아옴'); };
/* ── 고정. 목록이 다시 보인 뒤에 그 줄만 종이로 떠서 옮겨 간다. 순서 = 고정한 것, 그다음 최근 것 ── */
const arrange = () => { const was = rows(), now = [...was].sort((a, b) => b.pin - a.pin || b.when - a.when), me = row, mark = () => K.to(K.$('.pin', me), { o: me.pin ? 1 : 0 }, 'fast'); if (!me || me.pin === !!me.shown) return; me.shown = me.pin; const n = now.indexOf(me); if (was.indexOf(me) === n) return mark();
 me.classList.add('lifted'); K.box(me); me.classList.add('up'); K.say(me.pin ? '고정한 줄만 떠서 맨 위로 감' : '고정을 풀면 제 순서로 돌아감', me.pin ? '고정한 메모가 맨 위로 옮겨짐' : '제 순서로 돌아감'); K.flip(was, () => list.insertBefore(me, now[n + 1] || null), 'slow').then(() => { me.classList.remove('up'); mark(); K.after(160, () => me.classList.contains('up') || me.classList.remove('lifted')); }); };
K.on(list, 'click', e => { const r = e.target.closest('.nr'); r && open(r); }); K.on(K.$('[aria-label="뒤로"]', B), 'click', back); K.on(document, 'keydown', e => { if (e.key === 'Escape') back(); });
K.on(pin, 'click', () => { row.pin = !row.pin; state(); K.buzz(); K.say(row.pin ? '고정됨 · 목록에서는 맨 위' : '고정 해제됨'); });
"""
MEMO_DEMO = r"""
const inp = K.$('textarea'), at = t => K.$$('.nr').find(e => e.textContent.includes(t)), type = async (t, ms = 45) => { await D.tap(inp); for (const c of t) { inp.value += c; inp.dispatchEvent(new Event('input', { bubbles: true })); await D.wait(ms); } };
await D.wait(300); D.say('메모 추가'); await type('겨울섬에는 누가 타고 있을까'); await D.wait(200); await type('\n3장에서 라온이 묻기'); await D.wait(500); D.mark('두 줄'); await D.tap('.sv'); await D.wait(900); D.mark('추가');
await D.tap(at('2장 끝')); await D.wait(800); D.mark('메모'); await D.tap('[aria-label="상단에 고정"]'); await D.wait(400); await D.tap(K.$('[data-pg=b] [aria-label="뒤로"]')); await D.wait(1400); D.mark('고정');
D.say('고정한 메모가 있으면 그 아래에 추가'); await type('라온의 배는 언제 떠났을까', 30); await D.tap('.sv'); await D.wait(1000);
"""

# ── 검색: 글자마다 남는 줄은 자리만 옮기고, 찾은 글자가 칠해진다 ──
AT = lambda i: I(i, 20, "sub")
FOUND = [("하늬", "페이지", face("하늬", 32), "하늬", "인물", "소속: 등불조합"), ("등불조합", "페이지", AT("shield"), "등불조합", "세력", ""), ("유리등", "페이지", AT("word"), "유리등", "용어", ""), ("대소등", "페이지", AT("time"), "대소등", "사건", ""), ("무진", "페이지", face("무진", 32), "무진", "인물", ""), ("라온", "페이지", face("라온", 32), "라온", "인물", "소속: 밀수선단"), ("미르", "페이지", face("미르", 32), "미르", "인물", ""),
 ("북항", "페이지", AT("pin"), "북항", "장소", ""), ("안개해", "페이지", AT("pin"), "안개해", "장소", ""), ("밀수선단", "페이지", AT("shield"), "밀수선단", "세력", ""), ("1장", "원고", AT("pen"), "1장 · 첫 번째 등", "원고", ""), ("등불을", "원고", AT("pen"), "「등불을 낮춰. 안개가 듣는다.」", "2장 · 무진", ""), ("젖은", "원고", AT("pen"), "2장 · 젖은 발자국", "원고", ""), ("북항의", "원고", AT("pen"), "3장 · 북항의 밤", "원고", "")] + [(f"메모{i}", "메모", AT("note"), a, b, "") for i, (a, b, _) in enumerate(s.NOTES)]
def fr(k, g, lead, t, d, p): return cls(item(lead, t, d, h=64), "fr", f'data-k="{k}" data-g="{g}" data-n="{t}" data-d="{d}" data-p="{p}"')
def head(t): return h2(t).replace('class="h2"', f'class="h2" data-k="h:{t}"', 1)
def find_js():
    chips = s.scopes((1, 1, 1, 1)).replace("<div", '<div data-k="chips"', 1)
    zero = col(col(h1("결과 없음", 22) + para("유리등 항로 · 메모에서 찾음", "color: var(--sub)"), 8) + col(second(s.ALL) + second('「<b class="qq" style="font-weight: 500"></b>」 페이지 만들기', "plus", "white-space: nowrap; max-width: 100%; overflow: hidden"), 8, "align-items: flex-start"), 24).replace("<div", '<div data-k="zero"', 1)
    return "const ROWS = " + js([fr(*f) for f in FOUND]) + ", HEAD = " + js({t: head(t) for t in ("최근 페이지", "페이지", "원고", "메모")}) + ", CHIPS = " + js(chips) + ", ZERO = " + js(zero) + ", WIDE = " + js(box(quiet(s.ALL, edge="left"), "display: flex; margin: 20px 0 0", extra=' data-k="all"')) + ";"
def find_html(): return roll(s.main(s.cbar("검색") + s.body(row(s.field(s.INP, "", True, "q0", end=s.wipe().replace("<button", '<button class="wp" inert', 1).replace('style="', 'style="visibility: hidden; ', 1)), 0) + '<div class="res" style="position: relative"><div class="bye" aria-hidden="true"></div><div class="out" style="display: flex; flex-direction: column">' + head("최근 페이지") + "".join(fr(*f) for k in ("하늬", "1장", "안개해") for f in FOUND if f[0] == k) + "</div></div>", 24, 20)))
FIND_CSS = CSS_ + """.res>div>*{background:var(--bg)!important}.bye{position:absolute;inset:0;pointer-events:none}.out{position:relative;z-index:1}.out>.h2:not(:first-child){margin-top:20px}
.stage mark{position:relative;z-index:0;background:none;color:inherit}.stage mark>i{position:absolute;inset:0;z-index:-1;background:var(--p1);transform-origin:0 50%}
"""
FIND = JS + r"""
const inp = K.$('input'), sc = K.$('.scroll'), out = K.$('.out'), bye = K.$('.bye'), G = ['페이지', '원고', '메모'], RECENT = ['하늬', '1장', '안개해'], kin = e => (e.m0 = e.style.margin, e.w0 = e.style.width, e), E = new Map(K.$$('.out > *').map(e => [e.dataset.k, kin(e)]));
const HTML = Object.fromEntries([...ROWS.map(h => [mk(h).dataset.k, h]), ...Object.keys(HEAD).map(g => ['h:' + g, HEAD[g]]), ['chips', CHIPS], ['zero', ZERO], ['all', WIDE]]), ALL = ROWS.map(h => mk(h).dataset), get = k => E.get(k) || (E.set(k, kin(mk(HTML[k]))), E.get(k));
let only = '', first;
/* 한글은 자모로 풀어 견준다. 「등부」까지 쳐도 「등불」이 남고, 홀로 남은 첫소리는 아직 치는 중으로 본다 */
const J = t => t.normalize('NFD'), norm = t => J(t.trim().replace(/[ㄱ-ㆎ]+$/, '')), at = (t, q) => { const c = [...t].map(J), s = c.join(''); for (let i = 0, p = 0; i < c.length; p += c[i++].length) if (s.startsWith(q, p)) { let e = i, n = 0; while (n < q.length) n += c[e++].length; return [i, e]; } return null; };
/* ── 찾은 글자의 바탕. 새로 찾은 것은 왼쪽 끝에서, 이어 친 것은 칠해진 데서부터 ── */
const tint = (sp, text, h) => { const key = text + '|' + (h || ''), w = sp.was; if ((sp.key ?? sp.textContent + '|') === key) return; if (sp.textContent !== text) { K.set(sp, { o: 0 }); K.to(sp, { o: 1 }, 'base'); } sp.key = key; if (!h) { sp.textContent = text; sp.was = null; return; } const c = [...text], m = mk('<mark><i></i></mark>'); m.append(c.slice(h[0], h[1]).join('')); sp.replaceChildren(c.slice(0, h[0]).join(''), m, c.slice(h[1]).join(''));
 const n = m.offsetWidth, i = m.firstChild, on = w && w.text === text && w.at === h[0]; sp.was = { text, at: h[0], n }; K.set(i, { sx: on ? Math.min(1, w.n / n) : 0 }); K.after(on ? 0 : 140, () => K.to(i, { sx: 1 }, [1, 420])); };
const roll = (e, n) => { n = String(n); if (e.want === n || !e.want && e.textContent === n) return; const h = K.calm ? 0 : +n > +(e.want || e.textContent) ? 6 : -6; e.want = n; K.to(e, { o: 0, y: -h }, 'fast'); K.after(90, () => { if (e.want !== n) return; e.textContent = n; K.set(e, { y: h }); K.to(e, { o: 1, y: 0 }, 'fast'); }); };
const want = q => { if (!q) return ['h:최근 페이지', ...RECENT]; const H = G.map(g => ALL.filter(r => r.g === g && (at(r.n, q) || at(r.p, q))).sort((a, b) => !at(a.n, q) - !at(b.n, q)).map(r => r.k)), N = H.map(a => a.length), sum = N[0] + N[1] + N[2]; if (!sum) return ['zero']; if (only && !N[G.indexOf(only)]) only = '';   /* 고른 범위가 0이 되면 전체로 */
 /* 칩은 늘 넷, 같은 차례. 숫자는 폭 18 칸의 가운데, 0이면 흐리고 눌리지 않음 */
 K.$$('button', get('chips')).forEach((b, i) => { const e = b.lastElementChild, n = [sum, ...N][i], t = n > 99 ? '99+' : n, was = get('chips').isConnected, on = b.dataset.f === only; was ? roll(e, t) : (K.set(e, { o: 1, y: 0 }), e.want = e.textContent = String(t)); b.disabled = !n; K[was ? 'to' : 'set'](b, { o: n ? 1 : .38 }, 'fast'); b.setAttribute('aria-pressed', String(on)); tone(b, on, 'on'); }); return ['chips', ...G.flatMap((g, i) => only && only !== g || !N[i] ? [] : ['h:' + g, ...H[i]]), 'all']; };
/* ── 다시 그리기. 줄마다 요소는 하나뿐: 남는 것은 옮겨 가고, 빠지는 것은 뒤 층에서 옅어지고, 새것은 자리가 난 뒤에 나타난다 ── */
const render = () => { const q = norm(inp.value), next = want(q).map(get), here = [...out.children], keep = next.filter(e => e.isConnected), fresh = next.filter(e => !e.isConnected), drop = here.filter(e => !next.includes(e)), spot = drop.map(e => [e.offsetLeft, e.offsetTop, e.offsetWidth]);
 if (next[0] === E.get('zero')) K.$$('.qq', next[0]).forEach(e => e.textContent = inp.value.trim());   // 물러나는 동안에는 앞의 낱말을 그대로 둔다
 K.flip(keep, () => { drop.forEach((e, i) => { Object.assign(e.style, { position: 'absolute', left: spot[i][0] + 'px', top: spot[i][1] + 'px', width: spot[i][2] + 'px', margin: 0 }); bye.append(e); e.inert = true; }); next.forEach(e => { Object.assign(e.style, { position: '', left: '', top: '', width: e.w0, margin: e.m0 }); e.inert = false; out.append(e); }); sc.scrollTop = 0; }, 'shift');
 drop.forEach(e => K.to(e, { o: 0 }, [1, 3600]).then(() => { if (e.parentElement === bye) e.remove(); })); keep.forEach(e => { if (!e.late) K.to(e, { o: 1 }, 'fast'); });
 fresh.forEach((e, i) => { const id = e.late = {}; K.set(e, { o: 0, x: 0, y: K.calm ? 0 : 8 }); K.after(K.calm ? 120 : 110 + 20 * i, () => { if (e.late !== id) return; e.late = null; if (e.parentElement === out) K.to(e, { o: 1, y: 0 }, 'base'); }); });
 next.forEach(e => { if (!e.dataset.n) return; const D = e.dataset, [t, s] = words(e).length > 1 ? words(e) : [e.t, e.s]; e.t = e.t || t; e.s = e.s || s; const a = q ? at(D.n, q) : null, b = q && !a ? at(D.p, q) : null; tint(e.t, D.n, a); tint(e.s, b ? D.p : D.d, b); });
 if (keep.length && fresh.length + drop.length) K.say(!q ? '최근 페이지로 돌아감' : '남는 줄은 자리만 옮기고 새 줄이 나타남', '결과가 바뀜'); if (next[0] === E.get('zero')) K.say('결과 없음 · 친 글로 페이지 만들기'); };
const wp = K.$('.wp'); K.set(wp, { o: 0 }); const wipe = () => { const on = !!inp.value; if (wp.inert !== on) return; wp.inert = !on; if (on) wp.style.visibility = ''; K.to(wp, { o: on ? 1 : 0 }, 'fast').then(() => { if (wp.inert) wp.style.visibility = 'hidden'; }); };
K.on(wp, 'click', () => { inp.value = ''; only = ''; wipe(); render(); }); K.on(inp, 'input', () => { wipe(); render(); }); K.on(out, 'click', e => { const b = e.target.closest('[data-f]'); if (b && only !== b.dataset.f) { only = b.dataset.f; render(); K.say(only ? only + '만 남기기 · 칩의 자리와 폭은 그대로' : '전체 보기 · 0건인 묶음은 없음'); } else if (e.target.closest('[data-k=all] button, [data-k=zero] button:first-child')) K.say('같은 말로 모든 프로젝트에서 찾음'); else if (e.target.closest('[data-k=zero] button')) K.say('새 페이지 시트로 이어짐 · 이름은 친 글'); });
"""
FIND_DEMO = r"""
const inp = K.$('input'), put = async (v, ms = 130) => { inp.value = v; inp.dispatchEvent(new Event('input', { bubbles: true })); await D.wait(ms); }, chip = f => K.$(`[data-f="${f}"]`);
await D.wait(300); await D.tap(inp); D.say('한 글자씩 치는 동안'); for (const v of ['ㄷ', '드', '등']) await put(v); await D.wait(1000); D.mark('등');
for (const v of ['등ㅂ', '등부', '등불']) await put(v); await D.wait(1100); D.mark('등불'); await D.tap(chip('페이지')); await D.wait(700); await D.tap(chip('')); await D.wait(600);
D.say('지우고 다른 낱말'); for (const v of ['등', '등ㄷ', '등대']) await put(v, 160); await D.wait(800); D.mark('등대'); for (const v of ['등댖', '등대지', '등대직', '등대지기']) await put(v); await D.wait(1100); D.mark('없음'); await D.tap('.wp'); await D.wait(900); D.mark('지움');
"""

# ── 타임라인: 사건을 끌면 연도가 따라 바뀐다 ─────────────
EV = [(312, 0, "대소등", "바다의 등이 한꺼번에 꺼진 날"), (312, 0, "첫 등대선", "꺼진 항로에 처음 띄운 배"), (318, 1, "여름별 출항", "하늬가 처음 배에 오른다"), (320, 0, "등대선 충돌", "북항 앞바다"), (None, 0, "안개 목소리", "누가 먼저 들었는지 알 수 없다")]
def ev(y, c, t, d=""): return cls(item(f'<span class="yr" style="width: 4.2em; flex: none; font-size: 15px; color: var(--sub); white-space: nowrap">{"때 모름" if y is None else f"{y}년" + "경" * c}</span>', t, d, h=64), "ev hold", f'data-y="{"" if y is None else y}" data-c="{c or ""}"')
def tl(evs): return roll(s.main(s.cbar("", icon("search", "검색") + icon("plus", "새 사건") + icon("more", "더 보기")) + s.body(h1("타임라인") + box("".join(ev(*e) for e in evs), "display: flex; flex-direction: column", extra=' class="evs"') + quiet("새 사건", "plus", edge="left"), 24, 12)))
WHEN = r"""
const list = K.$('.evs'), sc = K.$('.scroll'), rows = () => K.$$('.ev', list), Y = e => e.dataset.y === '' ? null : +e.dataset.y, text = (y, c) => y == null ? '때 모름' : y + '년' + (c ? '경' : '');
"""
TIME_CSS = CSS_ + """.yr{font-variant-numeric:tabular-nums}
.yb{position:absolute;left:0;top:0;height:32px;box-sizing:border-box;padding:0 12px;border-radius:16px;font-size:15px;line-height:32px;white-space:nowrap;font-variant-numeric:tabular-nums}
"""
TIME = JS + WHEN + r"""
let el, tag, y0, y, i0, stop, last;
/* 놓을 자리의 앞 · 뒤 사건에서 연도를 정한다. 지금 연도가 그 사이에 들면 그대로(순서만 바뀜), 아니면 두 연도 사이를 높이만큼 */
const year = () => { const c = (K.box(el).cy - K.box(list).y) / 64, o = rows().filter(e => e !== el), k = clamp(Math.floor(c), 0, o.length), a = o[k - 1] && Y(o[k - 1]), b = o[k] && Y(o[k]); if (k === i0) return y0; if (a === null) return null;
 const lo = a ?? b, hi = b ?? a; if (lo == null || y0 != null && y0 >= (a ?? -1e9) && y0 <= (b ?? 1e9)) return y0; return Math.round(lo + (hi - lo) * clamp(c - k)); };
/* 연도 글은 줄의 연도 칸(1000) ↔ 손가락 옆(0)을 오간다. 먼저 줄 위로 올라선 뒤 옆으로 가서 사건의 이름을 가리지 않는다 */
const d = dial({ x: 1000 }, v => { if (!tag) return; const b = K.box(K.$('.yr', el)), q = 1 - clamp(v.x / 1000), p = sm(0, .3, q) * 100; K.set(tag, { x: mix(b.x - 12, last.x, sm(.35, 1, q)), y: mix(b.cy - 16, last.y, sm(0, .55, q)) }); tag.style.background = `color-mix(in srgb, var(--on) ${p}%, transparent)`; tag.style.color = `color-mix(in srgb, var(--inv) ${sm(40, 60, p) * 100}%, var(--sub))`; });
const near = g => { last = { x: clamp(g.x - tag.offsetWidth / 2, 8, stage.offsetWidth - tag.offsetWidth - 8), y: g.y - 76 }; }, seat = () => { if (!tag) return; K.set(K.$('.yr', el), { o: 1 }); tag.remove(); tag = null; };
const home = () => { stop(); stop = null; const t = tag; K.$('.yr', el).textContent = t.textContent = text(y, el.dataset.c); d.go({ x: 1000 }, 'base').then(() => t === tag && !stop && seat()); };
K.sort(list, { items: '.ev', scroller: sc, ring: { pad: [0, 0], r: 16 },
 onPick: (e, i) => { seat(); el = e; i0 = i; y = y0 = Y(e); const g = K.active; tag = over.appendChild(mk('<span class="yb"></span>')); tag.textContent = text(y, e.dataset.c); K.set(K.$('.yr', e), { o: 0 }); near(g); d.hold({ x: 1000 }); d.go({ x: 0 }, 'base'); K.say('들어 올림 · 연도가 손가락 옆으로 나옴');
  stop = K.every(() => { near(g); const n = year(); if (n !== y) { y = n; tag.textContent = text(y, el.dataset.c); K.buzz(); K.say(y === y0 ? '지금 연도 그대로' : y == null ? '맨 아래는 때 모름' : '높이를 따라 연도가 바뀜'); } d.draw(); }); },
 onDrop: (e, a, b) => { e.dataset.y = y ?? ''; home(); K.say(a === b ? '제자리로 돌아감' : y === y0 ? '같은 해 안에서 순서만 바뀜 · 테두리가 한 바퀴 빛남' : '새 연도의 자리에 놓임 · 테두리가 한 바퀴 빛남', a === b ? '제자리로 돌아감' : y === y0 ? '같은 해 안에서 순서만 바뀜' : '새 연도의 자리에 놓임'); },
 onCancel: () => { y = y0; home(); K.say('취소 · 자리와 연도 모두 그대로'); } });
"""
TIME_DEMO = r"""
const at = t => K.$$('.ev').find(e => e.textContent.includes(t));
await D.wait(300); D.say('사건을 꾹 누름'); await D.hold(at('등대선 충돌')); await D.wait(200); await D.by(8, -60, 700); await D.wait(150); await D.by(0, -26, 900, K.ease.lin); D.mark('연도'); await D.wait(400); await D.by(0, 8, 250); await D.wait(250); await D.up(); await D.wait(1200);
D.say('같은 해의 두 사건'); await D.hold(at('대소등')); await D.by(4, 62, 450); await D.wait(400); await D.up(); await D.wait(1200);
await D.hold(at('안개 목소리')); await D.by(0, -70, 500); await D.wait(300); await D.by(0, 66, 400); await D.wait(200); await D.up(); await D.wait(700);
"""

# ── 새 사건: 시트가 줄로 오므라들어 연도 순서의 제자리에 앉는다 ──
def event_html():
    sh = x.c_newevent().replace('value="등대선 충돌"', 'value=""').replace('value="320"', 'value=""'); sh = sh[sh.index("<section"):].replace("<section ", '<section class="sh" inert ', 1).replace('style="position: absolute; ', 'style="visibility: hidden; position: absolute; ', 1)
    i = sh.rindex("<button"); return tl([EV[0], EV[2], EV[4]]) + DIM + sh[:i] + '<button class="go" disabled' + sh[i + 7:].replace("background: var(--on); color: var(--inv)", "background: var(--fill); color: var(--sub)")
EVENT_CSS = CSS_ + SIT_CSS + '.yr{font-variant-numeric:tabular-nums}.sh{touch-action:none}.sh::after{content:"";position:absolute;left:0;right:0;top:calc(100% - 1px);height:60px;background:var(--sheet)}\n'
def event_js(): return "const ROW = " + js(ev(None, 0, "새 사건")) + ";"
EVENT = JS + WHEN + SIT + r"""
const sh = K.$('.sh'), dim = K.$('.dim'), main = K.$('main'), [nm, yr] = K.$$('input', sh), kind = K.$$('[aria-pressed]', sh), go = K.$('.go'), H = sh.offsetHeight; let on = false, held = false, made = false, y0 = 0, ry = 0;   // ry: 동작 줄이기에서 끌던 시트를 놓은 자리. 거기서 옅어진다
const d = dial({ y: H, o: 0 }, v => { const c = K.calm && !held, p = c ? v.o : clamp(1 - v.y / H), up = p > .002; see(sh, up && !made); see(dim, up); dim.inert = !on; K.set(sh, c ? { y: ry, o: v.o } : { y: v.y, o: 1 }); K.set(dim, { o: p }); });
const slide = (n, v) => { ry = n ? 0 : held ? d.v.y : ry; on = n; held = false; if (n) made = false; sh.inert = !n; main.inert = n; return d.go({ y: n ? 0 : H, o: n ? 1 : 0 }, 'slow', v ? { y: v } : undefined); };
const ready = () => { const has = !!nm.value.trim(); go.disabled = !has; tone(go, has); }, pick = i => chip(kind, kind[i]);
K.$$('button', main).filter(b => (b.getAttribute('aria-label') || b.textContent) === '새 사건').forEach(b => K.on(b, 'click', () => { slide(true); K.say('아래에서 시트가 올라옴', '시트가 나타남'); }));
K.on(dim, 'click', () => { slide(false); K.say('취소 · 쓴 글은 남아 있음'); }); K.on(document, 'keydown', e => { if (e.key === 'Escape' && on && !K.active) slide(false); }); K.on(nm, 'input', ready); kind.forEach((b, i) => K.on(b, 'click', () => pick(i)));
K.drag(sh, { axis: 'y', skip: 'input,button', start: () => { held = true; y0 = d.v.y; }, move: g => d.hold({ y: K.rub(y0 + g.dy, 0, H, 20), o: 1 }), end: g => slide(Math.abs(g.vy) > 400 ? g.vy < 0 : d.v.y < H / 2, g.vy), cancel: () => slide(true) });
/* 만들기: 시트의 면이 그대로 줄로 오므라들고 이름과 연도가 제 칸으로 간다. 자리 = 더 늦은 해의 바로 앞, 같은 해면 그 뒤, 연도가 없으면 맨 끝 */
K.on(go, 'click', () => { const name = nm.value.trim(); if (!name || !on) return; const n = parseInt(yr.value), y = isNaN(n) ? null : n, c = kind[1].getAttribute('aria-pressed') === 'true', r = mk(ROW), S = K.box(sh), a = K.box(nm), b = K.box(yr), t = words(r); t[0].textContent = text(y, c); t[1].textContent = name; r.dataset.y = y ?? ''; r.dataset.c = c ? 1 : '';
 const next = y == null ? null : rows().find(e => Y(e) == null || Y(e) > y), old = sh.cloneNode(true); old.classList.remove('sh'); K.$$('input', old).forEach(e => { e.removeAttribute('id'); e.placeholder = ''; e.value = ''; }); Object.assign(old.style, { visibility: '', left: 0, right: 'auto', top: 0, bottom: 'auto', width: S.w + 'px', height: S.h + 'px', transform: '', background: 'none' });
 K.buzz(); K.flip([...rows(), list.nextElementSibling], () => list.insertBefore(r, next || null), 'shift'); made = !K.calm; slide(false); K.say(y == null ? '연도가 없으면 맨 끝의 때 모름으로 감' : '시트가 줄이 되어 연도 순서의 제자리에 앉음', '연도 순서의 제자리에 나타남');
 sit(r, { ...S, r: 28 }, [[t[0], b.x + 21, b.cy], [t[1], a.x + 22, a.cy]], 'slow', old); nm.value = yr.value = ''; pick(0); ready(); });
"""
EVENT_DEMO = r"""
const [nm, yr] = K.$$('.sh input'), type = async (e, t, ms = 60) => { await D.tap(e); for (const c of t) { e.value += c; e.dispatchEvent(new Event('input', { bubbles: true })); await D.wait(ms); } }, add = () => K.$$('main button').find(b => b.textContent === '새 사건');
await D.wait(300); await D.tap(add()); await D.wait(600); await type(nm, '등대선 충돌'); await type(yr, '320'); await D.wait(200); D.mark('시트'); await D.tap('.go'); await D.wait(1300); D.mark('앉음');
D.say('이번에는 더 앞의 해'); await D.tap('[aria-label="새 사건"]'); await D.wait(500); await type(nm, '첫 등대선', 45); await type(yr, '312', 45); await D.tap('.go'); await D.wait(1200);
"""

# ── 휴지통: 줄을 누르면 그 줄의 메뉴, 오른쪽 글자는 바로 복원. 확인 창은 그 줄에서 펼쳐진다. 복원하면 옆으로, 지우면 그 자리에서 사라진다 ──
BIN = [("user", "겨울섬의 선장", "인물 · 28일 남음", "위키 › 인물의 원래 자리로"), ("pen", "대사 「거기 누구야」", "1장 · 12일 남음", "「1장 · 첫 번째 등」의 원래 자리로"), ("user", "늦봄의 선장", "인물 · 9일 남음", "위키 › 인물의 원래 자리로"), ("pin", "겨울섬", "장소 · 3일 남음", "위키 › 장소의 원래 자리로")]
def tr(i, a, b, to): return box(f'<div class="ask" role="button" tabindex="0" aria-label="{a} 메뉴" aria-haspopup="menu" style="flex: 1 1 0; min-width: 0; min-height: 64px; display: flex; align-items: center; gap: 12px; cursor: pointer">{I(i, 20, "sub")}' + col(f'<span class="nx" style="font-size: 15px; line-height: 22px; font-weight: 500; align-self: flex-start">{a}</span>' + sub(b), 0, "flex: 1 1 0; min-width: 0") + "</div>" + quiet("복원", st="font-weight: 600; color: var(--on)", edge="right", label=f"{a} 복원"), "display: flex; align-items: center; gap: 12px; min-height: 64px; position: relative; isolation: isolate", extra=f' class="tr" data-to="{to}"')
def window():
    """펼쳐지는 확인 창. 제목은 세 조각(앞 · 이어지는 글 · 뒤), 색과 글은 움직임 코드가 넣는다."""
    d = s.dialog("확인", "설명", "실행", "position: absolute; left: 32px; right: 32px; top: 272px; visibility: hidden; ").replace("background: var(--sheet); ", "").replace("<section ", '<section class="win" inert ', 1)
    i, j = d.index("<h1"), d.index("</h1>") + 5; w = 'style="display: inline-block; white-space: pre"'
    t = d[i:j].replace("확인", f'<span data-in=".65" class="q0" {w}></span><span class="to" {w}></span><span data-in=".65" class="q1" {w}></span>')
    return DIM + d[:i] + SF + t + d[j:].replace("<p ", "<p data-in ", 1).replace("<div ", "<div data-in ", 1)
def trash_html():
    none = box(h1("휴지통 비어 있음", 22), "visibility: hidden; margin-top: auto", extra=' class="none"')
    return roll(s.main(s.cbar("휴지통", icon("more", "더 보기")) + s.body(para("30일 뒤 영구 삭제", "font-size: 15px; line-height: 24px; color: var(--sub)") + box("".join(tr(*r) for r in BIN), "display: flex; flex-direction: column", extra=' class="tl"') + none, 24, 12))) + s.toast("복원됨", "열기", "position: absolute; left: 24px; right: 24px; bottom: 24px; visibility: hidden; ").replace("<div ", '<div class="tst" role="status" inert ', 1) + x.menu([("undo", "복원", "sub", 0), None, ("trash", "영구 삭제", "danger", 0)], "left: 24px; top: 0; visibility: hidden; ").replace("<div ", '<div class="mn" inert ', 1) + window()
TRASH_CSS = CSS_ + WIN_CSS + ".rh{position:absolute;inset:0 -12px;border-radius:16px;background:var(--fill);z-index:-1}\n"
WIN_JS = r"""
/* 창의 글과 색을 넣는다. [앞, 이어지는 글, 뒤], 설명, 버튼, 빨강인지 */
const win = K.$('.win'), dim = K.$('.dim'), [no, yes] = K.$$('button', win), name = K.$('.to', win); let since = 0;
const fillWin = ([a, b, c], d, act, red) => { K.$('.q0', win).textContent = a; name.textContent = b; K.$('.q1', win).textContent = c; K.$('p', win).textContent = d; K.$('span', yes).textContent = act; yes.style.background = `var(--${red ? 'danger' : 'on'})`; win.setAttribute('aria-label', a + b + c); since = K.t; };
const early = () => K.t - since < 300;   /* 창이 뜬 뒤 0.3초는 실행을 받지 않는다(연달아 눌림 막기) */
"""
TRASH = JS + UNFOLD + WIN_JS + r"""
const list = K.$('.tl'), none = K.$('.none'), tst = K.$('.tst'), rows = () => K.$$('.tr', list), U = unfold(win, ['bg', 'sheet'], dim); let row, kind, tm;
const KIND = { kill: [' 영구 삭제', () => '복원 불가', '영구 삭제', true], back: [' 복원', r => r.dataset.to, '복원', false] };
const fill = r => { if (!r.isConnected) return; K.flip(rows().filter(e => e !== r), () => r.remove(), 'base'); if (!rows().length) { none.style.visibility = ''; K.set(none, { o: 0 }); K.after(160, () => K.to(none, { o: 1 })); } };
const tell = on => { tm && tm(); tm = null; tst.inert = !on; if (on) { if (tst.style.visibility) K.set(tst, { y: K.calm ? 0 : 24, o: 0 }); tst.style.visibility = ''; K.to(tst, { y: 0, o: 1 }); tm = K.after(6000, () => tell(false)); } else K.to(tst, { o: 0 }, 'fast').then(() => { if (tst.inert) tst.style.visibility = 'hidden'; }); };
/* 복원: 창이 줄로 접힌 뒤 그 줄만 옆으로 빠지고, 빠져나간 뒤에 아래가 메운다 */
const back = r => { K.buzz(); K.say('복원한 줄은 옆으로 빠지고 아래가 메움', '복원한 줄이 사라지고 아래가 메움'); const g = K.ghost(r); r.style.visibility = 'hidden'; K.to(g, { x: 475 }, [1, 400], { x: 300 }); K.after(K.calm ? 0 : 120, () => K.to(g, { o: 0 }, 'fast').then(() => g.remove())); K.after(K.calm ? 120 : 170, () => fill(r)); tell(true); };
/* 줄이 그 자리에서 확인 창으로 커진다. 줄의 이름은 창의 제목이 된다 */
const ask = (r, k) => { if (r.inert || U.on) return; const rh = K.$('.rh', r); rh && rh.remove(); const n = K.$('.nx', r), own = /「/.test(n.textContent), q = KIND[k]; row = r; kind = k; fillWin([own ? '' : '「', n.textContent, (own ? '' : '」') + q[0]], q[1](r), q[2], q[3]); tell(false); if (U.q() < .01) win.style.top = clamp(K.box(r).y, 72, stage.offsetHeight - win.offsetHeight - 24) + 'px'; U.open(r, n, name, 16); K.say('줄이 그 자리에서 확인 창으로 펼쳐짐', '확인 창이 나타남'); };
/* 줄의 메뉴. 앱의 다른 줄과 같다: 누른 줄이 옅게 밝아지고 아래에 뜬다. 밖을 누르면 닫힘 */
const mn = K.$('.mn'), [mb, mk_] = K.$$('button', mn); let mr = null;
const less = () => { if (!mr) return; const r = mr, h = K.$('.rh', r); mr = null; mn.inert = true; r.removeAttribute('data-anchor'); K.to(mn, { o: 0, s: K.calm ? 1 : .96 }, 'fast').then(() => { if (!mr) mn.style.visibility = 'hidden'; }); K.to(h, { o: 0 }, 'fast').then(() => h.remove()); };
const menu = r => { if (r.inert || U.on) return; if (mr) { less(); return; } tell(false); mr = r; const b = K.box(r), H = mn.offsetHeight, up = b.b + 16 + H > stage.offsetHeight - 24; Object.assign(mn.style, { top: (up ? b.y - 16 - H : b.b + 16) + 'px', visibility: '', transformOrigin: up ? '24px 100%' : '24px 0' }); mn.inert = false; r.dataset.anchor = ''; const h = r.insertBefore(mk('<i class="rh"></i>'), r.firstChild); K.set(h, { o: 0 }); K.to(h, { o: 1 }, 'fast'); K.set(mn, { o: 0, s: K.calm ? 1 : .92 }); K.to(mn, { o: 1, s: 1 }, 'fast'); K.say('줄을 누르면 다른 목록과 같은 메뉴'); };
K.on(mb, 'click', () => { const r = mr; less(); r && ask(r, 'back'); }); K.on(mk_, 'click', () => { const r = mr; less(); r && ask(r, 'kill'); }); K.on(stage, 'pointerdown', e => { if (mr && !mn.contains(e.target)) { const r = mr; less(); r.shut = K.t; } }, true);
const shut = () => { if (!U.on) return; U.shut(); K.say('취소 · 창이 줄로 접힘', '취소 · 창이 사라짐'); };
const go = () => { if (!U.on || early()) return; const r = row; r.inert = true; if (kind === 'back') { const stop = K.every(() => { if (U.q() < .004 && r.style.visibility !== 'hidden') { stop(); back(r); } }); U.shut(); return; }
 U.gone = true; K.buzz(); K.say('줄로 접히며 사라지고 아래가 메움', '줄이 사라지고 아래가 메움'); const stop = K.every(() => { if (U.q() < .3) { stop(); fill(r); } }); U.shut(); };
K.on(list, 'click', e => { const r = e.target.closest('.tr'); if (r) e.target.closest('button') ? ask(r, 'back') : e.target.closest('.ask') && !(K.t - r.shut < 400) && menu(r); }); K.on(list, 'keydown', e => { if (e.key === 'Enter' && e.target.matches('.ask')) menu(e.target.closest('.tr')); });
K.on(no, 'click', shut); K.on(yes, 'click', go); K.on(dim, 'click', shut); K.on(K.$('button', tst), 'click', () => { tell(false); K.say('원래 자리의 페이지로 이동'); }); K.on(document, 'keydown', e => { if (e.key === 'Escape') { less(); shut(); } });
"""
TRASH_DEMO = r"""
const r = t => K.$$('.tl .tr').find(e => K.$('.nx', e).textContent.includes(t)), b = t => K.$$('.win button').filter(e => e.textContent === t).at(-1);   /* 창 속에는 접힌 줄의 사본도 있다 */
await D.wait(400); D.say('복원'); await D.tap(K.$('button', r('거기 누구야'))); await D.wait(900); D.mark('복원 확인'); await D.tap(b('복원')); await D.wait(1400); D.mark('복원됨');
const mi = i => K.$$('.mn button')[i]; await D.tap([170, K.box(r('늦봄')).cy]); await D.wait(800); D.mark('메뉴'); await D.tap([400, 560]); await D.wait(500);
await D.tap([170, K.box(K.$$('.tl .tr').at(-1)).cy]); await D.wait(500); await D.tap(mi(1)); await D.wait(900); D.mark('확인'); await D.tap(b('영구 삭제')); await D.wait(1000); D.mark('삭제됨');
"""
# ── 숨기기와 숨김 해제: 프로젝트 설정의 줄에서 확인 창이 펼쳐진다 ──
def hide_html():
    p = s.c_project(); a = s.HIDE(); assert a in p
    return p.replace(a, cls(a, "hd").replace('<path d="M8.500', '<path class="shk" d="M8.500', 1)) + window()
HIDE = JS + UNFOLD + WIN_JS + r"""
const hd = K.$('.hd'), U = unfold(win, ['fill', 'sheet'], dim), [t, d] = words(hd), shk = K.$('.shk', hd), L = shk.getTotalLength(); let hid = false;
shk.style.strokeDasharray = `${L} ${L}`; const ring = dial({ x: 4 }, v => { shk.style.strokeDashoffset = v.x; }); ring.draw();   /* 고리의 끝 4를 감추면 열린 자물쇠 */
const TX = [['숨기기', '홈 · 목록 · 검색에서 사라짐 · 지문이나 기기 잠금으로 열기', '기기 잠금으로 열기'], ['숨김 해제', '홈 · 목록 · 검색에 다시 보임 · 잠금 없이 열림', '숨긴 프로젝트에만 보임']];
const ask = () => { if (U.on || hd.inert) return; const [a, b] = TX[+hid]; fillWin(['「유리등 항로」 ', a, ''], b, a, false); if (U.q() < .01) win.style.top = clamp(K.box(hd).y - 40, 72, stage.offsetHeight - win.offsetHeight - 24) + 'px'; U.open(hd, t, name, 16); K.say('누른 줄이 확인 창으로 펼쳐짐', '확인 창이 나타남'); };
const shut = () => { if (!U.on) return; U.shut(); K.say('취소 · 창이 줄로 접힘', '취소 · 창이 사라짐'); };
const go = () => { if (!U.on || early()) return; hd.inert = true; U.shut(); K.buzz(); const stop = K.every(() => { if (U.q() > .004 || hd.style.visibility === 'hidden') return; stop(); hid = !hid; hd.inert = false; ring.go({ x: hid ? 0 : 4 }, 'base'); swap(t, TX[+hid][0]); swap(d, TX[+hid][2]); K.say(hid ? '숨김 · 줄이 「숨김 해제」로 바뀌고 고리가 닫힘' : '숨김 해제됨 · 고리가 열림'); }); };
K.on(hd, 'click', ask); K.on(no, 'click', shut); K.on(yes, 'click', go); K.on(dim, 'click', shut); K.on(document, 'keydown', e => { if (e.key === 'Escape') shut(); });
"""
HIDE_DEMO = r"""
const b = t => K.$$('.win button').find(e => e.textContent === t);
await D.wait(400); await D.tap('.hd'); await D.wait(900); D.mark('숨기기 확인'); await D.tap(b('취소')); await D.wait(700); await D.tap('.hd'); await D.wait(700); await D.tap(b('숨기기')); await D.wait(1300); D.mark('숨김');
await D.tap('.hd'); await D.wait(900); D.mark('해제 확인'); await D.tap(b('숨김 해제')); await D.wait(1300); D.mark('해제됨');
"""

# ── 펼친 화면: 메모를 사이드바의 원고 · 위키로 ───────────
def give_html():
    N = [*s.NOTES, s.SENT]; top = row(h1("메모") + box(icon("plus", "새 메모", 20), "margin: 0 -14px 0 auto"), 0, "margin: -6px 0; flex: none"); W = [*NOTE_WHEN[:3], NOTE_WHEN[3] + " · 「유리등 항로」로 보냄"]; D = [*DOC, para("늦봄에 떠난 배는 돌아온 기록이 없다. 조합의 명부에도 이름만 남았다.")]
    d2 = lambda i, b, c: f"{b} · {c}" if i == 3 else f"{c} · {b}"
    left = f'<div style="width: 300px; flex: none; box-sizing: border-box; padding: 12px 32px 0; display: flex; flex-direction: column">{top}<div style="height: 16px; flex: none"></div>' + box("".join(nr(a, d2(i, b, c), "", i).replace('class="it nr"', f'class="it nr hold{" on" if i == 0 else ""}" data-w="{c}" data-h="{NOTE_WHEN[i]}"', 1) for i, (a, b, c) in enumerate(N)), "display: flex; flex-direction: column", extra=' class="nl"') + "</div>"
    dc = "".join(f'<div class="dc"{" inert" if i else ""} style="{"visibility: hidden; " if i else ""}position: absolute; inset: 0; padding: 12px 32px 0; display: flex; flex-direction: column; gap: 16px">{col(h1(n[0], 22) + s.when(W[i]).replace("<span", '<span class="wh"', 1), 4)}{D[i]}</div>' for i, n in enumerate(N))
    kinds = '<div data-g="kind" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">' + "".join(s.chip(t, t == "용어", "text-align: center") for t in ("인물", "장소", "세력", "용어", "사건")) + "</div>"
    win = '<section class="win" role="dialog" aria-label="프로젝트로 보내기" inert style="visibility: hidden; position: absolute; right: 12px; top: 80px; width: 320px; box-sizing: border-box; padding: 24px; display: flex; flex-direction: column; gap: 12px">' + SF + h1("프로젝트로 보내기", 22, "align-self: flex-start") + fade(col(sub("프로젝트") + row(s.chip("유리등 항로", True) + s.chip("겨울 우편국"), 8).replace("<div", '<div data-g="proj"', 1), 8)) + fade(col(sub("페이지 종류") + kinds, 8)) + fade(primary("보내기", st="width: 100%")) + "</section>"
    say = s.toast('<span class="tt">위키로 보냄</span>', "되돌리기", "position: absolute; left: 280px; right: 32px; bottom: 24px; visibility: hidden; ").replace("<div ", '<div class="tst" role="status" inert ', 1)
    mn = x.menu([("right", "프로젝트로 보내기", "sub", 0), None, ("trash", "삭제", "danger", 0)], "right: 12px; top: 80px; visibility: hidden; ").replace("<div ", '<div class="mn" inert ', 1)
    return s.side("note", ch=False) + s.omain(s.bar("", s.acts(pin="tack")) + row(left + f'<div style="flex: 1 1 0; min-width: 0; position: relative">{dc}</div>', 0, "flex: 1 1 0; align-items: stretch")) + mn + win + say
# 사이드바의 면은 빛(.fx)의 뒤로 보낸다. 그래야 줄의 테두리를 도는 빛이 보인다
GIVE_CSS = CSS_ + WIN_CSS + """.frame::before{content:"";position:absolute;left:8px;top:8px;bottom:8px;width:240px;border-radius:28px;background:var(--fill)}.stage nav{background:transparent!important;position:relative;z-index:0}
.lt{position:absolute;border-radius:16px;background:var(--pick);box-shadow:inset 0 0 0 2px var(--accent);opacity:0;z-index:-1;pointer-events:none}.nr{transition:background-color .15s}.nl .nr.on{background:var(--sel)}
"""
GIVE = JS + UNFOLD + r"""
const nav = K.$('nav'), list = K.$('.nl'), rows = () => K.$$('.nr', list), docs = K.$$('.dc'), win = K.$('.win'), tst = K.$('.tst'), U = unfold(win, ['menu', 'menu']), SIDE = K.box(nav).r, CW = 208, folds = K.$$('nav > div').filter(e => /^(원고|위키)/.test(e.textContent)), name = t => K.$('span', t).textContent, ro = n => n + '로';
const lt = new Map(folds.map(e => { const i = document.createElement('i'), a = K.box(nav), b = K.box(e); i.className = 'lt'; Object.assign(i.style, { left: b.x - a.x + 'px', top: b.y - a.y + 'px', width: b.w + 'px', height: b.h + 'px' }); nav.append(i); K.set(i, { o: 0 }); return [e, i]; })), light = (e, o) => e && K.to(lt.get(e), { o }, 'fast');
let c = null, fly = null, last = null, bye; K.set(tst, { o: 0, y: 16 }); rows().forEach(e => { e.d0 = words(e)[1].textContent; }); const wh = r => K.$('.wh', docs[rows().indexOf(r)]); rows().forEach(e => { e.h0 = wh(e).textContent; });
/* ── 메모 고르기. 오른쪽 글만 교대한다 ── */
const pick = e => { if (e.classList.contains('on')) return; const i = rows().indexOf(e); rows().forEach(r => r.classList.toggle('on', r === e)); docs.forEach((x, j) => { x.inert = i !== j; if (i === j) { x.style.visibility = ''; K.set(x, { o: 0 }); K.after(70, () => K.to(x, { o: 1 }, 'base')); } else K.to(x, { o: 0 }, 'fast').then(() => { if (x.inert) x.style.visibility = 'hidden'; }); }); };
K.on(list, 'click', e => { const r = e.target.closest('.nr'); r && pick(r); });
/* ── 종이. 메모의 사본이 작은 종이가 되어 다닌다. 메모는 목록에 그대로 남는다. q = 떠난 크기(0) → 작은 종이(100) ── */
const sheet = (row, b, q) => { const g = K.ghost(row, 'lifted up'); g.classList.remove('on'); Object.assign(g.style, { left: 0, top: 0, opacity: '' }); return { row, g, b, q: spr({ x: q }) }; };
const size = o => { const m = K.get(o.q).x / 100; Object.assign(o.g.style, { width: mix(o.b.w, CW, m) + 'px', height: mix(o.b.h, 64, m) + 'px' }); };
const settle = undo => { const f = fly; if (!f) return; fly = null; f.stop(); f.g.remove(); K.set(f.row, { o: 1 }); if (f.land && !undo) f.land(); };
const go = (o, to, q, v, land) => { const near = far => { const p = K.get(o.g), f = o.land; if (f && (far || Math.hypot(p.x - to.x, p.y - to.y) < 14)) { o.land = null; f(); } }; fly = o; o.land = land; o.stop = K.every(() => { size(o); near(); });
 Promise.all([K.to(o.g, to, 'base', v), K.to(o.q, { x: q })]).then(() => { if (fly !== o) return; near(true); q ? K.to(o.g, { o: 0 }, 'fast').then(() => fly === o && settle()) : settle(); }); };
const home = (o, v) => { const b = K.box(o.row); o.b = { ...o.b, w: b.w, h: b.h }; o.g.classList.remove('up'); go(o, { x: b.x, y: b.y, s: 1 }, 0, v); }, door = t => { const b = K.box(t); return { x: b.cx - CW / 2, y: b.cy - 32, s: .4 }; };
const count = (t, d) => { const e = K.$$('span', t).pop(), n = e.n = (e.n ?? +e.textContent) + d; K.to(e, { o: 0, y: K.calm ? 0 : -6 * d }, [1, 4200]).then(() => { if (e.n !== n) return; e.textContent = n; K.set(e, { y: K.calm ? 0 : 6 * d }); K.to(e, { o: 1, y: 0 }, 'fast'); }); }, mark = (r, t) => { r.sent = t; swap(words(r)[1], t ? `${ro(t)} 보냄 · ${r.dataset.w}` : r.d0); swap(wh(r), t ? `${r.dataset.h} · 「유리등 항로」로 보냄` : r.h0); };
/* ── 보내기: 종이가 줄로 빨려 든다. 끌어다 놓은 것(at = 놓은 손가락)이면 닿는 순간 그 줄의 테두리가 빛난다 ── */
const give = (o, t, v, p, at) => { const n = name(t); K.to(o.row, { o: 1 }, 'fast'); last = { row: o.row, t, was: o.row.sent }; mark(o.row, n); note(ro(n) + ' 보냄'); K.say(`종이가 ${n}로 들어가고 ${at ? '그 줄의 테두리가 빛남' : '개수가 오름'}`, ro(n) + ' 보냄 · 메모는 남아 있음');
 go(o, door(t), 100, v, () => { K.to(o.g, { o: 0 }, 'fast'); K.buzz(); at && K.ring(t, { p, x: at.x, y: at.y, pad: [0, 0], r: 16 }); count(t, 1); folds.forEach(e => light(e, 0)); }); };
const note = (t, act = true) => { bye && bye(); K.$('.tt').textContent = t; see(K.$('button', tst), act); tst.style.visibility = ''; tst.inert = false; K.to(tst, { o: 1 }, 'fast'); K.to(tst, { y: 0 }); bye = K.after(8000, hush); };
const hush = () => { bye && bye(); bye = null; tst.inert = true; K.to(tst, { o: 0, y: 8 }, 'fast').then(() => { if (tst.inert) { tst.style.visibility = 'hidden'; K.set(tst, { y: 16 }); } }); };
K.on(K.$('button', tst), 'click', () => { if (!last) return; const { row, t, was } = last, f = fly && fly.row === row && fly.land ? K.get(fly.g) : null; last = null; settle(true); hush(); folds.forEach(e => light(e, 0)); if (!f) count(t, -1); mark(row, was); K.set(row, { o: .4 }); const o = sheet(row, K.box(row), 100); size(o); K.set(o.g, f ? { x: f.x, y: f.y, s: f.s } : { ...door(t), o: 0 }); K.to(o.g, { o: 1 }, 'fast'); K.say('되돌리기 · 보낸 사본이 메모로 돌아옴'); home(o); });
/* ── 끌기 ── */
const place = () => { const g = c.gp, t = g.x > 0 && g.x < SIDE ? folds.find(e => { const b = K.box(e); return g.y >= b.y && g.y < b.b; }) : null; if (t === c.t) return; folds.forEach(e => light(e, e === t ? 1 : .3)); c.t = t; if (t) { K.buzz(); K.say(name(t) + ' 줄이 밝아짐 · 놓으면 보내짐'); } };
K.drag(list, { from: '.nr', hold: true, start: g => { const f = fly && fly.row === g.el ? fly : null, B = K.box(g.el), at = f ? K.get(f.g) : B, q = f ? K.get(f.q).x : 0; settle(); menu(false); U.on && fold(); c = Object.assign(sheet(g.el, B, q), { gp: g, t: undefined, off: spr({ x: at.x - g.x - 16, y: at.y - g.y - 12 }) }); size(c); K.to(c.off, { x: 0, y: 0 }); K.to(c.q, { x: 100 }); K.to(g.el, { o: .4 }, 'fast'); K.buzz(); K.say('메모가 작은 종이로 떠오름 · 원고와 위키가 옅게 밝아짐');
  const o = c, draw = () => { const p = K.get(o.off); size(o); K.set(o.g, { x: g.x + 16 + p.x, y: g.y + 12 + p.y }); }; o.stop = K.every(draw); draw(); place(); },
 move: place, end: g => { const o = c, v = { x: g.vx, y: g.vy }; c = null; o.stop(); if (o.t) return give(o, o.t, v, K.power(g), { x: g.x, y: g.y }); folds.forEach(e => light(e, 0)); home(o, v); K.say('밖에 놓으면 제 줄로 돌아감'); },
 cancel: () => { const o = c; c = null; o.stop(); folds.forEach(e => light(e, 0)); home(o); K.say('취소 · 제 줄로 돌아감'); } });
/* ── 더 보기로: 메뉴의 첫 줄이 같은 오른쪽 끝에서 창으로 펼쳐지고, 보내면 창이 종이로 오므라들어 같은 길로 간다 ── */
const more = K.$$('[aria-label="더 보기"]').pop(), mn = K.$('.mn'), ms = K.$$('button', mn); let mo = false; mn.style.transformOrigin = 'calc(100% - 24px) -24px';
const menu = on => { if (mo === on) return; mo = on; mn.inert = !on; on ? more.setAttribute('data-anchor', '') : more.removeAttribute('data-anchor'); if (on) { mn.style.visibility = ''; K.set(mn, { s: K.calm ? 1 : .92, o: 0 }); K.to(mn, { s: 1, o: 1 }, 'fast'); } else K.to(mn, { o: 0, s: K.calm ? 1 : .96 }, 'fast').then(() => { if (!mo) mn.style.visibility = 'hidden'; }); }, fold = () => { U.gone = true; return U.shut([1, 900]); };
K.on(more, 'click', () => { if (U.on || K.t - more.shut < 400) return; menu(true); K.say('더 보기의 첫 줄 = 프로젝트로 보내기'); }); K.on(ms[1], 'click', () => { menu(false); K.say('이 시안에서는 보내기만'); });
K.on(ms[0], 'click', () => { K.set(mn, { s: 1, o: 1 }); U.open(mn, K.$('span', ms[0]), K.$('h1', win), 24); mo = false; mn.inert = true; more.removeAttribute('data-anchor'); K.set(mn, { o: 0 }); K.say('누른 줄이 그 자리에서 창으로 펼쳐짐', '창이 나타남'); });
K.on(root, 'pointerdown', e => { if (mo && !mn.contains(e.target)) { menu(false); if (more.contains(e.target)) more.shut = K.t; } }, true);
K.$$('[data-g]', win).forEach(g => K.on(g, 'click', e => { const b = e.target.closest('button'); b && chip(K.$$('button', g), b); }));
K.on(root, 'pointerdown', e => { if (U.on && !win.contains(e.target)) { fold(); if (more.contains(e.target)) more.shut = K.t; K.say('밖을 누르면 접힘'); } }, true); K.on(document, 'keydown', e => { if (e.key !== 'Escape') return; menu(false); if (U.on) fold(); });
K.on([...win.children].pop(), 'click', () => { if (!U.on) return; const row = K.$('.nr.on'), P = K.box(win), t = folds[1], proj = K.$('[data-g=proj] [aria-pressed=true]').textContent; if (proj !== '유리등 항로') { fold(); last = null; note(proj + '으로 보냄', false); return K.say('다른 프로젝트는 창만 접히고 알림이 뜸'); }
 settle(); const was = win.cloneNode(true), clip = mk('<div style="position: absolute; inset: 0; overflow: hidden; border-radius: 16px"></div>'); K.$('.sf', was).remove(); Object.assign(was.style, { left: 0, top: 0, visibility: '', opacity: '' }); clip.append(was);   /* 창에 있던 것은 종이에 실려 옅어지고, 그다음 메모의 글이 나타난다 */
 U.drop(); const o = sheet(row, P, 0); K.set(o.g, { x: P.x, y: P.y }); size(o); [...o.g.children].forEach(e => { K.set(e, { o: 0 }); K.after(80, () => K.to(e, { o: 1 }, 'fast')); }); o.g.append(clip); K.to(clip, { o: 0 }, [1, 2600]).then(() => clip.remove()); light(t, 1); give(o, t); });
"""
GIVE_DEMO = r"""
const r = t => K.$$('.nr').find(e => e.textContent.includes(t)), f = t => K.$$('nav > div').find(e => e.textContent.startsWith(t)), at = e => K.box(e).cy;
await D.wait(300); D.say('메모를 꾹 누름'); await D.hold(r('안개 소리')); await D.wait(300); await D.move([150, at(f('원고'))], 650); await D.wait(400); await D.move([140, at(f('위키'))], 350); await D.wait(400); D.mark('밝아짐'); await D.up(); await D.wait(1500); D.mark('보냄');
await D.tap('.tst button'); await D.wait(1200);
await D.tap(K.$$('[aria-label="더 보기"]').at(-1)); await D.wait(500); D.mark('메뉴'); await D.tap(K.$('.mn button')); await D.wait(900); D.mark('창'); await D.tap([...K.$('.win').children].pop()); await D.wait(1500);
"""
BOARDS = [("목록 · 메모 · 검색 · 타임라인 | 줄이 생기고 옮겨 앉기", [
  board("Memo", "메모 추가와 고정", memo_html, sep.on(memo_js)() + MEMO, MEMO_DEMO, MEMO_CSS, note="여러 줄 쓰고 오른쪽 버튼으로 저장 · 메모를 열어 상단에 고정"),
  board("Event", "새 사건이 제자리로", event_html, sep.on(event_js)() + EVENT, EVENT_DEMO, EVENT_CSS, note="새 사건 · 이름과 연도 쓰고 만들기"),
  board("Time", "제안 · 사건 끌어 옮기기", lambda: tl(EV), TIME, TIME_DEMO, TIME_CSS, note="사건을 꾹 눌러 끌기 · 마우스는 바로 끌기"),
  board("Trash", "복원과 영구 삭제", trash_html, TRASH, TRASH_DEMO, TRASH_CSS, note="복원 누르기 · 줄을 눌러 메뉴 · 영구 삭제"), board("Hide", "숨기기와 숨김 해제", hide_html, HIDE, HIDE_DEMO, TRASH_CSS, note="숨기기 줄을 누르기")]),
 ("목록 · 메모 · 검색 · 타임라인 | 찾기와 보내기", [
  board("Find", "글자마다 바뀌는 검색", find_html, sep.on(find_js)() + FIND, FIND_DEMO, FIND_CSS, note="검색란에 등 · 등불 · 등대지기 쳐 보기"),
  board("Give", "제안 · 메모를 프로젝트로", give_html, GIVE, GIVE_DEMO, GIVE_CSS, "open", note="메모를 꾹 눌러 왼쪽 원고나 위키로 끌기 · 더 보기의 프로젝트로 보내기")])]
