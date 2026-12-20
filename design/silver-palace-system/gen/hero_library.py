"""2판 정밀 시안 — 서재 「기억 금고」 (접두사 hl-).

화면이 하는 일(범위 그대로): 프로젝트를 찾아 골라 열기 · 이어 쓰기 · 진행 중 | 보관 · 즐겨찾기 표시 · + 새 프로젝트 · 파일 열기 · 서재 패널.
모티브: 실버 팰리스 「기억 금고(Memory Vault)」 — 검은 허공에 깨진 종이 · 은 · 남색 조각이 떠 있고 위에서 스포트라이트,
라벨 = 숫자 테 알약 「7/57」 + 마름모 점 + 이름. 바닥에 빛나는 원, 탐정이 작게 서 있음(research/sp-visual-survey.md V2).
표지 = 지금 앱의 「현상 액자」(맑은 아크릴 두 장, 네 꼭지점 45°, 약한 무지개) — 앞에 나온 표지 하나는 **실제 WebGL 카드**
(detective-motion `card.py` kind 'card'), 나머지는 같은 판 모양 · 같은 여백 · 같은 뒤판 어긋남을 CSS · SVG로 맞춘 정지 그림.
표지 그림은 screens_library의 `_ART`(인라인 SVG)를 그대로 쓰고, 실제 카드에는 같은 SVG를 캔버스에 그려 `GLX.tex`로 올린다.
"""
import json
import math
import random

from base import IC, ic, phone, wide, star4, medal, astrolabe, use
from depth import layer, dust, cone, pool, xp_button, lay_table
from screens_library import _ART

PREFIX = "hl-"
USES_DM = True

# ───────── 예시 데이터 (같은 사건 세계) ─────────
# 진행 중 9권: 즐겨찾기 먼저, 그다음 최근 고친 순. 알약 「n/9」 = 진행 중 9권 가운데 몇째(실제 개수).
PROJ = [
    dict(k="palace", n="은빛 궁전의 밤", art="palace", fav=True, at="제2장 · 연회 다음 날", docs=42, ch=3, t="2시간 전"),
    dict(k="street", n="세인트 클레어 거리", art="street", fav=True, at="제5장 · 가스등 골목", docs=27, ch=5, t="어제"),
    dict(k="corridor", n="동쪽 회랑의 안개", art="corridor", at="제1장 · 회랑", docs=9, ch=1, t="12월 14일"),
    dict(k="seal", n="밀랍 봉인 편지", art="seal", at="제2장 · 편지", docs=15, ch=2, t="12월 9일"),
    dict(k="clock", n="시계탑 열두 시", art="clock", at="개요만", docs=6, ch=0, t="12월 2일"),
    dict(k="case", n="왕립 감찰원 기록", art="icon:case:#3B4253", at="위키만", docs=31, ch=0, t="11월 27일"),
    dict(k="term", n="실버리움 연구", art="icon:term:#4A4357", at="위키만", docs=12, ch=0, t="11월 20일"),
    dict(k="glove", n="회색 장갑", art="init:회:#5A534B", at="제1장", docs=4, ch=1, t="11월 11일"),
    dict(k="lamp", n="가스등 아래서", art="lamp", at="제1장", docs=3, ch=1, t="10월 30일"),
]
ARCH = [
    dict(k="inn", n="강가의 하숙집", art="init:강:#4E5560", at="보관 11월 3일", docs=18, t="11월 3일"),
    dict(k="fog", n="첫 습작 · 안개", art="corridor", at="보관 9월 21일", docs=7, t="9월 21일"),
    dict(k="rose", n="붉은 장미 정원", art="seal", at="보관 8월 2일", docs=11, t="8월 2일"),
]

# 자리(slot): (가운데 x, 위 y, 너비, 깊이 z). 커버 300×620. s0 = 맨 앞 스포트라이트(최근 · 이어 쓰기).
SLOTS = [   # 다섯째 값 = 알약 맞춤(c 가운데 · l 왼쪽 · r 오른쪽 · s 숫자만)
    (150, 246, 100, 3.6, "c"),   # s0 앞 가운데 — 이름 + 이어 쓰기
    (62, 132, 62, 3.0, "l"),     # s1 왼쪽 위
    (238, 124, 62, 3.05, "r"),   # s2 오른쪽 위
    (40, 268, 52, 3.25, "s"),    # s3 왼쪽 가운데
    (260, 262, 54, 3.3, "s"),    # s4 오른쪽 가운데
    (76, 440, 64, 3.85, "l"),    # s5 왼쪽 아래(가까움)
    (212, 446, 58, 3.9, "s"),    # s6 오른쪽 아래(가까움)
    (122, 104, 32, 2.4, "s"),    # s7 멀리
    (184, 112, 28, 2.3, "s"),    # s8 가장 멀리
]
ASLOTS = [(66, 292, 62, 3.0, "l"), (150, 162, 84, 3.2, "c"), (234, 330, 62, 3.05, "r")]
PH_W, PH_H = 300, 620
ASPECT = 96 / 66          # 판 높이/너비 — 현상 액자 판(셰이더 B = .66 × .96)과 같은 비

# ───────── 그림(SVG) ─────────
_ICON_FG = "#ECEAE4"


def art_inner(art):
    """60×80 viewBox 안쪽 SVG."""
    if art.startswith("icon:"):
        _, name, bg = art.split(":")
        body = IC[name]
        return (f'<rect width="60" height="80" fill="{bg}"/><rect width="60" height="80" fill="url(#hlvg)"/>'
                f'<g transform="translate(16 26) scale(1.17)" fill="none" stroke="{_ICON_FG}" stroke-width="1.1" '
                f'stroke-linecap="round" stroke-linejoin="round">{body}</g>')
    if art.startswith("init:"):
        _, ch, bg = art.split(":")
        return (f'<rect width="60" height="80" fill="{bg}"/><rect width="60" height="80" fill="url(#hlvg)"/>'
                f'<text x="30" y="48" text-anchor="middle" font-size="24" fill="{_ICON_FG}" '
                f'font-family="Song Myung, Noto Serif KR, serif">{ch}</text>')
    return _ART[art]


_VG = ('<defs><radialGradient id="hlvg" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".10"/>'
       '<stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient></defs>')


def art_svg(art, standalone=False):
    x = ' xmlns="http://www.w3.org/2000/svg"' if standalone else ' aria-hidden="true"'
    return f'<svg{x} viewBox="0 0 60 80" preserveAspectRatio="xMidYMid slice">{_VG}{art_inner(art)}</svg>'


def tex_map():
    """실제 카드에 올릴 그림 — 키 → 독립 SVG 문자열."""
    out = {f"hl-{p['k']}": art_svg(p["art"], True) for p in PROJ + ARCH}
    return out


# 판 모양 — 네 꼭지점 45° 팔각형(66 × 96 판, 다리 5.25 = 셰이더 CP .105). 그림 창은 여백 4(= PM .08), 다리 2.9.
OCT = "5.25,0 60.75,0 66,5.25 66,90.75 60.75,96 5.25,96 0,90.75 0,5.25"
OCT_CSS = "polygon(7.95% 0,92.05% 0,100% 5.47%,100% 94.53%,92.05% 100%,7.95% 100%,0 94.53%,0 5.47%)"
ART_CSS = "polygon(5% 0,95% 0,100% 3.3%,100% 96.7%,95% 100%,5% 100%,0 96.7%,0 3.3%)"


def plate_svg(cls, gid):
    return (f'<svg class="{cls}" viewBox="-1 -1 68 98" preserveAspectRatio="none" aria-hidden="true">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".78"/>'
            f'<stop offset=".45" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity=".32"/></linearGradient></defs>'
            f'<polygon points="{OCT}" fill="rgba(235,240,255,.035)" stroke="url(#{gid})" stroke-width="1" vector-effect="non-scaling-stroke"/>'
            f'<polygon points="{OCT}" transform="translate(.7 1)" fill="none" stroke="rgba(0,0,0,.35)" stroke-width=".8" vector-effect="non-scaling-stroke"/></svg>')


_uid = [0]


def frame(art, live=None):
    """2D 현상 액자: 어긋난 뒤판 + 그림 품은 앞판 + 모서리 빛 + 무지개 박막 + 서리 반사. live = 실제 카드 호스트 HTML."""
    _uid[0] += 1
    u = _uid[0]
    return (f'<span class="hl-fr">{plate_svg("hl-pl bk", f"hlg{u}b")}'
            f'<span class="hl-art">{art_svg(art)}</span>{plate_svg("hl-pl fr", f"hlg{u}f")}'
            f'<i class="hl-film"></i><i class="hl-frost"></i>{live or ""}</span>')


def live_host(key, ka=0, hue="0.86,0.9,1,0.55", extra=""):
    """지금 앱의 현상 액자(맑은 아크릴 두 장) — 실시간 WebGL. 판이 .hl-fr과 겹치게 자리를 맞춤."""
    return (f'<span class="lqst hm6 cmpc hl-ac" data-bud="90000" data-flip="1" data-hue="{hue}" data-ta="{key}" data-tb="{key}" data-tm="0" '
            f'data-ka="{ka}" data-kb="{ka}" data-shape="1" data-frame="0" data-irid="2" data-cardv="1" data-cs=".74"{extra}>'
            f'<canvas class="cardcv" aria-hidden="true"></canvas></span>')


def dia(s=6):
    return f'<i class="hl-dia" style="width:{s}px;height:{s}px"></i>'


def pill(i, total, name, fav=False, short=False):
    star = f'<span class="hl-fav">{star4(9, fill="var(--mk)")}</span>' if fav else ""
    nm = "" if short else f'<span class="t">{name}</span>'
    return f'<span class="hl-pill{" hl-ps" if short else ""}"><span class="n"><b>{i}</b>/{total}</span>{dia()}{nm}{star}</span>'


# ───────── 무대 조각 ─────────
def shards(seed, n, w, h, kinds="ppsn"):
    """깨진 종이 · 은 · 남색 조각 덩어리(SVG)."""
    r = random.Random(seed)
    out = []
    for i in range(n):
        cx, cy = r.uniform(.18, .82) * w, r.uniform(.18, .82) * h
        s = r.uniform(.16, .34) * min(w, h)
        k = r.choice(kinds)
        m = r.randint(3, 5)
        a0 = r.uniform(0, 6.28)
        pts = []
        for j in range(m):
            a = a0 + j * 6.283 / m + r.uniform(-.35, .35)
            rr = s * r.uniform(.55, 1)
            pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a) * .8:.1f}")
        p = " ".join(pts)
        if k == "p":
            out.append(f'<polygon points="{p}" fill="#D9D3C4" opacity=".82"/>'
                       f'<polygon points="{p}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width=".6" stroke-dasharray="{s * .9:.0f} 400"/>'
                       f'<path d="M{cx - s * .35:.1f} {cy - s * .05:.1f}h{s * .6:.1f}M{cx - s * .35:.1f} {cy + s * .12:.1f}h{s * .42:.1f}" stroke="#6b6458" stroke-width=".5" opacity=".55"/>')
        elif k == "s":
            out.append(f'<polygon points="{p}" fill="url(#hlsv)"/>'
                       f'<polygon points="{p}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width=".5" stroke-dasharray="{s * .7:.0f} 400"/>')
        else:
            out.append(f'<polygon points="{p}" fill="#1C2546"/><polygon points="{p}" fill="none" stroke="#8FA3E6" stroke-opacity=".35" stroke-width=".5" stroke-dasharray="{s * .6:.0f} 400"/>')
    return out


def cluster(x, y, w, h, seed, n, dur, blur=0, op=1, rot=0):
    sh = shards(seed, n, w, h)
    g = "".join(sh)
    st = f"left:{x}px;top:{y}px;width:{w}px;height:{h}px;--d:{dur}s;--r:{rot}deg;opacity:{op}" + (f";filter:blur({blur}px)" if blur else "")
    return (f'<svg class="hl-cl" style="{st}" viewBox="0 0 {w} {h}" aria-hidden="true">'
            f'<defs><linearGradient id="hlsv" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#C9CDD6"/><stop offset="1" stop-color="#5E636E"/></linearGradient></defs>'
            f'<g>{g}</g></svg>')


DETECTIVE = ('<svg class="hl-det" viewBox="0 0 20 46" aria-hidden="true"><g fill="#060608">'
             '<path d="M5.4 7.6h9.2l-1-5.4H6.4z"/><path d="M3 7.4h14v1.3H3z"/><circle cx="10" cy="11.4" r="2.9"/>'
             '<path d="M6 14.6h8l2.4 21.4h-4l-.6 9.4H8.2l-.6-9.4H3.6z"/></g>'
             '<path d="M6 14.8l-2.3 21M5.5 7.6l1-5.2" stroke="#E8ECFA" stroke-opacity=".55" stroke-width=".5" fill="none"/></svg>')


def void_layer(light=False):
    return layer('<div class="hl-void"><i class="hl-horizon"></i><i class="hl-floor"></i></div>', 0, "z0 허공 · 바닥 반사(아래로 갈수록 밝은 검은 거울)")


def frag_layer(variant=0):
    cl = (cluster(-8, 96, 92, 70, 7 + variant, 9, 13, .6, .55, -4)
          + cluster(214, 214, 96, 76, 11 + variant, 10, 17, .3, .7, 5)
          + cluster(108, 498, 120, 64, 23 + variant, 8, 15, 0, .55, -2)
          + cluster(160, 56, 70, 44, 31 + variant, 6, 19, 1.1, .35, 8)
          + cluster(-14, 360, 60, 50, 41 + variant, 5, 21, .8, .45, 3))
    return f'<div class="hl-frag" data-z style="--z:-1.6" data-zl="z1 먼 조각 · 종이 · 은 · 남색(거꾸로 시차)">{cl}</div>'


def ring(top=None):
    """바닥의 빛나는 원 — 천문 고리를 바닥에 눕혀 천천히 돎(늘 도는 것)."""
    t = f";top:{top}px" if top is not None else ""
    return (f'<div class="hl-ring" data-z style="--z:1{t}" data-zl="z1 바닥 고리(180초)"><div class="flat"><div class="slow">{astrolabe(190, hand=False)}</div></div></div>')


def mist():
    """수평선 근처 옅은 안개 두 겹 — 26 · 34초에 좌우로 흐름."""
    return '<div class="hl-mist" data-z style="--z:1.4" data-zl="z1 안개 두 겹" aria-hidden="true"><i></i><i></i></div>'


def lights(slots, sel=None):
    """z2 빛 — 위 가운데 큰 원뿔(주) + 자리마다 좁은 원뿔. 모두 위에서 아래로(그림자는 아래로)."""
    c = cone("50%", "92%", "76%", "15deg", "rgba(222,228,255,.15)")
    for i, (x, y, w, z, _) in enumerate(slots[1:7], 1):
        c += (f'<i class="cone hl-sc" data-s="{i}" aria-hidden="true" style="--cx:{x / PH_W * 100:.1f}%;--cw:{w * 2.2 / PH_W * 100:.0f}%;'
              f'--ch:{(y + w * ASPECT + 30) / PH_H * 100:.0f}%;--ca:9deg;--cc:rgba(222,228,255,.075)"></i>')
    pools = "".join(f'<i class="hl-pool" style="left:{x}px;top:{min(y + w * ASPECT + 44, 590)}px;width:{w * 1.5:.0f}px"></i>' for x, y, w, z, _ in slots[:7])
    return layer(c + pools + dust(34, .5, .55, "232,236,255"), 2, "z2 빛 · 위 원뿔 7 + 바닥 웅덩이 + 먼지 34")


def cover_btn(p, i, slot, total, setid="a", home=False, short=False, live=None):
    x, y, w, z, al = slot
    short = short or al == "s"
    art = p["art"]
    ka = 1 if art.startswith(("icon:", "init:")) else 0
    meta = f'{p["at"]} · {p["t"]}' if setid == "a" else p["at"]
    attrs = (f'data-k="{p["k"]}" data-tex="hl-{p["k"]}" data-ka="{ka}" data-set="{setid}" data-name="{p["n"]}" '
             f'data-meta="{meta}" data-docs="{p["docs"]}" data-ch="{p.get("ch", 0)}" data-i="{i}"' + (' data-home="1" data-zl="z3 표지 · 현상 액자(맨 앞 = 실시간) · z4 알약"' if home else ""))
    st = f"--x:{x};--y:{y};--w:{w};--z:{z};--i:{i};--bd:{7 + (i * 1.7) % 5:.1f}s;--bo:{-i * 1.3:.1f}s"
    cont = (f'<span class="hl-cont">{ic("chevr", 11)}<b>이어 쓰기</b> · {p["at"]}</span>' if home else "")
    label = f'{p["n"]}' + (" · 즐겨찾기" if p.get("fav") else "")
    return (f'<button type="button" class="hl-cov a{al}{" hl-short" if short else ""}" data-z style="{st}" {attrs} aria-label="{label}">'
            f'<span class="hl-bob">{frame(art, live)}</span>'
            f'{pill(i, total, p["n"], p.get("fav"), short)}{cont}</button>')


def top(title="서재"):
    return (f'<div class="hl-top" data-z style="--z:5" data-zl="z5 조작 · 위 막대 · 탭 · +">'
            f'<button type="button" class="ib" data-hl="menu" aria-label="서재 패널 열기">{ic("menu")}</button>'
            f'<span class="t">{title}</span>'
            f'<span class="ib" title="파일 열기">{ic("folder", 19)}</span></div>')


def tabs(on="a", n=(9, 3)):
    a, b = (' aria-selected="true"', ' aria-selected="false"') if on == "a" else (' aria-selected="false"', ' aria-selected="true"')
    return (f'<div class="hl-tabs" data-z style="--z:5" role="tablist">'
            f'<button type="button" role="tab" data-hl-tab="a"{a}>진행 중<span class="c">{n[0]}</span></button>'
            f'<button type="button" role="tab" data-hl-tab="b"{b}>보관<span class="c">{n[1]}</span></button><i class="hl-tbar"></i></div>')


def plate():
    """고른 표지의 진열 판(z5) — 이름 · 메타 · 주 단추 「열기」 + ⋮(즐겨찾기 · 보관 · 프로젝트 설정)."""
    return (f'<div class="hl-plate" data-z style="--z:5" data-zl="z5 진열 판 · 열기">'
            f'<div class="rl">{medal(11)}</div>'
            f'<div class="nm"><span class="no"></span><b class="tt"></b></div>'
            f'<div class="me"></div>'
            f'<div class="st"><span><b class="dc"></b> 문서</span><span class="sep"></span><span class="mt"></span></div>'
            f'<div class="acts a"><span class="btn hl-go">열기</span><span class="btn ol hl-cb">{ic("chevr", 14)}이어 쓰기</span><span class="btn ol hl-ib">{ic("more", 17)}</span></div>'
            f'<div class="acts b"><span class="btn hl-go">{ic("undo", 15)}진행 중으로</span><span class="btn ol hl-del">지우기…</span></div>'
            f'<button type="button" class="hl-close" data-hl="close" aria-label="고르기 그만">{ic("x", 15)}</button></div>')


NAV = [("home", "홈", "", "즐겨찾기한 프로젝트가 떠 있는 곳"), ("book", "서재", "9", "지금 여기 · 보관 3"), ("star", "즐겨찾기", "5", "프로젝트 · 위키 문서"),
       ("note", "조사 수첩", "12", "메모 · 공유한 링크"), ("lock", "기밀 서고", "", "본인 확인 뒤 열림")]


def panel():
    rows = "".join(
        f'<div class="nv{" on" if t == "서재" else ""}"><span class="c">{ic(i, 17, 1.5)}</span><span class="l">{t}<small>{sub}</small></span>'
        f'{f"<span class=n>{n}</span>" if n else ""}{dia(6) if t == "서재" else ""}</div>' for i, t, n, sub in NAV)
    return (f'<div class="hl-scrim" data-hl="scrim"></div><i class="hl-pnsh"></i>'
            f'<nav class="hl-pn" data-z style="--z:5" data-zl="z5 서재 패널 · 가죽 등 + 종이 쪽" aria-label="서재 패널"><i class="spine"></i><div class="pg">'
            f'<span class="hl-pnastro"><span class="slow">{astrolabe(200, hand=False)}</span></span><i class="rib"></i>'
            f'<div class="hd">{medal(15)}<span class="lat">Civilight</span><span class="sub">수사 노트</span></div>'
            f'<div class="rule2"></div><div class="rows">{rows}</div>'
            f'<div class="tally"><span><b>9</b> 진행 중</span><i></i><span><b>3</b> 보관</span></div>'
            f'<div class="nv ft"><span class="c">{ic("set", 17, 1.5)}</span><span class="l">설정</span></div></div></nav>')


def fab():
    return f'<span class="fab hl-fab" data-z style="--z:5" title="새 프로젝트">{ic("plus", 22)}</span>'


def _live_phone(f, cls):
    return (f.replace('class="ph ', 'class="ph live hl-v ' + cls + " ", 1)
             .replace('<figure class="pf hl">', f'<figure class="pf hl">{xp_button()}', 1))


def vault(state="default", sel=None, tab="a", pn=False):
    """① 기본 · ② 고른 · ④ 보관 — 같은 금고, 처음 상태만 다름. 모두 실제로 눌러 볼 수 있음."""
    home_live = live_host("hl-palace") if state != "arc" else ""
    covers = ""
    for i, (p, s) in enumerate(zip(PROJ, SLOTS)):
        lv = None
        if i == 0 and sel is None and state != "arc":
            lv = home_live
        if sel is not None and i == sel:
            lv = live_host(f"hl-{p['k']}", 1 if p["art"].startswith(("icon:", "init:")) else 0)
        covers += cover_btn(p, i + 1, s, len(PROJ), "a", home=(i == 0), live=lv).replace(
            'class="hl-cov', 'class="hl-cov on' if (sel is not None and i == sel) else 'class="hl-cov', 1)
    for i, (p, s) in enumerate(zip(ARCH, ASLOTS)):
        covers += cover_btn(p, i + 1, s, len(ARCH), "b")
    info = f'<div class="hl-arcnote" data-z style="--z:4">{ic("vault", 13)}<span>보관한 이야기는 홈 · 이어 쓰기에 나오지 않아요</span></div>'
    empty_line = '<div class="hl-hint" data-z style="--z:4">표지를 누르면 앞으로 불러와요</div>'
    body = (void_layer() + frag_layer() + mist() + ring()
            + f'<div class="hl-det-w" data-z style="--z:3.2">{DETECTIVE}</div>'
            + lights(SLOTS) + covers + info + empty_line + plate() + top() + tabs(tab) + fab() + panel())
    cls = {"default": "", "sel": "hl-sel", "arc": "hl-arc"}[state] + (" hl-pnon" if pn else "")
    if state == "default":
        lab, sub = ("서재 · 기억 금고 — 정밀 시안 ①(기본)",
                    "검은 허공에 아홉 권이 깊이마다 떠 있고, 맨 앞 한 권(최근 · 이어 쓰기)은 지금 앱의 현상 액자가 실시간으로 돕니다. 표지를 눌러 보세요 — 앞으로 날아와 스포트라이트 가운데에 서고 나머지는 어둠 속으로. 「보관」 탭 · ☰ 패널도 눌러 보세요. 포인터를 움직이면 층과 아크릴 판이 함께 기웁니다.")
        tag = "(흐름 변경) 눌러 고른 뒤 「열기」"
    elif state == "sel":
        lab, sub = ("② 고른 상태 — 「세인트 클레어 거리」를 앞으로",
                    "고른 표지가 들림 e3로 앞으로 나와 위 원뿔 하나만 받고, 실제 아크릴 카드가 그 표지로 바뀌며 눌림 반응(320ms · 무지개 띠 한 번)이 지나갑니다. 나머지는 흑백 · 30% 불투명으로 물러남. 아래 진열 판 = 이름 · 지금 장 · 「열기」 · ⋮(맨 앞 한 권이면 「이어 쓰기」도). 빈 곳이나 ×를 누르면 제자리로.")
        tag = "(흐름 변경) 고른 뒤 「열기」"
    else:
        lab, sub = ("④ 보관 탭 — 금고 안쪽, 불 꺼진 선반",
                    "진행 중 표지는 아래 어둠으로 가라앉고, 보관한 세 권이 흑백으로 떠오릅니다. 빛은 원뿔 하나만 약하게. 표지를 누르면 「진행 중으로」 · 「지우기…」(진홍, 늘 확인 창). 새 프로젝트 +는 숨김. 「진행 중」을 눌러 돌아가 보세요.")
        tag = ""
    f = phone(body, "vault", True, cls="hl", label=lab, sub=sub, tag=tag)
    return _live_phone(f, cls)


def panel_phone():
    """⑤ 서재 패널 — 왼쪽 경첩으로 노트를 펼치듯(S6)."""
    body = (void_layer() + frag_layer(1) + mist() + ring() + lights(SLOTS)
            + "".join(cover_btn(p, i + 1, s, len(PROJ), "a", home=(i == 0)) for i, (p, s) in enumerate(zip(PROJ, SLOTS)))
            + top() + tabs() + fab() + panel())
    f = phone(body, "vault", True, cls="hl", label="⑤ 서재 패널 — 노트를 펼치듯 경첩으로",
              sub="☰를 누르면 패널이 왼쪽 가장자리를 경첩으로 −96°에서 0°까지 돌며 열리고(0.62초), 돌아가는 동안 면의 그늘이 걷히며 금고 쪽으로 드리운 그림자가 자랍니다. 바탕을 누르면 다시 접힘. 줄은 지금 앱 그대로 다섯 + 설정.")
    f = _live_phone(f, "hl-pnon hl-pnonly")
    return f.replace("</figcaption>", '<button type="button" class="hl-reset" data-hlpn="1">경첩 다시 보기</button></figcaption>', 1)


def empty_phone():
    """④-2 빈 서재 — 그림 없는 빈 아크릴(지금 앱 끝 칸 p4) 한 장 + 가운데 「+」."""
    host = live_host("p4", 0, extra=' data-hlempty="1"')
    fr = (f'<button type="button" class="hl-cov hl-emp" data-zl="z3 빈 아크릴(실시간)" data-z style="--x:150;--y:178;--w:118;--z:3.6;--bd:9s;--bo:0s" aria-label="새 프로젝트">'
          f'<span class="hl-bob"><span class="hl-fr e">{plate_svg("hl-pl bk", "hlgeb")}{plate_svg("hl-pl fr", "hlgef")}<i class="hl-film"></i>{host}'
          f'<span class="hl-plus">{ic("plus", 26, 1.6)}</span></span></span></button>')
    txt = (f'<div class="hl-empt" data-z style="--z:4.5" data-zl="z4 글 · 단추"><b>서재가 비었어요</b><span>첫 이야기를 금고에 넣어 보세요</span>'
           f'<div class="row"><span class="btn">{ic("plus", 15)}새 프로젝트</span><span class="btn ol">{ic("folder", 15)}파일 열기</span></div></div>')
    li = layer(cone("50%", "88%", "70%", "14deg", "rgba(222,228,255,.17)") + '<i class="hl-pool" style="left:150px;top:432px;width:170px"></i>'
               + dust(30, .5, .5, "232,236,255"), 2, "z2 빛 · 원뿔 하나 + 먼지")
    body = (void_layer() + frag_layer(2) + mist() + ring(262) + f'<div class="hl-det-w" data-z style="--z:3.2;left:60px;top:470px">{DETECTIVE}</div>'
            + li + fr + txt + top() + tabs("a", (0, 0)))
    f = phone(body, "vault", True, cls="hl", label="④-2 빈 서재 — 빈 아크릴 한 장",
              sub="프로젝트가 하나도 없을 때. 지금 앱 홈의 끝 칸과 같은 「그림 없는 빈 아크릴 + 가운데 +」가 원뿔 아래 떠 있음(실시간). 판을 눌러 보세요 — 눌림 반응이 지나갑니다. 글은 두 줄, 단추는 새 프로젝트 · 파일 열기.")
    return _live_phone(f, "hl-empty")


# ───────── ③ 밝은 변형 — 흰 박물관 진열실 ─────────
VIT = [  # (프로젝트 번호, 가운데 x, 위 y, 진열장 너비, 깊이)
    (7, 60, 146, 64, 2.6), (2, 150, 136, 68, 2.5), (3, 240, 146, 64, 2.6),
    (0, 84, 300, 110, 3.5), (1, 216, 300, 110, 3.5),
]
_ARCH_SVG = ('<svg class="arches" viewBox="0 0 300 200" preserveAspectRatio="none" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".8">'
             + "".join(f'<path d="M{x0} 200V78a{w / 2} {w / 2} 0 0 1 {w} 0V200"/><path d="M{x0 + 5} 200V80a{w / 2 - 5} {w / 2 - 5} 0 0 1 {w - 10} 0V200" opacity=".5"/>'
                       for x0, w in ((18, 84), (108, 84), (198, 84)))
             + '</svg>')
_FLOOR_SVG = ('<svg class="floor" viewBox="0 0 300 300" preserveAspectRatio="none" aria-hidden="true" stroke="currentColor" stroke-width=".6" fill="none">'
              + "".join(f'<path d="M{150 + (x - 150) * .18:.1f} 0L{x} 300"/>' for x in range(-150, 451, 50))
              + "".join(f'<path d="M0 {y}H300"/>' for y in (14, 34, 62, 100, 150, 214))
              + '</svg>')


def vitrine(p, i, x, y, w, z):
    h_case = w * ASPECT * .78 + 26
    fw = w * .62
    zl = ' data-zl="z3 유리장 · 떠 있는 표지 · 받침 이름판"' if i == 1 else ""
    return (f'<div class="hl-vit"{zl} data-z style="--z:{z};left:{x - w / 2}px;top:{y}px;width:{w}px;--ch:{h_case:.0f}px;--bd:{8 + i}s;--bo:{-i * 1.7}s">'
            f'<i class="lamp"></i><span class="case"><i class="glare"></i>'
            f'<span class="hl-bob" style="width:{fw:.0f}px">{frame(p["art"])}</span><i class="hl-vsh"></i></span>'
            f'<span class="plinth"><span class="pl">{pill(i, 9, p["n"], p.get("fav"), short=w < 80)}</span></span></div>')


def museum():
    deco = f'<div class="hl-wall"><i class="wain"></i>{_FLOOR_SVG}</div>'
    relief = f'<div class="hl-wall rel">{_ARCH_SVG}<div class="rose"><div class="slow">{use("sy-rose", 360, 360)}</div></div></div>'
    track = (f'<div class="hl-wall rel"><i class="track"></i>{"".join(f"<i class=hd style=left:{x}px></i>" for _, x, _, _, _ in VIT)}</div>')
    li = "".join(cone(f"{x / PH_W * 100:.1f}%", f"{w * 1.9 / PH_W * 100:.0f}%", f"{(y + 140) / PH_H * 100:.0f}%", "12deg", "rgba(255,255,255,.55)") for _, x, y, w, _ in VIT)
    vits = "".join(vitrine(PROJ[k], k + 1, x, y, w, z) for k, x, y, w, z in VIT)
    body = (layer(deco, 0, "z0 흰 벽 · 징두리 · 윤 나는 바닥(이음매 원근)") + layer(relief, 1, "z1 벽 부조 · 아치 셋 · 장미창(180초)")
            + layer(track + li + dust(26, .5, .8, "150,140,120"), 2, "z2 빛 · 천장 레일 조명 5 + 먼지")
            + vits + '<div class="hl-hint lt" data-z style="--z:4">진열장을 눌러 보세요</div>' + top() + tabs() + fab())
    f = phone(body, "vault", False, cls="hl", label="③ 밝은 변형 — 흰 진열실, 유리장 + 위 조명",
              sub="밝은 테마는 검은 허공 대신 흰 박물관 진열실. 천장 레일 조명이 유리장마다 하나씩 내려오고, 표지는 유리장 안에서 떠 있으며 받침대 이름판 = 숫자 알약. 바닥은 윤이 나 받침대가 비침(box-reflect). 진열장을 누르고 있으면 표지가 들립니다.")
    return _live_phone(f, "hl-mu")


# ───────── ⑥ 펼친 화면 ─────────
WSLOTS = [(200, 84, 88, 3.6, "c"), (66, 96, 60, 3.0, "l"), (334, 92, 60, 3.05, "r"), (82, 262, 62, 3.4, "l"), (318, 256, 62, 3.4, "r"), (200, 296, 54, 3.1, "c")]


def wide_vault():
    covers = ""
    for i, (p, sl) in enumerate(zip(PROJ, WSLOTS)):
        cv = cover_btn(p, i + 1, sl, 9, "a")
        covers += cv.replace('class="hl-cov', 'class="hl-cov wd' + (" on" if i == 0 else ""), 1)
    c = cone("49%", "60%", "100%", "13deg", "rgba(222,228,255,.14)")
    for x, y, w, z, _ in WSLOTS[1:]:
        c += cone(f"{x / 400 * 100:.1f}%", f"{w * 2.2 / 400 * 100:.0f}%", f"{(y + w * ASPECT + 40) / 460 * 100:.0f}%", "9deg", "rgba(222,228,255,.07)")
    pools = "".join(f'<i class="hl-pool" style="left:{x}px;top:{min(y + w * ASPECT + 40, 430)}px;width:{w * 1.5:.0f}px"></i>' for x, y, w, z, _ in WSLOTS)
    left = (f'<div class="hl-wl">{void_layer()}{frag_layer(3)}{mist()}'
            f'<div class="hl-ring" data-z style="--z:1;left:104px;top:300px"><div class="flat"><div class="slow">{astrolabe(190, hand=False)}</div></div></div>'
            f'{layer(c + pools + dust(30, .49, .5), 2, "z2 빛")}{covers}'
            f'<div class="hl-top" style="top:0;right:0"><span class="ib">{ic("menu")}</span><span class="t">서재</span><span class="ib">{ic("folder", 19)}</span></div>'
            f'{tabs()}</div>')
    p = PROJ[0]
    right = (f'<aside class="hl-wr" data-z style="--z:4" data-zl="z4 진열 판 · 실제 아크릴">'
             f'<div class="stage"><span class="hl-fr w">{live_host("hl-palace")}</span></div>'
             f'<div class="rl">{medal(11)}</div><div class="nm"><span class="no">{pill(1, 9, "", True, True)}</span><b class="tt">{p["n"]}</b></div>'
             f'<div class="me">{p["at"]} · {p["t"]}</div><div class="st"><span><b class="dc">{p["docs"]}</b> 문서</span><span class="sep"></span><span>장 <b class="chs">{p["ch"]}</b></span></div>'
             f'<div class="acts"><span class="btn hl-go">열기</span><span class="btn ol">{ic("chevr", 14)}이어 쓰기</span><span class="btn ol hl-ib">{ic("more", 17)}</span></div></aside>')
    f = wide(left + right, "vault", True, label="⑥ 펼친 화면 — 금고 + 오른쪽 진열 판(실제 아크릴)",
             sub="왼쪽은 금고(여섯 권이 깊이마다 · 원뿔 · 먼지 · 바닥 고리), 오른쪽은 고른 한 권의 진열 판. 판 위의 현상 액자가 실시간으로 돌고, 왼쪽 표지를 누르면 그 그림으로 바뀌며 눌림 반응이 지나갑니다.",
             tag="(흐름 변경) 고른 뒤 「열기」")
    return f.replace('class="ph ', 'class="ph live hl-v hl-w ', 1).replace('<figure class="pf wide">', '<figure class="pf wide hl">', 1)


# ───────── CSS ─────────
CSS = r"""
.hl .scr{background:transparent}
.hl .lyr{pointer-events:none}
.hl .ph.r-vault{--key:radial-gradient(60% 40% at 50% -6%,light-dark(rgba(255,255,255,.9),rgba(214,222,255,.12)),transparent 70%)}
/* 아래로 떨어지는 그림자(위 가운데 빛) */
.hl .ph{--hl-d1:drop-shadow(0 1px 0 rgba(0,0,0,.5)) drop-shadow(0 10px 10px light-dark(rgba(40,40,60,.22),rgba(0,0,0,.65)));
  --hl-d3:drop-shadow(0 1px 0 rgba(0,0,0,.5)) drop-shadow(0 22px 22px light-dark(rgba(40,40,60,.3),rgba(0,0,0,.8))) drop-shadow(0 46px 40px light-dark(rgba(40,40,60,.18),rgba(0,0,0,.6)))}

/* z0 허공 — 위는 깊은 먹, 아래로 검은 거울 바닥 */
.hl-void{position:absolute;inset:0;background:
  radial-gradient(120% 34% at 50% 100%,light-dark(rgba(120,124,150,.22),rgba(120,132,190,.10)),transparent 70%),
  linear-gradient(light-dark(#E4E4EA,#040405) 0%,light-dark(#ECECF1,#08080B) 58%,light-dark(#DCDCE3,#0D0E13) 100%)}
.hl-horizon{position:absolute;left:0;right:0;top:63%;height:1px;background:linear-gradient(90deg,transparent,light-dark(rgba(0,0,0,.12),rgba(200,210,255,.12)) 30%,light-dark(rgba(0,0,0,.12),rgba(200,210,255,.12)) 70%,transparent)}
.hl-floor{position:absolute;left:0;right:0;top:63%;bottom:0;background:
  repeating-linear-gradient(90deg,transparent 0 37px,light-dark(rgba(0,0,0,.025),rgba(255,255,255,.018)) 37px 38px),
  linear-gradient(light-dark(rgba(255,255,255,.4),rgba(255,255,255,.02)),transparent 40%);
  mask:linear-gradient(transparent,#000 30%)}

/* z1 먼 조각 덩어리 — 천천히 떠다니며 조금 돎 */
.hl-frag{position:absolute;inset:0;pointer-events:none}
.hl-cl{position:absolute;overflow:visible;animation:hl-drift var(--d,15s) ease-in-out infinite alternate;filter:drop-shadow(0 8px 6px rgba(0,0,0,.5))}
@keyframes hl-drift{from{transform:translate(0,-5px) rotate(calc(var(--r) * -1))}to{transform:translate(4px,6px) rotate(var(--r))}}

/* 수평선 안개 */
.hl-mist{position:absolute;inset:0;pointer-events:none}
.hl-mist i{position:absolute;left:-30%;width:120%;height:70px;top:57%;border-radius:50%;filter:blur(14px);
  background:radial-gradient(closest-side,light-dark(rgba(255,255,255,.75),rgba(170,182,236,.075)),transparent);animation:hl-mist 26s ease-in-out infinite alternate}
.hl-mist i+i{left:10%;width:110%;top:68%;height:54px;animation-duration:34s;animation-direction:alternate-reverse;opacity:.8}
@keyframes hl-mist{from{transform:translateX(-18px)}to{transform:translateX(22px)}}
/* 바닥의 빛나는 원(천문 고리를 눕힘) */
.hl-ring{position:absolute;left:55px;top:346px;width:190px;height:190px;pointer-events:none}
.hl-ring .flat{width:100%;height:100%;transform:perspective(500px) rotateX(76deg);color:light-dark(#6b6f80,#B9C4F2);opacity:.55;
  filter:drop-shadow(0 0 3px light-dark(transparent,rgba(160,178,255,.55)))}
.hl-ring .slow svg{display:block}
.hl-det-w{position:absolute;left:144px;top:444px;width:12px;height:28px;pointer-events:none}
.hl-det{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 6px 3px rgba(0,0,0,.7))}
.hl-det-w::before{content:"";position:absolute;left:-16px;right:-16px;top:-6px;bottom:-4px;border-radius:50%;
  background:radial-gradient(closest-side,light-dark(transparent,rgba(190,202,255,.20)),transparent);filter:blur(2px)}
.hl-det-w::after{content:"";position:absolute;left:-6px;right:-6px;bottom:-3px;height:4px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.6),transparent)}

/* z2 빛 웅덩이(바닥) — 원뿔이 바닥에 닿은 자리 */
.hl-pool{position:absolute;height:14px;translate:-50% 0;border-radius:50%;pointer-events:none;
  background:radial-gradient(closest-side,light-dark(rgba(255,255,255,.9),rgba(214,222,255,.16)),transparent);filter:blur(2px)}
.hl-pool::after{content:"";position:absolute;left:30%;right:30%;top:-40px;height:46px;background:linear-gradient(transparent,light-dark(rgba(255,255,255,.4),rgba(214,222,255,.05)));filter:blur(4px)}

/* z3 표지 — 깊이마다 따로 떠 있는 현상 액자 */
.hl .ph .hl-cov{position:absolute;left:calc(var(--x) * 1px - var(--w) * .5px);top:calc(var(--y) * 1px);width:calc(var(--w) * 1px);
  padding:0;margin:0;border:0;background:none;color:inherit;font:inherit;cursor:pointer;text-align:center;display:flex;flex-direction:column;align-items:center;gap:7px;
  z-index:calc(10 + var(--z) * 10);-webkit-tap-highlight-color:transparent;
  transition:left .62s cubic-bezier(.2,.8,.2,1),top .62s cubic-bezier(.2,.8,.2,1),width .62s cubic-bezier(.2,.8,.2,1),translate .5s cubic-bezier(.2,0,0,1),
    filter .45s,opacity .45s,transform .55s cubic-bezier(.2,.8,.2,1)}
.hl .ph .hl-cov.al{align-items:flex-start}.hl .ph .hl-cov.ar{align-items:flex-end}
.hl-sel .hl-cov.on{align-items:center!important}
.hl-cov:focus-visible{outline:1.5px solid var(--ac);outline-offset:6px;border-radius:4px}
.hl-bob{display:block;width:100%;animation:hl-bob var(--bd,8s) ease-in-out var(--bo,0s) infinite alternate;filter:var(--hl-d1);transition:filter .4s}
@keyframes hl-bob{from{transform:translateY(-3px) rotate(-.6deg)}to{transform:translateY(4px) rotate(.5deg)}}
.hl-fr{position:relative;display:block;width:100%;aspect-ratio:66/96}
.hl-pl{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.hl-pl.bk{transform:translate(4.2%,3.4%) rotate(2.6deg) scale(1.015);opacity:.75}
.hl-art{position:absolute;left:6.06%;right:6.06%;top:4.17%;bottom:4.17%;clip-path:""" + ART_CSS + r""";transition:opacity .25s}
.hl-art svg{display:block;width:100%;height:100%}
.hl-art::after{content:"";position:absolute;inset:0;background:linear-gradient(162deg,rgba(255,255,255,.16),transparent 34%,transparent 70%,rgba(0,0,0,.25))}
.hl-film{position:absolute;inset:0;clip-path:""" + OCT_CSS + r""";mix-blend-mode:screen;opacity:.5;pointer-events:none;
  background:linear-gradient(127deg,transparent calc(38% + var(--mx,0) * 22%),rgba(255,120,170,.10) calc(44% + var(--mx,0) * 22%),rgba(255,230,140,.10) calc(48% + var(--mx,0) * 22%),
    rgba(120,240,200,.10) calc(52% + var(--mx,0) * 22%),rgba(130,160,255,.12) calc(56% + var(--mx,0) * 22%),transparent calc(62% + var(--mx,0) * 22%))}
.hl-frost{position:absolute;inset:0;clip-path:""" + OCT_CSS + r""";pointer-events:none;
  background:radial-gradient(70% 45% at 4% 2%,rgba(255,255,255,.16),transparent 60%)}
/* 실제 카드(지금 앱 현상 액자) — 판이 .hl-fr과 겹치게: 판 너비 = 호스트 높이 × .40, 판 가운데 = 위에서 47% */
.hl .lqst.hm6.cmpc.hl-ac{position:absolute;left:-43.75%;top:-30.8%;width:187.5%;height:171.9%;min-height:0;aspect-ratio:auto;margin:0;border-radius:0;
  background:transparent;overflow:visible;pointer-events:none;display:block}
.hl .lqst.hm6.cmpc.hl-ac canvas.cardcv{transition:opacity .22s}
.hl .lqst.hm6.cmpc.hl-ac.out canvas.cardcv{opacity:0}
.hl .lqst.hm6.cmpc.hl-ac .hmplus,.hl .lqst.hm6.cmpc.hl-ac .lqfb{display:none}
.hl-fr:has(.hl-ac.lqon:not(.out)) > :is(.hl-art,.hl-pl,.hl-film,.hl-frost){opacity:0}
.hl-fr > :is(.hl-pl,.hl-film,.hl-frost){transition:opacity .25s}

/* z4 숫자 테 알약 라벨 「7/57 ◆ 이름」 */
.hl-pill{display:inline-flex;align-items:center;gap:5px;height:19px;padding:0 8px 0 2px;border-radius:10px;max-width:calc(100% + 60px);white-space:nowrap;
  background:light-dark(rgba(255,255,255,.82),rgba(10,10,14,.62));box-shadow:inset 0 0 0 .6px light-dark(rgba(0,0,0,.18),color-mix(in srgb,var(--mt) 55%,transparent)),0 4px 10px -4px rgba(0,0,0,.6);
  font-size:10px;color:var(--ink);transition:opacity .35s}
.hl-pill .n{display:inline-flex;align-items:baseline;height:15px;padding:0 5px;border-radius:8px;font:400 10.5px/15px var(--fl);color:var(--ink2);
  box-shadow:inset 0 0 0 .8px light-dark(rgba(0,0,0,.35),color-mix(in srgb,var(--mt) 80%,transparent))}
.hl-pill .n b{font-weight:500;color:var(--ink);font-size:11.5px;margin-right:1px}
.hl-pill .t{font:500 10.5px/1 var(--fsr);overflow:hidden;text-overflow:ellipsis;max-width:120px}
.hl-pill.hl-ps{padding-right:3px;gap:0}.hl-pill.hl-ps .hl-dia{display:none}
.hl-dia{display:inline-block;flex:none;rotate:45deg;background:var(--mk);box-shadow:0 0 4px color-mix(in srgb,var(--mk) 60%,transparent)}
.hl-fav{display:inline-flex;margin-left:-1px}
.hl-cov.hl-short .hl-pill{scale:.9}
.hl-cont{display:inline-flex;align-items:center;gap:3px;margin-top:-2px;font-size:10px;color:var(--ink2);white-space:nowrap}
.hl-cont b{font-weight:500;color:var(--ac)}
.hl-cont .ic{order:9;color:var(--ink2)}

/* z5 조작 — 깨끗한 먹 */
.hl-top{position:absolute;left:0;right:0;top:24px;height:46px;display:flex;align-items:center;gap:2px;padding:0 6px;z-index:120;
  background:linear-gradient(light-dark(rgba(228,228,234,.9),rgba(4,4,5,.86)) 40%,transparent)}
.hl-top .t{flex:1;font:400 20px/1 var(--fd);letter-spacing:.02em;padding-left:2px}
.hl-top .ib{width:38px;height:38px;display:grid;place-items:center;border:0;background:none;color:var(--ink);padding:0;cursor:pointer}
.hl-tabs{position:absolute;left:16px;top:72px;display:flex;gap:18px;z-index:120}
.hl-tabs button{border:0;background:none;padding:4px 0 6px;font:500 12.5px/1 var(--fs);color:var(--ink2);cursor:pointer;display:flex;align-items:baseline;gap:5px}
.hl-tabs button[aria-selected=true]{color:var(--ink)}
.hl-tabs .c{font:400 12px/1 var(--fl);color:var(--mt)}
.hl-tabs .hl-tbar{position:absolute;left:0;bottom:0;height:1.5px;width:56px;background:var(--ink);transition:left .35s var(--e-std),width .35s var(--e-std)}
.hl-arc .hl-tabs .hl-tbar{left:74px;width:38px}
.hl .ph .hl-fab{right:16px;bottom:18px;z-index:120;box-shadow:0 10px 22px -10px rgba(0,0,0,.8),0 0 0 .5px rgba(255,255,255,.08);transition:scale .4s,opacity .4s}
.hl-hint{position:absolute;left:0;right:0;width:max-content;margin:0 auto;top:588px;z-index:60;font-size:9.5px;letter-spacing:.06em;color:var(--ink2);opacity:.75;transition:opacity .3s}
.hl-hint.lt{top:584px}

/* 고른 상태 ② — 고른 표지는 앞 가운데로(들림 e3), 나머지는 어둠 속으로 */
.hl-sel .hl-cov.on{--x:150 !important;--y:128 !important;--w:132 !important;--z:4.4 !important;z-index:110}
.hl-sel .hl-cov.on .hl-bob{filter:var(--hl-d3)}
.hl-sel .hl-cont{opacity:0}
.hl-cont{transition:opacity .3s}
.hl-sel .hl-cov:not(.on){filter:grayscale(.9);opacity:.3;transform:scale(.86) translateY(10px)}
.hl-sel .hl-cov:not(.on) .hl-pill{opacity:0}
.hl-sel .hl-sc,.hl-sel .hl-pool{opacity:.15}
.hl-sc,.hl-pool{transition:opacity .45s}
.hl-sel .hl-fab,.hl-sel .hl-hint{opacity:0;scale:.6;pointer-events:none}
.hl-sel .hl-det-w{opacity:.25}
.hl-det-w{transition:opacity .4s}
/* 진열 판 */
.hl-plate{position:absolute;left:12px;right:12px;bottom:14px;z-index:130;padding:14px 16px 14px;border-radius:4px;
  background:light-dark(rgba(255,255,255,.92),rgba(16,16,20,.9));box-shadow:0 -1px 0 color-mix(in srgb,var(--mk) 50%,transparent),0 18px 40px -12px rgba(0,0,0,.9),inset 0 0 0 .5px light-dark(rgba(0,0,0,.08),rgba(255,255,255,.06));
  opacity:0;transform:translateY(24px);pointer-events:none;transition:opacity .35s,transform .45s cubic-bezier(.2,.8,.2,1)}
.hl-sel .hl-plate{opacity:1;transform:none;pointer-events:auto;transition-delay:.18s}
.hl-plate .rl{position:absolute;left:0;right:0;top:-6px;display:flex;justify-content:center}
.hl-plate .rl::before,.hl-plate .rl::after{content:"";flex:1;height:1px;margin-top:5.5px;background:linear-gradient(90deg,transparent,color-mix(in srgb,var(--mk) 70%,transparent))}
.hl-plate .rl::after{background:linear-gradient(270deg,transparent,color-mix(in srgb,var(--mk) 70%,transparent))}
.hl-plate .nm{display:flex;align-items:center;gap:8px}
.hl-plate .tt{font:400 19px/1.2 var(--fd);letter-spacing:.01em}
.hl-plate .me{font-size:10.5px;color:var(--ink2);margin-top:3px}
.hl-plate .st{display:flex;align-items:center;gap:8px;margin-top:8px;font-size:10px;color:var(--mt)}
.hl-plate .st b{font:500 13px/1 var(--fl);color:var(--ink)}
.hl-plate .sep{width:3px;height:3px;rotate:45deg;background:var(--mt);opacity:.6}
.hl-plate .acts{display:flex;gap:8px;margin-top:12px}
.hl-plate .acts .hl-go{flex:1}
.hl-plate .acts .hl-ib{width:36px;padding:0}
.hl-plate .acts.b,.hl-plate.b .acts.a{display:none}
.hl-plate .hl-cb{display:none;padding:0 12px}.hl-plate.home .hl-cb{display:inline-flex}.hl-plate.b .acts.b{display:flex}
.hl-plate .hl-del{color:var(--cr);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--cr) 50%,transparent)}
.hl-close{position:absolute;right:8px;top:8px;width:28px;height:28px;border-radius:50%;border:0;background:none;color:var(--ink2);display:grid;place-items:center;cursor:pointer}

/* 보관 탭 ④ — 진행 중은 아래로 가라앉고, 보관 세 권이 흑백으로 떠오름 */
.hl-v:not(.hl-arc) .hl-cov[data-set=b]{opacity:0;transform:translateY(70px) scale(.9);pointer-events:none;filter:grayscale(1)}
.hl-v.hl-arc .hl-cov[data-set=a]{opacity:0;transform:translateY(90px) scale(.9);pointer-events:none;transition-delay:calc(var(--i) * 30ms)}
.hl-v.hl-arc .hl-cov[data-set=b]{opacity:.92;transform:none;pointer-events:auto;filter:grayscale(1);transition-delay:calc(.2s + var(--i) * 60ms)}
.hl-v.hl-arc.hl-sel .hl-cov[data-set=b]:not(.on){opacity:.3;filter:grayscale(1);transform:scale(.86) translateY(10px);transition-delay:0s}
.hl-v.hl-arc.hl-sel .hl-cov[data-set=b].on{filter:grayscale(.55);opacity:1;transition-delay:0s}
.hl-arc .hl-sc,.hl-arc .hl-pool,.hl-arc .hl-det-w{opacity:0}
.hl-arc .hl-fab,.hl-arc .hl-hint{opacity:0;scale:.6;pointer-events:none}
.hl-arcnote{position:absolute;left:0;right:0;width:max-content;margin:0 auto;top:478px;z-index:60;display:flex;align-items:center;gap:6px;font-size:10px;color:var(--ink2);
  opacity:0;transition:opacity .4s}
.hl-arc .hl-arcnote{opacity:1;transition-delay:.4s}
.hl-arc.hl-sel .hl-arcnote{opacity:0}
.hl-arc .cone:not(.hl-sc){opacity:.45;transition:opacity .5s}

/* 서재 패널 ⑤ — 왼쪽 경첩으로 노트를 펼치듯(S6) */
.hl-scrim{position:absolute;inset:0;z-index:200;background:rgba(0,0,0,.5);opacity:0;pointer-events:none;transition:opacity .45s}
.hl-pnsh{position:absolute;left:0;top:0;bottom:0;width:250px;z-index:201;pointer-events:none;opacity:0;transform-origin:0 50%;transform:scaleX(.2);
  background:linear-gradient(90deg,rgba(0,0,0,.55),transparent);transition:opacity .62s,transform .62s cubic-bezier(.2,.8,.2,1)}
.hl .ph .hl-pn{position:absolute;left:0;top:0;bottom:0;width:236px;z-index:202;transform-origin:0 50%;transform:perspective(900px) rotateY(-96deg);backface-visibility:hidden;
  transition:transform .62s cubic-bezier(.2,.8,.2,1),visibility 0s .62s,translate .5s cubic-bezier(.2,0,0,1);visibility:hidden;display:flex}
.hl-pnon .hl-scrim{opacity:1;pointer-events:auto}
.hl-pnon .hl-pnsh{opacity:1;transform:none}
.hl .ph.hl-pnon .hl-pn{transform:perspective(900px) rotateY(0);visibility:visible;transition:transform .62s cubic-bezier(.2,.8,.2,1),visibility 0s,translate .5s cubic-bezier(.2,0,0,1)}
.hl .ph.live .hl-pn{translate:0 0}
.hl-pn .spine{width:11px;flex:none;background:linear-gradient(90deg,#0d1226,#1c2546 60%,#0f1530);position:relative;
  box-shadow:inset -1px 0 0 color-mix(in srgb,var(--mk) 55%,transparent)}
.hl-pn .spine::after{content:"";position:absolute;top:30px;bottom:30px;left:5px;border-left:1px dashed color-mix(in srgb,var(--mk) 55%,transparent)}
.hl-pn .pg{flex:1;position:relative;overflow:hidden;padding:40px 14px 16px 16px;display:flex;flex-direction:column;color:var(--ppi);
  background-color:var(--pp);background-image:linear-gradient(90deg,rgba(0,0,0,.22),transparent 14px),repeating-linear-gradient(transparent 0 25px,light-dark(rgba(40,50,90,.07),rgba(30,40,80,.12)) 25px 26px),var(--fiber,none);
  box-shadow:18px 0 40px -14px rgba(0,0,0,.8)}
.hl-pn .pg::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(0,0,0,.65),rgba(0,0,0,.2));opacity:1;transition:opacity .62s}
.hl-pnon .hl-pn .pg::after{opacity:0}
.hl-pn .hd{display:flex;align-items:baseline;gap:8px}
.hl-pn .hd .lat{font:italic 400 21px/1 var(--fl);letter-spacing:.02em}
.hl-pn .hd .sub{font-size:9.5px;letter-spacing:.1em;color:color-mix(in srgb,var(--ppi) 55%,transparent)}
.hl-pn .rule2{height:4px;margin:10px 0 14px;border-top:1px solid color-mix(in srgb,var(--mk) 80%,#000);border-bottom:.5px solid color-mix(in srgb,var(--mk) 70%,#000)}
.hl-pn .rows{display:flex;flex-direction:column;gap:2px;position:relative;z-index:2}
.hl-pn .hd,.hl-pn .rule2,.hl-pn .nv.ft,.hl-pn .tally{position:relative;z-index:2}
.hl-pn .nv{display:flex;align-items:center;gap:11px;height:50px;font-size:13px;position:relative}
.hl-pn .nv .l small{display:block;font-size:9.5px;font-weight:400;color:color-mix(in srgb,var(--ppi) 55%,transparent);margin-top:1px}
.hl-pn .nv .c{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ppi) 30%,transparent)}
.hl-pn .nv .l{flex:1}
.hl-pn .nv .n{font:400 13px/1 var(--fl);color:color-mix(in srgb,var(--ppi) 60%,transparent)}
.hl-pn .nv.on{font-weight:600}
.hl-pn .nv.on .c{background:var(--ppi);color:var(--pp);box-shadow:0 0 0 2px var(--pp),0 0 0 2.8px var(--mk)}
.hl-pn .nv.on .hl-dia{position:absolute;left:-12px}
.hl-pn .nv.ft{border-top:1px solid color-mix(in srgb,var(--ppi) 15%,transparent);padding-top:6px;height:50px}
.hl-pnastro{position:absolute;right:-70px;bottom:84px;width:200px;height:200px;color:color-mix(in srgb,var(--mk) 75%,var(--ppi));opacity:.3;pointer-events:none}
.hl-pnastro .slow{display:block;width:200px;height:200px}
.hl-pn .pg{box-shadow:18px 0 40px -14px rgba(0,0,0,.8),1px 0 0 light-dark(#cfd1d8,#9ea1ab),2px 0 0 light-dark(#e8e9ee,#c3c5cd),3px 0 0 light-dark(#c6c8cf,#8f929c),4px 0 0 light-dark(#e2e3e8,#b9bbc4),5px 0 0 light-dark(#bdbfc7,#80838d)}
.hl-pn .rib{position:absolute;right:30px;top:-2px;width:10px;height:62%;z-index:1;pointer-events:none;
  background:linear-gradient(90deg,#141b36,#243063 45%,#18204a);clip-path:polygon(0 0,100% 0,100% 100%,50% calc(100% - 7px),0 100%);
  box-shadow:inset 1px 0 0 rgba(255,255,255,.12);filter:drop-shadow(2px 3px 2px rgba(0,0,0,.35))}
.hl-pn .rib::after{content:"";position:absolute;left:4.5px;top:0;bottom:8px;border-left:.5px dashed color-mix(in srgb,var(--mk) 60%,transparent)}
.hl-pn .hd .medal{align-self:center;margin-right:-2px}
.hl-pn .tally{display:flex;align-items:center;gap:10px;margin:auto 0 8px;font-size:10px;color:color-mix(in srgb,var(--ppi) 60%,transparent)}
.hl-pn .tally b{font:500 14px/1 var(--fl);color:var(--ppi);margin-right:2px}
.hl-pn .tally i{width:4px;height:4px;rotate:45deg;background:var(--mk)}

/* ③ 흰 진열실 */
.hl-mu .hl-top{background:linear-gradient(light-dark(rgba(248,248,250,.94),rgba(14,14,18,.9)) 40%,transparent)}
.hl-wall.rel{background:none!important}
.hl-wall{position:absolute;inset:0;background:linear-gradient(light-dark(#FBFBFC,#15151a) 0%,light-dark(#F2F2F5,#1b1b21) 52%,light-dark(#E3E3E8,#0c0c10) 53.2%,light-dark(#EDEDF1,#16161b) 100%)}
.hl-wall .track{position:absolute;left:18px;right:18px;top:116px;height:2px;background:#2b2b31;border-radius:1px;box-shadow:0 1px 0 #fff}
.hl-wall .hd{position:absolute;top:112px;width:10px;height:13px;margin-left:-5px;border-radius:2px 2px 5px 5px;background:linear-gradient(90deg,#3a3a42,#16161a);box-shadow:0 2px 3px rgba(0,0,0,.3)}
.hl-wall .wain{position:absolute;left:0;right:0;top:52%;height:7px;border-top:1px solid rgba(0,0,0,.09);border-bottom:1px solid rgba(255,255,255,.9)}
.hl-wall .rose{position:absolute;left:50%;top:36%;width:360px;height:360px;margin:-180px 0 0 -180px;color:light-dark(#8a8270,#c8c0ac);opacity:.09}
.hl-wall .arches{position:absolute;left:0;top:118px;width:100%;height:210px;color:light-dark(rgba(60,60,80,.16),rgba(220,220,240,.12))}
.hl-wall .floor{position:absolute;left:0;top:53.2%;width:100%;height:46.8%;color:light-dark(rgba(60,60,90,.10),rgba(220,220,255,.06))}
.hl-mu .cone{mix-blend-mode:soft-light;filter:blur(5px);top:calc(116px - 0%)}
.hl-vit{position:absolute;display:flex;flex-direction:column;align-items:center;cursor:pointer;-webkit-box-reflect:below 1px linear-gradient(transparent 70%,rgba(255,255,255,.22))}
.hl-vit .lamp{position:absolute;top:-2px;left:22%;right:22%;height:3px;border-radius:2px;background:#fff;box-shadow:0 0 10px 3px rgba(255,255,255,.95),0 6px 16px rgba(255,250,235,.9);z-index:3}
.hl-vit .case{position:relative;width:100%;height:var(--ch);display:flex;align-items:center;justify-content:center;
  background:linear-gradient(rgba(255,255,255,.55),rgba(255,255,255,.12) 30%,rgba(230,232,240,.2));
  box-shadow:inset 0 0 0 1px rgba(255,255,255,.95),inset 0 0 0 1.6px rgba(40,44,60,.18),inset 0 14px 18px -12px rgba(255,255,255,.9),0 0 0 .5px rgba(0,0,0,.12)}
.hl-vit .case::before{content:"";position:absolute;left:0;right:0;top:0;height:7px;background:linear-gradient(light-dark(#f9f9fb,#3a3a44),light-dark(#e3e3ea,#24242b));box-shadow:0 1px 0 rgba(0,0,0,.12)}
.hl-vit .glare{position:absolute;inset:0;background:linear-gradient(118deg,transparent 30%,rgba(255,255,255,.65) 36%,transparent 41%,transparent 66%,rgba(255,255,255,.35) 69%,transparent 72%);pointer-events:none;z-index:2}
.hl-vit .hl-bob{position:relative;z-index:1;filter:drop-shadow(0 1px 0 rgba(0,0,0,.25)) drop-shadow(0 12px 9px rgba(40,40,60,.28));transition:translate .4s cubic-bezier(.2,.8,.2,1),scale .4s cubic-bezier(.2,.8,.2,1),filter .4s}
.hl-vit .hl-vsh{position:absolute;bottom:6px;left:24%;right:24%;height:6px;border-radius:50%;background:radial-gradient(closest-side,rgba(30,30,50,.35),transparent)}
.hl-vit .plinth{position:relative;width:112%;height:30px;display:flex;align-items:center;justify-content:center;
  background:linear-gradient(light-dark(#ffffff,#34343c),light-dark(#ededf1,#26262d) 30%,light-dark(#dcdce3,#1c1c22));box-shadow:inset 0 1px 0 light-dark(#fff,rgba(255,255,255,.12)),0 0 0 .5px rgba(0,0,0,.14),0 14px 18px -10px rgba(40,40,60,.35)}
.hl-vit .plinth::before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:light-dark(#f4f4f7,#3a3a43);box-shadow:0 1px 0 rgba(0,0,0,.08)}
.hl-vit .pl{position:relative;top:2px}
.hl-vit .hl-pill{height:17px;box-shadow:inset 0 0 0 .6px rgba(0,0,0,.2)}
.hl-vit .hl-pill .t{font-size:10px;max-width:84px}
.hl-vit:active .hl-bob{translate:0 -9px;scale:1.06;filter:drop-shadow(0 1px 0 rgba(0,0,0,.25)) drop-shadow(0 24px 16px rgba(40,40,60,.32))}
.hl-mu .hl-fr .hl-pl.bk{opacity:.9}
.hl-mu .hl-pl polygon:first-child{stroke:rgba(255,255,255,.98)}

/* ④-2 빈 서재 */
.hl-emp{cursor:pointer}
.hl-fr.e .hl-plus{position:absolute;inset:0;display:grid;place-items:center;color:#E6E8F0;opacity:.9}
.hl-fr.e .hl-plus .ic{width:30px;height:30px;padding:6px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(230,232,240,.45);box-sizing:content-box}
.hl-empt{position:absolute;left:0;right:0;top:418px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:5px;z-index:80}
.hl-empt b{font:400 19px/1.2 var(--fd)}
.hl-empt>span{font-size:11px;color:var(--ink2)}
.hl-empt .row{display:flex;gap:8px;margin-top:12px}

/* ⑥ 펼친 화면 */
.hl-wl{position:absolute;left:0;top:0;bottom:0;width:400px;overflow:hidden}
.hl-wl .hl-tabs{top:48px}
.hl-w .hl-cov.wd.on .hl-bob{filter:var(--hl-d3)}
.hl-w .hl-cov.wd.on::before{content:"";position:absolute;left:-7px;right:-7px;top:-7px;aspect-ratio:66/96;width:calc(100% + 14px);pointer-events:none;
  background:linear-gradient(var(--mk),var(--mk)) 0 0/9px 1.5px,linear-gradient(var(--mk),var(--mk)) 0 0/1.5px 9px,linear-gradient(var(--mk),var(--mk)) 100% 0/9px 1.5px,linear-gradient(var(--mk),var(--mk)) 100% 0/1.5px 9px,
   linear-gradient(var(--mk),var(--mk)) 0 100%/9px 1.5px,linear-gradient(var(--mk),var(--mk)) 0 100%/1.5px 9px,linear-gradient(var(--mk),var(--mk)) 100% 100%/9px 1.5px,linear-gradient(var(--mk),var(--mk)) 100% 100%/1.5px 9px;background-repeat:no-repeat}
.hl-wr{position:absolute;right:0;top:0;bottom:0;width:240px;z-index:150;padding:18px 18px 16px;display:flex;flex-direction:column;
  background:light-dark(rgba(250,250,252,.96),rgba(14,14,18,.94));box-shadow:-1px 0 0 color-mix(in srgb,var(--mk) 45%,transparent),-18px 0 34px -18px rgba(0,0,0,.9)}
.hl-wr .stage{position:relative;height:214px;display:flex;justify-content:center;align-items:flex-start;padding-top:20px;
  background:radial-gradient(60% 70% at 50% 0%,light-dark(rgba(0,0,0,.04),rgba(214,222,255,.10)),transparent 70%)}
.hl-wr .hl-fr.w{width:118px}
.hl-wr .rl{display:flex;justify-content:center;margin:4px 0 6px}
.hl-wr .rl::before,.hl-wr .rl::after{content:"";flex:1;height:1px;margin-top:5.5px;background:linear-gradient(90deg,transparent,color-mix(in srgb,var(--mk) 70%,transparent))}
.hl-wr .rl::after{background:linear-gradient(270deg,transparent,color-mix(in srgb,var(--mk) 70%,transparent))}
.hl-wr .nm{display:flex;align-items:center;gap:8px}
.hl-wr .tt{font:400 19px/1.2 var(--fd)}
.hl-wr .me{font-size:10.5px;color:var(--ink2);margin-top:3px}
.hl-wr .st{display:flex;align-items:center;gap:8px;margin-top:7px;font-size:10px;color:var(--mt)}
.hl-wr .st b{font:500 13px/1 var(--fl);color:var(--ink)}
.hl-wr .sep{width:3px;height:3px;rotate:45deg;background:var(--mt);opacity:.6}
.hl-wr .acts{display:flex;gap:6px;margin-top:auto}
.hl-wr .acts .hl-go{flex:1}
.hl-wr .acts .btn{padding:0 10px}
.hl-wr .acts .hl-ib{width:34px;padding:0}

.hl-reset{font-size:11px;margin-top:6px;padding:2px 10px;border-radius:10px;border:1px solid var(--line,#ccc);background:none;cursor:pointer;color:inherit}
.hl .ph.xp .hl-cov{transform-style:preserve-3d}
@media (prefers-reduced-motion:reduce){.hl-cl,.hl-bob,.hl-mist i{animation:none}}
body.rm .hl-cl,body.rm .hl-bob,body.rm .hl-mist i{animation:none}
"""

# ───────── JS (모듈 안 인라인 — 효과 묶음(dm)이 다 불린 뒤 DOMContentLoaded에서) ─────────
JS = r"""
<script>
(() => {
  const TEX = __TEX__;
  const ready = () => {
    // 1) 실제 카드에 올릴 표지 그림 — 같은 SVG를 360×540 캔버스에(판 그림 창 2:3)
    const CV = {}, hasGL = () => typeof GLX !== 'undefined' && GLX && !GLX.lost;
    const up = (k) => { if (CV[k] && hasGL()) GLX.tex(k, CV[k]); };
    Object.entries(TEX).forEach(([k, svg]) => { const im = new Image(); im.onload = () => {
      const c = document.createElement('canvas'); c.width = 360; c.height = 540; const g = c.getContext('2d');
      const s = Math.max(360 / 60, 540 / 80); g.drawImage(im, (360 - 60 * s) / 2, (540 - 80 * s) / 2, 60 * s, 80 * s); CV[k] = c; up(k); };
      im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); });
    // 판을 바꾸기 직전에 그 그림을 한 번 더 올림(먼저 올린 것이 문맥 준비 전이었어도 맞게)
    const useTex = (h, k, ka) => { up(k); h.dataset.ta = h.dataset.tb = k; h.dataset.ka = h.dataset.kb = ka || 0; };
    window.addEventListener('load', () => Object.keys(CV).forEach(up));
    const nudge = (h) => { if (h) h.dataset.nudge = performance.now(); };
    // 2) 실제 카드를 고른 표지로 옮김 — 잠깐 사라졌다(0.16초) 새 판 안에서 다시 굳음 + 눌림 반응
    const moveLive = (ph, cov) => {
      const h = ph.querySelector('.hl-ac'), fr = cov && cov.querySelector('.hl-fr'); if (!h || !fr) return;
      if (h.parentElement === fr) { nudge(h); return; }
      h.classList.add('out');
      setTimeout(() => { fr.appendChild(h); useTex(h, cov.dataset.tex, cov.dataset.ka);
        setTimeout(() => { if (!ph.classList.contains('hl-arc') || cov.dataset.set === 'b') h.classList.remove('out'); nudge(h); }, 90); }, 170);
    };
    const fill = (ph, cov) => { const p = ph.querySelector('.hl-plate'); if (!p) return; const d = cov.dataset;
      p.querySelector('.tt').textContent = d.name; p.querySelector('.me').textContent = d.meta; p.querySelector('.dc').textContent = d.docs;
      const no = p.querySelector('.no'); no.innerHTML = cov.querySelector('.hl-pill .n').outerHTML.replace('class="n"', 'class="hl-pill hl-ps"><span class="n"') + '</span>';
      p.querySelector('.mt').textContent = d.set === 'b' ? '보관함' : (cov.querySelector('.hl-fav') ? '즐겨찾기' : '진행 중');
      p.classList.toggle('b', d.set === 'b'); p.classList.toggle('home', !!d.home); };
    const select = (ph, cov) => { ph.querySelectorAll('.hl-cov.on').forEach((c) => c.classList.remove('on')); cov.classList.add('on'); ph.classList.add('hl-sel'); fill(ph, cov); moveLive(ph, cov); };
    const deselect = (ph) => { ph.classList.remove('hl-sel'); ph.querySelectorAll('.hl-cov.on').forEach((c) => c.classList.remove('on'));
      const home = ph.querySelector('.hl-cov[data-home]'); if (home && !ph.classList.contains('hl-arc')) moveLive(ph, home); };
    const setTab = (ph, t) => { if (t === 'a') ph.classList.remove('hl-arc'); deselect(ph); ph.classList.toggle('hl-arc', t === 'b');
      ph.querySelectorAll('[data-hl-tab]').forEach((b) => b.setAttribute('aria-selected', b.dataset.hlTab === t));
      const h = ph.querySelector('.hl-ac'), home = ph.querySelector('.hl-cov[data-home] .hl-fr'); if (!h) return;
      if (t === 'b') h.classList.add('out'); else if (h.parentElement === home) h.classList.remove('out'); };
    // 처음 상태가 「고른」인 휴대폰은 판 글자를 채움
    document.querySelectorAll('.hl-v.hl-sel .hl-cov.on').forEach((c) => fill(c.closest('.hl-v'), c));
    document.querySelectorAll('.hl-v.hl-arc .hl-ac').forEach((h) => h.classList.add('out'));
    document.addEventListener('click', (e) => {
      const rp = e.target.closest('[data-hlpn]'); if (rp) { const ph = rp.closest('.pf').querySelector('.ph'); ph.classList.remove('hl-pnon'); setTimeout(() => ph.classList.add('hl-pnon'), 750); return; }
      const ph = e.target.closest('.hl-v'); if (!ph || ph.classList.contains('xp')) return;
      if (e.target.closest('[data-hl=menu]')) { ph.classList.add('hl-pnon'); return; }
      if (e.target.closest('[data-hl=scrim]')) { ph.classList.remove('hl-pnon'); return; }
      if (e.target.closest('.hl-pn') || ph.classList.contains('hl-mu') || ph.classList.contains('hl-pnonly')) return;
      const tab = e.target.closest('[data-hl-tab]'); if (tab) { if (!ph.classList.contains('hl-empty')) setTab(ph, tab.dataset.hlTab); return; }
      if (e.target.closest('[data-hl=close]')) { deselect(ph); return; }
      if (ph.classList.contains('hl-empty')) { const c = e.target.closest('.hl-emp'); if (c) nudge(ph.querySelector('.hl-ac')); return; }
      const cov = e.target.closest('.hl-cov');
      if (ph.classList.contains('hl-w')) { if (!cov) return; ph.querySelectorAll('.hl-cov.on').forEach((c) => c.classList.remove('on')); cov.classList.add('on');
        const h = ph.querySelector('.hl-ac'); h.classList.add('out'); const r = ph.querySelector('.hl-wr'), d = cov.dataset;
        setTimeout(() => { useTex(h, d.tex, d.ka); r.querySelector('.tt').textContent = d.name; r.querySelector('.me').textContent = d.meta;
          r.querySelector('.dc').textContent = d.docs; r.querySelector('.chs').textContent = d.ch; const fv = cov.querySelector('.hl-fav');
          r.querySelector('.no').innerHTML = `<span class="hl-pill hl-ps">${cov.querySelector('.hl-pill .n').outerHTML}${fv ? fv.outerHTML : ''}</span>`; setTimeout(() => { h.classList.remove('out'); nudge(h); }, 90); }, 170); return; }
      if (cov) { if (cov.classList.contains('on')) nudge(ph.querySelector('.hl-ac')); else select(ph, cov); return; }
      if (ph.classList.contains('hl-sel') && !e.target.closest('.hl-plate,.hl-top,.hl-tabs,.fab')) deselect(ph);
    });
    // 3) 포인터 시차 → 실제 아크릴 판도 같은 만큼 기욺(앱: 기기 기울기)
    document.querySelectorAll('.hl-v').forEach((ph) => {
      ph.addEventListener('pointermove', (e) => { if (ph.classList.contains('xp') || document.body.classList.contains('rm')) return; const r = ph.getBoundingClientRect();
        const mx = ((e.clientX - r.left) / r.width) * 2 - 1, my = ((e.clientY - r.top) / r.height) * 2 - 1;
        ph.querySelectorAll('.hl-ac').forEach((h) => { h.dataset.tx = (mx * .34).toFixed(3); h.dataset.ty = (my * .16).toFixed(3); }); });
      ph.addEventListener('pointerleave', () => ph.querySelectorAll('.hl-ac').forEach((h) => { h.dataset.tx = 0; h.dataset.ty = 0; }));
    });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
})();
</script>
"""


LAYERS = [
    ("z0 허공", "먹 #040405 → 바닥 #0D0E13, 수평선 63% · 검은 거울 바닥(세로 결 38px · 위 빛 번짐)", "빛 하나 — 위 가운데 원뿔(키 라이트), 비네팅 70px", "없음",
     "<code>Brush.verticalGradient</code> + 바닥 <code>drawRect</code> 마스크"),
    ("z1 먼 조각", "종이 · 은(솔결 그라디언트) · 남색 조각 덩어리 다섯, 먼 것은 흐림 0.6–1.1px", "윗변만 흰 선(빛 쪽), 아래로 그림자", "13–21초 왕복 떠다님 · ±3–8° · 거꾸로 시차(−1.6)",
     "<code>Canvas</code> 다각형 + <code>graphicsLayer { translationY; rotationZ }</code> — 비용 A"),
    ("바닥 고리", "천문 고리 190px를 76° 눕힘(은 · 남보라 번짐)", "스크린 · 번짐 3px", "180초에 한 바퀴", "<code>graphicsLayer { rotationX = 76f; rotationZ }</code>"),
    ("z2 빛", "위 원뿔 7(주 15% · 자리 7.5%) · 바닥 빛 웅덩이 7 · 먼지 34", "스크린 섞기 · 흐림 6px", "먼지 위로 6–18px/초(원뿔 안에서만)", "<code>Brush.sweepGradient</code> 원뿔 + 먼지 <code>Canvas</code>(비용 A–B)"),
    ("z3 표지", "현상 액자: 맑은 아크릴 두 장(앞판 그림 · 뒤판 4% 어긋남 · 2.6° 돎) · 45° 꼭지점 · 무지개 박막 · 서리 반사. 맨 앞 한 권은 실시간 셰이더", "아래로 지는 그림자(빛이 위) d1 → 고르면 d3 두 겹", "7–11초 위아래 7px · ±0.6° 떠 있음, 고르면 0.62초 스프링으로 앞으로",
     "앞 한 권 = 지금 앱 <code>core/effects</code> 카드 AGSL 그대로, 나머지는 정지 비트맵 + 같은 판 모양(<code>GenericShape</code>)"),
    ("z4 라벨", "숫자 테 알약 「n/9」(EB Garamond) + 금 마름모 + 명조 이름, 먼 것은 숫자만", "판 그림자 0 4px 10px", "고르면 다른 알약은 사라짐", "<code>Row</code> + <code>border(0.6.dp)</code>"),
    ("z5 조작", "위 막대 · 탭 · + · 진열 판(먹)", "판 위 금 머리카락 선 + 메달 하나", "판은 0.18초 늦게 올라옴", "그대로(장식 0)"),
    ("패널", "남색 가죽 등 11px(금 바늘땀) + 종이 쪽(줄 26px · 섬유 결)", "열리는 동안 면 그늘 65% → 0, 금고 쪽 그림자 자람", "왼쪽 경첩 −96° → 0°, 0.62초", "<code>graphicsLayer { rotationY; transformOrigin = TransformOrigin(0f, .5f); cameraDistance }</code>"),
]


def _notes():
    return ('<div style="margin-top:18px">' + wide_vault() + "</div>"
            + '<h3 style="margin-top:22px">층 명세</h3>' + lay_table(LAYERS)
            + '<p class="note">빛은 위 가운데 하나(금고의 스포트라이트)라 그림자는 모두 <b>아래로</b> 곧게 진다 — 왼쪽 위 30° 규칙의 예외는 이 화면뿐. 늘 움직이는 것은 표지 떠 있음 · 먼 조각 떠다님 · 바닥 고리 회전 · 먼지 넷이고 밝기는 바뀌지 않는다. 동작 줄이기면 모두 멈추고, 고르기 · 탭 전환은 바로 바뀜. '
              '실시간 3D 카드는 이 절에 네 개(① 앞 한 권 · ② 고른 한 권 · ④-2 빈 판 · ⑥ 진열 판) — 지금 앱 홈 「현상 액자」 셰이더 그대로, 공용 WebGL 문맥 하나를 나눠 쓰고 보이는 것만 그림.</p>'
            + '<p class="note"><b>참고안</b>: 실버 팰리스 기억 금고(게임 화면 V2 — 검은 허공 · 떠 있는 깨진 조각 · 스포트라이트 · 「7/57 ◆ 이름」 알약 · 바닥의 빛나는 원 · 작게 선 탐정), '
              '수사 노트를 펼치듯 열리는 패널(17173 평 S6 → <code>research/sp-motion-vfx.md</code> 4절), 리버스:1999 서재 「레코드 재킷 · 앞→뒤 단계」(<code>research/reverse1999-ui.md</code>), '
              '박물관 진열장(<code>research/victorian-nouveau-steampunk-ornament.md</code> · 바이오쇼크 진열 이름판), 지금 앱 홈 현상 액자(<code>research/home-glass-card.md</code>).</p>'
            + JS.replace("__TEX__", json.dumps(tex_map(), ensure_ascii=False)))


SECTIONS = [
    {"id": "hl", "title": "서재 — 기억 금고, 정밀 시안",
     "lede": "1판의 「조명 아래 한 권」을 금고 전체로 넓혔다. 아홉 권이 저마다 다른 깊이에 떠 있고, 맨 앞 한 권은 지금 앱의 현상 액자(맑은 아크릴 두 장)가 실시간으로 돈다. "
             "표지를 누르면 앞으로 날아와 스포트라이트를 받고, 실제 카드가 그 표지로 바뀐다. 「층 펼쳐 보기」로 여섯 층을 벌려 볼 수 있다.",
     "items": [vault("default"), vault("sel", sel=1), museum(), vault("arc", tab="b"), empty_phone(), panel_phone()],
     "notes": _notes()},
]
