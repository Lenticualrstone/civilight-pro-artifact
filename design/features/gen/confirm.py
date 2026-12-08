"""12 · 확인할 것 넷 (확인 대기) — 선반 표지 따로 맞추기 · 즐겨찾기 별 · ⋮ 메뉴 · 다크의 링크 누름 면.

사용자 2026-12-08(0.1.2.0 에뮬레이터 화면을 보고): 표지 비율은 「따로 지정 가능하게」, 고정 별은 「시안에 있는데 왜 안 만들었지?」,
메뉴는 「길게 누르기 말고 점 3개 버튼을 눌러 팝업으로 — 블록 편집도 마찬가지」, 다크 누름 면은 「시안에서 안 보여서 모르겠다」.
→ 「일단 내가 확인해 줘야 하는 것만 시안으로」.
2차(사용자 답): 표지는 안(16:9)을 정하면 밖(3:4)이 이어서 자동 · 즐겨찾기는 ⋮(세부) 메뉴에서, 세부 페이지엔 별 표시,
사이드 패널은 「즐겨찾기」 탭 하나 · 블록은 누르면 ⋮ + 길게 눌러 끌어 옮기기 + 왼쪽으로 밀면 수정/지우기 + 지우기 확인 · 다크 누름 면은 「조금 진하게」.
색은 시안 10 「나」, 서재는 시안 11 「가」를 바탕으로 한다. 참고안: research/confirm-12.md
실행: design/features 에서 `python3 gen/confirm.py project`
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, seg, screen, card, topbar, block  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX, star, orb, meta  # noqa: E402
from home import cover as icon_cover, P, CL, CD, PLAN_NA, wordmark, iconbtns, TOOLS, section_head  # noqa: E402

# 세로 점 셋(⋮): 안드로이드의 MoreVert 모양.
IC.setdefault("morev", '<circle cx="12" cy="5" r=".9"/><circle cx="12" cy="12" r=".9"/><circle cx="12" cy="19" r=".9"/>')

FILL = ' style="fill: currentColor"'  # 채운 별(켜짐)

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/Confirm.dc.html"
TITLE = "12 · 확인할 것 넷 · 답 반영 3차 · 선반 표지 · 즐겨찾기 · 블록 동작 · 다크 누름 면 (확인 대기)"


# ───────── 사진 대신 쓰는 그림(16:9 바다 · 등대). 등대가 왼쪽 1/3에 있어 가운데 3:4 자동 자르기에서 빠진다 ─────────
def photo(vb, w, h):
    return (f'<svg width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" style="display: block">'
            '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6F7688"/><stop offset="1" stop-color="#B9BCC6"/></linearGradient></defs>'
            '<rect width="160" height="90" fill="url(#sky)"/><circle cx="124" cy="22" r="6" fill="#E6E4DE"/>'
            '<path d="M0 60 L18 52 L34 55 L52 50 L66 56 L160 58 L160 90 L0 90Z" fill="#3E4553"/>'
            '<rect y="60" width="160" height="30" fill="#4C5566"/><path d="M0 70h160M0 78h160" stroke="#5D6677" stroke-width=".6"/>'
            '<path d="M44 56 L46.5 30 L51.5 30 L54 56Z" fill="#E7E4DC"/><rect x="45.4" y="40" width="7.2" height="3" fill="#2E3440"/>'
            '<rect x="46" y="25" width="6" height="5" fill="#2E3440"/><rect x="47" y="26" width="4" height="3" fill="#F1E3B8"/><path d="M45.5 25 L49 21 L52.5 25Z" fill="#2E3440"/>'
            '</svg>')


VB_WIDE = "0 0 160 90"
VB_CENTER = "46.25 0 67.5 90"   # 가운데 3:4 자동
VB_MINE = "15 0 67.5 90"        # 등대를 넣어 맞춘 3:4


def photo_cover(vb, w, h):
    return (f'<span style="width: {w}px; height: {h}px; flex: none; box-sizing: border-box; border: 1px solid var(--aGoldLine); border-radius: 6px; padding: 3px; display: inline-flex; box-shadow: 0 1px 2px rgba(0,0,0,.08)">'
            f'<span style="flex: 1; border-radius: 3px; overflow: hidden; display: inline-flex">{photo(vb, w - 8, h - 8)}</span></span>')


def menu(items, style):
    """⋮를 누르면 뜨는 팝업 메뉴(Compose DropdownMenu 모양)."""
    rows = "".join(
        f'<div style="min-height: 48px; display: flex; align-items: center; gap: 12px; padding: 0 16px; font-size: 15px; color: {c or "var(--ink)"}">'
        f'<span style="color: {ic_c or "var(--ink2)"}; display: inline-flex">{ic(i, 20)}</span>{t}</div>'
        for i, t, c, ic_c in items)
    return (f'<div style="position: absolute; z-index: 5; width: 232px; padding: 6px 0; background: var(--surf); border-radius: 12px; '
            f'box-shadow: 0 6px 20px rgba(0,0,0,.18), 0 0 0 1px var(--line); {style}">{rows}</div>')


def more_btn(size=18, label="메뉴"):
    return (f'<span aria-label="{label}" style="width: 32px; height: 32px; flex: none; margin: -6px -8px -6px 0; display: inline-flex; align-items: center; justify-content: center; '
            f'color: var(--ink2)">{ic("morev", size, 2.4)}</span>')


def note(t):
    return f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">{t}</span>'


def fab():
    return (f'<div style="position: absolute; right: 16px; bottom: 20px"><span style="min-height: 56px; border-radius: 18px; padding: 0 20px 0 16px; background: var(--ink); color: var(--surf); '
            f'display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; box-shadow: 0 4px 12px rgba(0,0,0,.18)">{ic("plus", 22)}새 프로젝트</span></div>')


def lib_head():
    return (f'<div style="padding: 14px 8px 4px 20px; display: flex; align-items: center; justify-content: space-between">{wordmark()}<span style="display: flex">{iconbtns(*TOOLS)}</span></div>'
            f'<div style="padding: 0 20px 10px"><h1 style="margin: 0; font: 700 30px/1.2 {SERIF}">서재</h1>{meta("진행 중 3 · 보관 1")}</div>')


def hero(cov, title="유리등 항로", starred=False):
    return card(f"""<div style="display: flex; gap: 16px; align-items: flex-start">{cov}
<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 4px; padding-top: 2px">
<span style="font-size: 12px; font-weight: 700; color: var(--aLil)">이어 쓰기</span>
<span style="display: flex; align-items: center; gap: 6px"><b style="font: 700 20px/1.3 {SERIF}">{title}</b>{star() if starred else ""}</span>
<span style="display: flex; align-items: center; gap: 6px; font-size: 14px; font-weight: 600">{orb()}1장 · 첫 번째 등</span>
{meta("방금 · 원고 1장 · 위키 12")}</div></div>
{btn("이어 쓰기", icon="pen", h=48)}""", 16)


def shelf_item(cov, title, when, starred=False, dots=True, w=104):
    return (f'<div style="width: {w}px; flex: none; display: flex; flex-direction: column; gap: 6px">{cov}'
            f'<span style="display: flex; align-items: center; gap: 4px; font-size: 13px; font-weight: 700"><span style="flex: 1; min-width: 0; display: flex; align-items: center; gap: 4px; white-space: nowrap; overflow: hidden">'
            f'{star(size=13) if starred else ""}<span style="overflow: hidden; text-overflow: ellipsis">{title}</span></span>{more_btn(18, title + " 메뉴") if dots else ""}</span>'
            f'{meta(when)}</div>')


def shelf(items):
    return f'<div style="display: flex; gap: 14px; overflow: hidden; margin-right: -16px">{"".join(items)}</div>'


# ───────── 1 · 선반 표지 따로 맞추기 ─────────
def crop(step):
    """표지 자르기 두 단계. 1 = 안(개요 머리) 16:9, 2 = 이어서 밖(서재 책장) 3:4 — 1에서 고른 자리의 가운데로 틀이 미리 놓인다."""
    W, H = 380, 214
    if step == 1:
        fx, fy, fw, fh = 0, 0, W, H
        mask = f'<div style="position: absolute; inset: 0; box-sizing: border-box; border: 2px solid #fff"></div>'
        title, hint, done = "표지 자르기 · 1/2 넓은 표지 16:9", "개요 머리에 보일 넓은 표지예요. 틀을 끌어 옮기고, 두 손가락으로 확대하세요.", "다음"
    else:
        fh = H
        fw = int(fh * 3 / 4)
        fx = int(W * 15 / 160)
        mask = (f'<div style="position: absolute; inset: 0; background: rgba(0,0,0,.55); clip-path: polygon(0 0, 100% 0, 100% 100%, 0 100%, 0 0, {fx}px 0, {fx}px {fh}px, {fx + fw}px {fh}px, {fx + fw}px 0, {fx}px 0)"></div>'
                f'<div style="position: absolute; left: {fx}px; top: 0; width: {fw}px; height: {fh}px; box-sizing: border-box; border: 2px solid #fff"></div>')
        title, hint, done = "표지 자르기 · 2/2 선반 표지 3:4", "서재 책장에 보일 세로 표지예요. 1에서 고른 자리의 가운데에 미리 놓았어요 — 그대로 두려면 「완료」만 누르세요.", "완료"
    stage = (f'<div style="flex: 1; background: #111; display: flex; align-items: center; justify-content: center">'
             f'<div style="position: relative; width: {W}px; height: {H}px">{photo(VB_WIDE, W, H)}{mask}</div></div>')
    steps = "".join(f'<span style="flex: 1; height: 3px; border-radius: 3px; background: {"var(--aVio)" if k <= step else "var(--line2)"}"></span>' for k in (1, 2))
    ctrl = (f'<div style="flex: none; padding: 16px 20px 28px; background: var(--surf); display: flex; flex-direction: column; gap: 12px">'
            f'<div style="display: flex; gap: 6px">{steps}</div>'
            f'<span style="font-size: 13px; line-height: 1.5; color: var(--ink2)">{hint}</span>'
            f'<div style="display: flex; align-items: center; gap: 12px; font-size: 13px"><span>확대</span><span style="flex: 1; height: 4px; border-radius: 4px; background: var(--line2); position: relative">'
            f'<span style="position: absolute; left: 0; top: 0; bottom: 0; width: 18%; border-radius: 4px; background: var(--aVio)"></span>'
            f'<span style="position: absolute; left: 18%; top: 50%; width: 18px; height: 18px; margin: -9px; border-radius: 999px; background: var(--aVio)"></span></span><span>100%</span></div></div>')
    head = (f'<div style="height: 56px; flex: none; display: flex; align-items: center; gap: 4px; padding: 0 12px 0 6px; background: var(--surf)">'
            f'<span style="width: 44px; height: 44px; display: inline-flex; align-items: center; justify-content: center">{ic("back" if step == 2 else "x", 22)}</span>'
            f'<b style="flex: 1; font-size: 16px">{title}</b><b style="font-size: 15px; color: var(--aVio)">{done}</b></div>')
    return screen(head + stage + ctrl)


def a_result():
    items = [shelf_item(photo_cover(VB_MINE, 104, 138), "유리등 항로", "방금", dots=False),
             shelf_item(icon_cover(P[1], 104, 138), P[1][0], P[1][3], dots=False),
             shelf_item(icon_cover(P[2], 104, 138), P[2][0], P[2][3], dots=False)]
    body = (lib_head() + f'<div style="padding: 0 16px; display: flex; flex-direction: column; gap: 22px">{hero(photo_cover(VB_MINE, 96, 128))}'
            f'<div style="display: flex; flex-direction: column; gap: 12px">{section_head("진행 중", "보관 1")}{shelf(items)}</div></div>' + fab())
    return screen(body)


# ───────── 2 · 즐겨찾기 별 ─────────
def b_library():
    items = [shelf_item(icon_cover(P[1], 104, 138), P[1][0], P[1][3], starred=True),
             shelf_item(photo_cover(VB_MINE, 104, 138), "유리등 항로", "방금"),
             shelf_item(icon_cover(P[2], 104, 138), P[2][0], P[2][3])]
    pop = menu([("star", "즐겨찾기에 추가", None, "var(--aGoldLine)"), ("edit", "이름 · 소개 바꾸기", None, None),
                ("file", "파일로 내보내기", None, None), ("arch", "보관", None, None)],
               "left: 120px; top: 396px")
    body = (lib_head() + f'<div style="padding: 0 16px; display: flex; flex-direction: column; gap: 22px">{hero(photo_cover(VB_MINE, 96, 128))}'
            f'<div style="display: flex; flex-direction: column; gap: 12px">{section_head("진행 중", "보관 1")}{shelf(items)}</div></div>'
            f'<div style="position: absolute; inset: 0; background: rgba(0,0,0,.04)"></div>{pop}')
    return screen(body)


def b_wiki():
    on = (f'<span aria-label="즐겨찾기 해제" aria-pressed="true" style="width: 44px; height: 44px; display: inline-flex; align-items: center; justify-content: center; color: var(--aGoldLine)">'
          f'{ic("star", 22, 1.8, FILL)}</span>')
    bar = topbar("하늬", back="인물", right=(("edit", "편집", None), ("morev", "문서 메뉴", None)))
    bar = bar.replace('<div style="display: flex; gap: 2px">', '<div style="display: flex; gap: 2px">' + on, 1)
    tags = "".join(f'<span style="min-height: 26px; display: inline-flex; align-items: center; padding: 0 10px; border-radius: 999px; border: 1px solid var(--aLil); color: var(--aLil); font-size: 12px; font-weight: 600">#{t}</span>' for t in ("주인공", "여름별"))
    lnk = lambda t: f'<span style="color: var(--aInd); text-decoration: underline; text-underline-offset: 3px; font-weight: 600">{t}</span>'
    info = "".join(f'<div style="display: flex; gap: 12px; padding: 10px 14px; border-top: 1px solid var(--line); font-size: 14px"><span style="width: 64px; color: var(--ink2)">{k}</span><span>{v}</span></div>' for k, v in (("나이", "17"), ("배", "등대선 「여름별」"), ("고향", lnk("북항"))))
    inner = (f'<div style="padding: 4px 16px; display: flex; flex-direction: column; gap: 10px">'
             f'<div style="display: flex; align-items: center; gap: 8px"><h2 style="margin: 0; font: 700 28px/1.2 {SERIF}">하늬</h2>{star(size=18)}</div>'
             f'<span style="font-size: 15px; color: var(--ink2)">견습 항해사</span>'
             f'<span style="font-size: 14px; color: var(--ink2)">소속 {lnk("등불조합")}</span><div style="display: flex; gap: 6px">{tags}</div>'
             f'<div style="border: 1px solid var(--line); border-top: 2px solid var(--aGoldLine); border-radius: 10px; overflow: hidden; background: var(--surf); margin-top: 6px">{info.replace("border-top: 1px solid var(--line); ", "", 1)}</div></div>')
    return screen(bar + inner)


def b_panel():
    def item(icon, t, sel=False):
        bg = "background: rgba(196,184,244,.16); box-shadow: inset 3px 0 0 var(--aVioB);" if sel else ""
        return (f'<div style="min-height: 48px; margin: 0 8px; border-radius: 12px; {bg} display: flex; align-items: center; gap: 16px; padding: 0 14px; font-size: 15px; font-weight: 700">'
                f'<span style="color: var(--aLilB); display: inline-flex">{ic(icon, 20)}</span>{t}</div>')

    def doc(t, starred=False, num=""):
        lead = (f'<span style="width: 26px; display: inline-flex; color: var(--aGoldB)">{star("--aGoldB", 14)}</span>' if starred
                else f'<span style="width: 26px"></span>')
        return f'<div style="min-height: 40px; display: flex; align-items: center; padding: 0 16px 0 24px; font-size: 14px; color: var(--onInv2)">{lead}{num}{t}</div>'

    lbl = lambda t: f'<div style="padding: 14px 24px 4px; font-size: 12px; font-weight: 600; color: var(--aLilB)">{t}</div>'
    panel = (f'<div style="position: absolute; left: 0; top: 0; bottom: 0; width: 300px; background: var(--inv); color: var(--onInv); display: flex; flex-direction: column; padding-top: 14px; border-radius: 0 20px 20px 0">'
             f'<div style="padding: 6px 20px 14px 16px; display: flex; gap: 8px; align-items: flex-start"><span style="padding-top: 18px">{ic("back", 20)}</span>'
             f'<span style="display: flex; flex-direction: column; gap: 2px"><span style="font-size: 12px; color: var(--onInv2)">서재</span><b style="font: 700 20px/1.25 {SERIF}">유리등 항로</b>'
             f'<span style="width: 48px; height: 1px; margin-top: 6px; background: var(--aGoldB)"></span></span></div>'
             + item("search", "찾기") + item("home", "개요", True) + item("pen", "원고") + item("nodes", "노드") + item("wiki", "위키")
             + item("star", '즐겨찾기<span style="margin-left: auto; font-size: 12px; font-weight: 600; color: var(--onInv2)">2</span>')
             + lbl("장") + doc(f'<span style="font: 600 14px/1 {SERIF}; color: var(--aGoldB)">1장</span>&nbsp;· 첫 번째 등')
             + lbl("최근 위키 문서") + doc("등불조합") + doc("무진") + doc("안개해") + '</div>')
    dim = '<div style="position: absolute; inset: 0; background: rgba(0,0,0,.32)"></div>'
    return screen(topbar("유리등 항로", menu=True) + dim + panel)


def b_favs():
    def row(icon, t, sub):
        return (f'<div style="min-height: 60px; display: flex; align-items: center; gap: 14px; padding: 6px 4px; border-bottom: 1px solid var(--line)">'
                f'<span style="width: 36px; height: 36px; flex: none; border-radius: 10px; background: var(--sc); color: var(--ink2); display: inline-flex; align-items: center; justify-content: center">{ic(icon, 18)}</span>'
                f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><b style="font: 700 15px/1.3 {SERIF}">{t}</b><span style="font-size: 12px; color: var(--ink2)">{sub}</span></span>'
                f'<span style="color: var(--aGoldLine)">{ic("star", 18, 1.8, FILL)}</span></div>')
    grp = lambda t: f'<div style="padding: 16px 4px 4px; font-size: 12px; font-weight: 700; color: var(--aLil)">{t}</div>'
    body = (topbar("즐겨찾기", menu=True)
            + f'<div style="padding: 0 16px; display: flex; flex-direction: column">'
              f'<span style="font-size: 13px; color: var(--ink2); padding: 2px 4px 4px">이 프로젝트에서 별을 붙인 문서 2 · 분류별로</span>'
              + grp("인물") + row("person", "하늬", "견습 항해사")
              + grp("용어") + row("lib", "유리등", "기억을 태우는 등")
              + '</div>')
    return screen(body)


# ───────── 3 · ⋮ 메뉴 (블록) ─────────
BLOCKS = [("scene", "", "선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다."),
          ("line", "무진", "그러니까 더더욱 대답하지 마. 유리등이 꺼지면 우리도 길을 잃는다."),
          ("note", "", "하늬, 발자국을 따라 무릎을 꿇는다."),
          ("line", "하늬", "이건… 제 발자국이 아니에요.")]
BLOCK_MENU = [("edit", "수정", None, None), ("restore", "지침으로 바꾸기", None, None), ("up", "위로 옮기기", None, None),
              ("down", "아래로 옮기기", None, None), ("plus", "아래에 끼워 넣기", None, None), ("x", "지우기", "var(--err, #B3261E)", "var(--err, #B3261E)")]


def blk(kind, who, text, mode, sel=False):
    inner = block(kind, who, text)
    dots = (f'<span aria-label="블록 메뉴" style="width: 32px; height: 32px; flex: none; border-radius: 999px; display: inline-flex; align-items: center; justify-content: center; '
            f'color: var(--ink2); {"background: var(--surf); box-shadow: 0 0 0 1px var(--line2);" if sel else ""}">{ic("morev", 18, 2.4)}</span>')
    show = mode == "always" or sel
    wrap = "box-shadow: 0 0 0 1.5px var(--aVio); border-radius: 12px;" if sel else ""
    return (f'<div style="display: flex; gap: 4px; align-items: flex-start; padding: 4px; {wrap}"><div style="flex: 1; min-width: 0">{inner}</div>'
            f'{dots if show else ""}</div>')


COMP = None


def composer_bar():
    return (f'<div style="flex: none; padding: 8px 12px 16px; border-top: 1px solid var(--line); background: var(--surf); display: flex; flex-direction: column; gap: 12px">'
            f'<div style="width: 184px">{seg(["대사", "지침", "장면"], "대사", h=32)}</div>'
            f'<div style="display: flex; gap: 10px; align-items: center"><span style="width: 40px; height: 40px; border-radius: 999px; border: 1.5px solid var(--ink); box-shadow: 0 0 0 2px var(--surf), 0 0 0 4px var(--aVio); display: inline-flex; align-items: center; justify-content: center; font: 600 16px/1 {SERIF}">하</span>'
            f'<div style="flex: 1; min-height: 44px; border: 1px solid var(--line2); border-radius: 22px; padding: 0 14px; display: flex; align-items: center; background: var(--bg); font-size: 15px; color: var(--ink2)">하늬의 대사</div>'
            f'<span style="width: 44px; height: 44px; border-radius: 999px; background: var(--line); color: var(--ink2); display: inline-flex; align-items: center; justify-content: center">{ic("send", 20)}</span></div></div>')


def editor(blocks_html, overlay=""):
    body = (topbar("1장 · 첫 번째 등", back=" ", sub="원고", serif=True)
            + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 12px; display: flex; flex-direction: column; justify-content: flex-end; gap: 8px">{blocks_html}</div>'
            + composer_bar() + overlay)
    return screen(body)


def c_editor(mode):
    """가 = 누르면 ⋮ (메뉴를 연 모습)."""
    sel = 1
    blocks = "".join(blk(k, w, t, mode, i == sel) for i, (k, w, t) in enumerate(BLOCKS))
    return editor(blocks, menu(BLOCK_MENU, "right: 14px; top: 186px"))


def c_drag():
    """길게 누르면 블록이 들려 끌어 옮긴다. 놓을 자리는 보라 선."""
    k0, w0, t0 = BLOCKS[3]
    lifted = (f'<div style="position: absolute; left: 26px; right: 28px; top: 446px; z-index: 3; padding: 8px 10px; background: var(--surf); border-radius: 14px; '
              f'box-shadow: 0 10px 24px rgba(0,0,0,.22), 0 0 0 1px var(--line); transform: rotate(-1deg)">{block(k0, w0, t0)}</div>')
    drop = '<div aria-hidden="true" style="height: 3px; margin: 2px 8px; border-radius: 3px; background: var(--aVio)"></div>'
    blocks = (blk(*BLOCKS[0], "tap") + drop + blk(*BLOCKS[1], "tap") + blk(*BLOCKS[2], "tap")
              + '<div style="height: 64px; border: 1.5px dashed var(--line2); border-radius: 14px; opacity: .6"></div>')
    hint = (f'<div style="position: absolute; left: 16px; right: 16px; top: 64px; z-index: 3; font-size: 12px; line-height: 1.5; color: var(--ink2); background: var(--surf); border: 1px solid var(--line); border-radius: 10px; padding: 8px 10px">'
            f'꾹 누른 채 움직이면 블록이 따라오고, 보라 선 자리에 놓으면 옮겨져요. 화면 끝으로 끌면 원고가 따라 넘어가요.</div>')
    return editor(blocks, lifted + hint)


def c_hold():
    """3차: 꾹 누르면 블록이 들리고 메뉴. 누른 채 움직이면 끌기(②)."""
    k, w, t = BLOCKS[1]
    lifted = (f'<div style="position: relative; z-index: 3; padding: 8px 10px; background: var(--surf); border-radius: 14px; '
              f'box-shadow: 0 10px 24px rgba(0,0,0,.22), 0 0 0 1px var(--line); transform: scale(1.02)">{block(k, w, t)}</div>')
    blocks = blk(*BLOCKS[0], "tap") + lifted + blk(*BLOCKS[2], "tap") + blk(*BLOCKS[3], "tap")
    hint = (f'<div style="position: absolute; left: 16px; right: 16px; top: 64px; z-index: 3; font-size: 12px; line-height: 1.5; color: var(--ink2); background: var(--surf); border: 1px solid var(--line); border-radius: 10px; padding: 8px 10px">'
            f'꾹 누르면 블록이 들리고(짧은 진동) 메뉴가 떠요. 손을 떼면 메뉴가 남고, 누른 채 움직이면 메뉴가 닫히며 끌기로 이어져요.</div>')
    return editor(blocks, menu(BLOCK_MENU, "right: 14px; top: 392px") + hint)


def c_swipe():
    """왼쪽으로 밀면 오른쪽에 수정 · 지우기."""
    k, w, t = BLOCKS[1]
    acts = (f'<div style="position: absolute; right: 0; top: 0; bottom: 0; display: flex">'
            f'<span style="width: 72px; display: inline-flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; background: var(--ink); color: var(--surf); font-size: 12px; font-weight: 600">{ic("edit", 20)}수정</span>'
            f'<span style="width: 72px; display: inline-flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; background: var(--err, #B3261E); color: #fff; font-size: 12px; font-weight: 600; border-radius: 0 14px 14px 0">{ic("x", 20)}지우기</span></div>')
    slid = (f'<div style="position: relative; border-radius: 14px; overflow: hidden; background: var(--sc)">{acts}'
            f'<div style="position: relative; transform: translateX(-144px); background: var(--bg); padding: 4px">{block(k, w, t)}</div></div>')
    blocks = blk(*BLOCKS[0], "tap") + slid + blk(*BLOCKS[2], "tap") + blk(*BLOCKS[3], "tap")
    return editor(blocks)


def c_confirm():
    """지우기는 늘 한 번 묻는다."""
    k, w, t = BLOCKS[1]
    dlg = (f'<div style="position: absolute; inset: 0; z-index: 5; background: rgba(0,0,0,.36); display: flex; align-items: center; justify-content: center">'
           f'<div style="width: 312px; background: var(--surf); border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 14px">'
           f'<b style="font-size: 20px">블록을 지울까요?</b>'
           f'<div style="border-left: 2px solid var(--line2); padding: 2px 0 2px 10px; font-size: 14px; line-height: 1.55; color: var(--ink2)"><b style="color: var(--ink)">{w}</b> {t}</div>'
           f'<span style="font-size: 14px; line-height: 1.5; color: var(--ink2)">지우면 되돌릴 수 없어요.</span>'
           f'<div style="display: flex; justify-content: flex-end; gap: 8px"><span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 600">취소</span>'
           f'<span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 700; color: var(--err, #B3261E)">지우기</span></div></div></div>')
    blocks = "".join(blk(k2, w2, t2, "tap") for k2, w2, t2 in BLOCKS)
    return editor(blocks, dlg)


# ───────── 4 · 다크의 링크 누름 면 ─────────
PRESS = [("지금 (0.1.2.0)", "#1E2333"), ("조금 진하게 · 선택", "#283152"), ("더 진하게", "#33406A")]


def d_samples():
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

    def ratio(a, b):
        la, lb = sorted((lum(a), lum(b)), reverse=True)
        return (la + 0.05) / (lb + 0.05)

    link = "#8FB2F2"
    cols = ""
    for name, bg in PRESS:
        w = lambda t, on: (f'<span style="color: {link}; text-decoration: underline; text-underline-offset: 3px; border-radius: 3px; padding: 0 2px; '
                           f'{"background: " + bg if on else ""}">{t}</span>')
        para = (f'<p style="margin: 0; font: 400 15px/1.8 {SERIF}; color: #E6E6E6">{w("북항", False)}에서 자라 열넷에 {w("등불조합", True)}에 들어갔다. '
                f'어머니가 {w("안개해", False)}에서 사라진 뒤로 {w("유리등", False)}을 혼자 지킨다.</p>')
        cols += (f'<div style="width: 360px; display: flex; flex-direction: column; gap: 10px"><b style="font-size: 14px">{name} · <code>{bg}</code></b>'
                 f'<div style="background: #191919; border-radius: 14px; padding: 18px 18px 20px; display: flex; flex-direction: column; gap: 8px">'
                 f'<span style="font-size: 12px; color: #9A9A9A">「등불조합」을 누르고 있는 모습</span>{para}</div>'
                 f'{note(f"글자 대비 {ratio(link, bg):.1f} : 1 · 면과 바탕의 차이 {ratio(bg, chr(35) + "191919"):.2f} : 1")}</div>')
    return f'<div style="display: flex; gap: 28px; align-items: flex-start">{cols}</div>'


# ───────── 보드 ─────────
def frame(label, f):
    return f'<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 12px; font-weight: 700; color: var(--ink2)">{label}</span>{f()}</div>'


def part(no, name, lead, ask, frames, extra=""):
    head = (f'<div style="display: flex; flex-direction: column; gap: 6px"><b style="font: 700 22px/1.3 {SERIF}">{no} · {name}</b>'
            f'<span style="font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1240px">{lead}</span>'
            f'<span style="align-self: flex-start; font-size: 14px; line-height: 1.5; padding: 8px 12px; border-radius: 10px; background: var(--tVio); color: var(--ink); max-width: 1240px"><b>확인해 주실 것</b> — {ask}</span></div>')
    body = (f'<div style="display: flex; gap: 32px; align-items: flex-start">{"".join(frame(l, f) for l, f in frames)}</div>' if frames else "") + extra
    return f'<section style="display: flex; flex-direction: column; gap: 18px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">{head}{body}</section>'


PARTS = [
    ("1", "표지 — 안을 정하면 밖이 이어서 (답 반영)",
     "사용자 답: 「표지를 안에서 설정하고, 밖에서 보일 걸 자동으로 이어서 설정하도록」. 사진을 고르면 자르기가 두 단계로 이어진다. 1/2 넓은 표지(16:9, 개요 머리) → 「다음」 → "
     "2/2 선반 표지(3:4, 서재 책장 · 이어 쓰기). 3:4 틀은 1에서 고른 자리의 가운데에 미리 놓여 있어, 손대지 않으면 「완료」 한 번으로 끝난다. 다시 자르기도 같은 두 단계.",
     "2/2에서 틀을 옮겨 등대를 넣은 모습(③)처럼, 「미리 놓고 바로 완료할 수 있게」가 뜻하신 「자동으로 이어서」가 맞는지.",
     [("① 1/2 넓은 표지 16:9", lambda: crop(1)), ("② 2/2 선반 표지 3:4 (1의 가운데로 미리 놓임 → 옮긴 모습)", lambda: crop(2)), ("③ 서재에 나온 모습", a_result)]),
    ("2", "즐겨찾기 (답 반영)",
     "사용자 답: 카드에서 바로 켜는 별 버튼은 지금 화면에 넣기 애매하니 ⋮(세부) 메뉴에서 켠다. 세부 페이지(인물 · 용어 …)에는 별 표시가 있어도 좋다. "
     "사이드 패널은 모두 나열하지 말고 「즐겨찾기」 탭 하나 → 들어가서 본다. 그래서: 서재 표지 ⋮ 메뉴 「즐겨찾기에 추가」(①), 위키 문서는 위 막대의 별 버튼(켜지면 금으로 채워짐) + 제목 옆 작은 금 별(②), "
     "사이드 패널에 「즐겨찾기 2」 한 줄(③), 누르면 분류별 목록 화면(④). 즐겨찾기한 것은 서재 책장 · 분류 목록에서 맨 앞.",
     "위키 문서는 위 막대 별 버튼으로 바로 켜고 끄는 것이 괜찮은지(아니면 ⋮ 메뉴 안으로), 즐겨찾기 화면에 장(원고)도 넣을지.",
     [("① 서재 · 표지의 ⋮ 메뉴", b_library), ("② 위키 문서 · 위 막대 별 버튼", b_wiki), ("③ 사이드 패널 · 「즐겨찾기」 탭", b_panel), ("④ 즐겨찾기 화면", b_favs)]),
    ("3", "원고 블록의 동작 (3차 · 밀기 빼고 꾹 누르기)",
     "2차 답(누르면 ⋮ + 길게 눌러 끌기 + 왼쪽으로 밀면 수정 · 지우기)에서, 사용자 3차 답(시안 15를 보고): 「밀어서 지우는 건 모서리가 둥글어서 옆으로 밀려나 나타나는 모양이 썩 좋아 보이지 않는다. 차라리 꾹 눌러서 수정이나 지우기」. "
     "그래서 밀기와 ⋮를 빼고 꾹 누르기 하나로: 꾹 누르면 블록이 들리고 메뉴(수정 · 지침으로 바꾸기 · 위로 · 아래로 · 아래에 끼워 넣기 · 지우기), 누른 채 움직이면 메뉴가 닫히고 끌기. "
     "오른쪽으로 미는 지금의 수정도 없앤다. 지우기는 늘 확인 창(③). 위키 블록(시안 15의 5)과 같은 규칙.",
     "꾹 = 메뉴 · 누른 채 움직이면 끌기(한 동작에 둘), 블록을 그냥 눌렀을 때는 아무 일도 없게 둘지(지금 시안) 아니면 바로 「수정」(입력칸으로)으로 할지.",
     [("① 꾹 누르면 메뉴", c_hold), ("② 누른 채 움직이면 끌기", c_drag), ("③ 지우기 확인", c_confirm)]),
    ("4", "다크에서 링크를 누를 때 깔리는 옅은 면 — 「조금 진하게」 선택",
     "사용자 답: 조금 진하게(#283152). 탐정 테마 다크 linkContainer를 이 값으로 바꾼다.",
     "없음(정해짐).",
     [], ""),
]


def build():
    W = 48 + 24 + 380 * 4 + 32 * 3 + 24 + 48 + 2
    H = 3856  # 미리보기에서 잰 높이(3차, scrollHeight 3855)
    parts = []
    for no, name, lead, ask, frames, *rest in PARTS:
        extra = d_samples() if no == "4" else ""
        parts.append(part(no, name, lead, ask, frames, extra))
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("2차 — 사용자 답을 반영했다. 남은 확인은 보라 띠에. 라이트/다크를 바꿔 본다.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1240px">사용자 2026-12-08(0.1.2.0 화면을 보고): 「일단 내가 확인해 줘야 하는 것만 시안으로」. 색은 시안 10 「나」, 서재는 시안 11 「가」.
  확인이 필요 없는 것(보관 목록에서 뒤로 가기가 앱을 닫는 버그)은 시안 없이 고친다.</p></div>
  {"".join(parts)}
</div>
</div>"""
    logic = ("    const X = d ? " + json.dumps(DX | CD) + " : " + json.dumps(LX | CL) + ";\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';' };")
    write(OUT, NAME, page(TITLE, W, H, body, logic))
    return NAME, (W, H)


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    print(json.dumps(dict([build()]), ensure_ascii=False))
