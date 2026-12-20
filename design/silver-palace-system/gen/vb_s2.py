"""4판 변형 B 「먹과 아이보리」 — 원고 · 추리 보드 · 위키. 클래스 접두사 vb-2-.

규칙(이 변형): 바탕은 지금 앱 · 시안 A의 먹(.v4g-ink #111111). 「읽는 것은 아이보리 종이」(게임: 뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문 — 4곳)를
넓게 써서, 원고 본문 · 위키 문서 본문은 어두운 테마에서도 종이(앱 surface 밝음 #FCFCFC + 1dp 선 rgba(0,0,0,.12))에 먹 글.
변형 B 공통 규칙(조정자 결정): 종이 위에 남청 머리 띠(indigo tintDark #283152 · 글 #EEEEEE)를 붙이되, 띠에는 분류 · 메타만 — 위 막대(앱 구조, 먹 그대로)의
제목을 되풀이하지 않는다. 종이 몸 안 색은 밝은 토큰(금 #76685A · 링크 #4B3AA6 · 위험 #B3261E · 본문 #202020 · 보조 #646464). 밝게의 바탕은 4판 키트 아이보리 #F4F1EA.
그 밖(위 막대 · 입력 묶음 · 메뉴 · 시트 · 목록 · 보드)은 먹.
움직임 성격 = 종이가 아래에서 올라오고(rise) 펴짐(unfold).

화면 구성 · 글 · 누르는 순서는 v3_manuscript · v3_board · v3_wiki(앱 코드와 대조해 둔 것)에서 가져오고, 이번에 앱 코드에서 다시 확인해 바로잡은 것:
- 관계 연결은 가운데 창이 아니라 아래 시트(feature/mindmap Dialogs.kt 112 LabelSheet · 130 · 158), 문서끼리면 「위키 문서의 「관계」에도 같이 저장돼요.」 한 줄이 더 붙는다(Dialogs.kt 136–139).
- 고른 노드가 메모면 첫 칸이 「열기」가 아니라 「편집」(NodesScreen.kt 421).
- 문서 노드 고르기에 「문서 이름 검색」 칸이 있다(Dialogs.kt DocPickerSheet), 줄은 분류 아이콘(사진 아님).
- 대사 블록은 초상 · 이름 · 글만 그린다(Blocks.kt 178–184) — 게임 자막의 「이름 | 역할」 중 역할은 앱 원고 화면에 없어 그리지 않았다. 인물 문서에는 한 줄 설명(WikiPage.subtitle, core/model Project.kt 155)이 있으니 가져올 수는 있다(정해 주실 것).
"""
import json
import re

from base import ic, phone, wide, IC, torn_clip
from v4_kit import art, pill, row, toast, num, band, empty, ref_table, BAND_L
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_board as B          # 데이터만: CARDS · SEGS · PENDING
import v3_wiki as W           # 데이터만: PAGES · INFO · CATS · CAT_NAME · CAT_IC

PREFIX = "vb-2-"
USES_DM = False

# ── 아이콘(앱 Material Outlined 자리를 가는 선으로) ──
_I = {
    "vb2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "vb2_sync": '<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 5v4h-4M5 19v-4h4"/>',
    "vb2_err": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.3"/>',
    "vb2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vb2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vb2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "vb2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vb2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vb2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "vb2_send": '<path d="M4 12l16-7-6 16-3-7z"/><path d="M11 14l9-9"/>',
    "vb2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "vb2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "vb2_box": '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>',
    "vb2_dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="4" y="15" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/>',
    "vb2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vb2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vb2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    "vb2_link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "vb2_branch": '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>',
    "vb2_sup": '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>',
    "vb2_trash": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>',
    "vb2_open": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "vb2_file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "vb2_check": '<path d="M5 12l5 5 9-10"/>',
    "vb2_addbox": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M12 8v8M8 12h8"/>',
    "vb2_image": '<rect x="4" y="5" width="16" height="14" rx="1.5"/><circle cx="9" cy="10" r="1.6"/><path d="M5 17l5-5 4 4 2-2 3 3"/>',
    "vb2_title": '<path d="M5 6h14M12 6v13"/>',
    "vb2_sub": '<path d="M5 8h10M10 8v10M15 13h5M17.5 13v6"/>',
    "vb2_para": '<path d="M5 7h14M5 11h14M5 15h14M5 19h9"/>',
    "vb2_info": '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5M12 7.6v.4"/>',
    "vb2_warn": '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5M12 17.2v.3"/>',
    "vb2_swatch": '<rect x="4" y="4" width="11" height="16" rx="1"/><path d="M15 8l4 1.5-3.5 10"/><path d="M4 14h11"/>',
    "vb2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "vb2_kbd": '<rect x="3" y="5" width="18" height="11" rx="1.5"/><path d="M7 9h1M11 9h1M15 9h1M8 12.5h8M9 19l3 2 3-2"/>',
    "vb2_fold": '<path d="M6 15l6-6 6 6"/>',
    "vb2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
}
for _k, _v in _I.items():
    IC.setdefault(_k, _v)

# 판 위 글 대비(WCAG, 계산값): 종이 #FCFCFC 위 먹 #202020 15.9:1 · 보조 #646464 5.8:1 · 링크 #4B3AA6 8.3:1 · 금 #76685A 5.3:1 · 위험 #B3261E 6.4:1
# 남청 머리 띠 #283152 위 글 #EEEEEE 11.0:1 · 메타 #b4b4b4 6.1:1
# 장면 띠 #202020 위 #EEEEEE 14.0:1 · 띠 위 링크 #8FB2F2 7.6:1 · 먹 #111 위 #eeeeee 16.3:1 · #b4b4b4 9.1:1 · #8c8c94 5.7:1

CSS = r"""
/* ═════ 4판 변형 B · 원고 · 추리 보드 · 위키 (vb_s2) ═════ */
.vb-2-v{--vb2-lk:#8FB2F2;--vb2-ac:#C4B8F4;--vb2-acon:#1E1A36;--vb2-hb:#283152;--vb2-hbt:#eeeeee;--vb2-hbs:#b4b4b4;--vb2-off:#222222;--vb2-kb:#222222;--vb2-cv:#191919;--vb2-press:rgba(238,238,238,.08)}
.ph.lt .vb-2-v{--vb2-lk:#3A4A8C;--vb2-ac:#4B3AA6;--vb2-acon:#FCFCFC;--vb2-off:#f0f0f0;--vb2-kb:#f0f0f0;--vb2-cv:#f0f0f0;--vb2-press:rgba(32,32,32,.06)}
.vb-2-v [hidden]{display:none!important}
.vb-2-v .tap{cursor:pointer}

/* ── 종이 — 안쪽 부품(v4 변수)을 종이 값으로 다시 선언. 메뉴 · 창 · 알림은 종이 밖(형제)에 둔다 ── */
.pf .vb-2-v .vb-2-paper{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#646464;--v4-ln:rgba(32,32,32,.16);--v4-ln2:rgba(32,32,32,.36);
  --v4-pn:#fcfcfc;--v4-solid:#fcfcfc;--v4-row:rgba(255,255,255,.5);--v4-in:#fcfcfc;--v4-band:%BAND_L%;--v4-cur:#ECEEF7;--v4-curbar:#3A4A8C;
  --v4-gold:#76685A;--v4-danger:#B3261E;--vb2-lk:#4B3AA6;--vb2-ac:#4B3AA6;--vb2-press:rgba(32,32,32,.06);background:#FCFCFC;color:#202020}
.vb-2-paper .v4-v .v4-pill.pr,.vb-2-paper .v4-pill.pr{--b:#202020;--f:#202020;--t:#FCFCFC;--d:rgba(252,252,252,.5)}
/* 화면 = 위 막대(먹, 앱 구조 그대로) + 종이 한 장(남청 머리 띠 = 분류 · 메타만 + 종이 몸). 위 24px(상태 줄)은 먹 */
.vb-2-doc{position:absolute;left:0;right:0;top:24px;bottom:var(--cb,0px);display:flex;flex-direction:column;z-index:1}
.vb-2-doc>.v4-top{position:relative;top:auto;flex:none;padding-right:2px}
.vb-2-psh{position:relative;flex:1;min-height:0;display:flex;flex-direction:column;box-shadow:inset 0 0 0 1px rgba(0,0,0,.12)}
.vb-2-hb{flex:none;height:26px;display:flex;align-items:center;gap:0;padding:0 12px;background:var(--vb2-hb);color:var(--vb2-hbt);font-size:10px;letter-spacing:.02em;white-space:nowrap;overflow:hidden}
.vb-2-hb b{font-weight:600}
.vb-2-hb span{color:var(--vb2-hbs)}.vb-2-hb span::before{content:"·";margin:0 6px;color:var(--vb2-hbs)}
.vb-2-pbody{position:relative;flex:1;min-height:0;overflow:hidden}
.vb-2-pbody{border:1px solid rgba(0,0,0,.12);border-top:0}
.ph.lt .vb-2-doc{box-shadow:none}

/* 위 막대 덧붙임 — 저장 상태 · 켜진 아이콘 */
.vb-2-top .sv{display:inline-flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t3);flex:none;padding:0 4px;white-space:nowrap}
.vb-2-top .sv.err{color:var(--v4-danger)}
.vb-2-top .ib.on{color:var(--v4-gold)}
.vb-2-top .ib{cursor:pointer}
.vb-2-top .ib.vb-2-menuon{color:var(--v4-t1)}
.vb-2-top.w0{top:0}

/* 고른 것(알약) = 금 테. 알약은 clip-path라 테 색(--b)을 금으로 */
.vb-2-v .v4-pill.on{--b:var(--v4-gold);--t:var(--v4-t1);--f:var(--v4-pn)}
.vb-2-v .v4-pill:active>span,.vb-2-v .v4-pill.prs>span{filter:brightness(1.35)}
.ph.lt .vb-2-v .v4-pill:active>span,.ph.lt .vb-2-v .v4-pill.prs>span,.vb-2-paper .v4-pill.prs>span{filter:brightness(.93)}
.vb-2-v .v4-pill.off{opacity:.38;pointer-events:none}
.vb-2-v .v4-pill.sm>span{height:36px;padding:0 15px;font-size:11.5px}
.vb-2-v .v4-pill.sm>span::before,.vb-2-v .v4-pill.sm>span::after{display:none}   /* 작은 알약(종류 · 칩 · 맞추기)은 안쪽 마름모를 뺀다 — 글과 붙어 어수선 */
.vb-2-tb{display:inline-flex;align-items:center;min-height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer}   /* 글 단추(앱 TextButton) */
.vb-2-v .v4-row.tap:active,.vb-2-v .v4-row.prs{background:var(--vb2-press)}

/* 떠 있는 주 단추(앱 ExtendedFAB 56dp = 44px) */
.vb-2-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.vb-2-v .v4-pill.vb-2-fab>span{height:42px;padding:0 24px}
.ph.lt .vb-2-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}

/* 판(메뉴) · 창 · 시트 — 먹 */
.vb-2-menu{position:absolute;z-index:6;width:196px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5);transform-origin:50% 0}
.vb-2-menu.upw{transform-origin:50% 100%}
.vb-2-menu .v4-row{cursor:pointer;background:none;border-color:transparent;margin:0;padding-left:8px}
.vb-2-menu .v4-row+.v4-row{margin-top:0;border-top-color:var(--v4-ln)}
.vb-2-menu .v4-row.off{opacity:.38;pointer-events:none}
.vb-2-menu .ml{font-size:9px;color:var(--v4-t3);padding:8px 8px 3px;letter-spacing:.02em}
.vb-2-menu hr{margin:2px 4px;background:var(--v4-ln2)}
.vb-2-menu .ck{width:20px;display:grid;place-items:center;color:var(--v4-t1)}
.ph.lt .vb-2-menu{box-shadow:0 12px 26px rgba(0,0,0,.16)}
.vb-2-dlg{top:50%;transform:translateY(-50%)}
.vb-2-dlg .v4-band{font-size:15px;line-height:1.55}
.vb-2-sheet .v4-band{font-size:17px}

/* ── 움직임: 종이가 아래에서 올라오고(rise) 펴짐(unfold) ── */
@keyframes vb2-rise{from{transform:translateY(36px);opacity:0}30%{opacity:1}to{transform:none;opacity:1}}
@keyframes vb2-open{from{clip-path:inset(0 22% 0 22%)}to{clip-path:inset(0 0 0 0)}}
@keyframes vb2-fade{from{opacity:0}to{opacity:1}}
@keyframes vb2-sheet{from{transform:translateY(100%)}to{transform:none}}
@keyframes vb2-unfold{from{opacity:0;transform:scaleY(.86)}to{opacity:1;transform:none}}
@keyframes vb2-card{from{opacity:0;transform:translateY(16px) scaleY(.9)}to{opacity:1;transform:none}}
@keyframes vb2-rule{from{transform:scaleX(0)}to{transform:none}}
.vb-2-mvp.go .vb-2-psh{animation:vb2-rise .3s cubic-bezier(.05,.7,.1,1) both}
.vb-2-mvp.go .vb-2-psh>.vb-2-hb{animation:vb2-open .3s cubic-bezier(.05,.7,.1,1) .09s both}
.vb-2-mvp.go .vb-2-pbody>*{animation:vb2-fade .18s linear .22s both}
.vb-2-mvp.go .vb-2-cp{animation:vb2-fade .2s linear both}
.vb-2-v .vb-2-up{animation:vb2-sheet .3s cubic-bezier(.05,.7,.1,1) both}
.vb-2-v .vb-2-dimin{animation:vb2-fade .2s linear both}
.vb-2-v .vb-2-menu.op{animation:vb2-unfold .15s cubic-bezier(.2,0,0,1) both}
.vb-2-v .v4-toast.op{animation:vb2-rise .22s cubic-bezier(.2,0,0,1) both}
.vb-2-v .v4-toast.op .rl{animation:vb2-rule .2s cubic-bezier(.2,0,0,1) both}
.vb-2-v .vb-2-c.new{animation:vb2-card .26s cubic-bezier(.2,0,0,1) both;transform-origin:50% 0}
.vb-2-pg.mv,.vb-2-specf.mv{border:0;background:none;border-radius:0;overflow:visible}
.vb-2-pg .rp,.vb-2-specf .rp{position:static;display:inline-block;margin-top:6px}
.mv.go .vb-2-upmv{animation:vb2-sheet .3s cubic-bezier(.05,.7,.1,1) both}
.mv.go .vb-2-dimmv{animation:vb2-fade .2s linear both}
.mv.go .vb-2-newc{animation:vb2-card .26s cubic-bezier(.2,0,0,1) .1s both;transform-origin:50% 0}
body.rm .mv.go .vb-2-upmv,body.rm .mv.go .vb-2-newc,body.rm .vb-2-mvp.go .vb-2-psh,body.rm .vb-2-v .vb-2-up,body.rm .vb-2-v .vb-2-menu.op,body.rm .vb-2-v .v4-toast.op,body.rm .vb-2-v .vb-2-c.new{animation:vb2-fade .15s linear both}
body.rm .vb-2-mvp.go .vb-2-psh>.vb-2-hb,body.rm .vb-2-mvp.go .vb-2-pbody>*,body.rm .vb-2-v .v4-toast.op .rl{animation:none}
body.rm .vb-2-v *{transition-duration:0s!important}
@media (prefers-reduced-motion:reduce){
 .mv.go .vb-2-upmv,.mv.go .vb-2-newc,.vb-2-mvp.go .vb-2-psh,.vb-2-v .vb-2-up,.vb-2-v .vb-2-menu.op,.vb-2-v .v4-toast.op,.vb-2-v .vb-2-c.new{animation:vb2-fade .15s linear both}
 .vb-2-mvp.go .vb-2-psh>.vb-2-hb,.vb-2-mvp.go .vb-2-pbody>*,.vb-2-v .v4-toast.op .rl{animation:none}
 .vb-2-v *{transition-duration:0s!important}}

/* ═════ 원고 ═════ */
.vb-2-bd{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:flex-end;gap:7px;padding:0 12px 10px}
.vb-2-b{position:relative;flex:none;padding:3px 4px;transition:transform .16s cubic-bezier(.2,0,0,1),box-shadow .16s,background-color .16s}
.vb-2-dl{display:flex;gap:8px;align-items:flex-start}
.vb-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px rgba(32,32,32,.3);background:#f0f0f0;display:grid;place-items:center;font:400 12px var(--fsr);color:#202020}
.vb-2-av svg.art{display:block;width:100%;height:100%}
.vb-2-dl .cl{flex:1;min-width:0}
.vb-2-nm{display:block;font:600 11px/1.3 var(--fsr);color:#202020;letter-spacing:.03em;margin:2px 0 2px}
.vb-2-nm.no{color:#646464;font-weight:400}
.vb-2-tx{font-size:12.5px;line-height:1.6;color:#202020}
.vb-2-dr{border:1px dashed rgba(32,32,32,.42);padding:6px 10px;font-size:11px;line-height:1.55;color:#646464}
.vb-2-sc{background:#202020;color:#eeeeee;padding:9px 12px;font:600 12.5px/1.5 var(--fsr);letter-spacing:.01em}
.vb-2-lk{color:var(--vb2-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vb-2-sc .vb-2-lk{color:#8FB2F2}
.vb-2-b.lift{z-index:4;background:#fcfcfc;transform:scale(1.01);box-shadow:0 6px 16px rgba(0,0,0,.2),0 0 0 1px rgba(32,32,32,.12)}
.vb-2-b.on{outline:1px solid var(--v4-gold);outline-offset:2px}
.vb-2-b.gone{display:none}
.vb-2-mt{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;padding:0 30px 30px}
.vb-2-mt .v4-empty b{font-size:16px}

/* 입력 묶음 — 먹, 아래 고정 */
.vb-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--v4-solid);border-top:1px solid var(--v4-ln);padding:6px 10px 9px;display:flex;flex-direction:column;gap:6px}
.ph.lt .vb-2-cp{background:#fcfcfc}
.vb-2-ctx{display:flex;align-items:center;gap:7px;min-height:38px;padding-left:10px;font-size:11px;color:var(--v4-t1);border:1px solid var(--v4-ln);background:var(--v4-row)}
.vb-2-ctx .ic{color:var(--v4-t2);flex:none}
.vb-2-ctx b{flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-2-mode{display:flex;gap:4px}
.vb-2-mode .v4-pill>span{padding:0 18px}
.vb-2-ir{display:flex;align-items:flex-end}
.vb-2-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) .06s}
.vb-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.vb-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.5px var(--vb2-ac)}
.vb-2-who .vb-2-av{width:30px;height:30px;box-shadow:none}
.vb-2-att{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;border:1px solid var(--v4-ln2);color:var(--v4-t1);opacity:0;transform:scale(.6);box-sizing:border-box}
.vb-2-cp[data-m=dr] .vb-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.vb-2-cp[data-m=dr] .vb-2-att{opacity:1;transform:none}
.vb-2-cp[data-m=sc] .vb-2-slot{width:0}
.vb-2-cp[data-m=sc] .vb-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
/* 입력칸 — 모양이 보낼 블록을 따른다(앱 그대로): 대사 = 양 끝 뾰족한 알약 · 지침 = 점선 · 장면 = 각진 굵은 테 */
.vb-2-fd{flex:1;min-width:0;background:var(--v4-ln2);padding:1px;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.vb-2-fd.on{background:var(--v4-gold)}
.vb-2-fi{min-height:36px;display:flex;align-items:center;padding:6px 18px;font-size:12px;line-height:1.45;color:var(--v4-t1);background:var(--v4-in);
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.vb-2-fi>span{min-width:0}
.vb-2-fi .pt{color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-2-cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-2px}
.vb-2-cp[data-m=dr] .vb-2-fd{background:none;clip-path:none;padding:0;border:1px dashed var(--v4-ln2)}
.vb-2-cp[data-m=dr] .vb-2-fi{clip-path:none;padding:6px 12px}
.vb-2-cp[data-m=sc] .vb-2-fd{clip-path:none;padding:1.5px;background:var(--v4-t2)}
.vb-2-cp[data-m=sc] .vb-2-fi{clip-path:none;padding:6px 12px;font-family:var(--fsr);font-weight:600}
.vb-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:var(--vb2-off);color:var(--v4-t3)}
.vb-2-send.go{background:var(--vb2-ac);color:var(--vb2-acon);cursor:pointer}
.vb-2-cp .vb-2-av,.vb-2-menu .vb-2-av{box-shadow:0 0 0 1px var(--v4-ln2);background:#222222;color:#eeeeee}
.ph.lt .vb-2-cp .vb-2-av,.ph.lt .vb-2-menu .vb-2-av{background:#f0f0f0;color:#202020}
.vb-2-menu .vb-2-av{width:26px;height:26px}

/* 장 목록 — 먹 행 */
.vb-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:4px 10px 0}
.vb-2-ch{position:relative;display:flex;align-items:center;min-height:56px;padding:6px 0 6px 12px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box;cursor:pointer}
.vb-2-ch+.vb-2-ch{margin-top:4px}
.vb-2-ch .tx{flex:1;min-width:0}
.vb-2-ch .tx b{display:block;font:400 13.5px/1.35 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-2-ch .tx i{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-style:normal;font-size:11px;line-height:1.45;color:var(--v4-t2);margin-top:1px}
.vb-2-ch .tx i.mt{color:var(--v4-t3)}
.vb-2-ch .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.vb-2-ch.on{box-shadow:0 0 0 1px var(--v4-gold)}

/* 펼친 화면 — 프로젝트 패널(먹 판) */
.vb-2-pp{position:absolute;left:0;top:0;bottom:0;width:213px;background:var(--v4-pn);border-right:1px solid var(--v4-ln2);padding:12px 8px 8px;display:flex;flex-direction:column;box-sizing:border-box;z-index:2}
.vb-2-pp .hd{padding:0 6px 8px;border-bottom:1px solid var(--v4-ln);margin-bottom:8px}
.vb-2-pp .hd small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vb-2-pp .hd b{display:block;font:400 16px/1.3 var(--fsr);color:var(--v4-t1)}
.vb-2-pp .sq{display:flex;gap:5px;margin-bottom:6px}
.vb-2-pp .sq span{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln);color:var(--v4-t2)}
.vb-2-pp .v4-in{min-height:38px;gap:8px;margin-bottom:4px}
.vb-2-pi{display:flex;align-items:center;gap:9px;min-height:38px;padding:0 8px;font-size:11px;color:var(--v4-t1)}
.vb-2-pi .ic{color:var(--v4-t2);flex:none}
.vb-2-pi .n{width:14px;text-align:right;font:300 13px var(--fd);color:var(--v4-gold);flex:none}
.vb-2-pi .w{margin-left:auto;font-size:9px;color:var(--v4-t2);display:flex;align-items:center;gap:4px}
.vb-2-pi .w::before{content:"";width:7px;height:7px;border-radius:50%;border:1.2px solid #A08F7C;background:#F4F1EA;box-sizing:border-box}
.vb-2-pi .t{margin-left:auto;font-size:9px;color:var(--v4-t2)}
.vb-2-pp .lb{font-size:9px;color:var(--v4-t3);margin:8px 8px 2px}
.vb-2-pp .sc2{flex:1;min-height:0;overflow:hidden}
.vb-2-pp .ft{margin-top:auto;border-top:1px solid var(--v4-ln);padding-top:2px}
.vb-2-ed{position:absolute;left:213px;right:0;top:0;bottom:0}

/* ═════ 추리 보드 — 먹 판 위에 단서판 부품(아이보리 찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 노드와 선에만 ═════ */
.vb-2-cv{position:absolute;left:0;right:0;top:74px;bottom:0;background:var(--vb2-cv);overflow:hidden;border-top:1px solid var(--v4-ln)}
.vb-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.vb-2-ln path{fill:none;stroke:rgba(238,238,238,.5);stroke-width:1.1;stroke-dasharray:1.6 2.4}
.vb-2-ln circle{fill:var(--vb2-cv);stroke:rgba(238,238,238,.7);stroke-width:1}
.vb-2-ln text{font:9.5px var(--fs);fill:#b4b4b4;paint-order:stroke;stroke:var(--vb2-cv);stroke-width:3px;stroke-linejoin:round}
.ph.lt .vb-2-ln path{stroke:rgba(32,32,32,.5)}.ph.lt .vb-2-ln circle{stroke:rgba(32,32,32,.65)}.ph.lt .vb-2-ln text{fill:#646464}
.vb-2-ln .new path,.vb-2-ln .new circle{clip-path:inset(0 100% 0 0);transition:clip-path .45s cubic-bezier(.2,0,0,1)}
.vb-2-ln .new text{opacity:0;transition:opacity .2s}
.ph.linked .vb-2-ln .new path,.ph.linked .vb-2-ln .new circle{clip-path:inset(0 0 0 0)}
.ph.named .vb-2-ln .new text{opacity:1}
.vb-2-c{position:absolute;cursor:pointer;filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.5)) drop-shadow(1px 4px 6px rgba(0,0,0,.3));transition:transform .14s cubic-bezier(.2,0,0,1)}
.ph.lt .vb-2-c{filter:drop-shadow(0 1px 1px rgba(0,0,0,.2)) drop-shadow(1px 3px 5px rgba(0,0,0,.14))}
.vb-2-n{position:absolute;inset:0;background:#F4F1EA;color:#202020;padding:10px 11px 9px;font-size:11px;line-height:1.4;box-sizing:border-box}
.ph.lt .vb-2-n,.ph.lt .vb-2-p{background:#fcfcfc}
.vb-2-n .k{display:block;font-size:9px;color:#646464;margin-bottom:2px}
.vb-2-n .ft{position:absolute;right:10px;bottom:7px;font-size:9px;color:#646464}
.vb-2-p{position:absolute;inset:0;background:#F4F1EA;padding:4px 4px 0}
.vb-2-p svg.art{display:block;width:100%}
.vb-2-p .cp{display:block;padding:3px 2px 0;font-size:11px;line-height:1.25;color:#202020;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-2-p .cp i{font-style:normal;color:#646464;font-size:9px;margin-left:4px}
.vb-2-c .sel{position:absolute;inset:-5px;border:1px solid var(--v4-gold);opacity:0;transition:opacity .12s;pointer-events:none}
.vb-2-c.on .sel{opacity:1}
.vb-2-c.on{transform:translateY(-2px)}
.vb-2-c.miss{filter:none;opacity:.55}
.vb-2-c.miss .vb-2-p{background:none;outline:1px dashed var(--v4-ln2);outline-offset:-1px}
.vb-2-c.miss .vb-2-p svg{opacity:.25}
.vb-2-fit{position:absolute;right:8px;top:8px;z-index:2}
.vb-2-stale{position:absolute;left:8px;top:8px;z-index:2}
/* 고른 노드 아래 막대 — 먹 판 + 칸 다섯(56dp = 46px) */
.vb-2-acts{left:8px;right:8px;bottom:10px;padding:7px;box-shadow:0 10px 24px rgba(0,0,0,.5)}
.ph.lt .vb-2-acts{box-shadow:0 8px 20px rgba(0,0,0,.14)}
.vb-2-acts .hd{font:400 13px/1.3 var(--fsr);color:var(--v4-t1);padding:0 3px 7px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-2-acts .hd i{font:9.5px var(--fs);font-style:normal;color:var(--v4-t2);margin-left:6px}
.vb-2-acts .rw{display:flex;gap:4px}
.vb-2-ac{flex:1;height:46px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:9.5px;color:var(--v4-t1);border:1px solid var(--v4-ln);background:var(--v4-row);cursor:pointer;box-sizing:border-box}
.vb-2-ac .ic{color:var(--v4-t2)}
.vb-2-ac.pr{background:#F4F1EA;border-color:#F4F1EA;color:#202020}.vb-2-ac.pr .ic{color:#202020}
.ph.lt .vb-2-ac.pr{background:#202020;border-color:#202020;color:#F4F1EA}.ph.lt .vb-2-ac.pr .ic{color:#F4F1EA}
.vb-2-ac.off{opacity:.38;pointer-events:none}
.vb-2-ac:active,.vb-2-ac.prs{background:var(--vb2-press);border-color:var(--v4-ln2)}
.vb-2-ac.dg{color:var(--v4-danger)}.vb-2-ac.dg .ic{color:var(--v4-danger)}
/* 연결 안내 — 괘선 사이 알림, 마름모만 보라(앱: 잇기 = 지금 · 나의 동작 = 보라 테) */
.vb-2-hint{top:84px;bottom:auto}
.vb-2-hint .rl::after{background:var(--vb2-ac)!important}
/* 시트 안 */
.vb-2-pair{display:flex;align-items:center;gap:8px;font:400 13px/1.3 var(--fsr);color:var(--v4-t1);margin-top:12px}
.vb-2-pair i{font-style:normal;color:var(--v4-t2)}
.vb-2-q{font-size:11px;line-height:1.55;color:var(--v4-t2);margin-top:6px;white-space:pre-line}
.vb-2-sheet .v4-in{margin-top:16px}
.vb-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
.vb-2-ft{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.vb-2-ck{width:18px;height:18px;border:1px solid var(--v4-ln2);display:grid;place-items:center;flex:none;color:#202020;box-sizing:border-box}
.vb-2-ck.on{background:#F4F1EA;border-color:#F4F1EA}
.ph.lt .vb-2-ck.on{background:#202020;border-color:#202020;color:#F4F1EA}
.vb-2-gl{font-size:9px;color:var(--v4-t3);margin:10px 2px 4px;letter-spacing:.02em}
.vb-2-rel{display:flex;align-items:center;gap:5px;font-size:10px;color:var(--v4-t2);padding:3px 4px 6px 40px}
.vb-2-rel b{font-weight:400;color:var(--vb2-lk)}
.vb-2-side{position:absolute;right:0;top:50px;bottom:0;width:214px;background:var(--v4-pn);border-left:1px solid var(--v4-ln2);padding:14px 12px;box-sizing:border-box}
.vb-2-side .hd small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.04em}
.vb-2-side .hd b{display:block;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vb-2-side .acol{display:grid;gap:6px;margin:12px 0}
.vb-2-side .acol .v4-pill>span{justify-content:flex-start}

/* ═════ 위키 ═════ */
.vb-2-pg2{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:8px 13px 0}
.vb-2-find{gap:8px;color:var(--v4-t3)}
.vb-2-find .ic{color:var(--v4-t2)}
.vb-2-chipr{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;margin:10px -13px 10px;padding:0 13px}
.vb-2-chipr::-webkit-scrollbar{display:none}
.vb-2-chipr .v4-pill>span{font:400 11.5px/1 var(--fs);padding:0 16px;gap:4px}
.vb-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.vb-2-card{min-height:118px;padding:9px 9px 7px;display:flex;flex-direction:column;gap:3px;background:var(--v4-row);border:1px solid var(--v4-ln);cursor:pointer;box-sizing:border-box}
.vb-2-card:active,.vb-2-card.prs{background:var(--vb2-press)}
.vb-2-card .hd{display:flex;align-items:center;gap:6px;font-size:9px;color:var(--v4-t2)}
.vb-2-card .ti{display:flex;align-items:center;gap:3px;font:400 13.5px/1.3 var(--fsr);color:var(--v4-t1);margin-top:2px}
.vb-2-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-2-card .ds{font-size:11px;line-height:1.4;color:var(--v4-t2);height:31px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vb-2-card .af{display:flex;align-items:center;gap:3px;font-size:9px;color:var(--v4-t3);height:15px;margin-top:auto}
.vb-2-pt{flex:none;line-height:0;box-shadow:0 0 0 1px var(--v4-ln2)}
.vb-2-pt svg.art{display:block}
.vb-2-bdg{flex:none;width:25px;height:25px;display:grid;place-items:center;border:1px solid var(--v4-ln2);color:var(--v4-t2);box-sizing:border-box}
.vb-2-fav{color:var(--v4-gold);flex:none;display:inline-grid}
.vb-2-wempty{grid-column:1/-1;padding:36px 10px 0}
/* 문서(종이 몸) */
.vb-2-dc{position:absolute;inset:0;overflow:hidden;padding:12px 14px 0}
.vb-2-head{display:flex;gap:12px;align-items:flex-start}
.vb-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.vb-2-head h3{margin:0;display:flex;align-items:center;gap:5px;font:400 21px/1.25 var(--fd);color:#202020}
.vb-2-sb{font-size:11.5px;line-height:1.45;color:#646464}
.vb-2-aff{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:#646464}
.vb-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.vb-2-tag{font-size:9.5px;color:#646464;border:1px solid rgba(32,32,32,.3);padding:2px 9px;border-radius:999px}
.vb-2-ib{border:1px solid rgba(32,32,32,.22);margin-top:12px;background:rgba(255,255,255,.45)}
.vb-2-ib .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid rgba(32,32,32,.12);font-size:11px;color:#202020}
.vb-2-ib .r:first-of-type{border-top:0}
.vb-2-ib .r.lkr{min-height:38px}
.vb-2-ib .r i{font-style:normal;font-size:9.5px;color:#646464;width:66px;flex:none}
.vb-2-ibh{display:flex;align-items:center;gap:9px;padding:8px 10px;background:var(--vb2-hb);color:#eeeeee}
.vb-2-ibh b{display:block;font:400 15px/1.25 var(--fd)}
.vb-2-ibh small{display:block;font:400 10px var(--fsr);color:var(--vb2-hbs);margin-top:1px}
.vb-2-ibh .bx{width:30px;height:30px;display:grid;place-items:center;border:1px solid rgba(238,238,238,.4);flex:none}
.vb-2-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;border-bottom:1px solid rgba(32,32,32,.22);font:400 16px/1.3 var(--fsr);color:#202020}
.vb-2-sec .no{margin-right:7px}
.vb-2-sec .tx{flex:1}
.vb-2-sec .fo{width:38px;height:38px;display:grid;place-items:center;color:#646464;margin-right:-8px}
.vb-2-pp2{font-size:12px;line-height:1.65;color:#202020;margin:8px 0 0}
.vb-2-fn{color:var(--vb2-lk);font-size:9px;vertical-align:super;font-weight:600}
.vb-2-qt{display:flex;gap:11px;margin-top:10px}
.vb-2-qt::before{content:"";width:2.5px;flex:none;background:rgba(32,32,32,.35)}
.vb-2-qt div{font:400 12.5px/1.6 var(--fsr);color:#202020}
.vb-2-qt small{display:block;font:10px var(--fs);color:#646464;margin-top:3px}
.vb-2-co{border:1px solid rgba(32,32,32,.22);padding:8px 10px;margin-top:10px;background:rgba(255,255,255,.45)}
.vb-2-co .h{display:flex;align-items:center;gap:7px;font:400 12px var(--fsr);color:#202020}
.vb-2-co p{margin:4px 0 0 25px;font-size:11px;line-height:1.55;color:#202020}
.vb-2-h{font:400 16px/1.3 var(--fsr);color:#202020;margin:16px 0 4px}
.vb-2-h.s{font-size:13px;color:#646464;margin-top:10px}
.vb-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:#202020;padding:5px 0;border-top:1px solid rgba(32,32,32,.16)}
.vb-2-fl b{color:var(--vb2-lk);font-weight:600;width:30px;flex:none}
.vb-2-rl{display:flex;align-items:center;min-height:38px;border-top:1px solid rgba(32,32,32,.12);gap:10px;cursor:pointer}
.vb-2-rl .n{flex:1;font:400 12.5px var(--fsr);color:#202020;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-2-rl .l{font-size:11px;color:var(--vb2-lk)}
.vb-2-ev{display:flex;gap:8px;min-height:38px;border-top:1px solid rgba(32,32,32,.12);padding:6px 0;align-items:flex-start}
.vb-2-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:#202020;line-height:1.4}
.vb-2-ev .n{font:400 12.5px/1.3 var(--fsr);color:#202020}
.vb-2-ev .n small{display:block;font:9.5px var(--fs);color:#646464;margin-top:2px}
/* 편집 */
.vb-2-edit{position:relative;margin-top:8px;padding:2px 0 4px;font-size:12px;line-height:1.65;color:#202020}
.vb-2-edit .vb-2-cur{background:#202020;height:15px;width:1.5px}
.vb-2-tbar{position:absolute;left:0;right:0;bottom:210px;height:38px;background:var(--v4-solid);border-top:1px solid var(--v4-ln2);display:flex;align-items:center;padding:0 2px 0 4px;z-index:4}
.ph.lt .vb-2-tbar{background:#fcfcfc}
.vb-2-tbar .tl{height:38px;display:flex;align-items:center;gap:3px;padding:0 7px;font-size:11px;color:var(--v4-t1);flex:none;cursor:pointer;white-space:nowrap}
.vb-2-tbar .tl .ic{color:var(--v4-t2)}
.vb-2-tbar .sp{flex:1}
.vb-2-tbar .kb{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vb-2-kb{position:absolute;left:0;right:0;bottom:0;height:210px;background:var(--vb2-kb);z-index:4;display:grid;place-items:center;font-size:9.5px;color:var(--v4-t3)}
.vb-2-bs{position:absolute;left:0;right:0;bottom:0;height:210px;border-width:1px 0 0;padding:0 9px;z-index:5}
.vb-2-bs .hd{display:flex;align-items:center;height:42px;padding-left:4px}
.vb-2-bs .hd .v4-h{flex:1}
.vb-2-tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:5px}
.vb-2-tile{min-height:72px;display:flex;flex-direction:column;align-items:flex-start;gap:2px;padding:8px 6px 6px 7px;border:1px solid var(--v4-ln);background:var(--v4-row);cursor:pointer;box-sizing:border-box}
.vb-2-tile .ic{color:var(--v4-t2)}
.vb-2-tile b{font-weight:400;font-size:11px;line-height:1.25;color:var(--v4-t1);white-space:nowrap;letter-spacing:-.02em}
.vb-2-tile i{font-style:normal;font-size:9px;line-height:1.3;color:var(--v4-t3);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vb-2-tile:active{background:var(--vb2-press)}
.vb-2-wed.sheet .vb-2-tbar,.vb-2-wed.sheet .vb-2-kb{display:none}
.vb-2-wed:not(.sheet) .vb-2-bs{display:none}
.vb-2-wed.sheet .vb-2-bs{animation:vb2-fade .12s linear both}
.vb-2-wed.sheet .vb-2-doc{bottom:210px!important}
/* 펼친 위키: 종이 두 칸 */
.vb-2-wl{position:absolute;left:0;top:0;bottom:0;right:244px;overflow:hidden;padding:14px 24px 0 22px}
.vb-2-wr{position:absolute;right:0;top:0;bottom:0;width:244px;border-left:1px solid rgba(32,32,32,.16);padding:12px 12px 0;overflow:hidden;box-sizing:border-box}
.vb-2-wr .vb-2-ib{margin-top:0}
.vb-2-wr .vb-2-h{margin:10px 0 2px}.vb-2-wr .vb-2-h.s{margin-top:6px}

/* ═════ 부품 상태 판(사양) ═════ */
figure.pf.vb-2-specf{width:300px}
.vb-2-spec{width:300px;box-sizing:border-box;background:#111111;color:#eeeeee;padding:12px 12px 14px;border-radius:14px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.vb-2-spec.lt{background:#F4F1EA;color:#202020;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.vb-2-spec .sl{font-size:9.5px;color:var(--v4-t3);margin:10px 0 5px;letter-spacing:.02em}
.vb-2-spec .sl:first-child{margin-top:0}
.vb-2-spec .sr{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.vb-2-spec .cap{display:block;font-size:9px;color:var(--v4-t3);margin-top:3px;text-align:center}
.vb-2-spec .cell{display:flex;flex-direction:column;align-items:center}
.vb-2-spec .sw{display:flex;align-items:center;gap:8px;font-size:10px;line-height:1.35}
.vb-2-spec .sw i{width:26px;height:26px;flex:none;box-shadow:inset 0 0 0 1px rgba(128,128,128,.4)}
.vb-2-spec .pap{padding:8px 10px}
.vb-2-spec .bar{display:flex;align-items:center;height:38px;padding:0 8px;background:#111111;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);color:#eeeeee;gap:10px;font-size:9.5px}
.vb-2-spec .vb-2-hb{--vb2-hb:#283152;--vb2-hbt:#eeeeee;--vb2-hbs:#b4b4b4}
.vb-2-brel .vb-2-ln .new path,.vb-2-brel .vb-2-ln .new circle{clip-path:none}.vb-2-brel .vb-2-ln .new text{opacity:1}
"""
CSS = CSS.replace("%BAND_L%", BAND_L)

# ───────── 공통 ─────────
SAVE = {"저장됨": ("vb2_cloud", ""), "저장 중": ("vb2_sync", ""), "저장 실패": ("vb2_err", "err")}


def save_html(state="저장됨"):
    i, c = SAVE[state]
    return f'<span class="sv{(" " + c) if c else ""}">{ic(i, 13, 1.5)}{state}</span>'


def tbar(title, small="", lead="menu", right=(), save=None, style="", cls=""):
    """위 막대(2단 머리) + 저장 상태 + 오른쪽 아이콘. right 항목 = 이름 또는 (이름, 켬, 속성)."""
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    sv = save_html(save) if save else ""
    rt = ""
    for r in right:
        r = tuple(r) if isinstance(r, tuple) else (r,)
        name, on, attrs = r[0], (r[1] if len(r) > 1 else False), (r[2] if len(r) > 2 else "")
        rt += f'<span class="ib{" on" if on else ""}" {attrs}>{ic(name, 18, 1.5)}</span>'
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-top vb-2-top{(" " + cls) if cls else ""}"{st}>{ld}<span class="tt">{sm}<b>{title}</b></span>{sv}{rt}</div>'


def hband(kind, *meta):
    """종이 머리 띠 — 분류 · 메타만(위 막대 제목을 되풀이하지 않음, 변형 B 공통)."""
    return f'<div class="vb-2-hb"><b>{kind}</b>' + "".join(f"<span>{m}</span>" for m in meta) + "</div>"


MS_BAND = hband("2장", "블록 24")
WK_BAND = hband("인물", "마지막 수정 오늘")


def paper_doc(head, body, cb=0, style="", meta=""):
    """위 막대(먹, 앱 그대로) + 종이 한 장(남청 머리 띠 = 메타 + 종이 몸)."""
    return (f'<div class="vb-2-doc" style="--cb:{cb}px;{style}">{head}'
            f'<div class="vb-2-psh">{meta}<div class="vb-2-pbody vb-2-paper">{body}</div></div></div>')


def fig(body, dark=True, cls="", label="", sub=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vb-2-pg{(' ' + cls) if cls else ''}", label=label, sub=sub)


def wfig(body, label, sub, h=460, dark=True):
    return wide(body, "ink", dark, label=label, sub=sub, h=h).replace('class="pf wide"', 'class="pf wide v4 v4g-ink vb-2-pg"', 1)


def wrap(inner, cls=""):
    return f'<div class="v4-v v4-s vb-2-v{(" " + cls) if cls else ""}">{inner}</div>'


def mrow(label, icon, cls="", attrs="", end=""):
    return row(label, icon=icon, cls=("tap " + cls).strip(), attrs=attrs, end=end)


def noicon(h):
    """4판 키트 빈 상태에서 아이콘을 뺀다 — 앱 EmptyState(Components.kt 297)는 제목 + 안내 글뿐."""
    return re.sub(r'<span class="ei">.*?</span>', "", h, count=1)


def replay():
    return '<button class="rp" type="button">다시 보기</button>'


def spec(inner, label, sub="", light=False, cls=""):
    lt = " lt" if light else ""
    return (f'<figure class="pf vb-2-specf{(" " + cls) if cls else ""}"><div class="v4-v{lt or " ink"} vb-2-v vb-2-spec{lt}">{inner}</div>'
            f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption></figure>')


# ═════════════════════ 원고 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="vb-2-av"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="vb-2-lk">\1</span>', t)


def block(b, cls=""):
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="vb-2-dl">{av(who)}<div class="cl"><span class="vb-2-nm">{who}</span>'
                 f'<div class="vb-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="vb-2-dr">{linked(text)}</div>'
    else:
        inner = f'<div class="vb-2-sc">{linked(text)}</div>'
    return f'<div class="vb-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def body_blocks(lift=None, sel=None, style=""):
    out = []
    for b in BLOCKS:
        cls = " ".join(c for c, on in (("lift", b[0] == lift), ("on", b[0] == sel)) if on)
        out.append(block(b, cls))
    return f'<div class="vb-2-bd" style="{style}">{"".join(out)}</div>'


def ed_head(title="사라진 은 식기", save="저장됨", style=""):
    return tbar(title, small="원고", lead="back", save=save, style=style)


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, focus=False):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="vb-2-ctx">{ic("pen" if k == "edit" else "vb2_ins", 15, 1.5)}<b>{label}</b>{pill(act, cls="sm")}</div>'
    modes = "".join(pill(n, cls="sm" + (" on" if m == mode else ""), attrs=f'data-m="{m}"') for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = f'<span>{text}<span class="vb-2-cur"></span></span>' if text else (f'<span class="pt">{ph}</span>' if not focus else f'<span><span class="vb-2-cur"></span></span><span class="pt">{ph}</span>')
    send = "vb-2-send go" if text else "vb-2-send"
    return (f'<div class="vb-2-cp" data-m="{mode}">{c}<div class="vb-2-mode">{modes}</div>'
            f'<div class="vb-2-ir"><div class="vb-2-slot"><span class="vb-2-who" data-a="who">{av(who)}</span>'
            f'<span class="vb-2-att">{ic("clip", 18, 1.5)}</span></div>'
            f'<div class="vb-2-fd{" on" if (focus or text) else ""}"><div class="vb-2-fi">{fd}</div></div><span class="{send}">{ic("vb2_send", 17, 1.5)}</span></div></div>')


CB = 102      # 입력 묶음 높이(종류 줄 38 + 입력 줄 38 + 여백)


def block_menu():
    rows = (mrow("수정", "pen", attrs='data-a="edit"')
            + mrow("대사로 변경", "vb2_swap", "to-dl") + mrow("지침으로 변경", "vb2_swap", "to-dr") + mrow("장면으로 변경", "vb2_swap", "to-sc")
            + mrow("위로 옮기기", "vb2_up") + mrow("아래로 옮기기", "vb2_down") + mrow("아래에 삽입", "vb2_ins")
            + "<hr>" + mrow("삭제", "vb2_trash", "dg", attrs='data-a="del"'))
    return f'<div class="v4-pn vb-2-menu vb-2-bm" hidden>{rows}</div>'


def speaker_menu(current="리안", hidden=False, style=""):
    def person(n):
        ck = f'<span class="ck">{ic("vb2_check", 16, 1.8)}</span>' if n == current else '<span class="ck"></span>'
        return (f'<div class="v4-row tap" data-who="{n}"><span class="ico">{av(n, 26)}</span>'
                f'<span class="tx">{n}</span>{ck}</div>')
    rows = ('<div class="ml">이 장의 화자 · 최근 쓴 순</div>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<hr><div class="ml">인물</div>' + person("왕비 엘리너")
            + '<hr>' + mrow("이름 없음", "vb2_noname", attrs='data-who=""') + mrow("새 인물…", "vb2_padd"))
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn vb-2-menu vb-2-spk upw{"" if hidden else " op"}"{st}{" hidden" if hidden else ""}>{rows}</div>'


def ed_live():
    b = wrap(paper_doc(ed_head(), body_blocks(), cb=CB, meta=MS_BAND)
             + composer("dl", "리안") + speaker_menu(hidden=True, style=f"left:6px;bottom:{CB - 44}px"))
    return fig(b, cls="vb-2-mlive",
               label="① 장 편집기 — 종이 위 대사 · 지침 · 장면 (눌러 보기)",
               sub="위 막대(← · 「원고」 / 장 제목 · 저장됨)는 앱 그대로 먹. 읽고 쓰는 면은 종이 #FCFCFC, 그 위 남청 머리 띠에는 「2장 · 블록 24」 메타만(제목을 되풀이하지 않음 — 변형 B 공통, (흐름 변경) 앱에 없는 띠 · 장 번호는 앱 편집기 화면에 안 보임). 입력 묶음은 먹. "
                   "아래 「대사 · 지침 · 장면」을 누르면 왼쪽 칸(화자 초상 → 문서 연결 클립 → 없음)과 입력칸 모양 · 자리 글이 앱 그대로 바뀌고(칸 0.24초도 앱 그대로), 대사일 때 초상을 누르면 화자 메뉴가 위로 펴진다. "
                   "고른 종류 = 금 테 알약(대화 선택지 · 탭 지금 칸). 대사는 판 없는 자막: 초상 28px(36dp) · 이름 세리프 11px · 글 12.5px(16sp).")


def ed_menu():
    dlg = ('<div class="v4-dim vb-2-dimin" hidden></div><div class="v4-pn v4-dlg vb-2-dlg vb-2-del" hidden>' + band("블록을 삭제할까요?", sm=True)
           + f'<p class="d" data-pv>「{M.preview(BLOCKS[2])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.</p>'
           + '<div class="v4-acts">' + pill("취소", attrs='data-a="no"') + pill("삭제", "dg", attrs='data-a="yes"') + '</div></div>')
    tst = toast("블록을 삭제했어요", action="되돌리기", style=f"bottom:{CB + 10}px").replace('class="v4-toast', 'hidden class="v4-toast', 1)
    b = wrap(paper_doc(ed_head(), body_blocks(), cb=CB, meta=MS_BAND) + composer("dl", "리안") + block_menu() + dlg + tst)
    return fig(b, cls="vb-2-mdm",
               label="② 블록을 길게 → 블록 메뉴(열린 채 시작) → 삭제 확인 → 되돌리기 (눌러 보기)",
               sub="블록을 0.45초 누르면(마우스는 오른쪽 단추도) 그 블록이 살짝 들리고(흰 종이 · 그림자 · 1.01배, 앱 그대로) 먹 판 메뉴가 그 자리에서 0.16초 펴진다: 수정 · (지금 종류 빼고) ○○로 변경 · 위로 · 아래로 옮기기 · 아래에 삽입 · 괘선 · 삭제(붉은 글). "
                   "아래 자리가 모자라면 위로 펴진다. 「삭제」 → 붓질 띠 제목 확인 창 → 괘선 사이 알림이 올라오며 괘선이 가운데서 펴짐 → 「되돌리기」.")


def ed_speaker():
    b = wrap(paper_doc(ed_head(), body_blocks(), cb=CB, meta=MS_BAND) + composer("dl", "리안")
             + speaker_menu(style=f"left:6px;bottom:{CB - 44}px"))
    return fig(b, label="③ 화자 초상을 누름 → 화자 메뉴(위로 펴짐)",
               sub="입력 묶음 초상 위로 먹 판 메뉴: 「이 장의 화자 · 최근 쓴 순」 → 「인물」 → 이름 없음 · 새 인물…, 지금 화자에 ✓(먹 글 색 — 금은 테에만). 초상 없는 인물은 첫 글자. 줄 46px. "
                        "메뉴는 종이 밖(먹)이라 종이 위에 떠도 읽는 면과 섞이지 않는다.")


CHAPTERS = M.CHAPTERS


def ch_rows():
    out = []
    for i, (t, s) in enumerate(CHAPTERS):
        mt = ' class="mt"' if s == "비어 있음" else ""
        out.append(f'<div class="vb-2-ch" data-i="{i}"><span class="tx"><b>{t}</b><i{mt}>{s}</i></span>'
                   f'<span class="mo" data-a="more" aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></div>')
    return "".join(out)


def ms_list():
    menu = ('<div class="v4-pn vb-2-menu vb-2-cm" style="width:178px" hidden>' + mrow("제목 수정", "pen")
            + mrow("위로 옮기기", "vb2_up", attrs='data-u') + mrow("아래로 옮기기", "vb2_down", attrs='data-d') + mrow("보관", "vb2_box") + '</div>')
    b = wrap(tbar("원고", lead="menu", save="저장됨") + f'<div class="vb-2-ls">{ch_rows()}</div>'
             + pill("새 장", "pr", icon="plus", cls="vb-2-fab") + menu)
    return fig(b, cls="vb-2-mcl",
               label="④ 원고 — 장 목록 (⋮ 눌러 보기)",
               sub="목록은 읽는 면이 아니라 먹 그대로: 짙은 반투명 행 + 1px 회색 테(설정 행 · 대화 선택지 · 의뢰 상세 판), 행 56px. 장 제목 세리프 13.5px · 「블록 N · 마지막 줄」 두 줄 11px · ⋮ 38px. "
                   "⋮ → 제목 수정 · 위로 · 아래로 옮기기 · 보관(맨 위 줄 「위로」 · 맨 아래 줄 「아래로」는 끔). 떠 있는 아이보리 알약 「새 장」은 앱 FAB 자리.")


def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = wrap(paper_doc(ed_head(save="저장 중"), body_blocks(sel="b5", style="padding-bottom:12px"), cb=CB + 44, meta=MS_BAND)
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt))
    return fig(b, dark=False,
               label="⑤ 밝게 — 블록 메뉴 「수정」 뒤(수정 중)",
               sub="밝게는 바탕이 4판 키트 아이보리 #F4F1EA, 종이는 어둡게와 같은 #FCFCFC + 1dp 선이라 둘이 갈린다. 머리 띠도 같은 남청 #283152. 입력 묶음은 흰 면. "
                   "고친 블록 = 가는 금 테(앱은 보라 테), 「수정 중」 + 취소, 입력칸 금 테(포커스) · 보내기 보라(앱 그대로). 위 막대 「저장 중」.")


def ed_motion():
    em = noicon(empty("quill", "첫 블록을 써 보세요", "아래 입력란에 쓰고 보내기를 누르세요.<br>프로필을 누르면 화자를 변경할 수 있어요."))
    b = wrap(paper_doc(ed_head(title="왕비의 편지"), f'<div class="vb-2-mt">{em}</div>', cb=CB, meta=hband("5장", "비어 있음")) + composer("dl", "리안"))
    return fig(b, cls="mv vb-2-mvp",
               label="⑥ 움직임 — 장을 열 때 종이가 올라오고 펴짐 · 빈 장",
               sub="(새 효과) 종이 한 장(머리 띠 + 몸, 위 막대는 그대로)이 36px(46dp) 아래에서 올라온다 300ms cubic-bezier(.05,.7,.1,1)(vb.rise) · 처음 30%에 불투명. 그동안 머리 띠가 가운데 56%에서 양옆으로 펴진다 260ms(100ms 늦게). 종이 위 글은 220ms 뒤 180ms 투명도. "
                   "입력 묶음은 투명도만 200ms. 동작 줄이기면 즉시(위치 이동 · 펴짐 없음 — 페이지 공통 규칙이 폰 안 움직임을 1ms로). 늘 도는 움직임 없음. 빈 장 글은 앱 그대로(Editor.kt 680–693). 화면에 들어오면 한 번 재생 — " + replay())


def ed_wide():
    pi = lambda icon, label, cls="", end="": f'<div class="vb-2-pi{(" " + cls) if cls else ""}">{ic(icon, 16, 1.5)}{label}{end}</div>'
    chs = "".join(f'<div class="vb-2-pi{" v4-cur" if i == 1 else ""}"><span class="n">{i + 1}</span>{t}{"<span class=w>쓰는 중</span>" if i == 1 else ""}</div>'
                  for i, (t, _) in enumerate(CHAPTERS))
    panel = ('<div class="vb-2-pp"><div class="hd"><small>프로젝트</small><b>은빛 궁전의 밤</b></div>'
             f'<div class="sq"><span>{ic("book", 17, 1.5)}</span><span>{ic("set", 17, 1.5)}</span><span>{ic("vb2_staro", 16, 1.5)}</span></div>'
             f'<div class="v4-in">{ic("search", 15, 1.5)}<span class="ph0">이 프로젝트 검색</span></div>'
             + pi("vb2_dash", "개요") + pi("vb2_note", "원고", "v4-cur") + pi("nodes", "추리 보드") + pi("wiki", "위키")
             + pi("vb2_staro", "즐겨찾기", end='<span class="t">2</span>')
             + f'<div class="sc2"><div class="lb">장</div>{chs}<div class="lb">최근 위키 문서</div>'
             + '<div class="vb-2-pi">실버리움</div><div class="vb-2-pi">에드먼드 그레이</div></div>'
             + f'<div class="ft">{pi("vb2_tune", "앱 설정")}</div></div>')
    ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="vb-2-ed">'
          + paper_doc(ed_head(), body_blocks(sel="b6", style="padding:0 18px 10px"), cb=CB + 44, style="top:0", meta=MS_BAND)
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')
    return wfig(wrap(panel + ed), h=500,
                label="⑦ 펼친 화면 — 프로젝트 패널(먹) + 종이 편집기 (아래에 삽입 · 지침)",
                sub="앱 그대로 넓은 창(840dp 이상)은 프로젝트 패널 280dp가 늘 보이고 편집기는 남은 칸 전부(장 목록 칸은 편집기 칸이 840dp 이상일 때만 — 이 너비엔 없음). "
                    "패널 = 먹 판, 지금 자리(원고 · 2장) = 남청 판 + 세로 띠, 장 번호 = 가는 세리프 금 숫자. 편집기는 종이 — 이 화면에서 종이 몸은 약 37%, 나머지는 먹. "
                    "기준 블록 금 테, 「…」 아래에 삽입 중 + 끝내기, 지침이라 왼쪽 칸은 클립.")


def ms_spec():
    pills = "".join(f'<span class="cell">{pill(n, cls="sm" + c)}<span class="cap">{cap}</span></span>'
                    for n, c, cap in (("대사", "", "기본"), ("대사", " prs", "눌림"), ("대사", " on", "고름 · 금 테"), ("대사", " off", "끔 38%")))
    fd = lambda inner, cls="", m="dl": f'<div class="vb-2-cp" data-m="{m}" style="position:relative;border:0;padding:0;background:none"><div class="vb-2-ir"><div class="vb-2-fd{cls}" style="width:120px;flex:none"><div class="vb-2-fi">{inner}</div></div></div></div>'
    fields = (f'<span class="cell">{fd("<span class=pt>리안의 대사</span>")}<span class="cap">빈 칸</span></span>'
              f'<span class="cell">{fd("<span><span class=vb-2-cur></span></span>", " on")}<span class="cap">포커스 · 금 테</span></span>'
              f'<span class="cell">{fd("<span class=pt>지침</span>", m="dr")}<span class="cap">지침 · 점선</span></span>'
              f'<span class="cell">{fd("<span class=pt>장면</span>", m="sc")}<span class="cap">장면 · 굵은 테</span></span>')
    sends = (f'<span class="cell"><span class="vb-2-send" style="margin:0">{ic("vb2_send", 17, 1.5)}</span><span class="cap">끔</span></span>'
             f'<span class="cell"><span class="vb-2-send go" style="margin:0">{ic("vb2_send", 17, 1.5)}</span><span class="cap">켬 · 보라</span></span>'
             f'<span class="cell"><span class="vb-2-who" style="width:38px">{av("리안")}</span><span class="cap">지금 화자 · 보라 고리</span></span>')
    bar = ('<div class="bar">' + save_html("저장 중") + save_html("저장됨")
           + '<span class="sv" style="color:#F2B8B5;display:inline-flex;align-items:center;gap:3px">' + ic("vb2_err", 13, 1.5) + '저장 실패</span></div>')
    sw = lambda c, t: f'<div class="sw"><i style="background:{c}"></i><span>{t}</span></div>'
    paper = ('<div class="vb-2-paper pap">'
             + '<div class="vb-2-b" style="padding:3px 4px"><div class="vb-2-dl">' + av("리안") + '<div class="cl"><span class="vb-2-nm">리안</span><div class="vb-2-tx">기본 블록</div></div></div></div>'
             + '<div class="vb-2-b lift" style="margin-top:6px"><div class="vb-2-dr">들림 — 메뉴가 열린 블록</div></div>'
             + '<div class="vb-2-b on" style="margin-top:8px"><div class="vb-2-sc">고름 — 수정 · 삽입 기준(금 테)</div></div></div>')
    inner = ('<div class="sl">종류 알약 — 높이 38px(48dp) · 글 11.5px(14sp) · 뾰족한 끝 11px · 테 1px</div><div class="sr">' + pills + '</div>'
             + '<div class="sl">입력칸 — 높이 38px · 글 12px(15sp) · 모양이 보낼 블록을 따름(앱)</div><div class="sr">' + fields + '</div>'
             + '<div class="sl">보내기 · 화자 — 원 38px(48dp)</div><div class="sr">' + sends + '</div>'
             + '<div class="sl">위 막대(먹) 저장 상태 — 9.5px(12sp) · 아이콘 13px</div>' + bar
             + '<div class="sl">종이 머리 띠 — 26px(33dp) · 분류 10px 굵게 #EEEEEE · 메타 #b4b4b4</div>' + MS_BAND + hband("인물", "마지막 수정 오늘")
             + '<div class="sl">종이 위 블록 상태</div>' + paper
             + '<div class="sl">색 · 대비(WCAG)</div>'
             + sw("#FCFCFC", "종이 #FCFCFC 위 본문 #202020 15.9:1 · 보조 #646464 5.8:1 · 링크 #4B3AA6 8.3:1 · 금 #76685A 5.3:1")
             + sw("#283152", "머리 띠 #283152 위 글 #EEEEEE 11.0:1 · 메타 #b4b4b4 6.1:1")
             + sw("#202020", "장면 띠 #202020 위 글 #EEEEEE 14.0:1 · 띠 위 링크 #8FB2F2 7.6:1"))
    return spec(inner, "⑧ 원고 부품 상태 · 치수 · 대비",
                "기본 · 눌림 · 고름 · 끔 · 포커스 · 오류(저장 실패) · 들림. 금은 「고름」 테에만, 보라는 보내기 · 지금 화자에만(앱 자리).")


MS_REF = [
    ("바탕 · 종이", "먹 #111 위 종이 #FCFCFC + 1dp 선(본문), 그 위 남청 머리 띠 #283152 = 「2장 · 블록 24」 메타만", "읽는 것은 아이보리 종이 + 짙은 머리 띠: 뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문 — 4", "본문 · 위 막대 · 입력 묶음의 자리 · 높이(Editor.kt 124 · 468 · 579)"),
    ("위 막대", "먹 그대로. 2단 머리: 작은 「원고」 위 · 장 제목 15px 아래 + 저장 상태", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "← · 장 제목(누르면 「장 제목 수정」) · 「원고」 · 저장 상태 · 저장 순간 물결(Editor.kt 579–640). <b>순서</b>: 앱은 제목이 위"),
    ("대사", "판 없는 자막: 초상 28px · 이름 세리프 11px 먹 · 글 12.5px", "대화 자막(1판 조사 · 3절 한 화면 부품 — 원고에만)", "초상 · 이름 · 맨 글(Blocks.kt 178–184). 원고 화면에 역할 칸 없음"),
    ("지침 · 장면", "점선 테 + 보조 글 / 먹 띠 + 아이보리 세리프(종이 위 반대 색)", "—(기본 층)", "점선 테 · 반대 색 띠(Blocks.kt 186–198)"),
    ("[[링크]]", "종이 위 보라 밑줄 #4B3AA6 · 장면 띠 위 #8FB2F2", "—", "link / linkOnBand(Blocks.kt 210–215)"),
    ("블록 메뉴 · 화자 메뉴 · ⋮", "먹 판 + 1px 회색 테 + 행 46px, 삭제만 붉은 글, 그 자리에서 펴짐 150ms", "짙은 반투명 행 + 1px 테: 설정 행 · 대화 선택지 · 의뢰 상세 판 — 3", "같은 항목 · 순서(Editor.kt 642–670 · Pickers.kt 80 · Manuscript.kt 245)"),
    ("삭제 확인 · 알림", "먹 판 + 남청 붓질 띠 제목 · 취소 / 삭제(붉은 글) 오른쪽 아래 / 괘선 사이 알림 + 되돌리기", "붓질 띠: 확인 창 · 도움말 창 · 위험 레이더 · 모티브 · 의뢰 상세 — 5 / 괘선 알림: 토스트 · Connecting · 관찰 · 사고 공간 — 4", "「블록을 삭제할까요?」(Editor.kt 538) · 「블록을 삭제했어요」 되돌리기(Editor.kt 368)"),
    ("종류 고르기", "육각 알약 셋, 고른 것 = 금 테", "육각 알약 — 5 · 고른 것 금 테 — 5+", "대사 · 지침 · 장면(Composer.kt 147)"),
    ("입력칸 · 보내기 · 화자", "모양이 종류를 따름 · 포커스 금 테 / 보내기 보라 원 · 화자 보라 고리", "—", "모양 · 자리 글 · 왼쪽 칸 바뀜(Composer.kt 89–344 · 304–306), 보라 = 앱 그대로"),
    ("장 목록", "먹 행 56px + ⋮ · 아이보리 알약 「새 장」", "짙은 행 — 3 · 알약 — 5", "제목 · 「블록 N · 마지막 줄」 · 비어 있음 · ⋮ · FAB 「새 장」(Manuscript.kt 101 · 198 · 216)"),
    ("펼친 화면", "먹 판 패널(지금 자리 남청 판 + 세로 띠 · 장 번호 금 숫자) + 종이 편집기", "지금 항목 남청 — 4 · 큰 가는 숫자 — 7", "패널 280dp 늘 보임 · 장 목록 칸 조건(Editor.kt 120 PaneBreakpoint 840dp · 124, Root.kt는 3판 대조 그대로)"),
    ("움직임", "(새 효과) 종이 올라옴 300ms + 머리 띠 펴짐 300ms(위 막대는 그대로) · 메뉴 펴짐 150ms · 알림 괘선 펴짐 200ms", "—", "저장 순간 물결 · 칸 줄어듦 0.24초 · 블록 들림 — 앱 효과 그대로"),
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
    return f'<svg class="vb-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}</svg>'


def note(cid, x, y, w, h, kind, text, foot="", seed=1, cls=""):
    tc = torn_clip(14, 1.8, seed, "all")
    return (f'<div class="vb-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{kind}" data-t="{text.split(" — ")[0]}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="vb-2-n" style="clip-path:{tc}"><span class="k">{kind}</span>{text}'
            f'{f"<span class=ft>{foot}</span>" if foot else ""}</div><span class="sel"></span></div>')


def photo(cid, x, y, w, kind, name, role, cls=""):
    h = int(w * .75) + 8 + 18
    return (f'<div class="vb-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{role}" data-t="{name}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="vb-2-p">{art(kind, w - 8, int(w * .75))}<span class="cp">{name}<i>{role}</i></span></div><span class="sel"></span></div>')


def cards_html(on=None, miss=None):
    out = []
    for c in B.CARDS:
        cls = " ".join(x for x, ok in (("on", c[0] == on), ("miss", c[0] == miss)) if ok)
        if c[1] == "note":
            cid, _, x, y, w, h, k, t, _new, foot = c
            kind = "메모" if k == "메모" else k
            out.append(note(cid, x, y, w, h, kind, t, foot, seed=int(cid[1]) + 2, cls=cls))
        else:
            cid, _, x, y, w, kind, name, role = c
            out.append(photo(cid, x, y, w, kind, name, role, cls=cls))
    return "".join(out)


def canvas(pending=None, on=None, miss=None, stale=False, extra_seg=()):
    st = pill("없는 문서 1 · 정리", cls="sm vb-2-stale") if stale else ""
    return ('<div class="vb-2-cv">' + links_svg(list(B.SEGS) + list(extra_seg), pending) + cards_html(on, miss)
            + pill("맞추기", icon="vb2_fit", cls="sm vb-2-fit") + st + '</div>')


def board_top(list_on=False, style=""):
    return tbar("추리 보드", lead="menu", save="저장됨", right=(("nodes" if list_on else "list"),), style=style)


def acts(title="실버리움", sub="용어"):
    cells = [("열기", "vb2_open", "", "open"), ("연결", "vb2_link", "pr", "link"), ("각주 달기", "vb2_sup", "", "fn"),
             ("분기 추가", "vb2_branch", "", "br"), ("삭제", "vb2_trash", "", "del")]
    c = "".join(f'<span class="vb-2-ac{(" " + k) if k else ""}" data-b="{a}">{ic(i, 16, 1.5)}<span>{n}</span></span>' for n, i, k, a in cells)
    return f'<div class="v4-pn vb-2-acts"><div class="hd"><span class="tt">{title}</span><i>{sub}</i></div><div class="rw">{c}</div></div>'


def rel_sheet(a="실버리움", b="리안", hidden=False):
    chips = "".join(pill(s, cls="sm", attrs=f'data-rel="{s}"') for s in ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"])
    return (f'<div class="v4-pn v4-sheet vb-2-sheet vb-2-rels"{" hidden" if hidden else ""}><span class="hdl"></span>' + band("관계 연결")
            + f'<div class="vb-2-pair">{a}<i>→</i>{b}</div>'
            + f'<div class="vb-2-q">{a}에게 {b}은…\n위키 문서의 「관계」에도 같이 저장돼요.</div>'
            + '<div class="v4-in" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="ph0" data-v>예: 스승</span></div>'
            + f'<div class="vb-2-chips">{chips}</div>'
            + f'<div class="vb-2-ft"><span class="vb-2-tb" data-b="bare">이름 없이 연결</span>{pill("저장", "pr", attrs="data-b=save")}</div></div>')


def board_live():
    body = wrap(board_top() + canvas(pending=B.PENDING)
                + pill("노드 추가", "pr", icon="plus", cls="vb-2-fab vb-2-addb")
                + acts().replace('class="v4-pn vb-2-acts"', 'hidden class="v4-pn vb-2-acts"', 1)
                + toast("「실버리움」과 연결할 노드를 누르세요", action="취소", cls="vb-2-hint").replace('class="v4-toast', 'hidden class="v4-toast', 1)
                + '<div class="v4-dim vb-2-dimin" hidden></div>' + rel_sheet(hidden=True))
    return fig(body, cls="vb-2-blive",
               label="① 추리 보드 — 고르기 · 연결 · 관계 연결 시트 (눌러 보기)",
               sub="「실버리움」 쪽지를 누르면 2px 들리며 가는 금 테, 아래 먹 판 막대(열기 · 연결(주, 아이보리) · 각주 달기 · 분기 추가 · 삭제, 칸 46px) → 「연결」 → 위 괘선 사이 안내(마름모만 보라 = 앱의 보라 테 자리) + 취소 → "
                   "「리안」을 누르면 점선이 0.45초에 그어지고 「관계 연결」 시트가 아래에서 올라온다(앱은 가운데 창이 아니라 시트 · 문서끼리면 「관계」 저장 한 줄). 칩 → 이름 칸, 「저장」 · 「이름 없이 연결」 → 선 위 이름. "
                   "메모(자물쇠 쪽지)를 고르면 첫 칸이 「편집」(앱 그대로). 이 시안에선 「실버리움 → 리안」 한 쌍만 이을 수 있다. 앱은 선이 그어질 때 은 줄 순간(900ms)이 그대로 나온다.")


def board_rel():
    sh = rel_sheet()
    sh = sh.replace('<span class="ph0" data-v>예: 스승</span>', '<span data-v>원인<span class="vb-2-cur"></span></span>', 1)
    sh = sh.replace('class="v4-in" data-in', 'class="v4-in on" data-in', 1)
    sh = sh.replace('<button class="v4-pill sm" data-rel="원인">', '<button class="v4-pill sm on" data-rel="원인">', 1)
    body = wrap(board_top() + canvas(pending=B.PENDING, on="c5") + '<div class="v4-dim"></div>' + sh)
    return fig(body, cls="vb-2-brel",
               label="①-가 관계 연결 시트 — 칩 「원인」을 고른 상태",
               sub="①에서 「연결」 → 「리안」까지 누른 뒤의 모습(눌러 보기 없이 그대로). 먹 판 시트 · 붓질 띠 제목 「관계 연결」 · 「실버리움 → 리안」 · 물음 한 줄 + 「위키 문서의 「관계」에도 같이 저장돼요.」(Dialogs.kt 130 · 136–139) · "
                   "이름 칸(포커스 금 테) · 여덟 칩(고른 것 금 테) · 글 단추 「이름 없이 연결」 + 아이보리 「저장」. 판의 새 점선은 이미 그어져 있다.")


def board_add():
    rows_ = (row("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 7)", icon="vb2_file", cls="tap")
             + row("메모", "자유롭게 적는 글 상자", icon="vb2_note", cls="tap")
             + row("분기", "이야기가 갈라지는 자리", icon="vb2_branch", cls="tap"))
    sheet = (f'<div class="v4-pn v4-sheet vb-2-sheet vb-2-upmv"><span class="hdl"></span>{band("노드 추가")}'
             f'<div class="v4-rows" style="margin-top:12px">{rows_}</div></div>')
    body = wrap(board_top() + canvas() + '<div class="v4-dim vb-2-dimmv"></div>' + sheet)
    return fig(body, cls="mv",
               label="② 「노드 추가」 → 시트가 아래에서 올라옴",
               sub="떠 있는 아이보리 알약 「노드 추가」 → 먹 판 시트(붓질 띠 제목 · 손잡이 32×3) · 먹 행 셋(문서 노드 · 메모 · 분기, 46px 이상, 글은 앱 그대로 Dialogs.kt 199–220). "
                   "시트 = 300ms cubic-bezier(.05,.7,.1,1)로 올라옴 · 어둡게 깔림 200ms. 새로 올린 노드는 판에서 16px 아래에서 올라오며 위에서부터 펴진다(260ms, 새 효과). " + replay())


def board_pick():
    def pr(t, s, on, icon):
        ck = f'<span class="vb-2-ck{" on" if on else ""}">{ic("vb2_check", 13, 2) if on else ""}</span>'
        return row(t, s, icon=icon, end=ck, cls="tap")
    lst = ('<div class="vb-2-gl">원고</div>' + pr("2장 · 연회 다음 날", "장", False, "vb2_hist")
           + '<div class="vb-2-gl">인물</div>' + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", True, "person") + pr("왕비 엘리너", "연회를 연 왕비.", False, "person")
           + '<div class="vb-2-gl">장소</div>' + pr("동쪽 회랑", "식기장으로 이어지는 복도.", True, "place"))
    sheet = ('<div class="v4-pn v4-sheet vb-2-sheet" style="top:96px">'
             '<span class="hdl"></span><div style="display:flex;align-items:center"><div style="flex:1">' + band("문서 노드") + '</div>'
             + '<span class="vb-2-tb">전체 선택</span></div>'
             + f'<div class="v4-in vb-2-find" style="margin-top:10px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
             + f'<div class="v4-rows flat">{lst}</div>'
             + f'<div style="position:absolute;left:16px;right:16px;bottom:14px;display:flex;justify-content:flex-end;gap:8px">{pill("취소")}{pill("2개 추가", "pr")}</div>'
             + '</div>')
    body = wrap(board_top() + canvas() + '<div class="v4-dim"></div>' + sheet)
    return fig(body, label="③ 문서 노드 — 분류별로 골라 한 번에",
               sub="큰 시트(위 96px까지). 붓질 띠 「문서 노드」 + 「전체 선택」(글 단추) · 「문서 이름 검색」 칸(v3에 빠져 있던 것 — Dialogs.kt DocPickerSheet) · 분류 머리 9px + 먹 행(분류 아이콘 · 제목 · 한 줄 설명 · 고름 칸 18px, 줄 전체를 누름). "
                   "고름 칸 켬 = 아이보리 면 + 먹 ✓(고른 것이지만 금 테 대신 — 칸이 작아 테로는 안 보임). 아래 「취소」 · 「2개 추가」.")


def board_list():
    def node_row(t, s, icon, rels=()):
        r = row(t, s, icon=icon, cls="tap")
        r += "".join(f'<div class="vb-2-rel">→ <b>{rel}</b> → {tg}</div>' for rel, tg in rels)
        return r
    lst = ('<div style="position:absolute;left:0;right:0;top:74px;bottom:0;padding:2px 10px 0;overflow:hidden">'
           '<div class="vb-2-gl">문서 4</div>'
           + node_row("에드먼드 그레이", "인물", "person", [("용의", "은 식기 도난")])
           + node_row("식기장", "장소", "place", [("발견", "자물쇠는 처음부터 잠겨…")])
           + node_row("리안", "인물", "person")
           + node_row("실버리움", "용어", "term", [("원인", "리안")])
           + '<div class="vb-2-gl">메모 1</div>' + node_row("자물쇠는 처음부터 잠겨 있었다.", "메모", "vb2_note", [("조사", "리안")])
           + '</div>')
    body = wrap(board_top(list_on=True) + lst + pill("노드 추가", "pr", icon="plus", cls="vb-2-fab"))
    return fig(body, label="④ 목록으로 보기 — 같은 노드 · 같은 연결",
               sub="위 막대 오른쪽 아이콘으로 바꿈(앱 그대로, TalkBack용 목록 NodesScreen.kt 878). 묶음 머리 「문서 4 · 메모 1」 + 먹 행(46px), 그 아래 「→ 관계 → 상대」 줄 10px. 관계 이름은 앱 링크색(#8FB2F2). "
                   "목록은 읽는 면이 아니라 고르는 면이라 종이를 깔지 않았다.")


def board_light():
    body = wrap(board_top() + canvas(miss="c3", stale=True) + pill("노드 추가", "pr", icon="plus", cls="vb-2-fab"))
    return fig(body, dark=False, label="⑤ 밝게 — 없는 문서 1 · 정리",
               sub="판 #F0F0F0(mono-ink neutral 3 「컴포넌트 바탕」) 위 노드 종이는 흰 면 #FCFCFC. 위 왼쪽 「없는 문서 1 · 정리」 · 오른쪽 「맞추기」(앱 그대로 NodesScreen.kt 524 · 535). "
                   "지워진 문서 노드(식기장) = 끔 상태: 55% + 점선 테 + 그림 25%. 주 단추는 밝게에서 먹 알약 + 아이보리 글로 뒤집힘.")


def board_wide():
    side = ('<div class="vb-2-side"><div class="hd"><small>용어 · 위키 문서</small><b>실버리움</b></div>'
            '<div class="acol">' + pill("열기", icon="vb2_open", cls="wd") + pill("연결", "pr", icon="vb2_link", cls="wd") + pill("각주 달기", icon="vb2_sup", cls="wd")
            + pill("분기 추가", icon="vb2_branch", cls="wd") + pill("삭제", icon="vb2_trash", cls="wd") + '</div>'
            '<div class="vb-2-gl">연결 1</div>' + row("리안", "원인 · 인물", icon="person", cls="tap") + '</div>')
    body = wrap(board_top(style="top:0")
                + '<div class="vb-2-cv" style="top:50px;right:214px">'
                + '<div style="position:absolute;left:40px;top:-20px;transform:scale(.82);transform-origin:0 0">'
                + links_svg(list(B.SEGS) + [(142, 408, 166, 408, "원인")]) + cards_html(on="c6") + '</div>'
                + pill("맞추기", icon="vb2_fit", cls="sm vb-2-fit") + pill("노드 추가", "pr", icon="plus", cls="vb-2-fab") + '</div>'
                + side)
    return wfig(body, label="⑥ 펼친 화면 — 판 + 오른쪽 칸(먹 판)",
                sub="앱 그대로 고른 노드는 오른쪽 칸에: 제목(2단 머리) · 할 일 다섯(알약 38px, 주 = 아이보리) · 「연결 N」 행. 왼쪽 프로젝트 패널은 이 그림에선 생략. "
                    "판 위 단서판 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 노드와 선에만, 막대 · 칸 · 시트는 4판 공통 부품.")


def board_spec():
    def mini(cls, label):
        return (f'<span class="cell"><span style="position:relative;display:block;width:60px;height:54px">'
                f'<span class="vb-2-c {cls}" style="left:4px;top:4px;width:52px;height:46px"><span class="vb-2-n" style="padding:6px;font-size:9px;clip-path:{torn_clip(8, 1.5, 3, "all")}">메모</span><span class="sel"></span></span>'
                f'</span><span class="cap">{label}</span></span>')
    nodes = mini("", "기본") + mini("on", "고름 · 금 테 · 2px 들림") + mini("miss", "없는 문서 · 끔")
    cell = lambda cls, n, i, cap: f'<span class="cell" style="width:52px"><span class="vb-2-ac {cls}" style="width:52px;flex:none">{ic(i, 16, 1.5)}<span>{n}</span></span><span class="cap">{cap}</span></span>'
    cells = cell("", "열기", "vb2_open", "기본") + cell("prs", "열기", "vb2_open", "눌림") + cell("pr", "연결", "vb2_link", "주") + cell("off", "연결", "vb2_link", "끔(없는 문서)")
    inner = ('<div class="sl">노드(판 위) — 노드 폭 118~128px(150~160dp) · 글 11px · 종류 9px</div><div class="sr">' + nodes + '</div>'
             + '<div class="sl">고른 노드 막대 칸 — 46px(56dp) · 글 9.5px(12sp) · 아이콘 16px</div><div class="sr">' + cells + '</div>'
             + '<div class="sl">선 — 점선 1.1px(1.6 / 2.4) · 끝 원 r2.8 · 관계 이름 9.5px(먹 테두리 3px로 선 위에서 읽힘)</div>'
             + '<svg width="270" height="30" style="display:block;position:relative" class="vb-2-ln"><path d="M10 15H260"/><circle cx="10" cy="15" r="2.8"/><circle cx="260" cy="15" r="2.8"/><text x="135" y="11" text-anchor="middle">원인</text></svg>'
             + '<div class="sl">관계 칩 — 알약 36px · 고름 = 금 테</div><div class="sr">' + pill("스승", cls="sm") + pill("원인", cls="sm on") + pill("결과", cls="sm prs") + '</div>'
             + '<div class="sl">(새 효과) 새로 올린 노드 — 16px 아래에서 올라오며 위에서부터 펴짐 260ms</div>'
             + '<div style="position:relative;height:96px;background:var(--vb2-cv);border:1px solid var(--v4-ln)">'
             + note("nx", 84, 10, 128, 74, "메모", "식기장 뒤 벽에 은빛 얼룩.", cls="vb-2-newc") + '</div>' + replay())
    return spec(inner,
                "⑦ 추리 보드 부품 상태 · 치수 · 새 노드 움직임", "고르면 금 테 0.12초 + 2px 들림 0.14초. 판에는 늘 도는 움직임 없음. 동작 줄이기면 새 노드는 즉시.", cls="mv")


BD_REF = [
    ("판 바탕", "먹 판 #191919(surface) · 무늬 없음", "단서판 숯빛 판(3절 한 화면 부품 — 보드만). 장미창 무늬는 브리프 금지라 뺌", "판 한 장 · 두 손가락 확대 · 이동"),
    ("노드", "아이보리 찢긴 종이 / 흰 테 사진 + 캡션(노드에만)", "단서판 종이 · 사진 카드(3절 — 보드만)", "문서 · 장 · 메모 · 분기 · 각주 노드, 끌어 옮기기"),
    ("선", "양 끝 원 점선 + 관계 이름 9.5px", "단서판 점선(3절 — 보드만)", "선 누름 = 관계 이름 고치기"),
    ("고른 노드", "가는 금 테 + 2px 들림", "고른 것 금 테: 대화 선택지 · 단서판 빈 칸 · 뽑기 배너 · 캐릭터 초상 · 탭 지금 칸 — 5+", "고른 노드(앱은 보라 테)"),
    ("아래 막대", "먹 판 + 칸 다섯 46px, 주 「연결」 = 아이보리 면", "짙은 행 + 1px 테 — 3 · 아이보리 주 단추 — 5", "열기(메모는 편집) · 연결 · 각주 달기 · 분기 추가 · 삭제(NodesScreen.kt 421–426 · 739)"),
    ("연결 안내", "괘선 사이 알림, 마름모 보라 + 취소", "괘선 사이 알림: 토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "「「…」과 연결할 노드를 누르세요」 + 취소, 보라 테(NodesScreen.kt 721–733)"),
    ("관계 연결", "아래 시트(먹 판) · 붓질 띠 제목 · 금 테 칩 · 글 단추 「이름 없이 연결」 · 아이보리 「저장」", "붓질 띠 — 5 · 알약 — 5", "시트 · 글 · 여덟 칩 · 관계 저장 한 줄(Dialogs.kt 112–160, MapLogic.kt 45)"),
    ("노드 추가 · 문서 고르기", "먹 판 시트 + 먹 행 / 찾기 칸 · 고름 칸", "짙은 행 — 3", "AddSheet · DocPickerSheet 글 · 순서(Dialogs.kt 199–300)"),
    ("떠 있는 단추", "「노드 추가」 아이보리 알약 · 「맞추기」 먹 알약", "육각 알약 — 5", "FAB 「노드 추가」(NodesScreen.kt 463) · 맞추기 · 없는 문서 정리"),
    ("움직임", "고름 0.12초 · 선 그어짐 0.45초 · 시트 올라옴 300ms · (새 효과) 새 노드 올라오며 펴짐 260ms", "—", "연결 순간 은 줄 900ms(앱 효과 그대로)"),
]


# ═════════════════════ 위키 ═════════════════════
PAGES, CATS, CAT_NAME, CAT_IC, INFO = W.PAGES, W.CATS, W.CAT_NAME, W.CAT_IC, W.INFO


def wportrait(kind, px):
    return f'<span class="vb-2-pt">{art(kind, px, px)}</span>'


def wbadge(cat, px=25, isz=14):
    return f'<span class="vb-2-bdg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.5)}</span>'


def fav(sz=12):
    return f'<span class="vb-2-fav">{ic("vb2_starf", sz, 1.2)}</span>'


def wcard(p):
    title, cat, pic, fv, desc, aff = p
    lead = wportrait(pic, 23) if pic else wbadge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="vb-2-card" data-k="{cat}"><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav(11) if fv else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def wchips(sel=None):
    n = {c: sum(1 for p in PAGES if p[1] == c) for c, _ in CATS}
    out = [pill(f"전체 {len(PAGES)}", cls="sm" + (" on" if sel is None else ""), attrs='data-c="all"')]
    for c, name in CATS:
        out.append(pill(f"{name} {n[c]}", icon=CAT_IC[c], cls="sm" + (" on" if sel == c else ""), attrs=f'data-c="{c}"'))
    return '<div class="vb-2-chipr">' + "".join(out) + "</div>"


def wiki_list_body(sel=None):
    cards = "".join(wcard(p) for p in PAGES if sel is None or p[1] == sel)
    label = f"새 {CAT_NAME[sel]} 문서" if sel else "새 문서"
    return wrap(tbar("위키", lead="menu", save="저장됨")
                + '<div class="vb-2-pg2">' + f'<div class="v4-in vb-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
                + wchips(sel) + f'<div class="vb-2-grid">{cards}<div class="vb-2-wempty" hidden></div></div></div>'
                + pill(f'<b class="vb-2-fbl" style="font-weight:400">{label}</b>', "pr", icon="plus", cls="vb-2-fab"))


def wiki_list():
    return fig(wiki_list_body(), cls="vb-2-wlist",
               label="① 위키 목록 — 분류 칩으로 거르기 (눌러 보기)",
               sub="목록은 먹: 찾기 칸 「이름 · 본문 검색」 · 분류 칩 줄(육각 알약 36px, 고름 = 금 테, 가로 넘김) · 카드 두 칸(짙은 반투명 + 1px 테, 118px) · 아이보리 알약 「새 문서」 — 순서와 글은 앱 그대로(WikiListScreen.kt 104–161). "
                   "칩을 누르면 그 분류만 남고 단추가 「새 인물 문서」로, 고른 칩을 다시 누르면 전체. 「국가 0」 → 빈 상태(앱처럼 아이콘 없이 명조 한 줄 + 안내 「오른쪽 아래 + 를 누르면 …」).")


def doc_top(save="저장됨", locked=True, hook=False, style=""):
    more = ("v4_more", False, 'data-w="menu"') if hook else "v4_more"
    return tbar("에드먼드 그레이", small="위키 · 인물", lead="back", save=save,
                right=(("vb2_starf", True), ("lock" if locked else "unlock"), more), style=style)


def whead():
    return ('<div class="vb-2-head">' + wportrait("butler", 55)
            + '<div class="col"><h3>에드먼드 그레이' + fav(14) + '</h3>'
            + '<div class="vb-2-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="vb-2-aff">{ic("shield", 14, 1.5)}소속 <span class="vb-2-lk" style="font-weight:600">궁전 시종단</span></div>'
            + '<div class="vb-2-tags"><span class="vb-2-tag">#집사</span><span class="vb-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = (f'<div class="vb-2-ibh"><span class="bx">{ic("person", 15, 1.5)}</span>'
             '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r{" lkr" if lk else ""}"><i>{k}</i>'
                + (f'<span class="vb-2-lk" style="font-weight:600">{v}</span>' if lk else v) + '</div>' for k, v, lk in rows)
    return f'<div class="vb-2-ib">{h}{r}</div>'


def section(no, title):
    return (f'<div class="vb-2-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fo">{ic("vb2_fold", 16, 1.5)}</span></div>')


P1 = ('서른 해째 <span class="vb-2-lk">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="vb-2-fn">[1]</span>')


def wmenu():
    return ('<div class="v4-pn vb-2-menu vb-2-wm" style="right:6px;top:70px;width:184px" hidden>'
            + mrow("추리 보드에서 보기", "nodes") + mrow("프로필 변경", "person") + mrow("분류 변경", "vb2_cat")
            + mrow("보관", "vb2_box") + mrow("삭제", "vb2_trash", "dg") + '</div>')


def doc_view():
    body = ('<div class="vb-2-dc">' + whead() + infobox() + section(1, "개요") + f'<p class="vb-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="vb-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')
    b = wrap(paper_doc(doc_top(hook=True), body, meta=WK_BAND) + wmenu())
    return fig(b, cls="vb-2-wdoc mv vb-2-mvp",
               label="② 인물 문서 — 잠김(보기) · ⋮ 눌러 보기 · 열 때 종이가 올라옴",
               sub="위 막대(← · 「위키 · 인물」 / 제목 · 저장됨 · ★(금, 앱 즐겨찾기) · 자물쇠 · ⋮)는 앱 그대로 먹, 제목은 300px에서 「에드먼…」으로 잘린다(앱도 비슷 — 제목은 바로 아래 머리에 다시 나옴). 문서 본문 = 종이, 남청 머리 띠는 「인물 · 마지막 수정 오늘」만((흐름 변경) 앱에 없는 띠 — 수정 시각(updatedAt)은 데이터에 있으나 문서 화면엔 안 보임, 「고치는 중」도 새 글). "
                   "머리(초상 55px(72dp) · 제목 21px · ★ · 한 줄 설명 · 소속 38px · #태그) → 인포박스(괘선 표, 폰은 머리 띠 없음 — 앱 그대로) → 섹션 · 문단 12px. 잠김이라 「기본 정보 · 인포박스」 칩은 없다. "
                   "⋮ → 먹 판 메뉴가 펴짐(종이 밖). 화면에 들어오면 종이가 올라오고 머리 띠가 펴진다 — " + replay())


def doc_bottom():
    body = ('<div class="vb-2-dc" style="padding-top:4px">'
            + '<div class="vb-2-qt"><div>「자물쇠는 제가 직접 잠갔습니다.」<small>— 2장, 리안에게</small></div></div>'
            + f'<div class="vb-2-co"><div class="h">{ic("vb2_warn", 16, 1.5)}주의</div><p>식기장 열쇠는 둘. 하나는 마거릿 인이 맡았다.</p></div>'
            + '<div class="vb-2-h">각주</div><div class="vb-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="vb-2-h">관계</div>'
            + '<div class="vb-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="vb-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="vb-2-h s">이 문서를 가리키는 관계</div>'
            + '<div class="vb-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="vb-2-h">연루된 사건</div>'
            + '<div class="vb-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '</div>')
    return fig(wrap(paper_doc(doc_top(), body, meta=WK_BAND)),
               label="③ 같은 문서 아래쪽 — 인용 · 콜아웃 · 각주 · 관계 · 연루된 사건",
               sub="본문 끝(인용 = 왼쪽 2.5px 줄 + 세리프, 콜아웃 = 가는 테 상자) → 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 PageParts.kt 445 · 513 · 540). 줄 38px 이상, 누르면 그 문서. "
                   "링크 · 각주 번호 · 관계 이름 = 종이 위 보라 #4B3AA6(앱 accent 밝음 — 변형 B 공통 종이 링크). 사건 시점은 앱의 금 글씨를 먹 굵은 글로. 본문 영역에 장식 없음(괘선 · 표 선만).")


def doc_edit(sheet=False):
    tools = [("블록", "vb2_addbox", "sheet"), ("링크", "vb2_link", ""), ("각주", "vb2_sup", ""), ("유형 변경", "vb2_swap", "")]
    tb = ('<div class="vb-2-tbar">' + "".join(
        f'<span class="tl"{f" data-w={a}" if a else ""}>{ic(i, 16, 1.5)}{n}</span>' for n, i, a in tools)
        + f'<span class="sp"></span><span class="kb">{ic("vb2_kbd", 17, 1.5)}</span></div>')
    tiles = [("문단", "본문 글", "vb2_para"), ("섹션 제목", "1. 2.", "vb2_title"), ("소제목", "2.1", "vb2_sub"),
             ("인용", "출처 한 줄", "quote"), ("콜아웃", "비망록 · 주의 · 미확인", "vb2_info"), ("이미지", "자르고 캡션", "vb2_image"),
             ("추리 보드", "읽기 전용 창", "nodes"), ("색상 시안지", "색 · 이름", "vb2_swatch")]
    tl = "".join(f'<span class="vb-2-tile" data-w="pick">{ic(i, 17, 1.5)}<b>{n}</b><i>{s}</i></span>' for n, s, i in tiles)
    bs = (f'<div class="v4-pn vb-2-bs"><div class="hd">{band("블록 넣기 · 커서 아래에", sm=True)}<span class="v4-x" data-w="close" aria-label="닫기">{ic("v4_x", 18, 1)}</span></div>'
          f'<div class="vb-2-tiles">{tl}</div></div>')
    body = ('<div class="vb-2-dc" style="padding-top:4px">' + infobox(INFO[3:])
            + f'<div style="margin-top:10px">{pill("기본 정보 · 인포박스", icon="pen", cls="sm")}</div>'
            + section(1, "개요")
            + '<div class="vb-2-edit">서른 해째 <span class="vb-2-lk">식기장</span>의 은 식기를 맡아 온 집사. 연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="vb-2-fn">[1]</span><span class="vb-2-cur"></span></div></div>')
    b = wrap(paper_doc(doc_top(save="저장 중", locked=False), body, cb=248, meta=hband("인물", "고치는 중")) + tb + '<div class="vb-2-kb">키보드</div>' + bs, cls="vb-2-wed" + (" sheet" if sheet else ""))
    if sheet:
        return fig(b, label="④-가 「블록」을 누른 상태 — 블록 넣기 판",
                   sub="글쇠판 자리(210px)에 같은 높이로 먹 판이 들어서고 편집 막대는 숨는다(앱: 막대와 판이 번갈아). 붓질 띠 제목 「블록 넣기 · 커서 아래에」 + ✕, 타일 4 × 2(문단 · 섹션 제목 · 소제목 · 인용 · 콜아웃 · 이미지 · 추리 보드 · 색상 시안지). "
                       "종이는 판 위까지 그대로 보인다.")
    return fig(b, cls="vb-2-wedf",
               label="④ 편집 — 자물쇠 풀림 · 「블록」 눌러 보기",
               sub="자물쇠를 풀면 같은 종이 위에서 바로 고친다: 인포박스 아래 「기본 정보 · 인포박스」 알약, 글을 누르면 글쇠판 위 먹 막대 38px(48dp)(블록 · 링크 · 각주 · 유형 변경 … 키보드 내리기). "
                   "「블록」 → 글쇠판 자리에 같은 높이로 먹 판 「블록 넣기 · 커서 아래에」(타일 4 × 2, 72px) — 앱이 「화면이 튀지 않게」 같은 높이로 연 자리라 올라오지 않고 투명도만 120ms(EditorChrome.kt 361–379). ✕ 또는 타일 → 돌아옴.")


def doc_light():
    body = ('<div class="vb-2-dc">' + whead() + infobox() + section(1, "개요") + f'<p class="vb-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="vb-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')
    return fig(wrap(paper_doc(doc_top(), body, meta=WK_BAND)), dark=False,
               label="⑤ 밝게 — 같은 문서",
               sub="밝게는 바탕 아이보리 #F4F1EA 위에 종이 #FCFCFC + 1dp 선, 머리 띠는 어둡게와 같은 남청 #283152(글 #EEEEEE 11:1). 위 막대는 밝은 먹(앱 밝게 topBar).")


def doc_wide():
    rows = ('<div class="vb-2-h">관계</div>'
            '<div class="vb-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="vb-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="vb-2-h s">이 문서를 가리키는 관계</div>'
            '<div class="vb-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            '<div class="vb-2-h">연루된 사건</div>'
            '<div class="vb-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="vb-2-wl">' + whead() + section(1, "개요") + f'<p class="vb-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날")
            + '<div class="vb-2-qt"><div>「자물쇠는 제가 직접 잠갔습니다.」<small>— 2장, 리안에게</small></div></div>'
            + '<div class="vb-2-h">각주</div><div class="vb-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="vb-2-wr">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    return wfig(wrap(paper_doc(doc_top(), left + right, style="top:0", meta=WK_BAND)),
                label="⑥ 펼친 화면 — 종이 두 칸(본문 · 인포박스와 관계)",
                sub="600dp 이상이면 앱 그대로 두 칸: 왼쪽 머리 · 본문 · 각주, 오른쪽(min(40%, 320dp)) 인포박스 · 관계 · 연루된 사건 — 둘 다 문서라 한 장의 종이, 사이는 가는 세로 괘선. "
                    "인포박스는 여기서만 머리 띠가 붙는다(앱 그대로) — 그 머리 띠도 남청(종이 머리 띠와 둘): 게임 기록 창 「짙은 머리 띠 + 종이 몸」을 가장 그대로 옮긴 자리. 이 화면은 종이 몸이 약 83%(위 막대 · 머리 띠 별도, 왼쪽 프로젝트 패널은 생략). 눈부심은 이 화면이 가장 크다.")


def wiki_spec():
    chips = "".join(f'<span class="cell">{pill(n, cls="sm" + c)}<span class="cap">{cap}</span></span>'
                    for n, c, cap in (("인물 4", "", "기본"), ("인물 4", " prs", "눌림"), ("인물 4", " on", "고름 · 금 테")))
    cards = (f'<span class="cell" style="width:132px">{wcard(PAGES[2])}<span class="cap">카드 기본</span></span>'
             f'<span class="cell" style="width:132px">{wcard(PAGES[0]).replace("vb-2-card", "vb-2-card prs", 1)}<span class="cap">눌림 · ★ 즐겨찾기(앱 금)</span></span>')
    finds = (f'<div class="v4-in vb-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             f'<div class="v4-in vb-2-find on" style="margin-top:8px">{ic("search", 15, 1.5)}<span>실버<span class="vb-2-cur"></span></span></div>')
    noresult = noicon(empty("search", "「유리등」에 맞는 문서가 없어요", "다른 단어로 검색해 보세요. 제목 · 한 줄 설명 · 본문을 함께 검색해요."))
    inner = ('<div class="sl">분류 칩 — 알약 36px · 글 11.5px · 아이콘 15px</div><div class="sr">' + chips + '</div>'
             + '<div class="sl">카드 — 최소 118px · 제목 13.5px · 설명 11px 두 줄 · 소속 9px</div><div class="sr" style="align-items:flex-start">' + cards + '</div>'
             + '<div class="sl">찾기 칸 — 42px · 빈 칸 / 포커스(금 테)</div>' + finds
             + '<div class="sl">결과 없음(앱 글 WikiListScreen.kt 147–150)</div><div style="padding:6px 0 2px">' + noresult + '</div>')
    return spec(inner, "⑦ 위키 부품 상태 · 치수",
                "기본 · 눌림 · 고름 · 포커스 · 비어 있음. 불러오는 중 화면은 앱에 없어(문서를 바로 그림) 그리지 않음.")


WK_REF = [
    ("목록 바탕 · 카드", "먹 + 짙은 반투명 카드 1px 테(목록은 고르는 면 — 종이 아님)", "짙은 행 + 1px 테: 설정 행 · 대화 선택지 · 의뢰 상세 — 3", "카드 격자(폭 ÷ 168dp) · 초상 32dp 또는 분류 배지 · 분류 · 제목 · ★ · 설명 2줄 · 소속"),
    ("분류 칩", "육각 알약 36px, 고름 = 금 테, 가로 넘김", "육각 알약 — 5 · 고른 것 금 테 — 5+ · 아이콘 탭 줄 — 3", "「전체 N」 + 분류 칩, 다시 누르면 전체, FAB 글이 따라 바뀜(WikiListScreen.kt 104 · 127)"),
    ("새 문서", "떠 있는 아이보리 알약", "아이보리 주 단추 — 5", "FAB 「새 문서」 / 「새 <분류> 문서」"),
    ("문서 바탕", "종이 #FCFCFC + 1dp 선, 남청 머리 띠 = 「인물 · 마지막 수정 오늘」(위 막대는 먹 그대로)", "읽는 것은 아이보리 종이 — 4(뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문)", "← · 제목 + 「위키 · 인물」 · 저장 상태 · ☆ · 자물쇠 · ⋮"),
    ("문서 머리", "초상 1px 테 · 제목 21px(Silvernia) · 설명 · 소속 링크 · 가는 테 태그", "2단 머리 — 5(위 막대에)", "초상 72dp · 제목 · ★ · 한 줄 설명 · 소속 48dp · 태그"),
    ("인포박스", "폰: 괘선 표 / 펼침: 남청 머리 띠 + 종이 몸(앱 infoboxHeader 자리)", "기록 창 · 확률 창 표 — 4", "폰 머리 띠 없음 · 펼침 머리 띠(infoboxHeader) · 빈 값 줄 숨김"),
    ("본문 블록", "섹션 = 세리프 16px + 괘선 + 접기 38px / 인용 · 콜아웃 / 장식 없음", "—", "블록 종류 · 꾹 = 블록 메뉴"),
    ("각주 · 관계 · 사건", "세리프 소제목 + 괘선 줄 38px, 링크 보라 #4B3AA6", "—", "순서(PageParts.kt 445 · 489–540)"),
    ("⋮ 메뉴", "먹 판 + 행 46px, 삭제만 붉은 글, 펴짐 150ms", "짙은 행 — 3", "추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(PageDetailScreen.kt 403 · 408)"),
    ("편집 막대 · 블록 판", "먹 막대 38px · 먹 판 + 타일 4 × 2(투명도만 120ms)", "짙은 행 — 3 · 붓질 띠 — 5", "같은 높이 판 · 막대와 번갈아(EditorChrome.kt 91–94 · 361–379)"),
    ("금", "즐겨찾기 별(앱)만 · 고른 칩 금 테. 인포박스 위 금 선 · 사건 시점 금 글씨는 먹으로", "—", "앱은 인포박스 위 2dp 금 선 · 사건 시점 금 글씨"),
    ("움직임", "(새 효과) 문서 열 때 종이 올라옴 + 머리 띠 펴짐 · 메뉴 펴짐", "—", "사건 문서 보관 순간 금 리본 띠(앱 효과 그대로, 자리만)"),
]


REVIEW_ROWS = [
    ("사용성", "누르는 자리 크기", "알약 · 행 · 아이콘 단추 전부 38px 이상(스크립트 측정, 300px 틀). 문서 고르기 체크 상자 18px는 줄 전체(46px)가 누르는 자리", "보드 ③"),
    ("사용성", "글 크기", "9px 미만 0개 — 본문 11px 이상 · 보조 9px 이상 · 제목 15px 이상", "스크립트 측정"),
    ("사용성", "종이 위 대비", "본문 15.9:1 · 보조 5.8:1 · 링크 8.3:1 · 금 5.3:1 · 위험 6.4:1 · 머리 띠 글 11.0:1 · 메타 6.1:1", "WCAG AA 넘음"),
    ("사용성", "흐름 · 순서", "앱 그대로(관계 연결 시트 · 메모 「편집」 · 문서 고르기 검색 칸은 3판보다 앱에 가깝게 바로잡음). 위험 단추는 오른쪽 아래 그대로", "흐름 변경은 종이 머리 띠 하나"),
    ("사용성", "동작 줄이기", "올라옴 · 펴짐 · 시트 · 새 노드 모두 즉시(페이지 공통 규칙이 1ms로). 늘 도는 움직임 없음", ""),
    ("사용성", "눈부심(어둡게)", "종이 #FCFCFC가 먹 #111 대비 18.4:1 — 원고 폰 67% · 위키 폰 84% · 위키 펼침 83% · 원고 펼침 37%", "정해 주실 것 1"),
    ("난잡함", "강조색 자리(폰 하나, 위쪽 한계)", "금 0–7(펼친 원고 7: 장 번호 숫자 5 + 고른 블록 + 포커스) · 남청 0–2(종이 머리 띠 + 펼친 위키 인포박스 띠) · 보라 0–8(위키 링크)", "스크립트 셈은 svg와 path를 따로 세어 위쪽 한계"),
    ("난잡함", "장식 종류", "화면마다 3가지 이하: 붓질 띠 제목(창 · 시트만) · 육각 알약 · 종이 머리 띠. 본문(종이 몸) 안 장식 0 — 괘선 · 표 선만", "보드만 찢긴 쪽지 · 흰 테 사진 · 점선"),
    ("난잡함", "잘림", "위키 폰 위 막대 제목 「에드먼…」(앱도 비슷, 바로 아래 머리에 제목이 다시 나옴)", "캡션에 적음"),
]
REVIEW_HTML = ('<h3 style="margin-top:16px">보여 드리기 전 검토 — 이 모듈(원고 · 추리 보드 · 위키)</h3><table class="v4-t"><tr><th>갈래</th><th>항목</th><th>결과</th><th>비고</th></tr>'
               + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in REVIEW_ROWS) + "</table>")


# ═════════════════════ 눌러 보기 ═════════════════════
JS = r"""<script>(()=>{
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const CK='<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const reanim=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const scale=S=>S.getBoundingClientRect().width/300;
/* 원고 ① 종류 알약 · 화자 메뉴 */
document.querySelectorAll('.pf.vb-2-mlive .ph').forEach(ph=>{
  const cp=ph.querySelector('.vb-2-cp'), menu=ph.querySelector('.vb-2-spk'), pt=ph.querySelector('.vb-2-fd .pt'), who=ph.querySelector('.vb-2-who');
  let cur='리안';
  const setPh=()=>{pt.textContent=PH[cp.dataset.m](cur);};
  ph.addEventListener('click',e=>{
    const m=e.target.closest('.vb-2-mode [data-m]'), w=e.target.closest('[data-who]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.vb-2-mode .v4-pill').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;setPh();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('.ck').forEach(c=>c.innerHTML='');const ck=w.querySelector('.ck');if(ck)ck.innerHTML=CK;
      const a=w.querySelector('.vb-2-av');who.innerHTML=a?a.outerHTML.replace(/ style="[^"]*"/,''):'<span class="vb-2-av">?</span>';menu.hidden=true;setPh();return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)reanim(menu,'op');return;}
    if(!e.target.closest('.vb-2-spk')) menu.hidden=true;
  });
});
/* 원고 ② 길게 = 블록 메뉴 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.vb-2-mdm .ph').forEach(ph=>{
  const S=ph.querySelector('.vb-2-v'), bd=ph.querySelector('.vb-2-bd'), menu=ph.querySelector('.vb-2-bm'), dim=ph.querySelector('.v4-dim'),
        dlg=ph.querySelector('.vb-2-del'), tst=ph.querySelector('.v4-toast'), cp=ph.querySelector('.vb-2-cp');
  let lifted=null, gone=null, timer=null, fired=false, tt=null;
  const close=()=>{menu.hidden=true;if(lifted)lifted.classList.remove('lift');};
  const open=b=>{if(lifted)lifted.classList.remove('lift');lifted=b;b.classList.add('lift');
    ['dl','dr','sc'].forEach(t=>menu.querySelector('.to-'+t).style.display=(b.dataset.t===t)?'none':'');
    menu.hidden=false;menu.classList.remove('upw');
    const k=scale(S), s=S.getBoundingClientRect(), r=b.getBoundingClientRect(), h=menu.offsetHeight, lim=620-cp.offsetHeight-6;
    let top=(r.bottom-s.top)/k+4;
    if(top+h>lim){const up=(r.top-s.top)/k-4-h; if(up>=78){top=up;menu.classList.add('upw');} else top=Math.max(78,lim-h);}
    menu.style.top=top+'px';menu.style.left='40px';reanim(menu,'op');};
  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.vb-2-b');if(!b)return;fired=false;clearTimeout(timer);timer=setTimeout(()=>{fired=true;open(b);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>bd.addEventListener(t,()=>clearTimeout(timer)));
  document.fonts.ready.then(()=>{if(!lifted)open(bd.querySelector('[data-id=b1]'));});   /* 처음 보일 때 = 메뉴가 열린 상태 */
  bd.addEventListener('contextmenu',e=>{const b=e.target.closest('.vb-2-b');if(b){e.preventDefault();clearTimeout(timer);fired=false;open(b);}});
  ph.addEventListener('click',e=>{
    if(fired){fired=false;return;}
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.';menu.hidden=true;dim.hidden=false;dlg.hidden=false;reanim(dlg,'vb-2-dimin');return;}
    if(a&&a.dataset.a==='no'){dim.hidden=true;dlg.hidden=true;close();return;}
    if(a&&a.dataset.a==='yes'){dim.hidden=true;dlg.hidden=true;close();gone=lifted;gone.classList.add('gone');tst.hidden=false;reanim(tst,'op');clearTimeout(tt);tt=setTimeout(()=>{tst.hidden=true;gone=null;},6000);return;}
    if(e.target.closest('.v4-toast .v4-pill')){if(gone)gone.classList.remove('gone');gone=null;tst.hidden=true;return;}
    if(e.target.closest('.vb-2-bm')){close();return;}
    close();
  });
});
/* 원고 ④ ⋮ 메뉴 */
document.querySelectorAll('.pf.vb-2-mcl .ph').forEach(ph=>{
  const S=ph.querySelector('.vb-2-v'), menu=ph.querySelector('.vb-2-cm'), n=ph.querySelectorAll('.vb-2-ch').length;
  let openRow=null;
  ph.addEventListener('click',e=>{
    const mo=e.target.closest('[data-a=more]');
    if(mo){const r=mo.closest('.vb-2-ch');
      if(openRow===r){menu.hidden=true;openRow.classList.remove('on');openRow=null;return;}
      if(openRow)openRow.classList.remove('on');openRow=r;r.classList.add('on');const i=+r.dataset.i;
      menu.querySelector('[data-u]').classList.toggle('off',i===0);menu.querySelector('[data-d]').classList.toggle('off',i===n-1);
      menu.hidden=false;const k=scale(S),s=S.getBoundingClientRect(),rr=r.getBoundingClientRect();
      let top=(rr.bottom-s.top)/k-6; if(top+menu.offsetHeight>612){top=(rr.top-s.top)/k-menu.offsetHeight+6;menu.classList.add('upw');}else menu.classList.remove('upw');
      menu.style.top=top+'px';menu.style.right='12px';reanim(menu,'op');return;}
    menu.hidden=true;if(openRow){openRow.classList.remove('on');openRow=null;}
  });
});
/* 보드 ① 고르기 · 연결 · 관계 연결 시트 */
document.querySelectorAll('.pf.vb-2-blive .ph').forEach(ph=>{
  const acts=ph.querySelector('.vb-2-acts'), hint=ph.querySelector('.vb-2-hint'), sheet=ph.querySelector('.vb-2-rels'), dim=ph.querySelector('.v4-dim'),
        add=ph.querySelector('.vb-2-addb'), inp=ph.querySelector('[data-in]'), val=inp.querySelector('[data-v]'), lb=ph.querySelector('.vb-2-ln .new .lb');
  let sel=null, state='';
  const show=st=>{state=st;acts.hidden=st!=='picked';hint.hidden=st!=='linking';add.hidden=st==='picked'||st==='linking';dim.hidden=sheet.hidden=st!=='asking';
    if(st==='asking'){reanim(sheet,'vb-2-up');reanim(dim,'vb-2-dimin');} if(st==='linking')reanim(hint,'op');};
  const unsel=()=>{ph.querySelectorAll('.vb-2-c').forEach(c=>c.classList.remove('on'));sel=null;};
  const reset=()=>{ph.classList.remove('linked','named');val.textContent='예: 스승';val.className='ph0';inp.classList.remove('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('on'));};
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-b]'), c=e.target.closest('.vb-2-c'), r=e.target.closest('[data-rel]');
    if(r){val.textContent=r.dataset.rel;val.className='';inp.classList.add('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('on',x===r));return;}
    if(e.target.closest('.vb-2-hint .v4-pill')){show('');unsel();return;}
    if(a){const v=a.dataset.b;
      if(v==='link'&&sel&&sel.dataset.id==='c6'){unsel();show('linking');return;}
      if(v==='save'||v==='bare'){lb.textContent=(v==='save'&&val.className!=='ph0')?val.textContent:'';show('');ph.classList.add('named');unsel();return;}
      return;}
    if(state==='asking'){if(!e.target.closest('.vb-2-rels')){show('');ph.classList.remove('linked');reset();}return;}
    if(state==='linking'){if(c&&c.dataset.id==='c5'&&!ph.classList.contains('linked')){ph.classList.add('linked');c.classList.add('on');setTimeout(()=>{unsel();show('asking');},520);}return;}
    if(c){unsel();sel=c;c.classList.add('on');
      acts.querySelector('.tt').textContent=c.dataset.t;acts.querySelector('.hd i').textContent=c.dataset.kind||'';
      const f=acts.querySelector('[data-b=open]');const memo=c.dataset.kind==='메모';f.querySelector('span').textContent=memo?'편집':'열기';
      acts.querySelector('[data-b=link]').classList.toggle('off',c.dataset.id!=='c6'||ph.classList.contains('named'));
      show('picked');return;}
    if(e.target.closest('.vb-2-cv')){show('');unsel();if(ph.classList.contains('named'))reset();}
  });
});
/* 위키 ① 칩 */
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.vb-2-wlist .ph').forEach(ph=>{
  let sel=null;
  const fl=ph.querySelector('.vb-2-fbl'), em=ph.querySelector('.vb-2-wempty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.vb-2-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fl.textContent=sel?('새 '+NAMES[sel]+' 문서'):'새 문서';
    em.hidden=!!n;
    if(!n) em.innerHTML='<div class="v4-empty"><b>아직 '+NAMES[sel]+' 문서가 없어요</b><p>오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.</p></div>';
  });
});
/* 위키 ② ⋮ 메뉴 */
document.querySelectorAll('.pf.vb-2-wdoc .ph').forEach(ph=>{
  const m=ph.querySelector('.vb-2-wm'), t=ph.querySelector('[data-w=menu]');
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-w=menu]')){m.hidden=!m.hidden;t.classList.toggle('vb-2-menuon',!m.hidden);if(!m.hidden)reanim(m,'op');return;}
    m.hidden=true;t.classList.remove('vb-2-menuon');
  });
});
/* 위키 ④ 블록 넣기 판 */
document.querySelectorAll('.pf.vb-2-wedf .ph').forEach(ph=>{
  const v=ph.querySelector('.vb-2-wed');
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-w]'); if(!a) return;
    if(a.dataset.w==='sheet') v.classList.add('sheet');
    else if(a.dataset.w==='close'||a.dataset.w==='pick') v.classList.remove('sheet');
  });
});
})();</script>"""


def table(rows):
    return ref_table(rows, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


SPEC_MOTION = ('<table class="v4-t"><tr><th>움직임</th><th>시간 · 이징</th><th>동작 줄이기</th><th>구분</th></tr>'
               '<tr><td>종이 올라옴(장 · 문서 열기)</td><td>translateY 36px(46dp)→0 · 300ms · cubic-bezier(.05,.7,.1,1) · 처음 30%에 불투명</td><td>즉시</td><td>새 효과</td></tr>'
               '<tr><td>머리 띠 펴짐</td><td>clip 가운데 56%→100% · 300ms · 90ms 늦게 · 같은 이징</td><td>없음</td><td>새 효과</td></tr>'
               '<tr><td>종이 위 글</td><td>투명도 180ms · 220ms 늦게 · linear</td><td>없음(종이와 함께)</td><td>새 효과</td></tr>'
               '<tr><td>시트 올라옴</td><td>translateY 100%→0 · 300ms · cubic-bezier(.05,.7,.1,1) / 어둡게 200ms</td><td>즉시</td><td>앱(M3 시트)과 같은 성격</td></tr>'
               '<tr><td>메뉴 펴짐</td><td>scaleY .86→1(붙은 쪽 기준) + 투명도 · 160ms</td><td>즉시</td><td>새 효과(앱 드롭다운 자리)</td></tr>'
               '<tr><td>알림 올라옴 · 괘선 펴짐</td><td>36px→0 220ms + 괘선 scaleX 0→1 200ms</td><td>즉시</td><td>새 효과</td></tr>'
               '<tr><td>새 노드 올라오며 펴짐</td><td>16px · scaleY .9→1(위 기준) · 260ms</td><td>즉시</td><td>새 효과</td></tr>'
               '<tr><td>블록 들림 · 칸 줄어듦 · 저장 물결 · 연결 은 줄 · 금 리본</td><td>앱 값 그대로</td><td>앱 그대로</td><td>앱 효과</td></tr></table>')


SECTIONS = [
    {"id": "vb-manuscript", "nav": "원고", "title": "원고 — 쓰는 면은 종이, 나머지는 먹",
     "lede": "장 편집기 · 장 목록 · 블록 메뉴 · 화자 메뉴 · 삭제 확인 · 펼친 화면. 블록 종류 · 입력 묶음 · 길게 눌러 여는 메뉴 · 순서 · 글은 지금 앱 그대로, 겉만 바꿨다. "
             "읽고 쓰는 면(블록이 쌓이는 본문)은 어두운 테마에서도 종이 #FCFCFC(앱 surface) + 1dp 선에 먹 글이고, 종이 위 남청 머리 띠에는 분류 · 메타만 쓴다(위 막대 제목을 되풀이하지 않음 — 변형 B 공통 규칙). 위 막대는 앱 그대로 먹. "
             "입력 묶음 · 메뉴 · 창 · 장 목록은 먹. 대사는 게임 대화 자막 문법(판 없음 · 이름 위 · 글 아래)을 원고에만 쓴다.",
     "items": [ed_live(), ed_menu(), ed_speaker(), ms_list(), ed_light(), ed_motion(), ed_wide(), ms_spec()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(MS_REF)
              + '<h3 style="margin-top:16px">움직임 사양(세 화면 공통)</h3>' + SPEC_MOTION
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ⓪ 종이 위 남청 머리 띠(분류 · 메타 한 줄)는 앱에 없는 띠다 — 변형 B 공통 규칙으로 더함(위 막대는 그대로). 빈 장 · 빈 분류는 앱처럼 아이콘 없이 제목 + 안내. ① 위 막대 2단 머리는 작은 「원고」가 위, 장 제목이 아래(앱은 제목이 위) — 4판 공통 막대를 따름. '
                '② 고른 블록 · 고른 종류 테는 앱 보라 대신 4판 금 테. 보내기 · 지금 화자 · 링크는 앱 보라 · 남청 그대로. ③ 「이름 | 역할」의 역할 칸은 앱 원고 화면(Blocks.kt 178–184)에 없어 그리지 않음(인물 문서의 한 줄 설명 · 직책은 있음). 이름도 금이 아니라 먹(금은 고른 것 · 숫자에만).</p>'
              + '<p class="note v4-ref"><b>정해 주실 것</b> · (1) 어두운 테마에서 본문 종이 — 원고 화면에서 종이 몸은 폰의 약 67%(머리 띠 4% 별도), 펼친 화면 약 37%. 밤에 쓰면 눈부실 수 있다. 끄는 길은 앱 테마 밝기 하나뿐(새 설정을 더하지 않음). '
                '(2) 대사 이름 옆 「| 역할」 — 인물 문서의 한 줄 설명(subtitle)이나 인포박스 직책을 가져와 보일지(원고 화면에 요소가 하나 느는 것 — 지금 시안은 이름만). (3) 대사 이름을 게임처럼 금으로 할지(블록 수만큼 금이 늘어 금 규칙을 넘음).</p>'},
    {"id": "vb-board", "nav": "추리 보드", "title": "추리 보드 — 먹 판 위 노드만 단서판 종이",
     "lede": "추리 보드는 읽는 면이 아니라 배치하는 면이라 바탕은 먹 판이다. 단서판 한 화면 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 노드와 선에만 쓰고, "
             "막대 · 안내 · 시트 · 목록은 4판 공통 부품. 장미창 무늬는 브리프 금지라 뺐다. 화면 구성 · 누르는 순서는 앱 그대로이고, 3판이 가운데 창으로 그린 「관계 연결」을 앱처럼 아래 시트로 바로잡았다.",
     "items": [board_live(), board_rel(), board_add(), board_pick(), board_list(), board_light(), board_wide(), board_spec()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(BD_REF)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · 고른 노드 테 · 고른 칩은 금(앱 보라). 연결 안내는 앱의 보라 테 상자 대신 괘선 사이 알림 + 보라 마름모. 3판의 「새 것」 네 갈래 별은 앱에 「새 것」 개념이 없어 뺐다.</p>'},
    {"id": "vb-wiki", "nav": "위키", "title": "위키 — 목록은 먹, 문서는 종이",
     "lede": "목록 · 문서 · 편집의 구성 · 글 · 순서는 지금 앱 위키 그대로. 목록은 고르는 면이라 먹(짙은 반투명 카드), 문서는 읽는 면이라 종이 + 남청 머리 띠(「인물 · 마지막 수정 오늘」 — 위 막대는 먹 그대로). "
             "펼친 화면의 인포박스 머리 띠(앱에 있는 것)는 게임 기록 창의 「짙은 머리 띠 + 종이 몸」을 가장 그대로 옮긴 자리다. 본문 영역에는 괘선 · 표 선 말고 장식을 넣지 않았다.",
     "items": [wiki_list(), doc_view(), doc_bottom(), doc_edit(), doc_edit(sheet=True), doc_light(), doc_wide(), wiki_spec()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(WK_REF)
              + '<p class="note v4-ref"><b>정해 주실 것</b> · 펼친 위키 문서는 종이 몸이 화면의 약 83%, 폰 문서는 약 84%다. 어두운 테마에서 가장 눈부신 화면 — 오른쪽 칸(인포박스 · 관계)만 먹으로 돌릴지, 지금처럼 한 장으로 둘지. '
                '또 앱의 인포박스 위 2dp 금 선 · 사건 시점 금 글씨는 금 규칙에 맞춰 먹으로 그렸다.</p>'
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · 종이 머리 띠(「인물 · 마지막 수정 오늘」 / 편집 중 「인물 · 고치는 중」)는 앱에 없는 띠와 글 — 변형 B 공통 규칙(흐름 변경). 수정 시각(WikiPage.updatedAt)은 데이터에 있지만 문서 화면에는 지금 안 보인다. '
                '펼친 화면은 앱 인포박스 머리 띠(제목 되풀이)까지 남청 띠가 둘 — 규칙 ②와 부딪혀 조정자 판단을 기다림.</p>'
              + REVIEW_HTML + JS},   # 눌러 보기 JS는 세 구역 DOM이 다 나온 뒤(마지막 구역)
]
