import re
from lib import *
CW, CH, OW, OH = 475, 751, 932, 704   # 커버 1248x1972, 펼침 2448x1848 / 배율 420 (가정값)
CHAP = [("1장 · 첫 번째 등", "1,284자", "오늘"), ("2장 · 젖은 발자국", "860자", "어제"), ("3장 · 북항의 밤", "아직 비어 있음", "")]

# ── 뼈대 ────────────────────────────────────────────────
def srow(ic, t, href=None, on=False, right="", indent=0, st=""):
    s = f"display: flex; align-items: center; gap: 12px; min-height: 48px; box-sizing: border-box; padding: 0 12px 0 {12+indent}px; border-radius: 16px; width: 100%; font-size: 15px; "
    s += "background: var(--pick); font-weight: 600; " if on else ""
    return btn((I(ic, 20, "sub") if ic else "") + f'<span style="flex: 1 1 0; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{t}</span>' + (sub(right, "font-weight: 400") if right else ""), s + st, href=href)
def side(on="", w=240, ch=True, wk=False):
    """ch · wk = 원고 · 위키를 펼쳤는가. 화살표를 누를 때만 바뀌고, 쪽을 옮긴다고 바뀌지 않는다."""
    top = btn(f'<span style="flex: 1 1 0; font-weight: 700; font-size: 16px">유리등 항로</span>' + I("down", 18, "sub"), "display: flex; align-items: center; min-height: 48px; padding: 0 12px; width: 100%; box-sizing: border-box", "프로젝트 전환: 유리등 항로")
    def fold(ic, t, href, sel, n, op):
        ar = btn(I("down" if op else "right", 18, "sub"), "width: 44px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none", f"{t} {'접기' if op else '펼치기'}")
        return row(srow(ic, t, href, False, n, st="flex: 1 1 0; min-width: 0; " + ("font-weight: 600; " if sel else "")) + ar, 0, "border-radius: 16px; " + ("background: var(--pick); " if sel else ""))
    r = [top, srow("search", "검색", "open/Search", on == "find"), srow("home", "홈", "open/Overview", on == "over")]
    r.append(fold("pen", "원고", "Main", False, "3", ch))
    if ch: r += [srow(None, c[0], "Main" if i == 0 else None, on == f"c{i+1}", indent=32) for i, c in enumerate(CHAP)]
    r.append(fold("book", "위키", "open/WikiList", on == "wiki", "14", wk))
    if wk: r += [srow(None, a, h, on == k, n, 32) for a, n, k, h in (("인물", "4", "people", "open/WikiList"), ("장소", "3", "place", None), ("세력", "2", "force", None), ("용어", "2", "word", None), ("사건", "3", "event", "open/Timeline"))]
    r.append(srow("board", "관계도", "open/Nodes", on == "board"))
    bot = [srow("note", "메모", "open/Notes", on == "note"), srow("gear", "설정", "open/Settings", on == "set")]
    return f'<nav aria-label="사이드바" style="width: {w}px; margin: 8px 0 8px 8px; flex: none; box-sizing: border-box; background: var(--fill); border-radius: 28px; padding: 8px; display: flex; flex-direction: column">' + "".join(r) + '<div style="flex: 1 1 0"></div>' + "".join(bot) + "</nav>"
def bar(left, right="", st=""):
    return tag(f'<header style="display: flex; align-items: center; gap: 4px; height: 64px; box-sizing: border-box; padding: 8px 12px; flex: none; {st}">{left}<div style="flex: 1 1 0"></div>{right}</header>', "bar")
def crumb(*xs):
    out = [f'<span style="color: var(--{"on" if i == len(xs)-1 else "sub"})">{x}</span>' for i, x in enumerate(xs)]
    return '<div style="display: flex; gap: 8px; font-size: 15px; padding-left: 12px; white-space: nowrap">' + '<span style="color: var(--sub)">/</span>'.join(out) + "</div>"
def saved(t="저장됨"): return sub(t, "padding: 0 8px; white-space: nowrap")
def undo(can=True): b = icon("undo", "되돌리기"); return b if can else off(b)
PIN = {"open": "페이지 잠금", "lock": "페이지 잠금 해제", "tack": "상단에 고정"}
def acts(t="저장됨", pin="open", can=True):
    """페이지와 메모의 위 막대 오른쪽. 차례는 늘 [저장 상태][잠금 또는 고정][되돌리기][더 보기]이고, 되돌리기는 할 것이 없어도 흐린 채 자리를 지킨다."""
    return (saved(t) if t else "") + (icon(pin, PIN[pin]) if pin else "") + undo(can) + icon("more", "더 보기")
def gbar(anchor=False, can=True, ls=("word", "리스트로 보기", "cover/GraphList")):
    """접은 관계도의 위 막대. 「화면에 맞추기」는 더 보기 첫 줄에 있다."""
    return cbar("관계도", undo(can) + icon(ls[0], ls[1], href=ls[2]) + icon("more", "더 보기").replace("<button", "<button data-anchor" if anchor else "<button", 1), menu=True)
def main(inner, st=""): return tag(f'<main style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; position: relative; {st}">{inner}</main>', "mn0")
def body(inner, pad=48, gap=0, st="", go=""): return tag(f'<div{f""" data-scroll="{go}" """.rstrip() if go else ""} style="flex: 1 1 0; min-height: 0; overflow: hidden; padding: 12px {pad}px 0; display: flex; flex-direction: column; gap: {gap}px; {st}">{inner}</div>', "bd")
def omain(inner): return main(inner, "padding-top: 8px")   # 펼친 화면: 사이드바의 바깥 여백 8과 맞춰 막대와 첫 줄의 가운데가 같다
def cbar(title="", right="", back=None, menu=False):
    l = icon("menu", "사이드바 열기", href="cover/Drawer") if menu else icon("back", "뒤로", href=back)
    t = f'<span style="font-size: 16px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{title}</span>'
    # 제목은 대사의 글과 같은 세로줄(72)에 선다. 장 제목은 누르면 장 목록
    if re.match(r"\d장 · ", title): t = btn(t + I("down", 18, "sub"), "height: 48px; min-width: 0; padding: 0 12px 0 16px; border-radius: 24px; display: flex; align-items: center; gap: 4px", "장 목록")
    elif title: t = box(t, "min-width: 0; padding: 0 16px; display: flex")
    return bar(l + (t if title else ""), right, "padding-left: 8px; padding-right: 8px; gap: 0;")
def scrim(inner, h=None, title=""):
    hh = f"height: {h}px; " if h else ""
    return (f'<div style="position: absolute; inset: 0; background: #00000066"></div><section aria-label="{title}" style="position: absolute; left: 0; right: 0; bottom: 0; {hh}box-sizing: border-box; background: var(--sheet); '
            f'border-radius: 28px 28px 0 0; padding: 8px 24px 24px; display: flex; flex-direction: column"><div style="width: 36px; height: 4px; border-radius: 2px; background: var(--edge); margin: 0 auto 12px; flex: none"></div>{inner}</section>')

# ── 원고 ────────────────────────────────────────────────
def over(block, menu, left=44, below=False, off=16):
    """누른 블록에 메뉴를 붙인다. 블록이 커져도 덮지 않게 자리를 블록의 끝에서 잰다."""
    return col(block.replace("<div style", "<div data-anchor style", 1) + menu.replace("position: absolute;", f"position: absolute; z-index: 1; left: {left}px; {'top' if below else 'bottom'}: calc(100% + {off}px);", 1), 0, "position: relative")
def say(n, t, cur=False, full=""):
    """full = 첫 글자가 겹치는 사람의 온 이름. 얼굴에는 이름 끝 두 글자가 선다."""
    return tag(row(face(n, 36, t=full[-2:]) + col(tag(f'<span style="font-size: 13px; line-height: 18px; font-weight: 600; color: var(--sub)">{full or n}</span>', "nm") + tag(para(t), "tx"), 0, "flex: 1 1 0; min-width: 0"), 12, "align-items: flex-start; " + ("background: var(--fill); border-radius: 16px; padding: 8px 12px; margin: -8px -12px; " if cur else "")), f"say w{WHO.get(n, 'p0')[1]}" + (" cur" if cur else ""))
def more_say(t, cur=False): return box(para(t), "padding-left: 48px; margin-top: -12px" if not cur else "background: var(--fill); border-radius: 16px; padding: 4px 12px 4px 60px; margin: -16px -12px -4px")   # 같은 화자가 이어 말한 대사: 얼굴과 이름 없이 4 아래
def line(t, gap=16, x=False):
    """끼워 넣을 자리. 칸 사이의 빈틈에 얹혀 이웃을 밀지 않는다. x면 오른쪽 끝에 그만두기."""
    if x: return line(t, gap).replace('height: 16px">', 'height: 16px; padding-right: 28px">', 1).replace("</div></div>", "</div>" + icon("x", "추가할 자리 해제", 18, "accent", st="position: absolute; right: -14px; top: -24px") + "</div>")
    b = '<span style="flex: 1 1 0; height: 2px; border-radius: 1px; background: var(--accent)"></span>'
    return box(row(b + f'<span style="font-size: 13px; line-height: 16px; color: var(--accent); font-weight: 600">{t}</span>' + b, 8, "position: absolute; left: 0; right: 0; top: -8px; height: 16px"), f"position: relative; height: 0; margin: {-gap // 2}px 0")
def scene(t, first=False): return tag(para(t, "font-weight: 600; " + ("" if first else "padding-top: 20px; ")), "scn")
def note(t): return tag(para(t, "font-size: 15px; line-height: 24px; color: var(--sub); padding-left: 48px; "), "nt")
LINES = [lambda: scene("선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다.", True),
 lambda: say("무진", "대답했니?"), lambda: say("하늬", "아니요. 그런데 목소리가 제 이름을 알고 있었어요."),
 lambda: say("무진", f'그러니까 더더욱 대답하지 마. {lk("유리등")}이 꺼지면 우리도 길을 잃는다.'),
 lambda: note("하늬, 발자국을 따라 무릎을 꿇는다."), lambda: say("하늬", "이건… 제 발자국이 아니에요."), lambda: say("무진", "알아. 그래서 문을 잠갔어.")]
def lines(a=0, b=None, cur=None): return "".join(f() if i != cur else say("하늬", "이건… 제 발자국이 아니에요.", True) for i, f in list(enumerate(LINES))[a:b])
def modes(on="대사", w=48):   # 글이 본문의 세로줄(얼굴 24 · 글 72)에 앉도록 한 칸의 폭을 맞춘다
    return row("".join(btn(m, f"min-width: {w}px; padding: 0 {(w - 28) // 2}px; box-sizing: border-box; height: 48px; text-align: center; white-space: nowrap; flex: none; font-size: 15px; {'font-weight: 700; box-shadow: inset 0 -2px 0 var(--on)' if m == on else 'color: var(--sub)'}", extra=f' aria-pressed="{"true" if m == on else "false"}"') for m in ("대사", "지침", "장면")), 0, f"margin-left: {(28 - w) // 2}px")
def field(ph, val="", focus=False, id="line", h=48, bare=False, end=""):
    """end = 입력란 안 오른쪽 끝의 버튼(48). 입력란의 크기는 그대로이고 글의 오른쪽 여백만 48이 된다."""
    if end: return box(field(ph, val, focus, id, h, bare).replace("padding: 0 20px", "padding: 0 48px 0 20px") + end, "position: relative; flex: 1 1 0; min-width: 0; display: flex")
    b = "0" if bare else "2px solid var(--accent)" if focus else "1px solid var(--edge)"
    return (f'<label for="{id}" style="position: absolute; width: 1px; height: 1px; overflow: hidden">{ph}</label><input id="{id}" placeholder="{ph}" value="{val}" style="flex: 1 1 0; min-width: 0; width: 100%; height: {h}px; box-sizing: border-box; border: {b}; '
            f'border-radius: 24px; background: {"transparent" if bare else "var(--bg)"}; color: var(--on); font: inherit; font-size: 17px; padding: 0 20px; text-overflow: ellipsis">')
INEND = "position: absolute; right: 0; bottom: 0"   # 여러 줄로 자라면 마지막 줄에
def clip(): return icon("clip", "페이지 링크", 20, "sub", st=INEND)
def wipe(): return icon("x", "검색어 지우기", 20, "sub", st=INEND)
def sendb(val, label="보내기", ic="send"):
    """보낼 글이 없으면 꺼진다. 자리와 크기는 같다."""
    on = bool(val); return btn(I(ic, 22), f"width: 48px; height: 48px; border-radius: 24px; background: var(--{'on' if on else 'fill'}); color: var(--{'inv' if on else 'sub'}); display: flex; align-items: center; justify-content: center; flex: none", label, extra="" if on else " disabled")
def floating(t, ic, pos, x=""):
    """원고 목록 아래에 떠 있는 알약(48). 기준선은 입력 막대의 윗선, 아래 12. x = 오른쪽 안의 그만두기."""
    a = btn(f"<span>{t}</span>" + I(ic, 20), f"height: 48px; padding: 0 16px 0 20px; border-radius: 24px; font-size: 15px; display: flex; align-items: center; gap: 4px; flex: none")
    return row(a + (icon("x", x, 18, "sub") if x else ""), 0, f"position: absolute; {pos}background: var(--menu); border-radius: 24px; box-shadow: 0 2px 12px #0000002e")
def composer(pad=48, edit=False, mode="대사", val="", focus=False, people=("하늬", "무진"), more=0, area=0, full=None):
    """입력 막대. 오른쪽 위는 늘 얼굴 줄이고, 지침 · 장면에서는 같은 얼굴이 같은 자리에 테두리 없이 선다. 페이지 링크는 세 모드 모두 입력란 안."""
    B48 = "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none"
    ro = lambda n: "로" if n in ("하늬", "소라") else "으로"; talk = mode == "대사"; N = lambda n: (full or {}).get(n, n); two = lambda n: N(n)[-2:] if full else ""
    who = row(btn(face(people[0], 36, talk, two(people[0])), B48, f"지금 화자 {N(people[0])}" if talk else f"{N(people[0])}의 대사로 전환") + "".join(btn(face(n, 36, t=two(n)), B48, f"화자를 {N(n)}{ro(n)} 전환" if talk else f"{N(n)}의 대사로 전환") for n in people[1:])
              + (btn(f'<span style="width: 36px; height: 36px; border-radius: 50%; background: var(--fill); font-size: 13px; font-weight: 600; display: flex; align-items: center; justify-content: center">+{more}</span>', B48, "화자 전체 보기") if more else ""), 0, "margin: 0 -6px 0 auto; flex: none")
    lead = who if talk or not edit else ""
    ph = {"대사": f"{N('하늬')}의 대사", "지침": "지침", "장면": "장면"}[mode]
    head = modes(mode) if not edit else row(I("pen", 18, "sub") + '<span style="font-size: 15px; font-weight: 600">편집 중</span>' + quiet("취소"), 8, "flex: none")
    send = sendb(val, "편집 완료" if edit else "보내기", "check" if edit else "send")
    head = head.replace("box-shadow: inset 0 -2px 0 var(--on)", "text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px")
    return tag(f'<footer style="flex: none; padding: 4px {pad}px 16px">{row(head + lead, 0)}{row((f'<div style="position: relative; flex: 1 1 0; min-width: 0; display: flex"><textarea aria-label="{ph}" style="flex: 1 1 0; min-width: 0; height: {area * 28 + 20}px; box-sizing: border-box; border: 2px solid var(--accent); border-radius: 24px; background: var(--bg); color: var(--on); font: inherit; font-size: 17px; line-height: 28px; padding: 8px 48px 8px 20px; resize: none; display: block; word-break: keep-all">{val}</textarea>{clip()}</div>' if area else field(ph, val, edit or focus, end=clip())) + send, 8, "align-items: flex-end" if area else "")}</footer>', "cmp")
def write_body(pad=48, a=0, b=None, cur=None, size=28, st="", title=True):
    t = h1("첫 번째 등", size) + sub("1장") if title else ""
    return body((col(t, 2, "margin-bottom: 20px; flex-direction: column-reverse; ") if title else "") + col(lines(a, b, cur), 16), pad, 0, st)

# ── 위키 문서 조각 ───────────────────────────────────────
def prop(k, v): return tag(row(f'<span style="width: 4.8em; flex: none; color: var(--sub); font-size: 15px">{k}</span><span style="font-size: 15px">{v}</span>', 12, "min-height: 40px"), "pr")
PROPS = (("역할", "견습 항해사"), ("소속", "등불조합"), ("고향", "북항"), ("나이", "17"))
def props(n=4, add=False): return col("".join(prop(k, v if k not in ("소속", "고향") else lk(v)) for k, v in PROPS[:n]) + (quiet("속성 추가", "plus", edge="left") if add else ""))
def rel(n, t, way="", split=True, me="하늬", h=56, lead="", href=None):
    """관계 한 줄. way = 이 페이지에서 본 방향: "in" 온 관계 →, "out" 간 관계 ←, "" 서로(화살표 없음). 오른쪽의 관계 이름은 따로 누르는 자리(관계 편집)이고, 잠근 페이지와 사이드 보기에서는 나누지 않는다."""
    say_ = {"in": f"{n}에서 {me}로", "out": f"{me}에서 {n}으로", "": f"{me}와 {n}"}[way] + f", {t or '이름 없음'}"; lead = lead or face(n, 32)
    nm = (I({"in": "fwd", "out": "back"}[way], 16, "sub") if way else "") + sub(t or "이름 없음", "white-space: nowrap")
    if not split: return item(lead, n, "", row(nm, 4, "flex: none"), h=h, href=href)
    a = box(btn(lead + f'<span style="font-size: 15px; line-height: 22px; font-weight: 500; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{n}</span>', f"display: flex; align-items: center; gap: 12px; min-height: {h}px; box-sizing: border-box; width: 100%; padding: 0 12px; border-radius: 16px", href=href), "flex: 1 1 0; min-width: 0")
    b = btn(nm, "height: 48px; min-width: 48px; box-sizing: border-box; padding: 0 8px; margin-right: 4px; border-radius: 16px; display: flex; align-items: center; justify-content: flex-end; gap: 4px; flex: none", say_)
    return tag(row(a + b, 0, f"min-height: {h}px; width: calc(100% + 24px); margin: 0 -12px; flex: none"), "it")
def rels(split=True, h=56): return col(rel("무진", "스승", "in", split, h=h) + rel("라온", "옛 친구", "", split, h=h))
SEPR = '<div role="separator" style="height: 1px; background: var(--line); margin: 8px 20px"></div>'   # 메뉴의 구분선
def adds(rel=False):
    """본문 마지막 블록 바로 아래의 추가 줄. rel = 관계가 0개라 「관계」 묶음이 없을 때"""
    return row(quiet("블록 추가", "plus", edge="left") + (quiet("관계 추가", "plus") if rel else ""), 8, "margin-top: 8px")
def seen(h=56): return item(I("pen", 20, "sub"), "1장 · 첫 번째 등", "", "대사 2", "Main", h, last=True)
INTRO = "등대선 「여름별」의 막내. 안개 속에서 들리는 목소리에 가장 먼저 대답하고 싶어 한다."
def person(size=28, av=48): return tag(row(face("하늬", av) + col(h1("하늬", size) + sub("인물"), 0), 16), "ttl")

# ── 펼친 화면 ────────────────────────────────────────────
def o_write(): return side("c1") + omain(bar(crumb("원고", "1장"), saved("1,284자 · 저장됨") + icon("panel", "사이드 보기", href="open/WritePeek") + icon("more", "더 보기")) + write_body(48) + composer(48))
def o_peek():
    pk = f'<aside aria-label="사이드 보기: 하늬" style="width: 240px; margin: 8px 0 8px 8px; flex: none; box-sizing: border-box; background: var(--fill); border-radius: 28px; display: flex; flex-direction: column">' + bar(icon("full", "전체 페이지", href="open/Wiki"), icon("x", "닫기", href="Main"), "padding: 8px;") + body(person(22, 48) + props(3) + para(INTRO, "font-size: 15px; line-height: 24px") + col(h2("관계") + rels(False)) + col(h2("백링크") + seen()), 16, 16, go="down") + "</aside>"
    return pk + omain(bar(crumb("원고", "1장"), saved("1,284자 · 저장됨") + icon("panel", "사이드 보기", href="Main") + icon("more", "더 보기")) + write_body(48) + composer(48))
def o_home():
    P1 = [("유리등 항로", "원고 3장 · 페이지 14", "오늘", True), ("겨울 우편국", "원고 1장 · 페이지 4", "12월 20일", False), ("이름 없는 도시", "원고 없음 · 페이지 2", "11월 30일", False)]
    lst = "".join(item(I("book", 22, "sub"), a, b, row(sub(c) + (I("staron", 20, "gold") if s else "") + "", 8), "open/Overview", 64) for a, b, c, s in P1)
    nav = f'<nav aria-label="사이드바" style="width: 240px; margin: 8px 0 8px 8px; flex: none; box-sizing: border-box; background: var(--fill); border-radius: 28px; padding: 8px; display: flex; flex-direction: column">' + srow("book", "프로젝트", on=True) + srow("search", "검색", "open/Search") + srow("lock", "숨긴 프로젝트", "cover/Hidden") + srow("web", "웹 연결") + '<div style="flex: 1 1 0"></div>' + srow("note", "메모", "open/Notes") + srow("gear", "설정", "open/Settings") + "</nav>"
    return nav + omain(bar("", icon("more", "더 보기")) + body(h1("프로젝트") + resume() + col(h2("모든 프로젝트", quiet("보관함"), m=20) + lst + row(quiet("새 프로젝트", "plus", edge="left") + quiet("가져오기", "file"), 8, "margin-top: 4px")), 48, 24))
def resume(narrow=False):
    t = col('<span style="font-size: 17px; line-height: 28px; font-weight: 600">1장 · 첫 번째 등</span>' + sub("유리등 항로 · 하늬 「이건… 제 발자국이 아니에요.」", "line-height: 20px"), 2, "flex: 1 1 0; min-width: 0")
    b = primary("이어 쓰기", st="width: 100%; box-sizing: border-box" if narrow else "", href="cover/Write" if narrow else "Main")
    st = "background: var(--fill); border-radius: 24px; padding: 20px 24px; "
    return tag(col(t + b, 16, st) if narrow else row(t + b, 20, st), "res")
CATS = [("user", "인물", "하늬, 무진, 라온, 미르", "4"), ("pin", "장소", "북항, 안개해, 여름별", "3"), ("shield", "세력", "등불조합, 밀수선단", "2"), ("word", "용어", "유리등, 안개 목소리", "2"), ("time", "사건", "대소등, 여름별 출항, 안개 목소리", "3")]
def o_overview():
    left = col(h2("원고", icon("plus", "새 장", 20, "sub")) + "".join(item("", a, b, c, "Main" if i == 0 else None, 56) for i, (a, b, c) in enumerate(CHAP)), 0, "flex: 1 1 0; min-width: 0")
    right = col(h2("위키", icon("plus", "새 페이지", 20, "sub", "cover/NewDoc")) + "".join(item(I(i, 20, "sub"), a, "", n, "open/WikiList" if a == "인물" else None, 48) for i, a, d, n in CATS), 0, "flex: 1 1 0; min-width: 0")
    return side("over") + omain(bar("", saved() + icon("staron", "즐겨찾기 끄기", c="gold") + icon("more", "더 보기")) + body(col(h1("유리등 항로") + para("안개 바다를 건너는 등대선의 견습 항해사 이야기.", "color: var(--sub)"), 8) + resume() + tag(row(left + right, 32, "align-items: flex-start"), "cols"), 48, 24))
def o_wikilist():
    def grp(t, xs): return col(h2(t) + "".join(item(face(n, 36), n, d, "", "open/Wiki" if n == "하늬" else None, 64) for n, d in xs))
    return side("wiki") + omain(bar(crumb("위키", "인물"), icon("search", "검색", href="open/Search") + icon("plus", "새 인물", href="cover/NewDoc") + icon("more", "더 보기")) + body(h1("인물") + grp("등불조합", (("하늬", "견습 항해사"), ("무진", "「여름별」의 선장"))) + grp("밀수선단", (("라온", "밀수선 선장"),)) + grp("소속 없음", (("미르", "안개 속의 목소리"),)), 48, 20))
def o_wiki(intro=None, t="저장됨", go="", tail="", notes=""):
    r = col(props(add=True), 0, "width: 232px; flex: none; padding-left: 24px")
    l = col(col(h2("소개") + (intro or para(INTRO)) + adds()) + notes + col(h2("관계", icon("plus", "관계 추가", 20, "sub")) + rels()) + col(h2("백링크") + seen()), 20, "flex: 1 1 0; min-width: 0")
    return side("wiki") + omain(bar(crumb("위키", "인물", "하늬"), acts(t)) + body(person() + tag(row(l + r, 32, "align-items: flex-start"), "cols"), 48, 24, go=go) + tail)
TWOWAY = ("옛 친구", "")   # 서로의 관계에는 화살촉이 없다
def nodes(w, h, pts, edges, on="하늬", hot=None):
    def half(n):   # 카드의 반 폭 어림: 얼굴 32(아이콘 20) + 틈 12 + 글 + 안쪽 28
        return (len(n) and (32 if n in WHO else 20) + 40 + max(13.5 * len(n), 11.6 * len(pts[n][2].replace(" ", "")) + 4 * pts[n][2].count(" "))) / 2
    def edge(a, b, t):
        (x1, y1), (x2, y2) = pts[a][:2], pts[b][:2]; L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5; u, v = (x2 - x1) / L, (y2 - y1) / L
        c = ' style="color: var(--accent)" stroke-width="2"' if hot == (a, b) else ""; p = f'<path d="M{x1} {y1}L{x2} {y2}"/>'
        if t not in TWOWAY:   # 카드의 끝에서 4 떨어져 화살촉
            k = min(half(b) / abs(u) if abs(u) > .01 else 1e9, 28 / abs(v) if abs(v) > .01 else 1e9) + 4; tx, ty = x2 - u * k, y2 - v * k
            p += f'<path d="M{tx - 9*u + 5*v:.1f} {ty - 9*v - 5*u:.1f}L{tx:.1f} {ty:.1f}L{tx - 9*u - 5*v:.1f} {ty - 9*v + 5*u:.1f}"/>'
        return f"<g{c}>{p}</g>"
    for a, b, _ in edges:   # 선은 다른 카드 뒤로 지나가지 않는다
        for n in pts:
            if n not in (a, b): assert not any(abs(pts[a][0] + (pts[b][0] - pts[a][0]) * i / 40 - pts[n][0]) < half(n) and abs(pts[a][1] + (pts[b][1] - pts[a][1]) * i / 40 - pts[n][1]) < 28 for i in range(41)), f"{a}–{b} 선이 {n} 카드를 지나감"
    s = "".join(edge(*e) for e in edges)
    out = f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position: absolute; left: 0; top: 0; color: var(--edge)" fill="none" stroke="currentColor" stroke-width="1.5">{s}</svg>'
    for a, b, t in edges:
        x, y = (pts[a][0] + pts[b][0]) / 2, (pts[a][1] + pts[b][1]) / 2
        out += f'<span style="position: absolute; left: {x-52:.0f}px; top: {y-12:.0f}px; width: 104px; display: flex; justify-content: center"><span{" data-anchor" if hot == (a, b) else ""} style="background: var(--side); padding: 2px 8px; font-size: 13px; line-height: 20px; white-space: nowrap{"; color: var(--accent); font-weight: 600" if hot == (a, b) else ""}">{t}</span></span>'
    for n, (x, y, d, ic) in pts.items():
        bd = "2px solid var(--accent)" if n == on else "1px solid var(--edge)"
        lead = face(n, 32) if n in WHO else I(ic, 20, "sub")
        out += btn(lead + col(f'<span style="font-size: 15px; line-height: 20px; font-weight: 600">{n}</span>' + sub(d, "white-space: nowrap"), 0), f"position: absolute; left: {x}px; top: {y}px; transform: translate(-50%, -50%); min-height: 56px; padding: 4px 16px 4px 12px; box-sizing: border-box; border: {bd}; border-radius: 28px; background: var(--bg); display: flex; align-items: center; gap: 12px")
    return out
EDGES = [("무진", "하늬", "스승"), ("하늬", "라온", "옛 친구"), ("하늬", "북항", "고향"), ("하늬", "미르", "쫓는 목소리")]
def pick(st): return row(quiet("열기", "panel", "color: var(--on)", "open/Wiki") + quiet("연결", "link", "color: var(--on)") + icon("more", "더 보기"), 0, "position: absolute; background: var(--menu); border-radius: 28px; padding: 4px; box-shadow: 0 2px 12px #0000002e; " + st)
def o_nodes():
    pts = {"무진": (104, 280, "선장", ""), "하늬": (342, 280, "견습 항해사", ""), "라온": (580, 280, "밀수선 선장", ""), "북항": (222, 470, "장소", "pin"), "미르": (462, 470, "안개 목소리", "")}
    return side("board") + omain(bar(crumb("관계도"), saved() + icon("undo", "되돌리기") + icon("fit", "화면에 맞추기") + icon("word", "리스트로 보기") + icon("more", "더 보기")) + f'<div style="position: absolute; left: 12px; right: 12px; top: 72px; bottom: 12px; border-radius: 28px; background: var(--side)"></div>' + nodes(684, 704, pts, EDGES) + pick("left: 230px; top: 176px") + primary("페이지 추가", "plus", "position: absolute; right: 28px; bottom: 28px"))
EV = [("312년", "대소등", "바다의 등이 한꺼번에 꺼진 날"), ("318년경", "여름별 출항", "하늬가 처음 배에 오른다"), ("때 모름", "안개 목소리", "누가 먼저 들었는지 알 수 없다")]
def ev(sel=False, link=None): return "".join(item(f'<span style="width: 4.2em; flex: none; font-size: 15px; color: var(--sub); white-space: nowrap">{y}</span>', t, d, h=64, on=sel and i == 0, href=link if i == 0 else None) for i, (y, t, d) in enumerate(EV))
def evdoc(): return col(h1("대소등") + sub("사건 · 312년"), 2) + col(prop("때", "312년") + prop("장소", lk("안개해")) + prop("관련 인물", lk("무진"))) + col(h2("소개") + para("바다의 유리등이 한꺼번에 꺼진 날. 그날 이후 항로마다 등대선을 띄운다.") + adds(True))
def o_time(): return side("wiki") + omain(bar(crumb("위키", "타임라인"), icon("plus", "새 사건") + icon("more", "더 보기")) + row(tag(f'<div style="width: 300px; flex: none; box-sizing: border-box; padding: 12px 32px 0; align-self: stretch">{h1("타임라인")}<div style="height: 16px"></div>{col(ev(True))}</div>', "pane") + tag(f'<div style="flex: 1 1 0; min-width: 0; align-self: stretch; padding: 12px 32px 0; display: flex; flex-direction: column; gap: 16px">{evdoc()}</div>', "pane"), 0, "flex: 1 1 0; align-items: stretch"))
NOTES = [("등대선은 왜 이름이 계절일까", "여름별, 겨울섬… 조합의 관습?", "오늘"), ("안개 소리 자료", "링크 2 · 이미지 1", "어제"), ("2장 끝 대사 후보", "「문은 안에서 잠겨 있었어」", "12월 21일")]
SENT = ("늦봄호의 마지막 항해", "위키로 보냄", "12월 18일")   # 프로젝트로 보낸 메모
def when(t): return f'<span style="font-size: 13px; line-height: 20px; color: var(--sub)">{t}</span>'
def o_notes():
    top = row(h1("메모") + box(icon("plus", "새 메모", 20), "margin: 0 -14px 0 auto"), 0, "margin: -6px 0; flex: none")
    l = f'<div style="width: 300px; flex: none; box-sizing: border-box; padding: 12px 32px 0; display: flex; flex-direction: column">{top}<div style="height: 16px; flex: none"></div>' + "".join(item("", a, f"{c} · {b}", "", h=64, on=i == 0) for i, (a, b, c) in enumerate(NOTES)) + item("", SENT[0], f"{SENT[1]} · {SENT[2]}", "", h=64) + "</div>"
    r = '<div style="flex: 1 1 0; min-width: 0; padding: 12px 32px 0; display: flex; flex-direction: column; gap: 16px">' + col(h1("등대선은 왜 이름이 계절일까", 22) + when("오늘 고침"), 4) + para("여름별, 겨울섬, 늦봄. 조합이 배를 띄운 달에서 따온 것이라면, 이름이 없는 배는 언제 떠났을까.") + para("2장에서 라온이 먼저 묻게 하기.") + "</div>"
    return side("note") + omain(bar("", acts(pin="tack")) + row(l + r, 0, "flex: 1 1 0; align-items: stretch"))
INP, ALL = "「유리등 항로」에서 검색", "모든 프로젝트에서 검색"   # 자리글이 곧 찾는 범위
def srch(val="등불", ph=INP, id="q"): return row(field(ph, val, True, id, end=wipe() if val else ""), 8)
def scopes(ns, on=0):
    """검색 범위. 칩은 늘 넷, 같은 차례. 숫자는 폭 18인 칸 가운데에 서고(100부터 99+), 0이면 흐린 채 자리를 지킨다."""
    def one(i, t, n):
        c = btn(f'<span>{t}</span><span style="min-width: 18px; text-align: center; font-variant-numeric: tabular-nums">{"99+" if n > 99 else n}</span>', f"height: 48px; padding: 0 16px 0 20px; border-radius: 24px; font-size: 15px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; gap: 4px; flex: none; font-weight: 500; {'background: var(--on); color: var(--inv)' if i == on else 'background: var(--fill); color: var(--on)'}", extra=f' data-f="{"" if i == 0 else t}" aria-pressed="{"true" if i == on else "false"}"')
        return c if n else off(c)
    return row("".join(one(i, t, n) for i, (t, n) in enumerate(zip(("전체", "페이지", "원고", "메모"), ns))), 8, "flex: none").replace("<div", '<div role="group" aria-label="검색 범위"', 1)
HIT = lambda t: t.replace("등불", '<mark style="background: var(--p1); color: var(--on)">등불</mark>')
def hits(): return col(h2("페이지") + item(I("shield", 20, "sub"), HIT("등불조합"), "세력", h=64) + item(face("하늬", 32), "하늬", HIT("소속: 등불조합"), "", "open/Wiki", 64, last=True)) + col(h2("원고") + item(I("pen", 20, "sub"), HIT("「등불을 낮춰. 안개가 듣는다.」"), "2장 · 무진", h=64, last=True)) + quiet(ALL, edge="left")
def o_search(): return side("find") + omain(bar("", icon("x", "검색 닫기")) + body(srch() + scopes((3, 2, 1, 0)) + hits(), 48, 20))
def chip(t, on=False, st=""): return btn(f"<span>{t}</span>", f"height: 48px; padding: 0 20px; border-radius: 24px; font-size: 15px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; gap: 8px; flex: none; font-weight: 500; {'background: var(--on); color: var(--inv)' if on else 'background: var(--fill); color: var(--on)'}; {st}", extra=f' aria-pressed="{"true" if on else "false"}"')
def switch(on): return f'<span aria-hidden="true" style="width: 44px; height: 26px; border-radius: 13px; box-sizing: border-box; background: var(--{"on" if on else "bg"}); border: 2px solid var(--{"on" if on else "edge"}); display: flex; align-items: center; justify-content: {"flex-end" if on else "flex-start"}; padding: 0 3px; flex: none"><span style="width: 16px; height: 16px; border-radius: 8px; background: var(--{"inv" if on else "edge"})"></span></span>'
SET = [("drop", "테마", "탐정 · 기기 설정"), ("text", "글꼴", "기본"), ("home", "앱 아이콘", "열리는 책"), ("word", "용어", "기본"), ("web", "웹 연결", "연결 안 됨"), ("file", "모두 내보내기", ""), ("trash", "휴지통", ""), ("book", "정보", "")]
def setl(on=None, h=56): return "".join(item(I(i, 20, "sub"), a, "", b if on is None else "", h=h, on=on == a, last=j == len(SET)-1) for j, (i, a, b) in enumerate(SET))
def sizes(): return row("".join(chip(t, t == "보통", "flex: 1 1 0; text-align: center") for t in ("작게", "보통", "크게")), 8)
def o_settings():
    r = '<div style="flex: 1 1 0; min-width: 0; padding: 16px 32px 0; display: flex; flex-direction: column; gap: 20px">' + h2("글꼴") + col(say("하늬", "이건… 제 발자국이 아니에요."), 0, "background: var(--fill); border-radius: 24px; padding: 20px") + col("".join(item("", a, b, I("check", 20) if i == 0 else "", h=64, last=i == 2) for i, (a, b) in enumerate((("기본", "프리텐다드"), ("세리프", "본문만 본명조"), ("고딕", "나눔고딕"))))) + "</div>"
    return side("set") + omain(bar("") + row(f'<div style="width: 300px; flex: none; box-sizing: border-box; padding: 12px 32px 0">{h1("설정")}<div style="height: 12px"></div>{col(setl("글꼴"))}</div>' + r, 0, "flex: 1 1 0; align-items: stretch"))

# ── 접은 화면 ────────────────────────────────────────────
def c_home(): return main(cbar("", icon("search", "검색", href="cover/Search") + icon("more", "더 보기"), menu=True) + body(h1("프로젝트") + resume(True) + col(h2("모든 프로젝트") + "".join(item(I("book", 22, "sub"), a, b, I("staron", 20, "gold") if i == 0 else "", "cover/Overview", 64) for i, (a, b) in enumerate((("유리등 항로", "원고 3장 · 오늘"), ("겨울 우편국", "원고 1장 · 12월 20일"), ("이름 없는 도시", "페이지 2 · 11월 30일")))) + quiet("새 프로젝트", "plus", edge="left")), 24, 24))
def c_first(): return main(cbar("", icon("more", "더 보기"), menu=True) + body(h1("프로젝트") + '<div style="flex: 1 1 0"></div>' + col(h1("첫 이야기", 22) + para("이름만 정하면 바로 쓰기", "color: var(--sub)"), 8) + col(primary("새 프로젝트", "plus") + second("예시로 둘러보기", "book") + quiet("가져오기", "file", "justify-content: center"), 8), 24, 24, "padding-bottom: 32px"))
def c_drawer():
    return main(cbar("유리등 항로", "", menu=True)) + '<div style="position: absolute; inset: 0; background: #00000066"></div><div style="position: absolute; left: 0; top: 0; bottom: 0; display: flex">' + side("over", 320) + "</div>"
def c_over(): return main(cbar("", icon("search", "검색", href="cover/Search") + icon("staron", "즐겨찾기 끄기", c="gold") + icon("more", "더 보기"), menu=True) + body(col(h1("유리등 항로") + para("안개 바다를 건너는 등대선의 견습 항해사 이야기.", "font-size: 15px; line-height: 24px; color: var(--sub)"), 8) + primary("1장 이어 쓰기", href="cover/Write") + col(h2("원고", icon("plus", "새 장", 20, "sub")) + "".join(item("", a, "", c or "비어 있음", "cover/Write" if i == 0 else None, 48) for i, (a, b, c) in enumerate(CHAP))) + col(h2("위키", icon("plus", "새 페이지", 20, "sub", "cover/NewDoc")) + "".join(item(I(i, 20, "sub"), a, "", n, "cover/WikiList" if a == "인물" else None, 48) for i, a, d, n in CATS)), 24, 16))
def c_write(): return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Overview") + body(col(lines(2), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24))
def c_peek(): return c_write() + scrim(row(person(22, 48) + box(icon("full", "전체 페이지", 20, href="cover/Wiki"), "margin: 0 -14px 0 auto"), 0) + box(col(props(3), st="margin-top: 8px") + para(INTRO, "font-size: 15px; line-height: 24px; margin-top: 8px") + col(h2("관계") + rels(False), st="margin-top: 12px"), "flex: 1 1 0; min-height: 0; overflow: hidden; margin: 0 -24px; padding: 0 24px", extra=' data-scroll="down"'), 480, "하늬")
def blockmenu(cont=False):
    """블록을 꾹 눌렀을 때의 메뉴. cont = 얼굴이 그려지지 않은 이어진 대사: 얼굴을 누를 수 없으므로 「화자 변경」이 더 있다."""
    m = "".join(btn(I(i, 20, c) + f"<span>{t}</span>", f"display: flex; align-items: center; gap: 12px; min-height: 48px; padding: 0 16px; width: 100%; box-sizing: border-box; font-size: 15px; {'color: var(--danger)' if c == 'danger' else ''}") for i, t, c in (("pen", "편집", "sub"), *([("user", "화자 변경", "sub")] if cont else []), ("text", "지침으로 전환", "sub"), ("plus", "아래에 추가", "sub"), ("swap", "옮기기", "sub"), ("trash", "삭제", "danger")))
    return f'<div role="menu" style="position: absolute; width: 232px; background: var(--menu); border-radius: 24px; padding: 8px 0; box-shadow: 0 4px 24px #0000002e">{m}</div>'
def c_block():
    return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Overview") + body(col(lines(2, 5) + over(say("하늬", "이건… 제 발자국이 아니에요.", True), blockmenu()) + lines(6), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24))
def c_edit(): return main(cbar("1장 · 첫 번째 등", saved("저장 중") + icon("more", "더 보기"), "cover/Overview") + body(col(lines(2, None, 5), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24, True, val="이건… 제 발자국이 아니에요."))
def c_empty(): return main(cbar("3장 · 북항의 밤", icon("more", "더 보기"), "cover/Overview") + body('<div style="flex: 1 1 0"></div>' + col(h1("북항의 밤", 22) + para("아래에 첫 줄 입력 · 얼굴을 눌러 화자 전환", "color: var(--sub)"), 8), 24, st="padding-bottom: 24px") + composer(24, mode="장면"))
def c_wikilist(): return main(cbar("", icon("search", "검색", href="cover/Search") + icon("plus", "새 인물", href="cover/NewDoc") + icon("more", "더 보기"), "cover/Overview") + body(h1("인물") + col(h2("등불조합") + item(face("하늬", 40), "하늬", "견습 항해사", "", "cover/Wiki", 64) + item(face("무진", 40), "무진", "「여름별」의 선장", h=64, last=True)) + col(h2("밀수선단") + item(face("라온", 40), "라온", "밀수선 선장", h=64, last=True)) + col(h2("소속 없음") + item(face("미르", 40), "미르", "안개 속의 목소리", h=64, last=True)), 24, 16))
def c_wiki(intro=None, notes=""): return main(cbar("", acts(), "cover/WikiList") + body(person() + props(add=True) + col(h2("소개") + (intro or para(INTRO)) + adds()) + notes + col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + rels()) + col(h2("백링크") + seen()), 24, 12, go="down"))
def blocktools(): return '<footer style="flex: none; padding: 4px 8px; display: flex; justify-content: space-between">' + "".join(btn(I(i, 20) + f'<span style="font-size: 13px; line-height: 18px">{t}</span>', "flex: 1 1 0; height: 56px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px") for i, t in (("plus", "블록"), ("link", "링크"), ("note", "각주"), ("text", "전환"), ("down", "닫기"))) + "</footer>"
CARET = '<span style="display: inline-block; width: 2px; height: 20px; background: var(--accent); vertical-align: -4px; margin-left: 1px"></span>'
KB = '<div style="flex: none; height: 260px; background: var(--fill); display: flex; align-items: center; justify-content: center">' + sub("키보드 자리") + "</div>"
def c_wikiedit():
    cur = CARET
    tool = blocktools()
    sug = col("".join(item(I(i, 20, "sub"), a, "", b, h=48, last=j == 2) for j, (i, a, b) in enumerate((("shield", "등불조합", "세력"), ("word", "유리등", "용어"), ("plus", "「등」 새 페이지 만들기", "")))), 0, "background: var(--menu); border-radius: 24px; padding: 4px 20px; box-shadow: 0 4px 24px #0000002e; ")
    kb = KB
    return main(cbar("하늬", acts("저장 중", ""), "cover/Wiki") + body(h2("소개") + para("등대선 「여름별」의 막내. [[등" + cur) + sug, 24, 12) + tool + kb)
def c_nodes():
    pts = {"무진": (108, 230, "선장", ""), "하늬": (238, 370, "견습 항해사", ""), "라온": (367, 230, "밀수선 선장", ""), "북항": (108, 530, "장소", "pin"), "미르": (367, 530, "안개 목소리", "")}
    return main(gbar() + '<div style="position: absolute; left: 12px; right: 12px; top: 64px; bottom: 12px; border-radius: 28px; background: var(--side)"></div>' + nodes(475, 751, pts, EDGES) + pick("left: 28px; bottom: 28px") + btn(I("plus", 24), "position: absolute; right: 28px; bottom: 28px; width: 56px; height: 56px; border-radius: 28px; background: var(--on); color: var(--inv); display: flex; align-items: center; justify-content: center", "페이지 추가"))
def c_time(): return main(cbar("", icon("search", "검색", href="cover/Search") + icon("plus", "새 사건") + icon("more", "더 보기"), "cover/Overview") + body(h1("타임라인") + col(ev()) + quiet("새 사건", "plus", edge="left"), 24, 12))
def c_notes(): return main(cbar("", icon("search", "검색", href="cover/Search") + icon("more", "더 보기"), menu=True) + body(h1("메모") + col("".join(item("", a, b, c, h=64) for a, b, c in (*NOTES, SENT))), 24, 12) + f'<footer style="flex: none; padding: 16px">{row(field("메모 추가", id="memo") + sendb("", "메모 저장"), 8)}</footer>')
def c_search(): return main(cbar("검색", "", "cover/Overview") + body(srch() + scopes((3, 2, 1, 0)) + hits(), 24, 20))
def group(xs): return col(xs, 0, "background: var(--fill); border-radius: 24px; padding: 4px 16px")
def srw(i, a, b="", x="", c="sub", href=None): return item(I(i, 20, c), f'<span style="color: var(--{"danger" if c == "danger" else "on"})">{a}</span>', b, x, h=56, href=href)
def c_settings(): return main(cbar("", "", menu=True) + body(h1("설정") + group(srw("drop", "테마", "", "탐정 · 기기 설정", href="cover/Theme") + srw("text", "글꼴", "", "기본", href="cover/Font") + srw("home", "앱 아이콘", "", "열리는 책", href="cover/AppIcon") + srw("word", "용어", "", "기본", href="cover/Term")) + group(srw("web", "웹 연결", "", "연결 안 됨", href="cover/SettingsWeb") + srw("file", "모두 내보내기") + srw("trash", "휴지통", "", "2", href="cover/Trash")) + group(srw("book", "정보", "", "1.0.0.0", href="cover/About")), 24, 16))
def pickbox(t, c="on", label=""): return btn(f'<span style="flex: 1 1 0; color: var(--{c})">{t}</span>' + I("down", 20, "sub"), "height: 48px; width: 100%; border: 1px solid var(--edge); border-radius: 24px; padding: 0 16px 0 20px; display: flex; align-items: center; font-size: 17px; box-sizing: border-box", label)
def c_new(base=None, proj=""):
    k = '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">' + "".join(chip(t, t == "인물", "width: 100%; text-align: center") for t in ("장", "인물", "장소", "세력", "용어", "사건")) + "</div>"
    lab = lambda t, f: col(f'<span style="font-size: 15px; font-weight: 600">{t}</span>' + row(f, 0), 8)
    return (base or c_over()) + scrim(col(h1("새 페이지", 22) + (lab("프로젝트", pickbox(proj, label=f"프로젝트: {proj}")) if proj else "") + k + lab("이름", field("이름", "소라", True, "nm")) + lab("한 줄 설명 (선택)", field("예: 북항의 등지기", id="ds")) + lab("소속 (선택)", pickbox("고르지 않음", "sub")) + primary("만들기", st="width: 100%; box-sizing: border-box"), 16), None, "새 페이지")
HIDE = lambda: srw("lock", "숨기기", "기기 잠금으로 열기", href="cover/AskHide")   # 스위치가 아니라 누르는 줄: 확인 창을 거친다
def c_project():
    return main(cbar("프로젝트 설정", "", "cover/Overview") + body(group(srw("text", "유리등 항로", "안개 바다를 건너는 등대선의 견습 항해사 이야기.") + srw("image", "커버", "", "없음") + srw("word", "페이지 종류", "", "5개")) + group(srw("star", "즐겨찾기", "", switch(True)) + srw("user", "인물 색", "원고와 관계도에 옅은 색으로 표시", switch(True))) + group(srw("file", "내보내기") + srw("book", "보관함으로 이동") + HIDE() + srw("trash", "삭제", c="danger", href="cover/AskProject")), 24, 16))
def c_hidden(): return main(cbar("숨긴 프로젝트", "", "cover/Home") + body('<div style="flex: 1 1 0"></div>' + col(I("lock", 28, "sub") + h1("잠김", 22) + para("지문이나 기기 잠금으로 열기 · 5분 뒤 다시 잠김", "color: var(--sub)"), 8) + primary("열기", "open", href="cover/HiddenList") + '<div style="flex: 1 1 0"></div>', 24, 24))
def banner(ic, t, act, st=""): return row(I(ic, 20, "sub") + f'<span style="flex: 1 1 0; font-size: 15px; line-height: 22px">{t}</span>' + btn(act, "height: 48px; padding: 0 16px; font-size: 15px; font-weight: 600; text-decoration: underline; text-underline-offset: 3px; flex: none"), 12, "background: var(--fill); border-radius: 24px; padding: 4px 4px 4px 16px; margin: 8px 24px 0; flex: none; " + st)
def c_read(*b):
    """읽기 전용: 글은 그대로 두고 입력 막대가 있던 칸에만 알림"""
    return main(cbar("1장 · 첫 번째 등", icon("more", "더 보기"), "cover/Overview") + body(col(lines(2), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + f'<footer style="flex: none; height: 116px; box-sizing: border-box; padding: 0 24px; display: flex; align-items: center">{banner(*b, "margin: 0; flex: 1 1 0; ")}</footer>')
def c_fail(): return main(cbar("1장 · 첫 번째 등", saved("저장 안 됨") + icon("more", "더 보기"), "cover/Overview") + banner("file", "저장 공간 부족 · 쓴 글은 화면에 그대로", "다시 저장") + body(col(lines(2), 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24))
def toast(t, act, pos=""): return row(f'<span style="flex: 1 1 0">{t}</span>' + btn(act, "height: 48px; padding: 0 16px; font-weight: 600"), 8, f"box-sizing: border-box; border-radius: 28px; padding: 4px 8px 4px 24px; background: var(--on); color: var(--inv); {pos}")
def dialog(t, d, act, pos="", ink=False, back=None, go=None):
    """확인 창. 빨강은 삭제에만, 복원 · 숨기기 · 숨김 해제는 ink=True(먹). 제목–설명 16, 설명–버튼 24."""
    return f'<section role="dialog" aria-label="{t}" style="{pos}box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px; display: flex; flex-direction: column; gap: 16px">' + h1(t, 22) + para(d, "font-size: 15px; line-height: 24px; color: var(--sub)") + row(second("취소", st="flex: 1 1 0", href=back) + primary(act, st="flex: 1 1 0" + ("" if ink else "; background: var(--danger)"), href=go), 8, "margin-top: 8px") + "</section>"
def asked(base, t, d, act, ink=False, w=None, back=None, go=None):
    """화면 위에 확인 창. 접은 화면은 좌우 32, 펼친 화면은 폭 400. 높이가 달라도 늘 가운데."""
    return base + f'<div style="position: absolute; inset: 0; background: #00000066; padding: 0 32px; display: flex; align-items: center; justify-content: center">' + dialog(t, d, act, f"width: {w}px; flex: none; " if w else "flex: 1 1 0; min-width: 0; ", ink, back, go) + "</div>"
def c_delete(): return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Overview") + body(col(lines(2, 5) + lines(6) + '<div style="height: 46px"></div>', 16), 24, st="justify-content: flex-end; padding-bottom: 16px") + composer(24)) + toast("대사 삭제됨", "되돌리기", "position: absolute; left: 24px; right: 24px; bottom: 128px; ")
