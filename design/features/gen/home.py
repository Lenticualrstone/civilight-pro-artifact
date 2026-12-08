"""11 · 서재를 메인 홈답게 (확인 대기) — 세 안, 폰(커버 화면)과 펼친 화면.

사용자 2026-12-08: 「서재(홈) 부분의 인터페이스를 좀 더 '메인 홈'의 성격에 맞게 고칠 필요가 있어 보이는데, 시안을 여럿 만들어 볼래?」
범위(docs/00-scope.md 1절) 안에서만: 이어 쓰기 · 프로젝트 목록 · 진행 중 | 보관 · 새 프로젝트 · 파일 열기 · 설정. 새 기능(통계 · 목표 · 추천)은 넣지 않는다.
색은 시안 10 「나」(사용자 선택): 넓은 면 먹, 강조 여럿을 작은 표식으로, 옅은 면은 고른 것에만.
참고안: research/home-screen.md
실행: design/features 에서 `python3 gen/home.py project`
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, seg, screen, card, fab  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX, star, orb, meta, avatar  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/HomePlan.dc.html"
TITLE = "11 · 서재를 메인 홈답게 · 세 안 (가 + 펼친 화면 2 선택)"

IC.setdefault("lamp", '<path d="M9 3h6M10 3v2M14 3v2M7 8l1-3h8l1 3M7 8h10l-1 9H8zM10 21h4M12 17v4"/><path d="M12 10.5c1 1 1 2.2 0 3-1-.8-1-2 0-3z"/>')
IC.setdefault("leaf", '<path d="M5 19c0-8 5-14 14-14 0 9-6 14-14 14zM5 19l8-8"/>')

# 표지 아이콘 바탕(앱 PortraitView의 채도 낮은 톤: 라이트 바탕 · 글자 / 다크 바탕 · 글자)
TONES = {"1": ("#E9E5F1", "#4A4262", "#37323F", "#D8D0E8"),   # violet
         "2": ("#DFE9E6", "#2F4E49", "#2B3836", "#C5D9D4"),   # teal
         "3": ("#E2E5EA", "#3C4552", "#30343B", "#CDD3DB")}   # slate
CL = {f"cv{k}bg": v[0] for k, v in TONES.items()} | {f"cv{k}fg": v[1] for k, v in TONES.items()}
CD = {f"cv{k}bg": v[2] for k, v in TONES.items()} | {f"cv{k}fg": v[3] for k, v in TONES.items()}
PLAN_NA = "--actWide: var(--ink); --onActWide: var(--surf); --actFab: var(--ink); --onActFab: var(--surf); --chipBg: var(--tLil); --linkBg: var(--tInd); --selBg: var(--tLil)"

# (제목, 한 줄, 마지막 자리, 시각, 분량, 표지 톤, 아이콘, 고정, 쓰는 중)
P = [("유리등 항로", "안개 바다를 건너는 등대선 이야기", "3장 · 첫 번째 등", "어제 23:40", "원고 3장 · 위키 7", "1", "lamp", True, True),
     ("겨울 정원의 계약", "정원사와 겨울 정령의 1년짜리 계약", "1장 · 서리 계약", "12월 2일", "원고 1장 · 위키 4", "2", "leaf", False, False),
     ("은빛 기록관", "사라진 도시의 마지막 기록관", "위키 · 기록관장", "11월 19일", "위키 11", "3", "lib", False, False)]
LAST_LINES = [("무진", "그러니까 더더욱 대답하지 마. 등이 꺼지면 우리도 길을 잃는다."), ("하늬", "이건… 제 발자국이 아니에요.")]


# ───────── 조각 ─────────
def cover(p, w, h, title=True):
    """표지: 금 머리카락 액자 + 아이콘과 채도 낮은 바탕(앱의 아이콘 표지). 사진 표지도 같은 액자."""
    t, tone, icon = p[0], p[5], p[6]
    lbl = (f'<span style="position: absolute; left: 8px; right: 8px; bottom: 8px; font: 600 {max(10, int(w * .1))}px/1.25 {SERIF}; color: var(--cv{tone}fg)">{t}</span>'
           if title and w >= 80 else "")
    return (f'<span style="width: {w}px; height: {h}px; flex: none; box-sizing: border-box; border: 1px solid var(--aGoldLine); border-radius: 6px; padding: 3px; display: inline-flex; box-shadow: 0 1px 2px rgba(0,0,0,.08)">'
            f'<span style="position: relative; flex: 1; border-radius: 3px; background: var(--cv{tone}bg); color: var(--cv{tone}fg); display: inline-flex; align-items: center; justify-content: center">'
            f'{ic(icon, int(min(w, h) * .34), 1.5)}{lbl}</span></span>')


def new_tile(w, h, label="새 프로젝트"):
    return (f'<span style="width: {w}px; height: {h}px; flex: none; box-sizing: border-box; border: 1.5px dashed var(--line2); border-radius: 6px; display: inline-flex; flex-direction: column; '
            f'align-items: center; justify-content: center; gap: 6px; color: var(--ink2); font-size: 13px; font-weight: 600">{ic("plus", 24)}{label}</span>')


def iconbtns(*names):
    return "".join(f'<span aria-label="{l}" style="width: 44px; height: 44px; display: inline-flex; align-items: center; justify-content: center; color: var(--ink)">{ic(i, 22)}</span>' for i, l in names)


TOOLS = (("down", "파일에서 열기"), ("set", "설정"))


def wordmark(size=11):
    return f'<span style="font: 600 {size}px/1 {SERIF}; letter-spacing: .28em; color: var(--aGold)">CIVILIGHT</span>'


def quote_lines(size=15, lines=LAST_LINES):
    return "".join(f'<span style="display: block; font: 400 {size}px/1.65 {SERIF}"><b style="font-family: {SANS}; font-size: {size - 2}px; margin-right: 6px">{w}</b>{t}</span>' for w, t in lines)


def section_head(t, right=""):
    r = f'<span style="font-size: 13px; color: var(--ink2); display: inline-flex; align-items: center; gap: 2px">{right}{ic("chevr", 16)}</span>' if right else ""
    return f'<div style="display: flex; align-items: baseline; justify-content: space-between"><h3 style="margin: 0; font: 700 15px/1.3 {SANS}">{t}</h3>{r}</div>'


def shelf_item(p, w=104, h=138):
    return (f'<div style="width: {w}px; flex: none; display: flex; flex-direction: column; gap: 6px">{cover(p, w, h)}'
            f'<span style="display: flex; align-items: center; gap: 5px; font-size: 13px; font-weight: 700">{p[0]}{orb() if p[8] else ""}</span>'
            f'{meta(p[3])}</div>')


# ───────── 가 · 표지 책장 ─────────
def a_hero(p, cw, ch, quote=True):
    return card(f"""<div style="display: flex; gap: 16px; align-items: flex-start">{cover(p, cw, ch)}
<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 4px; padding-top: 2px">
<span style="font-size: 12px; font-weight: 700; color: var(--aLil)">이어 쓰기</span>
<span style="display: flex; align-items: center; gap: 6px"><b style="font: 700 20px/1.3 {SERIF}">{p[0]}</b>{star() if p[7] else ""}</span>
<span style="display: flex; align-items: center; gap: 6px; font-size: 14px; font-weight: 600">{orb()}{p[2]}</span>
{meta(p[3] + " · " + p[4])}</div></div>
{('<div style="border-left: 2px solid var(--aGoldLine); padding: 2px 0 2px 12px; color: var(--ink2)">' + quote_lines(14, LAST_LINES[1:]) + '</div>') if quote else ""}
{btn("이어 쓰기", icon="pen", h=48)}""", 16)


def a_phone():
    head = (f'<div style="padding: 14px 8px 4px 20px; display: flex; align-items: center; justify-content: space-between">{wordmark()}<span style="display: flex">{iconbtns(*TOOLS)}</span></div>'
            f'<div style="padding: 0 20px 12px"><h1 style="margin: 0; font: 700 30px/1.2 {SERIF}">서재</h1>{meta("진행 중 6 · 보관 1")}</div>')
    shelf = (f'<div style="display: flex; gap: 14px; overflow: hidden; margin-right: -16px">'
             + "".join(shelf_item(p) for p in P6[1:]) + '</div>')
    body = head + (f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 0 16px 16px; display: flex; flex-direction: column; gap: 22px">'
                   f'{a_hero(P[0], 96, 128)}<div style="display: flex; flex-direction: column; gap: 12px">{section_head("진행 중", "보관 1")}{shelf}</div></div>')
    return screen(body + fab("새 프로젝트"))


# 가의 펼친 화면: 첫 그림은 오른쪽 격자가 화면 밖으로 넘치고(3열이 들어갈 폭이 아님) 아래 절반이 비어 「붕 뜬」 느낌(사용자 지적) → 두 안으로 다시.
P6 = P + [("열두 번째 달", "달이 하나 더 뜨는 해의 기록", "2장 · 남은 달", "11월 3일", "원고 2장 · 위키 5", "1", "moon", False, False),
          ("소금길 상단", "사막 소금길을 오가는 상단", "위키 · 상단 규약", "10월 21일", "위키 9", "2", "map", False, False),
          ("등대지기의 편지", "편지로만 이어지는 두 사람", "1장 · 첫 편지", "10월 2일", "원고 1장", "3", "pen", False, False)]


def wide_head():
    return (f'<div style="display: flex; align-items: flex-end; justify-content: space-between">'
            f'<div style="display: flex; flex-direction: column; gap: 4px">{wordmark()}<h1 style="margin: 0; font: 700 30px/1.15 {SERIF}">서재</h1></div>'
            f'<span style="display: flex; margin-right: -10px">{iconbtns(*TOOLS)}</span></div>')


def scroll_note():
    return (f'<span style="position: absolute; right: 8px; bottom: 96px; writing-mode: vertical-rl; font-size: 11px; color: var(--ann); font-weight: 700">↓ 아래로 넘기면 나머지 작품</span>')


def a_wide():
    """펼침 1 · 위 이어 쓰기 띠 + 아래 책장 격자(5열, 아래로 넘김)."""
    p = P[0]
    hero = (f'<div style="display: flex; gap: 20px; align-items: stretch; padding: 16px; border: 1px solid var(--line); border-radius: 16px; background: var(--surf); box-shadow: 0 1px 2px rgba(0,0,0,.06)">'
            f'{cover(p, 120, 160)}<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 4px">'
            f'<span style="font-size: 12px; font-weight: 700; color: var(--aLil)">이어 쓰기</span>'
            f'<span style="display: flex; align-items: center; gap: 6px"><b style="font: 700 22px/1.3 {SERIF}">{p[0]}</b>{star()}</span>'
            f'<span style="display: flex; align-items: center; gap: 6px; font-size: 14px; font-weight: 600">{orb()}{p[2]}</span>{meta(p[3] + " · " + p[4])}'
            f'<span style="flex: 1"></span><div style="border-left: 2px solid var(--aGoldLine); padding: 2px 0 2px 12px; color: var(--ink2)">{quote_lines(14, LAST_LINES[1:])}</div></div>'
            f'<div style="width: 200px; flex: none; display: flex; align-items: flex-end">{btn("이어 쓰기", icon="pen", h=48)}</div></div>')
    grid = "".join(shelf_item(q, 136, 181) for q in P6)
    body = (f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 20px 28px 0; display: flex; flex-direction: column; gap: 18px">{wide_head()}{hero}'
            f'{section_head("진행 중 6", "보관 1")}<div style="display: grid; grid-template-columns: repeat(5, 136px); gap: 20px 26px">{grid}</div></div>'
            + fab("새 프로젝트"))
    return screen(body, w=840, h=760)


def a_wide2():
    """펼침 2 · 왼쪽 이어 쓰기 기둥(높이를 다 씀) + 오른쪽 책장 격자(3열, 아래로 넘김)."""
    p = P[0]
    left = (f'<div style="width: 300px; flex: none; display: flex; flex-direction: column; gap: 16px; padding: 20px 0 24px">'
            f'<div style="display: flex; flex-direction: column; gap: 4px">{wordmark()}<h1 style="margin: 0; font: 700 30px/1.15 {SERIF}">서재</h1>{meta("진행 중 6 · 보관 1")}</div>'
            f'<div style="flex: 1; display: flex; flex-direction: column; gap: 10px; padding: 18px; border: 1px solid var(--line); border-radius: 18px; background: var(--surf); box-shadow: 0 1px 2px rgba(0,0,0,.06)">'
            f'<span style="font-size: 12px; font-weight: 700; color: var(--aLil)">이어 쓰기</span>'
            f'<div style="align-self: center">{cover(p, 180, 240)}</div>'
            f'<span style="display: flex; align-items: center; gap: 6px"><b style="font: 700 21px/1.3 {SERIF}">{p[0]}</b>{star()}</span>'
            f'<span style="display: flex; align-items: center; gap: 6px; font-size: 14px; font-weight: 600">{orb()}{p[2]}</span>{meta(p[3] + " · " + p[4])}'
            f'<span style="flex: 1"></span><div style="border-left: 2px solid var(--aGoldLine); padding: 2px 0 2px 12px; color: var(--ink2)">{quote_lines(14, LAST_LINES[1:])}</div>'
            f'{btn("이어 쓰기", icon="pen", h=48)}</div></div>')
    grid = "".join(shelf_item(q, 136, 181) for q in P6)
    right = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 14px; padding-top: 20px">'
             f'<div style="display: flex; justify-content: flex-end; margin-right: -10px">{iconbtns(*TOOLS)}</div>{section_head("진행 중", "보관 1")}'
             f'<div style="display: grid; grid-template-columns: repeat(3, 136px); gap: 20px 24px">{grid}</div></div>')
    body = (f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 0 28px; display: flex; gap: 28px">{left}{right}</div>'
            + fab("새 프로젝트"))
    return screen(body, w=840, h=760)


# ───────── 나 · 원고 한 장 ─────────
def b_hero(size=19):
    return (f'<div style="display: flex; flex-direction: column; gap: 12px">'
            f'<span style="display: flex; align-items: center; gap: 6px; font-size: 12px; font-weight: 700; color: var(--aLil)">{orb()}유리등 항로 · 3장 · 첫 번째 등</span>'
            f'<div>{quote_lines(size)}</div>'
            f'<span aria-hidden="true" style="width: 36px; height: 1px; background: var(--aGoldLine)"></span>'
            f'<div style="display: flex; gap: 8px; align-items: center"><div style="flex: 1">{btn("이어 쓰기", icon="pen", h=48)}</div>'
            f'<div style="width: 112px">{btn("개요", kind="secondary", h=48)}</div></div>{meta("어제 23:40에 멈춤")}</div>')


def b_row(p, sel=False):
    return (f'<div style="display: flex; gap: 12px; align-items: center; padding: 10px 10px; border-radius: 14px; background: {"var(--selBg, transparent)" if sel else "transparent"}">{cover(p, 40, 54, False)}'
            f'<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">'
            f'<span style="display: flex; align-items: center; gap: 6px; font-size: 15px; font-weight: 700">{p[0]}{star(size=14) if p[7] else ""}</span>'
            f'<span style="font-size: 12px; color: var(--ink2)">마지막: {p[2]}</span>{meta(p[3] + " · " + p[4])}</span>'
            f'<span style="color: var(--ink2)">{ic("chevr", 18)}</span></div>')


def b_phone():
    head = (f'<div style="padding: 14px 8px 0 20px; display: flex; align-items: center; justify-content: space-between">{wordmark()}<span style="display: flex">{iconbtns(*TOOLS)}</span></div>')
    hero = f'<div style="padding: 18px 20px 22px; border-bottom: 1px solid var(--line)">{b_hero()}</div>'
    lst = (f'<div style="padding: 14px 10px 0; display: flex; flex-direction: column; gap: 8px"><div style="padding: 0 6px">{seg(["진행 중 3", "보관 1"], "진행 중 3")}</div>'
           + "".join(b_row(p) for p in P) + '</div>')
    fab = (f'<div style="position: absolute; right: 16px; bottom: 20px"><span style="min-height: 56px; border-radius: 18px; padding: 0 20px 0 16px; background: var(--ink); color: var(--surf); '
           f'display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; box-shadow: 0 4px 12px rgba(0,0,0,.18)">{ic("plus", 22)}새 프로젝트</span></div>')
    return screen(head + hero + lst + fab)


def b_wide():
    p = P[0]
    left = (f'<div style="width: 320px; flex: none; box-sizing: border-box; border-right: 1px solid var(--line); padding: 16px 12px; display: flex; flex-direction: column; gap: 8px">'
            f'<div style="display: flex; align-items: center; justify-content: space-between; padding: 0 4px 0 8px">{wordmark()}<span style="display: flex">{iconbtns(*TOOLS)}</span></div>'
            f'<h1 style="margin: 4px 8px 6px; font: 700 28px/1.2 {SERIF}">서재</h1><div style="padding: 0 6px">{seg(["진행 중 3", "보관 1"], "진행 중 3")}</div>'
            + "".join(b_row(q, q is p) for q in P)
            + f'<div style="padding: 4px 6px"><span style="width: 100%; min-height: 48px; box-sizing: border-box; border: 1.5px dashed var(--line2); border-radius: 14px; display: inline-flex; align-items: center; justify-content: center; gap: 8px; font-size: 14px; font-weight: 600; color: var(--ink2)">{ic("plus", 20)}새 프로젝트</span></div></div>')
    chapters = "".join(f'<div style="display: flex; gap: 12px; align-items: center; padding: 10px 0; border-top: 1px solid var(--line)"><span style="font: 600 12px/1 {SERIF}; color: var(--aGold); width: 28px">{n}</span>'
                       f'<span style="flex: 1; font-size: 14px">{t}</span>{meta(m)}</div>' for n, t, m in (("3장", "첫 번째 등", "어제"), ("2장", "잔향", "12월 5일"), ("1장", "여름별", "12월 1일")))
    right = (f'<div style="flex: 1; min-width: 0; padding: 28px 32px; display: flex; flex-direction: column; gap: 22px">'
             f'<div style="display: flex; gap: 18px; align-items: flex-end">{cover(p, 108, 144)}<div style="display: flex; flex-direction: column; gap: 4px">'
             f'<span style="display: flex; align-items: center; gap: 6px"><b style="font: 700 26px/1.25 {SERIF}">{p[0]}</b>{star()}</span>'
             f'<span style="font-size: 14px; color: var(--ink2)">{p[1]}</span>{meta(p[4])}</div></div>'
             f'{b_hero(18)}<div>{chapters}</div></div>')
    return screen(left + right, w=840, h=760, direction="row")


# ───────── 다 · 작품 격자 ─────────
def c_card(p, w):
    h = int(w * 4 / 3)
    return (f'<div style="display: flex; flex-direction: column; gap: 6px">{cover(p, w, h)}'
            f'<span style="display: flex; align-items: center; gap: 5px; font-size: 14px; font-weight: 700">{p[0]}{orb() if p[8] else ""}{star(size=13) if p[7] else ""}</span>'
            f'<span style="font-size: 12px; color: var(--ink2)">{p[1]}</span>{meta(p[3])}</div>')


def c_continue(p, span_w):
    return (f'<div style="grid-column: 1 / -1; display: flex; gap: 14px; align-items: stretch; padding: 12px; border: 1px solid var(--line); border-radius: 16px; background: var(--surf); box-shadow: 0 1px 2px rgba(0,0,0,.06)">'
            f'{cover(p, 72, 96, False)}<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 3px; justify-content: center">'
            f'<span style="font-size: 12px; font-weight: 700; color: var(--aLil)">이어 쓰기 · {p[0]}</span>'
            f'<b style="display: flex; align-items: center; gap: 6px; font: 700 17px/1.3 {SERIF}">{orb()}{p[2]}</b>'
            f'<span style="font: 400 13px/1.55 {SERIF}; color: var(--ink2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis">하늬 「이건… 제 발자국이 아니에요.」</span>{meta(p[3])}</div>'
            f'<span style="align-self: center; width: 48px; height: 48px; flex: none; border-radius: 999px; background: var(--ink); color: var(--surf); display: inline-flex; align-items: center; justify-content: center" aria-label="이어 쓰기">{ic("pen", 20)}</span></div>')


def c_phone():
    head = (f'<div style="height: 56px; flex: none; display: flex; align-items: center; padding: 0 6px 0 20px"><span style="flex: 1; display: flex; flex-direction: column; gap: 3px">{wordmark(9)}'
            f'<b style="font: 700 20px/1.1 {SERIF}">서재</b></span>{iconbtns(*TOOLS)}</div>')
    cw = 166
    grid = (f'<div style="display: grid; grid-template-columns: repeat(2, {cw}px); gap: 18px 16px">{c_continue(P[0], 348)}'
            + "".join(c_card(p, cw) for p in P) + f'<div>{new_tile(cw, int(cw * 4 / 3))}</div></div>')
    body = head + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px; display: flex; flex-direction: column; gap: 14px">{seg(["진행 중 3", "보관 1"], "진행 중 3")}{grid}</div>'
    return screen(body)


def c_wide():
    cw = 160
    head = (f'<div style="display: flex; align-items: center; gap: 16px"><span style="display: flex; flex-direction: column; gap: 4px">{wordmark()}<b style="font: 700 28px/1.15 {SERIF}">서재</b></span>'
            f'<div style="width: 220px; margin-left: 12px">{seg(["진행 중 3", "보관 1"], "진행 중 3")}</div><span style="flex: 1"></span>{iconbtns(*TOOLS)}</div>')
    grid = (f'<div style="display: grid; grid-template-columns: repeat(4, {cw}px); gap: 22px 24px">'
            f'<div style="grid-column: 1 / -1">{c_continue(P[0], 0).replace("grid-column: 1 / -1; ", "")}</div>'
            + "".join(c_card(p, cw) for p in P) + f'<div>{new_tile(cw, int(cw * 4 / 3))}</div></div>')
    return screen(f'<div style="flex: 1; padding: 24px 28px; display: flex; flex-direction: column; gap: 20px">{head}{grid}</div>', w=840, h=760)


# ───────── 보드 ─────────
OPTIONS = [
    ("가", "표지 책장", "맨 위에 지금 쓰는 작품을 큰 표지 + 마지막 대사 + 이어 쓰기로, 아래는 진행 중 작품의 표지가 책장처럼 가로로. <b>새 프로젝트는 오른쪽 아래 떠 있는 버튼(먹)</b> — 처음엔 책장 첫 칸의 점선 빈칸이라 항목으로 읽히지 않았다(사용자 지적, 고침). 펼친 화면은 첫 그림이 오른쪽으로 넘치고 아래가 비어 다시 그린 두 안. 폰의 책장은 옆으로 넘긴다(셋째 표지가 잘려 보이는 것은 넘길 수 있다는 표시).",
     "Apple Books 「지금 읽는 중」 · Kindle 홈(이어 읽기가 맨 위) · 앱의 표지 기능을 홈의 얼굴로", "펼침 두 안: 1 = 위 이어 쓰기 띠 + 아래 5열 책장, 2 = 왼쪽 이어 쓰기 기둥 + 오른쪽 3열 책장(둘 다 아래로 넘김)", a_phone, [("펼친 화면 1 · 위 띠 + 아래 책장(아래로 넘김)", a_wide), ("펼친 화면 2 · 왼쪽 기둥 + 오른쪽 책장(오른쪽만 아래로 넘김)", a_wide2)], ""),
    ("나", "원고 한 장", "카드 없이 마지막으로 쓴 대사 두 줄을 명조로 크게 — 책상에 펴 둔 원고처럼. 이어 쓰기 · 개요 두 버튼, 아래는 작품마다 「마지막: 몇 장」이 보이는 목록.",
     "iA Writer · Ulysses(글자가 주인공, 장식 최소) · Material 목록-상세", "펼침: 왼쪽 작품 목록 · 오른쪽 고른 작품(표지 · 마지막 대사 · 장 목록)", b_phone, b_wide, ""),
    ("다", "작품 격자", "이어 쓰기는 한 줄 띠로 줄이고, 작품을 3:4 표지 카드 격자로. 작품이 많아질수록 한눈에 들어온다. 새 프로젝트는 격자 마지막 칸.",
     "Material 정규 레이아웃 「피드」(폭에 따라 열 수가 늘어남) · Notion 홈의 최근 카드", "펼침: 네 열 격자, 이어 쓰기 띠는 맨 위 가로 전체", c_phone, c_wide, ""),
]


def option_row(mark, name, lead, ref, wide_note, fphone, fwide, status):
    head = (f'<div style="display: flex; flex-direction: column; gap: 4px"><b style="font: 700 22px/1.3 {SERIF}">{mark} · {name}</b>'
            f'<span style="font-size: 14px; line-height: 1.55; color: var(--ink2); max-width: 1180px">{lead}</span>'
            f'<span style="font-size: 13px; color: var(--ink2)">참고안: {ref} · {wide_note}</span></div>')
    lbl = lambda t: f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">{t}</span>'
    return (f'<section style="display: flex; flex-direction: column; gap: 16px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">{head}'
            f'<div style="display: flex; gap: 32px; align-items: flex-start"><div style="display: flex; flex-direction: column; gap: 8px">{lbl("커버 화면 · 380")}{fphone()}</div>'
            + "".join(f'<div style="display: flex; flex-direction: column; gap: 8px">{lbl(t + " · 840")}{f()}</div>' for t, f in (fwide if isinstance(fwide, list) else [("펼친 화면", fwide)]))
            + '</div></section>')


def build():
    W = 96 + 48 + 380 + 32 + 840 + 32 + 840 + 2
    H = 3296  # 미리보기에서 잰 높이(내용 끝 3292)
    common = ("세 안 공통 — 맨 위 이어 쓰기가 가장 먼저 보이고 누르면 바로 그 장 · 대사 입력으로. 표지는 금 머리카락 액자(사진 표지도 같은 액자), 쓰는 중인 작품엔 발광 구슬, 고정한 작품엔 금 별, 시각 · 분량은 은, 머리말은 라일락. "
              "넓은 면은 먹(이어 쓰기)과 종이. 파일에서 열기 · 설정은 오른쪽 위 아이콘. 범위 밖(쓴 분량 통계 · 목표 · 추천)은 넣지 않았다. 지금 앱(0.1.1.0)의 서재는 「이어 쓰기 카드 + 목록 + FAB」로 나와 가깝지만 표지가 없고 글자가 작다.")
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 세 안 모두 같은 내용(작품 셋, 이어 쓰기 하나)이고 자리와 크기만 다르다. 고를 안이나 섞을 점을 알려 주시면 그때 앱에 반영한다.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1300px">사용자 2026-12-08: 「서재(홈)를 좀 더 '메인 홈'의 성격에 맞게」. 메인 홈 = 앱을 열면 처음 보는 얼굴 — 무엇을 이어서 할지 한눈에, 내 작품들이 「내 것」으로 보이게.
  색은 시안 10 「나」. {common}</p></div>
  {"".join(option_row(*o) for o in OPTIONS)}
</div>
</div>"""
    logic = ("    const X = d ? " + json.dumps(DX | CD) + " : " + json.dumps(LX | CL) + ";\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';' };")
    write(OUT, NAME, page(TITLE, W, H, body, logic))
    return NAME, (W, H)


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    print(json.dumps(dict([build()]), ensure_ascii=False))
