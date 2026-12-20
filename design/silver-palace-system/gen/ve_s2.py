"""4판 변형 E 「화면마다 제 장면」 — 원고 · 추리 보드 · 위키. 클래스 접두사 ve-2-.

변형 E 값(3차 묶음 브리프 E 절):
- 바탕 어둡게 #111111 · 판 #1a1a1a / 밝게 #F9F9F9 · 판 #FFFFFF. 앱 상태 색 전부 그대로
  (보라 #C4B8F4 / #4B3AA6 = 보내기 · 지금 화자 · 고른 블록 · 고른 노드 · 체크 · 새 문서 시트 입력 포커스, 금 #C2AE98 / #76685A = 즐겨찾기 별 · 쓰는 중 · 인포박스 금 선 · 사건 때,
  link #8FB2F2 / #3A4A8C = 링크 · 관계 이름, 칩 고름 = 앱 subtle 라일락 테).
- 공통 문법은 넷만: 2단 머리 · 육각 알약 · 괘선 알림 · 바늘 ✕(앱에 닫기 아이콘이 있는 자리에만 — 이 구역 화면엔 없음).
  붓질 띠 · 금 테 고름 · 큰 숫자 · ◆ · ▶ 지금 띠는 이 세 화면에 쓰지 않는다(브리프 E 화면 표에 없음).
- 화면별 장면: 원고 = 대화 자막(대사는 판 없는 자막 · 이름 흰 세리프 · 가는 세로 선, 화자 고르기 = 세로 선택지 행),
  추리 보드 = 단서판(숯빛 판 #1c1c1e · 찢긴 회백 쪽지 #E9E6DF · 흰 테 사진 · 앱 선 그대로 = 관계 실선 + 화살촉 · 각주 점선, 끝에 원, 장미창 · 핀 없음),
  위키 = 기록 · 신문(문서 본문 흰 종이 #FCFCFC + 짙은 머리 띠 #283152 — 분류만, 목록은 먹), 펼친 화면 패널 = 캐릭터 레일.
- 움직임: ve.sheet 300/200 · ve.dialog 250/150 · ve.menu 150 · ve.rule 300 · ve.line 200(아래 8dp → 제자리 + 투명도)
  · ve.pin 200(위 6dp에서 내려앉음 + 그림자) · ve.dash 450 · ve.unfold 300(머리 띠 → 몸 90 늦게). 덮개 검정 .32 하나(앱은 흐림 되는 기기 — 폴드8 포함 — 에서 .32 + 뒤 흐림 16dp, 흐림 못 쓰는 기기만 .40, 밝게 · 어둡게 구분 없음 · 시안은 흐림 없이 .32), 열기 200 · 닫기 150(Backdrop.kt 59–87).
  동작 줄이기 = 즉시 또는 투명도 150.

화면 구성 · 글 · 누르는 순서는 vc_s2 · vd_s2(앱 코드와 대조해 둔 것)를 따르고, 이번에 앱 코드에서 다시 확인해 바로잡은 것:
- 원고 종류 고르기(CvSegmented, Segmented.kt 65–67) 고름 = surface 면 + hairline 테 — 보라 아님.
- 원고 화자 메뉴(Pickers.kt 50–90): 「이 장의 화자 · 최근 쓴 순」 · 「인물」 · 이름 없음 · 새 인물…, 지금 화자 = 보라 체크 + 초상 보라 바깥 고리.
- 위키 분류 칩(WikiListScreen.kt 124–137, AccentColors.kt 43–61) 고름 = subtle 라일락 1dp 테 + subtleContainer 면.
- 새 문서 분류 고르기(core/ui NewDocSheet.kt 347–390 KindCapsule) = 글만 있는 여섯 칸, 고름 = surface + outline 테.
- 프로젝트 패널(ProjectPanel.kt 100–205 · 281–330 · 335–388): 앱은 반대 색 띠 + 지금 = 보라 막대. 이 변형은 판 + 원 고리 + 남청 빛 꼬리(앱 색 바꿈).
"""
import re

from base import ic, phone, wide, IC, torn_clip
from v4_kit import art, pill, toast, ref_table
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_board as B          # 데이터만: CARDS · SEGS · PENDING (board()는 장미창을 부르므로 쓰지 않음)
import v3_wiki as W           # 데이터만: PAGES · INFO · CATS · CAT_NAME · CAT_IC

PREFIX = "ve-2-"
USES_DM = False

_I = {
    "ve2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "ve2_sync": '<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 5v4h-4M5 19v-4h4"/>',
    "ve2_err": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.3"/>',
    "ve2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "ve2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "ve2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "ve2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "ve2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "ve2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "ve2_send": '<path d="M4 12l16-7-6 16-3-7z"/><path d="M11 14l9-9"/>',
    "ve2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "ve2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "ve2_box": '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>',
    "ve2_dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="4" y="15" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/>',
    "ve2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "ve2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "ve2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    "ve2_link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "ve2_branch": '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>',
    "ve2_sup": '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>',
    "ve2_trash": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>',
    "ve2_open": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "ve2_file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "ve2_check": '<path d="M5 12l5 5 9-10"/>',
    "ve2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
    "ve2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "ve2_fold": '<path d="M6 15l6-6 6 6"/>',
    "ve2_drop": '<path d="M7 10l5 5 5-5"/>',
    "ve2_edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "ve2_acct": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18c1.4-2.2 3.3-3 5.5-3s4.1.8 5.5 3"/>',
    "ve2_more": '<circle cx="12" cy="5.5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="18.5" r="1.3"/>',
}
for _k, _v in _I.items():
    IC.setdefault(_k, _v)

# 대비(WCAG, 계산값)
# 먹 #111 위: #eeeeee 16.3:1 · #b4b4b4 9.1:1 · #8c8c94 5.7:1 · 보라 #C4B8F4 10.6:1 · link #8FB2F2 8.8:1 · 금 #C2AE98 8.6:1 · 테 #8c8c8c 5.6:1
# 판 #1a1a1a 위: #eeeeee 15.2:1 · #b4b4b4 8.5:1 · #8c8c94 5.3:1 / 숯빛 판 #1c1c1e 위 선 이름 #b4b4b4 8.3:1
# 밝게 #F9F9F9 · 판 #FFFFFF 위: #202020 16.1:1 · #646464 5.7:1 · #6b6b6b 5.2:1 · 보라 #4B3AA6 8.4:1 · link #3A4A8C 8.4:1 · 금 #76685A 5.4:1 · 테 #7a7a7a 4.3:1
# 쪽지 #E9E6DF 위 #202020 13.4:1 · #646464 4.8:1 / 종이 #FCFCFC 위 #202020 16.0:1 · #646464 5.8:1 · link #3A4A8C 8.4:1 · 금 #76685A 5.3:1
# 머리 띠 #283152 위 #EEEEEE 11.0:1 · #B9C3E0 7.6:1 / 장면 띠 #EEEEEE 위 #111 16.3:1 · 띠 위 링크 #3A4A8C 7.3:1

CSS = r"""
/* ═════ 4판 변형 E · 원고 · 추리 보드 · 위키 (ve_s2) ═════ */
.pf.v4.ve-2-pg .ph.dk{background:#111111!important}
.pf.v4.ve-2-pg .ph.lt{background:#F9F9F9!important}
.pf .v4-v.ve-2-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#8c8c94;--v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-row:#1a1a1a;--v4-in:#161616;
  --v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(255,255,255,.26);--v4-gold:#C2AE98;--v4-danger:#F2B8B5;
  --ve-ctl:#8c8c8c;--ve-ac:#C4B8F4;--ve-acon:#1E1A36;--ve-acc:#251F3D;--ve-lk:#8FB2F2;--ve-gold:#C2AE98;--ve-gline:#A08F7C;
  --ve-sub:#BDB6CF;--ve-subc:#24212E;--ve-band:#EEEEEE;--ve-bandt:#111111;--ve-bandlk:#3A4A8C;--ve-press:rgba(255,255,255,.08);
  --ve-off:#222222;--ve-out:#606060;--ve-scrim:rgba(0,0,0,.32);--ve-mc:#262319;--ve-high:#2a2a2a;
  --ve-rail:#283152;--ve-tail:rgba(40,49,82,0);--ve-ring:#8FB2F2;--ve-board:#1c1c1e;--ve-note:#E9E6DF;--ve-photo:#F5F4F0;--ve-thread:#BDB6CF;--ve-dot:rgba(255,255,255,.10)}
.pf .ph.lt .v4-v.ve-2-v,.v4-v.ve-2-v.lt{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-pn:#FFFFFF;--v4-solid:#FFFFFF;--v4-row:#FFFFFF;--v4-in:#FFFFFF;
  --v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.28);--v4-gold:#76685A;--v4-danger:#B3261E;
  --ve-ctl:#7a7a7a;--ve-ac:#4B3AA6;--ve-acon:#FCFCFC;--ve-acc:#F1EEFB;--ve-lk:#3A4A8C;--ve-gold:#76685A;
  --ve-sub:#6E6491;--ve-subc:#EFECF6;--ve-band:#202020;--ve-bandt:#FCFCFC;--ve-bandlk:#8FB2F2;--ve-press:rgba(0,0,0,.05);
  --ve-off:#f0f0f0;--ve-out:#bbbbbb;--ve-scrim:rgba(0,0,0,.32);--ve-mc:#F4F1EA;--ve-high:#ebebeb;
  --ve-rail:#ECEEF7;--ve-tail:rgba(236,238,247,0);--ve-ring:#3A4A8C;--ve-board:#DDDBD5;--ve-note:#FCFCFC;--ve-photo:#FFFFFF;--ve-thread:#6E6491;--ve-dot:rgba(0,0,0,.14)}
.ve-2-v [hidden]{display:none!important}
.ve-2-v .tap{cursor:pointer}
.ve-2-pg.mv{border:0;background:none;border-radius:0;overflow:visible}
.ve-2-pg .rp{position:static;display:inline-block;margin-top:6px}

/* ① 2단 머리 덧붙임 — 저장 상태 · 아이콘 */
.ve-2-top .sv{display:inline-flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t2);flex:none;padding:0 4px;white-space:nowrap}
.ve-2-top .sv.err{color:var(--v4-danger)}
.ve-2-top .ib{cursor:pointer}.ve-2-top .ib.gold{color:var(--ve-gold)}.ve-2-top .ib.ac{color:var(--ve-ac)}.ve-2-top .ib.op{color:var(--v4-t1)}
.ve-2-top .tt small:empty{display:none}

/* ② 육각 알약 — 눌림 · 끔 · 작은 것 · 떠 있는 것 */
.ve-2-v .v4-pill{--b:var(--ve-ctl)}
.ve-2-v .v4-pill.pr{--b:var(--v4-ivory)}
.ph.lt .ve-2-v .v4-pill.pr,.ve-2-v.lt .v4-pill.pr{--b:#202020}
.ve-2-v .v4-pill:active>span,.ve-2-v .v4-pill.prs>span{filter:brightness(1.35)}
.ph.lt .ve-2-v .v4-pill:active>span,.ph.lt .ve-2-v .v4-pill.prs>span,.ve-2-v.lt .v4-pill.prs>span{filter:brightness(.92)}
.ve-2-v .v4-pill.off{opacity:.38;pointer-events:none}
.ve-2-v .v4-pill.sm>span{height:36px;padding:0 15px;font-size:11.5px}
.ve-2-v .v4-pill.sm>span::before,.ve-2-v .v4-pill.sm>span::after{display:none}
.ve-2-v .v4-pill.sub{--b:var(--ve-sub);--f:var(--ve-subc);--t:var(--ve-sub)}
.ve-2-v .v4-pill.fo{outline:2px solid var(--v4-t1);outline-offset:2px}
.ve-2-tb{display:inline-flex;align-items:center;min-height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer}
.ve-2-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.ve-2-v .v4-pill.ve-2-fab>span{height:42px;padding:0 24px}
.ph.lt .ve-2-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}
/* 입력칸 — 포커스는 화면마다 앱 코드: NewDocSheet(accentTextFieldColors) = 보라, 그 밖 OutlinedTextField = M3 primary, SearchField · 원고 작성 칸 = 커서만. 오류 = error */
.ve-2-v .v4-in{border-color:var(--ve-ctl)}
.ve-2-v .v4-in.on{border-color:var(--ve-ac);box-shadow:inset 0 0 0 .5px var(--ve-ac)}.ve-2-v .v4-in.on .lb{color:var(--ve-ac)}
/* accentTextFieldColors가 없는 칸 = M3 기본 primary(#eeeeee / #202020) · SearchField = 커서만 */
.ve-2-v .v4-in.on.pri{border-color:var(--v4-t1);box-shadow:inset 0 0 0 .5px var(--v4-t1)}.ve-2-v .v4-in.on.pri .lb{color:var(--v4-t1)}
.ve-2-v .v4-in.err{border-color:var(--v4-danger)}.ve-2-v .v4-in.err .lb{color:var(--v4-danger)}
.ve-2-cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-2px}
.ve-2-find{gap:8px;color:var(--v4-t3)}.ve-2-find .ic{color:var(--v4-t2)}
/* ③ 괘선 알림 — 앱 스낵바 자리 */
.ve-2-v .v4-toast .rl::after{background:var(--v4-t2)}
.ve-2-v .v4-toast.ac .rl::after{background:var(--ve-ac)}

/* 판 — 메뉴 · 시트 · 창 · 덮개(앱 값) */
.ve-2-v .v4-dim{background:var(--ve-scrim)}
.ve-2-menu{position:absolute;z-index:6;width:196px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5);transform-origin:50% 0}
.ve-2-menu.upw{transform-origin:50% 100%}
.ph.lt .ve-2-menu{box-shadow:0 12px 26px rgba(0,0,0,.14)}
.ve-2-mi{display:flex;align-items:center;gap:10px;height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer;white-space:nowrap}
.ve-2-mi .ico{width:18px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.ve-2-mi .tx{flex:1}
.ve-2-mi:active,.ve-2-mi.prs{background:var(--ve-press)}
.ve-2-mi.off{opacity:.38;pointer-events:none}
.ve-2-mi.dg,.ve-2-mi.dg .ico{color:var(--v4-danger)}
.ve-2-menu hr{border:0;height:1px;background:var(--v4-ln);margin:3px 6px}
.ve-2-sheet{padding-top:8px}
.ve-2-sh{margin:0 0 4px}
.ve-2-sh small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.ve-2-sh b{display:block;font:400 17px/1.35 var(--fsr);color:var(--v4-t1)}
.ve-2-q{font-size:11px;line-height:1.55;color:var(--v4-t2);margin-top:6px;white-space:pre-line}
.ve-2-gl{font-size:9.5px;color:var(--v4-t2);margin:12px 2px 4px;letter-spacing:.02em}
.ve-2-dlg{top:50%;transform:translateY(-50%)}
.ve-2-dlg .ttl{margin:0;font:400 15px/1.45 var(--fsr);color:var(--v4-t1)}
.ve-2-dlg p.d{white-space:pre-line}
.ve-2-empty{display:flex;flex-direction:column;align-items:center;gap:8px;padding:0 26px;text-align:center}
.ve-2-empty>b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.ve-2-empty>p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.ve-2-empty>.v4-pill{margin-top:8px}
/* 줄(목록 · 시트) — 앱 ListRow: 판 없이 가는 선 사이 */
.ve-2-r{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:5px 4px 5px 6px;box-sizing:border-box;color:var(--v4-t1);font-size:11.5px;border-top:1px solid var(--v4-ln)}
.ve-2-r:first-child{border-top:0}
.ve-2-r .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.ve-2-r .tx{flex:1;min-width:0}
.ve-2-r .tx b{display:block;font-weight:400;font-size:12px;line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-r .tx i{display:block;font-style:normal;font-size:10px;line-height:1.4;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-r .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;font-size:11px;line-height:1.45}
.ve-2-r .tx i.mt{color:var(--v4-t3)}
.ve-2-r .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.ve-2-r.tap:active,.ve-2-r.prs{background:var(--ve-press)}
.ve-2-r.off{opacity:.38}
.ve-2-r.fo{outline:2px solid var(--v4-t1);outline-offset:-2px}
.ve-2-ck{width:18px;height:18px;border:1.5px solid var(--v4-t2);border-radius:2px;display:grid;place-items:center;flex:none;color:var(--ve-acon);box-sizing:border-box}
.ve-2-ck.on{background:var(--ve-ac);border-color:var(--ve-ac)}

/* ── 움직임(변형 E 토큰) ── */
@keyframes ve2-fade{from{opacity:0}to{opacity:1}}
@keyframes ve2-fadeout{from{opacity:1}to{opacity:0}}
@keyframes ve2-sheet{from{transform:translateY(100%)}to{transform:none}}
@keyframes ve2-sheetout{from{transform:none}to{transform:translateY(100%)}}
@keyframes ve2-menu{from{opacity:0;transform:scaleY(.9)}to{opacity:1;transform:none}}
@keyframes ve2-dlg{from{opacity:0;transform:translateY(-50%) scale(.96)}to{opacity:1;transform:translateY(-50%)}}
@keyframes ve2-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes ve2-toast{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes ve2-line{from{opacity:0;transform:translateY(6.3px)}to{opacity:1;transform:none}}
@keyframes ve2-pin{from{opacity:0;transform:translateY(-4.7px);filter:drop-shadow(0 0 0 rgba(0,0,0,0))}to{opacity:1;transform:none}}
@keyframes ve2-band{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes ve2-body{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
.ve-2-v .ve-2-up,.mv.go .ve-2-upmv{animation:ve2-sheet .3s cubic-bezier(.05,.7,.1,1) both}
.ve-2-v .ve-2-down{animation:ve2-sheetout .2s cubic-bezier(.3,0,.8,.15) both}
.ve-2-v .ve-2-dimin,.mv.go .ve-2-dimmv{animation:ve2-fade .2s cubic-bezier(.2,0,0,1) both}
.ve-2-v .ve-2-dimout{animation:ve2-fadeout .15s cubic-bezier(.2,0,0,1) both}
.ve-2-v .ve-2-menu.op{animation:ve2-menu .15s cubic-bezier(.2,0,0,1) both}
.ve-2-v .ve-2-dlg.op,.mv.go .ve-2-dlgmv{animation:ve2-dlg .25s cubic-bezier(.05,.7,.1,1) both}
.ve-2-v .ve-2-dlg.cl{animation:ve2-fadeout .15s cubic-bezier(.3,0,.8,.15) both}
.ve-2-v .v4-toast.op{animation:ve2-toast .2s cubic-bezier(.05,.7,.1,1) both}
.ve-2-v .v4-toast.op .rl{animation:ve2-rule .3s cubic-bezier(.2,0,0,1) both}
body.rm .ve-2-v .ve-2-up,body.rm .mv.go .ve-2-upmv,body.rm .ve-2-v .ve-2-menu.op,body.rm .ve-2-v .ve-2-dlg.op,body.rm .mv.go .ve-2-dlgmv,body.rm .ve-2-v .v4-toast.op,
body.rm .ve-2-v .ve-2-in,body.rm .mv.go .ve-2-st>*,body.rm .ve-2-v .ve-2-pinin,body.rm .mv.go .ve-2-pins .ve-2-c,body.rm .mv.go .ve-2-paper>.bd{animation:ve2-fade .15s linear both!important}
body.rm .ve-2-v .ve-2-down,body.rm .ve-2-v .ve-2-dlg.cl,body.rm .ve-2-v .v4-toast.op .rl,body.rm .mv.go .ve-2-paper>.hb,body.rm .ve-2-v .ve-2-dimout{animation:none!important}
body.rm .ve-2-v *{transition-duration:0s!important}
@media (prefers-reduced-motion:reduce){
 .ve-2-v .ve-2-up,.mv.go .ve-2-upmv,.ve-2-v .ve-2-menu.op,.ve-2-v .ve-2-dlg.op,.mv.go .ve-2-dlgmv,.ve-2-v .v4-toast.op,
 .ve-2-v .ve-2-in,.mv.go .ve-2-st>*,.ve-2-v .ve-2-pinin,.mv.go .ve-2-pins .ve-2-c,.mv.go .ve-2-paper>.bd{animation:ve2-fade .15s linear both!important}
 .ve-2-v .ve-2-down,.ve-2-v .ve-2-dlg.cl,.ve-2-v .v4-toast.op .rl,.mv.go .ve-2-paper>.hb,.ve-2-v .ve-2-dimout{animation:none!important}
 .ve-2-v *{transition-duration:0s!important}}

/* ═════ 펼친 화면 패널 — 캐릭터 레일 문법 ═════ */
.ve-2-rail{position:absolute;left:0;top:0;bottom:0;width:213px;background:var(--v4-pn);border-right:1px solid var(--v4-ln2);padding:14px 10px 6px;display:flex;flex-direction:column;box-sizing:border-box;z-index:2}
.ve-2-rail .hd{padding:0 8px 10px}
.ve-2-rail .hd b{display:block;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.ve-2-rail .hd i{display:block;width:38px;height:1px;background:var(--ve-gold);margin-top:7px}
.ve-2-rail .sq{display:flex;gap:6px;margin:0 3px 8px}
.ve-2-rail .sq span{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--ve-ctl);color:var(--v4-t2);box-sizing:border-box}
.ve-2-rail .sq span.on{color:var(--ve-gold)}
.ve-2-rail .v4-in{min-height:38px;gap:8px;margin:0 3px 6px;border-color:var(--ve-ctl);font-size:11px}
.ve-2-ri{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:0 8px;font-size:12px;font-weight:500;color:var(--v4-t1);cursor:pointer;box-sizing:border-box}
.ve-2-ri>span{position:relative;z-index:1}
.ve-2-ri .o{width:25px;height:25px;border-radius:50%;display:grid;place-items:center;flex:none;color:var(--v4-t2);box-shadow:inset 0 0 0 1px var(--v4-ln2);background:var(--v4-pn)}
.ve-2-ri .t{margin-left:auto;font-size:9.5px;color:var(--v4-t2)}
.ve-2-ri.cur::before{content:"";position:absolute;left:20.5px;right:0;top:7px;bottom:7px;background:linear-gradient(90deg,var(--ve-rail) 0%,var(--ve-rail) 18%,var(--ve-tail) 100%)}
.ve-2-ri.cur{font-weight:700}
.ve-2-ri.cur .o{color:var(--v4-t1);box-shadow:inset 0 0 0 1.5px var(--ve-ring),0 0 0 2px var(--v4-pn)}
.ve-2-ri:active{background-color:var(--ve-press)}
.ve-2-rail .lb{font-size:9.5px;color:var(--v4-t3);padding:10px 10px 3px}
.ve-2-rd{position:relative;display:flex;align-items:center;min-height:38px;padding:0 10px 0 12px;font-size:11px;color:var(--v4-t2);cursor:pointer;box-sizing:border-box}
.ve-2-rd .n{width:20px;flex:none;font:600 10px var(--fsr);color:var(--ve-gold)}
.ve-2-rd .tl{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-rd .w{margin-left:6px;width:9px;height:9px;border-radius:50%;border:1.2px solid var(--ve-gold);box-sizing:border-box;background:var(--ve-ac);background-clip:content-box;padding:1.2px;flex:none}
.ve-2-rd.cur{color:var(--v4-t1);font-weight:600;box-shadow:inset 1.6px 0 0 var(--ve-ring)}
.ve-2-rail .sc2{flex:1;min-height:0;overflow:hidden;margin-top:4px;border-top:1px solid var(--v4-ln);-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.ve-2-rail .ft{margin-top:auto;border-top:1px solid var(--v4-ln);padding-top:2px}

/* ═════ 원고 — 대화 자막 문법 ═════ */
.ve-2-bd{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,0px);display:flex;flex-direction:column;justify-content:flex-end;gap:10px;padding:0 13px 10px;overflow:hidden}
.ve-2-b{position:relative;flex:none;padding:3px 4px;transition:transform .16s cubic-bezier(.2,0,0,1),box-shadow .16s,background-color .16s}
.ve-2-dl{display:flex;align-items:stretch}
.ve-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px var(--v4-ln2);background:var(--ve-off);display:grid;place-items:center;font:400 12px var(--fsr);color:var(--v4-t1)}
.ve-2-av svg.art{display:block;width:100%;height:100%}
.ve-2-vl{width:1px;flex:none;margin:1px 9px 2px 9px;background:linear-gradient(180deg,var(--v4-ln2),var(--v4-ln2) 70%,transparent)}
.ve-2-dl .cl{flex:1;min-width:0}
.ve-2-nm{display:block;font:400 12px/1.3 var(--fsr);color:var(--v4-t1);letter-spacing:.02em;margin:1px 0 3px}
.ve-2-nm.no{color:var(--v4-t2)}
.ve-2-tx{font-size:12.5px;line-height:1.6;color:var(--v4-t1)}
.ve-2-dr{border:1.2px dashed var(--ve-out);border-radius:3px;padding:6px 10px;font-size:11px;line-height:1.55;color:var(--v4-t2)}
.ve-2-sc{background:var(--ve-band);color:var(--ve-bandt);border-radius:3px;padding:9px 12px;font:600 12.5px/1.5 var(--fsr)}
.ve-2-lk{color:var(--ve-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.ve-2-sc .ve-2-lk{color:var(--ve-bandlk)}
.ve-2-b.lift{z-index:4;background:var(--v4-pn);transform:scale(1.01);box-shadow:0 6px 16px rgba(0,0,0,.45),0 0 0 1px var(--v4-ln2)}
.ph.lt .ve-2-b.lift{box-shadow:0 6px 16px rgba(0,0,0,.14),0 0 0 1px var(--v4-ln2)}
.ve-2-b.on{box-shadow:0 0 0 1.5px var(--ve-ac);border-radius:3px}
.ve-2-b.gone{display:none}
.ve-2-v .ve-2-in{animation:ve2-line .2s cubic-bezier(.05,.7,.1,1) both}
/* 입력 묶음 */
.ve-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--v4-pn);border-top:1px solid var(--v4-ln);padding:6px 10px 9px;display:flex;flex-direction:column;gap:6px}
.ve-2-ctx{display:flex;align-items:center;gap:7px;min-height:38px;padding-left:10px;font-size:11px;color:var(--v4-t1);background:var(--ve-off)}
.ve-2-ctx .ic{color:var(--v4-t2);flex:none}
.ve-2-ctx b{flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-seg{display:flex;gap:2px;width:171px}
.ve-2-seg .v4-pill{flex:1;--b:transparent;--f:transparent;--t:var(--v4-t2)}
.ve-2-seg .v4-pill>span{width:100%;box-sizing:border-box;padding:0 8px}
.ve-2-seg .v4-pill.on{--b:var(--v4-ln2);--f:var(--ve-high);--t:var(--v4-t1)}
.ve-2-ir{display:flex;align-items:flex-end}
.ve-2-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) .06s}
.ve-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.ve-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.5px var(--ve-ac)}
.ve-2-who .ve-2-av{width:30px;height:30px;box-shadow:none}
.ve-2-att{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;border:1px solid var(--ve-ctl);color:var(--v4-t1);opacity:0;transform:scale(.6);box-sizing:border-box}
.ve-2-cp[data-m=dr] .ve-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.ve-2-cp[data-m=dr] .ve-2-att{opacity:1;transform:none}
.ve-2-cp[data-m=sc] .ve-2-slot{width:0}
.ve-2-cp[data-m=sc] .ve-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
.ve-2-fd{flex:1;min-width:0;background:var(--ve-ctl);padding:1px;cursor:text;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.ve-2-fd.on{background:var(--ve-ctl)}
.ve-2-fi{min-height:36px;display:flex;align-items:center;padding:6px 18px;font-size:12px;line-height:1.45;color:var(--v4-t1);background:var(--v4-in);
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.ve-2-fi>span{min-width:0}
.ve-2-fi .pt{color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-cp[data-m=dr] .ve-2-fd{background:none;clip-path:none;padding:0;border:1px dashed var(--ve-ctl);border-radius:6px}
.ve-2-cp[data-m=dr] .ve-2-fd.on{border-color:var(--ve-ctl)}
.ve-2-cp[data-m=dr] .ve-2-fi{clip-path:none;padding:6px 12px;border-radius:6px}
.ve-2-cp[data-m=sc] .ve-2-fd{clip-path:none;padding:1.5px;background:var(--v4-t2)}
.ve-2-cp[data-m=sc] .ve-2-fd.on{background:var(--v4-t1)}
.ve-2-cp[data-m=sc] .ve-2-fi{clip-path:none;padding:6px 12px;font-family:var(--fsr);font-weight:600}
.ve-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:var(--ve-off);color:var(--v4-t3)}
.ve-2-send.go{background:var(--ve-ac);color:var(--ve-acon);cursor:pointer}
/* 화자 고르기 = 세로 선택지 행(대화 선택지) */
.ve-2-ch{position:absolute;z-index:6;width:204px;display:flex;flex-direction:column;gap:3px;padding:4px;margin:-4px;background:rgba(17,17,17,.9);transform-origin:20px 100%}
.ph.lt .ve-2-ch{background:rgba(249,249,249,.92)}
.ve-2-ch .lab{align-self:flex-start;font-size:9px;color:var(--v4-t2);padding:4px 2px 1px;margin-top:2px}
.ve-2-ch .lab:first-child{margin-top:0}
.ve-2-cr{display:flex;align-items:center;gap:9px;height:38px;padding:0 6px 0 7px;background:var(--v4-pn);border:1px solid var(--v4-ln2);font-size:11.5px;color:var(--v4-t1);cursor:pointer;box-sizing:border-box;
  box-shadow:0 4px 12px rgba(0,0,0,.45);transition:background-color .12s,transform .12s cubic-bezier(.2,0,0,1)}
.ph.lt .ve-2-cr{box-shadow:0 3px 8px rgba(0,0,0,.1)}
.ve-2-cr .ico{width:26px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.ve-2-cr .ve-2-av{width:25px;height:25px}
.ve-2-cr .ve-2-av.sel{box-shadow:0 0 0 1px var(--ve-pn,var(--v4-pn)),0 0 0 3px var(--ve-ac)}
.ve-2-cr .tx{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-cr .ck{width:18px;display:grid;place-items:center;color:var(--ve-ac);flex:none}
.ve-2-cr:active,.ve-2-cr.prs{background:var(--ve-high);transform:translateX(3px)}
.ve-2-v .ve-2-ch.op>*{animation:ve2-line .15s cubic-bezier(.05,.7,.1,1) both}
.ve-2-ch.op>*:nth-last-child(2){animation-delay:15ms}.ve-2-ch.op>*:nth-last-child(3){animation-delay:30ms}.ve-2-ch.op>*:nth-last-child(n+4){animation-delay:45ms}
body.rm .ve-2-v .ve-2-ch.op>*{animation:ve2-fade .15s linear both!important}
@media (prefers-reduced-motion:reduce){.ve-2-v .ve-2-ch.op>*{animation:ve2-fade .15s linear both!important}}
/* 장 목록 */
.ve-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:4px 12px 0}
.ve-2-chr{min-height:56px;padding-right:0}
.ve-2-chr .tx b{font:400 13.5px/1.35 var(--fsr)}
.ve-2-ed{position:absolute;left:213px;right:0;top:0;bottom:0}

/* ═════ 부품 상태 판 ═════ */
figure.pf.ve-2-specf{width:300px}
.ve-2-spec{width:300px;box-sizing:border-box;background:#111111;color:#eeeeee;padding:12px 12px 14px;border-radius:14px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.ve-2-spec.lt{background:#F9F9F9;color:#202020;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.ve-2-spec .sl{font-size:9.5px;color:var(--v4-t3);margin:12px 0 5px;letter-spacing:.02em}
.ve-2-spec .sl:first-child{margin-top:0}
.ve-2-spec .sr{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.ve-2-spec .cap{display:block;font-size:9px;color:var(--v4-t3);margin-top:3px;text-align:center}
.ve-2-spec .cell{display:flex;flex-direction:column;align-items:center}
.ve-2-spec .ve-2-cr{box-shadow:none}
.ve-2-load{display:flex;align-items:center;gap:8px;font-size:9.5px;color:var(--v4-t2)}
.ve-2-load i{width:14px;height:14px;border-radius:50%;border:1.5px solid var(--v4-ln2);border-top-color:var(--v4-t1);animation:ve2-spin .9s linear infinite;box-sizing:border-box}
@keyframes ve2-spin{to{transform:rotate(360deg)}}
body.rm .ve-2-load i{animation:none}
@media (prefers-reduced-motion:reduce){.ve-2-load i{animation:none}}
"""

# ───────── 공통 ─────────
SAVE = {"저장됨": ("ve2_cloud", ""), "저장 중": ("ve2_sync", ""), "저장 실패": ("ve2_err", "err")}
PROJECT = "은빛 궁전의 밤"


def save_html(state="저장됨"):
    i, c = SAVE[state]
    return f'<span class="sv{(" " + c) if c else ""}">{ic(i, 13, 1.5)}{state}</span>'


def tbar(title, small="", lead="menu", right=(), save=None, style=""):
    """2단 머리 위 막대 — 위 줄 = 앱에 있는 글(상위 화면 · 프로젝트 이름)만."""
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    sv = save_html(save) if save else ""
    rt = ""
    for r in right:
        r = tuple(r) if isinstance(r, tuple) else (r,)
        name, tone, attrs = r[0], (r[1] if len(r) > 1 else ""), (r[2] if len(r) > 2 else "")
        rt += f'<span class="ib{(" " + tone) if tone else ""}" {attrs}>{ic(name, 18, 1.5)}</span>'
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-top ve-2-top"{st}>{ld}<span class="tt"><small>{small}</small><b>{title}</b></span>{sv}{rt}</div>'


def fig(body, dark=True, cls="", label="", sub=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-ink ve-2-pg{(' ' + cls) if cls else ''}", label=label, sub=sub)


def wfig(body, label, sub, h=460, dark=True, cls="", w=640):
    return wide(body, "ink", dark, label=label, sub=sub, h=h, w=w).replace(
        'class="pf wide"', f'class="pf wide v4 v4g-ink ve-2-pg{(" " + cls) if cls else ""}"', 1)


def wrap(inner, cls=""):
    return f'<div class="v4-v v4-s ve-2-v{(" " + cls) if cls else ""}">{inner}</div>'


def mi(label, icon, cls="", attrs=""):
    return (f'<div class="ve-2-mi{(" " + cls) if cls else ""}" {attrs}><span class="ico">{ic(icon, 16, 1.5)}</span>'
            f'<span class="tx">{label}</span></div>')


def r_(title, sub="", icon=None, end="", cls="", attrs="", two=False, lead=""):
    ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>' if icon else ""
    sb = f'<i class="{"two" if two else ""}{" mt" if sub == "비어 있음" else ""}">{sub}</i>' if sub else ""
    return (f'<div class="ve-2-r{(" " + cls) if cls else ""}" {attrs}>{lead}{ico}<span class="tx"><b>{title}</b>{sb}</span>{end}</div>')


def sheet_head(small, title):
    return f'<div class="ve-2-sh"><small>{small}</small><b>{title}</b></div>'


def dlg(title, body, ok="삭제", hidden=False, cls=""):
    """확인 창 — 판 + 세리프 제목(이 변형은 붓질 띠 없음) · 취소 / 붉은 확인 글 오른쪽 아래(앱 ConfirmDialog 자리)."""
    h = " hidden" if hidden else ""
    return (f'<div class="v4-pn v4-dlg ve-2-dlg{(" " + cls) if cls else ""}"{h}><p class="ttl">{title}</p>'
            f'<p class="d" data-pv>{body}</p><div class="v4-acts">' + pill("취소", attrs='data-a="no"')
            + pill(ok, "dg", attrs='data-a="yes"') + '</div></div>')


def empty_(title, body, action=""):
    """앱 EmptyState(Components.kt 297–307) = 제목 + 안내 글(+ 단추) — 그림 · ◆ 없음."""
    return f'<div class="ve-2-empty"><b>{title}</b><p>{body}</p>{action}</div>'


def replay():
    return '<button class="rp" type="button">다시 보기</button>'


def spec(inner, label, sub="", light=False, cls=""):
    lt = " lt" if light else ""
    return (f'<figure class="pf ve-2-specf{(" " + cls) if cls else ""}"><div class="v4-v{lt} ve-2-v ve-2-spec{lt}">{inner}</div>'
            f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption></figure>')


def table(rows):
    return ref_table(rows, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


def spec_table(rows):
    return ref_table(rows, head=("부품", "크기(dp · sp)", "색 · 선", "상태 · 움직임(ms · 이징)"))


def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과", "비고"))


def notes(ref, sp, rv, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(ref)
            + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(sp)
            + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함</h3>' + review_table(rv) + extra)


def rail(cur_dest="원고", cur_ch=None, cur_doc=None):
    """프로젝트 패널(ProjectPanel.kt 100–205)을 캐릭터 레일 문법으로 — 항목마다 원형 아이콘 25px(32dp) + 글(글은 그대로),
    지금 = 원 고리 1.5px(남청 link) + 원 가운데에서 오른쪽 끝까지 옅어지는 #283152 꼬리(위아래 7px 들임, 움직이지 않음). 장 · 최근 문서는 앱처럼 아이콘 · 원 없음, 지금 = 2dp 남청 왼쪽 막대(ve_s1과 같은 값)."""
    def item(icon, label, end=""):
        c = " cur" if label == cur_dest else ""
        return f'<div class="ve-2-ri{c}"><span class="o">{ic(icon, 14, 1.5)}</span><span>{label}</span>{end}</div>'
    chs = "".join(f'<div class="ve-2-rd{" cur" if i == cur_ch else ""}"><span class="n">{i + 1}</span><span class="tl">{t}</span>'
                  f'{"<span class=w aria-label=\"쓰는 중\"></span>" if i == 1 else ""}</div>'
                  for i, (t, _) in enumerate(M.CHAPTERS))
    docs = "".join(f'<div class="ve-2-rd{" cur" if t == cur_doc else ""}"><span class="tl">{t}</span></div>'
                   for t in ("에드먼드 그레이", "은 식기 도난", "실버리움", "식기장"))
    return (f'<div class="ve-2-rail"><div class="hd"><b>{PROJECT}</b><i></i></div>'
            f'<div class="sq"><span>{ic("book", 16, 1.5)}</span><span>{ic("set", 16, 1.5)}</span><span class="on">{ic("ve2_starf", 15, 1.2)}</span></div>'
            f'<div class="v4-in">{ic("search", 15, 1.5)}<span class="ph0">이 프로젝트 검색</span></div>'
            + item("ve2_dash", "개요") + item("ve2_note", "원고") + item("nodes", "추리 보드") + item("wiki", "위키")
            + item("ve2_staro", "즐겨찾기", '<span class="t">2</span>')
            + f'<div class="sc2"><div class="lb">장</div>{chs}<div class="lb">최근 위키 문서</div>{docs}</div>'
            + f'<div class="ft">{item("ve2_tune", "앱 설정")}</div></div>')


# ═════════════════════ 원고 — 대화 자막 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT


def av(name, size=None, sel=False):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="ve-2-av{" sel" if sel else ""}"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="ve-2-lk">\1</span>', t)


def block(b, cls=""):
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="ve-2-dl">{av(who)}<span class="ve-2-vl"></span><div class="cl"><span class="ve-2-nm{"" if who else " no"}">{who or "이름 없음"}</span>'
                 f'<div class="ve-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="ve-2-dr">{linked(text)}</div>'
    else:
        inner = f'<div class="ve-2-sc">{linked(text)}</div>'
    return f'<div class="ve-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def body_blocks(cb, lift=None, sel=None, style="", top=74):
    out = []
    for b in BLOCKS:
        cls = " ".join(c for c, on in (("lift", b[0] == lift), ("on", b[0] == sel)) if on)
        out.append(block(b, cls))
    return f'<div class="ve-2-bd" style="--cb:{cb}px;top:{top}px;{style}">{"".join(out)}</div>'


def ed_head(title="사라진 은 식기", save="저장됨", style=""):
    return tbar(title, small="원고", lead="back", save=save, style=style)


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, focus=False):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="ve-2-ctx">{ic("pen" if k == "edit" else "ve2_ins", 15, 1.5)}<b>{label}</b><span class="ve-2-tb">{act}</span></div>'
    modes = "".join(pill(n, cls="sm" + (" on" if m == mode else ""), attrs=f'data-m="{m}"') for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = (f'<span data-txt>{text}<span class="ve-2-cur"></span></span>' if text
          else (f'<span class="pt">{ph}</span>' if not focus else f'<span><span class="ve-2-cur"></span></span><span class="pt">{ph}</span>'))
    send = "ve-2-send go" if text else "ve-2-send"
    return (f'<div class="ve-2-cp" data-m="{mode}">{c}<div class="ve-2-seg">{modes}</div>'
            f'<div class="ve-2-ir"><div class="ve-2-slot"><span class="ve-2-who" data-a="who">{av(who)}</span>'
            f'<span class="ve-2-att" data-a="att">{ic("clip", 18, 1.5)}</span></div>'
            f'<div class="ve-2-fd{" on" if (focus or text) else ""}" data-a="fd"><div class="ve-2-fi">{fd}</div></div>'
            f'<span class="{send}" data-a="send" aria-label="보내기">{ic("ve2_send", 17, 1.5)}</span></div></div>')


CB = 102      # 입력 묶음 높이(종류 줄 36 + 입력 줄 38 + 여백)


def speaker_choices(current="리안", hidden=False, style=""):
    """화자 고르기(Pickers.kt 50–90) — 항목 · 순서 · 묶음 이름은 앱 그대로, 겉만 대화 선택지 행(판 없이 떠 있는 행)."""
    def person(n):
        on = n == current
        ck = f'<span class="ck">{ic("ve2_check", 16, 1.8)}</span>' if on else '<span class="ck"></span>'
        return (f'<div class="ve-2-cr" data-who="{n}"><span class="ico">{av(n, 25, sel=on)}</span>'
                f'<span class="tx">{n}</span>{ck}</div>')
    rows = ('<span class="lab">이 장의 화자 · 최근 쓴 순</span>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<span class="lab">인물</span>' + person("왕비 엘리너")
            + f'<div class="ve-2-cr" data-who="" style="margin-top:6px"><span class="ico">{ic("ve2_noname", 16, 1.5)}</span><span class="tx">이름 없음</span><span class="ck"></span></div>'
            + f'<div class="ve-2-cr"><span class="ico">{ic("ve2_padd", 16, 1.5)}</span><span class="tx">새 인물…</span><span class="ck"></span></div>')
    st = f' style="{style}"' if style else ""
    return f'<div class="ve-2-ch ve-2-spk{"" if hidden else " op"}"{st}{" hidden" if hidden else ""} role="menu">{rows}</div>'


def doc_sheet(hidden=True, extra_cls=""):
    """문서 연결 시트(Pickers.kt 153–210) — 위키 문서 · 장을 골라 [[이름]]으로 넣음."""
    pages = [("에드먼드 그레이", "인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.", "person"),
             ("동쪽 회랑", "장소 · 식기장으로 이어지는 복도.", "place"),
             ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "person"),
             ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "place")]
    rows = "".join(r_(t, s, icon=i, cls="tap", attrs=f'data-pick="{t}"') for t, s, i in pages)
    chs = "".join(r_(t, s, icon="book", cls="tap", attrs=f'data-pick="{t}"')
                  for t, s in (("연회의 밤", "장 · 블록 31"), ("동쪽 회랑", "장 · 블록 12")))
    h = " hidden" if hidden else ""
    return (f'<div class="v4-pn v4-sheet ve-2-sheet ve-2-docs{(" " + extra_cls) if extra_cls else ""}" style="top:150px"{h}><span class="hdl"></span>'
            + sheet_head("원고", "문서 연결")
            + '<div class="ve-2-q">선택한 문서 이름이 [[이름]]으로 들어가요. 블록에서 누르면 그 문서가 열려요.</div>'
            + f'<div class="v4-in ve-2-find" style="margin-top:10px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
            + f'<div class="ve-2-gl">위키</div><div>{rows}</div>'
            + f'<div class="ve-2-gl">원고</div><div>{chs}</div></div>')


def ed_live():
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안")
             + speaker_choices(hidden=True, style=f"left:8px;bottom:{CB - 44}px")
             + '<div class="v4-dim ve-2-dimin" hidden></div>' + doc_sheet())
    return fig(b, cls="ve-2-mlive",
               label="① 기본 — 장 편집기 · 자막처럼 쌓이는 대사 (눌러 보기)",
               sub="대사 블록 = 판 없는 자막: 초상 28px(36dp) · 가는 세로 선 1px · 이름 흰 세리프 12px(15sp) · 글 12.5px(16sp). 「역할」 칸 없음(앱 Blocks.kt 178–184), 이름이 금이 아닌 건 블록마다 금이 생기지 않게. "
                   "지침 점선 · 장면 반대 색 띠 · [[링크]] 남청은 앱 그대로(Blocks.kt 186–215). "
                   "초상 → 화자 고르기가 대화 선택지 행으로 펴진다(행이 아래부터 15ms씩 올라옴, 150ms). 「지침」 → 클립 → 「문서 연결」 시트. 입력칸을 누르면 예시 글이 들어가고 보내기(앱 보라) → 새 블록이 자막처럼 아래 8dp에서 올라온다(ve.line 200ms).")


def ch_rows():
    out = []
    for i, (t, s) in enumerate(M.CHAPTERS):
        end = f'<span class="mo" data-a="more" aria-label="「{t}」 메뉴">{ic("ve2_more", 16, 1.6)}</span>'
        out.append(r_(t, s, end=end, cls="ve-2-chr tap", attrs=f'data-i="{i}"', two=True))
    return "".join(out)


def ms_list():
    menu = ('<div class="v4-pn ve-2-menu ve-2-cm" style="width:178px" hidden>' + mi("제목 수정", "pen")
            + mi("위로 옮기기", "ve2_up", attrs='data-u') + mi("아래로 옮기기", "ve2_down", attrs='data-d') + mi("보관", "ve2_box") + '</div>')
    b = wrap(tbar("원고", small=PROJECT, lead="menu", save="저장됨")
             + f'<div class="ve-2-ls"><div class="ve-2-st">{ch_rows()}</div></div>'
             + pill("새 장", "pr", icon="plus", cls="ve-2-fab") + menu)
    return fig(b, cls="ve-2-mcl mv",
               label="② 메뉴 — 장 목록 ⋮ (눌러 보기)",
               sub="장 목록은 원고 장면 밖이라 장식 없이 앱 ListRow 그대로: 줄 56px(72dp) · 제목 명조 13.5px · 「블록 N · 마지막 줄」 2줄 11px · ⋮ 38px, 줄 사이 가는 선. 큰 숫자 · ▶ 띠는 쓰지 않음(이 변형 표에 없음). "
                   "위 막대 2단 머리 위 줄 = 프로젝트 이름(앱 패널에 있는 글). ⋮ → 메뉴(줄 38px · 150ms): 제목 수정 · 위로 · 아래로 옮기기 · 보관(맨 위 「위로」 · 맨 아래 「아래로」 끔 38%, Manuscript.kt 241–245). 「새 장」 = 아이보리 육각 알약. " + replay())


def ed_sheet():
    sh = doc_sheet(hidden=False, extra_cls="ve-2-upmv")
    b = wrap(ed_head() + body_blocks(CB) + composer("dr", "리안") + '<div class="v4-dim ve-2-dimmv"></div>' + sh)
    return fig(b, cls="mv",
               label="③ 시트 — 지침의 클립 → 「문서 연결」",
               sub="시트 = 판 #1a1a1a + 위 테 1px · 손잡이 32×3 · 2단 머리(작은 「원고」 / 「문서 연결」, 띠 없음). 안내 한 줄 · 「문서 이름 검색」 · 묶음 「위키」 · 「원고」 · 줄 46px(분류 아이콘 · 제목 · 「분류 · 한 줄 설명」). "
                   "문서를 고르면 바로 닫히고 커서 자리에 [[이름]](Pickers.kt 153–210). 올라옴 ve.sheet 300ms 강조 감속 · 덮개 검정 32% 200ms(앱 Backdrop 값, 흐림 16dp는 시안에서 생략). " + replay())


def block_menu():
    rows = (mi("수정", "pen", attrs='data-a="edit"')
            + mi("대사로 변경", "ve2_swap", "to-dl") + mi("지침으로 변경", "ve2_swap", "to-dr") + mi("장면으로 변경", "ve2_swap", "to-sc")
            + mi("위로 옮기기", "ve2_up") + mi("아래로 옮기기", "ve2_down") + mi("아래에 삽입", "ve2_ins")
            + "<hr>" + mi("삭제", "ve2_trash", "dg", attrs='data-a="del"'))
    return f'<div class="v4-pn ve-2-menu ve-2-bm" hidden>{rows}</div>'


def ed_confirm():
    d = ('<div class="v4-dim ve-2-dimin" hidden></div>'
         + dlg("블록을 삭제할까요?", f"「{M.preview(BLOCKS[2])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.", hidden=True, cls="ve-2-del"))
    tst = toast("블록을 삭제했어요", action="되돌리기", style=f"bottom:{CB + 10}px").replace('class="v4-toast', 'hidden class="v4-toast', 1)
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안") + block_menu() + d + tst)
    return fig(b, cls="ve-2-mdm",
               label="④ 확인 창 — 블록 길게 → 블록 메뉴 → 삭제 → 되돌리기 (눌러 보기)",
               sub="블록을 0.45초 누르면(마우스는 오른쪽 단추도) 블록이 들리고(판 면 · 그림자 · 1.01배, 앱 그대로) 그 자리에서 메뉴(150ms): 수정 · (지금 종류 빼고) ○○로 변경 · 위로 · 아래로 · 아래에 삽입 · 괘선 · 삭제(붉은 글, Editor.kt 642–670). "
                   "「삭제」 → 확인 창(판 + 세리프 제목 15px, 붓질 띠 없음 · ve.dialog 250 / 150ms, Editor.kt 538–546) · 취소 / 삭제 오른쪽 아래 → 괘선 사이 알림 「블록을 삭제했어요」 + 되돌리기(괘선 펴짐 300ms, Editor.kt 368). 처음에는 메뉴가 열린 채.")


def ms_empty():
    em = empty_("아직 장이 없어요", "오른쪽 아래 +를 눌러 첫 장을 쓰세요. 장 제목은 나중에 언제든 수정할 수 있어요.")
    b = wrap(tbar("원고", small=PROJECT, lead="menu", save="저장됨") + f'<div style="position:absolute;left:0;right:0;top:124px">{em}</div>'
             + pill("새 장", "pr", icon="plus", cls="ve-2-fab"))
    return fig(b, label="⑤ 빈 상태 — 장이 없는 원고",
               sub="앱 EmptyState 그대로 = 제목 명조 16px + 안내 글 11px 한 덩어리(Manuscript.kt 111–116, Components.kt 297–307). 그림 · ◆ · 자막 장식 없음 — 빈 화면에 장면을 지어내지 않는다. "
                   "위에서 40dp · 좌우 32dp. 읽기 전용이면 「이 프로젝트는 읽기 전용이에요.」 한 줄.")


def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = wrap(ed_head(save="저장 중") + body_blocks(CB + 44, sel="b5")
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt))
    return fig(b, dark=False,
               label="⑥ 밝게 — 블록 메뉴 「수정」 뒤(수정 중)",
               sub="밝게 바탕 #F9F9F9 · 입력 묶음 판 #FFFFFF. 자막 이름 = 먹 세리프 #202020(흰 세리프의 밝게 짝), 세로 선 rgba(0,0,0,.28). 고친 블록 = 앱 보라 테 1.5px #4B3AA6 · 「수정 중」 + 취소 · 입력칸 포커스 보라 · 보내기 보라(Composer.kt 216–224). "
                   "장면 = 앱 반대 색 띠 #202020 + #FCFCFC(띠 위 링크 #8FB2F2), 지침 점선 #bbbbbb. 3단 글 #6b6b6b(5.2:1).")


def ed_wide():
    ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="ve-2-ed">' + ed_head(style="top:0") + body_blocks(CB + 44, sel="b6", top=50, style="padding:0 18px 10px")
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')
    return wfig(wrap(rail("원고", cur_ch=1) + ed), h=560,
                label="⑦ 펼친 화면 — 캐릭터 레일 패널 + 편집기(아래에 삽입 · 지침) · 840dp",
                sub="넓은 창은 패널 280dp가 늘 보이고(Root.kt 377) 편집기가 남은 칸(장 목록 칸은 편집기 칸이 840dp 이상일 때만, Editor.kt 120). "
                    "패널 = 캐릭터 레일: 개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 · 앱 설정마다 원형 아이콘 25px(32dp) + 글(글 그대로). 지금 「원고」 = 원 고리 1.5dp 남청 + 남청 꼬리(원 가운데에서 오른쪽 끝까지 옅어짐, 위아래 7px 들임, 움직이지 않음), 지금 장 「사라진 은 식기」 = 2dp 남청 왼쪽 막대(앱처럼 장 줄엔 아이콘 · 원 없음). "
                    "장 번호 금 · 쓰는 중 구슬 · 작품 이름 밑 금 선 · 「즐겨찾기 2」는 앱 그대로(ProjectPanel.kt 124–200). 패널 면은 앱 반대 색 띠 대신 판(앱 색 바꿈).")


def ms_spec():
    seg = "".join(f'<span class="cell"><span class="ve-2-seg" style="width:auto">{pill("대사", cls="sm" + c)}</span><span class="cap">{cap}</span></span>'
                  for c, cap in (("", "기본"), (" prs", "눌림"), (" on", "고름 · 면 + 테"), (" off", "끔 38%")))
    rows = (f'<div class="ve-2-cr"><span class="ico">{av("리안", 25, sel=True)}</span><span class="tx">리안 — 지금(보라 고리 + 체크)</span><span class="ck">{ic("ve2_check", 16, 1.8)}</span></div>'
            f'<div class="ve-2-cr prs" style="margin-top:3px"><span class="ico">{av("마거릿 인", 25)}</span><span class="tx">마거릿 인 — 눌림(면 밝게 · 3px 밀림)</span><span class="ck"></span></div>'
            f'<div class="ve-2-cr" style="margin-top:3px;outline:2px solid currentColor;outline-offset:-2px"><span class="ico">{av("에드먼드 그레이", 25)}</span><span class="tx">에드먼드 그레이 — 포커스</span><span class="ck"></span></div>')
    bar = ('<div style="display:flex;gap:12px;align-items:center;height:38px;padding:0 8px;border:1px solid var(--v4-ln)" class="ve-2-top">'
           + save_html("저장 중") + save_html("저장됨") + save_html("저장 실패") + '<span class="ve-2-load"><i></i>불러오는 중</span></div>')
    blocks = ('<div style="display:flex;flex-direction:column;gap:8px">'
              + block(BLOCKS[2]) + block(("x", "dl", None, "누가 문을 닫았는지 아무도 몰랐다.")) + block(BLOCKS[3], "on") + '</div>')
    inner = ('<div class="sl">종류 고르기 — 알약 36px(46dp) · 글 11.5px(14sp) · 고름 = 판 면 + 1px 테(앱 CvSegmented)</div><div class="sr">' + seg + '</div>'
             + '<div class="sl">화자 선택지 행 — 38px(48dp) · 초상 25px(32dp) · 간격 3px</div>' + rows
             + '<div class="sl">저장 상태 · 불러오는 중</div>' + bar
             + '<div class="sl">자막 블록 — 기본 · 이름 없음(이름 회색) · 고름(보라 테 1.5px)</div>' + blocks)
    return spec(inner, "⑧ 원고 부품 상태 — 기본 · 눌림 · 고름 · 지금 · 포커스 · 끔 · 오류 · 불러오는 중",
                "보라 = 고른 블록 · 보내기 · 지금 화자, 남청 = 링크(앱 link), 금 = 원고 화면엔 없음. 오류 = 「저장 실패」 #F2B8B5.")


MS_REF = [
    ("바탕 · 블록 영역", "먹 #111(앱) · 블록 사이 10px", "—(앱 그대로)", "본문 · 위 막대 · 입력 묶음 자리 · 높이"),
    ("위 막대", "2단 머리: 작은 「원고」 / 장 제목 15px + 저장 상태(목록은 위 줄 = 프로젝트 이름)", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "← · 장 제목 · 「원고」 · 저장 상태. 위아래 순서만 앱과 반대(앱은 제목이 위)"),
    ("대사 블록", "판 없는 자막: 초상 · 가는 세로 선 · 흰 세리프 이름 · 글. 역할 없음", "대화 자막(이름 | 역할 · 대사) — 대화 화면 1(한 화면 부품, 원고에만)", "초상 36dp · 이름 · 글 · 말풍선 없음(Blocks.kt 178–184)"),
    ("화자 고르기", "대화 선택지 행: 판 없이 떠 있는 행 38px · 3px 간격 · 묶음 이름은 작은 꼬리표", "대화 선택지(오른쪽 세로 행) — 대화 화면 1", "항목 · 순서 · 묶음 이름 · 지금 = 보라 체크 + 보라 고리 · 여는 자리(초상 위)(Pickers.kt 50–90, Portraits.kt 47–49)"),
    ("종류 고르기 · 입력칸", "육각 알약 셋(고름 = 판 면 + 테) · 대사 입력칸 = 육각, 지침 = 점선, 장면 = 각진 상자", "육각 알약: 뽑기 · 관찰 · 의뢰 · 확인 창 — 5", "고름 = surface + hairline(Segmented.kt 65–67) · 칸 모양 · 자리 글 · 0.24초(Composer.kt 145–310)"),
    ("문서 연결 시트", "판 + 2단 머리(띠 없음) · 찾기 칸 · 묶음 이름 · 줄 46px", "2단 머리 — 5", "글 · 찾기 · 묶음 · 줄(Pickers.kt 153–210)"),
    ("블록 메뉴 · 장 메뉴", "판 + 1px 테 · 줄 38px · 삭제만 붉은 글", "—(앱 메뉴 그대로, 판 색만)", "항목 · 순서 · 끔 조건(Editor.kt 642–670 · Manuscript.kt 241–245)"),
    ("삭제 확인 · 알림", "판 + 세리프 제목(붓질 띠 없음) · 취소 / 삭제 · 괘선 사이 알림 + 되돌리기", "괘선 알림: 토스트 · 연결 중 · 관찰 · 사고 공간 — 4", "「블록을 삭제할까요?」 · 「블록을 삭제했어요」 되돌리기(Editor.kt 368 · 538–546)"),
    ("빈 상태", "앱 EmptyState 그대로(제목 + 글), 그림 · ◆ 없음", "—", "Manuscript.kt 111–116 · Components.kt 297–307"),
    ("펼친 화면 패널", "캐릭터 레일: 원형 아이콘 + 글 · 지금 = 원 고리 + 남청 빛 꼬리", "캐릭터 레일 — 캐릭터 화면 1(한 화면 부품, 패널에만)", "항목 · 순서 · 장 번호 금 · 쓰는 중 구슬 · 금 선(ProjectPanel.kt 124–205). 면 · 지금 표시만 바꿈"),
]
MS_SPEC = [
    ("위 막대", "64dp(50px) · 위 줄 11sp 명조 #8c8c94 · 제목 19sp", "먹 #111 · 아이콘 #b4b4b4", "저장 순간 물결(앱 효과 그대로)"),
    ("자막 블록", "초상 36dp · 세로 선 1dp(위 70% 진하고 아래로 사라짐) · 좌우 12dp · 이름 15sp 명조 · 글 16sp 줄 1.6", "선 rgba(255,255,255,.26) / rgba(0,0,0,.28) · 이름 #eeeeee / #202020", "새 블록 = ve.line 아래 8dp → 0 + 투명도 200ms cubic-bezier(.05,.7,.1,1) · 길게 0.45초 → 들림 160ms"),
    ("화자 선택지 행", "행 48dp · 폭 258dp · 간격 4dp · 초상 32dp · 묶음 꼬리표 11sp", "판 #1a1a1a + 1dp rgba(255,255,255,.26) · 그림자 0 4 12 / 45%", "펴짐 = 행마다 ve.line 150ms, 아래 행부터 15ms 간격(최대 45) · 눌림 면 #2a2a2a + 오른쪽 3dp 밀림 120ms"),
    ("종류 알약", "46dp · 폭 216dp 셋 · 글 14sp", "고름 = 면 #2a2a2a / #ebebeb + 1dp 테", "칸 줄어듦 240ms(앱 값)"),
    ("입력칸 · 보내기", "대사 육각 46dp · 끝 14dp · 보내기 48dp 원", "테 #8c8c8c / #7a7a7a(3:1) · 포커스는 커서만(앱 BasicTextField, 테 그대로 — Composer.kt 312–331) · 보내기 = 보라", "—"),
    ("메뉴", "폭 248dp · 줄 48dp · 글 14sp · 아이콘 20dp", "판 + 1dp 테 · 그림자 0 14 30 / 50%", "ve.menu 150ms 표준 scaleY .9→1 · 끔 38%"),
    ("시트", "손잡이 40×4dp · 2단 머리 11 / 21sp · 줄 58dp", "판 · 위 테 1dp · 덮개 검정 .32 + 뒤 흐림 16dp(흐림 못 쓰는 기기만 .40, 밝게 · 어둡게 같음 — Backdrop.kt 59–87, 시안은 흐림 없이 .32)", "ve.sheet 300ms 강조 감속 / 200ms 강조 가속 · 덮개 200 / 150ms"),
    ("확인 창", "좌우 25dp · 제목 19sp 명조 · 글 14sp · 알약 48dp", "판 + 1dp 테", "ve.dialog 250ms(투명도 + .96→1) / 150ms"),
    ("알림", "알약 48dp · 글 14.5sp", "괘선 rgba(255,255,255,.26) + 가운데 마름모", "올라옴 200ms + 괘선 펴짐 300ms 표준"),
    ("동작 줄이기", "—", "—", "자막 올라옴 · 선택지 · 시트 · 창 = 투명도 150ms, 괘선 · 칸 = 즉시"),
]
MS_REVIEW = [
    ("사용성", "누르는 크기", "알약 36–42px · 초상 · 클립 · 보내기 38px · 선택지 행 38px · 장 줄 56px · ⋮ · 메뉴 줄 38px", "하한 38px 지킴"),
    ("사용성", "글 · 대비", "본문 12.5px · 보조 9.5px 이상 · 제목 15px. 이름 #eeeeee 16.3:1 · 세로 선은 글 아님(장식) · 밝게 3단 5.2:1", "WCAG AA"),
    ("사용성", "흐름 · 위험 단추", "앱 그대로. 화자 메뉴는 초상 위(앱 자리) — 게임처럼 오른쪽으로 옮기지 않음. 삭제는 메뉴 맨 아래 · 창 오른쪽 아래", ""),
    ("사용성", "동작 줄이기", "자막 · 선택지 · 시트 · 창 = 투명도 150ms, 괘선 = 즉시", "body.rm · prefers-reduced-motion"),
    ("난잡함", "장식 종류(폰 하나)", "2–3: 2단 머리 · 육각 알약 · 자막 세로 선(창이 뜨면 괘선 알림)", "붓질 띠 · 금 테 · 큰 숫자 · ◆ 0"),
    ("난잡함", "강조색 자리(폰 하나)", "금 0 · 남청 링크 3(앱 글자색) · 보라 2–3(화자 고리 · 보내기 · 고른 블록)", ""),
    ("난잡함", "본문 영역 장식", "있음: 대사마다 가는 세로 선 1px(브리프 E 자막 문법). 블록 6개면 선 3개", "공통 규칙 「본문 장식 금지」와 부딪힘 → 정해 주실 것"),
]


# ═════════════════════ 추리 보드 (아래에서 채움) ═════════════════════
BOARD_CSS = r"""
/* ═════ 추리 보드 — 단서판 문법(숯빛 판 · 찢긴 회백 쪽지 · 흰 테 사진 · 끝에 원 단 앱 선). 장미창 · 핀 장식 없음 ═════ */
.ve-2-cv{position:absolute;left:0;right:0;top:74px;bottom:0;background:radial-gradient(circle,var(--ve-dot) 0 .9px,transparent 1.1px) 0 0/19px 19px,var(--ve-board);overflow:hidden}
.ve-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.ve-2-ln path{fill:none;stroke:var(--ve-thread);stroke-width:1.2;stroke-linecap:round}
.ve-2-ln .ft path{stroke-dasharray:4 3.2}
.ve-2-ln circle{fill:var(--ve-board);stroke:var(--ve-thread);stroke-width:1.1}
.ve-2-ln polygon{fill:var(--ve-thread);stroke:none}
.ve-2-ln text{font:600 9.5px var(--fs);fill:var(--ve-lk);paint-order:stroke;stroke:var(--ve-board);stroke-width:3px;stroke-linejoin:round}
.ve-2-ln .new path,.ve-2-ln .new circle,.ve-2-ln .new polygon{clip-path:inset(0 100% 0 0);transition:clip-path .45s cubic-bezier(.2,0,0,1)}
.ve-2-ln .new text{opacity:0;transition:opacity .2s}
.ph.linked .ve-2-ln .new path,.ph.linked .ve-2-ln .new circle,.ph.linked .ve-2-ln .new polygon{clip-path:inset(0 0 0 0)}
.ph.named .ve-2-ln .new text{opacity:1}
.ve-2-c{position:absolute;cursor:pointer;filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.55)) drop-shadow(1px 4px 6px rgba(0,0,0,.35));transition:transform .14s cubic-bezier(.2,0,0,1)}
.ph.lt .ve-2-c{filter:drop-shadow(0 1px 1px rgba(0,0,0,.22)) drop-shadow(1px 3px 5px rgba(0,0,0,.16))}
.ve-2-n{position:absolute;inset:0;background:var(--ve-note);color:#202020;padding:10px 11px 9px;font-size:11px;line-height:1.4;box-sizing:border-box}
.ve-2-n .k{display:block;font-size:9px;color:#646464;margin-bottom:2px}
.ve-2-n .ft{position:absolute;right:10px;bottom:7px;font-size:9px;color:#646464}
.ve-2-p{position:absolute;inset:0;background:var(--ve-photo);padding:4px 4px 0}
.ve-2-p svg.art{display:block;width:100%}
.ve-2-p .cp{display:block;padding:3px 2px 0;font-size:11px;line-height:1.25;color:#202020;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-p .cp i{font-style:normal;color:#646464;font-size:9px;margin-left:4px}
.ve-2-c .sel{position:absolute;inset:-5px;border:1.5px solid var(--ve-ac);opacity:0;transition:opacity .12s;pointer-events:none}
.ve-2-c.on .sel{opacity:1}
.ve-2-c.on{transform:translateY(-2px)}
.ve-2-c.miss{filter:none;opacity:.55}
.ve-2-c.miss .ve-2-p{background:none;outline:1px dashed var(--ve-ctl);outline-offset:-1px}
.ve-2-c.miss .ve-2-p svg{opacity:.25}
.ve-2-c.miss .cp{color:var(--v4-t1)}.ve-2-c.miss .cp i{color:var(--v4-t2)}
.mv.go .ve-2-pins .ve-2-c,.ve-2-v .ve-2-pinin{animation:ve2-pin .2s cubic-bezier(.05,.7,.1,1) both}
.ve-2-pins .ve-2-c:nth-of-type(2){animation-delay:40ms}.ve-2-pins .ve-2-c:nth-of-type(3){animation-delay:80ms}.ve-2-pins .ve-2-c:nth-of-type(4){animation-delay:120ms}
.ve-2-pins .ve-2-c:nth-of-type(5){animation-delay:160ms}.ve-2-pins .ve-2-c:nth-of-type(n+6){animation-delay:200ms}
.ve-2-fit{position:absolute;right:8px;top:8px;z-index:2}
.ve-2-stale{position:absolute;left:8px;top:8px;z-index:2}
.ve-2-acts{left:8px;right:8px;bottom:10px;padding:7px;box-shadow:0 10px 24px rgba(0,0,0,.5)}
.ph.lt .ve-2-acts{box-shadow:0 8px 20px rgba(0,0,0,.14)}
.ve-2-acts .hd{font:400 13px/1.3 var(--fsr);color:var(--v4-t1);padding:0 3px 7px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-acts .hd i{font:9.5px var(--fs);font-style:normal;color:var(--v4-t2);margin-left:6px}
.ve-2-acts .rw{display:flex;gap:4px}
.ve-2-ac{flex:1;height:46px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:9.5px;color:var(--v4-t1);border:1px solid var(--v4-ln2);cursor:pointer;box-sizing:border-box}
.ve-2-ac .ic{color:var(--v4-t2)}
.ve-2-ac.pr{background:#F4F1EA;border-color:#F4F1EA;color:#202020}.ve-2-ac.pr .ic{color:#202020}
.ph.lt .ve-2-ac.pr,.ve-2-spec.lt .ve-2-ac.pr{background:#202020;border-color:#202020;color:#F4F1EA}.ph.lt .ve-2-ac.pr .ic,.ve-2-spec.lt .ve-2-ac.pr .ic{color:#F4F1EA}
.ve-2-ac.off{opacity:.38;pointer-events:none}
.ve-2-ac:active,.ve-2-ac.prs{background:var(--ve-press);border-color:var(--ve-ctl)}
.ve-2-hint{top:84px;bottom:auto}
.ve-2-pair{display:flex;align-items:center;gap:8px;font:400 13px/1.3 var(--fsr);color:var(--v4-t1);margin-top:10px}
.ve-2-pair i{font-style:normal;color:var(--v4-t2)}
.ve-2-sheet .v4-in{margin-top:16px}
.ve-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
.ve-2-ft{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.ve-2-pick .ve-2-r{min-height:46px}
.ve-2-side{position:absolute;right:0;top:50px;bottom:0;width:229px;background:var(--v4-pn);border-left:1px solid var(--v4-ln2);padding:12px 12px;box-sizing:border-box}
.ve-2-side .shd{display:flex;gap:10px;align-items:center;padding:2px 2px 10px}
.ve-2-side .shd .ic{color:var(--v4-t2);flex:none}
.ve-2-side .shd b{display:block;font:400 17px/1.25 var(--fsr)}.ve-2-side .shd small{display:block;font-size:9.5px;color:var(--v4-t2);margin-top:2px}
.ve-2-side .acol{display:grid;gap:5px;margin:4px 0 6px}
.ve-2-side .acol .v4-pill>span{justify-content:flex-start;padding-left:22px}
.ve-2-cn{display:flex;align-items:center;min-height:38px;border-top:1px solid var(--v4-ln);font-size:11px;gap:4px}
.ve-2-cn .a{width:16px;color:var(--v4-t2)}.ve-2-cn .t{flex:1;font-weight:600}.ve-2-cn .l{font-size:9.5px;color:var(--ve-lk)}
.ve-2-cn .e{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
"""


def _arrow(x1, y1, x2, y2):
    """받는 쪽 화살촉 7dp ≈ 5.5px(MapCanvas.kt 274–289)."""
    h, w = 5.5, 3.0
    if y1 == y2 or x1 != x2:   # 가로로 끝남(꺾인 선도 마지막은 가로)
        sg = 1 if x2 > x1 else -1
        return f'<polygon points="{x2},{y2} {x2 - sg * h},{y2 - w} {x2 - sg * h},{y2 + w}"/>'
    sg = 1 if y2 > y1 else -1
    return f'<polygon points="{x2},{y2} {x2 - w},{y2 - sg * h} {x2 + w},{y2 - sg * h}"/>'


DASHED = {"발견"}   # 메모에 단 각주 = 점선(앱 e.dashed — 이름 없음)


def links_svg(segs, pending=None, w=300, h=546):
    out = []
    for (x1, y1, x2, y2, lab) in segs:
        d = f"M{x1} {y1}" + (f"H{x2}" if y1 == y2 else (f"V{y2}" if x1 == x2 else f"H{(x1 + x2) // 2}V{y2}H{x2}"))
        if lab in DASHED:
            out.append(f'<g class="ft"><path d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.6"/><circle cx="{x2}" cy="{y2}" r="2.6"/></g>')
            continue
        out.append(f'<path d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.6"/>' + _arrow(x1, y1, x2, y2))
        if lab:
            out.append(f'<text x="{(x1 + x2) / 2 + (6 if x1 == x2 else 0)}" y="{(y1 + y2) / 2 + (3 if x1 == x2 else -4)}" text-anchor="{"start" if x1 == x2 else "middle"}">{lab}</text>')
    if pending:
        x1, y1, x2, y2 = pending
        out.append(f'<g class="new"><path d="M{x1} {y1}H{x2}"/><circle cx="{x1}" cy="{y1}" r="2.6"/>{_arrow(x1, y1, x2, y2)}'
                   f'<text class="lb" x="{(x1 + x2) / 2}" y="{y1 - 4}" text-anchor="middle">원인</text></g>')
    return f'<svg class="ve-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}</svg>'


def note(cid, x, y, w, h, kind, text, foot="", seed=1, cls=""):
    tc = torn_clip(14, 1.8, seed, "all")
    return (f'<div class="ve-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{kind}" data-t="{text.split(" — ")[0]}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="ve-2-n" style="clip-path:{tc}"><span class="k">{kind}</span>{text}'
            f'{f"<span class=ft>{foot}</span>" if foot else ""}</div><span class="sel"></span></div>')


def photo(cid, x, y, w, kind, name, role, cls=""):
    h = int(w * .75) + 8 + 18
    return (f'<div class="ve-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{role}" data-t="{name}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="ve-2-p">{art(kind, w - 8, int(w * .75))}<span class="cp">{name}<i>{role}</i></span></div><span class="sel"></span></div>')


def cards_html(on=None, miss=None):
    out = []
    for c in B.CARDS:
        cls = " ".join(x for x, ok in (("on", c[0] == on), ("miss", c[0] == miss)) if ok)
        if c[1] == "note":
            cid, _, x, y, w, h, k, t, _new, foot = c
            out.append(note(cid, x, y, w, h, k, t, foot, seed=int(cid[1]) + 2, cls=cls))
        else:
            cid, _, x, y, w, kind, name, role = c
            if c[0] == miss:
                name, role = "없는 문서", "삭제된 문서"
            out.append(photo(cid, x, y, w, kind, name, role, cls=cls))
    return "".join(out)


def canvas(pending=None, on=None, miss=None, stale=False):
    st = pill("없는 문서 1 · 정리", cls="sm ve-2-stale") if stale else ""
    return ('<div class="ve-2-cv"><div class="ve-2-pins">' + links_svg(list(B.SEGS), pending) + cards_html(on, miss) + '</div>'
            + pill("맞추기", icon="ve2_fit", cls="sm ve-2-fit") + st + '</div>')


def board_top(list_on=False, style="", wide_=False):
    return tbar("추리 보드", small="" if wide_ else PROJECT, lead=None if wide_ else "menu", save="저장됨", right=(("nodes" if list_on else "list"),), style=style)


def acts(title="실버리움", sub="용어", memo=False, miss=False):
    cells = [("편집" if memo else "열기", "pen" if memo else "ve2_open", "", "open"), ("연결", "ve2_link", "pr", "link"),
             ("각주 달기", "ve2_sup", "", "fn"), ("분기 추가", "ve2_branch", "", "br"), ("삭제", "ve2_trash", "", "del")]
    c = "".join(f'<span class="ve-2-ac{(" " + k) if k else ""}{" off" if (miss and a != "del") else ""}" data-b="{a}">{ic(i, 16, 1.5)}<span>{n}</span></span>' for n, i, k, a in cells)
    return f'<div class="v4-pn ve-2-acts"><div class="hd"><span class="tt">{title}</span><i>{sub}</i></div><div class="rw">{c}</div></div>'


RELS = ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"]


def rel_sheet(a="실버리움", b="리안", hidden=False):
    chips = "".join(pill(s, cls="sm", attrs=f'data-rel="{s}"') for s in RELS)
    return (f'<div class="v4-pn v4-sheet ve-2-sheet ve-2-rels"{" hidden" if hidden else ""}><span class="hdl"></span>' + sheet_head("추리 보드", "관계 연결")
            + f'<div class="ve-2-pair">{a}<i>→</i>{b}</div>'
            + f'<div class="ve-2-q">{a}에게 {b}은…\n위키 문서의 「관계」에도 같이 저장돼요.</div>'
            + '<div class="v4-in pri" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="ph0" data-v>예: 스승</span></div>'
            + f'<div class="ve-2-chips">{chips}</div>'
            + f'<div class="ve-2-ft"><span class="ve-2-tb" data-b="bare">이름 없이 연결</span>{pill("저장", "pr", attrs="data-b=save")}</div></div>')


def board_live():
    body = wrap(board_top() + canvas(pending=B.PENDING)
                + pill("노드 추가", "pr", icon="plus", cls="ve-2-fab ve-2-addb")
                + acts().replace('class="v4-pn ve-2-acts"', 'hidden class="v4-pn ve-2-acts"', 1)
                + toast("「실버리움」과 연결할 노드를 누르세요", action="취소", cls="ve-2-hint ac").replace('class="v4-toast', 'hidden class="v4-toast', 1)
                + '<div class="v4-dim ve-2-dimin" hidden></div>' + rel_sheet(hidden=True))
    return fig(body, cls="ve-2-blive mv",
               label="① 기본 — 고르기 · 연결 · 관계 연결 시트 (눌러 보기)",
               sub="판 = 숯빛 #1c1c1e, 쪽지 = 찢긴 회백 종이 #E9E6DF, 문서 노드 = 흰 테 사진 #F5F4F0, 선 = 앱 그대로 관계 실선 + 받는 쪽 화살촉 · 메모 각주 점선(MapCanvas.kt 245–290), 색 = 앱 subtle 라일락, 끝에 단서판 원 하나 더함, 관계 이름 = 앱 link 9.5px. 장미창 · 핀 · 비네팅 없음. 화면에 들어오면 쪽지 · 사진이 위 6dp에서 내려앉는다(ve.pin 200ms · 40ms 간격 · 그림자가 함께 생김). "
                   "「실버리움」을 누르면 2px 들리며 앱 보라 테, 아래 막대(열기 · 연결(주) · 각주 달기 · 분기 추가 · 삭제, NodesScreen.kt 421–426) → 「연결」 → 위 괘선 사이 안내(가운데 마름모 = 앱 보라, 앱 LinkBanner의 보라 테 자리) + 취소 → "
                   "「리안」 → 선이 그어지고(ve.dash 450ms) 「관계 연결」 시트(2단 머리, mindmap Dialogs.kt 128–161). 칩 고름 = 앱 subtle 라일락 테 · 이름 칸 포커스 = M3 기본 primary(이 칸은 accentTextFieldColors 없음, Dialogs.kt 141). 「저장」 · 「이름 없이 연결」 → 선 위 이름. " + replay())


def board_menu():
    body = wrap(board_top() + canvas(on="c4") + acts("자물쇠는 처음부터 잠겨 있었다.", "메모", memo=True))
    return fig(body, label="② 메뉴 자리 — 고른 노드 아래 막대(메모를 고름)",
               sub="앱 추리 보드에는 드롭다운 메뉴가 없다(⋮ 「이름 변경」은 조사 노트 보드에만, NodesScreen.kt 438–450). 노드의 할 일 메뉴는 이 아래 막대. "
                   "메모를 고르면 첫 칸이 「열기」 대신 「편집」(NodesScreen.kt 421), 고른 쪽지 = 보라 테 + 2px 들림, 노드를 고른 동안 「노드 추가」는 막대에 자리를 내준다(앱 그대로). "
                   "막대 = 판 #1a1a1a + 1px 테 · 머리 명조 13px + 종류 9.5px · 칸 46px(56dp) · 주 칸 「연결」 = 아이보리 면(앱 primary 자리).")


def add_sheet(hidden=False):
    rows_ = (r_("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 7)", icon="ve2_file", cls="tap", attrs='data-s="docs"', two=True)
             + r_("메모", "자유롭게 적는 글 상자", icon="ve2_note", cls="tap")
             + r_("분기", "이야기가 갈라지는 자리", icon="ve2_branch", cls="tap"))
    return (f'<div class="v4-pn v4-sheet ve-2-sheet ve-2-adds"{" hidden" if hidden else ""}><span class="hdl"></span>{sheet_head("추리 보드", "노드 추가")}'
            f'<div style="margin-top:8px">{rows_}</div></div>')


def pick_sheet(hidden=True):
    def pr(t, s, icon):
        ck = '<span class="ve-2-ck"></span>'
        return (f'<div class="ve-2-r tap" data-ck>{ck}<span class="ico">{ic(icon, 17, 1.5)}</span>'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span></div>')
    lst = ('<div class="ve-2-gl">원고</div>' + pr("2장 · 연회 다음 날", "장", "ve2_hist")
           + '<div class="ve-2-gl">인물</div>' + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person") + pr("왕비 엘리너", "연회를 연 왕비.", "person")
           + '<div class="ve-2-gl">장소</div>' + pr("동쪽 회랑", "식기장으로 이어지는 복도.", "place"))
    return ('<div class="v4-pn v4-sheet ve-2-sheet ve-2-picks" style="top:96px"' + (" hidden" if hidden else "") + '>'
            '<span class="hdl"></span><div style="display:flex;align-items:center"><div style="flex:1">' + sheet_head("추리 보드", "문서 노드") + '</div>'
            + '<span class="ve-2-tb" data-all>전체 선택</span></div>'
            + f'<div class="v4-in ve-2-find" style="margin-top:8px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
            + f'<div class="ve-2-pick">{lst}</div>'
            + '<div style="position:absolute;left:16px;right:16px;bottom:14px;display:flex;justify-content:flex-end;gap:8px">'
            + pill("취소", attrs="data-b=x") + pill('<span data-addl>추가</span>', "pr", cls="off", attrs="data-b=add") + '</div></div>')


def board_sheet():
    body = wrap(board_top() + canvas() + '<div class="v4-dim ve-2-dimmv"></div>'
                + add_sheet().replace('ve-2-adds"', 've-2-adds ve-2-upmv"', 1) + pick_sheet())
    return fig(body, cls="mv ve-2-bsheet",
               label="③ 시트 — 노드 추가 → 문서 노드 고르기 (눌러 보기)",
               sub="「노드 추가」 시트(2단 머리 「추리 보드 / 노드 추가」 · 줄 셋, 글은 앱 그대로 mindmap Dialogs.kt 199–218) → 「문서 노드」 → 큰 시트: 「전체 선택 ↔ 선택 해제」 · 「문서 이름 검색」 · 묶음 이름 · 줄 46px(맨 앞 체크 = 앱 보라, 줄 전체를 누름). "
                   "아래 「취소」 · 「추가」(아무것도 안 고르면 끔) → 고르면 「N개 추가」(Dialogs.kt 252–301). 「N개 추가」를 누르면 새 쪽지가 판에 내려앉는다(앱 그대로 판 위에 놓이는 순간 — ve.pin). 오름 300ms. " + replay())


def board_confirm():
    d = dlg("「식기장」 노드를 제거할까요?", "추리 보드에서만 제거돼요. 문서와 위키 관계는 그대로 남고, 다시 추가하면 관계 선도 돌아와요.", ok="제거")
    d = d.replace('class="v4-pn v4-dlg ve-2-dlg"', 'class="v4-pn v4-dlg ve-2-dlg ve-2-dlgmv"', 1)
    body = wrap(board_top() + canvas(on="c3") + '<div class="v4-dim ve-2-dimmv"></div>' + d)
    return fig(body, cls="mv", label="④ 확인 창 — 「삭제」 → 문서 노드 제거",
               sub="문서 노드는 「제거」, 메모 · 분기는 「이 메모를 삭제할까요?」 + 「삭제」, 지워진 문서는 「삭제」(NodesScreen.kt 617–639 — 글 그대로). "
                   "판 + 세리프 제목 15px(붓질 띠 없음) · 글 11px · 취소 / 제거(붉은 글, 오른쪽 아래 — 앱 ConfirmDialog 자리). 덮개 검정 32%. 들어옴 ve.dialog 250ms · 나감 150ms. " + replay())


def board_empty():
    em = empty_("빈 추리 보드예요", "문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요. 빈 곳을 길게 누르면 메모를 붙일 수 있어요.",
                action=pill("문서로 시작", "pr"))
    body = wrap(board_top() + f'<div class="ve-2-cv"><div style="position:absolute;left:0;right:0;top:120px">{em}</div></div>'
                + pill("노드 추가", "pr", icon="plus", cls="ve-2-fab"))
    return fig(body, label="⑤ 빈 상태 — 문서는 있고 노드는 없음",
               sub="앱 EmptyHint(NodesScreen.kt 683–718) 그대로: 제목 「빈 추리 보드예요」 + 글 + 「문서로 시작」(주 단추 = 아이보리 육각 알약). 문서가 없으면 「위키로 가기」(보조 알약), 읽기 전용이면 글만. "
                   "숯빛 판 + 앱 점 격자 그대로, 쪽지 · 선 · 그림을 지어 넣지 않는다.")


def board_light():
    body = wrap(board_top() + canvas(miss="c3", stale=True) + pill("노드 추가", "pr", icon="plus", cls="ve-2-fab"))
    return fig(body, dark=False, label="⑥ 밝게 — 없는 문서 1 · 정리",
               sub="밝게 판 = 옅은 회갈 #DDDBD5(이 모듈에서 정함 — 브리프에 없음), 쪽지는 흰 찢긴 종이 #FCFCFC · 사진 테 #FFFFFF로 바꿔 판과 떨어져 보이게. 선 rgba(32,32,32,.55) · 이름 #646464. "
                   "지워진 문서 노드 = 「없는 문서 · 삭제된 문서」(MapLogic.kt 151–154) 55% + 점선 테. 위 왼쪽 「없는 문서 1 · 정리」 · 오른쪽 「맞추기」(NodesScreen.kt 515–537). 주 단추는 밝게에서 먹 알약 + 아이보리 글.")


def board_wide():
    conn = (f'<div class="ve-2-cn"><span class="a">→</span><span class="t">리안</span><span class="l">원인</span>'
            f'<span class="e" aria-label="관계 이름 수정">{ic("ve2_edit", 15, 1.5)}</span></div>')
    side = ('<div class="ve-2-side">'
            + f'<div class="shd">{ic("term", 22, 1.4)}<span><b>실버리움</b><small>용어 · 위키 문서</small></span></div>'
            + '<div class="acol">' + pill("열기", icon="ve2_open", cls="wd") + pill("연결", "pr", icon="ve2_link", cls="wd") + pill("각주 달기", icon="ve2_sup", cls="wd")
            + pill("분기 추가", icon="ve2_branch", cls="wd") + pill("삭제", icon="ve2_trash", cls="wd") + '</div>'
            + '<div class="ve-2-gl">연결 1</div>' + conn + '</div>')
    body = wrap(rail("추리 보드") + board_top(style="top:0;left:213px;right:229px", wide_=True)
                + '<div class="ve-2-cv" style="top:50px;left:213px;right:229px">'
                + '<div style="position:absolute;left:14px;top:34px;transform:scale(.78);transform-origin:0 0">'
                + links_svg(list(B.SEGS) + [(142, 408, 166, 408, "원인")]) + cards_html(on="c6") + '</div>'
                + pill("맞추기", icon="ve2_fit", cls="sm ve-2-fit") + pill("노드 추가", "pr", icon="plus", cls="ve-2-fab") + '</div>'
                + side)
    return wfig(body, h=520, w=750, label="⑦ 펼친 화면 — 레일 패널 + 판 + 오른쪽 칸 · 980dp",
                sub="폭 980dp: 오른쪽 칸은 판 자리(패널 280dp를 뺀 칸)가 700dp 이상일 때만(NodesScreen.kt 115 · 432) — 840dp에서는 칸 없이 아래 막대(②). 오른쪽 칸 300dp(NodesScreen.kt 561). "
                    "레일 지금 「추리 보드」 = 원 고리 + 남청 빛 꼬리. 오른쪽 칸 = 앱 SidePane 그대로(NodesScreen.kt 786–857): 아이콘 · 제목 · 종류 → 할 일 다섯(주 = 아이보리 알약, 나머지 = 먹 알약 38px) → 「연결 1」 → 「→ 리안 · 원인(앱 link) · 연필」. 고른 노드 보라 테.")


def board_spec():
    def mini(cls, label, photo_=False):
        inner = (f'<span class="ve-2-p" style="padding:3px 3px 0"><span style="display:block;height:30px;background:#9a958c"></span><span class="cp" style="font-size:9px">식기장</span></span>' if photo_
                 else f'<span class="ve-2-n" style="padding:6px;font-size:9px;clip-path:{torn_clip(8, 1.5, 3, "all")}">메모</span>')
        return (f'<span class="cell"><span style="position:relative;display:block;width:60px;height:56px">'
                f'<span class="ve-2-c {cls}" style="left:4px;top:5px;width:52px;height:46px">{inner}<span class="sel"></span></span>'
                f'</span><span class="cap">{label}</span></span>')
    nodes = mini("", "쪽지") + mini("", "사진", True) + mini("on", "고름 · 보라") + mini("miss", "없는 문서", True)
    cell = lambda cls, n, i, cap: f'<span class="cell" style="width:52px"><span class="ve-2-ac {cls}" style="width:52px;flex:none">{ic(i, 16, 1.5)}<span>{n}</span></span><span class="cap">{cap}</span></span>'
    cells = cell("", "열기", "ve2_open", "기본") + cell("prs", "열기", "ve2_open", "눌림") + cell("pr", "연결", "ve2_link", "주") + cell("off", "연결", "ve2_link", "끔")
    cks = ('<span class="cell"><span class="ve-2-ck"></span><span class="cap">끔</span></span>'
           f'<span class="cell"><span class="ve-2-ck on">{ic("ve2_check", 13, 2.2)}</span><span class="cap">켬 · 보라</span></span>')
    thread = ('<svg width="270" height="26" viewBox="0 0 270 26" class="ve-2-ln" style="position:static"><path d="M8 16H140"/><circle cx="8" cy="16" r="2.6"/><polygon points="140,16 134.5,13 134.5,19"/><text x="74" y="12" text-anchor="middle">용의</text>'
              '<g class="ft"><path d="M160 16H262"/><circle cx="160" cy="16" r="2.6"/><circle cx="262" cy="16" r="2.6"/></g><text x="211" y="12" text-anchor="middle" style="fill:var(--v4-t2);font-weight:400">각주 · 분기</text></svg>')
    inner = ('<div class="sl">노드 — 쪽지 · 사진 폭 118~128px(150~160dp) · 글 11px · 종류 9px</div><div class="sr" style="background:var(--ve-board);padding:6px;border-radius:4px">' + nodes + '</div>'
             + '<div class="sl">선 — 관계 = 실선 1.5dp + 받는 쪽 화살촉 7dp + 보내는 쪽 원 3.3dp · 각주 · 분기 = 점선 5/4dp + 양 끝 원 · 색 = 앱 subtle · 이름 = 앱 link 12sp</div><div style="background:var(--ve-board);border-radius:4px">' + thread + '</div>'
             + '<div class="sl">아래 막대 칸 — 46px(56dp) · 글 9.5px(12sp)</div><div class="sr">' + cells + '</div>'
             + '<div class="sl">체크 상자 18px(줄 전체 46px가 누르는 자리)</div><div class="sr">' + cks + '</div>'
             + '<div class="sl">관계 칩 — 36px · 고름 = 앱 subtle 라일락 테 + 면</div><div class="sr">' + pill("스승", cls="sm") + pill("원인", cls="sm sub") + pill("결과", cls="sm prs") + '</div>'
             + '<div class="sl">불러오는 중 — 앱 그대로 원형 진행(판 가운데)</div><span class="ve-2-load"><i></i>불러오는 중</span>')
    return spec(inner, "⑧ 추리 보드 부품 상태 — 기본 · 눌림 · 고름 · 끔 · 오류(없는 문서) · 불러오는 중",
                "고르면 보라 테 120ms + 2px 들림 140ms. 판에는 늘 도는 움직임 없음(진행 원은 불러오는 동안만).")


BD_REF = [
    ("판", "숯빛 #1c1c1e(밝게 #DDDBD5) · 무늬 · 비네팅 없음", "단서판 — 1(한 화면 부품, 보드에만)", "판 자리 · 맞추기 · 없는 문서 정리 · 끌기 · 확대"),
    ("노드", "메모 = 찢긴 회백 쪽지 #E9E6DF(분기 = 앱 마름모 그대로) / 문서 = 흰 테 사진 + 이름 · 종류", "단서판 찢긴 종이 · 흰 테 사진 — 1", "노드 종류 · 제목 · 종류 글 · 없는 문서(MapLogic.kt 151–154)"),
    ("선", "앱 선 + 끝에 원(관계 = 보내는 쪽, 각주 = 양 끝) · 판 = 숯빛 + 앱 점 격자", "단서판 끈 끝 원 — 1", "관계 실선 + 화살촉 · 각주 · 분기 점선 · 색 subtle · 이름 link(MapCanvas.kt 216–290 · 533–541) · 새 선 순간(앱 은 줄 900ms)"),
    ("고른 노드", "앱 보라 테 1.5px + 2px 들림", "—(앱 색)", "고른 노드 보라"),
    ("아래 막대", "판 + 칸 다섯 46px, 주 「연결」 = 아이보리 면", "육각 알약 주 = 아이보리 — 5", "열기(메모 = 편집) · 연결 · 각주 달기 · 분기 추가 · 삭제(NodesScreen.kt 421–426)"),
    ("연결 안내", "괘선 사이 알림, 가운데 마름모 = 앱 보라 + 취소", "괘선 사이 알림 — 4", "「「…」과 연결할 노드를 누르세요」 + 취소(NodesScreen.kt 721–733)"),
    ("시트(관계 연결 · 노드 추가 · 문서 노드)", "판 + 2단 머리(띠 없음) · 칩 = 육각 알약(고름 = 앱 subtle) · 체크 = 보라", "2단 머리 — 5 · 육각 알약 — 5", "글 · 칩 여덟 · 순서 · 체크 맨 앞 · 「N개 추가」(mindmap Dialogs.kt 128–301)"),
    ("확인 창", "판 + 세리프 제목 · 취소 / 제거", "—(붓질 띠는 이 변형 공통 넷에 없음)", "제목 · 글 · 단추 글(NodesScreen.kt 617–645)"),
    ("빈 상태", "앱 EmptyState + 「문서로 시작」 알약", "—", "네 갈래 글(NodesScreen.kt 683–718)"),
    ("펼친 화면", "레일 패널 + 오른쪽 칸(알약 다섯 · 연결 줄)", "캐릭터 레일 — 1 · 2단 머리 — 5", "오른쪽 칸 구성 · 700dp 조건(NodesScreen.kt 115 · 432 · 786–857)"),
]
BD_SPEC = [
    ("판", "—", "#1c1c1e / #DDDBD5", "늘 도는 움직임 없음"),
    ("쪽지 · 사진", "150~160dp · 글 14sp · 종류 11sp · 사진 테 5dp · 찢긴 가장자리 2.3dp", "쪽지 #E9E6DF(밝게 #FCFCFC) · 사진 테 #F5F4F0(밝게 #FFF) · 그림자 0 2 1 / 55% + 1 5 8 / 35%", "ve.pin 위 6dp → 0 + 그림자 200ms cubic-bezier(.05,.7,.1,1) · 판에 들어올 때 40ms 간격(최대 5) · 새 노드 하나씩"),
    ("선", "실선 1.5dp · 화살촉 7dp · 각주 점선 5/4dp · 끝 원 3.3dp · 이름 12sp", "앱 subtle #BDB6CF / #6E6491 · 이름 link · 점 격자 24dp", "ve.dash 새 선 그어짐 450ms 표준(앱 은 줄 900ms 그대로 겹침)"),
    ("고름", "테 2dp · 들림 2dp", "앱 보라 #C4B8F4 / #4B3AA6", "테 120ms · 들림 140ms 표준"),
    ("아래 막대", "칸 56dp · 글 12sp · 아이콘 20dp", "판 #1a1a1a + 1dp 테 · 주 칸 아이보리", "눌림 면 +8% · 끔 38%"),
    ("시트", "손잡이 40×4dp · 2단 머리 · 줄 58dp · 체크 22dp · 칩 46dp", "판 · 체크 보라 · 칩 고름 #BDB6CF / #6E6491 테 + #24212E / #EFECF6 면", "ve.sheet 300 / 200ms · 덮개 200 / 150ms"),
    ("확인 창", "제목 19sp 명조 · 알약 48dp", "판 + 1dp 테", "ve.dialog 250 / 150ms"),
    ("동작 줄이기", "—", "—", "쪽지 내려앉음 · 시트 · 창 = 투명도 150ms, 선 그어짐 = 즉시"),
]
BD_REVIEW = [
    ("사용성", "누르는 크기", "막대 칸 46px · 알약 36~42px · 연필 · 아이콘 38px · 체크 줄 46px(상자 18px는 줄 전체가 자리)", "하한 지킴"),
    ("사용성", "흐름", "앱 그대로(관계 연결 = 시트 · 메모 「편집」 · 문서 고르기 검색 칸 · 위험 단추 = 막대 맨 오른쪽 · 창 오른쪽 아래)", ""),
    ("사용성", "대비", "쪽지 위 #202020 13.4:1 · 종류 #646464 4.8:1 · 판 위 선 이름 #b4b4b4 8.3:1 · 밝게 판 위 #646464 4.6:1", "밝게 선 이름은 하한 근처 → 판 색 테두리 3px로 받침"),
    ("사용성", "동작 줄이기", "쪽지 · 시트 · 창 = 투명도 150ms, 새 선 = 즉시", ""),
    ("난잡함", "장식 종류(폰 하나)", "3: 2단 머리 · 단서판 노드 · 선 끝 원(+ 육각 알약)", "단서판 부품은 이 구역에만"),
    ("난잡함", "강조색 자리(폰 하나)", "금 0 · 남청 0(오른쪽 칸 관계 이름 1 = 앱 link) · 보라 1–2(고른 노드 · 안내 마름모 · 체크)", ""),
]
CSS += BOARD_CSS

# ═════════════════════ 위키 (아래에서 채움) ═════════════════════
WIKI_CSS = r"""
/* ═════ 위키 — 기록 · 신문 문법: 목록은 먹, 문서 본문은 흰 종이 + 짙은 머리 띠(분류만) ═════ */
.ve-2-pg2{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:4px 13px 0}
.ve-2-chipr{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;margin:10px -13px 10px;padding:0 13px}
.ve-2-chipr::-webkit-scrollbar{display:none}
.ve-2-chipr .v4-pill>span{gap:5px;padding:0 13px}
.ve-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ve-2-card{min-height:118px;padding:9px 9px 7px;display:flex;flex-direction:column;gap:3px;background:var(--v4-pn);border:1px solid var(--v4-ln);cursor:pointer;box-sizing:border-box;border-radius:3px}
.ve-2-card:active,.ve-2-card.prs{background:var(--ve-high)}
.ve-2-card .hd{display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--v4-t2)}
.ve-2-card .ti{display:flex;align-items:center;gap:3px;font:400 13.5px/1.3 var(--fsr);color:var(--v4-t1);margin-top:2px}
.ve-2-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-card .ds{font-size:11px;line-height:1.4;color:var(--v4-t2);height:31px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.ve-2-card .af{display:flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t2);height:15px;margin-top:auto}
.ve-2-pt{flex:none;line-height:0;box-shadow:0 0 0 1px var(--v4-ln2);border-radius:50%;overflow:hidden}
.ve-2-pt svg.art{display:block}
.ve-2-bdg{flex:none;width:25px;height:25px;display:grid;place-items:center;border:1px solid var(--v4-ln2);border-radius:50%;color:var(--v4-t2);box-sizing:border-box}
.ve-2-fav{color:var(--ve-gold);flex:none;display:inline-grid}
.ve-2-wempty{grid-column:1/-1;padding:30px 0 0}
/* 종이 — 짙은 머리 띠(분류) + 흰 몸. 종이 안은 언제나 밝게 토큰 */
.ve-2-paper{position:absolute;left:8px;right:8px;top:80px;bottom:0;display:flex;flex-direction:column;box-shadow:0 0 0 1px rgba(255,255,255,.08),0 8px 22px rgba(0,0,0,.5)}
.ph.lt .ve-2-paper{box-shadow:0 0 0 1px rgba(0,0,0,.12),0 4px 14px rgba(0,0,0,.08)}
.ve-2-paper>.hb{flex:none;display:flex;align-items:center;gap:8px;height:30px;padding:0 12px;background:#283152;color:#EEEEEE;font:600 11px/1 var(--fsr);letter-spacing:.06em}
.ve-2-paper>.hb .bx{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #B9C3E0;color:#B9C3E0}
.ve-2-paper>.hb .et{margin-left:auto;font:600 10px var(--fs);letter-spacing:0;color:#B9C3E0}
.ve-2-paper>.bd{flex:1;min-height:0;overflow:hidden;background:#FCFCFC;padding:12px 13px 0;
  --v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.28);--v4-pn:#FCFCFC;
  --ve-lk:#3A4A8C;--ve-gold:#76685A;--ve-gline:#A08F7C;--ve-ac:#4B3AA6;--ve-sub:#6E6491;--ve-mc:#F4F1EA;--ve-ctl:#7a7a7a;color:#202020}
.ph.lt .ve-2-paper>.bd{background:#FFFFFF}
.mv.go .ve-2-paper>.hb{animation:ve2-band .3s cubic-bezier(.05,.7,.1,1) both}
.mv.go .ve-2-paper>.bd{animation:ve2-body .3s cubic-bezier(.05,.7,.1,1) 90ms both}
.ve-2-head{display:flex;gap:12px;align-items:flex-start}
.ve-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.ve-2-head h3{margin:0;word-break:keep-all;display:flex;align-items:center;gap:5px;font:400 21px/1.25 var(--fd);color:var(--v4-t1)}
.ve-2-sb{font-size:11.5px;line-height:1.45;color:var(--v4-t2)}
.ve-2-aff{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:var(--v4-t2)}
.ve-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.ve-2-tag{font-size:9.5px;color:var(--ve-sub);border:1px solid rgba(110,100,145,.6);padding:2px 9px;border-radius:999px}
.ve-2-ib{position:relative;border:1px solid var(--v4-ln);margin-top:12px;background:var(--v4-pn);border-radius:3px;overflow:hidden}
.ve-2-ib::before{content:"";position:absolute;left:0;right:0;top:0;height:1.6px;background:var(--ve-gline);z-index:1}
.ve-2-ib .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid var(--v4-ln);font-size:11px;color:var(--v4-t1)}
.ve-2-ib .r:first-of-type{border-top:0}
.ve-2-ib .r.lkr{min-height:38px}
.ve-2-ib .r i{font-style:normal;font-size:9.5px;color:var(--v4-t2);width:66px;flex:none}
.ve-2-ibh{display:flex;align-items:center;gap:9px;padding:9px 11px;background:var(--ve-mc);border-bottom:1px solid var(--v4-ln)}
.ve-2-ibh b{display:block;font:400 15px/1.25 var(--fd);color:var(--v4-t1)}
.ve-2-ibh small{display:block;font:600 10px var(--fsr);color:var(--ve-gold);margin-top:1px}
.ve-2-ibh .bx{width:28px;height:28px;display:grid;place-items:center;border:1px solid var(--ve-gold);border-radius:50%;color:var(--ve-gold);flex:none}
.ve-2-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;border-bottom:1px solid var(--v4-ln2);font:400 16px/1.3 var(--fsr);color:var(--v4-t1)}
.ve-2-sec .no{margin-right:7px}.ve-2-sec .tx{flex:1}
.ve-2-sec .fo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);margin-right:-8px}
.ve-2-pp{font-size:12px;line-height:1.65;color:var(--v4-t1);margin:8px 0 0}
.ve-2-fn{color:var(--ve-lk);font-size:9px;vertical-align:super;font-weight:600}
.ve-2-h{font:400 16px/1.3 var(--fsr);color:var(--v4-t1);margin:16px 0 4px}
.ve-2-h.s{font-size:13px;color:var(--v4-t2);margin-top:10px}
.ve-2-h:first-child{margin-top:4px}
.ve-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:var(--v4-t1);padding:6px 0;border-top:1px solid var(--v4-ln)}
.ve-2-fl b{color:var(--ve-lk);font-weight:600;width:30px;flex:none}
.ve-2-rl{display:flex;align-items:center;min-height:38px;border-top:1px solid var(--v4-ln);gap:10px;cursor:pointer}
.ve-2-rl .n{flex:1;font:400 12.5px var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-2-rl .l{font-size:11px;color:var(--ve-lk)}
.ve-2-ev{display:flex;gap:8px;min-height:38px;border-top:1px solid var(--v4-ln);padding:7px 0;align-items:flex-start;box-sizing:border-box}
.ve-2-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:var(--ve-gold);line-height:1.4}
.ve-2-ev .n{font:400 12.5px/1.3 var(--fsr);color:var(--v4-t1)}
.ve-2-ev .n small{display:block;font:10px var(--fs);color:var(--v4-t2);margin-top:2px}
.ve-2-wcols{display:flex;gap:0;flex:1;min-height:0;background:#FCFCFC}
.ve-2-wcols>.l{flex:1;min-width:0;padding:14px 16px 0;overflow:hidden}
.ve-2-wcols>.r{width:196px;flex:none;border-left:1px solid var(--v4-ln);padding:12px 12px 0;overflow:hidden;box-sizing:border-box}
.ve-2-wcols>.r .ve-2-ib{margin-top:0}
/* 새 문서 시트 — 분류 = 글만 있는 여섯 칸(앱 KindCapsule) */
.ve-2-kc{display:flex;gap:2px;padding:3px;background:var(--ve-off);margin-top:10px;clip-path:polygon(12px 0,calc(100% - 12px) 0,100% 50%,calc(100% - 12px) 100%,12px 100%,0 50%)}
.ve-2-kc span{flex:1;min-height:32px;display:flex;padding:1px;cursor:pointer;clip-path:polygon(8px 0,calc(100% - 8px) 0,100% 50%,calc(100% - 8px) 100%,8px 100%,0 50%)}
.ve-2-kc span i{flex:1;display:grid;place-items:center;font-style:normal;font-size:10.5px;font-weight:600;color:var(--v4-t2);white-space:nowrap;clip-path:polygon(7.5px 0,calc(100% - 7.5px) 0,100% 50%,calc(100% - 7.5px) 100%,7.5px 100%,0 50%)}
.ve-2-kc span.on{background:var(--ve-ctl)}.ve-2-kc span.on i{background:var(--v4-pn);color:var(--v4-t1)}
.ve-2-af{display:flex;align-items:center;min-height:44px;border:1px solid var(--ve-ctl);padding:4px 6px 4px 12px;box-sizing:border-box;background:var(--v4-in);margin-top:13px;cursor:pointer}
.ve-2-af .c{flex:1}.ve-2-af small{display:block;font-size:9px;color:var(--v4-t2)}.ve-2-af span{display:block;font-size:11.5px;color:var(--v4-t2)}
.ve-2-af .ic{color:var(--v4-t2)}
.ve-2-nds{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none}.ve-2-nds::-webkit-scrollbar{display:none}
.ve-2-btns{display:flex;gap:8px;margin-top:16px}.ve-2-btns>.v4-pill{flex:1}.ve-2-btns>.v4-pill>span{width:100%;box-sizing:border-box}
"""

PAGES, CATS, CAT_NAME, CAT_IC, INFO = W.PAGES, W.CATS, W.CAT_NAME, W.CAT_IC, W.INFO


def wportrait(kind, px):
    return f'<span class="ve-2-pt">{art(kind, px, px)}</span>'


def wbadge(cat, px=25, isz=14):
    return f'<span class="ve-2-bdg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.5)}</span>'


def fav(sz=12):
    return f'<span class="ve-2-fav">{ic("ve2_starf", sz, 1.2)}</span>'


def wcard(p):
    title, cat, pic, fv, desc, aff = p
    lead = wportrait(pic, 23) if pic else wbadge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="ve-2-card" data-k="{cat}"><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav(11) if fv else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def wchips(sel=None, zero=False):
    n = {c: (0 if zero else sum(1 for p in PAGES if p[1] == c)) for c, _ in CATS}
    out = [pill(f"전체 {0 if zero else len(PAGES)}", cls="sm" + (" sub" if sel is None else ""), attrs='data-c="all"')]
    for c, name in CATS:
        out.append(pill(f"{name} {n[c]}", icon=CAT_IC[c], cls="sm" + (" sub" if sel == c else ""), attrs=f'data-c="{c}"'))
    return '<div class="ve-2-chipr">' + "".join(out) + "</div>"


def wiki_top():
    return tbar("위키", small=PROJECT, lead="menu", save="저장됨")


def wiki_list_body(sel=None):
    cards = "".join(wcard(p) for p in PAGES if sel is None or p[1] == sel)
    return wrap(wiki_top() + '<div class="ve-2-pg2">' + f'<div class="v4-in ve-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
                + wchips(sel) + f'<div class="ve-2-grid">{cards}<div class="ve-2-wempty" hidden></div></div></div>'
                + pill('<b class="ve-2-fbl" style="font-weight:400">새 문서</b>', "pr", icon="plus", cls="ve-2-fab"))


def wiki_list():
    return fig(wiki_list_body(), cls="ve-2-wlist",
               label="① 기본 — 위키 목록 · 분류 칩으로 거르기 (눌러 보기)",
               sub="목록은 먹 그대로(기록 · 신문 종이는 문서 본문에만). 찾기 칸 「이름 · 본문 검색」 → 분류 칩 = 육각 알약 36px(아이콘 + 「인물 4」), 고름 = 앱 subtle 라일락 1dp 테 + 옅은 면(WikiListScreen.kt 124–137, AccentColors.kt 43–61) → 카드 두 칸(폭 ÷ 168dp, 판 #1a1a1a + 1px 테, 118px). "
                   "칩을 누르면 그 분류만 남고 단추가 「새 인물 문서」로, 고른 칩을 다시 누르면 전체(앱 그대로). 「국가 0」 → 빈 상태. ★ = 앱 금 즐겨찾기.")


def doc_top(save="저장됨", locked=True, hook=False, style="", lead="back"):
    more = ("ve2_more", "", 'data-w="menu"') if hook else "ve2_more"
    return tbar("에드먼드 그레이", small="위키 · 인물", lead=lead, save=save,
                right=(("ve2_starf", "gold"), (("lock", "ac") if locked else "unlock"), more), style=style)


def whead():
    return ('<div class="ve-2-head">' + wportrait("butler", 55)
            + '<div class="col"><h3>에드먼드 그레이' + fav(14) + '</h3>'
            + '<div class="ve-2-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="ve-2-aff">{ic("shield", 14, 1.5)}소속 <span class="ve-2-lk" style="font-weight:600">궁전 시종단</span></div>'
            + '<div class="ve-2-tags"><span class="ve-2-tag">#집사</span><span class="ve-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = (f'<div class="ve-2-ibh"><span class="bx">{ic("person", 15, 1.5)}</span>'
             '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r{" lkr" if lk else ""}"><i>{k}</i>'
                + (f'<span class="ve-2-lk" style="font-weight:600">{v}</span>' if lk else v) + '</div>' for k, v, lk in rows)
    return f'<div class="ve-2-ib">{h}{r}</div>'


def section(no, title):
    return (f'<div class="ve-2-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fo">{ic("ve2_fold", 16, 1.5)}</span></div>')


P1 = ('서른 해째 <span class="ve-2-lk">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="ve-2-fn">[1]</span>')


def paper(inner, cat="person", style="", raw=False):
    """기록 · 신문 종이: 짙은 머리 띠(분류 아이콘 + 분류 이름만 — 앱 위 막대 「위키 · 인물」의 분류, 제목은 되풀이하지 않음) + 흰 몸."""
    hb = f'<div class="hb"><span class="bx">{ic(CAT_IC[cat], 12, 1.5)}</span>{CAT_NAME[cat]}</div>'
    body = inner if raw else f'<div class="bd">{inner}</div>'
    st = f' style="{style}"' if style else ""
    return f'<div class="ve-2-paper"{st}>{hb}{body}</div>'


def doc_body():
    return (whead() + infobox() + section(1, "개요") + f'<p class="ve-2-pp">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="ve-2-pp">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p>')


def wmenu():
    return ('<div class="v4-pn ve-2-menu ve-2-wm" style="right:6px;top:70px;width:184px" hidden>'
            + mi("추리 보드에서 보기", "nodes") + mi("프로필 변경", "ve2_acct") + mi("분류 변경", "ve2_cat")
            + mi("보관", "ve2_box") + mi("삭제", "ve2_trash", "dg") + '</div>')


def doc_view():
    b = wrap(doc_top(hook=True) + paper(doc_body()) + wmenu())
    return fig(b, cls="ve-2-wdoc mv",
               label="② 메뉴 — 인물 문서(잠김) · 종이가 펼쳐짐 · ⋮ (눌러 보기)",
               sub="문서 본문 = 흰 종이 #FCFCFC(좌우 6dp 먹이 보임) + 짙은 머리 띠 #283152: 분류 아이콘 + 「인물」만(앱 위 막대 「위키 · 인물」에 있는 글, 제목 되풀이 없음). 종이 안은 언제나 밝게 토큰(글 #202020 · link #3A4A8C · 금 #76685A). "
                   "열릴 때 띠가 위에서 그어지고 몸이 90ms 늦게 내려온다(ve.unfold 300ms). 위 막대: ← · 「위키 · 인물」 / 제목 · 저장됨 · ★(앱 금) · 잠김 자물쇠(앱 보라) · ⋮(PageDetailScreen.kt 373–390). "
                   "⋮ → 메뉴(줄 38px · 150ms): 추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(붉은 글, PageDetailScreen.kt 395–420). " + replay())


def new_doc_sheet():
    slots = "".join(f'<span class="{"on" if c == "person" else ""}" data-k="{c}" role="tab"><i>{name}</i></span>' for c, name in CATS)
    return ('<div class="v4-pn v4-sheet ve-2-sheet ve-2-nds ve-2-upmv">'
            '<span class="hdl"></span>' + sheet_head("위키", "새 문서")
            + f'<div class="ve-2-kc" role="tablist">{slots}</div>'
            + '<div class="v4-in on" style="margin-top:16px"><span class="lb">이름</span><span class="ve-2-cur" style="margin:0 1px 0 0"></span><span class="ph0" data-nm>인물 이름</span></div>'
            + '<div class="v4-in"><span class="lb">한 줄 설명 (선택)</span><span class="ph0" data-sub>예: 견습 항해사</span></div>'
            + '<div data-ev hidden><div style="display:flex;gap:8px;align-items:center"><div class="v4-in" style="flex:1"><span class="lb">시점 (선택)</span><span class="ph0">연도</span><span style="margin-left:auto;color:var(--v4-t2)">년</span></div>'
            + '<span class="ve-2-ckr" style="display:flex;align-items:center;gap:6px;min-height:38px;margin-top:13px;font-size:12px"><span class="ve-2-ck"></span>~경</span></div>'
            + '<div class="v4-in"><span class="lb">표시 텍스트 (선택)</span><span class="ph0">예: 제국력 312년 봄</span></div>'
            + '<div class="ve-2-q" style="margin-top:6px">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div></div>'
            + f'<div class="ve-2-af" data-af><span class="c"><small data-afl>소속 (선택)</small><span data-afv>없음</span></span>{ic("ve2_drop", 18, 1.5)}</div>'
            + '<div class="ve-2-q" data-fnote hidden>비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div>'
            + '<div class="ve-2-btns">' + pill("취소") + pill("만들기", "pr", cls="off") + '</div></div>')


def wiki_sheet():
    b = wrap(wiki_list_body() + '<div class="v4-dim ve-2-dimmv"></div>' + new_doc_sheet())
    return fig(b, cls="mv ve-2-wsheet",
               label="③ 시트 — 「새 문서」 (분류 칸 눌러 보기)",
               sub="FAB → 새 문서 시트(core/ui NewDocSheet.kt 255–330): 2단 머리 「위키 / 새 문서」(띠 없음) → 분류 = 앱 KindCapsule처럼 글만 있는 여섯 칸, 겉만 육각 캡슐(고름 = 판 면 + 테, NewDocSheet.kt 347–390) → 이름(포커스 = 앱 보라) · 한 줄 설명 (선택) · 소속 (선택) → 취소 / 만들기(이름이 비면 끔 38%). "
                   "칸을 누르면 자리 글이 「국가 이름」 · 「예: 등대로 이어진 북쪽 섬나라」로, 국가 · 장소 · 용어는 소속 칸이 빠지고(affiliationAllowed, NewDocSheet.kt 86), 세력은 「속한 국가 (선택)」 + 안내 한 줄, 사건은 시점 · ~경 · 표시 텍스트 + 「상위 사건 (선택)」(NewDocSheet.kt 296–320 · Events.kt 107–160, 앱 그대로). 오름 300ms. " + replay())


def wiki_confirm():
    d = dlg("「에드먼드 그레이」를 삭제할까요?",
            "삭제하면 되돌릴 수 없어요. 다른 문서의 관계와 소속에서도 빠져요. 목록에서 치워 두기만 하려면 「보관」을 쓰세요.")
    d = d.replace('class="v4-pn v4-dlg ve-2-dlg"', 'class="v4-pn v4-dlg ve-2-dlg ve-2-dlgmv"', 1)
    b = wrap(doc_top() + paper(doc_body()) + '<div class="v4-dim ve-2-dimmv"></div>' + d)
    return fig(b, cls="mv", label="④ 확인 창 — ⋮ 「삭제」",
               sub="앱 글 그대로(PageDetailScreen.kt 723–733): 제목 「「에드먼드 그레이」를 삭제할까요?」(세리프 15px, 붓질 띠 없음) · 「보관」을 권하는 글 · 취소 / 삭제(붉은 글, 오른쪽 아래). "
                   "창은 종이가 아니라 판 — 종이는 「읽는 것」에만(기록 · 신문 문법). 덮개 검정 32% · ve.dialog 250 / 150ms. " + replay())


def wiki_empty():
    em = empty_("아직 국가 문서가 없어요", "오른쪽 아래 + 를 누르면 국가 문서를 바로 만들어요.")
    b = wrap(wiki_top() + '<div class="ve-2-pg2">' + f'<div class="v4-in ve-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             + wchips("nation") + f'<div style="padding-top:26px">{em}</div></div>'
             + pill("새 국가 문서", "pr", icon="plus", cls="ve-2-fab"))
    return fig(b, label="⑤ 빈 상태 — 「국가 0」 칩",
               sub="앱 EmptyState 그대로 제목 + 안내 글만(WikiListScreen.kt 147–163), 그림 · 빈 종이 없음. FAB 글이 「새 국가 문서」로, 고른 칩 「국가 0」 = 라일락 테. "
                   "위키 전체가 비면 「아직 위키 문서가 없어요」 + 「오른쪽 아래 + 를 눌러 첫 문서를 만들어 보세요. …」, 검색 결과가 없으면 「「유리등」에 맞는 문서가 없어요」.")


def doc_lower():
    return ('<div class="ve-2-h">각주</div><div class="ve-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="ve-2-h">관계</div>'
            + '<div class="ve-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="ve-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="ve-2-h s">이 문서를 가리키는 관계</div>'
            + '<div class="ve-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="ve-2-h">연루된 사건</div>'
            + '<div class="ve-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '<div class="ve-2-ev"><span class="t">연회 전날 밤</span><span class="n">식기 목록 서명</span></div>')


def wiki_light():
    return fig(wrap(doc_top() + paper(doc_lower())), dark=False,
               label="⑥ 밝게 — 같은 문서 아래쪽(각주 · 관계 · 연루된 사건)",
               sub="밝게 바탕 #F9F9F9 위 종이 #FFFFFF + 1px 테 · 머리 띠는 밝게에서도 #283152(종이의 머리). 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 PageParts.kt 445 · 513 · 540 · EventParts.kt 122). 줄 38px, 누르면 그 문서. "
                   "각주 번호 · 관계 이름 = 앱 link #3A4A8C, 사건 때 = 앱 금 글씨 #76685A 굵게(5.4:1). 종이 안은 괘선 말고 장식 없음.")


def wiki_wide():
    rows = ('<div class="ve-2-h">관계</div>'
            '<div class="ve-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="ve-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="ve-2-h">연루된 사건</div>'
            '<div class="ve-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="l">' + whead() + section(1, "개요") + f'<p class="ve-2-pp">{P1}</p>'
            + section(2, "연회 다음 날") + '<div class="ve-2-h">각주</div><div class="ve-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="r">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    cols = f'<div class="ve-2-wcols bd" style="padding:0">{left}{right}</div>'
    top = doc_top(style="top:0;left:213px", lead="back")
    pp = paper(cols, raw=True, style="left:221px;right:8px;top:56px")
    return wfig(wrap(rail("위키", cur_doc="에드먼드 그레이") + top + pp), h=480, w=700,
                label="⑦ 펼친 화면 — 레일 패널 + 종이 두 칸(본문 · 인포박스와 관계) · 920dp",
                sub="폭 920dp: 패널 280dp를 뺀 문서 칸이 600dp를 넘어 앱 그대로 두 칸(PageDetailScreen.kt 123 TwoPaneMin · 797 오른쪽 폭 · Root.kt 377 — 840dp에서는 한 칸). 한 장의 종이, 머리 띠 하나, 두 칸 사이 가는 세로 괘선. 오른쪽(min(40%, 320dp)) 인포박스 · 관계 · 연루된 사건. "
                    "인포박스 머리는 펼친 화면에서만(앱 그대로, PageParts.kt 228–262): 탐정 테마 infoboxHeader = surface라 markContainer 면 + 금 분류 글. 「인물」이 위 막대 · 종이 띠 · 인포박스 머리 세 곳에 나온다(검토 표). "
                    "레일: 지금 「위키」 = 원 고리 + 남청 빛 꼬리, 지금 문서 「에드먼드 그레이」(최근 위키 문서) = 2dp 남청 왼쪽 막대.")


def wiki_spec():
    chips = (f'<span class="cell">{pill("인물 4", icon="person", cls="sm")}<span class="cap">기본</span></span>'
             f'<span class="cell">{pill("인물 4", icon="person", cls="sm prs")}<span class="cap">눌림</span></span>'
             f'<span class="cell">{pill("인물 4", icon="person", cls="sm sub")}<span class="cap">고름 · 라일락</span></span>')
    cards = (f'<span class="cell" style="width:132px">{wcard(PAGES[2])}<span class="cap">카드 기본</span></span>'
             f'<span class="cell" style="width:132px">{wcard(PAGES[0]).replace("ve-2-card", "ve-2-card prs", 1)}<span class="cap">눌림 · ★ 앱 금</span></span>')
    finds = (f'<div class="v4-in ve-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             f'<div class="v4-in ve-2-find" style="margin-top:8px">{ic("search", 15, 1.5)}<span>실버<span class="ve-2-cur"></span></span></div>'
             '<div class="v4-in err" style="margin-top:13px"><span class="lb">이름</span>— 오류 테(앱 error)</div>')
    kc = '<div class="ve-2-kc" style="margin-top:0">' + "".join(f'<span class="{"on" if c == "place" else ""}"><i>{n}</i></span>' for c, n in CATS) + '</div>'
    pap = paper('<div style="font-size:11px;line-height:1.6">종이 안 = 밝게 토큰 · <span class="ve-2-lk">링크</span> · <span style="color:#76685A;font-weight:600">사건 때</span></div>' + infobox(INFO[:2]), cat="place", style="position:relative;left:0;right:0;top:0;height:150px")
    noresult = empty_("「유리등」에 맞는 문서가 없어요", "다른 단어로 검색해 보세요. 제목 · 한 줄 설명 · 본문을 함께 검색해요.")
    inner = ('<div class="sl">분류 칩 — 알약 36px(46dp) · 글 11.5px(14sp) · 아이콘 15px</div><div class="sr">' + chips + '</div>'
             + '<div class="sl">카드 — 최소 118px(150dp) · 제목 13.5px · 설명 11px 두 줄 · 소속 9.5px</div><div class="sr" style="align-items:flex-start">' + cards + '</div>'
             + '<div class="sl">찾기 — 기본 / 입력 중(SearchField = 커서만, 테 그대로) · 입력칸 오류</div>' + finds
             + '<div class="sl">분류 캡슐 — 칸 32px(40dp) · 고름 = 판 면 + 테</div>' + kc
             + '<div class="sl">종이 — 머리 띠 30px(38dp) · 몸 #FCFCFC · 인포박스 위 2dp 금 선</div>' + pap
             + '<div class="sl">결과 없음</div><div style="padding:6px 0 2px">' + noresult + '</div>')
    return spec(inner, "⑧ 위키 부품 상태 — 기본 · 눌림 · 고름 · 포커스 · 오류 · 비어 있음",
                "불러오는 중: 앱 위키는 불러오기 전 빈 화면(로딩 표시 없음)이라 그리지 않음.")


WK_REF = [
    ("목록 바탕 · 카드", "먹 그대로 · 카드 = 판 #1a1a1a + 1px 테 118px, 두 칸 격자", "—(목록은 먹 — 브리프 E)", "격자(폭 ÷ 168dp) · 초상 / 분류 배지 · 분류 · 제목 · ★ · 설명 2줄 · 소속(WikiListScreen.kt 110–230)"),
    ("분류 칩", "육각 알약 36px + 아이콘, 고름 = 앱 subtle 라일락 테 + 면", "육각 알약 — 5", "「전체 N」 + 분류 N · 다시 누르면 전체 · FAB 글 바뀜(WikiListScreen.kt 101–137, AccentColors.kt 43–61)"),
    ("문서 본문", "흰 종이 #FCFCFC + 짙은 머리 띠 #283152(분류 아이콘 + 분류 이름만)", "신문 발행 · 뽑기 기록 창 · 확률 창 · 상점 카드 「읽는 것은 아이보리 종이 + 짙은 머리 띠」 — 4", "머리 · 인포박스 · 섹션 · 각주 · 관계 · 사건 순서(PageParts.kt) — 띠는 위 막대의 「인물」을 옮겨 적은 것"),
    ("인포박스", "폰: 가는 테 표 + 위 2dp 금 선 / 펼침: markContainer 머리 + 금 분류 글", "—(앱 금 그대로)", "markLine · infoboxHeader = surface 갈래(PageParts.kt 228–262)"),
    ("사건 때 · 링크", "앱 금 글씨 굵게 · 앱 link 남청", "—", "EventParts.kt 122 · PageParts.kt 110–140"),
    ("⋮ 메뉴", "판 + 줄 38px · 삭제만 붉은 글", "—", "추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(PageDetailScreen.kt 395–420)"),
    ("새 문서 시트", "2단 머리 · 분류 = 육각 캡슐 여섯 칸(글만) · 입력칸 포커스 보라 · 취소 / 만들기", "2단 머리 — 5 · 육각 알약 — 5", "KindCapsule · 이름 · 한 줄 설명 · 소속 · 단추(NewDocSheet.kt 255–390)"),
    ("삭제 확인", "판 + 세리프 제목 · 취소 / 삭제", "—", "제목 · 글(PageDetailScreen.kt 723–733)"),
    ("빈 상태", "앱 EmptyState 그대로", "—", "세 갈래 글(WikiListScreen.kt 147–163)"),
    ("펼친 화면", "레일 패널 · 종이 한 장 두 칸", "캐릭터 레일 — 1", "두 칸 600dp 조건 · 오른쪽 폭(PageDetailScreen.kt 120–123) · 최근 위키 문서(ProjectPanel.kt 188–196)"),
]
WK_SPEC = [
    ("분류 칩", "46dp · 글 14sp · 아이콘 18dp · 간격 6dp", "테 #8c8c8c / #7a7a7a · 고름 #BDB6CF / #6E6491 테 + #24212E / #EFECF6 면", "눌림 면 밝게"),
    ("카드", "최소 150dp · 안 여백 12dp · 제목 17sp · 설명 14sp · 소속 12sp", "판 #1a1a1a / #FFF + 1dp 테 · 모서리 4dp", "눌림 면 #2a2a2a"),
    ("종이", "좌우 여백 10dp · 머리 띠 38dp · 분류 원 26dp · 띠 글 14sp 명조 자간 .06em", "띠 #283152 · 띠 글 #EEEEEE / 원 #B9C3E0 · 몸 #FCFCFC(밝게 #FFF) · 그림자 0 8 22 / 50%", "ve.unfold: 띠 위→아래 펼침 300ms 강조 감속 → 몸 90ms 늦게 300ms(위 8dp → 0 + 투명도)"),
    ("문서 머리", "초상 72dp · 제목 27sp · 설명 15sp · 소속 48dp · 태그 12sp", "★ 앱 금 · 소속 링크 #3A4A8C", "—"),
    ("인포박스", "줄 40~48dp · 항목 12sp · 값 14sp · 위 금 선 2dp", "#FCFCFC + 1dp 테 · 금 선 #A08F7C", "—"),
    ("관계 · 사건 줄", "48dp · 이름 16sp · 때 폭 96dp", "관계 이름 link · 때 금", "누르면 그 문서"),
    ("분류 캡슐", "칸 40dp · 글 13sp 굵게", "바탕 #222 / #f0f0f0 · 고름 = 판 면 + 1dp 테", "—"),
    ("시트 · 창 · 메뉴", "원고와 같음", "원고와 같음", "300/200 · 250/150 · 150ms"),
    ("동작 줄이기", "—", "—", "종이 펼침 = 띠 즉시 + 몸 투명도 150ms · 시트 · 창 = 투명도"),
]
WK_REVIEW = [
    ("사용성", "누르는 크기", "칩 36px · 카드 118px · 메뉴 줄 38px · 관계 줄 38px · 아이콘 단추 38px · 분류 칸 32px(40dp, 앱 값 그대로)", "분류 칸만 하한 아래 — 앱 그대로"),
    ("사용성", "글 · 대비", "종이 위 #202020 16.0:1 · #646464 5.8:1 · link 8.4:1 · 금 5.3:1 · 띠 위 #EEEEEE 11.0:1", ""),
    ("사용성", "흐름", "앱 그대로(칩 · 카드 격자 · 메뉴 · 시트 · 창 순서 같음)", ""),
    ("난잡함", "장식 종류(폰 하나)", "목록 2: 2단 머리 · 육각 알약 / 문서 3: 2단 머리 · 종이 머리 띠 · 인포박스 금 선(앱)", "종이 띠는 본문 위 장식 → 정해 주실 것"),
    ("난잡함", "강조색 자리(폰 하나)", "금 1–4(★ · 인포박스 선 · 사건 때) · 남청 1 + 링크(띠 1, 링크 · 관계 이름 = 앱 글자색) · 보라 0–1(자물쇠 · 포커스)", ""),
    ("난잡함", "같은 글 되풀이", "펼친 화면에서 「인물」이 위 막대 · 종이 띠 · 인포박스 머리 세 곳", "띠를 펼친 화면에서 뺄지 → 정해 주실 것"),
]

CSS += WIKI_CSS


# ═════════════════════ 눌러 보기 ═════════════════════
JS_MS = r"""
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const CK='<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const CK2='<svg class="ic" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const reanim=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const scale=S=>S.getBoundingClientRect().width/300;
const SAMPLE={dl:'그럼 열쇠는 누가 마지막으로 보았습니까?',dr:'에드먼드가 허리춤의 열쇠를 꺼내 보인다.',sc:'같은 날 정오, 연회장'};
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* 원고 ① 종류 · 화자 선택지 · 문서 연결 시트 · 보내기(ve.line) */
document.querySelectorAll('.pf.ve-2-mlive .ph').forEach(ph=>{
  const cp=ph.querySelector('.ve-2-cp'), menu=ph.querySelector('.ve-2-spk'), fi=ph.querySelector('.ve-2-fi'), fd=ph.querySelector('.ve-2-fd'), who=ph.querySelector('.ve-2-who'),
        sh=ph.querySelector('.ve-2-docs'), dim=ph.querySelector('.v4-dim'), bd=ph.querySelector('.ve-2-bd'), send=ph.querySelector('.ve-2-send');
  let cur='리안', curAv=who.innerHTML, txt='';
  const paint=()=>{fd.classList.toggle('on',!!txt);send.classList.toggle('go',!!txt);
    fi.innerHTML=txt?'<span>'+esc(txt)+'<span class="ve-2-cur"></span></span>':'<span class="pt">'+PH[cp.dataset.m](cur)+'</span>';};
  const closeSheet=()=>{if(sh.hidden)return;reanim(sh,'ve-2-down');reanim(dim,'ve-2-dimout');setTimeout(()=>{sh.hidden=true;dim.hidden=true;sh.classList.remove('ve-2-down');dim.classList.remove('ve-2-dimout');},200);};
  ph.addEventListener('click',e=>{
    if(!sh.hidden){const p=e.target.closest('[data-pick]');if(p){txt=(txt?txt+' ':'')+'[['+p.dataset.pick+']]';closeSheet();paint();return;} if(!e.target.closest('.ve-2-docs'))closeSheet();return;}
    const m=e.target.closest('.ve-2-seg [data-m]'), w=e.target.closest('.ve-2-spk [data-who]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.ve-2-seg .v4-pill').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;txt='';paint();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('.ck').forEach(c=>c.innerHTML='');menu.querySelectorAll('.ve-2-av').forEach(a=>a.classList.remove('sel'));
      const ck=w.querySelector('.ck');if(ck)ck.innerHTML=CK;const a=w.querySelector('.ve-2-av');if(a)a.classList.add('sel');
      curAv=a?a.outerHTML.replace(/ style="[^"]*"/,'').replace(' sel',''):'<span class="ve-2-av">?</span>';who.innerHTML=curAv;menu.hidden=true;paint();return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)reanim(menu,'op');return;}
    if(e.target.closest('[data-a=att]')&&cp.dataset.m==='dr'){menu.hidden=true;sh.hidden=false;dim.hidden=false;reanim(sh,'ve-2-up');reanim(dim,'ve-2-dimin');return;}
    if(e.target.closest('[data-a=fd]')){menu.hidden=true;if(!txt){txt=SAMPLE[cp.dataset.m];paint();}return;}
    if(e.target.closest('[data-a=send]')&&txt){const t=cp.dataset.m, lk=esc(txt).replace(/\[\[(.+?)\]\]/g,'<span class="ve-2-lk">$1</span>');
      const b=document.createElement('div');b.className='ve-2-b ve-2-in';b.dataset.t=t;
      b.innerHTML=t==='dl'?'<div class="ve-2-dl">'+curAv+'<span class="ve-2-vl"></span><div class="cl"><span class="ve-2-nm'+(cur?'':' no')+'">'+(cur||'이름 없음')+'</span><div class="ve-2-tx">'+lk+'</div></div></div>'
        :t==='dr'?'<div class="ve-2-dr">'+lk+'</div>':'<div class="ve-2-sc">'+lk+'</div>';
      bd.appendChild(b);txt='';paint();return;}
    if(!e.target.closest('.ve-2-spk')) menu.hidden=true;
  });
});
/* 원고 ② 장 목록 ⋮ */
document.querySelectorAll('.pf.ve-2-mcl .ph').forEach(ph=>{
  const S=ph.querySelector('.ve-2-v'), menu=ph.querySelector('.ve-2-cm'), rows=[...ph.querySelectorAll('.ve-2-chr')];
  let openRow=null;
  const close=()=>{menu.hidden=true;if(openRow)openRow.classList.remove('prs');openRow=null;};
  ph.addEventListener('click',e=>{
    const mo=e.target.closest('[data-a=more]');
    if(mo){const r=mo.closest('.ve-2-chr');
      if(openRow===r){close();return;}
      if(openRow)openRow.classList.remove('prs');openRow=r;r.classList.add('prs');const i=+r.dataset.i;
      menu.querySelector('[data-u]').classList.toggle('off',i===0);menu.querySelector('[data-d]').classList.toggle('off',i===rows.length-1);
      menu.hidden=false;const k=scale(S),s=S.getBoundingClientRect(),rr=r.getBoundingClientRect();
      let top=(rr.bottom-s.top)/k-6; if(top+menu.offsetHeight>612){top=(rr.top-s.top)/k-menu.offsetHeight+6;menu.classList.add('upw');}else menu.classList.remove('upw');
      menu.style.top=top+'px';menu.style.right='14px';reanim(menu,'op');return;}
    close();
  });
});
/* 원고 ④ 길게 = 블록 메뉴 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.ve-2-mdm .ph').forEach(ph=>{
  const S=ph.querySelector('.ve-2-v'), bd=ph.querySelector('.ve-2-bd'), menu=ph.querySelector('.ve-2-bm'), dim=ph.querySelector('.v4-dim'),
        dlg=ph.querySelector('.ve-2-del'), tst=ph.querySelector('.v4-toast'), cp=ph.querySelector('.ve-2-cp');
  let lifted=null, gone=null, timer=null, fired=false, tt=null;
  const close=()=>{menu.hidden=true;if(lifted)lifted.classList.remove('lift');};
  const shut=()=>{dlg.classList.remove('op');reanim(dlg,'cl');reanim(dim,'ve-2-dimout');setTimeout(()=>{dlg.hidden=true;dim.hidden=true;dlg.classList.remove('cl');dim.classList.remove('ve-2-dimout');},150);};
  const open=b=>{if(lifted)lifted.classList.remove('lift');lifted=b;b.classList.add('lift');
    ['dl','dr','sc'].forEach(t=>menu.querySelector('.to-'+t).style.display=(b.dataset.t===t)?'none':'');
    menu.hidden=false;menu.classList.remove('upw');
    const k=scale(S), s=S.getBoundingClientRect(), r=b.getBoundingClientRect(), h=menu.offsetHeight, lim=620-cp.offsetHeight-6;
    let top=(r.bottom-s.top)/k+4;
    if(top+h>lim){const up=(r.top-s.top)/k-4-h; if(up>=78){top=up;menu.classList.add('upw');} else top=Math.max(78,lim-h);}
    menu.style.top=top+'px';menu.style.left='40px';reanim(menu,'op');};
  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.ve-2-b');if(!b)return;fired=false;clearTimeout(timer);timer=setTimeout(()=>{fired=true;open(b);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>bd.addEventListener(t,()=>clearTimeout(timer)));
  document.fonts.ready.then(()=>{if(!lifted)open(bd.querySelector('[data-id=b1]'));});
  bd.addEventListener('contextmenu',e=>{const b=e.target.closest('.ve-2-b');if(b){e.preventDefault();clearTimeout(timer);fired=false;open(b);}});
  ph.addEventListener('click',e=>{
    if(fired){fired=false;return;}
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.';menu.hidden=true;dim.hidden=false;dlg.hidden=false;reanim(dim,'ve-2-dimin');reanim(dlg,'op');return;}
    if(a&&a.dataset.a==='no'){shut();close();return;}
    if(a&&a.dataset.a==='yes'){shut();close();gone=lifted;gone.classList.add('gone');tst.hidden=false;reanim(tst,'op');clearTimeout(tt);tt=setTimeout(()=>{tst.hidden=true;gone=null;},6000);return;}
    if(e.target.closest('.v4-toast .v4-pill')){if(gone)gone.classList.remove('gone');gone=null;tst.hidden=true;return;}
    if(e.target.closest('.ve-2-dlg'))return;
    close();
  });
});
"""
JS_BD = r"""
/* 보드 ① 고르기 · 연결 · 관계 연결 시트 */
document.querySelectorAll('.pf.ve-2-blive .ph').forEach(ph=>{
  const acts=ph.querySelector('.ve-2-acts'), hint=ph.querySelector('.ve-2-hint'), sheet=ph.querySelector('.ve-2-rels'), dim=ph.querySelector('.v4-dim'),
        add=ph.querySelector('.ve-2-addb'), inp=ph.querySelector('[data-in]'), val=inp.querySelector('[data-v]'), lb=ph.querySelector('.ve-2-ln .new .lb');
  let sel=null, state='';
  const show=st=>{const was=state;state=st;acts.hidden=st!=='picked';hint.hidden=st!=='linking';add.hidden=st==='picked'||st==='linking';
    if(st==='asking'){sheet.hidden=dim.hidden=false;reanim(sheet,'ve-2-up');reanim(dim,'ve-2-dimin');}
    else if(was==='asking'){reanim(sheet,'ve-2-down');reanim(dim,'ve-2-dimout');setTimeout(()=>{if(state!=='asking'){sheet.hidden=dim.hidden=true;}sheet.classList.remove('ve-2-down');dim.classList.remove('ve-2-dimout');},200);}
    else {sheet.hidden=dim.hidden=true;}
    if(st==='linking')reanim(hint,'op');};
  const unsel=()=>{ph.querySelectorAll('.ve-2-c').forEach(c=>c.classList.remove('on'));sel=null;};
  const reset=()=>{ph.classList.remove('linked','named');val.textContent='예: 스승';val.className='ph0';inp.classList.remove('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('sub'));};
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-b]'), c=e.target.closest('.ve-2-c'), r=e.target.closest('[data-rel]');
    if(r){val.textContent=r.dataset.rel;val.className='';inp.classList.add('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('sub',x===r));return;}
    if(e.target.closest('.ve-2-hint .v4-pill')){show('');unsel();return;}
    if(a){const v=a.dataset.b;
      if(v==='link'&&sel&&sel.dataset.id==='c6'){unsel();show('linking');return;}
      if(v==='save'||v==='bare'){lb.textContent=(v==='save'&&val.className!=='ph0')?val.textContent:'';show('');ph.classList.add('named');unsel();return;}
      return;}
    if(state==='asking'){if(!e.target.closest('.ve-2-rels')){show('');ph.classList.remove('linked');reset();}return;}
    if(state==='linking'){if(c&&c.dataset.id==='c5'&&!ph.classList.contains('linked')){ph.classList.add('linked');c.classList.add('on');setTimeout(()=>{unsel();show('asking');},520);}return;}
    if(c){unsel();sel=c;c.classList.add('on');
      acts.querySelector('.tt').textContent=c.dataset.t;acts.querySelector('.hd i').textContent=c.dataset.kind||'';
      const f=acts.querySelector('[data-b=open]');const memo=c.dataset.kind==='메모';f.querySelector('span').textContent=memo?'편집':'열기';
      acts.querySelector('[data-b=link]').classList.toggle('off',c.dataset.id!=='c6'||ph.classList.contains('named'));
      show('picked');return;}
    if(e.target.closest('.ve-2-cv')){show('');unsel();if(ph.classList.contains('named'))reset();}
  });
  const fig=ph.closest('figure'); if(fig) fig.querySelector('.rp')?.addEventListener('click',()=>{show('');unsel();reset();});
});
/* 보드 ③ 노드 추가 → 문서 노드 → 「N개 추가」 → 새 쪽지 내려앉음(ve.pin) */
document.querySelectorAll('.pf.ve-2-bsheet .ph').forEach(ph=>{
  const adds=ph.querySelector('.ve-2-adds'), picks=ph.querySelector('.ve-2-picks'), lab=ph.querySelector('[data-addl]'), addb=ph.querySelector('[data-b=add]'), all=ph.querySelector('[data-all]'),
        dim=ph.querySelector('.v4-dim'), pins=ph.querySelector('.ve-2-pins');
  const rows=[...ph.querySelectorAll('[data-ck]')];
  const sync=()=>{const n=rows.filter(r=>r.classList.contains('on')).length;lab.textContent=n?n+'개 추가':'추가';addb.classList.toggle('off',!n);
    all.textContent=n===rows.length?'선택 해제':'전체 선택';};
  const setRow=(r,on)=>{r.classList.toggle('on',on);const k=r.querySelector('.ve-2-ck');k.classList.toggle('on',on);k.innerHTML=on?CK2:'';};
  const closeAll=()=>{[picks,adds].forEach(x=>{if(!x.hidden){reanim(x,'ve-2-down');}});reanim(dim,'ve-2-dimout');
    setTimeout(()=>{picks.hidden=true;adds.hidden=true;dim.hidden=true;[picks,adds].forEach(x=>x.classList.remove('ve-2-down','ve-2-upmv'));dim.classList.remove('ve-2-dimout','ve-2-dimmv');},200);};
  sync();
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-s=docs]')){adds.hidden=true;picks.hidden=false;reanim(picks,'ve-2-up');return;}
    const r=e.target.closest('[data-ck]'); if(r){setRow(r,!r.classList.contains('on'));sync();return;}
    if(e.target.closest('[data-all]')){const on=!rows.every(x=>x.classList.contains('on'));rows.forEach(x=>setRow(x,on));sync();return;}
    if(e.target.closest('[data-b=add]')){const picked=rows.filter(x=>x.classList.contains('on'));
      picked.forEach((x,i)=>{const t=x.querySelector('b').textContent,k=x.querySelector('i').textContent;const d=document.createElement('div');
        d.className='ve-2-c ve-2-pinin';const P=[[156,166],[14,318],[156,300]][i%3];d.style.cssText='left:'+P[0]+'px;top:'+P[1]+'px;width:122px;height:44px;animation-delay:'+(i*90)+'ms';
        d.innerHTML='<div class="ve-2-n" style="clip-path:'+(ph.querySelector('.ve-2-n').style.clipPath)+'"><span class="k">'+(k.length<4?k:'문서')+'</span>'+t+'</div><span class="sel"></span>';pins.appendChild(d);});
      rows.forEach(x=>setRow(x,false));sync();closeAll();return;}
    if(e.target.closest('[data-b=x]')){rows.forEach(x=>setRow(x,false));sync();closeAll();return;}
  });
  const fig=ph.closest('figure'); if(fig) fig.querySelector('.rp')?.addEventListener('click',()=>{pins.querySelectorAll('.ve-2-pinin').forEach(x=>x.remove());picks.hidden=true;adds.hidden=false;dim.hidden=false;rows.forEach(x=>setRow(x,false));sync();});
});
"""
JS_WK = r"""
/* 위키 ① 분류 칩 */
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.ve-2-wlist .ph').forEach(ph=>{
  let sel=null;
  const fl=ph.querySelector('.ve-2-fbl'), em=ph.querySelector('.ve-2-wempty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('sub',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.ve-2-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fl.textContent=sel?('새 '+NAMES[sel]+' 문서'):'새 문서';
    em.hidden=!!n;
    if(!n) em.innerHTML='<div class="ve-2-empty"><b>아직 '+NAMES[sel]+' 문서가 없어요</b><p>오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.</p></div>';
  });
});
/* 위키 ② ⋮ 메뉴 */
document.querySelectorAll('.pf.ve-2-wdoc .ph').forEach(ph=>{
  const m=ph.querySelector('.ve-2-wm'), t=ph.querySelector('[data-w=menu]');
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-w=menu]')){m.hidden=!m.hidden;t.classList.toggle('op',!m.hidden);if(!m.hidden)reanim(m,'op');return;}
    m.hidden=true;t.classList.remove('op');
  });
});
/* 위키 ③ 새 문서 — 분류 칸 */
const SUB={person:'예: 견습 항해사',nation:'예: 등대로 이어진 북쪽 섬나라',faction:'예: 안개 속 항로를 파는 사람들',place:'예: 북해 연합의 큰 항구',term:'예: 안개 속에서 들리는 목소리',event:'예: 겨울 내내 항구가 막힘'};
const AFL={person:'소속 (선택)',faction:'속한 국가 (선택)',event:'상위 사건 (선택)'};
document.querySelectorAll('.pf.ve-2-wsheet .ph').forEach(ph=>{
  const nm=ph.querySelector('[data-nm]'), sub=ph.querySelector('[data-sub]'), af=ph.querySelector('[data-af]'), afl=ph.querySelector('[data-afl]'), fn=ph.querySelector('[data-fnote]');
  ph.addEventListener('click',e=>{
    const t=e.target.closest('.ve-2-nds [data-k]'); if(!t) return; const k=t.dataset.k;
    ph.querySelectorAll('.ve-2-nds [data-k]').forEach(x=>x.classList.toggle('on',x===t));
    nm.textContent=NAMES[k]+' 이름'; sub.textContent=SUB[k];
    af.hidden=!AFL[k]; if(AFL[k]) afl.textContent=AFL[k]; fn.hidden=k!=='faction';
    ph.querySelector('[data-ev]').hidden=k!=='event'; ph.querySelector('[data-afv]').textContent=k==='event'?'없음 (단독 사건)':'없음';
  });
});
"""

SECTIONS = [
    {"id": "ve-manuscript", "nav": "원고", "title": "원고 — 대사는 판 없는 자막, 화자는 대화 선택지",
     "lede": "장 편집기 · 장 목록 · 메뉴 · 시트 · 확인 창 · 빈 상태 · 밝게 · 펼친 화면. 구성 · 누르는 순서 · 글은 지금 앱 그대로, 겉만 변형 E. "
             "원고에만 게임 대화 화면의 문법을 깊게 쓴다: 대사 = 판 없는 자막(초상 · 가는 세로 선 · 흰 세리프 이름 · 글, 역할 없음), 화자 고르기 = 떠 있는 세로 선택지 행, 새 블록은 자막처럼 아래에서 올라옴. "
             "공통 문법은 2단 머리 · 육각 알약 · 괘선 알림만. 보내기 · 지금 화자 · 고른 블록 = 앱 보라, 링크 = 앱 남청.",
     "items": [ed_live(), ms_list(), ed_sheet(), ed_confirm(), ms_empty(), ed_light(), ed_wide(), ms_spec()],
     "notes": notes(MS_REF, MS_SPEC, MS_REVIEW,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 화자 선택지는 게임처럼 오른쪽이 아니라 앱 자리(초상 위)에서 편다 — 위치를 바꾸면 흐름 변경. '
                    '② 가는 세로 선은 이름과 글 사이가 아니라 초상과 「이름 · 글」 묶음 사이 — 폰 폭(380dp)에서 이름 옆에 글을 두면 대사 칸이 150dp 남짓으로 좁아져서. '
                    '③ 종류 고르기 고름은 앱 CvSegmented 그대로 판 면 + 테(2차 묶음 시안의 보라 테는 앱과 달랐음). ④ 패널 면 = 판(앱 반대 색 띠 → 앱 색 바꿈), 지금 = 원 고리 + 남청 빛 꼬리(앱 보라 막대 → 앱 색 바꿈).</p>')},
    {"id": "ve-board", "nav": "추리 보드", "title": "추리 보드 — 숯빛 판 위 찢긴 쪽지 · 흰 테 사진 · 끝에 원 단 선",
     "lede": "게임 단서판의 한 화면 부품을 이 화면에만 깊게 쓴다: 숯빛 판 #1c1c1e · 메모 = 찢긴 회백 쪽지(분기는 앱 마름모) · 문서 노드 = 흰 테 사진 · 연결 = 앱 선(관계 실선 + 화살촉, 각주 점선)에 단서판 끝 원. 장미창 무늬 · 핀 · 비네팅은 넣지 않는다(2판 기각 사유). "
             "막대 · 안내 · 시트 · 창은 이 변형 공통 넷(2단 머리 · 육각 알약 · 괘선 알림)만. 고른 노드 · 체크 = 앱 보라, 칩 고름 = 앱 subtle 라일락, 관계 이름 = 앱 link. 쪽지는 판에 놓일 때 위에서 내려앉는다(ve.pin).",
     "items": [board_live(), board_menu(), board_sheet(), board_confirm(), board_empty(), board_light(), board_wide(), board_spec()],
     "notes": notes(BD_REF, BD_SPEC, BD_REVIEW,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 연결 안내는 앱의 보라 테 상자 대신 괘선 사이 알림 + 보라 마름모(공통 문법). ② 밝게 판 #DDDBD5 · 쪽지 #FCFCFC는 브리프에 없어 이 모듈에서 정함(회백 쪽지 #E9E6DF는 밝은 판에서 묻힘). '
                    '③ 「노드 목록으로 보기」(TalkBack용)는 2차 묶음과 같은 구성이라 이번 구역에서 뺐다 — 겉은 ① 장 목록 줄과 같은 ListRow.</p>')},
    {"id": "ve-wiki", "nav": "위키", "title": "위키 — 목록은 먹, 문서는 짙은 머리 띠를 단 흰 종이",
     "lede": "게임의 기록 · 신문 문법(어두운 화면 안에서 읽는 것은 밝은 종이 + 짙은 머리 띠)을 문서 본문에만 쓴다. 띠에는 분류 아이콘 + 분류 이름만(제목은 되풀이하지 않음), 종이 안은 언제나 밝게 토큰. "
             "목록 · 메뉴 · 시트 · 창은 먹 바탕 그대로 + 이 변형 공통 넷. 분류 칩 고름 = 앱 subtle 라일락, 링크 = 앱 link, ★ · 인포박스 금 선 · 사건 때 = 앱 금. 문서가 열릴 때 종이가 띠부터 펼쳐진다(ve.unfold).",
     "items": [wiki_list(), doc_view(), wiki_sheet(), wiki_confirm(), wiki_empty(), wiki_light(), wiki_wide(), wiki_spec()],
     "notes": notes(WK_REF, WK_SPEC, WK_REVIEW,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 종이 띠의 「인물」은 앱 위 막대 위 줄의 분류를 한 번 더 적은 것(새 글 아님). ② 종이는 어둡게에서도 흰색 — 「읽는 것은 밝은 종이」 문법이라, 어둡게 모드 사용자에게 밝은 면이 크게 생긴다. '
                    '③ 새 문서 분류 고르기는 앱처럼 글만 있는 여섯 칸(2차 묶음의 아이콘 탭 줄은 앱과 달랐음), 겉만 육각 캡슐.</p>')},
]
SECTIONS[-1]["notes"] += "<script>(()=>{" + JS_MS + JS_BD + JS_WK + "})();</script>"
