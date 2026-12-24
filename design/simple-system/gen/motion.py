"""움직임: 규칙 한 장 + 눌러 보는 시안 세 장. 값은 앱(Compose)에 그대로 옮길 수 있는 스프링과 시간만 쓴다."""
import math
from lib import *; from screens import *; import spec as d
K = {"fast": (.9, 1400, 200), "base": (.9, 700, 300), "slow": (.9, 300, 450)}   # 감쇠, 강성, 화면에서 재생할 길이(ms)
def pos(z, k, t):
    w = math.sqrt(k); wd = w * math.sqrt(1 - z*z); return 1 - math.exp(-z*w*t) * (math.cos(wd*t) + z*w/wd*math.sin(wd*t))
def lin(n):
    z, k, ms = K[n]; N = 24; return "linear(" + ",".join(f"{pos(z, k, ms/1000*i/N):.4f}" if 0 < i < N else str(i // N) for i in range(N+1)) + ")"
CSS = f"""
.mv{{--k:1;--fast:calc({K['fast'][2]}ms*var(--k));--base:calc({K['base'][2]}ms*var(--k));--slow:calc({K['slow'][2]}ms*var(--k));--in:calc(150ms*var(--k));--lap:calc(50ms*var(--k));--out:calc(100ms*var(--k));--sf:{lin('fast')};--sb:{lin('base')};--ss:{lin('slow')};--e:cubic-bezier(.2,0,0,1)}}
.mv.slowmo{{--k:4}}
.mv button{{-webkit-tap-highlight-color:transparent;touch-action:manipulation}}
:where(.mv button){{padding:0;background:none;color:inherit}}
/* 늘고 주는 부품: 지금 내용만 자리를 차지하고 나머지는 위에 겹쳐 둔다. 폭은 아래 스크립트가 앞뒤를 재서 움직인다 */
.mb{{position:relative;overflow:hidden;box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;transition:background-color var(--in) var(--e),color var(--in) var(--e)}}
.t{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;flex:none;white-space:nowrap;opacity:0;visibility:hidden;transition:opacity var(--out) linear,visibility 0s var(--out)}}
.s0>.t0,.s1>.t1,.s2>.t2{{position:relative;inset:auto;opacity:1;visibility:visible;transition:opacity var(--in) linear var(--lap),visibility 0s}}
.spin{{animation:spin 1s linear infinite;transform-origin:50% 50%}}@keyframes spin{{to{{transform:rotate(360deg)}}}}
.mv.rm *,.mv.rm{{transition-duration:.1s!important;transition-delay:0s!important;transition-property:opacity,color,background-color!important}}.rm .spin{{animation-duration:3s}}
@media (prefers-reduced-motion:reduce){{.mv *{{transition-duration:.1s!important;transition-delay:0s!important;transition-property:opacity,color,background-color!important}}}}
"""
def on(ev, fn): return f' {ev}="{{{{{fn}}}}}"'
def seg(n, inner, st=""): return f'<span class="t t{n}" style="{st}">{inner}</span>'
def morph(var, fn, labels, st):
    """글이 바뀌면 폭이 따라가는 버튼. labels = [(아이콘 그림 또는 '', 글)]"""
    def lab(ic, t): return f'<span style="display: inline-flex; align-items: center; gap: 8px; {pad(24, ic)}">{ic}<span>{t}</span></span>'
    return f'<button type="button" class="mb {{{{{var}}}}}"{on("onClick", fn)} style="{B}height: 48px; border-radius: 24px; font-size: 15px; font-weight: 600; flex: none; {st}" data-morph>' + "".join(f'<span class="t t{i}">{lab(*x)}</span>' for i, x in enumerate(labels)) + "</button>"
def rbtn(inner, st, label="", fn="", cls=""):   # cls가 있으면 색을 클래스가 움직이게 둔다
    return f'<button type="button"' + (f' class="{cls}"' if cls else "") + (f' aria-label="{label}"' if label else "") + (on("onClick", fn) if fn else "") + f' style="{B}{st}">{inner}</button>'
IB = "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; border-radius: 24px; flex: none; "
SPIN = '<svg class="spin" aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" style="flex: none; display: block"><path d="M12 4a8 8 0 1 1-8 8"/></svg>'

# ── 1 버튼 ───────────────────────────────────────────────
BCSS = CSS + """
.ch{transition:padding var(--fast) var(--sf),background-color var(--in) var(--e),color var(--in) var(--e)}
.ck{width:0;margin-right:0;opacity:0;overflow:hidden;flex:none;transition:width var(--base) var(--sb),margin-right var(--base) var(--sb),opacity var(--in) linear}
.g .ch{background:var(--fill);color:var(--on);padding:0 20px}
.c0 .ch0,.c1 .ch1,.c2 .ch2{background:var(--on);color:var(--inv);padding:0 20px 0 16px}
.c0 .ch0 .ck,.c1 .ch1 .ck,.c2 .ch2 .ck{width:20px;margin-right:8px;opacity:1}
.g .ch.dn,.g .ch:active{padding-left:26px;padding-right:26px}
.g .ch.dn+.ch,.g .ch:active+.ch,.g .ch:has(+.dn),.g .ch:has(+.ch:active){padding-left:14px;padding-right:14px}
.fab{width:56px;height:56px;border-radius:28px;background:var(--on);color:var(--inv);transition:width var(--base) var(--sb),height var(--base) var(--sb),background-color var(--in) var(--e),color var(--in) var(--e),box-shadow var(--in) var(--e)}
.f1 .fab{width:232px;height:216px;background:var(--menu);color:var(--on);box-shadow:0 4px 24px #0000002e}
.fab .ls{opacity:0;visibility:hidden;transition:opacity var(--out) linear,visibility 0s var(--out)}.f1 .fab .ls{opacity:1;visibility:visible;transition:opacity var(--in) linear var(--lap),visibility 0s}
.fab .pl{transition:transform var(--base) var(--sb)}.f1 .fab .pl{transform:rotate(45deg)}
.sr{width:48px;background:transparent;transition:width var(--base) var(--sb),background-color var(--in) var(--e)}.q1 .sr{width:360px;background:var(--fill)}
.sr .in{opacity:0;visibility:hidden;transition:opacity var(--out) linear,visibility 0s var(--out)}.q1 .sr .in{opacity:1;visibility:visible;transition:opacity var(--in) linear var(--lap),visibility 0s}
.lk .t{left:48px;right:auto}.lk.s1>.t1,.lk.s2>.t2{left:auto}.lk.s1,.lk.s2{background:var(--fill)}
.ics{position:relative;width:22px;height:22px;flex:none}.ics>*{position:absolute;inset:0;transition:opacity var(--in) linear}.l0 .ib,.l1 .ia{opacity:0}
.kn{transition:transform var(--fast) var(--sf),background-color var(--in) var(--e)}.tr{transition:background-color var(--in) var(--e),border-color var(--in) var(--e)}
.w1 .tr{background:var(--on)!important;border-color:var(--on)!important}.w1 .kn{transform:translateX(18px);background:var(--inv)!important}
.sw:active .kn{transform:scaleX(1.25)}.w1 .sw:active .kn{transform:translateX(16px) scaleX(1.25)}
.ts{transition:transform var(--base) var(--sb),opacity var(--in) linear,visibility 0s}.o0 .ts{transform:translateY(24px);opacity:0;visibility:hidden;transition:transform var(--in) var(--e),opacity var(--out) linear,visibility 0s var(--in)}
"""
BW, BH = 1200, 1392
def cell(t, when, inner, h=136, rule="", just="center"):
    return col(col(b2(t) + sub(when), 0) + f'<div style="height: {h}px; border-radius: 24px; background: var(--side); position: relative; display: flex; align-items: center; justify-content: {just}">{inner}</div>' + sub(rule), 12, "min-width: 0")
def b2(t): return f'<h2 style="margin: 0; font-size: 17px; line-height: 28px; font-weight: 700">{t}</h2>'
def toggles():
    sw = lambda t, var, fn: f'<button type="button" class="ch {{{{{var}}}}}" aria-pressed="{{{{{var}P}}}}"{on("onClick", fn)} style="{B0}height: 48px; border-radius: 24px; font-size: 15px; display: flex; align-items: center"><span class="ck">{I("check", 20)}</span><span>{t}</span></button>'
    return '<div class="tg" style="display: flex; gap: 8px">' + sw("네 배 느리게", "tS", "slow") + sw("동작 줄이기", "tR", "calm") + "</div>"
TCSS = ".tg .ch{background:var(--fill);color:var(--on);padding:0 20px;transition:padding var(--fast) var(--sf),background-color var(--in) var(--e),color var(--in) var(--e)}.tg .ch.on{background:var(--on);color:var(--inv);padding:0 20px 0 16px}.tg .on .ck{width:20px;margin-right:8px;opacity:1}\n"
def buttons():
    chips = '<div class="g {{chips}}" role="group" aria-label="검색 범위" style="display: flex; gap: 8px">' + "".join(f'<button type="button" class="ch ch{i} {{{{d{i}}}}}" aria-pressed="{{{{p{i}}}}}"{on("onClick", f"pick{i}")} style="{B0}height: 48px; border-radius: 24px; font-size: 15px; display: flex; align-items: center; box-sizing: border-box"><span class="ck">{I("check", 20)}</span><span>{t}</span></button>' for i, t in enumerate(("전체 3", "페이지 2", "원고 1"))) + "</div>"
    mrow = lambda i, t: rbtn(I(i, 20, "sub") + f"<span>{t}</span>", "display: flex; align-items: center; gap: 12px; height: 48px; padding: 0 20px; width: 100%; box-sizing: border-box; font-size: 15px", fn="fab")
    fab = '<div class="{{fabC}}" style="position: absolute; right: 24px; bottom: 24px"><div class="fab" style="position: relative; overflow: hidden"><div class="ls" style="position: absolute; left: 0; top: 8px; width: 232px">' + mrow("user", "인물") + mrow("pin", "장소") + mrow("flag", "사건") + '</div>' + rbtn(f'<span class="pl">{I("plus", 24)}</span>', "position: absolute; right: 0; bottom: 0; width: 56px; height: 56px; border-radius: 28px; display: flex; align-items: center; justify-content: center", "{{fabL}}", "fab") + "</div></div>"
    sr = '<div class="{{srC}}"><div class="sr" style="height: 48px; border-radius: 24px; display: flex; align-items: center; overflow: hidden; position: relative">' + rbtn(I("search", 22), IB, "검색", "find") + '<input class="in" aria-label="검색어" placeholder="제목과 본문 검색" style="flex: 1 1 0; min-width: 0; height: 48px; border: 0; background: transparent; color: var(--on); font: inherit; font-size: 17px; padding: 0">' + f'<span class="in" style="flex: none">{rbtn(I("x", 22), IB, "검색 닫기", "find")}</span></div></div>'
    tb = lambda ic, t, fn: rbtn((I(ic, 20) if ic else "") + f"<span>{t}</span>", f"height: 48px; {pad(20, ic)}border-radius: 24px; font-size: 15px; display: flex; align-items: center; gap: 8px; flex: none", fn=fn)
    pk = '<div class="mb {{pkC}}" data-morph style=" background: var(--menu); border-radius: 28px; padding: 4px; box-shadow: 0 2px 12px #0000002e">' + seg(0, f'<span style="display: flex">{tb("full", "열기", "")}{tb("link", "연결", "pk")}{rbtn(I("more", 22), IB, "더 보기")}</span>') + seg(1, f'<span style="display: flex; align-items: center"><span style="padding-left: 20px; font-size: 15px">이을 카드 선택</span>{tb("", "취소", "pk")}</span>') + "</div>"
    lk = f'<button type="button" class="mb lk {{{{lkC}}}}" data-morph{on("onClick", "lock")} style="{B0}height: 48px; border-radius: 24px; justify-content: flex-start; font-size: 15px; font-weight: 600"><span style="width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none"><span class="ics {{{{lkI}}}}"><span class="ia">{I("open", 22)}</span><span class="ib">{I("lock", 22)}</span></span></span>' + "".join(seg(i, f'<span style="display: block; padding-right: 20px">{t}</span>') for i, t in ((1, "페이지 잠금"), (2, "잠금 해제"))) + "</button>"
    sw = f'<div class="{{{{swC}}}}"><button type="button" class="sw" role="switch" aria-checked="{{{{swP}}}}" aria-label="즐겨찾기"{on("onClick", "sw")} style="{B}width: 48px; height: 48px; display: flex; align-items: center; justify-content: center"><span class="tr" style="width: 44px; height: 26px; border-radius: 13px; box-sizing: border-box; border: 2px solid var(--edge); background: var(--bg); display: flex; align-items: center; padding: 0 3px"><span class="kn" style="width: 16px; height: 16px; border-radius: 8px; background: var(--edge)"></span></span></button></div>'
    ts = '<div style="display: flex; flex-direction: column; align-items: center; gap: 16px">' + rbtn(I("trash", 20) + "<span>대사 삭제</span>", f"height: 48px; {pad(20, 1)}border-radius: 24px; background: var(--fill); font-size: 15px; display: flex; align-items: center; gap: 8px", fn="del") + '<div class="{{toC}}"><div class="ts"><div class="mb {{tsC}}" data-morph role="status" style="height: 56px; border-radius: 28px; background: var(--on); color: var(--inv); font-size: 15px">' + seg(0, f'<span style="display: flex; align-items: center; padding: 0 8px 0 24px"><span>대사 삭제됨</span>{rbtn("되돌리기", "height: 48px; padding: 0 16px; border-radius: 24px; font-weight: 600", fn="undo")}</span>') + seg(1, f'<span style="display: flex; align-items: center; gap: 8px; {pad(24, 1)}">{I("check", 20)}<span>되돌림</span></span>') + "</div></div></div></div>"
    g = "".join((cell("일이 진행될 때", "내보내기 → 내보내는 중 → 저장됨", morph("ex", "exp", [(I("file", 20), "내보내기"), (SPIN, "내보내는 중"), (I("check", 20), "저장됨")], "background: var(--on); color: var(--inv)"), rule="폭은 기본 스프링 · 옛 글이 빠지는 동안 새 글이 겹쳐 나타남"),
        cell("고를 때 · 누를 때", "고르면 체크만큼 넓어지고, 누르는 동안 이웃이 비켜 줌", chips, rule="고름 +24 · 누름 +12, 이웃 −12, 글은 늘 가운데"),
        cell("아이콘에서 이름으로", "잠금을 바꾸면 이름이 잠깐 펼쳐졌다가 접힘", lk, rule="1.2초 뒤 아이콘으로 · 자리는 왼쪽 고정"),
        cell("묶음이 바뀔 때", "연결을 누르면 막대가 다음 할 일로 줄어듦", pk, rule="같은 막대 하나 · 닫고 새로 띄우지 않음"),
        cell("버튼에서 메뉴로", "추가 버튼이 그 자리에서 메뉴로 펼쳐짐", fab, 264, "오른쪽 아래 모서리 고정 · 둥글기 28 그대로 · ＋가 45° 돌아 닫기"),
        cell("버튼에서 입력란으로", "검색 아이콘이 입력란으로 늘어남", sr, 264, "아이콘 자리 고정 · 닫으면 같은 길로 되돌아옴", "flex-start; padding-left: 24px"),
        cell("알림 막대", "되돌리면 짧은 알림으로 줄었다가 사라짐", ts, 200, "아래에서 24 올라옴 · 사라질 때는 더 빠르게"),
        cell("스위치", "손잡이가 미끄러지고, 누르는 동안 조금 길어짐", sw, 200, "빠른 스프링 · 바탕색 150ms")))
    return f'<div style="width: 100%; box-sizing: border-box; padding: 56px 64px 64px; display: flex; flex-direction: column; gap: 40px">' + row(col(h1("상태가 이어지는 부품", 34) + para("▶ 재생 후 직접 누르기 · 상태가 바뀌어도 같은 부품", "color: var(--sub)"), 8, "flex: 1 1 0") + toggles(), 24) + f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px 32px">{g}</div></div>'
BASEJS = """tick(ms, f) { this.ts = this.ts || []; this.ts.push(setTimeout(f, ms * (this.state.slow && !this.state.calm ? 4 : 1))); }
stop() { (this.ts || []).forEach(clearTimeout); this.ts = []; }
componentWillUnmount() { this.stop(); }
mark(e) { const r = e && e.currentTarget && e.currentTarget.closest('.mv'); if (r) this.el = r; this.ws = this.el ? [...this.el.querySelectorAll('[data-morph]')].map(x => [x, parseFloat(getComputedStyle(x).width)]) : null; }
componentDidUpdate() { const ws = this.ws, s = this.state; this.ws = null; if (!ws) return; const calm = s.calm || matchMedia('(prefers-reduced-motion: reduce)').matches;
ws.forEach(([x, a]) => { x.getAnimations().forEach(n => { if (n.id === 'morph') n.cancel(); }); const b = parseFloat(getComputedStyle(x).width); if (calm || Math.abs(a - b) < .5) return;
const n = x.animate([{ width: a + 'px' }, { width: b + 'px' }], { duration: s.slow ? 1200 : 300, easing: 'SPRING' }); n.id = 'morph'; }); }
root() { return (THEME) + ' mv' + (this.state.slow ? ' slowmo' : '') + (this.state.calm ? ' rm' : ''); }
common() { const s = this.state; return { theme: this.root(), tS: s.slow ? 'on' : '', tSP: String(!!s.slow), tR: s.calm ? 'on' : '', tRP: String(!!s.calm), slow: () => this.setState({ slow: !s.slow }), calm: () => this.setState({ calm: !s.calm }) }; }""".replace("SPRING", lin("base"))
BJS = """class Component extends DCLogic {
state = { ex: 0, chip: 0, fab: 0, find: 0, pk: 0, locked: 0, tell: 0, sw: 1, toast: 0, done: 0 };
""" + BASEJS + """
renderVals() {
const s = this.state, v = this.common();
v.ex = 's' + s.ex; v.exp = e => { if (s.ex) return; this.mark(e); this.setState({ ex: 1 }); this.tick(1400, () => { this.mark(); this.setState({ ex: 2 }); this.tick(1400, () => { this.mark(); this.setState({ ex: 0 }); }); }); };
v.chips = 'c' + s.chip; [0, 1, 2].forEach(i => { v['pick' + i] = () => this.setState({ chip: i }); v['p' + i] = String(s.chip === i); v['d' + i] = ''; });
v.fabC = 'f' + s.fab; v.fabL = s.fab ? '닫기' : '페이지 추가'; v.fab = () => this.setState({ fab: 1 - s.fab });
v.srC = 'q' + s.find; v.find = () => this.setState({ find: 1 - s.find });
v.pkC = 's' + s.pk; v.pk = e => { this.mark(e); this.setState({ pk: 1 - s.pk }); };
v.lkI = 'l' + s.locked; v.lkC = 's' + (s.tell ? (s.locked ? 1 : 2) : 0); v.lock = e => { this.mark(e); clearTimeout(this.lt); this.setState({ locked: 1 - s.locked, tell: 1 }); this.lt = setTimeout(() => { this.mark(); this.setState({ tell: 0 }); }, s.slow ? 4800 : 1200); };
v.swC = 'w' + s.sw; v.swP = String(!!s.sw); v.sw = () => this.setState({ sw: 1 - s.sw });
v.toC = 'o' + s.toast; v.tsC = 's' + s.done; v.del = () => this.setState({ toast: 1, done: 0 }); v.undo = e => { this.mark(e); this.setState({ done: 1 }); this.tick(1200, () => this.setState({ toast: 0 })); };
return v; }
}"""
def st(**k):
    v = dict(theme="cv-light mv", tS="", tSP="false", tR="", tRP="false", ex="s0", chips="c0", d0="", d1="", d2="", p0="true", p1="false", p2="false", fabC="f0", fabL="페이지 추가", srC="q0", pkC="s0", lkI="l0", lkC="s0", swC="w1", swP="true", toC="o0", tsC="s0"); v.update(k); return v
BST = [st(toC="o1"), st(ex="s1", chips="c1", d1="dn", fabC="f1", srC="q1", pkC="s1", lkI="l1", lkC="s1", swC="w0", toC="o1", tsC="s1", tS="on"), st(ex="s2", chips="c2", d0="dn", fabC="f1", srC="q1", lkC="s2", toC="o1")]

# ── 2 원고 ───────────────────────────────────────────────
WCSS = CSS + ".ck{width:0;margin-right:0;opacity:0;overflow:hidden;flex:none;transition:width var(--base) var(--sb),margin-right var(--base) var(--sb),opacity var(--in) linear}" + TCSS + """
.h{display:grid;grid-template-rows:0fr;opacity:0;visibility:hidden;transition:grid-template-rows var(--base) var(--sb),opacity var(--out) linear,visibility 0s var(--base)}
.h>*{min-height:0;overflow:hidden}.h.in{grid-template-rows:1fr;opacity:1;visibility:visible;transition:grid-template-rows var(--base) var(--sb),opacity var(--in) linear var(--lap),visibility 0s}
.ul{transition:transform var(--base) var(--sb)}.m1 .ul{transform:translateX(48px)}.m2 .ul{transform:translateX(96px)}
.tab{transition:color var(--in) var(--e)}.m0 .tb0,.m1 .tb1,.m2 .tb2{color:var(--on)!important}
.ld{overflow:hidden;flex:none;width:0;margin-left:0;opacity:0;visibility:hidden;transition:width var(--base) var(--sb),margin-left var(--base) var(--sb),opacity var(--out) linear,visibility 0s var(--out)}
.m0 .l-who{width:102px;margin-left:-6px}.m1 .l-clip{width:64px;margin-left:-16px}.m0 .l-who,.m1 .l-clip{opacity:1;visibility:visible;transition:width var(--base) var(--sb),margin-left var(--base) var(--sb),opacity var(--in) linear var(--lap),visibility 0s}
.fc{transition:transform var(--base) var(--sb)}.rg{transition:opacity var(--in) linear}.fa .rg{opacity:1}.fb .rg{opacity:0}
.w1 .fa{transform:translateX(48px)}.w1 .fb{transform:translateX(-48px)}.w1 .fa .rg{opacity:0}.w1 .fb .rg{opacity:1}
.sd{transition:background-color var(--in) var(--e),color var(--in) var(--e)}.e1 .sd{background:var(--fill)!important;color:var(--sub)!important}
.bk{transition:background-color var(--in) var(--e)}.n1 .bk{background:var(--fill)!important}
.mn{transform:scale(.92);opacity:0;visibility:hidden;transition:transform var(--out) var(--e),opacity var(--out) linear,visibility 0s var(--out)}.n1 .mn{transform:none;opacity:1;visibility:visible;transition:transform var(--fast) var(--sf),opacity var(--out) linear,visibility 0s}
.ts{transform:translateY(24px);opacity:0;visibility:hidden;transition:transform var(--in) var(--e),opacity var(--out) linear,visibility 0s var(--in)}.o1 .ts{transform:none;opacity:1;visibility:visible;transition:transform var(--base) var(--sb),opacity var(--in) linear,visibility 0s}
"""
def hrow(cls, inner, st=""): return f'<div class="h {cls}" style="{st}"><div>{inner}</div></div>'
def write():
    g = lambda x: f'<div style="padding-bottom: 16px">{x}</div>'
    sent = "".join(hrow(f"{{{{c{i}}}}}", g(row(f'<span style="position: relative; width: 36px; height: 36px; flex: none"><span class="{{{{a{i}}}}}">{face("하늬", 36)}</span></span>' + col(f'<span style="font-size: 13px; line-height: 18px; font-weight: 600; color: var(--sub)">{{{{w{i}}}}}</span>' + para(f"{{{{x{i}}}}}"), 0, "flex: 1 1 0; min-width: 0"), 12, "align-items: flex-start"))) for i in range(6))
    blk = rbtn(face("하늬", 36) + col('<span style="font-size: 13px; line-height: 18px; font-weight: 600; color: var(--sub)">하늬</span>' + para("이건… 제 발자국이 아니에요."), 0, "flex: 1 1 0; min-width: 0"), "display: flex; align-items: flex-start; gap: 12px; width: calc(100% + 24px); box-sizing: border-box; border-radius: 16px; padding: 8px 12px; margin: -8px -12px 8px", fn="menu", cls="bk")
    th = "".join(g(f()) for f in LINES[2:5]) + hrow("{{cd}}", f'<div style="padding: 8px 12px 0">{blk}</div>', "margin: 0 -12px") + g(LINES[6]()) + sent + hrow("{{sp}}", '<div style="height: 72px"></div>')
    tabs = '<div style="position: relative; display: flex; margin-left: -10px">' + "".join(rbtn(t, "width: 48px; height: 48px; text-align: center; font-size: 15px; font-weight: 600; color: var(--sub)", fn=f"m{i}", cls=f"tab tb{i}") for i, t in enumerate(("대사", "지침", "장면"))) + '<span class="ul" aria-hidden="true" style="position: absolute; left: 10px; bottom: 8px; width: 28px; height: 2px; border-radius: 1px; background: var(--on)"></span></div>'
    fc = lambda n, c, l, fn: f'<button type="button" class="fc {c}" aria-label="{l}"{on("onClick", fn)} style="{B}{IB}position: relative"><span class="rg" aria-hidden="true" style="position: absolute; inset: 6px; border-radius: 50%; box-shadow: 0 0 0 2px var(--bg), 0 0 0 4px var(--accent)"></span>{face(n, 36)}</button>'
    who = '<span class="ld l-who"><span style="display: flex; width: 96px">' + fc("하늬", "fa", "{{wa}}", "whoA") + fc("무진", "fb", "{{wb}}", "whoB") + "</span></span>"
    clip = f'<span class="ld l-clip">{rbtn(I("clip", 22, "sub"), IB, "페이지 링크")}</span>'
    inp = f'<input aria-label="{{{{ph}}}}" placeholder="{{{{ph}}}}" value="{{{{draft}}}}"{on("onInput", "type")}{on("onKeyDown", "key")} style="flex: 1 1 0; min-width: 0; height: 48px; box-sizing: border-box; border: 1px solid var(--edge); border-radius: 24px; background: var(--bg); color: var(--on); font: inherit; font-size: 17px; padding: 0 20px">'
    send = rbtn(I("send", 22), IB + "background: var(--on); color: var(--inv); margin-left: 8px", "보내기", "send", "sd")
    foot = f'<footer class="{{{{st}}}}" style="flex: none; padding: 4px 24px 16px">{tabs}<div style="display: flex; align-items: center">{who}{clip}{inp}{send}</div></footer>'
    mi = lambda i, t, c, fn: rbtn(I(i, 20, c) + f"<span>{t}</span>", f"display: flex; align-items: center; gap: 12px; height: 48px; padding: 0 20px; width: 100%; box-sizing: border-box; font-size: 15px; {'color: var(--danger)' if c == 'danger' else ''}", fn=fn)
    menu = '<div class="mn" role="menu" style="position: absolute; left: 60px; top: {{mt}}; transform-origin: {{mo}}; width: 232px; background: var(--menu); border-radius: 24px; padding: 8px 0; box-shadow: 0 4px 24px #0000002e">' + mi("pen", "편집", "sub", "menu") + mi("text", "지침으로 전환", "sub", "menu") + mi("trash", "삭제", "danger", "del") + "</div>"
    toastx = '<div class="ts" role="status" style="position: absolute; left: 24px; right: 24px; bottom: 136px; box-sizing: border-box; border-radius: 28px; padding: 4px 8px 4px 24px; background: var(--on); color: var(--inv); display: flex; align-items: center; gap: 8px"><span style="flex: 1 1 0">대사 삭제됨</span>' + rbtn("되돌리기", "height: 48px; padding: 0 16px; font-weight: 600", fn="undo") + "</div>"
    top = cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Overview")
    return f'<div class="{{{{ov}}}}" data-mvw style="display: flex; width: 100%; height: 100%; position: relative">' + main(top + f'<div style="padding: 8px 24px 0; flex: none">{toggles()}</div>' + f'<div style="flex: 1 1 0; min-height: 0; overflow: hidden; padding: 12px 24px 0; display: flex; flex-direction: column; justify-content: flex-end"><div style="flex: none">{th}</div></div>' + foot + menu + toastx) + "</div>"
WJS = """class Component extends DCLogic {
state = { mode: 0, who: 0, draft: '그럼 누구 거지?', sent: [], gone: 0, menu: 0, toast: 0, mt: 335, mo: '0 100%' };
""" + BASEJS + """
renderVals() {
const s = this.state, v = this.common(), N = ['하늬', '무진'];
v.st = 'm' + s.mode + ' w' + s.who + ' e' + (s.draft.trim() ? 0 : 1); v.ov = 'n' + s.menu + ' o' + s.toast; v.mt = s.mt + 'px'; v.mo = s.mo;
v.ph = [N[s.who] + '의 대사', '지침', '장면'][s.mode];
[0, 1, 2].forEach(i => v['m' + i] = () => this.setState({ mode: i }));
v.wa = s.who ? '화자를 하늬로 전환' : '지금 화자 하늬'; v.wb = s.who ? '지금 화자 무진' : '화자를 무진으로 전환';
v.whoA = () => this.setState({ who: 0 }); v.whoB = () => this.setState({ who: 1 });
v.draft = s.draft; v.type = e => this.setState({ draft: e.target.value });
v.send = () => { if (!s.draft.trim() || s.sent.length > 5) return; this.setState({ sent: [...s.sent, { w: s.who, t: s.draft.trim() }], draft: '', menu: 0 }); };
v.key = e => { if (e.key === 'Enter' && !(e.nativeEvent || e).isComposing) v.send(); };
for (let i = 0; i < 6; i++) { const m = s.sent[i]; v['c' + i] = m ? 'in' : ''; v['w' + i] = m ? N[m.w] : '하늬'; v['x' + i] = m ? m.t : '…'; v['a' + i] = m && m.w ? 'who-b' : ''; }
v.cd = s.gone ? '' : 'in'; v.sp = s.toast ? 'in' : ''; v.menu = e => { let y = 0, b = e.currentTarget, h = b.offsetHeight; if (!s.menu && b.classList.contains('bk')) { for (let n = b; n && n.offsetParent; n = n.offsetParent) { if (n.dataset && 'mvw' in n.dataset) break; y += n.offsetTop; } const up = y - 168 >= 64; this.setState({ mt: up ? y - 168 : y + h + 8, mo: up ? '0 100%' : '0 0' }); } this.setState({ menu: 1 - s.menu }); };
v.del = () => { this.setState({ menu: 0, gone: 1, toast: 1 }); clearTimeout(this.dt); this.dt = setTimeout(() => this.setState({ toast: 0 }), 8000); };
v.undo = () => { clearTimeout(this.dt); this.setState({ gone: 0, toast: 0 }); };
return v; }
}"""
def wst(**k):
    v = dict(theme="cv-light mv", tS="", tSP="false", tR="", tRP="false", st="m0 w0 e0", ov="n0 o0", mt="335px", mo="0 100%", ph="하늬의 대사", wa="지금 화자 하늬", wb="화자를 무진으로 전환", draft="그럼 누구 거지?", cd="in", sp="")
    for i in range(6): v.update({f"c{i}": "", f"w{i}": "하늬", f"x{i}": "…", f"a{i}": ""})
    v.update(k); return v
WST = [wst(), wst(st="m1 w0 e1", draft="", ph="지침", mt="273px", ov="n1 o0", c0="in", x0="그럼 누구 거지?"), wst(st="m0 w1 e1", draft="", ph="무진의 대사", cd="", sp="in", ov="n0 o1")]

# ── 3 화면 사이 ──────────────────────────────────────────
PP = [("하늬", "견습 항해사", "등불조합", "북항", INTRO), ("무진", "「여름별」의 선장", "등불조합", "안개해", "하늬를 배에 태운 사람. 대답하지 말라는 규칙을 만든 까닭은 말하지 않는다."), ("라온", "밀수선 선장", "밀수선단", "북항", "등불 없이 항로를 건너는 법을 아는 사람. 하늬의 옛 친구."), ("미르", "안개 속의 목소리", "소속 없음", "안개해", "이름을 부르는 목소리. 누구인지 아무도 모른다.")]
R0 = 188
PCSS = CSS + ".ck{width:0;margin-right:0;opacity:0;overflow:hidden;flex:none;transition:width var(--base) var(--sb),margin-right var(--base) var(--sb),opacity var(--in) linear}" + TCSS + """
.ly{transition:opacity var(--out) linear,visibility 0s var(--out);opacity:0;visibility:hidden}
.v0 .y-list,.v1 .y-page{opacity:1;visibility:visible;transition:opacity var(--in) linear var(--out),visibility 0s}
.y-page{transform:translateY(8px);transition:opacity var(--out) linear,transform 0s var(--out),visibility 0s var(--out)}.v1 .y-page{transform:none;transition:opacity var(--in) linear var(--out),transform var(--base) var(--sb) var(--out),visibility 0s}
.rn{transition:opacity var(--out) linear calc(var(--base) - var(--out))}.v1.u0 .rn0,.v1.u1 .rn1,.v1.u2 .rn2,.v1.u3 .rn3{opacity:0;transition:none}
.pp{display:none}.u0 .pp0,.u1 .pp1,.u2 .pp2,.u3 .pp3{display:flex}
.sf,.sn{transform-origin:0 0;transition:transform var(--base) var(--sb),opacity 0s var(--base)}
.sn{opacity:0;transition:transform var(--base) var(--sb),opacity var(--out) linear calc(var(--base) - var(--out))}
.v1.u0 .sn0,.v1.u1 .sn1,.v1.u2 .sn2,.v1.u3 .sn3{opacity:1;transition:transform var(--base) var(--sb),opacity var(--out) linear}
.v1 .sf{opacity:0;transition:transform var(--base) var(--sb),opacity var(--out) linear}.v1.u0 .sf0,.v1.u1 .sf1,.v1.u2 .sf2,.v1.u3 .sf3{opacity:1}
.v0 .sf{opacity:1;transition:transform var(--base) var(--sb),opacity var(--in) linear var(--lap)}
""" + "".join(f".sf{i}{{transform:translate(0,{R0+i*64+12-79}px) scale(.8333)}}.v1.u{i} .sf{i}{{transform:none}}.sn{i}{{transform:translate(-12px,{R0+i*64+13.4-76:.1f}px) scale(.5357)}}.v1.u{i} .sn{i}{{transform:none}}\n" for i in range(4)) + """
.mn{transform-origin:100% 0;transform:scale(.92);opacity:0;visibility:hidden;transition:transform var(--out) var(--e),opacity var(--out) linear,visibility 0s var(--out)}.n1 .mn{transform:none;opacity:1;visibility:visible;transition:transform var(--fast) var(--sf),opacity var(--out) linear,visibility 0s}
.sc{opacity:0;visibility:hidden;transition:opacity var(--in) linear,visibility 0s var(--in)}.h1 .sc{opacity:1;visibility:visible;transition:opacity var(--in) linear,visibility 0s}
.sh{transform:translateY(100%);visibility:hidden;transition:transform var(--base) var(--e),visibility 0s var(--base)}.h1 .sh{transform:none;visibility:visible;transition:transform var(--slow) var(--ss),visibility 0s}
"""
def pages():
    rows = "".join(rbtn(f'<span style="width: 40px; height: 40px; flex: none"></span>' + col(f'<span class="rn rn{i}" style="font-size: 15px; line-height: 22px; font-weight: 500">{n}</span>' + sub(r), 0), "display: flex; align-items: center; gap: 12px; height: 64px; box-sizing: border-box; width: calc(100% + 24px); margin: 0 -12px; padding: 8px 12px; border-radius: 16px", fn=f"go{i}") for i, (n, r, *_ ) in enumerate(PP))
    link = lambda t: rbtn(t, "height: 48px; margin: -12px -12px; padding: 0 12px; border-radius: 16px; font-size: 15px; color: var(--link); text-decoration: underline; text-underline-offset: 3px", fn="sheet")
    pg = "".join(f'<div class="pp pp{i}" style="flex-direction: column; gap: 16px">' + col(prop("역할", r) + prop("소속", link(s) if s != "소속 없음" else '<span style="color: var(--sub)">비어 있음</span>') + prop("고향", h)) + col(h2("소개") + para(t)) + "</div>" for i, (n, r, s, h, t) in enumerate(PP))
    shared = "".join(f'<span class="sf sf{i}" aria-hidden="true" style="position: absolute; left: 24px; top: 79px; pointer-events: none">{face(n, 48)}</span><span class="sn sn{i}" aria-hidden="true" style="position: absolute; left: 88px; top: 76px; font-size: 28px; line-height: 36px; font-weight: 700; letter-spacing: -0.02em; white-space: nowrap; pointer-events: none">{n}</span>' for i, (n, *_ ) in enumerate(PP))
    top = '<header style="display: flex; align-items: center; height: 64px; box-sizing: border-box; padding: 8px; flex: none; position: relative">' + rbtn(I("back", 22), IB, "뒤로", "back") + '<span style="flex: 1 1 0"></span><span style="position: relative; width: 144px; height: 48px">' + f'<span class="ly y-list" style="position: absolute; right: 0; top: 0; display: flex">{icon("search", "검색")}{icon("plus", "새 인물")}</span><span class="ly y-page" style="position: absolute; right: 0; top: 0; display: flex; align-items: center">{saved()}{icon("undo", "되돌리기")}</span></span>' + rbtn(I("more", 22), IB, "더 보기", "menu") + "</header>"
    lst = f'<div class="ly y-list" style="position: absolute; left: 24px; right: 24px; top: 76px">{h1("인물")}<div style="height: {R0-76-36}px; display: flex; align-items: center">{toggles()}</div>{rows}</div>'
    pgx = f'<div class="ly y-page" style="position: absolute; left: 24px; right: 24px; top: 76px"><div style="height: 54px; padding: 36px 0 0 64px; box-sizing: border-box">{sub("인물")}</div><div style="height: 16px"></div>{pg}</div>'
    mi = lambda i, t, c: rbtn(I(i, 20, c) + f"<span>{t}</span>", f"display: flex; align-items: center; gap: 12px; height: 48px; padding: 0 20px; width: 100%; box-sizing: border-box; font-size: 15px; {'color: var(--danger)' if c == 'danger' else ''}", fn="menu")
    menu = '<div class="mn" role="menu" style="position: absolute; right: 12px; top: 64px; width: 240px; background: var(--menu); border-radius: 24px; padding: 8px 0; box-shadow: 0 4px 24px #0000002e">' + mi("board", "관계도에서 보기", "sub") + mi("image", "프로필 변경", "sub") + mi("trash", "삭제", "danger") + "</div>"
    sh = f'<div class="sc"{on("onClick", "sheet")} style="position: absolute; inset: 0; background: #00000066"></div><section class="sh" aria-label="{{{{sn}}}}" style="position: absolute; left: 0; right: 0; bottom: 0; box-sizing: border-box; background: var(--sheet); border-radius: 28px 28px 0 0; padding: 8px 24px 24px; display: flex; flex-direction: column"><div style="width: 36px; height: 4px; border-radius: 2px; background: var(--edge); margin: 0 auto 12px"></div>' + row(col(h1("{{sn}}", 22) + sub("세력"), 0, "flex: 1 1 0") + rbtn(I("x", 22), IB + "margin-right: -12px", "닫기", "sheet"), 12) + para("{{sd}}", "padding: 12px 0 24px") + "</section>"
    return f'<div class="{{{{vw}}}}" style="display: flex; width: 100%; height: 100%; position: relative">' + main(top + lst + pgx + shared + menu + sh) + "</div>"
PJS = """class Component extends DCLogic {
state = { view: 0, who: 0, menu: 0, sheet: 0 };
""" + BASEJS + """
renderVals() {
const s = this.state, v = this.common();
v.vw = 'v' + s.view + ' u' + s.who + ' n' + s.menu + ' h' + s.sheet;
[0, 1, 2, 3].forEach(i => v['go' + i] = () => this.setState({ view: 1, who: i, menu: 0 }));
v.back = () => this.setState({ view: 0, menu: 0 }); v.menu = () => this.setState({ menu: 1 - s.menu }); v.sheet = () => this.setState({ sheet: 1 - s.sheet });
v.sn = s.who === 2 ? '밀수선단' : '등불조합'; v.sd = s.who === 2 ? '등불 없이 항로를 건너는 배들의 모임.' : '등대선을 띄우고 유리등을 지키는 조합.';
return v; }
}"""
def pst(vw): return dict(theme="cv-light mv", tS="", tSP="false", tR="", tRP="false", vw=vw, sn="등불조합", sd="등대선을 띄우고 유리등을 지키는 조합.")
PST = [pst("v0 u0 n0 h0"), pst("v1 u0 n1 h0"), pst("v1 u1 n0 h1")]

# ── 규칙 ─────────────────────────────────────────────────
def frames():
    """「내보내기」가 「내보내는 중」으로 넓어지는 네 순간. 폭은 스프링 식으로 계산한 값."""
    a, b_ = 124, 140; out = ""
    for ms in (0, 50, 100, 150, 300):
        p = pos(*K["base"][:2], ms/1000); w = a + (b_ - a) * p; oa = max(0, 1 - ms/100); ob = min(1, max(0, (ms-50)/150))
        L = lambda ic, t, o: f'<span style="position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; gap: 8px; padding: 0 4px 0 0; opacity: {o:.2f}; white-space: nowrap">{ic}<span>{t}</span></span>'
        out += col(f'<div style="width: 160px; height: 48px; display: flex; align-items: center"><div style="position: relative; overflow: hidden; width: {w:.0f}px; height: 48px; border-radius: 24px; background: var(--on); color: var(--inv); font-size: 15px; font-weight: 600">{L(I("file", 20), "내보내기", oa) if oa else ""}{L(SPIN.replace("class=&quot;spin&quot; ", ""), "내보내는 중", ob) if ob else ""}</div></div>' + sub(f"{ms}ms · 폭 {w:.0f}"), 8)
    return row(out, 32)
def rules():
    b = d.b; m = d.dim
    return d.doc("움직임의 규칙", "바뀌는 것은 이어지게 · 움직임은 어디서 와서 어디로 가는지만",
      d.sec("다섯 가지 약속", d.table(("약속", "뜻"), [(b("같은 것은 하나"), "화면이 바뀌어도 남는 것은 사라졌다 나타나지 않고 그것이 옮겨 가거나 변함"), (b("폭은 진짜로"), "글자와 아이콘은 늘리거나 찌그러뜨리지 않음 · 칸만 늘고 줄어듦"), (b("여백은 그대로"), "늘어나는 동안에도, 멈춘 뒤에도 좌우가 같음"), (b("온 길로 돌아감"), "버튼에서 펼친 메뉴는 그 버튼으로 접힘"), (b("기다리게 하지 않음"), "움직이는 중에도 눌림 · 그 자리에서 방향을 바꿈")], "200px minmax(0, 1fr)")),
      d.sec("값", d.table(("이름", "앱의 값", "쓰는 곳"), [(b("빠른 스프링"), m("감쇠 0.9 · 강성 1400 · 약 0.15초"), "누름, 스위치, 메뉴"), (b("기본 스프링"), m("감쇠 0.9 · 강성 700 · 약 0.2초"), "버튼의 폭, 줄의 자리, 목록에서 페이지로"), (b("느린 스프링"), m("감쇠 0.9 · 강성 300 · 약 0.3초"), "시트, 사이드바, 접고 펼 때의 칸"), (b("나타남 · 사라짐"), m("150ms · 100ms"), "투명도와 색 · 작은 부품은 겹쳐서 빈 순간 없이 · 화면 전체는 옛것이 다 빠진 뒤 새것")], "160px 300px minmax(0, 1fr)"), "Material 3의 스프링 값 그대로 · 튕김이 보이지 않는 감쇠"),
      d.sec("글이 바뀌는 버튼, 다섯 순간", frames()),
      d.sec("무엇이 어떻게", d.table(("바뀌는 것", "움직임", "앱에서"), [
        (b("목록 → 페이지"), "얼굴과 이름이 자리를 옮겨 제목이 됨, 나머지는 교대", "sharedElement · sharedBounds"), (b("관련 없는 화면끼리"), "교대만 · 밀기 없음", "Crossfade"), (b("버튼의 글 · 상태"), "폭이 새 글에 맞춰 늘고 줄어듦, 글은 교대", "AnimatedContent + SizeTransform"), (b("고른 칩"), "체크가 자라며 +24", "animateContentSize"), (b("누른 버튼과 이웃"), "+12, 이웃 −12", "ButtonGroup · animateWidth"),
        (b("버튼 → 메뉴 · 입력란"), "버튼의 면이 그대로 펼쳐짐", "sharedBounds"),
        (b("탭 · 사이드바의 고른 줄"), "고른 표시가 미끄러져 옮겨 감", "animateDpAsState"), (b("시트 · 사이드바"), "가장자리에서 · 손가락을 따라옴", "AnchoredDraggable"), (b("블록 추가 · 삭제 · 옮기기"), "나머지 블록이 자리를 메우며 움직임", "animateItem"), (b("입력 막대의 모드"), "얼굴이 접히고 입력란이 그만큼 늘어남", "animateBounds")], "220px minmax(0, 1fr) 300px")),
      d.sec("하지 않는 것", d.table(("", "대신"), [(b("쉬지 않고 움직이는 장식"), "진행 중 표시만"), (b("눈에 보이는 튕김"), "감쇠 0.9 아래로 내리지 않음"), (b("글을 쓰는 동안의 화면 움직임"), "글자 입력에는 움직임 없음"), (b("동작 줄이기를 켠 기기"), "자리와 폭은 바로, 투명도만 100ms")], "280px minmax(0, 1fr)")))
