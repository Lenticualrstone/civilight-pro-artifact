"""4판 변형 A 「남흑 밤하늘」 — 원고 · 추리 보드 · 위키 (디자이너 모듈 va_s2, 클래스 접두사 va-2-).

화면 구성 · 글 · 누르는 순서는 3판 모듈(v3_manuscript · v3_board · v3_wiki — 앱 코드와 대조해 둔 것)에서 가져오고,
겉만 변형 A(바탕 남흑 · 4판 공통 문법 · 움직임 = 붓질 띠 · 괘선이 그어지며 나타남)로 바꿨다.
3판 모듈은 데이터(블록 · 장 · 노드 · 문서)와 아이콘만 다시 쓰고, 3판 CSS 클래스(.v3-*)는 쓰지 않는다(이 페이지에 실리지 않음).

한 화면 부품 규칙(research/sp-v4-whole-ui-grammar.md 3절)
- 원고만: 대화 자막 「이름 | 역할」
- 추리 보드만: 단서판 찢긴 종이 · 흰 테 사진 · 양 끝 원 점선(판 바탕은 이 변형의 남흑, 장미창 무늬는 빼고)

앱 코드에서 다시 확인한 것(3판 모듈과 다른 점 포함)
- 추리 보드 「관계 연결」은 아래 시트다(Dialogs.kt LabelSheet 112–165). 문서 노드 둘 사이면 「위키 문서의 「관계」에도 같이 저장돼요.」 한 줄이 붙는다(138).
- 문서 노드 고르기에 찾기 칸 「문서 이름 검색」(261) · 앞쪽 고름 칸(PickRow 300–318) · 「전체 선택 ↔ 선택 해제」(255–257) · 「추가 / N개 추가」(299).
- 연결 안내 띠는 앱에서 보라 테(NodesScreen.kt LinkBanner 723–736), 넓은 화면 오른쪽 칸은 → / ← · 관계 이름(link 색) · 수정 아이콘(SidePane 844–857).
- 선 위 관계 이름표는 link 색 글 + surface 바탕 + 가는 테(MapCanvas.kt EdgePill 531–541). 고른 노드 테는 앱에서 accent(461).
- 원고 장면 블록 = 반대 색 띠(Blocks.kt 192–198, Cv.colors.band), 대사 = 초상 · 이름 · 글(178–184, 역할 없음).
"""
import json
import re

from base import ic, phone, wide, IC, torn_clip
from v4_kit import (art, band, pill, toast, empty, ref_table)
import v3_manuscript as M3     # 블록 · 장 데이터 · 미리 보기 글 · 아이콘(v3m_*)
import v3_wiki as W3           # 문서 · 분류 · 인포박스 · 아이콘(v3w-*)

PREFIX = "va-2-"
USES_DM = False

IC.setdefault("va2_starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')
IC.setdefault("va2_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("va2_x", '<path d="M3.4 3.4L13 11 20.6 20.6 11 13z" fill="currentColor" stroke="none"/>'
                       '<path d="M20.6 3.4L13 13 3.4 20.6 11 11z" fill="currentColor" stroke="none"/>'
                       '<path d="M12 7.6l.9 3.5 3.5.9-3.5.9-.9 3.5-.9-3.5-3.5-.9 3.5-.9z" fill="currentColor" stroke="none"/>')
IC.setdefault("va2_linkoff", '<path d="M10 14a4 4 0 0 0 5.7 0l1.2-1.2M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7M13 6.3l.7-.7a4 4 0 0 1 5.7 5.7M4 4l16 16"/>')
IC.setdefault("va2_hub", '<circle cx="12" cy="12" r="2.4"/><circle cx="5" cy="5.5" r="1.8"/><circle cx="19" cy="5.5" r="1.8"/><circle cx="5" cy="18.5" r="1.8"/><circle cx="19" cy="18.5" r="1.8"/><path d="M6.4 6.8l3.8 3.6M17.6 6.8l-3.8 3.6M6.4 17.2l3.8-3.6M17.6 17.2l-3.8-3.6"/>')
IC.setdefault("va2_list", '<path d="M8 6h12M8 12h12M8 18h12"/><circle cx="4.5" cy="6" r=".9" fill="currentColor"/><circle cx="4.5" cy="12" r=".9" fill="currentColor"/><circle cx="4.5" cy="18" r=".9" fill="currentColor"/>')
IC.setdefault("va2_fit", '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/><rect x="8" y="8" width="8" height="8"/>')

IC.setdefault("va2_sync", '<path d="M19 8a7.5 7.5 0 0 0-13.4 1M5 16a7.5 7.5 0 0 0 13.4-1"/><path d="M19 3.5V8h-4.5M5 20.5V16h4.5"/>')
IC.setdefault("va2_err", '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.4"/>')

GOLD_D, GOLD_L = "#C2AE98", "#76685A"

# ═══════════════════════════════════════════════ CSS ═══════════════════════════════════════════════
CSS = r"""
/* ═════ 변형 A · 원고 · 추리 보드 · 위키 (va-2-) ═════ */
.va-2-v{--va2-link:#8FB2F2;--va2-acc:#C4B8F4;--va2-onacc:#1d1838;--va2-press:rgba(238,238,238,.08);
  --va2-bandbg:#F4F1EA;--va2-bandfg:#202020;--va2-bandlink:#3A4A8C;--va2-paper:#F4F1EA;--va2-board:#1a1b27;--va2-kb:#22232f}
.ph.lt .va-2-v,.va-2-v.lt{--va2-link:#3A4A8C;--va2-acc:#4B3AA6;--va2-onacc:#FCFCFC;--va2-press:rgba(32,32,32,.06);
  --va2-bandbg:#202020;--va2-bandfg:#F4F1EA;--va2-bandlink:#8FB2F2;--va2-paper:#FCFCFC;--va2-board:#F4F1EA;--va2-kb:#e3e0d8;
  --v4-t3:#6b6b6b}  /* 밝게 보조 9px 글 대비 4.5:1 이상(키트 #7a7a7a = 3.8:1) */
.pf.wide.va-2-w .v4-top{top:0}
.va-2-v [hidden]{display:none!important}

/* 위 막대 덧붙임 — 저장 상태(+ 저장 순간 밑선) · 금 별 */
.va-2-sv{position:relative;display:inline-flex;align-items:center;gap:3px;flex:none;padding:0 3px 0 4px;font-size:9.5px;color:var(--v4-t2);white-space:nowrap}
.va-2-sv::after{content:"";position:absolute;left:4px;right:3px;bottom:-4px;height:1px;background:var(--v4-t1);transform:scaleX(0);opacity:0}
.va-2-sv.er{color:var(--v4-danger)}
.va-2-svs{display:inline-block;margin-left:6px}
.va-2-svs .va-2-sv{padding:0;font-size:9px;gap:2px;vertical-align:-1px}
.va-2-svs .va-2-sv::after{left:0;right:0;bottom:-2px}
.va-2-sv.hit::after{animation:va2-save .9s cubic-bezier(.2,0,0,1) both}
.v4-top .ib.va-2-gd{color:var(--v4-gold)}
.v4-top .ib.va-2-tap{cursor:pointer}

/* 누름 · 끔 · 포커스 — 모든 부품 공통 */
.va-2-v .v4-pill:active>span{background:color-mix(in srgb,var(--f) 86%,var(--t))}
.va-2-v .v4-pill.on{--b:var(--v4-gold)}
.va-2-v .v4-pill.off{opacity:.38;pointer-events:none}
.va-2-v .v4-pill.sm>span{height:36px;padding:0 14px;font-size:11px}
.va-2-v .v4-pill.sm>span::before,.va-2-v .v4-pill.sm>span::after{display:none}
.va-2-v .v4-pill.tx>span::before,.va-2-v .v4-pill.tx>span::after{display:none}
.va-2-v :focus-visible{outline:1.5px solid var(--v4-t1);outline-offset:2px}
.va-2-mi{display:flex;align-items:center;gap:10px;min-height:38px;padding:0 10px 0 8px;font-size:11.5px;color:var(--v4-t1);cursor:pointer}
.va-2-mi .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.va-2-mi .tx{flex:1;min-width:0}
.va-2-mi+.va-2-mi{border-top:1px solid var(--v4-ln)}
.va-2-mi:active{background:var(--va2-press)}
.va-2-mi.dg,.va-2-mi.dg .ico{color:var(--v4-danger)}
.va-2-mi.off{opacity:.38;pointer-events:none}
.va-2-ml{font-size:9px;color:var(--v4-t3);padding:8px 8px 3px;letter-spacing:.02em}
.va-2-menu{position:absolute;z-index:7;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5)}
.va-2-menu hr{margin:3px 4px}
.ph.lt .va-2-menu{box-shadow:0 12px 26px rgba(0,0,0,.16)}
/* 떠 있는 주 단추(앱 ExtendedFAB 56dp = 44px) */
.va-2-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.va-2-v .v4-pill.va-2-fab>span{height:42px;padding:0 26px}
.ph.lt .va-2-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}
/* 입력칸 앞 아이콘(찾기) */
.va-2-find{display:flex;align-items:center;gap:8px;min-height:40px;border:1px solid var(--v4-ln2);padding:0 12px;background:var(--v4-in);font-size:11.5px;color:var(--v4-t3);box-sizing:border-box}
.va-2-find .ic{color:var(--v4-t2)}
/* 아래 시트 · 창 자리 */
.va-2-v .v4-pn.v4-sheet{padding-bottom:14px}
.va-2-sh .va-2-hd{display:flex;align-items:center;gap:6px;min-height:38px}
.va-2-sh .va-2-hd .v4-h{flex:1;min-width:0}
.va-2-foot{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:14px}
.va-2-lbl{font-size:9px;color:var(--v4-t3);margin:12px 2px 5px;letter-spacing:.02em}

/* ── 움직임(변형 A 성격 = 붓질 띠 · 괘선이 그어지며 나타남) ──
   시트 0.45초 올라옴 → 그 안 붓질 띠 0.45초 왼쪽에서 오른쪽으로 그어짐 / 창 0.3초 / 메뉴 0.16초 / 알림 괘선 0.3초 가운데서 양옆으로 → 글 0.18초 */
@keyframes va2-brush{from{background-size:0% 72%}to{background-size:100% 72%}}
@keyframes va2-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes va2-fade{from{opacity:0}to{opacity:1}}
@keyframes va2-rise{from{transform:translateY(22px);opacity:0}to{transform:none;opacity:1}}
@keyframes va2-pop{from{transform:scale(.97);opacity:0}to{transform:none;opacity:1}}
@keyframes va2-drop{from{transform:translateY(-4px);opacity:0}to{transform:none;opacity:1}}
@keyframes va2-save{0%{transform:scaleX(0);opacity:1}55%{transform:scaleX(1);opacity:1}100%{transform:scaleX(1);opacity:0}}
@keyframes va2-new{from{transform:translateY(6px);opacity:0}to{transform:none;opacity:1}}
@keyframes va2-sel{from{box-shadow:0 0 0 1px transparent}to{box-shadow:0 0 0 1px var(--v4-gold)}}
.va-2-in.v4-sheet,.pf.go .va-2-a.v4-sheet{animation:va2-rise .45s cubic-bezier(.05,.7,.1,1) both}
.va-2-in .v4-band,.pf.go .va-2-a .v4-band{animation:va2-brush .45s cubic-bezier(.05,.7,.1,1) .15s both}
.pf.mv:not(.go) .va-2-a .v4-band{background-size:0% 72%}
.va-2-in.v4-dlg{animation:va2-pop .3s cubic-bezier(.05,.7,.1,1) both}
.va-2-in.va-2-menu{animation:va2-drop .16s cubic-bezier(.2,0,0,1) both}
.va-2-in.v4-dim{animation:va2-fade .2s both}
.va-2-in.v4-toast .rl{animation:va2-rule .3s cubic-bezier(.2,0,0,1) both}
.va-2-in.v4-toast b,.va-2-in.v4-toast .v4-pill{animation:va2-fade .18s .12s both}
.va-2-new{animation:va2-new .24s cubic-bezier(.2,0,0,1) both}
body.rm .va-2-v .v4-band,body.rm .va-2-v .rl,body.rm .va-2-v .va-2-new{animation:none!important;background-size:100% 72%}
body.rm .va-2-v .va-2-in,body.rm .va-2-v .va-2-a{animation:va2-fade .12s both!important}
body.rm .va-2-sv.hit::after{animation:none}
@media (prefers-reduced-motion:reduce){
  .va-2-v .v4-band,.va-2-v .rl,.va-2-v .va-2-new{animation:none!important;background-size:100% 72%!important}
  .va-2-v .va-2-in,.va-2-v .va-2-a{animation:va2-fade .12s both!important}
  .va-2-sv.hit::after{animation:none}}
.mv .rp.va-2-rp,.va-2-rp{position:static;display:block;margin-top:6px;border-radius:0;font:inherit;font-size:12px;color:var(--ink);background:none;border:1px solid var(--ln);padding:3px 10px;cursor:pointer}

/* ═════════════ 원고 ═════════════ */
.va-2-bd{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,98px);display:flex;flex-direction:column;justify-content:flex-end;gap:7px;padding:0 12px 9px;
  clip-path:inset(0 -30px -700px -30px);-webkit-mask-image:linear-gradient(transparent 0,#000 14px);mask-image:linear-gradient(transparent 0,#000 14px)}
.va-2-bd.mo{-webkit-mask-image:none;mask-image:none;z-index:6}
.va-2-b{position:relative;flex:none;padding:3px;transition:transform .15s}
.va-2-b.on{box-shadow:0 0 0 1px var(--v4-gold);animation:va2-sel .15s both}
.va-2-b.lift{z-index:4;background:var(--v4-pn);transform:scale(1.01);box-shadow:0 8px 18px rgba(0,0,0,.5),0 0 0 1px var(--v4-ln2)}
.ph.lt .va-2-b.lift{box-shadow:0 8px 18px rgba(0,0,0,.14),0 0 0 1px var(--v4-ln2)}
.va-2-b.gone{display:none}
/* 대사 — 게임 대화 자막 「이름 | 역할」(원고에만). 초상 36dp = 28px */
.va-2-dl{display:flex;gap:9px;align-items:flex-start}
.va-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px var(--v4-ln2);background:var(--v4-pn);display:grid;place-items:center;font:400 12px var(--fsr);color:var(--v4-t1)}
.va-2-av svg.art{display:block;width:100%;height:100%}
.va-2-dl .cl{flex:1;min-width:0}
.va-2-nm{display:flex;align-items:baseline;gap:0;margin:1px 0 2px;line-height:1.3}
.va-2-nm b{font:400 11px var(--fsr);color:var(--v4-t1);letter-spacing:.02em}
.va-2-nm i{font-style:normal;font-size:9.5px;color:var(--v4-t3);border-left:1px solid var(--v4-ln2);margin-left:7px;padding-left:7px;line-height:1}
.va-2-tx{font-size:12.5px;line-height:1.55;color:var(--v4-t1)}
/* 지침 — 앱 그대로 점선 테 */
.va-2-dr{border:1px dashed var(--v4-ln2);padding:6px 10px;font-size:11px;line-height:1.5;color:var(--v4-t2)}
/* 장면 — 앱 그대로 반대 색 띠(어두움 = 아이보리 띠 + 먹 글) */
.va-2-sc{background:var(--va2-bandbg);color:var(--va2-bandfg);padding:8px 12px;font:600 12.5px/1.5 var(--fsr)}
.va-2-lk{color:var(--va2-link);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.va-2-sc .va-2-lk{color:var(--va2-bandlink)}
/* 블록 메뉴 · 화자 메뉴 */
.va-2-bm{left:34px;width:190px}
.va-2-bm[data-t=dl] .to-dl,.va-2-bm[data-t=dr] .to-dr,.va-2-bm[data-t=sc] .to-sc{display:none}
.va-2-spk{left:8px;bottom:calc(100% + 4px);width:212px}
.va-2-spk .va-2-mi .va-2-av{width:24px;height:24px}
.va-2-spk .ck{width:20px;display:grid;place-items:center;color:var(--v4-t1)}
/* 입력 묶음 */
.va-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--v4-solid);border-top:1px solid var(--v4-ln);padding:6px 10px 9px;display:flex;flex-direction:column;gap:6px}
.va-2-ctx{display:flex;align-items:center;gap:8px;min-height:40px;padding:0 0 0 10px;background:var(--v4-row);border:1px solid var(--v4-ln);font-size:11px;color:var(--v4-t1)}
.va-2-ctx .ic{color:var(--v4-t2);flex:none}
.va-2-ctx b{flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-2-ctx .v4-pill{margin:0 1px 0 0}
.va-2-mode{display:flex;gap:4px}
.va-2-mode .v4-pill>span{padding:0 20px}
.va-2-mode .v4-pill:not(.on){--t:var(--v4-t2)}
.va-2-ir{display:flex;align-items:flex-end}
.va-2-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) .06s}
.va-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.va-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.5px var(--va2-acc)}
.va-2-who .va-2-av{width:30px;height:30px;box-shadow:none}
.va-2-att{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;border:1px solid var(--v4-ln2);color:var(--v4-t1);opacity:0;transform:scale(.6);box-sizing:border-box}
.va-2-cp[data-m=dr] .va-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.va-2-cp[data-m=dr] .va-2-att{opacity:1;transform:none}
.va-2-cp[data-m=sc] .va-2-slot{width:0}
.va-2-cp[data-m=sc] .va-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
/* 입력칸 — 모양이 보낼 블록을 따른다(앱 그대로): 대사 = 육각 알약 · 지침 = 점선 · 장면 = 각진 굵은 테 */
.va-2-fd{flex:1;min-width:0;background:var(--v4-ln2);padding:1px;cursor:text;
  clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.va-2-fi{min-height:36px;display:flex;align-items:center;padding:6px 18px;font-size:12px;line-height:1.45;color:var(--v4-t1);background:var(--v4-solid);box-sizing:border-box;
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.va-2-fi>span{min-width:0}
.va-2-fi .pt{color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block}
.va-2-fi .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-2px}
.va-2-fd.fo{background:var(--v4-t2)}
.va-2-cp[data-m=dr] .va-2-fd{background:none;clip-path:none;padding:0;border:1px dashed var(--v4-t2)}
.va-2-cp[data-m=dr] .va-2-fi{clip-path:none;padding:6px 12px}
.va-2-cp[data-m=sc] .va-2-fd{clip-path:none;padding:1.5px;background:var(--v4-t2)}
.va-2-cp[data-m=sc] .va-2-fi{clip-path:none;padding:6px 12px;font-family:var(--fsr);font-weight:600}
.va-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:var(--v4-row);border:1px solid var(--v4-ln);color:var(--v4-t3);box-sizing:border-box;transition:background .15s,color .15s}
.va-2-send.go{background:var(--va2-acc);border-color:var(--va2-acc);color:var(--va2-onacc);cursor:pointer}
/* 장 목록 — 짙은 반투명 행 + 1px 회색 테 */
.va-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;padding:6px 10px 0}
.va-2-ch{position:relative;display:flex;align-items:center;min-height:58px;padding:7px 0 7px 12px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box;cursor:pointer}
.va-2-ch+.va-2-ch{margin-top:5px}
.va-2-ch:active{background:var(--va2-press)}
.va-2-ch .tx{flex:1;min-width:0}
.va-2-ch .tx b{display:block;font:400 13.5px/1.35 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-2-ch .tx i{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-style:normal;font-size:11px;line-height:1.45;color:var(--v4-t2);margin-top:1px}
.va-2-ch .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.va-2-cm{right:4px;top:calc(100% - 4px);width:178px}
/* 펼친 화면 — 프로젝트 패널 */
.va-2-pp{position:absolute;left:0;top:0;bottom:0;width:213px;background:var(--v4-pn);border-right:1px solid var(--v4-ln2);padding:12px 8px 8px;display:flex;flex-direction:column;box-sizing:border-box}
.va-2-pp .ph2{padding:0 6px 10px;margin-bottom:8px;border-bottom:1px solid var(--v4-ln)}
.va-2-pp .ph2 small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.va-2-pp .ph2 b{display:block;font:400 16px/1.3 var(--fsr);color:var(--v4-t1)}
.va-2-pp .sq{display:flex;gap:6px;margin-bottom:6px}
.va-2-pp .sq span{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln);color:var(--v4-t2)}
.va-2-pp .va-2-find{min-height:38px;margin-bottom:4px;font-size:11px}
.va-2-pi{position:relative;display:flex;align-items:center;gap:9px;min-height:38px;padding:0 8px;font-size:11px;color:var(--v4-t1)}
.va-2-pi .ic{color:var(--v4-t2);flex:none}
.va-2-pi .n{width:14px;text-align:right;font:300 13px var(--fd);color:var(--v4-t3);flex:none}
.va-2-pi .w{margin-left:auto;font-size:9px;color:var(--v4-t2);display:flex;align-items:center;gap:4px}
.va-2-pi .t{margin-left:auto;font-size:9.5px;color:var(--v4-t2)}
.va-2-dot{width:8px;height:8px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
.va-2-pp .lb{font-size:9px;color:var(--v4-t3);margin:8px 8px 2px}
.va-2-pp .sc2{flex:1;min-height:0;overflow:hidden}
.va-2-pp .ft{margin-top:auto;border-top:1px solid var(--v4-ln);padding-top:2px}
.va-2-ed{position:absolute;left:213px;right:0;top:0;bottom:0}
"""

# ═══════════════════════════════════════════════ 공통 ═══════════════════════════════════════════════

def topbar(title, small="", lead="back", right=(), save="저장됨", lead_attrs="", compact=False):
    """위 막대 — 앞 아이콘 · 2단 머리 · 저장 상태 · 오른쪽 아이콘. right 항목: 이름 또는 (이름, "gold"|"tap")."""
    ld = f'<span class="ld" {lead_attrs}>{ic(lead, 18, 1.5)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    sic = {"저장 중": "va2_sync", "저장 실패": "va2_err"}.get(save, "v3m_cloud")
    sv = f'<span class="va-2-sv{" er" if save == "저장 실패" else ""}">{ic(sic, 13 if not compact else 10, 1.5)}<span>{save}</span></span>' if save else ""
    if compact and sv:   # 아이콘이 셋인 위 막대: 저장 상태를 2단 머리 위 줄 끝으로(글은 그대로)
        sm = f'<small>{small}<span class="va-2-svs">{sv}</span></small>'
        sv = ""
    rt = ""
    for r in right:
        name, kind = (r if isinstance(r, tuple) else (r, ""))
        cls = "ib" + {"gold": " va-2-gd", "tap": " va-2-tap", "acc": " va-2-ac2"}.get(kind, "")
        attrs = ' data-a="topmenu"' if kind == "tap" else ""
        rt += f'<span class="{cls}"{attrs}>{ic(name, 18, 1.5)}</span>'
    return f'<div class="v4-top">{ld}<span class="tt">{sm}<b>{title}</b></span>{sv}{rt}</div>'


def mi(label, icon=None, cls="", attrs="", end=""):
    ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>' if icon else ""
    return f'<div class="va-2-mi{(" " + cls) if cls else ""}" {attrs}>{ico}<span class="tx">{label}</span>{end}</div>'


def fab(label, icon="plus", attrs=""):
    return pill(f'<b class="va-2-fbl" style="font-weight:400">{label}</b>', "pr", icon=icon, cls="va-2-fab", attrs=attrs)


def fig(body, dark=True, cls="", label="", sub=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-nav va-2-pg{(' ' + cls) if cls else ''}", label=label, sub=sub)


def wfig(body, label, sub, h=480, dark=True):
    return wide(body, "ink", dark, label=label, sub=sub, h=h).replace('class="pf wide"', 'class="pf wide v4 v4g-nav va-2-w"', 1)


def replay():
    return '<button class="rp va-2-rp" type="button">움직임 다시 보기</button>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="va-2-lk">\1</span>', t)


REF_HEAD = ("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것")

# ═══════════════════════════════════════════════ 원고 ═══════════════════════════════════════════════
BLOCKS = M3.BLOCKS
CHAPTERS = M3.CHAPTERS
PORTRAIT = M3.PORTRAIT
# 「역할」 — 앱 대사 블록에는 없다. 위키 인물 문서의 인포박스 「직책」 값을 가져온다고 가정(없으면 이름만).
ROLE = {"에드먼드 그레이": "연회장 집사", "마거릿 인": "하녀", "리안": "탐정"}
PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="va-2-av"{st}>{inner}</span>'


def block(b, cls=""):
    bid, t, who, text = b
    pv = M3.preview(b).replace('"', "&quot;")
    if t == "dl":
        role = ""   # 역할은 앱 대사 블록에 없는 요소라 넣지 않는다(조정자 검토)
        inner = (f'<div class="va-2-dl">{av(who)}<div class="cl"><span class="va-2-nm"><b>{who}</b>{role}</span>'
                 f'<div class="va-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="va-2-dr">{linked(text)}</div>'
    else:
        inner = f'<div class="va-2-sc">{linked(text)}</div>'
    return f'<div class="va-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def body(lift=None, sel=None, cb=98, style="", extra="", start=None):
    out = []
    blocks = BLOCKS[[b[0] for b in BLOCKS].index(start):] if start else BLOCKS
    for b in blocks:
        cls = " ".join(c for c, on in (("lift", b[0] == lift), ("on", b[0] == sel)) if on)
        out.append(block(b, cls))
    return f'<div class="va-2-bd" style="--cb:{cb}px;{style}">{"".join(out)}{extra}</div>'


def block_menu(t="dl", hidden=False):
    rows = (mi("수정", "pen", attrs='data-a="edit"')
            + mi("대사로 변경", "v3m_swap", "to-dl") + mi("지침으로 변경", "v3m_swap", "to-dr") + mi("장면으로 변경", "v3m_swap", "to-sc")
            + mi("위로 옮기기", "v3m_up") + mi("아래로 옮기기", "v3m_down") + mi("아래에 삽입", "v3m_ins")
            + "<hr>" + mi("삭제", "trash", "dg", attrs='data-a="del"'))
    return f'<div class="v4-pn va-2-menu va-2-bm" data-t="{t}"{" hidden" if hidden else ""}>{rows}</div>'


def speaker_menu(current="리안", hidden=False):
    def person(n):
        ck = ic("check", 16, 1.8) if n == current else ""
        return mi(n, attrs=f'data-who="{n}"', end=f'<span class="ck">{ck}</span>').replace('<span class="tx">', f'<span class="ico">{av(n, 24)}</span><span class="tx">', 1)
    rows = ('<div class="va-2-ml">이 장의 화자 · 최근 쓴 순</div>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<hr><div class="va-2-ml">인물</div>' + person("왕비 엘리너")
            + '<hr>' + mi("이름 없음", "v3m_noname", attrs='data-who=""') + mi("새 인물…", "v3m_padd"))
    return f'<div class="v4-pn va-2-menu va-2-spk"{" hidden" if hidden else ""}>{rows}</div>'


def composer(mode="dl", who="리안", ctx=None, text=None, spk=""):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="va-2-ctx">{ic("pen" if k == "edit" else "v3m_ins", 15, 1.5)}<b>{label}</b>{pill(act, attrs="data-a=ctx")}</div>'
    modes = "".join(pill(n, cls="on" if m == mode else "", attrs=f'data-m="{m}"') for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = f'<span>{text}<span class="cur"></span></span>' if text else f'<span class="pt">{ph}</span>'
    return (f'<div class="va-2-cp" data-m="{mode}">{spk}{c}<div class="va-2-mode">{modes}</div>'
            f'<div class="va-2-ir"><div class="va-2-slot"><span class="va-2-who" data-a="who">{av(who)}</span>'
            f'<span class="va-2-att">{ic("clip", 18, 1.5)}</span></div>'
            f'<div class="va-2-fd{" fo" if text else ""}" data-a="field"><div class="va-2-fi">{fd}</div></div>'
            f'<span class="va-2-send{" go" if text else ""}" data-a="send">{ic("v3m_send", 17, 1.5)}</span></div></div>')


def ms_v(inner):
    return f'<div class="v4-v v4-s va-2-v">{inner}</div>'


def ed_live():
    b = ms_v(topbar("사라진 은 식기", small="원고") + body() + composer("dl", "리안", spk=speaker_menu(hidden=True)))
    return fig(b, cls="va-2-ml1",
               label="① 장 편집기 — 대사 · 지침 · 장면 (눌러 보기)",
               sub="본문은 앱처럼 최신 블록이 아래. 대사 = 판 없는 자막(게임 대화 화면 문법 — 원고에만, 앱에 없는 「역할」은 넣지 않음), 지침 = 점선 테, 장면 = 반대 색 띠(어두움에선 아이보리 띠 + 먹 세리프). "
                   "아래 육각 알약 「대사 · 지침 · 장면」을 누르면 왼쪽 칸(화자 초상 → 문서 연결 클립 → 없음)과 입력칸 모양이 앱 그대로 바뀐다(칸 줄어듦 0.24초 = 앱 효과). "
                   "초상 = 화자 메뉴. 입력칸을 누르면 글이 차고 보내기가 보라로 켜짐 → 보내기를 누르면 새 블록이 아래에 0.24초 떠오르고 「저장 중 → 저장됨」 밑에 가는 선이 0.9초 퍼진다(앱 「저장 순간」 900ms를 괘선으로 다시 그림).")


def ed_menu():
    dlg = ('<div class="v4-dim" hidden></div><div class="v4-pn v4-dlg va-2-del" style="top:200px" hidden>'
           + band("블록을 삭제할까요?", sm=True)
           + f'<p class="d" data-pv>「{M3.preview(BLOCKS[2])}」</p><p class="d" style="margin-top:4px">삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.</p>'
           + '<div class="v4-acts">' + pill("취소", attrs="data-a=no") + pill("삭제", "dg", attrs="data-a=yes") + '</div></div>')
    tst = toast("블록을 삭제했어요", action="되돌리기", style="bottom:110px").replace('class="v4-toast"', 'class="v4-toast" hidden', 1)
    b = ms_v(topbar("사라진 은 식기", small="원고") + body(lift="b1") + composer("dl", "리안") + dlg + tst)
    return fig(b, cls="va-2-dm",
               label="② 블록을 길게 → 블록 메뉴 → 삭제 (눌러 보기)",
               sub="블록을 길게(0.45초) 누르면 살짝 들리고(1.01배 + 그림자) 그 자리에 남흑 판 메뉴가 0.16초 내려온다: 수정 · (지금 종류 빼고) ○○로 변경 · 위로 · 아래로 옮기기 · 아래에 삽입 · 괘선 · 삭제. "
                   "「삭제」 → 확인 창(붓질 띠 제목이 그어짐) → 「삭제」 → 괘선 사이 알림이 가운데서 양옆으로 그어지고 「되돌리기」. 메뉴 줄 46px. 짧게 누름은 앱처럼 아무 일 없음.")


def ed_speaker():
    b = ms_v(topbar("사라진 은 식기", small="원고") + body() + composer("dl", "리안", spk=speaker_menu()))
    return fig(b,
               label="③ 화자 초상을 누름 → 화자 메뉴",
               sub="초상 위로 남흑 판 메뉴(줄 46px): 「이 장의 화자 · 최근 쓴 순」 → 「인물」 → 이름 없음 · 새 인물…, 지금 화자에 ✓(앱 그대로 — 금 테로 바꾸지 않음). 지금 화자 고리 · 보내기는 앱 보라 그대로. 초상 없는 인물은 첫 글자.")


def ch_menu(i, n):
    return (f'<div class="v4-pn va-2-menu va-2-cm" hidden>'
            + mi("제목 수정", "pen") + mi("위로 옮기기", "v3m_up", "off" if i == 0 else "")
            + mi("아래로 옮기기", "v3m_down", "off" if i == n - 1 else "") + mi("보관", "v3m_box") + '</div>')


def ms_list():
    rows = "".join(f'<div class="va-2-ch"><span class="tx"><b>{t}</b><i>{s}</i></span><span class="mo" data-a="more">{ic("more", 18, 1.6)}</span>{ch_menu(i, len(CHAPTERS))}</div>'
                   for i, (t, s) in enumerate(CHAPTERS))
    b = ms_v(topbar("원고", lead="menu") + f'<div class="va-2-ls">{rows}</div>' + fab("새 장"))
    return fig(b, cls="va-2-cl",
               label="④ 원고 — 장 목록 (⋮ 눌러 보기)",
               sub="위 막대 ≡ · 「원고」 · 저장 상태(앱은 한 줄 제목이라 2단 머리의 위 줄을 비움 — 정해 주실 것). 장 줄 = 짙은 반투명 행 + 1px 회색 테, 세리프 제목 13.5px + 「블록 N · 마지막 줄」 두 줄 + ⋮ 38px. "
                   "⋮ → 제목 수정 · 위로(첫 줄은 끔 38%) · 아래로(끝 줄은 끔) · 보관. 「새 장」 = 떠 있는 아이보리 알약 44px.")


def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = ms_v(topbar("사라진 은 식기", small="원고") + body(sel="b5", cb=144)
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt))
    return fig(b, dark=False,
               label="⑤ 밝게 — 블록 메뉴 「수정」 뒤(수정 중)",
               sub="바탕 아이보리 종이 + 먹 글. 고친 블록 = 가는 금 테(#76685A, 앱은 보라 테 — 「고른 것 = 금 테」 문법). 장면 띠는 앱처럼 반대 색(먹 띠 + 아이보리 글). "
                   "입력 묶음 위 「수정 중」 + 취소, 입력칸에 그 블록 글 · 화자, 보내기 = 「수정 내용 저장」(보라). 커서는 정지 그림.")


def wide_ed():
    panel = ('<div class="va-2-pp"><div class="ph2"><small>프로젝트</small><b>은빛 궁전의 밤</b></div>'
             f'<div class="sq"><span>{ic("book", 17, 1.5)}</span><span>{ic("set", 17, 1.5)}</span><span>{ic("va2_staro", 16, 1.5)}</span></div>'
             f'<div class="va-2-find">{ic("search", 15, 1.5)}이 프로젝트 검색</div>'
             f'<div class="va-2-pi">{ic("v3m_dash", 16, 1.5)}개요</div>'
             f'<div class="va-2-pi v4-cur">{ic("v3m_note", 16, 1.5)}원고</div>'
             f'<div class="va-2-pi">{ic("nodes", 16, 1.5)}추리 보드</div>'
             f'<div class="va-2-pi">{ic("wiki", 16, 1.5)}위키</div>'
             f'<div class="va-2-pi">{ic("va2_staro", 16, 1.5)}즐겨찾기<span class="t">2</span></div>'
             '<div class="sc2"><div class="lb">장</div>'
             '<div class="va-2-pi"><span class="n">1</span>연회의 밤</div>'
             '<div class="va-2-pi v4-cur"><span class="n">2</span>사라진 은 식기<span class="w"><span class="va-2-dot"></span>쓰는 중</span></div>'
             '<div class="va-2-pi"><span class="n">3</span>동쪽 회랑</div>'
             '<div class="va-2-pi"><span class="n">4</span>집사의 알리바이</div>'
             '<div class="va-2-pi"><span class="n">5</span>왕비의 편지</div>'
             '<div class="lb">최근 위키 문서</div><div class="va-2-pi">실버리움</div><div class="va-2-pi">에드먼드 그레이</div></div>'
             f'<div class="ft"><div class="va-2-pi">{ic("v3m_tune", 16, 1.5)}앱 설정</div></div></div>')
    ins = "「" + M3.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="va-2-ed">' + topbar("사라진 은 식기", small="원고")
          + body(sel="b6", cb=144, style="top:50px;padding:0 16px 9px", start=BLOCKS[4][0])
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')
    return wfig(ms_v(panel + ed), h=500,
                label="⑥ 펼친 화면 — 프로젝트 패널 + 편집기 (아래에 삽입 · 지침)",
                sub="앱 그대로 넓은 창(840dp 이상)은 프로젝트 패널 280dp가 늘 보이고, 편집기 칸이 840dp보다 좁아 장 목록 칸은 없다. 패널 = 남흑 판 + 1px 테, 지금 자리(원고 · 지금 장)는 남청 판 + 왼쪽 세로 띠(앱 보라 막대 자리). "
                    "장 번호는 가는 세리프 숫자(회색). 「쓰는 중」 점은 앱 금 표식 그대로. 편집기: 「아래에 삽입」 기준 블록 금 테 · 「…」 아래에 삽입 중 + 끝내기 · 지침이라 왼쪽 칸은 문서 연결 클립.")


MS_JS = r"""<script>(()=>{
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const kick=(el,c='va-2-in')=>{if(!el)return;el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const CK='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>';
/* ① 종류 알약 · 화자 메뉴 · 입력 → 보내기 → 새 블록 · 저장 순간 */
document.querySelectorAll('.pf.va-2-ml1 .ph').forEach(ph=>{
  const cp=ph.querySelector('.va-2-cp'), menu=ph.querySelector('.va-2-spk'), fd=ph.querySelector('.va-2-fd'), fi=ph.querySelector('.va-2-fi'),
        who=ph.querySelector('.va-2-who'), send=ph.querySelector('.va-2-send'), bd=ph.querySelector('.va-2-bd'), sv=ph.querySelector('.va-2-sv');
  let cur='리안', typed=false, n=0;
  const SAMPLE={dl:'창틀의 은빛 얼룩부터 보죠.',dr:'리안이 창틀을 손끝으로 훑는다.',sc:'동쪽 회랑, 같은 날 아침'};
  const draw=()=>{fd.classList.toggle('fo',typed);send.classList.toggle('go',typed);
    fi.innerHTML=typed?`<span>${SAMPLE[cp.dataset.m]}<span class="cur"></span></span>`:`<span class="pt">${PH[cp.dataset.m](cur)}</span>`;};
  ph.addEventListener('click',e=>{
    const m=e.target.closest('.va-2-mode [data-m]'), w=e.target.closest('[data-who]'), a=e.target.closest('[data-a]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.va-2-mode .v4-pill').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;draw();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('[data-who] .ck').forEach(c=>c.innerHTML='');const ck=w.querySelector('.ck');if(ck)ck.innerHTML=CK;
      const av=w.querySelector('.va-2-av');who.innerHTML=av?av.outerHTML.replace(/width:24px;height:24px/,''):'<span class="va-2-av">?</span>';menu.hidden=true;draw();return;}
    if(a&&a.dataset.a==='who'&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)kick(menu);return;}
    if(a&&a.dataset.a==='field'){typed=true;menu.hidden=true;draw();return;}
    if(a&&a.dataset.a==='send'&&typed){
      const m=cp.dataset.m, t=SAMPLE[m], d=document.createElement('div');
      d.className='va-2-b va-2-new';
      if(m==='dl'){const av=who.querySelector('.va-2-av').outerHTML, role='';
        d.innerHTML=`<div class="va-2-dl">${av}<div class="cl"><span class="va-2-nm"><b>${cur||'이름 없음'}</b>${role?`<i>${role}</i>`:''}</span><div class="va-2-tx">${t}</div></div></div>`;}
      else d.innerHTML=m==='dr'?`<div class="va-2-dr">${t}</div>`:`<div class="va-2-sc">${t}</div>`;
      bd.appendChild(d);typed=false;draw();
      sv.lastChild.textContent='저장 중';sv.classList.remove('hit');
      setTimeout(()=>{sv.lastChild.textContent='저장됨';void sv.offsetWidth;sv.classList.add('hit');},420);
      if(++n>3) bd.querySelector('.va-2-b').remove();
      return;}
    if(!e.target.closest('.va-2-spk')) menu.hidden=true;
  });
});
/* ② 길게 = 블록 메뉴 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.va-2-dm .ph').forEach(ph=>{
  const bd=ph.querySelector('.va-2-bd'), dim=ph.querySelector('.v4-dim'), dlg=ph.querySelector('.va-2-del'), tst=ph.querySelector('.v4-toast');
  const tpl=document.createElement('div');
  tpl.innerHTML=`""" + block_menu("dl").replace("`", "") + r"""`;
  const menu=tpl.firstElementChild;
  let lifted=null, gone=null, timer=null;
  const place=b=>{const H=bd.clientHeight-4, h=menu.offsetHeight, bt=b.offsetTop, bh=b.offsetHeight;
    let t=bh+4; if(bt+bh+4+h>H) t=(bt-4-h>=0)?-4-h:Math.max(-bt,H-h-bt); menu.style.top=t+'px';};
  const close=()=>{menu.remove();bd.classList.remove('mo');if(lifted)lifted.classList.remove('lift');};
  const open=b=>{if(lifted)lifted.classList.remove('lift');lifted=b;b.classList.add('lift');b.appendChild(menu);menu.dataset.t=b.dataset.t;
    bd.classList.add('mo');place(b);kick(menu);};
  open(bd.querySelector('[data-id=b1]'));
  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.va-2-b');if(!b||e.target.closest('.va-2-bm'))return;clearTimeout(timer);timer=setTimeout(()=>open(b),450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>bd.addEventListener(t,()=>clearTimeout(timer)));
  bd.addEventListener('contextmenu',e=>e.preventDefault());
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'&&lifted){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」';menu.remove();bd.classList.remove('mo');dim.hidden=false;dlg.hidden=false;kick(dim);kick(dlg);return;}
    if(a&&a.dataset.a==='no'){dim.hidden=true;dlg.hidden=true;close();return;}
    if(a&&a.dataset.a==='yes'){dim.hidden=true;dlg.hidden=true;close();gone=lifted;gone.classList.add('gone');tst.hidden=false;kick(tst);clearTimeout(tst._t);tst._t=setTimeout(()=>{tst.hidden=true;},5000);return;}
    if(e.target.closest('.v4-toast .v4-pill')){if(gone)gone.classList.remove('gone');gone=null;tst.hidden=true;return;}
    if(e.target.closest('.va-2-bm')){close();return;}
    if(!e.target.closest('.va-2-b')) close();
  });
});
/* ④ ⋮ 메뉴 */
document.querySelectorAll('.pf.va-2-cl .ph').forEach(ph=>{
  ph.addEventListener('click',e=>{
    const mo=e.target.closest('[data-a=more]');
    ph.querySelectorAll('.va-2-cm').forEach(m=>{const on=!!(mo&&m.parentElement===mo.parentElement&&m.hidden);m.hidden=!on;if(on)kick(m);});
  });
});
})();</script>"""

MS_REF = [
    ("위 막대", "2단 머리 「원고」(작은 회색 세리프) / 「사라진 은 식기」(흰 세리프 15px) · 저장 상태 + 저장 순간 밑선", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "← · 장 제목(누르면 장 제목 수정) · 「원고」 · 저장 상태 · 저장 순간 900ms(Editor.kt 579–600). <b>순서</b>: 앱은 제목 아래 「원고」"),
    ("대사", "판 없는 자막: 초상 28px · 이름 세리프 11px · 글 12.5px(16sp)", "대화 자막 — 한 화면(원고에만)", "초상 36dp · 이름 · 글(Blocks.kt 178–184) 그대로 — 게임 자막의 「역할」은 앱에 없어 뺌"),
    ("지침", "점선 1px 테 · 글 11px 회색", "—", "점선 테 상자(Blocks.kt 185–190)"),
    ("장면", "반대 색 띠: 어두움 = 아이보리 #F4F1EA + 먹 세리프, 밝음 = 먹 + 아이보리 글", "읽는 것은 아이보리 종이 — 4(뽑기 기록 · 확률 · 상점 · 신문)", "반대 색 띠 Cv.colors.band(Blocks.kt 192–198)"),
    ("[[링크]]", "link #8FB2F2 / #3A4A8C 밑줄, 띠 위는 linkOnBand", "—", "링크 색 · 밑줄 · 누르면 그 문서"),
    ("블록 메뉴 · 화자 메뉴 · ⋮", "남흑 판 + 1px 테 + 줄 사이 괘선, 줄 46px, 삭제만 붉은 글, 끔 38%", "설정 행 · 확인 창 판 — 3+", "같은 항목 · 같은 순서(Editor.kt BlockMenu 642–668, Pickers.kt 55–100, Manuscript.kt 245–249)"),
    ("삭제 확인 · 알림", "남흑 창 + 붓질 띠 제목 / 괘선 사이 알림 + 「되돌리기」 먹 알약", "확인 창 · 도움말 창 — 5 / 토스트 · Connecting · 관찰 근접 — 4", "「블록을 삭제할까요?」(Editor.kt 538) · 「블록을 삭제했어요」 + 되돌리기(368)"),
    ("종류 고르기", "육각 알약 셋 38px, 고른 것 = 가는 금 테", "알약 — 5 / 금 테 — 5+", "대사 · 지침 · 장면(Composer.kt ModeBar 147)"),
    ("입력칸", "대사 = 육각 알약 · 지침 = 점선 · 장면 = 각진 굵은 테, 쓰는 중엔 테만 밝게(금 아님)", "알약 — 5", "모양이 모드를 따름 · 자리 글(Composer.kt 304–306)"),
    ("보내기 · 지금 화자", "보라 원 · 보라 고리(앱 accent 그대로)", "—", "Composer.kt 보내기 · 화자 고리"),
    ("고른 블록", "가는 금 테 1px(나타날 때 0.15초)", "대화 선택지 · 단서판 빈 칸 · 뽑기 배너 · 초상 줄 · 탭 — 5+", "앱은 보라 테 — <b>바꿈</b>"),
    ("장 목록", "짙은 반투명 행 + 1px 테(줄 58px) · 아이보리 알약 「새 장」", "설정 행 · 대화 선택지 · 의뢰 상세 — 3 / 알약 — 5", "제목 · 「블록 N · 마지막 줄」 · ⋮ · FAB 「새 장」(Manuscript.kt 72 · 198)"),
    ("펼친 화면 패널", "남흑 판 · 지금 자리 남청 판 + 세로 띠 · 장 번호 가는 세리프", "의뢰 목록 · 캐릭터 레일 · 일정 · 상점 탭 — 4 / 큰 숫자 — 7", "패널 280dp 늘 보임(Root.kt 287) · 순서 · 「쓰는 중」"),
    ("움직임", "시트 · 창 · 메뉴 · 알림이 나타날 때 붓질 띠 0.45초 · 괘선 0.3초가 그어짐 「(새 효과)」 · 새 블록 0.24초 떠오름", "—", "저장 순간 900ms(밑선으로 다시 그림) · 칸 줄어듦 0.24초 · 화자 고리 — 앱 효과 자리 그대로"),
]

MS_SPEC = [
    ("위 막대", "64dp(50px) · 앞 아이콘 칸 48dp · 위 줄 9px(11sp) 세리프 회색 · 제목 15px(19sp) 세리프", "—", "저장 순간 밑선: 가운데서 양옆 900ms, cubic-bezier(.2,0,0,1), 끝 45% 동안 사라짐"),
    ("대사 블록", "초상 36dp · 이름 14sp 세리프 · 글 16sp/1.55 · 블록 사이 9dp", "기본 · 들림(1.01배 + 그림자 · 1dp 테) · 고름(금 1dp 테)", "들림 150ms · 금 테 150ms"),
    ("육각 알약", "높이 48dp · 양 끝 14dp 뾰족 · 끝 마름모 5dp · 테 1dp", "기본 · 눌림(바탕 14% 밝게) · 고름(금 테) · 끔(38%) · 포커스(1.5dp 흰 테 2dp 바깥)", "—"),
    ("입력칸", "최소 46dp · 대사 육각 · 지침 점선 1dp · 장면 실선 2dp 각진", "빈 칸 · 쓰는 중(테 밝게) · 수정 중(위에 「수정 중」 줄)", "칸 모양 바뀜 즉시 · 왼쪽 칸 240ms(앱)"),
    ("메뉴", "폭 240dp · 줄 58dp(목록 줄 하한) · 아이콘 20dp · 줄 사이 1dp 괘선", "기본 · 눌림(옅은 면) · 끔 38% · 위험(붉은 글)", "0.16초 4dp 내려오며 나타남"),
    ("확인 창 · 알림", "창 좌우 여백 24dp · 제목 붓질 띠 19sp · 알림 괘선 1dp + 가운데 마름모 6dp", "—", "창 300ms 0.97→1 · 띠 450ms(150ms 늦게) · 괘선 260ms → 글 180ms"),
    ("동작 줄이기", "—", "—", "띠 · 괘선 · 떠오름 없음, 투명도 120ms만"),
]


def spec_table(rows):
    return ref_table(rows, head=("부품", "크기 · 글 (dp · sp)", "상태", "움직임 (ms · 이징)"))


SECTIONS = [
    {"id": "va-manuscript", "nav": "원고", "title": "원고 — 남흑 밤하늘 위 대화 자막",
     "lede": "장 편집기 · 장 목록의 블록 종류 · 입력 묶음 · 블록 메뉴 · 화자 메뉴 · ⋮ 메뉴는 지금 앱 그대로(3판 원고 모듈 구성). 겉만 변형 A로: 바탕 남흑, 위 막대 2단 머리, 메뉴 · 창 = 남흑 판 + 1px 테, 단추 = 육각 알약, 알림 = 괘선 사이. "
             "원고 본문에는 장식을 넣지 않았다 — 게임 대화 자막 문법(판 없음 · 이름 세리프)만 대사 머리에 쓴다(원고에만). 금은 고른 종류 알약 · 고친 블록 테, 보라는 보내기 · 지금 화자 고리(앱 자리).",
     "items": [ed_live(), ed_menu(), ed_speaker(), ms_list(), ed_light(), wide_ed()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + ref_table(MS_REF, head=REF_HEAD)
              + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(MS_SPEC)
              + '<p class="note v4-ref"><b>정해 주실 것</b> · ① 게임 자막의 「역할」은 앱 대사 블록에 없어 넣지 않았다. '
                '게임 자막은 이름이 금빛이지만 본문에 금이 줄마다 생겨 흰 세리프로 두었다. ② 2단 머리는 앱 순서(제목 위 · 「원고」 아래)와 반대다. ③ 장 목록처럼 앱 제목이 한 줄인 화면은 위 줄을 비웠다 — 프로젝트 이름을 넣으면 앱에 없는 글이 하나 는다.</p>'
              + MS_JS},
]


# ═══════════════════════════════════════════════ 부품 상태 판(세부) ═══════════════════════════════════════════════
CSS += r"""
/* 부품 상태 판 — 한 부품의 상태를 한 줄에 */
.pf.va-2-sf{width:auto}
.va-2-stg{width:640px;box-sizing:border-box;padding:14px 16px 6px;background:linear-gradient(180deg,#1b1c2a,#16171f);border-radius:14px}
.va-2-stg.lt{background:#F4F1EA}
.va-2-sr{display:grid;grid-template-columns:86px 1fr;gap:10px;align-items:center;padding:9px 0;border-top:1px solid rgba(238,238,238,.08)}
.va-2-stg.lt .va-2-sr{border-color:rgba(32,32,32,.1)}
.va-2-sr:first-child{border-top:0}
.va-2-sr>b{font:400 11px/1.3 var(--fs);color:var(--v4-t2)}
.va-2-sc2{display:flex;flex-wrap:wrap;gap:12px 14px;align-items:flex-end}
.va-2-cell{display:flex;flex-direction:column;gap:5px;align-items:flex-start;position:relative}
.va-2-cell>i{font-style:normal;font-size:9px;color:var(--v4-t3)}
.va-2-v .pr-d.v4-pill>span{background:color-mix(in srgb,var(--f) 86%,var(--t))}
.va-2-v .pr-d.va-2-mi,.va-2-v .pr-d.va-2-ac:not(.pr),.va-2-v .pr-d.va-2-ch{background:var(--va2-press)}
.va-2-v .fo-d{outline:1.5px solid var(--v4-t1);outline-offset:2px}
/* 불러오는 중 — 괘선 위로 짧은 빛이 지나감(기능 표시라 도는 동안만). 동작 줄이기면 멈춘 선 + 글 */
.va-2-load{display:flex;flex-direction:column;align-items:center;gap:7px;font-size:9.5px;color:var(--v4-t2)}
.va-2-load .ln{position:relative;width:120px;height:1px;background:var(--v4-ln2);overflow:hidden}
.va-2-load .ln::before{content:"";position:absolute;top:0;left:-40px;width:40px;height:1px;background:linear-gradient(90deg,transparent,var(--v4-t1),transparent);animation:va2-scan 1.2s cubic-bezier(.4,0,.2,1) infinite}
.va-2-load .ln::after{content:"";position:absolute;left:50%;top:-2px;width:5px;height:5px;margin-left:-2.5px;background:var(--v4-t2);transform:rotate(45deg)}
.va-2-load .lnw{position:relative;padding:2px 0}
@keyframes va2-scan{from{left:-40px}to{left:120px}}
body.rm .va-2-load .ln::before{animation:none;display:none}
@media (prefers-reduced-motion:reduce){.va-2-load .ln::before{animation:none;display:none}}
"""


def states_fig(rows, label, sub="", light=False):
    body = "".join(f'<div class="va-2-sr"><b>{name}</b><div class="va-2-sc2">'
                   + "".join(f'<div class="va-2-cell">{h}<i>{st}</i></div>' for st, h in cells) + '</div></div>'
                   for name, cells in rows)
    cap = f'<figcaption><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption>'
    return (f'<figure class="pf va-2-sf"><div class="va-2-stg{" lt" if light else ""}"><div class="v4-v va-2-v{" lt" if light else ""}" '
            f'style="position:relative">{body}</div></div>{cap}</figure>')


def loading(text="불러오는 중"):
    return f'<div class="va-2-load"><span class="lnw"><span class="ln" style="display:block"></span></span>{text}</div>'


def ms_states():
    def fieldbox(mode, txt=None, w=170):
        fd = f'<span>{txt}<span class="cur"></span></span>' if txt else f'<span class="pt">{PH[mode].format(who="리안")}</span>'
        return (f'<div class="va-2-cp" data-m="{mode}" style="position:relative;border:0;padding:0;background:none;width:{w}px">'
                f'<div class="va-2-fd{" fo" if txt else ""}"><div class="va-2-fi">{fd}</div></div></div>')
    send = lambda on: f'<span class="va-2-send{" go" if on else ""}" style="margin:0">{ic("v3m_send", 17, 1.5)}</span>'
    blk = lambda cls: f'<div style="width:190px">{block(BLOCKS[6], cls)}</div>'
    rows = [
        ("육각 알약", [("기본", pill("대사")), ("눌림", pill("대사", cls="pr-d")), ("고름(금 테)", pill("대사", cls="on")),
                     ("끔 38%", pill("대사", cls="off")), ("포커스", pill("대사", cls="fo-d")), ("주(아이보리)", pill("만들기", "pr")), ("위험", pill("삭제", "dg"))]),
        ("입력칸", [("대사 · 빈 칸", fieldbox("dl")), ("대사 · 쓰는 중", fieldbox("dl", "창틀부터 보죠.")),
                   ("지침", fieldbox("dr", w=150)), ("장면", fieldbox("sc", w=130))]),
        ("보내기", [("끔", send(False)), ("켜짐(보라)", send(True))]),
        ("블록", [("기본", blk("")), ("들림", blk("lift")), ("고름 · 수정 중", blk("on"))]),
        ("메뉴 줄", [("기본", f'<div style="width:150px">{mi("위로 옮기기", "v3m_up")}</div>'), ("눌림", f'<div style="width:150px">{mi("위로 옮기기", "v3m_up", "pr-d")}</div>'),
                    ("끔", f'<div style="width:150px">{mi("위로 옮기기", "v3m_up", "off")}</div>'), ("위험", f'<div style="width:150px">{mi("삭제", "trash", "dg")}</div>')]),
        ("저장 상태", [("저장됨", topbar_sv("저장됨")), ("저장 중", topbar_sv("저장 중")), ("저장 실패(오류)", topbar_sv("저장 실패"))]),
        ("알림", [("괘선 사이", f'<div style="width:270px">{toast("블록을 삭제했어요", action="되돌리기", cls="static")}</div>')]),
        ("장 목록", [("비어 있음(Manuscript.kt 112–114)", '<div style="width:250px">' + empty("v3m_note", "아직 장이 없어요", "오른쪽 아래 +를 눌러 첫 장을 쓰세요. 장 제목은 나중에 언제든 수정할 수 있어요.") + '</div>'),
                    ("(새 효과) 불러오는 중", loading())]),
    ]
    return states_fig(rows, "⑦ 부품 상태 — 원고",
                      "기본 · 눌림 · 고름 · 끔 · 포커스 · 오류를 한 줄씩. 눌림 = 바탕 14% 밝게(테 그대로), 고름 = 가는 금 테, 끔 = 38% 투명. "
                      "오류는 원고에선 위 막대 「저장 실패」(앱 Components.kt 315, error 색) 하나뿐이다.")


def topbar_sv(save):
    sic = {"저장 중": "va2_sync", "저장 실패": "va2_err"}.get(save, "v3m_cloud")
    return f'<span class="va-2-sv{" er" if save == "저장 실패" else ""}" style="padding:0">{ic(sic, 13, 1.5)}<span>{save}</span></span>'


def ms_states_light():
    rows = [
        ("육각 알약", [("기본", pill("대사")), ("눌림", pill("대사", cls="pr-d")), ("고름(금 테)", pill("대사", cls="on")), ("끔", pill("대사", cls="off")),
                     ("주(먹)", pill("만들기", "pr")), ("위험", pill("삭제", "dg"))]),
        ("메뉴 줄", [("기본", f'<div style="width:140px">{mi("위로 옮기기", "v3m_up")}</div>'), ("눌림", f'<div style="width:140px">{mi("위로 옮기기", "v3m_up", "pr-d")}</div>'),
                    ("끔", f'<div style="width:140px">{mi("위로 옮기기", "v3m_up", "off")}</div>'), ("위험", f'<div style="width:120px">{mi("삭제", "trash", "dg")}</div>')]),
        ("블록", [("고름 · 수정 중", f'<div style="width:190px">{block(BLOCKS[6], "on")}</div>'), ("장면 띠(반대 색)", f'<div style="width:190px">{block(BLOCKS[3])}</div>')]),
        ("저장 상태", [("저장됨", topbar_sv("저장됨")), ("저장 중", topbar_sv("저장 중")), ("저장 실패(오류)", topbar_sv("저장 실패"))]),
    ]
    return states_fig(rows, "⑧ 부품 상태 — 원고 · 밝게", "밝게에서는 주 알약이 먹 면 + 아이보리 글로 뒤집히고, 금 = #76685A, 보조 글 #6b6b6b(아이보리 위 4.7:1 — 키트 #7a7a7a 3.8:1을 이 모듈에서 올림).", light=True)


SECTIONS[0]["items"] += [ms_states(), ms_states_light()]


# ═══════════════════════════════════════════════ 추리 보드 ═══════════════════════════════════════════════
CSS += r"""
/* ═════════════ 추리 보드 — 판 바탕은 이 변형의 남흑. 단서판 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 여기서만 ═════════════ */
.va-2-brd{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.va-2-cv{position:absolute;left:0;top:0;width:300px;height:546px}
.va-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.va-2-ln .dt{fill:none;stroke:var(--v4-t3);stroke-width:1.1;stroke-dasharray:1.6 2.4}
.va-2-ln circle{fill:var(--va2-board);stroke:var(--v4-t2);stroke-width:1}
.va-2-ln .pulse{fill:none;stroke:var(--v4-t1);stroke-width:1;opacity:0}
.va-2-ln .pulse.go{animation:va2-pulse .34s cubic-bezier(.2,0,0,1) both}
@keyframes va2-pulse{from{r:2.8;opacity:1}to{r:9;opacity:0}}
body.rm .va-2-ln .pulse.go{animation:none}
.va-2-eg{position:absolute;transform:translate(-50%,-50%);font-size:9px;line-height:1;color:var(--va2-link);background:var(--va2-board);border:1px solid var(--v4-ln);padding:3px 6px;white-space:nowrap;pointer-events:none}
.va-2-eg.v{transform:translate(4px,-50%)}
.va-2-eg.new{animation:va2-fade .18s both}
/* 노드 — 찢긴 종이 / 흰 테 사진 */
.va-2-nd{position:absolute;cursor:pointer;touch-action:none}
.va-2-nd .pp{position:absolute;inset:0;background:var(--va2-paper);color:#202020;padding:9px 10px 8px;box-sizing:border-box;font-size:11px;line-height:1.45;
  filter:drop-shadow(0 1px 1px rgba(0,0,0,.5)) drop-shadow(0 3px 6px rgba(0,0,0,.28))}
.va-2-nd .pp .k{display:block;font:400 9px var(--fsr);color:#646464;letter-spacing:.04em;margin-bottom:2px}
.va-2-nd .pp b{display:block;font:400 12px/1.3 var(--fsr);color:#202020;margin-bottom:1px}
.va-2-nd .fr{position:absolute;inset:0;background:#EDEBE6;padding:4px 4px 0;box-sizing:border-box;box-shadow:0 1px 2px rgba(0,0,0,.4),0 4px 8px rgba(0,0,0,.25)}
.va-2-nd .fr svg.art{display:block}
.va-2-nd .fr .cp{display:flex;align-items:baseline;gap:5px;padding:4px 2px 0;font:400 11px/1.3 var(--fsr);color:#202020;white-space:nowrap;overflow:hidden}
.va-2-nd .fr .cp i{font:normal 9px var(--fs);color:#646464}
.va-2-nd::after{content:"";position:absolute;inset:-4px;box-shadow:0 0 0 1px transparent;pointer-events:none;transition:box-shadow .15s}
.va-2-nd.on::after{box-shadow:0 0 0 1px var(--v4-gold)}
.va-2-nd.miss .pp{background:none;border:1px dashed var(--v4-ln2);color:var(--v4-t3);filter:none;display:flex;align-items:center;gap:6px}
.ph.lt .va-2-nd .pp{filter:drop-shadow(0 0 .5px rgba(0,0,0,.35)) drop-shadow(0 2px 4px rgba(0,0,0,.12))}
.ph.lt .va-2-nd .fr{box-shadow:0 0 0 .5px rgba(0,0,0,.25),0 2px 5px rgba(0,0,0,.12)}
/* 맞추기 · 없는 문서 정리 줄 */
.va-2-fit{position:absolute;right:10px;top:8px;z-index:2}
/* 고른 노드의 아래 막대 */
.va-2-sb{left:10px!important;right:10px;bottom:10px;padding:7px 7px 7px;box-shadow:0 10px 24px rgba(0,0,0,.45)}
.ph.lt .va-2-sb{box-shadow:0 8px 20px rgba(0,0,0,.14)}
.va-2-sb .hd{font-size:11px;color:var(--v4-t1);padding:1px 4px 6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-2-sb .rw{display:flex;gap:4px}
.va-2-ac{flex:1;min-width:0;min-height:46px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;border:1px solid var(--v4-ln);background:var(--v4-row);color:var(--v4-t1);font-size:9.5px;cursor:pointer;box-sizing:border-box;white-space:nowrap}
.va-2-ac:active{background:var(--va2-press)}
.va-2-ac.pr{background:var(--v4-ivory);border-color:var(--v4-ivory);color:#202020}
.ph.lt .va-2-ac.pr,.va-2-v.lt .va-2-ac.pr{background:#202020;border-color:#202020;color:#F4F1EA}
.va-2-ac.off{opacity:.38;pointer-events:none}
/* 연결 안내 — 괘선 사이 + 가운데 마름모는 앱 보라(「지금 · 나의 동작」) */
.va-2-v .va-2-lh{top:82px;bottom:auto;left:10px;right:10px}
.va-2-lh .rl::after{background:var(--va2-acc)}
/* 상태 */
.va-2-bl .va-2-sb,.va-2-bl .va-2-lh,.va-2-bl .va-2-lsh,.va-2-bl .va-2-bdim{display:none}
.va-2-bl.picked .va-2-sb{display:block}
.va-2-bl.picked .va-2-fab,.va-2-bl.linking .va-2-fab,.va-2-bl.asking .va-2-fab,.va-2-bl.moment .va-2-fab{display:none}
.va-2-bl.linking .va-2-lh{display:flex}
.va-2-bl.linking .va-2-fit,.va-2-bl.asking .va-2-fit,.va-2-bl.moment .va-2-fit{display:none}
.va-2-bl.asking .va-2-lsh,.va-2-bl.asking .va-2-bdim{display:block}
/* 관계 연결 시트 */
.va-2-lsh .pair{display:flex;align-items:center;gap:8px;margin-top:10px;font:400 13px var(--fsr);color:var(--v4-t1)}
.va-2-lsh .pair i{font-style:normal;color:var(--v4-t3)}
.va-2-lsh .q{font-size:10.5px;line-height:1.55;color:var(--v4-t2);margin:4px 0 14px;white-space:pre-line}
.va-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
/* 고르기 시트 */
.va-2-pick{top:88px;display:flex;flex-direction:column;padding-bottom:10px!important}
.va-2-pick .lst{flex:1;min-height:0;overflow-y:auto;scrollbar-width:none;margin:6px -16px 0;padding:0 16px}
.va-2-pick .lst::-webkit-scrollbar{display:none}
.va-2-pk{display:flex;align-items:center;gap:10px;min-height:46px;cursor:pointer}
.va-2-pk:active{background:var(--va2-press)}
.va-2-pk .ico{color:var(--v4-t2);display:grid;place-items:center;flex:none}
.va-2-pk .tx{flex:1;min-width:0;font-size:12px;color:var(--v4-t1)}
.va-2-pk .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3)}
.va-2-cb{width:16px;height:16px;border:1.5px solid var(--v4-t2);box-sizing:border-box;flex:none;display:grid;place-items:center;color:transparent}
.va-2-pk.on .va-2-cb{background:var(--v4-ivory);border-color:var(--v4-ivory);color:#202020}
.ph.lt .va-2-pk.on .va-2-cb{background:#202020;border-color:#202020;color:#F4F1EA}
.va-2-pick .va-2-lbl{margin:8px 0 0}
/* 목록으로 보기 */
.va-2-nl{position:absolute;left:0;right:0;top:74px;bottom:0;padding:4px 10px 0;overflow:hidden}
.va-2-nl .va-2-lbl{margin:8px 2px 5px}
.va-2-nl .v4-row{margin-top:4px}
.va-2-nl .th{width:28px;height:28px;flex:none;border:1px solid var(--v4-ln2);overflow:hidden;line-height:0}
.va-2-rel{display:flex;align-items:center;gap:5px;font-size:10px;color:var(--v4-t2);padding:4px 0 2px 46px}
.va-2-rel b{font-weight:400;color:var(--va2-link)}
/* 넓은 화면 오른쪽 칸 */
.va-2-side{position:absolute;right:0;top:50px;bottom:0;width:224px;background:var(--v4-pn);border-left:1px solid var(--v4-ln2);padding:14px 12px;box-sizing:border-box}
.va-2-side .sh{display:flex;gap:10px;align-items:center;margin-bottom:12px}
.va-2-side .sh .ico{color:var(--v4-t2)}
.va-2-side .sh b{display:block;font:400 17px/1.25 var(--fsr);color:var(--v4-t1)}
.va-2-side .sh small{display:block;font-size:9.5px;color:var(--v4-t3)}
.va-2-side .acol{display:grid;gap:6px}
.va-2-side .acol .v4-pill>span{justify-content:flex-start;padding-left:22px}
.va-2-cn{display:flex;align-items:center;gap:6px;min-height:38px;border-top:1px solid var(--v4-ln);font-size:11px}
.va-2-cn .ar{color:var(--v4-t3);width:14px}
.va-2-cn .n{flex:1;font:400 12px var(--fsr);color:var(--v4-t1)}
.va-2-cn .l{font-size:9.5px;color:var(--va2-link)}
.va-2-cn .ed{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2)}
"""

# 3판 배치를 좌우로 조금 벌렸다(선 위 관계 이름표가 노드에 걸리지 않게). 내용은 같다.
CARDS = [("c1", "note", 10, 52, 120, 90), ("c2", "photo", 172, 48, 118, "butler", "에드먼드 그레이", "인물"),
         ("c3", "photo", 10, 196, 118, "cabinet", "식기장", "장소"), ("c4", "note", 168, 214, 122, 74),
         ("c5", "photo", 172, 352, 118, "detective", "리안", "인물"), ("c6", "note", 10, 368, 120, 80)]
SEGS = [(130, 96, 172, 96, "용의"), (69, 142, 69, 196, "현장"), (128, 252, 168, 252, "발견"), (230, 288, 230, 352, "조사")]
NEWSEG = (130, 408, 172, 408, "원인")

NODE_META = {"c1": ("은 식기 도난", "사건"), "c2": ("에드먼드 그레이", "인물"), "c3": ("식기장", "장소"),
             "c4": ("자물쇠는 처음부터 잠겨 있었다.", "메모"), "c5": ("리안", "인물"), "c6": ("실버리움", "용어")}
NOTE_BODY = {"c1": ("사건", "은 식기 도난", "연회 다음 날 아침, 은 식기 넷이 사라졌다."),
             "c4": ("메모", None, "자물쇠는 처음부터 잠겨 있었다."),
             "c6": ("용어", "실버리움", "녹으면 틈으로 스미는 은.")}


def node_geo(c):
    if c[1] == "note":
        _, _, x, y, w, h = c[:6]
    else:
        _, _, x, y, w = c[:5]
        h = int(w * .75) + 26
    return x, y, w, h


def node(c, on=False):
    cid = c[0]
    x, y, w, h = node_geo(c)
    title, kind = NODE_META[cid]
    if c[1] == "note":
        k, t, tx = NOTE_BODY[cid]
        seed = int(cid[1]) + 2
        inner = (f'<div class="pp" style="clip-path:{torn_clip(14, 1.8, seed, "all")}"><span class="k">{k}</span>'
                 f'{f"<b>{t}</b>" if t else ""}{tx}</div>')
    else:
        inner = f'<div class="fr">{art(c[5], w - 8, int(w * .75))}<span class="cp">{c[6]}<i>{c[7]}</i></span></div>'
    return (f'<div class="va-2-nd{" on" if on else ""}" data-id="{cid}" data-t="{title}" data-k="{kind}" '
            f'style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>')


def edges_svg(segs, w=300, h=546):
    out = []
    for (x1, y1, x2, y2, _) in segs:
        d = f"M{x1} {y1}" + (f"H{x2}" if y1 == y2 else (f"V{y2}" if x1 == x2 else f"H{(x1 + x2) // 2}V{y2}H{x2}"))
        out.append(f'<path class="dt" d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.8"/><circle cx="{x2}" cy="{y2}" r="2.8"/>')
    return f'<svg class="va-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}<g class="nw"></g></svg>'


def edge_labels(segs):
    out = []
    for (x1, y1, x2, y2, lab) in segs:
        if not lab:
            continue
        v = x1 == x2
        out.append(f'<span class="va-2-eg{" v" if v else ""}" style="left:{(x1 + x2) / 2}px;top:{(y1 + y2) / 2}px">{lab}</span>')
    return "".join(out)


def canvas(on=None, extra_segs=()):
    segs = list(SEGS) + list(extra_segs)
    return ('<div class="va-2-cv">' + edges_svg(segs) + edge_labels(segs)
            + "".join(node(c, c[0] == on) for c in CARDS) + '</div>')


def fit_btn():
    return pill("맞추기", icon="va2_fit", cls="va-2-fit")


def board_top(list_on=False):
    return topbar("추리 보드", lead="menu", right=(("va2_hub" if list_on else "va2_list"),))


def actions(title, kind, text_node=False, link_on=True):
    cells = [("편집" if text_node else "열기", "pen" if text_node else "open", "", "open"), ("연결", "link", "pr" if link_on else "pr off", "link"),
             ("각주 달기", "sup", "", "fn"), ("분기 추가", "branch", "", "br"), ("삭제", "trash", "", "del")]
    c = "".join(f'<span class="va-2-ac {k}" data-b="{a}">{ic(i, 16, 1.5)}{n}</span>' for n, i, k, a in cells)
    return f'<div class="v4-pn va-2-sb"><div class="hd">{title} · {kind}</div><div class="rw">{c}</div></div>'


def label_sheet(a="실버리움", b="리안"):
    chips = "".join(pill(s, cls="sm", attrs=f'data-rel="{s}"') for s in ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"])
    return ('<div class="v4-dim va-2-bdim"></div><div class="v4-pn v4-sheet va-2-sh va-2-lsh"><span class="hdl"></span>'
            + band("관계 연결")
            + f'<div class="pair"><span data-from>{a}</span><i>→</i><span data-to>{b}</span></div>'
            + f'<div class="q" data-q>{a}에게 {b}은…\n위키 문서의 「관계」에도 같이 저장돼요.</div>'
            + '<div class="v4-in" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="cur"></span><span class="ph0">예: 스승</span></div>'
            + f'<div class="va-2-chips">{chips}</div>'
            + f'<div class="va-2-foot">{pill("이름 없이 연결", attrs="data-b=bare")}{pill("저장", "pr", attrs="data-b=save")}</div></div>')


def bv(inner, cls=""):
    return f'<div class="v4-v v4-s va-2-v{(" " + cls) if cls else ""}">{inner}</div>'


def board_live():
    body = bv(board_top() + '<div class="va-2-brd">' + canvas() + fit_btn() + '</div>'
              + fab("노드 추가") + actions("실버리움", "용어")
              + toast("「실버리움」과 연결할 노드를 누르세요", action="취소", cls="va-2-lh")
              + label_sheet(), "va-2-bl")
    return fig(body, cls="va-2-blive",
               label="① 추리 보드 — 고르기 · 연결 · 관계 연결 (눌러 보기)",
               sub="노드를 누르면 가는 금 테(고른 것) + 아래 막대(열기 · 연결 · 각주 달기 · 분기 추가 · 삭제 — 메모는 「편집」), 떠 있는 「노드 추가」는 앱처럼 자리를 내준다. "
                   "「연결」 → 위에 괘선 사이 안내 + 취소(가운데 마름모만 앱 보라 — 앱 안내 띠의 보라 테 자리) → 다른 노드를 누르면 점선이 0.6초 그어지고 끝 점에 고리가 퍼진다(앱 「은 줄」 900ms 자리를 이 변형 선으로) → "
                   "「관계 연결」 시트(붓질 띠 제목). 칩을 누르면 칸이 채워지고 「저장」 → 선 위 관계 이름표. 빈 곳 = 처음으로.")


def board_add():
    rows_ = (row_("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 6)", "file")
             + row_("메모", "자유롭게 적는 글 상자", "note") + row_("분기", "이야기가 갈라지는 자리", "branch"))
    body = bv(board_top() + '<div class="va-2-brd">' + canvas() + fit_btn() + '</div>' + fab("노드 추가")
              + '<div class="v4-dim"></div>'
              + f'<div class="v4-pn v4-sheet va-2-sh va-2-a"><span class="hdl"></span>{band("노드 추가")}<div style="margin-top:12px">{rows_}</div></div>')
    return fig(body, cls="mv",
               label="② 「노드 추가」 → 시트",
               sub="떠 있는 아이보리 알약(앱 FAB 자리) → 남흑 시트가 0.45초 올라오고 제목 뒤 붓질 띠가 0.45초 그어진다. 줄 = 짙은 반투명 행 + 1px 테 52px. 글 · 순서는 앱 그대로(Dialogs.kt AddSheet 195–230). " + replay())


def row_(title, sub, icon, cls=""):
    return (f'<div class="v4-row{(" " + cls) if cls else ""}" style="min-height:52px"><span class="ico">{ic(icon, 18, 1.5)}</span>'
            f'<span class="tx">{title}<i>{sub}</i></span></div>')


PICK = [("원고", [("연회의 밤", "장", "v3m_note", False), ("왕비의 편지", "장", "v3m_note", False)]),
        ("인물", [("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person", True), ("왕비 엘리너", "연회를 연 왕비.", "person", False)]),
        ("세력", [("궁전 시종단", "궁전 살림을 맡은 시종들.", "shield", False)]),
        ("장소", [("동쪽 회랑", "식기장으로 이어지는 복도.", "place", True)])]


def board_pick():
    lst = ""
    for g, items in PICK:
        lst += f'<div class="va-2-lbl">{g}</div>'
        for t, s, i, on in items:
            lst += (f'<div class="va-2-pk{" on" if on else ""}" data-pk><span class="va-2-cb">{ic("check", 12, 2.2)}</span>'
                    f'<span class="ico">{ic(i, 16, 1.5)}</span><span class="tx">{t}<i>{s}</i></span></div>')
    sheet = ('<div class="v4-pn v4-sheet va-2-sh va-2-pick">'
             f'<div class="va-2-hd">{band("문서 노드")}{pill("전체 선택", cls="tx", attrs="data-b=all")}</div>'
             f'<div class="va-2-find" style="margin-top:8px">{ic("search", 15, 1.5)}문서 이름 검색</div>'
             f'<div class="lst">{lst}</div>'
             f'<div class="va-2-foot">{pill("취소")}{pill("2개 추가", "pr", attrs="data-b=add")}</div></div>')
    body = bv(board_top() + '<div class="va-2-brd">' + canvas() + '</div><div class="v4-dim"></div>' + sheet)
    return fig(body, cls="va-2-bpick",
               label="③ 문서 노드 — 분류별로 골라 한 번에 (눌러 보기)",
               sub="제목 「문서 노드」 + 「전체 선택 ↔ 선택 해제」, 찾기 칸 「문서 이름 검색」, 원고 · 분류마다 작은 머리 + 줄 46px(앞 고름 칸 · 아이콘 · 제목 · 한 줄 설명). "
                   "고름 칸 = 아이보리 면 + 먹 ✓(앱은 보라 — 주 단추와 같은 아이보리로). 아래 「N개 추가」는 고른 수를 따르고 0이면 「추가」 끔. 앱 그대로(Dialogs.kt DocPickerSheet 233–318).")


def board_list():
    def nrow(t, s, kind=None, ico=None, rels=()):
        th = f'<span class="th">{art(kind, 28, 28)}</span>' if kind else f'<span class="ico">{ic(ico, 17, 1.5)}</span>'
        r = f'<div class="v4-row">{th}<span class="tx">{t}<i>{s}</i></span></div>'
        return r + "".join(f'<div class="va-2-rel">→ <b>{rel}</b> → {tg}</div>' for rel, tg in rels)
    lst = ('<div class="va-2-nl"><div class="va-2-lbl">문서 5</div>'
           + nrow("은 식기 도난", "사건", ico="event", rels=[])
           + nrow("에드먼드 그레이", "인물", kind="butler", rels=[("용의", "은 식기 도난")])
           + nrow("식기장", "장소", kind="cabinet", rels=[("현장", "은 식기 도난"), ("발견", "자물쇠 메모")])
           + nrow("리안", "인물", kind="detective")
           + nrow("실버리움", "용어", ico="term")
           + '<div class="va-2-lbl">메모 1</div>' + nrow("자물쇠는 처음부터 잠겨 있었다.", "메모", ico="note", rels=[("조사", "리안")])
           + '</div>')
    body = bv(board_top(list_on=True) + lst + fab("노드 추가"))
    return fig(body, label="④ 목록으로 보기 — 같은 노드 · 같은 연결",
               sub="위 막대 오른쪽 아이콘으로 바꿈(앱: 「목록으로 보기 ↔ 캔버스로 보기」, NodesScreen.kt 451–456). 묶음 머리 + 짙은 반투명 행 + 그 아래 「→ 관계 → 상대」 줄, 관계 이름은 앱 link 색. "
                   "목록 쪽은 단서판 부품을 쓰지 않는다(읽기용).")


def board_light():
    body = bv(board_top() + '<div class="va-2-brd">' + canvas(on="c3") + fit_btn() + '</div>' + actions("식기장", "장소"))
    return fig(body, dark=False, label="⑤ 밝게 — 「식기장」을 고른 판",
               sub="판 = 아이보리 #F4F1EA, 종이 노드는 #FCFCFC + 아주 옅은 그림자로 떠 보이게, 사진 흰 테 그대로. 고른 테 = 금 #76685A, 주 칸 「연결」 = 먹 면 + 아이보리 글(밝게에서 뒤집음). 게임 단서판엔 밝은 판이 없다.")


def wide_board():
    side = ('<div class="va-2-side"><div class="sh"><span class="ico">' + ic("term", 24, 1.3) + '</span><span><b>실버리움</b><small>용어</small></span></div>'
            '<div class="acol">' + pill("열기", icon="open", cls="wd") + pill("연결", "pr", icon="link", cls="wd") + pill("각주 달기", icon="sup", cls="wd")
            + pill("분기 추가", icon="branch", cls="wd") + pill("삭제", icon="trash", cls="wd") + '</div>'
            '<div class="va-2-lbl" style="margin-top:14px">연결 1</div>'
            '<div class="va-2-cn"><span class="ar">→</span><span class="n">리안</span><span class="l">원인</span><span class="ed">' + ic("pen", 14, 1.5) + '</span></div></div>')
    cv = ('<div class="va-2-brd" style="top:50px;right:224px">'
          '<div style="position:absolute;left:40px;top:-8px;transform:scale(.8);transform-origin:0 0">'
          + canvas(on="c6", extra_segs=[NEWSEG]) + '</div>'
          + fit_btn() + fab("노드 추가").replace('class="v4-pill pr va-2-fab"', 'class="v4-pill pr va-2-fab" style="bottom:14px"', 1) + '</div>')
    body = bv(topbar("추리 보드", lead=None, right=("va2_list",)) + cv + side)
    return wfig(body, h=460, label="⑥ 펼친 화면 — 판 + 오른쪽 칸",
                sub="앱 그대로 왼쪽 패널은 늘 보이고(이 그림에선 생략) 고른 노드는 오른쪽 칸에: 아이콘 · 제목 · 종류 → 할 일 다섯(주 「연결」 = 아이보리 알약, 나머지 먹 알약) → 「연결 N」 줄(→ · 상대 · link 색 관계 이름 · 수정). "
                    "넓은 화면에서는 「노드 추가」가 늘 보인다(NodesScreen.kt 460–465, SidePane 788–857). 판은 80% 확대로 그렸다 — 판 위 글 크기는 사용자가 고른 확대 배율을 따른다(앱 그대로).")


def board_empty():
    acts = pill("문서로 시작", "pr")
    body = bv(board_top() + '<div class="va-2-brd" style="display:flex;align-items:center;justify-content:center;padding-bottom:60px">'
              + empty("nodes", "빈 추리 보드예요",
                      "문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요. 빈 곳을 길게 누르면 메모를 붙일 수 있어요.", acts)
              + '</div>' + fab("노드 추가"))
    return fig(body, label="⑦ 빈 추리 보드 — 비어 있음",
               sub="가는 선 아이콘 + 명조 한 줄 + 다음 안내(신문 「소식 없음」) + 아이보리 알약 「문서로 시작」. 글은 앱 그대로(NodesScreen.kt EmptyHint 684–703). 「노드 추가」도 앱처럼 보인다(주 단추 둘 — 앱 그대로).")


def board_states():
    def nd(c, cls=""):
        x, y, w, h = node_geo(c)
        h_ = node(c).replace(f'style="left:{x}px;top:{y}px;', 'style="position:relative;left:0;top:0;', 1)
        if cls:
            h_ = h_.replace('class="va-2-nd"', f'class="va-2-nd {cls}"', 1)
        return h_
    miss = ('<div class="va-2-nd miss" style="position:relative;width:118px;height:44px"><div class="pp">'
            + ic("va2_linkoff", 15, 1.5) + '없는 문서</div></div>')
    cell = lambda n, k="": f'<span class="va-2-ac {k}" style="width:52px;flex:none">{ic("link", 16, 1.5)}{n}</span>'
    line = lambda lab: (f'<div style="position:relative;width:120px;height:20px"><svg class="va-2-ln" width="120" height="20"><path class="dt" d="M6 10H114"/>'
                        f'<circle cx="6" cy="10" r="2.8"/><circle cx="114" cy="10" r="2.8"/></svg>'
                        + (f'<span class="va-2-eg" style="left:60px;top:10px">{lab}</span>' if lab else "") + '</div>')
    rows = [
        ("노드", [("종이 · 기본", nd(CARDS[5])), ("사진 · 기본", nd(CARDS[4])), ("고름(금 테)", nd(CARDS[5], "on")), ("없는 문서", miss)]),
        ("할 일 칸", [("기본", cell("연결")), ("눌림", cell("연결", "pr-d")), ("주", cell("연결", "pr")), ("끔", cell("연결", "off"))]),
        ("선", [("이름 없음", line("")), ("관계 이름", line("원인"))]),
        ("관계 칩", [("기본", pill("원인", cls="sm")), ("고름", pill("원인", cls="sm on")), ("눌림", pill("원인", cls="sm pr-d"))]),
        ("관계 이름 칸", [("빈 칸", '<div style="width:200px">' + "<div class='v4-in'><span class='ph0'>관계 이름 (선 위에 보여요)</span></div></div>"),
                       ("포커스(금 테)", '<div style="width:200px"><div class="v4-in on"><span class="lb">관계 이름 (선 위에 보여요)</span><span class="cur"></span><span class="ph0">예: 스승</span></div></div>')]),
        ("불러오는 중", [("(새 효과) 앱 원형 표시 자리 → 괘선 위 빛", loading())]),
    ]
    return states_fig(rows, "⑧ 부품 상태 — 추리 보드",
                      "노드 고름 = 4px 바깥 1px 금 테(앱은 accent 테 + 옅은 면). 없는 문서 = 점선 빈 칸 + 끊긴 고리 아이콘(앱 nodeIcon LinkOff). 불러오는 중은 앱의 원형 표시 자리 — 괘선 위로 짧은 빛이 1.2초마다 지나감(기능 표시라 도는 동안만, 동작 줄이기면 멈춤).")


BD_JS = "<script>(()=>{\nconst BIC=" + json.dumps({"pen": ic("pen", 16, 1.5), "open": ic("open", 16, 1.5)}) + ";" + r"""
const kick=(el,c='va-2-in')=>{if(!el)return;el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const josa=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'과':'와';};
const eun=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'은':'는';};
let MID=0;
document.querySelectorAll('.pf.va-2-blive .ph').forEach(ph=>{
  const V=ph.querySelector('.va-2-v'), cv=ph.querySelector('.va-2-cv'), svg=cv.querySelector('svg.va-2-ln'), nw=svg.querySelector('.nw'),
        sb=ph.querySelector('.va-2-sb'), lh=ph.querySelector('.va-2-lh'), sh=ph.querySelector('.va-2-lsh'), dim=ph.querySelector('.va-2-bdim'),
        inp=sh.querySelector('[data-in]');
  let sel=null, from=null, pend=null;
  const st=(...c)=>{V.classList.remove('picked','linking','asking','moment');c.forEach(x=>V.classList.add(x));};
  const unsel=()=>{cv.querySelectorAll('.va-2-nd').forEach(n=>n.classList.remove('on'));sel=null;};
  const geo=n=>({x:parseFloat(n.style.left),y:parseFloat(n.style.top),w:parseFloat(n.style.width),h:parseFloat(n.style.height)});
  const ends=(a,b)=>{const A=geo(a),B=geo(b);const ac={x:A.x+A.w/2,y:A.y+A.h/2},bc={x:B.x+B.w/2,y:B.y+B.h/2};
    if(Math.abs(ac.y-bc.y)<Math.abs(ac.x-bc.x)){const l=ac.x<bc.x;const x1=l?A.x+A.w:A.x,x2=l?B.x:B.x+B.w;const y=Math.round((Math.max(A.y,B.y)+Math.min(A.y+A.h,B.y+B.h))/2);
      const ov=Math.max(A.y,B.y)<Math.min(A.y+A.h,B.y+B.h);return ov?{d:`M${x1} ${y}H${x2}`,p:[x1,y,x2,y],m:[(x1+x2)/2,y,0]}:{d:`M${x1} ${ac.y}H${(x1+x2)/2}V${bc.y}H${x2}`,p:[x1,ac.y,x2,bc.y],m:[(x1+x2)/2,(ac.y+bc.y)/2,1]};}
    const u=ac.y<bc.y;const y1=u?A.y+A.h:A.y,y2=u?B.y:B.y+B.h;const x=Math.round((Math.max(A.x,B.x)+Math.min(A.x+A.w,B.x+B.w))/2);
    const ov=Math.max(A.x,B.x)<Math.min(A.x+A.w,B.x+B.w);return ov?{d:`M${x} ${y1}V${y2}`,p:[x,y1,x,y2],m:[x,(y1+y2)/2,1]}:{d:`M${ac.x} ${y1}V${(y1+y2)/2}H${bc.x}V${y2}`,p:[ac.x,y1,bc.x,y2],m:[(ac.x+bc.x)/2,(y1+y2)/2,0]};};
  const NS='http://www.w3.org/2000/svg';
  const draw=(a,b)=>{const e=ends(a,b), id='va2m'+(++MID), g=document.createElementNS(NS,'g');
    g.innerHTML=`<mask id="${id}" maskUnits="userSpaceOnUse" x="-10" y="-10" width="320" height="566"><path d="${e.d}" pathLength="1" stroke="#fff" stroke-width="8" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" style="transition:stroke-dashoffset .6s cubic-bezier(.3,0,.1,1)"/></mask>`
      +`<path class="dt" d="${e.d}" mask="url(#${id})"/><circle cx="${e.p[0]}" cy="${e.p[1]}" r="2.8"/><circle class="tg" cx="${e.p[2]}" cy="${e.p[3]}" r="2.8" style="opacity:0;transition:opacity .1s .55s"/><circle class="pulse" cx="${e.p[2]}" cy="${e.p[3]}" r="2.8"/>`;
    nw.appendChild(g);
    const rm=document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
    requestAnimationFrame(()=>requestAnimationFrame(()=>{g.querySelector('mask path').style.strokeDashoffset='0';g.querySelector('.tg').style.opacity='1';}));
    if(rm){g.querySelector('mask path').style.transition='none';}
    setTimeout(()=>g.querySelector('.pulse').classList.add('go'),rm?0:600);
    return e;};
  const reset=()=>{inp.innerHTML='<span class="lb">관계 이름 (선 위에 보여요)</span><span class="cur"></span><span class="ph0">예: 스승</span>';inp.classList.add('on');sh.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('on'));};
  ph.addEventListener('click',e=>{
    const n=e.target.closest('.va-2-nd'), b=e.target.closest('[data-b]'), r=e.target.closest('[data-rel]');
    if(V.classList.contains('asking')){
      if(r){inp.innerHTML=`<span class="lb">관계 이름 (선 위에 보여요)</span>${r.dataset.rel}<span class="cur"></span>`;sh.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('on',x===r));return;}
      if(b&&(b.dataset.b==='save'||b.dataset.b==='bare')){
        const on=sh.querySelector('[data-rel].on');
        if(b.dataset.b==='save'&&on){const s=document.createElement('span');s.className='va-2-eg new'+(pend.m[2]?' v':'');s.style.left=pend.m[0]+'px';s.style.top=pend.m[1]+'px';s.textContent=on.dataset.rel;cv.appendChild(s);}
        st();unsel();pend=null;return;}
      if(e.target.closest('.va-2-bdim')){st();unsel();pend=null;}
      return;}
    if(e.target.closest('.va-2-lh .v4-pill')){st('picked');return;}
    if(V.classList.contains('linking')){
      if(n&&n!==from){unsel();n.classList.add('on');from.classList.add('on');st('moment');
        pend=draw(from,n);const ft=from.dataset.t, tt=n.dataset.t;
        setTimeout(()=>{unsel();sh.querySelector('[data-from]').textContent=ft;sh.querySelector('[data-to]').textContent=tt;
          const both=from.dataset.k!=='메모'&&n.dataset.k!=='메모';
          sh.querySelector('[data-q]').textContent=`${ft}에게 ${tt}${eun(tt)}…`+(both?'\n위키 문서의 「관계」에도 같이 저장돼요.':'');
          reset();st('asking');kick(sh);kick(dim);},document.body.classList.contains('rm')?0:900);}
      return;}
    if(b&&sel){if(b.dataset.b==='link'){from=sel;lh.querySelector('b').textContent=`「${sel.dataset.t}」${josa(sel.dataset.t)} 연결할 노드를 누르세요`;st('linking');kick(lh);}return;}
    if(n){unsel();sel=n;n.classList.add('on');const memo=n.dataset.k==='메모';
      sb.querySelector('.hd').textContent=memo?`${n.dataset.t}`:`${n.dataset.t} · ${n.dataset.k}`;
      const o=sb.querySelector('[data-b=open]');o.innerHTML=(memo?BIC.pen+'편집':BIC.open+'열기');
      st('picked');return;}
    if(e.target.closest('.va-2-brd')){st();unsel();}
  });
});
/* ③ 고르기 */
document.querySelectorAll('.pf.va-2-bpick .ph').forEach(ph=>{
  const rows=[...ph.querySelectorAll('[data-pk]')], all=ph.querySelector('[data-b=all]'), add=ph.querySelector('[data-b=add]');
  const sync=()=>{const n=rows.filter(r=>r.classList.contains('on')).length;add.querySelector('span').textContent=n?`${n}개 추가`:'추가';add.classList.toggle('off',!n);
    all.querySelector('span').textContent=n===rows.length?'선택 해제':'전체 선택';};
  ph.addEventListener('click',e=>{const r=e.target.closest('[data-pk]');
    if(r){r.classList.toggle('on');sync();return;}
    if(e.target.closest('[data-b=all]')){const full=rows.every(x=>x.classList.contains('on'));rows.forEach(x=>x.classList.toggle('on',!full));sync();}});
  sync();
});
})();</script>"""

BD_REF = [
    ("판 바탕", "이 변형 남흑 그대로(무늬 없음) — 장미창 무늬는 뺌", "설정 밤하늘 · 확인 창 · 의뢰 상세 판 — 5 (단서판 숯빛 판은 쓰지 않음)", "판 한 장 · 두 손가락 확대 · 이동"),
    ("노드", "찢긴 종이(아이보리) · 흰 테 사진 + 캡션 — <b>추리 보드에만</b>", "단서판 — 한 화면", "문서 · 장 · 메모 · 분기 · 각주 노드, 고른 노드 끌어 옮기기"),
    ("선", "양 끝 원 점선 + 관계 이름표(사각, link 색 글) — <b>추리 보드에만</b>", "단서판 — 한 화면", "선 = 관계, 이름표는 link 색 + surface + 가는 테(MapCanvas.kt EdgePill 531–541)"),
    ("고른 노드", "4px 바깥 1px 금 테(0.15초)", "대화 선택지 · 단서판 빈 칸 · 뽑기 · 초상 줄 · 탭 — 5+", "앱은 accent 테 + 옅은 면(MapCanvas.kt 461–463) — <b>바꿈</b>"),
    ("아래 막대", "남흑 판 + 1px 테 · 칸 46px(짙은 반투명 + 1px 테), 주 「연결」 = 아이보리", "설정 행 · 의뢰 상세 — 3 / 아이보리 주 — 5", "열기(메모는 편집) · 연결(주) · 각주 달기 · 분기 추가 · 삭제(NodesScreen.kt 421–426, SelectionBar 739–777)"),
    ("연결 안내", "괘선 사이 알림 + 취소, 가운데 마름모만 보라", "토스트 · Connecting · 관찰 근접 · 사고 공간 프롬프트 — 4", "「「…」과 연결할 노드를 누르세요」 + 취소, 보라 테(LinkBanner 723–736)"),
    ("연결 순간", "점선 0.6초 그어짐 → 끝 점 고리 0.34초 퍼짐 → 0.9초에 시트", "—", "앱 「은 줄」 900ms 자리 — 이 변형 선으로 다시 그림"),
    ("관계 연결", "아래 시트 · 붓질 띠 제목 · 금 테 고른 칸 · 칩 = 작은 육각 알약(고름 금 테) · 이름 없이 연결(먹) | 저장(아이보리)", "확인 창 · 도움말 창 — 5 / 알약 — 5", "LabelSheet 글 · 순서 · 칩 여덟(Dialogs.kt 112–165, MapLogic.kt 45) — <b>3판은 창으로 그렸음, 시트로 고침</b>"),
    ("노드 추가 · 문서 노드", "남흑 시트 + 붓질 띠 제목 · 줄 52 / 46px · 고름 칸 아이보리", "확인 창 — 5 / 설정 행 — 3", "AddSheet · DocPickerSheet(찾기 칸 · 전체 선택 ↔ 선택 해제 · N개 추가)"),
    ("맞추기 · 노드 추가", "먹 육각 알약 38px · 떠 있는 아이보리 알약 44px", "알약 — 5", "위 오른쪽 「맞추기」 · FAB(고르면 자리를 내줌)"),
    ("목록으로 보기", "짙은 반투명 행 · 「→ 관계 → 상대」(link 색)", "설정 행 — 3", "TalkBack용 목록(NodesScreen.kt 878–)"),
    ("빈 보드", "가는 선 아이콘 + 명조 한 줄 + 안내 + 아이보리 알약", "신문 「소식 없음」 — 1", "EmptyHint 글 · 「문서로 시작」"),
]

BD_SPEC = [
    ("노드", "폭 150–160dp · 종이 글 14sp · 종류 11sp · 사진 캡션 14sp(판 확대 100% 기준)", "기본 · 고름(금 1dp, 5dp 바깥) · 끌기 · 없는 문서(점선)", "금 테 150ms"),
    ("선", "1.4dp 점선(2 : 3) · 끝 원 반지름 3.5dp · 이름표 11sp, 위아래 4dp 좌우 8dp", "이름 없음 · 이름 있음", "그어짐 600ms cubic-bezier(.3,0,.1,1) → 끝 고리 340ms"),
    ("아래 막대", "판 좌우 12dp 여백 · 칸 최소 56dp · 아이콘 20dp · 글 12sp", "기본 · 눌림 · 주(아이보리) · 끔 38%", "나타날 때 투명도 150ms"),
    ("연결 안내", "괘선 1dp + 가운데 마름모 6dp(보라) · 글 14sp · 취소 48dp", "—", "괘선 260ms 가운데서 → 글 180ms"),
    ("관계 연결 시트", "좌우 20dp · 제목 붓질 띠 22sp · 칸 56dp · 칩 48dp(앱 FilterChip 32dp보다 키움)", "칸 포커스 = 금 테 · 칩 고름 = 금 테", "시트 260ms · 띠 420ms(100ms 늦게)"),
    ("동작 줄이기", "—", "—", "선 즉시 · 고리 없음 · 시트 투명도 120ms · 시트는 기다리지 않고 바로"),
]

SECTIONS.append(
    {"id": "va-board", "nav": "추리 보드", "title": "추리 보드 — 남흑 판 위 단서판 종이",
     "lede": "화면 구성 · 누르는 순서는 지금 앱 추리 보드 그대로(3판 보드 모듈 + 앱 코드로 다시 맞춤). 단서판 한 화면 부품(찢긴 종이 · 흰 테 사진 · 양 끝 원 점선)은 이 화면에만 쓰고, 판 바탕은 이 변형의 남흑으로 — 숯빛 판 · 장미창 무늬는 뺐다. "
             "그 밖(아래 막대 · 시트 · 안내 · 단추 · 목록)은 공통 문법. 3판에서 창으로 그렸던 「관계 연결」은 앱 그대로 아래 시트로 고쳤다.",
     "items": [board_live(), board_add(), board_pick(), board_list(), board_light(), wide_board(), board_empty(), board_states()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + ref_table(BD_REF, head=REF_HEAD)
              + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(BD_SPEC)
              + '<p class="note v4-ref"><b>정해 주실 것</b> · ① 고른 노드 · 문서 고름 칸이 앱 보라(accent)에서 금 테 · 아이보리로 바뀐다. ② 연결 안내 띠는 마름모 하나만 보라로 남겼다 — 앱처럼 보라 테 전체로 둘지.</p>'
              + BD_JS})


# ═══════════════════════════════════════════════ 위키 ═══════════════════════════════════════════════
CSS += r"""
/* ═════════════ 위키 ═════════════ */
.v4-top .ib.va-2-ac2{color:var(--va2-acc)}
.va-2-wp{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:8px 12px 0}
/* 분류 칩 줄 — 육각 알약, 고른 것 금 테 */
.va-2-chr{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;margin:8px -12px 10px;padding:0 12px}
.va-2-chr::-webkit-scrollbar{display:none}
.va-2-chr .v4-pill>span{font:400 11px/1 var(--fs);padding:0 18px;gap:4px}
.va-2-chr .v4-pill:not(.on){--t:var(--v4-t2)}
/* 카드 — 짙은 반투명 + 1px 회색 테 */
.va-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:7px}
.va-2-wc{min-height:116px;padding:9px 9px 7px;display:flex;flex-direction:column;gap:3px;background:var(--v4-row);border:1px solid var(--v4-ln);cursor:pointer;box-sizing:border-box}
.va-2-wc:active,.va-2-wc.pr-d{background:var(--va2-press)}
.va-2-wc .hd{display:flex;align-items:center;gap:6px;font-size:9px;color:var(--v4-t3)}
.va-2-wc .ti{display:flex;align-items:center;gap:3px;font:400 13.5px/1.3 var(--fsr);color:var(--v4-t1);margin-top:2px}
.va-2-wc .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-2-wc .ds{font-size:11px;line-height:1.4;color:var(--v4-t2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.va-2-wc .af{display:flex;align-items:center;gap:3px;font-size:9px;color:var(--v4-t3);min-height:14px;margin-top:auto}
.va-2-pt{flex:none;border:1px solid var(--v4-ln2);line-height:0;overflow:hidden}
.va-2-pt svg.art{display:block}
.va-2-bg{flex:none;display:grid;place-items:center;border:1px solid var(--v4-ln2);color:var(--v4-t2);box-sizing:border-box}
.va-2-fav{color:var(--v4-gold);flex:none;display:inline-grid}
.va-2-wempty{grid-column:1/-1;padding:34px 0 0;display:none}
/* 문서 머리 */
.va-2-head{display:flex;gap:12px;align-items:flex-start}
.va-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
.va-2-head h3{margin:0;display:flex;align-items:center;gap:5px;font:400 20px/1.25 var(--fsr);color:var(--v4-t1)}
.va-2-head .sb{font-size:11.5px;line-height:1.45;color:var(--v4-t2)}
.va-2-aff{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:var(--v4-t2)}
.va-2-a{color:var(--va2-link);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.va-2-a.b{font-weight:600}
.va-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.va-2-tag{font-size:9.5px;color:var(--v4-t2);border:1px solid var(--v4-ln2);padding:2px 8px}
/* 인포박스 — 읽는 표는 아이보리 종이(4판 「읽는 것은 아이보리 종이」). 폰은 머리 띠 없음(앱 그대로), 넓은 화면만 짙은 머리 띠 */
.va-2-ib{margin-top:12px;background:#F4F1EA;color:#202020;border:1px solid var(--v4-ln2)}
.va-2-ib .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid rgba(32,32,32,.12);font-size:11px;color:#202020}
.va-2-ib .r:first-of-type{border-top:0}
.va-2-ib .r.lk{min-height:38px}
.va-2-ib .r i{font-style:normal;font-size:9px;color:#646464;width:66px;flex:none}
.va-2-ib .va-2-a{color:#3A4A8C}
.va-2-ib .ibh{display:flex;align-items:center;gap:9px;padding:8px 10px;background:var(--v4-solid);border-bottom:1px solid var(--v4-ln2)}
.va-2-ib .ibh b{display:block;font:400 14px/1.25 var(--fsr);color:var(--v4-t1)}
.va-2-ib .ibh small{display:block;font-size:9.5px;color:var(--v4-t2)}
.ph.lt .va-2-ib{background:#FCFCFC;border-color:rgba(32,32,32,.22)}
/* 본문 블록 */
.va-2-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;border-bottom:1px solid var(--v4-ln2);font:400 15.5px/1.3 var(--fsr);color:var(--v4-t1)}
.va-2-sec .no{margin-right:7px;color:var(--v4-t2)}
.va-2-sec .tx{flex:1}
.va-2-sec .fold{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t3);margin-right:-10px}
.va-2-p{font-size:12px;line-height:1.65;color:var(--v4-t1);margin:8px 0 0}
.va-2-fn{color:var(--va2-link);font-size:9px;vertical-align:super;font-weight:600;line-height:0}
.va-2-q{display:flex;gap:11px;margin-top:4px}
.va-2-q::before{content:"";width:1px;flex:none;background:var(--v4-t2)}
.va-2-q div{font:400 12.5px/1.6 var(--fsr);color:var(--v4-t1)}
.va-2-q small{display:block;font:10px var(--fs);color:var(--v4-t3);margin-top:3px}
.va-2-co{border:1px solid var(--v4-ln2);padding:8px 10px;margin-top:10px;background:var(--v4-row)}
.va-2-co .h{display:flex;align-items:center;gap:7px;font:400 12px var(--fsr);color:var(--v4-t1)}
.va-2-co .h .ic{color:var(--v4-t2)}
.va-2-co p{margin:4px 0 0 23px;font-size:11px;line-height:1.55;color:var(--v4-t2)}
.va-2-h{font:400 15px/1.3 var(--fsr);color:var(--v4-t1);margin:16px 0 4px}
.va-2-h.s{font-size:12.5px;color:var(--v4-t2);margin-top:10px}
.va-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:var(--v4-t1);padding:5px 0;border-top:1px solid var(--v4-ln)}
.va-2-fl b{color:var(--va2-link);font-weight:600;width:24px;flex:none}
.va-2-rl{display:flex;align-items:center;min-height:38px;border-top:1px solid var(--v4-ln);gap:10px}
.va-2-rl .n{flex:1;font:400 12.5px var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-2-rl .l{font-size:11px;color:var(--va2-link)}
.va-2-ev{display:flex;gap:8px;min-height:38px;border-top:1px solid var(--v4-ln);padding:7px 0;align-items:flex-start;box-sizing:border-box}
.va-2-ev .t{width:74px;flex:none;font-size:11px;font-weight:600;color:var(--v4-t1);line-height:1.4}
.va-2-ev .n{font:400 12.5px/1.3 var(--fsr);color:var(--v4-t1)}
.va-2-ev .n small{display:block;font:9.5px var(--fs);color:var(--v4-t3);margin-top:2px}
/* ⋮ 메뉴 */
.va-2-wm{right:6px;top:70px;width:184px}
/* 편집 */
.va-2-edt{position:relative;margin-top:8px;font-size:12px;line-height:1.65;color:var(--v4-t1)}
.va-2-edt .cur{display:inline-block;width:1.5px;height:14px;background:var(--v4-t1);vertical-align:-2px;margin:0 1px}
.va-2-wed .va-2-wp{bottom:248px}
.va-2-tb{position:absolute;left:0;right:0;bottom:210px;height:38px;background:var(--v4-solid);border-top:1px solid var(--v4-ln2);display:flex;align-items:center;padding:0 2px 0 4px;z-index:4;overflow-x:auto;scrollbar-width:none}
.va-2-tb::-webkit-scrollbar{display:none}
.va-2-tb .tl{height:38px;display:flex;align-items:center;gap:4px;padding:0 8px;font-size:11px;color:var(--v4-t1);flex:none;cursor:pointer;white-space:nowrap}
.va-2-tb .tl:active{background:var(--va2-press)}
.va-2-tb .sp{flex:1}
.va-2-tb .kb{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.va-2-kb{position:absolute;left:0;right:0;bottom:0;height:210px;background:var(--va2-kb);z-index:4;display:grid;place-items:center;font-size:9.5px;color:var(--v4-t3)}
.va-2-bs{position:absolute;left:0;right:0;bottom:0;height:210px;background:var(--v4-pn);border-top:1px solid var(--v4-ln2);z-index:5;padding:0 10px;box-sizing:border-box}
.va-2-bs .hd{display:flex;align-items:center;height:42px;padding-left:4px}
.va-2-bs .hd .v4-h{flex:1}
.va-2-tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:5px}
.va-2-tile{min-height:72px;display:flex;flex-direction:column;align-items:flex-start;gap:2px;padding:8px 6px 6px 8px;border:1px solid var(--v4-ln);background:var(--v4-row);color:var(--v4-t1);cursor:pointer;box-sizing:border-box}
.va-2-tile:active{background:var(--va2-press)}
.va-2-tile .ic{color:var(--v4-t2)}
.va-2-tile b{font-weight:400;font-size:11px;line-height:1.25;white-space:nowrap;letter-spacing:-.02em}
.va-2-tile i{font-style:normal;font-size:9px;line-height:1.3;color:var(--v4-t3);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.va-2-wed .va-2-bs{display:none}
.va-2-wed.sheet .va-2-bs{display:block}
.va-2-wed.sheet .va-2-tb,.va-2-wed.sheet .va-2-kb{display:none}
/* 펼친 화면 */
.va-2-wl{position:absolute;left:0;top:50px;bottom:0;right:246px;overflow:hidden;padding:14px 26px 0 22px}
.va-2-wr{position:absolute;right:0;top:50px;bottom:0;width:246px;background:var(--v4-pn);border-left:1px solid var(--v4-ln2);padding:12px 12px 0;overflow:hidden;box-sizing:border-box}
.va-2-wr .va-2-ib{margin-top:0}
.va-2-wr .va-2-h{margin:12px 0 2px}.va-2-wr .va-2-h.s{margin-top:8px}
"""

PAGES = W3.PAGES
CATS = W3.CATS
CAT_NAME = dict(CATS)
CAT_IC = W3.CAT_IC
INFO = W3.INFO


def star_(sz=12):
    return f'<span class="va-2-fav">{ic("va2_starf", sz, 1.2)}</span>'


def portrait(kind, px):
    return f'<span class="va-2-pt" style="width:{px}px;height:{px}px">{art(kind, px - 2, px - 2)}</span>'


def badge(cat, px=25, isz=14):
    return f'<span class="va-2-bg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.5)}</span>'


def wcard(p, cls=""):
    title, cat, pic, fav, desc, aff = p
    lead = portrait(pic, 25) if pic else badge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="va-2-wc{(" " + cls) if cls else ""}" data-k="{cat}"><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{star_(11) if fav else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def chips(sel=None):
    n = {c: sum(1 for p in PAGES if p[1] == c) for c, _ in CATS}
    out = [pill(f"전체 {len(PAGES)}", cls="on" if sel is None else "", attrs='data-c="all"')]
    for c, name in CATS:
        out.append(pill(f"{name} {n[c]}", icon=CAT_IC[c], cls="on" if sel == c else "", attrs=f'data-c="{c}"'))
    return '<div class="va-2-chr">' + "".join(out) + "</div>"


def wiki_list_body(sel=None):
    cards = "".join(wcard(p) for p in PAGES if sel is None or p[1] == sel)
    label = f"새 {CAT_NAME[sel]} 문서" if sel else "새 문서"
    return bv(topbar("위키", lead="menu")
              + '<div class="va-2-wp">' + f'<div class="va-2-find">{ic("search", 15, 1.5)}이름 · 본문 검색</div>' + chips(sel)
              + f'<div class="va-2-grid">{cards}<div class="va-2-wempty"></div></div></div>' + fab(label))


def wiki_list():
    return fig(wiki_list_body(), cls="va-2-wl1",
               label="① 위키 목록 — 분류 칩으로 거르기 (눌러 보기)",
               sub="찾기 칸 · 분류 칩 줄(가로 넘김) · 카드 두 칸 · 「새 문서」 — 순서와 글은 앱 그대로. 칩 = 육각 알약 38px, 고른 칩 = 가는 금 테(아이콘 탭 줄 「지금 = 고리」). "
                   "카드 = 짙은 반투명 + 1px 테(3판의 회백 종이 카드 · 흰 테 사진은 뺌 — 단서판 부품), 초상은 1px 테 사각. 칩을 누르면 그 분류만 남고 단추가 「새 인물 문서」로. 「국가 0」 = 빈 상태(가는 선 아이콘 + 명조 한 줄).")


def doc_top(save="저장됨", locked=True):
    return topbar("에드먼드 그레이", small="위키 · 인물", lead="back", save=save, compact=True,
                  right=(("va2_starf", "gold"), ("lock", "acc") if locked else "unlock", ("more", "tap")))


def head():
    return ('<div class="va-2-head">' + portrait("butler", 57)
            + '<div class="col"><h3>에드먼드 그레이' + star_(14) + '</h3>'
            + '<div class="sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="va-2-aff">{ic("shield", 14, 1.5)}소속 <span class="va-2-a b">궁전 시종단</span></div>'
            + '<div class="va-2-tags"><span class="va-2-tag">#집사</span><span class="va-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = (f'<div class="ibh"><span class="va-2-bg" style="width:28px;height:28px">{ic("person", 15, 1.5)}</span>'
             '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r{" lk" if lk else ""}"><i>{k}</i>' + (f'<span class="va-2-a b">{v}</span>' if lk else v) + '</div>'
                for k, v, lk in rows)
    return f'<div class="va-2-ib">{h}{r}</div>'


def section(no, title):
    return (f'<div class="va-2-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fold">{ic("v3w-up", 16, 1.5)}</span></div>')


P1 = ('서른 해째 <span class="va-2-a">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="va-2-fn">[1]</span>')


def wiki_menu():
    return ('<div class="v4-pn va-2-menu va-2-wm" hidden>' + mi("추리 보드에서 보기", "nodes") + mi("프로필 변경", "person")
            + mi("분류 변경", "v3w-cat") + mi("보관", "v3w-archive") + mi("삭제", "trash", "dg") + '</div>')


def doc_body():
    return ('<div class="va-2-wp" style="padding-top:12px">' + head() + infobox()
            + section(1, "개요") + f'<p class="va-2-p">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="va-2-p">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')


def doc_view():
    body = bv(doc_top() + doc_body() + wiki_menu())
    return fig(body, cls="va-2-wdoc",
               label="② 인물 문서 — 잠김(보기 모드) · ⋮ 눌러 보기",
               sub="머리(초상 72dp · 제목 · ★ · 한 줄 설명 · 소속 48dp 줄 · #태그) → 인포박스 = 아이보리 종이 표(라벨 9px 회색 · 값 11px 먹, 링크 값 #3A4A8C) → 섹션(세리프 + 번호 + 1px 괘선 + 접기) · 문단. "
                   "★ = 앱 금(mark), 자물쇠 = 앱 보라(잠김 표시). 아이콘이 셋이라 제목이 잘리지 않게 저장 상태를 2단 머리 위 줄 끝으로 옮겼다(글은 그대로) (흐름 변경 — 자리만, 정해 주실 것). 잠김이라 「기본 정보 · 인포박스」 칩은 없다. ⋮ → 추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제.")


def doc_bottom():
    body = bv(doc_top() + '<div class="va-2-wp" style="padding-top:4px">'
              + '<div class="va-2-q"><div>「자물쇠는 제가 직접 잠갔습니다.」<small>— 2장, 리안에게</small></div></div>'
              + f'<div class="va-2-co"><div class="h">{ic("v3w-warn", 16, 1.5)}주의</div><p>식기장 열쇠는 둘. 하나는 마거릿 인이 맡았다.</p></div>'
              + '<div class="va-2-h">각주</div><div class="va-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
              + '<div class="va-2-h">관계</div>'
              + '<div class="va-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
              + '<div class="va-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
              + '<div class="va-2-h s">이 문서를 가리키는 관계</div>'
              + '<div class="va-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
              + '<div class="va-2-h">연루된 사건</div>'
              + '<div class="va-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
              + '</div>')
    return fig(body, label="③ 같은 문서 아래쪽 — 인용 · 콜아웃 · 각주 · 관계 · 연루된 사건",
               sub="본문 끝(인용 = 왼쪽 1px 선 + 세리프, 콜아웃 = 짙은 반투명 + 1px 테) 다음 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서). 줄 38px 이상 · 1px 괘선, 누르면 그 문서. "
                   "각주 번호 · 관계 이름 = 앱 link 색. 사건 시점은 앱 금 글씨를 흰 굵은 글로(정해 주실 것). 본문 영역엔 장식 없음.")


def doc_edit():
    tools = [("블록", "v3w-addbox", "sheet"), ("링크", "link", ""), ("각주", "sup", ""), ("유형 변경", "v3w-swap", "")]
    tb = ('<div class="va-2-tb">' + "".join(f'<span class="tl"{f" data-w={a}" if a else ""}>{ic(i, 16, 1.5)}{n}</span>' for n, i, a in tools)
          + f'<span class="sp"></span><span class="kb">{ic("v3w-kbd", 17, 1.5)}</span></div>')
    tiles = [("문단", "본문 글", "v3w-para"), ("섹션 제목", "1. 2.", "v3w-title"), ("소제목", "2.1", "v3w-sub"),
             ("인용", "출처 한 줄", "quote"), ("콜아웃", "비망록 · 주의 · 미확인", "v3w-info"), ("이미지", "자르고 캡션", "v3w-image"),
             ("추리 보드", "읽기 전용 창", "nodes"), ("색상 시안지", "색 · 이름", "v3w-swatch")]
    tl = "".join(f'<span class="va-2-tile" data-w="pick">{ic(i, 17, 1.5)}<b>{n}</b><i>{s}</i></span>' for n, s, i in tiles)
    bs = (f'<div class="va-2-bs"><div class="hd">{band("블록 넣기 · 커서 아래에", sm=True)}<span class="v4-x" data-w="close">{ic("va2_x", 17, 1)}</span></div>'
          f'<div class="va-2-tiles">{tl}</div></div>')
    body = bv(doc_top(save="저장 중", locked=False) + '<div class="va-2-wp" style="padding-top:4px">'
              + infobox(INFO[3:]) + f'<div style="margin-top:10px">{pill("기본 정보 · 인포박스", icon="pen")}</div>'
              + section(1, "개요")
              + '<div class="va-2-edt">서른 해째 <span class="va-2-a">식기장</span>의 은 식기를 맡아 온 집사. 연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="va-2-fn">[1]</span><span class="cur"></span></div>'
              + '</div>' + tb + '<div class="va-2-kb">글쇠판</div>' + bs, "va-2-wed")
    return fig(body, cls="va-2-wedit",
               label="④ 편집 — 자물쇠 풀림 · 「블록」 → 블록 넣기 (눌러 보기)",
               sub="자물쇠가 풀리면 바로 고침: 인포박스 아래 「기본 정보 · 인포박스」 육각 알약, 글쇠판 위 48dp 막대(블록 · 링크 · 각주 · 유형 변경 … 키보드 내리기). "
                   "「블록」 → 글쇠판 자리에 같은 높이로 「블록 넣기 · 커서 아래에」 판(붓질 띠가 그어짐, 바늘 ✕), 타일 4 × 2 = 짙은 반투명 + 1px 테. ✕ 또는 타일 → 글쇠판으로. 위 막대 「저장 중」. 커서는 정지 그림.")


def doc_light():
    body = bv(doc_top() + doc_body())
    return fig(body, dark=False, label="⑤ 밝게 — 인물 문서",
               sub="바탕 아이보리 종이. 인포박스 종이는 #FCFCFC + 옅은 테로 바탕과 구분. ★ 금 #76685A · 자물쇠 보라 #4B3AA6 · 링크 #3A4A8C(앱 밝은 토큰).")


def wide_doc():
    rows = ('<div class="va-2-h">관계</div>'
            '<div class="va-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="va-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="va-2-h s">이 문서를 가리키는 관계</div>'
            '<div class="va-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            '<div class="va-2-h">연루된 사건</div>'
            '<div class="va-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="va-2-wl">' + head() + section(1, "개요") + f'<p class="va-2-p">{P1}</p>' + section(2, "연회 다음 날")
            + '<div class="va-2-q" style="margin-top:10px"><div>「자물쇠는 제가 직접 잠갔습니다.」<small>— 2장, 리안에게</small></div></div>'
            + '<div class="va-2-h">각주</div><div class="va-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="va-2-wr">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    body = bv(doc_top() + left + right)
    return wfig(body, h=470, label="⑥ 펼친 화면 — 왼쪽 본문 + 오른쪽 칸",
                sub="600dp 이상이면 앱 그대로 두 칸: 왼쪽 머리 · 본문 · 각주, 오른쪽(min(40%, 320dp)) 인포박스 · 관계 · 연루된 사건. 오른쪽 칸 = 남흑 판 + 1px 테. "
                    "인포박스는 여기서만 짙은 머리 띠(분류 배지 · 제목 · 「인물」) + 아이보리 종이 몸 — 게임 뽑기 기록 · 확률 창의 「짙은 머리 + 밝은 몸」 그대로. 앱 왼쪽 패널은 생략.")


def wiki_states():
    gone = ('<div style="width:240px" class="v4-empty">' + f'<span class="ei">{ic("va2_linkoff", 26, 1.1)}</span>'
            '<p>삭제됐거나 없는 문서예요. 잠시 뒤 앞 화면으로 돌아가요.</p></div>')
    em = ('<div style="width:240px">' + empty("flag", "아직 국가 문서가 없어요", "오른쪽 아래 + 를 누르면 국가 문서를 바로 만들어요.") + '</div>')
    rows = [
        ("분류 칩", [("기본", pill("인물 4", icon="person")), ("눌림", pill("인물 4", icon="person", cls="pr-d")), ("고름(금 테)", pill("인물 4", icon="person", cls="on"))]),
        ("카드", [("기본", f'<div style="width:136px">{wcard(PAGES[2])}</div>'), ("눌림", f'<div style="width:136px">{wcard(PAGES[2], "pr-d")}</div>'),
                 ("즐겨찾기(금 별)", f'<div style="width:136px">{wcard(PAGES[0])}</div>')]),
        ("찾기 칸", [("기본", f'<div style="width:200px"><div class="va-2-find">{ic("search", 15, 1.5)}이름 · 본문 검색</div></div>'),
                   ("쓰는 중(금 테)", f'<div style="width:200px"><div class="va-2-find" style="border-color:var(--v4-gold);color:var(--v4-t1)">{ic("search", 15, 1.5)}실버<span class="cur" style="display:inline-block;width:1px;height:13px;background:var(--v4-t1);margin-left:-6px"></span></div></div>')]),
        ("빈 분류", [("비어 있음", em)]),
        ("없는 문서", [("오류(앱 PageDetailScreen.kt 450)", gone)]),
        ("불러오는 중", [("(새 효과) 괘선 위 빛", loading())]),
    ]
    return states_fig(rows, "⑦ 부품 상태 — 위키",
                      "칩 · 카드 · 찾기 칸의 기본 · 눌림 · 고름, 비어 있음(앱 WikiListScreen.kt 161–162 글), 오류(없는 문서로 들어왔을 때 앱 글), 불러오는 중.")


WK_JS = r"""<script>(()=>{
const kick=(el,c='va-2-in')=>{if(!el)return;el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
const ICO=""" + json.dumps({k: ic(v, 30, 1.1) for k, v in CAT_IC.items()}) + r""";
document.querySelectorAll('.pf.va-2-wl1 .ph').forEach(ph=>{
  let sel=null; const fl=ph.querySelector('.va-2-fbl'), em=ph.querySelector('.va-2-wempty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.va-2-wc').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fl.textContent=sel?('새 '+NAMES[sel]+' 문서'):'새 문서';
    em.style.display=n?'none':'block';
    if(!n) em.innerHTML=`<div class="v4-empty"><span class="ei">${ICO[sel]}</span><b>아직 ${NAMES[sel]} 문서가 없어요</b><p>오른쪽 아래 + 를 누르면 ${NAMES[sel]} 문서를 바로 만들어요.</p></div>`;
  });
});
document.querySelectorAll('.pf.va-2-wdoc .ph').forEach(ph=>{
  const m=ph.querySelector('.va-2-wm');
  ph.addEventListener('click',e=>{if(e.target.closest('[data-a=topmenu]')){m.hidden=!m.hidden;if(!m.hidden)kick(m);return;} m.hidden=true;});
});
document.querySelectorAll('.pf.va-2-wedit .ph').forEach(ph=>{
  const V=ph.querySelector('.va-2-wed'), bs=ph.querySelector('.va-2-bs');
  ph.addEventListener('click',e=>{const a=e.target.closest('[data-w]'); if(!a) return;
    if(a.dataset.w==='sheet'){V.classList.add('sheet');kick(bs);}
    else V.classList.remove('sheet');});
});
})();</script>"""

WK_REF = [
    ("위 막대", "목록: ≡ · 「위키」 · 저장 상태 / 문서: ← · 2단 머리 「위키 · 인물」/「에드먼드 그레이」 · 저장 상태 · ★(금) · 자물쇠(보라) · ⋮", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "같은 아이콘 · 같은 자리(PageDetailScreen.kt 380–420). <b>순서</b>: 앱은 제목 아래 「위키 · 인물」"),
    ("찾기 칸", "짙은 칸 + 1px 테 40px, 쓰는 중 금 테", "—(입력칸은 4판 공통 부품)", "「이름 · 본문 검색」"),
    ("분류 칩", "육각 알약 38px, 고른 것 = 가는 금 테, 가로 넘김", "아이콘 탭 줄 「지금 = 고리」 — 3 / 알약 — 5", "「전체 N」 + 분류 칩, 다시 누르면 전체, FAB 글이 따라 바뀜"),
    ("카드", "짙은 반투명 + 1px 테, 초상 1px 테 사각(흰 테 사진 아님), 제목 세리프 13.5px", "설정 행 · 대화 선택지 · 의뢰 상세 — 3", "카드 격자(폭 ÷ 168dp) · 초상 32dp 또는 분류 배지 · ★ · 설명 2줄 · 소속"),
    ("새 문서", "떠 있는 아이보리 알약 44px", "알약 — 5", "FAB 「새 문서」 / 「새 <분류> 문서」"),
    ("빈 분류", "가는 선 아이콘 + 명조 한 줄 + 다음 안내", "신문 「소식 없음」 — 1", "「아직 … 문서가 없어요」 · 「오른쪽 아래 + 를 누르면 …」(WikiListScreen.kt 161–162)"),
    ("문서 머리", "초상 57px(72dp) 1px 테 · 세리프 20px · ★ · 소속 link 색 · 태그 1px 테 사각", "—", "초상 · 제목 · ★ · 한 줄 설명 · 소속(48dp) · 태그"),
    ("인포박스", "아이보리 종이 표(폰: 머리 띠 없음 / 펼침: 짙은 머리 띠 + 종이 몸)", "읽는 것은 아이보리 종이 — 4(뽑기 기록 · 확률 · 상점 · 신문)", "빈 값 줄 숨김 · 링크 값 · 폰은 머리 띠 없음. <b>앱의 인포박스 위 2dp 금 선은 뺌</b>"),
    ("본문 블록", "섹션 = 세리프 + 1px 괘선 + 접기 / 인용 = 1px 선 / 콜아웃 = 짙은 반투명 + 1px 테 — 장식 없음", "—", "섹션 · 소제목 · 인용 · 콜아웃 · 이미지 · 노드 · 시안지 · 문단"),
    ("각주 · 관계 · 사건", "세리프 소제목 + 1px 괘선 줄 38px, 번호 · 관계 이름 link 색", "—", "순서 그대로. <b>사건 시점 금 글씨 → 흰 굵은 글</b>"),
    ("⋮ 메뉴", "남흑 판 + 1px 테 + 괘선 줄 46px, 삭제만 붉은 글", "설정 행 · 확인 창 판 — 3+", "추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제"),
    ("편집 막대 · 블록 넣기", "먹 띠 38px(48dp) / 남흑 판 + 붓질 띠 제목 + 바늘 ✕ + 타일 4 × 2(짙은 반투명 + 1px 테)", "확인 창 · 도움말 창 — 5 / 바늘 ✕ — 3+", "블록 · 링크 · 각주 · 유형 변경 · 키보드 내리기 / 판과 막대는 번갈아(EditorChrome.kt 80–104, 361–)"),
    ("움직임", "블록 넣기 판이 열릴 때 붓질 띠 0.45초 「(새 효과)」 · ⋮ 메뉴 0.16초", "—", "사건 해결 금 리본(CaseSolvedBand) — 앱 효과 그대로(이 시안엔 자리만)"),
]

WK_SPEC = [
    ("분류 칩", "높이 48dp(보이는 알약 48dp) · 글 14sp · 아이콘 16dp · 칩 사이 6dp", "기본(글 회색) · 눌림 · 고름(금 테 + 흰 글)", "고름 즉시"),
    ("카드", "최소 높이 148dp · 안쪽 12dp · 제목 17sp 세리프 · 설명 14sp 2줄 · 소속 11sp", "기본 · 눌림(옅은 면) · 즐겨찾기(금 별 14dp)", "—"),
    ("인포박스", "줄 40dp(링크 줄 48dp) · 라벨 11sp 폭 84dp · 값 14sp · 종이 #F4F1EA / 밝게 #FCFCFC", "—", "—"),
    ("섹션 제목", "48dp · 세리프 20sp · 아래 1dp 괘선 · 접기 48dp", "펼침 · 접힘(화살표 뒤집힘)", "접기 200ms(앱 그대로)"),
    ("편집 막대 · 블록 판", "막대 48dp · 판 = 글쇠판 높이 · 타일 최소 92dp", "기본 · 눌림", "판 열림 즉시(높이 같음) · 띠 450ms"),
    ("동작 줄이기", "—", "—", "띠 · 메뉴 내려옴 없음, 투명도 120ms"),
]

SECTIONS.append(
    {"id": "va-wiki", "nav": "위키", "title": "위키 — 짙은 행 위 아이보리 표",
     "lede": "목록 · 문서 · 편집의 구성 · 글 · 누르는 순서는 지금 앱 위키 그대로(3판 위키 모듈 구성). 3판이 쓴 단서판 부품(회백 종이 카드 · 흰 테 사진 · 새긴 액자 타일)은 모두 뺐다. "
             "카드 · 타일 = 짙은 반투명 + 1px 테, 칩 = 육각 알약, 표(인포박스)만 아이보리 종이 — 넓은 면은 남흑 그대로 두고 「읽는 표」 한 곳에만 종이를 깔았다.",
     "items": [wiki_list(), doc_view(), doc_bottom(), doc_edit(), doc_light(), wide_doc(), wiki_states()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + ref_table(WK_REF, head=REF_HEAD)
              + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(WK_SPEC)
              + '<p class="note v4-ref"><b>정해 주실 것</b> · ① 4판 근거 표는 「위키 문서 본문」을 아이보리 종이로 적었지만, 문서 전체를 종이로 깔면 화면 대부분이 밝아져 「넓은 면은 먹」과 부딪힌다 — 이 시안은 인포박스(표)에만 깔았다. 본문까지 종이로 할지. '
                '② 앱 금(인포박스 위 2dp 선 · 사건 시점 글씨)을 뺐다. ③ 2단 머리가 앱 순서(제목 위)와 반대다. ④ 문서 위 막대는 아이콘이 셋이라 저장 상태를 위 줄 「위키 · 인물」 끝으로 옮겼다(자리 바꿈).</p>'
              + WK_JS})
