"""4판 변형 D 「밝은 종이 우세」 — 원고 · 추리 보드 · 위키. 클래스 접두사 vd-2-.

규칙(이 변형, 변형 2차 묶음 브리프 D 절 그대로)
- 밝게가 주 화면: 바탕 #F4F1EA(아이보리) · 종이(읽는 면 · 카드 · 시트 · 메뉴 · 창) #FCFCFC + 1dp 선 rgba(0,0,0,.12) · 글 #202020 / #646464 / #6b6b6b.
- 위 막대 = 상태 줄까지 덮는 전체 폭 남청 띠 #283152(글 #EEEEEE, 2단 머리 위 줄 #B9C3E0). 화면 제목을 띠 아래에 되풀이하지 않는다.
- 어둡게(반전판): 바탕 #111111 · 판 #1a1a1a(종이 자리) · 위 막대 띠 #1E2640.
- 남청 = 위 막대 띠 · 창 제목 띠 · 지금 항목(왼쪽 3dp). 금 테 = 고름(체크 · 라디오 포함 — 앱 색 바꿈). 보라 = 보내기 · 지금 화자 · 잠김 자물쇠 · 연결 안내 테 · 입력 포커스(앱 그대로).
- 링크 = 앱 link 토큰(#3A4A8C / #8FB2F2) 그대로 — 앱 원고 · 위키의 [[링크]]는 accent(보라)가 아니라 link(남청 계열)다(Blocks.kt 208, wiki Blocks.kt 196).
- 인포박스 위 2dp 금 선(markLine #A08F7C) · 사건 시점 금 글씨 · 즐겨찾기 별 = 앱 금 그대로. 본문 영역에는 장식 없음.
- 움직임 = 눌리고 찍힘(vd.press 90 → 150) · 종이가 미끄러져 겹침(vd.slide 300, 아래 종이 .6) · 시트 300/200 · 창 250/150 · 메뉴 150 · 창 제목 띠 그어짐 300.

화면 구성 · 글 · 누르는 순서는 3판(v3_manuscript · v3_board · v3_wiki — 앱 코드와 대조해 둔 것) + 1차 vb_s2의 바로잡음(관계 연결 = 아래 시트 · 메모는 「편집」 · 문서 고르기 「문서 이름 검색」)을 따르고,
이번에 앱 코드에서 더 확인해 바로잡은 것:
- 문서 노드 고르기 줄은 체크 상자가 맨 앞(체크 → 분류 아이콘 → 제목 · 설명, 56dp), 아래는 「취소」 왼쪽 · 「N개 추가」 오른쪽, 머리 오른쪽 「전체 선택 ↔ 선택 해제」(mindmap Dialogs.kt 252–318).
- 없는 문서 노드는 제목 「없는 문서」 · 부제 「삭제된 문서」(MapLogic.kt 151–154), 할 일 넷이 끔 · 삭제만 켬(NodesScreen.kt 421–426).
- 원고 「문서 연결」 시트(Pickers.kt 153–210) · 위키 「기본 정보 · 인포박스」 시트(PageDetailScreen.kt 531–541) · 「분류 변경」 라디오 창(wiki Dialogs.kt 163–188).
- 확인 창 단추는 「취소」 + 붉은 확인 글(mindmap Dialogs.kt 325–333, Editor.kt 538–546). 노드 제거 글은 NodesScreen.kt 617–639.
- 빈 상태는 제목 + 안내 글(+ 있으면 단추)만(Components.kt 297–307) — 그림 없음.
"""
import re

from base import ic, phone, wide, IC, torn_clip
from v4_kit import art, pill, toast, ref_table
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_board as B          # 데이터만: CARDS · SEGS · PENDING
import v3_wiki as W           # 데이터만: PAGES · INFO · CATS · CAT_NAME · CAT_IC

PREFIX = "vd-2-"
USES_DM = False

_I = {
    "vd2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "vd2_sync": '<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 5v4h-4M5 19v-4h4"/>',
    "vd2_err": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.3"/>',
    "vd2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vd2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vd2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "vd2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vd2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vd2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "vd2_send": '<path d="M4 12l16-7-6 16-3-7z"/><path d="M11 14l9-9"/>',
    "vd2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "vd2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "vd2_box": '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>',
    "vd2_dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="4" y="15" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/>',
    "vd2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vd2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vd2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    "vd2_link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "vd2_linkoff": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/><path d="M4 4l16 16"/>',
    "vd2_branch": '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>',
    "vd2_sup": '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>',
    "vd2_trash": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>',
    "vd2_open": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "vd2_file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "vd2_check": '<path d="M5 12l5 5 9-10"/>',
    "vd2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
    "vd2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "vd2_fold": '<path d="M6 15l6-6 6 6"/>',
    "vd2_warn": '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5M12 17.2v.3"/>',
    "vd2_acct": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18c1.4-2.2 3.3-3.2 5.5-3.2s4.1 1 5.5 3.2"/>',
    "vd2_plus": '<path d="M12 5v14M5 12h14"/>',
    "vd2_x": '<path d="M6 6l12 12M18 6L6 18"/>',
}
for _k, _v in _I.items():
    IC.setdefault(_k, _v)

# 대비(WCAG 상대 휘도 공식으로 계산) — 검토 표(REVIEW_*)에 옮김.

CSS = r"""
/* ═════ 4판 변형 D · 원고 · 추리 보드 · 위키 (vd_s2) ═════ */
/* 밝게(주) */
.vd-2-v{--vd-bg:#F4F1EA;--vd-pp:#FCFCFC;--vd-ln:rgba(0,0,0,.12);--vd-ln2:rgba(32,32,32,.30);--vd-t1:#202020;--vd-t2:#646464;--vd-t3:#6b6b6b;
  --vd-band:#283152;--vd-bt:#EEEEEE;--vd-bs:#B9C3E0;--vd-gold:#76685A;--vd-mkl:#A08F7C;--vd-ac:#4B3AA6;--vd-acon:#FCFCFC;--vd-lk:#3A4A8C;--vd-lkb:#8FB2F2;
  --vd-cur:#ECEEF7;--vd-curbar:#3A4A8C;--vd-dg:#B3261E;--vd-press:rgba(32,32,32,.06);--vd-off:#ECE8DF;--vd-scb:#202020;--vd-sct:#EEEEEE;--vd-board:#E9E4D8;
  --vd-nt:#FCFCFC;--vd-ne:rgba(32,32,32,.30);--vd-sh:0 10px 24px rgba(40,32,20,.16);--vd-ctl:#7a7a7a;
  --v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(32,32,32,.30);--v4-pn:#FCFCFC;--v4-solid:#FCFCFC;--v4-row:#FCFCFC;--v4-in:#FCFCFC;
  --v4-gold:#76685A;--v4-danger:#B3261E}
/* 어둡게(반전판) */
.ph.dk .vd-2-v,.vd-2-v.dk{--vd-bg:#111111;--vd-pp:#1a1a1a;--vd-ln:rgba(255,255,255,.12);--vd-ln2:rgba(238,238,238,.28);--vd-t1:#EEEEEE;--vd-t2:#b4b4b4;--vd-t3:#8c8c94;
  --vd-band:#1E2640;--vd-gold:#C2AE98;--vd-ac:#C4B8F4;--vd-acon:#1E1A36;--vd-lk:#8FB2F2;--vd-lkb:#3A4A8C;--vd-cur:#283152;--vd-curbar:#8FB2F2;--vd-dg:#F2B8B5;
  --vd-press:rgba(238,238,238,.08);--vd-off:#262626;--vd-scb:#EEEEEE;--vd-sct:#202020;--vd-board:#161616;--vd-nt:#242424;--vd-ne:rgba(238,238,238,.30);--vd-sh:0 12px 28px rgba(0,0,0,.55);--vd-ctl:#8c8c8c;
  --v4-t1:#EEEEEE;--v4-t2:#b4b4b4;--v4-t3:#8c8c94;--v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(238,238,238,.28);--v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-row:#1a1a1a;--v4-in:#1a1a1a;
  --v4-gold:#C2AE98;--v4-danger:#F2B8B5}
.pf.vd-2-pg .ph.lt{background:#F4F1EA!important}
.pf.vd-2-pg .ph.dk{background:#111111!important}
.pf.vd-2-pg .ph .sbar{color:#EEEEEE!important}          /* 상태 줄은 남청 띠 위 */
.vd-2-v [hidden]{display:none!important}
.vd-2-v .tap{cursor:pointer}
.vd-2-pg.mv,.vd-2-specf.mv{border:0;background:none;border-radius:0;overflow:visible}
.vd-2-pg .rp,.vd-2-specf .rp{position:static;display:inline-block;margin-top:6px;border-radius:0}

/* ① 위 막대 = 상태 줄까지 덮는 전체 폭 남청 띠(74px = 24 상태 줄 + 50 막대 64dp) */
.vd-2-band{position:absolute;left:0;right:0;top:0;height:74px;background:var(--vd-band);z-index:2}
.vd-2-v .vd-2-top{--v4-t1:#EEEEEE;--v4-t2:#EEEEEE;--v4-t3:#B9C3E0;--v4-ln:rgba(238,238,238,.24);--v4-gold:#C2AE98;--v4-danger:#F2B8B5;z-index:3;padding-right:2px}
.vd-2-top .tt small{color:#B9C3E0;font-size:9.5px}
.vd-2-top .tt b{color:#EEEEEE}
.vd-2-top .ld,.vd-2-top .ib{color:#EEEEEE;cursor:pointer}
.vd-2-top .ib.gold{color:#C2AE98}          /* 즐겨찾기 별 — 띠 위 앱 markOnBand 자리 */
.vd-2-top .ib.ac{color:#C4B8F4}            /* 잠김 자물쇠 — 앱 accent, 띠 위 accentOnBand */
.vd-2-top .ib.on{background:rgba(238,238,238,.14)}
.vd-2-top .sv{display:inline-flex;align-items:center;gap:3px;font-size:9.5px;color:#B9C3E0;flex:none;padding:0 4px;white-space:nowrap}
.vd-2-top .sv.err{color:#F2B8B5}
.vd-2-top.w0{top:0}
.vd-2-band.w0{height:50px}

/* 종이 — 읽는 면 · 카드 · 시트 · 메뉴 · 창(밝게 #FCFCFC / 어둡게 판 #1a1a1a) */
.vd-2-paper{background:var(--vd-pp);color:var(--vd-t1);box-shadow:0 0 0 1px var(--vd-ln)}
.vd-2-sheetpp{position:absolute;left:0;right:0;z-index:1}

/* 알약(4판 키트) — 고름 = 금 테 · 눌림 = 0.97배 찍힘 · 끔 38% */
.vd-2-v .v4-pill{transition:transform .15s cubic-bezier(.2,0,0,1)}
.vd-2-v .v4-pill:active,.vd-2-v .v4-pill.prs{transform:scale(.97);transition-duration:.09s}
.vd-2-v .v4-pill.on{--b:var(--vd-gold);--t:var(--vd-t1);--f:var(--vd-pp);padding:1.5px;margin:-.5px}
.vd-2-v .v4-pill.on>span{font-weight:600}       /* 고름은 색만이 아니라 굵기로도(색각 이상 대비) */
.vd-2-v .v4-pill.off{opacity:.38;pointer-events:none}
.vd-2-v .v4-pill.sm>span{height:36px;padding:0 15px;font-size:11.5px}
.vd-2-v .v4-pill.sm>span::before,.vd-2-v .v4-pill.sm>span::after{display:none}
.vd-2-v .v4-pill:not(.pr):not(.on){--b:var(--vd-ctl);--f:var(--vd-pp)}
/* 떠 있는 주 단추(앱 CvFab = 떠 있는 종이: 흰 면 + 머리카락 테 + 옅은 그림자, 글 먹) 56dp = 44px */
.vd-2-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 3px 6px rgba(40,32,20,.18))}
.vd-2-v .v4-pill.vd-2-fab>span{height:42px;padding:0 24px}
.ph.dk .vd-2-fab{filter:drop-shadow(0 4px 10px rgba(0,0,0,.6))}
.vd-2-tb{display:inline-flex;align-items:center;min-height:38px;padding:0 10px;font-size:11.5px;color:var(--vd-t1);cursor:pointer;transition:transform .15s cubic-bezier(.2,0,0,1)}
.vd-2-tb:active{transform:scale(.97);transition-duration:.09s}

/* 메뉴(종이) — 줄 38px(48dp), 그 자리에서 150ms */
.vd-2-menu{position:absolute;z-index:6;width:190px;padding:4px 0;background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln),var(--vd-sh);transform-origin:50% 0}
.vd-2-menu.upw{transform-origin:50% 100%}
.vd-2-mi{display:flex;align-items:center;gap:10px;min-height:38px;padding:0 12px;font-size:11.5px;color:var(--vd-t1);cursor:pointer}
.vd-2-mi .ic{color:var(--vd-t2);flex:none}
.vd-2-mi:active{background:var(--vd-press)}
.vd-2-mi.dg,.vd-2-mi.dg .ic{color:var(--vd-dg)}
.vd-2-mi.off{opacity:.38;pointer-events:none}
.vd-2-mi .ck{margin-left:auto;color:var(--vd-gold);display:grid}
.vd-2-menu hr{border:0;height:1px;background:var(--vd-ln);margin:3px 0}
.vd-2-menu .ml{font-size:9.5px;color:var(--vd-t3);padding:7px 12px 2px}

/* 창 — 종이 + 남청 제목 띠(그어짐 300ms) · 단추 오른쪽 아래 */
.vd-2-dim{position:absolute;inset:0;background:rgba(32,28,20,.34);z-index:4}
.ph.dk .vd-2-dim{background:rgba(0,0,0,.6)}
.vd-2-dlg{position:absolute;left:20px;right:20px;top:50%;z-index:5;background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln),0 16px 36px rgba(40,32,20,.22);transform:translateY(-50%)}
.ph.dk .vd-2-dlg{box-shadow:0 0 0 1px var(--vd-ln),0 18px 40px rgba(0,0,0,.6)}
.vd-2-dh{position:relative;padding:10px 16px 10px;font:400 15px/1.4 var(--fsr);color:#EEEEEE}
.vd-2-dh::before{content:"";position:absolute;inset:0;background:var(--vd-band);z-index:-1}
.vd-2-dh{isolation:isolate}.vd-2-dh>span{display:block}
.vd-2-db{padding:12px 16px 0;font-size:11px;line-height:1.6;color:var(--vd-t2);white-space:pre-line}
.vd-2-da{display:flex;justify-content:flex-end;gap:8px;padding:16px 14px 12px}
.vd-2-rd{display:flex;align-items:center;gap:10px;min-height:41px;padding:0 16px;font-size:12px;color:var(--vd-t1);cursor:pointer}
.vd-2-rd .ic{color:var(--vd-t2)}

/* 시트 — 종이, 손잡이 32×3, 제목은 세리프 글(띠 없음 — 띠는 창 제목 · 스플래시만) */
.vd-2-sheet{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--vd-pp);box-shadow:0 -1px 0 var(--vd-ln),0 -10px 30px rgba(40,32,20,.12);padding:8px 16px 14px;box-sizing:border-box}
.ph.dk .vd-2-sheet{box-shadow:0 -1px 0 var(--vd-ln2),0 -12px 30px rgba(0,0,0,.5)}
.vd-2-sheet .hdl{display:block;width:32px;height:3px;background:var(--vd-ln2);margin:0 auto 12px}
.vd-2-st{font:400 17px/1.35 var(--fsr);color:var(--vd-t1);margin:0}
.vd-2-sd{font-size:11px;line-height:1.55;color:var(--vd-t2);margin:4px 0 0;white-space:pre-line}
.vd-2-gl{font-size:9.5px;color:var(--vd-t3);margin:10px 2px 3px;letter-spacing:.02em}
.vd-2-lr{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 4px;cursor:pointer;box-sizing:border-box}
.vd-2-lr+.vd-2-lr{border-top:1px solid var(--vd-ln)}
.vd-2-lr:active{background:var(--vd-press)}
.vd-2-lr .ic{color:var(--vd-t2);flex:none}
.vd-2-lr .tx{flex:1;min-width:0;font-size:12px;color:var(--vd-t1)}
.vd-2-lr .tx b{display:block;font-weight:400;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-lr .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--vd-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-lr.off{opacity:.38}

/* 입력칸(키트 .v4-in) — 포커스는 앱 그대로 보라(accentFieldColors) */
.vd-2-v .v4-in{background:var(--vd-pp);border-color:var(--vd-ctl)}
.vd-2-v .v4-in .lb{background:var(--vd-pp)}
.vd-2-v .v4-in.on{border-color:var(--vd-ac)}.vd-2-v .v4-in.on .lb{color:var(--vd-ac)}
.vd-2-find{gap:8px}.vd-2-find .ic{color:var(--vd-t2)}
.vd-2-cur{display:inline-block;width:1px;height:14px;background:var(--vd-t1);margin-left:1px;vertical-align:-2px}

/* 체크 · 라디오 = 금(앱 accent → 금, 앱 색 바꿈) */
/* vd_parts(부품 모듈)와 같은 모양: 체크 켬 = 금 채움 + 종이 ✓, 라디오 켬 = 금 고리 + 금 점, 끈 테 = #7a7a7a / #8c8c8c(비글자 3:1) */
.vd-2-ck{width:15px;height:15px;border:1.5px solid var(--vd-ctl);display:grid;place-items:center;flex:none;color:var(--vd-pp);box-sizing:border-box;transition:background-color .15s}
.vd-2-ck .ic{opacity:0}
.vd-2-ck.on{border-color:var(--vd-gold);background:var(--vd-gold)}.vd-2-ck.on .ic{opacity:1}
.vd-2-ra{width:16px;height:16px;border:1.5px solid var(--vd-ctl);border-radius:50%;flex:none;box-sizing:border-box;display:grid;place-items:center}
.vd-2-ra.on{border-color:var(--vd-gold)}.vd-2-ra.on::after{content:"";width:7px;height:7px;border-radius:50%;background:var(--vd-gold)}

/* 알림(키트 괘선 사이 알림) */
.vd-2-v .v4-toast{background:var(--vd-pp);box-shadow:var(--vd-sh)}

/* 빈 상태 — 앱 EmptyState: 제목 + 안내 글(+ 단추), 그림 없음 */
.vd-2-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:32px 25px 0}
.vd-2-empty b{font:400 17px/1.35 var(--fsr);color:var(--vd-t1)}
.vd-2-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--vd-t2)}
.vd-2-empty .v4-pill{margin-top:8px}

/* 지금 항목 = 남청 면 + 왼쪽 3dp 띠 */
.vd-2-curi{background:var(--vd-cur)!important;box-shadow:inset 3px 0 0 var(--vd-curbar)}

/* ── 움직임 토큰 ── */
@keyframes vd2-fade{from{opacity:0}to{opacity:1}}
@keyframes vd2-fadeout{from{opacity:1}to{opacity:0}}
@keyframes vd2-sheet{from{transform:translateY(100%)}to{transform:none}}
@keyframes vd2-sheetout{from{transform:none}to{transform:translateY(100%)}}
@keyframes vd2-dlg{from{opacity:0;transform:translateY(-50%) scale(.96)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vd2-band{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes vd2-menu{from{opacity:0;transform:scale(.94)}to{opacity:1;transform:none}}
@keyframes vd2-stamp{from{opacity:0;transform:scale(1.04)}to{opacity:1;transform:none}}
@keyframes vd2-slide{from{transform:translateX(100%)}to{transform:none}}
@keyframes vd2-slideout{from{transform:none}to{transform:translateX(100%)}}
@keyframes vd2-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes vd2-toast{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes vd2-node{from{opacity:0;transform:translateY(10px) scale(.97)}to{opacity:1;transform:none}}
.vd-2-v .vd-2-up{animation:vd2-sheet .3s cubic-bezier(.05,.7,.1,1) both}
.vd-2-v .vd-2-down{animation:vd2-sheetout .2s cubic-bezier(.3,0,.8,.15) both}
.vd-2-v .vd-2-dimin{animation:vd2-fade .25s linear both}
.vd-2-v .vd-2-dimout{animation:vd2-fadeout .15s linear both}
.vd-2-v .vd-2-dlg.op{animation:vd2-dlg .25s cubic-bezier(.05,.7,.1,1) both}
.vd-2-v .vd-2-dlg.op .vd-2-dh::before{animation:vd2-band .3s cubic-bezier(.05,.7,.1,1) .06s both}
.vd-2-v .vd-2-dlg.op .vd-2-dh>span{animation:vd2-stamp .15s cubic-bezier(.2,0,0,1) .3s both}
.vd-2-v .vd-2-dlg.cl{animation:vd2-fadeout .15s linear both}
.vd-2-v .vd-2-menu.op{animation:vd2-menu .15s cubic-bezier(.2,0,0,1) both}
.vd-2-v .v4-toast.op{animation:vd2-toast .2s cubic-bezier(.2,0,0,1) both}
.vd-2-v .v4-toast.op .rl{animation:vd2-rule .3s cubic-bezier(.2,0,0,1) both}
.mv.go .vd-2-upmv{animation:vd2-sheet .3s cubic-bezier(.05,.7,.1,1) both}
.mv.go .vd-2-dimmv{animation:vd2-fade .25s linear both}
.mv.go .vd-2-dlgmv{animation:vd2-dlg .25s cubic-bezier(.05,.7,.1,1) .1s both}
.mv.go .vd-2-dlgmv .vd-2-dh::before{animation:vd2-band .3s cubic-bezier(.05,.7,.1,1) .16s both}
.mv.go .vd-2-dlgmv .vd-2-dh>span{animation:vd2-stamp .15s cubic-bezier(.2,0,0,1) .4s both}
.mv.go .vd-2-nodemv{animation:vd2-node .3s cubic-bezier(.05,.7,.1,1) .1s both}
/* 종이 겹침 — 새 종이가 오른쪽에서 미끄러져 덮고, 아래 종이는 .6 */
.vd-2-stack{position:absolute;inset:0}
.vd-2-under{position:absolute;inset:0;transition:opacity .3s cubic-bezier(.05,.7,.1,1)}
.vd-2-stack.open .vd-2-under{opacity:.6}
.vd-2-over{position:absolute;inset:0;z-index:2;box-shadow:-8px 0 20px rgba(40,32,20,.14)}
.vd-2-over.in{animation:vd2-slide .3s cubic-bezier(.05,.7,.1,1) both}
.vd-2-over.out{animation:vd2-slideout .2s cubic-bezier(.3,0,.8,.15) both}
body.rm .vd-2-v *,body.rm .mv.go .vd-2-v *{animation-name:vd2-fade!important;animation-duration:1ms!important;transition-duration:0s!important}
body.rm .vd-2-v .vd-2-dlg.op,body.rm .mv.go .vd-2-dlgmv{transform:translateY(-50%)!important}
@media (prefers-reduced-motion:reduce){
 .vd-2-v .vd-2-up,.vd-2-v .vd-2-menu.op,.vd-2-v .v4-toast.op,.vd-2-v .vd-2-over.in,.mv.go .vd-2-upmv,.mv.go .vd-2-nodemv{animation:vd2-fade .15s linear both}
 .vd-2-v .vd-2-dlg.op,.mv.go .vd-2-dlgmv{animation:vd2-fade .15s linear both;transform:translateY(-50%)}
 .vd-2-v .vd-2-dlg.op .vd-2-dh::before,.mv.go .vd-2-dlgmv .vd-2-dh::before,.vd-2-v .vd-2-dlg.op .vd-2-dh>span,.mv.go .vd-2-dlgmv .vd-2-dh>span,.vd-2-v .v4-toast.op .rl{animation:none}
 .vd-2-v *{transition-duration:0s!important}}

/* ═════ 원고 ═════ */
.vd-2-body{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,0px);z-index:1}
.vd-2-bd{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:flex-end;gap:7px;padding:0 12px 10px;overflow:hidden}
.vd-2-b{position:relative;flex:none;padding:3px 4px;transition:transform .16s cubic-bezier(.2,0,0,1),box-shadow .16s,background-color .16s}
.vd-2-dl{display:flex;gap:8px;align-items:flex-start}
.vd-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px var(--vd-ln2);background:var(--vd-off);display:grid;place-items:center;font:400 12px var(--fsr);color:var(--vd-t1)}
.vd-2-av svg.art{display:block;width:100%;height:100%}
.vd-2-dl .cl{flex:1;min-width:0}
.vd-2-nm{display:block;font:600 11px/1.3 var(--fsr);color:var(--vd-t1);letter-spacing:.03em;margin:2px 0 2px}
.vd-2-tx{font-size:12.5px;line-height:1.6;color:var(--vd-t1)}
.vd-2-dr{border:1px dashed var(--vd-ln2);padding:6px 10px;font-size:11px;line-height:1.55;color:var(--vd-t2)}
.vd-2-sc{background:var(--vd-scb);color:var(--vd-sct);padding:9px 12px;font:600 12.5px/1.5 var(--fsr);letter-spacing:.01em}
.vd-2-lk{color:var(--vd-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vd-2-sc .vd-2-lk{color:var(--vd-lkb)}
.vd-2-b.lift{z-index:4;background:var(--vd-pp);transform:scale(1.01);box-shadow:0 6px 16px rgba(40,32,20,.2),0 0 0 1px var(--vd-ln)}
.ph.dk .vd-2-b.lift{box-shadow:0 6px 16px rgba(0,0,0,.6),0 0 0 1px var(--vd-ln2)}
.vd-2-b.on{outline:1px solid var(--vd-gold);outline-offset:2px}
.vd-2-b.gone{display:none}
/* 입력 묶음 — 아이보리 바탕(종이 아래 책상), 입력칸만 종이 */
.vd-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--vd-bg);box-shadow:0 -1px 0 var(--vd-ln);padding:6px 10px 9px;display:flex;flex-direction:column;gap:6px}
.vd-2-ctx{display:flex;align-items:center;gap:7px;min-height:38px;padding-left:10px;font-size:11px;color:var(--vd-t1);background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln)}
.vd-2-ctx .ic{color:var(--vd-t2);flex:none}
.vd-2-ctx b{flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-mode{display:flex;gap:4px}
.vd-2-ir{display:flex;align-items:flex-end}
.vd-2-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) .06s}
.vd-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.vd-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.5px var(--vd-ac)}
.vd-2-who .vd-2-av{width:30px;height:30px;box-shadow:none}
.vd-2-att{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1px var(--vd-ctl);color:var(--vd-t1);opacity:0;transform:scale(.6);background:var(--vd-pp)}
.vd-2-cp[data-m=dr] .vd-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.vd-2-cp[data-m=dr] .vd-2-att{opacity:1;transform:none}
.vd-2-cp[data-m=sc] .vd-2-slot{width:0}
.vd-2-cp[data-m=sc] .vd-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
.vd-2-fd{flex:1;min-width:0;background:var(--vd-ctl);padding:1px;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.vd-2-fd.on{background:var(--vd-ac)}
.vd-2-fi{min-height:36px;display:flex;align-items:center;padding:6px 18px;font-size:12px;line-height:1.45;color:var(--vd-t1);background:var(--vd-pp);
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.vd-2-fi>span{min-width:0}
.vd-2-fi .pt{color:var(--vd-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-cp[data-m=dr] .vd-2-fd{background:none;clip-path:none;padding:0;border:1px dashed var(--vd-ctl)}
.vd-2-cp[data-m=dr] .vd-2-fd.on{border-color:var(--vd-ac)}
.vd-2-cp[data-m=dr] .vd-2-fi{clip-path:none;padding:6px 12px}
.vd-2-cp[data-m=sc] .vd-2-fd{clip-path:none;padding:1.5px;background:var(--vd-t2)}
.vd-2-cp[data-m=sc] .vd-2-fi{clip-path:none;padding:6px 12px;font-family:var(--fsr);font-weight:600}
.vd-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:var(--vd-off);color:var(--vd-t3);transition:transform .15s cubic-bezier(.2,0,0,1)}
.vd-2-send.go{background:var(--vd-ac);color:var(--vd-acon);cursor:pointer}
.vd-2-send.go:active{transform:scale(.97);transition-duration:.09s}
.vd-2-menu .vd-2-av{width:24px;height:24px}
/* 장 목록 — 아이보리 위 종이 줄 */
.vd-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:8px 10px 0}
.vd-2-ch{position:relative;display:flex;align-items:center;min-height:56px;padding:6px 0 6px 12px;background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln);box-sizing:border-box;cursor:pointer;transition:transform .15s cubic-bezier(.2,0,0,1)}
.vd-2-ch+.vd-2-ch{margin-top:6px}
.vd-2-ch:active{transform:scale(.985);transition-duration:.09s}
.vd-2-ch .tx{flex:1;min-width:0}
.vd-2-ch .tx b{display:block;font:400 13.5px/1.35 var(--fsr);color:var(--vd-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-ch .tx i{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-style:normal;font-size:11px;line-height:1.45;color:var(--vd-t2);margin-top:1px}
.vd-2-ch .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--vd-t2);cursor:pointer}
/* 펼친 화면 — 프로젝트 패널 = 앱 그대로 「반대 색 띠」(lilac-raven surfaceMap navigation = inverse: 밝게 먹 #202020 / 어둡게 흰 #EEEEEE) + 편집기 */
.vd-2-pp{--vd-t1:#EEEEEE;--vd-t2:#b4b4b4;--vd-t3:#9a9a9a;--vd-ln:rgba(238,238,238,.14);--vd-pp:rgba(255,255,255,.05);--vd-cur:#283152;--vd-curbar:#8FB2F2;
  --v4-t1:#EEEEEE;--v4-t2:#b4b4b4;--v4-t3:#9a9a9a;--v4-ln2:rgba(238,238,238,.28);color:#EEEEEE}
.ph.dk .vd-2-pp{background:#EEEEEE;--vd-t1:#202020;--vd-t2:#646464;--vd-t3:#6b6b6b;--vd-ln:rgba(0,0,0,.12);--vd-pp:rgba(0,0,0,.04);--vd-cur:#ECEEF7;--vd-curbar:#3A4A8C;
  --v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln2:rgba(32,32,32,.3);color:#202020}
.vd-2-pp{position:absolute;left:0;top:0;bottom:0;width:213px;background:#202020;padding:12px 8px 8px;display:flex;flex-direction:column;box-sizing:border-box;z-index:2}
.vd-2-pp .hd{padding:0 6px 8px;border-bottom:1px solid var(--vd-ln);margin-bottom:8px}
.vd-2-pp .hd small{display:block;font:400 9.5px/1.3 var(--fsr);color:var(--vd-t3)}
.vd-2-pp .hd b{display:block;font:400 16px/1.3 var(--fsr);color:var(--vd-t1)}
.vd-2-pp .sq{display:flex;gap:5px;margin-bottom:6px}
.vd-2-pp .sq span{flex:1;height:38px;display:grid;place-items:center;background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln);color:var(--vd-t2)}
.vd-2-pp .v4-in{min-height:38px;gap:8px;margin-bottom:4px;background:var(--vd-pp)!important}
.vd-2-pi{display:flex;align-items:center;gap:9px;min-height:38px;padding:0 8px;font-size:11px;color:var(--vd-t1)}
.vd-2-pi .ic{color:var(--vd-t2);flex:none}
.vd-2-pi .n{width:14px;text-align:right;font:300 13px var(--fd);color:var(--vd-t2);flex:none}
.vd-2-pi .w{margin-left:auto;font-size:9.5px;color:var(--vd-t2);display:flex;align-items:center;gap:4px}
.vd-2-pi .w::before{content:"";width:7px;height:7px;border-radius:50%;border:1.2px solid #C2AE98;background:transparent;box-sizing:border-box}   /* 쓰는 중 점 — 띠 위 앱 markOnBand */
.vd-2-pi .t{margin-left:auto;font-size:9.5px;color:var(--vd-t2)}
.vd-2-pp .lb{font-size:9.5px;color:var(--vd-t3);margin:8px 8px 2px}
.vd-2-pp .sc2{flex:1;min-height:0;overflow:hidden}
.vd-2-pp .ft{margin-top:auto;border-top:1px solid var(--vd-ln);padding-top:2px}
.vd-2-ed{position:absolute;left:213px;right:0;top:0;bottom:0}

/* ═════ 추리 보드 — 밝은 판 위 단서판 종이(찢긴 쪽지 · 흰 테 사진 · 양 끝 원 점선)는 여기에만 ═════ */
.vd-2-cv{position:absolute;left:0;right:0;top:74px;bottom:0;background:var(--vd-board);overflow:hidden}
.vd-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.vd-2-ln path{fill:none;stroke:rgba(32,32,32,.58);stroke-width:1.1;stroke-dasharray:1.6 2.4}
.vd-2-ln circle{fill:var(--vd-board);stroke:rgba(32,32,32,.7);stroke-width:1}
.vd-2-ln text{font:9.5px var(--fs);fill:var(--vd-lk);paint-order:stroke;stroke:var(--vd-board);stroke-width:3px;stroke-linejoin:round}
.ph.dk .vd-2-ln path{stroke:rgba(238,238,238,.5)}.ph.dk .vd-2-ln circle{stroke:rgba(238,238,238,.65)}
.vd-2-ln .new path,.vd-2-ln .new circle{clip-path:inset(0 100% 0 0);transition:clip-path .45s cubic-bezier(.2,0,0,1)}
.vd-2-ln .new text{opacity:0;transition:opacity .2s}
.ph.linked .vd-2-ln .new path,.ph.linked .vd-2-ln .new circle{clip-path:inset(0 0 0 0)}
.ph.named .vd-2-ln .new text{opacity:1}
.vd-2-c{position:absolute;cursor:pointer;filter:drop-shadow(0 1px 1px rgba(40,32,20,.22)) drop-shadow(1px 3px 5px rgba(40,32,20,.14));transition:transform .15s cubic-bezier(.2,0,0,1)}
.ph.dk .vd-2-c{filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.6)) drop-shadow(1px 4px 6px rgba(0,0,0,.4))}
.vd-2-c:active{transform:scale(.97);transition-duration:.09s}
.vd-2-e{position:absolute;inset:0;background:var(--vd-ne)}        /* 쪽지 가장자리 선 겹 */
.vd-2-n{position:absolute;inset:1px;background:var(--vd-nt);color:var(--vd-t1);padding:9px 10px 8px;font-size:11px;line-height:1.4;box-sizing:border-box}
.vd-2-n .k{display:block;font-size:9.5px;color:var(--vd-t2);margin-bottom:2px}
.vd-2-n .ft{position:absolute;right:9px;bottom:6px;font-size:9.5px;color:var(--vd-t2)}
.vd-2-p{position:absolute;inset:0;background:var(--vd-nt);padding:4px 4px 0;box-shadow:0 0 0 1px var(--vd-ne)}
.vd-2-p svg.art{display:block;width:100%}
.vd-2-p .cp{display:block;padding:3px 2px 0;font-size:11px;line-height:1.25;color:var(--vd-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-p .cp i{font-style:normal;color:var(--vd-t2);font-size:9.5px;margin-left:4px}
.vd-2-c .sel{position:absolute;inset:-5px;border:1px solid var(--vd-gold);opacity:0;transition:opacity .12s;pointer-events:none}
.vd-2-c.on .sel{opacity:1}
.vd-2-c.on{transform:translateY(-2px)}
.vd-2-c.miss{filter:none}
.vd-2-c.miss .vd-2-p{background:none;box-shadow:none;outline:1px dashed var(--vd-ln2);outline-offset:-1px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;color:var(--vd-t2)}
.vd-2-c.miss .vd-2-p .cp{text-align:center;color:var(--vd-t2)}
.vd-2-fit{position:absolute;right:8px;top:8px;z-index:2}
.vd-2-stale{position:absolute;left:8px;top:8px;z-index:2}
.vd-2-acts{position:absolute;left:8px;right:8px;bottom:10px;z-index:5;padding:7px;background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln),var(--vd-sh)}
.vd-2-acts .hd{font-size:11px;color:var(--vd-t1);font-weight:600;padding:0 4px 6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-acts .rw{display:flex;gap:4px}
.vd-2-ac{flex:1;height:46px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:9.5px;color:var(--vd-t1);background:var(--vd-bg);box-shadow:inset 0 0 0 1px var(--vd-ln);cursor:pointer;transition:transform .15s cubic-bezier(.2,0,0,1)}
.vd-2-ac .ic{color:var(--vd-t2)}
.vd-2-ac.pr{background:var(--vd-t1);color:var(--vd-pp);box-shadow:none}.vd-2-ac.pr .ic{color:var(--vd-pp)}
.vd-2-ac.off{opacity:.38;pointer-events:none}
.vd-2-ac:active,.vd-2-ac.prs{transform:scale(.97);transition-duration:.09s}
/* 연결 안내 — 앱 그대로 보라 테(「지금 · 나의 동작」) */
.vd-2-hint{position:absolute;left:10px;right:10px;top:84px;z-index:4;display:flex;align-items:center;gap:6px;padding:4px 4px 4px 12px;min-height:44px;box-sizing:border-box;background:var(--vd-pp);box-shadow:inset 0 0 0 1px var(--vd-ac),var(--vd-sh);font-size:11.5px;color:var(--vd-t1)}
.vd-2-hint span{flex:1}
.vd-2-pair{display:flex;align-items:center;gap:8px;font:400 13px/1.3 var(--fsr);color:var(--vd-t1);margin-top:10px}
.vd-2-pair i{font-style:normal;color:var(--vd-t2)}
.vd-2-sheet .v4-in{margin-top:16px}
.vd-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
.vd-2-ft{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.vd-2-side{position:absolute;right:0;top:50px;bottom:0;width:214px;background:var(--vd-pp);box-shadow:-1px 0 0 var(--vd-ln);padding:12px 0;box-sizing:border-box}
.vd-2-side .hd{display:flex;gap:9px;align-items:center;padding:0 12px}
.vd-2-side .hd .ic{color:var(--vd-t2);flex:none}
.vd-2-side .hd b{display:block;font:400 17px/1.3 var(--fsr);color:var(--vd-t1)}
.vd-2-side .hd i{display:block;font-style:normal;font-size:9.5px;color:var(--vd-t2)}
.vd-2-side .acol{display:grid;gap:6px;margin:12px 10px}
.vd-2-side .acol .v4-pill>span{justify-content:flex-start}
.vd-2-side .vd-2-gl{margin:6px 12px 2px}
.vd-2-cn{display:flex;align-items:center;min-height:38px;padding:0 2px 0 12px;border-top:1px solid var(--vd-ln);font-size:11px;color:var(--vd-t1)}
.vd-2-cn .ar{width:16px;color:var(--vd-t2)}.vd-2-cn b{flex:1;font-weight:600}.vd-2-cn .l{color:var(--vd-lk);font-size:9.5px}
.vd-2-cn .ed{width:38px;height:38px;display:grid;place-items:center;color:var(--vd-t2)}

/* ═════ 위키 ═════ */
.vd-2-pg2{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:10px 13px 0}
.vd-2-chipr{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;margin:10px -13px 10px;padding:1px 13px}
.vd-2-chipr::-webkit-scrollbar{display:none}
.vd-2-chipr .v4-pill>span{font:400 11.5px/1 var(--fs);padding:0 15px;gap:4px}
.vd-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.vd-2-card{min-height:118px;padding:9px 9px 7px;display:flex;flex-direction:column;gap:3px;background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln);cursor:pointer;box-sizing:border-box;transition:transform .15s cubic-bezier(.2,0,0,1)}
.vd-2-card:active,.vd-2-card.prs{transform:scale(.97);transition-duration:.09s}
.vd-2-card .hd{display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--vd-t2)}
.vd-2-card .ti{display:flex;align-items:center;gap:3px;font:400 13.5px/1.3 var(--fsr);color:var(--vd-t1);margin-top:2px}
.vd-2-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-card .ds{font-size:11px;line-height:1.4;color:var(--vd-t2);height:31px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vd-2-card .af{display:flex;align-items:center;gap:3px;font-size:9.5px;color:var(--vd-t3);height:15px;margin-top:auto}
.vd-2-pt{flex:none;line-height:0;box-shadow:0 0 0 1px var(--vd-ln2)}
.vd-2-pt svg.art{display:block}
.vd-2-bdg{flex:none;width:25px;height:25px;display:grid;place-items:center;box-shadow:inset 0 0 0 1px var(--vd-ln2);color:var(--vd-t2)}
.vd-2-fav{color:var(--vd-gold);flex:none;display:inline-grid}
.vd-2-wempty{grid-column:1/-1}
.vd-2-dc{position:absolute;inset:0;overflow:hidden;padding:12px 14px 0}
.vd-2-head{display:flex;gap:12px;align-items:flex-start}
.vd-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.vd-2-head h3{margin:0;display:flex;align-items:center;gap:5px;font:400 21px/1.25 var(--fd);color:var(--vd-t1)}
.vd-2-sb{font-size:11.5px;line-height:1.45;color:var(--vd-t2)}
.vd-2-aff{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:var(--vd-t2)}
.vd-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.vd-2-tag{font-size:9.5px;color:var(--vd-t2);box-shadow:inset 0 0 0 1px var(--vd-ln2);padding:2px 9px;border-radius:0}
/* 인포박스 — 앱 그대로 위 2dp 금 선(markLine) + 머리카락 테 */
.vd-2-ib{position:relative;margin-top:12px;background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln);border-top:2px solid var(--vd-mkl)}
.vd-2-ib .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid var(--vd-ln);font-size:11px;color:var(--vd-t1)}
.vd-2-ib .r:first-of-type{border-top:0}
.vd-2-ib .r.lkr{min-height:38px}
.vd-2-ib .r i{font-style:normal;font-size:9.5px;color:var(--vd-t2);width:66px;flex:none}
.vd-2-ib .r.mk span{color:var(--vd-gold);font-weight:600}
.vd-2-ibh{display:flex;align-items:center;gap:9px;padding:9px 11px;background:#F4F1EA;border-bottom:1px solid var(--vd-ln)}
.ph.dk .vd-2-ibh{background:#262319}
.vd-2-ibh b{display:block;font:400 15px/1.25 var(--fd);color:var(--vd-t1)}
.vd-2-ibh small{display:block;font:600 9.5px var(--fsr);color:var(--vd-gold);margin-top:1px}
.vd-2-ibh .bx{width:28px;height:28px;display:grid;place-items:center;box-shadow:inset 0 0 0 1px var(--vd-gold);color:var(--vd-gold);flex:none}
.vd-2-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;border-bottom:1px solid var(--vd-ln2);font:400 16px/1.3 var(--fsr);color:var(--vd-t1)}
.vd-2-sec .no{margin-right:7px}.vd-2-sec .tx{flex:1}
.vd-2-sec .fo{width:38px;height:38px;display:grid;place-items:center;color:var(--vd-t2);margin-right:-8px}
.vd-2-pp2{font-size:12px;line-height:1.65;color:var(--vd-t1);margin:8px 0 0}
.vd-2-fn{color:var(--vd-lk);font-size:9.5px;vertical-align:super;font-weight:600}
.vd-2-qt{display:flex;gap:11px;margin-top:10px}
.vd-2-qt::before{content:"";width:2.5px;flex:none;background:var(--vd-ln2)}
.vd-2-qt div{font:400 12.5px/1.6 var(--fsr);color:var(--vd-t1)}
.vd-2-qt small{display:block;font:9.5px var(--fs);color:var(--vd-t2);margin-top:3px}
.vd-2-h{font:400 16px/1.3 var(--fsr);color:var(--vd-t1);margin:16px 0 4px}
.vd-2-h.s{font-size:13px;color:var(--vd-t2);margin-top:10px}
.vd-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:var(--vd-t1);padding:5px 0;border-top:1px solid var(--vd-ln)}
.vd-2-fl b{color:var(--vd-lk);font-weight:600;width:30px;flex:none}
.vd-2-rl{display:flex;align-items:center;min-height:38px;border-top:1px solid var(--vd-ln);gap:10px;cursor:pointer}
.vd-2-rl .n{flex:1;font:400 12.5px var(--fsr);color:var(--vd-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-2-rl .l{font-size:11px;color:var(--vd-lk)}
.vd-2-ev{display:flex;gap:8px;min-height:38px;border-top:1px solid var(--vd-ln);padding:6px 0;align-items:flex-start}
.vd-2-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:var(--vd-gold);line-height:1.4}
.vd-2-ev .n{font:400 12.5px/1.3 var(--fsr);color:var(--vd-t1)}
.vd-2-ev .n small{display:block;font:9.5px var(--fs);color:var(--vd-t2);margin-top:2px}
.vd-2-hs .v4-in{margin-top:14px}
.vd-2-ie{display:flex;gap:6px;align-items:center;padding:8px 10px 0}
.vd-2-ie .v4-in{flex:1;margin:0!important;min-height:38px}
.vd-2-ie .ic{color:var(--vd-t2);flex:none}
.vd-2-wl{position:absolute;left:0;top:0;bottom:0;right:244px;overflow:hidden;padding:14px 24px 0 22px}
.vd-2-wr{position:absolute;right:0;top:0;bottom:0;width:244px;box-shadow:-1px 0 0 var(--vd-ln);padding:12px 12px 0;overflow:hidden;box-sizing:border-box}
.vd-2-wr .vd-2-ib{margin-top:0}
.vd-2-wr .vd-2-h{margin:10px 0 2px}.vd-2-wr .vd-2-h.s{margin-top:6px}

/* ═════ 부품 상태 판(사양) ═════ */
figure.pf.vd-2-specf{width:300px}
.vd-2-spec{width:300px;box-sizing:border-box;background:#F4F1EA;color:#202020;padding:12px 12px 14px;border-radius:0;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.vd-2-spec.dk{background:#111111;color:#EEEEEE;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.vd-2-spec .sl{font-size:9.5px;color:var(--vd-t3);margin:10px 0 5px;letter-spacing:.02em}
.vd-2-spec .sl:first-child{margin-top:0}
.vd-2-spec .sr{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.vd-2-spec .cap{display:block;font-size:9px;color:var(--vd-t3);margin-top:3px;text-align:center}
.vd-2-spec .cell{display:flex;flex-direction:column;align-items:center}
.vd-2-spec .sw{display:flex;align-items:center;gap:8px;font-size:10px;line-height:1.35;margin-top:4px}
.vd-2-spec .sw i{width:24px;height:24px;flex:none;box-shadow:inset 0 0 0 1px rgba(128,128,128,.4)}
.vd-2-spec .bar{position:relative;display:flex;align-items:center;height:38px;padding:0 8px;background:#283152;color:#EEEEEE;gap:10px;font-size:9.5px}
.vd-2-spec .pap{padding:8px 10px;background:var(--vd-pp);box-shadow:0 0 0 1px var(--vd-ln)}
.vd-2-brel .vd-2-ln .new path,.vd-2-brel .vd-2-ln .new circle{clip-path:none}.vd-2-brel .vd-2-ln .new text{opacity:1}
"""

# ───────── 공통 ─────────
SAVE = {"저장됨": ("vd2_cloud", ""), "저장 중": ("vd2_sync", ""), "저장 실패": ("vd2_err", "err")}


def save_html(state="저장됨"):
    i, c = SAVE[state]
    return f'<span class="sv{(" " + c) if c else ""}">{ic(i, 13, 1.5)}{state}</span>'


def tbar(title, small="", lead="menu", right=(), save=None, wide_=False):
    """위 막대 = 상태 줄까지 덮는 전체 폭 남청 띠 + 2단 머리(앱 글만). right 항목 = 이름 또는 (이름, 클래스, 속성)."""
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    sv = save_html(save) if save else ""
    rt = ""
    for r in right:
        r = tuple(r) if isinstance(r, tuple) else (r,)
        name, cls, attrs = r[0], (r[1] if len(r) > 1 else ""), (r[2] if len(r) > 2 else "")
        rt += f'<span class="ib{(" " + cls) if cls else ""}" {attrs}>{ic(name, 18, 1.5)}</span>'
    w = " w0" if wide_ else ""
    return (f'<div class="vd-2-band{w}"></div>'
            f'<div class="v4-top vd-2-top{w}">{ld}<span class="tt">{sm}<b>{title}</b></span>{sv}{rt}</div>')


def fig(body, dark=False, cls="", label="", sub=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vd-2-pg{(' ' + cls) if cls else ''}", label=label, sub=sub)


def wfig(body, label, sub, h=460, dark=False):
    return wide(body, "ink", dark, label=label, sub=sub, h=h).replace('class="pf wide"', 'class="pf wide v4 v4g-ink vd-2-pg"', 1)


def wrap(inner, cls=""):
    return f'<div class="v4-v v4-s vd-2-v{(" " + cls) if cls else ""}">{inner}</div>'


def mi(label, icon, cls="", attrs="", end=""):
    return f'<div class="vd-2-mi{(" " + cls) if cls else ""}" {attrs}>{ic(icon, 17, 1.5)}<span>{label}</span>{end}</div>'


def empty(title, body, action=""):
    """앱 EmptyState(Components.kt 297–307): 제목 + 안내 글 (+ 단추). 그림 없음."""
    return f'<div class="vd-2-empty"><b>{title}</b><p>{body}</p>{action}</div>'


def dialog(title, body, acts, cls="", hidden=False, style=""):
    """창 — 종이 + 남청 제목 띠(vd.band). 단추는 오른쪽 아래(앱 그대로)."""
    h = " hidden" if hidden else ""
    st = f' style="{style}"' if style else ""
    bd = f'<div class="vd-2-db" data-pv>{body}</div>' if body else ""
    return (f'<div class="vd-2-dlg{(" " + cls) if cls else ""}"{h}{st}><div class="vd-2-dh"><span>{title}</span></div>{bd}'
            f'<div class="vd-2-da">{acts}</div></div>')


def dim(cls="", hidden=False):
    return f'<div class="vd-2-dim{(" " + cls) if cls else ""}"{" hidden" if hidden else ""}></div>'


def sheet(inner, cls="", style="", hidden=False):
    st = f' style="{style}"' if style else ""
    return f'<div class="vd-2-sheet{(" " + cls) if cls else ""}"{st}{" hidden" if hidden else ""}><span class="hdl"></span>{inner}</div>'


def lrow(title, sub="", icon=None, lead="", cls="", attrs=""):
    i = ic(icon, 18, 1.5) if icon else ""
    s = f"<i>{sub}</i>" if sub else ""
    return f'<div class="vd-2-lr{(" " + cls) if cls else ""}" {attrs}>{lead}{i}<span class="tx"><b>{title}</b>{s}</span></div>'


def ck(on=False):
    return f'<span class="vd-2-ck{" on" if on else ""}">{ic("vd2_check", 11, 2.4)}</span>'


def ra(on=False):
    return f'<span class="vd-2-ra{" on" if on else ""}"></span>'


def replay():
    return '<button class="rp" type="button">다시 보기</button>'


def spec(inner, label, sub="", dark=False, cls=""):
    d = " dk" if dark else ""
    return (f'<figure class="pf vd-2-specf{(" " + cls) if cls else ""}"><div class="v4-v vd-2-v vd-2-spec{d}">{inner}</div>'
            f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption></figure>')


def table(rows, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것")):
    return ref_table(rows, head=head)


def tables(ref, sp, rv):
    return ('<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(ref)
            + '<h3 style="margin-top:16px">사양 — dp · sp · ms</h3>' + table(sp, head=("부품 · 상태", "치수(dp → 틀 px)", "글(sp)", "움직임(ms · 이징)"))
            + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함</h3>' + table(rv, head=("갈래", "항목", "결과", "비고")))


# ═════════════════════ 원고 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT
CHAPTERS = M.CHAPTERS


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="vd-2-av"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="vd-2-lk">\1</span>', t)


def block(b, cls=""):
    """대사 = 초상 · 이름 · 글만(Blocks.kt 178–184 — 역할 칸 없음). 지침 = 점선 테 · 장면 = 반대 색 띠(앱 그대로)."""
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="vd-2-dl">{av(who)}<div class="cl"><span class="vd-2-nm">{who}</span>'
                 f'<div class="vd-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="vd-2-dr">{linked(text)}</div>'
    else:
        inner = f'<div class="vd-2-sc">{linked(text)}</div>'
    return f'<div class="vd-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def body_blocks(lift=None, sel=None, style=""):
    out = []
    for b in BLOCKS:
        cls = " ".join(c for c, on in (("lift", b[0] == lift), ("on", b[0] == sel)) if on)
        out.append(block(b, cls))
    return f'<div class="vd-2-bd" style="{style}">{"".join(out)}</div>'


def ed_head(title="사라진 은 식기", save="저장됨"):
    return tbar(title, small="원고", lead="back", save=save)


def ed_body(inner, cb):
    """읽는 면 = 종이 한 장(위 막대 띠 아래부터 입력 묶음 위까지)."""
    return f'<div class="vd-2-body vd-2-paper" style="--cb:{cb}px">{inner}</div>'


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}
CB = 98


def composer(mode="dl", who="리안", ctx=None, text=None, focus=False):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="vd-2-ctx">{ic("pen" if k == "edit" else "vd2_ins", 15, 1.5)}<b>{label}</b>{pill(act, cls="sm")}</div>'
    modes = "".join(pill(n, cls="sm" + (" on" if m == mode else ""), attrs=f'data-m="{m}"') for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    if text:
        fd = f'<span>{text}<span class="vd-2-cur"></span></span>'
    elif focus:
        fd = f'<span><span class="vd-2-cur"></span></span><span class="pt">{ph}</span>'
    else:
        fd = f'<span class="pt">{ph}</span>'
    send = "vd-2-send go" if text else "vd-2-send"
    return (f'<div class="vd-2-cp" data-m="{mode}">{c}<div class="vd-2-mode">{modes}</div>'
            f'<div class="vd-2-ir"><div class="vd-2-slot"><span class="vd-2-who" data-a="who">{av(who)}</span>'
            f'<span class="vd-2-att" data-a="att">{ic("clip", 18, 1.5)}</span></div>'
            f'<div class="vd-2-fd{" on" if (focus or text) else ""}"><div class="vd-2-fi">{fd}</div></div><span class="{send}">{ic("vd2_send", 17, 1.5)}</span></div></div>')


def block_menu():
    rows = (mi("수정", "pen", attrs='data-a="edit"')
            + mi("대사로 변경", "vd2_swap", "to-dl") + mi("지침으로 변경", "vd2_swap", "to-dr") + mi("장면으로 변경", "vd2_swap", "to-sc")
            + mi("위로 옮기기", "vd2_up") + mi("아래로 옮기기", "vd2_down") + mi("아래에 삽입", "vd2_ins")
            + "<hr>" + mi("삭제", "vd2_trash", "dg", attrs='data-a="del"'))
    return f'<div class="vd-2-menu vd-2-bm" hidden>{rows}</div>'


def speaker_menu(current="리안", hidden=False, style=""):
    def person(n):
        c = f'<span class="ck">{ic("vd2_check", 15, 1.8)}</span>' if n == current else '<span class="ck"></span>'
        return f'<div class="vd-2-mi" data-who="{n}">{av(n, 24)}<span>{n}</span>{c}</div>'
    rows = ('<div class="ml">이 장의 화자 · 최근 쓴 순</div>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<hr><div class="ml">인물</div>' + person("왕비 엘리너")
            + '<hr>' + mi("이름 없음", "vd2_noname", attrs='data-who=""') + mi("새 인물…", "vd2_padd"))
    st = f' style="{style}"' if style else ""
    return f'<div class="vd-2-menu vd-2-spk upw{"" if hidden else " op"}"{st}{" hidden" if hidden else ""}>{rows}</div>'


def ed_live():
    b = wrap(ed_head() + ed_body(body_blocks(), CB) + composer("dl", "리안")
             + speaker_menu(hidden=True, style=f"left:6px;bottom:{CB - 44}px"))
    return fig(b, cls="vd-2-mlive",
               label="① 장 편집기 — 밝게(주 화면) · 대사 · 지침 · 장면 (눌러 보기)",
               sub="위 막대 = 상태 줄까지 덮는 남청 띠 #283152(← · 작은 「원고」 #B9C3E0 / 장 제목 #EEEEEE 15px · 저장됨). 읽는 면은 띠 바로 아래부터 종이 #FCFCFC 한 장, 입력 묶음은 아이보리 #F4F1EA 책상 위에 입력칸만 종이. "
                   "아래 「대사 · 지침 · 장면」(고름 = 금 테)을 누르면 왼쪽 칸(화자 초상 → 문서 연결 클립 → 없음) · 입력칸 모양 · 자리 글이 앱 그대로 바뀌고, 대사일 때 초상(보라 고리 = 지금 화자, 앱 그대로)을 누르면 화자 메뉴가 위로 펴진다(150ms). "
                   "알약은 누르면 0.97배로 찍혔다 놓인다(90 → 150ms). 대사 = 초상 28px(36dp) · 이름 11px · 글 12.5px(16sp)만 — 역할 칸 없음.")


def ed_menu():
    dlg = (dim("vd-2-dimin", hidden=True)
           + dialog("블록을 삭제할까요?", f"「{M.preview(BLOCKS[2])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.",
                    pill("취소", attrs='data-a="no"') + pill("삭제", "dg", attrs='data-a="yes"'), cls="vd-2-del", hidden=True))
    tst = toast("블록을 삭제했어요", action="되돌리기", style=f"bottom:{CB + 10}px").replace('class="v4-toast', 'hidden class="v4-toast', 1)
    b = wrap(ed_head() + ed_body(body_blocks(), CB) + composer("dl", "리안") + block_menu() + dlg + tst)
    return fig(b, cls="vd-2-mdm",
               label="② 메뉴 — 블록을 길게 → 블록 메뉴(열린 채 시작) → 삭제 → 되돌리기 (눌러 보기)",
               sub="블록을 0.45초 누르면(마우스는 오른쪽 단추도) 그 블록이 살짝 들리고(종이 · 그림자 · 1.01배, 앱 그대로) 종이 메뉴가 그 자리에서 150ms 펴진다: 수정 · (지금 종류 빼고) ○○로 변경 · 위로 · 아래로 옮기기 · 아래에 삽입 · 괘선 · 삭제(붉은 글). 줄 38px(48dp). "
                   "아래 자리가 모자라면 위로 펴진다. 「삭제」 → 남청 띠가 그어지는 확인 창 → 괘선 사이 알림 + 「되돌리기」(6초).")


def doc_link_sheet(cls="vd-2-upmv"):
    pages = [("에드먼드 그레이", "인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.", "person"),
             ("궁전 시종단", "세력 · 궁전 살림을 맡은 시종들.", "shield"),
             ("동쪽 회랑", "장소 · 식기장으로 이어지는 복도.", "place"),
             ("리안", "인물 · 왕궁에 불려 온 탐정.", "person")]
    rows = "".join(lrow(t, s, icon=i) for t, s, i in pages)
    chs = lrow("연회의 밤", "장 · 블록 31", icon="book") + lrow("동쪽 회랑", "장 · 블록 12", icon="book")
    inner = ('<p class="vd-2-st">문서 연결</p>'
             '<p class="vd-2-sd">선택한 문서 이름이 [[이름]]으로 들어가요. 블록에서 누르면 그 문서가 열려요.</p>'
             f'<div class="v4-in vd-2-find" style="margin-top:10px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
             f'<div class="vd-2-gl">위키</div>{rows}<div class="vd-2-gl">원고</div>{chs}')
    return sheet(inner, cls=cls, style="top:150px")


def ed_sheet():
    b = wrap(ed_head() + ed_body(body_blocks(), CB) + composer("dr", "리안") + dim("vd-2-dimmv") + doc_link_sheet())
    return fig(b, cls="mv",
               label="③ 시트 — 지침에서 클립 → 「문서 연결」",
               sub="지침 · 장면 쪽 클립(앱 그대로)을 누르면 종이 시트가 300ms 강조 감속으로 올라온다(깔림 250ms 투명도, 닫힘 200ms 강조 가속). 제목은 세리프 17px 글만 — 남청 띠는 창 제목에만 쓴다. "
                   "안내 한 줄 · 「문서 이름 검색」 · 묶음 머리 「위키」 · 「원고」 + 줄 46px(분류 아이콘 · 제목 · 「분류 · 한 줄 설명」 / 「장 · 블록 N」) — 글과 순서는 Pickers.kt 172–206 그대로. " + replay())


def ed_dialog():
    b = wrap(ed_head() + ed_body(body_blocks(lift="b1"), CB) + composer("dl", "리안") + dim("vd-2-dimmv")
             + dialog("블록을 삭제할까요?", f"「{M.preview(BLOCKS[2])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.",
                      pill("취소") + pill("삭제", "dg"), cls="vd-2-dlgmv"))
    return fig(b, cls="mv",
               label="④ 확인 창 — 제목 띠가 왼→오로 그어짐",
               sub="(새 효과) 창은 250ms 강조 감속으로 0.96배 → 1배 + 투명도, 60ms 뒤 제목 띠 #283152가 왼쪽에서 오른쪽으로 300ms 그어지고(vd.band — 창 제목과 스플래시에만) 제목 글이 150ms 찍힌다(1.04배 → 1배, vd_parts와 같은 값). 닫힘 150ms 투명도. "
                   "종이 창 · 1dp 선 · 본문 11px #646464 · 단추 「취소」 / 「삭제」(붉은 글)는 오른쪽 아래 그대로(Editor.kt 538–546). 앱 글단추 자리를 4판 육각 알약 38px로. " + replay())


def ms_empty():
    b = wrap(tbar("원고", lead="menu", save="저장됨")
             + '<div class="vd-2-ls">' + empty("아직 장이 없어요", "오른쪽 아래 +를 눌러 첫 장을 쓰세요. 장 제목은 나중에 언제든 수정할 수 있어요.") + '</div>'
             + pill("새 장", icon="plus", cls="vd-2-fab"))
    return fig(b, label="⑤ 빈 상태 — 장이 없는 원고",
               sub="앱 EmptyState 그대로 제목(세리프 17px · 22sp) + 안내 11px(14sp), 위 가운데 정렬(Manuscript.kt 111–116). 그림 · 아이콘을 더하지 않는다. "
                   "떠 있는 「새 장」 = 앱 CvFab처럼 종이 면 + 머리카락 테 + 옅은 그림자 + 먹 글(채운 먹 · 보라가 아님 — 앱 주석: 먹 채움은 이어 쓰기 · 보내기에 양보).")


def ch_rows():
    out = []
    for i, (t, s) in enumerate(CHAPTERS):
        out.append(f'<div class="vd-2-ch" data-i="{i}"><span class="tx"><b>{t}</b><i>{s}</i></span>'
                   f'<span class="mo" aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></div>')
    return "".join(out)


def ms_list():
    under = ('<div class="vd-2-under">' + tbar("원고", lead="menu", save="저장됨") + f'<div class="vd-2-ls">{ch_rows()}</div>'
             + pill("새 장", icon="plus", cls="vd-2-fab") + '</div>')
    over = ('<div class="vd-2-over" hidden>' + tbar("사라진 은 식기", small="원고", lead="back", save="저장됨",
                                                     ).replace('class="ld"', 'class="ld" data-a="back"', 1)
            + ed_body(body_blocks(), CB) + composer("dl", "리안") + '</div>')
    b = wrap(f'<div class="vd-2-stack">{under}{over}</div>')
    return fig(b, cls="vd-2-mslide",
               label="⑥ 장 목록 → 장 열기 — 종이가 미끄러져 겹침 (눌러 보기)",
               sub="아이보리 바탕 위 종이 줄(56px · 제목 세리프 13.5px · 「블록 N · 마지막 줄」 두 줄 11px · ⋮ 38px). 줄은 누르면 0.985배(넓은 줄이라 찍힘을 줄임). "
                   "줄을 누르면 (새 효과) 장 편집기 종이가 오른쪽에서 300ms 강조 감속으로 미끄러져 덮고 아래 목록은 투명도 .6(vd.slide), ← 는 200ms 강조 가속으로 빠진다. 동작 줄이기면 즉시.")


def ed_dark():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = wrap(ed_head(save="저장 중") + ed_body(body_blocks(sel="b5", style="padding-bottom:12px"), CB + 44)
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt))
    return fig(b, dark=True,
               label="⑦ 어둡게(반전판) — 블록 메뉴 「수정」 뒤",
               sub="같은 문법을 먹 위에 뒤집음: 바탕 #111111 · 종이 자리 = 판 #1a1a1a + 1dp 흰 12% 선 · 위 막대 띠 #1E2640. 장면 띠는 앱처럼 반대 색(밝은 띠 · 먹 글). "
                   "고친 블록 = 금 테 #C2AE98(앱은 보라 테 — 앱 색 바꿈), 「수정 중」 + 취소, 입력칸 포커스 · 보내기 = 앱 보라 #C4B8F4. 위 막대 「저장 중」.")


def ed_wide():
    pi = lambda icon, label, cls="", end="": f'<div class="vd-2-pi{(" " + cls) if cls else ""}">{ic(icon, 16, 1.5)}{label}{end}</div>'
    chs = "".join(f'<div class="vd-2-pi{" vd-2-curi" if i == 1 else ""}"><span class="n">{i + 1}</span>{t}{"<span class=w>쓰는 중</span>" if i == 1 else ""}</div>'
                  for i, (t, _) in enumerate(CHAPTERS))
    panel = ('<div class="vd-2-pp"><div class="hd"><small>프로젝트</small><b>은빛 궁전의 밤</b></div>'
             f'<div class="sq"><span>{ic("book", 17, 1.5)}</span><span>{ic("set", 17, 1.5)}</span><span>{ic("vd2_staro", 16, 1.5)}</span></div>'
             f'<div class="v4-in">{ic("search", 15, 1.5)}<span class="ph0">이 프로젝트 검색</span></div>'
             + pi("vd2_dash", "개요") + pi("vd2_note", "원고", "vd-2-curi") + pi("nodes", "추리 보드") + pi("wiki", "위키")
             + pi("vd2_staro", "즐겨찾기", end='<span class="t">2</span>')
             + f'<div class="sc2"><div class="lb">장</div>{chs}<div class="lb">최근 위키 문서</div>'
             + '<div class="vd-2-pi">실버리움</div><div class="vd-2-pi">에드먼드 그레이</div></div>'
             + f'<div class="ft">{pi("vd2_tune", "앱 설정")}</div></div>')
    ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="vd-2-ed">' + tbar("사라진 은 식기", small="원고", lead=None, save="저장됨", wide_=True)
          + '<div class="vd-2-body vd-2-paper" style="--cb:142px;top:50px">' + body_blocks(sel="b6", style="padding:0 24px 10px") + '</div>'
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')
    return wfig(wrap(panel + ed), h=500,
                label="⑧ 펼친 화면 — 프로젝트 패널(앱 반대 색 띠) + 종이 편집기 (아래에 삽입 · 지침)",
                sub="앱 그대로 넓은 창(840dp 이상)은 프로젝트 패널 280dp가 늘 보이고 편집기는 남은 칸 전부. 남청 띠는 편집기 칸의 위 막대만 덮는다(패널은 앱 구조상 막대가 없음). "
                    "패널은 앱 테마가 「반대 색 띠」로 정한 면이라(navigation = inverse) 밝게에서 먹 #202020 + 흰 글 — vd_s1(서재 패널)과 같다. 지금 자리(원고 · 2장) = 남청 면 #283152 + 왼쪽 3dp #8FB2F2(먹 띠 위라 밝은 남청). 장 번호는 가는 세리프 회색(금을 아낌), 「쓰는 중」 고리는 띠 위 앱 금 #C2AE98. 남청 띠 · 먹 띠가 나란히 — 짙은 면이 화면의 약 40%. "
                    "기준 블록 금 테, 「…」 아래에 삽입 중 + 끝내기, 지침이라 왼쪽 칸은 클립.")


def ms_spec():
    pills = "".join(f'<span class="cell">{pill(n, cls="sm" + c)}<span class="cap">{cap}</span></span>'
                    for n, c, cap in (("대사", "", "기본"), ("대사", " prs", "눌림 0.97"), ("대사", " on", "고름 · 금 테"), ("대사", " off", "끔 38%")))
    fd = lambda inner, cls="", m="dl": f'<div class="vd-2-cp" data-m="{m}" style="position:relative;box-shadow:none;padding:0;background:none"><div class="vd-2-ir"><div class="vd-2-fd{cls}" style="width:116px;flex:none"><div class="vd-2-fi">{inner}</div></div></div></div>'
    fields = (f'<span class="cell">{fd("<span class=pt>리안의 대사</span>")}<span class="cap">빈 칸</span></span>'
              f'<span class="cell">{fd("<span><span class=vd-2-cur></span></span>", " on")}<span class="cap">포커스 · 보라(앱)</span></span>'
              f'<span class="cell">{fd("<span class=pt>지침</span>", m="dr")}<span class="cap">지침 · 점선</span></span>'
              f'<span class="cell">{fd("<span class=pt>장면</span>", m="sc")}<span class="cap">장면 · 굵은 테</span></span>')
    sends = (f'<span class="cell"><span class="vd-2-send" style="margin:0">{ic("vd2_send", 17, 1.5)}</span><span class="cap">끔</span></span>'
             f'<span class="cell"><span class="vd-2-send go" style="margin:0">{ic("vd2_send", 17, 1.5)}</span><span class="cap">켬 · 보라</span></span>'
             f'<span class="cell"><span class="vd-2-who">{av("리안")}</span><span class="cap">지금 화자 · 보라 고리</span></span>')
    bar = ('<div class="bar vd-2-top" style="position:relative">' + save_html("저장 중") + save_html("저장됨") + save_html("저장 실패") + '</div>')
    paper = ('<div class="pap">'
             + '<div class="vd-2-b"><div class="vd-2-dl">' + av("리안") + '<div class="cl"><span class="vd-2-nm">리안</span><div class="vd-2-tx">기본 블록 · <span class="vd-2-lk">링크</span></div></div></div></div>'
             + '<div class="vd-2-b lift" style="margin-top:6px"><div class="vd-2-dr">들림 — 메뉴가 열린 블록</div></div>'
             + '<div class="vd-2-b on" style="margin-top:8px"><div class="vd-2-sc">고름 — 수정 · 삽입 기준(금 테)</div></div></div>')
    inner = ('<div class="sl">종류 알약 — 높이 38px(48dp) · 글 11.5px(14sp) · 뾰족한 끝 11px · 테 1px</div><div class="sr">' + pills + '</div>'
             + '<div class="sl">입력칸 — 38px · 글 12px(15sp) · 모양이 보낼 블록을 따름(앱)</div><div class="sr">' + fields + '</div>'
             + '<div class="sl">보내기 · 화자 — 원 38px(48dp)</div><div class="sr">' + sends + '</div>'
             + '<div class="sl">위 막대 띠 위 저장 상태 — 9.5px(12sp) #B9C3E0 · 실패 #F2B8B5</div>' + bar
             + '<div class="sl">종이 위 블록 — 기본 · 들림 · 고름</div>' + paper)
    return spec(inner, "⑨ 원고 부품 상태 · 치수",
                "기본 · 눌림 · 고름 · 끔 · 포커스 · 오류(저장 실패) · 들림. 금은 「고름」 테에만, 보라는 포커스 · 보내기 · 지금 화자(앱 자리)에만.")


MS_REF = [
    ("바탕 · 읽는 면", "밝게: 아이보리 #F4F1EA 위 종이 #FCFCFC 한 장(본문) / 어둡게: 먹 #111 위 판 #1a1a1a", "읽는 것은 아이보리 종이 + 짙은 머리 띠: 뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문 — 4", "본문 · 위 막대 · 입력 묶음의 자리 · 높이(Editor.kt 124 · 468 · 579)"),
    ("위 막대", "상태 줄까지 덮는 전체 폭 남청 띠 #283152 / #1E2640, 2단 머리(작은 「원고」 #B9C3E0 위 · 장 제목 #EEEEEE 아래)", "짙은 머리 띠: 기록 창 · 확률 창 · 신문(4) + 2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "← · 장 제목 · 「원고」 · 저장 상태(Editor.kt 579–640). <b>순서</b>: 앱은 제목이 위(Components.kt 136–138)"),
    ("대사", "판 없는 자막: 초상 28px · 이름 세리프 11px · 글 12.5px", "대화 자막(3절 한 화면 부품 — 원고에만)", "초상 · 이름 · 맨 글(Blocks.kt 178–184). 역할 칸 없음"),
    ("지침 · 장면", "점선 테 + 보조 글 / 반대 색 띠 + 세리프", "—(기본 층)", "점선 테 · 반대 색 띠(Blocks.kt 186–198)"),
    ("[[링크]]", "앱 link 토큰 밑줄 #3A4A8C / #8FB2F2, 장면 띠 위 linkOnBand", "—", "link / linkOnBand(Blocks.kt 208–215) — 보라(accent)가 아님"),
    ("메뉴(블록 · 화자 · ⋮)", "종이 + 1dp 선 + 그림자, 줄 38px(48dp), 삭제만 붉은 글, 그 자리에서 150ms", "짙은 반투명 행 + 1px 테: 설정 행 · 대화 선택지 · 의뢰 상세 판 — 3(이 변형은 종이로 뒤집음)", "같은 항목 · 순서(Editor.kt 642–670 · Pickers.kt 64–80 · Manuscript.kt 244)"),
    ("확인 창", "종이 창 + 남청 제목 띠(그어짐 300ms) · 취소 / 삭제(붉은 글) 오른쪽 아래", "붓질 띠 제목: 확인 창 · 도움말 창 · 위험 레이더 · 모티브 · 의뢰 상세 — 5(이 변형은 띠를 곧게)", "「블록을 삭제할까요?」 + 미리 보기 + 되돌리기 안내(Editor.kt 538–546)"),
    ("시트", "종이 시트 + 손잡이, 제목은 세리프 글(띠 없음)", "—(M3 시트 자리)", "「문서 연결」 · 안내 · 검색 · 위키 / 원고 묶음(Pickers.kt 153–210)"),
    ("알림", "괘선 사이 알림(종이) + 되돌리기", "괘선 알림: 토스트 · Connecting · 관찰 · 사고 공간 — 4", "「블록을 삭제했어요」 되돌리기(Editor.kt 368)"),
    ("종류 고르기 · 입력칸", "육각 알약 셋(고름 금 테) · 입력칸 모양이 종류를 따름 · 포커스 보라", "육각 알약 — 5 · 고른 것 금 테 — 5+", "대사 · 지침 · 장면(Composer.kt 147) · 모양 · 자리 글 · 왼쪽 칸 바뀜(Composer.kt 89–344), 포커스 보라 그대로"),
    ("보내기 · 화자", "보라 원 · 보라 고리", "—", "앱 accent 그대로"),
    ("장 목록 · 빈 상태", "아이보리 위 종이 줄 56px + ⋮ · 종이 FAB 「새 장」 · 빈 상태 제목 + 안내", "짙은 행 — 3(종이로) · 알약 — 5", "제목 · 「블록 N · 마지막 줄」 · ⋮ · FAB(Manuscript.kt 101–116 · 198 · 216) · CvFab 종이 면(Components.kt 168–176)"),
    ("펼친 화면", "앱 반대 색 띠 패널(밝게 먹, 지금 자리 남청 면 + 3dp #8FB2F2) + 종이 편집기", "지금 항목 남청 — 4", "패널 280dp 늘 보임(Editor.kt 120 · 124) · 패널 면 = navigation inverse(lilac-raven surfaceMap)"),
    ("입력 묶음 바탕", "아이보리 책상 #F4F1EA 위 입력칸만 종이", "—", "앱 composer = surface(#FCFCFC) — 이 변형에서 바탕만 아이보리로(겉)"),
]

MS_SP = [
    ("위 막대 띠", "상태 줄 24dp + 64dp = 74px · 아이콘 칸 48dp(38px) · 아이콘 24dp(18px)", "제목 Silvernia 19sp(15px) #EEEEEE · 위 줄 12sp(9.5px) #B9C3E0", "없음(늘 있음)"),
    ("종이(읽는 면)", "모서리 0 · 선 1dp rgba(0,0,0,.12) · 블록 간격 9dp(7px) · 좌우 16dp(12px)", "대사 16sp(12.5px) · 이름 14sp(11px) 600 · 지침 14sp(11px)", "들림 160ms 표준 cubic-bezier(.2,0,0,1) 1.01배"),
    ("알약(종류 · 단추)", "높이 48dp(38px) · 끝 14dp(11px) · 테 1dp", "14sp(11.5px)", "vd.press 눌림 90ms 0.97배 → 놓임 150ms 표준, 되튐 없음"),
    ("입력칸 · 보내기", "38px · 원 48dp(38px)", "15sp(12px)", "왼쪽 칸 240ms 표준(앱 그대로)"),
    ("메뉴", "폭 240dp(190px) · 줄 48dp(38px) · 그림자 0 10 24 / 16%", "14sp(11.5px) · 머리 12sp(9.5px)", "vd.menu 150ms 표준 · 0.94배 → 1배 + 투명도(붙은 쪽 기준)"),
    ("확인 창", "좌우 여백 25dp(20px) · 제목 띠 높이 ≈ 52dp · 단추 38px", "제목 19sp(15px) · 본문 14sp(11px)", "vd.dialog 250 / 150 · vd.band 300ms 강조 감속 cubic-bezier(.05,.7,.1,1), 60ms 늦게 · 제목 글 찍힘 150ms(1.04 → 1)"),
    ("시트", "손잡이 40×4dp(32×3px) · 줄 58dp(46px)", "제목 22sp(17px) · 안내 14sp(11px)", "vd.sheet 300 강조 감속 / 200 강조 가속 cubic-bezier(.3,0,.8,.15)"),
    ("종이 겹침(장 열기)", "아래 종이 투명도 .6 · 덮는 종이 그림자 -8 0 20", "—", "vd.slide 300 강조 감속 / 빠짐 200 강조 가속"),
    ("알림", "좌우 13dp(10px) · 괘선 1dp + 마름모 6dp", "14.5sp(11.5px)", "200ms 표준 + 괘선 300 표준(vd.rule)"),
    ("동작 줄이기", "—", "—", "모든 움직임 즉시(페이지 규칙 1ms) 또는 투명도 150ms(prefers-reduced-motion)"),
]


# ═════════════════════ 추리 보드 ═════════════════════
def links_svg(segs, pending=None, w=300, h=546):
    out = []
    for (x1, y1, x2, y2, lab) in segs:
        d = f"M{x1} {y1}" + (f"H{x2}" if y1 == y2 else (f"V{y2}" if x1 == x2 else f"H{(x1 + x2) // 2}V{y2}H{x2}"))
        out.append(f'<path d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.8"/><circle cx="{x2}" cy="{y2}" r="2.8"/>')
        if lab:
            out.append(f'<text x="{(x1 + x2) / 2 + (6 if x1 == x2 else 0)}" y="{(y1 + y2) / 2 + (3 if x1 == x2 else -4)}" text-anchor="{"start" if x1 == x2 else "middle"}">{lab}</text>')
    if pending:
        x1, y1, x2, y2 = pending
        out.append(f'<g class="new"><path d="M{x1} {y1}H{x2}"/><circle cx="{x1}" cy="{y1}" r="2.8"/><circle cx="{x2}" cy="{y2}" r="2.8"/>'
                   f'<text class="lb" x="{(x1 + x2) / 2}" y="{y1 - 4}" text-anchor="middle">원인</text></g>')
    return f'<svg class="vd-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}</svg>'


def note(cid, x, y, w, h, kind, text, foot="", seed=1, cls="", attrs=""):
    tc = torn_clip(14, 1.8, seed, "all")
    return (f'<div class="vd-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{kind}" data-t="{text.split(" — ")[0]}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {attrs}>'
            f'<div class="vd-2-e" style="clip-path:{tc}"><div class="vd-2-n" style="clip-path:{tc}"><span class="k">{kind}</span>{text}'
            f'{f"<span class=ft>{foot}</span>" if foot else ""}</div></div><span class="sel"></span></div>')


def photo(cid, x, y, w, kind, name, role, cls=""):
    h = int(w * .75) + 8 + 18
    if "miss" in cls:
        inner = f'{ic("vd2_linkoff", 18, 1.4)}<span class="cp">없는 문서<i>삭제된 문서</i></span>'
        return (f'<div class="vd-2-c {cls}" data-id="{cid}" data-kind="삭제된 문서" data-t="없는 문서" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
                f'<div class="vd-2-p">{inner}</div><span class="sel"></span></div>')
    return (f'<div class="vd-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{role}" data-t="{name}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="vd-2-p">{art(kind, w - 8, int(w * .75))}<span class="cp">{name}<i>{role}</i></span></div><span class="sel"></span></div>')


def cards_html(on=None, miss=None):
    out = []
    for c in B.CARDS:
        cls = " ".join(x for x, ok in (("on", c[0] == on), ("miss", c[0] == miss)) if ok)
        if c[1] == "note":
            cid, _, x, y, w, h, k, t, _new, foot = c
            out.append(note(cid, x, y, w, h, k, t, foot, seed=int(cid[1]) + 2, cls=cls))
        else:
            cid, _, x, y, w, kind, name, role = c
            out.append(photo(cid, x, y, w, kind, name, role, cls=cls))
    return "".join(out)


def canvas(pending=None, on=None, miss=None, stale=False, extra_seg=(), style=""):
    st = pill("없는 문서 1 · 정리", icon="vd2_linkoff", cls="sm vd-2-stale") if stale else ""
    s = f' style="{style}"' if style else ""
    return (f'<div class="vd-2-cv"{s}>' + links_svg(list(B.SEGS) + list(extra_seg), pending) + cards_html(on, miss)
            + pill("맞추기", icon="vd2_fit", cls="sm vd-2-fit") + st + '</div>')


def board_top(list_on=False, wide_=False):
    return tbar("추리 보드", lead="menu", save="저장됨", right=(("nodes" if list_on else "list"),), wide_=wide_)


ACTS = [("열기", "vd2_open", "", "open"), ("연결", "vd2_link", "pr", "link"), ("각주 달기", "vd2_sup", "", "fn"),
        ("분기 추가", "vd2_branch", "", "br"), ("삭제", "vd2_trash", "", "del")]


def acts(title="실버리움 · 용어", off=(), hidden=False):
    c = "".join(f'<span class="vd-2-ac{(" " + k) if k else ""}{" off" if a in off else ""}" data-b="{a}">{ic(i, 16, 1.5)}<span>{n}</span></span>'
                for n, i, k, a in ACTS)
    return f'<div class="vd-2-acts"{" hidden" if hidden else ""}><div class="hd">{title}</div><div class="rw">{c}</div></div>'


def rel_sheet(a="실버리움", b="리안", hidden=False):
    chips = "".join(pill(s, cls="sm", attrs=f'data-rel="{s}"') for s in ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"])
    inner = ('<p class="vd-2-st">관계 연결</p>'
             + f'<div class="vd-2-pair">{a}<i>→</i>{b}</div>'
             + f'<p class="vd-2-sd">{a}에게 {b}은…\n위키 문서의 「관계」에도 같이 저장돼요.</p>'
             + '<div class="v4-in" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="ph0" data-v>예: 스승</span></div>'
             + f'<div class="vd-2-chips">{chips}</div>'
             + f'<div class="vd-2-ft"><span class="vd-2-tb" data-b="bare">이름 없이 연결</span>{pill("저장", "pr", attrs="data-b=save")}</div>')
    return sheet(inner, cls="vd-2-rels", hidden=hidden)


def board_live():
    body = wrap(board_top() + canvas(pending=B.PENDING)
                + pill("노드 추가", icon="plus", cls="vd-2-fab vd-2-addb")
                + acts(hidden=True)
                + '<div class="vd-2-hint" hidden><span>「실버리움」과 연결할 노드를 누르세요</span><span class="vd-2-tb" style="flex:none" data-x="cancel">취소</span></div>'
                + dim("", hidden=True) + rel_sheet(hidden=True))
    return fig(body, cls="vd-2-blive",
               label="① 추리 보드 — 밝게 · 고르기 · 연결 · 관계 연결 (눌러 보기)",
               sub="판 = 아이보리보다 한 단 짙은 #E9E4D8, 그 위 단서판 부품(찢긴 종이 쪽지 · 흰 테 사진 · 양 끝 원 점선)은 이 화면에만. 쪽지는 같은 찢긴 모양 두 겹(가장자리 선 30% 먹 + 종이) + 그림자로 판과 갈린다. "
                   "「실버리움」을 누르면 2px 들리며 금 테, 아래 종이 막대(열기 · 연결(주, 먹) · 각주 달기 · 분기 추가 · 삭제, 칸 46px) → 「연결」 → 위 안내(앱 그대로 보라 1dp 테 + 취소) → "
                   "「리안」을 누르면 점선이 0.45초에 그어지고 「관계 연결」 시트가 300ms 올라온다. 칩(고름 금 테) → 이름 칸(포커스 보라), 「저장」 · 「이름 없이 연결」 → 선 위 이름(앱 link 색). 메모 쪽지를 고르면 첫 칸이 「편집」.")


def board_menu():
    body = wrap(board_top() + canvas(on="c3", miss="c3", stale=True)
                + acts(title="없는 문서 · 삭제된 문서", off=("open", "link", "fn", "br")))
    return fig(body, label="② 메뉴 자리 — 고른 노드 아래 막대(없는 문서)",
               sub="추리 보드에는 ⋮ 메뉴가 없다(조사 노트 모드에만 「이름 변경」 — NodesScreen.kt 441–450). 노드에 할 일은 아래 막대가 메뉴 자리다(SelectionBar 739–757). "
                   "가리키던 문서가 지워진 노드는 「없는 문서 · 삭제된 문서」(MapLogic.kt 151–154): 점선 테 · 끊긴 고리 아이콘, 할 일 넷이 끔(38%) · 「삭제」만 켬(NodesScreen.kt 421–426). 위 왼쪽 「없는 문서 1 · 정리」(앱 그대로 524).")


def board_sheet():
    def pr(t, s, on, icon):
        return lrow(t, s, icon=icon, lead=ck(on), cls="vd-2-pk" + (" on" if on else ""), attrs='data-pk="1"')
    lst = ('<div class="vd-2-gl">원고</div>' + pr("연회 다음 날", "장", False, "vd2_hist")
           + '<div class="vd-2-gl">인물</div>' + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", True, "person") + pr("왕비 엘리너", "연회를 연 왕비.", False, "person")
           + '<div class="vd-2-gl">장소</div>' + pr("동쪽 회랑", "식기장으로 이어지는 복도.", True, "place"))
    inner = ('<div style="display:flex;align-items:center"><p class="vd-2-st" style="flex:1">문서 노드</p><span class="vd-2-tb" data-all>전체 선택</span></div>'
             + f'<div class="v4-in vd-2-find" style="margin-top:8px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
             + lst
             + f'<div style="position:absolute;left:10px;right:16px;bottom:14px;display:flex;align-items:center"><span class="vd-2-tb">취소</span><span style="flex:1"></span>{pill("2개 추가", "pr", cls="vd-2-addn")}</div>')
    body = wrap(board_top() + canvas() + pill("노드 추가", icon="plus", cls="vd-2-fab") + dim("vd-2-dimmv") + sheet(inner, cls="vd-2-upmv vd-2-pick", style="top:120px"))
    return fig(body, cls="mv vd-2-bpick",
               label="③ 시트 — 「노드 추가」 → 문서 노드 (체크 눌러 보기)",
               sub="종이 시트 300ms 올라옴. 머리 「문서 노드」 + 오른쪽 글 단추 「전체 선택 ↔ 선택 해제」, 「문서 이름 검색」, 묶음 머리(원고 · 인물 · 장소) + 줄 46px(56dp): 체크 상자 맨 앞 → 분류 아이콘 → 제목 · 설명(앱 PickRow 그대로 — 1차 시안은 체크가 끝에 있었음). "
                   "체크 = 금 채움 + 종이 ✓(앱은 보라 채움 — 앱 색 바꿈, vd_parts와 같은 모양). 줄 전체가 누르는 자리. 아래 「취소」 왼쪽 · 「N개 추가」 오른쪽(0개면 「추가」 끔). " + replay())


def board_dialog():
    body = wrap(board_top() + canvas(on="c3", miss="c3", stale=True)
                + acts(title="없는 문서 · 삭제된 문서", off=("open", "link", "fn", "br")) + dim("vd-2-dimmv")
                + dialog("「없는 문서」 노드를 제거할까요?", "가리키던 문서가 이미 없어요. 노드와 붙은 선을 삭제해요.",
                         pill("취소") + pill("삭제", "dg"), cls="vd-2-dlgmv"))
    return fig(body, cls="mv",
               label="④ 확인 창 — 「삭제」 → 노드 제거",
               sub="②에서 「삭제」를 누른 뒤. 종이 창 + 남청 제목 띠 그어짐(250 + 300ms). 글은 앱 그대로(NodesScreen.kt 617–639: 없는 문서면 확인 글 「삭제」, 문서 노드면 「제거」 + 「추리 보드에서만 제거돼요. 문서와 위키 관계는 그대로 남고…」). "
                   "취소 / 붉은 「삭제」 오른쪽 아래. " + replay())


def board_empty():
    body = wrap(board_top() + '<div class="vd-2-cv" style="display:flex;align-items:center">'
                + empty("빈 추리 보드예요", "문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요. 빈 곳을 길게 누르면 메모를 붙일 수 있어요.",
                        pill("문서로 시작", "pr"))
                + '</div>' + pill("노드 추가", icon="plus", cls="vd-2-fab"))
    return fig(body, label="⑤ 빈 상태 — 노드가 없는 보드",
               sub="앱 그대로 판 가운데 제목 + 안내 + 단추 「문서로 시작」(NodesScreen.kt 696–703 — 문서가 있고 고칠 수 있을 때). 판 무늬 · 그림 없음. 주 단추는 밝게에서 먹 알약 + 아이보리 글(4판 키트).")


def board_dark():
    body = wrap(board_top() + canvas(on="c4") + acts(title="자물쇠는 처음부터 잠겨 있었다. · 메모").replace(">열기<", ">편집<", 1))
    return fig(body, dark=True, label="⑥ 어둡게(반전판) — 메모를 고름",
               sub="판 #161616 위 쪽지 · 사진 = #242424 + 가장자리 선 흰 30%(종이를 반전), 점선 흰 50%. 위 막대 띠 #1E2640. "
                   "메모 쪽지를 고르면 금 테 #C2AE98 + 2px 들림, 아래 막대 첫 칸 「편집」(앱 그대로 NodesScreen.kt 421). 주 칸 「연결」은 밝은 면 + 먹 글로 뒤집힘.")


def board_wide():
    side = ('<div class="vd-2-side"><div class="hd">' + ic("term", 22, 1.4) + '<span><b>실버리움</b><i>용어</i></span></div>'
            '<div class="acol">' + pill("열기", icon="vd2_open", cls="wd") + pill("연결", "pr", icon="vd2_link", cls="wd") + pill("각주 달기", icon="vd2_sup", cls="wd")
            + pill("분기 추가", icon="vd2_branch", cls="wd") + pill("삭제", icon="vd2_trash", cls="wd") + '</div>'
            '<div class="vd-2-gl">연결 1</div>'
            f'<div class="vd-2-cn"><span class="ar">→</span><b>리안</b><span class="l">원인</span><span class="ed">{ic("pen", 15, 1.5)}</span></div></div>')
    body = wrap(board_top(wide_=True)
                + '<div class="vd-2-cv" style="top:50px;right:214px">'
                + '<div style="position:absolute;left:40px;top:-20px;transform:scale(.82);transform-origin:0 0">'
                + links_svg(list(B.SEGS) + [(142, 408, 166, 408, "원인")]) + cards_html(on="c6") + '</div>'
                + pill("맞추기", icon="vd2_fit", cls="sm vd-2-fit") + pill("노드 추가", icon="plus", cls="vd-2-fab") + '</div>'
                + side)
    return wfig(body, label="⑦ 펼친 화면 — 판 + 오른쪽 칸(종이)",
                sub="앱 그대로 고른 노드는 오른쪽 칸에(SidePane NodesScreen.kt 786–857): 분류 아이콘 · 제목 · 부제, 할 일 다섯(알약 38px, 주 「연결」 = 먹), 「연결 N」 + 줄 38px(→ · 상대 · 관계 이름(link 색) · 수정). "
                    "남청 띠는 위 막대 한 곳, 왼쪽 프로젝트 패널은 생략.")


def board_spec():
    def mini(cls, label):
        tc = torn_clip(8, 1.5, 3, "all")
        return (f'<span class="cell"><span style="position:relative;display:block;width:62px;height:56px">'
                f'<span class="vd-2-c {cls}" style="left:5px;top:5px;width:52px;height:46px"><span class="vd-2-e" style="clip-path:{tc}"><span class="vd-2-n" style="padding:6px;font-size:9.5px;clip-path:{tc}">메모</span></span><span class="sel"></span></span>'
                f'</span><span class="cap">{label}</span></span>')
    nodes = mini("", "기본") + mini("on", "고름 · 금 테 · 2dp 들림") + mini("prs", "눌림 0.97")
    cell = lambda cls, n, i, cap: f'<span class="cell" style="width:52px"><span class="vd-2-ac {cls}" style="width:52px;flex:none">{ic(i, 16, 1.5)}<span>{n}</span></span><span class="cap">{cap}</span></span>'
    cells = cell("", "열기", "vd2_open", "기본") + cell("prs", "열기", "vd2_open", "눌림") + cell("pr", "연결", "vd2_link", "주") + cell("off", "연결", "vd2_link", "끔")
    checks = (f'<span class="cell">{ck(False)}<span class="cap">체크 끔</span></span><span class="cell">{ck(True)}<span class="cap">체크 켬 · 금</span></span>'
              f'<span class="cell">{ra(False)}<span class="cap">라디오 끔</span></span><span class="cell">{ra(True)}<span class="cap">라디오 켬 · 금</span></span>')
    inner = ('<div class="sl">노드 — 쪽지 폭 150~160dp(118~128px) · 글 14sp(11px) · 종류 12sp(9.5px)</div><div class="sr" style="background:var(--vd-board);padding:2px 4px">' + nodes + '</div>'
             + '<div class="sl">아래 막대 칸 — 56dp(46px) · 글 12sp(9.5px) · 아이콘 20dp(16px)</div><div class="sr">' + cells + '</div>'
             + '<div class="sl">체크 · 라디오 — 18 / 20dp(15 / 16px) · 테 2dp(끔 #7a7a7a) · 줄 전체가 누르는 자리(46px)</div><div class="sr">' + checks + '</div>'
             + '<div class="sl">선 — 점선 1.4dp(1.1px) · 끝 원 r 3.5dp · 관계 이름 12sp(9.5px) link 색 + 판 색 3px 테</div>'
             + '<svg width="270" height="30" style="display:block;position:relative;background:var(--vd-board)" class="vd-2-ln"><path d="M10 15H260"/><circle cx="10" cy="15" r="2.8"/><circle cx="260" cy="15" r="2.8"/><text x="135" y="11" text-anchor="middle">원인</text></svg>'
             + '<div class="sl">(새 효과) 새로 올린 노드 — 10px 아래 · 0.97배에서 놓임 300ms 강조 감속</div>'
             + '<div style="position:relative;height:96px;background:var(--vd-board)">'
             + note("nx", 84, 10, 128, 74, "메모", "식기장 뒤 벽에 은빛 얼룩.", cls="vd-2-nodemv") + '</div>' + replay())
    return spec(inner, "⑧ 추리 보드 부품 상태 · 치수 · 새 노드", "고르면 금 테 120ms + 2px 들림 150ms. 판에는 늘 도는 움직임 없음. 동작 줄이기면 즉시.", cls="mv")


BD_REF = [
    ("판 바탕", "밝게 #E9E4D8(아이보리 한 단 짙게 — 새 값) / 어둡게 #161616 · 무늬 없음", "단서판 숯빛 판(3절 한 화면 부품 — 보드만). 장미창 무늬는 금지라 뺌", "판 한 장 · 두 손가락 확대 · 이동"),
    ("노드", "찢긴 종이 쪽지(가장자리 선 겹 + 종이 겹) / 흰 테 사진 + 캡션", "단서판 종이 · 사진 카드(3절 — 보드만)", "문서 · 장 · 메모 · 분기 · 각주 노드, 끌어 옮기기"),
    ("선", "양 끝 원 점선 + 관계 이름(앱 link 색)", "단서판 점선(3절 — 보드만)", "선 위 이름표 link 색(MapCanvas.kt 531–541)"),
    ("고른 노드", "금 테 + 2px 들림", "고른 것 금 테 — 5+", "고른 노드(앱은 보라 테 MapCanvas.kt 461 — 앱 색 바꿈)"),
    ("아래 막대", "종이 판 + 칸 다섯 46px(칸 = 아이보리 면), 주 「연결」 = 먹 면", "짙은 행 + 1px 테 — 3 · 주 단추 — 5", "열기(메모는 편집) · 연결 · 각주 달기 · 분기 추가 · 삭제, 없는 문서면 넷 끔(NodesScreen.kt 421–426 · 739–783)"),
    ("연결 안내", "종이 + 보라 1dp 테 + 「취소」", "괘선 사이 알림 — 4(이 변형은 앱 테 그대로)", "「「…」과 연결할 노드를 누르세요」 + 취소, 보라 테(NodesScreen.kt 721–733)"),
    ("관계 연결 · 문서 노드 · 노드 추가", "종이 시트 · 금 테 칩 · 금 체크(맨 앞)", "알약 — 5 · 고른 것 금 테 — 5+", "LabelSheet · DocPickerSheet · AddSheet 글 · 순서(Dialogs.kt 112–318)"),
    ("확인 창", "종이 창 + 남청 제목 띠", "붓질 띠 제목 — 5", "노드 제거 · 선 삭제 · 정리(NodesScreen.kt 602–645)"),
    ("빈 상태", "제목 + 안내 + 「문서로 시작」", "—", "EmptyHint(NodesScreen.kt 685–718)"),
    ("떠 있는 단추", "「노드 추가」 종이 알약 · 「맞추기」 · 「없는 문서 N · 정리」 작은 알약", "육각 알약 — 5", "FAB · OutlinedButton 둘(NodesScreen.kt 463 · 515–537)"),
    ("펼친 화면", "판 + 오른쪽 종이 칸", "—", "SidePane(786–857)"),
]

BD_SP = [
    ("판 · 쪽지", "쪽지 150~160dp · 찢긴 가장자리 진폭 2.3dp · 가장자리 선 겹 1dp", "쪽지 14sp(11px) · 종류 12sp(9.5px)", "고름 테 120ms · 들림 150ms 표준"),
    ("아래 막대", "좌우 여백 10dp(8px) · 칸 56dp(46px) · 칸 사이 5dp(4px)", "12sp(9.5px) · 머리 14sp(11px) 600", "나타남 즉시(앱 그대로)"),
    ("연결 안내", "높이 ≥ 56dp(44px) · 테 1dp 보라", "14.5sp(11.5px)", "—"),
    ("관계 시트", "칩 높이 46dp(36px) · 이름 칸 54dp(42px)", "칩 14.5sp(11.5px) · 제목 22sp(17px)", "vd.sheet 300 / 200 · 점선 그어짐 450ms(앱 은 줄 900ms 그대로)"),
    ("문서 노드 시트", "줄 56dp(46px) · 체크 18dp(15px) · 끈 테 #7a7a7a · 켬 금 채움", "제목 15sp(12px) · 설명 12sp(9.5px)", "vd.sheet 300 / 200"),
    ("확인 창", "제목 띠 ≈ 52dp · 단추 48dp(38px)", "제목 19sp(15px) · 본문 14sp(11px)", "vd.dialog 250 / 150 · vd.band 300"),
    ("새 노드(새 효과)", "10px 아래 · 0.97배", "—", "300ms 강조 감속, 동작 줄이기면 즉시"),
]


# ═════════════════════ 위키 ═════════════════════
PAGES, CATS, CAT_NAME, CAT_IC, INFO = W.PAGES, W.CATS, W.CAT_NAME, W.CAT_IC, W.INFO


def wportrait(kind, px):
    return f'<span class="vd-2-pt">{art(kind, px, px)}</span>'


def wbadge(cat, px=25, isz=14):
    return f'<span class="vd-2-bdg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.5)}</span>'


def fav(sz=12):
    return f'<span class="vd-2-fav">{ic("vd2_starf", sz, 1.2)}</span>'


def wcard(p):
    title, cat, pic, fv, desc, aff = p
    lead = wportrait(pic, 23) if pic else wbadge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="vd-2-card" data-k="{cat}"><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav(11) if fv else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def wchips(sel=None):
    n = {c: sum(1 for p in PAGES if p[1] == c) for c, _ in CATS}
    out = [pill(f"전체 {len(PAGES)}", cls="sm" + (" on" if sel is None else ""), attrs='data-c="all"')]
    for c, name in CATS:
        out.append(pill(f"{name} {n[c]}", icon=CAT_IC[c], cls="sm" + (" on" if sel == c else ""), attrs=f'data-c="{c}"'))
    return '<div class="vd-2-chipr">' + "".join(out) + "</div>"


def wiki_top():
    return tbar("위키", lead="menu", save="저장됨")


def wiki_list():
    cards = "".join(wcard(p) for p in PAGES)
    b = wrap(wiki_top() + '<div class="vd-2-pg2">' + f'<div class="v4-in vd-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             + wchips() + f'<div class="vd-2-grid">{cards}<div class="vd-2-wempty" hidden></div></div></div>'
             + pill('<b class="vd-2-fbl" style="font-weight:400">새 문서</b>', icon="plus", cls="vd-2-fab"))
    return fig(b, cls="vd-2-wlist",
               label="① 위키 목록 — 밝게 · 분류 칩으로 거르기 (눌러 보기)",
               sub="아이보리 바탕 위: 찾기 칸(종이) 「이름 · 본문 검색」 · 분류 칩 줄(육각 알약 36px, 고름 = 금 테, 가로 넘김) · 종이 카드 두 칸(118px, 1dp 선) · 종이 FAB 「새 문서」 — 순서와 글은 앱 그대로(WikiListScreen.kt 104–161). "
                   "칩을 누르면 그 분류만 남고 단추가 「새 인물 문서」로, 고른 칩을 다시 누르면 전체. 「국가 0」 → 빈 상태. 카드 · 칩은 누르면 0.97배로 찍힘. ★ = 앱 금 즐겨찾기.")


def doc_top(save="저장됨", locked=True, hook=False, wide_=False):
    more = ("v4_more", "", 'data-w="menu"') if hook else "v4_more"
    return tbar("에드먼드 그레이", small="위키 · 인물", lead="back", save=save,
                right=(("vd2_starf", "gold"), (("lock", "ac") if locked else "unlock"), more), wide_=wide_)


def whead():
    return ('<div class="vd-2-head">' + wportrait("butler", 55)
            + '<div class="col"><h3>에드먼드 그레이' + fav(14) + '</h3>'
            + '<div class="vd-2-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="vd-2-aff">{ic("shield", 14, 1.5)}소속 <span class="vd-2-lk" style="font-weight:600">궁전 시종단</span></div>'
            + '<div class="vd-2-tags"><span class="vd-2-tag">#집사</span><span class="vd-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = (f'<div class="vd-2-ibh"><span class="bx">{ic("person", 15, 1.5)}</span>'
             '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r{" lkr" if lk else ""}"><i>{k}</i>'
                + (f'<span class="vd-2-lk" style="font-weight:600">{v}</span>' if lk else v) + '</div>' for k, v, lk in rows)
    return f'<div class="vd-2-ib">{h}{r}</div>'


def section(no, title):
    return (f'<div class="vd-2-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fo">{ic("vd2_fold", 16, 1.5)}</span></div>')


P1 = ('서른 해째 <span class="vd-2-lk">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="vd-2-fn">[1]</span>')


def doc_body_html():
    return ('<div class="vd-2-dc">' + whead() + infobox() + section(1, "개요") + f'<p class="vd-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="vd-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')


def wiki_doc_paper(inner):
    return f'<div class="vd-2-body vd-2-paper">{inner}</div>'


def wmenu():
    return ('<div class="vd-2-menu vd-2-wm" style="right:6px;top:70px;width:184px" hidden>'
            + mi("추리 보드에서 보기", "nodes") + mi("프로필 변경", "vd2_acct") + mi("분류 변경", "vd2_cat", attrs='data-w="cat"')
            + mi("보관", "vd2_box") + mi("삭제", "vd2_trash", "dg", attrs='data-w="del"') + '</div>')


def cat_dialog(hidden=True, cls=""):
    rows = "".join(f'<div class="vd-2-rd" data-rc="{c}">{ra(c == "person")}{ic(CAT_IC[c], 17, 1.5)}<span>{n}</span></div>' for c, n in CATS)
    return dialog("분류 변경", "", f'<span class="vd-2-tb" data-w="close">닫기</span>', cls="vd-2-catd " + cls, hidden=hidden).replace(
        '<div class="vd-2-da">', f'<div style="padding:6px 0 0">{rows}</div><div class="vd-2-da" style="padding-top:6px">', 1)


DEL_BODY = "삭제하면 되돌릴 수 없어요. 다른 문서의 관계와 소속에서도 빠져요. 목록에서 치워 두기만 하려면 「보관」을 쓰세요."


def doc_view():
    dl = dialog("「에드먼드 그레이」를 삭제할까요?", DEL_BODY, pill("취소", attrs='data-w="close"') + pill("삭제", "dg", attrs='data-w="close"'), cls="vd-2-deld", hidden=True)
    b = wrap(doc_top(hook=True) + wiki_doc_paper(doc_body_html()) + wmenu() + dim("vd-2-dimin", hidden=True) + cat_dialog() + dl)
    return fig(b, cls="vd-2-wdoc",
               label="② 메뉴 — 인물 문서 ⋮ → 분류 변경(라디오) · 삭제 (눌러 보기)",
               sub="위 막대 띠: ← · 「위키 · 인물」 / 제목 · 저장됨 · ★(띠 위 앱 금 #C2AE98) · 잠김 자물쇠(앱 보라 → 띠 위 #C4B8F4) · ⋮. 제목은 300px에서 잘린다(바로 아래 머리에 다시 나옴 — 앱 구조, 띠 아래 되풀이처럼 보일 수 있음). "
                   "⋮ → 종이 메뉴 150ms(추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제). 「분류 변경」 → 라디오 창(고름 = 금 고리 + 금 점, 앱은 보라 — 앱 색 바꿈, 줄 41px(52dp)) · 「삭제」 → 확인 창. 창 제목은 모두 남청 띠.")


def head_sheet():
    rows = [("나이", "쉰둘"), ("직책", "연회장 집사"), ("소속", "궁전 시종단")]
    ie = "".join(f'<div class="vd-2-ie"><div class="v4-in" style="flex:.42"><span class="lb">항목</span>{k}</div>'
                 f'<div class="v4-in"><span class="lb">내용</span>{v}</div>{ic("vd2_link", 16, 1.5)}</div>' for k, v in rows)
    inner = ('<p class="vd-2-st" style="font-size:15px">기본 정보 · 인포박스</p><div class="vd-2-hs">'
             + '<div style="display:flex;gap:10px;align-items:center;margin-top:12px">' + wportrait("butler", 44)
             + '<div class="v4-in on" style="flex:1;margin:0"><span class="lb">제목</span>에드먼드 그레이<span class="vd-2-cur"></span></div></div>'
             + '<div class="v4-in"><span class="lb">한 줄 설명</span>연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
             + '<div class="v4-in"><span class="lb">태그</span>집사, 용의자</div>'
             + f'<div class="vd-2-ib" style="margin-top:14px;padding-bottom:4px">{ie}'
             + f'<span class="vd-2-tb" style="margin:4px 0 0 4px">{ic("vd2_plus", 15, 1.6)}&nbsp;항목 추가</span></div></div>')
    b = wrap(doc_top(locked=False) + wiki_doc_paper(doc_body_html()) + dim("vd-2-dimmv") + sheet(inner, cls="vd-2-upmv", style="top:118px"))
    return fig(b, cls="mv",
               label="③ 시트 — 「기본 정보 · 인포박스」 편집",
               sub="자물쇠를 풀고 머리(또는 인포박스)를 누르면 종이 시트가 300ms 올라온다(PageDetailScreen.kt 531–541). 제목 「기본 정보 · 인포박스」(세리프 글, 띠 없음) → 초상 + 「제목」 칸(포커스 = 앱 보라) · 「한 줄 설명」 · 「태그」 "
                   "→ 인포박스(앱 그대로 위 2dp 금 선) 안 「항목 · 내용」 칸 + 연결 아이콘 + 「항목 추가」. 시트 안은 위로 넘긴다(소속 칸은 아래). " + replay())


def wiki_dialog():
    b = wrap(doc_top() + wiki_doc_paper(doc_body_html()) + dim("vd-2-dimmv")
             + dialog("「에드먼드 그레이」를 삭제할까요?", DEL_BODY, pill("취소") + pill("삭제", "dg"), cls="vd-2-dlgmv"))
    return fig(b, cls="mv",
               label="④ 확인 창 — 문서 삭제",
               sub="종이 창 + 남청 제목 띠 그어짐. 본문 글은 앱 그대로(PageDetailScreen.kt 723–733 — 「보관」을 안내). 취소 / 붉은 「삭제」 오른쪽 아래. 제목이 길면 띠 안에서 두 줄로. " + replay())


def wiki_empty():
    b = wrap(wiki_top() + '<div class="vd-2-pg2">' + f'<div class="v4-in vd-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             + wchips("nation") + '<div class="vd-2-grid"><div class="vd-2-wempty">'
             + empty("아직 국가 문서가 없어요", "오른쪽 아래 + 를 누르면 국가 문서를 바로 만들어요.") + '</div></div></div>'
             + pill("새 국가 문서", icon="plus", cls="vd-2-fab"))
    return fig(b, label="⑤ 빈 상태 — 「국가 0」 칩",
               sub="앱 그대로 제목 + 안내 글만(WikiListScreen.kt 160–163), FAB 글이 「새 국가 문서」로. 고른 칩 「국가 0」 = 금 테. 위키 전체가 비면 「아직 위키 문서가 없어요」 + 「오른쪽 아래 + 를 눌러 첫 문서를 만들어 보세요. …」(152–158).")


def wiki_dark():
    body = ('<div class="vd-2-dc" style="padding-top:4px">'
            + '<div class="vd-2-qt"><div>「자물쇠는 제가 직접 잠갔습니다.」<small>— 2장, 리안에게</small></div></div>'
            + '<div class="vd-2-h">각주</div><div class="vd-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="vd-2-h">관계</div>'
            + '<div class="vd-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="vd-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="vd-2-h s">이 문서를 가리키는 관계</div>'
            + '<div class="vd-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="vd-2-h">연루된 사건</div>'
            + '<div class="vd-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '</div>')
    return fig(wrap(doc_top() + wiki_doc_paper(body)), dark=True,
               label="⑥ 어둡게(반전판) — 같은 문서 아래쪽",
               sub="판 #1a1a1a 위: 인용(왼쪽 2.5px 줄) → 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 PageParts.kt 445 · 513 · 540, 줄 38px). "
                   "링크 · 각주 번호 · 관계 이름 = 앱 link #8FB2F2, 사건 시점 = 앱 금 글씨 #C2AE98(EventParts.kt 122 그대로). 본문 영역 장식 없음(괘선만).")


def doc_wide():
    rows = ('<div class="vd-2-h">관계</div>'
            '<div class="vd-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="vd-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="vd-2-h s">이 문서를 가리키는 관계</div>'
            '<div class="vd-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            '<div class="vd-2-h">연루된 사건</div>'
            '<div class="vd-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="vd-2-wl">' + whead() + section(1, "개요") + f'<p class="vd-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날")
            + '<div class="vd-2-qt"><div>「자물쇠는 제가 직접 잠갔습니다.」<small>— 2장, 리안에게</small></div></div>'
            + '<div class="vd-2-h">각주</div><div class="vd-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="vd-2-wr">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    b = wrap(doc_top(wide_=True) + f'<div class="vd-2-body vd-2-paper" style="top:50px">{left}{right}</div>')
    return wfig(b, label="⑦ 펼친 화면 — 종이 두 칸(본문 · 인포박스와 관계)",
                sub="600dp 이상이면 앱 그대로 두 칸: 왼쪽 머리 · 본문 · 각주, 오른쪽(min(40%, 320dp)) 인포박스 · 관계 · 연루된 사건 — 한 장의 종이, 사이는 가는 세로 괘선. "
                    "인포박스 머리는 여기서만 붙는다(앱 그대로) — 이 테마의 infoboxHeader는 반전 띠가 아니라 「surface」라 아이보리 면 #F4F1EA + 금 분류 글(PageParts.kt 234–240). 남청 띠를 하나 더 두지 않았다. 위 2dp 금 선 그대로.")


def wiki_spec():
    chips = "".join(f'<span class="cell">{pill(n, cls="sm" + c)}<span class="cap">{cap}</span></span>'
                    for n, c, cap in (("인물 4", "", "기본"), ("인물 4", " prs", "눌림 0.97"), ("인물 4", " on", "고름 · 금 테")))
    cards = (f'<span class="cell" style="width:132px">{wcard(PAGES[2])}<span class="cap">카드 기본</span></span>'
             f'<span class="cell" style="width:132px">{wcard(PAGES[0]).replace("vd-2-card", "vd-2-card prs", 1)}<span class="cap">눌림 · ★ 즐겨찾기(앱 금)</span></span>')
    finds = (f'<div class="v4-in vd-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             f'<div class="v4-in vd-2-find on" style="margin-top:8px">{ic("search", 15, 1.5)}<span>실버<span class="vd-2-cur"></span></span></div>')
    noresult = empty("「유리등」에 맞는 문서가 없어요", "다른 단어로 검색해 보세요. 제목 · 한 줄 설명 · 본문을 함께 검색해요.")
    ib = infobox(INFO[:2])
    bar = ('<div class="bar">' + f'<span style="color:#C2AE98;display:grid">{ic("vd2_starf", 18, 1.2)}</span><span style="font-size:9.5px">즐겨찾기(띠 위 금)</span>'
           + f'<span style="color:#C4B8F4;display:grid">{ic("lock", 18, 1.5)}</span><span style="font-size:9.5px">잠김(띠 위 보라)</span></div>')
    inner = ('<div class="sl">분류 칩 — 알약 46dp(36px) · 글 14.5sp(11.5px) · 아이콘 15px</div><div class="sr">' + chips + '</div>'
             + '<div class="sl">카드 — 최소 150dp(118px) · 제목 17sp(13.5px) · 설명 14sp(11px) 두 줄 · 소속 12sp(9.5px)</div><div class="sr" style="align-items:flex-start">' + cards + '</div>'
             + '<div class="sl">찾기 칸 — 54dp(42px) · 빈 칸 / 포커스(앱 보라)</div>' + finds
             + '<div class="sl">인포박스 — 위 2dp 금 선(앱 markLine) · 줄 40dp(32px)</div>' + ib
             + '<div class="sl">위 막대 띠 위 상태 아이콘</div>' + bar
             + '<div class="sl">결과 없음(앱 글 WikiListScreen.kt 147–150)</div><div style="padding:0 0 2px">' + noresult + '</div>')
    return spec(inner, "⑧ 위키 부품 상태 · 치수",
                "기본 · 눌림 · 고름 · 포커스 · 비어 있음. 불러오는 중 화면은 앱에 없어(문서를 바로 그림) 그리지 않음.")


WK_REF = [
    ("목록 바탕 · 카드", "아이보리 위 종이 카드(1dp 선)", "상점 상품 카드 · 기록 창 — 「읽는 것은 아이보리 종이」 4", "카드 격자(폭 ÷ 168dp) · 초상 32dp 또는 분류 배지 · 분류 · 제목 · ★ · 설명 2줄 · 소속"),
    ("분류 칩", "육각 알약 36px, 고름 = 금 테, 가로 넘김", "육각 알약 — 5 · 고른 것 금 테 — 5+", "「전체 N」 + 분류 칩, 다시 누르면 전체, FAB 글이 따라 바뀜(WikiListScreen.kt 104 · 127)"),
    ("새 문서", "떠 있는 종이 알약", "—", "CvFab 종이 면 + 머리카락 테(Components.kt 168–176)"),
    ("위 막대", "남청 띠: ← · 「위키 · 인물」 / 제목 · 저장 · ★(금) · 자물쇠(잠김 보라) · ⋮", "짙은 머리 띠 — 4 · 2단 머리 — 5", "같은 아이콘 · 순서 · 색(PageDetailScreen.kt 373–390)"),
    ("문서 바탕", "띠 바로 아래 종이 한 장 / 어둡게 판", "읽는 것은 아이보리 종이 — 4", "머리 · 인포박스 · 섹션 · 블록 순서"),
    ("문서 머리", "초상 1dp 테 · 제목 21px Silvernia · 설명 · 소속 링크 · 가는 테 태그", "—", "초상 72dp · 제목 · ★ · 한 줄 설명 · 소속 48dp · 태그(PageParts.kt 110–140)"),
    ("인포박스", "종이 + 머리카락 테 + 위 2dp 금 선 / 펼침에만 머리(아이보리 면 + 금 분류 글)", "기록 창 · 확률 창 표 — 4", "금 선 · 머리 규칙 그대로(PageParts.kt 228–262)"),
    ("본문 · 각주 · 관계 · 사건", "세리프 소제목 + 괘선 줄 38px · 링크 = 앱 link · 사건 시점 = 앱 금 글씨", "—", "순서 · 색(PageParts.kt 445 · 489–540, EventParts.kt 122)"),
    ("⋮ 메뉴", "종이 메뉴 줄 38px, 삭제만 붉은 글", "짙은 행 — 3(종이로)", "다섯 항목(PageDetailScreen.kt 395–420)"),
    ("분류 변경", "창(남청 제목 띠) + 라디오(금) + 「닫기」", "고른 것 금 고리 — 5+", "CategoryDialog(wiki Dialogs.kt 163–188), 라디오 보라 → 금(앱 색 바꿈)"),
    ("기본 정보 시트", "종이 시트 + 칸(포커스 보라)", "—", "headSheet(PageDetailScreen.kt 531–541)"),
    ("확인 창 · 빈 상태", "종이 창 + 남청 띠 · 제목 + 안내", "붓질 띠 — 5", "ConfirmDialog 글(723–733) · EmptyState 글(WikiListScreen.kt 147–163)"),
]

WK_SP = [
    ("목록 카드", "최소 150dp(118px) · 간격 8dp(6px) · 선 1dp", "제목 17sp(13.5px) 세리프 · 설명 14sp(11px)", "vd.press 90 / 150"),
    ("분류 칩", "46dp(36px) · 고름 테 1dp 금", "14.5sp(11.5px)", "vd.press · 거르기는 즉시(앱 그대로)"),
    ("문서 머리", "초상 72dp(55px) · 소속 줄 48dp(38px)", "제목 26sp(21px) · 설명 14.5sp(11.5px)", "—"),
    ("인포박스", "위 금 선 2dp · 줄 40dp(32px), 링크 줄 48dp(38px) · 라벨 칸 84dp(66px)", "라벨 12sp(9.5px) · 값 14sp(11px)", "—"),
    ("섹션 · 관계 줄", "섹션 48dp(38px) + 괘선 1dp · 접기 48dp · 관계 줄 48dp(38px)", "섹션 20sp(16px) · 본문 15sp(12px)", "접기 앱 그대로"),
    ("⋮ 메뉴", "폭 232dp(184px) · 줄 48dp(38px)", "14sp(11.5px)", "vd.menu 150"),
    ("분류 변경 창", "줄 52dp(41px) · 라디오 20dp(15px) 금", "15sp(12px)", "vd.dialog 250 / 150 · vd.band 300"),
    ("기본 정보 시트", "칸 54dp(42px) · 항목 42% / 내용 58%", "14.5sp(11.5px)", "vd.sheet 300 / 200"),
]

REVIEW_MS = [
    ("사용성", "누르는 크기", "알약 · 아이콘 단추 · 메뉴 줄 38px 이상, 목록 줄 46px 이상(스크립트 측정)", "300px 틀"),
    ("사용성", "글 크기", "본문 11px 이상 · 보조 9px 이상(9.5px) · 제목 15px 이상", "스크립트 측정"),
    ("사용성", "대비", "종이 위 본문 15.9:1 · 보조 5.8:1 · 3단 5.2:1 · link 8.1:1 · 금 5.3:1 · 아이보리 위 3단 4.7:1 / 띠 위 제목 11.0:1 · 위 줄 7.2:1(어둡게 띠 12.9 · 8.5)", "WCAG AA 넘음"),
    ("사용성", "흐름 · 손가락 자리", "앱 그대로 — 위험 단추(삭제)는 창 오른쪽 아래, 메뉴 맨 아래", "흐름 변경 없음"),
    ("사용성", "동작 줄이기", "띠 그어짐 · 시트 · 미끄러짐 · 찍힘 모두 즉시 또는 투명도 150ms", "늘 도는 움직임 없음"),
    ("난잡함", "장식 종류", "편집기 한 화면: 남청 띠 · 육각 알약 · 금 테 — 3. 본문(종이) 안 장식 0", ""),
    ("난잡함", "색 자리(편집기 ①)", "남청 1(위 막대) · 금 1(고른 종류) · 보라 1(지금 화자 고리; 글 쓰면 보내기 +1) · link 3(본문 링크)", "펼친 화면은 남청 2(띠 + 지금 자리)"),
]
REVIEW_BD = [
    ("사용성", "쪽지 구분(밝게)", "판 #E9E4D8 · 쪽지 #FCFCFC(1.2:1) + 가장자리 선 겹 + 그림자 → 스크린샷에서 여섯 노드 모두 갈림", "판 색은 새 값"),
    ("사용성", "누르는 크기", "아래 막대 칸 46px · 알약 38px · 체크 줄 46px(체크 자체 15px)", ""),
    ("사용성", "끔 상태", "없는 문서 노드: 할 일 넷 38% + 「삭제」만 켬 — 앱 그대로", ""),
    ("사용성", "선 이름 대비", "link #3A4A8C on 판 #E9E4D8 6.5:1(판 색 3px 테) · 쪽지 종류 #646464 on 종이 5.8:1", ""),
    ("난잡함", "장식 종류", "단서판 부품(쪽지 · 사진 · 점선)은 이 화면만 + 남청 띠 · 알약 · 금 테 — 4", "본문 영역 없음"),
    ("난잡함", "색 자리(①)", "남청 1 · 금 1(고른 노드) · 보라 1(연결 안내 테, 연결 중일 때만) · link 4(선 이름)", ""),
]
REVIEW_WK = [
    ("사용성", "누르는 크기", "칩 36px(46dp — 앱 FilterChip 32dp보다 큼) · 카드 118px · 관계 줄 38px · 라디오 줄 41px", ""),
    ("사용성", "글 크기 · 대비", "9.5px 이상 · 종이 위 금 글씨(사건 시점) 5.3:1 · 띠 위 ★ #C2AE98 5.9:1 · 자물쇠 #C4B8F4 7.0:1 · 저장 실패 #F2B8B5 7.4:1", ""),
    ("사용성", "잘림", "폰 위 막대 제목 「에드먼드…」(앱도 비슷 — 바로 아래 머리에 제목)", "캡션에 적음"),
    ("난잡함", "장식 종류", "문서: 남청 띠 · 금 선(앱) · 괘선 — 3. 본문 안 장식 0", ""),
    ("난잡함", "색 자리(문서 ②)", "남청 1 · 금 3(★ 둘 + 인포박스 금 선) · 보라 1(자물쇠) · link 3", "금은 모두 앱 표식"),
    ("사용성", "눈부심(어둡게)", "어둡게는 판 #1a1a1a라 B 변형의 「어둡게도 종이」 눈부심 없음", ""),
]


# ═════════════════════ 눌러 보기 ═════════════════════
JS = r"""<script>(()=>{
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const CK='<svg class="ic" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const re=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const RM=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
const later=(f,ms)=>RM()?f():setTimeout(f,ms);
const scale=S=>S.getBoundingClientRect().width/300;
const openDlg=(dim,d)=>{dim.hidden=false;re(dim,'vd-2-dimin');d.classList.remove('cl');d.hidden=false;re(d,'op');};
const closeDlg=(dim,d,after)=>{d.classList.remove('op');d.classList.add('cl');dim.classList.remove('vd-2-dimin');re(dim,'vd-2-dimout');
  later(()=>{d.hidden=true;dim.hidden=true;d.classList.remove('cl');dim.classList.remove('vd-2-dimout');if(after)after();},150);};
/* 원고 ① 종류 알약 · 화자 메뉴 */
document.querySelectorAll('.pf.vd-2-mlive .ph').forEach(ph=>{
  const cp=ph.querySelector('.vd-2-cp'), menu=ph.querySelector('.vd-2-spk'), pt=ph.querySelector('.vd-2-fd .pt'), who=ph.querySelector('.vd-2-who');
  let cur='리안';
  const setPh=()=>{pt.textContent=PH[cp.dataset.m](cur);};
  ph.addEventListener('click',e=>{
    const m=e.target.closest('.vd-2-mode [data-m]'), w=e.target.closest('[data-who]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.vd-2-mode .v4-pill').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;setPh();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('.ck').forEach(c=>c.innerHTML='');const ck=w.querySelector('.ck');if(ck)ck.innerHTML=CK;
      const a=w.querySelector('.vd-2-av');who.innerHTML=a?a.outerHTML.replace(/ style="[^"]*"/,''):'<span class="vd-2-av">?</span>';menu.hidden=true;setPh();return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)re(menu,'op');return;}
    if(!e.target.closest('.vd-2-spk')) menu.hidden=true;
  });
});
/* 원고 ② 길게 = 블록 메뉴 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.vd-2-mdm .ph').forEach(ph=>{
  const S=ph.querySelector('.vd-2-v'), bd=ph.querySelector('.vd-2-bd'), menu=ph.querySelector('.vd-2-bm'), dim=ph.querySelector('.vd-2-dim'),
        dlg=ph.querySelector('.vd-2-del'), tst=ph.querySelector('.v4-toast'), cp=ph.querySelector('.vd-2-cp');
  let lifted=null, gone=null, timer=null, fired=false, tt=null;
  const close=()=>{menu.hidden=true;if(lifted)lifted.classList.remove('lift');};
  const open=b=>{if(lifted)lifted.classList.remove('lift');lifted=b;b.classList.add('lift');
    ['dl','dr','sc'].forEach(t=>menu.querySelector('.to-'+t).style.display=(b.dataset.t===t)?'none':'');
    menu.hidden=false;menu.classList.remove('upw');
    const k=scale(S), s=S.getBoundingClientRect(), r=b.getBoundingClientRect(), h=menu.offsetHeight, lim=620-cp.offsetHeight-6;
    let top=(r.bottom-s.top)/k+4;
    if(top+h>lim){const up=(r.top-s.top)/k-4-h; if(up>=78){top=up;menu.classList.add('upw');} else top=Math.max(78,lim-h);}
    menu.style.top=top+'px';menu.style.left='40px';re(menu,'op');};
  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.vd-2-b');if(!b)return;fired=false;clearTimeout(timer);timer=setTimeout(()=>{fired=true;open(b);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>bd.addEventListener(t,()=>clearTimeout(timer)));
  document.fonts.ready.then(()=>{if(!lifted)open(bd.querySelector('[data-id=b1]'));});
  bd.addEventListener('contextmenu',e=>{const b=e.target.closest('.vd-2-b');if(b){e.preventDefault();clearTimeout(timer);fired=false;open(b);}});
  ph.addEventListener('click',e=>{
    if(fired){fired=false;return;}
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.';menu.hidden=true;openDlg(dim,dlg);return;}
    if(a&&a.dataset.a==='no'){closeDlg(dim,dlg,close);return;}
    if(a&&a.dataset.a==='yes'){const b=lifted;closeDlg(dim,dlg,()=>{close();gone=b;gone.classList.add('gone');tst.hidden=false;re(tst,'op');clearTimeout(tt);tt=setTimeout(()=>{tst.hidden=true;gone=null;},6000);});return;}
    if(e.target.closest('.v4-toast .v4-pill')){if(gone)gone.classList.remove('gone');gone=null;tst.hidden=true;return;}
    if(!dlg.hidden) return;
    close();
  });
});
/* 원고 ⑥ 장 목록 → 장 열기(종이 겹침) */
document.querySelectorAll('.pf.vd-2-mslide .ph').forEach(ph=>{
  const st=ph.querySelector('.vd-2-stack'), ov=ph.querySelector('.vd-2-over');
  ph.addEventListener('click',e=>{
    if(e.target.closest('.vd-2-ch')&&ov.hidden&&!e.target.closest('.mo')){ov.hidden=false;ov.classList.remove('out');re(ov,'in');st.classList.add('open');return;}
    if(e.target.closest('[data-a=back]')&&!ov.hidden){ov.classList.remove('in');re(ov,'out');st.classList.remove('open');later(()=>{ov.hidden=true;ov.classList.remove('out');},200);}
  });
});
/* 보드 ① 고르기 · 연결 · 관계 연결 시트 */
document.querySelectorAll('.pf.vd-2-blive .ph').forEach(ph=>{
  const acts=ph.querySelector('.vd-2-acts'), hint=ph.querySelector('.vd-2-hint'), sheet=ph.querySelector('.vd-2-rels'), dim=ph.querySelector('.vd-2-dim'),
        add=ph.querySelector('.vd-2-addb'), inp=ph.querySelector('[data-in]'), val=inp.querySelector('[data-v]'), lb=ph.querySelector('.vd-2-ln .new .lb');
  let sel=null, state='';
  const show=st=>{const was=state;state=st;acts.hidden=st!=='picked';hint.hidden=st!=='linking';add.hidden=st==='picked'||st==='linking';
    if(st==='asking'){dim.hidden=false;sheet.hidden=false;sheet.classList.remove('vd-2-down');re(sheet,'vd-2-up');re(dim,'vd-2-dimin');}
    else if(was==='asking'){sheet.classList.remove('vd-2-up');re(sheet,'vd-2-down');dim.classList.remove('vd-2-dimin');re(dim,'vd-2-dimout');later(()=>{sheet.hidden=true;dim.hidden=true;sheet.classList.remove('vd-2-down');dim.classList.remove('vd-2-dimout');},200);}
    else {sheet.hidden=true;dim.hidden=true;}};
  const unsel=()=>{ph.querySelectorAll('.vd-2-c').forEach(c=>c.classList.remove('on'));sel=null;};
  const reset=()=>{ph.classList.remove('linked','named');val.textContent='예: 스승';val.className='ph0';inp.classList.remove('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('on'));};
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-b]'), c=e.target.closest('.vd-2-c'), r=e.target.closest('[data-rel]');
    if(r){val.textContent=r.dataset.rel;val.className='';inp.classList.add('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('on',x===r));return;}
    if(e.target.closest('[data-x=cancel]')){show('');unsel();return;}
    if(a){const v=a.dataset.b;
      if(v==='link'&&sel&&sel.dataset.id==='c6'){unsel();show('linking');return;}
      if(v==='save'||v==='bare'){lb.textContent=(v==='save'&&val.className!=='ph0')?val.textContent:'';show('');ph.classList.add('named');unsel();return;}
      return;}
    if(state==='asking'){if(!e.target.closest('.vd-2-rels')){show('');ph.classList.remove('linked');reset();}return;}
    if(state==='linking'){if(c&&c.dataset.id==='c5'&&!ph.classList.contains('linked')){ph.classList.add('linked');c.classList.add('on');setTimeout(()=>{unsel();show('asking');},520);}return;}
    if(c){unsel();sel=c;c.classList.add('on');
      acts.querySelector('.hd').textContent=c.dataset.t+(c.dataset.kind?' · '+c.dataset.kind:'');
      const f=acts.querySelector('[data-b=open]');f.querySelector('span').textContent=c.dataset.kind==='메모'?'편집':'열기';
      acts.querySelector('[data-b=link]').classList.toggle('off',c.dataset.id!=='c6'||ph.classList.contains('named'));
      show('picked');return;}
    if(e.target.closest('.vd-2-cv')){show('');unsel();if(ph.classList.contains('named'))reset();}
  });
});
/* 보드 ③ 문서 노드 체크 */
document.querySelectorAll('.pf.vd-2-bpick .ph').forEach(ph=>{
  const rows=[...ph.querySelectorAll('[data-pk]')], all=ph.querySelector('[data-all]'), btn=ph.querySelector('.vd-2-addn');
  const sync=()=>{const n=rows.filter(r=>r.classList.contains('on')).length;btn.querySelector('span').textContent=n?n+'개 추가':'추가';btn.classList.toggle('off',!n);
    all.textContent=n===rows.length?'선택 해제':'전체 선택';rows.forEach(r=>r.querySelector('.vd-2-ck').classList.toggle('on',r.classList.contains('on')));};
  ph.addEventListener('click',e=>{
    const r=e.target.closest('[data-pk]'); if(r){r.classList.toggle('on');sync();return;}
    if(e.target.closest('[data-all]')){const on=rows.some(r=>!r.classList.contains('on'));rows.forEach(r=>r.classList.toggle('on',on));sync();}
  });
});
/* 위키 ① 칩 */
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.vd-2-wlist .ph').forEach(ph=>{
  let sel=null;
  const fl=ph.querySelector('.vd-2-fbl'), em=ph.querySelector('.vd-2-wempty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.vd-2-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fl.textContent=sel?('새 '+NAMES[sel]+' 문서'):'새 문서';
    em.hidden=!!n;
    if(!n) em.innerHTML='<div class="vd-2-empty"><b>아직 '+NAMES[sel]+' 문서가 없어요</b><p>오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.</p></div>';
  });
});
/* 위키 ② ⋮ 메뉴 · 분류 변경 · 삭제 */
document.querySelectorAll('.pf.vd-2-wdoc .ph').forEach(ph=>{
  const m=ph.querySelector('.vd-2-wm'), t=ph.querySelector('[data-w=menu]'), dim=ph.querySelector('.vd-2-dim'), cat=ph.querySelector('.vd-2-catd'), del=ph.querySelector('.vd-2-deld');
  const closeM=()=>{m.hidden=true;t.classList.remove('on');};
  ph.addEventListener('click',e=>{
    const w=e.target.closest('[data-w]'), rc=e.target.closest('[data-rc]');
    if(rc){cat.querySelectorAll('.vd-2-ra').forEach(x=>x.classList.remove('on'));rc.querySelector('.vd-2-ra').classList.add('on');
      const nm=NAMES[rc.dataset.rc];later(()=>closeDlg(dim,cat,()=>{ph.querySelector('.vd-2-top small').textContent='위키 · '+nm;}),180);return;}
    if(w&&w.dataset.w==='menu'){m.hidden=!m.hidden;t.classList.toggle('on',!m.hidden);if(!m.hidden)re(m,'op');return;}
    if(w&&w.dataset.w==='cat'){closeM();openDlg(dim,cat);return;}
    if(w&&w.dataset.w==='del'){closeM();openDlg(dim,del);return;}
    if(w&&w.dataset.w==='close'){closeDlg(dim,cat.hidden?del:cat);return;}
    if(!cat.hidden||!del.hidden) return;
    closeM();
  });
});
})();</script>"""


SECTIONS = [
    {"id": "vd-manuscript", "nav": "원고", "title": "원고 — 남청 띠 아래 종이 한 장",
     "lede": "밝게가 주 화면이다. 위 막대는 상태 줄까지 덮는 전체 폭 남청 띠, 그 아래 읽고 쓰는 면은 종이 #FCFCFC 한 장, 입력 묶음은 아이보리 #F4F1EA 책상 위에 입력칸만 종이. "
             "블록 종류 · 입력 묶음 · 길게 눌러 여는 메뉴 · 순서 · 글은 지금 앱 그대로, 겉만 바꿨다. 남청은 위 막대 · 창 제목 띠 · 지금 항목에만, 금은 고름 테에만, 보라는 포커스 · 보내기 · 지금 화자에만. "
             "움직임 성격은 「눌리고 찍힘」과 「종이가 미끄러져 겹침」.",
     "items": [ed_live(), ed_menu(), ed_sheet(), ed_dialog(), ms_empty(), ms_list(), ed_dark(), ed_wide(), ms_spec()],
     "notes": tables(MS_REF, MS_SP, REVIEW_MS)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 2단 머리는 작은 「원고」가 위, 장 제목이 아래(앱은 제목이 위 — 4판 공통 막대를 따름). '
                '② 고른 블록 · 고른 종류 테는 앱 보라 대신 금 테(앱 색 바꿈). 포커스 · 보내기 · 지금 화자는 앱 보라 그대로. ③ [[링크]]는 앱 link 토큰(남청 계열) 그대로 — 브리프의 「링크 = 보라」와 다름. '
                '④ 확인 창 글단추(취소 · 삭제)를 4판 육각 알약으로. ⑤ 장 열기 종이 겹침 · 창 제목 띠 그어짐은 (새 효과).</p>'},
    {"id": "vd-board", "nav": "추리 보드", "title": "추리 보드 — 밝은 판 위 단서판 쪽지",
     "lede": "단서판 한 화면 부품(찢긴 종이 쪽지 · 흰 테 사진 · 양 끝 원 점선)은 이 화면에만. 밝은 판(아이보리 한 단 짙게 #E9E4D8) 위에서 쪽지가 갈리도록 쪽지는 같은 찢긴 모양 두 겹(가장자리 선 + 종이)과 옅은 그림자를 갖는다. "
             "아래 막대 · 안내 · 시트 · 창은 공통 종이 부품. 화면 구성 · 누르는 순서 · 글은 앱 그대로(관계 연결 = 아래 시트, 메모 = 「편집」, 문서 고르기 = 체크 맨 앞 + 「문서 이름 검색」).",
     "items": [board_live(), board_menu(), board_sheet(), board_dialog(), board_empty(), board_dark(), board_wide(), board_spec()],
     "notes": tables(BD_REF, BD_SP, REVIEW_BD)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · 고른 노드 테 · 고른 칩 · 체크는 금(앱 보라 — 앱 색 바꿈). 연결 안내의 보라 테는 앱 그대로. 밝은 판 색 #E9E4D8은 표에 없는 새 값(이 모듈에서 정함). '
                '앱에 「새 것」 개념이 없어 3판의 별 표식은 뺐다.</p>'},
    {"id": "vd-wiki", "nav": "위키", "title": "위키 — 아이보리 위 종이 카드, 띠 아래 종이 문서",
     "lede": "목록은 아이보리 바탕 위 종이 카드, 문서는 남청 띠 바로 아래 종이 한 장(어둡게는 판). 인포박스 위 2dp 금 선 · 사건 시점 금 글씨 · 즐겨찾기 별은 앱 금 그대로, 링크는 앱 link 그대로. "
             "본문 영역에는 괘선 · 표 선 말고 장식을 넣지 않았다. 구성 · 글 · 순서는 지금 앱 위키 그대로.",
     "items": [wiki_list(), doc_view(), head_sheet(), wiki_dialog(), wiki_empty(), wiki_dark(), doc_wide(), wiki_spec()],
     "notes": tables(WK_REF, WK_SP, REVIEW_WK)
              + '<p class="note v4-ref"><b>정해 주실 것</b> · (1) 체크 · 라디오 · 고른 칩 · 고른 블록 · 고른 노드를 금으로(앱은 보라 accent) — 앱 색 바꿈. (2) [[링크]] 색: 앱은 link 토큰(#3A4A8C / #8FB2F2, 남청 계열)이라 그대로 뒀다 — 브리프의 「링크 = 앱 보라」와 다르다. '
                '(3) 펼친 화면 인포박스 머리는 앱 테마 그대로 아이보리 면(남청 띠를 하나 더 두지 않음). (4) 밝은 추리 보드 판 #E9E4D8(새 값). (5) 창 제목 띠를 확인 창뿐 아니라 「분류 변경」 같은 모든 창(CvAlertDialog 한 부품)에 씀.</p>'
              + JS},   # 눌러 보기 JS는 세 구역 DOM이 다 나온 뒤(마지막 구역)
]
