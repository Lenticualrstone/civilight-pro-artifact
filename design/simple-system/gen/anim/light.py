"""배경 빛: 메인 홈의 일렁임이 프로젝트로 들어갈 때 가장자리를 타고 오름 · 스크롤 방향을 따르는 오로라."""
from anim.kit import *
import glow as gw
LJS = pathlib.Path(__file__).with_name("light.js").read_text()
LCSS = ".an{" + gw.VARS + """
.lx{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;--z:40px;-webkit-mask:linear-gradient(to top,#000 var(--z),transparent calc(var(--z) + 48px)),linear-gradient(to right,#000 8px,transparent 28px),linear-gradient(to left,#000 8px,transparent 28px),linear-gradient(to bottom,#000 8px,transparent 28px),linear-gradient(var(--cap),var(--cap));mask:linear-gradient(to top,#000 var(--z),transparent calc(var(--z) + 48px)),linear-gradient(to right,#000 8px,transparent 28px),linear-gradient(to left,#000 8px,transparent 28px),linear-gradient(to bottom,#000 8px,transparent 28px),linear-gradient(var(--cap),var(--cap))}
.pg{position:absolute;inset:0;display:flex}.pg[inert]{pointer-events:none}
.bk{will-change:transform}
}
""" + gw.GCSS.replace(".gw{", ".an{", 1)
SCSS = LCSS + ".lx{--z:20px!important}.cmp{box-shadow:0 -1px 0 var(--line)!important}\n"
OCSS = LCSS + '.frame::before{content:"";position:absolute;left:8px;top:8px;bottom:8px;width:240px;border-radius:28px;background:var(--fill)}.stage nav{background:transparent!important}\n'
def lit(id, title, html, init, demo, css, size="cover", note=""):
    """빛이 있는 화면. 경로는 15쪽(glow/)."""
    p, t, f, q, z = board(id, title, html, LJS + init, demo, css, size, note); g = lambda: f().replace('<canvas data-free class="fx"', '<canvas data-free class="lx" aria-hidden="true"></canvas><canvas data-free class="fx"', 1)
    return (f"glow/{id}", t, g, q, z)
# ── 가 메인 홈 → 프로젝트 홈 ─────────────────────────────
PROJ = [("유리등 항로", "원고 3장 · 오늘"), ("겨울 우편국", "원고 1장 · 12월 20일"), ("이름 없는 도시", "페이지 2 · 11월 30일"), ("종이배 합창단", "원고 2장 · 11월 12일"), ("북쪽 창고", "원고 1장 · 10월 28일"), ("모래 위의 등대", "페이지 6 · 10월 3일"), ("늦은 편지", "원고 4장 · 9월 17일")]
def pages(a, b):
    a = gw.low(gw.put(a, gw.light()), 72).replace('class="bd"', 'class="bd scroll fade" data-scroll="down"', 1); b = b.replace('class="bd"', 'class="bd scroll" data-scroll="down"', 1)
    fix = lambda x: re.sub(r'(class="bd scroll[^>]*?)overflow: hidden; ', r'\1', x, count=1)
    return f'<div class="pg" data-pg="a">{fix(a)}</div><div class="pg" data-pg="b" inert style="visibility: hidden">{fix(b)}</div>'
def rows(ps, h=64): return "".join(item(I("book", 22, "sub"), a, b, I("staron", 20, "gold") if i == 0 else "", "cover/Overview", h) for i, (a, b) in enumerate(ps))
def c_enter():
    a = s.main(s.cbar("", icon("search", "검색") + icon("more", "더 보기"), menu=True) + s.body(h1("프로젝트") + s.resume(True) + col(h2("모든 프로젝트") + rows(PROJ) + quiet("새 프로젝트", "plus", edge="left")), 24, 24))
    return pages(a, s.c_over())
def o_enter():
    a = s.o_home(); i = a.index("모래") if "모래" in a else 0; more = "".join(item(I("book", 22, "sub"), a_, b_, sub(c), "open/Overview", 64) for a_, b_, c in (("종이배 합창단", "원고 2장 · 페이지 9", "11월 12일"), ("북쪽 창고", "원고 1장 · 페이지 3", "10월 28일"), ("늦은 편지", "원고 4장 · 페이지 11", "9월 17일")))
    k = a.index("이름 없는 도시"); k = a.index("</a>", k) + 4 + (0 if a[a.index("</a>", k) + 4:].startswith("<") else 0); return pages(a[:k] + more + a[k:], s.o_overview())
ENTER = r"""
const A = K.$('[data-pg=a]'), B = K.$('[data-pg=b]'), W = stage.offsetWidth, sc = K.$('.bd', A), flow = K.flow(sc), open = !!K.$('nav', A);
K.$$('.bl').forEach(e => { e.style.display = 'none'; });
const leaf = (r, t) => K.$$('span,h1', r).find(e => !e.children.length && e.textContent === t), row = K.$$('.it', A).find(e => leaf(e, '유리등 항로')), ta = leaf(row, '유리등 항로'), tb = K.$('h1', B), ab = K.$('.bar', A), bb = K.$('.bar', B);
const bd = K.$('.bd', B), kids = [...bd.children].slice(1).flatMap(e => e.tagName === 'DIV' && !e.classList.contains('res') ? [...e.querySelectorAll('.h2,.it')] : [e]), para = K.$('p', bd), cardA = open && K.$('.res', A), cardB = open && K.$('.res', B), word = open ? [...cardB.children] : [];   // 펼친 화면: 이어 쓰기 칸은 두 화면에 모두 있으므로 이어서 옮긴다
const icA = [...ab.querySelectorAll('button,a')].slice(-2)[0], al = e => e.getAttribute('aria-label'), icB = [...bb.children].filter(e => al(e) !== '더 보기' && al(e) !== '사이드바 열기' && e.children.length + e.textContent.length);
const navA = open ? [...K.$('nav', A).children].filter(e => e.textContent) : [], navB = open ? [...K.$('nav', B).children].filter(e => e.textContent) : [], same = e => ['검색', '메모', '설정'].includes(e.textContent.trim());
let to = 0, q = { v: 0, d: 0 }, L = { v: 0, d: 0 }, tm = 2, tap = 0, tx = .5, held = false, m0 = null, shown = -1;
const spr1 = (o, T, k, dt) => { for (let i = 0; i < 4; i++) { const h = dt / 4; o.d += ((T - o.v) * k - 2 * Math.sqrt(k) * o.d) * h; o.v += o.d * h; } if (Math.abs(T - o.v) < .0015 && Math.abs(o.d) < .02) { o.v = T; o.d = 0; } };
const measure = () => { K.set(tb, { x: 0, y: 0, s: 1 }); open && K.set(cardB, { y: 0 }); const a = K.box(ta), b = K.box(tb), c = open && K.box(cardA), d = open && K.box(cardB); m0 = { x: a.x - b.x, y: a.cy - b.cy, s: 15 / 28, cy: open ? c.y - d.y : 0, card: open && c.b > 72 }; Object.assign(tb.style, { transformOrigin: '0 50%', position: 'relative', zIndex: 3 }); };
const paintQ = v => { if (v === shown) return; const on = v > .001; if (on && !m0) measure(); if (!on) m0 = null; shown = v; const c = K.calm, sm = K.sm, r = 1 - sm(0, .72, v);   // r = 제목이 아직 갈 거리. 제목이 먼저 닿고 나머지가 뒤따른다
  B.style.visibility = on ? '' : 'hidden'; ta.style.visibility = on && !c ? 'hidden' : ''; if (!on) { [sc, ab, ...navA].forEach(e => { K.set(e, { o: 1, s: 1 }); }); if (open) cardA.style.visibility = ''; return; }
 K.set(sc, { o: 1 - sm(0, .4, v), s: c ? 1 : 1 - .03 * v }); K.set(ab, { o: 0 }); icB.forEach(e => K.set(e, al(e) === '검색' ? { x: c ? 0 : 48 * (1 - v) } : { o: sm(.3, .9, v) }));
 K.set(tb, c ? { o: v } : { x: m0.x * r, y: m0.y * r, s: 1 - (1 - m0.s) * r }); const cd = m0.card && !c; if (open) cardA.style.visibility = cd ? 'hidden' : ''; if (cd) { K.set(cardB, { y: m0.cy * r, o: 1 }); word.forEach(e => K.set(e, { o: 1 - .92 * sm(.02, .2, v) * (1 - sm(.55, .85, v)) })); }   // 제목이 지나가는 동안 칸 안의 글은 비켜 준다
 [para, ...kids].forEach((e, i) => { if (e === cardB && cd) return; const near = i < (open ? 1 : 2), p = near ? sm(.62, .9, v) : sm(.3 + Math.min(.12, i * .012), .74 + Math.min(.12, i * .012), v); K.set(e, { o: p, y: c ? 0 : (1 - p) * 24 }); });
 navA.forEach(e => K.set(e, { o: same(e) ? 0 : 1 - sm(0, .4, v) })); navB.forEach((e, i) => { if (!same(e)) { const p = sm(.3 + i * .02, .8 + i * .02, v); K.set(e, { o: p, y: c ? 0 : (1 - p) * 12 }); } }); };
const go = (n, v = 0) => { to = n; q.d = v; A.toggleAttribute('inert', !!n); B.toggleAttribute('inert', !n); };
K.on(row, 'click', e => { const b = K.box(row); tx = (e.isTrusted ? (e.clientX - stage.getBoundingClientRect().left) / stage.getBoundingClientRect().width : (b.x + b.w * .4) / W); tap = 1; K.buzz(); go(1); K.say('빛이 아래에서 양옆을 타고 올라 위에서 만남', '화면이 겹쳐 바뀌고 빛은 제자리에서 꺼짐'); });
K.$$('.it', A).forEach(e => e !== row && K.on(e, 'click', () => K.say('이 시안에서는 유리등 항로만 열림')));
K.drag(root, { axis: 'x', slop: 6, when: () => to === 1, start: g => { if (g.x0 > 32) { g.no = true; return; } held = true; K.say('뒤로 끄는 만큼 빛이 거꾸로 내려옴', '뒤로 끄는 중'); }, move: g => { if (g.no) return; L.v = Math.max(0, Math.min(1, 1 - Math.max(0, g.dx) / (W * .9))); q.v = 1 - .2 * (1 - L.v); q.d = L.d = 0; /* 끄는 동안 지금 화면은 읽을 수 있게 남고, 빛만 손가락을 따른다 */ },
 end: g => { if (g.no) return; held = false; const p = (g.dx + K.toss(g.vx)) / W; if (p > .35) { K.buzz(); go(0, -g.vx / W); K.say('빛이 다시 아래에 모임', '홈으로 돌아옴'); } else { go(1, -g.vx / W); K.say('놓으면 제자리로'); } }, cancel: g => { if (!g.no) { held = false; go(1); } } });
K.every(dt => { if (!K.calm) tm += dt; tap *= Math.exp(-dt * 3.2); flow.step(dt); if (!held) { if (K.calm) { const s1 = o => { o.v += Math.sign(to - o.v) * Math.min(Math.abs(to - o.v), dt / .16); }; s1(q); s1(L); } else { spr1(q, to, to ? 190 : 230, dt); spr1(L, to, 26, dt); } } paintQ(q.v);
 K.wipe(); const l = Math.max(0, Math.min(1, L.v)), mv = K.calm ? 0 : K.sm(0, .22, l), P = K.P, g = Math.min(1, flow.down + flow.up); if (l < .999) K.band({ t: K.calm ? 0 : (P + 40) * K.sm(.1, 1, l), h: K.calm ? K.half : K.half + (P - K.half) * K.sm(0, .7, l), ht: 40 + 300 * mv, hh: 80, drift: tm * .05 + l * 1.5, a: (.8 + .2 * mv) * (1 - K.sm(.82, 1, l)) * (K.calm ? 1 - l : 1), core: mv * .95,
  d: (w, side) => { const x = .5 + side * w * .5, rest = (34 + 74 * K.plume(w, side, tm)) * (1 + .7 * tap * Math.exp(-(((x - tx) / .2) ** 2)) + .25 * g); return rest * (1 - mv) + (12 + 40 * (1 - w)) * mv; } });
 if (l < .02) K.aurora(flow, tm, .9); });
"""
ENTER_DEMO = r"""
const row = K.$$('[data-pg=a] .it').find(e => e.textContent.includes('유리등 항로')), H = stage.offsetHeight, W = stage.offsetWidth, sc = K.$('[data-pg=a] .bd');
D.say('쉴 때는 맨 아래에서만 일렁임'); await D.wait(900); await D.tap(row); await D.wait(1300); D.mark('들어감');
D.say('왼쪽 끝에서 밀어 뒤로'); await D.go([8, H * .55], 350); await D.down(); await D.move([W * .5, H * .56], 900); await D.wait(250); D.mark('끄는 중'); await D.move([W * .72, H * .56], 180); await D.up(); await D.wait(1300);
D.say('아래로 내리면 빛이 아래에서 일어남'); await D.go([W * .6, H * .75], 300); await D.scroll(sc, 400, 380); await D.wait(900); D.say('위로 올리면 위에서 일어남'); await D.scroll(sc, -400, 380); await D.wait(900);
"""
# ── 나 스크롤 오로라 ─────────────────────────────────────
TALK = [("하늬", "그럼 누구 거지?"), ("", "등불이 한 번 깜빡인다."), ("무진", "이 배에 우리 말고 누가 또 있지?"), ("하늬", "등을 꺼 볼게요."), ("무진", "안 돼. 끄면 돌아올 길이 없어."), ("하늬", "안개가 문틈으로 들어오고 있어요."), ("", "무진, 외투를 벗어 문틈을 막는다."), ("무진", "소리가 나도 이름은 부르지 마."), ("하늬", "선배도 들었어요?"), ("무진", "들었지. 삼 년 전에도 같은 목소리였어."), ("", "갑판에서 종이 세 번 울린다."), ("하늬", "대소등은 내일 밤이잖아요."), ("무진", "종은 사람이 치는 게 아니야. 안개가 짙어지면 저절로 울려."), ("하늬", "그러면 지금 나가야 해요."), ("무진", "등을 들어. 내가 앞에 설게."), ("", "복도 끝에서 푸른 빛이 번진다."), ("하늬", "저 빛, 유리등이 아니에요."), ("무진", "알아. 그래도 눈을 떼지 마."), ("하늬", "발자국이 다시 생겼어요. 이번에는 우리 쪽으로요."), ("무진", "천천히 물러서. 벽에 등을 붙이고."), ("", "빛이 문 앞에서 멈춘다."), ("하늬", "멈췄어요."), ("무진", "문을 열어 달라는 거야."), ("하늬", "열면 어떻게 돼요?"), ("무진", "아무도 돌아와서 말해 준 적이 없어.")]
def talk(): return "".join(f'<div class="bk" style="flex: none">{f()}</div>' for f in s.LINES + [(lambda n=n, t=t: s.say(n, t) if n else s.note(t)) for n, t in TALK])
def inner(x, gap=16): return f'<div class="inn" style="display: flex; flex-direction: column; gap: {gap}px; flex: none">{x}</div>'
def c_roll(): return s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기")) + scroll(inner(talk()), cls="list") + s.composer(24))
def o_roll(): return s.side("c1") + s.omain(s.bar(s.crumb("원고", "1장"), s.saved() + icon("panel", "사이드 보기") + icon("more", "더 보기")) + scroll(inner(talk()), 48, cls="list") + s.composer(48))
ROLL = r"""
const sc = K.$('.list'), inn = K.$('.inn'), bk = K.$$('.bk'), flow = K.flow(sc); let tm = 2, fy = stage.offsetHeight * .6; bk.forEach(e => { e.__cy = K.box(e).cy + sc.scrollTop; });
K.on(root, 'pointermove', e => { const r = stage.getBoundingClientRect(); fy = (e.clientY - r.top) / r.height * stage.offsetHeight; });
const word = m => m.down > .35 ? '내리는 중 · 빛이 아래에서 일어남' : m.up > .35 ? '올리는 중 · 빛이 위에서 일어남' : 0; let last = 0;
K.every(dt => { if (!K.calm) tm += dt; const m = flow.step(dt), w = word(m); if (w && w !== last) { last = w; K.say(w); } if (!K.calm) K.lag(bk, m, fy);
 if (m.hit && !K.calm) { inn.style.transformOrigin = m.hit > 0 ? '50% 100%' : '50% 0'; K.to(inn, { sy: 1 }, 'drop', { sy: .9 * Math.abs(m.hit) }); K.buzz(); last = 0; K.say(m.hit > 0 ? '끝에 닿음 · 글이 조금 늘어났다 돌아옴' : '처음에 닿음 · 글이 조금 늘어났다 돌아옴'); }
 K.wipe(); K.aurora(K.calm ? { ...m, run: 0 } : m, tm); });
"""
ROLL_DEMO = r"""
const sc = K.$('.list'), W = stage.offsetWidth, H = stage.offsetHeight, x = W * .72;
const flick = async (dy, ms) => { const a = dy > 0 ? H * .7 : H * .3, b = dy > 0 ? H * .3 : H * .7; await D.go([x, a], 260); await D.down(); const y = sc.scrollTop, g = Math.abs(b - a); await Promise.all([D.move([x, b], 200, K.ease.lin), K.tween(200, p => { sc.scrollTop = y + Math.sign(dy) * g * p; }, K.ease.lin)]); await D.up(); const y2 = sc.scrollTop; await K.tween(ms, p => { sc.scrollTop = y2 + (dy - Math.sign(dy) * g) * p; }, K.ease.out); };
await D.wait(500); D.say('천천히 읽을 때는 빛 없음'); await D.scroll(sc, 110, 1500); await D.wait(300);
await flick(900, 900); await D.wait(500); await flick(1500, 700); await D.wait(1100); await flick(-1100, 900); await D.wait(400); await flick(-2600, 500); await D.wait(1200);
"""
BOARDS = [("가 · 메인 홈 → 프로젝트 홈  (▶ 재생 후 시연 · 또는 유리등 항로를 누름)", [lit("Enter", "메인 홈에서 프로젝트로", c_enter, ENTER, ENTER_DEMO, LCSS, note="유리등 항로를 누르기 · 왼쪽 끝에서 밀면 뒤로"), lit("OEnter", "메인 홈에서 프로젝트로, 펼친 화면", o_enter, ENTER, ENTER_DEMO, OCSS, "open", note="유리등 항로를 누르기 · 왼쪽 끝에서 밀면 뒤로")]),
 ("나 · 스크롤 오로라  (▶ 재생 후 시연 · 또는 직접 스크롤)", [lit("Scroll", "원고를 스크롤할 때", c_roll, ROLL, ROLL_DEMO, SCSS, note="빠르게 내리고 올리기"), lit("OScroll", "원고를 스크롤할 때, 펼친 화면", o_roll, ROLL, ROLL_DEMO, SCSS + OCSS.replace(LCSS, ""), "open", note="빠르게 내리고 올리기")])]
