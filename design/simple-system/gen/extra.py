"""기능마다 더 필요한 화면과 상태."""
from lib import *; from screens import *
import spec
def sheet(title, inner, base): return base + scrim(col(row(h1(title, 22), 0) + inner, 12), None, title)
def foot(inner): return f'<div style="flex: none; padding: 16px 24px">{inner}</div>'
# 원고
def c_chapters(): return main(cbar("", icon("search", "검색", href="cover/Search") + icon("more", "더 보기"), "cover/Overview") + body(h1("원고") + col("".join(item("", a, b, c, "cover/Write" if i == 0 else None, 64) for i, (a, b, c) in enumerate(CHAP))) + quiet("새 장", "plus", edge="left"), 24, 12))
def c_speaker():
    r = lambda n, d, on=False: item(face(n, 40, on), n, d, I("check", 20) if on else "", h=64)
    return sheet("화자", row(field("이름으로 검색", id="sp"), 0) + col(sub("이 장의 화자") + r("하늬", "견습 항해사", True) + r("무진", "「여름별」의 선장")) + col(sub("다른 인물") + r("라온", "밀수선 선장") + r("미르", "안개 속의 목소리")) + quiet("새 인물", "plus", edge="left"), c_write())
def c_direct(): return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Overview") + body(col(lines(2), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24, mode="지침"))
def c_insert():
    here = row(f'<span style="flex: 1 1 0; height: 2px; border-radius: 1px; background: var(--accent)"></span><span style="font-size: 13px; color: var(--accent); font-weight: 600">여기에 추가</span><span style="flex: 1 1 0; height: 2px; border-radius: 1px; background: var(--accent)"></span>', 8)
    return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Overview") + body(col(lines(2, 6) + here + lines(6), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24, mode="지침"))
def c_readonly(): return main(cbar("1장 · 첫 번째 등", icon("more", "더 보기"), "cover/Overview") + banner("lock", "새 버전에서 만든 파일 · 읽기 전용", "자세히") + body(col(lines(2), 16), 24, st="padding-top: 20px"))
# 위키
BLK = [("text", "텍스트"), ("text", "제목 1"), ("text", "제목 2"), ("quote", "인용"), ("call", "콜아웃"), ("image", "이미지"), ("board", "관계도"), ("drop", "색상")]
def c_blockadd():
    g = '<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px">' + "".join(btn(I(i, 22) + f'<span style="font-size: 13px; line-height: 18px">{t}</span>', "height: 80px; border-radius: 16px; background: var(--fill); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px") for i, t in BLK) + "</div>"
    return sheet("블록 추가", g, c_wiki())
def menu(xs, st):
    m = "".join(btn(I(i, 20, c) + f'<span style="flex: 1 1 0">{t}</span>' + (I("check", 20) if k else ""), f"display: flex; align-items: center; gap: 12px; height: 48px; padding: 0 20px; width: 100%; box-sizing: border-box; font-size: 15px; {'color: var(--danger)' if c == 'danger' else ''}") for i, t, c, k in xs)
    return f'<div role="menu" style="position: absolute; {st} width: 240px; background: var(--menu); border-radius: 24px; padding: 8px 0; box-shadow: 0 4px 24px #0000002e">{m}</div>'
def c_turn(): return c_wiki() + menu([("text", "텍스트", "sub", 1), ("text", "제목 1", "sub", 0), ("text", "제목 2", "sub", 0), ("quote", "인용", "sub", 0), ("call", "콜아웃", "sub", 0)], "left: 24px; top: 406px;")
def c_pagemenu(): return c_wiki() + menu([("board", "관계도에서 보기", "sub", 0), ("image", "프로필 변경", "sub", 0), ("swap", "페이지 종류 변경", "sub", 0), ("book", "보관함으로 이동", "sub", 0), ("trash", "삭제", "danger", 0)], "right: 12px; top: 64px;")
def c_locked(): return main(cbar("", icon("lock", "페이지 잠금 해제") + icon("more", "더 보기"), "cover/WikiList") + body(person() + props() + col(h2("소개") + para(INTRO)) + col(h2("관계") + rels()) + col(h2("백링크") + seen()), 24, 12))
def c_wikiempty(): return main(cbar("", icon("more", "더 보기"), "cover/Overview") + body(h1("인물") + '<div style="flex: 1 1 0"></div>' + col(h1("인물 없음", 22) + para("이름만 적어도 원고의 화자로 사용 가능", "color: var(--sub)"), 8) + primary("새 인물", "plus", href="cover/NewDoc"), 24, 24, "padding-bottom: 32px"))
def c_newwiki():
    ghost = lambda t: f'<p style="margin: 0; font-size: 17px; line-height: 28px; color: var(--sub)">{t}</p>'
    return main(cbar("", saved() + icon("open", "페이지 잠금") + icon("more", "더 보기"), "cover/WikiList") + body(row(face("소라", 48) + col(h1("소라") + sub("인물"), 0), 16) + col(prop("역할", f'<span style="color: var(--sub)">비어 있음</span>') + prop("소속", f'<span style="color: var(--sub)">비어 있음</span>') + quiet("속성 추가", "plus", edge="left")) + ghost("내용 입력") + row(second("소개", "text") + second("이미지", "image") + second("관계", "link"), 8), 24, 12))
# 관계도
def c_connect():
    pts = {"무진": (108, 230, "선장", ""), "하늬": (238, 370, "견습 항해사", ""), "라온": (367, 230, "밀수선 선장", "")}
    b = main(cbar("관계도", icon("more", "더 보기"), menu=True) + '<div style="position: absolute; left: 12px; right: 12px; top: 64px; bottom: 12px; border-radius: 28px; background: var(--side)"></div>' + nodes(475, 751, pts, [("무진", "하늬", "스승"), ("하늬", "라온", "")]))
    return b + scrim(col(h1("하늬와 라온의 관계", 22) + row(field("관계 이름", "옛 친구", True, "rel"), 0) + row(sub("하늬") + I("right", 18, "sub") + sub("라온") + quiet("방향 전환", "swap", "margin-left: auto", edge="right"), 8) + primary("연결", st="width: 100%; box-sizing: border-box"), 16), None, "관계")
def c_graphlist(): return main(cbar("관계도", icon("board", "관계도로 보기", href="cover/Nodes") + icon("more", "더 보기"), menu=True) + body(col("".join(item(row(face(a, 32) + I("right", 16, "sub") + (face(b, 32) if b in WHO else '<span style="width: 32px; height: 32px; border-radius: 16px; background: var(--fill); display: flex; align-items: center; justify-content: center; flex: none">' + I("pin", 20, "sub") + "</span>"), 4), f"{a} · {b}", t, h=64) for a, b, t in EDGES)), 24, 12))
def c_graphempty(): return main(cbar("관계도", icon("more", "더 보기"), menu=True) + body('<div style="flex: 1 1 0"></div>' + col(h1("빈 관계도", 22) + para("페이지를 놓고 선으로 잇기", "color: var(--sub)"), 8) + col(primary("페이지로 시작", "book") + second("위키로 이동", "right"), 8), 24, 24, "padding-bottom: 32px"))
# 타임라인
def c_event(): return main(cbar("", saved() + icon("open", "페이지 잠금") + icon("more", "더 보기"), "cover/Timeline") + body(evdoc() + col(h2("하위 사건") + item(I("time", 20, "sub"), "여름별 출항", "", "318년경", h=64)), 24, 16))
def c_newevent():
    lab = lambda t, f: col(f'<span style="font-size: 15px; font-weight: 600">{t}</span>' + row(f, 8), 8)
    return c_time() + scrim(col(h1("새 사건", 22) + lab("이름", field("이름", "등대선 충돌", True, "ev")) + lab("연도", field("예: 320", "320", id="yr") + chip("정확히", True) + chip("~경")) + lab("상위 사건 (선택)", btn('<span style="flex: 1 1 0; color: var(--sub)">선택 안 함</span>' + I("down", 20, "sub"), "width: 100%; height: 48px; border: 1px solid var(--edge); border-radius: 24px; padding: 0 16px 0 20px; display: flex; align-items: center; font-size: 17px; box-sizing: border-box")) + primary("만들기", st="width: 100%; box-sizing: border-box"), 16), None, "새 사건")
# 메모
def c_memo(): return main(cbar("", saved() + icon("tack", "상단에 고정") + icon("more", "더 보기"), "cover/Notes") + body(h1("등대선은 왜 이름이 계절일까") + para("여름별, 겨울섬, 늦봄. 조합이 배를 띄운 달에서 따온 것이라면, 이름이 없는 배는 언제 떠났을까.") + para("2장에서 라온이 먼저 묻게 하기.") + second("프로젝트로 보내기", "right", "align-self: flex-start"), 24, 16))
def c_memosend(): return sheet("프로젝트로 보내기", col(sub("프로젝트") + row(chip("유리등 항로", True) + chip("겨울 우편국"), 8), 8) + col(sub("페이지 종류") + '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">' + "".join(chip(t, t == "용어", "text-align: center") for t in ("인물", "장소", "세력", "용어", "사건")) + "</div>", 8) + primary("보내기", st="width: 100%; box-sizing: border-box"), c_memo())
def c_memoempty(): return main(cbar("", icon("more", "더 보기"), menu=True) + body(h1("메모") + '<div style="flex: 1 1 0"></div>' + col(h1("메모 없음", 22) + para("첫 줄이 제목 · 다른 앱에서 공유한 글도 여기에", "color: var(--sub)"), 8), 24, 12, "padding-bottom: 24px") + foot(row(field("메모 추가", id="m0") + icon("send", "메모 저장", st="background: var(--on); color: var(--inv)"), 8)))
# 검색 · 새 페이지
def c_searchstart(): return main(cbar("검색", "", "cover/Overview") + body(row(field("제목과 본문 검색", "", True, "q0"), 0) + col(h2("최근 페이지") + item(face("하늬", 32), "하늬", "인물", "", "cover/Wiki", 64) + item(I("pen", 20, "sub"), "1장 · 첫 번째 등", "원고", "", "cover/Write", 64) + item(I("pin", 20, "sub"), "안개해", "장소", h=64)), 24, 20))
def c_searchnone(): return main(cbar("검색", "", "cover/Overview") + body(row(field("제목과 본문 검색", "등대지기", True, "q1"), 0) + col(h1("결과 없음", 22) + para("제목과 본문 어디에도 「등대지기」 없음", "color: var(--sub)"), 8) + second("「등대지기」 페이지 만들기", "plus", "align-self: flex-start"), 24, 20))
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
def c_weblink(): return main(cbar("웹 연결", "", "cover/Settings") + body(col(h1("컴퓨터에서 이어서 쓰기", 22) + para("컴퓨터 브라우저의 QR로 연결 · 서버에 글 저장 안 함", "color: var(--sub)"), 8) + col("".join(row(f'<span style="width: 32px; height: 32px; border-radius: 50%; background: var(--fill); display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 600; flex: none">{i+1}</span><span>{t}</span>', 12, "min-height: 48px") for i, t in enumerate(("컴퓨터에서 웹 버전 열기", "아래 버튼으로 QR 스캔", "브라우저 이름 확인 후 연결")))) + primary("QR 스캔"), 24, 24))
def c_webon(): return main(cbar("웹 연결", "", "cover/Settings") + body(col(I("web", 28, "sub") + h1("연결됨", 22) + para("크롬 · 맥에서 「유리등 항로」 편집 중", "color: var(--sub)"), 8) + col(primary("읽기 전용으로 보기") + second("연결 끊기"), 8), 24, 24))
def c_trash():
    r = lambda i, a, b: row(I(i, 20, "sub") + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{a}</span>' + sub(b), 0, "flex: 1 1 0; min-width: 0") + quiet("복원", st="font-weight: 600; color: var(--on)", edge="right", label=f"{a} 복원"), 12, "min-height: 64px")
    return main(cbar("휴지통", icon("more", "더 보기"), "cover/Settings") + body(para("30일 뒤 영구 삭제", "font-size: 15px; line-height: 24px; color: var(--sub)") + col(r("user", "겨울섬의 선장", "인물 · 28일 남음") + r("pen", "대사 「거기 누구야」", "1장 · 12일 남음")), 24, 12))
def c_forever(): return c_trash() + '<div style="position: absolute; inset: 0; background: #00000066"></div>' + dialog("「겨울섬의 선장」 영구 삭제", "복원 불가", "영구 삭제", "position: absolute; left: 32px; right: 32px; top: 272px; ")
