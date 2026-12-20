"""4판 공통 부품 — 게임 화면 세 곳 이상에서 되풀이되는 부품만. 화면 모듈(v4_*.py)은 여기 것을 쓰고 배치만 더한다.

근거 표: research/sp-v4-whole-ui-grammar.md 2절(시스템 문법) · 3절(한 화면 부품) · 4절(색 → 앱 토큰).
3판처럼 한 화면(단서판)의 부품 — 찢긴 종이 · 흰 테 사진 · 점선 · 장미창 · 종이 띠 서랍 — 은 쓰지 않는다.

크기 하한(지금 앱과 같게): 휴대폰 틀은 380dp를 300px로 줄여 그린다(×0.79).
- 누르는 것 38px 이상(= 48dp), 목록 줄 46px 이상, 본문 11px 이상, 보조 9px 이상, 제목 15px 이상.

색은 앱 탐정 테마(lilac-raven) 토큰만 쓴다.
- 남청 붓질 띠: 진한 쪽 linkOnBand #3A4A8C / #8FB2F2 → linkContainer #283152 / #ECEEF7 (표 4절은 진한 쪽을 link로 적었으나,
  밝게에서 link #3A4A8C는 먹 글 뒤에 깔면 글이 묻혀 같은 역할의 linkOnBand를 썼다)
- 지금 항목: 판 linkContainer #283152 / #ECEEF7 + 세로 막대 link #8FB2F2 / #3A4A8C
- 금(고른 것 테 · 숫자에만): mark #C2AE98 / #76685A
- 아이보리(주 단추 · 읽는 종이): markContainer(밝음) #F4F1EA
- 위험 글: 앱 테마에 error 토큰이 없어 Material 3 기본값 #F2B8B5 / #B3261E
- 바탕 두 가지: .v4g-nav(남흑 — 게임, 앱 토큰 없음 · 정해 주실 것 1) / .v4g-ink(먹 — 지금 앱 background #111111)
"""
import random

from base import ic, phone, wide, IC   # noqa: F401  (화면 모듈이 여기서 함께 가져다 쓴다)
from v3_kit import art                 # noqa: F401  삽화만 다시 쓴다(3판 CSS 클래스는 쓰지 않음)

# ── 아이콘(가는 선) ──
IC.setdefault("v4_x", '<path d="M3.4 3.4L13 11 20.6 20.6 11 13z" fill="currentColor" stroke="none"/>'
                      '<path d="M20.6 3.4L13 13 3.4 20.6 11 11z" fill="currentColor" stroke="none"/>'
                      '<path d="M12 7.6l.9 3.5 3.5.9-3.5.9-.9 3.5-.9-3.5-3.5-.9 3.5-.9z" fill="currentColor" stroke="none"/>')
IC.setdefault("v4_fopen", '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>')
IC.setdefault("v4_more", '<circle cx="12" cy="5.5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="18.5" r="1.3"/>')

GOLD_D, GOLD_L = "#C2AE98", "#76685A"


# ── 붓질 띠(남청) — 왼쪽 진하고 오른쪽으로 옅어지는 한 번 그은 물감. 가장자리만 살짝 거칠게 ──
def _brush_uri(c0, c1, seed=4):
    rnd = random.Random(seed)
    top, bot = [], []
    for i in range(0, 41):
        x = i * 5
        taper = max(0.0, (x - 120) / 80) * 3.2          # 오른쪽 끝으로 갈수록 붓이 마르며 가늘어짐
        top.append((x, 4.2 + taper + rnd.uniform(-1.1, 1.1)))
        bot.append((x, 20.4 - taper * .8 + rnd.uniform(-1.2, 1.2)))
    d = f"M{top[0][0]} {top[0][1] + 1.5:.1f}" + "".join(f"L{x} {y:.1f}" for x, y in top) + "".join(
        f"L{x} {y:.1f}" for x, y in reversed(bot)) + "z"
    streak = "M40 6.6L188 7.6M30 18.6L176 17.4"
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 24' preserveAspectRatio='none'>"
           f"<defs><linearGradient id='g'><stop offset='0' stop-color='{c0}'/><stop offset='.45' stop-color='{c1}' stop-opacity='.9'/>"
           f"<stop offset='1' stop-color='{c1}' stop-opacity='0'/></linearGradient></defs>"
           f"<path d='{d}' fill='url(%23g)'/><path d='{streak}' stroke='url(%23g)' stroke-width='.7' opacity='.6'/></svg>")
    return 'url("data:image/svg+xml,' + svg.replace('"', "'").replace("<", "%3C").replace(">", "%3E").replace("#", "%23").replace("%2523", "%23") + '")'


BAND_D = _brush_uri("#3A4A8C", "#283152")      # 어두움: linkOnBand → linkContainer
BAND_L = _brush_uri("#8FB2F2", "#ECEEF7")      # 밝음: linkOnBand → linkContainer

CSS = r"""
/* ═════ 4판 공통 ═════ 2판 깊이 바탕(결 · 빛 · 비네팅)을 끈다 */
.pf.v4 .ph{background-image:none!important}
.pf.v4 .ph::after{box-shadow:inset 0 0 0 1px rgba(255,255,255,.05)!important}
.pf.v4 .ph.lt::after{box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)!important}
/* 바탕 두 가지 — 남흑(게임) / 먹(지금 앱) · 밝게는 아이보리 종이 */
.pf.v4g-nav .ph.dk{background:linear-gradient(180deg,#1b1c2a,#16171f)!important;color:#eeeeee}
.pf.v4g-ink .ph.dk{background:#111111!important;color:#eeeeee}
.pf.v4 .ph.lt{background:#F4F1EA!important;color:#202020}
.pf.v4 .sbar{color:#d6d6da}.pf.v4 .ph.lt .sbar{color:#3a3a3a}

/* 변수 — 부품은 이 값만 쓴다 */
.v4-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#8c8c94;--v4-ln:rgba(238,238,238,.16);--v4-ln2:rgba(238,238,238,.30);
  --v4-pn:#1d1f2c;--v4-solid:#16171f;--v4-row:rgba(5,6,12,.34);--v4-in:rgba(5,6,12,.38);
  --v4-band:%BAND_D%;--v4-cur:#283152;--v4-curbar:#8FB2F2;--v4-gold:#C2AE98;--v4-ivory:#F4F1EA;--v4-danger:#F2B8B5;
  font-family:var(--fs);color:var(--v4-t1);-webkit-user-select:none;user-select:none;font-size:11px;line-height:1.45}
.pf.v4g-ink .v4-v,.v4-v.ink{--v4-pn:#191919;--v4-solid:#111111;--v4-row:rgba(0,0,0,.30);--v4-in:#161616;--v4-ln:rgba(238,238,238,.14);--v4-ln2:rgba(238,238,238,.28)}
.ph.lt .v4-v,.v4-v.lt{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#7a7a7a;--v4-ln:rgba(32,32,32,.16);--v4-ln2:rgba(32,32,32,.34);
  --v4-pn:#fcfcfc;--v4-solid:#fcfcfc;--v4-row:rgba(255,255,255,.55);--v4-in:#fcfcfc;
  --v4-band:%BAND_L%;--v4-cur:#ECEEF7;--v4-curbar:#3A4A8C;--v4-gold:#76685A;--v4-danger:#B3261E}
.v4-s{position:absolute;inset:0}
.v4-v button{font:inherit;color:inherit;border:0;cursor:pointer}

/* ① 위 막대 — 2단 머리(작은 회색 세리프 상위 이름 / 흰 세리프 지금 이름) · 64dp = 50px */
.v4-top{position:absolute;left:0;right:0;top:24px;height:50px;display:flex;align-items:center;gap:2px;padding:0 4px 0 4px;z-index:3}
.v4-top .ld{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t1);flex:none;cursor:pointer}
.v4-top .ld+.tt{border-left:1px solid var(--v4-ln);margin-left:2px;padding-left:9px}
.v4-top .tt{flex:1;min-width:0;line-height:1.2;padding-left:10px}
.v4-top .tt small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.v4-top .tt b{display:block;font:400 15px/1.3 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v4-top .ib{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}

/* ② 남청 붓질 띠 제목 — 글자 뒤 한 번 그은 띠. 여러 줄이면 줄마다 */
.v4-band{display:inline;padding:1px 22px 2px 6px;margin-left:-6px;font:400 17px/1.5 var(--fsr);color:var(--v4-t1);
  background:var(--v4-band) 0 78%/100% 72% no-repeat;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.v4-band.sm{font-size:15px}
.v4-h{margin:0;font-weight:400}

/* ③ 양 끝 뾰족한 육각 알약 — 주 = 아이보리 · 보조 = 먹 가는 테 · 위험 = 먹 + 붉은 글. 높이 38px */
.v4-v .v4-pill{--b:var(--v4-ln2);--f:var(--v4-solid);--t:var(--v4-t1);--d:rgba(238,238,238,.45);
  display:inline-block;background:var(--b);padding:1px;flex:none;
  clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.v4-v .v4-pill>span{position:relative;display:flex;align-items:center;justify-content:center;gap:6px;height:36px;padding:0 24px;
  background:var(--f);color:var(--t);font:400 12px/1 var(--fsr);white-space:nowrap;
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.v4-v .v4-pill>span::before,.v4-v .v4-pill>span::after{content:"";position:absolute;top:50%;width:4px;height:4px;margin-top:-2px;background:var(--d);transform:rotate(45deg)}
.v4-v .v4-pill>span::before{left:11px}.v4-v .v4-pill>span::after{right:11px}
.v4-v .v4-pill.pr{--b:var(--v4-ivory);--f:var(--v4-ivory);--t:#202020;--d:rgba(32,32,32,.42)}
.v4-v .v4-pill.dg{--t:var(--v4-danger)}
.v4-v .v4-pill.wd{display:block;width:100%}
.v4-v .v4-pill.wd>span{width:100%}
.ph.lt .v4-v .v4-pill,.v4-v.lt .v4-pill{--d:rgba(32,32,32,.4)}
.ph.lt .v4-v .v4-pill.pr,.v4-v.lt .v4-pill.pr{--b:#202020;--f:#202020;--t:#F4F1EA;--d:rgba(244,241,234,.5)}
.v4-pills{display:flex;gap:8px;flex-wrap:wrap;align-items:center}

/* ④ 고른 것 = 가는 금 테 / ⑤ 지금 항목 = 남청 판 + 세로 띠 */
.v4-gold{box-shadow:0 0 0 1px var(--v4-gold)!important}
.v4-cur{background:linear-gradient(90deg,var(--v4-cur) 0%,var(--v4-cur) 55%,transparent 100%) border-box no-repeat!important;box-shadow:inset 3px 0 0 var(--v4-curbar)}

/* ⑥ 괘선 사이 알림 — 위 · 아래 가는 선 + 선 가운데 작은 마름모, 사이에 한 줄 */
.v4-toast{position:absolute;left:10px;right:10px;bottom:70px;z-index:6;display:flex;align-items:center;gap:8px;padding:6px 6px 6px 16px;background:var(--v4-solid)}
.v4-toast .rl{position:absolute;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--v4-ln2) 14%,var(--v4-ln2) 86%,transparent)}
.v4-toast .rl.t{top:0}.v4-toast .rl.b{bottom:0}
.v4-toast .rl::after{content:"";position:absolute;left:50%;top:50%;width:5px;height:5px;margin:-2.5px 0 0 -2.5px;background:var(--v4-t2);transform:rotate(45deg)}
.v4-toast b{flex:1;min-width:0;font:400 11.5px/1.35 var(--fs);color:var(--v4-t1)}
.v4-toast.static{position:relative;left:auto;right:auto;bottom:auto}

/* ⑦ 짙은 반투명 행 + 1px 회색 테 · 글은 산세리프 — 46px 이상 */
.v4-row{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 8px 4px 10px;background:var(--v4-row);border:1px solid var(--v4-ln);font-size:11.5px;color:var(--v4-t1);box-sizing:border-box}
.v4-row+.v4-row{margin-top:4px}
.v4-row .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.v4-row .tx{flex:1;min-width:0}.v4-row .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3)}
.v4-row .end{flex:none;font-size:9.5px;color:var(--v4-t2)}
.v4-row.dg,.v4-row.dg .ico{color:var(--v4-danger)}
.v4-rows.flat .v4-row{background:none;border-color:transparent}
.v4-rows.flat .v4-row+.v4-row{margin-top:0}

/* ⑧ 큰 가는 세리프 숫자 · 분수 (숫자는 금) */
.v4-num{font:200 34px/1 var(--fd);color:var(--v4-gold);letter-spacing:.01em;font-variant-numeric:lining-nums}
.v4-num small{font-size:.5em;color:var(--v4-t3);margin-left:2px}
/* ⑨ ◆ 마름모 글머리 */
.v4-dia{list-style:none;margin:0;padding:0}
.v4-dia li{position:relative;padding-left:14px;font-size:11px;line-height:1.55;color:var(--v4-t1)}
.v4-dia li::before{content:"";position:absolute;left:2px;top:.62em;width:5px;height:5px;background:var(--v4-t2);transform:rotate(45deg)}

/* ⑩ 빈 칸 = 가는 선 사각 + 가운데 「+」 */
.v4-slot{position:relative;border:1px solid var(--v4-ln2);display:grid;place-items:center;color:var(--v4-t2);box-sizing:border-box;min-width:38px;min-height:38px}
.v4-slot::before,.v4-slot::after{content:"";position:absolute;left:50%;top:50%;background:currentColor}
.v4-slot::before{width:15px;height:1px;margin:0 0 0 -7.5px}.v4-slot::after{width:1px;height:15px;margin:-7.5px 0 0}
/* 빈 화면 = 가는 선 아이콘 하나 + 명조 한 줄 + 다음 안내 */
.v4-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:0 24px}
.v4-empty .ei{color:var(--v4-t2)}
.v4-empty b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.v4-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}

/* ⑪ 바늘 ✕ 단추 */
.v4-x{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t1);flex:none;cursor:pointer}

/* ⑫ 판 — 시트 · 확인 창 · 메뉴 · 서랍 공통: 남흑(또는 먹) 판 + 1px 회색 테 */
.v4-pn{position:absolute;background:var(--v4-pn);color:var(--v4-t1);border:1px solid var(--v4-ln2);z-index:5;box-sizing:border-box}
.v4-pn.v4-sheet{left:0;right:0;bottom:0;border-width:1px 0 0;padding:8px 16px 16px}
.v4-pn.v4-sheet .hdl{display:block;width:32px;height:3px;background:var(--v4-ln2);margin:0 auto 12px}
.v4-pn.v4-dlg{left:20px;right:20px;padding:18px 16px 12px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.v4-pn.v4-drw{left:0;top:0;bottom:0;width:240px;border-width:0 1px 0 0;padding:34px 10px 10px;display:flex;flex-direction:column}
.v4-pn p.d{margin:10px 0 0;font-size:11px;line-height:1.6;color:var(--v4-t2);white-space:pre-line}
.v4-pn .v4-acts{display:flex;justify-content:flex-end;gap:8px;margin-top:16px}
.v4-pn .v4-acts.half>.v4-pill{flex:1}.v4-pn .v4-acts.half>.v4-pill>span{width:100%;box-sizing:border-box}
.v4-pn hr{border:0;height:1px;background:var(--v4-ln);margin:6px 4px}
.v4-dim{position:absolute;inset:0;background:rgba(4,5,10,.6);z-index:4}
.ph.lt .v4-dim{background:rgba(32,32,32,.32)}
.ph.lt .v4-pn.v4-dlg{box-shadow:0 14px 30px rgba(0,0,0,.16)}

/* 입력칸 — 짙은 칸 + 가는 테, 고른 칸은 금 테. 라벨은 칸 위 테에 얹는다(앱 OutlinedTextField) */
.v4-in{position:relative;display:flex;align-items:center;min-height:42px;border:1px solid var(--v4-ln2);padding:0 12px;font-size:11.5px;color:var(--v4-t1);background:var(--v4-in);box-sizing:border-box}
.v4-in+.v4-in{margin-top:13px}
.v4-in .lb{position:absolute;left:8px;top:-7px;padding:0 4px;font-size:9px;line-height:12px;color:var(--v4-t2);background:var(--v4-pn)}
.v4-in .ph0{color:var(--v4-t3)}
.v4-in .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-right:1px;vertical-align:-3px}
.v4-in.on{border-color:var(--v4-gold)}.v4-in.on .lb{color:var(--v4-gold)}

/* 금 테 안내 판 + 끝 덩굴 — 처음 쓰는 기능 안내 한 곳에만 */
.v4-guide{position:relative;border:1px solid var(--v4-gold);background:var(--v4-solid);padding:10px 12px 10px 14px;font-size:11px;line-height:1.5;color:var(--v4-t1)}
.v4-guide>svg{position:absolute;color:var(--v4-gold)}
.v4-guide>svg.a{left:-5px;top:-5px}.v4-guide>svg.b{right:-5px;bottom:-5px;transform:rotate(180deg)}

/* 아이콘 탭 줄 — 지금 = 금 고리 */
.v4-tabs{display:flex;gap:6px}
.v4-tabs span{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--v4-t2);border:1px solid var(--v4-ln)}
.v4-tabs span.on{color:var(--v4-t1);border-color:var(--v4-gold)}

/* 읽는 것은 아이보리 종이(짙은 머리 띠 + 밝은 몸) */
.v4-paper{border:1px solid var(--v4-ln2)}
.v4-paper .hd{background:var(--v4-solid);padding:7px 12px;font:400 13px var(--fsr);color:var(--v4-t1)}
.v4-paper .bd{background:#F4F1EA;color:#202020;padding:9px 12px;font:400 11px/1.6 var(--fsr)}

/* 표 */
.v4-ref{font-size:12.5px;line-height:1.7}
table.v4-t{border-collapse:collapse;font-size:12.5px;width:100%;margin:8px 0 4px}
table.v4-t td,table.v4-t th{border-top:1px solid var(--ln,#ddd);padding:6px 8px;text-align:left;vertical-align:top}
table.v4-t th{font-size:11.5px;color:var(--ink2,#666);font-weight:600}
""".replace("%BAND_D%", BAND_D).replace("%BAND_L%", BAND_L)


# ── 함수 ──
def needle_x(size=18):
    """바늘 ✕ — 가늘고 끝이 뾰족한 두 바늘 + 가운데 작은 별빛(게임의 모든 닫기)."""
    return ic("v4_x", size, 1)


def top(title, small="", lead="menu", right=(), lead_attrs=""):
    """위 막대 — 앞 아이콘 칸 · 2단 머리 · 오른쪽 아이콘(앱 그대로)."""
    ld = f'<span class="ld" {lead_attrs}>{ic(lead, 18, 1.5)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    rt = "".join(f'<span class="ib">{ic(r, 18, 1.5)}</span>' for r in right)
    return f'<div class="v4-top">{ld}<span class="tt">{sm}<b>{title}</b></span>{rt}</div>'


def band(text, sm=False, tag="div"):
    return f'<{tag} class="v4-h"><span class="v4-band{" sm" if sm else ""}">{text}</span></{tag}>'


def pill(label, kind="", icon=None, cls="", attrs=""):
    """kind: "pr"(주 · 아이보리) · ""(보조 · 먹) · "dg"(위험 · 먹 + 붉은 글)."""
    i = ic(icon, 15, 1.5) if icon else ""
    c = " ".join(x for x in ("v4-pill", kind, cls) if x)
    return f'<button class="{c}" {attrs}><span>{i}{label}</span></button>'


def row(title, sub="", icon=None, end="", cls="", attrs=""):
    ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>' if icon else ""
    sb = f"<i>{sub}</i>" if sub else ""
    en = f'<span class="end">{end}</span>' if end else ""
    c = "v4-row" + (" " + cls if cls else "")
    return f'<div class="{c}" {attrs}>{ico}<span class="tx">{title}{sb}</span>{en}</div>'


def toast(text, action=None, style="", cls=""):
    st = f' style="{style}"' if style else ""
    ac = pill(action) if action else ""
    return f'<div class="v4-toast{" " + cls if cls else ""}"{st}><i class="rl t"></i><i class="rl b"></i><b>{text}</b>{ac}</div>'


def num(n, of=None):
    return f'<span class="v4-num">{n}{f"<small>/ {of}</small>" if of else ""}</span>'


def dia(items):
    return '<ul class="v4-dia">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def slot(w=60, h=80):
    return f'<span class="v4-slot" style="width:{w}px;height:{h}px" aria-label="새로 만들기"></span>'


def empty(icon, title, body, actions=""):
    return (f'<div class="v4-empty"><span class="ei">{ic(icon, 30, 1.1)}</span><b>{title}</b><p>{body}</p>'
            f'{actions}</div>')


def vine():
    """안내 판 모서리의 작은 덩굴 끝(금 — 안내 판에만)."""
    return ('<svg class="{c}" width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" aria-hidden="true">'
            '<path d="M2 20V8q0-6 6-6h12"/><path d="M5 9q0-4 4-4 2 0 2 2t-2 2"/><circle cx="2" cy="20" r="1" fill="currentColor"/><circle cx="20" cy="2" r="1" fill="currentColor"/></svg>')


def guide(text, action="알겠어요"):
    v = vine()
    return (f'<div class="v4-guide">{v.format(c="a")}{v.format(c="b")}'
            f'<div style="display:flex;align-items:center;gap:10px"><span style="flex:1">{text}</span>{pill(action)}</div></div>')


def field(label, value="", placeholder="", focus=False):
    if value:
        body = f"{value}"
    elif focus:
        body = f'<span class="cur"></span><span class="ph0">{placeholder}</span>'
    else:
        return f'<div class="v4-in"><span class="ph0">{label}</span></div>'
    return f'<div class="v4-in{" on" if focus else ""}"><span class="lb">{label}</span>{body}</div>'


def ref_table(rows, head=("항목", "4판", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것")):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


SECTIONS = []
