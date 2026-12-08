"""13 · 사이드 패널 두 개 — 서재(홈) 패널 · 프로젝트 패널 (확인 대기).

사용자 2026-12-08:
- 「서재에 패널을 두는 편이 좋을 것 같아. 독 기능을 거기서 대체하는 거지.」 서재 패널 = 프로젝트들의 아카이브:
  홈(서재) · 즐겨찾기(즐겨찾기한 프로젝트) · 아이디어 노트 / 조사 노트 · (추가 예정) · 가린 항목 · 설정
- 답(같은 날): 「조사 노트 정도로 해 두는 게 좋을 것 같네. 아이디어 노트는 빼자」 — 조사 노트는 일반 문서(위키식 보기) · 노드 두 종류. 「프로젝트만 가리는 걸로」.
- 프로젝트 패널: 「'찾기' 항목을 검색 바로 바꾸고, 그 위에 둥근 사각형 버튼 3개 — 홈 · 프로젝트 설정 · 프로젝트 즐겨찾기 토글(아이콘만)」
- 「가리기/가리기 해제에도 삭제와 마찬가지로 확인 매커니즘이 필요할 것 같아」(시안 15를 보던 중) → 3부.
- 가리기(앞 답): 숨긴 항목 보기 → 생체 인증 팝업이 저절로 → 5분 넘게 쓰지 않으면 다시 잠김, 캡처 · 최근 앱 미리보기 막음.
색은 시안 10 「나」, 서재는 시안 11 「가」, 즐겨찾기 · 표지는 시안 12 2차. 참고안: research/side-panels.md
실행: design/features 에서 `python3 gen/panels.py project`
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, screen, topbar  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX, star, meta  # noqa: E402
from home import cover as icon_cover, P, CL, CD, PLAN_NA, wordmark, section_head  # noqa: E402
from confirm import photo_cover, VB_MINE, hero, shelf_item, shelf, fab, FILL, menu  # noqa: E402

IC.setdefault("finger", '<path d="M7.5 9.5a4.5 4.5 0 0 1 9 0v2.5c0 2-.4 4-1.3 5.8"/><path d="M12 9.5v3c0 2.6-.8 5-2.2 7"/><path d="M4.8 8.2A7.5 7.5 0 0 1 19.5 10v1.5"/><path d="M9.6 12.5c0 2.3-.7 4.4-2 6.2"/><path d="M19.2 15.2c-.2 1.3-.6 2.6-1.1 3.8"/>')
IC.setdefault("lock2", '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>')

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/Panels.dc.html"
TITLE = "13 · 사이드 패널 두 개 · 서재 패널(아카이브) · 프로젝트 패널(홈 · 설정 · 즐겨찾기 + 찾기 막대) · 가리기 확인 (3부 확인 대기)"


# ───────── 패널 조각(검은 띠, 지금 패널과 같은 모양) ─────────
def nav(icon, label, sel=False, trail="", dim=False):
    bg = "background: rgba(196,184,244,.16); box-shadow: inset 3px 0 0 var(--aVioB);" if sel else ""
    op = "opacity: .55;" if dim else ""
    t = f'<span style="margin-left: auto; font-size: 12px; font-weight: 600; color: var(--onInv2)">{trail}</span>' if trail else ""
    return (f'<div style="min-height: 48px; margin: 0 8px; border-radius: 12px; {bg}{op} display: flex; align-items: center; gap: 16px; padding: 0 14px; font-size: 15px; font-weight: 700">'
            f'<span style="color: var(--aLilB); display: inline-flex">{ic(icon, 20)}</span>{label}{t}</div>')


def plabel(t):
    return f'<div style="padding: 14px 24px 4px; font-size: 12px; font-weight: 600; color: var(--aLilB)">{t}</div>'


def pdoc(t):
    return f'<div style="min-height: 40px; display: flex; align-items: center; padding: 0 16px 0 50px; font-size: 14px; color: var(--onInv2)">{t}</div>'


def divider():
    return '<div style="height: 1px; margin: 8px 20px; background: rgba(255,255,255,.12)"></div>'


def panel(inner):
    return (f'<div style="position: absolute; inset: 0; background: rgba(0,0,0,.32)"></div>'
            f'<div style="position: absolute; left: 0; top: 0; bottom: 0; width: 300px; background: var(--inv); color: var(--onInv); display: flex; flex-direction: column; padding: 14px 0 18px; border-radius: 0 20px 20px 0">{inner}</div>')


def square(icon, label, on=False, gold=False):
    """둥근 직사각형 아이콘 버튼. 셋이 패널 폭을 똑같이 나눈다(높이 40 — 누르는 영역은 위아래 여백까지 48, 글자 없음 — 이름은 aria-label · 길게 누르면 툴팁)."""
    col = "var(--aGoldB)" if gold else "var(--onInv)"
    extra = FILL if on else ""
    return (f'<span aria-label="{label}" role="button" style="flex: 1; min-width: 0; height: 40px; box-sizing: border-box; border-radius: 12px; '
            f'border: 1px solid rgba(255,255,255,.16); background: rgba(255,255,255,.04); color: {col}; display: inline-flex; align-items: center; justify-content: center">{ic(icon, 20, 1.8, extra)}</span>')


# ───────── 서재 ─────────
def lib_head2():
    return (f'<div style="padding: 10px 8px 4px 6px; display: flex; align-items: center; gap: 4px">'
            f'<span aria-label="사이드 패널 열기" style="width: 44px; height: 44px; display: inline-flex; align-items: center; justify-content: center">{ic("menu", 22)}</span>'
            f'<span style="flex: 1">{wordmark()}</span>'
            f'<span aria-label="파일에서 열기" style="width: 44px; height: 44px; display: inline-flex; align-items: center; justify-content: center">{ic("down", 22)}</span></div>'
            f'<div style="padding: 0 20px 10px"><h1 style="margin: 0; font: 700 30px/1.2 {SERIF}">서재</h1>{meta("진행 중 3 · 보관 1")}</div>')


def lib_body():
    items = [shelf_item(icon_cover(P[1], 104, 138), P[1][0], P[1][3], starred=True),
             shelf_item(photo_cover(VB_MINE, 104, 138), "유리등 항로", "방금"),
             shelf_item(icon_cover(P[2], 104, 138), P[2][0], P[2][3])]
    return (lib_head2() + f'<div style="padding: 0 16px; display: flex; flex-direction: column; gap: 22px">{hero(photo_cover(VB_MINE, 96, 128))}'
            f'<div style="display: flex; flex-direction: column; gap: 12px">{section_head("진행 중", "보관 1")}{shelf(items)}</div></div>' + fab())


def l_closed():
    return screen(lib_body())


def lib_panel(sel="서재"):
    head = (f'<div style="padding: 8px 24px 16px; display: flex; flex-direction: column; gap: 6px">'
            f'<span style="font: 600 11px/1 {SERIF}; letter-spacing: .28em; color: var(--aGoldB)">CIVILIGHT</span>'
            f'<b style="font: 700 22px/1.25 {SERIF}">서재</b><span style="width: 48px; height: 1px; margin-top: 4px; background: var(--aGoldB)"></span></div>')
    slot = ('<div style="min-height: 44px; margin: 4px 16px; border: 1.5px dashed rgba(255,255,255,.22); border-radius: 12px; display: flex; align-items: center; justify-content: center; '
            'font-size: 12px; color: var(--onInv2)">추가 예정 (시안에만 보이는 자리)</div>')
    inner = (head
             + nav("home", "서재", sel == "서재", "진행 중 3")
             + nav("star", "즐겨찾기", sel == "즐겨찾기", "1")
             + nav("lib", "조사 노트", sel == "조사", "문서 · 노드")
             + slot + divider()
             + nav("lock2", "가린 항목", sel == "가린")
             + '<div style="flex: 1"></div>' + nav("set", "설정"))
    return panel(inner)


def l_open():
    return screen(lib_body() + lib_panel())


def l_auth():
    """「가린 항목」을 누르면 바로 생체 인증(시스템 창). 사용자가 따로 요청하지 않는다."""
    sheet = (f'<div style="position: absolute; inset: 0; z-index: 6; background: rgba(0,0,0,.45); display: flex; flex-direction: column; justify-content: flex-end">'
             f'<div style="background: var(--surf); border-radius: 28px 28px 0 0; padding: 28px 24px 30px; display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center">'
             f'<b style="font-size: 20px">가린 항목 보기</b><span style="font-size: 14px; color: var(--ink2)">Civilight Pro</span>'
             f'<span style="margin: 18px 0 6px; width: 64px; height: 64px; border-radius: 999px; background: var(--sc); color: var(--ink); display: inline-flex; align-items: center; justify-content: center">{ic("finger", 34, 1.6)}</span>'
             f'<span style="font-size: 14px; color: var(--ink2)">지문 센서를 터치하세요</span>'
             f'<div style="align-self: stretch; display: flex; justify-content: space-between; margin-top: 18px; font-size: 15px; font-weight: 600"><span>PIN 사용</span><span>취소</span></div></div></div>')
    note = ('<div style="position: absolute; left: 12px; right: 12px; top: 12px; z-index: 7; font-size: 12px; line-height: 1.5; color: #fff; background: rgba(32,32,32,.86); border-radius: 10px; padding: 8px 10px">'
            '시안 주석: 패널의 「가린 항목」을 누르면 이 시스템 창이 저절로 뜬다(따로 누를 버튼 없음). 지문이 없는 기기는 기기 잠금 PIN · 패턴으로.</div>')
    return screen(lib_body() + lib_panel("가린") + sheet + note)


def l_hidden():
    rows = "".join(
        f'<div style="display: flex; gap: 14px; align-items: center; padding: 10px 4px; border-bottom: 1px solid var(--line)">{icon_cover(p, 48, 64, False)}'
        f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><b style="font: 700 16px/1.3 {SERIF}">{t}</b><span style="font-size: 12px; color: var(--ink2)">{d}</span>{meta(w)}</span>'
        f'<span style="color: var(--ink2)">{ic("morev", 20, 2.4)}</span></div>'
        for p, t, d, w in ((P[2], "밤의 서고", "아직 보여 주고 싶지 않은 이야기", "12월 6일"), (P[1], "편지 묶음", "개인 기록", "11월 30일")))
    bar = topbar("가린 항목", menu=True, right=(("lock2", "지금 잠그기", None),))
    banner = (f'<div style="margin: 4px 16px 8px; padding: 10px 12px; border-radius: 12px; background: var(--tVio); display: flex; gap: 10px; align-items: flex-start; font-size: 13px; line-height: 1.5">'
              f'<span style="color: var(--aVio); display: inline-flex; padding-top: 1px">{ic("lock2", 18)}</span>'
              f'<span>잠금이 풀려 있어요. <b>5분 동안 보거나 고치지 않으면 다시 잠겨요.</b> 이 화면과 가린 프로젝트는 화면 캡처 · 최근 앱 미리보기에 나오지 않아요.</span></div>')
    return screen(bar + banner + f'<div style="padding: 0 16px">{rows}</div>')


# ───────── 프로젝트 패널 ─────────
def overview_bg():
    return (topbar("유리등 항로", menu=True)
            + f'<div style="padding: 8px 16px; display: flex; gap: 16px; align-items: flex-start">{photo_cover(VB_MINE, 96, 128)}'
              f'<div style="display: flex; flex-direction: column; gap: 6px"><b style="font: 700 24px/1.2 {SERIF}">유리등 항로</b>'
              f'<span style="font-size: 14px; color: var(--ink2)">안개 바다를 건너는 등대선의 견습 항해사 이야기.</span></div></div>')


def p_panel():
    head = (f'<div style="padding: 8px 24px 14px; display: flex; flex-direction: column; gap: 6px">'
            f'<b style="font: 700 21px/1.25 {SERIF}">유리등 항로</b><span style="width: 48px; height: 1px; margin-top: 4px; background: var(--aGoldB)"></span></div>')
    squares = (f'<div style="display: flex; gap: 8px; padding: 0 16px 12px">'
               + square("home", "서재로") + square("set", "프로젝트 설정") + square("star", "즐겨찾기 해제 (지금 켜짐)", on=True, gold=True) + '</div>')
    search = (f'<div style="margin: 0 16px 10px; min-height: 52px; box-sizing: border-box; border: 1px solid rgba(255,255,255,.22); border-radius: 14px; padding: 0 14px; '
              f'display: flex; align-items: center; gap: 10px; font-size: 15px; color: var(--onInv2)">{ic("search", 20)}<span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis">이 프로젝트에서 찾기</span></div>')
    inner = (head + squares + search
             + nav("home", "개요", True) + nav("pen", "원고") + nav("nodes", "노드") + nav("wiki", "위키") + nav("star", "즐겨찾기", trail="2")
             + plabel("장") + pdoc(f'<span style="font: 600 14px/1 {SERIF}; color: var(--aGoldB)">1장</span>&nbsp;· 첫 번째 등')
             + plabel("최근 위키 문서") + pdoc("등불조합") + pdoc("무진")
             + '<div style="flex: 1"></div>' + nav("set", "앱 설정"))
    return screen(overview_bg() + panel(inner))


def p_settings():
    def row(icon, t, sub="", danger=False):
        c = "var(--err, #B3261E)" if danger else "var(--ink)"
        s = f'<span style="font-size: 12px; color: var(--ink2)">{sub}</span>' if sub else ""
        return (f'<div style="min-height: 56px; display: flex; align-items: center; gap: 14px; padding: 6px 4px; border-bottom: 1px solid var(--line); color: {c}">'
                f'<span style="width: 36px; height: 36px; flex: none; border-radius: 10px; background: var(--sc); display: inline-flex; align-items: center; justify-content: center; color: {c}">{ic(icon, 18)}</span>'
                f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 600">{t}</span>{s}</span>'
                f'<span style="color: var(--ink2)">{ic("chevr", 18)}</span></div>')
    cov = (f'<div style="display: flex; gap: 14px; align-items: center; padding: 4px 4px 14px; border-bottom: 1px solid var(--line)">{photo_cover(VB_MINE, 72, 96)}'
           f'<span style="flex: 1; display: flex; flex-direction: column; gap: 4px"><b style="font: 700 18px/1.3 {SERIF}">유리등 항로</b><span style="font-size: 13px; color: var(--ink2)">안개 바다를 건너는 등대선의 견습 항해사 이야기.</span></span></div>')
    body = (topbar("프로젝트 설정", back=" ")
            + f'<div style="padding: 0 16px; display: flex; flex-direction: column">{cov}'
              + row("edit", "이름 · 한 줄 소개") + row("file", "표지", "넓은 16:9 → 선반 3:4 이어서")
              + row("list", "분류", "추가 · 이름 · 순서") + row("star", "즐겨찾기", "켜짐")
              + row("down", "파일로 내보내기") + row("lock2", "가리기", "서재와 검색에서 숨기고 잠금")
              + row("arch", "보관") + row("x", "프로젝트 지우기", danger=True) + '</div>')
    return screen(body)


# ───────── 가리기 · 해제 확인 ─────────
def confirm_dlg(title, cover_p, name, lines, ok, scrim=True):
    body = "".join(f'<span style="font-size: 14px; line-height: 1.5; color: var(--ink2)">{t}</span>' for t in lines)
    return (f'<div style="position: absolute; inset: 0; z-index: 6; background: rgba(0,0,0,.36); display: flex; align-items: center; justify-content: center">'
            f'<div style="width: 316px; background: var(--surf); border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 12px">'
            f'<b style="font-size: 20px">{title}</b>'
            f'<div style="display: flex; gap: 12px; align-items: center">{cover_p}<b style="font: 700 16px/1.3 {SERIF}">{name}</b></div>{body}'
            f'<div style="display: flex; justify-content: flex-end; gap: 8px"><span style="min-height: 44px; padding: 0 16px; display: inline-flex; align-items: center; font-weight: 600">취소</span>'
            f'<span style="min-height: 44px; padding: 0 18px; border-radius: 999px; background: var(--ink); color: var(--surf); display: inline-flex; align-items: center; font-weight: 700">{ok}</span></div></div></div>')


def h_confirm():
    dlg = confirm_dlg("이 프로젝트를 가릴까요?", photo_cover(VB_MINE, 36, 48), "유리등 항로",
                      ["서재 · 즐겨찾기 · 찾기에서 사라지고, 서재 패널의 「가린 항목」에서 지문 · PIN으로만 열려요.",
                       "앱 안의 잠금일 뿐 파일을 암호화하지는 않아요. 이미 내보낸 파일은 가려지지 않아요."], "가리기")
    return p_settings()[:-6] + dlg + "</div>"


def h_menu():
    m = menu([("file", "열기", None, None), ("lock2", "가리기 풀기", None, None), ("x", "지우기", "var(--err, #B3261E)", "var(--err, #B3261E)")],
             "right: 16px; top: 196px; width: 200px")
    return l_hidden()[:-6] + m + "</div>"


def h_unhide():
    dlg = confirm_dlg("가리기를 풀까요?", icon_cover(P[2], 36, 48, False), "밤의 서고",
                      ["서재 · 찾기에 다시 보이고, 지문 · PIN 없이 열려요."], "가리기 풀기")
    return l_hidden()[:-6] + dlg + "</div>"


# ───────── 보드 ─────────
def frame(label, f):
    return f'<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 12px; font-weight: 700; color: var(--ink2)">{label}</span>{f()}</div>'


def part(no, name, lead, ask, frames):
    head = (f'<div style="display: flex; flex-direction: column; gap: 6px"><b style="font: 700 22px/1.3 {SERIF}">{no} · {name}</b>'
            f'<span style="font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1500px">{lead}</span>'
            f'<span style="align-self: flex-start; font-size: 14px; line-height: 1.5; padding: 8px 12px; border-radius: 10px; background: var(--tVio); color: var(--ink); max-width: 1500px"><b>확인해 주실 것</b> — {ask}</span></div>')
    return (f'<section style="display: flex; flex-direction: column; gap: 18px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">{head}'
            f'<div style="display: flex; gap: 32px; align-items: flex-start">{"".join(frame(l, f) for l, f in frames)}</div></section>')


PARTS = [
    ("1", "서재 패널 — 프로젝트들의 아카이브",
     "서재 위 막대 왼쪽에 ☰(사이드 패널 열기)를 더한다. 오른쪽 위 설정 아이콘은 패널로 옮기고, 파일 열기만 남긴다. 패널: 서재(지금) · 즐겨찾기(즐겨찾기한 프로젝트) · 조사 노트(일반 문서 — 위키식 보기 · 노드, 두 종류) · (추가 예정 자리 — 앱에는 그리지 않음) · 구분선 · 가린 항목 · 아래 끝에 설정. "
     "「가린 항목」을 누르면 생체 인증 창이 저절로 뜨고(③), 풀리면 가린 프로젝트 목록(④). 가리는 단위는 프로젝트만. 5분 동안 보거나 고치지 않으면 다시 잠기고, 이 화면은 캡처 · 최근 앱 미리보기에 나오지 않는다. 위 막대 자물쇠로 바로 잠글 수도 있다.",
     "(답 반영) 아이디어 노트는 빼고 조사 노트만 — 일반 문서(위키식 보기) · 노드 두 종류. 가리기는 프로젝트만. 조사 노트 안쪽 화면은 위키 입력을 고친 뒤 따로 그린다.",
     [("① 서재 · ☰ 더함(설정은 패널로)", l_closed), ("② 서재 패널", l_open), ("③ 가린 항목 → 생체 인증이 저절로", l_auth), ("④ 풀린 가린 항목(5분 뒤 다시 잠김)", l_hidden)]),
    ("2", "프로젝트 패널 — 홈 · 프로젝트 설정 · 즐겨찾기 + 찾기 막대",
     "「← 서재」 글자 링크와 「찾기」 항목을 없애고, 작품 이름 아래에 패널 폭을 똑같이 나눈 둥근 직사각형 아이콘 버튼 셋(서재로 · 프로젝트 설정 · 즐겨찾기 토글 — 켜지면 금으로 채움), 그 아래 찾기 막대. "
     "나머지(개요 · 원고 · 노드 · 위키 · 즐겨찾기 탭 · 장 · 최근 위키 문서)는 그대로, 아래 끝 「설정」은 프로젝트 설정과 헷갈리지 않게 「앱 설정」으로. "
     "프로젝트 설정(②)은 지금 서재 메뉴 · 개요에 흩어진 것(이름 · 소개, 표지, 분류, 내보내기, 보관)을 한 화면에 모으고 즐겨찾기 · 가리기 · 지우기를 더한 것.",
     "세 버튼의 순서와 자리(작품 이름 아래), 「앱 설정」 이름, 프로젝트 설정 화면에 모을 항목.",
     [("① 프로젝트 패널", p_panel), ("② 프로젝트 설정", p_settings)]),
    ("3", "가리기 · 가리기 풀기 — 지우기처럼 늘 확인",
     "사용자: 「가리기/가리기 해제에도 삭제와 마찬가지로 확인 매커니즘이 필요할 것 같아」. 가리기는 프로젝트 설정 › 가리기(①), 풀기는 가린 항목 목록의 ⋮ › 가리기 풀기(②). 둘 다 지우기와 같은 모양의 확인 창을 거친다. "
     "지우기와 달리 되돌릴 수 있는 일이라 확인 버튼은 빨강이 아니라 먹. 가리기 창에는 「앱 안의 잠금일 뿐 암호화가 아님 · 내보낸 파일은 가려지지 않음」을 한 번 알린다. 풀기는 이미 지문 · PIN으로 연 목록 안에서만 할 수 있어 다시 묻지 않는다.",
     "① 확인 창 문구 둘, ② 확인 버튼을 먹(되돌릴 수 있음)으로 — 지우기만 빨강, ③ 풀 때 지문 · PIN을 한 번 더 묻지 않기(이미 열린 목록 안이라서).",
     [("① 프로젝트 설정 › 가리기 → 확인", h_confirm), ("② 가린 항목 › ⋮", h_menu), ("③ 가리기 풀기 → 확인", h_unhide)]),
]


def build():
    W = 48 + 24 + 380 * 4 + 32 * 3 + 24 + 48 + 2
    H = 3434  # 미리보기에서 잰 높이(3부 끝 3386 + 48)
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 패널은 두 모드 모두 반대 색 띠(라이트 = 검은 띠, 다크 = 흰 띠). 확인해 주실 것은 보라 띠에.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1500px">사용자 2026-12-08: 「서재에 패널을 두는 편이 좋을 것 같아. 독 기능을 거기서 대체하는 거지」 · 「'찾기' 항목을 검색 바로 바꾸고, 그 위에 둥근 사각형 버튼 3개」.
  조사 노트와 가리기는 지금 범위(docs/00-scope.md) 밖이라, 확인되면 범위 문서를 고친다. 색은 시안 10 「나」, 서재는 시안 11 「가」, 즐겨찾기 · 표지는 시안 12 2차.</p></div>
  {"".join(part(*p) for p in PARTS)}
</div>
</div>"""
    logic = ("    const X = d ? " + json.dumps(DX | CD) + " : " + json.dumps(LX | CL) + ";\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';' };")
    write(OUT, NAME, page(TITLE, W, H, body, logic))
    return NAME, (W, H)


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    print(json.dumps(dict([build()]), ensure_ascii=False))
