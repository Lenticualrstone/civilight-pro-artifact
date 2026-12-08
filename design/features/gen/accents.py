"""10 · 강조색 여럿의 역할 분담 (확인 대기) — 탐정 테마의 캐릭터 색을 한 화면에 함께.

사용자 2026-12-08: 「악센트를 너무 단색으로 적용하려는 경향 — 한 화면에 2개 이상의 악센트가 나타나는 경우가 거의 없다.
캐릭터 테마의 취지에서 벗어나 단일 화면에 단일 색상을 배정하는 효과」.
강조 계열(사용자 답): 라일락 은빛 · 보라 · 금(소매 · 금속 장식의 회갈색 브러시드 메탈) · 남보라, 완전한 은빛(회색), 보랏빛 발광.
색 값은 research/multi-accent.md (사용자 그림에서 다시 뽑음, 그림은 저장소에 넣지 않음).
넓은 면(이어 쓰기 · + 버튼 · 바탕)은 9번 시안 「다」처럼 먹 · 종이. 강조는 선 · 점 · 글자 · 작은 아이콘으로만.
실행: design/features 에서 `python3 gen/accents.py project`
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import flow as F  # noqa: E402
from flow import btn, fab, seg, topbar, screen, scroll, card  # noqa: E402
from lib import page, toolstrip, ic, SANS, SERIF, write  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/Accents.dc.html"
TITLE = "10 · 강조색 여럿의 역할 분담 · 탐정 테마 (나 선택 · 금 톤 확인 대기)"

# 강조 역할 변수 (라이트 / 다크). B = 반대 색 띠(라이트의 검은 띠, 다크의 흰 띠) 위에 쓰는 값.
LX = {"aSil": "#6F727A", "aSilLine": "#ADB0B7", "aLil": "#6E6491", "aLilB": "#BDB6CF",
      "aVio": "#4B3AA6", "onVio": "#fcfcfc", "aVioB": "#C4B8F4", "aGlow": "#6C46C4",
      "aInd": "#3A4A8C", "aIndB": "#8FB2F2", "aGold": "#7D6E5F", "aGoldLine": "#A08F7C", "aGoldB": "#C2AE98",
      "tLil": "#EFECF6", "tVio": "#F1EEFB", "tInd": "#ECEEF7", "tGold": "#F4F1EA", "tPanel": "rgba(196,184,244,.16)"}
DX = {"aSil": "#ADB0B7", "aSilLine": "#5E6168", "aLil": "#BDB6CF", "aLilB": "#6E6491",
      "aVio": "#C4B8F4", "onVio": "#1E1A36", "aVioB": "#4B3AA6", "aGlow": "#8F72E6",
      "aInd": "#8FB2F2", "aIndB": "#3A4A8C", "aGold": "#C2AE98", "aGoldLine": "#A08F7C", "aGoldB": "#7D6E5F",
      "tLil": "#24212E", "tVio": "#251F3D", "tInd": "#1E2333", "tGold": "#262319", "tPanel": "rgba(75,58,166,.14)"}

ROLE = {"aVio": "보라", "aVioB": "보라", "aGlow": "발광", "aInd": "남보라", "aIndB": "남보라",
        "aGold": "금", "aGoldLine": "금", "aGoldB": "금", "aLil": "라일락", "aLilB": "라일락", "aSil": "은", "aSilLine": "은"}
ORDER = ["보라", "남보라", "금", "라일락", "발광", "은"]
CHROMA = ["보라", "남보라", "금", "라일락", "발광"]

INK = "--actWide: var(--ink); --onActWide: var(--surf); --actFab: var(--ink); --onActFab: var(--surf)"
# (기호, 이름, 한 줄, 변수 덮어쓰기, 배지)
PLANS = [
    ("가", "작은 표식만", "강조는 선 · 점 · 글자 · 작은 아이콘. 옅은 면도 쓰지 않는다. 종이 위에 색이 점점이 흩어진 정도.",
     f"{INK}", ""),
    ("나", "표식 + 옅은 면", "가에 더해 고른 칩 · 인포박스 머리 · 고른 노드 · 패널의 지금 항목에 같은 계열의 아주 옅은 바탕을 깐다. "
     "<b>링크(나무위키식 다른 문서 링크)는 평소엔 남보라 글자 + 밑줄만, 누르거나 가리키는 동안에만 옅은 면</b> — 보드의 링크를 눌러 보세요(사용자 2026-12-08).",
     f"{INK}; --chipBg: var(--tLil); --infoHeadBg: var(--tGold); --nodeSelBg: var(--tVio); --linkBg: var(--tInd); --panelCurBg: var(--tPanel)", "선택 · 사용자 2026-12-08"),
]

PHONE_W, PHONE_H = 380, 820


# ───────── 작은 조각 ─────────
def meta(t):
    return f'<span style="font-size: 12px; color: var(--aSil)">{t}</span>'


def link(t):
    """나무위키식 다른 문서 링크. 평소엔 남보라 글자 + 밑줄만, 누르거나 가리킬 때만 옅은 면(--linkBg)."""
    return (f'<span class="cvlink" tabindex="0" role="link" style="color: var(--aInd); border-radius: 4px; padding: 0 2px; '
            f'text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px">{t}</span>')


def fn(n):
    return f'<sup style="color: var(--aInd); font-size: 11px; font-weight: 700; margin-left: 1px">[{n}]</sup>'


def star(var="--aGoldLine", size=16):
    return f'<span aria-label="고정" style="color: var({var}); display: inline-flex">{ic("star", size)}</span>'


def orb(ring="--aGoldLine", size=9):
    """「쓰는 중」 구슬: 발광 보라 속 + 금 테. 평면 점(빛 번짐 없음, 움직이지 않음)."""
    return (f'<span aria-hidden="true" style="width: {size}px; height: {size}px; flex: none; border-radius: 999px; background: var(--aGlow); '
            f'box-shadow: 0 0 0 1.5px var({ring})"></span>')


def cover(letter, w=44, h=58, frame="--aGoldLine"):
    """표지 썸네일: 금 머리카락 액자(1px) 안에 종이 면."""
    return (f'<span style="width: {w}px; height: {h}px; flex: none; box-sizing: border-box; border: 1px solid var({frame}); border-radius: 4px; padding: 3px; display: inline-flex">'
            f'<span style="flex: 1; border-radius: 2px; background: var(--sc); display: inline-flex; align-items: center; justify-content: center; font: 600 {int(w*.4)}px/1 {SERIF}; color: var(--ink2)">{letter}</span></span>')


def avatar(name, size=34, ring=False):
    r = "box-shadow: 0 0 0 2px var(--surf), 0 0 0 4px var(--aVio); " if ring else ""
    return (f'<span style="width: {size}px; height: {size}px; flex: none; border-radius: 999px; border: 1.5px solid var(--ink); {r}background: var(--surf); '
            f'display: inline-flex; align-items: center; justify-content: center; font: 600 {int(size*.42)}px/1 {SERIF}">{name[0]}</span>')


def callout(n, t):
    return f'<span style="font-size: 11px; color: var(--ink2)"><b style="color: var(--ink)">{n}</b> {t}</span>'


# ───────── 화면 ─────────
def scr_library():
    cont = card(f"""<div style="display: flex; gap: 12px; align-items: flex-start">{cover("유")}
<div style="display: flex; flex-direction: column; gap: 3px; min-width: 0">
<span style="font-size: 12px; font-weight: 700; color: var(--aLil)">이어 쓰기 · 유리등 항로</span>
<span style="font: 600 17px/1.3 {SERIF}">3장 · 첫 번째 등</span>
{meta("어제 23:40 · 대사 12개")}</div></div>
<span style="font-size: 14px; line-height: 1.55; color: var(--ink2)">하늬 「이건… 제 발자국이 아니에요.」</span>
{btn("이어 쓰기", icon="pen", h=44)}""", 14)
    rows = ""
    for i, (t, d, m) in enumerate(F.PROJECTS):
        mark = star() if i == 0 else ""
        dot = orb() if i == 0 else ""
        rows += (f'<div style="display: flex; gap: 12px; align-items: center; padding: 10px 4px; border-bottom: 1px solid var(--line)">{cover(t[0], 36, 46)}'
                 f'<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">'
                 f'<span style="display: flex; align-items: center; gap: 6px; font-size: 15px; font-weight: 600">{t}{dot}</span>'
                 f'<span style="font-size: 12px; color: var(--ink2)">{d}</span>{meta(m)}</span>{mark}</div>')
    body = (topbar("서재", right=(("down", "파일 열기", None), ("set", "설정", None)))
            + scroll(cont + seg(["진행 중 3", "보관 1"], "진행 중 3") + f"<div>{rows}</div>")
            + fab("새 프로젝트"))
    notes = ["금 = 표지 액자 선 · 고정 별", "라일락 = 이어 쓰기 머리말", "은 = 시각 · 분량", "발광 구슬 = 지금 쓰는 프로젝트"]
    return screen(body), notes


def scr_panel():
    dest = ""
    for l, i in F.DOCK:
        cur = l == "원고"
        dest += (f'<div style="position: relative; min-height: 44px; display: flex; align-items: center; gap: 12px; padding: 0 12px; border-radius: 12px; font-size: 15px; '
                 f'font-weight: {700 if cur else 600}; color: var(--onInv); background: {"var(--panelCurBg, transparent)" if cur else "transparent"}">'
                 + (f'<span aria-hidden="true" style="position: absolute; left: 0; top: 10px; bottom: 10px; width: 3px; border-radius: 3px; background: var(--aVioB)"></span>' if cur else "")
                 + f'<span style="color: {"var(--aVioB)" if cur else "var(--aLilB)"}; display: inline-flex">{ic(i, 20)}</span>{l}</div>')

    def rowd(num, t, sub="", dot=False):
        return (f'<div style="min-height: 40px; display: flex; align-items: center; gap: 10px; padding: 4px 10px 4px 24px">'
                f'<span style="font: 600 12px/1 {SERIF}; color: var(--aGoldB); width: 26px">{num}</span>'
                f'<span style="flex: 1; display: flex; flex-direction: column"><span style="font-size: 14px; color: var(--onInv)">{t}</span>'
                + (f'<span style="font-size: 11px; color: var(--aLilB)">{sub}</span>' if sub else "") + '</span>'
                + (orb("--aGoldB") if dot else "") + '</div>')
    label = lambda t: f'<span style="font-size: 11px; font-weight: 700; letter-spacing: .04em; color: var(--aLilB); padding: 8px 10px 2px">{t}</span>'
    panel = (f'<nav aria-label="프로젝트" style="width: 300px; flex: none; height: 100%; box-sizing: border-box; background: var(--inv); color: var(--onInv); padding: 12px 12px 16px; display: flex; flex-direction: column; gap: 4px; border-radius: 0 20px 20px 0">'
             f'<span style="display: flex; align-items: center; gap: 4px; min-height: 36px; font-size: 13px; color: var(--aLilB)">{ic("back", 16)}서재</span>'
             f'<b style="font: 700 19px/1.3 {SERIF}; padding: 0 4px">유리등 항로</b>'
             f'<span aria-hidden="true" style="display: block; width: 48px; height: 1px; background: var(--aGoldB); margin: 6px 4px 10px"></span>'
             f'<div style="min-height: 44px; box-sizing: border-box; border: 1px solid var(--onInv2); border-radius: 12px; padding: 0 12px; display: flex; align-items: center; gap: 8px; font-size: 14px; color: var(--onInv2)">{ic("search", 18)}이름이나 본문으로 찾기</div>'
             f'<div style="height: 6px"></div>{dest}'
             f'<span style="height: 1px; background: var(--onInv2); opacity: .4; margin: 8px 6px"></span>'
             f'{label("원고")}{rowd("3장", "첫 번째 등", "쓰는 중", True)}{rowd("2장", "잔향")}{rowd("1장", "여름별")}'
             f'{label("위키")}<div style="padding: 2px 10px 0 24px; font-size: 13px; line-height: 1.7; color: var(--onInv)">인물 12 · 국가 3 · 세력 3<br>장소 6 · 용어 9</div></nav>')
    behind = (f'<div style="position: absolute; inset: 0; background: var(--bg)"></div>'
              f'<div style="position: absolute; inset: 0; background: var(--scrim)"></div>')
    body = behind + f'<div style="position: relative; height: 100%; display: flex">{panel}</div>'
    notes = ["보라 = 지금 보는 곳(막대 · 아이콘)", "금 = 제목 밑 장식선 · 장 번호", "라일락 = 띠 위 아이콘 · 머리말", "발광 구슬 = 쓰는 중인 장"]
    return screen(body), notes


def scr_editor():
    def line(who, text, ring=False, tail=""):
        return (f'<div style="display: flex; gap: 10px; align-items: flex-start">{avatar(who, 34)}<div style="display: flex; flex-direction: column; gap: 2px; min-width: 0">'
                f'<b style="font-size: 13px">{who}</b><span style="font-size: 15px; line-height: 1.55">{text}</span>{tail}</div></div>')
    blocks = (line("여울", f"하늬야, 거기 있니? {link('유리등')}이 아직 켜져 있니?")
              + line("하늬", "…엄마 목소리예요.")
              + f'<div style="border: 1.5px dashed var(--line2); border-radius: 14px; padding: 10px 14px; font-size: 13px; line-height: 1.6; color: var(--ink2)">잠깐의 정적. 유리등이 한 번 깜박인다.</div>'
              + line("무진", "그러니까 더더욱 대답하지 마. 등이 꺼지면 우리도 길을 잃는다.")
              + (f'<div style="background: var(--inv); color: var(--onInv); border-radius: 4px; padding: 10px 14px 12px; display: flex; flex-direction: column; gap: 4px">'
                 f'<span style="font: 600 11px/1.2 {SERIF}; letter-spacing: .12em; color: var(--aGoldB)">장면 · 선실 복도</span>'
                 f'<span style="font: 500 14px/1.6 {SERIF}">젖은 발자국이 하늬의 방 앞에서 끊겨 있다.</span></div>')
              + line("하늬", "이건… 제 발자국이 아니에요.", tail=meta("방금")))
    send = ('<span aria-label="보내기" style="width: 44px; height: 44px; flex: none; border-radius: 999px; background: var(--aVio); color: var(--onVio); '
            'display: inline-flex; align-items: center; justify-content: center">' + ic("send", 20) + '</span>')
    comp = (f'<div style="flex: none; padding: 8px 12px 16px; border-top: 1px solid var(--line); background: var(--surf); display: flex; flex-direction: column; gap: 12px">'
            f'<div style="width: 184px">{seg(["대사", "지침", "장면"], "대사", h=32)}</div>'
            f'<div style="display: flex; gap: 10px; align-items: center"><span style="width: 44px; display: inline-flex; justify-content: center">{avatar("하늬", 36, ring=True)}</span>'
            f'<div style="flex: 1; min-height: 44px; border: 1px solid var(--line2); border-radius: 22px; padding: 0 14px; display: flex; align-items: center; background: var(--bg); font-size: 15px; color: var(--ink2)">'
            f'<span style="display: inline-block; width: 2px; height: 18px; background: var(--ink); margin-right: 2px"></span>하늬의 대사</div>{send}</div></div>')
    body = (topbar("3장 · 첫 번째 등", menu=True, sub="원고", right=(("more", "장 메뉴", None),), serif=True)
            + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px; display: flex; flex-direction: column; justify-content: flex-end; gap: 12px">{blocks}</div>'
            + comp)
    notes = ["보라 = 보내기 · 지금 화자 링", "남보라 = [[위키 링크]]", "금 = 장면 띠의 표제", "은 = 시각"]
    return screen(body), notes


def scr_wiki():
    chip = (f'<span style="align-self: flex-start; min-height: 26px; display: inline-flex; align-items: center; padding: 0 10px; border-radius: 999px; '
            f'border: 1px solid var(--aLil); color: var(--aLil); background: var(--chipBg, transparent); font-size: 12px; font-weight: 700">인물</span>')
    info_rows = "".join(
        f'<div style="display: flex; gap: 12px; padding: 8px 12px; border-top: 1px solid var(--line); font-size: 14px"><span style="width: 44px; color: var(--ink2)">{k}</span><span>{v}</span></div>'
        for k, v in (("나이", "17"), ("역할", "견습 항해사"), ("소속", link("등불조합"))))
    info = (f'<div style="border: 1px solid var(--line); border-top: 2px solid var(--aGoldLine); border-radius: 6px; overflow: hidden; background: var(--surf)">'
            f'<div style="padding: 8px 12px; background: var(--infoHeadBg, transparent); font: 600 12px/1.3 {SERIF}; letter-spacing: .08em; color: var(--aGold)">인포박스</div>{info_rows}</div>')
    rel = "".join(
        f'<div style="display: flex; align-items: center; gap: 10px; padding: 8px 0; border-bottom: 1px solid var(--line)">{avatar(n, 28)}'
        f'<span style="flex: 1; font-size: 14px; font-weight: 600">{n}</span><span style="font-size: 13px; color: var(--aInd)">{r}</span></div>'
        for n, r in (("무진", "스승"), ("여울", "어머니 · 잔향")))
    inner = (f'<div style="display: flex; flex-direction: column; gap: 8px">{chip}'
             f'<div style="display: flex; align-items: center; gap: 8px"><h2 style="margin: 0; font: 700 28px/1.2 {SERIF}">하늬</h2>{star()}</div>'
             f'<span style="font-size: 14px; color: var(--ink2)">「여름별」의 견습 항해사. 안개 속 목소리를 듣는다.</span>{meta("고친 때 어제 · 링크 4")}</div>'
             + info
             + f'<div style="display: flex; flex-direction: column; gap: 6px"><h3 style="margin: 0; font: 700 16px/1.3 {SERIF}">이야기</h3>'
               f'<p style="margin: 0; font: 400 14px/1.75 {SERIF}">북항에서 자라 열넷에 {link("등불조합")}에 들어갔다. 어머니가 {link("안개해")}에서 사라진 뒤로 {link("유리등")}을 혼자 지킨다.{fn(1)}</p></div>'
             + f'<div style="display: flex; flex-direction: column"><h3 style="margin: 0 0 4px; font: 700 16px/1.3 {SERIF}">관계</h3>{rel}</div>')
    body = topbar("", back="인물", right=(("edit", "고치기", None), ("more", "더 보기", None))) + scroll(inner, gap=16)
    notes = ["남보라 = 링크 · 각주 · 관계 이름", "금 = 고정 별 · 인포박스 머리 선", "라일락 = 분류 칩", "은 = 고친 때"]
    return screen(body), notes


def scr_nodes():
    N = {"하늬": (190, 300), "무진": (90, 170), "여울": (290, 160), "유리등": (100, 470), "안개해": (280, 480)}
    E = [("하늬", "무진", "스승"), ("하늬", "여울", "어머니"), ("하늬", "유리등", "지킴"), ("여울", "안개해", "사라짐"), ("유리등", "안개해", "")]
    svg = "".join(f'<line x1="{N[a][0]}" y1="{N[a][1]}" x2="{N[b][0]}" y2="{N[b][1]}" stroke="var(--aLil)" stroke-width="1.5"/>' for a, b, _ in E)
    labels = "".join(
        f'<span style="position: absolute; left: {(N[a][0]+N[b][0])/2:.0f}px; top: {(N[a][1]+N[b][1])/2:.0f}px; transform: translate(-50%, -50%); background: var(--surf); '
        f'border: 1px solid var(--line); border-radius: 999px; padding: 2px 8px; font-size: 12px; font-weight: 600; color: var(--aInd)">{t}</span>'
        for a, b, t in E if t)
    nodes = ""
    for k, (x, y) in N.items():
        sel = k == "하늬"
        kind = "용어" if k == "유리등" else ("장소" if k == "안개해" else "인물")
        bd = "2px solid var(--aVio)" if sel else "1.5px solid var(--line2)"
        bg = "var(--nodeSelBg, var(--surf))" if sel else "var(--surf)"
        pin = f'<span style="position: absolute; top: -9px; right: -9px; width: 20px; height: 20px; border-radius: 999px; background: var(--surf); display: inline-flex; align-items: center; justify-content: center">{star(size=14)}</span>' if k == "유리등" else ""
        nodes += (f'<div style="position: absolute; left: {x}px; top: {y}px; transform: translate(-50%, -50%); min-width: 84px; box-sizing: border-box; padding: 8px 12px; border-radius: 12px; '
                  f'border: {bd}; background: {bg}; text-align: center; box-shadow: 0 1px 2px rgba(0,0,0,.08)">{pin}'
                  f'<div style="font: 600 15px/1.2 {SERIF}">{k}</div><div style="font-size: 11px; color: var(--ink2)">{kind}</div></div>')
    canvas = (f'<div style="position: relative; flex: 1; min-height: 0; overflow: hidden; background-color: var(--bg); '
              f'background-image: radial-gradient(var(--aSilLine) 1px, transparent 1.2px); background-size: 22px 22px">'
              f'<svg width="380" height="700" style="position: absolute; inset: 0">{svg}</svg>{labels}{nodes}'
              f'<span style="position: absolute; left: 16px; bottom: 16px; display: flex; gap: 8px">'
              f'<span style="min-height: 40px; display: inline-flex; align-items: center; gap: 6px; padding: 0 14px; border-radius: 999px; border: 1px solid var(--line2); background: var(--surf); font-size: 13px; font-weight: 600">{ic("list", 16)}목록으로</span></span></div>')
    body = topbar("노드", menu=True, sub="유리등 항로", right=(("plus", "노드 더하기", None), ("more", "더 보기", None))) + canvas
    notes = ["보라 = 고른 노드 테", "남보라 = 관계 이름", "라일락 = 잇는 선", "금 = 고정 별", "은 = 바탕 점"]
    return screen(body), notes


SCREENS = [("서재", scr_library), ("사이드 패널", scr_panel), ("원고 · 대사 입력", scr_editor), ("위키 문서", scr_wiki), ("노드", scr_nodes)]


def count(html):
    used = {ROLE[v] for v in re.findall(r"var\(--(a[A-Za-z]+)\)", html) if v in ROLE}
    return [r for r in ORDER if r in used]


SW = {"보라": "--aVio", "남보라": "--aInd", "금": "--aGoldLine", "라일락": "--aLil", "은": "--aSilLine", "발광": "--aGlow"}


def dots(roles):
    return "".join(f'<span title="{r}" style="display: inline-flex; align-items: center; gap: 4px; font-size: 12px; color: var(--ink2)">'
                   f'<span style="width: 10px; height: 10px; border-radius: 999px; background: var({SW[r]})"></span>{r}</span>' for r in roles)


def phone(label, fn_):
    html, notes = fn_()
    roles = count(html)
    n = len([r for r in roles if r in CHROMA])
    sil = " + 은(회색)" if "은" in roles else ""
    head = (f'<div style="display: flex; flex-direction: column; gap: 6px; min-height: 92px">'
            f'<div style="display: flex; align-items: baseline; gap: 8px"><b style="font-size: 14px">{label}</b>'
            f'<span style="font-size: 12px; font-weight: 700; color: var(--ink)">유채 강조 {n}색{sil}</span></div>'
            f'<div style="display: flex; flex-wrap: wrap; gap: 4px 10px">{dots(roles)}</div>'
            f'<div style="display: flex; flex-direction: column; gap: 1px">' + "".join(f'<span style="font-size: 11px; line-height: 1.4; color: var(--ink2)">{n}</span>' for n in notes) + '</div></div>')
    return f'<div style="width: {PHONE_W}px; flex: none; display: flex; flex-direction: column; gap: 10px">{head}{html}</div>', n


def plan_row(mark, name, lead, style, status):
    badge = (f'<span style="margin-left: 10px; font-size: 12px; font-weight: 700; padding: 3px 10px; border-radius: 999px; border: 1px solid var(--line2)">{status}</span>' if status else "")
    phones = [phone(l, f) for l, f in SCREENS]
    head = (f'<div style="display: flex; flex-direction: column; gap: 4px"><div style="display: flex; align-items: center"><b style="font: 700 22px/1.3 {SERIF}">{mark} · {name}</b>{badge}</div>'
            f'<span style="font-size: 14px; line-height: 1.55; color: var(--ink2)">{lead}</span></div>')
    return (f'<section style="{style}; display: flex; flex-direction: column; gap: 16px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">'
            f'{head}<div style="display: flex; gap: 28px; align-items: flex-start">{"".join(p for p, _ in phones)}</div></section>'), [n for _, n in phones]


PAL_ROWS = [("보라", "--aVio", "조끼 안감", "지금 · 나의 동작", "보내기 · 지금 화자 링 · 고른 노드 · 패널의 지금 항목 · 켜진 상태"),
            ("남보라", "--aInd", "배경 꽃잎 · 밤", "이어짐 · 참조", "[[위키 링크]] · 각주 번호 · 관계 이름"),
            ("금 (회갈색 브러시드 메탈)", "--aGoldLine", "권총 · 손목 · 견장 금속", "표식 · 장식", "고정 별 · 표지 액자 선 · 장 번호 · 장면 띠 표제 · 인포박스 머리 선"),
            ("라일락 은빛", "--aLil", "머리칼", "보조 정보 · 띠 위", "이어 쓰기 머리말 · 분류 칩 · 노드 잇는 선 · 검은 띠 위 아이콘과 머리말"),
            ("은 (회색)", "--aSilLine", "지팡이 · 벨트 금속", "구조 · 메타", "시각 · 분량 · 노드 바탕 점 (선 · 테는 기존 회색 그대로)"),
            ("발광 보라", "--aGlow", "떠 있는 구슬", "순간 · 쓰는 중", "화자 전환 · 저장 0.9초 + 「쓰는 중」 구슬(금 테, 움직이지 않음)")]


def palette():
    rows = "".join(
        f'<div style="display: grid; grid-template-columns: 210px 150px 170px 1fr; gap: 12px; align-items: center; padding: 8px 0; border-top: 1px solid var(--line)">'
        f'<span style="display: flex; align-items: center; gap: 10px; font-size: 14px; font-weight: 700"><span style="width: 22px; height: 22px; border-radius: 6px; background: var({v})"></span>{n}</span>'
        f'<span style="font-size: 13px; color: var(--ink2)">{src}</span><span style="font-size: 13px; font-weight: 600">{role}</span><span style="font-size: 13px; color: var(--ink2)">{where}</span></div>'
        for n, v, src, role, where in PAL_ROWS)
    return (f'<div style="display: flex; flex-direction: column; padding: 20px 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--surf)">'
            f'<div style="display: grid; grid-template-columns: 210px 150px 170px 1fr; gap: 12px; padding-bottom: 8px; font-size: 12px; font-weight: 700; color: var(--ink2)">'
            f'<span>색</span><span>원본에서</span><span>한 가지 일</span><span>쓰는 곳</span></div>{rows}'
            f'<p style="margin: 12px 0 0; font-size: 13px; line-height: 1.6; color: var(--ink2)">넓은 면(바탕 · 카드 · 이어 쓰기 · + 버튼)은 먹과 종이 그대로. 강조는 선 · 점 · 글자 · 작은 아이콘으로만. '
            f'광택 · 금속 그라디언트 · 상시 글로우 · 큰 색 면은 여전히 쓰지 않는다(브러시드 메탈은 색만).</p></div>')


def build():
    rows_html, counts = [], []
    for p in PLANS:
        h, c = plan_row(*p)
        rows_html.append(h)
        counts.append(c)
    W = 96 + 48 + 5 * PHONE_W + 4 * 28 + 2
    H = 2940  # 미리보기에서 잰 높이(내용 끝 2938)
    conflicts = ("<b>확인 후 고칠 규칙</b> — 디자인 브리프 §0-5 「강조색 최대 2개(주 1 + 표식 1)」 → 역할을 정한 강조 여섯 · "
                 "§0-7 「보라는 링크 · 각주 · 화자 링에만」 → 위 표대로 · 탐정 테마 「쓰지 않는 색(reserve)」의 남보라 · 라일락을 씀 · "
                 "「금은 띠 위에 두지 않는다」 → 원본처럼 검은 띠 위 금 글자(장 번호 · 장면 표제)를 허용 · 금 값을 액자 금 #B38C5F에서 캐릭터 금속 부위의 회갈색 금(#A69585 표본)으로 — <b>이 금 톤이 맞는지 함께 봐 주세요</b>.")
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 가 · 나 두 안은 같은 화면이고 옅은 면을 까는지만 다르다. 고를 안이나 바꿀 역할을 알려 주시면 그때 앱에 반영한다.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1500px">사용자 2026-12-08: 「한 화면에 2개 이상의 악센트가 나타나는 경우가 거의 없다 — 캐릭터 테마의 취지에서 벗어나 단일 화면에 단일 색상을 배정하는 효과」.
  9번 시안의 「다」(넓은 버튼 둘 = 먹)를 바탕으로, 캐릭터 그림의 색 여섯에 <b>한 가지 일씩</b> 맡겨 모든 화면에 강조가 여럿 함께 나오게 했다. 각 화면 위의 「유채 강조 N색」은 그 화면에 실제로 쓴 유채색 강조 역할을 센 값(은은 기존 보조 글자 회색과 거의 같아 따로 적음). 강조색끼리의 색차(ΔE76, 발광 제외) 최소값: 라이트 19(남보라–라일락) · 다크 15(보라–남보라) · 검은 띠 위 15.
  참고안: Android 색 역할(강조 층 셋 · tertiary는 균형용 대비 강조) · Atlassian 강조색 · Things 3(무채색 위 파랑 · 노랑 · 빨강이 한 화면에) — research/multi-accent.md.</p></div>
  {palette()}
  <div style="padding: 14px 18px; border: 1px dashed var(--line2); border-radius: 14px; font-size: 13px; line-height: 1.65; color: var(--ink2)">{conflicts}<br>
  <b>남은 것</b> — 발광 보라는 추가 설정화를 받으면 다시 맞춘다(지금 값은 첫 그림의 구슬에서 뽑음). 위키 목록 · 개요 · 설정 화면은 확인 뒤 같은 규칙으로.</div>
  {"".join(rows_html)}
</div>
</div>"""
    logic = ("    const X = d ? " + json.dumps(DX) + " : " + json.dumps(LX) + ";\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';' };")
    css = (".cvlink{cursor:pointer;transition:background-color .12s ease-out}"
           ".cvlink:hover,.cvlink:active,.cvlink:focus-visible{background:var(--linkBg,transparent);outline:none}")
    write(OUT, NAME, page(TITLE, W, H, body, logic, extra_css=css))
    return NAME, (W, H), counts


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    n, size, counts = build()
    print(json.dumps({n: size, "counts": counts}, ensure_ascii=False))
