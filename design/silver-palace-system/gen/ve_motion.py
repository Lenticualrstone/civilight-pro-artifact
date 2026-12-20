"""4판 변형 E 「화면마다 제 장면」 — 스플래시 · 모션 · 효과(VFX · 렌더링). 클래스 접두사 ve-m-.

변형 E의 움직임 성격 = 「화면마다 그 게임 화면의 등장 방식」. 공통 움직임은 시트 · 확인 창 · 메뉴 · 괘선 알림 넷뿐이고,
원고는 자막 줄이 아래에서 올라오고(ve.line), 추리 보드는 쪽지가 내려앉고 점선이 그어지며(ve.pin · ve.dash),
위키 문서는 종이가 머리 띠부터 펼쳐진다(ve.unfold). 사무소는 앱 무대 그대로(장면 추가 없음).
근거: research/sp-v4-whole-ui-grammar.md 2절(2단 머리 · 육각 알약 · 괘선 알림 · 바늘 ✕) · 3절(한 화면 부품),
      변형 3차 브리프 E절(바탕 · 화면별 장면 · 움직임 토큰 ve.* · 스플래시).

지금 앱에서 확인한 것(이 세션에 연 파일:줄 — 바꾸지 않는 값):
- 모션 토큰 core/designsystem Components.kt 79–88(CvMotion 표준 · 강조 감속 · 강조 가속, 150 · 300 · 450 · 순간 900).
- 화면 전환 app Root.kt 400–416(밀기 1/8 + 300 강조 감속 + 나타남 300 · 나가는 화면 150 / 뒤로 나타남 300 + 1/8 · 200 강조 가속 / 예측 뒤로 200).
- 스플래시 app Root.kt 196 · 250–252 · 265–267 · 448–468, MainActivity.kt 41 · 51 · 54, res values/themes.xml 4–12 · values-night/themes.xml 3–6,
  core/effects liquid/Moments.kt 54–64 · 66–70 · 84–95(SPLASH 1600 · CROSSFADE 350 · LINK 900 · done = .7 · REDUCED_FADE 150),
  core/ui Fx.kt 85–87(live = 큰 연출 && 동작 줄이기 아님), core/brand InkDropScene.kt 140–162(동작 줄이기면 그리지 않고 끝).
- 덮개 core/effects backdrop/Backdrop.kt 59–87(열기 200 · 닫기 150, 검정 .32 + 흐림 16dp, 흐림을 못 쓰는 기기만 .40).
- 원고 Editor.kt 3 · 258 · 468 · 511(reverseLayout · 보낸 뒤 맨 아래로 · animateItem() 기본), Composer.kt 303–304(「…의 대사」),
  Pickers.kt 64–100(화자 메뉴: 「이 장의 화자 · 최근 쓴 순」 · 「인물」 · 이름 없음 · 새 인물…), Manuscript.kt 131 · 142 · 245–246(보관 알림 Long · 장 메뉴).
- 추리 보드 mindmap NodesScreen.kt 184–201 · 296–308 · 494–505 · 721–735(연결 → 은 줄 900, done(.7 = 630)에 선이 보이고 관계 시트, 큰 연출 꺼짐이면 바로 시트 · 연결 안내 보라 테),
  mindmap Dialogs.kt 78 · 100–101(메모 · 추가) · 107–160(관계 연결 시트) · 201–218(노드 추가), MapLogic.kt 45(관계 칩).
- 패널 app ProjectPanel.kt 161–172 · 229–249 · 282–307(패널 항목 · 지금 항목 = 왼쪽 3dp 보라 막대 + 옅은 면).
- 서재 · 보관 Library.kt 511 · 518 · 526(새 프로젝트 시트 글), home Archive.kt 161–170(영구 삭제 창 · 「삭제했어요」).
- 효과: StageLadder.kt 19–24(폴드8 커버 실측), liquid/Transitions.kt 38–46(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570),
  LiquidNav.kt 140–150(dark = fx.dark), Editor.kt 627–636(저장 물결 dark = 위 막대 밝기 < .5), wiki Solved.kt 30–45 · 70–78(금 리본 띠 1800 + 350 · 해결 줄기 dark = true).
"""
import json
import math

from base import ic, phone, wide, IC, torn_clip
from v4_kit import pill, toast, field, art, num, needle_x
import dm

PREFIX = "ve-m-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    _FB = _H.FB
    _HUE0 = _H._hue_of("#8FB2F2")
    _MARKL = _m["gl"].TOK["markL"]

IC.setdefault("vem_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vem_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vem_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("vem_dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("vem_del", '<path d="M5 7h14M9 7V5h6v2M7 7l1 13h8l1-13M10 11v6M14 11v6"/>')
IC.setdefault("vem_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("vem_cloud", '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>')
IC.setdefault("vem_noname", '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>')
IC.setdefault("vem_padd", '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>')
IC.setdefault("vem_dash", '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="4" y="15" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/>')
IC.setdefault("vem_link", '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>')
IC.setdefault("vem_qr", '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>')
IC.setdefault("vem_fopen", '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>')
IC.setdefault("vem_err", '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16v.4"/>')

# ── 이징(앱 CvMotion) ──
EZ = {"std": ("표준", (.2, 0, 0, 1), "0.2, 0, 0, 1"),
      "emd": ("강조 감속", (.05, .7, .1, 1), "0.05, 0.7, 0.1, 1"),
      "ema": ("강조 가속", (.3, 0, .8, .15), "0.3, 0, 0.8, 0.15"),
      "lin": ("선형", None, "")}


def ease(e, x):
    """CSS cubic-bezier 값(멈춘 그림용, JS와 같은 곡선)."""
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


PN = {"transform": "위치 · 크기", "opacity": "투명도", "clipPath": "드러냄(클립)", "height": "높이", "filter": "그림자",
      "backgroundColor": "면 색", "color": "글 색", "fontWeight": "굵기",
      **{k: "높이" for k in ("minHeight", "paddingTop", "paddingBottom", "borderTopWidth", "borderBottomWidth", "marginTop")}}


def spec_table(steps):
    rows = []
    for s in steps:
        if not s.get("lab"):
            continue
        nm, _, bz = EZ[s["e"]]
        props = sorted({k for kf in s["k"] for k in kf if k != "offset"})
        rows.append(f'<tr><td>{s["lab"]}</td><td class="ms">{s["t"]}–{s["t"] + s["d"]}</td><td>{" · ".join(dict.fromkeys(PN.get(p, p) for p in props))}</td>'
                    f'<td>{nm}{f" <code>{bz}</code>" if bz else ""}</td></tr>')
    return '<table class="ve-m-tb"><tr><th>무엇이</th><th>ms</th><th>속성</th><th>이징</th></tr>' + "".join(rows) + "</table>"


def ctl(fid, runs, rm, compose, tables=(), note="", light=True):
    """캡션 아래 조작: 다시(트랙 단추) · 동작 줄이기 · 밝게 · 시간 끌기 · 사양 표 · Compose 한 줄."""
    b = "".join(f'<button type="button" data-vem-run="{k}"{" class=\"main\"" if i == 0 else ""}>{n}</button>' for i, (k, n) in enumerate(runs))
    b += '<button type="button" data-vem-rm aria-pressed="false">동작 줄이기</button>'
    if light:
        b += '<button type="button" data-vem-lt aria-pressed="false">밝게</button>'
    tb = "".join(f'<p class="ve-m-tt">{title}</p>' + spec_table(TR[fid][name]) for name, title in tables)
    nt = f'<p class="ve-m-nt">{note}</p>' if note else ""
    return (f'<div class="ve-m-ctl">{b}</div>'
            '<label class="ve-m-scr"><span>시간 끌기</span><input type="range" min="0" max="1000" step="1" value="0" data-vem-scrub><output>0ms</output></label>'
            f'<p class="ve-m-rmn"><b>동작 줄이기</b> {rm}</p>{tb}<p class="ve-m-cx">Compose: <code>{compose}</code></p>{nt}')


def fig(fid, body, label, sub, controls, dark=True, auto="", kind="vem", cls=""):
    f = phone(body, "ink", dark, cls=f"v4 v4g-ink ve-m{(' ' + cls) if cls else ''}", label=label, sub=sub)
    f = f.replace('<figure class="pf ', f'<figure data-{kind}="{fid}" data-auto="{auto}" class="pf ', 1)
    return f.replace("</figcaption>", controls + "</figcaption>", 1)


def wfig(fid, body, label, sub, controls, auto=""):
    f = wide(body, "ink", True, label=label, sub=sub, w=640, h=420)
    f = f.replace('<figure class="pf wide">', f'<figure data-vem="{fid}" data-auto="{auto}" class="pf wide v4 v4g-ink ve-m">', 1)
    return f.replace("</figcaption>", controls + "</figcaption>", 1)


# ═════════════════════════ CSS ═════════════════════════
CSS = r"""
/* ═════ 4판 변형 E · 모션 (ve-m-) ═════ */
/* E 값 — 바탕 먹(앱) · 판 #1a1a1a / 밝게 #F9F9F9 · 판 #FFFFFF. 앱 상태 색 그대로 */
.pf.ve-m .ph.dk,.ve-m-D{--e-bg:#111111;--e-pn:#1a1a1a;--e-row:rgba(255,255,255,.04);--e-ln:rgba(255,255,255,.12);--e-ln2:rgba(255,255,255,.28);--e-tap:#8c8c8c;
  --e-t1:#eeeeee;--e-t2:#b4b4b4;--e-t3:#9a9a9a;--e-cur:#283152;--e-curb:#8FB2F2;--e-acc:#C4B8F4;--e-onacc:#1a1a1a;--e-link:#8FB2F2;--e-gold:#C2AE98;
  --e-err:#F2B8B5;--e-dim:rgba(0,0,0,.32);--e-sh:0 14px 30px rgba(0,0,0,.55);--e-scn:rgba(255,255,255,.06);--e-chb:rgba(17,17,17,.88)}
.pf.ve-m .ph.lt,.ve-m-L{--e-bg:#F9F9F9;--e-pn:#FFFFFF;--e-row:#FFFFFF;--e-ln:rgba(0,0,0,.12);--e-ln2:rgba(0,0,0,.30);--e-tap:#7a7a7a;
  --e-t1:#202020;--e-t2:#646464;--e-t3:#6b6b6b;--e-cur:#ECEEF7;--e-curb:#3A4A8C;--e-acc:#4B3AA6;--e-onacc:#FFFFFF;--e-link:#3A4A8C;--e-gold:#76685A;
  --e-err:#B3261E;--e-dim:rgba(0,0,0,.32);--e-sh:0 10px 24px rgba(0,0,0,.14);--e-scn:rgba(0,0,0,.05);--e-chb:rgba(255,255,255,.94)}
.pf.ve-m .ph.dk{background:#111111!important}
.pf.ve-m .ph.lt{background:#F9F9F9!important}
.pf.ve-m .ph.dk .v4-v,.ve-m-D.v4-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#9a9a9a;--v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-in:#1a1a1a;--v4-row:rgba(255,255,255,.04);
  --v4-ln:rgba(255,255,255,.12);--v4-ln2:#8c8c8c;--v4-gold:#C2AE98;--v4-danger:#F2B8B5}
.pf.ve-m .ph.lt .v4-v,.ve-m-L.v4-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-pn:#FFFFFF;--v4-solid:#FFFFFF;--v4-in:#FFFFFF;--v4-row:#FFFFFF;
  --v4-ln:rgba(0,0,0,.12);--v4-ln2:#7a7a7a;--v4-gold:#76685A;--v4-danger:#B3261E}
/* 입력 포커스 = 앱 보라(테 · 라벨 · 커서) — 키트의 금 테를 덮는다 */
.ve-m .v4-in.on{border-color:var(--e-acc)}.ve-m .v4-in.on .lb{color:var(--e-acc)}.ve-m .v4-in .cur{background:var(--e-acc)}
.ve-m .v4-in .lb{background:var(--e-pn)}
.ve-m .ph{user-select:none;-webkit-user-select:none}
.ve-m .scr{background:transparent}
.ve-m-s{position:absolute;inset:0;background:var(--e-bg);font-family:var(--fs);color:var(--e-t1);font-size:11px;line-height:1.45;overflow:hidden}
.ve-m-s button{font:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer}
.ve-m [data-vem-go],.ve-m [data-vex-go]{cursor:pointer}
.ve-m-bd{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}

/* 위 막대 — 2단 머리(상위 이름 작은 회색 세리프 / 지금 이름 흰 세리프) */
.ve-m-top{position:absolute;left:0;right:0;top:24px;height:50px;display:flex;align-items:center;padding:0 4px;z-index:3;box-sizing:border-box}
.ve-m-top .ld,.ve-m-top .ib{width:38px;height:38px;display:grid;place-items:center;flex:none;color:var(--e-t1)}
.ve-m-top .ib{color:var(--e-t2)}
.ve-m-top .tt{flex:1;min-width:0;line-height:1.2;padding-left:9px;margin-left:2px;border-left:1px solid var(--e-ln)}
.ve-m-top .tt small{display:block;font:400 9px/1.3 var(--fsr);color:var(--e-t3);letter-spacing:.06em}
.ve-m-top .tt b{display:block;font:400 15px/1.3 var(--fsr);color:var(--e-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-m-top .sv{display:flex;align-items:center;gap:3px;font-size:9.5px;color:var(--e-t2);padding:0 6px;flex:none;position:relative}

/* 의뢰 목록 문법 — 짙은 반투명 행 + 1px 테, 지금 = ▶ + 남청 띠 */
.ve-m-list{position:relative;margin:0 12px}
.ve-m-row{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 4px 4px 14px;background:var(--e-row);border:1px solid var(--e-ln);box-sizing:border-box;overflow:hidden}
.ve-m-row+.ve-m-row{margin-top:4px}
.ve-m-row .ico{width:20px;display:grid;place-items:center;color:var(--e-t2);flex:none}
.ve-m-row .tx{flex:1;min-width:0}
.ve-m-row .tx b{display:block;font:400 13px/1.3 var(--fsr);color:var(--e-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-m-row .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--e-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-m-row .end{font-size:9.5px;color:var(--e-t2);flex:none;display:flex;align-items:baseline;gap:4px}
.ve-m-row .end .v4-num{font-size:22px}
.ve-m-row .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--e-t2);flex:none}
.ve-m-row.cur{background:var(--e-cur);box-shadow:inset 3px 0 0 var(--e-curb)}
.ve-m-tri{position:absolute;left:7px;top:50%;margin-top:-3.5px;width:0;height:0;border-left:5px solid var(--e-curb);border-top:3.5px solid transparent;border-bottom:3.5px solid transparent}
.ve-m-lk{color:var(--e-link);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.ve-m-cnt{display:flex;align-items:baseline;gap:6px;padding:10px 16px 8px;font-size:10px;color:var(--e-t2)}
.ve-m-cnt .v4-num{font-size:26px;margin-right:8px}
.ve-m-sec{padding:6px 16px 6px;font:400 13px/1.3 var(--fsr);color:var(--e-t1)}
.ve-m-cont{margin:0 12px 10px;padding:9px 12px 10px;background:var(--e-row);border:1px solid var(--e-ln)}
.ve-m-cont small{display:flex;align-items:center;gap:5px;font-size:9.5px;color:var(--e-t2);margin-bottom:3px}
.ve-m-cont small i{width:5px;height:5px;border-radius:50%;background:var(--e-gold);display:inline-block}
.ve-m-cont div{font:400 11.5px/1.55 var(--fsr)}
.ve-m-cont div b{font:600 9.5px var(--fs);margin-right:5px;color:var(--e-t2)}
.ve-m-shelf{display:flex;gap:11px;padding:4px 13px 0}
.ve-m-bk{width:80px;flex:none}
.ve-m-bk .cv{display:block;border:1px solid var(--e-ln2);line-height:0}
.ve-m-bk b{display:block;font-weight:400;font-size:11px;line-height:1.3;margin-top:5px}
.ve-m-bk i{display:block;font-style:normal;font-size:9px;color:var(--e-t2);margin-top:1px}
.ve-m-fab{position:absolute;right:13px;bottom:16px;z-index:3}
.v4-v .v4-pill.ve-m-fab>span{height:42px;padding:0 24px}
.ve-m-ovh{display:flex;gap:10px;padding:12px 14px 10px}
.ve-m-ovh .cv{width:88px;height:50px;flex:none;line-height:0;border:1px solid var(--e-ln2);overflow:hidden}
.ve-m-ovh b{display:block;font:400 16px/1.25 var(--fsr)}
.ve-m-ovh span{display:block;font-size:10px;color:var(--e-t2);margin-top:2px}

/* 덮개 · 시트 · 확인 창 · 메뉴 · 알림 */
.ve-m-dim{position:absolute;inset:0;background:var(--e-dim);z-index:4;opacity:0;pointer-events:none}
.ve-m-sheet{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--e-pn);border-top:1px solid var(--e-ln2);padding:8px 16px 16px;transform:translateY(105%);box-shadow:var(--e-sh)}
.ve-m-sheet .hdl{display:block;width:32px;height:3px;background:var(--e-ln2);margin:0 auto 10px}
.ve-m-h2 small{display:block;font:400 9px/1.3 var(--fsr);color:var(--e-t3);letter-spacing:.06em}
.ve-m-h2 b{display:block;font:400 17px/1.35 var(--fsr);margin-bottom:10px}
.ve-m-sheet .acts{display:flex;gap:8px;margin-top:14px;align-items:center}.ve-m-sheet .acts.half>.v4-pill{flex:1}.ve-m-sheet .acts.half>.v4-pill>span{width:100%;box-sizing:border-box}
.ve-m-sheet .acts .sp{flex:1}
.ve-m-dlg{position:absolute;left:20px;right:20px;top:206px;z-index:5;background:var(--e-pn);border:1px solid var(--e-ln2);box-shadow:var(--e-sh);opacity:0;pointer-events:none;padding:16px 14px 12px}
.ve-m-dlg h4{margin:0;font:400 15px/1.45 var(--fsr);color:var(--e-t1)}
.ve-m-dlg p{margin:8px 0 0;font-size:11px;line-height:1.6;color:var(--e-t2)}
.ve-m-dlg .acts{display:flex;justify-content:flex-end;gap:8px;margin-top:14px}
.ve-m-dlg .v4-pill.dg>span{color:var(--e-err)}
.ve-m-menu{position:absolute;right:14px;top:150px;width:160px;z-index:6;background:var(--e-pn);border:1px solid var(--e-ln2);box-shadow:var(--e-sh);opacity:0;transform-origin:100% 0;padding:4px 0}
.ve-m-menu .r{position:relative;height:38px;display:flex;align-items:center;gap:10px;padding:0 12px;font-size:11.5px}
.ve-m-menu .r svg{color:var(--e-t2)}
.ve-m-toast{opacity:0;pointer-events:none}
.ve-m-toast .rl{transform-origin:50% 50%}
.ve-m .v4-toast{box-shadow:0 0 0 0 transparent}
.ve-m-txb{height:38px;padding:0 10px;display:inline-flex;align-items:center;font-size:11.5px;color:var(--e-t1)}

/* ── 원고: 대화 자막 문법 ── */
.ve-m-ms{position:absolute;left:0;right:0;top:74px;bottom:118px;overflow:hidden}
.ve-m-old{position:absolute;left:0;right:0;bottom:0;padding:0 12px 6px;display:flex;flex-direction:column;gap:9px}
.ve-m-new{position:absolute;left:12px;right:12px;bottom:6px}
.ve-m-sub{display:flex;gap:9px;align-items:flex-start}
.ve-m-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px var(--e-ln2);background:#2b2b30;display:grid;place-items:center;font:400 12px var(--fsr);color:#d6d6da;line-height:0}
.ve-m-av svg{display:block;width:100%;height:100%}
.ve-m-sub .cl{flex:1;min-width:0;border-left:1px solid var(--e-ln2);padding:0 0 1px 9px}
.ve-m-sub .nm{display:block;font:400 12px/1.35 var(--fsr);color:var(--e-t1);letter-spacing:.02em}
.ve-m-sub .tx{display:block;font-size:12px;line-height:1.55;color:var(--e-t1);margin-top:1px}
.ve-m-dr{border:1px dashed var(--e-tap);padding:6px 10px;font-size:11px;line-height:1.5;color:var(--e-t2)}
.ve-m-sc{padding:7px 10px;font:400 12px/1.5 var(--fsr);color:var(--e-t1);background:var(--e-scn)}
.ve-m-cp{position:absolute;left:0;right:0;bottom:0;height:118px;padding:8px 10px 10px;box-sizing:border-box;border-top:1px solid var(--e-ln);background:var(--e-bg);z-index:3}
.ve-m-mode{display:flex;gap:6px;margin-bottom:6px}
.ve-m-mode .v4-pill>span{height:36px;padding:0 16px;font-size:11px}
.ve-m-mode .v4-pill{clip-path:polygon(9px 0,calc(100% - 9px) 0,100% 50%,calc(100% - 9px) 100%,9px 100%,0 50%)}
.ve-m-mode .v4-pill>span{clip-path:polygon(8.5px 0,calc(100% - 8.5px) 0,100% 50%,calc(100% - 8.5px) 100%,8.5px 100%,0 50%)}
.ve-m-mode .v4-pill>span::before{left:8px}.ve-m-mode .v4-pill>span::after{right:8px}
.ve-m-ir{display:flex;align-items:center;gap:8px}
.ve-m-who{position:relative;width:38px;height:38px;display:grid;place-items:center;flex:none}
.ve-m-who .ve-m-av{position:absolute;left:5px;top:5px;box-shadow:0 0 0 2px var(--e-bg),0 0 0 3.6px var(--e-acc)}
.ve-m-fd{flex:1;min-width:0;height:38px;border:1px solid var(--e-tap);display:flex;align-items:center;padding:0 10px;font-size:11.5px;box-sizing:border-box;position:relative}
.ve-m-fd .pt{color:var(--e-t3);position:absolute;left:10px;right:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-m-fd .cur{display:inline-block;width:1px;height:14px;background:var(--e-acc);vertical-align:-3px;margin-left:1px}
.ve-m-snd{position:relative;width:38px;height:38px;display:grid;place-items:center;flex:none;color:var(--e-t3)}
.ve-m-snd .on{position:absolute;inset:0;display:grid;place-items:center;background:var(--e-acc);color:var(--e-onacc)}
.ve-m-chs{position:absolute;right:10px;bottom:126px;width:186px;z-index:6;display:flex;flex-direction:column;gap:4px;align-items:stretch}
.ve-m-chs .ml{font:400 9.5px/1.3 var(--fsr);color:var(--e-t2);text-align:right;padding:4px 2px 0}
.ve-m-ch{position:relative;height:38px;display:flex;align-items:center;gap:8px;padding:0 10px 0 8px;background:var(--e-chb);border:1px solid var(--e-ln2);box-sizing:border-box;font-size:11.5px}
.ve-m-ch .ve-m-av{width:24px;height:24px;font-size:10.5px}
.ve-m-ch .ico{width:24px;display:grid;place-items:center;color:var(--e-t2)}
.ve-m-ch .tx{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-m-ch .ck{color:var(--e-acc);display:grid;place-items:center}
.ve-m-ch.now{border-color:var(--e-acc)}

/* ── 추리 보드: 단서판 문법(숯빛 판 · 찢긴 쪽지 · 흰 테 사진 · 양 끝 원 점선) ── */
.ve-m-board{position:absolute;left:0;right:0;top:74px;bottom:0;background:#1c1c1e;overflow:hidden}
.ve-m-pin{position:absolute;filter:drop-shadow(0 2px 3px rgba(0,0,0,.55))}
.ve-m-pp{background:#E9E6DF;color:#202020;padding:8px 10px 10px;font-size:11px;line-height:1.45;box-sizing:border-box;height:100%}
.ve-m-pp .k{display:block;font-size:9px;color:#5a5a5a;margin-bottom:2px;letter-spacing:.04em}
.ve-m-ph{background:#F2F1EE;padding:4px 4px 0;box-sizing:border-box;color:#202020}
.ve-m-ph .im{display:block;line-height:0;overflow:hidden}
.ve-m-ph .cp{display:block;padding:4px 2px 5px;font:400 11px/1.25 var(--fsr)}
.ve-m-ph .cp i{display:block;font:400 9px/1.3 var(--fs);color:#5a5a5a;font-style:normal}
.ve-m-pin.sel .ve-m-ph{box-shadow:0 0 0 1.5px var(--e-acc)}
.ve-m-dl{position:absolute;height:3px;margin-top:-1.5px;transform-origin:0 50%;pointer-events:none}
.ve-m-dl .d{position:absolute;inset:0;background:radial-gradient(circle at 1.5px 1.5px,rgba(238,238,238,.7) 1px,transparent 1.3px) 0 0/4px 3px repeat-x}
.ve-m-dc{position:absolute;width:7px;height:7px;margin:-3.5px 0 0 -3.5px;border-radius:50%;border:1px solid rgba(238,238,238,.75);background:#1c1c1e;box-sizing:border-box;pointer-events:none}
.ve-m-lt{position:absolute;font-size:9px;color:#b4b4b4;transform:translate(-50%,-100%);white-space:nowrap;padding-bottom:2px}
.ve-m-lg{position:absolute;left:10px;right:10px;top:82px;z-index:3;display:flex;align-items:center;gap:6px;padding:2px 2px 2px 12px;background:var(--e-pn);border:1px solid var(--e-acc);font-size:11px;min-height:42px;box-sizing:border-box}
.ve-m-lg b{flex:1;font-weight:400;line-height:1.4}
.ve-m-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
.ve-m-chips span{height:30px;padding:0 10px;display:inline-flex;align-items:center;border:1px solid var(--e-ln2);font-size:10.5px;color:var(--e-t2);box-sizing:border-box}
.ve-m-pair{font:400 13px/1.4 var(--fsr);margin:-4px 0 4px}
.ve-m-pair i{font-style:normal;color:var(--e-t2);margin:0 6px}
.ve-m-q{font-size:10.5px;line-height:1.55;color:var(--e-t2);margin-bottom:12px}

/* ── 위키: 기록 · 신문 문법(흰 종이 + 짙은 머리 띠) ── */
.ve-m-srch{display:flex;align-items:center;gap:8px;height:38px;margin:10px 12px 0;padding:0 12px;border:1px solid var(--e-tap);color:var(--e-t3);font-size:11px;box-sizing:border-box}
.ve-m-wch{display:flex;gap:6px;padding:8px 12px 10px;overflow:hidden}
.ve-m-wch span{height:30px;display:flex;align-items:center;gap:4px;padding:0 11px;border:1px solid var(--e-ln2);font-size:10.5px;color:var(--e-t2);white-space:nowrap;flex:none;box-sizing:border-box}
.ve-m-wch span.on{color:var(--e-t1);border-color:var(--e-t1)}
.ve-m-cards{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 12px}
.ve-m-card{background:var(--e-row);border:1px solid var(--e-ln);padding:8px 9px 9px;min-height:84px;box-sizing:border-box;overflow:hidden}
.ve-m-card small{display:flex;align-items:center;gap:4px;font-size:9px;color:var(--e-t2)}
.ve-m-card b{display:block;font:400 13px/1.3 var(--fsr);margin:3px 0 2px}
.ve-m-card span{display:block;font-size:9.5px;line-height:1.45;color:var(--e-t2)}
.ve-m-doc{position:absolute;left:10px;right:10px;top:84px;bottom:0;color:#202020}
.ve-m-doc .bnd{position:relative;height:30px;background:#283152;color:#B9C3E0;font-size:9.5px;display:flex;align-items:center;gap:6px;padding:0 12px;letter-spacing:.03em}
.ve-m-doc .bnd svg{color:#EEEEEE}
.ve-m-doc .bnd b{font-weight:400;color:#EEEEEE}
.ve-m-doc .bdy{position:absolute;left:0;right:0;top:30px;bottom:0;background:#FCFCFC;border:1px solid rgba(0,0,0,.12);border-top:0;box-sizing:border-box}
.ve-m-doc .dh{display:flex;gap:10px;align-items:flex-start;padding:12px 12px 10px}
.ve-m-doc .dh .pt{width:57px;height:57px;flex:none;border:1px solid rgba(0,0,0,.2);line-height:0;overflow:hidden}
.ve-m-doc .dh b{display:block;font:400 17px/1.25 var(--fsr)}
.ve-m-doc .dh span{display:block;font-size:10px;color:#646464;margin-top:3px;line-height:1.5}
.ve-m-ib{display:grid;grid-template-columns:62px 1fr;gap:5px 8px;font-size:11px;margin:0 12px;padding:8px 0 10px 10px;border-left:1px solid #A08F7C}
.ve-m-ib i{font-style:normal;color:#646464}
.ve-m-doc p{margin:10px 12px 0;font:400 11.5px/1.7 var(--fsr)}
.ve-m-doc .ve-m-lk{color:#3A4A8C}
.ve-m-ly{position:absolute;inset:0}

/* ── 패널: 서랍(커버) · 캐릭터 레일(펼친 화면) ── */
.ve-m-drw{position:absolute;left:0;top:0;bottom:0;width:240px;z-index:5;background:var(--e-pn);border-right:1px solid var(--e-ln2);padding:36px 0 10px;box-sizing:border-box;transform:translateX(-102%)}
.ve-m-drw .hd{font:600 18px/1.3 var(--fsr);padding:0 18px 12px}
.ve-m-drw hr{border:0;height:1px;background:var(--e-ln);margin:6px 14px}
.ve-m-di{position:relative;height:46px;display:flex;align-items:center;gap:12px;margin:0 10px;padding:0 10px 0 18px;font-size:12px}
.ve-m-di svg{color:var(--e-t2)}
.ve-m-di .tx{flex:1}
.ve-m-di .tr{font-size:9.5px;color:var(--e-t2)}
.ve-m-di.cur{background:var(--e-cur);box-shadow:inset 3px 0 0 var(--e-curb)}
.ve-m-di.cur .tx{font-weight:600}
.ve-m-di.cur svg{color:var(--e-curb)}
.ve-m-wd{position:absolute;inset:0;background:var(--e-bg);font-family:var(--fs);color:var(--e-t1);font-size:11px;overflow:hidden}
.ve-m-pan{position:absolute;left:0;top:0;bottom:0;width:214px;border-right:1px solid var(--e-ln);box-sizing:border-box;padding:16px 0 0}
.ve-m-pan .ph0{display:flex;gap:9px;align-items:center;padding:0 14px 10px}
.ve-m-pan .ph0 .cv{width:30px;height:40px;flex:none;line-height:0;border:1px solid var(--e-ln2);overflow:hidden}
.ve-m-pan .ph0 small{display:block;font:400 9px/1.3 var(--fsr);color:var(--e-t3);letter-spacing:.06em}
.ve-m-pan .ph0 b{display:block;font:400 14px/1.3 var(--fsr)}
.ve-m-pan .sr{display:flex;align-items:center;gap:8px;height:38px;margin:0 12px 8px;padding:0 10px;border:1px solid var(--e-tap);font-size:10.5px;color:var(--e-t3);box-sizing:border-box}
.ve-m-rail{position:relative}
.ve-m-ri{position:relative;height:38px;display:flex;align-items:center;gap:10px;padding:0 12px 0 14px;font-size:11.5px;z-index:1}
.ve-m-ri .o{width:25px;height:25px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px var(--e-ln2);color:var(--e-t2);flex:none;background:var(--e-bg)}
.ve-m-ri .tx{flex:1}
.ve-m-ri .tr{font-size:9.5px;color:var(--e-t2)}
.ve-m-ri.on .o{color:var(--e-t1)}
.ve-m-ri.on .tx{font-weight:600}
.ve-m-rk{position:absolute;left:0;right:0;top:0;height:38px;pointer-events:none;z-index:0}
.ve-m-rk .tl{position:absolute;left:26px;right:0;top:4px;bottom:4px;background:linear-gradient(90deg,rgba(40,49,82,.95),rgba(40,49,82,.5) 45%,rgba(40,49,82,0))}
.ph.lt .ve-m-rk .tl{background:linear-gradient(90deg,#ECEEF7,rgba(236,238,247,.6) 45%,rgba(236,238,247,0))}
.ve-m-rk .rg{position:absolute;left:12px;top:5.5px;width:27px;height:27px;border-radius:50%;box-shadow:inset 0 0 0 1.5px var(--e-curb);box-sizing:border-box;z-index:2}
.ve-m-pan .lb{font-size:9.5px;color:var(--e-t3);padding:10px 16px 4px;letter-spacing:.04em}
.ve-m-pd{height:32px;display:flex;align-items:center;gap:10px;padding:0 14px 0 16px;font-size:11px;color:var(--e-t2)}
.ve-m-pd .n{width:14px;font:400 11px var(--fsr);color:var(--e-t3);text-align:right}
.ve-m-pd .w{width:5px;height:5px;border-radius:50%;background:var(--e-gold);margin-left:auto}
.ve-m-wc{position:absolute;left:214px;right:0;top:0;bottom:0}
.ve-m-wc .ve-m-top{top:4px}
.ve-m-wc .ve-m-list{position:absolute;left:0;right:0;top:66px}

/* 효과 무대 공통 */
.ve-m .lqt{position:absolute;inset:0}
.ve-m .lqt.ve-m-off{display:none}
.ve-m-hm .lqst{position:absolute;left:0;right:0;top:0;height:420px}
.ve-m-hm .hmplus{display:none}
.ve-m-hui{position:absolute;left:0;right:0;bottom:0;padding:0 18px 18px;opacity:var(--uio,1);z-index:2}
.ve-m-hui b{display:block;font:400 19px/1.3 var(--fsr);color:#eeeeee}
.ve-m-hui span{display:block;font-size:10.5px;color:#b4b4b4;margin-top:3px}
.ve-m-hui .ve-m-hrow{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.ve-m-hui .ar{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.ve-m-dots{display:flex;justify-content:center;align-items:center;gap:8px;margin-top:10px}
.ve-m-dots i{width:6px;height:6px;border-radius:50%;background:rgba(238,238,238,.35)}
.ve-m-dots i.on{background:#eeeeee}
.ve-m-htop{position:absolute;left:0;right:0;top:24px;height:50px;display:flex;justify-content:space-between;align-items:center;padding:0 4px;z-index:3;color:#eeeeee;opacity:var(--uio,1)}
.ve-m-htop span{width:38px;height:38px;display:grid;place-items:center}
.ve-m-frm{position:absolute;left:66px;top:96px;width:168px;height:224px}
.ve-m-frm .bk{position:absolute;inset:0;transform:translate(6px,-6px);border:1px solid rgba(238,238,238,.16)}
.ve-m-frm .fr{position:absolute;inset:0;border:1px solid rgba(238,238,238,.4);padding:9px;box-sizing:border-box;background:rgba(255,255,255,.03)}
.ve-m-frm .fr span{display:block;width:100%;height:100%;line-height:0;overflow:hidden}
.ve-m-band{position:absolute;left:0;right:0;top:220px;height:174px;z-index:6;opacity:0;pointer-events:none;background:#111111}
.ve-m-band .st6{position:absolute;inset:0}
.ve-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.ve-m-band .st6.lqon canvas{opacity:1}
.ve-m-band .st6 .fbr{position:absolute;inset:0;display:grid;place-items:center}
.ve-m-band .st6.lqon .fbr{opacity:0}
.ve-m[data-gnd=paper] .ve-m-band{background:#FCFCFC}
.ve-m .lqm6{position:absolute;pointer-events:none}
.ve-m .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%}
.ve-m .lqm6 [data-a]{position:absolute}
.ve-m-svline{position:absolute;height:1px;background:#A08F7C}
.ve-m .lqon .ve-m-svline{background:transparent}
.ve-m-sealw{width:139px;height:139px;position:relative}
.ve-m-sealw canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.ve-m-sealw canvas.on{opacity:1}
.ve-m-sealw .fb{position:absolute;inset:26px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#a33242,#6d1520);opacity:.9}
.ve-m-sealw canvas.on+.fb{display:none}
.ve-m-lock{position:absolute;left:0;right:0;top:100px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px;gap:8px}
.ve-m-lock b{font:400 16px/1.35 var(--fsr)}
.ve-m-lock p{margin:0;font-size:11px;line-height:1.6;color:var(--e-t2)}
.ve-m-vl{position:absolute;left:0;right:0;top:86px}
.ve-m-vl .nt{display:flex;align-items:flex-start;gap:6px;font-size:10px;color:var(--e-t2);padding:0 14px 8px;line-height:1.5}

/* 스플래시 */
.ve-m-sp{position:absolute;inset:0;overflow:hidden}
.ve-m-sp .home{position:absolute;inset:0;opacity:0;background:#111111}
.ve-m-sp .fg{position:absolute;inset:0;background:#1c1c1e}
.ve-m-sp.lt .fg{background:#F9F9F9}
.ve-m-sp .sys{position:absolute;inset:0;background:#111111}
.ve-m-sp.lt .sys{background:#F9F9F9}
.ve-m-sp .ve-m-pin{opacity:0}
.ve-m-sp .ve-m-pp{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:3px;padding:6px 10px 8px}
.ve-m-sp .ve-m-pp svg{color:#3a3a3a}
.ve-m-sp .ve-m-pp b{font:400 12px/1.2 var(--fsr);color:#202020}
.ve-m-sp.lt .ve-m-pin{filter:drop-shadow(0 1px 2px rgba(0,0,0,.22))}
.ve-m-sp.lt .ve-m-pp{box-shadow:inset 0 0 0 1px rgba(0,0,0,.10)}
.ve-m-sp .ve-m-dl .d{clip-path:inset(0 100% 0 0)}
.ve-m-sp.lt .ve-m-dl .d{background-image:radial-gradient(circle at 1.5px 1.5px,#6b6b6b 1px,transparent 1.3px)}
.ve-m-sp .ve-m-dc{opacity:0}
.ve-m-sp.lt .ve-m-dc{background:#F9F9F9;border-color:#6b6b6b}
.ve-m-sp .wd{position:absolute;left:0;right:0;top:372px;text-align:center;font:400 30px/38px var(--fsr);letter-spacing:.04em;color:#EEEEEE;opacity:0}
.ve-m-sp.lt .wd{color:#202020}
.ve-m-stills{display:flex;flex-wrap:wrap;gap:10px 8px;margin:6px 0 14px}
.ve-m-stills .st{width:102px;font-size:11px;line-height:1.4;color:var(--ink2)}
.ve-m-stills .st b{display:block;color:var(--ink);font-weight:600}
.ve-m-stills .pf{zoom:.34}
.ve-m-stills .pf .ph{box-shadow:0 0 0 2px var(--ln)}

/* 캡션 조작 */
figure.pf.ve-m figcaption > span b{display:inline;font-weight:600}
.ve-m-ctl{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.ve-m-ctl button{font:inherit;font-size:11.5px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:13px;padding:3px 11px;cursor:pointer}
.ve-m-ctl button.main{border-color:var(--ink)}
.ve-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.ve-m-scr{display:flex;align-items:center;gap:8px;margin:8px 0 2px;font-size:11.5px;color:var(--ink2)}
.ve-m-scr input{flex:1;min-width:0;accent-color:var(--ink)}
.ve-m-scr output{width:52px;text-align:right;font-variant-numeric:tabular-nums;color:var(--ink)}
.ve-m-rmn,.ve-m-cp2,.ve-m-nt,.ve-m-tt,p.ve-m-cx{font-size:11.5px;color:var(--ink2);margin:6px 0 0;line-height:1.55}
.ve-m-tt{color:var(--ink);font-weight:600;margin-top:10px}
.ve-m-rmn b{color:var(--ink)}
figure.pf.ve-m figcaption :is(.ve-m-nt,.ve-m-rmn,span) b{display:inline;font-size:inherit}
p.ve-m-cx code{font-size:10.5px;word-break:break-word}
table.ve-m-tb{border-collapse:collapse;width:100%;font-size:11px;margin-top:4px}
table.ve-m-tb td,table.ve-m-tb th{border-top:1px solid var(--hl);padding:3px 5px;text-align:left;vertical-align:top}
table.ve-m-tb th{color:var(--ink2);font-weight:600}
table.ve-m-tb td.ms{white-space:nowrap;font-variant-numeric:tabular-nums}
.pf.ve-m figcaption{max-width:300px}
figure.pf.wide.ve-m figcaption{max-width:640px}
.ve-m-ref{font-size:12.5px;line-height:1.7;max-width:1000px}
.ve-m-ref ul{margin:4px 0 0;padding-left:18px}
.ve-m-ref h3{font-size:14px;margin:18px 0 4px}
table.ve-m-tk td:first-child code{white-space:nowrap}
table.ve-m-tk{border-collapse:collapse;font-size:12px;width:100%;max-width:1120px;margin:10px 0}
table.ve-m-tk td,table.ve-m-tk th{border-top:1px solid var(--hl);padding:5px 7px;text-align:left;vertical-align:top}
table.ve-m-tk th{font-size:11.5px;color:var(--ink2);font-weight:600}
table.ve-m-tk code{font-size:11px}
.ve-m-say{font-size:11px;color:var(--ink2);margin:4px 0 0;min-height:1.4em}
"""


# ═════════════════════════ 화면 조각 ═════════════════════════
def scr(inner, cls=""):
    return f'<div class="v4-v v4-s ve-m-s{(" " + cls) if cls else ""}">{inner}</div>'


def vtop(title, small="", lead="menu", right=(), status="", lead_attrs="", cls="", after=""):
    ld = f'<span class="ld" {lead_attrs}>{ic(lead, 18, 1.5)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    st = f'<span class="sv">{ic("vem_cloud", 12, 1.5)}{status}</span>' if status else ""
    rt = "".join(f'<span class="ib">{ic(r, 18, 1.5)}</span>' for r in right)
    return f'<div class="ve-m-top{(" " + cls) if cls else ""}">{ld}<span class="tt">{sm}<b>{title}</b></span>{st}{rt}{after}</div>'


def library(extra=""):
    books = [("은빛 궁전의 밤", "palace", "오늘 9:12"), ("왕립 감찰원 기록", "archive", "어제 21:40"), ("동쪽 회랑의 편지", "letters", "12월 14일")]
    bk = "".join(f'<div class="ve-m-bk"><span class="cv">{art(k, 78, 104)}</span><b>{t}</b><i>{d}</i></div>' for t, k, d in books)
    return scr(vtop("서재", "CIVILIGHT", "menu", ("vem_fopen",))
               + f'<div class="ve-m-bd"><div class="ve-m-cnt">진행 중 {num(3)}보관 {num(1)}</div>'
               + '<div class="ve-m-cont"><small><i></i>이어 쓰기 · 은빛 궁전의 밤 · 2장</small><div><b>리안</b>자물쇠는 처음부터 잠겨 있었군요.</div></div>'
               + f'<div class="ve-m-sec">진행 중</div><div class="ve-m-shelf">{bk}</div></div>' + extra)


def overview(lead="back", lead_attrs=""):
    rows = [("원고", "장", 6, "quill"), ("위키", "문서", 9, "wiki"), ("추리 보드", "카드", 6, "nodes")]
    rw = "".join(f'<div class="ve-m-row"><span class="ico">{ic(k, 17, 1.5)}</span><span class="tx"><b>{t}</b></span>'
                 f'<span class="end">{u}{num(n)}</span><span class="ico">{ic("chevr", 15, 1.5)}</span></div>' for t, u, n, k in rows)
    return (vtop("은빛 궁전의 밤", "개요", lead, ("more",), "저장됨", lead_attrs=lead_attrs)
            + '<div class="ve-m-bd"><div class="ve-m-ovh"><span class="cv">' + art("palace", 88, 50) + '</span>'
            + '<span style="flex:1;min-width:0"><b>은빛 궁전의 밤</b><span>연회 다음 날 아침, 은 식기 넷이 사라졌다.</span></span></div>'
            + '<div class="ve-m-cont"><small><i></i>이어 쓰기 · 2장 · 사라진 은 식기</small><div><b>리안</b>자물쇠는 처음부터 잠겨 있었군요.</div></div>'
            + f'<div class="ve-m-list">{rw}</div></div>')


def home_ui(go=""):
    g = f' data-vex-go="{go}"' if go else ""
    return (f'<div class="ve-m-htop"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
            f'<div class="ve-m-hui"><b>은빛 궁전의 밤</b><span>연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘 9:12</span>'
            f'<div class="ve-m-hrow"><span class="ar">{ic("chev", 18, 1.8, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs=g)}'
            f'<span class="ar">{ic("chevr", 18, 1.8)}</span></div><div class="ve-m-dots"><i class="on"></i><i></i><i></i><i></i></div></div>')


def home_still():
    return (f'<div class="ve-m-frm"><i class="bk"></i><div class="fr"><span>{art("palace", 148, 204)}</span></div></div>' + home_ui())


# ── 원고 조각 ──
PORT = {"에드먼드 그레이": "butler", "리안": "detective", "마거릿 인": "maid", "왕비 엘리너": None}


def av(name, size=None):
    kind = PORT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="ve-m-av"{st}>{inner}</span>'


def sub_line(who, text, cls=""):
    return (f'<div class="ve-m-sub{(" " + cls) if cls else ""}">{av(who)}<div class="cl"><span class="nm">{who}</span>'
            f'<span class="tx">{text}</span></div></div>')


def ms_blocks():
    return ('<div class="ve-m-sc">연회 다음 날 아침, <span class="ve-m-lk">식기장</span> 앞</div>'
            '<div class="ve-m-dr">마거릿이 빈 칸을 가리키며 한 걸음 물러선다.</div>'
            + sub_line("마거릿 인", "어젯밤 마지막으로 문을 닫은 건 분명 저예요.")
            + sub_line("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다.")
            + '<div class="ve-m-dr">리안이 자물쇠를 들여다보다 <span class="ve-m-lk">동쪽 회랑</span> 쪽 창을 돌아본다.</div>'
            + sub_line("리안", "자물쇠는 처음부터 잠겨 있었군요."))


def composer(who="리안", text="", who_b=None):
    modes = "".join(pill(n, "pr" if i == 0 else "") for i, n in enumerate(("대사", "지침", "장면")))
    if who_b:
        slot = (f'<span class="ve-m-who" data-vem-go="open"><span class="wA" style="position:absolute;inset:0">{av(who)}</span>'
                f'<span class="wB" style="position:absolute;inset:0;opacity:0">{av(who_b)}</span></span>')
        fd = (f'<span class="pt pA">{who}의 대사</span><span class="pt pB" style="opacity:0">{who_b}의 대사</span>')
    else:
        slot = f'<span class="ve-m-who">{av(who)}</span>'
        fd = (f'<span class="fi">{text}<span class="cur"></span></span><span class="pt fph" style="opacity:0">{who}의 대사</span>' if text
              else f'<span class="pt">{who}의 대사</span>')
    send = f'<span class="ve-m-snd">{ic("send", 17, 1.5)}' + (f'<span class="on">{ic("send", 17, 1.5)}</span>' if text else "") + "</span>"
    return (f'<div class="ve-m-cp"><div class="ve-m-mode">{modes}</div>'
            f'<div class="ve-m-ir">{slot}<div class="ve-m-fd">{fd}</div>{send}</div></div>')


def ms_top():
    return vtop("사라진 은 식기", "원고", "back", ("more",), "저장됨")


# ── 추리 보드 조각 ──
def note_el(cls, x, y, w, h, kind, text, seed=3, rot=0):
    tc = torn_clip(12, 1.8, seed, "all")
    return (f'<div class="ve-m-pin {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<div class="ve-m-pp" style="clip-path:{tc}"><span class="k">{kind}</span>{text}</div></div>')


def photo_el(cls, x, y, w, kind, name, role, rot=0, attrs=""):
    ih = int((w - 8) * .72)
    return (f'<div class="ve-m-pin {cls}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)" {attrs}>'
            f'<div class="ve-m-ph"><span class="im">{art(kind, w - 8, ih)}</span><span class="cp">{name}<i>{role}</i></span></div></div>')


def photo_h(w):
    return 4 + int((w - 8) * .72) + 33


def dash_line(cls, x1, y1, x2, y2, label="", circ=True):
    L = math.hypot(x2 - x1, y2 - y1)
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    out = f'<div class="ve-m-dl {cls}" style="left:{x1:.1f}px;top:{y1:.1f}px;width:{L:.1f}px;transform:rotate({a:.2f}deg)"><i class="d"></i></div>'
    if circ:
        out += f'<i class="ve-m-dc {cls}a" style="left:{x1:.1f}px;top:{y1:.1f}px"></i><i class="ve-m-dc {cls}b" style="left:{x2:.1f}px;top:{y2:.1f}px"></i>'
    if label:
        out += f'<span class="ve-m-lt {cls}t" style="left:{(x1 + x2) / 2:.1f}px;top:{(y1 + y2) / 2 - 3:.1f}px">{label}</span>'
    return out


def board_top():
    return vtop("추리 보드", "은빛 궁전의 밤", "menu", ("list",), "저장됨")


# ═════════════════════════ ① 스플래시 ═════════════════════════
# 시간표(ms) — 한 곳에서 정하고 트랙 · 멈춘 그림 · 표가 같이 쓴다
SP_SYS = (0, 100)
SP_PIN = [(100, 200), (190, 200), (280, 200)]          # ve.pin × 3, 90 간격
SP_DASH = [(480, 450), (570, 450)]                     # ve.dash 450, 90 간격
SP_WORD = (900, 200)
SP_FADE, SP_END = (1250, 350), 1600
SP_NW, SP_NH = 76, 48
SP_NOTES = [("원고", "quill", 17, 292, -2.0), ("위키", "wiki", 112, 176, 1.5), ("추리 보드", "nodes", 207, 292, -1.0)]


def _edge(cx, cy, tx, ty, w, h, pad=4):
    dx, dy = tx - cx, ty - cy
    sx = (w / 2 + pad) / abs(dx) if dx else 1e9
    sy = (h / 2 + pad) / abs(dy) if dy else 1e9
    s = min(sx, sy)
    return cx + dx * s, cy + dy * s


def _sp_lines():
    cs = [(x + SP_NW / 2, y + SP_NH / 2) for _, _, x, y, _ in SP_NOTES]
    out = []
    for i in range(2):
        (ax, ay), (bx, by) = cs[i], cs[i + 1]
        p1 = _edge(ax, ay, bx, by, SP_NW, SP_NH)
        p2 = _edge(bx, by, ax, ay, SP_NW, SP_NH)
        out.append((p1, p2))
    return out


SP_LINES = _sp_lines()


def sp_state(t):
    """t ms에서의 스플래시 상태(멈춘 그림용) — JS 트랙과 같은 곡선."""
    st = {"sys": 1 - ease("lin", (t - SP_SYS[0]) / SP_SYS[1])}
    for i, (t0, d) in enumerate(SP_PIN):
        p = ease("emd", (t - t0) / d)
        st[f"n{i}"] = (p, -6 * (1 - p))
    for i, (t0, d) in enumerate(SP_DASH):
        st[f"l{i}"] = 100 * (1 - ease("std", (t - t0) / d))
        st[f"c{i}a"] = ease("lin", (t - t0) / 100)
        pb = ease("std", (t - (t0 + d - 50)) / 150)
        st[f"c{i}b"] = (pb, .4 + .6 * pb)
    pw = ease("emd", (t - SP_WORD[0]) / SP_WORD[1])
    st["wd"] = (pw, 6 * (1 - pw))
    st["fg"] = 1 - ease("lin", (t - SP_FADE[0]) / SP_FADE[1])
    return st


def splash_markup(light=False, t=None):
    s = sp_state(t) if t is not None else None

    def sty(css):
        return f' style="{css}"' if s else ""
    notes = ""
    for i, (lab, icn, x, y, r) in enumerate(SP_NOTES):
        tc = torn_clip(12, 1.6, 7 + i, "all")
        extra = ""
        if s:
            o, dy = s[f"n{i}"]
            extra = f";opacity:{o:.3f};transform:translateY({dy:.2f}px) rotate({r}deg)"
        notes += (f'<div class="ve-m-pin n{i}" style="left:{x}px;top:{y}px;width:{SP_NW}px;height:{SP_NH}px;transform:rotate({r}deg){extra}">'
                  f'<div class="ve-m-pp" style="clip-path:{tc}">{ic(icn, 14, 1.4)}<b>{lab}</b></div></div>')
    lines = ""
    for i, ((x1, y1), (x2, y2)) in enumerate(SP_LINES):
        h = dash_line(f"l{i}", x1, y1, x2, y2).replace(f'class="ve-m-dc l{i}a"', f'class="ve-m-dc c{i}a"').replace(f'class="ve-m-dc l{i}b"', f'class="ve-m-dc c{i}b"')
        if s:
            h = h.replace('<i class="d"></i>', f'<i class="d" style="clip-path:inset(0 {s[f"l{i}"]:.2f}% 0 0)"></i>')
            h = h.replace(f'class="ve-m-dc c{i}a" style="', f'class="ve-m-dc c{i}a" style="opacity:{s[f"c{i}a"]:.3f};')
            ob, sc = s[f"c{i}b"]
            h = h.replace(f'class="ve-m-dc c{i}b" style="', f'class="ve-m-dc c{i}b" style="opacity:{ob:.3f};transform:scale({sc:.3f});')
        lines += h
    wd = ""
    if s:
        o, dy = s["wd"]
        wd = f' style="opacity:{o:.3f};transform:translateY({dy:.2f}px)"'
    return (f'<div class="ve-m-sp{" lt" if light else ""}"><div class="home"{sty(f"opacity:{1 - s["fg"]:.3f}") if s else ""}>{scr(home_still(), "ve-m-D")}</div>'
            f'<div class="fg"{sty(f"opacity:{s["fg"]:.3f}") if s else ""}><div class="sys"{sty(f"opacity:{s["sys"]:.3f}") if s else ""}></div>'
            f'{lines}{notes}<div class="wd"{wd}>Civilight</div></div></div>')


def splash_track():
    out = [S(".sys", [{"opacity": 1}, {"opacity": 0}], SP_SYS[0], SP_SYS[1], "lin", "out", lab="0 · 시스템 스플래시(먹 #111111 · 빈 아이콘) → 숯빛 판 #1c1c1e")]
    for i, (lab, _, _, _, r) in enumerate(SP_NOTES):
        t0, d = SP_PIN[i]
        out.append(S(f".n{i}", [{"opacity": 0, "transform": f"translateY(-6px) rotate({r}deg)", "filter": "drop-shadow(0 9px 9px rgba(0,0,0,0))"},
                                {"opacity": 1, "transform": f"translateY(0px) rotate({r}deg)", "filter": "drop-shadow(0 2px 3px rgba(0,0,0,.55))"}],
                     t0, d, "emd", "in", lab=f"① 쪽지 「{lab}」가 위 6dp에서 내려앉음 · 그림자가 가까워짐(ve.pin)"))
    for i, (t0, d) in enumerate(SP_DASH):
        out += [S(f".c{i}a", [{"opacity": 0}, {"opacity": 1}], t0, 100, "lin", "in", lab=("② 점선 시작 원" if i == 0 else None)),
                S(f".l{i} .d", [{"clipPath": "inset(0 100% 0 0)"}, {"clipPath": "inset(0 0% 0 0)"}], t0, d, "std", "in",
                  lab=("② 점선이 쪽지에서 쪽지로 그어짐(ve.dash 450)" if i == 0 else "② 둘째 점선(90 늦게)")),
                S(f".c{i}b", [{"opacity": 0, "transform": "scale(.4)"}, {"opacity": 1, "transform": "scale(1)"}], t0 + d - 50, 150, "std", "in",
                  lab=("② 닿는 쪽 끝 원이 맺힘" if i == 0 else None))]
    out += [S(".wd", [{"opacity": 0, "transform": "translateY(6px)"}, {"opacity": 1, "transform": "translateY(0px)"}], SP_WORD[0], SP_WORD[1], "emd", "in",
              lab="③ 「Civilight」 — 자막처럼 아래 6dp에서 올라오며 나타남"),
            S(".fg", [{"opacity": 1}, {"opacity": 0}], SP_FADE[0], SP_FADE[1], "lin", "out", lab="④ 사무소(앱 무대)로 교차 페이드 350(앱 SPLASH_CROSSFADE)"),
            S(".home", [{"opacity": 0}, {"opacity": 1}], SP_FADE[0], SP_FADE[1], "lin", "in")]
    return out


def splash_phone(light=False):
    fid = "spl" if light else "spd"
    tr = splash_track()
    if light:
        tr[0] = dict(tr[0], lab="0 · 시스템 스플래시(#F9F9F9) — 밝게는 판도 #F9F9F9(이음매 없음)")
        for s_ in tr:
            if s_["s"].startswith(".n"):
                s_["k"] = [dict(k, filter=k["filter"].replace("rgba(0,0,0,.55)", "rgba(0,0,0,.22)")) for k in s_["k"]]
    TR[fid] = {"play": tr}
    if light:
        label = "② 밝게 — #F9F9F9 판 위 같은 순서"
        sub = ("시스템 스플래시 splash_bg #F9F9F9와 첫 프레임을 같게 두려고 밝게에서는 판도 #F9F9F9(숯빛으로 바로 바뀌면 켜자마자 한 번 크게 어두워짐). "
               "쪽지는 같은 회백 종이 #E9E6DF + 1px 테, 점선 #6b6b6b, 글 #202020. 마지막 350ms에 어두운 사무소 무대로 넘어가는 건 지금 앱 밝게와 같다.")
    else:
        label = "① 어둡게(기본) — 숯빛 판 위 쪽지 셋 → 점선 → 「Civilight」 (새 효과)"
        sub = ("지금 앱의 액체 은 스플래시(SilverSplash) 자리를 바꾸는 안. 시스템 스플래시 먹 #111111 → 숯빛 판 #1c1c1e(100ms), 쪽지 셋이 90ms 간격으로 내려앉고, "
               "점선 둘이 이어지며, 가운데 「Civilight」가 올라온 뒤 사무소로 350ms 교차 페이드. <b>합 1600ms</b>(지금 앱 1600 + 350 = 1950보다 짧음). 강제 재생 · 반복 없음.")
    c = ctl(fid, [("play", "다시")], rm="장면 없이 첫 화면(앱 그대로 — 큰 연출이 꺼지면 SilverSplash 대신 InkDropScene, 그것도 동작 줄이기면 바로 끝남). 세 번째 칸이 그 판.",
            compose="Box { notes.forEachIndexed { i, n -> n.Modifier.graphicsLayer { translationY = -6.dp * (1 - p[i]); alpha = p[i]; shadowElevation = 2.dp } } · Canvas { drawLine(pathEffect = dashPathEffect(…), end = lerp(a, b, dash)) } } — Animatable 여럿을 LaunchedEffect 한 곳에서, 끝에 alpha 350",
            tables=[("play", "단계별 ms · 이징")] if not light else (), light=False)
    return fig(fid, splash_markup(light), label, sub, c, dark=not light, auto="play")


def splash_rm_phone():
    fid = "sprm"
    TR[fid] = {"play": [S(".fg", [{"opacity": 1}, {"opacity": 1}], 0, 400, "lin"),
                        S(".fg", [{"opacity": 1}, {"opacity": 0}], 400, 150, "lin", "out", lab="시스템 스플래시가 걷히면 바로 사무소(150 투명도)"),
                        S(".home", [{"opacity": 0}, {"opacity": 1}], 400, 150, "lin", "in")]}
    body = f'<div class="ve-m-sp"><div class="home">{scr(home_still(), "ve-m-D")}</div><div class="fg"><div class="sys"></div></div></div>'
    c = ctl(fid, [("play", "다시")], rm="이 판이 곧 동작 줄이기 판이다.", compose="if (Cv.reducedMotion) introDone = true — 장면을 그리지 않는다",
            tables=[("play", "순서")], note="쪽지 · 점선을 끝 그림으로 잠깐 보여 주지도 않는다 — 켤 때마다 보는 장면이라 짧을수록 낫고, 앱도 지금 그렇다.", light=False)
    return fig(fid, body, "③ 동작 줄이기 — 장면 없이 첫 화면",
               "시스템 「애니메이션 삭제」면 시스템 스플래시(#111111 · 빈 아이콘)가 걷힌 뒤 바로 사무소.", c, auto="play")


STILL_T = [(0, "시스템 스플래시"), (100, "숯빛 판"), (190, "첫 쪽지 내려앉는 중"), (300, "첫 쪽지 놓임"), (480, "쪽지 셋 · 점선 시작"),
           (700, "점선 그어지는 중"), (1020, "점선 둘 다 닿음"), (1100, "「Civilight」"), (1425, "교차 페이드 절반"), (1600, "사무소")]


def stills(light=False):
    out = []
    for t, cap in STILL_T:
        p = phone(splash_markup(light, t), "ink", not light, cls="v4 v4g-ink ve-m")
        out.append(f'<div class="st">{p}<b>{t}ms</b>{cap}</div>')
    return '<div class="ve-m-stills">' + "".join(out) + "</div>"


SPLASH_TIMES = [("0–100", "시스템 스플래시 → 숯빛 판", "투명도", "선형", "판도 #F9F9F9 — 바뀌는 것 없음", "그대로"),
                ("100–300 · 190–390 · 280–480", "쪽지 셋이 위 6dp에서 내려앉음(ve.pin × 3, 90 간격)", "위치 · 투명도 · 그림자", "강조 감속 <code>0.05, 0.7, 0.1, 1</code>", "그림자만 옅게(22%)", "없음"),
                ("480–930 · 570–1020", "점선 둘이 그어짐(ve.dash 450, 90 간격) · 시작 원 100 · 끝 원 150", "드러냄 · 투명도 · 크기", "표준 <code>0.2, 0, 0, 1</code>", "점선 #6b6b6b", "없음"),
                ("900–1100", "「Civilight」가 아래 6dp에서 올라옴", "위치 · 투명도", "강조 감속", "글 #202020", "없음"),
                ("1100–1250", "머묾(읽힘)", "—", "—", "같음", "없음"),
                ("1250–1600", "사무소(앱 무대)로 교차 페이드", "투명도", "선형(앱 SPLASH_CROSSFADE)", "밝음 → 어두운 무대", "시스템 스플래시 뒤 바로 사무소")]


def splash_notes():
    rows = "".join(f"<tr><td class=\"ms\">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>" for a, b, c, d, e, f in SPLASH_TIMES)
    return ('<div class="ve-m-ref"><h3>단계별 멈춘 그림 — 어둡게</h3>' + stills() + '<h3>단계별 멈춘 그림 — 밝게</h3>' + stills(True)
            + '<h3>시간표 — 합 1600ms (지금 앱 1600 + 350 = 1950)</h3><table class="ve-m-tk"><tr><th>ms</th><th>무엇이</th><th>속성</th><th>이징</th><th>밝게</th><th>동작 줄이기</th></tr>'
            + rows + '</table>'
            + '<h3>안드로이드 SplashScreen API — 지켜야 하는 것 (앱 코드 확인)</h3><ul>'
            '<li><b>시스템 스플래시는 바탕색 + 아이콘뿐.</b> 앱은 지금 아이콘을 투명(<code>splash_blank</code>)으로 두고 바탕만 쓴다(res values/themes.xml 4–7). 쪽지 · 점선 · 글자는 시스템 쪽에 그릴 수 없으므로 '
            '<b>앱 첫 프레임부터 Compose로</b> 그린다 — 지금 SilverSplash와 같은 자리(Root.kt 265–267 · 452–468), 같은 신호(onFade 때 첫 화면을 아래에 그리기 시작).</li>'
            '<li><b>어둡게 바탕이 조금 다르다.</b> 시스템 스플래시 = <code>splash_bg</code> #111111(values-night/themes.xml 5), E 판 = #1c1c1e. 0–100ms 선형으로 넘기면 거의 안 보인다(밝기 차 약 2%). '
            '<code>splash_bg</code>를 #1c1c1e로 바꾸면 이음매가 0이 되지만 이 색은 창 바탕(<code>android:windowBackground</code>, 같은 파일 3–4)도 겸해서 모든 화면이 그려지기 전 한 순간이 숯빛이 된다 — 바꾸지 않는 쪽을 권함.</li>'
            '<li><b>밝게는 판을 #F9F9F9로.</b> 시스템 스플래시(values/themes.xml 12 #F9F9F9)에서 숯빛 판으로 바로 가면 켜자마자 한 번 크게 어두워진다. 그래서 밝게는 같은 장면을 #F9F9F9 위에 그리고, '
            '마지막 350ms에 어두운 사무소 무대로 넘어간다(지금 앱 밝게도 같은 자리에서 어두워짐). <b>정해 주실 것</b>(아래).</li>'
            '<li><b>밝게 · 어둡게를 누가 고르나.</b> 시스템 스플래시는 시스템 밤 모드(values-night)로, 앱 장면은 앱 설정으로 고른다. 앱을 「어둡게」로 두고 시스템이 밝으면 #F9F9F9 → 숯빛 판으로 한 번 크게 바뀐다(지금 앱도 같음 — E가 새로 만드는 문제 아님).</li>'
            '<li><b>언제 나오나.</b> 액티비티를 처음 만들 때만(MainActivity.kt 51 · 54 <code>playIntro = firstLaunch</code>, Root.kt 196) — 회전 · 돌아오기에는 안 나온다. '
            '지금 앱은 탐정 테마 + 큰 연출일 때만 액체 은 스플래시, 아니면 「먹 한 방울」(Root.kt 250–252 · 265–267). E 스플래시는 액체 은 스플래시 자리만 바꾼다.</li>'
            '<li><b>강제 재생 · 건너뛰기 없음</b>(지금 앱 결정 그대로). 1600ms가 차가운 시작마다 더해진다 — 지금보다 350ms 짧다.</li>'
            '<li><b>아이콘 애니메이션(windowSplashScreenAnimatedIcon)</b>은 쓰지 않는다 — 시스템 쪽은 그대로 빈 아이콘.</li>'
            '<li><b>번쩍임 없음(WCAG 2.3.1)</b> — 밝기가 바뀌는 건 어둡게 0–100ms의 2%와 밝게 마지막 350ms 한 번뿐. 쪽지 셋 · 점선 둘은 위치 · 투명도 · 클립만.</li>'
            '<li><b>폴드8</b>: 쪽지 · 점선 · 글자는 계층 변환(위치 · 투명도 · 클립)과 작은 그림자뿐이라 비용이 거의 없다. 사무소 무대는 교차 페이드가 시작될 때(1250ms) 그리기 시작 — 지금 앱과 같은 순서. 프레임 · 시작 시간은 미측정.</li>'
            '<li><b>펼친 화면</b>: 쪽지 셋 · 점선 · 글자 묶음을 화면 가운데에 같은 dp 크기로 둔다(늘이지 않음). 커버와 같은 시간표.</li></ul>'
            '<p><b>참고안.</b> 게임 단서판의 「찢긴 회백 종이 카드 · 카드 사이 양 끝 원 점선」(sp-visual-survey V5 · sp-gap-fill-browser 1.2), 대화 자막(V1 · V2). '
            '쪽지 셋의 글은 앱의 세 도구 이름(원고 · 위키 · 추리 보드) — 게임 글 · 장미창 무늬 · 핀 그림은 넣지 않았다. '
            '<b>움직임 자체(쪽지가 내려앉음 · 점선이 그어짐)는 게임에서 확인하지 못했다</b> — 값은 브리프 3 E(ve.pin · ve.dash). 글꼴은 앱 명조(Noto Serif KR).</p></div>')


# ═════════════════════════ ② 모션 ═════════════════════════
TOKENS = [
    ("ve.line", "200", "강조 감속 — 새 줄은 아래 8dp → 0 + 투명도, 앞 줄은 같은 곡선으로 한 줄만큼 밀려 올라감", "200은 사다리 밖(앱 뒤로와 같은 수). 앱은 지금 animateItem() 기본 스프링(Editor.kt 511)", "원고 새 블록(대사 · 지침 · 장면)", "Modifier.animateItem(fadeInSpec = tween(200, EmphasizedDecelerate), placementSpec = tween(200, EmphasizedDecelerate)) + 새 줄 graphicsLayer { translationY = 8.dp * (1 - p) }", "앞 줄 즉시 · 새 줄 150 투명도", "(새 효과)"),
    ("ve.choice (이 모듈)", "150 + 30 간격", "표준 — 오른쪽 12dp에서 들어오며 투명도, 위에서부터 30ms씩(최대 6)", "150 = Short. 30 간격은 새 값", "원고 화자 고르기(오른쪽 세로 선택지)", "items.forEachIndexed { i, _ -> animateFloatAsState(…, tween(150, delayMillis = 30 * i, easing = Standard)) } → translationX · alpha", "150 투명도(한꺼번에)", "브리프에 없는 값 — 이 모듈에서 정함"),
    ("ve.pin", "200", "강조 감속 — 위 6dp → 0 + 투명도 + 그림자가 가까워짐(멀고 옅음 → 가깝고 진함)", "200 사다리 밖. 여럿이면 90 간격", "추리 보드 노드가 생길 때(메모 · 분기 · 문서 노드 N개)", "graphicsLayer { translationY = -6.dp * (1 - p); alpha = p; shadowElevation = lerp(8.dp, 2.dp, p) }", "150 투명도(자리 그대로)", "(새 효과)"),
    ("ve.dash", "450", "표준 — 점선이 한쪽 끝에서 다른 쪽으로, 시작 원 즉시(100) · 끝 원 150 맺힘", "450 = Long", "연결 — 큰 연출 꺼짐일 때만(켜지면 앱 은 줄이 대신) · 스플래시", "Canvas { drawLine(a, lerp(a, b, p), pathEffect = PathEffect.dashPathEffect(…)) }", "다 그린 선 150 투명도", "(새 효과)"),
    ("ve.unfold", "300 + 300(90 늦게)", "강조 감속 — 머리 띠가 위에서 아래로 드러나고, 90ms 뒤 종이 몸이 이어서", "300 = Medium. 앱 밀기 1/8 + 나타남 300 위에 겹쳐 돈다(Root.kt 403–405)", "위키 문서에 들어갈 때", "Box(Modifier.drawWithContent { clipRect(bottom = size.height * band) { … } }) · 몸은 같은 것을 delay 90", "앱 밀기 대신 150 교차 페이드, 종이는 다 펼친 채", "(새 효과)"),
    ("ve.sheet", "300 / 200", "오름 강조 감속 / 내림 강조 가속", "300 = Medium, 200 = 앱 뒤로와 같은 값. 앱은 머티리얼 시트 기본값(길이를 따로 정하지 않음)", "시트(새 프로젝트 · 관계 연결 · 노드 추가)", "AnimatedVisibility(slideInVertically(tween(300, EmphasizedDecelerate)) { it }, slideOutVertically(tween(200, EmphasizedAccelerate)) { it })", "150 투명도", "값 정함"),
    ("ve.dialog", "250 / 150", "강조 감속(0.96 → 1배 + 투명도) / 강조 가속", "250 사다리 밖 새 값, 150 = Short. 앱은 머티리얼 기본", "확인 창 · 메모 창", "Dialog 안 graphicsLayer { scaleX = s; scaleY = s; alpha = a } — Animatable(tween(250 / 150))", "150 투명도", "값 정함"),
    ("ve.menu", "150", "표준(투명도 + 0.96 → 1배, 오른쪽 위 기준)", "150 = Short", "⋮ 메뉴", "DropdownMenu 안 graphicsLayer { scale; alpha; transformOrigin = TransformOrigin(1f, 0f) }", "즉시", "값 정함"),
    ("ve.rule", "300", "표준 — 괘선이 가운데 마름모에서 양쪽으로 · 글 150 늦게 150", "300 = Medium", "괘선 알림(토스트)", "drawLine(…) 폭 = w * rule · Text(alpha)", "다 그린 선 · 글 150", "(새 효과)"),
    ("ve.cur (이 모듈)", "300", "강조 감속 — 레일 지금 고리 + 남청 빛 꼬리가 새 항목으로 옮겨 감. 꼬리 자체는 움직이지 않음", "300 = Medium. 앱은 바로 바뀜(ProjectPanel.kt 299 배경 · 막대)", "펼친 화면 패널", "val y by animateDpAsState(rowTop(selected), tween(300, EmphasizedDecelerate)) — 고리 · 꼬리를 한 Box로", "즉시", "브리프에 없는 값 — 이 모듈에서 정함"),
    ("ve.fold (이 모듈)", "200 + 300", "줄이 오른쪽 24dp로 빠짐 강조 가속 200 → 높이 접힘 표준 300", "200 · 300 모두 앱에 있는 수. 앱은 animateItem() 기본 스프링", "보관 · 삭제한 줄", "Modifier.animateItem(fadeOutSpec = tween(200, easing = EmphasizedAccelerate), placementSpec = tween(300, easing = Standard))", "즉시", "브리프에 없는 값 — 이 모듈에서 정함"),
    ("덮개", "200 / 150", "열기 · 닫기 표준. 검정 32% 하나(밝게 · 어둡게 같음) + 뒤 흐림 16dp(흐림을 쓸 수 있는 기기, 폴드8 포함). 흐림을 못 쓰는 기기만 40%", "앱 그대로(Backdrop.kt 59–87). 시안 그림은 흐림 없이 32%", "시트 · 창 · 메뉴 · 선택지 뒤", "앱 OverlayBackdropHost 그대로", "즉시", "앱 그대로"),
    ("rm", "0 / 150", "즉시 또는 투명도 150 선형", "앱 REDUCED_FADE 150(Moments.kt 63)", "모든 곳", "if (Cv.reducedMotion) snap() / fadeIn(tween(150))", "—", "앱 그대로"),
]


def tokens_table():
    head = "<tr><th>토큰</th><th>ms</th><th>곡선 · 모양</th><th>앱 CvMotion과 대조</th><th>쓰임</th><th>Compose</th><th>동작 줄이기</th><th>꼬리표</th></tr>"
    rows = "".join(f"<tr><td><code>{a}</code></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td><code>{f}</code></td><td>{g}</td><td>{h}</td></tr>" for a, b, c, d, e, f, g, h in TOKENS)
    return f'<table class="ve-m-tk">{head}{rows}</table>'


def dim_in(t=0, lab=True):
    return S(".ve-m-dim", [{"opacity": 0}, {"opacity": 1}], t, 200, "std", "in", lab="덮개 — 검정 32%(밝게 · 어둡게 같음), 200 표준(앱 Backdrop)" if lab else None)


def dim_out(t=0, lab=True):
    return S(".ve-m-dim", [{"opacity": 1}, {"opacity": 0}], t, 150, "std", "out", lab="덮개 걷힘 150(앱)" if lab else None)


# M1 원고 — 새 대사 = 자막 줄이 올라옴
NEWH = 52


def m_line():
    fid = "line"
    TR[fid] = {"send": [
        S(".ve-m-snd .on", [{"opacity": 1}, {"opacity": 0}], 40, 150, "std", "out", lab="보내기 단추 — 보라 → 꺼짐(글이 비었으므로)"),
        S(".fi", [{"opacity": 1}, {"opacity": 0}], 40, 100, "lin", "out", lab="입력칸 글이 비고 자리 글 「리안의 대사」"),
        S(".fph", [{"opacity": 0}, {"opacity": 1}], 140, 150, "lin", "in"),
        S(".ve-m-old", [{"transform": f"translateY({NEWH}px)"}, {"transform": "translateY(0px)"}], 80, 200, "emd", "", lab="앞 줄들이 한 줄만큼 밀려 올라감(ve.line 200)"),
        S(".ve-m-new", [{"opacity": 0, "transform": "translateY(8px)"}, {"opacity": 1, "transform": "translateY(0px)"}], 80, 200, "emd", "in", lab="새 대사가 아래 8dp에서 올라오며 나타남(ve.line)"),
    ]}
    body = scr(ms_top()
               + f'<div class="ve-m-ms"><div class="ve-m-old" style="padding-bottom:{NEWH + 6}px">{ms_blocks()}</div>'
               + f'<div class="ve-m-new">{sub_line("리안", "그럼 열쇠는 몇 개였죠?")}</div></div>'
               + composer("리안", "그럼 열쇠는 몇 개였죠?").replace('class="ve-m-snd"', 'class="ve-m-snd" data-vem-go="send"', 1))
    c = ctl(fid, [("send", "다시 · 보내기")], rm="앞 줄은 즉시 올라가고 새 줄만 150ms 투명도로.",
            compose="LazyColumn(reverseLayout = true) { items(blocks, key) { Modifier.animateItem(fadeInSpec = tween(200, EmphasizedDecelerate), placementSpec = tween(200, EmphasizedDecelerate)) } } + 새 줄 graphicsLayer { translationY = 8.dp * (1 - p) }",
            tables=[("send", "보내기 한 번")],
            note="앱 그대로(Editor.kt 3 · 258 · 468): 최신 블록이 아래, 보내면 맨 아래로. 앱은 지금 기본 animateItem()(스프링 나타남)이라 E는 길이 · 곡선만 정한다. 대사 = 판 없는 자막(초상 · 흰 세리프 이름 · 가는 세로 선 · 글), 역할 칸 없음. "
                 "지침 = 점선 테, 장면 = 옅은 띠(앱 자리 그대로). 지금 화자 = 보라 고리 2dp(Portraits 원고), 보내기 = 보라. 보내기 단추를 눌러도 다시 재생.")
    return fig(fid, body, "M1 · 원고 — 새 대사는 자막 줄처럼 올라옴 ve.line (새 효과)",
               "보내기를 누르면 앞 줄이 한 줄만큼 밀려 올라가고, 새 대사가 아래 8dp에서 올라오며 나타난다. 게임 대화 자막이 바뀌는 자리 — 판이 날아오지 않고 글줄이 제자리에 맺힌다.", c, auto="send")


# M2 원고 — 화자 고르기 = 오른쪽 세로 선택지
CHOICES = [("h", "이 장의 화자 · 최근 쓴 순"), ("p", "리안"), ("p", "에드먼드 그레이"), ("p", "마거릿 인"), ("h", "인물"), ("p", "왕비 엘리너"),
           ("i", "이름 없음", "vem_noname"), ("i", "새 인물…", "vem_padd")]


def m_choice():
    fid = "choice"
    rows, k = "", 0
    for ch in CHOICES:
        if ch[0] == "h":
            rows += f'<div class="ml r{k}">{ch[1]}</div>'
        elif ch[0] == "p":
            now = ch[1] == "리안"
            ck = f'<span class="ck">{ic("check", 15, 1.8)}</span>' if now else ""
            go = ' data-vem-go="pick"' if ch[1] == "에드먼드 그레이" else ""
            rows += f'<div class="ve-m-ch r{k}{" now" if now else ""}"{go}>{av(ch[1], 24)}<span class="tx">{ch[1]}</span>{ck}</div>'
        else:
            rows += f'<div class="ve-m-ch r{k}"><span class="ico">{ic(ch[2], 17, 1.5)}</span><span class="tx">{ch[1]}</span></div>'
        k += 1
    n = k
    op = [dim_in(0)]
    for i in range(n):
        op.append(S(f".r{i}", [{"opacity": 0, "transform": "translateX(12px)"}, {"opacity": 1, "transform": "translateX(0px)"}], min(i, 6) * 30, 150, "std", "in",
                    lab=("선택지 줄 — 오른쪽 12dp에서 들어옴, 위에서부터 30ms씩(ve.choice)" if i == 0 else None)))
    pick = [S(".ve-m-chs", [{"opacity": 1}, {"opacity": 0}], 60, 150, "std", "out", lab="고르면 선택지가 걷힘(150)"), dim_out(60),
            S(".wA", [{"opacity": 1}, {"opacity": 0}], 60, 150, "lin", "", lab="입력칸 왼쪽 초상 · 자리 글이 새 화자로(150 교차)"),
            S(".wB", [{"opacity": 0}, {"opacity": 1}], 60, 150, "lin", ""),
            S(".pA", [{"opacity": 1}, {"opacity": 0}], 60, 150, "lin", ""), S(".pB", [{"opacity": 0}, {"opacity": 1}], 60, 150, "lin", "")]
    reset = [S(".ve-m-chs", [{"opacity": 1}, {"opacity": 1}], 0, 1, "lin"), S(".wA", [{"opacity": 1}, {"opacity": 1}], 0, 1, "lin"), S(".wB", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin"),
             S(".pA", [{"opacity": 1}, {"opacity": 1}], 0, 1, "lin"), S(".pB", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin")]
    TR[fid] = {"open": reset + op, "pick": pick}
    body = scr(ms_top() + f'<div class="ve-m-ms"><div class="ve-m-old">{ms_blocks()}</div></div>'
               + '<div class="ve-m-dim" data-vem-go="pick"></div>' + f'<div class="ve-m-chs">{rows}</div>'
               + composer("리안", who_b="에드먼드 그레이"))
    c = ctl(fid, [("open", "다시 · 초상을 누름"), ("pick", "「에드먼드 그레이」 고름")], rm="선택지 · 덮개가 150ms 투명도로 한꺼번에.",
            compose="Column(Modifier.align(Alignment.BottomEnd)) { choices.forEachIndexed { i, c -> ChoiceRow(c, Modifier.graphicsLayer { translationX = 12.dp * (1 - p[i]); alpha = p[i] }) } }",
            tables=[("open", "열기"), ("pick", "고르기")],
            note="내용 · 순서는 앱 화자 메뉴 그대로(Pickers.kt 64–100): 「이 장의 화자 · 최근 쓴 순」 → 「인물」 → 이름 없음 · 새 인물…, 지금 화자에 보라 ✓. "
                 "<b>자리만 다르다</b> — 앱은 초상 위에 뜨는 드롭다운, E는 게임 대화 선택지처럼 화면 오른쪽 아래 세로 줄(입력 막대 바로 위). 누르는 순서 · 항목은 같다. 줄 높이 38px(앱 48dp), 바탕은 짙은 반투명 + 1px 테.")
    return fig(fid, body, "M2 · 원고 — 화자 고르기는 오른쪽 세로 선택지 (자리 바꿈)",
               "입력칸 왼쪽 초상을 누르면 덮개 뒤로 선택지 줄이 오른쪽에서 하나씩 들어온다(30ms 간격). 「에드먼드 그레이」를 누르면 걷히고 초상 · 자리 글이 바뀐다.", c, auto="open")


# M3 추리 보드 — 쪽지 · 사진이 내려앉음
def pin_kf(rot=0, near="rgba(0,0,0,.55)"):
    return [{"opacity": 0, "transform": f"translateY(-6px) rotate({rot}deg)", "filter": "drop-shadow(0 9px 9px rgba(0,0,0,0))"},
            {"opacity": 1, "transform": f"translateY(0px) rotate({rot}deg)", "filter": f"drop-shadow(0 2px 3px {near})"}]


def m_pin():
    fid = "pin"
    A = (20, 26, 104)
    B = (176, 60)
    base = (photo_el("pA", A[0], A[1], A[2], "detective", "리안", "인물 · 탐정")
            + note_el("pB", B[0], B[1], 108, 80, "메모", "자물쇠는 처음부터 잠겨 있었다.", seed=4, rot=1.2))
    ay = A[1] + photo_h(A[2]) / 2
    ln = dash_line("lk0", A[0] + A[2] + 4, ay, B[0] - 4, B[1] + 40, "발견")
    new = note_el("nN", 92, 210, 120, 78, "메모", "열쇠는 둘이었다 — 하나는 어디에?", seed=9, rot=-1.5)
    docs = (photo_el("d0", 18, 300, 86, "maid", "마거릿 인", "인물 · 하녀", rot=-1)
            + photo_el("d1", 108, 318, 86, "cabinet", "식기장", "장소", rot=1)
            + photo_el("d2", 198, 296, 86, "silver", "은 식기 도난", "사건", rot=-.5))
    TR[fid] = {
        "memo": [S(".nN", pin_kf(-1.5), 0, 1, "lin"),
                 S(".d0,.d1,.d2", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin"),
                 S(".ve-m-dlg", [{"opacity": 1, "transform": "scale(1)"}, {"opacity": 0, "transform": "scale(.98)"}], 100, 150, "ema", "out", lab="「추가」 — 메모 창이 빠짐(ve.dialog 150)"),
                 dim_out(100),
                 S(".nN", pin_kf(-1.5), 250, 200, "emd", "in", lab="새 쪽지가 위 6dp에서 내려앉음 · 그림자가 가까워짐(ve.pin 200)")],
        "docs": [S(".ve-m-dlg", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin"), S(".ve-m-dim", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin")]
                + [S(f".d{i}", pin_kf([-1, 1, -.5][i]), 100 + 90 * i, 200, "emd", "in", lab=("문서 노드 셋이 90ms 간격으로 내려앉음(ve.pin)" if i == 0 else None)) for i in range(3)],
    }
    TR[fid]["memo"][0] = S(".nN", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin")
    dlg = ('<div class="ve-m-dim" style="opacity:1"></div><div class="ve-m-dlg" style="opacity:1;top:196px">'
           '<h4>메모</h4>' + '<div style="margin-top:14px">' + field("메모", value="열쇠는 둘이었다 — 하나는 어디에?").replace('class="v4-in"', 'class="v4-in on"', 1) + '</div>'
           f'<div class="acts"><span class="ve-m-txb">취소</span>{pill("추가", "pr", attrs="data-vem-go=memo")}</div></div>')
    body = scr(board_top() + f'<div class="ve-m-board">{ln}{base}{new}{docs}</div>' + dlg)
    c = ctl(fid, [("memo", "다시 · 메모 「추가」"), ("docs", "문서 노드 3개 추가")], rm="쪽지 · 사진이 자리에서 150ms 투명도로(움직임 · 그림자 바뀜 없음).",
            compose="graphicsLayer { translationY = -6.dp * (1 - p); alpha = p; shadowElevation = lerp(8.dp, 2.dp, p) } — p = Animatable(tween(200, delayMillis = 90 * i, easing = EmphasizedDecelerate))",
            tables=[("memo", "메모 추가"), ("docs", "문서 노드 여럿")],
            note="앱 흐름 그대로(mindmap Dialogs.kt 78 · 100–101 · 201–218): 「노드 추가」 › 메모 → 「메모」 창 · 취소 / 추가, 문서 노드는 고르기 시트의 「N개 추가」. 쪽지 = 찢긴 회백 종이 #E9E6DF, 문서 노드 = 흰 테 사진. "
                 "판은 숯빛 #1c1c1e — 밝게에서도 무대처럼 그대로(정해 주실 것). 장미창 무늬 · 핀 그림 없음. 입력 포커스 = 보라.")
    return fig(fid, body, "M3 · 추리 보드 — 쪽지가 내려앉음 ve.pin (새 효과)",
               "메모 창에서 「추가」를 누르면 창이 빠지고, 판 위에 찢긴 쪽지가 위 6dp에서 내려앉으며 그림자가 판에 붙는다. 여럿이면 90ms씩 차례로.", c, auto="memo")


# M4 추리 보드 — 점선 그어짐(큰 연출 꺼짐) + 관계 연결 시트
LKA = (22, 56, 100)
LKB = (172, 142, 100)


def rel_sheet():
    chips = "".join(f"<span>{s}</span>" for s in ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"])
    return ('<div class="ve-m-sheet ve-m-lks"><span class="hdl"></span><div class="ve-m-h2"><small>추리 보드</small><b>관계 연결</b></div>'
            '<div class="ve-m-pair">리안<i>→</i>에드먼드 그레이</div><div class="ve-m-q">리안에게 에드먼드 그레이는…<br>위키 문서의 「관계」에도 같이 저장돼요.</div>'
            + field("관계 이름 (선 위에 보여요)", placeholder="예: 스승", focus=True)
            + f'<div class="ve-m-chips">{chips}</div><div class="acts"><span class="ve-m-txb" style="padding-left:0">이름 없이 연결</span><span class="sp"></span>{pill("저장", "pr")}</div></div>')


def link_geom():
    ax, ay = LKA[0] + LKA[2], LKA[1] + photo_h(LKA[2]) / 2
    bx, by = LKB[0], LKB[1] + photo_h(LKB[2]) / 2
    return ax, ay, bx, by


def board_link(extra_cls=""):
    ax, ay, bx, by = link_geom()
    nodes = (photo_el("nA sel", LKA[0], LKA[1], LKA[2], "detective", "리안", "인물 · 탐정")
             + photo_el("nB", LKB[0], LKB[1], LKB[2], "butler", "에드먼드 그레이", "인물 · 집사", attrs='data-vem-go="link" data-vex-go="link"')
             + note_el("nC", 18, 232, 112, 78, "메모", "자물쇠는 처음부터 잠겨 있었다.", seed=4, rot=-1))
    old = dash_line("lo", 72, LKA[1] + photo_h(100) + 4, 72, 228, "현장")
    return f'<div class="ve-m-board{extra_cls}">{old}{dash_line("lk", ax, ay, bx, by)}{nodes}</div>'


def m_dash():
    fid = "dash"
    TR[fid] = {"link": [
        S(".ve-m-lg", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "out", lab="연결 안내가 걷힘"),
        S(".lka", [{"opacity": 0}, {"opacity": 1}], 0, 100, "lin", "in", lab="시작 원(앞 노드 쪽)"),
        S(".lk .d", [{"clipPath": "inset(0 100% 0 0)"}, {"clipPath": "inset(0 0% 0 0)"}], 0, 450, "std", "in", lab="점선이 앞 노드에서 뒤 노드로 그어짐(ve.dash 450)"),
        S(".lkb", [{"opacity": 0, "transform": "scale(.4)"}, {"opacity": 1, "transform": "scale(1)"}], 400, 150, "std", "in", lab="닿는 쪽 끝 원이 맺힘"),
        dim_in(0),
        S(".ve-m-sheet", [{"transform": "translateY(105%)"}, {"transform": "translateY(0)"}], 0, 300, "emd", "in", lab="「관계 연결」 시트가 올라옴(ve.sheet 300) — 앱처럼 바로"),
    ]}
    guide = '<div class="ve-m-lg"><b>「리안」과 연결할 노드를 누르세요</b><span class="ve-m-txb">취소</span></div>'
    body = scr(board_top() + board_link() + guide + '<div class="ve-m-dim"></div>' + rel_sheet())
    c = ctl(fid, [("link", "다시 · 「에드먼드 그레이」를 누름")], rm="점선 · 시트가 150ms 투명도로.",
            compose="val p = remember { Animatable(0f) }; LaunchedEffect(edge) { p.animateTo(1f, tween(450, easing = Standard)) } — Canvas { drawLine(a, lerp(a, b, p.value), pathEffect = dash) }",
            tables=[("link", "연결(큰 연출 꺼짐)")],
            note="앱 흐름 그대로(NodesScreen.kt 296–308 · 721–735, mindmap Dialogs.kt 107–160): 연결 → 위 안내(앱 보라 테) → 다른 노드를 누름 → 큰 연출이 꺼져 있으면 효과 없이 바로 「관계 연결」 시트. "
                 "이 칸이 E에서 점선이 <b>그어지는</b> 유일한 자리다 — 큰 연출이 켜져 있으면 앱 은 줄이 그 일을 맡는다(효과 구역 Ⓕ에서 둘을 이어 봄).")
    return fig(fid, body, "M4 · 추리 보드 — 점선이 그어짐 ve.dash (큰 연출 꺼짐일 때, 새 효과)",
               "단서판 연결 = 양 끝 원 + 점선. 노드를 누르면 앞 노드 쪽 원이 먼저 보이고 점선이 450ms에 건너가 끝 원이 맺힌다. 관계 시트는 앱처럼 바로 올라온다.", c, auto="link")


# M5 위키 — 문서 종이 펼침
WPAGES = [("에드먼드 그레이", "person", "인물", "연회장 집사. 서른 해째 은 식기를 맡았다."), ("은 식기 도난", "event", "사건", "연회 다음 날 아침, 은 식기 넷이 사라졌다."),
          ("리안", "person", "인물", "왕궁에 불려 온 탐정."), ("식기장", "place", "장소", "연회장 옆 은 식기 보관장."),
          ("마거릿 인", "person", "인물", "식기장 열쇠를 맡은 하녀."), ("실버리움", "term", "용어", "녹으면 틈으로 스미는 은.")]


def wiki_list():
    ch = "".join(f'<span class="{"on" if i == 0 else ""}">{(ic(k, 12, 1.5) if k else "")}{n}</span>'
                 for i, (n, k) in enumerate([("전체 6", None), ("인물 3", "person"), ("사건 1", "event"), ("장소 1", "place")]))
    cards = "".join(f'<div class="ve-m-card"{" data-vem-go=open" if j == 0 else ""}><small>{ic(k, 11, 1.5)}{n}</small><b>{t}</b><span>{d}</span></div>'
                    for j, (t, k, n, d) in enumerate(WPAGES))
    return (vtop("위키", "은빛 궁전의 밤", "menu", (), "저장됨")
            + f'<div class="ve-m-bd"><div class="ve-m-srch">{ic("search", 15, 1.5)}이름 · 본문 검색</div><div class="ve-m-wch">{ch}</div>'
            + f'<div class="ve-m-cards">{cards}</div></div>' + pill("새 문서", "pr", icon="plus", cls="ve-m-fab"))


def doc_page(back_attrs=""):
    rows = "".join(f"<i>{k}</i><span>{v}</span>" for k, v in [("나이", "쉰둘"), ("직책", "연회장 집사"), ("소속", '<span class="ve-m-lk">궁전 시종단</span>'), ("맡은 일", "은 식기 · 식기장 열쇠")])
    return (vtop("에드먼드 그레이", "위키 · 인물", "back", ("vem_staro", "more"), lead_attrs=back_attrs)
            + f'<div class="ve-m-doc"><div class="bnd">{ic("person", 13, 1.5)}<b>인물</b>· 소속 궁전 시종단 · #집사</div>'
            + f'<div class="bdy"><div class="dh"><span class="pt">{art("butler", 57, 57)}</span><span style="flex:1;min-width:0"><b>에드먼드 그레이</b><span>연회장 집사. 서른 해째 은 식기를 맡았다.</span></span></div>'
            + f'<div class="ve-m-ib">{rows}</div><p>연회가 끝난 밤, 은 식기를 마지막으로 센 사람. <span class="ve-m-lk">식기장</span> 열쇠는 늘 허리춤에 있었다고 진술했다.</p></div></div>')


def m_unfold():
    fid = "unfold"
    TR[fid] = {
        "open": [S(".A", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "out", lab="목록이 빠짐(앱 fadeOut 150)"),
                 S(".B", [{"opacity": 0, "transform": "translateX(37.5px)"}, {"opacity": 1, "transform": "translateX(0px)"}], 0, 300, "emd", "in", lab="문서 화면 — 앱 밀기 1/8 + 나타남 300(그대로)"),
                 S(".B .bnd", [{"clipPath": "inset(0 0 100% 0)"}, {"clipPath": "inset(0 0 0% 0)"}], 0, 300, "emd", "in", lab="짙은 머리 띠가 위에서 아래로 펼쳐짐(ve.unfold)"),
                 S(".B .bdy", [{"clipPath": "inset(0 0 100% 0)"}, {"clipPath": "inset(0 0 0% 0)"}], 90, 300, "emd", "in", lab="흰 종이 몸이 90ms 늦게 이어서 펼쳐짐")],
        "back": [S(".B", [{"opacity": 1, "transform": "translateX(0px)"}, {"opacity": 0, "transform": "translateX(37.5px)"}], 0, 200, "ema", "out", lab="문서가 1/8 밀려 나가며 빠짐(앱 뒤로 200)"),
                 S(".B .bnd,.B .bdy", [{"clipPath": "inset(0 0 0% 0)"}, {"clipPath": "inset(0 0 0% 0)"}], 0, 1, "lin"),
                 S(".A", [{"opacity": 0}, {"opacity": 1}], 0, 300, "lin", "in", lab="목록 나타남(앱 fadeIn 300) — 종이는 다시 접지 않음")],
    }
    body = scr(f'<div class="ve-m-ly A">{scr(wiki_list())}</div><div class="ve-m-ly B">{scr(doc_page(back_attrs="data-vem-go=back"))}</div>')
    c = ctl(fid, [("open", "다시 · 목록 → 문서"), ("back", "← 뒤로")],
            rm="앱 밀기 없이 150ms 교차 페이드, 종이는 다 펼친 채.",
            compose="Column { Band(Modifier.drawWithContent { clipRect(bottom = size.height * band.value) { this@drawWithContent.drawContent() } }); Body(같은 방식, delay 90) } — band · body = Animatable(tween(300, EmphasizedDecelerate))",
            tables=[("open", "들어감"), ("back", "뒤로")],
            note="화면 넘김은 앱 그대로(Root.kt 400–416), 그 위에 종이 두 장이 차례로 펼쳐진다. 머리 띠 #283152에는 분류 · 소속 · 태그만(제목은 위 막대 · 종이 머리에 이미 있어 되풀이하지 않음). "
                 "문서 본문은 어둡게에서도 흰 종이 #FCFCFC(글 #202020, 링크 #3A4A8C) — 기록 · 신문 문법. 인포박스 금 선 #A08F7C = 앱 그대로. 첫 카드를 누르면 들어가고 ←로 나온다.")
    return fig(fid, body, "M5 · 위키 — 문서 종이가 머리 띠부터 펼쳐짐 ve.unfold (새 효과)",
               "목록(먹)에서 문서를 누르면 앱처럼 1/8 밀려 들어오는 동안, 짙은 머리 띠가 먼저 위에서 아래로 펼쳐지고 흰 종이 몸이 90ms 늦게 따라 펼쳐진다.", c, auto="open")


# M6 서재 패널(커버 서랍) — 지금 항목 ▶ + 남청 띠
def m_drawer():
    fid = "drawer"
    items = [("사무소", "hour", ""), ("서재", "book", "진행 중 3"), ("즐겨찾기", "vem_staro", "2"), ("조사 수첩", "scroll", ""), ("-", "", ""),
             ("기밀 서고", "lock", ""), ("-", "", ""), ("웹에 연결", "vem_qr", ""), ("설정", "set", "")]
    rows = ""
    for t, i, tr in items:
        if t == "-":
            rows += "<hr>"
            continue
        cur = t == "서재"
        rows += (f'<div class="ve-m-di{" cur" if cur else ""}">{"<i class=ve-m-tri></i>" if cur else ""}{ic(i, 18, 1.5)}<span class="tx">{t}</span>'
                 f'{f"<span class=tr>{tr}</span>" if tr else ""}</div>')
    drw = f'<div class="ve-m-drw"><div class="hd">Civilight</div>{rows}</div>'
    TR[fid] = {
        "open": [dim_in(0), S(".ve-m-drw", [{"transform": "translateX(-102%)"}, {"transform": "translateX(0)"}], 0, 300, "emd", "in", lab="서랍이 왼쪽에서(앱 ModalNavigationDrawer 기본 — 시안은 300 강조 감속으로 그림)")],
        "close": [S(".ve-m-drw", [{"transform": "translateX(0)"}, {"transform": "translateX(-102%)"}], 0, 200, "ema", "out", lab="서랍이 왼쪽으로(200 강조 가속)"), dim_out(0)],
    }
    body = library(pill("새 프로젝트", "pr", icon="plus", cls="ve-m-fab") + '<div class="ve-m-dim" data-vem-go="close"></div>' + drw).replace(
        '<span class="ld" >', '<span class="ld" data-vem-go="open">', 1)
    c = ctl(fid, [("open", "다시 · ≡ 열기"), ("close", "닫기")], rm="서랍 · 덮개 150ms 투명도(자리 그대로).",
            compose="ModalNavigationDrawer 그대로 — 지금 항목만 Modifier.background(LinkContainer).drawBehind { drawRect(Link, size = Size(3.dp.toPx(), size.height)) } + ▶",
            tables=[("open", "열기"), ("close", "닫기")],
            note="항목 · 순서 · 글은 앱 그대로(ProjectPanel.kt 229–249): Civilight → 사무소 · 서재(진행 중 N) · 즐겨찾기(N) · 조사 수첩 → 기밀 서고 → 웹에 연결 · 설정. "
                 "지금 항목은 의뢰 목록 문법 — 앞 ▶ 6px + 왼쪽 3dp 남청 띠 + 남청 면(앱은 같은 자리에 보라 막대 · 옅은 면, ProjectPanel.kt 282–307 → <b>앱 색 바꿈</b>). 줄 46px. 움직임은 앱 서랍 그대로라 E 값이 없다.")
    return fig(fid, body, "M6 · 서재 패널(커버) — 지금 항목 = ▶ + 남청 띠, 서랍은 앱 그대로",
               "≡를 누르면 앱 서랍 그대로 열린다. 바뀌는 것은 겉뿐 — 지금 있는 「서재」 줄 앞에 ▶와 남청 띠. 서랍이 닫히는 순간에 띠를 옮기지 않는다(닫히면서 다른 화면으로 가므로 볼 틈이 없음).", c, auto="open")


# M7 펼친 화면 패널 — 캐릭터 레일, 지금 고리 + 남청 빛 꼬리가 옮겨 감
RAIL = [("개요", "vem_dash", ""), ("원고", "quill", ""), ("추리 보드", "nodes", ""), ("위키", "wiki", ""), ("즐겨찾기", "vem_staro", "2")]


def m_rail():
    fid = "rail"
    RH = 38
    items = "".join(f'<div class="ve-m-ri r{i}{" on" if i == 1 else ""}" data-vem-go="{"wiki" if t == "위키" else ("ms" if t == "원고" else "")}"><span class="o">{ic(k, 14, 1.5)}</span><span class="tx">{t}</span>'
                    f'{f"<span class=tr>{tr}</span>" if tr else ""}</div>' for i, (t, k, tr) in enumerate(RAIL))
    mk = f'<div class="ve-m-rk" style="transform:translateY({RH}px)"><i class="tl"></i><i class="rg"></i></div>'
    chaps = "".join(f'<div class="ve-m-pd"><span class="n">{i + 1}</span>{t}{"<i class=w></i>" if i == 1 else ""}</div>'
                    for i, t in enumerate(["연회의 밤", "사라진 은 식기", "동쪽 회랑", "집사의 알리바이"]))
    pan = (f'<div class="ve-m-pan"><div class="ph0"><span class="cv">{art("palace", 30, 40)}</span><span><small>CIVILIGHT</small><b>은빛 궁전의 밤</b></span></div>'
           f'<div class="sr">{ic("search", 14, 1.5)}이 프로젝트 검색</div><div class="ve-m-rail">{mk}{items}</div><div class="lb">장</div>{chaps}</div>')
    chs = [("연회의 밤", "블록 31 · 왕비 엘리너: 오늘 밤의 은 식기는 선왕께서 남기신 것이에요."), ("사라진 은 식기", "블록 24 · 리안: 자물쇠는 처음부터 잠겨 있었군요."),
           ("동쪽 회랑", "블록 12 · 회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."), ("집사의 알리바이", "블록 3 · 에드먼드 그레이: 열쇠는 밤새 제 허리춤에 있었습니다.")]
    msr = "".join(f'<div class="ve-m-row"><span class="tx"><b>{t}</b><i>{s}</i></span><span class="mo">{ic("more", 16, 1.6)}</span></div>' for t, s in chs)
    wk = "".join(f'<div class="ve-m-card"><small>{ic(k, 11, 1.5)}{n}</small><b>{t}</b><span>{d}</span></div>' for t, k, n, d in WPAGES[:4])
    cA = f'<div class="ve-m-wc cA">{vtop("원고", "은빛 궁전의 밤", "", (), "저장됨")}<div class="ve-m-list">{msr}</div></div>'
    cB = (f'<div class="ve-m-wc cB" style="opacity:0">{vtop("위키", "은빛 궁전의 밤", "", (), "저장됨")}'
          f'<div style="position:absolute;left:0;right:0;top:66px"><div class="ve-m-cards" style="grid-template-columns:1fr 1fr 1fr">{wk}</div></div></div>')

    def go(frm, to, lab=True):
        return [S(".ve-m-rk", [{"transform": f"translateY({frm * RH}px)"}, {"transform": f"translateY({to * RH}px)"}], 0, 300, "emd", "",
                  lab="지금 고리 + 남청 빛 꼬리가 새 항목으로(ve.cur 300 강조 감속)" if lab else None),
                S(f".r{frm} .tx", [{"fontWeight": 600}, {"fontWeight": 400}], 0, 150, "std", ""),
                S(f".r{to} .tx", [{"fontWeight": 400}, {"fontWeight": 600}], 0, 150, "std", "")]
    TR[fid] = {"wiki": go(1, 3) + [S(".cA", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "out", lab="오른쪽 내용 바뀜(이 칸은 150 교차 — 앱은 수은 막, 효과 Ⓑ)"),
                                   S(".cB", [{"opacity": 0}, {"opacity": 1}], 0, 150, "lin", "in")],
               "ms": go(3, 1, False) + [S(".cB", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "out"), S(".cA", [{"opacity": 0}, {"opacity": 1}], 0, 150, "lin", "in")]}
    body = f'<div class="v4-v ve-m-wd">{pan}{cA}{cB}</div>'
    c = ctl(fid, [("wiki", "다시 · 「위키」를 누름"), ("ms", "「원고」로 돌아감")], rm="고리 · 꼬리가 즉시 새 자리로.",
            compose="val y by animateDpAsState(38.dp * selectedIndex, tween(300, easing = CvMotion.EmphasizedDecelerate)); Box(Modifier.offset { IntOffset(0, y.roundToPx()) }) { Tail(); Ring() }",
            tables=[("wiki", "원고 → 위키")],
            note="항목 · 순서는 앱 프로젝트 패널 그대로(ProjectPanel.kt 161–172): 검색 → 개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 → 「장」 목록(쓰는 중 = 금 점, 앱 그대로). "
                 "캐릭터 레일 문법: 항목마다 원형 아이콘(32dp) + 글(글은 빼지 않음), 지금 = 남청 고리 + 옅은 가로 빛 꼬리. 꼬리는 늘 그 자리에 가만히 있고, 지금 항목이 바뀔 때만 300ms에 옮겨 간다(<b>앱 색 바꿈</b>: 보라 막대 → 남청). 「위키」 · 「원고」를 눌러 보세요.")
    return wfig(fid, body, "M7 · 펼친 화면 패널 — 캐릭터 레일, 지금 고리 + 남청 빛 꼬리가 옮겨 감 ve.cur",
                "펼친 화면(840dp) 왼쪽 패널 280dp. 「위키」를 누르면 남청 고리와 빛 꼬리가 한 덩이로 300ms에 내려가 닿는다. 꼬리는 빛나거나 흐르지 않는다.", c, auto="wiki")


# M8 시트 — 서재 「새 프로젝트」
def m_sheet():
    fid = "sheet"
    TR[fid] = {
        "open": [dim_in(0), S(".ve-m-sheet", [{"transform": "translateY(105%)"}, {"transform": "translateY(0)"}], 0, 300, "emd", "in", lab="시트가 올라옴(ve.sheet 300 강조 감속)")],
        "close": [S(".ve-m-sheet", [{"transform": "translateY(0)"}, {"transform": "translateY(105%)"}], 0, 200, "ema", "out", lab="내려가며 빠짐(ve.sheet 200 강조 가속)"), dim_out(0)],
    }
    sheet = ('<div class="ve-m-sheet"><span class="hdl"></span><div class="ve-m-h2"><small>서재</small><b>새 프로젝트</b></div>'
             + field("제목", placeholder="예: 유리등 항로", focus=True) + field("한 줄 소개 (나중에 써도 돼요)")
             + f'<div class="acts half">{pill("취소", attrs="data-vem-go=close")}{pill("만들기", "pr", attrs="data-vem-go=close")}</div></div>')
    body = library(pill("새 프로젝트", "pr", icon="plus", cls="ve-m-fab", attrs='data-vem-go="open"') + '<div class="ve-m-dim" data-vem-go="close"></div>' + sheet)
    c = ctl(fid, [("open", "다시 · 열기"), ("close", "닫기")], rm="시트 · 덮개가 150ms 투명도로만(위치 그대로).",
            compose="CvModalBottomSheet 대신 Box + AnimatedVisibility(enter = slideInVertically(tween(300, EmphasizedDecelerate)) { it }, exit = slideOutVertically(tween(200, EmphasizedAccelerate)) { it }) — 덮개는 앱 OverlayBackdropHost 200 / 150",
            tables=[("open", "열기"), ("close", "닫기")],
            note="앱 글 그대로(Library.kt 511 · 518 · 526): 「새 프로젝트」 · 제목(예: 유리등 항로) · 한 줄 소개 (나중에 써도 돼요) · 취소 / 만들기. 시트 머리 = 2단 머리(상위 「서재」), 붓질 띠 없음(E 공통 문법 아님). 입력 포커스 = 보라. "
                 "덮개 = 검정 32% 하나, 200 · 150(앱 Backdrop.kt 59–87). 폴드8처럼 흐림을 쓸 수 있는 기기에선 뒤 흐림 16dp가 함께 — 시안은 흐림 없이 그림. 40%는 흐림을 못 쓰는 기기에서만.")
    return fig(fid, body, "M8 · 시트 ve.sheet — 올라옴 300 · 내려감 200",
               "서재 「새 프로젝트」. 시트는 판 #1a1a1a(밝게 #FFFFFF) + 위 1px 테. 들어올 때 강조 감속, 나갈 때 강조 가속(나가는 쪽이 짧다). 덮개는 앱 값 그대로 따로 돈다.", c, auto="open")


# M9 확인 창 + 괘선 알림 — 보관한 문서 › 영구 삭제
ARCH = [("집사의 알리바이", "원고 · 12월 14일 보관 · 블록 3"), ("버려진 첫 장", "원고 · 12월 2일 보관 · 블록 11"), ("왕비의 장갑", "원고 · 11월 28일 보관 · 블록 6")]


ROW_OPEN = {"height": "48px", "minHeight": "0px", "paddingTop": "4px", "paddingBottom": "4px", "borderTopWidth": "1px", "borderBottomWidth": "1px"}
ROW_SHUT = {"height": "0px", "minHeight": "0px", "paddingTop": "0px", "paddingBottom": "0px", "borderTopWidth": "0px", "borderBottomWidth": "0px", "marginTop": "0px"}


def row_open(mt):
    return dict(ROW_OPEN, marginTop=mt)


def fold_steps(sel, t0, lab=True, mt="4px"):
    return [S(sel, [{"opacity": 1, "transform": "translateX(0px)"}, {"opacity": 0, "transform": "translateX(24px)"}], t0, 200, "ema", "out", lab="줄이 오른쪽으로 빠짐(ve.fold 200 강조 가속)" if lab else None),
            S(sel, [row_open(mt), ROW_SHUT], t0 + 200, 300, "std", "", lab="높이가 접힘 — 아래 줄이 올라옴(ve.fold 300 표준)" if lab else None)]


def toast_in(t0, lab=True):
    return [S(".ve-m-toast", [{"opacity": 0}, {"opacity": 1}], t0, 150, "lin", "in", lab="괘선 알림 판 나타남(150)" if lab else None),
            S(".ve-m-toast .rl", [{"transform": "scaleX(0)"}, {"transform": "scaleX(1)"}], t0, 300, "std", "in", lab="위 · 아래 괘선이 가운데 마름모에서 양쪽으로(ve.rule 300)" if lab else None),
            S(".ve-m-toast b", [{"opacity": 0}, {"opacity": 1}], t0 + 150, 150, "lin", "in", lab="글(150 늦게)" if lab else None)]


def m_dialog():
    fid = "dlg"
    TR[fid] = {
        "open": [dim_in(0), S(".ve-m-dlg", [{"opacity": 0, "transform": "scale(.96)"}, {"opacity": 1, "transform": "scale(1)"}], 0, 250, "emd", "in", lab="창 — 0.96 → 1배 · 나타남(ve.dialog 250)")],
        "close": [S(".ve-m-dlg", [{"opacity": 1, "transform": "scale(1)"}, {"opacity": 0, "transform": "scale(.98)"}], 0, 150, "ema", "out", lab="창이 빠짐(ve.dialog 150)"), dim_out(0)],
    }
    TR[fid]["del"] = ([dict(s) for s in TR[fid]["close"]] + fold_steps(".r0", 150, mt="0px")
                      + [S(".r1", [{"marginTop": "4px"}, {"marginTop": "0px"}], 350, 300, "std", "")] + toast_in(450))
    rows = "".join(f'<div class="ve-m-row r{i}" style="padding-right:4px"><span class="tx"><b>{t}</b><i>{s}</i></span><span class="mo"{" data-vem-go=open" if i == 0 else ""}>{ic("vem_del", 17, 1.5)}</span></div>'
                   for i, (t, s) in enumerate(ARCH))
    dlg = ('<div class="ve-m-dlg" role="dialog"><h4>「집사의 알리바이」를 영구 삭제할까요?</h4><p>이 장과 안의 블록이 모두 삭제돼요. 되돌릴 수 없어요.</p>'
           f'<div class="acts">{pill("취소", attrs="data-vem-go=close")}{pill("영구 삭제", "dg", attrs="data-vem-go=del")}</div></div>')
    body = scr(vtop("보관한 문서", "서재", "back") + f'<div class="ve-m-bd" style="padding-top:12px"><div class="ve-m-list">{rows}</div></div>'
               + '<div class="ve-m-dim" data-vem-go="close"></div>' + dlg + toast("삭제했어요", cls="ve-m-toast"))
    c = ctl(fid, [("open", "다시 · 열기"), ("close", "취소"), ("del", "영구 삭제")],
            rm="창 · 덮개 150ms 투명도. 줄은 즉시 빠지고 알림만 150.",
            compose="Dialog { Column(Modifier.graphicsLayer { scaleX = s; scaleY = s; alpha = a }) { … } } · LazyColumn items(key) { Modifier.animateItem(fadeOutSpec = tween(200, easing = EmphasizedAccelerate), placementSpec = tween(300, easing = Standard)) }",
            tables=[("open", "열기"), ("del", "영구 삭제 → 줄 접힘 → 알림")],
            note="앱 글 · 위험 단추 자리 그대로(Archive.kt 161–170): 「…를 영구 삭제할까요?」 · 「이 장과 안의 블록이 모두 삭제돼요. 되돌릴 수 없어요.」 · 취소 / 영구 삭제 → 「삭제했어요」. "
                 "창 제목에 붓질 띠 없음(E는 공통 문법 넷만). 첫 줄의 휴지통 · 「영구 삭제」를 눌러 보세요.")
    return fig(fid, body, "M9 · 확인 창 ve.dialog · 줄 접힘 ve.fold · 괘선 알림 ve.rule",
               "창은 250ms에 0.96 → 1배로 앉고 150ms에 빠진다. 지운 줄은 오른쪽으로 빠진 뒤 높이가 접히고, 괘선 알림 「삭제했어요」가 괘선부터 그어진다.", c, auto="open")


# M10 보관 + 되돌리기 — 원고 장 목록
CHAPS = [("연회의 밤", "블록 31 · 왕비 엘리너: 오늘 밤의 은 식기는 선왕께서 남기신 것이에요."), ("사라진 은 식기", "블록 24 · 리안: 자물쇠는 처음부터 잠겨 있었군요."),
         ("동쪽 회랑", "블록 12 · 회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."), ("집사의 알리바이", "블록 3 · 에드먼드 그레이: 열쇠는 밤새 제 허리춤에 있었습니다.")]


def m_archive():
    fid = "arch"
    R = ".r1"
    TR[fid] = {
        "arch": [S(".ve-m-menu", [{"opacity": 0, "transform": "scale(.96)"}, {"opacity": 1, "transform": "scale(1)"}], 0, 150, "std", "in", lab="⋮ 메뉴가 오른쪽 위에서 펴짐(ve.menu 150)"),
                 S(".ve-m-menu", [{"opacity": 1}, {"opacity": 0}], 900, 150, "lin", "out", lab="「보관」 — 메뉴 닫힘")]
                + fold_steps(R, 950) + toast_in(1150, lab=False),
        "undo": [S(".ve-m-toast", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "out", lab="「되돌리기」 — 알림이 걷힘"),
                 S(R, [ROW_SHUT, row_open("4px")], 0, 300, "emd", "", lab="자리가 다시 벌어짐(300 강조 감속)"),
                 S(R, [{"opacity": 0, "transform": "translateX(24px)"}, {"opacity": 1, "transform": "translateX(0px)"}], 100, 300, "emd", "in", lab="줄이 오른쪽에서 제자리로")],
    }
    rows = "".join(f'<div class="ve-m-row r{i}" style="padding-right:4px"><span class="tx"><b>{t}</b><i>{s}</i></span>'
                   f'<span class="mo"{" data-vem-go=arch" if i == 1 else ""}>{ic("more", 16, 1.6)}</span></div>' for i, (t, s) in enumerate(CHAPS))
    menu = ('<div class="ve-m-menu" style="top:142px">' + f'<div class="r">{ic("vem_edit", 16, 1.5)}제목 수정</div><div class="r">{ic("vem_up", 16, 1.5)}위로 옮기기</div>'
            f'<div class="r">{ic("vem_dn", 16, 1.5)}아래로 옮기기</div><div class="r">{ic("vem_arch", 16, 1.5)}보관</div></div>')
    tst = toast("「사라진 은 식기」를 보관했어요", action="되돌리기", cls="ve-m-toast").replace('<button class="v4-pill', '<button data-vem-go="undo" class="v4-pill', 1)
    body = scr(vtop("원고", "은빛 궁전의 밤", "menu", (), "저장됨") + f'<div class="ve-m-bd" style="padding-top:12px"><div class="ve-m-list">{rows}</div></div>' + menu
               + pill("새 장", "pr", icon="plus", cls="ve-m-fab") + tst)
    c = ctl(fid, [("arch", "다시 · ⋮ › 보관"), ("undo", "되돌리기")], rm="메뉴 즉시, 줄은 즉시 빠지고(높이도 즉시) 알림만 150 투명도.",
            compose="LazyColumn items(key) { Modifier.animateItem(fadeOutSpec = tween(200, easing = EmphasizedAccelerate), placementSpec = tween(300, easing = Standard)) } — 되돌리면 같은 key로 다시 들어옴",
            tables=[("arch", "⋮ › 보관"), ("undo", "되돌리기")],
            note="원고 장 목록 · 메뉴 · 알림 글 그대로(Manuscript.kt 131 · 245–246): ⋮ = 제목 수정 · 위로 옮기기 · 아래로 옮기기 · 보관, 알림 = 「…를 보관했어요」 + 되돌리기(Long). "
                 "장 목록은 의뢰 목록 행(짙은 반투명 + 1px 테). 앱 장 목록엔 「지금」 표시가 없어 ▶ · 남청 띠를 넣지 않았다(E 규칙: 앱에 「지금」이 있는 곳 = 패널만). 메뉴 줄 38px(앱 48dp).")
    return fig(fid, body, "M10 · ⋮ 메뉴 ve.menu · 보관 + 되돌리기",
               "⋮를 누르면 메뉴가 오른쪽 위에서 150ms에 펴진다. 「보관」 → 줄이 오른쪽으로 빠지고 접히며, 괘선 알림 「되돌리기」. 되돌리면 자리가 벌어지고 줄이 제자리로 들어온다.", c, auto="arch")


# ═════════════════════════ ③ 효과 · VFX · 렌더링 ═════════════════════════
INK = "--bg:#111111;--prim:#111111;--shc:#111111"    # 앱 LiqOverlay uInk · uShc는 밝게 · 어둡게 모두 #111111
BOARD = "--bg:#1c1c1e;--prim:#111111;--shc:#111111"


def vx_ctl(fid, runs, rows, where, rm, perf, compose, extra=""):
    b = "".join(f'<button type="button" data-vex-run="{k}"{" class=\"main\"" if i == 0 else ""}>{n}</button>' for i, (k, n) in enumerate(runs))
    b += '<button type="button" data-vem-rm aria-pressed="false">동작 줄이기</button>' + extra
    tb = "".join(f'<tr><td>{a}</td><td class="ms">{m}</td><td>{e}</td></tr>' for a, m, e in rows)
    return (f'<div class="ve-m-ctl">{b}</div>'
            '<label class="ve-m-scr"><span>시간 끌기</span><input type="range" min="0" max="1000" step="1" value="0" data-vex-scrub><output>0ms</output></label>'
            f'<p class="ve-m-say" aria-live="polite"></p><p class="ve-m-rmn"><b>켜지는 곳(앱 그대로)</b> {where}</p><p class="ve-m-rmn"><b>동작 줄이기</b> {rm}</p>'
            f'<table class="ve-m-tb"><tr><th>단계</th><th>ms</th><th>이징</th></tr>{tb}</table>'
            f'<p class="ve-m-rmn"><b>성능(폴드8)</b> {perf}</p><p class="ve-m-cx">Compose: <code>{compose}</code></p>')


def vfig(fid, body, label, sub, controls, dark=True):
    return fig(fid, body, label, sub, controls, dark=dark, kind="vex")


def v_home():
    stage = (f'<div class="lqst hm6 fb" data-bud="160000" data-lit="1" data-hue="{_HUE0}" data-cmode="ga" data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6">'
             f'<div class="lqfb" style="color:#8FB2F2">{_FB}</div><canvas role="img" aria-label="빛나는 수정 모래시계"></canvas>'
             '<canvas class="cardcv" aria-hidden="true"></canvas></div>')
    host = (f'<div class="lqt ve-m-hm" data-tr="hmopen" style="{INK}"><div class="trL trA">{stage}{home_ui("open")}</div>'
            f'<div class="trL trB" style="background:#111111">{scr(overview(lead_attrs="data-vex-go=close"), "ve-m-D")}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    c = vx_ctl("home", [("open", "열기 → 개요"), ("close", "개요 → 사무소"), ("toHg", "현상 액자 → 모래시계"), ("toFr", "모래시계 → 현상 액자")],
               [("보기 바꿈: 녹기 → 퍼짐 → 굳음", "1000 / 800(거꾸로)", "셰이더 안 단계(시간은 선형)"),
                ("열기 ① 녹기 — 위가 처지고 줄기가 흘러내림", "0–850", "smootherstep"),
                ("열기 ② 퍼짐 — 웅덩이가 화면을 덮음 · 너울", "700–1510", "smootherstep"),
                ("열기 ③ 막 끝이 말리며 올라감 → 개요", "1400–1800", "대칭"),
                ("닫기(같은 길 거꾸로)", "1500", "—")],
               "사무소 무대, 「열기」 = 녹는 전환으로 개요. 밝게 · 어둡게 모두 무대는 먹(앱 그대로).",
               "무대는 정지 그림, 열기 · 닫기는 150ms 교차 페이드.",
               "늘 도는 3D 무대 — 커버 실측 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19fps(StageLadder.kt 19–24). 녹는 전환 1.8초 · 펼친 화면 · 120Hz는 미측정.",
               "HomeStage(view = Frame | Hourglass) · HomeOpenMelt(state, onCovered = { 개요로 }) — 바뀌는 것 없음")
    return vfig("home", scr(host), "Ⓐ 사무소 — 모래시계 · 현상 액자 · 녹는 전환 (장면 추가 없음)",
                "E에서 사무소는 <b>앱 무대가 곧 장면</b>이라 아무것도 더하지 않는다. 바뀌는 것은 아래 글 · 단추(4판 기본: 세리프 제목 · 육각 알약)와, 녹은 은이 걷힌 뒤 드러나는 개요(의뢰 목록 행 · 큰 가는 숫자)뿐. 앱 셰이더 원본이 그대로 돈다.", c)


def chapter(no, title, blocks):
    inner = "".join(sub_line(w, t) if w else f'<div class="ve-m-dr">{t}</div>' for w, t in blocks)
    return scr(vtop(title, f"원고 · {no}장", "back", ("more",), "저장됨") + f'<div class="ve-m-ms" style="bottom:0"><div class="ve-m-old">{inner}</div></div>')


def v_wave():
    c2 = chapter(2, "사라진 은 식기", [("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), ("", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."), ("리안", "자물쇠는 처음부터 잠겨 있었군요.")])
    c3 = chapter(3, "동쪽 회랑", [("", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")])
    rows = "".join(f'<div class="ve-m-row"><span class="tx"><b>{t}</b><i>{s}</i></span><span class="mo">{ic("more", 16, 1.6)}</span></div>' for t, s in CHAPS)
    ms = scr(vtop("원고", "은빛 궁전의 밤", "menu", (), "저장됨") + f'<div class="ve-m-bd" style="padding-top:12px"><div class="ve-m-list">{rows}</div></div>')
    wave = f'<div class="lqt ve-m-wv" data-tr="wave" style="{INK}"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    veil = f'<div class="lqt ve-m-off ve-m-sw" data-tr="sweep" style="{INK}"><div class="trL trA">{scr(overview())}</div><div class="trL trB">{ms}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    extra = '<button type="button" data-vex-gnd="light" aria-pressed="false">밝게</button>'
    c = vx_ctl("wave", [("wave", "물결 2장 → 3장"), ("waveb", "물결 거꾸로"), ("sweep", "수은 막 개요 → 원고")],
               [("물결 ① 쓸고 들어옴", "0–345", "대칭"), ("물결 ② 가득 덮고 너울", "345–480", "—"), ("물결 ③ 밀려 올라가며 다음 장", "480–960", "대칭"),
                ("물결 거꾸로(뒤로)", "700", "—"), ("수은 막 — 아래에서 은 띠가 쓸고 올라감", "760 / 570", "대칭")],
               "같은 프로젝트의 장 → 장 = 물결, 개요 · 원고 · 위키 · 추리 보드 사이 = 수은 막(Transitions.kt 38–46). 둘 다 테마를 따라 dark = fx.dark(LiquidNav.kt 144).",
               "밀기 대신 바로 바뀜(앱 Root.kt 405 — liquid.instant · reduced면 tween(0)).",
               "전체 화면 2D 셰이더 960ms 한 번 — 도는 동안만 120Hz 요청. 미측정.",
               "LiquidTransition(kind = PageWave | MercuryVeil, dark = fx.dark) — 바뀌는 것 없음", extra=extra)
    return vfig("wave", scr(wave + veil), "Ⓑ 원고 — 장 넘기기 물결 · 수은 막 (자막 위로)",
                "E 원고는 판 없는 자막이라 물결이 지나가는 아래에 판 · 카드가 없다 — 은 막이 글줄만 덮었다 걷히며 다음 장 자막이 드러난다. 「밝게」는 앱이 dark = fx.dark로 밝은 렌더링을 고르는 모습.", c)


def v_save():
    host = (f'<div class="lqm6" data-mo="save" data-grp="vem" style="left:0;right:0;top:0;height:120px;{INK}">'
            '<i data-a="line" class="ve-m-svline"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = (ms_top().replace('class="ve-m-top"', 'class="ve-m-top sv-host"', 1)
            + f'<div class="ve-m-ms" style="bottom:0"><div class="ve-m-old">{ms_blocks()}</div></div>')
    extra = '<button type="button" data-vex-gnd="light" aria-pressed="false">밝게</button>'
    c = vx_ctl("save", [("save", "저장")], [("은 방울 하나가 떨어짐", "0–378", "강조 가속"), ("「저장됨」 밑선에 닿아 번짐", "378–900", "강조 감속")],
               "원고 편집 위 막대 — 저장이 끝난 순간마다 「저장됨」 밑선에(Editor.kt 627–636).",
               "「저장됨」 글자만(앱 그대로).",
               "위 막대 높이만 그리는 작은 셰이더 900ms 한 번 — 도는 동안만 120Hz. 미측정.",
               "SaveMoment(line, state, dark = bg.luminance() < .5f) — 앱 규칙 그대로, E 위 막대는 화면 바탕(먹 / #F9F9F9)이라 앱과 같은 렌더링", extra=extra)
    return vfig("save", scr(body + host), "Ⓒ 원고 — 저장 물결 (2단 머리 「저장됨」 밑)",
                "앱은 저장 물결의 밝기를 <b>위 막대 색</b>으로 고른다(밝기 &lt; .5면 어두운 렌더링). E 위 막대는 띠 없이 화면 바탕 그대로라 지금 앱과 똑같이 그려진다 — 어둡게 = 먹 위 은, 「밝게」 = #F9F9F9 위 밝은 렌더링.", c)


def v_vault():
    seal = ('<div class="ve-m-lock"><div class="ve-m-sealw"><canvas class="ve-m-seal" aria-hidden="true"></canvas><i class="fb"></i></div>'
            '<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            f'<div style="margin-top:6px">{pill("열기", "pr", icon="unlock", attrs="data-vex-go=open")}</div></div>')
    A = scr(vtop("기밀 서고", "서재", "menu") + seal)
    lst = ('<div class="ve-m-vl"><div class="nt">' + ic("lock", 13) + '잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</div><div class="ve-m-list">'
           f'<div class="ve-m-row"><span class="ico">{ic("vault", 16, 1.5)}</span><span class="tx"><b>은빛 궁전의 밤 · 외전</b><i>1장까지 · 어제</i></span></div>'
           f'<div class="ve-m-row"><span class="ico">{ic("scroll", 16, 1.5)}</span><span class="tx"><b>에일라 왕국 연대기</b><i>초고 B · 12월 3일</i></span></div></div></div>')
    B = scr(vtop("기밀 서고", "서재", "menu", ("lock",)).replace('<span class="ib">', '<span class="ib" data-vex-go="lock">', 1) + lst)
    host = (f'<div class="lqt tr-sun" data-tr="sun" style="{INK}"><div class="trL trA">{A}</div><div class="trL trB">{B}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    c = vx_ctl("vault", [("open", "열기"), ("lock", "지금 잠그기")],
               [("봉인 풀기 — 금이 가고 조각이 밀려남", "0–1100", "셰이더 안 단계"), ("검은 태양 — 문이 맺힘 → 열리며 커짐", "1100–2000", "강조 감속 · 대칭"),
                ("잠그기: 문이 닫힘(검은 태양 거꾸로)", "0–650", "대칭"), ("봉인 붓기 · 누르기 · 굳음", "650–2150", "셰이더 안 단계")],
               "서재 › 기밀 서고 — 인증이 풀리면 봉인이 갈라지고 서고 안으로, 5분 또는 자물쇠로 다시 잠김(글 · 봉인 자리: LibraryLists.kt 268–312, 봉인 바탕 = 화면 바탕).",
               "끝 그림으로 바로(봉인은 풀린 · 굳은 그림, 문은 150ms 교차 페이드).",
               "봉인 176dp 작은 셰이더 + 검은 태양 전체 화면 900ms — 순간에만 120Hz. 미측정.",
               "WaxSeal(paper = colorScheme.background) → LiquidTransitionHost(BlackSun, dark = fx.dark) — 앱 그대로")
    return vfig("vault", scr(host), "Ⓓ 기밀 서고 — 밀랍 봉인 → 검은 태양 (먹 위)",
                "E 바탕이 앱 먹 그대로라 봉인 · 검은 태양은 <b>지금 앱과 같은 그림</b>이다. 열린 뒤의 목록만 의뢰 목록 행(짙은 반투명 + 1px 테)으로 바뀐다.", c)


def v_solve():
    fb = ('<svg viewBox="0 0 300 174" width="100%" height="100%" aria-hidden="true"><path d="M20 110 C90 20 170 160 230 70 S290 60 280 96" fill="none" stroke="#A08F7C" stroke-width="6" stroke-linecap="round" opacity=".6"/></svg>')
    band = (f'<div class="ve-m-band"><div class="st6" data-st6="rib" data-bud="90000"><div class="fbr">{fb}</div><canvas aria-hidden="true"></canvas></div>'
            f'<div class="lqm6" data-mo="solve" data-grp="vem" style="inset:0;{INK}"><i data-a="na" style="left:20%;top:50%;width:1px;height:1px"></i><i data-a="nb" style="left:80%;top:50%;width:1px;height:1px"></i>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    rows = "".join(f"<i>{k}</i><span>{v}</span>" for k, v in [("때", "연회 다음 날 아침"), ("장소", '<span class="ve-m-lk">식기장</span> · 동쪽 회랑'), ("관련 인물", "리안 · 에드먼드 그레이 · 마거릿 인")])
    doc = (f'<div class="ve-m-doc"><div class="bnd">{ic("event", 13, 1.5)}<b>사건</b>· 관련 인물 3 · #도난</div>'
           f'<div class="bdy"><div class="dh"><span class="pt">{art("silver", 57, 57)}</span><span style="flex:1;min-width:0"><b>은 식기 도난</b><span>연회 다음 날 아침, 은 식기 넷이 사라졌다.</span></span></div>'
           f'<div class="ve-m-ib">{rows}</div><p>식기장의 은 식기 열두 벌 가운데 넷이 사라졌다. 자물쇠는 잠겨 있었다. 동쪽 회랑 바닥의 은빛 얼룩은 실버리움이었다.</p>'
           '<p>연회가 끝난 밤, 마지막으로 식기를 센 사람은 집사였다.</p></div></div>')
    tst = toast("「은 식기 도난」을 보관했어요", action="되돌리기", cls="ve-m-toast")
    body = scr(vtop("은 식기 도난", "위키 · 사건", "back", ("vem_staro", "more")) + doc + band + tst)
    extra = '<button type="button" data-vex-gnd="paper" aria-pressed="false">비교: 띠 바탕 = 종이(uBg)</button>'
    c = vx_ctl("solve", [("solve", "보관(사건 해결)")],
               [("띠가 나타남(220dp)", "0–120", "선형"), ("해결 — 양 끝 은 줄기가 자라 맞붙음", "0–900", "강조 감속"),
                ("금 액체 리본이 감김(실시간 3D)", "0–1800", "강조 감속"), ("띠가 사라짐", "1800–2150", "강조 가속"), ("보관 알림(되돌리기)", "200–", "—")],
               "사건 분류 문서를 ⋮ › 보관했을 때 한 번(Solved.kt 30–45). 띠를 누르면 바로 걷힘.",
               "띠 없이 알림만(앱 그대로 — 큰 연출 · 동작 줄이기면 부르지 않음).",
               "220dp 띠 안 3D 레이마칭 1.8초 — 리본 무대 픽셀 예산, 도는 동안 120Hz. 미측정.",
               "CaseSolvedBand(fx, onDone) = GoldRibbonStage + SolveMoment(dark = true) — 「종이」 안은 리본 무대 바탕 값과 dark 인자를 바꾸는 앱 코드 수정", extra=extra)
    return vfig("solve", body, "Ⓔ 위키 — 사건 해결 금 리본 (먹 띠가 흰 종이를 가로지름)",
                "E 위키 문서는 <b>어둡게에서도 흰 종이</b>라, 앱 그대로면 먹 #111111 고정 리본 띠 220dp(해결 줄기 dark = true 고정, Solved.kt 74)가 종이 가운데를 가로지른다. 「비교」는 리본 바탕만 종이 #FCFCFC로 바꾼 그림 — 정해 주실 것.", c)


def v_link():
    ax, ay, bx, by = link_geom()
    hA = photo_h(LKA[2])
    hB = photo_h(LKB[2])
    host = (f'<div class="lqm6" data-mo="link" data-grp="vem" style="left:0;right:0;top:74px;bottom:0;{BOARD}">'
            f'<i data-a="na" style="left:{LKA[0]}px;top:{LKA[1]}px;width:{LKA[2]}px;height:{hA}px"></i>'
            f'<i data-a="nb" style="left:{LKB[0]}px;top:{LKB[1]}px;width:{LKB[2]}px;height:{hB}px"></i>'
            '<canvas class="lqo" aria-hidden="true" style="opacity:0"></canvas></div>')
    guide = '<div class="ve-m-lg"><b>「리안」과 연결할 노드를 누르세요</b><span class="ve-m-txb">취소</span></div>'
    body = scr(board_top() + board_link() + host + guide + '<div class="ve-m-dim"></div>' + rel_sheet())
    extra = '<button type="button" data-vex-soft aria-pressed="false">은 줄 끝 150 옅어짐(새 효과 제안)</button>'
    c = vx_ctl("link", [("link", "연결(큰 연출 켬 — 앱 그대로)"), ("plain", "큰 연출 끔 — 점선이 그어짐")],
               [("은 줄기가 앞 노드에서 자라 상대에 닿음", "0–495", "강조 감속"), ("구슬 하나가 줄기를 타고 건너감", "450–900", "강조 감속"),
                ("done(.7) — 그 자리에 단서판 점선 · 양 끝 원이 보임", "630", "즉시 · 끝 원 150 맺힘"),
                ("「관계 연결」 시트가 올라옴(ve.sheet 300) · 덮개 200", "630–930", "강조 감속"), ("은 줄 그림이 사라짐(앱: 끊김 · 제안: 780–930 옅어짐)", "932", "—")],
               "추리 보드 노드 › 연결 → 다른 노드를 누른 순간(NodesScreen.kt 296–308), 순간 효과가 done(900 × .7 = 630ms)에 닿으면 선을 보이고 이름 시트를 연다(NodesScreen.kt 194–200 · 494, Moments.kt 69 · 93–94).",
               "효과 없이 끝 그림 150ms(앱 Moment 대체) — 점선이 바로 보이고 시트.",
               "줄 둘레만 그리는 2D 셰이더 900ms — 도는 동안 120Hz. 미측정.",
               "LinkMoment(from, to, state, thickness = fx.link, dark = fx.dark) — 앱 그대로. 숨겨 둔 선(hiddenEdgeId)이 done에 보일 때 E는 그 선을 점선 + 양 끝 원으로 그린다(MapCanvas 겉만)", extra=extra)
    return vfig("link", body, "Ⓕ 추리 보드 — 연결 은 줄 → 단서판 점선 (숯빛 판 위)",
                f"은 줄기는 앞 노드 오른쪽 가운데({ax:.0f}, {ay + 74:.0f})에서 뒤 노드 왼쪽 가운데({bx:.0f}, {by + 74:.0f})로 곧게 자란다 — E 점선 · 양 끝 원도 <b>같은 두 점</b>에 둔다. "
                "630ms에 은 줄 밑에서 점선이 보이고 끝 원이 맺히며, 은 줄이 걷히면 은이 식어 점선으로 남은 것처럼 읽힌다. 「에드먼드 그레이」 사진을 눌러도 된다.", c)


RIB_GUARD = ("<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
             "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")


# ═════════════════════════ JS ═════════════════════════
JS = r"""
(() => {
  const TR = __TR__, MARKL = __MARKL__;
  const EZ = { std: 'cubic-bezier(.2,0,0,1)', emd: 'cubic-bezier(.05,.7,.1,1)', ema: 'cubic-bezier(.3,0,.8,.15)', lin: 'linear' };
  const $ = (r, s) => r.querySelector(s), $$ = (r, s) => [...r.querySelectorAll(s)];
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a));
  const bez = (x1, y1, x2, y2) => (x) => { x = cl(x); let lo = 0, hi = 1, t = .5; for (let i = 0; i < 30; i++) { t = (lo + hi) / 2; const bx = 3 * (1 - t) * (1 - t) * t * x1 + 3 * (1 - t) * t * t * x2 + t * t * t; if (bx < x) lo = t; else hi = t; }
    return 3 * (1 - t) * (1 - t) * t * y1 + 3 * (1 - t) * t * t * y2 + t * t * t; };
  const E = { emd: bez(.05, .7, .1, 1), ema: bez(.3, 0, .8, .15), std: bez(.2, 0, 0, 1) };
  const rmOn = (f) => document.body.classList.contains('rm') || (f && f.classList.contains('ve-m-rmon')) || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const phAnims = (f) => { const p = $(f, '.ph'); return p ? p.getAnimations({ subtree: true }) : []; };
  const setOut = (f, t, max) => { const r = $(f, '[data-vem-scrub],[data-vex-scrub]'), o = $(f, '.ve-m-scr output'); if (r) { if (max != null) r.max = Math.max(1, Math.round(max)); r.value = Math.round(t); } if (o) o.textContent = Math.round(t) + 'ms'; };

  // ═════ ② 트랙: 휴대폰 안 요소에 Web Animations — 다시 · 동작 줄이기 · 밝게 · 시간 끌기 ═════
  const build = (f, name) => {
    const T = TR[f.dataset.vem]; const tr = T && T[name]; if (!tr) return 0;
    const ph = $(f, '.ph'); phAnims(f).forEach((a) => a.cancel());
    f.dataset.st = name; const R = rmOn(f); let end = 0; const seen = new Map();
    tr.forEach((s) => {
      const els = $$(ph, s.s); if (!els.length) { console.warn('ve-m: 없음', s.s); return; }
      els.forEach((el) => {
        const last = Object.assign({}, s.k[s.k.length - 1]), first = Object.assign({}, s.k[0]); delete last.offset; delete first.offset;
        const props = Object.keys(first), had = seen.get(el) || new Set();
        const fill = props.some((p) => had.has(p)) ? 'forwards' : 'both'; props.forEach((p) => had.add(p)); seen.set(el, had);
        if (R) {
          // 동작 줄이기: 끝 상태로 즉시, 나타남 · 사라짐만 150ms 투명도
          if ((s.f === 'in' || s.f === 'out') && 'opacity' in last) { el.animate([Object.assign({}, last, { opacity: first.opacity ?? (s.f === 'in' ? 0 : 1) }), last], { duration: 150, easing: 'linear', fill }).persist(); end = Math.max(end, 150); }
          else el.animate([last, last], { duration: 1, fill }).persist();
          return;
        }
        el.animate(s.k, { delay: s.t, duration: Math.max(1, s.d), easing: EZ[s.e] || s.e, fill }).persist();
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
    if (!f.dataset.st) build(f, f.dataset.auto || Object.keys(TR[f.dataset.vem] || {})[0]);
    cancelAnimationFrame(f.__raf);
    if (!phAnims(f).length) build(f, f.dataset.st);
    phAnims(f).forEach((a) => { a.pause(); a.currentTime = t; }); setOut(f, t);
  };
  const setLight = (f, on) => { const p = $(f, '.ph'); if (!p) return; p.classList.toggle('lt', on); p.classList.toggle('dk', !on); };
  document.addEventListener('click', (e) => {
    const rm = e.target.closest('[data-vem-rm]');
    if (rm) { const f = rm.closest('figure'); const on = rm.getAttribute('aria-pressed') !== 'true'; rm.setAttribute('aria-pressed', on ? 'true' : 'false'); f.classList.toggle('ve-m-rmon', on);
      if (f.dataset.vem) play(f, f.dataset.st || f.dataset.auto); else if (f.dataset.vex) { holdLive(f, on); vxRun(f, f.dataset.act || null); } return; }
    const lt = e.target.closest('[data-vem-lt]');
    if (lt) { const f = lt.closest('figure'); const on = lt.getAttribute('aria-pressed') !== 'true'; lt.setAttribute('aria-pressed', on ? 'true' : 'false'); setLight(f, on); play(f, f.dataset.st || f.dataset.auto); return; }
    const b = e.target.closest('[data-vem-run]'); if (b) { play(b.closest('[data-vem]'), b.dataset.vemRun); return; }
    const g = e.target.closest('[data-vem-go]'); if (g) { const f = g.closest('[data-vem]'); if (f && g.dataset.vemGo) { e.preventDefault(); play(f, g.dataset.vemGo); } }
  });
  document.addEventListener('input', (e) => { const r = e.target.closest('[data-vem-scrub]'); if (r) scrub(r.closest('[data-vem]'), +r.value); });
  // 캡션이 길어 그림 전체로는 반이 보이지 않으므로 휴대폰 틀(.ph)이 반쯤 보이면 재생
  const io = new IntersectionObserver((es) => es.forEach((en) => { if (!en.isIntersecting) return; const f = en.target.closest('figure'); io.unobserve(en.target); if (f.dataset.auto) play(f, f.dataset.auto); }), { threshold: .5 });
  document.querySelectorAll('figure[data-vem]').forEach((f) => { if (f.dataset.auto) { build(f, f.dataset.auto); phAnims(f).forEach((a) => { a.pause(); a.currentTime = 0; }); } io.observe($(f, '.ph')); });

  // ═════ ③ 효과 — 지금 앱 셰이더(LQ2 · GLX)에 진행값을 넘긴다. 내 보기에만(다른 모듈의 data-lq2 단추가 건드리지 못하게 고정) ═════
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.ve-m-kick-none', null); };
  const pin = (v) => { if (!v || v.__vem) return; let fz = v.freeze; Object.defineProperty(v, 'freeze', { get() { return fz; }, set(x) { if (v.__vemOwn) fz = x; } }); v.__vem = 1; };
  const lqAt = (cv, t) => { const v = viewOf(cv); if (!v) return false; pin(v); v.__vemOwn = 1; v.freeze = t; v.__vemOwn = 0; v.an = {}; v.dirty = true; kick(); return true; };
  const drawSeal = (cv, t, b, paper) => {
    if (typeof GLX === 'undefined' || !GLX || GLX.lost) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return true;
    const d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(MARKL), uMet: .06, uPaper: GLX.lin(paper || '#111111'), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); cv.classList.add('on'); return true;
  };
  const say = (f, t) => { const el = $(f, '.ve-m-say'); if (el) el.textContent = t; };
  const fadeIn = (el) => el && el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150, easing: 'linear' });
  const holdLive = (f, on) => { const l = L(); if (!l) return; l.views.filter((v) => v.live && f.contains(v.el)).forEach((v) => { v.still = on; v.dirty = true; }); kick(); };
  const dirtyIn = (el) => { el.querySelectorAll('canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); };
  const VX = {};

  // Ⓐ 사무소
  VX.home = {
    len: { open: 1800, close: 1500, toFr: 1000, toHg: 800 },
    flipSet(f, x) { const h = $(f, '.lqst.hm6'), cc = $(h, 'canvas.cardcv'); h.dataset.flip = x.toFixed(3); cc.style.display = x <= .001 ? 'none' : 'block'; cc.style.opacity = sg(x, .66, .92).toFixed(3);
      h.querySelectorAll('canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); },
    seek(f, a, ms) { const cv = $(f, '.lqt > canvas.lqo');
      if (a === 'open' || a === 'close') { const p = a === 'open' ? ms / 1800 : 1 - ms / 1500; if (!lqAt(cv, cl(p))) $(f, '.lqt .trB').style.clipPath = p > .7 ? 'none' : ''; }
      if (a === 'toFr' || a === 'toHg') { lqAt(cv, 0); $(f, '.lqt .trB').style.clipPath = ''; }
      if (a === 'toFr') VX.home.flipSet(f, cl(ms / 1000)); if (a === 'toHg') VX.home.flipSet(f, 1 - cl(ms / 800)); },
    init(f) { VX.home.flipSet(f, 1); lqAt($(f, '.lqt > canvas.lqo'), 0); },
  };
  // Ⓑ 물결 · 수은 막
  VX.wave = {
    len: { wave: 960, waveb: 700, sweep: 760 },
    gnd(f, on) { setLight(f, on); $$(f, '.lqt').forEach((h) => h.style.setProperty('--bg', on ? '#F9F9F9' : '#111111')); dirtyIn(f); },
    seek(f, a, ms) { const w = $(f, '.ve-m-wv'), s = $(f, '.ve-m-sw');
      if (a === 'sweep') { w.classList.add('ve-m-off'); s.classList.remove('ve-m-off'); lqAt($(s, 'canvas.lqo'), cl(ms / 760)); }
      else { s.classList.add('ve-m-off'); w.classList.remove('ve-m-off'); lqAt($(w, 'canvas.lqo'), a === 'wave' ? cl(ms / 960) : 1 - cl(ms / 700)); } },
    init(f) { lqAt($(f, '.ve-m-wv canvas.lqo'), 0); lqAt($(f, '.ve-m-sw canvas.lqo'), 0); },
  };
  // Ⓒ 저장 물결 — 밑선 자리 = 「저장됨」 글자 밑
  VX.save = {
    len: { save: 900 },
    place(f) { const host = $(f, '.lqm6[data-mo=save]'), sv = $(f, '.ve-m-top .sv'), i = $(host, '[data-a=line]'); const r0 = host.getBoundingClientRect(), r = sv.getBoundingClientRect();
      const k = host.offsetWidth / (r0.width || 1); i.style.cssText = `left:${(r.left - r0.left) * k + 4}px;top:${(r.bottom - r0.top) * k + 1}px;width:${r.width * k - 8}px;height:2px`; },
    gnd(f, on) { setLight(f, on); const host = $(f, '.lqm6[data-mo=save]'); host.style.setProperty('--bg', on ? '#F9F9F9' : '#111111'); dirtyIn(host); },
    seek(f, a, ms) { lqAt($(f, '.lqm6[data-mo=save] canvas.lqo'), cl(ms / 900)); },
    init(f) { VX.save.place(f); lqAt($(f, '.lqm6[data-mo=save] canvas.lqo'), 1); },
  };
  // Ⓓ 기밀 서고 — 봉인 → 검은 태양
  VX.vault = {
    len: { open: 2000, lock: 2150 },
    sun(f, t) { const cv = $(f, '.lqt.tr-sun > canvas.lqo'); if (!lqAt(cv, t)) $(f, '.lqt.tr-sun .trB').style.clipPath = t > .5 ? 'none' : ''; },
    seek(f, a, ms) { const sc = $(f, 'canvas.ve-m-seal');
      if (a === 'open') { drawSeal(sc, 1, cl(ms / 1100)); VX.vault.sun(f, sg(ms, 1100, 2000)); }
      if (a === 'lock') { VX.vault.sun(f, 1 - sg(ms, 0, 650)); drawSeal(sc, ms < 650 ? 0 : sg(ms, 650, 2150), 0); } },
    init(f) { VX.vault.sun(f, 0); let n = 90; const tryS = () => { if (!drawSeal($(f, 'canvas.ve-m-seal'), 1, 0) && n-- > 0) requestAnimationFrame(tryS); }; tryS(); },
  };
  // Ⓔ 사건 해결 — 금 리본(3D) + 해결 줄기
  VX.solve = {
    len: { solve: 2150 },
    rib: (f) => viewOf($(f, '.st6 canvas')),
    tint(f) { const v = VX.solve.rib(f); if (!v || v.__vemT) return !!v; const b = v.build;
      v.build = (now, rc, vv) => { const r = b(now, rc, vv) || {}; if (f.dataset.gnd === 'paper') { r.bgc = '#FCFCFC'; if (r.U && r.U.uBg) r.U.uBg = GLX.lin('#FCFCFC'); } return r; }; v.__vemT = 1; return true; },
    gnd(f, paper) { if (paper) f.dataset.gnd = 'paper'; else delete f.dataset.gnd; const host = $(f, '.lqm6[data-mo=solve]'); host.style.setProperty('--bg', paper ? '#FCFCFC' : '#111111');
      VX.solve.tint(f); const v = VX.solve.rib(f); if (v) v.dirty = true; const m = viewOf($(host, 'canvas.lqo')); if (m) m.dirty = true; kick(); },
    seek(f, a, ms, playing) { const band = $(f, '.ve-m-band'), sn = $(f, '.ve-m-toast'), cv = $(f, '.lqm6[data-mo=solve] canvas.lqo');
      band.style.opacity = (sg(ms, 0, 120) * (1 - E.ema(sg(ms, 1800, 2150)))).toFixed(3);
      sn.style.opacity = E.emd(sg(ms, 200, 500)).toFixed(3);
      sn.querySelectorAll('.rl').forEach((r) => { r.style.transform = `scaleX(${E.std(sg(ms, 200, 500)).toFixed(3)})`; });
      const v = VX.solve.rib(f); if (v) { VX.solve.tint(f); v.still = !playing; v.an = { m: { t0: performance.now() - Math.min(ms, 1800), dur: 1800 } }; v.dirty = true; kick(); }
      lqAt(cv, sg(ms, 0, 900)); },
    init(f) { const v = VX.solve.rib(f); if (v) { v.still = true; VX.solve.tint(f); } const sn = $(f, '.ve-m-toast'); sn.style.opacity = 0; $(f, '.ve-m-band').style.opacity = 0; lqAt($(f, '.lqm6[data-mo=solve] canvas.lqo'), 0); },
  };
  // Ⓕ 연결 은 줄 → 단서판 점선 → 관계 연결 시트
  VX.link = {
    len: { link: 1100, plain: 600 },
    seek(f, a, ms) { const cv = $(f, '.lqm6[data-mo=link] canvas.lqo'), sh = $(f, '.ve-m-lks'), g = $(f, '.ve-m-lg'), dim = $(f, '.ve-m-dim');
      const ln = $(f, '.ve-m-board .lk .d'), ca = $(f, '.ve-m-board .lka'), cb = $(f, '.ve-m-board .lkb');
      const soft = f.dataset.soft === '1';
      g.style.opacity = (1 - sg(ms, 0, 150)).toFixed(3);
      if (a === 'plain') {   // 큰 연출 꺼짐: 은 줄 없음, 점선이 그어지고 시트는 바로
        cv.style.opacity = 0; lqAt(cv, 0);
        ca.style.opacity = sg(ms, 0, 100).toFixed(3); ln.style.clipPath = `inset(0 ${(100 * (1 - E.std(sg(ms, 0, 450)))).toFixed(2)}% 0 0)`;
        const pb = E.std(sg(ms, 400, 550)); cb.style.opacity = pb.toFixed(3); cb.style.transform = `scale(${(.4 + .6 * pb).toFixed(3)})`;
        dim.style.opacity = E.std(sg(ms, 0, 200)).toFixed(3); sh.style.transform = `translateY(${(105 * (1 - E.emd(sg(ms, 0, 300)))).toFixed(2)}%)`; return; }
      // 큰 연출 켬: 앱 LinkMoment 900 — done(.7 = 630)에 선(E 점선 · 양 끝 원)이 보이고 시트
      const t = sg(ms, 0, 900); lqAt(cv, t);
      cv.style.opacity = ms <= 0 ? 0 : (soft ? (1 - sg(ms, 780, 930)).toFixed(3) : (ms < 932 ? 1 : 0));
      const on = ms >= 630; ln.style.clipPath = on ? 'inset(0 0% 0 0)' : 'inset(0 100% 0 0)'; ca.style.opacity = on ? 1 : 0;
      const pb = E.std(sg(ms, 630, 780)); cb.style.opacity = on ? pb.toFixed(3) : 0; cb.style.transform = `scale(${(.4 + .6 * pb).toFixed(3)})`;
      dim.style.opacity = E.std(sg(ms, 630, 830)).toFixed(3); sh.style.transform = `translateY(${(105 * (1 - E.emd(sg(ms, 630, 930)))).toFixed(2)}%)`; },
    init(f) { VX.link.seek(f, 'link', 0); },
  };

  const RAF = new WeakMap();
  function vxRun(f, a) {
    const X = VX[f.dataset.vex]; if (!X) return; a = a || Object.keys(X.len)[0]; f.dataset.act = a; const ms = X.len[a];
    cancelAnimationFrame(RAF.get(f)); setOut(f, 0, ms);
    if (rmOn(f)) { X.seek(f, a, ms, false); fadeIn($(f, '.ph .scr')); setOut(f, ms); say(f, '동작 줄이기 — 끝 그림 · 150ms 투명도'); return; }
    say(f, `${f.querySelector(`[data-vex-run="${a}"]`)?.textContent || a} — ${ms}ms`);
    const t0 = performance.now();
    const tick = (now) => { const t = Math.min(ms, now - t0); X.seek(f, a, t, t < ms); setOut(f, t); if (t < ms) RAF.set(f, requestAnimationFrame(tick)); };
    RAF.set(f, requestAnimationFrame(tick));
  }
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-vex-run]'); if (b) { vxRun(b.closest('[data-vex]'), b.dataset.vexRun); return; }
    const gd = e.target.closest('[data-vex-gnd]'); if (gd) { const f = gd.closest('[data-vex]'); const on = gd.getAttribute('aria-pressed') !== 'true'; gd.setAttribute('aria-pressed', on ? 'true' : 'false');
      const X = VX[f.dataset.vex]; if (X.gnd) X.gnd(f, on); const a = f.dataset.act || Object.keys(X.len)[0]; X.seek(f, a, X.len[a], false); setOut(f, X.len[a], X.len[a]); return; }
    const sf = e.target.closest('[data-vex-soft]'); if (sf) { const f = sf.closest('[data-vex]'); const on = sf.getAttribute('aria-pressed') !== 'true'; sf.setAttribute('aria-pressed', on ? 'true' : 'false'); f.dataset.soft = on ? '1' : ''; vxRun(f, 'link'); return; }
    const g = e.target.closest('[data-vex-go]'); if (g) { const f = g.closest('[data-vex]'); if (f) { e.preventDefault(); vxRun(f, g.dataset.vexGo); } }
  });
  document.addEventListener('input', (e) => { const r = e.target.closest('[data-vex-scrub]'); if (!r) return; const f = r.closest('[data-vex]'), X = VX[f.dataset.vex];
    const a = f.dataset.act || Object.keys(X.len)[0]; f.dataset.act = a; r.max = X.len[a]; cancelAnimationFrame(RAF.get(f)); X.seek(f, a, +r.value, false); setOut(f, +r.value); });
  const initVX = () => document.querySelectorAll('figure[data-vex]').forEach((f) => { try { VX[f.dataset.vex].init(f); } catch (err) { console.warn('ve-m init', err); } });
  const wait = (n = 120) => { if (L() || n <= 0) { initVX(); setTimeout(initVX, 400); return; } requestAnimationFrame(() => wait(n - 1)); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => wait()); else wait();
})();
"""


# ═════════════════════════ 구역 ═════════════════════════
_SP = [splash_phone(), splash_phone(light=True), splash_rm_phone()]
_MV = [m_line(), m_choice(), m_pin(), m_dash(), m_unfold(), m_drawer(), m_rail(), m_sheet(), m_dialog(), m_archive()]
_VX = [v_home(), v_wave(), v_save(), v_vault(), v_solve(), v_link()]

MOTION_NOTES = ('<div class="ve-m-ref"><h3>모션 토큰 — 변형 E (브리프 3 E 값 ↔ 앱 CvMotion)</h3>' + tokens_table()
                + '<p><b>성격 = 화면마다 제 장면.</b> 공통 움직임은 시트 · 확인 창 · 메뉴 · 괘선 알림 넷(ve.sheet · ve.dialog · ve.menu · ve.rule)뿐이고, 나머지는 그 화면에서만 돈다 — '
                  '원고 = 자막 줄이 아래에서(ve.line) · 화자 = 오른쪽 선택지(ve.choice), 추리 보드 = 쪽지가 위에서 내려앉고(ve.pin) 점선이 그어짐(ve.dash), 위키 = 머리 띠부터 종이가 펼쳐짐(ve.unfold), 펼친 화면 패널 = 레일 고리가 옮겨 감(ve.cur). '
                  '사무소 · 서랍 · 화면 넘김 · 뒤로 · 예측 뒤로는 <b>앱 그대로</b>(Root.kt 400–416) — 새 장면을 얹지 않았다.</p>'
                  '<p><b>사다리 밖 새 값</b>: 200(ve.line · ve.pin — 앱 뒤로와 같은 수) · 250(확인 창 들어옴) · 90 간격(쪽지 여럿 · 종이 몸) · 30 간격(선택지). 나머지는 150 · 300 · 450 · 앱 덮개 200/150. '
                  '<b>되튐(스프링 넘침) 없음</b> — 곡선은 표준 · 강조 감속 · 강조 가속 셋. 늘 도는 장식 움직임 없음 — 모두 누른 순간에만.</p>'
                  '<p><b>눌림</b>은 앱 그대로(머티리얼 눌림 상태 · 리플) — E 브리프에 눌림 값이 없어 새로 정하지 않았다.</p>'
                  '<p><b>밝게 · 어둡게.</b> 칸마다 「밝게」 단추 — 움직임 값은 같고 바탕만 바뀐다. 덮개는 둘 다 검정 32%(앱 그대로), 그림자 진하게 / 옅게. 추리 보드 판 · 위키 종이 · 사무소 무대는 밝게에서도 그대로(장면이므로).</p>'
                  '<p><b>참고안.</b> 정지 부품은 게임에서 본 것: 대화 자막 · 오른쪽 세로 선택지(sp-visual-survey V1 · V2 「선택지 = 오른쪽 가운데 짙은 반투명 막대」), 단서판 찢긴 종이 · 흰 테 사진 · 양 끝 원 점선(V5 · sp-gap-fill-browser 1.2), '
                  '신문 · 기록의 밝은 종이 + 짙은 머리 띠(1.4 · 1.16), 캐릭터 레일 고리 + 남청 빛 꼬리(1.10), 괘선 알림(1.5). '
                  '<b>움직임(자막이 올라옴 · 쪽지가 내려앉음 · 점선이 그어짐 · 종이가 펼쳐짐)은 실버 팰리스에서 확인하지 못했다</b> — 값은 브리프 3 E. '
                  '「종이가 펼쳐짐 · 차례로 나타남」은 다른 게임(리버스:1999 대화 상자 펼침 · 시차 등장, sp-gap-fill-browser 4절)과 실버 팰리스 테스트판 편지가 봉투에서 올라오는 장면(1.15)을 참고로만 봤다.</p></div>')

VX_NOTES = ('<div class="ve-m-ref"><h3>효과 — 변형 E에서 무엇이 그대로이고 무엇이 바뀌나</h3><ul>'
            '<li><b>셰이더 · 길이 · 켜지는 곳은 모두 앱 그대로.</b> 위 여섯 칸은 탐정 모션 시안 WebGL 원본(앱 core/effects AGSL의 원본)을 띄워 진행값만 넘긴다. 「시간 끌기」 = 셰이더 진행값을 손으로. '
            '이 칸들은 같은 페이지의 다른 모듈 단추(data-lq2)가 건드리지 못하게 진행값을 이 모듈만 바꾼다.</li>'
            '<li><b>바탕이 앱 먹 그대로</b>라 사무소 · 물결 · 수은 막 · 저장 물결 · 봉인 · 검은 태양은 <b>지금 앱과 같은 그림</b>이다(밝게도 앱 #F9F9F9 그대로). E가 바꾸는 건 그 위 · 아래의 화면 겉(자막 · 의뢰 목록 행 · 흰 종이 문서 · 숯빛 보드)뿐.</li>'
            '<li><b>볼거리 — 연결 은 줄 → 단서판 점선(Ⓕ).</b> 앱은 은 줄 900ms 가운데 done(630ms)에 숨겨 둔 진짜 선을 보이고 관계 시트를 연다. E는 그 진짜 선을 <b>양 끝 원 점선</b>으로 그리고, 은 줄기와 <b>같은 두 점</b>(앞 노드 오른쪽 가운데 → 뒤 노드 왼쪽 가운데)에 둔다 — 은 줄기 끝 방울 자리에 점선 끝 원이 맺혀 「은이 식어 점선으로 남음」으로 읽힌다. '
            '앱은 932ms에 은 그림을 끊는데, 3px 은 줄 밑에 1px 점이 이미 깔려 있어 끊김이 거의 안 보인다. 그래도 「은 줄 끝 150 옅어짐」 단추(새 효과 제안, 780–930)를 켜면 더 부드럽다 — 정해 주실 것. '
            '<b>점선이 그어지는 움직임(ve.dash)은 큰 연출이 꺼졌을 때만</b> — 켜져 있을 때 또 그으면 은 줄과 두 번 긋는 셈이고, 시트가 열리는 때(630)와도 어긋난다.</li>'
            '<li><b>주의 — 금 리본 띠(Ⓔ).</b> 리본 무대 바탕 · 해결 줄기는 먹 고정(Solved.kt 74 dark = true). E 위키 문서는 어둡게에서도 흰 종이라 먹 띠 220dp가 종이를 가로지른다. '
            '길은 둘: ① 그대로(사건이 닫히는 한 번이라 대비가 「종결」을 알림) ② 띠 바탕 = 종이(앱 코드 두 곳 수정, 금 리본이 밝은 바탕에서 덜 보임 — 「비교」 단추). <b>정해 주실 것.</b></li>'
            '<li><b>성능.</b> 잰 값은 커버 화면 홈 무대 하나뿐(StageLadder.kt 19–24: 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19). 그 밖(녹는 전환 · 2D 전환 셰이더 · 봉인 · 리본 띠 · 펼친 화면 · 120Hz)은 <b>미측정</b>. '
            'E는 효과를 늘리지 않아 효과 비용은 지금과 같다. 모션 구역의 새 움직임은 모두 계층 변환(위치 · 투명도 · 클립) + 작은 그림자(ve.pin의 shadowElevation)라 GPU 합성만 쓴다. 높이가 바뀌는 보관 접힘만 배치를 다시 한다 — LazyColumn animateItem이 맡는 범위.</li>'
            '<li><b>동작 줄이기</b>는 효과마다 앱의 대체 그대로: 순간 = 끝 그림 150ms, 전환 = 바로 바뀜, 봉인 = 끝 그림, 리본 = 띠 없이 알림만, 무대 = 정지 그림.</li></ul></div>'
            + RIB_GUARD)

REVIEW_HTML = ('<div class="ve-m-ref"><h3>보여 드리기 전 검토 — 이 모듈(스플래시 · 모션 · 효과)</h3><table class="ve-m-tk">'
               '<tr><th>갈래</th><th>항목</th><th>결과</th><th>비고</th></tr>__REVIEW__</table></div>')
REVIEW = [
    ("사용성", "누르는 순서 · 항목 · 글", "앱 그대로", "화자 고르기만 자리가 바뀜(초상 위 드롭다운 → 오른쪽 세로 선택지) — 항목 · 순서는 같음"),
    ("사용성", "기다림", "늘지 않음", "새 움직임은 모두 450ms 이하, 관계 시트 · 확인 창은 앱처럼 바로 뜸. 스플래시 1600은 앱 상한 그대로"),
    ("사용성", "크기 하한(300px 틀)", "맞음", "목록 줄 48 · 메뉴 · 선택지 줄 38 · 누름 38 이상, 본문 11 이상(쪽지 11 · 보조 9.5)"),
    ("사용성", "동작 줄이기", "맞음", "칸마다 단추 + body.rm + 시스템 설정. 즉시 또는 150 투명도, 효과는 앱 대체 그대로"),
    ("사용성", "덮개", "앱 그대로", "검정 32% 하나 · 200 / 150(폴드8은 흐림 16dp 함께 — 시안은 흐림 없이)"),
    ("난잡함", "늘 도는 장식 움직임", "없음", "모두 누른 순간 한 번. 레일 빛 꼬리도 가만히 있음"),
    ("난잡함", "공통 움직임 수", "넷", "시트 · 창 · 메뉴 · 괘선 알림만 공통, 나머지는 그 화면에서만"),
    ("난잡함", "색", "맞음", "보라 = 보내기 · 지금 화자 · ✓ · 고른 노드 · 입력 포커스, 남청 = 지금 항목, 금 = 쓰는 중 점, 링크 = 링크 색"),
    ("주의", "밝게에서 추리 보드 판 · 위키 종이 · 금 리본 띠", "정해 주실 것", "장면이라 밝게에서도 그대로 — 위 막대와 판 색이 갈림"),
    ("주의", "스플래시 · 쪽지 · 점선 · 종이 펼침 움직임", "(새 효과)", "게임에서 움직임은 확인 못 함 — 값은 브리프 3"),
]


def _js():
    return JS.replace("__TR__", json.dumps(TR, ensure_ascii=False)).replace("__MARKL__", json.dumps(_MARKL))


SECTIONS = [
    {"id": "ve-splash", "nav": "스플래시", "title": "스플래시 — 숯빛 판 위 쪽지 셋이 점선으로 이어지고 「Civilight」",
     "lede": "앱을 켜면 시스템 스플래시와 같은 먹에서 숯빛 판으로 옅게 바뀌고, 쪽지 셋(원고 · 위키 · 추리 보드)이 차례로 내려앉아 점선으로 이어진 뒤 가운데 「Civilight」가 올라온다. 그다음 사무소로 넘어간다. 지금 앱의 액체 은 스플래시 자리를 바꾸는 안이라 (새 효과). 합 1600ms · 강제 재생 · 동작 줄이기면 장면 없이.",
     "items": _SP, "notes": ""},
    {"id": "ve-motion", "nav": "모션", "title": "모션 — 화면마다 제 장면의 등장 방식",
     "lede": "화면 구성 · 글 · 누르는 순서는 지금 앱 그대로, 길이는 앱 CvMotion 사다리 위. 원고는 자막 줄이 올라오고, 추리 보드는 쪽지가 내려앉고 점선이 그어지며, 위키 문서는 종이가 펼쳐진다. 칸마다 「다시」 · 「동작 줄이기」 · 「밝게」 · 「시간 끌기」(막대를 끌면 그 순간에 멈춤). 휴대폰 안을 직접 눌러도 된다.",
     "items": _MV, "notes": ""},
    {"id": "ve-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과를 E 화면 위에서",
     "lede": "앱에 이미 있는 효과(모래시계 무대 · 현상 액자 · 녹는 전환 · 장 넘기기 물결 · 수은 막 · 저장 물결 · 밀랍 봉인 · 검은 태양 · 금 리본 · 연결 은 줄)를 E 화면 위에서 실제로 돌린다. E 바탕은 앱 먹 그대로라 대부분 지금 앱과 같은 그림 — 볼거리는 연결 은 줄이 단서판 점선으로 이어지는 자리(Ⓕ).",
     "items": _VX, "notes": ""},
]


def _finish():
    rv = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in REVIEW)
    SECTIONS[0]["notes"] = splash_notes()
    SECTIONS[1]["notes"] = MOTION_NOTES
    SECTIONS[2]["notes"] = VX_NOTES + (REVIEW_HTML.replace("__REVIEW__", rv) if REVIEW else "") + "<script>" + _js() + "</script>"


_finish()
