"""15 · 위키 문서 입력 2안 — 새 문서 시트 하나 · 글쇠판 위 도구 막대 · 블록 본문(이미지 · 노드 임베드) (확인 대기).

사용자 2026-12-08 (시안 14를 보고):
- 「새 문서에서 종류를 선택하는 거, 원래 긴 캡슐이 있었지 않나?」 「새 문서 팝업 모양이 왜 두 종류지? 일관성 있게 통일」
  「국가/세력/장소/인물 관련 내가 위계 순서를 지정해 줬을 건데 그것도 전혀 반영이 안 된 모양」
- 「각주는 자동으로 툴바가 키보드 위에 붙어서 나타나는 형태로. 다른 입력 편의 기능도 마찬가지」
- 「이미지나 노드 같은 것들을 중간에 첨부(임베드)하는 게 사실상 불가능하게 설계되어 있다는 것도 문제」
- 「본문과 섹션 제목은 하나의 섹션으로 묶여 있는 건가? 그 상태로 섹션 전체의 순서만 조정할 수 있는 거고?」
- 범위: 「임베드까지 전부」
참고안: research/wiki-blocks.md · 지금 모습: 시안 14 · 블록 동작 규칙: 시안 12 2차(가)
실행: design/features 에서 `python3 gen/wikiblocks.py project`
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, screen, topbar, field, sheet  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX  # noqa: E402
from home import CL, CD, PLAN_NA  # noqa: E402
from confirm import photo, VB_WIDE, menu  # noqa: E402

IC.setdefault("flag", '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>')
IC.setdefault("shield", '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/>')
IC.setdefault("pin", '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>')
IC.setdefault("image", '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.8"/><path d="M21 16l-5-5-8 8"/>')
IC.setdefault("morev", '<circle cx="12" cy="5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="19" r="1.3"/>')
IC.setdefault("kbdown", '<rect x="3" y="4" width="18" height="11" rx="2"/><path d="M7 8h.01M11 8h.01M15 8h.01M7 11.5h10M9 19l3 2 3-2"/>')
IC.setdefault("para", '<path d="M5 7h14M5 12h14M5 17h9"/>')
IC.setdefault("h1", '<path d="M5 5v14M13 5v14M5 12h8M17 10l2-1.5V19"/>')
IC.setdefault("h2", '<path d="M4 5v14M11 5v14M4 12h7M15 11a2.2 2.2 0 1 1 4 1.3L15 19h4.5"/>')
IC.setdefault("swap", '<path d="M7 7h11l-3-3M17 17H6l3 3"/>')
IC.setdefault("drag", '<circle cx="9" cy="6" r="1.2"/><circle cx="15" cy="6" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="18" r="1.2"/><circle cx="15" cy="18" r="1.2"/>')

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/WikiBlocks.dc.html"
TITLE = "15 · 위키 문서 입력 2안 · 새 문서 시트 하나 · 글쇠판 위 도구 막대 · 블록 본문(이미지 · 노드) (확인 대기)"
ERR = "var(--err, #B3261E)"


# ───────── 작은 조각 ─────────
def note(t, top=12):
    return (f'<div style="position: absolute; left: 12px; right: 12px; top: {top}px; z-index: 8; font-size: 12px; line-height: 1.5; color: #fff; '
            f'background: rgba(32,32,32,.86); border-radius: 10px; padding: 8px 10px">시안 주석: {t}</div>')


def caret():
    return '<span style="display: inline-block; width: 2px; height: 18px; background: var(--aVio); vertical-align: -3px; margin: 0 1px"></span>'


def lk(t):
    return f'<span style="color: var(--aInd); text-decoration: underline; text-underline-offset: 3px">{t}</span>'


def sup(n, active=False):
    bg = "background: var(--tInd); border-radius: 3px; padding: 0 2px;" if active else ""
    return f'<sup style="color: var(--aInd); font-weight: 700; font-size: 11px; {bg}">[{n}]</sup>'


def capsule(options, sel, h=38):
    """긴 캡슐(확정 시안의 분류 막대). 고른 칸만 흰 면 + 테."""
    out = ""
    for o in options:
        on = o == sel
        out += (f'<span style="flex: 1; min-width: 0; min-height: {h}px; border-radius: 999px; display: inline-flex; align-items: center; justify-content: center; gap: 2px; '
                f'font-size: 13px; font-weight: 600; white-space: nowrap; background: {"var(--surf)" if on else "transparent"}; color: {"var(--ink)" if on else "var(--ink2)"}; '
                f'{"box-shadow: 0 0 0 1px var(--line2);" if on else ""}">{o}</span>')
    return f'<div style="display: flex; gap: 2px; padding: 3px; border-radius: 999px; background: var(--sc)">{out}</div>'


def dropfield(label, value, open_=False, muted=False):
    col = "var(--ink2)" if muted else "var(--ink)"
    bd = "2px solid var(--focus)" if open_ else "1px solid var(--line2)"
    return (f'<label style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12px; font-weight: 600; color: var(--ink2)">{label}</span>'
            f'<span style="min-height: 48px; box-sizing: border-box; border: {bd}; border-radius: 12px; padding: 0 10px 0 14px; display: flex; align-items: center; gap: 8px; font-size: 15px; background: var(--surf); color: {col}">'
            f'<span style="flex: 1">{value}</span><span style="color: var(--ink2)">{ic("chev", 18)}</span></span></label>')


def buttons():
    return (f'<div style="display: flex; gap: 10px"><div style="flex: 1">{btn("취소", "secondary")}</div><div style="flex: 1">{btn("만들기")}</div></div>')


def bg_overview():
    rows = "".join(f'<div style="min-height: 52px; display: flex; align-items: center; gap: 12px; border-bottom: 1px solid var(--line); font-size: 15px; font-weight: 600">'
                   f'<span style="color: var(--ink2)">{ic(i, 20)}</span>{t}</div>' for i, t in (("pen", "원고"), ("person", "인물"), ("flag", "국가"), ("shield", "세력"), ("pin", "장소")))
    return topbar("유리등 항로", menu=True, serif=True) + f'<div style="padding: 0 16px">{rows}</div>'


def bg_faction():
    rows = "".join(f'<div style="min-height: 52px; display: flex; align-items: center; gap: 12px; border-bottom: 1px solid var(--line); font-size: 15px; font-weight: 600">'
                   f'<span style="color: var(--ink2)">{ic("shield", 20)}</span>{t}</div>' for t in ("등불조합", "밀수선단"))
    return (topbar("세력 2", back="개요", serif=True)
            + f'<div style="padding: 0 16px"><div style="font-size: 13px; font-weight: 700; padding: 8px 0 4px; display: flex; gap: 6px; align-items: center"><span style="color: var(--ink2)">{ic("flag", 14)}</span>북해 연합</div>{rows}</div>')


# ───────── 1 · 새 문서 시트 ─────────
KINDS = ["장", "인물", "국가", "세력", "장소", "용어"]


def n_sheet_person():
    inner = (capsule(KINDS, "인물") + field("이름", "서윤", focused=True) + field("한 줄 설명 (선택)", placeholder="예: 견습 항해사")
             + dropfield("소속 (선택)", "북해 연합 › 등불조합") + buttons())
    return screen(bg_overview() + sheet("새 문서", inner))


def n_affil_open():
    def opt(icon, t, sub, indent=0, sel=False):
        bg = "background: var(--tVio);" if sel else ""
        return (f'<div style="min-height: 48px; display: flex; align-items: center; gap: 10px; padding: 0 14px 0 {14 + indent}px; font-size: 15px; {bg}">'
                f'<span style="color: var(--ink2); display: inline-flex">{ic(icon, 18)}</span><span style="flex: 1">{t}</span>'
                f'<span style="font-size: 12px; color: var(--ink2)">{sub}</span>{ic("check", 18) if sel else ""}</div>')
    lst = (f'<div style="position: absolute; left: 20px; right: 20px; bottom: 150px; z-index: 6; background: var(--surf); border-radius: 12px; padding: 6px 0; '
           f'box-shadow: 0 6px 20px rgba(0,0,0,.18), 0 0 0 1px var(--line)">'
           + opt("x", "없음", "")
           + f'<div style="font-size: 11px; font-weight: 700; color: var(--ink2); padding: 8px 14px 2px">국가 › 그 나라의 세력</div>'
           + opt("flag", "북해 연합", "국가") + opt("shield", "등불조합", "세력", 22, True) + opt("shield", "밀수선단", "세력", 22)
           + opt("flag", "소금 공국", "국가")
           + f'<div style="font-size: 11px; font-weight: 700; color: var(--ink2); padding: 8px 14px 2px">나라에 속하지 않은 세력(국가급)</div>'
           + opt("shield", "떠돌이 상단", "세력") + '</div>')
    inner = (capsule(KINDS, "인물") + field("이름", "서윤") + field("한 줄 설명 (선택)", placeholder="예: 견습 항해사")
             + dropfield("소속 (선택)", "북해 연합 › 등불조합", open_=True) + buttons())
    return screen(bg_overview() + sheet("새 문서", inner) + lst)


def n_faction():
    inner = (field("이름", "안개 수로단", focused=True) + field("한 줄 설명 (선택)", placeholder="예: 안개 속 항로를 파는 사람들")
             + dropfield("속한 국가 (선택)", "북해 연합") + note_inline("비워 두면 국가급 세력 — 분류 페이지 1단에 놓인다.") + buttons())
    return screen(bg_faction() + sheet("새 세력", inner))


def note_inline(t):
    return f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2); margin-top: -8px">{t}</span>'


def n_more():
    m = menu([("person", "종족", None, None), ("file", "사건", None, None), ("plus", "분류 추가", None, None)], "right: 20px; top: 318px; width: 180px")
    inner = (capsule(KINDS + ["그 밖 ▾"], "그 밖 ▾", h=38) + field("이름", "", placeholder="이름") + field("한 줄 설명 (선택)", placeholder="")
             + buttons())
    return screen(bg_overview() + sheet("새 문서", inner) + m
                  + note("사용자 분류(종족 · 사건)가 생기면 캡슐 끝에 「그 밖 ▾」 한 칸. 고르면 그 칸 이름이 「종족 ▾」로 바뀐다.", 12))


# ───────── 2 · 편집: 읽는 모양 그대로 + 글쇠판 위 도구 막대 ─────────
def keyboard(h=250):
    rows = ""
    for n in (10, 9, 9, 6):
        keys = "".join('<span style="flex: 1; height: 38px; border-radius: 6px; background: var(--surf); box-shadow: 0 1px 0 var(--line2)"></span>' for _ in range(n))
        rows += f'<div style="display: flex; gap: 5px; padding: 0 {4 + (10 - n) * 8}px">{keys}</div>'
    return (f'<div style="flex: none; height: {h}px; background: var(--sc2); padding: 10px 4px; display: flex; flex-direction: column; gap: 10px; box-sizing: border-box; position: relative">'
            f'{rows}<span style="position: absolute; right: 10px; bottom: 6px; font-size: 10px; color: var(--ink2)">시스템 글쇠판</span></div>')


def tbtn(icon, label, on=False):
    st = "background: var(--tVio); color: var(--aVio);" if on else "color: var(--ink);"
    return (f'<span style="min-width: 48px; height: 44px; padding: 0 8px; border-radius: 12px; display: inline-flex; align-items: center; justify-content: center; gap: 4px; font-size: 12px; font-weight: 600; {st}">'
            f'{ic(icon, 20)}{label}</span>')


def toolbar(on=None):
    items = [("plus", "블록"), ("link", "링크"), ("fnote", "각주"), ("swap", "바꾸기")]
    b = "".join(tbtn(i, l, on == l) for i, l in items)
    return (f'<div style="flex: none; height: 52px; display: flex; align-items: center; gap: 2px; padding: 0 6px; background: var(--surf); border-top: 1px solid var(--line2)">'
            f'{b}<span style="flex: 1"></span>{tbtn("kbdown", "")}</div>')


def doc_top(edit=True):
    pen = ("edit", "편집 끝내기", None)
    bar = topbar("하늬", back=" ", sub="위키 · 인물", right=(pen, ("morev", "문서 메뉴", None)), serif=True)
    if edit:
        bar = bar.replace(ic("edit", 22), f'<span style="color: var(--aVio); display: inline-flex">{ic("edit", 22)}</span>')
    return bar


def head_card():
    """편집 모드의 머리 + 인포박스: 읽기 모양 그대로 접어 두고, 누르면 아래 시트에서 고친다."""
    return (f'<div style="border: 1px solid var(--line); border-top: 2px solid var(--aGoldLine); border-radius: 12px; padding: 10px 12px; display: flex; gap: 10px; align-items: center; background: var(--surf)">'
            f'<span style="width: 40px; height: 40px; border-radius: 999px; border: 1.5px solid var(--ink); display: inline-flex; align-items: center; justify-content: center; font: 600 17px/1 {SERIF}">하</span>'
            f'<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px"><b style="font: 700 17px/1.2 {SERIF}">하늬</b>'
            f'<span style="font-size: 12px; color: var(--ink2)">견습 항해사 · 소속 등불조합 · 인포박스 3</span></span>'
            f'<span style="font-size: 12px; font-weight: 600; color: var(--aVio); display: inline-flex; align-items: center; gap: 4px">{ic("edit", 16)}머리 · 인포박스</span></div>')


def h_block(no, t, level=1):
    if level == 1:
        return (f'<div style="display: flex; gap: 8px; align-items: baseline; padding-bottom: 4px; border-bottom: 1px solid var(--line)">'
                f'<b style="font: 700 20px/1.3 {SERIF}">{no}.</b><b style="font: 700 20px/1.3 {SERIF}">{t}</b></div>')
    return f'<div style="display: flex; gap: 8px; align-items: baseline"><b style="font: 700 16px/1.3 {SERIF}; color: var(--ink2)">{no}</b><b style="font: 700 16px/1.3 {SERIF}">{t}</b></div>'


def p_block(html, focus=False, dots=False):
    st = "box-shadow: 0 0 0 1.5px var(--aVio); border-radius: 10px; padding: 6px 8px; margin: 0 -8px;" if focus else ""
    d = (f'<span style="position: absolute; right: -6px; top: 2px; width: 32px; height: 32px; border-radius: 999px; background: var(--surf); box-shadow: 0 0 0 1px var(--line2); '
         f'display: inline-flex; align-items: center; justify-content: center; color: var(--ink2)">{ic("morev", 18, 2.4)}</span>') if dots else ""
    pad = "padding-right: 30px;" if dots else ""
    return f'<div style="position: relative; font-size: 15px; line-height: 1.7; {st} {pad}">{html}{d}</div>'


def edit_screen(body_html, tb_on=None, popup="", extra_top="", align="flex-end"):
    body = (doc_top()
            + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; justify-content: {align}">{body_html}</div>'
            + popup + toolbar(tb_on) + keyboard() + extra_top)
    return screen(body)


def e_first():
    body = (head_card() + h_block(1, "개요")
            + p_block(f'등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.{caret()}', focus=True, dots=True))
    return edit_screen(f'<div style="display: flex; flex-direction: column; gap: 14px; flex: 1">{body}</div>')


def e_link():
    sugg = "".join(
        f'<div style="min-height: 44px; display: flex; align-items: center; gap: 10px; padding: 0 12px; font-size: 14px; {"background: var(--tVio);" if i == 0 else ""}">'
        f'<span style="color: var(--ink2); display: inline-flex">{ic(icn, 18)}</span><b style="font-weight: 600">{t}</b><span style="font-size: 12px; color: var(--ink2)">{k}</span></div>'
        for i, (icn, t, k) in enumerate((("pin", "북항", "장소"), ("flag", "북해 연합", "국가"))))
    sugg += (f'<div style="min-height: 44px; display: flex; align-items: center; gap: 10px; padding: 0 12px; font-size: 14px; color: var(--aVio); border-top: 1px solid var(--line)">'
             f'{ic("plus", 18)}「북」 새 문서로 만들기</div>')
    pop = (f'<div style="flex: none; margin: 0 8px 6px; background: var(--surf); border-radius: 12px; box-shadow: 0 4px 16px rgba(0,0,0,.14), 0 0 0 1px var(--line); overflow: hidden">'
           f'<div style="font-size: 11px; font-weight: 700; color: var(--ink2); padding: 8px 12px 2px">링크할 문서 · 「북」</div>{sugg}</div>')
    body = (h_block(1, "개요")
            + p_block('등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.')
            + h_block(2, "이야기")
            + p_block(f'<span style="background: var(--tVio); border-radius: 3px">[[북{caret()}</span>에서 자라 열넷에 {lk("등불조합")}에 들어갔다.', focus=True))
    return edit_screen(body, "링크", pop)


def e_note():
    pop = (f'<div style="flex: none; margin: 0 8px 6px; background: var(--surf); border-radius: 12px; box-shadow: 0 4px 16px rgba(0,0,0,.14), 0 0 0 1px var(--line); padding: 10px 12px; display: flex; flex-direction: column; gap: 8px">'
           f'<div style="display: flex; align-items: center; gap: 8px"><b style="font-size: 13px">각주 1</b><span style="font-size: 12px; color: var(--ink2)">커서 자리에 [1]을 넣었어요</span></div>'
           f'<div style="display: flex; gap: 8px; align-items: center"><span style="flex: 1; min-height: 44px; border: 2px solid var(--focus); border-radius: 10px; padding: 0 12px; display: flex; align-items: center; font-size: 14px">'
           f'어머니의 목소리가 잔향으로 들린다는 것은{caret()}</span>'
           f'<span style="height: 44px; padding: 0 14px; border-radius: 999px; background: var(--ink); color: var(--surf); display: inline-flex; align-items: center; font-size: 14px; font-weight: 600">넣기</span></div></div>')
    body = (h_block(2, "이야기")
            + p_block(f'북항에서 자라 열넷에 {lk("등불조합")}에 들어갔다.')
            + h_block("2.1", "어머니", 2)
            + p_block(f'어머니가 {lk("안개해")}에서 사라진 뒤로 {lk("유리등")}을 혼자 지킨다.{sup(1, True)}', focus=True))
    return edit_screen(body, "각주", pop)


# ───────── 3 · 블록 · 임베드 ─────────
def block_sheet():
    def tile(icon, t, sub):
        return (f'<div style="display: flex; flex-direction: column; gap: 6px; padding: 12px; border: 1px solid var(--line); border-radius: 14px; background: var(--bg)">'
                f'<span style="color: var(--ink); display: inline-flex">{ic(icon, 22)}</span><b style="font-size: 14px">{t}</b><span style="font-size: 11px; line-height: 1.4; color: var(--ink2)">{sub}</span></div>')
    tiles = (tile("para", "문단", "글") + tile("h1", "섹션 제목", "1. 2. 번호, 접기")
             + tile("h2", "소제목", "섹션 안 2.1") + tile("image", "이미지", "사진 · 캡션")
             + tile("nodes", "노드", "관계도 한 부분"))
    return (f'<div style="flex: none; height: 302px; box-sizing: border-box; background: var(--surf); border-top: 1px solid var(--line2); padding: 14px 16px; display: flex; flex-direction: column; gap: 12px">'
            f'<div style="display: flex; align-items: center"><b style="flex: 1; font-size: 15px">커서 아래에 넣기</b><span style="color: var(--ink2)">{ic("x", 20)}</span></div>'
            f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">{tiles}</div></div>')


def b_add():
    body = (head_card() + h_block(1, "개요") + p_block(f'등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.{caret()}', focus=True))
    scr = (doc_top()
           + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; justify-content: flex-start">{body}</div>'
           + toolbar("블록") + block_sheet())
    return screen(scr)


def img_block(edit=False):
    cap = (f'<span style="min-height: 36px; border-bottom: 1px solid var(--focus); display: flex; align-items: center; font-size: 13px; color: var(--ink)">여름별에서 본 북항 등대{caret()}</span>'
           if edit else '<span style="font-size: 12px; color: var(--ink2); text-align: center">여름별에서 본 북항 등대</span>')
    sel = "box-shadow: 0 0 0 1.5px var(--aVio); border-radius: 12px; padding: 6px; margin: 0 -6px;" if edit else ""
    d = (f'<span style="position: absolute; right: 4px; top: 4px; width: 32px; height: 32px; border-radius: 999px; background: var(--surf); box-shadow: 0 0 0 1px var(--line2); '
         f'display: inline-flex; align-items: center; justify-content: center; color: var(--ink2)">{ic("morev", 18, 2.4)}</span>') if edit else ""
    return (f'<figure style="position: relative; margin: 0; display: flex; flex-direction: column; gap: 6px; {sel}">'
            f'<span style="border-radius: 10px; overflow: hidden; display: block">{photo(VB_WIDE, 346 if not edit else 334, 190 if not edit else 184)}</span>{cap}{d}</figure>')


def b_image():
    body = (head_card() + h_block(1, "개요") + p_block('등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.') + img_block(True))
    return edit_screen(body, align="flex-start")


def mini_map(w=346, h=170, focus="하늬"):
    nodes = {"하늬": (w // 2 - 32, 66), "무진": (18, 16), "등불조합": (w - 106, 14), "유리등": (w - 96, 120), "안개해": (24, 124)}
    edges = [("하늬", "무진", "스승"), ("하늬", "등불조합", "소속"), ("하늬", "유리등", "지킴"), ("하늬", "안개해", "어머니")]
    cx = lambda n: (nodes[n][0] + 36, nodes[n][1] + 16)
    lines = "".join(f'<line x1="{cx(a)[0]}" y1="{cx(a)[1]}" x2="{cx(b)[0]}" y2="{cx(b)[1]}" stroke="var(--line2)" stroke-width="1.5"/>' for a, b, _ in edges)
    labels = "".join(
        f'<span style="position: absolute; left: {(cx(a)[0] + cx(b)[0]) // 2 - 16}px; top: {(cx(a)[1] + cx(b)[1]) // 2 - 9}px; font-size: 10px; color: var(--aInd); background: var(--surf); padding: 0 3px">{t}</span>'
        for a, b, t in edges)
    boxes = "".join(
        f'<span style="position: absolute; left: {x}px; top: {y}px; min-width: 72px; height: 32px; box-sizing: border-box; padding: 0 10px; border-radius: 10px; '
        f'display: inline-flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600; background: var(--surf); '
        f'{"border: 1.5px solid var(--aVio);" if n == focus else "border: 1px solid var(--line2);"}">{n}</span>'
        for n, (x, y) in nodes.items())
    return (f'<div style="width: {w}px; border-radius: 12px; background: var(--bg); border: 1px solid var(--line); overflow: hidden">'
            f'<div style="position: relative; height: {h}px"><svg width="{w}" height="{h}" style="position: absolute; inset: 0">{lines}</svg>{labels}{boxes}</div>'
            f'<div style="height: 28px; border-top: 1px solid var(--line); display: flex; align-items: center; justify-content: flex-end; gap: 4px; padding: 0 10px; font-size: 11px; color: var(--ink2)">노드 화면에서 열기 {ic("chevr", 12)}</div></div>')


def b_node():
    pick = (f'<div style="flex: none; height: 302px; box-sizing: border-box; background: var(--surf); border-top: 1px solid var(--line2); padding: 14px 16px; display: flex; flex-direction: column; gap: 12px">'
            f'<div style="display: flex; align-items: center"><b style="flex: 1; font-size: 15px">노드 넣기</b><span style="color: var(--ink2)">{ic("x", 20)}</span></div>'
            f'<div style="display: flex; flex-direction: column; gap: 8px; font-size: 14px">'
            f'<div style="min-height: 48px; border-radius: 12px; padding: 0 12px; display: flex; align-items: center; gap: 10px; background: var(--tVio)"><span style="color: var(--aVio)">{ic("check", 18)}</span><span style="flex: 1"><b>이 문서 둘레</b> · 하늬와 바로 이은 노드</span></div>'
            f'<div style="min-height: 48px; border-radius: 12px; padding: 0 12px; display: flex; align-items: center; gap: 10px; border: 1px solid var(--line)"><span style="color: var(--ink2)">{ic("search", 18)}</span><span style="flex: 1">다른 노드 둘레 고르기</span></div>'
            f'<div style="min-height: 48px; border-radius: 12px; padding: 0 12px; display: flex; align-items: center; gap: 10px; border: 1px solid var(--line)"><span style="color: var(--ink2)">{ic("map", 18)}</span><span style="flex: 1">노드 화면에서 보이는 범위 그대로</span></div>'
            f'</div><span style="font-size: 12px; color: var(--ink2)">넣은 뒤 노드가 바뀌면 문서 안 그림도 따라 바뀐다(복사본이 아니라 창).</span></div>')
    body = (h_block(2, "이야기")
            + p_block(f'북항에서 자라 열넷에 {lk("등불조합")}에 들어갔다.')
            + h_block("2.1", "어머니", 2) + p_block(f'어머니가 {lk("안개해")}에서 사라진 뒤로 {lk("유리등")}을 혼자 지킨다.{sup(1)}')
            + f'<div style="box-shadow: 0 0 0 1.5px var(--aVio); border-radius: 12px; padding: 6px; margin: 0 -6px">{mini_map(334, 160)}</div>')
    scr = (doc_top()
           + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px; justify-content: flex-end">{body}</div>'
           + toolbar("블록") + pick)
    return screen(scr)


def r_result():
    info = "".join(f'<div style="display: flex; gap: 10px; padding: 6px 0; border-top: 1px solid var(--line); font-size: 13px"><span style="width: 44px; color: var(--ink2)">{k}</span><span>{v}</span></div>'
                   for k, v in (("나이", "17"), ("배", "등대선 「여름별」"), ("고향", lk("북항"))))
    body = (f'<div style="display: flex; flex-direction: column; gap: 2px"><b style="font: 700 24px/1.25 {SERIF}">하늬</b><span style="font-size: 14px; color: var(--ink2)">견습 항해사 · 소속 {lk("등불조합")}</span></div>'
            + f'<div style="border: 1px solid var(--line); border-top: 2px solid var(--aGoldLine); border-radius: 12px; padding: 2px 12px">{info}</div>'
            + h_block(1, "개요") + p_block("등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.") + img_block()
            + h_block(2, "이야기") + p_block(f'{lk("북항")}에서 자라 열넷에 {lk("등불조합")}에 들어갔다.')
            + h_block("2.1", "어머니", 2) + p_block(f'어머니가 {lk("안개해")}에서 사라진 뒤로 {lk("유리등")}을 혼자 지킨다.{sup(1)}')
            + mini_map(346, 160))
    scr = (topbar("하늬", back=" ", sub="위키 · 인물", right=(("edit", "편집", None), ("morev", "문서 메뉴", None)), serif=True)
           + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 12px">{body}</div>')
    return screen(scr, h=1180)


# ───────── 4 · 블록 다루기 ─────────
REST = (lambda: p_block(f'{lk("북항")}에서 자라 열넷에 {lk("등불조합")}에 들어갔다.') + h_block("2.1", "어머니", 2)
        + p_block(f'어머니가 {lk("안개해")}에서 사라진 뒤로 {lk("유리등")}을 혼자 지킨다.{sup(1)}'))


def m_menu():
    m = menu([("swap", "바꾸기 · 문단 ↔ 소제목", None, None), ("up", "위로 옮기기", None, None), ("down", "아래로 옮기기", None, None),
              ("plus", "아래에 블록 넣기", None, None), ("x", "지우기", ERR, ERR)], "right: 14px; top: 300px; width: 240px")
    body = (head_card() + h_block(1, "개요") + p_block('등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.', focus=True, dots=True)
            + img_block() + h_block(2, "이야기") + REST())
    scr = (doc_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px">{body}</div>' + m)
    return screen(scr)


def m_drag():
    lifted = (f'<div style="position: absolute; left: 22px; right: 22px; top: 112px; z-index: 3; padding: 10px 12px; background: var(--surf); border-radius: 14px; '
              f'box-shadow: 0 10px 24px rgba(0,0,0,.22), 0 0 0 1px var(--line); transform: rotate(-1deg); display: flex; flex-direction: column; gap: 6px">'
              f'{h_block(2, "이야기")}<span style="font-size: 13px; color: var(--ink2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis">북항에서 자라 열넷에 등불조합에 들어갔다. …</span>'
              f'<span style="align-self: flex-start; font-size: 11px; font-weight: 700; color: var(--aVio); background: var(--tVio); border-radius: 999px; padding: 3px 8px">섹션 통째로 · 아래 블록 3개 함께</span></div>')
    drop = '<div aria-hidden="true" style="height: 3px; border-radius: 3px; background: var(--aVio)"></div>'
    body = (drop + h_block(1, "개요") + p_block('등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.') + img_block()
            + '<div style="flex: none; height: 150px; border: 1.5px dashed var(--line2); border-radius: 14px; opacity: .6"></div>'
            + h_block(3, "항로") + p_block(f'열일곱 봄, {lk("여름별")}이 처음으로 안개 띠를 넘는다.'))
    scr = (doc_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px">{body}</div>' + lifted
           + note("길게 누르면 들리고(짧은 진동) 보라 선 자리에 놓는다. 섹션 제목을 들면 그 아래 블록(다음 같은 단계 제목 전까지)이 함께 옮겨지고, 섹션 사이에만 놓인다. 문단 · 이미지 · 노드는 하나씩, 다른 섹션 안으로도.", 690))
    return screen(scr)


def m_swipe():
    acts = (f'<div style="position: absolute; right: 0; top: 0; bottom: 0; display: flex">'
            f'<span style="width: 72px; display: inline-flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; background: var(--ink); color: var(--surf); font-size: 12px; font-weight: 600">{ic("edit", 20)}수정</span>'
            f'<span style="width: 72px; display: inline-flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; background: {ERR}; color: #fff; font-size: 12px; font-weight: 600; border-radius: 0 12px 12px 0">{ic("x", 20)}지우기</span></div>')
    slid = (f'<div style="position: relative; border-radius: 12px; overflow: hidden; background: var(--sc)">{acts}'
            f'<div style="position: relative; transform: translateX(-144px); background: var(--bg)">{img_block()}</div></div>')
    body = h_block(1, "개요") + p_block('등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.') + slid + h_block(2, "이야기") + REST()
    scr = (doc_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px">{body}</div>')
    return screen(scr)


def m_confirm():
    dlg = (f'<div style="position: absolute; inset: 0; z-index: 5; background: rgba(0,0,0,.36); display: flex; align-items: center; justify-content: center">'
           f'<div style="width: 312px; background: var(--surf); border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 14px">'
           f'<b style="font-size: 20px">이미지를 지울까요?</b>'
           f'<div style="display: flex; gap: 10px; align-items: center"><span style="border-radius: 8px; overflow: hidden; display: inline-flex">{photo(VB_WIDE, 96, 54)}</span>'
           f'<span style="font-size: 13px; color: var(--ink2)">여름별에서 본 북항 등대</span></div>'
           f'<span style="font-size: 14px; line-height: 1.5; color: var(--ink2)">지우면 되돌릴 수 없어요. 다른 곳에서 쓰지 않는 사진 파일은 프로젝트에서도 지워져요.</span>'
           f'<div style="display: flex; justify-content: flex-end; gap: 8px"><span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 600">취소</span>'
           f'<span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 700; color: {ERR}">지우기</span></div></div></div>')
    body = h_block(1, "개요") + p_block('등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.') + img_block() + h_block(2, "이야기") + REST()
    scr = (doc_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 12px; display: flex; flex-direction: column; gap: 14px">{body}</div>' + dlg)
    return screen(scr)


# ───────── 보드 ─────────
def frame(label, f):
    return f'<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 12px; font-weight: 700; color: var(--ink2)">{label}</span>{f()}</div>'


def part(no, name, lead, ask, frames, extra=""):
    head = (f'<div style="display: flex; flex-direction: column; gap: 6px"><b style="font: 700 22px/1.3 {SERIF}">{no} · {name}</b>'
            f'<span style="font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">{lead}</span>'
            f'<span style="align-self: flex-start; font-size: 14px; line-height: 1.5; padding: 8px 12px; border-radius: 10px; background: var(--tVio); color: var(--ink); max-width: 1560px"><b>확인해 주실 것</b> — {ask}</span></div>')
    body = (f'<div style="display: flex; gap: 32px; align-items: flex-start">{"".join(frame(l, f) for l, f in frames)}</div>' if frames else "") + extra
    return f'<section style="display: flex; flex-direction: column; gap: 18px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">{head}{body}</section>'


MODEL = [
    ("지금", "섹션 = 제목 + 평문 본문 한 덩어리. 섹션 통째로만 위 · 아래로 옮김. 그림은 맨 위 프로필 하나."),
    ("2안", "본문 = <b>블록 목록</b>: 섹션 제목(1. 2.) · 소제목(2.1) · 문단 · 이미지 · 노드. 섹션은 「섹션 제목 블록 + 다음 섹션 제목 전까지의 블록」으로 읽는다(따로 묶는 상자 없음)."),
    ("옛 문서 옮기기", "섹션 제목 → 섹션 제목 블록, 본문 → 빈 줄마다 문단 블록. 접힘 상태는 섹션 제목 블록에. 각주 · 관계 · 인포박스는 그대로."),
    ("링크 저장", "본문 링크는 겉으로 이름을 보이되 안에는 문서 id를 함께 적는다 → 이름을 바꿔도 끊기지 않음(시안 14의 E). 글자를 골라 둔 채 링크를 넣으면 고른 글자가 「보이는 글」(J)."),
    ("이미지", "사진 고르기 → 앱 안에서 자르기(프로필 · 표지와 같은 화면) → 잘린 결과만 프로젝트 media/에. 캡션 한 줄."),
    ("노드", "노드 지도의 한 부분을 보여 주는 창(읽기 전용). 범위 = 이 문서 둘레 / 다른 노드 둘레 / 노드 화면에서 보던 범위. 누르면 노드 탭이 그 자리로 열린다."),
    ("범위 문서", "「세부 = 인포박스 + 섹션 + 각주 + 관계」 → 「… + 블록 본문(이미지 · 노드 포함)」. 이 시안이 확정되면 docs/00-scope.md · 파일 형식(03)을 고친다."),
]


def model_table():
    rows = "".join(f'<tr><td style="padding: 10px 12px; border-top: 1px solid var(--line); font-weight: 700; white-space: nowrap; vertical-align: top; width: 140px">{k}</td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6">{v}</td></tr>' for k, v in MODEL)
    return f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1600px">{rows}</table>'


PARTS = [
    ("1", "새 문서 — 시트 하나, 긴 캡슐, 소속 위계",
     "확정 시안(화면 구조 · 과업 흐름)의 시트로 되돌린다: 맨 위 긴 캡슐(장 · 인물 · 국가 · 세력 · 장소 · 용어) → 이름 → 한 줄 설명(선택) → 소속. 위키 목록의 「+」 대화상자는 없애고 어디서 누르든 이 시트(분류 페이지 · 위키 목록 칩에서 누르면 캡슐 없이 그 분류로). "
     "소속은 지정하신 위계대로 — 1단 국가(또는 나라에 속하지 않은 국가급 세력), 2단 그 나라의 세력. 인물은 「국가 › 세력」 중에서, 세력은 「속한 국가」만, 국가는 소속 칸 없음(늘 1단). 편집 모드의 소속 칸도 같은 목록이라 국가를 세력 아래에 넣는 식의 거꾸로 된 위계는 고를 수 없다.",
     "① 캡슐 모양 · 칸 순서, ② 소속 목록의 묶음, ③ 세력의 「속한 국가」, ④ 사용자 분류를 「그 밖 ▾」 한 칸에 모으기(캡슐은 칸이 많아지면 읽기 힘들어 일곱 칸까지). 장소 · 용어도 소속(예: 장소 → 국가)을 둘지 — 지금 시안은 두지 않음.",
     [("① 개요의 + · 인물", n_sheet_person), ("② 소속 고르기(국가 › 세력)", n_affil_open), ("③ 세력 분류 페이지의 + · 속한 국가", n_faction), ("④ 사용자 분류가 있을 때", n_more)]),
    ("2", "편집 — 읽는 모양 그대로, 글쇠판 위 도구 막대",
     "연필을 눌러도 문서가 입력칸 더미로 바뀌지 않는다. 머리(프로필 · 제목 · 한 줄 설명 · 태그 · 소속)와 인포박스는 한 장의 카드로 접혀 「머리 · 인포박스」를 누르면 아래 시트에서 고치고, 본문은 블록을 누른 자리에 바로 커서가 들어간다. "
     "글쇠판이 뜨면 그 바로 위에 도구 막대가 붙는다: 블록 넣기 · 링크 · 각주 · 바꾸기(문단 ↔ 소제목) · 글쇠판 내리기. 링크는 버튼 또는 [[를 치면 막대 위에 문서 후보가 뜨고(없으면 그 이름으로 새 문서), 편집 중에도 기호 대신 남보라 밑줄로 보인다. "
     "각주는 커서 자리에 번호를 넣고 막대 위 칸에서 바로 내용을 쓴다 — 맨 아래로 내려가지 않는다.",
     "① 머리 · 인포박스를 카드로 접고 시트에서 고치기, ② 도구 막대 다섯(블록 · 링크 · 각주 · 바꾸기 · 내리기)과 순서, ③ [[ 자동 후보 + 「새 문서로 만들기」, ④ 각주를 그 자리에서 쓰기.",
     [("① 편집 첫 화면 · 블록을 누름", e_first), ("② 링크 — [[ 또는 버튼", e_link), ("③ 각주 — 그 자리에서", e_note)]),
    ("3", "블록 — 섹션 안에 이미지 · 노드를 끼워 넣기",
     "도구 막대의 「블록」(또는 블록 ⋮ › 아래에 블록 넣기)으로 커서 아래에 넣는다: 문단 · 섹션 제목 · 소제목 · 이미지 · 노드. 시트는 글쇠판 자리에 열려 화면이 튀지 않는다. "
     "이미지는 자르기 뒤 캡션, 노드는 「이 문서 둘레」처럼 범위를 골라 관계도 한 부분을 창으로 보여 준다(누르면 노드 탭).",
     "① 블록 종류 다섯(표 · 인용 · 목록은 넣지 않음), ② 이미지 캡션 한 줄, ③ 노드 창의 범위 셋과 「노드가 바뀌면 따라 바뀜」, ④ 읽기 화면의 모양(소제목 2.1 · 이미지 · 노드 창).",
     [("① 블록 넣기", b_add), ("② 이미지 블록 · 캡션", b_image), ("③ 노드 블록 · 범위 고르기", b_node), ("④ 읽기 모드 결과(길게)", r_result)]),
    ("4", "블록 옮기기 · 지우기 — 원고 블록과 같은 규칙(시안 12 가)",
     "누르면 ⋮(바꾸기 · 위로 · 아래로 · 아래에 블록 넣기 · 지우기), 길게 눌러 끌어 옮기기, 왼쪽으로 밀면 수정 · 지우기, 지우기는 늘 확인. 섹션 제목을 들면 섹션 통째로, 문단 · 이미지 · 노드는 하나씩 다른 섹션으로도 옮긴다. "
     "인포박스 행 · 각주 · 관계의 휴지통도 같은 확인 창을 쓴다(시안 14의 G).",
     "① ⋮ 메뉴 다섯, ② 섹션 제목을 들면 섹션 통째로, ③ 이미지 지울 때 쓰지 않는 사진 파일도 지우기.",
     [("① 누르면 ⋮", m_menu), ("② 길게 눌러 끌기 · 섹션 통째로", m_drag), ("③ 왼쪽으로 밀기", m_swipe), ("④ 지우기 확인", m_confirm)]),
]


def build():
    W = 1762
    H = 5320
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 보라 테 = 지금 고치는 블록, 보라 막대 = 글쇠판 위 도구 막대에서 켜진 것. 확인해 주실 것은 보라 띠에.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">사용자 2026-12-08 (시안 14를 보고): 「원래 긴 캡슐이 있었지 않나?」 · 「새 문서 팝업 모양이 왜 두 종류지? 일관성 있게 통일」 · 「위계 순서를 지정해 줬을 건데」 · 「각주는 툴바가 키보드 위에 붙어서 나타나는 형태로, 다른 입력 편의 기능도」 · 「이미지나 노드를 중간에 첨부(임베드)하는 게 사실상 불가능」 → 「임베드까지 전부」.
  참고안 research/wiki-blocks.md. 블록 동작은 원고 블록(시안 12 2차 가)과 같게 맞췄다. 예시 문서는 「하늬」.</p></div>
  {"".join(part(*p) for p in PARTS)}
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">5 · 문서 구조 · 저장 형식에서 바뀌는 것</b>{model_table()}
  </section>
</div>
</div>"""
    logic = ("    const X = d ? " + json.dumps(DX | CD) + " : " + json.dumps(LX | CL) + ";\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';' };")
    write(OUT, NAME, page(TITLE, W, H, body, logic))
    return NAME, (W, H)


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    print(json.dumps(dict([build()]), ensure_ascii=False))
