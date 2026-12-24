"""화면 사이의 전환: 목록 ↔ 페이지 · 사이드 보기 시트 · 사이드바 · 장 넘기기 · 밝기 · 접고 펴기.
모두 같은 방법으로 움직인다: 값 하나를 스프링으로 굴리고(dial), 화면은 그 값만 보고 그린다. 그래서 어느 순간에 다시 잡아도 그 자리에서 이어진다."""
from anim.kit import *
from anim.script import MORE
import extra as ex_, flow as fl
CSS_ = ".stage{touch-action:pan-y}.pg{position:absolute;inset:0;display:flex}.bd.scroll{padding-bottom:24px!important}\n"
JS = r"""
const sm = (a, b, x) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); }, mix = (a, b, p) => a + (b - a) * p, see = (e, on) => { e.style.visibility = on ? 'visible' : 'hidden'; };
const dial = (v0, paint) => { const P = { style: {} }, show = () => paint(K.get(P)); let off = 0; K.set(P, v0);
 return { get v() { return K.get(P); }, hold: v => { K.set(P, v); show(); }, go: (v, c, vel) => { const p = K.to(P, v, c, vel); off = off || K.every(show); return p.then(() => { off && off(); off = 0; show(); }); } }; };
let ex = 0; K.on(root, 'pointerdown', e => { ex = pt(e).x; }, true);   /* 누른 곳의 x: 왼쪽 끝에서 시작했는지 본다 */
"""
def roll(x): return x.replace('class="bd" style="flex: 1 1 0; min-height: 0; overflow: hidden; ', 'class="bd scroll" data-scroll="down" style="flex: 1 1 0; min-height: 0; ')
DIM = '<div class="dim" style="position: absolute; inset: 0; background: #00000066; visibility: hidden"></div>'

# ── 사이드바 ─────────────────────────────────────────────
def drawer_html(): return roll(s.c_over()) + DIM + f'<div class="dw" inert style="position: absolute; left: 0; top: 0; bottom: 0; display: flex; visibility: hidden">{s.side("over", 320)}</div>'
DRAWER = JS + r"""
const W = 328, dw = K.$('.dw'), dim = K.$('.dim'), main = K.$('main'); let open = false, held = false, x0 = 0;
const d = dial({ x: 0, o: 0 }, v => { const still = K.calm && !held, p = still ? v.o : Math.max(0, Math.min(1, v.x / W)); see(dw, p > .002); see(dim, p > .002); K.set(dw, still ? { x: 0, o: v.o } : { x: v.x - W, o: 1 }); K.set(dim, { o: p }); });   /* 어둡기 = 열린 만큼 */
const go = (on, v = 0) => { open = on; held = false; dw.inert = !on; main.inert = on; d.go({ x: on ? W : 0, o: on ? 1 : 0 }, 'slow', { x: v }); };
K.on(K.$('[aria-label="사이드바 열기"]'), 'click', () => { go(true); K.say('뒤 화면의 어둡기도 함께 바뀜'); });
K.on(dim, 'click', () => { go(false); K.say('빈 곳을 눌러 닫음'); });
K.on(K.$$('nav a, nav button').find(e => e.textContent === '홈'), 'click', () => go(false));
K.drag(root, { axis: 'x', when: () => ex < 32 || d.v.x > 1, start: () => { held = true; x0 = d.v.x; K.say('끄는 만큼만 열리고 어두워짐'); },
 move: g => { const x = K.rub(x0 + g.dx, 0, W, 20); d.hold({ x, o: Math.max(0, Math.min(1, x / W)) }); },
 end: g => { const on = Math.abs(g.vx) > 300 ? g.vx > 0 : d.v.x > W / 2; go(on, g.vx); K.say(on ? '열림' : '닫힘'); }, cancel: () => { go(open); K.say('취소 · 온 길로 돌아감'); } });
"""
DRAWER_DEMO = r"""
await D.wait(300); D.say('왼쪽 끝에서 끌어 열기'); await D.go([10, 420]); await D.down(); await D.move([210, 424], 800); await D.wait(150); D.mark('끄는 중'); D.say('되밀면 그만큼 옅어짐'); await D.move([90, 424], 500); await D.move([250, 422], 420); await D.up(); await D.wait(700);
D.say('던져 닫기'); await D.go([290, 460], 350); await D.down(); await D.move([150, 462], 130, K.ease.in); await D.up(); await D.wait(800);
await D.tap(K.$('[aria-label="사이드바 열기"]')); await D.wait(700); D.say('끝에서 더 끌면 고무줄처럼 조금만'); await D.go([200, 520], 350); await D.down(); await D.move([340, 520], 450); await D.wait(200); await D.up(); await D.wait(500);
await D.go([420, 420], 350); await D.tap(); await D.down(); D.say('닫히는 도중에 다시 잡음', '빈 곳을 눌러 닫음'); await D.by(70, 0, 260, K.ease.out); await D.wait(300); D.mark('다시 잡음'); await D.by(-90, 0, 120, K.ease.in); await D.up(); await D.wait(500);
"""

# ── 사이드 보기 시트 ─────────────────────────────────────
def sheet_html():
    L = list(s.LINES)   # 시트가 하늬의 페이지이므로 이 화면의 링크는 하늬 하나
    L[3] = lambda: s.say("무진", "그러니까 더더욱 대답하지 마. 유리등이 꺼지면 우리도 길을 잃는다.")
    L[4] = lambda: s.note(lk("하늬", "cover/Wiki").replace("<a ", '<a class="pk" ') + ", 발자국을 따라 무릎을 꿇는다.")
    base = s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기")) + scroll("".join(f'<div style="flex: none">{f()}</div>' for f in L)) + s.composer(24))
    body = col(s.props(), st="margin-top: 8px") + para(s.INTRO, "font-size: 15px; line-height: 24px; margin-top: 8px") + col(h2("관계") + s.rels(), st="margin-top: 12px") + col(h2("백링크") + s.seen(), st="margin-top: 12px")
    sh = s.scrim(s.person(22, 48) + box(body, "flex: 1 1 0; min-height: 0; margin: 0 -24px; padding: 0 24px"), 735, "하늬")
    return base + DIM + sh[sh.index("<section"):].replace("<section ", '<section class="sh" data-scroll="down" inert ', 1).replace('style="position: absolute; ', 'style="visibility: hidden; position: absolute; ', 1)
SHEET_CSS = CSS_ + '.sh{touch-action:none}.sh::after{content:"";position:absolute;left:0;right:0;top:calc(100% - 1px);height:60px;background:var(--sheet)}.pk{padding:12px 8px;margin:0 -8px}\n'
SHEET = JS + r"""
const H = 735, HALF = 255, STOP = [0, HALF, H], sh = K.$('.sh'), dim = K.$('.dim'), main = K.$('main'); let at = H, rest = HALF, held = false, y0 = 0;
const d = dial({ y: H, o: 0 }, v => { const still = K.calm && !held, on = still ? v.o > .002 : v.y < H - .5; see(sh, on); see(dim, on); K.set(sh, still ? { y: rest, o: v.o } : { y: v.y, o: 1 }); K.set(dim, { o: still ? v.o : Math.max(0, Math.min(1, (H - v.y) / (H - HALF))) }); });
const go = (n, v) => { at = n; held = false; if (n < H) rest = n; sh.inert = n === H; main.inert = n < H; d.go({ y: n, o: n < H ? 1 : 0 }, v && n < H ? 'drop' : 'slow', v ? { y: v } : undefined); };
K.on(K.$('.pk'), 'click', () => { go(HALF); K.say('원고는 그 자리에 두고 아래에서 올라옴', '원고 위에 바로 나타남'); });
K.on(dim, 'click', () => { go(H); K.say('빈 곳을 눌러 닫음'); }); K.on(document, 'keydown', e => { if (e.key === 'Escape' && !K.active && at < H) go(H); });
K.drag(sh, { axis: 'y', get now() { return Math.abs(d.v.y - at) > 2; },   /* 움직이는 중이면 닿는 순간 잡힘 */
 start: () => { held = true; y0 = d.v.y; d.hold({ y: y0, o: 1 }); K.say('손가락을 그대로 따라옴'); }, move: g => { const y = K.rub(y0 + g.dy, 0, H, 20); d.hold({ y, o: 1 }); },
 end: g => { const y = d.v.y, v = g.vy, far = y + K.toss(v), way = STOP.filter(s => Math.abs(v) < 400 || (v < 0 ? s < y : s > y)), n = Math.abs(g.dy) < 4 && Math.abs(v) < 400 ? at : (way.length ? way : [0]).reduce((a, b) => Math.abs(b - far) < Math.abs(a - far) ? b : a); go(n, v); K.say(n === H ? '아래로 던져 닫음' : n ? '절반 높이' : '전체 높이'); },   /* 던지면 그 방향의 다음 자리, 살며시 놓으면 가까운 자리 */
 cancel: () => { go(at); K.say('취소 · 온 길로 돌아감'); } });
"""
SHEET_DEMO = r"""
await D.wait(300); await D.tap('.pk'); await D.wait(800); D.mark('절반');
D.say('끌면 손가락을 따라옴'); await D.go([238, 300], 350); await D.down(); await D.by(0, 110, 500); await D.by(0, -170, 600); await D.wait(150); await D.by(0, 40, 300); await D.wait(120); await D.up(); await D.wait(500);
D.say('위로 던지기'); await D.go([238, 420], 300); await D.down(); await D.by(0, -120, 120, K.ease.in); await D.up(); await D.wait(800); D.mark('전체');
D.say('끝에서 더 끌면 고무줄처럼 조금만'); await D.go([238, 200], 300); await D.down(); await D.by(0, -130, 450); await D.wait(200); D.mark('고무줄'); await D.up(); await D.wait(500);
D.say('아래로 던지기'); await D.go([238, 160], 300); await D.down(); await D.by(0, 110, 130, K.ease.in); await D.up(); await D.wait(700); await D.go([238, 330], 300); await D.down(); await D.by(0, 120, 120, K.ease.in); await D.up(); await D.wait(500);
"""
# ── 목록 ↔ 페이지 ────────────────────────────────────────
REL = {"하늬": (("무진", "스승"), ("라온", "옛 친구")), "무진": (("하늬", "제자"),), "라온": (("하늬", "옛 친구"),), "미르": (("하늬", "쫓는 목소리"),)}
def rest(n):
    r, o, h, t = {p[0]: p[1:] for p in mo.PP}[n]; none = '<span style="color: var(--sub)">비어 있음</span>'; said = {"하늬": 2, "무진": 3}.get(n)
    return (col(s.prop("역할", r) + s.prop("소속", lk(o) if o != "소속 없음" else none) + s.prop("고향", lk(h)) + (s.prop("나이", "17") if n == "하늬" else "")) + col(h2("소개") + para(t))
        + col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + "".join(item(face(a, 32), a, "", b) for a, b in REL[n])) + (col(h2("백링크") + item(I("pen", 20, "sub"), "1장 · 첫 번째 등", "", f"대사 {said}")) if said else ""))
def page_html():
    b = s.main(s.cbar("", s.saved() + icon("undo", "되돌리기") + icon("open", "페이지 잠금") + icon("more", "더 보기")) + roll(s.body(s.person() + f'<div class="rest" style="display: flex; flex-direction: column; gap: 12px">{rest("하늬")}</div>', 24, 12)))
    return f'<div class="pg" data-pg="a">{roll(s.c_wikilist())}</div>{DIM}<div class="pg" data-pg="b" inert style="visibility: hidden"><div data-free class="paper" style="opacity: 0; position: absolute; inset: 0; border-radius: 28px; background: var(--bg); pointer-events: none"></div>{b}</div>'
PAGE_CSS = CSS_ + ".paper{box-shadow:0 0 0 1px var(--line),0 8px 32px #00000033}.cv-dark .paper{box-shadow:0 0 0 1px #FFFFFF40}.fly .bd{overflow:visible!important}\n"   # 옮겨 가는 동안 얼굴이 본문 칸에 잘리지 않게
PAGE = JS + "const REST = " + json.dumps({n: sep.on(rest, n)() for n in REL}, ensure_ascii=False) + r""";
const A = K.$('[data-pg=a]'), B = K.$('[data-pg=b]'), paper = K.$('.paper'), dim = K.$('.dim'), box = K.$('.rest'), fb = K.$('.ttl > span', B), tb = K.$('h1', B), kind = tb.nextElementSibling, bar = [...K.$('.bar', B).children], W = stage.offsetWidth, H = stage.offsetHeight, X = W / 2, Y = H / 2;
let to = 0, row = null, fa, ta, m0, wake, held = false, r0 = 0;
/* x = 목록 0 → 페이지 1000, r = 뒤로 끈 만큼 0–1000, y = 손가락을 따라 오르내린 만큼 */
const d = dial({ x: 0, y: 0, r: 0, o: 0 }, v => { const c = K.calm, q = c ? v.o : Math.max(0, Math.min(1, v.x / 1000)), on = q > .001, e = 1 - (1 - v.r / 1000) ** 2; see(B, on); see(dim, on && e > .001); see(A, q < 1 || e > .001); B.classList.toggle('fly', q < 1); if (!row) return;
 if (!on) { K.set(paper, { o: 0 }); K.set(ta, { o: 1 }); see(fa, true); if (!to && (v.r || v.y)) d.hold({ r: 0, y: 0 }); return; }
 const s = 1 - .1 * e, x = 16 * e, y = v.y * e, m = c ? 1 : sm(.18, .8, q), near = c ? 1 : sm(0, .1, q);
 K.set(B, { s, x, y, o: c ? q : 1 }); K.set(paper, { o: c ? 1 : sm(.03, .36, q) }); K.set(dim, { o: .5 * e * sm(0, .5, q) }); see(fa, c); K.set(ta, { o: c ? 1 : 1 - near });
 [fb, tb].forEach((el, i) => { const z = m0[i], px = X + s * (z.b.x - X) + x, py = Y + s * (z.b.y - Y) + y; K.set(el, { x: (mix(z.a.x, px, m) - X - x) / s + X - z.b.x, y: (mix(z.a.y, py, m) - Y - y) / s + Y - z.b.y, s: mix(z.k, s, m) / s, o: i ? near : 1 }); });   /* 얼굴과 이름은 줄 ↔ 제목 사이를 옮겨 감 */
 K.set(bar[0].parentElement, { o: c ? 1 : sm(.03, .36, q) }); bar.slice(1, -1).forEach(el => K.set(el, { o: c ? 1 : sm(.58, .88, q) })); [kind, ...box.children].forEach((el, i) => { const a = i ? wake[i - 1] : .72, o = c ? 1 : sm(a, a + .25, q); K.set(el, { o, y: 12 * (1 - o) }); }); });
const go = (n, v) => { to = n; A.inert = !!n; B.inert = !n; if (n) d.go({ r: 0, y: 0 }, 'base'); d.go({ x: n * 1000, o: n }, 'soft', v ? { x: v } : undefined); };
const open = e => { if (row !== e) { if (d.v.x > 0) d.hold({ x: 0, y: 0, r: 0, o: 0 }); row = e; fa = e.firstElementChild; ta = K.$$('span', e).find(t => !t.children.length && t !== fa); const n = ta.textContent; fb.textContent = n[0]; fb.style.background = fa.style.background; tb.textContent = n; box.innerHTML = REST[n];
  K.set(B, { x: 0, y: 0, s: 1 }); m0 = [[fa, fb, 40 / 48], [ta, tb, 15 / 28]].map(([p, q, k]) => { K.set(q, { x: 0, y: 0, s: 1 }); const a = K.box(p), b = K.box(q); q.style.transformOrigin = '0 0'; return { k, b, a: { x: a.x, y: a.cy - b.h * k / 2 } }; });
  const y0 = m0[1].a.y, y1 = m0[1].b.y; wake = [...box.children].map((el, i) => { const m = Math.max(0, Math.min(1, (y0 - K.box(el).y + 24) / (y0 - y1))); return Math.max(.36, Math.min(.58, .18 + .62 * (.5 - Math.sin(Math.asin(1 - 2 * m) / 3)))) + i * .01; }); }   /* 이름이 지나간 자리부터 내용이 나타남 */
  go(1); K.say('얼굴과 이름이 제목 자리로 옮겨 감', '페이지가 겹쳐 나타남'); };
K.$$('.it', A).forEach(e => K.on(e, 'click', () => open(e))); K.on(K.$('[aria-label="뒤로"]', B), 'click', () => { go(0); K.say('온 길로 돌아감', '목록이 겹쳐 나타남'); });
K.drag(root, { axis: 'x', when: () => ex < 32 && d.v.x > 1, start: () => { held = true; r0 = d.v.r; if (!to) go(1); K.say('끄는 만큼 작아지고 뒤의 목록이 비침'); }, move: g => d.hold({ r: Math.max(0, Math.min(1000, r0 + g.dx / (W * .6) * 1000)), y: 28 * Math.tanh(g.dy / 160) }),
 end: g => { held = false; if (g.vx > -200 && g.dx + 1.5 * K.toss(g.vx) > W * .35) { go(0, -Math.min(1500, Math.max(0, g.vx))); K.say('놓으면 얼굴과 이름이 제 줄로 돌아감', '목록으로 돌아옴'); } else { go(1); K.say('되밀고 놓으면 페이지에 그대로'); } }, cancel: () => { held = false; go(1); K.say('취소 · 페이지에 그대로'); } });
"""
PAGE_DEMO = r"""
const it = n => K.$$('[data-pg=a] .it').find(e => e.textContent.includes(n)), back = K.$('[data-pg=b] [aria-label="뒤로"]');
await D.wait(300); await D.tap(it('하늬')); await D.wait(900); D.mark('페이지');
D.say('왼쪽 끝에서 밀기'); await D.go([10, 430], 350); await D.down(); await D.move([215, 440], 800); await D.wait(250); D.mark('뒤가 비침'); await D.move([50, 436], 500); await D.wait(120); await D.up(); await D.wait(500);
await D.go([10, 470], 300); await D.down(); await D.move([170, 480], 450); await D.move([270, 482], 160, K.ease.lin); await D.up(); await D.wait(900); D.mark('돌아옴');
await D.tap(it('미르')); await D.go(back, 180); await D.tap(); D.say('옮겨 가는 도중에 뒤로'); await D.wait(800);
await D.tap(it('무진')); await D.wait(800); await D.go([10, 400], 300); await D.down(); await D.by(120, 0, 130, K.ease.in); await D.up(); await D.wait(700);
"""

# ── 장 넘기기 ────────────────────────────────────────────
CH2 = [("무진", "등불을 낮춰. 안개가 듣는다."), ("하늬", "안개가 문틈으로 들어오고 있어요."), ("", "무진, 외투를 벗어 문틈을 막는다."), ("무진", "소리가 나도 이름은 부르지 마."), ("하늬", "선배도 들었어요?"), ("무진", "들었지. 삼 년 전에도 같은 목소리였어."), ("", "갑판에서 종이 세 번 울린다.")]
def chap_html():
    f0 = lambda x: f'<div style="flex: none">{x}</div>'; names = [c[0] for c in s.CHAP]; hide = lambda i: "visibility: hidden; " if i else ""
    text = ["".join(f0(f()) for f in s.LINES + MORE), "".join(f0(s.say(n, t) if n else s.note(t)) for n, t in CH2), '<div style="flex: 1 1 0"></div>' + col(h1("북항의 밤", 22) + para("아래에 첫 줄 입력 · 얼굴을 눌러 화자 전환", "color: var(--sub)"), 8, "flex: none")]
    stack = '<span class="tt" style="display: inline-grid; font-size: 16px; font-weight: 700; white-space: nowrap">' + "".join(f'<span style="{hide(i)}grid-area: 1 / 1">{n}</span>' for i, n in enumerate(names)) + "</span>"   # 제목 칸은 가장 긴 제목의 폭으로 고정
    top = re.sub(r'<span style="font-size: 16px[^>]*>[^<]*</span>', stack, s.cbar(names[0], s.saved() + icon("more", "더 보기")), count=1).replace('aria-label="장 목록"', 'aria-label="장 목록" aria-expanded="false" data-anchor')
    rows = "".join(fl.mrow(I("pen", 20, "sub"), n) for n in names) + fl.mrow(I("plus", 20, "sub"), "새 장")
    menu = f'<div role="menu" class="mn" inert style="visibility: hidden; position: absolute; left: 56px; top: 64px; width: 280px; height: 208px; overflow: hidden; background: var(--menu); border-radius: 24px; box-shadow: 0 4px 24px #0000002e"><div class="ls" style="position: relative; width: 280px; padding: 8px 0; box-sizing: border-box">{rows}<span class="ck" aria-hidden="true" style="position: absolute; right: 20px; top: 22px; pointer-events: none">{I("check", 20)}</span></div></div>'
    return s.main(top + '<div style="flex: 1 1 0; min-height: 0; position: relative">' + "".join(scroll(x, cls="cb", st=hide(i) + "position: absolute; inset: 0") for i, x in enumerate(text)) + "</div>" + s.composer(24)) + menu
CHAPJ = JS + r"""
const bt = K.$('[aria-label="장 목록"]'), chev = K.$('svg', bt), tt = K.$$('.tt > span'), mn = K.$('.mn'), ls = K.$('.ls'), ck = K.$('.ck'), cb = K.$$('.cb'), rows = K.$$('button', mn); let cur = 0, open = false, bw = 160;
const d = dial({ x: 0, o: 0 }, v => { const c = K.calm, p = c ? 1 : Math.max(0, Math.min(1, v.x / 1000)), o = c ? v.o : sm(0, .3, p); see(mn, o > .002); mn.style.width = mix(bw, 280, p) + 'px'; mn.style.height = mix(48, 208, p) + 'px'; K.set(mn, { o, y: -8 * (1 - p) }); K.set(ls, { o: sm(.2, .8, p), y: -16 * (1 - p) }); K.set(chev, { r: c ? open * 180 : 180 * p }); bt.style.background = `color-mix(in srgb, var(--fill) ${Math.round(o * 100)}%, transparent)`; });
const menu = on => { open = on; bw = bt.offsetWidth; bt.setAttribute('aria-expanded', String(on)); mn.inert = !on; d.go({ x: on ? 1000 : 0, o: on ? 1 : 0 }, on ? 'base' : 'fast'); };
/* 옛것이 빠진 뒤 새것. 글이 겹쳐 읽히지 않는다 */
const swap = (els, n, y) => els.forEach((e, i) => { if (i !== n) { K.to(e, { o: 0 }, 'fast').then(() => cur !== i && see(e, false)); return; } K.after(90, () => { if (cur !== n) return; if (e.style.visibility === 'hidden') K.set(e, { o: 0, y }); see(e, true); K.to(e, { o: 1, y: 0 }, 'base'); }); });
const pick = n => { if (n !== cur) { cur = n; K.to(ck, { y: n * 48 }, 'base'); swap(tt, n, 0); swap(cb, n, 8); K.say('제목 글과 본문만 바뀌고 나머지는 그대로'); } K.after(150, () => menu(false)); };
cb.forEach((e, i) => i && K.set(e, { o: 0 })); tt.forEach((e, i) => i && K.set(e, { o: 0 }));
K.on(bt, 'click', () => { menu(!open); K.say(open ? '제목에서 메뉴가 펼쳐짐' : '제목으로 다시 접힘'); }); rows.forEach((e, i) => K.on(e, 'click', () => { if (i < 3) pick(i); else { menu(false); K.say('이 시안에서는 장 넘기기만'); } }));
K.on(root, 'click', e => { if (open && !mn.contains(e.target) && !bt.contains(e.target)) menu(false); }); K.on(document, 'keydown', e => { if (e.key === 'Escape' && open) menu(false); });
"""
CHAP_DEMO = r"""
const bt = K.$('[aria-label="장 목록"]'), r = K.$$('.mn button');
await D.wait(200); await D.scroll('.cb', 170, 500); await D.tap(bt); await D.wait(700); D.mark('메뉴'); await D.tap(r[1]); await D.wait(1000); D.mark('2장');
await D.tap(bt); await D.wait(450); await D.tap(r[2]); await D.wait(1000);
await D.tap(bt); await D.tap(); D.say('펼치는 도중에 다시 누르면 접힘'); await D.wait(700);
await D.tap(bt); await D.wait(400); await D.tap(r[0]); D.say('1장은 읽던 자리 그대로'); await D.wait(1000);
"""

# ── 밝기 ─────────────────────────────────────────────────
MODES = ("기기 설정", "밝게", "어둡게")
def theme_html():
    x = roll(ex_.c_theme()); a = x.index('<button type="button" aria-pressed="true"'); a = x.rindex("<div", 0, a); b = x.index("</div>", a) + 6
    lab = "".join(f'<span style="flex: 1 1 0; display: flex; align-items: center; justify-content: center">{t}</span>' for t in MODES)
    pill = f'<div class="pl" aria-hidden="true" style="position: absolute; left: 0; top: 0; width: 137px; height: 48px; border-radius: 24px; overflow: hidden; background: var(--on); color: var(--inv); pointer-events: none"><div style="position: absolute; left: 0; top: 0; width: 427px; height: 48px; display: flex; gap: 8px; font-size: 15px; font-weight: 500">{lab}</div></div>'
    x = x[:a] + '<div class="sg" style="position: relative">' + row("".join(s.chip(t, False, "flex: 1 1 0; text-align: center") for t in MODES), 8) + pill + "</div>" + x[b:]
    layer = lambda m, e="": f'<div class="th sl cv-{m}"{e} style="{"visibility: hidden; " if e else ""}position: absolute; inset: 0; display: flex; background: var(--bg); color: var(--on)">{x}</div>'
    return layer("light") + layer("dark", ' inert aria-hidden="true"')
THEME = JS + r"""
const [L, N] = K.$$('.th'), pl = K.$$('.pl'), chips = K.$$('.sg button', L), sys = () => an.classList.contains('cv-dark'), dark = () => sel === 2 || sel === 0 && sys(); let sel = 0;
/* 밝은 층 위에 어두운 층. 겹치는 정도와 고른 표시의 자리를 두 층이 함께 쓴다 */
const d = dial({ x: 0, o: dark() ? 1 : 0 }, v => { see(N, v.o > .002); K.set(N, { o: v.o }); pl.forEach(e => { K.set(e, { x: v.x }); K.set(e.firstElementChild, { x: -v.x }); }); }); d.hold({ x: 0 });
const go = () => { chips.forEach((e, i) => e.setAttribute('aria-pressed', String(i === sel))); d.go({ x: sel * 145, o: dark() ? 1 : 0 }, 'base'); };
chips.forEach((e, i) => { e.setAttribute('aria-pressed', String(!i)); K.on(e, 'click', () => { const was = dark(); sel = i; go(); K.say(dark() === was ? '색은 그대로 · 고른 표시만 옮겨 감' : '화면 전체가 짧게 겹쳐 바뀜'); }); });
K.on(btn('dark'), 'click', () => { if (!sel) { go(); K.say('기기 설정을 따라 바뀜'); } });
"""
THEME_DEMO = r"""
const c = K.$$('.th')[0].querySelectorAll('.sg button');
await D.wait(400); await D.tap(c[2]); await D.wait(900); D.mark('어둡게'); await D.tap(c[1]); await D.wait(900); await D.tap(c[2]); await D.wait(700);
await D.tap(c[1]); await D.go(c[2], 120); await D.tap(); D.say('바뀌는 도중에 다시 골라도 그 자리에서 이어짐'); await D.wait(800); await D.tap(c[0]); await D.wait(800);
"""
# ── 접고 펴기 ────────────────────────────────────────────
def fold_html():
    x = s.cbar("1장 · 첫 번째 등"); left = x[x.index(">") + 1:x.index('<div style="flex: 1 1 0">')]; ab = "position: absolute; left: 0; top: 0; height: 48px; display: flex; align-items: center"
    head = s.bar(f'<div style="position: relative; width: 240px; height: 48px; flex: none"><div class="ca" style="{ab}">{left}</div><div class="cr" style="visibility: hidden; {ab}">{s.crumb("원고", "1장")}</div></div>',
                 s.saved('<span class="cnt" style="visibility: hidden">1,284자 · </span>저장됨') + f'<div class="pn" style="visibility: hidden; width: 0; overflow: hidden; flex: none">{icon("panel", "사이드 보기")}</div>' + icon("more", "더 보기"), "padding: 8px; gap: 0; ")
    text = scroll('<div class="inn" style="display: flex; flex-direction: column; gap: 16px; flex: none">' + "".join(f'<div class="bk" style="flex: none">{f()}</div>' for f in s.LINES + MORE) + "</div>", cls="list")
    return (f'<div class="dev" style="position: absolute; left: 228px; top: 0; bottom: 0; width: 475px; overflow: hidden; border-radius: 28px; background: var(--bg); box-shadow: 0 0 0 1px var(--line)"><div class="sd" inert style="visibility: hidden; position: absolute; left: 0; top: 0; bottom: 0; display: flex">{s.side("c1")}</div>'
            f'<div class="mw" style="position: absolute; left: 0; top: 0; bottom: 0; width: 475px; display: flex">{s.main(head + text + s.composer(24))}</div></div>')
def folding(b):
    """접고 펴는 단추는 앱의 것이 아니므로 시안의 위 줄(시연 · 느리게 …)에 둔다."""
    p, t, f, q, z = b
    def g():
        x = f(); m = re.search(r'<button type="button" data-ctl="dark".*?</button>', x)[0]; e = '<button type="button" data-ctl="reset"'
        return x.replace(e, m.replace('"dark"', '"fold"').replace("어둡게", "펼친 화면") + e, 1)
    return (p, t, g, q, z)
FOLD = JS + r"""
const [dev, sd, mw, ca, cr, cnt, pn, sc, inn] = ['.dev', '.sd', '.mw', '.ca', '.cr', '.cnt', '.pn', '.list', '.inn'].map(q => K.$(q)), main = K.$('main'), hd = K.$('.bar', main), ft = K.$('footer', main), bk = K.$$('.bk'), sw = an.querySelector('[data-ctl=fold]');
let to = 0, from = 0, turn = [], keep = bk[0], ky = 0;   /* turn = 줄바꿈이 달라지는 글, keep = 읽던 블록, ky = 그 높이 */
const lay = p => { const w = mix(475, 932, p), pad = mix(24, 48, p); dev.style.left = (932 - w) / 2 + 'px'; dev.style.width = w + 'px'; mw.style.left = 248 * p + 'px'; mw.style.width = w - 248 * p + 'px'; K.set(sd, { x: 248 * (p - 1) }); see(sd, p > 0);
 main.style.paddingTop = 8 * p + 'px'; hd.style.padding = `8px ${8 + 4 * p}px`; hd.style.gap = 4 * p + 'px'; pn.style.width = 48 * p + 'px'; ft.style.padding = `4px ${pad}px 16px`; sc.style.padding = `16px ${pad}px 24px`; };
/* 두 폭에서 줄바꿈을 미리 잰다. 자리가 같은 낱말은 그대로 두고, 다른 줄로 가는 낱말만 사라졌다 새 자리에 나타난다 */
const plan = () => { const all = bk.map(b => { const t = K.$('p', b), html = t.innerHTML, wr = document.createElement('span'); wr.style.display = 'block'; wr.append(...t.childNodes); t.append(wr);
  [...wr.childNodes].forEach(n => { if (n.nodeType === 3) n.replaceWith(...n.data.split(/(\s+)/).filter(Boolean).map(x => { if (!x.trim()) return x; const e = document.createElement('span'); e.textContent = x; return e; })); }); return { t, html, wr, wd: [...wr.children] }; });
 const [A, B] = [0, 1].map(p => { lay(p); return all.map(z => { const b = K.box(z.t); return { w: b.w, h: b.h, c: K.box(z.wr).w, at: z.wd.map(e => { const q = K.box(e); return [q.x - b.x, q.y - b.y]; }) }; }); });
 turn = all.map((z, i) => ({ ...z, a: A[i], b: B[i], go: z.wd.filter((e, j) => Math.hypot(A[i].at[j][0] - B[i].at[j][0], A[i].at[j][1] - B[i].at[j][1]) > 1) })).filter(z => { if (z.go.length) return true; z.t.innerHTML = z.html; }); };
const clean = () => { turn.forEach(z => { z.t.innerHTML = z.html; z.t.style.width = z.t.style.height = z.t.style.boxSizing = ''; }); turn = []; };
const stay = k => { K.set(inn, { y: 0 }); sc.scrollTop = Math.round(sc.scrollTop + K.box(keep).y - ky); K.set(inn, { y: (ky - K.box(keep).y) * (1 - k) }); };   /* 읽던 블록을 같은 높이에. 글의 처음 · 끝이라 스크롤이 모자라면 조금씩 제자리로 */
const d = dial({ x: 0 }, v => { const p = Math.max(0, Math.min(1, v.x / 1000)), h = sm(.55, .9, p); lay(p);
 turn.forEach(z => { const bub = z.t.classList.contains('tx'); z.t.style.boxSizing = 'border-box'; z.t.style.height = mix(z.a.h, z.b.h, p) + 'px'; if (bub) z.t.style.width = mix(z.a.w, z.b.w, sm(0, .65, p)) + 'px'; z.wr.style.width = (p < .5 ? z.a.c : z.b.c) + .5 + 'px'; const o = p < .5 ? 1 - sm(.05, .35, p) : sm(.66, .95, p); z.go.forEach(e => { e.style.opacity = o; }); });
 K.set(ca, { o: 1 - sm(.1, .4, p) }); see(ca, p < .4); [cr, cnt, pn].forEach(e => { K.set(e, { o: h }); see(e, p > .55); }); stay(to === from ? 1 : Math.min(1, Math.abs(p - from) / Math.abs(to - from))); });
const go = n => { const p = d.v.x / 1000; if (!turn.length) { ky = K.box(sc).y + K.box(sc).h * .42; keep = bk.reduce((a, b) => Math.abs(K.box(b).cy - ky) < Math.abs(K.box(a).cy - ky) ? b : a); ky = K.box(keep).y; const y = sc.scrollTop; plan(); lay(p); sc.scrollTop = y; } else ky = K.box(keep).y;
 to = n; from = p; sd.inert = !n; sw.classList.toggle('on', !!n); sw.setAttribute('aria-pressed', String(!!n)); K.say('읽던 줄은 같은 높이 · 「' + (K.$('.tx', keep) || keep).textContent.slice(0, 24).trim() + '」');
 if (K.calm) [sd, mw].forEach(e => { K.set(e, { o: 0 }); K.to(e, { o: 1 }); }); d.go({ x: n * 1000 }, 'soft').then(() => { if (d.v.x === to * 1000 && turn.length) { clean(); stay(1); } }); };
sw.classList.remove('on'); sw.setAttribute('aria-pressed', 'false'); K.on(sw, 'click', () => go(1 - to)); K.fold = () => go(1 - to);
"""
FOLD_DEMO = r"""
await D.wait(300); D.say('접은 화면에서 읽던 자리'); await D.scroll('.list', 130, 700); await D.wait(500);
K.fold(); await D.wait(1500); D.mark('펼침'); K.fold(); await D.wait(1300); D.mark('접음');
K.fold(); await D.wait(170); K.fold(); D.say('펼치는 도중에 접어도 그 자리에서 되돌아감', '바로 다시 접음'); await D.wait(1100); K.fold(); await D.wait(1200); K.fold(); await D.wait(900);
"""
BOARDS = [("화면 사이의 전환 · 목록, 시트, 사이드바, 장", [
  board("Page", "목록에서 페이지로, 손가락으로 뒤로", page_html, PAGE, PAGE_DEMO, PAGE_CSS, note="인물 누르기 · 왼쪽 끝에서 밀어 뒤로"),
  board("Sheet", "사이드 보기 시트", sheet_html, SHEET, SHEET_DEMO, SHEET_CSS, note="하늬 링크 누르기 · 시트를 끌거나 던지기"),
  board("Drawer", "사이드바 끌어 열기", drawer_html, DRAWER, DRAWER_DEMO, CSS_, note="왼쪽 끝에서 끌기 · ≡ 누르기"),
  board("Chapter", "장 넘기기", chap_html, CHAPJ, CHAP_DEMO, CSS_, note="장 제목 누르기")]),
 ("화면 사이의 전환 · 밝기, 접고 펴기", [
  board("Theme", "밝기 바꾸기", theme_html, THEME, THEME_DEMO, CSS_, note="밝기 누르기"),
  folding(board("Fold", "접은 화면과 펼친 화면", fold_html, FOLD, FOLD_DEMO, CSS_ + ".stage{background:var(--side)}\n", "open", note="위의 펼친 화면을 눌러 접고 펴기"))])]
