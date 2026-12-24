"""관계도와 위키의 남은 화면: 선 · 정렬 · 옆에서 열기 · 각주 · 속성 · 글자 서식 · 프로필."""
from lib import *; from screens import *; import extra as x, spec as d
from flow import panel, mrow, W100
# ── 관계도
PTS = {"무진": (108, 230, "선장", ""), "하늬": (238, 370, "견습 항해사", ""), "라온": (367, 230, "밀수선 선장", ""), "북항": (108, 530, "장소", "pin"), "미르": (367, 530, "안개 목소리", "")}
def gbar(anchor=False): return cbar("관계도", icon("fit", "화면에 맞추기") + icon("word", "리스트로 보기", href="cover/GraphList") + (icon("more", "더 보기").replace("<button", "<button data-anchor", 1) if anchor else icon("more", "더 보기")), menu=True)
PLATE = '<div style="position: absolute; left: 12px; right: 12px; top: 64px; bottom: 12px; border-radius: 28px; background: var(--side)"></div>'
ADD = lambda: btn(I("plus", 24), "position: absolute; right: 28px; bottom: 28px; width: 56px; height: 56px; border-radius: 28px; background: var(--on); color: var(--inv); display: flex; align-items: center; justify-content: center", "페이지 추가")
def g_edge():
    m = panel(mrow(I("pen", 20, "sub"), "이름 변경") + mrow(I("swap", 20, "sub"), "방향 전환") + mrow(I("x", 20, "danger"), "연결 끊기").replace("font-size: 15px", "font-size: 15px; color: var(--danger)", 1))
    return main(gbar() + PLATE + nodes(475, 751, PTS, EDGES, None, ("무진", "하늬")) + ADD()) + m.replace("position: absolute;", "position: absolute; left: 53px; top: 336px;", 1)
def g_menu(): return main(gbar(True) + PLATE + nodes(475, 751, PTS, EDGES, None) + ADD()) + x.menu([("board", "자동 정렬", "sub", 0), ("search", "페이지 검색", "sub", 0), ("plus", "페이지 추가", "sub", 0)], "right: 12px; top: 64px;")
def g_sorted():
    p = {"무진": (112, 210, "선장", ""), "라온": (363, 210, "밀수선 선장", ""), "하늬": (238, 350, "견습 항해사", ""), "북항": (112, 490, "장소", "pin"), "미르": (363, 490, "안개 목소리", "")}
    return main(gbar() + PLATE + nodes(475, 751, p, EDGES, None)) + toast("자동 정렬됨", "되돌리기", "position: absolute; left: 24px; right: 24px; bottom: 24px; ")
def g_peek(): return o_peek().split("</aside>")[0].replace('href="/Main.dc.html"', 'href="/open/Nodes.dc.html"') + "</aside>" + o_nodes().split("</nav>", 1)[1]
def g_connect():
    lab = lambda t, f: col(f'<span style="font-size: 15px; font-weight: 600">{t}</span>' + row(f, 0), 8)
    return o_nodes() + '<div style="position: absolute; inset: 0; background: #00000066"></div><section role="dialog" aria-label="연결" style="position: absolute; left: 196px; top: 184px; width: 540px; box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px">' + col(row(h1("하늬와 라온의 관계", 22) + box(icon("x", "닫기"), "margin: 0 -14px 0 auto"), 0) + lab("관계 이름", field("예: 스승", "옛 친구", True, "rel2")) + row("".join(chip(t, i == 2) for i, t in enumerate(("하늬 → 라온", "라온 → 하늬", "서로"))), 8) + primary("연결", st="align-self: flex-end"), 16) + "</section>"
# ── 위키
SUP = lambda n: f'<sup style="font-size: 13px; line-height: 0; color: var(--link); font-weight: 600; margin-left: 4px">{n}</sup>'
FN = (("1", "등대선의 이름은 띄운 달의 계절에서 딴다."), ("2", "3장에서 목소리의 주인이 밝혀진다."))
def w_note(): 
    p = para(f"등대선 「여름별」{SUP(1)}의 막내. 안개 속에서 들리는 목소리{SUP(2)}에 가장 먼저 대답하고 싶어 한다.")
    return c_wiki(p) + scrim(col(row(h1("각주 1", 22) + '<span style="flex: 1 1 0"></span>' + quiet("편집", "pen", edge="right"), 0) + para(FN[0][1]), 8), None, "각주 1")
def w_notes():
    r = lambda n, t: btn(f'<span style="width: 20px; flex: none; font-size: 15px; line-height: 24px; color: var(--link); font-weight: 600">{n}</span><span style="font-size: 15px; line-height: 24px">{t}</span>', "display: flex; gap: 12px; padding: 12px; margin: 0 -12px; border-radius: 16px; min-height: 48px; box-sizing: border-box; width: calc(100% + 24px)")
    return main(cbar("하늬", saved() + icon("undo", "되돌리기") + icon("more", "더 보기"), "cover/WikiList") + body(col(h2("소개") + para(f"등대선 「여름별」{SUP(1)}의 막내. 안개 속에서 들리는 목소리{SUP(2)}에 가장 먼저 대답하고 싶어 한다.")) + col(h2("각주") + "".join(r(*f) for f in FN)) + col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + rels()) + col(h2("백링크") + seen()), 24, 20))
def w_prop(): return x.sheet("속성 편집", col(sub("이름") + row(field("이름", "소속", id="pn"), 0), 8) + col(sub("값") + row(second("등불조합", "shield") + quiet("페이지 링크", "plus"), 8), 8) + row(quiet("삭제", "trash", "color: var(--danger)", edge="left") + '<span style="flex: 1 1 0"></span>' + icon("up", "위로", st="background: var(--fill)") + icon("down", "아래로", st="background: var(--fill)"), 8) + primary("완료", st=W100), c_wiki())
def w_propadd(): return x.sheet("속성 추가", row(field("속성 이름", id="pa"), 0) + col(sub("이 프로젝트에서 쓰는 속성") + "".join(item(I(i, 20, "sub"), t, "", n, h=48) for i, t, n in (("text", "별명", "3"), ("time", "생일", "2"), ("pin", "사는 곳", "2"), ("link", "스승", "1")))), c_wiki())
def w_select():
    hi = '<mark style="background: var(--p1); color: var(--on)">가장 먼저 대답하고 싶어 한다.</mark>'
    S = lambda t, st: f'<span aria-hidden="true" style="font-size: 17px; line-height: 20px; {st}">{t}</span>'
    T = ((S("가", "font-weight: 800"), "굵게", 1), (S("가", "font-style: italic"), "기울임", 0), (S("가", "text-decoration: line-through"), "취소선", 0), (I("eye", 20), "스포일러", 0), (I("link", 20), "링크", 0))
    tool = '<footer style="flex: none; padding: 4px 8px; display: flex; justify-content: space-between">' + "".join(btn(i + f'<span style="font-size: 13px; line-height: 18px">{t}</span>', "flex: 1 1 0; height: 56px; border-radius: 16px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px" + ("; background: var(--fill)" if on else ""), extra=f' aria-pressed="{"true" if on else "false"}"') for i, t, on in T) + "</footer>"
    kb = '<div style="flex: none; height: 260px; background: var(--fill); display: flex; align-items: center; justify-content: center">' + sub("키보드 자리") + "</div>"
    return main(cbar("하늬", saved() + icon("undo", "되돌리기") + icon("more", "더 보기"), "cover/Wiki") + body(col(h2("소개") + para("등대선 「여름별」의 막내. 안개 속에서 들리는 목소리에 " + hi.replace("가장 먼저", '<b style="font-weight: 700">가장 먼저').replace("한다.", "한다.</b>"))) , 24, 12) + tool + kb)
def w_profile():
    sw = "".join(btn(f'<span style="width: 36px; height: 36px; border-radius: 50%; background: var(--p{i}); {"box-shadow: 0 0 0 2px var(--sheet), 0 0 0 4px var(--accent)" if i == 1 else ""}"></span>', "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none", f"대표색 {i}", extra=f' aria-pressed="{"true" if i == 1 else "false"}"') for i in range(1, 5))
    return x.sheet("프로필", row(face("하늬", 72) + col(second("사진 선택", "image") , 0), 16) + col(sub("대표색") + box(sw, "display: flex; gap: 8px; margin-left: -6px"), 4) + primary("완료", st=W100), c_wiki())
def w_crop():
    pic = '<div data-free style="position: relative; flex: 1 1 0; min-height: 0; overflow: hidden; background: var(--press); display: flex; align-items: center; justify-content: center">' + I("image", 48, "sub") + '<span style="position: absolute; left: 50%; top: 50%; width: 379px; height: 379px; transform: translate(-50%, -50%); border-radius: 50%; box-shadow: 0 0 0 999px #00000099, inset 0 0 0 2px #FFFFFF"></span></div>'
    return main(cbar("프로필 자르기", "", "cover/Wiki") + pic + f'<footer style="flex: none; padding: 16px 24px; display: flex; gap: 8px">{second("취소", st="flex: 1 1 0")}{primary("완료", st="flex: 1 1 0")}</footer>')
def w_type(): return x.sheet("페이지 종류 변경", '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">' + "".join(chip(t, t == "용어", "text-align: center") for t in ("인물", "장소", "세력", "용어", "사건")) + "</div>" + para("본문, 속성, 관계, 링크는 그대로 · 원고의 화자로 쓴 대사도 유지", "font-size: 15px; line-height: 24px; color: var(--sub)") + primary("용어로 변경", st=W100), c_wiki())
