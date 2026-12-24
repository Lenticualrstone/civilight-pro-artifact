"""배경 빛 시안. 화면은 흰 바탕 그대로 두고, 빛은 화면의 둘레만 탄다. 메인 홈 진입 · 검색 · 스크롤은 anim/light.py, 웹 연결은 여기.
그리는 식은 lux.js · lux_field.js 하나(멈춘 그림은 lux.py가 같은 코드로 만든다). 글이 놓이는 자리에서는 빛의 짙기에 한도(CAP)를 둔다."""
import itertools, math
from lib import *; import lib, screens as s, motion as mo, sep, spec as d, lux, tint
rbtn, on = mo.rbtn, mo.on
# 테두리 빛의 색 다섯: 보라 · 분홍 · 호박 · 하늘 · 초록 (밝게, 어둡게)
HUE = {"vi": ("#6548D7", "#5A48C4"), "pk": ("#CE4897", "#93397F"), "am": ("#E88431", "#85511F"), "sk": ("#2190C5", "#1D6A88"), "gr": ("#349C70", "#1E6B50")}   # 밝은 화면은 lux_field.js의 깊은 색과 같은 값
REF = {"vi": ("#8634D4", "#6A3AB0"), "pk": ("#D6265C", "#9A2F56"), "am": ("#E07010", "#8A5218"), "sk": ("#1680CC", "#1B6A96"), "gr": ("#16985C", "#1E6B44")}   # 자료의 일곱 색 가운데 다섯. lux_field.js의 TONE[1]과 같은 색조
RING = {"vi": ["134,52,212", "150,88,212"], "pk": ["214,38,92", "206,78,112"], "am": ["224,112,16", "200,128,58"], "sk": ["22,128,204", "62,148,198"], "gr": ["22,152,92", "62,166,108"]}   # kit.js의 HUES에 덮어쓸 값
rgb = lambda h: [int(h[i:i+2], 16) for i in (1, 3, 5)]; hx = lambda c: "#" + "".join(f"{round(x):02x}" for x in c)
def mixes(m, base, hue=HUE):
    """빛 색들과 바탕이 섞일 수 있는 색을 촘촘히 뽑는다."""
    H_ = [c[m] for c in hue.values()]; P = [rgb(c) for c in H_] + [rgb(base)]
    for a, b in itertools.combinations(H_, 2):   # 매끈하게 이은 색띠(OKLab)의 사이 색
        for c in tint.smooth((a, b), 7): yield from ([x*i/4 + y*(1-i/4) for x, y in zip(rgb(c), P[-1])] for i in range(1, 5))
    for a, b, c in itertools.combinations(P, 3):
        for i in range(5):
            for j in range(5 - i): yield [(a[k]*i + b[k]*j + c[k]*(4-i-j)) / 4 for k in range(3)]
FG = lambda m: [V[f][m] for f in ("on", "sub", "link", "accent")] + [q[m] for q in sep.NAME.values()]
def cap(m, k=4.5, hue=HUE):
    """테두리 빛의 색이 글 위를 지날 때, 본문의 모든 글자색(지침 · 링크 · 인물 이름)이 k:1을 지키는 가장 짙은 값."""
    g = rgb(V["bg"][m]); fg = FG(m); ms = list(mixes(m, V["bg"][m], hue)); a = .9 if k < 4.5 else .6
    while min(ratio(f, hx([x*a + y*(1-a) for x, y in zip(c, g)])) for c in ms for f in fg) < k: a -= .01
    return round(a, 2)
def limit(pal=0):
    """일렁이는 빛이 글 자리에 닿을 때의 한도. 실제로 그린 화소(lux_ink.js)에 mask의 가림을 곱해, 모든 글자색이 4.5:1을 지키는 가장 큰 값을 찾는다."""
    lum = lambda c: sum(w * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for w, v in zip((.2126, .7152, .0722), (x / 255 for x in c))); r = lambda a, b: (max(a, b) + .05) / (min(a, b) + .05); P = lux.ink(pal); out = []
    for m, where in ((0, 0), (1, 0), (0, 1), (1, 1)):   # 뒤의 둘은 웹 연결의 아래 줄. 글은 본문 색뿐
        g = rgb(V["bg"][m]); fg = [lum(rgb(f)) for f in (FG(m)[:1] if where else FG(m))]; px = P["foot"][m] if where else P["stay"][m] + P["pass"][m]; worst = lambda k: (lambda L: min(min(r(f, min(L)), r(f, max(L))) for f in fg))([lum([c*a + y*(1-a) for c, y in zip(p, g)]) for p in px for a in [p[3] / 255 * (1 - (1 - p[4] / 20) * (1 - k))]])
        a = 1 if where else .4
        while worst(a) < 4.5: a -= .02
        out.append(round(a, 2))
    return out
CAP = lux.memo("cap", [FG(0), FG(1), V["bg"]], limit); assert min(CAP) >= .15, CAP; FOOT = CAP[2:]
CAPR = lux.memo("capr", [FG(0), FG(1), V["bg"]], lambda: limit(1)); assert min(CAPR) >= .15, CAPR   # 자료의 색 벌은 제 한도를 따로 갖는다
VARS = "".join("&.cv-" + n + "{" + "".join(f"--{k}:{c[m]};" for k, c in HUE.items()) + f"--cap:rgb(0 0 0/{CAP[m]});--foot:rgb(0 0 0/{FOOT[m]})" + "}" for m, n in enumerate(("light", "dark")))
VARS += "".join("&.rf.cv-" + n + "{" + "".join(f"--{k}:{c[m]};" for k, c in REF.items()) + f"--cap:rgb(0 0 0/{CAPR[m]});--foot:rgb(0 0 0/{CAPR[2 + m]})" + "}" for m, n in enumerate(("light", "dark")))
HT = 240   # 빛이 닿을 수 있는 가장 높은 곳
GCSS = ".gw{" + VARS + f"""
.bl{{position:absolute;left:0;right:0;bottom:0;height:{HT}px;overflow:hidden;pointer-events:none;-webkit-mask:linear-gradient(to top,#000 0,var(--ft,#000) 14px,var(--ft,#000) var(--z,64px),var(--cap) calc(var(--z,64px) + 48px),transparent);mask:linear-gradient(to top,#000 0,var(--ft,#000) 14px,var(--ft,#000) var(--z,64px),var(--cap) calc(var(--z,64px) + 48px),transparent)}}
.bl canvas{{position:absolute;left:0;bottom:0;display:block}}&.cv-light .lm.k,&.cv-dark .lm.l{{display:none}}
.mn0>*:not(.bl){{position:relative}}
.fade{{-webkit-mask:linear-gradient(to top,transparent 20px,#000 88px);mask:linear-gradient(to top,transparent 20px,#000 88px);scrollbar-width:none}}.fade::-webkit-scrollbar{{display:none}}
.onl,.onl *{{color:var(--on)!important}}
.say .tx{{align-self:flex-start;border-radius:4px 20px 20px 20px;padding:8px 16px!important;margin-top:4px!important}}
""" + "".join(f".w{i} .tx{{background:var(--p{i})}}" for i in (1, 2, 3, 4)) + """
.cmp{box-shadow:none}
}
"""
def light(W=475, H=751, tm=12.0, k=1, lv=0, kind="flow"):
    """바닥에 고인 빛 한 장(멈춘 그림). 밝은 것과 어두운 것을 함께 넣고 테마가 고른다."""
    y0 = (H - HT) // 4 * 4; return '<div data-free class="bl" aria-hidden="true">' + "".join(lux.tag(W, H, d_, y0, cls="lk"[d_], tm=tm, k=k, lv=lv, kind=kind) for d_ in (0, 1)) + "</div>"
def lamp(ref, z, W=475, H=751): return f'<div data-free class="bl" aria-hidden="true" style="--z: {z}px; --ft: var(--foot)"><canvas ref="{{{{{ref}}}}}" style="width: {W}px; height: {H}px"></canvas></div>'
# 웹 연결의 빛을 움직이는 코드. goal = 가려는 값(v 켜짐 · k 키 · lv 솟음 · sweep 훑음), 스프링으로 따라가므로 도중에 바뀌어도 이어진다
LJS = """
lamp(k) { this.ls = this.ls || {}; return this.ls[k] || (this.ls[k] = el => { this.el = this.el || {}; if (el) { this.el[k] = el; if (!this.raf) this.run(); } else { delete this.el[k]; if (!Object.keys(this.el).length) { cancelAnimationFrame(this.raf); this.raf = 0; } } }); }
run() { let last = performance.now(); this.t = 2; this.l = this.l || {}; const f = now => { this.raf = requestAnimationFrame(f); const dt = Math.min(.05, (now - last) / 1000) / (this.state.slow ? 4 : 1); last = now; this.t += dt; for (const k in this.el) this.draw(k, this.el[k], dt); }; this.raf = requestAnimationFrame(f); }
draw(k, el, dt) { const l = this.l[k] = this.l[k] || { v: 0, k: 0, lv: 0, s: 0, ph: 0 }, g = this.goal(k), calm = this.state.calm || matchMedia('(prefers-reduced-motion: reduce)').matches, go = (n, to, up, down) => { l[n] = calm ? to : l[n] + (to - l[n]) * (1 - Math.exp(-dt * (to > l[n] ? up : down))); };
 go('v', g.v, 9, 5); go('k', g.k, 7, 3.4); go('lv', g.lv, 6, 3); go('s', g.sweep ? 1 : 0, 5, 4); if (l.s > .01) l.ph += dt * 1.5; else l.ph = 0;
 const W = el.offsetWidth, H = el.offsetHeight; if (W) this.lux.paint(el, { W, H, tm: calm ? 2 : this.t, dk: el.closest('.cv-dark') ? 1 : 0, pal: this.pal || 0, list: l.v > .01 ? [{ a: l.v, k: l.k, lv: l.lv, bx: .5 + .36 * Math.sin(l.ph), bw: .17, ba: calm ? 0 : .8 * l.s }] : [] }); }
"""
def js(state, body, more=""): return "class Component extends DCLogic {\nlux = (() => {\n" + lux.JS + "\nreturn Lux; })();\nstate = " + state + ";\n" + mo.BASEJS.replace("componentWillUnmount() { this.stop(); }", "componentWillUnmount() { this.stop(); cancelAnimationFrame(this.raf); }") + LJS + more + "\nrenderVals() { const s = this.state, v = this.common();" + body + "\nreturn v; }\n}"
TG = lambda: f'<div style="flex: none; padding: 8px 16px">{mo.toggles()}</div>'
def put(x, li): return re.sub(r'(<main class="mn0"[^>]*>)', lambda m: m[1] + li, x, count=1)
def S(f): return sep.on(f)
def th(dk): return "cv-dark mv" if dk else "cv-light mv"
BST = lambda dk, **k: dict(dict(theme=th(dk), tS="", tSP="false", tR="", tRP="false"), **k)
def low(x, pad):   # 마지막 줄이 빛 위로 올라올 수 있게 아래 여백을 둔다
    i = x.index('class="bd'); j = x.index("</main>", i); k = x.rindex("</div>", i, j); return x[:k] + f'<div style="flex: none; height: {pad}px"></div>' + x[k:]
# ── 진행 중 ───────────────────────────────────────────
def c_link():
    st = lambda i, a, b: f'<span class="t t{i}" style="justify-content: flex-start"><span style="display: flex; flex-direction: column"><span style="font-size: 15px; line-height: 22px; font-weight: 600">{a}</span>{sub(b, 'color: var(--on)')}</span></span>'
    foot = f'<footer class="{{{{ec}}}}" style="flex: none; padding: 16px 24px; display: flex; align-items: center; gap: 12px"><span class="{{{{ec}}}}" style="flex: 1 1 0; display: grid">{st(0, "웹에 연결", "이 화면을 웹에서 편집")}{st(1, "연결하는 중", "휴대폰과 같은 와이파이")}{st(2, "웹에서 편집 중", "여기서는 읽기만")}</span>' + mo.morph("ec", "next", [("", "연결"), ("", "취소"), ("", "연결 끊기")], "background: var(--on); color: var(--inv)") + "</footer>"
    return put(s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기"), "cover/Overview") + TG() + s.body(col("".join(f() for f in s.LINES[3:]), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + foot), lamp("lamp", 64))
EJS = js("{ e: 0 }", """ v.ec = 's' + s.e; v.lamp = this.lamp('a');
v.next = () => { this.stop(); if (s.e) { this.setState({ e: 0 }); return; } this.setState({ e: 1 }); this.tick(3600, () => this.setState({ e: 2 })); };""",
 "goal() { const e = this.state.e; return { v: e ? 1 : 0, k: [.3, .9, .62][e], lv: 0, sweep: e === 1 }; }")
# ── 규격 ─────────────────────────────────────────────────
def strip(t, desc, dk=0, **o):
    """화면 한 장을 줄여 그린 빛. 값은 lux.js에 그대로 넘긴다. o가 비면 빛 없음."""
    return col(f'<div class="sl gw {"cv-dark" if dk else "cv-light"}" aria-hidden="true" style="width: 192px; height: 276px; border-radius: 24px; background: var(--bg); position: relative; overflow: hidden; box-shadow: 0 0 0 1px var(--line)">{lux.tag(384, 552, dk, z=.5, cls="x", at="left: 0; top: 0", R=48, **o) if o else ""}</div>' + col(d_.b(t) + sub(desc), 0), 12, "min-width: 0")
SM = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a))))
def rise(r, **o): return dict(mv=round(SM(0, .3, r), 3), head=round(r + .34, 3), tail=round(r * 1.45 - .52, 3), a=round(1 - SM(.82, 1, r), 3), tm=9, **o)   # 진입의 한순간. light.js의 K.enter와 같은 값
def roll(g, **o): return dict(loc=1, lv=round(.3 * g, 3), head=round(.24 + .5 * g, 3), tail=-1, a=round(SM(0, .3, g), 3), tm=9, **o)   # 스크롤의 한순간. K.aurora와 같은 값
def wide(kind, dk, tms, **o):
    """바닥의 빛만 넓게 잘라 시간 순서로."""
    one = lambda t: f'<div data-free class="sl gw {"cv-dark" if dk else "cv-light"}" aria-hidden="true" style="height: 128px; border-radius: 20px; background: var(--bg); position: relative; overflow: hidden; box-shadow: 0 0 0 1px var(--line)">{lux.tag(475, 751, dk, 592, z=.6, cls="x", kind=kind, tm=t, **o)}</div>'
    return f'<div style="flex: 1 1 0; min-width: 0; display: grid; grid-template-columns: repeat({len(tms)}, minmax(0, 1fr)); gap: 16px">' + "".join(one(t) for t in tms) + "</div>"
def block(t, desc, a, b, out=0, o=1):
    """내려앉은 블록의 테두리 빛. a–b = 손가락에 가까운 변(아래 가운데)에서 양쪽으로 돈 만큼."""
    w, h = 176, 64; m = w / 2; P = lambda g, s_: f"M{m} {h+g}H{m + s_ * (m - 20)}Q{m + s_ * (m + g)} {h+g} {m + s_ * (m + g)} {h - 20}V20Q{m + s_ * (m + g)} {-g} {m + s_ * (m - 20)} {-g}H{m}"
    RG = tint.smooth([HUE[c][0] for c in ("sk", "vi", "pk", "am", "pk", "vi", "sk")], 97); N = 32   # 한 바퀴 이어지는 색띠를 잘게 나눠 그린다. 오른쪽 반 바퀴 = 0→48, 왼쪽 = 96→48
    dash = lambda g, x, u, v, st: f'<path d="{P(g, x)}" pathLength="100" stroke-dasharray="{(v-u)*100:.2f} 200" stroke-dashoffset="{-u*100:.2f}" {st}/>'
    def ln(g, sw, op):
        """색은 넓게 칠하고(마디끼리 겹침) 모양은 한 획으로 오려 낸다. 마디의 이음매가 보이지 않는다."""
        k = f"rg{round(b*100)}-{g}-{round(sw*10)}-{round(o*100)}"; cut_ = "".join(dash(g, x, a, b, f'stroke="#fff" stroke-width="{sw}"') for x in (1, -1))
        ink = "".join(dash(g, x, i / N, min(1, (i + 1.6) / N), f'stroke="{RG[round((i + .5) / N * 48) if x > 0 else 96 - round((i + .5) / N * 48)]}" stroke-width="24"') for x in (1, -1) for i in range(N))
        return f'<mask id="{k}" maskUnits="userSpaceOnUse" x="-20" y="-24" width="216" height="112"><g fill="none">{cut_}</g></mask><g mask="url(#{k})"><g opacity="{min(op, .99)}" fill="none">{ink}</g></g>'
    return col(f'<div class="sl gw cv-light" style="width: 192px; height: 112px; position: relative"><svg data-free aria-hidden="true" viewBox="-8 -24 192 112" width="192" height="112" style="position: absolute; inset: 0; overflow: visible">{ln(0, 9, .3 * o)}{ln(0, 2.5, o)}{ln(out, 3, .5) if out else ""}<circle cx="28" cy="32" r="12" fill="var(--p1)"/><rect x="48" y="16" width="88" height="32" rx="14" fill="var(--p1)"/></svg></div>' + col(d_.b(t) + sub(desc), 0), 12, "min-width: 0")
def grid(xs): return row("".join(xs), 24, "align-items: flex-start")
d_ = d
def pane(t, new):
    """펼친 화면의 축소 그림. new=0이면 빛이 사이드바 밑까지, 1이면 종이 안에만."""
    w, h = 512, 320; bar = lambda x, y, k, c="line": f'<rect x="{x}" y="{y}" width="{k}" height="8" rx="4" fill="var(--{c})"/>'
    sd = "".join(bar(32, 36 + i * 28, k) for i, k in enumerate((56, 72, 64, 48))) + bar(32, 276, 56)
    mn = f'<rect x="{x0(new)}" y="104" width="256" height="32" rx="16" fill="none" stroke="var(--edge)"/>' + bar(x0(new) + 92, 72, 72, "on") + "".join(f'<circle cx="{x0(new) + 32 + i * 64}" cy="164" r="14" fill="var(--fill)"/>' for i in range(4)) + f'<rect x="{x0(new)}" y="196" width="256" height="40" rx="14" fill="var(--fill)"/>'
    g = lambda x, k: f'<div style="position: absolute; left: {x}px; bottom: {4 if new else 0}px; width: {k}px; height: {312 if new else 320}px; overflow: hidden; border-radius: {12 if new else 0}px">' + f'<div class="bl" style="--z: 24px">{lux.tag(k * 2, 624, 0, z=.5, cls="x", tm=2)}</div></div>'
    base = f'<rect width="{w}" height="{h}" fill="var(--fill)"/><rect x="140.500" y="4.500" width="367" height="311" rx="12" fill="var(--bg)" stroke="var(--line)"/>' if new else f'<rect x="4" y="4" width="132" height="312" rx="16" fill="var(--fill)"/>'
    s_ = lambda x: f'<svg data-free aria-hidden="true" viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="position: absolute; inset: 0">{x}</svg>'
    return col(f'<div data-free class="sl gw cv-light" aria-hidden="true" style="width: {w}px; height: {h}px; border-radius: 24px; background: var(--bg); position: relative; overflow: hidden; box-shadow: 0 0 0 1px var(--line)">{s_(base)}{g(140 if new else 0, 368 if new else w)}{s_(sd + mn)}</div>' + d_.b(t), 12)
def x0(new): return 196
def spec():
    b = d.b
    return d.doc("배경 빛", "화면은 흰 바탕 그대로 · 빛은 언제나 둘레만 탐",
      d.sec("고를 것 하나 · 빛의 색", col("".join(row(col(b(t) + sub(s_), 4, "width: 196px; flex: none") + wide("flow", dk, (5.5, 9, 12.5), **({"pal": 1} if p else {})), 24, "align-items: flex-start") for t, s_, p, dk in (("책의 색", "앱 아이콘 「열리는 책」의 띠 · 하늘 → 보라 → 분홍 → 살구", 0, 0), ("", "", 0, 1), ("자료의 색", "자료의 일곱 색 · 분홍 · 주황 · 초록 · 청록 · 하늘 · 남색 · 보라", 1, 0), ("", "어두운 화면은 자료의 색값 그대로 · 마루의 가는 띠까지", 1, 1))), 16), "모양은 모두 「가」 · 색만 다름 · 자료에는 밝은 화면이 없어 같은 색조를 깊게 내려 새로 만듦"),
      d.sec("고를 것 둘 · 빛의 모양", col("".join(row(col(b(t) + sub(s_), 4, "width: 196px; flex: none") + wide(k, dk, (5.5, 9, 12.5), **({"pal": 1} if p else {})), 24, "align-items: flex-start") for t, s_, k, dk, p in (("가 · 흘러 다니는 봉우리", "추천 · 봉우리 셋이 서로 다른 빠르기로 옆으로 흐름 · 만나면 합쳐지고 멀어지면 갈라짐", "flow", 0, 0), ("", "", "flow", 1, 0), ("나 · 자료의 언덕", "언덕 하나가 가운데에서 숨 쉼 · 책의 색", "voice", 0, 0), ("", "", "voice", 1, 0), ("나 · 자료의 색", "자료를 가장 가까이 따른 짝", "voice", 0, 1), ("", "", "voice", 1, 1))), 16), "왼쪽부터 3.5초 간격 · 봉우리의 움직임만 다름 · 「나」는 두 색 모두"),
      d.sec("색과 짜임", d.table(("", ""), [
        (b("한 덩어리"), "색마다 제 자리와 제 봉우리를 두지 않음 · 옅고 높은 안개 아래 색으로 채운 몸 하나 · 바닥으로 갈수록 짙음 · 마루는 부드러운 경계로만"),
        (b("색"), "책의 색과 자료의 색 두 벌 · 옆으로 천천히 흐름 · 아이콘 · 스플래시 · 메인 홈의 멈춘 그림은 고를 때까지 책의 색"),
        (b("밝기"), "흰 바탕에는 한 단계 깊은 색 · 형광처럼 밝은 색은 쓰지 않음 · 어두운 화면은 가라앉은 색 안개와 옅은 마루"),
        (b("섞는 법"), "빛의 세기에서 섞어 사이 색이 탁해지지 않음 · 테두리 빛은 OKLab으로 이은 고리"),
        (b("둘레를 탈 때"), "바닥의 빛이 끊기지 않고 그대로 양옆으로 옮겨 감")], "180px minmax(0, 1fr)")),
      d.sec("메인 홈에서 프로젝트로", grid([strip("쉴 때", "맨 아래에서만 일렁임", tm=9), strip("0.1초", "누른 자리에서 먼저 솟음", **rise(.06, ba=.75, bx=.3, bw=.2)), strip("0.25초", "양옆을 타고 오름", **rise(.3)), strip("0.45초", "위 모서리를 돌아 모임", **rise(.62)), strip("0.7초", "만나서 사라짐 · 프로젝트 홈에는 빛 없음", **rise(.86))])),
      d.sec("스크롤", grid([strip("천천히 읽을 때", "빛 없음"), strip("내릴 때", "아래에서 일어남", **roll(.3)), strip("빠르게 내릴 때", "속도만큼 양옆을 기어오름", **roll(1)), strip("올릴 때", "위에서 일어남", **roll(.4, top=True)), strip("어두운 화면", "같은 짜임의 짙은 색", 1, **roll(1))])),
      d.sec("블록을 놓을 때", grid([block("닿는 순간", "손가락에 가까운 변에서 시작", 0, .22), block("0.1초", "테두리를 양쪽으로 돎", 0, .62), block("0.24초", "반대편에서 만남", 0, 1), block("0.35초", "같은 모양으로 한 번 튕김", 0, 1, 9), block("0.72초", "꺼짐", 0, 1, 0, .25)]), "「이 자리에 떨어졌음」의 표시 · 화면은 16쪽"),
      d.sec("펼친 화면에서", row(pane("앞의 안 · 빛이 화면 전체를 지남", 0) + pane("지금 안 · 빛은 종이의 둘레만", 1), 32, "align-items: flex-start"), "바닥은 옅은 회색 한 장 · 사이드바의 글은 바닥 위 · 본문만 흰 종이 · 빛은 종이의 둘레만 타고 사이드바에는 닿지 않음"),
      d.sec("쓰는 자리", d.table(("자리", "언제", "빛"), [
        (b("메인 홈"), "검색 · 새로 만들기가 있는 첫 화면", "맨 아래에서 일렁임 · 프로젝트를 누르면 양옆을 타고 올라 위에서 사라짐 · 뒤로 가면 거꾸로 내려옴"),
        (b("검색"), "메인 홈의 입력란을 누를 때", "아래의 빛이 가라앉고 입력란의 테두리를 한 바퀴 돌고 꺼짐 · 닫으면 다시 고임"),
        (b("스크롤"), "원고 · 긴 목록을 빠르게 넘길 때", "내리면 아래, 올리면 위에서 · 멈추면 온 길로 돌아감"),
        (b("진행 중"), "웹 연결 · 웹에서 편집하는 동안", "연결 중에는 훑음 · 편집 중에는 낮게 머묾"),
        (b("그 밖의 화면"), "프로젝트 홈 · 위키 · 관계도 · 설정", "빛 없음")], "180px 320px minmax(0, 1fr)")),
      d.sec("값", d.table(("", ""), [
        (b("진입"), "화면 내용은 0.35초 안에 자리 잡음 · 빛은 0.7초에 걸쳐 뒤따라 사라짐 · 그동안에도 모든 것을 누를 수 있음"),
        (b("뒤로"), "왼쪽 끝에서 미는 만큼 빛이 내려옴 · 화면 폭의 35%를 넘기거나 던지면 돌아감 · 놓으면 제자리"),
        (b("스크롤의 세기"), "초당 1,900dp에서 가장 밝음 · 켜질 때 0.1초, 꺼질 때 0.6초"),
        (b("스크롤의 손맛"), "손가락에서 먼 블록일수록 최대 7dp 늦게 따라옴 · 끝에 닿으면 글이 2%쯤 늘어났다 돌아옴"),
        (b("놓을 때"), "0.24초에 테두리를 한 바퀴 · 16dp 바깥으로 한 번 튕기고 0.72초에 꺼짐 · 던진 속도만큼 진함")], "180px minmax(0, 1fr)")),
      d.sec("지키는 것", d.table(("", ""), [
        (b("바탕"), "흰 바탕 · 어두운 화면은 검은 바탕 · 빛이 바탕을 대신하지 않음"),
        (b("글자 대비"), f"글이 놓이는 곳에서는 빛을 밝게 {CAP[0]*100:.0f}%, 어둡게 {CAP[1]*100:.0f}%로 줄임(자료의 색은 {CAPR[0]*100:.0f}% · {CAPR[1]*100:.0f}%) · 웹 연결의 아래 줄은 본문 색 글만 두고 어둡게 {FOOT[1]*100:.0f}%(자료의 색은 {CAPR[3]*100:.0f}%) · 실제로 그린 화소로 재어 모든 글자 4.5:1 이상"),
        (b("놓을 때의 예외"), "1초 안에 꺼지는 테두리 빛은 가장 짙은 순간에도 3:1 이상"),
        (b("글과 버튼"), "빛은 언제나 글과 버튼의 뒤"),
        (b("사이드바"), "빛이 지나가지 않음 · 사이드 보기도 같음"),
        (b("글자 입력 중"), "빛 없음"),
        (b("동작 줄이기"), "일렁임 · 오르기 · 튕김 없음 · 멈춘 빛이 켜지고 꺼지기만"),
        (b("도중에 바뀔 때"), "지금 자리에서 이어짐"),
        (b("알림 역할"), "빛만으로 상태를 알리지 않음 · 글이 항상 함께")], "180px minmax(0, 1fr)")),
      d.sec("앱에서", d.table(("", ""), [
        (b("안드로이드 13 이상"), "AGSL 셰이더 한 장 · 시안과 같은 식"),
        (b("안드로이드 10 – 12"), "같은 식으로 미리 그린 그림 몇 장을 이어 넘김"),
        (b("스크롤"), "OverscrollEffect가 이동량과 던진 속도를 넘겨줌 · 끝의 늘어짐은 안드로이드 기본 동작"),
        (b("배터리"), "쉴 때는 초당 30장까지 · 화면이 가려지거나 절전 모드면 멈춤"),
        (b("확인할 것"), "Z 폴드8에서의 끊김과 배터리 · 아직 재지 않음")], "180px minmax(0, 1fr)")),
      d.sec("고르면 바꿀 규칙", para("지금의 움직임 규칙에는 「쉬지 않고 움직이는 장식 없음 · 진행 중 표시만」과 「눈에 보이는 튕김 없음」이 있음. 메인 홈의 빛을 고르면 「메인 홈 아래의 빛은 예외」를, 놓을 때의 테두리 빛을 고르면 「내려앉는 순간은 예외」를 더함.", "font-size: 15px; line-height: 24px")))
def boards(SP, C, O):
    def pair(p, t, f, css, code, st, z=C): return [(f"glow/{'Ref' if r else ''}{p}{'Dark' if k else ''}", f"{t} · {'자료의 색' if r else '책의 색'} · {'어둡게' if k else '밝게'}", S(f), dict(css=sep.LINE + css + GCSS, js=code.replace("\nstate = ", "\npal = 1;\nstate = ", 1) if r else code, stills=st(k), dark=bool(k), root="sl gw rf" if r else "sl gw"), z) for k in (0, 1) for r in (0, 1)]
    from anim import light as li
    return [("", [("glow/Rule", "배경 빛의 규칙", spec, dict(css=sep.LINE + GCSS), None)]), *li.BOARDS,
      ("진행 중  (▶ 재생 후 연결을 누름)", pair("Edge", "웹 연결", c_link, mo.CSS + mo.TCSS, EJS, lambda k: [BST(k, ec="s1"), BST(k, ec="s2"), BST(k, ec="s0")]))]
