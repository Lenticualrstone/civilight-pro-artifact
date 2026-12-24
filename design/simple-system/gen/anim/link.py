"""웹 연결: 있던 화면에서 판 하나가 올라와 찾는 중 → 확인 → 연결하는 중을 거치고, 이어지면 그 판이 막대로 줄어 아래에 앉는다. 글과 치수는 weblink.py."""
from anim.kit import *
from anim import light as li
import home as hm, weblink as wl, extra as x, flow as fl
CSS_ = wl.LQ + """
.lp{will-change:transform}.lp .ly{position:absolute}.lp button{white-space:nowrap}
.mn{transform-origin:calc(100% - 24px) 0}
.sn{background:#17171A!important;color:#F4F4F6}
"""
def layer(k, inner, st="left: 24px; right: 24px; top: 24px"): return f'<div class="ly" data-k="{k}" style="{st}; visibility: hidden">{inner}</div>'
def plate():
    gap = '<span style="width: 48px; flex: none"></span>'
    lay = "".join(layer(k, col(row(gap + wl.head(t, w), 16) + para(p, "font-size: 15px; line-height: 24px; color: var(--sub); min-height: 48px"), 16)) for k, (t, w, p, *_) in wl.STAGE.items() if k != "fail")
    a, b, c = wl.LIVE
    lay += layer("more", col(row(gap + wl.head(a, b), 16) + col(wl.rows(), 0), 16))
    lay += layer("live", btn(col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 600">{a}</span>' + sub(b, "color: var(--on)"), 0, "min-width: 0; align-items: flex-start"), "width: 100%; height: 56px; box-sizing: border-box; padding: 0 12px 0 60px; border-radius: 28px; display: flex; align-items: center", "웹 연결 자세히", extra=' class="lb"'), "left: 8px; right: 120px; top: 4px")
    bt = lambda f, t, c, st: f(t, st="box-sizing: border-box; position: absolute; " + st).replace("<button ", f'<button class="{c}" ', 1)
    return (f'<section class="lp" role="dialog" aria-label="웹 연결" inert style="visibility: hidden; position: absolute; left: 0; top: 0; width: {wl.W1}px; height: {wl.H1}px; border-radius: 28px; background: var(--sheet); {wl.SH}">'
            f'<div data-free class="lq" aria-hidden="true"><canvas></canvas></div><span data-free style="position: absolute; left: 0; top: 0; transform-origin: 0 0" class="dw">{wl.disc()}</span>{lay}' + bt(second, "취소", "b1", "left: 24px; bottom: 24px") + bt(primary, "연결", "b2", "right: 24px; bottom: 24px") + "</section>")
def scan():
    """스캐너는 안드로이드의 화면이다. 자리만 표시한다."""
    return ('<div class="sn" role="dialog" aria-label="QR 스캐너" inert style="visibility: hidden; position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 24px">' + btn(I("x", 22), "position: absolute; left: 8px; top: 8px; width: 48px; height: 48px; border-radius: 24px; display: flex; align-items: center; justify-content: center", "스캐너 닫기", extra=' class="sx"')
            + btn('<span style="font-size: 15px; line-height: 22px; font-weight: 600">컴퓨터의 QR 겨누기</span>', "width: 232px; height: 232px; border-radius: 28px; box-shadow: inset 0 0 0 2px #F4F4F6; display: flex; align-items: center; justify-content: center", extra=' class="sq"')
            + '<span style="font-size: 13px; line-height: 18px; color: #C9C9CF">안드로이드의 스캐너 · 시안에서는 자리만</span></div>')
def extras(toast): return DIM + (x.menu([("web", "웹 연결", "sub", 0), ("pen", "장 이름 변경", "sub", 0), ("file", "내보내기", "sub", 0)], "right: 12px; top: 64px; visibility: hidden;").replace("<div ", '<div class="mn" inert ', 1)) + s.toast("웹 연결 끊김 · 받은 글까지 저장됨", "다시 연결", f"position: absolute; {toast} visibility: hidden; ").replace("<div ", '<div class="tst" role="status" inert ', 1) + plate() + scan()
DIM = '<div class="dm" data-free inert style="visibility: hidden; position: absolute; inset: 0; background: #00000066"></div>'
def inner(): return '<div class="inn" style="margin-top: auto; display: flex; flex-direction: column; gap: 16px; flex: none">' + "".join(f'<div class="bk" style="flex: none">{f()}</div>' for f in s.LINES) + "</div>"
def c_write(): return s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기")) + scroll(inner(), cls="list") + s.composer(24)) + extras("left: 24px; right: 24px; bottom: 128px;")
def o_write(): return hm.shelf(s.side("c1") + s.omain(s.bar(s.crumb("원고", "1장"), s.saved() + icon("panel", "사이드 보기") + icon("more", "더 보기")) + scroll(inner(), 48, cls="list") + s.composer(48))) + extras("left: 304px; right: 56px; bottom: 136px;").replace("right: 12px; top: 64px;", "right: 20px; top: 72px;", 1)
def c_home(): return f'<div class="hm" style="position: absolute; inset: 0; display: flex">{hm.c_main()}</div>' + extras("left: 24px; right: 24px; bottom: 16px;")
LINK = "const TXT = " + json.dumps({k: [v[3], v[4], v[5]] for k, v in wl.STAGE.items()} | {"live": ["", wl.LIVE[2], True], "more": ["닫기", wl.LIVE[2], True]}, ensure_ascii=False) + ", NEW = " + json.dumps(sep.on(lambda: f'<div class="bk" style="flex: none">{s.say("하늬", "그럼 누구 거지?")}</div>')(), ensure_ascii=False) + f", H1 = {wl.H1}, H2 = {wl.H2}, HB = {wl.HB};" + r"""
const hb = K.box(K.$('main')), wide = hb.x > 0, cmp = K.$('.cmp'), sc = K.$('.list'), inn = K.$('.inn'), lp = K.$('.lp'), lq = K.$('.lq', lp), cv = K.$('canvas', lp), dw = K.$('.dw', lp), b1 = K.$('.b1', lp), b2 = K.$('.b2', lp), dm = K.$('.dm'), mn = K.$('.mn'), sn = K.$('.sn'), tst = K.$('.tst'), lys = K.$$('.ly', lp), more = K.$$('button,a', K.$('.bar')).find(e => e.getAttribute('aria-label') === '더 보기'), webI = K.$$('button,a', K.$('.bar')).find(e => e.getAttribute('aria-label') === '웹 연결'); if (sc) sc.scrollTop = 1e5;
/* 모양 셋: 판 · 자세히 · 막대. [왼쪽, 바닥, 폭, 높이, 막대인 만큼] */
const PW = wide ? 480 : hb.w - 16, PX = hb.x + (hb.w - PW) / 2, FL = hb.y + hb.h, ft = cmp && K.box(cmp), gut = wide ? 48 : 16, SHP = { pan: [PX, FL - 8, PW, H1, 0], more: [PX, FL - 8, PW, H2, 0], bar: ft ? [hb.x + gut, ft.cy + HB / 2, hb.w - 2 * gut, HB, 1] : [wide ? PX : hb.x + 16, FL - 16, wide ? PW : hb.w - 32, HB, 1] };
const S = {}, KEY = ['x', 'b', 'w', 'h', 'm']; [...KEY, 'y', 'o'].forEach(k => { S[k] = { v: 0, d: 0, to: 0 }; });
const spring = (q, dt) => { for (const k in S) { const o = S[k]; if (K.calm) { if (k === 'o') o.v += Math.sign(o.to - o.v) * Math.min(Math.abs(o.to - o.v), dt / .16); else { o.v = o.to; o.d = 0; } continue; } for (let i = 0; i < 4; i++) { const h = dt / 4; o.d += ((o.to - o.v) * q - 2 * Math.sqrt(q) * o.d) * h; o.v += o.d * h; } } };
const shape = (n, now) => KEY.forEach((k, i) => { S[k].to = SHP[n][i]; if (now) { S[k].v = S[k].to; S[k].d = 0; } });
const see = (e, on, c = 'fast') => { e.inert = !on; if (on) { if (e.style.visibility) K.set(e, { o: 0 }); e.style.visibility = ''; } return K.to(e, { o: on ? 1 : 0 }, c).then(() => { if (e.inert) e.style.visibility = 'hidden'; }); };
const word = (b, t) => { const e = K.$('span', b); if (!t || (e.next ?? e.textContent) === t) return; e.next = t; K.to(e, { o: 0 }, 'fast').then(() => { if (e.next === t) { e.textContent = t; K.to(e, { o: 1 }, 'fast'); } }); };
const mk = h => { const t = document.createElement('div'); t.innerHTML = h; return t.firstElementChild; };
const ink = [1, 1, 'sub'];   /* 오른쪽 버튼의 짙기: 지금 · 갈 곳 · 흐릴 때의 글자색 */
let at = 'off', tm = null, born = 0, ring = 2, wrote = false, tt = null, home = 1, sweep = 0;
const LINES_ = { addr: '주소 안내', find: '빛이 판의 바닥을 좌우로 훑음 · 최대 30초', ask: '브라우저를 찾음 · 빛은 잔잔히, 연결 버튼이 또렷해짐', join: '빛이 양옆으로 오르며 이어지는 중', live: '빛이 한 바퀴 돌고, 판이 막대로 줄어 아래에 앉음', more: '막대가 다시 판으로 펼쳐짐' }, CALM_ = { find: '브라우저를 찾는 중', ask: '브라우저를 찾음 · 연결 버튼이 또렷해짐', join: '이어지는 중', live: '판이 막대로 바뀜' };
/* 단계를 옮긴다. 판은 하나뿐이고, 글만 자리를 넘긴다 */
const go = n => { const was = at; if (n === was) return; at = n; tm && tm(); tm = null; born = K.t; const bar = n === 'live', up = n !== 'off', held = bar || n === 'more', form = bar ? 'bar' : n === 'more' ? 'more' : 'pan';
 if (up) { shape(form, was === 'off'); if (was === 'off') { S.y.v = K.calm ? 0 : H1 + 32; S.y.d = 0; S.o.v = K.calm ? 0 : 1; } S.y.to = 0; S.o.to = 1; lp.style.visibility = ''; } else { S.y.to = was === 'live' ? 0 : S.h.v + 32; S.o.to = was === 'live' || K.calm ? 0 : 1; }
 lp.inert = !up; see(dm, up && !bar); lys.forEach(e => { const on = e.dataset.k === n; e.late && e.late(); e.late = null; if (on) e.late = K.after(K.calm || was === 'off' ? 0 : 90, () => see(e, true)); else if (!e.style.visibility && up) see(e, false); });
 if (up) { const [a, b, ok] = TXT[n]; see(b1, !bar); word(b1, a); word(b2, b); ink[1] = ok && !bar ? 1 : 0; ink[2] = bar ? 'on' : 'sub'; b2.setAttribute('aria-disabled', String(!ok)); K.say(LINES_[n], CALM_[n]); }
 if (cmp) see(cmp, !held); if (webI) webI.setAttribute('aria-label', held ? '웹 연결됨' : '웹 연결');
 if (n === 'find') tm = K.after(1900, () => { K.buzz(); go('ask'); }); if (n === 'join') tm = K.after(1500, () => { K.buzz(); ring = 0; go('live'); }); if (bar && was === 'join') tm = K.after(1700, write); };
/* 웹에서 쓴 글이 휴대폰에 바로 나타난다. 위의 글은 그만큼만 올라간다 */
const write = () => { if (!inn || wrote || at !== 'live') return; wrote = true; const el = mk(NEW), tx = K.$('.tx', el), full = tx.textContent; tx.textContent = '​'; K.flip([...inn.children], () => { inn.append(el); sc.scrollTop = 1e5; }, 'shift'); K.set(el, { o: 0 }); K.to(el, { o: 1 }, 'fast'); K.say('컴퓨터에서 쓴 글이 바로 나타남'); let t = 0; const stop = K.every(dt => { t += dt; const n = Math.min(full.length, Math.floor(t / .1)); tx.textContent = full.slice(0, n) || '​'; if (n >= full.length) stop(); }); };
const note = on => { tt && tt(); tt = null; see(tst, on); if (on) tt = K.after(6000, () => note(false)); };
const menu = on => { if (!on === !!mn.inert) return; if (on) { mn.style.visibility = ''; K.set(mn, { s: K.calm ? 1 : .92 }); K.to(mn, { s: 1 }, 'fast'); more.dataset.anchor = ''; } else delete more.dataset.anchor; see(mn, on); };
/* 스캐너는 시스템의 화면. 닫으면 주소 안내로 돌아온다 */
const scan = on => { see(sn, on); if (on) { note(false); K.say('바로 QR 스캐너'); } }, start = () => { menu(false); note(false); if (at === 'live') return go('more'); if (at !== 'off') return; K.first ? go('addr') : scan(true); }, cut = () => { go('off'); K.buzz(); note(true); K.say(cmp ? '막대가 있던 자리에 입력 막대가 돌아옴' : '막대가 알림으로 바뀜 · 메인 홈의 빛이 다시 켜짐'); };
const no = () => { if (at === 'more') go('live'); else if (at !== 'off' && at !== 'live') { go('off'); K.say('취소 · 판이 내려감', '취소'); } };
K.on(more, 'click', () => webI ? K.say('더 보기 · 이 시안에서는 웹 연결만') : menu(mn.inert)); if (webI) K.on(webI, 'click', e => { e.preventDefault(); start(); }); K.$$('button', mn).forEach((b, i) => K.on(b, 'click', () => i ? K.say(b.textContent + ' · 이 시안에서는 웹 연결만') : start()));
K.on(K.$('.sq', sn), 'click', () => { scan(false); K.buzz(); go('find'); }); K.on(K.$('.sx', sn), 'click', () => { scan(false); go('addr'); }); K.on(root, 'pointerdown', e => { if (!mn.contains(e.target) && !more.contains(e.target)) menu(false); }, true);
K.on(b1, 'click', () => at === 'addr' ? K.say('주소를 다른 앱으로 보내기') : no()); K.on(b2, 'click', () => { if (K.t - born < 300) return; if (at === 'addr') scan(true); else if (at === 'ask') go('join'); else if (at === 'live' || at === 'more') cut(); }); K.on(dm, 'click', no); K.on(K.$('.lb', lp), 'click', () => go('more')); K.on(K.$('button', tst), 'click', () => { note(false); scan(true); });
K.$$('.ly[data-k=more] button', lp).forEach(b => K.on(b, 'click', () => K.say('기기 잠금을 푼 뒤 숨긴 프로젝트가 웹에 보임'))); K.on(document, 'keydown', e => { if (e.key === 'Escape') { if (!sn.inert) { scan(false); go('addr'); } else no(); } });
/* 빛. 값은 스프링 대신 지수로 따라가므로 단계가 도중에 바뀌어도 이어진다: v 켜짐 · k 키 · lv 솟음 · s 훑음 · u 양옆으로 오른 만큼 */
const GO = { off: [0, .3, 0, 0, 0], addr: [0, .3, 0, 0, 0], find: [1, .9, 0, 1, 0], ask: [1, .62, 0, 0, 0], join: [1, 1, .14, 0, 1], live: [1, .5, 0, 0, 0], more: [1, .5, 0, 0, 0] }, V = [0, .3, 0, 0, 0], UP = [9, 7, 6, 5, 2.4], DN = [5, 3.4, 3, 4, 6]; let clock = 6;
K.every(dt => { spring(at === 'off' ? 520 : at === 'live' ? 230 : 340, dt); if (!K.calm) clock += dt; GO[at].forEach((T, i) => { V[i] += (T - V[i]) * (1 - Math.exp(-dt * (T > V[i] ? UP[i] : DN[i]))); if (K.calm && i) V[i] = i > 1 ? 0 : T; }); sweep = V[3] > .01 ? sweep + dt * 1.5 : 0; if (ring < 1.02) ring += (K.calm ? 9 : 1.35) * dt;
 if (webI) { home += ((at === 'off' && sn.inert ? 1 : 0) - home) * (1 - Math.exp(-dt * 6)); K.wipe(); K.enter(0, { seen: 0, a: home }); K.shine(clock); }
 ink[0] += (ink[1] - ink[0]) * (1 - Math.exp(-dt * 18)); const ik = Math.round(ink[0] * 100); b2.style.background = `color-mix(in srgb, var(--on) ${ik}%, var(--fill))`; b2.style.color = `color-mix(in srgb, var(--inv) ${ik}%, var(--${ink[2]}))`;
 if (lp.style.visibility) return; const q = Math.max(0, Math.min(1, S.m.v)), w = S.w.v, h = S.h.v, pad = 24 - 16 * q, half = (w - 56) / 2; if (at === 'off' && (S.o.v < .01 || Math.abs(S.y.v - S.y.to) < 1 && S.y.to)) { lp.style.visibility = 'hidden'; lys.forEach(e => { e.style.visibility = 'hidden'; e.inert = true; }); return; }
 Object.assign(lp.style, { transform: `translate3d(${S.x.v.toFixed(2)}px,${(S.b.v - h + S.y.v).toFixed(2)}px,0)`, width: w.toFixed(2) + 'px', height: h.toFixed(2) + 'px', opacity: Math.max(0, Math.min(1, S.o.v)).toFixed(3) }); dw.style.transform = `translate(${24 - 16 * q}px,${24 - 16 * q}px)`; b1.style.width = half + 'px'; Object.assign(b2.style, { width: half + (104 - half) * q + 'px', right: pad + 'px', bottom: pad + 'px' }); lq.style.setProperty('--z', 32 + 32 * q + 'px');
 const list = V[0] > .01 ? [{ a: V[0], k: V[1], lv: V[2], bx: .5 + .36 * Math.sin(sweep), bw: .17, ba: .8 * V[3], ...(V[4] > .02 ? { loc: 1, head: .24 + .3 * V[4] } : {}) }] : []; if (ring < 1 && !K.calm) list.push({ loc: 1, lv: 0, head: ring + .34, tail: ring * 1.45 - .52, a: 1 - sm(.82, 1, ring) });
 Lux.paint(cv, { W: Math.round(w), H: Math.round(h), R: 28, tm: K.calm ? 6 : clock, dk: an.classList.contains('cv-dark') ? 1 : 0, kind: 'flow', pal: K.pal || 0, list }); });
"""
DEMO = r"""
const t = (q, r) => K.$$('button', K.$(q)).find(e => e.textContent === r), more = K.$$('button', K.$('.bar')).find(e => e.getAttribute('aria-label') === '더 보기');
await D.wait(300); await D.tap(more); await D.wait(450); D.mark('메뉴'); await D.tap(t('.mn', '웹 연결')); await D.wait(600); D.mark('스캐너'); await D.tap('.sq'); await D.wait(1300); D.mark('찾는 중'); await D.wait(1200); D.mark('확인'); await D.tap('.b2'); await D.wait(1100); D.mark('연결하는 중'); await D.wait(900); D.mark('이어짐'); await D.wait(2700); D.mark('편집 중');
await D.tap('.lb'); await D.wait(900); D.mark('자세히'); await D.tap('.b1'); await D.wait(800); await D.tap('.b2'); await D.wait(1300); D.mark('끊김');
"""
HOME_DEMO = r"""
const web = K.$$('button,a', K.$('.bar')).find(e => e.getAttribute('aria-label') === '웹 연결');
await D.wait(600); await D.tap(web); await D.wait(1000); D.mark('주소'); await D.tap('.b2'); await D.wait(600); await D.tap('.sq'); await D.wait(1300); D.mark('찾는 중'); await D.wait(1200); await D.tap('.b2'); await D.wait(2200); D.mark('이어짐'); await D.wait(900); D.mark('편집 중');
await D.tap('.b2'); await D.wait(1500); D.mark('끊김');
"""
NT, NH = "더 보기 → 웹 연결 → 스캔 → 연결", "위 막대의 웹 연결을 누르기 · 처음 연결하는 날"
b = lambda *a, **k: li.lit(*a, **k)
BOARDS = [("한 판에서 이어지는 흐름  (▶ 재생 후 시연 · 또는 직접 누르기)", [b("Link", "프로젝트 안에서", c_write, LINK, DEMO, li.LCSS + CSS_, note=NT), b("LinkHome", "메인 홈에서 · 처음 한 번", c_home, "K.first = true;\n" + LINK, HOME_DEMO, li.LCSS + CSS_, note=NH), b("LinkDark", "프로젝트 안에서 · 어둡게", c_write, LINK, DEMO, li.LCSS + CSS_, note=NT, dark=True), b("OLink", "펼친 화면", o_write, LINK, DEMO, li.OCSS + CSS_, "open", NT)])]
