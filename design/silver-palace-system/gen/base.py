"""실버 팰리스 모티브 디자인 시스템 — 공통 조각.

무대(register) 팔레트 · 글꼴 · 아이콘 · 장식 SVG · 휴대폰 틀.
무대 = 《실버 팰리스》 출시판에서 반복되는 다섯 화면 분위기 + 지금 앱의 「조용한 잉크」.
근거: research/sp-visual-survey.md 「정리 — 다섯 무대」, research/victorian-nouveau-steampunk-ornament.md 6절.
"""
import importlib.util
import math
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

# ───────── 아이콘: 탐정 모션 시안의 선 아이콘을 그대로 쓰고 몇 개만 더한다 ─────────
_spec = importlib.util.spec_from_file_location("dmbase", ROOT / "design/detective-motion/gen/base.py")
_dm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_dm)
IC = dict(_dm.IC)
IC.update({
    "case": '<rect x="4" y="5" width="16" height="15" rx="1.5"/><path d="M9 5V3.5h6V5M4 10h16"/>',
    "people": '<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19c.8-3 3-4.5 5.5-4.5s4.7 1.5 5.5 4.5"/><circle cx="16.5" cy="9.5" r="2.3"/><path d="M15.5 14.6c2.2.1 4 1.5 4.6 4.4"/>',
    "flagc": '<path d="M6 21V4M6 4h11l-2.5 4L17 12H6"/>',
    "place": '<path d="M12 21s-6-5.4-6-10a6 6 0 0 1 12 0c0 4.6-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/>',
    "term": '<path d="M5 4h10l4 4v12H5z"/><path d="M15 4v4h4M8 12h8M8 16h6"/>',
    "event": '<circle cx="12" cy="12" r="8"/><path d="M12 7v5l3.5 2"/>',
    "scroll": '<path d="M7 4h11a2 2 0 0 1 0 4H7M7 4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h11M18 8v10a2 2 0 0 1-2 2"/>',
    "mail": '<rect x="3.5" y="6" width="17" height="12" rx="1.5"/><path d="M4 7l8 6 8-6"/>',
    "vault": '<rect x="4" y="4" width="16" height="16" rx="2"/><circle cx="12" cy="12" r="4"/><path d="M12 8v1.2M12 14.8V16M8 12h1.2M14.8 12H16"/>',
    "lens": '<circle cx="10.5" cy="10.5" r="5.5"/><path d="M14.5 14.5L20 20M8 10.5a2.5 2.5 0 0 1 2.5-2.5"/>',
    "quill": '<path d="M20 4c-6 1-11 5-13 12l-2 4M20 4c-1 4-3 7-7 9M9.5 14.5l2.5 2"/>',
    "chess": '<path d="M8 20h8M9 20l1-6h4l1 6M10 14c-2-2-2-5 0-7l2-2 3 2-1 2 2 2-2 3"/>',
    "sun": '<circle cx="12" cy="12" r="3.5"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>',
})


def ic(name, size=20, sw=1.6, style=""):
    body = re.sub(r"<(\w+)([^<>]*?)/>", r"<\1\2></\1>", IC[name])
    st = f' style="{style}"' if style else ""
    return (f'<svg class="ic" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{st}>{body}</svg>')


# ───────── 무대 팔레트 ─────────
# 변수: bg 바탕 · sf 표면 · sf2 컨테이너 · ink 글자 · ink2 보조 글자 · ln 선 · hl 머리카락 선
#       pp 종이 카드 · ppi 종이 위 글자 · mk 금(표식 · 장식) · ac 보라(지금 · 나의 동작) · lk 남보라(이어짐)
#       sb 라일락(보조 정보) · mt 은(메타) · gl 발광(순간) · cr 진홍(밀랍 · 막) · ls LS 청(흐름)
#       pr 넓은 주 단추 면 · onpr 그 위 글자
KEYS = "bg sf sf2 ink ink2 ln hl pp ppi mk ac lk sb mt gl cr ls pr onpr".split()

REG = {
    "ink": {
        "name": "조용한 잉크", "src": "지금 앱 · 탐정 테마(lilac-raven v1.1)",
        "light": "#f9f9f9 #fcfcfc #f0f0f0 #202020 #646464 #bbbbbb #d9d9d9 #fcfcfc #202020 #76685A #4B3AA6 #3A4A8C #6E6491 #6F727A #6C46C4 #8E2A35 #3D63C9 #202020 #fcfcfc",
        "dark": "#111111 #191919 #222222 #eeeeee #b4b4b4 #606060 #3a3a3a #191919 #eeeeee #C2AE98 #C4B8F4 #8FB2F2 #BDB6CF #ADB0B7 #8F72E6 #C2475A #7DA2F5 #eeeeee #111111",
    },
    "board": {
        "name": "숯빛 단서판", "src": "단서판 · 증거 저장소 — 숯빛 판, 종이 카드, 끝에 원 달린 점선",
        "light": "#E7E6E2 #F1F0EC #DDDCD7 #1E1E22 #5C5C63 #B9B8B2 #D0CFC9 #FBFAF7 #26262B #8C7550 #4B3AA6 #3E4C9A #6E6491 #6F727A #6C46C4 #8E2A35 #3D63C9 #1E1E22 #F1F0EC",
        "dark": "#151518 #1D1E22 #26272C #E7E6E1 #9B9BA3 #4A4B52 #2E2F35 #D8D7D2 #23232A #B39A6B #A797EC #8C9BEA #B7AED6 #8D9099 #8F72E6 #B23A47 #6E95E8 #E7E6E1 #151518",
    },
    "brass": {
        "name": "황동 진열장", "exc_dark": "넓은 남색 면", "src": "메인 메뉴 — 남색 · 금 물결 그림 위 진열장 막대, 천문 시계 문자판",
        "light": "#F2EEE5 #FAF7F0 #E8E2D4 #1B1E30 #5D5D6B #C9BEA5 #DDD5C3 #FFFDF8 #1B1E30 #8A6A35 #4B3AA6 #2F4A8F #6E6491 #6F727A #6C46C4 #8E1E2B #2F5FC7 #1B1E30 #F2EEE5",
        "dark": "#0F1428 #161C35 #1E2542 #EEE7D6 #A9A390 #5E5236 #2A2F49 #1A2040 #EEE7D6 #CBAA6B #BBA8F2 #8FB2F2 #BDB6CF #A7ABB8 #8F72E6 #C2475A #7DA2F5 #EEE7D6 #0F1428",
    },
    "vault": {
        "name": "기억 금고", "src": "기억 금고 — 검은 허공, 스포트라이트, 떠 있는 종이 · 은 조각",
        "light": "#EEEEF1 #F8F8FA #E2E2E7 #18181D #63636D #BDBDC6 #D6D6DD #FFFFFF #18181D #8C7A5E #5A45B8 #3A4A8C #6E6491 #6F727A #6C46C4 #8E2A35 #3D63C9 #18181D #FFFFFF",
        "dark": "#09090B #121215 #1A1A1F #ECECF0 #8E8E99 #34343C #1F1F25 #C9CBD3 #121215 #B8A47E #AE9CF5 #7F9AF0 #B9B1D8 #8F929C #9479EC #B23A47 #7DA2F5 #ECECF0 #09090B",
    },
    "lilac": {
        "name": "라일락 선화", "src": "관찰 · 사고 공간 · 진급 무대 — 탈색된 흰 · 라일락, 선화 건물, 보라 한 점",
        "light": "#F6F4F9 #FFFFFF #ECE8F2 #26232E #6F6A7B #CFC8DD #E3DEEB #FFFFFF #26232E #8E7D66 #6A4CC6 #3A4A8C #7A6FA0 #777A84 #7B57D6 #8E2A35 #4A6FD0 #26232E #FFFFFF",
        "dark": "#17151C #1F1C26 #28242F #EEEAF5 #A9A3B6 #4A4458 #2E2A36 #24212B #EEEAF5 #C2AE98 #C4B8F4 #8FB2F2 #BDB6CF #ADB0B7 #8F72E6 #C2475A #7DA2F5 #EEEAF5 #17151C",
    },
    "book": {
        "name": "동화책 · 왕궁", "exc_dark": "넓은 남색 면", "src": "오프닝 동화책 · 깃펜 · 왕궁 — 남색 표지 금박, 흰 대리석 + 금, 진홍",
        "light": "#F7F4EC #FFFDF7 #EEE8DA #1B2142 #5B5E73 #D2C7AE #E6DFCD #FFFDF7 #1B2142 #9A7A43 #4B3AA6 #2C3F86 #6E6491 #6F727A #6C46C4 #8C1D2C #2F5FC7 #1B2142 #F7F4EC",
        "dark": "#111735 #18204A #202A57 #F2EBDC #AFA996 #5B5033 #27305E #18204A #F2EBDC #D6B676 #C4B8F4 #9DBBF5 #C7BFDB #AEB3C2 #8F72E6 #D0566A #8BB0FF #F2EBDC #111735",
    },
}
for r in REG.values():
    for m in ("light", "dark"):
        vals = r[m].split()
        assert len(vals) == len(KEYS), (r["name"], m, len(vals))
        r[m] = dict(zip(KEYS, vals))

ORDER = ["ink", "board", "brass", "vault", "lilac", "book"]


def reg_css():
    out = []
    for rid in ORDER:
        r = REG[rid]
        decl = ";".join(f"--{k}:light-dark({r['light'][k]},{r['dark'][k]})" for k in KEYS)
        out.append(f".r-{rid}{{{decl}}}")
    return "\n".join(out)


ROLE_KO = {
    "bg": "바탕", "sf": "표면", "sf2": "컨테이너", "ink": "글자", "ink2": "보조 글자", "ln": "선", "hl": "머리카락 선",
    "pp": "종이 카드", "ppi": "종이 위 글자", "mk": "금 · 표식", "ac": "보라 · 지금", "lk": "남보라 · 이어짐",
    "sb": "라일락 · 보조", "mt": "은 · 메타", "gl": "발광 · 순간", "cr": "진홍 · 밀랍", "ls": "LS 청 · 흐름",
    "pr": "주 단추", "onpr": "주 단추 글자",
}


# ───────── 장식 SVG ─────────
def _f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def star4(s=12, cls="st4", fill="var(--lk)"):
    """네 갈래 별 — 단서판 「새 단서」 표식."""
    h = s / 2
    k = s * 0.11
    d = (f"M{_f(h)} 0Q{_f(h+k)} {_f(h-k)} {_f(s)} {_f(h)}Q{_f(h+k)} {_f(h+k)} {_f(h)} {_f(s)}"
         f"Q{_f(h-k)} {_f(h+k)} 0 {_f(h)}Q{_f(h-k)} {_f(h-k)} {_f(h)} 0Z")
    return f'<svg class="{cls}" width="{s}" height="{s}" viewBox="0 0 {s} {s}" aria-hidden="true"><path d="{d}" fill="{fill}"/></svg>'


def medal(s=14, petals=8, col="var(--mk)"):
    """원형 메달 — 자막 틀 · 괘선 끝 표식. 바깥 고리 + 꽃잎 n."""
    c = s / 2
    r1, r2 = c - 0.8, c * 0.42
    pet = "".join(
        f'<ellipse cx="{_f(c)}" cy="{_f(c - r2*1.25)}" rx="{_f(s*0.07)}" ry="{_f(r2*0.75)}" transform="rotate({i*360/petals} {_f(c)} {_f(c)})"/>'
        for i in range(petals))
    return (f'<svg class="medal" width="{s}" height="{s}" viewBox="0 0 {s} {s}" aria-hidden="true" fill="none" stroke="{col}" stroke-width=".8">'
            f'<circle cx="{_f(c)}" cy="{_f(c)}" r="{_f(r1)}"/>{pet}<circle cx="{_f(c)}" cy="{_f(c)}" r="{_f(s*0.08)}" fill="{col}"/></svg>')


def rule(kind="end", col="var(--mk)", cls=""):
    """금 괘선. end = 왼→오 선이 메달에서 끝남(게임 자막 틀), center = 가운데 메달, double = 굵고 가는 겹괘."""
    if kind == "center":
        return (f'<div class="rule rc {cls}" aria-hidden="true"><i style="background:{col}"></i>{medal(12, 6, col)}'
                f'<i style="background:{col}"></i></div>')
    if kind == "double":
        return f'<div class="rule rd {cls}" aria-hidden="true" style="--c:{col}"></div>'
    return f'<div class="rule re {cls}" aria-hidden="true"><i style="background:{col}"></i>{medal(12, 8, col)}</div>'


def pips(n=6, k=1, col="var(--mk)"):
    """마름모 점 줄 — 단계 · 등급(캐릭터 정체성 화면)."""
    out = []
    for i in range(n):
        f = col if i < k else "none"
        out.append(f'<svg width="9" height="11" viewBox="0 0 9 11" aria-hidden="true"><path d="M4.5 .6L8.4 5.5 4.5 10.4 .6 5.5Z" fill="{f}" stroke="{col}" stroke-width=".9"/></svg>')
    return f'<span class="pips">{"".join(out)}</span>'


def rose_window(s=260, col="currentColor", op=0.13, cls="rose"):
    """장미창 원 문양 — 단서판 바탕. 동심원 + 12각 별 다각형 + 꽃잎 호, 머리카락 선."""
    c = s / 2
    parts = [f'<circle cx="{c}" cy="{c}" r="{_f(c*k)}"/>' for k in (0.98, 0.9, 0.62, 0.34, 0.12)]
    for n, rr, step in ((12, 0.9, 5), (8, 0.62, 3)):
        pts = [(c + c*rr*math.cos(2*math.pi*i/n - math.pi/2), c + c*rr*math.sin(2*math.pi*i/n - math.pi/2)) for i in range(n)]
        seq = []
        i = 0
        for _ in range(n):
            seq.append(pts[i])
            i = (i + step) % n
        parts.append('<path d="M' + "L".join(f"{_f(x)} {_f(y)}" for x, y in seq) + 'Z"/>')
    for i in range(12):
        a = 2*math.pi*i/12
        x, y = c + c*0.62*math.cos(a), c + c*0.62*math.sin(a)
        parts.append(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(c*0.28)}"/>')
    for i in range(24):
        a = 2*math.pi*i/24
        parts.append(f'<path d="M{_f(c+c*0.9*math.cos(a))} {_f(c+c*0.9*math.sin(a))}L{_f(c+c*0.98*math.cos(a))} {_f(c+c*0.98*math.sin(a))}"/>')
    return (f'<svg class="{cls}" width="{s}" height="{s}" viewBox="0 0 {s} {s}" aria-hidden="true" fill="none" stroke="{col}" '
            f'stroke-width=".7" opacity="{op}">{"".join(parts)}</svg>')


def astrolabe(s=220, col="currentColor", cls="astro", hand=True):
    """천문 시계 문자판 — 메인 메뉴 위 거대한 원 문자판. 고리 셋 + 60눈금 + 12시 표 + 안쪽 고리(돌아감)."""
    c = s / 2
    t = []
    for i in range(60):
        a = 2*math.pi*i/60 - math.pi/2
        L = 0.08 if i % 5 == 0 else 0.035
        w = 0.9 if i % 5 == 0 else 0.5
        t.append(f'<path stroke-width="{w}" d="M{_f(c+c*0.94*math.cos(a))} {_f(c+c*0.94*math.sin(a))}L{_f(c+c*(0.94-L)*math.cos(a))} {_f(c+c*(0.94-L)*math.sin(a))}"/>')
    inner = []
    for i in range(12):
        a = 2*math.pi*i/12
        inner.append(f'<path d="M{_f(c+c*0.36*math.cos(a))} {_f(c+c*0.36*math.sin(a))}L{_f(c+c*0.6*math.cos(a))} {_f(c+c*0.6*math.sin(a))}"/>')
    hands = ""
    if hand:
        hands = (f'<g class="hand-h"><path stroke-width="1.2" d="M{c} {c}L{c} {_f(c-c*0.48)}"/></g>'
                 f'<g class="hand-m"><path stroke-width=".8" d="M{c} {c}L{c} {_f(c-c*0.78)}"/><circle cx="{c}" cy="{_f(c-c*0.8)}" r="{_f(s*0.012)}"/></g>')
    return (f'<svg class="{cls}" width="{s}" height="{s}" viewBox="0 0 {s} {s}" aria-hidden="true" fill="none" stroke="{col}" stroke-width=".7">'
            f'<circle cx="{c}" cy="{c}" r="{_f(c*0.985)}"/><circle cx="{c}" cy="{c}" r="{_f(c*0.94)}"/>{"".join(t)}'
            f'<g class="ring-in"><circle cx="{c}" cy="{c}" r="{_f(c*0.62)}" stroke-dasharray="2 3"/>'
            f'<circle cx="{c}" cy="{c}" r="{_f(c*0.36)}"/>{"".join(inner)}</g>'
            f'<circle cx="{c}" cy="{c}" r="{_f(c*0.05)}"/>{hands}</svg>')


def guilloche(s=120, R=5, r=3, d=0.62, n=6, col="currentColor", op=.35, cls="guil"):
    """기요셰 로제트 — 하이포트로코이드 여러 겹을 회전. 증권 · 지폐 결."""
    c = s / 2
    sc = c * 0.92 / (R - r + d * r)
    paths = []
    for k in range(n):
        ph = 2*math.pi*k/n/(R)
        pts = []
        for i in range(0, 721):
            t = 2*math.pi*r*i/720
            x = (R - r)*math.cos(t + ph) + d*r*math.cos((R - r)/r*t - ph)
            y = (R - r)*math.sin(t + ph) - d*r*math.sin((R - r)/r*t - ph)
            pts.append(f"{_f(c + x*sc)} {_f(c + y*sc)}")
        paths.append('<path d="M' + "L".join(pts) + '"/>')
    return (f'<svg class="{cls}" width="{s}" height="{s}" viewBox="0 0 {s} {s}" aria-hidden="true" fill="none" stroke="{col}" '
            f'stroke-width=".45" opacity="{op}">{"".join(paths)}</svg>')


def vine(w=120, h=60, col="var(--mk)", cls="vine", flip=False):
    """아르누보 덩굴 — 한 모서리에서 출발한 비대칭 S 줄기 + 잎 · 덩굴손 + 끝 열매. pathLength=1로 그리기 모션."""
    tr = f' transform="scale(-1 1) translate(-{w} 0)"' if flip else ""
    stem = f"M2 {h-2}C{w*0.18} {h-4} {w*0.2} {h*0.35} {w*0.42} {h*0.3}S{w*0.78} {h*0.5} {w-4} {h*0.18}"
    leaves = [
        (w*0.22, h*0.62, -40), (w*0.44, h*0.3, 25), (w*0.66, h*0.38, -30),
    ]
    lf = "".join(
        f'<path class="lf" d="M0 0C4 -5 11 -5 14 0C11 4 4 4 0 0Z" transform="translate({_f(x)} {_f(y)}) rotate({a})"/>' for x, y, a in leaves)
    tendril = f'<path class="dr" pathLength="1" d="M{w*0.55} {h*0.33}c3 -9 12 -9 11 -2s-7 4 -6 -1"/>'
    return (f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" fill="none" stroke="{col}" '
            f'stroke-width="1" stroke-linecap="round"><g{tr}><path class="dr" pathLength="1" d="{stem}"/>{lf}{tendril}'
            f'<circle cx="{w-4}" cy="{_f(h*0.18)}" r="2.2" fill="{col}" stroke="none"/></g></svg>')


def gear(s=60, teeth=12, col="currentColor", cls="gear"):
    c = s / 2
    ro, ri = c*0.95, c*0.78
    pts = []
    for i in range(teeth*4):
        a = 2*math.pi*i/(teeth*4)
        rr = ro if (i % 4) in (1, 2) else ri
        pts.append(f"{_f(c+rr*math.cos(a))} {_f(c+rr*math.sin(a))}")
    return (f'<svg class="{cls}" width="{s}" height="{s}" viewBox="0 0 {s} {s}" aria-hidden="true" fill="none" stroke="{col}" stroke-width=".9">'
            f'<path d="M{"L".join(pts)}Z"/><circle cx="{c}" cy="{c}" r="{_f(c*0.5)}"/><circle cx="{c}" cy="{c}" r="{_f(c*0.14)}"/>'
            + "".join(f'<path d="M{_f(c+c*0.14*math.cos(a))} {_f(c+c*0.14*math.sin(a))}L{_f(c+c*0.5*math.cos(a))} {_f(c+c*0.5*math.sin(a))}"/>' for a in [k*math.pi/3 for k in range(6)])
            + '</svg>')


def cylinder(s=80, col="currentColor", cls="cyl"):
    """리볼버 실린더 — 뽑기(개막) 은유. 6약실."""
    c = s / 2
    ch = "".join(f'<circle class="ch ch{i}" cx="{_f(c+c*0.55*math.cos(2*math.pi*i/6-math.pi/2))}" cy="{_f(c+c*0.55*math.sin(2*math.pi*i/6-math.pi/2))}" r="{_f(c*0.2)}"/>' for i in range(6))
    return (f'<svg class="{cls}" width="{s}" height="{s}" viewBox="0 0 {s} {s}" aria-hidden="true" fill="none" stroke="{col}" stroke-width="1">'
            f'<g class="cyl-r"><circle cx="{c}" cy="{c}" r="{_f(c*0.95)}"/>{ch}<circle cx="{c}" cy="{c}" r="{_f(c*0.12)}"/></g></svg>')


def hourglass(w=70, h=110, col="currentColor", cls="hg"):
    """모래시계 — 지금 앱 홈의 주인공. 선만."""
    return (f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 70 110" aria-hidden="true" fill="none" stroke="{col}" stroke-width="1.1" stroke-linecap="round">'
            '<path d="M8 6h54M8 104h54M10 6v4M60 6v4M10 100v4M60 100v4"/>'
            '<path d="M14 10c0 22 17 30 17 45S14 78 14 100h42c0-22-17-30-17-45s17-23 17-45z"/>'
            '<path class="sand-t" d="M22 28c6 8 12 12 13 18 1-6 7-10 13-18z" fill="currentColor" stroke="none" opacity=".35"/>'
            '<path class="sand-b" d="M18 100c3-9 10-13 17-14 7 1 14 5 17 14z" fill="currentColor" stroke="none" opacity=".5"/>'
            '<path class="sand-s" d="M35 56v30" stroke-dasharray="1.5 3" opacity=".6"/></svg>')


def jar(s=70, col="currentColor", cls="jar"):
    """실버릴리아 유리병 — 살아 있는 실버리움이 병 속에 떠 있음(빈 화면 · 로딩 표식)."""
    return (f'<svg class="{cls}" width="{s}" height="{_f(s*1.25)}" viewBox="0 0 70 88" aria-hidden="true" fill="none" stroke="{col}" stroke-width="1">'
            '<path d="M24 6h22M26 6v8c-10 4-16 12-16 26v30c0 8 6 12 14 12h22c8 0 14-4 14-12V40c0-14-6-22-16-26V6"/>'
            '<path d="M20 34c8 2 22 2 30 0" opacity=".45"/>'
            '<g class="blob"><path d="M35 50c7-1 11 4 10 9s-6 8-11 7-9-5-8-10 3-5 9-6z" fill="var(--sb)" fill-opacity=".25"/>'
            '<circle cx="44" cy="44" r="2.4" fill="var(--sb)" fill-opacity=".35"/><circle cx="27" cy="62" r="1.6" fill="var(--sb)" fill-opacity=".35"/></g></svg>')


def torn_clip(n=22, amp=2.6, seed=3, edge="bottom"):
    """찢긴 종이 가장자리 clip-path polygon(%)."""
    rnd = random.Random(seed)
    pts = []
    if edge == "bottom":
        pts += ["0 0", "100% 0"]
        for i in range(n, -1, -1):
            x = 100 * i / n
            pts.append(f"{_f(x)}% calc(100% - {_f(rnd.uniform(0, amp))}px)")
    else:  # 네 변 모두 조금씩
        for i in range(n + 1):
            pts.append(f"{_f(100*i/n)}% {_f(rnd.uniform(0, amp))}px")
        for i in range(n, -1, -1):
            pts.append(f"{_f(100*i/n)}% calc(100% - {_f(rnd.uniform(0, amp))}px)")
    return "polygon(" + ",".join(pts) + ")"


def quill(s=40, col="currentColor"):
    return (f'<svg class="quill" width="{s}" height="{s}" viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="{col}" stroke-width="1" stroke-linecap="round">'
            '<path d="M36 3C22 5 12 14 8 28l-3 9"/><path d="M36 3c-3 8-9 15-18 19M30 6c-6 2-12 6-15 12M25 15l-5 2"/></svg>')


# ───────── 휴대폰 틀 ─────────
def _tagcls(tag):
    """규칙 예외가 섞이면 붉게, 흐름 변경만이면 남색."""
    return "tag flow" if ("흐름 변경" in tag and "규칙 예외" not in tag) else "tag"


def phone(body, reg="ink", dark=False, cls="", label="", sub="", status=True, w=300, h=620, tag=""):
    """커버 화면(380dp를 300px로 줄여 그림). body는 .scr 안에 들어갈 HTML."""
    sb = ('<div class="sbar"><span>9:41</span><span class="sbi">'
          '<i></i><i></i><i></i></span></div>') if status else ""
    mode = "dk" if dark else "lt"
    if dark and REG[reg].get("exc_dark") and not tag:
        tag = "(규칙 예외) " + REG[reg]["exc_dark"]
    cap = ""
    if label:
        cap = f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption>'
    tg = f'<em class="{_tagcls(tag)}">{tag}</em>' if tag else ""
    return (f'<figure class="pf {cls}">{tg}<div class="ph r-{reg} {mode}" style="--w:{w}px;--h:{h}px">'
            f'<div class="scr">{sb}{body}</div></div>{cap}</figure>')


def wide(body, reg="ink", dark=False, label="", sub="", w=640, h=460, tag=""):
    """펼친 내부 화면(840dp 기준 축소)."""
    mode = "dk" if dark else "lt"
    if dark and REG[reg].get("exc_dark") and not tag:
        tag = "(규칙 예외) " + REG[reg]["exc_dark"]
    tg = f'<em class="{_tagcls(tag)}">{tag}</em>' if tag else ""
    cap = f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption>' if label else ""
    return (f'<figure class="pf wide">{tg}<div class="ph r-{reg} {mode}" style="--w:{w}px;--h:{h}px">'
            f'<div class="scr">{body}</div></div>{cap}</figure>')


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


# ───────── 무거운 장식은 <symbol> 한 번 + <use> ─────────
def symbols():
    def inner(svg):
        m = re.search(r'<svg[^>]*viewBox="([^"]+)"[^>]*>(.*)</svg>', svg, re.S)
        attrs = re.search(r'<svg([^>]*)>', svg).group(1)
        keep = " ".join(re.findall(r'(?:fill|stroke|stroke-width|opacity)="[^"]*"', attrs))
        return m.group(1), m.group(2), keep
    out = []
    for sid, svg in (("sy-rose", rose_window(260, op=1)), ("sy-guil", guilloche(120, op=1)),
                     ("sy-guil2", guilloche(120, R=7, r=4, d=.8, n=5, op=1)), ("sy-gear", gear(60))):
        vb, body, keep = inner(svg)
        out.append(f'<symbol id="{sid}" viewBox="{vb}"><g {keep}>{body}</g></symbol>')
    return '<svg class="sym" aria-hidden="true" width="0" height="0">' + "".join(out) + "</svg>"


def use(sid, w, h=None, cls="", style=""):
    h = h or w
    st = f' style="{style}"' if style else ""
    return f'<svg class="{cls}" width="{w}" height="{h}" aria-hidden="true"{st}><use href="#{sid}"/></svg>'


def links(w, h, segs, col="var(--ink2)", dash="2 3", r=2.6, sw=1):
    """끝에 작은 원이 달린 점선 잇기(단서판). segs = [(x1,y1,x2,y2), …] 또는 (x1,y1,x2,y2,'solid')."""
    out = []
    for s in segs:
        x1, y1, x2, y2 = s[:4]
        da = "" if (len(s) > 4 and s[4] == "solid") else f' stroke-dasharray="{dash}"'
        out.append(f'<path d="M{x1} {y1}L{x2} {y2}"{da}/>'
                   f'<circle cx="{x1}" cy="{y1}" r="{r}" fill="var(--bg)"/><circle cx="{x2}" cy="{y2}" r="{r}" fill="var(--bg)"/>')
    return (f'<svg class="abs z0" style="left:0;top:0" width="{w}" height="{h}" aria-hidden="true" fill="none" stroke="{col}" '
            f'stroke-width="{sw}">{"".join(out)}</svg>')
