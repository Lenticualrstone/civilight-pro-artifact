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
    ("디더", "size", "lin", "Bayer 4×4 점 16단계 · 너비 변화와 같은 시간", "장면 모드로 들고 날 때 입력란 (후보) · 그 밖은 일반 페이드"),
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

    # 13 입력란 넓어짐 (사용자: 장면 모드로 들고 날 때 넓어지고 줄어드는 연출은 좋음 → 디더를 더해 보기, 2026-12-08)
    #   기존 = 프로필 자리가 줄며 투명도로 사라짐 · 가 = 프로필이 점(디더)으로 사라짐 · 나 = 가 + 입력란 테두리(둥근 알약 ↔ 각진 띠)도 디더로 바뀜
    #   너비는 세 안 모두 같은 시간·곡선으로 부드럽게. 나가는 쪽의 끝 모습은 정적 스타일로도 적어 둔다(동작 줄이기면 그 모습 그대로).
    from flow import COMPOSER_SHAPE
    comp_line = composer(S(), "", "하늬")
    spk = re.search(r'<button type="button" aria-label="화자 바꾸기 \(지금 하늬\)".*?</button>', comp_line, re.S).group(0)
    row_open = '<div style="display: flex; gap: 8px; align-items: center">'
    box = '<div style="flex: 1; min-height: 44px; '
    box_tail = 'display: flex; align-items: center; background: var(--bg); '
    EMPTY = EMPTY_TILE
    def outline(mode, k, bw_box):
        return (f'<span aria-hidden="true" style="position: absolute; inset: -{bw_box}px; z-index: -1; pointer-events: none; box-sizing: border-box; '
                f'{COMPOSER_SHAPE[mode]}; background: var(--bg); {DITHER_BOX}{H("cw." + k)}"></span>')
    def cw_frame(v):
        dz = v != "fade"
        wrap = "display: flex; justify-content: center; " if dz else ""
        hid_btn = f"-webkit-mask-image: {EMPTY}; mask-image: {EMPTY}; {DITHER_BOX}" if dz else "opacity: 0; "
        cs = composer(S(), "", "하늬", mode="장면")
        cs = must(cs, row_open, row_open + f'<div aria-hidden="true" style="flex: none; overflow: hidden; width: 0; margin-right: -8px; {wrap}{hid_btn}{H("cw.btn_" + v)}">{spk}</div>')
        cl = must(comp_line, spk, f'<div style="flex: none; overflow: hidden; width: 44px; {wrap}{DITHER_BOX if dz else ""}{H("cw.btn_" + v)}">{spk}</div>')
        if v == "d2":
            # 테두리·바탕은 겹친 두 겹이 그리고(옛 모양은 점으로 사라지고, 새 모양은 점으로 나타남), 상자 자신은 투명
            flat = "position: relative; z-index: 0; border-color: transparent; background: transparent; "
            cs = must(cs, box_tail, box_tail + flat)
            cs = must(cs, '"><span style="display: inline-block; width: 2px', '">' + outline("대사", "olOldS", 1.5) + outline("장면", "olNewS", 1.5) + '<span style="display: inline-block; width: 2px')
            cl = must(cl, box_tail, box_tail + flat)
            cl = must(cl, '"><span style="display: inline-block; width: 2px', '">' + outline("장면", "olOldL", 1) + outline("대사", "olNewL", 1) + '<span style="display: inline-block; width: 2px')
        else:
            cs = must(cs, box, box + H("cw.box") + " ")
            cl = must(cl, box, box + H("cw.box") + " ")
        return frame(sc_if("cw.line", layer(must(ed, base_comp, cl)), True) + sc_if("cw.scene", layer(must(ed, base_comp, cs))))
    cw_lab = (("fade", "기존 · 투명도로 사라짐"), ("d1", "가 · 프로필이 점으로 사라짐"), ("d2", "나 · 가 + 테두리도 점으로 바뀜"))
    f_cw = ('<div style="display: flex; gap: 24px">' + "".join(
        f'<div style="display: flex; flex-direction: column; gap: 8px"><b style="font-size: 13px">{lb}</b>{cw_frame(v)}</div>' for v, lb in cw_lab) + '</div>')
    CW_W = 382 * 3 + 24 * 2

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
        ("입력란 넓어짐 · 장면 모드 + 디더", f"너비 {S_('size', 'std')} · 디더 {sec('pop')} {EZ_NAME['lin']}(프로필 먼저 사라짐, 너비 0.1초 뒤) · Bayer 4×4, 점 {DOT}px",
         "장면을 고르면 왼쪽 프로필 자리가 줄며 입력란이 넓어지고, 대사로 돌아오면 좁아진다. 세 안을 나란히 — 사라지고 나타나는 것을 투명도 / 점으로. 「느리게 ×5」로 단계를 본다.",
         "cwPlay", "cw.step", f_cw, CW_W, (("cwSlowPlay", "느리게 ×5"),)),
    ]
    html_cards = [demo_card(*c) for c in cards]
    gap = 40
    row2_w = 788 + 382 * 4 + gap * 4
    tok_w = row2_w - (382 * 4 + gap * 4)
    sub = (f'<div style="display: flex; flex-direction: column; gap: 4px; border-top: 1px solid var(--line); padding-top: 24px">'
           f'<h2 style="margin: 0; font: 700 22px/1.3 {SERIF}">부드러운 확장 · 디더 후보</h2>'
           f'<p style="margin: 0; font-size: 14px; line-height: 1.6; color: var(--ink2)">디더는 화면 전환에서는 빼고(일반 페이드 채택), 장면 모드 입력란에만 후보로 둔다. 열기와 닫기를 짝으로 보여 준다. '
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
                ct="idle", ctStep="목록", sz="place", szN=0, szStep="장소", cw="line", cwSlow=False, cwStep="대사")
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
    // 입력란: 너비는 표준 곡선, 디더는 같은 시간 선형(점이 고르게 바뀌게). 느리게 ×5면 모두 5배.
    const cT = DUR.size * (s.cwSlow ? 5 : 1), inS = s.cw === 'scene', back = s.cw === 'back';
    const W2 = (k, d) => k + ' ' + cT + 's ' + EZ.std + ' ' + (d || 0) + 's both';
    const D = (k, t, d) => k + ' ' + (t || cT) + 's linear ' + (d || 0) + 's both';
    // 프로필: 너비가 먼저 줄면 점이 보이기 전에 잘려 나가므로, 들어갈 때는 점으로 먼저 사라지고(0.16초) 0.1초 뒤 자리가 준다.
    // 나올 때는 자리가 먼저 생기고 0.12초 뒤 점으로 나타난다.
    const k = s.cwSlow ? 5 : 1, dT = DUR.pop * k;
    const cw = {{ line: s.cw !== 'scene', scene: inS, step: s.cwStep,
      btn_fade: inS ? A('mvCollapseW', cT, EZ.std) : back ? A('mvExpandW', cT, EZ.std) : '',
      btn_d1: inS ? 'animation: ' + W2('mvCollapseW2', .1 * k) + ', ' + D('mvDitherOut', dT) + ';' : back ? 'animation: ' + W2('mvExpandW2') + ', ' + D('mvDitherIn', dT, .12 * k) + ';' : '',
      box: inS ? A('mvToScene', cT, EZ.std) : back ? A('mvToLine', cT, EZ.std) : '',
      olOldS: inS ? 'animation: ' + D('mvDitherOut') + ';' : '', olNewS: inS ? 'animation: ' + D('mvDitherIn') + ';' : '',
      olOldL: back ? 'animation: ' + D('mvDitherOut') + ';' : '', olNewL: back ? 'animation: ' + D('mvDitherIn') + ';' : '' }};
    cw.btn_d2 = cw.btn_d1;
    // 옛 테두리는 끝 모습(다 사라짐)을 정적 스타일로도 적는다 → 동작 줄이기면 새 모양만 보인다
    const hide = '-webkit-mask-image: ' + {json.dumps(EMPTY_TILE)} + '; mask-image: ' + {json.dumps(EMPTY_TILE)} + ';';
    cw.olOldS = hide + cw.olOldS; cw.olOldL = hide + cw.olOldL;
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


def glyph_lamp(c, a=None):
    fg = c["fg"]
    return (f'<path d="M46 30h16" style="fill: none; stroke: {fg}; stroke-width: 4; stroke-linecap: round; {_st(a, "cap")}"></path>'
            f'<path d="M40 77V48a14 14 0 0 1 28 0v29" style="fill: none; stroke: {fg}; stroke-width: 4; stroke-linejoin: round; --len: 102; stroke-dasharray: 102; {_st(a, "arch")}"></path>'
            f'<path d="M37 80h34" style="fill: none; stroke: {fg}; stroke-width: 4; stroke-linecap: round; --len: 34; stroke-dasharray: 34; {_st(a, "base")}"></path>'
            f'<path d="M54 51c4 5 6.5 8.5 6.5 12a6.5 6.5 0 0 1-13 0c0-3.5 2.5-7 6.5-12z" style="fill: {c["acc"]}; transform-box: fill-box; transform-origin: 50% 100%; {_st(a, "flame")}"></path>')


def glyph_nodes(c, a=None):
    fg, fill = c["fg"], c["fill"]
    pop = "transform-box: fill-box; transform-origin: center; "
    return (f'<path d="M37 38L54 70" style="fill: none; stroke: {fg}; stroke-width: 3.5; --len: 37; stroke-dasharray: 37; {_st(a, "l1")}"></path>'
            f'<path d="M54 70L71 38" style="fill: none; stroke: {fg}; stroke-width: 3.5; --len: 37; stroke-dasharray: 37; {_st(a, "l2")}"></path>'
            f'<rect x="29" y="30" width="16" height="16" rx="1.5" style="fill: {fill}; stroke: {fg}; stroke-width: 4; {pop}{_st(a, "sq")}"></rect>'
            f'<path d="M71 28L81 38L71 48L61 38Z" style="fill: {fill}; stroke: {fg}; stroke-width: 4; stroke-linejoin: round; {pop}{_st(a, "dia")}"></path>'
            f'<circle cx="54" cy="70" r="9" style="fill: {c["acc"]}; {pop}{_st(a, "dot")}"></circle>')


def glyph_script(c, a=None):
    fg = c["fg"]
    return (f'<rect x="30" y="32" width="48" height="12" rx="1.5" style="fill: {fg}"></rect>'
            f'<circle cx="36" cy="57" r="6" style="fill: none; stroke: {c["acc"]}; stroke-width: 3.5"></circle>'
            f'<path d="M48 57H77" style="fill: none; stroke: {fg}; stroke-width: 4; stroke-linecap: round"></path>'
            f'<circle cx="36" cy="74" r="6" style="fill: none; stroke: {fg}; stroke-width: 3.5"></circle>'
            f'<path d="M48 74H68" style="fill: none; stroke: {fg}; stroke-width: 4; stroke-linecap: round"></path>')


def glyph_fold(c, a=None):
    fg = c["fg"]
    ln = lambda y, x2, k: f'<path d="M62 {y}H{x2}" style="fill: none; stroke: {fg}; stroke-width: 3; stroke-linecap: round; {_st(a, k)}"></path>'
    return (f'<rect x="31" y="33" width="22" height="42" rx="2.5" style="fill: {fg}; {_st(a, "left")}"></rect>'
            f'<rect x="57.75" y="34.75" width="18.5" height="38.5" rx="2" style="fill: {c["fill"]}; stroke: {fg}; stroke-width: 3.5; transform-box: fill-box; transform-origin: 0% 50%; {_st(a, "right")}"></rect>'
            + ln(50, 72, "t1") + ln(58, 72, "t2") + ln(66, 69, "t3")
            + f'<path d="M67 34.75V46l3-2.6 3 2.6V34.75z" style="fill: {c["acc"]}; {_st(a, "mark")}"></path>')


PALE, SHADE = LIGHT["pc"], LIGHT["onPc"]


def glyph_violet(c, a=None, parts=("body", "light")):
    """보랏빛 등불 · 셀 채색: 유리(바이올렛) · 그림자 한 단(짙은 바이올렛, 경계 또렷) · 불빛(옅은 바이올렛). 그라디언트·광택 없음."""
    ink, glass, shade, light, gold = c["fg"], c.get("glass", c["fg"]), c.get("shade", c["fg"]), c.get("light", c["bg"]), c["acc"]
    out = '<g transform="translate(0 4)">'
    if "body" in parts:
        out += (f'<path d="M47 31a7 7 0 0 1 14 0" style="fill: none; stroke: {ink}; stroke-width: 3.5; stroke-linecap: round"></path>'
                f'<circle cx="54" cy="23.2" r="2.2" style="fill: {gold}"></circle>'
                f'<path d="M43 31h22l4 7H39z" style="fill: {ink}"></path>'
                f'<rect x="41" y="38" width="26" height="32" style="fill: {glass}"></rect>'
                f'<rect x="58" y="38" width="9" height="32" style="fill: {shade}"></rect>'
                f'<path d="M39 70h30l-3 7H42z" style="fill: {ink}"></path>')
    if "light" in parts:
        out += f'<path d="M52 44c4.5 5 7 8.5 7 12.5a7 7 0 0 1-14 0c0-4 2.5-7.5 7-12.5z" style="fill: {light}"></path>'
    return out + '</g>'


ICONS = [
    dict(id="lamp", name="가 · 유리등", glyph=glyph_lamp, c=dict(bg=INK, fg=ON_INK, acc=VIO_L, fill=INK), accent="바이올렛",
         intent="쓰는 사람 곁의 등 하나. 먹색 바탕에 유리등 윤곽, 불씨 하나만 바이올렛.", like="랜턴·전구 계열과 겹칠 수 있음"),
    dict(id="nodes", name="나 · 이음", glyph=glyph_nodes, c=dict(bg=PAPER, fg=INK, acc=VIO, fill=PAPER), accent="바이올렛",
         intent="원고(사각)·인물(원)·분기점(마름모)을 선으로 잇는다. 노드 화면의 모양 언어 그대로.", like="공유 아이콘(세 점 두 선)과 구분 — 모양이 셋 다 다르고 V자"),
    dict(id="script", name="다 · 대본", glyph=glyph_script, c=dict(bg=PAPER, fg=INK, acc=VIO, fill=PAPER), accent="바이올렛",
         intent="장면 띠 아래 대사 두 줄. 에디터 블록(각진 띠·원형 프로필) 그대로, 지금 화자 링만 바이올렛.", like="채팅·목록 아이콘처럼 읽힐 수 있음"),
    dict(id="violet", name="마 · 보랏빛 등불", glyph=glyph_violet, c=dict(bg=PALE, fg=INK, acc=GOLD, fill=PALE, glass=VIO, shade=SHADE, light=VIO_L), accent="바이올렛(면 3단) + 금 점",
         intent="셀 채색 등불. 평평한 바이올렛 세 단(유리 · 또렷한 그림자 한 단 · 불빛)과 먹색 뚜껑·받침, 손잡이 위 금 점 하나.", like="랜턴 이모지·게임 아이템과 겹칠 수 있음 — 면 수를 줄여 구분"),
    dict(id="fold", name="라 · 펼침", glyph=glyph_fold, c=dict(bg=PAPER, fg=INK, acc=GOLD, fill=PAPER), accent="금색",
         intent="펼친 폴더블: 왼쪽 먹색 사이드 패널, 오른쪽 원고, 금색 책갈피 하나.", like="책·리더 앱 아이콘과 가까움"),
]
WALL = {"light": LIGHT["sc2"], "dark": DARK["bg"]}
SLOT = {"light": LIGHT["line"], "dark": DARK["line"]}
LABEL = {"light": LIGHT["ink"], "dark": DARK["ink"]}
THEMED = {"light": dict(bg=LIGHT["line"], fg=LIGHT["ink"]), "dark": dict(bg=DARK["sc2"], fg=DARK["ink2"])}


def icon_svg(ico, size, view="18 18 72 72", mono=None, a=None):
    c = dict(ico["c"])
    if mono:
        c = dict(bg=mono["bg"], fg=mono["fg"], acc=mono["fg"], fill=mono["bg"])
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


def guides():
    return ('<svg aria-hidden="true" width="216" height="216" viewBox="0 0 108 108" style="position: absolute; left: 0; top: 0">'
            '<path d="M0 0H108V108H0Z M18 18V90H90V18Z" style="fill: var(--scrim); fill-rule: evenodd"></path>'
            '<rect x="0.4" y="0.4" width="107.2" height="107.2" style="fill: none; stroke: var(--ann); stroke-width: .8"></rect>'
            '<rect x="18" y="18" width="72" height="72" style="fill: none; stroke: var(--ann); stroke-width: .8; stroke-dasharray: 3 2"></rect>'
            '<circle cx="54" cy="54" r="33" style="fill: none; stroke: var(--ann); stroke-width: .8; stroke-dasharray: 1 1.6"></circle></svg>')


ICONS.insert(0, ICONS.pop(next(n for n, i in enumerate(ICONS) if i["id"] == "violet")))  # 사용자 지정 후보를 맨 앞에
ICON_COLS = [(216, "적응형 아이콘 · 108dp"), (276, "마스크 · 원 / 둥근 사각 / 물방울"), (240, "홈 화면 · 라이트 / 다크"), (220, "테마 아이콘(단색)"), (128, "작은 크기 · 48 / 24px")]


def icon_board():
    gap = 32
    intent_w = 280
    rows = ""
    for ico in ICONS:
        adaptive = (f'<div style="width: 216px; height: 216px; position: relative; border-radius: 6px; overflow: hidden; box-shadow: 0 0 0 1px var(--line)">'
                    f'{icon_svg(ico, 216, "0 0 108 108")}{sc_if("guidesOn", guides(), True)}</div>')
        mk = (f'<div style="display: flex; gap: 10px">{masked(ico, 84)}{masked(ico, 84, "squircle")}{masked(ico, 84, "drop")}</div>')
        hm = home(ico, "light") + home(ico, "dark")
        th = (f'<div style="display: flex; gap: 12px">{tile(masked(ico, 64, mono=THEMED["light"]), "light")}{tile(masked(ico, 64, mono=THEMED["dark"]), "dark")}</div>'
              + cap("배경화면 색으로 물든다(여기는 회색 예)"))
        two = lambda m: f'<div style="display: flex; align-items: center; gap: 16px">{masked(ico, 48)}{masked(ico, 24)}</div>'
        sm = (f'<div style="display: flex; flex-direction: column; gap: 8px">{tile(two("light"), "light", 128, 64)}{tile(two("dark"), "dark", 128, 64)}</div>')
        intent = (f'<div style="width: {intent_w}px; flex: none; display: flex; flex-direction: column; gap: 8px">'
                  f'<h2 style="margin: 0; font: 700 21px/1.3 {SERIF}">{ico["name"]}</h2>'
                  f'<p style="margin: 0; font-size: 14px; line-height: 1.6">{ico["intent"]}</p>'
                  f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">강조색: {ico["accent"]} 하나 · 바탕: { {INK: "먹색", PAPER: "흰 종이", PALE: "옅은 라일락"}[ico["c"]["bg"]] }</span>'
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
             f'<span>아이콘 색은 테마를 따르지 않는 고정 자산이라 hex로 둔다(라일락 레이븐 팔레트의 먹 {INK} · 종이 {PAPER} · 옅은 라일락 {PALE} · 바이올렛 {VIO}/{VIO_L}/{SHADE} · 금 {GOLD}). 홈 화면 바탕·옆 아이콘 자리는 회색 견본.</span></div>')
    body = (head("앱 아이콘 시안",
                 "「Civilight Pro」 아이콘 다섯 안(맨 위 「보랏빛 등불」은 요청 후보). 모두 직접 그린 SVG. 먹 흑백 바탕에 바이올렛이나 금색 중 한 가지만 작게 쓴다. "
                 "세계관을 잇는 노드, 원고, 빛에서 착안했다. 안마다 적응형 캔버스 · 마스크 · 홈 화면 · 테마 아이콘 · 48px를 본다.",
                 "「안내선 보기」로 108dp 캔버스·72dp·66dp 안내선을 켜고 끕니다", W, Hh)
            + header + f'<div style="display: flex; flex-direction: column">{rows}</div>' + notes + tail())
    logic = """    const g = this.state.guides;
    return { ...base, guidesOn: g, guidesPressed: g ? 'true' : 'false',
      toggleGuides: () => this.setState({ guides: !g }) };"""
    init = {"guides": True}
    return ("motion/Icon.dc.html", page("앱 아이콘 시안", W, Hh, body, logic, extra_css=MOTION_CSS, state_init=json.dumps(init)), (W, Hh), init)


# ───────────────────────── 3. 스플래시 ─────────────────────────
# 아이콘 애니메이션: (요소 키, 키프레임, 시간, 곡선, 지연). 모두 1초 이하, 시작 지연 0.
SPLASH = [
    dict(k="s1", ico=next(i for i in ICONS if i["id"] == "lamp"), name="안 1 · 등 켜기", bgIcon=True,
         intent="유리등 윤곽이 그려지고 불씨가 한 번 켜진다. 빛은 켜지는 순간까지만.",
         anim=[("cap", "mvIn", .2, "std", 0), ("arch", "mvDraw", .45, "std", 0), ("base", "mvDraw", .3, "std", .1), ("flame", "mvFlame", .3, "emDec", .5)],
         out=[("icon", "mvOutIcon", .22, "emAcc"), ("splash", "mvOut", .22, "std")], libIn=None,
         exit="아이콘이 작아지며 사라지고, 바탕이 걷혀 서재가 드러난다."),
    dict(k="s2", ico=next(i for i in ICONS if i["id"] == "nodes"), name="안 2 · 잇기", bgIcon=False,
         intent="원고 → 인물 → 분기점 순서로 노드가 놓이고 선이 이어진다. 세계관을 잇는 앱이라는 첫인상.",
         anim=[("sq", "mvPopIn", .2, "emDec", 0), ("l1", "mvDraw", .25, "std", .15), ("dot", "mvPopIn", .2, "emDec", .35),
               ("l2", "mvDraw", .25, "std", .45), ("dia", "mvPopIn", .2, "emDec", .65)],
         out=[("splash", "mvOut", .16, "std")], libIn=("mvRise", .22, "emDec"),
         exit="스플래시가 먼저 사라지고 서재가 24px 아래에서 올라온다."),
    dict(k="s3", ico=next(i for i in ICONS if i["id"] == "fold"), name="안 3 · 펼치기", bgIcon=False,
         intent="접힌 책이 펴지듯 오른쪽 면이 열리고, 금색 책갈피가 마지막에 내려앉는다. 폴더블을 펴는 몸짓.",
         anim=[("left", "mvIn", .15, "std", 0), ("right", "mvOpen", .4, "emDec", .1), ("t1", "mvIn", .2, "std", .4),
               ("t2", "mvIn", .2, "std", .45), ("t3", "mvIn", .2, "std", .5), ("mark", "mvDrop", .2, "emDec", .65)],
         out=[("splash", "mvOut", .22, "std")], libIn=("mvSettle", .22, "emDec"),
         exit="스플래시와 서재가 겹쳐 바뀐다. 서재는 98%에서 제자리로."),
]
SPLASH.insert(0, dict(k="s4", ico=None, name="안 0 · 보랏빛 등불 · 디더", bgIcon=True,
         intent="등불 몸체가 나타난 뒤, 불빛이 Bayer 점 패턴으로 번지며 한 번 켜진다. 글로우 없이 점으로만.",
         anim=[("body", "mvIn", .2, "std", 0), ("light", "mvDitherIn", .45, "lin", .2)],
         out=[("icon", "mvOutIcon", .22, "emAcc"), ("splash", "mvOut", .22, "std")], libIn=None,
         exit="아이콘이 작아지며 사라지고, 바탕이 걷혀 서재가 드러난다."))
SPLASH_C = {"s2": dict(bg="var(--bg)", fg="var(--ink)", acc="var(--p)", fill="var(--bg)"),
            "s3": dict(bg="var(--bg)", fg="var(--ink)", acc="var(--mark)", fill="var(--bg)")}
HOLD = .25


def icon_total(sp):
    return max(d + t for _, _, t, _, d in sp["anim"])


def splash_board():
    lib_html = bare(scr_library())
    cards = []
    for sp in SPLASH:
        k, ico = sp["k"], sp["ico"]
        a = {e: H(f"{k}.{e}") for e, *_ in sp["anim"]}
        if k == "s4":
            v = next(i for i in ICONS if i["id"] == "violet")
            sv = lambda inner, extra="": f'<svg aria-hidden="true" width="160" height="160" viewBox="18 18 72 72" style="position: absolute; inset: 0; display: block{extra}">{inner}</svg>'
            svg = (f'<div style="position: relative; width: 160px; height: 160px">'
                   + sv(f'<circle cx="54" cy="54" r="36" style="fill: {v["c"]["bg"]}"></circle>')
                   + f'<div style="position: absolute; inset: 0; {a["body"]}">{sv(glyph_violet(v["c"], parts=("body",)))}</div>'
                   + f'<div style="position: absolute; inset: 0; {DITHER_BOX}{a["light"]}">{sv(glyph_violet(v["c"], parts=("light",)))}</div></div>')
        elif sp["bgIcon"]:
            svg = (f'<svg aria-hidden="true" width="160" height="160" viewBox="18 18 72 72" style="display: block">'
                   f'<circle cx="54" cy="54" r="36" style="fill: {ico["c"]["bg"]}"></circle>{ico["glyph"](ico["c"], a)}</svg>')
        else:
            svg = (f'<svg aria-hidden="true" width="160" height="160" viewBox="18 18 72 72" style="display: block">{ico["glyph"](SPLASH_C[k], a)}</svg>')
        icon = f'<div style="position: absolute; left: 110px; top: 330px; width: 160px; height: 160px; {H(k + ".icon")}">{svg}</div>'
        splash = layer(icon, "background: var(--bg); " + H(k + ".splash"), 2, "true")
        lib = layer(lib_html, H(k + ".libIn"), 1)
        f = frame(sc_if(k + ".showLib", lib) + sc_if(k + ".showSplash", splash, True))
        tot = icon_total(sp)
        out_t = max(t for _, _, t, _ in sp["out"] + ([("", "", sp["libIn"][1], "")] if sp["libIn"] else []))
        chips = (f'<span style="display: inline-flex; gap: 12px; flex-wrap: wrap; font-size: 12px; color: var(--ink2)">'
                 + "".join(f'<span style="display: inline-flex; align-items: center; gap: 6px"><span style="width: 14px; height: 14px; border-radius: 4px; background: {v}; box-shadow: 0 0 0 1px var(--line2)"></span>{t} {v}</span>'
                           for t, v in (("라이트", LIGHT["bg"]), ("다크", DARK["bg"])) + ((("아이콘 배경", PALE if k == "s4" else ico["c"]["bg"]),) if sp["bgIcon"] else ()))
                 + '</span>')
        meta = (f"아이콘 {tot:.2f}초 → 퇴장 {out_t:.2f}초 · " + ("아이콘 배경 있음(160dp 원)" if sp["bgIcon"] else "아이콘 배경 없음(192dp 원 안)"))
        cards.append(
            f'<section aria-label="{sp["name"]}" style="width: 382px; flex: none; display: flex; flex-direction: column; gap: 14px">'
            f'<div style="height: 200px; box-sizing: border-box; display: flex; flex-direction: column; gap: 6px">'
            f'<h2 style="margin: 0; font: 700 19px/1.3 {SERIF}">{sp["name"]}</h2>'
            f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2); font-variant-numeric: tabular-nums">{meta}</span>'
            f'<p style="margin: 0; font-size: 13px; line-height: 1.55">{sp["intent"]}</p>'
            f'<p style="margin: 0; font-size: 13px; line-height: 1.55; color: var(--ink2)">퇴장: {sp["exit"]}</p>{chips}'
            f'<div style="display: flex; align-items: center; gap: 12px; margin-top: auto">{replay_btn(k + "Play", sp["name"])}'
            f'<span role="status" style="font-size: 13px; color: var(--ink2)">{H(k + ".step")}</span></div></div>{f}</section>')
    spec_w = 400
    items = ["배경은 불투명한 한 가지 색(windowSplashScreenBackground). 라이트·다크 따로.",
             "가운데 아이콘 하나. 아이콘 배경이 있으면 240dp 중 160dp 원 안, 없으면 288dp 중 192dp 원 안.",
             "아이콘 애니메이션은 AnimatedVectorDrawable, 휴대폰에서 1초(1,000ms) 이하 권장. 시작 지연은 166ms 이하.",
             "퇴장 애니메이션은 앱이 정한다(setOnExitAnimationListener → 끝나면 remove()).",
             "아래쪽 브랜드 이미지는 쓰지 않는다(가이드도 권하지 않음)."]
    ours = ["반복 없음. 시작이 1초보다 길어도 반복하지 않고 마지막 모습으로 멈춘다(가이드는 반복을 제안하지만 우리 규칙이 우선).",
            "빛은 한 번 켜지는 데까지. 글로우·광택 없음.",
            "동작 줄이기면 아이콘은 다 그려진 모습으로 바로, 퇴장도 바로 서재.",
            "퇴장 뒤 첫 화면은 서재(이어 쓰기 카드가 맨 위)."]
    spec = (f'<aside style="width: {spec_w}px; flex: none; box-sizing: border-box; border: 1px solid var(--line); border-radius: 24px; background: var(--surf); padding: 24px 26px; '
            f'display: flex; flex-direction: column; gap: 18px; align-self: stretch">'
            f'<h2 style="margin: 0; font: 700 21px/1.3 {SERIF}">제약 · Android 12+ SplashScreen</h2>'
            f'<ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65">{"".join(f"<li>{t}</li>" for t in items)}</ul>'
            f'<h3 style="margin: 0; font-size: 15px">우리 규칙</h3>'
            f'<ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65">{"".join(f"<li>{t}</li>" for t in ours)}</ul>'
            f'<h3 style="margin: 0; font-size: 15px">순서</h3>'
            f'<ol style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65"><li>시스템이 스플래시를 띄운다(들어오는 움직임은 시스템 몫)</li>'
            f'<li>아이콘 애니메이션 (1초 이하)</li><li>앱 준비가 끝나면 퇴장 {sec("screen")}</li><li>서재</li></ol>'
            f'<span style="margin-top: auto; font-size: 12px; line-height: 1.6; color: var(--ink2)">출처: {link(SRC_SPLASH, "Android · Splash screens")} · '
            f'곡선 {link(SRC_M3, "M3 모션 토큰")}. 아이콘 그림은 「앱 아이콘 시안」 보드의 마·가·나·라 안.</span></aside>')
    W = 48 * 2 + 382 * len(SPLASH) + 40 * len(SPLASH) + spec_w
    Hh = SPLASH_H
    body = (head("스플래시 · 앱 런치",
                 "앱을 켤 때 아이콘이 1초 안에 한 번 움직이고, 서재로 넘어간다. 네 안 모두 Android 12+ SplashScreen 규격(가운데 아이콘 · 단색 배경)을 지킨다. "
                 "바탕은 시안 도구 띠의 라이트/다크를 따른다.",
                 "안마다 「다시 보기」 · 위의 라이트/다크로 바탕색을 바꿔 보세요", W, Hh)
            + f'<div style="display: flex; gap: 40px; align-items: flex-start">{"".join(cards)}{spec}</div>' + tail())
    spec_js = {}
    for sp in SPLASH:
        tot = icon_total(sp)
        out_ms = max([t for *_, t, _ in [(o[0], o[1], o[2], o[3]) for o in sp["out"]]] + ([sp["libIn"][1]] if sp["libIn"] else []))
        spec_js[sp["k"]] = dict(
            anim={e: f"{kf} {t}s {EZ[c]} {d}s both" for e, kf, t, c, d in sp["anim"]},
            out={e: f"{kf} {t}s {EZ[c]} both" for e, kf, t, c in sp["out"]},
            libIn=(f"{sp['libIn'][0]} {sp['libIn'][1]}s {EZ[sp['libIn'][2]]} both" if sp["libIn"] else ""),
            t1=int(round((tot + HOLD) * 1000)), t2=int(round(out_ms * 1000)) + 30)
    init = {sp["k"]: 0 for sp in SPLASH}
    logic = f"""    const s = this.state;
    const SP = {json.dumps(spec_js)};
    const STEP = {{ '-1': '', 0: '다 그려진 모습', 1: '아이콘 애니메이션', 2: '퇴장', 3: '서재' }};
    const out = {{ ...base }};
    Object.keys(SP).forEach((k) => {{
      const p = SP[k], ph = s[k];
      const o = {{ showSplash: ph >= 0 && ph <= 2, showLib: ph >= 2, step: STEP[ph], icon: '', splash: '', libIn: '' }};
      Object.keys(p.anim).forEach((e) => {{ o[e] = ph === 1 ? 'animation: ' + p.anim[e] + ';' : ''; }});
      if (ph === 2) {{
        Object.keys(p.out).forEach((e) => {{ o[e] = 'animation: ' + p.out[e] + ';'; }});
        if (p.libIn) o.libIn = 'animation: ' + p.libIn + ';';
      }}
      out[k] = o;
      out[k + 'Play'] = () => this.run(k, [[0, {{ [k]: -1 }}], [30, {{ [k]: 1 }}], [30 + p.t1, {{ [k]: 2 }}], [30 + p.t1 + p.t2, {{ [k]: 3 }}]]);
    }});
    return out;"""
    return ("motion/Splash.dc.html", page("스플래시 · 앱 런치", W, Hh, body, logic, extra_css=DITHER_CSS, state_init=json.dumps(init), methods=RUN_METHODS), (W, Hh), init)


CW_METHOD = """
  playCw(slow) {
    const t = DUR_SIZE * (slow ? 5 : 1) * 1000;
    this.run('cw', [[0, { cw: 'line', cwSlow: slow, cwStep: '대사' }], [600, { cw: 'scene', cwStep: '대사 → 장면 · 넓어짐' }], [600 + t + 1100, { cw: 'back', cwStep: '장면 → 대사 · 좁아짐' }]]);
  }""".replace("DUR_SIZE", str(DUR["size"]))
CARD_RECT = (468, 16, 538)  # 위키 목록의 「유리등」 카드: 위·옆 여백, 아래 끝(px). 미리보기에서 잰 값.

# 보드 높이(미리보기에서 scrollHeight를 재서 맞춘 값)
TRANS_H = 3800
ICON_H = 1800
SPLASH_H = 1300

TITLES = {
    "motion/Transitions.dc.html": "전환 · 모션 · 시트 + 에서 펼치기 · 패널 밀어 넣기 · 페이드 · 장면 모드 입력란 디더 세 안",
    "motion/Splash.dc.html": "스플래시 · 앱 런치 네 안 · 보랏빛 등불(디더) / 등 켜기 / 잇기 / 펼치기 → 서재",
    "motion/Icon.dc.html": "앱 아이콘 시안 다섯 안 · 보랏빛 등불 / 유리등 / 이음 / 대본 / 펼침",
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
                                             "ct": "in", "sz": "person", "cw": "scene"}),
                                   ("-closed", {"push": False, "pushN": 2, "drw": False, "drwN": 2, "sht": "out", "ct": "out",
                                                "rgPop": "close", "sz": "shrink", "cw": "back", "mode": "line", "mdPrev": "note", "mdAnim": True}),
                                   ("-dark", {"dark": True})],
    "motion/Splash.dc.html": [("", {}), ("-library", {"s1": 3, "s2": 3, "s3": 3, "s4": 3}), ("-play", {"s1": 1, "s2": 1, "s3": 1, "s4": 1}), ("-dark", {"dark": True})],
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
