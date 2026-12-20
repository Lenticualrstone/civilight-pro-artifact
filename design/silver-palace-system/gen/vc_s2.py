"""4판 변형 C 「의뢰 서류철」 — 원고 · 추리 보드 · 위키. 클래스 접두사 vc-2-.

변형 C 값(2차 묶음 브리프 C 절): 바탕 먹 #111111(.v4g-ink) · 판 #1a1a1a · 행 rgba(255,255,255,.04) + 1px rgba(255,255,255,.12)
/ 밝게 바탕 #F9F9F9 · 행 #FFFFFF + 1px rgba(0,0,0,.12) · 밝게 3단 글 #6b6b6b.
지금 항목 = 앞 ▶(6px, 남청 #8FB2F2 / #3A4A8C) + 왼쪽 3dp 남청 세로 띠(면 #283152 / #ECEEF7). 고름 · 체크 · 라디오 · 포커스 = 앱 보라.
금 = 큰 가는 숫자 · 앱 금 표식(즐겨찾기 별 · 쓰는 중 구슬 · 인포박스 위 2dp 금 선 · 사건 시점 금 글씨)만. 붓질 띠 = 확인 창 제목 한 곳만,
시트 제목은 2단 머리(위 줄 = 그 화면 이름, 앱에 있는 글). 본문 영역(블록 · 문서 본문)에는 장식 없음.

화면 구성 · 글은 v3_manuscript · v3_board · v3_wiki(앱 코드와 대조해 둔 것)에서 데이터만 가져오고, 1차 vb_s2가 바로잡은 것
(관계 연결 = 아래 시트 · 메모를 고르면 첫 칸 「편집」 · 문서 고르기 「문서 이름 검색」)을 따른다. 이번에 앱 코드에서 다시 확인한 것:
- 장면 블록 = 앱 반대 색 띠(어둡게 #EEEEEE + #111111 글 · 띠 위 링크 #3A4A8C / 밝게 #202020 + #FCFCFC · #8FB2F2), [[링크]] = 앱 link 남청(Blocks.kt 193–215).
- 문서 고르기 줄 = 체크 상자(앱 보라)가 맨 앞 · 아이콘 · 제목 · 설명, 아래 「취소」 · 「N개 추가」(Dialogs.kt 174–207).
- 노드 목록 = 묶음 「분류 N」 · 노드 줄 56dp · 연결 줄 「→ 관계 → 상대」 48dp + 연필(NodesScreen.kt 905–955).
- 넓은 화면 인포박스 머리 = 탐정 테마 infoboxHeader가 surface라 markContainer 면 + 금 분류 글(PageParts.kt 236–266, lilac-raven.theme.json).
- 프로젝트 패널 = 작품 이름 · 짧은 금 선 · 네모 셋 · 찾기 · 개요 … 즐겨찾기 N · 장(금 번호 · 쓰는 중 구슬) · 최근 위키 문서 · 앱 설정(ProjectPanel.kt 100–215).
"""
import re

from base import ic, phone, wide, IC, torn_clip
from v4_kit import art, pill, toast, band, ref_table
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_board as B          # 데이터만: CARDS · SEGS · PENDING
import v3_wiki as W           # 데이터만: PAGES · INFO · CATS · CAT_NAME · CAT_IC

PREFIX = "vc-2-"
USES_DM = False

# ── 아이콘(앱 Material Outlined 자리를 가는 선으로) ──
_I = {
    "vc2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "vc2_sync": '<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 5v4h-4M5 19v-4h4"/>',
    "vc2_err": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.3"/>',
    "vc2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vc2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vc2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "vc2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vc2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vc2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "vc2_send": '<path d="M4 12l16-7-6 16-3-7z"/><path d="M11 14l9-9"/>',
    "vc2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "vc2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "vc2_box": '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>',
    "vc2_dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="4" y="15" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/>',
    "vc2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vc2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vc2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    "vc2_link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "vc2_branch": '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>',
    "vc2_sup": '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>',
    "vc2_trash": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>',
    "vc2_open": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "vc2_file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "vc2_check": '<path d="M5 12l5 5 9-10"/>',
    "vc2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
    "vc2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "vc2_fold": '<path d="M6 15l6-6 6 6"/>',
    "vc2_all": '<rect x="4" y="4" width="7" height="7"/><rect x="13" y="4" width="7" height="7"/><rect x="4" y="13" width="7" height="7"/><rect x="13" y="13" width="7" height="7"/>',
    "vc2_drop": '<path d="M7 10l5 5 5-5"/>',
    "vc2_edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vc2_warn": '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5M12 17.2v.3"/>',
    "vc2_acct": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18c1.4-2.2 3.3-3 5.5-3s4.1.8 5.5 3"/>',
}
for _k, _v in _I.items():
    IC.setdefault(_k, _v)

# 대비(WCAG, 계산값) — 먹 #111 위: #eeeeee 16.3:1 · #b4b4b4 9.1:1 · #8c8c94 5.7:1 · 보라 #C4B8F4 10.6:1 · 남청 #8FB2F2 8.8:1 · 금 #C2AE98 8.6:1
# 판 #1a1a1a 위: #eeeeee 15.2:1 · #b4b4b4 8.5:1 · #8c8c94 5.3:1 / 남청 면 #283152 위: #eeeeee 11.0:1 · #b4b4b4 6.1:1
# 밝게 #F9F9F9 · 행 #FFFFFF 위: #202020 16.1:1 · #646464 5.7:1 · #6b6b6b 5.2:1 · 보라 #4B3AA6 8.4:1 · 남청 #3A4A8C 8.4:1 · 금 #76685A 5.4:1
# 장면 띠: #EEEEEE 위 #111111 16.3:1 · 띠 위 링크 #3A4A8C 7.3:1 / #202020 위 #FCFCFC 15.9:1 · #8FB2F2 7.6:1

CSS = r"""
/* ═════ 4판 변형 C · 원고 · 추리 보드 · 위키 (vc_s2) ═════ */
.pf.v4.vc-2-pg .ph.dk{background:#111111!important}
.pf.v4.vc-2-pg .ph.lt{background:#F9F9F9!important}
.pf .v4-v.vc-2-v{--v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-row:rgba(255,255,255,.04);--v4-in:#161616;--v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(255,255,255,.26);
  --v4-gold:#C2AE98;--vc2-ac:#C4B8F4;--vc2-acon:#1E1A36;--vc2-acc:#251F3D;--vc2-lk:#8FB2F2;--vc2-cur:#283152;--vc2-bar:#8FB2F2;--vc2-gold:#C2AE98;--vc2-gline:#A08F7C;
  --vc2-band:#EEEEEE;--vc2-bandt:#111111;--vc2-bandlk:#3A4A8C;--vc2-press:rgba(255,255,255,.08);--vc2-off:#222222;--vc2-cv:#191919;--vc2-out:#606060;--vc2-mc:#262319;--vc2-kb:#222222}
.pf .ph.lt .v4-v.vc-2-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-pn:#FCFCFC;--v4-solid:#FCFCFC;--v4-row:#FFFFFF;--v4-in:#FFFFFF;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.28);
  --v4-gold:#76685A;--vc2-ac:#4B3AA6;--vc2-acon:#FCFCFC;--vc2-acc:#F1EEFB;--vc2-lk:#3A4A8C;--vc2-cur:#ECEEF7;--vc2-bar:#3A4A8C;--vc2-gold:#76685A;
  --vc2-band:#202020;--vc2-bandt:#FCFCFC;--vc2-bandlk:#8FB2F2;--vc2-press:rgba(0,0,0,.05);--vc2-off:#f0f0f0;--vc2-cv:#f0f0f0;--vc2-out:#bbbbbb;--vc2-mc:#F4F1EA;--vc2-kb:#e8e8e8}
.vc-2-v [hidden]{display:none!important}
.vc-2-v .tap{cursor:pointer}
.vc-2-pg.mv{border:0;background:none;border-radius:0;overflow:visible}
.vc-2-pg .rp{position:static;display:inline-block;margin-top:6px}

/* 위 막대 덧붙임 — 저장 상태 · 아이콘 */
.vc-2-top .sv{display:inline-flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t2);flex:none;padding:0 4px;white-space:nowrap}
.vc-2-top .sv.err{color:var(--v4-danger)}
.vc-2-top .ib{cursor:pointer}.vc-2-top .ib.on{color:var(--vc2-gold)}.vc-2-top .ib.op{color:var(--v4-t1)}
.vc-2-top .tt small:empty{display:none}

/* 알약 — 고름 = 앱 보라 테 · 눌림 · 끔 */
.vc-2-v .v4-pill.on{--b:var(--vc2-ac);--t:var(--v4-t1);--f:var(--vc2-acc)}
.vc-2-v .v4-pill:active>span,.vc-2-v .v4-pill.prs>span{filter:brightness(1.35)}
.ph.lt .vc-2-v .v4-pill:active>span,.ph.lt .vc-2-v .v4-pill.prs>span,.vc-2-spec.lt .v4-pill.prs>span{filter:brightness(.92)}
.vc-2-v .v4-pill.off{opacity:.38;pointer-events:none}
.vc-2-v .v4-pill.sm>span{height:36px;padding:0 15px;font-size:11.5px}
.vc-2-v .v4-pill.sm>span::before,.vc-2-v .v4-pill.sm>span::after{display:none}
.vc-2-tb{display:inline-flex;align-items:center;min-height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer}
.vc-2-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.vc-2-v .v4-pill.vc-2-fab>span{height:42px;padding:0 24px}
.ph.lt .vc-2-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}
.vc-2-v .v4-in.on{border-color:var(--vc2-ac);box-shadow:inset 0 0 0 .5px var(--vc2-ac)}.vc-2-v .v4-in.on .lb{color:var(--vc2-ac)}
.vc-2-v .v4-in.err{border-color:var(--v4-danger)}.vc-2-v .v4-in.err .lb{color:var(--v4-danger)}
.vc-2-cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-2px}

/* ── 목록 행 · 지금 항목(▶ + 남청 세로 띠) · 큰 가는 숫자 ── */
.vc-2-list{position:relative}
.vc-2-r{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:5px 6px 5px 22px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box;
  color:var(--v4-t1);font-size:11.5px;transition:background-color .3s cubic-bezier(.05,.7,.1,1)}
.vc-2-r+.vc-2-r{margin-top:4px}
.vc-2-r .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vc-2-r .tx{flex:1;min-width:0}
.vc-2-r .tx b{display:block;font-weight:400;font-size:12px;line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-r .tx b.sf{font:400 13.5px/1.35 var(--fsr)}
.vc-2-r .tx i{display:block;font-style:normal;font-size:10px;line-height:1.4;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-r .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;font-size:11px;line-height:1.45}
.vc-2-r .tx i.mt{color:var(--v4-t3)}
.vc-2-r .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.vc-2-r.tap:active,.vc-2-r.prs{background:var(--vc2-press)}
.vc-2-r.off{opacity:.38}
.vc-2-r.cur{background:var(--vc2-cur);box-shadow:inset 3px 0 0 var(--vc2-bar)}
.vc-2-r.cur::before,.vc-2-ind::after,.vc-2-pi.cur::before{content:"";position:absolute;left:9px;top:50%;margin-top:-4px;border-left:6px solid var(--vc2-bar);border-top:4px solid transparent;border-bottom:4px solid transparent}
.vc-2-r.fo{outline:2px solid var(--v4-t1);outline-offset:1px}
.vc-2-list.sl .vc-2-r.cur{box-shadow:none}.vc-2-list.sl .vc-2-r.cur::before{display:none}
.vc-2-ind{position:absolute;left:0;right:0;top:0;height:0;pointer-events:none;z-index:2;box-shadow:inset 3px 0 0 var(--vc2-bar);opacity:0;
  transition:transform .3s cubic-bezier(.05,.7,.1,1),height .3s cubic-bezier(.05,.7,.1,1),opacity .15s linear}
.vc-2-ind.on{opacity:1}
.vc-2-rows.flat .vc-2-r{background:none;border-color:transparent}.vc-2-rows.flat .vc-2-r+.vc-2-r{margin-top:0;border-top-color:var(--v4-ln)}
.vc-2-num{flex:none;display:flex;flex-direction:column;align-items:flex-end;min-width:30px;line-height:1}
.vc-2-num b{display:block;font:200 22px/1 var(--fd);color:var(--vc2-gold);font-variant-numeric:lining-nums tabular-nums;letter-spacing:.01em}
.vc-2-num small{display:block;font-size:9px;color:var(--v4-t3);margin-top:3px}
.vc-2-cnt{display:inline-grid;overflow:hidden;vertical-align:bottom;height:1.2em;line-height:1.2em}
.vc-2-cnt>span{grid-area:1/1}
.vc-2-cnt>.out{animation:vc2-cout .2s cubic-bezier(.05,.7,.1,1) both}
.vc-2-cnt>.in{animation:vc2-cin .2s cubic-bezier(.05,.7,.1,1) both}
.vc-2-gl{display:flex;align-items:baseline;gap:6px;font-size:9.5px;color:var(--v4-t2);margin:12px 2px 5px;letter-spacing:.02em}
.vc-2-gl b{font:200 18px/1 var(--fd);color:var(--vc2-gold)}
.vc-2-gl:first-child{margin-top:4px}
/* ◆ 줄(빈 상태 안내 · 다음 할 일) */
.vc-2-dia{list-style:none;margin:0;padding:0;text-align:left}
.vc-2-dia li{position:relative;padding-left:15px;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vc-2-dia li+li{margin-top:3px}
.vc-2-dia li::before{content:"";position:absolute;left:2px;top:.66em;width:5px;height:5px;background:var(--v4-t2);transform:rotate(45deg)}
.vc-2-empty{display:flex;flex-direction:column;align-items:center;gap:10px;padding:0 26px}
.vc-2-empty>b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1);text-align:center}

/* 판 — 메뉴 · 시트 · 창 */
.vc-2-menu{position:absolute;z-index:6;width:196px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5);transform-origin:50% 0}
.vc-2-menu.upw{transform-origin:50% 100%}
.ph.lt .vc-2-menu{box-shadow:0 12px 26px rgba(0,0,0,.14)}
.vc-2-mi{display:flex;align-items:center;gap:10px;height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer;white-space:nowrap}
.vc-2-mi .ico{width:18px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vc-2-mi .tx{flex:1}
.vc-2-mi .ck{width:18px;display:grid;place-items:center;color:var(--vc2-ac)}
.vc-2-mi:active,.vc-2-mi.prs{background:var(--vc2-press)}
.vc-2-mi.off{opacity:.38;pointer-events:none}
.vc-2-mi.dg,.vc-2-mi.dg .ico{color:var(--v4-danger)}
.vc-2-menu .ml{font-size:9px;color:var(--v4-t3);padding:7px 10px 3px;letter-spacing:.02em}
.vc-2-menu hr{border:0;height:1px;background:var(--v4-ln);margin:3px 6px}
.vc-2-sheet{padding-top:8px}
.vc-2-sh{margin:0 0 4px}
.vc-2-sh small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vc-2-sh b{display:block;font:400 17px/1.35 var(--fsr);color:var(--v4-t1)}
.vc-2-q{font-size:11px;line-height:1.55;color:var(--v4-t2);margin-top:6px;white-space:pre-line}
.vc-2-dlg{top:50%;transform:translateY(-50%)}
.vc-2-dlg .v4-band{font-size:15px;line-height:1.55}
.vc-2-dlg p.d{white-space:pre-line}

/* ── 움직임(변형 C 토큰) ── */
@keyframes vc2-row{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes vc2-fade{from{opacity:0}to{opacity:1}}
@keyframes vc2-sheet{from{transform:translateY(100%)}to{transform:none}}
@keyframes vc2-sheetout{from{transform:none}to{transform:translateY(100%)}}
@keyframes vc2-menu{from{opacity:0;transform:scaleY(.88)}to{opacity:1;transform:none}}
@keyframes vc2-dlg{from{opacity:0;transform:translateY(-50%) scale(.94)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vc2-dlgout{from{opacity:1}to{opacity:0}}
@keyframes vc2-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes vc2-cin{from{transform:translateY(100%)}to{transform:none}}
@keyframes vc2-cout{from{transform:none}to{transform:translateY(-100%)}}
@keyframes vc2-toast{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.mv.go .vc-2-st>:not(.vc-2-ind),.vc-2-st.go>:not(.vc-2-ind){animation:vc2-row .2s cubic-bezier(.05,.7,.1,1) both}
.vc-2-st>*:nth-child(2){animation-delay:30ms!important}.vc-2-st>*:nth-child(3){animation-delay:60ms!important}.vc-2-st>*:nth-child(4){animation-delay:90ms!important}
.vc-2-st>*:nth-child(5){animation-delay:120ms!important}.vc-2-st>*:nth-child(n+6){animation-delay:150ms!important}
.vc-2-v .vc-2-up,.mv.go .vc-2-upmv{animation:vc2-sheet .45s cubic-bezier(.05,.7,.1,1) both}
.vc-2-v .vc-2-down{animation:vc2-sheetout .3s cubic-bezier(.3,0,.8,.15) both}
.vc-2-v .vc-2-dimin,.mv.go .vc-2-dimmv{animation:vc2-fade .2s linear both}
.vc-2-v .vc-2-menu.op{animation:vc2-menu .15s cubic-bezier(.2,0,0,1) both}
.vc-2-v .vc-2-dlg.op{animation:vc2-dlg .3s cubic-bezier(.05,.7,.1,1) both}
.vc-2-v .vc-2-dlg.cl{animation:vc2-dlgout .15s cubic-bezier(.3,0,.8,.15) both}
.vc-2-v .v4-toast.op{animation:vc2-toast .2s cubic-bezier(.05,.7,.1,1) both}
.vc-2-v .v4-toast.op .rl{animation:vc2-rule .3s cubic-bezier(.2,0,0,1) both}
body.rm .mv.go .vc-2-st>:not(.vc-2-ind),body.rm .vc-2-v .vc-2-up,body.rm .mv.go .vc-2-upmv,body.rm .vc-2-v .vc-2-menu.op,body.rm .vc-2-v .vc-2-dlg.op,body.rm .vc-2-v .v4-toast.op{animation:vc2-fade .15s linear both!important}
body.rm .vc-2-v .vc-2-down,body.rm .vc-2-v .vc-2-dlg.cl,body.rm .vc-2-v .v4-toast.op .rl,body.rm .vc-2-cnt>span{animation:none!important}body.rm .vc-2-cnt>.out{display:none}
body.rm .vc-2-v *{transition-duration:0s!important}
@media (prefers-reduced-motion:reduce){
 .mv.go .vc-2-st>:not(.vc-2-ind),.vc-2-v .vc-2-up,.mv.go .vc-2-upmv,.vc-2-v .vc-2-menu.op,.vc-2-v .vc-2-dlg.op,.vc-2-v .v4-toast.op{animation:vc2-fade .15s linear both!important}
 .vc-2-v .vc-2-down,.vc-2-v .vc-2-dlg.cl,.vc-2-v .v4-toast.op .rl,.vc-2-cnt>span{animation:none!important}.vc-2-cnt>.out{display:none}
 .vc-2-v *{transition-duration:0s!important}}

/* ═════ 원고 ═════ */
.vc-2-bd{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,0px);display:flex;flex-direction:column;justify-content:flex-end;gap:8px;padding:0 13px 10px;overflow:hidden}
.vc-2-b{position:relative;flex:none;padding:3px 4px;transition:transform .16s cubic-bezier(.2,0,0,1),box-shadow .16s,background-color .16s}
.vc-2-dl{display:flex;gap:8px;align-items:flex-start}
.vc-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px var(--v4-ln2);background:var(--vc2-off);display:grid;place-items:center;font:400 12px var(--fsr);color:var(--v4-t1)}
.vc-2-av svg.art{display:block;width:100%;height:100%}
.vc-2-dl .cl{flex:1;min-width:0}
.vc-2-nm{display:block;font:500 11px/1.3 var(--fs);color:var(--v4-t1);margin:2px 0 2px}
.vc-2-nm.no{color:var(--v4-t2)}
.vc-2-tx{font-size:12.5px;line-height:1.6;color:var(--v4-t1)}
.vc-2-dr{border:1.2px dashed var(--vc2-out);border-radius:3px;padding:6px 10px;font-size:11px;line-height:1.55;color:var(--v4-t2)}
.vc-2-sc{background:var(--vc2-band);color:var(--vc2-bandt);border-radius:3px;padding:9px 12px;font:600 12.5px/1.5 var(--fsr)}
.vc-2-lk{color:var(--vc2-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vc-2-sc .vc-2-lk{color:var(--vc2-bandlk)}
.vc-2-b.lift{z-index:4;background:var(--v4-pn);transform:scale(1.01);box-shadow:0 6px 16px rgba(0,0,0,.45),0 0 0 1px var(--v4-ln2)}
.ph.lt .vc-2-b.lift{box-shadow:0 6px 16px rgba(0,0,0,.14),0 0 0 1px var(--v4-ln2)}
.vc-2-b.on{box-shadow:0 0 0 1.5px var(--vc2-ac);border-radius:3px}
.vc-2-b.gone{display:none}
/* 입력 묶음 */
.vc-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--v4-pn);border-top:1px solid var(--v4-ln);padding:6px 10px 9px;display:flex;flex-direction:column;gap:6px}
.vc-2-ctx{display:flex;align-items:center;gap:7px;min-height:38px;padding-left:10px;font-size:11px;color:var(--v4-t1);border:1px solid var(--v4-ln);background:var(--v4-row)}
.vc-2-ctx .ic{color:var(--v4-t2);flex:none}
.vc-2-ctx b{flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-mode{display:flex;gap:4px}
.vc-2-mode .v4-pill>span{padding:0 18px}
.vc-2-ir{display:flex;align-items:flex-end}
.vc-2-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) .06s}
.vc-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.vc-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.5px var(--vc2-ac)}
.vc-2-who .vc-2-av{width:30px;height:30px;box-shadow:none}
.vc-2-att{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;border:1px solid var(--v4-ln2);color:var(--v4-t1);opacity:0;transform:scale(.6);box-sizing:border-box}
.vc-2-cp[data-m=dr] .vc-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.vc-2-cp[data-m=dr] .vc-2-att{opacity:1;transform:none}
.vc-2-cp[data-m=sc] .vc-2-slot{width:0}
.vc-2-cp[data-m=sc] .vc-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
.vc-2-fd{flex:1;min-width:0;background:var(--v4-ln2);padding:1px;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.vc-2-fd.on{background:var(--vc2-ac)}
.vc-2-fi{min-height:36px;display:flex;align-items:center;padding:6px 18px;font-size:12px;line-height:1.45;color:var(--v4-t1);background:var(--v4-in);
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.vc-2-fi>span{min-width:0}
.vc-2-fi .pt{color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-cp[data-m=dr] .vc-2-fd{background:none;clip-path:none;padding:0;border:1px dashed var(--v4-ln2)}
.vc-2-cp[data-m=dr] .vc-2-fd.on{border-color:var(--vc2-ac)}
.vc-2-cp[data-m=dr] .vc-2-fi{clip-path:none;padding:6px 12px}
.vc-2-cp[data-m=sc] .vc-2-fd{clip-path:none;padding:1.5px;background:var(--v4-t2)}
.vc-2-cp[data-m=sc] .vc-2-fi{clip-path:none;padding:6px 12px;font-family:var(--fsr);font-weight:600}
.vc-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:var(--vc2-off);color:var(--v4-t3)}
.vc-2-send.go{background:var(--vc2-ac);color:var(--vc2-acon);cursor:pointer}
.vc-2-menu .vc-2-av{width:24px;height:24px}
/* 장 목록 */
.vc-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:4px 10px 0}
.vc-2-ch{min-height:56px;padding-right:2px}
/* 펼친 화면 — 프로젝트 패널(판) */
.vc-2-pp{position:absolute;left:0;top:0;bottom:0;width:213px;background:var(--v4-pn);border-right:1px solid var(--v4-ln2);padding:12px 8px 8px;display:flex;flex-direction:column;box-sizing:border-box;z-index:2}
.vc-2-pp .hd{padding:2px 10px 10px}
.vc-2-pp .hd b{display:block;font:700 15px/1.3 var(--fsr);color:var(--v4-t1)}
.vc-2-pp .hd i{display:block;width:38px;height:1px;background:var(--vc2-gold);margin-top:7px}
.vc-2-pp .sq{display:flex;gap:6px;margin:0 4px 8px}
.vc-2-pp .sq span{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln);color:var(--v4-t2)}
.vc-2-pp .sq span.on{color:var(--vc2-gold)}
.vc-2-pp .v4-in{min-height:40px;gap:8px;margin:0 4px 6px}
.vc-2-pi{position:relative;display:flex;align-items:center;gap:9px;min-height:38px;padding:0 8px 0 22px;font-size:11px;color:var(--v4-t2);transition:background-color .3s cubic-bezier(.05,.7,.1,1)}
.vc-2-pi .ic{color:var(--v4-t2);flex:none}
.vc-2-pi.cur{background:var(--vc2-cur);box-shadow:inset 3px 0 0 var(--vc2-bar);color:var(--v4-t1)}
.vc-2-pi.cur .ic{color:var(--v4-t1)}
.vc-2-pi .n{width:16px;text-align:left;font:300 13px var(--fd);color:var(--vc2-gold);flex:none}
.vc-2-pi .t{margin-left:auto;font:200 15px var(--fd);color:var(--vc2-gold)}
.vc-2-pi .w{margin-left:6px;width:9px;height:9px;border-radius:50%;border:1.2px solid var(--vc2-gold);box-sizing:border-box;background:var(--vc2-ac);background-clip:content-box;padding:1.2px;flex:none}
.vc-2-pi span.tl{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-pp .lb{font-size:9px;color:var(--v4-t3);margin:10px 10px 2px 22px}
.vc-2-pp .sc2{flex:1;min-height:0;overflow:hidden}
.vc-2-pp .ft{margin-top:auto;border-top:1px solid var(--v4-ln);padding-top:2px}
.vc-2-ed{position:absolute;left:213px;right:0;top:0;bottom:0}

/* ═════ 추리 보드 — 단서판 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 여기에만 ═════ */
.vc-2-cv{position:absolute;left:0;right:0;top:74px;bottom:0;background:var(--vc2-cv);overflow:hidden;border-top:1px solid var(--v4-ln)}
.vc-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.vc-2-ln path{fill:none;stroke:rgba(238,238,238,.5);stroke-width:1.1;stroke-dasharray:1.6 2.4}
.vc-2-ln circle{fill:var(--vc2-cv);stroke:rgba(238,238,238,.7);stroke-width:1}
.vc-2-ln text{font:9.5px var(--fs);fill:#b4b4b4;paint-order:stroke;stroke:var(--vc2-cv);stroke-width:3px;stroke-linejoin:round}
.ph.lt .vc-2-ln path{stroke:rgba(32,32,32,.5)}.ph.lt .vc-2-ln circle{stroke:rgba(32,32,32,.65)}.ph.lt .vc-2-ln text{fill:#646464}
.vc-2-ln .new path,.vc-2-ln .new circle{clip-path:inset(0 100% 0 0);transition:clip-path .45s cubic-bezier(.2,0,0,1)}
.vc-2-ln .new text{opacity:0;transition:opacity .2s}
.ph.linked .vc-2-ln .new path,.ph.linked .vc-2-ln .new circle{clip-path:inset(0 0 0 0)}
.ph.named .vc-2-ln .new text{opacity:1}
.vc-2-c{position:absolute;cursor:pointer;filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.5)) drop-shadow(1px 4px 6px rgba(0,0,0,.3));transition:transform .14s cubic-bezier(.2,0,0,1)}
.ph.lt .vc-2-c{filter:drop-shadow(0 1px 1px rgba(0,0,0,.2)) drop-shadow(1px 3px 5px rgba(0,0,0,.14))}
.vc-2-n{position:absolute;inset:0;background:#F4F1EA;color:#202020;padding:10px 11px 9px;font-size:11px;line-height:1.4;box-sizing:border-box}
.ph.lt .vc-2-n,.ph.lt .vc-2-p{background:#fcfcfc}
.vc-2-n .k{display:block;font-size:9px;color:#646464;margin-bottom:2px}
.vc-2-n .ft{position:absolute;right:10px;bottom:7px;font-size:9px;color:#646464}
.vc-2-p{position:absolute;inset:0;background:#F4F1EA;padding:4px 4px 0}
.vc-2-p svg.art{display:block;width:100%}
.vc-2-p .cp{display:block;padding:3px 2px 0;font-size:11px;line-height:1.25;color:#202020;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-p .cp i{font-style:normal;color:#646464;font-size:9px;margin-left:4px}
.vc-2-c .sel{position:absolute;inset:-5px;border:1.5px solid var(--vc2-ac);opacity:0;transition:opacity .12s;pointer-events:none}
.vc-2-c.on .sel{opacity:1}
.vc-2-c.on{transform:translateY(-2px)}
.vc-2-c.miss{filter:none;opacity:.55}
.vc-2-c.miss .vc-2-p{background:none;outline:1px dashed var(--v4-ln2);outline-offset:-1px}
.vc-2-c.miss .vc-2-p svg{opacity:.25}
.vc-2-fit{position:absolute;right:8px;top:8px;z-index:2}
.vc-2-stale{position:absolute;left:8px;top:8px;z-index:2}
.vc-2-acts{left:8px;right:8px;bottom:10px;padding:7px;box-shadow:0 10px 24px rgba(0,0,0,.5)}
.ph.lt .vc-2-acts{box-shadow:0 8px 20px rgba(0,0,0,.14)}
.vc-2-acts .hd{font:400 13px/1.3 var(--fsr);color:var(--v4-t1);padding:0 3px 7px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-acts .hd i{font:9.5px var(--fs);font-style:normal;color:var(--v4-t2);margin-left:6px}
.vc-2-acts .rw{display:flex;gap:4px}
.vc-2-ac{flex:1;height:46px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:9.5px;color:var(--v4-t1);border:1px solid var(--v4-ln);background:var(--v4-row);cursor:pointer;box-sizing:border-box}
.vc-2-ac .ic{color:var(--v4-t2)}
.vc-2-ac.pr{background:#F4F1EA;border-color:#F4F1EA;color:#202020}.vc-2-ac.pr .ic{color:#202020}
.ph.lt .vc-2-ac.pr,.vc-2-spec.lt .vc-2-ac.pr{background:#202020;border-color:#202020;color:#F4F1EA}.ph.lt .vc-2-ac.pr .ic,.vc-2-spec.lt .vc-2-ac.pr .ic{color:#F4F1EA}
.vc-2-ac.off{opacity:.38;pointer-events:none}
.vc-2-ac:active,.vc-2-ac.prs{background:var(--vc2-press);border-color:var(--v4-ln2)}
.vc-2-hint{top:84px;bottom:auto}
.vc-2-hint .rl::after{background:var(--vc2-ac)!important}
.vc-2-pair{display:flex;align-items:center;gap:8px;font:400 13px/1.3 var(--fsr);color:var(--v4-t1);margin-top:10px}
.vc-2-pair i{font-style:normal;color:var(--v4-t2)}
.vc-2-sheet .v4-in{margin-top:16px}
.vc-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
.vc-2-ft{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.vc-2-ck{width:18px;height:18px;border:1.5px solid var(--v4-t2);border-radius:2px;display:grid;place-items:center;flex:none;color:var(--vc2-acon);box-sizing:border-box}
.vc-2-ck.on{background:var(--vc2-ac);border-color:var(--vc2-ac)}
.vc-2-pick .vc-2-r{padding-left:10px;min-height:46px}
.vc-2-edge{display:flex;align-items:center;gap:6px;min-height:38px;padding:0 0 0 44px;font-size:11px;color:var(--v4-t1)}
.vc-2-edge .a{color:var(--v4-t2)}
.vc-2-edge .l{font-size:10px;color:var(--vc2-lk)}
.vc-2-edge .t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-edge .e{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vc-2-hl{height:1px;background:var(--v4-ln);margin:6px 4px 0}
.vc-2-side{position:absolute;right:0;top:50px;bottom:0;width:214px;background:var(--v4-pn);border-left:1px solid var(--v4-ln2);padding:14px 12px;box-sizing:border-box}
.vc-2-side .acol{display:grid;gap:6px;margin:12px 0}
.vc-2-side .acol .v4-pill>span{justify-content:flex-start}

/* ═════ 위키 ═════ */
.vc-2-pg2{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:8px 13px 0}
.vc-2-find{gap:8px;color:var(--v4-t3)}.vc-2-find .ic{color:var(--v4-t2)}
/* 아이콘 탭 줄 — 지금 = 1px 고리(글 색) + 글 진하게 */
.vc-2-tabs{position:relative;display:flex;gap:2px;overflow-x:auto;scrollbar-width:none;margin:10px -13px 10px;padding:0 13px}
.vc-2-tabs::-webkit-scrollbar{display:none}
.vc-2-tab{flex:none;width:44px;min-height:52px;display:flex;flex-direction:column;align-items:center;gap:3px;cursor:pointer;color:var(--v4-t2)}
.vc-2-tab .o{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px transparent;transition:box-shadow .3s cubic-bezier(.05,.7,.1,1),color .3s}
.vc-2-tab .lb{font-size:9.5px;line-height:1.2;white-space:nowrap}
.vc-2-tab .lb em{font-style:normal;color:var(--v4-t3);margin-left:2px}
.vc-2-tab.on{color:var(--v4-t1)}
.vc-2-tab.on .o{box-shadow:inset 0 0 0 1px var(--v4-t1)}
.vc-2-tab.on .lb{font-weight:700}
.vc-2-tab:active .o,.vc-2-tab.prs .o{background:var(--vc2-press)}
.vc-2-tabs.eq{margin:0;padding:0;gap:0}.vc-2-tabs.eq .vc-2-tab{flex:1;width:auto}
.vc-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.vc-2-card{min-height:118px;padding:9px 9px 7px;display:flex;flex-direction:column;gap:3px;background:var(--v4-row);border:1px solid var(--v4-ln);cursor:pointer;box-sizing:border-box}
.vc-2-card:active,.vc-2-card.prs{background:var(--vc2-press)}
.vc-2-card .hd{display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--v4-t2)}
.vc-2-card .ti{display:flex;align-items:center;gap:3px;font:400 13.5px/1.3 var(--fsr);color:var(--v4-t1);margin-top:2px}
.vc-2-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-card .ds{font-size:11px;line-height:1.4;color:var(--v4-t2);height:31px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vc-2-card .af{display:flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t2);height:15px;margin-top:auto}
.vc-2-pt{flex:none;line-height:0;box-shadow:0 0 0 1px var(--v4-ln2);border-radius:50%;overflow:hidden}
.vc-2-pt svg.art{display:block}
.vc-2-bdg{flex:none;width:25px;height:25px;display:grid;place-items:center;border:1px solid var(--v4-ln2);border-radius:50%;color:var(--v4-t2);box-sizing:border-box}
.vc-2-fav{color:var(--vc2-gold);flex:none;display:inline-grid}
.vc-2-wempty{grid-column:1/-1;padding:30px 0 0}
/* 문서 */
.vc-2-dc{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,0px);overflow:hidden;padding:12px 14px 0}
.vc-2-head{display:flex;gap:12px;align-items:flex-start}
.vc-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.vc-2-head h3{margin:0;word-break:keep-all;display:flex;align-items:center;gap:5px;font:400 21px/1.25 var(--fd);color:var(--v4-t1)}
.vc-2-head .et{font-size:11px;font-weight:600;color:var(--vc2-gold)}
.vc-2-sb{font-size:11.5px;line-height:1.45;color:var(--v4-t2)}
.vc-2-aff{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:var(--v4-t2)}
.vc-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.vc-2-tag{font-size:9.5px;color:var(--v4-t2);border:1px solid var(--v4-ln2);padding:2px 9px;border-radius:999px}
.vc-2-ib{position:relative;border:1px solid var(--v4-ln2);margin-top:12px;background:var(--v4-pn);border-radius:3px;overflow:hidden}
.vc-2-ib::before{content:"";position:absolute;left:0;right:0;top:0;height:1.6px;background:var(--vc2-gline);z-index:1}
.vc-2-ib .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid var(--v4-ln);font-size:11px;color:var(--v4-t1)}
.vc-2-ib .r:first-of-type{border-top:0}
.vc-2-ib .r.lkr{min-height:38px}
.vc-2-ib .r i{font-style:normal;font-size:9.5px;color:var(--v4-t2);width:66px;flex:none}
.vc-2-ibh{display:flex;align-items:center;gap:9px;padding:9px 11px;background:var(--vc2-mc);border-bottom:1px solid var(--v4-ln)}
.vc-2-ibh b{display:block;font:400 15px/1.25 var(--fd);color:var(--v4-t1)}
.vc-2-ibh small{display:block;font:600 10px var(--fsr);color:var(--vc2-gold);margin-top:1px}
.vc-2-ibh .bx{width:28px;height:28px;display:grid;place-items:center;border:1px solid var(--vc2-gold);border-radius:50%;color:var(--vc2-gold);flex:none}
.vc-2-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;border-bottom:1px solid var(--v4-ln2);font:400 16px/1.3 var(--fsr);color:var(--v4-t1)}
.vc-2-sec .no{margin-right:7px}
.vc-2-sec .tx{flex:1}
.vc-2-sec .fo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);margin-right:-8px}
.vc-2-pp2{font-size:12px;line-height:1.65;color:var(--v4-t1);margin:8px 0 0}
.vc-2-fn{color:var(--vc2-lk);font-size:9px;vertical-align:super;font-weight:600}
.vc-2-h{font:400 16px/1.3 var(--fsr);color:var(--v4-t1);margin:16px 0 4px}
.vc-2-h.s{font-size:13px;color:var(--v4-t2);margin-top:10px}
.vc-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:var(--v4-t1);padding:6px 0;border-top:1px solid var(--v4-ln)}
.vc-2-fl b{color:var(--vc2-lk);font-weight:600;width:30px;flex:none}
.vc-2-rl{display:flex;align-items:center;min-height:38px;border-top:1px solid var(--v4-ln);gap:10px;cursor:pointer}
.vc-2-rl .n{flex:1;font:400 12.5px var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-2-rl .l{font-size:11px;color:var(--vc2-lk)}
.vc-2-ev{display:flex;gap:8px;min-height:38px;border-top:1px solid var(--v4-ln);padding:7px 0;align-items:flex-start;box-sizing:border-box}
.vc-2-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:var(--vc2-gold);line-height:1.4}
.vc-2-ev .n{font:400 12.5px/1.3 var(--fsr);color:var(--v4-t1)}
.vc-2-ev .n small{display:block;font:10px var(--fs);color:var(--v4-t2);margin-top:2px}
.vc-2-wl{position:absolute;left:213px;top:50px;bottom:0;right:196px;overflow:hidden;padding:14px 16px 0 16px}
.vc-2-wr{position:absolute;right:0;top:50px;bottom:0;width:196px;border-left:1px solid var(--v4-ln);padding:12px 12px 0;overflow:hidden;box-sizing:border-box}
.vc-2-wr .vc-2-ib{margin-top:0}
.vc-2-wr .vc-2-h{margin:10px 0 2px}.vc-2-wr .vc-2-h.s{margin-top:6px}
/* 새 문서 시트 */
.vc-2-af{display:flex;align-items:center;min-height:44px;border:1px solid var(--v4-ln2);padding:4px 6px 4px 12px;box-sizing:border-box;background:var(--v4-in);margin-top:13px;cursor:pointer}
.vc-2-af .c{flex:1}.vc-2-af small{display:block;font-size:9px;color:var(--v4-t2)}.vc-2-af span{display:block;font-size:11.5px;color:var(--v4-t2)}
.vc-2-af .ic{color:var(--v4-t2)}
.vc-2-btns{display:flex;gap:8px;margin-top:16px}.vc-2-btns>.v4-pill{flex:1}.vc-2-btns>.v4-pill>span{width:100%;box-sizing:border-box}

/* ═════ 부품 상태 판 ═════ */
figure.pf.vc-2-specf{width:300px}
.vc-2-spec{width:300px;box-sizing:border-box;background:#111111;color:#eeeeee;padding:12px 12px 14px;border-radius:14px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.vc-2-spec.lt{background:#F9F9F9;color:#202020;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.vc-2-spec .sl{font-size:9.5px;color:var(--v4-t3);margin:12px 0 5px;letter-spacing:.02em}
.vc-2-spec .sl:first-child{margin-top:0}
.vc-2-spec .sr{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.vc-2-spec .cap{display:block;font-size:9px;color:var(--v4-t3);margin-top:3px;text-align:center}
.vc-2-spec .cell{display:flex;flex-direction:column;align-items:center}
.vc-2-spec .vc-2-r{width:100%}
.vc-2-load{display:flex;align-items:center;gap:8px;font-size:9.5px;color:var(--v4-t2)}
.vc-2-load i{width:14px;height:14px;border-radius:50%;border:1.5px solid var(--v4-ln2);border-top-color:var(--v4-t1);animation:vc2-spin .9s linear infinite;box-sizing:border-box}
@keyframes vc2-spin{to{transform:rotate(360deg)}}
body.rm .vc-2-load i{animation:none}
@media (prefers-reduced-motion:reduce){.vc-2-load i{animation:none}}
"""

# ───────── 공통 ─────────
SAVE = {"저장됨": ("vc2_cloud", ""), "저장 중": ("vc2_sync", ""), "저장 실패": ("vc2_err", "err")}


def save_html(state="저장됨"):
    i, c = SAVE[state]
    return f'<span class="sv{(" " + c) if c else ""}">{ic(i, 13, 1.5)}{state}</span>'


def tbar(title, small="", lead="menu", right=(), save=None, style=""):
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    sm = f"<small>{small}</small>"
    sv = save_html(save) if save else ""
    rt = ""
    for r in right:
        r = tuple(r) if isinstance(r, tuple) else (r,)
        name, on, attrs = r[0], (r[1] if len(r) > 1 else False), (r[2] if len(r) > 2 else "")
        rt += f'<span class="ib{" on" if on else ""}" {attrs}>{ic(name, 18, 1.5)}</span>'
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-top vc-2-top"{st}>{ld}<span class="tt">{sm}<b>{title}</b></span>{sv}{rt}</div>'


def fig(body, dark=True, cls="", label="", sub=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vc-2-pg{(' ' + cls) if cls else ''}", label=label, sub=sub)


def wfig(body, label, sub, h=460, dark=True, cls="", w=640):
    return wide(body, "ink", dark, label=label, sub=sub, h=h, w=w).replace(
        'class="pf wide"', f'class="pf wide v4 v4g-ink vc-2-pg{(" " + cls) if cls else ""}"', 1)


def wrap(inner, cls=""):
    return f'<div class="v4-v v4-s vc-2-v{(" " + cls) if cls else ""}">{inner}</div>'


def mi(label, icon, cls="", attrs="", end=""):
    return (f'<div class="vc-2-mi{(" " + cls) if cls else ""}" {attrs}><span class="ico">{ic(icon, 16, 1.5)}</span>'
            f'<span class="tx">{label}</span>{end}</div>')


def r_(title, sub="", icon=None, end="", cls="", attrs="", serif=False, two=False):
    ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>' if icon else ""
    sb = f'<i class="{"two" if two else ""}{" mt" if sub == "비어 있음" else ""}">{sub}</i>' if sub else ""
    return (f'<div class="vc-2-r{(" " + cls) if cls else ""}" {attrs}>{ico}<span class="tx"><b{" class=sf" if serif else ""}>{title}</b>{sb}</span>{end}</div>')


def numc(n, cap=""):
    return f'<span class="vc-2-num"><b>{n}</b>{f"<small>{cap}</small>" if cap else ""}</span>'


def sheet_head(small, title):
    return f'<div class="vc-2-sh"><small>{small}</small><b>{title}</b></div>'


def dlg(title, body, ok="삭제", hidden=False, cls=""):
    h = " hidden" if hidden else ""
    return (f'<div class="v4-pn v4-dlg vc-2-dlg{(" " + cls) if cls else ""}"{h}>' + band(title, sm=True)
            + f'<p class="d" data-pv>{body}</p><div class="v4-acts">' + pill("취소", attrs='data-a="no"')
            + pill(ok, "dg", attrs='data-a="yes"') + '</div></div>')


def empty_(title, lines, action=""):
    li = "".join(f"<li>{x}</li>" for x in lines)
    return f'<div class="vc-2-empty"><b>{title}</b><ul class="vc-2-dia">{li}</ul>{action}</div>'


def replay():
    return '<button class="rp" type="button">다시 보기</button>'


def spec(inner, label, sub="", light=False, cls=""):
    lt = " lt" if light else ""
    return (f'<figure class="pf vc-2-specf{(" " + cls) if cls else ""}"><div class="v4-v{lt or " ink"} vc-2-v vc-2-spec{lt}">{inner}</div>'
            f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption></figure>')


def panel(cur_dest="원고", cur_ch=None, cur_doc=None):
    """프로젝트 패널(앱 ProjectPanel.kt) — 지금 자리 = ▶ + 남청 세로 띠, 장 번호 = 가는 금 숫자, 마지막으로 쓴 장 = 쓰는 중 구슬(금 테)."""
    def item(icon, label, end=""):
        c = " cur" if label == cur_dest else ""
        return f'<div class="vc-2-pi{c}">{ic(icon, 16, 1.5)}<span class="tl">{label}</span>{end}</div>'
    chs = "".join(f'<div class="vc-2-pi{" cur" if i == cur_ch else ""}"><span class="n">{i + 1}</span><span class="tl">{t}</span>'
                  f'{"<span class=w aria-label=\"쓰는 중\"></span>" if i == 1 else ""}</div>'
                  for i, (t, _) in enumerate(M.CHAPTERS))
    docs = "".join(f'<div class="vc-2-pi{" cur" if t == cur_doc else ""}"><span class="tl">{t}</span></div>'
                   for t in ("에드먼드 그레이", "은 식기 도난", "실버리움", "식기장"))
    return ('<div class="vc-2-pp"><div class="hd"><b>은빛 궁전의 밤</b><i></i></div>'
            f'<div class="sq"><span>{ic("book", 17, 1.5)}</span><span>{ic("set", 17, 1.5)}</span><span class="on">{ic("vc2_starf", 16, 1.2)}</span></div>'
            f'<div class="v4-in">{ic("search", 15, 1.5)}<span class="ph0">이 프로젝트 검색</span></div>'
            + item("vc2_dash", "개요") + item("vc2_note", "원고") + item("nodes", "추리 보드") + item("wiki", "위키")
            + item("vc2_staro", "즐겨찾기", '<span class="t">2</span>')
            + f'<div class="sc2"><div class="lb">장</div>{chs}<div class="lb">최근 위키 문서</div>{docs}</div>'
            + f'<div class="ft">{item("vc2_tune", "앱 설정")}</div></div>')


def table(rows):
    return ref_table(rows, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


def spec_table(rows):
    return ref_table(rows, head=("부품", "크기(dp · sp)", "색 · 선", "상태 · 움직임(ms · 이징)"))


def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과", "비고"))


# ═════════════════════ 원고 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="vc-2-av"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="vc-2-lk">\1</span>', t)


def block(b, cls=""):
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="vc-2-dl">{av(who)}<div class="cl"><span class="vc-2-nm">{who}</span>'
                 f'<div class="vc-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="vc-2-dr">{linked(text)}</div>'
    else:
        inner = f'<div class="vc-2-sc">{linked(text)}</div>'
    return f'<div class="vc-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def body_blocks(cb, lift=None, sel=None, style="", top=74):
    out = []
    for b in BLOCKS:
        cls = " ".join(c for c, on in (("lift", b[0] == lift), ("on", b[0] == sel)) if on)
        out.append(block(b, cls))
    return f'<div class="vc-2-bd" style="--cb:{cb}px;top:{top}px;{style}">{"".join(out)}</div>'


def ed_head(title="사라진 은 식기", save="저장됨", style=""):
    return tbar(title, small="원고", lead="back", save=save, style=style)


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, focus=False):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="vc-2-ctx">{ic("pen" if k == "edit" else "vc2_ins", 15, 1.5)}<b>{label}</b>{pill(act, cls="sm")}</div>'
    modes = "".join(pill(n, cls="sm" + (" on" if m == mode else ""), attrs=f'data-m="{m}"') for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = (f'<span>{text}<span class="vc-2-cur"></span></span>' if text
          else (f'<span class="pt">{ph}</span>' if not focus else f'<span><span class="vc-2-cur"></span></span><span class="pt">{ph}</span>'))
    send = "vc-2-send go" if text else "vc-2-send"
    return (f'<div class="vc-2-cp" data-m="{mode}">{c}<div class="vc-2-mode">{modes}</div>'
            f'<div class="vc-2-ir"><div class="vc-2-slot"><span class="vc-2-who" data-a="who">{av(who)}</span>'
            f'<span class="vc-2-att" data-a="att">{ic("clip", 18, 1.5)}</span></div>'
            f'<div class="vc-2-fd{" on" if (focus or text) else ""}"><div class="vc-2-fi">{fd}</div></div><span class="{send}">{ic("vc2_send", 17, 1.5)}</span></div></div>')


CB = 102      # 입력 묶음 높이(종류 줄 38 + 입력 줄 38 + 여백)


def speaker_menu(current="리안", hidden=False, style=""):
    def person(n):
        ck = f'<span class="ck">{ic("vc2_check", 16, 1.8)}</span>' if n == current else '<span class="ck"></span>'
        return (f'<div class="vc-2-mi" data-who="{n}"><span class="ico">{av(n, 24)}</span>'
                f'<span class="tx">{n}</span>{ck}</div>')
    rows = ('<div class="ml">이 장의 화자 · 최근 쓴 순</div>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<hr><div class="ml">인물</div>' + person("왕비 엘리너")
            + '<hr>' + mi("이름 없음", "vc2_noname", attrs='data-who=""') + mi("새 인물…", "vc2_padd"))
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn vc-2-menu vc-2-spk upw{"" if hidden else " op"}"{st}{" hidden" if hidden else ""}>{rows}</div>'


def doc_sheet(hidden=True):
    """문서 연결 시트(Pickers.kt 153–220) — 위키 문서 · 장을 골라 [[이름]]으로 넣음."""
    pages = [("에드먼드 그레이", "인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.", "person"),
             ("동쪽 회랑", "장소 · 식기장으로 이어지는 복도.", "place"),
             ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "person"),
             ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "place")]
    rows = "".join(r_(t, s, icon=i, cls="tap", attrs=f'data-pick="{t}"') for t, s, i in pages)
    chs = "".join(r_(t, "장", icon="book", cls="tap", end=numc(n, "블록"), attrs=f'data-pick="{t}"')
                  for t, n in (("연회의 밤", 31), ("동쪽 회랑", 12)))
    h = " hidden" if hidden else ""
    return (f'<div class="v4-pn v4-sheet vc-2-sheet vc-2-docs" style="top:150px"{h}><span class="hdl"></span>'
            + sheet_head("원고", "문서 연결")
            + '<div class="vc-2-q">선택한 문서 이름이 [[이름]]으로 들어가요. 블록에서 누르면 그 문서가 열려요.</div>'
            + f'<div class="v4-in vc-2-find" style="margin-top:10px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
            + f'<div class="vc-2-gl">위키</div><div class="vc-2-rows flat vc-2-list">{rows}</div>'
            + f'<div class="vc-2-gl">원고</div><div class="vc-2-rows flat vc-2-list">{chs}</div></div>')


def ed_live():
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안")
             + speaker_menu(hidden=True, style=f"left:6px;bottom:{CB - 44}px")
             + '<div class="v4-dim vc-2-dimin" hidden></div>' + doc_sheet())
    return fig(b, cls="vc-2-mlive",
               label="① 기본 — 장 편집기 (눌러 보기)",
               sub="바탕은 앱 먹 #111 그대로, 블록 영역(본문)에는 장식이 없다. 위 막대 2단 머리 = 작은 「원고」 / 장 제목 + 저장 상태. "
                   "아래 「대사 · 지침 · 장면」을 누르면 왼쪽 칸(화자 초상 → 문서 연결 클립 → 없음)과 입력칸 모양 · 자리 글이 앱 그대로 바뀐다(칸 0.24초도 앱 값). 고른 종류 = 앱 보라 테. "
                   "대사일 때 초상 → 화자 메뉴(위로 펴짐 150ms), 지침일 때 클립 → 「문서 연결」 시트(③). 대사 블록 = 초상 28px(36dp) · 이름 11px · 글 12.5px(16sp) — 역할 칸 없음(앱 Blocks.kt 178–184).")


def ch_rows(open_i=None):
    out = []
    for i, (t, s) in enumerate(M.CHAPTERS):
        if s == "비어 있음":
            n, last = None, "비어 있음"
        else:
            cnt, last = s.split(" · ", 1)
            n = cnt.replace("블록 ", "")
        end = (numc(n, "블록") if n else "") + f'<span class="mo" data-a="more" aria-label="「{t}」 메뉴">{ic("v4_more", 16, 1.6)}</span>'
        out.append(r_(t, last, end=end, cls="vc-2-ch tap" + (" cur" if i == open_i else ""), attrs=f'data-i="{i}"', serif=True, two=True))
    return "".join(out)


def ms_list():
    menu = ('<div class="v4-pn vc-2-menu vc-2-cm" style="width:178px" hidden>' + mi("제목 수정", "pen")
            + mi("위로 옮기기", "vc2_up", attrs='data-u') + mi("아래로 옮기기", "vc2_down", attrs='data-d') + mi("보관", "vc2_box") + '</div>')
    b = wrap(tbar("원고", lead="menu", save="저장됨")
             + f'<div class="vc-2-ls"><div class="vc-2-list sl vc-2-st">{ch_rows()}<span class="vc-2-ind"></span></div></div>'
             + pill("새 장", "pr", icon="plus", cls="vc-2-fab") + menu)
    return fig(b, cls="vc-2-mcl mv",
               label="② 메뉴 — 장 목록 ⋮ (눌러 보기)",
               sub="장 줄 = 짙은 반투명 행 56px + 1px 테. 제목 명조 13.5px · 마지막 줄 2줄 11px. 「블록 N」의 N은 오른쪽 큰 가는 숫자 22px(28sp, 금)로 옮겨 적었다(같은 글 · 자리만 바뀜, 비어 있음은 그대로 글). "
                   "⋮ → 메뉴(줄 38px): 제목 수정 · 위로 · 아래로 옮기기 · 보관(맨 위 「위로」 · 맨 아래 「아래로」는 끔 38%). "
                   "메뉴가 걸린 줄 = 지금 항목 ▶ + 남청 세로 띠, 다른 줄 ⋮를 누르면 띠가 미끄러져 옮겨 간다(vc.indicator 300ms). 앱 폰 목록에는 「고른 장」이 없어(Manuscript.kt 120 selectedId = null) 메뉴 대상 표시로만 썼다. "
                   "화면에 들어오면 줄이 차례로 놓인다(vc.rows 200ms · 30ms 간격). " + replay())


def ed_sheet():
    sh = doc_sheet(hidden=False).replace('vc-2-docs"', 'vc-2-docs vc-2-upmv"', 1)
    b = wrap(ed_head() + body_blocks(CB) + composer("dr", "리안") + '<div class="v4-dim vc-2-dimmv"></div>' + sh)
    return fig(b, cls="mv",
               label="③ 시트 — 지침의 클립 → 「문서 연결」",
               sub="시트 제목은 붓질 띠 없이 2단 머리(위 줄 「원고」 = 지금 화면 이름, 앱에 있는 글) · 손잡이 32×3. 안내 한 줄 · 「문서 이름 검색」 · 묶음 「위키」 · 「원고」(앱 SectionLabel) · 줄 46px(분류 아이콘 · 제목 · 「분류 · 한 줄 설명」). "
                   "장 줄의 「블록 N」은 큰 가는 숫자. 앱은 문서를 고르면 바로 닫히고 입력칸 커서 자리에 [[이름]]이 들어간다(Pickers.kt 153–220). "
                   "올라옴 = vc.sheet 450ms cubic-bezier(.05,.7,.1,1) · 깔림 200ms. " + replay())


def block_menu():
    rows = (mi("수정", "pen", attrs='data-a="edit"')
            + mi("대사로 변경", "vc2_swap", "to-dl") + mi("지침으로 변경", "vc2_swap", "to-dr") + mi("장면으로 변경", "vc2_swap", "to-sc")
            + mi("위로 옮기기", "vc2_up") + mi("아래로 옮기기", "vc2_down") + mi("아래에 삽입", "vc2_ins")
            + "<hr>" + mi("삭제", "vc2_trash", "dg", attrs='data-a="del"'))
    return f'<div class="v4-pn vc-2-menu vc-2-bm" hidden>{rows}</div>'


def ed_confirm():
    d = ('<div class="v4-dim vc-2-dimin" hidden></div>'
         + dlg("블록을 삭제할까요?", f"「{M.preview(BLOCKS[2])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.", hidden=True, cls="vc-2-del"))
    tst = toast("블록을 삭제했어요", action="되돌리기", style=f"bottom:{CB + 10}px").replace('class="v4-toast', 'hidden class="v4-toast', 1)
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안") + block_menu() + d + tst)
    return fig(b, cls="vc-2-mdm",
               label="④ 확인 창 — 블록 길게 → 블록 메뉴 → 삭제 → 되돌리기 (눌러 보기)",
               sub="블록을 0.45초 누르면(마우스는 오른쪽 단추도) 블록이 들리고(판 면 · 그림자 · 1.01배, 앱 그대로) 메뉴가 그 자리에서 펴진다(150ms): 수정 · (지금 종류 빼고) ○○로 변경 · 위로 · 아래로 · 아래에 삽입 · 괘선 · 삭제(붉은 글). "
                   "「삭제」 → 이 변형에서 붓질 띠가 들어가는 유일한 자리, 확인 창 제목(vc.dialog 들어옴 300ms / 나감 150ms) · 취소 / 삭제(오른쪽 아래, 앱 그대로) → 괘선 사이 알림(괘선 300ms 펴짐) + 「되돌리기」. 처음에는 메뉴가 열린 채 보인다.")


def ms_empty():
    em = empty_("아직 장이 없어요", ["오른쪽 아래 +를 눌러 첫 장을 쓰세요.", "장 제목은 나중에 언제든 수정할 수 있어요."])
    b = wrap(tbar("원고", lead="menu", save="저장됨") + f'<div style="position:absolute;left:0;right:0;top:114px">{em}</div>'
             + pill("새 장", "pr", icon="plus", cls="vc-2-fab"))
    return fig(b, label="⑤ 빈 상태 — 장이 없는 원고",
               sub="앱 EmptyState = 제목 + 안내 글(그림 없음, Components.kt 297 · Manuscript.kt 111). 안내 글 두 문장을 ◆ 줄 둘로 나눴다 — 글은 한 자도 바꾸지 않음(게임 「◆ 할 일」). "
                   "제목 명조 16px · ◆ 줄 11px(t2) · 위에서 40dp. 읽기 전용이면 앱처럼 「이 프로젝트는 읽기 전용이에요.」 한 줄. 빈 장 편집기(「첫 블록을 써 보세요」)도 같은 꼴.")


def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = wrap(ed_head(save="저장 중") + body_blocks(CB + 44, sel="b5")
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt))
    return fig(b, dark=False,
               label="⑥ 밝게 — 블록 메뉴 「수정」 뒤(수정 중)",
               sub="밝게 바탕 #F9F9F9(앱 background), 입력 묶음은 판 #FCFCFC. 고친 블록 = 앱 보라 테 1.5px(#4B3AA6), 「수정 중」 + 취소, 입력칸 포커스 보라 · 보내기 보라(앱 그대로). "
                   "장면 블록은 앱 반대 색 띠(#202020 + #FCFCFC, 띠 위 링크 #8FB2F2), 지침은 점선 #bbbbbb. 위 막대 「저장 중」. 3단 글 #6b6b6b(5.2:1).")


def ed_wide():
    ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="vc-2-ed">' + ed_head(style="top:0") + body_blocks(CB + 44, sel="b6", top=50, style="padding:0 18px 10px")
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')
    return wfig(wrap(panel("원고", cur_ch=1) + ed), h=560,
                label="⑦ 펼친 화면 — 프로젝트 패널 + 편집기(아래에 삽입 · 지침)",
                sub="앱 그대로 넓은 창은 프로젝트 패널 280dp가 늘 보이고 편집기가 남은 칸(장 목록 칸은 편집기 칸이 840dp 이상일 때만 — 이 너비엔 없음, Editor.kt 124). "
                    "패널 = 판 #1a1a1a(앱은 반대 색 띠 — 앱 색 바꿈). 지금 자리(「원고」 · 2장) = ▶ + 남청 세로 띠, 장 번호 = 가는 금 숫자, 마지막으로 쓴 장 = 쓰는 중 구슬(금 테 + 보라 점, 앱 그대로), 「즐겨찾기 2」의 2 = 가는 금 숫자, 작품 이름 아래 짧은 금 선(앱). "
                    "기준 블록 보라 테, 「…」 아래에 삽입 중 + 끝내기, 지침이라 왼쪽 칸은 클립.")


def ms_spec():
    pills = "".join(f'<span class="cell">{pill(n, cls="sm" + c)}<span class="cap">{cap}</span></span>'
                    for n, c, cap in (("대사", "", "기본"), ("대사", " prs", "눌림"), ("대사", " on", "고름 · 보라"), ("대사", " off", "끔 38%")))
    rows = (r_("사라진 은 식기", "리안: 자물쇠는 처음부터…", end=numc(24, "블록"), serif=True)
            + r_("사라진 은 식기", "눌림 — 면 +8%", end=numc(24, "블록"), cls="prs", serif=True)
            + r_("사라진 은 식기", "지금 — ▶ 6px + 3dp 남청 띠 + 남청 면", end=numc(24, "블록"), cls="cur", serif=True)
            + r_("사라진 은 식기", "포커스(키보드 · TalkBack) — 2dp 글 색 테", end=numc(24, "블록"), cls="fo", serif=True)
            + r_("왕비의 편지", "비어 있음", serif=True))
    bar = ('<div style="display:flex;gap:12px;align-items:center;height:38px;padding:0 8px;border:1px solid var(--v4-ln)" class="vc-2-top">'
           + save_html("저장 중") + save_html("저장됨") + save_html("저장 실패") + '<span class="vc-2-load"><i></i>불러오는 중</span></div>')
    blocks = ('<div style="display:flex;flex-direction:column;gap:6px">'
              + block(BLOCKS[2]) + block(BLOCKS[3], "on") + block(BLOCKS[4], "lift") + '</div>')
    inner = ('<div class="sl">종류 알약 — 높이 36px(46dp) · 글 11.5px(14sp) · 테 1px</div><div class="sr">' + pills + '</div>'
             + '<div class="sl">장 줄 — 56px(72dp) · 제목 13.5px(17sp) · 숫자 22px(28sp) 굵기 200 · ▶ 6×8px</div><div class="vc-2-list">' + rows + '</div>'
             + '<div class="sl">저장 상태 · 불러오는 중(앱 목록은 불러오는 동안 빈 화면, 보드만 원형 진행)</div>' + bar
             + '<div class="sl">블록 — 기본 · 고름(보라 테 1.5px) · 들림(메뉴 열림)</div>' + blocks)
    return spec(inner, "⑧ 원고 부품 상태 — 기본 · 눌림 · 고름 · 지금 · 포커스 · 끔 · 오류 · 비어 있음 · 불러오는 중",
                "보라는 고름 · 보내기 · 지금 화자, 남청은 지금 항목 · 링크, 금은 숫자에만. 오류 = 「저장 실패」 #F2B8B5.")


MS_REF = [
    ("바탕 · 본문", "먹 #111(앱) · 블록 영역 장식 없음", "—(앱 그대로)", "본문 · 위 막대 · 입력 묶음 자리 · 높이(Editor.kt 124 · 468 · 579)"),
    ("위 막대", "2단 머리: 작은 「원고」 위 · 장 제목 15px 아래 + 저장 상태", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "← · 장 제목 · 「원고」 · 저장 상태(Editor.kt 579–640). 순서는 앱과 반대(앱은 제목이 위)"),
    ("장 목록", "짙은 반투명 행 56px + 1px 테 · 「블록 N」 → 큰 가는 숫자 · 메뉴 대상 = ▶ + 남청 띠", "의뢰 목록 ▶ + 남청 띠 · 짙은 행(설정 · 대화 선택지 · 의뢰 상세) — 3 · 큰 가는 숫자 — 7", "제목 · 「블록 N · 마지막 줄」 · 비어 있음 · ⋮ · FAB 「새 장」(Manuscript.kt 198–246)"),
    ("⋮ · 블록 · 화자 메뉴", "판 #1a1a1a + 1px 테, 줄 38px, 삭제만 붉은 글, 펴짐 150ms", "짙은 판 + 1px 테 — 3", "같은 항목 · 순서 · 끔 조건(Manuscript.kt 241–245 · Editor.kt 642 · Pickers.kt 55)"),
    ("문서 연결 시트", "2단 머리(띠 없음) · 찾기 칸 · 묶음 이름 · 행 46px · 장 줄 숫자", "2단 머리 — 5", "글 · 찾기 · 묶음 · 줄(Pickers.kt 153–220)"),
    ("삭제 확인 · 알림", "붓질 띠 제목(이 변형의 유일한 띠) · 취소 / 삭제 오른쪽 아래 · 괘선 사이 알림 + 되돌리기", "붓질 띠: 확인 창 · 도움말 · 레이더 · 모티브 · 의뢰 상세 — 5 / 괘선 알림 — 4", "「블록을 삭제할까요?」(Editor.kt 538) · 「블록을 삭제했어요」 되돌리기(Editor.kt 368)"),
    ("빈 상태", "명조 제목 + ◆ 줄(앱 문장을 나눔), 그림 없음", "◆ 글머리: 조사 · 일정 · 확률 · 의뢰 할 일 — 4", "제목 · 글(Manuscript.kt 111–116)"),
    ("고름 · 보내기 · 화자 · 링크", "앱 색 그대로: 보라 #C4B8F4 / #4B3AA6, 링크 남청 #8FB2F2 / #3A4A8C", "—", "Composer.kt 147 · 304 · Blocks.kt 205–215"),
    ("장면 블록", "앱 반대 색 띠 그대로(#EEEEEE + #111 / #202020 + #FCFCFC)", "—", "sceneBlock = inverse(lilac-raven.theme.json)"),
    ("펼친 화면", "패널 = 판 · 지금 자리 ▶ + 남청 띠 · 장 번호 · 즐겨찾기 수 = 가는 금 숫자", "지금 항목 남청 — 4 · 큰 가는 숫자 — 7", "패널 구성 · 쓰는 중 구슬 · 짧은 금 선(ProjectPanel.kt 100–215). 패널 색만 반대 색 띠 → 판"),
]
MS_SPEC = [
    ("위 막대", "64dp(50px) · 위 줄 9px(11sp) 명조 #8c8c94 · 제목 15px(19sp)", "먹 #111 · 아이콘 #b4b4b4", "저장 순간 물결(앱 효과 그대로)"),
    ("장 줄", "최소 72dp(56px) · 테 1dp · 왼쪽 여백 28dp(▶ 자리) · 제목 17sp · 둘째 줄 14sp 2줄 · 숫자 28sp 굵기 200", "행 rgba(255,255,255,.04) + 1dp rgba(255,255,255,.12) / 밝게 #FFF + rgba(0,0,0,.12)", "눌림 면 +8% · 지금 = 면 #283152 / #ECEEF7 + 3dp 띠 #8FB2F2 / #3A4A8C + ▶ 8×10dp · 띠 옮김 300ms cubic-bezier(.05,.7,.1,1) · 줄 놓임 200ms 같은 이징 · 30ms 간격 · 최대 6"),
    ("메뉴", "폭 248dp · 줄 48dp(38px) · 글 14sp · 아이콘 20dp", "판 #1a1a1a + 1dp rgba(255,255,255,.26) · 그림자 0 18 38 / 50%", "펴짐 150ms 표준 cubic-bezier(.2,0,0,1) scaleY .88→1 · 끔 38%"),
    ("시트", "손잡이 40×4dp · 2단 머리 11sp / 21sp · 줄 58dp(46px)", "판 #1a1a1a · 위 테 1dp", "오름 450ms 강조 감속 / 내림 300ms 강조 가속 cubic-bezier(.3,0,.8,.15) · 깔림 200ms"),
    ("확인 창", "좌우 여백 25dp · 제목 19sp 붓질 띠 · 글 14sp · 알약 48dp", "판 + 붓질 띠 #3A4A8C→#283152", "들어옴 300ms(투명도 + .94→1) 강조 감속 / 나감 150ms 강조 가속"),
    ("알림", "알약 48dp · 글 14.5sp", "괘선 rgba(255,255,255,.26) + 마름모", "올라옴 200ms + 괘선 펴짐 300ms 표준"),
    ("종류 알약 · 입력칸", "46dp · 글 14sp · 뾰족한 끝 14dp", "고름 · 포커스 = 보라 테", "칸 줄어듦 240ms(앱 값)"),
    ("동작 줄이기", "—", "—", "모든 이동 · 펴짐 → 투명도 150ms 또는 즉시(body.rm · prefers-reduced-motion)"),
]
MS_REVIEW = [
    ("사용성", "누르는 크기", "알약 · 아이콘 단추 · ⋮ · 보내기 38px 이상, 장 줄 56px, 메뉴 줄 38px", "스크립트 측정"),
    ("사용성", "글 크기 · 대비", "본문 11px 이상 · 보조 9px 이상 · 제목 15px 이상. 먹 위 보조 #b4b4b4 9.1:1 · 3단 5.7:1 · 밝게 3단 #6b6b6b 5.2:1", "WCAG AA"),
    ("사용성", "흐름 · 위험 단추", "앱 그대로. 삭제는 메뉴 맨 아래 · 확인 창 오른쪽 아래", "「블록 N」 자리만 옮김"),
    ("사용성", "동작 줄이기", "줄 놓임 · 시트 · 메뉴 · 창 = 투명도 150ms, 띠 옮김 · 괘선 = 즉시", ""),
    ("난잡함", "장식 종류(폰 하나)", "많아야 3: 2단 머리 · 육각 알약 · (목록) 큰 숫자 · (창) 붓질 띠", "본문 블록 영역 장식 0"),
    ("난잡함", "강조색 자리(폰 하나)", "금 0–4(장 목록 숫자 4) · 남청 0–2(지금 줄 · 링크 3은 앱 글자색) · 보라 1–3(고른 종류 · 화자 고리 · 보내기)", ""),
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
    return f'<svg class="vc-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}</svg>'


def note(cid, x, y, w, h, kind, text, foot="", seed=1, cls=""):
    tc = torn_clip(14, 1.8, seed, "all")
    return (f'<div class="vc-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{kind}" data-t="{text.split(" — ")[0]}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="vc-2-n" style="clip-path:{tc}"><span class="k">{kind}</span>{text}'
            f'{f"<span class=ft>{foot}</span>" if foot else ""}</div><span class="sel"></span></div>')


def photo(cid, x, y, w, kind, name, role, cls=""):
    h = int(w * .75) + 8 + 18
    return (f'<div class="vc-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{role}" data-t="{name}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="vc-2-p">{art(kind, w - 8, int(w * .75))}<span class="cp">{name}<i>{role}</i></span></div><span class="sel"></span></div>')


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


def canvas(pending=None, on=None, miss=None, stale=False):
    st = pill("없는 문서 1 · 정리", cls="sm vc-2-stale") if stale else ""
    return ('<div class="vc-2-cv">' + links_svg(list(B.SEGS), pending) + cards_html(on, miss)
            + pill("맞추기", icon="vc2_fit", cls="sm vc-2-fit") + st + '</div>')


def board_top(list_on=False, style=""):
    return tbar("추리 보드", lead="menu", save="저장됨", right=(("nodes" if list_on else "list"),), style=style)


def acts(title="실버리움", sub="용어", memo=False):
    cells = [("편집" if memo else "열기", "pen" if memo else "vc2_open", "", "open"), ("연결", "vc2_link", "pr", "link"),
             ("각주 달기", "vc2_sup", "", "fn"), ("분기 추가", "vc2_branch", "", "br"), ("삭제", "vc2_trash", "", "del")]
    c = "".join(f'<span class="vc-2-ac{(" " + k) if k else ""}" data-b="{a}">{ic(i, 16, 1.5)}<span>{n}</span></span>' for n, i, k, a in cells)
    return f'<div class="v4-pn vc-2-acts"><div class="hd"><span class="tt">{title}</span><i>{sub}</i></div><div class="rw">{c}</div></div>'


def rel_sheet(a="실버리움", b="리안", hidden=False):
    chips = "".join(pill(s, cls="sm", attrs=f'data-rel="{s}"') for s in ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"])
    return (f'<div class="v4-pn v4-sheet vc-2-sheet vc-2-rels"{" hidden" if hidden else ""}><span class="hdl"></span>' + sheet_head("추리 보드", "관계 연결")
            + f'<div class="vc-2-pair">{a}<i>→</i>{b}</div>'
            + f'<div class="vc-2-q">{a}에게 {b}은…\n위키 문서의 「관계」에도 같이 저장돼요.</div>'
            + '<div class="v4-in" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="ph0" data-v>예: 스승</span></div>'
            + f'<div class="vc-2-chips">{chips}</div>'
            + f'<div class="vc-2-ft"><span class="vc-2-tb" data-b="bare">이름 없이 연결</span>{pill("저장", "pr", attrs="data-b=save")}</div></div>')


def board_live():
    body = wrap(board_top() + canvas(pending=B.PENDING)
                + pill("노드 추가", "pr", icon="plus", cls="vc-2-fab vc-2-addb")
                + acts().replace('class="v4-pn vc-2-acts"', 'hidden class="v4-pn vc-2-acts"', 1)
                + toast("「실버리움」과 연결할 노드를 누르세요", action="취소", cls="vc-2-hint").replace('class="v4-toast', 'hidden class="v4-toast', 1)
                + '<div class="v4-dim vc-2-dimin" hidden></div>' + rel_sheet(hidden=True))
    return fig(body, cls="vc-2-blive",
               label="① 기본 — 고르기 · 연결 · 관계 연결 시트 (눌러 보기)",
               sub="판 = 앱 surface #191919. 단서판 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 이 화면에만. 「실버리움」을 누르면 2px 들리며 앱 보라 테 1.5px, 아래 판 막대(열기 · 연결(주) · 각주 달기 · 분기 추가 · 삭제, 칸 46px) → 「연결」 → 위 괘선 사이 안내(마름모만 보라 = 앱 보라 테 자리) + 취소 → "
                   "「리안」을 누르면 점선이 0.45초에 그어지고 「관계 연결」 시트가 450ms에 올라온다(2단 머리 「추리 보드 / 관계 연결」). 칩 → 이름 칸(포커스 보라), 「저장」 · 「이름 없이 연결」 → 선 위 이름. "
                   "메모를 누르면 첫 칸이 「편집」(앱 NodesScreen.kt 421). 앱은 선이 그어질 때 은 줄 순간(900ms)이 그대로 나온다.")


def board_menu():
    body = wrap(board_top() + canvas(on="c4") + acts("자물쇠는 처음부터 잠겨 있었다.", "메모", memo=True))
    return fig(body, label="② 메뉴 자리 — 고른 노드 아래 막대(메모를 고름)",
               sub="앱 추리 보드에는 드롭다운 메뉴가 없다(조사 노트 보드에만 ⋮ 「이름 변경」, NodesScreen.kt 441–450). 노드의 할 일 메뉴는 이 아래 막대다. "
                   "메모를 고르면 첫 칸이 「열기」 대신 「편집」, 고른 노드 = 보라 테 + 2px 들림, 노드를 고르는 동안 떠 있는 「노드 추가」는 막대에 자리를 내준다(앱 그대로). "
                   "막대 = 판 #1a1a1a + 1px 테, 머리 명조 13px + 종류 9.5px, 칸 46px(56dp) · 주 칸 「연결」 = 아이보리 면.")


def add_sheet(hidden=False):
    rows_ = (r_("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 7)", icon="vc2_file", cls="tap", attrs='data-s="docs"', two=True)
             + r_("메모", "자유롭게 적는 글 상자", icon="vc2_note", cls="tap")
             + r_("분기", "이야기가 갈라지는 자리", icon="vc2_branch", cls="tap"))
    return (f'<div class="v4-pn v4-sheet vc-2-sheet vc-2-adds"{" hidden" if hidden else ""}><span class="hdl"></span>{sheet_head("추리 보드", "노드 추가")}'
            f'<div class="vc-2-rows" style="margin-top:10px">{rows_}</div></div>')


def pick_sheet(hidden=True):
    def pr(t, s, icon, on=False):
        ck = f'<span class="vc-2-ck{" on" if on else ""}">{ic("vc2_check", 13, 2.2) if on else ""}</span>'
        return (f'<div class="vc-2-r tap{" on" if on else ""}" data-ck>{ck}<span class="ico">{ic(icon, 17, 1.5)}</span>'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span></div>')
    lst = ('<div class="vc-2-gl">원고</div>' + pr("2장 · 연회 다음 날", "장", "vc2_hist")
           + '<div class="vc-2-gl">인물</div>' + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person") + pr("왕비 엘리너", "연회를 연 왕비.", "person")
           + '<div class="vc-2-gl">장소</div>' + pr("동쪽 회랑", "식기장으로 이어지는 복도.", "place"))
    return ('<div class="v4-pn v4-sheet vc-2-sheet vc-2-picks" style="top:96px"' + (" hidden" if hidden else "") + '>'
            '<span class="hdl"></span><div style="display:flex;align-items:center"><div style="flex:1">' + sheet_head("추리 보드", "문서 노드") + '</div>'
            + '<span class="vc-2-tb" data-all>전체 선택</span></div>'
            + f'<div class="v4-in vc-2-find" style="margin-top:8px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
            + f'<div class="vc-2-rows flat vc-2-pick">{lst}</div>'
            + '<div style="position:absolute;left:16px;right:16px;bottom:14px;display:flex;justify-content:flex-end;gap:8px">'
            + pill("취소", attrs="data-b=x") + pill('<span data-addl>추가</span>', "pr", attrs="data-b=add") + '</div></div>')


def board_sheet():
    body = wrap(board_top() + canvas() + '<div class="v4-dim vc-2-dimmv"></div>'
                + add_sheet().replace('vc-2-adds"', 'vc-2-adds vc-2-upmv"', 1) + pick_sheet())
    return fig(body, cls="mv vc-2-bsheet",
               label="③ 시트 — 노드 추가 → 문서 노드 고르기 (눌러 보기)",
               sub="「노드 추가」 시트(2단 머리 · 행 셋, 글은 앱 그대로 Dialogs.kt 199–220) → 「문서 노드」를 누르면 큰 시트로 바뀐다: 「전체 선택」 · 「문서 이름 검색」 · 묶음 이름 · 줄 46px(앞 체크 상자 = 앱 보라, 줄 전체를 누름). "
                   "체크할 때마다 아래 「N개 추가」의 수가 위로 미끄러져 바뀐다(vc.count 200ms, 새 효과 — 값이 바뀌는 순간만). 아무것도 안 고르면 「추가」(앱 그대로 · 끔). 오름 450ms. " + replay())


def board_confirm():
    d = dlg("「식기장」 노드를 제거할까요?", "추리 보드에서만 제거돼요. 문서와 위키 관계는 그대로 남고, 다시 추가하면 관계 선도 돌아와요.", ok="제거")
    d = d.replace('class="v4-pn v4-dlg vc-2-dlg"', 'class="v4-pn v4-dlg vc-2-dlg op"', 1)
    body = wrap(board_top() + canvas(on="c3") + '<div class="v4-dim"></div>' + d)
    return fig(body, label="④ 확인 창 — 「삭제」 → 문서 노드 제거",
               sub="문서 노드는 「제거」, 메모 · 분기는 「이 메모를 삭제할까요?」 + 「삭제」, 지워진 문서는 「삭제」(앱 NodesScreen.kt 617–637 — 글은 그대로). "
                   "붓질 띠 제목(남청, 이 변형의 유일한 띠 자리) · 글 11px · 취소 / 제거(붉은 글, 오른쪽 아래 — 앱 TextButton 자리). 들어옴 300ms · 나감 150ms.")


def board_empty():
    em = empty_("빈 추리 보드예요", ["문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요.", "빈 곳을 길게 누르면 메모를 붙일 수 있어요."],
                action=pill("문서로 시작", "pr"))
    body = wrap(board_top() + f'<div class="vc-2-cv"><div style="position:absolute;left:0;right:0;top:120px">{em}</div></div>'
                + pill("노드 추가", "pr", icon="plus", cls="vc-2-fab"))
    return fig(body, label="⑤ 빈 상태 — 문서는 있고 노드는 없음",
               sub="앱 EmptyHint(NodesScreen.kt 689–716): 제목 「빈 추리 보드예요」 + 글 + 「문서로 시작」. 글 두 문장을 ◆ 줄 둘로(글 그대로). 문서가 없으면 「위키로 가기」(테 단추), 읽기 전용이면 글만. "
                   "판 바탕 그대로, 그림 · 점선 없음. 「문서로 시작」은 주 단추 아이보리 알약.")


def board_light():
    body = wrap(board_top() + canvas(miss="c3", stale=True) + pill("노드 추가", "pr", icon="plus", cls="vc-2-fab"))
    return fig(body, dark=False, label="⑥ 밝게 — 없는 문서 1 · 정리",
               sub="판 #F0F0F0(앱 surfaceContainer) 위 노드 종이는 흰 면 #FCFCFC. 위 왼쪽 「없는 문서 1 · 정리」 · 오른쪽 「맞추기」(앱 NodesScreen.kt 524 · 535). "
                   "지워진 문서 노드(식기장) = 끔: 55% + 점선 테 + 그림 25%. 「정리」 → 「없는 문서 1개를 정리할까요?」 확인 창(④와 같은 꼴). 주 단추는 밝게에서 먹 알약 + 아이보리 글.")


def board_wide():
    side = ('<div class="vc-2-side" style="width:229px">' + sheet_head("용어 · 위키 문서", "실버리움")
            + '<div class="acol">' + pill("열기", icon="vc2_open", cls="wd") + pill("연결", "pr", icon="vc2_link", cls="wd") + pill("각주 달기", icon="vc2_sup", cls="wd")
            + pill("분기 추가", icon="vc2_branch", cls="wd") + pill("삭제", icon="vc2_trash", cls="wd") + '</div>'
            + '<div class="vc-2-gl">연결 <b>1</b></div>' + r_("리안", "원인 · 인물", icon="person", cls="tap") + '</div>')
    body = wrap(panel("추리 보드") + board_top(style="top:0;left:213px")
                + '<div class="vc-2-cv" style="top:50px;left:213px;right:229px">'
                + '<div style="position:absolute;left:14px;top:34px;transform:scale(.78);transform-origin:0 0">'
                + links_svg(list(B.SEGS) + [(142, 408, 166, 408, "원인")]) + cards_html(on="c6") + '</div>'
                + pill("맞추기", icon="vc2_fit", cls="sm vc-2-fit") + pill("노드 추가", "pr", icon="plus", cls="vc-2-fab") + '</div>'
                + side)
    return wfig(body, h=520, w=750, label="⑦ 펼친 화면 — 패널 + 판 + 오른쪽 칸 · 980dp",
                sub="이 그림은 폭 980dp: 오른쪽 칸은 판 자리가 700dp 이상일 때만 생기고(NodesScreen.kt 115 WidePane · 432), 넓은 창엔 패널 280dp가 늘 붙으므로(Root.kt 287 · 377) 840dp에서는 칸 없이 아래 막대(②와 같음)다. 오른쪽 칸 폭 300dp(NodesScreen.kt 561). 패널 지금 자리 「추리 보드」 = ▶ + 남청 세로 띠. "
                    "앱 그대로 고른 노드는 오른쪽 칸에(NodesScreen.kt 840–866): 2단 머리(작은 「용어 · 위키 문서」 / 「실버리움」) · 할 일 다섯(알약 38px, 주 = 아이보리) · 「연결 N」 + 행. "
                    "「연결 1」의 1 = 가는 금 숫자. 고른 노드 보라 테.")


def board_list():
    def node(t, s, icon, i):
        return r_(t, s, icon=icon, cls="tap", attrs=f'data-i="{i}"')

    def edge(rel, tg):
        return (f'<div class="vc-2-edge"><span class="a">→</span><span class="l">{rel}</span><span class="a">→</span>'
                f'<span class="t">{tg}</span><span class="e" aria-label="관계 이름 수정">{ic("vc2_edit", 15, 1.5)}</span></div>')
    i = iter(range(20))
    lst = ('<div class="vc-2-gl">인물 <b>2</b></div>' + node("리안", "인물", "person", next(i)) + node("에드먼드 그레이", "인물", "person", next(i))
           + '<div class="vc-2-hl"></div><div class="vc-2-gl">장소 <b>1</b></div>' + node("식기장", "장소", "place", next(i)) + edge("발견", "자물쇠는 처음부터 잠겨 있었다.")
           + '<div class="vc-2-hl"></div><div class="vc-2-gl">용어 <b>1</b></div>' + node("실버리움", "용어", "term", next(i))
           + '<div class="vc-2-hl"></div><div class="vc-2-gl">사건 <b>1</b></div>' + node("은 식기 도난", "사건", "event", next(i)) + edge("용의", "에드먼드 그레이") + edge("현장", "식기장")
           + '<div class="vc-2-hl"></div><div class="vc-2-gl">메모 <b>1</b></div>' + node("자물쇠는 처음부터 잠겨 있었다.", "메모", "vc2_note", next(i)) + edge("조사", "리안"))
    body = wrap(board_top(list_on=True)
                + f'<div style="position:absolute;left:0;right:0;top:74px;bottom:0;padding:0 10px;overflow:hidden"><div class="vc-2-list sl vc-2-nl">{lst}<span class="vc-2-ind"></span></div></div>'
                + pill("노드 추가", "pr", icon="plus", cls="vc-2-fab"))
    return fig(body, cls="vc-2-blist", label="⑧ 목록으로 보기 — 묶음 숫자 · 포커스 ▶ (눌러 보기)",
               sub="위 막대 오른쪽 아이콘으로 바꿈(앱 그대로, TalkBack용 NodeList NodesScreen.kt 878–955). 묶음 머리 「인물 2」의 2 = 큰 가는 숫자 18px(앱 「$g ${list.size}」 그대로), 노드 줄 46px, "
                   "그 아래 연결 줄 「→ 관계 → 상대」 + 연필 38px(관계 이름 = 앱 링크 남청), 묶음 사이 가는 선. 앱 목록에는 고른 노드가 없어 ▶ + 남청 띠는 포커스(키보드 · TalkBack) 표시로만 — 줄을 누르면 띠가 옮겨 간다(앱은 누르면 그 노드를 엶).")


def board_spec():
    def mini(cls, label):
        return (f'<span class="cell"><span style="position:relative;display:block;width:60px;height:54px">'
                f'<span class="vc-2-c {cls}" style="left:4px;top:4px;width:52px;height:46px"><span class="vc-2-n" style="padding:6px;font-size:9px;clip-path:{torn_clip(8, 1.5, 3, "all")}">메모</span><span class="sel"></span></span>'
                f'</span><span class="cap">{label}</span></span>')
    nodes = mini("", "기본") + mini("on", "고름 · 보라 테") + mini("miss", "없는 문서 · 끔")
    cell = lambda cls, n, i, cap: f'<span class="cell" style="width:52px"><span class="vc-2-ac {cls}" style="width:52px;flex:none">{ic(i, 16, 1.5)}<span>{n}</span></span><span class="cap">{cap}</span></span>'
    cells = cell("", "열기", "vc2_open", "기본") + cell("prs", "열기", "vc2_open", "눌림") + cell("pr", "연결", "vc2_link", "주") + cell("off", "연결", "vc2_link", "끔")
    cks = ('<span class="cell"><span class="vc-2-ck"></span><span class="cap">끔</span></span>'
           f'<span class="cell"><span class="vc-2-ck on">{ic("vc2_check", 13, 2.2)}</span><span class="cap">켬 · 보라</span></span>')
    inner = ('<div class="sl">노드 — 폭 118~128px(150~160dp) · 글 11px · 종류 9px</div><div class="sr">' + nodes + '</div>'
             + '<div class="sl">아래 막대 칸 — 46px(56dp) · 글 9.5px(12sp)</div><div class="sr">' + cells + '</div>'
             + '<div class="sl">체크 상자 18px(줄 전체 46px가 누르는 자리)</div><div class="sr">' + cks + '</div>'
             + '<div class="sl">관계 칩 — 36px · 고름 = 보라 테</div><div class="sr">' + pill("스승", cls="sm") + pill("원인", cls="sm on") + pill("결과", cls="sm prs") + '</div>'
             + '<div class="sl">불러오는 중 — 앱 그대로 원형 진행(판 가운데)</div><span class="vc-2-load"><i></i>불러오는 중</span>')
    return spec(inner, "⑨ 추리 보드 부품 상태 — 기본 · 눌림 · 고름 · 끔 · 불러오는 중",
                "고르면 보라 테 120ms + 2px 들림 140ms. 판에는 늘 도는 움직임 없음(진행 원은 불러오는 동안만).")


BD_REF = [
    ("판 · 노드 · 선", "판 #191919(앱 surface) · 아이보리 찢긴 종이 / 흰 테 사진 / 양 끝 원 점선 + 관계 이름 9.5px", "단서판(3절 한 화면 부품 — 보드만)", "판 · 노드 종류 · 끌기 · 확대 · 선 누름 = 관계 이름"),
    ("고른 노드", "앱 보라 테 1.5px + 2px 들림", "—(앱 색 그대로)", "고른 노드 보라 테"),
    ("아래 막대", "판 + 칸 다섯 46px, 주 「연결」 = 아이보리 면", "짙은 판 + 1px 테 — 3 · 아이보리 주 단추 — 5", "열기(메모는 편집) · 연결 · 각주 달기 · 분기 추가 · 삭제(NodesScreen.kt 421–426)"),
    ("연결 안내", "괘선 사이 알림, 마름모 보라 + 취소", "괘선 사이 알림 — 4", "「「…」과 연결할 노드를 누르세요」 + 취소(NodesScreen.kt 721–733)"),
    ("관계 연결 · 노드 추가 · 문서 노드", "시트 = 2단 머리(띠 없음) · 칩 · 체크 = 보라 · 「N개 추가」 숫자 미끄러짐", "2단 머리 — 5 · 육각 알약 — 5", "글 · 칩 여덟 · 순서 · 체크 상자 맨 앞(Dialogs.kt 112–207)"),
    ("확인 창", "붓질 띠 제목 · 취소 / 제거 · 삭제 · 정리", "붓질 띠 — 5", "제목 · 글 · 단추 글(NodesScreen.kt 607–645)"),
    ("빈 상태", "명조 제목 + ◆ 줄 + 「문서로 시작」", "◆ 글머리 — 4", "EmptyHint 네 갈래(NodesScreen.kt 683–716)"),
    ("노드 목록", "묶음 「분류 N」 큰 숫자 · 줄 46px · 연결 줄 + 연필 · 포커스 = ▶ + 남청 띠", "의뢰 목록 ▶ + 띠 · 큰 숫자 — 7", "묶음 · 순서 · 연결 줄 · 가는 선(NodesScreen.kt 878–955)"),
    ("펼친 화면", "오른쪽 칸 = 판 · 알약 다섯 · 「연결 N」 숫자", "2단 머리 — 5", "오른쪽 칸 구성(NodesScreen.kt 840–866)"),
]
BD_SPEC = [
    ("노드", "150~160dp · 글 14sp · 종류 11sp", "아이보리 #F4F1EA(밝게 #FCFCFC) · 그림자 두 겹", "고름 보라 테 2dp 120ms + 위로 2dp 140ms · 없는 문서 55%"),
    ("선", "점선 1.4dp(2 / 3) · 끝 원 3.5dp · 이름 12sp", "rgba(238,238,238,.5) / rgba(32,32,32,.5)", "새 선 그어짐 450ms 표준(앱 은 줄 900ms 그대로)"),
    ("아래 막대", "칸 56dp(46px) · 글 12sp · 아이콘 20dp", "판 #1a1a1a + 1dp 테 · 주 칸 아이보리", "눌림 면 +8% · 끔 38%"),
    ("시트", "손잡이 40×4dp · 2단 머리 · 행 58dp · 체크 22dp", "판 · 체크 보라 #C4B8F4 / #4B3AA6", "오름 450 / 내림 300ms · 「N개 추가」 숫자 위로 미끄러짐 200ms 강조 감속(새 효과)"),
    ("확인 창", "제목 19sp 붓질 띠 · 알약 48dp", "판 + 남청 띠", "300 / 150ms"),
    ("목록 · 묶음", "묶음 숫자 23sp 굵기 200 · 노드 줄 58dp · 연결 줄 48dp", "숫자 금 · 관계 이름 남청 링크", "포커스 띠 옮김 300ms"),
    ("동작 줄이기", "—", "—", "시트 · 창 = 투명도 150ms, 선 그어짐 · 숫자 · 띠 = 즉시"),
]
BD_REVIEW = [
    ("사용성", "누르는 크기", "막대 칸 46px · 알약 36~42px · 연필 · 아이콘 38px · 체크 줄 46px(상자 18px는 줄 전체가 자리)", "스크립트 측정"),
    ("사용성", "흐름", "앱 그대로(관계 연결 = 시트 · 메모 「편집」 · 문서 고르기 검색 칸). 위험 단추 = 막대 맨 오른쪽 · 창 오른쪽 아래", ""),
    ("사용성", "대비", "판 #191919 위 #eeeeee 15.4:1 · 선 이름 #b4b4b4 8.6:1(먹 테두리 3px)", ""),
    ("난잡함", "장식 종류", "보드 화면 3: 단서판 노드 · 점선 · 육각 알약(창 열리면 + 붓질 띠)", "단서판 부품은 이 구역에만"),
    ("난잡함", "강조색 자리", "금 0–5(목록 묶음 숫자 5) · 남청 0–4(목록 관계 이름 4는 앱 링크색 · 지금 띠 1) · 보라 0–2(고른 노드 · 안내 마름모 · 체크)", ""),
]


# ═════════════════════ 위키 ═════════════════════
PAGES, CATS, CAT_NAME, CAT_IC, INFO = W.PAGES, W.CATS, W.CAT_NAME, W.CAT_IC, W.INFO


def wportrait(kind, px):
    return f'<span class="vc-2-pt">{art(kind, px, px)}</span>'


def wbadge(cat, px=25, isz=14):
    return f'<span class="vc-2-bdg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.5)}</span>'


def fav(sz=12):
    return f'<span class="vc-2-fav">{ic("vc2_starf", sz, 1.2)}</span>'


def wcard(p):
    title, cat, pic, fv, desc, aff = p
    lead = wportrait(pic, 23) if pic else wbadge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="vc-2-card" data-k="{cat}"><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav(11) if fv else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def tab(icon, label, n=None, on=False, attrs=""):
    em = f"<em>{n}</em>" if n is not None else ""
    return (f'<span class="vc-2-tab{" on" if on else ""}" {attrs}><span class="o">{ic(icon, 16, 1.5)}</span>'
            f'<span class="lb">{label}{em}</span></span>')


def wtabs(sel=None, counts=True, zero=False):
    n = {c: (0 if zero else sum(1 for p in PAGES if p[1] == c)) for c, _ in CATS}
    out = [tab("vc2_all", "전체", 0 if zero else len(PAGES), sel is None, 'data-c="all"')]
    for c, name in CATS:
        out.append(tab(CAT_IC[c], name, n[c], sel == c, f'data-c="{c}"'))
    return '<div class="vc-2-tabs">' + "".join(out) + "</div>"


def wiki_list_body(sel=None):
    cards = "".join(wcard(p) for p in PAGES if sel is None or p[1] == sel)
    label = f"새 {CAT_NAME[sel]} 문서" if sel else "새 문서"
    return wrap(tbar("위키", lead="menu", save="저장됨")
                + '<div class="vc-2-pg2">' + f'<div class="v4-in vc-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
                + wtabs(sel) + f'<div class="vc-2-grid vc-2-st">{cards}<div class="vc-2-wempty" hidden></div></div></div>'
                + pill(f'<b class="vc-2-fbl" style="font-weight:400">{label}</b>', "pr", icon="plus", cls="vc-2-fab"))


def wiki_list():
    return fig(wiki_list_body(), cls="vc-2-wlist mv",
               label="① 기본 — 위키 목록 · 분류 아이콘 탭 줄 (눌러 보기)",
               sub="찾기 칸 「이름 · 본문 검색」 → 분류 칩 줄을 아이콘 탭 줄로: 원 32px 아이콘 + 짧은 글 「인물 4」(탭 전체 44×52px), 지금 = 1px 고리(글 색 — 금 아님, 이 모듈에서 정함) + 글 굵게, 가로 넘김(앱 LazyRow). "
                   "카드 두 칸 격자는 앱 그대로(폭 ÷ 168dp), 겉만 짙은 반투명 + 1px 테. 탭을 누르면 고리가 옮겨 가고(300ms) 그 분류만 남으며 단추가 「새 인물 문서」로, 고른 탭을 다시 누르면 전체(앱 그대로). "
                   "「국가 0」 → 빈 상태 「아직 국가 문서가 없어요」 + ◆ 줄. 즐겨찾기 ★ = 앱 금. 카드가 차례로 놓인다(vc.rows). " + replay())


def doc_top(save="저장됨", locked=True, hook=False, style=""):
    more = ("v4_more", False, 'data-w="menu"') if hook else "v4_more"
    return tbar("에드먼드 그레이", small="위키 · 인물", lead="back", save=save,
                right=(("vc2_starf", True), ("lock" if locked else "unlock"), more), style=style)


def whead():
    return ('<div class="vc-2-head">' + wportrait("butler", 55)
            + '<div class="col"><h3>에드먼드 그레이' + fav(14) + '</h3>'
            + '<div class="vc-2-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="vc-2-aff">{ic("shield", 14, 1.5)}소속 <span class="vc-2-lk" style="font-weight:600">궁전 시종단</span></div>'
            + '<div class="vc-2-tags"><span class="vc-2-tag">#집사</span><span class="vc-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = (f'<div class="vc-2-ibh"><span class="bx">{ic("person", 15, 1.5)}</span>'
             '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r{" lkr" if lk else ""}"><i>{k}</i>'
                + (f'<span class="vc-2-lk" style="font-weight:600">{v}</span>' if lk else v) + '</div>' for k, v, lk in rows)
    return f'<div class="vc-2-ib">{h}{r}</div>'


def section(no, title):
    return (f'<div class="vc-2-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fo">{ic("vc2_fold", 16, 1.5)}</span></div>')


P1 = ('서른 해째 <span class="vc-2-lk">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="vc-2-fn">[1]</span>')


def wmenu():
    return ('<div class="v4-pn vc-2-menu vc-2-wm" style="right:6px;top:70px;width:184px" hidden>'
            + mi("추리 보드에서 보기", "nodes") + mi("프로필 변경", "vc2_acct") + mi("분류 변경", "vc2_cat")
            + mi("보관", "vc2_box") + "<hr>" + mi("삭제", "vc2_trash", "dg") + '</div>')


def doc_view():
    body = ('<div class="vc-2-dc">' + whead() + infobox() + section(1, "개요") + f'<p class="vc-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="vc-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')
    b = wrap(doc_top(hook=True) + body + wmenu())
    return fig(b, cls="vc-2-wdoc",
               label="② 메뉴 — 인물 문서(잠김) · ⋮ (눌러 보기)",
               sub="위 막대 ← · 「위키 · 인물」 / 제목 · 저장됨 · ★(앱 금) · 자물쇠 · ⋮(앱 그대로, 제목은 300px에서 잘림 — 바로 아래 머리에 다시 나옴). 본문은 먹 그대로, 장식 없음. "
                   "머리(초상 55px(72dp) · 제목 21px · ★ · 한 줄 설명 · 소속 38px · #태그) → 인포박스(위 2dp 금 선 = 앱 markLine 그대로 · 폰은 머리 띠 없음) → 섹션 · 문단 12px. "
                   "⋮ → 메뉴(줄 38px): 추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 괘선 · 삭제(붉은 글, PageDetailScreen.kt 395–440).")


def new_doc_sheet():
    tabs = "".join(tab(CAT_IC[c], name, on=(c == "person"), attrs=f'data-k="{c}"') for c, name in CATS)
    return ('<div class="v4-pn v4-sheet vc-2-sheet vc-2-nds vc-2-upmv">'
            '<span class="hdl"></span>' + sheet_head("위키", "새 문서")
            + f'<div class="vc-2-tabs eq" style="margin-top:10px">{tabs}</div>'
            + '<div class="v4-in on" style="margin-top:16px"><span class="lb">이름</span><span class="vc-2-cur" style="margin:0 1px 0 0"></span><span class="ph0" data-nm>인물 이름</span></div>'
            + '<div class="v4-in"><span class="lb">한 줄 설명 (선택)</span><span class="ph0" data-sub>예: 견습 항해사</span></div>'
            + f'<div class="vc-2-af" data-af><span class="c"><small data-afl>소속 (선택)</small><span>없음</span></span>{ic("vc2_drop", 18, 1.5)}</div>'
            + '<div class="vc-2-q" data-fnote hidden>비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div>'
            + '<div class="vc-2-btns">' + pill("취소") + pill("만들기", "pr", cls="off") + '</div></div>')


def wiki_sheet():
    b = wrap(wiki_list_body() + '<div class="v4-dim vc-2-dimmv"></div>' + new_doc_sheet())
    return fig(b, cls="mv vc-2-wsheet",
               label="③ 시트 — 「새 문서」 (분류 탭 눌러 보기)",
               sub="FAB → 새 문서 시트(core/ui NewDocSheet.kt 255–330): 2단 머리 「위키 / 새 문서」(띠 없음) → 분류 고르기(앱 KindCapsule 여섯 칸)를 같은 아이콘 탭 줄로(균등 폭 45px · 지금 = 고리) → 이름(포커스 = 앱 보라 테) · 한 줄 설명 (선택) · 소속 (선택) → 취소 / 만들기(이름이 비면 끔 38%). "
                   "탭을 누르면 자리 글이 「국가 이름」 · 「예: 등대로 이어진 북쪽 섬나라」로, 국가 · 장소 · 용어는 소속 칸이 빠지고 세력은 「속한 국가 (선택)」 + 안내 한 줄(앱 그대로). 사건은 앱에서 때 · 상위 사건 칸이 붙는다(이 시안은 생략). 오름 450ms. " + replay())


def wiki_confirm():
    d = dlg("「에드먼드 그레이」를 삭제할까요?",
            "삭제하면 되돌릴 수 없어요. 다른 문서의 관계와 소속에서도 빠져요. 목록에서 치워 두기만 하려면 「보관」을 쓰세요.")
    d = d.replace('class="v4-pn v4-dlg vc-2-dlg"', 'class="v4-pn v4-dlg vc-2-dlg op"', 1)
    body = ('<div class="vc-2-dc">' + whead() + infobox() + section(1, "개요") + f'<p class="vc-2-pp2">{P1}</p></div>')
    b = wrap(doc_top() + body + '<div class="v4-dim"></div>' + d)
    return fig(b, label="④ 확인 창 — ⋮ 「삭제」",
               sub="앱 글 그대로(PageDetailScreen.kt 723–735): 제목 「「에드먼드 그레이」를 삭제할까요?」 · 「보관」을 권하는 글 · 취소 / 삭제(붉은 글, 오른쪽 아래). "
                   "제목만 남청 붓질 띠(두 줄이면 줄마다 — 이 너비에서 두 줄). 들어옴 300ms 강조 감속 · 나감 150ms.")


def wiki_empty():
    em = empty_("아직 위키 문서가 없어요", ["오른쪽 아래 + 를 눌러 첫 문서를 만들어 보세요.", "인물 · 국가 · 세력 · 장소 · 용어 · 사건으로 나눠 정리할 수 있어요."])
    b = wrap(tbar("위키", lead="menu", save="저장됨")
             + '<div class="vc-2-pg2">' + f'<div class="v4-in vc-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             + wtabs(zero=True) + f'<div style="padding-top:26px">{em}</div></div>'
             + pill("새 문서", "pr", icon="plus", cls="vc-2-fab"))
    return fig(b, label="⑤ 빈 상태 — 문서가 없는 위키",
               sub="찾기 칸 · 탭 줄(「전체 0」 …)은 앱처럼 그대로 보이고 격자 자리에 EmptyState(WikiListScreen.kt 152–158): 명조 제목 + 앱 글 두 문장을 ◆ 줄로. 그림 없음. "
                   "검색 결과가 없으면 「「유리등」에 맞는 문서가 없어요」 + 「다른 단어로 검색해 보세요. …」, 분류만 비면 「아직 국가 문서가 없어요」(①에서 눌러 보기).")


def doc_bottom_body():
    return ('<div class="vc-2-dc" style="padding-top:4px">'
            + '<div class="vc-2-h">각주</div><div class="vc-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="vc-2-h">관계</div>'
            + '<div class="vc-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="vc-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="vc-2-h s">이 문서를 가리키는 관계</div>'
            + '<div class="vc-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="vc-2-h">연루된 사건</div>'
            + '<div class="vc-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '<div class="vc-2-ev"><span class="t">연회 전날 밤</span><span class="n">식기 목록 서명</span></div>'
            + '</div>')


def wiki_light():
    return fig(wrap(doc_top() + doc_bottom_body()), dark=False,
               label="⑥ 밝게 — 같은 문서 아래쪽(각주 · 관계 · 연루된 사건)",
               sub="밝게 바탕 #F9F9F9. 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 PageParts.kt 445 · 513 · 540 · EventParts.kt 104). 줄 38px 이상, 누르면 그 문서. "
                   "각주 번호 · 관계 이름 = 앱 링크 남청 #3A4A8C, 사건 때 = 앱 금 글씨 #76685A 굵게(5.4:1, 앱 그대로). 본문 영역은 괘선 말고 장식 없음.")


def wiki_wide():
    rows = ('<div class="vc-2-h">관계</div>'
            '<div class="vc-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="vc-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="vc-2-h">연루된 사건</div>'
            '<div class="vc-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="vc-2-wl">' + whead() + section(1, "개요") + f'<p class="vc-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<div class="vc-2-h">각주</div><div class="vc-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="vc-2-wr">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    top = doc_top(style="top:0;left:213px")
    return wfig(wrap(panel("위키", cur_doc="에드먼드 그레이") + top + left + right), h=480, w=700,
                label="⑦ 펼친 화면 — 패널 + 문서 두 칸(본문 · 인포박스와 관계) · 920dp",
                sub="이 그림은 폭 920dp(원고 ⑦은 840dp): 패널 280dp가 늘 보이므로 문서 칸이 600dp를 넘어야 앱이 두 칸으로 나눈다(PageDetailScreen.kt 123 TwoPaneMin · Root.kt 287 · 377 — 840dp에서는 한 칸). 앱 그대로 두 칸: 왼쪽 머리 · 본문 · 각주, 오른쪽(min(40%, 320dp)) 인포박스 · 관계 · 연루된 사건. 인포박스는 여기서만 머리가 붙는다 — 탐정 테마는 infoboxHeader = surface라 앱 그대로 markContainer 면(#262319) + 금 분류 글 「인물」 + 금 테 배지, 위 2dp 금 선. "
                    "패널: 「위키」와 지금 문서 「에드먼드 그레이」(최근 위키 문서) = ▶ + 남청 세로 띠.")


def wiki_spec():
    tabs = (f'<span class="cell">{tab("person", "인물", 4)}<span class="cap">기본</span></span>'
            f'<span class="cell">{tab("person", "인물", 4).replace("vc-2-tab", "vc-2-tab prs", 1)}<span class="cap">눌림</span></span>'
            f'<span class="cell">{tab("person", "인물", 4, on=True)}<span class="cap">지금 · 고리</span></span>')
    cards = (f'<span class="cell" style="width:132px">{wcard(PAGES[2])}<span class="cap">카드 기본</span></span>'
             f'<span class="cell" style="width:132px">{wcard(PAGES[0]).replace("vc-2-card", "vc-2-card prs", 1)}<span class="cap">눌림 · ★ 앱 금</span></span>')
    finds = (f'<div class="v4-in vc-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             f'<div class="v4-in vc-2-find on" style="margin-top:8px">{ic("search", 15, 1.5)}<span>실버<span class="vc-2-cur"></span></span></div>'
             '<div class="v4-in err" style="margin-top:13px"><span class="lb">관계 이름</span>— 오류 테(앱 error)</div>')
    noresult = empty_("「유리등」에 맞는 문서가 없어요", ["다른 단어로 검색해 보세요.", "제목 · 한 줄 설명 · 본문을 함께 검색해요."])
    inner = ('<div class="sl">아이콘 탭 — 44×52px(56×66dp) · 원 32px · 글 9.5px(12sp) · 고리 1px</div><div class="sr">' + tabs + '</div>'
             + '<div class="sl">카드 — 최소 118px · 제목 13.5px · 설명 11px 두 줄 · 소속 9.5px</div><div class="sr" style="align-items:flex-start">' + cards + '</div>'
             + '<div class="sl">찾기 · 입력칸 — 기본 / 포커스(보라) / 오류</div>' + finds
             + '<div class="sl">인포박스 — 위 2dp 금 선(앱 markLine #A08F7C)</div>' + infobox(INFO[:2])
             + '<div class="sl">결과 없음</div><div style="padding:6px 0 2px">' + noresult + '</div>')
    return spec(inner, "⑧ 위키 부품 상태 — 기본 · 눌림 · 지금 · 포커스 · 오류 · 비어 있음",
                "불러오는 중: 앱 위키는 불러오기 전 빈 화면(로딩 표시 없음)이라 그리지 않음.")


WK_REF = [
    ("목록 카드", "두 칸 격자 그대로 + 짙은 반투명 1px 테 카드 118px", "짙은 행 + 1px 테 — 3", "격자(폭 ÷ 168dp) · 초상 / 분류 배지 · 분류 · 제목 · ★ · 설명 2줄 · 소속(WikiListScreen.kt 110–230)"),
    ("분류 칩", "아이콘 탭 줄: 원 32px + 「인물 4」, 지금 = 1px 고리(글 색) + 굵게, 고리 옮김 300ms", "아이콘 탭 줄, 지금 = 고리: 설정 · 의뢰 · 캐릭터 초상 줄 — 3", "「전체 N」 + 분류 N · 다시 누르면 전체 · FAB 글 바뀜(WikiListScreen.kt 101–135)"),
    ("문서 바탕 · 본문", "먹 그대로 · 장식 없음(괘선 · 표 선만)", "—", "위 막대 · 머리 · 인포박스 · 블록 · 각주 · 관계 · 사건 순서(PageParts.kt)"),
    ("인포박스", "폰: 가는 테 표 + 위 2dp 금 선 / 펼침: markContainer 머리 + 금 분류 글", "—(앱 금 그대로)", "markLine · infoboxHeader = surface 갈래(PageParts.kt 236–266)"),
    ("사건 때", "앱 금 글씨 굵게(#C2AE98 / #76685A)", "—", "EventParts.kt 119–123 · PageParts.kt 118–122"),
    ("⋮ 메뉴", "판 + 줄 38px · 삭제만 붉은 글", "짙은 판 — 3", "추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(PageDetailScreen.kt 395–440)"),
    ("새 문서 시트", "2단 머리 · 분류 = 아이콘 탭 줄(균등) · 입력칸 포커스 보라 · 취소 / 만들기", "2단 머리 — 5 · 탭 줄 — 3", "KindCapsule · 이름 · 한 줄 설명 · 소속 · 단추(NewDocSheet.kt 255–330)"),
    ("삭제 확인", "붓질 띠 제목 · 취소 / 삭제", "붓질 띠 — 5", "제목 · 글(PageDetailScreen.kt 723–735)"),
    ("빈 상태", "명조 제목 + ◆ 줄", "◆ — 4", "세 갈래 글(WikiListScreen.kt 147–163)"),
    ("펼친 화면", "패널 지금 자리 · 지금 문서 = ▶ + 남청 띠", "지금 항목 남청 — 4", "두 칸 · 오른쪽 폭(PageDetailScreen.kt) · 패널 최근 위키 문서(ProjectPanel.kt 188–196)"),
]
WK_SPEC = [
    ("아이콘 탭", "56×66dp · 원 40dp · 글 12sp · 고리 1dp", "지금 = 글 색 고리 #eeeeee / #202020 · 다른 탭 아이콘 #b4b4b4 / #646464", "고리 옮김 300ms 강조 감속 · 눌림 원 면 +8%"),
    ("카드", "최소 150dp · 안 여백 12dp · 제목 17sp · 설명 14sp · 소속 12sp", "행 rgba(255,255,255,.04) + 1dp 테", "놓임 200ms · 30ms 간격(최대 6)"),
    ("문서 머리", "초상 72dp · 제목 27sp · 설명 15sp · 소속 48dp · 태그 12sp", "★ 앱 금 · 소속 링크 남청", "—"),
    ("인포박스", "줄 40~48dp · 항목 12sp · 값 14sp · 위 금 선 2dp", "판 #1a1a1a + 1dp 테 · 금 선 #A08F7C", "—"),
    ("관계 · 사건 줄", "48dp · 이름 16sp · 때 폭 96dp", "관계 이름 남청 · 때 금", "누르면 그 문서"),
    ("시트 · 창 · 메뉴", "원고와 같음", "원고와 같음", "450/300 · 300/150 · 150ms"),
    ("동작 줄이기", "—", "—", "투명도 150ms 또는 즉시"),
]
WK_REVIEW = [
    ("사용성", "누르는 크기", "탭 44×52px · 카드 118px · 메뉴 줄 38px · 관계 줄 38px · 아이콘 단추 38px", "스크립트 측정"),
    ("사용성", "글 · 대비", "탭 글 9.5px(보조 하한 9px 위) · 먹 위 금 때 8.6:1 · 밝게 금 5.4:1", ""),
    ("사용성", "흐름", "앱 그대로(분류 칩 → 탭 줄은 겉만 — 순서 · 동작 같음)", "카드 격자 유지"),
    ("난잡함", "장식 종류", "목록 3: 2단 머리 · 탭 고리 · 육각 알약. 문서 2: 2단 머리 · 인포박스 금 선(앱)", "본문 장식 0"),
    ("난잡함", "강조색 자리", "금 1–4(★ 카드 2 · 위 막대 ★ · 인포박스 선 · 사건 때) · 남청 0–4(링크 · 관계 이름 = 앱 글자색, 지금 띠 2는 펼침만) · 보라 0–1(포커스)", ""),
]


# ═════════════════════ 눌러 보기 ═════════════════════
JS = r"""<script>(()=>{
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const CK='<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const CK2='<svg class="ic" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const reanim=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const scale=S=>S.getBoundingClientRect().width/300;
/* 지금 띠 옮기기(vc.indicator) */
const moveInd=(list,row)=>{const ind=list.querySelector(':scope>.vc-2-ind');if(!ind)return;
  if(!row){ind.classList.remove('on');return;}
  const k=list.getBoundingClientRect().width/list.offsetWidth||1, lr=list.getBoundingClientRect(), r=row.getBoundingClientRect();
  ind.style.transform='translateY('+((r.top-lr.top)/k)+'px)';ind.style.height=(r.height/k)+'px';ind.classList.add('on');};
/* 숫자 바뀜(vc.count) */
const setCount=(el,v)=>{const cur=el.querySelector('.in')||el.firstElementChild;if(cur&&cur.textContent===String(v))return;
  el.innerHTML='';if(cur){cur.className='out';cur.setAttribute('aria-hidden','true');el.appendChild(cur);setTimeout(()=>cur.remove(),220);} const n=document.createElement('span');n.className='in';n.textContent=v;el.appendChild(n);};
/* 원고 ① 종류 · 화자 메뉴 · 문서 연결 시트 */
document.querySelectorAll('.pf.vc-2-mlive .ph').forEach(ph=>{
  const cp=ph.querySelector('.vc-2-cp'), menu=ph.querySelector('.vc-2-spk'), pt=ph.querySelector('.vc-2-fd .pt'), who=ph.querySelector('.vc-2-who'),
        sh=ph.querySelector('.vc-2-docs'), dim=ph.querySelector('.v4-dim');
  let cur='리안';
  const setPh=()=>{pt.textContent=PH[cp.dataset.m](cur);};
  const closeSheet=()=>{if(sh.hidden)return;reanim(sh,'vc-2-down');sh.classList.remove('vc-2-up');setTimeout(()=>{sh.hidden=true;dim.hidden=true;sh.classList.remove('vc-2-down');},300);};
  ph.addEventListener('click',e=>{
    if(!sh.hidden){if(!e.target.closest('.vc-2-docs')||e.target.closest('[data-pick]'))closeSheet();return;}
    const m=e.target.closest('.vc-2-mode [data-m]'), w=e.target.closest('[data-who]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.vc-2-mode .v4-pill').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;setPh();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('.ck').forEach(c=>c.innerHTML='');const ck=w.querySelector('.ck');if(ck)ck.innerHTML=CK;
      const a=w.querySelector('.vc-2-av');who.innerHTML=a?a.outerHTML.replace(/ style="[^"]*"/,''):'<span class="vc-2-av">?</span>';menu.hidden=true;setPh();return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)reanim(menu,'op');return;}
    if(e.target.closest('[data-a=att]')&&cp.dataset.m==='dr'){menu.hidden=true;sh.hidden=false;dim.hidden=false;reanim(sh,'vc-2-up');reanim(dim,'vc-2-dimin');return;}
    if(!e.target.closest('.vc-2-spk')) menu.hidden=true;
  });
});
/* 원고 ② 장 목록 ⋮ + 지금 띠 */
document.querySelectorAll('.pf.vc-2-mcl .ph').forEach(ph=>{
  const S=ph.querySelector('.vc-2-v'), list=ph.querySelector('.vc-2-list'), menu=ph.querySelector('.vc-2-cm'), rows=[...ph.querySelectorAll('.vc-2-ch')];
  let openRow=null;
  const close=()=>{menu.hidden=true;if(openRow)openRow.classList.remove('cur');openRow=null;moveInd(list,null);};
  ph.addEventListener('click',e=>{
    const mo=e.target.closest('[data-a=more]');
    if(mo){const r=mo.closest('.vc-2-ch');
      if(openRow===r){close();return;}
      if(openRow)openRow.classList.remove('cur');openRow=r;r.classList.add('cur');moveInd(list,r);const i=+r.dataset.i;
      menu.querySelector('[data-u]').classList.toggle('off',i===0);menu.querySelector('[data-d]').classList.toggle('off',i===rows.length-1);
      menu.hidden=false;const k=scale(S),s=S.getBoundingClientRect(),rr=r.getBoundingClientRect();
      let top=(rr.bottom-s.top)/k-6; if(top+menu.offsetHeight>612){top=(rr.top-s.top)/k-menu.offsetHeight+6;menu.classList.add('upw');}else menu.classList.remove('upw');
      menu.style.top=top+'px';menu.style.right='14px';reanim(menu,'op');return;}
    close();
  });
});
/* 원고 ④ 길게 = 블록 메뉴 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.vc-2-mdm .ph').forEach(ph=>{
  const S=ph.querySelector('.vc-2-v'), bd=ph.querySelector('.vc-2-bd'), menu=ph.querySelector('.vc-2-bm'), dim=ph.querySelector('.v4-dim'),
        dlg=ph.querySelector('.vc-2-del'), tst=ph.querySelector('.v4-toast'), cp=ph.querySelector('.vc-2-cp');
  let lifted=null, gone=null, timer=null, fired=false, tt=null;
  const close=()=>{menu.hidden=true;if(lifted)lifted.classList.remove('lift');};
  const shut=()=>{dlg.classList.remove('op');reanim(dlg,'cl');setTimeout(()=>{dlg.hidden=true;dim.hidden=true;dlg.classList.remove('cl');},150);};
  const open=b=>{if(lifted)lifted.classList.remove('lift');lifted=b;b.classList.add('lift');
    ['dl','dr','sc'].forEach(t=>menu.querySelector('.to-'+t).style.display=(b.dataset.t===t)?'none':'');
    menu.hidden=false;menu.classList.remove('upw');
    const k=scale(S), s=S.getBoundingClientRect(), r=b.getBoundingClientRect(), h=menu.offsetHeight, lim=620-cp.offsetHeight-6;
    let top=(r.bottom-s.top)/k+4;
    if(top+h>lim){const up=(r.top-s.top)/k-4-h; if(up>=78){top=up;menu.classList.add('upw');} else top=Math.max(78,lim-h);}
    menu.style.top=top+'px';menu.style.left='40px';reanim(menu,'op');};
  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.vc-2-b');if(!b)return;fired=false;clearTimeout(timer);timer=setTimeout(()=>{fired=true;open(b);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>bd.addEventListener(t,()=>clearTimeout(timer)));
  document.fonts.ready.then(()=>{if(!lifted)open(bd.querySelector('[data-id=b1]'));});
  bd.addEventListener('contextmenu',e=>{const b=e.target.closest('.vc-2-b');if(b){e.preventDefault();clearTimeout(timer);fired=false;open(b);}});
  ph.addEventListener('click',e=>{
    if(fired){fired=false;return;}
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.';menu.hidden=true;dim.hidden=false;dlg.hidden=false;reanim(dim,'vc-2-dimin');reanim(dlg,'op');return;}
    if(a&&a.dataset.a==='no'){shut();close();return;}
    if(a&&a.dataset.a==='yes'){shut();close();gone=lifted;gone.classList.add('gone');tst.hidden=false;reanim(tst,'op');clearTimeout(tt);tt=setTimeout(()=>{tst.hidden=true;gone=null;},6000);return;}
    if(e.target.closest('.v4-toast .v4-pill')){if(gone)gone.classList.remove('gone');gone=null;tst.hidden=true;return;}
    if(e.target.closest('.vc-2-dlg'))return;
    close();
  });
});
/* 보드 ① 고르기 · 연결 · 관계 연결 시트 */
document.querySelectorAll('.pf.vc-2-blive .ph').forEach(ph=>{
  const acts=ph.querySelector('.vc-2-acts'), hint=ph.querySelector('.vc-2-hint'), sheet=ph.querySelector('.vc-2-rels'), dim=ph.querySelector('.v4-dim'),
        add=ph.querySelector('.vc-2-addb'), inp=ph.querySelector('[data-in]'), val=inp.querySelector('[data-v]'), lb=ph.querySelector('.vc-2-ln .new .lb');
  let sel=null, state='';
  const show=st=>{state=st;acts.hidden=st!=='picked';hint.hidden=st!=='linking';add.hidden=st==='picked'||st==='linking';dim.hidden=sheet.hidden=st!=='asking';
    if(st==='asking'){reanim(sheet,'vc-2-up');reanim(dim,'vc-2-dimin');} if(st==='linking')reanim(hint,'op');};
  const unsel=()=>{ph.querySelectorAll('.vc-2-c').forEach(c=>c.classList.remove('on'));sel=null;};
  const reset=()=>{ph.classList.remove('linked','named');val.textContent='예: 스승';val.className='ph0';inp.classList.remove('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('on'));};
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-b]'), c=e.target.closest('.vc-2-c'), r=e.target.closest('[data-rel]');
    if(r){val.textContent=r.dataset.rel;val.className='';inp.classList.add('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('on',x===r));return;}
    if(e.target.closest('.vc-2-hint .v4-pill')){show('');unsel();return;}
    if(a){const v=a.dataset.b;
      if(v==='link'&&sel&&sel.dataset.id==='c6'){unsel();show('linking');return;}
      if(v==='save'||v==='bare'){lb.textContent=(v==='save'&&val.className!=='ph0')?val.textContent:'';show('');ph.classList.add('named');unsel();return;}
      return;}
    if(state==='asking'){if(!e.target.closest('.vc-2-rels')){show('');ph.classList.remove('linked');reset();}return;}
    if(state==='linking'){if(c&&c.dataset.id==='c5'&&!ph.classList.contains('linked')){ph.classList.add('linked');c.classList.add('on');setTimeout(()=>{unsel();show('asking');},520);}return;}
    if(c){unsel();sel=c;c.classList.add('on');
      acts.querySelector('.tt').textContent=c.dataset.t;acts.querySelector('.hd i').textContent=c.dataset.kind||'';
      const f=acts.querySelector('[data-b=open]');const memo=c.dataset.kind==='메모';f.querySelector('span').textContent=memo?'편집':'열기';
      acts.querySelector('[data-b=link]').classList.toggle('off',c.dataset.id!=='c6'||ph.classList.contains('named'));
      show('picked');return;}
    if(e.target.closest('.vc-2-cv')){show('');unsel();if(ph.classList.contains('named'))reset();}
  });
});
/* 보드 ③ 노드 추가 → 문서 노드 · 숫자 미끄러짐 */
document.querySelectorAll('.pf.vc-2-bsheet .ph').forEach(ph=>{
  const adds=ph.querySelector('.vc-2-adds'), picks=ph.querySelector('.vc-2-picks'), lab=ph.querySelector('[data-addl]'), addb=ph.querySelector('[data-b=add]'), all=ph.querySelector('[data-all]');
  const rows=[...ph.querySelectorAll('[data-ck]')];
  const sync=()=>{const n=rows.filter(r=>r.classList.contains('on')).length;
    if(!n){lab.innerHTML='추가';addb.classList.add('off');}
    else{let c=lab.querySelector('.vc-2-cnt');if(!c){lab.innerHTML='<span class="vc-2-cnt"><span class="in">'+n+'</span></span>개 추가';}else setCount(c,n);addb.classList.remove('off');}
    all.textContent=n===rows.length?'선택 해제':'전체 선택';};
  const setRow=(r,on)=>{r.classList.toggle('on',on);const k=r.querySelector('.vc-2-ck');k.classList.toggle('on',on);k.innerHTML=on?CK2:'';};
  sync();
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-s=docs]')){adds.hidden=true;picks.hidden=false;reanim(picks,'vc-2-up');return;}
    const r=e.target.closest('[data-ck]'); if(r){setRow(r,!r.classList.contains('on'));sync();return;}
    if(e.target.closest('[data-all]')){const on=!rows.every(x=>x.classList.contains('on'));rows.forEach(x=>setRow(x,on));sync();return;}
    if(e.target.closest('[data-b=x]')||e.target.closest('[data-b=add]')){picks.hidden=true;adds.hidden=false;rows.forEach(x=>setRow(x,false));sync();reanim(adds,'vc-2-up');return;}
  });
  const fig=ph.closest('figure'); if(fig) fig.querySelector('.rp')?.addEventListener('click',()=>{picks.hidden=true;adds.hidden=false;rows.forEach(x=>setRow(x,false));sync();});
});
/* 보드 ⑧ 노드 목록 — 포커스 띠 */
document.querySelectorAll('.pf.vc-2-blist .ph').forEach(ph=>{
  const list=ph.querySelector('.vc-2-nl'); let cur=null;
  ph.addEventListener('click',e=>{const r=e.target.closest('.vc-2-r');if(!r)return;if(cur)cur.classList.remove('cur');cur=r;r.classList.add('cur');moveInd(list,r);});
  document.fonts.ready.then(()=>{const f=list.querySelector('.vc-2-r');if(f&&!cur){cur=f;f.classList.add('cur');moveInd(list,f);}});
});
/* 위키 ① 탭 줄 */
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.vc-2-wlist .ph').forEach(ph=>{
  let sel=null;
  const fl=ph.querySelector('.vc-2-fbl'), em=ph.querySelector('.vc-2-wempty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.vc-2-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fl.textContent=sel?('새 '+NAMES[sel]+' 문서'):'새 문서';
    em.hidden=!!n;
    if(!n) em.innerHTML='<div class="vc-2-empty"><b>아직 '+NAMES[sel]+' 문서가 없어요</b><ul class="vc-2-dia"><li>오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.</li></ul></div>';
  });
});
/* 위키 ② ⋮ 메뉴 */
document.querySelectorAll('.pf.vc-2-wdoc .ph').forEach(ph=>{
  const m=ph.querySelector('.vc-2-wm'), t=ph.querySelector('[data-w=menu]');
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-w=menu]')){m.hidden=!m.hidden;t.classList.toggle('op',!m.hidden);if(!m.hidden)reanim(m,'op');return;}
    m.hidden=true;t.classList.remove('op');
  });
});
/* 위키 ③ 새 문서 — 분류 탭 */
const SUB={person:'예: 견습 항해사',nation:'예: 등대로 이어진 북쪽 섬나라',faction:'예: 안개 속 항로를 파는 사람들',place:'예: 북해 연합의 큰 항구',term:'예: 안개 속에서 들리는 목소리',event:'예: 겨울 내내 항구가 막힘'};
const AFL={person:'소속 (선택)',faction:'속한 국가 (선택)',event:'상위 사건 (선택)'};
document.querySelectorAll('.pf.vc-2-wsheet .ph').forEach(ph=>{
  const nm=ph.querySelector('[data-nm]'), sub=ph.querySelector('[data-sub]'), af=ph.querySelector('[data-af]'), afl=ph.querySelector('[data-afl]'), fn=ph.querySelector('[data-fnote]');
  ph.addEventListener('click',e=>{
    const t=e.target.closest('.vc-2-nds [data-k]'); if(!t) return; const k=t.dataset.k;
    ph.querySelectorAll('.vc-2-nds [data-k]').forEach(x=>x.classList.toggle('on',x===t));
    nm.textContent=NAMES[k]+' 이름'; sub.textContent=SUB[k];
    af.hidden=!AFL[k]; if(AFL[k]) afl.textContent=AFL[k]; fn.hidden=k!=='faction';
  });
});
})();</script>"""


SECTIONS = [
    {"id": "vc-manuscript", "nav": "원고", "title": "원고 — 먹 바탕 그대로, 목록과 숫자로 서류철",
     "lede": "장 편집기 · 장 목록 · 메뉴 · 시트 · 확인 창 · 빈 상태 · 밝게 · 펼친 화면. 구성 · 누르는 순서 · 글은 지금 앱 그대로, 겉만 변형 C. "
             "블록이 쌓이는 본문은 앱 먹 바탕에 장식 없이 두고, 변형 C의 성격(짙은 반투명 행 · 지금 항목 ▶ + 남청 세로 띠 · 큰 가는 숫자 · ◆ 줄)은 장 목록 · 시트 목록 · 패널 · 빈 상태에만 쓴다. "
             "고름 · 보내기 · 지금 화자 = 앱 보라, 링크 = 앱 남청, 붓질 띠 = 확인 창 제목 한 곳.",
     "items": [ed_live(), ms_list(), ed_sheet(), ed_confirm(), ms_empty(), ed_light(), ed_wide(), ms_spec()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(MS_REF)
              + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(MS_SPEC)
              + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함</h3>' + review_table(MS_REVIEW)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 장 줄의 「블록 N」 숫자를 오른쪽 큰 가는 숫자로 옮겨 적었다(같은 글, 자리만). ② 폰 장 목록에는 앱에 「고른 장」이 없어 ▶ + 남청 띠를 ⋮ 메뉴가 걸린 줄 표시로만 썼다. '
                '③ 빈 상태 안내 문장을 ◆ 줄로 나눴다(글 그대로). ④ 프로젝트 패널은 앱 반대 색 띠 대신 판 #1a1a1a(앱 색 바꿈). ⑤ 2단 머리는 작은 화면 이름이 위(앱은 제목이 위).</p>'},
    {"id": "vc-board", "nav": "추리 보드", "title": "추리 보드 — 단서판은 판 위 노드와 선에만",
     "lede": "단서판 한 화면 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 이 구역의 판 위에만 쓰고, 막대 · 안내 · 시트 · 창 · 목록은 4판 공통 부품 + 변형 C 값. "
             "고른 노드 · 체크 = 앱 보라 그대로. 목록으로 보기에서 묶음 수는 큰 가는 숫자, 포커스는 ▶ + 남청 띠. 구성 · 누르는 순서는 앱 그대로(관계 연결 = 시트).",
     "items": [board_live(), board_menu(), board_sheet(), board_confirm(), board_empty(), board_light(), board_wide(), board_list(), board_spec()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(BD_REF)
              + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(BD_SPEC)
              + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함</h3>' + review_table(BD_REVIEW)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · 연결 안내는 앱의 보라 테 상자 대신 괘선 사이 알림 + 보라 마름모. 노드 목록의 ▶ + 띠는 앱에 고른 줄이 없어 포커스 표시로만. 「N개 추가」 숫자 미끄러짐은 새 효과.</p>'},
    {"id": "vc-wiki", "nav": "위키", "title": "위키 — 분류는 아이콘 탭 줄, 문서는 장식 없는 먹",
     "lede": "목록 · 문서 · 시트 · 확인 창의 구성 · 글 · 순서는 지금 앱 위키 그대로. 분류 칩 줄과 새 문서 시트의 분류 고르기를 아이콘 탭 줄(지금 = 고리)로 바꾸고, 카드 두 칸 격자는 그대로 두되 짙은 반투명 + 1px 테로. "
             "문서 본문은 먹 그대로 장식 없음. 인포박스 위 2dp 금 선 · 사건 때 금 글씨 · 즐겨찾기 별은 앱 금 그대로.",
     "items": [wiki_list(), doc_view(), wiki_sheet(), wiki_confirm(), wiki_empty(), wiki_light(), wiki_wide(), wiki_spec()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(WK_REF)
              + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(WK_SPEC)
              + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함</h3>' + review_table(WK_REVIEW)
              + '<p class="note v4-ref"><b>정해 주실 것</b> · ① 탭 줄의 「지금」 고리 색 — 변형 C 표에 없어 글 색(#eeeeee / #202020)으로 정했다(금은 숫자 · 앱 표식만이라). '
                '② 앱 링크색은 남청(link #8FB2F2 / #3A4A8C)이라 본문 링크 · 관계 이름에 남청이 나온다 — 「남청은 지금 항목에만」 규칙과 겹침(앱 색 그대로 둠). '
                '③ 새 문서 시트의 분류 고르기(앱은 긴 캡슐)도 같은 탭 줄로 했다 — 겉만 바뀜.</p>'
              + JS},   # 눌러 보기 JS는 세 구역 DOM이 다 나온 뒤(마지막 구역)
]
