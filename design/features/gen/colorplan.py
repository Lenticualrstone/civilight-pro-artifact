"""9 · 색 배치 시안 (확인 대기) — 넓은 버튼 두 개(이어 쓰기 · 새로 추가)와 보라의 자리.

사용자 2026-12-08: 「이어 쓰기 버튼, 새로 추가 버튼에 전부 보라를 적용하니까 검은색이 거의 없어서 하얀색/보라색 투톤 조합으로 인식」.
검정 · 하양이 주색, 회색(은색) · 보라 · 금은 보조 · 강조. 앱 0.1.1.0은 보라를 거의 다 빼서 지나쳤다.
같은 화면(flow.py 빌더)을 색 변수만 바꿔 네 안으로 나란히 둔다. 라이트/다크는 위 띠에서.
실행: design/features 에서 `python3 gen/colorplan.py project`
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import flow as F  # noqa: E402
from flow import btn, fab, seg  # noqa: E402
from lib import page, toolstrip, ic, SANS, SERIF, write  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/ColorPlan.dc.html"
TITLE = "9 · 색 배치 시안 · 넓은 버튼과 보라의 자리 (확인 대기)"

INK = "--actWide: var(--ink); --onActWide: var(--surf)"
INK_FAB = "--actFab: var(--ink); --onActFab: var(--surf)"
PAPER_FAB = "--actFab: var(--surf); --onActFab: var(--ink); --fabBorder: 1px solid var(--line)"
NO_VIOLET = ("--act: var(--ink); --onAct: var(--surf); --sel: var(--sc2); --onSel: var(--ink); --invSel: var(--onInv2); "
             "--onInvSel: var(--inv); --focus: var(--ink); --tstAct: var(--ink); --p: var(--ink)")

# (기호, 이름, 한 줄, CSS 변수 덮어쓰기, 보라가 남는 곳, 앱 상태)
OPTIONS = [
    ("가", "0.1.0.0 · 넓은 버튼 둘 다 보라", "이어 쓰기 · 새로 추가가 모두 보라 → 하양 + 보라 투톤으로 읽힘(사용자 지적)", "",
     "넓은 버튼 · + · 보내기 · 선택 · 링크 전부", "지금 0.1.0.0"),
    ("나", "0.1.1.0 · 보라를 거의 다 뺌", "주 버튼 · 보내기 · 선택까지 먹, +는 흰 종이 → 보라가 사라져 지나침(잘못 고친 것)", f"{NO_VIOLET}; {PAPER_FAB}",
     "링크 · 각주 번호 · 화자 링(순간)만", "지금 0.1.1.0"),
    ("다", "제안 · 넓은 버튼 둘 = 먹, 보라는 동작 · 선택", "이어 쓰기 · 새로 추가 = 먹(검정이 화면의 주인), 보내기 · 고른 것 표시 · 사이드 패널 선택 · 링크 = 보라", f"{INK}; {INK_FAB}",
     "보내기 · 선택 표시 · 패널 선택 · 링크 · 각주 · 화자 링", "추천"),
    ("라", "대안 · 이어 쓰기 = 먹, + = 보라", "가장 큰 면(이어 쓰기)만 먹으로, 떠 있는 + 하나는 보라로 남김", INK,
     "+ · 보내기 · 선택 표시 · 패널 선택 · 링크 · 각주 · 화자 링", ""),
]

PHONE_W, PHONE_H = 380, 820


def phone(label, html):
    return (f'<div style="width: {PHONE_W}px; flex: none; display: flex; flex-direction: column; gap: 8px">'
            f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">{label}</span>{html}</div>')


def chips(style):
    """이 안에서 각 역할이 무슨 색인지 한 줄로."""
    sel = ('<span style="display: inline-flex; align-items: center; min-height: 32px; padding: 0 12px; border-radius: 999px; '
           'background: var(--sel); color: var(--onSel); font-size: 13px; font-weight: 600">고른 것</span>')
    send = ('<span aria-hidden="true" style="width: 36px; height: 36px; border-radius: 999px; background: var(--act); color: var(--onAct); '
            'display: inline-flex; align-items: center; justify-content: center">' + ic("send", 18) + '</span>')
    link = '<span style="font-size: 14px; font-weight: 600; color: var(--ann)">소속 등불조합</span>'
    return (f'<div style="{style}; display: flex; flex-wrap: wrap; align-items: center; gap: 12px; padding: 12px 14px; '
            f'border: 1px solid var(--line); border-radius: 14px; background: var(--surf)">'
            f'<div style="width: 150px">{btn("이어 쓰기", icon="pen", h=40)}</div>'
            f'<div style="position: relative; width: 150px; height: 56px">{fab("새 문서").replace("right: 16px; bottom: 20px", "right: 0; bottom: 0")}</div>'
            f'{send}{sel}{link}</div>')


def option_row(mark, name, lead, style, violet, status):
    badge = (f'<span style="margin-left: 10px; font-size: 12px; font-weight: 700; padding: 3px 10px; border-radius: 999px; '
             f'border: 1px solid var(--line2); color: var(--ink)">{status}</span>' if status else "")
    head = (f'<div style="display: flex; flex-direction: column; gap: 4px">'
            f'<div style="display: flex; align-items: center"><b style="font: 700 22px/1.3 {SERIF}">{mark} · {name}</b>{badge}</div>'
            f'<span style="font-size: 14px; line-height: 1.55; color: var(--ink2)">{lead}</span>'
            f'<span style="font-size: 13px; line-height: 1.5; color: var(--ink2)">보라가 남는 곳: {violet}</span></div>')
    screens = (phone("서재", F.scr_library()) + phone("개요", F.scr_overview()) + phone("원고 · 대사 입력", F.scr_editor())
               + phone("사이드 패널", F.scr_overview(overlay=F.drawer("개요"))))
    return (f'<section style="{style}; display: flex; flex-direction: column; gap: 16px; padding: 24px; border: 1px solid var(--line); '
            f'border-radius: 20px; background: var(--bg)">{head}{chips(style)}'
            f'<div style="display: flex; gap: 32px; align-items: flex-start">{screens}</div></section>')


def build():
    W = 96 + 4 * PHONE_W + 3 * 32 + 48 + 2
    ROW_H = 24 + 96 + 16 + 82 + 16 + 30 + PHONE_H + 24
    H = 48 + 36 + 110 + len(OPTIONS) * (ROW_H + 28) + 48
    rows = "".join(option_row(*o) for o in OPTIONS)
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 네 안은 같은 화면이고 색 역할만 다르다. 고를 안(또는 섞을 점)을 알려 주시면 그때 앱에 반영한다.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1400px">사용자 2026-12-08: 「이어 쓰기 · 새로 추가 버튼이 전부 보라라 검은색이 거의 없어서 하얀색/보라색 투톤으로 읽혔다」. 검정 · 하양이 주색, 회색(은색) · 보라 · 금은 보조 · 강조.
  가 = 지금 0.1.0.0, 나 = 지금 0.1.1.0(보라를 지나치게 뺌), 다 · 라 = 새 안. 막대 모양(회색 홈 위 흰 알약)은 네 안 모두 같다.</p></div>
  {rows}
</div>
</div>"""
    write(OUT, NAME, page(TITLE, W, H, body, "    return { ...base };"))
    return NAME, (W, H)


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    print(json.dumps(dict([build()]), ensure_ascii=False))
