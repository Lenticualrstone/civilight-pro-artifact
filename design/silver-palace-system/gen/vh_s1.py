"""4판 변형 H 「움직이는 은빛」 — 화면 1: 사무소 · 서재 · 개요 (접두사 vh-1-).

이 변형의 성격: 멈춘 화면은 4판 공통 문법(C 수준)으로 절제하고, 사용자가 한 일에 반응하는 큰 효과를 화면마다 한 번 또렷하게 쓴다.
- 멈춘 화면 = 2단 머리 · 육각 알약 · 괘선 알림 · 큰 가는 숫자 · ◆ · 바늘 ✕. 남청 붓질 띠는 확인 창 제목에만.
- 바탕 = 앱 먹 #111111 / 밝게 #F9F9F9. 판(시트 · 메뉴 · 확인 창) = #1a1a1a / 앱 surface #fcfcfc. 행 = rgba(255,255,255,.04) / #FFFFFF + 1px outlineVariant(#3a3a3a / #d9d9d9).
- 브리프 4 「먼저 정해 두는 값」 그대로: 글 1단 #eeeeee · 2단 #b4b4b4 · 3단 #9a9aa3 / #202020 · #646464 · #6b6b6b, 장식선 #606060 / #bbbbbb,
  누르는 칸 테 #8c8c8c / #7a7a7a. 체크 · 새 문서 입력 포커스 = 앱 보라, 새 프로젝트 입력 포커스 = M3 primary, 찾기 칸 = 커서만.
  종류 칸(KindCapsule) = 앱 그대로(고른 칸 = surface 면 + 1dp outline #606060 / #bbbbbb, 40dp). 칩 고름 = 앱 라일락 subtle(이 화면들엔 칩 없음). 별 · 쓰는 중 점 · 인용 금 선 = 앱 금. 금 테 고름 · 남청 지금 항목은 쓰지 않는다.
- 패널 = 앱 그대로: 반대 색 띠(어둡게 = 밝은 띠 #eeeeee, 밝게 = 먹 띠 #202020), 지금 = 보라 막대 3dp + 옅은 면 + 굵게, 줄 46px, 정사각 단추 38px.
- 덮개 = 검정 .32(키트 .v4-dim 그대로 — 앱은 폴드8에서 + 흐림 16dp).

큰 효과(화면마다 한 번, 사용자가 한 일에만):
- 사무소: 「열기」 녹는 전환 = 앱 원본 그대로(HomeMelt 1800 · 돌아오기 1500, 녹는 동안 누르면 3배 빨리 감기).
- 서재: 시트 열림 = 수은 막이 아래에서 차오르며 시트(앱 MercuryVeil 셰이더 원본을 시트 자리에서 450ms — (새 효과) 쓰임새) ·
        보관 = 책이 먹으로 번지며 사라짐(450ms — (새 효과), 앱 셰이더에 먹 번짐이 없어 SVG 변위 마스크로 그림 · research/sp-motion-vfx.md E1 「조용한 변형: 먹 번짐」).
        둘은 다른 동작에서만 나고 겹치지 않게 막았다(먹 번짐 중에 시트를 열면 번짐을 끝 그림으로 바로 넘김).
- 개요: 「새 문서」 시트 열림 = 수은 막(450). 개요에는 보관 동작이 없어(Overview.kt) 큰 효과는 이것 하나.
- 작은 움직임(메뉴 · 확인 창 · 패널 · 덮개 · 알림)은 앱 CvMotion 값(150 · 300 · 450, 표준 · 강조 감속 · 강조 가속).
- 상태는 누른 순간(t = 0)에 바뀐다(숫자 · 알림 · 되돌리기 · 입력칸). 효과는 누를 수 없는 겹(pointer-events:none)이라 기다림이 늘지 않는다.
- 동작 줄이기 = 큰 효과는 150ms 투명도(먹 번짐 = 사라짐만), 작은 움직임은 즉시.
- 효과 보기는 이 모듈 것만 직접 돌린다(묶음의 data-lq2 단추가 같은 이름의 보기를 함께 돌리지 않게 보기 id를 바꿔 둠 — va_s1 melt 방식).

앱 코드 대조(읽기 전용):
- feature/home/impl Home.kt 612–660 HomeBottom · 662–678 StageTexts · 681 PageDots · 752–840 HomeWide · 842–856 projectAmount · 858–877 RecentPlaces
- HomeArrange.kt 141–145(「사무소에서 뺐어요」 · 되돌리기) · 154–159(제목 · 부제 「즐겨찾기 N개」 · 닫기 · 완료) · 172 안내 · 188–200 끝 칸 · 340–347 메뉴
- LibraryShelf.kt 102–112(「진행 중 N · 보관 M」) · 251–299 ContinueHero · 377 LastLine
- Library.kt 189–195 archive(스낵바 「…를 보관했어요」 · 되돌리기 · Long) · 197–202 restore · 211–215 진행 중 ↔ 보관 · 396–404 영구 삭제 · 418–438 첫 실행 · 485–530 NewProjectSheet(제목 · 한 줄 소개 · 취소 | 만들기, OutlinedTextField 기본 색 = primary)
- Overview.kt 179–183 · 193–197 · 248 · 324–331 · 361–371 · 511–525 · 602–660 · 683–686
- core/ui NewDocSheet.kt 112–120 accentTextFieldColors · 282 · 293 · 347–410 KindCapsule(40dp · 고른 칸 = surface + 1dp outline)
- core/designsystem Components.kt 79–88 CvMotion(150 · 300 · 450 · 900, 표준 · 강조 감속 · 강조 가속) · 269–293 SearchField(채운 칸 · 포커스 테 없음) · 297–307 EmptyState
- core/effects liquid/Transitions.kt 36–48(MercuryVeil 760 · 570) · liquid/Moments.kt 54–64(저장 · 해결 · 연결 · 단서 — 보관 · 삭제 순간 없음) · melt/HomeMelt.kt 166–222(1800 · 1500 · 빨리 감기)
  · backdrop/Backdrop.kt 59–87(덮개 .32 · 200 / 150)
- app LiquidNav.kt 70–78(서재 · 프로젝트 화면끼리는 이미 수은 막 760/570) · ProjectPanel.kt 101–105 · 112–200 · 211–249 LibraryPanel · 281–330 PanelItem · 330–360 PanelSquare
"""
import json

from base import ic, phone, wide, IC
from v4_kit import (art, top, band, pill, toast, needle_x, ref_table)
import dm

PREFIX = "vh-1-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUES = [_H._hue_of(c) for c in ("#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6")]   # home.js 빛 색 순서

INK = "#111111"

for _k, _v in {
    "vh-1-l": '<path d="M15 6l-6 6 6 6"/>',
    "vh-1-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vh-1-dn": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vh-1-grip": '<circle cx="9" cy="7" r="1.2"/><circle cx="15" cy="7" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="17" r="1.2"/><circle cx="15" cy="17" r="1.2"/>',
    "vh-1-staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vh-1-starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vh-1-edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vh-1-export": '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>',
    "vh-1-arch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>',
    "vh-1-unarch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>',
    "vh-1-del": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>',
    "vh-1-books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
    "vh-1-qr": '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>',
    "vh-1-box": '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>',
    "vh-1-dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>',
    "vh-1-tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vh-1-gem": '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>',
    "vh-1-fopen": '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>',
    "vh-1-note": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 12h8M8 16h5"/>',
}.items():
    IC.setdefault(_k, _v)

# ═══════════════════════════ CSS ═══════════════════════════
CSS = r"""
/* ═════ 변형 H · 화면 1 (vh-1-) ═════ 바탕 = 앱 먹, 멈춘 화면 = 4판 공통 문법, 움직임 = 앱 효과 원본 */
.pf.vh-1 .v4-v{--v4-pn:#1a1a1a;--v4-solid:#111111;--v4-row:rgba(255,255,255,.04);--v4-ln:#3a3a3a;--v4-ln2:#606060;--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#9a9aa3;--v4-in:#161616;
  --vh-tap:#8c8c8c;--vh-ol:#606060;--vh-sub:#BDB6CF;--vh-acc:#C4B8F4;--vh-prim:#eeeeee;--vh-mk:#A08F7C;--vh-ground:#111111;--vh-fill:#222222;--vh-sf:#191919;--vh-inkc:#111111;--vh-inkrim:rgba(200,200,210,.34);
  --vh-band:#eeeeee;--vh-onband:#111111;--vh-onbandv:rgba(17,17,17,.68);--vh-bsel:#D7D5E4;--vh-bacc:#4B3AA6;--vh-bsub:#6E6491;--vh-bmk:#76685A}
.pf.vh-1 .ph.lt{background:#F9F9F9!important}
.pf.vh-1 .ph.lt .v4-v{--v4-pn:#fcfcfc;--v4-solid:#F9F9F9;--v4-row:#FFFFFF;--v4-ln:#d9d9d9;--v4-ln2:#bbbbbb;--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-in:#FFFFFF;
  --vh-tap:#7a7a7a;--vh-ol:#bbbbbb;--vh-sub:#6E6491;--vh-acc:#4B3AA6;--vh-prim:#202020;--vh-ground:#F9F9F9;--vh-fill:#f0f0f0;--vh-sf:#fcfcfc;--vh-inkc:#202020;--vh-inkrim:rgba(32,32,32,.28);
  --vh-band:#202020;--vh-onband:#fcfcfc;--vh-onbandv:rgba(252,252,252,.68);--vh-bsel:#3A3842;--vh-bacc:#C4B8F4;--vh-bsub:#BDB6CF;--vh-bmk:#C2AE98}
.vh-1-hide{display:none!important}
.vh-1-gone{visibility:hidden!important;pointer-events:none!important}
/* 누르는 칸 테(3 : 1) · 눌림 · 포커스 · 끔 */
.pf.vh-1 .v4-pill:not(.pr){--b:var(--vh-tap)}
.pf.vh-1 .v4-pill:active>span{filter:brightness(.9)}
.pf.vh-1 .vh-1-tap:active,.pf.vh-1 .vh-1-r[data-act]:active{background:rgba(238,238,238,.08)}
.pf.vh-1 .ph.lt .vh-1-tap:active,.pf.vh-1 .ph.lt .vh-1-r[data-act]:active{background:rgba(32,32,32,.06)}
.pf.vh-1 button:focus-visible,.pf.vh-1 [tabindex]:focus-visible{outline:2px solid var(--v4-t1,#eee);outline-offset:2px}
.pf.vh-1 .vh-1-off{opacity:.38;pointer-events:none}
/* 입력칸 — 테 = 누르는 칸 테, 포커스 = M3 primary(새 프로젝트) / 앱 보라(새 문서 .ac) */
.pf.vh-1 .v4-in{border-color:var(--vh-tap)}
.pf.vh-1 .v4-in .lb{background:var(--v4-pn)}
.pf.vh-1 .v4-in.on{border-color:var(--vh-prim);box-shadow:inset 0 0 0 .6px var(--vh-prim)}
.pf.vh-1 .v4-in.on .lb{color:var(--vh-prim)}
.pf.vh-1 .v4-in.on.ac{border-color:var(--vh-acc);box-shadow:inset 0 0 0 .6px var(--vh-acc)}
.pf.vh-1 .v4-in.on.ac .lb{color:var(--vh-acc)}
.pf.vh-1 .v4-in.on.ac .cur{background:var(--vh-acc)}

/* ── 행 — 짙은 반투명 + 1px 테, 46px 이상(지금 항목 표시 없음 — 앱에 없는 자리) ── */
.vh-1-r{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 8px 4px 12px;background:var(--v4-row);
  border:1px solid var(--v4-ln);box-sizing:border-box;font-size:11.5px;color:var(--v4-t1);line-height:1.35}
.vh-1-r+.vh-1-r{margin-top:4px}
.vh-1-r .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vh-1-r .tx{flex:1;min-width:0}
.vh-1-r .tx b{display:block;font-weight:500;font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-1-r .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-1-r .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vh-1-r .end{flex:none;font-size:9.5px;color:var(--v4-t2)}
.vh-1-r .chv{flex:none;color:var(--v4-t2);display:grid;place-items:center;width:16px}
.vh-1-r.dg,.vh-1-r.dg .ico{color:var(--v4-danger)}
.vh-1-r.off{opacity:.38;pointer-events:none}

/* ── 큰 가는 세리프 숫자 — 머리 셈 = 1단 글색 26px, 줄 안 수 = 흰 20px. 값은 누른 순간 바뀜(움직임 없음) ── */
.vh-1-n{display:inline-block;vertical-align:-2px;font:200 26px/1.08 var(--fd);color:var(--v4-t1);letter-spacing:.01em;font-variant-numeric:lining-nums tabular-nums}
.vh-1-n.w{font-size:20px;color:var(--v4-t1)}
.vh-1-n.s{font-size:17px}
.vh-1-tally{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2);white-space:nowrap}
.vh-1-tally .vh-1-n{margin-right:10px}
.vh-1-tally .u{margin:0 10px 0 -8px;color:var(--v4-t3);font-size:9.5px}
.vh-1-rn{flex:none;display:flex;align-items:baseline;gap:2px;min-width:26px;justify-content:flex-end}
.vh-1-rn small{font-size:9.5px;color:var(--v4-t3)}
/* ── ◆ 글머리 ── */
.vh-1-dia{position:relative;padding-left:14px}
.vh-1-dia::before{content:"";position:absolute;left:2px;top:50%;width:5px;height:5px;margin-top:-3px;background:var(--v4-t2);transform:rotate(45deg)}

/* ── 작은 움직임 = 앱 CvMotion(150 · 300 · 450 / 표준 · 강조 감속 · 강조 가속) ── */
@keyframes vh-1-fade{from{opacity:0}to{opacity:1}}
@keyframes vh-1-fadeout{from{opacity:1}to{opacity:0}}
@keyframes vh-1-up{from{transform:translateY(100%)}to{transform:none}}
@keyframes vh-1-pop{from{opacity:0;transform:translateY(-50%) scale(.96)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vh-1-drop{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
@keyframes vh-1-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes vh-1-drw{from{transform:translateX(-100%)}to{transform:none}}
.vh-1-in.v4-sheet{animation:vh-1-up .3s cubic-bezier(.05,.7,.1,1) both}
.vh-1-in.vh-1-dlg{animation:vh-1-pop .3s cubic-bezier(.05,.7,.1,1) both}
.vh-1-in.vh-1-mn{animation:vh-1-drop .15s cubic-bezier(.2,0,0,1) both}
.vh-1-in.v4-toast{animation:vh-1-fade .15s linear both}
.vh-1-in.v4-toast .rl{animation:vh-1-rule .3s cubic-bezier(.2,0,0,1) both}
.vh-1-in.v4-drw{animation:vh-1-drw .3s cubic-bezier(.05,.7,.1,1) both}
.vh-1-in.v4-dim{animation:vh-1-fade .2s linear both}
@media (prefers-reduced-motion:reduce){
  .vh-1-in.v4-sheet,.vh-1-in.vh-1-dlg,.vh-1-in.vh-1-mn,.vh-1-in.v4-toast,.vh-1-in.v4-toast .rl,.vh-1-in.v4-drw,.vh-1-in.v4-dim{animation:none!important}}
body.rm .vh-1-in.v4-sheet,body.rm .vh-1-in.vh-1-dlg,body.rm .vh-1-in.vh-1-mn,body.rm .vh-1-in.v4-toast,body.rm .vh-1-in.v4-toast .rl,body.rm .vh-1-in.v4-drw,body.rm .vh-1-in.v4-dim{animation:none!important}

/* ── 큰 효과 ① 수은 막 시트 — 앱 MercuryVeil 셰이더 원본(묶음 TR.sweep)을 시트 자리에만, 450ms ── */
.vh-1-vl{position:absolute;left:0;right:0;bottom:0;z-index:5}
.vh-1-vl .trA{display:none}
.vh-1-vl .trB{position:relative;inset:auto;display:block;background:none}
.vh-1-vl .v4-pn.v4-sheet{position:relative;left:auto;right:auto;bottom:auto}
.vh-1-vl.vh-1-down{transform:translateY(100%);transition:transform .3s cubic-bezier(.3,0,.8,.15)}
.vh-1-vl.vh-1-rmin{animation:vh-1-fade .15s linear both}
/* 막이 다 지나간 뒤 = 시트 그대로(종류를 바꿔 시트 키가 달라져도 잘리지 않게) */
.vh-1-vl.vh-1-done .trB{clip-path:none!important}.vh-1-vl.vh-1-done canvas.lqo{visibility:hidden}
/* ── 큰 효과 ② 먹 번짐 보관 — 누른 곳에서 번진 먹이 책을 덮고 사라짐(450ms, 새 효과) ── */
.vh-1-ink{position:absolute;z-index:2;pointer-events:none;overflow:hidden}
/* 쌓임: 먹(2) < 알림 · 떠 있는 단추(3) < 덮개(4) < 시트(5) — 앱처럼 시트가 열리면 알림은 덮개 밑 */
.vh-1-l .vh-1-lts{z-index:3}
.vh-1-inking{pointer-events:none}

/* ── 판 · 시트 · 확인 창 · 메뉴 ── */
.vh-1-shd{display:flex;flex-direction:column;gap:1px;padding:0 2px 2px}
.vh-1-shd small{font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vh-1-shd b{font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vh-1-fl{margin-top:18px}
.vh-1-dlg{top:50%;transform:translateY(-50%)}
.vh-1-dlg .v4-band{font-size:15px;line-height:1.55}
.vh-1-mn{width:176px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5)}
.vh-1-mn .vh-1-r{min-height:38px;background:none;border-color:transparent;padding-left:10px;margin:0;cursor:pointer}
.vh-1-mn .vh-1-r+.vh-1-r{margin-top:0}
.vh-1-mn hr{border:0;height:1px;background:var(--v4-ln);margin:2px 4px}
.ph.lt .vh-1-mn{box-shadow:0 12px 26px rgba(0,0,0,.16)}
.vh-1-live .vh-1-mn{display:none}.vh-1-live .vh-1-mn.on{display:block}
.vh-1-live .v4-toast{display:none}.vh-1-live .v4-toast.on{display:flex}
.vh-1-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.v4-v .v4-pill.vh-1-fab>span{height:42px;padding:0 26px}
.ph.lt .vh-1-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}
.vh-1-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.vh-1-btns button{font:500 11px/1 var(--fs);padding:6px 10px;border-radius:12px;border:1px solid var(--ln,#ccc);background:none;cursor:pointer;color:inherit}
.vh-1-btns button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}
.vh-1-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:0 24px}
.vh-1-empty b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-1-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vh-1-empty .v4-acts{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:10px}

/* ═════ 패널 — 앱 그대로: 반대 색 띠 · 지금 = 보라 막대 3dp + 옅은 면 + 굵게 (ProjectPanel.kt 281–330) ═════ */
.vh-1-band{background:var(--vh-band)!important;color:var(--vh-onband);display:flex;flex-direction:column;box-sizing:border-box;border:0!important}
.vh-1-band .nm{padding:4px 14px 0 19px;font:700 17px/1.3 var(--fsr);color:var(--vh-onband);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vh-1-band .ln{width:38px;height:1px;background:var(--vh-bmk);margin:9px 0 12px 19px;flex:none}
.vh-1-pi{position:relative;display:flex;align-items:center;gap:11px;min-height:46px;margin:1.5px 8px;padding:0 11px;border-radius:9.5px;box-sizing:border-box;
  font:600 12.5px/1.3 var(--fs);color:var(--vh-onband);cursor:pointer;flex:none}
.vh-1-pi .ico{display:grid;place-items:center;color:var(--vh-bsub);flex:none}
.vh-1-pi .tx{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-1-pi .tr{flex:none;font:600 9.5px var(--fs);color:var(--vh-onbandv)}
.vh-1-pi.on{background:var(--vh-bsel);font-weight:700}
.vh-1-pi.on .ico{color:var(--vh-bacc)}
.vh-1-pi.on::before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:2.4px;border-radius:2px;background:var(--vh-bacc)}
.vh-1-band hr{border:0;height:1px;background:color-mix(in srgb,var(--vh-onband) 12%,transparent);margin:6px 16px;flex:none}
.vh-1-sp{flex:1}
.vh-1-sq{display:flex;gap:6px;margin:0 13px 9px;flex:none}
.vh-1-sq span{flex:1;height:38px;display:grid;place-items:center;border-radius:9.5px;background:color-mix(in srgb,var(--vh-onband) 4%,transparent);
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--vh-onband) 16%,transparent);color:var(--vh-onband);cursor:pointer}
.vh-1-sq span.mk{color:var(--vh-bmk)}
.vh-1-psr{display:flex;align-items:center;gap:8px;min-height:41px;margin:0 13px 8px;padding:0 11px;border-radius:11px;box-sizing:border-box;flex:none;
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--vh-onband) 22%,transparent);font-size:12px;color:var(--vh-onbandv)}
.vh-1-psr svg{color:var(--vh-bsub);flex:none}
.vh-1-pl{font:400 9.5px var(--fs);color:var(--vh-bsub);padding:10px 19px 3px}
.vh-1-pd{display:flex;align-items:center;gap:7px;min-height:38px;margin:0 8px;padding:0 11px;border-radius:9.5px;font-size:11.5px;color:var(--vh-onband);cursor:pointer}
.vh-1-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vh-1-pd em{font:600 11.5px var(--fsr);font-style:normal;color:var(--vh-bmk);flex:none;min-width:10px}
.vh-1-dot{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
.vh-1-ps{flex:1;min-height:0;overflow:hidden;-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.vh-1-drw{width:240px!important;padding:30px 0 8px!important}
.vh-1-perm{position:absolute;left:0;top:0;bottom:0;width:213px;z-index:4;padding:12px 0 8px}

/* ═════ 사무소 — 무대 = 앱 효과 원본(먹 바탕) ═════ */
.pf.vh-1-h .ph.dk{background:#111111!important}
.pf.vh-1-h .scr{background:#111111}
.pf.vh-1-h .ph.lt .scr{background:#F9F9F9}
.vh-1-h .hmsw.fbsw{position:absolute;inset:0;z-index:0}
.vh-1-h .lqst.hm6,.vh-1-h .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#111111}
.vh-1-h .trL{background:#111111}
.vh-1-h .hmplus{width:50px;height:50px;margin:-25px 0 0 -25px;background:rgba(17,17,17,.82);color:#eeeeee;box-shadow:inset 0 0 0 1px rgba(238,238,238,.55),0 6px 18px rgba(0,0,0,.45)}
.vh-1-ui{position:absolute;inset:0;z-index:3;pointer-events:none;color:#eeeeee}
.vh-1-ui button{pointer-events:auto}
.vh-1-tp{position:absolute;left:6px;right:6px;top:27px;height:38px;display:flex;justify-content:space-between}
.vh-1-ib{width:38px;height:38px;display:grid;place-items:center;color:#eeeeee;background:none;border:0;cursor:pointer}
.vh-1-bt{position:absolute;left:16px;right:16px;bottom:14px;display:flex;flex-direction:column;align-items:center;gap:11px}
.vh-1-h .hmts{position:relative;width:100%;height:78px;margin:0}
.vh-1-h .hmt{position:absolute;left:0;right:0;top:auto;bottom:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px;padding:0;pointer-events:none}
.vh-1-h .hmt b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font:500 19px/1.28 var(--fsr);color:#f1f1f4;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.vh-1-h .hmt span{font-size:11px;line-height:1.45;color:#d4d4da;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.vh-1-h .hmt small{font-size:9.5px;line-height:1.4;color:#a9a9b3;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.vh-1-ctl{display:flex;align-items:center;gap:11px;pointer-events:none}
.vh-1-rd{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:#eeeeee;border:0;cursor:pointer;
  background:rgba(17,17,17,.42);box-shadow:inset 0 0 0 1px rgba(238,238,238,.30)}
.vh-1-rd.off{opacity:.35;pointer-events:none!important}
.vh-1-ctl .v4-pill>span{min-width:76px;font-size:12.5px}
.vh-1-h .hmdots{display:flex;gap:5px;align-items:center;justify-content:center;height:11px;margin:0}
.vh-1-h .hmdots i{width:4px;height:4px;border-radius:50%;background:rgba(241,241,244,.4);transition:width .15s,background .15s}
.vh-1-h .hmdots i.on{width:11px;border-radius:2px;background:#f1f1f4}
.vh-1-h .hmdots i.pl{width:9px;height:9px;border-radius:0;background:none;color:rgba(241,241,244,.5);display:grid;place-items:center}
.vh-1-h .hmdots i.pl.on{width:9px;color:#f1f1f4}
.vh-1-emp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px}
.vh-1-emp b{font:500 18px/1.3 var(--fsr);color:#f1f1f4;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.vh-1-emp span{font-size:11px;line-height:1.5;color:#d4d4da}
.vh-1-in-st{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.pf.vh-1-h .ph.lt .v4-top{background:#F9F9F9;border-bottom:1px solid #d9d9d9}
.ph.lt .vh-1-ui .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
/* 사무소 정리 */
.vh-1-ar{position:absolute;left:0;right:0;top:24px;bottom:0;z-index:8;background:var(--v4-solid)}
.vh-1-ar .v4-top{top:0}
.vh-1-ar .v4-top .v4-pill{margin-right:4px}
.vh-1-ar .bd{position:absolute;left:12px;right:12px;top:52px;bottom:0}
.vh-1-ar .vh-1-tally{padding:2px 4px 6px}
.vh-1-hint{font-size:11px;line-height:1.5;color:var(--v4-t2);padding:0 4px 10px}
.vh-1-arow{min-height:57px;padding:4px 0 4px 2px;gap:6px}
.vh-1-gr{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t3);flex:none;cursor:grab}
.vh-1-mcv{width:32px;height:43px;flex:none;border:1px solid var(--v4-ln2);line-height:0;box-sizing:border-box}
.vh-1-mcv svg.art{width:30px;height:41px;display:block}
.vh-1-arow .tx b{font:400 12.5px/1.3 var(--fsr)!important}
.vh-1-mo2{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer;flex:none;background:none;border:0}
.vh-1-tail{min-height:46px;display:flex;align-items:center;gap:10px;padding:0 12px;border:1px dashed var(--v4-ln2);color:var(--v4-t2);font-size:11px;margin-top:4px;box-sizing:border-box}
.vh-1-ar .vh-1-mn{position:absolute;right:14px}
/* 펼친 화면(사무소) */
.vh-1-w .hmsw.fbsw{left:213px}
.vh-1-warea{position:absolute;left:213px;width:233px;bottom:16px;z-index:3;display:flex;justify-content:center;align-items:center;gap:11px}
.vh-1-sum{position:absolute;left:446px;right:10px;top:10px;bottom:10px;z-index:3;padding:12px 12px 10px;background:rgba(26,26,26,.72);border:1px solid var(--v4-ln2);display:flex;flex-direction:column;box-sizing:border-box}
.vh-1-sum .vh-1-lib{align-self:flex-end;margin:-8px -8px -6px 0;flex:none;color:var(--v4-t2)}
.vh-1-sum .hmsums{position:relative;height:296px;flex:none}
.vh-1-sum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:3px;opacity:0}
.vh-1-sum .hmsum>b{font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vh-1-sum .hmsum>span.i{font-size:11px;line-height:1.45;color:var(--v4-t2)}
.vh-1-sum .hmsum>small{font-size:9.5px;color:var(--v4-t3)}
.vh-1-sum .vh-1-tally{margin:4px 0 0}
.vh-1-sum .vh-1-sl{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;margin:8px 0 2px}
.vh-1-sum .vh-1-rc{display:flex;align-items:center;min-height:38px;font-size:11px;color:var(--v4-t1);border-bottom:1px solid var(--v4-ln);cursor:pointer}
.vh-1-sum .hmsum .v4-pill{margin-top:auto;align-self:center;pointer-events:auto}
.vh-1-sum .hmjs{display:flex;flex-direction:column}
.vh-1-sum .hmj{display:flex;align-items:center;gap:9px;min-height:38px;height:38px;border:0;border-radius:0;background:none!important;color:var(--v4-t2);
  font:400 11.5px var(--fs);text-align:left;padding:0 8px;cursor:pointer}
.vh-1-sum .hmj.on{color:var(--v4-t1);font-weight:700}
.vh-1-sum .hmj i{width:6px;height:6px;border-radius:50%;flex:none}

/* ═════ 서재 ═════ */
.vh-1-lsc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.vh-1-lsc>.vh-1-tally{padding:0 16px 10px}
.vh-1-cv{display:block;flex:none;border:1px solid var(--v4-ln2);line-height:0}
.vh-1-cv svg.art{display:block}
.vh-1-hero{position:relative;margin:0 13px 14px;background:var(--v4-row);border:1px solid var(--v4-ln);padding:10px 10px 10px 12px;cursor:pointer}
.vh-1-r1{display:flex;gap:12px}
.vh-1-inf{flex:1;min-width:0;padding-top:1px;display:flex;flex-direction:column;gap:3px}
.vh-1-lb{font:700 9.5px var(--fs);color:var(--vh-sub);letter-spacing:.02em} /* 앱 LibraryShelf.kt 299 = labelMedium 굵게 12sp · Cv.colors.subtle */
.vh-1-t{font:400 16px/1.25 var(--fsr);color:var(--v4-t1)}
.vh-1-ch{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-1-me{font-size:9.5px;color:var(--v4-t3);line-height:1.35}
.vh-1-hero .vh-1-tally{font-size:9.5px;margin-top:1px}
.vh-1-hero .vh-1-tally .vh-1-n{margin-right:2px}
.vh-1-q{margin:9px 0 10px;padding:0 0 0 10px;box-shadow:inset 2px 0 0 var(--vh-mk);font:400 11px/1.6 var(--fsr);color:var(--v4-t2)}
.vh-1-q>div{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vh-1-q b{font:600 9.5px var(--fs);color:var(--v4-t1);margin-right:6px}
.vh-1-hd{display:flex;align-items:center;justify-content:space-between;padding:0 6px 0 16px}
.vh-1-hd h3{margin:0;font:400 15px/1.2 var(--fsr);color:var(--v4-t1)}
.vh-1-ac{height:38px;display:flex;align-items:center;gap:2px;padding:0 6px 0 10px;font-size:10.5px;color:var(--v4-t2);cursor:pointer}
.vh-1-shelf{position:relative;display:flex;gap:11px;padding:6px 13px 0;align-items:flex-start}
.vh-1-bk{position:relative;flex:none;cursor:pointer;touch-action:none}
.vh-1-cp{position:relative;display:block;padding:5px 20px 0 1px;font-size:11px;line-height:1.3;color:var(--v4-t1)}
.vh-1-tl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vh-1-st{display:inline-block;vertical-align:-1px;margin-right:2px;color:#C2AE98}
.ph.lt .vh-1-st{color:#76685A}
.vh-1-cp i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.vh-1-mo{position:absolute;right:-12px;top:-4px;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.vh-1-lempty{padding:20px 22px;text-align:center}
.vh-1-lempty b{display:block;font:400 13px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-1-lempty span{display:block;font-size:10px;color:var(--v4-t2);margin-top:4px;line-height:1.5}
.vh-1-first{position:absolute;left:0;right:0;top:74px;bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:30px}
.ph.lt .vh-1-cv,.ph.lt .vh-1-mcv{border-color:#bbbbbb}
.vh-1-pil{position:absolute;left:0;top:0;bottom:0;width:228px;border-right:1px solid var(--v4-ln);display:flex;flex-direction:column}
.vh-1-pil .v4-top{position:relative;top:auto;margin-top:6px}
.vh-1-pil>.vh-1-tally{padding:0 16px 10px}
.vh-1-pil .vh-1-hero{margin:0 12px 12px;flex:1;display:flex;flex-direction:column}
.vh-1-pil .vh-1-r1{flex-direction:column;align-items:flex-start;gap:8px}
.vh-1-pil .vh-1-q>div{-webkit-line-clamp:4}
.vh-1-pil .vh-1-hero .v4-pill{margin-top:auto}
.vh-1-rc2{position:absolute;left:228px;right:0;top:0;bottom:0}
.vh-1-tools{display:flex;justify-content:flex-end;padding:6px 8px 0}
.vh-1-grid{display:grid;grid-template-columns:repeat(3,87px);gap:16px 18px;padding:8px 16px 0}

/* ═════ 개요 ═════ */
.vh-1-ovbg{background:#111111}
.ph.lt .vh-1-ovbg{background:#F9F9F9}
.vh-1-save{display:flex;align-items:center;gap:4px;padding:0 10px 0 4px;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;flex:none}
.vh-1-osc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:6px 13px 84px}
.vh-1-ohd{display:flex;gap:12px;align-items:flex-start}
.vh-1-ocv{position:relative;flex:none;width:88px;margin-top:4px;border:1px solid var(--v4-ln2);line-height:0;cursor:pointer}
.vh-1-ocv svg.art{display:block;width:100%;height:auto}
.vh-1-ocv .pen{position:absolute;right:4px;bottom:4px;width:17px;height:17px;border-radius:50%;background:var(--v4-solid);border:1px solid var(--v4-ln2);display:grid;place-items:center;color:var(--v4-t2)}
.vh-1-ott{flex:1;min-width:0}
.vh-1-ott .t{display:flex;align-items:center;min-height:38px;font:400 20px/1.2 var(--fsr);color:var(--v4-t1);cursor:text}
.vh-1-ott .l{display:flex;align-items:center;min-height:38px;font-size:11.5px;line-height:1.4;color:var(--v4-t2);cursor:text}
.vh-1-ott .l.ph0{color:var(--v4-t3)}
/* 찾기 칸 = 앱 SearchField: 채운 칸(surfaceContainer) · 테 없음 · 포커스는 커서만 */
.vh-1-find{position:relative;display:flex;align-items:center;gap:8px;min-height:42px;margin:12px 0 10px;padding:0 4px 0 12px;background:var(--vh-fill);font-size:11.5px;color:var(--v4-t3);box-sizing:border-box}
.vh-1-find>svg{flex:none;color:var(--v4-t2)}
.vh-1-find .q{color:var(--v4-t1)}
.vh-1-find .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-3px}
.vh-1-find .v4-x{margin-left:auto;color:var(--v4-t2)}
.vh-1-oct{background:var(--v4-row);border:1px solid var(--v4-ln);padding:9px 10px 10px;margin-bottom:12px}
.vh-1-oct .k{font-size:10.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-1-oct .bd2{margin:6px 0 9px;font-size:11px;line-height:1.5;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-1-oct.w{display:flex;align-items:center;gap:14px}
.vh-1-oct.w .bd{flex:1;min-width:0}
.vh-1-oct.w .bd2{white-space:normal;margin:6px 0 0}
.vh-1-cr{min-height:47px;cursor:pointer}
.vh-1-mono{width:26px;height:26px;flex:none;display:grid;place-items:center;border:1px solid var(--v4-ln2);font:400 13px/1 var(--fsr);color:var(--v4-t1)}
.vh-1-mono.ch{width:22px}
.vh-1-gap{height:9px}
.vh-1-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px}
.vh-1-g2 .vh-1-r+.vh-1-r{margin-top:0}
.vh-1-g2>*{margin-bottom:4px}
.vh-1-loading{padding:16px 4px;font-size:11px;color:var(--v4-t2)}
.vh-1-noh{padding-top:34px}
/* 새 문서 시트 — 종류 칸 = 앱 KindCapsule(한 줄 · 칸 고르게 · 고른 칸 = surface 면 + 1dp outline · 40dp) */
.vh-1-ns{max-height:520px;overflow-y:auto;scrollbar-width:none;padding-bottom:14px}
.vh-1-ns::-webkit-scrollbar{display:none}
.vh-1-kc{position:relative;display:flex;gap:1.6px;padding:2.4px;margin-top:12px;background:var(--vh-fill);border-radius:999px}
.vh-1-kc button{flex:1 1 0;min-width:0;height:31.6px;border-radius:999px;background:none!important;border:0;padding:0!important;cursor:pointer;
  font:600 10.3px/1 var(--fs)!important;color:var(--v4-t2)!important;white-space:nowrap}
.vh-1-kc button.x{flex-grow:1.4}
.vh-1-kc button.on{background:var(--vh-sf)!important;box-shadow:inset 0 0 0 1px var(--vh-ol);color:var(--v4-t1)!important}
.vh-1-km{position:absolute;right:0;top:40px;width:150px;padding:4px;z-index:7}
.vh-1-ns .v4-in{margin-top:16px}
.vh-1-ns .v4-in+.v4-in{margin-top:16px}
.vh-1-ns .v4-in .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-1-dd{flex:none;color:var(--v4-t2);margin-right:-4px}
.vh-1-help{font-size:9.5px;color:var(--v4-t3);line-height:1.45;margin-top:5px}
.vh-1-yr{display:flex;gap:8px;align-items:center;margin-top:16px}
.vh-1-yr .v4-in{flex:1;margin:0!important}
.vh-1-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:11.5px;color:var(--v4-t1)}
.vh-1-ck i{width:15px;height:15px;border:1.5px solid var(--v4-t2);display:grid;place-items:center;font-style:normal;font-size:10px;color:#111;box-sizing:border-box}
.ph.lt .vh-1-ck i{color:#fff}
.vh-1-ck.on i{background:var(--vh-acc);border-color:var(--vh-acc)}
/* 펼친 화면(개요) */
.vh-1-wc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.vh-1-wc .v4-top{top:0}
.vh-1-wc .vh-1-osc{top:50px;padding:8px 21px 80px}
.vh-1-wc .vh-1-ocv{width:146px}
.vh-1-wc .vh-1-ott .t{font-size:22px}
"""


# ═══════════════════════════ 공통 ═══════════════════════════
def fig(body, dark=True, cls="", label="", sub="", tag=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vh-1{' ' + cls if cls else ''}", label=label, sub=sub, tag=tag)


def wfig(body, dark=True, cls="", label="", sub="", w=640, h=540):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h)
    return f.replace('class="pf wide"', f'class="pf wide v4 v4g-ink vh-1{" " + cls if cls else ""}"', 1)


def btns(*items):
    return '<div class="vh-1-btns">' + "".join(items) + "</div>"


RPL = '<button type="button" data-vh1r>움직임 다시 보기</button>'


def rpl(f, extra=()):
    """정지 화면의 작은 움직임(메뉴 · 창 · 패널 · 알림)과 수은 막을 다시 재생. 화면에 처음 보일 때도 한 번."""
    return f.replace('class="pf ', 'data-vh1auto class="pf ', 1).replace("</figcaption>", btns(RPL, *extra) + "</figcaption>", 1)


def num(n, cls="", key=""):
    k = f' data-cnt="{key}"' if key else ""
    return f'<span class="vh-1-n{" " + cls if cls else ""}"{k}>{n}</span>'


def tally(*pairs, cls=""):
    out = []
    for p in pairs:
        lab, n = p[0], p[1]
        unit = p[2] if len(p) > 2 else ""
        key = p[3] if len(p) > 3 else ""
        out.append(f'<span class="k">{lab}</span>{num(n, cls, key)}' + (f'<span class="u">{unit}</span>' if unit else ""))
    return '<div class="vh-1-tally">' + "".join(out) + "</div>"


def r(title, sub="", icon=None, end="", cls="", attrs="", n=None, unit="", chev=False, cell=None, two=False):
    if cell is not None:
        ico = cell
    elif icon:
        ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>'
    else:
        ico = ""
    sb = f'<i{" class=two" if two else ""}>{sub}</i>' if sub else ""
    nn = f'<span class="vh-1-rn">{num(n, "w")}<small>{unit}</small></span>' if n is not None else ""
    en = f'<span class="end">{end}</span>' if end else ""
    cv = f'<span class="chv">{ic("chevr", 15, 1.6)}</span>' if chev else ""
    c = "vh-1-r" + (" " + cls if cls else "")
    return f'<div class="{c}" {attrs}>{ico}<span class="tx"><b>{title}</b>{sb}</span>{nn}{en}{cv}</div>'


def menu_panel(rows_html, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn vh-1-mn {cls}"{st}>{rows_html}</div>'


def dim(cls=""):
    return f'<div class="v4-dim {cls}"></div>'


def sheet_head(small, title):
    """시트 제목 — 붓질 띠 없이 2단 머리(위 줄 = 연 화면 · 프로젝트 이름, 앱에 있는 글)."""
    return f'<div class="vh-1-shd"><small>{small}</small><b>{title}</b></div>'


def empty(title, body, actions=""):
    return f'<div class="vh-1-empty"><b>{title}</b><p>{body}</p>{actions}</div>'


def veil(sheet_html, dark=True, hidden=False, cls="", key=""):
    """수은 막 시트 — 묶음 TR.sweep(앱 MercuryVeil 원본)을 시트 자리 크기의 전환 상자에 건다.
    .trB = 시트, .trA = 비움(뒤 화면이 그대로 보임). 막은 이 모듈 JS가 450ms로 직접 돌린다(data-lq2 단추와 무관)."""
    bg, pr = ("#111111", "#eeeeee") if dark else ("#F9F9F9", "#202020")
    h = " vh-1-gone" if hidden else ""
    k = f' data-vk="{key}"' if key else ""
    return (f'<div class="lqt vh-1-vl{h}{" " + cls if cls else ""}" data-tr="sweep"{k} style="--bg:{bg};--prim:{pr};--shc:#000000">'
            f'<div class="trL trA"></div><div class="trL trB">{sheet_html}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')


def pitem(title, icon, on=False, trail=""):
    tr = f'<span class="tr">{trail}</span>' if trail else ""
    return (f'<div class="vh-1-pi{" on" if on else ""}" role="tab" aria-selected="{"true" if on else "false"}">'
            f'<span class="ico">{ic(icon, 17, 1.5)}</span><span class="tx">{title}</span>{tr}</div>')


def lib_panel(cur="서재", perm=False, active=5, fav=4):
    """앱 LibraryPanel(ProjectPanel.kt 211–249) — 반대 색 띠 · Civilight + 짧은 금 선 → 사무소 · 서재 · 즐겨찾기 · 조사 수첩 → 구분선 → 기밀 서고 → 빈 칸 → 웹에 연결 · 설정."""
    def p(t, i, tr=""):
        return pitem(t, i, on=(t == cur), trail=tr)
    inner = ('<div class="nm">Civilight</div><div class="ln"></div>'
             + p("사무소", "hour") + p("서재", "book", f"진행 중 {active}") + p("즐겨찾기", "vh-1-staro", str(fav)) + p("조사 수첩", "vh-1-books")
             + "<hr>" + p("기밀 서고", "lock") + '<span class="vh-1-sp"></span>' + p("웹에 연결", "vh-1-qr") + p("설정", "set"))
    if perm:
        return f'<div class="vh-1-band vh-1-perm">{inner}</div>'
    return f'<div class="v4-pn v4-drw vh-1-band vh-1-drw vh-1-in">{inner}</div>'


SHARED_JS = r"""
window.VH1=window.VH1||(()=>{
  const rm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay=(el,c='vh-1-in')=>{if(!el)return;el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const view=cv=>{const l=L();return l&&cv?l.views.find(x=>x.el===cv):null;};
  const kick=()=>{const l=L();if(l)l.freeze('.vh-1-nil',null);};
  // 내 효과 보기만: 묶음의 data-lq2 「tr:sweep」 · 「tr:hmopen」 단추가 같은 이름의 보기를 함께 돌리므로 id를 바꿔 둔다(만들 때 잡은 TR은 그대로)
  let owned=false;
  const own=()=>{const l=L();if(!l)return false;document.querySelectorAll('.vh-1-vl canvas.lqo,.vh-1-lqt canvas.lqo').forEach(cv=>{const v=view(cv);if(v&&v.id&&!String(v.id).startsWith('vh-1:'))v.id='vh-1:'+v.id;});owned=true;return true;};
  const EMD=t=>{let x=t;for(let i=0;i<8;i++){const cx=3*.05*x*(1-x)**2+3*.1*x*x*(1-x)+x**3-t,d=3*.05*(1-x)**2+6*(.1-.05)*x*(1-x)+3*(1-.1)*x*x;if(Math.abs(d)<1e-6)break;x=Math.min(1,Math.max(0,x-cx/d));}return 3*.7*x*(1-x)**2+3*1*x*x*(1-x)+x**3;};
  // 보기 진행을 직접 돌림(선형 시간 — 묶음 TR이 단계마다 곡선을 줌)
  const drive=(cv,ms,a,b)=>new Promise(res=>{const v=view(cv);if(!v){res(false);return;}const t0=performance.now();v.an={};
    const tick=now=>{const p=Math.min(1,(now-t0)/ms);v.freeze=a+(b-a)*p;v.dirty=true;kick();if(p<1)requestAnimationFrame(tick);else res(true);};requestAnimationFrame(tick);});
  const setAt=(cv,t)=>{const v=view(cv);if(!v)return false;v.an={};v.freeze=t;v.dirty=true;kick();return true;};
  // 큰 효과 ① 수은 막 시트 — 상자 보이기 · 시트는 누를 수 있는 채로 막이 아래에서 올라가며 드러남(450ms)
  const veilOpen=(host,ms=450)=>{if(!host)return Promise.resolve();const cv=host.querySelector('canvas.lqo'),B=host.querySelector('.trB');
    host.classList.remove('vh-1-gone','vh-1-down','vh-1-rmin','vh-1-done');
    if(rm()||!view(cv)){B.style.clipPath='none';setAt(cv,1);host.classList.add('vh-1-done');void host.offsetWidth;host.classList.add('vh-1-rmin');return Promise.resolve();}
    B.style.clipPath='inset(100% 0 0 0)';host.__run=(host.__run||0)+1;const my=host.__run;
    return drive(cv,ms,0,1).then(()=>{if(host.__run===my){B.style.clipPath='none';host.classList.add('vh-1-done');}});};
  const veilClose=(host)=>{if(!host)return;host.__run=(host.__run||0)+1;if(rm()){host.classList.add('vh-1-gone');return;}
    host.classList.add('vh-1-down');setTimeout(()=>{host.classList.add('vh-1-gone');host.classList.remove('vh-1-down');},300);};
  // 큰 효과 ② 먹 번짐 — 누른 곳에서 번진 먹(가장자리를 잡음으로 흔든 원)이 0–330ms 강조 감속으로 덮고, 300–450ms 겹째 사라짐
  let nid=0;
  const ink=(el,box,ox,oy,ms=450)=>new Promise(res=>{if(!el||!box){res();return;}
    const k=box.getBoundingClientRect().width/box.offsetWidth||1,b=box.getBoundingClientRect(),e=el.getBoundingClientRect();
    const x=(e.left-b.left)/k-6,y=(e.top-b.top)/k-6,w=e.width/k+12,h=e.height/k+12;
    el.classList.add('vh-1-inking');
    if(rm()){el.style.transition='opacity 150ms linear';el.style.opacity='0';setTimeout(res,150);return;}
    const id='vh1ink'+(++nid),sx=Math.max(0,Math.min(w,(ox-b.left)/k-x)),sy=Math.max(0,Math.min(h,(oy-b.top)/k-y));
    const R=Math.max(Math.hypot(sx,sy),Math.hypot(w-sx,sy),Math.hypot(sx,h-sy),Math.hypot(w-sx,h-sy))+10;
    const ns='http://www.w3.org/2000/svg',sv=document.createElementNS(ns,'svg');sv.setAttribute('class','vh-1-ink');sv.setAttribute('viewBox',`0 0 ${w} ${h}`);
    sv.style.cssText=`left:${x}px;top:${y}px;width:${w}px;height:${h}px`;
    sv.innerHTML=`<defs><filter id="${id}" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="${nid*7%97}"/>`+
      `<feDisplacementMap in="SourceGraphic" scale="11" xChannelSelector="R" yChannelSelector="G"/></filter></defs>`+
      `<g filter="url(#${id})"><circle class="rim" cx="${sx}" cy="${sy}" r="0" fill="none" stroke="var(--vh-inkrim)" stroke-width="3"/><circle class="f" cx="${sx}" cy="${sy}" r="0" fill="var(--vh-inkc)"/></g>`;
    box.appendChild(sv);const f=sv.querySelector('.f'),rimC=sv.querySelector('.rim'),t0=performance.now();
    const tick=now=>{const t=Math.min(1,(now-t0)/ms),s=EMD(Math.min(1,t/.73)),rr=R*s;f.setAttribute('r',rr.toFixed(1));rimC.setAttribute('r',(rr+1.5).toFixed(1));
      const fo=t<.667?1:1-(t-.667)/.333;sv.style.opacity=fo.toFixed(3);if(t>.667)el.style.opacity=fo.toFixed(3);
      if(t<1)requestAnimationFrame(tick);else{sv.remove();res();}};requestAnimationFrame(tick);});
  const arm=()=>{
    document.querySelectorAll('[data-vh1r]').forEach(b=>b.addEventListener('click',()=>{const f=b.closest('figure');
      f.querySelectorAll('.vh-1-in').forEach(x=>replay(x));f.querySelectorAll('.vh-1-vl[data-vk=auto]').forEach(h=>veilOpen(h));}));
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const f=e.target;f.querySelectorAll('.vh-1-in').forEach(x=>replay(x));
      f.querySelectorAll('.vh-1-vl[data-vk=auto]').forEach(h=>veilOpen(h));io.unobserve(f);}}),{threshold:.45});
    let n=0;const wait=()=>{if(own()||n++>120){document.querySelectorAll('figure[data-vh1auto]').forEach(f=>io.observe(f));return;}requestAnimationFrame(wait);};wait();
    setTimeout(own,800);};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',arm);else arm();
  return {rm,replay,L,view,kick,own,drive,setAt,veilOpen,veilClose,ink,EMD};
})();
"""


# ═══════════════════════════ 사무소 ═══════════════════════════
PROJ = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:41", "palace", 3, 12, "#8FB2F2"),
        ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 23:12", "archive", 2, 9, "#C2AE98"),
        ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#BDB6CF"),
        ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "11월 30일", "lab", 1, 7, "#8F72E6")]
N = len(PROJ)
RECENT_CH = [("2장 · 연회 다음 날", "3장 · 동쪽 회랑", "1장 · 연회"), ("2장 · 감찰관의 장부", "1장 · 미결 서랍"),
             ("2장 · 봉인", "1장 · 회랑"), ("1장 · 녹는점",)]


def stage(lit=1, k=0, static=False, wide_=False):
    hue = HUES[k] if lit else "1,1,1,0"
    cls = "lqst hm6 fb" + (" hmb" if static else "")
    ex = ' data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6"' if wide_ else ""
    bud = 230000 if wide_ else (60000 if static else 160000)
    pon = static and not lit
    pst = ' style="opacity:1;transform:none"' if pon else ""
    return (f'<div class="{cls}" data-bud="{bud}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga" data-bgc="{INK}"{ex}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus{" on" if pon else ""}" data-vh1="new" aria-label="새 프로젝트"{pst}>{ic("plus", 22, 1.6)}</button></div>')


def sw(inner, style=""):
    st = f' style="{style}"' if style else ""
    return (f'<div class="hmsw fbsw" tabindex="0" role="group" aria-roledescription="프로젝트 넘기기" '
            f'aria-label="{PROJ[0][0]}, 즐겨찾기 {N}개 가운데 1번째. 좌우 화살표로 넘기기, Enter로 열기"{st}>{inner}</div>')


def hmt(k, show=False):
    if k < N:
        n, intro, meta = PROJ[k][0], PROJ[k][1], PROJ[k][2]
    else:
        n, intro, meta = "새 프로젝트", "여기서 새 프로젝트를 시작해요", "서재에 넣어 두고, 즐겨찾기하면 여기에 떠요"
    st = ' style="opacity:1"' if show else ""
    return (f'<div class="hmt{" new" if k == N else ""}" data-k="{k}" aria-hidden="{"false" if show else "true"}"{st}>'
            f'<b>{n}</b><span>{intro}</span><small>{meta}</small></div>')


def dots(k=None):
    out = [f'<i data-k="{i}" class="{"on" if i == k else ""}"></i>' for i in range(N)]
    out.append(f'<i class="pl{" on" if k == N else ""}" data-k="{N}">{ic("plus", 9, 2.2)}</i>')
    return '<div class="hmdots" aria-hidden="true">' + "".join(out) + "</div>"


def ctl(k, live=False):
    prev = f'<button type="button" class="vh-1-rd{" off" if k == 0 else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("vh-1-l", 18, 1.6)}</button>'
    nxt = f'<button type="button" class="vh-1-rd{" off" if k >= N else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button>'
    opn = pill("열기", "pr", icon="book", cls="hmgo vh-1-open", attrs='data-vh1="open" style="pointer-events:auto"')
    new = pill("새 프로젝트", "pr", icon="plus", cls="vh-1-newb", attrs='data-vh1="new" style="pointer-events:auto"')
    if live:
        mid = opn + new.replace('class="v4-pill', 'class="vh-1-hide v4-pill', 1)
    else:
        mid = opn if k < N else new
    return f'<div class="vh-1-ctl">{prev}{mid}{nxt}</div>'


def top_icons():
    return (f'<div class="vh-1-tp"><button type="button" class="vh-1-ib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>'
            f'<button type="button" class="vh-1-ib" aria-label="서재">{ic("book", 19, 1.5)}</button></div>')


def home_ui(k=0, live=False, empty_=False, icons=True):
    tp = top_icons() if icons else ""
    if empty_:
        bt = ('<div class="vh-1-bt"><div class="vh-1-emp"><b>사무소가 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div>'
              + pill("서재로", "pr", icon="book", attrs='style="pointer-events:auto"') + "</div>")
    else:
        texts = "".join(hmt(i, show=(i == k)) for i in range(N + 1)) if live else hmt(k, True)
        bt = f'<div class="vh-1-bt"><div class="hmts">{texts}</div>{ctl(k, live)}{dots(None if live else k)}</div>'
    return f'<div class="vh-1-ui">{tp}{bt}</div>'


def new_sheet(small="사무소", hidden=False, typed="", live=False):
    """새 프로젝트 시트(Library.kt 485–530) — 제목 칸 포커스 = M3 primary(OutlinedTextField 기본 색)."""
    h = " vh-1-hide" if hidden else ""
    if typed:
        f1 = f'<div class="v4-in on"><span class="lb">제목</span>{typed}<span class="cur"></span></div>'
    else:
        f1 = '<div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
    act = ' data-vh1="cancel"' if live else ""
    return (f'<div class="v4-dim vh-1-shdim{h}"{act}></div>'
            f'<div class="v4-pn v4-sheet vh-1-sh vh-1-in{h}"><span class="hdl"></span>' + sheet_head(small, "새 프로젝트")
            + f'<div class="vh-1-fl">{f1}<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
            + '<div class="v4-acts half">' + pill("취소", attrs=act) + pill("만들기", "pr", attrs=act) + "</div></div>")


def arrange(hidden=False, open_row=None, removed=None, live=True):
    done = pill("완료", "pr", attrs='data-vh1="done"')
    tb = (f'<div class="v4-top"><button type="button" class="ld" data-vh1="done" aria-label="닫기" style="background:none">{needle_x(18)}</button>'
          f'<span class="tt"><b>사무소 정리</b></span>{done}</div>')
    rows = ""
    for i, t in enumerate(PROJ):
        if removed is not None and i == removed:
            continue
        rows += (f'<div class="vh-1-r vh-1-arow" data-i="{i}"><span class="vh-1-gr">{ic("vh-1-grip", 16, 1)}</span>'
                 f'<span class="vh-1-mcv">{art(t[3], 30, 41)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<button type="button" class="vh-1-mo2" data-amo aria-label="메뉴">{ic("v4_more", 17, 1.6)}</button></div>')
    cnt = N - (1 if removed is not None else 0)
    tail = f'<div class="vh-1-tail">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = menu_panel("", cls="vh-1-amn") if live else ""
    ts = toast("사무소에서 뺐어요", action="되돌리기", cls="vh-1-ats" + (" on vh-1-in" if removed is not None else ""), style="bottom:18px")
    h = " vh-1-hide" if hidden else ""
    op = f' data-open="{open_row}"' if open_row is not None else ""
    return (f'<div class="vh-1-ar{" vh-1-live" if live else ""}{h}"{op}>{tb}<div class="bd">'
            + tally(("즐겨찾기", cnt, "개", "fav"))
            + '<div class="vh-1-hint">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
            f'<div class="vh-1-list">{rows}</div>{tail}</div>{mn}{ts}</div>')


def hph(f, start=0):
    return f.replace('class="ph ', f'data-hmp="fb" data-start="{start}" data-face="0" class="ph hm vh-1-hph ', 1)


def home_live():
    trA = sw(stage(1, 0)) + home_ui(0, live=True)
    trB = '<div class="v4-v v4-s vh-1-ovbg">' + ov_inner() + "</div>"
    body = ('<div class="v4-v v4-s">'
            f'<div class="lqt tr-hmopen vh-1-lqt" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{trB}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            + new_sheet(hidden=True, live=True) + arrange(hidden=True) + "</div>")
    f = fig(body, cls="vh-1-h",
            label="① 사무소 — 기본 (눌러 보기 · 큰 효과 = 「열기」 녹는 전환)",
            sub="무대는 앱 효과 원본(유리 모래시계)을 앱 먹 그대로. 「열기」 → 모래시계가 녹아 처지고 흘러내려 화면을 덮은 뒤 밀려 올라가며 개요가 드러난다 — 앱 HomeMelt 그대로 1800ms(돌아오기 1500ms). "
                "녹는 동안 화면을 누르면 남은 녹기를 3배로 빨리 감는다(앱 값 — 기다림을 줄이는 쪽). 이 화면의 큰 효과는 이것 하나: 넘기기 · ‹ › · 시트 · 정리는 앱 CvMotion 작은 움직임만. "
                "멈춘 화면은 4판 문법 = 아이보리 육각 알약 · 1px 고리 ‹ ›. 무대를 0.5초 길게 누르면 사무소 정리, 끝 칸 「+」 → 시트.")
    f = f.replace("</figcaption>", btns('<button type="button" data-vh1b="back">개요에서 돌아가기(거꾸로 1500)</button>') + "</figcaption>", 1)
    return hph(f)


def home_sheet():
    body = '<div class="v4-v v4-s">' + sw(stage(0, N, static=True)) + home_ui(N) + new_sheet() + "</div>"
    return rpl(fig(body, cls="vh-1-h", label="② 시트 — 끝 칸 → 「새 프로젝트」 (수은 막 없음)",
                   sub="끝 칸(빛 꺼짐 · 「+」 · 「새 프로젝트」 알약 · › 꺼짐)에서 누르면. 사무소의 큰 효과는 「열기」 하나라 이 시트에는 수은 막을 걸지 않고 앱 시트 움직임만(오름 300ms 강조 감속, 덮개 200ms). "
                       "판 #1a1a1a + 위 1px 테, 제목 = 2단 머리(「사무소」 / 「새 프로젝트」 — 띠 없음). 제목 칸 포커스 = 앱 primary 흰 테 + 라벨 테에 얹힘(OutlinedTextField 기본, Library.kt 509). 취소(먹 · 테 #8c8c8c) | 만들기(아이보리) 반반 38px."))


def home_arrange():
    body = '<div class="v4-v v4-s">' + arrange(open_row=0) + "</div>"
    return rpl(fig(body, cls="vh-1-h", label="③ 메뉴 — 사무소 정리 ⋮ (눌러 보기)",
                   sub="위 막대 = 바늘 ✕ · 「사무소 정리」 · 아이보리 「완료」. 부제 「즐겨찾기 4개」는 목록 위 큰 숫자(26px) — 값은 누른 순간 바뀐다(미끄러짐 없음). 줄 57px(72dp) = 짙은 반투명 행 + 1px 테. "
                       "⋮ → 판 메뉴 150ms 표준(첫 줄은 「앞으로 옮기기」 꺼짐 .38). 「즐겨찾기에서 빼기」 → 줄이 바로 빠지고 괘선 알림 「사무소에서 뺐어요 · 되돌리기」(앱 그대로 — 묻지 않음, 큰 효과 없음).",
                   tag="(새 효과) 괘선 그어짐 300"))


def home_removed():
    body = '<div class="v4-v v4-s">' + arrange(removed=2, live=False) + "</div>"
    return rpl(fig(body, cls="vh-1-h", label="④ 확인 창 자리 — 사무소는 알림 + 되돌리기",
                   sub="사무소에는 확인 창이 없다(앱 그대로, HomeArrange.kt 141–145 — 되돌릴 수 있어 묻지 않음). 뺀 뒤: 「즐겨찾기 3개」 · 줄 셋 · 괘선 사이 알림(위 · 아래 1px 괘선이 가운데에서 양쪽으로 300ms 표준 · 가운데 마름모) + 「되돌리기」 먹 알약. 앱처럼 길게 머문다. "
                       "확인 창 문법(붓질 띠 제목)은 서재 영구 삭제 · 개요 분류 삭제에서.",
                   tag="(새 효과) 괘선 그어짐 300"))


def home_empty():
    body = '<div class="v4-v v4-s">' + sw(stage(0, N, static=True)) + home_ui(empty_=True) + "</div>"
    return fig(body, cls="vh-1-h", label="⑤ 빈 상태 — 즐겨찾기가 없는 사무소",
               sub="빛 꺼진 무대 가운데 「+」(앱 그대로), 아래 세리프 「사무소가 비어 있어요」 18px + 안내 11px + 아이보리 「서재로」. ‹ › · 점 줄 · 숫자 없음(셀 것이 없음). 그림을 더하지 않았다. 녹는 전환은 열 프로젝트가 없어 일어나지 않는다.")


def home_light():
    tb = top("사무소", lead="menu", right=("book",))
    st = '<div class="vh-1-in-st">' + sw(stage(1, 1, static=True)) + home_ui(1, icons=False) + "</div>"
    body = '<div class="v4-v v4-s">' + tb + st + "</div>"
    return fig(body, dark=False, cls="vh-1-h", label="⑥ 밝게 — 「무대 안」 배치",
               sub="앱은 밝은 테마에서도 무대가 먹이다(StageInk). 테마를 따르는 곳은 「무대 안」 배치의 위 막대뿐 — 바탕 #F9F9F9 + 아래 1px #d9d9d9(≡ · 「사무소」 · 서재). 루트 화면이라 위 줄 없이 한 줄(앱 글 그대로). 무대 위 부품 · 녹는 전환은 어둡게와 같다.")


def home_wide():
    sums = ""
    for k in range(N + 1):
        if k < N:
            n, intro, d, _cv, ch, wk, _c = PROJ[k]
            rc = "".join(f'<div class="vh-1-rc vh-1-tap"><span class="vh-1-dia">{c}</span></div>' for c in RECENT_CH[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><b>{n}</b>'
                     f'<span class="i">{intro}</span><small>{d}</small>'
                     + tally(("원고", ch, "장"), ("위키", wk))
                     + f'<div class="vh-1-sl">최근에 쓴 곳</div>{rc}' + pill("열기", "pr", icon="book") + "</div>")
        else:
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="true"><b>새 프로젝트</b>'
                     '<span class="i">여기서 새 프로젝트를 시작해요</span><small>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</small>'
                     + pill("새 프로젝트", "pr", icon="plus") + "</div>")
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i style="background:{PROJ[k][6]}"></i>{PROJ[k][0]}</button>' for k in range(N))
    summ = (f'<div class="vh-1-sum"><span class="vh-1-ib vh-1-lib">{ic("book", 18, 1.5)}</span>'
            f'<div class="hmsums">{sums}</div><div class="vh-1-sl">프로젝트 바로 가기</div><div class="hmjs">{jump}</div></div>')
    area = (f'<div class="vh-1-warea"><button type="button" class="vh-1-rd off" data-hm="prev" aria-label="이전 프로젝트">{ic("vh-1-l", 18, 1.6)}</button>'
            f'{dots()}<button type="button" class="vh-1-rd" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button></div>')
    body = ('<div class="v4-v v4-s vh-1-w">' + sw(stage(1, 0, wide_=True), style="left:213px")
            + lib_panel("사무소", perm=True) + summ + area + "</div>")
    f = wfig(body, cls="vh-1-h", label="⑦ 펼친 화면(폴드8 안쪽) — 앱 패널 · 무대 · 옆 요약 (눌러 보기)",
             sub="앱 그대로 왼쪽 패널(LibraryPanel)이 늘 보인다 — 반대 색 띠(어둡게 = 밝은 띠 #eeeeee), 지금 「사무소」 = 보라 막대 3dp + 옅은 면 #D7D5E4 + 굵게, 줄 46px. "
                 "오른쪽 요약 판(반투명 먹 + 1px 테): 「원고 N장 · 위키 N」 = 큰 숫자, 「최근에 쓴 곳」 장 셋 = ◆ 줄 38px, 아이보리 「열기」. 「프로젝트 바로 가기」 지금 = 굵게(앱 그대로 — 남청 띠 없음). 「열기」의 녹는 전환은 ①에서 볼 수 있고, 이 그림에서는 넘기기 · ‹ › · 바로 가기만 눌러 볼 수 있다.")
    return f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph hm vh-1-hph ', 1)


HOME_JS = ("<script>" + SHARED_JS + r"""
document.addEventListener('DOMContentLoaded',()=>{
  const MAP={'유리등 항로':'은빛 궁전의 밤','소금 공국 연대기':'왕립 감찰원 기록','잿빛 정원의 아이들':'동쪽 회랑의 편지','등대지기 노트':'실버리움 연구 노트'};
  const fix=s=>{let o=s||'';for(const k in MAP)o=o.split(k).join(MAP[k]);return o;};
  const P=__PROJ__, N=P.length;
  const fill=(ph,k)=>{ph.querySelectorAll('.vh-1-ovn').forEach(x=>x.textContent=P[k][0]);ph.querySelectorAll('.vh-1-ovi').forEach(x=>x.textContent=P[k][1]);
    ph.querySelectorAll('.trB .vh-1-ocv svg.art').forEach(x=>{const t=document.createElement('template');t.innerHTML=P[k][2];x.replaceWith(t.content.firstElementChild);});};
  // 「열기」 녹는 전환 — 앱 원본 TR.hmopen. 내 보기만 돌린다(묶음이 붙인 「녹는 동안 누르면 3배 빨리 감기」는 그대로 산다)
  const melt=(ph,back)=>{const l=VH1.L(),cv=ph.querySelector('.vh-1-lqt canvas.lqo'),v=VH1.view(cv);if(!v)return;VH1.own();
    const at=v.t||0;if(back&&at<.5)return;if(!back&&at>.5)return;v.freeze=null;
    if(VH1.rm()){const h=ph.querySelector('.vh-1-lqt');h.style.transition='opacity 150ms linear';h.style.opacity='0';
      setTimeout(()=>{v.an={m:{t0:-1e9,dur:1,rev:!!back}};v.dirty=true;VH1.kick();h.style.opacity='1';},150);return;}
    const d=back?1500:1800;v.an={m:{t0:performance.now(),dur:d,rev:!!back}};v.dirty=true;VH1.kick();
    setTimeout(()=>{v.dirty=true;VH1.kick();},d+60);};
  document.querySelectorAll('[data-vh1b=back]').forEach(b=>b.addEventListener('click',()=>{const ph=b.closest('figure').querySelector('.ph');if(ph)melt(ph,true);}));
  document.querySelectorAll('.ph.vh-1-hph').forEach(ph=>{
    const sw=ph.querySelector('.hmsw');
    const tidy=()=>{if(sw){const a=sw.getAttribute('aria-label'),b=fix(a);if(a!==b)sw.setAttribute('aria-label',b);}
      const lv=ph.querySelector('.hmlive');if(lv){const t=fix(lv.textContent);if(t!==lv.textContent)lv.textContent=t;}};
    if(sw)new MutationObserver(tidy).observe(sw,{attributes:true,attributeFilter:['aria-label']});
    const lv=ph.querySelector('.hmlive');if(lv)new MutationObserver(tidy).observe(lv,{childList:true,characterData:true,subtree:true});tidy();
    const cur=()=>{const t=ph.querySelector('.hmt[aria-hidden="false"],.hmsum[aria-hidden="false"]');return t?+t.dataset.k:0;};
    const js=[...ph.querySelectorAll('.hmj')];let last=-1;
    const sync=()=>{const k=cur();if(k===last)return;last=k;
      ph.querySelectorAll('[data-hm=prev]').forEach(b=>b.classList.toggle('off',k===0));
      ph.querySelectorAll('[data-hm=next]').forEach(b=>b.classList.toggle('off',k>=N));
      ph.querySelectorAll('.vh-1-open').forEach(b=>b.classList.toggle('vh-1-hide',k>=N));
      ph.querySelectorAll('.vh-1-newb').forEach(b=>b.classList.toggle('vh-1-hide',k<N));
      js.forEach((j,i)=>j.classList.toggle('on',i===k));};
    ph.querySelectorAll('.hmt,.hmsum').forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));
    sync();
    const sh=ph.querySelector('.vh-1-sh'),shd=ph.querySelector('.vh-1-shdim'),ar=ph.querySelector('.vh-1-ar');
    const sheet=on=>{if(!sh)return;if(on){sh.classList.remove('vh-1-hide');shd.classList.remove('vh-1-hide');VH1.replay(sh);VH1.replay(shd);}
      else{sh.classList.add('vh-1-hide');shd.classList.add('vh-1-hide');}};
    const openAr=()=>{if(ar)ar.classList.remove('vh-1-hide');};
    ph.addEventListener('click',e=>{const b=e.target.closest('[data-vh1]');if(!b)return;const a=b.dataset.vh1;
      if(a==='new')sheet(true);
      else if(a==='cancel')sheet(false);
      else if(a==='done'&&ar&&ph.querySelector('.lqt'))ar.classList.add('vh-1-hide');
      else if(a==='open'){const k=cur();if(k>=N)return;fill(ph,k);melt(ph,false);}});
    if(sw)ph.addEventListener('keydown',e=>{if(e.key!=='Enter'||e.target!==sw)return;e.preventDefault();e.stopPropagation();const k=cur();
      if(k>=N){sheet(true);return;}fill(ph,k);melt(ph,false);},true);
    if(sw&&ar){let lp=null,x0=0,y0=0;
      sw.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;x0=e.clientX;y0=e.clientY;clearTimeout(lp);lp=setTimeout(()=>{lp=null;openAr();},500);});
      sw.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-x0,e.clientY-y0)>8){clearTimeout(lp);lp=null;}});
      ['pointerup','pointercancel'].forEach(t=>sw.addEventListener(t,()=>{clearTimeout(lp);lp=null;}));}
  });
  const MI=__MI__;
  document.querySelectorAll('.vh-1-ar.vh-1-live').forEach(ar=>{
    const list=ar.querySelector('.vh-1-list'),mn=ar.querySelector('.vh-1-amn'),ts=ar.querySelector('.vh-1-ats'),cnt=ar.querySelector('[data-cnt=fav]');
    let open=null,undo=null,tt=null;
    const rows=()=>[...list.querySelectorAll('.vh-1-arow')];
    const li=(a,t,i,off)=>`<div class="vh-1-r${off?' off':''}" data-act="${a}"><span class="ico">${MI[i]}</span><span class="tx"><b>${t}</b></span></div>`;
    const close=()=>{mn.classList.remove('on');open=null;};
    const show=r=>{const rs=rows(),i=rs.indexOf(r);open=r;
      mn.innerHTML=li('up','앞으로 옮기기','up',i===0)+li('dn','뒤로 옮기기','dn',i===rs.length-1)+li('lib','서재에서 보기','book')+'<hr>'+li('rm','즐겨찾기에서 빼기','star');
      mn.classList.add('on');VH1.replay(mn);
      const k=ar.getBoundingClientRect().width/ar.offsetWidth,rr=r.getBoundingClientRect(),a=ar.getBoundingClientRect();
      let top=(rr.bottom-a.top)/k-6;const h=mn.offsetHeight;if(top+h>ar.offsetHeight-8)top=(rr.top-a.top)/k-h+6;mn.style.top=top+'px';};
    const count=()=>{if(cnt)cnt.textContent=rows().length;};
    const say=()=>{ts.classList.add('on');VH1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},10000);};
    ar.addEventListener('click',e=>{
      const m=e.target.closest('[data-amo]'),a=e.target.closest('[data-act]'),u=e.target.closest('.vh-1-ats .v4-pill');
      if(a&&open){const r=open,v=a.dataset.act;close();
        if(v==='up'&&r.previousElementSibling)list.insertBefore(r,r.previousElementSibling);
        if(v==='dn'&&r.nextElementSibling)list.insertBefore(r.nextElementSibling,r);
        if(v==='rm'){undo={r,next:r.nextElementSibling};r.remove();count();say();}
        return;}
      if(m){show(m.closest('.vh-1-arow'));return;}
      if(mn.classList.contains('on')){close();return;}
      if(u&&undo){list.insertBefore(undo.r,undo.next);undo=null;count();ts.classList.remove('on');}
    });
    if(ar.dataset.open!=null)requestAnimationFrame(()=>show(rows()[+ar.dataset.open]));
  });
});
</script>""")

HOME_REF = [
    ("바탕 · 무대", "앱 효과 원본(유리 모래시계)을 앱 먹 #111111 그대로 — 화면 끝까지", "바탕 남흑(5곳)은 쓰지 않음 — H는 앱 먹", "무대 · 빛 색 · 끝 칸 빛 꺼짐 · 넘기기 320ms · ‹ › 420ms(Home.kt · core/effects)"),
    ("큰 효과", "「열기」 녹는 전환 1800 · 돌아오기 1500 · 녹는 동안 누르면 3배 빨리 감기", "트레일러 S1 「은이 방 전체를 덮으며 다음 장면」(sp-motion-vfx.md 1.1)", "HomeMelt 그대로(melt/HomeMelt.kt 166–222) — 길이 · 곡선 · 빨리 감기 바꾸지 않음"),
    ("‹ › · 점 줄", "1px 고리 38px 원(꺼짐 .35) · 점 줄 앱 그대로", "아이콘 탭 줄 지금 = 고리: 설정 · 의뢰 · 캐릭터 — 3", "RoundIcon 48dp · PageDots(8칸 넘으면 「2 / 9」)"),
    ("열기 · 새 프로젝트 · 서재로", "아이보리 육각 알약 38px", "뽑기 · 관찰 · 의뢰 「추적 취소」 · 확인 창 · 가상 실험 — 5", "StageButton 자리 · 글 · 아이콘"),
    ("새 프로젝트 시트", "판 · 2단 머리(띠 없음) · primary 흰 테 · 먹 | 아이보리 알약 · 막 없음", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "제목 · 한 줄 소개 · 취소 | 만들기 · 포커스 색(Library.kt 485–530)"),
    ("사무소 정리", "짙은 반투명 행 57px · 「즐겨찾기 N개」 큰 숫자 · 바늘 ✕", "짙은 행 — 3 · 큰 숫자 — 7 · 바늘 ✕ — 3+", "제목 · 부제 · 안내 · 메뉴 넷 · 꺼짐 조건 · 알림(HomeArrange.kt)"),
    ("알림", "괘선 사이 알림(괘선 300 표준) + 먹 알약", "토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "「사무소에서 뺐어요 · 되돌리기」 · 길게"),
    ("펼친 화면", "앱 LibraryPanel(반대 색 띠 · 보라 막대) · 요약 판 큰 숫자 · ◆ 「최근에 쓴 곳」 · 바로 가기 지금 = 굵게", "큰 숫자 — 7 · ◆ 조사 목록 · 일정 · 확률 창 · 의뢰 — 4", "패널 · 요약 판 구성 · 지금 표시(ProjectPanel.kt 211–249 · Home.kt 752–877)"),
]

HOME_SPEC = [
    ("무대 위 ≡ · 서재", "38px(48dp) · 아이콘 19px(24dp)", "—", "—"),
    ("‹ ›", "38px 원 · 1px 테 rgba(238,238,238,.30) · 속 rgba(17,17,17,.42) · 간격 11px(14dp)", "꺼짐 .35 · 눌림 밝기 .9", "넘기기 320 · ‹ › 420(앱)"),
    ("「열기」 녹는 전환", "화면 전체 · 앱 셰이더 원본", "녹는 동안 누름 = 남은 녹기 3배 빨리", "1800ms(녹기 0–850 · 덮음 · 밀려 올라감 1400–1800) · 돌아오기 1500 · 동작 줄이기 = 150ms 교차 페이드"),
    ("시트", "판 #1a1a1a · 위 테 1px · 안쪽 8 · 16 · 16px · 2단 머리 9px / 17px 세리프 · 칸 사이 13px", "포커스 = primary #eeeeee / #202020 1px + 안 .6px · 라벨 9px", "오름 300ms 강조 감속(0.05, 0.7, 0.1, 1) · 덮개 200 · 동작 줄이기 = 즉시"),
    ("정리 줄", "57px(72dp) · 손잡이 38×46 · 표지 32×43 · ⋮ 38×46 · 행 사이 4px", "꺼진 메뉴 줄 .38", "—(앱 그대로 즉시)"),
    ("큰 숫자(머리 셈)", "가는 세리프(굵기 200) 26px · 1단 글색(H 부품과 같음) · 라벨 10px · 세는 말 9.5px", "—", "값은 누른 순간 바뀜(움직임 없음)"),
    ("판 메뉴", "폭 176px · 안쪽 4px · 줄 38px(앱 48dp) · 그림자 0 14 30 .5", "꺼짐 .38", "150ms 표준(0.2, 0, 0, 1) 4px 내려오며 페이드"),
    ("괘선 알림", "높이 ≥ 38px · 위 · 아래 1px(양 끝 옅게) + 가운데 마름모 5px · 글 11.5px", "「되돌리기」 먹 알약 38px", "나타남 150 투명도 · 괘선 300 표준 · 길게(10초)"),
    ("펼친 패널(앱)", "폭 213px(270dp) · 이름 세리프 굵게 17px · 금 선 38×1 · 줄 46px · 아이콘 17px · 글 12.5px", "지금 = 막대 2.4px #4B3AA6 / #C4B8F4 + 면 #D7D5E4 / #3A3842 + 굵게", "—"),
]

HOME_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 서재 · ‹ › · 알약 38px · 「+」 50px · 정리 줄 57px · ⋮ 38×46 · 메뉴 줄 38px · 패널 줄 46px", "메뉴 줄 38px = 앱 48dp"),
    ("사용성", "글 · 대비", "제목 19px · 소개 11px · 날짜 9.5px. 먹 위 #a9a9b3 약 8 : 1 · 3단 #9a9aa3 판 위 약 6 : 1 · 밝은 띠 위 #111111 약 16 : 1", "빛 위 글은 측정 못 함(빛 고리 아래 어두운 곳 + 그림자)"),
    ("사용성", "흐름 · 손가락 자리", "위 아이콘 · 아래 ‹ 열기 › · 길게 = 정리 · 끝 칸 「+」 앱 그대로", "부제 「즐겨찾기 N개」만 목록 위 숫자 줄로"),
    ("사용성", "기다림", "「열기」 1800 = 앱과 같음(늘지 않음) · 녹는 동안 누르면 빨리 감기(앱) · 시트 · 메뉴 · 알림은 누른 순간 쓸 수 있음", "개요가 쓸 수 있게 되는 시각은 앱 onCovered와 같음"),
    ("사용성", "동작 줄이기", "녹는 전환 = 150ms 교차 페이드 · 시트 · 메뉴 · 알림 · 괘선 = 즉시", "body.rm · prefers-reduced-motion"),
    ("난잡함", "큰 효과 수(한 화면)", "1 — 「열기」 녹는 전환만. 시트 · 정리에는 큰 효과 없음", "같은 화면에서 겹칠 수 없음(녹는 동안 다른 단추는 덮임)"),
    ("난잡함", "장식 종류(한 화면)", "① 알약 · 고리 = 2 / 정리: 행 · 큰 숫자 · 괘선 알림 · 바늘 ✕ = 4 / 펼침: 큰 숫자 · ◆ · 알약 = 3", "본문 영역 장식 없음"),
    ("난잡함", "금 · 남청 · 보라", "금: 패널 금 선 1 / 남청: 0 / 보라: 펼침 패널 지금 막대 1", "모래시계 빛 · 바로 가기 점은 앱 효과 색"),
    ("성능", "폴드8", "무대 · 녹는 전환 = 앱 원본과 같은 셰이더(이미 앱에 있음)", "미측정(이 시안에서 새로 잰 값 없음)"),
]


# ═══════════════════════════ 서재 ═══════════════════════════
RECENT = "p1"
BOOKS = [
    {"id": "p1", "t": "은빛 궁전의 밤", "k": "palace", "d": "오늘 9:41", "fav": True, "arch": False},
    {"id": "p2", "t": "왕립 감찰원 기록", "k": "archive", "d": "어제 23:12", "fav": True, "arch": False},
    {"id": "p3", "t": "동쪽 회랑의 편지", "k": "letters", "d": "12월 14일", "fav": True, "arch": False},
    {"id": "p4", "t": "실버리움 연구 노트", "k": "lab", "d": "11월 30일", "fav": True, "arch": False},
    {"id": "p5", "t": "회색 탑의 겨울", "k": "silver", "d": "11월 21일", "fav": False, "arch": False},
    {"id": "p6", "t": "유리 정원 초고", "k": "cabinet", "d": "10월 2일", "fav": False, "arch": True},
]
CW, CH_ = 80, 106


def cover(kind, w, h):
    return f'<span class="vh-1-cv">{art(kind, w, h)}</span>'


def book(b, w=CW, h=CH_, writing=False):
    st = f'<span class="vh-1-st">{ic("vh-1-starf", 10, 1.2)}</span>' if b["fav"] else ""
    wr = '<span class="vh-1-dot" style="display:inline-block;margin-left:4px;vertical-align:-1px"></span>' if writing else ""
    return (f'<div class="vh-1-bk" data-id="{b["id"]}" style="width:{w + 2}px">{cover(b["k"], w, h)}'
            f'<span class="vh-1-cp"><span class="vh-1-tl">{st}{b["t"]}{wr}</span><i>{b["d"]}</i>'
            f'<span class="vh-1-mo" data-mo aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></span></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def lib_hero(pillar=False):
    cvw = 96 if pillar else 68
    q = ('<div class="vh-1-q"><div><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>')
    return (f'<div class="vh-1-hero vh-1-tap" data-hero><div class="vh-1-r1">{cover("palace", cvw, int(cvw * 4 / 3))}'
            '<div class="vh-1-inf"><span class="vh-1-lb">이어 쓰기</span><span class="vh-1-t">은빛 궁전의 밤</span>'
            '<span class="vh-1-ch"><span class="vh-1-dot"></span>2장 · 연회 다음 날</span>'
            '<span class="vh-1-me">오늘 9:41</span>' + tally(("원고", 3, "장"), ("위키", 12), cls="w s") + '</div></div>'
            + q + pill("이어 쓰기", "pr", icon="quill", cls="wd") + "</div>")


def lib_head(tab=0, active=5, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="vh-1-hd"><h3>{t}</h3><span class="vh-1-ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div>'


def lib_top():
    return top("서재", small="CIVILIGHT", lead="menu", right=("vh-1-fopen",))


def lib_counts(a=5, rr=1):
    return tally(("진행 중", a, "", "act"), ("보관", rr, "", "arc"))


def lib_sheet_html(typed=""):
    f1 = (f'<div class="v4-in on"><span class="lb">제목</span>{typed}<span class="cur"></span></div>' if typed else
          '<div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>')
    return ('<div class="v4-pn v4-sheet vh-1-sh"><span class="hdl"></span>' + sheet_head("서재", "새 프로젝트")
            + f'<div class="vh-1-fl">{f1}<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
            + '<div class="v4-acts half">' + pill("취소", attrs='data-vh1="close"') + pill("만들기", "pr", attrs='data-vh1="close"') + "</div></div>")


def library_body(tab=0, extra="", fab_live=False):
    fab = pill("새 프로젝트", "pr", icon="plus", cls="vh-1-fab", attrs='data-vh1="sheet"' if fab_live else "")
    return ('<div class="v4-v v4-s">' + lib_top() + '<div class="vh-1-lsc">' + lib_counts()
            + lib_hero() + lib_head(tab) + f'<div class="vh-1-shelf">{shelf_books(tab)}</div></div>'
            + fab + extra + "</div>")


def lib_menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(r("즐겨찾기 해제" if fav else "즐겨찾기에 추가", icon=("vh-1-starf" if fav else "vh-1-staro"), attrs='data-act="fav"'))
    rows.append(r("이름 · 소개 수정", icon="vh-1-edit", attrs='data-act="ren"'))
    rows.append(r("파일로 내보내기", icon="vh-1-export", attrs='data-act="exp"'))
    if not archived:
        rows.append(r("보관", icon="vh-1-arch", attrs='data-act="arc"'))
    else:
        rows.append(r("되돌리기", icon="vh-1-unarch", attrs='data-act="res"'))
        rows.append(r("삭제", icon="vh-1-del", cls="dg", attrs='data-act="del"'))
    return "".join(rows)


def lib_live_extra(dark=True, open_id=""):
    od = f' data-open="{open_id}"' if open_id else ""
    return (menu_panel("", cls="vh-1-lmn")
            + toast("「회색 탑의 겨울」을 보관했어요", action="되돌리기", cls="vh-1-lts")
            + f'<div class="v4-dim vh-1-shdim vh-1-hide" data-vh1="close"></div>'
            + veil(lib_sheet_html(), dark=dark, hidden=True, key="lib") + f'<i class="vh-1-nil" hidden{od}></i>')


def lib_live():
    return fig(library_body(0, lib_live_extra(), fab_live=True), cls="vh-1-live vh-1-l",
               label="① 서재 — 기본 (눌러 보기 · 큰 효과 둘: 보관 먹 번짐 · 시트 수은 막)",
               sub="멈춘 화면 = 2단 머리(「CIVILIGHT」 / 「서재」) · 「진행 중 5 · 보관 1」 큰 숫자 · 이어 쓰기 판(지금 항목 표시 없음 — 앱 그대로) · 떠 있는 아이보리 알약. "
                   "⋮(또는 표지 길게) → 판 메뉴 150ms → 「보관」: 누른 순간 숫자 5 → 4 · 1 → 2와 괘선 알림 「…를 보관했어요 · 되돌리기」가 바뀌고, 책은 ⋮ 자리에서 번진 먹에 덮여 450ms에 사라진다(새 효과). "
                   "「새 프로젝트」 → 시트가 수은 막을 타고 아래에서 올라온다(앱 수은 막 셰이더, 시트 자리만 450ms). 둘은 다른 동작에서만 나고, 먹 번짐 중에 시트를 열면 번짐을 끝 그림으로 넘겨 겹치지 않는다.",
               tag="(새 효과) 먹 번짐 · 시트 수은 막")


def lib_sheet():
    body = library_body(0, dim("vh-1-in") + veil(lib_sheet_html(typed="은빛"), key="auto"))
    return rpl(fig(body, cls="vh-1-l", label="② 시트 — 「새 프로젝트」가 수은 막을 타고 (막 다시 보기 · 반에서 멈춤)",
                   sub="시트 자리 크기의 전환 상자에 앱 MercuryVeil(수은 막) 셰이더 원본을 걸어 450ms(앱 화면 전환은 760ms — 짧고 작게 다시 씀). 아래에서 은 띠가 올라가며 그 아래로 시트가 드러나고, 띠는 시트 위 가장자리에서 빠져나간다. "
                       "덮개는 앱 그대로 200ms. 막은 누를 수 없는 겹이라 시트는 0ms부터 눌리고 글쇠판 포커스는 앱처럼 120ms에. 시트 = 2단 머리 「서재 / 새 프로젝트」 · 제목 칸 「은빛」 입력 중(primary 흰 테) · 취소 | 만들기. "
                       "닫힘 = 앱 시트 내림 300ms 강조 가속(막 없음).",
                   tag="(새 효과) 시트 수은 막 450"),
               extra=('<button type="button" data-vh1half>막 반(225ms)에서 멈춤</button>',))


def lib_menu():
    extra = lib_live_extra(open_id="p4")
    return fig(library_body(0, extra, fab_live=True), cls="vh-1-live vh-1-l",
               label="③ 메뉴 — 진행 중 책 ⋮ (「보관」을 눌러 먹 번짐 보기)",
               sub="「실버리움 연구 노트」 ⋮ 메뉴가 열린 모습 = 즐겨찾기 해제 · 이름 · 소개 수정 · 파일로 내보내기 · 보관(앱 Library.kt 458–472). 판 #1a1a1a + 1px 테 + 그림자, 줄 38px(48dp), 150ms 표준. "
                   "「보관」 → 먹이 ⋮ 자리에서 0–330ms 강조 감속으로 번져 책(표지 · 제목)을 덮고 300–450ms에 걷히며 사라진다. 어둡게는 먹 = 바탕색이라 책이 바탕에 스며드는 모양, 가장자리에 옅은 번짐 테 1.5px. 「되돌리기」 = 즉시 제자리(앱).",
               tag="(새 효과) 먹 번짐 450")


def lib_delete():
    d = ('<div class="v4-pn v4-dlg vh-1-dlg vh-1-in">' + band("「유리 정원 초고」를 삭제할까요?", sm=True)
         + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n'
           '남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
         + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + "</div></div>")
    return rpl(fig(library_body(1, dim("vh-1-in") + d), cls="vh-1-l",
                   label="④ 확인 창 — 영구 삭제 (붓질 띠는 여기 한 곳)",
                   sub="보관 책장 ⋮ › 삭제. 판 #1a1a1a + 1px 테 + 그림자 · 제목 뒤 남청 붓질 띠 15px(H에서 띠가 나오는 유일한 자리). 단추 자리 앱 그대로 오른쪽 아래 「취소」 · 「영구 삭제」(먹 + 붉은 글, 칠하지 않음). "
                       "창 = 앱 작은 움직임 300ms 강조 감속(0.96 → 1배 + 페이드) · 닫힘 150 · 덮개 200. 삭제는 되돌릴 수 없는 일이라 큰 효과를 걸지 않았다(먹 번짐은 되돌릴 수 있는 보관에만). 글은 Library.kt 396–404."))


def lib_empty():
    acts = '<div class="v4-acts">' + pill("새 프로젝트", "pr", cls="wd") + pill("예시 세계 만들기", cls="wd") + "</div>"
    body = ('<div class="v4-v v4-s">' + lib_top()
            + '<div class="vh-1-first">' + empty(
                "첫 세계를 만들어 보세요",
                "프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>"
                "처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.", acts)
            + "</div></div>")
    return fig(body, cls="vh-1-l", label="⑤ 빈 상태 — 첫 실행",
               sub="앱 EmptyState 그대로 = 명조 제목 16px + 안내 11px + 두 단추(그림 없음). 숫자 줄 없음(앱: 진행 중 + 보관 > 0일 때만) · 떠 있는 단추 없음. 「새 프로젝트」를 누르면 ②와 같은 수은 막 시트.")


def lib_light():
    return fig(library_body(0, lib_live_extra(dark=False), fab_live=True), dark=False, cls="vh-1-live vh-1-l",
               label="⑥ 밝게 (눌러 보기 — 먹 번짐 · 수은 막 밝은 판)",
               sub="바탕 #F9F9F9 · 행 #FFFFFF + 1px #d9d9d9 · 판 #fcfcfc · 3단 글 #6b6b6b(약 5 : 1). 별 · 쓰는 중 점 · 인용 금 선 = 앱 밝은 금. 아이보리 주 단추는 바탕과 붙어 먹 알약 + 아이보리 글로(키트). "
                   "밝게의 먹 번짐 = 진짜 먹 #202020이 번져 덮은 뒤 걷힘(짧게 어두운 얼룩이 보임), 수은 막은 밝은 바탕용 은(셰이더 밝게 분기).",
               tag="(새 효과) 먹 번짐 · 시트 수은 막")


def lib_drawer():
    return rpl(fig(library_body(0, dim("vh-1-in") + lib_panel("서재")), cls="vh-1-l",
                   label="⑦ ≡ 서재 패널 — 앱 그대로(반대 색 띠)",
                   sub="앱 LibraryPanel 그대로: 어둡게에서는 밝은 띠 #eeeeee + 먹 글, 「Civilight」 세리프 굵게 17px + 짧은 금 선(markOnBand #76685A). 지금 「서재」 = 왼쪽 보라 막대 3dp #4B3AA6 + 옅은 면 #D7D5E4 + 보라 아이콘 + 굵게, 다른 아이콘 = 라일락 #6E6491. "
                       "줄 46px · 둥근 모서리 12dp(앱). 패널 300ms 강조 감속 · 덮개 .32 200ms. 패널로 다른 화면(즐겨찾기 · 조사 수첩)에 가면 앱 수은 막 760ms 화면 전환이 그대로 일어난다(LiquidNav.kt 78)."))


def lib_wide():
    order = [b for b in BOOKS if not b["arch"]]
    grid = "".join(book(b, 85, 113, writing=(b["id"] == RECENT)) for b in order)
    pil = ('<div class="vh-1-pil">' + top("서재", small="CIVILIGHT", lead="menu") + lib_counts() + lib_hero(pillar=True) + "</div>")
    rc = ('<div class="vh-1-rc2"><div class="vh-1-tools"><span class="v4-x" style="color:var(--v4-t2)">' + ic("vh-1-fopen", 18, 1.5) + "</span></div>"
          + lib_head(0) + f'<div class="vh-1-grid">{grid}</div>'
          + pill("새 프로젝트", "pr", icon="plus", cls="vh-1-fab", attrs='style="right:16px;bottom:16px"') + "</div>")
    body = '<div class="v4-v v4-s">' + pil + rc + "</div>"
    return wfig(body, cls="vh-1-l", label="⑧ 펼친 화면(폴드8 안쪽) — 왼쪽 기둥 + 오른쪽 격자",
                sub="앱 그대로 왼쪽 기둥(300dp — ≡ · 2단 머리 · 큰 숫자 줄 · 이어 쓰기) + 오른쪽(파일 열기 · 「진행 중」 머리 · 112dp 격자 3열). 격자에는 이어 쓰는 작품도 들어가 「쓰는 중」 점이 보인다. "
                    "펼친 화면의 시트는 앱처럼 가운데 아래에 같은 폭으로 뜨고, 수은 막도 시트 자리에만 걸려 넓은 화면 전체를 덮지 않는다(면적이 커지지 않음).")


LIB_ART = {b["k"]: art(b["k"], CW, CH_) for b in BOOKS}
LIB_IC = {k: ic(k, 17, 1.5) for k in ("vh-1-staro", "vh-1-starf", "vh-1-edit", "vh-1-export", "vh-1-arch", "vh-1-unarch", "vh-1-del")}
LIB_IC["more"] = ic("v4_more", 16, 1.6)
LIB_IC["chev"] = ic("chevr", 13, 1.6)
LIB_IC["sm"] = ic("vh-1-starf", 10, 1.2)

LIB_JS = ("<script>" + SHARED_JS + "(()=>{\nconst ART=" + json.dumps(LIB_ART, ensure_ascii=False) + ",IC=" + json.dumps(LIB_IC, ensure_ascii=False)
          + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
const go=()=>{
document.querySelectorAll('.pf.vh-1-l.vh-1-live .ph').forEach(ph=>{
  const S=ph.querySelector('.v4-s'), sh=ph.querySelector('.vh-1-shelf'), hd=ph.querySelector('.vh-1-hd'),
        mn=ph.querySelector('.vh-1-lmn'), ts=ph.querySelector('.vh-1-lts'), hero=ph.querySelector('[data-hero]'),
        ca=ph.querySelector('[data-cnt=act]'), cr=ph.querySelector('[data-cnt=arc]'),
        vl=ph.querySelector('.vh-1-vl'), vd=ph.querySelector('.vh-1-shdim'), nil=ph.querySelector('.vh-1-nil');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null, org=[0,0], inking=null;
  const li=(act,label,icon,cls='')=>`<div class="vh-1-r ${cls}" data-act="${act}"><span class="ico">${IC[icon]}</span><span class="tx"><b>${label}</b></span></div>`;
  const bk=b=>`<div class="vh-1-bk" data-id="${b.id}" style="width:82px"><span class="vh-1-cv">${ART[b.k]}</span><span class="vh-1-cp"><span class="vh-1-tl">${b.fav?`<span class="vh-1-st">${IC.sm}</span>`:''}${b.t}</span><i>${b.d}</i><span class="vh-1-mo" data-mo aria-label="메뉴">${IC.more}</span></span></div>`;
  // 상태(숫자 · 머리)는 누른 순간, 책장은 먹 번짐이 끝난 뒤 다시 그림
  const counts=()=>{const act=bs.filter(b=>!b.arch),arc=bs.filter(b=>b.arch);ca.textContent=act.length;cr.textContent=arc.length;
    hd.innerHTML=`<h3>${tab?'보관':'진행 중'}</h3><span class="vh-1-ac" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;};
  const render=()=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    counts();
    sh.innerHTML=list.length?list.map(bk).join(''):(tab
      ?'<div class="vh-1-lempty"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요.</span></div>'
      :'<div class="vh-1-lempty"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</span></div>');
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.v4-pill');p.style.display=act?'':'none';ts.classList.add('on');VH1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},act?10000:4000);};
  const showMenu=(el,x,y)=>{
    const b=bs.find(z=>z.id===el.dataset.id); open=b; org=[x,y];
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'vh-1-starf':'vh-1-staro'))+li('ren','이름 · 소개 수정','vh-1-edit')+li('exp','파일로 내보내기','vh-1-export')
      +(b.arch?li('res','되돌리기','vh-1-unarch')+li('del','삭제','vh-1-del','dg'):li('arc','보관','vh-1-arch'));
    mn.classList.add('on'); VH1.replay(mn);
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k, left=(r.left-s.left)/k;
    if(top+h>612) top=(r.top-s.top)/k-h;
    mn.style.top=Math.max(78,top)+'px'; mn.style.left=Math.max(8,Math.min(left,300-184))+'px';
  };
  // 큰 효과 ② 먹 번짐 — 한 번에 하나, 시트(큰 효과 ①)가 열리면 끝 그림으로 넘김
  const archive=b=>{
    const el=sh.querySelector(`.vh-1-bk[data-id="${b.id}"]`);
    b.arch=true;counts();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);
    if(!el){render();return;}
    const my={};inking=my;
    VH1.ink(el,S,org[0],org[1]).then(()=>{if(inking===my){inking=null;render();}});
  };
  const finishInk=()=>{if(inking){inking=null;S.querySelectorAll('.vh-1-ink').forEach(x=>x.remove());render();}};
  const sheet=on=>{if(!vl)return;if(on){finishInk();close();vd.classList.remove('vh-1-hide');VH1.replay(vd);VH1.veilOpen(vl);}
    else{vd.classList.add('vh-1-hide');VH1.veilClose(vl);}};
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.vh-1-bk');if(!el||e.target.closest('[data-mo]'))return;const x=e.clientX,y=e.clientY;lp=setTimeout(()=>{lp='done';showMenu(el,x,y);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.vh-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const sv=e.target.closest('[data-vh1]');if(sv){const a=sv.dataset.vh1;if(a==='sheet')sheet(true);else if(a==='close')sheet(false);return;}
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.vh-1-lts .v4-pill');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){archive(b);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){const r=mo.getBoundingClientRect();showMenu(mo.closest('.vh-1-bk'),r.left+r.width/2,r.top+r.height/2);return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){finishInk();undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){finishInk();tab=1-tab;render();return;}
  });
  render();
  if(nil&&nil.dataset.open){const el=sh.querySelector(`.vh-1-bk[data-id="${nil.dataset.open}"] [data-mo]`);if(el)requestAnimationFrame(()=>{const r=el.getBoundingClientRect();showMenu(el.closest('.vh-1-bk'),r.left+r.width/2,r.top+r.height/2);mn.classList.remove('vh-1-in');});}
});
document.querySelectorAll('[data-vh1half]').forEach(b=>{if(b.__vh)return;b.__vh=1;b.addEventListener('click',()=>{const h=b.closest('figure').querySelector('.vh-1-vl');if(!h)return;
  h.__run=(h.__run||0)+1;h.classList.remove('vh-1-gone','vh-1-done');VH1.setAt(h.querySelector('canvas.lqo'),.5);});});
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>""")

LIB_REF = [
    ("바탕", "앱 먹 #111111 · 판 #1a1a1a · 밝게 #F9F9F9 · 판 #fcfcfc", "남흑 5곳 — H는 앱 먹", "background · surface 토큰"),
    ("위 막대", "≡ + 가는 세로 선 + 2단 머리 「CIVILIGHT」 / 「서재」 + 파일 열기", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "≡ · 글자표 · 파일 열기(Library.kt 277–284)"),
    ("진행 중 · 보관 수", "큰 가는 세리프 숫자 금 26px · 누른 순간 바뀜", "메뉴 평판 · 조사 3/3 · 일정 · 부동산 · 캐릭터 1/20 · 기억 금고 7/57 · 단계 카드 — 7", "「진행 중 N · 보관 M」(LibraryShelf.kt 112)"),
    ("이어 쓰기", "짙은 반투명 판 + 1px 테 · 「원고 3장 · 위키 12」 흰 숫자 17px · 인용 앱 금 선 · 아이보리 알약", "짙은 행 — 3 · 숫자 — 7", "표지 · 라벨 · 제목 · 쓰는 중 점 · 인용 · 단추, 지금 항목 표시 없음(LibraryShelf.kt 251–377)"),
    ("큰 효과 ① 시트", "수은 막이 시트 자리에서 아래 → 위 450ms(앱 MercuryVeil 셰이더 원본)", "트레일러 S1 은이 덮는 전환 · 리뷰 S6 「패널을 열 때마다 수사 노트를 펼치는 느낌」(sp-motion-vfx.md 1.1)", "시트 구성 · 글 · 포커스(Library.kt 485–530) · 앱 수은 막 760/570은 화면 전환에 그대로(LiquidNav.kt 78)"),
    ("큰 효과 ② 보관", "누른 곳에서 먹이 번져 책을 덮고 걷힘 450ms(SVG 잡음 변위 마스크)", "S1 「방울 흩어짐」 계열 · research E1 「조용한 변형: 먹 번짐」(앱 셰이더에 없음)", "보관 · 알림 · 되돌리기 · 길게(Library.kt 189–195) — 상태는 누른 순간"),
    ("책장", "표지 + 1px 테 · 별 · 제목 두 줄 · 날짜 · ⋮", "—", "가로 책장 · 이어 쓰기 작품 뺌 · 탭 바꿈 즉시(Library.kt 211–215)"),
    ("메뉴", "판 + 1px 테 + 행 38px, 삭제만 붉은 글", "설정 행 · 확인 창 판 — 3+", "드롭다운 항목 · 순서(Library.kt 458–472)"),
    ("확인 창", "붓질 띠 제목(유일한 띠) · 취소 · 영구 삭제(붉은 글) 오른쪽 아래 · 큰 효과 없음", "확인 창 · 도움말 창 · 위험 레이더 · 모티브 · 의뢰 상세 — 5", "글 · 단추 자리(Library.kt 396–404)"),
    ("패널", "앱 LibraryPanel 그대로", "—(바꾸지 않음 — 브리프 4)", "반대 색 띠 · 보라 막대 + 면 · 46px(ProjectPanel.kt 211–330)"),
    ("빈 서재", "명조 제목 + 안내 + 두 단추(그림 없음)", "—(앱 EmptyState)", "FirstRun(Library.kt 418–438)"),
    ("펼친 화면", "기둥 + 격자 · 1px 선", "—", "기둥 300dp · 격자 112dp"),
]

LIB_SPEC = [
    ("위 막대", "50px(64dp) · ≡ 38px · 세로 선 1px · 위 줄 세리프 9px 자간 .06em · 제목 세리프 15px", "—", "—"),
    ("머리 셈", "가는 세리프 26px 금 · 라벨 10px #b4b4b4", "밝게 금 #76685A", "누른 순간 바뀜"),
    ("시트(수은 막)", "시트 자리 = 폭 300 · 높이 시트만큼(약 200px) · 막 띠 높이 16px · 물결 진폭 2–11px", "시트는 0ms부터 누를 수 있음 · 포커스 primary", "막 450ms 선형 시간(셰이더가 안에서 SP(0.4, 0, 0.2, 1)) · 덮개 200 · 닫힘 300 강조 가속 · 동작 줄이기 = 150 투명도"),
    ("먹 번짐", "책 상자 + 6px · 잡음 baseFrequency .09 · 옥타브 2 · 변위 11px · 번짐 테 1.5px", "먹 = #111111 / #202020 · 테 rgba(200,200,210,.34) / rgba(32,32,32,.28)", "번짐 0–330 강조 감속 · 걷힘 300–450 선형 · 동작 줄이기 = 책만 150 투명도"),
    ("책 한 칸", "표지 80×106 + 1px 테 · 제목 11px 두 줄 · 날짜 9px · ⋮ 38px · 간격 11px", "번지는 동안 누름 없음(그 책만)", "—"),
    ("판 메뉴", "폭 176px · 안쪽 4px · 줄 38px · 아이콘 17px · 글 11.5px", "삭제 = 붉은 글 #F2B8B5 / #B3261E", "150ms 표준"),
    ("패널(앱)", "폭 240px(304dp) · 줄 46px · 둥근 9.5px(12dp) · 막대 2.4px · 이름 17px 굵게", "지금 = 보라 막대 + 면 + 보라 아이콘 + 굵게", "300ms 강조 감속 · 덮개 200"),
    ("떠 있는 단추", "아이보리 육각 알약 44px(56dp) · 그림자 0 4 10 .45", "밝게 = 먹 알약", "—"),
    ("확인 창", "좌우 20px · 안쪽 18 · 16 · 12px · 띠 제목 15px · 본문 11px 줄 1.6", "위험 = 먹 + 붉은 글", "열림 300 강조 감속 · 닫힘 150"),
]

LIB_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 파일 열기 · ⋮ · 「보관 1 ›」 38px · 패널 줄 46px · 메뉴 줄 38px · 떠 있는 단추 44px", "메뉴 줄 = 앱 48dp"),
    ("사용성", "글 · 대비", "본문 11–12px · 보조 9–9.5px · 제목 15–17px. #eeeeee 약 16 : 1 · 3단 #9a9aa3 판 위 약 6 : 1 · 밝게 #6b6b6b 약 5 : 1 · 밝은 띠 위 먹 글 약 16 : 1", "—"),
    ("사용성", "흐름", "요소 · 순서 · 글 앱 그대로(글자표 + 「서재」만 2단 머리로 합침)", "—"),
    ("사용성", "기다림", "보관: 숫자 · 알림 · 되돌리기 = 0ms(먹 번짐은 누를 수 없는 겹, 그 책만 450ms 누름 없음) · 시트: 막이 지나는 동안에도 시트 0ms부터 누름 · 포커스 120ms(앱)", "브라우저에서 잼: 「새 프로젝트」 → 「취소」 누름 가능 0ms, 시트 다 보임 450ms"),
    ("사용성", "위험 단추", "「영구 삭제」 오른쪽 아래 · 칠하지 않은 붉은 글 · 큰 효과 없음", "앱 자리 그대로"),
    ("사용성", "동작 줄이기", "수은 막 = 시트 150 투명도 · 먹 번짐 = 책 150 투명도 · 메뉴 · 창 · 패널 = 즉시", "—"),
    ("난잡함", "큰 효과 수(한 화면)", "동작마다 1: 보관 = 먹 번짐, 시트 = 수은 막. 한 화면에 둘이 있지만 동시에 나지 않음(시트를 열면 번짐을 끝 그림으로)", "정해 주실 것 — 화면당 하나로 줄일지"),
    ("난잡함", "장식 종류", "2단 머리 · 큰 숫자 · 알약 = 3. 책장 · 메뉴에는 없음", "붓질 띠는 확인 창 ④에만"),
    ("난잡함", "금 · 남청 · 보라", "금: 별 4 + 쓰는 중 점 1 + 인용 선 1(앱 표식) / 남청: 0(확인 창 띠 1) / 보라: 패널 지금 1", "수은 막의 은은 0.45초 동안만 · 시트 자리만"),
    ("성능", "폴드8", "수은 막 = 앱에 이미 있는 2D 셰이더를 시트 면적(화면의 약 ⅓)에서 450ms · 먹 번짐 = SVG 필터 책 한 권 면적(앱은 AGSL로 옮길 일)", "미측정"),
]


# ═══════════════════════════ 개요 ═══════════════════════════
CATS = [
    ("원고", 3, "장", "블록 48", "pen", True),
    ("인물", 4, "명", "마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", None, "", "아직 없음", "flag", True),
    ("세력", 1, "개", "왕립 감찰원", "shield", True),
    ("장소", 2, "곳", "동쪽 회랑, 식기장", "pin", True),
    ("용어", 1, "개", "실버리움", "book", True),
    ("사건", 1, "개", "은 식기 도난", "hour", True),
    ("물건", None, "", "아직 없음", "vh-1-gem", True),
    ("추리 보드", 6, "노드", "연결 4", "nodes", True),
    ("분류 추가", None, "", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH = ("보관한 문서", 2, "개", "장 · 위키 문서", "vh-1-box", True)
CATS_EMPTY = [
    ("원고", None, "", "아직 없음", "pen", True),
    ("인물", None, "", "아직 없음", "person", True),
    ("국가", None, "", "아직 없음", "flag", True),
    ("세력", None, "", "아직 없음", "shield", True),
    ("장소", None, "", "아직 없음", "pin", True),
    ("용어", None, "", "아직 없음", "book", True),
    ("사건", None, "", "아직 없음", "hour", True),
    ("추리 보드", None, "", "문서 사이의 관계를 한눈에 봐요", "nodes", True),
    ("분류 추가", None, "", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH_EMPTY = ("보관한 문서", None, "", "없음 · 보관한 장 · 위키 문서가 여기 모여요", "vh-1-box", True)
CHAPTERS = [("1", "연회", False), ("2", "연회 다음 날", True), ("3", "동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]


def crow(t, n, unit, sub, icon, chev=True):
    return r(t, sub, icon=icon, n=n, unit=unit, chev=chev, cls="vh-1-cr vh-1-tap")


def cats_html(cols=1, rows=None, arch=None):
    rs = [crow(*c) for c in (rows or CATS)]
    a = crow(*(arch or ARCH))
    if cols == 2:
        return f'<div class="vh-1-g2">{"".join(rs)}</div><div class="vh-1-gap"></div><div class="vh-1-g2">{a}<span></span></div>'
    return "".join(rs) + '<div class="vh-1-gap"></div>' + a


def ov_top(lead="menu", name="은빛 궁전의 밤"):
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    return (f'<div class="v4-top">{ld}<span class="tt"><small>서재</small><b class="vh-1-ovn">{name}</b></span>'
            f'<span class="vh-1-save">{ic("check", 12, 1.8)}저장됨</span></div>')


def ov_header(wide_=False, name="은빛 궁전의 밤", intro="연회 다음 날 아침, 은 식기 넷이 사라졌다.", kind="palace"):
    w = 144 if wide_ else 86
    lcls = "l vh-1-ovi" + ("" if intro != "한 줄 소개 쓰기" else " ph0")
    return ('<div class="vh-1-ohd">'
            f'<div class="vh-1-ocv">{art(kind, w, int(w * 9 / 16))}<span class="pen">{ic("pen", 10, 1.8)}</span></div>'
            f'<div class="vh-1-ott"><div class="t vh-1-ovn">{name}</div><div class="{lcls}">{intro}</div></div></div>')


def find_field(q=None, ph="이 프로젝트 검색 · 이름 · 본문", cls=""):
    if q is not None:
        inner = f'<span class="q">{q}</span><span class="cur"></span><button type="button" class="v4-x" aria-label="검색어 삭제" style="background:none">{needle_x(15)}</button>'
    else:
        inner = f"<span>{ph}</span>"
    return f'<div class="vh-1-find{" " + cls if cls else ""}">{ic("search", 15, 1.5)}{inner}</div>'


def ov_cont(wide_=False, empty_=False):
    if empty_:
        return ('<div class="vh-1-oct"><div class="k vh-1-dia">원고가 비어 있어요</div><div style="height:8px"></div>'
                + pill("첫 장 쓰기", "pr", icon="pen", cls="wd") + "</div>")
    if wide_:
        return ('<div class="vh-1-oct w"><div class="bd"><div class="k vh-1-dia">이어 쓰기 · 2장 · 연회 다음 날</div>'
                '<div class="bd2">마거릿 인 「아침에 열어 보니 식기장이 비어 있었어요.」<br>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div></div>'
                + pill("이어 쓰기", "pr", icon="pen") + "</div>")
    return ('<div class="vh-1-oct"><div class="k vh-1-dia">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="bd2">리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div>'
            + pill("이어 쓰기", "pr", icon="pen", cls="wd") + "</div>")


def ov_fab(style="", live=False):
    a = 'data-vh1="sheet"' if live else ""
    st = f' style="{style}"' if style else ""
    return pill("새 문서", "pr", icon="plus", cls="vh-1-fab", attrs=a + st)


def ov_inner(extra="", body=None, live=False):
    b = body if body is not None else (ov_header() + find_field() + ov_cont() + cats_html())
    return ov_top() + f'<div class="vh-1-osc">{b}</div>' + ov_fab(live=live) + extra


def ov_body(extra="", body=None, live=False):
    return '<div class="v4-v v4-s">' + ov_inner(extra, body=body, live=live) + "</div>"


KIND = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"), ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def _in(label, inner, data="", dd=False, ph0=True):
    d = f'<span class="vh-1-dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return (f'<div class="v4-in" {data}><span class="lb">{label}</span><span class="grow{" ph0" if ph0 else ""}">{inner}</span>{d}</div>')


def doc_sheet_html(sel="person"):
    """새 문서 시트(core/ui NewDocSheet.kt) — 종류 = 앱 KindCapsule, 입력 포커스 = 앱 보라(accentTextFieldColors)."""
    kinds = "".join(f'<button type="button" role="tab" class="{"x " if k == "more" else ""}{"on" if k == sel else ""}" data-k="{k}">{n}</button>' for k, n in KIND)
    km = ('<div class="v4-pn vh-1-mn vh-1-km vh-1-hide">'
          + r("물건", icon="vh-1-gem", attrs='data-k="item"') + "<hr>" + r("분류 추가", icon="plus", attrs='data-k="add"') + "</div>")
    ev = sel == "event"
    name = ('<div class="v4-in on ac" data-f="name"><span class="lb" data-t="nl">이름</span><span class="cur"></span>'
            f'<span class="ph0" data-t="np">{"사건 이름" if ev else "인물 이름"}</span></div>')
    sub = _in("한 줄 설명 (선택)", f'<span data-t="sp">{"예: 겨울 내내 항구가 막힘" if ev else "예: 견습 항해사"}</span>', data='data-f="sub"')
    aff = (f'<div data-f="aff"{" class=vh-1-hide" if ev else ""}>' + _in('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True, ph0=False)
           + '<div class="vh-1-help vh-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ck = '<span class="vh-1-ck on" data-ck><i>✓</i>~경</span>' if ev else '<span class="vh-1-ck" data-ck><i></i>~경</span>'
    evh = (f'<div class="{"" if ev else "vh-1-hide"}" data-f="ev"><div class="vh-1-yr"><div class="v4-in"><span class="lb">시점 (선택)</span><span class="grow{" ph0" if not ev else ""}">{"312" if ev else "연도"}</span><span class="ph0">년</span></div>'
           + ck + "</div>"
           + _in("표시 텍스트 (선택)", "예: 제국력 312년 봄")
           + '<div class="vh-1-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
           + _in("상위 사건 (선택)", "없음 (단독 사건)", dd=True, ph0=False) + "</div>")
    acts = '<div class="v4-acts half">' + pill("취소", attrs='data-vh1="close"') + pill("만들기", "pr", cls="vh-1-off", attrs='data-mk data-vh1="close"') + "</div>"
    return ('<div class="v4-pn v4-sheet vh-1-ns"><span class="hdl"></span>' + sheet_head("은빛 궁전의 밤", "새 문서")
            + f'<div class="vh-1-kc" role="tablist">{kinds}{km}</div>' + name + sub + aff + evh + acts + "</div>")


def ov_live_extra(dark=True):
    return (f'<div class="v4-dim vh-1-shdim vh-1-hide" data-vh1="close"></div>' + veil(doc_sheet_html(), dark=dark, hidden=True, cls="vh-1-nlive", key="ov"))


def ov_main():
    return fig(ov_body(extra=ov_live_extra(), live=True), cls="vh-1-o vh-1-olive",
               label="① 개요 — 기본 (눌러 보기 · 큰 효과 = 「새 문서」 수은 막)",
               sub="멈춘 화면 = 2단 머리(「서재」 / 프로젝트 이름) + 「저장됨」 · 표지 16:9 + 1px 테 · 세리프 제목 20px · 찾기 칸(앱 SearchField = 채운 칸) · 이어 쓰기 판(라벨 앞 ◆) · 분류 줄 47px(오른쪽 큰 흰 숫자 + 세는 말) · 떠 있는 「새 문서」. "
                   "「새 문서」 → 시트가 수은 막을 타고 450ms에 올라온다(서재 ②와 같은 값). 개요에는 보관 동작이 없어(Overview.kt) 이 화면의 큰 효과는 이것 하나. 시트 안 종류 칸을 눌러 보세요.",
               tag="(새 효과) 시트 수은 막")


def ov_sheet():
    body = ov_body(extra=dim("vh-1-in") + veil(doc_sheet_html(), key="auto", cls="vh-1-nlive"))
    return rpl(fig(body, cls="vh-1-o", label="② 시트 — 「새 문서」 (종류를 눌러 보기 · 막 다시 보기)",
                   sub="2단 머리 「은빛 궁전의 밤 / 새 문서」(띠 없음). 종류 = 앱 KindCapsule 그대로: 한 줄 · 칸 고르게(「기타 ▾」만 1.4배) · 회색 바탕 #222222 위 고른 칸만 surface #191919 면 + 1px outline #606060(cs.outline, NewDocSheet.kt 376–378) · 글 13sp(10.3px) · 높이 40dp(31.6px — 48dp 미달, 앱 그대로). "
                       "이름 칸 포커스 = 앱 보라 #C4B8F4(accentTextFieldColors, NewDocSheet.kt 112–120), ~경 체크도 보라. 종류에 따라 칸이 바뀜(장 = 「장 제목」만 · 세력 = 「속한 국가」 + 안내 · 사건 = 시점 · 표시 텍스트 · 상위 사건). 이름이 비면 「만들기」 꺼짐 .38(장은 켜짐). "
                       "「기타 ▾」 = 판 메뉴 150ms. 종류를 바꿔도 큰 효과는 다시 나지 않는다(칸 바뀜은 즉시 — 앱 그대로).",
                   tag="(새 효과) 시트 수은 막 450"),
               extra=('<button type="button" data-vh1half>막 반(225ms)에서 멈춤</button>',))


def project_panel(perm=False):
    """앱 ProjectPanel(ProjectPanel.kt 112–200) — 반대 색 띠 · 이름 + 금 선 · 둥근 네모 셋 · 찾기 막대 · 개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 · 장 · 최근 위키 문서 · 앱 설정."""
    items = [("vh-1-dash", "개요", True, ""), ("vh-1-note", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("vh-1-staro", "즐겨찾기", False, "2")]
    it = "".join(pitem(n, i, on=on, trail=tr) for i, n, on, tr in items)
    ch = "".join(f'<div class="vh-1-pd vh-1-tap"><em>{a}</em><span class="t">{b}</span>{"<span class=vh-1-dot></span>" if w else ""}</div>'
                 for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="vh-1-pd vh-1-tap"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="vh-1-sq"><span aria-label="서재">{ic("book", 17, 1.5)}</span><span aria-label="프로젝트 설정">{ic("set", 17, 1.5)}</span>'
          f'<span class="mk" aria-label="즐겨찾기 해제 (지금 켜짐)">{ic("vh-1-starf", 17, 1.5)}</span></div>')
    srch = f'<div class="vh-1-psr">{ic("search", 16, 1.5)}<span>이 프로젝트 검색</span></div>'
    cls = "vh-1-band vh-1-perm" if perm else "v4-pn v4-drw vh-1-band vh-1-drw vh-1-in"
    return (f'<div class="{cls}"><div class="nm">은빛 궁전의 밤</div><div class="ln"></div>'
            + sq + srch + it
            + f'<div class="vh-1-ps"><div class="vh-1-pl">장</div>{ch}<div class="vh-1-pl">최근 위키 문서</div>{dc}</div>'
            + pitem("앱 설정", "vh-1-tune") + "</div>")


def ov_panel():
    return rpl(fig(ov_body(extra=dim("vh-1-in") + project_panel()), cls="vh-1-o", label="③ 메뉴 — ≡ 프로젝트 패널 (앱 그대로)",
                   sub="앱 ProjectPanel 그대로: 반대 색 띠(어둡게 = 밝은 띠 #eeeeee) · 세리프 굵은 이름 17px + 짧은 금 선 · 둥근 네모 셋 38px(서재 · 프로젝트 설정 · 즐겨찾기 — 켜진 별 = 띠 위 금 #76685A) · 「이 프로젝트 검색」 막대 · "
                       "개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 2(줄 46px, 지금 「개요」 = 보라 막대 + 옅은 면 + 보라 아이콘 + 굵게) · 「장」(번호 = 띠 위 금 · 쓰는 중 구슬) · 「최근 위키 문서」 · 아래 끝 「앱 설정」. "
                       "패널 300ms 강조 감속 · 덮개 200. 여기서 원고 · 추리 보드 · 위키로 가면 앱 수은 막 760ms 화면 전환(LiquidNav.kt 74) — 같은 화면의 큰 효과가 아니라 화면을 옮기는 전환이다."))


def ov_delete():
    rows = CATS[4:]
    body = '<div style="margin-top:-6px">' + cats_html(rows=rows) + "</div>"
    d = ('<div class="v4-pn v4-dlg vh-1-dlg vh-1-in">' + band("「물건」 분류를 삭제할까요?", sm=True)
         + '<p class="d">비어 있는 분류라 이름과 아이콘만 삭제돼요.</p>'
         + '<div class="v4-acts">' + pill("취소") + pill("삭제", "dg") + "</div></div>")
    return rpl(fig(ov_body(extra=dim("vh-1-in") + d, body=body), cls="vh-1-o", label="④ 확인 창 — 분류 삭제",
                   sub="사용자 분류 「물건」을 길게 → 분류 편집 › 분류 삭제 → 이 창(Overview.kt 683–686). 판 + 붓질 띠 제목 + 본문 한 줄 · 오른쪽 아래 취소 · 삭제(먹 + 붉은 글). 창 300 강조 감속 · 닫힘 150 — 큰 효과 없음. "
                       "문서가 있는 분류는 지울 수 없어 괘선 알림 「문서가 있는 분류는 삭제할 수 없어요」. 뒤 목록 = 내린 모습."))


def ov_empty():
    body = (ov_header(name="새 프로젝트", intro="한 줄 소개 쓰기", kind="silver") + find_field() + ov_cont(empty_=True)
            + cats_html(rows=CATS_EMPTY, arch=ARCH_EMPTY))
    ts = toast("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", action="즐겨찾기", cls="vh-1-in", style="bottom:72px")
    inner = ov_top(name="새 프로젝트") + f'<div class="vh-1-osc">{body}</div>' + ov_fab() + ts
    return rpl(fig('<div class="v4-v v4-s">' + inner + "</div>", cls="vh-1-o", label="⑤ 빈 상태 — 막 만든 프로젝트",
                   sub="앱 그대로: 소개가 비면 회색 「한 줄 소개 쓰기」, 이어 쓰기 자리 = ◆ 「원고가 비어 있어요」 + 「첫 장 쓰기」, 분류는 모두 「아직 없음」 — 큰 숫자가 하나도 없다(앱에 수가 있을 때만). "
                       "처음 열 때 괘선 알림 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」 + 「즐겨찾기」(Overview.kt 179–183). 그림을 더하지 않았다.",
                   tag="(새 효과) 괘선 그어짐 300"))


HITS = [("실버리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", "실", False, False),
        ("은 식기 도난", "위키 · 사건 · …식기장 문틈에 실버리움 자국이 남아 있었다…", "은", True, False),
        ("2장 · 연회 다음 날", "원고 · …실버리움은 녹으면 틈으로 스며요…", "2", True, True),
        ("1장 · 연회", "원고 · …왕비가 실버리움 잔을 들어 올렸다…", "1", True, True)]


def hit_row(t, s, m, two, ch):
    cell = f'<span class="vh-1-mono{" ch" if ch else ""}">{m}</span>'
    return r(t, s, cell=cell, two=two, cls="vh-1-cr vh-1-tap")


def ov_search():
    hits = "".join(hit_row(*h) for h in HITS)
    body = ov_header() + find_field("실버", cls="vh-1-sf") + f'<div class="vh-1-res">{hits}</div>'
    f = fig(ov_body(body=body), cls="vh-1-o vh-1-srch", label="⑥ 찾기 — 결과 · 없음 · 검색 중 (아래 단추로 바꿔 보기)",
            sub="찾기 칸 = 앱 SearchField: 채운 칸 #222222 / #f0f0f0 · 테 없음 · 포커스는 커서만(Components.kt 269–293) · 글이 있으면 바늘 ✕ 「검색어 삭제」 38px. 이어 쓰기 · 분류 목록 자리에 결과(앱 그대로, 즉시 — 큰 효과 없음). "
                "줄 왼쪽 = 첫 글자 표식 26px 1px 테(장은 좁은 칸). 결과 없음 = 명조 한 줄 + 안내(앱 EmptyState). 검색 중 = 「검색 중…」 한 줄.")
    return f.replace("</figcaption>", btns('<button type="button" data-q="hit" aria-pressed="true">「실버」 결과</button>',
                                           '<button type="button" data-q="none" aria-pressed="false">「유리등」 없음</button>',
                                           '<button type="button" data-q="load" aria-pressed="false">검색 중</button>') + "</figcaption>", 1)


def ov_light():
    return fig(ov_body(extra=ov_live_extra(dark=False), live=True), dark=False, cls="vh-1-o vh-1-olive", label="⑦ 밝게 (눌러 보기 — 밝은 판 수은 막)",
               sub="밝게 = 바탕 #F9F9F9 · 흰 행 + 1px #d9d9d9 · 줄 안 숫자 #202020 가는 세리프 · 세는 말 #6b6b6b · 먹 알약 · 찾기 칸 #f0f0f0. 「새 문서」 → 밝은 바탕용 수은 막(셰이더 밝게 분기) · 종류 칸 고름 = #fcfcfc 면 + 1px outline #bbbbbb · 포커스 = 보라 #4B3AA6.",
               tag="(새 효과) 시트 수은 막")


def ov_wide():
    content = ('<div class="vh-1-wc">' + ov_top(lead=None)
               + '<div class="vh-1-osc">' + ov_header(True) + find_field() + ov_cont(True) + cats_html(2) + "</div>"
               + ov_fab("right:16px;bottom:14px") + "</div>")
    body = '<div class="v4-v v4-s">' + project_panel(perm=True) + content + "</div>"
    return wfig(body, cls="vh-1-o", label="⑧ 펼친 화면(폴드8 안쪽) — 앱 패널 늘 보임 + 두 칸 격자",
                sub="앱 그대로 넓은 화면에서는 프로젝트 패널(반대 색 띠)이 늘 보이고 위 막대에 ≡가 없다. 표지 192dp · 이어 쓰기 ◆ 라벨 + 블록 두 줄 + 단추 오른쪽 · 분류 목록 두 칸 격자(「보관한 문서」는 반 칸). "
                    "「새 문서」 시트는 앱처럼 내용 쪽에 뜨고 수은 막도 시트 자리에만 — 넓은 화면이라고 효과 면적이 커지지 않는다.")


OV_JS = ("<script>" + SHARED_JS + r"""(()=>{
const K={
 ch:{nl:'장 제목',np:'비워 두면 「4장」',sub:0,aff:0,ev:0,mk:1},
 person:{nl:'이름',np:'인물 이름',sp:'예: 견습 항해사',sub:1,aff:1,al:'소속 (선택)',av:'없음'},
 nation:{nl:'이름',np:'국가 이름',sp:'예: 등대로 이어진 북쪽 섬나라',sub:1,aff:0},
 faction:{nl:'이름',np:'세력 이름',sp:'예: 안개 속 항로를 파는 사람들',sub:1,aff:1,al:'속한 국가 (선택)',av:'선택할 국가 · 세력 문서가 아직 없어요',fh:1},
 place:{nl:'이름',np:'장소 이름',sp:'예: 북해 연합의 큰 항구',sub:1,aff:0},
 term:{nl:'이름',np:'용어 이름',sp:'예: 안개 속에서 들리는 목소리',sub:1,aff:0},
 event:{nl:'이름',np:'사건 이름',sp:'예: 겨울 내내 항구가 막힘',sub:1,aff:0,ev:1},
 item:{nl:'이름',np:'물건 이름',sp:'',sub:1,aff:1,al:'소속 (선택)',av:'없음'}
};
const go=()=>{
document.querySelectorAll('.vh-1-vl.vh-1-nlive').forEach(vl=>{
  const sh=vl.querySelector('.vh-1-ns'), menu=sh.querySelector('.vh-1-km'), more=sh.querySelector('.vh-1-kc [data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.vh-1-kc>button').forEach(p=>p.classList.toggle('on',p.dataset.k===k||(k==='item'&&p===more)));
    more.textContent=(k==='item'?'물건':'기타')+' ▾';
    {const it=menu.querySelector('[data-k=item]');let e=it.querySelector('.end');if(!e){e=document.createElement('span');e.className='end';it.appendChild(e);}e.textContent=k==='item'?'✓':'';}
    t('nl').textContent=c.nl;t('np').textContent=c.np;t('sp').textContent=c.sp||'';
    f('sub').classList.toggle('vh-1-hide',!c.sub);f('aff').classList.toggle('vh-1-hide',!c.aff);f('ev').classList.toggle('vh-1-hide',!c.ev);
    f('fh').classList.toggle('vh-1-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('vh-1-off',!c.mk);sh.scrollTop=0;};
  sh.addEventListener('click',e=>{
    if(e.target.closest('[data-vh1]'))return;
    const ck=e.target.closest('[data-ck]'); if(ck){ck.classList.toggle('on');ck.querySelector('i').textContent=ck.classList.contains('on')?'✓':'';return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.add('vh-1-hide');return;}
    const k=p.dataset.k;
    if(k==='more'){const hid=menu.classList.toggle('vh-1-hide');if(!hid)VH1.replay(menu);return;}
    menu.classList.add('vh-1-hide');
    if(k==='add')return;
    pick(k);
  });
});
// 개요 ① · ⑦ — 「새 문서」 → 수은 막 시트, 취소 · 만들기 · 덮개 → 내림
document.querySelectorAll('.pf.vh-1-olive .ph').forEach(ph=>{
  const vl=ph.querySelector('.vh-1-vl'), vd=ph.querySelector('.vh-1-shdim');
  ph.addEventListener('click',e=>{const b=e.target.closest('[data-vh1]');if(!b)return;const a=b.dataset.vh1;
    if(a==='sheet'){vd.classList.remove('vh-1-hide');VH1.replay(vd);VH1.veilOpen(vl);}
    else if(a==='close'){vd.classList.add('vh-1-hide');VH1.veilClose(vl);}});
});
document.querySelectorAll('[data-vh1half]').forEach(b=>{if(b.__vh)return;b.__vh=1;b.addEventListener('click',()=>{const h=b.closest('figure').querySelector('.vh-1-vl');if(!h)return;
  h.__run=(h.__run||0)+1;h.classList.remove('vh-1-gone','vh-1-done');VH1.setAt(h.querySelector('canvas.lqo'),.5);});});
document.querySelectorAll('.pf.vh-1-srch').forEach(fg=>{
  const ph=fg.querySelector('.ph'), res=ph.querySelector('.vh-1-res'), qx=ph.querySelector('.vh-1-sf .q'), hit=res.innerHTML;
  const S={hit:['실버',hit],
    none:['유리등','<div class="vh-1-noh">'+__EMPTY__+'</div>'],
    load:['실버리','<div class="vh-1-loading">검색 중…</div>']};
  fg.querySelectorAll('[data-q]').forEach(b=>b.addEventListener('click',()=>{const s=S[b.dataset.q];qx.textContent=s[0];res.innerHTML=s[1];
    fg.querySelectorAll('[data-q]').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));}));
});};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>""")
OV_JS = OV_JS.replace("__EMPTY__", json.dumps(empty("「유리등」에 맞는 문서가 없어요",
                                                    "이름이나 본문의 다른 단어로 검색해 보세요. 보관한 문서는 검색하지 않아요."), ensure_ascii=False))

HOME_JS = (HOME_JS.replace("__PROJ__", json.dumps([[p[0], p[1], art(p[3], 86, 48)] for p in PROJ], ensure_ascii=False))
           .replace("__MI__", json.dumps({"up": ic("vh-1-up", 17, 1.5), "dn": ic("vh-1-dn", 17, 1.5), "book": ic("book", 17, 1.5),
                                          "star": ic("vh-1-staro", 17, 1.5)}, ensure_ascii=False)))

OV_REF = [
    ("위 막대", "≡ · 2단 머리(위 줄 「서재」 / 프로젝트 이름) · 「저장됨」", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "≡ · 프로젝트 이름 · 저장 상태(Overview.kt 193–197)"),
    ("표지 · 제목 · 소개", "16:9 그림 + 1px 테 + 연필 · 세리프 20px · 회색 11.5px", "—", "112dp(펼침 192dp) · 그 자리에서 고치기 · 빈 소개 「한 줄 소개 쓰기」(361–371)"),
    ("찾기", "채운 칸 · 테 없음 · 커서만 · 바늘 ✕(네모 모서리 — 4판 판 문법)", "바늘 ✕ — 3+", "SearchField 채운 칸 · 포커스 테 없음 · 「검색 중…」 · 없음(Components.kt 269–293 · Overview.kt 248, 324–331)"),
    ("이어 쓰기", "행 면 판 · 라벨 앞 ◆ · 블록 한 줄 · 아이보리 알약", "◆: 조사 목록 · 일정 Progress · 확률 창 · 의뢰 할 일 — 4", "「이어 쓰기 · 장」 · 비면 「원고가 비어 있어요」 · 「첫 장 쓰기」(511–525)"),
    ("분류 목록", "짙은 반투명 행 47px · 오른쪽 큰 흰 숫자 + 세는 말", "짙은 행 — 3 · 큰 숫자 — 7", "원고 · 분류 · 추리 보드 · 분류 추가 · 보관한 문서 · 펼침 2칸(602–660)"),
    ("큰 효과 — 새 문서 시트", "수은 막이 시트 자리에서 450ms(앱 MercuryVeil 셰이더 원본)", "트레일러 S1 · 리뷰 S6(sp-motion-vfx.md 1.1)", "시트 구성 · 종류별 칸 · 만들기 꺼짐(NewDocSheet.kt) · 화면끼리 수은 막 760은 그대로(LiquidNav.kt 74)"),
    ("종류 칸", "앱 KindCapsule 그대로(회색 바탕 · 고른 칸 surface 면 + 1dp outline · 글 onSurface / 안 고른 칸 onSurfaceVariant · 40dp)", "—(브리프 4: 앱 그대로)", "한 줄 · 칸 고르게 · 「기타 ▾」 1.4배(core/ui NewDocSheet.kt 347–410)"),
    ("입력 포커스 · 체크", "새 문서 = 앱 보라 · ~경 체크 = 보라", "—", "accentTextFieldColors(NewDocSheet.kt 112–120 · 282 · 293)"),
    ("확인 창", "붓질 띠 제목 · 붉은 글 먹 알약 오른쪽 아래", "확인 창 — 5", "글 · 단추 자리(683–686)"),
    ("알림", "괘선 사이 알림 + 「즐겨찾기」 먹 알약", "괘선 알림 — 4", "글 · 동작(179–183)"),
    ("패널", "앱 ProjectPanel 그대로", "—(브리프 4)", "반대 색 띠 · 둥근 네모 셋 · 찾기 막대 · 보라 막대 · 장 번호 금 · 쓰는 중 구슬(ProjectPanel.kt 101–200)"),
]

OV_SPEC = [
    ("찾기 칸", "42px · 채운 칸 #222222 / #f0f0f0 · 글 11.5px · ✕ 38px", "포커스 = 커서 1×14px만", "—"),
    ("분류 줄", "47px(60dp) · 1px 테 · 아이콘 17px · 제목 12px 500 · 보조 9.5px · 수 가는 세리프 20px 흰 + 세는 말 9.5px · › 15px", "눌림 = 면 +8%", "—"),
    ("이어 쓰기 판", "안쪽 9 · 10px · ◆ 5px #b4b4b4 · 라벨 10.5px · 블록 11px · 알약 38px", "—", "—"),
    ("시트(수은 막)", "시트 자리만 · 막 띠 16px", "시트 0ms부터 누름", "막 450 · 덮개 200 · 닫힘 300 강조 가속 · 동작 줄이기 = 150 투명도"),
    ("종류 칸", "바탕 #222222 / #f0f0f0 · 칸 31.6px(40dp) · 글 10.3px(13sp) 600 · 칸 사이 1.6px · 안쪽 2.4px", "고른 칸 = #191919 / #fcfcfc 면 + 1px outline #606060 / #bbbbbb · 글 1단", "즉시(앱)"),
    ("이름 칸", "42px · 1px #8c8c8c · 라벨 9px", "포커스 = 보라 #C4B8F4 / #4B3AA6 1px + 안 .6px · 커서 보라", "—"),
    ("체크(~경)", "15px 칸 · 1.5px 테", "켜짐 = 앱 보라 + ✓", "즉시"),
    ("패널(앱)", "240px · 둥근 네모 38px · 찾기 막대 41px(52dp) · 줄 46px · 장 · 최근 줄 38px · 머리 9.5px", "지금 = 보라 막대 + 면 + 굵게", "300 강조 감속"),
    ("결과 줄", "47px · 첫 글자 표식 26px(장 22px) · 보조 두 줄까지", "—", "즉시"),
]

OV_REVIEW = [
    ("사용성", "누르는 크기", "≡ · ✕ · 둥근 네모 38px · 분류 줄 47px · 패널 줄 46px · 알약 38px · 장 · 최근 줄 38px", "종류 칸 31.6px(= 앱 40dp, 48dp 미달 — 주의, 앱 그대로)"),
    ("사용성", "글 · 대비", "분류 제목 12px · 보조 9.5px · 수 20px · 종류 글 10.3px · 제목 20px. 3단 #9a9aa3 먹 위 약 6.6 : 1", "—"),
    ("사용성", "종류 칸 고름 대비", "고른 칸 = 면(#191919 / #fcfcfc)이 바탕(#222222 / #f0f0f0)과 다르고 글이 1단으로 올라감 + 1px outline", "테 #606060 · 면 차이가 약해 고른 칸이 덜 보임(앱 그대로 — 테만 누르는 칸 테 #8c8c8c로 올릴지 정해 주세요)"),
    ("사용성", "흐름", "찾기 · 이어 쓰기 · 분류 · 새 문서 · 패널 · 확인 창 · 알림 순서 · 글 앱 그대로", "분류 줄 글은 수와 이름으로 나눠 놓음(글은 같음)"),
    ("사용성", "기다림", "「새 문서」 → 시트 0ms부터 누름(막은 누를 수 없는 겹) · 다 보임 450ms · 종류 바꿈 · 찾기 결과 즉시", "앱 시트 오름(M3 기본)과 길이 차이는 미측정"),
    ("사용성", "끔 · 오류 · 빈 상태", "만들기 꺼짐 .38 · 확인 창 붉은 글 · 지울 수 없는 분류 알림 · 빈 프로젝트(숫자 없음)", "—"),
    ("난잡함", "큰 효과 수(한 화면)", "1 — 「새 문서」 수은 막. 찾기 · 확인 창 · 패널 · 종류 바꿈은 작은 움직임만", "패널로 화면을 옮기는 수은 막 760은 앱 화면 전환(다른 화면)"),
    ("난잡함", "장식 종류", "2단 머리 · ◆ · 큰 숫자(줄마다 흰 1) · 알약 = 4. 분류 줄에 띠 · 금 없음", "—"),
    ("난잡함", "금 · 남청 · 보라", "금: 0(개요 본문) — 패널을 열면 금 선 · 장 번호 · 별 / 남청: 0 / 보라: 시트 포커스 1 · 체크 1 · 패널 지금 막대 1", "줄 안 숫자는 흰색(금 자리를 줄임)"),
    ("성능", "폴드8", "수은 막 = 앱 2D 셰이더를 시트 면적에서 450ms 한 번", "미측정"),
]


def notes(ref, spec, review, js, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — H · 게임 근거 · 앱에서 그대로 둔 것</h3>'
            + ref_table(ref, head=("항목", "H", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))
            + '<h3 style="margin-top:18px">사양 — Compose로 옮길 값(폭 300px = 380dp, ×0.79)</h3>'
            + ref_table(spec, head=("부품", "크기 · 간격 · 글(dp · sp)", "상태(눌림 · 고름 · 끔 · 포커스)", "움직임(ms · 이징)"))
            + '<h3 style="margin-top:18px">검토 — 사용성 · 난잡함 · 큰 효과 · 기다림</h3>' + ref_table(review, head=("갈래", "항목", "결과", "비고")) + extra + js)


SECTIONS = [
    {"id": "vh-home", "nav": "사무소", "title": "사무소 — 큰 효과 = 「열기」 녹는 전환(앱 원본 그대로)",
     "lede": "무대는 앱 효과 원본(실시간 유리 모래시계)을 앱 먹 바탕 그대로 띄웠고, 「열기」를 누르면 앱 HomeMelt 그대로 모래시계가 녹아 화면을 덮은 뒤 밀려 올라가며 개요가 드러난다(1800ms). "
             "이 화면에서 큰 효과는 그것 하나 — 시트 · 정리 · 알림은 앱 CvMotion 작은 움직임만. 멈춘 화면은 4판 문법(육각 알약 · 2단 머리 · 큰 숫자 · ◆ · 괘선 알림 · 바늘 ✕). 구성 · 글 · 순서는 Home.kt · HomeArrange.kt 그대로.",
     "items": [home_live(), home_sheet(), home_arrange(), home_removed(), home_empty(), home_light(), home_wide()],
     "notes": notes(HOME_REF, HOME_SPEC, HOME_REVIEW, HOME_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 사무소 정리의 부제 「즐겨찾기 N개」를 목록 위 큰 숫자 줄로. ② 끝 칸 「+」를 1px 고리 단추로(크기 · 자리 그대로). '
                    '③ 펼친 요약 판의 「원고 N장 · 위키 N」을 큰 숫자 줄로, 「최근에 쓴 곳」 아이콘(EditNote)을 ◆로. ④ 시트 제목 위 줄 「사무소」(앱 시트에는 제목만). '
                    '⑤ 사무소의 「새 프로젝트」 시트에는 수은 막을 걸지 않음 — 서재 시트와 다름(화면당 큰 효과 하나 규칙).</p>')},
    {"id": "vh-library", "nav": "서재", "title": "서재 — 시트는 수은 막을 타고, 보관한 책은 먹으로 번져 사라짐",
     "lede": "멈춘 화면은 4판 문법(2단 머리 · 큰 숫자 · 아이보리 알약 · 확인 창에만 붓질 띠), 이어 쓰기 판 · 패널 · 고름 색은 앱 그대로. 움직임 둘: "
             "「새 프로젝트」 시트는 앱 수은 막 셰이더 원본을 시트 자리에서 450ms, 「보관」은 누른 곳에서 먹이 번져 책을 덮고 걷히는 450ms(새 효과). 상태(숫자 · 알림 · 되돌리기)는 누른 순간 바뀌고 효과는 누를 수 없는 겹이라 기다림이 늘지 않는다. "
             "예시 세계는 사무소와 같다(진행 중 5 · 보관 1 · 즐겨찾기 4). ① · ③ · ⑥은 눌러 볼 수 있다.",
     "items": [lib_live(), lib_sheet(), lib_menu(), lib_delete(), lib_empty(), lib_light(), lib_drawer(), lib_wide()],
     "notes": notes(LIB_REF, LIB_SPEC, LIB_REVIEW, LIB_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 글자표와 「서재」를 2단 머리 하나로, 「진행 중 N · 보관 M」은 큰 숫자 줄로. ② 이어 쓰기 메타 「원고 3장 · 위키 12」를 흰 숫자 줄로. '
                    '③ 시트 위 줄 「서재」. ④ 앱 시트 오름 대신 수은 막(셰이더는 앱 원본, 시트 자리 · 450ms는 새 쓰임새). ⑤ 보관 순간에 먹 번짐(앱에는 보관 순간 효과가 없음 — Moments.kt 54–64). '
                    '<b>그리지 않은 것</b> · 이름 · 소개 수정 창 · 파일 내보내기 진행 · 예시 세계 만드는 중.</p>')},
    {"id": "vh-overview", "nav": "개요", "title": "개요 — 큰 효과는 「새 문서」 수은 막 하나",
     "lede": "프로젝트 첫 화면 · 「새 문서」 시트 · 프로젝트 패널 · 분류 삭제 확인 창 · 빈 프로젝트 · 찾기 · 밝게 · 펼친 화면. 무엇이 어디 있는지 · 순서 · 글은 Overview.kt · NewDocSheet.kt · ProjectPanel.kt 그대로, "
             "겉만 4판 문법(짙은 반투명 행 + 오른쪽 숫자 열 · ◆ 이어 쓰기). 종류 칸 · 입력 포커스 · 패널은 앱 그대로(브리프 4). 개요에는 보관 동작이 없어 큰 효과는 「새 문서」 시트의 수은 막 하나다. ① · ② · ⑦은 눌러 볼 수 있다.",
     "items": [ov_main(), ov_sheet(), ov_panel(), ov_delete(), ov_empty(), ov_search(), ov_light(), ov_wide()],
     "notes": notes(OV_REF, OV_SPEC, OV_REVIEW, OV_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 분류 줄 보조 글 「4명 · 마거릿 인, …」을 수(오른쪽 큰 숫자 + 세는 말)와 이름(보조 줄)으로 나눠 놓음. ② 위 막대 위 줄 「서재」(상위 화면 이름). '
                    '③ 이어 쓰기 라벨 앞 ◆. ④ 찾기 칸 모서리를 앱 둥근 알약에서 네모로(4판 판 문법 — 채운 칸 · 테 없음 · 커서만은 앱 그대로). ⑤ 「새 문서」 시트 오름 대신 수은 막 450. '
                    '<b>그리지 않은 것</b> · 「프로젝트를 열 수 없어요」 오류 화면 · 분류 추가 · 편집 창 · 읽기만 알림 · 이름 · 소개 수정 창.</p>')},
]
