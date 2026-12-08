"""화면 구조 · 과업 흐름 페이지 (단색 와이어프레임).

사용자 지적(2026-12-07): 기능별 시안이 사용성을 제쳐 두었다 — 프로젝트 홈 없음, 독 구성 혼란,
파일 내부 탐색기 불필요. → 화면 구조와 과업 흐름(몇 번 눌러 끝나는지)을 색 없이 먼저 확인받는다.

실행: design/features 에서  python3 gen/flow.py project
"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import ic, IC, SANS, SERIF, FONT_LINK, write
import appicon as A

IC.setdefault("clip", '<path d="M20 11.5l-8 8a5 5 0 0 1-7-7l8.5-8.5a3.5 3.5 0 0 1 5 5L10 17.5a2 2 0 0 1-3-3l7.5-7.5"/>')
IC.setdefault("flag", '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>')
IC.setdefault("shield", '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/>')
IC.setdefault("pin", '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>')
IC.setdefault("image", '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.8"/><path d="M21 16l-5-5-8 8"/>')

# 단색 팔레트(회색 + 주석 파랑 하나). 띠(반대 색)는 구조라서 그대로 보인다.
MONO = dict(bg="#f7f7f7", surf="#ffffff", sc="#efefef", sc2="#e2e2e2", ink="#202020", ink2="#5f5f5f",
            line="#d9d9d9", line2="#b4b4b4", inv="#202020", onInv="#fafafa", onInv2="#a8a8a8",
            invSel="#fafafa", onInvSel="#202020", ann="#0B63C4", scrim="rgba(17,17,17,.34)",
            act="#202020", onAct="#ffffff", sel="#202020", onSel="#ffffff", tst="#202020", onTst="#fafafa", tstAct="#fafafa", mark="#202020", focus="#202020")
VARS = "; ".join(f"--{k}: {v}" for k, v in MONO.items())

CH = {"하늬": "하", "무진": "무", "여울": "여"}


def page_static(title, w, h, body):
    props = json.dumps({"$preview": {"width": w, "height": h}}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONT_LINK}
<style>
body{{margin:0}}
button,input{{font:inherit;color:inherit}}
</style>
</helmet>
<div style="{VARS}; width: {w}px; height: {h}px; box-sizing: border-box; background: var(--bg); color: var(--ink); font-family: {SANS}; position: relative; overflow: hidden">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
"""


# ───────────────────────── 조각 ─────────────────────────
class S:
    """화면 하나를 그릴 때 '누르는 곳' 표시 상태."""
    def __init__(self, hl=None, n=None):
        self.hl, self.n = hl, n

    def H(self, key, html, r=12, block=True, grow=False):
        if key != self.hl:
            return html
        disp = "block" if block else "inline-block"
        g = "flex: 1 1 0; min-width: 0; " if grow else ""
        return (f'<div style="{g}position: relative; display: {disp}; border-radius: {r}px; outline: 3px dashed var(--ann); outline-offset: 3px">{html}'
                f'<span aria-hidden="true" style="position: absolute; top: -13px; left: -11px; width: 26px; height: 26px; border-radius: 999px; background: var(--ann); color: #fff; font: 700 14px/26px {SANS}; text-align: center">{self.n}</span></div>')


def cell(html):
    return f'<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column">{html}</div>'


def btn(label, kind="primary", icon=None, full=True, h=48):
    base = f"min-height: {h}px; border-radius: 999px; padding: 0 20px; display: inline-flex; align-items: center; justify-content: center; gap: 8px; font-size: 15px; font-weight: 600; box-sizing: border-box"
    if full:
        base += "; width: 100%"
    sty = {"primary": "border: 0; background: var(--actWide, var(--act)); color: var(--onActWide, var(--onAct))",
           "secondary": "border: 1px solid var(--line2); background: var(--surf); color: var(--ink)",
           "ghost": "border: 0; background: transparent; color: var(--ink)"}[kind]
    return f'<button type="button" style="{base}; {sty}">{ic(icon, 18) if icon else ""}{label}</button>'


def iconbtn(icon, label, s=None, key=None):
    b = f'<button type="button" aria-label="{label}" style="width: 44px; height: 44px; border: 0; border-radius: 999px; background: transparent; color: var(--ink); display: inline-flex; align-items: center; justify-content: center">{ic(icon, 22)}</button>'
    return s.H(key, b, 999, False) if (s and key) else b


def topbar(title="", back=None, right=(), s=None, serif=False, menu=False, sub=""):
    left = ""
    if menu:
        left = iconbtn("menu", "사이드 패널 열기", s, "menu")
    if back:
        left = f'<button type="button" style="min-height: 44px; border: 0; background: transparent; color: var(--ink2); display: inline-flex; align-items: center; gap: 2px; padding: 0 8px 0 4px; font-size: 14px">{ic("back", 20)}{back}</button>'
    sb = f'<span style="display: block; font: 500 11px/1.3 {SANS}; color: var(--ink2)">{sub}</span>' if sub else ""
    ttl = f'<span style="flex: 1; min-width: 0; padding-left: {0 if (back or menu) else 12}px">{sb}<span style="font: {"600 18px/1.2 " + SERIF if serif else "700 18px/1.2 " + SANS}">{title}</span></span>'
    rt = "".join(iconbtn(i, l, s, k) for i, l, k in right)
    return f'<div style="height: 56px; flex: none; display: flex; align-items: center; gap: 4px; padding: 0 6px">{left}{ttl}<div style="display: flex; gap: 2px">{rt}</div></div>'


DOCK = [("개요", "home"), ("원고", "pen"), ("노드", "nodes"), ("위키", "wiki")]


def drawer(active="개요", s=None, query="", results=False):
    """커버 화면의 사이드 패널(≡). 반대 색 띠. 펼친 화면의 패널과 같은 내용."""
    s = s or S()
    def it(key, html, r=12):
        return s.H(key, html, r)
    caret = '<span style="display: inline-block; width: 2px; height: 18px; background: var(--onInv); vertical-align: middle"></span>'
    q = (f'<span>{query}</span>{caret}' if query else '<span style="color: var(--onInv2)">이름이나 본문으로 찾기</span>')
    search = it("d-search", f'<div style="min-height: 44px; box-sizing: border-box; border: 1px solid var(--onInv2); border-radius: 12px; padding: 0 12px; display: flex; align-items: center; gap: 8px; font-size: 14px; color: var(--onInv)">{ic("search", 18)}{q}</div>')
    rowd = lambda t, sub="", ind=0, bold=False: (f'<div style="min-height: 40px; display: flex; flex-direction: column; justify-content: center; padding: 4px 10px 4px {10 + ind * 14}px; border-radius: 10px">'
                                                 f'<span style="font-size: 14px; {"font-weight: 700; color: var(--onInv)" if bold else "color: var(--onInv)"}">{t}</span>'
                                                 + (f'<span style="font-size: 11px; color: var(--onInv2)">{sub}</span>' if sub else "") + '</div>')
    if results:
        body = ('<span style="font-size: 11px; font-weight: 700; color: var(--onInv2); padding: 6px 10px 2px">찾은 문서</span>'
                + it("d-res", rowd("유리등", "위키 · 용어 · 이름이 일치"))
                + rowd("3장 · 첫 번째 등", "원고 · 본문 3곳") + rowd("2장 · 잔향", "원고 · 본문 2곳") + rowd("하늬", "위키 · 인물 · 본문 1곳"))
    else:
        dest = "".join(it("d-" + l, f'<div style="min-height: 44px; display: flex; align-items: center; gap: 12px; padding: 0 12px; border-radius: 14px; font-size: 15px; font-weight: 600; '
                                     f'{"background: var(--invSel); color: var(--onInvSel)" if l == active else "color: var(--onInv)"}">{ic(i, 20)}{l}</div>', 14) for l, i in DOCK)
        body = (dest + '<span style="height: 1px; background: var(--onInv2); opacity: .4; margin: 8px 6px"></span>'
                + '<span style="font-size: 11px; font-weight: 700; color: var(--onInv2); padding: 0 10px 2px">문서</span>'
                + rowd("원고", "", 0, True) + it("d-3장", rowd("3장 · 첫 번째 등", "쓰는 중", 1)) + rowd("2장 · 잔향", "", 1) + rowd("1장 · 여름별", "", 1)
                + rowd("위키", "", 0, True) + rowd("인물 12 · 국가 3 · 세력 3", "", 1) + rowd("장소 6 · 용어 9", "", 1))
    panel = (f'<nav aria-label="프로젝트" style="width: 300px; flex: none; height: 100%; box-sizing: border-box; background: var(--inv); color: var(--onInv); padding: 12px 12px 16px; display: flex; flex-direction: column; gap: 4px; border-radius: 0 20px 20px 0">'
             f'<span style="display: flex; align-items: center; gap: 4px; min-height: 36px; font-size: 13px; color: var(--onInv2)">{ic("back", 16)}서재</span>'
             f'<b style="font: 700 19px/1.3 {SERIF}; padding: 0 4px 8px">유리등 항로</b>{search}<div style="height: 6px"></div>{body}'
             f'<div style="margin-top: auto">{it("d-설정", f"""<div style="min-height: 44px; display: flex; align-items: center; gap: 12px; padding: 0 12px; font-size: 14px; color: var(--onInv)">{ic("set", 20)}설정</div>""")}</div></nav>')
    return f'<div style="position: absolute; inset: 0; display: flex; z-index: 5">{panel}<div style="flex: 1; background: var(--scrim)"></div></div>'


def sysback():
    """시스템 뒤로 동작 주석(기기 UI가 아니라 주석 색)."""
    return (f'<div aria-hidden="true" style="position: absolute; left: 6px; top: 46%; display: flex; align-items: center; gap: 4px; background: var(--ann); color: #fff; border-radius: 999px; padding: 6px 10px 6px 6px; font: 700 12px/1 {SANS}">{ic("back", 16, 2.4)}뒤로(밀기)</div>')


def screen(inner, w=380, h=820, radius=28, direction="column"):
    return f'<div style="width: {w}px; height: {h}px; position: relative; overflow: hidden; background: var(--bg); border: 1px solid var(--line2); border-radius: {radius}px; display: flex; flex-direction: {direction}; box-sizing: border-box">{inner}</div>'


def scroll(inner, pad="4px 16px 16px", gap=14):
    return f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: {pad}; display: flex; flex-direction: column; gap: {gap}px">{inner}</div>'


def section(title, inner, more=None):
    m = f'<span style="font-size: 13px; color: var(--ink2)">{more}</span>' if more else ""
    return f'<section style="display: flex; flex-direction: column; gap: 8px"><div style="display: flex; justify-content: space-between; align-items: baseline"><h3 style="margin: 0; font-size: 14px; font-weight: 700">{title}</h3>{m}</div>{inner}</section>'


def card(inner, pad=14, dashed=False):
    b = "1px dashed var(--line2)" if dashed else "1px solid var(--line)"
    return f'<div style="background: var(--surf); border: {b}; border-radius: 16px; padding: {pad}px; display: flex; flex-direction: column; gap: 8px">{inner}</div>'


def row(title, sub="", lead=None, trail="chevr", h=56):
    ld = f'<span style="width: 36px; height: 36px; flex: none; border-radius: 10px; background: var(--sc); display: inline-flex; align-items: center; justify-content: center; color: var(--ink2)">{ic(lead, 18)}</span>' if lead else ""
    sb = f'<span style="font-size: 12px; color: var(--ink2)">{sub}</span>' if sub else ""
    tr = f'<span style="color: var(--ink2)">{ic(trail, 18)}</span>' if trail else ""
    return (f'<button type="button" style="width: 100%; min-height: {h}px; border: 0; background: transparent; display: flex; align-items: center; gap: 12px; padding: 6px 4px; text-align: left; box-sizing: border-box">'
            f'{ld}<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 600">{title}</span>{sb}</span>{tr}</button>')


def avatar(name, size=36):
    return f'<span style="width: {size}px; height: {size}px; flex: none; border-radius: 999px; border: 1.5px solid var(--ink); background: var(--surf); display: inline-flex; align-items: center; justify-content: center; font: 600 {int(size*.42)}px/1 {SERIF}">{CH.get(name, name[0])}</span>'


def field(label, value="", placeholder="", focused=False):
    caret = '<span style="display: inline-block; width: 2px; height: 20px; background: var(--ink); vertical-align: middle; margin-left: 1px"></span>' if focused else ""
    txt = f'<span>{value}</span>{caret}' if value else f'{caret}<span style="color: var(--ink2)">{placeholder}</span>'
    bd = "2px solid var(--focus)" if focused else "1px solid var(--line2)"
    return (f'<label style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12px; font-weight: 600; color: var(--ink2)">{label}</span>'
            f'<span style="min-height: 48px; box-sizing: border-box; border: {bd}; border-radius: 12px; padding: 0 14px; display: flex; align-items: center; font-size: 15px; background: var(--surf)">{txt}</span></label>')


def sheet(title, inner, top=None):
    return (f'<div style="position: absolute; inset: 0; z-index: 4; background: var(--scrim); display: flex; flex-direction: column; justify-content: flex-end">'
            f'<div style="background: var(--surf); border-radius: 24px 24px 0 0; padding: 10px 20px 24px; display: flex; flex-direction: column; gap: 16px">'
            f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>'
            f'<h2 style="margin: 0; font-size: 18px">{title}</h2>{inner}</div></div>')


def toast(text, action):
    return (f'<div style="position: absolute; left: 16px; right: 16px; bottom: 98px; background: var(--tst); color: var(--onTst); border-radius: 14px; padding: 12px 14px; display: flex; align-items: center; gap: 10px; font-size: 14px">'
            f'<span style="flex: 1">{text}</span><span style="font-weight: 700; color: var(--tstAct)">{action}</span></div>')


def seg(options, sel, s=None, key_prefix=None, h=36):
    out = ""
    for o in options:
        on = o == sel
        b = f'<button type="button" aria-pressed="{"true" if on else "false"}" style="flex: 1; width: 100%; min-height: {h}px; border: 0; border-radius: 999px; font-size: 13px; font-weight: 600; background: {"var(--surf)" if on else "transparent"}; color: {"var(--ink)" if on else "var(--ink2)"}; {"box-shadow: 0 0 0 1px var(--line2)" if on else ""}">{o}</button>'
        if s and key_prefix and s.hl == key_prefix + o:
            b = f'<div style="flex: 1; display: flex">{s.H(key_prefix + o, b, 999, grow=True)}</div>'
        out += b
    return f'<div style="display: flex; gap: 2px; padding: 3px; border-radius: 999px; background: var(--sc)">{out}</div>'


# ───────────────────────── 화면 ─────────────────────────
PROJECTS = [("유리등 항로", "안개 바다를 건너는 등대선 이야기", "원고 3장 · 위키 7 · 어제 23:40"),
            ("겨울 정원의 계약", "정원사와 겨울 정령의 1년짜리 계약", "원고 1장 · 위키 4 · 12월 2일"),
            ("은빛 기록관", "사라진 도시의 마지막 기록관", "위키 11 · 11월 19일")]


def scr_library(s=S(), sheet_html=""):
    cont = card(f"""<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">이어 쓰기 · 유리등 항로</span>
<span style="font: 600 17px/1.3 {SERIF}">3장 · 첫 번째 등</span>
<span style="font-size: 14px; line-height: 1.55; color: var(--ink2)">무진 「그러니까 더더욱 대답하지 마.」<br>하늬 「이건… 제 발자국이 아니에요.」</span>
{s.H("continue", btn("이어 쓰기", icon="pen"), 999)}""", 16)
    projs = "".join(f'<div style="border-bottom: 1px solid var(--line)">{row(t, f"{d}<br>{m}", "file")}</div>' for t, d, m in PROJECTS)
    body = (topbar("서재", right=(("down", "파일 열기", "open"), ("set", "설정", "settings")), s=s)
            + scroll(cont + seg(["진행 중 3", "보관 1"], "진행 중 3") + f'<div>{projs}</div><div style="height: 64px"></div>')
            + fab("새 프로젝트", s, "newproj")
            + sheet_html)
    return screen(body)


def scr_new_sheet(s):
    inner = (field("제목", "유리등 항로", focused=True) + field("한 줄 소개 (나중에 써도 돼요)", placeholder="이 이야기는…")
             + f'<div style="display: flex; gap: 10px">{cell(btn("취소", "ghost"))}{cell(s.H("create", btn("만들기"), 999))}</div>')
    return scr_library(S(), sheet("새 프로젝트", inner))


def overview_head(title, oneliner=None):
    ol = (f'<span style="font-size: 14px; line-height: 1.5; color: var(--ink2)">{oneliner}</span>' if oneliner
          else '<span style="font-size: 14px; color: var(--ink2); border-bottom: 1px dashed var(--line2); align-self: flex-start">한 줄 소개 쓰기</span>')
    return f'<div style="display: flex; flex-direction: column; gap: 6px; padding: 4px 0 2px"><h1 style="margin: 0; font: 700 26px/1.25 {SERIF}">{title}</h1>{ol}</div>'


def scr_overview_empty(s=S(), with_char=False, toast_html="", overlay=""):
    start = card(f"""<span style="font-size: 13px; font-weight: 700">시작하기</span>
{s.H("firstch", btn("첫 장 쓰기", icon="pen"), 999)}
<span style="font-size: 12px; color: var(--ink2)">인물·국가·세력·장소·용어는 오른쪽 아래 「+ 새 문서」</span>""", 16)
    chars = (f'<div style="display: flex; gap: 10px; align-items: center">{avatar("하늬", 40)}<span style="display: flex; flex-direction: column"><b style="font-size: 15px">하늬</b><span style="font-size: 12px; color: var(--ink2)">견습 항해사</span></span></div>'
             if with_char else '<span style="font-size: 13px; color: var(--ink2)">아직 없어요</span>')
    body = (topbar(menu=True, right=(("more", "프로젝트 메뉴", "more"),), s=s)
            + scroll(overview_head("유리등 항로") + start
                     + cat_menu(empty=True, with_char=with_char))
            + fab("새 문서", s) + toast_html + overlay)
    return screen(body)


CHAPTERS = [("1장 · 여름별", "원고", "블록 42"), ("2장 · 잔향", "원고", "블록 57 · 분기 1"), ("3장 · 첫 번째 등", "원고", "블록 18 · 쓰는 중")]
WIKI_ALL = {
    "인물": [("가람", "북항 등대지기"), ("나루", "조합 서기"), ("단비", "하늬의 동기"), ("라온", "밀수선 선장"), ("무진", "「여름별」 선장"),
             ("미르", "소금등대 주인"), ("보라", "조합장"), ("소리", "등불 수리공"), ("여울", "안개 속의 목소리"), ("이랑", "항해 교관"),
             ("하늬", "견습 항해사"), ("한결", "무진의 옛 동료")],
    "용어": [("기억등", "기억을 태워 밝히는 등"), ("등심", "유리등의 심지"), ("물길표", "안개해 항로 표식"), ("소금빛", "등이 꺼지기 전 빛"),
             ("안개말", "안개 속에서 쓰는 손짓"), ("유리등", "기억을 태우는 등"), ("잔향", "대답하면 안 되는 목소리"), ("젖은 발자국", "잔향의 흔적"), ("항해일지", "등대선의 기록")],
    "국가": [("북해 연합", "북항이 속한 나라"), ("소금 공국", "소금등대를 다스린다"), ("안개섬 왕국", "지도에서 사라진 나라")],
    "세력": [("등불조합", "등을 지키는 사람들"), ("밀수선단", "안개 속 항로를 판다"), ("잔향 교단", "목소리에 대답하는 사람들")],
    "장소": [("겨울 항구", "얼어붙은 남쪽 항구"), ("북항", "이야기가 시작되는 항구"), ("소금등대", "항로의 끝"),
             ("안개해", "지도가 통하지 않는 바다"), ("여름별호", "등대선"), ("유리 공방", "등을 굽는 곳")],
}
ARCHIVED = [("옛 1장 · 등대", "원고", "11월 30일 보관"), ("겨울 항로", "장소", "11월 28일 보관")]
NEW_LABEL = {"원고": "새 장", "인물": "새 인물", "국가": "새 국가", "세력": "새 세력", "장소": "새 장소", "용어": "새 용어"}
CATEGORIES = [("원고", "pen", "장 3 · 블록 117"), ("인물", "person", "12명 · 하늬, 무진, 여울…"), ("국가", "flag", "3개 · 북해 연합, 소금 공국…"),
              ("세력", "shield", "3개 · 등불조합, 밀수선단…"), ("장소", "pin", "6곳 · 북항, 안개해…"), ("용어", "wiki", "9개 · 잔향, 유리등…"),
              ("노드", "nodes", "노드 31 · 연결 18")]
def doc_lead(name, kind):
    if kind == "원고":
        return (f'<span style="width: 32px; height: 40px; flex: none; border: 1px solid var(--line2); border-radius: 3px; background: var(--surf); '
                f'display: inline-flex; align-items: center; justify-content: center; font: 600 13px/1 {SERIF}; color: var(--ink2)">{name[0]}</span>')
    return mono(name, kind)


def doc_row(name, kind, sub, dim=False, h=52):
    return (f'<div style="border-bottom: 1px solid var(--line); {"opacity: .62" if dim else ""}"><button type="button" style="width: 100%; min-height: {h}px; border: 0; background: transparent; display: flex; align-items: center; gap: 12px; padding: 5px 2px; text-align: left; box-sizing: border-box">'
            f'{doc_lead(name, kind)}<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 600">{name}</span>'
            f'<span style="font-size: 12px; color: var(--ink2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{sub}</span></span>'
            f'<span style="color: var(--ink2)">{ic("chevr", 16)}</span></button></div>')


def find_box(s=S(), placeholder="이 프로젝트에서 찾기 · 이름·본문", key="find"):
    return s.H(key, f'<div style="min-height: 44px; box-sizing: border-box; border: 1px solid var(--line2); border-radius: 12px; background: var(--surf); padding: 0 12px; display: flex; align-items: center; gap: 8px; font-size: 14px; color: var(--ink2)">{ic("search", 18)}{placeholder}</div>', 12)


def cat_menu(s=S(), cols=1, empty=False, with_char=False):
    def sub_of(t, sub):
        if not empty:
            return sub
        return "1명 · 하늬" if (t == "인물" and with_char) else "아직 없음"
    cell_ = lambda html: f'<div style="border-bottom: 1px solid var(--line)">{html}</div>'
    rows = [cell_(s.H("cat-" + t, row(t, sub_of(t, sub), i), 12)) for t, i, sub in CATEGORIES]
    rows.append(cell_(s.H("cat-add", row("분류 추가", "종족·사건·물건처럼 이 세계에 필요한 분류", "plus", None), 12)))
    grid = (f'<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); column-gap: 24px">{"".join(rows)}</div>')
    arch = "" if empty else f'<div>{s.H("cat-보관", row("보관한 문서", f"{len(ARCHIVED)}개 · 숨긴 장·위키 문서", "arch"), 12)}</div>'
    return grid + (f'<div style="width: {"calc(50% - 12px)" if cols == 2 else "100%"}">{arch}</div>' if arch else "")


def fab(label, s=S(), key="fab"):
    b = (f'<button type="button" style="min-height: 56px; border: 0; border-radius: 18px; padding: 0 20px 0 16px; background: var(--actFab, var(--act)); color: var(--onActFab, var(--onAct)); border: var(--fabBorder, 0); display: inline-flex; align-items: center; gap: 8px; '
         f'font-size: 15px; font-weight: 600; box-shadow: 0 4px 12px rgba(0,0,0,.18)">{ic("plus", 22)}{label}</button>')
    return f'<div style="position: absolute; right: 16px; bottom: 20px; z-index: 3">{s.H(key, b, 18, block=False)}</div>'


def scr_overview(s=S(), overlay=""):
    cont = card(f"""<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">이어 쓰기 · 3장 · 첫 번째 등</span>
<span style="font-size: 14px; line-height: 1.5">하늬 「이건… 제 발자국이 아니에요.」</span>
{s.H("continue", btn("이어 쓰기", icon="pen", h=44), 999)}""", 14)
    inner = (overview_head("유리등 항로", "안개 바다를 건너는 등대선의 견습 항해사 이야기.") + find_box(s) + cont + cat_menu(s))
    body = (topbar(menu=True, right=(("more", "프로젝트 메뉴", "more"),), s=s) + scroll(inner + '<div style="height: 64px"></div>', gap=16)
            + fab("새 문서", s) + overlay)
    return screen(body)


# 소속 위계: 1단 = 국가(또는 국가와 같은 역할의 세력·출신지만 있는 경우), 2단 = 그 국가에 속한 세력
AFFIL = {"인물": [("북해 연합", "국가", [("", ["가람", "무진", "이랑"]), ("등불조합", ["나루", "단비", "보라", "소리", "하늬"])]),
                  ("소금 공국", "국가", [("", ["미르"])]),
                  ("밀수선단", "세력", [("", ["라온", "한결"])]),
                  ("잔향 교단", "세력", [("", ["여울"])])]}


def scr_category(s=S(), cat="인물", overlay=""):
    subs = dict(WIKI_ALL[cat])
    out = ""
    for top, kind, groups in AFFIL[cat]:
        n = sum(len(m) for _, m in groups)
        tag = '<span style="font-size: 11px; color: var(--ink2); border: 1px solid var(--line2); border-radius: 999px; padding: 1px 7px">세력</span>' if kind == "세력" else ""
        h1 = (f'<div style="display: flex; align-items: center; gap: 8px; padding: 14px 2px 6px; border-bottom: 1.5px solid var(--ink)">'
              f'<span style="color: var(--ink2)">{ic("flag" if kind == "국가" else "shield", 16)}</span><b style="font: 700 15px/1.3 {SERIF}">{top}</b>{tag}'
              f'<span style="margin-left: auto; font-size: 12px; color: var(--ink2)">{n}</span></div>')
        body = ""
        for sub_, members in groups:
            rows = "".join(doc_row(m, cat, subs[m], h=48) for m in members)
            if sub_:
                h2 = (f'<div style="display: flex; align-items: center; gap: 6px; padding: 10px 2px 4px 14px; border-bottom: 1px solid var(--line2); font-size: 13px; font-weight: 700">'
                      f'<span style="color: var(--ink2)">{ic("shield", 14)}</span>{sub_}<span style="margin-left: auto; font-size: 12px; font-weight: 400; color: var(--ink2)">{len(members)}</span></div>')
                body += h2 + f'<div style="padding-left: 14px">{rows}</div>'
            else:
                body += rows
        out += h1 + body
    out = s.H("affil", f'<div>{out}</div>', 8)
    body = (topbar(f"{cat} {len(subs)}", back="개요", s=s, serif=True)
            + scroll(find_box(s, f"{cat} 안에서 찾기", "cfind") + f'<div style="margin-top: -10px; padding-bottom: 72px">{out}</div>', gap=12)
            + fab(NEW_LABEL[cat], s) + overlay)
    return screen(body)


ADD_KINDS = ["장", "인물", "국가", "세력", "장소", "용어"]


def add_sheet(s=S(), cat=None, name="하늬", desc="", kind="인물"):
    """새 문서 시트. 개요(cat=None)에서는 맨 위 분류 막대로 고르고, 분류 페이지에서는 그 분류로 바로 만든다."""
    k = cat or kind
    top = "" if cat else f'<div>{seg(ADD_KINDS, kind, s, "kind-", h=38)}</div>'
    affil = field("소속 (선택)", placeholder="예: 북해 연합 › 등불조합") if k == "인물" else ""
    inner = (top + field("이름", name, focused=True) + field("한 줄 설명 (선택)", desc, placeholder="예: 견습 항해사") + affil
             + f'<div style="display: flex; gap: 10px">{cell(btn("취소", "ghost"))}{cell(s.H("make", btn("만들기"), 999))}</div>')
    return sheet("새 문서" if not cat else NEW_LABEL[cat], inner)


def new_doc_sheet(cat="인물", s=S()):
    return add_sheet(s, cat=cat, name="단비", desc="")


def scr_char_sheet(s):
    return scr_overview_empty(overlay=add_sheet(s))



EDITOR_BLOCKS = [("scene", None, "선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다."),
                 ("line", "무진", "그러니까 더더욱 대답하지 마. 등이 꺼지면 우리도 길을 잃는다."),
                 ("note", None, "하늬, 발자국을 따라 무릎을 꿇는다."),
                 ("line", "하늬", "이건… 제 발자국이 아니에요.")]


def block(kind, who, text):
    if kind == "scene":
        return f'<div style="background: var(--inv); color: var(--onInv); border-radius: 4px; padding: 12px 14px; font: 500 14px/1.6 {SERIF}">{text}</div>'
    if kind == "note":
        return f'<div style="border: 1.5px dashed var(--line2); border-radius: 14px; padding: 10px 14px; font-size: 13px; line-height: 1.6; color: var(--ink2)">{text}</div>'
    return (f'<div style="display: flex; gap: 10px; align-items: flex-start">{avatar(who, 34)}<div style="display: flex; flex-direction: column; gap: 2px; min-width: 0">'
            f'<b style="font-size: 13px">{who}</b><span style="font-size: 15px; line-height: 1.55">{text}</span></div></div>')


COMPOSER_SHAPE = {"대사": "border: 1px solid var(--line2); border-radius: 22px",
                  "지침": "border: 1.5px dashed var(--line2); border-radius: 14px",
                  "장면": "border: 1.5px solid var(--ink); border-radius: 4px"}


def composer(s, text="", who="하늬", mode="대사", placeholder=None, bare=False):
    """입력란. 왼쪽 버튼이 모드마다 다르다 (사용자 지시 2026-12-08):
    대사 = 화자 프로필(눌러 화자 바꾸기) · 지침 = 첨부(다른 문서 연결·이미지 등 자료) · 장면 = 없음(입력란이 그 자리까지)."""
    ph = placeholder or {"대사": f"{who}의 대사", "지침": "지침 (행동·연기 지시)", "장면": "장면 (때·곳)"}[mode]
    t = (f'<span style="font-size: 15px">{text}</span><span style="display: inline-block; width: 2px; height: 18px; background: var(--ink); margin-left: 1px"></span>'
         if text else f'<span style="display: inline-block; width: 2px; height: 18px; background: var(--ink)"></span><span style="font-size: 15px; color: var(--ink2)">{ph}</span>')
    send = '<button type="button" aria-label="보내기" style="width: 44px; height: 44px; flex: none; border: 0; border-radius: 999px; background: var(--act); color: var(--onAct); display: inline-flex; align-items: center; justify-content: center">' + ic("send", 20) + '</button>'
    if mode == "대사":
        left = s.H("speaker", f'<button type="button" aria-label="화자 바꾸기 (지금 {who})" style="width: 44px; height: 44px; flex: none; border: 0; background: transparent; padding: 0; display: inline-flex; align-items: center; justify-content: center">{avatar(who, 38)}</button>', 999, False)
    elif mode == "지침":
        left = s.H("attach", f'<button type="button" aria-label="첨부 (문서 연결·이미지·자료)" style="width: 44px; height: 44px; flex: none; border: 1px solid var(--line2); border-radius: 999px; background: var(--surf); color: var(--ink); display: inline-flex; align-items: center; justify-content: center">{ic("clip", 20)}</button>', 999, False)
    else:
        left = ""
    font = f"font-family: {SERIF}; " if mode == "장면" else ""
    return (f'<div style="flex: none; padding: 8px 12px 16px; {"" if bare else "border-top: 1px solid var(--line); "}background: var(--surf); display: flex; flex-direction: column; gap: 12px">'
            f'<div style="display: flex; align-items: center; gap: 10px"><div style="width: 184px; flex: none">{seg(["대사", "지침", "장면"], mode, s, "mode-", h=32)}</div>'
            f'<span aria-hidden="true" style="flex: 1"></span></div>'
            f'<div style="display: flex; gap: 8px; align-items: center">{left}'
            f'<div style="flex: 1; min-height: 44px; {COMPOSER_SHAPE[mode]}; padding: 0 14px; display: flex; align-items: center; background: var(--bg); {font}">{t}</div>'
            f'{s.H("send", send, 999, False)}</div></div>')


def scr_editor(s=S(), chapter="3장 · 첫 번째 등", blocks=EDITOR_BLOCKS, text="", empty_msg=None, who="하늬", overlay=""):
    if empty_msg:
        content = f'<div style="flex: 1; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 14px; line-height: 1.6; color: var(--ink2); padding: 0 24px">{empty_msg}</div>'
    else:
        content = "".join(block(*b) for b in blocks)
    body = (topbar(chapter, menu=True, sub="원고", right=(("more", "장 메뉴", None),), s=s, serif=True)
            + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px; display: flex; flex-direction: column; justify-content: flex-end; gap: 12px">{content}</div>'
            + composer(s, text, who) + overlay)
    return screen(body)


WIKI = [("하늬", "인물", "견습 항해사"), ("무진", "인물", "「여름별」 선장"), ("여울", "인물", "안개 속의 목소리"),
        ("유리등", "용어", "기억을 태우는 등"), ("잔향", "용어", "대답하면 안 되는 목소리"),
        ("북해 연합", "국가", "북항이 속한 나라"), ("등불조합", "세력", "등을 지키는 사람들"), ("안개해", "장소", "지도가 통하지 않는 바다")]


def mono(name, kind, size=40):
    shape = {"인물": "border-radius: 8px; width: 32px; height: 40px", "용어": "border-radius: 999px; width: 40px; height: 40px",
             "국가": "border-radius: 2px; width: 40px; height: 40px; outline: 1.5px solid var(--ink); outline-offset: -5px",
             "세력": "border-radius: 4px 4px 16px 16px; width: 36px; height: 40px", "장소": "border-radius: 4px; width: 40px; height: 40px"}[kind]
    return f'<span style="{shape}; flex: none; border: 1.5px solid var(--ink); background: var(--surf); display: inline-flex; align-items: center; justify-content: center; font: 600 16px/1 {SERIF}">{name[0]}</span>'


def wcard(name, kind, sub):
    return (f'<button type="button" style="width: 100%; border: 1px solid var(--line); border-radius: 16px; background: var(--surf); padding: 12px; display: flex; gap: 10px; align-items: center; text-align: left; box-sizing: border-box">'
            f'{mono(name, kind)}<span style="display: flex; flex-direction: column; gap: 2px; min-width: 0"><b style="font-size: 15px">{name}</b><span style="font-size: 12px; color: var(--ink2)">{kind} · {sub}</span></span></button>')


def scr_wiki_list(s=S(), query=""):
    items = [w for w in WIKI if not query or query in w[0]]
    cards = "".join(s.H("card-" + n, wcard(n, k, sub), 16) for n, k, sub in items)
    search = field("찾기", query, "이름이나 본문으로 찾기", focused=bool(query))
    chips = "".join(f'<span style="min-height: 34px; display: inline-flex; align-items: center; padding: 0 12px; border-radius: 999px; font-size: 13px; font-weight: 600; {"background: var(--sel); color: var(--onSel)" if c == "전체" else "border: 1px solid var(--line2)"}">{c}</span>' for c in ("전체", "인물 3", "국가 1", "세력 1", "장소 1", "용어 2"))
    extra = '<span style="font-size: 13px; color: var(--ink2)">본문에 「유리등」이 나온 곳 · 원고 3곳, 위키 2곳</span>' if query else ""
    body = (topbar("위키", menu=True, s=s)
            + scroll(s.H("search", search, 12) + f'<div style="display: flex; gap: 6px; flex-wrap: wrap">{chips}</div>'
                     + f'<div style="display: grid; grid-template-columns: repeat(1, minmax(0, 1fr)); gap: 8px">{cards}</div>' + extra)
            + ("" if query else fab("새 문서")))
    return screen(body)


def scr_wiki_detail(s=S(), overlay=""):
    info = "".join(f'<div style="display: flex; gap: 10px; padding: 7px 0; border-top: 1px solid var(--line); font-size: 13px"><span style="width: 56px; color: var(--ink2)">{k}</span><span style="flex: 1">{v}</span></div>'
                   for k, v in (("분류", "항해 도구"), ("연료", "등지기의 기억"), ("관리", "등불조합")))
    rels = "".join(f'<div style="display: flex; justify-content: space-between; padding: 9px 0; border-top: 1px solid var(--line); font-size: 14px"><b>{a}</b><span style="color: var(--ink2)">{b}</span></div>'
                   for a, b in (("하늬", "물려받음"), ("안개해", "길잡이"), ("등불조합", "관리")))
    body = (topbar("유리등", menu=True, sub="위키 · 용어", right=(("edit", "편집", None),), s=s, serif=True)
            + scroll(f'<div style="display: flex; gap: 12px; align-items: center">{mono("유리등", "용어", 48)}<span style="display: flex; flex-direction: column"><b style="font: 700 20px/1.3 {SERIF}">유리등</b><span style="font-size: 13px; color: var(--ink2)">용어 · 기억을 태우는 등</span></span></div>'
                     + card(info, 12)
                     + section("1. 개요", '<p style="margin: 0; font-size: 14px; line-height: 1.65">안개해를 건너는 유일한 길잡이. 불이 밝을수록 등지기는 무언가를 하나씩 잊는다.</p>')
                     + section("관계", f"<div>{rels}</div>"))
            + overlay)
    return screen(body)


# 노드: 노드 위치(노드 영역 안 좌표). 화면보다 넓어서 일부가 잘려 보인다.
NODES = {"ch2": ("2장 · 잔향", "원고", 128, 22), "haneui": ("하늬", "인물", 140, 170), "mujin": ("무진", "인물", 8, 300),
         "yeoul": ("여울", "인물", 262, 250), "lamp": ("유리등", "용어", 120, 410), "fog": ("안개해", "장소", 300, 470),
         "guild": ("등불조합", "세력", -40, 470), "b1": ("대답할까?", "분기", 330, 40)}
EDGES = [("ch2", "haneui", "등장"), ("haneui", "yeoul", "어머니"), ("haneui", "lamp", "물려받음"), ("lamp", "fog", "길잡이"),
         ("mujin", "guild", "전 조합원"), ("yeoul", "fog", "사라진 곳"), ("ch2", "b1", "")]


def node_center(k):
    t, kind, x, y = NODES[k]
    w = {"원고": 112, "인물": 96, "용어": 92, "국가": 100, "세력": 100, "장소": 100, "분기": 46}[kind]
    h = {"분기": 46}.get(kind, 44)
    return x + w / 2, y + h / 2, w, h


def node_html(k, selected=False, target=False):
    t, kind, x, y = NODES[k]
    cx, cy, w, h = node_center(k)
    bd = "2.5px solid var(--focus)" if selected else ("2px dashed var(--focus)" if target else "1.5px solid var(--line2)")
    if kind == "분기":
        return (f'<button type="button" aria-label="분기점 {t}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; border: 0; background: transparent; padding: 0">'
                f'<span style="position: absolute; inset: 7px; transform: rotate(45deg); border: {bd}; background: var(--surf)"></span></button>')
    radius = {"원고": "4px", "인물": "10px", "용어": "999px", "국가": "2px", "세력": "6px 6px 18px 18px", "장소": "999px"}[kind]
    inner = (f'{avatar(t, 26)}<span>{t}</span>' if kind == "인물" else f'<span>{t}</span>')
    return (f'<button type="button" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box; border: {bd}; border-radius: {radius}; background: var(--surf); '
            f'display: inline-flex; align-items: center; justify-content: center; gap: 6px; font-size: 14px; font-weight: 600; padding: 0 8px">{inner}</button>')


def scr_map(s=S(), selected=None, linking=False, new_edge=None, sheet_html=""):
    edges = list(EDGES) + ([new_edge] if new_edge else [])
    lines, labels = "", ""
    for a, b, lab in edges:
        ax, ay, *_ = node_center(a)
        bx, by, *_ = node_center(b)
        dash = ' stroke-dasharray="5 5"' if b == "b1" else ""
        sw = "2.5" if new_edge and (a, b, lab) == new_edge else "1.5"
        lines += f'<line x1="{ax:.0f}" y1="{ay:.0f}" x2="{bx:.0f}" y2="{by:.0f}" stroke="var(--line2)" stroke-width="{sw}"{dash}></line>'
        if lab:
            mx, my = (ax + bx) / 2, (ay + by) / 2
            strong = new_edge and (a, b, lab) == new_edge
            labels += (f'<span style="position: absolute; left: {mx:.0f}px; top: {my:.0f}px; transform: translate(-50%, -50%); background: var(--surf); border: 1px solid {"var(--focus)" if strong else "var(--line2)"}; '
                       f'border-radius: 999px; padding: 2px 8px; font-size: 11px; font-weight: {"700" if strong else "500"}; color: var(--ink2); white-space: nowrap">{lab}</span>')
    nodes = ""
    for k in NODES:
        h = node_html(k, selected == k, linking and k == "mujin")
        if s.hl == "node-" + k:
            t, kind, x, y = NODES[k]
            cx, cy, w, hh = node_center(k)
            h = (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {hh}px">'
                 + s.H("node-" + k, node_html(k, selected == k, linking and k == "mujin").replace(f"position: absolute; left: {x}px; top: {y}px;", "position: relative;"), 10) + '</div>')
        nodes += h
    canvas = (f'<div style="flex: 1; min-height: 0; position: relative; overflow: hidden; background: var(--bg)">'
              f'<svg aria-hidden="true" width="420" height="560" style="position: absolute; left: 0; top: 0">{lines}</svg>{labels}{nodes}'
              f'<span style="position: absolute; right: 12px; top: 10px; font-size: 11px; color: var(--ink2); background: var(--surf); border: 1px solid var(--line); border-radius: 999px; padding: 4px 10px">끌어서 이동 · 오므려 전체</span>'
              + (f'<div style="position: absolute; left: 12px; right: 12px; top: 10px; background: var(--tst); color: var(--onTst); border-radius: 12px; padding: 10px 12px; font-size: 13px; display: flex; justify-content: space-between"><span>하늬와 이을 문서를 누르세요</span><b>취소</b></div>' if linking else "")
              + '</div>')
    bar = ""
    if selected and not linking:
        acts = "".join(cell(s.H("act-" + a, f'<button type="button" style="width: 100%; min-height: 40px; border: 0; border-radius: 999px; padding: 0 6px; background: {"var(--act)" if a == "선 잇기" else "var(--sc)"}; color: {"var(--onAct)" if a == "선 잇기" else "var(--ink)"}; font-size: 13px; font-weight: 600; display: inline-flex; align-items: center; justify-content: center; gap: 4px; white-space: nowrap">{ic(i, 16)}{a}</button>', 999))
                       for a, i in (("열기", "file"), ("선 잇기", "link"), ("각주", "fnote"), ("분기점", "branch")))
        bar = f'<div style="flex: none; margin: 0 12px; padding: 8px; border: 1px solid var(--line); border-radius: 18px; background: var(--surf); display: flex; flex-direction: column; gap: 6px"><b style="font-size: 13px; padding-left: 4px">하늬 · 인물</b><div style="display: flex; gap: 4px">{acts}</div></div>'
    body = topbar("노드", menu=True, right=(("search", "노드에서 찾기", None),), s=s) + canvas + bar + '<div style="height: 14px; flex: none"></div>' + sheet_html
    return screen(body)


def scr_label_sheet(s):
    inner = (f'<div style="display: flex; align-items: center; gap: 10px; font-size: 14px">{avatar("하늬", 32)}<span style="color: var(--ink2)">→</span>{avatar("무진", 32)}<span style="color: var(--ink2)">하늬에게 무진은…</span></div>'
             + field("관계 이름 (선 위에 보여요)", "스승", focused=True)
             + f'<div style="display: flex; gap: 10px">{cell(btn("이름 없이 잇기", "ghost"))}{cell(s.H("save", btn("저장"), 999))}</div>')
    return scr_map(S(), sheet_html=sheet("관계 잇기", inner))


def scr_settings(s=S()):
    rows = "".join(f'<div style="border-bottom: 1px solid var(--line)">{s.H("row-" + t, row(t, sub, ic_), 12)}</div>'
                   for t, sub, ic_ in (("테마", "라일락 레이븐 · 시스템 밝기 따름", "palette"), ("글꼴", "명조 읽기", "font"), ("앱 정보", "버전 · 오픈소스 라이선스", "sys")))
    return screen(topbar("설정", back="서재") + scroll(f"<div>{rows}</div>"))


def scr_theme(s=S(), color=False, app_icon=None):
    # 견본 색은 테마마다 --sw<키>* 변수(컬러 보드에서 채움). 없으면 단색 보드처럼 회색.
    tcard = lambda n, sub, on, k: (f'<button type="button" aria-pressed="{"true" if on else "false"}" style="border: {"2px solid var(--focus)" if on else "1px solid var(--line)"}; border-radius: 16px; background: var(--surf); padding: 10px; display: flex; flex-direction: column; gap: 8px; text-align: left">'
                                   f'<span style="height: 64px; border-radius: 10px; background: var(--sw{k}Bg, var(--sc)); border: 1px solid var(--line); display: flex; align-items: flex-end; gap: 6px; padding: 6px; box-sizing: border-box">'
                                   f'<span style="height: 12px; flex: 1; border-radius: 4px; background: var(--sw{k}Band, var(--inv))"></span>'
                                   f'<span style="width: 12px; height: 12px; flex: none; border-radius: 999px; background: var(--sw{k}Act, var(--ink2))"></span></span>'
                                   f'<b style="font-size: 14px">{n}</b><span style="font-size: 12px; color: var(--ink2)">{sub}</span></button>')
    cards = tcard("라일락 레이븐", "기본", True, "Lr") + tcard("시빌라이트 네이비", "", False, "Nv") + tcard("먹 흑백", "", False, "Mi")
    body = (topbar("테마", back="설정")
            + scroll(section("밝기", seg(["라이트", "다크", "시스템"], "시스템", s, "mode-", h=40))
                     + section("테마", f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">{cards}</div>')
                     + btn("파일에서 테마 불러오기", "secondary", "down")
                     + '<span style="font-size: 12px; color: var(--ink2)">고르는 즉시 바뀌어요. 저장 버튼은 없어요.</span>'
                     + f'<div style="border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); margin-top: 4px">{s.H("row-앱 아이콘", A.theme_row(color, app_icon or A.DEFAULT), 12)}</div>'))
    return screen(body)


def scr_app_icon(s=S(), color=False, sel=None, hl=None, overlay=""):
    """설정 › 테마 › 앱 아이콘: 안내 한 줄 + 8개 격자(커버 3열). 누르면 확인 대화상자."""
    body = topbar("앱 아이콘", back="테마") + scroll(A.picker_body(sel or A.DEFAULT, 3, s, hl, color), gap=16)
    return screen(body + overlay)


def scr_overview_wide():
    tree_item = lambda t, ind=0, b=False: f'<span style="padding: 6px 10px 6px {10 + ind * 14}px; font-size: 13px; {"font-weight: 700; color: var(--onInv)" if b else "color: var(--onInv2)"}">{t}</span>'
    dest = "".join(f'<span style="min-height: 44px; display: flex; align-items: center; gap: 10px; padding: 0 12px; border-radius: 14px; font-size: 14px; font-weight: 600; '
                   f'{"background: var(--invSel); color: var(--onInvSel)" if l == "개요" else "color: var(--onInv)"}">{ic(i, 20)}{l}</span>' for l, i in DOCK)
    panel = (f'<nav aria-label="프로젝트" style="width: 248px; flex: none; background: var(--inv); color: var(--onInv); padding: 14px 10px; display: flex; flex-direction: column; gap: 4px; box-sizing: border-box">'
             f'<span style="display: flex; align-items: center; gap: 4px; font-size: 13px; color: var(--onInv2); padding: 0 6px; min-height: 36px">{ic("back", 16)}서재</span>'
             f'<b style="font: 700 18px/1.3 {SERIF}; padding: 2px 10px 10px">유리등 항로</b>'
             f'<div style="min-height: 40px; margin: 0 4px 8px; border: 1px solid var(--onInv2); border-radius: 12px; display: flex; align-items: center; gap: 8px; padding: 0 10px; font-size: 13px; color: var(--onInv2)">{ic("search", 16)}찾기</div>{dest}'
             f'<span style="height: 1px; background: var(--onInv2); opacity: .4; margin: 10px 6px"></span>'
             f'<span style="font-size: 11px; font-weight: 700; color: var(--onInv2); padding: 0 10px 4px">문서</span>'
             + tree_item("원고", 0, True) + tree_item("1장 · 여름별", 1) + tree_item("2장 · 잔향", 1) + tree_item("3장 · 첫 번째 등", 1)
             + tree_item("위키", 0, True) + tree_item("인물 12 · 국가 3 · 세력 3", 1) + tree_item("장소 6 · 용어 9", 1)
             + f'<span style="margin-top: auto; display: flex; align-items: center; gap: 10px; min-height: 40px; padding: 0 12px; font-size: 14px">{ic("set", 18)}설정</span></nav>')
    main = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{topbar(right=(("more", "프로젝트 메뉴", None),))}'
            f'<div style="flex: 1; padding: 0 28px 24px; display: flex; flex-direction: column; gap: 14px">'
            f'{overview_head("유리등 항로", "안개 바다를 건너는 등대선의 견습 항해사 이야기. 북항에서 소금등대까지, 대답하면 안 되는 목소리를 지나간다.")}'
            + find_box()
            + card(f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">이어 쓰기 · 3장 · 첫 번째 등</span><span style="font-size: 14px; line-height: 1.5">하늬 「이건… 제 발자국이 아니에요.」</span>{btn("이어 쓰기", icon="pen", h=44)}', 14)
            + cat_menu(cols=2)
            + '</div></div>')
    return screen(panel + main, 880, 800, 24, "row")


# ───────────────────────── 보드 ─────────────────────────
SCALE = .75
MW, MH = int(380 * SCALE), int(820 * SCALE)


def mini(html):
    return f'<div style="width: {MW}px; height: {MH}px; flex: none; overflow: hidden"><div style="width: 380px; height: 820px; transform: scale({SCALE}); transform-origin: 0 0">{html}</div></div>'


def badge(n, size=26):
    return f'<span aria-hidden="true" style="width: {size}px; height: {size}px; flex: none; border-radius: 999px; background: var(--ann); color: #fff; font: 700 14px/{size}px {SANS}; text-align: center">{n}</span>'


def legend():
    return (f'<div style="display: flex; gap: 18px; align-items: center; font-size: 13px; color: var(--ink2)">'
            f'<span style="display: inline-flex; gap: 6px; align-items: center"><span style="width: 22px; height: 14px; border: 3px dashed var(--ann); border-radius: 4px"></span>누르는 곳</span>'
            f'<span style="display: inline-flex; gap: 6px; align-items: center"><span style="width: 22px; height: 14px; background: var(--inv); border-radius: 3px"></span>반대 색 띠(장면 블록·사이드 패널)</span>'
            f'<span>색은 빼고 회색으로만 — 구조와 흐름을 먼저 본다</span></div>')


def task_board(fname, num, title, goal, tally, steps, notes):
    """steps: [(누르는 것 설명 or None(결과), 화면 html)]"""
    cols = ""
    for i, (cap, html) in enumerate(steps):
        if i:
            cols += f'<div aria-hidden="true" style="width: 40px; flex: none; align-self: center; margin-top: 56px; color: var(--ink2); display: flex; justify-content: center">{ic("chevr", 28, 2)}</div>'
        head = (f'<div style="display: flex; gap: 8px; align-items: flex-start; min-height: 48px">{badge(i + 1)}<span style="font-size: 14px; line-height: 1.45">{cap}</span></div>' if cap
                else f'<div style="display: flex; gap: 8px; align-items: flex-start; min-height: 48px"><span style="width: 26px; height: 26px; flex: none; border-radius: 999px; border: 2px solid var(--ink); display: inline-flex; align-items: center; justify-content: center">{ic("check", 16, 2.4)}</span><span style="font-size: 14px; line-height: 1.45; font-weight: 600">끝 · 결과 화면</span></div>')
        cols += f'<div style="width: {MW}px; flex: none; display: flex; flex-direction: column; gap: 8px">{head}{mini(html)}</div>'
    n = len(steps)
    W = 48 * 2 + n * MW + (n - 1) * 40
    W = max(W, 1100)
    H = 48 + 128 + 56 + MH + 40 + 30 + 40
    note_html = "".join(f'<li>{t}</li>' for t in notes)
    body = f"""<div style="padding: 40px 48px; display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; justify-content: space-between; gap: 24px; align-items: flex-start">
  <div style="display: flex; flex-direction: column; gap: 6px; min-width: 0">
    <span style="font-size: 13px; font-weight: 700; color: var(--ink2)">과업 {num}</span>
    <h1 style="margin: 0; font: 700 28px/1.25 {SERIF}">{title}</h1>
    <p style="margin: 0; font-size: 14px; line-height: 1.55; color: var(--ink2); max-width: 760px">{goal}</p>
  </div>
  <div style="flex: none; border: 1.5px solid var(--ink); border-radius: 16px; padding: 12px 18px; display: flex; flex-direction: column; gap: 2px; text-align: right"><b style="font-size: 22px">{tally[0]}</b><span style="font-size: 13px; color: var(--ink2)">{tally[1]}</span></div>
</div>
<div style="display: flex; align-items: flex-start">{cols}</div>
<ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.7; color: var(--ink2)">{note_html}</ul>
</div>"""
    return fname, page_static(f"과업 {num} · {title}", W, H, body), (W, H)


def composer_board():
    def col(title, sub, inner):
        return (f'<div style="width: 380px; flex: none; display: flex; flex-direction: column; gap: 10px">'
                f'<div style="display: flex; flex-direction: column; gap: 3px; min-height: 64px"><b style="font: 700 19px/1.3 {SERIF}">{title}</b><span style="font-size: 13px; line-height: 1.5; color: var(--ink2)">{sub}</span></div>{inner}</div>')
    frame = lambda inner, h=300: f'<div style="height: {h}px; border: 1px solid var(--line2); border-radius: 24px; overflow: hidden; background: var(--bg); display: flex; flex-direction: column; justify-content: flex-end; position: relative">{inner}</div>'
    menu = (f'<div style="position: absolute; left: 12px; bottom: 116px; width: 240px; background: var(--surf); border: 1px solid var(--line); border-radius: 18px; padding: 6px; box-shadow: 0 8px 24px rgba(0,0,0,.12)">'
            + "".join(f'<div style="min-height: 48px; display: flex; align-items: center; gap: 12px; padding: 0 12px; border-radius: 12px; font-size: 14px"><span style="color: var(--ink2)">{ic(i, 20)}</span><span style="display: flex; flex-direction: column"><b style="font-weight: 600">{t}</b><span style="font-size: 11px; color: var(--ink2)">{d}</span></span></div>'
                      for i, t, d in (("link", "문서 연결", "다른 장·위키 문서를 잇는다"), ("image", "이미지", "사진·그림"), ("file", "자료 파일", "참고 자료"))) + '</div>')
    note = (f'<div style="border: 1.5px dashed var(--line2); border-radius: 14px; padding: 10px 14px; display: flex; flex-direction: column; gap: 8px; background: var(--surf)">'
            f'<span style="font-size: 13px; line-height: 1.6; color: var(--ink2)">무진은 하늬 쪽을 보지 않는다. 유리등의 심지만 천천히 돌린다.</span>'
            f'<div style="display: flex; gap: 6px; flex-wrap: wrap"><span style="display: inline-flex; align-items: center; gap: 6px; min-height: 32px; padding: 0 10px; border: 1px solid var(--line2); border-radius: 999px; font-size: 12px; font-weight: 600">{ic("link", 14)}유리등 · 위키</span>'
            f'<span style="display: inline-flex; align-items: center; gap: 6px; min-height: 32px; padding: 0 10px; border: 1px solid var(--line2); border-radius: 999px; font-size: 12px; font-weight: 600">{ic("image", 14)}갑판 스케치.jpg</span></div>'
            f'<div style="height: 96px; border-radius: 10px; background: var(--sc); display: flex; align-items: center; justify-content: center; color: var(--ink2)">{ic("image", 28)}</div></div>')
    cols = (col("대사", "왼쪽 = 화자 프로필. 눌러서 화자를 바꾼다.", frame(composer(S(), mode="대사", bare=True)))
            + col("지침", "왼쪽 = 첨부. 다른 문서 연결 · 이미지 · 자료 파일.", frame(menu + composer(S("attach", 1), mode="지침", bare=True)))
            + col("장면", "왼쪽 버튼 없음. 입력란이 그 자리까지 넓어진다. 장면은 명조.", frame(composer(S(), mode="장면", bare=True)))
            + col("지침 블록 · 첨부 결과", "연결한 문서는 칩(눌러 열기), 이미지는 작은 미리보기.", f'<div style="height: 300px; display: flex; flex-direction: column; justify-content: flex-end">{note}</div>'))
    W, H = 48 * 2 + 380 * 4 + 56 * 3, 40 + 110 + 74 + 300 + 48
    body = f"""<div style="padding: 40px 48px; display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px">
<div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">입력란 · 모드마다 왼쪽 버튼</h1>
<p style="margin: 6px 0 0; font-size: 14px; line-height: 1.55; color: var(--ink2)">대사는 화자 프로필, 지침은 첨부, 장면은 버튼 없이 넓게. 모드 막대는 왼쪽에 짧게 두고 보내기 바로 위는 비워 둔다(장면을 누르려다 보내기, 보내려다 장면을 누르는 일 방지). 입력란 모양도 블록 모양을 따른다(대사 둥근 알약 · 지침 점선 · 장면 각진 띠).</p></div>
{legend()}</div>
<div style="display: flex; gap: 56px; align-items: flex-start">{cols}</div>
</div>"""
    return "flow/Composer.dc.html", page_static("입력란 · 모드마다 왼쪽 버튼", W, H, body), (W, H)


def screens_board():
    caps = [("서재", "앱 첫 화면 · 독 없음", "하는 일: 이어 쓰거나 프로젝트를 고른다", "주 버튼: 이어 쓰기", scr_library()),
            ("개요 · 새 프로젝트", "프로젝트 홈(비어 있을 때)", "하는 일: 무엇부터 할지 고른다", "주 버튼: 첫 장 쓰기", scr_overview_empty()),
            ("개요", "프로젝트 홈 · 설정 화면처럼 분류 목록", "하는 일: 무엇이 있는지 보고 분류로 들어간다", "오른쪽 아래 떠 있는 + = 새 문서", scr_overview(S("cat-인물", 1))),
            ("새 문서 · 개요에서", "개요의 + 를 누르면", "맨 위 분류 막대로 장·인물·국가·세력·장소·용어를 고른다", "이름만 쓰면 끝 · 인물은 소속(선택)", scr_overview(overlay=add_sheet(S("kind-인물", 1)))),
            ("분류 페이지", "개요에서 「인물」을 누르면", "소속으로 묶는다: 국가(또는 국가급 세력) › 그 나라의 세력", "주 버튼: 오른쪽 아래 + 새 인물", scr_category(S("affil", 1))),
            ("새 문서 · 분류 페이지에서", "분류 페이지의 + 를 누르면", "분류를 고르지 않는다 — 그 분류(인물)로 만든다", "분류 막대 없음 · 나머지는 같은 시트", scr_category(overlay=new_doc_sheet("인물", S("make", 1)))),
            ("사이드 패널 · 커버", "왼쪽 위 ≡로 연다 (반대 색 띠)", "하는 일: 프로젝트 안 어디로든 간다", "찾기 · 4곳 · 문서 목록 · 설정", scr_overview(overlay=drawer("개요")))]
    cols = "".join(f"""<div style="display: flex; flex-direction: column; gap: 12px; width: 380px; flex: none">
<div style="display: flex; flex-direction: column; gap: 3px; min-height: 92px"><b style="font: 700 20px/1.3 {SERIF}">{a}</b><span style="font-size: 13px; color: var(--ink2)">{b}</span><span style="font-size: 13px">{c}</span><span style="font-size: 13px; font-weight: 700">{d}</span></div>{html}</div>""" for a, b, c, d, html in caps)
    wide = f"""<div style="display: flex; flex-direction: column; gap: 12px; width: 880px; flex: none">
<div style="display: flex; flex-direction: column; gap: 3px; min-height: 92px"><b style="font: 700 20px/1.3 {SERIF}">개요 · 펼친 화면</b><span style="font-size: 13px; color: var(--ink2)">사이드 패널(반대 색 띠) = 커버에서 ≡로 여는 것과 같은 내용, 항상 보임</span><span style="font-size: 13px">개요의 분류 목록이 「파일 탐색기」를 대신한다 — 파일 내부가 아니라 장·위키 문서</span><span style="font-size: 13px; font-weight: 700">노드 탭 = 같은 문서를 관계도로 본 것</span></div>{scr_overview_wide()}</div>"""
    W = 48 * 2 + 380 * 7 + 880 + 56 * 7
    H = 40 + 120 + 104 + 820 + 48
    body = f"""<div style="padding: 40px 48px; display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px">
<div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">새로 생긴 화면 · 서재와 개요</h1>
<p style="margin: 6px 0 0; font-size: 14px; line-height: 1.55; color: var(--ink2); max-width: 900px">앱 밖은 서재 한 화면(홈·라이브러리·아카이브를 합침, 보관은 탭). 프로젝트에 들어가면 개요가 첫 화면이다. 독은 없다 — 프로젝트 안은 사이드 패널 하나(커버는 ≡, 펼침은 항상)로 오가고, 에디터·노드 캔버스는 화면을 다 쓴다.</p></div>
{legend()}</div>
<div style="display: flex; gap: 56px; align-items: flex-start">{cols}{wide}</div>
</div>"""
    return "flow/Screens.dc.html", page_static("새로 생긴 화면 · 서재와 개요", W, H, body), (W, H)


def ia_board():
    def box(name, job, primary, items, w=250, band=False, dashed=False):
        bg = "var(--inv)" if band else "var(--surf)"
        fg = "var(--onInv)" if band else "var(--ink)"
        fg2 = "var(--onInv2)" if band else "var(--ink2)"
        bd = "1.5px dashed var(--line2)" if dashed else ("0" if band else "1.5px solid var(--ink)")
        lis = "".join(f"<li>{x}</li>" for x in items)
        return (f'<div style="width: {w}px; box-sizing: border-box; background: {bg}; color: {fg}; border: {bd}; border-radius: 18px; padding: 16px; display: flex; flex-direction: column; gap: 8px">'
                f'<b style="font: 700 20px/1.2 {SERIF}">{name}</b><span style="font-size: 13px; line-height: 1.5">{job}</span>'
                f'<span style="align-self: flex-start; font-size: 12px; font-weight: 700; border: 1px solid {fg2}; border-radius: 999px; padding: 3px 10px">주 버튼 · {primary}</span>'
                f'<ul style="margin: 0; padding-left: 16px; font-size: 12px; line-height: 1.6; color: {fg2}">{lis}</ul></div>')

    def sub(name, desc, w=250):
        return (f'<div style="width: {w}px; box-sizing: border-box; border: 1px solid var(--line2); border-radius: 14px; background: var(--surf); padding: 10px 14px; display: flex; flex-direction: column; gap: 2px">'
                f'<b style="font-size: 14px">{name}</b><span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">{desc}</span></div>')

    down = f'<div aria-hidden="true" style="height: 26px; display: flex; justify-content: center; color: var(--ink2)">{ic("chev", 22, 2)}</div>'
    arrow = lambda label: (f'<div style="width: 96px; flex: none; align-self: center; display: flex; flex-direction: column; align-items: center; gap: 2px; color: var(--ink2); font-size: 12px; text-align: center">'
                           f'{ic("chevr", 30, 2)}<span>{label}</span></div>')
    dests = [
        (box("개요", "이 프로젝트에 무엇이 있고 어디로 갈지", "이어 쓰기", ["찾기(이름·본문)", "이어 쓰기", "분류 목록(설정 화면처럼): 원고·인물·국가·세력·장소·용어·노드 · 분류 추가", "오른쪽 아래 + = 새 문서", "보관한 문서"], 240),
         [sub("분류 페이지", "소속별 묶음(국가 › 세력) · 분류 안 찾기 · 오른쪽 아래 + = 그 분류로 새 문서 · 원고·노드는 그 탭으로", 240), sub("새 문서 시트", "개요의 + = 맨 위 분류 막대로 고르기 · 분류 페이지의 + = 바로 그 분류", 240)]),
        (box("원고", "장을 고르고 쓴다", "새 장", ["장 목록(분기 표시)", "장을 누르면 에디터"], 240),
         [sub("에디터", "대사(화자 프로필)·지침(첨부)·장면 / 밀거나 길게 눌러 고치기 · 주 버튼: 보내기", 240)]),
        (box("노드", "문서 사이 관계를 보고 잇는다", "선 잇기", ["화면보다 큰 캔버스, 끌어 이동 · 오므려 전체", "노드 = 장·위키 문서·분기점·각주", "노드를 누르면 선택 막대"], 240),
         [sub("선택 막대", "열기 · 선 잇기 · 각주 · 분기점", 240), sub("관계 이름 시트", "선 위에 보일 이름", 240)]),
        (box("위키", "설정을 찾고 고친다", "찾기", ["찾기(이름·본문) · 분류 칩", "카드 목록"], 240),
         [sub("세부", "인포박스 · 번호 섹션 · 각주 · 관계(행) · 주 버튼: 편집", 240)]),
    ]
    dcols = "".join(f'<div style="display: flex; flex-direction: column; align-items: center">{b}{down if subs else ""}' + down.join(subs) + '</div>' for b, subs in dests)
    rules = ["<b>독 없음</b>: 프로젝트 안은 사이드 패널 하나로 오간다. 커버는 왼쪽 위 ≡로 열고, 펼친 화면은 항상 보인다. 에디터·노드 캔버스는 화면을 다 쓴다.",
             "<b>탭마다 위치를 기억</b>: 원고에서 위키로 갔다가 원고를 누르면 쓰던 장·쓰던 글자 그대로.",
             "<b>뒤로</b>: 사이드 패널·링크로 연 화면에서 시스템 뒤로 = 연 곳으로. 개요에서 뒤로 = 서재.",
             "<b>사이드 패널</b>(반대 색 띠): 프로젝트 찾기(이름·본문) · 개요·원고·노드·위키 · 문서 목록(장·위키) · 설정.",
             "<b>파일 형식은 숨긴다</b>: .cvlt 내부는 보이지 않는다. 보이는 것은 서재의 「파일 열기」, 작은 저장 상태, 새 형식 파일의 읽기 전용 안내.",
             "<b>보관</b>: 프로젝트는 서재 「보관」 탭, 장·위키 문서는 개요의 「보관한 문서」. 지우지 않고 숨긴다."]
    W, H = 1720, 920
    body = f"""<div style="padding: 40px 48px; display: flex; flex-direction: column; gap: 26px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px">
<div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">화면 구조</h1>
<p style="margin: 6px 0 0; font-size: 14px; line-height: 1.55; color: var(--ink2)">상자마다 하는 일 하나와 주 버튼 하나. 아래 과업 1~5가 이 구조 위에서 몇 번 눌러 끝나는지 보여 준다.</p></div>
{legend()}</div>
<div style="display: flex; align-items: flex-start; gap: 0">
  <div style="display: flex; flex-direction: column; align-items: center; gap: 0">
    {box("서재", "이어 쓰거나 프로젝트를 고른다 (앱 첫 화면)", "이어 쓰기", ["이어 쓰기 카드", "프로젝트 목록 · 「진행 중 | 보관」 탭", "새 프로젝트 · 파일 열기 · 설정"], 260)}
    {down}
    {sub("설정", "테마 · 글꼴 · 앱 정보 (서재 ⚙ · 사이드 패널 아래)", 260)}
    {down}
    {sub("테마", "밝기(라이트·다크·시스템) · 테마 카드 · 파일에서 불러오기 · 앱 아이콘 › 8개 격자", 260)}
  </div>
  {arrow("프로젝트를<br>누르면")}
  <div style="display: flex; flex-direction: column; gap: 14px; padding: 18px; border: 1.5px dashed var(--line2); border-radius: 24px">
    <span style="font-size: 13px; font-weight: 700; color: var(--ink2)">프로젝트 안 · 사이드 패널로 오간다 (커버: 왼쪽 위 ≡ · 펼침: 항상 보임)</span>
    <div style="display: flex; gap: 16px; align-items: flex-start">{dcols}</div>
    <div style="align-self: stretch; min-height: 56px; border-radius: 20px; background: var(--inv); color: var(--onInv); display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 13px; font-weight: 700; padding: 0 18px">
      <span>사이드 패널</span><span style="color: var(--onInv2); font-weight: 500">찾기 · 개요 · 원고 · 노드 · 위키 · 문서 목록 · 설정</span></div>
  </div>
</div>
<section style="display: flex; flex-direction: column; gap: 8px"><h2 style="margin: 0; font-size: 16px">이동 규칙</h2>
<ol style="margin: 0; padding-left: 20px; font-size: 14px; line-height: 1.75; columns: 2; column-gap: 48px">{"".join(f"<li>{r}</li>" for r in rules)}</ol></section>
</div>"""
    return "flow/Structure.dc.html", page_static("화면 구조", W, H, body), (W, H)


def tasks():
    out = []
    out.append(task_board("flow/Task1.dc.html", 1, "새 세계관 시작 → 인물 추가 → 첫 장면 쓰기",
                          "처음 쓰는 사람이 프로젝트를 만들고, 주인공을 하나 등록하고, 첫 블록을 보내기까지.",
                          ("누르기 6번", "입력 3번 · 화면 이동 2번"),
                          [("서재 오른쪽 아래 「+ 새 프로젝트」", scr_library(S("newproj", 1))),
                           ("제목만 쓰고 「만들기」 — 소개는 나중에", scr_new_sheet(S("create", 2))),
                           ("새 프로젝트의 개요. 오른쪽 아래 「+ 새 문서」", scr_overview_empty(S("fab", 3))),
                           ("맨 위 분류 막대는 인물(기본). 이름 「하늬」 → 「만들기」", scr_char_sheet(S("make", 4))),
                           ("개요로 돌아옴(하늬가 보임). 「첫 장 쓰기」", scr_overview_empty(S("firstch", 5), True, toast("하늬를 만들었어요", "열기"))),
                           ("1장 에디터. 화자는 하늬로 정해져 있다. 쓰고 「보내기」",
                            scr_editor(S("send", 6), "1장", text="선장님, 방금… 누가 제 이름을", empty_msg="첫 블록을 써 보세요.<br>인물이 하늬 한 명이라 화자는 하늬로 정해져 있어요.<br>장면으로 시작하려면 위의 「장면」을 누르세요."))],
                          ["새 문서는 어디서든 오른쪽 아래 떠 있는 + — 개요에서는 맨 위 막대로 분류를 고르고, 분류 페이지에서는 그 분류로 바로 만든다. 이름 한 칸이면 끝(토스트 「열기」로 세부 페이지).",
                           "첫 장은 제목 없이 「1장」으로 바로 열린다. 장 제목은 원고 목록에서 언제든 바꾼다.",
                           "인물이 한 명뿐이면 화자를 고를 필요가 없다. 둘 이상이면 마지막 화자가 기본."]))
    out.append(task_board("flow/Task2.dc.html", 2, "다음 날 이어 쓰기",
                          "앱을 열자마자 어제 멈춘 자리에서 바로 쓰기.",
                          ("누르기 1번", "앱 열기 → 바로 입력"),
                          [("앱을 열면 서재. 맨 위 「이어 쓰기」", scr_library(S("continue", 1))),
                           (None, scr_editor(S(), "3장 · 첫 번째 등", text="", who="하늬"))],
                          ["에디터는 마지막 블록이 보이게 열리고, 입력란은 마지막 화자(하늬)·대사 모드로 준비돼 있다.",
                           "프로젝트 안에서는 개요의 「이어 쓰기」가 같은 일을 한다.",
                           "펼친 화면에서도 같다."]))
    T = "유리등이 한 번 깜박이고"
    out.append(task_board("flow/Task3.dc.html", 3, "쓰다가 설정 찾아보기",
                          "3장을 쓰다가 「유리등」 설정이 기억나지 않을 때, 확인하고 쓰던 자리로 돌아오기.",
                          ("누르기 3번", "입력 1번 · 뒤로 1번 · 쓰던 글 그대로"),
                          [("쓰던 중. 왼쪽 위 ≡", scr_editor(S("menu", 1), text=T)),
                           ("사이드 패널 찾기에 「유리등」", scr_editor(S(), text=T, overlay=drawer("원고", S("d-search", 2), "유리등", True))),
                           ("찾은 문서 「유리등 · 용어」", scr_editor(S(), text=T, overlay=drawer("원고", S("d-res", 3), "유리등", True))),
                           ("읽고 나서 시스템 뒤로", scr_wiki_detail(S(), overlay=sysback())),
                           (None, scr_editor(S(), text=T))],
                          ["사이드 패널의 찾기는 프로젝트 전체(장 본문·위키 이름·본문)를 찾는다. 위키 탭의 찾기와 같은 기능.",
                           "패널에서 연 문서는 뒤로 한 번이면 쓰던 장으로 돌아온다. 입력 중이던 글도 남는다.",
                           "펼친 화면은 패널이 늘 보여서 1번(≡)이 빠진다."]))
    out.append(task_board("flow/Task4.dc.html", 4, "관계 잇기",
                          "하늬와 무진 사이에 「스승」 관계를 만들기. 노드 화면에서 두 노드를 차례로 누른다.",
                          ("누르기 6번", "입력 1번"),
                          [("개요에서 왼쪽 위 ≡", scr_overview(S("menu", 1))),
                           ("사이드 패널 「노드」", scr_overview(overlay=drawer("개요", S("d-노드", 2)))),
                           ("하늬 노드를 누른다", scr_map(S("node-haneui", 3))),
                           ("선택 막대의 「선 잇기」", scr_map(S("act-선 잇기", 4), selected="haneui")),
                           ("이을 상대 무진을 누른다", scr_map(S("node-mujin", 5), selected="haneui", linking=True)),
                           ("관계 이름 「스승」 → 「저장」", scr_label_sheet(S("save", 6))),
                           (None, scr_map(S(), new_edge=("haneui", "mujin", "스승")))],
                          ["노드 캔버스는 화면보다 크고 일부만 보인다. 끌어서 옮기고, 오므리면 전체가 보인다. 독이 없어 캔버스가 화면 끝까지 쓴다.",
                           "관계 이름은 비워 둘 수 있다(「이름 없이 잇기」).",
                           "같은 관계는 위키 세부의 「관계」에도 행으로 나타난다(노드와 위키가 같은 데이터)."]))
    out.append(task_board("flow/Task5.dc.html", 5, "테마 바꾸기",
                          "서재에서 설정으로 가서 밝기나 테마를 바꾸기.",
                          ("누르기 3번", "바로 적용"),
                          [("서재 오른쪽 위 설정", scr_library(S("settings", 1))),
                           ("「테마」", scr_settings(S("row-테마", 2))),
                           ("밝기 「다크」 또는 테마 카드", scr_theme(S("mode-다크", 3)))],
                          ["프로젝트 안에서는 사이드 패널 아래 「설정」.",
                           "고르는 즉시 바뀌고, 저장 버튼은 없다. 테마 팩은 「파일에서 테마 불러오기」."]))
    pick = A.ICONS[3]
    out.append(task_board("flow/Task6.dc.html", 6, "앱 아이콘 바꾸기",
                          "설정에서 앱 아이콘을 「" + pick["name"] + "」" + A.ro(pick["name"])[len(pick["name"]):] + " 바꾸기. 시작 화면(스플래시)도 그 아이콘의 것으로 바뀐다.",
                          ("누르기 5번", "앱이 닫힘 → 다시 열기"),
                          [("서재 오른쪽 위 설정", scr_library(S("settings", 1))),
                           ("「테마」", scr_settings(S("row-테마", 2))),
                           ("맨 아래 「앱 아이콘」 행", scr_theme(S("row-앱 아이콘", 3))),
                           ("바꿀 아이콘", scr_app_icon(S("icon-" + pick["id"], 4), hl=pick["id"])),
                           ("확인 「아이콘 바꾸기」", scr_app_icon(overlay=A.confirm_dialog(pick, S("apply", 5), False))),
                           (None, screen(A.next_launch(pick, False)))],
                          ["참고안(research/app-icon-picker.md): 설정 행에 지금 아이콘(DuckDuckGo) · 별도 화면 격자 · 바깥 테 · 확인 대화상자(Signal · DuckDuckGo · Firefox). 기본 아이콘은 첫 칸, 배지 없음.",
                           "확인을 받는 까닭: 지금 쓰는 아이콘 진입점을 끄면 시스템이 앱 화면을 닫는다(AOSP 코드). 「앱이 닫혀요」를 미리 알린다.",
                           "홈 화면 반영은 1초 이상 걸릴 수 있다. 바꾸지 못하면 아래에 「아이콘을 바꾸지 못했어요 · 다시 시도」.",
                           "흐름 보드는 단색이라 아이콘도 한 색(테마 아이콘처럼)으로 보인다. 색은 5 · 설정 › 테마 페이지."]))
    return out


TITLES = {
    "flow/Structure.dc.html": "화면 구조 · 서재 / 프로젝트 안 사이드 패널 · 이동 규칙",
    "flow/Screens.dc.html": "새로 생긴 화면 · 서재 · 개요(빈/채움) · 새 문서(개요/분류) · 분류 페이지(소속) · 사이드 패널 · 개요 펼침",
    "flow/Composer.dc.html": "입력란 · 대사=프로필 / 지침=첨부 / 장면=넓게",
    "flow/Task1.dc.html": "과업 1 · 새 세계관 → 인물 추가 → 첫 장면 (6번)",
    "flow/Task2.dc.html": "과업 2 · 다음 날 이어 쓰기 (1번)",
    "flow/Task3.dc.html": "과업 3 · 쓰다가 설정 찾아보기 (3번 + 뒤로)",
    "flow/Task4.dc.html": "과업 4 · 관계 잇기 (6번)",
    "flow/Task5.dc.html": "과업 5 · 테마 바꾸기 (3번)",
    "flow/Task6.dc.html": "과업 6 · 앱 아이콘 바꾸기 (5번 · 앱이 닫힘)",
}

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "project"
    boards = [ia_board(), screens_board(), composer_board()] + tasks()
    sizes = {}
    for name, html, wh in boards:
        write(root, name, html)
        sizes[name] = wh
    print(json.dumps(sizes, ensure_ascii=False))
