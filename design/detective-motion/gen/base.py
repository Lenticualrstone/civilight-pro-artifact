"""탐정 모션 · 배치 시안 — 공통 조각 (색 토큰, 아이콘, 휴대폰 틀, 작은 부품).

색은 생성할 때 tokens/dist/lilac-raven.theme.json 에서 읽는다. 여기에는 hex를 손으로 적지 않는다.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
THEME = json.loads((ROOT / "tokens/dist/lilac-raven.theme.json").read_text(encoding="utf-8"))


def _v(x):
    return x["$value"] if isinstance(x, dict) else x


S = {m: {k: _v(v) for k, v in THEME["schemes"][m].items()} for m in ("light", "dark")}
G = {m: {k: _v(v) for k, v in THEME["palette"]["gray"][m].items()} for m in ("light", "dark")}

# 시안 안에서 쓰는 짧은 변수 이름 → 토큰 역할
ROLE = {
    "bg": "background", "surf": "surface", "sc": "surfaceContainer", "ink": "onSurface", "ink2": "onSurfaceVariant",
    "line": "outlineVariant", "line2": "outline", "prim": "primary", "onPrim": "onPrimary",
    "inv": "inverseSurface", "onInv": "inverseOnSurface",
    "acc": "accent", "onAcc": "onAccent", "accC": "accentContainer",
    "link": "link", "linkC": "linkContainer", "sub": "subtle", "subC": "subtleContainer", "meta": "meta", "glow": "glow",
    "mark": "tertiary", "markL": "markLine", "markC": "markContainer",
    "accB": "accentOnBand", "linkB": "linkOnBand", "markB": "markOnBand", "subB": "subtleOnBand", "bandSel": "bandSelection",
}
GRAY = {"sc2": "4", "g5": "5", "g7": "7", "g9": "9", "shc": None}


def var_map(mode):
    m = {k: S[mode][r] for k, r in ROLE.items()}
    m.update({k: G[mode][n] for k, n in GRAY.items() if n})
    # 그림자 색 = 가장 어두운 회색(라이트 12단계, 다크 1단계)
    m["shc"] = G[mode]["12"] if mode == "light" else G[mode]["1"]
    return m


L, D = var_map("light"), var_map("dark")


def vars_css(m):
    return ";".join(f"--{k}:{v}" for k, v in m.items())


def root_css():
    return ";".join(f"--{k}:light-dark({L[k]},{D[k]})" for k in L)


# ───────── 아이콘 (직접 그린 선 아이콘, 시안 A 계열) ─────────
IC = {
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "back": '<path d="M15 5l-7 7 7 7"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "more": '<circle cx="12" cy="5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="19" r="1.3"/>',
    "send": '<path d="M12 19V5M5 12l7-7 7 7"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
    "unlock": '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 7.6-1.7"/>',
    "person": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6"/>',
    "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
    "shield": '<path d="M12 3l7 3v6c0 4-3 7.5-7 9-4-1.5-7-5-7-9V6z"/>',
    "tack": '<path d="M9 3h6M10 3v6l-3 4h10l-3-4V3M12 13v8"/>',
    "pin": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
    "book": '<path d="M4 5.5C6 4.5 9 4.5 12 6c3-1.5 6-1.5 8-.5V19c-2-1-5-1-8 .5-3-1.5-6-1.5-8-.5z"/><path d="M12 6v13.5"/>',
    "hour": '<path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9"/>',
    "nodes": '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.3 11l7.4-4M8.3 13l7.4 4"/>',
    "pen": '<path d="M4 20l1-4L16 5l3 3L8 19z"/>',
    "wiki": '<path d="M4 5h7v15H4zM13 5h7v15h-7M6.5 9h2M15.5 9h2M15.5 12h2"/>',
    "home": '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
    "set": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
    "note": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h5"/>',
    "chevr": '<path d="M9 6l6 6-6 6"/>',
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "clip": '<path d="M8 12.5l6-6a3 3 0 0 1 4.2 4.2l-7.4 7.4a5 5 0 0 1-7-7L10 5"/>',
    "star": '<path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z" fill="currentColor" stroke="none"/>',
    "finger": '<path d="M8 11a4 4 0 0 1 8 0v3M6 13a6 6 0 0 1 12 0v1M12 11v6M9.5 14v3.5M14.5 14v4"/><path d="M4 11a8 8 0 0 1 16 0"/>',
    "folder": '<path d="M3 6.5h6l2 2h10V19H3z"/>',
    "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.9 1.4-2-.5-1.4.4-2.5 1.8-2.5H18a3 3 0 0 0 3-3A8.6 8.6 0 0 0 12 3z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
    "font": '<path d="M5 19L11 5h2l6 14M8 14h8"/>',
    "quote": '<path d="M5 18v-5a5 5 0 0 1 5-5M14 18v-5a5 5 0 0 1 5-5"/>',
    "type": '<path d="M5 6h14M12 6v13M9 19h6"/>',
    "motion": '<path d="M3 12h4l3-7 4 14 3-7h4"/>',
    "share": '<circle cx="6" cy="12" r="2.2"/><circle cx="17" cy="6" r="2.2"/><circle cx="17" cy="18" r="2.2"/><path d="M8 11l7-4M8 13l7 4"/>',
    "list": '<path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/>',
    "grid": '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    "undo": '<path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l2 2M14 9l2 2"/>',
    "eye": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
}


def ic(name, size=20, sw=1.7, style=""):
    body = re.sub(r"<(\w+)([^<>]*?)/>", r"<\1\2></\1>", IC[name])
    st = f' style="{style}"' if style else ""
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{st}>{body}</svg>')


# ───────── 탐정 표식 (직접 그림) ─────────
def medal(size=12, color="var(--markL)"):
    """자막 선 끝의 작은 원형 표식 — 원 + 네 꽃잎 점. 실버 팰리스 자막 틀의 메달을 단순화(선만)."""
    return (f'<svg aria-hidden="true" class="medal" width="{size}" height="{size}" viewBox="0 0 12 12" fill="none" stroke="{color}" stroke-width="1">'
            '<circle cx="6" cy="6" r="5"></circle><path d="M6 3.2v1.4M6 7.4v1.4M3.2 6h1.4M7.4 6h1.4"></path></svg>')


def star4(size=12, color="var(--mark)", cls="star4"):
    """새 단서 표시 — 네 갈래 별(면 없이 금 글자색). 반짝이지 않는다."""
    return (f'<svg aria-hidden="true" class="{cls}" width="{size}" height="{size}" viewBox="0 0 12 12">'
            f'<path d="M6 0.5 L7 5 L11.5 6 L7 7 L6 11.5 L5 7 L0.5 6 L5 5 Z" fill="{color}"></path></svg>')


def corner(size=18, color="var(--markL)", rot=0):
    """금 머리카락 선 모서리 장식 — 아르누보식 작은 말림(선만, 면 없음)."""
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 18 18" fill="none" stroke="{color}" stroke-width="1" '
            f'style="transform:rotate({rot}deg)"><path d="M1 17V6a5 5 0 0 1 5-5h11"></path><path d="M4 17V8.5A4.5 4.5 0 0 1 8.5 4H17" opacity=".55"></path>'
            '<path d="M6.5 6.5a1.6 1.6 0 1 1 0 .01"></path></svg>')


def corners(color="var(--markL)", size=16, inset=6):
    pos = [(f"top:{inset}px;left:{inset}px", 0), (f"top:{inset}px;right:{inset}px", 90),
           (f"bottom:{inset}px;right:{inset}px", 180), (f"bottom:{inset}px;left:{inset}px", 270)]
    return "".join(f'<span class="cn" style="{p}">{corner(size, color, r)}</span>' for p, r in pos)


def cap_rule(width="62%", color="var(--markL)", cls="cap"):
    """금 자막 선(M1의 정지 모양): 가는 선이 오른쪽 원형 표식에서 끝난다."""
    return f'<span class="{cls}" style="width:{width}"><i style="border-color:{color}"></i>{medal(11, color)}</span>'


def av(letter, size=30, ring=False, tone="sc"):
    r = "box-shadow:0 0 0 1.5px var(--surf),0 0 0 3px var(--acc);" if ring else ""
    return (f'<span class="av" style="width:{size}px;height:{size}px;font-size:{round(size * .42)}px;background:var(--{tone});{r}">{letter}</span>')


# ───────── 휴대폰 틀 ─────────
def statusbar(color="var(--ink)"):
    return (f'<div class="sb" style="color:{color}"><span>9:41</span><span class="sbi">'
            '<i style="width:12px"></i><i style="width:9px"></i><i style="width:16px;border-radius:2px"></i></span></div>')


def phone(inner, theme="lt", w=300, h=630, sb=True, sb_color="var(--ink)", bg="var(--bg)"):
    return (f'<div class="ph {theme}" style="width:{w}px;height:{h}px;background:{bg}">'
            + (statusbar(sb_color) if sb else "") + f'<div class="pin">{inner}</div><div class="gbar"></div></div>')


def wide(inner, theme="lt", w=720, h=470):
    return (f'<div class="ph wide {theme}" style="width:{w}px;height:{h}px">{statusbar()}<div class="pin row">{inner}</div></div>')


def top(title, left="menu", right=(), sub=None, rule=False, serif=False, size=18, rule_w="58%"):
    l = f'<span class="ib">{ic(left, 21)}</span>' if left else '<span style="width:6px"></span>'
    r = "".join(f'<span class="ib">{x if x.startswith("<") else ic(x, 20)}</span>' for x in right)
    t = (f'<div class="tt"><b class="{"serif" if serif else ""}" style="font-size:{size}px">{title}</b>'
         + (f'<small>{sub}</small>' if sub else "") + (cap_rule(rule_w) if rule else "") + "</div>")
    return f'<div class="top">{l}{t}{r}</div>'


def fab(icon="plus"):
    return f'<span class="fab">{ic(icon, 22, 2)}</span>'


def chip(t, on=False):
    return f'<span class="chip{" on" if on else ""}">{t}</span>'


def seg(opts, sel):
    return '<span class="seg">' + "".join(f'<span class="{"on" if o == sel else ""}">{o}</span>' for o in opts) + "</span>"


def searchbar(ph="이 프로젝트 검색 · 이름 · 본문", h=40):
    return f'<div class="srch" style="height:{h}px">{ic("search", 17)}<span>{ph}</span></div>'


def sec_head(t, right=""):
    return f'<div class="sh"><span>{t}</span>{right}</div>'
