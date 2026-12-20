"""홈(앱 첫 화면, 탐정 용어 = 「사무소」) — 은빛 궁전 무대 변형.

범위 근거: docs/00-scope.md 1절 「홈」 · 「모래시계 색」, design/detective-motion/README.md 5-6 · 5-7.
정해진 것(바꾸지 않음): 화면 끝까지 먹 무대(라이트 테마에서도 먹 — 정해진 규칙 예외), 가운데 떠 있는 모래시계
(또는 보기 옵션 「현상 액자」), 좌우로 넘겨 즐겨찾기 프로젝트를 바꿈, 이름 · 소개, 주 단추 「열기」(→ 개요),
끝 칸 = 빛 꺼진 회색 + 「+」 새 프로젝트, 길게 눌러 정리 모드, 펼친 화면 = 패널 + 무대 + 옆 요약 판.

구현 약속
- 무대는 늘 먹: .hm-st 에 color-scheme:dark 를 걸어 무대 안 변수만 다크 값으로 푼다(「모두 밝게」에서도 먹).
  상태 막대도 무대 안에 직접 둔다(phone(status=False)). 시트 · 패널처럼 테마를 따르는 것은 무대 밖에 둔다.
- 프로젝트 빛 색 = --hp (모래 · 번짐에만). 유리 · 틀은 먹 선.
- 장식은 모두 절대 위치(o2 · o3가 빠져도 자리가 바뀌지 않게).
"""
from base import phone, wide, ic, star4, rule, medal, astrolabe, vine, use, _f

PREFIX = "hm-"

# 예시 프로젝트(즐겨찾기 일곱) — 이름 · 소개 · 메타 · 빛 색
PROJ = [
    ("왕립 감찰원 기록", "감찰원 서고에 남은 미결 사건 파일", "위키 41 · 사건 12 · 12월 16일", "var(--mk)"),
    ("세인트 클레어 거리", "안개 낀 거리에서 사라진 편지들", "3장 · 우체국 · 12월 18일", "var(--lk)"),
    ("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기가 사라졌다", "2장 · 연회 다음 날 · 어제", "var(--sb)"),
    ("실버리움 연구 노트", "액체 상태 은을 다루는 법에 대한 기록", "위키 9 · 12월 2일", "var(--ac)"),
    ("동쪽 회랑의 편지", "마거릿이 남긴 편지 일곱 통", "1장 · 회랑 · 11월 30일", "var(--lk)"),
    ("에드먼드의 일기", "집사의 하루, 그 바깥에서 본 궁전", "4장 · 지하 식기실 · 11월 21일", "var(--mk)"),
    ("리안의 첫 사건", "감찰원에 들어온 첫 의뢰", "단서 7 · 11월 14일", "var(--sb)"),
]
CUR = 2  # 「은빛 궁전의 밤」 = 3 / 7


# ───────── 모래시계 ─────────
def _bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3*a + 3*u*u*t*b + 3*u*t*t*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3))


def _side(y0, y1, upper=True, n=14):
    """유리 왼쪽 윤곽(위 또는 아래 구), y0→y1 구간의 점들."""
    seg = ((18, 10), (18, 38), (37, 50), (38.4, 64)) if upper else ((38.4, 64), (37, 78), (18, 90), (18, 118))
    pts = [_bez(*seg, i/200) for i in range(201)]
    out = []
    for k in range(n + 1):
        y = y0 + (y1 - y0)*k/n
        x = min(pts, key=lambda p: abs(p[1] - y))[0]
        out.append((x + 1.6, y))  # 유리 두께만큼 안쪽
    return out


_TOP_L = _side(36, 63)
_BOT_L = _side(104, 116.5, upper=False, n=8)


def _sand_top():
    left = _TOP_L
    right = [(80 - x, y) for x, y in reversed(left)]
    d = "M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in left + right)
    # 윗면은 가운데가 살짝 꺼짐
    d += f"Q40 41 {_f(left[0][0])} {_f(left[0][1])}Z"
    return d


def _sand_bot():
    left = list(reversed(_BOT_L))  # 아래(116.5) → 위(104)
    lx, ly = left[-1]
    d = "M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in left)
    d += f"C{_f(lx+6)} {_f(ly-3)} 36 97 40 96.5C44 97 {_f(80-lx-6)} {_f(ly-3)} {_f(80-lx)} {_f(ly)}"
    d += "L" + "L".join(f"{_f(80-x)} {_f(y)}" for x, y in reversed(left)) + "Z"
    return d


SAND_T = _sand_top()
SAND_B = _sand_bot()
GLASS = "M18 10C18 38 37 50 38.4 64C37 78 18 90 18 118H62C62 90 43 78 41.6 64C43 50 62 38 62 10Z"


def hg(w=96, lit=True, cls=""):
    """홈 모래시계(선화). 틀 = 먹 선, 유리 = 먹 가는 선 + 빛 색 아주 옅게, 모래 = 프로젝트 빛 색(--hp).
    lit=False → 끝 칸: 모래 없이 회색 유리만(빛 꺼짐)."""
    h = w*128/80
    sand = (f'<path d="{SAND_T}" fill="var(--hp)" opacity=".62"/>'
            f'<path d="M40 64.5V97" stroke="var(--hp)" stroke-width=".7" stroke-dasharray="1.2 2.2" opacity=".9"/>'
            f'<path d="{SAND_B}" fill="var(--hp)" opacity=".85"/>') if lit else ""
    gl_fill = "color-mix(in srgb,var(--hp) 7%,transparent)" if lit else "none"
    edge = ('<path class="o2" d="M21.5 14C21.5 34 33 46 36 58" stroke="var(--ink)" stroke-width=".5" opacity=".35"/>') if lit else ""
    col = "var(--ink)" if lit else "var(--mt)"
    return (f'<svg class="hm-hgsvg {cls}" width="{_f(w)}" height="{_f(h)}" viewBox="0 0 80 128" aria-hidden="true" fill="none" '
            f'stroke="{col}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{GLASS}" fill="{gl_fill}" stroke-width=".9" opacity="{1 if lit else .7}"/>{sand}{edge}'
            '<rect x="6" y="4.5" width="68" height="5" rx="1" stroke-width="1"/><rect x="6" y="118.5" width="68" height="5" rx="1" stroke-width="1"/>'
            '<path d="M11 9.5V118.5M69 9.5V118.5" stroke-width="1.1"/>'
            '<path class="o2" d="M8.5 2.5h63M8.5 125.5h63" stroke-width=".5" opacity=".55"/></svg>')


def hourglass_block(w=96, lit=True, glow=True, shadow=True, extra=""):
    """모래시계 + 번짐(o3) + 바닥 그림자(o2). 자리는 부모가 정함."""
    g = '<i class="hm-glow o3"></i>' if (glow and lit) else ""
    s = '<i class="hm-shd o2"></i>' if shadow else ""
    return f'<div class="hm-hg" style="--hw:{w}px">{g}{s}{extra}{hg(w, lit)}</div>'


# ───────── 공용 조각 ─────────
SBAR = '<div class="sbar"><span>9:41</span><span class="sbi"><i></i><i></i><i></i></span></div>'


def stage(inner, cls="", hp=PROJ[CUR][3], style=""):
    return f'<div class="hm-st {cls}" style="--hp:{hp};{style}">{SBAR}{inner}</div>'


def topbar(title="사무소", fd=False, left=True, right=True):
    l = f'<span class="ib">{ic("menu")}</span>' if left else '<span class="ib" style="visibility:hidden"></span>'
    r = f'<span class="ib">{ic("book")}</span>' if right else '<span class="ib" style="visibility:hidden"></span>'
    t = f'<span class="t{" fd" if fd else ""}">{title}</span>'
    c = " hm-ctr" if not (left or right) else ""
    return f'<div class="top{c}">{l}{t}{r}</div>'


def dots(k=CUR, n=len(PROJ)):
    """자리 점 — 즐겨찾기 n + 끝 칸(+). 지금 칸은 가로로 길게."""
    out = "".join(f'<i class="{"on" if i == k else ""}"></i>' for i in range(n))
    out += f'<i class="pl{" on" if k == n else ""}">{ic("plus", 8, 2.6)}</i>'
    return f'<div class="hm-dots" aria-hidden="true">{out}</div>'


def diadots(k=CUR, n=len(PROJ)):
    """마름모 자리 줄 — 동화책 · 황동용. 지금 칸만 금으로 채움."""
    out = []
    for i in range(n):
        f = "var(--mk)" if i == k else "none"
        c = "var(--mk)" if i == k else "var(--ln)"
        out.append(f'<svg width="9" height="11" viewBox="0 0 9 11"><path d="M4.5 .6L8.4 5.5 4.5 10.4 .6 5.5Z" fill="{f}" stroke="{c}" stroke-width=".9"/></svg>')
    out.append(f'<span class="pl">{ic("plus", 9, 2.4)}</span>')
    return f'<span class="hm-dd" aria-hidden="true">{"".join(out)}</span>'


def open_btn(label="열기", icon="book", cls=""):
    return f'<span class="btn hm-open {cls}">{ic(icon, 15)}{label}</span>'


# ───────── CSS ─────────
CSS = """
/* 무대 — 늘 먹(라이트 테마에서도). 변수는 이 안에서만 다크 값으로 풀림 */
.hm-st{position:absolute;inset:0;color-scheme:dark;background:var(--bg);color:var(--ink);display:flex;flex-direction:column;overflow:hidden;z-index:0}
.hm-st>.top,.hm-st>.sbar{position:relative;z-index:4}
.hm-area{flex:1;position:relative;min-height:0}
.hm-hg{position:absolute;left:50%;top:var(--hy,42%);width:var(--hw);transform:translate(-50%,-50%);display:grid;place-items:center;z-index:2}
.hm-hg>svg{position:relative;z-index:2;display:block}
.hm-glow{position:absolute;left:50%;top:52%;width:calc(var(--hw)*2.6);height:calc(var(--hw)*2.6);transform:translate(-50%,-50%);border-radius:50%;
 background:radial-gradient(closest-side,color-mix(in srgb,var(--hp) 26%,transparent),color-mix(in srgb,var(--hp) 8%,transparent) 55%,transparent);z-index:1;pointer-events:none}
.hm-shd{position:absolute;left:50%;bottom:-22px;width:calc(var(--hw)*.9);height:10px;transform:translateX(-50%);border-radius:50%;
 background:radial-gradient(closest-side,rgba(0,0,0,.55),transparent);z-index:1}
.hm-txt{position:absolute;left:24px;right:24px;text-align:center;z-index:3}
.hm-nm{font-family:var(--fd);font-weight:400;font-size:23px;line-height:1.2;display:block}
.hm-in{display:block;font-family:var(--fsr);font-size:12.5px;color:var(--ink2);margin-top:6px;word-break:keep-all}
.hm-me{display:block;font-size:11px;color:var(--mt);margin-top:3px}
.hm-cta{position:absolute;left:0;right:0;display:flex;justify-content:center;z-index:3}
.hm-open{height:40px;padding:0 26px;font-size:13px;gap:7px}
.hm-dots{display:flex;gap:6px;align-items:center;justify-content:center;height:12px}
.hm-dots i{width:5px;height:5px;border-radius:50%;background:var(--ln);display:block}
.hm-dots i.on{width:15px;border-radius:3px;background:var(--ink)}
.hm-dots i.pl{width:10px;height:10px;background:none;color:var(--ink2);display:grid;place-items:center}
.hm-dots i.pl.on{color:var(--ink)}
.hm-dd{display:inline-flex;gap:4px;align-items:center}
.hm-dd .pl{color:var(--ink2);display:grid;place-items:center;margin-left:2px}
.hm-ring{position:absolute;left:50%;top:50%;border-radius:50%;transform:translate(-50%,-50%);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ink) 22%,transparent);z-index:0;pointer-events:none}

/* 2 · 황동 진열장 */
.hm-astro{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);color:var(--mk);opacity:.55;z-index:0}
.hm-pos{position:absolute;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:10px;z-index:3;color:var(--mk)}
.hm-pos .n{font-family:var(--fl);font-variant-numeric:oldstyle-nums;font-size:26px;line-height:1;color:var(--ink)}
.hm-pos .d{font-family:var(--fl);font-size:15px;color:var(--ink2)}
.hm-pos i{width:38px;height:1px;background:linear-gradient(90deg,transparent,var(--mk))}
.hm-pos i:last-child{background:linear-gradient(270deg,transparent,var(--mk))}
.hm-shelf{flex:none;position:relative;z-index:4;margin:0 10px 12px;padding:8px 6px 7px;display:flex;justify-content:space-between;
 border-top:1px solid color-mix(in srgb,var(--mk) 70%,transparent);border-bottom:1px solid color-mix(in srgb,var(--mk) 70%,transparent);
 background:color-mix(in srgb,var(--sf) 70%,transparent)}
.hm-shelf::before{content:"";position:absolute;left:0;right:0;top:2px;height:1px;background:color-mix(in srgb,var(--mk) 35%,transparent)}
.hm-shelf>span{width:50px;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:10px;color:var(--ink2);white-space:nowrap}
.hm-shelf>span b{width:38px;height:38px;display:grid;place-items:center;box-shadow:inset 0 0 0 1px var(--ln);color:var(--ink);font-weight:400}
.hm-vine{position:absolute;z-index:1;opacity:.75}
.hm-ctr .t{text-align:center;padding-left:0}

/* 3 · 기억 금고 */
.hm-spot{position:absolute;left:50%;top:-40px;width:300px;height:470px;transform:translateX(-50%);z-index:0;pointer-events:none;
 background:linear-gradient(180deg,color-mix(in srgb,var(--ink) 11%,transparent),color-mix(in srgb,var(--ink) 3%,transparent) 70%,transparent);
 clip-path:polygon(43% 0,57% 0,88% 100%,12% 100%)}
.hm-pool{position:absolute;left:50%;width:210px;height:34px;transform:translateX(-50%);border-radius:50%;z-index:0;
 background:radial-gradient(closest-side,color-mix(in srgb,var(--ink) 13%,transparent),transparent)}
.hm-shard{position:absolute;background:var(--pp);opacity:.16;z-index:1;box-shadow:0 6px 12px -8px #000}
.hm-shard.p{background:var(--ink);opacity:.09}
.hm-pill{display:inline-flex;align-items:center;gap:8px;height:30px;padding:0 14px 0 12px;border-radius:15px;
 box-shadow:inset 0 0 0 1px var(--ln);background:color-mix(in srgb,var(--sf) 80%,transparent);font-size:12.5px;white-space:nowrap}
.hm-pill .num{font-size:15px;color:var(--ink)}
.hm-pill .num small{font-size:12px;color:var(--ink2)}
.hm-pill b{font-family:var(--fsr);font-weight:600;font-size:13px}

/* 4 · 동화책 */
.hm-cover{position:absolute;left:28px;right:28px;top:10px;bottom:112px;z-index:1}
.hm-cover>svg{position:absolute;inset:0;width:100%;height:100%;color:var(--mk)}
.hm-cvc{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;padding:26px 14px 22px;text-align:center}
.hm-cvc .hm-in{font-size:12px;word-break:keep-all}
.hm-cvc .cap{color:var(--mk);letter-spacing:.2em}
.hm-cvc .hm-nm{font-size:24px;margin-top:6px}
.hm-cvc .hm-in{margin-top:4px}
.hm-cvc .rule{width:120px;margin:8px auto 0}
.hm-med{position:absolute;z-index:2;line-height:0}

/* 5 · 현상 액자 */
.hm-frame{position:absolute;left:50%;top:var(--hy,41%);transform:translate(-50%,-50%) perspective(700px) rotateY(-14deg) rotate(-2.5deg);z-index:2;line-height:0}
.hm-frame svg{display:block;overflow:visible}

/* 6 · 끝 칸 */
.hm-rose{position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);color:var(--ink);z-index:0}
.hm-plus{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:3;width:40px;height:40px;border-radius:50%;
 background:var(--bg);box-shadow:inset 0 0 0 1px var(--ink2);display:grid;place-items:center;color:var(--ink)}

/* 7 · 정리 모드 */
.hm-dim{position:absolute;inset:0;background:rgba(0,0,0,.5);z-index:6}
.hm-sheet{position:absolute;left:0;right:0;bottom:0;z-index:8;background:var(--sf);color:var(--ink);border-radius:20px 20px 0 0;padding:8px 16px 16px;
 box-shadow:0 -10px 30px -18px rgba(0,0,0,.5)}
.hm-sheet .grab{width:34px;height:4px;border-radius:2px;background:var(--ln);margin:2px auto 10px}
.hm-sheet .hd{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:2px}
.hm-sheet .hd b{font-family:var(--fd);font-weight:400;font-size:18px}
.hm-rows{margin:8px 0 12px;position:relative}
.hm-r{display:flex;align-items:center;gap:10px;height:38px;border-bottom:1px solid var(--hl);font-size:12.5px;background:var(--sf);position:relative}
.hm-r .k{width:14px;font-family:var(--fl);color:var(--mt);font-size:12px;text-align:right}
.hm-r .sw{width:10px;height:16px;flex:none;display:grid;place-items:center}
.hm-r .nm{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hm-r .st{color:var(--mk);display:grid;place-items:center;width:28px}
.hm-r .hd2{color:var(--ink2);display:grid;place-items:center;width:24px}
.hm-r.lift{z-index:2;border-bottom:0;border-radius:6px;padding:0 6px;margin:0 -6px;transform:translate(4px,-6px) rotate(-.8deg);
 box-shadow:0 0 0 1px var(--ln),0 12px 22px -12px rgba(0,0,0,.6)}
.hm-r.gap{border:1px dashed var(--ln);border-radius:6px;height:34px;margin:2px 0;background:transparent}
.hm-r.out .nm,.hm-r.out .k{color:var(--ink2)}
.hm-r.out .st{color:var(--ink2)}

/* 펼친 화면 */
.hm-w{position:absolute;inset:0;display:flex}
.hm-pan{width:150px;flex:none;background:var(--ink);color:var(--bg);padding:16px 10px 12px;display:flex;flex-direction:column;gap:1px;font-size:12px;position:relative;z-index:2}
.hm-pan .br{font-family:var(--fd);font-size:17px;padding:0 8px 2px}
.hm-pan .rule{margin:0 0 8px;padding:0 8px}
.hm-pan .it{display:flex;align-items:center;gap:9px;height:34px;padding:0 9px;border-radius:17px;color:color-mix(in srgb,var(--bg) 78%,var(--ink))}
.hm-pan .it.on{color:var(--bg);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--bg) 35%,var(--ink))}
.hm-pan .it.on::after{content:"";width:5px;height:5px;border-radius:50%;background:var(--sb);margin-left:auto}
.hm-pan .set{margin-top:auto}
.hm-wst{position:relative;flex:1}
.hm-wst .hm-st{position:absolute}
.hm-sum{position:absolute;right:18px;top:24px;bottom:24px;width:198px;z-index:4;padding:18px 16px 16px;display:flex;flex-direction:column;
 background:color-mix(in srgb,var(--sf) 82%,transparent);box-shadow:inset 0 0 0 1px var(--hl);border-radius:10px}
.hm-sum .hm-nm{font-size:21px}
.hm-sum .hm-in{margin-top:5px}
.hm-sum .cnt{display:flex;gap:14px;margin:12px 0 2px;font-size:11px;color:var(--ink2)}
.hm-sum .cnt b{display:block;font-family:var(--fl);font-weight:400;font-size:19px;color:var(--ink);line-height:1.1}
.hm-sum .ch{display:flex;align-items:center;gap:8px;height:30px;border-bottom:1px solid var(--hl);font-size:11.5px}
.hm-sum .ch:last-of-type{border-bottom:0}
.hm-sum .ch .dim{display:grid}
.hm-sum .hm-open{margin-top:auto;align-self:stretch}
"""


# ───────── 1 · 조용한 잉크 ─────────
def v_quiet():
    p = PROJ[CUR]
    area = f"""
<div class="hm-area" style="--hy:40%">
  <i class="hm-ring o2" style="width:212px;height:212px;top:40%"></i>
  {hourglass_block(98)}
  <div class="hm-txt" style="top:64%"><span class="hm-nm">{p[0]}</span><span class="hm-in">{p[1]}</span><span class="hm-me">{p[2]}</span></div>
  <div class="hm-cta" style="bottom:56px">{open_btn()}</div>
  <div class="hm-cta" style="bottom:26px">{dots()}</div>
</div>"""
    body = stage(topbar() + area)
    return phone(body, "ink", False, status=False,
                 label="홈 · 조용한 잉크 · 지금 앱 그대로, 동심원 한 줄만",
                 sub="라이트 테마 휴대폰이지만 무대는 먹(정해진 예외). 장식은 모래시계를 두른 머리카락 동심원 하나(o2) — 조사 16.2 「조용하게」. 빛 색은 모래에만, 번짐은 「풍부」에서만.")


# ───────── 2 · 황동 진열장 ─────────
def v_brass():
    p = PROJ[CUR]
    tiles = [("book", "서재"), ("star", "즐겨찾기"), ("note", "조사 수첩"), ("lock", "기밀 서고"), ("set", "앱 설정")]
    olic = lambda i: ic(i, 18, 1.3).replace('fill="currentColor" stroke="none"', 'fill="none"')
    shelf = "".join(f'<span><b>{olic(i)}</b>{t}</span>' for i, t in tiles)
    area = f"""
<div class="hm-area" style="--hy:36%">
  <div class="hm-astro o2" style="top:36%">{astrolabe(258, hand=False)}</div>
  <div class="hm-vine o2" style="left:6px;bottom:4px">{vine(92, 44)}</div>
  <div class="hm-vine o2" style="right:6px;bottom:4px">{vine(92, 44, flip=True)}</div>
  {hourglass_block(86)}
  <div class="hm-pos" style="top:63%"><i></i><span class="n">3</span><span class="d">/ 7</span><i></i></div>
  <div class="hm-txt" style="top:71%"><span class="hm-nm" style="font-size:22px">{p[0]}</span><span class="hm-in">{p[1]}</span></div>
  <div class="hm-cta" style="bottom:4px">{open_btn(cls="chf")}</div>
</div>
<div class="hm-shelf">{shelf}</div>"""
    body = stage(topbar("사무소", fd=True, left=False, right=False) + area)
    return phone(body, "brass", True, status=False,
                 tag="(규칙 예외) 넓은 남색 면 · (흐름 변경) 진열장 막대",
                 label="홈 · 황동 진열장 · 문자판이 모래시계를 두르고, 목적지는 진열장에",
                 sub="게임 메인 메뉴의 거대한 천문 시계 문자판(바늘 없이) · 세리프 옛 숫자 「3 / 7」 · 가로 진열장 막대의 정사각 선 아이콘. 막대에는 사이드 패널에 이미 있는 다섯 곳만 — 그 대신 이 홈에는 ≡가 없음(독 금지 규칙과 부딪혀 흐름 변경).")


# ───────── 3 · 기억 금고 ─────────
def v_vault():
    p = PROJ[CUR]
    shards = [(30, 96, 20, 13, -14, ""), (236, 70, 26, 16, 11, ""), (252, 250, 14, 18, -22, "p"), (40, 300, 18, 11, 19, "p"),
              (214, 170, 10, 7, 34, ""), (64, 196, 9, 12, -30, "p")]
    sh = "".join(f'<i class="hm-shard o3 {c}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg)"></i>'
                 for x, y, w, h, r, c in shards)
    area = f"""
<div class="hm-area" style="--hy:39%">
  <i class="hm-spot o3"></i>
  <i class="hm-pool o2" style="top:calc(39% + 82px)"></i>
  {sh}
  {hourglass_block(92, shadow=False)}
  <div class="hm-txt" style="top:66%">
    <span class="hm-pill"><span class="num">3<small>/7</small></span><i class="badge-dia"></i><b>{p[0]}</b></span>
    <span class="hm-in" style="margin-top:10px">{p[1]}</span><span class="hm-me">{p[2]}</span>
  </div>
  <div class="hm-cta" style="bottom:34px">{open_btn()}</div>
</div>"""
    body = stage(topbar("", right=True) + area)
    return phone(body, "vault", True, status=False, tag="(규칙 예외) 빛줄기 · 떠 있는 조각(풍부에서만)",
                 label="홈 · 기억 금고 · 스포트라이트 아래 떠 있는 모래시계, 이름은 알약 라벨",
                 sub="검은 허공 · 스포트라이트 · 떠 있는 종이 · 은 조각(평면, 광택 없음) · 「3/7 ◆ 이름」 알약. 큰 제목을 없애 무대를 비움. 빛줄기 · 조각은 탐정 시안 9판에서 「쓰지 않음」(뽑기 배경 연출)이라 「풍부」(o3)에서만 — 기본은 바닥 빛 웅덩이와 알약만.")


# ───────── 4 · 동화책 ─────────
def _cover_svg(w=244, h=346):
    r, r2, g = 12, 7, 5

    def concave(x0, y0, x1, y1, rr):
        return (f"M{x0+rr} {y0}H{x1-rr}A{rr} {rr} 0 0 0 {x1} {y0+rr}V{y1-rr}A{rr} {rr} 0 0 0 {x1-rr} {y1}"
                f"H{x0+rr}A{rr} {rr} 0 0 0 {x0} {y1-rr}V{y0+rr}A{rr} {rr} 0 0 0 {x0+rr} {y0}Z")
    outer = concave(1, 1, w-1, h-1, r)
    inner = concave(1+g, 1+g, w-1-g, h-1-g, r2)
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" fill="none" stroke="currentColor">'
            f'<path d="{outer}" stroke-width="1.4"/><path class="o2" d="{inner}" stroke-width=".6" opacity=".8"/></svg>')


def v_book():
    p = PROJ[CUR]
    meds = "".join(f'<span class="hm-med o2" style="{pos}">{medal(12, 8)}</span>'
                   for pos in ("left:-6px;top:-6px", "right:-6px;top:-6px", "left:-6px;bottom:-6px", "right:-6px;bottom:-6px"))
    area = f"""
<div class="hm-area">
  <div class="hm-cover">{_cover_svg()}{meds}
    <div class="hm-cvc">
      {rule('center', cls='o2')}
      <div style="flex:1;position:relative;width:100%;--hy:50%">{hourglass_block(78)}</div>
      <span class="hm-nm">{p[0]}</span>
      <span class="hm-in">{p[1]}</span>
    </div>
  </div>
  <div class="hm-cta" style="bottom:66px">{diadots()}</div>
  <div class="hm-cta" style="bottom:16px">{open_btn()}</div>
</div>"""
    body = stage(topbar() + area)
    return phone(body, "book", True, status=False,
                 label="홈 · 동화책 · 남색 표지 금박 틀 안의 모래시계",
                 sub="오프닝 동화책 표지: 오목 모서리 금 겹괘 틀(안쪽 선 · 모서리 메달은 o2), 위 가운데 메달 괘선. 자리는 마름모 줄(지금 칸만 금). 넘기면 책이 바뀌는 은유 — 표지 그림은 쓰지 않음.")


# ───────── 5 · 현상 액자(보기 옵션) ─────────
def _cham(x, y, w, h, l):
    return (f"{_f(x+l)},{_f(y)} {_f(x+w-l)},{_f(y)} {_f(x+w)},{_f(y+l)} {_f(x+w)},{_f(y+h-l)} "
            f"{_f(x+w-l)},{_f(y+h)} {_f(x+l)},{_f(y+h)} {_f(x)},{_f(y+h-l)} {_f(x)},{_f(y+l)}")


def _picture(x, y, w, h):
    """표지 그림(그림 속 — 고정 색 허용): 밤의 궁전 선화."""
    cx = x + w/2
    base = y + h*0.74
    win = "".join(f'<rect x="{_f(cx-40+i*13)}" y="{_f(base-22)}" width="3" height="6" fill="#C9B48E" opacity=".8"/>' for i in range(7))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#hm-sky)"/>'
            f'<circle cx="{_f(x+w*0.74)}" cy="{_f(y+h*0.18)}" r="11" fill="#E9E4F2" opacity=".85"/>'
            f'<g fill="none" stroke="#BDB6CF" stroke-width=".9" stroke-linejoin="round">'
            f'<path d="M{_f(x)} {_f(base)}H{_f(x+w)}"/>'
            f'<path d="M{_f(cx-52)} {_f(base)}V{_f(base-30)}H{_f(cx+52)}V{_f(base)}"/>'
            f'<path d="M{_f(cx-18)} {_f(base-30)}V{_f(base-52)}Q{_f(cx)} {_f(base-78)} {_f(cx+18)} {_f(base-52)}V{_f(base-30)}"/>'
            f'<path d="M{_f(cx)} {_f(base-70)}V{_f(base-86)}"/>'
            f'<path d="M{_f(cx-52)} {_f(base-30)}V{_f(base-44)}Q{_f(cx-44)} {_f(base-56)} {_f(cx-36)} {_f(base-44)}V{_f(base-30)}"/>'
            f'<path d="M{_f(cx+36)} {_f(base-30)}V{_f(base-44)}Q{_f(cx+44)} {_f(base-56)} {_f(cx+52)} {_f(base-44)}V{_f(base-30)}"/>'
            + "".join(f'<path d="M{_f(cx-44+i*11)} {_f(base)}V{_f(base-12)}a4 4 0 0 1 8 0V{_f(base)}"/>' for i in range(9))
            + f'</g>{win}'
            f'<path d="M{_f(x)} {_f(y+h)}V{_f(base+8)}Q{_f(cx)} {_f(base+2)} {_f(x+w)} {_f(base+10)}V{_f(y+h)}Z" fill="#0E0D14" opacity=".55"/>')


def frame_svg(W=150, H=225, pic=True):
    leg = round(W*0.08, 1)
    m = W*0.06
    pl = max(leg - m*(2 - 2**0.5), 2)
    back = _cham(9, 8, W, H, leg)
    front = _cham(0, 0, W, H, leg)
    inner = _cham(m, m, W-2*m, H-2*m, pl)
    picture = (f'<clipPath id="hm-fr-clip"><polygon points="{inner}"/></clipPath>'
               f'<g clip-path="url(#hm-fr-clip)">{_picture(m, m, W-2*m, H-2*m)}</g>') if pic else (
        f'<polygon points="{inner}" fill="none" stroke="var(--ink2)" stroke-width=".6" stroke-dasharray="2 3"/>')
    return (f'<svg width="{W+12}" height="{H+12}" viewBox="-1 -1 {W+12} {H+12}" aria-hidden="true">'
            '<defs><linearGradient id="hm-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2542"/><stop offset="1" stop-color="#14121B"/></linearGradient></defs>'
            f'<polygon points="{back}" fill="none" stroke="var(--ink)" stroke-opacity=".28" stroke-width=".8" transform="rotate(3 {W/2} {H/2})"/>'
            f'<polygon points="{front}" fill="color-mix(in srgb,var(--ink) 5%,transparent)" stroke="var(--ink)" stroke-opacity=".38" stroke-width=".8"/>'
            f'{picture}'
            f'<polyline points="{_f(leg)},0.5 {_f(W-leg)},0.5 {_f(W-.5)},{_f(leg)}" fill="none" stroke="var(--ink)" stroke-opacity=".75" stroke-width=".9"/>'
            f'<polyline class="o2" points="0.5,{_f(H*0.55)} 0.5,{_f(leg)} {_f(leg)},0.5" fill="none" stroke="var(--hp)" stroke-opacity=".7" stroke-width=".9"/></svg>')


def v_frame():
    p = PROJ[CUR]
    area = f"""
<div class="hm-area" style="--hy:40%">
  <i class="hm-glow o3" style="position:absolute;left:50%;top:40%;--hw:96px"></i>
  <div class="hm-frame">{frame_svg()}</div>
  <div class="hm-txt" style="top:70%"><span class="hm-nm">{p[0]}</span><span class="hm-in">{p[1]}</span></div>
  <div class="hm-cta" style="bottom:56px">{open_btn()}</div>
  <div class="hm-cta" style="bottom:26px">{dots()}</div>
</div>"""
    body = stage(topbar() + area, cls="")
    return phone(body, "lilac", True, status=False,
                 label="홈 · 현상 액자(보기 옵션) · 라일락 선화 표지",
                 sub="설정 › 화면 효과 › 홈 보기 「현상 액자」. 맑은 아크릴 두 장(네 모서리 45°, 뒤판은 윤곽만 3° 돌아감), 빛 받는 변만 밝은 선. 표지 그림은 라일락 선화 궁전 — 관찰 · 사고 공간 무대의 「탈색된 선화 건물」. 무지개 띠 · 광택 면은 정지 화면에서 뺌.")


# ───────── 6 · 끝 칸(새 프로젝트) ─────────
def v_end():
    area = f"""
<div class="hm-area" style="--hy:40%">
  <div class="hm-rose o2" style="top:40%">{use('sy-rose', 300, 300, style='opacity:.08')}</div>
  {hourglass_block(98, lit=False, extra='<span class="hm-plus">' + ic('plus', 20, 1.8) + '</span>')}
  <div class="hm-txt" style="top:64%"><span class="hm-nm">새 프로젝트</span><span class="hm-in">서재에 넣고 바로 열어요</span></div>
  <div class="hm-cta" style="bottom:56px"><span class="btn hm-open chf">{ic('plus', 15)}만들기</span></div>
  <div class="hm-cta" style="bottom:26px">{dots(len(PROJ))}</div>
</div>"""
    body = stage(topbar() + area)
    return phone(body, "board", True, status=False,
                 label="홈 · 끝 칸 · 숯빛 단서판 — 빛 꺼진 모래시계와 「+」",
                 sub="일곱째 다음 칸. 모래 없는 회색 유리 + 단서판의 원 「+」 칸, 장미창 원 8%(o2). 끝이라는 것은 자리 점의 「+」로만. 만들면 새 프로젝트가 바로 열리고 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」 알림 — 이 화면에는 없음.")


# ───────── 7 · 정리 모드 ─────────
def v_arrange():
    order = [0, 1, None, 3, 4, 5, 6]   # None = 끌고 있는 자리(빈 칸)
    rows = []
    n = 0
    for i in order:
        if i is None:
            n += 1
            rows.append('<div class="hm-r gap"></div>')
            continue
        nm, _, _, hp = PROJ[i]
        out = i == 5
        n += 0 if out else 1
        sw = (f'<span class="sw" style="--hp:{hp}"><svg width="10" height="16" viewBox="0 0 10 16"><path d="M1 1h8L5.6 8 9 15H1l3.4-7z" '
              f'fill="{"none" if out else "var(--hp)"}" stroke="{"var(--ink2)" if out else "var(--hp)"}" stroke-width=".9" stroke-linejoin="round"/></svg></span>')
        star = ic("star", 16, 1.4) if not out else ic("star", 16, 1.3).replace('fill="currentColor" stroke="none"', 'fill="none"')
        rows.append(f'<div class="hm-r{" out" if out else ""}"><span class="k">{"–" if out else n}</span>{sw}<span class="nm">{nm}</span>'
                    f'<span class="st">{star}</span><span class="hd2">{ic("menu", 16)}</span></div>')
    nm, _, _, hp = PROJ[CUR]
    lift = (f'<div class="hm-r lift" style="position:absolute;left:0;right:0;top:{38*2+10}px"><span class="k">3</span>'
            f'<span class="sw"><svg width="10" height="16" viewBox="0 0 10 16"><path d="M1 1h8L5.6 8 9 15H1l3.4-7z" fill="{hp}" stroke="{hp}" stroke-width=".9"/></svg></span>'
            f'<span class="nm">{nm}</span><span class="st">{ic("star", 16, 1.4)}</span><span class="hd2" style="color:var(--ink)">{ic("menu", 16)}</span></div>')
    sheet = f"""
<div class="hm-sheet">
  <div class="grab"></div>
  <div class="hd"><b>사무소 정리</b><span class="capk">즐겨찾기 6</span></div>
  <span class="dim" style="font-size:11px">끌어서 순서를 바꿔요. 별을 끄면 사무소에서 빠져요(서재에는 그대로).</span>
  <div class="hm-rows">{''.join(rows)}{lift}</div>
  <span class="btn" style="width:100%">완료</span>
</div>"""
    behind = stage(topbar() + f'<div class="hm-area" style="--hy:30%">{hourglass_block(80)}</div>')
    body = behind + '<div class="hm-dim"></div>' + sheet
    return phone(body, "ink", False, status=False,
                 label="홈 · 정리 모드 · 길게 눌러 여는 줄 목록",
                 sub="모래시계를 길게 누르면 무대가 어두워지고 테마를 따르는 시트(라이트). 행 = 순서 · 빛 색 표식 · 이름 · 별(즐겨찾기) · 끌기 손잡이. 끌고 있는 행은 들림 + 빈 자리 점선. 빼기는 별 끄기 — 지우기 · 진홍 없음. 앞뒤 옮기기는 TalkBack 동작으로.")


# ───────── 펼친 화면 ─────────
def v_wide():
    p = PROJ[CUR]
    items = [("hour", "사무소", True), ("book", "서재", False), ("star", "즐겨찾기", False), ("note", "조사 수첩", False), ("lock", "기밀 서고", False)]
    pan = (f'<div class="hm-pan"><span class="br">Civilight</span>{rule("end", cls="o2")}'
           + "".join(f'<span class="it{" on" if on else ""}">{ic(i, 15)}{t}</span>' for i, t, on in items)
           + f'<span class="it set">{ic("set", 15)}앱 설정</span></div>')
    chs = "".join(f'<div class="ch"><span class="dim">{ic("pen", 13)}</span>{c}</div>' for c in ("2장 · 연회 다음 날", "1장 · 왕궁 연회장", "인물 · 에드먼드"))
    summ = f"""
<div class="hm-sum">
  <span class="hm-nm">{p[0]}</span><span class="hm-in">{p[1]}</span>
  <div class="cnt"><span><b>2</b>장</span><span><b>18</b>위키</span><span><b>4</b>사건</span></div>
  <span class="capk" style="margin:12px 0 2px">최근에 쓴 곳</span>
  {chs}
  {open_btn()}
</div>"""
    stg = stage(f"""
<div class="hm-area" style="--hy:44%">
  <div style="position:absolute;inset:0;right:42%"><i class="hm-ring o2" style="width:220px;height:220px;top:44%"></i>{hourglass_block(104)}</div>
  <div class="hm-cta" style="bottom:26px;right:42%">{dots()}</div>
</div>{summ}""").replace(SBAR, "")
    body = f'<div class="hm-w">{pan}<div class="hm-wst">{stg}</div></div>'
    return wide(body, "ink", False,
                label="펼친 화면 · 조용한 잉크 · 패널 + 먹 무대 + 옆 요약 판",
                sub="라이트 테마: 패널은 반대 색 띠(먹), 무대는 늘 먹. 모래시계는 패널과 요약 판 사이 영역(무대 폭 약 58%) 가운데. 요약 판 = 이름 · 소개 · 문서 개수(실제 데이터) · 최근에 쓴 곳 · 「열기」. 장식은 동심원 한 줄과 패널 금 괘선(o2)뿐.")


SECTIONS = [
    {"id": "home", "title": "홈 「사무소」 — 무대 변형",
     "lede": "앱 첫 화면. 즐겨찾기 프로젝트를 좌우로 넘겨 고르고, 주 단추 「열기」 하나로 개요에 들어간다. 무대는 라이트 · 다크 모두 먹(정해진 규칙 예외)이라 라이트 · 다크 섞기 대신 무대 문법을 바꿔 그렸다. 용어는 처음 값 「탐정」(홈 = 사무소 · 조사 수첩 · 기밀 서고).",
     "items": [v_quiet(), v_brass(), v_vault(), v_book(), v_frame()],
     "notes": '<p class="d"><b>조용한 잉크</b>가 지금 앱에 가장 가깝고, 「조용히」 다이얼에서도 그대로 성립한다. <b>황동 진열장</b>이 가장 강하다 — 문자판 · 진열장 막대 · 덩굴이 함께 나와 남색 면과 함께 흐름 변경(≡ 대신 막대)까지 건드린다.</p>'
              '<p class="d"><b>기억 금고</b>는 큰 제목을 알약 라벨로 줄여 무대를 가장 비운 안. 스포트라이트 · 떠 있는 조각은 탐정 시안 9판의 「빛기둥 · 파편 쓰지 않음」과 겹쳐 「풍부」에서만(규칙 예외 꼬리표) — 기본에서는 바닥 웅덩이만 남는다. 금고 무대를 홈에 쓸지는 열린 질문. <b>동화책</b>은 넘기기를 「책이 바뀜」으로 읽히게 하는 대신 표지 틀이 무대를 좁힌다.</p>'
              '<p class="d"><b>현상 액자</b>는 새 생각이 아니라 이미 있는 보기 옵션을 라일락 선화 무대에 입힌 것. 모든 안에서 이름 · 소개 · 「열기」 · 자리 표시의 자리와 순서는 같다(황동만 자리 표시를 숫자로).</p>'},
    {"id": "home-states", "title": "홈 — 끝 칸 · 정리 모드 · 펼친 화면",
     "lede": "끝 칸은 「만들기」 하나, 정리 모드는 「완료」 하나, 펼친 화면은 요약 판 안 「열기」 하나.",
     "items": [v_end(), v_arrange(), v_wide()],
     "notes": '<p class="d">끝 칸은 단서판의 원 「+」 칸 문법과 끝이 깎인 알약을 빌렸다. 「만들기」를 꽉 찬 깎인 알약으로 둔 것은 모양만 — 은 테 없음.</p>'
              '<p class="d">정리 모드는 무대 위 시트라서 테마(라이트)를 따른다. 빼기는 별 끄기로만 해 「지우기」와 헷갈리지 않게 했다(서재에는 남음). 펼친 화면의 패널은 반대 색 띠라 라이트 테마에서 먹 무대와 붙어 보인다 — 머리카락 선 하나로 나눌지 열린 질문.</p>'},
]
