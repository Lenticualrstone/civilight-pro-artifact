"""4판 변형 B 「먹과 아이보리」 — 스플래시 · 모션 · 효과(VFX · 렌더링). 클래스 접두사 vb-m-.

변형 B의 움직임 성격 = 「종이가 아래에서 올라오고 펴짐」 — 게임의 편지(봉투에서 아이보리 편지지가 위로 쓱 올라옴, 1.15 테스트판) ·
신문 발행(아이보리 신문 한 면, 1.16) · 기록 창(밝은 종이 몸 + 짙은 머리 띠, 1.4) · 이름 입력 「Confirm」 밑 깃펜 획(1.9).
근거: research/sp-gap-fill-browser.md 1.4 · 1.9 · 1.14–1.16, research/sp-v4-whole-ui-grammar.md 2절(읽는 것은 아이보리 종이),
      research/splash-motion.md · splash-motion-graphics.md(써 내려가기 = clip-path 드러내기, 번쩍임 금지, 동작 줄이기),
      research/sp-motion-vfx.md 0 · 6절(길이 사다리 150/300/450/900 = Compose 강성 상수).

지금 앱에서 확인한 것(바꾸지 않는 값):
- 모션 토큰 core/designsystem Components.kt 79–88(CvMotion: 표준 · 강조 감속 · 강조 가속, 150 · 300 · 450 · 900),
  core/effects Motion.kt 20–40(Ease.SP 대칭 0.4,0,0.2,1), 동작 줄이기 = ANIMATOR_DURATION_SCALE 0(Motion.kt 13–18).
- 화면 전환 app Root.kt 404–415(밀어 넣기 = 가로 1/8 + 300 강조 감속, 뒤로 = 200 강조 가속), LiquidNav.kt 40–80(물결 · 수은 막 자리).
- 스플래시 app Root.kt 250–268 · 446–468(탐정 테마 + 큰 연출이면 SilverSplash 1600 + 350 교차 페이드, 강제 재생, 동작 줄이기면 장면 없이),
  themes.xml(시스템 스플래시 = 바탕색만, 아이콘 투명 · splash_bg 밝게 #F9F9F9 / 어둡게 #111111), 첫 화면 = 사무소(Root.kt 197 HomeKey).
- 효과 자리: 홈 무대 · 보기 · 열기 feature/home Home.kt 261 · 402–448, melt/HomeMelt.kt 80 · 166 · 193(1000/800 · 1800/1500 · 낮음 960/700),
  저장 물결 feature/scenario Editor.kt 590–597, 밀랍 봉인 + 검은 태양 feature/home LibraryLists.kt 225–275(1100 + 900 / 650 + 1500),
  금 리본 feature/wiki Solved.kt 33–66 · PageDetailScreen.kt 300–312(사건 문서 보관 때, 1800 + 350), 연결 은 줄 feature/mindmap NodesScreen.kt 194–201,
  품질 사다리 core/effects stage/StageLadder.kt 18–37, 주사율 EffectsPacing.kt(평소 60 · 효과 도는 동안 120).
- 화면 글: 사무소 정리 HomeArrange.kt 95–200(줄 72dp · 간격 8dp · 비켜서기 tween 160 · 든 줄 먹 테 · 점선 칸),
  문서 노드 고르기 mindmap Dialogs.kt 240–301(「전체 선택」 · 「N개 추가」 · 비면 꺼짐), 관계 시트 Dialogs.kt 107–150,
  장 보관 scenario Manuscript.kt 127–131 · 163–247, 문서 보관 wiki PageDetailScreen.kt 300–312, 기밀 서고 LibraryLists.kt 276–300.
"""
import json

from base import ic, phone, IC
from v4_kit import top, pill, row, toast, num, field, art
import dm

PREFIX = "vb-m-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    _FB = _H.FB
    _HUE0 = _H._hue_of("#8FB2F2")
    _MARKL = _m["gl"].TOK["markL"]

# ── 아이콘(앱 머티리얼 아이콘 자리, 가는 선) ──
IC.setdefault("vbm_drag", '<circle cx="9" cy="6" r="1.2"/><circle cx="15" cy="6" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="18" r="1.2"/><circle cx="15" cy="18" r="1.2"/>')
IC.setdefault("vbm_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vbm_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vbm_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("vbm_dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("vbm_fopen", '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>')
IC.setdefault("vbm_more", '<circle cx="12" cy="5.5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="18.5" r="1.3"/>')
IC.setdefault("vbm_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("vbm_starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')
IC.setdefault("vbm_hist", '<path d="M5 19h14M7 16l9-9 2 2-9 9H7z"/><path d="M14 5l3-1-1 3"/>')
IC.setdefault("vbm_err", '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16v.4"/>')

# ── 이징 · 길이(앱 CvMotion 그대로) ──
EZ = {"std": ("표준", "0.2, 0, 0, 1", "CvMotion.Standard"),
      "emd": ("강조 감속", "0.05, 0.7, 0.1, 1", "CvMotion.EmphasizedDecelerate"),
      "ema": ("강조 가속", "0.3, 0, 0.8, 0.15", "CvMotion.EmphasizedAccelerate"),
      "sp": ("대칭", "0.4, 0, 0.2, 1", "FastOutSlowInEasing(= Ease.SP)"),
      "lin": ("선형", "—", "LinearEasing")}

# ── 트랙: 휴대폰 안 요소에 Web Animations로 건다. 같은 값으로 사양 표를 만든다(한 곳에서) ──
TR = {}


def S(sel, kf, t=0, d=300, e="emd", f="", g=0, lab=None):
    """sel = 휴대폰(.ph) 안 선택자, kf = 키프레임(카멜 표기), t = 시작 ms, d = 길이 ms, e = 이징, f = 동작 줄이기('in' · 'out'), g = 여러 개면 간격 ms."""
    return {"s": sel, "k": kf, "t": t, "d": d, "e": e, "f": f, "g": g, "lab": lab}


def spec_table(steps, extra=()):
    rows = []
    for s in steps:
        if not s.get("lab"):
            continue
        nm, bz, _ = EZ[s["e"]]
        a, b = s["t"], s["t"] + s["d"]
        props = sorted({k for kf in s["k"] for k in kf if k != "offset"})
        pn = {"transform": "위치 · 크기", "opacity": "투명도", "clipPath": "드러냄(클립)", "height": "높이", "width": "폭",
              "boxShadow": "테 · 그림자", "backgroundColor": "면 색", "color": "글 색"}
        rows.append(f'<tr><td>{s["lab"]}</td><td class="ms">{a}–{b}</td><td>{" · ".join(pn.get(p, p) for p in props)}</td>'
                    f'<td>{nm}{f" <code>{bz}</code>" if bz != "—" else ""}</td></tr>')
    rows += [f"<tr><td>{a}</td><td class=\"ms\">{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in extra]
    return ('<table class="vb-m-tb"><tr><th>무엇이</th><th>ms</th><th>속성</th><th>이징</th></tr>' + "".join(rows) + "</table>")


def ctl(fid, runs, auto=None, rm="150ms 교차 페이드(투명도만)", compose="", tables=None, note=""):
    """캡션 아래 조작 줄: 단추(트랙) · 3배 느리게 · 동작 줄이기로 보기 · 진행 막대 · 사양 표 · Compose 한 줄."""
    b = "".join(f'<button type="button" data-vbm-run="{k}"{" class=\"main\"" if i == 0 else ""}>{n}</button>' for i, (k, n) in enumerate(runs))
    b += '<button type="button" data-vbm-x="slow" aria-pressed="false">3배 느리게</button><button type="button" data-vbm-x="rm" aria-pressed="false">동작 줄이기로 보기</button>'
    tb = ""
    for name, title in (tables or []):
        tb += f'<p class="vb-m-tt">{title}</p>' + spec_table(TR[fid][name])
    cp = f'<p class="vb-m-cp">Compose: <code>{compose}</code></p>' if compose else ""
    nt = f'<p class="vb-m-nt">{note}</p>' if note else ""
    return (f'<div class="vb-m-ctl">{b}</div><div class="vb-m-pg" aria-hidden="true"><i></i></div>'
            f'<p class="vb-m-rmn"><b>동작 줄이기</b> {rm}</p>{tb}{cp}{nt}')


def fig(fid, body, label, sub, controls, dark=True, auto="", kind="vbm", cls=""):
    f = phone(body, "ink", dark, cls=f"v4 v4g-ink vb-m{(' ' + cls) if cls else ''}", label=label, sub=sub)
    f = f.replace('<figure class="pf ', f'<figure data-{kind}="{fid}" data-auto="{auto}" class="pf ', 1)
    return f.replace("</figcaption>", controls + "</figcaption>", 1)


# ═════════════════════════ CSS ═════════════════════════
CSS = r"""
/* ═════ 4판 변형 B · 모션 (vb-m-) ═════ */
.vb-m .ph{user-select:none;-webkit-user-select:none}
.vb-m .scr{background:transparent}
.vb-m-s{position:absolute;inset:0;font-family:var(--fs);color:#eeeeee;font-size:11px;line-height:1.45}
.vb-m-s button{font:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer}
.vb-m-bd{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.vb-m [data-vbm-go],.vb-m [data-vbx-go],.vb-m [data-pk]{cursor:pointer}

/* 아이보리 종이 — 남청 머리 띠 + 아이보리 몸(읽는 것) */
.vb-m-pp{position:relative;background:#FCFCFC;color:#202020;box-shadow:0 0 0 1px rgba(0,0,0,.35),0 10px 26px rgba(0,0,0,.45)}
.vb-m-pp>.hd{display:flex;align-items:center;gap:8px;min-height:38px;padding:6px 12px;background:#283152;color:#ECEEF7;font:400 15px/1.35 var(--fsr);box-sizing:border-box}
.vb-m-pp>.hd small{display:block;font:400 9px/1.3 var(--fs);color:#B9C2DE;letter-spacing:.04em}
.vb-m-pp>.hd .hdl{position:absolute;left:50%;top:5px;width:30px;height:3px;margin-left:-15px;background:rgba(236,238,247,.38)}
.vb-m-pp>.bd{padding:10px 12px;font:400 11px/1.6 var(--fs);transform-origin:50% 0}
.vb-m-pp .sub{color:#5a5a5a}
.pf.vb-m .v4-v.lt{--v4-solid:#FCFCFC;--v4-pn:#FCFCFC;--v4-in:transparent;--v4-row:transparent;--v4-ln:rgba(32,32,32,.16);--v4-ln2:rgba(32,32,32,.34)}
.vb-m-pp .v4-in{background:transparent;border-color:rgba(32,32,32,.34);color:#202020}
.vb-m-pp .v4-in .lb{background:#FCFCFC;color:#5a5a5a}
.vb-m-pp .v4-in.on{border-color:#76685A}.vb-m-pp .v4-in.on .lb{color:#76685A}
.vb-m-pp .v4-in .ph0{color:#646464}
.vb-m-pp .v4-in .cur{background:#202020}
.vb-m-lk{color:#4B3AA6;text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}

/* 덮개 · 시트 · 창 · 알림(처음엔 숨김 — 트랙이 연다) */
.vb-m-dim{position:absolute;inset:0;background:rgba(4,5,10,.62);z-index:4;opacity:0;pointer-events:none}
.vb-m-sheet{position:absolute;left:0;right:0;bottom:0;z-index:5;transform:translateY(105%)}
.vb-m-sheet>.bd{padding:14px 14px 16px}
.vb-m-sheet .acts{display:flex;gap:8px;margin-top:16px}.vb-m-sheet .acts>.v4-pill{flex:1}.vb-m-sheet .acts>.v4-pill>span{width:100%;box-sizing:border-box}
.vb-m-dlg{position:absolute;left:22px;right:22px;top:190px;z-index:5;opacity:0}
.vb-m-dlg>.hd{font-size:15px;line-height:1.45;padding:9px 14px}
.vb-m-dlg>.bd{padding:12px 14px 12px}
.vb-m-dlg p{margin:0;font-size:11px;line-height:1.6;color:#4a4a4a}
.vb-m-dlg .acts{display:flex;justify-content:flex-end;gap:8px;margin-top:14px}
.vb-m-toast{opacity:0;pointer-events:none}
.vb-m-dlg,.vb-m-pe{pointer-events:none}
.vb-m[data-st=open] .vb-m-dim,.vb-m[data-st=open] .vb-m-dlg,.vb-m[data-st=open] .vb-m-pe{pointer-events:auto}
.vb-m .lyB{pointer-events:none}.vb-m[data-st=push] .lyB{pointer-events:auto}
.vb-m .lyB .v4-top,.vb-m .lyB .vb-m-docp,.vb-m .dB{opacity:0}
.vb-m .dB{pointer-events:none;z-index:3;top:90px}.vb-m .dA{transform-origin:50% 0}.vb-m[data-st=next] .dB{pointer-events:auto}
.vb-m .v4-top .tt b{position:relative}.vb-m .t2{position:absolute;left:0;top:0;opacity:0}
.vb-m-toast .rl{transform-origin:50% 50%}
.vb-m-toast.err b{color:#F2B8B5;display:flex;align-items:center;gap:6px}
.vb-m [data-st] .vb-m-toast{pointer-events:auto}
.vb-m-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.5))}
.v4-v .v4-pill.vb-m-fab>span{height:42px;padding:0 24px}

/* 위 막대 오른쪽 저장 상태 */
.vb-m-sv{font-size:9.5px;color:#b4b4b4;padding-right:10px;flex:none}

/* 서재(간단) */
.vb-m-cnt{display:flex;align-items:baseline;gap:6px;padding:2px 16px 10px;font-size:10px;color:#b4b4b4}
.vb-m-cnt .v4-num{font-size:26px;margin-right:8px}
.vb-m-shelf{display:flex;gap:11px;padding:6px 13px 0}
.vb-m-bk{width:80px;flex:none}
.vb-m-bk .cv{display:block;border:1px solid rgba(238,238,238,.28);line-height:0}
.vb-m-bk b{display:block;font-weight:400;font-size:11px;line-height:1.3;margin-top:5px;color:#eeeeee}
.vb-m-bk i{display:block;font-style:normal;font-size:9px;color:#8c8c94;margin-top:1px}
.vb-m-hd2{padding:4px 16px 2px}.vb-m-hd2 .v4-band{font-size:15px}

/* 위키 목록 · 칩 · 카드 */
.vb-m-chips{position:relative;display:flex;gap:6px;padding:8px 12px 10px;overflow-x:auto;scrollbar-width:none}
.vb-m-srch{display:flex;align-items:center;gap:8px;height:38px;margin:2px 12px 0;padding:0 12px;border:1px solid rgba(238,238,238,.22);color:#8c8c94;font-size:11px;box-sizing:border-box}
.vb-m-chip{position:relative;height:38px;display:flex;align-items:center;gap:4px;padding:0 13px;border:1px solid rgba(238,238,238,.22);font-size:11px;color:#b4b4b4;white-space:nowrap;flex:none;box-sizing:border-box}
.vb-m-chip.on{color:#eeeeee}
.vb-m-ind{position:absolute;top:8px;height:38px;left:0;width:0;box-shadow:inset 0 0 0 1px #C2AE98;pointer-events:none;box-sizing:border-box}
.vb-m-cards{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:0 12px}
.vb-m-card{background:#FCFCFC;color:#202020;padding:8px 9px 9px;min-height:84px;box-sizing:border-box;box-shadow:0 0 0 1px rgba(0,0,0,.3)}
.vb-m-card small{display:flex;align-items:center;gap:4px;font-size:9px;color:#5a5a5a}
.vb-m-card b{display:block;font:400 13px/1.3 var(--fsr);margin:3px 0 2px}
.vb-m-card span{display:block;font-size:9.5px;line-height:1.45;color:#4a4a4a}
.vb-m-card.gone{display:none}
.vb-m-emp{grid-column:1/-1;padding:26px 10px;text-align:center;color:#b4b4b4;font-size:11px;display:none}
.vb-m-emp b{display:block;font:400 14px var(--fsr);color:#eeeeee;margin-bottom:4px}
.vb-m-emp.on{display:block}

/* 위키 문서(종이) */
.vb-m-docp{position:absolute;left:10px;right:10px;top:80px;bottom:0;overflow:hidden}
.vb-m-docp>.hd{align-items:flex-start;padding:10px 12px}
.vb-m-docp>.hd .pt{width:44px;height:44px;flex:none;border:1px solid rgba(236,238,247,.35);line-height:0;overflow:hidden}
.vb-m-docp>.hd b{display:block;font:400 17px/1.25 var(--fsr)}
.vb-m-docp>.hd span{display:block;font:400 10px/1.4 var(--fs);color:#C9D0E6;margin-top:2px}
.vb-m-ib{display:grid;grid-template-columns:62px 1fr;gap:5px 8px;font-size:11px;padding:2px 0 10px;border-bottom:1px solid rgba(32,32,32,.14)}
.vb-m-ib i{font-style:normal;color:#5a5a5a}
.vb-m-docp p{margin:9px 0 0;font:400 11.5px/1.7 var(--fsr);color:#202020}
.vb-m-scrim{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none;z-index:2}

/* 원고 장 목록(종이) */
.vb-m-chl{position:absolute;left:10px;right:10px;top:82px}
.vb-m-chl>.bd{padding:0}
.vb-m-cr{position:relative;height:56px;display:flex;align-items:center;gap:6px;padding:0 0 0 12px;border-top:1px solid rgba(32,32,32,.12);overflow:hidden;box-sizing:border-box;background:#FCFCFC}
.vb-m-cr:first-child{border-top:0}
.vb-m-cr .tx{flex:1;min-width:0}
.vb-m-cr .tx b{display:block;font:400 13px/1.3 var(--fsr);color:#202020}
.vb-m-cr .tx span{display:block;font-size:9.5px;color:#5a5a5a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-m-cr .mo{width:38px;height:38px;display:grid;place-items:center;color:#5a5a5a;flex:none}
.vb-m-menu{position:absolute;right:16px;top:150px;width:170px;z-index:6;opacity:0;pointer-events:none;background:#FCFCFC;color:#202020;box-shadow:0 0 0 1px rgba(0,0,0,.35),0 14px 28px rgba(0,0,0,.5)}
.vb-m-menu .r{height:46px;display:flex;align-items:center;gap:10px;padding:0 12px;font-size:11.5px;border-top:1px solid rgba(32,32,32,.1)}
.vb-m-menu .r:first-child{border-top:0}
.vb-m [data-st=menu] .vb-m-menu{pointer-events:auto}

/* 개요(간단) · 새 문서 시트 */
.vb-m-ovh{display:flex;gap:10px;padding:4px 14px 10px}
.vb-m-ovh .cv{width:88px;height:50px;flex:none;line-height:0;border:1px solid rgba(238,238,238,.28);overflow:hidden}
.vb-m-ovh b{display:block;font:400 16px/1.25 var(--fsr)}
.vb-m-ovh span{display:block;font-size:10px;color:#b4b4b4;margin-top:2px}
.vb-m-cont{margin:0 12px 10px}
.vb-m-cont>.bd{padding:8px 11px 9px;font:400 11px/1.55 var(--fsr)}
.vb-m-cont>.bd b{font:600 9.5px var(--fs);margin-right:5px}
.vb-m-rows{padding:0 12px}
.vb-m-rows .v4-row{background:none;border-color:transparent;border-bottom:1px solid rgba(238,238,238,.1)}
.vb-m-rows .v4-row+.v4-row{margin-top:0}
.vb-m-kinds{display:flex;flex-wrap:wrap;gap:5px;margin:2px 0 14px}
.vb-m-kind{height:38px;min-width:38px;justify-content:center;padding:0 11px;display:flex;align-items:center;border:1px solid rgba(32,32,32,.22);font-size:11px;color:#3a3a3a;box-sizing:border-box}
.vb-m-kind.on{box-shadow:inset 0 0 0 1px #76685A;border-color:#76685A;color:#202020}
.vb-m .v4-v .v4-pill.off{opacity:.38;pointer-events:none}
.vb-m-mph{position:absolute;inset:auto 0 0 0;height:420px;z-index:5;background:#FCFCFC;clip-path:inset(100% 0 0 0);pointer-events:none}
.vb-m [data-st=open] .vb-m-mph,.vb-m [data-st=open] .vb-m-sheet{pointer-events:auto}

/* 문서 노드 고르기(고름) */
.vb-m-pkl{max-height:318px;overflow-y:auto;scrollbar-width:none}
.vb-m-sl{font:600 9.5px var(--fs);color:#5a5a5a;padding:8px 2px 3px;letter-spacing:.04em}
.vb-m-pr{position:relative;display:flex;align-items:center;gap:10px;height:46px;padding:0 8px 0 6px;box-sizing:border-box}
.vb-m-pr .ico{width:20px;color:#5a5a5a;display:grid;place-items:center}
.vb-m-pr .tx{flex:1;min-width:0;font-size:11.5px}.vb-m-pr .tx i{display:block;font-style:normal;font-size:9.5px;color:#5a5a5a}
.vb-m-pr .fr{position:absolute;inset:2px 0;box-shadow:inset 0 0 0 1px #76685A;opacity:0;pointer-events:none}
.vb-m-pr .ck{width:18px;height:18px;border:1.3px solid #5a5a5a;display:grid;place-items:center;flex:none;box-sizing:border-box}
.vb-m-pr .ck i{width:10px;height:10px;background:#202020;transform:scale(0);display:block}
.vb-m-pr.on .fr{opacity:1}.vb-m-pr.on .ck{border-color:#202020}.vb-m-pr.on .ck i{transform:scale(1)}
.vb-m-pkf{display:flex;justify-content:space-between;align-items:center;margin-top:10px}
.vb-m-cnt2{display:inline-block;min-width:1ch;text-align:right}
.vb-m-txb{height:38px;padding:0 10px;display:flex;align-items:center;font-size:11.5px;color:#202020}

/* 사무소 정리(끌어 순서 바꾸기) */
.vb-m-arr{position:absolute;left:12px;right:12px;top:118px}
.vb-m-ar{position:absolute;left:0;right:0;top:0;height:57px;display:flex;align-items:center;gap:8px;padding-right:4px;background:#191919;border:1px solid rgba(238,238,238,.14);box-sizing:border-box;transition:transform 160ms cubic-bezier(.4,0,.2,1);touch-action:none}
.vb-m-ar .gr{width:40px;height:57px;display:grid;place-items:center;color:#b4b4b4;flex:none;cursor:grab}
.vb-m-ar .cv{width:32px;height:43px;flex:none;line-height:0;border:1px solid rgba(238,238,238,.28);overflow:hidden}
.vb-m-ar .tx{flex:1;min-width:0}.vb-m-ar .tx b{display:block;font:700 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-m-ar .tx span{display:block;font-size:9.5px;color:#b4b4b4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-m-ar .mo{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4;flex:none}
.vb-m-ar.up{transition:none;z-index:3;background:#222222;border:1.2px solid #eeeeee;box-shadow:0 12px 24px rgba(0,0,0,.55)}
.vb-m-ar.land{transition:transform 150ms cubic-bezier(.2,0,0,1),box-shadow 150ms}
.vb-m-ph{position:absolute;left:0;right:0;height:57px;border:1px dashed rgba(238,238,238,.4);box-sizing:border-box;opacity:0;transition:transform 160ms cubic-bezier(.4,0,.2,1),opacity 120ms}
.vb-m-endc{position:absolute;left:0;right:0;height:44px;display:flex;align-items:center;gap:8px;padding:0 13px;border:1px dashed rgba(238,238,238,.3);color:rgba(180,180,180,.75);font-size:11px;box-sizing:border-box}
.vb-m-gd{padding:6px 16px 0;font-size:11px;color:#b4b4b4;line-height:1.5}

/* 추리 보드(간단) */
.vb-m-board{position:absolute;left:0;right:0;top:74px;bottom:0;background:#141414}
.vb-m-node{position:absolute;width:104px;background:#FCFCFC;color:#202020;box-shadow:0 0 0 1px rgba(0,0,0,.4),0 6px 14px rgba(0,0,0,.45)}
.vb-m-node .hd{background:#283152;color:#ECEEF7;font:400 11.5px/1.3 var(--fsr);padding:5px 8px}
.vb-m-node .bd{padding:5px 8px 7px;font-size:9.5px;color:#4a4a4a}
.vb-m-node.sel{box-shadow:0 0 0 1px #C2AE98,0 6px 14px rgba(0,0,0,.45)}
.vb-m-lg{position:absolute;left:10px;right:10px;top:82px;z-index:3;display:flex;align-items:center;gap:6px;padding:4px 4px 4px 12px;background:#191919;border:1px solid #C4B8F4;font-size:11px}
.vb-m-lg b{flex:1;font-weight:400}

/* 기밀 서고 */
.vb-m-lock{position:absolute;left:0;right:0;top:110px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px;gap:8px}
.vb-m-sealw{width:139px;height:139px;position:relative}
.vb-m-sealw canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.vb-m-sealw canvas.on{opacity:1}
.vb-m-sealw .fb{position:absolute;inset:26px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#a33242,#6d1520);opacity:.9}
.vb-m-sealw canvas.on+.fb{display:none}
.vb-m-lock b{font:400 16px/1.35 var(--fsr)}
.vb-m-lock p{margin:0;font-size:11px;line-height:1.6;color:#b4b4b4}
.vb-m-vl{position:absolute;left:10px;right:10px;top:84px}
.vb-m-vl .nt{display:flex;align-items:center;gap:6px;font-size:10px;color:#b4b4b4;padding:0 2px 8px}

/* 효과 무대 공통 */
.vb-m .lqt{position:absolute;inset:0}
.vb-m .lqt .trL{color:#eeeeee}
.vb-m-hm .lqst{position:absolute;left:0;right:0;top:0;height:420px}
.vb-m-hm .hmplus{display:none}
.vb-m-hui{position:absolute;left:0;right:0;bottom:0;padding:0 18px 18px;opacity:var(--uio,1);z-index:2}
.vb-m-hui b{display:block;font:400 19px/1.3 var(--fsr);color:#eeeeee}
.vb-m-hui span{display:block;font-size:10.5px;color:#b4b4b4;margin-top:3px}
.vb-m-hui .row{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.vb-m-hui .ar{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.vb-m-dots{display:flex;justify-content:center;align-items:center;gap:8px;margin-top:10px}
.vb-m-dots i{width:6px;height:6px;border-radius:50%;background:rgba(238,238,238,.35)}
.vb-m-dots i.on{width:9px;height:9px;background:none;box-shadow:inset 0 0 0 1.3px #C2AE98}
.vb-m-dots i.pl{background:none;width:9px;height:9px;position:relative}
.vb-m-dots i.pl::before,.vb-m-dots i.pl::after{content:"";position:absolute;left:4px;top:0;width:1px;height:9px;background:rgba(238,238,238,.45)}
.vb-m-dots i.pl::after{transform:rotate(90deg)}
.vb-m-htop{position:absolute;left:0;right:0;top:24px;height:50px;display:flex;justify-content:space-between;align-items:center;padding:0 4px;z-index:3;color:#eeeeee;opacity:var(--uio,1)}
.vb-m-htop span{width:38px;height:38px;display:grid;place-items:center}
.vb-m-band{position:absolute;left:0;right:0;top:200px;height:174px;z-index:6;opacity:0;pointer-events:none}
.vb-m-band .st6{position:absolute;inset:0}
.vb-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.vb-m-band .st6.lqon canvas{opacity:1}
.vb-m-band .st6 .fbr{position:absolute;inset:0;display:grid;place-items:center}
.vb-m-band .st6.lqon .fbr{opacity:0}
.vb-m .lqm6{position:absolute;pointer-events:none}
.vb-m .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%}
.vb-m .lqm6 [data-a]{position:absolute}
.vb-m-svline{position:absolute;height:1px;background:#A08F7C}
.vb-m .lqon .vb-m-svline{background:transparent}

/* 스플래시 */
.vb-m-sp{position:absolute;inset:0;overflow:hidden}
.vb-m-sp .home{position:absolute;inset:0;opacity:0}
.vb-m-sp .pap{position:absolute;left:42px;right:42px;top:236px;height:136px;background:#FCFCFC;box-shadow:0 0 0 1px rgba(0,0,0,.3),0 16px 36px rgba(0,0,0,.55);transform-origin:50% 100%;opacity:0}
.vb-m-sp .pap::before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:#283152}
.vb-m-sp .wd{position:absolute;left:0;right:0;top:272px;text-align:center;font:400 31px/1 var(--fsr);letter-spacing:.02em;color:#202020;opacity:0}
.vb-m-sp .qs{position:absolute;left:68px;top:314px;width:164px;height:16px;clip-path:inset(0 100% 0 0)}
.vb-m-spl .ph.lt{background:#F9F9F9!important}
.vb-m-spl .vb-m-sp .pap{box-shadow:0 0 0 1px rgba(32,32,32,.16),0 10px 26px rgba(32,32,32,.14)}
.vb-m-sp .home{background:#111111}
.vb-m-sys{position:absolute;inset:0;display:grid;place-items:center;font-size:10px;color:rgba(238,238,238,.28);pointer-events:none}
.vb-m-frm{position:absolute;left:66px;top:96px;width:168px;height:224px}
.vb-m-frm .bk{position:absolute;inset:0;transform:translate(6px,-6px);border:1px solid rgba(238,238,238,.16)}
.vb-m-frm .fr{position:absolute;inset:0;border:1px solid rgba(238,238,238,.4);padding:9px;box-sizing:border-box;background:rgba(255,255,255,.03)}
.vb-m-frm .fr span{display:block;width:100%;height:100%;line-height:0;overflow:hidden}

/* 캡션 조작 */
.vb-m-ctl{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.vb-m-ctl button{font:inherit;font-size:11.5px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:13px;padding:3px 11px;cursor:pointer}
.vb-m-ctl button.main{border-color:var(--ink)}
.vb-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.vb-m-pg{height:3px;background:var(--sf2);margin:8px 0 2px;position:relative;overflow:hidden}
.vb-m-pg i{position:absolute;left:0;top:0;bottom:0;width:0;background:var(--ink2)}
.vb-m-rmn,.vb-m-cp,.vb-m-nt,.vb-m-tt{font-size:11.5px;color:var(--ink2);margin:6px 0 0;line-height:1.55}
.vb-m-tt{color:var(--ink);font-weight:600;margin-top:10px}
.vb-m-rmn b{color:var(--ink)}
table.vb-m-tb{border-collapse:collapse;width:100%;font-size:11px;margin-top:4px}
table.vb-m-tb td,table.vb-m-tb th{border-top:1px solid var(--hl);padding:3px 5px;text-align:left;vertical-align:top}
table.vb-m-tb th{color:var(--ink2);font-weight:600}
table.vb-m-tb td.ms{white-space:nowrap;font-variant-numeric:tabular-nums}
.pf.vb-m figcaption{max-width:300px}
.vb-m-ref{font-size:12.5px;line-height:1.7;max-width:980px}
.vb-m-ref ul{margin:4px 0 0;padding-left:18px}
table.vb-m-tk{border-collapse:collapse;font-size:12px;width:100%;max-width:1100px;margin:10px 0}
table.vb-m-tk td,table.vb-m-tk th{border-top:1px solid var(--hl);padding:5px 7px;text-align:left;vertical-align:top}
table.vb-m-tk th{font-size:11.5px;color:var(--ink2);font-weight:600}
table.vb-m-tk code{font-size:11px}
.vb-m-crv{display:inline-block;width:70px;height:10px;position:relative;border-bottom:1px solid var(--hl)}
.vb-m-crv i{position:absolute;left:0;top:2px;width:7px;height:7px;border-radius:50%;background:var(--ink)}
tr:hover .vb-m-crv i{animation:vb-m-crv var(--d) var(--e) both}
@keyframes vb-m-crv{from{left:0}to{left:63px}}
"""


# ═════════════════════════ 화면 조각 ═════════════════════════
def scr(inner):
    return f'<div class="v4-v v4-s vb-m-s">{inner}</div>'


def topbar(title, small="", lead="menu", right=(), status=""):
    t = top(title, small=small, lead=lead, right=right)
    if status:
        t = t[: -len("</div>")] + f'<span class="vb-m-sv">{status}</span></div>'
    return t


def library(tab=0, extra=""):
    books = ([("p2", "왕립 감찰원 기록", "archive", "어제 23:12"), ("p3", "동쪽 회랑의 편지", "letters", "12월 14일")]
             if tab == 0 else [("p4", "실버리움 연구 노트", "lab", "11월 30일")])
    bk = "".join(f'<div class="vb-m-bk"><span class="cv">{art(k, 78, 104)}</span><b>{t}</b><i>{d}</i></div>' for _i, t, k, d in books)
    head = "진행 중" if tab == 0 else "보관"
    return scr(topbar("서재", "CIVILIGHT", "menu", ("vbm_fopen",))
               + f'<div class="vb-m-bd"><div class="vb-m-cnt">진행 중 {num(3)}보관 {num(1)}</div>'
               + f'<div class="vb-m-hd2"><span class="v4-band">{head}</span></div><div class="vb-m-shelf">{bk}</div></div>'
               + extra)


def paper(head, body, cls="", hd_cls=""):
    return f'<div class="vb-m-pp {cls}"><div class="hd {hd_cls}">{head}</div><div class="bd">{body}</div></div>'


# ═════════════════════════ ① 스플래시 ═════════════════════════
QUILL = ('<svg class="qs" viewBox="0 0 164 16" aria-hidden="true"><path d="M2 9.2C24 6.2 70 4.6 120 5.1 140 5.3 154 5.9 162 6.6 150 7.6 128 8.4 96 9.3 60 10.4 26 11.6 4 12.6 2.6 12.2 1.6 10.6 2 9.2z" fill="#3A4A8C"/>'
         '<path d="M18 11.4C40 10 64 9.2 92 8.6" stroke="#283152" stroke-width=".5" fill="none" opacity=".5"/></svg>')


def home_still(light=False):
    c, c2 = "#eeeeee", "#b4b4b4"   # 사무소 무대는 어느 테마에서나 먹(앱 StageInk) — 밝게도 먹
    pal = (f'<div class="vb-m-htop" style="color:{c}"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
           f'<div class="vb-m-frm"><i class="bk"></i><div class="fr"><span>{art("palace", 148, 204)}</span></div></div>'
           f'<div class="vb-m-hui"><b style="color:{c}">은빛 궁전의 밤</b><span style="color:{c2}">연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘 9:12</span>'
           f'<div class="row"><span class="ar">{ic("chev", 18, 1.8, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book")}'
           f'<span class="ar">{ic("chevr", 18, 1.8)}</span></div><div class="vb-m-dots"><i class="on"></i><i></i><i></i><i></i><i class="pl"></i></div></div>')
    return pal


def splash_phone(light=False):
    fid = "spl" if light else "sp"
    st = [
        S(".vb-m-sys", [{"opacity": 1}, {"opacity": 0}], 0, 100, "lin", lab="0 · 시스템 스플래시와 같은 그림(먹 · 아이콘 없음)을 한 박 유지"),
        S(".pap", [{"opacity": 0, "transform": "translateY(56px) scaleY(.94)"}, {"opacity": 1, "offset": .35}, {"opacity": 1, "transform": "translateY(0) scaleY(1)"}],
          100, 450, "emd", "in", lab="① 아이보리 종이 한 장이 아래에서 올라오며 펴짐(56dp → 0 · 세로 0.94 → 1, 아래 기준)"),
        S(".wd", [{"opacity": 0, "transform": "translateY(6px)"}, {"opacity": 1, "transform": "translateY(0)"}], 400, 300, "std", "in",
          lab="② 세리프 「Civilight」 떠오름"),
        S(".qs", [{"clipPath": "inset(0 100% 0 0)"}, {"clipPath": "inset(0 0% 0 0)"}], 650, 450, "emd", "in",
          lab="③ 깃펜 획 한 번 — 왼쪽 굵게 → 오른쪽 가늘게(써 내려가기 = 클립 드러냄)"),
        S(".pap,.wd,.qs", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(-10px)"}], 1300, 350, "ema", "out",
          lab="④ 종이 · 글 · 획이 위로 살짝 빠지며 사라짐"),
        S(".home", [{"opacity": 0}, {"opacity": 1}], 1300, 350, "lin", "in", lab="④ 첫 화면(사무소)이 아래에서 교차 페이드 — 앱 SPLASH_CROSSFADE 350 그대로"),
    ]
    TR[fid] = {"play": st}
    sp = (f'<div class="vb-m-sp"><div class="home">{home_still(light)}</div>'
          f'<div class="vb-m-sys">{"" if light else ""}</div>'
          f'<div class="pap"></div><div class="wd">Civilight</div>{QUILL}</div>')
    if light:
        label = "② 밝게 — 시스템 스플래시 바탕 #F9F9F9(앱 splash_bg 그대로) 위 종이 #FCFCFC"
        sub = ("길이 · 순서는 ①과 같다. 밝은 바탕과 아이보리의 차이가 작아 종이는 1px 테 + 옅은 그림자로 가른다. "
               "사무소 무대는 밝게에서도 먹(앱 StageInk)이라 마지막 교차 페이드가 밝음 → 먹으로 크게 바뀐다. 종이는 #FCFCFC(변형 B 공통)라 #F9F9F9 바탕과 거의 같아, 1dp 테 + 그림자가 종이를 가른다. 시스템 splash_bg를 변형 B 밝게 바탕 #F4F1EA로 바꿀지, 밝게도 먹으로 시작할지는 정해 주실 것.")
    else:
        label = "① 스플래시 — 먹 위로 아이보리 종이 한 장, 「Civilight」 밑 깃펜 획 (새 효과)"
        sub = ("앱의 액체 은 스플래시(SplashMoment)를 바꾸는 안. 시스템 스플래시(먹 바탕 · 아이콘 투명)와 같은 0프레임에서 시작해 "
               "종이가 올라오고 → 제목 → 깃펜 획 → 사무소로 이어진다. 합 1650ms(지금 앱 1600 + 350 = 1950보다 짧게), 강제 재생 · 반복 없음.")
    c = ctl(fid, [("play", "다시")], rm="장면 없이 첫 화면(앱 그대로 — 시스템 스플래시가 걷히면 바로 사무소).",
            compose="Box { 종이: graphicsLayer { translationY; scaleY; transformOrigin = TransformOrigin(.5f, 1f) } · 획: Modifier.drawWithContent { clipRect(right = w * p) } } — Animatable 넷을 LaunchedEffect 한 곳에서 차례로",
            tables=[("play", "단계별 ms · 이징")] if not light else None)
    return fig(fid, scr(sp), label, sub, c, dark=not light, auto="play", cls="vb-m-spl" if light else "")


def splash_rm_phone():
    fid = "sprm"
    TR[fid] = {"play": [S(".vb-m-sys", [{"opacity": 1}, {"opacity": 1}], 0, 400, "lin"),
                        S(".home", [{"opacity": 0}, {"opacity": 1}], 400, 200, "lin", lab="시스템 스플래시 기본 퇴장(약 200ms) 뒤 바로 사무소")]}
    sp = (f'<div class="vb-m-sp"><div class="home">{home_still()}</div><div class="vb-m-sys"></div></div>')
    c = ctl(fid, [("play", "다시")], rm="이 판이 곧 동작 줄이기 판이다.", tables=[("play", "순서")],
            note="종이 · 제목 · 획을 끝 그림으로 잠깐 보여 주지도 않는다 — 앱이 지금도 「동작 줄이기면 장면 없이 첫 화면」이고, 매번 보는 장면이라 짧을수록 낫다.")
    return fig(fid, scr(sp), "③ 동작 줄이기 판 — 장면 없이 첫 화면",
               "시스템 「애니메이션 삭제」(ANIMATOR_DURATION_SCALE = 0)면 앱 장면을 그리지 않는다. 시스템 스플래시(먹 · 빈 아이콘)가 걷히면 사무소.", c, auto="play")


SPLASH_NOTES = """
<div class="vb-m-ref">
<h3>안드로이드 SplashScreen API — 이 안이 지켜야 하는 것</h3>
<ul>
<li><b>시스템 스플래시는 바탕색 + 아이콘뿐이다.</b> 글자 · 글꼴 · 종이 그림을 넣을 수 없다(아래쪽 브랜드 이미지는 권하지 않음). 그래서 종이 · 「Civilight」 · 깃펜 획은 <b>앱 첫 프레임부터 Compose로</b> 그린다 — 지금 앱처럼 아이콘을 투명(<code>splash_blank</code>)으로 두고 바탕색을 앱 첫 프레임과 같게(<code>#111111</code>) 둬야 이음매가 없다. (research/splash-motion.md 0 · 1절)</li>
<li><b>아이콘 애니메이션은 1000ms 이하 권장</b>, 시작 지연 166ms 이하. 이 안은 시스템 쪽에 움직이는 아이콘을 쓰지 않으므로 해당 없음 — 대신 앱 장면 1650ms가 차가운 시작 · 따뜻한 시작마다 더해진다(강제 재생은 사용자 결정, 이미 떠 있는 앱으로 돌아올 때는 나오지 않음).</li>
<li><b>앱 아이콘 별칭(activity-alias)은 자기 스플래시 테마를 못 가진다</b> → 아이콘마다 다른 시스템 스플래시는 불가. 이 안은 아이콘을 쓰지 않아 영향 없음.</li>
<li><b>번쩍임 금지(WCAG 2.3.1)</b> — 종이 등장은 위치 · 투명도만, 밝기 깜빡임 · 빛 번짐 없음. 깃펜 획은 광택 없는 단색(남청).</li>
<li><b>동작 줄이기</b> — <code>ANIMATOR_DURATION_SCALE == 0</code>이면 장면 없이 첫 화면(③, Root.kt 250–252 그대로).</li>
<li><b>밝게</b> — 지금 <code>splash_bg</code>는 밝게 <code>#F9F9F9</code>. 아이보리 종이와 차이가 작다(②). 밝게에서도 먹 바탕으로 시작할지는 정해 주실 것(바꾸면 시스템 스플래시 색도 함께 바뀜).</li>
</ul>
<p>참고안: 게임 이름 입력 화면의 「Confirm」 — 글자 밑을 쓸고 지나가는 깃펜 붓질(sp-gap-fill-browser 1.9), 장 시작 · 신문 · 편지의 아이보리 종이 한 장(1.14–1.16). 게임의 획은 빛나는 금이지만 4판 규칙(금은 고른 테 · 숫자 · 상태 표식만, 광택 금지)에 따라 <b>남청 단색</b>으로 그었다. 「써 내려가기 = 클립 드러냄」 기법은 splash-motion-graphics.md 2절. 글꼴은 앱 명조(Noto Serif KR) — 실버니아 제목체는 배포할 수 없어 쓰지 않는다.</p>
</div>"""


# ═════════════════════════ ② 모션 ═════════════════════════
# 토큰(앱 CvMotion 사다리 위) — (이름, ms, 이징, 쓰임, Compose, 동작 줄이기)
TOKENS = [
    ("vb.rise", 300, "emd", "종이가 아래에서 올라옴 — 시트 · 문서 화면 · 토스트 · 다음 문서", "slideInVertically(tween(300, EmphasizedDecelerate)) { it } + fadeIn(tween(150))", "150 교차 페이드"),
    ("vb.unfold", 300, "emd", "종이가 펴짐 — 머리 띠 먼저, 몸이 위에서 아래로 열림(확인 창 · 시트 몸)", "graphicsLayer { scaleY; transformOrigin = TransformOrigin(.5f, 0f) } · clip", "150 교차 페이드"),
    ("vb.sink", 200, "ema", "내려가며 빠짐 — 닫기 · 뒤로 · 취소", "slideOutVertically(tween(200, EmphasizedAccelerate)) { it }", "150 교차 페이드"),
    ("vb.fade", 150, "lin", "교차 페이드 · 글 바뀜 · 동작 줄이기 공통", "fadeIn(tween(150)) / Crossfade", "그대로"),
    ("vb.select", 150, "std", "고름 — 가는 금 테가 맺힘 · 체크 칸 참", "animateFloatAsState(tween(150, Standard))", "즉시"),
    ("vb.indicator", 300, "emd", "탭 · 칩 지금 표시(금 테)가 옆으로 옮겨 감", "animateDpAsState(tween(300, EmphasizedDecelerate))", "즉시"),
    ("vb.fold", 300, "std", "줄 보관 — 줄이 옆으로 빠지고 높이가 접힘", "shrinkVertically(tween(300, Standard)) + slideOutHorizontally", "즉시 + 알림 150"),
    ("vb.lift", 150, "std", "끌기 — 줄이 들림(1.02배 · 그림자 · 먹 테)", "graphicsLayer { scaleX; scaleY; shadowElevation }", "테만"),
    ("vb.shift", 160, "sp", "끌기 — 나머지 줄이 비켜섬(앱 tween(160) 그대로)", "animateDpAsState(tween(160))", "즉시(앱 snap())"),
    ("vb.morph", 450, "emd", "떠 있는 단추가 펴져 시트가 됨(같은 아이보리)", "SharedTransitionLayout · sharedBounds(boundsTransform = tween(450, EmphasizedDecelerate))", "150 교차 페이드"),
    ("vb.stroke", 450, "emd", "깃펜 획 · 붓질 띠가 그어짐(스플래시 한 곳)", "drawWithContent { clipRect(right = w * p) }", "그리지 않음"),
    ("vb.stagger", 30, "emd", "목록 등장 간격(최대 6개, 그 뒤는 함께)", "animateItem 지연 30 × i", "간격 0"),
]


def tokens_table():
    head = "<tr><th>토큰</th><th>ms</th><th>이징</th><th>곡선</th><th>쓰임</th><th>Compose</th><th>동작 줄이기</th></tr>"
    css_e = {"std": "cubic-bezier(.2,0,0,1)", "emd": "cubic-bezier(.05,.7,.1,1)", "ema": "cubic-bezier(.3,0,.8,.15)", "sp": "cubic-bezier(.4,0,.2,1)", "lin": "linear"}
    rows = "".join(
        f'<tr><td><code>{n}</code></td><td>{ms}</td><td>{EZ[e][0]}{f" <code>{EZ[e][1]}</code>" if EZ[e][1] != "—" else ""}</td>'
        f'<td><span class="vb-m-crv" style="--d:{max(ms, 300) * 2}ms;--e:{css_e[e]}"><i></i></span></td><td>{u}</td><td><code>{c}</code></td><td>{r}</td></tr>'
        for n, ms, e, u, c, r in TOKENS)
    return f'<table class="vb-m-tk">{head}{rows}</table>'


# M1 시트 — 서재 「새 프로젝트」 → 새 프로젝트 시트
def m_sheet():
    fid = "sheet"
    TR[fid] = {
        "open": [S(".vb-m-dim", [{"opacity": 0}, {"opacity": 1}], 0, 300, "lin", "in", lab="덮개 먹 62%"),
                 S(".vb-m-sheet", [{"transform": "translateY(105%)"}, {"transform": "translateY(0)"}], 0, 300, "emd", "in", lab="종이가 아래에서 올라옴(vb.rise)"),
                 S(".vb-m-sheet>.bd", [{"transform": "scaleY(.94)", "opacity": 0}, {"transform": "scaleY(1)", "opacity": 1}], 120, 240, "emd", "in", lab="몸이 머리 띠 아래로 펴짐(vb.unfold)")],
        "close": [S(".vb-m-sheet", [{"transform": "translateY(0)"}, {"transform": "translateY(105%)"}], 0, 200, "ema", "out", lab="내려가며 빠짐(vb.sink)"),
                  S(".vb-m-sheet>.bd", [{"opacity": 1}, {"opacity": 1}], 0, 1, "lin"),
                  S(".vb-m-dim", [{"opacity": 1}, {"opacity": 0}], 0, 200, "lin", "out", lab="덮개 걷힘")],
    }
    sheet = paper('<span class="hdl"></span><span>새 프로젝트</span>',
                  '<div class="v4-v lt" style="background:none">' + field("제목", placeholder="예: 유리등 항로", focus=True)
                  + field("한 줄 소개 (나중에 써도 돼요)")
                  + f'<div class="acts">{pill("취소", attrs="data-vbm-go=close")}{pill("만들기", "pr", attrs="data-vbm-go=close")}</div></div>',
                  cls="vb-m-sheet", hd_cls="")
    body = library(0, pill("새 프로젝트", "pr", icon="plus", cls="vb-m-fab", attrs='data-vbm-go="open"')
                   + '<div class="vb-m-dim" data-vbm-go="close"></div>' + sheet)
    c = ctl(fid, [("open", "열기"), ("close", "닫기")], tables=[("open", "열기"), ("close", "닫기")],
            compose="ModalBottomSheet 대신 Box + AnimatedVisibility(enter = slideInVertically { it } + fadeIn(150), exit = slideOutVertically { it }) — 몸은 graphicsLayer { scaleY }")
    return fig(fid, body, "① 시트 — 종이가 올라와 펴짐",
               "서재 「새 프로젝트」 → 새 프로젝트 시트(앱 글 그대로, Library.kt 482–523). 시트는 아이보리 종이 + 남청 머리 띠 — 머리 띠가 먼저 올라오고 몸이 그 아래로 펴진다. 덮개 · 「취소」 · 「만들기」를 누르면 내려가며 빠진다.",
               c, auto="open")


# M2 확인 창 — 보관 책 「삭제」 → 영구 삭제
def m_dialog():
    fid = "dlg"
    TR[fid] = {
        "open": [S(".vb-m-dim", [{"opacity": 0}, {"opacity": 1}], 0, 300, "lin", "in", lab="덮개"),
                 S(".vb-m-dlg", [{"opacity": 0, "transform": "translateY(16px)"}, {"opacity": 1, "offset": .4}, {"opacity": 1, "transform": "translateY(0)"}], 0, 300, "emd", "in", lab="종이가 16dp 올라옴"),
                 S(".vb-m-dlg>.hd", [{"transform": "scaleX(.96)"}, {"transform": "scaleX(1)"}], 0, 150, "std", lab="머리 띠(제목)가 먼저 펴짐"),
                 S(".vb-m-dlg>.bd", [{"clipPath": "inset(0 0 100% 0)"}, {"clipPath": "inset(0 0 0% 0)"}], 80, 300, "emd", "in", lab="몸이 위에서 아래로 펼쳐짐(접힌 편지)")],
        "close": [S(".vb-m-dlg", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(10px)"}], 0, 200, "ema", "out", lab="내려가며 사라짐"),
                  S(".vb-m-dim", [{"opacity": 1}, {"opacity": 0}], 0, 200, "lin", "out", lab="덮개 걷힘")],
        "del": [S(".vb-m-dlg", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(10px)"}], 0, 200, "ema", "out", lab="창이 빠짐"),
                S(".vb-m-dim", [{"opacity": 1}, {"opacity": 0}], 0, 200, "lin", "out"),
                S(".vb-m-bk", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(14px)"}], 120, 200, "ema", "out", lab="책이 아래로 빠짐"),
                S(".vb-m-toast", [{"opacity": 0, "transform": "translateY(14px)"}, {"opacity": 1, "transform": "translateY(0)"}], 260, 300, "emd", "in", lab="「삭제했어요」 알림이 올라옴"),
                S(".vb-m-toast .rl", [{"transform": "scaleX(0)"}, {"transform": "scaleX(1)"}], 320, 300, "emd")],
    }
    dlg = ('<div class="vb-m-pp vb-m-dlg" role="dialog"><div class="hd">「실버리움 연구 노트」를 삭제할까요?</div><div class="bd">'
           '<p>프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.<br>남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
           f'<div class="v4-v lt acts" style="background:none">{pill("취소", attrs="data-vbm-go=close")}'
           f'{pill("영구 삭제", "dg", attrs="data-vbm-go=del")}</div></div></div>')
    body = library(1, '<div class="vb-m-dim" data-vbm-go="close"></div>' + dlg + toast("삭제했어요", cls="vb-m-toast"))
    c = ctl(fid, [("open", "열기"), ("close", "취소"), ("del", "영구 삭제")], tables=[("open", "열기"), ("del", "영구 삭제")],
            compose="Dialog 안 Column: 머리 띠 graphicsLayer { scaleX } → 몸 Modifier.clip(GenericShape { 위에서 h · p만큼 })",
            note="위험 단추 자리 · 글은 앱 그대로(「취소」 · 「영구 삭제」, Library.kt 394–402 ConfirmDialog). 위험은 붉은 글만 — 종이 위라 밝은 테마 위험색 #B3261E.")
    return fig(fid, body, "② 확인 창 — 접힌 편지가 펴짐",
               "보관 책장 ⋮ › 삭제 → 영구 삭제 확인 창. 아이보리 종이 + 남청 머리 띠(제목). 띠가 먼저 펴지고 몸이 위에서 아래로 펼쳐진다. 「영구 삭제」 → 창이 빠지고 책이 내려가며 「삭제했어요」.",
               c, auto="open")


# M3 토스트 — 성공 · 실패
def m_toast():
    fid = "toast"

    def tin(sel, t0=0):
        return [S(sel, [{"opacity": 0, "transform": "translateY(14px)"}, {"opacity": 1, "transform": "translateY(0)"}], t0, 300, "emd", "in", lab="종이 띠가 14dp 올라옴(vb.rise)"),
                S(sel + " .rl", [{"transform": "scaleX(0)"}, {"transform": "scaleX(1)"}], t0 + 60, 300, "emd", lab="위 · 아래 괘선이 가운데서 양쪽으로 그어짐"),
                S(sel + " b", [{"opacity": 0}, {"opacity": 1}], t0 + 120, 150, "lin", lab="글")]
    TR[fid] = {
        "ok": tin(".vb-m-toast.ok") + [S(".vb-m-toast.err", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin"),
                                       S(".vb-m-toast.ok", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(8px)"}], 2600, 200, "ema", "out", lab="(데모는 2.6초 뒤) 내려가며 빠짐 — 앱 Short 4초")],
        "err": tin(".vb-m-toast.err") + [S(".vb-m-toast.ok", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin")],
    }
    ok = toast("파일로 내보냈어요", cls="vb-m-toast ok")
    err = toast(f'{ic("vbm_err", 14, 1.6)}내보내지 못했어요. 다른 곳에 저장해 보세요.', cls="vb-m-toast err")
    body = library(0, ok + err)
    c = ctl(fid, [("ok", "성공"), ("err", "실패(오류)")], tables=[("ok", "성공 알림")],
            compose="SnackbarHost 안 Box: AnimatedVisibility(slideInVertically { 14.dp } + fadeIn) · 괘선 drawLine(scaleX)",
            note="앱 글 그대로(Library.kt 184–185). 오류는 붉은 글 + 가는 ! 아이콘, 길게(Long) 머물러 「다시」 전까지 남는다. 되돌리기 단추가 있는 알림은 ⑥.")
    return fig(fid, body, "③ 토스트(괘선 사이 알림) — 성공 · 실패",
               "「파일로 내보내기」 결과. 먹 띠 + 위 · 아래 괘선(가운데 작은 마름모). 띠가 올라오며 괘선이 가운데에서 양쪽으로 그어지고 글이 뜬다.",
               c, auto="ok")


# M4 화면 밀어 넣기 — 위키 목록 → 문서
PAGES = [("에드먼드 그레이", "person", "인물", "연회장 집사. 서른 해째 은 식기를 맡았다."),
         ("은 식기 도난", "event", "사건", "연회 다음 날 아침, 은 식기 넷이 사라졌다."),
         ("리안", "person", "인물", "왕궁에 불려 온 탐정."),
         ("식기장", "place", "장소", "연회장 옆 은 식기 보관장."),
         ("마거릿 인", "person", "인물", "식기장 열쇠를 맡은 하녀."),
         ("실버리움", "term", "용어", "녹으면 틈으로 스미는 은.")]
CAT_IC = {"person": "person", "event": "event", "place": "place", "term": "term"}
CHIP_IC = dict(CAT_IC, nation="flag")
SRCH = f'<div class="vb-m-srch">{ic("search", 15, 1.5)}이름 · 본문 검색</div>'


def wiki_cards(go=""):
    return "".join(f'<div class="vb-m-card" data-c="{k}"{(" " + go) if go and i == 0 else ""}><small>{ic(CAT_IC[k], 11, 1.5)}{n}</small><b>{t}</b><span>{d}</span></div>'
                   for i, (t, k, n, d) in enumerate(PAGES))


def doc_page(title="에드먼드 그레이", kind="인물", line="연회장 집사. 서른 해째 은 식기를 맡았다.", portrait="butler", ib=None, body=None, cls=""):
    ib = ib or [("나이", "쉰둘"), ("직책", "연회장 집사"), ("소속", '<span class="vb-m-lk">궁전 시종단</span>'), ("맡은 일", "은 식기 · 식기장 열쇠")]
    body = body or ('연회가 끝난 밤, 은 식기를 마지막으로 센 사람. <span class="vb-m-lk" data-vbm-go="next">식기장</span> 열쇠는 늘 허리춤에 있었다고 진술했다.')
    rows = "".join(f"<i>{k}</i><span>{v}</span>" for k, v in ib)
    return (f'<div class="vb-m-pp vb-m-docp {cls}"><div class="hd"><span class="pt">{art(portrait, 44, 44)}</span>'
            f'<span style="flex:1;min-width:0"><b>{title}</b><span>{kind} · {line}</span></span></div>'
            f'<div class="bd"><div class="vb-m-ib">{rows}</div><p>{body}</p></div></div>')


def m_push():
    fid = "push"
    TR[fid] = {
        "push": [S(".lyA", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "out", lab="목록이 옅어짐(앱 fadeOut 150 그대로)"),
                 S(".lyB .v4-top", [{"opacity": 0}, {"opacity": 1}], 60, 150, "lin", "in", lab="위 막대는 제자리에서 바뀜"),
                 S(".lyB .vb-m-docp", [{"opacity": 0, "transform": "translateY(56px)"}, {"opacity": 1, "offset": .35}, {"opacity": 1, "transform": "translateY(0)"}], 0, 300, "emd", "in",
                   lab="문서 종이가 56dp 아래에서 올라옴(vb.rise) — 앱은 가로 1/8 밀기")],
        "back": [S(".lyB .vb-m-docp", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(56px)"}], 0, 200, "ema", "out", lab="종이가 내려가며 빠짐(vb.sink)"),
                 S(".lyB .v4-top", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "out"),
                 S(".lyA", [{"opacity": 0}, {"opacity": 1}], 0, 300, "lin", "in", lab="목록이 다시 짙어짐(앱 fadeIn 300)")],
    }
    A = ('<div class="lyA" style="position:absolute;inset:0">' + topbar("위키", "은빛 궁전의 밤", "menu", (), "저장됨")
         + f'<div class="vb-m-bd">{SRCH}<div class="vb-m-chips"><span class="vb-m-chip on" style="box-shadow:inset 0 0 0 1px #C2AE98">전체 9</span>'
         + "".join(f'<span class="vb-m-chip">{ic(CHIP_IC[k], 13, 1.5)}{n}</span>' for k, n in (("person", "인물 4"), ("event", "사건 1"), ("place", "장소 2"))) + '</div>'
         + f'<div class="vb-m-cards">{wiki_cards(go="data-vbm-go=push")}</div></div></div>')
    B = ('<div class="lyB" style="position:absolute;inset:0">'
         + top("에드먼드 그레이", small="위키 · 인물", lead="back", right=("vbm_staro", "lock", "vbm_more"), lead_attrs='data-vbm-go="back"')
         + doc_page() + "</div>")
    c = ctl(fid, [("push", "목록 → 문서"), ("back", "← 뒤로")], tables=[("push", "밀어 넣기"), ("back", "뒤로")],
            compose="NavDisplay transitionSpec = slideInVertically(tween(300, EmphasizedDecelerate)) { 56.dp } + fadeIn(150) togetherWith fadeOut(150) · pop = slideOutVertically(tween(200, EmphasizedAccelerate)) { 56.dp }",
            note="흐름 · 화면은 그대로, 들어오는 방향만 가로 → 아래에서 위(새 효과). 물결(장 → 장) · 수은 막(패널 같은 높이) 자리는 앱 그대로 둔다(LiquidNav.kt). 첫 카드를 누르면 들어가고 ←로 나온다.")
    return fig(fid, scr(A + B), "④ 화면 밀어 넣기 — 목록 → 문서: 종이가 올라옴 (새 효과)",
            "위키 카드를 누르면 문서 종이(남청 머리 띠 + 아이보리 몸)가 아래에서 올라온다. 위 막대는 움직이지 않고 글만 바뀐다 — 「종이만 들어온다」.", c, auto="push")


# M5 고름 — 문서 노드 고르기
def m_pick():
    fid = "pick"
    TR[fid] = {"reset": []}
    rows = [("원고", [("2장 · 연회 다음 날", "장", "vbm_hist", False)]),
            ("인물", [("마거릿 인", "하녀", "person", True), ("왕비 엘리너", "인물", "person", False)]),
            ("장소", [("동쪽 회랑", "장소", "place", True)]),
            ("용어", [("은 식기 목록", "용어", "term", False)])]
    lst = ""
    for h, rs in rows:
        lst += f'<div class="vb-m-sl">{h}</div>'
        for t, s, i, on in rs:
            lst += (f'<div class="vb-m-pr{" on" if on else ""}" data-pk role="checkbox" aria-checked="{"true" if on else "false"}"><i class="fr"></i>'
                    f'<span class="ico">{ic(i, 16, 1.5)}</span><span class="tx">{t}<i>{s}</i></span><span class="ck"><i></i></span></div>')
    sheet = paper('<span class="hdl"></span><span style="flex:1">문서 노드</span><button type="button" data-pkall style="font:inherit;font-size:11px;color:#ECEEF7;border:0;background:none;height:38px;padding:0 4px;cursor:pointer">전체 선택</button>',
                  f'<div class="vb-m-pkl">{lst}</div><div class="v4-v lt vb-m-pkf" style="background:none">'
                  f'<span class="vb-m-txb" data-pkx>취소</span>{pill("<span class=vb-m-addl><span class=vb-m-cnt2>2</span>개 추가</span>", "pr", attrs="data-pkadd")}</div>',
                  cls="vb-m-sheet").replace('class="vb-m-pp vb-m-sheet"', 'class="vb-m-pp vb-m-sheet" style="transform:none;top:150px"')
    body = scr(topbar("추리 보드", "은빛 궁전의 밤", "menu", ("list",), "저장됨")
               + '<div class="vb-m-board"><div class="vb-m-node" style="left:24px;top:40px"><div class="hd">리안</div><div class="bd">인물 · 탐정</div></div></div>'
               + '<div class="vb-m-dim" style="opacity:1"></div>' + sheet)
    c = ('<div class="vb-m-ctl"><button type="button" class="main" data-pkdemo>차례로 눌러 보기</button><button type="button" data-vbm-x="slow" aria-pressed="false">3배 느리게</button>'
         '<button type="button" data-vbm-x="rm" aria-pressed="false">동작 줄이기로 보기</button></div><div class="vb-m-pg"><i></i></div>'
         '<p class="vb-m-rmn"><b>동작 줄이기</b> 금 테 · 체크 즉시, 숫자 즉시.</p>'
         '<p class="vb-m-tt">고름 · 풀림</p><table class="vb-m-tb"><tr><th>무엇이</th><th>ms</th><th>속성</th><th>이징</th></tr>'
         '<tr><td>가는 금 테가 맺힘(0.985 → 1배)</td><td class="ms">0–150</td><td>투명도 · 크기</td><td>표준 <code>0.2, 0, 0, 1</code></td></tr>'
         '<tr><td>체크 칸 속이 참</td><td class="ms">0–150</td><td>크기 0 → 1</td><td>표준</td></tr>'
         '<tr><td>「N개 추가」 숫자 — 옛 숫자 위로 빠짐 · 새 숫자 아래에서 올라옴</td><td class="ms">0–150</td><td>위치 · 투명도</td><td>표준</td></tr>'
         '<tr><td>0개 → 단추 꺼짐(앱 「추가」 · enabled = false)</td><td class="ms">0–150</td><td>투명도 38%</td><td>선형</td></tr></table>'
         '<p class="vb-m-cp">Compose: <code>animateFloatAsState(if (on) 1f else 0f, tween(150, Standard))</code> · 숫자 <code>AnimatedContent(slideInVertically { it } togetherWith slideOutVertically { -it })</code></p>'
         '<p class="vb-m-nt">앱 글 · 조건 그대로(mindmap Dialogs.kt 240–301): 분류별 머리 · 「전체 선택」 ↔ 「선택 해제」 · 「취소」 · 비면 「추가」(꺼짐) / 「N개 추가」. 줄을 눌러 보세요.</p>')
    return fig(fid, body, "⑤ 고름 — 가는 금 테 · 체크 · 개수",
               "추리 보드 「노드 추가」 › 문서 노드. 긴 목록이라 아이보리 종이. 고른 줄 = 가는 금 테(#76685A, 종이 위 금) + 체크. 아래 「N개 추가」의 숫자가 바뀔 때 위아래로 넘어간다.",
               c, auto="")


# M6 목록 줄 보관 + 되돌리기 — 원고 장 목록
CHAPS = [("연회의 밤", "블록 31 · 왕비 엘리너: 오늘 밤의 은 식기는 선왕께서 남기신 것이에요."),
         ("사라진 은 식기", "블록 24 · 리안: 자물쇠는 처음부터 잠겨 있었군요."),
         ("동쪽 회랑", "블록 12 · 회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."),
         ("집사의 알리바이", "블록 3 · 에드먼드 그레이: 열쇠는 밤새 제 허리춤에 있었습니다.")]


def m_archive():
    fid = "arch"
    R = ".vb-m-cr.r2"
    TR[fid] = {
        "menu": [S(".vb-m-menu", [{"opacity": 0, "transform": "translateY(8px) scaleY(.92)"}, {"opacity": 1, "transform": "translateY(0) scaleY(1)"}], 0, 150, "std", "in", lab="⋮ 메뉴 종이가 펴짐"),
                 S(R, [{"height": "56px", "opacity": 1, "transform": "translateX(0)"}, {"height": "56px", "opacity": 1, "transform": "translateX(0)"}], 0, 1, "lin"),
                 S(".vb-m-toast", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin")],
        "arch": [S(".vb-m-menu", [{"opacity": 1}, {"opacity": 0}], 0, 100, "lin", "out", lab="메뉴 닫힘"),
                 S(R, [{"opacity": 1, "transform": "translateX(0)"}, {"opacity": 0, "transform": "translateX(36px)"}], 80, 150, "ema", "out", lab="줄이 오른쪽으로 빠짐"),
                 S(R, [{"height": "56px"}, {"height": "0px"}], 230, 300, "std", "", lab="높이가 접힘 — 아래 줄이 올라옴(vb.fold)"),
                 S(".vb-m-toast", [{"opacity": 0, "transform": "translateY(14px)"}, {"opacity": 1, "transform": "translateY(0)"}], 330, 300, "emd", "in", lab="「…」를 보관했어요 + 되돌리기"),
                 S(".vb-m-toast .rl", [{"transform": "scaleX(0)"}, {"transform": "scaleX(1)"}], 390, 300, "emd")],
        "undo": [S(".vb-m-toast", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(8px)"}], 0, 150, "ema", "out", lab="알림이 빠짐"),
                 S(R, [{"height": "0px"}, {"height": "56px"}], 0, 300, "emd", "", lab="자리가 다시 벌어짐"),
                 S(R, [{"opacity": 0, "transform": "translateY(10px)"}, {"opacity": 1, "transform": "translateY(0)"}], 150, 300, "emd", "in", lab="줄이 아래에서 올라와 제자리(vb.rise)"),
                 S(".vb-m-menu", [{"opacity": 0}, {"opacity": 0}], 0, 1, "lin")],
    }
    rows = "".join(f'<div class="vb-m-cr r{i + 1}"><span class="tx"><b>{t}</b><span>{s}</span></span>'
                   f'<span class="mo"{" data-vbm-go=menu" if i == 1 else ""}>{ic("vbm_more", 16, 1.6)}</span></div>' for i, (t, s) in enumerate(CHAPS))
    menu = ('<div class="vb-m-menu">' + f'<div class="r">{ic("vbm_edit", 16, 1.5)}제목 수정</div><div class="r">{ic("vbm_up", 16, 1.5)}위로 옮기기</div>'
            f'<div class="r">{ic("vbm_dn", 16, 1.5)}아래로 옮기기</div><div class="r" data-vbm-go="arch">{ic("vbm_arch", 16, 1.5)}보관</div></div>')
    body = scr(topbar("원고", "은빛 궁전의 밤", "menu", (), "저장됨")
               + f'<div class="vb-m-pp vb-m-chl"><div class="bd">{rows}</div></div>' + menu
               + pill("새 장", "pr", icon="plus", cls="vb-m-fab")
               + toast("「사라진 은 식기」를 보관했어요", action="되돌리기", cls="vb-m-toast").replace('<button class="v4-pill', '<button data-vbm-go="undo" class="v4-pill', 1))
    c = ctl(fid, [("menu", "⋮ 메뉴"), ("arch", "보관"), ("undo", "되돌리기")], tables=[("arch", "보관"), ("undo", "되돌리기")],
            rm="줄은 즉시 빠지고(높이도 즉시), 알림만 150ms 페이드.",
            compose="LazyColumn items(key) + Modifier.animateItem(fadeOutSpec = tween(150), placementSpec = tween(300, Standard)) · 되돌리면 같은 key로 다시 들어옴",
            note="원고 장 목록(Manuscript.kt 163–247): 줄 = 세리프 제목 + 「블록 N · 마지막 줄」 + ⋮(제목 수정 · 위로 · 아래로 · 보관). 보관 알림은 「되돌리기」가 있는 Long(Manuscript.kt 131). 2번째 줄의 ⋮ → 보관 → 되돌리기를 눌러 보세요.")
    return fig(fid, body, "⑥ 목록 줄 보관 + 되돌리기",
               "장 목록은 긴 목록이라 아이보리 종이. 보관하면 줄이 옆으로 빠지고 높이가 접힌다. 되돌리면 자리가 벌어지고 줄이 아래에서 올라와 앉는다.",
               c, auto="menu")


# M7 탭 · 칩 — 위키 분류 칩
def m_chips():
    fid = "chips"
    TR[fid] = {"reset": []}
    chips = [("all", "전체 9"), ("person", "인물 4"), ("nation", "국가 0"), ("event", "사건 1"), ("place", "장소 2"), ("term", "용어 1")]
    ch = "".join(f'<span class="vb-m-chip{" on" if k == "all" else ""}" data-ch="{k}" role="tab">{"" if k == "all" else ic(CHIP_IC[k], 13, 1.5)}{n}</span>' for k, n in chips)
    body = scr(topbar("위키", "은빛 궁전의 밤", "menu", (), "저장됨")
               + f'<div class="vb-m-bd">{SRCH}<div class="vb-m-chips" role="tablist">{ch}<i class="vb-m-ind"></i></div>'
               + f'<div class="vb-m-cards">{wiki_cards()}<div class="vb-m-emp"><b>아직 국가 문서가 없어요</b>오른쪽 아래 + 를 누르면 국가 문서를 바로 만들어요.</div></div></div>'
               + pill('<span class="vb-m-fabl">새 문서</span>', "pr", icon="plus", cls="vb-m-fab"))
    c = ('<div class="vb-m-ctl"><button type="button" class="main" data-chdemo>차례로 눌러 보기</button><button type="button" data-vbm-x="slow" aria-pressed="false">3배 느리게</button>'
         '<button type="button" data-vbm-x="rm" aria-pressed="false">동작 줄이기로 보기</button></div><div class="vb-m-pg"><i></i></div>'
         '<p class="vb-m-rmn"><b>동작 줄이기</b> 금 테 즉시 이동, 카드 150ms 교차 페이드(간격 0).</p>'
         '<p class="vb-m-tt">칩 고르기</p><table class="vb-m-tb"><tr><th>무엇이</th><th>ms</th><th>속성</th><th>이징</th></tr>'
         '<tr><td>지금 칩의 가는 금 테가 옆 칩으로 옮겨 감(vb.indicator)</td><td class="ms">0–300</td><td>위치 · 폭</td><td>강조 감속 <code>0.05, 0.7, 0.1, 1</code></td></tr>'
         '<tr><td>빠지는 카드</td><td class="ms">0–150</td><td>투명도</td><td>선형</td></tr>'
         '<tr><td>남는 카드가 8dp 아래에서 올라옴 · 30ms 간격(최대 6)</td><td class="ms">150–450(+30 × i)</td><td>위치 · 투명도</td><td>강조 감속</td></tr>'
         '<tr><td>단추 글 「새 문서」 ↔ 「새 인물 문서」</td><td class="ms">0–150</td><td>투명도</td><td>선형</td></tr></table>'
         '<p class="vb-m-cp">Compose: 금 테 <code>animateDpAsState(offset · width, tween(300, EmphasizedDecelerate))</code> · 카드 <code>LazyVerticalGrid … Modifier.animateItem()</code></p>'
         '<p class="vb-m-nt">앱 그대로(WikiListScreen.kt 102–162): 검색 「이름 · 본문 검색」 · 「전체 N」 + 분류 칩(아이콘 + 이름 + 수, 옆으로 밀림), 고른 칩을 다시 누르면 전체, 빈 분류는 빈 상태 글, 단추가 「새 &lt;분류&gt; 문서」로 바뀜. 칩을 눌러 보세요(「국가 0」 = 빈 상태).</p>')
    return fig(fid, body, "⑦ 탭 · 칩 — 금 테가 옮겨 가고 카드가 다시 앉음",
               "위키 분류 칩. 지금 칩 = 가는 금 테(고른 것) 하나가 칩 사이를 옮겨 다닌다. 카드는 아이보리 종이 조각 — 빠질 때는 옅어지고, 남는 것은 아래에서 차례로 올라온다.",
               c)


# M8 떠 있는 단추 → 시트 — 개요 「새 문서」
def overview_body(extra="", lead="menu", lead_attrs=""):
    tb = top("은빛 궁전의 밤", small="개요", lead=lead, right=(), lead_attrs=lead_attrs)
    tb = tb[: -len("</div>")] + '<span class="vb-m-sv">저장됨</span></div>'
    return scr(tb
               + '<div class="vb-m-bd"><div class="vb-m-ovh"><span class="cv">' + art("palace", 88, 50) + '</span>'
               + '<span style="flex:1;min-width:0"><b>은빛 궁전의 밤</b><span>연회 다음 날 아침, 은 식기 넷이 사라졌다.</span></span></div>'
               + paper('<span style="font-size:11px">이어 쓰기 · 2장 · 연회 다음 날</span>',
                       '<b>에드먼드 그레이</b>식기장 열쇠는 제가 늘 지니고 있습니다.', cls="vb-m-cont")
               + '<div class="vb-m-rows">' + row("원고", "장 6", icon="quill", end="›") + row("인물", "4", icon="person", end="›")
               + row("장소", "2", icon="place", end="›") + row("사건", "1", icon="event", end="›") + '</div></div>' + extra)


def m_morph():
    fid = "morph"
    fab_clip = "inset(calc(100% - 58px) 13px 16px 158px)"
    TR[fid] = {
        "open": [S(".vb-m-dim", [{"opacity": 0}, {"opacity": 1}], 0, 450, "lin", "in", lab="덮개"),
                 S(".vb-m-fab", [{"opacity": 1}, {"opacity": 0}], 0, 90, "lin", "out", lab="단추 글 · 아이콘이 먼저 사라짐"),
                 S(".vb-m-mph", [{"clipPath": fab_clip}, {"clipPath": "inset(0px 0px 0px 0px)"}], 0, 450, "emd", "in", lab="아이보리 단추가 펴져 시트 크기가 됨(vb.morph)"),
                 S(".vb-m-sheet", [{"opacity": 0, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(0)", "offset": .4}, {"opacity": 1, "transform": "translateY(0)"}], 0, 450, "lin", "in",
                   lab="머리 띠 · 칸이 뒤에서 드러남(180–450)")],
        "close": [S(".vb-m-sheet", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(0)"}], 0, 120, "lin", "out", lab="내용이 먼저 사라짐"),
                  S(".vb-m-mph", [{"clipPath": "inset(0px 0px 0px 0px)"}, {"clipPath": fab_clip}], 60, 300, "ema", "out", lab="종이가 다시 단추로 접힘"),
                  S(".vb-m-mph", [{"clipPath": "inset(100% 0px 0px 0px)"}, {"clipPath": "inset(100% 0px 0px 0px)"}], 360, 1, "lin"),
                  S(".vb-m-fab", [{"opacity": 0}, {"opacity": 1}], 330, 120, "lin", "in", lab="단추 글이 돌아옴"),
                  S(".vb-m-dim", [{"opacity": 1}, {"opacity": 0}], 0, 360, "lin", "out")],
    }
    kinds = ["장", "인물", "국가", "세력", "장소", "용어", "사건", "기타 ▾"]
    kd = "".join(f'<span class="vb-m-kind{" on" if k == "인물" else ""}">{k}</span>' for k in kinds)
    sheet = ('<div class="vb-m-pp vb-m-sheet vb-m-pe" style="transform:none;opacity:0;height:420px;box-shadow:none">'
             '<div class="hd"><span class="hdl"></span><span>새 문서</span></div><div class="bd v4-v lt" style="background:none">'
             f'<div class="vb-m-kinds">{kd}</div>' + field("이름", placeholder="예: 에드먼드 그레이", focus=True) + field("한 줄 설명 (선택)")
             + f'<div class="acts">{pill("취소", attrs="data-vbm-go=close")}{pill("만들기", "pr", cls="off")}</div></div></div>')
    body = overview_body(pill("새 문서", "pr", icon="plus", cls="vb-m-fab", attrs='data-vbm-go="open"')
                         + '<div class="vb-m-dim" data-vbm-go="close"></div><div class="vb-m-mph"></div>' + sheet)
    c = ctl(fid, [("open", "열기"), ("close", "닫기")], tables=[("open", "단추 → 시트"), ("close", "시트 → 단추")],
            compose="SharedTransitionLayout { … Modifier.sharedBounds(rememberSharedContentState(\"newDoc\"), boundsTransform = { _, _ -> tween(450, easing = EmphasizedDecelerate) }) }",
            note="앱 글 · 조건 그대로(core/ui NewDocSheet.kt 290 · 392): 종류 · 이름 · 한 줄 설명 (선택) · 취소 / 만들기 — 이름이 비면 「만들기」 꺼짐(끔 상태). ①(올라옴)과 같은 흐름의 다른 안 — 둘 중 하나만 쓴다.")
    return fig(fid, body, "⑧ 떠 있는 단추 → 시트 — 아이보리 단추가 펴져 종이가 됨 (새 효과)",
               "개요 「새 문서」. 단추와 시트가 같은 아이보리라 단추 면이 그대로 커져 시트가 되는 것이 읽힌다. 닫으면 다시 단추로 접힌다.",
               c, auto="open")


# M9 끌어 순서 바꾸기 — 사무소 정리
ARR = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘 9:12", "palace"),
       ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들. · 어제 21:40", "archive"),
       ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통. · 12월 14일", "letters"),
       ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트. · 12월 2일", "lab")]


def m_drag():
    fid = "drag"
    TR[fid] = {"reset": []}
    rows = "".join(f'<div class="vb-m-ar" data-i="{i}" aria-label="{t}, 4개 가운데 {i + 1}번째"><span class="gr" data-grip>{ic("vbm_drag", 18, 1.4)}</span>'
                   f'<span class="cv">{art(k, 32, 43)}</span><span class="tx"><b>{t}</b><span>{s}</span></span><span class="mo">{ic("vbm_more", 16, 1.6)}</span></div>'
                   for i, (t, s, k) in enumerate(ARR))
    tb = top("사무소 정리", small="즐겨찾기 4개", lead="x", right=())
    tb = tb[: -len("</div>")] + f'<span style="padding-right:6px">{pill("완료", "pr")}</span></div>'
    body = scr(tb + '<div class="vb-m-bd"><p class="vb-m-gd" style="margin:0">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</p></div>'
               + f'<div class="vb-m-arr"><i class="vb-m-ph"></i>{rows}<div class="vb-m-endc">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div></div>')
    c = ('<div class="vb-m-ctl"><button type="button" class="main" data-drdemo>자동으로 보기</button><button type="button" data-drreset>처음 순서로</button>'
         '<button type="button" data-vbm-x="slow" aria-pressed="false">3배 느리게</button><button type="button" data-vbm-x="rm" aria-pressed="false">동작 줄이기로 보기</button></div>'
         '<div class="vb-m-pg"><i></i></div><p class="vb-m-rmn"><b>동작 줄이기</b> 들림 테 · 그림자만, 비켜서기 · 놓기는 즉시(앱 snap()).</p>'
         '<p class="vb-m-tt">끌기</p><table class="vb-m-tb"><tr><th>무엇이</th><th>ms</th><th>속성</th><th>이징</th></tr>'
         '<tr><td>잡은 줄이 들림 — 1.02배 · 그림자 · 먹 테(어둡게는 밝은 테)(vb.lift)</td><td class="ms">0–150</td><td>크기 · 테 · 그림자</td><td>표준</td></tr>'
         '<tr><td>든 줄은 손가락을 그대로 따라감</td><td class="ms">—</td><td>위치</td><td>없음(1:1)</td></tr>'
         '<tr><td>나머지 줄이 비켜섬 · 놓일 자리에 점선 칸(vb.shift)</td><td class="ms">160</td><td>위치</td><td>대칭 <code>0.4, 0, 0.2, 1</code>(앱 tween 160)</td></tr>'
         '<tr><td>놓음 — 점선 칸 자리에 내려앉음</td><td class="ms">0–150</td><td>위치 · 그림자</td><td>표준</td></tr></table>'
         '<p class="vb-m-cp">Compose: 앱 DragList 그대로 — <code>animateDpAsState(RowH * slot + Gap * slot, if (reduced || dragId == null) snap() else tween(160))</code> + 든 줄 <code>graphicsLayer { scaleX = 1.02f; shadowElevation }</code></p>'
         '<p class="vb-m-nt">앱(HomeArrange.kt 95–200): ✕ · 「사무소 정리」(즐겨찾기 N개) · 「완료」, 줄 72dp(손잡이 · 표지 · 제목 · 소개 · 날짜 · ⋮), 간격 8dp, 끝 점선 칸 「새 프로젝트 칸 · 늘 맨 끝」. 손잡이를 잡고 위아래로 끌어 보세요. 바뀐 것은 1.02배 들림 하나(새 효과).</p>')
    return fig(fid, body, "⑨ 끌어 순서 바꾸기 — 사무소 정리", "줄은 먹(목록이 짧은 정리 화면). 잡으면 줄이 살짝 들리고, 나머지는 160ms에 비켜서며, 놓일 자리에 점선 칸.", c)


# M10 위키 문서 넘기기 — 문서 안 링크 → 다른 문서
def m_next():
    fid = "next"
    TR[fid] = {
        "next": [S(".dA", [{"transform": "scale(1)"}, {"transform": "scale(.97)"}], 0, 300, "emd", "", lab="앞 문서 종이가 0.97배로 물러남"),
                 S(".vb-m-scrim", [{"opacity": 0}, {"opacity": .32}], 0, 200, "lin", "", lab="앞 문서가 어두워짐(앱 덮개 검정 32%)"),
                 S(".t1", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", "", lab="위 막대 제목이 바뀜(교차 페이드)"),
                 S(".t2", [{"opacity": 0}, {"opacity": 1}], 100, 150, "lin", ""),
                 S(".dB", [{"opacity": 0, "transform": "translateY(64px)"}, {"opacity": 1, "offset": .3}, {"opacity": 1, "transform": "translateY(0)"}], 60, 300, "emd", "in",
                   lab="다음 문서 종이가 앞 종이 위로 올라와 겹침(vb.rise)")],
        "back": [S(".dB", [{"opacity": 1, "transform": "translateY(0)"}, {"opacity": 0, "transform": "translateY(64px)"}], 0, 200, "ema", "out", lab="위 종이가 내려가며 빠짐(vb.sink)"),
                 S(".vb-m-scrim", [{"opacity": .32}, {"opacity": 0}], 0, 300, "lin", "", lab="아래 종이가 밝아짐"),
                 S(".dA", [{"transform": "scale(.97)"}, {"transform": "scale(1)"}], 0, 300, "emd", "", lab="아래 종이가 제 크기로"),
                 S(".t2", [{"opacity": 1}, {"opacity": 0}], 0, 150, "lin", ""), S(".t1", [{"opacity": 0}, {"opacity": 1}], 100, 150, "lin", "")],
    }
    A = doc_page(cls="dA")
    B = doc_page("식기장", "장소", "연회장 옆 은 식기 보관장.", "cabinet",
                 ib=[("위치", "연회장 동쪽 벽"), ("열쇠", '<span class="vb-m-lk">에드먼드 그레이</span>'), ("들어 있던 것", "은 식기 열두 벌")],
                 body="자물쇠는 잠겨 있었다. 안쪽 바닥에 은빛 얼룩이 남았다 — <span class=\"vb-m-lk\">실버리움</span>.", cls="dB")
    body = scr(top('<span class="t1">에드먼드 그레이</span><span class="t2">식기장</span>', small="위키", lead="back", right=("vbm_staro", "lock", "vbm_more"), lead_attrs='data-vbm-go="back"')
               + A + '<div class="vb-m-scrim"></div>' + B)
    c = ctl(fid, [("next", "링크 「식기장」 → 문서"), ("back", "← 뒤로")], tables=[("next", "다음 문서"), ("back", "뒤로")],
            compose="NavDisplay 같은 위키 문서끼리: 들어옴 slideInVertically { 64.dp } + fadeIn · 아래 화면 graphicsLayer { scale = .97f } + 앱 덮개 검정 32%",
            note="앱 위키에는 좌우로 넘기는 기능이 없다 — 문서 사이를 「넘기는」 길은 본문 · 인포박스의 링크를 눌러 다른 문서로 가는 것뿐이라 그 길을 그렸다(새 기능 아님). 본문의 보라 밑줄 「식기장」을 눌러 보세요.")
    f = fig(fid, body, "⑩ 위키 문서 넘기기 — 링크로 다음 문서: 종이가 겹쳐 쌓임 (새 효과)",
            "문서 안 링크를 누르면 다음 문서 종이가 지금 종이 위로 올라와 겹친다. 아래 종이는 살짝 물러나며 어두워진다 — 책상 위에 편지를 한 장 더 얹는 느낌. ←는 위 종이를 내린다.",
            c, auto="next")
    return f


# ═════════════════════════ ③ 효과 · VFX · 렌더링 ═════════════════════════
def vx_ctl(fid, runs, rows, where, rm, perf, compose):
    b = "".join(f'<button type="button" data-vbx-run="{k}"{" class=\"main\"" if i == 0 else ""}>{n}</button>' for i, (k, n) in enumerate(runs))
    b += '<button type="button" data-vbm-x="slow" aria-pressed="false">3배 느리게</button><button type="button" data-vbm-x="rm" aria-pressed="false">동작 줄이기로 보기</button>'
    tb = "".join(f'<tr><td>{a}</td><td class="ms">{m}</td><td>{e}</td></tr>' for a, m, e in rows)
    return (f'<div class="vb-m-ctl">{b}</div><div class="vb-m-pg"><i></i></div><p class="vb-m-say" aria-live="polite" style="font-size:11px;color:var(--ink2);margin:4px 0 0;min-height:1.4em"></p>'
            f'<p class="vb-m-rmn"><b>켜지는 곳(앱 그대로)</b> {where}</p><p class="vb-m-rmn"><b>동작 줄이기</b> {rm}</p>'
            f'<table class="vb-m-tb"><tr><th>단계</th><th>ms</th><th>이징</th></tr>{tb}</table>'
            f'<p class="vb-m-rmn"><b>성능(폴드8)</b> {perf}</p><p class="vb-m-cp">Compose: <code>{compose}</code></p>')


def vfig(fid, body, label, sub, controls):
    return fig(fid, body, label, sub, controls, kind="vbx")


INK = "--bg:#111111;--prim:#eeeeee;--shc:#000000"
PAP = "--bg:#FCFCFC;--prim:#202020;--shc:#202020"


def v_home():
    stage = (f'<div class="lqst hm6 fb" data-bud="160000" data-lit="1" data-hue="{_HUE0}" data-cmode="ga" data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6">'
             f'<div class="lqfb" style="color:#8FB2F2">{_FB}</div><canvas role="img" aria-label="빛나는 수정 모래시계"></canvas>'
             '<canvas class="cardcv" aria-hidden="true"></canvas></div>')
    ui = (f'<div class="vb-m-htop"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
          f'<div class="vb-m-hui"><b>은빛 궁전의 밤</b><span>연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘 9:12</span>'
          f'<div class="row"><span class="ar">{ic("chev", 18, 1.8, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs="data-vbx-go=open")}'
          f'<span class="ar">{ic("chevr", 18, 1.8)}</span></div><div class="vb-m-dots"><i class="on"></i><i></i><i></i><i></i><i class="pl"></i></div></div>')
    over = overview_body(lead="back", lead_attrs='data-vbx-go="close"')
    host = (f'<div class="lqt vb-m-hm" data-tr="hmopen" style="{INK}"><div class="trL trA">{stage}{ui}</div>'
            f'<div class="trL trB">{over}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    c = vx_ctl("home", [("toHg", "현상 액자 → 모래시계"), ("toFr", "모래시계 → 현상 액자"), ("open", "열기 → 개요"), ("close", "개요 → 사무소")],
               [("보기 바꿈: 녹기 → 퍼짐 → 굳음", "1000 / 800(거꾸로)", "구간마다 부드러운 곡선(시간은 선형)"),
                ("열기 ① 녹기 — 위가 처지고 줄기가 흘러내림", "0–850", "smootherstep"),
                ("열기 ② 퍼짐 — 웅덩이가 화면을 덮음 · 너울", "700–1510", "smootherstep"),
                ("열기 ③ 막 끝이 말리며 올라감 → 개요", "1400–1800", "대칭"),
                ("닫기(같은 길 거꾸로)", "1500", "—"), ("품질 「낮음」 대안 = 장 넘기기 물결", "960 / 700", "대칭")],
               "사무소 무대(Home.kt 448 · 기본 보기 = 현상 액자), 보기 바꿈은 설정 › 화면 효과 › 홈 보기(EffectsContent.kt 195), 「열기」 = 녹는 전환으로 개요(Home.kt 261 HomeOpenMelt).",
               "무대는 정지 그림, 열기 · 닫기는 그리지 않고 150ms 교차 페이드(HomeMelt.kt 225).",
               "늘 도는 3D 무대 — 커버 실측 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19fps(StageLadder.kt 21). 그래서 밀도 1.34 → 1.0 → 0.8 → 0.67로 내리고 넘치면 30fps까지. 평소 60fps 상한, 녹는 동안만 120Hz 요청(EffectsPacing). 펼친 화면 · 120Hz는 아직 잰 적 없음.",
               "HomeStage(view = Frame | Hourglass) · HomeOpenMelt(state, onCovered = { 개요로 }, onFinished)")
    return vfig("home", scr(host), "Ⓐ 사무소 — 모래시계 무대 · 현상 액자 · 녹는 전환",
                "앱 셰이더 원본이 이 휴대폰 안에서 그대로 돈다(탐정 모션 시안 WebGL = 앱 core/effects AGSL의 원본). 액자 속 등대 그림은 셰이더의 견본 그림(실제로는 프로젝트 표지). 무대는 어느 테마에서나 먹이라 변형 B에서 바뀌는 것은 둘레뿐 — 제목 명조 · 「열기」 아이보리 알약 · 지금 칸 금 고리, 개요 쪽 이어 쓰기 종이.",
                c)


def v_save():
    host = (f'<div class="lqm6" data-mo="save" data-grp="vbm" style="left:0;right:0;top:24px;height:110px;{INK}">'
            '<i data-a="line" class="vb-m-svline" style="left:212px;width:74px;top:34px"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    blocks = ('<div class="vb-m-pp" style="position:absolute;left:10px;right:10px;top:82px;bottom:0"><div class="bd" style="padding:12px">'
              '<p style="margin:0 0 9px;font:400 11px/1.6 var(--fsr);color:#4a4a4a">연회가 끝난 다음 날 아침. 식기장 앞에 사람들이 모였다.</p>'
              '<p style="margin:0 0 9px;font:400 11.5px/1.6 var(--fsr)"><b style="font:600 9.5px var(--fs);display:block;color:#5a5a5a">리안 · 탐정</b>자물쇠는 처음부터 잠겨 있었군요.</p>'
              '<p style="margin:0;font:400 11.5px/1.6 var(--fsr)"><b style="font:600 9.5px var(--fs);display:block;color:#5a5a5a">에드먼드 그레이 · 집사</b>열쇠는 밤새 제 허리춤에 있었습니다.</p></div></div>')
    tb = top("2장 · 연회 다음 날", small="원고", lead="back", right=())
    tb = tb[: -len("</div>")] + '<span class="vb-m-sv" style="width:74px;text-align:center;padding-right:20px">저장됨</span></div>'
    c = vx_ctl("save", [("save", "저장")], [("은 방울 하나가 떨어짐", "0–378", "강조 가속"), ("「저장됨」 밑선에 닿아 번짐", "378–900", "강조 감속")],
               "원고 편집 화면 위 막대 — 저장이 끝난 순간마다(이 화면을 연 뒤, 실패면 없음) 「저장됨」 밑선에 떨어진다(Editor.kt 590–597).",
               "「저장됨」 글자만(앱 그대로 — 큰 연출을 꺼도 같음).",
               "작은 면적 셰이더(위 막대 높이만) — 900ms 한 번, 도는 동안만 120Hz 요청. 비용 등급 C(sp-motion-vfx 5.3).",
               "SaveMoment(line = 「저장됨」 밑선 Rect, state = rememberSaveMoment(), dark = fx.dark)")
    return vfig("save", scr(tb + blocks + host), "Ⓑ 원고 — 저장 물결",
                "위 막대는 먹이라 은 방울은 지금 앱의 어둡게 그대로(셰이더가 바탕 #111111을 읽어 은빛으로). 아래 원고 본문은 아이보리 종이 — 효과는 종이에 닿지 않는다.",
                c)


def v_vault():
    seal = ('<div class="vb-m-lock"><div class="vb-m-sealw"><canvas class="vb-m-seal" aria-hidden="true"></canvas><i class="fb"></i></div>'
            '<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            f'<div style="margin-top:6px">{pill("열기", "pr", icon="unlock", attrs="data-vbx-go=open")}</div></div>')
    A = scr(top("기밀 서고", small="CIVILIGHT", lead="menu", right=()) + seal)
    lst = ('<div class="vb-m-vl"><div class="nt">' + ic("eye", 13) + '잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</div>'
           + paper('<span style="font-size:12px">기밀 프로젝트</span>',
                   '<div class="vb-m-pr" style="height:50px"><span class="ico">' + ic("vault", 16, 1.5) + '</span><span class="tx">은빛 궁전의 밤 · 외전<i>1장까지 · 어제</i></span></div>'
                   '<div class="vb-m-pr" style="height:50px;border-top:1px solid rgba(32,32,32,.12)"><span class="ico">' + ic("scroll", 16, 1.5) + '</span><span class="tx">에일라 왕국 연대기<i>초고 B · 12월 3일</i></span></div>')
           + '</div>')
    B = scr(top("기밀 서고", small="CIVILIGHT", lead="menu", right=("lock",)).replace('<span class="ib">', '<span class="ib" data-vbx-go="lock">', 1) + lst)
    host = (f'<div class="lqt tr-sun" data-tr="sun" style="{INK}"><div class="trL trA">{A}</div><div class="trL trB">{B}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    c = vx_ctl("vault", [("open", "열기"), ("lock", "지금 잠그기")],
               [("봉인 풀기 — 금이 가고 조각이 밀려남", "0–1100", "선형(셰이더 안 단계)"), ("검은 태양 — 문이 맺힘 → 열리며 커짐", "1100–2000", "강조 감속 · 대칭"),
                ("잠그기: 문이 닫힘(검은 태양 거꾸로)", "0–650", "대칭"), ("봉인 붓기 · 누르기 · 굳음", "650–2150", "선형")],
               "서재 패널 › 기밀 서고 — 인증이 풀리면 봉인이 갈라지고 서고 안으로, 5분 또는 자물쇠로 다시 잠김(LibraryLists.kt 225–275).",
               "끝 그림으로 바로(봉인은 풀린 · 굳은 그림, 문은 150ms 교차 페이드).",
               "봉인 = 176dp 작은 면적 셰이더(C), 검은 태양 = 전체 화면 덮개(D) 900ms — 순간에만 120Hz. 늘 도는 것 없음.",
               "WaxSeal(state = seal, paper = background) → LiquidTransitionHost(BlackSun, door)")
    return vfig("vault", scr(host), "Ⓒ 기밀 서고 — 밀랍 봉인 → 검은 태양",
                "잠긴 화면은 먹 — 진홍 밀랍은 셰이더가 바탕(#111111)을 종이 색으로 읽어 그 위에 굳는다. 열리면 안은 아이보리 종이 목록(읽는 것).",
                c)


def v_solve():
    fb = ('<svg viewBox="0 0 300 174" width="100%" height="100%" aria-hidden="true"><path d="M20 110 C90 20 170 160 230 70 S290 60 280 96" fill="none" stroke="#A08F7C" stroke-width="6" stroke-linecap="round" opacity=".6"/></svg>')
    band = (f'<div class="vb-m-band" style="{INK}"><div class="st6" data-st6="rib" data-bud="90000"><div class="fbr">{fb}</div><canvas aria-hidden="true"></canvas></div>'
            f'<div class="lqm6" data-mo="solve" data-grp="vbm" style="inset:0;{INK}"><i data-a="na" style="left:14%;top:50%;width:2px;height:2px"></i><i data-a="nb" style="left:80%;top:50%;width:2px;height:2px"></i>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    doc = doc_page("은 식기 도난", "사건", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "silver",
                   ib=[("때", "에일라 력 1872 · 연회 다음 날 아침"), ("장소", '<span class="vb-m-lk">식기장</span> · 동쪽 회랑'), ("관련 인물", "리안 · 에드먼드 그레이 · 마거릿 인")],
                   body="식기장의 은 식기 열두 벌 가운데 넷이 사라졌다. 자물쇠는 잠겨 있었다. 동쪽 회랑 바닥의 은빛 얼룩은 실버리움이었다.")
    body = scr(top("은 식기 도난", small="위키 · 사건", lead="back", right=("vbm_staro", "lock", "vbm_more")) + doc + band
               + toast("「은 식기 도난」을 보관했어요", action="되돌리기", cls="vb-m-toast"))
    c = vx_ctl("solve", [("solve", "보관(사건 해결)")],
               [("띠가 나타남(220dp)", "0–120", "선형"), ("해결 — 양 끝 은 줄기가 자라 맞붙음", "0–900", "강조 감속"),
                ("금 액체 리본이 감김(실시간 3D)", "0–1800", "강조 감속"), ("띠가 사라짐", "1800–2150", "강조 가속"), ("보관 알림(앱 Short)", "200–", "—")],
               "사건 분류 문서를 ⋮ › 보관했을 때 한 번(PageDetailScreen.kt 300–312 · Solved.kt). 띠를 누르면 바로 걷힘.",
               "띠 없이 알림만(앱 그대로).",
               "220dp 띠 안 3D 레이마칭(D) 1.8초 — 리본 무대 예산 30만 px, 도는 동안 120Hz 요청. 아이보리 종이 위라도 띠는 불투명 먹(셰이더 바탕) — 아래 「주의」.",
               "CaseSolvedBand(fx, onDone) = GoldRibbonStage(windIn) + SolveMoment, graphicsLayer { alpha }")
    return vfig("solve", body, "Ⓓ 위키 — 사건 해결 금 리본",
                "사건 문서를 보관하면 문서 가운데 220dp 띠에 금 액체 리본이 감기고 양 끝 은 줄기가 맞붙는다. 변형 B에서는 문서가 아이보리 종이라 <b>먹 띠가 종이를 가로지른다</b> — 앱 효과 그대로 그렸다(정해 주실 것).",
                c)


def v_link():
    host = (f'<div class="lqm6" data-mo="link" data-grp="vbm" style="left:0;right:0;top:74px;bottom:0;{INK}">'
            '<i data-a="na" style="left:28px;top:190px;width:104px;height:52px"></i><i data-a="nb" style="left:170px;top:300px;width:104px;height:52px"></i>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    nodes = ('<div class="vb-m-board">'
             '<div class="vb-m-node sel" style="left:28px;top:190px"><div class="hd">리안</div><div class="bd">인물 · 탐정</div></div>'
             '<div class="vb-m-node" style="left:170px;top:300px" data-vbx-go="link"><div class="hd">에드먼드 그레이</div><div class="bd">인물 · 집사</div></div>'
             '<div class="vb-m-node" style="left:40px;top:410px"><div class="hd">식기장</div><div class="bd">장소</div></div></div>')
    guide = f'<div class="vb-m-lg"><b>「리안」과 연결할 노드를 누르세요</b><span class="vb-m-txb" style="color:#eeeeee">취소</span></div>'
    sheet = paper('<span class="hdl"></span><span>관계 연결</span>',
                  '<div class="v4-v lt" style="background:none"><div style="font:400 13px var(--fsr);margin-bottom:4px">리안 <span style="color:#5a5a5a">→</span> 에드먼드 그레이</div>'
                  '<p style="margin:0 0 12px;font-size:11px;line-height:1.55;color:#4a4a4a">리안에게 에드먼드 그레이는…<br>위키 문서의 「관계」에도 같이 저장돼요.</p>'
                  + field("관계 이름 (선 위에 보여요)", placeholder="예: 스승", focus=True)
                  + f'<div class="acts">{pill("이름 없이 연결")}{pill("저장", "pr")}</div></div>', cls="vb-m-sheet")
    body = scr(top("추리 보드", small="은빛 궁전의 밤", lead="menu", right=("list",)) + nodes + host + guide + sheet)
    c = vx_ctl("link", [("link", "연결")], [("은 줄기가 앞 노드에서 자라 상대에 닿음", "0–495", "강조 감속"), ("구슬 하나가 줄기를 타고 건너감", "495–900", "강조 감속"),
                                          ("관계 연결 시트가 올라옴(변형 B · vb.rise)", "900–1200", "강조 감속")],
               "추리 보드에서 노드 › 연결 → 다른 노드를 누른 순간(NodesScreen.kt 194–201), 끝나면 「관계 연결」 시트.",
               "줄 끝 그림 150ms 페이드 → 시트 바로.",
               "보드 높이 전체지만 줄 둘레만 그리는 2D 거리장(C) 900ms — 도는 동안 120Hz 요청. 줄 굵기 상한 4.4px(6판).",
               "LinkMoment(from, to, state = rememberLinkMoment(), thickness = fx.link, dark = fx.dark) → labelEdit = LabelEdit(isNew = true)")
    return vfig("link", body, "Ⓔ 추리 보드 — 연결 은 줄",
                "보드는 먹이라 은 줄은 지금 앱 어둡게 그대로. 노드 카드는 읽는 것이라 아이보리 종이 + 남청 머리 띠(변형 B). 연결이 끝나면 「관계 연결」 시트가 종이로 올라온다. 「에드먼드 그레이」 카드를 눌러 보세요.",
                c)



REVIEW_HTML = ('<div class="vb-m-ref"><h3>보여 드리기 전 검토 — 이 모듈(스플래시 · 모션 · 효과)</h3><table class="vb-m-tk">'
          '<tr><th>갈래</th><th>항목</th><th>결과</th><th>비고</th></tr>'
          '<tr><td>사용성</td><td>누르는 크기</td><td>통과</td><td>DOM으로 잼: 누르는 것 모두 38px 이상 — 알약 38–44, 고르기 줄 46, 메뉴 줄 46, 장 줄 56, 정리 줄 57(손잡이 40), 칩 · 종류 38. 예외 = 본문 속 보라 링크(글줄 높이, WCAG 2.5.8 글줄 안 예외)</td></tr>'
          '<tr><td>사용성</td><td>글자 크기</td><td>통과</td><td>DOM으로 잼: 9px 미만 0개. 본문 · 인포박스 · 시트 설명 11px+, 9–10.5px는 보조 줄(날짜 · 한 줄 소개 · 블록 줄 · 칸 이름)만, 제목 15px+(위 막대 · 머리 띠)</td></tr>'
          '<tr><td>사용성</td><td>대비 4.5:1</td><td>통과</td><td>종이 위 #202020 · #5a5a5a(약 6:1), 먹 위 #b4b4b4(약 9:1), 종이 위 보라 링크 #4B3AA6(약 8:1), 남청 띠 위 #ECEEF7. 꺼진 「만들기」(38%)는 꺼짐 표시라 예외</td></tr>'
          '<tr><td>사용성</td><td>같은 흐름</td><td>통과(셋 변경)</td><td>누르는 순서 · 글은 앱 그대로. 바뀌는 것은 ④ 밀어 넣기 방향 · ⑧ 단추 → 시트 펴짐 · ⑩ 문서 겹침 · 스플래시 장면(모두 「새 효과」 표시)</td></tr>'
          '<tr><td>사용성</td><td>손가락 자리</td><td>통과</td><td>주 단추는 오른쪽 아래(만들기 · N개 추가 · 저장 · 새 장), 시트는 아래에서 — 엄지 닿는 곳</td></tr>'
          '<tr><td>사용성</td><td>동작 줄이기</td><td>통과</td><td>칸마다 「동작 줄이기로 보기」 — 즉시 또는 150ms 투명도만. 스플래시는 장면 없음</td></tr>'
          '<tr><td>난잡함</td><td>장식 가짓수(한 화면)</td><td>2 이하</td><td>남청 머리 띠 + 괘선 알림. 깃펜 획은 스플래시 한 곳뿐</td></tr>'
          '<tr><td>난잡함</td><td>금 · 남청 · 보라 점 수</td><td>금 ≤3 · 남청 ≤2 · 보라 ≤2</td><td>금 = 고른 테 · 숫자 · 지금 점, 남청 = 머리 띠, 보라 = 링크 밑줄 · 연결 안내 테</td></tr>'
          '<tr><td>난잡함</td><td>본문 영역 장식</td><td>없음</td><td>종이 몸에는 글 · 인포박스 · 링크만. 늘 도는 움직임 없음(홈 무대는 앱 그대로)</td></tr>'
          '</table></div>')


RIB_GUARD = ("<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
             "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")


# ═════════════════════════ JS ═════════════════════════
JS = r"""
(() => {
  const TR = __TR__, MARKL = __MARKL__;
  const EZ = { std: 'cubic-bezier(.2,0,0,1)', emd: 'cubic-bezier(.05,.7,.1,1)', ema: 'cubic-bezier(.3,0,.8,.15)', sp: 'cubic-bezier(.4,0,.2,1)', lin: 'linear' };
  const $ = (r, s) => r.querySelector(s), $$ = (r, s) => [...r.querySelectorAll(s)];
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a));
  const rmOn = (f) => document.body.classList.contains('rm') || (f && f.classList.contains('vb-m-rmon')) || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const slow = (f) => (f && f.classList.contains('vb-m-slow') ? 3 : 1);
  const bar = (f, ms) => { const i = $(f, '.vb-m-pg i'); if (!i) return; i.getAnimations().forEach((a) => a.cancel()); i.animate([{ width: '0%' }, { width: '100%' }], { duration: Math.max(1, ms), easing: 'linear', fill: 'forwards' }); };
  const fin = (f) => { const p = $(f, '.ph'); return p ? p.getAnimations({ subtree: true }) : []; };

  // ── 트랙 실행: 휴대폰 안 요소에 Web Animations ──
  const run = (f, name) => {
    const T = TR[f.dataset.vbm]; const tr = T && T[name]; if (!tr) return;
    const ph = $(f, '.ph'); fin(f).forEach((a) => { if (!a.effect || !a.effect.target || !a.effect.target.closest('.vb-m-pg')) a.cancel(); });
    f.dataset.st = name; ph.querySelector('.scr').dataset.st = name;
    const k = slow(f), R = rmOn(f); let end = 0; const seen = new Map();
    tr.forEach((s) => {
      const els = $$(ph, s.s); if (!els.length) { console.warn('vb-m: 없음', s.s); return; }
      els.forEach((el, i) => {
        const last = s.k[s.k.length - 1], first = s.k[0];
        if (R) {
          const o = Object.assign({}, last); delete o.offset;
          el.animate([o, o], { duration: 1, fill: 'forwards' });
          if (s.f === 'in') el.animate([{ opacity: 0 }, { opacity: last.opacity ?? 1 }], { duration: 150, easing: 'linear' });
          if (s.f === 'out') el.animate([{ opacity: first.opacity ?? 1 }, { opacity: last.opacity ?? 0 }], { duration: 150, easing: 'linear' });
          end = Math.max(end, 150); return;
        }
        const t = (s.t + (s.g || 0) * i) * k, d = Math.max(1, s.d * k);
        const props = Object.keys(s.k[0]).filter((p) => p !== 'offset'), had = seen.get(el) || new Set();
        const fill = props.some((p) => had.has(p)) ? 'forwards' : 'both'; props.forEach((p) => had.add(p)); seen.set(el, had);
        el.animate(s.k, { delay: t, duration: d, easing: EZ[s.e] || s.e, fill });
        end = Math.max(end, t + d);
      });
    });
    bar(f, end);
  };
  window.VBM = { run };

  // ── 공통 단추 ──
  document.addEventListener('click', (e) => {
    const x = e.target.closest('[data-vbm-x]');
    if (x) { const f = x.closest('figure'); const on = x.getAttribute('aria-pressed') !== 'true'; x.setAttribute('aria-pressed', on ? 'true' : 'false');
      f.classList.toggle(x.dataset.vbmX === 'slow' ? 'vb-m-slow' : 'vb-m-rmon', on); return; }
    const b = e.target.closest('[data-vbm-run]'); if (b) { run(b.closest('[data-vbm]'), b.dataset.vbmRun); return; }
    const g = e.target.closest('[data-vbm-go]'); if (g) { const f = g.closest('[data-vbm]'); if (f) { e.preventDefault(); run(f, g.dataset.vbmGo); } }
  });
  // 처음 보일 때 한 번 재생
  const io = new IntersectionObserver((es) => es.forEach((en) => { if (!en.isIntersecting) return; const f = en.target; io.unobserve(f);
    if (f.dataset.auto) run(f, f.dataset.auto); }), { threshold: .5 });
  document.querySelectorAll('figure[data-vbm]').forEach((f) => io.observe(f));

  // ═════ ⑤ 고름 ═════
  document.querySelectorAll('[data-vbm="pick"]').forEach((f) => {
    const rows = $$(f, '[data-pk]'), add = $(f, '[data-pkadd]'), cnt = $(f, '.vb-m-cnt2'), all = $(f, '[data-pkall]');
    const sync = (old) => {
      const n = rows.filter((r) => r.classList.contains('on')).length, R = rmOn(f), k = slow(f);
      add.querySelector('.vb-m-addl').innerHTML = n ? `<span class="vb-m-cnt2">${n}</span>개 추가` : '추가';
      add.classList.toggle('off', n === 0); all.textContent = n === rows.length ? '선택 해제' : '전체 선택';
      const c = add.querySelector('.vb-m-cnt2');
      if (c && !R && old !== n) c.animate([{ transform: `translateY(${n > old ? 8 : -8}px)`, opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 150 * k, easing: EZ.std });
      bar(f, R ? 1 : 150 * k);
    };
    const set = (r, on) => {
      if (r.classList.contains('on') === on) return; r.classList.toggle('on', on); r.setAttribute('aria-checked', on ? 'true' : 'false');
      if (rmOn(f)) return; const k = slow(f);
      r.querySelector('.fr').animate(on ? [{ opacity: 0, transform: 'scale(.985)' }, { opacity: 1, transform: 'none' }] : [{ opacity: 1 }, { opacity: 0 }], { duration: 150 * k, easing: EZ.std });
      r.querySelector('.ck i').animate(on ? [{ transform: 'scale(0)' }, { transform: 'scale(1)' }] : [{ transform: 'scale(1)' }, { transform: 'scale(0)' }], { duration: 150 * k, easing: EZ.std });
    };
    const cur = () => rows.filter((r) => r.classList.contains('on')).length;
    rows.forEach((r) => r.addEventListener('click', () => { const o = cur(); set(r, !r.classList.contains('on')); sync(o); }));
    all.addEventListener('click', () => { const o = cur(), on = o !== rows.length; rows.forEach((r) => set(r, on)); sync(o); });
    $(f, '[data-pkx]').addEventListener('click', () => { const o = cur(); rows.forEach((r) => set(r, false)); sync(o); });
    $(f, '[data-pkdemo]').addEventListener('click', () => {
      const o = cur(); rows.forEach((r) => set(r, false)); sync(o); const k = slow(f);
      [0, 2, 4, 1].forEach((i, j) => setTimeout(() => { const o2 = cur(); set(rows[i], true); sync(o2); }, (400 + j * 520) * k));
      setTimeout(() => { const o3 = cur(); set(rows[4], false); sync(o3); }, (400 + 4 * 520) * k);
    });
  });

  // ═════ ⑦ 칩 ═════
  document.querySelectorAll('[data-vbm="chips"]').forEach((f) => {
    const chips = $$(f, '[data-ch]'), ind = $(f, '.vb-m-ind'), cards = $$(f, '.vb-m-card'), emp = $(f, '.vb-m-emp'), lab = $(f, '.vb-m-fabl');
    const NAME = { person: '인물', nation: '국가', event: '사건', place: '장소', term: '용어' };
    let cur = 'all';
    const place = (c, anim) => { const x = c.offsetLeft, w = c.offsetWidth; const from = { transform: getComputedStyle(ind).transform, width: ind.style.width || '0px' };
      ind.style.transform = `translateX(${x}px)`; ind.style.width = w + 'px';
      if (anim && !rmOn(f)) ind.animate([from, { transform: `translateX(${x}px)`, width: w + 'px' }], { duration: 300 * slow(f), easing: EZ.emd }); };
    requestAnimationFrame(() => place(chips[0], false));
    const pick = (key) => {
      if (key === cur && key !== 'all') key = 'all';
      cur = key; const c = chips.find((x) => x.dataset.ch === key), R = rmOn(f), k = slow(f);
      chips.forEach((x) => { x.classList.toggle('on', x === c); x.setAttribute('aria-selected', x === c ? 'true' : 'false'); });
      place(c, true);
      const keep = cards.filter((x) => key === 'all' || x.dataset.c === key), gone = cards.filter((x) => !keep.includes(x) && !x.classList.contains('gone'));
      gone.forEach((x) => x.animate([{ opacity: 1 }, { opacity: 0 }], { duration: R ? 1 : 150 * k, easing: 'linear', fill: 'forwards' }));
      const nl = key === 'all' ? '새 문서' : `새 ${NAME[key]} 문서`;
      if (lab.textContent !== nl) { lab.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150 * k }); lab.textContent = nl; }
      setTimeout(() => {
        cards.forEach((x) => { x.getAnimations().forEach((a) => a.cancel()); x.classList.toggle('gone', !keep.includes(x)); });
        emp.classList.toggle('on', keep.length === 0);
        keep.forEach((x, i) => x.animate(R ? [{ opacity: 0 }, { opacity: 1 }] : [{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }],
          { duration: R ? 150 : 300 * k, delay: R ? 0 : Math.min(i, 5) * 30 * k, easing: EZ.emd, fill: 'backwards' }));
        if (keep.length === 0) emp.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150 * k });
      }, R ? 0 : 150 * k);
      bar(f, R ? 150 : (150 + 300 + 30 * Math.min(keep.length - 1, 5)) * k);
    };
    chips.forEach((c) => c.addEventListener('click', () => pick(c.dataset.ch)));
    $(f, '[data-chdemo]').addEventListener('click', () => { const k = slow(f); ['person', 'nation', 'place', 'all'].forEach((x, i) => setTimeout(() => pick(x), (i * 900 + 100) * k)); });
    new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); setTimeout(() => pick('person'), 500); } }, { threshold: .5 }).observe(f);
  });

  // ═════ ⑨ 끌어 순서 바꾸기 ═════
  document.querySelectorAll('[data-vbm="drag"]').forEach((f) => {
    const box = $(f, '.vb-m-arr'), rows = $$(f, '.vb-m-ar'), ph = $(f, '.vb-m-ph'), endc = $(f, '.vb-m-endc');
    const H = 57, G = 6, S = H + G; let order = rows.map((_, i) => i), drag = null;
    const lay = () => {
      const from = drag ? order.indexOf(drag.i) : -1;
      let to = from; if (drag) to = cl(Math.round((from * S + drag.dy) / S), 0, order.length - 1);
      const seq = order.filter((i) => !drag || i !== drag.i); if (drag) seq.splice(to, 0, drag.i);
      rows.forEach((r) => { const i = +r.dataset.i; if (drag && i === drag.i) { r.style.transform = `translateY(${from * S + drag.dy}px) scale(1.02)`; return; }
        r.style.transform = `translateY(${seq.indexOf(i) * S}px)`; });
      ph.style.transform = `translateY(${to * S}px)`; ph.style.opacity = drag ? 1 : 0;
      endc.style.top = (order.length * S) + 'px';
      return seq;
    };
    lay();
    const lift = (r) => { r.classList.add('up'); if (!rmOn(f)) r.animate([{ transform: r.style.transform.replace(' scale(1.02)', ''), boxShadow: '0 0 0 rgba(0,0,0,0)' }, { transform: r.style.transform, boxShadow: '0 12px 24px rgba(0,0,0,.55)' }], { duration: 150 * slow(f), easing: EZ.std }); };
    const drop = () => { if (!drag) return; const seq = lay(), r = rows[drag.i]; order = seq; drag = null; r.classList.remove('up'); r.classList.add('land');
      r.style.transitionDuration = rmOn(f) ? '0ms' : (150 * slow(f)) + 'ms'; lay(); setTimeout(() => { r.classList.remove('land'); r.style.transitionDuration = ''; }, 200 * slow(f));
      rows.forEach((x) => x.setAttribute('aria-label', x.querySelector('b').textContent + `, 4개 가운데 ${order.indexOf(+x.dataset.i) + 1}번째`)); };
    const setDur = () => rows.forEach((r) => { if (!r.classList.contains('up') && !r.classList.contains('land')) r.style.transitionDuration = rmOn(f) ? '0ms' : (160 * slow(f)) + 'ms'; });
    rows.forEach((r) => {
      const g = r.querySelector('[data-grip]');
      g.addEventListener('pointerdown', (e) => { e.preventDefault(); g.setPointerCapture(e.pointerId); setDur(); drag = { i: +r.dataset.i, y0: e.clientY, dy: 0 }; lay(); lift(r); });
      g.addEventListener('pointermove', (e) => { if (!drag || drag.i !== +r.dataset.i) return; const sc = box.getBoundingClientRect().height / box.offsetHeight || 1; drag.dy = (e.clientY - drag.y0) / sc; lay(); });
      g.addEventListener('pointerup', drop); g.addEventListener('pointercancel', drop);
    });
    const auto = () => { setDur(); const k = slow(f), i = order[2], r = rows[i]; drag = { i, dy: 0 }; lay(); lift(r);
      const t0 = performance.now(), D = 900 * k, tgt = -2 * S;
      const step = (now) => { if (!drag) return; const p = cl((now - t0 - 200 * k) / D); drag.dy = tgt * (p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2); lay();
        if (p < 1) requestAnimationFrame(step); else setTimeout(drop, 250 * k); };
      requestAnimationFrame(step); bar(f, 200 * k + D + 250 * k + 150 * k); };
    $(f, '[data-drdemo]').addEventListener('click', auto);
    $(f, '[data-drreset]').addEventListener('click', () => { order = rows.map((_, i) => i); drag = null; setDur(); lay(); });
    new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); setTimeout(auto, 600); } }, { threshold: .5 }).observe(f);
  });

  // ═════ ③ 효과 — 지금 앱 셰이더(LQ2 · GLX)에 진행값을 넘긴다. 재생할 때 찾는다(묶음 스크립트가 뒤에 실린다) ═════
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.vb-m-kick-none', null); };
  const lqAt = (cv, t) => { const v = viewOf(cv); if (!v) return false; v.freeze = t; v.an = {}; v.dirty = true; kick(); return true; };
  const hexOf = (c) => { const m = (c || '').match(/[\d.]+/g); if (!m) return '#111111'; return '#' + m.slice(0, 3).map((v) => (+v | 0).toString(16).padStart(2, '0')).join(''); };
  const drawSeal = (cv, t, b) => {
    if (typeof GLX === 'undefined' || !GLX || GLX.lost) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return true;
    const d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(MARKL), uMet: .06, uPaper: GLX.lin('#111111'), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); cv.classList.add('on'); return true;
  };
  const RAF = new WeakMap();
  const go = (f, ms, fn, done) => { cancelAnimationFrame(RAF.get(f)); const k = slow(f), D = ms * k, t0 = performance.now(); bar(f, D);
    const tick = (now) => { const p = cl((now - t0) / D); fn(p, p * ms); if (p < 1) RAF.set(f, requestAnimationFrame(tick)); else if (done) done(); }; RAF.set(f, requestAnimationFrame(tick)); };
  const say = (f, t) => { const el = $(f, '.vb-m-say'); if (el) el.textContent = t; };
  const fade = (el, ms = 150) => el && el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: ms, easing: 'linear' });
  const VX = {};

  // Ⓐ 사무소 — 보기 바꿈(data-flip) · 열기(hmopen)
  VX.home = {
    st: (f) => $(f, '.lqst.hm6'),
    flip(f, to) { const h = VX.home.st(f), cc = $(h, 'canvas.cardcv'); const a = +(h.dataset.flip || 0), ms = to ? 1000 : 800;
      const set = (x) => { h.dataset.flip = x.toFixed(3); cc.style.display = x <= .001 ? 'none' : 'block'; cc.style.opacity = sg(x, .66, .92).toFixed(3); };
      if (rmOn(f)) { set(to); fade(h); say(f, '동작 줄이기 — 바로 바뀜'); return; }
      say(f, `${to ? '모래시계 → 현상 액자' : '현상 액자 → 모래시계'} ${ms}ms`); go(f, ms * Math.max(.3, Math.abs(to - a)), (p) => set(a + (to - a) * p)); },
    tr(f, back) { const cv = $(f, '.lqt[data-tr=hmopen] > canvas.lqo'), ms = back ? 1500 : 1800;
      if (rmOn(f)) { lqAt(cv, back ? 0 : 1); const B = $(f, '.lqt .trB'); B.style.clipPath = back ? '' : 'none'; fade(back ? $(f, '.lqt .trA') : B); say(f, '동작 줄이기 — 150ms 교차 페이드'); return; }
      say(f, back ? '개요 → 사무소 1500ms(같은 길 거꾸로)' : '열기 1800ms — 녹기 · 퍼짐 · 밀려 올라감');
      go(f, ms, (p) => { if (!lqAt(cv, back ? 1 - p : p)) $(f, '.lqt .trB').style.clipPath = (back ? 1 - p : p) > .7 ? 'none' : ''; }); },
    run(f, a) { if (a === 'toFr') VX.home.flip(f, 1); if (a === 'toHg') VX.home.flip(f, 0); if (a === 'open') VX.home.tr(f, false); if (a === 'close') VX.home.tr(f, true); },
    init(f) { const h = VX.home.st(f), cc = $(h, 'canvas.cardcv'); cc.style.display = 'block'; cc.style.opacity = '1'; },
  };

  // Ⓑ 저장 물결
  VX.save = {
    run(f) { const cv = $(f, '.lqm6[data-mo=save] canvas.lqo');
      if (rmOn(f)) { say(f, '동작 줄이기 — 「저장됨」 글자만'); return; }
      say(f, '저장 900ms'); go(f, 900, (p) => lqAt(cv, p)); },
    init(f) { lqAt($(f, '.lqm6[data-mo=save] canvas.lqo'), 1); },
  };

  // Ⓒ 기밀 서고 — 봉인 → 검은 태양
  VX.vault = {
    seal: (f) => $(f, 'canvas.vb-m-seal'),
    sun(f, t) { const cv = $(f, '.lqt.tr-sun > canvas.lqo'); if (!lqAt(cv, t)) $(f, '.lqt.tr-sun .trB').style.clipPath = t > .5 ? 'none' : ''; },
    run(f, a) { const R = rmOn(f);
      if (a === 'open') { if (R) { drawSeal(VX.vault.seal(f), 1, 1); VX.vault.sun(f, 1); fade($(f, '.lqt .trB')); say(f, '동작 줄이기 — 끝 그림 · 150ms'); return; }
        say(f, '열기 — 봉인 1100 → 검은 태양 900'); go(f, 2000, (p, ms) => { drawSeal(VX.vault.seal(f), 1, cl(ms / 1100)); VX.vault.sun(f, sg(ms, 1100, 2000)); }); }
      if (a === 'lock') { if (R) { VX.vault.sun(f, 0); drawSeal(VX.vault.seal(f), 1, 0); fade($(f, '.lqt .trA')); say(f, '동작 줄이기 — 끝 그림 · 150ms'); return; }
        say(f, '잠그기 — 문 닫힘 650 → 봉인 붓기 1500'); go(f, 2150, (p, ms) => { VX.vault.sun(f, 1 - sg(ms, 0, 650)); drawSeal(VX.vault.seal(f), ms < 650 ? 0 : sg(ms, 650, 2150), 0); }); } },
    init(f) { VX.vault.sun(f, 0); let n = 90; const tryS = () => { if (!drawSeal(VX.vault.seal(f), 1, 0) && n-- > 0) requestAnimationFrame(tryS); }; tryS(); },
  };

  // Ⓓ 사건 해결 — 금 리본(3D) + 해결
  VX.solve = {
    rib: (f) => viewOf($(f, '.st6 canvas')),
    run(f) { const band = $(f, '.vb-m-band'), sn = $(f, '.vb-m-toast'), cv = $(f, '.lqm6[data-mo=solve] canvas.lqo');
      sn.getAnimations().forEach((a) => a.cancel());
      if (rmOn(f)) { band.style.opacity = 0; sn.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150, fill: 'forwards' }); say(f, '동작 줄이기 — 띠 없이 알림만'); return; }
      say(f, '보관 — 띠 2150ms(리본 1800 + 사라짐 350)');
      sn.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { delay: 200 * slow(f), duration: 300 * slow(f), easing: EZ.emd, fill: 'both' });
      go(f, 2150, (p, ms) => { band.style.opacity = (sg(ms, 0, 120) * (1 - sg(ms, 1800, 2150) ** 2)).toFixed(3);
        const v = VX.solve.rib(f); if (v) { v.still = p >= 1; v.an = { m: { t0: performance.now() - Math.min(ms, 1800) * slow(f), dur: 1800 * slow(f) } }; v.dirty = true; kick(); }
        lqAt(cv, sg(ms, 0, 900)); }, () => { const v = VX.solve.rib(f); if (v) v.still = true; }); },
    init(f) { const v = VX.solve.rib(f); if (v) v.still = true; },
  };

  // Ⓔ 연결 은 줄 → 관계 연결 시트
  VX.link = {
    run(f) { const cv = $(f, '.lqm6[data-mo=link] canvas.lqo'), sh = $(f, '.vb-m-sheet'), g = $(f, '.vb-m-lg'), k = slow(f);
      sh.getAnimations().forEach((a) => a.cancel()); g.style.opacity = 1;
      if (rmOn(f)) { lqAt(cv, 1); g.style.opacity = 0; sh.animate([{ transform: 'translateY(0)', opacity: 0 }, { transform: 'translateY(0)', opacity: 1 }], { duration: 150, fill: 'forwards' }); say(f, '동작 줄이기 — 시트 바로'); return; }
      say(f, '연결 900ms → 관계 연결 시트');
      g.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 150 * k, fill: 'forwards' });
      sh.animate([{ transform: 'translateY(105%)' }, { transform: 'translateY(0)' }], { delay: 900 * k, duration: 300 * k, easing: EZ.emd, fill: 'both' });
      go(f, 1200, (p, ms) => lqAt(cv, sg(ms, 0, 900))); },
    init(f) { lqAt($(f, '.lqm6[data-mo=link] canvas.lqo'), 0); },
  };

  const vxRun = (f, a) => { const X = VX[f.dataset.vbx]; if (X) X.run(f, a); };
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-vbx-run]'); if (b) { vxRun(b.closest('[data-vbx]'), b.dataset.vbxRun); return; }
    const g = e.target.closest('[data-vbx-go]'); if (g) { const f = g.closest('[data-vbx]'); if (f) { e.preventDefault(); vxRun(f, g.dataset.vbxGo); } }
  });
  const initVX = () => document.querySelectorAll('figure[data-vbx]').forEach((f) => { try { VX[f.dataset.vbx].init(f); } catch (err) { console.warn('vb-m init', err); } });
  // 묶음 스크립트(LQ2)가 뜬 뒤에 시작 상태를 넣는다
  const wait = (n = 120) => { if (L() || n <= 0) { initVX(); setTimeout(initVX, 400); return; } requestAnimationFrame(() => wait(n - 1)); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => wait()); else wait();
})();
"""


# ═════════════════════════ 구역 ═════════════════════════
_SP = [splash_phone(), splash_phone(light=True), splash_rm_phone()]
_MV = [m_sheet(), m_dialog(), m_toast(), m_push(), m_pick(), m_archive(), m_chips(), m_morph(), m_drag(), m_next()]
_VX = [v_home(), v_save(), v_vault(), v_solve(), v_link()]

MOTION_NOTES = ("<h3>모션 토큰 — 변형 B</h3>" + tokens_table()
                + '<div class="vb-m-ref"><p>모든 길이는 지금 앱 <code>CvMotion</code> 사다리(150 · 300 · 450, 순간 900)와 앱 고유 값(뒤로 200 · 비켜서기 160)에서만 고른다 — 새 길이를 만들지 않았다. '
                  '성격은 「종이」 하나: <b>올라옴(rise)</b> · <b>펴짐(unfold)</b> · <b>내려감(sink)</b>. 들어올 때 강조 감속, 나갈 때 강조 가속(나가는 쪽이 짧다). '
                  '곡선 칸에 마우스를 올리면 점이 그 곡선으로 움직인다(길이는 보기 쉽게 2배).</p>'
                  '<p><b>참고안.</b> 게임 편지 — 봉투에서 아이보리 편지지가 위로 쓱 올라옴(sp-gap-fill-browser 1.15, 테스트판) · 신문 한 면(1.16) · 기록 창 「밝은 종이 몸 + 짙은 머리 띠」(1.4) · 확인 창 붓질 띠(1.5). '
                  'M3 컨테이너 변형(⑧) · 공유 축 전환은 Material 3 모션 가이드의 패턴 이름만 빌렸다. 늘 도는 장식 움직임은 하나도 없다 — 모두 누른 순간에만.</p></div>')

VX_NOTES = ('<div class="vb-m-ref"><h3>효과 — 변형 B에서 무엇이 바뀌고 무엇이 그대로인가</h3><ul>'
            '<li><b>셰이더 · 길이 · 켜지는 곳은 모두 앱 그대로.</b> 위 다섯 칸은 탐정 모션 시안 WebGL 원본(앱 core/effects AGSL의 원본)을 이 페이지에 띄워 진행값만 넘긴다.</li>'
            '<li><b>바뀌는 것은 효과의 바탕뿐</b> — 효과가 먹 위에서 돌면(무대 · 위 막대 · 봉인 · 보드) 지금 앱 어둡게와 똑같다. 아이보리 종이는 효과 둘레(문서 · 목록 · 노드 카드 · 시트)에만 있다.</li>'
            '<li><b>주의 — 금 리본 띠(Ⓓ).</b> CaseSolvedBand는 불투명 먹 220dp 띠라 아이보리 문서를 가로지른다. 앱 효과를 그대로 두면 이렇게 보인다. 고칠 길은 둘(정해 주실 것): ① 그대로(종결 순간 한 번이라 대비가 오히려 「사건이 닫힘」을 알림) ② 띠 바탕을 종이 색으로(셰이더 uBg만 바꿈 · 금 리본이 밝은 바탕에서 덜 보임).</li>'
            '<li><b>성능.</b> 실측은 커버 화면 홈 무대 하나뿐(0.67 px/dp → 60fps, 1.34 → 약 40, 2.0 → 19 — StageLadder.kt). 펼친 화면 · 120Hz · 2D 전환 셰이더는 잰 적 없다. 앱은 평소 무대 60fps 상한, 효과가 도는 동안만 120Hz를 요청한다(EffectsPacing). 변형 B는 효과를 늘리지 않아 비용이 같다 — 종이 올라옴 · 펴짐은 모두 계층 변환(비용 A).</li>'
            '<li><b>동작 줄이기</b>는 효과마다 앱의 대체를 그대로: 순간 = 끝 그림 150ms, 전환 = 150ms 교차 페이드, 봉인 = 끝 그림, 리본 = 띠 없이 알림만, 무대 = 정지 그림.</li></ul></div>'
            + RIB_GUARD)

SECTIONS = [
    {"id": "vb-splash", "nav": "스플래시", "title": "스플래시 — 먹 위로 아이보리 종이 한 장",
     "lede": "앱을 켜면 시스템 스플래시(먹 · 아이콘 없음)와 같은 0프레임에서 아이보리 종이가 올라오고, 명조 「Civilight」 밑에 깃펜 획이 한 번 그어진 뒤 사무소로 이어진다. 지금 앱의 액체 은 스플래시를 바꾸는 안이라 (새 효과). 합 1650ms · 강제 재생 · 동작 줄이기면 장면 없이.",
     "items": _SP, "notes": SPLASH_NOTES},
    {"id": "vb-motion", "nav": "모션", "title": "모션 — 종이가 올라오고 펴짐",
     "lede": "변형 B의 움직임 성격은 하나: 읽는 것(아이보리 종이)은 아래에서 올라와 펴지고, 닫히면 내려간다. 화면 구성 · 글 · 누르는 순서는 지금 앱 그대로, 길이는 앱 CvMotion 사다리 그대로. 칸마다 휴대폰 안을 직접 누르거나 아래 단추로 다시 재생, 「동작 줄이기로 보기」로 대체를 확인한다.",
     "items": _MV, "notes": MOTION_NOTES},
    {"id": "vb-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과를 먹 + 아이보리로 다시 그림",
     "lede": "앱에 이미 있는 효과 일곱(모래시계 무대 · 현상 액자 · 녹는 전환 · 저장 물결 · 밀랍 봉인 · 금 리본 · 연결 은 줄)을 변형 B의 화면 위에 실제로 돌린다. 효과는 바꾸지 않고 그 자리에 그대로 — 둘레만 변형 B.",
     "items": _VX,
     "notes": VX_NOTES + REVIEW_HTML + "<script>" + JS.replace("__TR__", json.dumps(TR, ensure_ascii=False)).replace("__MARKL__", json.dumps(_MARKL)) + "</script>"},
]
