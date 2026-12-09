"""19 · 위키 「색상 시안지」 블록 — 본문 블록 여덟째, 색 고르기 공용 부품(사진에서 고르기 포함), 대표색 (사용자 결정 반영).

사용자 2026-12-09:
「인물/국가 등 위키문서에서 특별 블록으로 '색상 시안지' 블록이 있으면 좋을 것 같은데, 라벨지처럼해서, 긴 직사각형 블록의 좌측에
작은 정사각형 블록으로 색상이 표시되고, 그 우측에 정보(색상이름 등)을 적을 수 있는거야. 캐릭터별 아트를 바로 집어넣기 힘들 수
있으니까, 캐릭터 퍼스널 컬러라도 지정하고 싶거든.」
결정(설문, 2026-12-09): 가(색 하나 = 블록 하나) · 헥스는 칩을 누를 때만 · 이름 「색상 시안지」 · 스포이트 넣기 · 조사 노트 메모에도 ·
대표색 넣기(기본 꺼짐) · 「다음」 이어 쓰기 넣지 않음 · 자유 선택 = 막대 셋 / 판 + 색상 막대 캡슐 전환(처음 막대, 마지막 모드 기억).
참고안: research/wiki-color-swatch.md · 블록 동작: 시안 15(꾹 = 메뉴 · 끌기, 자물쇠) · 색 고르기 부품: research/home-glass-card.md 「빛 색 고르기」
문구: 앱 0.3.0.0 조작어(삭제 · 변경 · 편집 · 키보드, 해요체)
실행: design/features 에서 `python3 gen/swatch.py project` (--preview 를 붙이면 .preview/pages/Swatch*.html 정적 스냅샷)
"""
import colorsys
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, screen, topbar, toast  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX  # noqa: E402
from home import CL, CD, PLAN_NA  # noqa: E402
from confirm import menu, photo, VB_WIDE  # noqa: E402
from wikiblocks import (note, caret, lk, keyboard, h_block, p_block, frame, ERR,  # noqa: E402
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
IC.setdefault("send2", '<path d="M4 12l16-8-6 16-2.5-6.5z"/>')
IC.setdefault("starx", '<path d="M12 3.2l2.7 5.6 6.1.8-4.5 4.2 1.2 6.1L12 16.9l-5.5 3 1.2-6.1-4.5-4.2 6.1-.8zM3 3l18 18"/>')

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/Swatch.dc.html"
TITLE = "19 · 위키 「색상 시안지」 블록 · 색 하나 = 블록 하나, 헥스는 칩을 누를 때만, 사진에서 고르기, 대표색 (사용자 결정 반영 · 컨펌 대기)"
MONO = "ui-monospace, 'Roboto Mono', 'SFMono-Regular', monospace"
DECIDED = "2026-12-09"

# 예시 인물 「하늬」의 색 (이름, 메모, 헥스)
C = [("먹빛 남색", "주 색 · 항해복과 머리카락", "#1F2A44"),
     ("등불 호박", "보조 색 · 유리등 불빛", "#D99A3D"),
     ("안개 회청", "눈 색 · 안개해를 닮음", "#9FB4BE")]
# 칩 경계 시험용
EDGE = [("소금 흰색", "종이와 거의 같은 흰색", "#FAFAF7"), ("돛천 상아", "옅은 상아", "#EFE8D8"),
        ("심지 먹", "거의 검정", "#141414"), ("밤바다", "짙은 남색", "#1A2230"), ("등불 호박", "중간 밝기", "#D99A3D")]
SURF_L, SURF_D = "#fcfcfc", "#191919"
LAMP = "#F1E3B8"  # 사진에서 집는 예: 등대 불빛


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
    return colorsys.rgb_to_hsv(*rgb(h))


def hexof(hh, s, v):
    r, g, b = colorsys.hsv_to_rgb(hh, s, v)
    return "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))


# ───────── 블록 조각 ─────────
def chip(h, size=40, r=8, label=None):
    al = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return (f'<span{al} style="width: {size}px; height: {size}px; flex: none; border-radius: {r}px; background: {h}; '
            f'box-shadow: inset 0 0 0 1px {ring(h)}; display: inline-block"></span>')


def hexlabel(h, size=11):
    return f'<span style="flex: none; font: 500 {size}px/1 {MONO}; letter-spacing: .02em; color: var(--aSil)">{h}</span>'


def mark_tag():
    return (f'<span style="font-size: 10px; font-weight: 700; color: var(--aLil); background: var(--tLil); border-radius: 999px; padding: 2px 7px; '
            f'margin-left: 6px; vertical-align: 1px; white-space: nowrap">대표색</span>')


def strip_row(c, hexmode="hide", name_caret=False, memo_caret=False, memo_ph=False, focus=False, chip_focus=False, handle=False, top_line="",
              name_ph=False, marked=False):
    name, memo, h = c
    nm = (f'<span style="color: var(--ink2); font-weight: 500">색 이름</span>' if name_ph else name) + (caret() if name_caret else "") + (mark_tag() if marked else "")
    mm = (f'<span style="color: var(--ink2)">메모 (선택)</span>' if memo_ph else memo) + (caret() if memo_caret else "")
    hx = hexlabel(h) if hexmode == "show" else ""
    fx = "box-shadow: inset 0 0 0 1.5px var(--aVio); border-radius: 12px;" if focus else ""
    cf = "outline: 2px solid var(--aVio); outline-offset: 2px; border-radius: 10px;" if chip_focus else ""
    hd = f'<span style="flex: none; color: var(--ink2); display: inline-flex; margin-right: -4px">{ic("drag", 18)}</span>' if handle else ""
    return (f'<div style="display: flex; align-items: center; gap: 12px; min-height: 64px; padding: 8px 12px 8px 8px; box-sizing: border-box; {top_line} {fx}">'
            f'<span style="width: 48px; height: 48px; flex: none; display: inline-flex; align-items: center; justify-content: center; {cf}">{chip(h, 40, 8, label=f"{name} 색, 눌러서 자세히")}</span>'
            f'<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">'
            f'<span style="display: flex; align-items: baseline; gap: 8px"><b style="flex: 1; min-width: 0; font-size: 15px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{nm}</b>{hx}</span>'
            f'<span style="font-size: 13px; line-height: 1.45; color: var(--ink2)">{mm}</span></span>{hd}</div>')


def strips(colors, hexmode="hide", states=None, title=None, handles=False):
    """이어진 시안지(가) 한 장. 행 사이는 절취선(점선). title은 접어 둔 나(목록 블록)에서만."""
    states = states or {}
    rows = ""
    for i, c in enumerate(colors):
        line = "border-top: 1px dashed var(--line2);" if (i > 0 or title) else ""
        rows += strip_row(c, hexmode, handle=handles, top_line=line, **states.get(i, {}))
    if title:
        rows = f'<div style="padding: 8px 12px 6px; font-size: 12px; font-weight: 700; color: var(--ink2)">{title}</div>' + rows
    return f'<div style="flex: none; border: 1px solid var(--line); border-radius: 12px; background: var(--surf); overflow: hidden">{rows}</div>'


def lifted_strip(c, marked=False):
    return (f'<div style="position: relative; z-index: 3; margin: 0 -4px; border-radius: 12px; background: var(--surf); '
            f'box-shadow: 0 10px 24px rgba(0,0,0,.22), 0 0 0 1px var(--line); transform: scale(1.02)">{strip_row(c, marked=marked)}</div>')


def lifted_group(i, marked0=False):
    """C 중 i번째를 들어 올린 모습(앞뒤는 그대로)."""
    before = strips(C[:i], states={0: {"marked": marked0}}) if i > 0 else ""
    after = strips(C[i + 1:]) if i < len(C) - 1 else ""
    gap = '<div style="height: 8px"></div>'
    return f'<div style="display: flex; flex-direction: column">{before}{gap if before else ""}{lifted_strip(C[i], marked0 and i == 0)}{gap if after else ""}{after}</div>'


def ctx_top():
    return h_block(1, "개요") + p_block(f'등대선 「여름별」의 견습 항해사. {lk("안개해")}에서 목소리를 처음 들은 사람.')


def color_head():
    return h_block(2, "색")


def doc(body, extra="", locked=False, align="flex-start"):
    return screen(doc_top(locked) + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; justify-content: {align}">{body}</div>' + extra)


def tail():
    return h_block(3, "이야기") + p_block(f'{lk("북항")}에서 자라 열넷에 {lk("등불조합")}에 들어갔다.')


def dialog(title, body_html, text, danger="삭제"):
    return (f'<div style="position: absolute; inset: 0; z-index: 5; background: rgba(0,0,0,.36); display: flex; align-items: center; justify-content: center">'
            f'<div style="width: 320px; background: var(--surf); border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 14px">'
            f'<b style="font-size: 20px">{title}</b>{body_html}'
            f'<span style="font-size: 14px; line-height: 1.55; color: var(--ink2)">{text}</span>'
            f'<div style="display: flex; justify-content: flex-end; gap: 8px"><span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 600">취소</span>'
            f'<span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 700; color: {ERR}">{danger}</span></div></div></div>')


# ───────── 1 · 블록 모양 ─────────
def a_one():
    body = ctx_top() + color_head() + strips(C) + tail()
    return doc(body, note("시안지 하나 = 블록 하나 = 색 하나. 이어지면 한 장처럼 붙고 사이는 절취선. 띠에는 이름 · 메모만 — 헥스는 칩을 누를 때만.", 704))


def a_move():
    m = menu([("swatch", "색 변경", None, None), ("up", "위로", None, None), ("down", "아래로", None, None),
              ("plus", "아래에 블록 넣기", None, None), ("trash", "삭제", ERR, ERR)], "right: 18px; top: 362px; width: 210px")
    body = ctx_top() + color_head() + lifted_group(1) + tail()
    return doc(body, m + note("색 하나를 꾹 — 그 시안지만 들리고 메뉴. 위로 · 아래로 · 끌기 · 삭제가 모두 색 하나 단위(지금 블록 규칙 그대로). 국가 · 장소 등 인물이 아닌 문서의 메뉴.", 704))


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
            f'<b style="font-size: 13px; color: {ink}">{"다크" if dark else "라이트"} · 종이 {surf} (시험용으로 헥스를 적어 둠)</b>'
            f'<div style="border: 1px solid {line}; border-radius: 12px; background: {surf}; overflow: hidden">{rows}</div></div>')


def edge_block():
    rule = (f'<div style="flex: 1; min-width: 0; font-size: 13px; line-height: 1.65; color: var(--ink2)">'
            f'<b style="color: var(--ink)">칩 경계 규칙</b><br>· 칩 안쪽에 1px 테를 늘 둔다 — 라이트 먹 14% · 다크 흰 16%(옅은 테).<br>'
            f'· 칩과 종이의 대비가 <b style="color: var(--ink)">1.5 : 1 미만</b>이면 테를 짙게 — 라이트 #707070(종이와 {contrast("#707070", SURF_L):.1f} : 1) · 다크 #8A8A8A({contrast("#8a8a8a", SURF_D):.1f} : 1). '
            f'1.5 : 1은 이 시안이 정한 기준이고 1.4.11 통과 기준(3 : 1)이 아니다 — 짙은 테가 3 : 1을 넘어 칩 자리를 보이게 한다. 라이트에서는 흰 · 상아 칩이, 다크에서는 먹 · 밤바다 칩이 여기에 걸린다.<br>'
            f'· 칩 색 자체는 「표현이 곧 정보」라 대비 규칙의 예외로 보고(WCAG 1.4.11 이해 문서의 국기 · 열 지도 예), 칩이 <b style="color: var(--ink)">어디 있는지</b>만 테로 보이게 한다.<br>'
            f'· 테는 둥근 네모(8dp) 안쪽에 그려 칩 크기가 바뀌지 않는다. 그림자 · 광택 없음. 대표색 테 · 점(8부)도 같은 기준으로 물러난다.<br>'
            f'· 칩은 보이기 40dp, 누르는 자리 48dp. 읽기 도구는 「먹빛 남색, 주 색 · 항해복과 머리카락」을 읽고, 헥스는 칩을 눌렀을 때 읽는다.</div>')
    return f'<div style="display: flex; gap: 32px; align-items: flex-start">{edge_panel(False)}{edge_panel(True)}{rule}</div>'


# ───────── 2 · 넣기 · 고치기 ─────────
def block_sheet(memo=False):
    def tile(icon, t, sub, new=False):
        badge = (f'<span style="position: absolute; right: 6px; top: 6px; font-size: 10px; font-weight: 700; color: var(--aLil); background: var(--tLil); border-radius: 999px; padding: 2px 6px">새</span>' if new else "")
        bd = "1.5px solid var(--aVio)" if new else "1px solid var(--line)"
        return (f'<div style="position: relative; display: flex; flex-direction: column; gap: 4px; min-height: 84px; box-sizing: border-box; padding: 10px 8px; border: {bd}; border-radius: 14px; background: var(--surf)">'
                f'<span style="color: var(--ink); display: inline-flex">{ic(icon, 22)}</span><b style="font-size: 13px; white-space: nowrap">{t}</b><span style="font-size: 11px; line-height: 1.35; color: var(--ink2)">{sub}</span>{badge}</div>')
    tiles = (tile("para", "문단", "본문 글") + tile("h1", "섹션 제목", "1. 2.") + tile("h2", "소제목", "2.1") + tile("quote", "인용", "출처 한 줄")
             + tile("callout", "콜아웃", "메모 · 주의 · 미정") + tile("image", "이미지", "자르고 캡션")
             + ("" if memo else tile("nodes", "노드", "읽기 전용 창"))
             + tile("swatch", "색상 시안지", "색 · 이름", True))
    return (f'<div style="flex: none; height: 302px; box-sizing: border-box; background: var(--bg); border-top: 1px solid var(--line2); padding: 6px 12px 12px; display: flex; flex-direction: column; gap: 8px">'
            f'<div style="display: flex; align-items: center; padding-left: 4px; min-height: 44px"><b style="flex: 1; font-size: 14px">블록 넣기 · 커서 아래에</b><span style="color: var(--ink2); width: 44px; display: inline-flex; justify-content: center">{ic("x", 20)}</span></div>'
            f'<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px">{tiles}</div></div>')


def f_add():
    body = ctx_top() + color_head() + p_block(f'바다 위에서 눈에 띄는 색을 고른다.{caret()}', focus=True)
    scr = (doc_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; justify-content: flex-end">{body}</div>'
           + toolbar("블록") + block_sheet())
    return screen(scr)


def f_pick_first():
    new = ("", "", "#1F2A44")
    body = ctx_top() + color_head() + strips([new], states={0: {"name_ph": True, "memo_ph": True, "chip_focus": True}})
    return doc(body, picker_sheet(picker_inner("#1F2A44", "#202020", first=[], first_label="이 문서의 색 · 아직 없음"))
               + note("새 시안지의 처음 색 = 먹(기본 견본 첫 칸). 막대를 움직이는 동안 위 칩이 바로 바뀐다.", 66))


def f_name():
    states = {0: {"name_caret": True, "focus": True, "memo_ph": True}}
    body = ctx_top() + color_head() + strips([("먹빛 남", "", "#1F2A44")], states=states)
    return edit_screen(body, extra_top=note("완료하면 이름 칸에 커서, 이어서 메모. 그 뒤로는 글을 누르면 그 자리에서 바로 고친다(자물쇠가 열린 문서). 칩을 누르면 색 고르기 — 헥스는 그 안에.", 66))


def f_next():
    """접어 둔 것: 「다음」으로 이어 쓰기(쓰지 않음)."""
    states = {2: {"name_caret": True, "focus": True, "memo_ph": True, "name_ph": True}}
    cs = C[:2] + [("", "", "#D99A3D")]
    body = ctx_top() + color_head() + strips(cs, states=states)
    return edit_screen(body, extra_top=note("쓰지 않음: 메모 칸에서 키보드 「다음」 → 아래에 새 시안지(칩은 앞 색 그대로). 세 번째 색부터도 블록 넣기 판에서 넣는다.", 66))


# ───────── 3 · 잠금 · 꾹 메뉴 ─────────
PERSON_MENU = [("swatch", "색 변경", None, None), ("star", "대표색으로 정하기", "var(--ink)", "var(--aLil)"), ("up", "위로", None, None),
               ("down", "아래로", None, None), ("plus", "아래에 블록 넣기", None, None), ("trash", "삭제", ERR, ERR)]


def l_menu():
    m = menu(PERSON_MENU, "right: 18px; top: 362px; width: 230px")
    body = ctx_top() + color_head() + lifted_group(1) + tail()
    return doc(body, m + note("인물 문서에서 꾹 — 메뉴에 「대표색으로 정하기」가 더해진다(인물 문서만). 「색 변경」 = 칩을 누른 것과 같음. 누른 채 움직이면 끌기.", 716))


def l_tap():
    pop = (f'<div style="position: absolute; left: 18px; top: 342px; z-index: 5; width: 250px; background: var(--surf); border-radius: 16px; padding: 14px; '
           f'box-shadow: 0 6px 20px rgba(0,0,0,.18), 0 0 0 1px var(--line); display: flex; flex-direction: column; gap: 10px">'
           f'<div style="display: flex; gap: 12px; align-items: center">{chip(C[1][2], 64, 12)}'
           f'<span style="display: flex; flex-direction: column; gap: 4px"><b style="font-size: 15px">{C[1][0]}</b><span style="font: 500 13px/1 {MONO}; color: var(--ink)">{C[1][2]}</span>'
           f'</span></div>'
           f'<span style="min-height: 44px; border-radius: 999px; box-shadow: 0 0 0 1px var(--line2); display: inline-flex; align-items: center; justify-content: center; gap: 6px; font-size: 14px; font-weight: 600">{ic("copy", 16)}헥스 복사</span></div>')
    body = ctx_top() + color_head() + strips(C, states={1: {"chip_focus": True}}) + tail()
    return doc(body, pop + note("잠긴 문서(보기)에서 칩을 누르면 크게 보기 + 헥스 + 「헥스 복사」 — 헥스가 보이는 곳은 여기와 색 고르기 안뿐. 글을 누르면 아무 일 없음(메모 안 링크만 열림).", 704), locked=True)


def l_locked():
    m = menu([("edit", "이 블록 편집", "var(--aVio)", "var(--aVio)")] + PERSON_MENU, "right: 14px; top: 362px; width: 230px")
    body = ctx_top() + color_head() + lifted_group(1) + tail()
    return doc(body, m + note("잠긴 문서에서 꾹 — 맨 위 「이 블록 편집」(이름 · 메모를 그 자리에서), 「색 변경」은 색 고르기를 바로. 다 쓰면 다시 잠긴 채로.", 730), locked=True)


def l_confirm():
    box = f'<div style="border: 1px solid var(--line); border-radius: 12px; overflow: hidden">{strip_row(C[1])}</div>'
    body = ctx_top() + color_head() + strips(C) + tail()
    return doc(body, dialog("시안지를 삭제할까요?", box, "삭제하면 되돌릴 수 없어요."))


# ───────── 4 · 색 고르기 공용 부품 ─────────
HUE_G = "linear-gradient(90deg, #f00, #ff0 17%, #0f0 33%, #0ff 50%, #00f 67%, #f0f 83%, #f00)"


def bar(label, value, grad, pos, thumb):
    return (f'<div style="display: flex; flex-direction: column; gap: 6px">'
            f'<div style="display: flex; font-size: 12px; font-weight: 600; color: var(--ink2)"><span style="flex: 1">{label}</span><span style="font-family: {MONO}; color: var(--ink)">{value}</span></div>'
            f'<div role="slider" aria-label="{label}" aria-valuetext="{value}" style="position: relative; height: 28px; border-radius: 999px; background: {grad}; box-shadow: inset 0 0 0 1px rgba(0,0,0,.12)">'
            f'<span style="position: absolute; top: 50%; left: calc({pos * 100:.1f}% - {pos * 28:.1f}px); width: 28px; height: 28px; margin-top: -14px; border-radius: 999px; background: {thumb}; '
            f'box-shadow: 0 0 0 3px #fff, 0 0 0 4px rgba(0,0,0,.35), 0 2px 6px rgba(0,0,0,.25); box-sizing: border-box"></span></div></div>')


def bars(h):
    hh, s, v = hsv(h)
    sat_g = f"linear-gradient(90deg, {hexof(hh, 0, v)}, {hexof(hh, 1, v)})"
    val_g = f"linear-gradient(90deg, #000, {hexof(hh, s, 1)})"
    return (bar("색상", f"{round(hh * 360)}°", HUE_G, hh, hexof(hh, 1, 1))
            + bar("채도", f"{round(s * 100)}%", sat_g, s, h)
            + bar("밝기", f"{round(v * 100)}%", val_g, v, h))


def board_sv(h):
    hh, s, v = hsv(h)
    pure = hexof(hh, 1, 1)
    return (f'<div role="slider" aria-label="채도 · 밝기" style="position: relative; height: 150px; border-radius: 12px; background: linear-gradient(to top, #000, transparent), linear-gradient(to right, #fff, {pure}); box-shadow: inset 0 0 0 1px rgba(0,0,0,.12)">'
            f'<span style="position: absolute; left: calc({s * 100:.1f}% - 12px); top: calc({(1 - v) * 100:.1f}% - 12px); width: 24px; height: 24px; border-radius: 999px; background: {h}; box-shadow: 0 0 0 3px #fff, 0 0 0 4px rgba(0,0,0,.35)"></span></div>'
            + bar("색상", f"{round(hh * 360)}°", HUE_G, hh, pure))


def mode_seg(mode):
    def o(t, on):
        return (f'<span role="radio" aria-checked="{"true" if on else "false"}" style="min-width: 52px; min-height: 32px; padding: 0 10px; box-sizing: border-box; border-radius: 999px; display: inline-flex; align-items: center; justify-content: center; '
                f'font-size: 12px; font-weight: 600; {"background: var(--surf); color: var(--ink); box-shadow: 0 0 0 1px var(--line2);" if on else "color: var(--ink2);"}">{t}</span>')
    return (f'<div style="display: flex; align-items: center"><span style="flex: 1; font-size: 12px; font-weight: 600; color: var(--ink2)">직접 고르기</span>'
            f'<span role="radiogroup" aria-label="고르는 방식" style="display: inline-flex; gap: 2px; padding: 2px; border-radius: 999px; background: var(--sc)">{o("막대", mode == "bars")}{o("판", mode == "board")}</span></div>')


def sel_chip(h, on=False, size=36, label=""):
    chk = ""
    if on:
        cc = "#fff" if lum(h) < 0.4 else "#111"
        chk = f'<span style="color: {cc}; display: inline-flex">{ic("check", 18, 2.6)}</span>'
    inner = (f'<span style="width: {size}px; height: {size}px; border-radius: 999px; background: {h}; box-shadow: inset 0 0 0 1px {ring(h)}{", 0 0 0 2px var(--surf), 0 0 0 4px var(--ink)" if on else ""}; '
             f'display: inline-flex; align-items: center; justify-content: center">{chk}</span>')
    return f'<span aria-label="{label}" style="width: 48px; height: 48px; flex: none; display: inline-flex; align-items: center; justify-content: center">{inner}</span>'


BASE = ["#202020", "#6B6B6B", "#F4F1EA", "#7A2E3A", "#B5523B", "#D99A3D", "#6E7B3A", "#2F6B5E", "#2E4A7A", "#5B4A8C"]


def chip_rows(sel, first_label="이 문서의 색", first=None, slot=None, base=True):
    first = first if first is not None else [c[2] for c in C]
    if slot:
        r1 = (f'<div style="min-height: 48px; border: 1.5px dashed var(--line2); border-radius: 12px; padding: 6px 10px; box-sizing: border-box; display: flex; align-items: center; '
              f'font-size: 12px; line-height: 1.45; color: var(--ink2)">{slot}</div>')
    else:
        r1 = f'<div style="display: flex; flex-wrap: wrap; margin: 0 -6px">{"".join(sel_chip(h, h == sel, label=h) for h in first)}</div>'
    out = (f'<div style="display: flex; flex-direction: column; gap: 2px">'
           f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2)">{first_label}</span>{r1}')
    if base:
        r2 = "".join(sel_chip(h, h == sel and sel not in first, label=h) for h in BASE)
        out += (f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2); margin-top: 4px">기본 견본</span>'
                f'<div style="display: grid; grid-template-columns: repeat(5, 48px); justify-content: space-between; margin: 0 -6px">{r2}</div>')
    return out + '</div>'


def hex_field(text, focused=False, err=False):
    bd = f"2px solid {ERR}" if err else ("2px solid var(--focus)" if focused else "1px solid var(--line2)")
    return (f'<span style="flex: 1; min-width: 0; min-height: 48px; box-sizing: border-box; border: {bd}; border-radius: 12px; padding: 0 10px; display: flex; align-items: center; gap: 6px; background: var(--surf)">'
            f'<span style="font-size: 11px; font-weight: 700; color: var(--ink2)">헥스</span><span style="font: 500 15px/1 {MONO}">{text}</span>{caret() if focused else ""}</span>')


def dropper_btn(on=False):
    st = "background: var(--tVio); color: var(--aVio); box-shadow: 0 0 0 1.5px var(--aVio);" if on else "box-shadow: 0 0 0 1px var(--line2); color: var(--ink);"
    return (f'<span style="display: flex; flex-direction: column; align-items: center; gap: 4px"><span aria-label="사진에서 고르기" style="width: 48px; height: 48px; border-radius: 12px; {st} '
            f'display: inline-flex; align-items: center; justify-content: center">{ic("dropper", 22)}</span><span style="font-size: 11px; color: var(--ink2)">사진</span></span>')


def preview_row(new, old, hex_html, dropper=True, drop_on=False):
    return (f'<div style="display: flex; align-items: flex-start; gap: 10px">'
            f'<span style="display: flex; flex-direction: column; align-items: center; gap: 4px">{chip(new, 48, 10)}<span style="font-size: 11px; color: var(--ink2)">지금</span></span>'
            f'<span style="display: flex; flex-direction: column; align-items: center; gap: 4px; padding-top: 8px">{chip(old, 32, 7)}<span style="font-size: 11px; color: var(--ink2)">처음</span></span>'
            f'{hex_html}{dropper_btn(drop_on) if dropper else ""}</div>')


def picker_inner(cur, old, mode="bars", revert="처음 색으로", first_label="이 문서의 색", first=None, slot=None, drop_on=False, extra_before_foot=""):
    free = bars(cur) if mode == "bars" else board_sv(cur)
    head = (f'<div style="display: flex; align-items: center; min-height: 40px"><b style="flex: 1; font-size: 18px">색 고르기</b>'
            f'<span style="min-height: 40px; padding: 0 6px; display: inline-flex; align-items: center; gap: 4px; font-size: 13px; font-weight: 600; color: var(--ink2)">{ic("restore", 16)}{revert}</span></div>')
    foot = (f'<div style="display: flex; gap: 10px; align-items: center"><div style="flex: 1">{btn("취소", "secondary")}</div><div style="flex: 1">{btn("완료")}</div></div>')
    return (head + preview_row(cur, old, hex_field(cur), drop_on=drop_on) + chip_rows(cur, first_label, first, slot, base=(slot is None and mode == "bars"))
            + mode_seg(mode) + free + extra_before_foot + foot)


def picker_sheet(inner, scrim="var(--scrim)"):
    return (f'<div style="position: absolute; inset: 0; z-index: 4; background: {scrim}; display: flex; flex-direction: column; justify-content: flex-end">'
            f'<div style="background: var(--surf); border-radius: 24px 24px 0 0; padding: 8px 18px 16px; display: flex; flex-direction: column; gap: 10px">'
            f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>{inner}</div></div>')


def p_bars():
    body = color_head() + strips(C, states={0: {"chip_focus": True}})
    return doc(body, picker_sheet(picker_inner("#2E4A7A", "#1F2A44")))


def p_board():
    body = color_head() + strips(C, states={0: {"chip_focus": True}})
    return doc(body, picker_sheet(picker_inner("#2E4A7A", "#1F2A44", mode="board", first_label="이 문서의 색")))


def p_hex():
    msg = f'<span style="font-size: 12px; line-height: 1.5; color: {ERR}">0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</span>'
    inner = (f'<div style="display: flex; align-items: center; min-height: 40px"><b style="flex: 1; font-size: 18px">색 고르기</b></div>'
             + preview_row("#2E4A7A", "#1F2A44", hex_field("#2E4A7G", focused=True, err=True), dropper=False) + msg)
    sheet = (f'<div style="flex: none; background: var(--surf); border-radius: 24px 24px 0 0; padding: 8px 18px 14px; display: flex; flex-direction: column; gap: 10px; box-shadow: 0 -1px 0 var(--line2)">'
             f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>{inner}</div>')
    body = color_head() + strips(C, states={0: {"chip_focus": True}})
    scr = (doc_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; background: var(--scrim)">{body}</div>'
           + sheet + keyboard())
    return screen(scr + note("헥스 칸을 누르면 시트가 키보드 위로 줄어든다(지금 · 처음 · 헥스만). # 은 저절로, 소문자도 받음, 붙여 넣은 「rgb(…)」 · 세 자리(#abc)도 풀어 받는다.", 700))


def p_home():
    """모래시계 「빛 색」에서 같은 부품 — 맨 위 칩 줄은 쓰는 곳이 채운다."""
    stage = (f'<div style="flex: 1; min-height: 0; background: #0d0d0f; display: flex; flex-direction: column; align-items: center; padding-top: 70px; gap: 10px">'
             f'<b style="font: 600 20px/1.2 {SERIF}; color: #eee">유리등 항로</b></div>')
    slot = "쓰는 곳이 채우는 칸 — 모래시계는 프리셋 4가지(One UI 색상 팔레트처럼) → 칸마다 직접 바꾸기로 바뀌는 중(다른 담당). 이 부품은 칸 모양만 정한다."
    inner = picker_inner("#C9A46A", "#C9A46A", revert="자동으로", first_label="쓰는 곳의 칩 줄", slot=slot)
    lim = f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">빛 색은 늘 먹 무대 위라 <b style="color: var(--ink)">밝기 아래 한도 40%</b>(빗금).</span>'
    inner = inner.replace('<div style="display: flex; gap: 10px; align-items: center"><div style="flex: 1">', lim + '<div style="display: flex; gap: 10px; align-items: center"><div style="flex: 1">', 1)
    inner = inner.replace("linear-gradient(90deg, #000, ", "repeating-linear-gradient(135deg, rgba(128,128,128,.55) 0 3px, transparent 3px 7px) 0 0 / 40% 100% no-repeat, linear-gradient(90deg, #000, ", 1)
    return screen(stage + picker_sheet(inner, scrim="rgba(0,0,0,.2)")
                  + note("(규칙 예외 — 자유 선택은 테마 밖 색을 만든다) 모래시계 「빛 색」에서 같은 부품: 칩 줄 · 되돌리기 문구(「자동으로」) · 밝기 한도만 다르다.", 12))


SLOTS = [
    ("칩 줄 (쓰는 곳이 채움)", "시안지 = 「이 문서의 색」(같은 문서의 다른 시안지) + 「기본 견본」 열 개(먹 · 회 · 상아 · 팥 · 녹 · 호박 · 올리브 · 청록 · 남 · 보라 — 채도를 누른 값). 모래시계 빛 색 = 프리셋 4가지 → 칸마다 직접 바꾸기(다른 담당이 고치는 중) — 이 부품은 칸 모양만 정한다."),
    ("되돌리기 (문구)", "시안지 = 「처음 색으로」(시트를 연 때의 색). 모래시계 = 「자동으로」."),
    ("밝기 한도", "시안지 = 없음(검정 · 흰색도 고를 수 있어야 함). 모래시계 = 아래 한도 40%."),
    ("직접 고르기 (두 모드)", "「막대 | 판」 작은 캡슐로 오간다 — 막대 = 색상 · 채도 · 밝기 막대 셋, 판 = 채도 · 밝기 네모 판 + 색상 막대. <b>처음 값은 막대</b>, 마지막으로 쓴 모드를 기억한다(기기 설정 한 곳). 판 모드는 판이 커서 기본 견본 줄을 접는다(이 문서의 색 줄은 남음). 막대는 읽기 도구에서 「조절 막대」로 값을 올리고 내림."),
    ("사진에서 고르기", "지금 칩 줄 끝 스포이트 단추 「사진」. 고를 사진은 쓰는 곳이 정한다 — 시안지 = 이 문서의 프로필 그림 · 이미지 블록 · 기기 사진. 기기 사진은 시스템 사진 선택기(앱 사진 고르기와 같은 방식, 저장소 권한 묻지 않음)로 열고, 색만 가져오며 사진은 프로젝트에 넣지 않는다."),
    ("헥스", "늘 보이는 칸 하나(시안지 띠에는 없고 여기와 잠긴 문서의 크게 보기에만). 누르면 키보드 위로 줄어든 시트. 잘못된 값은 빨간 테 + 안내, 앞 색 유지."),
    ("고른 칩 표시", "색이 아니라 모양으로 — 칩 둘레 먹 고리(종이 틈 2 + 고리 2) + 가운데 체크(칩 밝기에 따라 흰 · 먹). 칩은 보이기 36, 누르는 자리 48."),
    ("크기 · 자리", "커버 = 아래 시트, 펼친 화면 = 오른쪽 옆 시트. 실시간 미리보기 — 움직이면 시안지 칩이 바로 바뀌고, 「취소」면 처음 색."),
    ("넣지 않음", "투명도(알파), 색 조화 추천, 색 이름 자동 짓기, 팔레트 내보내기 · 가져오기."),
]


def table(rows, w=170):
    r = "".join(f'<tr><td style="padding: 10px 12px; border-top: 1px solid var(--line); font-weight: 700; white-space: nowrap; vertical-align: top; width: {w}px">{k}</td>'
                f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6">{v}</td></tr>' for k, v in rows)
    return f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1600px">{r}</table>'


# ───────── 5 · 사진에서 고르기 (스포이트) ─────────
def e_start():
    body = color_head() + strips(C, states={1: {"chip_focus": True}})
    return doc(body, picker_sheet(picker_inner("#D99A3D", "#D99A3D", drop_on=True))
               + note("색 고르기의 「사진」(스포이트)을 누르면 어느 사진에서 집을지 고른다.", 66))


def thumb(inner, label, circle=False):
    r = "999px" if circle else "10px"
    return (f'<span style="display: flex; flex-direction: column; gap: 6px; width: 104px"><span style="width: 104px; height: 78px; border-radius: {r}; overflow: hidden; display: block; '
            f'box-shadow: 0 0 0 1px var(--line)">{inner}</span><span style="font-size: 12px; color: var(--ink2); text-align: center">{label}</span></span>')


def portrait_svg(w, h):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 40 30" preserveAspectRatio="xMidYMid slice" aria-hidden="true" style="display: block">'
            '<rect width="40" height="30" fill="#E6E1D6"/><circle cx="20" cy="12" r="6" fill="#C9A47E"/><path d="M13 11c0-6 14-6 14 0v-3c-2-4-12-4-14 0z" fill="#1F2A44"/>'
            '<path d="M8 30c2-8 22-8 24 0z" fill="#1F2A44"/><path d="M17 23l3 4 3-4" fill="#D99A3D"/></svg>')


def e_source():
    inner = (f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2)">이 문서의 그림</span>'
             f'<div style="display: flex; gap: 10px">{thumb(portrait_svg(104, 78), "프로필")}{thumb(photo(VB_WIDE, 104, 78), "이미지 블록 1")}{thumb(photo("40 0 80 60", 104, 78), "이미지 블록 2")}</div>'
             f'<div style="min-height: 52px; border-radius: 12px; box-shadow: 0 0 0 1px var(--line2); display: flex; align-items: center; gap: 10px; padding: 0 14px; font-size: 15px; font-weight: 600">'
             f'<span style="color: var(--ink2); display: inline-flex">{ic("image", 20)}</span><span style="flex: 1">기기 사진에서 고르기</span><span style="color: var(--ink2)">{ic("chevr", 18)}</span></div>'
             f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">기기 사진은 시스템 사진 선택기로 열려요(권한을 묻지 않아요). 색만 가져오고 사진은 프로젝트에 넣지 않아요.</span>')
    sh = (f'<div style="position: absolute; inset: 0; z-index: 4; background: var(--scrim); display: flex; flex-direction: column; justify-content: flex-end">'
          f'<div style="background: var(--surf); border-radius: 24px 24px 0 0; padding: 8px 18px 22px; display: flex; flex-direction: column; gap: 12px">'
          f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>'
          f'<div style="display: flex; align-items: center; min-height: 40px"><span style="color: var(--ink2); display: inline-flex; margin-right: 6px">{ic("back", 20)}</span><b style="flex: 1; font-size: 18px">어느 사진에서 고를까요?</b></div>{inner}</div></div>')
    body = color_head() + strips(C)
    return doc(body, sh)


def e_pick():
    W, H = 378, 213
    px, py = 49 / 160 * W, 27.5 / 90 * H   # 등대 불빛
    top_off = 170
    loupe_r = 52
    lx, ly = px - loupe_r, top_off + py - loupe_r * 2 - 34
    loupe = (f'<div style="position: absolute; left: {lx:.0f}px; top: {ly:.0f}px; width: {loupe_r * 2}px; height: {loupe_r * 2}px; border-radius: 999px; overflow: hidden; z-index: 3; '
             f'box-shadow: 0 0 0 3px #fff, 0 0 0 4px rgba(0,0,0,.4), 0 6px 18px rgba(0,0,0,.4)">'
             f'{photo("45.5 24 7 7", loupe_r * 2, loupe_r * 2).replace("preserveAspectRatio=\"xMidYMid slice\"", "preserveAspectRatio=\"xMidYMid slice\" shape-rendering=\"crispEdges\"")}'
             f'<span style="position: absolute; left: 50%; top: 0; bottom: 0; width: 1px; background: rgba(255,255,255,.85); box-shadow: 0 0 0 .5px rgba(0,0,0,.5)"></span>'
             f'<span style="position: absolute; top: 50%; left: 0; right: 0; height: 1px; background: rgba(255,255,255,.85); box-shadow: 0 0 0 .5px rgba(0,0,0,.5)"></span>'
             f'<span style="position: absolute; left: calc(50% - 7px); top: calc(50% - 7px); width: 14px; height: 14px; box-sizing: border-box; border: 2px solid #fff; outline: 1px solid rgba(0,0,0,.6)"></span></div>')
    cross = (f'<div style="position: absolute; left: {px - 14:.0f}px; top: {top_off + py - 14:.0f}px; width: 28px; height: 28px; z-index: 2; border-radius: 999px; box-shadow: 0 0 0 2px #fff, 0 0 0 3px rgba(0,0,0,.5)">'
             f'<span style="position: absolute; left: 13px; top: -6px; width: 2px; height: 40px; background: rgba(255,255,255,.9)"></span>'
             f'<span style="position: absolute; top: 13px; left: -6px; height: 2px; width: 40px; background: rgba(255,255,255,.9)"></span></div>')
    stage = (f'<div style="position: relative; flex: 1; min-height: 0; background: #0d0d0f">'
             f'<div style="position: absolute; left: 0; top: {top_off}px">{photo(VB_WIDE, W, H)}</div>{cross}{loupe}'
             f'<span style="position: absolute; left: 16px; right: 16px; top: 16px; font-size: 13px; line-height: 1.5; color: #ddd">끌어서 한 점을 집어요.</span></div>')
    top = (f'<div style="height: 56px; flex: none; display: flex; align-items: center; gap: 4px; padding: 0 6px; background: #0d0d0f; color: #eee">'
           f'<span style="width: 44px; height: 44px; display: inline-flex; align-items: center; justify-content: center">{ic("x", 22)}</span>'
           f'<b style="flex: 1; font-size: 18px">사진에서 고르기</b></div>')
    bottom = (f'<div style="flex: none; background: var(--surf); padding: 14px 16px 18px; display: flex; flex-direction: column; gap: 12px; border-radius: 20px 20px 0 0">'
              f'<div style="display: flex; align-items: center; gap: 12px">{chip(LAMP, 44, 10)}<span style="flex: 1; display: flex; flex-direction: column; gap: 4px">'
              f'<b style="font-size: 14px">집은 색</b><span style="font: 500 13px/1 {MONO}">{LAMP}</span></span></div>'
              f'<div style="display: flex; gap: 10px"><div style="flex: 1">{btn("취소", "secondary")}</div><div style="flex: 1">{btn("이 색 쓰기")}</div></div></div>')
    return screen(top + stage + bottom + note("손가락 위에 돋보기(약 9배) + 십자선, 가운데 네모가 집는 자리. 손을 떼도 그 자리에 남아 아래 「이 색 쓰기」로 정한다. 집은 색은 아래 칩에 바로.", 470))


def e_back():
    body = color_head() + strips([C[0], ("등불 호박", "보조 색 · 유리등 불빛", LAMP), C[2]], states={1: {"chip_focus": True}})
    return doc(body, picker_sheet(picker_inner(LAMP, "#D99A3D", first=[C[0][2], LAMP, C[2][2]]))
               + note("「이 색 쓰기」 → 색 고르기로 돌아와 지금 = 집은 색. 막대로 더 다듬거나 「처음 색으로」로 되돌릴 수 있다. 완료해야 시안지에 남는다.", 66))


# ───────── 6 · 조사 노트 메모 ─────────
def memo_top():
    return topbar("", back="조사 노트", right=(("morev", "메모 메뉴", None),))


def n_sheet():
    body = (f'<span style="font-size: 12px; color: var(--ink2)">오늘 · 저장됨</span>'
            f'<div style="font: 700 21px/1.4 {SERIF}">새 인물 — 색 먼저</div>'
            + p_block(f'안개 속에서 길을 잃은 소녀. 그림은 아직, 색부터 정해 두기.{caret()}', focus=True))
    scr = (memo_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 20px 12px; display: flex; flex-direction: column; gap: 12px; justify-content: flex-end">{body}</div>'
           + toolbar("블록") + block_sheet(memo=True))
    return screen(scr + note("메모의 블록 넣기 판에도 시안지(메모에는 노드 칸이 없어 일곱째 칸). 색 고르기 · 꾹 메뉴는 위키 문서와 같고, 「대표색으로 정하기」는 없다(메모는 인물 문서가 아님).", 66))


def n_sent():
    banner = (f'<div style="margin: 0 20px; padding: 10px 12px; border-radius: 12px; background: var(--sc); display: flex; gap: 10px; align-items: center; font-size: 13px">'
              f'<span style="color: var(--ink2)">{ic("send2", 16)}</span><span style="flex: 1">「유리등 항로」 인물 문서로 보냄 · 오늘</span><b style="color: var(--aInd)">열기</b></div>')
    cs = [("안개 은회", "주 색 · 머리와 겉옷", "#B8BEC6"), ("젖은 장미", "보조 색 · 목도리", "#8C4A55")]
    body = (f'<div style="flex: 1; min-height: 0; padding: 12px 20px; display: flex; flex-direction: column; gap: 12px">'
            f'<span style="font-size: 12px; color: var(--ink2)">오늘 · 저장됨</span>'
            f'<div style="font: 700 21px/1.4 {SERIF}">새 인물 — 색 먼저</div>'
            + p_block("안개 속에서 길을 잃은 소녀. 그림은 아직, 색부터 정해 두기.") + strips(cs) + '</div>')
    return screen(memo_top() + banner + body + note("「프로젝트로 보내기」로 복사하면 시안지도 이름 · 메모 · 색 그대로 간다. 대표색은 보낸 뒤 인물 문서에서 따로 정한다(메모에는 대표색이 없음).", 690))


# ───────── 7 · 펼친 화면 ─────────
def w_wide():
    left_body = ctx_top() + color_head() + strips(C, states={1: {"chip_focus": True}}) + tail()
    left = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{doc_top()}'
            f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 28px 16px; display: flex; flex-direction: column; gap: 14px; max-width: 560px">{left_body}</div></div>')
    right = (f'<div style="width: 360px; flex: none; border-left: 1px solid var(--line); background: var(--surf); padding: 14px 18px; display: flex; flex-direction: column; gap: 10px; box-sizing: border-box">'
             f'{picker_inner("#D99A3D", "#D99A3D")}</div>')
    return screen(left + right, w=920, h=640, direction="row")


# ───────── 8 · 대표색 ─────────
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


def ms_screen(mode, text, y):
    top = topbar("3장 · 첫 번째 등", back=" ", sub="원고", serif=True)
    body = f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px; display: flex; flex-direction: column; gap: 18px">{ms_lines(mode)}</div>'
    return screen(top + body + note(text, y))


def u_off():
    return ms_screen("now", "스위치 꺼짐(기본) — 지금 앱과 같다: 프로필 원 = 1dp 머리카락 테, 지금 화자 = 보라 2dp 고리. 대표색을 정해 두어도 여기엔 보이지 않는다.", 640)


def u_ring():
    return ms_screen("color", "(규칙 예외) 「인물 대표색 보이기」 켬: 프로필 테만 대표색 2dp, 지금 화자는 그 바깥 보라 고리 그대로. 종이와 대비가 1.5 : 1 미만이면 회색 테로 물러남(라이트 = 여울의 상아, 다크 = 하늬의 남색). 대표색이 없는 인물은 머리카락 테.", 600)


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
    return screen(topbar("노드", menu=True) + canvas + note("(규칙 예외) 켬: 인물 노드 이름 앞에 대표색 점 10dp(칩과 같은 테 규칙). 넓은 면은 종이 그대로, 고른 노드는 늘 보라 테. 인물이 아닌 노드엔 점 없음.", 640))


def pc_set():
    m = menu(PERSON_MENU, "right: 18px; top: 296px; width: 230px")
    body = ctx_top() + color_head() + lifted_group(0) + tail()
    return doc(body, m + note("인물 문서의 시안지를 꾹 → 「대표색으로 정하기」. 한 문서에 하나 — 다른 시안지를 정하면 그쪽으로 옮겨 간다.", 716))


def pc_marked():
    body = ctx_top() + color_head() + strips(C, states={0: {"marked": True}}) + tail()
    t = toast("대표색으로 정했어요", "설정")
    return doc(body, t.replace("bottom: 98px", "bottom: 24px")
               + note("정한 시안지 이름 옆에 라일락 작은 표 「대표색」(라일락 = 보조 정보). 다시 꾹 → 「대표색 해제」. 스위치가 꺼져 있으면 처음 한 번만 아래 알림 — 「설정」은 프로젝트 설정으로.", 560))


def pc_settings():
    def row(t, sub="", sw=None):
        right = ""
        if sw is not None:
            right = (f'<span role="switch" aria-checked="false" style="width: 52px; height: 32px; border-radius: 999px; box-sizing: border-box; border: 2px solid var(--line2); background: var(--sc); position: relative; flex: none">'
                     f'<span style="position: absolute; left: 4px; top: 4px; width: 20px; height: 20px; border-radius: 999px; background: var(--ink2)"></span></span>')
        else:
            right = f'<span style="color: var(--ink2)">{ic("chevr", 18)}</span>'
        sb = f'<span style="font-size: 12px; line-height: 1.45; color: var(--ink2)">{sub}</span>' if sub else ""
        return (f'<div style="min-height: 56px; display: flex; align-items: center; gap: 12px; border-bottom: 1px solid var(--line)">'
                f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 600">{t}</span>{sb}</span>{right}</div>')
    body = (f'<div style="padding: 0 16px; display: flex; flex-direction: column">'
            + row("이름 · 소개") + row("표지") + row("분류")
            + f'<div style="font-size: 12px; font-weight: 700; color: var(--ink2); padding: 16px 0 4px">보기</div>'
            + row("인물 대표색 보이기", "원고 프로필 테 · 노드 점에 인물 문서의 대표색을 써요. 대표색은 인물 문서 시안지를 꾹 눌러 정해요.", sw=False)
            + f'<div style="font-size: 12px; font-weight: 700; color: var(--ink2); padding: 16px 0 4px">정리</div>'
            + row("내보내기") + row("보관") + '</div>')
    return screen(topbar("프로젝트 설정", back=" ") + body + note("프로젝트마다 하나, 기본 꺼짐. 켜도 바뀌는 건 원고 프로필 테와 노드 점 두 곳뿐.", 704))


def pc_delete():
    box = f'<div style="border: 1px solid var(--line); border-radius: 12px; overflow: hidden">{strip_row(C[0], marked=True)}</div>'
    body = ctx_top() + color_head() + strips(C, states={0: {"marked": True}}) + tail()
    return doc(body, dialog("대표색 시안지를 삭제할까요?", box, "하늬의 대표색이에요. 삭제하면 원고 · 노드의 대표색 표시도 사라지고, 되돌릴 수 없어요."))


# ───────── 접어 둔 것 ─────────
def b_list():
    body = ctx_top() + color_head() + strips(C, title="퍼스널 컬러") + tail()
    return doc(body, note("쓰지 않음: 나 · 목록 블록 하나에 색 여럿 + 블록 제목.", 704))


def b_move():
    m = menu([("plus", "색 추가", None, None), ("up", "위로", None, None), ("down", "아래로", None, None),
              ("plus", "아래에 블록 넣기", None, None), ("trash", "삭제 · 색 3개 모두", ERR, ERR)], "right: 18px; top: 452px; width: 230px")
    lifted = (f'<div style="position: relative; z-index: 3; margin: 0 -4px; border-radius: 12px; '
              f'box-shadow: 0 10px 24px rgba(0,0,0,.22); transform: scale(1.02)">{strips(C, title="퍼스널 컬러", handles=True)}</div>')
    body = ctx_top() + color_head() + lifted + tail()
    return doc(body, m + note("쓰지 않음: 나 · 꾹 누르면 블록 통째, 색 하나는 행 손잡이 · 고르기 안 삭제(새 동작).", 714))


def hex_shown():
    return (f'<div style="display: flex; flex-direction: column; gap: 8px; width: 380px"><b style="font-size: 13px">ㄱ · 헥스 늘 작게 보임 — 쓰지 않음</b>'
            f'{strips(C[:2], "show")}<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">결정: 띠에는 이름 · 메모만, 헥스는 칩을 누를 때만(편집 = 색 고르기 안, 잠김 = 크게 보기).</span></div>')


def folded():
    fr = "".join(frame(l, f) for l, f in (("나 · 목록 블록", b_list), ("나 · 꾹 = 블록 통째", b_move), ("메모 「다음」 → 새 시안지", f_next)))
    return (f'<section style="display: flex; flex-direction: column; gap: 16px; padding: 24px; border: 1px dashed var(--line2); border-radius: 20px; background: var(--bg)">'
            f'<div style="display: flex; flex-direction: column; gap: 6px"><b style="font: 700 22px/1.3 {SERIF}; color: var(--ink2)">접어 둔 것 · 쓰지 않음(사용자, {DECIDED})</b>'
            f'<span style="font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">설문에서 고르지 않은 안. 지우지 않고 기록으로 남긴다 — 나(목록 블록), 헥스 늘 보임, 메모 「다음」으로 이어 쓰기.</span></div>'
            f'<div style="display: flex; gap: 32px; align-items: flex-start; opacity: .55">{fr}{hex_shown()}</div></section>')


def part(no, name, lead, decided, frames, extra=""):
    head = (f'<div style="display: flex; flex-direction: column; gap: 6px"><b style="font: 700 22px/1.3 {SERIF}">{no} · {name}</b>'
            f'<span style="font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">{lead}</span>'
            f'<span style="align-self: flex-start; font-size: 14px; line-height: 1.5; padding: 8px 12px; border-radius: 10px; background: var(--tVio); color: var(--ink); max-width: 1560px"><b>결정</b> — {decided}</span></div>')
    body = (f'<div style="display: flex; gap: 32px; align-items: flex-start">{"".join(frame(l, f) for l, f in frames)}</div>' if frames else "") + extra
    return f'<section style="display: flex; flex-direction: column; gap: 18px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">{head}{body}</section>'


MODEL = [
    ("블록 종류", "<code>PageBlock.type = \"swatch\"</code>(여덟째). 칸: <code>color</code> = <code>\"#1F2A44\"</code>(새 칸, 대문자 여섯 자리) · <code>title</code> = 색 이름(콜아웃 제목 칸을 같이 씀) · <code>text</code> = 한 줄 메모(링크 · 서식 가능). 블록 넣기 판 둘째 줄 끝(메모는 노드 칸이 없어 일곱째)."),
    ("옛 앱에서 열면", "모르는 종류는 문단으로 보이므로 메모 글만 남고 칩 · 이름은 안 보인다. 다시 저장하면 사라질 수 있어 저장 형식 번호를 올릴지 — 메인 세션이 정함."),
    ("대표색", "인물 문서에 <code>accent: \"&lt;시안지 블록 id&gt;\"</code> 하나(값이 아니라 블록을 가리켜 색을 고치면 따라감, 블록을 지우면 비움). 프로젝트 <code>project.json</code>에 <code>showAccent: false</code>(「인물 대표색 보이기」). <code>Portrait.color</code>(아이콘 바탕 8톤)와는 따로 — 바탕은 8톤 그대로, 대표색은 테 · 점에만."),
    ("조사 노트 메모", "메모에도 같은 블록. 「프로젝트로 보내기」 복사 때 그대로 감. 메모에는 <code>accent</code> 없음."),
    ("사진에서 고르기", "고른 색만 <code>color</code>에. 기기 사진은 저장하지 않는다(시스템 사진 선택기 <code>PickVisualMedia</code>, 앱의 프로필 · 이미지 고르기와 같은 방식). 마지막 고르기 모드(막대 · 판)는 기기 <code>settings.json</code>."),
]

OPEN = [
    ("1", "사진에서 집는 자리 — 한 픽셀 그대로 / 둘레 5×5 평균(사진 잡티 · 압축 무늬를 피함, 추천 평균)."),
    ("2", "대표색을 인물 말고 국가 · 세력에도(노드 점만) 쓸지 — 지금은 인물만."),
    ("3", "스위치를 켰을 때 원고 입력란의 화자 원 · 화자 바꾸기 목록에도 대표색 테를 둘지 — 지금은 원고 블록 프로필 · 노드 점 두 곳."),
    ("4", "마지막 고르기 모드를 앱 전체 하나로 기억할지, 쓰는 곳(시안지 · 모래시계)마다 따로."),
    ("5", "저장 형식 번호를 올릴지(옛 앱에서 시안지가 문단으로 보이고 다시 저장하면 칩이 사라짐)."),
    ("6", "모래시계 칩 줄(프리셋 4 · 칸마다 직접 바꾸기)이 정해지면 칸 크기 · 간격만 이 부품에 맞춘다."),
]


PARTS = [
    ("1", "블록 모양 — 색 하나 = 블록 하나 (확정)",
     "라벨지: 긴 종이 띠 왼쪽에 정사각 색 칩(40dp, 누르는 자리 48dp), 오른쪽에 색 이름(굵게)과 한 줄 메모. 색은 칩 안에만, 띠는 종이 · 머리카락 선 그대로(브리프 0절 2 · 5). "
     "시안지가 이어지면 한 장처럼 붙고 사이는 절취선 — 페인트 견본 띠처럼. 옮기기 · 끌기 · 삭제는 지금 블록 규칙 그대로 색 하나 단위. <b>헥스는 띠에 없다</b> — 편집 문서는 칩 → 색 고르기 안, 잠긴 문서는 칩 → 크게 보기(3부).",
     f"가 「색 하나 = 블록 하나」 · 헥스는 칩을 누를 때만 · 이름 「색상 시안지」(사용자, {DECIDED}). 목록 블록(나) · 헥스 늘 보임은 맨 아래 「접어 둔 것」.",
     [("① 이어진 시안지", a_one), ("② 색 하나 꾹(인물이 아닌 문서)", a_move)],
     f'<b style="font-size: 15px">칩 경계 — 밝은 칩 · 어두운 칩 (라이트 · 다크 함께, 위 띠 전환과 상관없이)</b>{edge_block()}'),
    ("2", "넣기 · 고치기 — 블록 넣기 판 여덟째 칸",
     "글쇠판 위 막대 「블록」 → 4칸 타일 둘째 줄 끝. 누르면 빈 시안지가 커서 아래에 들어가고 <b>색 고르기가 바로</b> 열린다. 완료하면 이름 → 메모. 그 뒤로는 <b>칩 = 색 고르기, 글 = 제자리 편집</b>(자물쇠가 열린 문서). 색을 하나 더 넣을 때도 블록 넣기 판에서.",
     f"자리 = 둘째 줄 끝 · 넣자마자 색 고르기. 메모 「다음」으로 이어 쓰기는 넣지 않음(사용자, {DECIDED}).",
     [("① 블록 넣기 판 · 여덟째 칸", f_add), ("② 넣자마자 색 고르기", f_pick_first), ("③ 이름 — 그 자리에서", f_name)]),
    ("3", "잠금(보기) · 꾹 메뉴 · 삭제",
     "꾹 메뉴 = 색 변경 · 위로 · 아래로 · 아래에 블록 넣기 · 삭제, 인물 문서는 「대표색으로 정하기」가 더해지고, 잠긴 문서는 맨 위 「이 블록 편집」. "
     "잠긴 문서에서 칩을 누르면 색 고르기가 아니라 <b>크게 보기 + 헥스 + 「헥스 복사」</b>. 삭제는 늘 확인 창. 문구는 앱 0.3.0.0 조작어(삭제 · 변경 · 편집).",
     "칩을 누를 때만 헥스 — 편집 = 색 고르기 안, 잠김 = 크게 보기 칸.",
     [("① 인물 문서에서 꾹", l_menu), ("② 잠긴 문서에서 칩 누름", l_tap), ("③ 잠긴 문서에서 꾹", l_locked), ("④ 삭제 확인", l_confirm)]),
    ("4", "색 고르기 — 공용 부품(시안지 · 모래시계 「빛 색」)",
     "위에서부터: 제목 + 되돌리기 → 지금 · 처음 칩 + 헥스 칸 + 「사진」(스포이트) → 칩 줄(쓰는 곳이 채움) + 기본 견본 → <b>직접 고르기 「막대 | 판」</b> → 취소 · 완료(먹). "
     "고른 칩은 먹 고리 + 체크. 움직이는 동안 문서의 칩이 바로 바뀌고 취소하면 처음 색. 판 모드는 판이 커서 기본 견본 줄을 접는다.",
     f"직접 고르기는 두 모드를 캡슐로 오감 — 처음 값 막대, 마지막 모드 기억(사용자, {DECIDED}). 맨 위 칩 줄은 쓰는 곳이 채운다.",
     [("① 막대 모드 (처음 값)", p_bars), ("② 판 모드", p_board), ("③ 헥스 입력 · 잘못된 값", p_hex), ("④ 모래시계 「빛 색」에서 (규칙 예외)", p_home)],
     table(SLOTS)),
    ("5", "사진에서 고르기 (스포이트)",
     "색 고르기의 「사진」 → 어느 사진에서: <b>이 문서의 프로필 그림 · 이미지 블록</b>, 또는 <b>기기 사진</b>(시스템 사진 선택기 — 앱의 프로필 · 이미지 고르기와 같은 방식, 저장소 권한 묻지 않음) → 사진 위 <b>돋보기 + 십자선</b>으로 한 점을 집기 → 「이 색 쓰기」 → 색 고르기로 돌아와 다듬고 완료. 기기 사진은 색만 가져오고 프로젝트에 넣지 않는다. 메모에서는 「이 메모의 이미지」 + 기기 사진.",
     f"스포이트 넣기(사용자, {DECIDED}).",
     [("① 색 고르기에서 「사진」", e_start), ("② 어느 사진에서", e_source), ("③ 돋보기 + 십자선으로 집기", e_pick), ("④ 집은 색으로 돌아옴", e_back)]),
    ("6", "조사 노트 메모에도",
     "메모(위키 문서 편집기에서 머리 · 인포박스 · 소속 · 관계 · 자물쇠를 뺀 것)의 블록 넣기 판에도 시안지. 인물 그림이 없을 때 색부터 적어 두는 곳. 「프로젝트로 보내기」로 복사하면 시안지도 그대로 간다.",
     f"메모에도 넣기(사용자, {DECIDED}).",
     [("① 메모의 블록 넣기 판", n_sheet), ("② 프로젝트로 보낸 뒤", n_sent)]),
    ("7", "펼친 화면 — 색 고르기는 오른쪽 옆 시트",
     "넓은 화면에서는 아래 시트 대신 오른쪽 옆 시트(칩이 바뀌는 것을 보며 고름). 시안지 띠는 본문 폭(560 안팎)을 넘지 않는다. 사이드 패널은 이 그림에서 생략.",
     "옆 시트로 열기 · 본문 폭 제한.",
     [("① 펼친 화면 · 칩을 누름", w_wide)]),
    ("8", "대표색 — 정하기 · 표시 · 설정 · 삭제 (규칙 예외 · 기본 꺼짐)",
     "앱에 따로 있는 인물 강조색은 없었다(프로필 아이콘 바탕 8톤 <code>Portrait.color</code>뿐). 인물 문서의 시안지 하나를 <b>대표색</b>으로 정하면, 프로젝트 설정 「인물 대표색 보이기」를 켰을 때 원고 프로필 테 · 노드 점에 쓴다. "
     "자유 색이 화면 장식에 들어가 「강조는 역할을 정한 색만」(브리프 0절 7)을 넘으므로 규칙 예외 — 그래서 두 곳 · 작은 표식 · 기본 꺼짐으로 묶는다.",
     f"대표색 넣기 — 시안지 꾹 「대표색으로 정하기」 · 프로필 테 2dp · 노드 점 · 대비가 낮으면 회색 테 · 스위치 기본 꺼짐(사용자, {DECIDED}).",
     [("① 꾹 → 대표색으로 정하기", pc_set), ("② 정한 뒤 표시", pc_marked), ("③ 프로젝트 설정 스위치", pc_settings), ("④ 대표색 시안지 삭제 확인", pc_delete)]),
    ("8-2", "대표색을 원고 · 노드에 적용한 화면",
     "스위치를 켜면 바뀌는 곳은 두 곳뿐. 지금 화자 보라 고리 · 고른 노드 보라 테는 그대로라 「지금 · 나의 동작」 역할과 겹치지 않는다.",
     "적용 자리 = 원고 블록 프로필 테 2dp · 노드 이름 앞 점 10dp.",
     [("① 꺼짐(기본) · 지금 앱", u_off), ("② 켬 · 원고 프로필 테", u_ring), ("③ 켬 · 노드 점", u_node)]),
]


def build():
    W = 1762
    H = int(sys.argv[sys.argv.index("--h") + 1]) if "--h" in sys.argv else 12299
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 보라 테 = 지금 고치는 시안지 · 누른 칩. 결정은 보라 띠에. 칩 안의 색은 사용자가 고른 값이라 테마와 상관없이 그대로.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">사용자 2026-12-09: 「인물/국가 등 위키문서에서 특별 블록으로 '색상 시안지' 블록이 있으면 좋을 것 같은데, 라벨지처럼해서 … 좌측에 작은 정사각형 블록으로 색상이 표시되고, 그 우측에 정보(색상이름 등)을 적을 수 있는거야. 캐릭터별 아트를 바로 집어넣기 힘들 수 있으니까, 캐릭터 퍼스널 컬러라도 지정하고 싶거든.」
  → 설문 결정({DECIDED}): 색 하나 = 블록 하나 · 헥스는 칩을 누를 때만 · 이름 「색상 시안지」 · 사진에서 고르기 · 조사 노트 메모에도 · 대표색(기본 꺼짐) · 직접 고르기 두 모드 · 「다음」 이어 쓰기는 넣지 않음.
  참고안 research/wiki-color-swatch.md. 블록 동작은 시안 15 그대로. 예시 문서는 「하늬」.</p></div>
  {"".join(part(*p) for p in PARTS)}
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">9 · 저장 형식 (제안)</b>{table(MODEL, 150)}
  </section>
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">10 · 남은 질문</b>{table(OPEN, 40)}
  </section>
  {folded()}
</div>
</div>"""
    RL = ({"rk00": "rgba(0,0,0,.14)", "rk01": "rgba(0,0,0,.14)", "rk10": "#707070", "rk11": "#707070", "err": "#B3261E"}
          | {pvar(c): (c if not weak(c, SURF_L) else "#bbbbbb") for c in PCOLS})
    RD = ({"rk00": "rgba(255,255,255,.16)", "rk01": "#8a8a8a", "rk10": "rgba(255,255,255,.16)", "rk11": "#8a8a8a", "err": "#F2B8B5"}
          | {pvar(c): (c if not weak(c, SURF_D) else "#606060") for c in PCOLS})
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
