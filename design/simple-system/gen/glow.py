"""배경 빛 시안. 화면은 흰 바탕 그대로 두고, 빛은 화면의 둘레만 탄다. 메인 홈 진입과 스크롤은 anim/light.py, 보낼 때와 웹 연결은 여기.
모양의 생각은 Voice Glow(MIT, Jakub Antalik)에서 얻고 코드는 새로 썼다. 글이 놓이는 높이에서는 빛의 짙기에 한도(CAP)를 둔다."""
import itertools, math
from lib import *; import lib, screens as s, motion as mo, sep, spec as d
rbtn, on = mo.rbtn, mo.on
# 색 다섯: 보라 · 분홍 · 호박 · 하늘 · 초록 (밝게, 어둡게)
HUE = {"vi": ("#A592F5", "#5A48C4"), "pk": ("#F5A3D3", "#93397F"), "am": ("#FFC98A", "#85511F"), "sk": ("#86D2F2", "#1D6A88"), "gr": ("#95E0BC", "#1E6B50")}
SET = {"all": ("sk", "gr", "vi", "pk", "am", "vi"), 1: ("vi", "pk", "vi", "sk", "pk", "vi"), 2: ("sk", "gr", "sk", "vi", "gr", "sk")}   # 하늬 = 보라 · 분홍, 무진 = 하늘 · 초록
rgb = lambda h: [int(h[i:i+2], 16) for i in (1, 3, 5)]; hx = lambda c: "#" + "".join(f"{round(x):02x}" for x in c)
def mixes(m, base):
    """빛 색들과 바탕이 섞일 수 있는 색을 촘촘히 뽑는다."""
    P = [rgb(c[m]) for c in HUE.values()] + [rgb(base)]
    for a, b, c in itertools.combinations(P, 3):
        for i in range(5):
            for j in range(5 - i): yield [(a[k]*i + b[k]*j + c[k]*(4-i-j)) / 4 for k in range(3)]
def cap(m, k=4.5):
    """본문의 모든 글자색(지침 · 링크 · 인물 이름)이 4.5:1을 지키는 가장 짙은 빛."""
    g = rgb(V["bg"][m]); fg = [V[f][m] for f in ("on", "sub", "link", "accent")] + [q[m] for q in sep.NAME.values()]; ms = list(mixes(m, V["bg"][m])); a = .9 if k < 4.5 else .6
    while min(ratio(f, hx([x*a + y*(1-a) for x, y in zip(c, g)])) for c in ms for f in fg) < k: a -= .01
    return round(a, 2)
CAP = (cap(0), cap(1)); FULL = [min(ratio(V["on"][m], hx(c)) for c in mixes(m, V["bg"][m])) for m in (0, 1)]
assert min(FULL) >= 4.5 and min(CAP) >= .15, (FULL, CAP)
VARS = "".join("&.cv-" + n + "{" + "".join(f"--{k}:{c[m]};" for k, c in HUE.items()) + f"--cap:rgb(0 0 0/{CAP[m]})" + "}" for m, n in enumerate(("light", "dark")))
HT = 240   # 빛이 닿을 수 있는 가장 높은 곳
GCSS = ".gw{" + VARS + f"""
.bl{{position:absolute;left:0;right:0;bottom:0;height:{HT}px;overflow:hidden;pointer-events:none;-webkit-mask:linear-gradient(to top,#000 0,#000 var(--z,40px),var(--cap) calc(var(--z,40px) + 48px),transparent);mask:linear-gradient(to top,#000 0,#000 var(--z,40px),var(--cap) calc(var(--z,40px) + 48px),transparent)}}
.bl i{{position:absolute;bottom:0;display:block;height:100%;transform-origin:50% 100%;background:radial-gradient(50% 100% at 50% 100%,var(--c),color-mix(in srgb,var(--c) 62%,transparent) 36%,color-mix(in srgb,var(--c) 18%,transparent) 70%,transparent)}}
.bl b{{position:absolute;left:-12%;width:124%;height:320px;top:100%;margin-top:-28px;border-radius:50%;background:radial-gradient(closest-side,transparent 80%,var(--hot) 93%,transparent 100%)}}
&.cv-light{{--hot:#FFFFFF}}&.cv-dark{{--hot:#FFFFFFA6}}
.mn0>*:not(.bl){{position:relative}}
.fade{{-webkit-mask:linear-gradient(to top,transparent 20px,#000 88px);mask:linear-gradient(to top,transparent 20px,#000 88px);scrollbar-width:none}}.fade::-webkit-scrollbar{{display:none}}
.onl,.onl *{{color:var(--on)!important}}
.say .tx{{align-self:flex-start;border-radius:4px 20px 20px 20px;padding:8px 16px!important;margin-top:4px!important}}
""" + "".join(f".w{i} .tx{{background:var(--p{i})}}" for i in (1, 2, 3, 4)) + """
.cmp{box-shadow:none}
}
"""
PL = [(-.10, .44), (.06, .40), (.22, .42), (.40, .42), (.58, .40), (.68, .44)]   # 줄기의 왼쪽 끝과 폭(화면 폭의 비율)
def lvl(i, lv, t=0.0, cx=None):
    """줄기 하나의 높이 비율. 실행 코드(LJS)와 같은 식."""
    x = PL[i][0] + PL[i][1] / 2; w = 1 - .3 * abs(x - .5) * 2 if cx is None else .16 + .84 * math.exp(-((x - cx) / .26) ** 2)
    return lv * w * (.66 + .34 * math.sin(t * (.9 + i * .23) + i * 1.9))
def light(who="all", z=40, lv=.5, t=2.0, cx=None, ref="", cls=""):
    c = SET[who]
    L = "".join(f'<i style="left: {PL[i][0]*100:.0f}%; width: {PL[i][1]*100:.0f}%; --c: var(--{c[i]}); transform: scaleY({lvl(i, lv, t, cx):.3f})"></i>' for i in range(6))
    return f'<div data-free class="bl{cls}" aria-hidden="true"{" ref=" + chr(34) + "{{" + ref + "}}" + chr(34) if ref else ""} style="--z: {z}px">{L}<b style="opacity: {min(1, lv*1.3):.2f}; transform: translateY({(1-min(1, lv))*30:.0f}px)"></b></div>'
# 빛을 움직이는 코드. goal = 가려는 높이, 스프링으로 따라가므로 도중에 바뀌어도 이어진다
LJS = """
lamp(k) { this.ls = this.ls || {}; return this.ls[k] || (this.ls[k] = el => { this.el = this.el || {}; if (el) { this.el[k] = el; if (!this.raf) this.run(); } else { delete this.el[k]; if (!Object.keys(this.el).length) { cancelAnimationFrame(this.raf); this.raf = 0; } } }); }
run() { let last = performance.now(); this.t = 2; this.l = this.l || {}; const f = now => { this.raf = requestAnimationFrame(f); const dt = Math.min(.05, (now - last) / 1000) / (this.state.slow ? 4 : 1); last = now; this.t += dt; for (const k in this.el) this.draw(k, this.el[k], dt); }; this.raf = requestAnimationFrame(f); }
draw(k, el, dt) { const l = this.l[k] = this.l[k] || { v: START, d: 0, cx: .5, s: 0 }, g = this.goal(k), calm = this.state.calm || matchMedia('(prefers-reduced-motion: reduce)').matches, t = calm ? 2 : this.t;
 for (let n = 0; n < 4; n++) { const h = dt / 4; l.d += ((g.v - l.v) * (g.v > l.v ? 120 : 14) - l.d * (g.v > l.v ? 19 : 7.2)) * h; l.v += l.d * h; } if (calm) l.v = g.v;
 l.s += ((g.sweep ? 1 : 0) - l.s) * Math.min(1, dt * 5); const c = g.sweep && !calm ? .5 + .42 * Math.sin(t * 2.4) : (g.x ?? .5); l.cx += (c - l.cx) * Math.min(1, dt * 9);
 const near = Math.max(l.s, g.x != null ? .7 : 0), P = PLUMES; l.n = (l.n || 0) + (near - (l.n || 0)) * Math.min(1, dt * 6);
 [...el.children].forEach((e, i) => { const v = Math.max(0, l.v); if (i > 5) { e.style.opacity = Math.min(1, v * 1.3); e.style.transform = `translate(${(l.cx - .5) * 30 * l.n}%, ${(1 - Math.min(1, v)) * 30}px)`; return; }
  const x = P[i][0] + P[i][1] / 2, a = 1 - .3 * Math.abs(x - .5) * 2, b = .16 + .84 * Math.exp(-(((x - l.cx) / .26) ** 2)), w = a + (b - a) * l.n;
  e.style.transform = `translateX(${calm ? 0 : Math.sin(t * .5 + i * 2.2) * 9}%) scaleY(${v * w * (.66 + .34 * Math.sin(t * (.9 + i * .23) + i * 1.9))})`; }); }
""".replace("PLUMES", json.dumps(PL))
def js(state, body, start="0", more=""): return "class Component extends DCLogic {\nstate = " + state + ";\n" + mo.BASEJS.replace("componentWillUnmount() { this.stop(); }", "componentWillUnmount() { this.stop(); cancelAnimationFrame(this.raf); }") + LJS.replace("START", start) + more + "\nrenderVals() { const s = this.state, v = this.common();" + body + "\nreturn v; }\n}"
TG = lambda: f'<div style="flex: none; padding: 8px 16px">{mo.toggles()}</div>'
def put(x, li): return re.sub(r'(<main class="mn0"[^>]*>)', lambda m: m[1] + li, x, count=1)
def S(f): return sep.on(f)
def th(dk): return "cv-dark mv" if dk else "cv-light mv"
BST = lambda dk, **k: dict(dict(theme=th(dk), tS="", tSP="false", tR="", tRP="false"), **k)
def low(x, pad):   # 마지막 줄이 빛 위로 올라올 수 있게 아래 여백을 둔다
    i = x.index('class="bd'); j = x.index("</main>", i); k = x.rindex("</div>", i, j); return x[:k] + f'<div style="flex: none; height: {pad}px"></div>' + x[k:]
# ── 다 보낼 때 ───────────────────────────────────────────
DR = [(1, "그럼 누구 거지?"), (2, "이 배에 우리 말고 누가 또 있지?"), (1, "등을 꺼 볼게요."), (2, "안 돼. 끄면 돌아올 길이 없어.")]
def c_send(hold=0):
    g = lambda x: f'<div style="padding-bottom: 16px; display: flex; flex-direction: column">{x}</div>'
    sent = "".join(mo.hrow(f"{{{{c{i}}}}}", g(s.say("하늬", "@").replace("say w1", f"say {{{{k{i}}}}}").replace(">@<", f">{{{{x{i}}}}}<").replace(">하늬<", f">{{{{n{i}}}}}<").replace(">하<", f">{{{{f{i}}}}}<").replace("background: var(--p1)", "background: var(--fc)"))) for i in range(4))
    th = "".join(g(f()) for f in s.LINES[4:]) + sent
    x = s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기"), "cover/Overview") + TG() + s.body(f"<div data-moves>{th}</div>", 24, st="justify-content: flex-end", go="up") + s.composer(24, val="{{draft}}"))
    x = x.replace('value="{{draft}}"', f'value="{{{{draft}}}}"{on("onInput", "type")}').replace('aria-label="보내기"', f'aria-label="보내기"{on("onClick", "send")}', 1)
    k = x.index('aria-label="보내기"'); x = x[:k] + 'class="sd {{sd}}" ' + x[k:]
    x = x.replace('id="line" placeholder="하늬의 대사"', 'id="line" placeholder="{{ph}}"').replace('>하늬의 대사</label>', '>{{ph}}</label>')
    ring = lambda n, i: face(n, 36).replace('<span aria-hidden="true"', f'<span aria-hidden="true" class="{{{{r{i}}}}}"')
    x = x.replace(face("하늬", 36, True), ring("하늬", 1)).replace('aria-label="지금 화자 하늬"', f'aria-label="{{{{wa}}}}"{on("onClick", "who1")}')
    i = x.index('aria-label="화자를 무진으로 전환"'); x = x[:i] + x[i:].replace(face("무진", 36), ring("무진", 2), 1).replace('aria-label="화자를 무진으로 전환"', f'aria-label="{{{{wb}}}}"{on("onClick", "who2")}', 1)
    i = x.index('class="cmp"'); foot = x[i:].replace("font-size: 15px; color: var(--sub)", "font-size: 15px; color: var(--on)")
    x = x[:i] + foot
    return put(x, light(1, 104, 1 if hold else 0, ref="la") + light(2, 104, 0, ref="lb"))
SCSS = mo.WCSS + ".w1{--fc:var(--p1)}.w2{--fc:var(--p2)}.sd.off{background:var(--fill)!important;color:var(--sub)!important}.r1{box-shadow:0 0 0 2px var(--bg),0 0 0 4px var(--accent)}\n"
SJS = "class Component extends DCLogic {\nstate = { who: 1, log: [], up: 0, draft: 'D0' };\n".replace("D0", DR[0][1]) + mo.BASEJS.replace("componentWillUnmount() { this.stop(); }", "componentWillUnmount() { this.stop(); cancelAnimationFrame(this.raf); }") + LJS.replace("START", "this.state.hold && k === 'a' ? 1 : 0") + "goal(k) { return { v: this.state.up === (k === 'a' ? 1 : 2) ? 1.05 : 0 }; }" + """
renderVals() {
const D = DRAFTS, s = this.state, v = this.common(), n = s.who === 1 ? '하늬' : '무진';
[0, 1, 2, 3].forEach(i => { const l = s.log[i], w = l && l[0] === 2 ? '무진' : '하늬'; v['c' + i] = l ? 'in' : ''; v['k' + i] = 'w' + (l ? l[0] : 1); v['x' + i] = l ? l[1] : '…'; v['n' + i] = w; v['f' + i] = w[0]; });
v.la = this.lamp('a'); v.lb = this.lamp('b'); v.r1 = s.who === 1 ? 'r1' : 'r0'; v.r2 = s.who === 2 ? 'r1' : 'r0';
v.ph = n + '의 대사'; v.wa = s.who === 1 ? '지금 화자 하늬' : '화자를 하늬로 전환'; v.wb = s.who === 2 ? '지금 화자 무진' : '화자를 무진으로 전환'; v.draft = s.draft; v.sd = s.draft ? '' : 'off';
v.type = e => this.setState({ draft: e.target.value }); v.who1 = () => this.setState({ who: 1 }); v.who2 = () => this.setState({ who: 2 });
v.send = () => { const t = s.draft.trim(), m = s.log.length, w = s.who; this.stop(); if (m >= 4) { this.setState({ log: [], up: 0, who: 1, draft: D[0][1] }); return; }
 if (!t) return; this.setState({ log: s.log.concat([[w, t]]), up: w, draft: '' });
 this.tick(620, () => this.setState({ up: 0 })); this.tick(900, () => { const k = D[(m + 1) % 4]; if (!this.state.draft) this.setState({ who: k[0], draft: k[1] }); }); };
return v; }
}""".replace("DRAFTS", json.dumps(DR, ensure_ascii=False))
def sst(dk, n=0, who=1, draft=DR[0][1]):
    v = dict(theme=th(dk), tS="", tSP="false", tR="", tRP="false", r1="r1" if who == 1 else "r0", r2="r1" if who == 2 else "r0", ph=("하늬" if who == 1 else "무진") + "의 대사", wa="지금 화자 하늬" if who == 1 else "화자를 하늬로 전환", wb="지금 화자 무진" if who == 2 else "화자를 무진으로 전환", draft=draft, sd="" if draft else "off")
    
    for i, (w, t) in enumerate(DR): v.update({f"c{i}": "in" if i < n else "", f"k{i}": f"w{w}", f"x{i}": t, f"n{i}": "하늬" if w == 1 else "무진", f"f{i}": "하" if w == 1 else "무"})
    return v
# ── 라 진행 중 ───────────────────────────────────────────
def c_link():
    st = lambda i, a, b: f'<span class="t t{i}" style="justify-content: flex-start"><span style="display: flex; flex-direction: column"><span style="font-size: 15px; line-height: 22px; font-weight: 600">{a}</span>{sub(b, 'color: var(--on)')}</span></span>'
    foot = f'<footer class="{{{{ec}}}}" style="flex: none; padding: 16px 24px; display: flex; align-items: center; gap: 12px"><span class="{{{{ec}}}}" style="flex: 1 1 0; display: grid">{st(0, "웹에 연결", "이 화면을 웹에서 편집")}{st(1, "연결하는 중", "휴대폰과 같은 와이파이")}{st(2, "웹에서 편집 중", "여기서는 읽기만")}</span>' + mo.morph("ec", "next", [("", "연결"), ("", "취소"), ("", "연결 끊기")], "background: var(--on); color: var(--inv)") + "</footer>"
    return put(s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기"), "cover/Overview") + TG() + s.body(col("".join(f() for f in s.LINES[3:]), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + foot), light(z=64, lv=0, ref="lamp"))
EJS = js("{ e: 0 }", """ v.ec = 's' + s.e; v.lamp = this.lamp('a');
v.next = () => { this.stop(); if (s.e) { this.setState({ e: 0 }); return; } this.setState({ e: 1 }); this.tick(3600, () => this.setState({ e: 2 })); };""", "0",
 "goal() { const e = this.state.e; return { v: [0, .95, .42][e], sweep: e === 1 }; }")
# ── 규격 ─────────────────────────────────────────────────
def edge(a, b, d=10, w=208, h=300, core=1):
    """둘레의 a–b 구간(아래 가운데 0 → 위 가운데 1)에 놓인 빛. 양쪽이 같다."""
    if b <= a: return ""
    m, q = w / 2, 24; P = lambda s_: f"M{m} {h}H{m + s_ * (m - q)}Q{m + s_ * m} {h} {m + s_ * m} {h - q}V{q}Q{m + s_ * m} 0 {m + s_ * (m - q)} 0H{m}"
    g = lambda k, st: f'<linearGradient id="{k}" gradientUnits="userSpaceOnUse" x1="0" y1="{h}" x2="{w}" y2="{h*.72:.0f}">{st}</linearGradient>'
    k = f"e{round(a*100)}-{round(b*100)}-{d}"; st = "".join(f'<stop offset="{i/5:.1f}" stop-color="var(--{c})"/>' for i, c in enumerate(SET["all"]))
    ln = lambda sw, o, f: "".join(f'<path d="{P(x)}" pathLength="100" stroke-dasharray="{(b-a)*100:.0f} 200" stroke-dashoffset="{-a*100:.0f}" stroke="url(#{k})" stroke-width="{sw}" stroke-linecap="round" opacity="{o}" fill="none"{f}/>' for x in (1, -1))
    return f'<svg data-free aria-hidden="true" viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="position: absolute; inset: 0">{g(k, st)}<filter id="f{k}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{d}"/></filter>{ln(d * 3.2, .8, f" filter={chr(34)}url(#f{k}){chr(34)}")}{ln(3, .9 * core, "")}</svg>'
def strip(t, desc, dk=0, a=0, b=.2, d=10, core=1):
    return col(f'<div class="sl gw {"cv-dark" if dk else "cv-light"}" style="width: 208px; height: 300px; border-radius: 24px; background: var(--bg); position: relative; overflow: hidden; box-shadow: 0 0 0 1px var(--line)">{edge(a, b, d, core=core)}</div>' + col(d_.b(t) + sub(desc), 0), 12, "min-width: 0")
def block(t, desc, a, b, out=0, o=1):
    """내려앉은 블록의 테두리 빛. a–b = 손가락에 가까운 변(아래 가운데)에서 양쪽으로 돈 만큼."""
    w, h = 176, 64; m = w / 2; P = lambda g, s_: f"M{m} {h+g}H{m + s_ * (m - 20)}Q{m + s_ * (m + g)} {h+g} {m + s_ * (m + g)} {h - 20}V20Q{m + s_ * (m + g)} {-g} {m + s_ * (m - 20)} {-g}H{m}"
    ln = lambda g, sw, op: "".join(f'<path d="{P(g, x)}" pathLength="100" stroke-dasharray="{(b-a)*100:.0f} 200" stroke-dashoffset="{-a*100:.0f}" stroke="var(--{c})" stroke-width="{sw}" opacity="{op}" fill="none"/>' for x, c in ((1, "vi"), (-1, "pk")))
    return col(f'<div class="sl gw cv-light" style="width: 208px; height: 112px; position: relative"><svg data-free aria-hidden="true" viewBox="-16 -24 208 112" width="208" height="112" style="position: absolute; inset: 0; overflow: visible">{ln(0, 9, .3 * o)}{ln(0, 2.5, o)}{ln(out, 3, .5) if out else ""}<circle cx="28" cy="32" r="12" fill="var(--p1)"/><rect x="48" y="16" width="88" height="32" rx="14" fill="var(--p1)"/></svg></div>' + col(d_.b(t) + sub(desc), 0), 12, "min-width: 0")
def grid(xs): return row("".join(xs), 24, "align-items: flex-start")
d_ = d
def spec():
    b = d.b
    return d.doc("배경 빛", "화면은 흰 바탕 그대로 · 빛은 언제나 둘레만 탐",
      d.sec("메인 홈에서 프로젝트로", grid([strip("쉴 때", "맨 아래에서만 일렁임", 0, 0, .17, 14, 0), strip("0.1초", "누른 자리에서 먼저 솟음", 0, 0, .34, 12, .6), strip("0.25초", "양옆을 타고 오름", 0, .14, .66, 8), strip("0.45초", "위 모서리를 돌아 모임", 0, .5, .97, 7), strip("0.7초", "만나서 사라짐 · 프로젝트 홈에는 빛 없음", 0, .9, 1, 5, .4)])),
      d.sec("스크롤", grid([strip("천천히 읽을 때", "빛 없음", 0, 0, 0), strip("내릴 때", "아래에서 일어남", 0, 0, .3, 9), strip("빠르게 내릴 때", "속도만큼 양옆을 기어오름", 0, 0, .52, 9), strip("올릴 때", "위에서 일어남", 0, .72, 1, 9), strip("어두운 화면", "같은 색조의 짙은 색", 1, 0, .52, 9)])),
      d.sec("블록을 놓을 때", grid([block("닿는 순간", "손가락에 가까운 변에서 시작", 0, .22), block("0.1초", "테두리를 양쪽으로 돎", 0, .62), block("0.24초", "반대편에서 만남", 0, 1), block("0.35초", "같은 모양으로 한 번 튕김", 0, 1, 9), block("0.72초", "꺼짐", 0, 1, 0, .25)]), "「이 자리에 떨어졌음」의 표시 · 화면은 16쪽"),
      d.sec("쓰는 자리", d.table(("자리", "언제", "빛"), [
        (b("가 · 메인 홈"), "프로젝트 목록이 보이는 동안", "맨 아래에서 잔잔함 · 프로젝트를 누르면 양옆을 타고 올라 위에서 사라짐 · 뒤로 가면 거꾸로 내려옴"),
        (b("나 · 스크롤"), "메인 홈 · 원고를 빠르게 넘길 때", "내리면 아래, 올리면 위에서 · 멈추면 온 길로 돌아감"),
        (b("다 · 보낼 때"), "대사 · 지침 · 장면을 보내는 순간", "말한 인물의 색으로 한 번 솟고 사라짐"),
        (b("라 · 진행 중"), "웹 연결 · 웹에서 편집하는 동안", "연결 중에는 훑음 · 편집 중에는 낮게 머묾"),
        (b("그 밖의 화면"), "프로젝트 홈 · 위키 · 관계도 · 설정", "빛 없음")], "180px 320px minmax(0, 1fr)"), "나와 다는 같은 화면(원고)에 함께 쓰거나 하나만 고를 수 있음"),
      d.sec("값", d.table(("", ""), [
        (b("진입"), "화면 내용은 0.35초 안에 자리 잡음 · 빛은 0.7초에 걸쳐 뒤따라 사라짐 · 그동안에도 모든 것을 누를 수 있음"),
        (b("뒤로"), "왼쪽 끝에서 미는 만큼 빛이 내려옴 · 화면 폭의 35%를 넘기거나 던지면 돌아감 · 놓으면 제자리"),
        (b("스크롤의 세기"), "초당 1,900dp에서 가장 밝음 · 켜질 때 0.1초, 꺼질 때 0.6초"),
        (b("스크롤의 손맛"), "손가락에서 먼 블록일수록 최대 7dp 늦게 따라옴 · 끝에 닿으면 글이 2%쯤 늘어났다 돌아옴"),
        (b("놓을 때"), "0.24초에 테두리를 한 바퀴 · 16dp 바깥으로 한 번 튕기고 0.72초에 꺼짐 · 던진 속도만큼 진함")], "180px minmax(0, 1fr)")),
      d.sec("지키는 것", d.table(("", ""), [
        (b("바탕"), "흰 바탕 · 어두운 화면은 검은 바탕 · 빛이 바탕을 대신하지 않음"),
        (b("글자 대비"), f"본문이 놓이는 곳에서는 빛의 짙기 밝게 {CAP[0]*100:.0f}%, 어둡게 {CAP[1]*100:.0f}%까지 · 모든 글자 4.5:1 이상"),
        (b("놓을 때의 예외"), "1초 안에 꺼지는 테두리 빛은 가장 짙은 순간에도 3:1 이상"),
        (b("글과 버튼"), "빛은 언제나 글과 버튼의 뒤"),
        (b("글자 입력 중"), "빛 없음"),
        (b("동작 줄이기"), "일렁임 · 오르기 · 튕김 없음 · 멈춘 빛이 켜지고 꺼지기만"),
        (b("도중에 바뀔 때"), "지금 자리에서 이어짐"),
        (b("알림 역할"), "빛만으로 상태를 알리지 않음 · 글이 항상 함께")], "180px minmax(0, 1fr)")),
      d.sec("앱에서", d.table(("", ""), [
        (b("안드로이드 13 이상"), "AGSL 셰이더 한 장"),
        (b("안드로이드 10 – 12"), "같은 색의 그러데이션 띠"),
        (b("스크롤"), "OverscrollEffect가 이동량과 던진 속도를 넘겨줌 · 끝의 늘어짐은 안드로이드 기본 동작"),
        (b("배터리"), "쉴 때는 초당 30장까지 · 화면이 가려지거나 절전 모드면 멈춤"),
        (b("확인할 것"), "Z 폴드8에서의 끊김과 배터리 · 아직 재지 않음")], "180px minmax(0, 1fr)")),
      d.sec("고르면 바꿀 규칙", para("지금의 움직임 규칙에는 「쉬지 않고 움직이는 장식 없음 · 진행 중 표시만」과 「눈에 보이는 튕김 없음」이 있음. 가를 고르면 「메인 홈 아래의 빛은 예외」를, 놓을 때의 테두리 빛을 고르면 「내려앉는 순간은 예외」를 더함.", "font-size: 15px; line-height: 24px")))
def boards(SP, C, O):
    def pair(p, t, f, css, code, st, z=C): return [(f"glow/{p}{'Dark' if k else ''}", f"{t} · {'어둡게' if k else '밝게'}", S(f), dict(css=sep.LINE + css + GCSS, js=code, stills=st(k), dark=bool(k), root="sl gw"), z) for k in (0, 1)]
    from anim import light as li
    return [("", [("glow/Rule", "배경 빛의 규칙", spec, dict(css=sep.LINE + GCSS), None)]), *li.BOARDS,
      ("다 · 보낼 때  (▶ 재생 후 보내기를 누름)", pair("SendNow", "보낸 순간", lambda: c_send(1), SCSS, SJS.replace("up: 0", "up: 1, hold: 1", 1).replace("log: []", f"log: [[1, '{DR[0][1]}']]").replace(f"draft: '{DR[0][1]}'", "draft: ''"), lambda k: [sst(k, 1, 1, "")]) + pair("Send", "보낼 때", c_send, SCSS, SJS, lambda k: [sst(k, 1, 1, ""), sst(k, 2, 2, ""), sst(k)])),
      ("라 · 진행 중  (▶ 재생 후 연결을 누름)", pair("Edge", "웹 연결", c_link, mo.CSS + mo.TCSS, EJS, lambda k: [BST(k, ec="s1"), BST(k, ec="s2"), BST(k, ec="s0")]))]
