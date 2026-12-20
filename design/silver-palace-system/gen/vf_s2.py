"""4판 변형 F 「깊이 있는 판」 — 원고 · 추리 보드 · 위키. 클래스 접두사 vf-2-.

변형 F 값(3차 묶음 브리프 F 절): 바탕 남흑 #16171f(위 #1b1c2a → 아래, v4_kit .v4g-nav) / 밝게 #F4F1EA.
높이 세 단계 — 모든 부품이 셋 중 하나:
- h0 바닥: 바탕 그대로, 그림자 없음(추리 보드 판 · 위키 문서 본문 · 빈 상태 글).
- h1 판(위 막대 · 목록 행 · 카드 · 원고 블록 · 보드 노드 · 인포박스 · 패널): 면 #1d1f2c / #FCFCFC, 1px 윗선, 그림자 두 겹.
- h2 떠 있음(시트 · 메뉴 · 확인 창 · 떠 있는 단추 · 알림 · 고른 블록 · 끄는 블록 · 고른 노드 · 끄는 노드): 면 #23263a / #FFFFFF.
- 눌림 = 한 단계 내려앉음(그림자 줄고 1px 아래로, 100ms), 끌기 = 한 단계 떠오름.
무대 빛: 어둡게만, 위쪽 120dp(95px)에 라디얼 rgba(143,178,242,.06) — 고정. 밝게는 종이라 없음(이 모듈에서 정함).
앱 상태 색 그대로: 체크 · 라디오 · 고른 블록 · 고른 노드 · 보내기 · 지금 화자 · 입력 포커스 = 보라, 즐겨찾기 · 인포박스 금 선 · 사건 때 = 금, 링크 = link 남청.
이 모듈에서 정한 값(F 표에 없음): 판 모서리 0(vf_parts 모서리 표와 같게 — 게임 판은 각진 직사각) · 3단 글 #9a9aa3(vf_s1과 같은 F 공통 값 — #8c8c94는 h2 위 4.46:1로 미달, #9a9aa3은 h2 5.3 · h1 5.9 · h0 6.4)
· 위키 분류 칩 = 앱 무채 테 #8c8c8c / #7a7a7a, 고른 칩만 h1로 떠오름(vf_parts와 같음).

화면 구성 · 글 · 누르는 순서는 vc_s2 · vd_s2(앱 코드와 다시 맞춘 것)를 따른다 — 관계 연결 = 아래 시트 · 메모를 고르면 첫 칸 「편집」
· 문서 고르기 「문서 이름 검색」 · 넓은 화면 조건 위키 600dp(PageDetailScreen.kt 123) · 보드 700dp(NodesScreen.kt 115).
이번에 앱 코드에서 다시 본 것:
- 블록: 고름 = 보라 1.5dp 테, 들림 = shadowElevation 8dp + 1.01배 + 바탕 면(Blocks.kt 108–126), 대사 = 초상 36dp · 이름 · 글(178–184, 말풍선 없음 — 「확정 시안 2」 주석).
- 노드: 고름 = 보라 2dp 테 + accentContainer(MapCanvas.kt 455–465), 선 이름표 = link 글 + surface 알약 + hairline(531–541), 판 = background(NodesScreen.kt 495).
- 아래 막대 = surface + hairline + shadowElevation 2dp, 칸 = surfaceContainer · 주 칸 primary(NodesScreen.kt 739–775), 연결 안내 = 보라 1dp 테(726–728).
- 새 문서 종류 칸 = 앱 KindCapsule(core/ui NewDocSheet.kt 347–387: 고른 칸만 surface + outline)을 vf_s1과 같은 각진 줄 + 무채 테로, 고른 칸만 h1.
- 프로젝트 패널 지금 자리 = bandSelection(ProjectPanel.kt 292–299) — 4판 「남청 지금 항목」으로 바꿈(앱 색 바꿈).
"""
import re

from base import ic, phone, wide, IC, torn_clip
from v4_kit import art, pill, band, ref_table, _brush_uri

# 어두운 h2 위 붓질 띠 = #3A4A8C 한 색(키트 띠의 옅은 끝 #283152가 h2 면에 묻힘 — vf_s1과 같음)
BAND_F = _brush_uri("#3A4A8C", "#3A4A8C")
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_board as B          # 데이터만: CARDS · SEGS · PENDING
import v3_wiki as W           # 데이터만: PAGES · INFO · CATS · CAT_NAME · CAT_IC

PREFIX = "vf-2-"
USES_DM = False

_I = {
    "vf2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "vf2_sync": '<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 5v4h-4M5 19v-4h4"/>',
    "vf2_err": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.3"/>',
    "vf2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vf2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vf2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "vf2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vf2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vf2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "vf2_send": '<path d="M4 12l16-7-6 16-3-7z"/><path d="M11 14l9-9"/>',
    "vf2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "vf2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "vf2_box": '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>',
    "vf2_dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="4" y="15" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/>',
    "vf2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vf2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vf2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    "vf2_link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "vf2_branch": '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>',
    "vf2_sup": '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>',
    "vf2_trash": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>',
    "vf2_open": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "vf2_file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "vf2_check": '<path d="M5 12l5 5 9-10"/>',
    "vf2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
    "vf2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "vf2_fold": '<path d="M6 15l6-6 6 6"/>',
    "vf2_drop": '<path d="M7 10l5 5 5-5"/>',
    "vf2_edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vf2_acct": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18c1.4-2.2 3.3-3 5.5-3s4.1.8 5.5 3"/>',
}
for _k, _v in _I.items():
    IC.setdefault(_k, _v)

# 대비(WCAG, 계산값) — 남흑 #16171f 위: #eeeeee 15.4 · #b4b4b4 8.6 · #9a9aa3 6.4 · 보라 #C4B8F4 9.8 · 남청 #8FB2F2 8.4 · 금 #C2AE98 8.3
# h1 #1d1f2c 위: #eeeeee 14.1 · #b4b4b4 7.9 · #9a9aa3 5.9 · 링크 7.6 · 금 7.6 / h2 #23263a 위: #eeeeee 12.8 · #b4b4b4 7.2 · #9a9aa3 5.3 · #F2B8B5 8.7
# (키트 3단 #8c8c94는 h2 위 4.46:1 → #9a9aa3, vf_s1과 같은 F 공통 값)
# 밝게 #F4F1EA 위: #202020 14.4 · #646464 5.3 · #6b6b6b 4.7 · 보라 #4B3AA6 7.6 · 남청 #3A4A8C 7.3 · 금 #76685A 4.8 / h1 #FCFCFC 위 #6b6b6b 5.2 · 금 5.3

CSS = r"""
/* ═════ 4판 변형 F · 원고 · 추리 보드 · 위키 (vf_s2) ═════ */
.pf.v4.vf-2-pg .ph.lt{background:#F4F1EA!important}
.pf .v4-v.vf-2-v{--v4-t3:#9a9aa3;--v4-pn:#23263a;--v4-solid:#23263a;--v4-row:#1d1f2c;--v4-in:#141520;--v4-ln:rgba(238,238,238,.13);--v4-ln2:rgba(238,238,238,.28);--v4-gold:#C2AE98;
  --vf2-f1:#1d1f2c;--vf2-f2:#23263a;--vf2-l1:inset 0 1px 0 rgba(255,255,255,.07);--vf2-l2:inset 0 1px 0 rgba(255,255,255,.10);
  --vf2-a1:0 1px 0 rgba(0,0,0,.5);--vf2-b1:0 2px 6px rgba(0,0,0,.35);--vf2-a2:0 8px 24px rgba(0,0,0,.55);--vf2-b2:0 2px 6px rgba(0,0,0,.4);
  --vf2-a0:0 0 0 rgba(0,0,0,.5);--vf2-b0:0 1px 2px rgba(0,0,0,.3);
  --vf2-d1:drop-shadow(0 1px 0 rgba(0,0,0,.5)) drop-shadow(0 2px 3px rgba(0,0,0,.35));--vf2-d2:drop-shadow(0 8px 12px rgba(0,0,0,.55)) drop-shadow(0 2px 3px rgba(0,0,0,.4));
  --vf2-t3h2:#9a9aa3;--vf2-h0f:#17181f;--vf2-l1c:rgba(255,255,255,.07);--vf2-ac:#C4B8F4;--vf2-acon:#1E1A36;--vf2-acc:#251F3D;--vf2-lk:#8FB2F2;--vf2-cur:#283152;--vf2-bar:#8FB2F2;--vf2-gold:#C2AE98;--vf2-gline:#A08F7C;
  --vf2-band:#EEEEEE;--vf2-bandt:#111111;--vf2-bandlk:#3A4A8C;--vf2-press:rgba(255,255,255,.06);--vf2-off:#2b2e44;--vf2-out:#606060;--vf2-mc:#262319;
  --vf2-sunk:#12131b;--vf2-paper:#F4F1EA;--vf2-tapln:#8c8c8c;--vf2-hair:rgba(238,238,238,.13)}
.pf .ph.lt .v4-v.vf-2-v,.v4-v.vf-2-v.lt{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-pn:#FFFFFF;--v4-solid:#FFFFFF;--v4-row:#FCFCFC;--v4-in:#FFFFFF;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.28);--v4-gold:#76685A;
  --vf2-f1:#FCFCFC;--vf2-f2:#FFFFFF;--vf2-l1:inset 0 1px 0 rgba(255,255,255,.9);--vf2-l2:inset 0 1px 0 rgba(255,255,255,.9);
  --vf2-a1:0 1px 2px rgba(0,0,0,.08);--vf2-b1:0 2px 6px rgba(0,0,0,.06);--vf2-a2:0 8px 24px rgba(0,0,0,.14);--vf2-b2:0 2px 6px rgba(0,0,0,.08);
  --vf2-a0:0 0 0 rgba(0,0,0,.08);--vf2-b0:0 1px 1px rgba(0,0,0,.05);
  --vf2-d1:drop-shadow(0 1px 1px rgba(0,0,0,.08)) drop-shadow(0 2px 3px rgba(0,0,0,.06));--vf2-d2:drop-shadow(0 8px 12px rgba(0,0,0,.14)) drop-shadow(0 2px 3px rgba(0,0,0,.08));
  --vf2-t3h2:#6b6b6b;--vf2-h0f:#F4F1EA;--vf2-l1c:rgba(255,255,255,.9);--vf2-ac:#4B3AA6;--vf2-acon:#FCFCFC;--vf2-acc:#F1EEFB;--vf2-lk:#3A4A8C;--vf2-cur:#ECEEF7;--vf2-bar:#3A4A8C;--vf2-gold:#76685A;
  --vf2-band:#202020;--vf2-bandt:#FCFCFC;--vf2-bandlk:#8FB2F2;--vf2-press:rgba(0,0,0,.04);--vf2-off:#e9e5dc;--vf2-out:#bbbbbb;--vf2-mc:#F4F1EA;
  --vf2-sunk:#ebe7de;--vf2-paper:#FCFCFC;--vf2-tapln:#7a7a7a;--vf2-hair:rgba(0,0,0,.12)}
.vf-2-v [hidden]{display:none!important}
.vf-2-pg.mv{border:0;background:none;border-radius:0;overflow:visible}
.vf-2-pg .rp{position:static;display:inline-block;margin-top:6px}

/* 무대 빛 — 위쪽 120dp, 고정(어둡게만) */
.vf-2-v::before{content:"";position:absolute;left:0;right:0;top:0;height:95px;pointer-events:none;z-index:4;
  background:radial-gradient(120% 100% at 50% 0,rgba(143,178,242,.06),rgba(143,178,242,0) 100%)}
.ph.lt .vf-2-v::before{display:none}

/* ── 높이 세 단계 ── h1 판 · h2 떠 있음 · 눌림(내려앉음) · 고름(h2 + 앱 보라 테) */
.vf-2-h1{background:var(--vf2-f1);border-radius:0;box-shadow:var(--vf2-l1),var(--vf2-a1),var(--vf2-b1),0 0 0 0 transparent}
.vf-2-h2{background:var(--vf2-f2);border-radius:0;box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2),0 0 0 0 transparent}
.vf-2-tap{cursor:pointer;transition:transform .1s cubic-bezier(.2,0,0,1),box-shadow .1s cubic-bezier(.2,0,0,1),background-color .1s}
.vf-2-h1.vf-2-tap:active,.vf-2-h1.prs{transform:translateY(1px);box-shadow:var(--vf2-l1),var(--vf2-a0),var(--vf2-b0),0 0 0 0 transparent}
.vf-2-v .v4-pn,.vf-2-v .vf-2-h2,.vf-2-v .v4-toast{--v4-t3:var(--vf2-t3h2)}
.vf-2-v .v4-pn{background:var(--vf2-f2);border:0;border-radius:0;box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2),0 0 0 0 transparent}
.vf-2-v .v4-pn.v4-sheet{border-radius:0}
.vf-2-v .v4-pn.v4-sheet .hdl{border-radius:2px}
.vf-2-v .v4-dim{background:rgba(0,0,0,.32)}
.pf .ph.dk .vf-2-v .v4-pn{--v4-band:%BANDF%}
/* 떠 있는 단추(육각은 clip-path라 그림자는 감싼 칸에) */
.vf-2-fw{position:absolute;z-index:3;filter:var(--vf2-d2);transition:filter .1s cubic-bezier(.2,0,0,1),transform .1s cubic-bezier(.2,0,0,1)}
.vf-2-fw:active{filter:var(--vf2-d1);transform:translateY(1px)}
.vf-2-fw.lo{filter:var(--vf2-d1)}
.vf-2-fab{right:13px;bottom:16px}
.vf-2-fab .v4-pill>span{height:42px;padding:0 24px}

/* 위 막대 = h1(상태 줄까지 덮음) — 2단 머리 · 저장 상태 */
.vf-2-top::before{content:"";position:absolute;left:0;right:0;top:-24px;bottom:0;z-index:-1;background:var(--vf2-f1);box-shadow:var(--vf2-l1),var(--vf2-a1),var(--vf2-b1)}
.vf-2-top.flat::before{top:0}
.vf-2-top .sv{display:inline-flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t2);flex:none;padding:0 4px;white-space:nowrap}
.vf-2-top .sv.err{color:var(--v4-danger)}
.vf-2-top .ib{cursor:pointer}.vf-2-top .ib.gd{color:var(--vf2-gold)}.vf-2-top .ib.op{color:var(--v4-t1)}
.vf-2-top .tt small:empty{display:none}
.pf .vf-2-pg .sbar{position:relative;z-index:5}

/* 알약 · 입력칸 */
.vf-2-v .v4-pill.on{--b:var(--vf2-ac);--t:var(--v4-t1);--f:var(--vf2-acc)}
.vf-2-v .v4-pill.gd{--b:var(--vf2-gold)}
/* 위키 분류 칩(앱 그대로 무채 테 #8c8c8c / #7a7a7a): 안 고름 = h0 면, 고른 칩만 h1로 떠오름(면 + 1px 윗선) */
.vf-2-v .v4-pill.wc{--b:var(--vf2-tapln);--f:var(--vf2-h0f);--t:var(--v4-t2)}
.vf-2-v .v4-pill.wc.sel{--f:var(--vf2-f1);--t:var(--v4-t1)}
.vf-2-v .v4-pill.wc.sel>span{box-shadow:inset 0 1px 0 var(--vf2-l1c);font-weight:600}
.vf-2-v .v4-pill:active>span,.vf-2-v .v4-pill.prs>span{filter:brightness(1.3)}
.ph.lt .vf-2-v .v4-pill:active>span,.ph.lt .vf-2-v .v4-pill.prs>span,.vf-2-v.lt .v4-pill.prs>span{filter:brightness(.93)}
.vf-2-v .v4-pill.off{opacity:.38;pointer-events:none}
.vf-2-v .v4-pill.sm>span{height:36px;padding:0 15px;font-size:11.5px}
.vf-2-v .v4-pill.sm>span::before,.vf-2-v .v4-pill.sm>span::after{display:none}
.vf-2-v .v4-in{border-color:var(--vf2-tapln);background:var(--v4-in);border-radius:0}
.vf-2-v .v4-in.on{border-color:var(--vf2-ac);box-shadow:inset 0 0 0 .5px var(--vf2-ac)}.vf-2-v .v4-in.on .lb{color:var(--vf2-ac)}
.vf-2-v .v4-in.err{border-color:var(--v4-danger)}.vf-2-v .v4-in.err .lb{color:var(--v4-danger)}
.vf-2-tb{display:inline-flex;align-items:center;min-height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer}
.vf-2-cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-2px}

/* 목록 행 = h1 */
.vf-2-r{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:5px 6px 5px 12px;box-sizing:border-box;color:var(--v4-t1);font-size:11.5px}
.vf-2-r+.vf-2-r{margin-top:6px}
.vf-2-r .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vf-2-r .tx{flex:1;min-width:0}
.vf-2-r .tx b{display:block;font-weight:400;font-size:12px;line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-r .tx b.sf{font:400 13.5px/1.35 var(--fsr)}
.vf-2-r .tx i{display:block;font-style:normal;font-size:10px;line-height:1.4;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-r .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;font-size:11px;line-height:1.45}
.vf-2-r .tx i.mt{color:var(--v4-t3)}
.vf-2-r .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer;border-radius:50%}
.vf-2-r .mo:active{background:var(--vf2-press)}
.vf-2-r.fo{outline:2px solid var(--v4-t1);outline-offset:2px}
.vf-2-r.off{opacity:.38}
/* h2 안의 줄은 판 없이(상자 속 상자 금지) — 괘선으로만 */
.vf-2-flat .vf-2-r{background:none;box-shadow:none;border-radius:0;padding-left:4px}
.vf-2-flat .vf-2-r+.vf-2-r{margin-top:0;border-top:1px solid var(--vf2-hair)}
.vf-2-flat .vf-2-r:active,.vf-2-flat .vf-2-r.prs{background:var(--vf2-press);transform:none}
.vf-2-gl{font-size:9.5px;color:var(--v4-t3);margin:12px 2px 4px;letter-spacing:.02em}
.vf-2-gl b{font:200 16px/1 var(--fd);color:var(--vf2-gold);margin-left:3px}
.vf-2-empty{display:flex;flex-direction:column;align-items:center;gap:10px;padding:0 28px;text-align:center}
.vf-2-empty>b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vf-2-empty>p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}

/* 메뉴 · 시트 · 창 = h2 */
.vf-2-menu{position:absolute;z-index:6;width:196px;padding:4px;transform-origin:50% 0}
.vf-2-menu.upw{transform-origin:50% 100%}
.vf-2-mi{display:flex;align-items:center;gap:10px;height:38px;padding:0 10px;font-size:11.5px;color:var(--v4-t1);cursor:pointer;white-space:nowrap;border-radius:0}
.vf-2-mi .ico{width:18px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vf-2-mi .tx{flex:1}
.vf-2-mi .ck{width:18px;display:grid;place-items:center;color:var(--vf2-ac)}
.vf-2-mi:active,.vf-2-mi.prs{background:var(--vf2-press)}
.vf-2-mi.off{opacity:.38;pointer-events:none}
.vf-2-mi.dg,.vf-2-mi.dg .ico{color:var(--v4-danger)}
.vf-2-menu .ml{font-size:9px;color:var(--v4-t3);padding:7px 10px 3px;letter-spacing:.02em}
.vf-2-menu hr{border:0;height:1px;background:var(--vf2-hair);margin:3px 6px}
.vf-2-sh{margin:0 0 4px}
.vf-2-sh small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vf-2-sh b{display:block;font:400 17px/1.35 var(--fsr);color:var(--v4-t1)}
.vf-2-q{font-size:11px;line-height:1.55;color:var(--v4-t2);margin-top:6px;white-space:pre-line}
.vf-2-dlg{top:50%;transform:translateY(-50%)}
.vf-2-dlg .v4-band{font-size:15px;line-height:1.55}
.vf-2-dlg p.d{white-space:pre-line}
.vf-2-v .v4-toast{background:var(--vf2-f2);box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2)}

/* ── 움직임(변형 F 토큰) ── vf.rise 300 강조 감속 · vf.sink 200 강조 가속 · vf.press 100 · vf.lift 150 · vf.sheet 450/300 · vf.dialog 300/150 · vf.menu 150 · vf.rule 300 · vf.band 450(150 늦게) */
@keyframes vf2-fade{from{opacity:0}to{opacity:1}}
@keyframes vf2-rise{from{opacity:0;transform:scale(.98);box-shadow:var(--vf2-l1),var(--vf2-a1),var(--vf2-b1),0 0 0 0 transparent}
  to{opacity:1;transform:none;box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2),0 0 0 0 transparent}}
@keyframes vf2-menu{from{opacity:0;transform:scale(.98) translateY(-2px);box-shadow:var(--vf2-l1),var(--vf2-a1),var(--vf2-b1),0 0 0 0 transparent}
  to{opacity:1;transform:none;box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2),0 0 0 0 transparent}}
@keyframes vf2-sheet{from{transform:translateY(100%);box-shadow:var(--vf2-l1),var(--vf2-a1),var(--vf2-b1),0 0 0 0 transparent}
  to{transform:none;box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2),0 0 0 0 transparent}}
@keyframes vf2-sheetout{from{transform:none}to{transform:translateY(100%)}}
@keyframes vf2-dlg{from{opacity:0;transform:translateY(-50%) scale(.98);box-shadow:var(--vf2-l1),var(--vf2-a1),var(--vf2-b1),0 0 0 0 transparent}
  to{opacity:1;transform:translateY(-50%);box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2),0 0 0 0 transparent}}
@keyframes vf2-dlgout{from{opacity:1;transform:translateY(-50%)}to{opacity:0;transform:translateY(-50%) scale(.98)}}
@keyframes vf2-band{from{background-size:0% 72%}to{background-size:100% 72%}}
@keyframes vf2-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes vf2-toast{from{opacity:0;transform:translateY(8px) scale(.98)}to{opacity:1;transform:none}}
.vf-2-v .vf-2-up,.mv.go .vf-2-upmv{animation:vf2-sheet .45s cubic-bezier(.05,.7,.1,1) both}
.vf-2-v .vf-2-down{animation:vf2-sheetout .3s cubic-bezier(.3,0,.8,.15) both}
.vf-2-v .vf-2-dimin,.mv.go .vf-2-dimmv{animation:vf2-fade .2s linear both}
.vf-2-v .vf-2-menu.op{animation:vf2-menu .15s cubic-bezier(.2,0,0,1) both}
.vf-2-v .vf-2-dlg.op,.mv.go .vf-2-dlgmv{animation:vf2-dlg .3s cubic-bezier(.05,.7,.1,1) both}
.vf-2-v .vf-2-dlg.op .v4-band,.mv.go .vf-2-dlgmv .v4-band{animation:vf2-band .45s cubic-bezier(.05,.7,.1,1) .15s both}
.vf-2-v .vf-2-dlg.cl{animation:vf2-dlgout .15s cubic-bezier(.3,0,.8,.15) both}
.vf-2-v .v4-toast.op{animation:vf2-toast .3s cubic-bezier(.05,.7,.1,1) both}
.vf-2-v .v4-toast.op .rl{animation:vf2-rule .3s cubic-bezier(.2,0,0,1) both}
.mv.go .vf-2-risemv{animation:vf2-rise .3s cubic-bezier(.05,.7,.1,1) both}
body.rm .vf-2-v .vf-2-up,body.rm .mv.go .vf-2-upmv,body.rm .vf-2-v .vf-2-menu.op,body.rm .vf-2-v .vf-2-dlg.op,body.rm .mv.go .vf-2-dlgmv,body.rm .vf-2-v .v4-toast.op,body.rm .mv.go .vf-2-risemv{animation:vf2-fade .15s linear both!important}
body.rm .vf-2-v .vf-2-down,body.rm .vf-2-v .vf-2-dlg.cl,body.rm .vf-2-v .v4-toast.op .rl,body.rm .vf-2-v .v4-band{animation:none!important}
body.rm .vf-2-v *,body.rm .vf-2-v{transition:none!important}
@media (prefers-reduced-motion:reduce){
 .vf-2-v .vf-2-up,.mv.go .vf-2-upmv,.vf-2-v .vf-2-menu.op,.vf-2-v .vf-2-dlg.op,.mv.go .vf-2-dlgmv,.vf-2-v .v4-toast.op,.mv.go .vf-2-risemv{animation:vf2-fade .15s linear both!important}
 .vf-2-v .vf-2-down,.vf-2-v .vf-2-dlg.cl,.vf-2-v .v4-toast.op .rl,.vf-2-v .v4-band{animation:none!important}
 .vf-2-v *{transition:none!important}}

/* ═════ 원고 — 블록 = h1 판, 고른 · 끄는 블록 = h2 ═════ */
.vf-2-bd{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,0px);display:flex;flex-direction:column;justify-content:flex-end;gap:8px;padding:0 12px 12px;overflow:hidden}
.vf-2-b{position:relative;flex:none;padding:8px 10px;touch-action:none;
  transition:transform .2s cubic-bezier(.3,0,.8,.15),box-shadow .2s cubic-bezier(.3,0,.8,.15),background-color .2s}
.vf-2-dl{display:flex;gap:8px;align-items:flex-start}
.vf-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px var(--v4-ln2);background:var(--vf2-off);display:grid;place-items:center;font:400 12px var(--fsr);color:var(--v4-t1)}
.vf-2-av svg.art{display:block;width:100%;height:100%}
.vf-2-dl .cl{flex:1;min-width:0}
.vf-2-nm{display:block;font:500 11px/1.3 var(--fs);color:var(--v4-t1);margin:2px 0 2px}
.vf-2-tx{font-size:12.5px;line-height:1.6;color:var(--v4-t1)}
.vf-2-b.dr{box-shadow:var(--vf2-a1),var(--vf2-b1),0 0 0 0 transparent;outline:1.2px dashed var(--vf2-out);outline-offset:-1.2px;color:var(--v4-t2);font-size:11px;line-height:1.55}
.vf-2-b.sc{background:var(--vf2-band);color:var(--vf2-bandt);box-shadow:var(--vf2-a1),var(--vf2-b1),0 0 0 0 transparent;font:600 12.5px/1.5 var(--fsr);padding:9px 12px}
.vf-2-lk{color:var(--vf2-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vf-2-b.sc .vf-2-lk{color:var(--vf2-bandlk)}
.vf-2-b:active:not(.lift){transform:translateY(1px);box-shadow:var(--vf2-l1),var(--vf2-a0),var(--vf2-b0),0 0 0 0 transparent;transition-duration:.1s}
.vf-2-b.sc:active:not(.lift),.vf-2-b.dr:active:not(.lift){box-shadow:var(--vf2-a0),var(--vf2-b0),0 0 0 0 transparent}
.vf-2-b.on{background:var(--vf2-f2);box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2),0 0 0 1.5px var(--vf2-ac);
  transition:transform .3s cubic-bezier(.05,.7,.1,1),box-shadow .3s cubic-bezier(.05,.7,.1,1),background-color .3s}
.vf-2-b.lift{z-index:4;background:var(--vf2-f2);transform:scale(1.01);box-shadow:var(--vf2-l2),var(--vf2-a2),var(--vf2-b2),0 0 0 0 transparent;
  transition:transform .15s cubic-bezier(.05,.7,.1,1),box-shadow .15s cubic-bezier(.05,.7,.1,1),background-color .15s}
.vf-2-b.sc.lift{background:var(--vf2-band)}
.vf-2-b.drag{transition:box-shadow .15s cubic-bezier(.05,.7,.1,1),background-color .15s;cursor:grabbing}
.vf-2-b.gone{display:none}
/* 입력 묶음 = h1(아래 가장자리) */
.vf-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--vf2-f1);box-shadow:var(--vf2-l1),0 -1px 0 rgba(0,0,0,.35);padding:7px 10px 9px;display:flex;flex-direction:column;gap:6px}
.ph.lt .vf-2-cp{box-shadow:var(--vf2-l1),0 -1px 0 rgba(0,0,0,.08),0 -2px 6px rgba(0,0,0,.04)}
.vf-2-ctx{display:flex;align-items:center;gap:7px;min-height:38px;padding-left:10px;font-size:11px;color:var(--v4-t1);background:var(--vf2-sunk);border-radius:0}
.vf-2-ctx .ic{color:var(--v4-t2);flex:none}
.vf-2-ctx b{flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-mode{display:flex;gap:4px}
.vf-2-mode .v4-pill>span{padding:0 18px}
.vf-2-ir{display:flex;align-items:flex-end}
.vf-2-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) .06s}
.vf-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.vf-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.5px var(--vf2-ac)}
.vf-2-who .vf-2-av{width:30px;height:30px;box-shadow:none}
.vf-2-att{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;border:1px solid var(--vf2-tapln);color:var(--v4-t1);opacity:0;transform:scale(.6);box-sizing:border-box}
.vf-2-cp[data-m=dr] .vf-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.vf-2-cp[data-m=dr] .vf-2-att{opacity:1;transform:none}
.vf-2-cp[data-m=sc] .vf-2-slot{width:0}
.vf-2-cp[data-m=sc] .vf-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
.vf-2-fd{flex:1;min-width:0;background:var(--vf2-tapln);padding:1px;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.vf-2-fd.on{background:var(--vf2-ac)}
.vf-2-fi{min-height:36px;display:flex;align-items:center;padding:6px 18px;font-size:12px;line-height:1.45;color:var(--v4-t1);background:var(--vf2-sunk);
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.vf-2-fi>span{min-width:0}
.vf-2-fi .pt{color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-cp[data-m=dr] .vf-2-fd{background:none;clip-path:none;padding:0;border:1px dashed var(--vf2-tapln);border-radius:0}
.vf-2-cp[data-m=dr] .vf-2-fd.on{border-color:var(--vf2-ac)}
.vf-2-cp[data-m=dr] .vf-2-fi{clip-path:none;padding:6px 12px;border-radius:0}
.vf-2-cp[data-m=sc] .vf-2-fd{clip-path:none;padding:1.5px;background:var(--v4-t2);border-radius:0}
.vf-2-cp[data-m=sc] .vf-2-fi{clip-path:none;padding:6px 12px;font-family:var(--fsr);font-weight:600;border-radius:0}
.vf-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:var(--vf2-off);color:var(--v4-t3)}
.vf-2-send.go{background:var(--vf2-ac);color:var(--vf2-acon);cursor:pointer}
.vf-2-menu .vf-2-av{width:24px;height:24px}
/* 장 목록 */
.vf-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:12px 12px 0}
.vf-2-ch{min-height:56px;padding-right:2px}
/* 펼친 화면 — 프로젝트 패널 = h1 */
/* 펼친 화면 늘 보이는 프로젝트 패널 = h1 — vf_s1 ⑧과 같은 모양(이름 17px · 짧은 금 선 · 테 두른 네모 셋 · 줄 46px · 지금 = 남청 면 + 3dp + 굵게 · 장 = 금 「N장」) */
.vf-2-pp{position:absolute;left:0;top:0;bottom:0;width:213px;padding:14px 10px 10px;display:flex;flex-direction:column;box-sizing:border-box;z-index:3;border-radius:0}
.vf-2-pp .hd{padding:0 8px}
.vf-2-pp .hd b{display:block;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vf-2-pp .hd i{display:block;width:38px;height:1px;background:var(--vf2-gline,#A08F7C);margin:7px 0 10px}
.vf-2-pp .sq{display:flex;gap:6px;margin:0 3px 8px}
.vf-2-pp .sq span{flex:1;height:38px;display:grid;place-items:center;color:var(--v4-t2);border:1px solid var(--v4-ln2);border-radius:0}
.vf-2-pp .sq span.on{color:var(--vf2-gold)}
.vf-2-pp .v4-in{min-height:38px;gap:8px;margin:0 3px 6px;font-size:11px}
.vf-2-pi{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 8px 4px 12px;box-sizing:border-box;font-size:11.5px;color:var(--v4-t1);border-radius:0}
.vf-2-pi .ic{color:var(--v4-t2);flex:none}
.vf-2-pi.cur{background:var(--vf2-cur);box-shadow:inset 3px 0 0 var(--vf2-bar);color:var(--v4-t1);font-weight:700}
.vf-2-pi.cur .ic{color:var(--v4-t1)}
.vf-2-pi.ch{min-height:38px;padding:0 10px;font-size:11px;color:var(--v4-t2);gap:0}
.vf-2-pi.ch.cur{color:var(--v4-t1)}
.vf-2-pi em{font-style:normal;font-weight:600;color:var(--vf2-gold);margin-right:4px;flex:none}
.vf-2-pi .t{margin-left:auto;font-size:9.5px;color:var(--v4-t2);font-weight:400}
.vf-2-pi .w{margin-left:7px;width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;box-sizing:border-box;flex:none}
.vf-2-pi span.tl{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-pp .lb{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;padding:10px 10px 3px}
.vf-2-pp .sc2{flex:1;min-height:0;overflow:hidden;margin-top:4px;border-top:1px solid var(--v4-ln);-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.vf-2-pp .ft{margin-top:auto}
.vf-2-ed{position:absolute;left:213px;right:0;top:0;bottom:0}

/* ═════ 추리 보드 — 판 = h0(바탕 그대로), 노드 = h1, 고른 · 끄는 노드 = h2. 단서판 부품(찢긴 종이 · 흰 테 사진 · 점선)은 여기에만 ═════ */
.vf-2-cv{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.vf-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.vf-2-ln path{fill:none;stroke:rgba(238,238,238,.5);stroke-width:1.1;stroke-dasharray:1.6 2.4}
.vf-2-ln circle{fill:#181922;stroke:rgba(238,238,238,.7);stroke-width:1}
.vf-2-ln rect{fill:var(--vf2-f1);stroke:var(--vf2-hair);stroke-width:1}
.vf-2-ln text{font:9.5px var(--fs);fill:var(--vf2-lk)}
.ph.lt .vf-2-ln path{stroke:rgba(32,32,32,.5)}.ph.lt .vf-2-ln circle{fill:#F4F1EA;stroke:rgba(32,32,32,.65)}
.vf-2-ln .new path,.vf-2-ln .new circle{clip-path:inset(0 100% 0 0);transition:clip-path .45s cubic-bezier(.2,0,0,1)}
.vf-2-ln .new .lbw{opacity:0;transition:opacity .2s}
.ph.linked .vf-2-ln .new path,.ph.linked .vf-2-ln .new circle{clip-path:inset(0 0 0 0)}
.ph.named .vf-2-ln .new .lbw.has{opacity:1}
.vf-2-c{position:absolute;cursor:pointer;filter:var(--vf2-d1);
  transition:filter .2s cubic-bezier(.3,0,.8,.15),transform .2s cubic-bezier(.3,0,.8,.15)}
.vf-2-c:active{filter:drop-shadow(0 0 0 rgba(0,0,0,0)) drop-shadow(0 1px 1px rgba(0,0,0,.3));transform:translateY(1px);transition-duration:.1s}
.vf-2-c.on,.vf-2-c.drag{filter:var(--vf2-d2);transform:translateY(-2px);
  transition:filter .3s cubic-bezier(.05,.7,.1,1),transform .3s cubic-bezier(.05,.7,.1,1)}
.vf-2-c.drag{transform:translate(6px,-8px) scale(1.03);cursor:grabbing;z-index:2}
.vf-2-n{position:absolute;inset:0;background:var(--vf2-paper);color:#202020;padding:10px 11px 9px;font-size:11px;line-height:1.4;box-sizing:border-box}
.vf-2-n .k{display:block;font-size:9px;color:#646464;margin-bottom:2px}
.vf-2-n .ft{position:absolute;right:10px;bottom:7px;font-size:9px;color:#646464}
.vf-2-p{position:absolute;inset:0;background:var(--vf2-paper);padding:4px 4px 0}
.vf-2-p svg.art{display:block;width:100%}
.vf-2-p .cp{display:block;padding:3px 2px 0;font-size:11px;line-height:1.25;color:#202020;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-p .cp i{font-style:normal;color:#646464;font-size:9px;margin-left:4px}
.vf-2-c .sel{position:absolute;inset:-5px;border:2px solid var(--vf2-ac);border-radius:0;opacity:0;transition:opacity .12s;pointer-events:none}
.vf-2-c.on .sel{opacity:1}
.vf-2-c.miss{filter:none;opacity:.55}
.vf-2-c.miss .vf-2-p{background:none;outline:1px dashed var(--v4-ln2);outline-offset:-1px}
.vf-2-c.miss .vf-2-p svg{opacity:.25}
.vf-2-c.miss .vf-2-p .cp{color:var(--v4-t2)}.vf-2-c.miss .vf-2-p .cp i{color:var(--v4-t3)}
.vf-2-fit{right:8px;top:8px}
.vf-2-stale{left:8px;top:8px}
.vf-2-acts{left:8px;right:8px;bottom:10px;padding:7px;border-radius:0!important}
.vf-2-acts .hd{font:400 13px/1.3 var(--fsr);color:var(--v4-t1);padding:0 3px 7px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-acts .hd i{font:9.5px var(--fs);font-style:normal;color:var(--v4-t2);margin-left:6px}
.vf-2-acts .rw{display:flex;gap:4px}
.vf-2-ac{flex:1;height:46px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:9.5px;color:var(--v4-t1);background:var(--vf2-sunk);border-radius:0;cursor:pointer;box-sizing:border-box}
.vf-2-ac .ic{color:var(--v4-t2)}
.vf-2-ac.pr{background:#F4F1EA;color:#202020}.vf-2-ac.pr .ic{color:#202020}
.ph.lt .vf-2-ac.pr,.vf-2-v.lt .vf-2-ac.pr{background:#202020;color:#F4F1EA}.ph.lt .vf-2-ac.pr .ic,.vf-2-v.lt .vf-2-ac.pr .ic{color:#F4F1EA}
.vf-2-ac.off{opacity:.38;pointer-events:none}
.vf-2-ac:active,.vf-2-ac.prs{background:var(--vf2-press)}
.vf-2-hint{top:86px;bottom:auto}
.vf-2-hint .rl::after{background:var(--vf2-ac)!important}
.vf-2-pair{display:flex;align-items:center;gap:8px;font:400 13px/1.3 var(--fsr);color:var(--v4-t1);margin-top:10px}
.vf-2-pair i{font-style:normal;color:var(--v4-t2)}
.vf-2-sheet .v4-in{margin-top:16px}
.vf-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
.vf-2-ft{display:flex;align-items:center;justify-content:space-between;margin-top:12px}
.vf-2-ck{width:18px;height:18px;border:1.5px solid var(--v4-t2);border-radius:2px;display:grid;place-items:center;flex:none;color:var(--vf2-acon);box-sizing:border-box}
.vf-2-ck.on{background:var(--vf2-ac);border-color:var(--vf2-ac)}
.vf-2-side{position:absolute;right:0;top:50px;bottom:0;width:229px;padding:14px 12px;box-sizing:border-box;border-radius:0;z-index:2}
.vf-2-side .acol{display:grid;gap:6px;margin:12px 0}
.vf-2-side .acol .v4-pill>span{justify-content:flex-start}
.vf-2-edge{display:flex;align-items:center;gap:6px;min-height:38px;font-size:11px;color:var(--v4-t1);border-top:1px solid var(--vf2-hair)}
.vf-2-edge .a{color:var(--v4-t2)}.vf-2-edge .l{font-size:10px;color:var(--vf2-lk)}
.vf-2-edge .t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-edge .e{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}

/* ═════ 위키 — 카드 h1, 문서 본문 = h0 위 글, 인포박스 h1 ═════ */
.vf-2-pg2{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:10px 12px 0}
.vf-2-find{gap:8px;color:var(--v4-t3)}.vf-2-find .ic{color:var(--v4-t2)}
.vf-2-chipr{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;margin:10px -12px 10px;padding:2px 12px}
.vf-2-chipr::-webkit-scrollbar{display:none}
.vf-2-chipr .v4-pill{cursor:pointer}
.vf-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding-bottom:12px}
.vf-2-card{min-height:118px;padding:9px 9px 7px;display:flex;flex-direction:column;gap:3px;box-sizing:border-box}
.vf-2-card .hd{display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--v4-t2)}
.vf-2-card .ti{display:flex;align-items:center;gap:3px;font:400 13.5px/1.3 var(--fsr);color:var(--v4-t1);margin-top:2px}
.vf-2-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-card .ds{font-size:11px;line-height:1.4;color:var(--v4-t2);height:31px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vf-2-card .af{display:flex;align-items:center;gap:3px;font-size:9.5px;color:var(--v4-t2);height:15px;margin-top:auto}
.vf-2-pt{flex:none;line-height:0;box-shadow:0 0 0 1px var(--v4-ln2);border-radius:50%;overflow:hidden}
.vf-2-pt svg.art{display:block}
.vf-2-bdg{flex:none;width:25px;height:25px;display:grid;place-items:center;border:1px solid var(--v4-ln2);border-radius:50%;color:var(--v4-t2);box-sizing:border-box}
.vf-2-fav{color:var(--vf2-gold);flex:none;display:inline-grid}
.vf-2-wempty{grid-column:1/-1;padding:30px 0 0}
.vf-2-dc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:14px 14px 0}
.vf-2-head{display:flex;gap:12px;align-items:flex-start}
.vf-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.vf-2-head h3{margin:0;word-break:keep-all;display:flex;align-items:center;gap:5px;font:400 21px/1.25 var(--fd);color:var(--v4-t1)}
.vf-2-sb{font-size:11.5px;line-height:1.45;color:var(--v4-t2)}
.vf-2-aff{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:var(--v4-t2)}
.vf-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.vf-2-tag{font-size:9.5px;color:var(--v4-t2);border:1px solid var(--v4-ln2);padding:2px 9px;border-radius:999px}
.vf-2-ib{position:relative;margin-top:12px;overflow:hidden}
.vf-2-ib::before{content:"";position:absolute;left:0;right:0;top:0;height:1.6px;background:var(--vf2-gline);z-index:1}
.vf-2-ib .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid var(--vf2-hair);font-size:11px;color:var(--v4-t1)}
.vf-2-ib .r:first-of-type{border-top:0}
.vf-2-ib .r.lkr{min-height:38px}
.vf-2-ib .r i{font-style:normal;font-size:9.5px;color:var(--v4-t2);width:66px;flex:none}
.vf-2-ibh{display:flex;align-items:center;gap:9px;padding:10px 11px 9px;background:var(--vf2-mc)}
.vf-2-ibh b{display:block;font:400 15px/1.25 var(--fd);color:var(--v4-t1)}
.vf-2-ibh small{display:block;font:600 10px var(--fsr);color:var(--vf2-gold);margin-top:1px}
.vf-2-ibh .bx{width:28px;height:28px;display:grid;place-items:center;border:1px solid var(--vf2-gold);border-radius:50%;color:var(--vf2-gold);flex:none}
.vf-2-sec{display:flex;align-items:center;min-height:38px;margin-top:14px;border-bottom:1px solid var(--v4-ln2);font:400 16px/1.3 var(--fsr);color:var(--v4-t1)}
.vf-2-sec .no{margin-right:7px}.vf-2-sec .tx{flex:1}
.vf-2-sec .fo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);margin-right:-8px}
.vf-2-pp2{font-size:12px;line-height:1.65;color:var(--v4-t1);margin:8px 0 0}
.vf-2-fn{color:var(--vf2-lk);font-size:9px;vertical-align:super;font-weight:600}
.vf-2-h{font:400 16px/1.3 var(--fsr);color:var(--v4-t1);margin:16px 0 4px}
.vf-2-h.s{font-size:13px;color:var(--v4-t2);margin-top:10px}
.vf-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:var(--v4-t1);padding:6px 0;border-top:1px solid var(--vf2-hair)}
.vf-2-fl b{color:var(--vf2-lk);font-weight:600;width:30px;flex:none}
.vf-2-rl{display:flex;align-items:center;min-height:38px;border-top:1px solid var(--vf2-hair);gap:10px;cursor:pointer}
.vf-2-rl .n{flex:1;font:400 12.5px var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-2-rl .l{font-size:11px;color:var(--vf2-lk)}
.vf-2-ev{display:flex;gap:8px;min-height:38px;border-top:1px solid var(--vf2-hair);padding:7px 0;align-items:flex-start;box-sizing:border-box}
.vf-2-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:var(--vf2-gold);line-height:1.4}
.vf-2-ev .n{font:400 12.5px/1.3 var(--fsr);color:var(--v4-t1)}
.vf-2-ev .n small{display:block;font:10px var(--fs);color:var(--v4-t2);margin-top:2px}
.vf-2-wl{position:absolute;left:213px;top:50px;bottom:0;right:196px;overflow:hidden;padding:14px 16px 0 18px}
.vf-2-wr{position:absolute;right:0;top:50px;bottom:0;width:196px;border-left:1px solid var(--vf2-hair);padding:12px 12px 0;overflow:hidden;box-sizing:border-box}
.vf-2-wr .vf-2-ib{margin-top:0}
.vf-2-wr .vf-2-h{margin:12px 0 2px}
/* 분류 변경 라디오 · 새 문서 종류 칸 */
.vf-2-rd{display:flex;align-items:center;gap:10px;min-height:41px;font-size:12px;color:var(--v4-t1);cursor:pointer;border-radius:0;padding:0 4px}
.vf-2-rd:active{background:var(--vf2-press)}
.vf-2-rd .ic{color:var(--v4-t2)}
.vf-2-ra{width:18px;height:18px;border-radius:50%;border:1.5px solid var(--v4-t2);box-sizing:border-box;display:grid;place-items:center;flex:none}
.vf-2-ra.on{border-color:var(--vf2-ac)}.vf-2-ra.on::after{content:"";width:8px;height:8px;border-radius:50%;background:var(--vf2-ac)}
/* 새 문서 종류 칸 = vf_s1과 같은 모양: 각진 줄(입력칸 면) + 무채 테 1px, 고른 칸만 h1로 떠오름 + 무채 테 */
.vf-2-kc{display:flex;gap:2px;padding:2px;background:var(--v4-in);box-shadow:inset 0 0 0 1px var(--vf2-tapln);margin-top:14px;border-radius:0}
.vf-2-ks{flex:1 1 0;min-width:0;height:36px;display:flex;align-items:center;justify-content:center;border-radius:0;font:600 10.5px/1 var(--fs);color:var(--v4-t2);cursor:pointer;white-space:nowrap;
  transition:background-color 150ms cubic-bezier(.2,0,0,1),box-shadow 150ms cubic-bezier(.2,0,0,1)}
.vf-2-ks.on{background:var(--vf2-f1);color:var(--v4-t1);box-shadow:inset 0 0 0 1px var(--vf2-tapln),var(--vf2-a1),var(--vf2-b1)}
body.rm .vf-2-ks{transition:none}
.vf-2-af{display:flex;align-items:center;min-height:44px;border:1px solid var(--vf2-tapln);border-radius:0;padding:4px 6px 4px 12px;box-sizing:border-box;background:var(--v4-in);margin-top:13px;cursor:pointer}
.vf-2-af .c{flex:1}.vf-2-af small{display:block;font-size:9px;color:var(--v4-t2)}.vf-2-af span{display:block;font-size:11.5px;color:var(--v4-t2)}
.vf-2-af .ic{color:var(--v4-t2)}
.vf-2-btns{display:flex;gap:8px;margin-top:16px}.vf-2-btns>.v4-pill{flex:1}.vf-2-btns>.v4-pill>span{width:100%;box-sizing:border-box}

/* ═════ 부품 상태 판 ═════ */
figure.pf.vf-2-specf{width:300px}
.vf-2-spec{position:relative;width:300px;box-sizing:border-box;background:linear-gradient(180deg,#1b1c2a,#16171f);color:#eeeeee;padding:12px 12px 14px;border-radius:14px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.vf-2-spec.lt{background:#F4F1EA;color:#202020;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.vf-2-spec::before{display:none}
.vf-2-spec .sl{font-size:9.5px;color:var(--v4-t3);margin:14px 0 6px;letter-spacing:.02em}
.vf-2-spec .sl:first-child{margin-top:0}
.vf-2-spec .sr{display:flex;flex-wrap:wrap;gap:8px;align-items:flex-start}
.vf-2-spec .vf-2-cap{display:block;font-size:9px;color:var(--v4-t3);margin-top:5px;text-align:center}
.vf-2-spec .cell{display:flex;flex-direction:column;align-items:center}
.vf-2-spec .vf-2-b{width:100%;box-sizing:border-box}
.vf-2-sw{width:84px;height:46px;display:grid;place-items:center;font-size:9.5px;color:var(--v4-t2)}
.vf-2-sw.h0{border:1px dashed var(--v4-ln2);border-radius:0}
.vf-2-cmp{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.vf-2-cmp>div{display:flex;flex-direction:column;gap:6px}
.vf-2-cmp .vf-2-b{padding:6px 8px;font-size:10px}
.vf-2-cmp .vf-2-tx{font-size:10.5px;line-height:1.5}
.vf-2-cmp .vf-2-av{width:22px;height:22px}
.vf-2-cmp .bare .vf-2-b{background:none;box-shadow:none}
.vf-2-cmp .bare .vf-2-b.sc{background:var(--vf2-band)}
.vf-2-cmp .bare .vf-2-b.dr{outline:1.2px dashed var(--vf2-out)}
.vf-2-load{display:flex;align-items:center;gap:8px;font-size:9.5px;color:var(--v4-t2)}
.vf-2-load i{width:14px;height:14px;border-radius:50%;border:1.5px solid var(--v4-ln2);border-top-color:var(--v4-t1);animation:vf2-spin .9s linear infinite;box-sizing:border-box}
@keyframes vf2-spin{to{transform:rotate(360deg)}}
body.rm .vf-2-load i{animation:none}
@media (prefers-reduced-motion:reduce){.vf-2-load i{animation:none}}
""".replace("%BANDF%", BAND_F)

# ───────── 공통 ─────────
SAVE = {"저장됨": ("vf2_cloud", ""), "저장 중": ("vf2_sync", ""), "저장 실패": ("vf2_err", "err")}


def save_html(state="저장됨"):
    i, c = SAVE[state]
    return f'<span class="sv{(" " + c) if c else ""}">{ic(i, 13, 1.5)}{state}</span>'


def tbar(title, small="", lead="menu", right=(), save=None, style="", flat=False):
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    sm = f"<small>{small}</small>"
    sv = save_html(save) if save else ""
    rt = ""
    for r in right:
        r = tuple(r) if isinstance(r, tuple) else (r,)
        name, cls, attrs = r[0], (r[1] if len(r) > 1 else ""), (r[2] if len(r) > 2 else "")
        rt += f'<span class="ib{(" " + cls) if cls else ""}" {attrs}>{ic(name, 18, 1.5)}</span>'
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-top vf-2-top{" flat" if flat else ""}"{st}>{ld}<span class="tt">{sm}<b>{title}</b></span>{sv}{rt}</div>'


def fig(body, dark=True, cls="", label="", sub=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-nav vf-2-pg{(' ' + cls) if cls else ''}", label=label, sub=sub)


def wfig(body, label, sub, h=460, dark=True, cls="", w=640):
    return wide(body, "ink", dark, label=label, sub=sub, h=h, w=w).replace(
        'class="pf wide"', f'class="pf wide v4 v4g-nav vf-2-pg{(" " + cls) if cls else ""}"', 1)


def wrap(inner, cls=""):
    return f'<div class="v4-v v4-s vf-2-v{(" " + cls) if cls else ""}">{inner}</div>'


def fbtn(p, cls="vf-2-fab", attrs="", lo=False):
    """떠 있는 단추(h2) — 육각 알약은 clip-path라 그림자는 감싼 칸에."""
    return f'<span class="vf-2-fw {cls}{" lo" if lo else ""}" {attrs}>{p}</span>'


def mi(label, icon, cls="", attrs="", end=""):
    return (f'<div class="vf-2-mi{(" " + cls) if cls else ""}" {attrs}><span class="ico">{ic(icon, 16, 1.5)}</span>'
            f'<span class="tx">{label}</span>{end}</div>')


def r_(title, sub="", icon=None, end="", cls="", attrs="", serif=False, two=False, h1=True):
    ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>' if icon else ""
    sb = f'<i class="{"two" if two else ""}{" mt" if sub == "비어 있음" else ""}">{sub}</i>' if sub else ""
    c = "vf-2-r" + (" vf-2-h1" if h1 else "") + ((" " + cls) if cls else "")
    return f'<div class="{c}" {attrs}>{ico}<span class="tx"><b{" class=sf" if serif else ""}>{title}</b>{sb}</span>{end}</div>'


def sheet_head(small, title):
    return f'<div class="vf-2-sh"><small>{small}</small><b>{title}</b></div>'


def dlg(title, body, ok="삭제", hidden=False, cls=""):
    h = " hidden" if hidden else ""
    return (f'<div class="v4-pn v4-dlg vf-2-dlg{(" " + cls) if cls else ""}"{h}>' + band(title, sm=True)
            + f'<p class="d" data-pv>{body}</p><div class="v4-acts">' + pill("취소", attrs='data-a="no"')
            + pill(ok, "dg", attrs='data-a="yes"') + '</div></div>')


def empty_(title, body, action=""):
    return f'<div class="vf-2-empty"><b>{title}</b><p>{body}</p>{action}</div>'


def vtoast(text, action=None, style="", cls="", hidden=False):
    st = f' style="{style}"' if style else ""
    ac = pill(action) if action else ""
    return (f'<div class="v4-toast{" " + cls if cls else ""}"{st}{" hidden" if hidden else ""}><i class="rl t"></i><i class="rl b"></i>'
            f'<b>{text}</b>{ac}</div>')


def replay():
    return '<button class="rp" type="button">다시 보기</button>'


def spec(inner, label, sub="", light=False, cls=""):
    lt = " lt" if light else ""
    return (f'<figure class="pf vf-2-specf{(" " + cls) if cls else ""}"><div class="v4-v vf-2-v vf-2-spec{lt}">{inner}</div>'
            f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption></figure>')


def table(rows):
    return ref_table(rows, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


def spec_table(rows):
    return ref_table(rows, head=("부품", "높이", "크기(dp · sp)", "색 · 선 · 그림자", "상태 · 움직임(ms · 이징)"))


def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과", "비고"))


def notes(ref, sp, rv, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(ref)
            + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값(높이 포함)</h3>' + spec_table(sp)
            + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함</h3>' + review_table(rv) + extra)


def panel(cur_dest="원고", cur_ch=None, cur_doc=None, scroll=0):
    """프로젝트 패널(앱 ProjectPanel.kt 100–215) = h1 판, vf_s1 ⑧과 같은 모양. 지금 자리 = 남청 면 + 3dp 띠 + 굵게(앱 bandSelection — 앱 색 바꿈)."""
    def item(icon, label, end=""):
        c = " cur" if label == cur_dest else ""
        return f'<div class="vf-2-pi{c}">{ic(icon, 16, 1.5)}<span class="tl">{label}</span>{end}</div>'
    chs = "".join(f'<div class="vf-2-pi ch{" cur" if i == cur_ch else ""}"><span class="tl"><em>{i + 1}장</em>{t}</span>'
                  f'{"<span class=w aria-label=\"쓰는 중\"></span>" if i == 1 else ""}</div>'
                  for i, (t, _) in enumerate(M.CHAPTERS))
    docs = "".join(f'<div class="vf-2-pi ch{" cur" if t == cur_doc else ""}"><span class="tl">{t}</span></div>'
                   for t in ("에드먼드 그레이", "은 식기 도난", "실버리움", "식기장"))
    return ('<div class="vf-2-pp vf-2-h1"><div class="hd"><b>은빛 궁전의 밤</b><i></i></div>'
            f'<div class="sq"><span>{ic("book", 17, 1.5)}</span><span>{ic("set", 17, 1.5)}</span><span class="on">{ic("vf2_starf", 16, 1.2)}</span></div>'
            f'<div class="v4-in">{ic("search", 15, 1.5)}<span class="ph0">이 프로젝트 검색</span></div>'
            + item("vf2_dash", "개요") + item("vf2_note", "원고") + item("nodes", "추리 보드") + item("wiki", "위키")
            + item("vf2_staro", "즐겨찾기", '<span class="t">2</span>')
            + f'<div class="sc2"><div style="margin-top:-{scroll}px"><div class="lb">장</div>{chs}<div class="lb">최근 위키 문서</div>{docs}</div></div>'
            + f'<div class="ft">{item("vf2_tune", "앱 설정")}</div></div>')


# ═════════════════════ 원고 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="vf-2-av"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="vf-2-lk">\1</span>', t)


def block(b, cls=""):
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="vf-2-dl">{av(who)}<div class="cl"><span class="vf-2-nm">{who}</span>'
                 f'<div class="vf-2-tx">{linked(text)}</div></div></div>')
    else:
        inner = linked(text)
    return (f'<div class="vf-2-b vf-2-h1 {t}{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>')


def body_blocks(cb, lift=None, sel=None, style="", top=74, only=None):
    out = []
    for b in BLOCKS:
        if only and b[0] not in only:
            continue
        cls = " ".join(c for c, on in (("lift", b[0] == lift), ("on", b[0] == sel)) if on)
        out.append(block(b, cls))
    return f'<div class="vf-2-bd" style="--cb:{cb}px;top:{top}px;{style}">{"".join(out)}</div>'


def ed_head(title="사라진 은 식기", save="저장됨", style="", flat=False):
    return tbar(title, small="원고", lead="back", save=save, style=style, flat=flat)


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, focus=False):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="vf-2-ctx">{ic("pen" if k == "edit" else "vf2_ins", 15, 1.5)}<b>{label}</b>{pill(act, cls="sm")}</div>'
    modes = "".join(pill(n, cls="sm" + (" on" if m == mode else ""), attrs=f'data-m="{m}"') for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = (f'<span>{text}<span class="vf-2-cur"></span></span>' if text
          else (f'<span class="pt">{ph}</span>' if not focus else f'<span><span class="vf-2-cur"></span></span><span class="pt">{ph}</span>'))
    send = "vf-2-send go" if text else "vf-2-send"
    return (f'<div class="vf-2-cp" data-m="{mode}">{c}<div class="vf-2-mode">{modes}</div>'
            f'<div class="vf-2-ir"><div class="vf-2-slot"><span class="vf-2-who" data-a="who">{av(who)}</span>'
            f'<span class="vf-2-att" data-a="att">{ic("clip", 18, 1.5)}</span></div>'
            f'<div class="vf-2-fd{" on" if (focus or text) else ""}"><div class="vf-2-fi">{fd}</div></div><span class="{send}">{ic("vf2_send", 17, 1.5)}</span></div></div>')


CB = 102      # 입력 묶음 높이(종류 줄 38 + 입력 줄 38 + 여백)


def speaker_menu(current="리안", hidden=False, style=""):
    def person(n):
        ck = f'<span class="ck">{ic("vf2_check", 16, 1.8)}</span>' if n == current else '<span class="ck"></span>'
        return (f'<div class="vf-2-mi" data-who="{n}"><span class="ico">{av(n, 24)}</span>'
                f'<span class="tx">{n}</span>{ck}</div>')
    rows = ('<div class="ml">이 장의 화자 · 최근 쓴 순</div>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<hr><div class="ml">인물</div>' + person("왕비 엘리너")
            + '<hr>' + mi("이름 없음", "vf2_noname", attrs='data-who=""') + mi("새 인물…", "vf2_padd"))
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn vf-2-menu vf-2-spk upw{"" if hidden else " op"}"{st}{" hidden" if hidden else ""}>{rows}</div>'


def doc_sheet(hidden=True):
    """문서 연결 시트(Pickers.kt 153–220) — 위키 문서 · 장을 골라 [[이름]]으로 넣음. h2 안의 줄은 판 없이 괘선만."""
    pages = [("에드먼드 그레이", "인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.", "person"),
             ("동쪽 회랑", "장소 · 식기장으로 이어지는 복도.", "place"),
             ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "person"),
             ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "place")]
    rows = "".join(r_(t, s, icon=i, cls="vf-2-tap", attrs=f'data-pick="{t}"', h1=False) for t, s, i in pages)
    chs = "".join(r_(t, s, icon="book", cls="vf-2-tap", attrs=f'data-pick="{t}"', h1=False)
                  for t, s in (("연회의 밤", "장 · 블록 31"), ("동쪽 회랑", "장 · 블록 12")))
    h = " hidden" if hidden else ""
    return (f'<div class="v4-pn v4-sheet vf-2-sheet vf-2-docs" style="top:150px"{h}><span class="hdl"></span>'
            + sheet_head("원고", "문서 연결")
            + '<div class="vf-2-q">선택한 문서 이름이 [[이름]]으로 들어가요. 블록에서 누르면 그 문서가 열려요.</div>'
            + f'<div class="v4-in vf-2-find" style="margin-top:10px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
            + f'<div class="vf-2-gl">위키</div><div class="vf-2-flat">{rows}</div>'
            + f'<div class="vf-2-gl">원고</div><div class="vf-2-flat">{chs}</div></div>')


def ed_live():
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안")
             + speaker_menu(hidden=True, style=f"left:6px;bottom:{CB - 44}px")
             + '<div class="v4-dim vf-2-dimin" hidden></div>' + doc_sheet())
    return fig(b, cls="vf-2-mlive",
               label="① 기본 — 장 편집기 · 블록 = h1 판 (눌러 보기)",
               sub="남흑 바탕(h0) 위에 블록마다 h1 판(면 #1d1f2c · 1px 윗선 · 그림자 두 겹 · 모서리 0 — vf_parts 모서리 표). 위 막대도 h1(상태 줄까지 덮음, 그림자가 본문 위로 떨어짐), 입력 묶음은 아래 가장자리 h1. 위쪽 95px에 무대 빛(고정, 거의 안 보일 만큼). "
                   "블록을 누르면 1px 내려앉음(vf.press 100ms). 대사 = 초상 · 이름 · 글(역할 없음), 지침 = 판 테가 점선, 장면 = 앱 반대 색 띠가 그대로 판. "
                   "「대사 · 지침 · 장면」(고름 = 앱 보라) → 왼쪽 칸이 초상 → 클립 → 없음. 초상 → 화자 메뉴 h2(vf.menu 150ms, h1 그림자에서 h2로 자라며), 지침의 클립 → 「문서 연결」 시트 h2(vf.sheet 450ms).")


def ch_rows():
    out = []
    for i, (t, s) in enumerate(M.CHAPTERS):
        end = f'<span class="mo" data-a="more" aria-label="「{t}」 메뉴">{ic("v4_more", 16, 1.6)}</span>'
        out.append(r_(t, s, end=end, cls="vf-2-ch vf-2-tap", attrs=f'data-i="{i}"', serif=True, two=True))
    return "".join(out)


def ms_list():
    menu = ('<div class="v4-pn vf-2-menu vf-2-cm" style="width:178px" hidden>' + mi("제목 수정", "pen")
            + mi("위로 옮기기", "vf2_up", attrs='data-u') + mi("아래로 옮기기", "vf2_down", attrs='data-d') + mi("보관", "vf2_box") + '</div>')
    b = wrap(tbar("원고", lead="menu", save="저장됨")
             + f'<div class="vf-2-ls">{ch_rows()}</div>'
             + fbtn(pill("새 장", "pr", icon="plus")) + menu)
    return fig(b, cls="vf-2-mcl",
               label="② 메뉴 — 장 목록 ⋮ (눌러 보기)",
               sub="장 줄 = h1 판 56px(72dp) · 사이 6px(바닥이 보여야 판이 갈림). 제목 명조 13.5px · 「블록 N · 마지막 줄」 2줄 11px — 글 · 자리 앱 그대로(Manuscript.kt 198–246). "
                   "⋮ → 메뉴 h2(줄 38px): 제목 수정 · 위로 · 아래로 옮기기 · 보관 — 맨 위 「위로」 · 맨 아래 「아래로」는 끔 38%. 메뉴는 h1 그림자에서 h2로 자라며 150ms. "
                   "「새 장」 = 떠 있는 단추 h2(육각이라 그림자는 감싼 칸에 drop-shadow). 누르면 h1로 내려앉음.")


def ed_sheet():
    sh = doc_sheet(hidden=False).replace('vf-2-docs"', 'vf-2-docs vf-2-upmv"', 1)
    b = wrap(ed_head() + body_blocks(CB) + composer("dr", "리안") + '<div class="v4-dim vf-2-dimmv"></div>' + sh)
    return fig(b, cls="mv",
               label="③ 시트 — 지침의 클립 → 「문서 연결」 h2",
               sub="시트 = h2(면 #23263a · 모서리 0). 깔림 = 덮개 검정 .32(앱은 흐림 되는 기기 — 폴드8 포함 — 에서 .32 + 뒤 흐림 16dp, 흐림 못 쓰는 기기만 .40 · Backdrop.kt 59–87. 시안은 흐림 없이 .32). 2단 머리 「원고 / 문서 연결」(띠 없음) · 안내 · 「문서 이름 검색」 · 묶음 「위키」 「원고」 · 줄 46px. "
                   "시트 안 줄은 판을 또 올리지 않고 괘선으로만 나눈다(h2 위 h1 = 상자 속 상자). 장 줄의 「블록 N」은 앱처럼 둘째 줄 글. "
                   "올라옴 vf.sheet 450ms 강조 감속 — 올라오며 그림자가 h1 → h2로 자람. 앱은 고르면 바로 닫히고 [[이름]]이 들어감(Pickers.kt 153–220). " + replay())


def block_menu():
    rows = (mi("수정", "pen", attrs='data-a="edit"')
            + mi("대사로 변경", "vf2_swap", "to-dl") + mi("지침으로 변경", "vf2_swap", "to-dr") + mi("장면으로 변경", "vf2_swap", "to-sc")
            + mi("위로 옮기기", "vf2_up") + mi("아래로 옮기기", "vf2_down") + mi("아래에 삽입", "vf2_ins")
            + "<hr>" + mi("삭제", "vf2_trash", "dg", attrs='data-a="del"'))
    return f'<div class="v4-pn vf-2-menu vf-2-bm" hidden>{rows}</div>'


def ed_confirm():
    d = ('<div class="v4-dim vf-2-dimin" hidden></div>'
         + dlg("블록을 삭제할까요?", f"「{M.preview(BLOCKS[2])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.", hidden=True, cls="vf-2-del"))
    tst = vtoast("블록을 삭제했어요", action="되돌리기", style=f"bottom:{CB + 10}px", hidden=True)
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안") + block_menu() + d + tst)
    return fig(b, cls="vf-2-mdm",
               label="④ 확인 창 — 길게 → 블록이 h2로 떠오름 → 메뉴 · 끌기 → 삭제 → 되돌리기 (눌러 보기)",
               sub="블록을 0.45초 누르면(마우스는 오른쪽 단추도) 블록이 h2로 떠오르고(vf.lift 150ms · 1.01배 · 판 면 — 앱 shadowElevation 8dp 자리) 메뉴 h2가 그 자리에서 펴진다. "
                   "떠오른 채 위아래로 끌면 메뉴가 닫히고 끄는 블록 = h2로 손가락을 따라가며, 놓으면 그 자리에 놓이고 h1로 가라앉는다(vf.sink 200ms 강조 가속). "
                   "「삭제」 → 확인 창 h2(300ms, h1에서 자라며) · 제목 붓질 띠 150ms 늦게 450ms 그어짐 · 취소 / 삭제(오른쪽 아래, 앱 그대로) → 괘선 사이 알림 h2 + 「되돌리기」. 처음엔 메뉴가 열린 채 보인다.")


def ms_empty():
    em = empty_("아직 장이 없어요", "오른쪽 아래 +를 눌러 첫 장을 쓰세요. 장 제목은 나중에 언제든 수정할 수 있어요.")
    b = wrap(tbar("원고", lead="menu", save="저장됨") + f'<div style="position:absolute;left:0;right:0;top:124px">{em}</div>'
             + fbtn(pill("새 장", "pr", icon="plus")))
    return fig(b, label="⑤ 빈 상태 — 장이 없는 원고",
               sub="앱 EmptyState = 제목 + 안내 글(그림 없음, Components.kt 297 · Manuscript.kt 111–114 — 글 그대로 한 문단). 빈 상태 글은 h0 — 바닥에 바로 놓고 판을 깔지 않는다. "
                   "화면에 판은 위 막대 h1 · 떠 있는 단추 h2 둘뿐. 제목 명조 16px · 글 11px(#b4b4b4 8.6:1). 읽기 전용이면 「이 프로젝트는 읽기 전용이에요.」")


def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = wrap(ed_head(save="저장 중") + body_blocks(CB + 44, sel="b5")
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt))
    return fig(b, dark=False,
               label="⑥ 밝게 — 블록 메뉴 「수정」 뒤(고른 블록 = h2 + 보라 테)",
               sub="밝게 바탕 #F4F1EA(h0) · 판 #FCFCFC(h1 그림자 .08/.06) · 고른 블록 #FFFFFF h2(그림자 .14/.08) + 앱 보라 테 1.5px #4B3AA6. 무대 빛은 밝게에 없음. "
                   "「수정 중」 + 취소(입력 묶음 안 오목한 칸), 입력칸 포커스 · 보내기 = 보라(앱 그대로). 장면 = 앱 반대 색 띠 #202020 + 띠 위 링크 #8FB2F2, 지침 = 점선 테 #bbbbbb. 3단 글 #6b6b6b.")


def ed_wide():
    ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="vf-2-ed">' + ed_head(style="top:0", flat=True) + body_blocks(CB + 44, sel="b6", top=50, style="padding:0 18px 12px")
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')
    return wfig(wrap(panel("원고", cur_ch=1) + ed), h=560,
                label="⑦ 펼친 화면 — 패널 h1 + 편집기 · 840dp (아래에 삽입 · 지침)",
                sub="넓은 창은 프로젝트 패널 280dp가 늘 보이고 편집기가 남은 칸(장 목록 칸은 편집기 칸이 840dp 이상일 때만 — 이 너비엔 없음, Editor.kt 124 · Root.kt 287). "
                    "패널 = h1 판(앱은 반대 색 띠 — 앱 색 바꿈), 지금 자리 「원고」 · 2장 = 남청 면 + 3dp 띠 + 굵게(앱 bandSelection — 앱 색 바꿈), 장 번호 = 금 「N장」 굵게, 쓰는 중 구슬 · 짧은 금 선(앱) — 패널 모양은 사무소 · 개요(vf_s1 ⑦ · ⑧)와 같다. "
                    "기준 블록 = h2 + 보라 테, 「…」 아래에 삽입 중 + 끝내기, 지침이라 왼쪽 칸은 클립.")


def ms_spec():
    pills = "".join(f'<span class="cell">{pill(n, cls="sm" + c)}<span class="vf-2-cap">{cap}</span></span>'
                    for n, c, cap in (("대사", "", "기본"), ("대사", " prs", "눌림"), ("대사", " on", "고름 · 보라"), ("대사", " off", "끔 38%")))
    sw = ('<span class="cell"><span class="vf-2-sw h0">h0</span><span class="vf-2-cap">바닥 · 그림자 없음</span></span>'
          '<span class="cell"><span class="vf-2-sw vf-2-h1">h1</span><span class="vf-2-cap">판</span></span>'
          '<span class="cell"><span class="vf-2-sw vf-2-h2">h2</span><span class="vf-2-cap">떠 있음</span></span>')
    b3 = BLOCKS[5]
    st = ('<div style="display:flex;flex-direction:column;gap:9px">'
          + block(b3) + block(b3, "prs").replace('vf-2-h1 dl prs"', 'vf-2-h1 dl" style="transform:translateY(1px);box-shadow:var(--vf2-l1),var(--vf2-a0),var(--vf2-b0)"')
          + block(b3, "on") + block(b3, "lift") + '</div>')
    caps = '<span class="vf-2-cap" style="text-align:left">위에서부터 기본(h1) · 눌림(내려앉음 1px) · 고름(h2 + 보라 1.5px) · 들림 · 끌기(h2 · 1.01배)</span>'
    cmp_ = ('<div class="vf-2-cmp"><div>' + "".join(block(b) for b in BLOCKS[4:8]) + '<span class="vf-2-cap">이 변형 — 블록 = h1 판</span></div>'
            + '<div class="bare">' + "".join(block(b) for b in BLOCKS[4:8]) + '<span class="vf-2-cap">대안 — 블록 h0(앱처럼 판 없음)</span></div></div>')
    bar = ('<div style="display:flex;gap:12px;align-items:center;height:38px;padding:0 8px;border-radius:0" class="vf-2-top vf-2-h1">'
           + save_html("저장 중") + save_html("저장됨") + save_html("저장 실패") + '<span class="vf-2-load"><i></i>불러오는 중</span></div>')
    inner = ('<div class="sl">높이 세 단계</div><div class="sr">' + sw + '</div>'
             + '<div class="sl">블록 상태</div>' + st + caps
             + '<div class="sl">종류 알약 — 36px(46dp) · 글 11.5px(14sp)</div><div class="sr">' + pills + '</div>'
             + '<div class="sl">저장 상태 · 오류 · 불러오는 중</div>' + bar
             + '<div class="sl">난잡함 비교 — 같은 블록 넷</div>' + cmp_)
    return spec(inner, "⑧ 원고 부품 상태 — 높이 · 기본 · 눌림 · 고름 · 들림/끌기 · 끔 · 오류 · 불러오는 중 + 판 있음/없음 비교",
                "오른쪽 「대안」은 블록 판을 빼고 앱처럼 바닥에 바로 둔 것 — 본문 판이 많아 난잡한지 견줘 보시라고 둠(정해 주실 것).")


MS_REF = [
    ("바탕", "남흑 #16171f(위 #1b1c2a) h0 + 위쪽 95px 무대 빛 rgba(143,178,242,.06) 고정", "남흑 바탕 — 5(설정 · 확인 창 · 의뢰 상세 · 캐릭터 · 편지)", "본문 · 위 막대 · 입력 묶음 자리 · 높이(Editor.kt 124 · 468 · 579)"),
    ("높이 세 단계", "h0 바닥 · h1 판 · h2 떠 있음, 1px 윗선 + 그림자 두 겹", "—(변형 정의 — 근거 표에 그림자 · 높이 줄 없음)", "앱도 들린 블록 8dp · 아래 막대 2dp 그림자(Blocks.kt 115 · NodesScreen.kt 745)"),
    ("블록", "h1 판 · 지침 = 판 테 점선 · 장면 = 반대 색 띠 판 · 고름 h2 + 보라 1.5px · 들림 · 끌기 h2", "—(변형 정의)", "대사 = 초상 · 이름 · 글, 역할 없음(Blocks.kt 178–184) · 고름 보라 테 · 들림 1.01배"),
    ("위 막대", "h1 판(상태 줄까지) · 2단 머리: 작은 「원고」 / 장 제목 + 저장 상태", "2단 머리 — 5(설정 · 단서판 · 일정 · 캐릭터 · 의뢰)", "← · 장 제목 · 「원고」 · 저장 상태(Editor.kt 579–640). 순서는 앱과 반대(앱은 제목이 위)"),
    ("장 목록", "h1 판 줄 56px · 사이 6px · ⋮", "짙은 행 — 3(설정 · 대화 선택지 · 의뢰 상세)", "제목 · 「블록 N · 마지막 줄」 · 비어 있음 · ⋮ · FAB 「새 장」(Manuscript.kt 198–246)"),
    ("⋮ · 블록 · 화자 메뉴", "h2 판, 줄 38px, 삭제만 붉은 글, h1 → h2로 자라며 150ms", "짙은 판 — 3", "같은 항목 · 순서 · 끔 조건(Manuscript.kt 241–245 · Editor.kt 642 · Pickers.kt 55)"),
    ("문서 연결 시트", "h2 · 2단 머리(띠 없음) · 줄은 괘선만", "2단 머리 — 5", "글 · 찾기 · 묶음 · 줄(Pickers.kt 153–220)"),
    ("삭제 확인 · 알림", "h2 창 + 붓질 띠 제목(450ms, 150 늦게) · 괘선 사이 알림 h2 + 되돌리기", "붓질 띠 — 5 · 괘선 알림 — 4 · 육각 알약 — 5", "「블록을 삭제할까요?」(Editor.kt 538) · 「블록을 삭제했어요」 되돌리기(Editor.kt 368)"),
    ("빈 상태", "h0 위 명조 제목 + 글(판 없음)", "빈 화면 = 명조 한 줄 + 안내 — 1", "제목 · 글 한 문단(Manuscript.kt 111–114)"),
    ("고름 · 보내기 · 화자 · 링크", "앱 색 그대로: 보라 #C4B8F4 / #4B3AA6, 링크 남청 #8FB2F2 / #3A4A8C", "—", "Composer.kt 147 · 304 · Blocks.kt 205–215"),
    ("펼친 화면", "패널 h1(vf_s1 ⑧과 같은 모양) · 지금 자리 남청 면 + 3dp 띠 + 굵게 · 장 번호 = 금 「N장」", "지금 항목 남청 — 4", "패널 구성 · 쓰는 중 구슬 · 짧은 금 선(ProjectPanel.kt 100–215). 패널 색 · 지금 자리 색만 바뀜"),
]
MS_SPEC = [
    ("바탕", "h0", "무대 빛 높이 120dp", "#16171f(위 #1b1c2a) / #F4F1EA · 빛 라디얼 rgba(143,178,242,.06) 어둡게만", "움직이지 않음"),
    ("위 막대", "h1", "64dp + 상태 줄 · 위 줄 11sp 명조 #9a9aa3 · 제목 19sp", "#1d1f2c / #FCFCFC · 윗선 1dp · 0 1 0 50% + 0 2 6 35%", "저장 순간 물결(앱 효과 그대로)"),
    ("블록", "h1 → h2", "안 여백 10×12dp · 모서리 0 · 사이 10dp · 초상 36dp · 글 16sp", "h1 면 · 지침 테 1.5dp 점선 #606060 · 장면 #EEEEEE / #202020", "눌림 100ms 1dp 아래 · 고름 300ms 강조 감속(h2 + 보라 1.5dp) · 들림 150ms 1.01배 · 놓음 200ms 강조 가속 cubic-bezier(.3,0,.8,.15)"),
    ("장 줄", "h1", "최소 72dp · 사이 8dp · 제목 17sp · 둘째 줄 14sp 2줄 · ⋮ 48dp", "h1 면 · 테 없음", "눌림 100ms(그림자 0 0 0 / 0 1 2 30% + 1dp 아래)"),
    ("메뉴", "h2", "폭 248dp · 줄 48dp(38px) · 글 14sp · 아이콘 20dp · 모서리 0", "#23263a / #FFF · 윗선 10% · 0 8 24 55% + 0 2 6 40%", "vf.menu 150ms 표준 cubic-bezier(.2,0,0,1) — scale .98→1 + 그림자 h1→h2"),
    ("시트", "h2", "손잡이 40×4dp · 2단 머리 11sp / 21sp · 줄 58dp · 모서리 0", "h2 · 덮개 검정 .32 하나(앱: 흐림 되는 기기 .32 + 뒤 흐림 16dp, 못 쓰는 기기 .40 — 밝게/어둡게 구분 없음, Backdrop.kt 59–87. 시안은 흐림 없이 .32)", "vf.sheet 오름 450ms 강조 감속 / 내림 300ms 강조 가속 · 덮개 200 / 150"),
    ("확인 창", "h2", "좌우 여백 25dp · 제목 19sp 붓질 띠 · 글 14sp · 알약 48dp", "h2 + 붓질 띠 #3A4A8C→#283152", "vf.dialog 300ms(.98→1 + 그림자 자람) / 150ms · vf.band 450ms 150 늦게"),
    ("알림 · 떠 있는 단추", "h2", "알약 48 · 52dp", "h2 · 단추 그림자는 감싼 칸 drop-shadow(0 8 12 / 0 2 3)", "알림 300ms + 괘선 300ms 표준 · 단추 눌림 100ms h2→h1"),
    ("동작 줄이기", "—", "—", "—", "펼침 · 오름 → 투명도 150ms, 그림자 · 높이 바뀜은 즉시(옮겨 가는 그림자 없음)"),
]
MS_REVIEW = [
    ("사용성", "누르는 크기", "알약 · 아이콘 단추 · ⋮ · 보내기 38px 이상, 장 줄 56px, 메뉴 줄 38px, 블록 전체가 누르는 자리", "스크립트 측정"),
    ("사용성", "글 크기 · 대비", "본문 11px 이상 · 보조 9px 이상 · 제목 15px. h1 위 #b4b4b4 7.9:1 · 3단 #9a9aa3 5.9:1(h2 위 5.3:1 · h0 6.4:1) · 밝게 #6b6b6b 4.7:1", "WCAG AA"),
    ("사용성", "흐름 · 위험 단추", "앱 그대로. 삭제는 메뉴 맨 아래 · 창 오른쪽 아래. 끌기 = 길게 누른 뒤 끌기(앱 그대로)", ""),
    ("사용성", "동작 줄이기", "시트 · 메뉴 · 창 · 알림 = 투명도 150ms, 그림자 · 1px 이동 · 띠 = 즉시", "body.rm · prefers-reduced-motion"),
    ("난잡함", "본문 그림자 판 수", "주의 — 장 편집기 한 화면에 h1 판 7–9장(블록 판 + 위 막대 + 입력 묶음). 판 사이 8px 바닥이 보여 갈리긴 하나, 앱의 「대사 = 말풍선 없는 맨 글」 결정과 부딪힘", "⑧ 비교 판 · 정해 주실 것"),
    ("난잡함", "장식 종류(폰 하나)", "2–3: 2단 머리 · 육각 알약 · (창) 붓질 띠 — 높이(그림자)는 장식이 아니라 문법으로 셈", "본문 장식 0(그림자 판만)"),
    ("난잡함", "강조색 자리(폰 하나)", "금 0(편집기) · 남청 1–3(링크 = 앱 글자색) · 보라 1–3(고른 종류 · 화자 고리 · 보내기)", "펼친 화면: 금 6(장 번호 5 · 즐겨찾기 수) · 남청 2(지금 자리)"),
]


# ═════════════════════ 추리 보드 ═════════════════════
def _pill_label(x, y, lab, cls=""):
    w = max(22, int(len(lab) * 10 + 12))
    return (f'<g class="lbw{(" " + cls) if cls else ""}"><rect x="{x - w / 2:.1f}" y="{y - 8}" width="{w}" height="15" rx="7.5"/>'
            f'<text class="lb" x="{x}" y="{y + 3}" text-anchor="middle">{lab}</text></g>')


def links_svg(segs, pending=None, w=300, h=546, part="lines"):
    """part="lines": 점선 · 끝 원(노드 아래). part="labels": 선 이름표(노드 위 — 노드 사이 틈이 좁아 가려지지 않게)."""
    out = []
    for (x1, y1, x2, y2, lab) in segs:
        if part == "lines":
            d = f"M{x1} {y1}" + (f"H{x2}" if y1 == y2 else (f"V{y2}" if x1 == x2 else f"H{(x1 + x2) // 2}V{y2}H{x2}"))
            out.append(f'<path d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.8"/><circle cx="{x2}" cy="{y2}" r="2.8"/>')
        elif lab:
            out.append(_pill_label((x1 + x2) / 2, (y1 + y2) / 2, lab))
    if pending:
        x1, y1, x2, y2 = pending
        if part == "lines":
            out.append(f'<g class="new"><path d="M{x1} {y1}H{x2}"/><circle cx="{x1}" cy="{y1}" r="2.8"/><circle cx="{x2}" cy="{y2}" r="2.8"/></g>')
        else:
            out.append('<g class="new">' + _pill_label((x1 + x2) / 2, y1, "원인") + '</g>')
    z = ' style="z-index:1"' if part == "labels" else ""
    return f'<svg class="vf-2-ln {part}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true"{z}>{"".join(out)}</svg>'


def links(segs, pending=None, cards=""):
    return links_svg(segs, pending) + cards + links_svg(segs, pending, part="labels")


def note(cid, x, y, w, h, kind, text, foot="", seed=1, cls=""):
    tc = torn_clip(14, 1.8, seed, "all")
    return (f'<div class="vf-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{kind}" data-t="{text.split(" — ")[0]}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="vf-2-n" style="clip-path:{tc}"><span class="k">{kind}</span>{text}'
            f'{f"<span class=ft>{foot}</span>" if foot else ""}</div><span class="sel"></span></div>')


def photo(cid, x, y, w, kind, name, role, cls=""):
    h = int(w * .75) + 8 + 18
    return (f'<div class="vf-2-c{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{role}" data-t="{name}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="vf-2-p">{art(kind, w - 8, int(w * .75))}<span class="cp">{name}<i>{role}</i></span></div><span class="sel"></span></div>')


def cards_html(on=None, miss=None, drag=None):
    out = []
    for c in B.CARDS:
        cls = " ".join(x for x, ok in (("on", c[0] == on), ("miss", c[0] == miss), ("drag", c[0] == drag)) if ok)
        if c[1] == "note":
            cid, _, x, y, w, h, k, t, _new, foot = c
            out.append(note(cid, x, y, w, h, k, t, foot, seed=int(cid[1]) + 2, cls=cls))
        else:
            cid, _, x, y, w, kind, name, role = c
            if c[0] == miss:
                name, role = "없는 문서", "삭제된 문서"
            out.append(photo(cid, x, y, w, kind, name, role, cls=cls))
    return "".join(out)


def canvas(pending=None, on=None, miss=None, stale=False, drag=None):
    st = fbtn(pill("없는 문서 1 · 정리", cls="sm"), cls="vf-2-stale") if stale else ""
    return ('<div class="vf-2-cv">' + links(list(B.SEGS), pending, cards_html(on, miss, drag))
            + fbtn(pill("맞추기", icon="vf2_fit", cls="sm"), cls="vf-2-fit") + st + '</div>')


def board_top(list_on=False, style="", flat=False):
    return tbar("추리 보드", lead="menu", save="저장됨", right=(("nodes" if list_on else "list"),), style=style, flat=flat)


def acts(title="실버리움", sub="용어", memo=False, off=(), hidden=False):
    cells = [("편집" if memo else "열기", "pen" if memo else "vf2_open", "", "open"), ("연결", "vf2_link", "pr", "link"),
             ("각주 달기", "vf2_sup", "", "fn"), ("분기 추가", "vf2_branch", "", "br"), ("삭제", "vf2_trash", "", "del")]
    c = "".join(f'<span class="vf-2-ac{(" " + k) if k else ""}{" off" if a in off else ""}" data-b="{a}">{ic(i, 16, 1.5)}<span>{n}</span></span>' for n, i, k, a in cells)
    return (f'<div class="v4-pn vf-2-acts"{" hidden" if hidden else ""}><div class="hd"><span class="tt">{title}</span><i>{sub}</i></div>'
            f'<div class="rw">{c}</div></div>')


def rel_sheet(a="실버리움", b="리안", hidden=False):
    chips = "".join(pill(s, cls="sm", attrs=f'data-rel="{s}"') for s in ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"])
    return (f'<div class="v4-pn v4-sheet vf-2-sheet vf-2-rels"{" hidden" if hidden else ""}><span class="hdl"></span>' + sheet_head("추리 보드", "관계 연결")
            + f'<div class="vf-2-pair">{a}<i>→</i>{b}</div>'
            + f'<div class="vf-2-q">{a}에게 {b}은…\n위키 문서의 「관계」에도 같이 저장돼요.</div>'
            + '<div class="v4-in" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="ph0" data-v>예: 스승</span></div>'
            + f'<div class="vf-2-chips">{chips}</div>'
            + f'<div class="vf-2-ft"><span class="vf-2-tb" data-b="bare">이름 없이 연결</span>{pill("저장", "pr", attrs="data-b=save")}</div></div>')


def board_live():
    body = wrap(board_top() + canvas(pending=B.PENDING)
                + fbtn(pill("노드 추가", "pr", icon="plus"), cls="vf-2-fab vf-2-addb")
                + acts(hidden=True)
                + vtoast("「실버리움」과 연결할 노드를 누르세요", action="취소", cls="vf-2-hint", hidden=True)
                + '<div class="v4-dim vf-2-dimin" hidden></div>' + rel_sheet(hidden=True))
    return fig(body, cls="vf-2-blive",
               label="① 기본 — 판 h0 · 노드 h1 · 고른 노드 h2 · 연결 · 관계 연결 (눌러 보기)",
               sub="판은 바탕 그대로(h0 — 앱도 판 = background, NodesScreen.kt 495). 그 위 단서판 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)이 h1 그림자로 놓인다 — 이 구역에만. 선 이름표 = 앱처럼 link 글 + 알약(평평). "
                   "노드를 누르면 1px 내려앉았다가(100ms) 고르면 h2로 떠오름(vf.rise 300ms — 그림자가 자라며 2px 위로) + 앱 보라 2px 테. 아래 막대 h2(열기 · 연결(주) · 각주 달기 · 분기 추가 · 삭제, 칸 46px · 칸은 오목하게 — 상자 속 상자 없음). "
                   "「실버리움」 → 「연결」 → 위 괘선 사이 안내 h2(마름모만 보라 = 앱 보라 테 자리) → 「리안」 → 점선 0.45초 → 「관계 연결」 시트 h2. 칩 → 이름 칸(포커스 보라) → 「저장」 · 「이름 없이 연결」. 메모를 고르면 첫 칸 「편집」.")


def board_menu():
    body = wrap(board_top() + canvas(on="c4") + acts("자물쇠는 처음부터 잠겨 있었다.", "메모", memo=True))
    return fig(body, label="② 메뉴 자리 — 고른 노드(메모) h2 + 아래 막대 h2",
               sub="앱 추리 보드에는 드롭다운 메뉴가 없다(조사 노트 보드에만 ⋮ 「이름 변경」, NodesScreen.kt 441–450). 노드의 할 일 메뉴는 아래 막대(SelectionBar 739–757 — 앱도 그림자 2dp로 떠 있음). "
                   "메모를 고르면 첫 칸이 「편집」(NodesScreen.kt 421), 고른 노드 = h2 + 보라 2px 테, 「노드 추가」는 막대에 자리를 내준다(앱 그대로). "
                   "막대 머리 명조 13px + 종류 9.5px, 칸 46px(56dp) 오목한 면 #12131b · 주 칸 「연결」 = 아이보리. 이 화면의 h2 = 고른 노드 · 막대 · 「맞추기」 셋.")


def add_sheet(hidden=False):
    rows_ = (r_("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 7)", icon="vf2_file", cls="vf-2-tap", attrs='data-s="docs"', two=True, h1=False)
             + r_("메모", "자유롭게 적는 글 상자", icon="vf2_note", cls="vf-2-tap", h1=False)
             + r_("분기", "이야기가 갈라지는 자리", icon="vf2_branch", cls="vf-2-tap", h1=False))
    return (f'<div class="v4-pn v4-sheet vf-2-sheet vf-2-adds"{" hidden" if hidden else ""}><span class="hdl"></span>{sheet_head("추리 보드", "노드 추가")}'
            f'<div class="vf-2-flat" style="margin-top:8px">{rows_}</div></div>')


def pick_sheet(hidden=True):
    def pr(t, s, icon, on=False):
        ck = f'<span class="vf-2-ck{" on" if on else ""}">{ic("vf2_check", 13, 2.2) if on else ""}</span>'
        return (f'<div class="vf-2-r vf-2-tap{" on" if on else ""}" data-ck>{ck}<span class="ico">{ic(icon, 17, 1.5)}</span>'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span></div>')
    lst = ('<div class="vf-2-gl">원고</div><div class="vf-2-flat">' + pr("2장 · 연회 다음 날", "장", "vf2_hist") + '</div>'
           + '<div class="vf-2-gl">인물</div><div class="vf-2-flat">' + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person") + pr("왕비 엘리너", "연회를 연 왕비.", "person") + '</div>'
           + '<div class="vf-2-gl">장소</div><div class="vf-2-flat">' + pr("동쪽 회랑", "식기장으로 이어지는 복도.", "place") + '</div>')
    return ('<div class="v4-pn v4-sheet vf-2-sheet vf-2-picks" style="top:96px"' + (" hidden" if hidden else "") + '>'
            '<span class="hdl"></span><div style="display:flex;align-items:center"><div style="flex:1">' + sheet_head("추리 보드", "문서 노드") + '</div>'
            + '<span class="vf-2-tb" data-all>전체 선택</span></div>'
            + f'<div class="v4-in vf-2-find" style="margin-top:8px">{ic("search", 15, 1.5)}<span class="ph0">문서 이름 검색</span></div>'
            + f'<div>{lst}</div>'
            + '<div style="position:absolute;left:10px;right:16px;bottom:14px;display:flex;align-items:center;gap:8px">'
            + '<span class="vf-2-tb" data-b="x">취소</span><span style="flex:1"></span>' + pill('<span data-addl>추가</span>', "pr", attrs="data-b=add") + '</div></div>')


def board_sheet():
    body = wrap(board_top() + canvas() + fbtn(pill("노드 추가", "pr", icon="plus")) + '<div class="v4-dim vf-2-dimmv"></div>'
                + add_sheet().replace('vf-2-adds"', 'vf-2-adds vf-2-upmv"', 1) + pick_sheet())
    return fig(body, cls="mv vf-2-bsheet",
               label="③ 시트 — 노드 추가 → 문서 노드 고르기 h2 (체크 눌러 보기)",
               sub="「노드 추가」 시트 h2(2단 머리 · 줄 셋, 글은 앱 그대로 Dialogs.kt 199–220) → 「문서 노드」를 누르면 큰 시트로: 「전체 선택 ↔ 선택 해제」 · 「문서 이름 검색」 · 묶음 이름 · 줄 46px — 체크 상자 맨 앞(앱 보라) → 분류 아이콘 → 제목 · 설명(mindmap Dialogs.kt 252–318). "
                   "시트 안 줄은 괘선만(판 없음). 아래 「취소」 왼쪽 · 「N개 추가」 오른쪽, 0개면 「추가」 끔. 오름 vf.sheet 450ms. " + replay())


def board_confirm():
    d = dlg("「식기장」 노드를 제거할까요?", "추리 보드에서만 제거돼요. 문서와 위키 관계는 그대로 남고, 다시 추가하면 관계 선도 돌아와요.", ok="제거", cls="vf-2-dlgmv")
    body = wrap(board_top() + canvas(on="c3") + '<div class="v4-dim vf-2-dimmv"></div>' + d)
    return fig(body, cls="mv", label="④ 확인 창 — 「삭제」 → 문서 노드 제거 h2",
               sub="문서 노드는 「제거」, 메모 · 분기는 「이 메모를 삭제할까요?」 + 「삭제」, 지워진 문서는 「삭제」(앱 NodesScreen.kt 617–639 — 글 그대로). "
                   "창 h2(h1에서 자라며 300ms) · 제목 남청 붓질 띠(150 늦게 450ms) · 글 11px · 취소 / 제거(붉은 글, 오른쪽 아래). 덮개 검정 .32(흐림 없이). " + replay())


def board_empty():
    em = empty_("빈 추리 보드예요", "문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요. 빈 곳을 길게 누르면 메모를 붙일 수 있어요.",
                action=pill("문서로 시작", "pr"))
    body = wrap(board_top() + f'<div class="vf-2-cv"><div style="position:absolute;left:0;right:0;top:130px">{em}</div></div>'
                + fbtn(pill("노드 추가", "pr", icon="plus")))
    return fig(body, label="⑤ 빈 상태 — 문서는 있고 노드는 없음",
               sub="앱 EmptyHint(NodesScreen.kt 689–716): 제목 「빈 추리 보드예요」 + 글 + 「문서로 시작」 — 판(h0) 위 글에 판을 깔지 않는다. 문서가 없으면 「위키로 가기」, 읽기 전용이면 글만. "
                   "점선 · 쪽지 없음. 「문서로 시작」 = 주 알약(평평 — 떠 있는 단추가 아님), 「노드 추가」만 h2.")


def board_light():
    body = wrap(board_top() + canvas(miss="c3", stale=True, drag="c5") + fbtn(pill("노드 추가", "pr", icon="plus")))
    return fig(body, dark=False, label="⑥ 밝게 — 끄는 노드 h2 · 없는 문서 1 · 정리",
               sub="판 = 아이보리 바탕 그대로(h0), 쪽지 · 사진 종이 #FCFCFC + h1 그림자(.08/.06). 「리안」을 끄는 중 = h2로 떠올라(vf.lift 150ms, 1.03배 · 그림자 .14) 손가락을 따라감 — 놓으면 h1로 가라앉음(vf.sink 200ms). "
                   "지워진 문서 노드 = 「없는 문서 · 삭제된 문서」(MapLogic.kt 151–154): 판에서 내려와 h0(그림자 없음) · 55% · 점선 테. 위 왼쪽 「없는 문서 1 · 정리」 · 오른쪽 「맞추기」(앱 NodesScreen.kt 524 · 535) = 떠 있는 단추. 주 단추는 밝게에서 먹 알약.")


def board_wide():
    side = ('<div class="vf-2-side vf-2-h1">' + sheet_head("용어 · 위키 문서", "실버리움")
            + '<div class="acol">' + pill("열기", icon="vf2_open", cls="wd") + pill("연결", "pr", icon="vf2_link", cls="wd") + pill("각주 달기", icon="vf2_sup", cls="wd")
            + pill("분기 추가", icon="vf2_branch", cls="wd") + pill("삭제", icon="vf2_trash", cls="wd") + '</div>'
            + '<div class="vf-2-gl">연결 <b>1</b></div>'
            + f'<div class="vf-2-edge"><span class="a">→</span><span class="t">리안</span><span class="l">원인</span><span class="e" aria-label="관계 이름 수정">{ic("vf2_edit", 15, 1.5)}</span></div></div>')
    body = wrap(panel("추리 보드") + board_top(style="top:0;left:213px", flat=True)
                + '<div class="vf-2-cv" style="top:50px;left:213px;right:229px">'
                + '<div style="position:absolute;left:14px;top:30px;transform:scale(.78);transform-origin:0 0">'
                + links(list(B.SEGS) + [(142, 408, 166, 408, "원인")], None, cards_html(on="c6")) + '</div>'
                + fbtn(pill("맞추기", icon="vf2_fit", cls="sm"), cls="vf-2-fit") + fbtn(pill("노드 추가", "pr", icon="plus")) + '</div>'
                + side)
    return wfig(body, h=520, w=750, label="⑦ 펼친 화면 — 패널 h1 + 판 h0 + 오른쪽 칸 h1 · 980dp",
                sub="이 그림은 폭 980dp: 오른쪽 칸은 판 자리가 700dp 이상일 때만 생기고(NodesScreen.kt 115 WidePane · 432), 넓은 창엔 패널 280dp가 늘 붙으므로(Root.kt 287 · 377) 840dp에서는 칸 없이 아래 막대(②와 같음)다. 오른쪽 칸 폭 300dp(NodesScreen.kt 561). "
                    "오른쪽 칸 = 고정된 기둥이라 h1(떠 있지 않음): 2단 머리(「용어 · 위키 문서」 / 「실버리움」) · 할 일 다섯(알약 38px, 주 = 아이보리) · 「연결 1」(가는 금 숫자) + 줄 「→ 리안 원인 ✎」(관계 이름 = 앱 link, SidePane 844–857). "
                    "패널 지금 자리 「추리 보드」 = 남청 면 + 3dp 띠 + 굵게(앱 색 바꿈). 고른 노드 h2 + 보라 테.")


def board_spec():
    def mini(cls, label, style=""):
        return (f'<span class="cell"><span style="position:relative;display:block;width:62px;height:58px">'
                f'<span class="vf-2-c {cls}" style="left:5px;top:6px;width:52px;height:46px;{style}"><span class="vf-2-n" style="padding:6px;font-size:9px;clip-path:{torn_clip(8, 1.5, 3, "all")}">메모</span><span class="sel"></span></span>'
                f'</span><span class="vf-2-cap">{label}</span></span>')
    nodes = (mini("", "h1 기본") + mini("", "눌림", "filter:drop-shadow(0 0 0 transparent) drop-shadow(0 1px 1px rgba(0,0,0,.3));transform:translateY(1px)")
             + mini("on", "고름 h2 · 보라") + mini("drag", "끌기 h2"))
    cell = lambda cls, n, i, cap: f'<span class="cell" style="width:52px"><span class="vf-2-ac {cls}" style="width:52px;flex:none">{ic(i, 16, 1.5)}<span>{n}</span></span><span class="vf-2-cap">{cap}</span></span>'
    cells = cell("", "열기", "vf2_open", "기본") + cell("prs", "열기", "vf2_open", "눌림") + cell("pr", "연결", "vf2_link", "주") + cell("off", "연결", "vf2_link", "끔")
    cks = ('<span class="cell"><span class="vf-2-ck"></span><span class="vf-2-cap">끔</span></span>'
           f'<span class="cell"><span class="vf-2-ck on">{ic("vf2_check", 13, 2.2)}</span><span class="vf-2-cap">켬 · 보라</span></span>')
    acts_bar = ('<div style="position:relative;height:96px">' + acts().replace('class="v4-pn vf-2-acts"', 'class="v4-pn vf-2-acts" style="position:absolute;left:0;right:0;bottom:4px"', 1) + '</div>')
    inner = ('<div class="sl">노드 — 기본 · 눌림 · 고름 · 끌기(판 = h0)</div><div class="sr">' + nodes + '</div>'
             + '<div class="sl">없는 문서 = h0(판에서 내려옴) · 55% · 점선</div><div class="sr">' + mini("miss", "없는 문서") + '</div>'
             + '<div class="sl">아래 막대 h2 — 칸 46px(56dp) 오목 · 글 9.5px(12sp)</div>' + acts_bar
             + '<div class="sl">칸 상태</div><div class="sr">' + cells + '</div>'
             + '<div class="sl">체크 상자 18px(줄 46px 전체가 누르는 자리) · 관계 칩 36px</div><div class="sr">' + cks + pill("스승", cls="sm") + pill("원인", cls="sm on") + '</div>'
             + '<div class="sl">불러오는 중 — 앱 그대로 원형 진행(판 가운데)</div><span class="vf-2-load"><i></i>불러오는 중</span>')
    return spec(inner, "⑧ 추리 보드 부품 상태 — 높이 · 기본 · 눌림 · 고름 · 끌기 · 끔 · 불러오는 중",
                "노드 그림자는 찢긴 종이를 따라가야 해서 drop-shadow(감싼 칸). 고름 300ms 떠오름 · 놓음 200ms 가라앉음. 판에는 늘 도는 움직임 없음.")


BD_REF = [
    ("판 · 노드 · 선", "판 = h0(바탕 그대로) · 찢긴 종이 / 흰 테 사진 = h1 · 양 끝 원 점선 · 선 이름표 = link 글 알약(평평)", "단서판(3절 한 화면 부품 — 보드만)", "판 = background · 노드 종류 · 끌기 · 확대 · 이름표 link 색(NodesScreen.kt 495 · MapCanvas.kt 531–541)"),
    ("고른 · 끄는 노드", "h2 + 앱 보라 2px 테(고름) · h2 + 1.03배(끌기)", "—(변형 정의)", "고름 보라 2dp 테(MapCanvas.kt 461)"),
    ("아래 막대", "h2 · 칸 다섯 46px 오목 · 주 「연결」 = 아이보리", "짙은 판 — 3 · 아이보리 주 단추 — 5", "열기(메모는 편집) · 연결 · 각주 달기 · 분기 추가 · 삭제, 떠 있음(그림자 2dp)(NodesScreen.kt 421–426 · 739–757)"),
    ("연결 안내", "괘선 사이 알림 h2, 마름모 보라 + 취소", "괘선 사이 알림 — 4", "글 · 취소(NodesScreen.kt 721–736). 앱은 보라 1dp 테 상자"),
    ("관계 연결 · 노드 추가 · 문서 노드", "시트 h2 · 2단 머리 · 줄은 괘선 · 칩 · 체크 = 보라", "2단 머리 — 5 · 육각 알약 — 5", "글 · 칩 여덟 · 순서 · 체크 맨 앞 · 전체 선택(Dialogs.kt 112–207 · 252–318)"),
    ("확인 창", "h2 · 붓질 띠 제목 · 취소 / 제거 · 삭제", "붓질 띠 — 5", "제목 · 글 · 단추 글(NodesScreen.kt 607–645)"),
    ("빈 상태", "h0 위 명조 제목 + 글 + 「문서로 시작」", "빈 화면 = 명조 한 줄 + 안내 — 1", "EmptyHint 네 갈래(NodesScreen.kt 683–716)"),
    ("떠 있는 단추", "「노드 추가」 · 「맞추기」 · 「없는 문서 1 · 정리」 = h2", "육각 알약 — 5", "자리 · 글(NodesScreen.kt 524 · 535)"),
    ("펼친 화면", "오른쪽 칸 = h1 기둥 · 알약 다섯 · 「연결 1」 숫자 · 패널 h1", "2단 머리 — 5 · 큰 가는 숫자 — 7", "오른쪽 칸 구성 · 폭 300dp · 700dp 조건(NodesScreen.kt 115 · 561 · 840–866)"),
]
BD_SPEC = [
    ("판", "h0", "—", "바탕 그대로(#16171f / #F4F1EA)", "늘 도는 움직임 없음"),
    ("노드", "h1 → h2", "150~160dp · 글 14sp · 종류 11sp", "종이 #F4F1EA(밝게 #FCFCFC) · drop-shadow(0 1 0 50%)(0 2 3 35%)", "눌림 100ms 1dp 아래 · 고름 vf.rise 300ms 강조 감속(그림자 h2 + 위로 2dp) + 보라 테 2dp 120ms · 놓음 vf.sink 200ms 강조 가속"),
    ("끄는 노드", "h2", "1.03배", "drop-shadow(0 8 12 55%)(0 2 3 40%)", "vf.lift 150ms로 떠오름 → 놓으면 200ms 가라앉음"),
    ("선 · 이름표", "h0", "점선 1.4dp(2 / 3) · 끝 원 3.5dp · 이름표 19dp 높이 · 글 12sp", "선 rgba(238,238,238,.5) · 이름표 h1 면 + hairline · 글 link", "새 선 그어짐 450ms 표준(앱 은 줄 900ms 그대로)"),
    ("아래 막대", "h2", "칸 56dp(46px) · 글 12sp · 아이콘 20dp · 모서리 0", "h2 면 · 칸 오목 #12131b / #ebe7de · 주 칸 아이보리", "눌림 면 +6% · 끔 38%"),
    ("시트 · 확인 창 · 알림", "h2", "원고와 같음 · 체크 22dp", "체크 보라 #C4B8F4 / #4B3AA6", "450/300 · 300/150 · 300ms"),
    ("떠 있는 단추", "h2", "맞추기 · 정리 46dp · 노드 추가 52dp", "감싼 칸 drop-shadow h2", "눌림 100ms h2 → h1"),
    ("동작 줄이기", "—", "—", "—", "고름 · 끌기 · 놓음 = 즉시(그림자 옮김 없음), 시트 · 창 = 투명도 150ms, 선 그어짐 즉시"),
]
BD_REVIEW = [
    ("사용성", "누르는 크기", "막대 칸 46px · 알약 36~42px · 아이콘 38px · 체크 줄 46px(상자 18px는 줄 전체가 자리)", "스크립트 측정"),
    ("사용성", "흐름", "앱 그대로(관계 연결 = 시트 · 메모 「편집」 · 문서 고르기 검색 칸 · 체크 맨 앞). 위험 단추 = 막대 맨 오른쪽 · 창 오른쪽 아래", ""),
    ("사용성", "대비", "남흑 위 선 이름표 link #8FB2F2 on h1 7.6:1 · 막대 글 h2 위 12.8:1 · 종이 위 #202020 14.4:1", ""),
    ("난잡함", "그림자 판 수", "노드 6(h1) + 위 막대 + 떠 있는 단추 1–3. 고르면 h2가 셋(노드 · 막대 · 맞추기) — 넷을 넘지 않음", "판(h0)에는 그림자 없음"),
    ("난잡함", "장식 종류", "보드 3: 단서판 노드 · 점선 · 육각 알약(창 열리면 + 붓질 띠)", "단서판 부품은 이 구역에만"),
    ("난잡함", "강조색 자리", "금 0(펼침 1) · 남청 4–5(선 이름표 = 앱 link 글자색) · 보라 0–2(고른 노드 · 안내 마름모 · 체크)", ""),
]


# ═════════════════════ 위키 ═════════════════════
PAGES, CATS, CAT_NAME, CAT_IC, INFO = W.PAGES, W.CATS, W.CAT_NAME, W.CAT_IC, W.INFO


def wportrait(kind, px):
    return f'<span class="vf-2-pt">{art(kind, px, px)}</span>'


def wbadge(cat, px=25, isz=14):
    return f'<span class="vf-2-bdg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.5)}</span>'


def fav(sz=12):
    return f'<span class="vf-2-fav">{ic("vf2_starf", sz, 1.2)}</span>'


def wcard(p, cls=""):
    title, cat, pic, fv, desc, aff = p
    lead = wportrait(pic, 23) if pic else wbadge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="vf-2-card vf-2-h1 vf-2-tap{(" " + cls) if cls else ""}" data-k="{cat}"><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav(11) if fv else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def wchips(sel=None, zero=False):
    n = {c: (0 if zero else sum(1 for p in PAGES if p[1] == c)) for c, _ in CATS}
    out = [pill(f"전체 {0 if zero else len(PAGES)}", cls="sm wc" + (" sel" if sel is None else ""), attrs='data-c="all"')]
    for c, name in CATS:
        out.append(pill(f"{name} {n[c]}", icon=CAT_IC[c], cls="sm wc" + (" sel" if sel == c else ""), attrs=f'data-c="{c}"'))
    return '<div class="vf-2-chipr">' + "".join(out) + "</div>"


def wiki_list_body(sel=None):
    cards = "".join(wcard(p) for p in PAGES if sel is None or p[1] == sel)
    label = f"새 {CAT_NAME[sel]} 문서" if sel else "새 문서"
    return wrap(tbar("위키", lead="menu", save="저장됨")
                + '<div class="vf-2-pg2">' + f'<div class="v4-in vf-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
                + wchips(sel) + f'<div class="vf-2-grid">{cards}<div class="vf-2-wempty" hidden></div></div></div>'
                + fbtn(pill(f'<b class="vf-2-fbl" style="font-weight:400">{label}</b>', "pr", icon="plus")))


def wiki_list():
    return fig(wiki_list_body(), cls="vf-2-wlist",
               label="① 기본 — 위키 목록 · 카드 h1 · 분류 칩 (눌러 보기)",
               sub="찾기 칸 「이름 · 본문 검색」(오목한 면 + 3:1 테) → 분류 칩 줄(육각 알약 36px, 가로 넘김 · 「인물 4」 글 그대로) → 카드 두 칸 격자 = h1 판(테 없음, 사이 8px 바닥) → 「새 문서」 떠 있는 단추 h2. 순서 · 글 앱 그대로(WikiListScreen.kt 104–161). "
                   "칩을 누르면 그 분류만 남고 단추가 「새 인물 문서」로, 고른 칩을 다시 누르면 전체. 칩 테 = 앱 무채 #8c8c8c, 고른 칩만 h1로 떠오름(면 + 윗선 · 글 진하게). 카드를 누르면 1px 내려앉음. 「국가 0」 → 빈 상태. ★ = 앱 금.")


def doc_top(save="저장됨", locked=True, hook=False, style="", flat=False):
    more = ("v4_more", "", 'data-w="menu"') if hook else "v4_more"
    return tbar("에드먼드 그레이", small="위키 · 인물", lead="back", save=save,
                right=(("vf2_starf", "gd"), ("lock" if locked else "unlock"), more), style=style, flat=flat)


def whead():
    return ('<div class="vf-2-head">' + wportrait("butler", 55)
            + '<div class="col"><h3>에드먼드 그레이' + fav(14) + '</h3>'
            + '<div class="vf-2-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="vf-2-aff">{ic("shield", 14, 1.5)}소속 <span class="vf-2-lk" style="font-weight:600">궁전 시종단</span></div>'
            + '<div class="vf-2-tags"><span class="vf-2-tag">#집사</span><span class="vf-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = (f'<div class="vf-2-ibh"><span class="bx">{ic("person", 15, 1.5)}</span>'
             '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r{" lkr" if lk else ""}"><i>{k}</i>'
                + (f'<span class="vf-2-lk" style="font-weight:600">{v}</span>' if lk else v) + '</div>' for k, v, lk in rows)
    return f'<div class="vf-2-ib vf-2-h1">{h}{r}</div>'


def section(no, title):
    return (f'<div class="vf-2-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fo">{ic("vf2_fold", 16, 1.5)}</span></div>')


P1 = ('서른 해째 <span class="vf-2-lk">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="vf-2-fn">[1]</span>')


def doc_body_html():
    return ('<div class="vf-2-dc">' + whead() + infobox() + section(1, "개요") + f'<p class="vf-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="vf-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')


def wmenu():
    return ('<div class="v4-pn vf-2-menu vf-2-wm" style="right:6px;top:70px;width:184px" hidden>'
            + mi("추리 보드에서 보기", "nodes") + mi("프로필 변경", "vf2_acct") + mi("분류 변경", "vf2_cat", attrs='data-w="cat"')
            + mi("보관", "vf2_box") + "<hr>" + mi("삭제", "vf2_trash", "dg") + '</div>')


def cat_dialog():
    rows = "".join(f'<div class="vf-2-rd" data-rc="{c}"><span class="vf-2-ra{" on" if c == "person" else ""}"></span>{ic(CAT_IC[c], 17, 1.5)}<span>{n}</span></div>'
                   for c, n in CATS)
    return (f'<div class="v4-pn v4-dlg vf-2-dlg vf-2-catd" hidden>{band("분류 변경", sm=True)}<div style="padding-top:8px">{rows}</div>'
            f'<div class="v4-acts" style="margin-top:8px"><span class="vf-2-tb" data-w="close">닫기</span></div></div>')


def doc_view():
    b = wrap(doc_top(hook=True) + doc_body_html() + wmenu() + '<div class="v4-dim vf-2-dimin" hidden></div>' + cat_dialog())
    return fig(b, cls="vf-2-wdoc",
               label="② 메뉴 — 인물 문서 ⋮ h2 → 분류 변경 라디오 창 h2 (눌러 보기)",
               sub="문서 본문 = h0 위 글(판 없음) — 머리(초상 55px · 제목 21px · ★ · 한 줄 설명 · 소속 38px · #태그) → 인포박스만 h1 판(위 2dp 금 선 = 앱 markLine, 판 안 줄은 괘선) → 섹션 · 문단 12px. "
                   "위 막대 h1: ← · 「위키 · 인물」 / 제목 · 저장됨 · ★(앱 금) · 자물쇠 · ⋮. ⋮ → 메뉴 h2(추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 괘선 · 삭제, PageDetailScreen.kt 395–440). "
                   "「분류 변경」 → 라디오 창 h2(고름 = 앱 보라, 줄 41px(52dp), wiki Dialogs.kt 163–188) — 고르면 닫힘.")


def new_doc_sheet():
    slots = "".join(f'<span class="vf-2-ks{" on" if c == "person" else ""}" data-k="{c}">{name}</span>' for c, name in CATS)
    return ('<div class="v4-pn v4-sheet vf-2-sheet vf-2-nds vf-2-upmv">'
            '<span class="hdl"></span>' + sheet_head("위키", "새 문서")
            + f'<div class="vf-2-kc" role="tablist">{slots}</div>'
            + '<div class="v4-in on" style="margin-top:16px"><span class="lb">이름</span><span class="vf-2-cur" style="margin:0 1px 0 0"></span><span class="ph0" data-nm>인물 이름</span></div>'
            + '<div class="v4-in"><span class="lb">한 줄 설명 (선택)</span><span class="ph0" data-sub>예: 견습 항해사</span></div>'
            + f'<div class="vf-2-af" data-af><span class="c"><small data-afl>소속 (선택)</small><span>없음</span></span>{ic("vf2_drop", 18, 1.5)}</div>'
            + '<div class="vf-2-q" data-fnote hidden>비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div>'
            + '<div class="vf-2-btns">' + pill("취소") + pill("만들기", "pr", cls="off") + '</div></div>')


def wiki_sheet():
    b = wrap(wiki_list_body() + '<div class="v4-dim vf-2-dimmv"></div>' + new_doc_sheet())
    return fig(b, cls="mv vf-2-wsheet",
               label="③ 시트 — 「새 문서」 h2 · 종류 칸은 각진 줄 위 고른 칸만 h1 (종류 눌러 보기)",
               sub="FAB → 새 문서 시트 h2(core/ui NewDocSheet.kt 255–330): 2단 머리 「위키 / 새 문서」 → 종류 칸 = vf_s1과 같은 각진 줄(입력칸 면 + 무채 테 1px #8c8c8c) 위에 고른 칸만 h1로 떠오름(앱 KindCapsule도 고른 칸만 surface + outline, 347–387). 칸 36px · 글 10.5px 굵게 · 누르면 150ms. "
                   "→ 이름(포커스 = 앱 보라) · 한 줄 설명 (선택) · 소속 (선택) → 취소 / 만들기(이름이 비면 끔 38%). 분류를 바꾸면 자리 글이 「국가 이름」 등으로, 국가 · 장소 · 용어는 소속 칸이 빠지고 세력은 「속한 국가 (선택)」 + 안내 한 줄(앱 그대로). " + replay())


def wiki_confirm():
    d = dlg("「에드먼드 그레이」를 삭제할까요?",
            "삭제하면 되돌릴 수 없어요. 다른 문서의 관계와 소속에서도 빠져요. 목록에서 치워 두기만 하려면 「보관」을 쓰세요.", cls="vf-2-dlgmv")
    b = wrap(doc_top() + doc_body_html() + '<div class="v4-dim vf-2-dimmv"></div>' + d)
    return fig(b, cls="mv", label="④ 확인 창 — ⋮ 「삭제」 h2",
               sub="앱 글 그대로(PageDetailScreen.kt 723–735): 「보관」을 권하는 글 · 취소 / 삭제(붉은 글, 오른쪽 아래). 창 h2(300ms) · 제목만 남청 붓질 띠(두 줄이면 줄마다, 150 늦게 450ms 그어짐). 덮개 검정 .32(흐림 없이). " + replay())


def wiki_empty():
    em = empty_("아직 위키 문서가 없어요", "오른쪽 아래 + 를 눌러 첫 문서를 만들어 보세요. 인물 · 국가 · 세력 · 장소 · 용어 · 사건으로 나눠 정리할 수 있어요.")
    b = wrap(tbar("위키", lead="menu", save="저장됨")
             + '<div class="vf-2-pg2">' + f'<div class="v4-in vf-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             + wchips(zero=True) + f'<div style="padding-top:34px">{em}</div></div>'
             + fbtn(pill("새 문서", "pr", icon="plus")))
    return fig(b, label="⑤ 빈 상태 — 문서가 없는 위키",
               sub="찾기 칸 · 칩 줄(「전체 0」 …)은 앱처럼 그대로, 격자 자리에 EmptyState(WikiListScreen.kt 152–158): 명조 제목 + 앱 글 한 문단 — h0 위 글, 판 없음, 그림 없음. "
                   "검색 결과가 없으면 「「유리등」에 맞는 문서가 없어요」, 분류만 비면 「아직 국가 문서가 없어요」(①에서 눌러 보기).")


def doc_lower():
    # 앱 순서: 인포박스 → 문단들 → 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(PageDetailScreen 본문 열)
    return ('<div class="vf-2-dc" style="padding-top:0;margin-top:-14px">' + infobox(INFO[2:5])
            + section(2, "연회 다음 날") + '<p class="vf-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p>'
            + '<div class="vf-2-h">각주</div><div class="vf-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="vf-2-h">관계</div>'
            + '<div class="vf-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="vf-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="vf-2-h s">이 문서를 가리키는 관계</div>'
            + '<div class="vf-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="vf-2-h">연루된 사건</div>'
            + '<div class="vf-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '</div>')


def wiki_light():
    return fig(wrap(doc_top() + doc_lower()), dark=False,
               label="⑥ 밝게 — 인포박스 h1 · 아래로 넘긴 본문 h0(문단 → 각주 · 관계 · 연루된 사건)",
               sub="밝게 바탕 #F4F1EA. 인포박스 = h1 #FCFCFC + 위 2dp 금 선 #A08F7C(앱). 아래로 넘긴 자리 — 인포박스 끝 → 마지막 문단 「2. 연회 다음 날」 → 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 PageParts.kt 445 · 513 · 540 · EventParts.kt 104)은 h0 위 글 + 괘선, 줄 38px — 누르면 그 문서. "
                   "각주 번호 · 관계 이름 = 앱 링크 #3A4A8C, 사건 때 = 앱 금 글씨 #76685A 굵게(4.8:1).")


def wiki_wide():
    rows = ('<div class="vf-2-h">관계</div>'
            '<div class="vf-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="vf-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="vf-2-h">연루된 사건</div>'
            '<div class="vf-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="vf-2-wl">' + whead() + section(1, "개요") + f'<p class="vf-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<div class="vf-2-h">각주</div><div class="vf-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="vf-2-wr">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    top = doc_top(style="top:0;left:213px", flat=True)
    return wfig(wrap(panel("위키", cur_doc="에드먼드 그레이", scroll=200) + top + left + right), h=570, w=700,
                label="⑦ 펼친 화면 — 패널 h1 + 문서 두 칸(본문 h0 · 인포박스 h1) · 920dp",
                sub="이 그림은 폭 920dp: 패널 280dp가 늘 보이므로 문서 칸이 600dp를 넘어야 앱이 두 칸으로 나눈다(PageDetailScreen.kt 123 TwoPaneMin · 796, Root.kt 287 · 377 — 840dp에서는 한 칸). "
                    "왼쪽 머리 · 본문 · 각주는 h0 위 글, 오른쪽(min(40%, 320dp)) 인포박스만 h1 — 여기서만 머리가 붙는다(탐정 테마 infoboxHeader = surface라 markContainer 면 #262319 + 금 분류 글 「인물」 + 금 테 배지, PageParts.kt 236–266), 관계 · 연루된 사건은 h0. "
                    "패널 h1(장 목록은 위로 넘긴 상태): 「위키」와 최근 위키 문서의 지금 문서 「에드먼드 그레이」 = 남청 면 + 3dp 띠 + 굵게(앱 색 바꿈).")


def wiki_spec():
    chips = (f'<span class="cell">{pill("인물 4", icon="person", cls="sm wc")}<span class="vf-2-cap">기본 h0</span></span>'
             f'<span class="cell">{pill("인물 4", icon="person", cls="sm wc prs")}<span class="vf-2-cap">눌림</span></span>'
             f'<span class="cell">{pill("인물 4", icon="person", cls="sm wc sel")}<span class="vf-2-cap">고름 · h1</span></span>')
    cards = (f'<span class="cell" style="width:128px">{wcard(PAGES[2])}<span class="vf-2-cap">카드 h1</span></span>'
             f'<span class="cell" style="width:128px">{wcard(PAGES[0], "prs")}<span class="vf-2-cap">눌림 · ★ 앱 금</span></span>')
    finds = (f'<div class="v4-in vf-2-find">{ic("search", 15, 1.5)}<span class="ph0">이름 · 본문 검색</span></div>'
             f'<div class="v4-in vf-2-find on" style="margin-top:8px">{ic("search", 15, 1.5)}<span>실버<span class="vf-2-cur"></span></span></div>'
             '<div class="v4-in err" style="margin-top:13px"><span class="lb">이름</span>— 오류 테(앱 error)</div>')
    kc = ''.join(f'<span class="vf-2-ks{" on" if c == "place" else ""}">{n}</span>' for c, n in CATS)
    noresult = empty_("「유리등」에 맞는 문서가 없어요", "다른 단어로 검색해 보세요. 제목 · 한 줄 설명 · 본문을 함께 검색해요.")
    inner = ('<div class="sl">분류 칩 — 36px(46dp) · 글 11.5px(14sp)</div><div class="sr">' + chips + '</div>'
             + '<div class="sl">카드 — 최소 118px(150dp) · h1 · 모서리 0</div><div class="sr">' + cards + '</div>'
             + '<div class="sl">새 문서 종류 칸 — 각진 줄 + 무채 테 · 고른 칸 h1(36px)</div><div class="vf-2-kc" style="margin-top:0">' + kc + '</div>'
             + '<div class="sl">찾기 · 입력칸 — 기본 / 포커스(보라) / 오류</div>' + finds
             + '<div class="sl">인포박스 h1 — 위 2dp 금 선(앱 markLine #A08F7C)</div>' + infobox(INFO[:2])
             + '<div class="sl">결과 없음(h0)</div><div style="padding:6px 0 2px">' + noresult + '</div>')
    return spec(inner, "⑧ 위키 부품 상태 — 높이 · 기본 · 눌림 · 고름 · 포커스 · 오류 · 비어 있음",
                "불러오는 중: 앱 위키는 불러오기 전 빈 화면(로딩 표시 없음)이라 그리지 않음.")


WK_REF = [
    ("목록 카드", "두 칸 격자 그대로 + h1 판(테 없음) · 눌림 내려앉음", "—(변형 정의) · 짙은 행 — 3", "격자(폭 ÷ 168dp) · 초상 / 분류 배지 · 분류 · 제목 · ★ · 설명 2줄 · 소속(WikiListScreen.kt 110–230)"),
    ("분류 칩", "육각 알약 36px · 무채 테 · 고름 = h1로 떠오름", "육각 알약 — 5", "「전체 N」 + 분류 N · 아이콘 · 다시 누르면 전체 · FAB 글 바뀜(WikiListScreen.kt 101–135)"),
    ("문서 본문", "h0 위 글 · 장식 없음(괘선 · 표 선만)", "—", "위 막대 · 머리 · 인포박스 · 블록 · 각주 · 관계 · 사건 순서(PageParts.kt)"),
    ("인포박스", "h1 판 + 위 2dp 금 선 / 펼침: markContainer 머리 + 금 분류 글", "—(앱 금 그대로)", "markLine · infoboxHeader = surface 갈래(PageParts.kt 236–266)"),
    ("사건 때 · 즐겨찾기", "앱 금 글씨 굵게 · ★ 앱 금", "—", "EventParts.kt 119–123 · PageParts.kt 118–122"),
    ("⋮ 메뉴 · 분류 변경", "메뉴 h2 줄 38px · 라디오 창 h2(보라)", "짙은 판 — 3", "추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(PageDetailScreen.kt 395–440) · 라디오(wiki Dialogs.kt 163–188)"),
    ("새 문서 시트", "h2 · 2단 머리 · 종류 칸 = 각진 줄 + 무채 테 + 고른 칸 h1 · 입력 포커스 보라", "2단 머리 — 5", "KindCapsule 구조 · 이름 · 한 줄 설명 · 소속 · 단추(NewDocSheet.kt 255–387)"),
    ("삭제 확인", "h2 · 붓질 띠 제목 · 취소 / 삭제", "붓질 띠 — 5", "제목 · 글(PageDetailScreen.kt 723–735)"),
    ("빈 상태", "h0 위 명조 제목 + 글", "빈 화면 = 명조 한 줄 + 안내 — 1", "세 갈래 글(WikiListScreen.kt 147–163)"),
    ("펼친 화면", "패널 h1 · 본문 h0 · 오른쪽 인포박스 h1", "지금 항목 남청 — 4", "두 칸 · 600dp 조건 · 오른쪽 폭(PageDetailScreen.kt 123 · 796)"),
]
WK_SPEC = [
    ("카드", "h1", "최소 150dp · 안 여백 12dp · 제목 17sp · 설명 14sp · 소속 12sp · 사이 10dp", "h1 면 · 테 없음", "눌림 100ms 1dp 아래 · 그림자 줄어듦"),
    ("분류 칩", "평평", "46dp · 글 14sp · 아이콘 18dp", "테 1dp #8c8c8c / #7a7a7a · 안 고름 h0 면 · 고름 h1 면 #1d1f2c / #FCFCFC + 윗선", "고름 즉시(앱 그대로)"),
    ("찾기 · 입력칸", "오목", "52dp · 글 14sp · 모서리 0", "면 #141520 / #FFF · 테 #8c8c8c / #7a7a7a(3:1) · 포커스 보라", "—"),
    ("문서 머리 · 본문", "h0", "초상 72dp · 제목 27sp · 설명 15sp · 소속 48dp · 문단 15sp", "★ 앱 금 · 소속 · 링크 남청", "—"),
    ("인포박스", "h1", "줄 40~48dp · 항목 12sp · 값 14sp · 위 금 선 2dp", "h1 면 · 판 안 줄은 hairline · 금 선 #A08F7C", "—"),
    ("새 문서 분류", "트랙 오목 · 고른 칸 h1", "칸 40dp · 글 13sp 굵게", "트랙 #12131b / #ebe7de + 안쪽 그림자 0 1 2 · 고른 칸 h1 + 테 3:1", "고른 칸 떠오름 300ms 강조 감속"),
    ("메뉴 · 창 · 시트", "h2", "원고와 같음 · 라디오 줄 52dp", "라디오 보라", "150 · 300/150 · 450/300ms"),
    ("동작 줄이기", "—", "—", "—", "투명도 150ms 또는 즉시(그림자 바뀜 없음)"),
]
WK_REVIEW = [
    ("사용성", "누르는 크기", "칩 36px · 카드 118px · 메뉴 줄 38px · 라디오 줄 41px · 관계 줄 38px · 아이콘 단추 38px · 종류 칸 36px", "스크립트 측정"),
    ("사용성", "글 · 대비", "h1 위 #b4b4b4 7.9:1 · 금 때 남흑 위 8.3:1 · 밝게 금 4.8:1 · 칩 글 11.5px", ""),
    ("사용성", "흐름", "앱 그대로(칩 · 격자 · 문서 순서 · 메뉴 · 라디오 · 삭제)", ""),
    ("난잡함", "그림자 판 수", "목록: 카드 8장 h1 + 위 막대 + FAB h2 — 격자라 판이 많지만 같은 크기로 줄지어 정돈됨. 문서: 판 둘(위 막대 · 인포박스)", "본문 판 0"),
    ("난잡함", "장식 종류", "목록 2: 2단 머리 · 육각 알약. 문서 2: 2단 머리 · 인포박스 금 선(앱)", ""),
    ("난잡함", "강조색 자리", "금 1–4(★ 카드 2 · 위 막대 ★ · 인포박스 선 · 사건 때) · 남청 0–4(링크 · 관계 이름 = 앱 글자색) · 보라 0–1(포커스 · 라디오)", ""),
]


# ═════════════════════ 눌러 보기 ═════════════════════
JS = r"""<script>(()=>{
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const CK='<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const CK2='<svg class="ic" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const reanim=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const scale=S=>S.getBoundingClientRect().width/S.offsetWidth||1;
/* 원고 ① 종류 · 화자 메뉴 · 문서 연결 시트 */
document.querySelectorAll('.pf.vf-2-mlive .ph').forEach(ph=>{
  const cp=ph.querySelector('.vf-2-cp'), menu=ph.querySelector('.vf-2-spk'), pt=ph.querySelector('.vf-2-fd .pt'), who=ph.querySelector('.vf-2-who'),
        sh=ph.querySelector('.vf-2-docs'), dim=ph.querySelector('.v4-dim');
  let cur='리안';
  const setPh=()=>{pt.textContent=PH[cp.dataset.m](cur);};
  const closeSheet=()=>{if(sh.hidden)return;reanim(sh,'vf-2-down');sh.classList.remove('vf-2-up');setTimeout(()=>{sh.hidden=true;dim.hidden=true;sh.classList.remove('vf-2-down');},300);};
  ph.addEventListener('click',e=>{
    if(!sh.hidden){if(!e.target.closest('.vf-2-docs')||e.target.closest('[data-pick]'))closeSheet();return;}
    const m=e.target.closest('.vf-2-mode [data-m]'), w=e.target.closest('[data-who]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.vf-2-mode .v4-pill').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;setPh();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('.ck').forEach(c=>c.innerHTML='');const ck=w.querySelector('.ck');if(ck)ck.innerHTML=CK;
      const a=w.querySelector('.vf-2-av');who.innerHTML=a?a.outerHTML.replace(/ style="[^"]*"/,''):'<span class="vf-2-av">?</span>';menu.hidden=true;setPh();return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)reanim(menu,'op');return;}
    if(e.target.closest('[data-a=att]')&&cp.dataset.m==='dr'){menu.hidden=true;sh.hidden=false;dim.hidden=false;reanim(sh,'vf-2-up');reanim(dim,'vf-2-dimin');return;}
    if(!e.target.closest('.vf-2-spk')) menu.hidden=true;
  });
});
/* 원고 ② 장 목록 ⋮ */
document.querySelectorAll('.pf.vf-2-mcl .ph').forEach(ph=>{
  const S=ph.querySelector('.vf-2-v'), menu=ph.querySelector('.vf-2-cm'), rows=[...ph.querySelectorAll('.vf-2-ch')];
  let openRow=null;
  const close=()=>{menu.hidden=true;openRow=null;};
  ph.addEventListener('click',e=>{
    const mo=e.target.closest('[data-a=more]');
    if(mo){const r=mo.closest('.vf-2-ch');
      if(openRow===r){close();return;}
      openRow=r;const i=+r.dataset.i;
      menu.querySelector('[data-u]').classList.toggle('off',i===0);menu.querySelector('[data-d]').classList.toggle('off',i===rows.length-1);
      menu.hidden=false;const k=scale(S),s=S.getBoundingClientRect(),rr=r.getBoundingClientRect();
      let top=(rr.bottom-s.top)/k-6; if(top+menu.offsetHeight>612){top=(rr.top-s.top)/k-menu.offsetHeight+6;menu.classList.add('upw');}else menu.classList.remove('upw');
      menu.style.top=top+'px';menu.style.right='14px';reanim(menu,'op');return;}
    close();
  });
});
/* 원고 ④ 길게 = 떠오름 → 메뉴 · 끌기 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.vf-2-mdm .ph').forEach(ph=>{
  const S=ph.querySelector('.vf-2-v'), bd=ph.querySelector('.vf-2-bd'), menu=ph.querySelector('.vf-2-bm'), dim=ph.querySelector('.v4-dim'),
        dlg=ph.querySelector('.vf-2-del'), tst=ph.querySelector('.v4-toast'), cp=ph.querySelector('.vf-2-cp');
  let lifted=null, gone=null, timer=null, fired=false, tt=null, press=null, drag=false, y0=0;
  const sink=()=>{if(lifted){lifted.classList.remove('lift','drag');lifted.style.transform='';}};
  const close=()=>{menu.hidden=true;sink();};
  const shut=()=>{dlg.classList.remove('op');reanim(dlg,'cl');setTimeout(()=>{dlg.hidden=true;dim.hidden=true;dlg.classList.remove('cl');},150);};
  const openMenu=b=>{
    ['dl','dr','sc'].forEach(t=>menu.querySelector('.to-'+t).style.display=(b.dataset.t===t)?'none':'');
    menu.hidden=false;menu.classList.remove('upw');
    const k=scale(S), s=S.getBoundingClientRect(), r=b.getBoundingClientRect(), h=menu.offsetHeight, lim=620-cp.offsetHeight-6;
    let top=(r.bottom-s.top)/k+4;
    if(top+h>lim){const up=(r.top-s.top)/k-4-h; if(up>=78){top=up;menu.classList.add('upw');} else top=Math.max(78,lim-h);}
    menu.style.top=top+'px';menu.style.left='40px';reanim(menu,'op');};
  const lift=b=>{if(lifted&&lifted!==b)sink();lifted=b;b.classList.add('lift');openMenu(b);};
  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.vf-2-b');if(!b||e.button===2)return;fired=false;drag=false;press=b;y0=e.clientY;clearTimeout(timer);
    timer=setTimeout(()=>{fired=true;lift(b);try{b.setPointerCapture(e.pointerId);}catch(_){}} ,450);});
  bd.addEventListener('pointermove',e=>{
    if(!fired||!lifted||lifted!==press)return;
    const dy=(e.clientY-y0)/scale(S);
    if(!drag&&Math.abs(dy)>6){drag=true;menu.hidden=true;lifted.classList.add('drag');}
    if(drag)lifted.style.transform='translateY('+dy+'px) scale(1.01)';});
  const up=e=>{clearTimeout(timer);
    if(drag&&lifted){const b=lifted, mid=b.getBoundingClientRect().top+b.getBoundingClientRect().height/2;
      const sib=[...bd.querySelectorAll('.vf-2-b:not(.gone)')].filter(x=>x!==b);
      let before=null;for(const x of sib){const r=x.getBoundingClientRect();if(mid<r.top+r.height/2){before=x;break;}}
      b.style.transform='';bd.insertBefore(b,before);drag=false;b.classList.remove('drag');setTimeout(()=>{b.classList.remove('lift');lifted=null;},20);}
    press=null;};
  ['pointerup','pointercancel'].forEach(t=>bd.addEventListener(t,up));
  bd.addEventListener('pointerleave',()=>{if(!fired)clearTimeout(timer);});
  document.fonts.ready.then(()=>{if(!lifted)lift(bd.querySelector('[data-id=b4]'));});
  bd.addEventListener('contextmenu',e=>{const b=e.target.closest('.vf-2-b');if(b){e.preventDefault();clearTimeout(timer);fired=true;lift(b);}});
  ph.addEventListener('click',e=>{
    if(fired&&e.target.closest('.vf-2-bd')){fired=false;return;}
    fired=false;
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.';menu.hidden=true;dim.hidden=false;dlg.hidden=false;reanim(dim,'vf-2-dimin');reanim(dlg,'op');return;}
    if(a&&a.dataset.a==='no'){shut();close();return;}
    if(a&&a.dataset.a==='yes'){shut();close();gone=lifted;gone.classList.add('gone');tst.hidden=false;reanim(tst,'op');clearTimeout(tt);tt=setTimeout(()=>{tst.hidden=true;gone=null;},6000);return;}
    if(e.target.closest('.v4-toast .v4-pill')){if(gone)gone.classList.remove('gone');gone=null;tst.hidden=true;return;}
    if(e.target.closest('.vf-2-dlg'))return;
    if(e.target.closest('.vf-2-bm'))return;
    close();
  });
});
/* 보드 ① 고르기 · 연결 · 관계 연결 시트 */
document.querySelectorAll('.pf.vf-2-blive .ph').forEach(ph=>{
  const acts=ph.querySelector('.vf-2-acts'), hint=ph.querySelector('.vf-2-hint'), sheet=ph.querySelector('.vf-2-rels'), dim=ph.querySelector('.v4-dim'),
        add=ph.querySelector('.vf-2-addb'), inp=ph.querySelector('[data-in]'), val=inp.querySelector('[data-v]'), lbw=ph.querySelector('.vf-2-ln .new .lbw'), lb=lbw.querySelector('text'), rc=lbw.querySelector('rect');
  let sel=null, state='';
  const show=st=>{state=st;acts.hidden=st!=='picked';hint.hidden=st!=='linking';add.hidden=st==='picked'||st==='linking';dim.hidden=sheet.hidden=st!=='asking';
    if(st==='asking'){reanim(sheet,'vf-2-up');reanim(dim,'vf-2-dimin');} if(st==='linking')reanim(hint,'op'); if(st==='picked')reanim(acts,'vf-2-up');};
  const unsel=()=>{ph.querySelectorAll('.vf-2-c').forEach(c=>c.classList.remove('on'));sel=null;};
  const reset=()=>{ph.classList.remove('linked','named');lbw.classList.remove('has');val.textContent='예: 스승';val.className='ph0';inp.classList.remove('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('on'));};
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-b]'), c=e.target.closest('.vf-2-c'), r=e.target.closest('[data-rel]');
    if(r){val.textContent=r.dataset.rel;val.className='';inp.classList.add('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('on',x===r));return;}
    if(e.target.closest('.vf-2-hint .v4-pill')){show('');unsel();return;}
    if(a){const v=a.dataset.b;
      if(v==='link'&&sel&&sel.dataset.id==='c6'){unsel();show('linking');return;}
      if(v==='save'||v==='bare'){const t=(v==='save'&&val.className!=='ph0')?val.textContent:'';lb.textContent=t;
        if(t){const w=Math.max(22,t.length*10+12);rc.setAttribute('width',w);rc.setAttribute('x',154-w/2);lbw.classList.add('has');}
        show('');ph.classList.add('named');unsel();return;}
      return;}
    if(state==='asking'){if(!e.target.closest('.vf-2-rels')){show('');ph.classList.remove('linked');reset();}return;}
    if(state==='linking'){if(c&&c.dataset.id==='c5'&&!ph.classList.contains('linked')){ph.classList.add('linked');c.classList.add('on');setTimeout(()=>{unsel();show('asking');},520);}return;}
    if(c){unsel();sel=c;c.classList.add('on');
      acts.querySelector('.tt').textContent=c.dataset.t;acts.querySelector('.hd i').textContent=c.dataset.kind||'';
      const f=acts.querySelector('[data-b=open]');const memo=c.dataset.kind==='메모';f.querySelector('span').textContent=memo?'편집':'열기';
      acts.querySelector('[data-b=link]').classList.toggle('off',c.dataset.id!=='c6'||ph.classList.contains('named'));
      show('picked');return;}
    if(e.target.closest('.vf-2-cv')){show('');unsel();if(ph.classList.contains('named'))reset();}
  });
});
/* 보드 ③ 노드 추가 → 문서 노드 */
document.querySelectorAll('.pf.vf-2-bsheet .ph').forEach(ph=>{
  const adds=ph.querySelector('.vf-2-adds'), picks=ph.querySelector('.vf-2-picks'), lab=ph.querySelector('[data-addl]'), addb=ph.querySelector('[data-b=add]'), all=ph.querySelector('[data-all]');
  const rows=[...ph.querySelectorAll('[data-ck]')];
  const sync=()=>{const n=rows.filter(r=>r.classList.contains('on')).length;
    lab.textContent=n?n+'개 추가':'추가';addb.classList.toggle('off',!n);all.textContent=n===rows.length?'선택 해제':'전체 선택';};
  const setRow=(r,on)=>{r.classList.toggle('on',on);const k=r.querySelector('.vf-2-ck');k.classList.toggle('on',on);k.innerHTML=on?CK2:'';};
  sync();
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-s=docs]')){adds.hidden=true;picks.hidden=false;reanim(picks,'vf-2-up');return;}
    const r=e.target.closest('[data-ck]'); if(r){setRow(r,!r.classList.contains('on'));sync();return;}
    if(e.target.closest('[data-all]')){const on=!rows.every(x=>x.classList.contains('on'));rows.forEach(x=>setRow(x,on));sync();return;}
    if(e.target.closest('[data-b=x]')||e.target.closest('[data-b=add]')){picks.hidden=true;adds.hidden=false;rows.forEach(x=>setRow(x,false));sync();reanim(adds,'vf-2-up');return;}
  });
  const fig=ph.closest('figure'); if(fig) fig.querySelector('.rp')?.addEventListener('click',()=>{picks.hidden=true;adds.hidden=false;rows.forEach(x=>setRow(x,false));sync();});
});
/* 위키 ① 칩 */
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.vf-2-wlist .ph').forEach(ph=>{
  let sel=null;
  const fl=ph.querySelector('.vf-2-fbl'), em=ph.querySelector('.vf-2-wempty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('sel',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.vf-2-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fl.textContent=sel?('새 '+NAMES[sel]+' 문서'):'새 문서';
    em.hidden=!!n;
    if(!n) em.innerHTML='<div class="vf-2-empty"><b>아직 '+NAMES[sel]+' 문서가 없어요</b><p>오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.</p></div>';
  });
});
/* 위키 ② ⋮ 메뉴 → 분류 변경 */
document.querySelectorAll('.pf.vf-2-wdoc .ph').forEach(ph=>{
  const m=ph.querySelector('.vf-2-wm'), t=ph.querySelector('[data-w=menu]'), cd=ph.querySelector('.vf-2-catd'), dim=ph.querySelector('.v4-dim');
  const shut=()=>{cd.classList.remove('op');reanim(cd,'cl');setTimeout(()=>{cd.hidden=true;dim.hidden=true;cd.classList.remove('cl');},150);};
  ph.addEventListener('click',e=>{
    if(!cd.hidden){const r=e.target.closest('[data-rc]');
      if(r){cd.querySelectorAll('.vf-2-ra').forEach(x=>x.classList.toggle('on',x.parentNode===r));setTimeout(shut,180);return;}
      if(e.target.closest('[data-w=close]')||!e.target.closest('.vf-2-catd'))shut();return;}
    if(e.target.closest('[data-w=cat]')){m.hidden=true;t.classList.remove('op');cd.hidden=false;dim.hidden=false;reanim(dim,'vf-2-dimin');reanim(cd,'op');return;}
    if(e.target.closest('[data-w=menu]')){m.hidden=!m.hidden;t.classList.toggle('op',!m.hidden);if(!m.hidden)reanim(m,'op');return;}
    m.hidden=true;t.classList.remove('op');
  });
});
/* 위키 ③ 새 문서 — 분류 칸 */
const SUB={person:'예: 견습 항해사',nation:'예: 등대로 이어진 북쪽 섬나라',faction:'예: 안개 속 항로를 파는 사람들',place:'예: 북해 연합의 큰 항구',term:'예: 안개 속에서 들리는 목소리',event:'예: 겨울 내내 항구가 막힘'};
const AFL={person:'소속 (선택)',faction:'속한 국가 (선택)',event:'상위 사건 (선택)'};
document.querySelectorAll('.pf.vf-2-wsheet .ph').forEach(ph=>{
  const nm=ph.querySelector('[data-nm]'), sub=ph.querySelector('[data-sub]'), af=ph.querySelector('[data-af]'), afl=ph.querySelector('[data-afl]'), fn=ph.querySelector('[data-fnote]');
  ph.addEventListener('click',e=>{
    const t=e.target.closest('.vf-2-nds [data-k]'); if(!t) return; const k=t.dataset.k;
    ph.querySelectorAll('.vf-2-nds [data-k]').forEach(x=>x.classList.toggle('on',x===t));
    nm.textContent=NAMES[k]+' 이름'; sub.textContent=SUB[k];
    af.hidden=!AFL[k]; if(AFL[k]) afl.textContent=AFL[k]; fn.hidden=k!=='faction';
  });
});
})();</script>"""


DIFF_MS = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 블록마다 h1 판(앱은 대사 = 판 없는 맨 글 — 「확정 시안 2」, Blocks.kt 181 주석). 이 변형 정의대로 했고, ⑧에 판 없는 대안을 나란히 뒀다. '
           '② 지침 블록은 판 안에 점선 상자를 또 넣지 않고 판의 테를 점선으로(상자 속 상자 금지). ③ 프로젝트 패널은 앱 반대 색 띠 대신 h1 판, 지금 자리는 bandSelection 대신 남청(앱 색 바꿈). '
           '④ 2단 머리는 작은 화면 이름이 위(앱은 제목이 위). ⑤ 끌기 놓음 그림자 200ms 가라앉음은 새 효과(앱은 놓으면 바로 내려앉음).</p>')
DIFF_BD = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · 연결 안내는 앱의 보라 테 상자 대신 괘선 사이 알림 h2 + 보라 마름모. 아래 막대 칸은 앱 surfaceContainer 면을 「오목」으로 그렸다(h2 안에 판을 또 올리지 않으려고). '
           '없는 문서 노드는 그림자를 빼 h0으로 내렸다(끔 = 판에서 내려옴). 「목록으로 보기」(TalkBack용 NodeList)는 이번 8장에서 뺐다 — 구성은 vc_s2 ⑧과 같고 줄만 h1.</p>')
DIFF_WK = ('<p class="note v4-ref"><b>정해 주실 것</b> · ① 고름에 금 테를 쓸지 — 후보. 지금은 분류 칩을 앱처럼 무채 테로 두고 고른 칩만 h1로 띄웠다(앱 고름 색은 subtle 라일락 은빛 #BDB6CF / #6E6491 — 면 대신 높이로 표시). 체크 · 라디오 · 고른 블록 · 노드는 앱 보라 그대로. '
           '② 앱 링크색은 남청(link)이라 본문 링크 · 관계 이름 · 선 이름표에 남청이 나온다 — 「남청은 지금 항목에만」과 겹침(앱 색 그대로 둠). '
           '③ 새 문서 종류 칸은 vf_s1과 같은 각진 줄 + 무채 테, 칸 높이 36px.</p>')

SECTIONS = [
    {"id": "vf-manuscript", "nav": "원고", "title": "원고 — 블록이 판으로 놓이고, 고르면 떠오른다",
     "lede": "장 편집기 · 장 목록 · 메뉴 · 시트 · 확인 창 · 빈 상태 · 밝게 · 펼친 화면. 구성 · 누르는 순서 · 글은 지금 앱 그대로, 겉만 변형 F. "
             "남흑 바닥(h0) 위에 블록마다 h1 판, 고른 블록 · 끄는 블록은 h2로 떠오르고, 블록 메뉴 · 화자 메뉴 · 시트 · 확인 창 · 알림 · 떠 있는 단추도 h2. "
             "높이는 그림자 두 겹 + 1px 윗선 + 면 밝기 차로만 — 광택 · 흐림 · 안개 없음. 고름 · 보내기 · 지금 화자 = 앱 보라, 링크 = 앱 남청.",
     "items": [ed_live(), ms_list(), ed_sheet(), ed_confirm(), ms_empty(), ed_light(), ed_wide(), ms_spec()],
     "notes": notes(MS_REF, MS_SPEC, MS_REVIEW, DIFF_MS)},
    {"id": "vf-board", "nav": "추리 보드", "title": "추리 보드 — 판은 바닥, 쪽지는 판, 고른 쪽지는 손 위",
     "lede": "판 = h0(바탕 그대로, 앱도 판 = background), 노드 = h1, 고른 노드 · 끄는 노드 = h2. 단서판 한 화면 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 이 구역에만. "
             "아래 막대 · 안내 · 시트 · 창 · 떠 있는 단추 = h2. 고른 노드 · 체크 = 앱 보라, 선 이름표 = 앱 link. 구성 · 누르는 순서는 앱 그대로(관계 연결 = 시트).",
     "items": [board_live(), board_menu(), board_sheet(), board_confirm(), board_empty(), board_light(), board_wide(), board_spec()],
     "notes": notes(BD_REF, BD_SPEC, BD_REVIEW, DIFF_BD)},
    {"id": "vf-wiki", "nav": "위키", "title": "위키 — 카드는 판, 문서는 바닥 위 글, 인포박스만 판",
     "lede": "목록 · 문서 · 시트 · 확인 창의 구성 · 글 · 순서는 지금 앱 위키 그대로. 카드 = h1, 문서 본문 = h0 위 글(판 없음), 인포박스 = h1, 메뉴 · 창 · 시트 = h2. "
             "인포박스 위 2dp 금 선 · 사건 때 금 글씨 · 즐겨찾기 별은 앱 금, 라디오 · 포커스는 앱 보라. 새 문서 종류 칸은 vf_s1과 같은 각진 줄 + 무채 테, 고른 칸만 h1. 분류 칩도 무채 테 + 고른 칩만 h1.",
     "items": [wiki_list(), doc_view(), wiki_sheet(), wiki_confirm(), wiki_empty(), wiki_light(), wiki_wide(), wiki_spec()],
     "notes": notes(WK_REF, WK_SPEC, WK_REVIEW, DIFF_WK) + JS},   # 눌러 보기 JS는 세 구역 DOM이 다 나온 뒤(마지막 구역)
]
