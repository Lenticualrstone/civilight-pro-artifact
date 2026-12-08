"""모션 페이지 생성기: 전환·모션 / 스플래시(앱 런치) / 앱 아이콘 시안 — 보드 3장.

실행 (design/features 에서)
  python3 gen/motion.py project            → project/motion/*.dc.html, 마지막 줄에 보드 크기 JSON
  python3 gen/motion.py project --preview  → 위 + .preview/motion/*.html (런타임 없이 보는 정적 스냅샷, 커밋하지 않음)

규칙
- 기기 안 화면은 flow.py 빌더를 그대로 쓴다(새로 짓지 않음). flow 출력에 손대는 곳은 '정확히 한 번' 맞는지 assert.
- 모션 값은 아래 DUR·EZ 표 하나에서만 나온다. 카드에 적힌 값도 같은 표에서 만든다.
- 움직임은 모두 키프레임(이름을 바꿔 다시 재생). 처음 열 때는 아무것도 움직이지 않는다. 반복(infinite) 없음.
- 동작 줄이기(prefers-reduced-motion)는 lib.BASE_CSS가 끈다 → 키프레임이 없으면 모든 요소가 '끝난 모습'이 되게 그린다.
"""
import sys, json, re, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import page, toolstrip, ic, SANS, SERIF, LIGHT, DARK, write
from flow import (S, scr_overview, scr_category, scr_editor, scr_library, scr_overview_wide, drawer, add_sheet,
                  composer, block, avatar, field, scr_wiki_list, scr_wiki_detail, EDITOR_BLOCKS, WIKI_ALL)


def H(path):
    return "{{ " + path + " }}"


def sc_if(cond, inner, ph=False):
    return f'<sc-if value="{H(cond)}" hint-placeholder-val="{{{{ {"true" if ph else "false"} }}}}">{inner}</sc-if>'


def must(html, old, new):
    assert html.count(old) == 1, f"flow 출력이 바뀜: {old[:60]}"
    return html.replace(old, new)


# ───────────────────────── 모션 값 (하나의 표) ─────────────────────────
# 곡선: Material 3 시스템 토큰(material-web tokens/_md-sys-motion.scss)의 값 그대로.
EZ = {"std": "cubic-bezier(.2,0,0,1)",        # standard (M3 웹 토큰에서는 emphasized도 같은 값)
      "dec": "cubic-bezier(0,0,0,1)",         # standard-decelerate
      "acc": "cubic-bezier(.3,0,1,1)",        # standard-accelerate
      "emDec": "cubic-bezier(.05,.7,.1,1)",   # emphasized-decelerate (들어옴)
      "emAcc": "cubic-bezier(.3,0,.8,.15)",   # emphasized-accelerate (나감)
      "lin": "linear"}                        # 디더 단계 넘김(단계가 고르게)
EZ_NAME = {"std": "표준", "dec": "표준 감속", "acc": "표준 가속", "emDec": "강조 감속", "emAcc": "강조 가속", "lin": "선형"}
DUR = {"pop": .16, "sheet": .2, "screen": .22, "swap": .2, "block": .2, "moment": .9, "morph": .26, "size": .24, "dither": .22}
TOKENS = [  # (무엇, 시간 키, 곡선, 움직임, 쓰는 곳)
    ("팝오버", "pop", "emDec / emAcc", "누른 자리(왼쪽 아래)에서 커짐 · 그 자리로 작아짐", "화자 목록·메뉴"),
    ("사이드 패널", "sheet", "emDec / emAcc", "옆에서 밀어 넣기 · 들어옴 감속 · 나감 가속", "≡ 패널 · 뒤 어둡게 (채택)"),
    ("화면 전환", "screen", "std", "24px 밀기 + 페이드 스루", "개요 → 분류 페이지 · 뒤로"),
    ("내용 교체", "swap", "std", "겹쳐 페이드", "입력 모드 · 펼침 ↔ 커버"),
    ("블록 보내기", "block", "emDec", "14px 올라옴 · 위 블록 밀림", "에디터"),
    ("기준점 확장", "morph", "emDec / emAcc", "누른 것의 모양에서 펼쳐짐 · 닫으면 그 자리로", "+ → 새 문서 시트 (채택) · 카드 → 세부"),
    ("크기 변화", "size", "std", "높이·너비가 부드럽게 늘고 줄기", "시트 칸 추가 · 입력란 넓어짐"),
    ("가운데로 축소", "sheet", "std", "왼쪽 버튼이 제자리 가운데로 작아지고 입력란이 0.06초 뒤 그 밑으로 넓어짐(0.24초)", "장면 모드로 들고 날 때 (채택)"),
    ("화자 전환 링", "moment", "dec", "링 한 번 퍼짐", "순간 효과 ①"),
    ("저장 빛", "moment", "std", "빛 한 번 지나감", "순간 효과 ②"),
]


def sec(k):
    return f"{DUR[k]:.2f}".rstrip("0").rstrip(".") + "초"


def bez(k):
    return EZ[k].replace("cubic-bezier", "")


MOTION_CSS = """@keyframes mvIn{from{opacity:0}to{opacity:1}}
@keyframes mvOut{from{opacity:1}to{opacity:0}}
@keyframes mvAxInR{from{transform:translateX(24px)}to{transform:none}}
@keyframes mvAxOutR{from{transform:none}to{transform:translateX(24px)}}
@keyframes mvAxInL{from{transform:translateX(-24px)}to{transform:none}}
@keyframes mvAxOutL{from{transform:none}to{transform:translateX(-24px)}}
@keyframes mvSlideInL{from{transform:translateX(-100%)}to{transform:none}}
@keyframes mvSlideOutL{from{transform:none}to{transform:translateX(-100%)}}
@keyframes mvSlideInB{from{transform:translateY(100%)}to{transform:none}}
@keyframes mvSlideOutB{from{transform:none}to{transform:translateY(100%)}}
@keyframes mvGrowA{from{max-height:0;margin-top:-12px;opacity:0;transform:translateY(14px)}to{max-height:120px;margin-top:0;opacity:1;transform:none}}
@keyframes mvGrowB{from{max-height:0;margin-top:-12px;opacity:0;transform:translateY(14px)}to{max-height:120px;margin-top:0;opacity:1;transform:none}}
@keyframes mvDraw{from{stroke-dashoffset:var(--len)}to{stroke-dashoffset:0}}
@keyframes mvPopIn{from{opacity:0;transform:scale(.5)}to{opacity:1;transform:none}}
@keyframes mvOpen{from{transform:scaleX(0)}to{transform:none}}
@keyframes mvDrop{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
@keyframes mvFlame{from{opacity:0;transform:scale(.4)}to{opacity:1;transform:none}}
@keyframes mvOutIcon{from{opacity:1;transform:none}to{opacity:0;transform:scale(.92)}}
@keyframes mvRise{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
@keyframes mvSettle{from{opacity:0;transform:scale(.98)}to{opacity:1;transform:none}}
@keyframes mvPopO{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
@keyframes mvPopOOut{from{opacity:1;transform:none}to{opacity:0;transform:scale(.6)}}
@keyframes mvMorphIn{from{clip-path:var(--from)}to{clip-path:var(--to)}}
@keyframes mvMorphOut{from{clip-path:var(--to)}to{clip-path:var(--from)}}
@keyframes mvFieldGrow{from{max-height:0;margin-top:-16px;opacity:0}to{max-height:90px;margin-top:0;opacity:1}}
@keyframes mvFieldShrink{from{max-height:90px;margin-top:0;opacity:1}to{max-height:0;margin-top:-16px;opacity:0}}
@keyframes mvCollapseW{from{width:44px;margin-right:0;opacity:1}to{width:0;margin-right:-8px;opacity:0}}
@keyframes mvExpandW{from{width:0;margin-right:-8px;opacity:0}to{width:44px;margin-right:0;opacity:1}}
@keyframes mvCollapseW2{from{width:44px;margin-right:0}to{width:0;margin-right:-8px}}
@keyframes mvExpandW2{from{width:0;margin-right:-8px}to{width:44px;margin-right:0}}
@keyframes mvShrinkC{0%{transform:scale(1);opacity:1}85%{opacity:1}100%{transform:scale(0);opacity:0}}
@keyframes mvGrowC{0%{transform:scale(0);opacity:0}15%{opacity:1}100%{transform:none;opacity:1}}
@keyframes mvNoteToScene{from{border-radius:14px}to{border-radius:4px}}
@keyframes mvSceneToNote{from{border-radius:4px}to{border-radius:14px}}
@keyframes mvIgnite{0%{transform:scale(.2,0)}100%{transform:none}}
@keyframes mvFlicker{0%{transform:none}20%{transform:skewX(-4deg) scaleY(1.04)}45%{transform:skewX(3deg) scaleY(.97)}70%{transform:skewX(-2deg) scaleY(1.02)}100%{transform:none}}
@keyframes mvCoreFlick{0%{transform:none}30%{transform:translate(-1px,-1px) scale(1.08)}60%{transform:translate(1px,0) scale(.94)}100%{transform:none}}
@keyframes mvSparkPop{0%{opacity:0;transform:scale(0)}40%{opacity:1;transform:scale(1.2)}100%{opacity:0;transform:scale(.6)}}
@keyframes mvFlash{0%{transform:scale(0);opacity:1}45%{transform:scale(26);opacity:1}100%{transform:scale(26);opacity:0}}
@keyframes mvGone{to{opacity:0}}
@keyframes mvTwistIn{from{opacity:0;transform:rotate(-40deg) scale(.3)}to{opacity:1;transform:none}}
@keyframes mvGlint{from{transform:translateX(-20px)}to{transform:translateX(26px)}}
@keyframes mvToScene{from{border-radius:22px;border-color:var(--line2)}to{border-radius:4px;border-color:var(--ink)}}
@keyframes mvToLine{from{border-radius:4px;border-color:var(--ink)}to{border-radius:22px;border-color:var(--line2)}}
a{color:var(--ink)}"""

# 디더: 순서형 Bayer 4×4. 단계 n이면 값이 n보다 작은 칸만 보인다(0 = 다 숨김, 16 = 다 보임).
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
DOT = 3  # 점 한 칸 = 3px (타일 12px)


def bayer_tile(n):
    rects = "".join(f"<rect x='{x}' y='{y}' width='1' height='1'></rect>" for y in range(4) for x in range(4) if BAYER[y][x] < n)
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='4' height='4' shape-rendering='crispEdges'>{rects}</svg>"
    return 'url("data:image/svg+xml,' + svg.replace("<", "%3C").replace(">", "%3E") + '")'


def dither_keyframes(name, rev=False):
    stops = []
    for i in range(17):
        t = bayer_tile(16 - i if rev else i)
        stops.append(f"{i * 100 / 16:.2f}%{{-webkit-mask-image:{t};mask-image:{t}}}")
    return f"@keyframes {name}{{{''.join(stops)}}}"


DITHER_CSS = MOTION_CSS + "\n" + dither_keyframes("mvDitherIn") + "\n" + dither_keyframes("mvDitherOut", True)
DITHER_BOX = f"-webkit-mask-size: {DOT * 4}px {DOT * 4}px; mask-size: {DOT * 4}px {DOT * 4}px; -webkit-mask-repeat: repeat; mask-repeat: repeat; "

EMPTY_TILE = "linear-gradient(transparent, transparent)"  # 다 숨기는 마스크(따옴표 없이 — style 속성 안에 들어간다)

RUN_METHODS = """  run(k, steps) {
    this.tm = this.tm || {};
    (this.tm[k] || []).forEach(clearTimeout);
    this.tm[k] = steps.map(([t, o]) => setTimeout(() => this.setState(o), t));
  }
  componentWillUnmount() { Object.values(this.tm || {}).forEach((a) => a.forEach(clearTimeout)); }"""


# ───────────────────────── 공통 조각 ─────────────────────────
def bare(html):
    """flow.screen()의 테두리를 빼고, 바깥 틀(frame)이 테두리를 그린다(겹쳐 움직일 때 테두리가 따로 놀지 않게)."""
    out = html
    for r in (28, 24):
        out = out.replace(f"border: 1px solid var(--line2); border-radius: {r}px; display: flex", "border: 0; border-radius: 0; display: flex")
    assert out != html, "screen() 테두리를 찾지 못함"
    return out


def frame(inner, w=380, h=820, r=28):
    return (f'<div style="width: {w}px; height: {h}px; flex: none; position: relative; overflow: hidden; border: 1px solid var(--line2); '
            f'border-radius: {r}px; background: var(--bg)">{inner}</div>')


def layer(html, style="", z=1, hidden=None):
    ah = ""
    if hidden:
        ah = f' aria-hidden="{hidden if hidden in ("true", "false") else H(hidden)}"'
    return f'<div{ah} style="position: absolute; inset: 0; z-index: {z}; {style}">{html}</div>'


def replay_btn(fn, name):
    return (f'<button type="button" onClick="{H(fn)}" aria-label="{name} 다시 보기" style="min-height: 40px; border: 1px solid var(--line2); border-radius: 999px; '
            f'background: var(--surf); color: var(--ink); padding: 0 14px 0 10px; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 600; flex: none">'
            f'{ic("restore", 16)}다시 보기</button>')


def head(title, desc, hint, W, Hh, extra=""):
    return (f'<div style="{H("vars")} width: {W}px; height: {Hh}px; overflow: hidden; background: var(--bg); color: var(--ink); font-family: {SANS}">'
            + toolstrip(hint)
            + f'<div style="padding: 36px 48px 40px; display: flex; flex-direction: column; gap: 32px">'
            + f'<div style="display: flex; flex-direction: column; gap: 6px"><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{title}</h1>'
            + f'<p style="margin: 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 980px">{desc}</p></div>{extra}')


def tail():
    return '</div></div>'


def link(url, label):
    return f'<a href="{url}" target="_blank" rel="noopener" style="color: var(--ink)">{label}</a>'


SRC_M3 = "https://github.com/material-components/material-web/blob/main/tokens/versions/v0_192/_md-sys-motion.scss"
SRC_SPLASH = "https://developer.android.com/develop/ui/views/launch/splash-screen"
SRC_ICON = "https://developer.android.com/develop/ui/views/launch/icon_design_adaptive"
SRC_RM = "https://developer.mozilla.org/docs/Web/CSS/@media/prefers-reduced-motion"


# ───────────────────────── 1. 전환 · 모션 ─────────────────────────
CARD_HEAD = 170


def demo_card(name, meta, desc, play, step, frame_html, w=382, more=()):
    return (f'<section aria-label="{name}" style="width: {w}px; flex: none; display: flex; flex-direction: column; gap: 14px">'
            f'<div style="height: {CARD_HEAD}px; box-sizing: border-box; display: flex; flex-direction: column; gap: 6px">'
            f'<h2 style="margin: 0; font: 700 19px/1.3 {SERIF}">{name}</h2>'
            f'<span style="font-size: 12px; font-weight: 600; line-height: 1.5; color: var(--ink2); font-variant-numeric: tabular-nums">{meta}</span>'
            f'<p style="margin: 0; font-size: 13px; line-height: 1.55; color: var(--ink2); max-width: 380px">{desc}</p>'
            f'<div style="display: flex; align-items: center; gap: 12px; margin-top: auto">{replay_btn(play, name)}'
            + "".join(f'<button type="button" onClick="{H(fn)}" style="min-height: 40px; border: 0; border-radius: 999px; background: transparent; color: var(--ink); padding: 0 10px; font-size: 13px; font-weight: 600; text-decoration: underline; text-underline-offset: 3px">{lb}</button>' for fn, lb in more)
            + f'<span role="status" style="font-size: 13px; color: var(--ink2)">{H(step)}</span></div></div>{frame_html}</section>')


def speaker_popover():
    """화자 고르기 팝오버. flow에 없는 표면이라 composer_board의 첨부 메뉴와 같은 모양으로만 그린다(남은 문제로 보고)."""
    roles = dict(WIKI_ALL["인물"])
    rows = ""
    for n in ("하늬", "무진", "여울"):
        cur = n == "하늬"
        rows += (f'<button type="button" aria-pressed="{"true" if cur else "false"}" style="width: 100%; min-height: 48px; border: 0; border-radius: 12px; display: flex; align-items: center; gap: 10px; '
                 f'padding: 0 10px; text-align: left; {"background: var(--sel); color: var(--onSel)" if cur else "background: transparent; color: var(--ink)"}">{avatar(n, 30)}'
                 f'<span style="display: flex; flex-direction: column"><b style="font-size: 14px; font-weight: 600">{n}</b><span style="font-size: 11px; color: var(--ink2)">{roles[n]}</span></span></button>')
    return (f'<div role="dialog" aria-label="화자 고르기" style="position: absolute; left: 12px; bottom: 120px; z-index: 6; width: 220px; box-sizing: border-box; background: var(--surf); '
            f'border: 1px solid var(--line); border-radius: 18px; padding: 6px; box-shadow: 0 8px 24px rgba(0,0,0,.12); transform-origin: 24px 100%; '
            f'{H("rg.popAnim")}">{rows}</div>')


def token_card(w):
    rows = "".join(
        f'<tr style="border-top: 1px solid var(--line)"><td style="padding: 9px 8px 9px 0; font-weight: 600; white-space: nowrap">{n}</td>'
        f'<td style="padding: 9px 8px; white-space: nowrap; font-variant-numeric: tabular-nums">{sec(k)}</td>'
        f'<td style="padding: 9px 0 9px 8px; color: var(--ink2)">{" / ".join(EZ_NAME[c] for c in cv.split(" / "))}<br>'
        f'<span style="font-size: 11px">{" · ".join(bez(c) for c in cv.split(" / "))}</span><br>{mv}</td></tr>'
        for n, k, cv, mv, _ in TOKENS)
    rules = ["반복 없음. 누를 때만 움직이고, 끝나면 멈춘다.",
             "순간 효과는 화자 전환 링·저장 빛 두 가지뿐, 각 0.9초 한 번.",
             "들어올 때 감속, 나갈 때 가속. 나가는 쪽은 먼저 사라진다(0.08초).",
             "동작 줄이기(시스템 애니메이션 끔)면 모두 끄고 바로 바뀐다."]
    compose = ("CubicBezierEasing(0.2f, 0f, 0f, 1f) · 표준<br>CubicBezierEasing(0.05f, 0.7f, 0.1f, 1f) · 강조 감속<br>"
               "CubicBezierEasing(0.3f, 0f, 0.8f, 0.15f) · 강조 가속<br>CubicBezierEasing(0f, 0f, 0f, 1f) · 표준 감속")
    return (f'<section aria-label="모션 값" style="width: {w}px; flex: none; box-sizing: border-box; border: 1px solid var(--line); border-radius: 24px; background: var(--surf); '
            f'padding: 24px 26px; display: flex; flex-direction: column; gap: 18px; align-self: stretch">'
            f'<div style="display: flex; flex-direction: column; gap: 4px"><h2 style="margin: 0; font: 700 21px/1.3 {SERIF}">모션 값</h2>'
            f'<span style="font-size: 13px; line-height: 1.5; color: var(--ink2)">카드의 값은 모두 이 표 하나에서 나온다. 곡선은 Material 3 시스템 토큰.</span></div>'
            f'<table style="border-collapse: collapse; font-size: 13px; line-height: 1.45"><thead><tr style="text-align: left; font-size: 12px; color: var(--ink2)">'
            f'<th style="padding: 0 8px 6px 0; font-weight: 600">무엇</th><th style="padding: 0 8px 6px; font-weight: 600">시간</th><th style="padding: 0 0 6px 8px; font-weight: 600">곡선 · 움직임</th></tr></thead>'
            f'<tbody>{rows}</tbody></table>'
            f'<div style="display: flex; flex-direction: column; gap: 6px"><h3 style="margin: 0; font-size: 14px">규칙</h3>'
            f'<ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65">{"".join(f"<li>{r}</li>" for r in rules)}</ul></div>'
            f'<div style="display: flex; flex-direction: column; gap: 6px"><h3 style="margin: 0; font-size: 14px">Compose로 옮길 때</h3>'
            f'<span style="font: 12px/1.7 ui-monospace, Menlo, monospace; color: var(--ink2)">{compose}</span></div></section>')


def transitions_board():
    ov = bare(scr_overview())
    cat = bare(scr_category())

    # 1 화면 밀기: 바깥 = 밀기(0.22초), 안 = 페이드(나가는 쪽 0.08초 먼저, 들어오는 쪽 0.08초 뒤 0.14초)
    def ax(html, key, z):
        return layer(f'<div style="position: absolute; inset: 0; {H(key + "F")}">{html}</div>', H(key + "M"), z, key + "Hid")
    f_push = frame(ax(ov, "push.a", 1) + ax(cat, "push.b", 2))

    # 2 사이드 패널: flow.drawer()의 어둡게를 떼어 내 따로 페이드
    d = must(drawer("개요"), '<div style="flex: 1; background: var(--scrim)"></div>', '<div style="flex: 1"></div>')
    f_drw = frame(layer(ov) + layer("", "background: var(--scrim); " + H("drw.scrim"), 4, "true") + layer(d, H("drw.panel"), 5, "drw.hid"))

    # 3 시트 (2026-12-08 채택: + 에서 펼치기). 시트 판이 + 버튼 모양(clip-path)에서 펼쳐지고, 닫으면 + 자리로 줄어든다.
    sh = add_sheet(S(), name="")
    sh = must(sh, "background: var(--scrim); display: flex; flex-direction: column; justify-content: flex-end", "display: flex; flex-direction: column; justify-content: flex-end")
    sh = must(sh, '<div style="background: var(--surf); border-radius: 24px 24px 0 0;',
              '<div style="--from: inset(calc(100% - 76px) 16px 20px calc(100% - 142px) round 18px); --to: inset(0 round 24px 24px 0 0); '
              + H("sht.morph") + ' background: var(--surf); border-radius: 24px 24px 0 0;')
    f_sht = frame(layer(ov) + layer("", H("sht.scrim"), 4, "true") + sc_if("sht.show", layer(sh, "", 5)))

    # 4 내용 교체: scr_editor는 mode 인자가 없어 입력란만 바꿔 끼운다. 이전 모드를 아래에 두고 새 모드를 위에서 페이드.
    ed = bare(scr_editor())
    base_comp = composer(S(), "", "하늬")
    md = ""
    for k, m in (("line", "대사"), ("note", "지침"), ("scene", "장면")):
        html = must(ed, base_comp, composer(S(), "", "하늬", mode=m))
        md += sc_if(f"md.prev_{k}", layer(html, "", 1, "true"))
        md += sc_if(f"md.cur_{k}", layer(html, H("md.anim"), 2), k == "line")
    f_md = frame(md)

    # 5 블록 보내기
    last = block(*EDITOR_BLOCKS[-1])
    pre = bare(scr_editor(blocks=EDITOR_BLOCKS[:-1], text=EDITOR_BLOCKS[-1][2]))
    post = must(bare(scr_editor()), last, f'<div style="flex: none; overflow: hidden; {H("snd.anim")}">{last}</div>')
    f_snd = frame(sc_if("snd.pre", layer(pre)) + sc_if("snd.post", layer(post), True))

    # 6 화자 전환 링
    ed_h = bare(scr_editor(who="하늬"))
    tag = 'aria-label="화자 바꾸기 (지금 무진)" style="'
    ed_m = must(bare(scr_editor(who="무진")), tag, tag + "border-radius: 999px; " + H("rg.anim") + " ")
    f_rg = frame(sc_if("rg.h", layer(ed_h)) + sc_if("rg.m", layer(ed_m), True) + sc_if("rg.pop", speaker_popover()))

    # 7 저장 빛 (editor 본보기와 같은 빛)
    tgt = block(*EDITOR_BLOCKS[1])
    sweep = ('<div aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none; background: linear-gradient(90deg, transparent 0%, var(--g2) 60%, var(--g1) 72%, transparent 74%); '
             f'opacity: .35; animation: cvSweep {DUR["moment"]}s {EZ["std"]} forwards"></div>')
    ed_sv = must(bare(scr_editor()), tgt, f'<div style="position: relative; overflow: hidden; border-radius: 10px; margin: -6px -8px; padding: 6px 8px">{tgt}{sc_if("sv.on", sweep)}</div>')
    f_sv = frame(layer(ed_sv))

    # 8 펼침 ↔ 커버
    cover, wide = bare(scr_overview()), bare(scr_overview_wide())
    f_fd = ('<div style="width: 882px; height: 822px; position: relative; flex: none">'
            + sc_if("fd.cover", f'<div style="position: absolute; left: 0; top: 0; {H("fd.anim")}">{frame(cover)}</div>')
            + sc_if("fd.wide", f'<div style="position: absolute; left: 0; top: 0; {H("fd.anim")}">{frame(wide, 880, 800, 24)}</div>', True)
            + '</div>')

    # ── 더하기(사용자 요청 2026-12-08): 디더 · 부드러운 확장 · 기준점 ──
    # 11 카드 → 세부 (컨테이너 변형): 위키 목록의 「유리등」 카드 모양에서 세부 화면이 펼쳐진다.
    wl = bare(scr_wiki_list())
    wd = bare(scr_wiki_detail())
    t, l, b = CARD_RECT
    morph = (f'--from: inset({t}px {l}px calc(100% - {b}px) {l}px round 16px); --to: inset(0 round 0); ')
    f_ct = frame(layer(wl) + sc_if("ct.on", layer(f'<div style="position: absolute; inset: 0; {H("ct.fade")}">{wd}</div>', morph + "background: var(--surf); " + H("ct.clip"), 2)))

    # 12 시트 높이: 분류를 장소 → 인물로 바꾸면 「소속」 칸이 생기며 시트가 부드럽게 커지고, 되돌리면 줄어든다.
    affil = field("소속 (선택)", placeholder="예: 북해 연합 › 등불조합")
    def kind_sheet(kind):
        x = add_sheet(S(), name="안개해" if kind == "장소" else "단비", kind=kind)
        x = must(x, "background: var(--scrim); ", "")
        return x
    sp_place = kind_sheet("장소")
    sp_place = must(sp_place, '<div style="display: flex; gap: 10px">',
                    sc_if("sz.ghost", f'<div aria-hidden="true" style="overflow: hidden; max-height: 0; margin-top: -16px; opacity: 0; {H("sz.shrink")}">{affil}</div>')
                    + '<div style="display: flex; gap: 10px">')
    sp_person = must(kind_sheet("인물"), affil, f'<div style="overflow: hidden; {H("sz.grow")}">{affil}</div>')
    f_sz = frame(layer(ov) + layer("", "background: var(--scrim)", 3, "true")
                 + sc_if("sz.place", layer(sp_place, "", 4), True) + sc_if("sz.person", layer(sp_person, "", 4)))

    # 13 입력란 넓어짐 (사용자 2026-12-08): 장면 모드로 들고 날 때 왼쪽 버튼(프로필 · 첨부)이 제자리 가운데로 작아지고, 입력란이 그 밑으로 넓어진다.
    #   디더 안(가·나)은 사용자가 되돌림. 세 안(기존 투명도 / 다 / 라 + 반짝) 가운데 「다」 채택(사용자 2026-12-08), 나머지는 뺌.
    #   버튼은 자리(44px 칸) 안에 절대 위치로 두어, 칸이 줄어도 버튼 중심은 움직이지 않는다(입력란이 그 밑으로 들어옴).
    #   순서: 대사 → 장면 → 지침 → 장면 → 대사 (프로필과 첨부 둘 다 본다). 끝 모습은 정적 스타일로도 적어 둔다.
    def left_btn(mode):
        c = composer(S(), "", "하늬", mode=mode)
        lab = "화자 바꾸기 \\(지금 하늬\\)" if mode == "대사" else "첨부 \\("
        return c, re.search(r'<button type="button" aria-label="' + lab + r'.*?</button>', c, re.S).group(0)
    c_line, spk = left_btn("대사")
    c_note, att = left_btn("지침")
    row_open = '<div style="display: flex; gap: 8px; align-items: center">'
    box = '<div style="flex: 1; min-height: 44px; '
    def slot(inner, v, kind, static_w, static_b, extra=""):
        return (f'<div aria-hidden="{"true" if kind == "shrink" else "false"}" style="position: relative; flex: none; width: {static_w}; height: 44px; {"margin-right: -8px; " if kind == "shrink" else ""}{H(f"cw.{v}W{kind}")}">'
                f'<span style="position: absolute; left: 0; top: 0; z-index: 2; display: inline-flex; transform-origin: 50% 50%; {static_b}{H(f"cw.{v}B{kind}")}">{inner}</span>{extra}</div>')
    def cw_frame(v):
        ghost = sc_if("cw.fromLine", spk) + sc_if("cw.fromNote", att)
        hidden_b = "transform: scale(0); opacity: 0; "
        cs = composer(S(), "", "하늬", mode="장면")
        cs = must(cs, row_open, row_open + slot(ghost, v, "shrink", "0", hidden_b))
        cs = must(cs, box, box + H("cw.boxS") + " ")
        cl = must(must(c_line, spk, slot(spk, v, "grow", "44px", "")), box, box + H("cw.boxL") + " ")
        cn = must(must(c_note, att, slot(att, v, "grow", "44px", "")), box, box + H("cw.boxN") + " ")
        return frame(sc_if("cw.line", layer(must(ed, base_comp, cl)), True) + sc_if("cw.note", layer(must(ed, base_comp, cn)))
                     + sc_if("cw.scene", layer(must(ed, base_comp, cs))))
    f_cw = cw_frame("shrink")

    S_ = lambda k, c: f"{sec(k)} · {EZ_NAME[c]} {bez(c)}"
    cards = [
        ("화면 밀기", f"{S_('screen', 'std')} · 24px 밀기 + 페이드 스루", "개요에서 「인물」을 누르면 분류 페이지가 오른쪽에서 밀려 들어온다. 뒤로는 거꾸로.", "pushPlay", "push.step", f_push),
        ("사이드 패널 · 밀어 넣기 (채택)", f"{sec('sheet')} · 열기 {EZ_NAME['emDec']} {bez('emDec')} · 닫기 {EZ_NAME['emAcc']} {bez('emAcc')}", "왼쪽 위 ≡를 누르면 패널이 왼쪽에서 밀려 들어온다. 뒤는 어두워진다. 바깥을 누르거나 뒤로 하면 닫힌다.", "drwPlay", "drw.step", f_drw),
        ("시트 · + 에서 펼치기 (채택)", f"열기 {sec('morph')} {EZ_NAME['emDec']} · 닫기 {sec('sheet')} {EZ_NAME['emAcc']} · 어둡게 {EZ_NAME['std']}", "오른쪽 아래 「+ 새 문서」를 누르면 시트가 그 버튼 모양에서 펼쳐진다. 닫으면 + 자리로 줄어든다.", "shtPlay", "sht.step", f_sht),
        ("내용 교체 · 입력 모드", f"{S_('swap', 'std')} · 겹쳐 페이드", "대사 ↔ 지침. 입력란 모양과 왼쪽 버튼(프로필 · 첨부)만 겹쳐 바뀐다. 장면으로 들고 날 때는 아래 「입력란 넓어짐」.", "mdPlay", "md.step", f_md),
        ("블록 보내기", f"{S_('block', 'emDec')} · 14px 올라옴", "보낸 블록이 아래에서 올라오고, 위 블록은 그만큼 밀려 올라간다.", "sndPlay", "snd.step", f_snd),
        ("화자 전환 링", f"팝오버 {sec('pop')} 왼쪽 아래 기준 커짐·줄어듦 · 링 {sec('moment')} 한 번 {EZ_NAME['dec']} {bez('dec')}", "프로필을 누르면 목록이 프로필 자리(왼쪽 아래)에서 커지고, 고르면 그 자리로 줄어든 뒤 새 프로필에 링이 한 번 퍼진다.", "rgPlay", "rg.step", f_rg),
        ("저장 빛", f"{sec('moment')} 한 번 · {EZ_NAME['std']} {bez('std')}", "블록을 고쳐 저장하면 그 블록 위로 빛이 한 번 지나간다.", "svPlay", "sv.step", f_sv),
        ("펼침 ↔ 커버", f"{S_('swap', 'std')} · 내용만 페이드", "접고 펴면 화면 크기는 시스템이 바꾼다. 앱은 내용만 페이드하고 보던 자리를 그대로 둔다.", "fdPlay", "fd.step", f_fd, 882),
        ("카드 → 세부 · 컨테이너 변형", f"열기 {sec('morph')} {EZ_NAME['emDec']} · 닫기 {sec('sheet')} {EZ_NAME['emAcc']}",
         "위키 「유리등」 카드가 그 자리에서 세부 화면으로 커진다. 뒤로 하면 카드 자리로 줄어든다.", "ctPlay", "ct.step", f_ct),
        ("시트 높이 · 부드러운 확장", f"{S_('size', 'std')}",
         "분류를 장소 → 인물로 바꾸면 「소속」 칸이 생기며 시트가 부드럽게 늘고, 되돌리면 줄어든다.", "szPlay", "sz.step", f_sz),
        ("입력란 넓어짐 · 장면 모드 · 가운데로 축소 (채택)", f"버튼 {sec('sheet')} {EZ_NAME['std']} · 너비 {S_('size', 'std')}",
         "장면을 고르면 왼쪽 버튼(대사 = 프로필, 지침 = 첨부)이 제자리 가운데로 작아지고 입력란이 그 밑으로 넓어진다. 장면에서 나오면 거꾸로. 대사 → 장면 → 지침 → 장면 → 대사.",
         "cwPlay", "cw.step", f_cw, 382, (("cwSlowPlay", "느리게 ×5"),)),
    ]
    html_cards = [demo_card(*c) for c in cards]
    gap = 40
    row2_w = 788 + 382 * 4 + gap * 4
    tok_w = row2_w - (382 * 4 + gap * 4)
    sub = (f'<div style="display: flex; flex-direction: column; gap: 4px; border-top: 1px solid var(--line); padding-top: 24px">'
           f'<h2 style="margin: 0; font: 700 22px/1.3 {SERIF}">부드러운 확장 · 장면 모드 입력란</h2>'
           f'<p style="margin: 0; font-size: 14px; line-height: 1.6; color: var(--ink2)">디더는 쓰지 않는다(일반 페이드 채택, 입력란 디더 안도 되돌림). 입력란은 「다 · 가운데로 작아짐」 채택(2026-12-08) — 기존 투명도 안과 반짝 실험안은 뺐다. 열기와 닫기를 짝으로 보여 준다. '
           f'동작 줄이기면 모두 바로 바뀐다(디더·확장 없이).</p></div>')
    row = lambda items: f'<div style="display: flex; gap: {gap}px; align-items: flex-start">{"".join(items)}</div>'
    W = 48 * 2 + row2_w
    Hh = TRANS_H
    sources = (f'<div style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; line-height: 1.6; color: var(--ink2); border-top: 1px solid var(--line); padding-top: 18px">'
               f'<b style="color: var(--ink); font-size: 14px">출처</b>'
               f'<span>곡선 값: Material 3 시스템 모션 토큰 — {link(SRC_M3, "material-web tokens/_md-sys-motion.scss")}. 웹 토큰에서 emphasized와 standard는 같은 cubic-bezier(.2,0,0,1)이다.</span>'
               f'<span>동작 줄이기: {link(SRC_RM, "MDN · prefers-reduced-motion")}. 앱에서는 시스템의 「애니메이션 삭제」 설정을 따른다.</span>'
               f'<span>시간 값(0.16 · 0.2 · 0.22 · 0.9초)은 시안 A에서 정한 값(0.26·0.24초는 이번에 더한 확장용). M3 시간 토큰(0.05~1초) 가운데 짧은 쪽이다.</span></div>')
    body = (head("전환 · 모션",
                 "기기 화면 안에서 실제로 움직인다. 카드마다 「다시 보기」. 모든 움직임은 누를 때 한 번만 일어나고, 반복하지 않는다. "
                 "순간 효과는 화자 전환 링과 저장 빛 두 가지뿐이다. 동작 줄이기 설정이면 움직임 없이 바로 바뀐다. "
                 "결정(2026-12-08): 시트 = + 에서 펼치기 · 사이드 패널 = 밀어 넣기 · 나타나고 사라지기 = 일반 페이드.",
                 "카드마다 「다시 보기」를 누르세요 · 동작 줄이기 설정이면 움직임 없이 바로 바뀝니다", W, Hh)
            + row(html_cards[:4] + [token_card(tok_w)]) + row(html_cards[4:8]) + sub + row(html_cards[8:]) + sources + tail())

    init = dict(push=False, pushN=0, pushStep="개요", drw=False, drwN=0, drwStep="닫힘", sht="idle", shtStep="닫힘",
                mode="line", mdPrev="line", mdAnim=False, mdStep="대사", sent=True, sendN=0, sndStep="보냄",
                rgWho="무진", rgPop="none", rgN=0, rgStep="무진", svOn=False, svStep="대기", wide=True, fdN=0, fdStep="펼침",
                ct="idle", ctStep="목록", sz="place", szN=0, szStep="장소", cw="line", cwPrev="line", cwN=0, cwSlow=False, cwStep="대사")
    logic = f"""    const s = this.state;
    const EZ = {json.dumps(EZ)};
    const DUR = {json.dumps(DUR)};
    const go = (k, steps) => () => this.run(k, steps);
    const A = (name, sec, ez, delay) => 'animation: ' + name + ' ' + sec + 's ' + ez + ' ' + (delay || 0) + 's both;';
    // 화면 밀기: 나가는 쪽 0.08초 먼저 사라지고, 들어오는 쪽은 0.08초 뒤 0.14초에 나타난다(페이드 스루)
    const fOut = 'opacity: 0;' + A('mvOut', .08, 'linear'), fIn = A('mvIn', .14, 'linear', .08), sc = DUR.screen;
    let push;
    if (!s.pushN) push = {{ aM: '', aF: '', bM: 'pointer-events: none;', bF: 'opacity: 0;', aHid: 'false', bHid: 'true' }};
    else if (s.push) push = {{ aM: 'pointer-events: none;' + A('mvAxOutL', sc, EZ.std), aF: fOut, bM: A('mvAxInR', sc, EZ.std), bF: fIn, aHid: 'true', bHid: 'false' }};
    else push = {{ aM: A('mvAxInL', sc, EZ.std), aF: fIn, bM: 'pointer-events: none;' + A('mvAxOutR', sc, EZ.std), bF: fOut, aHid: 'false', bHid: 'true' }};
    push.step = s.pushStep;
    // 덮개(사이드 패널·시트) 공통: 처음엔 닫힌 모습 그대로, 열 때 강조 감속, 닫을 때 강조 가속.
    // 나가는 쪽은 끝난 모습을 정적 스타일로도 적어 둔다 → 동작 줄이기(애니메이션 끔)여도 바로 그 모습이 된다.
    const cover = (open, n, inK, outK, hidden) => !n
      ? {{ panel: hidden, scrim: 'opacity: 0; pointer-events: none;', hid: 'true', wrap: 'pointer-events: none;' }}
      : open
        ? {{ panel: A(inK, DUR.sheet, EZ.emDec), scrim: A('mvIn', DUR.sheet, EZ.std), hid: 'false', wrap: '' }}
        : {{ panel: hidden + A(outK, DUR.sheet, EZ.emAcc), scrim: 'opacity: 0; pointer-events: none;' + A('mvOut', DUR.sheet, EZ.std), hid: 'true', wrap: 'pointer-events: none;' }};
    const drw = cover(s.drw, s.drwN, 'mvSlideInL', 'mvSlideOutL', 'transform: translateX(-100%); pointer-events: none;');
    drw.step = s.drwStep;
    const md = {{ anim: s.mdAnim ? A('cvFade', DUR.swap, EZ.std) : '', step: s.mdStep }};
    ['line', 'note', 'scene'].forEach((k) => {{ md['cur_' + k] = s.mode === k; md['prev_' + k] = s.mdPrev === k && s.mdPrev !== s.mode; }});
    const snd = {{ pre: !s.sent, post: s.sent, step: s.sndStep,
      anim: s.sendN ? 'animation: ' + (s.sendN % 2 ? 'mvGrowA' : 'mvGrowB') + ' ' + DUR.block + 's ' + EZ.emDec + ' backwards;' : '' }};
    const rg = {{ h: s.rgWho === '하늬', m: s.rgWho === '무진', pop: s.rgPop !== 'none', step: s.rgStep,
      popAnim: s.rgPop === 'open' ? A('mvPopO', DUR.pop, EZ.emDec) : s.rgPop === 'close' ? 'opacity: 0;' + A('mvPopOOut', DUR.pop, EZ.emAcc) : '',
      anim: s.rgN ? 'animation: ' + (s.rgN % 2 ? 'cvRingA' : 'cvRingB') + ' ' + DUR.moment + 's ' + EZ.dec + ';' : '' }};
    const fd = {{ cover: !s.wide, wide: s.wide, step: s.fdStep, anim: s.fdN ? A('cvFade', DUR.swap, EZ.std) : '' }};
    const morph = (inn, out) => inn ? A('mvMorphIn', DUR.morph, EZ.emDec) : out ? 'clip-path: var(--from);' + A('mvMorphOut', DUR.sheet, EZ.emAcc) : '';
    const sht = {{ step: s.shtStep, show: s.sht !== 'idle', morph: morph(s.sht === 'in', s.sht === 'out'),
      scrim: 'background: var(--scrim);' + (s.sht === 'in' ? A('mvIn', DUR.morph, EZ.std) : s.sht === 'out' ? 'opacity: 0; pointer-events: none;' + A('mvOut', DUR.sheet, EZ.std) : 'opacity: 0; pointer-events: none;') }};
    const ct = {{ on: s.ct !== 'idle', step: s.ctStep, clip: morph(s.ct === 'in', s.ct === 'out'),
      fade: s.ct === 'in' ? A('mvIn', DUR.morph * .6, 'linear', DUR.morph * .2) : s.ct === 'out' ? 'opacity: 0;' + A('mvOut', DUR.sheet * .5, 'linear') : '' }};
    const sz = {{ place: s.sz !== 'person', person: s.sz === 'person', ghost: s.sz === 'shrink', step: s.szStep,
      grow: s.szN && s.sz === 'person' ? 'animation: mvFieldGrow ' + DUR.size + 's ' + EZ.std + ' backwards;' : '',
      shrink: s.sz === 'shrink' ? A('mvFieldShrink', DUR.size, EZ.std) : '' }};
    // 입력란: 버튼은 제자리 가운데로 작아짐(표준 0.2초 — 강조 가속은 짧은 시간에 끝에 몰려 작아지는 게 안 보임), 칸 너비는 0.06초 뒤. 나올 때는 칸이 먼저 생기고 버튼이 커짐.
    const k = s.cwSlow ? 5 : 1, on = s.cwN > 0, toS = on && s.cw === 'scene', fromS = on && s.cwPrev === 'scene' && s.cw !== 'scene';
    const T = (name, t, ez, d) => name + ' ' + (t * k) + 's ' + ez + ' ' + ((d || 0) * k) + 's both';
    const an = (...xs) => 'animation: ' + xs.join(', ') + ';';
    const cw = {{ line: s.cw === 'line', note: s.cw === 'note', scene: s.cw === 'scene', step: s.cwStep,
      fromLine: s.cwPrev === 'line', fromNote: s.cwPrev === 'note',
      boxS: toS ? an(T(s.cwPrev === 'note' ? 'mvNoteToScene' : 'mvToScene', DUR.size, EZ.std)) : '',
      boxL: fromS && s.cw === 'line' ? an(T('mvToLine', DUR.size, EZ.std)) : '',
      boxN: fromS && s.cw === 'note' ? an(T('mvSceneToNote', DUR.size, EZ.std)) : '' }};
    ['shrink'].forEach((v) => {{
      const sh = T('mvShrinkC', DUR.sheet, EZ.std);
      const gr = T('mvGrowC', DUR.sheet, EZ.std, .06);
      cw[v + 'Wshrink'] = toS ? an(T('mvCollapseW2', DUR.size, EZ.std, .06)) : '';
      cw[v + 'Bshrink'] = toS ? an(sh) : '';
      cw[v + 'Wgrow'] = fromS ? an(T('mvExpandW2', DUR.size, EZ.std)) : '';
      cw[v + 'Bgrow'] = fromS ? an(gr) : '';
    }});
    return {{ ...base, push, drw, sht, md, snd, rg, fd, ct, sz, cw, sv: {{ on: s.svOn, step: s.svStep }},
      pushPlay: go('push', [[0, {{ push: true, pushN: s.pushN + 1, pushStep: '개요 → 인물' }}], [1500, {{ push: false, pushN: s.pushN + 2, pushStep: '뒤로 · 인물 → 개요' }}], [2200, {{ pushStep: '개요' }}]]),
      drwPlay: go('drw', [[0, {{ drw: true, drwN: s.drwN + 1, drwStep: '열기' }}], [1700, {{ drw: false, drwN: s.drwN + 2, drwStep: '닫기' }}], [2100, {{ drwStep: '닫힘' }}]]),
      shtPlay: go('sht', [[0, {{ sht: 'in', shtStep: '+ → 새 문서 시트' }}], [1500, {{ sht: 'out', shtStep: '닫기 → + 자리로' }}], [1500 + DUR.sheet * 1000 + 20, {{ sht: 'idle', shtStep: '닫힘' }}]]),
      mdPlay: go('md', [[0, {{ mode: 'line', mdPrev: 'line', mdAnim: false, mdStep: '대사' }}], [700, {{ mode: 'note', mdPrev: 'line', mdAnim: true, mdStep: '대사 → 지침' }}],
        [1700, {{ mode: 'line', mdPrev: 'note', mdStep: '지침 → 대사' }}]]),
      sndPlay: go('snd', [[0, {{ sent: false, sndStep: '보내기 전' }}], [800, {{ sent: true, sendN: s.sendN + 1, sndStep: '보냄 · 새 블록' }}]]),
      rgPlay: go('rg', [[0, {{ rgWho: '하늬', rgPop: 'none', rgStep: '하늬' }}], [500, {{ rgPop: 'open', rgStep: '프로필 → 화자 목록' }}],
        [1400, {{ rgPop: 'close', rgStep: '무진 고름 · 프로필로 줄어듦' }}],
        [1400 + DUR.pop * 1000, {{ rgPop: 'none', rgWho: '무진', rgN: s.rgN + 1, rgStep: '무진 · 링 한 번' }}]]),
      ctPlay: go('ct', [[0, {{ ct: 'in', ctStep: '카드 → 세부' }}], [1500, {{ ct: 'out', ctStep: '뒤로 → 카드 자리로' }}], [1500 + DUR.sheet * 1000 + 20, {{ ct: 'idle', ctStep: '목록' }}]]),
      szPlay: go('sz', [[0, {{ sz: 'place', szStep: '장소' }}], [700, {{ sz: 'person', szN: s.szN + 1, szStep: '장소 → 인물 · 소속 칸이 생김' }}],
        [2000, {{ sz: 'shrink', szStep: '인물 → 장소 · 줄어듦' }}], [2000 + DUR.size * 1000 + 40, {{ sz: 'place', szStep: '장소' }}]]),
      cwPlay: () => this.playCw(false), cwSlowPlay: () => this.playCw(true),
      svPlay: go('sv', [[0, {{ svOn: false, svStep: '저장' }}], [40, {{ svOn: true, svStep: '저장 · 빛 한 번' }}], [1000, {{ svOn: false, svStep: '대기' }}]]),
      fdPlay: go('fd', [[0, {{ wide: true, fdN: 0, fdStep: '펼침' }}], [600, {{ wide: false, fdN: s.fdN + 1, fdStep: '접음 → 커버' }}], [2300, {{ wide: true, fdN: s.fdN + 2, fdStep: '폄 → 펼침' }}]])
    }};"""
    return ("motion/Transitions.dc.html",
            page("전환 · 모션", W, Hh, body, logic, extra_css=DITHER_CSS, state_init=json.dumps(init, ensure_ascii=False), methods=RUN_METHODS + CW_METHOD),
            (W, Hh), init)


# ───────────────────────── 아이콘 그림 (108dp 캔버스) ─────────────────────────
# 아이콘은 테마를 따르지 않는 고정 자산이라 hex를 쓴다(lib 팔레트 값에서만 가져옴).
INK, ON_INK, PAPER = LIGHT["ink"], DARK["ink"], LIGHT["surf"]
VIO, VIO_L, GOLD = LIGHT["p"], DARK["p"], LIGHT["mark"]


def _st(a, k):
    return (a or {}).get(k, "")


# ── 새 아이콘 두 안 (사용자 제안 2026-12-08). 이전 다섯 안(유리등·이음·대본·보랏빛 등불·펼침)은 모두 보류 → git 기록에.
FIRE = dict(outer="#6A4FE0", shade="#4A35B5", mid="#3E7BF2", core="#DCE9FF")  # 보라 겉불 · 셀 그림자 한 단 · 파란 속불 · 옅은 심지
NIGHT = "#16151F"  # 푸른 불 바탕(먹보다 살짝 푸름)
FACET = ("#C4B8F4", "#7B66E0", "#5B47C8", "#3B2C8C")  # 크리스탈 면: 왼위(빛) · 오른위 · 왼아래 · 오른아래(그늘)


def P(pts):
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + "Z"


def pinwheel(a=13, b=9, w=11, cx=54, cy=54):
    """마름모(크리스탈) 둘레에 사다리꼴 4개. 변마다 한쪽으로 길게 늘려(다음 사다리꼴의 시작선까지) 바람개비처럼 꼬인 모양.
    사다리꼴 = 마름모 꼭짓점 → 늘린 끝 → 바깥 모서리 → 바깥 시작. 바깥 선은 변과 평행(너비 w)."""
    import math
    V = [(cx, cy - a), (cx + b, cy), (cx, cy + a), (cx - b, cy)]
    n = 4
    sub = lambda p, q: (p[0] - q[0], p[1] - q[1])
    add = lambda p, q: (p[0] + q[0], p[1] + q[1])
    mul = lambda p, k: (p[0] * k, p[1] * k)
    def unit(p):
        l = math.hypot(*p); return (p[0] / l, p[1] / l)
    def inter(p, d, q, e):
        den = d[0] * e[1] - d[1] * e[0]
        t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den
        return add(p, mul(d, t))
    U = [unit(sub(V[(i + 1) % n], V[i])) for i in range(n)]
    N = []
    for i in range(n):
        nn = (U[i][1], -U[i][0]); m = mul(add(V[i], V[(i + 1) % n]), .5)
        if (m[0] + nn[0] - cx) ** 2 + (m[1] + nn[1] - cy) ** 2 < (m[0] - cx) ** 2 + (m[1] - cy) ** 2:
            nn = mul(nn, -1)
        N.append(nn)
    O = [add(V[i], mul(N[i], w)) for i in range(n)]
    Cs = [inter(O[i], U[i], V[i], U[i - 1]) for i in range(n)]
    Ce = [inter(O[i], U[i], O[(i + 1) % n], U[(i + 1) % n]) for i in range(n)]
    return V, [[V[i], Cs[(i + 1) % n], Ce[i], Cs[i]] for i in range(n)]


STAR4 = "M0 -6L1.4 -1.4L6 0L1.4 1.4L0 6L-1.4 1.4L-6 0L-1.4 -1.4Z"


def glyph_fire(c, a=None):
    """푸른 불 · 셀 채색: 보라 겉불(왼쪽 혀 하나) · 오른쪽 그늘 한 단 · 파란 속불 · 옅은 심지. 그라디언트·글로우 없음."""
    m = c.get("mono")
    outer, shade, mid, core = (c["fg"], c["fg"], c["bg"], c["fg"]) if m else (FIRE["outer"], FIRE["shade"], FIRE["mid"], FIRE["core"])
    bot = "transform-box: fill-box; transform-origin: 50% 100%; "
    spark = (f'<path d="M54 72l3 4-3 4-3-4z" style="fill: {FIRE["core"]}; opacity: 0; transform-box: fill-box; transform-origin: center; {_st(a, "spark")}"></path>' if a else "")
    return (f'<g style="{bot}{_st(a, "ignite")}"><g style="{bot}{_st(a, "flick")}">'
            f'<path d="M54 24C60 36 75 46 75 62C75 75 65.5 83 54 83C42.5 83 33 75 33 62C33 52 39 45 43.5 39C44.5 45 46.5 49.5 50 51C49.5 41 50.5 32 54 24Z" style="fill: {outer}"></path>'
            + ("" if m else f'<path d="M54 24C60 36 75 46 75 62C75 75 65.5 83 54 83C61 79 66 72 66 63C66 50 58 40 54 24Z" style="fill: {shade}"></path>')
            + f'<g style="{bot}{_st(a, "mid")}"><path d="M55.5 40C60.5 48 67 55 67 64C67 72.5 61 78 54 78C47 78 41 72.5 41 65C41 59 45 55 48.5 51C49.5 55.5 51.5 58 54 58.5C53 52 53.5 46 55.5 40Z" style="fill: {mid}"></path></g>'
            f'<g style="{bot}{_st(a, "coreF")}"><g style="{bot}{_st(a, "core")}"><path d="M54.5 57C58.5 62 61 65.5 61 69.5A7 7 0 0 1 47 69.5C47 65.5 50 62 54.5 57Z" style="fill: {core}"></path></g></g>'
            f'</g></g>{spark}')


def glyph_crystal(c, a=None):
    """크리스탈 바람개비: 가운데 보랏빛 마름모(면 4개, 셀 채색) + 둘레 사다리꼴 4개(보라 빼고 핵심 색). 이음매는 바탕색 선."""
    m = c.get("mono")
    V, B = pinwheel()
    T, R, Bo, L = V
    C = (54, 54)
    seam = c["bg"]
    vb = "transform-box: view-box; transform-origin: 54px 54px; "
    out = ""
    for i, (bl, col) in enumerate(zip(B, c.get("blades", [c["fg"]] * 4))):
        fill = c["fg"] if m else col
        out += f'<path d="{P(bl)}" style="fill: {fill}; stroke: {seam}; stroke-width: 1.6; stroke-linejoin: round; {vb}{_st(a, "b" + str(i))}"></path>'
    faces = [[T, C, L], [T, R, C], [L, C, Bo], [C, R, Bo]]
    cry = "".join(f'<path d="{P(f)}" style="fill: {c["fg"] if m else col}; {"opacity: " + op + "; " if m else ""}"></path>'
                  for f, col, op in zip(faces, FACET, (".45", ".7", ".8", "1")))
    cry += f'<path d="{P(V)}" style="fill: none; stroke: {seam}; stroke-width: 1.6; stroke-linejoin: round"></path>'
    glint = ""
    if a:  # 스플래시에서만: 납작한 흰 띠가 크리스탈을 한 번 가로지르고, 오른쪽 위에 작은 별 하나
        glint = (f'<clipPath id="cryClipSplash"><path d="{P(V)}"></path></clipPath>'
                 f'<g clip-path="url(#cryClipSplash)"><path d="M46 36h5l-8 36h-5z" style="fill: #FFFFFF; opacity: .9; transform: translateX(-20px); {_st(a, "glint")}"></path></g>'
                 f'<g transform="translate(64 41)"><path d="{STAR4}" style="fill: #FFFFFF; stroke: {FACET[3]}; stroke-width: .8; opacity: 0; transform-box: fill-box; transform-origin: center; {_st(a, "star")}"></path></g>')  # 애니메이션의 transform이 속성을 덮지 않게 g로 감쌈
    return out + f'<g style="{vb}{_st(a, "cry")}">{cry}</g>{glint}'


CRYSTAL_SETS = [
    ("가", "차분한 사원색", ["#3A6FD8", "#CC4B5C", "#E0B040", "#2F9A72"], PAPER, "흰 종이", "청 · 홍 · 황 · 녹, 채도를 한 단 낮춤"),
    ("나", "테마 색", ["#1C3A94", GOLD, "#2A2A2A", "#A7ADB8"], PAPER, "흰 종이", "시빌라이트 네이비의 남 · 표식 금 · 먹 · 은회"),
    ("다", "차가운 빛", ["#5FA8E8", "#2BA6A0", "#2C4BB8", "#BFD6F2"], NIGHT, "밤 먹색", "하늘 · 청록 · 남 · 서리"),
]
ICONS = [dict(id="fire", name="푸른 불", glyph=glyph_fire, c=dict(bg=NIGHT, fg=ON_INK), bgName="밤 먹색",
              accent="보라 겉불 · 파란 속불 · 옅은 심지 (셀 채색 4단)",
              intent="파랑과 보라가 섞인 불꽃 하나. 겉불(보라)과 오른쪽 그늘 한 단, 속불(파랑), 옅은 심지를 평평한 면으로 겹쳤다. 스플래시에서 점화 → 일렁임 → 섬광.",
              like="가스 불꽃 · 「핫」 이모지 · 연료 앱과 닮을 수 있음 — 왼쪽 혀 하나로 구분")]
ICONS += [dict(id="crystal-" + k, name=f"크리스탈 · {k} {t}", glyph=glyph_crystal, c=dict(bg=bg, fg=INK if bg == PAPER else ON_INK, blades=cols), bgName=bgn,
               accent=f"가운데 보랏빛 마름모(면 4개) + 둘레 4색: {d}",
               intent="가운데 보랏빛 크리스탈(마름모, 빛 · 그늘 면 4개). 마름모의 네 변을 한쪽으로 길게 늘린 사다리꼴 4개가 바람개비처럼 둘러 꼬인 듯 보인다. 스플래시에서 사다리꼴이 돌며 펼쳐지고 크리스탈이 한 번 반짝.",
               like="보석 · 게임 아이템, 바람개비 로고와 닮을 수 있음")
          for k, t, cols, bg, bgn, d in CRYSTAL_SETS]
WALL = {"light": LIGHT["sc2"], "dark": DARK["bg"]}
SLOT = {"light": LIGHT["line"], "dark": DARK["line"]}
LABEL = {"light": LIGHT["ink"], "dark": DARK["ink"]}
THEMED = {"light": dict(bg=LIGHT["line"], fg=LIGHT["ink"]), "dark": dict(bg=DARK["sc2"], fg=DARK["ink2"])}


def icon_svg(ico, size, view="18 18 72 72", mono=None, a=None):
    c = dict(ico["c"])
    if mono:
        c = dict(bg=mono["bg"], fg=mono["fg"], mono=True)
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="{view}" style="display: block">'
            f'<rect x="0" y="0" width="108" height="108" style="fill: {c["bg"]}"></rect>{ico["glyph"](c, a)}</svg>')


def masked(ico, size, shape="circle", mono=None):
    r = {"circle": "50%", "squircle": f"{round(size * .23)}px", "drop": "50% 50% 12% 50%"}[shape]
    return f'<span style="width: {size}px; height: {size}px; flex: none; border-radius: {r}; overflow: hidden; display: block">{icon_svg(ico, size, mono=mono)}</span>'


def cap(t):
    return f'<span style="font-size: 12px; line-height: 1.4; color: var(--ink2)">{t}</span>'


def col(label_w, inner):
    return f'<div style="width: {label_w}px; flex: none; display: flex; flex-direction: column; gap: 8px">{inner}</div>'


def home(ico, mode):
    slot = lambda: (f'<div style="width: 76px; display: flex; flex-direction: column; align-items: center; gap: 6px">'
                    f'<span style="width: 52px; height: 52px; border-radius: 50%; background: {SLOT[mode]}"></span>'
                    f'<span style="width: 40px; height: 8px; border-radius: 4px; background: {SLOT[mode]}; margin-top: 3px"></span></div>')
    me = (f'<div style="width: 76px; display: flex; flex-direction: column; align-items: center; gap: 6px">{masked(ico, 52)}'
          f'<span style="font: 500 11px/1.2 {SANS}; color: {LABEL[mode]}; white-space: nowrap">Civilight Pro</span></div>')
    return (f'<div role="img" aria-label="{"라이트" if mode == "light" else "다크"} 홈 화면" style="width: 240px; height: 100px; box-sizing: border-box; border-radius: 16px; background: {WALL[mode]}; '
            f'display: flex; justify-content: center; align-items: center; gap: 0">{slot()}{me}{slot()}</div>')


def tile(inner, mode, w=104, h=100):
    return f'<div style="width: {w}px; height: {h}px; border-radius: 16px; background: {WALL[mode]}; display: flex; align-items: center; justify-content: center">{inner}</div>'


def guides(size=216):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 108 108" style="position: absolute; left: 0; top: 0">'
            '<path d="M0 0H108V108H0Z M18 18V90H90V18Z" style="fill: var(--scrim); fill-rule: evenodd"></path>'
            '<rect x="0.4" y="0.4" width="107.2" height="107.2" style="fill: none; stroke: var(--ann); stroke-width: .8"></rect>'
            '<rect x="18" y="18" width="72" height="72" style="fill: none; stroke: var(--ann); stroke-width: .8; stroke-dasharray: 3 2"></rect>'
            '<circle cx="54" cy="54" r="33" style="fill: none; stroke: var(--ann); stroke-width: .8; stroke-dasharray: 1 1.6"></circle></svg>')


ICON_COLS = [(216, "적응형 아이콘 · 108dp"), (276, "마스크 · 원 / 둥근 사각 / 물방울"), (240, "홈 화면 · 라이트 / 다크"), (220, "테마 아이콘(단색)"), (128, "작은 크기 · 48 / 24px")]


from icon_more import GALLERY_ITEMS, SHORTLIST as SHORT_ITEMS
# 탐색 후보(아래 「설계 방법별 후보」). glyph(c)를 icon_svg가 부르는 glyph(c, a) 꼴로 감싼다.
GALLERY = [dict(x, glyph=(lambda f: lambda c, a=None: f(c))(x["glyph"])) for x in GALLERY_ITEMS]
SHORTLIST = SHORT_ITEMS  # glyph(c, a=None) — a로 스플래시 움직임을 받는다  # 위 상세 행(사용자가 고른 5 + 섞어 본 3)


def gallery_card(ico, w):
    canvas = (f'<div style="width: 150px; height: 150px; flex: none; position: relative; border-radius: 6px; overflow: hidden; box-shadow: 0 0 0 1px var(--line)">'
              f'{icon_svg(ico, 150, "0 0 108 108")}{sc_if("guidesOn", guides(150), True)}</div>')
    pair = lambda mode, a, b: f'<div style="height: 62px; border-radius: 14px; background: {WALL[mode]}; display: flex; align-items: center; justify-content: center; gap: 12px">{a}{b}</div>'
    side = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 6px">'
            + pair("light", masked(ico, 48), masked(ico, 24))
            + pair("dark", masked(ico, 48, "squircle"), masked(ico, 24))
            + pair("light", masked(ico, 40, mono=THEMED["light"]), masked(ico, 40, mono=THEMED["dark"])) + '</div>')
    return (f'<section aria-label="{ico["name"]}" style="width: {w}px; flex: none; box-sizing: border-box; border: 1px solid var(--line); border-radius: 18px; background: var(--surf); padding: 16px; display: flex; flex-direction: column; gap: 12px">'
            f'<div style="display: flex; flex-direction: column; gap: 4px; min-height: 92px">'
            f'<span style="font-size: 11px; font-weight: 700; color: var(--ink2)">{ico["method"]}</span>'
            f'<h3 style="margin: 0; font: 700 17px/1.3 {SERIF}">{ico["name"]}</h3>'
            f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">{ico["note"]}</span></div>'
            f'<div style="display: flex; gap: 12px; align-items: stretch">{canvas}{side}</div></section>')


def gallery_section(inner_w):
    if not GALLERY:
        return ""
    per = 4
    gap = 20
    w = (inner_w - gap * (per - 1)) // per
    cards = "".join(gallery_card(g, w) for g in GALLERY)
    return (f'<div style="display: flex; flex-direction: column; gap: 16px; border-top: 1px solid var(--line); padding-top: 28px">'
            f'<div><h2 style="margin: 0; font: 700 24px/1.3 {SERIF}">설계 방법별 후보</h2>'
            f'<p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1100px">{GALLERY_INTRO}</p></div>'
            f'<div style="display: flex; flex-wrap: wrap; gap: {gap}px">{cards}</div></div>')


GALLERY_INTRO = ("공개된 아이콘 설계 방법(키라인 · 단순화 · 네거티브 스페이스 · 글자 표식 · 두 모티프 결합 · 원 격자 작도 · 입체 시점 · 단색 시험)을 위 두 제안(푸른 불 · 크리스탈)에 하나씩 적용한 후보. 카드마다 108dp 캔버스(안내선), 라이트 홈 원 · 다크 홈 둥근 사각, 48 · 24px, 단색 테마 아이콘(라이트 · 다크). 꼬리표의 [A1]·[G1] 같은 표기는 research/icon-design-methods.md 출처 표. 알려진 로고와 닮은 조합(위를 향한 세 색 삼각, 사원색 네 칸)은 피했다.")


def icon_board():
    gap = 32
    intent_w = 280
    rows = ""
    for ico in SHORTLIST:
        adaptive = (f'<div style="width: 216px; height: 216px; position: relative; border-radius: 6px; overflow: hidden; box-shadow: 0 0 0 1px var(--line)">'
                    f'{icon_svg(ico, 216, "0 0 108 108")}{sc_if("guidesOn", guides(), True)}</div>')
        mk = (f'<div style="display: flex; gap: 10px">{masked(ico, 84)}{masked(ico, 84, "squircle")}{masked(ico, 84, "drop")}</div>')
        hm = home(ico, "light") + home(ico, "dark")
        th = (f'<div style="display: flex; gap: 12px">{tile(masked(ico, 64, mono=THEMED["light"]), "light")}{tile(masked(ico, 64, mono=THEMED["dark"]), "dark")}</div>'
              + cap("배경화면 색으로 물든다(여기는 회색 예)"))
        two = lambda m: f'<div style="display: flex; align-items: center; gap: 16px">{masked(ico, 48)}{masked(ico, 24)}</div>'
        sm = (f'<div style="display: flex; flex-direction: column; gap: 8px">{tile(two("light"), "light", 128, 64)}{tile(two("dark"), "dark", 128, 64)}</div>')
        intent = (f'<div style="width: {intent_w}px; flex: none; display: flex; flex-direction: column; gap: 8px">'
                  f'<span style="font-size: 11px; font-weight: 700; color: var(--ink2)">{ico["tag"]}</span>'
                  f'<h2 style="margin: 0; font: 700 21px/1.3 {SERIF}">{ico["name"]}</h2>'
                  f'<p style="margin: 0; font-size: 14px; line-height: 1.6">{ico["intent"]}</p>'
                  f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">색: {ico["accent"]} · 바탕: {ico["bgName"]}</span>'
                  f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">닮을 수 있는 것: {ico["like"]}</span></div>')
        cells = [adaptive, mk, f'<div style="display: flex; flex-direction: column; gap: 12px">{hm}</div>', th, sm]
        rows += (f'<section aria-label="{ico["name"]}" style="display: flex; gap: {gap}px; align-items: flex-start; padding: 24px 0; border-top: 1px solid var(--line)">{intent}'
                 + "".join(col(w, c) for (w, _), c in zip(ICON_COLS, cells)) + '</section>')
    header = (f'<div style="display: flex; gap: {gap}px; align-items: flex-end; margin-bottom: -20px"><div style="width: {intent_w}px; flex: none">'
              f'<button type="button" onClick="{H("toggleGuides")}" aria-pressed="{H("guidesPressed")}" style="min-height: 40px; border: 1px solid var(--line2); border-radius: 999px; '
              f'background: var(--surf); color: var(--ink); padding: 0 14px; display: inline-flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600">'
              f'<span aria-hidden="true" style="width: 14px; height: 14px; border-radius: 3px; border: 1.5px solid var(--ink); display: inline-flex; align-items: center; justify-content: center">{sc_if("guidesOn", ic("check", 12, 2.6), True)}</span>안내선 보기</button></div>'
              + "".join(f'<div style="width: {w}px; flex: none; font-size: 12px; font-weight: 700; color: var(--ink2)">{t}</div>' for w, t in ICON_COLS) + '</div>')
    W = 48 * 2 + intent_w + sum(w for w, _ in ICON_COLS) + gap * len(ICON_COLS)
    Hh = ICON_H
    notes = (f'<div style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; line-height: 1.6; color: var(--ink2); border-top: 1px solid var(--line); padding-top: 18px">'
             f'<b style="color: var(--ink); font-size: 14px">규격 · 출처</b>'
             f'<span>적응형 아이콘: 앞·뒤 두 층 모두 108dp, 바깥 18dp는 마스크·효과 자리. 안내선 = 실선 108dp · 점선 72dp(스플래시 문서가 말하는 마스크 영역) · 점 원 66dp(어떤 마스크에도 잘리지 않는 안전 영역). '
             f'로고는 48dp 이상 66dp 이하. 마스크 모양은 제조사가 정한다(원 · 둥근 사각 · 물방울은 예). 테마 아이콘은 단색 층 하나(Android 13+). — {link(SRC_ICON, "Android · Adaptive icons")}</span>'
             f'<span>아이콘 색은 테마를 따르지 않는 고정 자산이라 hex로 둔다. 불: 겉불 {FIRE["outer"]} · 그늘 {FIRE["shade"]} · 속불 {FIRE["mid"]} · 심지 {FIRE["core"]} · 바탕 {NIGHT}. '
             f'크리스탈 면: {" · ".join(FACET)}. 앱 화면의 「바이올렛은 동작 · 선택에만」 규칙은 아이콘에는 적용하지 않는다(사용자 요청). 홈 화면 바탕 · 옆 아이콘 자리는 회색 견본.</span></div>')
    body = (head("앱 아이콘 시안",
                 "추린 후보(2026-12-08): 아래 「설계 방법별 후보」에서 사용자가 고른 다섯(불꽃 펜촉 · 펜촉 불꽃 · 책에서 오르는 불 · 두 색 불꽃 · 먹 바탕 한 색 불꽃)을 다듬고, 그 가운데 둘씩 섞어 본 셋을 더했다. "
                 "셀 채색(평평한 면, 그라디언트 · 광택 · 글로우 없음). 안마다 적응형 캔버스 · 마스크 · 홈 화면 · 테마 아이콘 · 48px. 「푸른 불」 · 「크리스탈 바람개비」 상세 행은 뺐다(스플래시 보드에는 남음).",
                 "「안내선 보기」로 108dp 캔버스·72dp·66dp 안내선을 켜고 끕니다", W, Hh)
            + header + f'<div style="display: flex; flex-direction: column">{rows}</div>' + gallery_section(W - 96) + notes + tail())
    logic = """    const g = this.state.guides;
    return { ...base, guidesOn: g, guidesPressed: g ? 'true' : 'false',
      toggleGuides: () => this.setState({ guides: !g }) };"""
    init = {"guides": True}
    return ("motion/Icon.dc.html", page("앱 아이콘 시안", W, Hh, body, logic, extra_css=MOTION_CSS, state_init=json.dumps(init)), (W, Hh), init)


# ───────────────────────── 3. 스플래시 ─────────────────────────
# 아이콘마다 스플래시(2026-12-08 사용자 결정). 근거: research/app-icon-picker.md · research/splash-motion.md
# 0프레임 = 시스템 스플래시의 정지 아이콘(별칭 아이콘, 원 안 아이콘 바탕). 앱이 같은 자리(iconView)에서 이어받아
# 부분만 움직이고(통째로 다시 그리지 않음), 밝기 깜빡임 대신 모양 · 흔들림(WCAG 2.3.1), 합 0.85초, 반복 없음.
SPLASH_CSS = """@keyframes mvAntic{0%{transform:none}14%{transform:scale(.97)}70%{transform:none}100%{transform:none}}
@keyframes mvSway{0%{transform:none}30%{transform:rotate(-3deg)}65%{transform:rotate(2deg)}100%{transform:none}}
@keyframes mvRedrawY{0%{transform:none}22%{transform:scaleY(0)}100%{transform:none}}
@keyframes mvCoreBreath{0%{transform:none}40%{transform:scale(.78)}100%{transform:none}}
@keyframes mvRiseAgain{0%{transform:none}28%{transform:translateY(3px) scaleY(.9)}100%{transform:none}}
@keyframes mvPageL{0%{transform:none}35%{transform:rotate(-2.5deg)}100%{transform:none}}
@keyframes mvPageR{0%{transform:none}35%{transform:rotate(2.5deg)}100%{transform:none}}
@keyframes mvInk{0%{transform:none}30%{transform:scale(.97)}100%{transform:none}}
@keyframes mvTap{0%{transform:none}30%{transform:translateY(2px)}100%{transform:none}}
@keyframes mvIconOut{from{opacity:1;transform:none}to{opacity:0;transform:scale(.9)}}
@keyframes mvLibIn{from{opacity:0;transform:scale(1.02)}to{opacity:1;transform:none}}"""

# 고유 동작 (요소, 키프레임, 시간, 곡선, 지연). 요소: icon(전체 · 예비 동작) · disc(아이콘 바탕 원) · 글리프 부분(icon_more.G 키)
ANTIC = ("icon", "mvAntic", .56, "std", 0)
INK = ("disc", "mvInk", .32, "std", 0)
SWAY = lambda d=.08, t=.4: ("flick", "mvSway", t, "std", d)
SPLASH = [  # 첫 카드 = 기본 아이콘
    dict(id="s-nib-flame-mono", motion="펜이 종이에 닿듯 한 번 눌렸다가, 불꽃이 흔들리고 틈이 그어진다",
         intent="한 색 실루엣 전체가 2dp 내려앉았다 돌아오고(펜을 대는 순간), 위쪽 불꽃이 흔들린 뒤 틈이 한 획.",
         anim=[("glyph", "mvTap", .28, "std", 0), SWAY(.12), ("slit", "mvRedrawY", .3, "std", .2)]),
    dict(id="s-nib", motion="불꽃이 한 번 흔들리고, 펜촉 틈이 위에서 아래로 다시 그어진다",
         intent="펜촉(빈자리)은 제자리에 두고 둘레 불꽃만 아래를 축으로 ±3° 한 번 흔들린다. 그 사이 숨구멍 아래 틈이 한 획으로 다시 그어진다 — 빛 속에서 쓰기 시작.",
         anim=[ANTIC, SWAY(), ("slit", "mvRedrawY", .3, "std", .14)]),
    dict(id="s-nib-flame", motion="펜촉은 붙잡고 불꽃 · 속불이 엇갈려 흔들린 뒤 틈이 그어진다",
         intent="아래 펜촉이 닻. 위 불꽃이 흔들리고 파란 속불은 0.06초 늦게 따라 흔들린다(색은 그대로, 시간만 엇갈림). 마지막에 펜촉 틈이 한 획.",
         anim=[ANTIC, SWAY(), ("core", "mvSway", .4, "std", .14), ("slit", "mvRedrawY", .3, "std", .18)]),
    dict(id="s-book", motion="책장이 살짝 벌어졌다 자리 잡고, 불꽃이 책등에서 한 번 더 오른다",
         intent="휜 책장 두 쪽이 책등을 축으로 2.5° 벌어졌다 닫히며 안착. 불꽃은 살짝 낮아졌다 다시 오르고, 속불이 뒤따라 흔들린다.",
         anim=[ANTIC, ("pageL", "mvPageL", .32, "std", .08), ("pageR", "mvPageR", .32, "std", .08), ("flame", "mvRiseAgain", .36, "std", .16), ("core", "mvSway", .36, "std", .22)]),
    dict(id="s-flame2", motion="불꽃이 흔들리고, 심지 구멍이 한 번 오므렸다 펴진다",
         intent="실루엣 하나라 움직임도 둘뿐: 불꽃이 아래를 축으로 한 번 흔들리고, 0.06초 뒤 심지 구멍이 0.78배로 오므렸다 펴진다(숨 한 번).",
         anim=[ANTIC, SWAY(), ("core", "mvCoreBreath", .38, "std", .14)]),
    dict(id="s-flame-ink", motion="먹 바탕이 살짝 번지고, 불꽃 · 심지가 숨 쉬듯 한 번",
         intent="먹 바탕 원이 0.97배에서 퍼지듯 자리 잡고(먹 번짐), 그 위 옅은 불꽃이 흔들리고 심지 구멍이 한 번 오므렸다 펴진다.",
         anim=[INK, SWAY(.1), ("core", "mvCoreBreath", .38, "std", .16)]),
    dict(id="s-nib-ink", motion="먹 바탕이 번지고, 불꽃이 흔들리며 펜촉 틈이 그어진다",
         intent="먹 바탕 원이 퍼지듯 자리 잡고, 옅은 불꽃이 흔들리는 사이 펜촉 틈이 한 획으로 다시 그어진다.",
         anim=[INK, SWAY(.1), ("slit", "mvRedrawY", .3, "std", .16)]),
    dict(id="s-book-ink", motion="먹 바탕이 번지고, 책장이 자리 잡으며 불꽃이 다시 오른다",
         intent="먹 바탕 원이 퍼지듯 자리 잡고, 옅은 책장 두 쪽이 벌어졌다 닫히며 불꽃이 한 번 더 오른다.",
         anim=[INK, ("pageL", "mvPageL", .32, "std", .08), ("pageR", "mvPageR", .32, "std", .08), ("flame", "mvRiseAgain", .36, "std", .16)]),
]
for i, sp in enumerate(SPLASH):
    sp["k"] = f"s{i}"
    sp["ico"] = next(x for x in SHORTLIST if x["id"] == sp["id"])
OUT_ANIM = [("icon", "mvIconOut", .2, "emAcc", 0), ("splash", "mvOut", .25, "std", 0)]
LIB_IN = ("mvLibIn", .25, "emDec")
HOLD = .05
DISC = 160  # 아이콘 배경 있음: 240dp 중 지름 160dp 원 — 기기 틀 380px ≈ 폭 380dp로 그림


# ── 모션그래픽 안 (사용자 2026-12-08): 1~2초 강제 재생, 기본 아이콘 「한 색 펜촉 불꽃」으로 세 안 시제작 ──
# 근거: research/splash-motion-graphics.md. 기법은 변형(transform) · 잘라 드러내기(clip-path) · 크기 드러내기만 —
# 경로 모양 바꾸기(path morph)는 쓰지 않는다(브라우저 · Android 이식이 불안). 밝기 깜빡임 · 글로우 없음(WCAG 2.3.1).
# 0프레임: 「빈 바탕」 안은 시스템 스플래시 아이콘을 투명으로 두어야 한다(미확인 → 실기기 확인), 「아이콘」 안은 지금 제약 그대로.
from icon_more import NIB_FLAME, V_DEEP, PALE as I_PALE  # noqa: E402


def KF(name, T, stops):
    """(초, css, 다음 구간 곡선) 목록 → @keyframes. 구간마다 곡선을 따로 둔다."""
    out = []
    for t, css, ez in stops:
        e = f"animation-timing-function:{EZ.get(ez, ez)}" if ez else ""
        out.append(f"{round(t / T * 100, 2)}%{{{css};{e}}}")
    return f"@keyframes {name}{{{''.join(out)}}}"


def _write_stops(x0=-90, x1=90, t0=.14, t1=.92, n=18, rot=30, sc=.5):
    st = []
    for i in range(1, n + 1):
        x = x0 + (x1 - x0) * i / n
        y = -7 if i % 2 else 0
        r = rot + (4 if i % 2 else -2)
        st.append((t0 + (t1 - t0) * i / n, f"opacity:1;transform:translate({x:.1f}px,{y}px) rotate({r}deg) scale({sc})", "inOut"))
    return st


EZ.setdefault("inOut", "cubic-bezier(.45,0,.55,1)")
EZ.setdefault("drop", "cubic-bezier(.5,0,1,1)")
MG = [
    dict(k="m0", title="가 · 쓰다가 타오름", f0="빈 바탕", T=1.8, text=True, drop=False, body=True,
         motion="펜이 「Civilight」를 쓰고, 펜을 들어 올리는 순간 펜대가 타들어 가며 불꽃이 되어 아이콘이 된다",
         intent="기울어진 펜이 들어와 글자를 따라 오르내리며 쓴다(글자는 펜 끝을 따라 드러남). 다 쓰면 살짝 들어 올렸다가(예비 동작) 가운데로 날아와 곧게 서고, "
                "그 사이 펜대가 아래로 타들어 가며 그 자리에서 불꽃이 자라 아이콘 모양이 되고 바탕 원이 뒤에서 펴진다. 글자는 가라앉으며 사라진다.",
         kf={"icon": [(0, "opacity:0;transform:translate(-125px,18px) rotate(30deg) scale(.5)", "emDec"),
                      (.14, "opacity:1;transform:translate(-90px,0) rotate(30deg) scale(.5)", "inOut")] + _write_stops()[:-1]
                     + [(.92, "opacity:1;transform:translate(90px,0) rotate(30deg) scale(.5)", "std"),
                        (1.06, "opacity:1;transform:translate(106px,-28px) rotate(14deg) scale(.56)", "emDec"),
                        (1.46, "opacity:1;transform:translate(0,0) rotate(-3deg) scale(1.03)", "std"),
                        (1.6, "opacity:1;transform:none", None), (1.8, "opacity:1;transform:none", None)],
             "body": [(0, "transform:none", None), (.96, "transform:none", "emAcc"), (1.22, "transform:scaleY(0)", None), (1.8, "transform:scaleY(0)", None)],
             "flame": [(0, "transform:scale(0)", None), (.98, "transform:scale(0)", "emDec"), (1.12, "transform:scale(.5) rotate(8deg)", "std"),
                       (1.44, "transform:scale(1.1,1.12) rotate(-2deg)", "std"), (1.58, "transform:scale(.98) rotate(2deg)", "std"),
                       (1.72, "transform:rotate(-1deg)", "std"), (1.8, "transform:none", None)],
             "disc": [(0, "transform:scale(0)", None), (1.14, "transform:scale(0)", "emDec"), (1.46, "transform:scale(1.04)", "std"),
                      (1.62, "transform:none", None), (1.8, "transform:none", None)],
             "text": [(0, "clip-path:inset(0 280px 0 0);opacity:1;transform:none", None), (.14, "clip-path:inset(0 280px 0 0);opacity:1;transform:none", "linear"),
                      (.92, "clip-path:inset(0 98px 0 0);opacity:1;transform:none", None), (1.08, "clip-path:inset(0 98px 0 0);opacity:1;transform:none", "emAcc"),
                      (1.3, "clip-path:inset(0 98px 0 0);opacity:0;transform:translateY(10px)", None), (1.8, "clip-path:inset(0 98px 0 0);opacity:0;transform:translateY(10px)", None)]},
         pre={"icon": "opacity: 0;", "text": "clip-path: inset(0 280px 0 0);"}, post={"text": "opacity: 0;", "body": "transform: scaleY(0);"}),
    dict(k="m1", title="나 · 펜이 깡충", f0="정지 아이콘", T=1.35, text=False, drop=False, body=False,
         motion="아이콘이 몸을 움츠렸다 한 번 뛰어오르고, 내려앉으며 불꽃이 늦게 따라와 흔들린다",
         intent="애니메이션 원리 그대로 — 움츠림(예비 동작) → 늘어나며 뜀 → 납작하게 착지 → 되튐 → 제자리. 불꽃은 몸보다 한 박자 늦게 기울고(겹친 동작), "
                "착지 때 바탕 원이 한 번 살짝 커진다. 지금 제약(0프레임 = 정지 아이콘) 안에서 되는 안.",
         kf={"glyph": [(0, "transform:none", "emDec"), (.16, "transform:scale(1.1,.84)", "cubic-bezier(.2,.6,.4,1)"),
                       (.4, "transform:translateY(-16px) scale(.93,1.1)", "cubic-bezier(.6,0,1,1)"), (.6, "transform:scale(1.13,.82)", "emDec"),
                       (.78, "transform:scale(.96,1.05)", "std"), (.95, "transform:none", None), (1.35, "transform:none", None)],
             "flame": [(0, "transform:none", "std"), (.28, "transform:rotate(-5deg)", "std"), (.48, "transform:rotate(4deg) scaleY(.92)", "std"),
                       (.66, "transform:scaleY(1.14) rotate(-2deg)", "std"), (.86, "transform:scaleY(.97) rotate(2.5deg)", "std"),
                       (1.06, "transform:rotate(-1deg)", "std"), (1.25, "transform:none", None), (1.35, "transform:none", None)],
             "disc": [(0, "transform:none", None), (.6, "transform:none", "emDec"), (.74, "transform:scale(1.035)", "std"),
                      (1.0, "transform:none", None), (1.35, "transform:none", None)]},
         pre={}, post={}),
    dict(k="m2", title="다 · 먹 한 방울", f0="빈 바탕", T=1.6, text=False, drop=True, body=False,
         motion="먹 한 방울이 떨어져 번지고, 방울이 그대로 불꽃으로 솟은 뒤 펜촉이 받친다",
         intent="위에서 방울이 떨어지며 길쭉해지고(늘어남), 닿는 순간 납작해지며 옅은 바탕 원이 번진다. 방울은 불꽃으로 자라 오르고, 펜촉이 아래에서 올라와 받친 뒤 틈이 그어진다. 「조용한 잉크」와 가장 가까운 안.",
         kf={"drop": [(0, "opacity:0;transform:translateY(-70px) scale(.8,1.3)", None), (.04, "opacity:1;transform:translateY(-70px) scale(.8,1.3)", "drop"),
                      (.38, "opacity:1;transform:translateY(0) scale(.8,1.3)", "emDec"), (.46, "opacity:1;transform:scale(1.5,.6)", "std"),
                      (.6, "opacity:1;transform:none", "std"), (.72, "opacity:0;transform:scale(.6)", None), (1.6, "opacity:0;transform:scale(.6)", None)],
             "disc": [(0, "transform:scale(0)", None), (.4, "transform:scale(0)", "emDec"), (.84, "transform:scale(1.03)", "std"),
                      (1.0, "transform:none", None), (1.6, "transform:none", None)],
             "flame": [(0, "transform:scale(0)", None), (.56, "transform:scale(0)", "emDec"), (.98, "transform:scale(1.05,1.12)", "std"),
                       (1.14, "transform:scale(.98) rotate(2deg)", "std"), (1.34, "transform:rotate(-1.5deg)", "std"), (1.5, "transform:none", None), (1.6, "transform:none", None)],
             "nib": [(0, "opacity:0;transform:translateY(14px)", None), (.8, "opacity:0;transform:translateY(14px)", "emDec"),
                     (1.12, "opacity:1;transform:none", None), (1.6, "opacity:1;transform:none", None)],
             "slit": [(0, "transform:scaleY(0)", None), (1.1, "transform:scaleY(0)", "std"), (1.36, "transform:none", None), (1.6, "transform:none", None)]},
         pre={"drop": "opacity: 0;", "disc": "transform: scale(0);", "flame": "transform: scale(0);", "nib": "opacity: 0;", "slit": "transform: scaleY(0);"}, post={}),
]
MG_CSS = "\n".join(KF(f"mg{sp['k']}{e}", sp["T"], st) for sp in MG for e, st in sp["kf"].items())


def mg_svg(k, drop, body=False):
    vb = "transform-box: view-box; "
    g = lambda key, org, inner: f'<g style="{vb}transform-origin: {org}; {H(k + "." + key)}">{inner}</g>'
    flame = f'<path d="{NIB_FLAME}" clip-path="url(#mgT{k})" style="fill: {V_DEEP}"></path>'
    nib = f'<path d="{NIB_FLAME}" clip-path="url(#mgB{k})" style="fill: {V_DEEP}"></path>'
    sl = (f'<circle cx="54" cy="69" r="3" style="fill: {I_PALE}"></circle>'
          f'<rect x="52.6" y="69" width="2.8" height="17" style="fill: {I_PALE}"></rect>')
    dr = g("drop", "54px 64px", f'<circle cx="54" cy="64" r="4.2" style="fill: {V_DEEP}"></circle>') if drop else ""
    return (f'<svg aria-hidden="true" width="{DISC}" height="{DISC}" viewBox="18 18 72 72" style="display: block; overflow: visible">'
            f'<clipPath id="mgT{k}"><rect x="0" y="0" width="108" height="64.5"></rect></clipPath>'
            f'<clipPath id="mgB{k}"><rect x="0" y="63.5" width="108" height="44.5"></rect></clipPath>'
            + g("disc", "54px 54px", f'<circle cx="54" cy="54" r="36" style="fill: {I_PALE}"></circle>')
            + g("glyph", "54px 86px", (g("body", "54px 64px", f'<rect x="48" y="27" width="12" height="38" rx="2.5" style="fill: {V_DEEP}"></rect>') if body else "")
                + g("flame", "54px 64px", flame) + g("nib", "54px 86px", nib + g("slit", "54px 66px", sl)))
            + dr + '</svg>')


def mg_card(sp, lib_html):
    k = sp["k"]
    left, top = (380 - DISC) // 2, (820 - DISC) // 2
    icon = (f'<div style="position: absolute; left: {left}px; top: {top}px; width: {DISC}px; height: {DISC}px; transform-origin: 80px 151px; {H(k + ".icon")}">'
            f'{mg_svg(k, sp["drop"], sp["body"])}</div>')
    text = ""
    if sp["text"]:  # 펜 끝(기준 위치 x 190, y 481)이 글자 기준선을 따라 x 100 → 280
        text = (f'<div style="position: absolute; left: 0; top: 440px; width: 380px; height: 60px; {H(k + ".text")}">'
                f'<svg aria-hidden="true" width="380" height="60" viewBox="0 0 380 60" style="display: block">'
                f'<text x="190" y="41" text-anchor="middle" textLength="180" lengthAdjust="spacingAndGlyphs" style="font: italic 600 40px {SERIF}; fill: var(--ink)">Civilight</text></svg></div>')
    splash = layer(text + icon, "background: var(--bg); " + H(k + ".splash"), 2, "true")
    lib = layer(f'<div style="position: absolute; inset: 0; {H(k + ".libIn")}">{lib_html}</div>', "", 1)
    f = frame(sc_if(k + ".showLib", lib) + sc_if(k + ".showSplash", splash, True))
    meta = f"0프레임 {sp['f0']} · 모션 {sp['T']:.2f}초 → 퇴장 0.25초 · 합 {sp['T'] + HOLD + .25:.2f}초 · 강제 재생"
    ico = next(x for x in SHORTLIST if x["id"] == "s-nib-flame-mono")
    c = dict(ico["c"])
    return (f'<section aria-label="{sp["title"]}" style="width: 382px; flex: none; display: flex; flex-direction: column; gap: 14px">'
            f'<div style="height: 250px; box-sizing: border-box; display: flex; flex-direction: column; gap: 6px">'
            f'<span style="display: flex; align-items: center; gap: 10px"><span style="width: 36px; height: 36px; border-radius: 50%; overflow: hidden; flex: none; box-shadow: 0 0 0 1px var(--line)">'
            f'<svg aria-hidden="true" width="36" height="36" viewBox="18 18 72 72" style="display: block"><rect x="0" y="0" width="108" height="108" style="fill: {c["bg"]}"></rect>{ico["glyph"](c)}</svg></span>'
            f'<h2 style="margin: 0; font: 700 19px/1.3 {SERIF}">{sp["title"]}</h2></span>'
            f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2); font-variant-numeric: tabular-nums">{meta}</span>'
            f'<b style="font-size: 13px; line-height: 1.5">{sp["motion"]}</b>'
            f'<p style="margin: 0; font-size: 13px; line-height: 1.55; color: var(--ink2)">{sp["intent"]}</p>'
            f'<div style="display: flex; align-items: center; gap: 12px; margin-top: auto">{replay_btn(k + "Play", sp["title"])}'
            f'<span role="status" style="font-size: 13px; color: var(--ink2)">{H(k + ".step")}</span></div></div>{f}</section>')


def icon_total(sp):
    return max(d + t for _, _, t, _, d in sp["anim"])


def splash_card(sp, lib_html):
    k, ico = sp["k"], sp["ico"]
    a = {e: H(f"{k}.{e}") for e, *_ in sp["anim"] if e not in ("icon", "disc", "glyph")}
    c = dict(ico["c"])
    vb = "transform-box: view-box; transform-origin: 54px 54px; "
    svg = (f'<svg aria-hidden="true" width="{DISC}" height="{DISC}" viewBox="18 18 72 72" style="display: block">'
           f'<g style="{vb}{H(k + ".disc")}"><circle cx="54" cy="54" r="36" style="fill: {c["bg"]}"></circle></g>'
           f'<clipPath id="disc{k}"><circle cx="54" cy="54" r="36"></circle></clipPath>'
           f'<g clip-path="url(#disc{k})"><g style="transform-box: view-box; transform-origin: 54px 90px; {H(k + ".glyph")}">{ico["glyph"](c, a)}</g></g></svg>')
    left, top = (380 - DISC) // 2, (820 - DISC) // 2
    icon = (f'<div style="position: absolute; left: {left}px; top: {top}px; width: {DISC}px; height: {DISC}px; border-radius: 50%; {H(k + ".icon")}">'
            f'{svg}</div>')
    splash = layer(icon, "background: var(--bg); " + H(k + ".splash"), 2, "true")
    lib = layer(f'<div style="position: absolute; inset: 0; {H(k + ".libIn")}">{lib_html}</div>', "", 1)
    f = frame(sc_if(k + ".showLib", lib) + sc_if(k + ".showSplash", splash, True))
    tot = icon_total(sp)
    meta = f"고유 동작 {tot:.2f}초 → 퇴장 0.25초 · 합 {tot + HOLD + .25:.2f}초 · 바탕 앱 배경 + 아이콘 바탕 원({ico['bgName']})"
    return (f'<section aria-label="{ico["name"]} 시작 화면" style="width: 382px; flex: none; display: flex; flex-direction: column; gap: 14px">'
            f'<div style="height: 210px; box-sizing: border-box; display: flex; flex-direction: column; gap: 6px">'
            f'<span style="display: flex; align-items: center; gap: 10px"><span style="width: 36px; height: 36px; border-radius: 50%; overflow: hidden; flex: none; box-shadow: 0 0 0 1px var(--line)">'
            f'<svg aria-hidden="true" width="36" height="36" viewBox="18 18 72 72" style="display: block"><rect x="0" y="0" width="108" height="108" style="fill: {c["bg"]}"></rect>{ico["glyph"](c)}</svg></span>'
            f'<h2 style="margin: 0; font: 700 19px/1.3 {SERIF}">{ico["name"]}</h2></span>'
            f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2); font-variant-numeric: tabular-nums">{meta}</span>'
            f'<b style="font-size: 13px; line-height: 1.5">{sp["motion"]}</b>'
            f'<p style="margin: 0; font-size: 13px; line-height: 1.55; color: var(--ink2)">{sp["intent"]}</p>'
            f'<div style="display: flex; align-items: center; gap: 12px; margin-top: auto">{replay_btn(k + "Play", ico["name"])}'
            f'<span role="status" style="font-size: 13px; color: var(--ink2)">{H(k + ".step")}</span></div></div>{f}</section>')


def splash_board():
    lib_html = bare(scr_library())
    per = 4
    cards = [splash_card(sp, lib_html) for sp in SPLASH]
    rows = "".join(f'<div style="display: flex; gap: 40px; align-items: flex-start">{"".join(cards[i:i + per])}</div>' for i in range(0, len(cards), per))
    sec_h = lambda t, d: (f'<div style="display: flex; flex-direction: column; gap: 4px; border-top: 1px solid var(--line); padding-top: 20px">'
                          f'<h2 style="margin: 0; font: 700 22px/1.3 {SERIF}">{t}</h2><p style="margin: 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1100px">{d}</p></div>')
    mg_row = (sec_h("모션그래픽 안 · 기본 아이콘으로 세 가지 (1~2초 · 강제 재생)",
                    "사용자 요청(2026-12-08): 짧은 움직임 대신 영상 같은 시작 장면. 먼저 기본 아이콘 하나로 세 안을 만들어 방향을 고른 뒤 나머지 일곱 아이콘으로 넓힌다. "
                    "「빈 바탕」 안은 시스템 스플래시 아이콘을 투명으로 둬야 해서 실기기 확인이 필요하다. 「아이콘」 안은 지금 제약 그대로 된다.")
              + f'<div style="display: flex; gap: 40px; align-items: flex-start">{"".join(mg_card(sp, lib_html) for sp in MG)}</div>'
              + sec_h("짧은 안 · 아이콘마다 (0.85초)", "앞서 그린 여덟 개. 모션그래픽 방향이 정해지면 이 줄을 그 방향으로 바꾼다."))
    spec_w = 400
    items = ["앱 아이콘을 바꾸는 별칭(activity-alias)은 테마를 가질 수 없어, 시스템 스플래시 애니메이션은 아이콘마다 다르게 못 한다. "
             "그래서 시스템 스플래시는 움직이는 아이콘 없이 두고(별칭 아이콘 정지 화면 — 실기기 확인 필요), 움직임은 앱이 이어서 그린다.",
             "배경은 불투명한 한 가지 색(앱 바탕, 라이트 · 다크 따로). 아이콘 바탕이 있으면 240dp 중 지름 160dp 원.",
             "시스템 쪽 아이콘 애니메이션 권장은 1초 이하, 시작 지연 166ms 이하. 아래쪽 브랜드 이미지는 쓰지 않는다.",
             "이어받기: setOnExitAnimationListener에서 iconView 자리에 같은 아이콘을 겹치고 시작, 끝나면 remove().",
             "핫 스타트(이미 떠 있는 앱으로 돌아옴)에는 스플래시가 없다."]
    ours = ["0프레임 = 정지 아이콘과 같은 자리 · 크기 · 색. 통째로 다시 그리지 않고 부분만 움직인다.",
            "아이콘마다 고유 동작 하나(흔들림 · 다시 긋기 · 숨 · 책장 안착 · 먹 번짐), 0.6초 안. 앞에 0.97배 예비 동작(먹 바탕 셋은 바탕 원이 번짐).",
            "밝기 깜빡임 · 섬광 없음. 불꽃의 일렁임은 모양 · 흔들림으로만(WCAG 2.3.1 1초 3번 기준과 거리 둠).",
            "퇴장: 아이콘 0.9배 + 사라짐 0.2초(강조 가속), 바탕 0.25초, 서재 1.02 → 1배 0.25초(강조 감속). 합 0.85초 안팎.",
            "누르면 건너뛴다. 반복 없음 — 앱 준비가 늦으면 다 그린 모습으로 멈춰 기다린다.",
            "동작 줄이기(애니메이션 삭제)면 고유 동작 없이 바로 서재."]
    mg_rules = ["강제 재생: 누르면 건너뛰기 · 일찍 끊기 없음(사용자 결정). 콜드 · 웜 스타트마다 1~2초가 더해진다.",
                "모션 1.35~1.8초 + 퇴장 0.25초, 길어도 5초 안(WCAG 2.2.2), 반복 없음.",
                "「빈 바탕」 안은 시스템 스플래시 아이콘을 투명으로 둬야 한다 — 실기기 확인 전. 「아이콘」 안은 지금 제약 그대로.",
                "기법은 변형 · 잘라 드러내기 · 크기 드러내기만. 경로 morph · 섬광 · 글로우 · 파티클 없음(WCAG 2.3.1).",
                "동작 줄이기(애니메이션 삭제)면 장면 없이 바로 서재."]
    spec = (f'<aside style="width: {spec_w}px; flex: none; box-sizing: border-box; border: 1px solid var(--line); border-radius: 24px; background: var(--surf); padding: 24px 26px; '
            f'display: flex; flex-direction: column; gap: 18px; align-self: flex-start">'
            f'<h2 style="margin: 0; font: 700 21px/1.3 {SERIF}">제약 · Android 12+ SplashScreen</h2>'
            f'<ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65">{"".join(f"<li>{t}</li>" for t in items)}</ul>'
            f'<h3 style="margin: 0; font-size: 15px">우리 규칙</h3>'
            f'<ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65">{"".join(f"<li>{t}</li>" for t in ours)}</ul>'
            f'<h3 style="margin: 0; font-size: 15px">모션그래픽 안 규칙 (2026-12-08)</h3>'
            f'<ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65">{"".join(f"<li>{t}</li>" for t in mg_rules)}</ul>'
            f'<h3 style="margin: 0; font-size: 15px">순서 (짧은 안)</h3>'
            f'<ol style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65"><li>시스템 스플래시: 바탕 + 고른 아이콘(정지)</li>'
            f'<li>앱이 같은 자리에서 이어받아 고유 동작(0.6초 안)</li><li>퇴장 0.25초</li><li>서재</li></ol>'
            f'<span style="font-size: 12px; line-height: 1.6; color: var(--ink2)">출처: {link(SRC_SPLASH, "Android · Splash screens")} · '
            f'{link("https://developer.android.com/guide/topics/manifest/activity-alias-element", "activity-alias")} · '
            f'{link("https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html", "WCAG 2.3.1")} · 곡선 {link(SRC_M3, "M3 모션 토큰")}. '
            f'근거 정리: research/splash-motion.md · research/app-icon-picker.md. 아이콘 그림은 「앱 아이콘 시안」 보드의 추린 후보 8.</span></aside>')
    W = 48 * 2 + 382 * per + 40 * (per - 1) + 40 + spec_w
    Hh = SPLASH_H
    play_all = (f'<button type="button" onClick="{H("playAll")}" style="min-height: 40px; align-self: flex-start; border: 1px solid var(--line2); border-radius: 999px; background: var(--surf); color: var(--ink); '
                f'padding: 0 16px 0 12px; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 600">{ic("restore", 16)}여덟 개 한꺼번에 다시 보기</button>')
    body = (head("스플래시 · 앱 시작 · 아이콘마다",
                 "앱 아이콘을 고르면 시작 화면도 그 아이콘의 것으로 바뀐다(추린 후보 8). 위 줄 = 모션그래픽 세 안(사용자 요청 2026-12-08, 1~2초 강제 재생, 기본 아이콘으로 시제작 — 방향을 고르면 여덟 아이콘으로 넓힌다). "
                 "아래 줄 = 앞서 그린 짧은 안(정지 아이콘에서 부분 하나만 움직임, 0.85초). 바탕은 시안 도구 띠의 라이트/다크를 따른다.",
                 "카드마다 「다시 보기」 · 위 버튼으로 세 안 / 여덟 개 한꺼번에 · 라이트/다크로 바탕을 바꿔 보세요", W, Hh,
                 '<div style="display: flex; gap: 10px">' + play_all.replace('playAll', 'playMg').replace('여덟 개 한꺼번에 다시 보기', '모션그래픽 세 안 다시 보기') + play_all + '</div>')
            + f'<div style="display: flex; gap: 40px; align-items: flex-start"><div style="display: flex; flex-direction: column; gap: 48px">{mg_row}{rows}</div>{spec}</div>' + tail())
    spec_js = {}
    for sp in SPLASH:
        tot = icon_total(sp)
        spec_js[sp["k"]] = dict(
            anim={e: f"{kf} {t}s {EZ[c]} {d}s both" for e, kf, t, c, d in sp["anim"]},
            out={e: f"{kf} {t}s {EZ[c]} {d}s both" for e, kf, t, c, d in OUT_ANIM},
            libIn=f"{LIB_IN[0]} {LIB_IN[1]}s {EZ[LIB_IN[2]]} both",
            t1=int(round((tot + HOLD) * 1000)), t2=260)
    for sp in MG:
        spec_js[sp["k"]] = dict(
            anim={e: f"mg{sp['k']}{e} {sp['T']}s linear 0s both" for e in sp["kf"]},
            out={e: f"{kf} {t}s {EZ[c]} {d}s both" for e, kf, t, c, d in OUT_ANIM},
            libIn=f"{LIB_IN[0]} {LIB_IN[1]}s {EZ[LIB_IN[2]]} both",
            pre=sp["pre"], post=sp["post"], s0="시스템 스플래시 · " + sp["f0"], s1="모션그래픽",
            t1=int(round((sp["T"] + HOLD) * 1000)), t2=260)
    init = {**{sp["k"]: 0 for sp in SPLASH}, **{sp["k"]: 4 for sp in MG}}  # 모션그래픽 카드는 처음에 끝 모습(4)
    keys = ["icon", "disc", "glyph", "splash", "libIn", "text", "drop", "nib", "flame", "slit", "body"] + sorted({e for sp in SPLASH for e, *_ in sp["anim"]})
    keys = list(dict.fromkeys(keys))
    logic = f"""    const s = this.state;
    const SP = {json.dumps(spec_js)};
    const KEYS = {json.dumps(keys)};
    const STEP = {{ '-1': '', 0: '정지 아이콘(시스템 스플래시)', 1: '이어받아 고유 동작', 2: '퇴장', 3: '서재', 4: '끝 모습 · 다시 보기를 누르세요' }};
    const out = {{ ...base }};
    const play = (k) => this.run(k, [[0, {{ [k]: -1 }}], [30, {{ [k]: 0 }}], [330, {{ [k]: 1 }}], [330 + SP[k].t1, {{ [k]: 2 }}], [330 + SP[k].t1 + SP[k].t2, {{ [k]: 3 }}]]);
    Object.keys(SP).forEach((k) => {{
      const p = SP[k], ph = s[k];
      const o = {{ showSplash: (ph >= -1 && ph <= 2) || ph === 4, showLib: ph === 2 || ph === 3, step: (ph === 0 && p.s0) || (ph === 1 && p.s1) || STEP[ph] }};
      KEYS.forEach((e) => {{ o[e] = ''; }});
      if (ph <= 0 && p.pre) Object.keys(p.pre).forEach((e) => {{ o[e] = p.pre[e]; }});
      if (ph === 4 && p.post) Object.keys(p.post).forEach((e) => {{ o[e] = p.post[e]; }});
      if (ph === 1) Object.keys(p.anim).forEach((e) => {{ o[e] = 'animation: ' + p.anim[e] + ';'; }});
      if (ph === 2) {{
        Object.keys(p.out).forEach((e) => {{ o[e] = 'animation: ' + p.out[e] + ';'; }});
        if (p.post) Object.keys(p.post).forEach((e) => {{ o[e] = p.post[e]; }});
        o.libIn = 'animation: ' + p.libIn + ';';
      }}
      out[k] = o;
      out[k + 'Play'] = () => play(k);
    }});
    out.playAll = () => Object.keys(SP).filter((k) => k[0] === 's').forEach(play);
    out.playMg = () => Object.keys(SP).filter((k) => k[0] === 'm').forEach(play);
    return out;"""
    return ("motion/Splash.dc.html", page("스플래시 · 앱 시작", W, Hh, body, logic, extra_css=MOTION_CSS + "\n" + SPLASH_CSS + "\n" + MG_CSS, state_init=json.dumps(init), methods=RUN_METHODS), (W, Hh), init)


CW_METHOD = """
  playCw(slow) {
    const g = (900 + 600 * (slow ? 5 : 1));
    const seq = [['line', '대사'], ['scene', '대사 → 장면 · 프로필이 작아지고 입력란이 넓어짐'], ['note', '장면 → 지침 · 첨부가 커짐'],
                 ['scene', '지침 → 장면 · 첨부가 작아짐'], ['line', '장면 → 대사 · 프로필이 커짐']];
    let prev = 'line';
    this.run('cw', seq.map(([m, st], i) => { const o = [i ? 500 + (i - 1) * g : 0, { cw: m, cwPrev: prev, cwN: i ? (this.state.cwN || 0) + i : 0, cwSlow: slow, cwStep: st }]; prev = m; return o; }));
  }"""
CARD_RECT = (468, 16, 538)  # 위키 목록의 「유리등」 카드: 위·옆 여백, 아래 끝(px). 미리보기에서 잰 값.

# 보드 높이(미리보기에서 scrollHeight를 재서 맞춘 값)
TRANS_H = 3800
ICON_H = 4220
SPLASH_H = 3860

TITLES = {
    "motion/Transitions.dc.html": "전환 · 모션 · 시트 + 에서 펼치기 · 패널 밀어 넣기 · 페이드 · 장면 모드 입력란 가운데로 축소(+ 반짝 실험)",
    "motion/Splash.dc.html": "스플래시 · 아이콘마다 8 · 정지 아이콘에서 이어받아 부분 하나가 한 번 → 서재",
    "motion/Icon.dc.html": "앱 아이콘 시안 · 추린 후보 8(고른 5 다듬음 + 섞어 본 3) + 설계 방법별 후보 16개",
}


# ───────────────────────── 정적 미리보기 (런타임 없이 눈으로 확인) ─────────────────────────
STUB = "class DCLogic{constructor(p){this.props=p||{}} setState(o){Object.assign(this.state,typeof o==='function'?o(this.state):o)}}\n"


def render_values(html, override):
    m = re.search(r"data-dc-script data-props='[^']*'>(.*?)</script>", html, re.S)
    js = (STUB + m.group(1) + "\nconst c = new Component({});\nObject.assign(c.state, " + json.dumps(override, ensure_ascii=False) + ");\n"
          "const v = c.renderVals();\nconst fns = [];\n"
          "const walk = (o, p) => { for (const [k, x] of Object.entries(o)) { if (typeof x === 'function') fns.push(p + k); else if (x && typeof x === 'object') walk(x, p + k + '.'); } };\n"
          "walk(v, '');\nconsole.log(JSON.stringify({ v, fns }));")
    r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr)
    return json.loads(r.stdout)


def lookup(v, path):
    for p in path.split("."):
        if not isinstance(v, dict) or p not in v:
            raise KeyError(path)
        v = v[p]
    return v


def to_static(html, override=None):
    res = render_values(html, override or {})
    vals, fns = res["v"], set(res["fns"])
    tpl = html.split("<x-dc>", 1)[1].split("</x-dc>", 1)[0]
    # 이벤트 구멍: 함수인지 확인하고 지운다
    for attr, path in re.findall(r'\s(on[A-Z]\w*)="\{\{ ([\w.]+) \}\}"', tpl):
        assert path in fns, f"{attr}의 {path}가 함수가 아님"
    tpl = re.sub(r'\son[A-Z]\w*="\{\{ [\w.]+ \}\}"', "", tpl)
    pat = re.compile(r'<sc-if value="\{\{ ([\w.]+) \}\}"[^>]*>((?:(?!<sc-if ).)*?)</sc-if>', re.S)
    while True:
        new = pat.sub(lambda m: m.group(2) if lookup(vals, m.group(1)) else "", tpl)
        if new == tpl:
            break
        tpl = new
    assert "<sc-" not in tpl, "sc 태그가 남음"

    def fill(m):
        x = lookup(vals, m.group(1))
        return ("true" if x else "false") if isinstance(x, bool) else str(x)
    tpl = re.sub(r"\{\{ ([\w.]+) \}\}", fill, tpl)
    assert "{{" not in tpl, "풀리지 않은 구멍: " + tpl[tpl.index("{{"):tpl.index("{{") + 60]
    tpl = tpl.replace("<helmet>", "").replace("</helmet>", "")
    title = re.search(r"<title>(.*?)</title>", html).group(1)
    return f'<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<title>{title} (미리보기)</title>\n</head>\n<body>\n{tpl}\n</body>\n</html>\n'


PREVIEWS = {  # 파일 → [(꼬리표, 상태 덮어쓰기)]
    "motion/Transitions.dc.html": [("", {}), ("-open", {"push": True, "pushN": 1, "drw": True, "drwN": 1, "sht": "in", "mode": "note", "rgWho": "하늬", "rgPop": "open", "svOn": True, "wide": False,
                                             "ct": "in", "sz": "person", "cw": "scene", "cwPrev": "line", "cwN": 1}),
                                   ("-closed", {"push": False, "pushN": 2, "drw": False, "drwN": 2, "sht": "out", "ct": "out",
                                                "rgPop": "close", "sz": "shrink", "cw": "note", "cwPrev": "scene", "cwN": 2, "mode": "line", "mdPrev": "note", "mdAnim": True}),
                                   ("-dark", {"dark": True})],
    "motion/Splash.dc.html": [("", {}), ("-library", {f"s{i}": 3 for i in range(8)}), ("-play", {**{f"s{i}": 1 for i in range(8)}, **{f"m{i}": 1 for i in range(3)}}), ("-out", {**{f"s{i}": 2 for i in range(8)}, **{f"m{i}": 2 for i in range(3)}}), ("-pre", {f"m{i}": 0 for i in range(3)}), ("-dark", {"dark": True})],
    "motion/Icon.dc.html": [("", {}), ("-noguides", {"guides": False}), ("-dark", {"dark": True})],
}


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = args[0] if args else "project"
    boards = [transitions_board(), splash_board(), icon_board()]
    sizes = {}
    for name, html, wh, _ in boards:
        assert "infinite" not in html
        write(root, name, html)
        sizes[name] = list(wh)
    if "--preview" in sys.argv:
        pv = Path(__file__).resolve().parent.parent / ".preview"
        for name, html, _, _ in boards:
            for tag, ov in PREVIEWS[name]:
                write(pv, name.replace(".dc.html", tag + ".html"), to_static(html, ov))
    print(json.dumps(sizes, ensure_ascii=False))
