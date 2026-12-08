"""16 · 사건 · 연표 — 사건을 여섯 번째 기본 분류로, 연표 = 사건 분류 페이지의 때 순서 목록 (확인 대기).

사용자 2026-12-08 ~ 09:
- 「생각해 보니까, 역사/사건 카테고리를 세부적으로 만들어 두진 않았던 것 같네?」 → 「연표까지 조사」 → 「둘 다」(사건 · 연표와 조사 노트 시안 모두).
참고안: research/timeline.md (8절 = 이 시안의 바탕이 된 최소 구조 제안)
- 때 = 연도 숫자(선택, 음수 허용) + 「~경」 + 대신 보일 글(선택) — Chronos · TimelineJS 시대 · World Anvil 「대신 보일 날짜」
- 상위 사건 = 지금 있는 「소속」 칸 — Kanka 시대 · 위키백과 part_of 의 뜻만
- 본문 섹션 개요 · 배경 · 전개 · 결과 — OC Wiki 사건 템플릿, 「결과」는 칸이 아니라 본문
- 연표 = 세로 목록(접음) · 목록 + 문서 두 칸(펼침) — Android 목록-세부 레이아웃
실행: design/features 에서 `python3 gen/timeline.py project`
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, screen, topbar, field, sheet  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX  # noqa: E402
from home import CL, CD, PLAN_NA  # noqa: E402
from confirm import menu  # noqa: E402
from wikiblocks import (note, caret, lk, capsule, dropfield, buttons, keyboard, h_block, p_block,  # noqa: E402
                        frame, part, ERR)

IC.setdefault("event", '<path d="M6 3h12M6 21h12M7.5 3.5c0 4.5 9 5 9 8.5s-9 4-9 8.5M16.5 3.5c0 4.5-9 5-9 8.5s9 4 9 8.5"/>')
IC.setdefault("staro", '<path d="M12 3.2l2.7 5.6 6.1.8-4.5 4.2 1.2 6.1L12 16.9l-5.5 3 1.2-6.1-4.5-4.2 6.1-.8z"/>')
IC.setdefault("cal", '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>')

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/Timeline.dc.html"
TITLE = "16 · 사건 · 연표 · 사건을 여섯 번째 분류로, 연표는 사건 분류 페이지의 때 순서 목록 (확인 대기)"

KINDS7 = ["장", "인물", "국가", "세력", "장소", "용어", "사건"]

# 예시 세계 「유리등 항로」의 사건 (연도, ~경, 대신 보일 글, 이름, 한 줄, 상위 사건)
EVENTS = [
    (-120, False, "", "첫 등불", "안개해에 처음 유리등이 켜짐", ""),
    (0, False, "", "북해 연합 건국", "항구 일곱이 한 깃발 아래", ""),
    (212, True, "", "안개해 봉쇄", "등불조합이 항로를 닫다", ""),
    (298, False, "298–301년", "등불 전쟁", "소금 공국과 북해 연합의 세 해 전쟁", ""),
    (299, False, "", "북항 포위", "겨울 내내 항구가 막힘", "등불 전쟁"),
    (301, False, "", "소금 공국 휴전", "유리등 셋을 넘기고 끝남", "등불 전쟁"),
    (312, False, "제국력 312년 봄", "여름별 출항", "하늬가 견습으로 배에 오름 · 1장", ""),
    (312, False, "", "하늬, 목소리를 듣다", "안개 속 대답하면 안 되는 목소리", ""),
]


def year_label(y, approx=False, text=""):
    if text:
        return text
    s = f"전 {-y}년" if y < 0 else f"{y}년"
    return s + ("경" if approx else "")


def gold_year(t, size=15):
    return f'<span style="font: 700 {size}px/1.2 {SERIF}; color: var(--aGoldLine)">{t}</span>'


def mini_label(icon, t):
    return f'<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 12px; color: var(--ink2)">{ic(icon, 13)}{t}</span>'


# ───────── 1 · 새 사건 ─────────
def bg_overview():
    rows = "".join(f'<div style="min-height: 50px; display: flex; align-items: center; gap: 12px; border-bottom: 1px solid var(--line); font-size: 15px; font-weight: 600">'
                   f'<span style="color: var(--ink2)">{ic(i, 20)}</span><span style="flex: 1">{t}</span><span style="font-size: 12px; font-weight: 400; color: var(--ink2)">{s}</span></div>'
                   for i, t, s in (("pen", "원고", "장 3"), ("person", "인물", "12명"), ("flag", "국가", "3개"), ("shield", "세력", "3개"),
                                   ("pin", "장소", "6곳"), ("lib", "용어", "9개"), ("event", "사건", "8개 · 연표")))
    return topbar("유리등 항로", menu=True, serif=True) + f'<div style="padding: 0 16px">{rows}</div>'


def when_field(year="", approx=False, text="", focused=False):
    """「때」 한 칸: 연도 숫자 + ~경 체크, 아래에 대신 보일 글(선택)."""
    cur = caret() if focused else ""
    yv = (f'<span>{year}</span>{cur}' if year else f'{cur}<span style="color: var(--ink2)">예: 312</span>')
    bd = "2px solid var(--focus)" if focused else "1px solid var(--line2)"
    box = (f'<span style="flex: 1; min-height: 48px; box-sizing: border-box; border: {bd}; border-radius: 12px; padding: 0 14px; display: flex; align-items: center; gap: 2px; font-size: 15px; background: var(--surf)">'
           f'{yv}<span style="margin-left: auto; color: var(--ink2)">년</span></span>')
    chk = (f'<span style="flex: none; min-height: 48px; display: inline-flex; align-items: center; gap: 8px; padding: 0 4px; font-size: 14px">'
           f'<span style="width: 20px; height: 20px; border-radius: 5px; box-sizing: border-box; {"background: var(--ink); color: var(--surf);" if approx else "border: 2px solid var(--ink2);"} display: inline-flex; align-items: center; justify-content: center">{ic("check", 14, 2.6) if approx else ""}</span>~경</span>')
    tv = (f'<span>{text}</span>' if text else '<span style="color: var(--ink2)">대신 보일 글 (선택) · 예: 제국력 312년 봄</span>')
    return (f'<label style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12px; font-weight: 600; color: var(--ink2)">때 (선택)</span>'
            f'<span style="display: flex; gap: 10px; align-items: center">{box}{chk}</span>'
            f'<span style="min-height: 40px; box-sizing: border-box; border: 1px solid var(--line2); border-radius: 10px; padding: 0 12px; display: flex; align-items: center; font-size: 13px; background: var(--surf)">{tv}</span>'
            f'<span style="font-size: 11px; line-height: 1.5; color: var(--ink2)">기준(0년) 앞은 −(예: −120 → 「전 120년」). 비워 두면 연표 맨 아래 「때 모름」.</span></label>')


def n_sheet():
    inner = (capsule(KINDS7, "사건") + field("이름", "북항 포위", focused=False) + field("한 줄 설명 (선택)", "겨울 내내 항구가 막힘")
             + when_field("299") + dropfield("속한 사건 (선택)", "등불 전쟁") + buttons())
    return screen(bg_overview() + sheet("새 문서", inner))


def n_year_focus():
    nums = "".join(f'<span style="flex: 1; height: 46px; border-radius: 8px; background: var(--surf); box-shadow: 0 1px 0 var(--line2); display: inline-flex; align-items: center; justify-content: center; font-size: 18px">{k}</span>' for k in "123")
    pad = ""
    for row_ in ("123", "456", "789", "−0⌫"):
        pad += '<div style="display: flex; gap: 6px">' + "".join(
            f'<span style="flex: 1; height: 44px; border-radius: 8px; background: var(--surf); box-shadow: 0 1px 0 var(--line2); display: inline-flex; align-items: center; justify-content: center; font-size: 18px">{k}</span>' for k in row_) + '</div>'
    del nums
    kb = f'<div style="flex: none; background: var(--sc2); padding: 8px 6px 10px; display: flex; flex-direction: column; gap: 6px">{pad}</div>'
    inner = (field("이름", "첫 등불") + when_field("−12", focused=True))
    sh = (f'<div style="position: absolute; inset: 0; z-index: 4; background: var(--scrim); display: flex; flex-direction: column; justify-content: flex-end">'
          f'<div style="background: var(--surf); border-radius: 24px 24px 0 0; padding: 10px 20px 16px; display: flex; flex-direction: column; gap: 14px">'
          f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>'
          f'<h2 style="margin: 0; font-size: 18px">새 사건</h2>{inner}</div>{kb}</div>')
    return screen(cat_top() + f'<div style="padding: 0 16px 0 4px">{tl_list(all_rows())}</div>' + sh + note("사건 페이지의 「+ 새 사건」 — 캡슐 없이 바로 사건. 연도 칸은 숫자 글쇠판(− 포함). 달 · 일 칸은 없다 — 「봄」 「3월 14일」 같은 것은 대신 보일 글에.", 12))


def n_parent_open():
    def opt(t, sub, indent=0, sel=False):
        bg = "background: var(--tVio);" if sel else ""
        return (f'<div style="min-height: 46px; display: flex; align-items: center; gap: 10px; padding: 0 14px 0 {14 + indent}px; font-size: 15px; {bg}">'
                f'<span style="color: var(--ink2); display: inline-flex">{ic("event", 18)}</span><span style="flex: 1">{t}</span>'
                f'<span style="font-size: 12px; color: var(--ink2)">{sub}</span>{ic("check", 18) if sel else ""}</div>')
    lst = (f'<div style="position: absolute; left: 20px; right: 20px; bottom: 150px; z-index: 6; background: var(--surf); border-radius: 12px; padding: 6px 0; '
           f'box-shadow: 0 6px 20px rgba(0,0,0,.18), 0 0 0 1px var(--line)">'
           + f'<div style="min-height: 46px; display: flex; align-items: center; gap: 10px; padding: 0 14px; font-size: 15px"><span style="color: var(--ink2)">{ic("x", 18)}</span>없음 — 큰 사건</div>'
           + f'<div style="font-size: 11px; font-weight: 700; color: var(--ink2); padding: 8px 14px 2px">때 순서 · 다른 사건 아래에 있지 않은 사건만</div>'
           + opt("첫 등불", "전 120년") + opt("북해 연합 건국", "0년") + opt("안개해 봉쇄", "212년경")
           + opt("등불 전쟁", "298–301년", sel=True) + opt("여름별 출항", "312년") + '</div>')
    inner = (capsule(KINDS7, "사건") + field("이름", "북항 포위") + field("한 줄 설명 (선택)", "겨울 내내 항구가 막힘")
             + when_field("299") + dropfield("속한 사건 (선택)", "등불 전쟁", open_=True) + buttons())
    return screen(bg_overview() + sheet("새 문서", inner) + lst
                  + note("「속한 사건」은 다른 분류의 「소속」 칸과 같은 자리 · 같은 모양. 두 단까지만(전쟁 › 전투) — 전투 아래에 또 넣지는 않는다.", 12))


# ───────── 2 · 사건 문서 ─────────
def ev_top(title="북항 포위"):
    return topbar(title, back=" ", sub="위키 · 사건", right=(("staro", "즐겨찾기", None), ("unlock", "잠그기 · 보기 모드", None), ("morev", "문서 메뉴", None)), serif=True)


def ev_head(name, line, when, parent, rows):
    info = "".join(f'<div style="display: flex; gap: 10px; padding: 5px 0; border-top: 1px solid var(--line); font-size: 13px"><span style="width: 104px; flex: none; color: var(--ink2)">{k}</span><span>{v}</span></div>'
                   for k, v in rows)
    par = f' · 속한 사건 {lk(parent)}' if parent else ""
    return (f'<div style="display: flex; flex-direction: column; gap: 8px">'
            f'<div style="display: flex; flex-direction: column; gap: 2px">'
            f'<span style="display: inline-flex; align-items: center; gap: 6px">{gold_year(when, 13)}</span>'
            f'<b style="font: 700 24px/1.25 {SERIF}">{name}</b>'
            f'<span style="font-size: 14px; color: var(--ink2)">{line}{par}</span></div>'
            f'<div style="border: 1px solid var(--line); border-top: 2px solid var(--aGoldLine); border-radius: 12px; padding: 2px 12px">{info}</div></div>')


def ghost(t):
    return f'<div style="font-size: 14px; line-height: 1.6; color: var(--ink2); opacity: .8">{t}</div>'


def d_new():
    body = (ev_head("북항 포위", "겨울 내내 항구가 막힘", "299년", "등불 전쟁",
                    (("때", "299년"), ("장소", f'<span style="color: var(--ink2)">비어 있음 · 눌러서 문서 고르기</span>'), ("관련 인물 · 세력", f'<span style="color: var(--ink2)">비어 있음</span>')))
            + h_block(1, "개요") + ghost("무슨 일이었는지 두세 줄로.")
            + h_block(2, "배경") + ghost("왜 일어났는지.")
            + h_block(3, "전개") + ghost("어떻게 흘러갔는지.")
            + h_block(4, "결과") + ghost("무엇이 바뀌었는지."))
    return screen(ev_top() + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 16px; display: flex; flex-direction: column; gap: 12px">{body}</div>'
                  + note("새 사건 문서는 인포박스 세 줄과 섹션 넷이 미리 깔린다(흐린 글은 비어 있는 자리 안내 — 쓰면 사라지고, 안 쓴 섹션은 보기 모드에서 숨김). 「결과」는 칸이 아니라 본문.", 700))


def d_read():
    body = (ev_head("등불 전쟁", "소금 공국과 북해 연합의 세 해 전쟁", "298–301년", "",
                    (("때", "298–301년"), ("장소", f'{lk("북항")}, {lk("안개해")}'), ("관련 인물 · 세력", f'{lk("등불조합")}, {lk("소금 공국")}, {lk("무진")}')))
            + h_block(1, "개요") + p_block(f'{lk("유리등")} 셋을 두고 벌어진 전쟁. {lk("무진")}이 처음 배를 잃은 싸움이다.')
            + h_block(2, "전개")
            + f'<div style="border: 1px solid var(--line); border-radius: 12px; padding: 4px 12px; display: flex; flex-direction: column">'
              f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2); padding: 6px 0 2px">이 사건에 속한 사건 · 때 순서</span>'
              + "".join(f'<div style="min-height: 40px; display: flex; align-items: center; gap: 10px; border-top: 1px solid var(--line); font-size: 14px">{gold_year(y, 13)}<span style="flex: 1">{lk(t)}</span></div>'
                        for y, t in (("299년", "북항 포위"), ("301년", "소금 공국 휴전"))) + '</div>'
            + h_block(3, "결과") + p_block("유리등 셋이 북해 연합으로 넘어가고, 안개해 항로가 다시 열린다."))
    return screen(ev_top("등불 전쟁").replace(ic("unlock", 22), ic("lock", 22))
                  + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 16px; display: flex; flex-direction: column; gap: 12px">{body}</div>'
                  + note("큰 사건 문서에는 「이 사건에 속한 사건」이 저절로 붙는다(따로 쓰는 칸 아님). 잠긴 문서(보기 모드)라 비어 있던 「배경」 섹션은 숨었다.", 700))


def d_when_sheet():
    inner = (field("이름", "북항 포위") + field("한 줄 설명 (선택)", "겨울 내내 항구가 막힘")
             + when_field("299", approx=True) + dropfield("속한 사건 (선택)", "등불 전쟁"))
    sh = (f'<div style="position: absolute; inset: 0; z-index: 4; background: var(--scrim); display: flex; flex-direction: column; justify-content: flex-end">'
          f'<div style="background: var(--surf); border-radius: 24px 24px 0 0; padding: 10px 20px 24px; display: flex; flex-direction: column; gap: 14px">'
          f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>'
          f'<div style="display: flex; align-items: center"><h2 style="margin: 0; font-size: 18px; flex: 1">머리 · 인포박스</h2><span style="font-size: 15px; font-weight: 700">완료</span></div>'
          f'{inner}</div></div>')
    bg = ev_top() + f'<div style="padding: 4px 16px">{ev_head("북항 포위", "겨울 내내 항구가 막힘", "299년", "등불 전쟁", (("때", "299년"),))}</div>'
    return screen(bg + sh + note("고칠 때는 지금 있는 「머리 · 인포박스」 시트(시안 15)에 「때」 칸이 더해질 뿐. 인포박스의 「때」 줄은 이 칸을 따라 저절로 바뀐다.", 12))


# ───────── 3 · 연표 = 사건 분류 페이지 ─────────
def tl_row(y, approx, text, name, line, parent, show_year=True, lifted=False, sel=False):
    yl = gold_year(year_label(y, approx), 14) if show_year else ""
    disp = f'<span style="font: 600 12px/1.4 {SERIF}; color: var(--aGoldLine)">{text}</span>' if text else ""
    dot_c = "var(--aGoldLine)" if not parent else "var(--line2)"
    dot = f'<span style="position: absolute; left: 83px; top: 18px; width: 9px; height: 9px; border-radius: 999px; background: var(--bg); box-shadow: 0 0 0 2px {dot_c}"></span>'
    par = f'<span style="margin-top: 2px">{mini_label("event", "속한 사건 · " + parent)}</span>' if parent else ""
    lift = ("background: var(--surf); border-radius: 14px; box-shadow: 0 8px 22px rgba(0,0,0,.18), 0 0 0 1px var(--line2); transform: scale(1.02);" if lifted else "")
    s = "background: var(--tVio); border-radius: 12px;" if sel else ""
    return (f'<div style="position: relative; display: flex; gap: 0; min-height: 56px; {lift}{s}">'
            f'<span style="width: 74px; flex: none; text-align: right; padding: 13px 0 0">{yl}</span>{dot}'
            f'<span style="flex: 1; min-width: 0; padding: 10px 8px 12px 28px; display: flex; flex-direction: column; gap: 1px">'
            f'<b style="font: 700 16px/1.35 {SERIF}">{name}</b>{disp}<span style="font-size: 13px; color: var(--ink2)">{line}</span>{par}</span></div>')


def tl_list(rows_html, top_pad=0):
    line = '<span style="position: absolute; left: 87px; top: 0; bottom: 0; width: 1px; background: var(--line2)"></span>'
    return f'<div style="position: relative; padding-top: {top_pad}px">{line}{rows_html}</div>'


def unknown_block():
    return (f'<div style="margin-top: 6px; border-top: 1px solid var(--line); padding: 10px 0 0 4px; display: flex; flex-direction: column; gap: 4px">'
            f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">때 모름 · 1</span>'
            f'<div style="min-height: 48px; display: flex; flex-direction: column; justify-content: center"><b style="font: 700 16px/1.35 {SERIF}">유리등의 저주</b><span style="font-size: 13px; color: var(--ink2)">언제부터인지 아무도 모른다</span></div></div>')


def all_rows(sel=None):
    out, prev = "", None
    for y, a, t, n, l, p in EVENTS:
        out += tl_row(y, a, t, n, l, p, show_year=(y != prev), sel=(n == sel))
        prev = y
    return out


def cat_top():
    return (topbar("사건", back="개요", sub="8개 · 때 순서", right=(("search", "사건 안에서 찾기", None),), serif=True))


def t_list():
    body = (f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 0 16px 16px 4px; display: flex; flex-direction: column">'
            f'{tl_list(all_rows())}{unknown_block()}</div>')
    fab = (f'<span style="position: absolute; right: 16px; bottom: 20px; min-height: 52px; padding: 0 18px 0 14px; border-radius: 16px; background: var(--surf); '
           f'box-shadow: 0 0 0 1px var(--line2), 0 4px 14px rgba(0,0,0,.12); display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 700">{ic("plus", 20)}새 사건</span>')
    return screen(cat_top() + body + fab)


def t_drag():
    rows = ""
    prev = None
    for y, a, t, n, l, p in EVENTS[4:]:
        rows += tl_row(y, a, t, n, l, p, show_year=(y != prev), lifted=(n == "하늬, 목소리를 듣다"))
        prev = y
    drop = '<div style="height: 2px; margin: 0 8px 0 96px; background: var(--aVio); border-radius: 2px"></div>'
    rows = rows.replace('<div style="position: relative; display: flex; gap: 0; min-height: 56px; background: var(--surf)', drop + '<div style="position: relative; display: flex; gap: 0; min-height: 56px; background: var(--surf)', 1)
    body = f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px 16px 4px">{tl_list(rows)}</div>'
    return screen(cat_top() + body + note("같은 해 사건 사이의 순서만 끌어서 정한다(꾹 누른 채 움직이기 — 원고 · 위키 블록과 같은 동작). 다른 해로는 끌리지 않는다 — 해를 바꾸려면 「때」를 고친다. 꾹 누르고 떼면 메뉴: 열기 · 때 고치기 · 지우기.", 640))


def t_wide():
    left = (f'<div style="width: 380px; flex: none; border-right: 1px solid var(--line); display: flex; flex-direction: column">{cat_top()}'
            f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 0 12px 12px 0">{tl_list(all_rows(sel="등불 전쟁"))}</div></div>')
    right_body = (ev_head("등불 전쟁", "소금 공국과 북해 연합의 세 해 전쟁", "298–301년", "",
                          (("때", "298–301년"), ("장소", f'{lk("북항")}, {lk("안개해")}'), ("관련 인물 · 세력", f'{lk("등불조합")}, {lk("소금 공국")}, {lk("무진")}')))
                  + h_block(1, "개요") + p_block(f'{lk("유리등")} 셋을 두고 벌어진 전쟁. {lk("무진")}이 처음 배를 잃은 싸움이다.')
                  + h_block(2, "결과") + p_block("유리등 셋이 북해 연합으로 넘어가고, 안개해 항로가 다시 열린다."))
    right = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{ev_top("등불 전쟁")}'
             f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 24px 16px; display: flex; flex-direction: column; gap: 12px">{right_body}</div></div>')
    return screen(left + right, w=900, h=640, direction="row")


# ───────── 4 · 다른 문서에서 ─────────
def o_person():
    info = "".join(f'<div style="display: flex; gap: 10px; padding: 5px 0; border-top: 1px solid var(--line); font-size: 13px"><span style="width: 44px; color: var(--ink2)">{k}</span><span>{v}</span></div>'
                   for k, v in (("나이", "17"), ("고향", lk("북항"))))
    head = (f'<div style="display: flex; flex-direction: column; gap: 8px"><b style="font: 700 24px/1.25 {SERIF}">하늬</b>'
            f'<span style="font-size: 14px; color: var(--ink2)">견습 항해사 · 소속 {lk("등불조합")}</span>'
            f'<div style="border: 1px solid var(--line); border-top: 2px solid var(--aGoldLine); border-radius: 12px; padding: 2px 12px">{info}</div></div>')
    evs = (f'<div style="display: flex; flex-direction: column; gap: 2px">'
           f'<b style="font: 700 18px/1.3 {SERIF}; padding-bottom: 4px">이 문서가 나오는 사건</b>'
           + "".join(f'<div style="min-height: 44px; display: flex; align-items: center; gap: 12px; border-top: 1px solid var(--line); font-size: 14px">'
                     f'<span style="width: 108px; flex: none">{gold_year(y, 13)}</span><span style="flex: 1">{lk(t)}</span></div>'
                     for y, t in (("제국력 312년 봄", "여름별 출항"), ("312년", "하늬, 목소리를 듣다"))) + '</div>')
    rel = (f'<div style="display: flex; flex-direction: column; gap: 2px"><b style="font: 700 18px/1.3 {SERIF}; padding-bottom: 4px">관계</b>'
           + "".join(f'<div style="min-height: 44px; display: flex; align-items: center; gap: 12px; border-top: 1px solid var(--line); font-size: 14px"><span style="flex: 1">{lk(a)}</span><span style="color: var(--ink2)">{b}</span></div>'
                     for a, b in (("무진", "스승"), ("북항", "고향"))) + '</div>')
    body = head + h_block(1, "개요") + p_block(f'{lk("북항")}에서 자라 열넷에 {lk("등불조합")}에 들어갔다.') + rel + evs
    top = topbar("하늬", back=" ", sub="위키 · 인물", right=(("staro", "즐겨찾기", None), ("lock", "잠금 풀기", None)), serif=True)
    return screen(top + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 16px 16px; display: flex; flex-direction: column; gap: 14px; justify-content: flex-end">{body}</div>'
                  + note("인물 · 장소 · 세력 문서 끝에 「이 문서가 나오는 사건」이 저절로 생긴다 — 사건 문서의 인포박스 · 본문 링크에서 모은 것, 때 순서. 사건이 하나도 없으면 이 칸은 없다. (문서를 끝까지 내린 모습)", 250))


# ───────── 보드 ─────────
MODEL = [
    ("분류", "기본 분류 여섯째 <code>kind: \"event\"</code>(아이콘 모래시계). 개요 분류 목록 · 새 문서 캡슐 · 위키 목록 칩에 「사건」이 더해진다. 「분류 추가」로 만든 사용자 「사건」 분류가 이미 있으면 그 문서들을 이 분류로 옮길지 한 번 묻는다."),
    ("때", "<code>\"when\": {\"year\": 299, \"approx\": false, \"text\": \"\"}</code> — 연도는 정수(음수 = 기준 앞), <code>approx</code> = 「~경」, <code>text</code> = 대신 보일 글(있으면 문서 머리 · 인포박스에는 이 글, 연표에서는 연도 숫자 칸은 그대로 두고 이름 아래에 이 글. 정렬은 늘 연도). 연도가 없으면 「때 모름」. 달 · 일 · 끝 연도 · 사용자 달력은 없다."),
    ("같은 해 순서", "<code>\"order\": 2</code> — 같은 연도 안에서만 쓰는 수. 끌어서 바꾼다."),
    ("상위 사건", "지금 있는 <code>affiliation</code>(소속)에 큰 사건의 id. 두 단까지. 큰 사건 문서의 「이 사건에 속한 사건」, 인물 문서의 「이 문서가 나오는 사건」은 저장하지 않고 그때그때 모은다."),
    ("템플릿", "새 사건 문서 = 인포박스 행 「때」(머리 칸을 따라감) · 「장소」 · 「관련 인물 · 세력」 + 섹션 블록 개요 · 배경 · 전개 · 결과. 앞으로 생길 「페이지 템플릿」 데이터 파일의 첫 예로 넣는다(코드 아님)."),
    ("넣지 않음", "사용자 달력 · 연호 환산, 가로 띠 · 레인, 중요도 · 색, 문서 없는 연표 줄, 원고 장 ↔ 사건 연결(다음 단계 질문)."),
]


def model_table():
    rows = "".join(f'<tr><td style="padding: 10px 12px; border-top: 1px solid var(--line); font-weight: 700; white-space: nowrap; vertical-align: top; width: 140px">{k}</td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6">{v}</td></tr>' for k, v in MODEL)
    return f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1600px">{rows}</table>'


PARTS = [
    ("1", "새 사건 — 지금 새 문서 시트에 「때」 한 칸",
     "캡슐 끝에 「사건」(일곱째 칸). 칸은 다른 분류와 같고(이름 · 한 줄 설명 · 소속), 사건에만 「때」가 더해진다: 연도 숫자 하나 + 「~경」 체크 + 대신 보일 글(선택). "
     "숫자가 있어야 연표에서 순서가 잡히고, 「제국력 312년 봄」처럼 보이고 싶은 글은 아래 칸에. 소속 칸은 사건에서 「속한 사건」이 된다(전쟁 › 전투, 두 단까지).",
     "① 「사건」을 기본 분류(일곱째 캡슐 칸)로, ② 「때」 = 연도 + ~경 + 대신 보일 글 — 달 · 일 칸 없음, ③ 기준 앞은 −(「전 120년」으로 보임) — 연호 이름(「제국력」)을 프로젝트에 하나 두어 모든 연도 앞에 붙일지, ④ 「속한 사건」 두 단까지.",
     [("① 개요의 + · 사건", n_sheet), ("② 연도 칸 — 숫자 글쇠판", n_year_focus), ("③ 속한 사건 고르기", n_parent_open)]),
    ("2", "사건 문서 — 위키 문서 그대로 + 템플릿",
     "사건 문서는 다른 위키 문서와 같은 편집기(자물쇠 · 블록 · 서식 · 각주 · 관계, 시안 15). 다른 점은 셋: 머리에 때(금빛 연도), 새로 만들면 인포박스 「때 · 장소 · 관련 인물 · 세력」과 섹션 「개요 · 배경 · 전개 · 결과」가 미리 깔림, 큰 사건에는 「이 사건에 속한 사건」이 저절로 붙음.",
     "① 미리 까는 인포박스 세 줄과 섹션 넷(OC Wiki 사건 템플릿), ② 안 쓴 섹션은 보기 모드에서 숨기기, ③ 「이 사건에 속한 사건」 자동 목록, ④ 연도에 금색(장 번호와 같은 「번호 · 차례」 역할).",
     [("① 막 만든 사건 문서", d_new), ("② 큰 사건 · 보기 모드", d_read), ("③ 때 고치기 — 머리 · 인포박스 시트", d_when_sheet)]),
    ("3", "연표 — 사건 분류 페이지가 곧 연표",
     "새 탭이나 따로 만드는 연표 없이, 개요 › 사건을 누르면 때 순서 세로 목록. 왼쪽에 금빛 연도 숫자(같은 해는 한 번만), 가운데 가는 선과 점, 오른쪽에 이름 · 대신 보일 글(있을 때, 금빛 작은 글) · 한 줄 · 속한 사건. 큰 사건은 금 점, 속한 사건은 회색 점. "
     "연도가 없는 사건은 맨 아래 「때 모름」. 같은 해 안의 순서만 끌어서 정한다. 펼친 화면은 왼쪽 연표 + 오른쪽 사건 문서(목록-세부, 시안 11 펼친 화면과 같은 두 칸).",
     "① 연표를 사건 분류 페이지 자체로(다른 분류의 소속별 묶음 대신 때 순서), ② 속한 사건을 들여쓰지 않고 한 줄에 「속한 사건 · ○○」로, ③ 같은 해 안에서만 끌기, ④ 펼친 화면 두 칸 — 가로 띠(간격이 보이는 보기)는 넣지 않음.",
     [("① 사건 = 연표(접은 화면)", t_list), ("② 같은 해 안에서 순서 바꾸기", t_drag), ("③ 펼친 화면 — 연표 + 사건 문서", t_wide)]),
    ("4", "다른 문서에서 — 「이 문서가 나오는 사건」",
     "사건 문서가 인포박스 · 본문에서 인물 · 장소 · 세력을 링크하면, 그 문서 끝(관계 아래)에 그 사건들이 때 순서로 저절로 모인다. 쓰는 칸이 아니라 모아 보이는 것(Kanka 「이 문서가 나오는 연표」, 위키 역링크).",
     "① 넣을지, ② 자리(관계 아래, 문서 맨 끝), ③ 원고 장과의 연결(장에 「작중 시점」)은 이번에 넣지 않고 다음에 따로 묻기.",
     [("① 인물 문서 끝", o_person)]),
]


def build():
    W = 1900
    H = 4860  # 미리보기에서 잰 높이
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 금빛 글 = 연도(장 번호와 같은 「차례」 역할). 확인해 주실 것은 보라 띠에.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">사용자 2026-12-08: 「역사/사건 카테고리를 세부적으로 만들어 두진 않았던 것 같네?」 → 「연표까지 조사」 → 「둘 다」.
  참고안 research/timeline.md — 사용자 달력부터 정하게 하는 도구(LegendKeeper · Campfire)와 연표 · 달력 · 사건이 세 겹인 도구(Kanka)에서 신경 쓸 게 늘었던 것을 피해, 사건 문서에 「때」 한 칸을 두고 연표는 그것을 모아 보이는 화면으로만 했다. 예시 세계 「유리등 항로」의 사건 여덟.</p></div>
  {"".join(part(*p) for p in PARTS)}
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">5 · 저장 형식에서 바뀌는 것</b>{model_table()}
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
