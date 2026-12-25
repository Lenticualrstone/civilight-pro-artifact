"""단순한 디자인 시스템 시안 — 색 · 글자 · 부품. 색은 tokens/의 흑백 층 + 탐정 강조색을 그대로 쓴다."""
import json, pathlib, html, re
ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).resolve().parents[1] / "project"
_g = json.load(open(ROOT / "tokens/themes/mono-ink/neutral.json"))["palette"]["gray"]
G = {m: {int(k): v["$value"] for k, v in _g[m].items() if isinstance(v, dict)} for m in ("light", "dark")}

# 역할 이름 → (밝게, 어둡게). 괄호 안은 기존 토큰 역할.
def gray(l, d): return (G["light"][l], G["dark"][d])
V = {
    "bg": gray(1, 1),          # background
    "side": gray(2, 2),        # surface — 옆 목록 · 시트
    "fill": gray(3, 3),        # surfaceContainer — 입력란 · 옅은 칸
    "sel": gray(4, 4), "pick": gray(1, 5),        # 고른 줄(흑백)
    "line": gray(5, 5),        # outlineVariant — 줄 사이
    "edge": (G["light"][10], G["dark"][10]),  # outline — 입력란 테(3:1 이상)
    "on": gray(12, 12),        # onSurface · primary
    "sub": gray(11, 11),       # onSurfaceVariant
    "inv": gray(1, 1),         # onPrimary
    "accent": ("#4B3AA6", "#C4B8F4"),   # accent — 지금 화자 · 커서
    "link": ("#3A4A8C", "#8FB2F2"),     # link
    "gold": ("#76685A", "#C2AE98"),     # tertiary — 즐겨찾기 별
    "danger": ("#B3261E", "#F2B8B5"),   # error
    # 사람을 가르는 옅은 면(글자는 on)
    "press": gray(5, 5), "sheet": gray(1, 2), "menu": gray(1, 4),  "p1": ("#E6E1F8", "#3A3260"), "p2": ("#DDE3F5", "#2B3860"),
    "p3": ("#EDE5D8", "#453A28"), "p4": ("#DCEAE4", "#24443A"),
}
FONT = "Pretendard,'Noto Sans KR',sans-serif"
SERIF = "'Noto Serif KR',serif"

def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True); return (a + .05) / (b + .05)
def check():
    """글자 4.5:1, 입력란 테 · 아이콘 3:1. 못 넘으면 멈춘다."""
    rows = [(f, b, 4.5) for f in ("on", "sub", "accent", "link", "gold", "danger") for b in ("bg", "side", "fill")]
    rows += [("on", b, 4.5) for b in ("sheet", "menu", "press", "pick", "sel", "p1", "p2", "p3", "p4")] + [("sub", "sel", 4.5), ("sub", "sheet", 4.5), ("sub", "menu", 4.5), ("danger", "menu", 4.5), ("inv", "on", 4.5), ("edge", "bg", 3)]
    out = []
    for f, b, need in rows:
        for m in (0, 1):
            r = ratio(V[f][m], V[b][m]); out.append((f, b, "밝게어둡게"[m*2:m*2+2] if m == 0 else "어둡게", round(r, 2)))
            assert r >= need, f"{f} on {b} mode{m}: {r:.2f} < {need}"
    return out

P = dict(
 menu='<path d="M4 7h16M4 12h16M4 17h16"/>', home='<path d="M4.5 11.2a2 2 0 0 1 .8-1.6l5.5-4.2a2 2 0 0 1 2.4 0l5.5 4.2a2 2 0 0 1 .8 1.6V18a2 2 0 0 1-2 2h-11a2 2 0 0 1-2-2z"/>',
 search='<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>', note='<rect x="5" y="3.5" width="14" height="17" rx="3.5"/><path d="M9 9h6M9 13h4"/>',
 pen='<path d="M4 20l4-1L19 8l-3-3L5 16z"/>', board='<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="9" r="2.5"/><circle cx="9" cy="18" r="2.5"/><path d="M8.3 7l7.2 1.5M16.3 11l-5.6 5.4"/>',
 user='<circle cx="12" cy="8" r="3.5"/><path d="M5 20c1-5 13-5 14 0"/>', flag='<path d="M6 21V4h11l-2 4 2 4H6"/>',
 pin='<path d="M12 21c5-6 6-8 6-11a6 6 0 0 0-12 0c0 3 1 5 6 11z"/><circle cx="12" cy="10" r="2"/>',
 book='<path d="M12 7c-2-1.7-5-2-7.500-1.500v12c2.500-.5 5.500-.2 7.500 1.500 2-1.700 5-2 7.500-1.500v-12C17 5 14 5.300 12 7zM12 7v12"/>', shield='<path d="M12 3l7 3v6c0 5-4 7-7 9-3-2-7-4-7-9V6z"/>',
 word='<path d="M5 6h14M5 12h14M5 18h8"/>', time='<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>',
 gear='<circle cx="12" cy="12" r="3"/><path d="M12 4v3M12 17v3M4 12h3M17 12h3M6.5 6.5l2 2M15.5 15.5l2 2M17.5 6.5l-2 2M8.5 15.5l-2 2"/>',
 trash='<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>', plus='<path d="M12 5v14M5 12h14"/>', down='<path d="M7 10l5 5 5-5"/>', right='<path d="M10 7l5 5-5 5"/>',
 back='<path d="M20 12H4.500M11 5.500L4.500 12l6.500 6.500"/>', x='<path d="M6 6l12 12M18 6L6 18"/>', full='<path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/>',
 more='<path d="M6 12h.01M12 12h.01M18 12h.01" stroke-width="2.8"/>', send='<path d="M12 19V5M6 11l6-6 6 6"/>',
 undo='<path d="M8 5L4 9l4 4"/><path d="M4 9h10a5 5 0 0 1 0 10h-3"/>', star='<path d="M12 4l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.5-.8z"/>',
 lock='<rect x="5.5" y="10.500" width="13" height="9.500" rx="3"/><path d="M8.500 10.500V8a3.500 3.500 0 0 1 7 0v2.500"/>', open='<rect x="5.5" y="10.500" width="13" height="9.500" rx="3"/><path d="M8.500 10.500V8a3.500 3.500 0 0 1 6.700-1.400"/>',
 link='<path d="M10 14l4-4M9 9l-2 2a3.5 3.5 0 0 0 5 5l1-1M15 15l2-2a3.5 3.5 0 0 0-5-5l-1 1"/>', clip='<path d="M18 11l-6 6a4 4 0 0 1-6-6l7-7a2.7 2.7 0 0 1 4 4l-7 7a1.3 1.3 0 0 1-2-2l6-6"/>',
 check='<path d="M5 12l5 5 9-10"/>', panel='<rect x="3.5" y="5" width="17" height="14" rx="3.500"/><path d="M10 5v14"/>', fit='<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
 web='<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c5 5 5 11 0 16M12 4c-5 5-5 11 0 16"/>', theme='<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/>',
 text='<path d="M6 6h12M12 6v13"/>', file='<path d="M12 4v11M8 11l4 4 4-4M5 20h14"/>', drag='<path d="M9 6h.01M15 6h.01M9 12h.01M15 12h.01M9 18h.01M15 18h.01" stroke-width="2.6"/>',
)
P['up']='<path d="M6 14.500l6-6 6 6"/>'; P['alert']='<circle cx="12" cy="12" r="8"/><path d="M12 8v4.500M12 15.800v.200"/>'
P['swap']='<path d="M7 8h11l-3-3M17 16H6l3 3"/>'; P['eye']='<path d="M3.500 12c4-7 13-7 17 0-4 7-13 7-17 0z"/><circle cx="12" cy="12" r="2.500"/>'; P['copy']='<rect x="8.500" y="8.500" width="11" height="11" rx="3"/><path d="M15.500 5.500a2 2 0 0 0-2-1.500h-7a3 3 0 0 0-3 3v7a2 2 0 0 0 1.500 2"/>'; P['quote']='<path d="M6 6v12M10 9h9M10 14h6"/>'; P['image']='<rect x="4" y="5" width="16" height="14" rx="3.500"/><circle cx="9" cy="10" r="1.500"/><path d="M5 17l5-4 3 2 3-3 4 4"/>'; P['call']='<rect x="4" y="6" width="16" height="12" rx="3.500"/><path d="M8 10v4M12 11h5M12 14h3"/>'; P['drop']='<path d="M12 4c4 5 6 7 6 10a6 6 0 0 1-12 0c0-3 2-5 6-10z"/>'
P["page"] = '<path d="M13 3.500H8a2.500 2.500 0 0 0-2.500 2.500v12A2.500 2.500 0 0 0 8 20.500h8a2.500 2.500 0 0 0 2.500-2.500V9z"/><path d="M13 3.500V7a2 2 0 0 0 2 2h3.500M9 13h6M9 16.500h3.500"/>'
P["tack"] = '<path d="M9 4h6l-1 6 3 3H7l3-3zM12 13v7"/>'
P["fwd"] = '<path d="M4 12h15.500M13 5.500l6.500 6.500-6.500 6.500"/>'   # back을 뒤집은 것. 관계의 방향
P["toup"] = P["send"]; P["todown"] = '<path d="M12 5v14M6 13l6 6 6-6"/>'   # 화면 밖의 자리로 가는 화살표
P["staron"] = P["star"].replace('/>', ' fill="currentColor"/>')
def I(n, s=20, c="", st=""):
    col = f"color: var(--{c}); " if c else ""
    return (f'<svg{f""" class="ic-{n}" """.rstrip() if SEP else ""} aria-hidden="true" viewBox="0 0 24 24" width="{s}" height="{s}" style="{col}{st}flex: none; display: block" fill="none" '
            f'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{P[n]}</svg>')

# 구분안(sep.py)을 그리는 동안만 채워진다. 비어 있으면 이름표가 붙지 않아 지금 화면은 한 글자도 바뀌지 않는다.
SEP = []
def tag(x, n): return re.sub(r" style=", f' class="{n}" style=', x, count=1) if SEP else x
WHO = {"하늬": "p1", "무진": "p2", "라온": "p3", "미르": "p4"}
def face(n, s=36, ring=False, t=""):
    """t = 얼굴 안의 글. 한 장에 첫 글자가 겹치는 사람만 이름 끝 두 글자를 넣고 글자를 1 줄인다."""
    r = "box-shadow: 0 0 0 2px var(--bg), 0 0 0 4px var(--accent); " if ring else ""
    return (f'<span aria-hidden="true" style="width: {s}px; height: {s}px; border-radius: 50%; background: var(--{WHO.get(n,"fill")}); color: var(--on); '
            f'{r}display: flex; align-items: center; justify-content: center; font-size: {round(s*.4) - bool(t)}px; font-weight: 600; flex: none">{t or n[0]}</span>')

B = "border: 0; background: none; font: inherit; color: inherit; padding: 0; margin: 0; text-align: left; cursor: pointer; "
B0 = "border: 0; font: inherit; margin: 0; text-align: left; cursor: pointer; "   # 면 · 여백을 클래스가 움직이는 버튼
def box(inner, st="", tag="div", extra=""): return f'<{tag}{extra} style="{st}">{inner}</{tag}>'
def col(inner, gap=0, st=""): return box(inner, f"display: flex; flex-direction: column; gap: {gap}px; {st}")
def row(inner, gap=12, st=""): return box(inner, f"display: flex; align-items: center; gap: {gap}px; {st}")
def btn(inner, st="", label="", href=None, extra=""):
    al = f' aria-label="{label}"' if label else ""
    if href: return f'<a href="/{href}.dc.html"{al} style="text-decoration: none; color: inherit; {st}">{inner}</a>'
    return f'<button type="button"{al}{extra} style="{B}{st}">{inner}</button>'
def icon(n, label, s=22, c="", href=None, st=""):
    return btn(I(n, s, c), f"width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; border-radius: 24px; flex: none; {st}", label, href)
# 버튼의 안쪽 여백은 여기서만 정한다. 쓰는 곳에서 padding · gap을 덮어쓰면 멈춘다.
# 아이콘 상자(20)에는 속 빈 칸이 4쯤 있어, 아이콘이 있는 쪽을 4 적게 주어야 눈에 보이는 좌우가 같다.
def pad(n, ic): return f"padding: 0 {n}px 0 {n-4}px; " if ic else f"padding: 0 {n}px; "
def own(st): assert not re.search(r"padding|gap:", st), f"버튼 여백은 lib.py에서만: {st}"; return st
def primary(t, ic=None, st="", href=None):
    own(st); return btn((I(ic, 20) if ic else "") + f"<span>{t}</span>", f"height: 48px; {pad(20 if "flex: 1 1 0" in st else 24, ic)} border-radius: 24px; background: var(--on); color: var(--inv); font-size: 15px; font-weight: 600; "
               "box-sizing: border-box; display: flex; align-items: center; justify-content: center; gap: 8px; flex: none; " + st, href=href)
def second(t, ic=None, st="", href=None, c="on"):
    own(st); return btn((I(ic, 20) if ic else "") + f"<span>{t}</span>", f"height: 48px; {pad(20, ic)} border-radius: 24px; background: var(--fill); color: var(--{c}); font-size: 15px; font-weight: 500; "
               "box-sizing: border-box; display: flex; align-items: center; justify-content: center; gap: 8px; flex: none; " + st, href=href)
def quiet(t, ic=None, st="", href=None, edge=None, label=""):
    """면이 없는 버튼. 여백은 보조 버튼과 같고, edge="left"/"right"면 그만큼 밖으로 빼서 글자 · 아이콘을 칸의 끝에 맞춘다."""
    own(st); e = {"left": f"align-self: flex-start; margin-left: -{16 if ic else 20}px; ", "right": "margin-right: -20px; ", None: ""}[edge]
    return btn((I(ic, 20) if ic else "") + f"<span>{t}</span>", f"height: 48px; {pad(20, ic)}border-radius: 24px; color: var(--sub); font-size: 15px; box-sizing: border-box; display: flex; align-items: center; gap: 8px; flex: none; {e}" + st, label, href)

def sub(t, st=""): return f'<span style="font-size: 13px; line-height: 18px; color: var(--sub); {st}">{t}</span>'
def h1(t, s=28, st=""): return f'<h1 style="margin: 0; font-size: {s}px; line-height: {round(s*1.3)}px; font-weight: 700; letter-spacing: -0.02em; {st}">{t}</h1>'
def h2(t, right="", st="", m=14):
    return tag(row(f'<h2 style="margin: 0; font-size: 16px; line-height: 24px; font-weight: 700">{t}</h2>' + (box(right, f"margin: 0 -{m}px 0 auto") if right else ""), 8, "min-height: 32px; " + st), "h2")
def para(t, st=""): return f'<p style="margin: 0; font-size: 17px; line-height: 28px; text-wrap: pretty; {st}">{t}</p>'
def lk(t, href="open/Wiki"): return f'<a href="/{href}.dc.html">{t}</a>'

def off(x):
    """지금 할 수 없는 버튼. 자리와 크기는 그대로 두고 38%로 흐린다."""
    return x.replace('type="button"', 'type="button" disabled').replace('style="border: 0;', 'style="opacity: .38; border: 0;')
def SUP(*ns, on=None, extra=""):
    """각주 번호. 앞 글자에 붙고, 나란하면 쉼표로 가른다(쉼표는 뒤 번호의 누르는 자리). on = 눌렸거나 열린 번호: 면이 자리를 차지하지 않게 밖으로 2만 번진다."""
    m = "background: var(--p1); box-shadow: 0 0 0 2px var(--p1); border-radius: 4px; "
    one = lambda i, n: ("," if i and str(on) == str(n) else "") + f'<span{extra if str(on) == str(n) else ""} style="{m if str(on) == str(n) else ""}color: var(--link)">{"," if i and str(on) != str(n) else ""}{n}</span>'
    return '<sup style="font-size: 13px; line-height: 0; font-weight: 600; color: var(--link)">' + "".join(one(*x) for x in enumerate(ns)) + "</sup>"

def item(lead, title, desc="", right="", href=None, h=56, on=False, last=False, st=""):
    """목록 한 줄. 부품은 이것 하나로 홈 · 위키 · 메모 · 설정 · 찾기를 모두 그린다."""
    mid = col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{title}</span>' +
              (sub(desc, "overflow: hidden; text-overflow: ellipsis; white-space: nowrap") if desc else ""), 0, "flex: 1 1 0; min-width: 0")
    r = (sub(right, "flex: none") if isinstance(right, str) and right and "<" not in right else (right or ""))
    bg = "background: var(--sel); " if on else ""   # 고른 줄도 틀은 같다: 면만 더해진다
    return tag(btn(lead + mid + r, f"display: flex; align-items: center; gap: 12px; min-height: {h}px; box-sizing: border-box; width: calc(100% + 24px); margin: 0 -12px; padding: {8 if desc else 0}px 12px; border-radius: 16px; flex: none; {bg}{st}", href=href), "it on" if on else "it")

def page(path, title, w, h, inner, dark=False, bg="bg", css="", js="", stills=None, root=""):
    dots = "./"
    if "var(--h0" in inner and "--h0:" not in css: from ic.base import VCSS; css = VCSS + css   # 앱 이름 옆 표식의 색
    light = ";".join(f"--{k}:{v[0]}" for k, v in V.items()); dk = ";".join(f"--{k}:{v[1]}" for k, v in V.items())
    props = json.dumps({"dark": {"editor": "boolean", "default": dark}, "$preview": {"width": w, "height": h}}, ensure_ascii=False)
    theme = f"(this.props.dark ?? {str(dark).lower()}) ? 'cv-dark' : 'cv-light'"
    logic = js.replace('THEME', theme) + '\n/*stills ' + json.dumps(stills, ensure_ascii=False) + '*/' if js else 'class Component extends DCLogic {\nrenderVals() { return { theme: ' + theme + ' }; }\n}'
    s = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700&amp;family=Nanum+Gothic:wght@400;700&amp;family=Noto+Serif+KR:wght@400;600&amp;display=swap">
<style>
body{{margin:0}}
.cv-light{{{light}}}
.cv-dark{{{dk}}}
a{{color:var(--link);text-underline-offset:3px}}a:hover{{color:var(--accent)}}
input::placeholder{{color:var(--sub);opacity:1}}
button:focus-visible,a:focus-visible,input:focus-visible{{outline:2px solid var(--accent);outline-offset:2px}}
{css}</style>
</helmet>
<div class="{{{{theme}}}}{" " + root if root else ""}" style="width: {w}px; height: {h}px; box-sizing: border-box; position: relative; overflow: hidden; display: flex; background: var(--{bg}); color: var(--on); font-family: {FONT}; font-size: 15px; line-height: 22px; word-break: keep-all">
{inner}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{logic}
</script>
</body>
</html>
'''
    f = OUT / f"{path}.dc.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(s)
