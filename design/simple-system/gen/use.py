"""21 사용성: 모양이 바뀌는 개선안(notes/usability-plan.md). 확인받은 뒤에만 앱에 옮긴다.
본래 화면의 부품을 그대로 부르고, 바뀐 자리만 여기서 그린다. 확인되면 screens.py로 옮긴다."""
from lib import *; import lib, sep, screens as s, extra as x, flow as fl, home as hm
from small import pair, pad24
from spec import doc, table, sec, b as B
FIND = lambda: icon("search", "페이지와 장 찾기"); MORE = lambda: icon("more", "더 보기")
END = "justify-content: flex-end; padding-bottom: 16px"
P15 = "font-size: 15px; line-height: 24px; "
# ── 위 막대 한 벌: 마지막 세 칸은 [되돌리기 또는 자물쇠][찾기][더 보기] ──
def tools(can=True, lock=False): return (icon("lock", "페이지 잠금 해제") if lock else s.undo(can)) + FIND() + MORE()
def ctop(can=True): return s.cbar("1장 · 첫 번째 등", tools(can), "cover/Overview")
def c_write(can=True, inner=None, tail="", foot=None): return s.main(ctop(can) + s.body(col(inner or s.lines(2), 16), 24, st=END) + tail + (foot or s.composer(24)))
def c_fail(): return s.main(s.cbar("1장 · 첫 번째 등", tools(), "cover/Overview") + s.banner("file", "저장 안 됨 · 저장 공간 부족", "다시 시도", "margin: 8px 24px 0; ") + s.body(col(s.lines(3), 16), 24, st=END) + s.composer(24))
def o_write(can=True): return s.side("c1") + s.omain(s.bar(s.crumb("원고", "1장"), s.saved("1,284자") + tools(can)) + s.write_body(48) + s.composer(48))
def c_wiki(lock=False): return s.main(s.cbar("", tools(lock=lock), "cover/WikiList") + s.body(s.person() + s.props(add=not lock) + col(h2("소개") + para(s.INTRO) + ("" if lock else s.adds())) + col(h2("관계", "" if lock else icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + s.rels(not lock)) + col(h2("백링크") + s.seen()), 24, 12, go="down"))

# ── 찾기 시트 ────────────────────────────────────────────
def frow(l, t, d, h=56): return item(l, t, d, h=h)
F = lambda n: face(n, 32); IC = lambda i: f'<span style="width: 32px; display: flex; justify-content: center; flex: none">{I(i, 20, "sub")}</span>'
def fstart(id): return s.srch("", "페이지와 장 이름", id) + col(h2("이 장의 화자") + frow(F("하늬"), "하늬", "견습 항해사") + frow(F("무진"), "무진", "「여름별」의 선장")) + col(h2("최근에 연 것", quiet("지우기", label="최근에 연 것 지우기")) + frow(IC("pin"), "안개해", "장소") + frow(IC("pen"), "2장 · 젖은 발자국", "원고"))
def fhit(id): return s.srch("등불", "페이지와 장 이름", id) + col(frow(IC("shield"), s.HIT("등불조합"), "세력") + frow(IC("word"), s.HIT("등불 신호"), "용어")) + col(quiet("「등불」 페이지 만들기", "plus", edge="left") + quiet("본문에서 「등불」 검색", "search", edge="left"))
def fnone(id): return s.srch("등대지기", "페이지와 장 이름", id) + para("이름이 같은 페이지와 장 없음", P15 + "color: var(--sub)") + col(quiet("「등대지기」 페이지 만들기", "plus", edge="left") + quiet("본문에서 「등대지기」 검색", "search", edge="left"))
def c_find(f, id): return c_write() + s.scrim(box(col(f(id), 16), "flex: 1 1 0; min-height: 0; overflow: hidden; margin: 0 -24px; padding: 0 24px", extra=' data-scroll="down"'), 560, "페이지와 장 찾기")
def o_find(): return hm.ground(o_write()) + '<div style="position: absolute; inset: 0; background: #00000066"></div>' + f'<section role="dialog" aria-label="페이지와 장 찾기" style="position: absolute; left: 226px; top: 72px; width: 480px; box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px">{col(fstart("uf3"), 16)}</section>'

# ── 편집 막대의 더 보기 ──────────────────────────────────
def efoot(anchor=False):
    m = icon("more", "블록 더 보기"); m = m.replace("<button", "<button data-anchor", 1) if anchor else m
    head = row(I("pen", 18, "sub") + '<span style="font-size: 15px; font-weight: 600">편집 중</span>' + quiet("취소") + box(m, "margin: 0 0 0 auto"), 8)
    return tag(f'<footer style="flex: none; padding: 4px 24px 16px">{head}{row(s.field("하늬의 대사", "이건… 제 발자국이 아니에요.", True, "ue1", end=s.clip()) + s.sendb("a", "편집 완료", "check"), 8)}</footer>', "cmp")
def c_edit(): return c_write(False, s.lines(2, None, 5), foot=efoot())
def c_editmore(): return c_write(False, s.lines(2, None, 5), foot=efoot(True)) + x.menu([("user", "화자 변경", "sub", 0), ("text", "지침으로 전환", "sub", 0), ("text", "장면으로 전환", "sub", 0), ("swap", "옮기기", "sub", 0), ("trash", "삭제", "danger", 0)], "right: 24px; bottom: 120px;")

# ── 펼친 화면의 폭 ───────────────────────────────────────
def wtop(l=""): return s.bar(l + s.crumb("위키", "인물", "하늬"), tools())
def wdoc(split=False):
    d = col(h2("소개") + para(s.INTRO) + s.adds()) + col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + s.rels()) + col(h2("백링크") + s.seen())
    if not split: return s.person() + s.props(add=True) + d
    return s.person() + tag(row(col(d, 20, "flex: 1 1 0; min-width: 0") + col(s.props(add=True), 0, "width: 232px; flex: none; padding-left: 24px"), 32, "align-items: flex-start"), "cols")
def o_wiki(): return s.side("wiki") + s.omain(wtop() + s.body(wdoc(), 48, 12, go="down"))
def bare(m):   # 사이드바를 접음: 종이가 화면을 다 쓰고 위 막대 맨 앞에 ≡
    return f'<div style="width: 100%; height: 100%; display: flex; background: var(--fill)">{m.replace("padding-top: 8px", hm.CARD, 1)}</div>'
MENU = lambda: icon("menu", "사이드바 펼치기")
def o_wikifull(): return bare(s.omain(wtop(MENU()) + s.body(wdoc(True), 48, 24, go="down")))
def o_writefull(): return bare(s.omain(s.bar(MENU() + s.crumb("원고", "1장"), s.saved("1,284자") + tools()) + s.write_body(48) + s.composer(48)))

# ── 사이드바 ─────────────────────────────────────────────
def side(on="c1", stars=("하늬", "안개해", "대소등"), shut=True):
    ar = lambda t, op: btn(I("down" if op else "right", 18, "sub"), "width: 44px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none", f"{t} {'접기' if op else '펼치기'}")
    pl = lambda t: btn(I("plus", 18, "sub"), "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none", t)
    grp = lambda ic, t, op, add, sel=False, n="": row(s.srow(ic, t, right=n, st="flex: 1 1 0; min-width: 0; ") + (pl(add) if add else "") + ar(t, op), 0, "border-radius: 16px; " + ("background: var(--pick); " if sel else ""))
    r = [row(btn('<span style="flex: 1 1 0; font-weight: 700; font-size: 16px">유리등 항로</span>' + I("down", 18, "sub"), "display: flex; align-items: center; min-height: 48px; padding: 0 8px 0 12px; flex: 1 1 0; min-width: 0; box-sizing: border-box", "프로젝트 전환: 유리등 항로") + (icon("panel", "사이드바 접기", 20, "sub") if shut else ""), 0),
         s.srow("search", "검색", "open/Search"), s.srow("home", "홈", "open/Overview"), grp("star", "즐겨찾기", True, "", n=str(len(stars)))]
    r += [s.srow(None, t, indent=32) for t in stars]
    r += [grp("pen", "원고", True, "새 장", n="3")] + [s.srow(None, c[0], on=on == f"c{i+1}", indent=32) for i, c in enumerate(s.CHAP)] + [grp("book", "위키", False, "새 페이지", on == "wiki", "14"), s.srow("board", "관계도")]
    return '<nav aria-label="사이드바" style="width: 240px; margin: 8px 0 8px 8px; flex: none; box-sizing: border-box; background: var(--fill); border-radius: 28px; padding: 8px; display: flex; flex-direction: column"><div data-scroll="down" style="flex: 1 1 0; min-height: 0; overflow: hidden">' + "".join(r) + "</div>" + row(s.srow("note", "메모", "open/Notes", st="flex: none; width: auto; padding-right: 16px; ") + s.srow("gear", "설정", "open/Settings", st="flex: none; width: auto; padding-right: 16px; "), 0) + "</nav>"
def o_side(): return side() + s.omain(s.bar(s.crumb("원고", "1장"), s.saved("1,284자") + tools()) + s.write_body(48) + s.composer(48))

# ── 장 끝 · 거르기 · 사이드 보기 ─────────────────────────
def c_end(t="다음 장 · 젖은 발자국", ic="right"): return c_write(inner=s.lines(3) + quiet(t, ic, edge="left"))
def tags(): return row(s.chip("견습", True) .replace("</span>", "</span>" + I("x", 16), 1).replace("display: flex; ali", "gap: 8px; display: flex; ali", 1), 8)
WHOL = (("하늬", "견습 항해사", "등불조합"), ("무진", "「여름별」의 선장", "등불조합"), ("라온", "밀수선 선장", "밀수선단"), ("미르", "안개 속의 목소리", "소속 없음"))
def wl(xs, h=56):
    out = ""
    for g in dict.fromkeys(q[2] for q in xs): out += col(h2(g) + "".join(item(face(n, 36), n, d, h=h) for n, d, k in xs if k == g))
    return out
def ltop(a=False): m = MORE(); return s.cbar("", FIND() + icon("plus", "새 인물") + (m.replace("<button", "<button data-anchor", 1) if a else m), "cover/Overview")
def c_list(): return s.main(ltop() + s.body(h1("인물") + wl(WHOL), 24, 16, go="down"))
def c_filter(): return s.main(ltop() + s.body(h1("인물") + tags() + wl(WHOL[:1]), 24, 16))
def c_filtermenu(): return s.main(ltop(True) + s.body(h1("인물") + wl(WHOL), 24, 16, go="down")) + x.menu([("list" if "list" in P else "word", "소속별", "sub", 1), ("word", "이름순", "sub", 0), ("time", "최근 고친 순", "sub", 0), None, ("check", "견습 · 1", "sub", 0), ("check", "선장 · 2", "sub", 0)], "right: 12px; top: 64px;").replace(I("check", 20, "sub"), I("word", 20, "sub"))
BODY = para(s.INTRO, P15) + para("열두 살에 북항의 등지기에게서 불 다루는 법을 배웠다. 대소등 뒤로 아버지의 배는 돌아오지 않았다.", P15) + s.scene("목소리", True) + para("셋째 밤부터 안개가 이름을 부른다. 아직 아무에게도 말하지 않았다.", P15)
def o_peek():
    pk = '<aside aria-label="사이드 보기: 하늬" style="width: 240px; margin: 8px 0 8px 8px; flex: none; box-sizing: border-box; background: var(--fill); border-radius: 28px; display: flex; flex-direction: column">' + s.bar(icon("full", "전체 페이지", href="open/Wiki"), icon("x", "닫기", href="Main"), "padding: 8px;") + s.body(s.person(22, 48) + s.props(3) + col(BODY, 12) + col(h2("관계") + s.rels(False)), 16, 16, go="down") + "</aside>"
    return pk + s.omain(s.bar(s.crumb("원고", "1장"), s.saved("1,284자") + tools()) + s.write_body(48) + s.composer(48))
def c_peek(): return c_write() + s.scrim(row(s.person(22, 48) + box(icon("full", "전체 페이지", 20), "margin: 0 -14px 0 auto"), 0) + box(col(s.props(3), st="margin-top: 8px") + col(BODY, 12, "margin-top: 8px") + col(h2("관계") + s.rels(False), st="margin-top: 12px"), "flex: 1 1 0; min-height: 0; overflow: hidden; margin: 0 -24px; padding: 0 24px", extra=' data-scroll="down"'), 560, "하늬")
def c_latest(): return c_write(tail=s.floating("맨 아래로", "down", "right: 24px; bottom: 200px; ") + s.toast("대사 삭제됨", "되돌리기", "position: absolute; left: 24px; right: 24px; bottom: 128px; "))

# ── 견주기 한 장 ─────────────────────────────────────────
def spec():
    bars = lambda *a: col("".join(a), 0)
    top = pair("위 막대의 오른쪽 세 칸", "늘 같은 셋 · 되돌릴 것이 생겨도 이웃이 밀리지 않음, 저장은 실패했을 때만 알림",
        bars(s.cbar("1장 · 첫 번째 등", s.saved() + s.undo() + MORE()), s.cbar("", s.saved() + icon("open", "페이지 잠금") + MORE()), s.cbar("", icon("lock", "페이지 잠금 해제") + MORE())),
        bars(s.cbar("1장 · 첫 번째 등", tools()), s.cbar("", tools(False)), s.cbar("", tools(lock=True))), True)
    ls = lambda h: col("".join(item(face(n, 36), n, d, h=h) for n, d, _ in WHOL))
    rows_ = pair("목록의 줄", "64 → 56 · 한 화면에 줄이 더 들어가고 글과 누르는 자리는 그대로", ls(64), ls(56))
    t = sec("누름의 수", table(("하는 일", "지금", "바꾼 뒤"), [(B("쓰다가 인물 하나 확인하고 돌아오기"), "6", "3 · 찾기 → 이름 → 닫기"), (B("고치던 줄의 화자 바꾸기"), "취소 → 얼굴 → 이름", "더 보기 → 화자 변경 → 이름 · 고친 글 유지"), (B("다음 장으로"), "2", "1 · 글의 맨 끝에서"), (B("즐겨찾는 페이지 열기"), "3", "2 · 서랍에서, 펼친 화면은 1")], "minmax(0, 1.4fr) minmax(0, 1fr) minmax(0, 1.4fr)"))
    return doc("모양이 바뀌는 개선안", "확인을 받은 뒤 앱에 옮김 · 동작만 바뀌는 것은 1.0.2.0에 먼저 들어감", t, top, rows_)

def boards(SP, C, O):
    ST = dict(css=sep.LINE + hm.HM, root="sl"); G = lambda f: sep.on(lambda: hm.ground(f())); S = sep.on
    c = lambda p, t, f, **k: (f"use/{p}", t, S(f), dict(ST, **k), C); o = lambda p, t, f, g=G, **k: (f"use/{p}", t, g(f), dict(ST, **k), O)
    return [("한눈에", [SP("use/Spec", "모양이 바뀌는 개선안", spec)]),
        ("위 막대 한 벌", [c("Write", "원고", c_write), c("WriteClean", "되돌릴 것이 없을 때", lambda: c_write(False)), c("Wiki", "위키", c_wiki), c("WikiLocked", "위키 · 잠금", lambda: c_wiki(True)), c("Fail", "저장하지 못했을 때", c_fail), o("OpenWrite", "펼친 원고", o_write)]),
        ("페이지와 장 찾기", [c("Find", "막 열었을 때", lambda: c_find(fstart, "uf1")), c("FindHit", "이름을 적는 중", lambda: c_find(fhit, "uf2")), c("FindNone", "없는 이름", lambda: c_find(fnone, "uf4")), o("OpenFind", "펼친 화면", o_find, S), c("DarkFind", "어둡게", lambda: c_find(fstart, "uf5"), dark=True)]),
        ("편집 막대의 더 보기", [c("Edit", "편집 중", c_edit), c("EditMore", "더 보기", c_editmore)]),
        ("펼친 화면의 본문 폭", [o("OpenWiki", "속성을 제목 아래로", o_wiki), o("OpenWikiFull", "사이드바를 접었을 때", o_wikifull, S), o("OpenWriteFull", "원고에서 접었을 때", o_writefull, S)]),
        ("사이드바의 즐겨찾기와 +", [o("OpenSide", "즐겨찾기 · 새 장 · 새 페이지", o_side), o("DarkSide", "어둡게", o_side, dark=True)]),
        ("장 끝 · 거르기 · 사이드 보기", [c("End", "장의 맨 끝", c_end), c("EndLast", "마지막 장의 맨 끝", lambda: c_end("새 장", "plus")), c("FilterMenu", "태그 고르기", c_filtermenu), c("Filter", "태그로 거른 목록", c_filter), c("Peek", "사이드 보기 · 본문 전체", c_peek), o("OpenPeek", "사이드 보기 · 펼친 화면", o_peek)]),
        ("작은 것", [c("Latest", "알림이 떠도 제자리인 「맨 아래로」", c_latest), c("List", "56 높이의 목록", c_list)])]
