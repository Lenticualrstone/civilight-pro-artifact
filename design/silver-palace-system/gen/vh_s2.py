"""4판 변형 H 「움직이는 은빛」 — 원고 · 추리 보드 · 위키. 클래스 접두사 vh-2-.

변형 H 값(4차 묶음 브리프 「먼저 정해 두는 값」 + H 절 — 바꾸지 않음):
- 멈춘 화면 = 4판 공통 문법 C 수준: 2단 머리 · 육각 알약 · 괘선 알림 · 큰 가는 숫자(앱에 있는 개수만) · ◆(앱에 있는 글만) · 바늘 ✕(앱 닫기 자리에만 — 이 구역엔 없음)
  · 남청 붓질 띠는 확인 창 제목 한 곳. 바탕 = 앱 먹 #111111 / #F9F9F9, 판 #1a1a1a / #FFFFFF.
- 글 색 = 앱 lilac-raven: #eeeeee · #b4b4b4 · #9a9aa3 / #202020 · #646464 · #6b6b6b. 장식선 #606060 / #bbbbbb(가는 구분선은 outlineVariant #3a3a3a / #d9d9d9), 누르는 칸 테 #8c8c8c / #7a7a7a.
- 고름 색: 체크 · 라디오 · 입력 포커스(accentTextFieldColors 칸) · 보내기 · 지금 화자 · 고른 블록 · 고른 노드 = 앱 보라 #C4B8F4 / #4B3AA6.
  종류 고르기(CvSegmented) = 앱 그대로 면 + 테. 위키 분류 칩 · 관계 칩 = 앱 그대로 subtle 라일락(WikiListScreen.kt 124–137 · mindmap Dialogs.kt 151–153 · AccentColors.kt 34–50)
  — 브리프는 「무채 테」라 적었으나 앱 코드가 라일락이라 앱을 따랐다(정해 주실 것). 금 = 즐겨찾기 별 · 쓰는 중 점 · 인포박스 금 선 · 사건 시점 · 큰 숫자. 링크 = 앱 link.
- 덮개 = 키트 .v4-dim 검정 .32 그대로. 패널 = 앱 그대로(반대 색 띠, 지금 = 보라 막대 + 면, 장 번호 금 · 쓰는 중 구슬).
- 움직임이 이 변형의 핵심 — 화면마다 사용자가 한 일에 반응하는 큰 효과 한 번, 앱 효과 원본(탐정 모션 시안 WebGL = 앱 core/effects AGSL의 원본)을 실제로 돌린다.
  원고: 장 넘기기 물결(앱 960 / 700) · 저장 물결(앱 900) · 새 블록 잉크 한 방울(300, 새 효과).
  추리 보드: 연결 은 줄(앱 900, done .7 = 630에 선 + 관계 시트) · 사건 해결 금 리본(앱 1800 + 350 — 앱에서는 사건 문서 보관 순간, 보드 노드 「열기」로 가는 길).
  위키: 문서 열기 수은 막(450, 새 자리 — 앱은 패널 목적지끼리만 760 / 570) · 기밀 서고 밀랍 봉인 → 검은 태양(앱 1100 → 900 / 650 → 1500, 앱에서는 서재 › 기밀 서고).
  작은 움직임(시트 · 창 · 메뉴 · 고름)은 앱 CvMotion 150 · 300 · 450 + 강조 감속 / 강조 가속 / 표준.
- 효과 보기는 이 모듈만 움직인다: 내 보기의 id · grp를 바꾸고 진행값(freeze)을 이 모듈만 쓰게 묶어, 같은 페이지 다른 모듈의 data-lq2 단추가 건드리지 못한다(va_s1 melt · ve_motion lqAt 방식).

지금 앱에서 확인한 것(파일:줄, 읽기만):
- 전환 고르기 app LiquidNav.kt 41–78(장 → 장 = 물결, 패널 목적지끼리 = 수은 막, 뒤로 · 그 밖 = 기본), 기본 전환 Root.kt 404–416(밀기 1/8 + 300 · 뒤로 200),
  효과 길이 core/effects liquid/Transitions.kt 38–46, Moments.kt 40–41 · 58–60(저장 · 해결 · 연결 900, 연결 done .7), seal/WaxSeal.kt 72–73(잠금 1500 · 풀기 1100).
- 원고 Editor.kt 234 · 286–303(보내기 = addBlock, 새 블록엔 순간 표시 없음 · 수정 · 종류 바꿈 · 옮김만 flash), 589–636(저장 물결 = 저장이 끝날 때마다, dark = 위 막대 밝기 < .5),
  core/data ProjectStore.kt 103–111(블록을 더하면 바로 저장 → saves + 1), Blocks.kt 93–100(발광 보라 순간 900) · 176–199(대사 = 초상 36dp · 이름 · 글, 지침 점선, 장면 반대 색 띠),
  Pickers.kt 50–90 · 153–210(화자 메뉴 · 문서 연결), Editor.kt 538–546 · 642–670(블록 메뉴 · 삭제 확인), Manuscript.kt 111–116 · 241–245(빈 상태 · 장 메뉴).
- 패널 app ProjectPanel.kt 100–207 · 260–330(반대 색 띠 · 지금 = 보라 막대 + 면 · 장 = 금 번호 + 쓰는 중 구슬, 장 줄 = switchTo(원고) + go(장)), Root.kt 343–347(커버는 가장자리 밀기로 패널).
- 추리 보드 mindmap NodesScreen.kt 184–200 · 294–308 · 490–505(연결 → 은 줄 → done에 선 · 관계 시트), 421–426 · 617–645 · 683–718(아래 막대 · 제거 확인 · 빈 상태), Dialogs.kt 128–161 · 199–301.
- 사건 해결 wiki Solved.kt 33–80(220dp 띠 · 금 리본 1800 + 사라짐 350 · 해결 줄기 dark = true · 누르면 닫힘), PageDetailScreen.kt 300–311 · 395–420 · 525(보관 → 띠 + 알림 → 뒤로).
- 기밀 서고 home LibraryLists.kt 222–362(봉인 176dp → 풀기 1100 → 검은 태양 900 · 다시 잠그기 650 → 봉인 1500, 안내 글 · 목록 · 메뉴), AppCopy.kt 25–45(탐정 용어).
"""
import json
import re

from base import ic, phone, wide, IC, torn_clip
from v4_kit import art, pill, band, toast, ref_table
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_board as B          # 데이터만: CARDS · SEGS · PENDING
import v3_wiki as W           # 데이터만: PAGES · INFO · CATS · CAT_NAME · CAT_IC
import dm

PREFIX = "vh-2-"
USES_DM = True

with dm.ctx() as _m:
    _MARKL = _m["gl"].TOK["markL"]

_I = {
    "vh2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "vh2_sync": '<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 5v4h-4M5 19v-4h4"/>',
    "vh2_err": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.3"/>',
    "vh2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vh2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vh2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "vh2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vh2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vh2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "vh2_send": '<path d="M4 12l16-7-6 16-3-7z"/><path d="M11 14l9-9"/>',
    "vh2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "vh2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "vh2_box": '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>',
    "vh2_unbox": '<path d="M4 8h16v12H4zM3 4h18v4H3z"/><path d="M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>',
    "vh2_dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="4" y="15" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/>',
    "vh2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vh2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vh2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    "vh2_link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "vh2_branch": '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>',
    "vh2_sup": '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>',
    "vh2_trash": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>',
    "vh2_open": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "vh2_file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "vh2_check": '<path d="M5 12l5 5 9-10"/>',
    "vh2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
    "vh2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "vh2_fold": '<path d="M6 15l6-6 6 6"/>',
    "vh2_drop": '<path d="M7 10l5 5 5-5"/>',
    "vh2_edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vh2_acct": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18c1.4-2.2 3.3-3 5.5-3s4.1.8 5.5 3"/>',
    "vh2_more": '<circle cx="12" cy="5.5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="18.5" r="1.3"/>',
    "vh2_books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
    "vh2_hub": '<circle cx="12" cy="12" r="2.5"/><circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="12" cy="20" r="2"/><path d="M6.6 7.3l3.6 3.1M17.4 7.3l-3.6 3.1M12 14.5V18"/>',
    "vh2_lockopen": '<rect x="5" y="11" width="14" height="9" rx="1.5"/><path d="M8 11V7.5a4 4 0 0 1 7.6-1.7"/>',
    "vh2_delf": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>',
}
for _k, _v in _I.items():
    IC.setdefault(_k, _v)

# 대비(WCAG, 계산값 — 앱 토큰 그대로라 ve_s2 · vc_s2 계산과 같음)
# 먹 #111 위: #eeeeee 16.3:1 · #b4b4b4 9.1:1 · #9a9aa3 6.6:1 · 보라 #C4B8F4 10.6:1 · link #8FB2F2 8.8:1 · 금 #C2AE98 8.6:1 · 테 #8c8c8c 5.6:1
# 판 #1a1a1a 위: #eeeeee 15.2:1 · #b4b4b4 8.5:1 · #9a9aa3 6.2:1
# 밝게 #F9F9F9 · 판 #FFFFFF 위: #202020 16.1:1 · #646464 5.7:1 · #6b6b6b 5.2:1 · 보라 #4B3AA6 8.4:1 · link #3A4A8C 8.4:1 · 금 #76685A 5.4:1 · 테 #7a7a7a 4.3:1
# 패널 띠 #eeeeee 위: #111 16.3:1 · #111 68% ≈ 7.0:1 · 보라 막대 #4B3AA6 6.7:1 · 금 #76685A 4.6:1 / 밝게 띠 #202020 위: #fcfcfc 16.0:1 · 68% ≈ 7.3:1 · 금 #C2AE98 7.9:1

INK = "--bg:#111111;--prim:#111111;--shc:#111111"      # 앱 LiqOverlay uInk · uShc는 밝게 · 어둡게 모두 먹
INK_LT = "--bg:#F9F9F9;--prim:#111111;--shc:#111111"   # 밝게: 바탕만 앱 #F9F9F9 → 셰이더가 밝은 렌더링(fx.dark = false)

CSS = r"""
/* ═════ 4판 변형 H · 원고 · 추리 보드 · 위키 (vh_s2) ═════ */
.pf.v4.vh-2-pg .ph.dk{background:#111111!important}
.pf.v4.vh-2-pg .ph.lt{background:#F9F9F9!important}
.pf .v4-v.vh-2-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#9a9aa3;--v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-row:#1a1a1a;--v4-in:#161616;
  --v4-ln:#3a3a3a;--v4-ln2:#606060;--v4-gold:#C2AE98;--v4-danger:#F2B8B5;
  --vh-ctl:#8c8c8c;--vh-ac:#C4B8F4;--vh-acon:#1E1A36;--vh-acc:#251F3D;--vh-lk:#8FB2F2;--vh-lkc:#283152;--vh-gold:#C2AE98;--vh-gline:#A08F7C;
  --vh-sub:#BDB6CF;--vh-subc:#24212E;--vh-band:#EEEEEE;--vh-onband:#111111;--vh-onbandv:rgba(17,17,17,.68);--vh-acband:#4B3AA6;--vh-mkband:#76685A;
  --vh-subband:#6E6491;--vh-selband:#D7D5E4;--vh-lkband:#3A4A8C;--vh-glow:#8F72E6;--vh-press:rgba(255,255,255,.08);--vh-off:#222222;--vh-high:#2a2a2a;
  --vh-mc:#262319;--vh-ink:#eeeeee;--vh-dot:rgba(255,255,255,.07);--vh-note:#E9E6DF;--vh-photo:#F5F4F0}
.pf .ph.lt .v4-v.vh-2-v,.v4-v.vh-2-v.lt{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-pn:#FFFFFF;--v4-solid:#FFFFFF;--v4-row:#FFFFFF;--v4-in:#FFFFFF;
  --v4-ln:#d9d9d9;--v4-ln2:#bbbbbb;--v4-gold:#76685A;--v4-danger:#B3261E;
  --vh-ctl:#7a7a7a;--vh-ac:#4B3AA6;--vh-acon:#FCFCFC;--vh-acc:#F1EEFB;--vh-lk:#3A4A8C;--vh-lkc:#ECEEF7;--vh-gold:#76685A;
  --vh-sub:#6E6491;--vh-subc:#EFECF6;--vh-band:#202020;--vh-onband:#FCFCFC;--vh-onbandv:rgba(252,252,252,.68);--vh-acband:#C4B8F4;--vh-mkband:#C2AE98;
  --vh-subband:#BDB6CF;--vh-selband:#3A3842;--vh-lkband:#8FB2F2;--vh-glow:#6C46C4;--vh-press:rgba(0,0,0,.05);--vh-off:#f0f0f0;--vh-high:#e8e8e8;
  --vh-mc:#F4F1EA;--vh-ink:#202020;--vh-dot:rgba(0,0,0,.10);--vh-note:#FCFCFC;--vh-photo:#FFFFFF}
.vh-2-v [hidden]{display:none!important}
.vh-2-v .tap{cursor:pointer}
.vh-2-pg .rp{position:static;display:inline-block;margin-top:6px}
.vh-2-pg.mv{border:0;background:none;border-radius:0;overflow:visible}
/* 그림 밑 단추(눌러 보기 · 동작 줄이기) */
.vh-2-cbs{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.vh-2-cb{font:inherit;font-size:12px;line-height:1;padding:7px 11px;border:1px solid var(--ln,#ccc);background:var(--sf2,transparent);color:inherit;border-radius:999px;cursor:pointer}
.vh-2-cb.main{border-color:currentColor}
.vh-2-cb[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}
.vh-2-say{display:block;font-size:11.5px;color:var(--ink2,#666);margin-top:5px;min-height:1.4em}

/* ① 2단 머리 */
.vh-2-top .sv{display:inline-flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t2);flex:none;padding:0 4px;white-space:nowrap;position:relative}
.vh-2-top .sv.err{color:var(--v4-danger)}
.vh-2-top .ib{cursor:pointer}.vh-2-top .ib.gold{color:var(--vh-gold)}.vh-2-top .ib.ac{color:var(--vh-ac)}
.vh-2-top .tt small:empty{display:none}
.vh-2-top .tt small{color:var(--v4-t3)}
/* ② 육각 알약 — 눌림 · 끔 · 작은 것 · 떠 있는 것 */
.vh-2-v .v4-pill{--b:var(--vh-ctl)}
.vh-2-v .v4-pill.pr{--b:var(--v4-ivory)}
.ph.lt .vh-2-v .v4-pill.pr,.vh-2-v.lt .v4-pill.pr{--b:#202020}
.vh-2-v .v4-pill:active>span,.vh-2-v .v4-pill.prs>span{filter:brightness(1.35)}
.ph.lt .vh-2-v .v4-pill:active>span,.ph.lt .vh-2-v .v4-pill.prs>span{filter:brightness(.92)}
.vh-2-v .v4-pill.off{opacity:.38;pointer-events:none}
.vh-2-v .v4-pill.sm>span{height:36px;padding:0 15px;font-size:11.5px}
.vh-2-v .v4-pill.sm>span::before,.vh-2-v .v4-pill.sm>span::after{display:none}
.vh-2-v .v4-pill.sub{--b:var(--vh-sub);--f:var(--vh-subc);--t:var(--vh-sub)}
.vh-2-v .v4-pill.fo{outline:2px solid var(--v4-t1);outline-offset:2px}
.vh-2-tb{display:inline-flex;align-items:center;min-height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer}
.vh-2-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.vh-2-v .v4-pill.vh-2-fab>span{height:42px;padding:0 24px}
.ph.lt .vh-2-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}
/* 입력칸 — 포커스는 화면마다 앱 코드: accentTextFieldColors = 보라 · 그 밖 OutlinedTextField = M3 primary · SearchField = 커서만 */
.vh-2-v .v4-in{border-color:var(--vh-ctl)}
.vh-2-v .v4-in.on{border-color:var(--vh-ac);box-shadow:inset 0 0 0 .5px var(--vh-ac)}.vh-2-v .v4-in.on .lb{color:var(--vh-ac)}
.vh-2-v .v4-in.on.pri{border-color:var(--v4-t1);box-shadow:inset 0 0 0 .5px var(--v4-t1)}.vh-2-v .v4-in.on.pri .lb{color:var(--v4-t1)}
.vh-2-v .v4-in.err{border-color:var(--v4-danger)}.vh-2-v .v4-in.err .lb{color:var(--v4-danger)}
.vh-2-cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-2px}
.vh-2-find{gap:8px;color:var(--v4-t3)}.vh-2-find .ic{color:var(--v4-t2)}
/* ③ 괘선 알림 */
.vh-2-v .v4-toast .rl::after{background:var(--v4-t2)}
.vh-2-v .v4-toast.ac .rl::after{background:var(--vh-ac)}
/* 판 — 메뉴 · 시트 · 창 */
.vh-2-menu{position:absolute;z-index:6;width:196px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5);transform-origin:50% 0}
.vh-2-menu.upw{transform-origin:50% 100%}
.ph.lt .vh-2-menu{box-shadow:0 12px 26px rgba(0,0,0,.14)}
.vh-2-mi{display:flex;align-items:center;gap:10px;height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer;white-space:nowrap}
.vh-2-mi .ico{width:18px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vh-2-mi .tx{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis}
.vh-2-mi .ck{width:18px;display:grid;place-items:center;color:var(--vh-ac);flex:none}
.vh-2-mi:active,.vh-2-mi.prs{background:var(--vh-press)}
.vh-2-mi.off{opacity:.38;pointer-events:none}
.vh-2-mi.dg,.vh-2-mi.dg .ico{color:var(--v4-danger)}
.vh-2-menu hr{border:0;height:1px;background:var(--v4-ln);margin:3px 6px}
.vh-2-menu .lab{display:block;font-size:9px;color:var(--v4-t3);padding:6px 10px 2px}
.vh-2-sh{margin:0 0 4px}
.vh-2-sh small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vh-2-sh b{display:block;font:400 17px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-2-q{font-size:11px;line-height:1.55;color:var(--v4-t2);margin-top:6px;white-space:pre-line}
.vh-2-gl{font-size:9.5px;color:var(--v4-t2);margin:12px 2px 4px;letter-spacing:.02em}
.vh-2-dlg{top:50%;transform:translateY(-50%)}
.vh-2-dlg p.d{white-space:pre-line}
.vh-2-empty{display:flex;flex-direction:column;align-items:center;gap:8px;padding:0 26px;text-align:center}
.vh-2-empty>b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-2-empty>.v4-pill{margin-top:8px}
.vh-2-dia{list-style:none;margin:0;padding:0;text-align:left}
.vh-2-dia li{position:relative;padding-left:15px;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vh-2-dia li+li{margin-top:3px}
.vh-2-dia li::before{content:"";position:absolute;left:2px;top:.66em;width:5px;height:5px;background:var(--v4-t2);transform:rotate(45deg)}
/* 줄 — 앱 ListRow: 판 없이 가는 선 사이 */
.vh-2-r{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:5px 4px 5px 6px;box-sizing:border-box;color:var(--v4-t1);font-size:11.5px;border-top:1px solid var(--v4-ln)}
.vh-2-r:first-child{border-top:0}
.vh-2-r .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vh-2-r .tx{flex:1;min-width:0}
.vh-2-r .tx b{display:block;font-weight:400;font-size:12px;line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-r .tx i{display:block;font-style:normal;font-size:10px;line-height:1.4;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-r .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;font-size:11px;line-height:1.45}
.vh-2-r .tx i.mt{color:var(--v4-t3)}
.vh-2-r .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.vh-2-r.tap:active,.vh-2-r.prs{background:var(--vh-press)}
.vh-2-r.fo{outline:2px solid var(--v4-t1);outline-offset:-2px}
.vh-2-ck{width:18px;height:18px;border:1.5px solid var(--v4-t2);border-radius:2px;display:grid;place-items:center;flex:none;color:var(--vh-acon);box-sizing:border-box}
.vh-2-ck.on{background:var(--vh-ac);border-color:var(--vh-ac)}
/* 큰 가는 숫자 — 앱에 있는 개수만(블록 수 · 문서 수) */
.vh-2-num{flex:none;display:flex;flex-direction:column;align-items:flex-end;min-width:30px;line-height:1}
.vh-2-num b{display:block;font:200 22px/1 var(--fd);color:var(--v4-t1);font-variant-numeric:lining-nums tabular-nums;letter-spacing:.01em}
.vh-2-num small{display:block;font-size:9px;color:var(--v4-t3);margin-top:3px}
.vh-2-num.ch b{transition:transform .2s cubic-bezier(.05,.7,.1,1),opacity .2s}

/* ═════ 앱 패널 그대로 — 반대 색 띠 · 지금 = 보라 막대 + 면 (ProjectPanel.kt 100–330) ═════ */
.vh-2-pn{position:absolute;left:0;top:0;bottom:0;width:221px;background:var(--vh-band);color:var(--vh-onband);padding:30px 0 6px;display:flex;flex-direction:column;box-sizing:border-box;z-index:2}
.vh-2-pn.wd{padding-top:10px}
.vh-2-pn .hd{padding:6px 13px 11px 19px}
.vh-2-pn .hd b{display:block;font:700 17px/1.3 var(--fsr)}
.vh-2-pn .hd i{display:block;width:38px;height:1px;background:var(--vh-mkband);margin-top:7px}
.vh-2-pn .sq{display:flex;gap:6px;margin:0 13px 9px}
.vh-2-pn .sq span{flex:1;height:32px;display:grid;place-items:center;border:1px solid rgba(17,17,17,.16);background:rgba(17,17,17,.04);border-radius:9px;color:var(--vh-onband);box-sizing:border-box}
.ph.lt .vh-2-pn .sq span{border-color:rgba(252,252,252,.16);background:rgba(252,252,252,.04)}
.vh-2-pn .sq span.on{color:var(--vh-mkband)}
.vh-2-pn .fd{display:flex;align-items:center;gap:8px;min-height:41px;margin:0 13px 8px;padding:0 11px;border:1px solid rgba(17,17,17,.22);border-radius:11px;font-size:12.5px;color:var(--vh-onbandv);box-sizing:border-box}
.ph.lt .vh-2-pn .fd{border-color:rgba(252,252,252,.22)}
.vh-2-pn .fd .ic{color:var(--vh-subband)}
.vh-2-pi{position:relative;display:flex;align-items:center;gap:11px;min-height:38px;margin:1px 8px;padding:0 11px;border-radius:9px;font:600 12.5px/1.2 var(--fs);cursor:pointer}
.vh-2-pi .ic{color:var(--vh-subband);flex:none}
.vh-2-pi .t{margin-left:auto;font-size:9.5px;font-weight:600;color:var(--vh-onbandv)}
.vh-2-pi.on{background:var(--vh-selband);font-weight:700}
.vh-2-pi.on .ic{color:var(--vh-acband)}
.vh-2-pi.on::before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:2.4px;border-radius:2px;background:var(--vh-acband)}
.vh-2-pn .lb{font-size:9.5px;color:var(--vh-subband);padding:11px 19px 3px}
.vh-2-pd{display:flex;align-items:center;min-height:32px;padding:0 13px 0 19px;font-size:11px;color:var(--vh-onbandv);cursor:pointer;box-sizing:border-box}
.vh-2-pd .n{width:21px;flex:none;font:600 9.5px var(--fsr);color:var(--vh-mkband)}
.vh-2-pd .tl{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-pd.on{color:var(--vh-onband)}
.vh-2-pd .w{margin-left:6px;width:9.5px;height:9.5px;border-radius:50%;border:1.2px solid var(--vh-mkband);box-sizing:border-box;background:var(--vh-glow);background-clip:content-box;padding:1.2px;flex:none}
.vh-2-pd:active,.vh-2-pi:active{background:rgba(127,127,127,.12)}
.vh-2-pn .sc2{flex:1;min-height:0;overflow:hidden;margin-top:6px}
.vh-2-pn .ft{margin-top:auto}
/* 커버 서랍 */
.vh-2-drw{transform:translateX(-102%);transition:transform .2s cubic-bezier(.3,0,.8,.15);z-index:8;box-shadow:8px 0 24px rgba(0,0,0,.4)}
.vh-2-drw.op{transform:none;transition:transform .3s cubic-bezier(.05,.7,.1,1)}
.vh-2-drwdim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:7;opacity:0;pointer-events:none;transition:opacity .15s linear}
.vh-2-drwdim.op{opacity:1;pointer-events:auto;transition-duration:.2s}
.vh-2-edge{position:absolute;left:0;top:74px;bottom:110px;width:12px;z-index:5;cursor:e-resize}
.vh-2-edge::after{content:"";position:absolute;left:2px;top:50%;width:3px;height:44px;margin-top:-22px;border-radius:2px;background:var(--v4-ln2);opacity:.55}

/* ── 작은 움직임 = 앱 CvMotion ── */
@keyframes vh2-fade{from{opacity:0}to{opacity:1}}
@keyframes vh2-fadeout{from{opacity:1}to{opacity:0}}
@keyframes vh2-sheet{from{transform:translateY(100%)}to{transform:none}}
@keyframes vh2-sheetout{from{transform:none}to{transform:translateY(100%)}}
@keyframes vh2-menu{from{opacity:0;transform:scaleY(.9)}to{opacity:1;transform:none}}
@keyframes vh2-dlg{from{opacity:0;transform:translateY(-50%) scale(.96)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vh2-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes vh2-toast{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.vh-2-v .vh-2-up,.mv.go .vh-2-upmv{animation:vh2-sheet .3s cubic-bezier(.05,.7,.1,1) both}
.vh-2-v .vh-2-down{animation:vh2-sheetout .2s cubic-bezier(.3,0,.8,.15) both}
.vh-2-v .vh-2-dimin,.mv.go .vh-2-dimmv{animation:vh2-fade .2s cubic-bezier(.2,0,0,1) both}
.vh-2-v .vh-2-dimout{animation:vh2-fadeout .15s cubic-bezier(.2,0,0,1) both}
.vh-2-v .vh-2-menu.op{animation:vh2-menu .15s cubic-bezier(.2,0,0,1) both}
.vh-2-v .vh-2-dlg.op,.mv.go .vh-2-dlgmv{animation:vh2-dlg .3s cubic-bezier(.05,.7,.1,1) both}
.vh-2-v .vh-2-dlg.cl{animation:vh2-fadeout .15s cubic-bezier(.3,0,.8,.15) both}
.vh-2-v .v4-toast.op{animation:vh2-toast .2s cubic-bezier(.05,.7,.1,1) both}
.vh-2-v .v4-toast.op .rl{animation:vh2-rule .3s cubic-bezier(.2,0,0,1) both}

/* ── 큰 효과 무대(앱 WebGL 원본) ── */
.vh-2-v .lqt{position:absolute;inset:0}
.vh-2-v .lqt .trL{overflow:hidden;isolation:isolate}
.vh-2-v .lqm6{position:absolute;pointer-events:none;z-index:4;opacity:0;transition:opacity .15s linear}
.vh-2-v .lqm6.vh-2-on{opacity:1;transition:none}
.vh-2-v .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%}
.vh-2-v .lqm6 [data-a]{position:absolute}
/* 새 블록 잉크 한 방울(새 효과 300ms) — 블록 왼쪽 위(초상 자리)에서 번져 나가며 글이 드러남 */
@property --vh2r{syntax:'<length>';inherits:false;initial-value:0px}
@keyframes vh2-ink{from{--vh2r:0px}to{--vh2r:330px}}
@keyframes vh2-drop{0%{opacity:.55;transform:scale(.35)}100%{opacity:0;transform:scale(5.5)}}
.vh-2-v .vh-2-ink{-webkit-mask-image:radial-gradient(circle at var(--ix,18px) var(--iy,14px),#000 calc(var(--vh2r) - 16px),rgba(0,0,0,.4) calc(var(--vh2r) - 4px),transparent calc(var(--vh2r) + 10px));
  mask-image:radial-gradient(circle at var(--ix,18px) var(--iy,14px),#000 calc(var(--vh2r) - 16px),rgba(0,0,0,.4) calc(var(--vh2r) - 4px),transparent calc(var(--vh2r) + 10px));
  animation:vh2-ink .3s cubic-bezier(.05,.7,.1,1) both}
.vh-2-v .vh-2-ink::after{content:"";position:absolute;left:var(--ix,18px);top:var(--iy,14px);width:10px;height:10px;margin:-5px;border-radius:50%;background:radial-gradient(circle,var(--vh-ink),transparent 70%);
  animation:vh2-drop .3s cubic-bezier(.05,.7,.1,1) both;pointer-events:none}
.vh-2-v.vh-2-rmset .vh-2-ink,.vh-2-rmon .vh-2-ink{-webkit-mask-image:none;mask-image:none;animation:vh2-fade .15s linear both}
.vh-2-rmon .vh-2-ink::after{display:none}
body.rm .vh-2-v .vh-2-ink{-webkit-mask-image:none;mask-image:none;animation:vh2-fade .15s linear both}
body.rm .vh-2-v .vh-2-ink::after{display:none}

/* 동작 줄이기 — 작은 움직임은 즉시(투명도 150) */
body.rm .vh-2-v .vh-2-up,body.rm .mv.go .vh-2-upmv,body.rm .vh-2-v .vh-2-menu.op,body.rm .vh-2-v .vh-2-dlg.op,body.rm .mv.go .vh-2-dlgmv,body.rm .vh-2-v .v4-toast.op,
.vh-2-rmon .vh-2-up,.vh-2-rmon .vh-2-menu.op,.vh-2-rmon .vh-2-dlg.op,.vh-2-rmon .v4-toast.op{animation:vh2-fade .15s linear both!important}
body.rm .vh-2-v .vh-2-down,body.rm .vh-2-v .vh-2-dlg.cl,body.rm .vh-2-v .v4-toast.op .rl,body.rm .vh-2-v .vh-2-dimout,.vh-2-rmon .vh-2-down,.vh-2-rmon .v4-toast.op .rl{animation:none!important}
body.rm .vh-2-v .vh-2-drw,.vh-2-rmon .vh-2-drw{transition:none!important}
@media (prefers-reduced-motion:reduce){
 .vh-2-v .vh-2-up,.mv.go .vh-2-upmv,.vh-2-v .vh-2-menu.op,.vh-2-v .vh-2-dlg.op,.mv.go .vh-2-dlgmv,.vh-2-v .v4-toast.op{animation:vh2-fade .15s linear both!important}
 .vh-2-v .vh-2-down,.vh-2-v .vh-2-dlg.cl,.vh-2-v .v4-toast.op .rl,.vh-2-v .vh-2-dimout{animation:none!important}
 .vh-2-v .vh-2-ink{-webkit-mask-image:none;mask-image:none;animation:vh2-fade .15s linear both}.vh-2-v .vh-2-ink::after{display:none}
 .vh-2-v .vh-2-drw{transition:none}}

/* ═════ 원고 — 본문은 앱 그대로(장식 없음) ═════ */
.vh-2-ed{position:absolute;inset:0;background:var(--edbg,#111111)}
.ph.lt .vh-2-ed{--edbg:#F9F9F9}
.vh-2-bd{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,0px);display:flex;flex-direction:column;justify-content:flex-end;gap:8px;padding:0 10px 10px;overflow:hidden}
.vh-2-b{position:relative;flex:none;padding:3px;border-radius:9px;transition:transform .15s cubic-bezier(.2,0,0,1),box-shadow .15s,background-color .15s}
.vh-2-dl{display:flex;gap:8px;align-items:flex-start}
.vh-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px var(--v4-ln);background:var(--vh-off);display:grid;place-items:center;font:400 12px var(--fsr);color:var(--v4-t1)}
.vh-2-av svg.art{display:block;width:100%;height:100%}
.vh-2-dl .cl{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.vh-2-nm{font:600 11px/1.3 var(--fs);color:var(--v4-t1)}
.vh-2-nm.no{color:var(--v4-t2)}
.vh-2-tx{font-size:12.5px;line-height:1.6;color:var(--v4-t1)}
.vh-2-dr{border:1.2px dashed var(--v4-ln2);border-radius:11px;padding:7px 11px;font-size:11px;line-height:1.55;color:var(--v4-t2)}
.vh-2-sc{background:var(--vh-band);color:var(--vh-onband);padding:9px 11px;font:600 12.5px/1.5 var(--fsr)}
.vh-2-lk{color:var(--vh-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vh-2-sc .vh-2-lk{color:var(--vh-lkband)}
.vh-2-b.lift{z-index:4;background:var(--v4-pn);transform:scale(1.01);box-shadow:0 6px 16px rgba(0,0,0,.45),0 0 0 1px var(--v4-ln2)}
.ph.lt .vh-2-b.lift{box-shadow:0 6px 16px rgba(0,0,0,.14),0 0 0 1px var(--v4-ln2)}
.vh-2-b.on{box-shadow:0 0 0 1.5px var(--vh-ac)}
.vh-2-b.gone{display:none}
/* 입력 묶음 — 앱 Composer 자리 · 순서 그대로 */
.vh-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--v4-pn);border-top:1px solid var(--v4-ln);padding:6px 10px 9px;display:flex;flex-direction:column;gap:6px}
.vh-2-ctx{display:flex;align-items:center;gap:7px;min-height:38px;padding-left:10px;font-size:11px;color:var(--v4-t1);background:var(--vh-off)}
.vh-2-ctx .ic{color:var(--v4-t2);flex:none}
.vh-2-ctx b{flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-seg{display:flex;gap:2px;width:171px}
.vh-2-seg .v4-pill{flex:1;--b:transparent;--f:transparent;--t:var(--v4-t2)}
.vh-2-seg .v4-pill>span{width:100%;box-sizing:border-box;padding:0 8px}
.vh-2-seg .v4-pill.on{--b:var(--v4-ln2);--f:var(--vh-high);--t:var(--v4-t1)}
.vh-2-ir{display:flex;align-items:flex-end;gap:6px}
.vh-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;flex:none}
.vh-2-who .vh-2-av{width:30px;height:30px}
.vh-2-att{width:38px;height:38px;border-radius:50%;display:none;place-items:center;cursor:pointer;color:var(--v4-t1);flex:none}
.vh-2-cp[data-m=dr] .vh-2-who,.vh-2-cp[data-m=sc] .vh-2-who{display:none}
.vh-2-cp[data-m=dr] .vh-2-att{display:grid}
.vh-2-fd{flex:1;min-width:0;min-height:38px;display:flex;align-items:center;padding:6px 12px;border:1px solid var(--vh-ctl);font-size:12px;line-height:1.45;color:var(--v4-t1);background:var(--v4-in);box-sizing:border-box;cursor:text}
.vh-2-fd .pt{color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-cp[data-m=dr] .vh-2-fd{border-style:dashed;border-radius:11px}
.vh-2-cp[data-m=sc] .vh-2-fd{font-family:var(--fsr);font-weight:600;border-width:1.5px}
.vh-2-send{width:38px;height:38px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--vh-off);color:var(--v4-t3)}
.vh-2-send.go{background:var(--vh-ac);color:var(--vh-acon);cursor:pointer}
/* 장 목록 */
.vh-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:4px 12px 0}
.vh-2-chr{min-height:56px;padding-right:0}
.vh-2-chr .tx b{font:400 13.5px/1.35 var(--fsr)}
.vh-2-edw{position:absolute;left:221px;right:0;top:0;bottom:0;overflow:hidden}

/* ═════ 부품 상태 판 · 시간 막대 ═════ */
figure.pf.vh-2-specf{width:300px}
.vh-2-spec{width:300px;box-sizing:border-box;background:#111111;color:#eeeeee;padding:12px 12px 14px;border-radius:14px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.vh-2-spec.lt{background:#F9F9F9;color:#202020;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.vh-2-spec .sl{font-size:9.5px;color:var(--v4-t3);margin:12px 0 5px;letter-spacing:.02em}
.vh-2-spec .sl:first-child{margin-top:0}
.vh-2-spec .sr{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.vh-2-spec .cap{display:block;font-size:9px;color:var(--v4-t3);margin-top:3px;text-align:center}
.vh-2-spec .cell{display:flex;flex-direction:column;align-items:center}
.vh-2-load{display:flex;align-items:center;gap:8px;font-size:9.5px;color:var(--v4-t2)}
.vh-2-load i{width:14px;height:14px;border-radius:50%;border:1.5px solid var(--v4-ln2);border-top-color:var(--v4-t1);animation:vh2-spin .9s linear infinite;box-sizing:border-box}
@keyframes vh2-spin{to{transform:rotate(360deg)}}
body.rm .vh-2-load i{animation:none}
@media (prefers-reduced-motion:reduce){.vh-2-load i{animation:none}}
.vh-2-tl{position:relative;margin:4px 0 2px;font-size:9px;color:var(--v4-t2)}
.vh-2-tl .ax{position:relative;height:1px;background:var(--v4-ln2);margin:14px 0 18px}
.vh-2-tl .ax i{position:absolute;top:-3px;width:1px;height:7px;background:var(--v4-ln2)}
.vh-2-tl .ax i b{position:absolute;top:9px;left:-12px;width:24px;text-align:center;font-weight:400;font-size:8.5px;color:var(--v4-t3)}
.vh-2-tl .ln{position:relative;height:15px;margin-top:4px}
.vh-2-tl .ln span{position:absolute;top:0;height:13px;border-radius:2px;font-size:8.5px;line-height:13px;padding:0 4px;white-space:nowrap;overflow:hidden;box-sizing:border-box;color:#111}
.vh-2-tl .ln span.big{background:#C4B8F4}.vh-2-tl .ln span.sm{background:#b4b4b4}.vh-2-tl .ln span.new{background:#8FB2F2}.vh-2-tl .ln span.ok{background:transparent;border:1px dashed var(--v4-t2);color:var(--v4-t1)}
.vh-2-tl .lg{display:flex;gap:10px;flex-wrap:wrap;margin-top:6px}
.vh-2-tl .lg i{display:inline-block;width:9px;height:9px;border-radius:2px;vertical-align:-1px;margin-right:3px}
"""

# ───────── 공통 ─────────
SAVE = {"저장됨": ("vh2_cloud", ""), "저장 중": ("vh2_sync", ""), "저장 실패": ("vh2_err", "err")}
PROJECT = "은빛 궁전의 밤"


def save_html(state="저장됨"):
    i, c = SAVE[state]
    return f'<span class="sv{(" " + c) if c else ""}" data-sv>{ic(i, 13, 1.5)}<span data-svt>{state}</span></span>'


def tbar(title, small="", lead="menu", right=(), save=None, style="", lead_attrs=""):
    """2단 머리 위 막대 — 위 줄 = 앱에 있는 글(상위 화면 · 프로젝트 · 분류 이름)만. 앱은 제목이 위 · 작은 글이 아래(CvTopBar), 4판은 위아래만 바꿈."""
    ld = f'<span class="ld" {lead_attrs}>{ic(lead, 18, 1.5)}</span>' if lead else ""
    sv = save_html(save) if save else ""
    rt = ""
    for r in right:
        r = tuple(r) if isinstance(r, tuple) else (r,)
        name, tone, attrs = r[0], (r[1] if len(r) > 1 else ""), (r[2] if len(r) > 2 else "")
        rt += f'<span class="ib{(" " + tone) if tone else ""}" {attrs}>{ic(name, 18, 1.5)}</span>'
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-top vh-2-top"{st}>{ld}<span class="tt"><small>{small}</small><b>{title}</b></span>{sv}{rt}</div>'


def ctl(*buttons, rm=True, say=True):
    """그림 밑 단추 줄. buttons = (data 값, 글, main?) — data-vh2-run으로 내 모듈 JS만 받는다(페이지 공통 .rp · [data-act]와 겹치지 않게)."""
    b = "".join(f'<button type="button" class="vh-2-cb{" main" if m else ""}" data-vh2-run="{k}">{n}</button>' for k, n, m in buttons)
    if rm:
        b += '<button type="button" class="vh-2-cb" data-vh2-rm aria-pressed="false">동작 줄이기</button>'
    return f'<span class="vh-2-cbs">{b}</span>' + ('<span class="vh-2-say" aria-live="polite"></span>' if say else "")


def fig(body, dark=True, cls="", label="", sub="", attrs=""):
    out = phone(body, "ink", dark, cls=f"v4 v4g-ink vh-2-pg{(' ' + cls) if cls else ''}", label=label, sub=sub)
    return out.replace('<figure class="pf', f'<figure {attrs} class="pf', 1) if attrs else out


def wfig(body, label, sub, h=460, dark=True, cls="", w=640, attrs=""):
    return wide(body, "ink", dark, label=label, sub=sub, h=h, w=w).replace(
        'class="pf wide"', f'{attrs} class="pf wide v4 v4g-ink vh-2-pg{(" " + cls) if cls else ""}"', 1)


def wrap(inner, cls=""):
    return f'<div class="v4-v v4-s vh-2-v{(" " + cls) if cls else ""}">{inner}</div>'


def mi(label, icon, cls="", attrs="", end=""):
    return (f'<div class="vh-2-mi{(" " + cls) if cls else ""}" {attrs}><span class="ico">{ic(icon, 16, 1.5)}</span>'
            f'<span class="tx">{label}</span>{end}</div>')


def r_(title, sub="", icon=None, end="", cls="", attrs="", two=False, lead=""):
    ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>' if icon else ""
    sb = f'<i class="{"two" if two else ""}{" mt" if sub == "비어 있음" else ""}">{sub}</i>' if sub else ""
    return (f'<div class="vh-2-r{(" " + cls) if cls else ""}" {attrs}>{lead}{ico}<span class="tx"><b>{title}</b>{sb}</span>{end}</div>')


def numc(n, cap=""):
    return f'<span class="vh-2-num"><b>{n}</b>{f"<small>{cap}</small>" if cap else ""}</span>'


def sheet_head(small, title):
    return f'<div class="vh-2-sh"><small>{small}</small><b>{title}</b></div>'


def dlg(title, body, ok="삭제", hidden=False, cls="", ok_kind="dg"):
    """확인 창 — 판 + 남청 붓질 띠 제목(H에서 띠는 여기 한 곳) · 취소 / 확인 오른쪽 아래(앱 ConfirmDialog 자리)."""
    h = " hidden" if hidden else ""
    return (f'<div class="v4-pn v4-dlg vh-2-dlg{(" " + cls) if cls else ""}"{h}>' + band(title, sm=True)
            + f'<p class="d" data-pv>{body}</p><div class="v4-acts">' + pill("취소", attrs='data-a="no"')
            + pill(ok, ok_kind, attrs='data-a="yes"') + '</div></div>')


def empty_(title, lines, action=""):
    """앱 EmptyState(제목 + 안내 글) — 안내 글 문장을 ◆ 줄로 나눔(글은 그대로, 게임 「◆ 할 일」). 그림 없음."""
    li = "".join(f"<li>{x}</li>" for x in lines)
    return f'<div class="vh-2-empty"><b>{title}</b><ul class="vh-2-dia">{li}</ul>{action}</div>'


def replay():
    return '<button class="rp" type="button">다시 보기</button>'


def spec(inner, label, sub="", light=False, cls=""):
    lt = " lt" if light else ""
    return (f'<figure class="pf vh-2-specf{(" " + cls) if cls else ""}"><div class="v4-v{lt} vh-2-v vh-2-spec{lt}">{inner}</div>'
            f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption></figure>')


def timeline(total, lanes, ticks):
    """효과 시간 막대 — lanes = [(이름, [(시작, 끝, 글, 종류)])], 종류 big(앱 큰 효과) · sm(앱 작은 효과) · new(새 효과) · ok(다음 동작 가능)."""
    ax = "".join(f'<i style="left:{t / total * 100:.2f}%"><b>{t}</b></i>' for t in ticks)
    ln = ""
    for name, segs in lanes:
        sp = "".join(f'<span class="{k}" style="left:{a / total * 100:.2f}%;width:{max(1.5, (b - a) / total * 100):.2f}%" title="{t}">{t}</span>' for a, b, t, k in segs)
        ln += f'<div style="font-size:9px;color:var(--v4-t2);margin-top:6px">{name}</div><div class="ln">{sp}</div>'
    lg = ('<div class="lg"><span><i style="background:#C4B8F4"></i>앱 큰 효과</span><span><i style="background:#b4b4b4"></i>앱 작은 효과 · CvMotion</span>'
          '<span><i style="background:#8FB2F2"></i>새 효과</span><span><i style="border:1px dashed currentColor"></i>다음 동작 가능</span></div>')
    return f'<div class="vh-2-tl">{ln}<div class="ax">{ax}</div>{lg}</div>'


def table(rows):
    return ref_table(rows, head=("항목", "H", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


def spec_table(rows):
    return ref_table(rows, head=("부품 · 효과", "크기(dp · sp)", "색 · 선", "움직임(ms · 이징)"))


def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과", "비고"))


def notes(ref, sp, rv, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — H · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(ref)
            + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(sp)
            + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함 · 효과(한 번 · 기다림 · 겹침)</h3>' + review_table(rv) + extra)


# ═════════════════════ 앱 패널 그대로 ═════════════════════
CH_LIVE = [t for t, _ in M.CHAPTERS]


def panel(cur_dest="원고", cur_ch=None, cur_doc=None, drawer=False, ch_attr=False):
    """프로젝트 패널(ProjectPanel.kt 100–207) 앱 그대로: 반대 색 띠 · 작품 이름 + 금 선 · 네모 셋 · 찾기 · 목적지 · 즐겨찾기 N · 장(금 번호 · 쓰는 중 구슬) · 최근 위키 문서 · 앱 설정.
    지금 목적지 = 띠 위 옅은 면 + 왼쪽 3dp 보라 막대 + 보라 아이콘(PanelItem 282–307)."""
    def item(icon, label, trail=""):
        c = " on" if label == cur_dest else ""
        t = f'<span class="t">{trail}</span>' if trail else ""
        return f'<div class="vh-2-pi{c}">{ic(icon, 17, 1.5)}<span>{label}</span>{t}</div>'
    chs = "".join(f'<div class="vh-2-pd{" on" if i == cur_ch else ""}"{(" data-vh2ch=" + chr(34) + str(i) + chr(34)) if ch_attr else ""}>'
                  f'<span class="n">{i + 1}</span><span class="tl">{t}</span>'
                  f'{"<span class=w aria-label=\"쓰는 중\"></span>" if i == 1 else ""}</div>'
                  for i, t in enumerate(CH_LIVE[:4]))
    docs = "".join(f'<div class="vh-2-pd{" on" if t == cur_doc else ""}"><span class="tl">{t}</span></div>'
                   for t in ("에드먼드 그레이", "은 식기 도난", "실버리움"))
    cls = "vh-2-pn" + (" vh-2-drw" if drawer else " wd")
    return (f'<div class="{cls}"><div class="hd"><b>{PROJECT}</b><i></i></div>'
            f'<div class="sq"><span>{ic("vh2_books", 16, 1.5)}</span><span>{ic("set", 16, 1.5)}</span><span class="on">{ic("vh2_starf", 15, 1.2)}</span></div>'
            f'<div class="fd">{ic("search", 15, 1.5)}<span>이 프로젝트 검색</span></div>'
            + item("vh2_dash", "개요") + item("vh2_note", "원고") + item("vh2_hub", "추리 보드") + item("wiki", "위키")
            + item("vh2_staro", "즐겨찾기", "2")
            + f'<div class="sc2"><div class="lb">장</div>{chs}<div class="lb">최근 위키 문서</div>{docs}</div>'
            + f'<div class="ft">{item("vh2_tune", "앱 설정")}</div></div>')


# ═════════════════════ 원고 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT
# 장마다 블록(앱 데이터 예시 — 장 목록 「마지막 줄」 글을 그대로 씀)
CH_BLOCKS = {
    0: [("e1", "sc", None, "연회장, 자정 무렵"), ("e2", "dl", "왕비 엘리너", "오늘 밤의 은 식기는 선왕께서 남기신 것이에요. 하나도 빠짐없이 돌려놓으세요.")],
    1: BLOCKS,
    2: [("f1", "sc", None, "같은 날 정오, [[동쪽 회랑]]"), ("f2", "dr", None, "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.")],
    3: [("g1", "dl", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다.")],
}


def av(name, size=None, sel=False):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="vh-2-av"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="vh-2-lk">\1</span>', t)


def block(b, cls=""):
    """블록 = 앱 그대로(Blocks.kt 176–199): 대사 = 초상 36dp + 이름 + 글(말풍선 · 역할 없음), 지침 = 점선 상자, 장면 = 반대 색 띠."""
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="vh-2-dl">{av(who)}<div class="cl"><span class="vh-2-nm{"" if who else " no"}">{who or "이름 없음"}</span>'
                 f'<div class="vh-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="vh-2-dr">{linked(text)}</div>'
    else:
        inner = f'<div class="vh-2-sc">{linked(text)}</div>'
    return f'<div class="vh-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def body_blocks(cb, blocks=None, lift=None, sel=None, style="", top=74):
    out = []
    for b in (blocks if blocks is not None else BLOCKS):
        cls = " ".join(c for c, on in (("lift", b[0] == lift), ("on", b[0] == sel)) if on)
        out.append(block(b, cls))
    return f'<div class="vh-2-bd" style="--cb:{cb}px;top:{top}px;{style}">{"".join(out)}</div>'


def ed_head(title="사라진 은 식기", save="저장됨", style=""):
    return tbar(title, small="원고", lead="back", save=save, style=style)


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, focus=False):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="vh-2-ctx">{ic("pen" if k == "edit" else "vh2_ins", 15, 1.5)}<b>{label}</b><span class="vh-2-tb">{act}</span></div>'
    modes = "".join(pill(n, cls="sm" + (" on" if m == mode else ""), attrs=f'data-m="{m}"') for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = (f'<span>{text}<span class="vh-2-cur"></span></span>' if text
          else (f'<span class="pt">{ph}</span>' if not focus else f'<span><span class="vh-2-cur"></span></span><span class="pt">{ph}</span>'))
    send = "vh-2-send go" if text else "vh-2-send"
    return (f'<div class="vh-2-cp" data-m="{mode}">{c}<div class="vh-2-seg">{modes}</div>'
            f'<div class="vh-2-ir"><span class="vh-2-who" data-a="who" aria-label="화자 고르기">{av(who)}</span>'
            f'<span class="vh-2-att" data-a="att" aria-label="문서 연결">{ic("clip", 18, 1.5)}</span>'
            f'<div class="vh-2-fd{" on" if (focus or text) else ""}" data-a="fd">{fd}</div>'
            f'<span class="{send}" data-a="send" aria-label="보내기">{ic("vh2_send", 17, 1.5)}</span></div></div>')


CB = 98      # 입력 묶음 높이(종류 줄 36 + 입력 줄 38 + 여백)


def speaker_menu(current="리안", hidden=True, style=""):
    """화자 메뉴(Pickers.kt 50–90) 앱 그대로 — 묶음 「이 장의 화자 · 최근 쓴 순」 · 「인물」 · 이름 없음 · 새 인물…, 지금 = 보라 체크."""
    def person(n):
        on = n == current
        ck = f'<span class="ck">{ic("vh2_check", 16, 1.8)}</span>' if on else '<span class="ck"></span>'
        return (f'<div class="vh-2-mi" data-who="{n}"><span class="ico">{av(n, 22)}</span><span class="tx">{n}</span>{ck}</div>')
    rows = ('<span class="lab">이 장의 화자 · 최근 쓴 순</span>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<span class="lab">인물</span>' + person("왕비 엘리너") + "<hr>"
            + f'<div class="vh-2-mi" data-who=""><span class="ico">{ic("vh2_noname", 16, 1.5)}</span><span class="tx">이름 없음</span><span class="ck"></span></div>'
            + f'<div class="vh-2-mi"><span class="ico">{ic("vh2_padd", 16, 1.5)}</span><span class="tx">새 인물…</span><span class="ck"></span></div>')
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn vh-2-menu vh-2-spk upw"{st}{" hidden" if hidden else ""} role="menu">{rows}</div>'


def doc_sheet(hidden=True, extra_cls="", top=150):
    """문서 연결 시트(Pickers.kt 153–210) — 위키 문서 · 장을 골라 [[이름]]으로 넣음."""
    pages = [("에드먼드 그레이", "인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.", "person"),
             ("동쪽 회랑", "장소 · 식기장으로 이어지는 복도.", "place"),
             ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "person"),
             ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "place")]
    rows = "".join(r_(t, s, icon=i, cls="tap", attrs=f'data-pick="{t}"') for t, s, i in pages)
    chs = "".join(r_(t, s, icon="book", cls="tap", attrs=f'data-pick="{t}"', end=numc(n, "블록"))
                  for t, s, n in (("연회의 밤", "장", 31), ("동쪽 회랑", "장", 12)))
    h = " hidden" if hidden else ""
    return (f'<div class="v4-pn v4-sheet vh-2-docs{(" " + extra_cls) if extra_cls else ""}" style="top:{top}px"{h}><span class="hdl"></span>'
            + sheet_head("원고", "문서 연결")
            + '<div class="vh-2-q">선택한 문서 이름이 [[이름]]으로 들어가요. 블록에서 누르면 그 문서가 열려요.</div>'
            + f'<div class="v4-in vh-2-find" style="margin-top:10px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
            + f'<div class="vh-2-gl">위키</div><div>{rows}</div>'
            + f'<div class="vh-2-gl">원고</div><div>{chs}</div></div>')


def chapter_layer(ci, save="저장됨", wide_=False):
    """장 하나의 편집기 화면(물결 무대의 한 칸) — 위 막대 · 블록 · 입력 묶음 · 화자 메뉴."""
    title = CH_LIVE[ci]
    if wide_:
        return (f'<div class="vh-2-ed" data-ch="{ci}">' + ed_head(title, save=save, style="top:0")
                + body_blocks(CB, CH_BLOCKS[ci], top=50, style="padding:0 18px 10px")
                + composer("dl", "리안") + speaker_menu(style=f"left:12px;bottom:{CB - 40}px") + '</div>')
    return (f'<div class="vh-2-ed" data-ch="{ci}">' + ed_head(title, save=save) + body_blocks(CB, CH_BLOCKS[ci])
            + composer("dl", "리안") + speaker_menu(style=f"left:8px;bottom:{CB - 40}px") + '</div>')


def ed_live():
    """① 기본 — 물결(장 넘기기) · 잉크 방울(새 블록) · 저장 물결을 실제로."""
    pool = "".join(f'<template data-vh2tpl="{i}">{chapter_layer(i)}</template>' for i in (0, 2, 3))
    stage = (f'<div class="lqt vh-2-wv" data-tr="wave" style="{INK}"><div class="trL trA">{chapter_layer(1)}</div>'
             f'<div class="trL trB"></div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    save = (f'<div class="lqm6 vh-2-svh" data-mo="save" data-grp="vh2" style="left:0;right:0;top:24px;height:50px;{INK}">'
            '<i data-a="line"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = wrap(stage + save + '<span class="vh-2-edge" data-vh2="panel" aria-label="패널 열기(가장자리 밀기)"></span>'
                + '<div class="vh-2-drwdim" data-vh2="shut"></div>' + panel("원고", cur_ch=1, drawer=True, ch_attr=True) + pool)
    c = ctl(("send", "블록 보내기 → 잉크 · 저장 물결", True), ("panel", "패널 열기(가장자리 밀기)", False), ("next", "다음 장(물결)", False), ("prev", "이전 장(물결 거꾸로)", False))
    return fig(body, cls="vh-2-mlive", attrs='data-vh2fx="ms"',
               label="① 기본 — 장 편집기 · 새 블록 잉크 → 저장 물결 · 패널의 장 → 장 넘기기 물결 (눌러 보기)",
               sub="본문은 앱 그대로(대사 = 초상 36dp · 이름 · 글, 지침 점선, 장면 반대 색 띠 — Blocks.kt 176–199). 이 화면의 큰 효과는 장 넘기기 물결 하나: "
                   "왼쪽 가장자리(앱: 밀기, Root.kt 347) → 패널(앱 그대로 반대 색 띠) → 다른 장 → 서랍이 닫히는 동안 앱 물결 960ms(뒤 장은 거꾸로 700ms, LiquidNav.kt 63–69). "
                   "보내기 → 새 블록이 초상 자리에서 잉크 한 방울처럼 번지며 드러나고(300ms 새 효과 — 앱은 새 블록에 순간 표시가 없음, Editor.kt 286–303) → 이어서 「저장됨」 밑에 앱 저장 물결 900ms. "
                   "앱은 블록을 더하면 바로 저장해(ProjectStore.kt 103–111) 두 효과가 같은 순간에 나므로, H는 저장 물결을 잉크가 끝난 300ms 뒤로 미룬다(겹침 없음 · 입력은 0ms부터 됨). "
                   "입력칸을 누르면 예시 글, 초상 → 화자 메뉴(앱 자리 · 보라 체크)." + c)


JS_CORE = r"""
window.VH2 = window.VH2 || (() => {
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a));
  const bez = (x1, y1, x2, y2) => (x) => { x = cl(x); let lo = 0, hi = 1, t = .5; for (let i = 0; i < 28; i++) { t = (lo + hi) / 2; const bx = 3 * (1 - t) * (1 - t) * t * x1 + 3 * (1 - t) * t * t * x2 + t * t * t; if (bx < x) lo = t; else hi = t; }
    return 3 * (1 - t) * (1 - t) * t * y1 + 3 * (1 - t) * t * t * y2 + t * t * t; };
  const E = { emd: bez(.05, .7, .1, 1), ema: bez(.3, 0, .8, .15), std: bez(.2, 0, 0, 1) };
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.vh-2-kick-none', null); };
  // 내 보기로 묶기: id · grp를 바꿔 다른 모듈의 data-lq2 「tr:… · mo:…」 단추가 찾지 못하게, freeze는 이 모듈만 쓰게
  const own = (v) => { if (!v || v.__vh2) return; v.__vh2 = 1; v.id = 'vh2:' + (v.id || ''); v.grp = 'vh2'; let fz = v.freeze;
    Object.defineProperty(v, 'freeze', { get() { return fz; }, set(x) { if (v.__vh2o) fz = x; } }); };
  const at = (cv, t) => { const v = viewOf(cv); if (!v) return false; own(v); v.__vh2o = 1; v.freeze = t; v.__vh2o = 0; v.an = {}; v.dirty = true; kick(); return true; };
  const rm = (f) => document.body.classList.contains('rm') || (f && f.classList.contains('vh-2-rmon')) || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const RAF = new WeakMap();
  const run = (f, key, len, seek, done) => { const k = f.__vh2k || (f.__vh2k = {}); cancelAnimationFrame(k[key]); const t0 = performance.now();
    const tick = (now) => { const t = Math.min(len, now - t0); seek(t); if (t < len) k[key] = requestAnimationFrame(tick); else if (done) done(); };
    k[key] = requestAnimationFrame(tick); };
  const ready = (cb) => { const go = (n = 150) => { if (L() || n <= 0) { cb(); return; } requestAnimationFrame(() => go(n - 1)); };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => go()); else go(); };
  const reanim = (el, c) => { el.classList.remove(c); void el.offsetWidth; el.classList.add(c); };
  const k = (el) => { const r = el.getBoundingClientRect(); return r.width / (el.offsetWidth || 1); };
  const say = (f, t) => { const el = f.querySelector('.vh-2-say'); if (el) el.textContent = t; };
  const fade = (el, ms = 150) => el && el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: ms, easing: 'linear' });
  const drawSeal = (cv, t, b, paper) => {
    if (typeof GLX === 'undefined' || !GLX || GLX.lost) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return true;
    const d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(__MARKL__), uMet: .06, uPaper: GLX.lin(paper || '#111111'), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); cv.classList.add('on'); return true;
  };
  // 그림 밑 「동작 줄이기」 단추 — 그 그림에만
  document.addEventListener('click', (e) => { const b = e.target.closest('[data-vh2-rm]'); if (!b) return; const f = b.closest('figure');
    const on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', on ? 'true' : 'false'); f.classList.toggle('vh-2-rmon', on);
    say(f, on ? '동작 줄이기 켬 — 큰 효과는 끝 그림 · 투명도 150ms, 작은 움직임은 즉시' : '동작 줄이기 끔'); });
  return { cl, sg, E, L, viewOf, kick, own, at, rm, run, ready, reanim, k, say, fade, drawSeal };
})();
"""

JS_MS = r"""
(() => {
  const V = VH2;
  const PH = { dl: (w) => w ? w + '의 대사' : '대사', dr: () => '지침 (행동·연기 지시)', sc: () => '장면 (때·곳)' };
  const SAMPLE = { dl: '그럼 열쇠는 누가 마지막으로 보았습니까?', dr: '에드먼드가 허리춤의 열쇠를 꺼내 보인다.', sc: '같은 날 정오, 연회장' };
  const CK = '<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // 편집기 한 칸(.vh-2-ed)의 입력 묶음 · 화자 메뉴 · 보내기 — 어느 칸이든 같은 손잡이
  const wireEditor = (ed, onSend) => {
    const cp = ed.querySelector('.vh-2-cp'); if (!cp || ed.__vh2w) return; ed.__vh2w = 1;
    const menu = ed.querySelector('.vh-2-spk'), fd = cp.querySelector('.vh-2-fd'), who = cp.querySelector('.vh-2-who'), send = cp.querySelector('.vh-2-send'), bd = ed.querySelector('.vh-2-bd');
    let cur = '리안', curAv = who.innerHTML, txt = '';
    const paint = () => { fd.classList.toggle('on', !!txt); send.classList.toggle('go', !!txt);
      fd.innerHTML = txt ? '<span>' + esc(txt) + '<span class="vh-2-cur"></span></span>' : '<span class="pt">' + PH[cp.dataset.m](cur) + '</span>'; };
    ed.__vh2fill = () => { if (!txt) { txt = SAMPLE[cp.dataset.m]; paint(); } };
    ed.__vh2send = () => { if (!txt) ed.__vh2fill(); const t = cp.dataset.m, lk = esc(txt).replace(/\[\[(.+?)\]\]/g, '<span class="vh-2-lk">$1</span>');
      const b = document.createElement('div'); b.className = 'vh-2-b'; b.dataset.t = t;
      b.innerHTML = t === 'dl' ? '<div class="vh-2-dl">' + curAv + '<div class="cl"><span class="vh-2-nm' + (cur ? '' : ' no') + '">' + (cur || '이름 없음') + '</span><div class="vh-2-tx">' + lk + '</div></div></div>'
        : t === 'dr' ? '<div class="vh-2-dr">' + lk + '</div>' : '<div class="vh-2-sc">' + lk + '</div>';
      bd.appendChild(b); txt = ''; paint(); onSend && onSend(b); };
    ed.addEventListener('click', (e) => {
      const m = e.target.closest('.vh-2-seg [data-m]'), w = e.target.closest('.vh-2-spk [data-who]');
      if (m) { cp.dataset.m = m.dataset.m; cp.querySelectorAll('.vh-2-seg .v4-pill').forEach((x) => x.classList.toggle('on', x === m)); menu.hidden = true; txt = ''; paint(); return; }
      if (w) { cur = w.dataset.who; menu.querySelectorAll('.ck').forEach((c) => c.innerHTML = ''); const ck = w.querySelector('.ck'); if (ck) ck.innerHTML = CK;
        const a = w.querySelector('.vh-2-av'); curAv = a ? a.outerHTML.replace(/ style="[^"]*"/, '') : '<span class="vh-2-av">?</span>'; who.innerHTML = curAv; menu.hidden = true; paint(); return; }
      if (e.target.closest('[data-a=who]')) { menu.hidden = !menu.hidden; if (!menu.hidden) V.reanim(menu, 'op'); return; }
      if (e.target.closest('[data-a=fd]')) { menu.hidden = true; ed.__vh2fill(); return; }
      if (e.target.closest('[data-a=send]') && txt) { ed.__vh2send(); return; }
      if (!e.target.closest('.vh-2-spk')) menu.hidden = true;
    });
  };

  // ① 잉크 → 저장 물결 · 장 넘기기 물결
  document.querySelectorAll('figure[data-vh2fx=ms]').forEach((f) => {
    const host = f.querySelector('.lqt.vh-2-wv'), A = host && host.querySelector('.trA'), Bl = host && host.querySelector('.trB'), cv = host && host.querySelector('canvas.lqo');
    const sh = f.querySelector('.lqm6.vh-2-svh'), scv = sh.querySelector('canvas.lqo'), line = sh.querySelector('[data-a=line]');
    const drw = f.querySelector('.vh-2-drw'), dim = f.querySelector('.vh-2-drwdim');
    const pool = {}; f.querySelectorAll('template[data-vh2tpl]').forEach((t) => { pool[t.dataset.vh2tpl] = t.content.firstElementChild; });
    if (A) pool[1] = A.firstElementChild; else pool[1] = f.querySelector('.vh-2-ed');
    let cur = 1, busy = false;
    const active = () => A ? A.firstElementChild : pool[1];
    const place = () => { const ed = active(), sv = ed.querySelector('[data-sv]'); if (!sv) return; const r0 = sh.getBoundingClientRect(), r = sv.getBoundingClientRect(), kk = V.k(sh);
      line.style.cssText = `left:${(r.left - r0.left) / kk + 4}px;top:${(r.bottom - r0.top) / kk + 1}px;width:${r.width / kk - 8}px;height:2px`; };
    const setSave = (s) => { const ed = active(), t = ed.querySelector('[data-svt]'); if (t) t.textContent = s; };
    // 저장 물결(앱 SaveMoment 900) — 잉크가 끝난 뒤 시작
    const saveFx = () => { place(); setSave('저장됨');
      if (V.rm(f)) { V.say(f, '동작 줄이기 — 저장 물결 없이 「저장됨」 글자만(앱 그대로)'); return; }
      sh.classList.add('vh-2-on'); V.at(scv, 0);
      V.run(f, 'save', 900, (t) => V.at(scv, t / 900), () => { sh.classList.remove('vh-2-on'); }); };
    const onSend = (b) => { setSave('저장 중');
      if (V.rm(f)) { b.classList.add('vh-2-ink'); setTimeout(saveFx, 150); V.say(f, '동작 줄이기 — 새 블록 투명도 150ms · 저장 물결 없음'); return; }
      b.classList.add('vh-2-ink'); b.addEventListener('animationend', () => b.classList.remove('vh-2-ink'), { once: true });
      V.say(f, '잉크 0–300ms(새 효과) → 저장 물결 300–1200ms(앱 900) · 입력은 0ms부터 됨');
      setTimeout(saveFx, 300); };
    const wireAll = () => Object.values(pool).forEach((ed) => wireEditor(ed, onSend));
    // 서랍(패널)
    const openD = (on) => { if (!drw) return; drw.classList.toggle('op', on); dim.classList.toggle('op', on); };
    // 물결(앱 PageWave 960 / 거꾸로 700) — 서랍이 닫히는 동안 함께
    const go = (j) => { if (!A || busy || j === cur || !pool[j]) return; openD(false);
      const fwd = j > cur, len = fwd ? 960 : 700; busy = true;
      if (V.rm(f)) { A.replaceChildren(pool[j]); A.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150 }); cur = j; busy = false; syncPanel(); V.say(f, '동작 줄이기 — 물결 없이 바로(투명도 150ms)'); return; }
      if (fwd) { Bl.replaceChildren(pool[j]); }
      else { Bl.replaceChildren(pool[cur]); A.replaceChildren(pool[j]); }
      const p0 = fwd ? 0 : 1; if (!V.at(cv, p0)) Bl.style.clipPath = fwd ? '' : 'none';
      V.say(f, fwd ? '장 넘기기 물결 — 쓸고 들어옴 0–345 · 덮고 너울 –480 · 밀려 올라가며 다음 장 –960ms' : '거꾸로 — 위에서 밀려 내려와 덮고 이전 장 700ms');
      V.run(f, 'wave', len, (t) => { const p = fwd ? t / len : 1 - t / len; if (!V.at(cv, p)) Bl.style.clipPath = p > .5 ? 'none' : 'inset(100% 0 0 0)'; },
        () => { A.replaceChildren(pool[j]); Bl.replaceChildren(); V.at(cv, 0); Bl.style.clipPath = ''; cur = j; busy = false; syncPanel(); });
    };
    const syncPanel = () => { f.querySelectorAll('[data-vh2ch]').forEach((r) => r.classList.toggle('on', +r.dataset.vh2ch === cur)); };
    f.addEventListener('click', (e) => {
      const ch = e.target.closest('[data-vh2ch]'); if (ch) { go(+ch.dataset.vh2ch); return; }
      if (e.target.closest('[data-vh2=panel]')) { openD(true); return; }
      if (e.target.closest('[data-vh2=shut]')) { openD(false); return; }
      const b = e.target.closest('[data-vh2-run]'); if (!b) return; const a = b.dataset.vh2Run;
      if (a === 'send') { const ed = active(); ed.__vh2send && ed.__vh2send(); }
      if (a === 'panel') openD(!(drw && drw.classList.contains('op')));
      if (a === 'next') go(Math.min(3, cur + 1));
      if (a === 'prev') go(Math.max(0, cur - 1));
    });
    wireAll();
    f.__vh2 = { go, saveFx, onSend, seekWave: (p) => cv && V.at(cv, p), seekSave: (p) => { sh.classList.add('vh-2-on'); place(); V.at(scv, p); } };
    V.ready(() => { if (cv) V.at(cv, 0); V.at(scv, 0); place(); });
  });
})();
"""



# ───────── 원고 ②–⑧ ─────────
def ch_rows():
    out = []
    for i, (t, s) in enumerate(M.CHAPTERS):
        m = re.match(r"블록 (\d+) · (.*)", s)
        n, last = (m.group(1), m.group(2)) if m else (None, s)
        end = (numc(n, "블록") if n else "") + f'<span class="mo" data-a="more" aria-label="「{t}」 메뉴">{ic("vh2_more", 16, 1.6)}</span>'
        out.append(r_(t, last, end=end, cls="vh-2-chr tap", attrs=f'data-i="{i}"', two=True))
    return "".join(out)


def ms_list():
    menu = ('<div class="v4-pn vh-2-menu vh-2-cm" style="width:178px" hidden>' + mi("제목 수정", "pen")
            + mi("위로 옮기기", "vh2_up", attrs='data-u') + mi("아래로 옮기기", "vh2_down", attrs='data-d') + mi("보관", "vh2_box") + '</div>')
    b = wrap(tbar("원고", small=PROJECT, lead="menu", save="저장됨")
             + f'<div class="vh-2-ls">{ch_rows()}</div>'
             + pill("새 장", "pr", icon="plus", cls="vh-2-fab") + menu)
    return fig(b, cls="vh-2-mcl",
               label="② 메뉴 — 장 목록 ⋮ (눌러 보기)",
               sub="장 목록 = 앱 ListRow(줄 56px · 제목 명조 13.5px · 마지막 줄 2줄 11px · ⋮ 38px, 줄 사이 가는 선). 앱의 「블록 N · 마지막 줄」에서 블록 수만 오른쪽 큰 가는 숫자(금 22px)로 옮김 — 글은 그대로. "
                   "⋮ → 메뉴 150ms 표준: 제목 수정 · 위로 · 아래로 옮기기 · 보관(맨 위 「위로」 · 맨 아래 「아래로」 끔 38%, Manuscript.kt 241–245). 큰 효과 없음 — 장을 누르면 ①의 물결이 아니라 앱 기본 밀기(목록 → 장은 패널 목적지끼리가 아님, LiquidNav.kt 41–78).")


def ed_sheet():
    sh = doc_sheet(hidden=False, extra_cls="vh-2-upmv")
    b = wrap(ed_head() + body_blocks(CB) + composer("dr", "리안") + '<div class="v4-dim vh-2-dimmv"></div>' + sh)
    return fig(b, cls="mv",
               label="③ 시트 — 지침의 클립 → 「문서 연결」",
               sub="앱 CvModalBottomSheet(= M3 ModalBottomSheet, Overlays.kt 175–187)라 올라옴은 M3 기본 — 시안은 CvMotion 300ms 강조 감속 / 내려감 200ms 강조 가속으로 그림. 덮개 검정 32% 200 / 150ms(흐림 16dp는 시안에서 생략). "
                   "2단 머리 「원고 / 문서 연결」(띠 없음) · 안내 한 줄 · 「문서 이름 검색」 · 묶음 「위키」 · 「원고」(장 줄 끝 블록 수 = 큰 가는 숫자). 고르면 바로 닫히고 [[이름]](Pickers.kt 153–210). 큰 효과 없음. " + replay())


def block_menu():
    rows = (mi("수정", "pen", attrs='data-a="edit"')
            + mi("대사로 변경", "vh2_swap", "to-dl") + mi("지침으로 변경", "vh2_swap", "to-dr") + mi("장면으로 변경", "vh2_swap", "to-sc")
            + mi("위로 옮기기", "vh2_up") + mi("아래로 옮기기", "vh2_down") + mi("아래에 삽입", "vh2_ins")
            + "<hr>" + mi("삭제", "vh2_trash", "dg", attrs='data-a="del"'))
    return f'<div class="v4-pn vh-2-menu vh-2-bm" hidden>{rows}</div>'


def ed_confirm():
    d = ('<div class="v4-dim vh-2-dimin" hidden></div>'
         + dlg("블록을 삭제할까요?", f"「{M.preview(BLOCKS[2])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.", hidden=True, cls="vh-2-del"))
    tst = toast("블록을 삭제했어요", action="되돌리기", style=f"bottom:{CB + 10}px").replace('class="v4-toast', 'hidden class="v4-toast', 1)
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안") + block_menu() + d + tst)
    return fig(b, cls="vh-2-mdm",
               label="④ 확인 창 — 블록 길게 → 블록 메뉴 → 삭제 → 되돌리기 (눌러 보기)",
               sub="블록 0.45초 누름(마우스는 오른쪽 단추도) → 블록이 들림(판 면 · 그림자 · 1.01배 150ms, 앱 그대로) → 메뉴 150ms: 수정 · ○○로 변경 · 위로 · 아래로 · 아래에 삽입 · 괘선 · 삭제(붉은 글, Editor.kt 642–670). "
                   "「삭제」 → 확인 창 = 판 + 남청 붓질 띠 제목(H에서 띠는 여기 한 곳) · 300ms 강조 감속 / 150ms · 취소 / 삭제 오른쪽 아래(Editor.kt 538–546) → 괘선 사이 알림 「블록을 삭제했어요」 + 되돌리기(괘선 펴짐 300ms). 큰 효과 없음(삭제는 앱도 순간 효과 없음).")


def ms_empty():
    em = empty_("아직 장이 없어요", ["오른쪽 아래 +를 눌러 첫 장을 쓰세요.", "장 제목은 나중에 언제든 수정할 수 있어요."])
    b = wrap(tbar("원고", small=PROJECT, lead="menu", save="저장됨") + f'<div style="position:absolute;left:0;right:0;top:124px">{em}</div>'
             + pill("새 장", "pr", icon="plus", cls="vh-2-fab"))
    return fig(b, label="⑤ 빈 상태 — 장이 없는 원고",
               sub="앱 EmptyState 글 그대로(Manuscript.kt 111–116) — 안내 글 두 문장을 ◆ 줄 둘로 나눔(게임 「◆ 할 일」). 그림 · 빈 종이 · 늘 도는 움직임 없음. 「새 장」 = 아이보리 육각 알약.")


def ed_light():
    save = (f'<div class="lqm6 vh-2-svh" data-mo="save" data-grp="vh2" style="left:0;right:0;top:24px;height:50px;{INK_LT}">'
            '<i data-a="line"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    ed = '<div class="vh-2-ed">' + ed_head() + body_blocks(CB, sel="b5") + composer("dl", "리안") + speaker_menu(style=f"left:8px;bottom:{CB - 40}px") + '</div>'
    c = ctl(("send", "블록 보내기 → 잉크 · 저장 물결(밝게)", True))
    return fig(wrap(ed + save), dark=False, cls="vh-2-mlt", attrs='data-vh2fx="ms"',
               label="⑥ 밝게 — 같은 편집기 · 잉크 → 저장 물결(밝은 렌더링) (눌러 보기)",
               sub="밝게 바탕 #F9F9F9 · 입력 묶음 판 #FFFFFF · 장면 = 앱 반대 색 띠 #202020 · 지침 점선 #bbbbbb · 고른 블록 보라 #4B3AA6. "
                   "앱은 저장 물결 밝기를 위 막대 색으로 고른다(밝기 &lt; .5면 어두운 렌더링, Editor.kt 589–636) — 밝게는 #F9F9F9 위 밝은 렌더링. 잉크 방울은 먹 #202020이 번짐. 3단 글 #6b6b6b 5.2:1." + c)


def ed_wide():
    pool = "".join(f'<template data-vh2tpl="{i}">{chapter_layer(i, wide_=True)}</template>' for i in (0, 2, 3))
    stage = (f'<div class="lqt vh-2-wv" data-tr="wave" style="{INK}"><div class="trL trA">{chapter_layer(1, wide_=True)}</div>'
             f'<div class="trL trB"></div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    save = (f'<div class="lqm6 vh-2-svh" data-mo="save" data-grp="vh2" style="left:0;right:0;top:0;height:50px;{INK}">'
            '<i data-a="line"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = wrap(panel("원고", cur_ch=1, ch_attr=True) + f'<div class="vh-2-edw">{stage}{save}{pool}</div>')
    c = ctl(("send", "블록 보내기", False), ("next", "다음 장(물결)", True), ("prev", "이전 장", False))
    return wfig(body, h=560, attrs='data-vh2fx="ms"',
                label="⑦ 펼친 화면 — 앱 패널(늘 보임) + 편집기 · 패널의 장 → 편집기 칸만 물결 · 840dp (눌러 보기)",
                sub="넓은 창은 패널 280dp가 늘 보임(Root.kt 377) — 앱 그대로 반대 색 띠 · 지금 「원고」 = 옅은 면 + 3dp 보라 막대 · 장 번호 금 · 쓰는 중 구슬(ProjectPanel.kt 100–330). "
                    "패널의 장을 누르면 편집기 칸(패널 오른쪽)만 물결로 덮이고 패널은 그대로 — 앱 LiquidTransitionHost가 NavDisplay 자리만 덮는 것과 같다. 큰 효과는 이 물결 하나." + c)


def ms_spec():
    seg = "".join(f'<span class="cell"><span class="vh-2-seg" style="width:auto">{pill("대사", cls="sm" + c)}</span><span class="cap">{cap}</span></span>'
                  for c, cap in (("", "기본"), (" prs", "눌림"), (" on", "고름 · 면 + 테"), (" off", "끔 38%")))
    bar = ('<div style="display:flex;gap:12px;align-items:center;height:38px;padding:0 8px;border:1px solid var(--v4-ln)" class="vh-2-top">'
           + save_html("저장 중") + save_html("저장됨") + save_html("저장 실패") + '<span class="vh-2-load"><i></i>불러오는 중</span></div>')
    blocks = ('<div style="display:flex;flex-direction:column;gap:8px">'
              + block(BLOCKS[2]) + block(("x", "dl", None, "누가 문을 닫았는지 아무도 몰랐다.")) + block(BLOCKS[3], "on") + '</div>')
    tl1 = timeline(1300, [("보내기 → 새 블록", [(0, 300, "잉크 300", "new"), (300, 1200, "저장 물결 900(앱)", "big")]),
                          ("입력", [(0, 1300, "0ms부터 다음 블록 쓰기", "ok")])], (0, 300, 600, 900, 1200))
    tl2 = timeline(1300, [("패널의 장 → 서랍 닫힘", [(0, 200, "서랍 200", "sm")]), ("다음 장", [(0, 960, "물결 960(앱)", "big")]),
                          ("이전 장", [(0, 700, "물결 거꾸로 700(앱)", "big")]),
                          ("다음 동작", [(960, 1300, "960–", "ok")])], (0, 300, 600, 960, 1300))
    inner = ('<div class="sl">효과 시간 — 보내기(잉크 뒤에 저장 물결, 겹침 없음)</div>' + tl1
             + '<div class="sl">효과 시간 — 장 넘기기(서랍이 닫히는 동안 물결 시작)</div>' + tl2
             + '<div class="sl">종류 고르기 — 알약 36px(46dp) · 고름 = 판 면 + 1px 테(앱 CvSegmented)</div><div class="sr">' + seg + '</div>'
             + '<div class="sl">저장 상태 · 불러오는 중(불러오는 동안만 도는 원)</div>' + bar
             + '<div class="sl">블록 — 기본 · 이름 없음 · 고름(보라 테 1.5px)</div>' + blocks)
    return spec(inner, "⑧ 원고 부품 상태 · 효과 시간 — 기본 · 눌림 · 고름 · 끔 · 오류 · 불러오는 중",
                "보라 = 고른 블록 · 보내기 · 지금 화자, 남청 = 링크(앱 link), 금 = 장 목록 큰 숫자 · 패널 장 번호. 오류 = 「저장 실패」 #F2B8B5.")


MS_REF = [
    ("큰 효과 — 장 넘기기 물결", "앱 PageWave 그대로 960 / 700ms, 패널의 장 → 장에서 한 번", "S1 은이 방을 덮으며 장면이 바뀜(sp-motion-vfx.md 1절 S1 · 59줄)", "고르는 조건 · 길이 · 셰이더(LiquidNav.kt 41–78 · Transitions.kt 38–46)"),
    ("저장 물결", "앱 SaveMoment 900ms, 「저장됨」 밑 — 새 블록일 땐 잉크 뒤 300ms에 시작", "—(앱 효과)", "그림 · 자리 · 밝기 고름(Editor.kt 589–636)"),
    ("새 블록 잉크 한 방울(새 효과)", "초상 자리에서 원형으로 번지며 드러남 300ms 강조 감속 + 작은 먹 방울", "잉크 번짐 — 일정 진행 레일(sp-gap-fill-browser.md 1.6절)", "새 블록 = 앱은 순간 표시 없음(Editor.kt 286–303) → 새로 더함"),
    ("위 막대", "2단 머리: 작은 「원고」 / 장 제목 + 저장 상태", "2단 머리 — 5", "← · 제목 · 저장 상태 · 순서만 위아래 반대"),
    ("블록 · 입력 묶음", "앱 그대로(대사 = 초상 · 이름 · 글, 역할 없음)", "—", "Blocks.kt 176–199 · Composer 자리 · 순서 · 자리 글"),
    ("화자 메뉴", "판 + 줄 38px · 지금 = 보라 체크", "—", "항목 · 순서 · 묶음 이름 · 여는 자리(Pickers.kt 50–90)"),
    ("장 목록", "ListRow + 블록 수 = 큰 가는 숫자(금)", "큰 가는 숫자 — 7", "제목 · 마지막 줄 · 메뉴 항목(Manuscript.kt 241–245)"),
    ("확인 창 · 알림", "판 + 남청 붓질 띠 제목 · 괘선 사이 알림 + 되돌리기", "붓질 띠 — 5 · 괘선 알림 — 4", "글 · 단추 자리(Editor.kt 368 · 538–546)"),
    ("빈 상태", "제목 + ◆ 줄 둘(글 그대로)", "◆ 할 일 — 4", "Manuscript.kt 111–116"),
    ("패널", "앱 그대로(반대 색 띠 · 보라 막대 · 금 번호 · 쓰는 중 구슬)", "—", "ProjectPanel.kt 100–330 전부"),
]
MS_SPEC = [
    ("물결(앱)", "편집기 칸 전체", "먹 #111111 위 은(밝게 #F9F9F9 위 밝은 렌더링)", "앞으로 960 · 뒤로 700ms(셰이더 안 단계: 쓸고 들어옴 · 덮고 너울 · 밀려 올라감)"),
    ("저장 물결(앱)", "「저장됨」 글 폭 · 밑 2dp", "앱 그대로", "900ms · done .8"),
    ("잉크 방울(새)", "반지름 0 → 420dp · 가장자리 20dp 흐림 · 방울 12dp", "블록 글 자체가 드러남(색 더하지 않음) · 방울 = 글 색", "300ms cubic-bezier(.05,.7,.1,1) · 저장 물결은 300ms 뒤"),
    ("위 막대", "64dp · 위 줄 11sp · 제목 19sp", "먹 · 아이콘 #b4b4b4", "—"),
    ("블록", "초상 36dp · 이름 14sp · 글 16sp 줄 1.6 · 블록 사이 10dp", "앱 그대로 · 고름 보라 1.5dp", "들림 150ms 표준"),
    ("메뉴", "폭 248dp · 줄 48dp · 글 14sp", "판 #1a1a1a / #FFF + 1dp 테", "150ms 표준 scaleY .9→1"),
    ("시트", "손잡이 40×4dp · 줄 58dp", "판 · 덮개 검정 .32(흐림 16dp 생략)", "M3 기본(시안 300 / 200ms) · 덮개 200 / 150"),
    ("확인 창", "좌우 25dp · 띠 제목 · 알약 48dp", "판 + 1dp 테 · 띠 남청 붓질", "300ms 강조 감속 / 150ms"),
    ("알림", "알약 48dp · 글 14.5sp", "괘선 + 가운데 마름모", "올라옴 200 + 괘선 300ms"),
    ("큰 숫자", "28sp 가는 세리프 · 캡션 11sp", "금 #C2AE98 / #76685A", "—"),
    ("동작 줄이기", "—", "—", "물결 → 투명도 150 · 저장 물결 없음(글자만) · 잉크 → 투명도 150 · 작은 움직임 즉시"),
]
MS_REVIEW = [
    ("효과", "화면마다 큰 효과 한 번", "① · ⑦ = 장 넘기기 물결 하나. 잉크(300) · 저장 물결(작은 앱 효과)은 보낼 때만", "②–⑤ 큰 효과 없음"),
    ("효과", "기다림", "보내기 0ms(입력은 막지 않음) · 장 넘기기 960ms(앱 값 그대로 — 600ms 상한을 넘지만 앱 값)", "정해 주실 것: 물결 960 유지?"),
    ("효과", "겹침", "앱은 보내자마자 저장(ProjectStore.kt 103–111)이라 잉크와 저장 물결이 같은 순간 → H는 저장 물결을 300ms 미룸. 이어서 보내면 잉크는 블록마다, 저장 물결은 마지막 것만", "앱에 넣으려면 SaveMoment 시작을 늦추는 코드 수정"),
    ("효과", "늘 도는 움직임", "없음(불러오는 중 원만, 불러오는 동안)", ""),
    ("효과", "폴드8 성능", "물결 전체 화면 셰이더 960ms · 잉크는 CSS 마스크(앱은 RenderEffect 원 마스크 예정)", "미측정"),
    ("사용성", "누르는 크기", "알약 36–42px · 초상 · 클립 · 보내기 38px · 장 줄 56px · ⋮ · 메뉴 줄 38px", "하한 38px 지킴"),
    ("사용성", "글 · 대비", "본문 12.5px · 보조 9.5px 이상. #eeeeee 16.3:1 · 금 숫자 8.6:1 · 밝게 3단 5.2:1", "WCAG AA"),
    ("사용성", "흐름", "앱 그대로(화자 메뉴는 초상 위 · 삭제는 메뉴 맨 아래 · 창 오른쪽 아래)", ""),
    ("난잡함", "장식 종류(폰 하나)", "편집기 1: 2단 머리 / 목록 2: 2단 머리 · 큰 숫자 / 창 3: + 붓질 띠 · 괘선", "본문 블록 장식 0"),
    ("난잡함", "강조색 자리(폰 하나)", "금 0(편집기) · 4(목록 숫자) · 보라 1–3(보내기 · 화자 · 고른 블록) · 남청 링크 3(앱 글자색)", ""),
]


# ═════════════════════ 추리 보드 ═════════════════════
BOARD_CSS = r"""
/* ═════ 추리 보드 — 단서판 종이 · 사진은 이 화면에만. 바탕 = 앱 먹 + 앱 점 격자, 선 = 앱 그대로 ═════ */
.vh-2-cv{position:absolute;left:0;right:0;top:74px;bottom:0;background:radial-gradient(circle,var(--vh-dot) 0 .9px,transparent 1.1px) 0 0/19px 19px,transparent;overflow:hidden}
.vh-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.vh-2-ln path{fill:none;stroke:var(--vh-sub);stroke-width:1.2;stroke-linecap:round}
.vh-2-ln .ft path{stroke-dasharray:4 3.2}
.vh-2-ln polygon{fill:var(--vh-sub);stroke:none}
.vh-2-ln text{font:600 9.5px var(--fs);fill:var(--vh-lk);paint-order:stroke;stroke:var(--edbg,#111111);stroke-width:3px;stroke-linejoin:round}
.ph.lt .vh-2-ln text{stroke:#F9F9F9}
.vh-2-ln .new{opacity:0}
.vh-2-ln .new.on{opacity:1}
.vh-2-ln .new text{opacity:0}.vh-2-ln .new.named text{opacity:1;transition:opacity .15s}
.vh-2-c{position:absolute;cursor:pointer;filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.55)) drop-shadow(1px 4px 6px rgba(0,0,0,.35));transition:transform .15s cubic-bezier(.2,0,0,1)}
.ph.lt .vh-2-c{filter:drop-shadow(0 1px 1px rgba(0,0,0,.22)) drop-shadow(1px 3px 5px rgba(0,0,0,.16))}
.vh-2-n{position:absolute;inset:0;background:var(--vh-note);color:#202020;padding:10px 11px 9px;font-size:11px;line-height:1.4;box-sizing:border-box}
.vh-2-n .k{display:block;font-size:9px;color:#646464;margin-bottom:2px}
.vh-2-n .ft{position:absolute;right:10px;bottom:7px;font-size:9px;color:#646464}
.vh-2-p{position:absolute;inset:0;background:var(--vh-photo);padding:4px 4px 0}
.vh-2-p svg.art{display:block;width:100%}
.vh-2-p .cp{display:block;padding:3px 2px 0;font-size:11px;line-height:1.25;color:#202020;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-p .cp i{font-style:normal;color:#646464;font-size:9px;margin-left:4px}
.vh-2-c .sel{position:absolute;inset:-5px;border:1.5px solid var(--vh-ac);opacity:0;transition:opacity .15s;pointer-events:none}
.vh-2-c.on .sel{opacity:1}
.vh-2-c.on{transform:translateY(-2px)}
.vh-2-c.miss{filter:none;opacity:.55}
.vh-2-c.miss .vh-2-p{background:none;outline:1px dashed var(--vh-ctl);outline-offset:-1px}
.vh-2-c.miss .vh-2-p svg{opacity:.25}
.vh-2-c.miss .cp{color:var(--v4-t1)}.vh-2-c.miss .cp i{color:var(--v4-t2)}
.vh-2-v .vh-2-pinin{animation:vh2-pin .2s cubic-bezier(.05,.7,.1,1) both}
@keyframes vh2-pin{from{opacity:0;transform:translateY(-5px)}to{opacity:1;transform:none}}
body.rm .vh-2-v .vh-2-pinin,.vh-2-rmon .vh-2-pinin{animation:vh2-fade .15s linear both}
.vh-2-fitb{position:absolute;right:8px;top:8px;z-index:2}
.vh-2-stale{position:absolute;left:8px;top:8px;z-index:2}
.vh-2-acts{left:8px;right:8px;bottom:10px;padding:7px;box-shadow:0 10px 24px rgba(0,0,0,.5);animation:vh2-toast .2s cubic-bezier(.05,.7,.1,1) both}
.ph.lt .vh-2-acts{box-shadow:0 8px 20px rgba(0,0,0,.14)}
.vh-2-acts .hd{font:400 13px/1.3 var(--fsr);color:var(--v4-t1);padding:0 3px 7px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-acts .hd i{font:9.5px var(--fs);font-style:normal;color:var(--v4-t2);margin-left:6px}
.vh-2-acts .rw{display:flex;gap:4px}
.vh-2-ac{flex:1;height:46px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:9.5px;color:var(--v4-t1);border:1px solid var(--v4-ln2);cursor:pointer;box-sizing:border-box}
.vh-2-ac .ic{color:var(--v4-t2)}
.vh-2-ac.pr{background:var(--v4-ivory,#F4F1EA);border-color:var(--v4-ivory,#F4F1EA);color:#202020}.vh-2-ac.pr .ic{color:#202020}
.ph.lt .vh-2-ac.pr,.vh-2-spec.lt .vh-2-ac.pr{background:#202020;border-color:#202020;color:#F4F1EA}.ph.lt .vh-2-ac.pr .ic,.vh-2-spec.lt .vh-2-ac.pr .ic{color:#F4F1EA}
.vh-2-ac.off{opacity:.38;pointer-events:none}
.vh-2-ac:active,.vh-2-ac.prs{background:var(--vh-press);border-color:var(--vh-ctl)}
.vh-2-hint{top:84px;bottom:auto}
.vh-2-pair{display:flex;align-items:center;gap:8px;font:400 13px/1.3 var(--fsr);color:var(--v4-t1);margin-top:10px}
.vh-2-pair i{font-style:normal;color:var(--v4-t2)}
.vh-2-sheet .v4-in{margin-top:16px}
.vh-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
.vh-2-ft{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.vh-2-side{position:absolute;right:0;top:50px;bottom:0;width:229px;background:var(--v4-pn);border-left:1px solid var(--v4-ln);padding:12px;box-sizing:border-box}
.vh-2-side .shd{display:flex;gap:10px;align-items:center;padding:2px 2px 10px}
.vh-2-side .shd .ic{color:var(--v4-t2);flex:none}
.vh-2-side .shd b{display:block;font:400 17px/1.25 var(--fsr)}.vh-2-side .shd small{display:block;font-size:9.5px;color:var(--v4-t2);margin-top:2px}
.vh-2-side .acol{display:grid;gap:5px;margin:4px 0 6px}
.vh-2-side .acol .v4-pill>span{justify-content:flex-start;padding-left:22px}
.vh-2-cn{display:flex;align-items:center;min-height:38px;border-top:1px solid var(--v4-ln);font-size:11px;gap:4px}
.vh-2-cn .a{width:16px;color:var(--v4-t2)}.vh-2-cn .t{flex:1;font-weight:600}.vh-2-cn .l{font-size:9.5px;color:var(--vh-lk)}
.vh-2-cn .e{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
/* 사건 해결 띠(앱 CaseSolvedBand 220dp) */
.vh-2-band{position:absolute;left:0;right:0;top:223px;height:174px;z-index:6;opacity:0;pointer-events:none;background:#111111}
.vh-2-band.live{pointer-events:auto;cursor:pointer}
.vh-2-band .st6{position:absolute;inset:0}
.vh-2-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.vh-2-band .st6.lqon canvas{opacity:1}
.vh-2-band .lqm6{opacity:1;inset:0}
"""

WIKI_CSS = r"""
/* ═════ 위키 — 앱 그대로 먹 바탕 문서(종이 없음) ═════ */
.vh-2-pg2{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:4px 13px 0}
.vh-2-chipr{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;margin:10px -13px 10px;padding:0 13px}
.vh-2-chipr::-webkit-scrollbar{display:none}
.vh-2-chipr .v4-pill>span{gap:5px;padding:0 13px}
.vh-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.vh-2-card{min-height:118px;padding:9px 9px 7px;display:flex;flex-direction:column;gap:3px;background:var(--v4-pn);border:1px solid var(--v4-ln);cursor:pointer;box-sizing:border-box;border-radius:3px}
.vh-2-card:active,.vh-2-card.prs{background:var(--vh-high)}
.vh-2-card .hd{display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--v4-t2)}
.vh-2-card .ti{display:flex;align-items:center;gap:3px;font:400 13.5px/1.3 var(--fsr);color:var(--v4-t1);margin-top:2px}
.vh-2-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-card .ds{font-size:11px;line-height:1.4;color:var(--v4-t2);height:31px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vh-2-card .af{display:flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t2);height:15px;margin-top:auto}
.vh-2-pt{flex:none;line-height:0;box-shadow:0 0 0 1px var(--v4-ln2);border-radius:50%;overflow:hidden}
.vh-2-pt svg.art{display:block}
.vh-2-bdg{flex:none;width:25px;height:25px;display:grid;place-items:center;border:1px solid var(--v4-ln2);border-radius:50%;color:var(--v4-t2);box-sizing:border-box}
.vh-2-fav{color:var(--vh-gold);flex:none;display:inline-grid}
.vh-2-wempty{grid-column:1/-1;padding:30px 0 0}
.vh-2-doc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:10px 14px 0}
.vh-2-head{display:flex;gap:12px;align-items:flex-start}
.vh-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.vh-2-head h3{margin:0;word-break:keep-all;display:flex;align-items:center;gap:5px;font:400 21px/1.25 var(--fd);color:var(--v4-t1)}
.vh-2-sb{font-size:11.5px;line-height:1.45;color:var(--v4-t2)}
.vh-2-aff{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:var(--v4-t2)}
.vh-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.vh-2-tag{font-size:9.5px;color:var(--vh-sub);border:1px solid var(--vh-sub);padding:2px 9px;border-radius:999px;opacity:.9}
.vh-2-ib{position:relative;border:1px solid var(--v4-ln);margin-top:12px;background:var(--v4-pn);border-radius:3px;overflow:hidden}
.vh-2-ib::before{content:"";position:absolute;left:0;right:0;top:0;height:1.6px;background:var(--vh-gline);z-index:1}
.vh-2-ib .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid var(--v4-ln);font-size:11px;color:var(--v4-t1)}
.vh-2-ib .r:first-of-type{border-top:0}
.vh-2-ib .r.lkr{min-height:38px}
.vh-2-ib .r i{font-style:normal;font-size:9.5px;color:var(--v4-t2);width:66px;flex:none}
.vh-2-ib .r .tm{color:var(--vh-gold);font-weight:600}
.vh-2-ibh{display:flex;align-items:center;gap:9px;padding:9px 11px;background:var(--vh-mc);border-bottom:1px solid var(--v4-ln)}
.vh-2-ibh b{display:block;font:400 15px/1.25 var(--fd);color:var(--v4-t1)}
.vh-2-ibh small{display:block;font:600 10px var(--fsr);color:var(--vh-gold);margin-top:1px}
.vh-2-ibh .bx{width:28px;height:28px;display:grid;place-items:center;border:1px solid var(--vh-gold);border-radius:50%;color:var(--vh-gold);flex:none}
.vh-2-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;border-bottom:1px solid var(--v4-ln2);font:400 16px/1.3 var(--fsr);color:var(--v4-t1)}
.vh-2-sec .no{margin-right:7px}.vh-2-sec .tx{flex:1}
.vh-2-sec .fo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);margin-right:-8px}
.vh-2-pp{font-size:12px;line-height:1.65;color:var(--v4-t1);margin:8px 0 0}
.vh-2-fn{color:var(--vh-lk);font-size:9px;vertical-align:super;font-weight:600}
.vh-2-h{font:400 16px/1.3 var(--fsr);color:var(--v4-t1);margin:16px 0 4px}
.vh-2-h.s{font-size:13px;color:var(--v4-t2);margin-top:10px}
.vh-2-h:first-child{margin-top:4px}
.vh-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:var(--v4-t1);padding:6px 0;border-top:1px solid var(--v4-ln)}
.vh-2-fl b{color:var(--vh-lk);font-weight:600;width:30px;flex:none}
.vh-2-rl{display:flex;align-items:center;min-height:38px;border-top:1px solid var(--v4-ln);gap:10px;cursor:pointer}
.vh-2-rl .n{flex:1;font:400 12.5px var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-rl .l{font-size:11px;color:var(--vh-lk)}
.vh-2-ev{display:flex;gap:8px;min-height:38px;border-top:1px solid var(--v4-ln);padding:7px 0;align-items:flex-start;box-sizing:border-box}
.vh-2-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:var(--vh-gold);line-height:1.4}
.vh-2-ev .n{font:400 12.5px/1.3 var(--fsr);color:var(--v4-t1)}
.vh-2-ev .n small{display:block;font:10px var(--fs);color:var(--v4-t2);margin-top:2px}
.vh-2-wcols{position:absolute;left:221px;right:0;top:50px;bottom:0;display:flex}
.vh-2-wcols>.l{flex:1;min-width:0;padding:12px 16px 0;overflow:hidden}
.vh-2-wcols>.r{width:196px;flex:none;border-left:1px solid var(--v4-ln);padding:12px 12px 0;overflow:hidden;box-sizing:border-box}
.vh-2-wcols>.r .vh-2-ib{margin-top:0}
.vh-2-kc{display:flex;gap:2px;padding:3px;background:var(--vh-off);margin-top:10px;clip-path:polygon(12px 0,calc(100% - 12px) 0,100% 50%,calc(100% - 12px) 100%,12px 100%,0 50%)}
.vh-2-kc span{flex:1;min-height:32px;display:flex;padding:1px;cursor:pointer;clip-path:polygon(8px 0,calc(100% - 8px) 0,100% 50%,calc(100% - 8px) 100%,8px 100%,0 50%)}
.vh-2-kc span i{flex:1;display:grid;place-items:center;font-style:normal;font-size:10.5px;font-weight:600;color:var(--v4-t2);white-space:nowrap;clip-path:polygon(7.5px 0,calc(100% - 7.5px) 0,100% 50%,calc(100% - 7.5px) 100%,7.5px 100%,0 50%)}
.vh-2-kc span.on{background:var(--vh-ctl)}.vh-2-kc span.on i{background:var(--v4-pn);color:var(--v4-t1)}
.vh-2-af{display:flex;align-items:center;min-height:44px;border:1px solid var(--vh-ctl);padding:4px 6px 4px 12px;box-sizing:border-box;background:var(--v4-in);margin-top:13px;cursor:pointer}
.vh-2-af .c{flex:1}.vh-2-af small{display:block;font-size:9px;color:var(--v4-t2)}.vh-2-af span{display:block;font-size:11.5px;color:var(--v4-t2)}
.vh-2-af .ic{color:var(--v4-t2)}
.vh-2-nds{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none}.vh-2-nds::-webkit-scrollbar{display:none}
.vh-2-btns{display:flex;gap:8px;margin-top:16px}.vh-2-btns>.v4-pill{flex:1}.vh-2-btns>.v4-pill>span{width:100%;box-sizing:border-box}
.vh-2-scr{position:absolute;inset:0;background:var(--edbg,#111111)}
.ph.lt .vh-2-scr{--edbg:#F9F9F9}
/* 뒤로 = 앱 기본 pop(밀려 나감 1/8 · 200 강조 가속 + 사라짐 200 · 들어옴 300) */
@keyframes vh2-popout{from{transform:none;opacity:1}to{transform:translateX(12.5%);opacity:0}}
.vh-2-v .vh-2-pop{animation:vh2-popout .2s cubic-bezier(.3,0,.8,.15) both}
.vh-2-v .vh-2-popin{animation:vh2-fade .3s cubic-bezier(.05,.7,.1,1) both}
/* 기밀 서고 */
.vh-2-lock{position:absolute;left:0;right:0;top:118px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px;gap:8px}
.vh-2-lock>b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-2-lock .vh-2-dia{margin-top:2px}
.vh-2-sealw{width:139px;height:139px;position:relative}
.vh-2-sealw canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.vh-2-sealw canvas.on{opacity:1}
.vh-2-sealw .fb{position:absolute;inset:26px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#a33242,#6d1520);opacity:.9}
.vh-2-sealw canvas.on+.fb{display:none}
.vh-2-vn{display:flex;gap:8px;align-items:flex-start;margin:4px 13px 8px;padding:8px 10px;background:var(--vh-acc);font-size:10.5px;line-height:1.5;color:var(--v4-t1)}
.vh-2-vn .ic{color:var(--vh-ac);flex:none;margin-top:1px}
.vh-2-prow{display:flex;align-items:center;gap:11px;padding:8px 3px;border-bottom:1px solid var(--v4-ln);cursor:pointer}
.vh-2-cov{width:38px;height:50px;flex:none;box-sizing:border-box;border:1px solid var(--v4-ln2);padding:3px;background:var(--vh-off)}
.vh-2-cov i{display:block;width:100%;height:100%;background:var(--vh-high)}
.vh-2-prow .tx{flex:1;min-width:0}
.vh-2-prow .tx b{display:block;font:700 12.5px/1.35 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-prow .tx i{display:block;font-style:normal;font-size:10px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-2-prow .tx small{display:block;font-size:9px;color:var(--v4-t3);margin-top:1px}
.vh-2-prow .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
"""
CSS += BOARD_CSS + WIKI_CSS


def _arrow(x1, y1, x2, y2):
    """받는 쪽 화살촉 7dp ≈ 5.5px(MapCanvas.kt 274–289)."""
    h, w = 5.5, 3.0
    if y1 == y2 or x1 != x2:
        s_ = 1 if x2 > x1 else -1
        return f'<polygon points="{x2},{y2} {x2 - s_ * h},{y2 - w} {x2 - s_ * h},{y2 + w}"/>'
    s_ = 1 if y2 > y1 else -1
    return f'<polygon points="{x2},{y2} {x2 - w},{y2 - s_ * h} {x2 + w},{y2 - s_ * h}"/>'


DASHED = {"발견"}   # 메모에 단 각주 = 점선(앱 e.dashed — 이름 없음)


def links_svg(segs, pending=None, w=300, h=546):
    """앱 선 그대로: 관계 = 실선 + 받는 쪽 화살촉, 각주 · 분기 = 점선(끝 원 없음 — 앱에 없는 그림은 더하지 않음)."""
    out = []
    for (x1, y1, x2, y2, lab) in segs:
        d = f"M{x1} {y1}" + (f"H{x2}" if y1 == y2 else (f"V{y2}" if x1 == x2 else f"H{(x1 + x2) // 2}V{y2}H{x2}"))
        if lab in DASHED:
            out.append(f'<g class="ft"><path d="{d}"/></g>')
            continue
        out.append(f'<path d="{d}"/>' + _arrow(x1, y1, x2, y2))
        if lab:
            out.append(f'<text x="{(x1 + x2) / 2 + (6 if x1 == x2 else 0)}" y="{(y1 + y2) / 2 + (3 if x1 == x2 else -4)}" text-anchor="{"start" if x1 == x2 else "middle"}">{lab}</text>')
    if pending:
        x1, y1, x2, y2 = pending
        out.append(f'<g class="new"><path d="M{x1} {y1}H{x2}"/>{_arrow(x1, y1, x2, y2)}'
                   f'<text class="lb" x="{(x1 + x2) / 2}" y="{y1 - 4}" text-anchor="middle">원인</text></g>')
    return f'<svg class="vh-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}</svg>'


def note(cid, x, y, w, h, kind, text, foot="", seed=1, cls=""):
    tc = torn_clip(14, 1.8, seed, "all")
    return (f'<div class="vh-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{kind}" data-t="{text.split(" — ")[0]}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="vh-2-n" style="clip-path:{tc}"><span class="k">{kind}</span>{text}'
            f'{f"<span class=ft>{foot}</span>" if foot else ""}</div><span class="sel"></span></div>')


def photo_h(w):
    return int(w * .75) + 8 + 18


def photo(cid, x, y, w, kind, name, role, cls=""):
    return (f'<div class="vh-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{role}" data-t="{name}" style="left:{x}px;top:{y}px;width:{w}px;height:{photo_h(w)}px">'
            f'<div class="vh-2-p">{art(kind, w - 8, int(w * .75))}<span class="cp">{name}<i>{role}</i></span></div><span class="sel"></span></div>')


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
    st = pill("없는 문서 1 · 정리", cls="sm vh-2-stale") if stale else ""
    return ('<div class="vh-2-cv"><div class="vh-2-pins">' + links_svg(list(B.SEGS), pending) + cards_html(on, miss) + '</div>'
            + pill("맞추기", icon="vh2_fit", cls="sm vh-2-fitb") + st + '</div>')


def board_top(list_on=False, style="", wide_=False):
    return tbar("추리 보드", small="" if wide_ else PROJECT, lead=None if wide_ else "menu", save="저장됨", right=(("nodes" if list_on else "list"),), style=style)


def acts(title="실버리움", sub="용어", memo=False, miss=False):
    cells = [("편집" if memo else "열기", "pen" if memo else "vh2_open", "", "open"), ("연결", "vh2_link", "pr", "link"),
             ("각주 달기", "vh2_sup", "", "fn"), ("분기 추가", "vh2_branch", "", "br"), ("삭제", "vh2_trash", "", "del")]
    c = "".join(f'<span class="vh-2-ac{(" " + k) if k else ""}{" off" if (miss and a != "del") else ""}" data-b="{a}">{ic(i, 16, 1.5)}<span>{n}</span></span>' for n, i, k, a in cells)
    return f'<div class="v4-pn vh-2-acts"><div class="hd"><span class="tt">{title}</span><i>{sub}</i></div><div class="rw">{c}</div></div>'


RELS = ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"]


def rel_sheet(a="실버리움", b="리안", hidden=False):
    chips = "".join(pill(s, cls="sm", attrs=f'data-rel="{s}"') for s in RELS)
    return (f'<div class="v4-pn v4-sheet vh-2-sheet vh-2-rels"{" hidden" if hidden else ""}><span class="hdl"></span>' + sheet_head("추리 보드", "관계 연결")
            + f'<div class="vh-2-pair">{a}<i>→</i>{b}</div>'
            + f'<div class="vh-2-q">{a}에게 {b}은…\n위키 문서의 「관계」에도 같이 저장돼요.</div>'
            + '<div class="v4-in pri" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="ph0" data-v>예: 스승</span></div>'
            + f'<div class="vh-2-chips">{chips}</div>'
            + f'<div class="vh-2-ft"><span class="vh-2-tb" data-b="bare">이름 없이 연결</span>{pill("저장", "pr", attrs="data-b=save")}</div></div>')


LKA = (14, 372, 128, 72)                       # 실버리움 쪽지(판 좌표)
LKB = (166, 352, 118, photo_h(118))            # 리안 사진


def board_live(light=False):
    st = INK_LT if light else INK
    host = (f'<div class="lqm6 vh-2-lkh" data-mo="link" data-grp="vh2" style="left:0;right:0;top:74px;bottom:0;{st}">'
            f'<i data-a="na" style="left:{LKA[0]}px;top:{LKA[1]}px;width:{LKA[2]}px;height:{LKA[3]}px"></i>'
            f'<i data-a="nb" style="left:{LKB[0]}px;top:{LKB[1]}px;width:{LKB[2]}px;height:{LKB[3]}px"></i>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = wrap(board_top() + canvas(pending=B.PENDING) + host
                + pill("노드 추가", "pr", icon="plus", cls="vh-2-fab vh-2-addb")
                + acts().replace('class="v4-pn vh-2-acts"', 'hidden class="v4-pn vh-2-acts"', 1)
                + toast("「실버리움」과 연결할 노드를 누르세요", action="취소", cls="vh-2-hint ac").replace('class="v4-toast', 'hidden class="v4-toast', 1)
                + '<div class="v4-dim" hidden></div>' + rel_sheet(hidden=True))
    c = ctl(("auto", "자동: 실버리움 → 연결 → 리안", True), ("again", "처음으로", False))
    return fig(body, cls="vh-2-blive", attrs='data-vh2fx="link"', dark=not light,
               label="① 기본 — 고르기 · 연결 → 은 줄 → 관계 연결 시트 (눌러 보기)",
               sub="바탕 = 앱 먹 + 앱 점 격자, 노드 = 단서판 찢긴 쪽지(메모) · 흰 테 사진(문서) — 단서판 부품은 이 화면에만. 선 = 앱 그대로 관계 실선 + 받는 쪽 화살촉 · 각주 점선, 색 = 앱 subtle, 이름 = 앱 link. "
                   "「실버리움」 → 2px 들림 + 보라 테 150ms · 아래 막대(열기 · 연결(주) · 각주 달기 · 분기 추가 · 삭제, NodesScreen.kt 421–426) → 「연결」 → 괘선 사이 안내 + 취소 → 「리안」 → 이 화면의 큰 효과 하나: "
                   "앱 은 줄(LinkMoment 900ms)이 앞 노드에서 자라 건너가고, done(.7 = 630ms)에 그 자리에 앱 선이 보이며 「관계 연결」 시트가 올라옴(NodesScreen.kt 194–200 · 296–308 · 494–505). 「저장」 · 「이름 없이 연결」 → 선 위 이름." + c)


def doc_event_top(hook=True):
    more = ("vh2_more", "", 'data-vh2-mt="ev"') if hook else "vh2_more"
    return tbar("은 식기 도난", small="위키 · 사건", lead="back", save="저장됨",
                right=(("vh2_staro", ""), ("lock", "ac"), more))


def event_doc():
    rows = [("때", '<span class="tm">연회 다음 날 아침</span>'), ("장소", '<span class="vh-2-lk" style="font-weight:600">식기장</span>'),
            ("관련 인물", "리안 · 에드먼드 그레이 · 마거릿 인")]
    ib = '<div class="vh-2-ib">' + "".join(f'<div class="r"><i>{k}</i><span>{v}</span></div>' for k, v in rows) + '</div>'
    head = (f'<div class="vh-2-head"><span class="vh-2-bdg" style="width:55px;height:55px">{ic("event", 26, 1.3)}</span>'
            '<div class="col"><h3>은 식기 도난</h3><div class="vh-2-sb">연회 다음 날 아침, 은 식기 넷이 사라졌다.</div></div></div>')
    return ('<div class="vh-2-doc">' + head + ib + section(1, "개요")
            + '<p class="vh-2-pp">식기장의 은 식기 열두 벌 가운데 넷이 사라졌다. 자물쇠는 잠겨 있었다. <span class="vh-2-lk">동쪽 회랑</span> 바닥의 은빛 얼룩은 실버리움이었다.</p></div>')


def ev_menu():
    return ('<div class="v4-pn vh-2-menu" data-vh2-m="ev" style="right:6px;top:70px;width:184px">'
            + mi("추리 보드에서 보기", "vh2_hub") + mi("프로필 변경", "vh2_acct") + mi("분류 변경", "vh2_cat")
            + mi("보관", "vh2_box", attrs='data-vh2-run="archive"') + mi("삭제", "vh2_trash", "dg") + '</div>')


def board_solve():
    band = (f'<div class="vh-2-band"><div class="st6" data-st6="rib" data-bud="90000"><canvas aria-hidden="true"></canvas></div>'
            f'<div class="lqm6" data-mo="solve" data-grp="vh2" style="{INK}"><i data-a="na" style="left:20%;top:50%;width:1px;height:1px"></i>'
            '<i data-a="nb" style="left:80%;top:50%;width:1px;height:1px"></i><canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    tst = toast("「은 식기 도난」을 보관했어요", action="되돌리기", style="bottom:18px").replace('class="v4-toast', 'hidden class="v4-toast', 1)
    body = wrap('<div class="vh-2-scr">' + doc_event_top() + event_doc() + ev_menu() + band + tst + '</div>')
    c = ctl(("archive", "⋮ › 보관 → 사건 해결", True), ("again", "처음으로", False))
    return fig(body, cls="vh-2-bsolve", attrs='data-vh2fx="solve"',
               label="② 메뉴 — 보드 노드 「열기」로 연 사건 문서 ⋮ › 보관 → 사건 해결 금 리본 (눌러 보기)",
               sub="앱에서 금 리본은 보드가 아니라 사건 분류 위키 문서를 보관한 순간 한 번(Solved.kt 33–80 · PageDetailScreen.kt 300–311 · 525) — 보드에 「해결」 단추를 지어 넣지 않고, 보드 노드 「열기」로 간 사건 문서에서 보임. "
                   "⋮ 메뉴(150ms) = 추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(PageDetailScreen.kt 395–420). 「보관」 → 화면 가운데 220dp 먹 띠에 금 액체 리본이 감기고(1800ms) 띠 가운데 은 줄기 둘이 맞붙음(900ms) → 350ms 사라짐. 띠를 누르면 바로 닫힘. "
                   "아래 괘선 사이 알림 「「은 식기 도난」을 보관했어요」 + 되돌리기(앱은 알림이 끝나면 보드로 돌아감). 이 화면의 큰 효과는 이 하나." + c)


def add_sheet(hidden=False):
    rows_ = (r_("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 7)", icon="vh2_file", cls="tap", attrs='data-s="docs"', two=True)
             + r_("메모", "자유롭게 적는 글 상자", icon="vh2_note", cls="tap")
             + r_("분기", "이야기가 갈라지는 자리", icon="vh2_branch", cls="tap"))
    return (f'<div class="v4-pn v4-sheet vh-2-sheet vh-2-adds"{" hidden" if hidden else ""}><span class="hdl"></span>{sheet_head("추리 보드", "노드 추가")}'
            f'<div style="margin-top:8px">{rows_}</div></div>')


def pick_sheet(hidden=True):
    def pr(t, s, icon):
        return (f'<div class="vh-2-r tap" data-ck><span class="vh-2-ck"></span><span class="ico">{ic(icon, 17, 1.5)}</span>'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span></div>')
    lst = ('<div class="vh-2-gl">원고</div>' + pr("2장 · 연회 다음 날", "장", "vh2_hist")
           + '<div class="vh-2-gl">인물</div>' + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person") + pr("왕비 엘리너", "연회를 연 왕비.", "person")
           + '<div class="vh-2-gl">장소</div>' + pr("동쪽 회랑", "식기장으로 이어지는 복도.", "place"))
    return ('<div class="v4-pn v4-sheet vh-2-sheet vh-2-picks" style="top:96px"' + (" hidden" if hidden else "") + '>'
            '<span class="hdl"></span><div style="display:flex;align-items:center"><div style="flex:1">' + sheet_head("추리 보드", "문서 노드") + '</div>'
            + '<span class="vh-2-tb" data-all>전체 선택</span></div>'
            + f'<div class="v4-in vh-2-find" style="margin-top:8px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
            + f'<div>{lst}</div>'
            + '<div style="position:absolute;left:16px;right:16px;bottom:14px;display:flex;justify-content:flex-end;gap:8px">'
            + pill("취소", attrs="data-b=x") + pill('<span data-addl>추가</span>', "pr", cls="off", attrs="data-b=add") + '</div></div>')


def board_sheet():
    body = wrap(board_top() + canvas() + '<div class="v4-dim vh-2-dimmv"></div>'
                + add_sheet().replace('vh-2-adds"', 'vh-2-adds vh-2-upmv"', 1) + pick_sheet())
    return fig(body, cls="mv vh-2-bsheet",
               label="③ 시트 — 노드 추가 → 문서 노드 고르기 (눌러 보기)",
               sub="「노드 추가」 시트(2단 머리 · 줄 셋, mindmap Dialogs.kt 199–218) → 「문서 노드」 → 큰 시트: 전체 선택 ↔ 선택 해제 · 「문서 이름 검색」 · 묶음 이름 · 줄 46px(체크 = 앱 보라). "
                   "「N개 추가」 → 새 쪽지가 위 5px에서 내려앉음(200ms 강조 감속, 90ms 간격 — 작은 움직임). 시트 M3 기본(시안 300 / 200ms). 큰 효과 없음. " + replay())


def board_confirm():
    d = dlg("「식기장」 노드를 제거할까요?", "추리 보드에서만 제거돼요. 문서와 위키 관계는 그대로 남고, 다시 추가하면 관계 선도 돌아와요.", ok="제거")
    d = d.replace('class="v4-pn v4-dlg vh-2-dlg"', 'class="v4-pn v4-dlg vh-2-dlg vh-2-dlgmv"', 1)
    body = wrap(board_top() + canvas(on="c3") + '<div class="v4-dim vh-2-dimmv"></div>' + d)
    return fig(body, cls="mv", label="④ 확인 창 — 「삭제」 → 문서 노드 제거",
               sub="문서 노드는 「제거」, 메모 · 분기는 「이 메모를 삭제할까요?」 + 「삭제」(NodesScreen.kt 617–645 — 글 그대로). 판 + 남청 붓질 띠 제목 · 취소 / 제거(붉은 글, 오른쪽 아래). 덮개 32% · 300 / 150ms. 큰 효과 없음. " + replay())


def board_empty():
    em = empty_("빈 추리 보드예요", ["문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요.", "빈 곳을 길게 누르면 메모를 붙일 수 있어요."],
                action=pill("문서로 시작", "pr"))
    body = wrap(board_top() + f'<div class="vh-2-cv"><div style="position:absolute;left:0;right:0;top:110px">{em}</div></div>'
                + pill("노드 추가", "pr", icon="plus", cls="vh-2-fab"))
    return fig(body, label="⑤ 빈 상태 — 문서는 있고 노드는 없음",
               sub="앱 EmptyHint 글 그대로(NodesScreen.kt 683–718) — 두 문장을 ◆ 줄 둘로. 「문서로 시작」 = 아이보리 육각 알약. 먹 + 앱 점 격자, 쪽지 · 선 · 그림을 지어 넣지 않음.")


def board_light():
    body = wrap(board_top() + canvas(miss="c3", stale=True) + pill("노드 추가", "pr", icon="plus", cls="vh-2-fab"))
    return fig(body, dark=False, label="⑥ 밝게 — 없는 문서 1 · 정리",
               sub="밝게 바탕 = 앱 #F9F9F9 + 점 격자 10%, 쪽지 = 흰 찢긴 종이 #FCFCFC(회백 #E9E6DF는 밝은 바탕에서 묻힘 — 정해 주실 것) · 사진 테 #FFFFFF, 선 = 앱 subtle #6E6491 · 이름 #3A4A8C. "
                   "지워진 문서 노드 = 「없는 문서 · 삭제된 문서」 55% + 점선 테(MapLogic.kt 151–154). 「없는 문서 1 · 정리」 · 「맞추기」(NodesScreen.kt 515–537). 은 줄은 밝게에서 밝은 렌더링(fx.dark = false).")


def board_wide():
    conn = (f'<div class="vh-2-cn"><span class="a">→</span><span class="t">리안</span><span class="l">원인</span>'
            f'<span class="e" aria-label="관계 이름 수정">{ic("vh2_edit", 15, 1.5)}</span></div>')
    side = ('<div class="vh-2-side">'
            + f'<div class="shd">{ic("term", 22, 1.4)}<span><b>실버리움</b><small>용어 · 위키 문서</small></span></div>'
            + '<div class="acol">' + pill("열기", icon="vh2_open") + pill("연결", "pr", icon="vh2_link") + pill("각주 달기", icon="vh2_sup")
            + pill("분기 추가", icon="vh2_branch") + pill("삭제", icon="vh2_trash") + '</div>'
            + '<div class="vh-2-gl">연결 1</div>' + conn + '</div>')
    pend = B.PENDING
    body = wrap(panel("추리 보드") + board_top(style="top:0;left:221px;right:229px", wide_=True)
                + '<div class="vh-2-cv" style="top:50px;left:221px;right:229px">'
                + '<div style="position:absolute;left:10px;top:30px;transform:scale(.78);transform-origin:0 0">'
                + links_svg(list(B.SEGS) + [(pend[0], pend[1], pend[2], pend[3], "원인")]) + cards_html(on="c6") + '</div>'
                + pill("맞추기", icon="vh2_fit", cls="sm vh-2-fitb") + pill("노드 추가", "pr", icon="plus", cls="vh-2-fab") + '</div>'
                + side)
    return wfig(body, h=520, w=760, label="⑦ 펼친 화면 — 앱 패널 + 판 + 오른쪽 칸 · 980dp",
                sub="오른쪽 칸은 판 자리(패널 280dp를 뺀 칸)가 700dp 이상일 때만(NodesScreen.kt 115 · 432), 300dp(561). 앱 SidePane 그대로(786–857): 아이콘 · 제목 · 종류 → 할 일 다섯(주 = 아이보리) → 「연결 1」 → 「→ 리안 · 원인 · 연필」. "
                    "패널 앱 그대로(지금 「추리 보드」 = 보라 막대 + 면). 연결 은 줄은 판 칸 안에서만 — 패널 · 오른쪽 칸은 덮지 않음.")


def board_spec():
    def mini(cls, label, photo_=False):
        inner = (f'<span class="vh-2-p" style="padding:3px 3px 0"><span style="display:block;height:30px;background:#9a958c"></span><span class="cp" style="font-size:9px">식기장</span></span>' if photo_
                 else f'<span class="vh-2-n" style="padding:6px;font-size:9px;clip-path:{torn_clip(8, 1.5, 3, "all")}">메모</span>')
        return (f'<span class="cell"><span style="position:relative;display:block;width:60px;height:56px">'
                f'<span class="vh-2-c {cls}" style="left:4px;top:5px;width:52px;height:46px">{inner}<span class="sel"></span></span>'
                f'</span><span class="cap">{label}</span></span>')
    nodes = mini("", "쪽지") + mini("", "사진", True) + mini("on", "고름 · 보라") + mini("miss", "없는 문서", True)
    cell = lambda cls, n, i, cap: f'<span class="cell" style="width:52px"><span class="vh-2-ac {cls}" style="width:52px;flex:none">{ic(i, 16, 1.5)}<span>{n}</span></span><span class="cap">{cap}</span></span>'
    cells = cell("", "열기", "vh2_open", "기본") + cell("prs", "열기", "vh2_open", "눌림") + cell("pr", "연결", "vh2_link", "주") + cell("off", "연결", "vh2_link", "끔")
    tl1 = timeline(1100, [("「리안」을 누름", [(0, 900, "은 줄 900(앱)", "big")]), ("안내", [(0, 150, "걷힘 150", "sm")]),
                          ("done .7 = 630", [(630, 930, "선 · 시트 300", "sm")]),
                          ("다음 동작", [(930, 1100, "930–", "ok")])], (0, 300, 630, 900, 1100))
    tl2 = timeline(2400, [("⋮ › 보관", [(0, 1800, "금 리본 1800(앱)", "big"), (1800, 2150, "350", "sm")]),
                          ("해결 줄기", [(0, 900, "은 줄기 900(앱)", "big")]),
                          ("알림 · 다음 동작", [(200, 2400, "되돌리기 200– · 띠 누르면 닫힘", "ok")])], (0, 600, 1200, 1800, 2400))
    inner = ('<div class="sl">효과 시간 — 연결(은 줄 → 선 → 시트)</div>' + tl1
             + '<div class="sl">효과 시간 — 사건 해결(앱 값, 600ms 상한을 넘음)</div>' + tl2
             + '<div class="sl">노드 — 쪽지 · 사진 폭 118~128px(150~160dp) · 글 11px · 종류 9px</div><div class="sr" style="padding:6px;border:1px solid var(--v4-ln)">' + nodes + '</div>'
             + '<div class="sl">아래 막대 칸 — 46px(56dp) · 글 9.5px(12sp)</div><div class="sr">' + cells + '</div>'
             + '<div class="sl">관계 칩 — 36px · 고름 = 앱 subtle 라일락 테 + 면</div><div class="sr">' + pill("스승", cls="sm") + pill("원인", cls="sm sub") + pill("결과", cls="sm prs") + '</div>')
    return spec(inner, "⑧ 추리 보드 부품 상태 · 효과 시간 — 기본 · 눌림 · 고름 · 끔 · 오류(없는 문서)",
                "고르면 보라 테 + 2px 들림 150ms. 판에는 늘 도는 움직임 없음.")


BD_REF = [
    ("큰 효과 — 연결 은 줄", "앱 LinkMoment 900ms 그대로, done 630에 선 + 시트", "S1 은 물질이 흐름(sp-motion-vfx.md S1)", "효과 · 길이 · done 시점 · 선을 숨겼다가 보임(NodesScreen.kt 194–200 · 296–308 · 494–505)"),
    ("큰 효과 — 사건 해결 금 리본", "앱 CaseSolvedBand 그대로(1800 + 350, 은 줄기 900)", "S6 짙은 보라와 금 · 금속 장식(sp-motion-vfx.md S6)", "자리 = 위키 사건 문서 보관(Solved.kt 33–80) — 보드에 단추를 더하지 않음"),
    ("판", "앱 먹 + 앱 점 격자", "—", "판 자리 · 맞추기 · 없는 문서 정리"),
    ("노드", "메모 = 찢긴 회백 쪽지 · 문서 = 흰 테 사진(이 화면에만)", "단서판 찢긴 종이 · 흰 테 사진 — 1(한 화면 부품)", "노드 종류 · 제목 · 종류 글 · 없는 문서(MapLogic.kt 151–154)"),
    ("선", "앱 그대로(관계 실선 + 화살촉 · 각주 점선 · subtle · 이름 link)", "—", "MapCanvas.kt 216–290 전부"),
    ("아래 막대 · 안내", "판 + 칸 다섯 46px(주 = 아이보리) · 괘선 사이 안내", "육각 알약 주 = 아이보리 — 5 · 괘선 알림 — 4", "항목 · 순서(NodesScreen.kt 421–426 · 721–733)"),
    ("시트 · 창", "2단 머리 · 칩 = 육각 알약(고름 subtle) · 창 제목 = 붓질 띠", "2단 머리 — 5 · 붓질 띠 — 5", "글 · 칩 · 순서(mindmap Dialogs.kt 128–301 · NodesScreen.kt 617–645)"),
    ("빈 상태", "제목 + ◆ 줄 + 「문서로 시작」", "◆ 할 일 — 4", "NodesScreen.kt 683–718"),
    ("펼친 화면", "앱 패널 + 오른쪽 칸", "—", "700dp 조건 · 칸 구성(NodesScreen.kt 115 · 432 · 786–857)"),
]
BD_SPEC = [
    ("은 줄(앱)", "앞 노드 → 뒤 노드, 굵기 = 앱 fx.link", "먹 위 은(밝게 = 밝은 렌더링)", "900ms · done .7 = 630"),
    ("금 리본 띠(앱)", "220dp · 화면 가운데", "띠 바탕 먹 #111111 고정 · 금 액체 리본 · 은 줄기 dark = true", "windIn 1800 · 사라짐 350 강조 가속 · 누르면 175"),
    ("쪽지 · 사진", "150~160dp · 글 14sp · 사진 테 5dp · 찢긴 가장자리 2.3dp", "쪽지 #E9E6DF(밝게 #FCFCFC) · 사진 #F5F4F0(밝게 #FFF) · 그림자 2겹", "새 노드 내려앉음 200ms 강조 감속"),
    ("선", "실선 1.5dp · 화살촉 7dp · 각주 점선 5/4dp · 이름 12sp", "subtle #BDB6CF / #6E6491 · 이름 link", "새 선 = done에 바로(앱 그대로)"),
    ("고름", "테 2dp · 들림 2dp", "보라 #C4B8F4 / #4B3AA6", "150ms 표준"),
    ("아래 막대", "칸 56dp · 글 12sp", "판 + 1dp 테 · 주 칸 아이보리", "올라옴 200ms"),
    ("시트 · 창", "원고와 같음", "원고와 같음", "시트 M3 기본 · 창 300 / 150"),
    ("동작 줄이기", "—", "—", "은 줄 없이 선 + 시트 투명도 150 · 금 리본 띠 부르지 않음(앱 그대로) · 알림만"),
]
BD_REVIEW = [
    ("효과", "화면마다 큰 효과 한 번", "① 은 줄 · ② 금 리본 — 각 화면에 하나. ③–⑥ 없음", ""),
    ("효과", "기다림", "연결 930ms 뒤 시트에서 이름 고름(앱 값) · 보관은 기다림 0(띠는 눌러 닫힘, 알림은 200ms부터)", ""),
    ("효과", "겹침", "보관: 금 리본(1800) · 은 줄기(900) · 알림이 겹침 — 앱 그대로. 앱은 알림이 끝나면 보드로 돌아가 띠가 남지 않음", "띠가 문서 가운데를 가림 → 정해 주실 것(시간)"),
    ("효과", "폴드8 성능", "은 줄 2D 셰이더 900ms · 금 리본 3D 레이마칭 1.8초(220dp 띠 안)", "미측정"),
    ("사용성", "누르는 크기", "막대 칸 46px · 알약 36~42px · 체크 줄 46px · 연필 · 아이콘 38px", "하한 지킴"),
    ("사용성", "대비", "쪽지 위 #202020 13.4:1 · 종류 #646464 4.8:1 · 먹 위 선 이름 link 8.8:1 · 밝게 판 위 이름 #3A4A8C 8.4:1", ""),
    ("사용성", "흐름", "앱 그대로(관계 연결 = 시트 · 메모 「편집」 · 문서 이름 검색 · 위험 단추 막대 맨 오른쪽)", ""),
    ("난잡함", "장식 종류(폰 하나)", "2–3: 2단 머리 · 단서판 노드(+ 육각 알약)", "단서판 부품은 이 화면에만"),
    ("난잡함", "강조색 자리(폰 하나)", "금 0(②는 리본 순간 + 사건 때 1) · 보라 1–2(고른 노드 · 체크) · 남청 = 선 이름(앱 글자색)", ""),
]


# ═════════════════════ 위키 ═════════════════════
PAGES, CATS, CAT_NAME, CAT_IC, INFO = W.PAGES, W.CATS, W.CAT_NAME, W.CAT_IC, W.INFO


def wportrait(kind, px):
    return f'<span class="vh-2-pt">{art(kind, px, px)}</span>'


def wbadge(cat, px=25, isz=14):
    return f'<span class="vh-2-bdg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.5)}</span>'


def fav(sz=12):
    return f'<span class="vh-2-fav">{ic("vh2_starf", sz, 1.2)}</span>'


def wcard(p):
    title, cat, pic, fv, desc, aff = p
    lead = wportrait(pic, 23) if pic else wbadge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="vh-2-card" data-k="{cat}" data-t="{title}"><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav(11) if fv else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def wchips(sel=None, zero=False):
    n = {c: (0 if zero else sum(1 for p in PAGES if p[1] == c)) for c, _ in CATS}
    out = [pill(f"전체 {0 if zero else len(PAGES)}", cls="sm" + (" sub" if sel is None else ""), attrs='data-c="all"')]
    for c, name in CATS:
        out.append(pill(f"{name} {n[c]}", icon=CAT_IC[c], cls="sm" + (" sub" if sel == c else ""), attrs=f'data-c="{c}"'))
    return '<div class="vh-2-chipr">' + "".join(out) + "</div>"


def wiki_top():
    return tbar("위키", small=PROJECT, lead="menu", save="저장됨")


def wiki_list_inner(sel=None):
    cards = "".join(wcard(p) for p in PAGES if sel is None or p[1] == sel)
    return (wiki_top() + '<div class="vh-2-pg2">' + f'<div class="v4-in vh-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
            + wchips(sel) + f'<div class="vh-2-grid">{cards}<div class="vh-2-wempty" hidden></div></div></div>'
            + pill('<b class="vh-2-fbl" style="font-weight:400">새 문서</b>', "pr", icon="plus", cls="vh-2-fab"))


def doc_top(save="저장됨", locked=True, hook="", style="", lead="back", lead_attrs=""):
    more = ("vh2_more", "", f'data-vh2-mt="{hook}"') if hook else "vh2_more"
    return tbar("에드먼드 그레이", small="위키 · 인물", lead=lead, save=save,
                right=(("vh2_starf", "gold"), (("lock", "ac") if locked else "vh2_lockopen"), more), style=style, lead_attrs=lead_attrs)


def whead():
    return ('<div class="vh-2-head">' + wportrait("butler", 55)
            + '<div class="col"><h3>에드먼드 그레이' + fav(14) + '</h3>'
            + '<div class="vh-2-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="vh-2-aff">{ic("shield", 14, 1.5)}소속 <span class="vh-2-lk" style="font-weight:600">궁전 시종단</span></div>'
            + '<div class="vh-2-tags"><span class="vh-2-tag">#집사</span><span class="vh-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = (f'<div class="vh-2-ibh"><span class="bx">{ic("person", 15, 1.5)}</span>'
             '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r{" lkr" if lk else ""}"><i>{k}</i>'
                + (f'<span class="vh-2-lk" style="font-weight:600">{v}</span>' if lk else v) + '</div>' for k, v, lk in rows)
    return f'<div class="vh-2-ib">{h}{r}</div>'


def section(no, title):
    return (f'<div class="vh-2-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fo">{ic("vh2_fold", 16, 1.5)}</span></div>')


P1 = ('서른 해째 <span class="vh-2-lk">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="vh-2-fn">[1]</span>')


def doc_body():
    return ('<div class="vh-2-doc">' + whead() + infobox() + section(1, "개요") + f'<p class="vh-2-pp">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="vh-2-pp">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')


def wmenu(key="wm", hidden=True):
    return (f'<div class="v4-pn vh-2-menu" data-vh2-m="{key}" style="right:6px;top:70px;width:184px"{" hidden" if hidden else ""}>'
            + mi("추리 보드에서 보기", "vh2_hub") + mi("프로필 변경", "vh2_acct") + mi("분류 변경", "vh2_cat")
            + mi("보관", "vh2_box") + mi("삭제", "vh2_trash", "dg") + '</div>')


def wiki_live():
    A = '<div class="vh-2-scr" data-scr="list">' + wiki_list_inner() + '</div>'
    D = '<div class="vh-2-scr" data-scr="doc">' + doc_top(hook="wl", lead_attrs='data-vh2-back') + doc_body() + wmenu("wl") + '</div>'
    stage = (f'<div class="lqt vh-2-sw" data-tr="sweep" style="{INK}"><div class="trL trA">{A}</div>'
             f'<div class="trL trB"></div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = wrap(stage + f'<template data-vh2doc>{D}</template>')
    c = ctl(("open", "「에드먼드 그레이」 열기(수은 막)", True), ("back", "뒤로(앱 기본)", False))
    return fig(body, cls="vh-2-wlive", attrs='data-vh2fx="wiki"',
               label="① 기본 — 위키 목록 → 카드 → 수은 막 450ms → 문서 · 뒤로 = 앱 기본 (눌러 보기)",
               sub="목록 = 앱 그대로 먹: 「이름 · 본문 검색」 → 분류 칩(육각 알약 36px, 고름 = 앱 subtle 라일락, WikiListScreen.kt 124–137) → 카드 두 칸. 칩을 누르면 그 분류만 · 단추가 「새 ○○ 문서」로(앱 그대로). "
                   "「에드먼드 그레이」 카드 → 이 화면의 큰 효과 하나: 수은 막이 화면을 쓸고 지나가며 문서가 드러남 450ms(새 자리 — 앱은 패널 목적지끼리만 수은 막 760 / 570, 목록 → 문서는 Material 기본 밀기 300, LiquidNav.kt 41–78). "
                   "← = 앱 기본 pop(밀려 나감 1/8 · 200ms 강조 가속 + 목록 들어옴 300) — 되돌아갈 땐 큰 효과 없음(앱도 pop엔 수은 막 없음)." + c)


def doc_view():
    b = wrap('<div class="vh-2-scr">' + doc_top(hook="wm") + doc_body() + wmenu("wm", hidden=False) + '</div>')
    return fig(b, cls="vh-2-wdoc",
               label="② 메뉴 — 인물 문서(잠김) · ⋮ (눌러 보기)",
               sub="문서 = 앱 그대로 먹 바탕(종이 · 띠 없음): 머리(초상 72dp · 제목 · 한 줄 · 소속 링크 · 태그 subtle) → 인포박스(가는 테 + 위 2dp 금 선, 앱 markLine) → 섹션 「1. 개요」. "
                   "위 막대: ← · 「위키 · 인물」 / 제목 · 저장됨 · ★(앱 금) · 잠김 자물쇠(앱 보라) · ⋮(PageDetailScreen.kt 373–390). ⋮ → 메뉴 150ms: 추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(붉은 글, 395–420). 큰 효과 없음(인물 문서 보관은 효과 없음 — 사건만 금 리본).")


def new_doc_sheet():
    slots = "".join(f'<span class="{"on" if c == "person" else ""}" data-k="{c}" role="tab"><i>{name}</i></span>' for c, name in CATS)
    return ('<div class="v4-pn v4-sheet vh-2-sheet vh-2-nds vh-2-upmv">'
            '<span class="hdl"></span>' + sheet_head("위키", "새 문서")
            + f'<div class="vh-2-kc" role="tablist">{slots}</div>'
            + '<div class="v4-in on" style="margin-top:16px"><span class="lb">이름</span><span class="vh-2-cur" style="margin:0 1px 0 0"></span><span class="ph0" data-nm>인물 이름</span></div>'
            + '<div class="v4-in"><span class="lb">한 줄 설명 (선택)</span><span class="ph0" data-sub>예: 견습 항해사</span></div>'
            + '<div data-ev hidden><div style="display:flex;gap:8px;align-items:center"><div class="v4-in" style="flex:1"><span class="lb">시점 (선택)</span><span class="ph0">연도</span><span style="margin-left:auto;color:var(--v4-t2)">년</span></div>'
            + '<span style="display:flex;align-items:center;gap:6px;min-height:38px;margin-top:13px;font-size:12px"><span class="vh-2-ck"></span>~경</span></div>'
            + '<div class="v4-in"><span class="lb">표시 텍스트 (선택)</span><span class="ph0">예: 제국력 312년 봄</span></div>'
            + '<div class="vh-2-q" style="margin-top:6px">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div></div>'
            + f'<div class="vh-2-af" data-af><span class="c"><small data-afl>소속 (선택)</small><span data-afv>없음</span></span>{ic("vh2_drop", 18, 1.5)}</div>'
            + '<div class="vh-2-q" data-fnote hidden>비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div>'
            + '<div class="vh-2-btns">' + pill("취소") + pill("만들기", "pr", cls="off") + '</div></div>')


def wiki_sheet():
    b = wrap(wiki_list_inner() + '<div class="v4-dim vh-2-dimmv"></div>' + new_doc_sheet())
    return fig(b, cls="mv vh-2-wsheet",
               label="③ 시트 — 「새 문서」 (분류 칸 눌러 보기)",
               sub="FAB → 새 문서 시트(NewDocSheet.kt 255–390): 2단 머리 「위키 / 새 문서」 → 분류 = 앱 KindCapsule 여섯 칸(40dp → 32px, 앱 값 그대로 — 하한 아래), 고름 = 판 면 + 테 → 이름(포커스 = 앱 보라) · 한 줄 설명 · 소속 → 취소 / 만들기(이름이 비면 끔). "
                   "칸에 따라 자리 글 · 소속 칸 · 사건 시점 칸이 바뀜(앱 그대로). 시트 M3 기본. 큰 효과 없음. " + replay())


def wiki_confirm():
    d = dlg("「에드먼드 그레이」를 삭제할까요?",
            "삭제하면 되돌릴 수 없어요. 다른 문서의 관계와 소속에서도 빠져요. 목록에서 치워 두기만 하려면 「보관」을 쓰세요.")
    d = d.replace('class="v4-pn v4-dlg vh-2-dlg"', 'class="v4-pn v4-dlg vh-2-dlg vh-2-dlgmv"', 1)
    b = wrap('<div class="vh-2-scr">' + doc_top() + doc_body() + '</div><div class="v4-dim vh-2-dimmv"></div>' + d)
    return fig(b, cls="mv", label="④ 확인 창 — ⋮ 「삭제」",
               sub="앱 글 그대로(PageDetailScreen.kt 723–733): 남청 붓질 띠 제목 · 「보관」을 권하는 글 · 취소 / 삭제(붉은 글, 오른쪽 아래). 덮개 32% · 300 / 150ms. 큰 효과 없음. " + replay())


def wiki_empty():
    em = empty_("아직 국가 문서가 없어요", ["오른쪽 아래 + 를 누르면 국가 문서를 바로 만들어요."])
    b = wrap(wiki_top() + '<div class="vh-2-pg2">' + f'<div class="v4-in vh-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             + wchips("nation") + f'<div style="padding-top:26px">{em}</div></div>'
             + pill("새 국가 문서", "pr", icon="plus", cls="vh-2-fab"))
    return fig(b, label="⑤ 빈 상태 — 「국가 0」 칩",
               sub="앱 EmptyState 글 그대로(WikiListScreen.kt 147–163) + ◆ 한 줄. FAB 글 「새 국가 문서」, 고른 칩 「국가 0」 = 라일락. 위키 전체가 비거나 검색 결과가 없을 때도 같은 틀(글만 다름).")


def doc_lower():
    return ('<div class="vh-2-doc" style="padding-top:6px"><div class="vh-2-h">각주</div><div class="vh-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="vh-2-h">관계</div>'
            + '<div class="vh-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="vh-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="vh-2-h s">이 문서를 가리키는 관계</div>'
            + '<div class="vh-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="vh-2-h">연루된 사건</div>'
            + '<div class="vh-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '<div class="vh-2-ev"><span class="t">연회 전날 밤</span><span class="n">식기 목록 서명</span></div></div>')


def wiki_light():
    return fig(wrap('<div class="vh-2-scr">' + doc_top() + doc_lower() + '</div>'), dark=False,
               label="⑥ 밝게 — 같은 문서 아래쪽(각주 · 관계 · 연루된 사건)",
               sub="밝게 바탕 #F9F9F9. 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 PageParts.kt 445 · 513 · 540 · EventParts.kt 122). 줄 38px. "
                   "각주 번호 · 관계 이름 = 앱 link #3A4A8C, 사건 때 = 앱 금 #76685A 굵게(5.4:1). 수은 막은 밝게에서 밝은 렌더링.")


def wiki_wide():
    rows = ('<div class="vh-2-h">관계</div>'
            '<div class="vh-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="vh-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="vh-2-h">연루된 사건</div>'
            '<div class="vh-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="l">' + whead() + section(1, "개요") + f'<p class="vh-2-pp">{P1}</p>'
            + section(2, "연회 다음 날") + '<div class="vh-2-h">각주</div><div class="vh-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="r">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    top = doc_top(style="top:0;left:221px")
    return wfig(wrap(panel("위키", cur_doc="에드먼드 그레이") + top + f'<div class="vh-2-wcols">{left}{right}</div>'), h=480, w=700,
                label="⑦ 펼친 화면 — 앱 패널 + 문서 두 칸(본문 · 인포박스와 관계) · 920dp",
                sub="패널 280dp를 뺀 문서 칸이 600dp를 넘어 앱 그대로 두 칸(PageDetailScreen.kt 120–123 · 797), 오른쪽 min(40%, 320dp). 인포박스 머리는 펼친 화면에서만(PageParts.kt 228–262) — markContainer 면 + 금 분류 글. "
                    "패널 앱 그대로(지금 「위키」 = 보라 막대 + 면). 목록 → 문서의 수은 막은 이 폭에서 문서 칸만 덮음(패널은 그대로).")


def vault():
    seal = ('<div class="vh-2-lock"><div class="vh-2-sealw"><canvas class="vh-2-seal" aria-hidden="true"></canvas><i class="fb"></i></div>'
            '<b>기밀 서고가 잠겨 있어요</b><ul class="vh-2-dia"><li>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</li></ul>'
            f'<div style="margin-top:6px">{pill("열기", "pr", icon="vh2_lockopen", attrs="data-vh2-run=open")}</div></div>')
    A = '<div class="vh-2-scr">' + tbar("기밀 서고", small="서재", lead="menu") + seal + '</div>'

    def prow(t, lg, when, icon):
        return (f'<div class="vh-2-prow"><span class="vh-2-cov"><i></i></span><span class="tx"><b>{t}</b><i>{lg}</i><small>{when}</small></span>'
                f'<span class="mo" data-vh2-mt="vt">{ic("vh2_more", 16, 1.6)}</span></div>')
    menu = ('<div class="v4-pn vh-2-menu" data-vh2-m="vt" style="right:12px;top:188px;width:170px" hidden>'
            + mi("열기", "vh2_open") + mi("기밀 해제", "vh2_lockopen") + "<hr>" + mi("삭제", "vh2_delf", "dg") + '</div>')
    lst = ('<div class="vh-2-vlist" style="position:absolute;left:0;right:0;top:74px;bottom:0">'
           f'<div class="vh-2-vn">{ic("lock", 14, 1.6)}<span>잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요. 이 화면과 기밀 프로젝트는 화면 캡처 · 최근 앱 미리보기에 나오지 않아요.</span></div>'
           '<div style="padding:0 13px">' + prow("은빛 궁전의 밤 · 외전", "왕비의 편지가 닿기 전날 밤.", "어제", "vault")
           + prow("에일라 왕국 연대기", "초고 B", "12월 3일", "scroll") + '</div></div>')
    Bv = ('<div class="vh-2-scr">' + tbar("기밀 서고", small="서재", lead="menu", right=(("lock", "", 'data-vh2-run="lock" aria-label="지금 잠그기"'),))
          + lst + menu + '</div>')
    host = (f'<div class="lqt tr-sun vh-2-sun" data-tr="sun" style="{INK}"><div class="trL trA">{A}</div><div class="trL trB">{Bv}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    c = ctl(("open", "열기 → 봉인 풀림 → 검은 태양", True), ("lock", "지금 잠그기", False))
    return fig(wrap(host), cls="vh-2-vault", attrs='data-vh2fx="vault"',
               label="⑧ 기밀 서고 — 밀랍 봉인 → 검은 태양 (서재 › 기밀 서고, 앱 자리) (눌러 보기)",
               sub="앱에서 기밀 서고는 위키가 아니라 서재(LibraryLists.kt 222–362) — 화면은 앱 그대로 그리고 브리프대로 이 구역에 둠. 잠긴 화면: 진홍 밀랍 봉인 176dp(바탕 = 화면 바탕) + 「기밀 서고가 잠겨 있어요」 + ◆ 안내 한 줄 + 「열기」. "
                   "「열기」 → (기기 인증 창은 생략) → 봉인이 갈라져 조각이 밀려남 1100ms → 검은 태양 문이 열리며 서고 안 900ms(앱 값, WaxSeal.kt 72–73 · Transitions.kt). 안: 보라 면 안내(자물쇠 = 앱 보라) · 프로젝트 줄(표지 · 제목 명조 굵게 · 한 줄 · 고친 때 · ⋮). "
                   "위 자물쇠 「지금 잠그기」 → 목록이 바로 빈 바탕이 되고 문이 닫힘 650ms → 봉인을 다시 부음 1500ms. 봉인 풀림과 검은 태양은 한 동작의 앞뒤 — 큰 효과 둘이 이어짐(검토 표)." + c)


WK_REF = [
    ("큰 효과 — 문서 열기 수은 막(새 자리)", "목록 카드 → 문서에 앱 수은 막(sweep) 450ms, 뒤로는 앱 기본", "S1 은이 방을 덮으며 장면이 바뀜 · S6 패널을 펼치는 수사 노트(sp-motion-vfx.md)", "수은 막 셰이더 그대로 · 길이만 450(앱 760 / 570) · 뒤로 pop(Root.kt 404–416)"),
    ("큰 효과 — 기밀 서고 봉인", "앱 WaxSeal 1100 → 검은 태양 900 / 650 → 1500 그대로", "S6 밀랍 봉인 소재(sp-motion-vfx.md S6)", "자리 · 글 · 단추 · 시간 전부(LibraryLists.kt 222–362)"),
    ("목록 · 카드", "앱 그대로 먹 · 카드 판 #1a1a1a + 1px 테", "—", "격자 · 초상 / 배지 · 제목 · ★ · 설명 · 소속(WikiListScreen.kt 110–230)"),
    ("분류 칩", "육각 알약 36px, 고름 = 앱 subtle 라일락", "육각 알약 — 5", "「전체 N」 + 분류 N · 다시 누르면 전체 · FAB 글(WikiListScreen.kt 101–137)"),
    ("문서", "앱 그대로 먹(종이 · 띠 없음) · 인포박스 금 선", "—", "머리 · 인포박스 · 섹션 · 각주 · 관계 · 사건 순서(PageParts.kt)"),
    ("⋮ 메뉴", "판 + 줄 38px · 삭제만 붉은 글", "—", "PageDetailScreen.kt 395–420"),
    ("새 문서 시트", "2단 머리 · 육각 캡슐 여섯 칸 · 포커스 보라", "2단 머리 — 5 · 육각 알약 — 5", "NewDocSheet.kt 255–390"),
    ("확인 창", "판 + 남청 붓질 띠 제목", "붓질 띠 — 5", "PageDetailScreen.kt 723–733"),
    ("빈 상태", "제목 + ◆ 한 줄", "◆ 할 일 — 4", "WikiListScreen.kt 147–163"),
    ("펼친 화면", "앱 패널 + 문서 두 칸", "—", "600dp 조건 · 오른쪽 폭(PageDetailScreen.kt 120–123 · 797)"),
]
WK_SPEC = [
    ("수은 막(새 자리)", "화면 전체(펼친 화면은 문서 칸)", "먹 위 은 · 밝게 = 밝은 렌더링", "450ms — 셰이더 진행값을 450ms에 맞춰 줄임(앱 760)"),
    ("뒤로(앱)", "—", "—", "밀려 나감 1/8 · 200 강조 가속 + 들어옴 300 강조 감속"),
    ("밀랍 봉인(앱)", "176dp · 바탕 = 화면 바탕", "진홍 #8b1e2b · 금속 반사 markL", "풀기 1100 · 잠그기 1500"),
    ("검은 태양(앱)", "화면 전체", "먹", "열기 900 · 닫기 650(+40)"),
    ("분류 칩", "46dp · 글 14sp · 아이콘 18dp", "테 #8c8c8c / #7a7a7a · 고름 subtle 테 + 면", "—"),
    ("카드", "최소 150dp · 제목 17sp · 설명 14sp", "판 + 1dp 테 · 모서리 4dp", "눌림 면 #2a2a2a"),
    ("인포박스", "줄 40~48dp · 위 금 선 2dp", "판 + 1dp 테 · 금 선 #A08F7C", "—"),
    ("기밀 서고 안내", "좌우 16dp · 글 13sp · 자물쇠 18dp", "accentContainer #251F3D / #F1EEFB · 자물쇠 보라", "—"),
    ("동작 줄이기", "—", "—", "수은 막 → 투명도 150 · 봉인 · 검은 태양 → 끝 그림(문은 150 교차) · 작은 움직임 즉시"),
]
WK_REVIEW = [
    ("효과", "화면마다 큰 효과 한 번", "① 수은 막(열 때만) · ⑧ 봉인 → 검은 태양(한 동작 안에서 이어지는 둘 — 앱 그대로)", "⑧은 규칙과 부딪힘 → 정해 주실 것"),
    ("효과", "기다림", "문서 열기 450ms(앱 기본 300보다 150 김) · 서고 열기 2000ms · 잠그기 690ms 뒤 다시 열 수 있음", "서고 2초는 앱 값"),
    ("효과", "겹침", "없음 — 뒤로는 효과 없음, 서고는 봉인이 끝난 뒤 문", ""),
    ("효과", "폴드8 성능", "수은 막 전체 화면 450ms · 봉인 작은 셰이더 + 검은 태양 전체 화면", "미측정"),
    ("사용성", "누르는 크기", "칩 36px · 카드 118px · 메뉴 줄 38px · 관계 줄 38px · 아이콘 38px · 분류 칸 32px(40dp, 앱 값)", "분류 칸만 하한 아래 — 앱 그대로"),
    ("사용성", "글 · 대비", "먹 위 #eeeeee 16.3:1 · #b4b4b4 9.1:1 · link 8.8:1 · 금 8.6:1 · 보라 면 위 글 #eeeeee 13.9:1", ""),
    ("사용성", "흐름", "앱 그대로(칩 · 카드 · 메뉴 · 시트 · 창 · 서고 순서 같음)", ""),
    ("난잡함", "장식 종류(폰 하나)", "목록 2: 2단 머리 · 육각 알약 / 문서 1: 2단 머리(+ 앱 금 선)", "문서 본문 장식 0"),
    ("난잡함", "강조색 자리(폰 하나)", "금 1–4(★ · 인포박스 선 · 사건 때) · 보라 0–1(자물쇠) · 남청 링크(앱 글자색)", ""),
]


# ═════════════════════ 눌러 보기 — 보드 · 위키 · 공통 메뉴 ═════════════════════
JS_REST = r"""
(() => {
  const V = VH2;
  const CK = '<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
  const CK2 = '<svg class="ic" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
  const sc = (S) => S.getBoundingClientRect().width / (S.offsetWidth || 300);

  // 공통 ⋮ 메뉴: [data-vh2-mt=k] → 같은 그림의 [data-vh2-m=k]
  document.addEventListener('click', (e) => {
    const t = e.target.closest('[data-vh2-mt]'); const f = e.target.closest('figure'); if (!f || !f.querySelector('.vh-2-v')) return;
    if (t) { const m = f.querySelector(`[data-vh2-m="${t.dataset.vh2Mt}"]`); if (m) { m.hidden = !m.hidden; if (!m.hidden) V.reanim(m, 'op'); } return; }
    if (!e.target.closest('[data-vh2-m]')) f.querySelectorAll('[data-vh2-m]').forEach((m) => { if (!m.closest('.vh-2-bsolve') || e.target.closest('.ph')) m.hidden = true; });
  });

  // 원고 ② 장 목록 ⋮
  document.querySelectorAll('.pf.vh-2-mcl .ph').forEach((ph) => {
    const S = ph.querySelector('.vh-2-v'), menu = ph.querySelector('.vh-2-cm'), rows = [...ph.querySelectorAll('.vh-2-chr')];
    let openRow = null;
    const close = () => { menu.hidden = true; if (openRow) openRow.classList.remove('prs'); openRow = null; };
    ph.addEventListener('click', (e) => {
      const mo = e.target.closest('[data-a=more]');
      if (mo) { const r = mo.closest('.vh-2-chr'); if (openRow === r) { close(); return; }
        if (openRow) openRow.classList.remove('prs'); openRow = r; r.classList.add('prs'); const i = +r.dataset.i;
        menu.querySelector('[data-u]').classList.toggle('off', i === 0); menu.querySelector('[data-d]').classList.toggle('off', i === rows.length - 1);
        menu.hidden = false; const k = sc(S), s = S.getBoundingClientRect(), rr = r.getBoundingClientRect();
        let top = (rr.bottom - s.top) / k - 6; if (top + menu.offsetHeight > 612) { top = (rr.top - s.top) / k - menu.offsetHeight + 6; menu.classList.add('upw'); } else menu.classList.remove('upw');
        menu.style.top = top + 'px'; menu.style.right = '14px'; V.reanim(menu, 'op'); return; }
      close();
    });
  });

  // 원고 ④ 길게 = 블록 메뉴 · 삭제 확인 · 되돌리기
  document.querySelectorAll('.pf.vh-2-mdm .ph').forEach((ph) => {
    const S = ph.querySelector('.vh-2-v'), bd = ph.querySelector('.vh-2-bd'), menu = ph.querySelector('.vh-2-bm'), dim = ph.querySelector('.v4-dim'),
          dlg = ph.querySelector('.vh-2-del'), tst = ph.querySelector('.v4-toast'), cp = ph.querySelector('.vh-2-cp');
    let lifted = null, gone = null, timer = null, fired = false, tt = null;
    const close = () => { menu.hidden = true; if (lifted) lifted.classList.remove('lift'); };
    const shut = () => { dlg.classList.remove('op'); V.reanim(dlg, 'cl'); V.reanim(dim, 'vh-2-dimout'); setTimeout(() => { dlg.hidden = true; dim.hidden = true; dlg.classList.remove('cl'); dim.classList.remove('vh-2-dimout'); }, 150); };
    const open = (b) => { if (lifted) lifted.classList.remove('lift'); lifted = b; b.classList.add('lift');
      ['dl', 'dr', 'sc'].forEach((t) => menu.querySelector('.to-' + t).style.display = (b.dataset.t === t) ? 'none' : '');
      menu.hidden = false; menu.classList.remove('upw');
      const k = sc(S), s = S.getBoundingClientRect(), r = b.getBoundingClientRect(), h = menu.offsetHeight, lim = 620 - cp.offsetHeight - 6;
      let top = (r.bottom - s.top) / k + 4;
      if (top + h > lim) { const up = (r.top - s.top) / k - 4 - h; if (up >= 78) { top = up; menu.classList.add('upw'); } else top = Math.max(78, lim - h); }
      menu.style.top = top + 'px'; menu.style.left = '40px'; V.reanim(menu, 'op'); };
    bd.addEventListener('pointerdown', (e) => { const b = e.target.closest('.vh-2-b'); if (!b) return; fired = false; clearTimeout(timer); timer = setTimeout(() => { fired = true; open(b); }, 450); });
    ['pointerup', 'pointerleave', 'pointercancel'].forEach((t) => bd.addEventListener(t, () => clearTimeout(timer)));
    document.fonts.ready.then(() => { if (!lifted) open(bd.querySelector('[data-id=b1]')); });
    bd.addEventListener('contextmenu', (e) => { const b = e.target.closest('.vh-2-b'); if (b) { e.preventDefault(); clearTimeout(timer); fired = false; open(b); } });
    ph.addEventListener('click', (e) => {
      if (fired) { fired = false; return; }
      const a = e.target.closest('[data-a]');
      if (a && a.dataset.a === 'del') { dlg.querySelector('[data-pv]').textContent = '「' + lifted.dataset.pv + '」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.'; menu.hidden = true; dim.hidden = false; dlg.hidden = false; V.reanim(dim, 'vh-2-dimin'); V.reanim(dlg, 'op'); return; }
      if (a && a.dataset.a === 'no') { shut(); close(); return; }
      if (a && a.dataset.a === 'yes') { shut(); close(); gone = lifted; gone.classList.add('gone'); tst.hidden = false; V.reanim(tst, 'op'); clearTimeout(tt); tt = setTimeout(() => { tst.hidden = true; gone = null; }, 6000); return; }
      if (e.target.closest('.v4-toast .v4-pill')) { if (gone) gone.classList.remove('gone'); gone = null; tst.hidden = true; return; }
      if (e.target.closest('.vh-2-dlg')) return;
      close();
    });
  });

  // 보드 ① 고르기 · 연결 → 은 줄(앱 LinkMoment 900, done 630) → 선 + 관계 연결 시트
  document.querySelectorAll('figure[data-vh2fx=link]').forEach((f) => {
    const ph = f.querySelector('.ph'), acts = f.querySelector('.vh-2-acts'), hint = f.querySelector('.vh-2-hint'), sheet = f.querySelector('.vh-2-rels'), dim = f.querySelector('.v4-dim'),
          add = f.querySelector('.vh-2-addb'), inp = f.querySelector('[data-in]'), val = inp.querySelector('[data-v]'), nw = f.querySelector('.vh-2-ln .new'), lb = nw.querySelector('.lb'),
          host = f.querySelector('.lqm6.vh-2-lkh'), cv = host.querySelector('canvas.lqo');
    let sel = null, state = '';
    const sheetT = (p) => { sheet.style.transform = `translateY(${(105 * (1 - p)).toFixed(2)}%)`; dim.style.opacity = p.toFixed(3); };
    const show = (st) => { const was = state; state = st; acts.hidden = st !== 'picked'; hint.hidden = st !== 'linking'; add.hidden = st === 'picked' || st === 'linking' || st === 'moment';
      if (st === 'asking') { sheet.hidden = dim.hidden = false; }
      else if (was === 'asking') { V.reanim(sheet, 'vh-2-down'); V.reanim(dim, 'vh-2-dimout'); setTimeout(() => { if (state !== 'asking') { sheet.hidden = dim.hidden = true; } sheet.classList.remove('vh-2-down'); dim.classList.remove('vh-2-dimout'); }, 200); }
      else if (st !== 'moment') { sheet.hidden = dim.hidden = true; }
      if (st === 'linking') V.reanim(hint, 'op'); if (st === 'picked') V.reanim(acts, 'vh-2-acts'); };
    const unsel = () => { f.querySelectorAll('.vh-2-c').forEach((c) => c.classList.remove('on')); sel = null; };
    const reset = () => { nw.classList.remove('on', 'named'); val.textContent = '예: 스승'; val.className = 'ph0'; inp.classList.remove('on'); f.querySelectorAll('[data-rel]').forEach((x) => x.classList.remove('sub'));
      host.classList.remove('vh-2-on'); V.at(cv, 0); sheet.style.transform = ''; dim.style.opacity = ''; };
    const pick = (c) => { unsel(); sel = c; c.classList.add('on'); acts.querySelector('.tt').textContent = c.dataset.t; acts.querySelector('.hd i').textContent = c.dataset.kind || '';
      const memo = c.dataset.kind === '메모'; acts.querySelector('[data-b=open] span').textContent = memo ? '편집' : '열기';
      acts.querySelector('[data-b=link]').classList.toggle('off', c.dataset.id !== 'c6' || nw.classList.contains('named')); show('picked'); };
    const moment = (c) => { c.classList.add('on'); show('moment');
      if (V.rm(f)) { nw.classList.add('on'); sheet.hidden = dim.hidden = false; sheet.style.transform = ''; dim.style.opacity = ''; V.fade(sheet); V.fade(dim); state = 'asking'; unsel();
        V.say(f, '동작 줄이기 — 은 줄 없이 선 · 시트가 투명도 150ms로'); return; }
      V.say(f, '은 줄 0–900ms(앱) · 630ms(done .7)에 선이 보이고 시트 630–930ms');
      host.classList.add('vh-2-on'); sheetT(0); sheet.hidden = dim.hidden = false;
      V.run(f, 'link', 950, (t) => { V.at(cv, V.sg(t, 0, 900)); if (t >= 630) { nw.classList.add('on'); sheetT(V.E.emd(V.sg(t, 630, 930))); } },
        () => { host.classList.remove('vh-2-on'); V.at(cv, 0); state = 'asking'; unsel(); sheet.style.transform = ''; dim.style.opacity = ''; }); };
    f.addEventListener('click', (e) => {
      const run = e.target.closest('[data-vh2-run]');
      if (run) { const a = run.dataset.vh2Run; reset(); unsel(); show('');
        if (a === 'auto') { pick(f.querySelector('[data-id=c6]')); setTimeout(() => { unsel(); show('linking'); setTimeout(() => moment(f.querySelector('[data-id=c5]')), 700); }, 700); }
        return; }
      if (!e.target.closest('.ph')) return;
      const a = e.target.closest('[data-b]'), c = e.target.closest('.vh-2-c'), r = e.target.closest('[data-rel]');
      if (state === 'moment') return;
      if (r) { val.textContent = r.dataset.rel; val.className = ''; inp.classList.add('on'); f.querySelectorAll('[data-rel]').forEach((x) => x.classList.toggle('sub', x === r)); return; }
      if (e.target.closest('.vh-2-hint .v4-pill')) { show(''); unsel(); return; }
      if (a) { const v = a.dataset.b;
        if (v === 'link' && sel && sel.dataset.id === 'c6') { unsel(); show('linking'); return; }
        if (v === 'save' || v === 'bare') { lb.textContent = (v === 'save' && val.className !== 'ph0') ? val.textContent : ''; show(''); nw.classList.add('named'); unsel(); return; }
        return; }
      if (state === 'asking') { if (!e.target.closest('.vh-2-rels')) { show(''); reset(); } return; }
      if (state === 'linking') { if (c && c.dataset.id === 'c5' && !nw.classList.contains('on')) moment(c); return; }
      if (c) { pick(c); return; }
      if (e.target.closest('.vh-2-cv')) { show(''); unsel(); if (nw.classList.contains('named')) reset(); }
    });
    f.__vh2 = { seek: (t) => { host.classList.add('vh-2-on'); V.at(cv, t); }, moment };
    V.ready(() => { V.at(cv, 0); });
  });

  // 보드 ② 사건 문서 ⋮ › 보관 → 금 리본(앱 CaseSolvedBand)
  document.querySelectorAll('figure[data-vh2fx=solve]').forEach((f) => {
    const band = f.querySelector('.vh-2-band'), tst = f.querySelector('.v4-toast'), mcv = band.querySelector('.lqm6 canvas.lqo'), rcv = band.querySelector('.st6 canvas'), menu = f.querySelector('[data-vh2-m=ev]');
    const rib = () => V.viewOf(rcv);
    let tt = null;
    const seek = (ms, playing) => { band.style.opacity = (V.sg(ms, 0, 120) * (1 - V.E.ema(V.sg(ms, 1800, 2150)))).toFixed(3);
      const v = rib(); if (v) { V.own(v); v.still = !playing; v.an = { m: { t0: performance.now() - Math.min(ms, 1800), dur: 1800 } }; v.dirty = true; V.kick(); }
      V.at(mcv, V.sg(ms, 0, 900)); };
    const stop = () => { const k = f.__vh2k; if (k) cancelAnimationFrame(k.solve); band.classList.remove('live'); band.style.opacity = 0; const v = rib(); if (v) { v.still = true; } };
    const toastOn = () => { tst.hidden = false; V.reanim(tst, 'op'); clearTimeout(tt); tt = setTimeout(() => { tst.hidden = true; }, 4000); };
    const archive = () => { menu.hidden = true; stop();
      if (V.rm(f)) { toastOn(); V.say(f, '동작 줄이기 — 띠를 부르지 않고 알림만(앱 그대로)'); return; }
      band.classList.add('live'); V.say(f, '띠 0–120 · 은 줄기 0–900 · 금 리본 0–1800 · 사라짐 1800–2150ms · 알림 200ms–');
      setTimeout(toastOn, 200);
      V.run(f, 'solve', 2150, (t) => seek(t, true), () => { band.classList.remove('live'); const v = rib(); if (v) v.still = true; }); };
    f.addEventListener('click', (e) => {
      const r = e.target.closest('[data-vh2-run]');
      if (r) { e.stopPropagation(); if (r.dataset.vh2Run === 'archive') archive(); else { stop(); tst.hidden = true; menu.hidden = false; V.reanim(menu, 'op'); } return; }
      if (e.target.closest('.vh-2-band.live')) { const k = f.__vh2k; if (k) cancelAnimationFrame(k.solve); const o = +band.style.opacity || 1;
        band.animate([{ opacity: o }, { opacity: 0 }], { duration: 175 }); setTimeout(stop, 170); return; }
      if (e.target.closest('.v4-toast .v4-pill')) { tst.hidden = true; return; }
    }, true);
    f.__vh2 = { seek, archive };
    V.ready(() => { const v = rib(); if (v) { V.own(v); v.still = true; } band.style.opacity = 0; V.at(mcv, 0); });
  });

  // 보드 ③ 노드 추가 → 문서 노드 → 「N개 추가」
  document.querySelectorAll('.pf.vh-2-bsheet .ph').forEach((ph) => {
    const adds = ph.querySelector('.vh-2-adds'), picks = ph.querySelector('.vh-2-picks'), lab = ph.querySelector('[data-addl]'), addb = ph.querySelector('[data-b=add]'), all = ph.querySelector('[data-all]'),
          dim = ph.querySelector('.v4-dim'), pins = ph.querySelector('.vh-2-pins');
    const rows = [...ph.querySelectorAll('[data-ck]')];
    const sync = () => { const n = rows.filter((r) => r.classList.contains('on')).length; lab.textContent = n ? n + '개 추가' : '추가'; addb.classList.toggle('off', !n);
      all.textContent = n === rows.length ? '선택 해제' : '전체 선택'; };
    const setRow = (r, on) => { r.classList.toggle('on', on); const k = r.querySelector('.vh-2-ck'); k.classList.toggle('on', on); k.innerHTML = on ? CK2 : ''; };
    const closeAll = () => { [picks, adds].forEach((x) => { if (!x.hidden) V.reanim(x, 'vh-2-down'); }); V.reanim(dim, 'vh-2-dimout');
      setTimeout(() => { picks.hidden = true; adds.hidden = true; dim.hidden = true; [picks, adds].forEach((x) => x.classList.remove('vh-2-down', 'vh-2-upmv')); dim.classList.remove('vh-2-dimout', 'vh-2-dimmv'); }, 200); };
    sync();
    ph.addEventListener('click', (e) => {
      if (e.target.closest('[data-s=docs]')) { adds.hidden = true; picks.hidden = false; V.reanim(picks, 'vh-2-up'); return; }
      const r = e.target.closest('[data-ck]'); if (r) { setRow(r, !r.classList.contains('on')); sync(); return; }
      if (e.target.closest('[data-all]')) { const on = !rows.every((x) => x.classList.contains('on')); rows.forEach((x) => setRow(x, on)); sync(); return; }
      if (e.target.closest('[data-b=add]')) { const picked = rows.filter((x) => x.classList.contains('on'));
        picked.forEach((x, i) => { const t = x.querySelector('b').textContent, k = x.querySelector('i').textContent; const d = document.createElement('div');
          d.className = 'vh-2-c vh-2-pinin'; const P = [[156, 166], [14, 318], [156, 300]][i % 3]; d.style.cssText = 'left:' + P[0] + 'px;top:' + P[1] + 'px;width:122px;height:44px;animation-delay:' + (i * 90) + 'ms';
          d.innerHTML = '<div class="vh-2-n" style="clip-path:' + (ph.querySelector('.vh-2-n').style.clipPath) + '"><span class="k">' + (k.length < 4 ? k : '문서') + '</span>' + t + '</div><span class="sel"></span>'; pins.appendChild(d); });
        rows.forEach((x) => setRow(x, false)); sync(); closeAll(); return; }
      if (e.target.closest('[data-b=x]')) { rows.forEach((x) => setRow(x, false)); sync(); closeAll(); return; }
    });
    const fg = ph.closest('figure'); if (fg) fg.querySelector('.rp')?.addEventListener('click', () => { pins.querySelectorAll('.vh-2-pinin').forEach((x) => x.remove()); picks.hidden = true; adds.hidden = false; dim.hidden = false; rows.forEach((x) => setRow(x, false)); sync(); });
  });

  // 위키 ① 칩 · 카드 → 수은 막 450(새 자리) → 문서 · 뒤로 = 앱 기본 pop
  const NAMES = { person: '인물', nation: '국가', faction: '세력', place: '장소', term: '용어', event: '사건' };
  document.querySelectorAll('figure[data-vh2fx=wiki]').forEach((f) => {
    const host = f.querySelector('.lqt.vh-2-sw'), A = host.querySelector('.trA'), Bl = host.querySelector('.trB'), cv = host.querySelector('canvas.lqo');
    const list = A.firstElementChild, doc = f.querySelector('template[data-vh2doc]').content.firstElementChild;
    let sel = null, busy = false, at = 'list';
    const filter = (k) => { sel = (k === 'all' || k === sel) ? null : k;
      list.querySelectorAll('[data-c]').forEach((x) => x.classList.toggle('sub', (x.dataset.c === 'all' && !sel) || x.dataset.c === sel));
      let n = 0; list.querySelectorAll('.vh-2-card').forEach((x) => { const on = !sel || x.dataset.k === sel; x.style.display = on ? '' : 'none'; if (on) n++; });
      list.querySelector('.vh-2-fbl').textContent = sel ? ('새 ' + NAMES[sel] + ' 문서') : '새 문서';
      const em = list.querySelector('.vh-2-wempty'); em.hidden = !!n;
      if (!n) em.innerHTML = '<div class="vh-2-empty"><b>아직 ' + NAMES[sel] + ' 문서가 없어요</b><ul class="vh-2-dia"><li>오른쪽 아래 + 를 누르면 ' + NAMES[sel] + ' 문서를 바로 만들어요.</li></ul></div>'; };
    const open = () => { if (busy || at !== 'list') return; busy = true;
      if (V.rm(f)) { A.replaceChildren(doc); V.fade(doc); at = 'doc'; busy = false; V.say(f, '동작 줄이기 — 수은 막 없이 투명도 150ms'); return; }
      Bl.replaceChildren(doc); if (!V.at(cv, 0)) Bl.style.clipPath = '';
      V.say(f, '수은 막 0–450ms(새 자리 · 앱 760을 450에 맞춤) — 다음 동작 450ms부터');
      V.run(f, 'veil', 450, (t) => { if (!V.at(cv, t / 450)) Bl.style.clipPath = t > 225 ? 'none' : ''; },
        () => { A.replaceChildren(doc); Bl.replaceChildren(); V.at(cv, 0); Bl.style.clipPath = ''; at = 'doc'; busy = false; }); };
    const back = () => { if (busy || at !== 'doc') return; busy = true; f.querySelectorAll('[data-vh2-m]').forEach((m) => m.hidden = true);
      if (V.rm(f)) { A.replaceChildren(list); V.fade(list); at = 'list'; busy = false; return; }
      Bl.style.clipPath = 'none'; Bl.style.background = 'transparent'; Bl.replaceChildren(doc); A.replaceChildren(list);
      list.classList.remove('vh-2-popin'); V.reanim(list, 'vh-2-popin'); doc.classList.remove('vh-2-pop'); V.reanim(doc, 'vh-2-pop');
      V.say(f, '뒤로 = 앱 기본 pop: 문서 밀려 나감 200ms 강조 가속 · 목록 들어옴 300ms — 큰 효과 없음');
      setTimeout(() => { doc.classList.remove('vh-2-pop'); Bl.replaceChildren(); Bl.style.clipPath = ''; Bl.style.background = ''; at = 'list'; busy = false; }, 210); };
    f.addEventListener('click', (e) => {
      const r = e.target.closest('[data-vh2-run]'); if (r) { if (r.dataset.vh2Run === 'open') open(); else back(); return; }
      if (e.target.closest('[data-vh2-back]')) { back(); return; }
      const c = e.target.closest('[data-c]'); if (c && list.contains(c)) { filter(c.dataset.c); return; }
      const card = e.target.closest('.vh-2-card'); if (card && list.contains(card)) { if (card.dataset.t === '에드먼드 그레이') open(); else V.say(f, '이 시안은 「에드먼드 그레이」 문서만 열려요'); }
    });
    f.__vh2 = { open, back, seek: (p) => { Bl.replaceChildren(doc); V.at(cv, p); } };
    V.ready(() => V.at(cv, 0));
  });

  // 위키 ③ 새 문서 — 분류 칸
  const SUB = { person: '예: 견습 항해사', nation: '예: 등대로 이어진 북쪽 섬나라', faction: '예: 안개 속 항로를 파는 사람들', place: '예: 북해 연합의 큰 항구', term: '예: 안개 속에서 들리는 목소리', event: '예: 겨울 내내 항구가 막힘' };
  const AFL = { person: '소속 (선택)', faction: '속한 국가 (선택)', event: '상위 사건 (선택)' };
  document.querySelectorAll('.pf.vh-2-wsheet .ph').forEach((ph) => {
    const nm = ph.querySelector('[data-nm]'), sub = ph.querySelector('[data-sub]'), af = ph.querySelector('[data-af]'), afl = ph.querySelector('[data-afl]'), fn = ph.querySelector('[data-fnote]');
    ph.addEventListener('click', (e) => {
      const t = e.target.closest('.vh-2-nds [data-k]'); if (!t) return; const k = t.dataset.k;
      ph.querySelectorAll('.vh-2-nds [data-k]').forEach((x) => x.classList.toggle('on', x === t));
      nm.textContent = NAMES[k] + ' 이름'; sub.textContent = SUB[k];
      af.hidden = !AFL[k]; if (AFL[k]) afl.textContent = AFL[k]; fn.hidden = k !== 'faction';
      ph.querySelector('[data-ev]').hidden = k !== 'event'; ph.querySelector('[data-afv]').textContent = k === 'event' ? '없음 (단독 사건)' : '없음';
    });
  });

  // 위키 ⑧ 기밀 서고 — 봉인 풀림 1100 → 검은 태양 900 / 닫힘 650 → 봉인 1500
  document.querySelectorAll('figure[data-vh2fx=vault]').forEach((f) => {
    const host = f.querySelector('.lqt.vh-2-sun'), cv = host.querySelector(':scope > canvas.lqo'), Bl = host.querySelector('.trB'), sc_ = f.querySelector('canvas.vh-2-seal'), lst = f.querySelector('.vh-2-vlist');
    let inside = false, busy = false;
    const sun = (t) => { if (!V.at(cv, t)) Bl.style.clipPath = t > .5 ? 'none' : ''; };
    const seal = (t, b) => V.drawSeal(sc_, t, b, getComputedStyle(f.querySelector('.vh-2-scr')).backgroundColor && '#111111');
    const go = (a) => { if (busy) return; if ((a === 'open') === inside) return; busy = true; f.querySelectorAll('[data-vh2-m]').forEach((m) => m.hidden = true);
      if (V.rm(f)) { if (a === 'open') { seal(1, 1); sun(1); V.fade(Bl); inside = true; } else { lst.hidden = false; sun(0); seal(1, 0); inside = false; } busy = false;
        V.say(f, '동작 줄이기 — 끝 그림으로 바로(문은 투명도 150ms)'); return; }
      if (a === 'open') { lst.hidden = false; V.say(f, '봉인 풀림 0–1100 → 검은 태양 1100–2000ms(앱) — 다음 동작 2000ms부터');
        V.run(f, 'vault', 2000, (t) => { seal(1, V.cl(t / 1100)); sun(V.sg(t, 1100, 2000)); }, () => { inside = true; busy = false; }); }
      else { lst.hidden = true; V.say(f, '목록이 바로 빈 바탕 → 문 닫힘 0–650 → 봉인 다시 부음 650–2150ms(앱)');
        V.run(f, 'vault', 2150, (t) => { sun(1 - V.sg(t, 0, 650)); seal(t < 650 ? 0 : V.sg(t, 650, 2150), 0); }, () => { lst.hidden = false; inside = false; busy = false; }); } };
    f.addEventListener('click', (e) => { const r = e.target.closest('[data-vh2-run]'); if (!r) return; const a = r.dataset.vh2Run; if (a === 'open' || a === 'lock') go(a); });
    f.__vh2 = { go, seal, sun };
    V.ready(() => { sun(0); let n = 120; const tryS = () => { if (!seal(1, 0) && n-- > 0) requestAnimationFrame(tryS); }; tryS(); });
  });
})();
"""

RIB_GUARD = ("<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
             "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")


def diff_note(items):
    return '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ' + " ".join(f"{chr(0x2460 + i)} {t}" for i, t in enumerate(items)) + '</p>'


SECTIONS = [
    {"id": "vh-manuscript", "nav": "원고", "title": "원고 — 장 넘기기 물결 · 저장 물결 · 새 블록 잉크 방울",
     "lede": "멈춘 화면은 4판 공통 문법 C 수준(2단 머리 · 육각 알약 · 괘선 알림 · 앱에 있는 개수만 큰 가는 숫자 · ◆ · 확인 창 제목만 붓질 띠). 본문 블록은 앱 그대로 장식 없음. "
             "움직임이 핵심: 패널의 장 → 장 = 앱 물결, 저장 = 앱 저장 물결, 새 블록 = 잉크 한 방울(새 효과 300ms). 화면마다 큰 효과는 물결 하나, 잉크 · 저장 물결은 겹치지 않게 차례로.",
     "items": [ed_live(), ms_list(), ed_sheet(), ed_confirm(), ms_empty(), ed_light(), ed_wide(), ms_spec()],
     "notes": notes(MS_REF, MS_SPEC, MS_REVIEW, diff_note([
         "새 블록 잉크 방울은 앱에 없는 새 효과(앱은 새 블록에 순간 표시 없음, Editor.kt 286–303).",
         "저장 물결 시작을 300ms 늦춤 — 앱은 보내는 순간 저장 · 물결(ProjectStore.kt 103–111), 그대로면 잉크와 겹침.",
         "장 목록 「블록 N」을 오른쪽 큰 가는 숫자로 옮김(글은 그대로).",
         "빈 상태 안내 글을 ◆ 줄로 나눔(글은 그대로).",
     ]))},
    {"id": "vh-board", "nav": "추리 보드", "title": "추리 보드 — 연결 은 줄 · 사건 해결 금 리본",
     "lede": "바탕은 앱 먹 + 앱 점 격자, 노드만 단서판 찢긴 쪽지 · 흰 테 사진(이 화면에만), 선은 앱 그대로. 큰 효과는 연결 순간의 앱 은 줄(900ms, done 630에 선 + 시트)과 사건 문서를 보관한 순간의 앱 금 리본(1800ms) — "
             "금 리본은 앱에서 위키 사건 문서의 일이라 보드 노드 「열기」로 간 문서에서 보여 줌. 막대 · 안내 · 시트 · 창은 공통 문법.",
     "items": [board_live(), board_solve(), board_sheet(), board_confirm(), board_empty(), board_light(), board_wide(), board_spec()],
     "notes": notes(BD_REF, BD_SPEC, BD_REVIEW, diff_note([
         "연결 안내는 앱 보라 테 상자 대신 괘선 사이 알림(공통 문법).",
         "밝게 쪽지 #FCFCFC · 사진 #FFFFFF는 브리프에 없어 이 모듈에서 정함.",
         "금 리본은 보드 화면이 아니라 보드에서 연 사건 문서 — 앱 자리 그대로.",
         "E 시안의 선 끝 원 · 숯빛 판은 쓰지 않음(H 바탕 = 앱 먹, 앱에 없는 그림 안 더함).",
     ]))},
    {"id": "vh-wiki", "nav": "위키", "title": "위키 — 문서 열기 수은 막 · 기밀 서고 밀랍 봉인",
     "lede": "목록 · 문서 모두 앱 그대로 먹(종이 · 띠 없음) + 공통 문법. 큰 효과는 목록 카드 → 문서의 수은 막(450ms, 새 자리)과 기밀 서고의 앱 밀랍 봉인 → 검은 태양. "
             "기밀 서고는 앱에서 서재의 화면이라 앱 그대로 그리고 이 구역 끝에 둠. 뒤로 · 메뉴 · 시트 · 창은 앱 기본 움직임만.",
     "items": [wiki_live(), doc_view(), wiki_sheet(), wiki_confirm(), wiki_empty(), wiki_light(), wiki_wide(), vault()],
     "notes": notes(WK_REF, WK_SPEC, WK_REVIEW, diff_note([
         "목록 → 문서에 수은 막을 씀 — 앱은 패널 목적지끼리만(LiquidNav.kt 41–78), 길이도 450으로 줄임(앱 760).",
         "기밀 서고(서재 화면)를 위키 구역에 둠 — 브리프 배치, 앱 자리는 서재 › 기밀 서고.",
         "빈 상태 · 잠긴 서고 안내 글을 ◆ 줄로(글은 그대로).",
     ]))},
]
SECTIONS[-1]["notes"] += (RIB_GUARD + "<script>" + JS_CORE.replace("__MARKL__", json.dumps(_MARKL)) + "</script>"
                          + "<script>" + JS_MS + "</script><script>" + JS_REST + "</script>")
