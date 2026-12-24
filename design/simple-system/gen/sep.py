"""구분안 두 가지. 화면 코드는 그대로 두고 부품의 이름표(lib.tag)에 모양만 입힌다. 고르면 그 모양이 부품의 기본값이 된다."""
from lib import *; import lib, screens as s, flow as w_, spec as d
# 인물의 글자색: 얼굴 바탕 p1–p4와 같은 색조에서 글로 읽히는 짙기
NAME = {1: ("#4B3AA6", "#C4B8F4"), 2: ("#2F4F9E", "#A9C1F5"), 3: ("#7A5518", "#E3C48F"), 4: ("#1E6650", "#93D6BD")}
CARD = ("#FCFCFC", "#222222"); GROUND = ("#F0F0F0", "#111111"); INK = ("#202020", "#3A3A3A"); CHIP = ("#E8E8E8", "#313131")
def check():
    for m in (0, 1):
        for i, c in NAME.items():
            for b in (V["bg"][m], CARD[m], GROUND[m]): assert ratio(c[m], b) >= 4.5, (i, m, b)
            assert ratio(V["on"][m], V[f"p{i}"][m]) >= 4.5 and ratio(V["link"][m], V[f"p{i}"][m]) >= 4.5, ("말풍선", i, m)
        for f in ("on", "sub", "link", "danger"):
            for b in (CARD[m], GROUND[m], CHIP[m]): assert ratio(V[f][m], b) >= 4.5, (f, m, b, ratio(V[f][m], b))
        for f in ("#FCFCFC", "#B4B4B4"): assert ratio(f, INK[m]) >= 4.5, (f, m)
check()
NM = "".join(f"&.cv-light{{--n{i}:{c[0]}}}&.cv-dark{{--n{i}:{c[1]}}}.w{i} .nm{{color:var(--n{i})!important}}" for i, c in NAME.items()) + """
.it,.pr,.nt{position:relative}
.it+.it:not(.on+.it)::before,.pr+.pr::before{content:"";position:absolute;left:12px;right:12px;top:0;height:1px;background:var(--line)}.pr+.pr::before{left:0;right:0}
"""
LINE = ".sl{" + NM + """
.bar{box-shadow:0 1px 0 var(--line)}.cmp{box-shadow:0 -1px 0 var(--line)}
.h2{border-top:1px solid var(--edge);padding-top:8px}
.scn{border-top:1px solid var(--on);padding-top:12px!important}
.nt::before{content:"";position:absolute;left:17px;top:0;bottom:0;width:2px;border-radius:1px;background:var(--edge)}
.pane+.pane{box-shadow:-1px 0 0 var(--line)}
}
"""
CARDS = ".mn0 div:has(>.h2):not(.bd,.pane,.pane *),.mn0 div:has(>.it):not(.bd,.pane,.pane *,div:has(>.h2) *),.mn0 div:has(>.pr):not(.bd,.pane,.pane *)"
FACE = ".sf{" + NM + f"""
&.cv-light{{background:{GROUND[0]}!important;--card:{CARD[0]};--ink:{INK[0]}}}&.cv-dark{{background:{GROUND[1]}!important;--card:{CARD[1]};--ink:{INK[1]}}}
&.cv-light .mn0{{--fill:{CHIP[0]}}}&.cv-dark .mn0{{--fill:{CHIP[1]}}}
nav{{background:transparent!important}}
{CARDS}{{background:var(--card);border-radius:24px;padding:8px 16px!important;margin-left:-16px!important;margin-right:-16px!important}}
.mn0 div:has(>.h2):has(>p:last-child):not(.bd,.pane,.pane *){{padding-bottom:12px!important}}
.cols{{gap:48px!important}}.cols>div:has(>div>.h2){{gap:12px!important}}.cols>div:has(>div>.pr){{padding-left:0!important}}
.bd:has(.say){{background:var(--card);border-radius:28px;margin:0 8px;padding:20px 16px!important}}
.bd[style*="12px 48px"]:has(.say){{margin:0 24px;padding:24px!important}}
.pane{{background:var(--card);border-radius:28px;margin:0 8px 16px;padding:24px!important}}.pane+.pane{{margin-left:0}}
.res,.scn{{background:var(--ink)!important;--on:#FCFCFC;--inv:#202020;--sub:#B4B4B4;color:#FCFCFC}}
.res,.bd>a{{margin:0 -16px!important}}.bd>button{{margin-left:-16px!important}}
.scn{{border-radius:16px;padding:12px 16px!important}}
.nt{{border:1px dashed var(--edge);border-radius:16px;margin-left:48px!important;padding:8px 16px!important;align-self:flex-start}}
.say .tx{{align-self:flex-start;border-radius:4px 20px 20px 20px;padding:8px 16px!important;margin-top:4px!important}}
""" + "".join(f".w{i} .tx{{background:var(--p{i})}}" for i in NAME) + """
.it>svg:first-child{padding:6px;border-radius:12px;background:var(--fill);color:var(--on)!important}
.it>svg.ic-user:first-child{background:var(--p1)}.it>svg.ic-shield:first-child{background:var(--p2)}.it>svg.ic-word:first-child{background:var(--p3)}.it>svg.ic-pin:first-child{background:var(--p4)}
}
"""
def on(f, *a):
    """이름표를 켜고 그린다. 내용이 길어진 화면은 아래로 이어진다고 밝힌다."""
    def g():
        lib.SEP[:] = [1]
        try: return re.sub(r'class="bd"(?! data-scroll)', 'class="bd" data-scroll="down"', f(*a))
        finally: lib.SEP[:] = []
    return g
def c_write(): return s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기"), "cover/Overview") + s.body(col(s.LINES[0]() + s.lines(2), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + s.composer(24))
def spec():
    b = d.b
    def ex(css, x, w=330): return f'<div class="{css}" style="width: {w}px">{x}</div>'
    return d.doc("구분안 두 가지", "같은 화면, 같은 내용 · 구분하는 방법만 다름",
      d.sec("지금 약한 곳", d.table(("자리", "까닭"), [(b("원고의 대사 · 지침 · 장면"), "굵기와 회색의 차이뿐 · 세 블록이 한 덩어리로 읽힘"), (b("목록의 줄과 줄"), "줄 사이에 아무 표시가 없음"), (b("소개 · 관계 · 백링크"), "제목 굵기와 빈칸만으로 나뉨"), (b("위 막대 · 입력 막대"), "스크롤되는 본문과 경계가 없음"), (b("목록과 내용이 나란한 화면"), "두 칸이 같은 바탕 위에 이어짐")], "300px minmax(0, 1fr)")),
      d.sec("두 안", d.table(("자리", "1안 · 선", "2안 · 면"), [
        (b("바탕"), "그대로 흰 바탕", "바탕은 옅은 회색, 내용은 흰 카드"),
        (b("대사"), "이름만 인물 색", "이름과 말풍선이 인물 색"),
        (b("지침"), "왼쪽에 세로선", "점선 테두리"),
        (b("장면"), "위에 짙은 선", "먹색 띠"),
        (b("목록"), "줄 사이 옅은 선", "묶음마다 카드 한 장 · 아이콘에 종류별 색"),
        (b("묶음의 제목"), "위에 중간 선", "카드의 첫 줄"),
        (b("막대"), "본문 쪽에 옅은 선", "막대는 바탕 위, 본문은 종이 위"),
        (b("나란한 두 칸"), "사이에 세로선", "따로 떨어진 종이 두 장"),
        (b("느낌"), "문서에 가까움 · 가장 조용함", "블록이 뚜렷함 · 색이 조금씩 보임")], "220px minmax(0, 1fr) minmax(0, 1fr)")),
      d.sec("그대로 두는 것", d.table(("", ""), [(b("글자 크기 · 굵기 · 누르는 자리 48"), "두 안 모두 같음"), (b("글자 대비"), "인물 색 글자, 말풍선 위 글자, 먹색 띠 위 글자 모두 4.5:1 이상")], "300px minmax(0, 1fr)")))
def boards(SP, C, O):
    def tri(k, t, f, z, dark=False):
        q = dict(css="", dark=dark)
        return [(f"sep/{k}0", f"{t} · 지금", f, dict(q), z), (f"sep/{k}1", f"{t} · 1안 선", on(f), dict(q, css=LINE, root="sl"), z), (f"sep/{k}2", f"{t} · 2안 면", on(f), dict(q, css=FACE, root="sf"), z)]
    return [("", [SP("sep/Compare", "구분안 비교", spec)]),
      ("원고", tri("Write", "원고", c_write, C)), ("인물 페이지", tri("Wiki", "인물 페이지", s.c_wiki, C)), ("홈", tri("Home", "홈", s.c_over, C)), ("읽지 못한 부분", tri("Unread", "읽지 못한 부분", w_.c_unreadlist, C)),
      ("펼친 화면", tri("OWrite", "원고", s.o_write, O)), ("", tri("OHome", "홈", s.o_overview, O)), ("", tri("OWiki", "인물 페이지", s.o_wiki, O)), ("", tri("OTime", "타임라인", s.o_time, O)),
      ("어둡게", tri("DWrite", "원고", c_write, C, True)), ("", tri("DWiki", "인물 페이지", s.c_wiki, C, True))]
