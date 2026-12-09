"""19 · 위키 「색상 시안지」 블록 — 본문 블록 여덟째, 색 고르기 공용 부품, 퍼스널 컬러 쓰임(제안) (확인 대기).

사용자 2026-12-09:
「인물/국가 등 위키문서에서 특별 블록으로 '색상 시안지' 블록이 있으면 좋을 것 같은데, 라벨지처럼해서, 긴 직사각형 블록의 좌측에
작은 정사각형 블록으로 색상이 표시되고, 그 우측에 정보(색상이름 등)을 적을 수 있는거야. 캐릭터별 아트를 바로 집어넣기 힘들 수
있으니까, 캐릭터 퍼스널 컬러라도 지정하고 싶거든.」
참고안: research/wiki-color-swatch.md · 블록 동작: 시안 15(꾹 = 메뉴 · 끌기, 자물쇠) · 색 고르기 부품: research/home-glass-card.md 「빛 색 고르기」
문구: 앱 0.3.0.0 조작어(삭제 · 변경 · 편집 · 키보드, 해요체)
실행: design/features 에서 `python3 gen/swatch.py project` (--preview 를 붙이면 .preview/pages/Swatch*.html 정적 스냅샷)
"""
import colorsys
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, screen, topbar  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX  # noqa: E402
from home import CL, CD, PLAN_NA  # noqa: E402
from confirm import menu  # noqa: E402
from wikiblocks import (note, caret, lk, keyboard, h_block, p_block, frame, part, ERR,  # noqa: E402
                        doc_top, toolbar, edit_screen)

IC.setdefault("swatch", '<rect x="3" y="6" width="18" height="12" rx="2"/><rect x="5.5" y="8.5" width="7" height="7" rx="1" fill="currentColor" stroke="none"/><path d="M15 10.5h3.5M15 13.5h2"/>')
IC.setdefault("dropper", '<path d="M14.5 4.5l5 5M17 7l-9.5 9.5-3 1 1-3L15 5M6 18l-2 2"/>')
IC.setdefault("copy", '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>')
IC.setdefault("trash", '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v6M14 11v6"/>')
IC.setdefault("morev", '<circle cx="12" cy="5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="19" r="1.3"/>')
IC.setdefault("para", '<path d="M5 7h14M5 12h14M5 17h9"/>')
IC.setdefault("h1", '<path d="M5 5v14M13 5v14M5 12h8M17 10l2-1.5V19"/>')
IC.setdefault("h2", '<path d="M4 5v14M11 5v14M4 12h7M15 11a2.2 2.2 0 1 1 4 1.3L15 19h4.5"/>')
IC.setdefault("quote", '<path d="M5 18v-5a5 5 0 0 1 4-5M5 13h4v5H5zM14 18v-5a5 5 0 0 1 4-5M14 13h4v5h-4z"/>')
IC.setdefault("callout", '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M8 5v14"/>')
IC.setdefault("image", '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.8"/><path d="M21 16l-5-5-8 8"/>')
IC.setdefault("drag", '<circle cx="9" cy="6" r="1.2"/><circle cx="15" cy="6" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="18" r="1.2"/><circle cx="15" cy="18" r="1.2"/>')

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/Swatch.dc.html"
TITLE = "19 · 위키 「색상 시안지」 블록 · 왼쪽 색 칩 + 이름 · 메모, 색 고르기 공용 부품, 퍼스널 컬러 쓰임 제안 (확인 대기)"
MONO = "ui-monospace, 'Roboto Mono', 'SFMono-Regular', monospace"

# 예시 인물 「하늬」의 색 (이름, 메모, 헥스)
C = [("먹빛 남색", "주 색 · 항해복과 머리카락", "#1F2A44"),
     ("등불 호박", "보조 색 · 유리등 불빛", "#D99A3D"),
     ("안개 회청", "눈 색 · 안개해를 닮음", "#9FB4BE")]
# 칩 경계 시험용
EDGE = [("소금 흰색", "종이와 거의 같은 흰색", "#FAFAF7"), ("돛천 상아", "옅은 상아", "#EFE8D8"),
        ("심지 먹", "거의 검정", "#141414"), ("밤바다", "짙은 남색", "#1A2230"), ("등불 호박", "중간 밝기", "#D99A3D")]
SURF_L, SURF_D = "#fcfcfc", "#191919"


# ───────── 색 계산 ─────────
def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def lum(h):
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(x) for x in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def weak(h, surf):
    """종이와 대비가 1.5:1 미만이면 칩 테를 짙게."""
    return contrast(h, surf) < 1.5


def ring(h):
    return f"var(--rk{int(weak(h, SURF_L))}{int(weak(h, SURF_D))})"


def hsv(h):
    r, g, b = rgb(h)
    return colorsys.rgb_to_hsv(r, g, b)


def hexof(hh, s, v):
    r, g, b = colorsys.hsv_to_rgb(hh, s, v)
    return "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))


# ───────── 블록 조각 ─────────
def chip(h, size=40, r=8, ring_css=None, label=None):
    rc = ring_css or ring(h)
    al = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return (f'<span{al} style="width: {size}px; height: {size}px; flex: none; border-radius: {r}px; background: {h}; '
            f'box-shadow: inset 0 0 0 1px {rc}; display: inline-block"></span>')


def hexlabel(h, size=11):
    return f'<span style="flex: none; font: 500 {size}px/1 {MONO}; letter-spacing: .02em; color: var(--aSil)">{h}</span>'


def strip_row(c, hexmode="show", name_caret=False, memo_caret=False, memo_ph=False, focus=False, chip_focus=False, handle=False, top_line="", name_ph=False):
    name, memo, h = c
    nm = (f'<span style="color: var(--ink2); font-weight: 500">색 이름</span>' if name_ph else name) + (caret() if name_caret else "")
    mm = (f'<span style="color: var(--ink2)">메모 (선택)</span>' if memo_ph else memo) + (caret() if memo_caret else "")
    hx = hexlabel(h) if hexmode == "show" else ""
    fx = "box-shadow: inset 0 0 0 1.5px var(--aVio); border-radius: 12px;" if focus else ""
    cf = "outline: 2px solid var(--aVio); outline-offset: 2px; border-radius: 10px;" if chip_focus else ""
    hd = f'<span style="flex: none; color: var(--ink2); display: inline-flex; margin-right: -4px">{ic("drag", 18)}</span>' if handle else ""
    return (f'<div style="display: flex; align-items: center; gap: 12px; min-height: 64px; padding: 8px 12px 8px 8px; box-sizing: border-box; {top_line} {fx}">'
            f'<span style="width: 48px; height: 48px; flex: none; display: inline-flex; align-items: center; justify-content: center; {cf}">{chip(h, 40, 8, label=f"{name} 색")}</span>'
            f'<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">'
            f'<span style="display: flex; align-items: baseline; gap: 8px"><b style="flex: 1; min-width: 0; font-size: 15px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{nm}</b>{hx}</span>'
            f'<span style="font-size: 13px; line-height: 1.45; color: var(--ink2)">{mm}</span></span>{hd}</div>')


def strips(colors, hexmode="show", states=None, title=None, add_row=False, handles=False, lifted_idx=None):
    """이어진 시안지(가) 또는 목록 블록(나)의 한 장. 행 사이는 절취선(점선)."""
    states = states or {}
    rows = ""
    for i, c in enumerate(colors):
        line = "border-top: 1px dashed var(--line2);" if (i > 0 or title) else ""
        rows += strip_row(c, hexmode, handle=handles, top_line=line, **states.get(i, {}))
    if title:
        rows = f'<div style="padding: 8px 12px 6px; font-size: 12px; font-weight: 700; color: var(--ink2)">{title}</div>' + rows
    if add_row:
        rows += (f'<div style="min-height: 48px; display: flex; align-items: center; gap: 10px; padding: 0 16px; border-top: 1px dashed var(--line2); font-size: 14px; font-weight: 600; color: var(--ink2)">'
                 f'{ic("plus", 18)}색 추가</div>')
    return f'<div style="flex: none; border: 1px solid var(--line); border-radius: 12px; background: var(--surf); overflow: hidden">{rows}</div>'


def lifted_strip(c):
    return (f'<div style="position: relative; z-index: 3; margin: 0 -4px; border-radius: 12px; background: var(--surf); '
            f'box-shadow: 0 10px 24px rgba(0,0,0,.22), 0 0 0 1px var(--line); transform: scale(1.02)">{strip_row(c)}</div>')


def ctx_top():
    return (h_block(1, "개요") + p_block(f'등대선 「여름별」의 견습 항해사. {lk("안개해")}에서 목소리를 처음 들은 사람.'))


def color_head():
    return h_block(2, "색")


def doc(body, extra="", locked=False, align="flex-start"):
    return screen(doc_top(locked) + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; justify-content: {align}">{body}</div>' + extra)


def tail():
    return h_block(3, "이야기") + p_block(f'{lk("북항")}에서 자라 열넷에 {lk("등불조합")}에 들어갔다.')


# ───────── 1 · 모양 두 안 ─────────
def a_one():
    body = ctx_top() + color_head() + strips(C) + tail()
    return doc(body, note("가 · 시안지 하나 = 블록 하나 = 색 하나. 시안지가 이어지면 한 장처럼 붙고 사이는 절취선. 색은 칩 안에만, 띠는 종이 그대로.", 704))


def b_list():
    body = ctx_top() + color_head() + strips(C, title="퍼스널 컬러") + tail()
    return doc(body, note("나 · 목록 블록 하나에 색 여럿. 맨 위에 블록 제목(선택). 보기 모습은 가와 거의 같고, 다른 것은 다루는 법.", 704))


def a_move():
    m = menu([("swatch", "색 변경", None, None), ("up", "위로", None, None), ("down", "아래로", None, None),
              ("plus", "아래에 블록 넣기", None, None), ("trash", "삭제", ERR, ERR)], "right: 18px; top: 362px; width: 210px")
    group1 = strips(C[:1])
    body = (ctx_top() + color_head()
            + f'<div style="display: flex; flex-direction: column; gap: 0">{group1}<div style="height: 8px"></div>{lifted_strip(C[1])}<div style="height: 8px"></div>{strips(C[2:])}</div>'
            + tail())
    return doc(body, m + note("가 · 색 하나를 꾹 — 그 시안지만 들리고 메뉴. 위로 · 아래로 · 끌기 · 삭제가 모두 색 하나 단위라 지금 블록 규칙 그대로.", 704))


def b_move():
    m = menu([("plus", "색 추가", None, None), ("up", "위로", None, None), ("down", "아래로", None, None),
              ("plus", "아래에 블록 넣기", None, None), ("trash", "삭제 · 색 3개 모두", ERR, ERR)], "right: 18px; top: 452px; width: 230px")
    lifted = (f'<div style="position: relative; z-index: 3; margin: 0 -4px; border-radius: 12px; '
              f'box-shadow: 0 10px 24px rgba(0,0,0,.22); transform: scale(1.02)">{strips(C, title="퍼스널 컬러", handles=True)}</div>')
    body = ctx_top() + color_head() + lifted + tail()
    return doc(body, m + note("나 · 꾹 누르면 블록 통째로. 색 하나의 순서는 행 끝 손잡이(새 동작 — 열린 질문), 색 하나 삭제는 칩 → 색 고르기 안 「이 색 삭제」.", 714))


def hex_compare():
    def mini(label, hexmode, extra=""):
        return (f'<div style="display: flex; flex-direction: column; gap: 8px; width: 380px"><b style="font-size: 13px">{label}</b>'
                f'{strips(C[:2], hexmode)}<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">{extra}</span></div>')
    return (f'<div style="display: flex; gap: 32px; align-items: flex-start">'
            + mini("ㄱ · 헥스 작게 보임 (추천)", "show", "은색 글자(메타 역할) 고정폭 11px, 이름 줄 오른쪽 끝. 그림 의뢰 · 채색에 바로 쓸 값이라 보이는 편이 낫다고 봄. 이름이 길면 이름이 줄어 말줄임.")
            + mini("ㄴ · 헥스 숨김", "hide", "글만 남아 더 조용함. 값은 칩을 누르면(보기) 작은 칸에 · 색 고르기 안에. 대신 한눈에 비교가 안 됨.")
            + '</div>')


def edge_panel(dark):
    surf, ink, ink2, line, sil = ("#191919", "#eeeeee", "#b4b4b4", "#3a3a3a", "#ADB0B7") if dark else ("#fcfcfc", "#202020", "#646464", "#d9d9d9", "#6F727A")
    soft, strong = ("rgba(255,255,255,.16)", "#8a8a8a") if dark else ("rgba(0,0,0,.14)", "#707070")
    rows = ""
    for i, (n, memo, h) in enumerate(EDGE):
        cr = contrast(h, surf)
        w = cr < 1.5
        rc = strong if w else soft
        tag = (f'<span style="font-size: 11px; font-weight: 700; color: {ink}">짙은 테</span>' if w else f'<span style="font-size: 11px; color: {ink2}">옅은 테</span>')
        line_css = f"border-top: 1px dashed {line};" if i else ""
        rows += (f'<div style="display: flex; align-items: center; gap: 12px; min-height: 60px; padding: 8px 12px 8px 8px; {line_css}">'
                 f'<span style="width: 48px; height: 48px; display: inline-flex; align-items: center; justify-content: center">'
                 f'<span style="width: 40px; height: 40px; border-radius: 8px; background: {h}; box-shadow: inset 0 0 0 1px {rc}"></span></span>'
                 f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><b style="font-size: 14px; color: {ink}">{n}</b>'
                 f'<span style="font-size: 12px; color: {ink2}">종이와 대비 {cr:.2f} : 1</span></span>'
                 f'<span style="display: flex; flex-direction: column; align-items: flex-end; gap: 4px"><span style="font: 500 11px/1 {MONO}; color: {sil}">{h}</span>{tag}</span></div>')
    bg = "#111111" if dark else "#f9f9f9"
    return (f'<div style="width: 380px; padding: 14px; border-radius: 16px; background: {bg}; display: flex; flex-direction: column; gap: 10px; box-sizing: border-box">'
            f'<b style="font-size: 13px; color: {ink}">{"다크" if dark else "라이트"} · 종이 {surf}</b>'
            f'<div style="border: 1px solid {line}; border-radius: 12px; background: {surf}; overflow: hidden">{rows}</div></div>')


def edge_block():
    rule = (f'<div style="flex: 1; min-width: 0; font-size: 13px; line-height: 1.65; color: var(--ink2)">'
            f'<b style="color: var(--ink)">칩 경계 규칙</b><br>· 칩 안쪽에 1px 테를 늘 둔다 — 라이트 먹 14% · 다크 흰 16%(옅은 테).<br>'
            f'· 칩과 종이의 대비가 <b style="color: var(--ink)">1.5 : 1 미만</b>이면 테를 짙게 — 라이트 #707070(종이와 {contrast("#707070", SURF_L):.1f} : 1) · 다크 #8A8A8A({contrast("#8a8a8a", SURF_D):.1f} : 1). 1.5 : 1은 이 시안이 정한 기준이고 1.4.11 통과 기준(3 : 1)이 아니다 — 짙은 테가 3 : 1을 넘어 칩 자리를 보이게 한다. 라이트에서는 흰 · 상아 칩이, 다크에서는 먹 · 밤바다 칩이 여기에 걸린다.<br>'
            f'· 칩 색 자체는 「표현이 곧 정보」라 대비 규칙의 예외로 보고(WCAG 1.4.11 이해 문서의 국기 · 열 지도 예), 칩이 <b style="color: var(--ink)">어디 있는지</b>만 테로 보이게 한다.<br>'
            f'· 테는 둥근 네모(8dp) 안쪽에 그려 칩 크기가 바뀌지 않는다. 그림자 · 광택 없음.<br>'
            f'· 칩은 보이기 40dp, 누르는 자리 48dp. 읽기 도구는 「하늬 · 먹빛 남색, 주 색」처럼 이름과 메모를 읽고, 헥스는 「자세히」에서.</div>')
    return f'<div style="display: flex; gap: 32px; align-items: flex-start">{edge_panel(False)}{edge_panel(True)}{rule}</div>'


# ───────── 2 · 넣기 · 고치기 ─────────
def block_sheet():
    def tile(icon, t, sub, new=False):
        badge = (f'<span style="position: absolute; right: 6px; top: 6px; font-size: 10px; font-weight: 700; color: var(--aLil); background: var(--tLil); border-radius: 999px; padding: 2px 6px">새</span>' if new else "")
        bd = "1.5px solid var(--aVio)" if new else "1px solid var(--line)"
        return (f'<div style="position: relative; display: flex; flex-direction: column; gap: 4px; min-height: 84px; box-sizing: border-box; padding: 10px 8px; border: {bd}; border-radius: 14px; background: var(--surf)">'
                f'<span style="color: var(--ink); display: inline-flex">{ic(icon, 22)}</span><b style="font-size: 13px; white-space: nowrap">{t}</b><span style="font-size: 11px; line-height: 1.35; color: var(--ink2)">{sub}</span>{badge}</div>')
    tiles = (tile("para", "문단", "본문 글") + tile("h1", "섹션 제목", "1. 2.") + tile("h2", "소제목", "2.1") + tile("quote", "인용", "출처 한 줄")
             + tile("callout", "콜아웃", "메모 · 주의 · 미정") + tile("image", "이미지", "자르고 캡션") + tile("nodes", "노드", "읽기 전용 창")
             + tile("swatch", "색상 시안지", "색 · 이름", True))
    return (f'<div style="flex: none; height: 302px; box-sizing: border-box; background: var(--bg); border-top: 1px solid var(--line2); padding: 6px 12px 12px; display: flex; flex-direction: column; gap: 8px">'
            f'<div style="display: flex; align-items: center; padding-left: 4px; min-height: 44px"><b style="flex: 1; font-size: 14px">블록 넣기 · 커서 아래에</b><span style="color: var(--ink2); width: 44px; display: inline-flex; justify-content: center">{ic("x", 20)}</span></div>'
            f'<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px">{tiles}</div></div>')


def f_add():
    body = ctx_top() + color_head() + p_block(f'바다 위에서 눈에 띄는 색을 고른다.{caret()}', focus=True)
    scr = (doc_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; justify-content: flex-end">{body}</div>'
           + toolbar("블록") + block_sheet())
    return screen(scr)


def bar(label, value, grad, pos, thumb):
    return (f'<div style="display: flex; flex-direction: column; gap: 6px">'
            f'<div style="display: flex; font-size: 12px; font-weight: 600; color: var(--ink2)"><span style="flex: 1">{label}</span><span style="font-family: {MONO}; color: var(--ink)">{value}</span></div>'
            f'<div role="slider" aria-label="{label}" aria-valuetext="{value}" style="position: relative; height: 28px; border-radius: 999px; background: {grad}; box-shadow: inset 0 0 0 1px rgba(0,0,0,.12)">'
            f'<span style="position: absolute; top: 50%; left: calc({pos * 100:.1f}% - {pos * 28:.1f}px); width: 28px; height: 28px; margin-top: -14px; border-radius: 999px; background: {thumb}; '
            f'box-shadow: 0 0 0 3px #fff, 0 0 0 4px rgba(0,0,0,.35), 0 2px 6px rgba(0,0,0,.25); box-sizing: border-box"></span></div></div>')


def bars(h):
    hh, s, v = hsv(h)
    hue_g = "linear-gradient(90deg, #f00, #ff0 17%, #0f0 33%, #0ff 50%, #00f 67%, #f0f 83%, #f00)"
    sat_g = f"linear-gradient(90deg, {hexof(hh, 0, v)}, {hexof(hh, 1, v)})"
    val_g = f"linear-gradient(90deg, #000, {hexof(hh, s, 1)})"
    return (bar("색상", f"{round(hh * 360)}°", hue_g, hh, hexof(hh, 1, 1))
            + bar("채도", f"{round(s * 100)}%", sat_g, s, h)
            + bar("밝기", f"{round(v * 100)}%", val_g, v, h))


def board_sv(h):
    """비교안: 채도 · 밝기 판 + 색상 막대."""
    hh, s, v = hsv(h)
    pure = hexof(hh, 1, 1)
    hue_g = "linear-gradient(90deg, #f00, #ff0 17%, #0f0 33%, #0ff 50%, #00f 67%, #f0f 83%, #f00)"
    return (f'<div role="slider" aria-label="채도 · 밝기" style="position: relative; height: 170px; border-radius: 12px; background: linear-gradient(to top, #000, transparent), linear-gradient(to right, #fff, {pure}); box-shadow: inset 0 0 0 1px rgba(0,0,0,.12)">'
            f'<span style="position: absolute; left: calc({s * 100:.1f}% - 12px); top: calc({(1 - v) * 100:.1f}% - 12px); width: 24px; height: 24px; border-radius: 999px; background: {h}; box-shadow: 0 0 0 3px #fff, 0 0 0 4px rgba(0,0,0,.35)"></span></div>'
            + bar("색상", f"{round(hh * 360)}°", hue_g, hh, pure))


def sel_chip(h, on=False, size=36, dashed=False, icon=None, label=""):
    if dashed:
        inner = f'<span style="width: {size}px; height: {size}px; border-radius: 999px; border: 1.5px dashed var(--line2); display: inline-flex; align-items: center; justify-content: center; color: var(--ink2); box-sizing: border-box">{ic(icon or "plus", 18)}</span>'
    else:
        chk = ""
        if on:
            cc = "#fff" if lum(h) < 0.4 else "#111"
            chk = f'<span style="color: {cc}; display: inline-flex">{ic("check", 18, 2.6)}</span>'
        inner = (f'<span style="width: {size}px; height: {size}px; border-radius: 999px; background: {h}; box-shadow: inset 0 0 0 1px {ring(h)}{", 0 0 0 2px var(--surf), 0 0 0 4px var(--ink)" if on else ""}; '
                 f'display: inline-flex; align-items: center; justify-content: center">{chk}</span>')
    return f'<span aria-label="{label}" style="width: 48px; height: 48px; flex: none; display: inline-flex; align-items: center; justify-content: center">{inner}</span>'


BASE = ["#202020", "#6B6B6B", "#F4F1EA", "#7A2E3A", "#B5523B", "#D99A3D", "#6E7B3A", "#2F6B5E", "#2E4A7A", "#5B4A8C"]


def chip_rows(sel, first_label="이 문서의 색", first=None, extra=""):
    first = first if first is not None else [c[2] for c in C]
    r1 = "".join(sel_chip(h, h == sel, label=h) for h in first) + extra
    r2 = "".join(sel_chip(h, h == sel and sel not in first, label=h) for h in BASE)
    return (f'<div style="display: flex; flex-direction: column; gap: 2px">'
            f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2)">{first_label}</span>'
            f'<div style="display: flex; flex-wrap: wrap; margin: 0 -6px">{r1}</div>'
            f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2); margin-top: 4px">기본 견본</span>'
            f'<div style="display: grid; grid-template-columns: repeat(5, 48px); justify-content: space-between; margin: 0 -6px">{r2}</div></div>')


def hex_field(text, focused=False, err=False):
    bd = f"2px solid {ERR}" if err else ("2px solid var(--focus)" if focused else "1px solid var(--line2)")
    return (f'<span style="flex: 1; min-width: 0; min-height: 48px; box-sizing: border-box; border: {bd}; border-radius: 12px; padding: 0 12px; display: flex; align-items: center; gap: 6px; background: var(--surf)">'
            f'<span style="font-size: 11px; font-weight: 700; color: var(--ink2)">헥스</span><span style="font: 500 15px/1 {MONO}">{text}</span>{caret() if focused else ""}</span>')


def preview_row(new, old, hex_html):
    return (f'<div style="display: flex; align-items: center; gap: 12px">'
            f'<span style="display: flex; flex-direction: column; align-items: center; gap: 4px">{chip(new, 52, 10)}<span style="font-size: 11px; color: var(--ink2)">지금</span></span>'
            f'<span style="display: flex; flex-direction: column; align-items: center; gap: 4px">{chip(old, 32, 7)}<span style="font-size: 11px; color: var(--ink2)">처음</span></span>'
            f'{hex_html}</div>')


def picker_inner(cur, old, mode="bars", revert="처음 색으로", first_label="이 문서의 색", first=None, extra_chip="", foot_left=""):
    free = bars(cur) if mode == "bars" else board_sv(cur)
    head = (f'<div style="display: flex; align-items: center; min-height: 40px"><b style="flex: 1; font-size: 18px">색 고르기</b>'
            f'<span style="min-height: 40px; padding: 0 6px; display: inline-flex; align-items: center; gap: 4px; font-size: 13px; font-weight: 600; color: var(--ink2)">{ic("restore", 16)}{revert}</span></div>')
    foot = (f'<div style="display: flex; gap: 10px; align-items: center">{foot_left}<div style="flex: 1">{btn("취소", "secondary")}</div><div style="flex: 1">{btn("완료")}</div></div>')
    return head + preview_row(cur, old, hex_field(cur)) + chip_rows(cur, first_label, first, extra_chip) + free + foot


def picker_sheet(inner):
    return (f'<div style="position: absolute; inset: 0; z-index: 4; background: var(--scrim); display: flex; flex-direction: column; justify-content: flex-end">'
            f'<div style="background: var(--surf); border-radius: 24px 24px 0 0; padding: 8px 18px 18px; display: flex; flex-direction: column; gap: 12px">'
            f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>{inner}</div></div>')


def f_pick_first():
    new = ("", "", "#1F2A44")
    body = ctx_top() + color_head() + strips([new], states={0: {"name_ph": True, "memo_ph": True, "chip_focus": True}})
    return doc(body, picker_sheet(picker_inner("#1F2A44", "#202020", first=[], first_label="이 문서의 색 · 아직 없음"))
               + note("새 시안지의 처음 색 = 먹(기본 견본 첫 칸). 막대를 움직이는 동안 위 칩이 바로 바뀐다.", 66))


def f_name():
    states = {0: {"name_caret": True, "focus": True, "memo_ph": True}}
    c = ("먹빛 남", "", "#1F2A44")
    body = ctx_top() + color_head() + strips([c], states=states)
    return edit_screen(body, extra_top=note("완료하면 이름 칸에 커서. 글을 누르면 그 자리에서 바로 고친다(자물쇠가 열린 문서). 칩을 누르면 색 고르기.", 66))


def f_next():
    states = {2: {"name_caret": True, "focus": True, "memo_ph": True, "name_ph": True}}
    cs = C[:2] + [("", "", "#D99A3D")]
    body = ctx_top() + color_head() + strips(cs, states=states)
    return edit_screen(body, extra_top=note("메모 칸에서 키보드 「다음」 → 바로 아래 새 시안지(칩은 앞 색 그대로, 이름부터). 빈 시안지에서 「다음」 · 뒤로 지우기면 그 시안지가 사라지고 문단으로. 목록이 이어지는 메모 앱 방식.", 66))


# ───────── 3 · 잠금 · 꾹 메뉴 ─────────
def l_menu():
    m = menu([("swatch", "색 변경", None, None), ("up", "위로", None, None), ("down", "아래로", None, None),
              ("plus", "아래에 블록 넣기", None, None), ("trash", "삭제", ERR, ERR)], "right: 18px; top: 362px; width: 210px")
    body = (ctx_top() + color_head()
            + f'<div style="display: flex; flex-direction: column">{strips(C[:1])}<div style="height: 8px"></div>{lifted_strip(C[1])}<div style="height: 8px"></div>{strips(C[2:])}</div>' + tail())
    return doc(body, m + note("열린 문서에서 꾹 — 들리고(짧은 진동) 메뉴. 누른 채 움직이면 메뉴가 닫히고 끌기(색 하나씩). 「색 변경」 = 칩을 누른 것과 같음.", 704))


def l_tap():
    pop = (f'<div style="position: absolute; left: 18px; top: 342px; z-index: 5; width: 250px; background: var(--surf); border-radius: 16px; padding: 14px; '
           f'box-shadow: 0 6px 20px rgba(0,0,0,.18), 0 0 0 1px var(--line); display: flex; flex-direction: column; gap: 10px">'
           f'<div style="display: flex; gap: 12px; align-items: center">{chip(C[1][2], 64, 12)}'
           f'<span style="display: flex; flex-direction: column; gap: 4px"><b style="font-size: 15px">{C[1][0]}</b><span style="font: 500 13px/1 {MONO}; color: var(--ink2)">{C[1][2]}</span>'
           f'<span style="font: 500 12px/1 {MONO}; color: var(--ink2)">RGB 217 154 61</span></span></div>'
           f'<span style="min-height: 44px; border-radius: 999px; box-shadow: 0 0 0 1px var(--line2); display: inline-flex; align-items: center; justify-content: center; gap: 6px; font-size: 14px; font-weight: 600">{ic("copy", 16)}헥스 복사</span></div>')
    body = ctx_top() + color_head() + strips(C, states={1: {"chip_focus": True}}) + tail()
    return doc(body, pop + note("잠긴 문서(보기)에서 칩을 누르면 색 고르기가 아니라 크게 보기 + 헥스 복사. 글을 누르면 아무 일 없음(메모 안 링크만 열림).", 704), locked=True)


def l_locked():
    m = menu([("edit", "이 블록 편집", "var(--aVio)", "var(--aVio)"), ("swatch", "색 변경", None, None), ("up", "위로", None, None),
              ("down", "아래로", None, None), ("plus", "아래에 블록 넣기", None, None), ("trash", "삭제", ERR, ERR)], "right: 14px; top: 362px; width: 220px")
    body = (ctx_top() + color_head()
            + f'<div style="display: flex; flex-direction: column">{strips(C[:1])}<div style="height: 8px"></div>{lifted_strip(C[1])}<div style="height: 8px"></div>{strips(C[2:])}</div>' + tail())
    return doc(body, m + note("잠긴 문서에서 꾹 — 맨 위 「이 블록 편집」(이름 · 메모를 그 자리에서), 「색 변경」은 색 고르기를 바로. 다 쓰면 다시 잠긴 채로.", 704), locked=True)


def l_confirm():
    dlg = (f'<div style="position: absolute; inset: 0; z-index: 5; background: rgba(0,0,0,.36); display: flex; align-items: center; justify-content: center">'
           f'<div style="width: 312px; background: var(--surf); border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 14px">'
           f'<b style="font-size: 20px">시안지를 삭제할까요?</b>'
           f'<div style="border: 1px solid var(--line); border-radius: 12px; overflow: hidden">{strip_row(C[1])}</div>'
           f'<span style="font-size: 14px; line-height: 1.5; color: var(--ink2)">삭제하면 되돌릴 수 없어요.</span>'
           f'<div style="display: flex; justify-content: flex-end; gap: 8px"><span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 600">취소</span>'
           f'<span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 700; color: {ERR}">삭제</span></div></div></div>')
    body = ctx_top() + color_head() + strips(C) + tail()
    return doc(body, dlg)


# ───────── 4 · 색 고르기 공용 부품 ─────────
def p_bars():
    body = ctx_top() + color_head() + strips(C, states={0: {"chip_focus": True}})
    return doc(body, picker_sheet(picker_inner("#2E4A7A", "#1F2A44")))


def p_board():
    body = ctx_top() + color_head() + strips(C, states={0: {"chip_focus": True}})
    return doc(body, picker_sheet(picker_inner("#2E4A7A", "#1F2A44", mode="board")))


def p_hex():
    msg = f'<span style="font-size: 12px; line-height: 1.5; color: {ERR}">0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</span>'
    inner = (f'<div style="display: flex; align-items: center; min-height: 40px"><b style="flex: 1; font-size: 18px">색 고르기</b></div>'
             + preview_row("#2E4A7A", "#1F2A44", hex_field("#2E4A7G", focused=True, err=True)) + msg)
    sheet = (f'<div style="flex: none; background: var(--surf); border-radius: 24px 24px 0 0; padding: 8px 18px 14px; display: flex; flex-direction: column; gap: 10px; box-shadow: 0 -1px 0 var(--line2)">'
             f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>{inner}</div>')
    body = color_head() + strips(C, states={0: {"chip_focus": True}})
    scr = (doc_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; background: var(--scrim)">{body}</div>'
           + sheet + keyboard())
    return screen(scr + note("헥스 칸을 누르면 시트가 키보드 위로 줄어든다(지금 · 처음 · 헥스만). # 은 저절로, 소문자도 받음, 붙여 넣은 「rgb(…)」 · 세 자리(#abc)도 풀어 받는다.", 700))


def p_home():
    """홈 「빛 색」에서 같은 부품 — 칩 출처 · 되돌리기 문구 · 밝기 하한만 다름."""
    stage = (f'<div style="flex: 1; min-height: 0; background: #0d0d0f; display: flex; flex-direction: column; align-items: center; justify-content: flex-start; padding-top: 70px; gap: 10px">'
             f'<span style="width: 120px; height: 170px; border-radius: 60px 60px 60px 60px / 80px 80px 80px 80px; box-shadow: inset 0 0 0 1.5px rgba(255,255,255,.35)"></span>'
             f'<b style="font: 600 20px/1.2 {SERIF}; color: #eee">유리등 항로</b></div>')
    photo_chips = ["#C9A46A", "#7B8FA6", "#3E5A7A", "#A36B4F"]
    dropper = sel_chip("", dashed=True, icon="dropper", label="사진에서 뽑기")
    inner = picker_inner("#C9A46A", "#C9A46A", revert="자동으로", first_label="표지 사진에서 뽑은 색", first=photo_chips,
                         extra_chip=dropper)
    lim = (f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">빛 색은 늘 먹 무대 위라 <b style="color: var(--ink)">밝기 아래 한도 40%</b> — 막대가 그 아래로 내려가지 않음(빗금).</span>')
    inner = inner.replace('<div style="display: flex; gap: 10px; align-items: center">', lim + '<div style="display: flex; gap: 10px; align-items: center">', 1)
    inner = inner.replace("linear-gradient(90deg, #000, ", "repeating-linear-gradient(135deg, rgba(128,128,128,.55) 0 3px, transparent 3px 7px) 0 0 / 40% 100% no-repeat, linear-gradient(90deg, #000, ", 1)
    return screen(stage + picker_sheet(inner).replace("position: absolute; inset: 0; z-index: 4; background: var(--scrim)", "position: absolute; inset: 0; z-index: 4; background: rgba(0,0,0,.2)")
                  + note("(규칙 예외 — 자유 선택은 테마 밖 색을 만든다) 탐정 시안 홈 「빛 색」 — 같은 부품, 칸 셋만 바꿈: 칩 줄 = 표지 사진에서 뽑은 색(Palette), 되돌리기 = 「자동으로」, 밝기 아래 한도. 점선 칩 = 사진에서 뽑기(스포이트, 열린 질문).", 12))


SLOTS = [
    ("칩 줄 (출처)", "시안지 = 「이 문서의 색」(같은 문서의 다른 시안지) + 「기본 견본」 열 개(먹 · 회 · 상아 · 팥 · 녹 · 호박 · 올리브 · 청록 · 남 · 보라 — 채도를 누른 값). 홈 빛 색 = 「표지 사진에서 뽑은 색」(Palette, Vibrant 먼저)."),
    ("되돌리기 (문구)", "시안지 = 「처음 색으로」(시트를 연 때의 색). 홈 = 「자동으로」(사진에서 다시 뽑기)."),
    ("밝기 한도", "시안지 = 없음(검정 · 흰색도 고를 수 있어야 함). 홈 = 아래 한도 40%(먹 무대에서 안 보이는 빛을 막음)."),
    ("자유 선택", "막대 셋(색상 · 채도 · 밝기, 추천) — 막대마다 값이 글자로 보이고 읽기 도구에서 「조절 막대」로 올리고 내릴 수 있음. 판 + 색상 막대는 비교안(디자인 도구에 익숙한 사람에게 빠르지만 판은 손가락이 칩을 가리고 읽기 도구로 다루기 어려움)."),
    ("헥스", "늘 보이는 칸 하나. 누르면 키보드 위로 줄어든 시트. 잘못된 값은 빨간 테 + 안내, 앞 색 유지(사용자를 탓하지 않는 문구)."),
    ("고른 칩 표시", "색이 아니라 모양으로 — 칩 둘레 먹 고리(종이 틈 2 + 고리 2) + 가운데 체크(칩 밝기에 따라 흰 · 먹). 칩은 보이기 36, 누르는 자리 48."),
    ("크기 · 자리", "커버 = 아래 시트(블록 넣기 판처럼 키보드 자리), 펼친 화면 = 오른쪽 옆 시트(문서가 가려지지 않음). 실시간 미리보기 — 막대를 움직이면 시안지 칩이 바로 바뀌고, 「취소」면 처음 색."),
    ("넣지 않음", "투명도(알파), 색 조화 추천, 색 이름 자동 짓기, 팔레트 내보내기 · 가져오기. 스포이트(사진에서 뽑기)는 열린 질문."),
]


def table(rows, w=170):
    r = "".join(f'<tr><td style="padding: 10px 12px; border-top: 1px solid var(--line); font-weight: 700; white-space: nowrap; vertical-align: top; width: {w}px">{k}</td>'
                f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6">{v}</td></tr>' for k, v in rows)
    return f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1600px">{r}</table>'


# ───────── 5 · 펼친 화면 ─────────
def w_wide():
    left_body = ctx_top() + color_head() + strips(C, states={1: {"chip_focus": True}}) + tail()
    left = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{doc_top()}'
            f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 28px 16px; display: flex; flex-direction: column; gap: 14px; max-width: 560px">{left_body}</div></div>')
    right = (f'<div style="width: 360px; flex: none; border-left: 1px solid var(--line); background: var(--surf); padding: 14px 18px; display: flex; flex-direction: column; gap: 12px; box-sizing: border-box">'
             f'{picker_inner("#D99A3D", "#D99A3D")}</div>')
    return screen(left + right, w=920, h=640, direction="row")


# ───────── 6 · 퍼스널 컬러 쓰임 (제안 · 기본 꺼짐) ─────────
def pvar(c):
    return "pr" + c.lstrip("#").lower()


PCOLS = ["#1F2A44", "#D99A3D", "#EFE8D8"]

LINES = [("하늬", "하", "#1F2A44", "선장님, 방금… 누가 제 이름을 불렀어요.", False),
         ("무진", "무", "#D99A3D", "안개해에선 대답하지 마라. 저건 사람이 아니라 잔향이야.", False),
         ("여울", "여", "#EFE8D8", "하늬야, 거기 있니? 춥지 않니?", False),
         ("하늬", "하", "#1F2A44", "…엄마 목소리예요.", False),
         ("무진", "무", "#D99A3D", "그러니까 더더욱 대답하지 마. 등이 꺼지면 우리도 길을 잃는다.", True)]


def prof(initial, mode, col, now=False):
    rc = "1px solid var(--line2)" if mode == "now" else f"2px solid var(--{pvar(col)})"
    outer = "box-shadow: 0 0 0 2px var(--bg), 0 0 0 4px var(--aVio);" if now else ""
    return (f'<span style="width: 36px; height: 36px; flex: none; border-radius: 999px; border: {rc}; box-sizing: border-box; background: var(--surf); {outer} '
            f'display: inline-flex; align-items: center; justify-content: center; font: 600 15px/1 {SERIF}">{initial}</span>')


def ms_lines(mode):
    out = ""
    for n, i, col, t, now in LINES:
        out += (f'<div style="display: flex; gap: 10px; align-items: flex-start">{prof(i, mode, col, now)}'
                f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><b style="font-size: 13px">{n}</b><span style="font-size: 15px; line-height: 1.6">{t}</span></span></div>')
    return out


def u_now():
    top = topbar("3장 · 첫 번째 등", back=" ", sub="원고", serif=True)
    body = f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px; display: flex; flex-direction: column; gap: 18px">{ms_lines("now")}</div>'
    return screen(top + body + note("지금(앱 0.3.0.0): 프로필 원 = 1dp 머리카락 테, 지금 화자 = 보라 2dp 고리(보라 = 지금 · 나의 동작). 인물마다 정하는 색은 프로필 아이콘 바탕 8톤(Portrait.color)뿐 — 따로 쓰는 인물 강조색은 없음.", 640))


def u_ring():
    top = topbar("3장 · 첫 번째 등", back=" ", sub="원고", serif=True)
    body = f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px; display: flex; flex-direction: column; gap: 18px">{ms_lines("color")}</div>'
    return screen(top + body + note("(규칙 예외) 쓴다면: 프로필 테만 대표색 2dp, 지금 화자는 그 바깥 보라 고리 그대로. 종이와 대비가 낮은 대표색(라이트는 여울의 상아, 다크는 하늬의 남색)은 회색 테로 물러남. 인물이 많으면 원고가 알록달록해질 수 있음.", 600))


def u_node():
    nodes = [("하늬", 130, 60, "#1F2A44"), ("무진", 22, 190, "#D99A3D"), ("여울", 236, 200, "#EFE8D8"), ("유리등", 128, 330, None)]
    cx = {n: (x + 50, y + 18) for n, x, y, _ in nodes}
    edges = [("하늬", "무진", "스승"), ("하늬", "여울", "어머니"), ("하늬", "유리등", "지킴")]
    lines = "".join(f'<line x1="{cx[a][0]}" y1="{cx[a][1]}" x2="{cx[b][0]}" y2="{cx[b][1]}" stroke="var(--line2)" stroke-width="1.5"/>' for a, b, _ in edges)
    labels = "".join(f'<span style="position: absolute; left: {(cx[a][0] + cx[b][0]) // 2 - 16}px; top: {(cx[a][1] + cx[b][1]) // 2 - 9}px; font-size: 11px; color: var(--aInd); background: var(--bg); padding: 0 3px">{t}</span>' for a, b, t in edges)
    boxes = ""
    for n, x, y, col in nodes:
        dot = (f'<span style="width: 10px; height: 10px; border-radius: 999px; background: {col}; box-shadow: inset 0 0 0 1px {ring(col)}; flex: none"></span>' if col else "")
        boxes += (f'<span style="position: absolute; left: {x}px; top: {y}px; min-width: 100px; height: 36px; box-sizing: border-box; padding: 0 12px; border-radius: 10px; '
                  f'display: inline-flex; align-items: center; justify-content: center; gap: 6px; font-size: 13px; font-weight: 600; background: var(--surf); border: 1px solid var(--line2)">{dot}{n}</span>')
    canvas = f'<div style="position: relative; flex: 1; min-height: 0"><svg width="378" height="600" style="position: absolute; inset: 0">{lines}</svg>{labels}{boxes}</div>'
    return screen(topbar("노드", menu=True) + canvas + note("(규칙 예외) 쓴다면: 인물 노드 이름 앞에 대표색 점 10dp(칩과 같은 테 규칙). 넓은 면은 그대로 종이, 고른 노드는 늘 보라 테.", 640))


def u_where():
    m = menu([("edit", "이 블록 편집", None, None), ("swatch", "색 변경", None, None), ("star", "대표색으로 정하기", "var(--ink)", "var(--aGold)"),
              ("up", "위로", None, None), ("down", "아래로", None, None), ("trash", "삭제", ERR, ERR)], "right: 14px; top: 300px; width: 236px")
    tag = f'<span style="font-size: 10px; font-weight: 700; color: var(--aLil); background: var(--tLil); border-radius: 999px; padding: 2px 7px; margin-left: 6px; vertical-align: 1px">대표색</span>'
    first = lifted_strip(C[0]).replace(f'{C[0][0]}</b>', f'{C[0][0]}{tag}</b>', 1)
    body = ctx_top() + color_head() + f'<div style="display: flex; flex-direction: column">{first}<div style="height: 8px"></div>{strips(C[1:])}</div>' + tail()
    return doc(body, m + note("정하는 곳(쓴다면): 인물 문서 시안지 꾹 → 「대표색으로 정하기」(한 문서에 하나, 라일락 작은 표). 정하지 않으면 아무 데도 쓰지 않음. 프로젝트 설정 「인물 대표색 보이기」 기본 꺼짐.", 704))


MODEL = [
    ("블록 종류", "<code>PageBlock.type = \"swatch\"</code>(여덟째). 칸: <code>color</code> = <code>\"#1F2A44\"</code>(새 칸, 대문자 여섯 자리) · <code>title</code> = 색 이름(콜아웃 제목 칸을 같이 씀) · <code>text</code> = 한 줄 메모(링크 · 서식 가능). 블록 시트 4칸 타일 둘째 줄 끝(지금 일곱 칸 → 여덟 칸, 두 줄이 꽉 참)."),
    ("옛 앱에서 열면", "모르는 종류는 문단으로 보이므로 메모 글만 남고 칩 · 이름은 안 보인다. 다시 저장하면 사라질 수 있어 저장 형식 번호를 올릴지 — 메인 세션이 정함."),
    ("나(목록)를 고르면", "<code>swatches: [{color, title, text}]</code> 목록 칸이 새로 필요하고, 행 순서 · 행 삭제 동작이 블록 안에 생긴다(손잡이 · 고르기 안 삭제)."),
    ("대표색(제안)", "쓴다면 인물 문서에 <code>accent: \"&lt;시안지 블록 id&gt;\"</code> 하나. 값이 아니라 블록을 가리켜 색을 고치면 따라감. 지금 <code>Portrait.color</code>(아이콘 바탕 8톤)와는 따로 — 바탕은 절제된 8톤 그대로, 대표색은 테 · 점에만."),
    ("조사 노트 메모", "메모에도 시안지를 넣을지(노드 타일은 메모에서 빠짐). 넣으면 프로젝트로 보낼 때 그대로 복사."),
]

OPEN = [
    ("1", "블록 모양 — 가(시안지 하나 = 색 하나, 이어지면 붙음)로 갈지, 나(목록 블록)로 갈지. 추천 가."),
    ("2", "헥스 — ㄱ 작게 보임(추천) / ㄴ 숨김."),
    ("3", "메모 칸 「다음」 → 아래 새 시안지(목록 이어 쓰기)를 넣을지 — 새 동작."),
    ("4", "자유 선택 — 막대 셋(추천) / 판 + 색상 막대."),
    ("5", "사진에서 색 뽑기(스포이트) — 시안지 · 빛 색 모두에 넣을지. 넣으면 프로필 · 위키 이미지에서 고르는 화면이 하나 더 생김."),
    ("6", "퍼스널 컬러를 원고 프로필 테 · 노드 점에 쓸지(규칙 예외, 기본 꺼짐) — 쓰면 정하는 곳 · 프로젝트 설정 스위치까지 함께."),
    ("7", "블록 이름 — 「색상 시안지」 그대로 / 「색 견본」 / 「색 라벨」. 탐정 용어 셋에서 바꿀지(예: 「감식 색표」)."),
    ("8", "조사 노트 메모에도 넣을지 · 저장 형식 번호를 올릴지."),
]


PARTS = [
    ("1", "블록 모양 — 두 안",
     "라벨지: 긴 종이 띠 왼쪽에 정사각 색 칩(40dp, 누르는 자리 48dp), 오른쪽에 색 이름(굵게)과 한 줄 메모. 색은 칩 안에만 있고 띠는 종이 · 머리카락 선 그대로(브리프 0절 2 · 5). "
     "<b>가</b> = 시안지 하나가 블록 하나 · 색 하나. 시안지가 이어지면 한 장처럼 붙고 사이는 절취선(점선) — 페인트 견본 띠처럼. <b>나</b> = 목록 블록 하나에 색 여럿 + 블록 제목. "
     "보기 모습은 거의 같다. 갈리는 곳은 <b>색 하나를 옮기거나 지울 때</b>: 가는 지금 블록 규칙(꾹 = 메뉴 · 끌기) 그대로 색 하나 단위, 나는 꾹이 블록 통째라 색 하나를 다루는 새 동작(행 손잡이 · 고르기 안 삭제)이 생긴다. "
     "<b>추천 가</b> — 새 동작이 없고, 저장도 블록 하나 = 색 하나로 단순하고, 이어 붙이기로 목록처럼 보인다.",
     "① 가 / 나 중 하나(추천 가), ② 이어진 시안지 사이 절취선, ③ 헥스 ㄱ 작게 보임(추천) / ㄴ 숨김, ④ 칩 경계 규칙(대비 1.5 : 1 미만이면 짙은 테).",
     [("① 가 · 하나씩, 이어지면 붙음", a_one), ("② 나 · 목록 블록", b_list), ("③ 가에서 색 하나 꾹", a_move), ("④ 나에서 꾹 = 블록 통째", b_move)],
     f'<b style="font-size: 15px">헥스 — 보임 / 숨김</b>{hex_compare()}<b style="font-size: 15px">칩 경계 — 밝은 칩 · 어두운 칩 (라이트 · 다크 함께, 위 띠 전환과 상관없이)</b>{edge_block()}'),
    ("2", "넣기 · 고치기 — 블록 시트 여덟째 칸",
     "글쇠판 위 막대 「블록」 → 4칸 타일의 둘째 줄 끝(일곱 칸이던 판이 두 줄로 꽉 참). 누르면 빈 시안지가 커서 아래에 들어가고 <b>색 고르기가 바로</b> 열린다(색 없는 시안지는 뜻이 없어서). "
     "완료하면 이름 칸에 커서 → 메모. 그 뒤로는 <b>칩을 누르면 색 고르기, 글을 누르면 제자리 편집</b>(자물쇠가 열린 문서). 세 색을 넣는 데: 블록 → 시안지 → 색 → 이름 → 메모 → 「다음」 반복.",
     "① 자리(둘째 줄 끝), ② 넣자마자 색 고르기, ③ 메모 칸 「다음」으로 아래에 새 시안지(새 동작 — 넣을지).",
     [("① 블록 넣기 판 · 여덟째 칸", f_add), ("② 넣자마자 색 고르기", f_pick_first), ("③ 이름 — 그 자리에서", f_name), ("④ 메모에서 「다음」 → 새 시안지", f_next)]),
    ("3", "잠금(보기) · 꾹 메뉴 · 삭제",
     "꾹 메뉴는 다른 블록과 같은 줄에 「색 변경」 하나를 더한다: 색 변경 · 위로 · 아래로 · 아래에 블록 넣기 · 삭제. 잠긴 문서는 맨 위 「이 블록 편집」. "
     "잠긴 문서에서 칩을 누르면 색 고르기가 열리지 않고 <b>크게 보기 + 헥스 복사</b>만. 삭제는 늘 확인 창. 문구는 앱 0.3.0.0 조작어(삭제 · 변경 · 편집)를 따름.",
     "① 메뉴 다섯 줄(잠기면 여섯), ② 보기에서 칩 = 크게 보기 + 헥스 복사, ③ 삭제 확인 창.",
     [("① 열린 문서에서 꾹", l_menu), ("② 잠긴 문서에서 칩 누름", l_tap), ("③ 잠긴 문서에서 꾹", l_locked), ("④ 삭제 확인", l_confirm)]),
    ("4", "색 고르기 — 공용 부품(시안지 · 홈 「빛 색」)",
     "탐정 시안 홈의 「빛 색」 고르기(대표색 칩 + 자유 선택 + 되돌리기, research/home-glass-card.md)와 같은 부품. 위에서부터: 제목 + 되돌리기 → 지금 · 처음 칩 + 헥스 칸 → 칩 줄(출처는 쓰는 곳이 정함) + 기본 견본 열 → 자유 선택 → 취소 · 완료(먹). "
     "고른 칩은 색이 아니라 <b>먹 고리 + 체크</b>로 표시. 막대를 움직이는 동안 문서의 칩이 바로 바뀌고, 취소하면 처음 색.",
     "① 자유 선택 = 막대 셋(추천) / 판 + 색상 막대, ② 기본 견본 열 개(채도를 누른 값), ③ 헥스 칸을 늘 보이기, ④ 홈 빛 색과 칸 셋(칩 출처 · 되돌리기 문구 · 밝기 한도)만 다르게.",
     [("① 막대 셋 (추천)", p_bars), ("② 비교안 · 판 + 색상 막대", p_board), ("③ 헥스 입력 · 잘못된 값", p_hex), ("④ 홈 「빛 색」에서 같은 부품 (규칙 예외)", p_home)],
     table(SLOTS)),
    ("5", "펼친 화면 — 색 고르기는 오른쪽 옆 시트",
     "넓은 화면에서는 아래 시트 대신 오른쪽 옆 시트(문서가 가려지지 않아 칩이 바뀌는 것을 보며 고름). 시안지 띠는 본문 폭(560 안팎)을 넘지 않는다. 사이드 패널은 이 그림에서 생략.",
     "① 옆 시트로 열기, ② 본문 폭 제한.",
     [("① 펼친 화면 · 칩을 누름", w_wide)]),
    ("6", "퍼스널 컬러 쓰임 — 제안만, 기본 꺼짐 (규칙 예외)",
     "앱에 따로 있는 인물 강조색은 <b>없다</b>. 인물마다 정하는 색은 프로필 아이콘 바탕 8톤(<code>Portrait.color</code>: 먹 · 보라 · 자두 · 장미 · 호박 · 올리브 · 청록 · 청회)뿐이고, 원고 프로필 원은 1dp 머리카락 테 + 지금 화자 보라 2dp 고리. "
     "인물 문서의 시안지 하나를 그 인물의 <b>대표색</b>으로 정하면 원고 프로필 테 · 노드 점에 쓸 수 있다. 다만 자유 색이 화면 장식에 들어가 「강조는 역할을 정한 색만」(브리프 0절 7)을 넘고, 보라(지금 화자)와 겹칠 수 있어 <b>규칙 예외</b>. 기능도 늘어나므로 열린 질문으로만 둔다. "
     "쓴다면: 아이콘 바탕 8톤은 그대로(절제), 대표색은 테 · 점에만, 종이와 대비가 낮으면 회색으로 물러남.",
     "① 쓸지(기본 꺼짐), ② 쓴다면 자리 — 원고 프로필 테 · 노드 점만, ③ 정하는 곳 — 시안지 꾹 「대표색으로 정하기」 + 프로젝트 설정 스위치.",
     [("① 지금 원고(앱 0.3.0.0)", u_now), ("② 쓴다면 · 프로필 테", u_ring), ("③ 쓴다면 · 노드 점", u_node), ("④ 정하는 곳", u_where)]),
]


def build():
    W = 1762
    H = int(sys.argv[sys.argv.index("--h") + 1]) if "--h" in sys.argv else 8446
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 보라 테 = 지금 고치는 시안지 · 누른 칩. 확인해 주실 것은 보라 띠에. 칩 안의 색은 사용자가 고른 값이라 테마와 상관없이 그대로.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">사용자 2026-12-09: 「인물/국가 등 위키문서에서 특별 블록으로 '색상 시안지' 블록이 있으면 좋을 것 같은데, 라벨지처럼해서 … 좌측에 작은 정사각형 블록으로 색상이 표시되고, 그 우측에 정보(색상이름 등)을 적을 수 있는거야. 캐릭터별 아트를 바로 집어넣기 힘들 수 있으니까, 캐릭터 퍼스널 컬러라도 지정하고 싶거든.」
  참고안 research/wiki-color-swatch.md — 페인트 견본 띠(칩 + 이름 + 작은 번호), 디자인 시스템 견본 행(견본 · 이름 · 값 · 쓰임), Obsidian 팔레트 블록(한 줄 = 색 하나, 칩 누르면 헥스 복사), Craft CMS 색 칸(칩 + 헥스 + 미리 정한 견본), WCAG 1.4.11 · Android 48dp. 블록 동작은 시안 15 그대로. 예시 문서는 「하늬」.</p></div>
  {"".join(part(*p) for p in PARTS)}
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">7 · 저장 형식 (제안)</b>{table(MODEL, 150)}
  </section>
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">8 · 열린 질문</b>{table(OPEN, 40)}
  </section>
</div>
</div>"""
    RL = {"rk00": "rgba(0,0,0,.14)", "rk01": "rgba(0,0,0,.14)", "rk10": "#707070", "rk11": "#707070", "err": "#B3261E"} | {pvar(c): (c if not weak(c, SURF_L) else "#bbbbbb") for c in PCOLS}
    RD = {"rk00": "rgba(255,255,255,.16)", "rk01": "#8a8a8a", "rk10": "rgba(255,255,255,.16)", "rk11": "#8a8a8a", "err": "#F2B8B5"} | {pvar(c): (c if not weak(c, SURF_D) else "#606060") for c in PCOLS}
    logic = ("    const X = d ? " + json.dumps(DX | CD | RD) + " : " + json.dumps(LX | CL | RL) + ";\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';' };")
    html = page(TITLE, W, H, body, logic)
    write(OUT, NAME, html)
    return NAME, (W, H), html


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    name, wh, html = build()
    if "--preview" in sys.argv:
        from motion import to_static
        pv = Path(__file__).resolve().parent.parent / ".preview"
        write(pv, "pages/Swatch.html", to_static(html, {"dark": False}))
        write(pv, "pages/Swatch-dark.html", to_static(html, {"dark": True}))
    print(json.dumps({name: wh}, ensure_ascii=False))
