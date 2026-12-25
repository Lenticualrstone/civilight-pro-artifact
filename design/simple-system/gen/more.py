"""관계도와 위키의 남은 화면: 선 · 정렬 · 옆에서 열기 · 각주 · 속성 · 글자 서식 · 프로필."""
from lib import *; from screens import *; import extra as x, spec as d
from flow import panel, mrow, W100
# ── 관계도
PTS = {"무진": (108, 230, "선장", ""), "하늬": (238, 370, "견습 항해사", ""), "라온": (367, 230, "밀수선 선장", ""), "북항": (108, 530, "장소", "pin"), "미르": (367, 530, "안개 목소리", "")}
PLATE = '<div style="position: absolute; left: 12px; right: 12px; top: 64px; bottom: 12px; border-radius: 28px; background: var(--side)"></div>'
ADD = lambda: btn(I("plus", 24), "position: absolute; right: 28px; bottom: 28px; width: 56px; height: 56px; border-radius: 28px; background: var(--on); color: var(--inv); display: flex; align-items: center; justify-content: center", "페이지 추가")
def g_edge():
    m = panel(mrow(I("pen", 20, "sub"), "이름 변경") + SEPR + mrow(I("fwd", 20, "sub"), "무진 → 하늬", True) + mrow(I("back", 20, "sub"), "하늬 → 무진") + mrow(I("swap", 20, "sub"), "서로") + SEPR + mrow(I("x", 20, "danger"), "연결 끊기").replace("font-size: 15px", "font-size: 15px; color: var(--danger)", 1))
    return main(gbar() + PLATE + nodes(475, 751, PTS, EDGES, None, ("무진", "하늬")) + ADD()) + m.replace("position: absolute;", "position: absolute; left: 53px; top: 336px;", 1)
def g_menu(): return main(gbar(True) + PLATE + nodes(475, 751, PTS, EDGES, None) + ADD()) + x.menu([("fit", "화면에 맞추기", "sub", 0), ("board", "자동 정렬", "sub", 0), ("search", "페이지 검색", "sub", 0), ("plus", "페이지 추가", "sub", 0)], "right: 12px; top: 64px;")
def g_sorted():
    p = {"무진": (112, 210, "선장", ""), "라온": (363, 210, "밀수선 선장", ""), "하늬": (238, 350, "견습 항해사", ""), "북항": (112, 490, "장소", "pin"), "미르": (363, 490, "안개 목소리", "")}
    return main(gbar() + PLATE + nodes(475, 751, p, EDGES, None)) + toast("자동 정렬됨", "되돌리기", "position: absolute; left: 24px; right: 24px; bottom: 24px; ")
def g_peek(): return o_peek().split("</aside>")[0].replace('href="/Main.dc.html"', 'href="/open/Nodes.dc.html"') + "</aside>" + o_nodes().split("</nav>", 1)[1]
def g_connect():
    return o_nodes() + '<div style="position: absolute; inset: 0; background: #00000066"></div><section role="dialog" aria-label="연결" style="position: absolute; left: 196px; top: 184px; width: 540px; box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px">' + col(row(h1("하늬와 라온의 관계", 22) + box(icon("x", "닫기"), "margin: 0 -14px 0 auto"), 0) + x.relform("하늬", "라온", "옛 친구", id="rel2") + primary("연결", st="align-self: flex-end"), 16) + "</section>"
# ── 위키
FN = (("1", "등대선의 이름은 띄운 달의 계절에서 딴다."), ("2", "3장에서 목소리의 주인이 밝혀진다."))
FT = "font-size: 15px; line-height: 24px; "
def fnum(n): return f'<span style="display: block; width: 20px; flex: none; {FT}color: var(--{"sub" if n == "–" else "link"}); font-weight: 600">{n}</span>'
def balloon(n, t, st="", tag_="section"):
    """번호 곁의 풍선: 폭 min(320, 화면−24) · 안쪽 위아래 16, 좌우 20 · 번호 20 + 사이 12 + 글. 번호가 든 줄의 아래 8, 모자라면 위 8. 번호가 든 줄은 덮지 않는다(data-menu)."""
    return f'<{tag_} role="dialog" aria-label="각주 {n}" data-menu style="{st}box-sizing: border-box; display: flex; align-items: flex-start; gap: 12px; background: var(--menu); border-radius: 24px; padding: 16px 20px; box-shadow: 0 4px 24px #0000002e">{fnum(n)}<span style="{FT}flex: 1 1 0; min-width: 0; color: var(--{"on" if t else "sub"})">{t or "내용 없음"}</span></{tag_}>'
def intro_fn(on=None, more=""): return para(f"등대선 「여름별」{SUP(1, on=on, extra=' data-anchor')}의 막내. 안개 속에서 들리는 목소리{SUP(2, on=on, extra=' data-anchor')}에 가장 먼저 대답하고 싶어 한다.{more}")
def noted(left, w, top=36): return box(intro_fn(1) + balloon(*FN[0], f"position: absolute; z-index: 2; left: {left}px; top: {top}px; width: {w}px; "), "position: relative")
FNS = lambda: col(h2("각주") + fnrows())   # 본문에 각주가 있는 화면에만 넣는 묶음
def w_note(): return c_wiki(noted(-12, 320), FNS())
def w_note_big(): return c_wiki(noted(-12, 451, 56), FNS().replace("width: 48px; height: 48px; box-sizing: border-box; padding: 12px 8px 12px 20px", "width: 56px; min-height: 48px; box-sizing: border-box; padding: 12px 16px 12px 20px"))   # 큰 글자에서는 번호 칸도 넓어진다
def o_note(): return o_wiki(noted(-36, 320), go="down", notes=FNS())
def fnbar(n, t, trash=True, pad=24):
    """각주 적기: 키보드 위 막대의 자리. 한 줄 64에서 네 줄 136까지 위로 자라고, 삭제와 완료는 마지막 줄에 맞춘다."""
    ta = f'<div role="textbox" aria-label="각주 {n} 내용" style="{FT}flex: 1 1 0; min-width: 0; padding: 12px 0">' + (t + CARET if t else CARET + '<span style="color: var(--sub); margin-left: 2px">각주 내용</span>') + "</div>"
    return f'<footer aria-label="각주 {n} 적기" style="flex: none; min-height: 64px; box-sizing: border-box; padding: 8px {pad}px; display: flex; align-items: flex-end">' + (icon("trash", "각주 삭제", 20, "danger", st="margin-left: -16px") if trash else "") + box(fnum(n), "padding: 12px 12px 12px 0") + ta + quiet("완료", st="font-weight: 600; color: var(--on)", edge="right") + "</footer>"
def w_noteedit():
    return main(cbar("하늬", acts("저장 중", ""), "cover/Wiki") + body(col(h2("소개") + intro_fn(1) + adds()) + col(h2("각주") + fnrows()), 24, 12, go="down") + fnbar(*FN[0]) + KB)
def o_noteedit():
    kb = lambda st: '<div data-free style="' + st + 'background: var(--fill); display: flex; align-items: center; justify-content: center">' + sub("키보드 자리 · 높이는 기기에서") + "</div>"
    p = para(f"등대선 「여름별」{SUP(1)}의 막내. 안개 속에서 들리는 목소리{SUP(2)}에 가장 먼저 대답하고 싶어 한다.{SUP(3, on=3)}")
    return o_wiki(p, "저장 중", "down", fnbar("3", "", False, 48) + '<div style="flex: none; height: 312px"></div>', FNS()) + kb("position: absolute; left: 0; right: 0; bottom: 0; height: 312px; ")
def fnrow(n, t, gone=False):
    """각주 목록의 한 줄. 왼쪽 48은 본문의 번호로, 나머지는 각주 적기로."""
    tx = f'<p style="margin: 0; {FT}">{t}</p>' + (sub("본문에 없음", "display: block") if gone else "")
    num = box(fnum("–"), "width: 48px; box-sizing: border-box; padding: 12px 8px 12px 20px; flex: none") if gone else btn(fnum(n), "width: 48px; height: 48px; box-sizing: border-box; padding: 12px 8px 12px 20px; border-radius: 16px; flex: none", f"본문의 각주 {n}{'으로' if n in '36' else '로'} 이동")
    return row(num + box(btn(tx, "display: block; width: 100%; min-height: 48px; box-sizing: border-box; padding: 12px 12px 12px 8px; border-radius: 16px"), "flex: 1 1 0; min-width: 0; margin-left: -4px"), 0, "align-items: flex-start; margin: 0 -12px 0 -20px")
def fnrows(lost=False):
    """본문에 없는 각주는 맨 끝에 번호 없이 남는다."""
    return "".join(fnrow(*x) for x in FN) + (fnrow("–", "늦봄호는 조합의 명부에 없다.", True) if lost else "")
def w_notes():
    return main(cbar("하늬", acts(pin=""), "cover/WikiList") + body(col(h2("소개") + intro_fn() + adds()) + col(h2("각주") + fnrows(True)) + col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + rels()) + col(h2("백링크") + seen()), 24, 20))
def w_prop(): return x.sheet("속성 편집", col(sub("이름") + row(field("이름", "소속", id="pn"), 0), 8) + col(sub("값") + row(second("등불조합", "shield") + quiet("페이지 링크", "plus"), 8), 8) + row(quiet("삭제", "trash", "color: var(--danger)", edge="left") + '<span style="flex: 1 1 0"></span>' + icon("up", "위로", st="background: var(--fill)") + icon("down", "아래로", st="background: var(--fill)"), 8) + primary("완료", st=W100), c_wiki())
def w_propadd(): return x.sheet("속성 추가", row(field("속성 이름", id="pa"), 0) + col(sub("이 프로젝트에서 쓰는 속성") + "".join(item(I(i, 20, "sub"), t, "", n, h=48) for i, t, n in (("text", "별명", "3"), ("time", "생일", "2"), ("pin", "사는 곳", "2"), ("link", "스승", "1")))), c_wiki())
def w_select():
    hi = '<mark style="background: var(--p1); color: var(--on)">가장 먼저 대답하고 싶어 한다.</mark>'
    S = lambda t, st: f'<span aria-hidden="true" style="font-size: 17px; line-height: 20px; {st}">{t}</span>'
    T = ((S("가", "font-weight: 800"), "굵게", 1), (S("가", "font-style: italic"), "기울임", 0), (S("가", "text-decoration: line-through"), "취소선", 0), (I("eye", 20), "스포일러", 0), (I("link", 20), "링크", 0))
    tool = '<footer style="flex: none; padding: 4px 8px; display: flex; justify-content: space-between">' + "".join(btn(i + f'<span style="font-size: 13px; line-height: 18px">{t}</span>', "flex: 1 1 0; height: 56px; border-radius: 16px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px" + ("; background: var(--fill)" if on else ""), extra=f' aria-pressed="{"true" if on else "false"}"') for i, t, on in T) + "</footer>"
    kb = '<div style="flex: none; height: 260px; background: var(--fill); display: flex; align-items: center; justify-content: center">' + sub("키보드 자리") + "</div>"
    return main(cbar("하늬", acts(pin=""), "cover/Wiki") + body(col(h2("소개") + para("등대선 「여름별」의 막내. 안개 속에서 들리는 목소리에 " + hi.replace("가장 먼저", '<b style="font-weight: 700">가장 먼저').replace("한다.", "한다.</b>"))) , 24, 12) + tool + kb)
def w_profile():
    sw = "".join(btn(f'<span style="width: 36px; height: 36px; border-radius: 50%; background: var(--p{i}); {"box-shadow: 0 0 0 2px var(--sheet), 0 0 0 4px var(--accent)" if i == 1 else ""}"></span>', "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none", f"대표색 {i}", extra=f' aria-pressed="{"true" if i == 1 else "false"}"') for i in range(1, 5))
    return x.sheet("프로필", row(face("하늬", 72) + col(second("사진 선택", "image") , 0), 16) + col(sub("대표색") + box(sw, "display: flex; gap: 8px; margin-left: -6px"), 4) + primary("완료", st=W100), c_wiki())
def w_crop():
    pic = '<div data-free style="position: relative; flex: 1 1 0; min-height: 0; overflow: hidden; background: var(--press); display: flex; align-items: center; justify-content: center">' + I("image", 48, "sub") + '<span style="position: absolute; left: 50%; top: 50%; width: 379px; height: 379px; transform: translate(-50%, -50%); border-radius: 50%; box-shadow: 0 0 0 999px #00000099, inset 0 0 0 2px #FFFFFF"></span></div>'
    return main(cbar("프로필 자르기", "", "cover/Wiki") + pic + f'<footer style="flex: none; padding: 16px 24px; display: flex; gap: 8px">{second("취소", st="flex: 1 1 0")}{primary("완료", st="flex: 1 1 0")}</footer>')
def w_type(): return x.sheet("페이지 종류 변경", '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">' + "".join(chip(t, t == "용어", "text-align: center") for t in ("인물", "장소", "세력", "용어", "사건")) + "</div>" + col(para("소속 「등불조합」 빠짐", FT) + para("본문, 속성, 관계, 링크는 그대로 · 원고의 화자로 쓴 대사도 유지", FT + "color: var(--sub)"), 0, "min-height: 72px") + primary("용어로 변경", st=W100), c_wiki())
