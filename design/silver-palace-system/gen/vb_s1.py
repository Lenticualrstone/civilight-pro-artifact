"""4판 변형 B 「먹과 아이보리」 — 화면 묶음 1: 사무소 · 서재 · 개요 (접두사 vb-1-).

변형 B의 규칙(이 모듈 안에서 세 화면에 똑같이):
- 바탕은 지금 앱 · 시안 A의 먹(#111111, .v4g-ink). 사무소 무대도 먹(앱 StageInk, 효과 원본 TOK night = #111111과 같은 색).
- 「읽는 것은 아이보리 종이」(게임: 뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문 — 4곳)를 넓게 —
  종이 = 남청 머리 띠(#283152 + 글 #EEEEEE) + 흰 몸(#FCFCFC = 앱 surface, 1dp 선 rgba(0,0,0,.12)) 한 장 — 어둡게 · 밝게 같음(변형 B 공통 규칙). 쓰는 자리: ① 시트 몸 ② 긴 목록 창(분류 목록 · 찾은 결과 · 사무소 정리)
  ③ 인용 · 이어 쓰기(마지막 블록을 읽는 칸). 쓰지 않는 자리: 무대 · 위 막대 · 책장(표지는 그림) · 메뉴 · 확인 창 · 패널 · 알림.
- 머리 띠에는 앱에 이미 있는 글만 얹는다(「이어 쓰기 · 2장 …」 · 시트 제목 · 정리 안내). 얹을 글이 없으면 띠 없이 종이 몸만.
- 한 화면에 남청 띠는 한 종류만: 종이 머리 띠가 있는 화면의 구역 제목은 붓질 띠 없이 명조만(붓질 띠는 먹 확인 창 제목에만).
- 종이 몸 안에는 띠 · 금 장식을 넣지 않는다(고른 칸 금 테 · 즐겨찾기 별처럼 앱 상태 표식만).
- 움직임 성격: 종이가 아래에서 올라오고(300ms 강조 감속) 몸이 위에서 아래로 펴짐(240ms, 90ms 늦게 — vb_parts 시트와 같은 값) — (새 효과).

화면 구성 · 글 · 누르는 순서는 3판 모듈(v3_home · v3_library(+ v4_library) · v3_overview)에서 가져왔다. 겉만 바꿨다.
앱 코드 대조: feature/home Home.kt(HomeContent · HomeBottom · StageTexts · PageDots · HomeWide) · HomeArrange.kt · Library.kt · LibraryShelf.kt ·
Overview.kt(OverviewContinue · CategoryList) · Common.kt(categorySummary) · app ProjectPanel.kt · Root.kt(패널 늘 보임 = Expanded).
"""
import json

from base import ic, phone, wide, IC
from v4_kit import art, top, band, pill, row, toast, num, dia, empty, field, needle_x, ref_table  # noqa: F401
from v3_overview import CATS, ARCH, CHAPTERS, DOCS
import dm

PREFIX = "vb-1-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUE = [_H._hue_of(c) for c in ("#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6")]
HUE_OFF = "0.989,1.000,1.033,1"       # 끝 칸 은회색(home.js HUE 마지막 칸 #B4B6BC)

# ── 아이콘(앱 아이콘 자리 그대로, 이 모듈 이름으로) ──
for k, v in {
    "vb1_arch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>',
    "vb1_unarch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>',
    "vb1_edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vb1_export": '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>',
    "vb1_del": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>',
    "vb1_books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
    "vb1_qr": '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>',
    "vb1_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vb1_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vb1_grip": '<circle cx="9" cy="6" r="1.1" fill="currentColor"/><circle cx="15" cy="6" r="1.1" fill="currentColor"/><circle cx="9" cy="12" r="1.1" fill="currentColor"/><circle cx="15" cy="12" r="1.1" fill="currentColor"/><circle cx="9" cy="18" r="1.1" fill="currentColor"/><circle cx="15" cy="18" r="1.1" fill="currentColor"/>',
    "vb1_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vb1_dn": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vb1_l": '<path d="M15 6l-6 6 6 6"/>',
    "vb1_box": '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>',
    "vb1_dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>',
    "vb1_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vb1_gem": '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>',
    "vb1_note": '<path d="M7 4h8l4 4v12H7z"/><path d="M15 4v4h4M10 12h6M10 16h4"/>',
    "vb1_warn": '<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17v.5"/>',
}.items():
    IC.setdefault(k, v)

GOLD_D, GOLD_L, NAVY, IVORY = "#C2AE98", "#76685A", "#283152", "#F4F1EA"

# ═════════ CSS ═════════
CSS = r"""
/* ═════ 변형 B · 1 — 사무소 · 서재 · 개요 (vb-1-) ═════ */
.vb-1-pg [hidden]{display:none!important}
.vb-1-pg .sbar{position:relative;z-index:9}
.vb-1-ib,.vb-1-rd{background:none;border:0;padding:0;font:inherit;color:inherit;cursor:pointer}

/* ── 종이(남청 머리 띠 + 흰 몸 #FCFCFC) — 변형 B의 단 하나의 새 면 ── */
.vb-1-pp{position:relative;background:#FCFCFC;color:#202020;box-shadow:0 0 0 1px rgba(0,0,0,.12),0 10px 24px rgba(0,0,0,.34)}
.ph.lt .vb-1-pp{background:#FCFCFC;box-shadow:0 0 0 1px rgba(0,0,0,.12),0 3px 10px rgba(32,32,32,.07)}
.vb-1-hd{position:relative;display:flex;align-items:center;gap:8px;min-height:28px;padding:0 10px 0 12px;background:#283152;color:#EEEEEE;
  font:400 11.5px/1.4 var(--fsr);letter-spacing:.01em;box-sizing:border-box}
.vb-1-hd.tall{padding:7px 12px;line-height:1.5}
.vb-1-hd .vb-1-hn{margin-left:auto;font:200 16px/1 var(--fd);color:#C2AE98}
/* 종이 몸 = 밝은 변수(.pf.v4g-ink .v4-v 의 먹 값을 이 깊이에서 다시 씀) */
.pf .vb-1-pp .v4-v.lt.vb-1-bd{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6B6B6B;--v4-link:#4B3AA6;--v4-ln:rgba(32,32,32,.13);--v4-ln2:rgba(32,32,32,.34);
  --v4-pn:#FCFCFC;--v4-solid:#FCFCFC;--v4-row:transparent;--v4-in:#FFFFFF;--v4-cur:#E4E7F2;--v4-curbar:#3A4A8C;--v4-gold:#76685A;--v4-danger:#B3261E;
  display:block;padding:10px 12px 12px;color:var(--v4-t1);box-sizing:border-box}
.pf .ph.lt .vb-1-pp .v4-v.lt.vb-1-bd{--v4-pn:#FCFCFC;--v4-solid:#FCFCFC;--v4-in:#FFFFFF}
.vb-1-bd.flush{padding:0!important}
/* 종이 위 목록 줄 — 48px(60dp) · 괘선 1px */
.vb-1-li{display:flex;align-items:center;gap:10px;min-height:48px;padding:4px 6px 4px 10px;border-top:1px solid var(--v4-ln);box-sizing:border-box;cursor:pointer;position:relative}
.vb-1-li:first-child{border-top:0}
.vb-1-li:active,.vb-1-li.prs{background:rgba(32,32,32,.06)}
.vb-1-li .ico{width:28px;height:28px;flex:none;display:grid;place-items:center;color:var(--v4-t2);border:1px solid var(--v4-ln2);box-sizing:border-box}
.vb-1-li .ico.mono{font:600 12px var(--fsr);color:var(--v4-t1)}
.vb-1-li .ico.mono.ch{width:22px}
.vb-1-li .tx{flex:1;min-width:0}
.vb-1-li .tx b{display:block;font:600 12px/1.35 var(--fs);color:var(--v4-t1)}
.vb-1-li .tx i{display:block;font-style:normal;font-size:9.5px;line-height:1.45;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-1-li .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vb-1-li .tx mark{background:none;color:var(--v4-t1);font-weight:700;text-decoration:underline;text-decoration-color:var(--v4-gold);text-underline-offset:2px}
.vb-1-li .end{flex:none;width:24px;display:grid;place-items:center;color:var(--v4-t3)}
.vb-1-li.cur{background:var(--v4-cur);box-shadow:inset 3px 0 0 var(--v4-curbar)}
.vb-1-li.off{opacity:.38;cursor:default}
/* 시트 — 종이가 아래에서 올라옴 */
.vb-1-sheet{position:absolute;left:0;right:0;bottom:0;z-index:6}
.vb-1-hd.sh{display:block;padding:7px 16px 10px;min-height:0}
.vb-1-hd.sh .hdl{display:block;width:30px;height:3px;background:rgba(238,240,247,.4);margin:0 auto 7px}
.vb-1-hd.sh b{display:block;font:400 16px/1.3 var(--fsr);color:#EEEEEE}
.pf .vb-1-sheet .v4-v.lt.vb-1-bd{padding:16px 16px 16px}
.vb-1-dim{position:absolute;inset:0;background:rgba(0,0,0,.58);z-index:5}
.ph.lt .vb-1-dim{background:rgba(32,32,32,.32)}
.vb-1-acts{display:flex;gap:8px;margin-top:16px;justify-content:flex-end}
.vb-1-acts.half>.v4-pill{flex:1}.vb-1-acts.half>.v4-pill>span{width:100%;box-sizing:border-box}
.vb-1-acts.col{flex-direction:column}
.vb-1-acts.m0{margin-top:0}
.vb-1-pg .v4-pill.off{opacity:.38;cursor:default}
/* 종이 위 입력칸 — 오류 */
.vb-1-pg .v4-in.err{border-color:var(--v4-danger)}.vb-1-pg .v4-in.err .lb{color:var(--v4-danger)}
.vb-1-help{font-size:9.5px;line-height:1.45;color:var(--v4-t2);margin-top:4px;padding:0 2px}
.vb-1-help.err{color:var(--v4-danger)}

/* ── 움직임: 종이가 아래에서 올라오고 펴짐 (새 효과) ── */
@keyframes vb-1-rise{from{transform:translateY(100%)}to{transform:none}}
@keyframes vb-1-sink{from{transform:none}to{transform:translateY(100%)}}
@keyframes vb-1-unfold{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes vb-1-up{from{transform:translateY(14px);opacity:0}to{transform:none;opacity:1}}
@keyframes vb-1-fi{from{opacity:0}to{opacity:1}}
@keyframes vb-1-fo{from{opacity:1}to{opacity:0}}
.vb-1-sheet.in{animation:vb-1-rise 300ms cubic-bezier(.05,.7,.1,1) both}
.vb-1-sheet.in>.vb-1-bd{animation:vb-1-unfold 300ms 90ms cubic-bezier(.05,.7,.1,1) both}
.vb-1-sheet.out{animation:vb-1-sink 200ms cubic-bezier(.3,0,.8,.15) both}
.vb-1-dim.in{animation:vb-1-fi 200ms linear both}.vb-1-dim.out{animation:vb-1-fo 200ms linear both}
.vb-1-ov.in{animation:vb-1-fi 150ms linear both}
.vb-1-ov.in .vb-1-pp{animation:vb-1-up 300ms 40ms cubic-bezier(.05,.7,.1,1) both}
.vb-1-ov.in .vb-1-pp>.vb-1-bd{animation:vb-1-unfold 300ms 90ms cubic-bezier(.05,.7,.1,1) both}
.vb-1-go .vb-1-pp.vb-1-rs{animation:vb-1-up 300ms cubic-bezier(.05,.7,.1,1) both}
.vb-1-go .vb-1-pp.vb-1-rs>.vb-1-bd{animation:vb-1-unfold 300ms 90ms cubic-bezier(.05,.7,.1,1) both}
.vb-1-go .vb-1-pp.vb-1-rs.d2{animation-delay:70ms}.vb-1-go .vb-1-pp.vb-1-rs.d2>.vb-1-bd{animation-delay:160ms}
.vb-1-go .vb-1-pp.vb-1-rs.d3{animation-delay:140ms}.vb-1-go .vb-1-pp.vb-1-rs.d3>.vb-1-bd{animation-delay:230ms}
.vb-1-pg .v4-toast.vb-1-tin{animation:vb-1-up 220ms cubic-bezier(.05,.7,.1,1) both}
@media (prefers-reduced-motion:reduce){.vb-1-pg *{animation-delay:0s!important;animation-duration:1ms!important}}
body.rm .vb-1-pg *{animation-delay:0s!important;animation-duration:1ms!important}
.vb-1-rp{font:inherit;font-size:11px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:2px 10px;cursor:pointer;margin-top:6px}

/* ═════ 사무소 ═════ */
.pf.vb-1-hm .scr{background:#111111}
.pf.vb-1-hm .hmsw{position:absolute;inset:0;z-index:0}
.pf.vb-1-hm .lqst.hm6,.pf.vb-1-hm .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0}
.vb-1-home{color:#F3F1EC}
.vb-1-htop{position:absolute;left:6px;right:6px;top:26px;height:40px;display:flex;justify-content:space-between;z-index:3;pointer-events:none}
.vb-1-ib{pointer-events:auto;width:40px;height:40px;display:grid;place-items:center;color:#F3F1EC}
.vb-1-hbot{position:absolute;left:16px;right:16px;bottom:14px;display:flex;flex-direction:column;align-items:center;gap:11px;z-index:3}
.vb-1-hbot .hmts,.vb-1-hbot .vb-1-tx{position:relative;height:80px;margin:0;width:100%}
.vb-1-home .hmt,.vb-1-home .vb-1-tx>div{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px;padding:0 4px}
.vb-1-home .hmt b,.vb-1-home .vb-1-tx b{font:600 19px/1.28 var(--fsr);color:#F3F1EC;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vb-1-home .hmt span,.vb-1-home .vb-1-tx span{font-size:11px;line-height:1.45;color:#D2CFC8}
.vb-1-home .hmt small,.vb-1-home .vb-1-tx small{font-size:9px;line-height:1.4;color:#A9A59D}
.vb-1-ctl{display:flex;align-items:center;gap:11px}
.vb-1-rd{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:rgba(17,17,17,.45);box-shadow:inset 0 0 0 1px rgba(243,241,236,.26);color:#F3F1EC}
.vb-1-rd.off{opacity:.35;cursor:default}
.vb-1-mid{display:grid;justify-items:center}.vb-1-mid>*{grid-area:1/1}
.vb-1-home .v4-pill.pr>span{min-width:66px;font-size:12.5px}
.vb-1-home .vb-1-mid .v4-pill{transition:opacity .15s}
/* 칸 표시 — ◆ 줄(지금 칸 = 아이보리 ◆ + 금 고리), 끝 「+」 */
.vb-1-home .hmdots,.vb-1-dots{display:flex;gap:10px;align-items:center;justify-content:center;height:12px;margin:0}
.vb-1-home .hmdots i,.vb-1-dots i{width:5px;height:5px;border-radius:0;background:none;box-shadow:inset 0 0 0 1px rgba(243,241,236,.55);transform:rotate(45deg);transition:background .2s,box-shadow .2s,transform .2s}
.vb-1-home .hmdots i.on,.vb-1-dots i.on{width:5px;background:#F4F1EA;box-shadow:0 0 0 1.5px #111111,0 0 0 2.5px #C2AE98;transform:rotate(45deg) scale(1.25)}
.vb-1-home .hmdots i.pl,.vb-1-dots i.pl{width:10px;height:10px;transform:none;box-shadow:none;background:none;color:rgba(243,241,236,.5);display:grid;place-items:center}
.vb-1-home .hmdots i.pl.on,.vb-1-dots i.pl.on{color:#F3F1EC;box-shadow:none;background:none;transform:none}
/* 끝 칸 「+」 — 빈 칸 문법(가는 선 사각 + 가운데 +) */
.vb-1-home .hmplus{width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:0;background:rgba(17,17,17,.82);color:#F3F1EC;
  box-shadow:inset 0 0 0 1px rgba(243,241,236,.6),0 8px 20px rgba(0,0,0,.5)}
.vb-1-home .hmplus.vb-1-on{opacity:1;transform:none;pointer-events:auto}
/* 사무소 정리 — 테마를 따르는 화면 · 목록은 종이 */
.vb-1-ar{position:absolute;inset:0;background:#111111;z-index:8}
.ph.lt .vb-1-ar{background:#F4F1EA}
.vb-1-ar .v4-top .v4-pill{margin-right:4px}
.vb-1-arb{position:absolute;left:12px;right:12px;top:82px;bottom:0}
.vb-1-arr{display:flex;align-items:center;gap:6px;min-height:57px;border-top:1px solid var(--v4-ln);position:relative;background:var(--v4-pn)}
.vb-1-arr:first-child{border-top:0}
.vb-1-arr .gr{width:30px;height:46px;flex:none;display:grid;place-items:center;color:var(--v4-t3);cursor:grab}
.vb-1-cv{flex:none;display:block;line-height:0;box-shadow:0 0 0 1px rgba(32,32,32,.28)}
.vb-1-cv svg.art{display:block}
.vb-1-arr .tx{flex:1;min-width:0}
.vb-1-arr .tx b{display:block;color:var(--v4-t1);font:600 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-1-arr .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-1-arr .mo{width:38px;height:46px;flex:none;display:grid;place-items:center;color:var(--v4-t2)}
.vb-1-arr.lift{z-index:2;box-shadow:0 0 0 1px var(--v4-gold),0 12px 22px rgba(0,0,0,.28);margin:0 -4px;padding:0 4px}
.vb-1-drop{height:55px;border:1px dashed var(--v4-ln2);margin:1px 0}
.vb-1-tail{display:flex;align-items:center;gap:10px;height:44px;padding:0 12px;margin-top:6px;border:1px dashed var(--v4-ln2);color:var(--v4-t2);font-size:11px}
.vb-1-mn{position:absolute;right:16px;width:178px;padding:4px;z-index:9;box-shadow:0 14px 30px rgba(0,0,0,.5)}
.vb-1-mn .v4-row{background:none;border-color:transparent;cursor:pointer}
.vb-1-mn .v4-row+.v4-row{margin-top:0;border-top-color:var(--v4-ln)}
.vb-1-mn .v4-row.off{opacity:.38;cursor:default}
.ph.lt .vb-1-mn{box-shadow:0 12px 26px rgba(0,0,0,.16)}
/* 사무소 — 펼친 화면 */
.vb-1-hw{position:absolute;inset:0}
.pf.vb-1-hm .vb-1-hw .hmsw{left:213px}
.vb-1-apn{position:absolute;left:0;top:0;bottom:0;width:213px;background:#161616;border-right:1px solid rgba(238,238,238,.12);padding:22px 10px 12px;display:flex;flex-direction:column;box-sizing:border-box;z-index:4}
.vb-1-apn .wm{font:400 17px/1.3 var(--fsr);color:#eeeeee;padding:0 10px 10px;border-bottom:1px solid rgba(238,238,238,.12);margin-bottom:6px}
.vb-1-apn .v4-row{background:none;border:0;margin:0;font-size:12px}
.vb-1-apn .sp{flex:1}
.vb-1-sum{position:absolute;right:14px;top:14px;bottom:14px;width:208px;background:rgba(17,17,17,.62);border:1px solid rgba(238,238,238,.16);z-index:4;padding:14px 14px 12px;box-sizing:border-box;display:flex;flex-direction:column}
.vb-1-sum .hmsums{position:relative;flex:1;min-height:0}
.vb-1-sum .hmsum{position:absolute;inset:0;opacity:0;display:flex;flex-direction:column;gap:3px}
.vb-1-sum .hmsum b{font:600 17px/1.3 var(--fsr);color:#F3F1EC}
.vb-1-sum .hmsum .i{font-size:11px;line-height:1.5;color:#D2CFC8}
.vb-1-sum .hmsum .m{font-size:9.5px;color:#A9A59D}
.vb-1-sum .sh{font:400 9.5px var(--fsr);color:#8c8c94;letter-spacing:.05em;margin:12px 0 2px}
.vb-1-sum .hc{display:flex;align-items:center;gap:8px;min-height:38px;font-size:11px;color:#e6e6e6;border-top:1px solid rgba(238,238,238,.1)}
.vb-1-sum .op{margin-top:auto;padding-top:10px}
.vb-1-sum .hmjs{display:flex;flex-direction:column}
.vb-1-sum .hmj{display:flex;align-items:center;gap:9px;min-height:38px;padding:0 8px;font:inherit;font-size:11px;color:#d6d6d6;background:none;border:0;text-align:left;cursor:pointer}
.vb-1-sum .hmj i{width:6px;height:6px;transform:rotate(45deg);flex:none}
.vb-1-sum .hmj.on{color:#F3F1EC;background:linear-gradient(90deg,#283152,#283152 55%,transparent);box-shadow:inset 3px 0 0 #8FB2F2}
.vb-1-warea{position:absolute;left:213px;width:314px;bottom:16px;display:flex;justify-content:center;align-items:center;gap:12px;z-index:4}

/* ═════ 서재 ═════ */
.vb-1-sc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.vb-1-cnt{display:flex;align-items:baseline;gap:6px;padding:0 16px 10px;font-size:10px;color:var(--v4-t2)}
.vb-1-cnt .v4-num{font-size:26px;margin-right:8px}
.vb-1-bc{display:block;flex:none;line-height:0;box-shadow:0 0 0 1px var(--v4-ln2)}
.vb-1-bc svg.art{display:block}
.vb-1-hero{margin:0 13px 14px;cursor:pointer}
.vb-1-hero .r1{display:flex;gap:11px}
.vb-1-hero .inf{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px;padding-top:1px}
.vb-1-hero .t{font:600 15.5px/1.25 var(--fsr);color:var(--v4-t1)}
.vb-1-hero .ch{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-1-hero .me{font-size:9.5px;color:var(--v4-t2);line-height:1.35}
.vb-1-q{margin:9px 0 10px;padding:0 0 0 10px;border-left:1px solid var(--v4-ln2);font:400 11px/1.6 var(--fsr);color:#3a3834}
.ph.lt .vb-1-q{color:#3a3834}
.vb-1-q>div{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vb-1-q b{font:600 9.5px var(--fs);color:var(--v4-t1);margin-right:6px}
.vb-1-dot{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
.vb-1-pp .vb-1-dot{background:#C2AE98}
.vb-1-shd{display:flex;align-items:center;justify-content:space-between;padding:0 6px 0 16px}
.vb-1-shd .vb-1-sh{font:400 15px/1.5 var(--fsr);color:var(--v4-t1)}
.vb-1-shd .ac{height:38px;display:flex;align-items:center;gap:2px;padding:0 6px 0 10px;font-size:10.5px;color:var(--v4-t2);cursor:pointer}
.vb-1-shelf{display:flex;gap:11px;padding:6px 13px 0;align-items:flex-start}
.vb-1-bk{position:relative;flex:none;cursor:pointer;touch-action:none}
.vb-1-bk .cp{position:relative;display:block;padding:5px 20px 0 1px;font-size:11px;line-height:1.3;color:var(--v4-t1)}
.vb-1-bk .cp .tl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vb-1-bk .cp .st{display:inline-block;vertical-align:-1px;margin-right:2px;color:var(--v4-gold)}
.vb-1-bk .cp i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.vb-1-bk .mo{position:absolute;right:-12px;top:-4px;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.vb-1-bk.prs .vb-1-bc{box-shadow:0 0 0 1px var(--v4-gold)}
.vb-1-semp{padding:20px 22px;text-align:center}
.vb-1-semp b{display:block;font:400 13px/1.35 var(--fsr);color:var(--v4-t1)}
.vb-1-semp span{display:block;font-size:10px;color:var(--v4-t2);margin-top:4px;line-height:1.5}
/* 떠 있는 주 단추 — 아이보리 알약 + 먹 테(종이 위에 떠도 경계가 보이게) */
.vb-1-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.vb-1-pg .v4-v .v4-pill.pr.vb-1-fab{--b:#111111;padding:1.2px}
.vb-1-pg .v4-v .v4-pill.vb-1-fab>span{height:42px;padding:0 24px}
.vb-1-pg .ph.lt .v4-v .v4-pill.pr.vb-1-fab{--b:#202020}
.ph.lt .vb-1-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.16))}
/* 종이 목록 위에 뜨는 FAB(개요) = 먹 알약 + 아이보리 글 — 아이보리 위 아이보리 알약은 1px 테로만 갈려 묻힘 */
.vb-1-pg .v4-v .v4-pill.pr.vb-1-fab.ink{--f:#202020;--t:#F4F1EA;--b:rgba(244,241,234,.5)}
.vb-1-pg .ph.lt .v4-v .v4-pill.pr.vb-1-fab.ink{--b:#202020}
.vb-1-lmn{width:172px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5);display:none}
.vb-1-lmn.on{display:block}
.vb-1-lmn .v4-row{cursor:pointer;background:none;border-color:transparent;font-size:11.5px;padding-left:8px}
.vb-1-lmn .v4-row+.v4-row{margin-top:0;border-top-color:var(--v4-ln)}
.ph.lt .vb-1-lmn{box-shadow:0 12px 26px rgba(0,0,0,.16)}
.vb-1-drw .ph0{padding:0 8px 10px;margin-bottom:6px;border-bottom:1px solid var(--v4-ln)}
.vb-1-drw .ph0 b{display:block;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vb-1-drw .v4-row{font-size:12px;background:none;border:0;margin:0;padding-left:10px}
.vb-1-drw .sp{flex:1}
.vb-1-dlg{top:50%;transform:translateY(-50%)}
.vb-1-dlg .v4-band{font-size:15px;line-height:1.55}
.vb-1-first{position:absolute;left:0;right:0;top:74px;bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:30px}
.vb-1-first .vb-1-acts{width:100%;margin-top:10px}
.vb-1-live .v4-toast{display:none}.vb-1-live .v4-toast.on{display:flex}
/* 서재 — 펼친 화면 */
.vb-1-lw{position:absolute;inset:0}
.vb-1-lw .vb-1-apn{background:#161616}
.ph.lt .vb-1-apn{background:#ECE9E1;border-right-color:rgba(32,32,32,.12)}
.ph.lt .vb-1-apn .wm{color:#202020;border-bottom-color:rgba(32,32,32,.12)}
.vb-1-pil{position:absolute;left:234px;top:18px;bottom:18px;width:198px;display:flex;flex-direction:column;gap:12px}
.vb-1-pil .tt{line-height:1.2}
.vb-1-pil .tt small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vb-1-pil .tt b{display:block;font:400 19px/1.3 var(--fsr);color:var(--v4-t1)}
.vb-1-pil .vb-1-cnt{padding:2px 0 0}
.vb-1-pil .vb-1-hero{margin:0;flex:1;display:flex;flex-direction:column}
.pf .vb-1-pil .vb-1-pp .v4-v.lt.vb-1-bd{flex:1;display:flex;flex-direction:column}
.vb-1-pil .vb-1-hero .big{line-height:0;margin-bottom:10px}
.vb-1-pil .vb-1-hero .inf{flex:none}
.vb-1-pil .vb-1-hero .vb-1-q{margin-bottom:12px}
.vb-1-pil .vb-1-hero .v4-pill.wd{margin-top:auto}
.vb-1-pil .vb-1-hero .vb-1-q>div{-webkit-line-clamp:5}
.vb-1-grid{position:absolute;left:453px;right:0;top:12px;bottom:0}
.vb-1-grid .tools{display:flex;justify-content:flex-end;padding-right:6px}
.vb-1-grid .tools span{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2)}
.vb-1-grid .vb-1-shd{padding:0 14px 0 0}
.vb-1-grid .cells{display:grid;grid-template-columns:repeat(3,85px);gap:15px;padding:8px 0 0}

/* ═════ 개요 ═════ */
.vb-1-os{position:absolute;left:0;right:0;top:74px;bottom:0;overflow-y:auto;padding:4px 13px 84px;scrollbar-width:none;box-sizing:border-box}
.vb-1-os::-webkit-scrollbar{display:none}
.vb-1-sv{display:flex;align-items:center;gap:3px;padding:0 10px 0 4px;font-size:9.5px;color:var(--v4-t2);flex:none;white-space:nowrap}
.vb-1-ohd{display:flex;gap:12px;align-items:flex-start;margin:2px 0 12px}
.vb-1-ocv{position:relative;flex:none;line-height:0;box-shadow:0 0 0 1px var(--v4-ln2);cursor:pointer}
.vb-1-ocv .pen{position:absolute;right:-6px;bottom:-6px;width:20px;height:20px;display:grid;place-items:center;background:var(--v4-solid);color:var(--v4-t1);box-shadow:0 0 0 1px var(--v4-ln2)}
.vb-1-ocv.none{width:82px;height:46px;display:grid;place-items:center;color:var(--v4-t3);box-shadow:inset 0 0 0 1px var(--v4-ln2)}
.vb-1-ott{flex:1;min-width:0;padding-top:1px}
.vb-1-ott .t{font:600 17px/1.25 var(--fsr);color:var(--v4-t1)}
.vb-1-ott .l{font-size:11px;line-height:1.5;color:var(--v4-t2);margin-top:3px}
.vb-1-ott .l.ph0{color:var(--v4-t3)}
.vb-1-find{display:flex;align-items:center;gap:8px;min-height:40px;padding:0 4px 0 12px;border:1px solid var(--v4-ln2);background:var(--v4-in);color:var(--v4-t3);font-size:11.5px;box-sizing:border-box;margin-bottom:12px}
.vb-1-find .q{flex:1;color:var(--v4-t1)}
.vb-1-find .q .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-3px}
.vb-1-find .x{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2)}
.vb-1-find.on{border-color:var(--v4-gold)}
.vb-1-ct{margin-bottom:12px}
.vb-1-ct .vb-1-q{margin:0 0 10px;font-size:11.5px}
.vb-1-ct .vb-1-q.e{border-left:0;padding:0;font:400 11px/1.55 var(--fs);color:var(--v4-t2)}
.vb-1-cat{margin-bottom:10px}
.vb-1-split{height:12px;background:#111111;margin:0 -1px}
.ph.lt .vb-1-split{background:#F4F1EA}
.vb-1-split+.vb-1-li,.vb-1-split+.vb-1-g2 .vb-1-li{border-top:0}
.vb-1-ofab{right:13px;bottom:16px}
/* 새 문서 시트 */
.vb-1-dsh{max-height:calc(100% - 34px);display:flex;flex-direction:column}
.pf .vb-1-dsh .v4-v.lt.vb-1-bd{overflow-y:auto;scrollbar-width:none;flex:1;min-height:0}
.vb-1-kinds{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;position:relative;margin-bottom:14px}
.vb-1-kinds .v4-pill{width:100%}
.vb-1-kinds .v4-pill>span{padding:0 6px;font-family:var(--fs);font-size:11.5px}
.vb-1-kinds .v4-pill>span::before,.vb-1-kinds .v4-pill>span::after{display:none}
.vb-1-pg .vb-1-kinds .v4-pill{--b:rgba(32,32,32,.24)}
.vb-1-pg .vb-1-kinds .v4-pill.on{--b:var(--v4-gold);--f:#ECE6DA;--t:var(--v4-t1)}
.vb-1-pg .vb-1-kinds .v4-pill.on>span{font-weight:700}
.vb-1-f{margin-top:13px}
.vb-1-f .v4-in{gap:6px}
.vb-1-f .v4-in .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-1-f .v4-in .dd{flex:none;color:var(--v4-t2)}
.vb-1-yr{display:flex;gap:8px;align-items:center}.vb-1-yr .v4-in{flex:1}
.vb-1-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:12px;color:var(--v4-t1)}
.vb-1-ck i{width:15px;height:15px;border:1px solid var(--v4-ln2);display:grid;place-items:center;font-style:normal;font-size:10px;color:#F4F1EA}
.vb-1-ck.on i{background:#202020;border-color:#202020}
.vb-1-kmn{position:absolute;right:0;top:88px;width:150px;padding:4px;z-index:7;display:none;box-shadow:0 10px 24px rgba(0,0,0,.4)}
.vb-1-kmn.open{display:block}
.vb-1-kmn .v4-row{cursor:pointer;background:none;border-color:transparent;min-height:42px}
.vb-1-kmn .v4-row+.v4-row{margin-top:0;border-top-color:var(--v4-ln)}
.vb-1-hide{display:none!important}
/* 프로젝트 패널(서랍) */
.vb-1-ppn{width:236px!important}
.vb-1-ppn .nm{font:400 16px/1.3 var(--fsr);color:var(--v4-t1);padding:0 8px}
.vb-1-ppn .ln{width:28px;height:1px;background:var(--v4-ln2);margin:8px 8px 10px}
.vb-1-ppn .sq{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;padding:0 4px 8px}
.vb-1-ppn .sq span{height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln);color:var(--v4-t2)}
.vb-1-ppn .sq span.on{color:var(--v4-gold);border-color:var(--v4-gold)}
.vb-1-ppn .fd{display:flex;align-items:center;gap:8px;height:38px;margin:0 4px 6px;padding:0 10px;border:1px solid var(--v4-ln2);background:var(--v4-in);color:var(--v4-t3);font-size:11px}
.vb-1-ppn .v4-row{background:none;border:0;margin:0;min-height:40px;font-size:12px;padding-left:10px}
.vb-1-ppn .ps{flex:1;min-height:0;overflow:hidden;border-top:1px solid var(--v4-ln);margin-top:4px;-webkit-mask-image:linear-gradient(#000 calc(100% - 24px),transparent);mask-image:linear-gradient(#000 calc(100% - 24px),transparent)}
.vb-1-ppn .pl{font:400 9.5px var(--fsr);color:var(--v4-t3);padding:10px 10px 3px;letter-spacing:.04em}
.vb-1-ppn .pd{display:flex;align-items:center;min-height:38px;padding:0 10px;font-size:11px;color:var(--v4-t2)}
.vb-1-ppn .pd .no{width:12px;flex:none}
.vb-1-ppn .pd em{font-style:normal;color:var(--v4-t1)}
.vb-1-ppn .pd .vb-1-dot{margin-left:7px}
.vb-1-ppn.perm{position:absolute;left:0;top:0;bottom:0;border-width:0 1px 0 0;padding:20px 10px 10px;display:flex;flex-direction:column;width:213px!important;z-index:2}
/* 개요 — 펼친 화면 */
.vb-1-owc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.vb-1-owc .v4-top{top:0}
.vb-1-owc .vb-1-os{top:50px;padding:6px 20px 80px}
.vb-1-ctw .vb-1-bd{display:flex!important;align-items:center;gap:16px}
.vb-1-ctw .vb-1-q{flex:1;margin:0}
.vb-1-ctw .vb-1-q>div{-webkit-line-clamp:3}
.vb-1-g2{display:grid;grid-template-columns:1fr 1fr;column-gap:14px}
.vb-1-g2 .vb-1-li:nth-child(2){border-top:0}

/* 상태 견본 판 */
.vb-1-states{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;width:640px;padding:16px;background:#111111;color:#eeeeee;border-radius:14px;box-sizing:border-box}
.vb-1-states.lt{background:#FCFCFC;color:#202020}
.vb-1-states .vb-1-scap{grid-column:1/-1;font-size:12px;color:#b4b4b4;line-height:1.5}
.vb-1-states.lt .vb-1-scap{color:#646464}
.vb-1-states .vb-1-slab{font-size:9.5px;color:#8c8c94;margin:0 0 4px}
.vb-1-states.lt .vb-1-slab{color:#6B6B6B}
.vb-1-sk{height:10px;background:linear-gradient(90deg,rgba(32,32,32,.08),rgba(32,32,32,.14),rgba(32,32,32,.08));margin:6px 0}
.vb-1-sk.s{width:55%}.vb-1-sk.m{width:78%}
"""


# ═════════ 공통 조각 ═════════
def fig(body, dark=True, cls="", label="", sub="", tag="", rp=False):
    f = phone(body, "ink", dark, cls=f"v4 v4g-ink vb-1-pg {cls}".strip(), label=label, sub=sub, tag=tag)
    if rp:
        f = f.replace("</figcaption>", '<button type="button" class="vb-1-rp" data-vb1rp>다시 재생</button></figcaption>', 1)
    return f


def wfig(body, dark=True, cls="", label="", sub="", w=760, h=560, rp=False):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h).replace('class="pf wide"', f'class="pf wide v4 v4g-ink vb-1-pg {cls}"', 1)
    if rp:
        f = f.replace("</figcaption>", '<button type="button" class="vb-1-rp" data-vb1rp>다시 재생</button></figcaption>', 1)
    return f


def paper(body, head=None, cls="", attrs="", bd_cls=""):
    """종이 한 장. head=None → 띠 없이 몸만(앱에 얹을 글이 없을 때), 문자열 → 남청 머리 띠(앱에 있는 글만)."""
    hd = "" if head is None else f'<div class="vb-1-hd">{head}</div>'
    return f'<div class="vb-1-pp {cls}" {attrs}>{hd}<div class="v4-v lt vb-1-bd {bd_cls}">{body}</div></div>'


def sheet(title, body, cls="", attrs=""):
    return (f'<div class="vb-1-pp vb-1-sheet {cls}" {attrs}><div class="vb-1-hd sh"><span class="hdl"></span><b>{title}</b></div>'
            f'<div class="v4-v lt vb-1-bd">{body}</div></div>')


def li(title, sub="", icon=None, mono=None, chev=True, cls="", two=False, chap=False, attrs=""):
    if mono:
        cell = f'<span class="ico mono{" ch" if chap else ""}">{mono}</span>'
    elif icon:
        cell = f'<span class="ico">{ic(icon, 15, 1.5)}</span>'
    else:
        cell = ""
    sb = f'<i{" class=two" if two else ""}>{sub}</i>' if sub else ""
    end = f'<span class="end">{ic("chevr", 14, 1.6)}</span>' if chev else ""
    return f'<div class="vb-1-li {cls}" {attrs}>{cell}<span class="tx"><b>{title}</b>{sb}</span>{end}</div>'


def acts(*pills, half=True, cls=""):
    return f'<div class="vb-1-acts{" half" if half else ""}{" " + cls if cls else ""}">{"".join(pills)}</div>'


# ═════════════════════════════════════════════
# ① 사무소
# ═════════════════════════════════════════════
PROJ = [  # (제목, 한 줄 소개, 날짜, 표지, 원고 장, 위키, 바로 가기 점 = 모래시계 빛 색)
    ("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:12", "palace", 6, 14, "#8FB2F2"),
    ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 21:40", "archive", 3, 9, "#C2AE98"),
    ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#BDB6CF"),
    ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "12월 2일", "lab", 1, 7, "#8F72E6"),
]
NP = len(PROJ)
NEW_TX = ("새 프로젝트", "여기서 새 프로젝트를 시작해요", "서재에 넣어 두고, 즐겨찾기하면 여기에 떠요")
RECENT_CH = [("2장 · 연회 다음 날", "3장 · 식기장 앞에서", "1장 · 연회"), ("사건 12 · 왕립 감찰원", "위키 · 리안"),
             ("1장 · 회랑", "위키 · 봉인된 편지"), ("위키 · 실버리움", "1장 · 녹는점")]
NAME_MAP = {"유리등 항로": PROJ[0][0], "소금 공국 연대기": PROJ[1][0], "잿빛 정원의 아이들": PROJ[2][0], "등대지기 노트": PROJ[3][0]}


def _stage(lit=1, hue=None, still=False, extra=""):
    hue = hue or HUE[0]
    cls = "lqst hm6 fb" + (" hmb" if still else "")
    on = " vb-1-on" if lit == 0 else ""
    return (f'<div class="{cls}" data-bud="{60000 if still else 160000}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga"{extra}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus{on}" data-hm="new" aria-label="새 프로젝트" tabindex="-1">{ic("plus", 22, 1.5)}</button></div>')


def _sw(cls="hmsw fbsw", style=""):
    st = f' style="{style}"' if style else ""
    return (f'class="{cls}" tabindex="0" role="group" aria-roledescription="프로젝트 넘기기"{st} '
            f'aria-label="{PROJ[0][0]}, 즐겨찾기 {NP}개 가운데 1번째. 좌우 화살표로 넘기기, Enter로 열기"')


def _htop():
    return (f'<div class="vb-1-htop"><button class="vb-1-ib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>'
            f'<button class="vb-1-ib" aria-label="서재">{ic("book", 19, 1.5)}</button></div>')


def _hmt(k, active=False):
    if k >= NP:
        t, i, m = NEW_TX
        return f'<div class="hmt new" data-k="{k}" aria-hidden="{"false" if active else "true"}"><b>{t}</b><span>{i}</span><small>{m}</small></div>'
    t = PROJ[k]
    return f'<div class="hmt" data-k="{k}" aria-hidden="{"false" if active else "true"}"><b>{t[0]}</b><span>{t[1]}</span><small>{t[2]}</small></div>'


def _dots(k=None, live=True):
    cls = "hmdots" if live else "vb-1-dots"
    return (f'<div class="{cls}" aria-hidden="true">' + "".join(f'<i data-k="{i}"{" class=on" if i == k else ""}></i>' for i in range(NP))
            + f'<i class="pl{" on" if k == NP else ""}" data-k="{NP}">{ic("plus", 9, 2)}</i></div>')


def _ctl(end=False, live=True):
    prev = f'<button type="button" class="vb-1-rd{" off" if (not live and False) else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("vb1_l", 19, 1.6)}</button>'
    nxt = f'<button type="button" class="vb-1-rd{" off" if end else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 19, 1.6)}</button>'
    op = pill("열기", "pr", icon="book", cls="hmgo", attrs='data-hm="open"')
    nw = pill("새 프로젝트", "pr", icon="plus", attrs='data-vb1="new"')
    if not live:
        op = "" if end else op
        nw = nw if end else ""
    else:
        nw = nw.replace('<button class="', '<button style="opacity:0;pointer-events:none" class="', 1)
    return f'<div class="vb-1-ctl">{prev}<div class="vb-1-mid">{op}{nw}</div>{nxt}</div>'


def _new_sheet(cls="", attrs="", focus=True):
    body = (field("제목", placeholder="예: 유리등 항로", focus=focus) + field("한 줄 소개 (나중에 써도 돼요)", placeholder="이 이야기는…")
            + acts(pill("취소", attrs='data-vb1="cancel"'), pill("만들기", "pr", attrs='data-vb1="make"')))
    return sheet("새 프로젝트", body, cls=cls, attrs=attrs)


def _arrange(menu_on=None, lift=False, live=False):
    """사무소 정리 — 위 막대(✕ · 2단 머리 · 완료) + 종이 목록(머리 띠 = 앱 안내 글)."""
    tb = top("사무소 정리", small=f"즐겨찾기 {NP}개", lead="v4_x", right=(), lead_attrs='data-vb1="done" aria-label="닫기"')
    tb = tb[: -len("</div>")] + pill("완료", "pr", attrs='data-vb1="done"') + "</div>"
    rows = []
    order = [0, 1, 2, 3]
    for n, i in enumerate(order):
        t = PROJ[i]
        cls = ""
        if lift and n == 2:
            rows.append('<div class="vb-1-drop" aria-hidden="true"></div>')
            continue
        r = (f'<div class="vb-1-arr{cls}"><span class="gr">{ic("vb1_grip", 16, 1)}</span>'
             f'<span class="vb-1-cv">{art(t[3], 30, 40)}</span>'
             f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
             f'<span class="mo" role="button" aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></div>')
        rows.append(r)
    lifted = ""
    if lift:
        t = PROJ[2]
        lifted = (f'<div class="vb-1-arr lift" style="position:absolute;left:12px;right:12px;top:{82 + 46 + 10 + 57 * 2 - 16}px">'
                  f'<span class="gr">{ic("vb1_grip", 16, 1)}</span><span class="vb-1-cv">{art(t[3], 30, 40)}</span>'
                  f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span><span class="mo">{ic("v4_more", 16, 1.6)}</span></div>')
    tail = f'<div class="vb-1-tail">{ic("plus", 14, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div>'
    lst = paper("".join(rows) + tail, head="끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.", cls="vb-1-rs", bd_cls="arl")
    lst = lst.replace('<div class="vb-1-hd">', '<div class="vb-1-hd tall">', 1)
    mn = ""
    if menu_on is not None:
        y = 82 + 46 + 10 + 57 * (menu_on + 1) - 8
        mn = (f'<div class="v4-pn vb-1-mn" style="top:{y}px">'
              + row("앞으로 옮기기", icon="vb1_up", cls="off" if menu_on == 0 else "")
              + row("뒤로 옮기기", icon="vb1_dn", cls="off" if menu_on == NP - 1 else "")
              + row("서재에서 보기", icon="book") + row("즐겨찾기에서 빼기", icon="vb1_staro") + "</div>")
    return (f'<div class="vb-1-ar vb-1-ov"{" hidden" if live else ""}>{tb}<div class="vb-1-arb">{lst}</div>{lifted}{mn}</div>')


def home_live():
    texts = "".join(_hmt(k, k == 0) for k in range(NP + 1))
    st = (f'<div {_sw()}>{_stage()}</div>' + _htop()
          + f'<div class="vb-1-hbot"><div class="hmts">{texts}</div>{_ctl()}{_dots()}</div>')
    over = ('<div class="vb-1-dim" hidden></div>' + _new_sheet(attrs="hidden") + _arrange(live=True)
            + toast("", cls="vb-1-ht", style="bottom:150px;display:none"))
    body = f'<div class="v4-v v4-s ink vb-1-home">{st}{over}</div>'
    f = fig(body, cls="vb-1-hm vb-1-hmlive", label="① 사무소 — 기본 (실시간 무대 · 눌러 보기)",
            sub="좌우로 끌거나 ‹ ›를 눌러 넘겨 보세요 — 빛 색 · 이름이 바뀌고 아래 ◆ 줄의 지금 칸이 옮겨 갑니다(앱 넘기기 320ms 강조 감속 · ‹ › 420ms 표준, home.js 원본 그대로). "
                "끝 칸에서 「새 프로젝트」(또는 모래시계 자리 「+」) → 종이 시트가 아래에서 올라오고 몸이 펴집니다. 무대를 0.5초 길게 누르면 사무소 정리. "
                "「열기」의 녹는 전환은 앱 효과 그대로(여기선 생략, 알림만). 앱 기본 보기는 현상 액자(설정 › 홈 보기) — 이 그림은 모래시계 보기.")
    return f.replace('class="ph ', 'data-hmp="fb" data-start="0" data-face="0" class="ph hm ', 1)


def _static_home(k, extra="", sheet_open=False):
    end = k >= NP
    hue = HUE_OFF if end else HUE[k]
    tx = _hmt(k, True).replace('class="hmt', 'class="vb1t', 1)
    st = (f'<div class="hmsw fbsw">{_stage(lit=0 if end else 1, hue=hue, still=True)}</div>' + _htop()
          + f'<div class="vb-1-hbot"><div class="vb-1-tx">{tx}</div>{_ctl(end=end, live=False)}{_dots(k, live=False)}</div>')
    return f'<div class="v4-v v4-s ink vb-1-home">{st}{extra}</div>'


def home_end():
    return fig(_static_home(NP), cls="vb-1-hm",
               label="② 끝 칸 — 새 프로젝트",
               sub="끝까지 넘기면 빛이 꺼져 은회색(모래가 멈춤 — 빛 700ms 강조 감속, 앱 그대로). 모래시계 자리 「+」는 빈 칸 문법(가는 선 사각 50px = 64dp + 가운데 +), "
                   "가운데 단추는 「새 프로젝트」, › 는 흐림(35%), ◆ 줄은 끝 「+」만 밝게. 3D 무대는 한 번 그린 정지 그림(실시간 무대 수를 아낌).")


def home_sheet():
    extra = '<div class="vb-1-dim"></div>' + _new_sheet(cls="vb-1-ss")
    return fig(_static_home(NP, extra), cls="vb-1-hm vb-1-anim", rp=True,
               label="③ 「새 프로젝트」 → 종이 시트 (새 효과)",
               sub="남청 머리 띠(손잡이 + 「새 프로젝트」) + 흰 종이 몸(#FCFCFC). 띠가 아래에서 올라오고(300ms · 강조 감속 0.05, 0.7, 0.1, 1), 몸이 위에서 아래로 펴짐(240ms · 90ms 늦게 · 표준 0.2, 0, 0, 1). "
                   "닫기는 200ms 강조 가속으로 내려감. 고른 칸 = 금 테(밝은 금 #76685A), 주 단추는 종이 위라 먹 알약 + 아이보리 글. 글 · 순서 · 반반 단추는 앱 그대로(Library.kt NewProjectSheet). 글쇠판은 그리지 않음.")


def home_arrange():
    body = f'<div class="v4-v v4-s ink vb-1-home" style="background:#111">{_arrange(menu_on=0)}</div>'
    return fig(body, cls="vb-1-hm vb-1-anim", rp=True,
               label="④ 사무소 정리 — 무대를 길게 누르면",
               sub="테마를 따르는 화면(앱 그대로). 위 막대 = 바늘 ✕ · 2단 머리(「즐겨찾기 4개」 / 「사무소 정리」) · 「완료」 아이보리 알약. 줄 목록은 종이 한 장 — 머리 띠에 앱 안내 글, "
                   "줄 57px(72dp) = 손잡이 · 표지 · 제목 · 소개 · 날짜 · ⋮. ⋮ = 먹 판 메뉴(첫 줄은 「앞으로 옮기기」 꺼짐). 끝 칸 「늘 맨 끝」 점선은 앱 그대로.")


def home_drag():
    body = f'<div class="v4-v v4-s">{_arrange(lift=True)}</div>'
    return fig(body, dark=False, cls="vb-1-hm",
               label="⑤ 밝게 — 사무소 정리 · 줄을 끄는 중",
               sub="밝은 테마 바탕은 4판 키트 아이보리 #F4F1EA, 종이 몸은 어둡게와 같은 #FCFCFC + 1dp 선 rgba(0,0,0,.12). 머리 띠는 밝게에서도 남청. "
                   "든 줄 = 금 테(고른 것) + 그림자, 놓일 자리 = 점선 칸(앱 그대로). 사무소 무대는 앱처럼 밝은 테마에서도 먹이라 ①과 같아 다시 그리지 않음.")


def home_empty():
    tx = ('<div class="vb-1-tx" style="height:auto"><div style="position:static;gap:6px"><b>사무소가 비어 있어요</b>'
          '<span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div></div>')
    st = (f'<div class="hmsw fbsw">{_stage(lit=0, hue=HUE_OFF, still=True)}</div>' + _htop()
          + f'<div class="vb-1-hbot">{tx}{pill("서재로", "pr", icon="book")}</div>')
    body = f'<div class="v4-v v4-s ink vb-1-home">{st}</div>'
    return fig(body, cls="vb-1-hm",
               label="⑥ 빈 사무소 — 즐겨찾기가 없을 때",
               sub="빛 꺼진 무대 가운데 「+」(누르면 새 프로젝트), 아래 명조 한 줄 + 안내 + 「서재로」 알약. ‹ › · ◆ 줄은 없다(앱 그대로). "
                   "빈 화면 문법(가는 선 + 명조 한 줄 + 다음 안내 — 신문 「소식 없음」).")


def home_wide():
    panel = ('<div class="vb-1-apn"><div class="wm">Civilight</div>'
             + row("사무소", icon="hour", cls="v4-cur") + row("서재", icon="book", end="진행 중 3")
             + row("즐겨찾기", icon="vb1_staro", end="4") + row("조사 수첩", icon="vb1_books")
             + '<hr style="border:0;height:1px;background:rgba(238,238,238,.12);margin:6px 4px">' + row("기밀 서고", icon="lock")
             + '<span class="sp"></span>' + row("웹에 연결", icon="vb1_qr") + row("설정", icon="set") + '</div>')
    sums = ""
    OPEN_W = pill("열기", "pr", icon="book", cls="wd", attrs='data-hm="open"')
    NEW_W = pill("새 프로젝트", "pr", icon="plus", cls="wd", attrs='data-hm="new"')
    for k in range(NP + 1):
        hid = "false" if k == 0 else "true"
        if k < NP:
            t = PROJ[k]
            rc = "".join(f'<div class="hc">{ic("pen", 13, 1.5)}<span>{c}</span></div>' for c in RECENT_CH[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{hid}"><b>{t[0]}</b><span class="i">{t[1]}</span>'
                     f'<span class="m">{t[2]} · 원고 {t[4]}장 · 위키 {t[5]}</span><span class="sh">최근에 쓴 곳</span>{rc}'
                     f'<div class="op">{OPEN_W}</div></div>')
        else:
            sums += (f'<div class="hmsum new" data-k="{k}" aria-hidden="true"><b>{NEW_TX[0]}</b><span class="i">{NEW_TX[1]}</span>'
                     f'<span class="m">{NEW_TX[2]}</span><div class="op">{NEW_W}</div></div>')
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i style="background:{p[6]}"></i>{p[0]}</button>' for k, p in enumerate(PROJ))
    summ = f'<div class="vb-1-sum"><div class="hmsums">{sums}</div><span class="sh">프로젝트 바로 가기</span><div class="hmjs">{jump}</div></div>'
    stage = (f'<div class="lqst hm6 fb" data-bud="230000" data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6" data-lit="1" data-hue="{HUE[0]}" data-cmode="ga">'
             f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="빛나는 수정 모래시계 — 패널 오른쪽 끝까지 꽉 찬 무대"></canvas>'
             f'<button type="button" class="hmplus" data-hm="new" aria-label="새 프로젝트" tabindex="-1" style="left:28.85%">{ic("plus", 22, 1.5)}</button></div>')
    area = (f'<div class="vb-1-warea"><button type="button" class="vb-1-rd" data-hm="prev" aria-label="이전 프로젝트">{ic("vb1_l", 18, 1.6)}</button>'
            f'{_dots()}<button type="button" class="vb-1-rd" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button></div>')
    inner = (f'<div class="v4-v v4-s ink vb-1-home vb-1-hw"><div {_sw()}>{stage}</div>{panel}{summ}{area}'
             + toast("", cls="vb-1-ht", style="left:240px;right:250px;bottom:70px;display:none") + '</div>')
    f = wfig(inner, cls="vb-1-hm vb-1-hmlive",
             label="⑦ 펼친 화면 — 앱 패널 · 무대 · 옆 요약 (실시간)",
             sub="앱 그대로 앱 패널(280dp)이 늘 보이고 ≡ 가 없다. 지금 있는 곳 「사무소」 = 남청 판 + 세로 띠. 모래시계는 무대 폭 58% 안 가운데, 아래 ‹ ◆ 줄 ›. "
                 "옆 요약은 앱의 「뒤 배경 처리」 설정(어둡게만 · 배경 블러 · 서리유리)을 따르는 판이라 종이로 바꾸지 않았다 — 여기선 어둡게만. 「프로젝트 바로 가기」 지금 줄 = 남청 판, 앞 ◆ = 모래시계 빛 색(앱 상태).")
    return f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph hm ', 1)


HOME_JS = r"""<script>
window.VB1=window.VB1||(()=>{
  const rm=()=>matchMedia('(prefers-reduced-motion: reduce)').matches||document.body.classList.contains('rm');
  const open=(sh,dim)=>{[sh,dim].forEach(x=>{if(!x)return;x.hidden=false;x.classList.remove('out','in');void x.offsetWidth;x.classList.add('in');});};
  const close=(sh,dim,cb)=>{[sh,dim].forEach(x=>{if(!x)return;x.classList.remove('in');x.classList.add('out');});
    setTimeout(()=>{[sh,dim].forEach(x=>{if(!x)return;x.hidden=true;x.classList.remove('out');});cb&&cb();},rm()?0:210);};
  const say=(ts,t,ms)=>{if(!ts)return;ts.querySelector('b').textContent=t;ts.style.display='flex';ts.classList.remove('vb-1-tin');void ts.offsetWidth;ts.classList.add('vb-1-tin');
    clearTimeout(ts._t);ts._t=setTimeout(()=>{ts.style.display='none';},ms||2600);};
  // 화면에 들어오면 종이가 올라오고 펴짐(한 번) · 「다시 재생」
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vb-1-go');io.unobserve(e.target);}}),{threshold:.4});
  const arm=()=>{document.querySelectorAll('.pf.vb-1-anim .ph').forEach(p=>io.observe(p));
    document.querySelectorAll('[data-vb1rp]').forEach(b=>b.addEventListener('click',()=>{const p=b.closest('figure').querySelector('.ph');
      p.classList.remove('vb-1-go');void p.offsetWidth;p.classList.add('vb-1-go');
      p.querySelectorAll('.vb-1-ss').forEach(s=>{s.classList.remove('in');void s.offsetWidth;s.classList.add('in');});}));
    document.querySelectorAll('.pf.vb-1-anim .ph .vb-1-ss').forEach(s=>{const p=s.closest('.ph');
      const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){s.classList.add('in');o.disconnect();}}),{threshold:.4});o.observe(p);});};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',arm);else arm();
  return {rm,open,close,say};
})();
document.addEventListener('DOMContentLoaded',()=>{
  const MAP=__MAP__;
  const fix=s=>{let o=s||'';for(const k in MAP)o=o.split(k).join(MAP[k]);return o;};
  document.querySelectorAll('.pf.vb-1-hmlive .ph').forEach(ph=>{
    const sw=ph.querySelector('.hmsw'), ts=ph.querySelector('.vb-1-ht');
    const tidy=()=>{const a=sw.getAttribute('aria-label'),b=fix(a);if(a!==b)sw.setAttribute('aria-label',b);
      const lv=ph.querySelector('.hmlive');if(lv){const t=fix(lv.textContent);if(t!==lv.textContent)lv.textContent=t;}};
    new MutationObserver(tidy).observe(ph,{subtree:true,attributes:true,attributeFilter:['aria-label'],childList:true,characterData:true});tidy();
    // ‹ › 끔 · 「열기」 ↔ 「새 프로젝트」 · 끝 칸 「+」 (home.js가 바꾸는 값을 따라감)
    const texts=[...ph.querySelectorAll('.hmt')], N=texts.length-1;
    const prev=ph.querySelector('.vb-1-rd[data-hm=prev]'), next=ph.querySelector('.vb-1-rd[data-hm=next]'), op=ph.querySelector('.vb-1-ctl .hmgo'), nw=ph.querySelector('[data-vb1=new]');
    const sync=()=>{const k=texts.findIndex(t=>t.getAttribute('aria-hidden')==='false');
      if(prev)prev.classList.toggle('off',k<=0); if(next)next.classList.toggle('off',k>=N);
      if(op&&nw){const o=+(op.style.opacity||1), v=(1-o).toFixed(2); if(nw.style.opacity!==v)nw.style.opacity=v; const pe=k>=N?'':'none'; if(nw.style.pointerEvents!==pe)nw.style.pointerEvents=pe;}};
    texts.forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));
    if(op)new MutationObserver(sync).observe(op,{attributes:true,attributeFilter:['style']});
    sync();
    const sh=ph.querySelector('.vb-1-sheet'), dim=ph.querySelector('.vb-1-dim'), ar=ph.querySelector('.vb-1-ar');
    const openAr=()=>{if(!ar)return;ar.hidden=false;ar.classList.remove('in');void ar.offsetWidth;ar.classList.add('in');};
    ph.addEventListener('click',e=>{
      const b=e.target.closest('[data-hm="new"],[data-hm="open"],[data-vb1]'); if(!b)return;
      const a=b.dataset.vb1||b.dataset.hm;
      if(a==='new'){e.stopPropagation(); if(sh)VB1.open(sh,dim); else VB1.say(ts,'새 프로젝트 — 종이 시트(①에서 눌러 보기)');}
      else if(a==='open'){e.stopPropagation(); VB1.say(ts,'열기 — 앱의 녹는 전환으로 개요가 열려요(그대로)');}
      else if(a==='cancel'||a==='make'){VB1.close(sh,dim);}
      else if(a==='done'){if(ar){ar.hidden=true;ar.classList.remove('in');}}
    });
    if(dim)dim.addEventListener('click',()=>VB1.close(sh,dim));
    // 길게 누르기(500ms, 6px 넘게 움직이면 취소) = 사무소 정리
    if(ar){let lp=null,x0=0,y0=0;
      sw.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;x0=e.clientX;y0=e.clientY;clearTimeout(lp);lp=setTimeout(()=>{lp=null;openAr();},500);});
      sw.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-x0,e.clientY-y0)>6){clearTimeout(lp);lp=null;}});
      ['pointerup','pointercancel'].forEach(t=>sw.addEventListener(t,()=>{clearTimeout(lp);lp=null;}));}
  });
});
</script>""".replace("__MAP__", json.dumps(NAME_MAP, ensure_ascii=False))

HOME_REF = [
    ("바탕 · 무대", "먹 #111111 한 면 — 앱 모래시계 무대(효과 원본 그대로, 무대 바탕 = 먹)", "바탕 남흑(설정 · 확인 창 · 의뢰 상세 · 캐릭터 · 편지 — 5)을 B는 먹으로 둠", "무대 · 기울기 · 빛 색 · 넘기기 · 녹는 전환 · 끝 칸 빛 끄기(home.js · liquid.js)"),
    ("위", "≡ · 서재 아이콘 40px만(막대 · 2단 머리 없음)", "—(앱 그대로)", "전체 화면 배치 = 아이콘만(Home.kt 473–480)"),
    ("이름 · 소개 · 날짜", "명조 19px(24sp) 굵게 2줄 · 11px · 9px", "—", "건너뛰는 페이드 · 4dp 흐름(Home.kt 634–643, StageTexts 662)"),
    ("‹ 열기 ›", "‹ › 40px 원(반투명 먹 + 머리카락 테) · 「열기」 · 「새 프로젝트」 · 「서재로」 = 아이보리 육각 알약 38px", "육각 알약: 뽑기 · 관찰 · 추적 취소 · 확인 창 — 5", "자리 · 끔 조건 · 아이콘(Home.kt 645–651, StageButton 728)"),
    ("칸 표시", "◆ 줄 — 지금 칸 = 아이보리 ◆ + 금 고리, 끝 「+」", "◆ 글머리 — 4 / 고른 것 금 테 — 5+", "점 줄 · 8칸 넘으면 「2 / 9」(PageDots 681)"),
    ("끝 칸 「+」", "가는 선 사각 50px + 가운데 +", "빈 칸 = 가는 선 사각 + + — 4", "PlusOnStage — 빛이 반쯤 꺼진 뒤 나타남(Home.kt 593)"),
    ("새 프로젝트 시트", "종이: 남청 머리 띠(손잡이 + 제목) + 흰 종이 몸 · 고른 칸 금 테 · 먹 / 아이보리 알약 반반", "읽는 것은 아이보리 종이 — 4 / 금 테 — 5+ / 알약 — 5", "제목 · 한 줄 소개 · 취소 | 만들기(Library.kt 485–523)"),
    ("사무소 정리", "2단 머리 + 바늘 ✕ + 「완료」 알약 / 목록 = 종이 한 장(머리 띠 = 앱 안내 글) / 든 줄 금 테", "2단 머리 — 5 · 바늘 ✕ — 3+ · 종이 — 4 · 금 테 — 5+", "✕ · 완료 · 끌기 · ⋮ 메뉴 넷 · 점선 끝 칸(HomeArrange.kt 156–205)"),
    ("빈 사무소", "명조 한 줄 + 안내 + 「서재로」", "빈 화면(신문 「소식 없음」) — 1", "글 · 단추(Home.kt 626–640)"),
    ("펼친 화면", "앱 패널(지금 = 남청 판 + 세로 띠) · 무대 58% · 옆 요약 판(먹, 설정 따름)", "지금 항목 남청 — 4", "옆 요약 · 최근에 쓴 곳 · 바로 가기(HomeWide 752) · 뒤 배경 처리 설정"),
    ("움직임", "종이 시트 올라옴 300ms + 펴짐 240ms(새 효과), 정리 화면 150ms 페이드 + 종이 올라옴", "—", "넘기기 320 / 420ms · 빛 700 · 400ms · 누르면 기울며 출렁 340ms · 열기 1800ms(그대로)"),
]

HOME_SPEC = [
    ("‹ › 원 단추", "40px(48dp) · 아이콘 19px(24dp)", "—", "테 1px rgba(243,241,236,.26) · 원", "누르면 0.92배 100ms(앱 ripple 자리)"),
    ("주 알약(열기 · 새 프로젝트)", "38px(48dp) · 좌우 24px · 아이콘 15px", "12.5px(15sp) 명조", "양 끝 11px 뾰족 · 끝 안쪽 ◆ 4px", "끝 칸에서 「열기」 ↔ 「새 프로젝트」 교차(위치 따라)"),
    ("◆ 칸 표시", "5px ◆(지금 1.25배) · 간격 10px", "—", "지금: 아이보리 + 1.5px 먹 틈 + 1px 금 고리", "200ms 표준"),
    ("끝 칸 「+」", "50px(64dp)", "+ 22px", "1px 아이보리 60% · 모서리 0", "0.92 → 1배 + 페이드 200ms(250ms 뒤, 앱 그대로)"),
    ("종이 시트", "머리 띠 손잡이 30×3px · 제목 16px(20sp) / 몸 여백 16px", "입력 11.5px · 라벨 9px", "모서리 0 · 그림자 0 10 24 rgba(0,0,0,.34)", "올라옴 300ms (0.05,0.7,0.1,1) · 몸 펴짐 240ms +90ms (0.2,0,0,1) · 닫힘 200ms (0.3,0,0.8,0.15)"),
    ("정리 줄", "57px(72dp) · 손잡이 30px · 표지 30×40 · ⋮ 38px", "제목 12.5px 명조 · 보조 9.5px", "괘선 1px rgba(32,32,32,.13)", "든 줄 금 테 + 그림자, 나머지 비켜섬(앱 그대로)"),
]


def spec_table(rows):
    return ref_table(rows, head=("부품", "크기", "글", "선 · 모서리 · 색", "움직임 · 상태"))


def ref(rows):
    return ref_table(rows, head=("항목", "이 변형(B)", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


# ═════════════════════════════════════════════
# ② 서재
# ═════════════════════════════════════════════
RECENT = "p1"
BOOKS = [
    {"id": "p2", "t": "왕립 감찰원 기록", "k": "archive", "d": "어제 23:12", "fav": True, "arch": False},
    {"id": "p1", "t": "은빛 궁전의 밤", "k": "palace", "d": "오늘 9:41", "fav": False, "arch": False},
    {"id": "p3", "t": "동쪽 회랑의 편지", "k": "letters", "d": "12월 14일", "fav": False, "arch": False},
    {"id": "p4", "t": "실버리움 연구 노트", "k": "lab", "d": "11월 30일", "fav": False, "arch": True},
]
CW, CH_ = 80, 106


def bcover(kind, w, h):
    return f'<span class="vb-1-bc">{art(kind, w, h)}</span>'


def book(b, w=CW, h=CH_):
    st = f'<span class="st">{ic("vb1_starf", 10, 1.2)}</span>' if b["fav"] else ""
    return (f'<div class="vb-1-bk" data-id="{b["id"]}" style="width:{w + 2}px">{bcover(b["k"], w, h)}'
            f'<span class="cp"><span class="tl">{st}{b["t"]}</span><i>{b["d"]}</i>'
            f'<span class="mo" data-mo aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></span></div>')


def shelf_books(tab=0, wide_=False):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1 and not wide_:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def hero(pillar=False, cls="vb-1-rs"):
    q = ('<div class="vb-1-q"><div><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>')
    inf = ('<span class="t">은빛 궁전의 밤</span><span class="ch"><span class="vb-1-dot"></span>2장 · 연회 다음 날</span>'
           '<span class="me">오늘 9:41 · 원고 3장 · 위키 12</span>')
    btn = pill("이어 쓰기", "pr", icon="quill", cls="wd")
    if pillar:
        body = (f'<div class="big">{bcover("palace", 172, 106)}</div><div class="inf" style="display:flex;flex-direction:column;gap:3px">{inf}</div>'
                f'{q}{btn}')
    else:
        body = f'<div class="r1">{bcover("palace", 58, 78)}<div class="inf">{inf}</div></div>{q}{btn}'
    return paper(body, head="이어 쓰기", cls=f"vb-1-hero {cls}", attrs="data-hero")


def shead(tab=0, active=3, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="vb-1-shd"><div class="v4-h vb-1-sh">{t}</div><span class="ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div>'


def counts(active=3, archived=1):
    return f'<div class="vb-1-cnt">진행 중 {num(active)}보관 {num(archived)}</div>'


def ltop():
    return top("서재", small="CIVILIGHT", lead="menu", right=("v4_fopen",))


def fab(label, icon="plus", cls="vb-1-fab", attrs=""):
    return pill(label, "pr", icon=icon, cls=cls, attrs=attrs)


def library_body(tab=0, extra="", ink=True):
    return (f'<div class="v4-v v4-s{" ink" if ink else ""}">' + ltop()
            + '<div class="vb-1-sc">' + counts() + hero() + shead(tab) + f'<div class="vb-1-shelf">{shelf_books(tab)}</div></div>'
            + fab("새 프로젝트", attrs='data-vb1="new"') + extra + '</div>')


def lib_live():
    extra = ('<div class="v4-pn vb-1-lmn"></div>' + toast("「동쪽 회랑의 편지」를 보관했어요", action="되돌리기")
             + '<div class="vb-1-dim" hidden></div>' + _new_sheet(attrs="hidden", focus=False))
    return fig(library_body(0, extra), cls="vb-1-live vb-1-lib vb-1-anim", rp=True,
               label="① 서재 — 기본 (눌러 보기)",
               sub="이어 쓰기 카드가 종이 한 장: 남청 머리 띠 「이어 쓰기」(앱 라벨을 띠로 옮김) + 흰 종이 몸 #FCFCFC(표지 · 제목 · 쓰는 중 · 마지막 블록 인용 · 먹 알약). "
                   "책장 · 표지는 그림이라 먹 위에 그대로. ⋮ 또는 표지를 길게 → 먹 판 메뉴, 「보관」 → 괘선 사이 알림 + 「되돌리기」. 「보관 1 ›」 → 같은 자리 보관 책장. "
                   "「새 프로젝트」 → 종이 시트가 올라옴. 화면에 들어올 때 종이 카드가 14dp 올라오며 펴짐(새 효과).")


def drawer():
    body = ('<div class="v4-pn v4-drw vb-1-drw">'
            '<div class="ph0"><b>Civilight</b></div>'
            + row("사무소", icon="hour") + row("서재", icon="book", end="진행 중 3", cls="v4-cur")
            + row("즐겨찾기", icon="vb1_staro", end="1") + row("조사 수첩", icon="vb1_books")
            + '<hr>' + row("기밀 서고", icon="lock")
            + '<span class="sp"></span>' + row("웹에 연결", icon="vb1_qr") + row("설정", icon="set")
            + '</div>')
    return fig(library_body(0, '<div class="v4-dim"></div>' + body),
               label="② ≡ → 서재 패널 — 먹 판",
               sub="패널은 길 찾기라 종이로 바꾸지 않는다(먹 판 #191919 + 1px 회색 테). 행 46px 산세리프, 지금 있는 곳 「서재」만 남청 판 + 왼쪽 세로 띠(앱 보라 막대 자리). "
                   "순서 · 끝 숫자 · 구분선 · 아래로 내린 두 줄은 앱 그대로(ProjectPanel.kt 206–).")


def lib_sheet():
    extra = '<div class="vb-1-dim"></div>' + _new_sheet(cls="vb-1-ss")
    return fig(library_body(0, extra), cls="vb-1-anim", rp=True,
               label="③ 「새 프로젝트」 → 종이 시트",
               sub="사무소 끝 칸에서 여는 시트와 같은 부품(앱도 같은 NewProjectSheet). 제목 칸 포커스 = 밝은 금 테 + 라벨 금빛, 깜박이는 커서는 정지. "
                   "어두운 테마에서도 시트 몸은 아이보리 — 이 변형의 정해 주실 것.")


def delete_dialog():
    dlg = ('<div class="v4-pn v4-dlg vb-1-dlg">' + band("「실버리움 연구 노트」를 삭제할까요?", sm=True)
           + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n'
             '남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
           + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + '</div></div>')
    return fig(library_body(1, '<div class="v4-dim"></div>' + dlg),
               label="④ 보관 책 ⋮ › 삭제 → 영구 삭제 확인 창",
               sub="확인 창은 짧은 글이라 먹 판(종이 아님) + 남청 붓질 띠 제목. 단추 자리 · 문구는 앱 그대로(오른쪽 아래 「취소」 · 「영구 삭제」). "
                   "위험 단추 = 먹 알약 + 붉은 글(#F2B8B5), 색으로 칠하지 않는다.")


def lib_light():
    return fig(library_body(0, ink=False), dark=False, cls="vb-1-anim",
               label="⑤ 밝게 — 같은 서재",
               sub="바탕 아이보리 #F4F1EA + 먹 글. 종이 몸은 어둡게와 같은 #FCFCFC + 1dp 선 rgba(0,0,0,.12)로 바탕과 갈랐고, 머리 띠는 밝게에서도 남청(#283152 + 글 #EEEEEE). "
                   "주 단추는 종이 위 · 바탕 위 모두 먹 알약 + 아이보리 글(떠 있는 「새 프로젝트」 포함 — 밝은 바탕에서 아이보리 알약은 묻힘).")


def lib_empty():
    a = acts(pill("새 프로젝트", "pr", cls="wd"), pill("예시 세계 만들기", cls="wd"), half=False, cls="col")
    body = ('<div class="v4-v v4-s ink">' + ltop()
            + '<div class="vb-1-first">' + empty(
                "book", "첫 세계를 만들어 보세요",
                "프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>"
                "처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.", a)
            + '</div></div>')
    return fig(body, label="⑥ 빈 서재 — 첫 실행",
               sub="가는 선 아이콘 + 명조 한 줄 + 다음 안내(신문 「소식 없음」). 글 · 두 단추는 앱 그대로(Library.kt 418–438), 떠 있는 단추는 앱처럼 없다. "
                   "읽을 글이 짧아 종이를 쓰지 않았다.")


def lib_wide():
    panel = ('<div class="v4-v v4-pn vb-1-apn" style="position:absolute;border:0;border-right:1px solid var(--v4-ln)"><div class="wm">Civilight</div>'
             + row("사무소", icon="hour") + row("서재", icon="book", end="진행 중 3", cls="v4-cur")
             + row("즐겨찾기", icon="vb1_staro", end="1") + row("조사 수첩", icon="vb1_books")
             + '<hr style="border:0;height:1px;background:var(--v4-ln);margin:6px 4px">' + row("기밀 서고", icon="lock")
             + '<span class="sp"></span>' + row("웹에 연결", icon="vb1_qr") + row("설정", icon="set") + '</div>')
    pil = (f'<div class="vb-1-pil"><div class="tt"><small>CIVILIGHT</small><b>서재</b></div>{counts()}{hero(pillar=True)}</div>')
    grid = (f'<div class="vb-1-grid"><div class="tools"><span aria-label="파일 열기">{ic("v4_fopen", 18, 1.5)}</span></div>{shead(0)}'
            f'<div class="cells">{shelf_books(0, wide_=True)}</div></div>')
    body = f'<div class="v4-v v4-s ink vb-1-lw">{panel}{pil}{grid}{fab("새 프로젝트")}</div>'
    return wfig(body, cls="vb-1-anim", label="⑦ 펼친 화면 — 앱 패널 · 기둥 · 표지 격자",
                sub="앱 그대로(Library.kt 333–368): 앱 패널이 늘 보이고, 왼쪽 기둥(260dp) = 글자표 · 「서재」 · 수 · 이어 쓰기(높이를 다 씀), 오른쪽 = 파일 열기 · 「진행 중」 머리 · 표지 격자(112dp 칸, 이 폭에서 3열). "
                    "이어 쓰기는 기둥 높이만큼 긴 종이 한 장 — 인용이 다섯 줄까지 늘어난다. 격자엔 이어 쓰기 작품도 들어간다(앱 그대로).")


def lib_states():
    def blk(lab, inner):
        return f'<div><p class="vb-1-slab">{lab}</p>{inner}</div>'
    rows_pp = paper(li("인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…", icon="person")
                    + li("눌림 — 국가", "아직 없음", icon="flag", cls="prs")
                    + li("지금 — 세력", "1개 · 왕립 감찰원", icon="shield", cls="cur")
                    + li("끔 — 분류 추가(읽기 전용)", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", icon="plus", chev=False, cls="off"))
    fields = paper(field("제목", value="은빛 궁전의 밤")
                   + field("제목", placeholder="예: 유리등 항로", focus=True)
                   + '<div class="v4-in err" style="margin-top:13px"><span class="lb">연도</span>12a</div><div class="vb-1-help err">숫자만 적어요(예: −120)</div>'
                   + acts(pill("취소"), pill("만들기", "pr"), half=True)
                   + acts(pill("만들기", "pr", cls="off"), half=False), head="입력 · 단추")
    load = paper('<div class="vb-1-sk m"></div><div class="vb-1-sk s"></div><div class="vb-1-sk m"></div>'
                 '<div class="vb-1-sk s"></div>', head="이어 쓰기")
    s = (f'<div class="vb-1-states"><p class="vb-1-scap"><b>종이 부품 상태 — 어둡게.</b> 줄: 기본 · 눌림(먹 6%) · 지금(남청 옅은 판 #E4E7F2 + 3px 남청 막대 #3A4A8C) · 끔(38%). '
         f'입력: 기본 · 포커스(금 테 #76685A) · 오류(붉은 테 · 라벨 · 도움말 #B3261E). 단추: 보조 · 주 · 끔(38%). 불러오는 중: 종이는 먼저 그리고 몸만 회색 줄(1초 넘으면, 깜박이지 않음). '
         f'포커스 고리(글쇠판 · 스위치 접근) = 2dp 남청 #8FB2F2 / #3A4A8C 바깥 고리.</p>'
         f'{blk("목록 줄(종이 위)", rows_pp)}{blk("입력칸 · 단추(종이 위)", fields)}{blk("불러오는 중", load)}'
         f'{blk("알림(먹, 괘선 사이)", toast("「동쪽 회랑의 편지」를 보관했어요", action="되돌리기", cls="static"))}</div>')
    return f'<figure class="pf v4 v4g-ink vb-1-pg" style="width:auto"><div class="v4-v ink" style="font-size:11px">{s}</div><figcaption style="width:640px"><b>⑧ 종이 부품 상태 견본 — 세 화면 공통</b><span>여기 상태는 세 구역의 종이 위에 그대로 쓴다. 글 크기 · 대비는 아래 검토 표.</span></figcaption></figure>'


LIB_JS_DATA = {
    "ART": {b["k"]: art(b["k"], CW, CH_) for b in BOOKS},
    "IC": {**{k: ic(k, 17, 1.5) for k in ("vb1_staro", "vb1_starf", "vb1_edit", "vb1_export", "vb1_arch", "vb1_unarch", "vb1_del")},
           "more": ic("v4_more", 16, 1.6), "chev": ic("chevr", 13, 1.6), "sm": ic("vb1_starf", 10, 1.2)},
    "BOOKS": BOOKS,
}

LIB_JS = ("<script>(()=>{\nconst D=" + json.dumps(LIB_JS_DATA, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const ART=D.ART, IC=D.IC;
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
document.querySelectorAll('.pf.vb-1-lib .ph').forEach(ph=>{
  const S=ph.querySelector('.v4-s'), sh=ph.querySelector('.vb-1-shelf'), hd=ph.querySelector('.vb-1-shd'),
        mn=ph.querySelector('.vb-1-lmn'), ts=ph.querySelector('.v4-toast'), cnt=ph.querySelector('.vb-1-cnt'),
        hero=ph.querySelector('[data-hero]'), sht=ph.querySelector('.vb-1-sheet'), dim=ph.querySelector('.vb-1-dim');
  const bs=D.BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null;
  const li=(act,label,icon,cls='')=>`<div class="v4-row ${cls}" data-act="${act}"><span class="ico">${IC[icon]}</span><span class="tx">${label}</span></div>`;
  const bk=b=>`<div class="vb-1-bk" data-id="${b.id}" style="width:82px"><span class="vb-1-bc">${ART[b.k]}</span><span class="cp"><span class="tl">${b.fav?`<span class="st">${IC.sm}</span>`:''}${b.t}</span><i>${b.d}</i><span class="mo" data-mo aria-label="메뉴">${IC.more}</span></span></div>`;
  const render=()=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    cnt.innerHTML=`진행 중 <span class="v4-num">${act.length}</span>보관 <span class="v4-num">${arc.length}</span>`;
    hd.innerHTML=`<div class="v4-h vb-1-sh">${tab?'보관':'진행 중'}</div><span class="ac" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;
    sh.innerHTML=list.length?list.map(bk).join(''):(tab
      ?'<div class="vb-1-semp"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요.</span></div>'
      :'<div class="vb-1-semp"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</span></div>');
  };
  const close=()=>{mn.classList.remove('on');open=null;ph.querySelectorAll('.vb-1-bk.prs').forEach(x=>x.classList.remove('prs'));};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.v4-pill');p.style.display=act?'':'none';ts.classList.add('on');
    ts.classList.remove('vb-1-tin');void ts.offsetWidth;ts.classList.add('vb-1-tin');clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b; el.classList.add('prs');
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'vb1_starf':'vb1_staro'))+li('ren','이름 · 소개 수정','vb1_edit')+li('exp','파일로 내보내기','vb1_export')
      +(b.arch?li('res','되돌리기','vb1_unarch')+li('del','삭제','vb1_del','dg'):li('arc','보관','vb1_arch'));
    mn.classList.add('on'); mn.style.position='absolute';
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k, left=(r.left-s.left)/k;
    if(top+h>612) top=(r.top-s.top)/k-h;
    mn.style.top=Math.max(78,top)+'px'; mn.style.left=Math.min(left,300-176)+'px';
  };
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.vb-1-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.vb-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.v4-toast .v4-pill'), v=e.target.closest('[data-vb1]');
    if(a&&open){const b=open,x=a.dataset.act;close();
      if(x==='fav'){b.fav=!b.fav;render();}
      else if(x==='exp'){say('파일로 내보냈어요',false);}
      else if(x==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(x==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.vb-1-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){tab=1-tab;render();return;}
    if(v){const w=v.dataset.vb1; if(w==='new')VB1.open(sht,dim); else if(w==='cancel'||w==='make')VB1.close(sht,dim); return;}
    if(e.target===dim){VB1.close(sht,dim);}
  });
  render();
});
})();</script>""")

LIB_REF = [
    ("바탕", "먹 #111111(앱 그대로) · 밝게는 아이보리 #F4F1EA", "바탕 남흑 — 5(B는 먹으로 둠)", "먹 바탕 · 밝은 테마"),
    ("위 막대", "≡ + 가는 세로 선 + 2단 머리 「CIVILIGHT」 / 「서재」 + 파일 열기", "2단 머리 — 5", "≡ · 글자표 · 파일 열기, 위 줄 고정(Library.kt 277–284)"),
    ("진행 중 · 보관 수", "큰 가는 세리프 숫자(금)", "큰 숫자 — 7", "「진행 중 N · 보관 M」(LibraryShelf.kt 104)"),
    ("이어 쓰기", "종이 한 장: 남청 머리 띠 「이어 쓰기」 + 흰 종이 몸(인용 = 읽는 칸) + 먹 알약", "읽는 것은 아이보리 종이 — 4 / 알약 — 5", "표지 · 라벨 · 제목 · 쓰는 중 · 메타 · 인용 · 단추(ContinueHero, LibraryShelf.kt 288–)"),
    ("구역 머리", "「진행 중」 · 「보관」 명조 15px — 붓질 띠 없음(남청 띠는 한 화면에 한 종류: 종이 머리 띠)", "붓질 띠 — 5(이 변형은 먹 확인 창에만)", "「진행 중」 + 「보관 N ›」 자리 바꾸기"),
    ("책장 · 표지", "먹 위 표지 그림 + 1px 회색 테(종이 아님 — 그림이라)", "—", "표지 + 별 · 제목 두 줄 · ⋮ · 날짜, 이어 쓰기 작품 뺌(Library.kt 320)"),
    ("메뉴", "먹 판 + 1px 테 + 46px 행, 삭제만 붉은 글 · 연 책 표지에 금 테", "짙은 반투명 행 — 3 / 금 테 — 5+", "드롭다운 네 줄(Library.kt 446–480)"),
    ("서재 패널", "먹 판 · 지금 = 남청 판 + 세로 띠", "지금 항목 남청 — 4", "일곱 자리 · 구분선 · 아래 두 줄(ProjectPanel.kt)"),
    ("새 프로젝트", "아이보리 알약 + 먹 테(떠 있음) → 종이 시트", "알약 — 5 / 종이 — 4", "InkFab · NewProjectSheet"),
    ("영구 삭제", "먹 판 + 붓질 띠 제목 · 취소 / 영구 삭제(먹 + 붉은 글)", "확인 창 · 도움말 창(붓질 띠) — 5", "문구 · 단추 자리(Library.kt 395–403)"),
    ("알림", "괘선 사이 알림 + 「되돌리기」 먹 알약", "괘선 알림 — 4", "스낵바 「…를 보관했어요 · 되돌리기」"),
    ("빈 서재", "가는 선 아이콘 + 명조 한 줄 + 안내 + 두 단추(종이 없음)", "빈 화면 — 1", "FirstRun(Library.kt 418–438)"),
    ("펼친 화면", "기둥의 이어 쓰기 = 기둥 높이 종이 한 장 · 격자 3열", "종이 — 4", "기둥 260dp · Adaptive 112dp 격자(Library.kt 333–368)"),
]

LIB_SPEC = [
    ("이어 쓰기 종이", "띠 28px(36dp) · 몸 여백 10 · 12px · 표지 58×78", "띠 11.5px 명조 · 제목 15.5px · 인용 11px 명조 1.6", "모서리 0 · 그림자 0 10 24 rgba(0,0,0,.34) / 밝게 1px 선", "화면 들어올 때 14dp 올라옴 300ms + 몸 펴짐 260ms(+90ms)"),
    ("책 한 칸", "표지 80×106(104dp) · ⋮ 38px", "제목 11px 2줄 · 날짜 9px", "표지 테 1px rgba(238,238,238,.28)", "길게 450ms → 메뉴 · 메뉴 열린 책 = 금 테"),
    ("떠 있는 「새 프로젝트」", "44px(56dp) · 좌우 24px", "12px 명조", "아이보리 + 1.2px 먹 테 · 그림자", "—"),
    ("메뉴 행", "46px · 폭 172px", "11.5px 산세리프", "행 사이 1px", "열기 · 닫기 즉시(앱 드롭다운)"),
    ("알림", "줄 높이 자동 · 단추 38px", "11.5px", "위 · 아래 괘선 + 가운데 ◆ 5px", "14dp 올라옴 220ms · 4초 뒤 사라짐"),
]


# ═════════════════════════════════════════════
# ③ 개요
# ═════════════════════════════════════════════
def otop(lead="menu", title="은빛 궁전의 밤", save="저장됨"):
    t = top(title, small="개요" if title else "", lead=lead, right=())
    sv = f'<span class="vb-1-sv">{ic("check", 12, 1.8)}{save}</span>' if save else ""
    return t[: -len("</div>")] + sv + "</div>"


def oheader(wide_=False, empty_=False):
    w = 140 if wide_ else 82
    if empty_:
        cv = f'<div class="vb-1-ocv none">{ic("vb1_edit", 16, 1.4)}</div>'
        tt = '<div class="vb-1-ott"><div class="t">유리등 항로</div><div class="l ph0">한 줄 소개 쓰기</div></div>'
    else:
        cv = f'<div class="vb-1-ocv">{art("palace", w, int(w * 9 / 16))}<span class="pen">{ic("vb1_edit", 11, 1.6)}</span></div>'
        tt = '<div class="vb-1-ott"><div class="t">은빛 궁전의 밤</div><div class="l">연회 다음 날 아침, 은 식기 넷이 사라졌다.</div></div>'
    return f'<div class="vb-1-ohd">{cv}{tt}</div>'


def ofind(q=None):
    if q is None:
        return f'<div class="vb-1-find">{ic("search", 15, 1.5)}<span>이 프로젝트 검색 · 이름 · 본문</span></div>'
    return (f'<div class="vb-1-find on">{ic("search", 15, 1.5)}<span class="q">{q}<span class="cur"></span></span>'
            f'<span class="x" aria-label="지우기">{ic("x", 14, 1.6)}</span></div>')


def ocont(wide_=False, empty_=False, d=""):
    if empty_:
        body = acts(pill("첫 장 쓰기", "pr", icon="pen", cls="wd"), half=False, cls="m0")
        return paper(body, head="원고가 비어 있어요", cls=f"vb-1-ct vb-1-rs {d}")
    if wide_:
        q = ('<div class="vb-1-q"><div>마거릿 인 「아침에 열어 보니 식기장이 비어 있었어요.」<br>'
             '리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div></div>')
        return paper(q + pill("이어 쓰기", "pr", icon="pen"), head="이어 쓰기 · 2장 · 연회 다음 날", cls=f"vb-1-ct vb-1-ctw vb-1-rs {d}")
    q = '<div class="vb-1-q"><div>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div></div>'
    return paper(q + pill("이어 쓰기", "pr", icon="pen", cls="wd"), head="이어 쓰기 · 2장 · 연회 다음 날", cls=f"vb-1-ct vb-1-rs {d}")


def ocats(cols=1, empty_=False, d="d2"):
    cats = CATS
    arch = ARCH
    if empty_:
        cats = [("원고", "아직 없음", "pen", True)] + [(t, "아직 없음", i, c) for t, s, i, c in CATS[1:7]] \
            + [("추리 보드", "문서 사이의 관계를 한눈에 봐요", "nodes", True), CATS[-1]]
        arch = ("보관한 문서", "없음 · 보관한 장 · 위키 문서가 여기 모여요", "vb1_box", True)
    icon = {"v3o-gem": "vb1_gem", "v3o-box": "vb1_box"}
    rows = "".join(li(t, s, icon=icon.get(i, i), chev=c) for t, s, i, c in cats)
    a = li(arch[0], arch[1], icon=icon.get(arch[2], arch[2]))
    if cols == 2:
        rows = f'<div class="vb-1-g2">{rows}</div>'
        a = f'<div class="vb-1-g2">{a}<span></span></div>'
    return paper(rows + '<div class="vb-1-split" aria-hidden="true"></div>' + a, cls=f"vb-1-cat vb-1-rs {d}", bd_cls="flush")


def ov_body(extra="", ink=True, empty_=False, sc_extra=""):
    return (f'<div class="v4-v v4-s{" ink" if ink else ""}">' + otop(title="유리등 항로" if empty_ else "은빛 궁전의 밤")
            + '<div class="vb-1-os">' + oheader(empty_=empty_) + ofind() + ocont(empty_=empty_) + ocats(empty_=empty_) + sc_extra + '</div>'
            + fab("새 문서", cls="vb-1-fab ink", attrs='data-vb1="new"') + extra + '</div>')


def ov_main():
    return fig(ov_body(), cls="vb-1-anim", rp=True,
               label="① 개요 — 첫 화면 (목록은 손가락으로 올려 볼 수 있음)",
               sub="위 막대 = 2단 머리(「개요」 / 프로젝트 이름) + 오른쪽 「저장됨」. 표지 16:9 + 연필 표식 · 제목 명조 · 한 줄 소개(누르면 그 자리에서 고치기), 찾기 칸은 먹 입력칸. "
                   "이어 쓰기 = 종이(머리 띠에 앱 라벨 「이어 쓰기 · 2장 …」, 몸에 마지막 블록). 분류 목록 = 긴 목록 창이라 종이 한 장(얹을 앱 글이 없어 띠 없음), 같은 종이에서 12dp 끊고 「보관한 문서」. "
                   "「새 문서」 = 먹 알약 + 아이보리 글 · 반투명 아이보리 테 — 종이 목록 위에 뜨므로 아이보리 알약을 쓰지 않는다(서재 바탕 위 FAB는 아이보리 알약).")


def ov_search():
    hits = (li("<mark>실버</mark>리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", mono="실", chev=False)
            + li("은 식기 도난", "위키 · 사건 · …식기장 문틈에 <mark>실버</mark>리움 자국이 남아 있었다…", mono="은", chev=False, two=True)
            + li("2장 · 연회 다음 날", "원고 · …<mark>실버</mark>리움은 녹으면 틈으로 스며요…", mono="2", chev=False, two=True, chap=True)
            + li("1장 · 연회", "원고 · …왕비가 <mark>실버</mark>리움 잔을 들어 올렸다…", mono="1", chev=False, two=True, chap=True))
    body = ('<div class="v4-v v4-s ink">' + otop()
            + '<div class="vb-1-os">' + oheader() + ofind("실버") + paper(hits, cls="vb-1-cat vb-1-rs", bd_cls="flush") + '</div>'
            + fab("새 문서", cls="vb-1-fab ink") + '</div>')
    return fig(body, cls="vb-1-anim",
               label="② 찾기 — 「실버」 입력",
               sub="찾기 칸 포커스 = 금 테. 글자를 멈추면 0.2초 뒤 찾고, 이어 쓰기 · 분류 목록 자리에 결과 목록 종이 한 장이 온다(앱 그대로). "
                   "줄 = 첫 글자 칸(장은 좁은 칸) · 이름 · 「위키 · 분류 · 찾은 곳」 두 줄. 찾은 글자는 굵게 + 금 밑줄(새 표시 — 앱은 강조 없음, 정해 주실 것). 글쇠판은 뺐다.")


KIND_PILLS = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"),
              ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def _f(lbl, inner, attrs="", dd=False, cls=""):
    d = f'<span class="dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return (f'<div class="vb-1-f {cls}" {attrs}><div class="v4-in"><span class="lb">{lbl}</span>'
            f'<span class="grow">{inner}</span>{d}</div></div>')


def doc_sheet(cls="", attrs=""):
    pills = "".join(pill(n, cls="on" if k == "person" else "", attrs=f'data-k="{k}"') for k, n in KIND_PILLS)
    menu = ('<div class="v4-v ink v4-pn vb-1-kmn">'
            + row("물건", icon="vb1_gem", end=" ", attrs='data-k="item"') + row("분류 추가", icon="plus", attrs='data-k="add"') + '</div>')
    name = ('<div class="vb-1-f" data-f="name" style="margin-top:0"><div class="v4-in on"><span class="lb" data-t="nl">이름</span>'
            '<span class="cur"></span><span class="ph0" data-t="np">인물 이름</span></div></div>')
    sub = _f("한 줄 설명 (선택)", '<span class="ph0" data-t="sp">예: 견습 항해사</span>', attrs='data-f="sub"')
    aff = ('<div data-f="aff">' + _f('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True)
           + '<div class="vb-1-help vb-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ev = ('<div class="vb-1-hide" data-f="ev">'
          '<div class="vb-1-f"><div class="vb-1-yr"><div class="v4-in"><span class="lb">시점 (선택)</span><span class="grow ph0">연도</span><span class="dd">년</span></div>'
          '<span class="vb-1-ck" data-ck><i></i>~경</span></div></div>'
          + _f("표시 텍스트 (선택)", '<span class="ph0">예: 제국력 312년 봄</span>')
          + '<div class="vb-1-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
          + _f("상위 사건 (선택)", "없음 (단독 사건)", dd=True) + '</div>')
    btns = acts(pill("취소", attrs='data-vb1="cancel"'), pill("만들기", "pr", cls="off", attrs='data-mk'))
    body = f'<div class="vb-1-kinds">{pills}{menu}</div>' + name + sub + aff + ev + btns
    return sheet("새 문서", body, cls=f"vb-1-dsh {cls}", attrs=attrs)


def ov_sheet():
    extra = '<div class="vb-1-dim"></div>' + doc_sheet(cls="vb-1-ss")
    return fig(ov_body(extra), cls="vb-1-ovlive vb-1-anim", rp=True,
               label="③ 「새 문서」 → 종이 시트 (종류를 눌러 보기)",
               sub="종류 여덟 칸은 종이 위 육각 알약 두 줄(앱은 한 줄 캡슐 — 칸 48dp를 지키려고 두 줄로), 고른 칸 = 금 테 + 굵게. 종류에 따라 칸이 바뀐다(앱 그대로): "
                   "장 = 「장 제목」만 · 국가 · 장소 · 용어 = 소속 없음 · 세력 = 「속한 국가」 + 안내 · 사건 = 시점 · 표시 텍스트 · 상위 사건. 「기타 ▾」 = 먹 판 메뉴(물건 · 분류 추가). "
                   "이름이 비면 「만들기」 꺼짐(38%, 장은 켜짐). 「취소」로 내려가고 「새 문서」로 다시 올라옴.")


def ppanel(perm=False):
    items = [("vb1_dash", "개요", True, ""), ("pen", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("vb1_staro", "즐겨찾기", False, "2")]
    it = "".join(row(n, icon=i, end=tr, cls="v4-cur" if on else "") for i, n, on, tr in items)
    ch = "".join(f'<div class="pd"><span class="no"></span><span class="t"><em>{a}</em>{b}</span>{"<span class=vb-1-dot></span>" if w else ""}</div>'
                 for k, (a, b, w) in enumerate(CHAPTERS))
    dc = "".join(f'<div class="pd"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="sq"><span aria-label="서재">{ic("book", 17, 1.5)}</span><span aria-label="프로젝트 설정">{ic("set", 17, 1.5)}</span>'
          f'<span class="on" aria-label="즐겨찾기">{ic("vb1_starf", 17, 1.4)}</span></div>')
    cls = "v4-pn vb-1-ppn perm" if perm else "v4-pn v4-drw vb-1-ppn"
    return (f'<div class="{cls}"><div class="nm">은빛 궁전의 밤</div><div class="ln"></div>'
            + sq + f'<div class="fd">{ic("search", 14, 1.5)}이 프로젝트 검색</div>' + it
            + f'<div class="ps"><div class="pl">장</div>{ch}<div class="pl">최근 위키 문서</div>{dc}</div>'
            + row("앱 설정", icon="vb1_tune") + '</div>')


def ov_panel():
    return fig(ov_body('<div class="v4-dim"></div>' + ppanel()),
               label="④ ≡ → 프로젝트 패널 — 먹 판",
               sub="패널은 길 찾기라 먹(종이 아님). 명조 프로젝트 이름 + 짧은 선 · 정사각 단추 셋(서재 · 프로젝트 설정 · 즐겨찾기 — 켜진 별은 금 테) · 「이 프로젝트 검색」 · "
                   "개요(지금 = 남청 판 + 세로 띠) · 원고 · 추리 보드 · 위키 · 즐겨찾기 2 · 「장」(쓰는 중 점) · 「최근 위키 문서」 · 아래 끝 「앱 설정」. 순서 · 글은 ProjectPanel.kt 101–200 그대로.")


def ov_light():
    ts = toast("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", action="즐겨찾기", style="bottom:76px")
    return fig(ov_body(ts, ink=False, empty_=True), dark=False, cls="vb-1-anim", rp=True,
               label="⑤ 밝게 — 사무소 끝 칸에서 막 만든 프로젝트(빈 상태)",
               sub="빈 소개는 「한 줄 소개 쓰기」(흐린 글), 표지 없음 = 가는 선 칸 + 연필. 이어 쓰기 종이 머리 띠 = 「원고가 비어 있어요」(앱 라벨), 몸은 「첫 장 쓰기」만. "
                   "분류는 모두 「아직 없음」, 추리 보드 · 보관한 문서는 앱 빈 글. 사무소에서 만든 직후 한 번 뜨는 알림 + 「즐겨찾기」(Overview.kt 176–184).")


def ov_error():
    body = ('<div class="v4-v v4-s ink">' + otop(title="", save="")
            + '<div class="vb-1-first">' + empty("vb1_warn", "프로젝트를 열 수 없어요",
                                                  "파일이 손상되었거나 삭제되었을 수 있어요. 서재로 돌아가 다른 프로젝트를 선택하세요.") + '</div></div>')
    return fig(body, label="⑥ 오류 — 프로젝트를 열 수 없을 때",
               sub="앱 그대로 위 막대엔 이름이 없고, 단추 · 「새 문서」도 없다(Overview.kt 212–220). 빈 화면 문법(가는 선 아이콘 + 명조 한 줄 + 안내). "
                   "짧은 글이라 종이를 쓰지 않는다. 읽는 동안(불러오는 중)은 앱처럼 아무것도 그리지 않음 — 상태 견본 ⑧ 참고.")


def ov_wide():
    content = ('<div class="vb-1-owc">' + otop(lead=None)
               + '<div class="vb-1-os">' + oheader(True) + ofind() + ocont(True) + ocats(2) + '</div>'
               + fab("새 문서", cls="vb-1-fab ink", attrs='style="right:16px;bottom:14px"') + '</div>')
    body = '<div class="v4-v v4-s ink">' + ppanel(perm=True) + content + '</div>'
    return wfig(body, cls="vb-1-anim", label="⑦ 펼친 화면 — 패널 늘 보임 + 두 칸 격자",
                sub="앱 그대로 넓은 화면에서는 프로젝트 패널(280dp)이 늘 보이고 위 막대에 ≡ 가 없다. 표지 192dp, 이어 쓰기 종이는 블록 두 줄 + 단추 오른쪽, "
                    "분류 목록 종이는 두 칸 격자(「보관한 문서」는 같은 종이 안 반 칸).")


OV_JS = r"""<script>(()=>{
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
document.querySelectorAll('.pf.vb-1-ovlive .ph').forEach(ph=>{
  const sh=ph.querySelector('.vb-1-dsh'), dim=ph.querySelector('.vb-1-dim'), menu=sh.querySelector('.vb-1-kmn'), more=sh.querySelector('.vb-1-kinds>[data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.vb-1-kinds>.v4-pill').forEach(p=>p.classList.toggle('on',p.dataset.k===k||(k==='item'&&p===more)));
    more.querySelector('span').lastChild.textContent=(k==='item'?'물건':'기타')+' ▾';
    menu.querySelector('[data-k=item] .end').textContent=k==='item'?'✓':'';
    t('nl').textContent=c.nl;t('np').textContent=c.np;if(c.sp!==undefined)t('sp').textContent=c.sp;
    f('sub').classList.toggle('vb-1-hide',!c.sub);f('aff').classList.toggle('vb-1-hide',!c.aff);f('ev').classList.toggle('vb-1-hide',!c.ev);
    f('fh').classList.toggle('vb-1-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('off',!c.mk);q('.vb-1-bd').scrollTop=0;};
  sh.addEventListener('click',e=>{
    const ck=e.target.closest('[data-ck]'); if(ck){ck.classList.toggle('on');ck.querySelector('i').textContent=ck.classList.contains('on')?'✓':'';return;}
    if(e.target.closest('[data-vb1=cancel]')){menu.classList.remove('open');VB1.close(sh,dim);return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.remove('open');return;}
    const k=p.dataset.k;
    if(k==='more'){menu.classList.toggle('open');return;}
    menu.classList.remove('open');
    if(k==='add'){return;}
    pick(k);
  });
  ph.querySelector('[data-vb1=new]').addEventListener('click',()=>VB1.open(sh,dim));
  dim.addEventListener('click',()=>VB1.close(sh,dim));
});
})();</script>"""

OV_REF = [
    ("위 막대", "≡ + 2단 머리(「개요」 / 프로젝트 이름) + 「저장됨」", "2단 머리 — 5", "≡ · 프로젝트 이름 · 저장 상태(CvTopBar, Overview.kt 191–196) — 작은 글 「개요」만 더함"),
    ("머리", "표지 16:9 + 1px 테 + 연필 표식 · 명조 제목 · 회색 소개", "—", "표지 112dp(펼침 192dp) · 누르면 고치기(ProjectHeader 347)"),
    ("찾기", "먹 입력칸 + 1px 테, 포커스 금 테", "고른 것 금 테 — 5+", "「이 프로젝트 검색 · 이름 · 본문」 · 0.2초 뒤 찾기 · 지우기"),
    ("이어 쓰기", "종이: 머리 띠 = 앱 라벨(「이어 쓰기 · 장」 / 「원고가 비어 있어요」) · 몸 = 마지막 블록 + 먹 알약", "읽는 것은 아이보리 종이 — 4", "라벨 · 블록 1줄(펼침 2줄) · 「이어 쓰기」 / 「첫 장 쓰기」(OverviewContinue 486–540)"),
    ("분류 목록", "종이 한 장(띠 없음) · 줄 48px · 아이콘 칸 1px 테 · 괘선 · 12dp 끊고 보관한 문서", "종이 — 4 / 짙은 행 → 종이 위 괘선 행", "원고 · 분류들 · 추리 보드 · 분류 추가 · 12dp 띄우고 보관한 문서(CategoryList 580–)"),
    ("찾은 결과", "결과 목록 종이 한 장 · 첫 글자 칸 · 찾은 글자 굵게 + 금 밑줄", "종이 — 4", "SearchHitRow(556) · 보조 글 두 줄"),
    ("새 문서 시트", "종이 시트 · 종류 육각 알약 두 줄 · 고른 칸 금 테 · 메뉴 먹 판", "알약 — 5 · 금 테 — 5+ · 종이 — 4", "종류별 칸 · 「기타 ▾」 · 만들기 꺼짐(core/ui NewDocSheet.kt)"),
    ("프로젝트 패널", "먹 판 · 지금 = 남청 판 + 세로 띠 · 켜진 즐겨찾기 금 테", "지금 항목 남청 — 4", "순서 · 글 · 늘 보임(Expanded)(ProjectPanel.kt 101–200, Root.kt 287)"),
    ("새 문서 단추", "먹 알약 + 아이보리 글(종이 목록 위에 뜨므로) · 바탕 위 「새 프로젝트」는 아이보리 알약", "알약 — 5", "확장 FAB 「새 문서」(Overview.kt 199–203)"),
    ("오류 · 빈 상태", "빈 화면 문법 · 종이 없음", "빈 화면 — 1", "「프로젝트를 열 수 없어요」 · 빈 프로젝트 글(Overview.kt 212–220, 505–520)"),
]

OV_SPEC = [
    ("분류 줄(종이 위)", "48px(60dp) · 아이콘 칸 28px · 끝 › 24px", "제목 12px 굵게 · 보조 9.5px", "칸 1px rgba(32,32,32,.34) · 괘선 .13", "눌림 먹 6% · 지금 남청 옅은 판 + 3px 막대"),
    ("찾기 칸", "40px · 왼쪽 12px", "11.5px", "1px 테 / 포커스 금 #C2AE98", "0.2초 뒤 결과 종이가 올라옴(300ms)"),
    ("종류 알약", "38px · 4칸 격자 간격 6px", "11.5px 산세리프", "1px 테 / 고른 칸 금", "고르면 칸 바뀜 즉시(앱 그대로)"),
    ("종이 시트(새 문서)", "최대 높이 = 화면 − 34px, 몸만 스크롤", "라벨 9px · 입력 11.5px · 도움말 9.5px", "머리 띠 남청 · 몸 #FCFCFC", "올라옴 300ms + 펴짐 240ms · 닫힘 200ms"),
    ("프로젝트 패널", "236px(300dp) · 늘 보임 213px(280dp) · 행 40px", "12px · 장 9.5–11px", "먹 판 + 1px 테", "패널 미끄러짐(앱 그대로)"),
]


SECTIONS = [
    {"id": "vb-home", "nav": "사무소", "title": "사무소 — 먹 무대 그대로, 종이는 시트 · 정리 목록에만",
     "lede": "사무소는 무대라 변형 B에서도 먹 한 면이다. 모래시계는 앱 효과 원본(탐정 모션 묶음 home.js · liquid.js)을 그대로 띄웠고 무대 바탕도 앱과 같은 먹(#111111). "
             "아이보리 종이는 「새 프로젝트」 시트 몸과 「사무소 정리」 목록에만 나온다. 겉만 바꾼 것: ‹ › 원 · 아이보리 육각 알약 · ◆ 칸 표시 · 빈 칸 「+」. "
             "구성 · 글 · 누르는 순서는 지금 앱 사무소 그대로.",
     "items": [home_live(), home_end(), home_sheet(), home_arrange(), home_drag(), home_empty(), home_wide()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + ref(HOME_REF)
              + '<h3>치수 · 움직임(Compose로 옮길 값, 휴대폰 틀 ×0.79)</h3>' + spec_table(HOME_SPEC)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 점 줄을 ◆ 줄로(지금 칸 = 금 고리). ② 끝 칸 「+」를 둥근 단추에서 가는 선 사각으로. '
                '③ 정리 목록 머리 띠에 앱 안내 글을 옮겨 얹음(글은 그대로). <b>그리지 않은 것</b> · 「열기」 녹는 전환(앱 효과 그대로 — ①에선 알림만) · 현상 액자 보기 · 「무대 안」 배치 · 글쇠판.</p>'
              + HOME_JS},
    {"id": "vb-library", "nav": "서재", "title": "서재 — 이어 쓰기는 종이 한 장, 책장은 먹 위 그림",
     "lede": "서재에서 「읽는 것」은 이어 쓰기 카드의 마지막 블록 인용뿐이라, 이어 쓰기 카드 전체를 종이 한 장으로 만들었다(앱 라벨 「이어 쓰기」를 남청 머리 띠로). "
             "표지 책장은 그림이라 먹 위에 그대로 두고, 메뉴 · 패널 · 확인 창 · 알림도 먹. 「새 프로젝트」 시트는 사무소와 같은 종이 시트. "
             "구성 · 글 · 누르는 순서는 4판 서재 견본(v4_library)과 같고, 그 견본은 지금 앱 그대로다.",
     "items": [lib_live(), drawer(), lib_sheet(), delete_dialog(), lib_light(), lib_empty(), lib_wide(), lib_states()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + ref(LIB_REF)
              + '<h3>치수 · 움직임</h3>' + spec_table(LIB_SPEC)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 글자표와 큰 제목 「서재」를 2단 머리 하나로(4판 견본과 같음). ② 이어 쓰기 라벨을 머리 띠로 옮김. '
                '③ 메뉴가 열린 책 표지에 금 테(고른 것). ④ 즐겨찾기 별 · 쓰는 중 점은 앱 금빛 그대로. <b>그리지 않은 것</b> · 이름 · 소개 수정 창 · 기밀 서고 잠금 · 글쇠판.</p>'
              + LIB_JS},
    {"id": "vb-overview", "nav": "개요", "title": "개요 — 이어 쓰기 · 분류 목록 · 새 문서 시트가 종이",
     "lede": "개요는 읽고 고르는 면이 가장 많은 화면이다. 이어 쓰기(마지막 블록) · 분류 목록(긴 목록 창) · 찾은 결과 · 새 문서 시트를 종이로, 머리 · 찾기 칸 · 패널 · 단추는 먹으로 갈랐다. "
             "머리 띠에는 앱에 있는 라벨만 얹고(「이어 쓰기 · 2장 …」 · 「원고가 비어 있어요」 · 「새 문서」), 라벨 없는 목록은 띠 없이 종이 몸만. 구성 · 글 · 조건은 v3_overview(앱 대조) 그대로.",
     "items": [ov_main(), ov_search(), ov_sheet(), ov_panel(), ov_light(), ov_error(), ov_wide()],
     "notes": '<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + ref(OV_REF)
              + '<h3>치수 · 움직임</h3>' + spec_table(OV_SPEC)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 2단 머리에 작은 글 「개요」를 더함. ② 찾은 글자 굵게 + 금 밑줄(앱엔 강조 없음). '
                '③ 「새 문서」 알약에 먹 테(종이 위에서도 경계). <b>예시 세계</b> · 사용자 분류 「물건」 하나를 둔 프로젝트(시트의 「기타 ▾」가 생기는 조건).</p>'
              + OV_JS},
]
