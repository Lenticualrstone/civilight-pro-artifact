"""시스템 화면 — 앱 설정 · 화면 효과 · 용어 · 말투 · 확인 창 · 토스트 · 빈 화면 · 로딩 · 찾기 · 시작 장면.

범위 근거: docs/00-scope.md 「설정 > 화면 효과」 · 「설정 > 테마」(앱 아이콘 · 시작 장면 「먹 한 방울」) · 「용어 · 말투」 · 1절 「찾기(이름 · 본문)」.
참고 조사: research/sp-launch-ui-screens.md 1 · 6 · 14 · 15 · 16 · 20절, research/bioshock-and-victorian-game-ui.md 16절,
research/kindred-aesthetic-ui-survey.md 4절(Q8 · Q10 · S8), research/sp-motion-vfx.md 0절, research/mind-palace-evidence-board-ui.md 7.7절.
문구는 지금 앱의 설정 · 확인 창 문구(탐정 용어 · 조수체 = 처음 값)를 그대로 옮겼다.
"""
from base import phone, wide, ic, star4, rule, medal, pips, astrolabe, hourglass, jar, quill, links, use

PREFIX = "sy-"

# 기본 앱 아이콘 「한 색 펜촉 불꽃」 — design/features/gen/icon_more.py NIB_FLAME과 같은 모양(108 격자, 보이는 칸 18–90)
NIB_FLAME = ("M54 86L40.5 63.5C39 56.5 41.5 49.5 46 43.5C47.5 49 50 51.5 52 52.5C50.5 41.5 52 31.5 57 22"
             "C62.5 32 69.5 40.5 68.5 53.5C68 57.5 67.5 60.5 67.5 63.5Z")


def nib(s=20, fg="var(--ac)", bg="color-mix(in srgb,var(--sb) 16%,var(--bg))", tile=True, cls=""):
    """기본 앱 아이콘. tile=True면 둥근 네모 바탕까지."""
    rect = f'<rect x="18" y="18" width="72" height="72" rx="18" fill="{bg}"/>' if tile else ""
    hole = bg if tile else "var(--bg)"
    return (f'<svg class="{cls}" width="{s}" height="{s}" viewBox="18 18 72 72" aria-hidden="true">{rect}'
            f'<path d="{NIB_FLAME}" fill="{fg}"/><circle cx="54" cy="69" r="3" fill="{hole}"/>'
            f'<rect x="52.6" y="69" width="2.8" height="17" fill="{hole}"/></svg>')


CSS = """
.sy-l .row{min-height:40px;padding:3px 0}
.sy-l .row .ri{width:26px;height:26px}
.sy-g{margin:14px 0 0;display:block}
.sy-g:first-child{margin-top:4px}
.sy-v{font-size:11px;color:var(--ink2);white-space:nowrap;display:flex;align-items:center;gap:6px}
.sy-chev{color:var(--ink2);display:grid;place-items:center}
.sy-seg{height:26px;font-size:10.5px;flex:none}
.sy-seg>*{padding:0 8px}
.sy-sw{width:34px;height:20px;border-radius:10px;box-shadow:inset 0 0 0 1px var(--ln);position:relative;flex:none}
.sy-sw::after{content:"";position:absolute;left:3px;top:3px;width:14px;height:14px;border-radius:50%;background:var(--ink2)}
.sy-sw.on{background:var(--ink);box-shadow:none}
.sy-sw.on::after{left:17px;background:var(--bg)}
.sy-rd{width:17px;height:17px;border-radius:50%;box-shadow:inset 0 0 0 1.4px var(--ink2);flex:none;position:relative}
.sy-rd.on{box-shadow:inset 0 0 0 1.4px var(--ink)}
.sy-rd.on::after{content:"";position:absolute;inset:4px;border-radius:50%;background:var(--ac)}
.sy-dis{opacity:.55}
.sy-ft{font-size:10.5px;color:var(--ink2);line-height:1.5;margin-top:10px}

/* 앱 설정 · 위쪽 탭 아이콘 줄 */
.sy-tabs{flex:none;display:flex;align-items:flex-start;justify-content:space-between;padding:2px 12px 0;position:relative}
.sy-tab{display:flex;flex-direction:column;align-items:center;gap:3px;width:50px;font-size:9.5px;color:var(--ink2)}
.sy-tab i{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:var(--ink2);font-style:normal}
.sy-tab.on{color:var(--ink);font-weight:500}
.sy-tab.on i{color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
.sy-tabn{flex:none;display:flex;align-items:center;gap:8px;padding:6px 16px 8px;font-size:10px;color:var(--ink2)}
.sy-tabn .f1{height:1px;background:var(--hl)}
.sy-th{display:flex;gap:8px;margin:6px 0 2px}
.sy-thc{flex:1;display:flex;flex-direction:column;gap:5px;font-size:10.5px;align-items:center}
.sy-thc .sw{width:100%;height:62px;border-radius:6px;box-shadow:inset 0 0 0 1px var(--hl);overflow:hidden;display:flex;flex-direction:column}
.sy-thc .sw b{height:16px;display:block}
.sy-thc .sw span{flex:1;display:flex;gap:4px;align-items:center;padding:0 7px}
.sy-thc .sw span i{height:3px;border-radius:2px;flex:1;display:block}
.sy-thc .sw span em{width:6px;height:6px;border-radius:50%;display:block}
.sy-thc.on b.nm{font-weight:600}
.sy-thc .nm{font-weight:400;white-space:nowrap}

/* 앱 설정 · 황동 진열장 그룹 머리 */
.sy-hd{padding:6px 2px 6px}
.sy-hd .h1{font-size:28px}
.sy-case{display:flex;align-items:center;gap:8px;height:30px;margin:14px -4px 2px;padding:0 8px;
 border-top:1px solid color-mix(in srgb,var(--mk) 70%,transparent);border-bottom:.5px solid color-mix(in srgb,var(--mk) 70%,transparent);
 background:color-mix(in srgb,var(--mk) 7%,transparent)}
.sy-case .h2{font-size:14.5px}
.sy-case .f1{height:1px;background:linear-gradient(90deg,color-mix(in srgb,var(--mk) 50%,transparent),transparent)}
body[data-lv="1"] .sy-case{border:0;background:none;height:22px;margin-top:12px}
.sy-tile{width:28px;height:28px;flex:none;display:grid;place-items:center;color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln);border-radius:3px}
.sy-arch{color:var(--mk);flex:none}

/* 화면 효과 · 테마 안 장식 세기 */
.sy-opt{display:flex;gap:10px;align-items:flex-start;padding:7px 0;border-bottom:1px solid var(--hl)}
.sy-opt .rt{flex:1;min-width:0}
.sy-opt .rt b{display:block;font-weight:500;font-size:12.5px}
.sy-opt .rt span{display:block;font-size:10.5px;color:var(--ink2)}
.sy-opt .sy-rd{margin-top:2px}
.sy-ln{display:flex;align-items:center;gap:8px;min-height:38px;border-bottom:1px solid var(--hl)}
.sy-ln:last-child{border-bottom:0}
.sy-ln>b{font-weight:500;font-size:12.5px;flex:1;min-width:0}
.sy-ln>b small{display:block;font-weight:400;font-size:10px;color:var(--ink2)}
.sy-thr{display:flex;align-items:center;gap:10px;padding:9px 0;border-bottom:1px solid var(--hl)}
.sy-thr .sq{width:34px;height:34px;border-radius:7px;box-shadow:inset 0 0 0 1px var(--hl);overflow:hidden;display:grid;grid-template-rows:1fr 1fr;flex:none}
.sy-thr .rt{flex:1}
.sy-thr .rt b{display:block;font-weight:500;font-size:12.5px}
.sy-thr .rt span{display:block;font-size:10.5px;color:var(--ink2)}
.sy-sel{margin:8px -6px 6px;padding:10px 12px 12px;border-radius:10px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--ln)}
.sy-lvl{display:flex;gap:6px;margin-top:9px}
.sy-lvl>div{flex:1;border-radius:6px;padding:7px 6px 8px;box-shadow:inset 0 0 0 1px var(--hl);background:var(--bg);display:flex;flex-direction:column;gap:4px;min-height:78px}
.sy-lvl>div.on{box-shadow:inset 0 0 0 1.2px var(--ink)}
.sy-lvl .k{font-size:9px;color:var(--ink2);display:flex;align-items:center;gap:3px;height:12px}
.sy-lvl .bar1{height:4px;border-radius:2px;background:var(--ink);width:70%}
.sy-lvl .bar2{height:3px;border-radius:2px;background:var(--ln);width:90%}
.sy-lvl .rule{height:9px}
.sy-lvl .nm{font-size:10px;text-align:center;margin-top:auto}

/* 용어 · 말투 미리보기 */
.sy-pv{margin:4px 0 4px;padding:12px 14px;background:var(--sf);border-radius:4px;position:relative}
.sy-pvf{position:absolute;inset:4px;border:1px solid color-mix(in srgb,var(--mk) 60%,transparent);outline:.5px solid color-mix(in srgb,var(--mk) 45%,transparent);outline-offset:2px;pointer-events:none}
.sy-pv .ln{display:flex;gap:6px;flex-wrap:wrap;font-size:11.5px;margin:3px 0}
.sy-pv .ln span{white-space:nowrap}
.sy-pv .ln .k{color:var(--ink2);width:52px;flex:none;font-size:10.5px}
.sy-pv .say{font-family:var(--fsr);font-size:12px;margin-top:7px;padding-top:7px;border-top:1px solid var(--hl)}
.sy-chg{box-shadow:inset 0 -1.5px 0 color-mix(in srgb,var(--ac) 55%,transparent)}

/* 확인 창 */
.sy-bgdim{filter:saturate(.7)}
.sy-dlg{padding:18px 20px 12px}
.sy-dlg .tt,.sy-gbl .tt,.sy-dlg p,.sy-gbl p,.sy-emp,.sy-t1,.sy-t3{word-break:keep-all}
.sy-first{font-style:normal;font-weight:400;font-size:10px;color:var(--mt);margin-left:6px}
.sy-dlg .tt{font-family:var(--fsr);font-size:15.5px;font-weight:600;line-height:1.4}
.sy-dlg p{font-size:12px;color:var(--ink2);margin-top:8px;line-height:1.55}
.sy-dlg .bt{display:flex;justify-content:flex-end;gap:4px;margin-top:14px}
.sy-dlg.c{text-align:center}
.sy-dlg.c p{text-align:left}
.sy-dlg .st{display:flex;justify-content:center;margin-bottom:6px}
.sy-dlg .rule{margin:8px 0 2px}
.sy-gbl{position:absolute;left:22px;right:22px;top:50%;transform:translateY(-50%);z-index:8;filter:drop-shadow(0 14px 22px rgba(0,0,0,.28))}
.sy-gbl .in{background:var(--sf);padding:30px 20px 12px;clip-path:polygon(0 20px,50% 0,100% 20px,100% 100%,0 100%)}
.sy-gbl .apex{position:absolute;z-index:2;left:50%;top:7px;transform:translateX(-50%)}
.sy-gbl .tt{font-family:var(--fsr);font-size:15px;font-weight:600;text-align:center;line-height:1.4}
.sy-gbl p{font-size:12px;color:var(--ink2);margin-top:8px;line-height:1.55}
.sy-gbl .nt{margin-top:10px;padding:7px 10px;font-size:11px;line-height:1.5;color:var(--ink);background:var(--sf2);border-radius:3px}
.sy-gbl .bt{display:flex;justify-content:flex-end;gap:4px;margin-top:14px}
.sy-crt{color:var(--cr)!important;font-weight:600}
.sy-icg{display:grid;grid-template-columns:repeat(4,1fr);gap:14px 10px;padding:10px 4px}
.sy-icg>div{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:9px;color:var(--ink2);text-align:center;line-height:1.25}
.sy-icg>div.on svg{outline:1.5px solid var(--ink);outline-offset:2px;border-radius:12px}

/* 토스트 */
.sy-t1{position:absolute;left:22px;right:22px;top:72px;height:78px;justify-content:center;box-shadow:0 10px 18px -14px rgba(0,0,0,.35);z-index:9;display:flex;flex-direction:column;align-items:center;text-align:center;padding:9px 6px 8px;
 background:var(--bg)}
.sy-t1 .hl{position:absolute;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--ink2) 25%,var(--ink2) 75%,transparent);opacity:.7}
.sy-t1 .hl.a{top:0}.sy-t1 .hl.b{bottom:0}
.sy-t1 .dm{position:absolute;top:-4px;left:50%;width:7px;height:7px;transform:translateX(-50%) rotate(45deg);background:var(--mk)}
.sy-t1 b{font-weight:500;font-size:12.5px}
.sy-t1 span{font-size:10.5px;color:var(--ink2)}
.sy-t2{position:absolute;left:14px;right:14px;bottom:70px;z-index:9;display:flex;align-items:center;gap:10px;padding:10px 14px 11px;
 background:var(--pp);color:var(--ppi);box-shadow:0 8px 16px -10px rgba(0,0,0,.7)}
.sy-t2 .tx{flex:1;font-family:var(--fsr);font-size:12.5px}
.sy-t2 .tx small{display:block;font-family:var(--fs);font-size:10px;opacity:.75}
.sy-t2 .ac2{font-size:12px;font-weight:600;padding:0 4px;color:var(--ppi);text-decoration:underline;text-underline-offset:3px}
.sy-t2 .rv{width:1px;align-self:stretch;background:color-mix(in srgb,var(--ppi) 25%,transparent)}
.sy-t3{position:absolute;right:0;top:104px;z-index:9;width:236px;padding:12px 16px 12px 46px;text-align:right;
 background:linear-gradient(270deg,color-mix(in srgb,var(--bg) 96%,transparent) 55%,transparent)}
.sy-t3 .tt{font-family:var(--fsr);font-size:19px;font-weight:500;line-height:1.25}
.sy-t3 .rule{margin:4px 0 4px auto;width:150px}
.sy-t3 .s{font-size:10.5px;color:var(--ink2)}
.sy-t3 .s b{color:var(--ink);font-weight:500}

/* 원고 · 판 배경 조각 */
.sy-ms{padding:6px 16px 0}
.sy-ms .ln{display:flex;align-items:center;gap:6px;margin-bottom:2px}
.sy-ms p{font-size:12.5px;line-height:1.55;margin-bottom:12px}
.sy-nb{position:absolute;inset:0;overflow:hidden}
.sy-nc{position:absolute;width:114px;font-size:10.5px;line-height:1.35;z-index:2}
.sy-nc b{display:block;font-family:var(--fsr);font-size:12px;font-weight:600}
.sy-nc .k{font-size:9px;color:color-mix(in srgb,var(--ppi) 60%,transparent);letter-spacing:.1em}
.sy-nc.hot{outline:1.2px solid var(--ac);outline-offset:3px}

/* 빈 화면 */
.sy-emp{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 34px;gap:8px}
.sy-emp b{font-family:var(--fsr);font-size:14.5px;font-weight:500}
.sy-emp span{font-size:11px;color:var(--ink2);line-height:1.55}
.sy-emp .rule{width:120px;margin:2px 0}
.sy-spot{position:absolute;left:50%;top:-10px;width:300px;height:430px;transform:translateX(-50%);
 clip-path:polygon(43% 0,57% 0,92% 100%,8% 100%);
 background:linear-gradient(180deg,color-mix(in srgb,var(--ink) 11%,transparent),color-mix(in srgb,var(--ink) 4%,transparent) 80%,transparent)}
.sy-floor{position:absolute;left:50%;top:356px;width:210px;height:46px;transform:translateX(-50%);border-radius:50%;
 background:radial-gradient(closest-side,color-mix(in srgb,var(--ink) 13%,transparent),transparent)}
.sy-ped{position:absolute;left:50%;top:268px;transform:translateX(-50%);width:92px;height:110px;border:1px dashed var(--ln);border-radius:3px;
 display:grid;place-items:center;color:var(--ink2)}
.sy-pill{display:inline-flex;align-items:center;gap:7px;font-size:11px;color:var(--ink)}
.sy-pill .n{min-width:30px;height:20px;padding:0 8px;border-radius:10px;box-shadow:inset 0 0 0 1px var(--ln);display:grid;place-items:center;font-family:var(--fl);font-size:12px}

/* 로딩 */
.sy-ld{position:absolute;inset:24px 0 0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center;padding:0 30px}
.sy-ld .cap{letter-spacing:.2em}
.sy-ld .nm{font-family:var(--fd);font-size:22px;line-height:1.2}
.sy-ld .s{font-size:11px;color:var(--ink2)}
.sy-ldl{width:90px;height:1px;background:var(--hl);position:relative;overflow:hidden}
.sy-ldl::after{content:"";position:absolute;left:30%;width:30%;top:0;bottom:0;background:var(--ink)}
.sy-astro{position:relative;width:210px;height:210px;color:var(--mk)}
.sy-astro .hand-m{transform:rotate(132deg);transform-origin:105px 105px}
.sy-astro .hand-h{transform:rotate(-38deg);transform-origin:105px 105px}
.sy-astro .num{position:absolute;font-size:12px;color:var(--ink2)}

/* 찾기 · 관찰 모드 */
.sy-q{flex:none;display:flex;align-items:center;gap:8px;margin:2px 12px 8px;height:40px;padding:0 6px 0 12px;border-radius:20px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--ink)}
.sy-q .f1{font-size:13px;display:flex;align-items:center}
.sy-q .cur{width:1.5px;height:16px;background:var(--ac);margin-left:1px}
.sy-grid{position:absolute;inset:0;z-index:0;opacity:.35;
 background:repeating-linear-gradient(0deg,var(--hl) 0 1px,transparent 1px 22px),repeating-linear-gradient(90deg,var(--hl) 0 1px,transparent 1px 22px)}
.sy-off{color:color-mix(in srgb,var(--ink) 68%,var(--bg))!important}
.sy-off .ri,.sy-off span,.sy-off .rm{color:inherit!important}
.sy-mx{display:inline!important;background:color-mix(in srgb,var(--ac) 12%,transparent);box-shadow:inset 0 -1.5px 0 var(--ac);padding:0 1px}
.sy-hit{display:block;font-size:11px;color:var(--ink);margin:-2px 0 6px 44px;line-height:1.5}
.sy-cnt{font-size:10.5px;color:var(--ink2);white-space:nowrap}
.sy-arc{position:absolute;left:0;right:0;bottom:0;height:150px;color:var(--ink2);opacity:.24;z-index:0;pointer-events:none}
.sy-rs{position:relative;z-index:1}
.sy-rs .grp{display:flex;align-items:center;gap:8px;margin:12px 0 4px}
.sy-rs .grp .f1{height:1px;background:var(--hl)}
.sy-res{padding:7px 0 8px;border-bottom:1px solid var(--hl)}
.sy-res .k{font-size:10px;color:var(--ink2);display:flex;gap:6px;align-items:center}
.sy-res b{font-weight:500;font-size:12.8px;display:block}
.sy-res p{font-size:11.5px;color:var(--ink2);line-height:1.5;margin-top:1px}
.sy-res p em{font-style:normal;color:var(--ink)}

/* 시작 장면 · 펼친 화면 */
.sy-wh{flex:none;display:flex;align-items:baseline;gap:12px;padding:18px 24px 10px}
.sy-wh .h2{font-size:20px}
.sy-fr{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;padding:4px 24px 0}
.sy-cell{height:268px;border-radius:16px;position:relative;overflow:hidden;background:var(--bg);box-shadow:inset 0 0 0 1px var(--ln);display:grid;place-items:center}
.sy-cell>svg{display:block}
.sy-cc{display:flex;flex-direction:column;gap:2px;padding:8px 2px 0;font-size:11px;line-height:1.4}
.sy-cc .num{color:var(--mk);font-size:13px}
.sy-cc span{color:var(--ink2)}
.sy-wf{flex:none;margin-top:auto;padding:0 24px 16px;font-size:11px;color:var(--ink2);display:flex;gap:14px;flex-wrap:wrap}
.sy-wf b{color:var(--ink);font-weight:500}
.sy-cellb{background:#111735;box-shadow:inset 0 0 0 1px #5B5033}
"""


# ───────── 작은 조각 ─────────
def bar(title, left="back", right=(), fd=False):
    l = f'<span class="ib">{ic(left)}</span>' if left else '<span style="width:8px"></span>'
    r = "".join(f'<span class="ib">{ic(x)}</span>' for x in right)
    return f'<div class="top">{l}<span class="t{" fd" if fd else ""}">{title}</span>{r}</div>'


def chev():
    return f'<span class="sy-chev">{ic("chevr", 16)}</span>'


def vrow(title, val="", icon=None, sub="", arrow=True, extra=""):
    ri = f'<span class="ri">{ic(icon, 18)}</span>' if icon else ""
    s = f"<span>{sub}</span>" if sub else ""
    v = f'<span class="sy-v">{val}</span>' if val else ""
    return f'<div class="row">{ri}<div class="rt"><b>{title}</b>{s}</div>{v}{extra}{chev() if arrow else ""}</div>'


def seg(opts, on=0, cls="sy-seg"):
    return f'<div class="seg {cls}">' + "".join(f'<span{" class=on" if i == on else ""}>{o}</span>' for i, o in enumerate(opts)) + "</div>"


def lnrow(title, ctrl, small=""):
    sm = f"<small>{small}</small>" if small else ""
    return f'<div class="sy-ln"><b>{title}{sm}</b>{ctrl}</div>'


def opt(title, sub, on=False, cls=""):
    return f'<div class="sy-opt {cls}"><span class="sy-rd{" on" if on else ""}"></span><div class="rt"><b>{title}</b><span>{sub}</span></div></div>'


def arch(s=14):
    """진열장 가운데 아치 문 — 그룹 머리 표식."""
    return (f'<svg class="sy-arch o2" width="{s}" height="{s}" viewBox="0 0 14 14" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".9">'
            '<path d="M2.5 13V6.5a4.5 4.5 0 0 1 9 0V13M1 13h12M7 2v11M2.5 8.5h9"/></svg>')


# ───────── 1. 앱 설정 ─────────
def settings_quiet():
    body = f"""
{bar("설정")}
<div class="body sy-l">
  <span class="capk sy-g">보기</span>
  <div class="list">
    <div class="row"><div class="rt"><b>밝기</b></div>{seg(["시스템", "라이트", "다크"], 0)}</div>
    {vrow("테마", "탐정")}
    {vrow("글꼴", "명조")}
    {vrow("앱 아이콘", nib(20) + "한 색 펜촉 불꽃")}
  </div>
  <span class="capk sy-g">움직임 · 말</span>
  <div class="list">
    {vrow("화면 효과", "어둡게만 · 큰 연출 켬")}
    {vrow("용어 · 말투", "탐정 · 조수체")}
  </div>
  <span class="capk sy-g">연결</span>
  <div class="list">{vrow("웹에 연결", "꺼짐")}</div>
  <span class="capk sy-g">정보</span>
  <div class="list">
    {vrow("버전", '<span class="num">0.5.0.0</span>', arrow=False)}
    {vrow("오픈소스 라이선스", sub="쓰고 있는 라이브러리와 각색한 자료")}
  </div>
</div>"""
    return phone(body, "ink", True, label="앱 설정 · 조용한 잉크 · 장식 0",
                 sub="블러드본처럼 수수한 한 목록(bioshock 16.2 「설정」). 그룹 머리는 작은 한글 라벨, 값은 오른쪽 회색 한 줄. 장식 단계 다이얼과 무관하게 같은 화면 — 지금 앱에 가장 가깝다.")


def settings_tabs():
    tabs = [("palette", "테마", True), ("motion", "화면 효과", False), ("term", "용어 · 말투", False), ("share", "웹에 연결", False), ("scroll", "정보", False)]
    th = "".join(f'<div class="sy-tab{" on" if on else ""}"><i>{ic(n, 18)}</i>{t}</div>' for n, t, on in tabs)
    cards = [("탐정", "#202020", "#fcfcfc", "#4B3AA6", "#76685A", True),
             ("시빌라이트 네이비", "#1B2A4A", "#F4F1EA", "#6F8BD8", "#B89A5E", False),
             ("은빛 궁전", "#111735", "#F2EBDC", "#C4B8F4", "#D6B676", False)]
    ch = ""
    for nm, a, b, c, d, on in cards:
        sw = (f'<div class="sw" style="background:{b}"><b style="background:{a}"></b>'
              f'<span><em style="background:{c}"></em><i style="background:{a};opacity:.75"></i></span>'
              f'<span><em style="background:{d}"></em><i style="background:{a};opacity:.3"></i></span></div>')
        if on:
            sw = f'<div class="cnr" style="width:100%">{sw}</div>'
        ch += f'<div class="sy-thc{" on" if on else ""}">{sw}<b class="nm">{nm}</b></div>'
    body = f"""
{bar("설정")}
<div class="sy-tabs">{th}</div>
<div class="sy-tabn"><span>‹</span><span class="f1"></span><span class="o2">{pips(5, 1)}</span><span class="f1"></span><span>›</span></div>
<div class="body sy-l">
  <div class="list">
    <div class="row"><div class="rt"><b>밝기</b></div>{seg(["시스템", "라이트", "다크"], 0)}</div>
  </div>
  <span class="capk sy-g">테마</span>
  <div class="sy-th">{ch}</div>
  <div class="fx ai jb" style="margin:4px 0 2px"><span class="btn tx sm" style="padding:0">{ic("folder", 15)} 파일에서 테마 불러오기</span></div>
  <div class="list">
    <div class="row"><div class="rt"><b>글꼴</b></div>{seg(["명조", "프리텐다드", "고딕"], 0)}</div>
    {vrow("앱 아이콘", nib(20) + "한 색 펜촉 불꽃")}
  </div>
</div>"""
    return phone(body, "ink", False, tag="(흐름 변경) 한 목록 → 위쪽 탭 다섯",
                 label="앱 설정 · 실버 팰리스 위쪽 탭 아이콘 줄",
                 sub="게임 설정의 위 탭 아이콘 한 줄(sp-launch 14 · 20절)을 Q/E 대신 좌우 쓸기로. 하위 화면으로 들어가던 테마 · 화면 효과 · 용어 · 말투가 탭 한 칸씩이 된다. 고른 테마만 금 꺾쇠, 탭 아래 마름모 점은 장식(o2).")


def settings_brass():
    def tile(n):
        return f'<span class="sy-tile">{ic(n, 16)}</span>'

    def brow(n, t, v="", arrow=True):
        return (f'<div class="row">{tile(n)}<div class="rt"><b>{t}</b></div>'
                f'{f"<span class=sy-v>{v}</span>" if v else ""}{chev() if arrow else ""}</div>')

    def case(t):
        return f'<div class="sy-case">{arch()}<span class="h2">{t}</span><span class="f1 o2"></span></div>'
    body = f"""
{bar("", right=())}
<div class="body sy-l">
  <div class="sy-hd"><div class="h1">설정</div><div class="o2" style="width:140px;margin-top:4px">{rule("end")}</div></div>
  {case("보기")}
  <div class="list">
    {brow("sun", "밝기", "시스템")}
    {brow("palette", "테마", "탐정")}
    {brow("font", "글꼴", "명조")}
    {brow("star", "앱 아이콘", nib(18) + "한 색 펜촉 불꽃")}
  </div>
  {case("화면과 말")}
  <div class="list">
    {brow("motion", "화면 효과", "어둡게만 · 큰 연출 켬")}
    {brow("term", "용어 · 말투", "탐정 · 조수체")}
  </div>
  {case("연결과 정보")}
  <div class="list">
    {brow("share", "웹에 연결", "꺼짐")}
    {brow("scroll", "버전", '<span class="num">0.5.0.0</span>', False)}
  </div>
</div>"""
    return phone(body, "brass", False, label="앱 설정 · 황동 진열장 그룹 머리",
                 sub="메인 메뉴의 가로 진열장 막대를 그룹 머리에만: 위아래 금 머리카락 선 + 아치 문 표식 + 제목체 그룹 이름. 행 아이콘은 진열장 칸처럼 네모 선. 조용히에서는 막대가 사라지고 이름만 남는다.")


# ───────── 2. 화면 효과 ─────────
def fx_quiet():
    body = f"""
{bar("화면 효과")}
<div class="body sy-l">
  <span class="capk sy-g">뒤 배경 처리 — 창 · 시트를 열 때</span>
  {opt("어둡게만", "처음 값 · 가장 가벼워요", True)}
  {opt("배경 블러", "뒤 화면만 흐리게, 앞 면은 종이 그대로")}
  {opt("서리유리", "앞 면 너머로 뒤가 비쳐요")}
  <div class="sy-dis">{lnrow("서리유리 세기", seg(["강하게", "적당히", "약하게"], 1), "서리유리를 고르면 켜져요")}</div>
  <span class="capk sy-g">연출</span>
  {lnrow("연결 줄 두께", seg(["얇게", "보통", "굵게"], 1))}
  {lnrow("큰 연출", '<span class="sy-sw on"></span>', "봉인 · 모래시계 · 금 리본 · 액체 은")}
  {lnrow("연출 품질", seg(["높음", "보통", "낮음"], 1), "낮음 = 발열 · 배터리 절약")}
  <span class="capk sy-g">홈</span>
  {lnrow("기울이면 따라 움직임", '<span class="sy-sw on"></span>', "모래시계가 기울기를 따라가요")}
  {lnrow("홈 배치", seg(["전체 화면", "무대 안"], 0))}
  {lnrow("홈 보기", seg(["모래시계", "현상 액자"], 0))}
</div>"""
    return phone(body, "ink", True, label="설정 › 화면 효과 · 조용한 잉크",
                 sub="범위 문서의 일곱 항목을 그대로, 행 하나에 이름 + 조절 하나. 고른 값만 먹 면(보라는 라디오 속 점 하나). 스위치 · 분할 단추에 은 · 광택 없음(범위 「토글에 재질 금지」).")


def fx_theme_level():
    def sq(a, b):
        return f'<span class="sq"><i style="background:{a}"></i><i style="background:{b}"></i></span>'

    lv = f"""
<div class="sy-lvl">
  <div><span class="k">인물</span><span class="bar1"></span><span class="bar2"></span><span class="nm">조용히</span></div>
  <div class="on"><span class="k">인물</span>{rule("end")}<span class="bar1"></span><span class="nm"><b>기본</b></span></div>
  <div><span class="k">{star4(8, fill="var(--lk)")}인물</span>{rule("center")}<span class="bar1"></span><span class="nm">풍부</span></div>
</div>"""
    body = f"""
{bar("테마")}
<div class="body sy-l">
  <div class="sy-thr">{sq("#202020", "#fcfcfc")}<div class="rt"><b>탐정</b><span>먹 흑백 + 보라 · 금 표식</span></div><span class="sy-rd"></span></div>
  <div class="sy-thr">{sq("#1B2A4A", "#F4F1EA")}<div class="rt"><b>시빌라이트 네이비</b><span>남색 · 종이</span></div><span class="sy-rd"></span></div>
  <div class="sy-sel">
    <div class="fx ai g8">{sq("#111735", "#F2EBDC")}<div class="f1"><b style="font-weight:600;font-size:12.5px">은빛 궁전</b><div class="dim" style="font-size:10.5px">불러온 테마 · 선택한 테마</div></div><span class="sy-rd on"></span></div>
    <div class="fx ai jb" style="margin-top:12px"><b style="font-weight:500;font-size:12px">장식 세기</b>{seg(["조용히", "기본", "풍부"], 1)}</div>
    {lv}
    <div class="sy-ft" style="margin-top:8px">괘선 · 문양 · 작은 표식만 줄어요. 글자 · 단추 · 색은 그대로예요.</div>
  </div>
  <div class="list">
    {vrow("화면 효과", sub="큰 연출 · 연출 품질은 여기서")}
    <div class="row"><span class="ri">{ic("folder", 18)}</span><div class="rt"><b>파일에서 테마 불러오기</b></div></div>
  </div>
</div>"""
    return phone(body, "board", False, tag="(흐름 변경) 장식 세기를 테마 안 선택지로",
                 label="설정 › 테마 · 테마마다 장식 세기",
                 sub="이 시안의 페이지 위 다이얼(조용히 · 기본 · 풍부)을 앱 안으로: 고른 테마 카드가 펼쳐지며 세 단계와 작은 견본. 큰 연출 · 품질은 지금처럼 화면 효과에 남긴다. 새 항목이라 흐름 변경 — 컨펌 필요.")


# ───────── 3. 용어 · 말투 ─────────
def terms():
    body = f"""
{bar("용어 · 말투")}
<div class="body sy-l">
  <div class="sy-pv">
    <span class="sy-pvf o2"></span>
    <span class="cap" style="display:block;margin-bottom:5px">미리보기</span>
    <div class="ln"><span class="k">프로젝트</span><span>개요 · 원고 · <b class="sy-chg">추리 보드</b> · 위키</span></div>
    <div class="ln"><span class="k">서재 패널</span><span>즐겨찾기 · <b class="sy-chg">조사 수첩</b> · <b class="sy-chg">기밀 서고</b></span></div>
    <div class="say">「유리등 항로」를 삭제할까요?<br>조사 수첩에 담았어요.</div>
  </div>
  <span class="capk sy-g">용어</span>
  {opt("표준", "누구나 아는 앱 말 · 노드 · 조사 노트 · 숨긴 항목")}
  {opt("탐정 <em class='sy-first'>처음 값</em>", "공간 · 기록 이름만 탐정물처럼", True)}
  {opt("탐정 몰입", "프로젝트 · 원고 · 위키 이름까지")}
  <span class="capk sy-g">말투</span>
  {opt("조수체", "~해요 · 곁에서 돕는 말투", True)}
  {opt("탐정 독백체", "~할까? · ~해 보자 · 담백한 혼잣말")}
  <div class="sy-ft">버튼 이름(검색 · 삭제 · 편집 · 취소)은 어느 쪽이든 같아요. 바꿔도 프로젝트 파일과 저장된 이름은 그대로 — 화면 글자만 바뀌어요.</div>
</div>"""
    return phone(body, "book", False, label="설정 › 용어 · 말투 · 동화책 미리보기 한 장",
                 sub="위 미리보기는 고르는 즉시 바뀌고, 이 용어 셋에서 달라지는 낱말만 보라 밑줄. 미리보기 틀은 동화책 금박 겹테(o2) — 조용히에서는 맨 종이 카드.")


# ───────── 4. 확인 창 · 토스트 ─────────
def bg_icons():
    combos = [("var(--ac)", "color-mix(in srgb,var(--sb) 16%,var(--bg))"), ("#F1EEFB", "#16151F"), ("#4B3AA6", "#fcfcfc"),
              ("#6A4FE0", "#fcfcfc"), ("#4B3AA6", "#F1EEFB"), ("#C4B8F4", "#202020"), ("#fcfcfc", "#202020"), ("#6A4FE0", "#F1EEFB")]
    names = ["한 색 펜촉 불꽃", "불꽃 펜촉", "펜촉 불꽃", "책에서 오르는 불", "두 색 불꽃", "검정 배경 한 색 불꽃", "검정 배경 불꽃 펜촉", "검정 배경 책 불꽃"]
    cells = "".join(f'<div{" class=on" if i == 2 else ""}>{nib(46, f, b)}{n}</div>' for i, ((f, b), n) in enumerate(zip(combos, names)))
    return f"""{bar("앱 아이콘")}<div class="body"><p class="dim" style="font-size:11px;margin:2px 0 4px">홈 화면 아이콘과 앱 시작 화면이 함께 바뀌어요. 알림 아이콘은 그대로예요.</p><div class="sy-icg">{cells}</div></div>"""


def dlg_star():
    body = f"""
<div class="sy-bgdim fxc" style="flex:1">{bg_icons()}</div>
<div class="scrim"></div>
<div class="dlg sy-dlg c">
  <div class="st o2">{star4(14, fill="var(--mk)")}</div>
  <div class="tt">앱 아이콘을 「펜촉 불꽃」으로 변경할까요?</div>
  <div class="o2">{rule("center")}</div>
  <p>홈 화면의 앱 아이콘과 시작 화면이 바뀌어요. 변경하면 앱이 닫힐 수 있어요 — 다시 열면 새 아이콘으로 시작해요.</p>
  <div class="bt"><span class="btn tx">취소</span><span class="btn">변경</span></div>
</div>"""
    return phone(body, "ink", True, label="확인 창 · 금 괘선 + 네 갈래 별 제목",
                 sub="(뒤 격자의 아이콘 여덟은 이름만 실제, 모양은 기본 아이콘으로 대신 그림.) 게임 「Effects Acquired」 팝업의 세리프 제목 + 금 괘선 + 작은 별(sp-visual 73:20)을 제목 줄에만. 되돌릴 수 있는 일이라 확인 버튼은 먹. 별 · 괘선은 o2 — 조용히에서 맨 확인 창.")


def dlg_gable():
    rows = [("pen", "이름 · 소개"), ("book", "표지"), ("grid", "분류"), ("share", "내보내기"), ("folder", "보관"), ("star", "즐겨찾기"), ("lock", "기밀 서고로 옮기기"), ("x", "삭제")]
    bg = f"""{bar("프로젝트 설정")}<div class="body sy-l"><div class="list">{"".join(vrow(t, icon=n) for n, t in rows)}</div></div>"""
    body = f"""
<div class="sy-bgdim fxc" style="flex:1">{bg}</div>
<div class="scrim"></div>
<div class="sy-gbl">
  <span class="apex o2">{medal(12, 8)}</span>
  <div class="in">
    <div class="tt">이 프로젝트를 기밀 서고로 옮길까요?</div>
    <p>서재 · 즐겨찾기 · 검색에서 사라지고, 서재 패널의 「기밀 서고」에서 지문 · PIN으로만 열려요.</p>
    <div class="nt">앱 안의 잠금일 뿐 파일이 암호화되진 않아요. 이미 내보낸 파일은 숨겨지지 않아요.</div>
    <div class="bt"><span class="btn tx">취소</span><span class="btn">숨기기</span></div>
  </div>
</div>"""
    return phone(body, "brass", False, label="확인 창 · 박공 머리 (숨기기)",
                 sub="진급 시험 단계 카드의 위가 뾰족한 박공(sp-visual 「Mental Breakthrough」)을 창 모양으로. 꼭짓점 메달만 장식(o2). 범위대로 암호화가 아님을 창 안에서 알리고, 확인 버튼은 먹.")


def dlg_quiet():
    rows = [("탐정", "먹 흑백 + 보라 · 금 표식", False), ("시빌라이트 네이비", "남색 · 종이", False), ("유리등 항로", "불러온 테마 · 선택한 테마", True)]
    lst = "".join(f'<div class="row"><div class="rt"><b>{n}</b><span>{s}</span></div><span class="sy-rd{" on" if on else ""}"></span></div>' for n, s, on in rows)
    bg = f"""{bar("테마")}<div class="body sy-l"><div class="list">{lst}</div><div class="list" style="margin-top:10px">{vrow("파일에서 테마 불러오기", icon="folder", arrow=False)}</div></div>"""
    body = f"""
<div class="fxc" style="flex:1">{bg}</div>
<div class="scrim"></div>
<div class="dlg sy-dlg">
  <div class="tt">「유리등 항로」 테마를 삭제할까요?</div>
  <p>불러온 테마 파일을 앱에서 삭제해요. 지금 쓰는 테마라면 기본 테마로 바뀌어요. 다시 쓰려면 파일을 다시 불러와야 해요.</p>
  <div class="bt"><span class="btn tx">취소</span><span class="btn tx sy-crt">삭제</span></div>
</div>"""
    return phone(body, "ink", False, label="확인 창 · 조용히 (삭제)",
                 sub="장식 0. 되돌릴 수 없는 삭제는 진홍 글자 단추 하나로만 경고하고, 면을 붉게 칠하지 않는다(게임의 붉은 번쩍임 · WARNING은 가져오지 않음).")


def toast_hair():
    rows = [("pen", "이름 · 소개"), ("book", "표지"), ("grid", "분류"), ("share", "내보내기"), ("folder", "보관"), ("star", "즐겨찾기")]
    body = f"""
{bar("프로젝트 설정")}
<div class="body sy-l"><div class="list">{"".join(vrow(t, icon=n) for n, t in rows)}</div></div>
<div class="sy-t1"><span class="hl a"></span><span class="dm"></span><span class="hl b"></span>
  <b>파일로 내보냈어요</b><span>다운로드 › 은빛 궁전의 밤.cvlt</span></div>"""
    return phone(body, "ink", False, label="토스트 · 두 머리카락 선 사이 작은 마름모",
                 sub="게임 메뉴 토스트(위 가운데, 괘선 두 줄 사이 글, 선 위 작은 마름모)를 그대로. 뒤를 흐리지 않고, 짧은 페이드로 왔다 사라진다(모션 절). 마름모는 금 표식 하나.")


def toast_strip():
    notes = [("「은 식기」 경매 기사", "링크 · 2분 전"), ("연회 좌석표 메모", "어제"), ("실버리움 병 스케치", "12월 14일"), ("세인트 클레어 거리 소문", "12월 11일")]
    lst = "".join(f'<div class="row"><span class="ri">{ic("note", 18)}</span><div class="rt"><b>{t}</b><span>{s}</span></div></div>' for t, s in notes)
    body = f"""
{bar("조사 수첩", "menu", ("search",))}
<div class="body sy-l"><div class="list">{lst}</div></div>
<div class="sy-t2 tornb"><div class="tx">조사 수첩에 담았어요<small>다른 앱에서 공유한 링크 · 메모 하나</small></div><span class="rv"></span><span class="ac2">보기</span></div>
<div class="inp"><span class="fld">메모 적기…</span></div>"""
    return phone(body, "vault", True, label="토스트 · 가는 종이 띠 (기억 금고)",
                 sub="bioshock 16.2 「강하게」의 전보 · 티커 종이 띠를 아래에서 밀려 올라오는 한 장으로. 아래 가장자리만 찢김, 글은 명조. 종이 면은 띠 하나라 넓은 면 규칙 안.")


def toast_band():
    cards = f"""
<div class="sy-nb">
  <div class="o2">{use('sy-rose', 320, 320, style='position:absolute;left:-10px;top:120px;opacity:.09;color:var(--ink)')}</div>
  {links(300, 560, [(70, 262, 168, 318, 'solid'), (168, 318, 120, 420)])}
  <div class="sy-nc card torn tilt1 hot" style="left:22px;top:226px"><span class="k">인물</span><b>에드먼드 그레이</b>왕궁 집사</div>
  <div class="sy-nc card torn tilt2 hot" style="left:150px;top:300px"><span class="k">사건</span><b>은 식기 도난</b>연회 다음 날 아침</div>
  <div class="sy-nc card torn tilt3" style="left:72px;top:404px"><span class="k">장소</span><b>동쪽 회랑</b></div>
</div>"""
    body = f"""
{bar("추리 보드", "menu", ("search", "more"), fd=True)}
<div class="body" style="padding:0">{cards}
  <div class="sy-t3"><div class="tt">연결했어요</div><div class="o2">{rule("end")}</div><div class="s"><b>에드먼드 그레이</b> — <b>은 식기 도난</b></div></div>
</div>"""
    return phone(body, "board", True, label="토스트 · 오른쪽 띠 「Key Deduction Complete」식",
                 sub="단서판 완성 글귀 자리(오른쪽, 큰 세리프 + 가는 금 괘선 끝 메달)를 연결 알림으로. 판정 · 정답 뜻은 빼고 무엇과 무엇을 이었는지만. 띠 바탕은 판색이 왼쪽으로 사라지는 그라데이션.")


# ───────── 5. 빈 화면 · 로딩 ─────────
def empty_jar():
    body = f"""
{bar("조사 수첩", "menu", ("search",))}
<div class="body">
  <div class="sy-emp">
    <span class="o2">{jar(64)}</span>
    <b>아직 적어 둔 메모가 없어요</b>
    <span>아래에 바로 적거나, 다른 앱에서 공유하기로 보내면 여기에 담겨요.</span>
  </div>
</div>
<div class="inp"><span class="fld">메모 적기…</span></div>"""
    return phone(body, "ink", False, label="빈 화면 · 실버릴리아 유리병 한 점",
                 sub="병 속 실버리움(라일락 옅은 덩이)을 그림 한 점으로, 문구 한 줄 + 도움말 한 줄. 새 단추 없이 원래 있는 「메모 적기…」 막대가 할 일. 병은 o2 — 조용히에서는 글만.")


def empty_vault():
    body = f"""
{bar("즐겨찾기")}
<div class="body" style="padding:0">
  <div class="sy-spot o2"></div>
  <div class="sy-floor o2"></div>
  <div class="sy-ped">{ic("star", 22, 1.2)}</div>
  <div class="abs" style="left:0;right:0;top:150px;display:flex;justify-content:center">
    <span class="sy-pill"><span class="n num">0</span><span class="badge-dia o2"></span>즐겨찾기한 프로젝트 · 문서</span>
  </div>
  <div class="sy-emp" style="top:auto;bottom:40px;height:auto;justify-content:flex-end">
    <b>아직 아무것도 놓이지 않았어요</b>
    <span>서재에서는 표지 ⋮ › 즐겨찾기, 위키 문서는 위 막대의 별로 놓아요.</span>
  </div>
</div>"""
    return phone(body, "vault", True, label="빈 화면 · 기억 금고 스포트라이트 아래 빈 자리",
                 sub="검은 허공 + 위에서 내리는 옅은 빛 기둥 + 바닥의 점선 받침(기억 금고). 「7/57」식 숫자 알약은 실제 개수 0. 빛은 먹 농도 차이로만 — 발광 없음.")


def loading_astro():
    body = f"""
<div class="sy-ld">
  <span class="cap">불러오는 중</span>
  <div class="sy-astro o2">{astrolabe(210, "currentColor")}<span class="num" style="left:99px;top:18px">xii</span><span class="num" style="right:22px;top:96px">iii</span></div>
  <div class="nm">은빛 궁전의 밤</div>
  <span class="s">파일 열기 · 문서 38개</span>
  <span class="sy-ldl"></span>
</div>"""
    return phone(body, "brass", False, label="로딩 · 천문 시계 문자판",
                 sub="메인 메뉴의 거대한 문자판을 바늘 둘만 도는 로딩 표식으로(o2, 조용히에서는 가는 막대만). 1초 미만은 아무것도 띄우지 않고, 1초를 넘길 때만 이 화면 — bioshock 16.2 「로딩」 원칙.")


def loading_hour():
    body = f"""
<div class="sy-ld" style="gap:14px">
  <span style="color:var(--ink2)">{hourglass(56, 88)}</span>
  <span class="cap" style="margin-top:6px">제2장 · 연회 다음 날</span>
  <div class="nm">동쪽 회랑</div>
  <span class="s ser" style="font-size:12px">이른 아침, 창 너머로 안개.</span>
</div>"""
    return phone(body, "ink", True, label="로딩 · 모래시계 + 장소 이름",
                 sub="팰머스식 로딩(장소 이름 + 한 줄)을 원고 장 열기에: 장 이름 · 마지막 장면의 장소 · 장면 첫 줄을 실제 데이터로. 모래시계는 홈의 주인공을 작게, 모래만 흐름. 1초 미만은 표시 없음.")


# ───────── 6. 찾기 ─────────
def search_observe():
    rows = [("scroll", "원고", "3장 · 제2장 연회 다음 날", "3", True, "제2장 — …식기장 옆에 <span class='sy-mx'>실버</span>리움 병이 놓여 있었다."),
            ("person", "인물", "리안 · 에드먼드 · 마거릿", "5", False, ""),
            ("flagc", "국가", "알비온 왕국", "2", False, ""),
            ("people", "세력", "왕립 감찰원", "3", False, ""),
            ("place", "장소", "동쪽 회랑 · 왕궁 연회장", "6", False, ""),
            ("term", "용어", "<span class='sy-mx'>실버</span>리움 · 감찰 인장", "4", True, "<span class='sy-mx'>실버</span>리움 — 액체 상태로 살아 있는 은"),
            ("event", "사건", "은 식기 도난", "2", False, "")]
    lst = ""
    for n, t, s, c, hit, h in rows:
        cls = "" if hit else " sy-off"
        lst += f'<div class="row{cls}"><span class="ri">{ic(n, 18)}</span><div class="rt"><b>{t}</b><span>{s}</span></div><span class="rm num">{c}</span></div>'
        if h:
            lst += f'<span class="sy-hit">{h}</span>'
    body = f"""
{bar("은빛 궁전의 밤", "back", (), fd=True)}
<div class="sy-q"><span class="dim">{ic("search", 16)}</span><span class="f1">실버<span class="cur"></span></span><span class="sy-cnt">분류 2곳</span><span class="ib" style="width:30px;height:30px">{ic("x", 15)}</span></div>
<div class="body sy-l"><div class="sy-grid o2"></div><div class="list" style="position:relative;z-index:1">{lst}</div></div>"""
    return phone(body, "lilac", False, label="찾기 · 라일락 관찰 모드 (개요 위에서)",
                 sub="찾기를 열면 개요가 한 단계 탈색되고 아주 옅은 격자(o2)가 깔린다. 일치하는 분류만 먹색으로 남고 그 아래 한 줄 발췌(mind-palace 7.7 「화면이 숨을 멈춤」, 관찰 모드 sp-launch 6절). 일치 글자는 보라 밑줄.")


def search_results():
    arc = """<svg class="sy-arc o2" viewBox="0 0 300 150" preserveAspectRatio="none" fill="none" stroke="currentColor" stroke-width=".8">
<path d="M20 150V70a40 40 0 0 1 80 0v80M110 150V60a40 40 0 0 1 80 0v90M200 150V70a40 40 0 0 1 80 0v80"/>
<path d="M30 150V74a30 30 0 0 1 60 0v76M120 150V64a30 30 0 0 1 60 0v86M210 150V74a30 30 0 0 1 60 0v76M0 30h300M0 34h300" opacity=".7"/></svg>"""
    M = "<span class='sy-mx'>에드먼드</span>"
    res = [("이름", [("person", "인물 · 왕궁 집사", f"{M} 그레이", "", "")]),
           ("본문", [("scroll", "원고", "제2장 · 연회 다음 날", "대사 4곳", f"…은 식기를 센 건 <em>{M}</em> 혼자였다."),
                     ("place", "장소", "동쪽 회랑", "1곳", f"새벽에 <em>{M}</em>가 지나간 길."),
                     ("event", "사건", "은 식기 도난", "2곳", f"용의자 — 리안의 메모, <em>{M}</em>의 열쇠")])]
    out = ""
    for g, items in res:
        out += f'<div class="grp"><span class="capk">{g}</span><span class="f1"></span><span class="sy-cnt num">{len(items)}</span></div>'
        for n, k, b, c, p in items:
            pp = f"<p>{p}</p>" if p else ""
            cc = f" · {c}" if c else ""
            out += f'<div class="sy-res"><span class="k">{ic(n, 13)}{k}{cc}</span><b>{b}</b>{pp}</div>'
    body = f"""
{bar("", "back")}
<div class="sy-q" style="margin-top:-6px"><span class="dim">{ic("search", 16)}</span><span class="f1">에드먼드<span class="cur"></span></span><span class="ib" style="width:30px;height:30px">{ic("x", 15)}</span></div>
<div class="fx g6" style="padding:0 14px 4px;position:relative;z-index:1"><span class="chip on">전체</span><span class="chip">원고</span><span class="chip">인물</span><span class="chip">장소</span><span class="chip">사건</span></div>
<div class="body">{arc}<div class="sy-rs">{out}</div></div>"""
    return phone(body, "lilac", True, label="찾기 · 라일락 선화 무대 결과 목록",
                 sub="위에 선화 아치 회랑(진급 시험 무대의 선화 건물, o2)을 옅게 깔고, 결과는 이름 → 본문 순서로 몇 개씩. 발췌 속 일치 낱말만 먹(밝은 글자)으로 또렷, 나머지는 보조 글자.")


# ───────── 7. 시작 장면 ─────────
def _drop(cx, cy, r, col):
    return f'<path d="M{cx} {cy - r*1.9}C{cx + r*.35} {cy - r*.9} {cx + r} {cy - r*.4} {cx + r} {cy + r*.15}A{r} {r} 0 0 1 {cx - r} {cy + r*.15}C{cx - r} {cy - r*.4} {cx - r*.35} {cy - r*.9} {cx} {cy - r*1.9}Z" fill="{col}"/>'


def launch_ink():
    pale = "color-mix(in srgb,var(--sb) 16%,var(--bg))"
    W, H = 128, 268
    f1 = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">'
          f'<path class="o2" d="M64 40v8M64 56v10M64 74v12" stroke="var(--ln)" stroke-width="1" stroke-linecap="round"/>'
          f'{_drop(64, 112, 7, "var(--ac)")}</svg>')
    f2 = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">'
          f'<circle cx="64" cy="134" r="34" fill="{pale}"/><circle class="o2" cx="64" cy="134" r="44" fill="none" stroke="var(--hl)"/>'
          f'<ellipse cx="64" cy="136" rx="13" ry="4.5" fill="var(--ac)"/></svg>')
    f3 = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">'
          f'<circle cx="64" cy="134" r="46" fill="{pale}"/>'
          f'<g transform="translate(64 138) scale(.82 .72) translate(-54 -62)"><path d="{NIB_FLAME}" fill="var(--ac)"/></g>'
          f'<ellipse cx="64" cy="150" rx="9" ry="3.2" fill="var(--ac)"/></svg>')
    f4 = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true"><circle cx="64" cy="134" r="46" fill="{pale}"/>'
          f'<g transform="translate(64 134) scale(1.02) translate(-54 -54)"><path d="{NIB_FLAME}" fill="var(--ac)"/>'
          f'<circle cx="54" cy="69" r="3" fill="{pale}"/><rect x="52.6" y="69" width="2.8" height="17" fill="{pale}"/></g></svg>')
    cells = [(f1, "0 – 0.4초", "빈 바탕에 방울 하나가 떨어진다"), (f2, "0.4 – 0.8초", "납작해지며 옅은 바탕 원이 번진다"),
             (f3, "0.8 – 1.35초", "방울이 불꽃으로 솟는다"), (f4, "1.35 – 1.85초", "펜촉이 받치고 틈이 그어진다 → 서재")]
    grid = "".join(f'<div><div class="sy-cell">{svg}</div><div class="sy-cc"><span class="num">{t}</span><span>{d}</span></div></div>' for svg, t, d in cells)
    body = f"""
<div class="sy-wh"><span class="h2">시작 장면</span><span class="dim" style="font-size:12px">먹 한 방울 · 기본 아이콘 「한 색 펜촉 불꽃」</span></div>
<div class="sy-fr">{grid}</div>
<div class="sy-wf"><span><b>강제 재생</b> 1–2초, 길어도 5초 안</span><span>반복 · 밝기 깜빡임 · 섬광 없음</span><span>동작 줄이기면 장면 없이 서재</span></div>"""
    return wide(body, "ink", False, label="시작 장면 · 먹 한 방울 (네 칸)",
                sub="범위의 결정안 「다 · 먹 한 방울」을 칸 넷으로. 옅은 바탕 아이콘이라 불꽃 색 방울이 그대로 불꽃이 된다(research/splash-motion-graphics.md). 떨어지는 자취 점선 · 번짐 바깥 고리는 o2. 마지막 칸의 아이콘은 기본 아이콘의 실제 모양.")


def launch_book():
    NAVY, GOLD, PAGE, INKN = "#18204A", "#D6B676", "#F2EBDC", "#1B2142"
    pale = "#F1EEFB"
    W, H = 128, 268

    def cover():
        return (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">'
                f'<rect x="20" y="62" width="88" height="124" rx="3" fill="{NAVY}" stroke="{GOLD}" stroke-width="1"/>'
                f'<rect x="26" y="68" width="76" height="112" rx="1" fill="none" stroke="{GOLD}" stroke-width=".6"/>'
                f'<path d="M30 72l6 0M30 72l0 6M98 72l-6 0M98 72l0 6M30 176l6 0M30 176l0-6M98 176l-6 0M98 176l0-6" stroke="{GOLD}" stroke-width=".8"/>'
                f'<g transform="translate(54 104)">{star4(20, fill=GOLD)}</g>'
                f'<path d="M44 140h40M50 146h28" stroke="{GOLD}" stroke-width=".7"/></svg>')

    def page(inner):
        return (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">'
                f'<rect x="6" y="52" width="116" height="164" rx="3" fill="{NAVY}" stroke="{GOLD}" stroke-width=".6"/>'
                f'<path d="M12 58h50v152H12zM66 58h50v152H66z" fill="{PAGE}"/><path d="M64 58v152" stroke="#C9BFA8" stroke-width=".6"/>'
                f'{inner}</svg>')

    def qu(x, y):
        return f'<g transform="translate({x} {y}) scale(1.25)">{quill(40, INKN)}</g>'

    def flame(cx, cy, k):
        return (f'<circle cx="{cx}" cy="{cy}" r="{46*k}" fill="{pale}"/>'
                f'<g transform="translate({cx} {cy}) scale({k}) translate(-54 -54)"><path d="{NIB_FLAME}" fill="#4B3AA6"/>'
                f'<circle cx="54" cy="69" r="3" fill="{pale}"/><rect x="52.6" y="69" width="2.8" height="17" fill="{pale}"/></g>')
    script = (f'<g fill="none" stroke="{INKN}" stroke-linecap="round"><path d="M18 88c5-7 9 5 14-2s7 4 12-1 6 3 11-1" stroke-width="1.1"/>'
              f'<path d="M18 100c6-5 10 4 15-1s7 3 11 0" stroke-width="1"/><path d="M18 112c5-4 9 3 13-1" stroke-width="1"/></g>')
    f2 = page(script + qu(37.75, 65.75))
    f3 = page(script + qu(77.75, 61.75) + f'<circle cx="90" cy="168" r="18" fill="{pale}"/><ellipse cx="90" cy="170" rx="8" ry="2.8" fill="#4B3AA6"/>'
              + _drop(88, 132, 3.4, "#4B3AA6"))
    f4 = page(script + flame(91, 140, .46)
              + f'<path d="M67 116h6M67 116v6M115 116h-6M115 116v6M67 164h6M67 164v-6M115 164h-6M115 164v-6" stroke="{GOLD}" stroke-width=".9"/>')
    cells = [(cover(), "0 – 0.35초", "남색 금박 표지 — 별 하나"), (f2, "0.35 – 0.8초", "펼친 쪽에 깃펜이 한 줄 쓴다"),
             (f3, "0.8 – 1.3초", "펜 끝 먹 한 방울이 떨어져 번진다"), (f4, "1.3 – 1.85초", "방울이 펜촉 불꽃이 되어 금 꺾쇠 안에")]
    grid = "".join(f'<div><div class="sy-cell sy-cellb">{svg}</div><div class="sy-cc"><span class="num">{t}</span><span>{d}</span></div></div>' for svg, t, d in cells)
    body = f"""
<div class="sy-wh"><span class="h2">시작 장면</span><span class="dim" style="font-size:12px">동화책 오프닝을 입힌 먹 한 방울</span></div>
<div class="sy-fr">{grid}</div>
<div class="sy-wf"><span><b>같은 줄거리</b>(방울 → 번짐 → 불꽃 → 아이콘) 앞에 표지 · 깃펜 두 장면을 짧게</span><span>합계 2초 안 · 반복 없음 · 동작 줄이기면 바로 서재</span></div>"""
    return wide(body, "book", True, tag="(규칙 예외) 넓은 남색 면 · 금박 동화책 오프닝",
                label="시작 장면 · 실버 팰리스 오프닝 문법 (동화책 · 깃펜)",
                sub="오프닝의 남색 금박 동화책과 깃펜 필기(sp-visual 0:60 · 모바일 오프닝)를 먹 한 방울 앞에 붙였다. 남색 넓은 면 · 금박이 규칙 예외라 테마 플러그인 후보로만. 책 · 종이는 그림 속 고정 색.")


SECTIONS = [
    {"id": "sys-settings", "title": "앱 설정",
     "lede": "밝기 · 테마 · 글꼴 · 앱 아이콘 · 화면 효과 · 용어 · 말투 · 웹에 연결 · 정보를 고르는 곳. 주 동작은 행을 눌러 값을 바꾸기 하나.",
     "items": [settings_quiet(), settings_tabs(), settings_brass()],
     "notes": '<p class="d">조용히 = 지금 앱 구조 그대로의 한 목록(글꼴 행 · 그룹 라벨은 범위 문서에서 더함), 다이얼과 무관하게 장식 0. 황동 = 같은 목록에 그룹 머리만 진열장 막대로 — 행은 손대지 않아 구조 변경이 없다.</p>'
              '<p class="d">위쪽 탭은 게임 설정과 가장 닮았지만 하위 화면을 탭으로 바꾸는 흐름 변경이다. 항목이 아홉뿐이라 이득이 적고, 좌우 쓸기가 테마 카드 가로 넘김과 겹칠 수 있다 — 컨펌 전 확인할 점.</p>'},
    {"id": "sys-fx", "title": "화면 효과 설정",
     "lede": "창 · 시트 뒤 처리, 연결 줄, 큰 연출과 품질, 기울기, 홈 배치 · 보기를 고르는 하위 화면. 고르는 즉시 적용, 따로 저장 단추 없음.",
     "items": [fx_quiet(), fx_theme_level()],
     "notes": '<p class="d">왼쪽은 범위 그대로의 일곱 항목. 오른쪽은 이번 개편의 「장식 세기」를 테마 카드 안 선택지로 넣는 제안 — 테마마다 장식 양이 다르므로 테마 곁이 맞다고 봤다. 큰 연출 · 품질(성능)은 화면 효과에 남겨 두 축을 섞지 않는다.</p>'},
    {"id": "sys-terms", "title": "용어와 말투",
     "lede": "용어 셋 × 말투 둘을 고르면 위 미리보기가 바로 바뀐다. 주 동작 = 라디오 하나 고르기.",
     "items": [terms()],
     "notes": '<p class="d">미리보기에는 용어가 실제로 달라지는 자리(패널 이름 · 서재 패널)와 말투가 드러나는 확인 창 문장 한 줄만 둔다. 달라지는 낱말은 보라 밑줄 — 「지금 고른 것」 표식.</p>'},
    {"id": "sys-dlg", "title": "확인 창과 토스트",
     "lede": "되돌릴 수 있는 일은 먹 확인 버튼, 지우기는 진홍 글자. 토스트는 한 줄 실제 알림(내보냄 · 담음 · 연결함)만, 판정 · 숫자 오름 없음.",
     "items": [dlg_star(), dlg_gable(), dlg_quiet(), toast_hair(), toast_strip(), toast_band()],
     "notes": '<p class="d">확인 창 셋은 장식 위치만 다르다: 별 + 괘선(제목 줄) · 박공(창 모양) · 없음. 버튼 규칙(먹 / 진홍 글자)은 셋 다 같다.</p>'
              '<p class="d">토스트 셋 가운데 머리카락 선 + 마름모가 가장 조용하고 어느 무대에도 맞는다. 종이 띠는 조사 수첩 · 서재처럼 종이가 있는 무대, 오른쪽 띠는 추리 보드 연결처럼 판 위에서 생긴 일에만 권한다.</p>'},
    {"id": "sys-empty", "title": "빈 화면과 로딩",
     "lede": "빈 화면 = 그림 한 점 + 문구 한 줄 + 할 일 안내(새 단추 없이). 로딩 = 1초 미만은 표시 없음, 넘을 때만 장소 · 이름과 함께.",
     "items": [empty_jar(), empty_vault(), loading_astro(), loading_hour()],
     "notes": '<p class="d">빈 화면 두 장은 모두 원래 있는 진입 방법만 알린다. 기억 금고는 즐겨찾기 · 보관처럼 「놓아 두는 곳」에만, 유리병은 조사 수첩 · 메모처럼 「모으는 곳」에 어울린다.</p>'
              '<p class="d">로딩 두 장 모두 진행률 숫자 · 게이지가 없다. 천문 시계는 파일 열기처럼 이름만 아는 때, 모래시계 + 장소는 원고 장을 열 때처럼 보여 줄 실제 장면이 있을 때.</p>'},
    {"id": "sys-search", "title": "찾기",
     "lede": "프로젝트 안 이름 · 본문 찾기. 주 동작 = 낱말 넣기, 결과를 눌러 그 문서로.",
     "items": [search_observe(), search_results()],
     "notes": '<p class="d">관찰 모드는 개요를 떠나지 않고 제자리에서 걸러 보여 준다(맞지 않는 줄도 읽을 수 있을 만큼만 옅게). 결과 목록은 문서가 많을 때 — 이름이 먼저, 본문 발췌가 뒤.</p>'
              '<p class="d">게임의 눈 아이콘 · 길게 눌러 채우는 금색 호 · 판정 패널은 가져오지 않았다.</p>'},
    {"id": "sys-launch", "title": "시작 장면",
     "lede": "앱을 열 때 한 번, 1–2초 강제 재생 후 서재로. 장면은 정지 칸 넷으로 보여 주고 움직임은 모션 절이 맡는다.",
     "items": [launch_ink(), launch_book()],
     "notes": '<p class="d">위는 결정안 그대로를 은빛 궁전 무대 없이. 아래는 오프닝 동화책을 앞에 붙인 강한 판 — 길이가 늘지 않도록 표지 칸을 0.35초로 줄였다. 고른 아이콘마다 마지막 칸만 바뀐다.</p>'},
]
