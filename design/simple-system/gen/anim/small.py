"""작은 상태들: 저장 · 알림 · 스위치와 체크 · 글꼴 · 웹 연결 · 파일 가져오기 · 첫 항목.
누른 것만 바뀌고 이웃은 그대로 둔다. 글이 바뀌는 자리는 가장 긴 글의 폭으로 겹쳐 두고(stack), 움직임은 값 하나를 스프링으로 굴려 그린다(mix)."""
from anim.kit import *
from anim.script import MORE
import extra as ex_, flow as fl, home as hm, net as nt_
ACT = lambda: icon("more", "더 보기")
DIM = '<div class="dim" style="position: absolute; inset: 0; background: #00000066; visibility: hidden"></div>'
def stack(xs, on=0, just="start", cls="", tag="span"):
    """한자리에 겹쳐 둔 글. 폭과 높이가 가장 큰 것에 맞춰 고정되어 옆의 것이 움직이지 않는다."""
    return f'<{tag} class="stk {cls}" style="display: inline-grid; align-items: center; justify-items: {just}">' + "".join(f'<{tag} style="grid-area: 1 / 1{"" if i == on else "; visibility: hidden"}">{t}</{tag}>' for i, t in enumerate(xs)) + f"</{tag}>"
def wide(labels, cls, dark=True):
    """칸의 폭을 다 쓰는 버튼. 글과 색만 그 자리에서 바뀐다. labels = [(글, 아이콘)]"""
    lab = lambda t, ic=None: f'<span style="display: inline-flex; align-items: center; gap: 8px; {pad(20, ic)}">{I(ic, 20) if ic else ""}<span>{t}</span></span>'
    c = "background: var(--on); color: var(--inv); font-weight: 600" if dark else "background: var(--fill); color: var(--on); font-weight: 500"
    return btn(stack([lab(*x) for x in labels], 0, "center"), f"height: 48px; width: 100%; box-sizing: border-box; border-radius: 24px; font-size: 15px; display: flex; align-items: center; justify-content: center; flex: none; {c}", extra=f' class="mb {cls}"')
def sheet_of(x):
    """시안의 시트를 그대로 떼어 와 닫힌 채로 둔다."""
    return DIM + x[x.index("<section"):].replace("<section ", '<section class="sh" role="dialog" inert ', 1).replace('style="position: absolute; ', 'style="visibility: hidden; position: absolute; ', 1)
CHECK = '<svg class="ck" aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" style="flex: none; display: block" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>'
def choice(lead, a, b, on): return item(lead, a, b, CHECK, h=64).replace('<button type="button"', f'<button type="button" role="radio" aria-checked="{str(on).lower()}"', 1)
CSS_ = """.sh{touch-action:none}.sh::after{content:"";position:absolute;left:0;right:0;top:calc(100% - 1px);height:60px;background:var(--sheet)}
.ft{position:relative;flex:none;box-shadow:0 -1px 0 var(--line)}.ft .cmp{box-shadow:none}.ft>*+*{position:absolute;inset:0;box-sizing:border-box}
.over .it.lifted::before{inset:0;border-radius:16px}
"""
JS = r"""
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = (a, b, p) => { p = cl((p - a) / (b - a)); return p * p * (3 - 2 * p); }, mk = h => { const d = document.createElement('div'); d.innerHTML = h; return d.firstElementChild; };
/* 값 하나를 스프링으로 굴리고 paint가 그 값만 보고 그린다. 도중에 to를 다시 불러도 지금 값 · 속도에서 이어진다. 동작 줄이기에서는 투명도의 시계로 흐른다 */
const mix = (paint, v = 0) => { const e = document.createElement('i'); let n = 0, off = 0; const val = () => K.get(e)[K.calm ? 'o' : 's'], now = () => paint(val()); K.set(e, { s: v, o: v }); paint(v);
 return { get v() { return val(); }, set(a) { K.set(e, { s: a, o: a }); now(); }, to(a, c = 'base', vel) { const me = ++n; off = off || K.every(now); return K.to(e, { s: a, o: a }, c, vel == null ? undefined : { s: vel }).then(() => { if (me === n) { off && off(); off = 0; now(); } }); } }; };
/* 겹쳐 둔 글 가운데 i번째를 보인다. 앞의 것이 위로 옅어진 뒤 새것이 아래에서 나타나 두 글이 겹쳐 읽히지 않는다(되돌아갈 때는 거꾸로). 같은 글의 굵기만 다르면 gap = 0 */
const OUT = [1, 4200], GAP = 80, late = g => K.calm ? g * 1.6 : g;   // 동작 줄이기에서는 옅어짐이 느려 조금 더 기다린다
const swap = (q, i, up = 1, gap = GAP) => { if (q.at === i) return; q.at = i; const d = K.calm ? 0 : 6 * up, me = q.turn = {}, e = q.children[i]; [...q.children].forEach((x, j) => { if (j !== i && !x.style.visibility) K.to(x, { o: 0, y: -d }, gap ? OUT : 'fast').then(() => { if (q.at !== j) x.style.visibility = 'hidden'; }); });
 if (!e.style.visibility) { K.to(e, { o: 1, y: 0 }, 'fast'); return; } const come = () => { if (q.turn !== me) return; K.set(e, { o: 0, y: d }); e.style.visibility = ''; K.to(e, { o: 1, y: 0 }, 'fast'); }; gap ? K.after(late(gap), come) : come(); };
const place = (q, i) => { q.at = i; q.turn = null; [...q.children].forEach((e, j) => { K.set(e, { o: 1, y: 0 }); e.style.visibility = j === i ? '' : 'hidden'; }); };   // 버튼째 숨어 있는 동안에는 바로
/* 버튼의 면과 글의 색. 옅은 면(0)과 짙은 면(1) 사이를 이어 간다 */
const tones = new WeakMap(), blend = (a, b, p) => p < .01 ? `var(${a})` : p > .99 ? `var(${b})` : `color-mix(in srgb, var(${b}) ${Math.round(p * 100)}%, var(${a}))`;
const tone = (b, dark, dim) => { let m = tones.get(b); if (!m) { m = mix(p => { b.style.background = blend('--fill', '--on', p); b.style.color = blend(b.dim ? '--sub' : '--on', '--inv', p); }, /background: var\(--on\)/.test(b.getAttribute('style')) ? 1 : 0); tones.set(b, m); } b.dim = dim; m.to(+!!dark, 'fast'); };
/* 같은 칸을 쓰는 둘을 맞바꿈: 앞의 것이 옅어진 뒤 다음 것이 짙어진다 */
const trade = (a, b) => { a.inert = true; b.inert = false; K.to(a, { o: 0 }, OUT).then(() => { if (a.inert) a.style.visibility = 'hidden'; }); if (b.style.visibility) K.set(b, { o: 0 }); K.after(late(GAP), () => { if (b.inert) return; b.style.visibility = ''; K.to(b, { o: 1 }, 'fast'); }); };
const chips = (els, pick) => els.forEach((e, i) => K.on(e, 'click', () => { els.forEach(b => { const on = b === e; b.setAttribute('aria-pressed', on); tone(b, on); }); pick(i); }));
/* 체크: 새 줄에서는 그어지고 앞의 줄에서는 되감긴다 */
const checks = (els, pick) => { const m = els.map(e => { const p = K.$('.ck path', e), L = p.getTotalLength(); p.style.strokeDasharray = L; return mix(v => { v = cl(v); p.style.strokeDashoffset = K.calm ? 0 : L * (1 - v); p.style.opacity = K.calm ? v : v > .01 ? 1 : 0; }, e.getAttribute('aria-checked') === 'true' ? 1 : 0); });
 els.forEach((e, i) => K.on(e, 'click', () => { els.forEach((b, j) => { b.setAttribute('aria-checked', i === j); m[j].to(+(i === j), i === j ? [1, 320] : 'fast'); }); pick(i); })); };
/* 시트: 손가락을 따라 내려가고, 던지거나 절반 가까이 내리면 닫힌다. 어둡기는 열린 만큼 */
const sheet = (sh, dim, close, also) => { const H = sh.offsetHeight, main = K.$('main'); let held = false, p0 = 0, y0 = 0, o0 = 1;   // 동작 줄이기: 놓은 자리(y0)에서 옅어진다
 const m = mix(p => { const still = K.calm && !held; if (held) { y0 = H * (1 - p); o0 = Math.max(cl(p), .05); } sh.style.visibility = dim.style.visibility = p > .002 ? 'visible' : 'hidden'; const at = still ? { y: y0, o: cl(p / o0) } : { y: H * (1 - p), o: 1 }; K.set(sh, at); K.set(dim, { o: cl(p) }); also && also(p, at); });
 const back = v => { held = false; y0 = 0; o0 = 1; m.to(1, 'slow', v); };
 K.on(dim, 'click', () => close()); K.on(document, 'keydown', e => { if (e.key === 'Escape' && !K.active && !sh.inert) close(); });
 K.drag(sh, { axis: 'y', skip: 'input', when: () => !sh.inert, start: () => { held = true; p0 = m.v; }, move: g => m.set(1 - K.rub(H * (1 - p0) + g.dy, 0, H, 20) / H), cancel: () => back(),
  end: g => { held = false; if (sh.inert) return; const v = -g.vy / H; g.vy > 400 || m.v < .6 && g.vy > -200 ? close(v) : back(v); } });
 return { get on() { return !sh.inert; }, open: () => { sh.inert = false; main.inert = true; back(); }, shut: v => { sh.inert = true; main.inert = false; m.to(0, [1, 380], v); } }; };
"""
TYPE = "const type = async (q, w, ms = 110) => { for (const c of w) { q.value += c; q.dispatchEvent(new Event('input', { bubbles: true })); await D.wait(ms); } };\n"

# ── 저장 ─────────────────────────────────────────────────
def save_html():
    st = stack([sub(t) for t in ("저장됨", "저장 중", "저장 안 됨")], 0, "end", "sv").replace("<span ", '<span role="status" ', 1)
    band = '<div style="position: absolute; left: 0; right: 0; top: 64px; height: 73px; overflow: hidden; pointer-events: none"><div class="bn" inert style="visibility: hidden; pointer-events: auto; padding: 8px 0">' + s.banner("file", "저장 공간 부족 · 쓴 글은 화면에 그대로", "다시 저장", "margin: 0 24px; ") + "</div></div>"
    blk = "".join(f'<div class="bk{" ed" if i == 5 else ""}" style="flex: none; position: relative; z-index: 0">{"<i class=hl></i>" if i == 5 else ""}{f()}</div>' for i, f in enumerate(s.LINES + MORE[:2]))
    two = s.composer(24, True, val="이건… 제 발자국이 아니에요.") + s.composer(24).replace('"line"', '"line2"').replace("<footer ", "<footer inert ", 1).replace('style="', 'style="visibility: hidden; ', 1)
    return s.main(s.cbar("1장 · 첫 번째 등", f'<div style="padding: 0 8px; display: flex">{st}</div>' + ACT()) + scroll(blk, cls="list") + f'<div class="ft">{two}</div>' + band)
SAVE_CSS = CSS_ + ".bn{background:var(--bg);box-shadow:0 1px 0 var(--line)}.hl{position:absolute;inset:-8px -12px;border-radius:20px;background:var(--fill);z-index:-1}\n"
SAVE = JS + r"""
const st = K.$('.sv'), bn = K.$('.bn'), again = K.$('button', bn), sc = K.$('.list'), ed = K.$('.ed'), tx = K.$('.tx', ed), [c0, c1] = K.$$('.cmp'), q0 = K.$('input', c0), q1 = K.$('input', c1), snd = K.$('[aria-label="보내기"]'), key = (r, t) => K.$$('button', r).find(b => (b.getAttribute('aria-label') || b.textContent) === t);
let n = 0, tm, bad = false; const was = q0.value; sc.scrollTop = 1e4;
const band = mix(p => { p = cl(p); bn.style.visibility = p > .002 ? 'visible' : 'hidden'; K.set(bn, K.calm ? { y: 0, o: p } : { y: -73 * (1 - p), o: 1 }); });
/* 띠는 본문 위에 뜬다. 가려진 첫 줄은 위로 더 넘겨 볼 수 있게 본문 안쪽에만 자리를 더하고, 보이는 글은 그 자리에 둔다 */
const room = on => K.flip(K.$$('.bk', sc), () => { const t = sc.scrollTop; sc.style.paddingTop = on ? '88px' : '16px'; sc.scrollTop = t + (on ? 72 : -72); });
const save = () => { if (bad) return; tm && tm(); swap(st, 1); K.say('저장 중 · 글이 바뀌어도 옆 버튼은 제자리'); tm = K.after(700, () => { if (++n % 3 === 2) { bad = true; swap(st, 2); room(true); bn.inert = false; band.to(1); K.buzz(); K.say('띠가 막대 뒤에서 내려옴 · 본문은 밀리지 않음', '띠가 나타남 · 본문은 밀리지 않음'); } else { swap(st, 0); K.say('저장됨'); } }); };
K.on(again, 'click', () => { again.disabled = true; K.to(again, { o: .4 }, 'fast'); swap(st, 1); K.say('다시 저장 중 · 띠는 성공할 때까지 남음'); K.after(900, () => { again.disabled = false; K.set(again, { o: 1 }); bad = false; swap(st, 0); room(false); bn.inert = true; band.to(0, [1, 900]); K.say('저장됨 · 띠가 막대 뒤로 들어감', '저장됨 · 띠가 사라짐'); }); });
const finish = () => { trade(c0, c1); K.to(K.$('.hl', ed), { o: 0 }, 'fast'); };
K.on(q0, 'input', () => { tx.textContent = q0.value || '\u00a0'; save(); }); K.on(key(c0, '편집 완료'), 'click', () => { finish(); save(); }); K.on(key(c0, '취소'), 'click', () => { tx.textContent = was; finish(); save(); });
const arm = () => { const on = !!q1.value.trim(); snd.disabled = !on; tone(snd, on, !on); }; K.on(q1, 'input', () => { arm(); save(); });
K.on(snd, 'click', () => { const b = ed.cloneNode(true); K.$('.hl', b).remove(); K.$('.tx', b).textContent = q1.value; b.className = 'bk'; b.style.transform = ''; q1.value = ''; arm(); K.flip(K.$$('.bk', sc), () => { sc.append(b); sc.scrollTop = 1e4; }, 'shift'); K.set(b, { o: 0, y: 12 }); K.to(b, { o: 1, y: 0 }); save(); });
K.on(q1, 'keydown', e => { if (e.key === 'Enter' && !e.isComposing) snd.click(); });
"""
SAVE_DEMO = TYPE + r"""
await D.wait(400); await D.tap(K.$('.cmp input')); await D.hide(); await type(K.$('.cmp input'), ' 더 커요.'); await D.wait(1300); D.mark('저장됨');
await D.tap('[aria-label="편집 완료"]'); await D.wait(1700); D.mark('저장 실패'); await D.tap('.bn button'); await D.wait(1900);
"""

# ── 스위치 · 별 · 자물쇠 · 칩 · 체크 ─────────────────────
def switch_html():
    lay = "position: absolute; left: 0; top: 0; "; full = "position: absolute; inset: 0; "
    sw = (f'<span class="sk" aria-hidden="true" style="width: 68px; height: 48px; margin: 0 -12px; display: flex; align-items: center; justify-content: center; flex: none"><span style="position: relative; width: 44px; height: 26px; flex: none"><i style="{full}box-sizing: border-box; border-radius: 13px; background: var(--bg); border: 2px solid var(--edge)"></i><i class="t1" style="{full}border-radius: 13px; background: var(--on)"></i>'
          f'<i class="kn" style="position: absolute; left: 5px; top: 5px; width: 16px; height: 16px"><i style="{full}border-radius: 8px; background: var(--edge)"></i><i class="k1" style="{full}border-radius: 8px; background: var(--inv)"></i></i></span></span>')
    pic = lambda x: f'<span style="position: relative; width: 20px; height: 20px; flex: none; display: block">{x}</span>'
    star = pic(I("star", 20, "sub") + f'<i class="gs" style="{lay}display: block">{I("staron", 20, "gold")}</i>')
    lock = pic(I("lock", 20, "sub").replace('<path d="M8.500', '<path class="shk" d="M8.500'))   # 고리의 끝 4만큼을 감추면 열린 자물쇠와 같은 그림
    r = lambda k, lead, t, d, on: item(lead, t, d, sw, h=56).replace('<button type="button"', f'<button type="button" role="switch" aria-checked="{on}" data-k="{k}"', 1)
    dots = lambda *c: row("".join(f'<span style="width: 20px; height: 20px; border-radius: 50%; background: {q}; box-shadow: inset 0 0 0 1px var(--edge)"></span>' for q in c), 4)
    ch = '<div class="chs" style="display: flex; gap: 8px">' + "".join(chip_(t, i == 0) for i, t in enumerate(("기기 설정", "밝게", "어둡게"))) + "</div>"
    th = "".join(choice(dots(*c), a, b, i == 0) for i, (c, a, b) in enumerate(((("#202020", "#4B3AA6", "#76685A"), "탐정", "기본"), (("#202020", "#646464", "#BBBBBB"), "먹", "흑백만"), (("#031C35", "#3A4A8C", "#BBBBBB"), "시빌라이트 네이비", ""))))
    return s.main(s.cbar("설정") + s.body(s.group(r("star", star, "즐겨찾기", "", "false") + r("hue", I("user", 20, "sub"), "인물 색", "원고와 관계도에 옅은 색으로 표시", "true") + r("lock", lock, "숨기기", "기기 잠금으로 열기", "false")) + col(h2("밝기") + ch, 8) + box(h2("테마") + th, "display: flex; flex-direction: column", extra=' role="radiogroup" aria-label="테마" class="rg"'), 24, 20))
def chip_(t, on): return s.chip(t, on, "flex: 1 1 0; text-align: center")
SWITCH = JS + r"""
const WORD = { star: ['별이 비워짐', '별이 채워짐'], hue: ['인물 색 꺼짐', '인물 색 켜짐'], lock: ['고리가 열림', '고리가 닫힘'] };
K.$$('[role=switch]').forEach(el => { const kn = K.$('.kn', el), t1 = K.$('.t1', el), k1 = K.$('.k1', el), gs = K.$('.gs', el), shk = K.$('.shk', el), L = shk && shk.getTotalLength(); let on = el.getAttribute('aria-checked') === 'true', held = false, p0 = 0, side = on; if (shk) shk.style.strokeDasharray = `${L} ${L}`;
 /* 손잡이 · 색 · 별 · 고리가 값 하나를 함께 본다. 그래서 끄는 만큼 별이 차고 고리가 닫힌다 */
 const m = mix(p => { p = cl(p); const q = K.calm && !held ? +(p > .5) : p; K.set(kn, { x: 18 * q }); t1.style.opacity = k1.style.opacity = p; if (gs) K.set(gs, { s: K.calm ? 1 : .3 + .7 * p, o: sm(.02, .5, p) }); if (shk) shk.style.strokeDashoffset = 4 * (1 - q); }, +on);
 const set = (v, vel) => { on = side = v; el.setAttribute('aria-checked', v); m.to(+v, 'base', vel); K.buzz(); K.say(WORD[el.dataset.k][+v]); }, grow = s => K.to(kn, { s }, 'fast');
 K.on(el, 'click', () => set(!on)); K.on(el, 'pointerdown', () => grow(1.15)); K.on(document, 'pointerup', () => grow(1)); K.on(document, 'pointercancel', () => grow(1));
 K.drag(el, { from: '.sk', axis: 'x', slop: 3, start: () => { held = true; p0 = m.v; K.say('손잡이를 끄는 만큼 함께 바뀜'); }, move: g => { m.set(cl(p0 + g.dx / 18)); if (m.v > .5 !== side) { side = !side; K.buzz(); } },
  end: g => { held = false; set(Math.abs(g.vx) > 200 ? g.vx > 0 : m.v > .5, cl(g.vx / 18, -10, 10)); }, cancel: () => { held = false; m.to(+on); side = on; K.say('취소 · 처음 자리로'); } }); });
chips(K.$$('.chs button'), () => K.say('칩은 색으로만 바뀜 · 폭과 자리는 그대로')); checks(K.$$('[role=radio]'), () => K.say('앞의 체크는 되감기고 새 체크가 그어짐', '체크가 옮겨 감'));
"""
SWITCH_DEMO = r"""
const w = K.$$('[role=switch]'), k = i => K.$('.sk', w[i]), at = (i, x) => { const b = K.box(k(i)); return [b.cx + x, b.cy]; };
await D.wait(400); await D.tap(w[0]); await D.wait(700); D.mark('별'); D.say('손잡이는 끌어도 됨'); await D.go(at(2, -9)); await D.down(); await D.move(at(2, 3), 500); await D.wait(200); await D.move(at(2, -4), 350); await D.move(at(2, 10), 350); await D.up(); await D.wait(700); D.mark('자물쇠');
await D.tap(K.$$('.chs button')[1]); await D.wait(500); await D.tap(K.$$('[role=radio]')[1]); await D.wait(700); await D.tap(K.$$('[role=radio]')[2]); await D.wait(120); D.mark('체크'); await D.wait(500); await D.tap(w[1]); await D.wait(500);
"""

# ── 글자 크기 · 글꼴 ─────────────────────────────────────
def font_html():
    slot = lambda h, inner, st="": f'<div style="position: relative; height: {h}px; display: flex; {st}">{inner}</div>'
    p = lambda c, t, st: f'<p class="vw {c}" style="margin: 0; font-size: 17px; line-height: 1.65; white-space: nowrap; {st}">{t}</p>'
    # 보기의 칸은 「크게」에 맞춘 높이로 고정. 안쪽 여백도 글자 크기에 비례해(em) 말풍선이 글과 함께 자란다
    pv = col(slot(36, p("", "선실 복도.", "font-weight: 600; transform-origin: 0 50%"), "align-items: center") + f'<div class="say w1" style="display: flex; align-items: flex-start; gap: 12px">{face("하늬", 36)}' + col('<span class="nm" style="font-size: 13px; line-height: 18px; font-weight: 600">하늬</span>' + slot(52, p("tx", "이건… 제 발자국이 아니에요.", "transform-origin: 0 0")), 4, "flex: 1 1 0; min-width: 0") + "</div>", 12, "background: var(--fill); border-radius: 24px; padding: 20px")
    z = '<div class="chs" style="display: flex; gap: 8px">' + "".join(chip_(t, t == "보통") for t in ("작게", "보통", "크게")) + "</div>"
    f = "".join(choice("", a, b, i == 0) for i, (a, b) in enumerate((("기본", "프리텐다드"), ("세리프", "본문만 본명조"), ("고딕", "나눔고딕"))))
    return s.main(s.cbar("글꼴") + s.body(pv + col(h2("글자 크기") + z, 8) + box(h2("글꼴") + f, "display: flex; flex-direction: column", extra=' role="radiogroup" aria-label="글꼴" class="rg"'), 24, 20))
FONT_CSS = CSS_ + ".say .vw.tx{padding:.47em .94em!important;margin:0!important}.vw{box-sizing:border-box}\n"
FONT_ = JS + r"""
const vw = K.$$('.vw'), SZ = [15, 17, 20], FF = ['', "'Noto Serif KR',AppleMyungjo,serif", "'Nanum Gothic',NanumGothic,sans-serif"]; let z = 1, f = 0;
["400 17px 'Noto Serif KR'", "600 17px 'Noto Serif KR'", "400 17px 'Nanum Gothic'", "700 17px 'Nanum Gothic'"].forEach(q => document.fonts.load(q, vw.map(e => e.textContent).join('')));   /* 누르는 순간 바로 바뀌도록 미리 받아 둠 */
/* 크기는 같은 글이 이어서 자란다. 글꼴은 글자만 옅어졌다가 새 글꼴로 짙어지고, 그동안 말풍선의 폭이 이어서 바뀐다 */
const ink = (e, to, ms) => { const a = e.ink ?? 1, id = e.inking = {}; return K.tween(ms, p => { if (e.inking !== id) return; e.ink = a + (to - a) * p; e.style.color = e.ink > .99 ? '' : `color-mix(in srgb, var(--on) ${Math.round(e.ink * 100)}%, transparent)`; }, K.ease.lin); };
const type = e => { const id = e.job = {}; ink(e, 0, 80).then(() => { if (e.job !== id) return; const a = e.offsetWidth; e.style.fontFamily = FF[f]; e.style.width = ''; const b = e.offsetWidth, w = e.wide = {}; ink(e, 1, 160); K.tween(120, p => { if (e.wide === w) e.style.width = p < 1 ? a + (b - a) * p + 'px' : ''; }); }); };
const turn = (nz, nf) => { const face = nf !== f, k = SZ[z] / SZ[nz]; if (nz === z && !face) return; z = nz; f = nf; vw.forEach(e => { if (k !== 1) { e.wide = null; e.style.width = ''; e.style.fontSize = SZ[z] + 'px'; K.set(e, { s: K.get(e).s * k }); K.to(e, { s: 1 }, [1, 600]); } if (face) type(e); }); };
chips(K.$$('.chs button'), i => { turn(i, f); K.say('보기 글만 그 자리에서 바뀜 · 아래 줄은 제자리', '보기 글만 바뀜 · 아래 줄은 제자리'); }); checks(K.$$('[role=radio]'), i => { turn(z, i); K.say('보기 글이 그 자리에서 새 글꼴로 바뀜'); });
"""
FONT_DEMO = r"""
const c = K.$$('.chs button'), r = K.$$('[role=radio]');
await D.wait(500); await D.tap(c[2]); await D.wait(900); D.mark('크게'); await D.tap(r[1]); await D.wait(1000); D.mark('세리프'); await D.tap(c[0]); await D.wait(900); await D.tap(r[2]); await D.wait(900); await D.tap(c[1]); await D.wait(300); await D.tap(r[0]); await D.wait(800);
"""

# ── 알림 ─────────────────────────────────────────────────
def notice_html():
    kind = lambda i: "장면" if i == 0 else "지침" if i in (4, 8) else "대사"
    blk = "".join(f'<div class="bk" data-k="{kind(i)}" style="flex: none">{f()}</div>' for i, f in enumerate(s.LINES + MORE))
    read = f'<footer class="ro" style="height: 116px; box-sizing: border-box; padding: 0 24px; display: flex; align-items: center">{s.banner("web", "웹에서 편집 중 · 여기서는 읽기 전용", "연결 끊기", "margin: 0; flex: 1 1 0; ")}</footer>'
    m = "".join(btn(I(i, 20, c) + f"<span>{t}</span>", f"display: flex; align-items: center; gap: 12px; min-height: 48px; padding: 0 16px; width: 100%; box-sizing: border-box; font-size: 15px; {'color: var(--danger)' if c == 'danger' else ''}", extra=' role="menuitem"') for i, t, c in (("pen", "편집", "sub"), ("text", "지침으로 전환", "sub"), ("plus", "아래에 추가", "sub"), ("swap", "옮기기", "sub"), ("trash", "삭제", "danger")))
    menu = f'<div class="hm" role="menu" inert style="visibility: hidden; position: absolute; left: 68px; top: 72px; width: 232px; background: var(--menu); border-radius: 24px; padding: 8px 0; box-shadow: 0 4px 24px #0000002e">{m}</div>'
    return s.main(s.cbar("1장 · 첫 번째 등", s.saved() + ACT()) + scroll(blk, cls="list") + f'<div class="ft">{read}{s.composer(24).replace("<footer ", "<footer inert ", 1).replace(chr(34) + "flex: none; padding: 4px", chr(34) + "visibility: hidden; flex: none; padding: 4px", 1)}</div>') + menu
NOTICE_CSS = CSS_ + ".tst{touch-action:pan-y;cursor:grab}.hm{transform-origin:24px var(--oy,0)}\n"
NOTICE = JS + "const TOAST = " + json.dumps(s.toast("", " ", "position: absolute; left: 24px; right: 24px; bottom: 128px; ").replace("<div ", '<div class="tst" role="status" ', 1), ensure_ascii=False) + r""";
const sc = K.$('.list'), ro = K.$('.ro'), cmp = K.$('.cmp'), hm = K.$('.hm'), rows = K.$$('button', hm), bks = () => K.$$('.bk', sc), still = p => K.calm ? { o: p.o } : p, SOON = [1, 4200]; let cur = null, live = false, own = null, dn = null; K.set(hm, { o: 0 });
/* ── 알림: 자리는 하나. 새것이 오면 앞의 것은 위로 비켜나며 사라지고 새것이 그 자리에 앉는다 ── */
const gone = (t, p, c, v) => { t.inert = true; if (cur && cur.el === t) { cur.tm(); cur = null; } K.to(t, still(p), c, v).then(() => t.remove()); };
const rest = c => { c.tm && c.tm(); c.tm = K.after(6000, () => { gone(c.el, { o: 0, y: 8 }, 'fast'); K.say('6초 뒤 스스로 사라짐'); }); };
const show = (t, act, f) => { const had = cur; if (cur) { const old = cur.el; gone(old, { y: -40, s: .96, o: 0 }, 'base'); K.to(old, { o: 0 }, OUT); } const el = mk(TOAST), b = K.$('button', el); K.$('span', el).textContent = t; b.textContent = act; root.append(el); K.set(el, still({ y: 24, o: 0 })); const up = () => { if (!cur || cur.el !== el) return; K.to(el, { y: 0 }); K.to(el, { o: 1 }, SOON); }; K.on(b, 'click', () => { gone(el, { o: 0, y: 8 }, 'fast'); f(); }); cur = { el }; rest(cur); had ? K.after(late(GAP), up) : up(); };   // 앞 알림이 있으면 옅어진 뒤에 떠오른다
const home = (el, v) => { K.to(el, { x: 0 }, 'drop', v); K.to(el, { o: 1 }); cur && cur.el === el && rest(cur); }; let x0 = 0;
K.drag(root, { from: '.tst', axis: 'x', when: el => !el.inert, start: g => { x0 = K.get(g.el).x; cur.tm(); K.say('옆으로 미는 만큼 따라오며 옅어짐'); }, move: g => { const x = x0 + g.dx; if (!g.el.inert) K.set(g.el, { x, o: 1 - .8 * cl(Math.abs(x) / 420) }); }, cancel: g => g.el.inert || home(g.el),
 end: g => { if (g.el.inert) return; const x = K.get(g.el).x, d = Math.sign(x); if (d * g.vx > 400 || d * g.vx > -100 && Math.abs(x) > 160) { K.buzz(); gone(g.el, { x: d * 480, o: 0 }, 'slow', { x: g.vx }); K.say('밀던 속도 그대로 치워짐', '알림이 사라짐'); } else { home(g.el, { x: g.vx }); K.say('조금만 밀면 제자리로'); } } });
/* ── 알림을 부르는 두 동작: 웹 연결 끊기와 블록 삭제 ── */
const link = on => { live = !on; on ? trade(cmp, ro) : trade(ro, cmp); };
K.on(K.$('button', ro), 'click', () => { link(false); K.buzz(); show('웹 연결 끊김 · 받은 글까지 저장됨', '다시 연결', () => { link(true); K.say('다시 연결됨 · 읽기 전용'); }); K.say('알림이 입력 막대 위로 올라옴', '입력 막대 위에 알림이 나타남'); });
const del = b => { K.to(b, { o: 0 }, 'fast'); K.after(90, () => { const next = b.nextElementSibling; K.flip(bks().filter(e => e !== b), () => b.remove(), 'shift'); const full = !!cur; show(b.dataset.k + ' 삭제됨', '되돌리기', () => { K.flip(bks(), () => { next && next.isConnected ? next.before(b) : sc.append(b); }, 'shift'); K.set(b, { x: 0, y: 0, o: 0 }); K.after(110, () => K.to(b, { o: 1 }, 'fast')); K.say('있던 자리로 돌아옴'); }); K.say(full ? '앞의 알림이 위로 비켜나며 자리를 넘김' : '알림이 입력 막대 위로 올라옴', '알림이 그 자리에서 바뀜'); }); };
const shut = () => { if (!own) return; delete own.dataset.anchor; own = null; hm.inert = true; K.to(hm, { o: 0 }, SOON).then(() => { if (!own) hm.style.visibility = 'hidden'; }); };
const open = b => { const r = K.box(b), up = r.b + 272 > 620; own = b; b.dataset.anchor = ''; rows[1].lastChild.textContent = b.dataset.k === '지침' ? '대사로 전환' : '지침으로 전환'; hm.style.top = (up ? r.y - 264 : r.b + 8) + 'px'; hm.style.setProperty('--oy', up ? '256px' : '0px'); hm.style.visibility = ''; hm.inert = false; K.set(hm, still({ s: .92, o: 0 })); K.to(hm, still({ s: 1, o: 1 }), 'fast'); K.to(hm, { o: 1 }, SOON); K.buzz(); };
const off = () => { dn && dn.tm(); dn = null; };
K.on(root, 'pointerdown', e => { if (hm.contains(e.target)) return; shut(); const b = e.target.closest('.bk'); if (live && b && !e.button) dn = { x: e.clientX, y: e.clientY, tm: K.after(400 / K.slow, () => open(b)) }; }, true); K.on(document, 'pointermove', e => { if (dn && Math.hypot(e.clientX - dn.x, e.clientY - dn.y) > 8) off(); }); K.on(document, 'pointerup', off); K.on(document, 'pointercancel', off); K.on(sc, 'scroll', shut); K.on(document, 'keydown', e => { if (e.key === 'Escape') shut(); });
rows.forEach(r => K.on(r, 'click', () => { const b = own, t = r.textContent; if (!b) return; shut(); t === '삭제' ? del(b) : K.say(`「${t}」 · 이 시안에서는 삭제만`); }));
"""
NOTICE_DEMO = r"""
const cut = async i => { await D.hold(K.$$('.bk')[i]); await D.wait(150); await D.up(); await D.wait(200); await D.tap(K.$$('.hm button')[4]); };
await D.wait(400); await D.tap('.ro button'); await D.wait(900); D.mark('나타남'); await D.go('.tst > span'); await D.down(); await D.by(70, 4, 450); await D.wait(200); await D.up(); await D.wait(600);
D.say('대사를 꾹 눌러 삭제'); await cut(1); await D.wait(1000); D.mark('넘김'); await D.tap('.tst:not([inert]) button'); await D.wait(800);
await cut(4); await D.wait(800); D.say('옆으로 밀어 치움'); await D.go('.tst:not([inert]) > span', 350); await D.down(); await D.by(130, 6, 170, K.ease.in); await D.up(); await D.wait(800);
"""

# ── 웹 연결 ──────────────────────────────────────────────
def web_html():
    mid = "position: absolute; inset: 0; display: flex; align-items: center; justify-content: center"
    def step(i, t, d):
        num = f'<span class="n0" style="{mid}">{i + 1}</span>' + (f'<span class="bl" style="{mid}; border-radius: 50%; background: var(--on); color: var(--inv); opacity: 0">{i + 1}</span>' if i == 2 else "")
        line = '<i style="position: absolute; left: 15px; top: 52px; width: 2px; height: 24px; background: var(--line)"><i class="ln" style="display: block; height: 100%; background: var(--on); transform-origin: 50% 0"></i></i>' if i < 2 else '<svg class="spn" aria-hidden="true" viewBox="0 0 40 40" width="40" height="40" fill="none" stroke="var(--on)" stroke-width="2" stroke-linecap="round" style="position: absolute; left: -4px; top: 12px; opacity: 0"><path d="M20 1a19 19 0 0 1 19 19"/></svg>'
        ti = lambda w: f'<span style="font-size: 15px; line-height: 22px; font-weight: {w}">{t}</span>'
        return f'<div class="st" style="position: relative; display: flex; align-items: center; gap: 16px; height: 64px">{line}<span style="position: relative; width: 32px; height: 32px; border-radius: 50%; background: var(--fill); font-size: 15px; font-weight: 600; flex: none">{num}<span style="{mid}">{CHECK}</span></span>' + col((stack([ti(500), ti(600)], 0, "start", "tw") if i == 2 else ti(500)) + sub(d, "overflow-wrap: anywhere"), 0, "flex: 1 1 0; min-width: 0") + "</div>"
    head = stack([col(h1(a, 22) + para(b, "color: var(--sub)"), 8) for a, b in (("컴퓨터에서 이어서 쓰기", "글은 이 기기에만 저장 · 서버에 남지 않음"), ("브라우저를 찾는 중", "최대 30초"), ("연결됨", "이 기기에서는 읽기 전용"))], 0, "start", "hd", "div")
    on = nt_.live(True); on = on[on.index('<div style="display: flex; flex-direction: column; gap: 0px; background: var(--fill)'):]; on = on[:on.index(second("읽기 전용으로 보기", st=fl.W100))]; on = on[:on.rindex('<div style="display: flex; flex-direction: column; gap: 8px')]
    # 세 단계와 연결된 뒤의 세 줄은 같은 칸(200)에서 줄과 글의 자리가 같다
    two = f'<div style="position: relative; height: 200px; flex: none"><div class="stp" style="position: absolute; inset: 0; box-sizing: border-box; padding: 4px 0">{"".join(step(i, *q) for i, q in enumerate(nt_.STEP))}</div><div class="grp" inert style="position: absolute; inset: 0; visibility: hidden">{on}</div></div>'
    act = col(wide([("QR 스캔",), ("취소",), ("연결 끊기",)], "b1") + wide([("웹 버전 주소 보내기", "link"), ("읽기 전용으로 보기",)], "b2", False), 8)
    return s.main(s.cbar("웹 연결") + s.body(col(head + two + act, 24), 24, 0)) + sheet_of(nt_.n_confirm())
WEB = JS + r"""
const hd = K.$('.hd'), stp = K.$('.stp'), grp = K.$('.grp'), st = K.$$('.st'), tw = K.$('.tw'), spn = K.$('.spn'), bl = K.$('.bl'), b1 = K.$('.b1'), b2 = K.$('.b2'), l1 = K.$('.stk', b1), l2 = K.$('.stk', b2); let at = 0, tm, back = false, turn = 0;
const ck = st.map(r => { const p = K.$('.ck path', r), L = p.getTotalLength(); p.style.strokeDasharray = L; return [p, L, K.$('.n0', r), K.$('.ln', r)]; });
/* 0 연결 전 → 2 찾는 중 → 3 확인됨. 체크 · 선 · 숫자가 모두 이 값 하나를 보고, 끊으면 온 길로 비워진다 */
const P = mix(p => { const a = back ? 0 : sm(1.6, 2, p) * (1 - sm(2, 2.4, p)); ck.forEach(([c, L, n, ln], i) => { const d = sm(i, i + .45, p), f = sm(i + .35, i + 1, p); c.style.strokeDashoffset = K.calm ? 0 : L * (1 - d); c.style.opacity = K.calm ? d : +(d > .01); n.style.opacity = 1 - sm(0, .5, d); if (ln) K.set(ln, K.calm ? { sy: 1, o: f } : { sy: f, o: 1 }); }); bl.style.opacity = a; K.set(spn, { o: a }); swap(tw, a > .5 ? 1 : 0, 0, 0); });
const G = mix(v => { v = cl(v); stp.style.visibility = v < .5 ? '' : 'hidden'; K.set(stp, { o: 1 - sm(0, .45, v) }); grp.style.visibility = v > .3 ? '' : 'hidden'; K.set(grp, { o: sm(.35, .9, v) }); });
K.every(dt => { if (at === 1 && !K.calm) K.set(spn, { r: turn = (turn + 300 * dt) % 360 }); });
const face = (n, up) => { swap(hd, n, up); swap(l1, n, up); tone(b1, n !== 1); if (n !== 1) b2.style.visibility ? place(l2, n ? 1 : 0) : swap(l2, n ? 1 : 0, up); b2.inert = n === 1; if (n !== 1) b2.style.visibility = ''; K.to(b2, { o: n === 1 ? 0 : 1 }, 'fast').then(() => { if (b2.inert) b2.style.visibility = 'hidden'; }); grp.inert = n !== 2; };
const go = n => { const was = at; tm && tm(); tm = null; at = n; if (n === 2) { P.to(3, [1, 160]); tm = K.after(420, () => { face(2, 1); G.to(1, [1, 260]); K.say('세 단계가 있던 줄에 연결 정보가 나타남'); }); return; }
 back = was === 2; face(n, n ? 1 : -1); G.to(0, [1, 420]); if (n) { P.to(2, [1, 70]); tm = K.after(2300, () => { ask.open(); K.to(spn, { o: 0 }, 'fast'); K.buzz(); K.say('브라우저를 찾으면 확인 시트가 올라옴', '확인 시트가 나타남'); }); K.say('단계의 선이 위에서부터 채워짐', '두 단계가 끝남'); } else { tm = K.after(back ? 160 : 0, () => P.to(0, [1, back ? 70 : 260])); K.say(back ? '끊으면 선이 거꾸로 비워짐' : '취소 · 온 길로 돌아감', back ? '연결 끊김' : '취소 · 처음 상태로'); } };
const no = v => { ask.shut(v); go(0); }, ask = sheet(K.$('.sh'), K.$('.dim'), no), key = t => K.$$('.sh button').find(b => b.textContent === t);
K.on(b1, 'click', () => go(at ? 0 : 1)); K.on(key('연결'), 'click', () => { ask.shut(); go(2); K.say('마지막 단계의 체크가 그어짐', '연결 중'); }); K.on(key('취소'), 'click', () => no()); K.on(b2, 'click', () => K.say(at ? '원고로 돌아가 읽기' : '주소를 다른 앱으로 보내기')); K.$$('.grp button').forEach(b => K.on(b, 'click', () => K.say('숨긴 프로젝트는 기기 잠금을 푼 뒤 열림')));
"""
WEB_DEMO = r"""
const key = t => K.$$('.sh button').find(b => b.textContent === t);
await D.wait(400); await D.tap('.b1'); await D.wait(1300); D.mark('찾는 중'); await D.wait(1700); D.mark('확인'); await D.tap(key('연결')); await D.wait(1700); D.mark('연결됨');
await D.tap('.b1'); await D.wait(1700); D.mark('끊음'); await D.tap('.b1'); await D.wait(700); D.say('찾는 도중에 취소'); await D.tap('.b1'); await D.wait(900);
"""

# ── 파일 가져오기 ────────────────────────────────────────
prow = lambda p: item(hm.cover(p[0], p[2]), p[0], p[3], sub(p[1]), h=64)
def import_html():
    ls = box("".join(prow(p) for p in hm.PROJ[1:]), "display: flex; flex-direction: column", extra=' class="ls"')
    ft = row(quiet("새 프로젝트", "plus", edge="left") + quiet("가져오기", "file"), 0).replace("<div ", '<div class="fo" ', 1)
    # 시작 전의 안내 한 줄과 진행 막대는 같은 칸을 쓴다. 시트의 높이는 처음부터 끝까지 같다
    pr = col(stack([sub("기기의 다른 프로젝트는 그대로"), '<span class="ct" style="font-size: 13px; line-height: 18px; color: var(--sub); font-variant-numeric: tabular-nums">원고 0 / 3</span>'], 0, "start", "pt") + '<div class="tr" style="height: 4px; border-radius: 2px; background: var(--press); overflow: hidden; opacity: 0"><i class="fi" style="display: block; height: 100%; background: var(--on); transform-origin: 0 50%"></i></div>', 8)
    sh = s.scrim(col(stack([h1("파일 가져오기", 22), h1("가져오는 중", 22)], 0, "start", "ti", "div") + fl.INFO() + pr + wide([("가져오기",), ("취소",)], "go"), 12), None, "파일 가져오기")
    return s.main(s.cbar("모든 프로젝트", icon("search", "검색") + ACT()) + s.body(ls + ft, 24, 8)) + sheet_of(sh)
IMPORT = JS + "const ROW = " + json.dumps(sep.on(lambda: prow(("유리등 항로", "12월 20일", "p1", hm.PROJ[0][3])))(), ensure_ascii=False) + r""";
const ls = K.$('.ls'), fo = K.$('.fo'), ti = K.$('.ti'), pt_ = K.$('.pt'), ct = K.$('.ct'), tr = K.$('.tr'), fi = K.$('.fi'), b = K.$('.go'), lb = K.$('.stk', b), PART = [['원고', 3], ['페이지', 14], ['이미지', 6]]; let run = null, tm, done = false;
const bar = mix(p => K.set(fi, { sx: cl(p) }));
const face = (n, up) => { swap(ti, n, up); swap(pt_, n, up); swap(lb, n, up); tone(b, !n); K.to(tr, { o: n }, 'fast'); };
const count = p => { let n = Math.round(p * 23), i = 0; while (i < 2 && n > PART[i][1]) n -= PART[i++][1]; ct.textContent = `${PART[i][0]} ${n} / ${PART[i][1]}`; };
const start = () => { let t = 0; tm && tm(); face(1, 1); K.say('버튼이 그 자리에서 취소로 바뀌고 막대가 참'); run = K.every(dt => { t += dt / 2.4; bar.set(cl(t)); count(cl(t)); if (t >= 1) { run(); run = null; tm = K.after(200, land); } }); };
const stop = () => { if (!run && !tm) return false; run && run(); tm && tm(); run = tm = null; face(0, -1); bar.to(0); return true; };
const sh = sheet(K.$('.sh'), K.$('.dim'), v => { const was = stop(); sh.shut(v); K.say(was ? '취소 · 추가된 것 없음' : '닫음'); });
/* 시트가 내려가는 동안 새 줄이 시트에서 떠올라 목록의 맨 위에 앉는다. 앉은 순간에만 테두리 빛 */
const land = () => { tm = null; done = true; const a = K.box(K.$('.pr', K.$('.sh'))), old = [...ls.children], el = mk(ROW); K.flip([...old, fo], () => ls.prepend(el), 'shift'); K.set(el, { o: 0 }); sh.shut(); K.after(500, () => { face(0, 1); bar.set(0); });
 K.on(el, 'click', () => K.say('프로젝트 열기')); const z = K.box(el), hit = () => { K.buzz(); K.ring(el, { p: .85, x: z.cx, y: z.b, pad: [0, 0], r: 16 }); K.say('앉은 줄의 테두리가 한 바퀴 빛남', '새 줄이 목록에 놓임'); };
 if (K.calm) { K.to(el, { o: 1 }, 'fast'); return hit(); } const g = K.ghost(el, 'lifted up'); K.set(g, { y: a.cy - z.cy, o: 0 }); K.to(g, { o: 1 }, [1, 5000]); let on = true; const w = K.every(() => { if (on && Math.abs(K.get(g).y) < 6) { on = false; g.classList.remove('up'); hit(); } });
 K.say('새 줄이 시트에서 떠올라 목록으로'); K.to(g, { y: 0 }, [.9, 260]).then(() => { w(); K.set(el, { o: 1 }); g.remove(); }); };
K.on(K.$$('button', fo)[1], 'click', () => { if (done) return K.say('이미 있는 프로젝트 · 다시 보려면 처음으로'); sh.open(); K.say('고른 파일의 내용을 먼저 보여 줌'); }); K.on(K.$$('button', fo)[0], 'click', () => K.say('이 시안에서는 가져오기만')); K.on(b, 'click', () => { if (run || tm) { stop(); K.say('취소 · 막대가 비고 버튼이 돌아옴', '취소 · 추가된 것 없음'); } else if (!done) start(); });
"""
IMPORT_DEMO = r"""
await D.wait(400); await D.tap(K.$$('.fo button')[1]); await D.wait(900); await D.tap('.go'); await D.wait(1000); D.mark('진행'); await D.tap('.go'); await D.wait(900); D.mark('취소'); await D.tap('.go'); await D.hide(); await D.wait(2700); D.mark('떠오름'); await D.wait(1500);
"""

# ── 빈 화면 → 첫 항목 ────────────────────────────────────
def first_html():
    new = s.c_new().replace('value="소라"', 'value=""').replace(primary("만들기", st=fl.W100), '<div style="height: 48px"></div>')   # 「만들기」의 자리는 비워 둔다: 빈 화면의 버튼이 그대로 와서 앉는다
    guide = col(h1("인물 없음", 22) + para("이름만 적어도 원고의 화자로 사용 가능", "color: var(--sub)"), 8).replace("<div ", '<div class="gd" ', 1)
    more = f'<div class="tb" inert style="visibility: hidden; display: flex; gap: 4px">{icon("search", "검색")}{icon("plus", "새 인물")}</div>'
    ls = box(f'<div class="hh" style="visibility: hidden">{h2("소속 없음")}</div>', "display: flex; flex-direction: column", extra=' class="ls"')
    return s.main(s.cbar("", more + ACT()) + s.body(h1("인물") + ls + '<div style="flex: 1 1 0"></div>' + guide + '<div style="height: 8px"></div><div style="height: 48px; flex: none"></div>', 24, 16, "padding-bottom: 24px")) + sheet_of(new) + f'<div style="position: absolute; left: 24px; right: 24px; bottom: 24px">{wide([("새 인물", "plus"), ("만들기",)], "bt")}</div>'
FIRST = JS + "const ROW = " + json.dumps(sep.on(lambda: item(face("소라", 40), "소라", "비어 있음", h=64))(), ensure_ascii=False) + r""";
const ls = K.$('.ls'), hh = K.$('.hh'), gd = K.$('.gd'), tb = K.$('.tb'), bt = K.$('.bt'), lb = K.$('.stk', bt), nm = K.$('.sh input'), ds = K.$$('.sh input')[1]; let made = 0, lift = false;
const arm = () => tone(bt, !sh.on || !!nm.value.trim(), true);
/* 빈 화면의 버튼이 시트의 「만들기」가 된다. 첫 항목이 생긴 뒤에는 시트와 함께 오르내린다 */
const sh = sheet(K.$('.sh'), K.$('.dim'), v => { sh.shut(v); if (!made) swap(lb, 0, -1); arm(); K.say(made ? '닫음' : '취소 · 버튼은 그 자리에서 글만 돌아옴'); }, (p, at) => { if (!made) return; K.set(bt, at); bt.style.visibility = p > .002 && !lift ? '' : 'hidden'; });
const open = () => { lift = false; nm.value = ds.value = ''; sh.open(); swap(lb, 1); arm(); K.say(made ? '시트가 올라옴' : '버튼은 그 자리에 남아 「만들기」가 됨'); };
const make = () => { const t = nm.value.trim(); if (!t) { nm.focus({ preventScroll: true }); return K.say('이름을 적으면 켜짐'); } const a = K.box(bt), el = mk(ROW), [x, y] = K.$$('span', el).filter(e => !e.children.length && e.getAttribute('aria-hidden') === null); K.$('[aria-hidden]', el).textContent = t[0]; x.textContent = t; if (ds.value.trim()) y.textContent = ds.value.trim();
 const pill = bt.cloneNode(true); ls.append(el); K.set(el, { o: 0 }); K.on(el, 'click', () => K.say('새 페이지 열기')); made++; lift = true; bt.style.visibility = 'hidden'; nm.blur(); sh.shut(); K.buzz();
 K.to(gd, K.calm ? { o: 0 } : { o: 0, y: -8 }, 'fast').then(() => { gd.style.visibility = 'hidden'; }); const seat = () => { [hh, tb].forEach(e => { if (e.style.visibility) { e.style.visibility = ''; e.inert = false; K.set(e, { o: 0 }); K.to(e, { o: 1 }, 'fast'); } }); };
 if (K.calm) { K.to(el, { o: 1 }, 'fast'); seat(); return K.say('첫 줄이 목록에 나타남'); }
 /* 버튼의 검은 면이 옅어지며 그 자리에서 줄이 되고, 줄은 목록의 자리로 올라간다 */
 const g = K.ghost(el, 'lifted up'), z = K.box(el); Object.assign(pill.style, { position: 'absolute', left: a.x - z.x + 'px', top: (z.h - a.h) / 2 + 'px', width: a.w + 'px', transform: '', visibility: '' }); [...g.children].forEach(e => { K.set(e, { o: 0 }); K.after(GAP, () => K.to(e, { o: 1 }, 'fast')); }); g.append(pill); K.set(g, { y: a.cy - z.cy, o: 1 }); K.to(pill, { o: 0 }, OUT); K.say('버튼이 첫 줄이 되어 목록 자리로 올라감');
 let on = true; const w = K.every(() => { const y = Math.abs(K.get(g).y); if (on && y < 40) { on = false; seat(); } if (y < 6) g.classList.remove('up'); }); K.to(g, { y: 0 }, [.9, 260]).then(() => { w(); K.set(el, { o: 1 }); g.remove(); }); };
K.on(bt, 'click', () => sh.on ? make() : open()); K.$$('.sh button').forEach(e => K.on(e, 'click', () => K.say('이 시안에서는 이름만 적기'))); K.on(K.$('[aria-label="새 인물"]', tb), 'click', open); K.on(nm, 'input', arm); K.$$('.sh input').forEach(e => K.on(e, 'keydown', v => { if (v.key === 'Enter' && !v.isComposing) make(); }));
"""
FIRST_DEMO = TYPE + r"""
await D.wait(600); await D.tap('.bt'); await D.wait(900); D.mark('시트'); await D.tap(K.$('.sh input')); await D.hide(); await type(K.$('.sh input'), '소라', 260); await D.wait(500); await D.tap('.bt'); await D.wait(1500); D.mark('첫 줄');
D.say('다음부터는 위의 더하기로'); await D.tap('.tb [aria-label="새 인물"]'); await D.wait(800); D.say('아래로 던져 닫기'); await D.go([238, 250], 350); await D.down(); await D.by(0, 130, 140, K.ease.in); await D.up(); await D.wait(800);
"""
BOARDS = [("작은 상태들", [board("Save", "저장 상태", save_html, SAVE, SAVE_DEMO, SAVE_CSS, note="글을 고치면 저장 · 두 번째 저장은 실패를 보여 줌"),
  board("Notice", "아래 알림", notice_html, NOTICE, NOTICE_DEMO, NOTICE_CSS, note="연결 끊기 · 대사를 꾹 눌러 삭제 · 알림을 옆으로 밀기"),
  board("Switch", "스위치 · 별 · 자물쇠 · 칩 · 체크", switch_html, SWITCH, SWITCH_DEMO, CSS_ + ".sk{touch-action:none}\n", note="줄을 누르거나 손잡이를 끌기"),
  board("Font", "글자 크기와 글꼴", font_html, FONT_, FONT_DEMO, FONT_CSS, note="크기와 글꼴 고르기")]),
 ("작은 상태들 · 연결과 가져오기, 첫 항목", [board("Web", "웹 연결", web_html, WEB, WEB_DEMO, CSS_, note="QR 스캔을 누르고 기다리기 · 도중에 취소"),
  board("Import", "파일 가져오기", import_html, IMPORT, IMPORT_DEMO, CSS_, note="가져오기를 누르기 · 도중에 취소"),
  board("First", "빈 화면에서 첫 항목으로", first_html, FIRST, FIRST_DEMO, CSS_, note="새 인물을 누르고 이름 적기")])]
