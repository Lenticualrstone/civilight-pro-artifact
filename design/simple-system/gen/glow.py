"""배경 빛 시안. 소리가 아니라 「보냄 · 머묾 · 진행 · 이동」이 빛을 움직인다. 모양의 생각은 Voice Glow(MIT, Jakub Antalik)에서 얻고 코드는 새로 썼다.
빛은 색 얼룩의 자리 · 크기 · 투명도만 바꾼다. 멈춘 모습이 곧 기본 모습이라 검사와 「동작 줄이기」에서도 빈 화면이 되지 않는다."""
import itertools
from lib import *; from lib import tag; import lib, screens as s, motion as mo, sep, spec as d
rbtn, on = mo.rbtn, mo.on
# 색 다섯: 보라 · 분홍 · 호박 · 하늘 · 초록 (밝게, 어둡게)
HUE = {"vi": ("#A592F5", "#5A48C4"), "pk": ("#F5A3D3", "#93397F"), "am": ("#FFC98A", "#85511F"), "sk": ("#86D2F2", "#1D6A88"), "gr": ("#95E0BC", "#1E6B50")}
SET = {"all": ("vi", "pk", "am", "sk", "gr"), 1: ("vi", "pk", "vi", "sk", "pk"), 2: ("sk", "gr", "vi", "sk", "gr")}   # 하늬 = 보라 · 분홍, 무진 = 하늘 · 초록
OVER = (.28, .44)   # 본문 위로 번지는 빛의 가장 짙은 값 (밝게, 어둡게)
rgb = lambda h: [int(h[i:i+2], 16) for i in (1, 3, 5)]; hx = lambda c: "#" + "".join(f"{round(x):02x}" for x in c)
def mixes(m, base):
    """빛 색들과 바탕이 섞일 수 있는 색을 촘촘히 뽑는다."""
    P = [rgb(c[m]) for c in HUE.values()] + [rgb(base)]
    for a, b, c in itertools.combinations(P, 3):
        for i in range(5):
            for j in range(5 - i): yield [(a[k]*i + b[k]*j + c[k]*(4-i-j)) / 4 for k in range(3)]
def check():
    low = {}
    for m, n in ((0, "밝게"), (1, "어둡게")):
        g = [hx(c) for c in mixes(m, sep.GROUND[m])]; low[f"빛 위의 글자 · {n}"] = min(ratio(V["on"][m], c) for c in g)
        w = 99
        # 빛은 종이와 글 사이에 있다. 말풍선은 불투명해 그대로고, 종이에 바로 놓이는 이름 · 지침만 빛 위에 선다
        for c in mixes(m, sep.GROUND[m]):
            bg = hx([(y*z/255 if m == 0 else 255 - (255-y)*(255-z)/255)*OVER[m] + y*(1-OVER[m]) for y, z in zip(rgb(sep.CARD[m]), c)])
            w = min([w] + [ratio(fg, bg) for fg in (V["on"][m], V["sub"][m], *(q[m] for q in sep.NAME.values()))])
        low[f"빛이 번진 종이 · {n}"] = w
    assert min(low.values()) >= 4.5, low
    return low
LOW = check()
VARS = "".join("&.cv-" + n + "{" + "".join(f"--{k}:{c[m]};" for k, c in HUE.items()) + "}" for m, n in enumerate(("light", "dark")))
GCSS = """@keyframes d1{to{transform:translate(70px,40px) scale(1.18)}}@keyframes d2{to{transform:translate(-80px,30px) scale(.88)}}@keyframes d3{to{transform:translate(50px,-60px) scale(1.12)}}
@property --ang{syntax:"<angle>";inherits:false;initial-value:40deg}@keyframes round{to{--ang:400deg}}
""" + ".gw{" + VARS + """
.gl{position:absolute;overflow:hidden;pointer-events:none}.gl i{position:absolute;display:block;border-radius:50%}
.lo{background:radial-gradient(closest-side,var(--c),color-mix(in srgb,var(--c) 55%,transparent) 45%,transparent)}
.d1{animation:d1 11s ease-in-out infinite alternate}.d2{animation:d2 13s ease-in-out infinite alternate}.d3{animation:d3 17s ease-in-out infinite alternate}
.mn0>*:not(.gl,.eg),nav{position:relative}nav{background:var(--gd)!important}&.cv-light{--gd:#F0F0F0}&.cv-dark{--gd:#1A1A1A}
.onl,.onl *{color:var(--on)!important}
.ttl>span:first-child{background:var(--card)!important}
/* 보낼 때 */
.rise{left:0;right:0;bottom:0;height:300px;transform:translateY(45%);opacity:0;transition:transform calc(1400ms*var(--k)) cubic-bezier(.3,0,.2,1),opacity calc(1100ms*var(--k)) ease-in}
.rise.up{transform:none;opacity:1;transition:transform calc(520ms*var(--k)) cubic-bezier(.16,1,.3,1),opacity calc(180ms*var(--k)) linear}
.arc{left:-18%;width:136%;height:560px;top:132px;background:radial-gradient(closest-side,transparent 88%,var(--hot) 95.5%,transparent 100%);opacity:.9}
&.cv-light{--hot:#FFFFFF;--bl:multiply}&.cv-dark{--hot:#FFFFFFB0;--bl:screen}
.spill{mix-blend-mode:var(--bl);-webkit-mask:linear-gradient(transparent,#000000 90%);mask:linear-gradient(transparent,#000000 90%)}.spill{bottom:-116px}&.cv-light .spill.up{opacity:""" + str(OVER[0]) + """}&.cv-dark .spill.up{opacity:""" + str(OVER[1]) + """}.bd{position:relative}.bd>*:not(.gl){position:relative}
/* 가장자리 */
.eg{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity calc(600ms*var(--k)) linear;z-index:3}.g1 .eg,.g2 .eg{opacity:1}
.eg i{position:absolute;inset:0;border-radius:28px;border:3px solid transparent;background:conic-gradient(from var(--ang),var(--vi),var(--pk),var(--am),var(--gr),var(--sk),var(--vi)) border-box;animation:round 9s linear infinite;-webkit-mask:linear-gradient(#000,#000) padding-box,linear-gradient(#000,#000) border-box;-webkit-mask-composite:xor;mask:linear-gradient(#000,#000) padding-box exclude,linear-gradient(#000,#000) border-box}
.eg b{position:absolute;inset:0;filter:blur(10px);opacity:.9}.eg b i{border-width:20px}.eg.bk{z-index:auto}
.g1 .eg i{background:conic-gradient(from var(--ang),transparent 0 30%,var(--vi) 48%,var(--pk) 62%,var(--am) 76%,var(--sk) 92%,transparent) border-box;animation-duration:1.8s}
/* 장 이동 */
.nx{position:absolute;inset:0;display:flex;clip-path:circle(0px at 150px 32px);transition:clip-path calc(850ms*var(--k)) cubic-bezier(.45,0,.35,1)}.c1 .nx{clip-path:circle(960px at 150px 32px)}.cm .nx{clip-path:circle(430px at 150px 32px)}
.wv{left:150px;top:32px;width:0;height:0;overflow:visible;z-index:2}.wv i{left:-1160px;top:-1160px;width:2320px;height:2320px;transform:scale(0);opacity:1;background:conic-gradient(from 90deg,var(--vi),var(--pk) 6%,var(--am) 11%,var(--pk) 16%,var(--vi) 21%,var(--sk) 25%,var(--sk));-webkit-mask:radial-gradient(closest-side,transparent 66%,#000 82.700%,transparent 100%);mask:radial-gradient(closest-side,transparent 66%,#000 82.700%,transparent 100%);transition:transform calc(850ms*var(--k)) cubic-bezier(.45,0,.35,1)}
.c1 .wv i{transform:scale(1)}.cm .wv i{transform:scale(.448)}
.mn{transform-origin:24px 0;transform:scale(.92);opacity:0;visibility:hidden;transition:transform var(--out) var(--e),opacity var(--out) linear,visibility 0s var(--out)}.n1 .mn{transform:none;opacity:1;visibility:visible;transition:transform var(--fast) var(--sf),opacity var(--out) linear,visibility 0s}
&.rm .lo,&.rm .eg i{animation:none}&.rm .wv{display:none}&.rm .rise{transform:none}&.rm .nx{transition:opacity .1s linear!important}
}
@media (prefers-reduced-motion:reduce){.gw .lo,.gw .eg i{animation:none}.gw .wv{display:none}.gw .rise{transform:none}}
"""
def lo(c, x, y, w, h, m, a=1): return f'<i class="lo {m}" style="--c: var(--{c}); left: {x}px; top: {y}px; width: {w}px; height: {h}px; opacity: {a}"></i>'
def aurora(W, H, top=0):
    """홈의 빛. 위쪽이 짙고 아래로 갈수록 옅다."""
    k = W / 475; q = lambda c, x, y, w, h, m, a=1: lo(c, round(x*k), y, round(w*k), h, m, a)
    return f'<div data-free class="gl" aria-hidden="true" style="inset: 0">' + q("vi", -150, -190, 460, 460, "d1") + q("pk", 110, -210, 400, 420, "d2") + q("sk", 270, -90, 380, 440, "d3") + q("am", -120, 170, 340, 360, "d2", .8) + q("gr", 250, 330, 360, 420, "d1", .8) + q("vi", -160, 470, 380, 420, "d3", .7) + "</div>"
def own_light(W, a, b): return '<div data-free class="gl" aria-hidden="true" style="left: 0; right: 0; top: 0; height: 420px">' + lo(a, -140, -230, 460, 460, "d1") + lo(b, 150, -260, 460, 460, "d2") + lo(a, 200, -60, 340, 320, "d3", .5) + "</div>"
def rise(who, var, spill=False):
    c = SET[who]; L = "".join(lo(c[i], x, y, w, h, f"d{i % 3 + 1}") for i, (x, y, w, h) in enumerate(((-90, 70, 260, 420), (40, 30, 230, 460), (150, 0, 220, 480), (240, 40, 240, 460), (340, 80, 240, 420))))
    return f'<div data-free class="gl rise {"spill " if spill else ""}{{{{{var}}}}}" aria-hidden="true">{L}{"" if spill else """<i class="arc"></i>"""}</div>'
TG = lambda: f'<div style="flex: none; padding: 0 16px 8px">{mo.toggles()}</div>'
def put(x, light): return re.sub(r'(<main class="mn0"[^>]*>)', lambda m: m[1] + light, x, count=1)
def S(f): return sep.on(f)
# ── 홈 · 인물 ────────────────────────────────────────────
def lit(x): return re.sub(r'(class=")(bar)"', r'\1\2 onl"', x)
def c_home(): return put(lit(s.c_over()).replace('color: var(--sub)">안개 바다', 'color: var(--on)">안개 바다'), aurora(475, 751))
def o_home():
    x = lit(s.o_overview()).replace('color: var(--sub)">안개 바다', 'color: var(--on)">안개 바다')
    return aurora(932, 704) + x
def c_person(): return put(lit(s.c_wiki()).replace('color: var(--sub); ">인물</span>', 'color: var(--on); ">인물</span>'), own_light(475, "vi", "pk"))
STILL = "class Component extends DCLogic {\nrenderVals() { return { theme: (THEME) + ' mv' }; }\n}"
# ── 보낼 때 ──────────────────────────────────────────────
DR = [(1, "그럼 누구 거지?"), (2, "이 배에 우리 말고 누가 또 있지?"), (1, "등을 꺼 볼게요."), (2, "안 돼. 끄면 돌아올 길이 없어.")]
def c_send():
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
    x = re.sub(r'(<div class="bd"[^>]*>)', lambda q: q[1] + rise(1, "ga", True) + rise(2, "gb", True), x, count=1)
    return put(x, rise(1, "ga") + rise(2, "gb"))
SCSS = mo.WCSS + ".w1{--fc:var(--p1)}.w2{--fc:var(--p2)}.sd.off{background:var(--fill)!important;color:var(--sub)!important}.r1{box-shadow:0 0 0 2px var(--bg),0 0 0 4px var(--accent)}\n"
SJS = "class Component extends DCLogic {\nstate = { who: 1, log: [], up: 0, draft: 'D0' };\n".replace("D0", DR[0][1]) + mo.BASEJS + """
renderVals() {
const D = DRAFTS, s = this.state, v = this.common(), n = s.who === 1 ? '하늬' : '무진';
[0, 1, 2, 3].forEach(i => { const l = s.log[i], w = l && l[0] === 2 ? '무진' : '하늬'; v['c' + i] = l ? 'in' : ''; v['k' + i] = 'w' + (l ? l[0] : 1); v['x' + i] = l ? l[1] : '…'; v['n' + i] = w; v['f' + i] = w[0]; });
v.ga = s.up === 1 ? 'up' : ''; v.gb = s.up === 2 ? 'up' : ''; v.r1 = s.who === 1 ? 'r1' : 'r0'; v.r2 = s.who === 2 ? 'r1' : 'r0';
v.ph = n + '의 대사'; v.wa = s.who === 1 ? '지금 화자 하늬' : '화자를 하늬로 전환'; v.wb = s.who === 2 ? '지금 화자 무진' : '화자를 무진으로 전환'; v.draft = s.draft; v.sd = s.draft ? '' : 'off';
v.type = e => this.setState({ draft: e.target.value }); v.who1 = () => this.setState({ who: 1 }); v.who2 = () => this.setState({ who: 2 });
v.send = () => { const t = s.draft.trim(), m = s.log.length, w = s.who; this.stop(); if (m >= 4) { this.setState({ log: [], up: 0, who: 1, draft: D[0][1] }); return; }
 if (!t) return; this.setState({ log: s.log.concat([[w, t]]), up: w, draft: '' });
 this.tick(620, () => this.setState({ up: 0 })); this.tick(900, () => { const k = D[(m + 1) % 4]; if (!this.state.draft) this.setState({ who: k[0], draft: k[1] }); }); };
return v; }
}""".replace("DRAFTS", json.dumps(DR, ensure_ascii=False))
def th(dk): return "cv-dark mv" if dk else "cv-light mv"
def sst(dk, n=0, up=0, who=1, draft=DR[0][1]):
    v = dict(theme=th(dk), tS="", tSP="false", tR="", tRP="false", ga="up" if up == 1 else "", gb="up" if up == 2 else "", r1="r1" if who == 1 else "r0", r2="r1" if who == 2 else "r0", ph=("하늬" if who == 1 else "무진") + "의 대사", wa="지금 화자 하늬" if who == 1 else "화자를 하늬로 전환", wb="지금 화자 무진" if who == 2 else "화자를 무진으로 전환", draft=draft, sd="" if draft else "off")
    
    for i, (w, t) in enumerate(DR): v.update({f"c{i}": "in" if i < n else "", f"k{i}": f"w{w}", f"x{i}": t, f"n{i}": "하늬" if w == 1 else "무진", f"f{i}": "하" if w == 1 else "무"})
    return v
# ── 진행 · 웹 연결 ───────────────────────────────────────
def c_edge():
    st = lambda i, a, b: f'<span class="t t{i}" style="justify-content: flex-start"><span style="display: flex; flex-direction: column"><span style="font-size: 15px; line-height: 22px; font-weight: 600">{a}</span>{sub(b, 'color: var(--on)')}</span></span>'
    foot = f'<footer class="{{{{ec}}}}" style="flex: none; padding: 16px 24px; display: flex; align-items: center; gap: 12px"><span class="{{{{ec}}}}" style="flex: 1 1 0; display: grid">{st(0, "웹에 연결", "이 화면을 웹에서 편집")}{st(1, "연결하는 중", "휴대폰과 같은 와이파이")}{st(2, "웹에서 편집 중", "여기서는 읽기만")}</span>' + mo.morph("ec", "next", [("", "연결"), ("", "취소"), ("", "연결 끊기")], "background: var(--on); color: var(--inv)") + "</footer>"
    return f'<div class="{{{{gc}}}}" style="display: flex; width: 100%; height: 100%; position: relative">' + put(lit(s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기"), "cover/Overview") + TG() + s.body(col("".join(f() for f in s.LINES[3:]), 16), 24, st="justify-content: flex-end") + foot)), '<div data-free class="eg bk" aria-hidden="true"><b><i></i></b></div>') + '<div data-free="rim" class="eg" aria-hidden="true"><i></i></div></div>'
EJS = "class Component extends DCLogic {\nstate = { e: 0 };\n" + mo.BASEJS + """
renderVals() { const s = this.state, v = this.common(); v.ec = 's' + s.e; v.gc = 'g' + s.e;
v.next = () => { this.stop(); if (s.e) { this.setState({ e: 0 }); return; } this.setState({ e: 1 }); this.tick(2600, () => this.setState({ e: 2 })); };
return v; }
}"""
def est(dk, e): return dict(theme=th(dk), tS="", tSP="false", tR="", tRP="false", ec=f"s{e}", gc=f"g{e}")
# ── 장 이동 ──────────────────────────────────────────────
TWO = [lambda: s.scene("새벽 갑판. 안개가 난간을 넘어온다.", True), lambda: s.say("라온", "등불도 없이 여기까지 왔네."), lambda: s.say("하늬", "라온? 네가 어떻게 이 항로를 알아."), lambda: s.note("라온, 대답 대신 밧줄을 던진다."), lambda: s.say("라온", "일단 묶어. 설명은 안개가 걷히면 할게.")]
def c_wave():
    def scr(t, ls, anc=""): return s.main(s.cbar(t, s.saved() + icon("more", "더 보기"), "cover/Overview").replace('aria-label="장 목록"', f'aria-label="장 목록"{on("onClick", "menu")}{anc}') + TG() + s.body(col("".join(f() for f in ls), 16), 24, st="justify-content: flex-end") + s.composer(24), "background: inherit")
    mi = lambda i, t: rbtn(f"<span>{t}</span>", "display: flex; align-items: center; height: 48px; padding: 0 20px; width: 100%; box-sizing: border-box; font-size: 15px", fn=f"go{i}")
    menu = '<div class="mn" role="menu" style="position: absolute; z-index: 4; left: 56px; top: 64px; width: 232px; background: var(--menu); border-radius: 24px; padding: 8px 0; box-shadow: 0 4px 24px #0000002e">' + mi(0, "1장 · 첫 번째 등") + mi(1, "2장 · 젖은 발자국") + "</div>"
    g = "background: inherit"
    return f'<div class="{{{{wc}}}}" style="display: flex; width: 100%; height: 100%; position: relative; {g}">' + scr("1장 · 첫 번째 등", [s.LINES[0]] + s.LINES[2:], " data-anchor") + f'<div class="nx" style="{g}">' + scr("2장 · 젖은 발자국", TWO).replace('id="line"', 'id="line2"').replace('for="line"', 'for="line2"') + "</div>" + '<div data-free="pass" class="gl wv" aria-hidden="true"><i></i></div>' + menu + "</div>"
WJS = "class Component extends DCLogic {\nstate = { c: 0, m: 0 };\n" + mo.BASEJS + """
renderVals() { const s = this.state, v = this.common(); v.wc = 'c' + s.c + ' n' + s.m;
v.menu = () => this.setState({ m: 1 - s.m }); v.go0 = () => this.setState({ c: 0, m: 0 }); v.go1 = () => this.setState({ c: 1, m: 0 });
return v; }
}"""
def wst(dk, c): return dict(theme=th(dk), tS="", tSP="false", tR="", tRP="false", wc=c)
# ── 규격 ─────────────────────────────────────────────────
def spec():
    b = d.b
    return d.doc("배경 빛", "평소에는 단순한 화면 · 일이 일어나는 순간과 빈자리에만 색",
      d.sec("다섯 가지 자리", d.table(("자리", "언제", "어떻게", "색"), [
        (b("가 · 보낼 때"), "대사 · 지침 · 장면을 보내는 순간", "입력 막대 뒤에서 솟았다가 2초 안에 사라짐", "말한 인물의 색"),
        (b("나 · 홈"), "홈이 보이는 동안", "제목 뒤와 카드 사이에서 천천히 흐름", "다섯 색 모두"),
        (b("다 · 인물 페이지"), "페이지가 보이는 동안", "얼굴과 이름 뒤에만 옅게", "그 인물의 색"),
        (b("라 · 진행 중"), "웹 연결 · 웹에서 편집하는 동안", "연결 중에는 빛이 가장자리를 돌고, 편집 중에는 테두리로 머묾", "다섯 색 모두"),
        (b("마 · 장 이동"), "장을 바꾸는 순간", "누른 자리에서 물결이 번지며 다음 장이 드러남 · 0.85초", "다섯 색 모두")], "180px 240px minmax(0, 1fr) 160px")),
      d.sec("색 다섯", '<div style="display: flex; gap: 12px">' + "".join(col(f'<span style="display: block; height: 72px; border-radius: 20px; background: linear-gradient(90deg, {a} 50%, {z} 50%)"></span>' + sub(f"{t} · {a} · {z}"), 8, "flex: 1 1 0") for t, (a, z) in zip(("보라", "분홍", "호박", "하늘", "초록"), HUE.values())) + "</div>", "왼쪽 밝게 · 오른쪽 어둡게"),
      d.sec("지키는 것", d.table(("", ""), [
        (b("글자 입력 중"), "빛 없음 · 보낸 뒤에만"),
        (b("글자 대비"), "막대 위의 글자는 본문 글자색만 · 종이 위의 이름 · 지침까지 잰 가장 낮은 곳 밝게 " + f"{min(v for k, v in LOW.items() if '밝게' in k):.1f}:1, 어둡게 {min(v for k, v in LOW.items() if '어둡게' in k):.1f}:1"),
        (b("이웃의 자리"), "빛은 버튼 · 말풍선 · 글의 뒤에만 · 어떤 요소도 밀거나 덮지 않음"),
        (b("동작 줄이기"), "흐름 · 물결 없음 · 멈춘 색만"),
        (b("연달아 보낼 때"), "처음부터 다시 솟지 않고 지금 높이에서 이어짐"),
        (b("알림 역할"), "빛만으로 상태를 알리지 않음 · 글이 항상 함께")], "220px minmax(0, 1fr)")),
      d.sec("앱에서", d.table(("", ""), [
        (b("안드로이드 13 이상"), "AGSL 셰이더 한 장으로 얼룩과 곡선을 그림"),
        (b("안드로이드 10 – 12"), "같은 색의 그러데이션 얼룩 · 자리와 투명도만 움직임"),
        (b("배터리"), "홈의 흐름은 초당 30장까지 · 화면이 가려지거나 절전 모드면 멈춤"),
        (b("확인할 것"), "Z 폴드8에서의 끊김과 배터리 · 아직 재지 않음")], "220px minmax(0, 1fr)")),
      d.sec("고르면 바꿀 규칙", para("지금의 움직임 규칙에는 「쉬지 않고 움직이는 장식 없음 · 진행 중 표시만」이 있음. 나와 다를 고르면 「홈과 인물 페이지의 배경 빛은 예외」를 더함. 가 · 라 · 마는 지금 규칙 안에 있음.", "font-size: 15px; line-height: 24px")))
def boards(SP, C, O):
    def pair(p, t, f, css, js, st, z=C, root="sf gw"): return [(f"glow/{p}{'Dark' if k else ''}", f"{t} · {'어둡게' if k else '밝게'}", S(f), dict(css=sep.FACE + css + GCSS, js=js, stills=st(k), dark=bool(k), root=root), z) for k in (0, 1)]
    one = lambda k: [dict(theme=th(k))]
    return [("", [SP("glow/Rule", "배경 빛의 규칙", spec)]),
      ("가 · 보낼 때  (▶ 재생 후 보내기를 누름)", pair("Send", "보낼 때", c_send, SCSS, SJS, lambda k: [sst(k, 1, 1, 1, ""), sst(k, 2, 2, 2, ""), sst(k)])),
      ("나 · 홈", pair("Home", "홈", c_home, mo.CSS, STILL, one) + pair("OHome", "홈, 펼친 화면", o_home, mo.CSS, STILL, one, O)),
      ("다 · 인물 페이지", pair("Person", "인물 페이지", c_person, mo.CSS, STILL, one)),
      ("라 · 진행 중  (▶ 재생 후 연결을 누름)", pair("Edge", "웹 연결", c_edge, mo.CSS + mo.TCSS, EJS, lambda k: [est(k, 1), est(k, 2), est(k, 0)])),
      ("마 · 장 이동  (▶ 재생 후 장 제목을 누름)", pair("Wave", "장 이동", c_wave, mo.CSS + mo.TCSS, WJS, lambda k: [wst(k, "cm n0"), wst(k, "c0 n1"), wst(k, "c1 n0")]))]
