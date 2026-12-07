"""화면 구조 · 과업 흐름 페이지 (단색 와이어프레임).

사용자 지적(2026-12-07): 기능별 시안이 사용성을 제쳐 두었다 — 프로젝트 홈 없음, 독 구성 혼란,
파일 내부 탐색기 불필요. → 화면 구조와 과업 흐름(몇 번 눌러 끝나는지)을 색 없이 먼저 확인받는다.

실행: design/features 에서  python3 gen/flow.py project
"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import ic, SANS, SERIF, FONT_LINK, write

# 단색 팔레트(회색 + 주석 파랑 하나). 띠(반대 색)는 구조라서 그대로 보인다.
MONO = dict(bg="#f7f7f7", surf="#ffffff", sc="#efefef", sc2="#e2e2e2", ink="#202020", ink2="#5f5f5f",
            line="#d9d9d9", line2="#b4b4b4", inv="#202020", onInv="#fafafa", onInv2="#a8a8a8",
            invSel="#fafafa", onInvSel="#202020", ann="#0B63C4", scrim="rgba(17,17,17,.34)")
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
    sty = {"primary": "border: 0; background: var(--ink); color: var(--surf)",
           "secondary": "border: 1px solid var(--line2); background: var(--surf); color: var(--ink)",
           "ghost": "border: 0; background: transparent; color: var(--ink)"}[kind]
    return f'<button type="button" style="{base}; {sty}">{ic(icon, 18) if icon else ""}{label}</button>'


def iconbtn(icon, label, s=None, key=None):
    b = f'<button type="button" aria-label="{label}" style="width: 44px; height: 44px; border: 0; border-radius: 999px; background: transparent; color: var(--ink); display: inline-flex; align-items: center; justify-content: center">{ic(icon, 22)}</button>'
    return s.H(key, b, 999, False) if (s and key) else b


def topbar(title="", back=None, right=(), s=None, serif=False):
    left = ""
    if back:
        left = f'<button type="button" style="min-height: 44px; border: 0; background: transparent; color: var(--ink2); display: inline-flex; align-items: center; gap: 2px; padding: 0 8px 0 4px; font-size: 14px">{ic("back", 20)}{back}</button>'
    ttl = f'<span style="font: {"600 19px/1.2 " + SERIF if serif else "700 18px/1.2 " + SANS}; flex: 1; min-width: 0; padding-left: {0 if back else 12}px">{title}</span>'
    rt = "".join(iconbtn(i, l, s, k) for i, l, k in right)
    return f'<div style="height: 56px; flex: none; display: flex; align-items: center; gap: 4px; padding: 0 6px">{left}{ttl}<div style="display: flex; gap: 2px">{rt}</div></div>'


DOCK = [("개요", "home"), ("원고", "pen"), ("지도", "map"), ("위키", "wiki")]


def dock(active, s=None):
    items = ""
    for label, icon in DOCK:
        on = label == active
        it = (f'<button type="button" style="flex: 1; width: 100%; min-height: 52px; border: 0; border-radius: 16px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; font-size: 12px; font-weight: 600; '
              f'background: {"var(--invSel)" if on else "transparent"}; color: {"var(--onInvSel)" if on else "var(--onInv2)"}">{ic(icon, 20)}{label}</button>')
        items += f'<div style="flex: 1; display: flex">{s.H("dock-" + label, it, 16) if s else it}</div>' if s and s.hl == "dock-" + label else it
    return f'<nav aria-label="프로젝트" style="flex: none; margin: 8px 12px 14px; padding: 6px; border-radius: 22px; background: var(--inv); display: flex; gap: 4px">{items}</nav>'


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
    return f'<span style="width: {size}px; height: {size}px; flex: none; border-radius: 999px; border: 1.5px solid var(--ink); background: var(--surf); display: inline-flex; align-items: center; justify-content: center; font: 600 {int(size*.42)}px/1 {SERIF}">{CH[name]}</span>'


def field(label, value="", placeholder="", focused=False):
    caret = '<span style="display: inline-block; width: 2px; height: 20px; background: var(--ink); vertical-align: middle; margin-left: 1px"></span>' if focused else ""
    txt = f'<span>{value}</span>{caret}' if value else f'{caret}<span style="color: var(--ink2)">{placeholder}</span>'
    bd = "2px solid var(--ink)" if focused else "1px solid var(--line2)"
    return (f'<label style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12px; font-weight: 600; color: var(--ink2)">{label}</span>'
            f'<span style="min-height: 48px; box-sizing: border-box; border: {bd}; border-radius: 12px; padding: 0 14px; display: flex; align-items: center; font-size: 15px; background: var(--surf)">{txt}</span></label>')


def sheet(title, inner, top=None):
    return (f'<div style="position: absolute; inset: 0; background: var(--scrim); display: flex; flex-direction: column; justify-content: flex-end">'
            f'<div style="background: var(--surf); border-radius: 24px 24px 0 0; padding: 10px 20px 24px; display: flex; flex-direction: column; gap: 16px">'
            f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>'
            f'<h2 style="margin: 0; font-size: 18px">{title}</h2>{inner}</div></div>')


def toast(text, action):
    return (f'<div style="position: absolute; left: 16px; right: 16px; bottom: 98px; background: var(--ink); color: var(--surf); border-radius: 14px; padding: 12px 14px; display: flex; align-items: center; gap: 10px; font-size: 14px">'
            f'<span style="flex: 1">{text}</span><span style="font-weight: 700; text-decoration: underline">{action}</span></div>')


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
            + scroll(cont + seg(["진행 중 3", "보관 1"], "진행 중 3") + f'<div>{projs}</div>')
            + f'<div style="flex: none; padding: 10px 16px 18px; border-top: 1px solid var(--line); background: var(--bg)">{s.H("newproj", btn("새 프로젝트", "secondary", "plus"), 999)}</div>'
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


def scr_overview_empty(s=S(), with_char=False, toast_html=""):
    start = card(f"""<span style="font-size: 13px; font-weight: 700">시작하기</span>
{s.H("firstch", btn("첫 장 쓰기", icon="pen"), 999)}
<div style="display: flex; gap: 8px">{cell(s.H("addchar", btn("인물 추가", "secondary", "person"), 999))}{cell(btn("용어·설정", "secondary", "wiki"))}</div>""", 16)
    chars = (f'<div style="display: flex; gap: 10px; align-items: center">{avatar("하늬", 40)}<span style="display: flex; flex-direction: column"><b style="font-size: 15px">하늬</b><span style="font-size: 12px; color: var(--ink2)">견습 항해사</span></span></div>'
             if with_char else '<span style="font-size: 13px; color: var(--ink2)">아직 없어요</span>')
    body = (topbar(back="서재", right=(("more", "프로젝트 메뉴", "more"),), s=s)
            + scroll(overview_head("유리등 항로") + start
                     + section("원고", '<span style="font-size: 13px; color: var(--ink2)">아직 없어요 · 첫 장을 쓰면 여기에 쌓여요</span>')
                     + section("주요 인물", chars))
            + dock("개요", s) + toast_html)
    return screen(body)


def scr_overview(s=S()):
    cont = card(f"""<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">이어 쓰기 · 3장 · 첫 번째 등</span>
<span style="font-size: 14px; line-height: 1.5">하늬 「이건… 제 발자국이 아니에요.」</span>
{s.H("continue", btn("이어 쓰기", icon="pen", h=44), 999)}""", 14)
    chs = "".join(f'<div style="border-bottom: 1px solid var(--line)">{row(t, sub, None, "chevr", 48)}</div>'
                  for t, sub in (("1장 · 여름별", "블록 42"), ("2장 · 잔향", "블록 57 · 분기 1"), ("3장 · 첫 번째 등", "블록 18 · 쓰는 중")))
    chars = "".join(f'<span style="display: flex; flex-direction: column; align-items: center; gap: 4px; font-size: 12px">{avatar(n, 44)}{n}</span>' for n in ("하늬", "무진", "여울"))
    recent = (f'<div style="display: flex; gap: 8px; flex-wrap: wrap">'
              + "".join(f'<span style="border: 1px solid var(--line2); border-radius: 999px; padding: 6px 12px; font-size: 13px">{t}</span>' for t in ("잔향 · 용어", "등불조합 · 설정", "2장 · 잔향"))
              + '</div>')
    body = (topbar(back="서재", right=(("more", "프로젝트 메뉴", "more"),), s=s)
            + scroll(overview_head("유리등 항로", "안개 바다를 건너는 등대선의 견습 항해사 이야기.") + cont
                     + section("원고", f"<div>{chs}</div>", "3장")
                     + section("주요 인물", f'<div style="display: flex; gap: 18px">{chars}</div>', "위키 7")
                     + section("최근 고친 문서", recent), gap=16)
            + dock("개요", s))
    return screen(body)


def scr_char_sheet(s):
    inner = (field("이름", "하늬", focused=True) + field("한 줄 설명 (선택)", placeholder="예: 견습 항해사")
             + f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12px; font-weight: 600; color: var(--ink2)">분류</span>{seg(["인물", "용어", "설정"], "인물", h=40)}</div>'
             + f'<div style="display: flex; gap: 10px">{cell(btn("취소", "ghost"))}{cell(s.H("add", btn("추가"), 999))}</div>')
    return screen(topbar(back="서재", right=(("more", "프로젝트 메뉴", None),)) + scroll(overview_head("유리등 항로")) + dock("개요")
                  + sheet("위키에 추가", inner))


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


def composer(s, text="", who="하늬", mode="대사", placeholder=None):
    ph = placeholder or f"{who}의 대사"
    t = (f'<span style="font-size: 15px">{text}</span><span style="display: inline-block; width: 2px; height: 18px; background: var(--ink); margin-left: 1px"></span>'
         if text else f'<span style="display: inline-block; width: 2px; height: 18px; background: var(--ink)"></span><span style="font-size: 15px; color: var(--ink2)">{ph}</span>')
    send = '<button type="button" aria-label="보내기" style="width: 44px; height: 44px; flex: none; border: 0; border-radius: 999px; background: var(--ink); color: var(--surf); display: inline-flex; align-items: center; justify-content: center">' + ic("send", 20) + '</button>'
    spk = f'<button type="button" aria-label="화자 바꾸기 (지금 {who})" style="width: 44px; height: 44px; flex: none; border: 0; background: transparent; padding: 0; display: inline-flex; align-items: center; justify-content: center">{avatar(who, 38)}</button>'
    return (f'<div style="flex: none; padding: 8px 12px 6px; border-top: 1px solid var(--line); background: var(--surf); display: flex; flex-direction: column; gap: 8px">'
            f'{seg(["대사", "지침", "장면"], mode, h=32)}'
            f'<div style="display: flex; gap: 8px; align-items: center">{s.H("speaker", spk, 999, False)}'
            f'<div style="flex: 1; min-height: 44px; border: 1px solid var(--line2); border-radius: 22px; padding: 0 14px; display: flex; align-items: center; background: var(--bg)">{t}</div>'
            f'{s.H("send", send, 999, False)}</div></div>')


def scr_editor(s=S(), chapter="3장 · 첫 번째 등", blocks=EDITOR_BLOCKS, text="", empty_msg=None, who="하늬"):
    if empty_msg:
        content = f'<div style="flex: 1; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 14px; line-height: 1.6; color: var(--ink2); padding: 0 24px">{empty_msg}</div>'
    else:
        content = "".join(block(*b) for b in blocks)
    body = (topbar(chapter, back="원고", right=(("more", "장 메뉴", None),), s=s, serif=True)
            + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px; display: flex; flex-direction: column; justify-content: flex-end; gap: 12px">{content}</div>'
            + composer(s, text, who) + dock("원고", s))
    return screen(body)


WIKI = [("하늬", "인물", "견습 항해사"), ("무진", "인물", "「여름별」 선장"), ("여울", "인물", "안개 속의 목소리"),
        ("유리등", "용어", "기억을 태우는 등"), ("잔향", "용어", "대답하면 안 되는 목소리"),
        ("안개해", "설정", "지도가 통하지 않는 바다"), ("등불조합", "설정", "등을 지키는 사람들")]


def mono(name, kind, size=40):
    shape = {"인물": "border-radius: 8px; width: 32px; height: 40px", "용어": "border-radius: 999px; width: 40px; height: 40px",
             "설정": "border-radius: 4px; width: 40px; height: 40px"}[kind]
    return f'<span style="{shape}; flex: none; border: 1.5px solid var(--ink); background: var(--surf); display: inline-flex; align-items: center; justify-content: center; font: 600 16px/1 {SERIF}">{name[0]}</span>'


def wcard(name, kind, sub):
    return (f'<button type="button" style="width: 100%; border: 1px solid var(--line); border-radius: 16px; background: var(--surf); padding: 12px; display: flex; gap: 10px; align-items: center; text-align: left; box-sizing: border-box">'
            f'{mono(name, kind)}<span style="display: flex; flex-direction: column; gap: 2px; min-width: 0"><b style="font-size: 15px">{name}</b><span style="font-size: 12px; color: var(--ink2)">{kind} · {sub}</span></span></button>')


def scr_wiki_list(s=S(), query=""):
    items = [w for w in WIKI if not query or query in w[0]]
    cards = "".join(s.H("card-" + n, wcard(n, k, sub), 16) for n, k, sub in items)
    search = field("찾기", query, "이름이나 본문으로 찾기", focused=bool(query))
    chips = "".join(f'<span style="min-height: 34px; display: inline-flex; align-items: center; padding: 0 12px; border-radius: 999px; font-size: 13px; font-weight: 600; {"background: var(--ink); color: var(--surf)" if c == "전체" else "border: 1px solid var(--line2)"}">{c}</span>' for c in ("전체", "인물 3", "용어 2", "설정 2"))
    extra = '<span style="font-size: 13px; color: var(--ink2)">본문에 「유리등」이 나온 곳 · 원고 3곳, 위키 2곳</span>' if query else ""
    body = (topbar("위키", right=(("plus", "위키 문서 추가", None),))
            + scroll(s.H("search", search, 12) + f'<div style="display: flex; gap: 6px; flex-wrap: wrap">{chips}</div>'
                     + f'<div style="display: grid; grid-template-columns: repeat(1, minmax(0, 1fr)); gap: 8px">{cards}</div>' + extra)
            + dock("위키", s))
    return screen(body)


def scr_wiki_detail(s=S()):
    info = "".join(f'<div style="display: flex; gap: 10px; padding: 7px 0; border-top: 1px solid var(--line); font-size: 13px"><span style="width: 56px; color: var(--ink2)">{k}</span><span style="flex: 1">{v}</span></div>'
                   for k, v in (("분류", "항해 도구"), ("연료", "등지기의 기억"), ("관리", "등불조합")))
    rels = "".join(f'<div style="display: flex; justify-content: space-between; padding: 9px 0; border-top: 1px solid var(--line); font-size: 14px"><b>{a}</b><span style="color: var(--ink2)">{b}</span></div>'
                   for a, b in (("하늬", "물려받음"), ("안개해", "길잡이"), ("등불조합", "관리")))
    body = (topbar("유리등", back="위키", right=(("edit", "편집", None),), serif=True)
            + scroll(f'<div style="display: flex; gap: 12px; align-items: center">{mono("유리등", "용어", 48)}<span style="display: flex; flex-direction: column"><b style="font: 700 20px/1.3 {SERIF}">유리등</b><span style="font-size: 13px; color: var(--ink2)">용어 · 기억을 태우는 등</span></span></div>'
                     + card(info, 12)
                     + section("1. 개요", '<p style="margin: 0; font-size: 14px; line-height: 1.65">안개해를 건너는 유일한 길잡이. 불이 밝을수록 등지기는 무언가를 하나씩 잊는다.</p>')
                     + section("관계", f"<div>{rels}</div>"))
            + dock("위키", s))
    return screen(body)


# 지도: 노드 위치(지도 영역 안 좌표). 화면보다 넓어서 일부가 잘려 보인다.
NODES = {"ch2": ("2장 · 잔향", "원고", 128, 22), "haneui": ("하늬", "인물", 140, 170), "mujin": ("무진", "인물", 8, 300),
         "yeoul": ("여울", "인물", 262, 250), "lamp": ("유리등", "용어", 120, 410), "fog": ("안개해", "설정", 300, 470),
         "guild": ("등불조합", "설정", -40, 470), "b1": ("대답할까?", "분기", 330, 40)}
EDGES = [("ch2", "haneui", "등장"), ("haneui", "yeoul", "어머니"), ("haneui", "lamp", "물려받음"), ("lamp", "fog", "길잡이"),
         ("mujin", "guild", "전 조합원"), ("yeoul", "fog", "사라진 곳"), ("ch2", "b1", "")]


def node_center(k):
    t, kind, x, y = NODES[k]
    w = {"원고": 112, "인물": 96, "용어": 92, "설정": 100, "분기": 46}[kind]
    h = {"분기": 46}.get(kind, 44)
    return x + w / 2, y + h / 2, w, h


def node_html(k, selected=False, target=False):
    t, kind, x, y = NODES[k]
    cx, cy, w, h = node_center(k)
    bd = "2.5px solid var(--ink)" if selected else ("2px dashed var(--ink)" if target else "1.5px solid var(--line2)")
    if kind == "분기":
        return (f'<button type="button" aria-label="분기점 {t}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; border: 0; background: transparent; padding: 0">'
                f'<span style="position: absolute; inset: 7px; transform: rotate(45deg); border: {bd}; background: var(--surf)"></span></button>')
    radius = {"원고": "4px", "인물": "10px", "용어": "999px", "설정": "999px"}[kind]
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
            labels += (f'<span style="position: absolute; left: {mx:.0f}px; top: {my:.0f}px; transform: translate(-50%, -50%); background: var(--surf); border: 1px solid {"var(--ink)" if strong else "var(--line2)"}; '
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
              + (f'<div style="position: absolute; left: 12px; right: 12px; top: 10px; background: var(--ink); color: var(--surf); border-radius: 12px; padding: 10px 12px; font-size: 13px; display: flex; justify-content: space-between"><span>하늬와 이을 문서를 누르세요</span><b>취소</b></div>' if linking else "")
              + '</div>')
    bar = ""
    if selected and not linking:
        acts = "".join(cell(s.H("act-" + a, f'<button type="button" style="width: 100%; min-height: 40px; border: 0; border-radius: 999px; padding: 0 6px; background: {"var(--ink)" if a == "선 잇기" else "var(--sc)"}; color: {"var(--surf)" if a == "선 잇기" else "var(--ink)"}; font-size: 13px; font-weight: 600; display: inline-flex; align-items: center; justify-content: center; gap: 4px; white-space: nowrap">{ic(i, 16)}{a}</button>', 999))
                       for a, i in (("열기", "file"), ("선 잇기", "link"), ("각주", "fnote"), ("분기점", "branch")))
        bar = f'<div style="flex: none; margin: 0 12px; padding: 8px; border: 1px solid var(--line); border-radius: 18px; background: var(--surf); display: flex; flex-direction: column; gap: 6px"><b style="font-size: 13px; padding-left: 4px">하늬 · 인물</b><div style="display: flex; gap: 4px">{acts}</div></div>'
    body = topbar("지도", right=(("search", "지도에서 찾기", None),)) + canvas + bar + dock("지도", s) + sheet_html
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


def scr_theme(s=S()):
    tcard = lambda n, sub, on: (f'<button type="button" aria-pressed="{"true" if on else "false"}" style="border: {"2px solid var(--ink)" if on else "1px solid var(--line)"}; border-radius: 16px; background: var(--surf); padding: 10px; display: flex; flex-direction: column; gap: 8px; text-align: left">'
                                f'<span style="height: 64px; border-radius: 10px; background: var(--sc); display: flex; align-items: flex-end; padding: 6px; box-sizing: border-box"><span style="height: 12px; flex: 1; border-radius: 4px; background: var(--inv)"></span></span>'
                                f'<b style="font-size: 14px">{n}</b><span style="font-size: 12px; color: var(--ink2)">{sub}</span></button>')
    cards = tcard("라일락 레이븐", "기본", True) + tcard("시빌라이트 네이비", "", False) + tcard("먹 흑백", "", False)
    body = (topbar("테마", back="설정")
            + scroll(section("밝기", seg(["라이트", "다크", "시스템"], "시스템", s, "mode-", h=40))
                     + section("테마", f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">{cards}</div>')
                     + btn("파일에서 테마 불러오기", "secondary", "down")
                     + '<span style="font-size: 12px; color: var(--ink2)">고르는 즉시 바뀌어요. 저장 버튼은 없어요.</span>'))
    return screen(body)


def scr_overview_wide():
    tree_item = lambda t, ind=0, b=False: f'<span style="padding: 6px 10px 6px {10 + ind * 14}px; font-size: 13px; {"font-weight: 700; color: var(--onInv)" if b else "color: var(--onInv2)"}">{t}</span>'
    dest = "".join(f'<span style="min-height: 44px; display: flex; align-items: center; gap: 10px; padding: 0 12px; border-radius: 14px; font-size: 14px; font-weight: 600; '
                   f'{"background: var(--invSel); color: var(--onInvSel)" if l == "개요" else "color: var(--onInv)"}">{ic(i, 20)}{l}</span>' for l, i in DOCK)
    panel = (f'<nav aria-label="프로젝트" style="width: 248px; flex: none; background: var(--inv); color: var(--onInv); padding: 14px 10px; display: flex; flex-direction: column; gap: 4px; box-sizing: border-box">'
             f'<span style="display: flex; align-items: center; gap: 4px; font-size: 13px; color: var(--onInv2); padding: 0 6px; min-height: 36px">{ic("back", 16)}서재</span>'
             f'<b style="font: 700 18px/1.3 {SERIF}; padding: 2px 10px 10px">유리등 항로</b>{dest}'
             f'<span style="height: 1px; background: var(--onInv2); opacity: .4; margin: 10px 6px"></span>'
             f'<span style="font-size: 11px; font-weight: 700; color: var(--onInv2); padding: 0 10px 4px">문서</span>'
             + tree_item("원고", 0, True) + tree_item("1장 · 여름별", 1) + tree_item("2장 · 잔향", 1) + tree_item("3장 · 첫 번째 등", 1)
             + tree_item("위키", 0, True) + tree_item("인물 3 · 용어 2 · 설정 2", 1)
             + f'<span style="margin-top: auto; font-size: 12px; color: var(--onInv2); padding: 6px 10px">보관한 문서 2</span></nav>')
    chs = "".join(f'<div style="border-bottom: 1px solid var(--line)">{row(t, sub, None, "chevr", 48)}</div>' for t, sub in (("1장 · 여름별", "블록 42"), ("2장 · 잔향", "블록 57 · 분기 1"), ("3장 · 첫 번째 등", "블록 18 · 쓰는 중")))
    chars = "".join(f'<span style="display: flex; flex-direction: column; align-items: center; gap: 4px; font-size: 12px">{avatar(n, 44)}{n}</span>' for n in ("하늬", "무진", "여울"))
    main = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{topbar(right=(("more", "프로젝트 메뉴", None),))}'
            f'<div style="flex: 1; padding: 0 28px 24px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; align-content: start">'
            f'<div style="grid-column: 1 / -1">{overview_head("유리등 항로", "안개 바다를 건너는 등대선의 견습 항해사 이야기. 북항에서 소금등대까지, 대답하면 안 되는 목소리를 지나간다.")}</div>'
            + card(f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">이어 쓰기 · 3장 · 첫 번째 등</span><span style="font-size: 14px; line-height: 1.5">하늬 「이건… 제 발자국이 아니에요.」</span>{btn("이어 쓰기", icon="pen", h=44)}', 16)
            + f'<div style="grid-row: span 2">{section("원고", f"<div>{chs}</div>", "3장")}</div>'
            + section("주요 인물", f'<div style="display: flex; gap: 18px">{chars}</div>', "위키 7")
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
            f'<span style="display: inline-flex; gap: 6px; align-items: center"><span style="width: 22px; height: 14px; background: var(--inv); border-radius: 3px"></span>반대 색 띠(장면·내비게이션)</span>'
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


def screens_board():
    caps = [("서재", "앱 첫 화면 · 독 없음", "하는 일: 이어 쓰거나 프로젝트를 고른다", "주 버튼: 이어 쓰기", scr_library()),
            ("개요 · 새 프로젝트", "프로젝트 홈(비어 있을 때)", "하는 일: 무엇부터 할지 고른다", "주 버튼: 첫 장 쓰기", scr_overview_empty()),
            ("개요", "프로젝트 홈", "하는 일: 이 프로젝트가 무엇이고 어디로 갈지 본다", "주 버튼: 이어 쓰기", scr_overview())]
    cols = "".join(f"""<div style="display: flex; flex-direction: column; gap: 12px; width: 380px; flex: none">
<div style="display: flex; flex-direction: column; gap: 3px; min-height: 92px"><b style="font: 700 20px/1.3 {SERIF}">{a}</b><span style="font-size: 13px; color: var(--ink2)">{b}</span><span style="font-size: 13px">{c}</span><span style="font-size: 13px; font-weight: 700">{d}</span></div>{html}</div>""" for a, b, c, d, html in caps)
    wide = f"""<div style="display: flex; flex-direction: column; gap: 12px; width: 880px; flex: none">
<div style="display: flex; flex-direction: column; gap: 3px; min-height: 92px"><b style="font: 700 20px/1.3 {SERIF}">개요 · 펼친 화면</b><span style="font-size: 13px; color: var(--ink2)">사이드 패널(반대 색 띠) = 독의 4칸 + 문서 목록</span><span style="font-size: 13px">문서 목록은 「파일 탐색기」를 대신한다 — 파일 내부가 아니라 장·위키 문서를 보여 준다</span><span style="font-size: 13px; font-weight: 700">지도 탭 = 같은 문서를 노드로 본 것</span></div>{scr_overview_wide()}</div>"""
    W = 48 * 2 + 380 * 3 + 880 + 56 * 3
    H = 40 + 120 + 104 + 820 + 48
    body = f"""<div style="padding: 40px 48px; display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px">
<div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">새로 생긴 화면 · 서재와 개요</h1>
<p style="margin: 6px 0 0; font-size: 14px; line-height: 1.55; color: var(--ink2); max-width: 900px">앱 밖은 서재 한 화면(홈·라이브러리·아카이브를 합침, 보관은 탭). 프로젝트에 들어가면 개요가 첫 화면이고, 독은 프로젝트 안에서만 4칸(개요·원고·지도·위키)으로 한 가지뿐이다.</p></div>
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
        (box("개요", "이 프로젝트가 무엇이고 어디로 갈지", "이어 쓰기", ["제목 · 한 줄 소개 · 줄거리", "이어 쓰기", "장 목록 · 주요 인물", "최근 고친 문서 · 보관한 문서", "⋯ 메뉴: 프로젝트 정보·보관·설정"], 240), []),
        (box("원고", "장을 고르고 쓴다", "새 장", ["장 목록(분기 표시)", "장을 누르면 에디터"], 240),
         [sub("에디터", "대사·지침·장면 / 캐릭터 아이콘으로 화자 / 밀거나 길게 눌러 고치기 · 주 버튼: 보내기", 240)]),
        (box("지도", "문서 사이 관계를 보고 잇는다", "선 잇기", ["화면보다 큰 지도, 끌어 이동 · 오므려 전체", "노드 = 장·인물·용어·설정·분기점·각주", "노드를 누르면 선택 막대"], 240),
         [sub("선택 막대", "열기 · 선 잇기 · 각주 · 분기점", 240), sub("관계 이름 시트", "선 위에 보일 이름", 240)]),
        (box("위키", "설정을 찾고 고친다", "찾기", ["찾기(이름·본문) · 분류 칩", "카드 목록"], 240),
         [sub("세부", "인포박스 · 번호 섹션 · 각주 · 관계(행) · 주 버튼: 편집", 240)]),
    ]
    dcols = "".join(f'<div style="display: flex; flex-direction: column; align-items: center">{b}{down if subs else ""}' + down.join(subs) + '</div>' for b, subs in dests)
    rules = ["<b>독은 한 종류</b>: 프로젝트 안에서만, 4칸(개요·원고·지도·위키). 서재·설정에는 독이 없다.",
             "<b>탭마다 위치를 기억</b>: 원고에서 위키로 갔다가 원고를 누르면 쓰던 장·쓰던 글자 그대로.",
             "<b>뒤로</b>: 프로젝트 첫 화면(개요)에서 뒤로 = 서재. 하위 화면(에디터·세부)에서 뒤로 = 그 탭의 목록.",
             "<b>펼친 화면</b>: 독 4칸이 사이드 패널(반대 색 띠)이 되고, 아래에 문서 목록(장·위키)이 붙는다.",
             "<b>파일 형식은 숨긴다</b>: .cvlt 내부는 보이지 않는다. 보이는 것은 서재의 「파일 열기」, 작은 저장 상태, 새 형식 파일의 읽기 전용 안내.",
             "<b>보관</b>: 프로젝트는 서재 「보관」 탭, 장·위키 문서는 개요의 「보관한 문서」. 지우지 않고 숨긴다."]
    W, H = 1720, 860
    body = f"""<div style="padding: 40px 48px; display: flex; flex-direction: column; gap: 26px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px">
<div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">화면 구조</h1>
<p style="margin: 6px 0 0; font-size: 14px; line-height: 1.55; color: var(--ink2)">상자마다 하는 일 하나와 주 버튼 하나. 아래 과업 1~5가 이 구조 위에서 몇 번 눌러 끝나는지 보여 준다.</p></div>
{legend()}</div>
<div style="display: flex; align-items: flex-start; gap: 0">
  <div style="display: flex; flex-direction: column; align-items: center; gap: 0">
    {box("서재", "이어 쓰거나 프로젝트를 고른다 (앱 첫 화면)", "이어 쓰기", ["이어 쓰기 카드", "프로젝트 목록 · 「진행 중 | 보관」 탭", "새 프로젝트 · 파일 열기 · 설정"], 260)}
    {down}
    {sub("설정", "테마 · 글꼴 · 앱 정보 (서재 ⚙, 개요 ⋯ 에서)", 260)}
    {down}
    {sub("테마", "밝기(라이트·다크·시스템) · 테마 카드 · 파일에서 불러오기", 260)}
  </div>
  {arrow("프로젝트를<br>누르면")}
  <div style="display: flex; flex-direction: column; gap: 14px; padding: 18px; border: 1.5px dashed var(--line2); border-radius: 24px">
    <span style="font-size: 13px; font-weight: 700; color: var(--ink2)">프로젝트 안 · 독 4칸 (펼치면 사이드 패널)</span>
    <div style="display: flex; gap: 16px; align-items: flex-start">{dcols}</div>
    <div style="align-self: stretch; height: 56px; border-radius: 20px; background: var(--inv); color: var(--onInv); display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); align-items: center; text-align: center; font-size: 13px; font-weight: 700">
      <span>개요</span><span>원고</span><span>지도</span><span>위키</span></div>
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
                          [("서재에서 「새 프로젝트」", scr_library(S("newproj", 1))),
                           ("제목만 쓰고 「만들기」 — 소개는 나중에", scr_new_sheet(S("create", 2))),
                           ("새 프로젝트의 개요. 「인물 추가」", scr_overview_empty(S("addchar", 3))),
                           ("이름 「하늬」, 분류는 인물(기본) → 「추가」", scr_char_sheet(S("add", 4))),
                           ("개요로 돌아옴(하늬가 보임). 「첫 장 쓰기」", scr_overview_empty(S("firstch", 5), True, toast("하늬를 위키에 추가했어요", "세부 쓰기"))),
                           ("1장 에디터. 화자는 하늬로 정해져 있다. 쓰고 「보내기」",
                            scr_editor(S("send", 6), "1장", text="선장님, 방금… 누가 제 이름을", empty_msg="첫 블록을 써 보세요.<br>인물이 하늬 한 명이라 화자는 하늬로 정해져 있어요.<br>장면으로 시작하려면 위의 「장면」을 누르세요."))],
                          ["인물 추가는 이름 한 칸이면 끝난다. 인포박스·섹션은 위키에서 나중에 채운다(토스트의 「세부 쓰기」).",
                           "첫 장은 제목 없이 「1장」으로 바로 열린다. 장 제목은 원고 목록에서 언제든 바꾼다.",
                           "인물이 한 명뿐이면 화자를 고를 필요가 없다. 둘 이상이면 마지막 화자가 기본."]))
    out.append(task_board("flow/Task2.dc.html", 2, "다음 날 이어 쓰기",
                          "앱을 열자마자 어제 멈춘 자리에서 바로 쓰기.",
                          ("누르기 1번", "앱 열기 → 바로 입력"),
                          [("앱을 열면 서재. 맨 위 「이어 쓰기」", scr_library(S("continue", 1))),
                           (None, scr_editor(S(), "3장 · 첫 번째 등", text="", who="하늬"))],
                          ["에디터는 마지막 블록이 보이게 열리고, 입력란은 마지막 화자(하늬)·대사 모드로 준비돼 있다.",
                           "프로젝트 안에서는 개요의 「이어 쓰기」가 같은 일을 한다.",
                           "펼친 화면에서도 같다(사이드 패널은 원고 탭으로 열림)."]))
    out.append(task_board("flow/Task3.dc.html", 3, "쓰다가 설정 찾아보기",
                          "3장을 쓰다가 「유리등」 설정이 기억나지 않을 때, 확인하고 쓰던 자리로 돌아오기.",
                          ("누르기 4번", "입력 1번 · 쓰던 글 그대로"),
                          [("쓰던 중. 독 「위키」", scr_editor(S("dock-위키", 1), text="유리등이 한 번 깜박이고")),
                           ("찾기에 「유리등」", scr_wiki_list(S("search", 2), "")),
                           ("결과 카드 「유리등」", scr_wiki_list(S("card-유리등", 3), "유리등")),
                           ("읽고 나서 독 「원고」", scr_wiki_detail(S("dock-원고", 4))),
                           (None, scr_editor(S(), text="유리등이 한 번 깜박이고"))],
                          ["원고 탭은 쓰던 장·쓰던 글자를 기억한다. 저장 버튼 없이 입력 중인 글도 남는다.",
                           "찾기는 이름과 본문을 함께 찾고, 원고에 나온 곳 수도 알려 준다.",
                           "펼친 화면에서는 사이드 패널 문서 목록에서 바로 열 수 있어 2번이 줄어든다."]))
    out.append(task_board("flow/Task4.dc.html", 4, "관계 잇기",
                          "하늬와 무진 사이에 「스승」 관계를 만들기. 지도 위에서 두 노드를 차례로 누른다.",
                          ("누르기 5번", "입력 1번"),
                          [("개요에서 독 「지도」", scr_overview(S("dock-지도", 1))),
                           ("하늬 노드를 누른다", scr_map(S("node-haneui", 2))),
                           ("선택 막대의 「선 잇기」", scr_map(S("act-선 잇기", 3), selected="haneui")),
                           ("이을 상대 무진을 누른다", scr_map(S("node-mujin", 4), selected="haneui", linking=True)),
                           ("관계 이름 「스승」 → 「저장」", scr_label_sheet(S("save", 5))),
                           (None, scr_map(S(), new_edge=("haneui", "mujin", "스승")))],
                          ["지도는 화면보다 크고 일부만 보인다. 끌어서 옮기고, 오므리면 전체가 보인다.",
                           "관계 이름은 비워 둘 수 있다(「이름 없이 잇기」).",
                           "같은 관계는 위키 세부의 「관계」에도 행으로 나타난다(지도와 위키가 같은 데이터)."]))
    out.append(task_board("flow/Task5.dc.html", 5, "테마 바꾸기",
                          "서재에서 설정으로 가서 밝기나 테마를 바꾸기.",
                          ("누르기 3번", "바로 적용"),
                          [("서재 오른쪽 위 설정", scr_library(S("settings", 1))),
                           ("「테마」", scr_settings(S("row-테마", 2))),
                           ("밝기 「다크」 또는 테마 카드", scr_theme(S("mode-다크", 3)))],
                          ["프로젝트 안에서는 개요 ⋯ 메뉴 → 설정.",
                           "고르는 즉시 바뀌고, 저장 버튼은 없다. 테마 팩은 「파일에서 테마 불러오기」."]))
    return out


TITLES = {
    "flow/Structure.dc.html": "화면 구조 · 서재 / 프로젝트 안 독 4칸 · 이동 규칙",
    "flow/Screens.dc.html": "새로 생긴 화면 · 서재 · 개요(빈/채움) · 개요 펼침",
    "flow/Task1.dc.html": "과업 1 · 새 세계관 → 인물 추가 → 첫 장면 (6번)",
    "flow/Task2.dc.html": "과업 2 · 다음 날 이어 쓰기 (1번)",
    "flow/Task3.dc.html": "과업 3 · 쓰다가 설정 찾아보기 (4번)",
    "flow/Task4.dc.html": "과업 4 · 관계 잇기 (5번)",
    "flow/Task5.dc.html": "과업 5 · 테마 바꾸기 (3번)",
}

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "project"
    boards = [ia_board(), screens_board()] + tasks()
    sizes = {}
    for name, html, wh in boards:
        write(root, name, html)
        sizes[name] = wh
    print(json.dumps(sizes, ensure_ascii=False))
