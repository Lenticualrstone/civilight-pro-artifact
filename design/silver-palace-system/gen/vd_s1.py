"""4판 변형 D 「밝은 종이 우세」 — 화면 1: 사무소 · 서재 · 개요 (접두사 vd-1-).

밝게가 주 화면(각 구역 ①은 밝게): 바탕 아이보리 #F4F1EA · 종이(카드 · 시트 · 읽는 면) #FCFCFC + 1px rgba(0,0,0,.12)
· 위 막대 = 상태 막대까지 덮는 전체 폭 남청 띠 #283152(글 #EEEEEE, 2단 머리 위 줄 #B9C3E0) — 화면 제목은 띠 안에만.
어둡게는 반전판(바탕 #111111 · 판 #1a1a1a · 띠 #1E2640). 근거: 게임의 뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문(「아이보리 종이 + 짙은 머리 띠」 4곳).

남청은 세 자리에만: 위 막대 띠 · 확인 창 제목 띠 · 지금 항목(왼쪽 3dp). 금은 고름(종류 캡슐 · 체크) · 숫자 · 앱 상태 표식(별 · 쓰는 중 점). 입력 포커스는 앱 보라, 누르는 칸의 테는 #7a7a7a(어둡게 #8c8c8c), 모서리 0.
움직임 성격 = 눌리고 찍힘(vd.press 90ms 0.97배 → 150ms 놓임) · 종이가 미끄러져 겹침(아래 종이 투명도 .6).

화면 구성 · 글 · 누르는 순서 · 눌러 보기는 3판 모듈(v3_home · v3_library · v3_overview)과 4판 견본(v4_library) · 1차 A(va_s1)에서 가져와 겉만 D로 바꿨다.
앱 코드에서 다시 확인한 것(읽기만):
- Home.kt 162–170 StageInk(무대 글 · 단추 색은 테마와 무관), 302 기본 배치 = 전체 화면, 469–486 전체 화면(≡ · 서재 아이콘만),
  489–509 「무대 안」 배치: CvTopBar(테마) 아래 먹 무대 — 아래 글(HomeBottom)은 무대 안에 있고, 그 밑은 시스템 막대 높이만큼 테마 바탕.
- HomeArrange.kt 155–160 위 막대(✕ · 「사무소 정리」 · 부제 「즐겨찾기 N개」 · 「완료」) · 141–145 「사무소에서 뺐어요 · 되돌리기」 · 344–348 메뉴 넷. 사무소에는 확인 창이 없다.
- app ProjectPanel.kt · lilac-raven.theme.json surfaceMap: 사이드 패널은 「반대 색 띠」(밝게 = 흰 종이 위 검은 띠 #202020, 어둡게 = 흰 띠 #EEEEEE).
- Library.kt 277–284 위 줄 · 395–403 영구 삭제 · 418–438 첫 실행(EmptyState = 제목 + 안내, 아이콘 없음) · 333–366 펼친 화면, LibraryShelf.kt 102–112.
- Overview.kt 181 · 193–197 · 248 · 324–331 · 505–525 · 600–656 · 684–687 · 700–730, core/ui NewDocSheet.kt 262–326(종류 캡슐 한 줄), Components.kt 121–140 · 300–321.
"""
import json

from base import ic, phone, wide, IC
from v4_kit import (art, pill, row, toast, num, needle_x, ref_table)
import dm

PREFIX = "vd-1-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    NIGHT = _m["gl"].TOK["night"]          # 무대 효과 바탕(#111111) — 캔버스 뒤 CSS도 같은 값(이음매 없게)
    HUES = [_H._hue_of(c) for c in ("#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6")]

IC.setdefault("vd-1-l", '<path d="M15 6l-6 6 6 6"/>')
IC.setdefault("vd-1-up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("vd-1-dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("vd-1-staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("vd-1-starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')
IC.setdefault("vd-1-edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vd-1-export", '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>')
IC.setdefault("vd-1-arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vd-1-unarch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>')
IC.setdefault("vd-1-del", '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>')
IC.setdefault("vd-1-books", '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>')
IC.setdefault("vd-1-qr", '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>')
IC.setdefault("vd-1-box", '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>')
IC.setdefault("vd-1-dash", '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>')
IC.setdefault("vd-1-tune", '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>')
IC.setdefault("vd-1-gem", '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>')
IC.setdefault("vd-1-fopen", '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>')
IC.setdefault("vd-1-cloud", '<path d="M7 18h10a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.2 9.2 4.4 4.4 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>')

# ═══════════════════════════ CSS ═══════════════════════════
CSS = r"""
/* ═════ 변형 D · 화면 1 (vd-1-) ═════ */
.vd-1-hide{display:none!important}
/* D 값 — 밝게(주): 아이보리 바탕 · 종이 #FCFCFC + 1px .12 · 글 #202020 / #646464 / #6b6b6b */
.pf.vd-1 .ph.lt .v4-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.28);
  --v4-pn:#FCFCFC;--v4-solid:#FCFCFC;--v4-row:#FCFCFC;--v4-in:#FCFCFC;--v4-cur:#ECEEF7;--v4-curbar:#3A4A8C;--v4-gold:#76685A;--v4-danger:#B3261E;--vd1-fb:#7a7a7a;--vd1-fo:#4B3AA6}
/* 어둡게(반전판): 바탕 #111111 · 판 #1a1a1a */
.pf.vd-1 .ph.dk .v4-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#8c8c94;--v4-ln:rgba(238,238,238,.14);--v4-ln2:rgba(238,238,238,.28);
  --v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-row:#1a1a1a;--v4-in:#161616;--v4-cur:#283152;--v4-curbar:#8FB2F2;--v4-gold:#C2AE98;--v4-danger:#F2B8B5;--vd1-fb:#8c8c8c;--vd1-fo:#C4B8F4}
.pf.vd-1 .ph .sbar{color:#eeeeee!important;z-index:9}
/* D 공통: 누르는 칸의 테(입력칸 · 찾기 · 체크) = 밝게 #7a7a7a / 어둡게 #8c8c8c(3:1 넘게) · 입력 포커스 = 앱 보라(accentTextFieldColors) · 모서리 0 */
.pf.vd-1 .v4-in{border-color:var(--vd1-fb)}
.pf.vd-1 .v4-in.on{border-color:var(--vd1-fo);box-shadow:inset 0 0 0 1px var(--vd1-fo)}.pf.vd-1 .v4-in.on .lb{color:var(--vd1-fo)}
.pf.vd-1 .v4-in .cur{background:var(--vd1-fo)}     /* 위 막대 띠(또는 무대)가 상태 막대까지 덮는다 — 늘 밝은 글 */
.pf.vd-1 .v4-v .v4-pill.pr>span{font-weight:500}

/* ── vd.press 눌림 = 90ms 0.97배 → 놓임 150ms 표준(되튐 없음) ── */
.pf.vd-1 .v4-pill,.pf.vd-1 .vd-1-p{transition:transform 150ms cubic-bezier(.2,0,0,1)}
.pf.vd-1 .v4-pill:active,.pf.vd-1 .vd-1-p:active{transform:scale(.97);transition-duration:90ms}
.pf.vd-1 .v4-row[data-act]:active{background:rgba(0,0,0,.05)}
.pf.vd-1 .ph.dk .v4-row[data-act]:active{background:rgba(238,238,238,.07)}
.pf.vd-1 [role=button]:focus-visible,.pf.vd-1 button:focus-visible{outline:2px solid var(--v4-t1,#202020);outline-offset:2px}
.pf.vd-1 .vd-1-off{opacity:.38;pointer-events:none}
@media (prefers-reduced-motion:reduce){.pf.vd-1 .v4-pill:active,.pf.vd-1 .vd-1-p:active{transform:none;opacity:.8}}
body.rm .pf.vd-1 .v4-pill:active,body.rm .pf.vd-1 .vd-1-p:active{transform:none;opacity:.8}

/* ── 위 막대 = 전체 폭 남청 띠(상태 막대 24px + 막대 50px = 64dp). 제목은 띠 안에만 ── */
.pf.vd-1 .v4-top.vd-1-bar{top:0;height:74px;padding:24px 4px 0;box-sizing:border-box;background:#283152;z-index:3;
  --v4-t1:#EEEEEE;--v4-t2:#EEEEEE;--v4-t3:#B9C3E0;--v4-ln:rgba(238,238,238,.26);--v4-ln2:rgba(238,238,238,.4);--v4-solid:#283152;--v4-gold:#C2AE98}
.pf.vd-1 .ph.dk .v4-top.vd-1-bar{background:#1E2640;--v4-solid:#1E2640}
.pf.vd-1 .vd-1-bar .tt b{font-size:15.5px}
.pf.vd-1 .vd-1-bar .ld{border-radius:50%}
.pf.vd-1 .vd-1-bar .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
.pf.vd-1 .vd-1-bar .v4-pill{margin-right:4px}
.vd-1-save{display:flex;align-items:center;gap:4px;padding:0 10px 0 4px;font-size:9.5px;color:#B9C3E0;white-space:nowrap;flex:none}

/* ── 종이 · 판 ── */
.vd-1-paper{background:var(--v4-row);border:1px solid var(--v4-ln)}
/* 덮개 = 앱 BackdropMotion(Backdrop.kt 59–64): 검정 .32(흐림 되는 기기는 + 흐림 16dp, .40은 흐림 못 하는 기기만), 열기 200ms · 닫기 150ms 표준. 무대 위도 같은 값 */
.pf.vd-1 .ph.lt .v4-dim{background:rgba(0,0,0,.32)}
.pf.vd-1 .ph.dk .v4-dim{background:rgba(0,0,0,.32)}
.pf.vd-1 .v4-pn.v4-sheet{border:1px solid var(--v4-ln);border-width:1px 0 0;padding:8px 16px 16px}
.pf.vd-1 .ph.lt .v4-pn.v4-sheet{box-shadow:0 -4px 16px rgba(0,0,0,.07)}
.pf.vd-1 .ph.dk .v4-pn.v4-sheet{box-shadow:0 -6px 18px rgba(0,0,0,.45)}
.pf.vd-1 .v4-pn.v4-sheet .hdl{background:rgba(0,0,0,.22)}
.pf.vd-1 .ph.dk .v4-pn.v4-sheet .hdl{background:rgba(238,238,238,.3)}
.vd-1-st{margin:0;font:400 17px/1.35 var(--fsr);color:var(--v4-t1)}        /* 시트 제목 — 띠 없이 세리프 먹 글 */
.vd-1-fl{margin-top:16px}
/* 확인 창 = 종이 몸 + 남청 머리 띠(왼→오로 그어짐 vd.band) */
.pf.vd-1 .v4-pn.vd-1-dlg{left:20px;right:20px;top:50%;transform:translateY(-50%);padding:0 0 12px;overflow:hidden;border:1px solid var(--v4-ln)}
.pf.vd-1 .ph.lt .v4-pn.vd-1-dlg{box-shadow:0 10px 28px rgba(0,0,0,.12)}
.pf.vd-1 .ph.dk .v4-pn.vd-1-dlg{box-shadow:0 14px 34px rgba(0,0,0,.55)}
.vd-1-dh{padding:11px 16px 10px;font:400 15px/1.45 var(--fsr);color:#EEEEEE;background:linear-gradient(#283152,#283152) 0 0/100% 100% no-repeat}
.ph.dk .vd-1-dh{background-image:linear-gradient(#1E2640,#1E2640)}
.pf.vd-1 .vd-1-dlg p.d{margin:12px 16px 0;font-size:11px;line-height:1.6}
.pf.vd-1 .vd-1-dlg .v4-acts{padding:0 16px;margin-top:16px}
/* 메뉴 = 종이 판 · 줄 38px(48dp) */
.vd-1-mn{width:176px;padding:4px 0;border:1px solid var(--v4-ln)!important}
.ph.lt .vd-1-mn{box-shadow:0 8px 20px rgba(0,0,0,.12)}
.ph.dk .vd-1-mn{box-shadow:0 12px 28px rgba(0,0,0,.55)}
.vd-1-mn .v4-row{min-height:38px;cursor:pointer;background:none;border-color:transparent;font-size:11.5px;padding:0 10px;margin:0;gap:9px}
.vd-1-mn .v4-row+.v4-row{margin-top:0}
.vd-1-mn .v4-row.off{opacity:.38;pointer-events:none}
.vd-1-mn hr{border:0;height:1px;background:var(--v4-ln);margin:4px 0}
.vd-1-live .vd-1-mn{display:none}
.vd-1-live .vd-1-mn.on{display:block}
/* 알림 = 앱 스낵바처럼 반대 색 띠(밝게 = 먹 띠) + 괘선 사이 */
.pf.vd-1 .ph.lt .v4-toast{--v4-solid:#202020;--v4-t1:#FCFCFC;--v4-t2:rgba(252,252,252,.72);--v4-ln2:rgba(252,252,252,.34);box-shadow:0 6px 16px rgba(0,0,0,.16)}
.pf.vd-1 .ph.dk .v4-toast{--v4-solid:#eeeeee;--v4-t1:#111111;--v4-t2:rgba(17,17,17,.7);--v4-ln2:rgba(17,17,17,.34);box-shadow:0 6px 16px rgba(0,0,0,.5)}
.pf.vd-1 .v4-toast .v4-pill{--b:var(--v4-ln2);--f:var(--v4-solid);--t:var(--v4-t1);--d:var(--v4-t2)}
.vd-1-live .v4-toast{display:none}
.vd-1-live .v4-toast.on{display:flex}
/* 지금 항목 — 왼쪽 3dp 남청 + 옅은 남청 면 */
.pf.vd-1 .v4-cur{background:var(--v4-cur)!important;box-shadow:inset 3px 0 0 var(--v4-curbar)}
/* 사이드 패널 = 반대 색 띠(앱): 밝게 #202020 / 어둡게 #EEEEEE. 지금 항목은 띠 위 남청 */
.vd-1-bp{--v4-t1:#FCFCFC;--v4-t2:rgba(252,252,252,.72);--v4-t3:rgba(252,252,252,.68);--v4-ln:rgba(252,252,252,.16);--v4-ln2:rgba(252,252,252,.32);
  --v4-pn:#202020;--v4-solid:#202020;--v4-in:#2a2a2a;--v4-row:transparent;--v4-cur:#283152;--v4-curbar:#8FB2F2;--v4-gold:#C2AE98;--vd1-fb:#8c8c8c;--vd1-fo:#C4B8F4;color:#FCFCFC}
.ph.dk .vd-1-bp{--v4-t1:#111111;--v4-t2:rgba(17,17,17,.68);--v4-t3:rgba(17,17,17,.68);--v4-ln:rgba(17,17,17,.14);--v4-ln2:rgba(17,17,17,.3);
  --v4-pn:#eeeeee;--v4-solid:#eeeeee;--v4-in:#e4e4e4;--v4-cur:#ECEEF7;--v4-curbar:#3A4A8C;--v4-gold:#76685A;--vd1-fb:#7a7a7a;--vd1-fo:#4B3AA6;color:#111111}
.pf.vd-1 .v4-pn.vd-1-bp{border:0;box-shadow:6px 0 18px rgba(0,0,0,.18)}
.vd-1-bp .v4-row{font-size:12px;background:none;border:0;margin:0;padding-left:12px}
.vd-1-bp .v4-row+.v4-row{margin-top:0}
.vd-1-bp .v4-row .end{font-size:10px}
.vd-1-bp hr{border:0;height:1px;background:var(--v4-ln);margin:6px 4px}
.vd-1-bp .vd-1-wm{display:block;padding:0 8px;font:400 18px/1.3 var(--fsr)}
.vd-1-bp .vd-1-mk{display:block;width:38px;height:1px;background:var(--v4-gold);margin:7px 8px 10px}  /* 앱 markOnBand 짧은 선 */
.vd-1-sp{flex:1}
/* 큰 숫자 · 구역 머리(세리프 + 괘선) */
.vd-1-cnt{display:flex;align-items:baseline;gap:6px;padding:12px 16px 10px;font-size:10px;color:var(--v4-t2)}
.vd-1-cnt .v4-num{font-size:26px;margin-right:8px}
.vd-1-hd{display:flex;align-items:center;gap:10px;height:38px;padding:0 4px 0 16px}
.vd-1-hd h4{margin:0;font:400 15px/1.3 var(--fsr);color:var(--v4-t1);white-space:nowrap}
.vd-1-hd .rl{flex:1;height:1px;background:var(--v4-ln2);transform-origin:left center}
.vd-1-ac{height:38px;display:flex;align-items:center;gap:2px;padding:0 6px 0 4px;font-size:10.5px;color:var(--v4-t2);cursor:pointer;white-space:nowrap}

/* ── 움직임 토큰 ── */
@keyframes vd-1-up{from{transform:translateY(100%)}to{transform:none}}
@keyframes vd-1-down{from{transform:none}to{transform:translateY(100%)}}
@keyframes vd-1-pop{from{opacity:0;transform:translateY(-50%) scale(.97)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vd-1-popx{from{opacity:1;transform:translateY(-50%)}to{opacity:0;transform:translateY(-50%) scale(.97)}}
@keyframes vd-1-band{from{background-size:0% 100%}to{background-size:100% 100%}}
@keyframes vd-1-fade{from{opacity:0}to{opacity:1}}
@keyframes vd-1-fo{from{opacity:1}to{opacity:0}}
@keyframes vd-1-drop{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
@keyframes vd-1-rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@keyframes vd-1-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes vd-1-slide{from{transform:translateX(-100%)}to{transform:none}}
@keyframes vd-1-slidex{from{transform:none}to{transform:translateX(-100%)}}
.vd-1-in.v4-sheet{animation:vd-1-up 300ms cubic-bezier(.05,.7,.1,1) both}
.vd-1-out.v4-sheet{animation:vd-1-down 200ms cubic-bezier(.3,0,.8,.15) both}
.vd-1-in.vd-1-dlg{animation:vd-1-pop 250ms cubic-bezier(.05,.7,.1,1) both}
.vd-1-in.vd-1-dlg .vd-1-dh{animation:vd-1-band 300ms cubic-bezier(.05,.7,.1,1) 60ms both}
.vd-1-in.vd-1-dlg .vd-1-dh span{animation:vd-1-fade 150ms linear 190ms both}
.vd-1-out.vd-1-dlg{animation:vd-1-popx 150ms cubic-bezier(.3,0,.8,.15) both}
.vd-1-in.vd-1-mn{animation:vd-1-drop 150ms cubic-bezier(.2,0,0,1) both}
.vd-1-in.v4-dim{animation:vd-1-fade 200ms cubic-bezier(.2,0,0,1) both}
.vd-1-out.v4-dim{animation:vd-1-fo 150ms cubic-bezier(.2,0,0,1) both}
.vd-1-in.vd-1-drw{animation:vd-1-slide 300ms cubic-bezier(.05,.7,.1,1) both}
.vd-1-out.vd-1-drw{animation:vd-1-slidex 200ms cubic-bezier(.3,0,.8,.15) both}
.vd-1-in.v4-toast{animation:vd-1-rise 200ms cubic-bezier(.2,0,0,1) both}
.vd-1-in.v4-toast .rl{animation:vd-1-rule 300ms cubic-bezier(.2,0,0,1) both}
.vd-1-in .vd-1-hd .rl,.vd-1-hd.vd-1-in .rl{animation:vd-1-rule 300ms cubic-bezier(.2,0,0,1) both}
@media (prefers-reduced-motion:reduce){
  .vd-1-in.vd-1-dlg .vd-1-dh,.vd-1-in.vd-1-dlg .vd-1-dh span,.vd-1-in.v4-toast .rl,.vd-1-in .vd-1-hd .rl,.vd-1-hd.vd-1-in .rl{animation:none}
  .vd-1-in.v4-sheet,.vd-1-in.vd-1-mn,.vd-1-in.v4-toast,.vd-1-in.vd-1-drw,.vd-1-in.v4-dim{animation:vd-1-fade 150ms linear both}
  .vd-1-in.vd-1-dlg{animation:none}
  .vd-1-out.v4-sheet,.vd-1-out.vd-1-drw,.vd-1-out.v4-dim,.vd-1-out.vd-1-dlg{animation:vd-1-fo 150ms linear both}}
body.rm .vd-1-in.vd-1-dlg .vd-1-dh,body.rm .vd-1-in.vd-1-dlg .vd-1-dh span,body.rm .vd-1-in.v4-toast .rl,body.rm .vd-1-in .vd-1-hd .rl,body.rm .vd-1-hd.vd-1-in .rl{animation:none}
body.rm .vd-1-in.v4-sheet,body.rm .vd-1-in.vd-1-mn,body.rm .vd-1-in.v4-toast,body.rm .vd-1-in.vd-1-drw,body.rm .vd-1-in.v4-dim{animation:vd-1-fade 150ms linear both}
body.rm .vd-1-in.vd-1-dlg{animation:none}
body.rm .vd-1-out.v4-sheet,body.rm .vd-1-out.vd-1-drw,body.rm .vd-1-out.v4-dim,body.rm .vd-1-out.vd-1-dlg{animation:vd-1-fo 150ms linear both}

/* 캡션 아래 단추 줄 */
.vd-1-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.vd-1-btns button{font:500 11px/1 var(--fs);padding:6px 10px;border-radius:12px;border:1px solid var(--ln,#ccc);background:none;cursor:pointer;color:inherit}
.vd-1-btns button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}

/* ═════ 사무소 — 무대는 앱 효과 원본(먹, 어느 테마에서나) ═════ */
.pf.vd-1-h.vd-1-full .ph.dk,.pf.vd-1-h.vd-1-full .ph.lt{background:%NIGHT%!important}
.vd-1-h .hmsw.fbsw{position:absolute;inset:0;z-index:0}
.vd-1-h .lqst.hm6,.vd-1-h .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:%NIGHT%}
.vd-1-h .trL{background:#F4F1EA}
.vd-1-h .ph.dk .trL{background:#111111}
/* 「무대 안」: 띠(테마) 아래 먹 무대, 맨 아래 시스템 막대 높이(24dp = 19px)는 테마 바탕 */
.vd-1-stg{position:absolute;left:0;right:0;top:74px;bottom:19px;overflow:hidden;background:%NIGHT%}
.vd-1-nvs{position:absolute;left:0;right:0;bottom:0;height:19px;display:grid;place-items:center;z-index:2}
.vd-1-nvs i{width:72px;height:3px;border-radius:2px;background:rgba(32,32,32,.42)}
.ph.dk .vd-1-nvs i,.vd-1-nvs.fs i{background:rgba(243,241,236,.55)}
/* 끝 칸 「+」 = 앱 PlusOnStage(64dp 둥근 유리 + 1px 선) */
.vd-1-h .hmplus{top:50%;width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;background:rgba(255,255,255,.12);color:#F3F1EC;box-shadow:inset 0 0 0 1px rgba(255,255,255,.35)}
.vd-1-ui{position:absolute;inset:0;z-index:3;pointer-events:none;color:#F3F1EC}
.vd-1-ui button,.vd-1-ui .v4-pill{pointer-events:auto}
.vd-1-tp{position:absolute;left:6px;right:6px;top:27px;height:38px;display:flex;justify-content:space-between}
.vd-1-ib{width:38px;height:38px;display:grid;place-items:center;color:#F3F1EC;cursor:pointer;pointer-events:auto;border-radius:50%}
.vd-1-bt{position:absolute;left:16px;right:16px;bottom:26px;display:flex;flex-direction:column;align-items:center;gap:11px}
.vd-1-stg .vd-1-bt{bottom:10px}
.vd-1-h .hmts{position:relative;width:100%;height:78px;margin:0}
.vd-1-h .hmt{position:absolute;left:0;right:0;top:auto;bottom:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px;padding:0;pointer-events:none}
.vd-1-h .hmt b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font:500 19px/1.28 var(--fsr);color:#F3F1EC;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.vd-1-h .hmt span{font-size:11px;line-height:1.45;color:#D2CFC8;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.vd-1-h .hmt small{font-size:9.5px;line-height:1.4;color:#A9A59D;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.vd-1-ctl{display:flex;align-items:center;gap:11px}
.vd-1-rd{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:#F3F1EC;cursor:pointer;pointer-events:auto;
  background:rgba(255,255,255,.12);box-shadow:inset 0 0 0 1px rgba(255,255,255,.35)}
.vd-1-rd.off{opacity:.35;pointer-events:none!important}
.vd-1-ctl .v4-pill>span{min-width:76px;font-size:12.5px}
.pf.vd-1 .ph.lt .vd-1-ui .v4-pill.pr,.pf.vd-1 .ph.lt .vd-1-sum .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
.vd-1-h .hmdots{display:flex;gap:5px;align-items:center;justify-content:center;height:11px;margin:0}
.vd-1-h .hmdots i{width:4px;height:4px;border-radius:50%;background:rgba(243,241,236,.4);transition:width .2s,background .2s}
.vd-1-h .hmdots i.on{width:11px;border-radius:2px;background:#F3F1EC}
.vd-1-h .hmdots i.pl{width:9px;height:9px;border-radius:0;background:none;color:rgba(243,241,236,.5);display:grid;place-items:center}
.vd-1-h .hmdots i.pl.on{width:9px;color:#F3F1EC}
.vd-1-emp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px}
.vd-1-emp b{font:500 18px/1.3 var(--fsr);color:#F3F1EC;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.vd-1-emp span{font-size:11px;line-height:1.5;color:#D2CFC8}
/* 사무소 정리 — 테마 바탕(밝게 아이보리) + 띠 */
.vd-1-ar{position:absolute;inset:0;z-index:4;background:#F4F1EA}
.ph.dk .vd-1-ar{background:#111111}
.vd-1-ar .bd{position:absolute;left:12px;right:12px;top:80px;bottom:0}
.vd-1-hint{font-size:11px;line-height:1.5;color:var(--v4-t2);padding:4px 4px 10px}
.vd-1-arow{min-height:57px!important;padding:4px 0!important;gap:6px!important}
.vd-1-gr{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t3);flex:none;cursor:grab}
.vd-1-mcv{width:32px;height:43px;flex:none;border:1px solid var(--v4-ln);line-height:0;box-sizing:border-box}
.vd-1-mcv svg.art{width:30px;height:41px;display:block}
.vd-1-ar .tx b{display:block;font:400 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-1-ar .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-1-mo2{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer;flex:none}
.vd-1-tail{min-height:46px;display:flex;align-items:center;gap:10px;padding:0 12px;border:1px solid var(--v4-ln2);color:var(--v4-t2);font-size:11px;margin-top:4px;box-sizing:border-box}
.vd-1-tail .v4-slot{min-width:22px;min-height:22px;width:22px;height:22px}
.vd-1-tail .v4-slot::before{width:10px;margin-left:-5px}.vd-1-tail .v4-slot::after{height:10px;margin-top:-5px}
/* 펼친 화면(사무소): 앱 패널(반대 색 띠) · 무대 · 옆 요약 판(무대 위라 무대 색) */
.vd-1-w .hmsw.fbsw{left:213px}
.vd-1-mp{position:absolute;left:0;top:0;bottom:0;width:213px;z-index:4;background:var(--v4-pn);padding:14px 10px 10px;display:flex;flex-direction:column;box-sizing:border-box}
.vd-1-warea{position:absolute;left:213px;width:233px;bottom:16px;z-index:3;display:flex;justify-content:center;align-items:center;gap:11px}
.vd-1-sum{position:absolute;left:446px;right:10px;top:10px;bottom:10px;z-index:3;padding:12px 12px 10px;background:rgba(17,17,20,.86);border:1px solid rgba(255,255,255,.14);display:flex;flex-direction:column;box-sizing:border-box;color:#F3F1EC}
.vd-1-sum .vd-1-lib{align-self:flex-end;margin:-8px -8px -6px 0;flex:none}
.vd-1-sum .hmsums{position:relative;height:282px;flex:none}
.vd-1-sum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:3px;opacity:0}
.vd-1-sum .hmsum>b{font:500 17px/1.3 var(--fsr);color:#F3F1EC}
.vd-1-sum .hmsum>span.i{font-size:11px;line-height:1.45;color:#D2CFC8;margin-top:2px}
.vd-1-sum .hmsum>small{font-size:9.5px;color:#A9A59D}
.vd-1-sl{font:400 9.5px var(--fsr);color:#A9A59D;letter-spacing:.04em;margin:10px 0 3px}
.vd-1-rc{display:flex;align-items:center;gap:8px;min-height:38px;padding:0 6px;font-size:11px;color:#D2CFC8;border-bottom:1px solid rgba(255,255,255,.1)}
.vd-1-rc svg{color:#A9A59D;flex:none}
.vd-1-sum .hmsum .v4-pill{margin-top:auto;align-self:center;pointer-events:auto}
.vd-1-sum .hmjs{display:flex;flex-direction:column;gap:2px}
.vd-1-sum .hmj{display:flex;align-items:center;gap:9px;min-height:38px;height:auto;border:0;border-radius:0;background:none;color:#D2CFC8;font:400 11.5px var(--fs);text-align:left;padding:0 8px;cursor:pointer}
.vd-1-sum .hmj.on{color:#F3F1EC;font-weight:600;box-shadow:inset 3px 0 0 #8FB2F2}
.vd-1-sum .hmj i{width:6px;height:6px;border-radius:50%;flex:none}

/* ═════ 서재 ═════ */
.vd-1-lsc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.vd-1-cv{display:block;flex:none;border:1px solid var(--v4-ln);line-height:0}
.vd-1-cv svg.art{display:block}
.vd-1-hero{margin:0 13px 10px;padding:10px;cursor:pointer}
.vd-1-r1{display:flex;gap:12px}
.vd-1-inf{flex:1;min-width:0;padding-top:1px;display:flex;flex-direction:column;gap:3px}
.vd-1-lb{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em}
.vd-1-t{font:400 16px/1.25 var(--fsr);color:var(--v4-t1)}
.vd-1-ch{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-1-me{font-size:9.5px;color:var(--v4-t2);line-height:1.35}
.vd-1-q{margin:9px 0 10px;padding:0 0 0 10px;border-left:1px solid var(--v4-ln2);font:400 11px/1.6 var(--fsr);color:var(--v4-t2)}
.vd-1-q>div{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vd-1-q b{font:600 9.5px var(--fs);color:var(--v4-t1);margin-right:6px}
.vd-1-dot{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
.vd-1-shelf{display:flex;gap:11px;padding:6px 13px 0;align-items:flex-start}
.vd-1-bk{position:relative;flex:none;cursor:pointer;touch-action:none}
.vd-1-cp{position:relative;display:block;padding:5px 20px 0 1px;font-size:11px;line-height:1.3;color:var(--v4-t1)}
.vd-1-tl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vd-1-stf{display:inline-block;vertical-align:-1px;margin-right:2px;color:#76685A}
.ph.dk .vd-1-stf{color:#C2AE98}
.vd-1-cp i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.vd-1-mo{position:absolute;right:-12px;top:-4px;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.vd-1-lempty{padding:20px 22px;text-align:center}
.vd-1-lempty b{display:block;font:400 13px/1.35 var(--fsr);color:var(--v4-t1)}
.vd-1-lempty span{display:block;font-size:10px;color:var(--v4-t2);margin-top:4px;line-height:1.5}
.vd-1-fab{position:absolute;right:13px;bottom:16px;z-index:3}
.pf.vd-1 .v4-v .v4-pill.vd-1-fab>span{height:42px;padding:0 26px}
.ph.lt .vd-1-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.16))}
.ph.dk .vd-1-fab{filter:drop-shadow(0 4px 10px rgba(0,0,0,.5))}
.pf.vd-1 .v4-pn.vd-1-drw{left:0;top:0;bottom:0;width:240px;padding:34px 10px 10px;display:flex;flex-direction:column}
.vd-1-first{position:absolute;left:0;right:0;top:74px;bottom:0;display:flex;align-items:center;justify-content:center;padding:0 24px 30px}
.vd-1-es{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;width:100%}
.vd-1-es b{font:400 18px/1.35 var(--fsr);color:var(--v4-t1)}
.vd-1-es p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vd-1-es .v4-acts{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:10px}
/* 서재 펼친 화면 */
.vd-1-pil{position:absolute;left:0;top:74px;bottom:0;width:228px;border-right:1px solid var(--v4-ln);display:flex;flex-direction:column}
.vd-1-pil .vd-1-hero{margin:0 12px 12px;flex:1;display:flex;flex-direction:column}
.vd-1-pil .vd-1-r1{flex-direction:column;align-items:flex-start;gap:8px}
.vd-1-pil .vd-1-q>div{-webkit-line-clamp:4}
.vd-1-pil .vd-1-hero .v4-pill{margin-top:auto}
.vd-1-rc2{position:absolute;left:228px;right:0;top:74px;bottom:0;padding-top:8px}
.vd-1-grid{display:grid;grid-template-columns:repeat(3,87px);gap:16px 18px;padding:8px 16px 0}

/* ═════ 개요 ═════ */
.vd-1-osc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:12px 13px 84px}
.vd-1-ohd{display:flex;gap:12px;align-items:flex-start}
.vd-1-ocv{position:relative;flex:none;width:88px;margin-top:4px;border:1px solid var(--v4-ln);line-height:0;cursor:pointer}
.vd-1-ocv svg.art{display:block;width:100%;height:auto}
.vd-1-ocv.no{height:50px;background:var(--v4-row)}
.vd-1-ocv .pen{position:absolute;right:4px;bottom:4px;width:17px;height:17px;border-radius:50%;background:var(--v4-solid);border:1px solid var(--v4-ln2);display:grid;place-items:center;color:var(--v4-t2)}
.vd-1-ott{flex:1;min-width:0}
.vd-1-ott .t{display:flex;align-items:center;min-height:38px;font:400 20px/1.2 var(--fsr);color:var(--v4-t1);cursor:text}
.vd-1-ott .l{display:flex;align-items:center;min-height:38px;font-size:11.5px;line-height:1.4;color:var(--v4-t2);cursor:text}
.vd-1-ott .l.ph0 span{color:var(--v4-t3);border-bottom:1px solid var(--v4-ln2)}
.vd-1-find{position:relative;display:flex;align-items:center;gap:8px;min-height:42px;margin:12px 0 10px;padding:0 4px 0 12px;border:1px solid var(--vd1-fb);background:var(--v4-in);font-size:11.5px;color:var(--v4-t3);box-sizing:border-box;cursor:text}
.vd-1-find>svg{flex:none;color:var(--v4-t2)}
.vd-1-find.on{border-color:var(--vd1-fo);box-shadow:inset 0 0 0 1px var(--vd1-fo)}
.vd-1-find .q{color:var(--v4-t1)}
.vd-1-find .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-3px}
.vd-1-find .v4-x{margin-left:auto;color:var(--v4-t2)}
.vd-1-oct{padding:9px 10px 10px;margin-bottom:12px}
.vd-1-oct .k{font-size:10px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-1-oct .vd-1-q{margin:7px 0 9px}
.vd-1-oct .vd-1-q>div{-webkit-line-clamp:1}
.vd-1-oct.w{display:flex;align-items:center;gap:14px}
.vd-1-oct.w .bd{flex:1;min-width:0}
.vd-1-oct.w .vd-1-q{margin:7px 0 0}
.vd-1-oct.w .vd-1-q>div{-webkit-line-clamp:2}
.vd-1-oct.e .k{font:400 13px/1.4 var(--fsr);color:var(--v4-t1);margin:2px 0 10px}
/* 분류 목록 = 종이 한 장 + 머리카락 선(앱 CatRow + Hairline) */
.vd-1-cats{padding:0 10px}
.vd-1-cats .v4-row{background:none;border:0;border-bottom:1px solid var(--v4-ln);margin:0;padding:4px 2px;min-height:47px}
.vd-1-cats .v4-row:last-child{border-bottom:0}
.vd-1-cats .v4-row+.v4-row{margin-top:0}
.vd-1-cr{cursor:pointer}
.vd-1-cr .tx b{display:block;font-weight:500;font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-1-cr .tx i{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-1-cr .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vd-1-cr .end{color:var(--v4-t2)}
.vd-1-cr .ico{width:28px;height:28px;border:1px solid var(--v4-ln);box-sizing:border-box}
.vd-1-cr .ico .v4-slot{min-width:26px;min-height:26px;width:26px;height:26px;border:0}
.vd-1-cr .ico .v4-slot::before{width:10px;margin-left:-5px}.vd-1-cr .ico .v4-slot::after{height:10px;margin-top:-5px}
.vd-1-mono{width:28px;height:28px;flex:none;display:grid;place-items:center;border:1px solid var(--v4-ln2);font:400 13px/1 var(--fsr);color:var(--v4-t1);box-sizing:border-box}
.vd-1-mono.ch{width:22px}
.vd-1-gap{height:9px}
.vd-1-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:18px}
.vd-1-g2 .v4-row:nth-last-child(-n+2){border-bottom:0}
.vd-1-loading{padding:16px 4px;font-size:11px;color:var(--v4-t2)}
.vd-1-noh{padding-top:34px}
/* 프로젝트 패널(반대 색 띠) */
.pf.vd-1 .v4-pn.vd-1-pp{display:flex;flex-direction:column;width:240px;padding:30px 10px 8px}
.pf.vd-1 .v4-pn.vd-1-pp.perm{position:absolute;left:0;top:0;bottom:0;width:213px;z-index:4;padding-top:12px;box-shadow:none}
.vd-1-pp .nm{padding:0 6px;font:400 17px/1.3 var(--fsr);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vd-1-pp .vd-1-mk{margin:7px 6px 10px}
.vd-1-sq{display:flex;gap:6px;margin:0 3px 8px}
.vd-1-sq span{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln2);color:var(--v4-t2);cursor:pointer}
.vd-1-sq span.mk{color:var(--v4-gold)}
.vd-1-pp .vd-1-find{margin:0 3px 6px;min-height:38px;font-size:11px;background:var(--v4-in);border-color:var(--vd1-fb)}
.vd-1-pp .v4-row{min-height:46px}
.vd-1-ps{flex:1;min-height:0;overflow:hidden;margin-top:4px;border-top:1px solid var(--v4-ln);-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.vd-1-pl{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;padding:10px 10px 3px}
.vd-1-pd{display:flex;align-items:center;min-height:38px;padding:0 10px;font-size:11px;color:var(--v4-t2);cursor:pointer}
.vd-1-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vd-1-pd .t em{font-style:normal;font-weight:600;color:var(--v4-t1)}
.vd-1-pd .vd-1-dot{margin-left:7px}
.vd-1-pp .foot{flex:none;margin-top:4px}
/* 새 문서 시트 — 종류 캡슐 한 줄(앱 그대로) */
.vd-1-ns{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none;padding-bottom:14px}
.vd-1-ns::-webkit-scrollbar{display:none}
.vd-1-kinds{display:flex;margin-top:14px;position:relative;border:1px solid var(--vd1-fb);height:38px;box-sizing:border-box}
.vd-1-kd{flex:1 1 0;min-width:0;height:36px;color:var(--v4-t2);font:400 11px var(--fs);cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;position:relative}
.vd-1-kd+.vd-1-kd{border-left:1px solid var(--v4-ln)}
.vd-1-kd.mx{flex:1.4 1 0}
.vd-1-kd.on{color:var(--v4-t1);font-weight:600;box-shadow:inset 0 0 0 1px var(--v4-gold)}
.vd-1-km{position:absolute;right:0;top:42px;width:150px;z-index:7}
.vd-1-ns .v4-in{margin-top:16px}
.vd-1-ns .v4-in+.v4-in{margin-top:16px}
.vd-1-ns .v4-in .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-1-ns .v4-in .lb{background:var(--v4-pn)}
.vd-1-dd{flex:none;color:var(--v4-t2);margin-right:-4px}
.vd-1-help{font-size:9.5px;color:var(--v4-t3);line-height:1.45;margin-top:5px}
.vd-1-yr{display:flex;gap:8px;align-items:center;margin-top:16px}
.vd-1-yr .v4-in{flex:1;margin:0!important}
.vd-1-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:11.5px;color:var(--v4-t1)}
.vd-1-ck i{width:15px;height:15px;border:1px solid var(--v4-ln2);display:grid;place-items:center;font-style:normal;font-size:10px;color:#FCFCFC;box-sizing:border-box;border-color:var(--vd1-fb)}
.ph.dk .vd-1-ck i{color:#111}
.vd-1-ck.on i{background:var(--v4-gold);border-color:var(--v4-gold)}
/* 펼친 화면(개요) */
.vd-1-wc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.vd-1-wc .vd-1-osc{top:74px;padding:12px 21px 80px}
.vd-1-wc .vd-1-ocv{width:146px}
.vd-1-wc .vd-1-ott .t{font-size:22px}
""".replace("%NIGHT%", NIGHT)


# ═══════════════════════════ 공통 ═══════════════════════════
def fig(body, dark=False, cls="", label="", sub="", tag=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vd-1{' ' + cls if cls else ''}", label=label, sub=sub, tag=tag)


def wfig(body, dark=False, cls="", label="", sub="", w=640, h=540):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h)
    return f.replace('class="pf wide"', f'class="pf wide v4 v4g-ink vd-1{" " + cls if cls else ""}"', 1)


def btns(*items):
    return '<div class="vd-1-btns">' + "".join(items) + "</div>"


RPL = '<button type="button" data-vd1r>움직임 다시 보기</button>'


def rpl(f):
    return f.replace("</figcaption>", btns(RPL) + "</figcaption>", 1)


def bar(title, small="", lead="menu", right=(), tail="", lead_attrs="", title_cls="", lead_label="사이드 패널 열기"):
    """위 막대 = 상태 막대까지 덮는 전체 폭 남청 띠. right = [(아이콘, 라벨)]."""
    if lead == "x":
        ld = f'<span class="ld vd-1-p" role="button" tabindex="0" aria-label="닫기" {lead_attrs}>{needle_x(18)}</span>'
    elif lead:
        ld = f'<span class="ld vd-1-p" role="button" tabindex="0" aria-label="{lead_label}" {lead_attrs}>{ic(lead, 18, 1.5)}</span>'
    else:
        ld = ""
    sm = f"<small>{small}</small>" if small else ""
    rt = "".join(f'<span class="ib vd-1-p" role="button" tabindex="0" aria-label="{lab}">{ic(r, 18, 1.5)}</span>' for r, lab in right)
    tc = f' class="{title_cls}"' if title_cls else ""
    return f'<div class="v4-top vd-1-bar">{ld}<span class="tt">{sm}<b{tc}>{title}</b></span>{rt}{tail}</div>'


def menu_panel(rows_html, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn vd-1-mn {cls}"{st}>{rows_html}</div>'


def dim(cls="", attrs=""):
    return f'<div class="v4-dim {cls}" {attrs}></div>'


def head(title, action="", cls="", attrs=""):
    """구역 머리 — 세리프 제목 + 오른쪽으로 그어진 괘선(vd.rule) + 오른쪽 글 단추."""
    return f'<div class="vd-1-hd {cls}"><h4>{title}</h4><i class="rl"></i>{action}</div>'


def dialog(title, body, cancel="취소", ok="삭제", cls="vd-1-in"):
    return (f'<div class="v4-pn v4-dlg vd-1-dlg {cls}" role="dialog" aria-modal="true"><div class="vd-1-dh"><span>{title}</span></div>'
            f'<p class="d">{body}</p><div class="v4-acts">{pill(cancel, attrs="data-vd1=cancel")}{pill(ok, "dg", attrs="data-vd1=ok")}</div></div>')


def main_panel(cur="서재", perm=False, counts=("진행 중 5", "4"), cls="vd-1-in"):
    """앱 사이드 패널(서재 패널) — 반대 색 띠. Civilight → 사무소 · 서재 · 즐겨찾기 · 조사 수첩 → 구분선 → 기밀 서고 → (빈 칸) → 웹에 연결 · 설정."""
    def r(t, i, end=""):
        return row(t, icon=i, end=end, cls="v4-cur" if t == cur else "")
    inner = '<span class="vd-1-wm">Civilight</span><span class="vd-1-mk"></span>'
    inner += (r("사무소", "hour") + r("서재", "book", counts[0]) + r("즐겨찾기", "vd-1-staro", counts[1]) + r("조사 수첩", "vd-1-books")
              + "<hr>" + r("기밀 서고", "lock") + '<span class="vd-1-sp"></span>' + r("웹에 연결", "vd-1-qr") + r("설정", "set"))
    if perm:
        return f'<div class="vd-1-mp vd-1-bp">{inner}</div>'
    return f'<div class="v4-pn vd-1-drw vd-1-bp {cls}">{inner}</div>'


# ═══════════════════════════ 사무소 ═══════════════════════════
PROJ = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:41", "palace", 3, 12, "#8FB2F2"),
        ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 23:12", "archive", 2, 9, "#C2AE98"),
        ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#BDB6CF"),
        ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "11월 30일", "lab", 1, 7, "#8F72E6")]
N = len(PROJ)
RECENT_CH = [("2장 · 연회 다음 날", "3장 · 동쪽 회랑", "1장 · 연회"), ("2장 · 감찰관의 장부", "1장 · 미결 서랍"),
             ("1장 · 회랑",), ("1장 · 녹는점",)]


def stage(lit=1, k=0, static=False, wide_=False):
    """앱 효과 원본 무대(data-bgc 없음 = 효과 본래 바탕 · 본래 빛 세기)."""
    hue = HUES[k] if lit else "1,1,1,0"
    cls = "lqst hm6 fb" + (" hmb" if static else "")
    ex = ' data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6"' if wide_ else ""
    bud = 230000 if wide_ else (60000 if static else 160000)
    pon = static and not lit
    pst = ' style="opacity:1;transform:none"' if pon else ""
    return (f'<div class="{cls}" data-bud="{bud}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga"{ex}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus{" on" if pon else ""}" data-vd1="new" aria-label="새 프로젝트"{pst}>{ic("plus", 22, 1.6)}</button></div>')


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
    prev = f'<button type="button" class="vd-1-rd vd-1-p{" off" if k == 0 else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("vd-1-l", 18, 1.6)}</button>'
    nxt = f'<button type="button" class="vd-1-rd vd-1-p{" off" if k >= N else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button>'
    opn = pill("열기", "pr", icon="book", cls="vd-1-open", attrs='data-vd1="open"')
    new = pill("새 프로젝트", "pr", icon="plus", cls="vd-1-newb", attrs='data-vd1="new"')
    if live:
        mid = opn + new.replace('class="v4-pill', 'class="vd-1-hide v4-pill', 1)
    else:
        mid = opn if k < N else new
    return f'<div class="vd-1-ctl">{prev}{mid}{nxt}</div>'


def top_icons():
    return (f'<div class="vd-1-tp"><span class="vd-1-ib vd-1-p" role="button" tabindex="0" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</span>'
            f'<span class="vd-1-ib vd-1-p" role="button" tabindex="0" aria-label="서재">{ic("book", 19, 1.5)}</span></div>')


def home_ui(k=0, live=False, empty_=False, icons=True):
    tp = top_icons() if icons else ""
    if empty_:
        bt = ('<div class="vd-1-bt"><div class="vd-1-emp"><b>사무소가 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div>'
              + pill("서재로", "pr", icon="book") + "</div>")
    else:
        texts = "".join(hmt(i, show=(i == k)) for i in range(N + 1)) if live else hmt(k, True)
        bt = f'<div class="vd-1-bt"><div class="hmts">{texts}</div>{ctl(k, live)}{dots(None if live else k)}</div>'
    return f'<div class="vd-1-ui">{tp}{bt}</div>'


def home_in(k=0, live=False, static=True, lit=1):
    """「무대 안」 배치 — 띠(테마) · 먹 무대(아래 글 포함) · 시스템 막대 높이의 테마 바탕."""
    return (bar("사무소", right=[("book", "서재")])
            + '<div class="vd-1-stg">' + sw(stage(lit, min(k, N - 1) if lit else N, static=static)) + home_ui(k, live=live, icons=False) + "</div>"
            + '<div class="vd-1-nvs"><i></i></div>')


def home_full(k=0, static=True, lit=1, empty_=False):
    """전체 화면 배치(앱 기본) — 무대가 화면 끝까지, 시스템 막대 투명."""
    return (sw(stage(lit, k if lit else N, static=static)) + home_ui(k, empty_=empty_)
            + '<div class="vd-1-nvs fs"><i></i></div>')


def new_sheet(hidden=False, typed=""):
    h = " vd-1-hide" if hidden else ""
    f1 = (f'<div class="v4-in on"><span class="lb">제목</span>{typed}<span class="cur"></span></div>' if typed else
          '<div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>')
    return (f'<div class="v4-dim vd-1-shd vd-1-in{h}" data-vd1="cancel"></div>'
            f'<div class="v4-pn v4-sheet vd-1-sh vd-1-in{h}"><span class="hdl"></span><h4 class="vd-1-st">새 프로젝트</h4>'
            + f'<div class="vd-1-fl">{f1}<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
            + '<div class="v4-acts half">' + pill("취소", attrs='data-vd1="cancel"') + pill("만들기", "pr", attrs='data-vd1="cancel"') + "</div></div>")


def arrange(hidden=False, open_row=None, removed=None):
    """사무소 정리 — 테마 바탕 + 띠(✕ · 「즐겨찾기 N개」 / 「사무소 정리」 · 완료). removed = 뺀 줄(알림이 떠 있는 정지 화면)."""
    n = N - (1 if removed is not None else 0)
    done = pill("완료", "pr", attrs='data-vd1="done"')
    tb = bar("사무소 정리", small=f'<span class="vd-1-cnt2">즐겨찾기 {n}개</span>', lead="x", lead_attrs='data-vd1="done"', tail=done)
    rows = ""
    for i, t in enumerate(PROJ):
        if i == removed:
            continue
        rows += (f'<div class="v4-row vd-1-arow" data-i="{i}"><span class="vd-1-gr">{ic("drag", 18, 1.5)}</span>'
                 f'<span class="vd-1-mcv">{art(t[3], 30, 41)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<span class="vd-1-mo2 vd-1-p" role="button" tabindex="0" data-amo aria-label="메뉴">{ic("v4_more", 17, 1.6)}</span></div>')
    tail = '<div class="vd-1-tail"><span class="v4-slot"></span>새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = menu_panel("", cls="vd-1-amn", style="right:14px")
    ts = toast("사무소에서 뺐어요", action="되돌리기", cls="vd-1-ats" + (" on vd-1-in" if removed is not None else ""), style="bottom:28px")
    h = " vd-1-hide" if hidden else ""
    op = f' data-open="{open_row}"' if open_row is not None else ""
    return (f'<div class="vd-1-ar vd-1-live{h}"{op}>{tb}<div class="bd"><div class="vd-1-hint">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
            f'<div class="vd-1-list">{rows}</div>{tail}</div>{mn}{ts}</div>')


def hph(f, start=0, cls="vd-1-hph"):
    """home.js가 넘기기를 맡는 휴대폰 — .ph에 hm · data-hmp."""
    return f.replace('class="ph ', f'data-hmp="fb" data-start="{start}" data-face="0" class="ph hm {cls} ', 1)


def home_live():
    trA = home_in(0, live=True, static=False)
    trB = '<div class="v4-v v4-s">' + ov_inner() + "</div>"
    body = ('<div class="v4-v v4-s">'
            f'<div class="lqt tr-hmopen vd-1-lqt" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{trB}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            + new_sheet(hidden=True) + arrange(hidden=True) + "</div>")
    f = fig(body, cls="vd-1-h",
            label="① 밝게 · 「무대 안」 배치 — 기본 (눌러 보기 · 앱 무대 원본)",
            sub="밝은 테마에서 테마를 따르는 곳은 위 막대와 맨 아래 시스템 막대 높이(24dp = 19px)뿐이다(Home.kt 489–509). 위 막대 = 상태 막대까지 덮는 남청 띠 「사무소」(≡ · 서재), 그 아래는 앱 그대로 먹 무대 — 이름 · 소개 · 날짜 · ‹ 열기 › · 점 줄도 무대 안(StageInk 색). "
                "좌우로 끌거나 ‹ › 로 넘기기, 끝 칸 「+」 · 「새 프로젝트」 → 종이 시트(앱 덮개 검정 .32), 무대를 길게 = 사무소 정리(아이보리 바탕 + 띠), 「열기」 = 녹는 전환으로 개요(앱 효과 그대로). "
                "기본 배치(전체 화면)는 테마와 무관하게 ⑤ · ⑥처럼 무대가 화면 끝까지다.")
    f = f.replace("</figcaption>", btns('<button type="button" data-vd1b="back">개요에서 돌아가기(거꾸로)</button>',
                                        '<button type="button" data-lq2="slow:1" aria-pressed="false">3배 천천히</button>') + "</figcaption>", 1)
    return hph(f)


def home_sheet():
    body = '<div class="v4-v v4-s">' + home_in(N, static=True, lit=0) + new_sheet(typed="회색 탑의 겨울") + "</div>"
    return fig(body, cls="vd-1-h", label="② 밝게 · 끝 칸 「+」 → 「새 프로젝트」 시트",
               sub="종이 시트 #FCFCFC + 위 1px 테 + 옅은 위 그림자. 제목은 띠 없이 세리프 17px 먹 글(남청은 위 막대 · 확인 창 · 지금 항목에만). 입력 중인 칸 = 앱 보라 테 #4B3AA6 + 라벨 보라(앱 accentTextFieldColors), 빈 칸 테 #7a7a7a. "
                   "덮개는 앱 값 그대로 검정 .32(Backdrop.kt) — 무대 위도 다른 화면과 같은 값. 오름 300ms 강조 감속 / 내림 200ms 강조 가속. 글은 앱 그대로(Library.kt 485–523).")


def home_menu():
    body = '<div class="v4-v v4-s">' + arrange(open_row=0) + "</div>"
    return fig(body, cls="vd-1-h", label="③ 밝게 · 사무소 정리 — ⋮ 메뉴 (눌러 보기)",
               sub="길게 누르면 열린다. 앱처럼 테마 바탕(아이보리) + 위 막대 띠: 바늘 ✕ · 2단 머리(앱 부제 「즐겨찾기 4개」를 위 줄로) · 아이보리 「완료」(띠 위라 아이보리). "
                   "줄 57px(72dp) = 종이 + 1px 테 · 끌기 손잡이 · 표지 · 세리프 제목 · 소개 · 날짜 · ⋮. ⋮ → 종이 판 메뉴(줄 38px = 48dp, 첫 줄 「앞으로 옮기기」 꺼짐 .38). 맨 끝 칸 = 빈 칸 문법.")


def home_toast():
    body = '<div class="v4-v v4-s">' + arrange(removed=3) + "</div>"
    return rpl(fig(body, cls="vd-1-h", label="④ 밝게 · 「즐겨찾기에서 빼기」 → 알림 (사무소에는 확인 창이 없다)",
                   sub="사무소는 지우는 동작이 없어 확인 창이 없다(Home.kt · HomeArrange.kt — 빼기는 되돌릴 수 있는 알림). 그래서 이 자리는 알림 「사무소에서 뺐어요 · 되돌리기」. "
                       "알림 = 앱 스낵바처럼 반대 색 띠(밝게 = 먹 #202020 + 흰 글) + 괘선 사이(위 · 아래 1px 선 + 가운데 마름모). 괘선이 왼쪽부터 300ms로 그어지고, 4초 뒤 사라진다. 「되돌리기」 38px."))


def home_empty():
    body = '<div class="v4-v v4-s">' + home_full(0, static=True, lit=0, empty_=True) + "</div>"
    return fig(body, cls="vd-1-h vd-1-full", label="⑤ 밝게 · 빈 사무소 — 기본 배치(전체 화면)",
               sub="기본 배치는 밝게에서도 무대가 화면 끝까지라 띠가 없다(Home.kt 302 · 469 — 어둡게와 똑같이 보인다). 무대 가운데 「+」(앱 둥근 유리 64dp), 아래 세리프 「사무소가 비어 있어요」 18px + 안내 + 아이보리 「서재로」. "
                   "‹ › · 점 줄은 없다(앱 그대로). 시스템 막대는 투명 · 밝은 손잡이.")


def home_dark():
    body = '<div class="v4-v v4-s">' + home_in(1, static=True) + "</div>"
    return fig(body, dark=True, cls="vd-1-h", label="⑥ 어둡게(반전판) · 「무대 안」 배치",
               sub="①과 같은 배치를 어둡게: 띠 #1E2640 · 아래 시스템 막대 높이는 #111111(무대와 이어짐). 밝게와 달리 띠 · 무대 · 아래가 한 덩어리로 어둡다. "
                   "무대 위 부품(아이보리 알약 · 1px 고리 ‹ › · StageInk 글)은 테마와 무관해 ①과 같다.")


def home_wide():
    sums = ""
    for k in range(N + 1):
        if k < N:
            n, intro, d, _cv, ch, wk, _c = PROJ[k]
            rc = "".join(f'<div class="vd-1-rc">{ic("pen", 13, 1.5)}<span>{c}</span></div>' for c in RECENT_CH[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><b>{n}</b>'
                     + f'<span class="i">{intro}</span><small>{d} · 원고 {ch}장 · 위키 {wk}</small>'
                     + f'<div class="vd-1-sl">최근에 쓴 곳</div>{rc}' + pill("열기", "pr", icon="book") + "</div>")
        else:
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="true"><b>새 프로젝트</b>'
                     + '<span class="i">여기서 새 프로젝트를 시작해요</span><small>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</small>'
                     + pill("새 프로젝트", "pr", icon="plus") + "</div>")
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i style="background:{PROJ[k][6]}"></i>{PROJ[k][0]}</button>' for k in range(N))
    summ = (f'<div class="vd-1-sum"><span class="vd-1-ib vd-1-lib" style="color:#A9A59D">{ic("book", 18, 1.5)}</span>'
            f'<div class="hmsums">{sums}</div><div class="vd-1-sl">프로젝트 바로 가기</div><div class="hmjs">{jump}</div></div>')
    area = (f'<div class="vd-1-warea"><button type="button" class="vd-1-rd off" data-hm="prev" aria-label="이전 프로젝트">{ic("vd-1-l", 18, 1.6)}</button>'
            f'{dots()}<button type="button" class="vd-1-rd" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button></div>')
    body = ('<div class="v4-v v4-s vd-1-w">' + sw(stage(1, 0, wide_=True), style="left:213px")
            + main_panel("사무소", perm=True) + summ + area + "</div>")
    f = wfig(body, cls="vd-1-h", label="⑦ 밝게 · 펼친 화면(폴드8 안쪽) — 패널 · 무대 · 옆 요약 (눌러 보기)",
             sub="앱 그대로 왼쪽 패널은 늘 보이고, 앱 패널은 「반대 색 띠」라 밝게에서 먹 띠 #202020(지금 「사무소」 = 남청 면 #283152 + 왼쪽 3dp #8FB2F2). 무대는 패널 오른쪽 끝까지 먹, 그 위 요약 판도 무대 색(StageInk.panel .86 + 1px 선). "
                 "그래서 펼친 사무소는 밝게에서도 화면 전체가 어둡다 — 아이보리는 한 곳도 없다(검토 표). 요약 판: 세리프 제목 · 소개 · 날짜 · 원고 N장 · 위키 N · 「최근에 쓴 곳」 38px · 아이보리 「열기」 · 「프로젝트 바로 가기」(지금 = 왼쪽 3dp 남청, 점 = 앱 표지 빛 색).")
    return f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph hm vd-1-hph ', 1)


HOME_JS = r"""<script>
document.addEventListener('DOMContentLoaded',()=>{
  const MAP={'유리등 항로':'은빛 궁전의 밤','소금 공국 연대기':'왕립 감찰원 기록','잿빛 정원의 아이들':'동쪽 회랑의 편지','등대지기 노트':'실버리움 연구 노트'};
  const fix=s=>{let o=s||'';for(const k in MAP)o=o.split(k).join(MAP[k]);return o;};
  const rmOn=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay=el=>{if(!el)return;el.classList.remove('vd-1-in','vd-1-out','vd-1-hide');void el.offsetWidth;el.classList.add('vd-1-in');};
  const away=(el,ms)=>{if(!el||el.classList.contains('vd-1-hide'))return;el.classList.remove('vd-1-in');el.classList.add('vd-1-out');
    setTimeout(()=>{el.classList.add('vd-1-hide');el.classList.remove('vd-1-out');},rmOn()?150:ms);};
  const P=__PROJ__, N=P.length;
  // 「열기」 녹는 전환 — 묶음의 data-lq2 「tr:hmopen」은 같은 이름의 다른 보기까지 함께 돌리므로, 내 보기에만 진행을 건다
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const slow=()=>document.querySelector('[data-lq2="slow:1"][aria-pressed="true"]')?3:1;
  const melt=(ph,back)=>{const l=L(),cv=ph.querySelector('.vd-1-lqt canvas.lqo'),v=l&&cv?l.views.find(x=>x.el===cv):null;if(!v)return;
    const at=v.t||0;if(back&&at<.5)return;if(!back&&at>.5)return;v.freeze=null;
    if(rmOn()){const h=ph.querySelector('.vd-1-lqt');h.style.transition='opacity 150ms linear';h.style.opacity='0';
      setTimeout(()=>{v.an={m:{t0:-1e9,dur:1,rev:!!back}};v.dirty=true;l.freeze('.vd-1-nil',null);h.style.opacity='1';},150);return;}
    const d=(back?1500:1800)*slow();v.an={m:{t0:performance.now(),dur:d,rev:!!back}};v.dirty=true;l.freeze('.vd-1-nil',null);
    setTimeout(()=>{v.dirty=true;l.freeze('.vd-1-nil',null);},d+60);};
  document.querySelectorAll('[data-vd1b=back]').forEach(b=>b.addEventListener('click',()=>{const ph=b.closest('figure').querySelector('.ph');if(ph)melt(ph,true);}));
  document.querySelectorAll('.ph.vd-1-hph').forEach(ph=>{
    const sw=ph.querySelector('.hmsw');
    const tidy=()=>{if(sw){const a=sw.getAttribute('aria-label'),b=fix(a);if(a!==b)sw.setAttribute('aria-label',b);}
      const lv=ph.querySelector('.hmlive');if(lv){const t=fix(lv.textContent);if(t!==lv.textContent)lv.textContent=t;}};
    if(sw)new MutationObserver(tidy).observe(sw,{attributes:true,attributeFilter:['aria-label']});
    const lv=ph.querySelector('.hmlive');if(lv)new MutationObserver(tidy).observe(lv,{childList:true,characterData:true,subtree:true});tidy();
    const cur=()=>{const t=ph.querySelector('.hmt[aria-hidden="false"],.hmsum[aria-hidden="false"]');return t?+t.dataset.k:0;};
    let last=-1;
    const sync=()=>{const k=cur();if(k===last)return;last=k;
      ph.querySelectorAll('[data-hm=prev]').forEach(b=>b.classList.toggle('off',k===0));
      ph.querySelectorAll('[data-hm=next]').forEach(b=>b.classList.toggle('off',k>=N));
      ph.querySelectorAll('.vd-1-open').forEach(b=>b.classList.toggle('vd-1-hide',k>=N));
      ph.querySelectorAll('.vd-1-newb').forEach(b=>b.classList.toggle('vd-1-hide',k<N));};
    ph.querySelectorAll('.hmt,.hmsum').forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));
    sync();
    const sh=ph.querySelector('.vd-1-sh'),shd=ph.querySelector('.vd-1-shd'),ar=ph.querySelector('.vd-1-ar');
    const sheet=on=>{if(!sh)return;if(on){replay(shd);replay(sh);}else{away(sh,200);away(shd,200);}};
    const open=()=>{const k=cur();if(k>=N){sheet(true);return;}
      ph.querySelectorAll('.vd-1-ovn').forEach(x=>x.textContent=P[k][0]);ph.querySelectorAll('.vd-1-ovi').forEach(x=>x.textContent=P[k][1]);melt(ph,false);};
    ph.addEventListener('click',e=>{const b=e.target.closest('[data-vd1]');if(!b)return;const a=b.dataset.vd1;
      if(a==='new')sheet(true);
      else if(a==='cancel')sheet(false);
      else if(a==='done'&&ar&&ph.querySelector('.lqt'))ar.classList.add('vd-1-hide');
      else if(a==='open')open();});
    // Enter = 열기(끝 칸이면 새 프로젝트 시트) — 묶음 home.js의 안내 알림 대신 이 화면의 동작으로
    if(sw)ph.addEventListener('keydown',e=>{if(e.key!=='Enter'||e.target!==sw)return;e.preventDefault();e.stopPropagation();open();},true);
    // 길게 누르기(500ms, 8px 안) = 사무소 정리
    if(sw&&ar){let lp=null,x0=0,y0=0;
      sw.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;x0=e.clientX;y0=e.clientY;clearTimeout(lp);
        lp=setTimeout(()=>{lp=null;ar.classList.remove('vd-1-hide');},500);});
      sw.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-x0,e.clientY-y0)>8){clearTimeout(lp);lp=null;}});
      ['pointerup','pointercancel'].forEach(t=>sw.addEventListener(t,()=>{clearTimeout(lp);lp=null;}));}
  });
  // 캡션 「움직임 다시 보기」
  document.querySelectorAll('[data-vd1r]').forEach(b=>b.addEventListener('click',()=>b.closest('figure').querySelectorAll('.vd-1-in').forEach(replay)));
  // 사무소 정리 — ⋮ 메뉴 · 옮기기 · 빼기 + 되돌리기
  const MI=__MI__;
  document.querySelectorAll('.vd-1-ar').forEach(ar=>{
    const list=ar.querySelector('.vd-1-list'),mn=ar.querySelector('.vd-1-amn'),ts=ar.querySelector('.vd-1-ats'),cnt=ar.querySelector('.vd-1-cnt2');
    let open=null,undo=null,tt=null;
    const rows=()=>[...list.querySelectorAll('.vd-1-arow')];
    const li=(a,t,i,off)=>`<div class="v4-row${off?' off':''}" data-act="${a}"><span class="ico">${MI[i]}</span><span class="tx">${t}</span></div>`;
    const close=()=>{mn.classList.remove('on');open=null;};
    const show=r=>{const rs=rows(),i=rs.indexOf(r);open=r;
      mn.innerHTML=li('up','앞으로 옮기기','up',i===0)+li('dn','뒤로 옮기기','dn',i===rs.length-1)+li('lib','서재에서 보기','book')+'<hr>'+li('rm','즐겨찾기에서 빼기','star');
      mn.classList.add('on');replay(mn);
      const k=ar.getBoundingClientRect().width/ar.offsetWidth,rr=r.getBoundingClientRect(),a=ar.getBoundingClientRect();
      let top=(rr.bottom-a.top)/k-6;const h=mn.offsetHeight;if(top+h>ar.offsetHeight-8)top=(rr.top-a.top)/k-h+6;mn.style.top=top+'px';};
    const count=()=>{if(cnt)cnt.textContent=`즐겨찾기 ${rows().length}개`;};
    const say=()=>{ts.classList.add('on');replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},4000);};
    ar.addEventListener('click',e=>{
      const m=e.target.closest('[data-amo]'),a=e.target.closest('[data-act]'),u=e.target.closest('.vd-1-ats .v4-pill');
      if(a&&open){const r=open,v=a.dataset.act;close();
        if(v==='up'&&r.previousElementSibling)list.insertBefore(r,r.previousElementSibling);
        if(v==='dn'&&r.nextElementSibling)list.insertBefore(r.nextElementSibling,r);
        if(v==='rm'){undo={r,next:r.nextElementSibling};r.remove();count();say();}
        return;}
      if(m){show(m.closest('.vd-1-arow'));return;}
      if(mn.classList.contains('on')){close();return;}
      if(u){if(undo){list.insertBefore(undo.r,undo.next);undo=null;count();}ts.classList.remove('on');}
    });
    if(ar.dataset.open!=null)requestAnimationFrame(()=>show(rows()[+ar.dataset.open]));
  });
});
</script>"""
HOME_JS = (HOME_JS.replace("__PROJ__", json.dumps([[p[0], p[1]] for p in PROJ], ensure_ascii=False))
           .replace("__MI__", json.dumps({"up": ic("vd-1-up", 17, 1.5), "dn": ic("vd-1-dn", 17, 1.5), "book": ic("book", 17, 1.5),
                                          "star": ic("vd-1-staro", 17, 1.5)}, ensure_ascii=False)))

HOME_REF = [
    ("무대", "앱 효과 원본(실시간 유리 모래시계 · 넘기면 빛 색 · 끝 칸 빛 꺼짐 · 녹는 「열기」), 바탕은 효과 본래 먹 — 밝게에서도", "—(앱 그대로)", "StageInk · 무대가 늘 먹(Home.kt 155–170) · 넘기기 320ms · ‹ › 420ms · 열기 1800ms"),
    ("위 막대(「무대 안」)", "상태 막대까지 덮는 전체 폭 남청 띠 #283152 · 「사무소」 #EEEEEE 세리프 · ≡ · 서재", "아이보리 종이 + 짙은 머리 띠: 뽑기 기록 창 · 확률 창 · 상점 카드 · 신문 — 4", "CvTopBar 제목 · ≡ · 서재 아이콘(Home.kt 491–497)"),
    ("아래(「무대 안」)", "이름 · 소개 · 날짜 · ‹ 열기 › · 점 줄은 무대 안(StageInk 색), 그 밑 19px(24dp)만 아이보리", "—", "HomeBottom이 무대 Box 안 · 시스템 막대 높이 Spacer(Home.kt 498–508)"),
    ("전체 화면(기본)", "띠 없음 — 무대가 화면 끝까지, 시스템 막대 투명 · 밝은 손잡이", "—", "≡ · 서재 아이콘만(Home.kt 469–486)"),
    ("‹ › · 열기 · +", "1px 고리 38px · 아이보리 육각 알약 38px · 앱 둥근 유리 「+」 50px", "육각 알약: 뽑기 · 관찰 · 의뢰 · 확인 창 · 가상 실험 — 5", "RoundIcon · StageButton · PlusOnStage 자리 · 꺼짐 조건"),
    ("새 프로젝트 시트", "종이 #FCFCFC + 위 1px 테 · 세리프 제목(띠 없음) · 입력 칸 보라 포커스 · 종이 | 먹 알약", "고른 것 테 — 5+ · 읽는 종이 — 4", "제목 · 한 줄 소개 · 취소 | 만들기(NewProjectSheet)"),
    ("사무소 정리", "아이보리 바탕 + 띠(✕ · 2단 머리 · 아이보리 「완료」) · 종이 줄 57px · 종이 메뉴 38px", "2단 머리 — 5 · 바늘 ✕ — 3+ · 행 — 3", "글 · 메뉴 넷 · 꺼짐 조건(HomeArrange.kt 155–199, 344–348)"),
    ("알림", "반대 색 띠(먹) + 괘선 사이 + 「되돌리기」", "괘선 사이 알림: 토스트 · Connecting · 관찰 · 사고 공간 — 4", "「사무소에서 뺐어요 · 되돌리기」 스낵바(HomeArrange.kt 141–145)"),
    ("펼친 화면", "패널 = 앱 반대 색 띠(밝게 먹) · 무대 · 요약 판(무대 색), 지금 = 왼쪽 3dp 남청", "지금 항목 남청 — 4", "패널 늘 보임 · 요약 판 구성(Home.kt 752–)"),
]

HOME_SPEC = [
    ("위 막대 띠", "높이 74px = 상태 24dp + 64dp · #283152(어둡게 #1E2640) · 제목 세리프 15.5px #EEEEEE · 아이콘 18px · 칸 38px", "포커스 2px 테두리 · 눌림 0.97배", "—"),
    ("아래 시스템 높이", "19px(24dp) · 밝게 #F4F1EA + 손잡이 72×3 / 어둡게 #111111", "—", "—"),
    ("‹ ›", "38px 원 · 속 rgba(255,255,255,.12) · 1px 선 .35 · 간격 11px(14dp)", "꺼짐 .35 · 눌림 0.97배", "vd.press 90 → 150ms (0.2, 0, 0, 1)"),
    ("「열기」 알약", "38px · 양 끝 11px 뾰족 · 마름모 점 4px · 세리프 12.5px 500 · 무대 위는 테마와 무관하게 아이보리", "눌림 0.97배", "vd.press"),
    ("시트", "#FCFCFC · 위 1px rgba(0,0,0,.12) · 그림자 0 −4 16 .07 · 안쪽 8 · 16 · 16px · 제목 17px · 칸 42px 사이 13px · 칸 테 #7a7a7a", "입력 중 = 보라 테 #4B3AA6(어둡게 #C4B8F4) · 라벨 9px", "오름 300ms (0.05, 0.7, 0.1, 1) · 내림 200ms (0.3, 0, 0.8, 0.15) · 덮개 검정 .32 200ms / 150ms"),
    ("정리 줄 · 메뉴", "줄 57px(72dp) · 손잡이 38×46 · 표지 32×43 · 메뉴 폭 176px 줄 38px", "꺼진 줄 .38", "메뉴 150ms 4px 내려오며"),
    ("알림", "#202020 띠 · 글 #FCFCFC 11.5px · 괘선 1px .34 + 마름모 5px · 「되돌리기」 38px", "—", "오름 6px 200ms + 괘선 300ms 표준 · 4초 뒤 사라짐"),
    ("동작 줄이기", "시트 · 메뉴 · 알림 = 투명도 150ms, 괘선 = 그리지 않고 바로, 녹는 전환 = 150ms 교차 페이드", "—", "body.rm · prefers-reduced-motion"),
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
    return f'<span class="vd-1-cv">{art(kind, w, h)}</span>'


def book(b, w=CW, h=CH_, writing=False):
    st = f'<span class="vd-1-stf">{ic("vd-1-starf", 10, 1.2)}</span>' if b["fav"] else ""
    wr = '<span class="vd-1-dot" style="display:inline-block;margin-left:4px;vertical-align:-1px"></span>' if writing else ""
    return (f'<div class="vd-1-bk vd-1-p" data-id="{b["id"]}" style="width:{w + 2}px">{cover(b["k"], w, h)}'
            f'<span class="vd-1-cp"><span class="vd-1-tl">{st}{b["t"]}{wr}</span><i>{b["d"]}</i>'
            f'<span class="vd-1-mo" data-mo role="button" tabindex="0" aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></span></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def lib_hero(pillar=False):
    cvw = 96 if pillar else 68
    q = ('<div class="vd-1-q"><div><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>')
    return (f'<div class="vd-1-hero vd-1-paper" data-hero><div class="vd-1-r1">{cover("palace", cvw, int(cvw * 4 / 3))}'
            '<div class="vd-1-inf"><span class="vd-1-lb">이어 쓰기</span><span class="vd-1-t">은빛 궁전의 밤</span>'
            '<span class="vd-1-ch"><span class="vd-1-dot"></span>2장 · 연회 다음 날</span>'
            '<span class="vd-1-me">오늘 9:41 · 원고 3장 · 위키 12</span></div></div>'
            + q + pill("이어 쓰기", "pr", icon="quill", cls="wd") + "</div>")


def lib_head(tab=0, active=5, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return head(t, f'<span class="vd-1-ac vd-1-p" role="button" tabindex="0" data-tab>{a}{ic("chevr", 13, 1.6)}</span>', cls="vd-1-lhd")


def lib_top(right=True):
    return bar("서재", small="CIVILIGHT", right=[("vd-1-fopen", "파일 열기")] if right else (), lead_label="서재 패널 열기")


def lib_counts(a=5, r=1):
    return f'<div class="vd-1-cnt">진행 중 {num(a)}보관 {num(r)}</div>'


def library_body(tab=0, extra=""):
    return ('<div class="v4-v v4-s">' + lib_top() + '<div class="vd-1-lsc">' + lib_counts()
            + lib_hero() + lib_head(tab) + f'<div class="vd-1-shelf">{shelf_books(tab)}</div></div>'
            + pill("새 프로젝트", "pr", icon="plus", cls="vd-1-fab", attrs='data-vd1="newp"') + extra + "</div>")


def lib_menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(row("즐겨찾기 해제" if fav else "즐겨찾기에 추가", icon=("vd-1-starf" if fav else "vd-1-staro"), attrs='data-act="fav"'))
    rows.append(row("이름 · 소개 수정", icon="vd-1-edit", attrs='data-act="ren"'))
    rows.append(row("파일로 내보내기", icon="vd-1-export", attrs='data-act="exp"'))
    if not archived:
        rows.append(row("보관", icon="vd-1-arch", attrs='data-act="arc"'))
    else:
        rows.append(row("되돌리기", icon="vd-1-unarch", attrs='data-act="res"'))
        rows.append(row("삭제", icon="vd-1-del", cls="dg", attrs='data-act="del"'))
    return "".join(rows)


def lib_sheet_html(hidden=False, typed="은빛"):
    h = " vd-1-hide" if hidden else ""
    f1 = (f'<div class="v4-in on"><span class="lb">제목</span>{typed}<span class="cur"></span></div>' if typed else
          '<div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>')
    return (f'<div class="v4-dim vd-1-lshd vd-1-in{h}" data-vd1="cancel"></div>'
            f'<div class="v4-pn v4-sheet vd-1-lsh vd-1-in{h}"><span class="hdl"></span><h4 class="vd-1-st">새 프로젝트</h4>'
            + f'<div class="vd-1-fl">{f1}<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
            + '<div class="v4-acts half">' + pill("취소", attrs='data-vd1="cancel"') + pill("만들기", "pr", attrs='data-vd1="cancel"') + "</div></div>")


def lib_dialog_html(hidden=False, name="유리 정원 초고"):
    h = " vd-1-hide" if hidden else ""
    body = ("프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.<br>"
            "남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.")
    d = dialog(f'「<span class="vd-1-dn">{name}</span>」를 삭제할까요?', body, ok="영구 삭제", cls="vd-1-ldlg vd-1-in" + h)
    return f'<div class="v4-dim vd-1-ldd vd-1-in{h}" data-vd1="cancel"></div>' + d


def lib_live():
    extra = (menu_panel("", cls="vd-1-lmn") + toast("「회색 탑의 겨울」을 보관했어요", action="되돌리기", cls="vd-1-lts")
             + lib_sheet_html(hidden=True, typed="") + lib_dialog_html(hidden=True)
             + '<div class="v4-dim vd-1-ldw-d vd-1-hide" data-vd1="cancel"></div>' + main_panel("서재", cls="vd-1-ldw vd-1-hide"))
    return fig(library_body(0, extra), cls="vd-1-live vd-1-l",
               label="① 밝게 · 서재 — 기본 (눌러 보기)",
               sub="위 막대 = 전체 폭 남청 띠 안에 2단 머리 「CIVILIGHT / 서재」(앱 글자표 + 큰 제목 「서재」를 띠 안으로 — 띠 아래에 제목을 되풀이하지 않음, 「진행 중 5 · 보관 1」은 금 가는 숫자 줄로 남김). "
                   "이어 쓰기 = 종이 #FCFCFC + 1px 테, 「진행 중」 = 세리프 + 오른쪽 괘선(남청 띠 아님). ⋮ 또는 표지 길게 → 종이 메뉴(38px 줄), 「보관」 → 먹 띠 알림 + 「되돌리기」, 보관 책 ⋮ › 삭제 → 확인 창, "
                   "≡ → 서재 패널(앱 반대 색 띠), 「새 프로젝트」 → 종이 시트. 눌리는 것은 모두 90ms 0.97배로 찍혔다 150ms에 놓인다.")


def lib_sheet():
    return fig(library_body(0, lib_sheet_html(typed="은빛")), cls="vd-1-l",
               label="② 밝게 · 「새 프로젝트」 시트 — 입력 중",
               sub="떠 있는 먹 알약 「새 프로젝트」(44px = 56dp)를 누르면. 아래는 앱 덮개 검정 .32(200ms)로 가라앉고 종이 시트가 300ms로 오른다. "
                   "제목 칸 「은빛」 입력 중 = 앱 보라 테 #4B3AA6 + 라벨 보라 9px, 둘째 칸은 비어 라벨이 칸 안 회색. 만들기는 늘 켜짐(앱 그대로). 시트 제목은 띠 없이 세리프 먹 글.")


def lib_drawer():
    body = library_body(0, dim("vd-1-in") + main_panel("서재"))
    return fig(body, cls="vd-1-l",
               label="③ 밝게 · ≡ → 서재 패널 (메뉴)",
               sub="앱 사이드 패널은 「반대 색 띠」라(lilac-raven surfaceMap navigation = inverse) 밝게에서 먹 띠 #202020 + 흰 글이 된다 — 남청 띠와 나란히 짙은 띠 둘. 세리프 「Civilight」 + 앱 금 짧은 선(markOnBand). "
                   "지금 「서재」 = 남청 면 #283152 + 왼쪽 3dp #8FB2F2(먹 띠 위라 밝은 남청). 줄 46px. 패널 300ms 왼쪽에서 + 앱 덮개 검정 .32.")


def lib_delete():
    dlg = '<div class="v4-dim vd-1-in"></div>' + dialog("「유리 정원 초고」를 삭제할까요?",
                                                         "프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.<br>"
                                                         "남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.", ok="영구 삭제")
    return rpl(fig(library_body(1, dlg), cls="vd-1-l",
                   label="④ 밝게 · 보관 책 「삭제」 → 영구 삭제 확인 창",
                   sub="종이 몸 + 남청 머리 띠(제목 #EEEEEE 세리프 15px, 두 줄이면 띠가 같이 늘어남). 창이 250ms로 뜨고 띠가 왼→오 300ms로 그어진 뒤 제목이 찍힌다(vd.band). "
                       "단추는 앱 자리 그대로 오른쪽 아래 「취소」 · 「영구 삭제」 — 위험 단추는 종이 알약 + 붉은 글 #B3261E(칠하지 않음)."))


def lib_empty():
    acts = '<div class="v4-acts">' + pill("새 프로젝트", "pr", cls="wd") + pill("예시 세계 만들기", cls="wd") + "</div>"
    body = ('<div class="v4-v v4-s">' + lib_top()
            + '<div class="vd-1-first"><div class="vd-1-es"><b>첫 세계를 만들어 보세요</b>'
              '<p>프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>'
              '처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.</p>'
            + acts + "</div></div></div>")
    return fig(body, cls="vd-1-l", label="⑤ 밝게 · 빈 서재 — 첫 실행",
               sub="앱 EmptyState 그대로 제목 + 안내(아이콘 · 그림 없음) + 두 단추(먹 「새 프로젝트」 · 종이 「예시 세계 만들기」 48dp). 떠 있는 단추는 앱처럼 없다. "
                   "제목 세리프 18px · 안내 11px 줄 1.6. 위 막대 띠는 첫 실행에서도 그대로(파일 열기가 늘 보임 — Library.kt 275).")


def lib_dark():
    mn = menu_panel(lib_menu_rows(fav=True), cls="vd-1-in", style="left:13px;top:356px")
    return fig(library_body(0, mn), dark=True, cls="vd-1-l",
               label="⑥ 어둡게(반전판) · 서재 — ⋮ 메뉴 열린 모습",
               sub="바탕 #111111 · 종이 대신 판 #1a1a1a + 1px rgba(238,238,238,.14) · 띠 #1E2640. 주 단추는 아이보리 알약(먹 바탕 위), 금 숫자 #C2AE98. "
                   "메뉴 = 판 + 1px 테 + 그림자, 줄 38px. 밝게(①)와 부품 · 자리가 같고 색만 뒤집혔다.")


def lib_wide():
    order = [b for b in BOOKS if not b["arch"]]
    grid = "".join(book(b, 85, 113, writing=(b["id"] == RECENT)) for b in order)
    pil = '<div class="vd-1-pil">' + lib_counts() + lib_hero(pillar=True) + "</div>"
    rc = ('<div class="vd-1-rc2">' + lib_head(0) + f'<div class="vd-1-grid">{grid}</div>'
          + pill("새 프로젝트", "pr", icon="plus", cls="vd-1-fab", attrs='style="right:16px;bottom:16px"') + "</div>")
    body = '<div class="v4-v v4-s">' + lib_top() + pil + rc + "</div>"
    return wfig(body, cls="vd-1-l", label="⑦ 밝게 · 펼친 화면(폴드8 안쪽) — 띠 + 왼쪽 기둥 + 오른쪽 격자",
                sub="위 막대 띠는 전체 폭 한 장: 왼쪽 ≡ · 「CIVILIGHT / 서재」(앱은 기둥 위), 오른쪽 끝 파일 열기(앱은 오른쪽 칸 위) — 자리는 같고 띠로 이었다. "
                    "기둥(300dp) = 수 · 종이 이어 쓰기 카드(높이를 다 씀), 오른쪽 = 「진행 중」 머리 + 112dp 격자 3열(이어 쓰는 작품도 — 「쓰는 중」 점). 구분은 1px 선 하나.")


LIB_ART = {b["k"]: art(b["k"], CW, CH_) for b in BOOKS}
LIB_IC = {k: ic(k, 17, 1.5) for k in ("vd-1-staro", "vd-1-starf", "vd-1-edit", "vd-1-export", "vd-1-arch", "vd-1-unarch", "vd-1-del")}
LIB_IC["more"] = ic("v4_more", 16, 1.6)
LIB_IC["chev"] = ic("chevr", 13, 1.6)
LIB_IC["sm"] = ic("vd-1-starf", 10, 1.2)

LIB_JS = ("<script>(()=>{\nconst ART=" + json.dumps(LIB_ART, ensure_ascii=False) + ",IC=" + json.dumps(LIB_IC, ensure_ascii=False)
          + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
const rmOn=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
const replay=el=>{if(!el)return;el.classList.remove('vd-1-in','vd-1-out','vd-1-hide');void el.offsetWidth;el.classList.add('vd-1-in');};
const away=(el,ms)=>{if(!el||el.classList.contains('vd-1-hide'))return;el.classList.remove('vd-1-in');el.classList.add('vd-1-out');
  setTimeout(()=>{el.classList.add('vd-1-hide');el.classList.remove('vd-1-out');},rmOn()?150:ms);};
document.querySelectorAll('.pf.vd-1-l.vd-1-live .ph').forEach(ph=>{
  const S=ph.querySelector('.v4-s'), sh=ph.querySelector('.vd-1-shelf'), hd=ph.querySelector('.vd-1-lhd'),
        mn=ph.querySelector('.vd-1-lmn'), ts=ph.querySelector('.vd-1-lts'), cnt=ph.querySelector('.vd-1-cnt'), hero=ph.querySelector('[data-hero]'),
        nsh=ph.querySelector('.vd-1-lsh'), nshd=ph.querySelector('.vd-1-lshd'), dl=ph.querySelector('.vd-1-ldlg'), dld=ph.querySelector('.vd-1-ldd'),
        dw=ph.querySelector('.vd-1-ldw'), dwd=ph.querySelector('.vd-1-ldw-d');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null, pend=null;
  const li=(act,label,icon,cls='')=>`<div class="v4-row ${cls}" data-act="${act}"><span class="ico">${IC[icon]}</span><span class="tx">${label}</span></div>`;
  const bk=b=>`<div class="vd-1-bk vd-1-p" data-id="${b.id}" style="width:82px"><span class="vd-1-cv">${ART[b.k]}</span><span class="vd-1-cp"><span class="vd-1-tl">${b.fav?`<span class="vd-1-stf">${IC.sm}</span>`:''}${b.t}</span><i>${b.d}</i><span class="vd-1-mo" data-mo role="button" tabindex="0" aria-label="메뉴">${IC.more}</span></span></div>`;
  const render=(redraw)=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    cnt.innerHTML=`진행 중 <span class="v4-num">${act.length}</span>보관 <span class="v4-num">${arc.length}</span>`;
    hd.innerHTML=`<h4>${tab?'보관':'진행 중'}</h4><i class="rl"></i><span class="vd-1-ac vd-1-p" role="button" tabindex="0" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;
    if(redraw) replay(hd);
    sh.innerHTML=list.length?list.map(bk).join(''):(tab
      ?'<div class="vd-1-lempty"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요.</span></div>'
      :'<div class="vd-1-lempty"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</span></div>');
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.v4-pill');p.style.display=act?'':'none';ts.classList.add('on');replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'vd-1-starf':'vd-1-staro'))+li('ren','이름 · 소개 수정','vd-1-edit')+li('exp','파일로 내보내기','vd-1-export')
      +(b.arch?li('res','되돌리기','vd-1-unarch')+li('del','삭제','vd-1-del','dg'):li('arc','보관','vd-1-arch'));
    mn.classList.add('on'); replay(mn);
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k, left=(r.left-s.left)/k;
    if(top+h>612) top=(r.top-s.top)/k-h;
    mn.style.top=Math.max(78,top)+'px'; mn.style.left=Math.max(8,Math.min(left,300-184))+'px';
  };
  const closeAll=()=>{away(nsh,200);away(nshd,200);away(dl,150);away(dld,150);away(dw,200);away(dwd,200);};
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.vd-1-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.vd-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.vd-1-lts .v4-pill'), v1=e.target.closest('[data-vd1]');
    if(a&&open&&!dw.contains(a)){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      else if(v==='del'){pend=b;dl.querySelector('.vd-1-dh span').textContent=`「${b.t}」${obj(b.t)} 삭제할까요?`;replay(dld);replay(dl);}
      return;}
    if(mo){showMenu(mo.closest('.vd-1-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(v1){const k=v1.dataset.vd1;
      if(k==='newp'){replay(nshd);replay(nsh);}
      else if(k==='ok'&&pend){const i=bs.indexOf(pend);if(i>=0)bs.splice(i,1);pend=null;closeAll();render();say('삭제했어요',false);}
      else if(k==='cancel'){pend=null;closeAll();}
      return;}
    if(e.target.closest('.vd-1-bar .ld')){replay(dwd);replay(dw);return;}
    if(u){if(undo){undo.arch=false;undo=null;render();}ts.classList.remove('on');return;}
    if(t){tab=1-tab;render(true);return;}
  });
  render();
});
})();</script>""")

LIB_REF = [
    ("바탕 · 종이", "아이보리 #F4F1EA 바탕 · 카드 · 시트 · 메뉴 = 종이 #FCFCFC + 1px rgba(0,0,0,.12)", "읽는 것은 아이보리 종이: 뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문 — 4", "밝은 테마 바탕 #f9f9f9 → 아이보리(변형 값)"),
    ("위 막대", "전체 폭 남청 띠 안에 ≡ · 2단 머리 「CIVILIGHT / 서재」 · 파일 열기 — 띠 아래 큰 제목 없음", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5 / 짙은 머리 띠 — 4", "≡ · 글자표 · 파일 열기, 위 줄 고정(Library.kt 277–284)"),
    ("진행 중 · 보관 수", "큰 가는 세리프 숫자(금 #76685A 26px)", "메뉴 평판 · 조사 3/3 · 일정 · 부동산 · 캐릭터 · 기억 금고 · 단계 카드 — 7", "「진행 중 N · 보관 M」(LibraryShelf.kt 102–112)"),
    ("이어 쓰기", "종이 카드 · 인용 왼쪽 1px 선 · 먹 알약", "읽는 종이 — 4 · 알약 — 5", "표지 · 라벨 · 제목 · 장 줄 · 메타 · 인용 · 단추"),
    ("구역 머리", "세리프 15px + 오른쪽 괘선(탭 바꿀 때 300ms로 다시 그어짐) — 남청 띠 아님", "괘선: 토스트 · Connecting · 관찰 · 사고 공간 — 4", "「진행 중」 + 「보관 N ›」 자리 바꾸기(Library.kt 211–215)"),
    ("메뉴", "종이 판 + 1px 테 + 옅은 그림자 · 줄 38px · 삭제만 붉은 글", "설정 행 · 확인 창 판 — 3+", "드롭다운(Library.kt 446–480)"),
    ("서재 패널", "앱 반대 색 띠(밝게 먹 #202020) · 세리프 이름 + 금 짧은 선 · 지금 = 남청 면 + 3dp", "지금 항목 남청: 의뢰 목록 · 캐릭터 레일 · 일정 · 상점 탭 — 4", "반대 색 띠 · 일곱 자리 · 구분선 · 아래 두 줄(ProjectPanel.kt, surfaceMap)"),
    ("확인 창", "종이 몸 + 남청 머리 띠(왼→오 그어짐) · 종이 알약 / 붉은 글", "확인 창 · 도움말 창 · 의뢰 상세 — 5(띠)", "글 · 단추 자리(Library.kt 395–403, Common.kt 73–98)"),
    ("알림", "반대 색 띠(먹) + 괘선 사이 + 「되돌리기」", "괘선 사이 알림 — 4", "스낵바 「…를 보관했어요 · 되돌리기」"),
    ("빈 서재", "제목 + 안내 + 두 단추(아이콘 없음)", "—", "FirstRun = EmptyState(Library.kt 418–438)"),
    ("펼친 화면", "전체 폭 띠 + 기둥 + 격자, 구분 1px 선", "—", "기둥 300dp · 격자 112dp(Library.kt 333–366)"),
    ("상태 표식", "즐겨찾기 별 · 「쓰는 중」 점은 앱 금 그대로", "—", "mark 별 · WritingOrb"),
]

LIB_SPEC = [
    ("위 막대 띠", "74px · #283152 · 위 줄 세리프 9px #B9C3E0 자간 .06em · 제목 세리프 15.5px #EEEEEE · ≡ 뒤 세로 선 1px .26", "포커스 2px · 눌림 0.97배", "—"),
    ("수", "금 #76685A 가는 세리프(200) 26px · 라벨 10px #646464", "어둡게 #C2AE98", "—"),
    ("구역 머리", "높이 38px · 세리프 15px · 괘선 1px rgba(0,0,0,.28) · 「보관 1 ›」 10.5px 38px", "—", "탭 바꿈 때 괘선 scaleX 0 → 1 300ms (0.2, 0, 0, 1)"),
    ("책 한 칸", "표지 80×106 + 1px .12 · 제목 11px 두 줄 · 날짜 9px #6b6b6b · ⋮ 38px", "길게 450ms = 메뉴 · 눌림 0.97배", "vd.press 90 / 150ms"),
    ("종이 메뉴", "폭 176px · 위아래 4px · 줄 38px · 아이콘 17px · 글 11.5px · 그림자 0 8 20 .12", "삭제 붉은 글 #B3261E · 눌림 면 .05", "150ms 4px 내려오며 페이드"),
    ("떠 있는 단추", "먹 육각 알약 44px(56dp) · 그림자 0 3 6 .16", "어둡게 = 아이보리 알약", "vd.press"),
    ("확인 창", "좌우 20px · 머리 띠 안쪽 11 · 16 · 10px 세리프 15px #EEEEEE · 본문 11px 줄 1.6 · 단추 38px", "위험 = 종이 + #B3261E", "창 250ms 0.97 → 1배 · 띠 60ms 뒤 300ms 왼→오 · 제목 190ms 뒤 150ms 찍힘 · 닫힘 150ms"),
    ("덮개", "앱 BackdropMotion 그대로: 검정 .32, 밝게 · 어둡게 같음(흐림 못 하는 기기만 .40, 무대 위도 같음)", "—", "열기 200ms · 닫기 150ms 표준 (0.2, 0, 0, 1)"),
    ("서재 패널", "폭 240px(304dp) · #202020 · 이름 세리프 18px · 금 선 38×1 · 줄 46px · 글 12px", "지금 = #283152 면 + 3dp #8FB2F2", "300ms 왼쪽에서 / 200ms"),
]


# ═══════════════════════════ 개요 ═══════════════════════════
CATS = [
    ("원고", "장 3 · 블록 48", "pen", True),
    ("인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "1개 · 왕립 감찰원", "shield", True),
    ("장소", "2곳 · 동쪽 회랑, 식기장", "pin", True),
    ("용어", "1개 · 실버리움", "book", True),
    ("사건", "1개 · 은 식기 도난", "event", True),
    ("물건", "아직 없음", "vd-1-gem", True),
    ("추리 보드", "노드 6 · 연결 4", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", None, False),
]
CATS_NEW = [
    ("원고", "아직 없음", "pen", True),
    ("인물", "아직 없음", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "아직 없음", "shield", True),
    ("장소", "아직 없음", "pin", True),
    ("용어", "아직 없음", "book", True),
    ("사건", "아직 없음", "event", True),
    ("추리 보드", "문서 사이의 관계를 한눈에 봐요", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", None, False),
]
ARCH = ("보관한 문서", "2개 · 장 · 위키 문서", "vd-1-box", True)
ARCH_NEW = ("보관한 문서", "없음 · 보관한 장 · 위키 문서가 여기 모여요", "vd-1-box", True)
CHAPTERS = [("1장", " · 연회", False), ("2장", " · 연회 다음 날", True), ("3장", " · 동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]


def crow(title, sub, icon, chev=True, mono=None, two=False, chap=False):
    if mono:
        cell = f'<span class="vd-1-mono{" ch" if chap else ""}">{mono}</span>'
    elif icon is None:
        cell = '<span class="ico"><span class="v4-slot"></span></span>'
    else:
        cell = f'<span class="ico">{ic(icon, 16, 1.5)}</span>'
    end = f'<span class="end">{ic("chevr", 15, 1.6)}</span>' if chev else ""
    return (f'<div class="v4-row vd-1-cr" role="button" tabindex="0">{cell}<span class="tx"><b>{title}</b>'
            f'<i{" class=two" if two else ""}>{sub}</i></span>{end}</div>')


def cats_html(cols=1, rows=None, arch=ARCH):
    rs = [crow(t, s, i, c) for t, s, i, c in (rows or CATS)]
    ar = crow(*arch)
    if cols == 2:
        return (f'<div class="vd-1-paper vd-1-cats"><div class="vd-1-g2">{"".join(rs)}</div></div><div class="vd-1-gap"></div>'
                f'<div class="vd-1-g2"><div class="vd-1-paper vd-1-cats">{ar}</div><span></span></div>')
    return f'<div class="vd-1-paper vd-1-cats">{"".join(rs)}</div><div class="vd-1-gap"></div><div class="vd-1-paper vd-1-cats">{ar}</div>'


def ov_top(lead="menu", name="은빛 궁전의 밤"):
    tail = f'<span class="vd-1-save">{ic("vd-1-cloud", 13, 1.5)}저장됨</span>'
    return bar(name, lead=lead, tail=tail, title_cls="vd-1-ovn", lead_label="프로젝트 패널 열기")


def ov_header(wide_=False, new=False):
    w = 144 if wide_ else 86
    if new:
        return ('<div class="vd-1-ohd">'
                f'<div class="vd-1-ocv no" role="button" tabindex="0" aria-label="표지 고르기"><span class="pen">{ic("pen", 10, 1.8)}</span></div>'
                '<div class="vd-1-ott"><div class="t">회색 탑의 겨울</div>'
                '<div class="l ph0"><span>한 줄 소개 쓰기</span></div></div></div>')
    return ('<div class="vd-1-ohd">'
            f'<div class="vd-1-ocv" role="button" tabindex="0" aria-label="표지 고르기">{art("palace", w, int(w * 9 / 16))}<span class="pen">{ic("pen", 10, 1.8)}</span></div>'
            '<div class="vd-1-ott"><div class="t vd-1-ovn">은빛 궁전의 밤</div>'
            '<div class="l vd-1-ovi">연회 다음 날 아침, 은 식기 넷이 사라졌다.</div></div></div>')


def find_field(q=None, focus=False, ph="이 프로젝트 검색 · 이름 · 본문", cls=""):
    if q is not None:
        inner = (f'<span class="q">{q}</span><span class="cur"></span>'
                 f'<span class="v4-x vd-1-p" role="button" tabindex="0" data-vd1="clear" aria-label="지우기">{needle_x(15)}</span>')
    else:
        inner = f"<span>{ph}</span>"
    return f'<div class="vd-1-find{" on" if focus else ""}{" " + cls if cls else ""}" data-vd1="find">{ic("search", 15, 1.5)}{inner}</div>'


def ov_cont(wide_=False, new=False):
    if new:
        return ('<div class="vd-1-oct vd-1-paper e"><div class="k">원고가 비어 있어요</div>'
                + pill("첫 장 쓰기", "pr", icon="pen", cls="wd") + "</div>")
    if wide_:
        return ('<div class="vd-1-oct vd-1-paper w"><div class="bd"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
                '<div class="vd-1-q"><div><b>마거릿 인</b>아침에 열어 보니 식기장이 비어 있었어요. <b>리안</b>자물쇠는 처음부터 잠겨 있었습니다.</div></div></div>'
                + pill("이어 쓰기", "pr", icon="pen") + "</div>")
    return ('<div class="vd-1-oct vd-1-paper"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="vd-1-q"><div><b>리안</b>자물쇠는 처음부터 잠겨 있었습니다.</div></div>'
            + pill("이어 쓰기", "pr", icon="pen", cls="wd") + "</div>")


def ov_fab(style=""):
    return pill("새 문서", "pr", icon="plus", cls="vd-1-fab", attrs=(f'style="{style}" ' if style else "") + 'data-vd1="newd"')


def ov_inner(extra="", body=None, name="은빛 궁전의 밤"):
    b = body if body is not None else (ov_header() + find_field() + ov_cont() + cats_html())
    return ov_top(name=name) + f'<div class="vd-1-osc">{b}</div>' + ov_fab() + extra


def ov_body(extra="", body=None, name="은빛 궁전의 밤"):
    return '<div class="v4-v v4-s">' + ov_inner(extra, body=body, name=name) + "</div>"


HITS = [("실버리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", "실", False, False),
        ("은 식기 도난", "위키 · 사건 · …식기장 문틈에 실버리움 자국이 남아 있었다…", "은", True, False),
        ("2장 · 연회 다음 날", "원고 · …실버리움은 녹으면 틈으로 스며요…", "2", True, True),
        ("1장 · 연회", "원고 · …왕비가 실버리움 잔을 들어 올렸다…", "1", True, True)]
NOHIT = ('<div class="vd-1-noh"><div class="vd-1-es"><b>「유리등」에 맞는 문서가 없어요</b>'
         '<p>이름이나 본문의 다른 단어로 검색해 보세요. 보관한 문서는 검색하지 않아요.</p></div></div>')


def hits_html():
    return '<div class="vd-1-paper vd-1-cats">' + "".join(crow(t, s, None, False, mono=m, two=two, chap=ch) for t, s, m, two, ch in HITS) + "</div>"


KIND = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"),
        ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def _in(label, inner, data="", dd=False, ph0=True):
    d = f'<span class="vd-1-dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return (f'<div class="v4-in" {data}><span class="lb">{label}</span><span class="grow{" ph0" if ph0 else ""}">{inner}</span>{d}</div>')


def doc_sheet(hidden=False, cls=""):
    h = " vd-1-hide" if hidden else ""
    kinds = "".join(f'<span class="vd-1-kd{" on" if k == "person" else ""}{" mx" if k == "more" else ""}" role="button" tabindex="0" data-k="{k}">{n}</span>' for k, n in KIND)
    km = ('<div class="v4-pn vd-1-mn vd-1-km vd-1-hide">'
          + row("물건", icon="vd-1-gem", end="", attrs='data-k="item"') + row("분류 추가", icon="plus", attrs='data-k="add"') + "</div>")
    name = ('<div class="v4-in on" data-f="name"><span class="lb" data-t="nl">이름</span><span class="cur"></span><span class="ph0" data-t="np">인물 이름</span></div>')
    sub = _in("한 줄 설명 (선택)", '<span data-t="sp">예: 견습 항해사</span>', data='data-f="sub"')
    aff = ('<div data-f="aff">' + _in('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True, ph0=False)
           + '<div class="vd-1-help vd-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ev = ('<div class="vd-1-hide" data-f="ev"><div class="vd-1-yr"><div class="v4-in"><span class="lb">시점 (선택)</span><span class="grow ph0">연도</span><span class="ph0">년</span></div>'
          '<span class="vd-1-ck" data-ck role="checkbox" aria-checked="false" tabindex="0"><i></i>~경</span></div>'
          + _in("표시 텍스트 (선택)", "예: 제국력 312년 봄")
          + '<div class="vd-1-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
          + _in("상위 사건 (선택)", "없음 (단독 사건)", dd=True, ph0=False) + "</div>")
    acts = '<div class="v4-acts half">' + pill("취소", attrs='data-vd1="cancel"') + pill("만들기", "pr", cls="vd-1-off", attrs="data-mk") + "</div>"
    return (f'<div class="v4-dim vd-1-nsd vd-1-in{h}" data-vd1="cancel"></div>'
            f'<div class="v4-pn v4-sheet vd-1-ns vd-1-in{h} {cls}"><span class="hdl"></span><h4 class="vd-1-st">새 문서</h4>'
            + f'<div class="vd-1-kinds" role="radiogroup" aria-label="종류">{kinds}{km}</div>' + name + sub + aff + ev + acts + "</div>")


def project_panel(perm=False, cls="vd-1-in"):
    items = [("vd-1-dash", "개요", True, ""), ("pen", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("vd-1-staro", "즐겨찾기", False, "2")]
    it = "".join(row(n, icon=i, end=tr, cls="v4-cur" if on else "") for i, n, on, tr in items)
    ch = "".join(f'<div class="vd-1-pd"><span class="t"><em>{a}</em>{b}</span>{"<span class=vd-1-dot></span>" if w else ""}</div>'
                 for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="vd-1-pd"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="vd-1-sq"><span aria-label="서재">{ic("book", 18, 1.5)}</span><span aria-label="프로젝트 설정">{ic("vd-1-tune", 18, 1.5)}</span>'
          f'<span class="mk" aria-label="즐겨찾기 해제">{ic("vd-1-starf", 18, 1.5)}</span></div>')
    c = "v4-pn vd-1-pp vd-1-bp perm" if perm else f"v4-pn vd-1-drw vd-1-pp vd-1-bp {cls}"
    return (f'<div class="{c}"><div class="nm">은빛 궁전의 밤</div><span class="vd-1-mk"></span>'
            + sq + f'<div class="vd-1-find">{ic("search", 15, 1.5)}<span>이 프로젝트 검색</span></div>' + it
            + f'<div class="vd-1-ps"><div class="vd-1-pl">장</div>{ch}<div class="vd-1-pl">최근 위키 문서</div>{dc}</div>'
            + row("앱 설정", icon="vd-1-tune", cls="foot") + "</div>")


def ov_live():
    body = ov_header() + find_field() + '<div class="vd-1-main">' + ov_cont() + cats_html() + "</div>" + '<div class="vd-1-res vd-1-hide"></div>'
    extra = (doc_sheet(hidden=True) + '<div class="v4-dim vd-1-opd vd-1-hide" data-vd1="cancel"></div>' + project_panel(cls="vd-1-op vd-1-hide"))
    f = fig(ov_body(extra=extra, body=body), cls="vd-1-o vd-1-olive", label="① 밝게 · 개요 — 첫 화면 (눌러 보기)",
            sub="위 막대 띠 = ≡ · 프로젝트 이름(세리프 15.5px) · 「저장됨」(띠 위 #B9C3E0). 띠 아래에 이름을 되풀이하지 않는 것은 위 막대뿐 — 머리의 큰 제목 20px은 앱에서 누르면 고치는 칸이라 그대로 둔다. "
                "찾기 칸 42px(테 #7a7a7a) → 누르면 앱 보라 테 + 결과(「실버」), 바늘 ✕ = 지우기. 이어 쓰기 = 종이 카드, 분류 목록 = 종이 한 장 + 머리카락 선(앱 CatRow + Hairline) 47px(60dp), 「분류 추가」 = 빈 칸 문법. "
                "≡ → 프로젝트 패널(반대 색 띠), 「새 문서」 → 종이 시트. 아래 단추로 찾기 상태(결과 · 없음 · 검색 중)도 바꿔 본다.")
    return f.replace("</figcaption>", btns('<button type="button" data-q="hit" aria-pressed="false">「실버」 결과</button>',
                                           '<button type="button" data-q="none" aria-pressed="false">「유리등」 없음</button>',
                                           '<button type="button" data-q="load" aria-pressed="false">검색 중</button>',
                                           '<button type="button" data-q="off" aria-pressed="true">찾기 닫기</button>') + "</figcaption>", 1)


def ov_sheet():
    return rpl(fig(ov_body(extra=doc_sheet()), cls="vd-1-o vd-1-nlive", label="② 밝게 · 「새 문서」 시트 (종류를 눌러 보기)",
                   sub="종이 시트 · 세리프 제목 「새 문서」(띠 없음). 종류 = 앱 그대로 한 줄 캡슐 여덟 칸(1px 테 38px, 칸 사이 머리카락 선), 고른 칸 = 안쪽 금 테 + 먹 글 600. "
                       "종류에 따라 칸이 바뀐다(앱 그대로): 장 = 「장 제목」만 · 국가 · 장소 · 용어 = 소속 없음 · 세력 = 「속한 국가」 + 안내 · 사건 = 시점 · ~경 · 표시 텍스트 · 상위 사건. "
                       "「기타 ▾」 = 종이 메뉴(물건 · 분류 추가). 이름이 비면 「만들기」 꺼짐 .38(장은 켜짐). 「~경」 체크 = 금 칸(앱 색 바꿈)."))


def ov_panel():
    return fig(ov_body(extra=dim("vd-1-in") + project_panel()), cls="vd-1-o", label="③ 밝게 · ≡ → 프로젝트 패널 (메뉴)",
               sub="앱 반대 색 띠(밝게 먹 #202020): 세리프 프로젝트 이름 17px + 앱 금 짧은 선 · 정사각 단추 셋 38px(서재 · 프로젝트 설정 · 즐겨찾기 — 켜진 별은 앱 금) · 「이 프로젝트 검색」 · "
                   "개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 2(줄 46px) · 「장」(쓰는 중 점) · 「최근 위키 문서」(그 사이만 스크롤, 줄 38px) · 아래 끝 「앱 설정」. 지금 「개요」 = 남청 면 + 3dp #8FB2F2.")


def ov_delete():
    rows = CATS[4:]
    body = '<div style="margin-top:-6px">' + cats_html(rows=rows) + "</div>"
    d = dim("vd-1-in") + dialog("「물건」 분류를 삭제할까요?", "비어 있는 분류라 이름과 아이콘만 삭제돼요.", ok="삭제")
    return rpl(fig(ov_body(extra=d, body=body), cls="vd-1-o", label="④ 밝게 · 분류 삭제 확인 창",
                   sub="사용자 분류 「물건」을 길게 → 분류 편집 › 분류 삭제 → 이 창(Overview.kt 684–687). 종이 몸 + 남청 머리 띠(왼→오 그어짐) + 본문 한 줄 · 오른쪽 아래 취소 · 삭제(종이 + 붉은 글). "
                       "문서가 있는 분류면 지우지 않고 알림 「문서가 있는 분류는 삭제할 수 없어요」(먹 띠 알림)."))


def ov_empty():
    body = ov_header(new=True) + find_field() + ov_cont(new=True) + cats_html(rows=CATS_NEW, arch=ARCH_NEW)
    ts = toast("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", cls="vd-1-in", style="bottom:72px")
    return rpl(fig(ov_body(extra=ts, body=body, name="회색 탑의 겨울"), cls="vd-1-o", label="⑤ 밝게 · 빈 상태 — 사무소 「+」로 막 만든 프로젝트",
                   sub="표지 없음 = 빈 종이 칸 + 연필 표식, 소개 없음 = 「한 줄 소개 쓰기」(앱 점선 밑줄 → 1px 선). 이어 쓰기 자리 = 「원고가 비어 있어요」 + 「첫 장 쓰기」(Overview.kt 511–515), 분류는 모두 「아직 없음」, "
                       "추리 보드 「문서 사이의 관계를 한눈에 봐요」, 보관한 문서 「없음 · …」. 처음 열면 먹 띠 알림 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」(181). 그림 · 아이콘을 더하지 않았다."))


def ov_dark():
    return fig(ov_body(), dark=True, cls="vd-1-o", label="⑥ 어둡게(반전판) · 개요",
               sub="①과 같은 화면을 어둡게: 바탕 #111111 · 종이 대신 판 #1a1a1a + 1px .14 · 띠 #1E2640 · 주 단추 아이보리 알약 · 금 = 고른 종류 테 #C2AE98 · 입력 포커스 = 보라 #C4B8F4 · 칸 테 #8c8c8c. "
                   "판 위 분류 줄은 머리카락 선 rgba(238,238,238,.14).")


def ov_wide():
    content = ('<div class="vd-1-wc">' + ov_top(lead=None)
               + '<div class="vd-1-osc">' + ov_header(True) + find_field() + ov_cont(True) + cats_html(2) + "</div>"
               + ov_fab("right:16px;bottom:14px") + "</div>")
    body = '<div class="v4-v v4-s">' + project_panel(perm=True) + content + "</div>"
    return wfig(body, cls="vd-1-o", label="⑦ 밝게 · 펼친 화면(폴드8 안쪽) — 패널 늘 보임 + 두 칸",
                sub="앱 그대로 넓은 화면에서는 프로젝트 패널이 늘 보이고(반대 색 띠 · 먹) 위 막대에 ≡가 없다. 띠는 내용 칸 위 전체 폭. "
                    "표지 192dp · 이어 쓰기는 인용 두 줄 + 단추 오른쪽 · 분류 목록 두 칸(종이 한 장, 「보관한 문서」는 반 칸).")


OV_JS = r"""<script>(()=>{
const K={
 ch:{nl:'장 제목',np:'비워 두면 「4장」',sub:0,aff:0,ev:0,mk:1},
 person:{nl:'이름',np:'인물 이름',sp:'예: 견습 항해사',sub:1,aff:1,al:'소속 (선택)',av:'없음'},
 nation:{nl:'이름',np:'국가 이름',sp:'예: 등대로 이어진 북쪽 섬나라',sub:1,aff:0},
 faction:{nl:'이름',np:'세력 이름',sp:'예: 안개 속 항로를 파는 사람들',sub:1,aff:1,al:'속한 국가 (선택)',av:'선택할 국가 · 세력 문서가 아직 없어요',fh:1},
 place:{nl:'이름',np:'장소 이름',sp:'예: 북해 연합의 큰 항구',sub:1,aff:0},
 term:{nl:'이름',np:'용어 이름',sp:'예: 안개 속에서 들리는 목소리',sub:1,aff:0},
 event:{nl:'이름',np:'사건 이름',sp:'예: 겨울 내내 항구가 막힘',sub:1,aff:0,ev:1},
 item:{nl:'이름',np:'물건 이름',sp:'예: 식기장 열쇠',sub:1,aff:1,al:'소속 (선택)',av:'없음'}
};
const rmOn=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
const replay=el=>{if(!el)return;el.classList.remove('vd-1-in','vd-1-out','vd-1-hide');void el.offsetWidth;el.classList.add('vd-1-in');};
const away=(el,ms)=>{if(!el||el.classList.contains('vd-1-hide'))return;el.classList.remove('vd-1-in');el.classList.add('vd-1-out');
  setTimeout(()=>{el.classList.add('vd-1-hide');el.classList.remove('vd-1-out');},rmOn()?150:ms);};
const wire=sh=>{
  const menu=sh.querySelector('.vd-1-km'), more=sh.querySelector('.vd-1-kd[data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.vd-1-kd').forEach(p=>{const on=p.dataset.k===k||(k==='item'&&p===more);p.classList.toggle('on',on);p.setAttribute('aria-checked',on?'true':'false');});
    more.textContent=(k==='item'?'물건':'기타')+' ▾';
    {const it=menu.querySelector('[data-k=item]');let e=it.querySelector('.end');if(!e){e=document.createElement('span');e.className='end';it.appendChild(e);}e.textContent=k==='item'?'✓':'';}
    t('nl').textContent=c.nl;t('np').textContent=c.np;if(c.sp!==undefined)t('sp').textContent=c.sp;
    f('sub').classList.toggle('vd-1-hide',!c.sub);f('aff').classList.toggle('vd-1-hide',!c.aff);f('ev').classList.toggle('vd-1-hide',!c.ev);
    f('fh').classList.toggle('vd-1-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('vd-1-off',!c.mk);sh.scrollTop=0;};
  sh.addEventListener('click',e=>{
    const ck=e.target.closest('[data-ck]'); if(ck){const on=ck.classList.toggle('on');ck.setAttribute('aria-checked',on?'true':'false');ck.querySelector('i').textContent=on?'✓':'';return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.add('vd-1-hide');return;}
    const k=p.dataset.k;
    if(k==='more'){const off=menu.classList.contains('vd-1-hide');if(off)replay(menu);else menu.classList.add('vd-1-hide');return;}
    menu.classList.add('vd-1-hide');
    if(k==='add')return;
    pick(k);
  });
};
document.querySelectorAll('.pf.vd-1-nlive .vd-1-ns').forEach(wire);
const HIT=__HITS__, NOH=__NOH__;
document.querySelectorAll('.pf.vd-1-olive').forEach(fg=>{
  const ph=fg.querySelector('.ph'), main=ph.querySelector('.vd-1-main'), res=ph.querySelector('.vd-1-res'), fd=ph.querySelector('.vd-1-find');
  const ns=ph.querySelector('.vd-1-ns'), nsd=ph.querySelector('.vd-1-nsd'), op=ph.querySelector('.vd-1-op'), opd=ph.querySelector('.vd-1-opd');
  wire(ns);
  const ICS=fd.querySelector('svg').outerHTML, X=__X__;
  const S={hit:['실버',HIT],none:['유리등',NOH],load:['실버리','<div class="vd-1-loading">검색 중…</div>']};
  const set=k=>{fg.querySelectorAll('[data-q]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.q===k?'true':'false'));
    if(k==='off'){fd.classList.remove('on');fd.innerHTML=ICS+'<span>이 프로젝트 검색 · 이름 · 본문</span>';main.classList.remove('vd-1-hide');res.classList.add('vd-1-hide');return;}
    const s=S[k];fd.classList.add('on');fd.innerHTML=ICS+`<span class="q">${s[0]}</span><span class="cur"></span><span class="v4-x vd-1-p" role="button" tabindex="0" data-vd1="clear" aria-label="지우기">${X}</span>`;
    main.classList.add('vd-1-hide');res.classList.remove('vd-1-hide');res.innerHTML=s[1];};
  fg.querySelectorAll('[data-q]').forEach(b=>b.addEventListener('click',()=>set(b.dataset.q)));
  ph.addEventListener('click',e=>{
    const b=e.target.closest('[data-vd1]');
    if(e.target.closest('.vd-1-bar .ld')){replay(opd);replay(op);return;}
    if(!b)return;const a=b.dataset.vd1;
    if(a==='clear'){e.stopPropagation();set('off');return;}
    if(a==='find'){if(!fd.classList.contains('on'))set('hit');return;}
    if(a==='newd'){replay(nsd);replay(ns);return;}
    if(a==='cancel'){away(ns,200);away(nsd,200);away(op,200);away(opd,200);}
  });
});
})();</script>"""
OV_JS = (OV_JS.replace("__HITS__", json.dumps(hits_html(), ensure_ascii=False))
         .replace("__NOH__", json.dumps(NOHIT, ensure_ascii=False))
         .replace("__X__", json.dumps(needle_x(15), ensure_ascii=False)))

OV_REF = [
    ("위 막대", "전체 폭 남청 띠 · ≡ · 프로젝트 이름 · 「저장됨」(띠 위 #B9C3E0)", "2단 머리 — 5 · 짙은 머리 띠 — 4", "≡ · 프로젝트 이름 · 저장 상태(Overview.kt 193–197) — 위 줄은 앱에 글이 없어 비움"),
    ("표지 · 제목", "16:9 그림 + 1px 테 + 연필 표식 · 세리프 20px + 회색 11.5px", "—", "112dp(펼침 192dp) · 누르면 고치기(362–371)"),
    ("찾기", "종이 칸 + 1px 테 #7a7a7a 42px, 누르면 앱 보라 테 · 바늘 ✕", "고른 테 — 5+ · 바늘 ✕ — 3+", "「이 프로젝트 검색 · 이름 · 본문」 · 검색 중… · 없음(248, 324–331)"),
    ("이어 쓰기", "종이 카드 · 인용 왼쪽 1px 선 · 먹 알약", "읽는 종이 — 4 · 알약 — 5", "라벨 · 블록 1줄(펼침 2줄) · 단추(505–525)"),
    ("분류 목록", "종이 한 장 + 머리카락 선 47px · 1px 테 아이콘 칸 28px", "읽는 종이 — 4 · 행 + 1px 테 — 3", "CatRow 60dp + Hairline · 순서 · 펼침 2칸(600–656, 700–730)"),
    ("분류 추가", "빈 칸 문법(+)", "단서판 빈 칸 · 신문 기사 자리 · 파트너 편성 · 가상 실험 — 4", "화살표 없음(634–635)"),
    ("새 문서 시트", "종이 시트 · 세리프 제목 · 한 줄 캡슐(고른 칸 안쪽 금 테) · 종이 입력 칸(보라 포커스) · 취소 | 만들기", "고른 것 금 테 — 5+ · 아이콘 탭 줄 — 3", "종류 캡슐 한 줄 · 종류별 칸 · 「기타 ▾」 · 만들기 꺼짐(NewDocSheet.kt 262–326)"),
    ("확인 창 · 알림", "종이 + 남청 머리 띠 · 붉은 글 종이 알약 / 먹 띠 알림", "확인 창 — 5 · 괘선 알림 — 4", "글 · 단추 자리(684–687 · 181)"),
    ("패널", "앱 반대 색 띠(먹) · 세리프 이름 + 금 짧은 선 · 정사각 단추 셋 · 지금 = 남청 면 + 3dp", "지금 항목 남청 — 4", "구성 · 순서 · 반대 색 띠(ProjectPanel.kt)"),
    ("빈 상태", "제목 + 안내만(그림 없음) · 「원고가 비어 있어요」 + 「첫 장 쓰기」", "—", "EmptyState · ContinueCard 빈 원고(511–515)"),
]

OV_SPEC = [
    ("찾기 칸", "42px · 1px #7a7a7a(어둡게 #8c8c8c, 3:1 넘게) · 속 #FCFCFC · 모서리 0 · 글 11.5px · ✕ 38px", "포커스 = 앱 보라 테 #4B3AA6 / #C4B8F4 · 커서 1×14px", "—"),
    ("분류 줄", "47px(60dp) · 종이 한 장 안쪽 좌우 10px · 선 1px .12 · 아이콘 칸 28px · 제목 12px 500 · 보조 9.5px #6b6b6b", "눌림 0.97배", "vd.press"),
    ("이어 쓰기 카드", "안쪽 9 · 10px · 라벨 10px · 인용 세리프 11px 왼쪽 1px 선 · 알약 38px 꽉 참", "—", "—"),
    ("종류 캡슐", "높이 38px · 1px 테 #7a7a7a(어둡게 #8c8c8c) · 칸 사이 1px .12 · 글 11px · 「기타 ▾」 1.4배 폭", "고름 = 안쪽 1px 금 테 + 600 · 끔 .38", "바꿈 즉시(앱 그대로)"),
    ("체크 「~경」", "15px 칸 1px 테", "켬 = 금 칸 #76685A + 흰 ✓ (앱 색 바꿈)", "즉시"),
    ("패널", "폭 240px · #202020 · 이름 세리프 17px · 정사각 단추 38px · 줄 46px · 장 · 최근 줄 38px", "지금 = #283152 + 3dp #8FB2F2", "300ms 왼쪽에서 / 200ms"),
    ("빈 상태 글", "제목 세리프 18px · 안내 11px 줄 1.6 · 위 34px", "—", "—"),
]


# ═══════════════════════════ 검토 ═══════════════════════════
def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과", "비고"))


HOME_REVIEW = [
    ("사용성", "누르는 크기", "띠 ≡ · 서재 · ‹ › · 알약 38px(48dp) · 「+」 50px · 정리 줄 57px · 메뉴 38px", "앱과 같음"),
    ("사용성", "글 · 대비", "띠 #EEEEEE / #283152 11.0:1 · 위 줄 #B9C3E0 7.2:1 · 무대 날짜 #A9A59D / 먹 8.1:1 · 정리 보조 #646464 / #FCFCFC 5.8:1 · 3단 #6b6b6b / #F4F1EA 4.7:1(계산)", "빛 위 글은 앱과 같은 자리 · 글자 그림자"),
    ("사용성", "흐름 · 손가락 자리", "위 아이콘 · 아래 ‹ 열기 › · 길게 = 정리 · 끝 칸 「+」 · 「무대 안」 배치 구성 앱 그대로", "흐름 변경 없음"),
    ("사용성", "동작 줄이기", "시트 · 메뉴 · 알림 = 투명도 150ms, 괘선 = 즉시, 녹는 전환 = 150ms 교차 페이드, 눌림 = 크기 대신 투명도 .8", "body.rm · prefers-reduced-motion"),
    ("난잡함", "장식 종류(한 화면)", "① 띠 · 알약 · 고리 = 3 / 정리 띠 · 2단 머리 · 행 · 괘선 알림 = 4", "무대 안 · 본문 장식 없음"),
    ("난잡함", "금 · 남청 · 보라", "① 금 0 · 남청 1(띠) · 보라 0 / 시트 보라 1(입력 포커스) / 펼침 남청 2(패널 지금 · 바로 가기 지금)", "모래시계 빛 · 바로 가기 점은 앱 표지 빛 색"),
    ("난잡함", "눈부심 반대 — 무거움", "「무대 안」 밝게: 띠 74px + 무대 527px = 화면의 97%가 어둡고 아이보리는 아래 19px뿐 → 밝은 테마인데 거의 어두운 화면, 아래 아이보리 줄이 끊긴 틈처럼 보인다(①을 직접 봄). 띠 #283152와 무대 먹의 경계는 약해 하나의 어두운 덩어리로 읽힌다(장점: 띠가 무대 머리처럼 붙음). 펼친 화면은 아이보리 0%.", "정해 주실 것 ②: 사무소만 아래 19px를 무대 먹으로(앱 「무대 안」 규칙 한 곳 바꿈) — 그리지 않음"),
    ("사용성", "덮개", "앱 덮개 검정 .32 하나로 — 무대 위 · 종이 위 모두 같은 값, 예외 없음. 남청 띠 · 먹 알약은 어두워질 뿐 탁해지지 않는다", "Backdrop.kt 59–64"),
]
LIB_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 파일 열기 · ⋮ · 「보관 1 ›」 38px · 메뉴 38px · 패널 줄 46px · 떠 있는 단추 44px · 첫 실행 단추 38px 꽉 참", "앱과 같음"),
    ("사용성", "글 · 대비", "본문 #202020 / #FCFCFC 15.9:1 · 보조 #646464 5.8:1 · 3단 #6b6b6b / #F4F1EA 4.7:1 · 금 숫자 #76685A / #F4F1EA 4.8:1 · 붉은 글 #B3261E / #FCFCFC 6.4:1 · 패널 글 #FCFCFC / #202020 15.9:1(계산)", "키트 3단 #7a7a7a(글로는 3.9:1) → #6b6b6b, #7a7a7a는 누르는 칸 테에만(3:1 넘게)"),
    ("사용성", "흐름 · 위험 단추", "요소 · 순서 · 글 앱 그대로(글자표 + 큰 제목 「서재」만 띠 안 2단 머리로) · 「영구 삭제」 오른쪽 아래 · 칠하지 않은 붉은 글", "v4_library와 같음"),
    ("사용성", "덮개", "앱 덮개 검정 .32 — 시트 · 창 · 패널이 또렷이 떠 보이고(②③④ 직접 봄) 남청 띠는 어두워질 뿐 색이 탁해지지 않는다", "Backdrop.kt 59–64"),
    ("난잡함", "장식 종류", "① 띠 · 2단 머리 · 숫자 · 괘선 · 알약 = 5 (책장 · 이어 쓰기 카드 안에는 없음)", "A(4)보다 하나 많음 — 괘선이 붓질 띠 대신"),
    ("난잡함", "금 · 남청 · 보라", "① 금: 숫자 2 + 별 3 + 쓰는 중 점 1(앱 표식) / 남청: 띠 1 / 보라 0. ③ 패널: 남청 2(띠 · 지금)", "별 · 점은 앱 상태 표식"),
    ("난잡함", "눈부심 반대 — 무거움", "띠 74px = 화면 12%. 아이보리 · 종이가 88%라 가볍다. 다만 ③ 패널을 열면 먹 띠(240px)와 남청 띠가 나란히 짙은 띠 둘 → 화면 절반이 어두움(직접 봄)", "패널은 앱 반대 색 띠 그대로 — 정해 주실 것 ③"),
]
OV_REVIEW = [
    ("사용성", "누르는 크기", "≡ · ✕ · 정사각 단추 38px · 분류 줄 47px · 패널 줄 46px · 알약 38px · 장 · 최근 줄 38px · 종류 캡슐 높이 38px", "캡슐 한 칸 폭 약 32px(40dp, 앱 값) < 38px — 앱 그대로 둠"),
    ("사용성", "글 · 대비", "분류 제목 12px · 보조 9.5px #6b6b6b / #FCFCFC 5.2:1 · 「저장됨」 #B9C3E0 / #283152 7.2:1 · 제목 20px", "—"),
    ("사용성", "흐름", "찾기 · 이어 쓰기 · 분류 · 새 문서 · 패널 · 확인 창 · 알림 순서 · 글 앱 그대로, 종류 캡슐도 한 줄 그대로", "흐름 변경 없음"),
    ("사용성", "끔 · 오류", "만들기 꺼짐 .38 · 확인 창 붉은 글 · 지울 수 없는 분류 알림 · 찾기 없음 · 검색 중", "—"),
    ("사용성", "덮개", "앱 덮개 검정 .32 — 시트 · 패널 · 확인 창 아래 띠 · 알약이 어두워질 뿐 탁해지지 않는다(②③④ 직접 봄)", "Backdrop.kt 59–64"),
    ("난잡함", "장식 종류", "① 띠 · 빈 칸 · 알약 = 3 (분류 목록은 종이 한 장 + 선만) / 시트 금 테 칸 · 캡슐", "본문 영역 장식 없음"),
    ("난잡함", "금 · 남청 · 보라", "금: 고른 종류 1 · 체크 1 / 남청: 띠 1(+ 확인 창 띠 1 또는 패널 지금 1) / 보라: 입력 포커스 1(찾기 · 시트)", "—"),
    ("난잡함", "눈부심 반대 — 무거움", "띠 12% · 나머지 아이보리 · 종이. 펼친 화면은 왼쪽 먹 패널 213px + 띠 = 화면의 약 40%가 어둡다(⑦ 직접 봄)", "패널 반대 색 띠는 앱 그대로"),
]


def notes(ref, spec, review, js, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>'
            + ref_table(ref, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))
            + '<h3 style="margin-top:18px">사양 — Compose로 옮길 값(폭 300px = 380dp, ×0.79)</h3>'
            + ref_table(spec, head=("부품", "크기 · 간격 · 글", "상태(눌림 · 고름 · 끔 · 포커스)", "움직임(ms · 이징)"))
            + '<h3 style="margin-top:18px">검토 — 사용성 · 난잡함 · 눈부심 반대</h3>' + review_table(review) + extra + js)


SECTIONS = [
    {"id": "vd-home", "nav": "사무소", "title": "사무소 — 먹 무대에 밝은 테마가 붙는 자리",
     "lede": "무대는 앱 효과 원본(실시간 유리 모래시계 · 넘기면 빛 색 · 끝 칸 빛 꺼짐 · 녹는 「열기」)을 효과 본래 바탕 그대로 띄웠다 — 밝게에서도 먹. "
             "밝은 테마가 닿는 곳은 「무대 안」 배치의 위 막대(→ 남청 띠)와 맨 아래 시스템 막대 높이(→ 아이보리), 그리고 사무소 정리 화면(→ 아이보리 + 띠 + 종이)뿐이다. "
             "아래 글(이름 · 소개 · ‹ 열기 ›)은 앱처럼 무대 안에 있어 테마를 따르지 않는다. 구성 · 글 · 순서는 Home.kt · HomeArrange.kt 그대로.",
     "items": [home_live(), home_sheet(), home_menu(), home_toast(), home_empty(), home_dark(), home_wide()],
     "notes": notes(HOME_REF, HOME_SPEC, HOME_REVIEW, HOME_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 사무소 정리의 앱 부제 「즐겨찾기 N개」를 2단 머리 위 줄로 올림(글은 앱 그대로). '
                    '② 끝 칸 「+」는 앱 둥근 유리 그대로(A의 빈 칸 사각 대신). '
                    '<b>그리지 않은 것</b> · 현상 액자 보기 · 기울기 · 판 뒤 흐림(서리유리) 설정 — 앱 효과 그대로.</p>')},
    {"id": "vd-library", "nav": "서재", "title": "서재 — 아이보리 바탕 · 종이 카드 · 남청 띠 머리",
     "lede": "v4_library 견본의 구성 · 글 · 눌러 보기를 그대로 두고 D로: 위 막대 = 전체 폭 남청 띠(2단 머리 「CIVILIGHT / 서재」 — 띠 아래에 제목을 되풀이하지 않음), 카드 · 시트 · 메뉴 = 종이, 구역 머리 = 세리프 + 괘선, "
             "확인 창 = 종이 + 남청 머리 띠, 알림 · 사이드 패널 = 앱 반대 색 띠(먹). 예시 세계는 사무소와 같다(진행 중 5 · 보관 1 · 즐겨찾기 4).",
     "items": [lib_live(), lib_sheet(), lib_drawer(), lib_delete(), lib_empty(), lib_dark(), lib_wide()],
     "notes": notes(LIB_REF, LIB_SPEC, LIB_REVIEW, LIB_JS)},
    {"id": "vd-overview", "nav": "개요", "title": "개요 — 종이 한 장 분류 목록 · 띠 머리 · 종이 시트",
     "lede": "프로젝트 첫 화면(개요) · 찾기 · 「새 문서」 시트 · 프로젝트 패널 · 분류 삭제 확인 창 · 막 만든 프로젝트 · 어둡게 · 펼친 화면. 무엇이 어디 있는지 · 순서 · 글은 Overview.kt · NewDocSheet.kt · ProjectPanel.kt 그대로 — "
             "종류 고르기도 앱처럼 한 줄 캡슐(1차 A의 4 × 2 칩 흐름 변경을 되돌림). 분류 목록은 앱의 「줄 + 머리카락 선」을 종이 한 장 안에 담았다.",
     "items": [ov_live(), ov_sheet(), ov_panel(), ov_delete(), ov_empty(), ov_dark(), ov_wide()],
     "notes": notes(OV_REF, OV_SPEC, OV_REVIEW, OV_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 「~경」 체크 · 고른 종류가 앱 보라 대신 금(변형 D 규칙 — 앱 색 바꿈). 입력 포커스는 앱 보라 그대로. ② 빈 소개의 점선 밑줄을 1px 선으로. '
                    '<b>그리지 않은 것</b> · 「프로젝트를 열 수 없어요」 오류 화면 · 분류 추가 · 편집 창 · 읽기 전용 안내.</p>')},
]
