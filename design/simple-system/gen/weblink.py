"""19 웹 연결: 설정에 들어가지 않고 있던 화면에서 잇는다. 스캔한 뒤로는 아래의 판 하나가 찾는 중 → 확인 → 연결하는 중을 거쳐 막대로 줄어든다.
빛은 이 판의 둘레만 탄다. 움직이는 판은 anim/link.py, 글과 치수는 두 곳이 여기 것을 함께 쓴다."""
from lib import *; from screens import *
import screens as s, net as nt, glow as gw, home as hm, extra as x, flow as fl, spec as d, sep, lux
W1, H1, H2, HB = 459, 240, 312, 64   # 판의 폭(접은 화면) · 높이 · 자세히 볼 때 · 막대일 때
WHO_ = "크롬 · 맥"
# 단계: (제목, 이름 옆 한 줄, 설명, 왼쪽 버튼, 오른쪽 버튼, 오른쪽을 누를 수 있음)
STAGE = {
 "addr": ("컴퓨터에서 웹 버전 열기", nt.SITE, "열린 화면의 QR을 스캔하면 연결 · 글은 이 기기에만 저장", "주소 보내기", "QR 스캔", True),
 "find": ("브라우저를 찾는 중", "방금 스캔한 QR", "최대 30초 · 컴퓨터의 웹 버전은 열어 둔 채로", "취소", "연결", False),
 "ask": ("이 브라우저와 연결", WHO_, "연결하는 동안 여기서는 읽기 전용 · 직접 띄운 QR이 아니면 취소", "취소", "연결", True),
 "join": ("연결하는 중", WHO_, "같은 와이파이부터 · 안 되면 모바일 데이터", "취소", "연결", False),
 "fail": ("브라우저를 찾지 못함", "컴퓨터의 QR이 바뀌었을 수 있음", "QR은 5분마다 새로 바뀜 · 컴퓨터 화면의 새 QR로 다시", "닫기", "다시 스캔", True)}
LIVE = ("웹에서 편집 중", WHO_ + " · 여기서는 읽기 전용", "연결 끊기")
P["scan"] = '<path d="M4 8.500V6.500A2.500 2.500 0 0 1 6.500 4h2M15.500 4h2A2.500 2.500 0 0 1 20 6.500v2M20 15.500v2a2.500 2.500 0 0 1-2.500 2.500h-2M8.500 20h-2A2.500 2.500 0 0 1 4 17.500v-2M8 12h8"/>'
_M = "linear-gradient(to top,#000 0,var(--foot) 14px,var(--foot) var(--z),var(--cap) calc(var(--z) + 48px),transparent calc(var(--z) + 140px)),linear-gradient(to right,#000 5px,transparent 20px),linear-gradient(to left,#000 5px,transparent 20px),linear-gradient(to bottom,#000 5px,transparent 20px)"
LQ = f".lq{{position:absolute;inset:0;overflow:hidden;border-radius:inherit;pointer-events:none;--z:32px;-webkit-mask:{_M};mask:{_M}}}.lq canvas{{position:absolute;left:0;top:0;width:100%;height:100%}}\n.wd{{position:relative}}.wd::after{{content:\"\";position:absolute;right:9px;top:9px;width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 2px var(--bg)}}\n"
SH = "box-shadow: 0 0 0 1px var(--line), 0 4px 24px #0000002e"
def lit(w, h, z=32, **o): return f'<div data-free class="lq" aria-hidden="true" style="--z: {z}px">' + "".join(lux.tag(w, h, k, cls="lk"[k], tm=6, **o) for k in (0, 1)) + "</div>"
GLOW = {"addr": None, "fail": None, "find": dict(k=.9, bx=.72, bw=.17, ba=.7), "ask": dict(k=.62), "join": dict(k=1, lv=.12, loc=1, head=.42), "live": dict(k=.5), "more": dict(k=.5)}
def disc(z=48, i="web"): return f'<span aria-hidden="true" class="di" style="width: {z}px; height: {z}px; border-radius: 50%; background: var(--fill); display: flex; align-items: center; justify-content: center; flex: none">{I(i, 24)}</span>'
def off(t, st): return second(t, st=st, c="sub").replace("<button ", '<button aria-disabled="true" ', 1)
def head(t, w, z=22): return col(h1(t, z) + sub(w, "font-size: 14px; line-height: 20px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap"), 0, "min-width: 0; flex: 1 1 0")
def plate(k, w=W1, at="left: 8px; bottom: 8px", desc=None, more="", href=(None, None)):
    """판 하나. 어느 단계에서든 이름 · 설명 · 버튼의 자리가 같다."""
    t, who, p, a, b, on = STAGE[k]; f = "flex: 1 1 0"; h = H1 + (56 if more else 0); g = GLOW[k]
    return (f'<section role="dialog" aria-label="{t}" style="position: absolute; {at}; width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 28px; background: var(--sheet); {SH}">' + (lit(w, h, **g) if g else "")
            + f'<div style="position: relative; height: 100%; box-sizing: border-box; padding: 24px; display: flex; flex-direction: column; gap: 16px">{row(disc(i="alert" if k == "fail" else "web") + head(t, who), 16)}{para(desc or p, "font-size: 15px; line-height: 24px; color: var(--sub); min-height: 48px")}{more}<div style="flex: 1 1 0; margin: -8px 0"></div>'
            + row(second(a, st=f, href=href[0]) + (primary(b, st=f, href=href[1]) if on else off(b, f)), 8) + "</div></section>")
def strip(w=443, st=""):
    """이어진 뒤의 막대. 글은 본문 색뿐(빛 위), 누르면 자세히."""
    a, b, c = LIVE
    return (f'<div style="position: relative; width: {w}px; height: {HB}px; border-radius: 28px; background: var(--sheet); {SH}; flex: none; {st}">{lit(w, HB, HB, **GLOW["live"])}<div style="position: relative; height: 100%; box-sizing: border-box; padding: 0 8px; display: flex; align-items: center; gap: 8px">'
            + col(btn(disc() + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 600">{a}</span>' + sub(b, "color: var(--on)"), 0, "min-width: 0; align-items: flex-start"), "width: 100%; box-sizing: border-box; height: 56px; padding: 0 12px; border-radius: 28px; display: flex; align-items: center; gap: 12px", "웹 연결 자세히", "cover/LinkMore"), 0, "flex: 1 1 0; min-width: 0; margin-left: -12px")
            + second(c) + "</div></div>")
def info(name, d_, act=""): return row(col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{name}</span>' + sub(d_), 0, "flex: 1 1 0; min-width: 0") + act, 12, "height: 56px")
def rows(mobile=False):
    q = lambda t, label: quiet(t, st="font-weight: 600; color: var(--on)", edge="right", label=label)
    return (info("연결 방법", "모바일 데이터 · 「주변 기기」 권한 없음", q("켜기", "주변 기기 권한 켜기")) if mobile else info("연결 방법", "같은 와이파이")) + info("숨긴 프로젝트", "웹에서 안 보임", q("웹에서 열기", "숨긴 프로젝트를 웹에서 열기"))
def detail(w=W1, at="left: 8px; bottom: 8px", mobile=False):
    f = "flex: 1 1 0"
    return (f'<section role="dialog" aria-label="웹 연결" style="position: absolute; {at}; width: {w}px; height: {H2}px; box-sizing: border-box; border-radius: 28px; background: var(--sheet); {SH}">{lit(w, H2, **GLOW["more"])}<div style="position: relative; height: 100%; box-sizing: border-box; padding: 24px; display: flex; flex-direction: column; gap: 16px">'
            + row(disc() + head(LIVE[0], LIVE[1]), 16) + col(rows(mobile), 0) + '<div style="flex: 1 1 0; margin: -8px 0"></div>' + row(second("닫기", st=f) + primary("연결 끊기", st=f), 8) + "</div></section>")
DIM = '<div style="position: absolute; inset: 0; background: #00000066"></div>'
ON = lambda: icon("web", "웹 연결됨", href="cover/LinkMore").replace("<a ", '<a class="wd" ', 1)
# ── 화면 ────────────────────────────────────────────────
def footer(pad, w): return f'<footer style="flex: none; height: 116px; box-sizing: border-box; padding: 0 {pad}px; display: flex; align-items: center">{strip(w)}</footer>'
TOP = lambda: s.cbar("1장 · 첫 번째 등", icon("more", "더 보기"), "cover/Overview")
READ = lambda: s.body(col(s.lines(2), 16), 24, st="justify-content: flex-end; padding-bottom: 16px")
def c_live(): return s.main(TOP() + READ() + footer(16, 443))
def o_live(): return hm.ground(s.side("c1") + s.omain(s.bar(s.crumb("원고", "1장"), icon("panel", "사이드 보기") + icon("more", "더 보기")) + s.write_body(48) + footer(48, 572)))
def on(k, base=s.c_write, **q): return lambda: base() + DIM + plate(k, **q)
def c_menu():
    b = s.c_write().replace('aria-label="더 보기"', 'aria-label="더 보기" data-anchor', 1)
    return b + x.menu([("web", "웹 연결", "sub", 0), ("pen", "장 이름 변경", "sub", 0), ("file", "내보내기", "sub", 0)], "right: 12px; top: 64px;")
def c_first(): return s.c_write() + DIM + plate("ask", desc="다음 창에서 「주변 기기」를 허용하면 같은 와이파이로 연결 · 직접 띄운 QR이 아니면 취소")
def keep(on_=False): return row(col('<span style="font-size: 15px; line-height: 22px; font-weight: 500">이 컴퓨터 기억</span>' + sub("다음부터 스캔 없음 · 30일 안 쓰면 지워짐"), 0, "flex: 1 1 0; min-width: 0") + switch(on_), 12, "min-height: 48px")
def c_keep(): return s.c_write() + DIM + plate("ask", more=keep())
def c_home(): return hm.c_main()
def c_homelive(): return hm.c_main(link=ON()) + f'<div style="position: absolute; left: 16px; bottom: 16px">{strip()}</div>'
def c_more(): return c_live() + DIM + detail()
def c_mobile(): return c_live() + DIM + detail(mobile=True)
def o_ask(): return hm.ground(s.o_write()) + DIM + plate("ask", 480, "left: 350px; bottom: 16px")
def c_lost(): return nt.n_lost()
def setrows():
    """설정에 남는 것: 방법과 권한뿐. 연결은 어디서든."""
    q = lambda t, label: quiet(t, st="font-weight: 600; color: var(--on)", edge="right", label=label)
    r = lambda i, a, b, act="": row(I(i, 20, "sub") + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{a}</span>' + sub(b), 0, "flex: 1 1 0; min-width: 0") + act, 12, "min-height: 64px")
    return s.group(r("web", "연결 방법", "같은 와이파이부터 · 안 되면 모바일 데이터") + r("link", "「주변 기기」 권한", "없으면 모바일 데이터만 사용", q("켜기", "주변 기기 권한 켜기")) + r("lock", "숨긴 프로젝트", "웹에서 안 보임 · 연결한 뒤 막대를 눌러 열기")) + second("웹 연결", "web", fl.W100, "cover/LinkFind") + para("메인 홈의 위 막대와 프로젝트의 더 보기에서도 연결", "font-size: 15px; line-height: 24px; color: var(--sub)")
def c_set(): return s.main(s.cbar("웹 연결", "", "cover/Settings") + s.body(setrows(), 24, 16))
def o_set(): return nt.rich("웹 연결", setrows())
# ── 규격 ────────────────────────────────────────────────
def path_(name, n, xs, note=""):
    """누르는 길 한 줄. 겨누는 일은 아이콘으로."""
    chip_ = lambda t: f'<span style="height: 40px; padding: 0 16px; border-radius: 20px; background: var(--fill); font-size: 15px; display: flex; align-items: center; gap: 8px; white-space: nowrap">{I("scan", 20) if t == "스캔" else ""}{t}</span>'
    return row(col(d.b(name) + sub(note), 0, "width: 240px; flex: none") + f'<span style="width: 72px; flex: none; font-size: 28px; line-height: 36px; font-weight: 700">{n}번</span>' + row(I("right", 16, "sub").join(chip_(t) for t in xs), 8, "flex-wrap: wrap"), 16, "min-height: 64px")
def mini(k, t, sub_, h=H1):
    g = GLOW[k]; w = W1 if k != "live" else 443; z = 248 / w
    return col(f'<div class="sl gw cv-light" aria-hidden="true" data-free style="width: 248px; height: {round(H1 * z)}px; display: flex; align-items: flex-end"><div style="width: 248px; height: {round(h * z)}px; position: relative; border-radius: 16px; background: var(--sheet); box-shadow: 0 0 0 1px var(--line); overflow: hidden">' + (lux.tag(w, h, 0, z=z, cls="x", tm=6, **g) if g else "") + "</div></div>" + col(d.b(t) + sub(sub_), 0), 12, "min-width: 0")
def spec():
    b = d.b; T = lambda hd, rs, c: d.table(hd, rs, c)
    return d.doc("웹 연결", "설정에 들어가지 않고 있던 화면에서 · 스캔한 뒤로는 판 하나",
      d.sec("누르는 횟수", col(path_("지금 앱", 4, ("사이드바", "웹에 연결", "설정의 웹에 연결", "스캔", "연결"), "프로젝트 안에서는 홈으로 나온 뒤 시작") + path_("새 흐름 · 메인 홈", 2, ("웹 연결", "스캔", "연결"), "처음 한 번은 주소 안내가 더 있음") + path_("새 흐름 · 프로젝트 안", 3, ("더 보기", "웹 연결", "스캔", "연결"), "보던 화면 그대로") + path_("고를 것 · 기억한 컴퓨터", 1, ("웹 연결",), "메인 홈에서 · 스캔 없음"), 4), "스캔은 겨누기만 하면 되므로 횟수에서 뺌"),
      d.sec("시작하는 자리", T(("자리", "접은 화면", "펼친 화면"), [(b("메인 홈"), "위 막대의 웹 연결", "사이드바의 웹 연결"), (b("프로젝트 안"), "더 보기의 맨 위", "더 보기의 맨 위"), (b("설정"), "연결 방법과 권한 · 웹 연결 버튼도 하나", "같음"), (b("이어진 동안"), "어느 화면에서든 아래의 막대 · 메인 홈의 아이콘에 점", "같음")], "160px minmax(0, 1fr) minmax(0, 1fr)")),
      d.sec("한 판에서 이어지는 단계", row(mini("find", "찾는 중", "빛이 좌우로 훑음") + mini("ask", "확인", "빛이 잔잔히 머묾") + mini("join", "연결하는 중", "빛이 양옆으로 오름") + mini("live", "편집 중", "한 바퀴 돌고 낮게 가라앉음", HB), 48, "align-items: flex-start") + T(("단계", "제목", "설명", "왼쪽", "오른쪽"), [(b(n), STAGE[k][0], sub(STAGE[k][2], "font-size: 14px; line-height: 20px"), STAGE[k][3], STAGE[k][4] + ("" if STAGE[k][5] else " · 흐리게")) for n, k in (("주소", "addr"), ("찾는 중", "find"), ("확인", "ask"), ("연결하는 중", "join"), ("찾지 못함", "fail"))] + [(b("편집 중"), LIVE[0], sub("막대로 줄어 아래에 남음 · 누르면 자세히", "font-size: 14px; line-height: 20px"), "", LIVE[2])], "112px 200px minmax(0, 1fr) 120px 140px"), "이름 · 설명 · 버튼의 자리는 모든 단계에서 같음 · 취소는 늘 왼쪽이라 잘못 누를 일이 없음"),
      d.sec("흐름의 규칙", T(("상황", "규칙"), [(b("누르자마자"), "QR 스캐너 · 주소를 아직 본 적이 없으면 주소 안내부터"), (b("스캐너를 닫음"), "주소 안내로 · 웹 버전을 아직 안 열었을 때"), (b("확인"), "빼지 않음 · 남이 보낸 QR로 이어지는 일을 막는 자리 · 뜬 뒤 0.3초는 누름을 받지 않음"), (b("권한 창"), "「주변 기기」는 연결을 누른 뒤 처음 한 번 · 거절해도 모바일 데이터로 연결"), (b("다른 화면으로 옮김"), "판과 막대는 따라감 · 찾는 중에도 다른 일 가능"), (b("바깥을 누름"), "확인 전에는 취소, 자세히에서는 막대로"), (b("이어지는 범위"), "앱의 모든 프로젝트 · 숨긴 것은 빼고"), (b("편집 중"), "휴대폰은 읽기 전용 · 웹에서 쓴 글이 바로 보임")], "180px minmax(0, 1fr)")),
      d.sec("막대의 자리", T(("화면", "자리"), [(b("원고"), "읽기 전용이라 비는 입력 막대의 칸 · 글의 자리는 그대로"), (b("그 밖의 화면"), "아래에서 16 띄움 · 펼친 화면은 본문의 가운데, 폭 480"), (b("크기"), "높이 64 · 판은 240 · 자세히는 312")], "180px minmax(0, 1fr)")),
      d.sec("끊김과 실패", T(("까닭", "보이는 글", "할 일"), [(b("다른 QR"), "Civilight의 QR이 아님", "다시 스캔"), (b("인터넷 없음"), "인터넷 연결 없음", "다시 시도"), (b("30초 동안 답 없음"), "브라우저를 찾지 못함 · 컴퓨터의 QR이 바뀌었을 수 있음", "다시 스캔"), (b("확인이 늦음"), "확인 시간이 지남 · 컴퓨터에 새 QR 표시", "다시 스캔"), (b("연결 실패"), "연결하지 못함 · 같은 와이파이인지 확인", "다시 시도"), (b("스캐너 준비 중"), "QR 스캐너를 받는 중 · 처음 한 번", "취소"), (b("편집 중에 끊김"), "막대가 알림으로 · 받은 글까지 저장됨 · 바로 입력 가능", "다시 연결")], "180px minmax(0, 1fr) 160px"), "까닭 한 줄과 할 일 하나 · 신호, 채널, 영어 오류 이름은 쓰지 않음"),
      d.sec("고를 것 · 이 컴퓨터 기억", T(("", ""), [(b("좋아지는 것"), "두 번째부터 한 번 누름 · 스캔과 확인 없음"), (b("조건"), "컴퓨터에 웹 버전이 열려 있어야 함 · 앱과 웹을 함께 고쳐야 함"), (b("안전"), "처음에는 꺼짐 · 켤 때만 기억 · 30일 안 쓰면 지워짐 · 설정에서 지우기 · 숨긴 프로젝트는 매번 기기 잠금"), (b("공용 컴퓨터"), "켜지 않음 · 스위치 아래에 까닭 표시")], "180px minmax(0, 1fr)"), "없어도 새 흐름은 그대로 동작"),
      d.sec("빛", T(("", ""), [(b("자리"), "판의 둘레만 · 뒤 화면과 사이드바에는 닿지 않음 · 메인 홈의 빛은 그동안 꺼짐"), (b("시작"), "스캔한 뒤부터 · 스캐너는 안드로이드의 화면이라 꾸밀 수 없음"), (b("글과 함께"), "빛만으로 알리지 않음 · 단계의 글이 늘 있음"), (b("동작 줄이기"), "훑음 · 오름 · 도는 빛 없음 · 켜지고 꺼지기만")], "180px minmax(0, 1fr)")))
LIVE_AT = (sep.on(c_live), dict(css=sep.LINE + hm.HM + gw.GCSS + LQ, root="sl gw"), (475, 751))   # 5쪽에도 같은 화면
def boards(SP, C, O):
    from anim import link as al
    S = lambda f: sep.on(f); ST = dict(css=sep.LINE + hm.HM + gw.GCSS + LQ, root="sl gw"); STH = dict(ST, root="sl gw hm"); DK = lambda q: dict(q, dark=True)
    c = lambda p, t, f, q=ST: (f"cover/{p}", t, S(f), q, C)
    return [("규격", [("link/Spec", "웹 연결", S(spec), dict(css=sep.LINE + gw.GCSS), None)]), *al.BOARDS,
      ("시작하는 자리", [c("LinkHome", "메인 홈 · 위 막대", lambda: gw.put(hm.c_main(), gw.light()), STH), c("LinkMenu", "프로젝트 안 · 더 보기", c_menu), c("LinkAddr", "주소 안내", on("addr"))]),
      ("판의 단계", [c("LinkFind", "찾는 중", on("find")), c("LinkAsk", "확인", on("ask")), c("LinkFirst", "확인 · 처음 한 번", c_first), c("LinkJoin", "연결하는 중", on("join")), c("LinkFail", "찾지 못함", on("fail"))]),
      ("이어진 뒤", [c("Web", "원고", c_live), c("LinkOn", "메인 홈", c_homelive, STH), c("LinkMore", "자세히", c_more), c("LinkMobile", "자세히 · 권한 없음", c_mobile), c("WebLost", "끊겼을 때", c_lost)]),
      ("어둡게 · 펼친 화면", [("dark/CoverLinkFind", "찾는 중 · 어둡게", S(on("find")), DK(ST), C), ("dark/CoverWeb", "원고 · 어둡게", S(c_live), DK(ST), C), ("open/LinkAsk", "확인", S(o_ask), ST, O), ("open/LinkOn", "원고", S(o_live), ST, O)]),
      ("고를 것 · 이 컴퓨터 기억", [c("LinkKeep", "확인 창의 스위치", c_keep)])]
