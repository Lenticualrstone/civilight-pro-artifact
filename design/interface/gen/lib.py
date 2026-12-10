# -*- coding: utf-8 -*-
"""인터페이스 정리 캔버스 — 공통 부품.

색은 탐정 테마(tokens/dist/lilac-raven.theme.json, 라이트) 값을 그대로 쓴다.
넓은 면은 흑백, 강조색은 작은 표식에만.
"""

INK = "#202020"      # primary · onSurface
PAPER = "#f9f9f9"    # background
SURF = "#fcfcfc"     # surface
CONT = "#f0f0f0"     # surfaceContainer
SEL = "#e8e8e8"      # primaryContainer
LINE = "#d9d9d9"     # outlineVariant (머리카락 선)
OUT = "#bbbbbb"      # outline
META = "#646464"     # onSurfaceVariant
VIOLET = "#4B3AA6"   # accent — 지금 · 나의 동작
LINK = "#3A4A8C"     # link — 이어짐 · 참조
GOLD = "#A08F7C"     # markLine — 표식 · 장식
GOLDT = "#76685A"    # tertiary — 금 글자
LILAC = "#6E6491"    # subtle — 보조 정보
ON_BAND = "#cecece"  # 검은 띠 위 글자
VIOLET_BAND = "#C4B8F4"
GOLD_BAND = "#C2AE98"
STAGE = "#111111"    # 홈 먹 무대

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&amp;'
         'family=Noto+Serif+KR:wght@500;700&amp;display=swap" rel="stylesheet">')

CSS = f"""body{{margin:0}}
*{{box-sizing:border-box}}
a{{color:{LINK}}}a:hover{{color:{INK}}}
.ph{{width:260px;height:540px;border:1px solid {OUT};border-radius:28px;background:{SURF};overflow:hidden;position:relative;display:flex;flex-direction:column;box-shadow:0 1px 3px rgba(0,0,0,.08);flex:none}}
.tb{{height:44px;display:flex;align-items:center;gap:8px;padding:0 12px;font-size:13px;font-weight:700;border-bottom:1px solid {SEL};flex:none}}
.row{{display:flex;align-items:center;gap:8px;padding:8px 12px;border-bottom:1px solid {CONT};font-size:12px}}
.mt{{color:{META};font-size:11px;line-height:1.5}}
.pill{{display:inline-flex;align-items:center;gap:6px;border-radius:999px;font-size:12px;font-weight:700;padding:4px 11px;white-space:nowrap;line-height:1.4}}
.ok{{background:{INK};color:{SURF}}}
.wait{{border:1.5px dashed {META};color:{INK};background:{SURF}}}
.chk{{border:1px solid {META};color:{INK};background:{SURF}}}
.off{{border:1px solid {OUT};color:{META};background:{CONT};text-decoration:line-through}}
.card{{background:{SURF};border:1px solid {LINE};border-radius:16px;padding:18px}}
.dcard{{background:{SURF};border:1.5px dashed {OUT};border-radius:16px;padding:18px}}
.seg{{display:inline-flex;background:{SEL};border-radius:999px;padding:2px;font-size:11px;flex:none}}
.seg span{{padding:3px 9px;border-radius:999px;color:{META};white-space:nowrap}}
.seg .on{{background:{SURF};color:{INK};font-weight:700;box-shadow:0 1px 2px rgba(0,0,0,.12),0 0 0 1px {LINE}}}
.ul{{margin:0;padding-left:18px;font-size:13px;line-height:1.65}}
.ul li{{margin:2px 0}}
.band{{background:{INK};color:{SURF}}}
.sf{{font-family:'Noto Serif KR',serif}}
.h2{{margin:0;font-size:22px;font-weight:700;letter-spacing:-.01em}}
.h3{{margin:0;font-size:15px;font-weight:700}}"""

_ICON = {
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "unlock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.5-2"/>',
    "star": '<path d="m12 4 2.4 5 5.4.6-4 3.7 1.1 5.4L12 16l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6z"/>',
    "back": '<path d="M15 5l-7 7 7 7"/>',
    "send": '<path d="M5 12h12M12 6l6 6-6 6"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
    "check": '<path d="m5 12 4.5 4.5L19 7"/>',
    "pin": '<path d="M9 4h6l-1 6 3 3H7l3-3zM12 13v7"/>',
    "clip": '<path d="M8 12.5 14 6.5a3 3 0 0 1 4.2 4.2l-7.4 7.4a5 5 0 0 1-7-7L10 5"/>',
    "home": '<path d="M4 11 12 4l8 7v9H4z"/>',
    "shelf": '<path d="M5 4v16M10 4v16M15 5l4 15M4 20h16"/>',
    "note": '<path d="M6 4h9l3 3v13H6z"/><path d="M9 10h6M9 14h6"/>',
    "eye": '<path d="M3 12s3.5-6 9-6 9 6 9 6-3.5 6-9 6-9-6-9-6z"/><circle cx="12" cy="12" r="2.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
}


def icon(name, size=16, color="currentColor", sw=1.8):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" '
            f'style="flex:none">{_ICON[name]}</svg>')


# ── 상태 표식 ─────────────────────────────────────────────

def ok(date, basis):
    """확정 표식: 먹 알약 + 날짜 · 근거."""
    return (f'<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">'
            f'<span class="pill ok">{icon("check", 13, SURF, 2.4)}확정</span>'
            f'<span class="mt">{date} · 근거 {basis}</span></div>')


def wait(text="고르기 전"):
    return f'<span class="pill wait">{text}</span>'


def chk(text="확정 여부 확인 필요"):
    return (f'<span class="pill chk"><span style="width:7px;height:7px;border-radius:50%;'
            f'background:{VIOLET};display:inline-block"></span>{text}</span>')


def applied(text="앱에 반영됨 · 사용자 확인 전"):
    return (f'<span class="pill chk"><span style="width:9px;height:2px;background:{GOLD};'
            f'display:inline-block"></span>{text}</span>')


def off(text="쓰지 않음"):
    return f'<span class="pill off">{text}</span>'


def radio(label="아직 고르지 않음"):
    return (f'<div style="display:flex;align-items:center;gap:6px;font-size:12px;color:{META}">'
            f'<span style="width:14px;height:14px;border-radius:50%;border:1.5px solid {META};'
            f'display:inline-block;flex:none"></span>{label}</div>')


# ── 판 머리 · 판 ──────────────────────────────────────────

NAV = [
    ("목차", "Main.dc.html"),
    ("확정 1", "confirmed/Base.dc.html"),
    ("확정 2", "confirmed/Structure.dc.html"),
    ("확정 3", "confirmed/Editor.dc.html"),
    ("확정 4", "confirmed/Wiki.dc.html"),
    ("확정 5", "confirmed/Settings.dc.html"),
    ("확정 6", "confirmed/Motion.dc.html"),
    ("확정 7", "confirmed/Web.dc.html"),
    ("검토 A", "review/Pick.dc.html"),
    ("검토 B", "review/WebDetail.dc.html"),
    ("검토 C", "review/Check.dc.html"),
    ("보관", "archive/Dropped.dc.html"),
]


def _rel(here, target):
    depth = here.count("/")
    return "../" * depth + target


def nav(here, on_dark):
    col = ON_BAND if on_dark else META
    items = []
    for label, target in NAV:
        cur = target == here
        if cur:
            st = (f"color:{SURF if on_dark else INK};font-weight:700;"
                  f"border-bottom:2px solid {SURF if on_dark else INK}")
        else:
            st = f"color:{col};text-decoration:none"
        if label.startswith("검토") and not on_dark:
            pass
        items.append(f'<a href="{_rel(here, target)}" style="font-size:12px;padding:2px 0;{st}">{label}</a>')
    return ('<nav aria-label="판 이동" style="display:flex;gap:14px;flex-wrap:wrap;margin-top:14px">'
            + "".join(items) + "</nav>")


def head(here, kind, kicker, title, lead):
    if kind in ("confirmed", "index"):
        badge = "확정만 모은 판" if kind == "confirmed" else "확정 · 검토를 나눈 목차"
        return (f'<header class="band" style="padding:30px 48px 22px">'
                f'<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:24px">'
                f'<div><div style="font-size:13px;color:{ON_BAND};letter-spacing:.06em">{kicker}</div>'
                f'<h1 style="margin:6px 0 0;font-size:34px;letter-spacing:-.02em">{title}</h1>'
                f'<p style="margin:8px 0 0;font-size:14px;line-height:1.6;color:{ON_BAND};max-width:1000px">{lead}</p></div>'
                f'<span class="pill" style="background:{SURF};color:{INK};font-size:14px;padding:6px 14px">'
                f'{icon("check", 15, INK, 2.4) if kind == "confirmed" else ""}{badge}</span></div>'
                f'{nav(here, True)}</header>')
    if kind == "review":
        return (f'<header style="padding:30px 48px 22px;background:{CONT};border-bottom:2px dashed {META}">'
                f'<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:24px">'
                f'<div><div style="font-size:13px;color:{META};letter-spacing:.06em">{kicker}</div>'
                f'<h1 style="margin:6px 0 0;font-size:34px;letter-spacing:-.02em">{title}</h1>'
                f'<p style="margin:8px 0 0;font-size:14px;line-height:1.6;color:{INK};max-width:1000px">{lead}</p></div>'
                f'<span class="pill wait" style="font-size:14px;padding:6px 14px">검토 중 · 확정 아님</span></div>'
                f'{nav(here, False)}</header>')
    return (f'<header style="padding:30px 48px 22px;background:{SEL}">'
            f'<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:24px">'
            f'<div><div style="font-size:13px;color:{META};letter-spacing:.06em">{kicker}</div>'
            f'<h1 style="margin:6px 0 0;font-size:34px;letter-spacing:-.02em;color:{META}">{title}</h1>'
            f'<p style="margin:8px 0 0;font-size:14px;line-height:1.6;color:{INK};max-width:1000px">{lead}</p></div>'
            f'<span class="pill off" style="font-size:14px;padding:6px 14px;text-decoration:none">기록만 · 앱에 넣지 않음</span></div>'
            f'{nav(here, False)}</header>')


def page(here, title, w, h, body, kind, kicker, h1, lead):
    bg = PAPER if kind != "archive" else "#f4f4f4"
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{CSS}
</style>
</helmet>
<div style="width:{w}px;min-height:{h}px;background:{bg};font-family:'Noto Sans KR',sans-serif;color:{INK}">
{head(here, kind, kicker, h1, lead)}
<main style="padding:36px 48px 56px;display:flex;flex-direction:column;gap:36px">
{body}
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""


def section(title, note, inner, gap=18):
    n = f'<p class="mt" style="margin:4px 0 0;font-size:13px">{note}</p>' if note else ""
    return (f'<section style="display:flex;flex-direction:column;gap:{gap}px">'
            f'<div><h2 class="h2">{title}</h2>{n}</div>{inner}</section>')


def shot(phone_html, stamp_html, caption):
    """폰 그림 + 표식 + 설명 한 칸."""
    return (f'<figure style="margin:0;width:260px;display:flex;flex-direction:column;gap:10px;flex:none">'
            f'{phone_html}<figcaption style="display:flex;flex-direction:column;gap:6px">{stamp_html}'
            f'<div style="font-size:12.5px;line-height:1.55">{caption}</div></figcaption></figure>')


def rowwrap(items, gap=36):
    return f'<div style="display:flex;gap:{gap}px;flex-wrap:wrap;align-items:flex-start">{"".join(items)}</div>'


def rules(items):
    """확정 규칙 목록: (글, 날짜, 근거)."""
    out = []
    for text, date, basis in items:
        out.append(
            f'<li style="display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:16px;'
            f'padding:9px 0;border-bottom:1px solid {SEL};align-items:baseline">'
            f'<span style="font-size:13.5px;line-height:1.6">{text}</span>'
            f'<span style="display:flex;gap:8px;align-items:baseline">'
            f'<span class="pill ok" style="font-size:11px;padding:2px 8px">확정</span>'
            f'<span class="mt">{date} · {basis}</span></span></li>')
    return f'<ul style="list-style:none;margin:0;padding:0">{"".join(out)}</ul>'
