"""기능마다 더 필요한 화면과 상태."""
from lib import *; from screens import *
import spec
def sheet(title, inner, base, desc=""): return base + scrim(col((col(h1(title, 22) + when(desc), 4) if desc else row(h1(title, 22), 0)) + inner, 12), None, title)
def foot(inner): return f'<div style="flex: none; padding: 16px 24px">{inner}</div>'
# 원고
def c_chapters(): return main(cbar("", icon("search", "검색", href="cover/Search") + icon("more", "더 보기"), "cover/Overview") + body(h1("원고") + col("".join(item("", a, b, c, "cover/Write" if i == 0 else None, 64) for i, (a, b, c) in enumerate(CHAP))) + quiet("새 장", "plus", edge="left"), 24, 12))
def c_speaker():
    r = lambda n, d, on=False: item(face(n, 40, on), n, d, I("check", 20) if on else "", h=64)
    return sheet("화자", row(field("이름으로 검색", id="sp"), 0) + col(sub("이 장의 화자") + r("하늬", "견습 항해사", True) + r("무진", "「여름별」의 선장")) + col(sub("다른 인물") + r("라온", "밀수선 선장") + r("미르", "안개 속의 목소리")) + quiet("새 인물", "plus", edge="left"), c_write())
def c_direct(): return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Overview") + body(col(lines(2), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24, mode="지침"))
def c_insert():
    here = line("여기에 추가", x=True)
    return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Overview") + body(col(lines(2, 6) + here + lines(6), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24, mode="지침"))
def c_readonly(): return c_read("lock", "새 버전에서 만든 파일 · 읽기 전용", "자세히")
# 위키
BLK = [("text", "텍스트"), ("text", "제목 1"), ("text", "제목 2"), ("quote", "인용"), ("call", "콜아웃"), ("image", "이미지"), ("board", "관계도"), ("drop", "색상")]
def c_blockadd():
    g = '<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px">' + "".join(btn(I(i, 22) + f'<span style="font-size: 13px; line-height: 18px">{t}</span>', "height: 80px; border-radius: 16px; background: var(--fill); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px") for i, t in BLK) + "</div>"
    return sheet("블록 추가", g, c_wiki())
def menu(xs, st):
    """xs = (아이콘, 글, 색, 체크). None이면 구분선"""
    m = "".join(SEPR if q is None else (lambda i, t, c, k: btn(I(i, 20, c) + f'<span style="flex: 1 1 0">{t}</span>' + (I("check", 20) if k else ""), f"display: flex; align-items: center; gap: 12px; min-height: 48px; padding: 0 20px; width: 100%; box-sizing: border-box; font-size: 15px; {'color: var(--danger)' if c == 'danger' else ''}"))(*q) for q in xs)
    return f'<div role="menu" style="position: absolute; {st} width: 240px; background: var(--menu); border-radius: 24px; padding: 8px 0; box-shadow: 0 4px 24px #0000002e">{m}</div>'
def c_turn(): return c_wiki(over(box(para(INTRO), "background: var(--fill); border-radius: 16px; padding: 8px 12px; margin: -8px -12px"), menu([("text", "텍스트", "sub", 1), ("text", "제목 1", "sub", 0), ("text", "제목 2", "sub", 0), ("quote", "인용", "sub", 0), ("call", "콜아웃", "sub", 0)], ""), 0, True))
def quote(t, who="", st=""): return row('<span style="width: 3px; align-self: stretch; border-radius: 2px; background: var(--on); flex: none"></span>' + col(para(t) + (sub(who) if who else ""), 2), 12, st)
def c_turnquote():
    m = menu([("text", "텍스트", "sub", 0), ("text", "제목 1", "sub", 0), ("text", "제목 2", "sub", 0), ("quote", "인용", "sub", 1), ("call", "콜아웃", "sub", 0), None, ("plus", "출처 추가", "sub", 0)], "")
    return main(cbar("하늬", acts(pin=""), "cover/WikiList") + body(col(h2("소개") + para(INTRO)) + over(quote("등불을 낮춰. 안개가 듣는다.", st="background: var(--fill); border-radius: 16px; padding: 8px 12px; margin: -8px -12px"), m, 0, True) + col(adds()), 24, 16, go="down"))
def c_pagemenu(): return c_wiki().replace('aria-label="더 보기"', 'aria-label="더 보기" data-anchor') + menu([("board", "관계도에서 보기", "sub", 0), ("image", "프로필 변경", "sub", 0), ("swap", "페이지 종류 변경", "sub", 0), ("book", "보관함으로 이동", "sub", 0), ("trash", "삭제", "danger", 0)], "right: 12px; top: 64px;")
def c_locked(): return main(cbar("", acts("", "lock", False), "cover/WikiList") + body(person() + props() + col(h2("소개") + para(INTRO)) + col(h2("관계", st="min-height: 48px") + rels(False)) + col(h2("백링크") + seen()), 24, 12))
def c_wikiempty(): return main(cbar("", icon("more", "더 보기"), "cover/Overview") + body(h1("인물") + '<div style="flex: 1 1 0"></div>' + col(h1("인물 없음", 22) + para("이름만 적어도 원고의 화자로 사용 가능", "color: var(--sub)"), 8) + primary("새 인물", "plus", href="cover/NewDoc"), 24, 24, "padding-bottom: 32px"))
def c_newwiki():
    ghost = lambda t: f'<p style="margin: 0; font-size: 17px; line-height: 28px; color: var(--sub)">{t}</p>'
    return main(cbar("", acts(can=False), "cover/WikiList") + body(row(face("소라", 48) + col(h1("소라") + sub("인물"), 0), 16) + col(prop("역할", f'<span style="color: var(--sub)">비어 있음</span>') + prop("소속", f'<span style="color: var(--sub)">비어 있음</span>') + quiet("속성 추가", "plus", edge="left")) + ghost("내용 입력") + row(second("소개", "text") + second("이미지", "image") + second("관계", "link"), 8), 24, 12))
# 관계도
def c_connect():
    pts = {"무진": (108, 230, "선장", ""), "하늬": (238, 370, "견습 항해사", ""), "라온": (367, 230, "밀수선 선장", "")}
    b = main(gbar() + '<div style="position: absolute; left: 12px; right: 12px; top: 64px; bottom: 12px; border-radius: 28px; background: var(--side)"></div>' + nodes(475, 751, pts, [("무진", "하늬", "스승"), ("하늬", "라온", "")]))
    return b + scrim(col(h1("하늬와 라온의 관계", 22) + relform("하늬", "라온") + primary("연결", st="width: 100%; box-sizing: border-box"), 16), None, "하늬와 라온의 관계")
def relform(a, b, val="", way=2, id="rel"):
    """관계 이름 · 쓰던 이름 · 방향. 잇기와 관계 편집이 함께 쓴다. 쓰던 이름은 여섯까지 한 줄로, 넘치면 옆으로 넘긴다."""
    used = row("".join(chip(t).replace(' aria-pressed="false"', "") for t in ("스승", "옛 친구", "고향", "쫓는 목소리")), 8)
    return col(row(field("관계 이름 (선택)", val, True, id), 0) + used, 8) + row("".join(chip(t, i == way) for i, t in enumerate((f"{a} → {b}", f"{b} → {a}", "서로"))), 8)
def c_reledit():
    act = row(quiet("페이지 보기", edge="left", href="cover/Wiki") + '<span style="flex: 1 1 0"></span>' + quiet("연결 끊기", st="color: var(--danger)", edge="right", href="cover/AskEdge"), 0)
    return c_wiki() + scrim(col(h1("하늬와 무진의 관계", 22) + relform("하늬", "무진", "스승", 1, "rel3") + col(primary("변경", st="width: 100%; box-sizing: border-box") + act, 8), 16), None, "하늬와 무진의 관계")
def c_graphlist(): return main(gbar(ls=("board", "관계도로 보기", "cover/Nodes")) + body(col("".join(item(row(face(a, 32) + I("swap" if t in TWOWAY else "fwd", 16, "sub") + (face(b, 32) if b in WHO else '<span style="width: 32px; height: 32px; border-radius: 16px; background: var(--fill); display: flex; align-items: center; justify-content: center; flex: none">' + I("pin", 20, "sub") + "</span>"), 4), f"{a} · {b}", t, h=64) for a, b, t in EDGES)), 24, 12))
def c_graphempty(): return main(gbar(can=False) + body('<div style="flex: 1 1 0"></div>' + col(h1("빈 관계도", 22) + para("페이지를 놓고 선으로 잇기", "color: var(--sub)"), 8) + col(primary("페이지로 시작", "book") + second("위키로 이동", "right"), 8), 24, 24, "padding-bottom: 32px"))
# 타임라인
def c_event(): return main(cbar("", acts(can=False), "cover/Timeline") + body(evdoc() + col(h2("하위 사건") + item(I("time", 20, "sub"), "여름별 출항", "", "318년경", h=64)), 24, 16))
def c_newevent():
    lab = lambda t, f: col(f'<span style="font-size: 15px; font-weight: 600">{t}</span>' + row(f, 8), 8)
    return c_time() + scrim(col(h1("새 사건", 22) + lab("이름", field("이름", "등대선 충돌", True, "ev")) + lab("연도", field("예: 320", "320", id="yr") + chip("정확히", True) + chip("~경")) + lab("상위 사건 (선택)", pickbox("고르지 않음", "sub")) + primary("만들기", st="width: 100%; box-sizing: border-box"), 16), None, "새 사건")
# 메모
def c_memo(): return main(cbar("", acts(pin="tack"), "cover/Notes") + body(col(h1("등대선은 왜 이름이 계절일까") + when("오늘 고침"), 4) + para("여름별, 겨울섬, 늦봄. 조합이 배를 띄운 달에서 따온 것이라면, 이름이 없는 배는 언제 떠났을까.") + para("2장에서 라온이 먼저 묻게 하기."), 24, 16))
def c_memosend(): return sheet("프로젝트로 보내기", col(sub("프로젝트") + row(chip("유리등 항로", True) + chip("겨울 우편국"), 8), 8) + col(sub("페이지 종류") + '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">' + "".join(chip(t, t == "용어", "text-align: center") for t in ("인물", "장소", "세력", "용어", "사건")) + "</div>", 8) + primary("보내기", st="width: 100%; box-sizing: border-box"), c_memo(), "메모는 그대로 남음")
def c_memoempty(): return main(cbar("", icon("more", "더 보기"), menu=True) + body(h1("메모") + '<div style="flex: 1 1 0"></div>' + col(h1("메모 없음", 22) + para("첫 줄이 제목 · 다른 앱에서 공유한 글도 여기에", "color: var(--sub)"), 8), 24, 12, "padding-bottom: 24px") + foot(row(field("메모 추가", id="m0") + sendb("", "메모 저장"), 8)))
# 검색 · 새 페이지
def c_searchstart(): return main(cbar("검색", "", "cover/Overview") + body(srch("", id="q0") + col(h2("최근 페이지") + item(face("하늬", 32), "하늬", "인물", "", "cover/Wiki", 64) + item(I("pen", 20, "sub"), "1장 · 첫 번째 등", "원고", "", "cover/Write", 64) + item(I("pin", 20, "sub"), "안개해", "장소", h=64)), 24, 20))
def c_searchnone(): return main(cbar("검색", "", "cover/Overview") + body(srch("등대지기", id="q1") + col(col(h1("결과 없음", 22) + para("유리등 항로 · 메모에서 찾음", "color: var(--sub)"), 8) + col(second(ALL) + second("「등대지기」 페이지 만들기", "plus"), 8, "align-items: flex-start"), 24), 24, 20))
def o_new():
    k = row("".join(chip(t, t == "인물") for t in ("장", "인물", "장소", "세력", "용어", "사건")), 8)
    lab = lambda t, f: col(f'<span style="font-size: 15px; font-weight: 600">{t}</span>' + row(f, 0), 8)
    return o_overview() + '<div style="position: absolute; inset: 0; background: #00000066"></div><section role="dialog" aria-label="새 페이지" style="position: absolute; left: 196px; top: 148px; width: 540px; box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px">' + col(row(h1("새 페이지", 22) + box(icon("x", "닫기"), "margin: 0 -14px 0 auto"), 0) + k + lab("이름", field("이름", "소라", True, "nm2")) + lab("한 줄 설명 (선택)", field("예: 북항의 등지기", id="ds2")) + primary("만들기", st="align-self: flex-end"), 16) + "</section>"
# 설정
def c_font():
    o = "".join(item("", a, b, I("check", 20) if i == 0 else "", h=64) for i, (a, b) in enumerate((("기본", "프리텐다드"), ("세리프", "본문만 본명조"), ("고딕", "나눔고딕"))))
    return main(cbar("글꼴", "", "cover/Settings") + body(col(scene("선실 복도.", True) + say("하늬", "이건… 제 발자국이 아니에요."), 12, "background: var(--fill); border-radius: 24px; padding: 20px") + col(h2("글꼴") + o), 24, 20))
def c_theme():
    d = lambda *c: row("".join(f'<span style="width: 20px; height: 20px; border-radius: 50%; background: {x}; box-shadow: inset 0 0 0 1px var(--edge)"></span>' for x in c), 4)
    return main(cbar("테마", "", "cover/Settings") + body(col(h2("밝기") + row("".join(chip(t, i == 0, "flex: 1 1 0; text-align: center") for i, t in enumerate(("기기 설정", "밝게", "어둡게"))), 8), 8) + col(h2("테마") + item(d("#202020", "#4B3AA6", "#76685A"), "탐정", "기본", I("check", 20), h=64) + item(d("#202020", "#646464", "#BBBBBB"), "먹", "흑백만", h=64) + item(d("#031C35", "#3A4A8C", "#BBBBBB"), "시빌라이트 네이비", "", h=64)) + quiet("테마 가져오기", "file", edge="left"), 24, 20))
def c_trash(on=False):
    def r(i, a, b, on=False):   # 줄 = 메뉴(복원 · 영구 삭제), 오른쪽 글자 버튼 = 바로 복원
        z = btn(I(i, 20, "sub") + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{a}</span>' + sub(b), 0, "flex: 1 1 0; min-width: 0"), f"width: 100%; min-height: 64px; box-sizing: border-box; padding: 0 12px; border-radius: 16px; display: flex; align-items: center; gap: 12px", f"{a} 메뉴")
        x = row(box(z, "flex: 1 1 0; min-width: 0") + quiet("복원", st="font-weight: 600; color: var(--on); margin-right: -8px", href="cover/AskBack", label=f"{a} 복원"), 0, "min-height: 64px; margin: 0 -12px; border-radius: 16px" + ("; background: var(--fill)" if on else ""))
        return over(x, menu([("undo", "복원", "sub", 0), None, ("trash", "영구 삭제", "danger", 0)], ""), 0, True) if on else x
    return main(cbar("휴지통", icon("more", "더 보기"), "cover/Settings") + body(para("30일 뒤 영구 삭제", "font-size: 15px; line-height: 24px; color: var(--sub)") + col(r("user", "겨울섬의 선장", "인물 · 28일 남음", on) + r("pen", "대사 「거기 누구야」", "1장 · 12일 남음")), 24, 12))
def c_forever(): return asked(c_trash(), "「겨울섬의 선장」 영구 삭제", "복원 불가", "영구 삭제", back="cover/Trash")
