"""11 설정의 남은 화면: 웹 연결의 단계 · 실패, 용어, 앱 아이콘, 정보와 라이선스, 가져온 테마의 대비."""
import json, pathlib
from lib import *; from screens import *; import extra as x, spec as d
from flow import W100; from spec import b
import ic; from ic.base import tile, LIGHT
SITE = "lenticualrstone.github.io/civilight-pro"
# ── 웹 연결: 제목 · 세 단계 · 버튼의 자리는 모든 상태에서 같다
STEP = (("컴퓨터에서 웹 버전 열기", SITE), ("QR 스캔", "컴퓨터 화면의 QR"), ("브라우저 확인", "이름이 맞으면 연결"))
def steps(done, now=None, bad=None):
    def r(i, t, s):
        on = i == now; ok = i < done; er = i == bad
        dot = I("alert" if er else "check", 20, "danger" if er else "") if er or ok else str(i + 1)
        return row(f'<span style="width: 32px; height: 32px; border-radius: 50%; background: var(--{"on" if on else "fill"}); color: var(--{"inv" if on else "on"}); display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 600; flex: none">{dot}</span>' + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: {600 if on or er else 500}">{t}</span>' + sub(s, "overflow-wrap: anywhere"), 0, "flex: 1 1 0; min-width: 0"), 16, "min-height: 64px")
    return col("".join(r(i, *s) for i, s in enumerate(STEP)))
def wstate(t, desc, st, act, extra=""):
    return col(col(h1(t, 22) + para(desc, "color: var(--sub)"), 8) + st + col(act + extra, 8), 24)
def cweb(inner): return main(cbar("웹 연결", "", "cover/Settings") + body(inner, 24, 0))
def before(): return wstate("컴퓨터에서 이어서 쓰기", "글은 이 기기에만 저장 · 서버에 남지 않음", steps(0), primary("QR 스캔", st=W100), second("웹 버전 주소 보내기", "link", W100))
def waiting(): return wstate("브라우저를 찾는 중", "최대 30초", steps(2, 2), second("취소", st=W100))
def failed(): return wstate("브라우저를 찾지 못함", "컴퓨터의 QR이 바뀌었을 수 있음", steps(1, None, 1), primary("QR 다시 스캔", st=W100), second("웹 버전 주소 보내기", "link", W100))
def n_link(): return cweb(before())
def n_wait(): return cweb(waiting())
def n_fail(): return cweb(failed())
def note(ic, t, act=""): return row(I(ic, 20, "sub") + f'<span style="flex: 1 1 0; font-size: 15px; line-height: 22px">{t}</span>' + act, 12, f"background: var(--fill); border-radius: 24px; padding: {4 if act else 12}px 16px; min-height: 48px; box-sizing: border-box")
def n_confirm():
    return n_wait() + scrim(col(h1("이 브라우저와 연결", 22) + item(I("web", 24, "sub"), "크롬 · 맥", "방금 스캔한 QR", h=64) + para("연결하는 동안 이 기기에서는 읽기 전용. 직접 띄운 QR이 아니면 취소.", "font-size: 15px; line-height: 24px; color: var(--sub)") + note("alert", "다음 창에서 「주변 기기」를 허용하면 같은 와이파이로 연결. 거절하면 모바일 데이터 사용.") + row(second("취소", st="flex: 1 1 0") + primary("연결", st="flex: 1 1 0"), 8), 12), None, "이 브라우저와 연결")
def live(allow=False):
    """권한이 있든 없든 줄의 높이와 버튼의 자리가 같다."""
    r = lambda i, t, d, act="": row(I(i, 20, "sub") + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{t}</span>' + sub(d), 0, "flex: 1 1 0; min-width: 0") + act, 12, "min-height: 64px")
    q = lambda t, label="": quiet(t, st="color: var(--on); font-weight: 600", edge="right", label=label)
    return col(col(h1("연결됨", 22) + para("이 기기에서는 읽기 전용", "color: var(--sub)"), 8) + group(r("web", "크롬 · 맥", "「유리등 항로」 편집 중") + (r("link", "연결 방법", "같은 와이파이") if allow else r("link", "연결 방법", "모바일 데이터 · 「주변 기기」 권한 없음", q("켜기", "주변 기기 권한 켜기"))) + r("lock", "숨긴 프로젝트", "웹에서 안 보임", q("웹에서 열기"))) + col(primary("연결 끊기", st=W100) + second("읽기 전용으로 보기", st=W100), 8), 24)
def n_on(): return cweb(live(True))
def n_mobile(): return cweb(live())
def n_lost(): return c_write() + toast("웹 연결 끊김 · 받은 글까지 저장됨", "다시 연결", "position: absolute; left: 24px; right: 24px; bottom: 128px; ")
# ── 설정
def rich(on, r): return side("set") + omain(bar("") + row(f'<div style="width: 300px; flex: none; box-sizing: border-box; padding: 12px 32px 0">{h1("설정")}<div style="height: 12px"></div>{col(setl(on))}</div>' + f'<div style="flex: 1 1 0; min-width: 0; padding: 16px 32px 0; display: flex; flex-direction: column; gap: 20px">{r}</div>', 0, "flex: 1 1 0; align-items: stretch"))
def n_oweb(): return rich("웹 연결", before())
def n_oterm(): return rich("용어", terms())
TERM = (("기본", "관계도 · 메모 · 타임라인", True), ("탐정", "추리 보드 · 조사 수첩 · 사건 연표", False), ("탐정 전체", "사건 기록 · 자료실 · 사건부까지", False))
def terms():
    pv = lambda i, t: row(I(i, 20, "sub") + f'<span style="font-size: 15px; font-weight: 500">{t}</span>', 12, "min-height: 40px")
    return col(col(pv("pen", "원고") + pv("book", "위키") + pv("board", "관계도") + pv("time", "타임라인") + pv("note", "메모"), 0, "background: var(--fill); border-radius: 24px; padding: 12px 16px") + col(h2("용어") + "".join(item("", a, b, I("check", 20) if on else "", h=64, last=i == 2) for i, (a, b, on) in enumerate(TERM))) + para("글과 파일은 그대로 · 화면의 이름만 변경", "font-size: 15px; line-height: 24px; color: var(--sub)"), 20)
def n_term(): return main(cbar("용어", "", "cover/Settings") + body(terms(), 24))
_IC = json.loads((pathlib.Path(__file__).parent / "appicons.json").read_text())
def mark(o, s=64):
    p = "".join(f'<path d="{a["pathData"]}" fill="#{a["fillColor"][-6:]}"/>' if "fillColor" in a else f'<path d="{a["pathData"]}" fill="none" stroke="#{a["strokeColor"][-6:]}" stroke-width="{a.get("strokeWidth", 1)}" stroke-linecap="{a.get("strokeLineCap", "butt")}" stroke-linejoin="{a.get("strokeLineJoin", "miter")}"/>' for a in o["paths"])
    return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="18 18 72 72" style="border-radius: 50%; background: {o["bg"]}; flex: none; display: block"><circle cx="54" cy="54" r="36" fill="{o["bg"]}"/>{p}</svg>'
def app(s=64):
    """기본 아이콘 「열리는 책」."""
    return tile(ic.load(ic.BASE), LIGHT, s, line=False)
CHOICES = [("열리는 책", app)] + [(o["name"], lambda s=64, o=o: mark(o, s)) for o in _IC]   # 기본이 맨 앞
def n_icon():
    g = "".join(btn(f'<span style="border-radius: 50%; box-shadow: {"0 0 0 3px var(--bg), 0 0 0 5px var(--accent)" if i == 0 else "0 0 0 1px var(--edge)"}">{f()}</span><span style="font-size: 13px; line-height: 18px; min-height: 36px; text-align: center">{t}</span>', "display: flex; flex-direction: column; align-items: center; gap: 12px; padding: 8px; border-radius: 16px", extra=f' aria-pressed="{"true" if i == 0 else "false"}"') for i, (t, f) in enumerate(CHOICES))
    return main(cbar("앱 아이콘", "", "cover/Settings") + body(f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px 0">{g}</div>', 24, 24, "padding-top: 16px"))
def n_iconask(): return n_icon() + '<div style="position: absolute; inset: 0; background: #00000066"></div><section role="dialog" aria-label="앱 아이콘 변경" style="position: absolute; left: 32px; right: 32px; top: 252px; box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px">' + col(row(mark(_IC[5], 48) + h1("「검정 배경 한 색 불꽃」으로 변경", 22), 16) + para("앱이 닫힘 · 쓴 글은 저장됨 · 홈 화면에는 몇 초 뒤 표시", "font-size: 15px; line-height: 24px; color: var(--sub)") + row(second("취소", st="flex: 1 1 0") + primary("변경", st="flex: 1 1 0"), 8), 12) + "</section>"
def n_about():
    return main(cbar("정보", "", "cover/Settings") + body(row(app(64) + col(h1("Civilight Pro", 22) + sub("0.5.0.0"), 0), 16, "min-height: 64px") + group(srw("file", "오픈소스 라이선스", "", "", href="cover/License")) , 24, 24, "padding-top: 16px"))
LIC = (("AndroidX · Compose · Material 3", "화면과 기본 부품", "Apache 2.0"), ("Kotlin serialization · coroutines", "파일 저장", "Apache 2.0"), ("Material Icons", "아이콘", "Apache 2.0"), ("WebRTC", "웹 연결", "BSD 3-Clause"), ("OkHttp", "웹 연결", "Apache 2.0"), ("Google 코드 스캐너", "QR 스캔", "Google 약관"), ("JSON Canvas", "관계도 파일 형식", "MIT"), ("Jetchat 샘플", "원고 입력란", "Apache 2.0"))
def n_lic(): return main(cbar("오픈소스 라이선스", "", "cover/About") + body(col("".join(item("", a, b, c, h=64, last=i == len(LIC) - 1) for i, (a, b, c) in enumerate(LIC))) , 24, 12))
def n_theme():
    def pair(name, fg, bg, r): return row(f'<span aria-hidden="true" data-free style="width: 48px; height: 48px; border-radius: 16px; background: {bg}; box-shadow: inset 0 0 0 1px var(--edge); display: flex; align-items: center; justify-content: center; flex: none"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round"><path d="M5 7H19M5 12H19M5 17H13"/></svg></span>' + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{name}</span>' + sub(f"대비 {r} · 권장 4.5"), 0, "flex: 1 1 0"), 12, "min-height: 64px")
    return x.sheet("「새벽 부두」 테마", para("흐리게 보일 수 있는 글자 2곳", "font-size: 15px; line-height: 24px; color: var(--sub)") + col(pair("보조 글자", "#A9A9A9", "#FCFCFC", "2.3") + pair("페이지 링크", "#7FA6D9", "#FCFCFC", "2.4")) + row(second("취소", st="flex: 1 1 0") + primary("그대로 적용", st="flex: 1 1 0"), 8), x.c_theme())
def n_spec():
    return d.doc("웹 연결과 설정", "연결 전, 찾는 중, 실패는 제목 · 세 단계 · 버튼의 자리가 같음 · 연결됨은 권한과 관계없이 같은 자리", d.sec("연결의 단계", d.table(("앱의 상태", "제목과 설명", "버튼"), [
        (b("연결 전"), "컴퓨터에서 이어서 쓰기 · 글은 이 기기에만 저장", "QR 스캔 · 웹 버전 주소 보내기"), (b("찾는 중"), "브라우저를 찾는 중 · 최대 30초", "취소 · 뒤로 가도 취소"), (b("확인"), "이 브라우저와 연결 · 이름과 방금 스캔한 QR", "취소 · 연결"), (b("연결됨"), "연결됨 · 이 기기에서는 읽기 전용", "연결 끊기 · 읽기 전용으로 보기"), (b("끊김"), "잠깐 뜨는 알림 · 기기에 받은 글까지 저장 · 바로 입력 가능", "다시 연결")], "120px minmax(0, 1fr) 280px")),
      d.sec("실패했을 때", d.table(("까닭", "보이는 글", "할 일"), [(b("다른 QR"), "Civilight의 QR이 아님", "QR 다시 스캔"), (b("인터넷 없음"), "인터넷 연결 없음", "다시 시도"), (b("30초 동안 답 없음"), "브라우저를 찾지 못함 · 컴퓨터의 QR이 바뀌었을 수 있음", "QR 다시 스캔"), (b("확인이 늦음"), "확인 시간이 지남 · 컴퓨터에 새 QR 표시", "QR 다시 스캔"), (b("연결 실패"), "연결하지 못함 · 같은 와이파이인지 확인", "다시 시도"), (b("스캐너 준비 중"), "QR 스캐너를 받는 중 · 처음 한 번", "취소"), (b("그 밖의 오류"), "연결하지 못함", "다시 시도 · 오류 내용은 보이지 않음")], "160px minmax(0, 1fr) 240px"), "까닭 한 줄과 할 일 하나 · 신호, 채널, 영어 오류 이름은 쓰지 않음"),
      d.sec("설정", d.table(("항목", "규칙"), [(b("용어"), "누르면 바로 바뀜 · 위 미리 보기도 함께 · 글과 파일은 그대로"), (b("앱 아이콘"), "기본은 「열리는 책」 · 모두 아홉 가지 · 고른 것은 보라 테두리로만 표시 · 앱이 닫히므로 바꾸기 전에 확인"), (b("테마 가져오기"), "글자 대비 4.5 미만이면 적용 전에 알림 · 막지는 않음"), (b("라이선스"), "앱에 든 라이브러리 모두 · 누르면 저작권 표시와 전문")], "160px minmax(0, 1fr)")))
