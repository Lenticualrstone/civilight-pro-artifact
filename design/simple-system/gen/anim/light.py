"""배경 빛: 메인 홈의 일렁임이 프로젝트로 들어갈 때 가장자리를 타고 오름 · 스크롤 방향을 따르는 오로라."""
from anim.kit import *
import glow as gw, home as hm, lux
from ic.base import VCSS
LJS = pathlib.Path(__file__).with_name("light.js").read_text().replace("/*LUX*/", lux.JS)
LCSS = VCSS + hm.HM + ".an{" + gw.VARS + """
.lx{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;--z:64px;-webkit-mask:linear-gradient(to top,#000 var(--z),transparent calc(var(--z) + 48px)),linear-gradient(to right,#000 6px,transparent 24px),linear-gradient(to left,#000 6px,transparent 24px),linear-gradient(to bottom,#000 6px,transparent 24px),linear-gradient(var(--cap),var(--cap));mask:linear-gradient(to top,#000 var(--z),transparent calc(var(--z) + 48px)),linear-gradient(to right,#000 6px,transparent 24px),linear-gradient(to left,#000 6px,transparent 24px),linear-gradient(to bottom,#000 6px,transparent 24px),linear-gradient(var(--cap),var(--cap))}
&.rf.cv-light .fx{opacity:""" + str(gw.cap(0, 3, gw.REF)) + """}&.rf.cv-dark .fx{opacity:""" + str(gw.cap(1, 3, gw.REF)) + """}
.pg{position:absolute;inset:0;display:flex}.pg[inert]{pointer-events:none}
.bk{will-change:transform}
}
""" + gw.GCSS.replace(".gw{", ".an{", 1)
SCSS = LCSS + ".lx{--z:20px!important}.cmp{box-shadow:0 -1px 0 var(--line)!important}\n"
OCSS = LCSS + '.frame{background:var(--fill)!important}.frame::before{content:"";position:absolute;left:256px;top:8px;right:8px;bottom:8px;border-radius:20px;background:var(--bg);box-shadow:0 0 0 1px var(--line)}.stage main{background:transparent!important;box-shadow:none!important}\n'   # 바닥(회색) 위에 본문만 흰 종이. 빛은 그 사이에 놓인다
def lit(id, title, html, init, demo, css, size="cover", note="", kind="flow", pal=0, dark=False):
    """빛이 있는 화면. 경로는 15쪽(glow/). kind = 바닥의 빛의 모양, pal = 색 묶음(lux_field.js). pal 1이면 테두리 빛도 자료의 색. dark면 처음부터 어둡게."""
    p, t, f, q, z = board(id, title, html, (f"K.kind = '{kind}';\n" if kind != "flow" else "") + (f"K.pal = 1; Object.assign(HUES, {json.dumps(gw.RING)});\n" if pal else "") + LJS + init, demo, css, size, note); g = lambda: f().replace('<canvas data-free class="fx"', '<canvas data-free class="lx" aria-hidden="true"></canvas><canvas data-free class="fx"', 1).replace('class="an sl cv-light"', f'class="an {"rf " if pal else ""}sl {"cv-dark" if dark else "cv-light"}"', 1).replace('data-ctl="dark" aria-pressed="false"', f'data-ctl="dark"{""" class="on" aria-pressed="true\"""" if dark else """ aria-pressed="false\""""}', 1)
    if dark: q = dict(q, dark=True, stills=[dict(theme="cv-dark mv")])
    return (f"glow/{id}", t, g, q, z)
# ── 가 메인 홈 → 프로젝트 홈 ─────────────────────────────
def pages(a, b):
    b = b.replace('class="bd"', 'class="bd scroll" data-scroll="down"', 1)
    fix = lambda x: re.sub(r'(class="(?:bd|r0|r1) scroll[^>]*?)overflow: hidden; ', r'\1', x)
    return f'<div class="pg hm" data-pg="a">{fix(a)}</div><div class="pg" data-pg="b" inert style="visibility: hidden">{fix(b)}</div>'
def c_enter(mark=None): return pages(hm.finder(hm.c_main(mark), 24), s.c_over())
def o_enter(mark=None): return pages(hm.finder(hm.shelf(hm.o_main(mark)), 48), hm.shelf(s.o_overview().replace(s.resume(), hm.resume(True))))
ENTER = r"""
const A = K.$('[data-pg=a]'), B = K.$('[data-pg=b]'), W = stage.offsetWidth, sc = K.$('.bd', A), flow = K.flow(sc), open = !!K.$('nav', A), mA = K.$('main', A);
/* ── 검색: 가운데의 입력란이 그대로 위로 올라가 검색 화면의 입력란이 된다 ── */
const fs = K.$('.fs', A), pl = K.$('.pl', A), pq = K.$('.pq', A), pi = K.$('.pi', A), pX = K.$('.px', A), fd = K.$('.fd', A), r0 = K.$('.r0', fd), r1 = K.$('.r1', fd), no = K.$('.no', fd), rest = [...sc.children].filter(e => e !== fs), hb = K.box(mA), s0 = K.box(fs), P0 = { x: s0.x - hb.x, y: s0.y - hb.y, w: s0.w }, P1 = { x: 16, y: 4, w: hb.w - 32 };
mA.appendChild(pl); Object.assign(pl.style, { inset: 'auto', left: 0, top: 0, width: P0.w + 'px', height: '56px', zIndex: 2 }); K.set(pl, { x: P0.x, y: P0.y });
let ft = 0; const f = { v: 0, d: 0 }, data = K.$$('.it', r1).map(e => ({ e, g: e.closest('.gp'), t: K.$$('span', e).filter(x => !x.children.length && x.textContent.length > 1).map(x => [x, x.textContent]) }));
const esc = x => x.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]);
const cs = K.$('.cs', r1), chips = K.$$('button', cs); let kind = '', was = null;
/* 범위 칩은 늘 넷. 숫자만 바뀌고 자리와 폭은 그대로, 0이면 흐린 채 남는다. 0건인 묶음은 제목째 없다 */
const seek = () => { const w = pq.value.trim(); pX.style.visibility = w ? 'visible' : 'hidden'; r0.style.visibility = w || f.v < .01 ? 'hidden' : 'visible'; r1.style.visibility = w && f.v >= .01 ? 'visible' : 'hidden'; if (!w) { kind = ''; was = null; return 0; }
 const cnt = k => data.filter(d => d.on && (!k || d.g.dataset.k === k)).length; if (was === w + '/' + kind) return cnt(kind); data.forEach(d => { d.on = d.t.some(x => x[1].includes(w)); if (d.on) d.t.forEach(([x, s]) => { x.innerHTML = esc(s).split(esc(w)).join(`<mark style="background:var(--p1);color:var(--on)">${esc(w)}</mark>`); }); }); if (kind && !cnt(kind)) kind = ''; was = w + '/' + kind;
 chips.forEach(b => { const n = cnt(b.dataset.f), on = b.dataset.f === kind; b.lastElementChild.textContent = n > 99 ? '99+' : n; b.disabled = !n; b.setAttribute('aria-pressed', String(on)); Object.assign(b.style, { opacity: n ? 1 : .38, background: on ? 'var(--on)' : 'var(--fill)', color: on ? 'var(--inv)' : 'var(--on)' }); });
 data.forEach(d => { d.e.style.display = d.on ? 'flex' : 'none'; }); K.$$('.gp', r1).forEach(g => { g.style.display = cnt(g.dataset.k) && (!kind || kind === g.dataset.k) ? 'flex' : 'none'; }); const n = cnt(''); cs.style.display = n ? 'flex' : 'none'; no.style.display = n ? 'none' : ''; return cnt(kind); };
chips.forEach(b => K.on(b, 'click', () => { kind = b.dataset.f; r1.scrollTop = 0; const n = seek(); K.say(kind ? `${kind} ${n}곳만 · 칩의 자리와 폭은 그대로` : `전체 ${n}곳`); }));
const find = n => { if (ft === n) return; ft = n; if (n) { r0.scrollTop = r1.scrollTop = 0; K.buzz(); K.ring(pl, { p: .9, c: ['sk', 'vi', 'pk'], pad: [0, 0], r: 28, out: 10, y: K.box(pl).b }); K.say('입력란이 그대로 위로 · 빛은 테두리를 한 바퀴 돌고 꺼짐', '입력란이 위로 · 빛은 꺼짐'); } else { pq.value = ''; pq.blur(); K.say('입력란이 제자리로 · 빛이 다시 고임'); } pi.setAttribute('aria-label', n ? '검색 닫기' : '검색'); sc.toggleAttribute('inert', !!n); fd.toggleAttribute('inert', !n); };
const paintF = v => { const c = K.calm, x = K.sm, e = c ? (v > .5 ? 1 : 0) : v; K.set(pl, { x: P0.x + (P1.x - P0.x) * e, y: P0.y - sc.scrollTop * (1 - e) + (P1.y - P0.y) * e, o: c ? Math.abs(v * 2 - 1) : 1 }); pl.style.width = P0.w + (P1.w - P0.w) * e + 'px';
 rest.forEach((k, i) => K.set(k, { o: 1 - x(0, .45, v), y: c ? 0 : -(i ? 14 : 30) * v })); K.set(ab, { o: 1 - x(0, .4, v) }); K.set(fd, { o: x(.55, 1, v), y: c ? 0 : 20 * (1 - v) }); fd.style.visibility = v > .01 ? 'visible' : 'hidden'; K.set(pi.children[0], { o: 1 - x(.1, .5, v), r: c ? 0 : -70 * v }); K.set(pi.children[1], { o: x(.4, .8, v), r: c ? 0 : 70 * (1 - v) }); seek(); };
K.on(pq, 'focus', () => find(1)); K.on(pl, 'click', e => { if (!ft && e.target.closest('.pi, .pq')) { find(1); e.isTrusted && pq.focus({ preventScroll: true }); } else if (ft && e.target.closest('.pi')) find(0); }); K.on(pq, 'input', () => { const n = seek(); K.say(pq.value.trim() ? (n ? `「${pq.value.trim()}」 ${n}곳` : '결과 없음') : '최근 검색 · 최근 페이지'); }); K.on(pX, 'click', () => { pq.value = ''; seek(); }); K.on(pq, 'keydown', e => { if (e.key === 'Escape') find(0); });
K.$$('.it', r0).slice(0, 3).forEach(e => K.on(e, 'click', () => { pq.value = e.textContent.trim(); seek(); })); K.$$('.mb', A).forEach(e => K.on(e, 'click', () => K.say(e.textContent.trim() + (e.textContent.includes('프로젝트') ? ' · 이름만 정하면 바로 쓰기' : e.textContent.includes('페이지') ? ' · 프로젝트와 종류 고르기' : e.textContent.includes('메모') ? ' · 바로 첫 줄 쓰기' : ' · 파일 고르기'))));
const leaf = (r, t) => K.$$('span,h1', r).find(e => !e.children.length && e.textContent === t), row = K.$$('.tl', A).find(e => leaf(e, '유리등 항로')), ta = leaf(row, '유리등 항로'), tb = K.$('h1', B), ab = K.$('.bar', A), bb = K.$('.bar', B), goal = open ? null : K.box([...bb.querySelectorAll('button,a')].find(e => e.getAttribute('aria-label') === '검색'));
const bd = K.$('.bd', B), kids = [...bd.children].slice(1).flatMap(e => e.tagName === 'DIV' && !e.classList.contains('res') ? [...e.querySelectorAll('.h2,.it')] : [e]), para = K.$('p', bd), cardA = open && K.$('.res', A), cardB = open && K.$('.res', B), word = open ? [...cardB.children] : [];   // 펼친 화면: 이어 쓰기 칸은 두 화면에 모두 있으므로 이어서 옮긴다
const al = e => e.getAttribute('aria-label'), icB = [...bb.children].filter(e => al(e) !== '더 보기' && al(e) !== '사이드바 열기' && e.children.length + e.textContent.length);
const navA = open ? [...K.$('nav', A).children].filter(e => e.textContent) : [], navB = open ? [...K.$('nav', B).children].filter(e => e.textContent) : [], same = e => ['검색', '메모', '설정'].includes(e.textContent.trim());
let to = 0, q = { v: 0, d: 0 }, L = { v: 0, d: 0 }, tm = 12, tap = 0, tx = .5, held = false, m0 = null, shown = 0;
const spr1 = (o, T, k, dt) => { for (let i = 0; i < 4; i++) { const h = dt / 4; o.d += ((T - o.v) * k - 2 * Math.sqrt(k) * o.d) * h; o.v += o.d * h; } if (Math.abs(T - o.v) < .0015 && Math.abs(o.d) < .02) { o.v = T; o.d = 0; } };
const measure = () => { K.set(tb, { x: 0, y: 0, s: 1 }); open && K.set(cardB, { y: 0 }); const a = K.box(ta), b = K.box(tb), c = open && K.box(cardA), d = open && K.box(cardB); m0 = { x: a.x - b.x, y: a.cy - b.cy, s: 15 / 28, cy: open ? c.y - d.y : 0, card: open && c.b > 72 }; Object.assign(tb.style, { transformOrigin: '0 50%', position: 'relative', zIndex: 3 }); };
const paintQ = v => { if (v === shown) return; const on = v > .001; if (on && !m0) measure(); if (!on) m0 = null; shown = v; const c = K.calm, sm = K.sm, r = 1 - sm(0, .72, v);   // r = 제목이 아직 갈 거리. 제목이 먼저 닿고 나머지가 뒤따른다
  B.style.visibility = on ? '' : 'hidden'; ta.style.visibility = on && !c ? 'hidden' : ''; if (!on) { [...rest, ab, pl, ...navA].forEach(e => { K.set(e, { o: 1, s: 1 }); }); pq.style.opacity = 1; pi.style.transform = ''; pl.style.height = '56px'; pl.style.boxShadow = 'inset 0 0 0 1px var(--edge)'; if (open) cardA.style.visibility = ''; return; }
 rest.forEach(e => K.set(e, { o: 1 - sm(0, .4, v) })); K.set(ab, { o: 0 }); icB.forEach(e => K.set(e, { o: al(e) === '검색' && !c ? (v > .93 ? 1 : 0) : sm(.6, 1, v) }));
 if (open || c) K.set(pl, { o: 1 - sm(0, .4, v) }); else { const p = sm(0, .8, v), w = P0.w + (48 - P0.w) * p; pl.style.width = w + 'px'; pl.style.height = 56 - 8 * p + 'px'; pl.style.boxShadow = `inset 0 0 0 1px color-mix(in srgb, var(--edge) ${Math.round(100 * (1 - sm(.35, .8, v)))}%, transparent)`; K.set(pl, { x: P0.x + (goal.x - hb.x - P0.x) * p, y: P0.y - sc.scrollTop + (goal.y - hb.y - P0.y + sc.scrollTop) * p, o: v > .93 ? 0 : 1 }); pq.style.opacity = 1 - sm(0, .2, v); pi.style.transform = `translate(${-4 * p}px, ${-4 * p}px)`; }   /* 입력란은 줄어들며 프로젝트 홈의 돋보기가 된다 */
 K.set(tb, c ? { o: v } : { x: m0.x * r, y: m0.y * r, s: 1 - (1 - m0.s) * r }); const cd = m0.card && !c; if (open) cardA.style.visibility = cd ? 'hidden' : ''; if (cd) { K.set(cardB, { y: m0.cy * r, o: 1 }); word.forEach(e => K.set(e, { o: 1 - .92 * sm(.02, .2, v) * (1 - sm(.55, .85, v)) })); }   // 제목이 지나가는 동안 칸 안의 글은 비켜 준다
 [para, ...kids].forEach((e, i) => { if (e === cardB && cd) return; const near = i < (open ? 1 : 2), p = near ? sm(.62, .9, v) : sm(.3 + Math.min(.12, i * .012), .74 + Math.min(.12, i * .012), v); K.set(e, { o: p, y: c ? 0 : (1 - p) * 24 }); });
 navA.forEach(e => K.set(e, { o: same(e) ? 0 : 1 - sm(0, .4, v) })); navB.forEach((e, i) => { if (!same(e)) { const p = sm(.3 + i * .02, .8 + i * .02, v); K.set(e, { o: p, y: c ? 0 : (1 - p) * 12 }); } }); };
const go = (n, v = 0) => { to = n; q.d = v; A.toggleAttribute('inert', !!n); B.toggleAttribute('inert', !n); };
K.on(row, 'click', e => { const b = K.box(row); tx = (b.x + b.w * .4 - hb.x) / hb.w; tap = 1; K.buzz(); go(1); K.say('빛이 아래에서 양옆을 타고 올라 위에서 만남', '화면이 겹쳐 바뀌고 빛은 제자리에서 꺼짐'); });
K.$$('.tl, .fd .it', A).slice(0).forEach(e => e !== row && !(r0.contains(e) && K.$$('.it', r0).indexOf(e) < 3) && K.on(e, 'click', () => K.say('이 시안에서는 유리등 항로만 열림')));
K.drag(root, { axis: 'x', slop: 6, when: () => to === 1, start: g => { if (g.x0 > 32) { g.no = true; return; } held = true; K.say('뒤로 끄는 만큼 빛이 거꾸로 내려옴', '뒤로 끄는 중'); }, move: g => { if (g.no) return; L.v = Math.max(0, Math.min(1, 1 - Math.max(0, g.dx) / (W * .9))); q.v = 1 - .2 * (1 - L.v); q.d = L.d = 0; /* 끄는 동안 지금 화면은 읽을 수 있게 남고, 빛만 손가락을 따른다 */ },
 end: g => { if (g.no) return; held = false; const p = (g.dx + K.toss(g.vx)) / W; if (p > .35) { K.buzz(); go(0, -g.vx / W); K.say('빛이 다시 아래에 모임', '홈으로 돌아옴'); } else { go(1, -g.vx / W); K.say('놓으면 제자리로'); } }, cancel: g => { if (!g.no) { held = false; go(1); } } });
K.every(dt => { if (!K.calm) tm += dt; tap *= Math.exp(-dt * 3.2); flow.step(dt); if (!held) { if (K.calm) { const s1 = o => { o.v += Math.sign(to - o.v) * Math.min(Math.abs(to - o.v), dt / .16); }; s1(q); s1(L); } else { spr1(q, to, to ? 190 : 230, dt); spr1(L, to, 26, dt); } } const f0 = f.v; if (K.calm) f.v += Math.sign(ft - f.v) * Math.min(Math.abs(ft - f.v), dt / .16); else spr1(f, ft, ft ? 210 : 260, dt); if (f.v !== f0 || f.v > 0 && f.v < 1) paintF(f.v); if (!ft && f.v === 0) paintQ(q.v);
 K.wipe(); const l = Math.max(0, Math.min(1, L.v)), g = Math.min(1, flow.down + flow.up), hid = K.sm(0, .6, f.v);
 if (l < .999) K.enter(K.calm ? 0 : l, { seen: l, lv: .12 * g, k: 1 - .85 * hid, bx: tx, bw: .2, ba: .9 * tap, a: (K.calm ? 1 - l : 1) * (1 - hid) });
 if (l < .02 && f.v < .02) K.aurora(flow, .9); K.shine(tm); });
"""
ENTER_DEMO = r"""
const row = K.$$('[data-pg=a] .tl').find(e => e.textContent.includes('유리등 항로')), H = stage.offsetHeight, W = stage.offsetWidth;
D.say('쉴 때는 맨 아래에서만 일렁임'); await D.wait(900); await D.tap(row); await D.wait(1300); D.mark('들어감');
D.say('왼쪽 끝에서 밀어 뒤로'); await D.go([8, H * .55], 350); await D.down(); await D.move([W * .5, H * .56], 900); await D.wait(250); D.mark('끄는 중'); await D.move([W * .72, H * .56], 180); await D.up(); await D.wait(1300);
"""
FIND_DEMO = r"""
const q = K.$('.pq'), type = async w => { for (const c of w) { q.value += c; q.dispatchEvent(new Event('input')); await D.wait(150); } };
await D.wait(700); await D.tap(q); await D.wait(1000); D.mark('열림'); await D.hide(); await type('등불'); await D.wait(900); D.mark('결과'); await D.tap('.cs [data-f="원고"]'); await D.wait(800); D.mark('원고만'); await D.tap('.px'); await D.wait(500); await D.tap('.pi'); await D.wait(1200);
"""
# ── 나 스크롤 오로라 ─────────────────────────────────────
TALK = [("하늬", "그럼 누구 거지?"), ("", "등불이 한 번 깜빡인다."), ("무진", "이 배에 우리 말고 누가 또 있지?"), ("하늬", "등을 꺼 볼게요."), ("무진", "안 돼. 끄면 돌아올 길이 없어."), ("하늬", "안개가 문틈으로 들어오고 있어요."), ("", "무진, 외투를 벗어 문틈을 막는다."), ("무진", "소리가 나도 이름은 부르지 마."), ("하늬", "선배도 들었어요?"), ("무진", "들었지. 삼 년 전에도 같은 목소리였어."), ("", "갑판에서 종이 세 번 울린다."), ("하늬", "대소등은 내일 밤이잖아요."), ("무진", "종은 사람이 치는 게 아니야. 안개가 짙어지면 저절로 울려."), ("하늬", "그러면 지금 나가야 해요."), ("무진", "등을 들어. 내가 앞에 설게."), ("", "복도 끝에서 푸른 빛이 번진다."), ("하늬", "저 빛, 유리등이 아니에요."), ("무진", "알아. 그래도 눈을 떼지 마."), ("하늬", "발자국이 다시 생겼어요. 이번에는 우리 쪽으로요."), ("무진", "천천히 물러서. 벽에 등을 붙이고."), ("", "빛이 문 앞에서 멈춘다."), ("하늬", "멈췄어요."), ("무진", "문을 열어 달라는 거야."), ("하늬", "열면 어떻게 돼요?"), ("무진", "아무도 돌아와서 말해 준 적이 없어.")]
def talk(): return "".join(f'<div class="bk" style="flex: none">{f()}</div>' for f in s.LINES + [(lambda n=n, t=t: s.say(n, t) if n else s.note(t)) for n, t in TALK])
def inner(x, gap=16): return f'<div class="inn" style="display: flex; flex-direction: column; gap: {gap}px; flex: none">{x}</div>'
def c_roll(): return s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기")) + scroll(inner(talk()), cls="list") + s.composer(24))
def o_roll(): return hm.shelf(s.side("c1") + s.omain(s.bar(s.crumb("원고", "1장"), s.saved() + icon("panel", "사이드 보기") + icon("more", "더 보기")) + scroll(inner(talk()), 48, cls="list") + s.composer(48)))
ROLL = r"""
const sc = K.$('.list'), inn = K.$('.inn'), bk = K.$$('.bk'), flow = K.flow(sc); let tm = 2, fy = stage.offsetHeight * .6; bk.forEach(e => { e.__cy = K.box(e).cy + sc.scrollTop; });
K.on(root, 'pointermove', e => { const r = stage.getBoundingClientRect(); fy = (e.clientY - r.top) / r.height * stage.offsetHeight; });
const word = m => m.down > .35 ? '내리는 중 · 빛이 아래에서 일어남' : m.up > .35 ? '올리는 중 · 빛이 위에서 일어남' : 0; let last = 0;
K.every(dt => { if (!K.calm) tm += dt; const m = flow.step(dt), w = word(m); if (w && w !== last) { last = w; K.say(w); } if (!K.calm) K.lag(bk, m, fy);
 if (m.hit && !K.calm) { inn.style.transformOrigin = m.hit > 0 ? '50% 100%' : '50% 0'; K.to(inn, { sy: 1 }, 'drop', { sy: .9 * Math.abs(m.hit) }); K.buzz(); last = 0; K.say(m.hit > 0 ? '끝에 닿음 · 글이 조금 늘어났다 돌아옴' : '처음에 닿음 · 글이 조금 늘어났다 돌아옴'); }
 K.wipe(); K.aurora(m); K.shine(tm); });
"""
ROLL_DEMO = r"""
const sc = K.$('.list'), W = stage.offsetWidth, H = stage.offsetHeight, x = W * .72;
const flick = async (dy, ms) => { const a = dy > 0 ? H * .7 : H * .3, b = dy > 0 ? H * .3 : H * .7; await D.go([x, a], 260); await D.down(); const y = sc.scrollTop, g = Math.abs(b - a); await Promise.all([D.move([x, b], 200, K.ease.lin), K.tween(200, p => { sc.scrollTop = y + Math.sign(dy) * g * p; }, K.ease.lin)]); await D.up(); const y2 = sc.scrollTop; await K.tween(ms, p => { sc.scrollTop = y2 + (dy - Math.sign(dy) * g) * p; }, K.ease.out); };
await D.wait(500); D.say('천천히 읽을 때는 빛 없음'); await D.scroll(sc, 110, 1500); await D.wait(300);
await flick(900, 900); await D.wait(500); await flick(1500, 700); await D.wait(1100); await flick(-1100, 900); await D.wait(400); await flick(-2600, 500); await D.wait(1200);
"""
BACK = "유리등 항로를 누르기 · 왼쪽 끝에서 밀면 뒤로"
def two(id, title, html, init, demo, css, size="cover", note="", kind="flow", dark=False):
    """같은 화면을 책의 색과 자료의 색으로 나란히."""
    return [lit(("Ref" if p else "") + id, f"{title}{'자료의 색' if p else '책의 색'}{' · 어둡게' if dark else ''}", html, init, demo, css, size, note, kind, p, dark) for p in (0, 1)]
EQ, FQ = (ENTER, ENTER_DEMO), (ENTER, FIND_DEMO); FN = "입력란을 누르고 「등불」 입력"
BOARDS = [("고를 것 하나 · 빛의 색  (▶ 재생 후 시연 · 또는 유리등 항로를 누름)", two("Enter", "메인 홈 → 프로젝트 홈 · ", c_enter, *EQ, LCSS, note=BACK) + two("EnterDark", "메인 홈 → 프로젝트 홈 · ", c_enter, *EQ, LCSS, note=BACK, dark=True) + two("OEnter", "펼친 화면 · ", o_enter, *EQ, OCSS, "open", BACK)),
 ("고를 것 둘 · 빛의 모양 「나」  (위의 줄은 모두 「가 · 흘러 다니는 봉우리」)", two("EnterB", "나 · 자료의 언덕 · ", c_enter, *EQ, LCSS, note=BACK, kind="voice") + two("EnterBDark", "나 · 자료의 언덕 · ", c_enter, *EQ, LCSS, note=BACK, kind="voice", dark=True) + two("OEnterB", "나 · 펼친 화면 · ", o_enter, *EQ, OCSS, "open", BACK, "voice")),
 ("메인 홈 → 검색  (▶ 재생 후 시연 · 또는 입력란을 누름)", two("Find", "메인 홈에서 검색 · ", c_enter, *FQ, LCSS, note=FN) + two("OFind", "펼친 화면 · ", o_enter, *FQ, OCSS, "open", FN)),
 ("스크롤 오로라  (▶ 재생 후 시연 · 또는 직접 스크롤)", two("Scroll", "원고를 스크롤할 때 · ", c_roll, ROLL, ROLL_DEMO, SCSS, note="빠르게 내리고 올리기") + two("OScroll", "펼친 화면 · ", o_roll, ROLL, ROLL_DEMO, SCSS + OCSS.replace(LCSS, ""), "open", "빠르게 내리고 올리기"))]
