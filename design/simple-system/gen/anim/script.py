"""원고: 블록 끌어 옮기기 (견본). 다른 화면도 이 모양을 따른다."""
from anim.kit import *
MORE = [lambda: s.say("하늬", "그럼 누구 거지?"), lambda: s.note("등불이 한 번 깜빡인다."), lambda: s.say("무진", "이 배에 우리 말고 누가 또 있지?"), lambda: s.say("하늬", "등을 꺼 볼게요."), lambda: s.say("무진", "안 돼. 끄면 돌아올 길이 없어.")]
def bk(x):
    w = re.search(r'say w(\d)', x); c = {"1": "vi pk vi", "2": "sk gr sk"}[w[1]] if w else "vi am sk"
    return f'<div class="bk hold" data-hue="{c}" style="flex: none">{x}</div>'
def drag_html():
    return s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기")) + scroll("".join(bk(f()) for f in s.LINES + MORE), cls="list") + s.composer(24))
DRAG = r"""
const sc = K.$('.list');
K.sort(sc, { items: '.bk', scroller: sc, skip: 'a', hue: e => e.dataset.hue.split(' '),
 onPick: () => K.say('들어 올림 · 1.02배와 그림자, 진동 한 번'),
 onMove: () => K.say('가운데를 넘으면 이웃이 비켜 줌'),
 onDrop: (el, a, b) => K.say(a === b ? '제자리로 돌아감' : '떨어진 자리의 테두리가 한 바퀴 빛남', '새 자리에 놓임'),
 onCancel: () => K.say('취소 · 모두 원래 자리로') });
"""
DRAG_DEMO = r"""
const b = K.$$('.bk');
await D.wait(300); D.say('블록을 꾹 누름'); await D.hold(b[1]); await D.move(b[3], 800); await D.wait(250); D.mark('비켜 줌'); await D.by(0, 40, 300); await D.up(); await D.wait(900);
D.say('아래 끝에 대고 있으면 스스로 스크롤'); const c = K.$$('.bk')[2]; await D.hold(c); await D.move([240, 590], 700); await D.wait(1400); D.mark('스크롤'); await D.up(); await D.wait(900);
"""
# ── 장 순서 변경
def order_html():
    def r(a, b): return box(col(f'<span class="ti" style="font-size: 15px; line-height: 22px; font-weight: 500"><span class="no"><i>{a[0]}</i></span>{a[1:]}</span>' + sub(b), 0, "flex: 1 1 0; min-width: 0") + handle(f"{a} 옮기기"), "display: flex; align-items: center; gap: 12px; min-height: 64px", extra=' class="od"')
    return s.main(s.cbar("", quiet("완료", st="font-weight: 600; color: var(--on)")) + s.body(h1("순서 변경") + box("".join(r(a, b) for a, b, _ in s.CHAP), "", extra=' class="ol"'), 24, 12))
ORDER_CSS = ".od.lifted::before{inset:0 -12px;border-radius:16px}.no{display:inline-block;position:relative;font-variant-numeric:tabular-nums}.no i{display:inline-block;font-style:normal}.no i:not(:last-child){position:absolute;left:0;top:0}\n"
ORDER = r"""
let later;
/* 번호만 제자리에서 교대. 뒤로 밀린 장은 숫자가 위로, 앞으로 온 장은 아래로 넘어감 */
const number = () => { let k = 0; K.$$('.od').forEach((e, i) => { const n = K.$('.no', e), a = n.lastChild, t = String(i + 1), d = i + 1 > +a.textContent ? 1 : -1; if (a.textContent === t) return; const b = a.cloneNode(); b.removeAttribute('style'); b.textContent = t; n.append(b); K.set(b, { o: 0, y: 8 * d });
  const w = 50 * k++; K.after(w, () => K.to(a, { o: 0, y: K.calm ? 0 : -8 * d }, 'fast').then(() => a.remove())); K.after(w + 70, () => K.to(b, { o: 1, y: 0 })); K.$('.grab', e).setAttribute('aria-label', t + K.$('.ti', e).lastChild.data + ' 옮기기'); }); if (k) K.say('자리에 앉은 뒤 번호가 바뀜'); };
const soon = () => { later = K.after(320, number); };
K.sort(K.$('.ol'), { items: '.od', handle: '.grab', ring: { pad: [0, 12], r: 16 },
 onPick: () => { later && later(); K.say('손잡이를 잡으면 바로 들림'); }, onMove: () => K.say('이웃이 비켜 줌 · 번호는 아직 그대로'),
 onDrop: (el, a, b) => { K.say(a === b ? '제자리로 돌아감' : '떨어진 자리의 테두리가 한 바퀴 빛남', a === b ? '제자리로 돌아감' : '새 자리에 놓임'); soon(); }, onCancel: () => { K.say('취소 · 모두 원래 자리로'); soon(); } });
K.$$('button').filter(e => e.textContent === '완료').forEach(e => K.on(e, 'click', () => K.say('완료 · 바뀐 순서로 원고 목록에 돌아감')));
"""
ORDER_DEMO = r"""
const h = i => K.$('.grab', K.$$('.od')[i]);
await D.wait(400); await D.down(h(2)); await D.wait(200); await D.by(0, -70, 450); await D.wait(300); await D.by(0, -62, 400); await D.wait(250); D.mark('맨 위'); await D.up(); await D.wait(1300);
await D.down(h(1)); await D.by(-6, 66, 320); await D.up(); await D.wait(1300);
"""
# ── 꾹 눌러 메뉴 · 눌러서 옮기기. 같은 화면이고 시작하는 자리만 다르다
ITEMS = (("pen", "편집", "sub"), ("text", "지침으로 전환", "sub"), ("plus", "아래에 추가", "sub"), ("swap", "옮기기", "sub"), ("trash", "삭제", "danger"))
def hold_html():
    m = "".join(btn(I(i, 20, c) + f"<span>{t}</span>", f"display: flex; align-items: center; gap: 12px; min-height: 48px; padding: 0 16px; width: 100%; box-sizing: border-box; font-size: 15px; {'color: var(--danger)' if c == 'danger' else ''}", extra=' role="menuitem"') for i, t, c in ITEMS)
    menu = f'<div class="hm" role="menu" inert style="position: absolute; left: 68px; top: 72px; width: 232px; height: 256px; overflow: hidden; visibility: hidden; background: var(--menu); border-radius: 24px; box-shadow: 0 4px 24px #0000002e"><div class="hr" style="position: absolute; left: 0; bottom: 0; width: 232px; box-sizing: border-box; padding: 8px 0">{m}</div></div>'
    bar = '<footer class="mvb" inert style="visibility: hidden; position: absolute; inset: 0; box-sizing: border-box; padding: 0 24px; display: flex; align-items: center; justify-content: space-between">' + row(icon("up", "위로", st="background: var(--fill)") + icon("down", "아래로", st="background: var(--fill)"), 8) + row(second("취소") + primary("여기로 옮기기"), 8) + "</footer>"
    ln = s.line("여기로").split(">", 1)[1].rsplit("</div>", 1)[0].replace('<div style="', '<div class="ln" aria-hidden="true" style="visibility: hidden; ', 1).replace("left: 0; right: 0; top: -8px", "left: 24px; right: 24px; top: -8px", 1)
    return s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기")) + scroll("".join(bk('<i class="hl" aria-hidden="true"></i>' + f()) for f in s.LINES + MORE) + ln, cls="list") + f'<div class="ft" style="position: relative; flex: none">{s.composer(24)}{bar}</div>') + menu
HOLD_CSS = """.bk:not(.lifted){position:relative;z-index:0}.hl{position:absolute;inset:-8px -12px;border-radius:20px;background:var(--fill);opacity:0;z-index:-1}
.ft{box-shadow:0 -1px 0 var(--line)}.ft .cmp{box-shadow:none}.list{position:relative}.ln{z-index:2;pointer-events:none}
"""
HOLD = r"""
const sc = K.$('.list'), hm = K.$('.hm'), hr = K.$('.hr'), rows = K.$$('button', hr), cmp = K.$('.cmp'), bar = K.$('.mvb'), key = t => K.$$('button', bar).find(e => (e.getAttribute('aria-label') || e.textContent) === t), bks = () => K.$$('.bk', sc);
const q = document.createElement('i'), sm = (a, b, x) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };   /* q = 메뉴가 펼쳐진 정도(0-100)를 맡은 스프링 */
let own, up, shown = false, far = false, touch = true, dn, tm, stop, el, at, seen = false; K.set(hm, { o: 0 }); K.set(bar, { o: 0 }); K.$$('.hl').forEach(e => K.set(e, { o: 0 }));   /* 처음 값을 알려 둔다. 안 그러면 짧게 눌렀을 때 1에서 0으로 번쩍인다 */
const tint = (b, o) => K.to(K.$('.hl', b), { o }, 'fast');   /* 누르는 중 · 메뉴가 뜬 동안의 옅은 바탕 */
/* ── 메뉴: 블록의 가장자리에서 펼쳐지고 그 자리로 접힌다. 블록이 움직이면 붙어서 움직인다 ── */
const paint = () => { const p = K.calm ? 1 : Math.max(0, K.get(q).x / 100), b = K.box(own), e = b.cy + (up ? -1 : 1) * (own.offsetHeight / 2 + 8 + 8 * p), h = 256 * p; if (!K.calm) K.set(hm, { o: sm(0, .1, p) });   /* 글이 비치지 않게 처음부터 불투명 */
 Object.assign(hm.style, { top: (up ? e - h : e) + 'px', height: h + 'px', width: 232 * (.8 + .2 * p) + 'px' }); rows.forEach((r, i) => { const n = up ? rows.length - 1 - i : i; r.style.opacity = K.calm ? sm(.5, 1, K.get(hm).o) : sm(.2 + n * .1, .6 + n * .1, p); });
 if (shown && K.active && Math.hypot(K.active.dx, K.active.dy) > 8) { far = true; shut(); K.say('그대로 끌면 메뉴가 블록으로 접히고 옮기기로 이어짐'); } };
const open = b => { if (own !== b) K.set(q, { x: 0 }); own = b; shown = true; far = false; up = K.box(b).y >= 344; hr.style.bottom = up ? 0 : 'auto'; hr.style.top = up ? 'auto' : 0; rows[1].lastChild.textContent = K.$('.nt', b) ? '대사로 전환' : '지침으로 전환'; tint(b, touch ? 0 : 1); b.dataset.anchor = '';
 hm.style.visibility = ''; hm.inert = false; stop = stop || K.every(paint); K.calm && K.to(hm, { o: 1 }, 'fast'); K.to(q, { x: 100 }, [1, 620]); K.say('블록에서 메뉴가 펼쳐짐', '블록 옆에 메뉴가 나타남'); };
const shut = () => { if (!shown) return; shown = false; tint(own, 0); delete own.dataset.anchor; hm.inert = true; Promise.all([K.calm && K.to(hm, { o: 0 }, 'fast'), K.to(q, { x: 0 }, [1, 1500])]).then(() => { if (shown || !stop) return; stop(); stop = own = null; hm.style.visibility = 'hidden'; }); };
rows.forEach(r => K.on(r, 'click', () => { const b = own, t = r.textContent; if (!shown) return; shut(); t === '옮기기' ? enter(b) : K.say(`「${t}」 · 이 시안에서는 메뉴만`); }));
/* ── 누르는 동안: 바탕이 옅게 차오름(스크롤에 번쩍이지 않게 100ms 뒤에). 마우스는 꾹 누르면 메뉴, 바로 끌면 옮기기 ── */
const off = () => { tm && tm(); if (dn && !shown) tint(dn.b, 0); dn = tm = null; };
K.on(root, 'pointerdown', e => { if (hm.contains(e.target)) return; shut(); const b = e.target.closest('.bk'); touch = e.pointerType !== 'mouse'; if (!b || el || e.button || e.target.closest('a')) return; dn = { b, x: e.clientX, y: e.clientY }; const rest = 300 / K.slow; tm = K.after(100 / K.slow, () => { tint(b, 1); tm = touch ? null : K.after(rest, () => { K.buzz(); open(b); }); }); }, true);
K.on(document, 'pointermove', e => { if (dn && !shown && !K.active && Math.hypot(e.clientX - dn.x, e.clientY - dn.y) > 4) off(); }); K.on(document, 'pointerup', off); K.on(document, 'pointercancel', off);
K.on(sc, 'scroll', () => { if (!K.active) shut(); }); K.on(document, 'keydown', e => { if (e.key === 'Escape') el ? leave(false) : shut(); });
const shine = (e, p, x, y) => { const b = K.box(e); K.ring(e, { p, x, y }); K.jolt(b.cx, b.cy, bks().filter(k => k !== e), p); };
/* 끌기 시작 전에는 가장자리에 있어도 스크롤하지 않게, 스크롤 상자를 한 겹 감싼다 */
const gate = { getBoundingClientRect: () => sc.getBoundingClientRect(), get scrollTop() { return sc.scrollTop; }, set scrollTop(v) { if (far) sc.scrollTop = v; } };
K.sort(sc, { items: '.bk', scroller: gate, skip: 'a', when: () => !el, ring: false,
 onPick: e => { if (touch) open(e); else { far = true; shut(); tint(e, 0); K.say('들어 올림'); } }, onMove: () => K.say('가운데를 넘으면 이웃이 비켜 줌'),
 onDrop: (e, a, b, g) => { if (!far) { tint(e, 1); return K.say('손을 떼면 메뉴가 남음'); } shine(e, K.power(g), g.x, g.y); K.say(a === b ? '제자리로 돌아감' : '떨어진 자리의 테두리가 한 바퀴 빛남', a === b ? '제자리로 돌아감' : '새 자리에 놓임'); }, onCancel: () => { shut(); K.say('취소 · 모두 원래 자리로'); } });
/* ── 눌러서 옮기기: 블록은 제자리에 두고 「여기로」 선만 다닌다. at = 옮긴 뒤의 차례. 자기 차례면 선이 없고 옮기기도 꺼진다 ── */
const ln = K.$('.ln'), GOAL = '여기로 옮기기'; K.set(ln, { o: 0 });
const dim = (b, no) => { b.disabled = no; K.to(b, { o: no ? .38 : 1 }, 'fast'); };
const aim = (r, near) => { const a = bks(), i = a.indexOf(el); at = r; dim(key('위로'), r < 1); dim(key('아래로'), r > a.length - 2); dim(key(GOAL), r === i);
 if (r === i) { seen = false; K.to(ln, { o: 0 }, 'fast').then(() => { if (!seen) ln.style.visibility = 'hidden'; }); return; }
 const y = r < i ? a[r].offsetTop - 8 : a[r].offsetTop + a[r].offsetHeight + 8; ln.style.visibility = ''; if (seen) K.to(ln, { y, o: 1 }); else { K.set(ln, { y }); K.to(ln, { o: 1 }, 'fast'); } seen = true;
 if (near) { const t = sc.scrollTop, h = sc.clientHeight - 40, d = y - t < 40 ? y - t - 40 : y - t > h ? y - t - h : 0; if (d) K.tween(200, p => { sc.scrollTop = t + d * p; }); } };   /* 화면이 따라가는 것은 위 · 아래 버튼으로 선이 화면 밖에 나갈 때뿐 */
const foot = () => { const [a, b] = el ? [cmp, bar] : [bar, cmp]; a.inert = true; b.inert = false; K.to(a, { o: 0 }, 'fast').then(() => { if (a.inert) a.style.visibility = 'hidden'; }); K.after(100, () => { if (b.inert) return; b.style.visibility = ''; K.to(b, { o: 1 }, 'fast'); }); };   /* 앞의 것이 거의 꺼졌을 때 다음 것이 켜져서, 막대가 비는 순간이 없다 */
const enter = (b, r) => { el = b; tint(b, 1); if (r != null) { K.set(cmp, { o: 0 }); K.set(bar, { o: 1 }); cmp.style.visibility = 'hidden'; bar.style.visibility = ''; cmp.inert = true; bar.inert = false; const put = () => el === b && aim(r); aim(bks().indexOf(b)); K.after(1, put); return; } K.buzz(); foot(); aim(bks().indexOf(b)); K.say('아래 막대가 옮기기로 바뀜 · 갈 자리의 블록을 누르기'); };
const step = d => { if (!el || at + d < 0 || at + d > bks().length - 1) return; aim(at + d, true); K.buzz(); K.say(key(GOAL).disabled ? '제자리 · 선 없음' : '누를 때마다 선이 한 칸씩'); };
/* 옮기는 동안 블록을 누르면 선이 그 곁으로. 위에 있으면 그 위, 아래에 있으면 그 아래. 얼굴 · 링크 · 꾹 누르기 · 메뉴는 쉰다 */
K.on(sc, 'click', e => { if (!el) return; e.preventDefault(); e.stopPropagation(); const k = bks().indexOf(e.target.closest('.bk')); if (k < 0) return; aim(k); K.say(key(GOAL).disabled ? '옮길 블록을 누르면 제자리 · 선 없음' : '선이 누른 블록 곁으로 · 화면은 그대로'); }, true);
const leave = ok => { const e = el, a = bks(), i = a.indexOf(e), r = at; if (!e || ok && r === i) return; aim(i); el = null; foot(); K.buzz(); tint(e, 0); if (!ok) return K.say('취소 · 블록은 처음부터 제자리');
 const busy = () => el === e || K.active && K.active.el === e; e.classList.add('lifted', 'up'); K.say('선이 있던 자리로 옮겨 앉음'); K.flip(a, () => r > i ? a[r].after(e) : a[r].before(e), 'shift').then(() => { if (!e.isConnected || busy()) return; e.classList.remove('up'); const b = K.box(e); shine(e, .8, b.cx, b.b); K.say('내려앉은 자리의 테두리가 한 바퀴 빛남', '새 자리에 놓임'); K.land(e, .9).then(() => { if (!busy()) e.classList.remove('lifted'); }); }); };
[['위로', () => step(-1)], ['아래로', () => step(1)], ['취소', () => leave(false)], [GOAL, () => leave(true)]].forEach(([t, f]) => K.on(key(t), 'click', f));
"""
MOVE = HOLD + "enter(bks()[5], 3);\n"
HOLD_DEMO = r"""
const b = K.$$('.bk');
await D.wait(300); D.say('블록을 꾹 누름'); await D.hold(b[5]); await D.wait(700); D.mark('메뉴'); await D.up(); await D.wait(900); D.say('밖을 누르면 접힘'); await D.tap([400, 176]); await D.wait(600);
D.say('다시 꾹 누름'); await D.hold(b[5]); await D.wait(550); await D.move(b[3], 800); await D.by(0, -8, 200); await D.wait(250); D.mark('옮기기'); await D.up(); await D.wait(1200);
"""
MOVE_DEMO = r"""
const k = t => K.$$('.mvb button').find(e => (e.getAttribute('aria-label') || e.textContent) === t);
const B = K.$$('.bk'), on = b => { const q = K.box(b); return [q.x + 120, q.cy]; };
await D.wait(500); await D.tap(k('위로')); await D.wait(450); await D.tap(k('아래로')); await D.wait(700); D.say('먼 자리는 넘긴 뒤 그 블록을 누르기'); await D.scroll('.list', 190, 600); await D.wait(200); await D.tap(on(B[8])); await D.wait(350); D.mark('아래 블록'); await D.wait(400); await D.tap(on(B[5])); await D.wait(500); D.mark('제자리'); await D.scroll('.list', -190, 500); await D.tap(on(B[1])); await D.wait(500); D.mark('위 블록'); await D.tap(k('여기로 옮기기')); await D.wait(1400); D.mark('옮김');
D.say('다시 옮기려면 꾹 눌러 메뉴에서'); await D.hold(on(K.$$('.bk')[5])); await D.wait(400); await D.up(); await D.wait(200); await D.tap(K.$$('.hr button')[3]); await D.wait(500); await D.tap(k('아래로')); await D.wait(500); await D.tap(k('취소')); await D.wait(900);
"""
# ── 펼친 화면: 원고 안에서도, 사이드바의 다른 장으로도
def oblock_html():
    t = col(h1("첫 번째 등") + sub("1장"), 2, "flex: none; flex-direction: column-reverse; margin-bottom: 4px")
    say = s.toast('<span class="tt">2장으로 이동됨</span>', "되돌리기", "position: absolute; left: 296px; right: 48px; bottom: 128px; visibility: hidden; ").replace("<div ", '<div class="tst" role="status" inert ', 1)
    return s.side("c1") + s.omain(s.bar(s.crumb("원고", "1장"), s.saved("1,284자 · 저장됨") + icon("panel", "사이드 보기") + icon("more", "더 보기")) + scroll(t + "".join(bk(f()) for f in s.LINES + MORE), 48, cls="list") + s.composer(48)) + say
# 사이드바의 면은 빛(.fx)의 뒤로 보낸다. 그래야 장의 줄을 도는 빛이 보인다
OBLOCK_CSS = '.frame::before{content:"";position:absolute;left:8px;top:8px;bottom:8px;width:240px;border-radius:28px;background:var(--fill)}' + """.stage nav{background:transparent!important;position:relative;z-index:0}
.lt{position:absolute;border-radius:16px;background:var(--pick);box-shadow:inset 0 0 0 2px var(--accent);opacity:0;z-index:-1;pointer-events:none}
.mini .tx,.mini .nt,.mini .scn{white-space:nowrap;text-wrap:nowrap!important;overflow:hidden;text-overflow:ellipsis;max-width:100%;box-sizing:border-box}
"""
OBLOCK = r"""
const sc = K.$('.list'), nav = K.$('nav'), tst = K.$('.tst'), chap = K.$$('a,button', nav).filter(e => /^\d장 · /.test(e.textContent)), bks = () => K.$$('.bk', sc), others = el => bks().filter(e => e !== el), hue = e => e.dataset.hue.split(' '), mix = (a, b, p) => a + (b - a) * p, SIDE = K.box(nav).r, CARD = 208;
const lt = new Map(chap.slice(1).map(e => { const i = document.createElement('i'), a = K.box(nav), b = K.box(e); i.className = 'lt'; Object.assign(i.style, { left: b.x - a.x + 'px', top: b.y - a.y + 'px', width: b.w + 'px', height: b.h + 'px' }); nav.append(i); K.set(i, { o: 0 }); return [e, i]; })), light = (e, o) => e && K.to(lt.get(e), { o }, 'fast');
let c = null, fly = null, last = null, bye; K.set(tst, { o: 0, y: 16 });
/* ── 든 것은 맨 위 층의 사본. q(0-100)가 온 폭의 블록과 작은 카드 사이를 잇는다 ── */
const copy = el => { const b = K.box(el), gh = K.ghost(el, 'lifted up mini'); Object.assign(gh.style, { opacity: '', width: CARD + 'px', height: 'auto' }); return { el, gh, b, mh: gh.offsetHeight, q: document.createElement('i'), ox: 0, oy: 0 }; };
const size = o => { const m = K.get(o.q).x / 100; o.gh.classList.toggle('mini', m > .04); Object.assign(o.gh.style, { width: mix(o.b.w, CARD, m) + 'px', height: mix(o.b.h, o.mh, m) + 'px' }); return m; };
const draw = () => { const m = size(c), g = c.g; K.set(c.gh, { x: mix(g.dx + c.ox, g.x + 28 - c.b.x, m), y: mix(g.dy + c.oy, g.y + 24 - c.b.y, m) }); };   /* 사이드바에서는 손가락의 오른쪽 아래에 매달려 장 이름을 가리지 않음 */
const place = () => { const { g, all, base, i0, H, el } = c, side = g.x < SIDE, B = base[i0];
 const near = side || g.dx < -64; if (near !== c.near) { c.near = near; K.to(c.q, { x: near ? 100 : 0 }); near && K.say('사이드바 쪽으로 가면 작은 카드가 됨'); }   /* 장 이름을 덮기 전에 작아짐 */
 if (side !== c.side) { c.side = side; K.to(el, { o: side ? .4 : 0 }, 'fast'); }
 const t = side ? [...lt.keys()].find(e => { const b = K.box(e); return g.y >= b.y && g.y < b.b; }) : null; if (t !== c.t) { light(c.t, 0); light(t, 1); c.t = t; t && (K.buzz(), K.say('놓을 수 있는 장이 밝아짐')); }
 let n = i0; if (!side) { const top = B.y + g.dy + c.oy + sc.scrollTop - c.s0, bot = top + B.h; for (let j = i0 + 1; j < all.length; j++) if (bot > base[j].cy) n = j; for (let j = i0 - 1; j >= 0; j--) if (top < base[j].cy) n = j; }
 if (n !== c.i1) { c.i1 = n; side || (K.buzz(), K.say('가운데를 넘으면 이웃이 비켜 줌')); all.forEach((e, j) => { if (e !== el) K.to(e, { y: j > i0 && j <= n ? -H : j < i0 && j >= n ? H : 0 }, 'shift'); }); } };
/* ── 날아가 앉기: 손의 속도를 이어받아 가고, 자리에 닿는 순간 land를 한 번 부름 ── */
const settle = () => { const f = fly; if (!f) return; fly = null; f.stop(); f.gh.remove(); if (f.el.isConnected) K.set(f.el, { x: 0, y: 0, o: 1 }); };
const go = (o, to, mini, v, land) => { let hit = false; const near = far => { const p = K.get(o.gh); if (!hit && (far || Math.hypot(p.x - to.x, p.y - to.y) < 14 && Math.abs(K.get(o.q).x - (mini ? 100 : 0)) < 8)) { hit = true; land(); } }; fly = o; o.gh.classList.remove('up'); o.stop = K.every(() => { size(o); near(); });
 Promise.all([K.to(o.gh, to, 'base', v), K.to(o.q, { x: mini ? 100 : 0 })]).then(() => { if (fly !== o) return; near(true); mini ? K.to(o.gh, { o: 0 }, 'fast').then(() => fly === o && settle()) : settle(); }); };
const home = (o, v, p, at) => { const b = K.box(o.el); go(o, { x: b.x - o.b.x, y: b.y - o.b.y, s: 1 }, false, v, () => { if (!p) return; K.buzz(); K.ring(o.el, { p, x: at.x, y: at.y, c: hue(o.el) }); K.jolt(b.cx, b.cy, others(o.el), p); }); };
const put = o => { const { el, all, i0, i1 } = o; K.flip(others(el), () => { if (i1 !== i0) sc.insertBefore(el, i1 > i0 ? all[i1].nextSibling : all[i1]); }); K.to(el, { o: 0 }, 'fast'); };
const door = (o, t) => { const b = K.box(t); return { x: b.cx - CARD / 2 - o.b.x, y: b.cy - o.mh / 2 - o.b.y, s: .4 }; };   /* 장의 줄 한가운데 */
const away = (o, v, p, at) => { const { el, gh, t } = o, name = t.textContent.slice(0, 2); last = { el, next: el.nextElementSibling, t }; K.flip(others(el), () => sc.removeChild(el), 'shift'); note(name + '으로 이동됨'); K.after(400, () => light(t, 0)); K.say(name + '의 테두리가 한 바퀴 빛남', name + '으로 옮겨짐');
 go(o, door(o, t), true, v, () => { K.to(gh, { o: 0 }, 'fast'); light(t, 0); K.buzz(); K.ring(t, { p, x: at.x, y: at.y, c: hue(el), pad: [-2, -2], r: 14, out: 6 }); });   /* 줄이 맞붙어 있어 2 안쪽에 그린다. 위 줄의 흰 면에 가리지 않는다 */ };
/* ── 알림과 되돌리기 ── */
const note = t => { bye && bye(); K.$('.tt').textContent = t; tst.style.visibility = ''; tst.inert = false; K.to(tst, { o: 1 }, 'fast'); K.to(tst, { y: 0 }); bye = K.after(8000, hush); };
const hush = () => { bye && bye(); bye = null; tst.inert = true; K.to(tst, { o: 0, y: 8 }, 'fast').then(() => { if (tst.inert) { tst.style.visibility = 'hidden'; K.set(tst, { y: 16 }); } }); };
const undo = () => { if (!last) return; const { el, next, t } = last; last = null; settle(); hush(); K.flip(bks(), () => { next && next.isConnected ? next.before(el) : sc.append(el); const y = el.offsetTop - sc.offsetTop - sc.scrollTop; sc.scrollTop += y < 16 ? y - 16 : Math.max(0, y + el.offsetHeight + 16 - sc.clientHeight); }, 'shift');
 K.set(el, { x: 0, y: 0, o: 0 }); const o = copy(el); K.set(o.q, { x: 100 }); size(o); K.set(o.gh, { ...door(o, t), o: 0 }); K.to(o.gh, { o: 1 }, 'fast'); K.say('되돌리기 · 있던 자리로 돌아옴'); home(o, null, .7, { x: o.b.x, y: o.b.cy }); };
K.on(K.$('button', tst), 'click', undo); K.on(sc, 'scroll', () => K.active || settle());
K.drag(sc, { from: '.bk', hold: true, skip: 'a',
 start: g => { const el = g.el, f = fly && fly.el === el && { v: K.get(fly.gh), b: fly.b }; settle(); const all = bks(), base = all.map(e => { const b = K.box(e), y = K.get(e).y; b.y -= y; b.cy -= y; b.b -= y; return b; }), i0 = all.indexOf(el), B = base[i0], nx = base[i0 + 1], pv = base[i0 - 1]; c = Object.assign(copy(el), { g, all, base, i0, i1: i0, s0: sc.scrollTop, side: false, near: false, t: null, H: B.h + (nx ? nx.y - B.b : pv ? B.y - pv.b : 0) });
  if (f) { c.ox = f.b.x + f.v.x - B.x; c.oy = f.b.y + f.v.y - B.y; }   /* 날아가던 것을 다시 잡으면 보이던 자리에서 이어짐 */
  draw(); K.set(el, { o: 0 }); K.to(c.gh, { s: 1.02 }, 'fast'); K.buzz(); K.say('들어 올림'); c.stop = K.every(dt => { if (!c.side && Math.hypot(g.dx, g.dy) > 8 && K.edge(sc, g.y, dt)) place(); draw(); }); },
 move: () => { place(); draw(); },
 end: g => { const o = c, v = { x: g.vx, y: g.vy }, p = K.power(g), at = { x: g.x, y: g.y }, back = o.side || o.i1 === o.i0; c = null; o.stop(); K.buzz(); if (o.t) return away(o, v, p, at); put(o); K.land(o.gh, p); home(o, v, o.side ? 0 : p, at); K.say(back ? '제자리로 돌아감' : '떨어진 자리의 테두리가 한 바퀴 빛남', back ? '제자리로 돌아감' : '새 자리에 놓임'); },
 cancel: () => { const o = c; c = null; o.stop(); light(o.t, 0); o.i1 = o.i0; put(o); home(o, null, 0); K.say('취소 · 모두 원래 자리로'); } });
"""
OBLOCK_DEMO = r"""
const b = K.$$('.bk'), c = K.$$('nav a, nav button').filter(e => /^\d장 · /.test(e.textContent)), at = e => K.box(e).cy;
await D.wait(300); D.say('블록을 꾹 누름'); await D.hold([520, at(b[2])]); await D.move([516, at(b[4]) + 14], 650); await D.wait(200); D.mark('원고 안'); await D.up(); await D.wait(900);
D.say('이번에는 사이드바로'); await D.hold([480, at(b[3])]); await D.move([300, at(c[1]) + 20], 520); await D.move([140, at(c[2])], 420); await D.wait(350); await D.move([128, at(c[1])], 350); await D.wait(500); D.mark('밝아짐'); await D.up(); await D.wait(1600);
await D.tap('.tst button'); await D.wait(1300);
"""
BOARDS = [("원고의 순서 바꾸기", [board("Block", "블록 끌어 옮기기", drag_html, DRAG, DRAG_DEMO, note="대사를 꾹 눌러 끌기 · 마우스는 바로 끌기"),
  board("Hold", "꾹 누르면 메뉴, 그대로 끌면 옮기기", hold_html, HOLD, HOLD_DEMO, HOLD_CSS, note="꾹 누르기 · 떼지 않고 끌기"),
  board("MoveBar", "눌러서 옮기기", hold_html, MOVE, MOVE_DEMO, HOLD_CSS, note="위 · 아래 · 블록을 누르기"),
  board("Order", "장 순서 변경", order_html, ORDER, ORDER_DEMO, ORDER_CSS, note="오른쪽 손잡이를 끌기")]),
 ("원고의 순서 바꾸기 · 펼친 화면", [board("OBlock", "제안 · 블록을 다른 장으로", oblock_html, OBLOCK, OBLOCK_DEMO, OBLOCK_CSS, "open", note="대사를 꾹 눌러 끌기 · 왼쪽 2장이나 3장 위에 놓기")])]
