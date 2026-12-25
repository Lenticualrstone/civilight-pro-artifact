"""11 설정의 남은 화면: 용어, 앱 아이콘, 정보와 라이선스, 가져온 테마의 대비."""
import json, pathlib
from lib import *; from screens import *; import extra as x, spec as d
from flow import W100; from spec import b
import ic; from ic.base import tile, LIGHT
SITE = "lenticualrstone.github.io/civilight-pro"
# 웹 연결의 화면과 흐름은 weblink.py(19쪽)
def note(ic, t, act=""): return row(I(ic, 20, "sub") + f'<span style="flex: 1 1 0; font-size: 15px; line-height: 22px">{t}</span>' + act, 12, f"background: var(--fill); border-radius: 24px; padding: {4 if act else 12}px 16px; min-height: 48px; box-sizing: border-box")
def n_lost(): return c_write() + toast("웹 연결 끊김 · 받은 글까지 저장됨", "다시 연결", "position: absolute; left: 24px; right: 24px; bottom: 128px; ")
# ── 설정
def rich(on, r): return side("set") + omain(bar("") + row(f'<div style="width: 300px; flex: none; box-sizing: border-box; padding: 12px 32px 0">{h1("설정")}<div style="height: 12px"></div>{col(setl(on))}</div>' + f'<div style="flex: 1 1 0; min-width: 0; padding: 16px 32px 0; display: flex; flex-direction: column; gap: 20px">{r}</div>', 0, "flex: 1 1 0; align-items: stretch"))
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
def n_iconask(): return n_icon() + '<div style="position: absolute; inset: 0; background: #00000066"></div><section role="dialog" aria-label="앱 아이콘 변경" style="position: absolute; left: 32px; right: 32px; top: 252px; box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px">' + col(row(mark(_IC[5], 48) + h1("「검정 배경 한 색 불꽃」으로 변경", 22), 16) + para("앱이 닫힘 · 쓴 글은 저장됨 · 홈 화면에는 몇 초 뒤 표시", "font-size: 15px; line-height: 24px; color: var(--sub)") + row(second("취소", st="flex: 1 1 0") + primary("변경", st="flex: 1 1 0"), 8, "margin-top: 8px"), 16) + "</section>"
def n_about():
    return main(cbar("정보", "", "cover/Settings") + body(row(app(64) + col(h1("Civilight Pro", 22) + sub("1.0.0.0"), 0), 16, "min-height: 64px") + group(srw("file", "오픈소스 라이선스", "", "", href="cover/License")) , 24, 24, "padding-top: 16px"))
LIC = (("AndroidX · Compose · Material 3", "화면과 기본 부품", "Apache 2.0"), ("Kotlin serialization · coroutines", "파일 저장", "Apache 2.0"), ("Material Icons", "아이콘", "Apache 2.0"), ("WebRTC", "웹 연결", "BSD 3-Clause"), ("OkHttp", "웹 연결", "Apache 2.0"), ("Google 코드 스캐너", "QR 스캔", "Google 약관"), ("JSON Canvas", "관계도 파일 형식", "MIT"), ("Jetchat 샘플", "원고 입력란", "Apache 2.0"))
def n_lic(): return main(cbar("오픈소스 라이선스", "", "cover/About") + body(col("".join(item("", a, b, c, h=64, last=i == len(LIC) - 1) for i, (a, b, c) in enumerate(LIC))) , 24, 12))
def n_theme():
    def pair(name, fg, bg, r): return row(f'<span aria-hidden="true" data-free style="width: 48px; height: 48px; border-radius: 16px; background: {bg}; box-shadow: inset 0 0 0 1px var(--edge); display: flex; align-items: center; justify-content: center; flex: none"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round"><path d="M5 7H19M5 12H19M5 17H13"/></svg></span>' + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{name}</span>' + sub(f"대비 {r} · 권장 4.5"), 0, "flex: 1 1 0"), 12, "min-height: 64px")
    return x.sheet("「새벽 부두」 테마", para("흐리게 보일 수 있는 글자 2곳", "font-size: 15px; line-height: 24px; color: var(--sub)") + col(pair("보조 글자", "#A9A9A9", "#FCFCFC", "2.3") + pair("페이지 링크", "#7FA6D9", "#FCFCFC", "2.4")) + row(second("취소", st="flex: 1 1 0") + primary("그대로 적용", st="flex: 1 1 0"), 8), x.c_theme())
def n_spec():
    return d.doc("설정", "고르면 바로 적용 · 앱이 닫히는 일만 먼저 확인",
      d.sec("설정", d.table(("항목", "규칙"), [(b("테마"), "밝기와 테마를 한 줄에서 · 값은 「탐정 · 기기 설정」 · 좁으면 테마 이름만 말줄임"), (b("용어"), "누르면 바로 바뀜 · 위 미리 보기도 함께 · 글과 파일은 그대로"), (b("앱 아이콘"), "기본은 「열리는 책」 · 모두 아홉 가지 · 고른 것은 보라 테두리로만 표시 · 앱이 닫히므로 바꾸기 전에 확인"), (b("테마 가져오기"), "글자 대비 4.5 미만이면 적용 전에 알림 · 막지는 않음"), (b("라이선스"), "앱에 든 라이브러리 모두 · 누르면 저작권 표시와 전문")], "160px minmax(0, 1fr)")))
