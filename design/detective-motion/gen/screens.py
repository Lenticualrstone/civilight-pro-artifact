"""화면 아홉 × 배치 시안 셋(가 · 나 · 다). 예시 세계관 「유리등 항로」는 시안용 가상 내용.

용어: 「탐정」(2-소프트) — 추리 보드 · 조사 수첩 · 단서 · 기밀 서고 · 비망록 · 사건 연표 · 시점 · 상위 사건 · 연루된 사건.
조작어는 표준(검색 · 삭제 · 편집 · 선택). 낫표 「…」 유지.
"""
from base import (ic, medal, star4, corners, cap_rule, av, phone, wide, top, fab, chip, seg, searchbar, sec_head)

PROJ = [("유리등 항로", "3장 · 첫 번째 등", "어제", "유"), ("소금 공국 연대기", "위키 41 · 사건 12", "12월 6일", "소"),
        ("잿빛 정원의 아이들", "2장 · 온실", "12월 2일", "잿"), ("등대지기 노트", "조사 수첩에서 시작", "11월 28일", "등")]


def cover(p, w=74, h=98, frame=True, title=True):
    t, _, _, letter = p
    fr = f'<span class="cvf"></span>' if frame else ""
    tt = f'<b class="serif">{t}</b>' if title else f'<b class="serif big">{letter}</b>'
    return f'<span class="cover" style="width:{w}px;height:{h}px">{fr}{tt}</span>'


# ═════════ 1. 서재 ═════════
def lib_ga():
    p = PROJ[0]
    hero = (f'<div class="hero">{cover(p, 92, 122)}<div class="hx"><small class="sub">이어 쓰기</small>'
            f'<b class="serif" style="font-size:19px">{p[0]}</b><span class="meta">{p[1]} · {p[2]}</span>'
            f'<p class="q serif">「유리등이 꺼지면 우리도 길을 잃는다.」</p>'
            f'<span class="btn ink">{ic("pen", 16)}이어 쓰기</span></div></div>')
    shelf = "".join(f'<div class="shelfi">{cover(x, 74, 98)}<small class="meta">{x[2]}</small></div>' for x in PROJ[1:])
    body = (top("서재", right=("search",), rule=True, serif=True, size=20) + f'<div class="pad">{hero}'
            + sec_head("진행 중 사건", seg(["진행 중", "보관"], "진행 중")) + f'<div class="shelf">{shelf}</div>'
            + sec_head("즐겨찾기", f'<span class="mk">{ic("star", 12)}</span>')
            + '<div class="rowl">' + "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{t}</span><small>{s}</small></div>'
                                             for i, t, s in (("person", "하늬", "유리등 항로 · 인물"), ("hour", "안개해의 밤", "유리등 항로 · 사건"))) + "</div></div>")
    return body + fab()


def lib_na():
    def folder(p, cur=False):
        t, s, when, _ = p
        return (f'<div class="fold{" cur" if cur else ""}"><span class="tab">{when}</span><div class="fb">'
                f'<b class="serif">{t}</b><small>{s}</small>' + (f'<span class="btn ink sm">{ic("pen", 14)}이어 쓰기</span>' if cur else "")
                + "</div></div>")
    body = (top("서재", right=("search",), rule=True, serif=True, size=20) + '<div class="pad">'
            + f'<div class="seg-row">{seg(["진행 중", "보관"], "진행 중")}<small class="meta">최근 연 순</small></div>'
            + folder(PROJ[0], True) + "".join(folder(p) for p in PROJ[1:]) + "</div>")
    return body + fab()


def lib_da():
    pos = [(14, 70, -2), (150, 62, 1.5), (26, 250, 1), (160, 236, -1.5)]
    cards = ""
    for (x, y, r), p in zip(pos, PROJ):
        cur = p is PROJ[0]
        cards += (f'<div class="bcard{" sel" if cur else ""}" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{cover(p, 112, 140)}'
                  f'<small>{p[1]}</small></div>')
    lines = ('<svg class="blines" width="300" height="560"><path d="M126 160 L150 150" /><circle cx="126" cy="160" r="2.5"/><circle cx="150" cy="150" r="2.5"/></svg>')
    slot = '<div class="slot" style="left:92px;top:418px;width:112px;height:92px"><span>+</span><small>새 프로젝트</small></div>'
    return top("서재", right=("search",), rule=True, serif=True, size=20) + f'<div class="board" style="height:540px">{lines}{cards}{slot}</div>'


# ═════════ 2. 프로젝트 개요 ═════════
CATS = [("pen", "원고", "12장 · 3장 쓰는 중"), ("person", "인물", "하늬 · 무진 · 여울 외 9"), ("flag", "국가", "북항 · 소금 공국"),
        ("shield", "세력", "등불조합 · 안개선단"), ("pin", "장소", "안개해 · 여름별 갑판"), ("book", "용어", "잔향 · 유리등"),
        ("hour", "사건", "사건 연표 · 7"), ("nodes", "추리 보드", "카드 18 · 선 24")]


def ov_ga():
    head = ('<div class="wcover"><span class="cvf"></span><b class="serif">유리등 항로</b></div>'
            '<div class="pad"><p class="lead">안개해 북쪽, 등대선 「여름별」의 견습 항해사 하늬가 사라진 어머니의 목소리를 쫓는다.</p>'
            + searchbar() + sec_head("분류") + '<div class="rowl">'
            + "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{t}</span><small>{s}</small>{ic("chevr", 14)}</div>' for i, t, s in CATS[:7])
            + '<div class="lr dim"><span class="lic">+</span><span>분류 추가</span></div></div></div>')
    return top("개요", sub="유리등 항로", right=("more",)) + head + fab()


def ov_na():
    tabs = "".join(f'<div class="ixc" style="z-index:{n + 1};margin-top:{0 if n == 0 else -50}px"><span class="ixt" style="margin-left:{16 + n * 38}px">{t}</span>'
                   f'<div class="ixb">{ic(i, 16)}<b>{t}</b><small>{s}</small></div></div>' for n, (i, t, s) in enumerate(CATS[:6]))
    return (top("유리등 항로", sub="개요", right=("search", "more"), rule=True, serif=True)
            + '<div class="pad"><p class="lead">등대선 「여름별」의 견습 항해사가 사라진 목소리를 쫓는다.</p>'
            + f'<div class="ixstack">{tabs}</div><small class="meta" style="display:block;margin-top:10px">카드 탭을 누르면 그 분류가 앞으로 나온다</small></div>' + fab())


def ov_da():
    tiles = "".join(f'<div class="tile"><span class="lic">{ic(i, 18)}</span><b>{t}</b><small>{s}</small></div>' for i, t, s in CATS)
    return (top("유리등 항로", sub="개요", right=("more",)) + '<div class="pad">'
            + '<div class="cont"><small class="sub">이어 쓰기</small><b class="serif">3장 · 첫 번째 등</b><span class="btn ink sm">이어 쓰기</span></div>'
            + searchbar() + f'<div class="tiles">{tiles}</div></div>' + fab())


# ═════════ 3. 원고 ═════════
LINES = [("scene", None, "밤. 등대선 「여름별」의 갑판. 안개가 난간 높이까지 차올라 있다."),
         ("line", ("하늬", "하"), "선장님, 방금… 누가 제 이름을 불렀어요."),
         ("line", ("무진", "무"), "안개해에선 대답하지 마라. 저건 사람이 아니라 잔향이야."),
         ("note", None, "무진은 하늬 쪽을 보지 않는다. 유리등의 심지만 천천히 돌린다."),
         ("line", ("여울", "여"), "하늬야, 거기 있니? 춥지 않니?"),
         ("line", ("하늬", "하"), "…엄마 목소리예요.")]


def blocks(style="ga"):
    out = []
    for n, (k, who, t) in enumerate(LINES):
        if k == "scene":
            out.append(f'<div class="scene"><span class="sct">장면</span>{t}</div>')
        elif k == "note":
            out.append(f'<div class="noteb">{t}</div>')
        else:
            name, letter = who
            if style == "da":
                out.append(f'<div class="ln da"><b class="who">{name}</b><p>{t}</p></div>')
            else:
                ring = n == 5
                out.append(f'<div class="ln">{av(letter, 28, ring)}<div><b class="who">{name}</b><p>{t}</p></div></div>')
    return out


def composer(mode="대사"):
    """확정 시안 2의 입력바 — 모드 막대(왼쪽에 짧게) 아래 [왼쪽 버튼] [입력란] [보내기] 셋이 따로.
    왼쪽 버튼: 대사 = 화자 프로필 · 지침 = 첨부 · 장면 = 없음(입력란이 넓어짐). 입력란: 대사 알약 · 지침 점선 둥근 상자 · 장면 각진 먹 선."""
    left = {"대사": f'<span class="cbtn" role="button" aria-label="화자 바꾸기 (지금 하늬)">{av("하", 32)}</span>',
            "지침": f'<span class="cbtn att" role="button" aria-label="첨부">{ic("plus", 17, 2)}</span>', "장면": ""}[mode]
    fld = {"대사": ("", "하늬의 대사"), "지침": (" note", "지침 (행동 · 연기 지시)"), "장면": (" scn", "장면 (때 · 곳 · 분위기)")}[mode]
    return ('<div class="comp"><div class="modes">' + seg(["대사", "지침", "장면"], mode) + '</div>'
            f'<div class="cin">{left}<span class="cfld{fld[0]}"><i></i><span class="cph">{fld[1]}</span></span>'
            f'<span class="send" role="button" aria-label="보내기">{ic("send", 17, 2)}</span></div></div>')


def chap_head(num="3장", title="첫 번째 등"):
    return (f'<div class="chead"><span class="chn">{num}</span><b class="serif">{title}</b>{cap_rule("100%")}</div>')


def ed_ga():
    return (top("3장 · 첫 번째 등", sub="원고 · 저장됨", right=("more",)) + f'<div class="pad ed">{chap_head()}' + "".join(blocks()) + "</div>" + composer())


def ed_na():
    b = blocks()
    rows = "".join(f'<div class="rcd"><span class="rn">{n + 1:02d}</span><div class="rb">{x}</div></div>' for n, x in enumerate(b))
    return (top("3장 · 첫 번째 등", sub="원고 · 저장됨", right=("more",)) + f'<div class="pad ed">{chap_head()}<div class="recs">{rows}</div></div>' + composer())


def ed_da():
    return (top("3장 · 첫 번째 등", sub="원고 · 저장됨", right=("more",))
            + f'<div class="pad ed wide-margin">{chap_head()}' + "".join(blocks("da")) + "</div>" + composer())


# ═════════ 4. 위키 문서 ═════════
INFO = [("나이", "17"), ("배", "등대선 「여름별」"), ("고향", '<a class="lk">북항</a>'), ("소속", '<a class="lk">등불조합</a>')]


def infobox(style="ga"):
    rows = "".join(f'<div class="ir"><span>{k}</span><span>{v}</span></div>' for k, v in INFO)
    if style == "ga":
        return f'<div class="ibox ga">{corners(size=14, inset=5)}<div class="ih"><span class="sub">신상 기록</span></div>{rows}</div>'
    return f'<div class="ibox">{rows}</div>'


WBODY = ('<h3 class="serif"><span class="secn">1.</span>개요</h3><p class="wb">등대선 「여름별」의 견습 항해사. 안개 속 목소리를 처음 들은 사람.</p>'
         '<div class="callout"><b>비망록</b>어머니의 목소리가 잔향으로 들린다는 것은 하늬만 안다.<sup class="fn">[1]</sup></div>'
         '<h3 class="serif"><span class="secn">2.</span>이야기</h3><p class="wb"><a class="lk">북항</a>에서 자라 열넷에 <a class="lk">등불조합</a>에 들어갔다.</p>')


def portrait(w=64, h=80, oval=True):
    return f'<span class="portrait{" oval" if oval else ""}" style="width:{w}px;height:{h}px">하</span>'


def wk_ga():
    head = (f'<div class="pad"><div class="wh" style="padding:6px 0 4px 6px">{portrait()}<div><b class="serif" style="font-size:22px">하늬</b><small class="sub">견습 항해사</small>'
            f'<div class="chips">{chip("#주인공")}{chip("#여름별")}</div></div></div>{cap_rule("100%")}{infobox("ga")}{WBODY}</div>')
    return top("하늬", left="back", sub="위키 · 인물", right=(ic("lock", 18), ic("star", 16, style="color:var(--mark)"), "more")) + head


def wk_na():
    tabs = '<div class="ftabs"><span class="on">개요</span><span>이야기</span><span>관계</span><span>연루된 사건</span></div>'
    head = (f'<div class="filehead"><span class="ftab">인물 · 기록 07</span><div class="fh">{portrait(48, 60, False)}<div><b class="serif" style="font-size:21px">하늬</b>'
            f'<small class="sub">견습 항해사 · 등불조합</small></div></div>{tabs}</div>')
    return top("하늬", left="back", sub="위키 · 인물", right=(ic("lock", 18), "more")) + head + f'<div class="pad">{infobox("na")}{WBODY}</div>'


def wk_da():
    plate = (f'<div class="plate">{corners(size=16, inset=8)}<span class="portrait big">하</span><small class="pcap serif">하늬 — 「여름별」 갑판에서</small></div>')
    return (top("하늬", left="back", sub="위키 · 인물", right=(ic("lock", 18), "more")) + f'<div class="pad">{plate}'
            + '<b class="serif" style="font-size:22px;display:block;margin-top:10px">하늬</b><small class="sub">견습 항해사</small>' + infobox("na") + WBODY + "</div>")


# ═════════ 5. 추리 보드 ═════════
def ncard(x, y, title, kind, icon, line="", sel=False, dim=False, new=False, w=112, rot=0):
    cls = "nc" + (" sel" if sel else "") + (" dim" if dim else "")
    nw = f'<span class="nstar">{star4(11)}</span>' if new else ""
    return (f'<div class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">{nw}<small>{ic(icon, 12)}{kind}</small>'
            f'<b>{title}</b>' + (f'<span>{line}</span>' if line else "") + "</div>")


def edge(x1, y1, x2, y2, label=None, cls=""):
    lab = ""
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        lab = f'<span class="elab" style="left:{mx}px;top:{my}px">{label}</span>'
    return (f'<svg class="edge {cls}" width="300" height="600"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
            f'<circle cx="{x1}" cy="{y1}" r="2.6"/><circle cx="{x2}" cy="{y2}" r="2.6"/></svg>{lab}')


CH = 66  # 인물 카드 높이(한 줄 설명 포함)
BX = {"무진": (20, 60), "하늬": (164, 150), "여울": (164, 292)}


def board_edges(cls):
    (mx, my), (hx, hy), (yx, yy) = BX["무진"], BX["하늬"], BX["여울"]
    return (edge(mx + 112, my + CH / 2, hx, hy + CH / 2, "스승", cls)
            + edge(hx + 56, hy + CH, yx + 56, yy, "어머니", cls))


def board_cards():
    return (ncard(*BX["무진"], "무진", "인물", "person", "늙은 등지기")
            + ncard(*BX["하늬"], "하늬", "인물", "person", "견습 항해사", sel=True)
            + ncard(*BX["여울"], "여울", "인물", "person", "안개 속 목소리", new=True))


def board_core(h=470, tray=False, far=True):
    n = (board_cards() + (ncard(20, 340, "북항", "국가", "flag", dim=True) if far else "")
         + '<div class="slot" style="left:20px;top:200px;width:112px;height:66px"><span>?</span><small>빈 자리</small></div>')
    return f'<div class="board" style="height:{h}px">{n}{board_edges("hot")}</div>'


def bd_ga():
    tb = '<div class="btools">' + "".join(f'<span class="ib">{ic(i, 18)}</span>' for i in ("undo", "search")) + '<span class="zoom">100%</span></div>'
    return top("추리 보드", sub="유리등 항로", right=("more",)) + tb + board_core(468) + fab()


def bd_na():
    tray = ('<div class="tray"><div class="trh"><span class="grip"></span><b>단서고</b><small class="meta">아직 올리지 않은 문서 6</small></div>'
            '<div class="trc">' + "".join(f'<span class="tc{" hl" if n < 2 else ""}">{ic(i, 12)}<b>{t}</b></span>' for n, (i, t) in enumerate(
                (("shield", "등불조합"), ("hour", "안개해의 밤"), ("pin", "여름별 갑판"), ("book", "잔향")))) + '</div></div>')
    return top("추리 보드", sub="유리등 항로", right=("search", "more")) + board_core(368, far=False) + tray


def bd_da():
    n = (board_cards() + '<div class="slot inv" style="left:20px;top:200px;width:112px;height:66px"><span>?</span><small>빈 자리</small></div>')
    return top("추리 보드", sub="유리등 항로", right=("more",)) + f'<div class="board invb" style="flex:1">{n}{board_edges("band")}</div>' + fab()


# ═════════ 6. 조사 수첩 ═════════
NOTES = [(True, "등대선 실제 구조", "등명기 · 렌즈실 · 당직실 순서. 사진 둘", "어제", False),
         (True, "북해 세력 관계 정리", "추리 보드 · 카드 9", "12월 6일", False),
         (False, "이름을 부르면 대답하면 안 되는 이유", "옛 뱃사람 미신 — 안개 속에서 이름을 부르는 것", "방금", True),
         (False, "프레넬 렌즈", "계단 모양 렌즈 · 링크 1", "오늘 14:20", False),
         (False, "소금 공국 이름 후보", "솔레 · 하란 · 염주 — 하란이 좋다", "12월 5일", False)]


def notes_bar():
    return (f'<div class="nbar"><span class="nin">{ic("pen", 16)}단서 적기…</span><span class="nbtn">{ic("nodes", 18)}</span></div>')


def nt_ga():
    rows = ""
    for n, (pin, t, l, w, new) in enumerate(NOTES):
        if n == 0:
            rows += f'<div class="ngrp">{ic("tack", 12)}고정</div>'
        if n == 2:
            rows += '<div class="ngrp">최근 수정순</div>'
        rows += (f'<div class="nrow"><div><b>{t}' + (f' {star4(10)}' if new else "") + f'</b><span>{l}</span></div><small>{w}</small></div>')
    return top("조사 수첩", sub="프로젝트 밖 · 단서 · 자료", right=("search",), rule=True) + f'<div class="pad ruled">{rows}</div>' + notes_bar()


def nt_na():
    cards = "".join(f'<div class="icard">' + (f'<span class="pinmk">{ic("tack", 11)}</span>' if pin else "") + (f'<span class="nstar">{star4(10)}</span>' if new else "")
                    + f'<b>{t}</b><span>{l}</span><small>{w}</small></div>' for pin, t, l, w, new in NOTES[:6])
    return top("조사 수첩", sub="단서 · 자료", right=("search",)) + f'<div class="pad"><div class="icards">{cards}</div></div>' + notes_bar()


def nt_da():
    pos = [(14, 18, -3), (130, 90, 2.5), (20, 200, 2), (136, 280, -2), (40, 390, -1)]
    cards = "".join(f'<div class="slip" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">' + (f'<span class="nstar">{star4(10)}</span>' if NOTES[i][4] else "")
                    + f'<b>{NOTES[i][1]}</b><span>{NOTES[i][2]}</span></div>' for i, (x, y, r) in enumerate(pos))
    return top("조사 수첩", sub="단서 · 자료", right=("search",)) + f'<div class="slips">{cards}</div>' + notes_bar()


# ═════════ 7. 사건 연표 ═════════
EVENTS = [("412", "등불조합 세움", "북항 · 세력", []), ("~430경", "소금 공국과 첫 교역", "", []),
          ("457", "안개해의 밤", "하늬 · 무진 · 여울", ["유리등이 꺼짐", "여울 실종"]), ("461", "「여름별」 출항", "3장", []),
          ("시점 불명", "잔향의 시작", "", [])]


def tl_ga():
    rows = ""
    for y, t, s, subs in EVENTS:
        unk = y == "시점 불명"
        rows += (f'<div class="tev{" unk" if unk else ""}"><span class="ty serif">{y}</span><span class="tdot"></span><div><b>{t}</b>'
                 + (f'<small>{s}</small>' if s else "") + "".join(f'<span class="tsub">{x}</span>' for x in subs) + "</div></div>")
    return top("사건 연표", sub="유리등 항로 · 사건 7", right=("search",), rule=True) + f'<div class="pad"><div class="tl">{rows}</div></div>' + fab()


def tl_na():
    rows = "".join(f'<div class="jr"><span class="jy serif{" unk" if y == "시점 불명" else ""}">{y}</span><div><b>{t}</b>' + (f'<small>{s}</small>' if s else "") + "</div></div>" for y, t, s, _ in EVENTS)
    return top("사건 연표", sub="사건 일지", right=("search",)) + f'<div class="pad"><div class="journal">{rows}</div></div>' + fab()


def tl_da():
    tree = ('<div class="tree">'
            '<div class="tn"><span class="ty serif">457</span><b>안개해의 밤</b></div>'
            '<svg class="tbr" width="220" height="150"><path d="M20 0 V130 M20 40 H60 M20 90 H60 M20 130 H60"/>'
            '<circle cx="20" cy="2" r="2.6"/><circle cx="60" cy="40" r="2.6"/><circle cx="60" cy="90" r="2.6"/><circle cx="60" cy="130" r="2.6"/></svg>'
            '<div class="tc1" style="top:62px">유리등이 꺼짐 <small>457 · 자정</small></div>'
            '<div class="tc1" style="top:112px">여울 실종 <small>457 · 새벽</small></div>'
            '<div class="tc1 slotline" style="top:151px">+ 하위 사건</div></div>')
    up = '<div class="crumb"><span>상위 사건</span> 북해 봉쇄 ›</div>'
    return top("안개해의 밤", sub="사건 · 457", right=("more",)) + f'<div class="pad">{up}{tree}' + '<div class="tmini">' + "".join(
        f'<span>{y}</span>' for y, *_ in EVENTS) + '</div></div>'


# ═════════ 8. 기밀 서고 잠금 ═════════
def seal(size=120):
    return (f'<svg class="seal" width="{size}" height="{size}" viewBox="0 0 120 120" fill="none">'
            '<circle cx="60" cy="60" r="52" stroke="var(--markL)" stroke-width="1.2"></circle>'
            '<circle cx="60" cy="60" r="45" stroke="var(--markL)" stroke-width=".8" stroke-dasharray="2 4"></circle>'
            '<path d="M60 8v6M60 106v6M8 60h6M106 60h6" stroke="var(--markL)" stroke-width="1"></path></svg>')


def lk_ga():
    return (top("기밀 서고", left="back") + '<div class="lockc">' + f'<div class="sealw">{seal()}<span class="slk">{ic("lock", 30, 1.6)}</span></div>'
            '<b class="serif" style="font-size:19px">기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 봉인을 풀어요.</p>'
            f'<span class="btn ink">{ic("finger", 17)}봉인 풀기</span><small class="meta">5분 동안 보거나 고치지 않으면 다시 잠겨요</small></div>')


def lk_na():
    door = ('<div class="doors"><span class="dl"></span><span class="dr"></span><span class="kh"></span></div>')
    return (top("기밀 서고", left="back") + f'<div class="lockc">{door}<b class="serif" style="font-size:19px">기밀 서고가 잠겨 있어요</b>'
            f'<p>기밀로 지정한 사건 2개. 인증하면 문이 열려요.</p><span class="btn ink">{ic("finger", 17)}봉인 풀기</span></div>')


def lk_da():
    env = ('<svg class="env" width="200" height="132" viewBox="0 0 200 132" fill="none"><rect x="1" y="1" width="198" height="130" rx="6" stroke="var(--line2)"></rect>'
           '<path d="M1 7 L100 76 L199 7" stroke="var(--line2)"></path><circle cx="100" cy="76" r="15" stroke="var(--markL)"></circle>'
           '<circle cx="100" cy="76" r="11" stroke="var(--markL)" stroke-dasharray="2 3"></circle></svg>')
    return (top("기밀 서고", left="back") + f'<div class="lockc">{env}<span class="slk2">{ic("lock", 16, 1.8)}</span><b class="serif" style="font-size:19px">기밀 서고가 잠겨 있어요</b>'
            f'<p>봉투를 열려면 인증이 필요해요.</p><span class="btn ink">{ic("finger", 17)}봉인 풀기</span></div>')


# ═════════ 9. 설정 ═════════
SET_ROWS = [("palette", "테마", "탐정 · 라이트"), ("font", "글꼴", "읽기 명조"), ("type", "용어", "탐정"), ("quote", "어투", "조수체")]
# 기밀 서고의 5분 잠김 · 캡처 막음은 정해진 동작이라 설정 행으로 두지 않는다(기능 추가 금지)


def st_ga():
    rows = "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{t}</span><small>{s}</small>{ic("chevr", 14)}</div>' for i, t, s in SET_ROWS)
    term = ('<div class="termc"><small class="sub">용어 미리보기 · 탐정</small><div class="chips">'
            + chip("표준") + chip("탐정", True) + chip("탐정 몰입") + '</div><p class="serif">「아직 모아 둔 단서가 없어요」</p></div>')
    return top("앱 설정", left="back", rule=True, serif=True) + f'<div class="pad">{sec_head("보기")}<div class="rowl">{rows}</div>{term}</div>'


def st_na():
    def grp(t, rows, n):
        return (f'<div class="divider"><span class="dtab" style="margin-left:{12 + n * 70}px">{t}</span><div class="dbody">'
                + "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{a}</span><small>{s}</small></div>' for i, a, s in rows) + "</div></div>")
    return (top("앱 설정", left="back") + '<div class="pad">' + grp("보기", SET_ROWS[:2], 0) + grp("말", SET_ROWS[2:4], 1) + "</div>")


def st_da():
    pv = ('<div class="pvc"><div class="pvp lt-mini"><span class="pvb"></span><span class="pvt serif">유리등 항로</span>' + cap_rule("70%")
          + '<span class="pvl"></span><span class="pvl s"></span><span class="pvdot"></span></div><div class="pvcap"><b>탐정</b><small>흑백 + 강조 여섯 · 금 자막 선</small></div></div>')
    rows = "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{t}</span><small>{s}</small></div>' for i, t, s in SET_ROWS[1:])
    return top("앱 설정", left="back") + f'<div class="pad">{pv}<div class="seg-row">{seg(["라이트", "다크", "시스템"], "라이트")}</div><div class="rowl">{rows}</div></div>'


# ═════════ 펼친 화면 (추천안) ═════════
def side_panel(cur="추리 보드"):
    items = [("home", "개요"), ("pen", "원고"), ("nodes", "추리 보드"), ("wiki", "위키")]
    rows = "".join(f'<div class="spi{" on" if t == cur else ""}">{ic(i, 16)}<span>{t}</span></div>' for i, t in items)
    docs = "".join(f'<div class="spd">{t}</div>' for t in ("1장 · 북항", "2장 · 여름별", "3장 · 첫 번째 등", "하늬", "무진", "안개해의 밤"))
    return (f'<div class="sp"><b class="serif spn">유리등 항로</b>{cap_rule("80%", "var(--markB)", "cap band")}<div class="spsr">{ic("search", 14)}검색</div>{rows}'
            f'<small class="sph">문서</small>{docs}<div class="spi set">{ic("set", 16)}<span>앱 설정</span></div></div>')


def wide_lib():
    p = PROJ[0]
    shelf = "".join(f'<div class="shelfi">{cover(x, 84, 112)}<small>{x[0]}</small></div>' for x in PROJ)
    return (f'<div class="wcol" style="flex:1">' + top("서재", right=("search",), rule=True, serif=True, size=20)
            + f'<div class="pad"><div class="hero">{cover(p, 104, 138)}<div class="hx"><small class="sub">이어 쓰기</small><b class="serif" style="font-size:21px">{p[0]}</b>'
            f'<span class="meta">{p[1]} · {p[2]}</span><p class="q serif">「유리등이 꺼지면 우리도 길을 잃는다.」</p><span class="btn ink">{ic("pen", 16)}이어 쓰기</span></div></div>'
            + sec_head("진행 중 사건", seg(["진행 중", "보관"], "진행 중")) + f'<div class="shelf">{shelf}</div></div></div>' + fab())


def wide_wiki():
    lst = "".join(f'<div class="wl{" on" if n == 0 else ""}"><span class="av" style="width:26px;height:26px;font-size:11px;background:var(--sc)">{t[0]}</span><b>{t}</b><small>{s}</small></div>'
                  for n, (t, s) in enumerate((("하늬", "견습 항해사"), ("무진", "늙은 등지기"), ("여울", "안개 속 목소리"), ("선장 도율", "「여름별」 선장"))))
    return (side_panel("위키") + f'<div class="wcol" style="width:200px;border-right:1px solid var(--line)">{top("인물", left=None, right=("search",))}<div class="pad">{lst}</div></div>'
            + f'<div class="wcol" style="flex:1">{wk_ga()}</div>')


def wide_board():
    inner = board_core(420)
    return side_panel("추리 보드") + f'<div class="wcol" style="flex:1">{top("추리 보드", left=None, sub="유리등 항로", right=("undo", "search", "more"))}<div style="position:relative;transform:scale(1.0);transform-origin:0 0">{inner}</div></div>'


SCREENS = [
    ("library", "서재", "앱 첫 화면 · 이어 쓰기 하나가 가장 크게", [
        ("가", "표지 책장 + 금 자막 선", lib_ga, "지금 구조(시안 11 가) 그대로. 제목 아래 금 자막 선(M1), 이어 쓰기 카드의 인용은 명조. 「진행 중 사건」만 탐정 말투.", "추천"),
        ("나", "사건 파일 서랍", lib_na, "프로젝트를 위에 탭(날짜)이 달린 서류철로. 열려 있는 것만 이어 쓰기 단추. 표지가 작아져 그림 표지의 매력이 줄어든다.", ""),
        ("다", "단서판 서재", lib_da, "프로젝트를 점 격자 판 위 카드로, 빈 자리 슬롯 = 새 프로젝트. 분위기는 가장 강하지만 목록으로 읽기 어렵고 이어 쓰기가 약하다.", "참고"),
    ], ["가", "커버의 넓은 이어 쓰기 + 책장 위계가 그대로라 사용성 손실이 없다. 탐정다움은 금 자막 선 · 명조 인용 · 「사건」 낱말로만."]),
    ("overview", "프로젝트 개요", "프로젝트 홈 · 찾기 + 분류 목록", [
        ("가", "사건 개요서", ov_ga, "16:9 넓은 표지(금 액자 선) + 한 줄 소개 + 검색 + 설정 화면 같은 분류 목록. 지금 구조에 표지 액자만 더함.", "추천"),
        ("나", "색인 카드 서랍", ov_na, "분류를 탭이 엇갈린 색인 카드 더미로. 탭을 누르면 그 카드가 앞으로(M9). 분류가 8개를 넘으면 탭이 겹친다.", ""),
        ("다", "2열 분류 타일", ov_da, "이어 쓰기 카드 + 2열 타일. 한눈에 많이 보이지만 「Material 평면 타일」 느낌이 강해 브리프 0절 9번과 부딪힌다.", ""),
    ], ["가", "분류 목록 행 구조를 지키면서 표지에 금 액자 · 자막 선만 더한 안. 나는 분류 수가 적은 프로젝트에서만 좋다."]),
    ("editor", "원고", "채팅형 시나리오 에디터 · 블록은 모두 같은 방향", [
        ("가", "조용한 기록", ed_ga, "확정 시안 2의 블록 모양(대사 = 프로필 + 이름 + 맨 텍스트, 말풍선 없음 · 지침 점선 · 장면 검은 띠) 그대로, 장 머리에 금 장 번호 + 자막 선. 장을 바꿀 때 막 오름(M8).", "추천"),
        ("나", "진술 기록부", ed_na, "블록 왼쪽에 가는 세로선 + 두 자리 번호(진술 번호처럼). 긴 장면에서 위치를 말하기 쉽지만 폭이 24dp 줄어든다.", ""),
        ("다", "독백 여백", ed_da, "프로필 없이 이름을 작은 머리로, 좌우 여백을 넓힘 — 탐정 독백체와 어울림. 화자를 그림으로 못 알아봐서 대사가 많으면 느리다.", ""),
    ], ["가", "모양 언어를 건드리지 않아 기존 동작(꾹 눌러 메뉴 · 끌기 · 입력란)이 그대로. 나의 번호는 「설정 › 보기」의 선택 사항 후보."]),
    ("wiki", "위키 문서", "인포박스 · 번호 섹션 · 각주 · 관계", [
        ("가", "신상 기록 카드", wk_ga, "타원 초상 액자 + 자막 선, 인포박스 머리를 「신상 기록」 금 머리말 + 네 모서리 금 말림 선으로. 콜아웃 「메모」는 「비망록」.", "추천"),
        ("나", "사건 파일 탭", wk_na, "머리를 서류철 탭(「인물 · 기록 07」)으로, 섹션을 위 탭으로. 탭은 긴 문서에서 편하지만 지금의 「번호 섹션 접기」와 겹친다.", ""),
        ("다", "도판 + 본문", wk_da, "큰 초상을 금 모서리 도판으로, 아래 명조 캡션. 그림이 있는 인물에 좋고, 그림이 없으면 빈 액자가 크게 남는다.", ""),
    ], ["가", "인포박스만 「기록 카드」로 바뀌어 읽는 흐름은 같다. 금은 모서리 선 네 개와 머리말 글자뿐."]),
    ("board", "추리 보드", "노드 캔버스 · 실버 팰리스 단서판에서 가장 많이 가져옴", [
        ("가", "흑백 단서판", bd_ga, "점 격자 바탕 + 종이 카드 + 양 끝에 원이 달린 선 + 빈 자리 슬롯 「?」. 고른 카드 = 보라 테 + 옅은 면, 이어진 선 = 보라, 이어지지 않은 카드는 옅게(M4).", "추천"),
        ("나", "보드 + 단서고 서랍", bd_na, "아래 접는 서랍에 아직 올리지 않은 문서. 고른 카드와 관련 있는 것만 굵은 테(실버 팰리스의 「관련 단서 하이라이트」). 보드가 짧아진다.", ""),
        ("다", "먹 판", bd_da, "판 전체를 반대 색 띠로(실버 팰리스 칠판처럼). 분위기는 가장 가깝지만 띠가 세 곳이 되어 브리프 0절 6번을 넘는다.", "규칙 예외"),
    ], ["가", "판을 흑백 종이로 두고 단서판의 「끝 원 선 · 빈 슬롯 · 새 단서 별」만 가져온 안. 서랍(나)은 「노드에 추가」 시트를 대신할 후보."]),
    ("notes", "조사 수첩", "프로젝트 밖 메모 · 단서", [
        ("가", "수첩 목록", nt_ga, "지금 구조(고정 → 최근 수정순, 아래 「단서 적기」 막대) + 행 사이 가는 줄(수첩 줄). 새로 받은 단서 = 금 네 갈래 별(M11).", "추천"),
        ("나", "색인 카드 격자", nt_na, "2열 카드. 고정 = 금 핀 표식. 많이 보이지만 둘째 줄이 잘린다.", ""),
        ("다", "쪽지 더미", nt_da, "기울어진 쪽지를 흩어 놓음. 「조사 중」 분위기는 가장 강하지만 순서가 없어 찾기 어렵다.", "참고"),
    ], ["가", "메모장처럼 바로 쓰는 흐름(아래 막대)을 그대로 두는 안."]),
    ("timeline", "사건 연표", "사건 분류 페이지 = 연표", [
        ("가", "세로 연표 + 끝 원 선", tl_ga, "왼쪽 명조 연도, 가는 세로선 위 작은 원(단서판 선), 「시점 불명」은 점선 원. 하위 사건은 작은 칩.", "추천"),
        ("나", "사건 일지", tl_na, "큰 연도 열 + 굵은 가로줄. 연도가 크게 보여 훑기 쉽지만 같은 해 여러 사건이 길어진다.", ""),
        ("다", "가지 연표 (사건 문서 안)", tl_da, "사건 문서에서 상위 사건 › 하위 사건을 가지로. 연표 화면이라기보다 사건 문서의 「이 사건에 속한 사건」 부분 시안.", ""),
    ], ["가", "지금 시안 16의 세로 목록에 끝 원 선만 입혀 동작 차이가 없다."]),
    ("lock", "기밀 서고 잠금", "가린 항목 → 기밀 서고(용어 탐정)", [
        ("가", "봉인", lk_ga, "가운데 금 원 두 겹(점선 안쪽) + 자물쇠. 잠글 때 봉인 모션(M6). 단추는 먹(되돌릴 수 있는 일).", "추천"),
        ("나", "서고 문", lk_na, "두 세로선(문) + 열쇠 구멍. 풀리면 문이 양옆으로 열림(220ms). 봉인보다 덜 의례적이다.", ""),
        ("다", "봉투", lk_da, "접힌 덮개 선 + 금 원 봉인. 밀랍 · 붉은 색 없이 선만. 작은 화면에서 봉투가 아이콘처럼 읽힐 수 있다.", ""),
    ], ["가", "「기밀 서고 · 봉인을 풀어요」 문구와 가장 잘 맞고, 금은 표식(봉인) 역할 그대로."]),
    ("settings", "설정", "앱 설정 · 용어 · 어투", [
        ("가", "목록 + 자막 선", st_ga, "지금 목록 그대로 + 용어 · 어투 행(용어 제안서의 설정). 아래 용어 미리보기 카드(표준 · 탐정 · 탐정 몰입).", "추천"),
        ("나", "서류철 구획", st_na, "구획을 칸막이 탭으로. 구획 이름이 눈에 잘 띄지만 탭 모양이 단추처럼 보인다.", ""),
        ("다", "미리보기 한 장 위", st_da, "맨 위에 지금 테마의 작은 미리보기(자막 선 포함) + 라이트 · 다크 · 시스템. 테마 화면과 겹친다.", ""),
    ], ["가", "새 행은 용어 · 어투 둘뿐(사용자가 확정한 설정). 모션은 따로 켜고 끄지 않고 시스템 「애니메이션 삭제」를 따른다."]),
]

WIDE = {"library": wide_lib, "wiki": wide_wiki, "board": wide_board}
