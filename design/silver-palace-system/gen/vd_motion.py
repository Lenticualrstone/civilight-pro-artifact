"""4판 변형 D 「밝은 종이 우세」 — 스플래시 · 모션 · 효과(VFX · 렌더링). 클래스 접두사 vd-m-.

변형 D의 움직임 성격 = 「도장처럼 눌리고 찍힘 · 종이가 미끄러져 겹침」. 밝게가 주 화면(바탕 #F4F1EA · 종이 #FCFCFC · 위 막대 남청 띠),
어둡게는 같은 문법을 먹 위에 반전. 사무소 무대만 앱처럼 어둡다(밝게에서도).
근거: research/sp-v4-whole-ui-grammar.md 2절(읽는 것은 아이보리 종이 + 짙은 머리 띠 · 남청 붓질 띠 · 괘선 알림 · 고른 것 금 테),
      변형 2차 브리프 D절(움직임 토큰 vd.press · vd.slide · vd.sheet · vd.dialog · vd.menu · vd.band · vd.rule).

지금 앱에서 확인한 것(이 세션에 연 파일:줄 — 바꾸지 않는 값):
- 모션 토큰 core/designsystem Components.kt 79–88(CvMotion 표준 · 강조 감속 · 강조 가속, 150 · 300 · 450 · 순간 900).
- 화면 전환 app Root.kt 400–416(밀기 = 가로 1/8 + 300 강조 감속 + 나타남 300 · 나가는 화면 150 / 뒤로 = 나타남 300 + 1/8 · 200 강조 가속 / 예측 뒤로 200).
- 스플래시 app Root.kt 196 · 250–252 · 265–267 · 452–468, MainActivity.kt 41 · 50–54(installSplashScreen · 처음 만들 때만),
  res values/themes.xml 4–12(시스템 스플래시 바탕만 · 아이콘 splash_blank · splash_bg #F9F9F9 = 창 바탕도 같은 값), values-night/themes.xml 3–6(#111111),
  core/effects liquid/Moments.kt 54–62(SPLASH 1600 · CROSSFADE 350 · SAVE · SOLVE · LINK 900 · REDUCED_FADE 150),
  core/ui Fx.kt 87(live = 큰 연출 && 동작 줄이기 아님), core/brand InkDropScene.kt 145–162(동작 줄이기면 장면 없이 끝).
- 효과 자리 · 바탕: Editor.kt 589 · 629–636(저장 물결 — 위 막대 색 밝기 < .5면 어두운 렌더링), LibraryLists.kt 269–283(밀랍 봉인 paper = 화면 바탕 · 「열기」),
  LibraryLists.kt 354–356(검은 태양 dark = fx.dark), NodesScreen.kt 194 · 498–505(연결 은 줄 dark = fx.dark) · 731–732(연결 안내),
  Solved.kt 32–78(금 리본 띠 220dp · 1800 + 350 · SolveMoment dark = true 고정), PageDetailScreen.kt 300–308 · 525(사건 보관 → 띠 · 알림 Short),
  stage/Lq3Frame.kt 82 · 142(3D 무대 바탕 uBg = #111111 고정), LiquidNav.kt 140–150(물결 · 수은 막 dark = fx.dark), liquid/Transitions.kt 38–46(960/700 · 760/570),
  Home.kt 261 · 448(녹는 전환 · 무대), stage/StageLadder.kt 19–24(커버 실측 0.67 → 60fps · 1.34 → 약 40 · 2.0 → 19).
- 화면 글: Library.kt 184–185 · 508–525, Archive.kt 89 · 107–109 · 159–170, Manuscript.kt 131 · 216 · 245–248, Dialogs.kt 130–158 · 259 · 301,
  WikiListScreen.kt 121 · 126–162, HomeArrange.kt 156–159 · 172 · 199 · 257, LibraryLists.kt 306, AppCopy.kt 51(보관 / 몰입 용어 「종결」).
"""
import json
import random

from base import ic, phone, IC
from v4_kit import pill, toast, field, art, num
import dm

PREFIX = "vd-m-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    _FB = _H.FB
    _HUE0 = _H._hue_of("#8FB2F2")
    _MARKL = _m["gl"].TOK["markL"]

IC.setdefault("vdm_drag", '<circle cx="9" cy="6" r="1.2"/><circle cx="15" cy="6" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="18" r="1.2"/><circle cx="15" cy="18" r="1.2"/>')
IC.setdefault("vdm_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vdm_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vdm_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("vdm_dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("vdm_del", '<path d="M5 7h14M9 7V5h6v2M7 7l1 13h8l1-13M10 11v6M14 11v6"/>')
IC.setdefault("vdm_err", '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16v.4"/>')
IC.setdefault("vdm_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')

# ── 이징(앱 CvMotion · 효과 Ease.SP) ──
EZ = {"std": ("표준", (.2, 0, 0, 1), "0.2, 0, 0, 1"),
      "emd": ("강조 감속", (.05, .7, .1, 1), "0.05, 0.7, 0.1, 1"),
      "ema": ("강조 가속", (.3, 0, .8, .15), "0.3, 0, 0.8, 0.15"),
      "sp": ("대칭", (.4, 0, .2, 1), "0.4, 0, 0.2, 1"),
      "lin": ("선형", None, "")}


def ease(e, x):
    """CSS cubic-bezier 값(멈춘 그림 · 끌기 계산용, JS와 같은 곡선)."""
    x = min(1.0, max(0.0, x))
    p = EZ[e][1]
    if p is None:
        return x
    x1, y1, x2, y2 = p
    lo, hi = 0.0, 1.0
    for _ in range(40):
        t = (lo + hi) / 2
        bx = 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t * t * x2 + t ** 3
        if bx < x:
            lo = t
        else:
            hi = t
    t = (lo + hi) / 2
    return 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t * t * y2 + t ** 3


# ── 트랙: 휴대폰 안 요소에 Web Animations. 같은 값으로 사양 표를 만든다 ──
TR = {}


def S(sel, kf, t=0, d=300, e="emd", f="", lab=None):
    """sel = 휴대폰 안 선택자, kf = 키프레임, t = 시작 ms, d = 길이 ms, e = 이징, f = 동작 줄이기('in' 나타남 · 'out' 사라짐 · '' 즉시)."""
    return {"s": sel, "k": kf, "t": t, "d": d, "e": e, "f": f, "lab": lab}


PN = {"transform": "위치 · 크기", "opacity": "투명도", "clipPath": "드러냄(클립)", "height": "높이", "boxShadow": "그림자 · 테",
      "borderColor": "테 색", "color": "글 색", "backgroundColor": "면 색"}


def spec_table(steps):
    rows = []
    for s in steps:
        if not s.get("lab"):
            continue
        nm, _, bz = EZ[s["e"]]
        props = sorted({k for kf in s["k"] for k in kf if k != "offset"})
        rows.append(f'<tr><td>{s["lab"]}</td><td class="ms">{s["t"]}–{s["t"] + s["d"]}</td><td>{" · ".join(PN.get(p, p) for p in props)}</td>'
                    f'<td>{nm}{f" <code>{bz}</code>" if bz else ""}</td></tr>')
    return '<table class="vd-m-tb"><tr><th>무엇이</th><th>ms</th><th>속성</th><th>이징</th></tr>' + "".join(rows) + "</table>"


def ctl(fid, runs, rm, compose, tables=(), note=""):
    """캡션 아래 조작: 다시(트랙 단추) · 동작 줄이기 · 시간 끌기 · 사양 표 · Compose 한 줄."""
    b = "".join(f'<button type="button" data-vdm-run="{k}"{" class=\"main\"" if i == 0 else ""}>{n}</button>' for i, (k, n) in enumerate(runs))
    b += '<button type="button" data-vdm-rm aria-pressed="false">동작 줄이기</button>'
    tb = "".join(f'<p class="vd-m-tt">{title}</p>' + spec_table(TR[fid][name]) for name, title in tables)
    nt = f'<p class="vd-m-nt">{note}</p>' if note else ""
    return (f'<div class="vd-m-ctl">{b}</div>'
            '<label class="vd-m-scr"><span>시간 끌기</span><input type="range" min="0" max="1000" step="1" value="0" data-vdm-scrub><output>0ms</output></label>'
            f'<p class="vd-m-rmn"><b>동작 줄이기</b> {rm}</p>{tb}<p class="vd-m-cp">Compose: <code>{compose}</code></p>{nt}')


def fig(fid, body, label, sub, controls, dark=False, auto="", kind="vdm", cls=""):
    f = phone(body, "ink", dark, cls=f"v4 v4g-ink vd-m{(' ' + cls) if cls else ''}", label=label, sub=sub)
    f = f.replace('<figure class="pf ', f'<figure data-{kind}="{fid}" data-auto="{auto}" class="pf ', 1)
    return f.replace("</figcaption>", controls + "</figcaption>", 1)


# ── 붓질 띠(남청 단색 — 가장자리만 거칠게, 오른쪽 끝은 붓이 마르며 가늘어짐) ──
def brush_path(w=252, h=54, seed=11):
    rnd = random.Random(seed)
    n = 42
    top, bot = [], []
    for i in range(n + 1):
        x = w * i / n
        tp = max(0.0, (x - (w - 30)) / 30)
        top.append((x, 3.2 + tp * 13 + rnd.uniform(-1.3, 1.3)))
        bot.append((x, h - 3.2 - tp * 11 + rnd.uniform(-1.5, 1.5)))
    d = f"M1.5 {top[0][1] + 3:.1f}" + "".join(f"L{x:.1f} {y:.1f}" for x, y in top) + "".join(f"L{x:.1f} {y:.1f}" for x, y in reversed(bot)) + "z"
    return d


BRUSH = brush_path()
BRUSH_SM = brush_path(260, 40, seed=5)


def brush_svg(cls, w=252, h=54, d=BRUSH):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/></svg>'


# ═════════════════════════ CSS ═════════════════════════
CSS = r"""
/* ═════ 4판 변형 D · 모션 (vd-m-) ═════ */
/* D 값 — 밝게가 주. 휴대폰(.ph.lt / .ph.dk) 또는 안쪽 화면(.vd-m-L / .vd-m-D)에 건다 */
.pf.vd-m .ph.lt,.vd-m-L{--d-bg:#F4F1EA;--d-pp:#FCFCFC;--d-ln:rgba(0,0,0,.12);--d-ln2:rgba(0,0,0,.30);--d-t1:#202020;--d-t2:#646464;--d-t3:#6b6b6b;
  --d-bar:#283152;--d-bart:#EEEEEE;--d-bars:#B9C3E0;--d-gold:#76685A;--d-cur:#ECEEF7;--d-curb:#3A4A8C;--d-dim:rgba(32,32,32,.32);
  --d-sh:0 10px 24px rgba(32,32,32,.16);--d-acc:#4B3AA6;--d-err:#B3261E;--d-sl:#202020}
.pf.vd-m .ph.dk,.vd-m-D{--d-bg:#111111;--d-pp:#1a1a1a;--d-ln:rgba(255,255,255,.12);--d-ln2:rgba(255,255,255,.28);--d-t1:#eeeeee;--d-t2:#b4b4b4;--d-t3:#9a9a9a;
  --d-bar:#1E2640;--d-bart:#EEEEEE;--d-bars:#A9B4D6;--d-gold:#C2AE98;--d-cur:#283152;--d-curb:#8FB2F2;--d-dim:rgba(0,0,0,.6);
  --d-sh:0 14px 30px rgba(0,0,0,.55);--d-acc:#C4B8F4;--d-err:#F2B8B5;--d-sl:#ffffff}
.pf.vd-m .ph.dk{background:#111111!important}
.pf.vd-m .ph .sbar{color:#EEEEEE}
.pf.vd-m.vd-m-nobar .ph.lt .sbar{color:#3a3a3a}
.pf.vd-m .ph.lt .v4-v,.vd-m-L.v4-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-pn:#FCFCFC;--v4-solid:#FCFCFC;--v4-in:#FCFCFC;--v4-row:#FCFCFC;
  --v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.30);--v4-gold:#76685A;--v4-danger:#B3261E}
.pf.vd-m .ph.dk .v4-v{--v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-in:#1a1a1a;--v4-row:#1a1a1a;--v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(255,255,255,.28)}
.vd-m .ph{user-select:none;-webkit-user-select:none}
.vd-m .scr{background:transparent}
.vd-m-s{position:absolute;inset:0;background:var(--d-bg);font-family:var(--fs);color:var(--d-t1);font-size:11px;line-height:1.45;overflow:hidden}
.vd-m-s button{font:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer}
.vd-m [data-vdm-go],.vd-m [data-vdx-go],.vd-m [data-vdp]{cursor:pointer}
.vd-m-bd{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}

/* 위 막대 = 남청 띠 전체 폭(상태 막대까지 덮음) · 2단 머리 */
.vd-m-top{position:absolute;left:0;right:0;top:0;height:74px;padding:24px 4px 0;box-sizing:border-box;display:flex;align-items:center;background:var(--d-bar);color:var(--d-bart);z-index:3}
.vd-m-top .ld,.vd-m-top .ib{width:38px;height:38px;display:grid;place-items:center;flex:none;color:var(--d-bart);border-radius:0}
.vd-m-top .tt{flex:1;min-width:0;line-height:1.2;padding-left:6px}
.vd-m-top .tt small{display:block;font:400 9px/1.3 var(--fsr);color:var(--d-bars);letter-spacing:.04em}
.vd-m-top .tt b{display:block;font:400 15px/1.3 var(--fsr);color:var(--d-bart);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-m-top .sv{font-size:9.5px;color:var(--d-bars);padding:0 8px;flex:none;position:relative}
.vd-m-top .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}

/* 종이 · 행 · 카드 */
.vd-m-pp{position:relative;background:var(--d-pp);border:1px solid var(--d-ln);box-sizing:border-box}
.vd-m-row{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 8px 4px 12px;background:var(--d-pp);border-bottom:1px solid var(--d-ln);box-sizing:border-box;font-size:11.5px;overflow:hidden}
.vd-m-row:last-child{border-bottom:0}
.vd-m-row .ico{width:20px;display:grid;place-items:center;color:var(--d-t2);flex:none}
.vd-m-row .tx{flex:1;min-width:0}
.vd-m-row .tx b{display:block;font:400 13px/1.3 var(--fsr);color:var(--d-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-m-row .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--d-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-m-row .end{font-size:9.5px;color:var(--d-t2);flex:none}
.vd-m-row .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--d-t2);flex:none}
.vd-m-row.cur{background:var(--d-cur);box-shadow:inset 3px 0 0 var(--d-curb)}
.vd-m-sl{position:absolute;inset:0;background:var(--d-sl);opacity:0;pointer-events:none;z-index:1}
.vd-m-lk{color:var(--d-acc);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vd-m-cap{padding:10px 14px 6px;font-size:11px;color:var(--d-t2);line-height:1.5}
.vd-m-cnt{display:flex;align-items:baseline;gap:6px;padding:10px 16px 8px;font-size:10px;color:var(--d-t2)}
.vd-m-cnt .v4-num{font-size:26px;margin-right:8px}
.vd-m-sec{padding:4px 16px 6px;font:400 15px/1.3 var(--fsr);color:var(--d-t1)}
.vd-m-shelf{display:flex;gap:11px;padding:4px 13px 0}
.vd-m-bk{width:80px;flex:none}
.vd-m-bk .cv{display:block;border:1px solid var(--d-ln2);line-height:0}
.vd-m-bk b{display:block;font-weight:400;font-size:11px;line-height:1.3;margin-top:5px}
.vd-m-bk i{display:block;font-style:normal;font-size:9px;color:var(--d-t2);margin-top:1px}
.vd-m-fab{position:absolute;right:13px;bottom:16px;z-index:3}
.v4-v .v4-pill.vd-m-fab>span{height:42px;padding:0 24px}
.vd-m .v4-v .v4-pill.off{opacity:.38}

/* 덮개 · 시트 · 확인 창 · 메뉴 · 알림(처음엔 숨김) */
.vd-m-dim{position:absolute;inset:0;background:var(--d-dim);z-index:4;opacity:0;pointer-events:none}
.vd-m-sheet{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--d-pp);border-top:1px solid var(--d-ln2);padding:8px 16px 16px;transform:translateY(105%);box-shadow:var(--d-sh)}
.vd-m-sheet .hdl{display:block;width:32px;height:3px;background:var(--d-ln2);margin:0 auto 10px}
.vd-m-sheet .vd-m-h2 small{display:block;font:400 9px/1.3 var(--fsr);color:var(--d-t3);letter-spacing:.04em}
.vd-m-sheet .vd-m-h2 b{display:block;font:400 17px/1.35 var(--fsr);margin-bottom:12px}
.vd-m-sheet .acts{display:flex;gap:8px;margin-top:16px}.vd-m-sheet .acts>.v4-pill{flex:1}.vd-m-sheet .acts>.v4-pill>span{width:100%;box-sizing:border-box}
.vd-m-dlg{position:absolute;left:20px;right:20px;top:200px;z-index:5;background:var(--d-pp);border:1px solid var(--d-ln2);box-shadow:var(--d-sh);opacity:0;pointer-events:none}
.vd-m-dlg .hd{position:relative;margin:14px 14px 0 0;min-height:40px;padding:8px 22px 8px 14px;box-sizing:border-box;font:400 15px/1.45 var(--fsr);color:#EEEEEE}
.vd-m-dlg .hd .bnd{position:absolute;inset:0;width:100%;height:100%;fill:var(--d-bar)}
.vd-m-dlg .hd span{position:relative}
.vd-m-dlg .hd .vd-m-clp{position:absolute;inset:0;clip-path:inset(0 100% 0 0)}
.vd-m-dlg p{margin:12px 14px 0;font-size:11px;line-height:1.6;color:var(--d-t2)}
.vd-m-dlg .acts{display:flex;justify-content:flex-end;gap:8px;padding:16px 14px 14px}
.vd-m-dlg .v4-pill.dg>span{color:var(--d-err)}
.vd-m-menu{position:absolute;right:14px;top:150px;width:158px;z-index:6;background:var(--d-pp);border:1px solid var(--d-ln2);box-shadow:var(--d-sh);opacity:0;transform-origin:100% 0;padding:4px 0}
.vd-m-menu .r{position:relative;height:38px;display:flex;align-items:center;gap:10px;padding:0 12px;font-size:11.5px;overflow:hidden}
.vd-m-toast{opacity:0;pointer-events:none}
.vd-m-toast .rl{transform-origin:50% 50%}
.vd-m-toast.err b{color:var(--d-err);display:flex;align-items:center;gap:6px}
.vd-m .v4-toast{box-shadow:0 0 0 0 transparent}

/* 서재 · 개요 */
.vd-m-ovh{display:flex;gap:10px;padding:12px 14px 10px}
.vd-m-ovh .cv{width:88px;height:50px;flex:none;line-height:0;border:1px solid var(--d-ln2);overflow:hidden}
.vd-m-ovh b{display:block;font:400 16px/1.25 var(--fsr)}
.vd-m-ovh span{display:block;font-size:10px;color:var(--d-t2);margin-top:2px}
.vd-m-cont{margin:0 12px 10px;padding:9px 12px 10px;overflow:hidden}
.vd-m-cont small{display:block;font-size:9.5px;color:var(--d-t2);margin-bottom:3px}
.vd-m-cont div{font:400 11.5px/1.55 var(--fsr)}
.vd-m-cont div b{font:600 9.5px var(--fs);margin-right:5px;color:var(--d-t2)}
.vd-m-list{margin:0 12px}

/* 위키 목록 · 칩 · 카드 · 문서 */
.vd-m-srch{display:flex;align-items:center;gap:8px;height:38px;margin:10px 12px 0;padding:0 12px;border:1px solid var(--d-ln2);background:var(--d-pp);color:var(--d-t2);font-size:11px;box-sizing:border-box}
.vd-m-chips{position:relative;display:flex;gap:6px;padding:8px 12px 10px;overflow:hidden}
.vd-m-chip{position:relative;height:38px;display:flex;align-items:center;gap:4px;padding:0 12px;border:1px solid var(--d-ln2);background:var(--d-pp);font-size:11px;color:var(--d-t2);white-space:nowrap;flex:none;box-sizing:border-box}
.vd-m-chip .rg{position:absolute;inset:-1px;box-shadow:inset 0 0 0 1px var(--d-gold);opacity:0;pointer-events:none}
.vd-m-chip.on{color:var(--d-t1)}.vd-m-chip.on .rg{opacity:1}
.vd-m-cards{position:relative;margin:0 12px;height:290px}
.vd-m-card{position:absolute;left:0;top:0;width:134px;height:84px;background:var(--d-pp);border:1px solid var(--d-ln);color:var(--d-t1);padding:8px 9px 9px;box-sizing:border-box;overflow:hidden}
.vd-m-card small{display:flex;align-items:center;gap:4px;font-size:9px;color:var(--d-t2)}
.vd-m-card b{display:block;font:400 13px/1.3 var(--fsr);margin:3px 0 2px}
.vd-m-card span{display:block;font-size:9.5px;line-height:1.45;color:var(--d-t2)}
.vd-m-emp{position:absolute;left:0;right:0;top:40px;text-align:center;color:var(--d-t2);font-size:11px;line-height:1.6;padding:0 18px;opacity:0}
.vd-m-emp b{display:block;font:400 16px/1.35 var(--fsr);color:var(--d-t1);margin-bottom:6px}
.vd-m-fl{position:relative;display:inline-grid}.vd-m-fl>span{grid-area:1/1;white-space:nowrap}
.vd-m-doc{position:absolute;left:10px;right:10px;top:84px;bottom:0;background:var(--d-pp);border:1px solid var(--d-ln);border-bottom:0;overflow:hidden}
.vd-m-doc .dh{display:flex;gap:10px;align-items:flex-start;padding:12px 12px 10px}
.vd-m-doc .dh .pt{width:44px;height:44px;flex:none;border:1px solid var(--d-ln2);line-height:0;overflow:hidden}
.vd-m-doc .dh b{display:block;font:400 17px/1.25 var(--fsr)}
.vd-m-doc .dh span{display:block;font-size:10px;color:var(--d-t2);margin-top:2px}
.vd-m-ib{display:grid;grid-template-columns:62px 1fr;gap:5px 8px;font-size:11px;margin:0 12px;padding:8px 0 10px 10px;border-left:1px solid #A08F7C}
.vd-m-ib i{font-style:normal;color:var(--d-t2)}
.vd-m-doc p{margin:10px 12px 0;font:400 11.5px/1.7 var(--fsr)}

/* 고름(문서 노드) */
.vd-m-pk{position:absolute;left:0;right:0;bottom:0;top:146px;z-index:5;background:var(--d-pp);border-top:1px solid var(--d-ln2);padding:8px 14px 12px;box-sizing:border-box}
.vd-m-pk .hd2{display:flex;align-items:center;margin-bottom:2px}
.vd-m-pk .hd2 b{flex:1;font:400 17px/1.35 var(--fsr)}
.vd-m-txb{height:38px;padding:0 8px;display:flex;align-items:center;font-size:11.5px;color:var(--d-t1)}
.vd-m-gh{font:600 9.5px var(--fs);color:var(--d-t2);padding:8px 2px 3px;letter-spacing:.04em}
.vd-m-pr{position:relative;display:flex;align-items:center;gap:10px;height:46px;padding:0 8px 0 6px;box-sizing:border-box}
.vd-m-pr .ico{width:20px;color:var(--d-t2);display:grid;place-items:center}
.vd-m-pr .tx{flex:1;min-width:0;font-size:11.5px}.vd-m-pr .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--d-t2)}
.vd-m-pr .fr{position:absolute;inset:2px 0;box-shadow:inset 0 0 0 1px var(--d-gold);opacity:0;pointer-events:none}
.vd-m-pr .ck{position:relative;width:18px;height:18px;border:1.3px solid var(--d-t2);flex:none;box-sizing:border-box}
.vd-m-pr .ck i{position:absolute;inset:-1.3px;background:var(--d-gold);opacity:0;display:grid;place-items:center;color:var(--d-pp)}
.vd-m-pkf{display:flex;justify-content:space-between;align-items:center;margin-top:8px}

/* 원고 장 목록 · 편집 */
.vd-m-chl{position:absolute;left:10px;right:10px;top:86px}
.vd-m-cr{position:relative;height:56px;display:flex;align-items:center;gap:6px;padding:0 0 0 12px;border-top:1px solid var(--d-ln);overflow:hidden;box-sizing:border-box;background:var(--d-pp)}
.vd-m-cr:first-child{border-top:0}
.vd-m-cr .tx{flex:1;min-width:0}
.vd-m-cr .tx b{display:block;font:400 13px/1.3 var(--fsr)}
.vd-m-cr .tx span{display:block;font-size:9.5px;color:var(--d-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-m-cr .mo{position:relative;width:38px;height:38px;display:grid;place-items:center;color:var(--d-t2);flex:none;overflow:hidden}
.vd-m-ed{padding:12px 14px 0}
.vd-m-blk{background:var(--d-pp);border:1px solid var(--d-ln);padding:8px 11px;margin-bottom:8px;font:400 11.5px/1.6 var(--fsr)}
.vd-m-blk b{display:block;font:600 9.5px var(--fs);color:var(--d-t2);margin-bottom:1px}

/* 사무소 정리(끌기) */
.vd-m-gd{padding:10px 16px 0;margin:0;font-size:11px;color:var(--d-t2);line-height:1.5}
.vd-m-arr{position:absolute;left:12px;right:12px;top:122px}
.vd-m-ar{position:absolute;left:0;right:0;top:0;height:57px;display:flex;align-items:center;gap:8px;padding-right:4px;background:var(--d-pp);border:1px solid var(--d-ln);box-sizing:border-box}
.vd-m-ar .gr{width:40px;height:57px;display:grid;place-items:center;color:var(--d-t2);flex:none}
.vd-m-ar .cv{width:32px;height:43px;flex:none;line-height:0;border:1px solid var(--d-ln2);overflow:hidden}
.vd-m-ar .tx{flex:1;min-width:0}.vd-m-ar .tx b{display:block;font:400 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-m-ar .tx span{display:block;font-size:9.5px;color:var(--d-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-m-ar .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--d-t2);flex:none}
.vd-m-endc{position:absolute;left:0;right:0;height:44px;display:flex;align-items:center;gap:8px;padding:0 13px;border:1px dashed var(--d-ln2);color:var(--d-t3);font-size:11px;box-sizing:border-box}

/* 겹침 · 뒤로 */
.vd-m-ly{position:absolute;inset:0}
.vd-m-ly.B{transform:translateX(100%);box-shadow:-10px 0 22px rgba(32,32,32,.14)}

/* 추리 보드 */
.vd-m-board{position:absolute;left:0;right:0;top:74px;bottom:0;background:var(--d-bg)}
.vd-m-node{position:absolute;width:104px;background:var(--d-pp);border:1px solid var(--d-ln2);color:var(--d-t1)}
.vd-m-node .hd{font:400 11.5px/1.3 var(--fsr);padding:6px 8px 2px}
.vd-m-node .bd{padding:0 8px 7px;font-size:9.5px;color:var(--d-t2)}
.vd-m-node.sel{box-shadow:0 0 0 1px var(--d-gold)}
.vd-m-lg{position:absolute;left:10px;right:10px;top:82px;z-index:3;display:flex;align-items:center;gap:6px;padding:4px 4px 4px 12px;background:var(--d-pp);border:1px solid var(--d-acc);font-size:11px}
.vd-m-lg b{flex:1;font-weight:400}

/* 기밀 서고 */
.vd-m-lock{position:absolute;left:0;right:0;top:100px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px;gap:8px}
.vd-m-sealw{width:139px;height:139px;position:relative}
.vd-m-sealw canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.vd-m-sealw canvas.on{opacity:1}
.vd-m-sealw .fb{position:absolute;inset:26px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#a33242,#6d1520);opacity:.9}
.vd-m-sealw canvas.on+.fb{display:none}
.vd-m-lock b{font:400 16px/1.35 var(--fsr)}
.vd-m-lock p{margin:0;font-size:11px;line-height:1.6;color:var(--d-t2)}
.vd-m-vl{position:absolute;left:10px;right:10px;top:86px}
.vd-m-vl .nt{display:flex;align-items:flex-start;gap:6px;font-size:10px;color:var(--d-t2);padding:0 2px 8px;line-height:1.5}

/* 효과 무대 공통 */
.vd-m .lqt{position:absolute;inset:0}
.vd-m .lqt.vd-m-off{display:none}
.vd-m-hm .lqst{position:absolute;left:0;right:0;top:0;height:420px}
.vd-m-hm .hmplus{display:none}
.vd-m-hui{position:absolute;left:0;right:0;bottom:0;padding:0 18px 18px;opacity:var(--uio,1);z-index:2}
.vd-m-hui b{display:block;font:400 19px/1.3 var(--fsr);color:#eeeeee}
.vd-m-hui span{display:block;font-size:10.5px;color:#b4b4b4;margin-top:3px}
.vd-m-hui .vd-m-hrow{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.vd-m-hui .ar{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.vd-m-hui .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
.vd-m-dots{display:flex;justify-content:center;align-items:center;gap:8px;margin-top:10px}
.vd-m-dots i{width:6px;height:6px;border-radius:50%;background:rgba(238,238,238,.35)}
.vd-m-dots i.on{width:9px;height:9px;background:none;box-shadow:inset 0 0 0 1.3px #C2AE98}
.vd-m-htop{position:absolute;left:0;right:0;top:24px;height:50px;display:flex;justify-content:space-between;align-items:center;padding:0 4px;z-index:3;color:#eeeeee;opacity:var(--uio,1)}
.vd-m-htop span{width:38px;height:38px;display:grid;place-items:center}
.vd-m-frm{position:absolute;left:66px;top:96px;width:168px;height:224px}
.vd-m-frm .bk{position:absolute;inset:0;transform:translate(6px,-6px);border:1px solid rgba(238,238,238,.16)}
.vd-m-frm .fr{position:absolute;inset:0;border:1px solid rgba(238,238,238,.4);padding:9px;box-sizing:border-box;background:rgba(255,255,255,.03)}
.vd-m-frm .fr span{display:block;width:100%;height:100%;line-height:0;overflow:hidden}
.vd-m-band{position:absolute;left:0;right:0;top:206px;height:174px;z-index:6;opacity:0;pointer-events:none;background:#111111}
.vd-m-band .st6{position:absolute;inset:0}
.vd-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.vd-m-band .st6.lqon canvas{opacity:1}
.vd-m-band .st6 .fbr{position:absolute;inset:0;display:grid;place-items:center}
.vd-m-band .st6.lqon .fbr{opacity:0}
.vd-m[data-gnd=paper] .vd-m-band{background:#FCFCFC}
.vd-m .lqm6{position:absolute;pointer-events:none}
.vd-m .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%}
.vd-m .lqm6 [data-a]{position:absolute}
.vd-m-svline{position:absolute;height:1px;background:#A08F7C}
.vd-m .lqon .vd-m-svline{background:transparent}
.vd-m[data-gnd=paper] .vd-m-top.sv-host{background:#FCFCFC;color:#202020;border-bottom:1px solid rgba(0,0,0,.12)}
.vd-m[data-gnd=paper] .vd-m-top.sv-host .tt b{color:#202020}.vd-m[data-gnd=paper] .vd-m-top.sv-host .tt small,.vd-m[data-gnd=paper] .vd-m-top.sv-host .sv{color:#646464}
.vd-m[data-gnd=paper] .ph .sbar{color:#3a3a3a}

/* 스플래시 */
.vd-m-sp{position:absolute;inset:0;overflow:hidden}
.vd-m-sp .home{position:absolute;inset:0;opacity:0;background:#111111}
.vd-m-sp .fg{position:absolute;inset:0;background:var(--d-bg)}
.vd-m-sp .sys{position:absolute;inset:0;background:#F9F9F9}
.vd-m-sp.dk .sys{background:#111111}
.vd-m-sp .bnd{position:absolute;left:24px;top:282px;width:252px;height:54px;fill:#283152;clip-path:inset(0 100% 0 0)}
.vd-m-sp.dk .bnd{fill:#1E2640}
.vd-m-sp .wd{position:absolute;left:24px;width:236px;top:290px;text-align:center;font:400 30px/38px var(--fsr);letter-spacing:.04em;color:#F4F1EA;opacity:0}
.vd-m-sp.dk .wd{color:#EEEEEE}
.vd-m-stills{display:flex;flex-wrap:wrap;gap:10px 8px;margin:6px 0 14px}
.vd-m-stills .st{width:102px;font-size:11px;line-height:1.4;color:var(--ink2)}
.vd-m-stills .st b{display:block;color:var(--ink);font-weight:600}
.vd-m-stills .pf{zoom:.34}
.vd-m-stills .pf .ph{box-shadow:0 0 0 2px var(--ln)}

/* 캡션 조작 */
figure.pf.vd-m figcaption > span b,figure.pf.vd-x figcaption > span b{display:inline;font-weight:600}
.vd-m-ctl{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.vd-m-ctl button,.vd-m-ref button{font:inherit;font-size:11.5px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:13px;padding:3px 11px;cursor:pointer}
.vd-m-ctl button.main{border-color:var(--ink)}
.vd-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.vd-m-scr{display:flex;align-items:center;gap:8px;margin:8px 0 2px;font-size:11.5px;color:var(--ink2)}
.vd-m-scr input{flex:1;min-width:0;accent-color:var(--ink)}
.vd-m-scr output{width:52px;text-align:right;font-variant-numeric:tabular-nums;color:var(--ink)}
.vd-m-rmn,.vd-m-cp,.vd-m-nt,.vd-m-tt{font-size:11.5px;color:var(--ink2);margin:6px 0 0;line-height:1.55}
.vd-m-tt{color:var(--ink);font-weight:600;margin-top:10px}
.vd-m-rmn b{color:var(--ink)}
table.vd-m-tb{border-collapse:collapse;width:100%;font-size:11px;margin-top:4px}
table.vd-m-tb td,table.vd-m-tb th{border-top:1px solid var(--hl);padding:3px 5px;text-align:left;vertical-align:top}
table.vd-m-tb th{color:var(--ink2);font-weight:600}
table.vd-m-tb td.ms{white-space:nowrap;font-variant-numeric:tabular-nums}
.pf.vd-m figcaption{max-width:300px}
.vd-m-ref{font-size:12.5px;line-height:1.7;max-width:1000px}
.vd-m-ref ul{margin:4px 0 0;padding-left:18px}
.vd-m-ref h3{font-size:14px;margin:18px 0 4px}
table.vd-m-tk{border-collapse:collapse;font-size:12px;width:100%;max-width:1120px;margin:10px 0}
table.vd-m-tk td,table.vd-m-tk th{border-top:1px solid var(--hl);padding:5px 7px;text-align:left;vertical-align:top}
table.vd-m-tk th{font-size:11.5px;color:var(--ink2);font-weight:600}
table.vd-m-tk code{font-size:11px}
.vd-m-say{font-size:11px;color:var(--ink2);margin:4px 0 0;min-height:1.4em}
"""


# ═════════════════════════ 화면 조각 ═════════════════════════
def scr(inner, cls=""):
    return f'<div class="v4-v v4-s vd-m-s{(" " + cls) if cls else ""}">{inner}</div>'


def vtop(title, small="", lead="menu", right=(), status="", lead_attrs="", cls="", after=""):
    ld = f'<span class="ld" {lead_attrs}>{ic(lead, 18, 1.5)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    st = f'<span class="sv">{status}</span>' if status else ""
    rt = "".join(f'<span class="ib">{ic(r, 18, 1.5)}</span>' for r in right)
    return f'<div class="vd-m-top{(" " + cls) if cls else ""}">{ld}<span class="tt">{sm}<b>{title}</b></span>{st}{rt}{after}</div>'


def sl():
    return '<i class="vd-m-sl"></i>'


def ppill(label, kind="", icon=None, cls="", attrs=""):
    """눌림 층(sl)을 넣은 알약."""
    return pill(label, kind, icon=icon, cls=cls, attrs=attrs).replace("<span>", f'<span>{sl()}', 1)


def library(extra=""):
    books = [("은빛 궁전의 밤", "palace", "오늘 9:12"), ("왕립 감찰원 기록", "archive", "어제 21:40"), ("동쪽 회랑의 편지", "letters", "12월 14일")]
    bk = "".join(f'<div class="vd-m-bk"><span class="cv">{art(k, 78, 104)}</span><b>{t}</b><i>{d}</i></div>' for t, k, d in books)
    return scr(vtop("서재", "CIVILIGHT", "menu", ("v4_fopen",))
               + f'<div class="vd-m-bd"><div class="vd-m-cnt">진행 중 {num(3)}보관 {num(1)}</div>'
               + f'<div class="vd-m-sec">진행 중</div><div class="vd-m-shelf">{bk}</div></div>' + extra)


def overview(extra="", lead="back", lead_attrs="", press=False):
    p = ' data-vdp' if press else ""
    rows = [("원고", "장 6", "quill"), ("위키", "문서 9", "wiki"), ("추리 보드", "카드 6", "nodes")]
    rw = "".join(f'<div class="vd-m-row p{i + 1}"{p}>{sl()}<span class="ico">{ic(k, 17, 1.5)}</span><span class="tx"><b>{t}</b></span><span class="end">{s}</span><span class="ico">{ic("chevr", 15, 1.5)}</span></div>'
                 for i, (t, s, k) in enumerate(rows))
    return scr(vtop("은빛 궁전의 밤", "개요", lead, ("more",), "저장됨", lead_attrs=lead_attrs)
               + '<div class="vd-m-bd"><div class="vd-m-ovh"><span class="cv">' + art("palace", 88, 50) + '</span>'
               + '<span style="flex:1;min-width:0"><b>은빛 궁전의 밤</b><span>연회 다음 날 아침, 은 식기 넷이 사라졌다.</span></span></div>'
               + f'<div class="vd-m-pp vd-m-cont pc"{p}>{sl()}<small>이어 쓰기 · 2장 · 사라진 은 식기</small><div><b>리안</b>자물쇠는 처음부터 잠겨 있었군요.</div></div>'
               + f'<div class="vd-m-pp vd-m-list">{rw}</div></div>' + extra)


# ═════════════════════════ ① 스플래시 ═════════════════════════
# 시간표(ms) — 한 곳에서 정하고 트랙 · 멈춘 그림 · 표가 같이 쓴다
SP_SYS, SP_BAND, SP_STAMP, SP_REL, SP_FADE, SP_END = (0, 100), (100, 300), (400, 90), (490, 150), (1250, 350), 1600


def sp_state(t, dark=False):
    """t ms에서의 스플래시 상태(멈춘 그림용) — JS 트랙과 같은 곡선."""
    sys_o = 1 - ease("lin", (t - SP_SYS[0]) / SP_SYS[1])
    clip = 100 * (1 - ease("emd", (t - SP_BAND[0]) / SP_BAND[1]))
    if t < SP_STAMP[0]:
        wo, ws = 0.0, 1.05
    elif t < SP_REL[0]:
        p = ease("std", (t - SP_STAMP[0]) / SP_STAMP[1])
        wo, ws = p, 1.05 + (0.97 - 1.05) * p
    else:
        p = ease("std", (t - SP_REL[0]) / SP_REL[1])
        wo, ws = 1.0, 0.97 + 0.03 * p
    fo = 1 - ease("lin", (t - SP_FADE[0]) / SP_FADE[1])
    return sys_o, clip, wo, ws, fo, 1 - fo


def home_still():
    return (f'<div class="vd-m-htop"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
            f'<div class="vd-m-frm"><i class="bk"></i><div class="fr"><span>{art("palace", 148, 204)}</span></div></div>'
            f'<div class="vd-m-hui"><b>은빛 궁전의 밤</b><span>연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘 9:12</span>'
            f'<div class="vd-m-hrow"><span class="ar">{ic("chev", 18, 1.8, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book")}'
            f'<span class="ar">{ic("chevr", 18, 1.8)}</span></div><div class="vd-m-dots"><i class="on"></i><i></i><i></i><i></i></div></div>')


def splash_markup(dark=False, t=None):
    """t가 있으면 그 순간의 멈춘 그림(인라인 값), 없으면 트랙이 움직이는 처음 상태."""
    st = {"sys": "", "bnd": "", "wd": "", "fg": "", "home": ""}
    if t is not None:
        so, cp, wo, ws, fo, ho = sp_state(t, dark)
        st = {"sys": f' style="opacity:{so:.3f}"', "bnd": f' style="clip-path:inset(0 {cp:.2f}% 0 0)"',
              "wd": f' style="opacity:{wo:.3f};transform:scale({ws:.4f})"', "fg": f' style="opacity:{fo:.3f}"', "home": f' style="opacity:{ho:.3f}"'}
    band = brush_svg("bnd").replace('class="bnd"', f'class="bnd"{st["bnd"]}', 1)
    return (f'<div class="vd-m-sp{" dk" if dark else ""}"><div class="home"{st["home"]}>{scr(home_still(), "vd-m-D")}</div>'
            f'<div class="fg"{st["fg"]}><div class="sys"{st["sys"]}></div>{band}<div class="wd"{st["wd"]}>Civilight</div></div></div>')


def splash_track():
    return [
        S(".sys", [{"opacity": 1}, {"opacity": 0}], SP_SYS[0], SP_SYS[1], "lin", "out", lab="0 · 시스템 스플래시(밝게 #F9F9F9 · 아이콘 없음) → D 바탕 #F4F1EA"),
        S(".bnd", [{"clipPath": "inset(0 100% 0 0)"}, {"clipPath": "inset(0 0% 0 0)"}], SP_BAND[0], SP_BAND[1], "emd", "in", lab="① 남청 띠가 왼 → 오로 그어짐(vd.band)"),
        S(".wd", [{"opacity": 0, "transform": "scale(1.05)"}, {"opacity": 1, "transform": "scale(.97)"}], SP_STAMP[0], SP_STAMP[1], "std", "in", lab="② 「Civilight」 찍힘 — 1.05 → 0.97배(vd.press 눌림)"),
        S(".wd", [{"transform": "scale(.97)"}, {"transform": "scale(1)"}], SP_REL[0], SP_REL[1], "std", "", lab="② 도장이 떨어짐 — 0.97 → 1배(vd.press 놓임 · 되튐 없음)"),
        S(".fg", [{"opacity": 1}, {"opacity": 0}], SP_FADE[0], SP_FADE[1], "lin", "out", lab="③ 스플래시가 걷힘 — 사무소(어두운 무대)로 교차 페이드 350(앱 SPLASH_CROSSFADE)"),
        S(".home", [{"opacity": 0}, {"opacity": 1}], SP_FADE[0], SP_FADE[1], "lin", "in"),
    ]


def splash_phone(dark=False):
    fid = "spd" if dark else "spl"
    TR[fid] = {"play": splash_track()}
    if dark:
        label = "② 어둡게 — 먹 #111111 위 남청 띠 #1E2640"
        sub = ("시스템 스플래시(values-night splash_bg #111111)와 첫 프레임이 같아 이음매가 없다. 띠는 어둡게 위 막대와 같은 #1E2640, 글 #EEEEEE. "
               "사무소 무대도 먹이라 마지막 교차 페이드는 같은 밝기끼리 — 거의 「띠가 사라지고 무대가 떠오름」으로 읽힌다.")
    else:
        label = "① 밝게(주 화면) — 아이보리 위 남청 띠가 그어지고 「Civilight」가 찍힘 (새 효과)"
        sub = ("지금 앱의 액체 은 스플래시(SilverSplash) 자리를 바꾸는 안. 0–100ms에 시스템 스플래시 #F9F9F9가 D 바탕 #F4F1EA로 옅게 바뀌고(밝기 차이 작음), "
               "띠 300 → 찍힘 90 + 150 → 머묾 → 어두운 사무소로 350 교차 페이드. 합 1600ms(지금 앱 1600 + 350 = 1950보다 짧다), 강제 재생 · 반복 없음.")
    c = ctl(fid, [("play", "다시")], rm="장면 없이 첫 화면(앱 그대로 — 큰 연출이 꺼지면 SilverSplash 대신 InkDropScene으로 가고, 그것도 동작 줄이기면 바로 끝남).",
            compose="Box { 띠: Modifier.drawWithContent { clipRect(right = size.width * band.value) { drawPath(brush, Navy) } } · 글: graphicsLayer { scaleX = s; scaleY = s; alpha = a } } — Animatable 셋을 LaunchedEffect 한 곳에서 차례로, 끝에 alpha 350",
            tables=[("play", "단계별 ms · 이징")] if not dark else ())
    return fig(fid, splash_markup(dark), label, sub, c, dark=dark, auto="play", cls="vd-m-nobar")


def splash_rm_phone():
    fid = "sprm"
    TR[fid] = {"play": [S(".fg", [{"opacity": 1}, {"opacity": 1}], 0, 400, "lin"),
                        S(".fg", [{"opacity": 1}, {"opacity": 0}], 400, 150, "lin", "out", lab="시스템 스플래시가 걷히면 바로 사무소(150 투명도)"),
                        S(".home", [{"opacity": 0}, {"opacity": 1}], 400, 150, "lin", "in")]}
    body = (f'<div class="vd-m-sp"><div class="home">{scr(home_still(), "vd-m-D")}</div><div class="fg"><div class="sys"></div></div></div>')
    c = ctl(fid, [("play", "다시")], rm="이 판이 곧 동작 줄이기 판이다.", compose="if (Cv.reducedMotion) introDone = true — 장면을 그리지 않는다",
            tables=[("play", "순서")], note="띠 · 글자를 끝 그림으로 잠깐 보여 주지도 않는다 — 매번 보는 장면이라 짧을수록 낫고, 앱도 지금 그렇다.")
    return fig(fid, body, "③ 동작 줄이기 — 장면 없이 첫 화면",
               "시스템 「애니메이션 삭제」면 시스템 스플래시(#F9F9F9 · 빈 아이콘)가 걷힌 뒤 바로 사무소.", c, auto="play", cls="vd-m-nobar")


STILL_T = [(0, "시스템 스플래시"), (60, "D 바탕으로"), (200, "띠 그어지는 중"), (400, "띠 끝"), (445, "찍히는 중 1.01배"),
           (490, "가장 눌림 0.97배"), (640, "찍힘 끝 · 머묾"), (1425, "교차 페이드 절반"), (1600, "사무소")]


def stills(dark=False):
    out = []
    for t, cap in STILL_T:
        p = phone(splash_markup(dark, t), "ink", dark, cls="v4 v4g-ink vd-m vd-m-nobar")
        out.append(f'<div class="st">{p}<b>{t}ms</b>{cap}</div>')
    return '<div class="vd-m-stills">' + "".join(out) + "</div>"


SPLASH_TIMES = [("0–100", "시스템 스플래시 → D 바탕", "투명도", "선형", "같은 그림(어둡게 #111111끼리)", "그대로"),
                ("100–400", "남청 띠 왼 → 오", "클립 드러냄", "강조 감속 <code>0.05, 0.7, 0.1, 1</code>", "같음(#1E2640)", "없음"),
                ("400–490", "「Civilight」 찍힘 1.05 → 0.97배 · 나타남", "크기 · 투명도", "표준 <code>0.2, 0, 0, 1</code>", "같음(글 #EEEEEE)", "없음"),
                ("490–640", "도장이 떨어짐 0.97 → 1배", "크기", "표준", "같음", "없음"),
                ("640–1250", "머묾(읽힘)", "—", "—", "같음", "없음"),
                ("1250–1600", "사무소(어두운 무대)로 교차 페이드", "투명도", "선형(앱 SPLASH_CROSSFADE)", "같음", "시스템 스플래시 뒤 바로 사무소")]


def splash_notes():
    rows = "".join(f"<tr><td class=\"ms\">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>" for a, b, c, d, e, f in SPLASH_TIMES)
    return ('<div class="vd-m-ref"><h3>단계별 멈춘 그림 — 밝게</h3>' + stills() + '<h3>단계별 멈춘 그림 — 어둡게</h3>' + stills(True)
            + '<h3>시간표 — 합 1600ms (지금 앱 1600 + 350 = 1950)</h3><table class="vd-m-tk"><tr><th>ms</th><th>무엇이</th><th>속성</th><th>이징</th><th>어둡게</th><th>동작 줄이기</th></tr>'
            + rows + '</table>'
            + '<h3>안드로이드 SplashScreen API — 지켜야 하는 것 (앱 코드 확인)</h3><ul>'
            '<li><b>시스템 스플래시는 바탕색 + 아이콘뿐.</b> 앱은 지금 아이콘을 투명(<code>splash_blank</code>)으로 두고 바탕만 쓴다(res values/themes.xml 4–7). 띠 · 글자는 그릴 수 없으므로 '
            '<b>앱 첫 프레임부터 Compose로</b> 그린다 — 지금 SilverSplash와 같은 자리(Root.kt 265–267 · 452–468).</li>'
            '<li><b>밝게 바탕이 다르다.</b> 시스템 스플래시 = <code>splash_bg</code> <b>#F9F9F9</b>(themes.xml 12), D 바탕 = <b>#F4F1EA</b>. 0–100ms 선형으로 넘기면 거의 안 보이지만(밝기 차 약 3%) '
            '이음매가 0이 되려면 <code>splash_bg</code>(밝게)를 #F4F1EA로 바꿔야 한다. 이 색은 스플래시 뒤 창 바탕(<code>android:windowBackground</code>, 같은 파일 10)도 겸해 — 바꾸면 화면이 그려지기 전 한 순간 · 키보드 뒤도 아이보리가 된다. <b>정해 주실 것.</b></li>'
            '<li><b>밝게 · 어둡게를 누가 고르나.</b> 시스템 스플래시는 <b>시스템</b> 밤 모드(values-night)로 고른다. 앱은 설정 「밝게 · 어둡게 · 시스템」(Theme.kt 176–180 isDark)으로 고른다. '
            '앱을 「어둡게」로 두고 시스템이 밝으면 #F9F9F9 스플래시 → 먹 첫 프레임으로 한 번 크게 바뀐다(지금 앱도 같음 — D가 새로 만드는 문제 아님).</li>'
            '<li><b>언제 나오나.</b> 액티비티를 처음 만들 때만(MainActivity.kt 50–54 <code>playIntro = savedInstanceState == null</code>) — 회전 · 돌아오기에는 안 나온다. '
            '지금 앱은 탐정 테마 + 큰 연출일 때만 액체 은 스플래시, 아니면 「먹 한 방울」(Root.kt 250–252 · 265–267). D 스플래시는 액체 은 스플래시 자리만 바꾼다.</li>'
            '<li><b>강제 재생 · 건너뛰기 없음</b>(지금 앱 결정 그대로). 1600ms가 차가운 시작마다 더해진다 — 지금보다 350ms 짧다.</li>'
            '<li><b>아이콘 애니메이션(1000ms 이하 권장)</b>은 쓰지 않는다 — 시스템 쪽은 그대로 빈 아이콘.</li>'
            '<li><b>번쩍임 없음(WCAG 2.3.1)</b> — 띠는 단색, 찍힘은 크기 · 투명도만. 밝게의 마지막 교차 페이드(아이보리 → 먹 무대)는 350ms에 한 번 어두워지는 것이라 깜빡임 기준(초당 3회)에 해당하지 않는다. 다만 밝기 차가 커서 <b>정해 주실 것</b>(아래).</li>'
            '<li><b>폴드8</b>: 띠 · 글자는 계층 변환(클립 · 크기 · 투명도)뿐이라 비용이 거의 없다. 사무소 무대는 교차 페이드가 시작될 때(1250ms) 그리기 시작 — 지금 앱과 같은 순서(onFade). 프레임 · 시작 시간은 미측정.</li></ul>'
            '<p><b>참고안.</b> 게임 신문 발행 · 확률 창 · 상점 카드의 「아이보리 종이 + 짙은 머리 띠」(sp-gap-fill-browser 1.4 · 1.16 · 1.18), 확인 창 제목 뒤 남청 붓질 띠(1.5). '
            '게임의 붓질 띠는 왼쪽 진하고 오른쪽으로 옅어지지만, 스플래시에서는 띠 위에 글자를 얹으므로 <b>글자 자리까지 단색</b>으로 두고 오른쪽 끝만 붓이 마르며 가늘어진다. '
            '「찍힘」은 도장 — 1.05배에서 내려와 0.97배로 눌렸다 놓인다(되튐 없음). 글꼴은 앱 명조(Noto Serif KR) — 실버니아 제목체는 배포할 수 없어 쓰지 않는다.</p></div>')


# ═════════════════════════ ② 모션 ═════════════════════════
TOKENS = [
    ("vd.press", "90 → 150", "누름 표준 · 놓음 표준, 0.97배 + 눌림 층 10%", "앱 = 머티리얼 리플(크기 변화 없음). 90은 사다리 밖 새 값, 150 = Short", "단추 · 행 · 카드 · 칩 · 스플래시 글자", "graphicsLayer { scaleX = s; scaleY = s } — interactionSource.collectIsPressedAsState()로 animateFloatAsState(tween(90 / 150, Standard))", "눌림 층만(크기 그대로)", "(새 효과)"),
    ("vd.slide", "300", "강조 감속, 아래 종이 투명도 → .6", "앱 밀기 = 가로 1/8 + 나타남 300 · 나가는 화면 150(Root.kt 404–408). 길이 · 곡선 같고 거리만 전체 폭", "목록 → 문서(앞으로)", "slideInHorizontally(tween(300, EmphasizedDecelerate)) { it } togetherWith fadeOut(tween(300), targetAlpha = .6f)", "150 교차 페이드", "(새 효과)"),
    ("vd.back", "200 / 300", "강조 가속 / 선형", "앱 뒤로 = 1/8 · 200 강조 가속 + 아래 나타남 300(Root.kt 409–413) — 값 그대로", "뒤로 · 예측 뒤로", "slideOutHorizontally(tween(200, EmphasizedAccelerate)) { it } + 아래 fadeIn(tween(300))", "150 교차 페이드", "거리만 바꿈"),
    ("vd.sheet", "300 / 200", "오름 강조 감속 / 내림 강조 가속", "앱은 머티리얼 시트 기본값(CvModalBottomSheet — 길이를 따로 정하지 않음). 200은 앱 뒤로와 같은 값", "시트", "AnimatedVisibility(slideInVertically(tween(300, EmphasizedDecelerate)) { it }, slideOutVertically(tween(200, EmphasizedAccelerate)) { it })", "150 투명도", "값 정함"),
    ("vd.dialog", "250 / 150", "강조 감속(0.96 → 1배 + 투명도) / 강조 가속", "앱은 머티리얼 기본. 250은 사다리 밖 새 값, 150 = Short", "확인 창", "Dialog 안 graphicsLayer { scale; alpha } — Animatable(tween(250 / 150))", "150 투명도", "값 정함"),
    ("vd.band", "300", "강조 감속, 판보다 80ms 늦게", "300 = Medium", "확인 창 제목 띠 · 스플래시 띠만", "drawWithContent { clipRect(right = w * p) { … } }", "다 그린 띠", "(새 효과)"),
    ("vd.menu", "150", "표준(투명도 + 0.96 → 1배, 오른쪽 위 기준)", "150 = Short", "⋮ 메뉴", "DropdownMenu 안 graphicsLayer { scale; alpha; transformOrigin = TransformOrigin(1f, 0f) }", "즉시", "값 정함"),
    ("vd.rule", "300", "표준(괘선이 가운데서 양쪽으로) · 글 150 늦게 150", "300 = Medium", "괘선 알림(토스트)", "drawLine(scaleX = p) · 글 alpha", "다 그린 선 · 글 150", "(새 효과)"),
    ("vd.select (이 모듈)", "150", "표준 — 금 테 · 체크 · 개수 글", "150 = Short", "고름 · 칩", "animateFloatAsState(tween(150, Standard))", "즉시", "브리프에 없는 값 — 이 모듈에서 정함"),
    ("vd.fold (이 모듈)", "200 + 300", "줄이 오른쪽으로 빠짐 강조 가속 200 → 높이 접힘 표준 300", "200 · 300 모두 앱 값", "보관 · 삭제한 줄", "Modifier.animateItem(fadeOutSpec = tween(200), placementSpec = tween(300, Standard))", "즉시", "브리프에 없는 값 — 이 모듈에서 정함"),
    ("vd.shift", "160", "대칭(앱 tween 기본)", "앱 사무소 정리 비켜서기 tween(160) 그대로(HomeArrange.kt 257)", "끌기 — 나머지 줄", "animateDpAsState(…, tween(160))", "즉시(앱 snap())", "앱 그대로"),
    ("rm", "0 / 150", "즉시 또는 투명도 150 선형", "앱 REDUCED_FADE 150(Moments.kt 62)", "모든 곳", "if (Cv.reducedMotion) snap() / fadeIn(tween(150))", "—", "앱 그대로"),
]


def tokens_table():
    head = "<tr><th>토큰</th><th>ms</th><th>곡선 · 모양</th><th>앱 CvMotion과 대조</th><th>쓰임</th><th>Compose</th><th>동작 줄이기</th><th>꼬리표</th></tr>"
    rows = "".join(f"<tr><td><code>{a}</code></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td><code>{f}</code></td><td>{g}</td><td>{h}</td></tr>" for a, b, c, d, e, f, g, h in TOKENS)
    return f'<table class="vd-m-tk">{head}{rows}</table>'


def press_steps(sel, t0, lab=False):
    return [S(sel, [{"transform": "scale(1)"}, {"transform": "scale(.97)"}], t0, 90, "std", "", lab="누름 — 0.97배(vd.press)" if lab else None),
            S(sel + " .vd-m-sl", [{"opacity": 0}, {"opacity": .1}], t0, 90, "std", "in", lab="눌림 층 0 → 10%" if lab else None),
            S(sel, [{"transform": "scale(.97)"}, {"transform": "scale(1)"}], t0 + 240, 150, "std", "", lab="놓음 — 1배, 되튐 없음" if lab else None),
            S(sel + " .vd-m-sl", [{"opacity": .1}, {"opacity": 0}], t0 + 240, 150, "std", "out", lab="눌림 층 → 0" if lab else None)]


# M1 눌림
def m_press():
    fid = "press"
    TR[fid] = {"play": press_steps(".p1", 100, True) + press_steps(".pc", 700) + press_steps(".vd-m-fab>span", 1300)}
    body = overview(ppill("새 문서", "pr", icon="plus", cls="vd-m-fab", attrs="data-vdp"), press=True)
    c = ctl(fid, [("play", "다시")], rm="크기는 그대로, 눌림 층(10%)만 즉시 켜졌다 꺼짐.",
            compose="val pressed by src.collectIsPressedAsState(); val s by animateFloatAsState(if (pressed) .97f else 1f, tween(if (pressed) 90 else 150, easing = CvMotion.Standard)); Modifier.graphicsLayer { scaleX = s; scaleY = s }",
            tables=[("play", "누름 · 놓음(한 번)")],
            note="휴대폰 안 행 · 이어 쓰기 칸 · 「새 문서」를 직접 눌러 보세요(누르고 있으면 0.97배에 머묾). 앱의 퍼지는 원(리플) 대신 눌림 층(M3 눌림 상태 10%)만 — 도장 성격과 퍼지는 원이 겹치면 두 움직임이 된다.")
    return fig(fid, body, "M1 · 눌림 vd.press — 도장처럼 짧게 눌렸다 놓임 (새 효과)",
               "개요(앱 화면 구성 그대로). 누르면 90ms에 0.97배로 눌리고 놓으면 150ms에 돌아온다. 되튐(넘침) 없음.", c, auto="play")


# M2 종이 겹침 — 위키 목록 → 문서
PAGES = [("에드먼드 그레이", "person", "인물", "연회장 집사. 서른 해째 은 식기를 맡았다."),
         ("은 식기 도난", "event", "사건", "연회 다음 날 아침, 은 식기 넷이 사라졌다."),
         ("리안", "person", "인물", "왕궁에 불려 온 탐정."),
         ("식기장", "place", "장소", "연회장 옆 은 식기 보관장."),
         ("마거릿 인", "person", "인물", "식기장 열쇠를 맡은 하녀."),
         ("실버리움", "term", "용어", "녹으면 틈으로 스미는 은.")]
CHIPS = [("all", "전체 6", None), ("person", "인물 3", "person"), ("nation", "국가 0", "flag"), ("event", "사건 1", "event"), ("place", "장소 1", "place")]
CW, CH, CG = 134, 84, 8


def slot_xy(i):
    return (i % 2) * (CW + CG), (i // 2) * (CH + CG)


def wiki_list(chips_on="all", go=False, ring_cls=""):
    ch = "".join(f'<span class="vd-m-chip{" on" if k == chips_on else ""} c-{k}" data-ch="{k}">{sl()}<i class="rg"></i>{ic(i, 13, 1.5) if i else ""}{n}</span>'
                 for k, n, i in CHIPS)
    cards = ""
    for j, (t, k, n, d) in enumerate(PAGES):
        x, y = slot_xy(j)
        g = ' data-vdm-go="push"' if go and j == 0 else ""
        cards += f'<div class="vd-m-card k{j}" style="transform:translate({x}px,{y}px)"{g}><small>{ic(k, 11, 1.5)}{n}</small><b>{t}</b><span>{d}</span></div>'
    return (vtop("위키", "은빛 궁전의 밤", "menu", (), "저장됨")
            + f'<div class="vd-m-bd"><div class="vd-m-srch">{ic("search", 15, 1.5)}이름 · 본문 검색</div><div class="vd-m-chips">{ch}</div>'
            + f'<div class="vd-m-cards">{cards}<div class="vd-m-emp"><b>아직 국가 문서가 없어요</b>오른쪽 아래 + 를 누르면 국가 문서를 바로 만들어요.</div></div></div>')


def doc_page(back_attrs=""):
    rows = "".join(f"<i>{k}</i><span>{v}</span>" for k, v in [("나이", "쉰둘"), ("직책", "연회장 집사"), ("소속", '<span class="vd-m-lk">궁전 시종단</span>'), ("맡은 일", "은 식기 · 식기장 열쇠")])
    return (vtop("에드먼드 그레이", "위키 · 인물", "back", ("vdm_staro", "more"), lead_attrs=back_attrs)
            + f'<div class="vd-m-doc"><div class="dh"><span class="pt">{art("butler", 44, 44)}</span><span style="flex:1;min-width:0"><b>에드먼드 그레이</b><span>인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.</span></span></div>'
            + f'<div class="vd-m-ib">{rows}</div><p>연회가 끝난 밤, 은 식기를 마지막으로 센 사람. <span class="vd-m-lk">식기장</span> 열쇠는 늘 허리춤에 있었다고 진술했다.</p></div>')


def m_slide():
    fid = "slide"
    TR[fid] = {
        "push": [S(".A", [{"opacity": 1}, {"opacity": .6}], 0, 300, "emd", "out", lab="아래 종이(목록) 투명도 → .6"),
                 S(".B", [{"transform": "translateX(100%)"}, {"transform": "translateX(0)"}], 0, 300, "emd", "in", lab="문서 종이가 오른쪽에서 미끄러져 겹침(vd.slide)")],
        "back": [S(".B", [{"transform": "translateX(0)"}, {"transform": "translateX(100%)"}], 0, 200, "ema", "out", lab="위 종이가 오른쪽으로 빠짐(앱 뒤로 200)"),
                 S(".A", [{"opacity": .6}, {"opacity": 1}], 0, 300, "lin", "in", lab="아래 종이 → 1(앱 fadeIn 300)")],
    }
    body = scr(f'<div class="vd-m-ly A">{scr(wiki_list(go=True))}</div><div class="vd-m-ly B">{scr(doc_page(back_attrs="data-vdm-go=back"))}</div>')
    c = ctl(fid, [("push", "다시 · 목록 → 문서"), ("back", "← 뒤로")],
            rm="문서가 150ms 교차 페이드로 바로 나타남(위치 그대로).",
            compose="NavDisplay(transitionSpec = { slideInHorizontally(tween(300, CvMotion.EmphasizedDecelerate)) { it } togetherWith fadeOut(tween(300), targetAlpha = .6f) })",
            tables=[("push", "앞으로"), ("back", "뒤로")],
            note="흐름 · 화면은 앱 그대로, 들어오는 거리만 1/8 → 전체 폭(새 효과). 장 → 장 물결 · 패널 수은 막 자리는 앱 그대로(효과 · VFX 구역). 첫 카드를 누르면 들어가고 ←로 나온다.")
    return fig(fid, body, "M2 · 종이 겹침 vd.slide — 목록 → 문서 (새 효과)",
               "위키 카드를 누르면 문서 종이가 오른쪽에서 미끄러져 목록 위에 겹친다. 아래 목록은 지우지 않고 .6으로 물러난다 — 종이 한 장을 더 얹은 느낌.", c, auto="push")


# M3 시트 — 서재 「새 프로젝트」
def m_sheet():
    fid = "sheet"
    TR[fid] = {
        "open": [S(".vd-m-dim", [{"opacity": 0}, {"opacity": 1}], 0, 300, "lin", "in", lab="덮개 먹 32%"),
                 S(".vd-m-sheet", [{"transform": "translateY(105%)"}, {"transform": "translateY(0)"}], 0, 300, "emd", "in", lab="시트 종이가 올라옴(vd.sheet 300)")],
        "close": [S(".vd-m-sheet", [{"transform": "translateY(0)"}, {"transform": "translateY(105%)"}], 0, 200, "ema", "out", lab="내려가며 빠짐(vd.sheet 200)"),
                  S(".vd-m-dim", [{"opacity": 1}, {"opacity": 0}], 0, 200, "lin", "out", lab="덮개 걷힘")],
    }
    sheet = ('<div class="vd-m-sheet"><span class="hdl"></span><div class="vd-m-h2"><small>서재</small><b>새 프로젝트</b></div>'
             + field("제목", placeholder="예: 유리등 항로", focus=True) + field("한 줄 소개 (나중에 써도 돼요)")
             + f'<div class="acts">{ppill("취소", attrs="data-vdp data-vdm-go=close")}{ppill("만들기", "pr", attrs="data-vdp data-vdm-go=close")}</div></div>')
    body = library(ppill("새 프로젝트", "pr", icon="plus", cls="vd-m-fab", attrs='data-vdp data-vdm-go="open"')
                   + '<div class="vd-m-dim" data-vdm-go="close"></div>' + sheet)
    c = ctl(fid, [("open", "다시 · 열기"), ("close", "닫기")], rm="시트 · 덮개가 150ms 투명도로만(위치 그대로).",
            compose="CvModalBottomSheet 대신 Box + AnimatedVisibility(enter = slideInVertically(tween(300, EmphasizedDecelerate)) { it }, exit = slideOutVertically(tween(200, EmphasizedAccelerate)) { it })",
            tables=[("open", "열기"), ("close", "닫기")],
            note="앱 글 그대로(Library.kt 508–525): 「새 프로젝트」 · 제목(예: 유리등 항로) · 한 줄 소개 (나중에 써도 돼요) · 취소 / 만들기. 시트 머리는 띠 없이 2단 머리 — 남청 띠는 확인 창 제목 한 곳만. 고른 칸 = 금 테.")
    return fig(fid, body, "M3 · 시트 vd.sheet — 올라옴 300 · 내려감 200",
               "서재 「새 프로젝트」. 시트는 종이 #FCFCFC + 1px 테. 들어올 때 강조 감속, 나갈 때 강조 가속(나가는 쪽이 짧다).", c, auto="open")


# M4 확인 창 + 띠 — 보관한 문서 › 영구 삭제
ARCH = [("집사의 알리바이", "원고 · 12월 14일 보관 · 블록 3"), ("버려진 첫 장", "원고 · 12월 2일 보관 · 블록 11"), ("왕비의 장갑", "원고 · 11월 28일 보관 · 블록 6")]


def m_dialog(dark=False):
    fid = "dlgD" if dark else "dlg"
    R = ".r1"
    TR[fid] = {
        "open": [S(".vd-m-dim", [{"opacity": 0}, {"opacity": 1}], 0, 250, "lin", "in", lab="덮개"),
                 S(".vd-m-dlg", [{"opacity": 0, "transform": "scale(.96)"}, {"opacity": 1, "transform": "scale(1)"}], 0, 250, "emd", "in", lab="창 — 0.96 → 1배 · 나타남(vd.dialog 250)"),
                 S(".vd-m-dlg .vd-m-clp", [{"clipPath": "inset(0 100% 0 0)"}, {"clipPath": "inset(0 0% 0 0)"}], 80, 300, "emd", "in", lab="제목 띠가 왼 → 오로 그어짐 · 글도 함께(vd.band)")],
        "close": [S(".vd-m-dlg", [{"opacity": 1, "transform": "scale(1)"}, {"opacity": 0, "transform": "scale(.98)"}], 0, 150, "ema", "out", lab="창이 빠짐(vd.dialog 150)"),
                  S(".vd-m-dlg .vd-m-clp", [{"clipPath": "inset(0 0% 0 0)"}, {"clipPath": "inset(0 0% 0 0)"}], 0, 1, "lin"),
                  S(".vd-m-dim", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "out", lab="덮개 걷힘")],
    }
    TR[fid]["del"] = [dict(s) for s in TR[fid]["close"]] + [
        S(R, [{"opacity": 1, "transform": "translateX(0)"}, {"opacity": 0, "transform": "translateX(40px)"}], 150, 200, "ema", "out", lab="줄이 오른쪽으로 빠짐(vd.fold)"),
        S(R, [{"height": "56px"}, {"height": "0px"}], 350, 300, "std", "", lab="높이가 접힘 — 아래 줄이 올라옴"),
        S(".vd-m-toast", [{"opacity": 0}, {"opacity": 1}], 450, 150, "lin", "in", lab="알림 「삭제했어요」"),
        S(".vd-m-toast .rl", [{"transform": "scaleX(0)"}, {"transform": "scaleX(1)"}], 450, 300, "std", "in", lab="괘선이 가운데서 양쪽으로(vd.rule)"),
        S(".vd-m-toast b", [{"opacity": 0}, {"opacity": 1}], 600, 150, "lin", "in")]
    rows = "".join(f'<div class="vd-m-cr r{i + 1}"><span class="tx"><b>{t}</b><span>{s}</span></span><span class="mo"{" data-vdm-go=open data-vdp" if i == 0 else ""}>{sl() if i == 0 else ""}{ic("vdm_del", 17, 1.5)}</span></div>'
                   for i, (t, s) in enumerate(ARCH))
    dlg = (f'<div class="vd-m-dlg" role="dialog"><div class="hd"><span class="vd-m-clp">{brush_svg("bnd", 260, 40, BRUSH_SM)}<span style="position:relative;display:block;padding:8px 22px 8px 14px">「집사의 알리바이」를 영구 삭제할까요?</span></span>'
           '<span style="visibility:hidden;display:block">「집사의 알리바이」를 영구 삭제할까요?</span></div>'
           '<p>이 장과 안의 블록이 모두 삭제돼요. 되돌릴 수 없어요.</p>'
           f'<div class="acts">{ppill("취소", attrs="data-vdp data-vdm-go=close")}{ppill("영구 삭제", "dg", attrs="data-vdp data-vdm-go=del")}</div></div>')
    body = scr(vtop("보관한 문서", "장 · 위키 문서 3개", "back")
               + f'<div class="vd-m-pp vd-m-chl">{rows}</div>'
               + '<div class="vd-m-dim" data-vdm-go="close"></div>' + dlg + toast("삭제했어요", cls="vd-m-toast"))
    c = ctl(fid, [("open", "다시 · 열기"), ("close", "취소"), ("del", "영구 삭제")],
            rm="창 · 덮개 150ms 투명도, 띠는 다 그린 채로. 줄은 즉시 빠지고 알림만 150.",
            compose="Dialog { Column(Modifier.graphicsLayer { scaleX = s; scaleY = s; alpha = a }) { Box(Modifier.drawWithContent { clipRect(right = size.width * band) { this@drawWithContent.drawContent() } }) { 띠 + 제목 } } }",
            tables=(("open", "열기"), ("del", "영구 삭제")) if not dark else (),
            note="앱 글 · 위험 단추 자리 그대로(Archive.kt 107–109 · 159–170): 「…을 영구 삭제할까요?」 · 「이 장과 안의 블록이 모두 삭제돼요. 되돌릴 수 없어요.」 · 취소 / 영구 삭제 → 「삭제했어요」. "
                 "띠 위 제목은 띠와 함께 드러난다(띠 위 글 = 아이보리, 띠 없는 종이 위에서는 안 보이므로) — 80ms 뒤 시작해 380ms면 다 읽힌다. 「영구 삭제」 · 첫 줄의 휴지통을 눌러 보세요.")
    lab = "M4b · 확인 창 — 어둡게(반전판)" if dark else "M4 · 확인 창 + 제목 띠 vd.dialog · vd.band"
    sub = ("같은 움직임, 판 #1a1a1a · 띠 #1E2640 · 위험 글 #F2B8B5." if dark else
           "보관한 문서 › 휴지통 → 영구 삭제 확인 창. 창이 250ms에 앉는 동안 제목 띠가 80ms 늦게 그어진다(한 화면에 띠는 이 한 곳).")
    return fig(fid, body, lab, sub, c, dark=dark, auto="open")


# M5 괘선 알림
def m_toast():
    fid = "toast"

    def tin(sel):
        return [S(sel, [{"opacity": 0}, {"opacity": 1}], 0, 150, "lin", "in", lab="알림 판 나타남(150 선형)"),
                S(sel + " .rl", [{"transform": "scaleX(0)"}, {"transform": "scaleX(1)"}], 0, 300, "std", "in", lab="위 · 아래 괘선이 가운데 마름모에서 양쪽으로(vd.rule 300)"),
                S(sel + " b", [{"opacity": 0}, {"opacity": 1}], 150, 150, "lin", "in", lab="글(150 늦게)"),
                S(sel, [{"opacity": 1}, {"opacity": 0}], 2600, 150, "lin", "out", lab="머문 뒤 사라짐(시간은 앱 Short — 여기선 줄여 보임)")]
    TR[fid] = {"ok": tin(".ok"), "err": tin(".err")}
    TR[fid]["err"][-1] = S(".err", [{"opacity": 1}, {"opacity": 1}], 2600, 1, "lin")
    ok = toast("파일로 내보냈어요", cls="vd-m-toast ok")
    err = toast(f'{ic("vdm_err", 14, 1.6)}내보내지 못했어요. 다른 곳에 저장해 보세요.', cls="vd-m-toast err")
    body = library(ok + err)
    c = ctl(fid, [("ok", "다시 · 성공"), ("err", "실패(오류)")], rm="괘선 · 글이 다 그려진 채 150ms 투명도로 나타남.",
            compose="SnackbarHost(snackbar = { Box { drawLine(…, scaleX = rule) ; Text(alpha = text) } }) — Animatable(tween(300, Standard))",
            tables=[("ok", "성공 알림")],
            note="앱 글 그대로(Library.kt 184–185, 파일로 내보내기 결과). 오류는 붉은 글(종이 위 #B3261E) + 가는 ! 아이콘. 판은 종이 #FCFCFC — 아이보리 바탕 위라 1px 괘선 두 줄이 판을 가른다.")
    return fig(fid, body, "M5 · 괘선 알림 vd.rule — 성공 · 실패",
               "판이 150ms에 나타나는 동안 위 · 아래 괘선이 가운데 작은 마름모에서 양쪽으로 그어지고, 글이 150ms 늦게 뜬다.", c, auto="ok")


# M6 고름 — 문서 노드(금 테 · 체크 금)
def m_pick():
    fid = "pick"
    groups = [("원고", [("2장 · 사라진 은 식기", "장", "quill")]), ("인물", [("마거릿 인", "하녀", "person"), ("왕비 엘리너", "인물", "person")]),
              ("장소", [("동쪽 회랑", "장소", "place")]), ("용어", [("은 식기 목록", "용어", "term")])]
    lst, n = "", 0
    for h, rs in groups:
        lst += f'<div class="vd-m-gh">{h}</div>'
        for t, s, i in rs:
            lst += (f'<div class="vd-m-pr q{n}" data-vdm-go="pick"><i class="fr"></i><span class="ico">{ic(i, 16, 1.5)}</span><span class="tx">{t}<i>{s}</i></span>'
                    f'<span class="ck"><i>{ic("check", 12, 2.2)}</i></span></div>')
            n += 1

    def on(q, t0, lab=False, off=False):
        a, b = (1, 0) if off else (0, 1)
        return [S(f".q{q} .fr", [{"opacity": a}, {"opacity": b}], t0, 150, "std", "", lab=("고른 줄 — 가는 금 테(vd.select)" if lab else None)),
                S(f".q{q} .ck i", [{"opacity": a}, {"opacity": b}], t0, 150, "std", "", lab=("체크 칸 금으로 참(앱 색 바꿈)" if lab else None))]

    def cnt(frm, to, t0, lab=False):
        return [S(f".c{frm}", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(-6px)"}], t0, 150, "std", "", lab=("개수 글 — 옛 글 위로 빠짐 · 새 글 아래에서(150)" if lab else None)),
                S(f".c{to}", [{"opacity": 0, "transform": "translateY(6px)"}, {"opacity": 1, "transform": "translateY(0)"}], t0, 150, "std", "")]
    steps = [S(".c1,.c2,.c3", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin")]
    steps += on(1, 200, True) + cnt(0, 1, 200, True) + [S(".addb", [{"opacity": .38}, {"opacity": 1}], 200, 150, "lin", "", lab="0개 → 1개: 단추 꺼짐(38%) 풀림")]
    steps += on(3, 800) + cnt(1, 2, 800) + on(4, 1400) + cnt(2, 3, 1400) + on(1, 2000, off=True) + cnt(3, 2, 2000)
    TR[fid] = {"play": steps}
    addl = ('<span class="vd-m-fl"><span class="c0">추가</span><span class="c1">1개 추가</span><span class="c2">2개 추가</span><span class="c3">3개 추가</span></span>')
    sheet = ('<div class="vd-m-pk"><span class="hdl" style="display:block;width:32px;height:3px;background:var(--d-ln2);margin:0 auto 6px"></span>'
             '<div class="hd2"><b>문서 노드</b><span class="vd-m-txb">전체 선택</span></div>'
             f'{lst}<div class="vd-m-pkf"><span class="vd-m-txb">취소</span>{ppill(addl, "pr", cls="addb off")}</div></div>')
    body = scr(vtop("추리 보드", "은빛 궁전의 밤", "menu", ("list",), "저장됨")
               + '<div class="vd-m-board"><div class="vd-m-node" style="left:24px;top:20px"><div class="hd">리안</div><div class="bd">인물 · 탐정</div></div></div>'
               + '<div class="vd-m-dim" style="opacity:1"></div>' + sheet)
    c = ctl(fid, [("play", "다시 · 차례로 고르기")], rm="금 테 · 체크 · 개수 글 즉시.",
            compose="val a by animateFloatAsState(if (picked) 1f else 0f, tween(150, CvMotion.Standard)) — 테 Modifier.border(1.dp, Gold.copy(alpha = a)) · 개수 AnimatedContent(slideInVertically { 6.dp } togetherWith slideOutVertically { -6.dp })",
            tables=[("play", "고름 · 풀림")],
            note="앱 글 · 조건 그대로(Dialogs.kt 259 · 301): 「전체 선택」 ↔ 「선택 해제」, 비면 「추가」(꺼짐) / 「N개 추가」. 체크 칸은 앱 보라 → 금(D 규칙, <b>앱 색 바꿈</b>). 줄을 누르면 다시 재생.")
    return fig(fid, body, "M6 · 고름 — 가는 금 테 · 체크 · 개수 (앱 색 바꿈)",
               "추리 보드 「노드 추가」 › 문서 노드. 고른 줄 = 1dp 금 테(#76685A) + 금 체크. 숫자가 바뀌면 옛 글은 위로, 새 글은 아래에서 6dp 올라온다.", c, auto="play")


# M7 칩 — 위키 분류
def m_chips():
    fid = "chips"
    keep = {"all": [0, 1, 2, 3, 4, 5], "person": [0, 2, 4], "nation": [], "event": [1], "place": [3]}
    seq = [("all", 0), ("person", 200), ("nation", 1500), ("all", 2800)]
    steps = []
    pos = {j: j for j in range(6)}
    vis = {j: True for j in range(6)}
    labs = {"ring": "지금 칩 금 테 — 옛 칩 꺼짐 · 새 칩 맺힘(vd.select 150)", "out": "빠지는 카드 투명도(150 선형)",
            "mv": "남는 카드가 새 자리로 미끄러짐(300 강조 감속)", "in": "들어오는 카드 나타남(150 선형, 150 늦게)", "emp": "빈 분류 — 안내 글(150)"}
    used = set()

    def L(k):
        if k in used:
            return None
        used.add(k)
        return labs[k]
    fab = {"all": "fa0", "person": "fa1", "nation": "fa2"}
    for idx in range(1, len(seq)):
        prev, _ = seq[idx - 1]
        key, T = seq[idx]
        steps += press_steps(f".c-{key}", T)
        steps += [S(f".c-{prev} .rg", [{"opacity": 1}, {"opacity": 0}], T + 90, 150, "std", "", lab=L("ring")),
                  S(f".c-{key} .rg", [{"opacity": 0}, {"opacity": 1}], T + 90, 150, "std", "")]
        nk = keep[key]
        for j in range(6):
            if vis[j] and j not in nk:
                steps.append(S(f".k{j}", [{"opacity": 1}, {"opacity": 0}], T + 90, 150, "lin", "out", lab=L("out")))
                vis[j] = False
        for slot, j in enumerate(nk):
            x0, y0 = slot_xy(pos[j])
            x1, y1 = slot_xy(slot)
            if not vis[j]:
                steps.append(S(f".k{j}", [{"opacity": 0, "transform": f"translate({x1}px,{y1}px)"}, {"opacity": 1, "transform": f"translate({x1}px,{y1}px)"}], T + 240, 150, "lin", "in", lab=L("in")))
                vis[j] = True
            elif (x0, y0) != (x1, y1):
                steps.append(S(f".k{j}", [{"transform": f"translate({x0}px,{y0}px)"}, {"transform": f"translate({x1}px,{y1}px)"}], T + 90, 300, "emd", "", lab=L("mv")))
            pos[j] = slot
        if key == "nation":
            steps.append(S(".vd-m-emp", [{"opacity": 0}, {"opacity": 1}], T + 240, 150, "lin", "in", lab=L("emp")))
        if prev == "nation":
            steps.append(S(".vd-m-emp", [{"opacity": 1}, {"opacity": 0}], T + 90, 150, "lin", "out"))
        a, b = fab.get(prev, "fa0"), fab.get(key, "fa0")
        if a != b:
            steps += [S(f".{a}", [{"opacity": 1}, {"opacity": 0}], T + 90, 150, "lin", ""), S(f".{b}", [{"opacity": 0}, {"opacity": 1}], T + 90, 150, "lin", "")]
    steps.insert(0, S(".fa1,.fa2", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin"))
    TR[fid] = {"play": steps}
    fl = '<span class="vd-m-fl"><span class="fa0">새 문서</span><span class="fa1">새 인물 문서</span><span class="fa2">새 국가 문서</span></span>'
    body = scr(wiki_list() + ppill(fl, "pr", icon="plus", cls="vd-m-fab"))
    body = body.replace('data-ch="', 'data-vdm-go="play" data-ch="')
    c = ctl(fid, [("play", "다시 · 전체 → 인물 → 국가 → 전체")], rm="금 테 즉시 옮김, 카드는 150ms 교차 페이드(자리 이동 없음).",
            compose="FilterChip(border = if (sel) BorderStroke(1.dp, Gold.copy(alpha = a)) …) · LazyVerticalGrid items(key) { Modifier.animateItem(fadeInSpec = tween(150, delay 150), placementSpec = tween(300, EmphasizedDecelerate), fadeOutSpec = tween(150)) }",
            tables=[("play", "칩 고르기(전체 시간)")],
            note="앱 그대로(WikiListScreen.kt 121 · 126–162): 검색 「이름 · 본문 검색」 · 「전체 N」 + 분류 칩(옆으로 밀림), 빈 분류는 「아직 국가 문서가 없어요」 · 「오른쪽 아래 + 를 누르면 국가 문서를 바로 만들어요.」, 단추가 「새 &lt;분류&gt; 문서」로 바뀐다(흐름 그대로). 칩을 누르면 다시 재생.")
    return fig(fid, body, "M7 · 칩 — 금 테가 옮겨 가고 카드가 다시 앉음",
               "분류 칩을 누르면 칩이 눌리고(vd.press), 금 테가 새 칩으로 옮겨 맺힌다. 빠지는 카드는 옅어지고 남는 카드는 새 자리로 미끄러진다(넘침 없음).", c, auto="play")


# M8 보관 + 되돌리기 — 원고 장 목록
CHAPS = [("연회의 밤", "블록 31 · 왕비 엘리너: 오늘 밤의 은 식기는 선왕께서 남기신 것이에요."),
         ("사라진 은 식기", "블록 24 · 리안: 자물쇠는 처음부터 잠겨 있었군요."),
         ("동쪽 회랑", "블록 12 · 회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."),
         ("집사의 알리바이", "블록 3 · 에드먼드 그레이: 열쇠는 밤새 제 허리춤에 있었습니다.")]


def m_archive():
    fid = "arch"
    R = ".r2"
    TR[fid] = {
        "arch": press_steps(".r2 .mo", 0)
                + [S(".vd-m-menu", [{"opacity": 0, "transform": "scale(.96)"}, {"opacity": 1, "transform": "scale(1)"}], 100, 150, "std", "in", lab="⋮ 메뉴 종이가 오른쪽 위에서 펴짐(vd.menu 150)")]
                + press_steps(".mr4", 900)
                + [S(".vd-m-menu", [{"opacity": 1}, {"opacity": 0}], 1150, 150, "lin", "out", lab="메뉴 닫힘"),
                   S(R, [{"opacity": 1, "transform": "translateX(0)"}, {"opacity": 0, "transform": "translateX(40px)"}], 1200, 200, "ema", "out", lab="줄이 오른쪽으로 빠짐(vd.fold 200 강조 가속)"),
                   S(R, [{"height": "56px"}, {"height": "0px"}], 1400, 300, "std", "", lab="높이가 접힘 — 아래 줄이 올라옴(vd.fold 300 표준)"),
                   S(".vd-m-toast", [{"opacity": 0}, {"opacity": 1}], 1500, 150, "lin", "in", lab="보관 알림(되돌리기 · 앱 Long)"),
                   S(".vd-m-toast .rl", [{"transform": "scaleX(0)"}, {"transform": "scaleX(1)"}], 1500, 300, "std", "in"),
                   S(".vd-m-toast b", [{"opacity": 0}, {"opacity": 1}], 1650, 150, "lin", "in")],
        "undo": [S(".vd-m-toast", [{"opacity": 1}, {"opacity": 0}], 90, 150, "lin", "out", lab="알림이 걷힘"),
                 S(R, [{"height": "0px"}, {"height": "56px"}], 90, 300, "emd", "", lab="자리가 다시 벌어짐(300 강조 감속)"),
                 S(R, [{"opacity": 0, "transform": "translateX(40px)"}, {"opacity": 1, "transform": "translateX(0)"}], 190, 300, "emd", "in", lab="줄이 오른쪽에서 미끄러져 제자리")],
    }
    TR[fid]["undo"] = press_steps(".vd-m-toast .v4-pill>span", 0) + TR[fid]["undo"]
    rows = "".join(f'<div class="vd-m-cr r{i + 1}"><span class="tx"><b>{t}</b><span>{s}</span></span><span class="mo"{" data-vdm-go=arch" if i == 1 else ""}>{sl()}{ic("v4_more", 16, 1.6)}</span></div>'
                   for i, (t, s) in enumerate(CHAPS))
    menu = ('<div class="vd-m-menu">' + f'<div class="r mr1">{ic("vdm_edit", 16, 1.5)}제목 수정</div><div class="r mr2">{ic("vdm_up", 16, 1.5)}위로 옮기기</div>'
            f'<div class="r mr3">{ic("vdm_dn", 16, 1.5)}아래로 옮기기</div><div class="r mr4">{sl()}{ic("vdm_arch", 16, 1.5)}보관</div></div>')
    tst = toast("「사라진 은 식기」를 보관했어요", action="되돌리기", cls="vd-m-toast").replace('<button class="v4-pill', '<button data-vdm-go="undo" class="v4-pill', 1).replace("<span>되돌리기", f"<span>{sl()}되돌리기", 1)
    body = scr(vtop("원고", "은빛 궁전의 밤", "menu", (), "저장됨") + f'<div class="vd-m-pp vd-m-chl">{rows}</div>' + menu
               + ppill("새 장", "pr", icon="plus", cls="vd-m-fab") + tst)
    c = ctl(fid, [("arch", "다시 · ⋮ › 보관"), ("undo", "되돌리기")], rm="메뉴 즉시, 줄은 즉시 빠지고(높이도 즉시) 알림만 150 투명도.",
            compose="LazyColumn items(key) { Modifier.animateItem(fadeOutSpec = tween(200, easing = EmphasizedAccelerate), placementSpec = tween(300, easing = Standard)) } — 되돌리면 같은 key로 다시 들어옴",
            tables=[("arch", "⋮ › 보관"), ("undo", "되돌리기")],
            note="원고 장 목록 · 메뉴 · 알림 글 그대로(Manuscript.kt 131 · 216 · 245–248): ⋮ = 제목 수정 · 위로 옮기기 · 아래로 옮기기 · 보관, 알림 = 「…를 보관했어요」 + 되돌리기(Long). 메뉴 줄 38px(앱 48dp). 2번째 줄의 ⋮ · 알림의 「되돌리기」를 눌러 보세요.")
    return fig(fid, body, "M8 · 메뉴 · 보관 + 되돌리기 vd.menu · vd.fold",
               "장 목록은 긴 목록이라 종이 한 장. 보관하면 줄이 오른쪽으로 빠지고 높이가 접힌다. 되돌리면 자리가 벌어지고 줄이 오른쪽에서 미끄러져 앉는다.", c, auto="arch")


# M9 끌어 순서 바꾸기 — 사무소 정리
ARR = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘 9:12", "palace"),
       ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들. · 어제 21:40", "archive"),
       ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통. · 12월 14일", "letters"),
       ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트. · 12월 2일", "lab")]
RH, RG = 57, 6
RS = RH + RG


def m_drag():
    fid = "drag"
    T0, D, T1 = 150, 900, 1050
    y0, y1 = 2 * RS, 0

    def y_at(ms):
        return y0 + (y1 - y0) * ease("sp", (ms - T0) / D)

    def cross(level):
        lo, hi = T0, T0 + D
        for _ in range(40):
            mid = (lo + hi) / 2
            if y_at(mid) > level:
                lo = mid
            else:
                hi = mid
        return int(round((lo + hi) / 2))
    t_r1, t_r0 = cross(1.5 * RS), cross(0.5 * RS)
    kf = []
    for i in range(0, 21):
        p = i / 20
        kf.append({"offset": round(p, 3), "transform": f"translateY({y_at(T0 + D * p):.2f}px)"})
    lift = "0 10px 22px rgba(32,32,32,.20)"
    TR[fid] = {"play": [
        S(".d2", [{"boxShadow": "0 0 0 rgba(0,0,0,0)", "borderColor": "rgba(0,0,0,.12)"}, {"boxShadow": lift, "borderColor": "#202020"}], 0, 150, "std", "", lab="잡은 줄이 들림 — 그림자 · 먹 테 1dp(크기는 그대로)"),
        S(".d2", kf, T0, D, "lin", "", lab="든 줄은 손가락을 그대로 따라감(여기선 대칭 곡선으로 그린 손)"),
        S(".d1", [{"transform": f"translateY({RS}px)"}, {"transform": f"translateY({2 * RS}px)"}], t_r1, 160, "sp", "", lab="나머지 줄이 비켜섬(vd.shift 160 — 앱 tween(160))"),
        S(".d0", [{"transform": "translateY(0px)"}, {"transform": f"translateY({RS}px)"}], t_r0, 160, "sp", ""),
        S(".d2", [{"boxShadow": lift, "borderColor": "#202020"}, {"boxShadow": "0 0 0 rgba(0,0,0,0)", "borderColor": "rgba(0,0,0,.12)"}], T1, 150, "std", "", lab="놓음 — 그림자 · 테가 걷힘(150 표준)"),
    ]}
    rows = "".join(f'<div class="vd-m-ar d{i}" style="transform:translateY({i * RS}px){";z-index:3" if i == 2 else ""}"><span class="gr">{ic("vdm_drag", 18, 1.4)}</span>'
                   f'<span class="cv">{art(k, 32, 43)}</span><span class="tx"><b>{t}</b><span>{s}</span></span><span class="mo">{ic("v4_more", 16, 1.6)}</span></div>'
                   for i, (t, s, k) in enumerate(ARR))
    done = '<span style="padding-right:6px">' + pill("완료", "pr") + "</span>"
    body = scr(vtop("사무소 정리", "사무소", "x", (), after=done)
               + '<div class="vd-m-bd"><p class="vd-m-gd">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</p></div>'
               + f'<div class="vd-m-arr" data-vdm-go="play">{rows}<div class="vd-m-endc" style="top:{4 * RS}px">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div></div>')
    c = ctl(fid, [("play", "다시 · 3번째 줄을 맨 위로")], rm="들림 테 · 그림자만, 비켜서기 · 놓기는 즉시(앱 snap() 그대로).",
            compose="앱 DragList 그대로 — animateDpAsState(RowH * slot + Gap * slot, if (reduced || dragId == null) snap() else tween(160)) + 든 줄 Modifier.shadow(…) · border(1.dp, Ink)",
            tables=[("play", "끌기")],
            note=f"앱(HomeArrange.kt 156–159 · 172 · 199 · 257): ✕ · 「사무소 정리」 · 「완료」, 줄 72dp · 간격 8dp, 끝 점선 칸 「새 프로젝트 칸 · 늘 맨 끝」. 든 줄이 반 칸을 넘는 순간({t_r1} · {t_r0}ms) 옆 줄이 160ms에 비켜선다. "
                 "변형 B의 1.02배 들림은 쓰지 않았다 — D는 「눌림」 성격이라 커지지 않고 그림자 · 먹 테로만 뜬다. 위 막대 2단 머리 위 줄은 상위 화면 이름 「사무소」.")
    return fig(fid, body, "M9 · 끌어 순서 바꾸기 — 사무소 정리",
               "줄은 종이 #FCFCFC. 잡으면 그림자 · 먹 테로 들리고(크기 그대로), 나머지 줄은 160ms에 비켜서며, 놓으면 150ms에 내려앉는다.", c, auto="play")


# M10 뒤로 — 장 편집 → 원고 장 목록(예측 뒤로)
def m_back():
    fid = "back"
    TR[fid] = {
        "back": [S(".B", [{"transform": "translateX(0)"}, {"transform": "translateX(100%)"}], 0, 200, "ema", "out", lab="위 종이(장 편집)가 오른쪽으로 빠짐 — 앱 뒤로 200 강조 가속"),
                 S(".A", [{"opacity": .6}, {"opacity": 1}], 0, 300, "lin", "in", lab="아래 종이(장 목록) .6 → 1 — 앱 fadeIn 300")],
        "peek": [S(".B", [{"transform": "translateX(0)"}, {"transform": "translateX(34%)"}], 0, 700, "lin", "", lab="예측 뒤로 — 가장자리에서 끄는 만큼 위 종이가 따라 밀림(손가락 1:1)"),
                 S(".A", [{"opacity": .6}, {"opacity": .74}], 0, 700, "lin", "", lab="아래 종이가 끄는 만큼 밝아짐"),
                 S(".B", [{"transform": "translateX(34%)"}, {"transform": "translateX(100%)"}], 700, 200, "ema", "out", lab="손을 떼면 남은 길 200 강조 가속(앱 예측 뒤로 200)"),
                 S(".A", [{"opacity": .74}, {"opacity": 1}], 700, 200, "lin", "in")],
    }
    blocks = [("리안", "자물쇠는 처음부터 잠겨 있었군요."), ("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), ("", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.")]
    bl = "".join(f'<div class="vd-m-blk">{f"<b>{w}</b>" if w else ""}{t}</div>' for w, t in blocks)
    ed = scr(vtop("사라진 은 식기", "원고 · 2장", "back", ("more",), "저장됨", lead_attrs='data-vdm-go="back"') + f'<div class="vd-m-bd"><div class="vd-m-ed">{bl}</div></div>')
    rows = "".join(f'<div class="vd-m-cr{" cur" if i == 1 else ""}"><span class="tx"><b>{t}</b><span>{s}</span></span><span class="mo">{ic("v4_more", 16, 1.6)}</span></div>' for i, (t, s) in enumerate(CHAPS))
    lst = scr(vtop("원고", "은빛 궁전의 밤", "menu", (), "저장됨") + f'<div class="vd-m-pp vd-m-chl">{rows}</div>' + ppill("새 장", "pr", icon="plus", cls="vd-m-fab"))
    body = scr(f'<div class="vd-m-ly A" style="opacity:.6">{lst}</div><div class="vd-m-ly B" style="transform:none">{ed}</div>')
    c = ctl(fid, [("back", "다시 · ← 뒤로"), ("peek", "예측 뒤로(가장자리 끌기)")], rm="150ms 교차 페이드.",
            compose="NavDisplay(popTransitionSpec = { fadeIn(tween(300)) togetherWith slideOutHorizontally(tween(200, EmphasizedAccelerate)) { it } }, predictivePopTransitionSpec = { … slideOutHorizontally(tween(200)) { it } })",
            tables=[("back", "뒤로"), ("peek", "예측 뒤로")],
            note="길이 · 곡선은 앱 뒤로(Root.kt 409–416) 그대로, 거리만 1/8 → 전체 폭(M2의 짝). 「시간 끌기」를 예측 뒤로에 걸면 0–700ms가 곧 손가락 진행이다. 돌아온 목록의 지금 장(2장) = 왼쪽 3dp 남청 띠 + 옅은 남청 면.")
    return fig(fid, body, "M10 · 뒤로 · 예측 뒤로 vd.back",
               "장 편집에서 ← 또는 가장자리 끌기. 위 종이가 오른쪽으로 빠지고 아래 장 목록이 .6에서 1로 밝아진다.", c, auto="back")


# ═════════════════════════ ③ 효과 · VFX · 렌더링 ═════════════════════════
INK = "--bg:#111111;--prim:#111111;--shc:#111111"   # 앱 LiqOverlay.kt 53 · 115 — uInk · uShc는 밝게 · 어둡게 모두 #111111
IVORY = "--bg:#F4F1EA;--prim:#111111;--shc:#111111"
NAVY = "--bg:#283152;--prim:#111111;--shc:#111111"


def vx_ctl(fid, runs, rows, where, rm, perf, compose, extra=""):
    b = "".join(f'<button type="button" data-vdx-run="{k}"{" class=\"main\"" if i == 0 else ""}>{n}</button>' for i, (k, n) in enumerate(runs))
    b += '<button type="button" data-vdm-rm aria-pressed="false">동작 줄이기</button>' + extra
    tb = "".join(f'<tr><td>{a}</td><td class="ms">{m}</td><td>{e}</td></tr>' for a, m, e in rows)
    return (f'<div class="vd-m-ctl">{b}</div>'
            '<label class="vd-m-scr"><span>시간 끌기</span><input type="range" min="0" max="1000" step="1" value="0" data-vdx-scrub><output>0ms</output></label>'
            f'<p class="vd-m-say" aria-live="polite"></p><p class="vd-m-rmn"><b>켜지는 곳(앱 그대로)</b> {where}</p><p class="vd-m-rmn"><b>동작 줄이기</b> {rm}</p>'
            f'<table class="vd-m-tb"><tr><th>단계</th><th>ms</th><th>이징</th></tr>{tb}</table>'
            f'<p class="vd-m-rmn"><b>성능(폴드8)</b> {perf}</p><p class="vd-m-cp">Compose: <code>{compose}</code></p>')


def vfig(fid, body, label, sub, controls, dark=False, cls=""):
    return fig(fid, body, label, sub, controls, dark=dark, kind="vdx", cls=cls)


def v_home():
    stage = (f'<div class="lqst hm6 fb" data-bud="160000" data-lit="1" data-hue="{_HUE0}" data-cmode="ga" data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6">'
             f'<div class="lqfb" style="color:#8FB2F2">{_FB}</div><canvas role="img" aria-label="빛나는 수정 모래시계"></canvas>'
             '<canvas class="cardcv" aria-hidden="true"></canvas></div>')
    ui = (f'<div class="vd-m-htop"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
          f'<div class="vd-m-hui"><b>은빛 궁전의 밤</b><span>연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘 9:12</span>'
          f'<div class="vd-m-hrow"><span class="ar">{ic("chev", 18, 1.8, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs="data-vdx-go=open")}'
          f'<span class="ar">{ic("chevr", 18, 1.8)}</span></div><div class="vd-m-dots"><i class="on"></i><i></i><i></i><i></i></div></div>')
    over = overview(lead="back", lead_attrs='data-vdx-go="close"').replace('class="v4-v v4-s vd-m-s"', 'class="v4-v v4-s vd-m-s vd-m-L lt"', 1)
    host = (f'<div class="lqt vd-m-hm" data-tr="hmopen" style="{INK}"><div class="trL trA">{stage}{ui}</div>'
            f'<div class="trL trB" style="background:#F4F1EA">{over}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    c = vx_ctl("home", [("open", "열기 → 개요"), ("close", "개요 → 사무소"), ("toHg", "현상 액자 → 모래시계"), ("toFr", "모래시계 → 현상 액자")],
               [("보기 바꿈: 녹기 → 퍼짐 → 굳음", "1000 / 800(거꾸로)", "셰이더 안 단계(시간은 선형)"),
                ("열기 ① 녹기 — 위가 처지고 줄기가 흘러내림", "0–850", "smootherstep"),
                ("열기 ② 퍼짐 — 웅덩이가 화면을 덮음 · 너울", "700–1510", "smootherstep"),
                ("열기 ③ 막 끝이 말리며 올라감 → 밝은 개요", "1400–1800", "대칭"),
                ("닫기(같은 길 거꾸로)", "1500", "—")],
               "사무소 무대(Home.kt 448), 「열기」 = 녹는 전환으로 개요(Home.kt 261). 밝게 · 어둡게 모두 무대는 먹.",
               "무대는 정지 그림, 열기 · 닫기는 150ms 교차 페이드.",
               "늘 도는 3D 무대 — 커버 실측 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19fps(StageLadder.kt 19–24). 녹는 전환 1.8초 · 펼친 화면 · 120Hz는 미측정.",
               "HomeStage(view = Frame | Hourglass) · HomeOpenMelt(state, onCovered = { 개요로 }) — 바뀌는 것 없음")
    return vfig("home", scr(host), "Ⓐ 사무소 — 모래시계 · 현상 액자 · 녹는 전환 (어두운 무대 → 밝은 개요)",
                "앱 셰이더 원본이 이 휴대폰에서 그대로 돈다. 무대는 밝게에서도 먹(앱 StageInk). D에서 새로 보이는 것은 하나 — 녹은 은이 밀려 올라가면 그 아래가 <b>아이보리 개요</b>라 마지막 박자에서 어둠 → 밝음으로 크게 바뀐다.",
                c, dark=True, cls="vd-m-nobar")


def chapter(no, title, blocks):
    bl = "".join(f'<div class="vd-m-blk">{f"<b>{w}</b>" if w else ""}{t}</div>' for w, t in blocks)
    return scr(vtop(title, f"원고 · {no}장", "back", ("more",), "저장됨") + f'<div class="vd-m-bd"><div class="vd-m-ed">{bl}</div></div>')


def v_wave():
    c2 = chapter(2, "사라진 은 식기", [("리안", "자물쇠는 처음부터 잠겨 있었군요."), ("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), ("", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.")])
    c3 = chapter(3, "동쪽 회랑", [("", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")])
    rows = "".join(f'<div class="vd-m-cr"><span class="tx"><b>{t}</b><span>{s}</span></span><span class="mo">{ic("v4_more", 16, 1.6)}</span></div>' for t, s in CHAPS)
    ms = scr(vtop("원고", "은빛 궁전의 밤", "menu", (), "저장됨") + f'<div class="vd-m-pp vd-m-chl">{rows}</div>')
    wave = f'<div class="lqt vd-m-wv" data-tr="wave" style="{IVORY}"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    veil = f'<div class="lqt vd-m-off vd-m-sw" data-tr="sweep" style="{IVORY}"><div class="trL trA">{overview()}</div><div class="trL trB">{ms}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    c = vx_ctl("wave", [("wave", "물결 2장 → 3장"), ("waveb", "물결 거꾸로"), ("sweep", "수은 막 개요 → 원고")],
               [("물결 ① 쓸고 들어옴", "0–345", "대칭"), ("물결 ② 가득 덮고 너울", "345–480", "—"), ("물결 ③ 밀려 올라가며 다음 장", "480–960", "대칭"),
                ("물결 거꾸로(뒤로)", "700", "—"), ("수은 막 — 아래에서 은 띠가 쓸고 올라감", "760 / 570", "대칭")],
               "같은 프로젝트의 장 → 장 = 물결, 개요 · 원고 · 위키 · 추리 보드 사이 = 수은 막(Transitions.kt 38–46). 둘 다 테마를 따라 dark = fx.dark(LiquidNav.kt 144) — 밝게면 밝은 렌더링.",
               "밀기 대신 바로 바뀜(앱 Root.kt 405 — liquid.instant · reduced면 tween(0)).",
               "전체 화면 2D 셰이더 960ms 한 번 — 도는 동안만 120Hz 요청. 미측정.",
               "LiquidTransition(kind = PageWave | MercuryVeil, dark = fx.dark) — 바뀌는 것 없음(바탕만 D 아이보리)")
    return vfig("wave", scr(wave + veil), "Ⓑ 원고 — 장 넘기기 물결 · 수은 막 (밝은 종이 위)",
                "앱 효과가 이미 밝게를 따로 그린다(dark = fx.dark). D 밝게에서는 아이보리 바탕 위로 은 막이 지나가고, 위 막대 남청 띠도 막에 함께 덮였다가 다음 장의 띠로 바뀐다.", c)


def v_save():
    host = (f'<div class="lqm6" data-mo="save" data-grp="vdm" style="left:0;right:0;top:0;height:120px;{NAVY}">'
            '<i data-a="line" class="vd-m-svline"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    blocks = ('<div class="vd-m-bd"><div class="vd-m-ed">'
              '<div class="vd-m-blk"><b>리안</b>자물쇠는 처음부터 잠겨 있었군요.</div>'
              '<div class="vd-m-blk"><b>에드먼드 그레이</b>열쇠는 밤새 제 허리춤에 있었습니다.</div>'
              '<div class="vd-m-blk">회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.</div></div></div>')
    tb = vtop("사라진 은 식기", "원고 · 2장", "back", ("more",), "저장됨", cls="sv-host")
    extra = '<button type="button" data-vdx-gnd="paper" aria-pressed="false">비교: 위 막대가 종이였다면</button>'
    c = vx_ctl("save", [("save", "저장")], [("은 방울 하나가 떨어짐", "0–378", "강조 가속"), ("「저장됨」 밑선에 닿아 번짐", "378–900", "강조 감속")],
               "원고 편집 위 막대 — 저장이 끝난 순간마다(이 화면을 연 뒤, 실패면 없음) 「저장됨」 밑선에(Editor.kt 593–597 · 629–636).",
               "「저장됨」 글자만(앱 그대로).",
               "위 막대 높이만 그리는 작은 셰이더 900ms 한 번 — 도는 동안만 120Hz. 미측정.",
               "SaveMoment(line, state, dark = bg.luminance() < .5f) — 앱 규칙 그대로, D 위 막대가 남청이라 어두운 렌더링이 저절로 골라진다", extra=extra)
    return vfig("save", scr(tb + blocks + host), "Ⓒ 원고 — 저장 물결 (남청 위 막대 위)",
                "앱은 저장 물결의 밝기를 <b>위 막대 색</b>으로 고른다(밝기 &lt; .5면 어두운 렌더링). D 위 막대는 밝게에서도 남청 띠라 은 방울은 <b>남청 위 은빛</b>으로 떨어진다 — 종이 위가 아니다. 「비교」 단추로 위 막대가 종이였다면(지금 앱 밝게) 어떻게 보이는지 바꿔 본다.",
                c)


def v_vault():
    seal = ('<div class="vd-m-lock"><div class="vd-m-sealw"><canvas class="vd-m-seal" aria-hidden="true"></canvas><i class="fb"></i></div>'
            '<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            f'<div style="margin-top:6px">{pill("열기", "pr", icon="unlock", attrs="data-vdx-go=open")}</div></div>')
    A = scr(vtop("기밀 서고", "CIVILIGHT", "menu") + seal)
    lst = ('<div class="vd-m-vl"><div class="nt">' + ic("eye", 13) + '잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</div>'
           '<div class="vd-m-pp">'
           f'<div class="vd-m-row"><span class="ico">{ic("vault", 16, 1.5)}</span><span class="tx"><b>은빛 궁전의 밤 · 외전</b><i>1장까지 · 어제</i></span></div>'
           f'<div class="vd-m-row"><span class="ico">{ic("scroll", 16, 1.5)}</span><span class="tx"><b>에일라 왕국 연대기</b><i>초고 B · 12월 3일</i></span></div></div></div>')
    B = scr(vtop("기밀 서고", "CIVILIGHT", "menu", ("lock",)).replace('<span class="ib">', '<span class="ib" data-vdx-go="lock">', 1) + lst)
    host = (f'<div class="lqt tr-sun" data-tr="sun" style="{IVORY}"><div class="trL trA">{A}</div><div class="trL trB">{B}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    c = vx_ctl("vault", [("open", "열기"), ("lock", "지금 잠그기")],
               [("봉인 풀기 — 금이 가고 조각이 밀려남", "0–1100", "셰이더 안 단계"), ("검은 태양 — 문이 맺힘 → 열리며 커짐", "1100–2000", "강조 감속 · 대칭"),
                ("잠그기: 문이 닫힘(검은 태양 거꾸로)", "0–650", "대칭"), ("봉인 붓기 · 누르기 · 굳음", "650–2150", "셰이더 안 단계")],
               "서재 › 기밀 서고 — 인증이 풀리면 봉인이 갈라지고 서고 안으로, 5분 또는 자물쇠로 다시 잠김(LibraryLists.kt 262–283 · 306 · 354–356).",
               "끝 그림으로 바로(봉인은 풀린 · 굳은 그림, 문은 150ms 교차 페이드).",
               "봉인 176dp 작은 셰이더 + 검은 태양 전체 화면 900ms — 순간에만 120Hz. 미측정.",
               "WaxSeal(paper = colorScheme.background) → LiquidTransitionHost(BlackSun, dark = fx.dark) — 앱 그대로, 바탕 값만 D")
    return vfig("vault", scr(host), "Ⓓ 기밀 서고 — 밀랍 봉인 → 검은 태양 (아이보리 위)",
                "앱은 봉인의 종이 색을 화면 바탕에서 받는다(paper = background) — D 밝게면 진홍 밀랍이 <b>아이보리 #F4F1EA 위</b>에 굳는다. 검은 태양도 dark = fx.dark라 밝은 렌더링. 셰이더는 그대로, 넘기는 바탕 값만 D.",
                c)


def v_solve():
    fb = ('<svg viewBox="0 0 300 174" width="100%" height="100%" aria-hidden="true"><path d="M20 110 C90 20 170 160 230 70 S290 60 280 96" fill="none" stroke="#A08F7C" stroke-width="6" stroke-linecap="round" opacity=".6"/></svg>')
    band = (f'<div class="vd-m-band"><div class="st6" data-st6="rib" data-bud="90000"><div class="fbr">{fb}</div><canvas aria-hidden="true"></canvas></div>'
            f'<div class="lqm6" data-mo="solve" data-grp="vdm" style="inset:0;{INK}"><i data-a="na" style="left:20%;top:50%;width:1px;height:1px"></i><i data-a="nb" style="left:80%;top:50%;width:1px;height:1px"></i>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    rows = "".join(f"<i>{k}</i><span>{v}</span>" for k, v in [("때", "연회 다음 날 아침"), ("장소", '<span class="vd-m-lk">식기장</span> · 동쪽 회랑'), ("관련 인물", "리안 · 에드먼드 그레이 · 마거릿 인")])
    doc = (f'<div class="vd-m-doc"><div class="dh"><span class="pt">{art("silver", 44, 44)}</span><span style="flex:1;min-width:0"><b>은 식기 도난</b><span>사건 · 연회 다음 날 아침, 은 식기 넷이 사라졌다.</span></span></div>'
           f'<div class="vd-m-ib">{rows}</div><p>식기장의 은 식기 열두 벌 가운데 넷이 사라졌다. 자물쇠는 잠겨 있었다. 동쪽 회랑 바닥의 은빛 얼룩은 실버리움이었다.</p>'
           '<p>연회가 끝난 밤, 마지막으로 식기를 센 사람은 집사였다.</p></div>')
    tst = toast("「은 식기 도난」을 보관했어요", action="되돌리기", cls="vd-m-toast")
    body = scr(vtop("은 식기 도난", "위키 · 사건", "back", ("vdm_staro", "more")) + doc + band + tst)
    extra = '<button type="button" data-vdx-gnd="paper" aria-pressed="false">비교: 띠 바탕 = 종이(uBg)</button>'
    c = vx_ctl("solve", [("solve", "보관(사건 해결)")],
               [("띠가 나타남(220dp)", "0–120", "선형"), ("해결 — 양 끝 은 줄기가 자라 맞붙음", "0–900", "강조 감속"),
                ("금 액체 리본이 감김(실시간 3D)", "0–1800", "강조 감속"), ("띠가 사라짐", "1800–2150", "강조 가속"), ("보관 알림(되돌리기 · 앱 Short)", "200–", "—")],
               "사건 분류 문서를 ⋮ › 보관했을 때 한 번(PageDetailScreen.kt 300–308 · 525, Solved.kt 42–78). 띠를 누르면 바로 걷힘.",
               "띠 없이 알림만(앱 그대로 — 큰 연출 · 동작 줄이기면 부르지 않음).",
               "220dp 띠 안 3D 레이마칭 1.8초 — 리본 무대 픽셀 예산, 도는 동안 120Hz. 미측정.",
               "CaseSolvedBand(fx, onDone) = GoldRibbonStage + SolveMoment(dark = true) — 「종이」 안은 Lq3Frame.kt 142 BG 값과 dark 인자를 바꾸는 앱 코드 수정", extra=extra)
    return vfig("solve", body, "Ⓔ 위키 — 사건 해결 금 리본 (먹 띠가 종이를 가로지름)",
                "앱은 리본 무대 바탕이 <b>먹 #111111 고정</b>(Lq3Frame.kt 142)이고 해결 줄기도 dark = true 고정(Solved.kt 74)이다. 그래서 D 밝게에서는 아이보리 문서 가운데를 <b>먹 띠 220dp</b>가 가로지른다(앱 그대로 그림). 「비교」는 셰이더 바탕 uBg만 종이 #FCFCFC로 바꾼 그림 — 정해 주실 것.",
                c)


def v_link():
    host = (f'<div class="lqm6" data-mo="link" data-grp="vdm" style="left:0;right:0;top:74px;bottom:0;{IVORY}">'
            '<i data-a="na" style="left:28px;top:150px;width:104px;height:44px"></i><i data-a="nb" style="left:170px;top:262px;width:104px;height:44px"></i>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    nodes = ('<div class="vd-m-board">'
             '<div class="vd-m-node sel" style="left:28px;top:150px"><div class="hd">리안</div><div class="bd">인물 · 탐정</div></div>'
             '<div class="vd-m-node" style="left:170px;top:262px" data-vdx-go="link"><div class="hd">에드먼드 그레이</div><div class="bd">인물 · 집사</div></div>'
             '<div class="vd-m-node" style="left:40px;top:372px"><div class="hd">식기장</div><div class="bd">장소</div></div></div>')
    guide = '<div class="vd-m-lg"><b>「리안」과 연결할 노드를 누르세요</b><span class="vd-m-txb">취소</span></div>'
    sheet = ('<div class="vd-m-sheet vd-m-lks"><span class="hdl"></span><div class="vd-m-h2"><b>관계 연결</b></div>'
             '<div style="font:400 13px var(--fsr);margin:-6px 0 10px">리안 <span style="color:var(--d-t2)">→</span> 에드먼드 그레이</div>'
             + field("관계 이름 (선 위에 보여요)", placeholder="예: 스승", focus=True)
             + f'<div class="acts">{pill("이름 없이 연결")}{pill("저장", "pr")}</div></div>')
    body = scr(vtop("추리 보드", "은빛 궁전의 밤", "menu", ("list",)) + nodes + host + guide + sheet)
    c = vx_ctl("link", [("link", "연결")], [("은 줄기가 앞 노드에서 자라 상대에 닿음", "0–495", "강조 감속"), ("구슬 하나가 줄기를 타고 건너감", "495–900", "강조 감속"),
                                          ("관계 연결 시트가 올라옴(vd.sheet 300)", "900–1200", "강조 감속")],
               "추리 보드 노드 › 연결 → 다른 노드를 누른 순간(NodesScreen.kt 194 · 498–505), 끝나면 「관계 연결」 시트(Dialogs.kt 130–158).",
               "줄 끝 그림 150ms 페이드 → 시트 바로.",
               "줄 둘레만 그리는 2D 셰이더 900ms — 도는 동안 120Hz. 미측정.",
               "LinkMoment(from, to, state, thickness = fx.link, dark = fx.dark) — 앱 그대로, D 밝게면 밝은 렌더링")
    return vfig("link", body, "Ⓕ 추리 보드 — 연결 은 줄 (아이보리 보드 위)",
                "앱은 연결 줄의 밝기를 테마로 고른다(dark = fx.dark). D 밝게에서 보드는 아이보리, 노드는 종이 카드 — 은 줄은 밝은 렌더링으로 종이 사이를 잇는다. 「에드먼드 그레이」 카드를 눌러 보세요. 연결 안내 테 = 앱 보라 자리.",
                c)


RIB_GUARD = ("<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
             "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")


# ═════════════════════════ JS ═════════════════════════
JS = r"""
(() => {
  const TR = __TR__, MARKL = __MARKL__;
  const EZ = { std: 'cubic-bezier(.2,0,0,1)', emd: 'cubic-bezier(.05,.7,.1,1)', ema: 'cubic-bezier(.3,0,.8,.15)', sp: 'cubic-bezier(.4,0,.2,1)', lin: 'linear' };
  const $ = (r, s) => r.querySelector(s), $$ = (r, s) => [...r.querySelectorAll(s)];
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a));
  const bez = (x1, y1, x2, y2) => (x) => { x = cl(x); let lo = 0, hi = 1, t = .5; for (let i = 0; i < 30; i++) { t = (lo + hi) / 2; const bx = 3 * (1 - t) * (1 - t) * t * x1 + 3 * (1 - t) * t * t * x2 + t * t * t; if (bx < x) lo = t; else hi = t; }
    return 3 * (1 - t) * (1 - t) * t * y1 + 3 * (1 - t) * t * t * y2 + t * t * t; };
  const E = { emd: bez(.05, .7, .1, 1), ema: bez(.3, 0, .8, .15), std: bez(.2, 0, 0, 1), sp: bez(.4, 0, .2, 1) };
  const rmOn = (f) => document.body.classList.contains('rm') || (f && f.classList.contains('vd-m-rmon')) || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const phAnims = (f) => { const p = $(f, '.ph'); return p ? p.getAnimations({ subtree: true }) : []; };
  const setOut = (f, t, max) => { const r = $(f, '[data-vdm-scrub],[data-vdx-scrub]'), o = $(f, '.vd-m-scr output'); if (r) { if (max != null) r.max = Math.max(1, Math.round(max)); r.value = Math.round(t); } if (o) o.textContent = Math.round(t) + 'ms'; };

  // ═════ ② 트랙: 휴대폰 안 요소에 Web Animations — 다시 · 동작 줄이기 · 시간 끌기 ═════
  const build = (f, name) => {
    const T = TR[f.dataset.vdm]; const tr = T && T[name]; if (!tr) return 0;
    const ph = $(f, '.ph'); phAnims(f).forEach((a) => a.cancel());
    f.dataset.st = name; const R = rmOn(f); let end = 0; const seen = new Map();
    tr.forEach((s) => {
      const els = $$(ph, s.s); if (!els.length) { console.warn('vd-m: 없음', s.s); return; }
      els.forEach((el) => {
        const last = Object.assign({}, s.k[s.k.length - 1]), first = Object.assign({}, s.k[0]); delete last.offset; delete first.offset;
        const props = Object.keys(first), had = seen.get(el) || new Set();
        const fill = props.some((p) => had.has(p)) ? 'forwards' : 'both'; props.forEach((p) => had.add(p)); seen.set(el, had);
        if (R) {
          // 동작 줄이기: 끝 상태로 즉시, 나타남 · 사라짐만 150ms 투명도
          if (s.f === 'in' && 'opacity' in last) { el.animate([Object.assign({}, last, { opacity: first.opacity ?? 0 }), last], { duration: 150, easing: 'linear', fill }).persist(); end = Math.max(end, 150); }
          else if (s.f === 'out' && 'opacity' in last) { el.animate([Object.assign({}, last, { opacity: first.opacity ?? 1 }), last], { duration: 150, easing: 'linear', fill }).persist(); end = Math.max(end, 150); }
          else el.animate([last, last], { duration: 1, fill }).persist();
          return;
        }
        el.animate(s.k, { delay: s.t, duration: Math.max(1, s.d), easing: EZ[s.e] || s.e, fill }).persist();   // 겹친 채움 애니메이션이 자동으로 지워지지 않게(시간 끌기)
        end = Math.max(end, s.t + s.d);
      });
    });
    f.__end = end; return end;
  };
  const play = (f, name) => {
    const end = build(f, name); setOut(f, 0, end);
    cancelAnimationFrame(f.__raf); const t0 = performance.now();
    const tick = (now) => { const t = Math.min(end, now - t0); setOut(f, t); if (t < end) f.__raf = requestAnimationFrame(tick); };
    f.__raf = requestAnimationFrame(tick);
  };
  const scrub = (f, t) => {
    if (!f.dataset.st) build(f, f.dataset.auto || Object.keys(TR[f.dataset.vdm] || {})[0]);
    cancelAnimationFrame(f.__raf);
    const as = phAnims(f); if (!as.length) build(f, f.dataset.st);
    phAnims(f).forEach((a) => { a.pause(); a.currentTime = t; }); setOut(f, t);
  };
  document.addEventListener('click', (e) => {
    const rm = e.target.closest('[data-vdm-rm]');
    if (rm) { const f = rm.closest('figure'); const on = rm.getAttribute('aria-pressed') !== 'true'; rm.setAttribute('aria-pressed', on ? 'true' : 'false'); f.classList.toggle('vd-m-rmon', on);
      if (f.dataset.vdm) play(f, f.dataset.st || f.dataset.auto); else if (f.dataset.vdx) { holdLive(f, on); vxRun(f, f.dataset.act || null); } return; }
    const b = e.target.closest('[data-vdm-run]'); if (b) { play(b.closest('[data-vdm]'), b.dataset.vdmRun); return; }
    const g = e.target.closest('[data-vdm-go]'); if (g) { const f = g.closest('[data-vdm]'); if (f) { e.preventDefault(); play(f, g.dataset.vdmGo); } }
  });
  document.addEventListener('input', (e) => { const r = e.target.closest('[data-vdm-scrub]'); if (r) scrub(r.closest('[data-vdm]'), +r.value); });
  const io = new IntersectionObserver((es) => es.forEach((en) => { if (!en.isIntersecting) return; const f = en.target; io.unobserve(f); if (f.dataset.auto) play(f, f.dataset.auto); }), { threshold: .5 });
  document.querySelectorAll('figure[data-vdm]').forEach((f) => { if (f.dataset.auto) build(f, f.dataset.auto) && phAnims(f).forEach((a) => { a.pause(); a.currentTime = 0; }); io.observe(f); });

  // 직접 누르기(vd.press): 누르면 90ms 0.97배, 놓으면 150ms 1배 — 되튐 없음
  const pressIn = (el) => { if (rmOn(el.closest('figure'))) { const s = $(el, '.vd-m-sl'); if (s) s.style.opacity = '.1'; return; }
    el.animate([{ transform: 'scale(1)' }, { transform: 'scale(.97)' }], { duration: 90, easing: EZ.std, fill: 'forwards' }); const s = $(el, '.vd-m-sl'); if (s) s.animate([{ opacity: 0 }, { opacity: .1 }], { duration: 90, easing: EZ.std, fill: 'forwards' }); };
  const pressOut = (el) => { const s = $(el, '.vd-m-sl'); if (rmOn(el.closest('figure'))) { if (s) s.style.opacity = ''; return; }
    el.animate([{ transform: 'scale(.97)' }, { transform: 'scale(1)' }], { duration: 150, easing: EZ.std, fill: 'forwards' }); if (s) s.animate([{ opacity: .1 }, { opacity: 0 }], { duration: 150, easing: EZ.std, fill: 'forwards' }); };
  let held = null;
  document.addEventListener('pointerdown', (e) => { const p = e.target.closest('.vd-m [data-vdp]'); if (!p) return; const el = p.matches('.v4-pill') ? p.firstElementChild : p; held = el; pressIn(el); });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach((k) => document.addEventListener(k, () => { if (held) { pressOut(held); held = null; } }, true));

  // ═════ ③ 효과 — 지금 앱 셰이더(LQ2 · GLX)에 진행값을 넘긴다. 내 보기에만(다른 모듈의 data-lq2 단추가 건드리지 못하게 고정) ═════
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.vd-m-kick-none', null); };
  // 내 보기의 진행값은 이 모듈만 바꾼다(다른 모듈 · 묶음 단추가 null이든 값이든 넣어도 무시)
  const pin = (v) => { if (!v || v.__vdm) return; let fz = v.freeze; Object.defineProperty(v, 'freeze', { get() { return fz; }, set(x) { if (v.__vdmOwn) fz = x; } }); v.__vdm = 1; };
  const lqAt = (cv, t) => { const v = viewOf(cv); if (!v) return false; pin(v); v.__vdmOwn = 1; v.freeze = t; v.__vdmOwn = 0; v.an = {}; v.dirty = true; kick(); return true; };
  const drawSeal = (cv, t, b) => {
    if (typeof GLX === 'undefined' || !GLX || GLX.lost) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return true;
    const d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(MARKL), uMet: .06, uPaper: GLX.lin('#F4F1EA'), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); cv.classList.add('on'); return true;
  };
  const say = (f, t) => { const el = $(f, '.vd-m-say'); if (el) el.textContent = t; };
  const fadeIn = (el) => el && el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150, easing: 'linear' });
  // 이 칸만 동작 줄이기: 늘 도는 무대(모래시계 등)도 멈춘 그림으로 — 묶음은 body.rm · 시스템 설정만 본다
  const holdLive = (f, on) => { const l = L(); if (!l) return; l.views.filter((v) => v.live && f.contains(v.el)).forEach((v) => { v.still = on; v.dirty = true; }); kick(); };
  const VX = {};

  // Ⓐ 사무소 — seek(f, 동작, ms)
  VX.home = {
    len: { open: 1800, close: 1500, toFr: 1000, toHg: 800 },
    flipSet(f, x) { const h = $(f, '.lqst.hm6'), cc = $(h, 'canvas.cardcv'); h.dataset.flip = x.toFixed(3); cc.style.display = x <= .001 ? 'none' : 'block'; cc.style.opacity = sg(x, .66, .92).toFixed(3);
      h.querySelectorAll('canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); },
    seek(f, a, ms) { const cv = $(f, '.lqt > canvas.lqo');
      if (a === 'open' || a === 'close') { const p = a === 'open' ? ms / 1800 : 1 - ms / 1500; if (!lqAt(cv, cl(p))) $(f, '.lqt .trB').style.clipPath = p > .7 ? 'none' : ''; }
      if (a === 'toFr' || a === 'toHg') { lqAt(cv, 0); $(f, '.lqt .trB').style.clipPath = ''; }   // 액자 ↔ 모래시계는 무대 위에서만 — 녹는 전환은 처음으로
      if (a === 'toFr') VX.home.flipSet(f, cl(ms / 1000)); if (a === 'toHg') VX.home.flipSet(f, 1 - cl(ms / 800)); },
    init(f) { VX.home.flipSet(f, 1); lqAt($(f, '.lqt > canvas.lqo'), 0); },
  };
  // Ⓑ 물결 · 수은 막
  VX.wave = {
    len: { wave: 960, waveb: 700, sweep: 760 },
    seek(f, a, ms) { const w = $(f, '.vd-m-wv'), s = $(f, '.vd-m-sw');
      if (a === 'sweep') { w.classList.add('vd-m-off'); s.classList.remove('vd-m-off'); lqAt($(s, 'canvas.lqo'), cl(ms / 760)); }
      else { s.classList.add('vd-m-off'); w.classList.remove('vd-m-off'); lqAt($(w, 'canvas.lqo'), a === 'wave' ? cl(ms / 960) : 1 - cl(ms / 700)); } },
    init(f) { lqAt($(f, '.vd-m-wv canvas.lqo'), 0); lqAt($(f, '.vd-m-sw canvas.lqo'), 0); },
  };
  // Ⓒ 저장 물결 — 밑선 자리 = 「저장됨」 글자 밑
  VX.save = {
    len: { save: 900 },
    place(f) { const host = $(f, '.lqm6[data-mo=save]'), sv = $(f, '.vd-m-top .sv'), i = $(host, '[data-a=line]'); const r0 = host.getBoundingClientRect(), r = sv.getBoundingClientRect();
      const k = host.offsetWidth / (r0.width || 1); i.style.cssText = `left:${(r.left - r0.left) * k + 6}px;top:${(r.bottom - r0.top) * k + 1}px;width:${r.width * k - 12}px;height:2px`; },
    gnd(f, paper) { const host = $(f, '.lqm6[data-mo=save]'); host.style.setProperty('--bg', paper ? '#FCFCFC' : '#283152'); host.style.setProperty('--prim', '#111111'); host.style.setProperty('--shc', '#111111');
      const v = viewOf($(host, 'canvas.lqo')); if (v) { v.dirty = true; kick(); } },
    seek(f, a, ms) { lqAt($(f, '.lqm6[data-mo=save] canvas.lqo'), cl(ms / 900)); },
    init(f) { VX.save.place(f); lqAt($(f, '.lqm6[data-mo=save] canvas.lqo'), 1); },
  };
  // Ⓓ 기밀 서고 — 봉인 → 검은 태양
  VX.vault = {
    len: { open: 2000, lock: 2150 },
    sun(f, t) { const cv = $(f, '.lqt.tr-sun > canvas.lqo'); if (!lqAt(cv, t)) $(f, '.lqt.tr-sun .trB').style.clipPath = t > .5 ? 'none' : ''; },
    seek(f, a, ms) { const sc = $(f, 'canvas.vd-m-seal');
      if (a === 'open') { drawSeal(sc, 1, cl(ms / 1100)); VX.vault.sun(f, sg(ms, 1100, 2000)); }
      if (a === 'lock') { VX.vault.sun(f, 1 - sg(ms, 0, 650)); drawSeal(sc, ms < 650 ? 0 : sg(ms, 650, 2150), 0); } },
    init(f) { VX.vault.sun(f, 0); let n = 90; const tryS = () => { if (!drawSeal($(f, 'canvas.vd-m-seal'), 1, 0) && n-- > 0) requestAnimationFrame(tryS); }; tryS(); },
  };
  // Ⓔ 사건 해결 — 금 리본(3D) + 해결 줄기
  VX.solve = {
    len: { solve: 2150 },
    rib: (f) => viewOf($(f, '.st6 canvas')),
    tint(f) { const v = VX.solve.rib(f); if (!v || v.__vdmT) return !!v; const b = v.build;
      v.build = (now, rc, vv) => { const r = b(now, rc, vv) || {}; if (f.dataset.gnd === 'paper') { r.bgc = '#FCFCFC'; if (r.U && r.U.uBg) r.U.uBg = GLX.lin('#FCFCFC'); } return r; }; v.__vdmT = 1; return true; },
    gnd(f, paper) { const host = $(f, '.lqm6[data-mo=solve]'); host.style.setProperty('--bg', paper ? '#FCFCFC' : '#111111'); host.style.setProperty('--prim', '#111111'); host.style.setProperty('--shc', '#111111');
      VX.solve.tint(f); const v = VX.solve.rib(f); if (v) v.dirty = true; const m = viewOf($(host, 'canvas.lqo')); if (m) m.dirty = true; kick(); },
    seek(f, a, ms, playing) { const band = $(f, '.vd-m-band'), sn = $(f, '.vd-m-toast'), cv = $(f, '.lqm6[data-mo=solve] canvas.lqo');
      band.style.opacity = (sg(ms, 0, 120) * (1 - E.ema(sg(ms, 1800, 2150)))).toFixed(3);
      sn.style.opacity = E.emd(sg(ms, 200, 500)).toFixed(3); sn.style.transform = `translateY(${(14 * (1 - E.emd(sg(ms, 200, 500)))).toFixed(1)}px)`;
      sn.querySelectorAll('.rl').forEach((r) => { r.style.transform = `scaleX(${E.std(sg(ms, 200, 500)).toFixed(3)})`; });
      const v = VX.solve.rib(f); if (v) { VX.solve.tint(f); v.still = !playing; v.an = { m: { t0: performance.now() - Math.min(ms, 1800), dur: 1800 } }; v.dirty = true; kick(); }
      lqAt(cv, sg(ms, 0, 900)); },
    init(f) { const v = VX.solve.rib(f); if (v) { v.still = true; VX.solve.tint(f); } const sn = $(f, '.vd-m-toast'); sn.style.opacity = 0; },
  };
  // Ⓕ 연결 은 줄 → 관계 연결 시트
  VX.link = {
    len: { link: 1200 },
    seek(f, a, ms) { const cv = $(f, '.lqm6[data-mo=link] canvas.lqo'), sh = $(f, '.vd-m-lks'), g = $(f, '.vd-m-lg');
      g.style.opacity = (1 - sg(ms, 0, 150)).toFixed(3); sh.style.transform = `translateY(${(105 * (1 - E.emd(sg(ms, 900, 1200)))).toFixed(2)}%)`;
      lqAt(cv, sg(ms, 0, 900)); },
    init(f) { lqAt($(f, '.lqm6[data-mo=link] canvas.lqo'), 0); },
  };

  const RAF = new WeakMap();
  function vxRun(f, a) {
    const X = VX[f.dataset.vdx]; if (!X) return; a = a || Object.keys(X.len)[0]; f.dataset.act = a; const ms = X.len[a];
    cancelAnimationFrame(RAF.get(f)); setOut(f, 0, ms);
    if (rmOn(f)) { X.seek(f, a, ms, false); fadeIn($(f, '.ph .scr')); setOut(f, ms); say(f, '동작 줄이기 — 끝 그림 · 150ms 투명도'); return; }
    say(f, `${f.querySelector(`[data-vdx-run="${a}"]`)?.textContent || a} — ${ms}ms`);
    const t0 = performance.now();
    const tick = (now) => { const t = Math.min(ms, now - t0); X.seek(f, a, t, t < ms); setOut(f, t); if (t < ms) RAF.set(f, requestAnimationFrame(tick)); };
    RAF.set(f, requestAnimationFrame(tick));
  }
  window.vxRunVdm = vxRun;
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-vdx-run]'); if (b) { vxRun(b.closest('[data-vdx]'), b.dataset.vdxRun); return; }
    const gd = e.target.closest('[data-vdx-gnd]'); if (gd) { const f = gd.closest('[data-vdx]'); const on = gd.getAttribute('aria-pressed') !== 'true'; gd.setAttribute('aria-pressed', on ? 'true' : 'false');
      if (on) f.dataset.gnd = 'paper'; else delete f.dataset.gnd; const X = VX[f.dataset.vdx]; if (X.gnd) X.gnd(f, on); const a = f.dataset.act || Object.keys(X.len)[0]; X.seek(f, a, X.len[a], false); return; }
    const g = e.target.closest('[data-vdx-go]'); if (g) { const f = g.closest('[data-vdx]'); if (f) { e.preventDefault(); vxRun(f, g.dataset.vdxGo); } }
  });
  document.addEventListener('input', (e) => { const r = e.target.closest('[data-vdx-scrub]'); if (!r) return; const f = r.closest('[data-vdx]'), X = VX[f.dataset.vdx];
    const a = f.dataset.act || Object.keys(X.len)[0]; f.dataset.act = a; r.max = X.len[a]; cancelAnimationFrame(RAF.get(f)); X.seek(f, a, +r.value, false); setOut(f, +r.value); });
  const initVX = () => document.querySelectorAll('figure[data-vdx]').forEach((f) => { try { VX[f.dataset.vdx].init(f); } catch (err) { console.warn('vd-m init', err); } });
  const wait = (n = 120) => { if (L() || n <= 0) { initVX(); setTimeout(initVX, 400); return; } requestAnimationFrame(() => wait(n - 1)); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => wait()); else wait();
})();
"""


# ═════════════════════════ 구역 ═════════════════════════
_SP = [splash_phone(), splash_phone(dark=True), splash_rm_phone()]
_MV = [m_press(), m_slide(), m_sheet(), m_dialog(), m_dialog(dark=True), m_toast(), m_pick(), m_chips(), m_archive(), m_drag(), m_back()]
_VX = [v_home(), v_wave(), v_save(), v_vault(), v_solve(), v_link()]

MOTION_NOTES = ('<div class="vd-m-ref"><h3>모션 토큰 — 변형 D (앱 CvMotion과 대조)</h3>' + tokens_table()
                + '<p>앱 사다리(150 · 300 · 450 · 순간 900)와 앱 고유 값(뒤로 200 · 비켜서기 160)을 기본으로, <b>사다리 밖 새 값은 둘뿐</b>: 눌림 90 · 확인 창 들어옴 250. '
                  '성격은 「도장 · 종이」 둘: 누르면 짧게 눌렸다 놓이고(vd.press), 읽는 것은 종이 한 장이 미끄러져 겹친다(vd.slide · vd.back · vd.sheet). '
                  '<b>되튐(스프링 넘침) 없음</b> — 모든 곡선은 표준 · 강조 감속 · 강조 가속 · 대칭 넷(넘치지 않는 3차 베지어). 늘 도는 장식 움직임도 없다 — 모두 누른 순간에만.</p>'
                  '<p><b>밝게 · 어둡게.</b> 움직임 값은 같고 바탕만 바뀐다(M4 · M4b). 덮개: 밝게 먹 32% · 어둡게 먹 60%, 그림자: 밝게 옅게(16%) · 어둡게 진하게.</p>'
                  '<p><b>참고안.</b> 게임 확인 창 제목 뒤 남청 붓질 띠(sp-gap-fill-browser 1.5) · 기록 · 확률 창 「밝은 종이 몸 + 짙은 머리 띠」(1.4) · 토스트 괘선(1.5) · 고른 것 금 테(1.9 대화 선택지 등). '
                  '도장처럼 눌림은 게임의 「Record Evidence」 알약을 누를 때 짧게 눌리는 느낌에서(영상 프레임으로 본 것 — 길이는 앱 값으로). Material 3 모션 가이드의 길이 · 곡선 이름(Standard · Emphasized)은 앱 CvMotion 그대로.</p></div>')

VX_NOTES = ('<div class="vd-m-ref"><h3>효과 — 변형 D에서 무엇이 그대로이고 무엇이 바뀌나</h3><ul>'
            '<li><b>셰이더 · 길이 · 켜지는 곳은 모두 앱 그대로.</b> 위 여섯 칸은 탐정 모션 시안 WebGL 원본(앱 core/effects AGSL의 원본)을 이 페이지에 띄워 진행값만 넘긴다. 「시간 끌기」 = 셰이더 진행값을 손으로.</li>'
            '<li><b>바탕은 앱이 이미 고르는 규칙대로</b> — 테마를 따르는 것(물결 · 수은 막 · 검은 태양 · 연결 줄: dark = fx.dark, 봉인: paper = 화면 바탕)은 D 밝게에서 <b>아이보리 위 밝은 렌더링</b>. '
            '위 막대 색을 따르는 저장 물결은 D 위 막대가 남청이라 <b>남청 위 어두운 렌더링</b>. 사무소 무대 · 녹는 전환은 언제나 먹.</li>'
            '<li><b>주의 1 — 금 리본 띠(Ⓔ).</b> 리본 무대 바탕은 먹 고정(Lq3Frame.kt 142), 해결 줄기도 dark = true 고정(Solved.kt 74). D 밝게에서 아이보리 문서를 먹 띠 220dp가 가로지른다. '
            '길은 둘: ① 그대로(사건이 닫히는 한 번이라 대비가 「종결」을 알림) ② 띠 바탕 = 종이(앱 코드 두 곳 수정, 금 리본이 밝은 바탕에서 덜 보임 — 「비교」 단추). <b>정해 주실 것.</b></li>'
            '<li><b>주의 2 — 녹는 전환의 끝(Ⓐ).</b> 먹 무대가 녹아 걷히면 아이보리 개요가 드러나 마지막 400ms에 화면 밝기가 크게 바뀐다. 번쩍임은 아니지만(한 번 · 400ms) 밤에 밝게를 쓰는 사람에게 셀 수 있다 — 지금 앱 밝게도 같다(D가 새로 만드는 문제 아님).</li>'
            '<li><b>성능.</b> 잰 값은 커버 화면 홈 무대 하나뿐(StageLadder.kt 19–24: 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19). 그 밖(녹는 전환 · 2D 전환 셰이더 · 봉인 · 리본 띠 · 펼친 화면 · 120Hz)은 <b>미측정</b>. '
            'D는 효과를 늘리지 않아 효과 비용은 지금과 같고, 모션 구역의 움직임은 모두 계층 변환(위치 · 크기 · 투명도 · 클립)이라 GPU 합성만 쓴다. 높이를 줄이는 보관 접힘(M8)만 배치를 다시 한다 — LazyColumn animateItem이 맡는 범위.</li>'
            '<li><b>동작 줄이기</b>는 효과마다 앱의 대체 그대로: 순간 = 끝 그림 150ms, 전환 = 150ms 교차 페이드, 봉인 = 끝 그림, 리본 = 띠 없이 알림만, 무대 = 정지 그림.</li></ul></div>'
            + RIB_GUARD)

REVIEW_HTML = ('<div class="vd-m-ref"><h3>보여 드리기 전 검토 — 이 모듈(스플래시 · 모션 · 효과)</h3><table class="vd-m-tk">'
               '<tr><th>갈래</th><th>항목</th><th>결과</th><th>비고</th></tr>__REVIEW__</table></div>')
REVIEW = [
    ("사용성", "누를 곳 · 줄 높이", "통과", "단추 · 아이콘 · 칩 38px 이상, 목록 줄 46px, 메뉴 줄 38px(브라우저에서 잼)"),
    ("사용성", "글자 크기", "통과", "폰 안 글 9px 미만 없음(단계별 그림은 축소 보기라 제외)"),
    ("사용성", "대비", "통과", "폰 안 모든 글을 처음 · 중간 · 끝 상태에서 계산 — 4.5:1 미만 없음(붓 띠 위 글은 남청 바탕 기준 약 12:1)"),
    ("사용성", "동작 줄이기", "통과", "시연 23개 동작 · 효과 12개 동작을 모두 돌려 잼 — 150ms 이하 투명도만, 효과는 끝 그림으로. 시스템 설정 · 칸별 단추 둘 다 따름"),
    ("사용성", "늘 도는 움직임", "앱 그대로", "새로 더한 것 없음. 사무소 무대 · 금 리본은 앱처럼 계속 돔(앱 HomeStage) — 동작 줄이기면 멈춘 그림"),
    ("사용성", "흐름", "바뀜 없음", "열기 · 닫기 · 보관 · 되돌리기 · 연결 순서와 문구는 앱 그대로(파일:줄은 각 표)"),
    ("사용성", "기다림", "통과", "스플래시 합 1600ms(앱 SPLASH와 같음), 화면 넘김 300, 시트 300, 확인 창 250 — 늘어난 기다림 없음"),
    ("난잡함", "색 수", "통과", "한 화면 = 먹 · 아이보리 · 남청 띠 + 고른 것만 금 테. 보라 · 빨강은 앱 자리(연결 · 위험 단추)만"),
    ("난잡함", "띠 남용", "통과", "남청 붓 띠는 확인 창 제목과 스플래시 두 곳만(vd.band). 시트 머리엔 띠 없음"),
    ("난잡함", "새 효과", "2개", "스플래시 띠 · 찍힘, 확인 창 제목 띠 그리기 — 둘 다 (새 효과) 표시"),
    ("난잡함", "되튐 · 광택", "없음", "스프링 넘침 · 1.02 들어올림 · 금속 광택 없음. 은 효과는 앱 셰이더 그대로"),
    ("난잡함", "밝은 화면 위 은 효과", "주의", "물결 · 수은 막 · 검은 태양이 아이보리 위에선 먹 얼룩처럼 크게 보임(앱 밝게도 같음, 먹 #111111 고정 — LiqOverlay.kt 53 · 115). 리본 무대는 먹 고정 — 정해 주실 것"),
    ("난잡함", "저장 물결 크기", "주의", "남청 막대 위 은 방울이 폰 크기에선 아주 작게 보임(앱 셰이더 그대로)"),
]


def _js():
    return JS.replace("__TR__", json.dumps(TR, ensure_ascii=False)).replace("__MARKL__", json.dumps(_MARKL))


SECTIONS = [
    {"id": "vd-splash", "nav": "스플래시", "title": "스플래시 — 아이보리 위 남청 띠, 「Civilight」가 찍힘",
     "lede": "앱을 켜면 시스템 스플래시와 같은 바탕에서 남청 띠 한 줄이 왼쪽에서 오른쪽으로 그어지고, 그 위에 「Civilight」가 도장처럼 찍힌 뒤 어두운 사무소로 넘어간다. 지금 앱의 액체 은 스플래시 자리를 바꾸는 안이라 (새 효과). 합 1600ms · 강제 재생 · 동작 줄이기면 장면 없이.",
     "items": _SP, "notes": ""},
    {"id": "vd-motion", "nav": "모션", "title": "모션 — 도장처럼 눌리고, 종이가 미끄러져 겹침",
     "lede": "화면 구성 · 글 · 누르는 순서는 지금 앱 그대로, 길이는 앱 CvMotion 사다리 위. 칸마다 「다시」 · 「동작 줄이기」 · 「시간 끌기」(막대를 끌면 그 순간에 멈춤). 휴대폰 안을 직접 눌러도 된다. 되튐(넘침) 없음.",
     "items": _MV, "notes": ""},
    {"id": "vd-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과를 밝은 종이 위에서",
     "lede": "앱에 이미 있는 효과(모래시계 무대 · 현상 액자 · 녹는 전환 · 장 넘기기 물결 · 수은 막 · 저장 물결 · 밀랍 봉인 · 검은 태양 · 금 리본 · 연결 은 줄)를 D 화면 위에서 실제로 돌린다. 무대는 앱처럼 어둡게, 문서 위 효과는 앱이 고르는 바탕 규칙대로 — D 밝게에서 어떻게 보이는지가 핵심.",
     "items": _VX, "notes": ""},
]


def _finish():
    rv = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in REVIEW)
    SECTIONS[0]["notes"] = splash_notes()
    SECTIONS[1]["notes"] = MOTION_NOTES
    SECTIONS[2]["notes"] = VX_NOTES + (REVIEW_HTML.replace("__REVIEW__", rv) if REVIEW else "") + "<script>" + _js() + "</script>"


_finish()
