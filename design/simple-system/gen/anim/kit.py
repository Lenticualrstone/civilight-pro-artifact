"""애니메이션 시안의 틀. 화면 하나 = HTML(부품으로 그림) + init(움직임) + demo(시연 손가락이 따라 할 순서).
틀이 주는 것: 위의 시험 버튼(시연 · 느리게 · 동작 줄이기 · 어둡게 · 처음으로), 가운데 화면, 아래의 설명 한 줄과 진동 표시 점."""
import json, pathlib
from lib import *; import lib, screens as s, motion as mo, sep, glow as gw
WAVE = (gw.cap(0, 3), gw.cap(1, 3))   # 1초 안에 지나가는 빛의 한도: 가장 짙은 순간에도 모든 글자 3:1 이상
KIT = (pathlib.Path(__file__).with_name("kit.js")).read_text().replace("/*TINT*/", (pathlib.Path(__file__).parents[1] / "tint.js").read_text())
SIZE = {"cover": (475, 751), "open": (932, 704)}
CSS = mo.CSS + sep.LINE + """
.an{width:100%;height:100%;display:flex;flex-direction:column;background:var(--side);color:var(--on)}
.stage,.stage *{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}.stage input,.stage textarea{-webkit-user-select:text;user-select:text}
.ctl button{background:var(--press);color:var(--on);transition:background-color .15s,color .15s}.ctl button.on{background:var(--on);color:var(--inv)}
.dot{width:8px;height:8px;border-radius:50%;background:var(--accent);flex:none;opacity:.25}.dot.bz{animation:bz .32s linear}@keyframes bz{0%{opacity:1;transform:scale(1.9)}100%{opacity:.25;transform:none}}
.fg{position:absolute;left:0;top:0;width:44px;height:44px;border-radius:50%;background:#7F7F7F4D;box-shadow:0 0 0 1.5px #FFFFFFCC,0 0 0 3px #0000004D;opacity:0;pointer-events:none;z-index:9}
""" + f".an.cv-light .fx{{opacity:{WAVE[0]}}}.an.cv-dark .fx{{opacity:{WAVE[1]}}}" + """
.over{position:absolute;inset:0;pointer-events:none;z-index:6}
.scroll{overflow:hidden auto;scrollbar-width:none;overscroll-behavior:contain}.scroll::-webkit-scrollbar{display:none}
/* 든 것: 종이가 떠오른다. 크기는 K가, 그림자와 바탕은 여기서 */
.lifted{position:relative;z-index:5}.lifted::before{content:"";position:absolute;inset:-8px -12px;border-radius:20px;background:var(--menu);box-shadow:0 4px 24px #0000002e;opacity:0;transition:opacity .15s linear;z-index:-1}.lifted.up::before{opacity:1}
.grab{cursor:grab;touch-action:none}.hold{touch-action:pan-y}
.say .tx{align-self:flex-start;border-radius:4px 20px 20px 20px;padding:8px 16px!important;margin-top:4px!important}
""" + "".join(f".w{i} .tx{{background:var(--p{i})}}" for i in (1, 2, 3, 4)) + "\n"
def ctl():
    b = lambda k, t, ic="", al="": f'<button type="button" data-ctl="{k}"' + (f' aria-label="{al}"' if al else ' aria-pressed="false"') + f' style="border: 0; font: inherit; margin: 0; cursor: pointer; height: 48px; {"width: 48px; padding: 0; " if not t else pad(16, ic)}border-radius: 24px; font-size: 15px; font-weight: 500; display: flex; align-items: center; justify-content: center; gap: 4px; flex: none; white-space: nowrap">{I(ic, 20) if ic else ""}{f"<span>{t}</span>" if t else ""}</button>'
    return f'<div class="ctl" style="flex: none; height: 64px; box-sizing: border-box; padding: 8px 16px; display: flex; align-items: center; gap: 8px">{b("play", "시연")}{b("slow", "느리게")}{b("calm", "동작 줄이기")}{b("dark", "어둡게")}<span style="flex: 1 1 0"></span>{b("reset", "", "undo", "처음으로")}</div>'
def shell(inner, note, w, h):
    return (f'<div ref="{{{{an}}}}" class="an sl cv-light">{ctl()}<div class="frame" style="width: {w}px; height: {h}px; margin: 0 16px; position: relative; overflow: hidden; border-radius: 28px; background: var(--bg); flex: none">'
            f'<canvas data-free class="fx" aria-hidden="true" width="{w}" height="{h}" style="position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none"></canvas><div class="stage" style="position: absolute; inset: 0; display: flex">{inner}</div><div data-free="pass" class="over" aria-hidden="true"></div><div data-free="pass" class="fg" aria-hidden="true"></div></div>'
            f'<div style="flex: 1 1 0; padding: 0 24px; display: flex; align-items: center; gap: 12px"><i class="dot" aria-hidden="true"></i><p class="cap" role="status" style="margin: 0; font-size: 15px; line-height: 22px">{note}</p></div></div>')
def board(id, title, html, init, demo, css="", size="cover", note="시연을 누르거나 직접 끌어 보기"):
    """html은 함수. init은 (K, root)의 몸, demo는 async (K, D, root)의 몸(자바스크립트 글)."""
    w, h = SIZE[size]; W, H = w + 32, h + 128
    js = "class Component extends DCLogic {\nrenderVals() { return { theme: (THEME) + ' mv', an: this.an || (this.an = el => { if (el && !this.k) this.k = this.boot(el); else if (!el && this.k) { this.k.end(); this.k = null; } }) }; }\nboot(root) {\nconst init = (K, root) => {\n" + init + "\n};\nconst demo = async (K, D, root) => {\n" + demo + "\n};\n" + KIT + "}\n}"
    return (f"anim/{id}", title, sep.on(lambda: shell(html(), note, w, h)), dict(css=CSS + css, js=js, stills=[dict(theme="cv-light mv")]), (W, H))
HUE = {"하늬": "vi pk vi", "무진": "sk gr sk", "라온": "am pk am", "미르": "gr sk gr"}   # 테두리 빛의 색 = 그 인물의 색조
def scroll(inner, pad=24, gap=16, st="", cls=""):
    """스크롤되는 본문."""
    return f'<div class="bd scroll {cls}" data-scroll="down" style="flex: 1 1 0; min-height: 0; padding: 16px {pad}px; box-sizing: border-box; display: flex; flex-direction: column; gap: {gap}px; {st}">{inner}</div>'
def handle(label, ic="drag"):
    """잡는 손잡이. 누르자마자 잡힌다."""
    return btn(I(ic, 20, "sub"), "width: 48px; height: 48px; margin-right: -14px; display: flex; align-items: center; justify-content: center; flex: none", label, extra=' class="grab"')

# ── 확인 창. ask(제목, 설명, 버튼).then(예 → …). 메뉴에서 부르는 삭제는 모두 이것 하나를 거친다. 부품은 screens.dialog
def ASK(ink=False):
    h = s.asked("", "제목", "설명", "실행", ink)
    return "const ASKH = " + json.dumps(h, ensure_ascii=False) + r""";
const ask = (t, d, act) => new Promise(ok => { const h = document.createElement('div'); h.innerHTML = ASKH; const w = h.firstElementChild, box = w.firstElementChild, [no, yes] = K.$$('button', box), bg = document.createElement('i'); Object.assign(bg.style, { position: 'absolute', inset: 0, background: '#00000066' }); w.style.background = 'none'; w.style.zIndex = 9; box.style.position = 'relative'; w.prepend(bg);
 box.setAttribute('aria-label', t); K.$('h1', box).textContent = t; K.$('p', box).textContent = d; K.$('span', yes).textContent = act; stage.append(w); K.set(bg, { o: 0 }); K.to(bg, { o: 1 }, 'fast'); K.set(box, { o: 0, s: K.calm ? 1 : .94 }); K.to(box, { o: 1, s: 1 }); const at = K.t; let end = 0;
 /* 취소 · 바깥 · Esc는 모두 취소. 창이 뜬 뒤 0.3초는 실행을 받지 않는다(연달아 눌림 막기) */
 const out = v => { if (end) return; end = 1; w.inert = true; w.style.pointerEvents = 'none'; K.to(bg, { o: 0 }, 'fast'); K.to(box, { o: 0, s: K.calm ? 1 : .96 }, 'fast').then(() => w.remove()); if (!v) K.say('취소 · 바뀐 것 없음'); ok(v); };
 K.on(no, 'click', () => out(false)); K.on(bg, 'click', () => out(false)); K.on(yes, 'click', () => { if (K.t - at > 300) out(true); }); K.on(document, 'keydown', e => { if (e.key === 'Escape') out(false); }); K.say('확인 창이 가운데에 나타남'); });
const cut14 = t => t.length > 16 ? t.slice(0, 15) + '…' : t;
"""
YES = "await D.wait(550); await D.tap(K.$$('[role=dialog] button').at(-1));"   # 시연: 확인 창의 실행
NO = "await D.wait(550); await D.tap(K.$$('[role=dialog] button').at(-2));"
