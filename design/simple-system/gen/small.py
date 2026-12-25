"""20 다듬기: 자주 걸리던 작은 자리를 고친 것. 줄마다 「앞 | 뒤」를 같은 크기로 나란히 둔다.
「뒤」는 본래 화면이 쓰는 부품을 그대로 부르고, 「앞」은 고치기 전 모습을 이 파일 안에 얼려 둔다(부품이 바뀌어도 따라 바뀌지 않게)."""
from lib import *; import screens as s, extra as x, more as m, flow as fl, home as hm
from spec import doc
from anim import foot
P15 = "font-size: 15px; line-height: 24px; "
# ── 틀 ───────────────────────────────────────────────────
def pane(k, inner, flush=False, h=0):
    lab = f'<span style="font-size: 13px; line-height: 18px; font-weight: 600; color: var(--{"on" if k == "뒤" else "sub"})">{k}</span>'
    return col(lab + box(inner, f"position: relative; flex: 1 1 auto; box-sizing: border-box; min-height: {h}px; border-radius: 24px; background: var(--bg); box-shadow: 0 0 0 1px var(--line); overflow: hidden; display: flex; flex-direction: column; " + ("" if flush else "padding: 24px; ")), 8)
def pair(title, gain, a, b, flush=False, h=0):
    """제목 · 덜 걸리는 것 한 줄 · 앞 | 뒤"""
    t = col(f'<h2 style="margin: 0; font-size: 17px; line-height: 24px; font-weight: 700">{title}</h2>' + sub(gain, "font-size: 14px; line-height: 22px"), 2)
    return col(t + f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">{pane("앞", a, flush, h)}{pane("뒤", b, flush, h)}</div>', 12)
def pad24(inner, st=""): return box(inner, f"padding: 24px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px; {st}")
def lab(t, f): return col(f'<span style="font-size: 15px; font-weight: 600">{t}</span>' + row(f, 0), 8)
FILL = '<div style="flex: 1 1 0"></div>'
W100 = fl.W100

# ── 각주 ─────────────────────────────────────────────────
def osup(n): return f'<sup style="font-size: 13px; line-height: 0; color: var(--link); font-weight: 600; margin-left: 4px">{n}</sup>'
def ointro(): return para(f"등대선 「여름별」{osup(1)}의 막내. 안개 속에서 들리는 목소리{osup(2)}에 가장 먼저 대답하고 싶어 한다.")
def note():
    T1, T2 = (t for _, t in m.FN)
    read = pair("각주 읽기", "화면이 어두워지지 않음 · 누른 번호 바로 아래에 뜨고, 다른 번호를 누르면 그리로 옮겨 감",
        pad24(ointro()) + s.scrim(col(row(h1("각주 1", 22) + FILL + quiet("편집", "pen", edge="right"), 0) + para(T1), 8), None, "각주 1"), pad24(m.noted(-12, 320)), True, 256)
    o = lambda a, c: para(f"두 번째 부름{a}은 라온만 듣는다. 「여름별」{c}의 기록에는 없다.")
    num = pair("각주 번호", "번호가 앞 글자에 붙음 · 나란한 두 번호는 쉼표로 가름", o(osup(1) + osup(2), osup(3)), o(SUP(1, 2), SUP(3)))
    area = f'<div role="textbox" aria-label="각주 1" style="{P15}min-height: 72px; box-sizing: border-box; border: 2px solid var(--accent); border-radius: 24px; padding: 12px 20px">{T1}{s.CARET}</div>'
    edit = pair("각주 적기", "각주를 단 문장을 보며 적기 · 삭제가 편집 버튼 자리에 들어서지 않음",
        pad24(ointro()) + s.scrim(col(row(h1("각주 1", 22) + FILL + quiet("삭제", "trash", "color: var(--danger)", edge="right"), 0) + area + primary("완료", st=W100), 12), None, "각주 1 편집"),
        pad24(m.intro_fn(1)) + FILL + box(m.fnbar("1", T1), "box-shadow: 0 -1px 0 var(--line)"), True, 312)
    r = lambda n, t, e="": btn(f'<span style="width: 20px; flex: none; {P15}color: var(--link); font-weight: 600">{n}</span><span style="{P15}flex: 1 1 0; min-width: 0">{t}</span>' + (sub(e, "line-height: 24px; flex: none") if e else ""), "display: flex; gap: 12px; padding: 12px; margin: 0 -12px; border-radius: 16px; min-height: 48px; box-sizing: border-box; width: calc(100% + 24px)")
    ls = pair("각주 목록", "번호는 본문의 그 자리로, 글은 바로 고치기 · 본문에 없는 각주는 번호 없이 맨 끝에", col(h2("각주") + "".join(r(*f) for f in (*m.FN, ("3", "늦봄호는 조합의 명부에 없다.", "본문에 없음")))), col(h2("각주") + m.fnrows(True)))
    return doc("각주", "읽기 · 적기 · 찾아가기 · 오른쪽 시안에서 눌러 보기", read, num, edit, ls)

# ── 위키 페이지 ──────────────────────────────────────────
def page_():
    bars = lambda a, b: col(a + b, 0)
    more = icon("more", "더 보기")
    top = pair("되돌리기의 자리", "이름이 막대에 떠도, 되돌릴 것이 없어도 같은 자리 · 잠금을 누르려다 되돌리는 일 없음",
        bars(s.cbar("", s.saved() + icon("undo", "되돌리기") + icon("open", "페이지 잠금") + more), s.cbar("하늬", s.saved() + icon("undo", "되돌리기") + more)), bars(s.cbar("", s.acts()), s.cbar("하늬", s.acts(pin="", can=False))), True)
    ghost = col(h2("소개") + para(s.INTRO))
    add = pair("본문 아래의 추가", "새 블록이 생기는 자리에 버튼 · 빈 「관계」 묶음 없음",
        ghost + box("", "height: 20px") + h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + box("", "height: 12px") + col(h2("백링크") + s.seen()) + box(quiet("블록 추가", "plus", edge="left"), "margin-top: 8px"),
        ghost + s.adds(True) + box("", "height: 12px") + col(h2("백링크") + s.seen()))
    Q = x.quote("등불을 낮춰. 안개가 듣는다.", st="background: var(--fill); border-radius: 16px; padding: 8px 12px; margin: -8px -12px")
    mq = lambda *z: s.over(Q, x.menu([("text", "텍스트", "sub", 0), ("quote", "인용", "sub", 1), ("call", "콜아웃", "sub", 0), *z], ""), 0, True)
    src = pair("인용의 출처", "쓰던 자리의 「전환」에서 바로 · 꾹 누르기를 몰라도 닿음", mq(), mq(None, ("plus", "출처 추가", "sub", 0)), False, 320)
    emp = '<span style="color: var(--sub)">비어 있음</span>'
    prop = pair("속성", "고를 페이지가 없으면 소속 줄도 없음 · 링크 속성은 이름을 고르면 바로 페이지 고르기",
        col(s.prop("역할", "견습 항해사") + s.prop("소속", emp) + sub("누르면 「고를 페이지 없음」뿐인 메뉴", "padding: 4px 0 12px") + s.prop("고향", emp) + sub("이름을 고르면 빈 글 칸", "padding: 4px 0 0")),
        col(s.prop("역할", "견습 항해사") + s.prop("고향", lk("북항")) + sub("이름을 고르면 페이지 고르기 · 닫으면 빈 글 칸", "padding: 4px 0 0")))
    ch = '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">' + "".join(s.chip(t, t == "용어", "text-align: center") for t in ("인물", "장소", "세력", "용어", "사건")) + "</div>"
    keep = para("본문, 속성, 관계, 링크는 그대로 · 원고의 화자로 쓴 대사도 유지", P15 + "color: var(--sub)")
    typ = pair("페이지 종류 변경", "빠지는 값을 누르기 전에 · 종류를 바꿔 골라도 버튼이 밀리지 않음", col(ch + keep + primary("용어로 변경", st=W100), 12), col(ch + col(para("소속 「등불조합」 빠짐", P15) + keep, 0, "min-height: 72px") + primary("용어로 변경", st=W100), 12))
    full = lambda ic, end: col(row(s.person(22, 48) + end, 0) + sub("관계도에서 고른 카드") + row(quiet("열기", ic, "color: var(--on)") + quiet("연결", "link", "color: var(--on)") + more, 0, "align-self: flex-start; background: var(--menu); border-radius: 28px; padding: 4px; box-shadow: 0 2px 12px #0000002e"), 12)
    peek = pair("전체 페이지와 사이드 보기", "크게 여는 길이 사이드 보기에 보임 · 같은 그림은 늘 같은 일", full("full", ""), full("panel", box(icon("full", "전체 페이지", 20), "margin: 0 -14px 0 auto")))
    return doc("위키 페이지", "막대 · 추가 · 인용 · 속성 · 종류", top, add, src, prop, typ, peek)

# ── 관계와 관계도 ────────────────────────────────────────
def edge():
    PINF = '<span style="width: 32px; height: 32px; border-radius: 16px; background: var(--fill); display: flex; align-items: center; justify-content: center; flex: none">' + I("pin", 20, "sub") + "</span>"
    ls = lambda ic: "".join(item(row(face(a, 32) + I(ic(t), 16, "sub") + (face(b, 32) if b in WHO else PINF), 4), f"{a} · {b}", t, h=64, last=i == 1) for i, (a, b, t) in enumerate(s.EDGES[:2]))
    olds = "".join(item(face(n, 32), n, "", r, h=56, last=i == 1) for i, (n, r) in enumerate((("무진", "스승"), ("라온", "옛 친구"))))
    who = pair("관계 줄", "누가 누구의 스승인지 보임 · 이름을 누르면 관계 편집, 서로인 관계에는 한쪽 화살표 없음",
        col(h2("하늬의 관계") + olds) + box("", "height: 20px") + col(h2("관계도 · 리스트") + ls(lambda t: "right")), col(h2("하늬의 관계") + s.rels()) + box("", "height: 20px") + col(h2("관계도 · 리스트") + ls(lambda t: "swap" if t in s.TWOWAY else "fwd")))
    way = lambda i: row("".join(s.chip(t, i == k) for k, t in enumerate(("하늬 → 라온", "라온 → 하늬", "서로"))), 8)
    con = pair("관계 잇기", "위키와 관계도가 같은 시트 · 쓰던 이름은 한 번에, 이름은 어디서나 선택, 늘 「서로」에서 시작",
        col(h1("하늬와 라온의 관계", 22) + row(s.field("관계 이름", "", True, "se1"), 0) + way(2) + primary("연결", st=W100) + sub("위키에서는 다른 시트 · 이름 필수, 한쪽 방향에서 시작"), 16), col(h1("하늬와 라온의 관계", 22) + x.relform("하늬", "라온", id="se2") + primary("연결", st=W100), 16))
    ln = '<span style="width: 20px; height: 2px; border-radius: 1px; background: var(--accent); flex: none"></span>'
    anc = lambda mn: s.over(row(face("무진", 32) + ln + '<span style="font-size: 13px; line-height: 20px; font-weight: 600; color: var(--accent)">스승</span>' + I("fwd", 20, "accent") + face("하늬", 32), 8, "align-self: flex-start"), mn, 0, True)
    turn = pair("선의 메뉴", "지금 방향에 체크 · 「서로」로도 돌아감", anc(x.menu([("pen", "이름 변경", "sub", 0), ("swap", "방향 전환", "sub", 0), ("x", "연결 끊기", "danger", 0)], "")),
        anc(x.menu([("pen", "이름 변경", "sub", 0), None, ("fwd", "무진 → 하늬", "sub", 1), ("back", "하늬 → 무진", "sub", 0), ("swap", "서로", "sub", 0), None, ("x", "연결 끊기", "danger", 0)], "")), False, 392)
    top = pair("관계도의 위 막대", "접은 화면에서도 옮긴 카드를 되돌림 · 화면에 맞추기는 더 보기의 첫 줄, 판을 두 번 눌러도 됨", s.cbar("관계도", icon("fit", "화면에 맞추기") + icon("word", "리스트로 보기") + icon("more", "더 보기"), menu=True), s.gbar(ls=("word", "리스트로 보기", None)), True)
    return doc("관계와 관계도", "방향 · 잇기 · 선 · 되돌리기", who, con, turn, top)

# ── 원고 ─────────────────────────────────────────────────
def ocomp(mode="대사", people=("하늬", "무진"), more=0):
    """고치기 전의 입력 막대: 지침에서는 얼굴 자리에 클립, 대사에는 클립 없음."""
    B48 = "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none"
    n = f'<span style="width: 36px; height: 36px; border-radius: 50%; background: var(--fill); font-size: 13px; font-weight: 600; display: flex; align-items: center; justify-content: center">+{more}</span>'
    who = row("".join(btn(face(p, 36, i == 0), B48, f"화자 {p}") for i, p in enumerate(people)) + (btn(n, B48, "화자 전체 보기") if more else ""), 0, "margin: 0 -6px 0 auto; flex: none")
    head = s.modes(mode).replace("box-shadow: inset 0 -2px 0 var(--on)", "text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px")
    return f'<footer style="flex: none; padding: 4px 24px 16px">{row(head + (who if mode == "대사" else icon("clip", "페이지 링크", c="sub", st="margin: 0 -14px 0 auto")), 0)}{row(s.field("하늬의 대사" if mode == "대사" else mode) + s.sendb(""), 8)}</footer>'
def write():
    rule = '<div style="height: 1px; background: var(--line); flex: none"></div>'
    comp = pair("얼굴과 페이지 링크", "지침 뒤의 다음 화자까지 한 번 · 모드를 바꿔도 버튼이 자리를 바꾸지 않음", ocomp() + rule + ocomp("지침"), s.composer(24) + rule + s.composer(24, mode="지침"), True)
    many = pair("화자가 많을 때", "빈자리만큼 얼굴을 더 보임 · 목록에서 고른 두 사람이 끝의 두 자리에", ocomp(people=("하늬", "무진", "라온"), more=3), s.composer(24, people=("하늬", "무진", "라온", "미르"), more=2), True)
    K = fl.KIM; os = lambda n, t: s.say(n, t, full=K[n]).replace(f">{K[n][-2:]}</span>", ">김</span>", 1).replace("font-size: 13px; font-weight: 600; flex: none", "font-size: 14px; font-weight: 600; flex: none", 1)
    two = lambda f: col(f("하늬", "등을 켜 둘까요?") + f("무진", "아니. 어두운 편이 낫다."), 16)
    same = pair("첫 글자가 같은 화자", "색만 다르던 얼굴을 글자로 구분 · 한 장에 첫 글자가 겹치는 사람만", two(os), two(lambda n, t: s.say(n, t, full=K[n])))
    cont = lambda k: col(s.say("하늬", "이건… 제 발자국이 아니에요.") + s.over(s.more_say("제 발은 이것보다 작아요.", True), s.blockmenu(k), below=True), 16)
    voice = pair("이어진 대사의 화자", "얼굴이 없는 둘째 줄에서도 화자 변경 · 지우고 다시 쓸 일 없음", cont(False), cont(True), False, 448)
    L = lambda a, b: "".join(f() for f in s.LINES[a:b])
    # 셋은 한꺼번에 뜨지 않는다: 알약은 선이 화면 밖일 때만, 「추가됨」은 선 없이 맨 아래로 보냈을 때만
    ins = pair("추가할 자리", "그만두는 길이 선 끝의 × 로 보임", pad24(col(L(1, 3) + s.line("여기에 추가") + L(4, 5), 16)), pad24(col(L(1, 3) + s.line("여기에 추가", x=True) + L(4, 5), 16)), True)
    seen_ = lambda f: pad24(col(L(3, 5), 16), "padding-bottom: 84px") + f
    away = pair("추가할 자리가 화면 밖일 때", "다음 글이 어디로 들어가는지 보임 · 누르면 그 자리로, × 로 그만두기", seen_(""), seen_(s.floating("추가할 자리", "toup", "left: 24px; bottom: 12px; ", "추가할 자리 해제")), True)
    todn = '<button type="button" aria-label="맨 아래로" style="border: 0; color: inherit; cursor: pointer; padding: 0; margin: 0; position: absolute; right: 24px; bottom: 12px; width: 48px; height: 48px; border-radius: 24px; background: var(--menu); box-shadow: 0 2px 12px #0000002e; display: flex; align-items: center; justify-content: center">' + I("down", 22) + "</button>"
    sent = pair("위를 읽으며 보냈을 때", "읽던 자리 그대로 · 아래에 추가된 것을 4초 동안 알림", seen_(todn), seen_(s.floating("대사 추가됨", "todown", "right: 24px; bottom: 12px; ")), True)
    drop = pair("편집을 취소했을 때", "고친 글이 말없이 사라지지 않음 · 고친 것이 없으면 알림도 없음", FILL + ocomp(), pad24(s.toast("고친 글 버림", "되돌리기"), "padding: 12px 24px 8px") + s.composer(24), True)
    bar_ = f'<footer style="flex: none; padding: 16px 24px; display: flex; align-items: center; justify-content: space-between">' + row(icon("up", "위로", st="background: var(--fill)") + icon("down", "아래로", st="background: var(--fill)"), 8) + row(second("취소") + primary("여기로 옮기기"), 8) + "</footer>"
    mv = lambda a: pad24(col(a, 16)) + rule + bar_
    move = pair("먼 자리로 옮기기", "가려는 블록을 누르면 선이 그 곁으로 · 한 칸씩 여러 번 누르지 않음, 옮기는 중에 메뉴가 뜨지 않음",
        mv(L(1, 3) + s.line("여기로") + L(4, 5) + fl.CUR()), mv(s.line("여기로") + L(1, 3) + L(4, 5) + fl.CUR()), True)
    return doc("원고", "입력 막대 · 화자 · 추가할 자리 · 편집 · 옮기기", comp, many, same, voice, ins, away, sent, drop, move)

# ── 메모와 목록 ──────────────────────────────────────────
def memo():
    more = icon("more", "더 보기"); T = "등대선은 왜 이름이 계절일까"; B = para("여름별, 겨울섬, 늦봄. 조합이 배를 띄운 달에서 따온 것이라면, 이름이 없는 배는 언제 떠났을까.")
    note_ = pair("메모", "언제 적었는지, 어디로 보냈는지 보임 · 보내기는 더 보기 한 곳", pad24(h1(T, 22) + B + second("프로젝트로 보내기", "right", "align-self: flex-start")), pad24(col(h1(T, 22) + s.when("12월 21일 고침 · 「유리등 항로」로 보냄"), 4) + B), True)
    ft = lambda f, v: f'<footer style="flex: none; padding: 16px">{row(f + s.sendb(v, "메모 저장"), 8, "align-items: flex-end")}</footer>'
    area = f'<textarea aria-label="메모 추가" style="flex: 1 1 0; min-width: 0; height: 76px; box-sizing: border-box; border: 2px solid var(--accent); border-radius: 24px; background: var(--bg); color: var(--on); font: inherit; font-size: 17px; line-height: 28px; padding: 8px 20px; resize: none; display: block">{T}\n조합의 명부부터 찾기</textarea>'
    line_ = pair("메모 추가 막대", "Enter는 줄바꿈 · 첫 줄만 저장되는 일 없음, 저장은 버튼이나 Ctrl · ⌘ + Enter", FILL + ft(s.field("메모 추가", T, True, "sm1"), T), FILL + ft(area, T), True)
    P = "".join(item(hm.cover(a, c), a, d, b, h=64, last=i == 1) for i, (a, b, c, d) in enumerate(hm.PROJ[1:3]))
    plus = pair("새로 만들기의 자리", "목록이 길어도 위의 + 하나 · 목록 끝의 추가는 사람이 차례를 정하는 것에만",
        s.cbar("모든 프로젝트", icon("search", "검색") + more) + box(col(P) + quiet("새 프로젝트", "plus", edge="left"), "padding: 12px 24px 16px; display: flex; flex-direction: column; gap: 8px"), s.cbar("모든 프로젝트", icon("search", "검색") + icon("plus", "새 프로젝트") + more) + box(col(P), "padding: 12px 24px 16px"), True)
    hit = col(h2("원고") + item(I("pen", 20, "sub"), s.HIT("「등불을 낮춰. 안개가 듣는다.」"), "2장 · 무진", h=64, last=True))
    find = pair("검색 결과", "칩 넷의 자리와 폭 고정 · 빈 묶음 없음 · 한 번에 지우기, 찾는 범위는 빈 칸의 자리글에",
        col(row(s.field("검색", "등불", True, "sq1"), 8) + row("".join(s.chip(t, i == 0) for i, t in enumerate(("전체 3", "페이지 2", "원고 1"))), 8) + hit + col(h2("메모") + sub("결과 없음", "padding: 8px 0")), 20), col(s.srch(id="sq2") + s.scopes((3, 2, 1, 0)) + hit + quiet(s.ALL, edge="left"), 20))
    none = pair("결과가 없을 때", "어디를 찾았는지 보임 · 바로 더 넓게 찾기",
        col(row(s.field("제목과 본문 검색", "등대지기", True, "sq3"), 0) + col(h1("결과 없음", 22) + para("제목과 본문 어디에도 「등대지기」 없음", "color: var(--sub)"), 8) + second("「등대지기」 페이지 만들기", "plus", "align-self: flex-start"), 20),
        col(s.srch("등대지기", id="sq4") + col(col(h1("결과 없음", 22) + para("유리등 항로 · 메모에서 찾음", "color: var(--sub)"), 8) + col(second(s.ALL) + second("「등대지기」 페이지 만들기", "plus"), 8, "align-items: flex-start"), 24), 20))
    return doc("메모 · 목록 · 검색", "적기 · 만들기 · 찾기", note_, line_, plus, find, none)

# ── 설정 · 휴지통 · 메인 홈 ──────────────────────────────
def rest():
    set_ = pair("테마와 밝기", "같은 화면을 여는 두 줄이 하나로 · 지금 값은 한 줄에서",
        s.group(s.srw("theme", "밝기", "", "기기 설정") + s.srw("text", "글꼴", "", "기본") + s.srw("drop", "테마", "", "탐정")), s.group(s.srw("drop", "테마", "", "탐정 · 기기 설정") + s.srw("text", "글꼴", "", "기본")))
    P = "".join(item(hm.cover(a, c), a, "", b, h=56, last=i == 2) for i, (a, b, c, d) in enumerate(hm.PROJ[:3]))
    new = pair("메인 홈의 새 페이지", "프로젝트부터 고르지 않고 바로 이름 적기 · 바꿀 때만 누르기",
        col(h1("새 페이지", 22) + sub("프로젝트") + col(P), 12), col(h1("새 페이지", 22) + lab("프로젝트", s.pickbox("유리등 항로", label="프로젝트: 유리등 항로")) + lab("이름", s.field("이름", "", True, "sn1")), 16))
    tr = lambda st="": row(I("user", 20, "sub") + col('<span style="font-size: 15px; line-height: 22px; font-weight: 500">겨울섬의 선장</span>' + sub("인물 · 28일 남음"), 0, "flex: 1 1 0; min-width: 0") + quiet("복원", st="font-weight: 600; color: var(--on)", edge="right", label="겨울섬의 선장 복원"), 12, "min-height: 64px")
    bin_ = pair("휴지통의 줄", "줄을 눌러도 되돌릴 수 없는 창이 바로 뜨지 않음",
        box(tr(), "padding: 24px 24px 0") + '<div style="position: absolute; inset: 0; background: #00000066"></div>' + s.dialog("「겨울섬의 선장」 영구 삭제", "복원 불가", "영구 삭제", "position: absolute; left: 80px; width: 363px; top: 56px; "),
        box(s.over(box(tr(), "border-radius: 16px"), x.menu([("undo", "복원", "sub", 0), None, ("trash", "영구 삭제", "danger", 0)], ""), 0, True, 8), "padding: 24px 24px 0"), True, 288)
    def flow_(w, stop):   # 가로는 시간, 막대의 짙기는 빛이 흐르는 빠르기
        bar_ = f'<div aria-hidden="true" style="height: 8px; border-radius: 4px; background: {"linear-gradient(to right, var(--on) 0 40%, var(--press) 56%)" if stop else "var(--on)"}"></div>'
        tick = '<div style="display: flex; justify-content: space-between">' + sub("손을 뗀 때") + sub(w) + "</div>"
        return col(bar_ + tick, 8)
    glow = pair("가만히 둔 메인 홈의 빛", "고른 빛의 색과 밝기는 그대로 · 만지지 않는 동안 화면을 다시 그리지 않아 배터리 절약", flow_("쉬는 동안에도 초당 30장으로 흐름", False), flow_("20초 뒤 그 모습으로 멈춤 · 만지면 이어서", True))
    return doc("설정 · 휴지통 · 메인 홈", "한 번 덜 누르기", set_, new, bin_, glow)

def boards(SP):
    return [("각주 · 위키 · 관계", [SP("small/Note", "각주", note), foot.make("FootTry", "각주 · 눌러 보기"), SP("small/Page", "위키 페이지", page_), SP("small/Edge", "관계와 관계도", edge)]),
            ("원고 · 메모 · 설정", [SP("small/Write", "원고", write), SP("small/List", "메모 · 목록 · 검색", memo), SP("small/Rest", "설정 · 휴지통 · 메인 홈", rest)])]
