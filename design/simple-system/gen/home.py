"""메인 홈. 브라우저의 첫 화면처럼 가운데에 검색, 그 아래 새로 만들기 · 이어 쓰기 · 최근 것. 맨 아래는 비워 빛의 자리로 둔다.
펼친 화면은 바닥(옅은 회색) 위에 사이드바의 글이 바로 놓이고, 본문만 흰 종이 한 장으로 떠 있다. 빛은 이 종이의 둘레만 탄다."""
from lib import *; import lib, screens as s, sep, glow as gw, ic
from ic.base import seat
PROJ = [("유리등 항로", "오늘", "p1", "원고 3장 · 페이지 14"), ("겨울 우편국", "12월 20일", "p2", "원고 1장 · 페이지 4"), ("이름 없는 도시", "11월 30일", "p3", "페이지 2"), ("종이배 합창단", "11월 12일", "p4", "원고 2장 · 페이지 9"), ("북쪽 창고", "10월 28일", "p2", "원고 1장 · 페이지 3"), ("모래 위의 등대", "10월 3일", "p3", "페이지 6"), ("늦은 편지", "9월 17일", "p1", "원고 4장 · 페이지 11")]
PAGES = [("face", "하늬", "인물 · 유리등 항로", "오늘"), ("pen", "1장 · 첫 번째 등", "원고 · 유리등 항로", "오늘"), ("pin", "안개해", "장소 · 유리등 항로", "어제"), ("note", "등대선은 왜 이름이 계절일까", "메모", "12월 21일"), ("pen", "1장 · 마지막 배달", "원고 · 겨울 우편국", "12월 20일"), ("time", "대소등", "사건 · 유리등 항로", "12월 18일")]
MAKE = [("book", "새 프로젝트"), ("page", "새 페이지"), ("note", "새 메모"), ("file", "가져오기")]
def cover(n, c, z=36): return f'<span aria-hidden="true" class="cv" style="width: {z}px; height: {z}px; border-radius: 12px; background: var(--{c}); color: var(--on); display: flex; align-items: center; justify-content: center; font-size: {round(z*.42)}px; font-weight: 700; flex: none">{n[0]}</span>'
def lockup(mark=None):
    """앱 이름. 앞에 고른 아이콘이 앉는다(처음에는 기본 아이콘)."""
    mark = seat(ic.load(ic.BASE)) if mark is None else mark; return f'<div class="lk" style="flex: none; height: 104px; box-sizing: border-box; padding-bottom: 8px; display: flex; align-items: center; justify-content: center; gap: 12px">{mark}<span style="font-size: 30px; line-height: 40px; font-weight: 700; letter-spacing: -0.03em">Civilight</span></div>'
def pill(id="fq", ph="모든 프로젝트에서 검색"):
    """누르면 위로 올라가 검색 화면의 입력란이 된다. 앞의 돋보기는 그 자리에서 뒤로 화살표가 된다."""
    two = lambda a, b: f'<span class="i0" style="grid-area: 1 / 1; display: flex">{I(a, 22)}</span><span class="i1" style="grid-area: 1 / 1; display: flex; opacity: 0">{I(b, 22)}</span>'
    ib = "position: absolute; top: 4px; width: 48px; height: 48px; border-radius: 24px; display: grid; place-content: center; place-items: center; "
    return (f'<div class="fs" style="flex: none; height: 56px; position: relative"><div class="pl" role="search" style="position: absolute; inset: 0; border-radius: 28px; background: var(--bg); box-shadow: inset 0 0 0 1px var(--edge)">'
            f'<label for="{id}" style="position: absolute; width: 1px; height: 1px; overflow: hidden">{ph}</label><input id="{id}" class="pq" autocomplete="off" placeholder="{ph}" style="width: 100%; height: 56px; box-sizing: border-box; border: 0; border-radius: 28px; background: transparent; color: var(--on); font: inherit; font-size: 17px; padding: 0 56px">'
            + btn(two("search", "back"), ib + "left: 4px", "검색", extra=' class="pi"') + btn(I("x", 20, "sub"), ib + "right: 4px; visibility: hidden", "지우기", extra=' class="px"') + "</div></div>")
def make(): return '<div class="mk" role="group" aria-label="새로 만들기" style="flex: none; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr))">' + "".join(btn(f'<span style="width: 56px; height: 56px; border-radius: 28px; background: var(--fill); display: flex; align-items: center; justify-content: center">{I(i, 24)}</span><span style="font-size: 14px; line-height: 20px">{t}</span>', "display: flex; flex-direction: column; align-items: center; gap: 12px; justify-self: center; min-width: 88px", extra=' class="mb"') for i, t in MAKE) + "</div>"
def resume(open_=False):
    t = col('<span style="font-size: 17px; line-height: 24px; font-weight: 600">1장 · 첫 번째 등</span>' + sub("유리등 항로 · 하늬의 대사까지", "line-height: 20px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap"), 0, "flex: 1 1 0; min-width: 0")
    return tag(row(t + primary("이어 쓰기", href="Main" if open_ else "cover/Write"), 16, "flex: none; background: var(--fill); border-radius: 24px; padding: 16px 20px; "), "res")
def tiles(n, k, href):
    t = lambda p: col(tag(btn(cover(p[0], p[2]) + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 600; white-space: nowrap">{p[0]}</span>' + sub(p[1]), 0, "flex: 1 1 0; min-width: 0; overflow: hidden"), "display: flex; align-items: center; gap: 12px; height: 72px; box-sizing: border-box; padding: 0 16px; border-radius: 20px; box-shadow: inset 0 0 0 1px var(--line)", href=href), "it tl"))
    return f'<div style="flex: none; display: grid; grid-template-columns: repeat({k}, minmax(0, 1fr)); gap: 12px">' + "".join(t(p) for p in PROJ[:n]) + "</div>"
def lead(i, t, z=20): return face(t, 32) if i == "face" else f'<span style="width: 32px; display: flex; justify-content: center; flex: none">{I(i, z, "sub")}</span>'
HM = ".hm .bar{box-shadow:none}.hm .h2{border-top:0;padding-top:0}\n"   # 메인 홈은 칸마다 모양이 달라(테두리 · 원 · 면) 구분선이 필요 없다
def pages(rs=PAGES): return "".join(item(lead(i, a), a, b, c, h=64, last=k == len(rs) - 1) for k, (i, a, b, c) in enumerate(rs))
def content(open_=False, mark=None):
    more = quiet("모두 보기", edge=None, href="open/Projects" if open_ else "cover/Projects")
    return (lockup(mark) + pill() + f'<div style="height: 24px; flex: none"></div>' + make() + f'<div style="height: 24px; flex: none"></div>' + resume(open_) + '<div style="height: 16px; flex: none"></div>'
            + col(h2("최근 프로젝트", more, m=20) + tiles(3 if open_ else 4, 3 if open_ else 2, "open/Overview" if open_ else "cover/Overview"), 4, "flex: none") + '<div style="height: 72px; flex: none"></div>')
# ── 펼친 화면의 바닥과 종이 ──────────────────────────────
CARD = "margin: 8px; border-radius: 20px; background: var(--bg); box-shadow: 0 0 0 1px var(--line); overflow: hidden"
def shelf(x):
    """사이드바의 면을 걷고 본문을 종이로. 다른 펼친 화면에도 그대로 씌울 수 있다."""
    x = x.replace("box-sizing: border-box; background: var(--fill); border-radius: 28px; padding: 8px;", "box-sizing: border-box; padding: 8px;", 1)
    return re.sub(r'(<main[^>]*?)padding-top: 8px', lambda m: m[1] + CARD, x, count=1)
def ground(x): return f'<div style="width: 100%; height: 100%; display: flex; background: var(--fill)">{shelf(x)}</div>'
def nav(on="home"):
    r = lambda i, t, h, k: s.srow(i, t, h, on == k)
    return '<nav aria-label="사이드바" style="width: 240px; margin: 8px 0 8px 8px; flex: none; box-sizing: border-box; background: var(--fill); border-radius: 28px; padding: 8px; display: flex; flex-direction: column">' + r("home", "홈", "open/Home", "home") + r("search", "검색", "open/Search", "find") + r("book", "모든 프로젝트", "open/Projects", "all") + r("lock", "숨긴 프로젝트", "cover/Hidden", "hid") + r("web", "웹 연결", "open/LinkAsk", "web") + '<div style="flex: 1 1 0"></div>' + r("note", "메모", "open/Notes", "note") + r("gear", "설정", "open/Settings", "set") + "</nav>"
def bd(x, pad, cls="scroll fade"): return f'<div class="bd {cls}" data-scroll="down" style="flex: 1 1 0; min-height: 0; overflow: hidden; padding: 0 {pad}px; display: flex; flex-direction: column">{x}</div>'
WEB = lambda: icon("web", "웹 연결", href="cover/LinkFind")   # 설정에 들어가지 않고 첫 화면에서 바로 잇는다
def c_main(mark=None, link=None): return s.main(s.cbar("", (link or WEB()) + icon("more", "더 보기"), menu=True) + bd(content(False, mark), 24))
def o_main(mark=None): return nav() + s.omain(s.bar("", icon("more", "더 보기")) + bd(content(True, mark), 48))
# ── 검색 ─────────────────────────────────────────────────
FOUND = [("프로젝트", [("cv:p1", "유리등 항로", "원고 3장 · 페이지 14")]), ("페이지", [("shield", "등불조합", "세력 · 유리등 항로"), ("face", "하늬", "소속: 등불조합 · 유리등 항로"), ("word", "유리등", "용어 · 유리등 항로"), ("pin", "안개해", "장소 · 유리등 항로"), ("user", "우편국장", "인물 · 겨울 우편국")]), ("원고", [("pen", "「등불을 낮춰. 안개가 듣는다.」", "유리등 항로 · 2장 · 무진"), ("pen", "「마지막 편지는 등불 아래에 두세요.」", "겨울 우편국 · 1장 · 우편국장")]), ("메모", [("note", "등대선은 왜 이름이 계절일까", "12월 21일")])]
def found(pad):
    """입력 전에는 최근 것, 입력하면 종류별 결과."""
    ld = lambda i, a: cover(a, i[3:], 32) if i.startswith("cv:") else lead(i, a)
    r0 = col(h2("최근 검색") + "".join(item(lead("time", t), t, "", "", h=48, last=t == "여름별") for t in ("등불", "안개 목소리", "여름별")), 4, "flex: none") + col(h2("최근 페이지") + pages(), 4, "flex: none")
    r1 = s.scopes((9, 5, 2, 1)).replace("<div", '<div class="cs"', 1) + "".join(f'<div class="gp" data-k="{k}" style="flex: none; display: flex; flex-direction: column; gap: 4px">' + h2(k) + "".join(item(ld(i, a), a, b, h=64) for i, a, b in xs) + "</div>" for k, xs in FOUND) + f'<div class="no" style="flex: none">{col(h1("결과 없음", 22) + para("모든 프로젝트 · 메모에서 찾음", "color: var(--sub)"), 8)}</div>'
    w = lambda c, x: f'<div class="{c} scroll" data-scroll="down" style="position: absolute; inset: 0; box-sizing: border-box; overflow: hidden; padding: 16px {pad}px 24px; display: flex; flex-direction: column; gap: 24px">{x}</div>'
    return f'<section class="fd" aria-label="검색" style="position: absolute; left: 0; right: 0; top: 64px; bottom: 0; visibility: hidden">{w("r0", r0)}{w("r1", r1)}</section>'
def finder(x, pad): i = x.index("</main>"); return x[:i] + found(pad) + x[i:]
# ── 모든 프로젝트 · 처음 켰을 때 ─────────────────────────
def plist(href, more=True): return "".join(item(cover(a, c), a, d, row(sub(b) + (I("staron", 20, "gold") if i == 0 else ""), 8), href, 64, last=i == len(PROJ) - 1) for i, (a, b, c, d) in enumerate(PROJ))
def c_projects(): return s.main(s.cbar("모든 프로젝트", icon("search", "검색", href="cover/Search") + icon("plus", "새 프로젝트") + icon("more", "더 보기"), "cover/Home") + s.body(col(plist("cover/Overview")), 24, 8))
def o_projects(): return nav("all") + s.omain(s.bar("", icon("plus", "새 프로젝트") + icon("more", "더 보기")) + s.body(h1("모든 프로젝트") + col(plist("open/Overview")), 48, 12))
def c_first(): return s.main(s.cbar("", icon("more", "더 보기"), menu=True) + '<div class="bd" style="flex: 1 1 0; min-height: 0; padding: 0 24px; display: flex; flex-direction: column">' + lockup() + col(h1("첫 이야기", 22, "text-align: center") + para("이름만 정하면 바로 쓰기", "color: var(--sub); text-align: center"), 4) + '<div style="height: 24px"></div>' + col(primary("새 프로젝트", "plus") + second("예시로 둘러보기", "book") + quiet("가져오기", "file", "justify-content: center"), 8) + "</div>")
G = lambda f, W=475, H=751: sep.on(lambda: gw.put(f(), gw.light(W, H))); PAPER = (668, 688)   # 펼친 화면에서 본문 종이의 크기
ST = dict(css=sep.LINE + HM + gw.GCSS, root="sl gw hm")
def boards(C, O): return [("펼친 화면", [("open/Home", "메인 홈", G(lambda: ground(o_main()), *PAPER), ST, O), ("open/Projects", "모든 프로젝트", lambda: ground(o_projects())), ("open/Overview", "프로젝트 홈", s.o_overview), ("dark/Home", "메인 홈 · 어둡게", G(lambda: ground(o_main()), *PAPER), dict(ST, dark=True), O)]),
  ("접은 화면", [("cover/Home", "메인 홈", G(c_main), ST, C), ("cover/Projects", "모든 프로젝트", c_projects), ("cover/Overview", "프로젝트 홈", s.c_over), ("cover/Drawer", "사이드바", s.c_drawer), ("cover/Project", "프로젝트 설정", s.c_project), ("dark/CoverHome", "메인 홈 · 어둡게", G(c_main), dict(ST, dark=True), C)]),
  ("상태", [("cover/First", "처음 켰을 때", G(c_first), ST, C), ("cover/Hidden", "숨긴 프로젝트 · 잠김", s.c_hidden)])]
