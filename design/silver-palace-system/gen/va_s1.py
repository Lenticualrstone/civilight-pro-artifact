"""4판 변형 A 「남흑 밤하늘」 — 화면 1: 사무소 · 서재 · 개요 (접두사 va-1-).

바탕 = 남흑(.v4g-nav), 부품 = 4판 공통(v4_kit). 화면 구성 · 글 · 누르는 순서 · 눌러 보기는 3판 모듈(v3_home · v3_library · v3_overview,
4판 견본 v4_library)에서 가져왔고 겉만 이 변형으로 바꿨다. 움직임 성격 = 붓질 띠 · 괘선이 그어지며 나타남(시트 · 확인 창 · 알림이 뜰 때만).

사무소 무대는 정지 그림이 아니라 앱 효과 원본(탐정 모션 묶음 dm — 유리 모래시계 · 녹아 덮는 「열기」)을 남흑 바탕(data-bgc)으로 띄운다.
넘기기 · 빛 색 · 끝 칸 「+」는 묶음의 home.js가 그대로 돌리고, 이 모듈은 길게 누르기(사무소 정리) · 「새 프로젝트」 시트 · 「열기」 접착만 더한다.

지금 앱(바꾸지 않는 것) — feature/home Home.kt · HomeArrange.kt · Library.kt · Overview.kt, app ProjectPanel.kt:
- 사무소 전체 화면: 위 ≡(사이드 패널 열기) · 서재 아이콘만(Home.kt 472–480), 아래 이름 · 소개 · 날짜 → ‹ 열기 › → 점(612–660, 681–700)
- 끝 칸 「+」 · 「새 프로젝트」 · 「여기서 새 프로젝트를 시작해요」 · 「서재에 넣어 두고, 즐겨찾기하면 여기에 떠요」(662–676)
- 빈 사무소 「사무소가 비어 있어요」 · 「서재에서 별을 누르시면 여기에 띄워 둘게요.」 · 「서재로」(624–640)
- 사무소 정리: ✕ · 「사무소 정리」 · 「즐겨찾기 N개」 · 「완료」, 안내 한 줄, ⋮ 메뉴 넷, 「사무소에서 뺐어요 · 되돌리기」(HomeArrange.kt 126–199, 307–346)
- 서재: v4_library 머리말 그대로(Library.kt 211–523, LibraryShelf.kt 102–112)
- 개요: 찾기 「이 프로젝트 검색 · 이름 · 본문」(Overview.kt 248) · 검색 중…(324) · 맞는 문서 없음(328–331) · 이어 쓰기(511–525)
  · 분류 목록(607–656) · 분류 삭제 확인 창(684–686) · 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」(181) · 「새 문서」(201)
"""
import json

from base import ic, phone, wide, IC
from v4_kit import (art, top, band, pill, row, toast, num, empty, needle_x, ref_table)
import dm

PREFIX = "va-1-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUES = [_H._hue_of(c) for c in ("#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6")]   # home.js 빛 색 순서(남 · 금 · 라일락 · 보라)

NAVY = "#181924"   # 무대 바탕 = 남흑(키트 .v4g-nav 판 #1b1c2a → #16171f의 가운데)

IC.setdefault("va-1-l", '<path d="M15 6l-6 6 6 6"/>')
IC.setdefault("va-1-up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("va-1-dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("va-1-staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("va-1-starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')
IC.setdefault("va-1-edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("va-1-export", '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>')
IC.setdefault("va-1-arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("va-1-unarch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>')
IC.setdefault("va-1-del", '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>')
IC.setdefault("va-1-books", '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>')
IC.setdefault("va-1-qr", '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>')
IC.setdefault("va-1-box", '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>')
IC.setdefault("va-1-dash", '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>')
IC.setdefault("va-1-tune", '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>')
IC.setdefault("va-1-gem", '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>')
IC.setdefault("va-1-fopen", '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>')

# ═══════════════════════════ CSS ═══════════════════════════
CSS = r"""
/* ═════ 변형 A · 화면 1 (va-1-) ═════ */
.va-1-hide{display:none!important}
/* 눌림 · 포커스 · 끔 — 이 모듈 화면 공통 */
.pf.va-1 .v4-pill:active>span{filter:brightness(.9)}
.pf.va-1 .v4-row[data-act]:active,.pf.va-1 .va-1-tap:active{background:rgba(238,238,238,.08)}
.pf.va-1 .ph.lt .v4-row[data-act]:active,.pf.va-1 .ph.lt .va-1-tap:active{background:rgba(32,32,32,.06)}
.pf.va-1 button:focus-visible,.pf.va-1 [tabindex]:focus-visible{outline:2px solid var(--v4-t1,#eee);outline-offset:2px}
.pf.va-1 .va-1-off{opacity:.38;pointer-events:none}
/* 밝게 보조 글 대비 — 키트 #7a7a7a(종이 위 3.8:1)를 #6b6b6b(4.7:1)로 */
.pf.va-1 .ph.lt .v4-v{--v4-t3:#6b6b6b}

/* ── 움직임(새 효과) — 붓질 띠가 그어지고 · 괘선이 가운데에서 양쪽으로 그어지며 나타남. 사용자 동작으로 뜰 때만 ── */
@keyframes va-1-brush{from{background-size:0% 72%}to{background-size:100% 72%}}
@keyframes va-1-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes va-1-fade{from{opacity:0}to{opacity:1}}
@keyframes va-1-up{from{transform:translateY(100%)}to{transform:none}}
@keyframes va-1-pop{from{opacity:0;transform:translateY(-50%) scale(.96)}to{opacity:1;transform:translateY(-50%)}}
@keyframes va-1-drop{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
@keyframes va-1-rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.va-1-in .v4-band{animation:va-1-brush .45s cubic-bezier(.05,.7,.1,1) .15s both}
.va-1-in.v4-sheet{animation:va-1-up .45s cubic-bezier(.05,.7,.1,1) both}
.va-1-in.va-1-dlg{animation:va-1-pop .3s cubic-bezier(.05,.7,.1,1) both}
.va-1-in.va-1-mn{animation:va-1-drop .15s cubic-bezier(.2,0,0,1) both}
.va-1-in.v4-toast{animation:va-1-rise .2s cubic-bezier(.2,0,0,1) both}
.va-1-in.v4-toast .rl{animation:va-1-rule .3s cubic-bezier(.2,0,0,1) both}
.va-1-in.v4-toast b,.va-1-in.v4-toast .v4-pill{animation:va-1-fade .16s linear .16s both}
.va-1-in.v4-drw{animation:va-1-drw .26s cubic-bezier(.05,.7,.1,1) both}
@keyframes va-1-drw{from{transform:translateX(-100%)}to{transform:none}}
@media (prefers-reduced-motion:reduce){
  .va-1-in .v4-band,.va-1-in.v4-toast .rl{animation:none}
  .va-1-in.v4-sheet,.va-1-in.va-1-mn,.va-1-in.v4-toast,.va-1-in.v4-drw{animation:va-1-fade .15s linear both}
  .va-1-in.va-1-dlg{animation:none}}
body.rm .va-1-in .v4-band,body.rm .va-1-in.v4-toast .rl{animation:none}
body.rm .va-1-in.v4-sheet,body.rm .va-1-in.va-1-mn,body.rm .va-1-in.v4-toast,body.rm .va-1-in.v4-drw,body.rm .va-1-in.va-1-dlg{animation:va-1-fade .15s linear both}

/* ═════ 사무소 — 무대 = 앱 효과 원본(남흑 바탕) ═════ */
.pf.va-1-h .ph.dk,.pf.va-1-h .ph.lt{background:#181924!important}
.pf.va-1-h .scr{background:#181924}
.pf.va-1-h .ph.lt .scr{background:#F4F1EA}
.va-1-h .hmsw.fbsw{position:absolute;inset:0;z-index:0}
.va-1-h .lqst.hm6,.va-1-h .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#181924}
.va-1-h .trL{background:#181924}
.va-1-h .trL.trB{background:linear-gradient(180deg,#1b1c2a,#16171f)}
/* 끝 칸 「+」 = 빈 칸 문법(가는 선 사각 + 가운데 +) 64dp */
.va-1-h .hmplus{width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:0;background:rgba(22,23,31,.86);color:#eeeeee;box-shadow:inset 0 0 0 1px rgba(238,238,238,.55),0 6px 18px rgba(0,0,0,.45)}
/* 무대 위 얇은 층 — 글 · 단추만 누를 수 있고 나머지는 무대(넘기기 · 길게 누르기)로 */
.va-1-ui{position:absolute;inset:0;z-index:3;pointer-events:none;color:#eeeeee}
.va-1-ui button{pointer-events:auto}
.va-1-tp{position:absolute;left:6px;right:6px;top:27px;height:38px;display:flex;justify-content:space-between}
.va-1-ib{width:38px;height:38px;display:grid;place-items:center;color:#eeeeee;background:none;border:0;cursor:pointer}
.va-1-bt{position:absolute;left:16px;right:16px;bottom:14px;display:flex;flex-direction:column;align-items:center;gap:11px}
.va-1-h .hmts{position:relative;width:100%;height:78px;margin:0}
.va-1-h .hmt{position:absolute;left:0;right:0;top:auto;bottom:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px;padding:0;pointer-events:none}
.va-1-h .hmt b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font:500 19px/1.28 var(--fsr);color:#f1f1f4;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.va-1-h .hmt span{font-size:11px;line-height:1.45;color:#d4d4da;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.va-1-h .hmt small{font-size:9.5px;line-height:1.4;color:#a9a9b3;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.va-1-ctl{display:flex;align-items:center;gap:11px;pointer-events:none}
.va-1-rd{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:#eeeeee;border:0;cursor:pointer;
  background:rgba(5,6,12,.38);box-shadow:inset 0 0 0 1px rgba(238,238,238,.30)}
.va-1-rd.off{opacity:.35;pointer-events:none!important}
.va-1-ctl .v4-pill>span{min-width:76px;font-size:12.5px}
.va-1-h .hmdots{display:flex;gap:5px;align-items:center;justify-content:center;height:11px;margin:0}
.va-1-h .hmdots i{width:4px;height:4px;border-radius:50%;background:rgba(241,241,244,.4);transition:width .2s,background .2s}
.va-1-h .hmdots i.on{width:11px;border-radius:2px;background:#f1f1f4}
.va-1-h .hmdots i.pl{width:9px;height:9px;border-radius:0;background:none;color:rgba(241,241,244,.5);display:grid;place-items:center}
.va-1-h .hmdots i.pl.on{width:9px;color:#f1f1f4}
.va-1-emp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px}
.va-1-emp b{font:500 18px/1.3 var(--fsr);color:#f1f1f4;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.va-1-emp span{font-size:11px;line-height:1.5;color:#d4d4da}
.va-1-emp+.v4-pill{pointer-events:auto}
.ph.lt .va-1-ui .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
/* 「무대 안」 배치(밝게) — 위 막대 아래에만 무대 */
.va-1-in-st{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.va-1-in-st .va-1-bt{bottom:12px}
.pf.va-1-h .ph.lt .v4-top{background:#F4F1EA}
/* 사무소 정리 */
.va-1-ar{position:absolute;left:0;right:0;top:24px;bottom:0;z-index:8;background:var(--v4-solid)}
.va-1-ar .v4-top{top:0}
.va-1-ar .v4-top .v4-pill{margin-right:4px}
.va-1-ar .bd{position:absolute;left:12px;right:12px;top:52px;bottom:0}
.va-1-hint{font-size:11px;line-height:1.5;color:var(--v4-t2);padding:4px 4px 10px}
.va-1-ar .va-1-arow{min-height:57px;padding:4px 0;gap:6px}
.va-1-gr{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t3);flex:none;cursor:grab}
.va-1-mcv{width:32px;height:43px;flex:none;border:1px solid var(--v4-ln2);line-height:0;box-sizing:border-box}
.va-1-mcv svg.art{width:30px;height:41px;display:block}
.va-1-ar .tx b{display:block;font:400 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-1-ar .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-1-mo2{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer;flex:none;background:none;border:0}
.va-1-tail{min-height:46px;display:flex;align-items:center;gap:10px;padding:0 12px;border:1px solid var(--v4-ln2);color:var(--v4-t2);font-size:11px;margin-top:4px;box-sizing:border-box}
.va-1-tail .v4-slot{min-width:22px;min-height:22px;width:22px;height:22px}
.va-1-tail .v4-slot::before{width:10px;margin-left:-5px}.va-1-tail .v4-slot::after{height:10px;margin-top:-5px}
/* 판 메뉴 — 사무소 정리 · 서재 공통 */
.va-1-mn{width:176px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5)}
.va-1-mn .v4-row{cursor:pointer;background:none;border-color:transparent;font-size:11.5px;padding-left:8px;margin:0}
.va-1-mn .v4-row+.v4-row{margin-top:0}
.va-1-mn .v4-row.off{opacity:.38;pointer-events:none}
.ph.lt .va-1-mn{box-shadow:0 12px 26px rgba(0,0,0,.16)}
/* 시트 */
.va-1-sh .v4-band{font-size:17px}
.va-1-fl{margin-top:18px}
/* 펼친 화면(사무소) */
.va-1-w .hmsw.fbsw{left:213px}
.va-1-mp{position:absolute;left:0;top:0;bottom:0;width:213px;z-index:4;background:var(--v4-pn);border-right:1px solid var(--v4-ln2);padding:14px 10px 10px;display:flex;flex-direction:column;box-sizing:border-box}
.va-1-mp .v4-row{font-size:12px;background:none;border:0;margin:0;padding-left:10px}
.va-1-mp .va-1-wm{display:block;padding:0 8px 10px;margin-bottom:6px;border-bottom:1px solid var(--v4-ln);font:400 17px/1.3 var(--fsr)}
.va-1-sp{flex:1}
.va-1-mp hr{border:0;height:1px;background:var(--v4-ln);margin:6px 4px}
.va-1-warea{position:absolute;left:213px;width:233px;bottom:16px;z-index:3;display:flex;justify-content:center;align-items:center;gap:11px}
.va-1-sum{position:absolute;left:446px;right:10px;top:10px;bottom:10px;z-index:3;padding:12px 12px 10px;background:rgba(22,23,31,.86);border:1px solid var(--v4-ln2);display:flex;flex-direction:column;box-sizing:border-box}
.va-1-sum .va-1-lib{align-self:flex-end;margin:-8px -8px -6px 0;flex:none}
.va-1-sum .hmsums{position:relative;height:282px;flex:none}
.va-1-sum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:3px;opacity:0}
.va-1-sum .hmsum .v4-band{font-size:15px}
.va-1-sum .hmsum>span.i{font-size:11px;line-height:1.45;color:var(--v4-t2);margin-top:4px}
.va-1-sum .hmsum>small{font-size:9.5px;color:var(--v4-t3)}
.va-1-sum .va-1-sl{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;margin:10px 0 3px}
.va-1-sum .va-1-rc{display:flex;align-items:center;gap:8px;min-height:38px;padding:0 6px;font-size:11px;color:var(--v4-t1);border-bottom:1px solid var(--v4-ln)}
.va-1-sum .va-1-rc svg{color:var(--v4-t2);flex:none}
.va-1-sum .hmsum .v4-pill{margin-top:auto;align-self:center;pointer-events:auto}
.va-1-sum .hmjs{display:flex;flex-direction:column;gap:2px}
.va-1-sum .hmj{display:flex;align-items:center;gap:9px;min-height:38px;height:auto;border:0;border-radius:0;background:none;color:var(--v4-t1);font:400 11.5px var(--fs);text-align:left;padding:0 8px;cursor:pointer}
.va-1-sum .hmj.on{background:linear-gradient(90deg,var(--v4-cur),var(--v4-cur) 55%,transparent);box-shadow:inset 3px 0 0 var(--v4-curbar);font-weight:400}
.va-1-sum .hmj i{width:6px;height:6px;border-radius:50%;flex:none}

/* 아래 단추 줄(캡션) */
.va-1-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.va-1-btns button{font:500 11px/1 var(--fs);padding:6px 10px;border-radius:12px;border:1px solid var(--ln,#ccc);background:none;cursor:pointer;color:inherit}
.va-1-btns button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}

/* ═════ 서재 ═════ */
.va-1-lsc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.va-1-cnt{display:flex;align-items:baseline;gap:6px;padding:2px 16px 10px;font-size:10px;color:var(--v4-t2)}
.va-1-cnt .v4-num{font-size:26px;margin-right:8px}
.va-1-cv{display:block;flex:none;border:1px solid var(--v4-ln2);line-height:0}
.va-1-cv svg.art{display:block}
.va-1-hero{margin:0 13px 14px;background:var(--v4-row);border:1px solid var(--v4-ln);padding:10px;cursor:pointer}
.va-1-r1{display:flex;gap:12px}
.va-1-inf{flex:1;min-width:0;padding-top:1px;display:flex;flex-direction:column;gap:3px}
.va-1-lb{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em}
.va-1-t{font:400 16px/1.25 var(--fsr);color:var(--v4-t1)}
.va-1-ch{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-1-me{font-size:9.5px;color:var(--v4-t2);line-height:1.35}
.va-1-q{margin:9px 0 10px;padding:0 0 0 10px;border-left:1px solid var(--v4-ln2);font:400 11px/1.6 var(--fsr);color:var(--v4-t2)}
.va-1-q>div{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.va-1-q b{font:600 9.5px var(--fs);color:var(--v4-t1);margin-right:6px}
.va-1-dot{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
.va-1-hd{display:flex;align-items:center;justify-content:space-between;padding:0 6px 0 16px}
.va-1-hd .v4-band{font-size:15px}
.va-1-ac{height:38px;display:flex;align-items:center;gap:2px;padding:0 6px 0 10px;font-size:10.5px;color:var(--v4-t2);cursor:pointer}
.va-1-shelf{display:flex;gap:11px;padding:6px 13px 0;align-items:flex-start}
.va-1-bk{position:relative;flex:none;cursor:pointer;touch-action:none}
.va-1-cp{position:relative;display:block;padding:5px 20px 0 1px;font-size:11px;line-height:1.3;color:var(--v4-t1)}
.va-1-tl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.va-1-st{display:inline-block;vertical-align:-1px;margin-right:2px;color:#C2AE98}
.ph.lt .va-1-st{color:#76685A}
.va-1-cp i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.va-1-mo{position:absolute;right:-12px;top:-4px;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.va-1-lempty{padding:20px 22px;text-align:center}
.va-1-lempty b{display:block;font:400 13px/1.35 var(--fsr);color:var(--v4-t1)}
.va-1-lempty span{display:block;font-size:10px;color:var(--v4-t2);margin-top:4px;line-height:1.5}
.va-1-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.v4-v .v4-pill.va-1-fab>span{height:42px;padding:0 26px}
.ph.lt .va-1-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}
.va-1-drw .va-1-ph{padding:0 8px 10px;margin-bottom:6px;border-bottom:1px solid var(--v4-ln)}
.va-1-drw .va-1-ph b{display:block;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.va-1-drw .v4-row{font-size:12px;background:none;border:0;margin:0;padding-left:10px}
.va-1-dlg{top:50%;transform:translateY(-50%)}
.va-1-dlg .v4-band{font-size:15px;line-height:1.55}
.va-1-first{position:absolute;left:0;right:0;top:74px;bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:30px}
.va-1-first .v4-acts{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:10px}
.ph.lt .va-1-cv,.ph.lt .va-1-mcv{border-color:rgba(32,32,32,.28)}
.va-1-live .va-1-mn{display:none}
.va-1-live .va-1-mn.on{display:block}
.va-1-live .v4-toast{display:none}
.va-1-live .v4-toast.on{display:flex}
/* 서재 펼친 화면 — 왼쪽 기둥 + 오른쪽 격자 */
.va-1-pil{position:absolute;left:0;top:0;bottom:0;width:228px;border-right:1px solid var(--v4-ln);display:flex;flex-direction:column}
.va-1-pil .v4-top{position:relative;top:auto;margin-top:6px}
.va-1-pil .va-1-hero{margin:0 12px 12px;flex:1;display:flex;flex-direction:column}
.va-1-pil .va-1-r1{flex-direction:column;align-items:flex-start;gap:8px}
.va-1-pil .va-1-q>div{-webkit-line-clamp:4}
.va-1-pil .va-1-hero .v4-pill{margin-top:auto}
.va-1-rc2{position:absolute;left:228px;right:0;top:0;bottom:0}
.va-1-tools{display:flex;justify-content:flex-end;padding:6px 8px 0}
.va-1-grid{display:grid;grid-template-columns:repeat(3,87px);gap:16px 18px;padding:8px 16px 0}

/* ═════ 개요 ═════ */
.va-1-ovbg{background:linear-gradient(180deg,#1b1c2a,#16171f)}
.ph.lt .va-1-ovbg{background:#F4F1EA}
.va-1-save{display:flex;align-items:center;gap:4px;padding:0 10px 0 4px;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;flex:none}
.va-1-osc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:6px 13px 84px}
.va-1-ohd{display:flex;gap:12px;align-items:flex-start}
.va-1-ocv{position:relative;flex:none;width:88px;margin-top:4px;border:1px solid var(--v4-ln2);line-height:0;cursor:pointer}
.va-1-ocv svg.art{display:block;width:100%;height:auto}
.va-1-ocv .pen{position:absolute;right:4px;bottom:4px;width:17px;height:17px;border-radius:50%;background:var(--v4-solid);border:1px solid var(--v4-ln2);display:grid;place-items:center;color:var(--v4-t2)}
.va-1-ott{flex:1;min-width:0}
.va-1-ott .t{display:flex;align-items:center;min-height:38px;font:400 20px/1.2 var(--fsr);color:var(--v4-t1);cursor:text}
.va-1-ott .l{display:flex;align-items:center;min-height:38px;font-size:11.5px;line-height:1.4;color:var(--v4-t2);cursor:text}
.va-1-find{position:relative;display:flex;align-items:center;gap:8px;min-height:42px;margin:12px 0 10px;padding:0 4px 0 12px;border:1px solid var(--v4-ln2);background:var(--v4-in);font-size:11.5px;color:var(--v4-t3);box-sizing:border-box}
.va-1-find>svg{flex:none;color:var(--v4-t2)}
.va-1-find.on{border-color:var(--v4-gold)}
.va-1-find .q{color:var(--v4-t1)}
.va-1-find .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-3px}
.va-1-find .v4-x{margin-left:auto;color:var(--v4-t2)}
.va-1-oct{background:var(--v4-row);border:1px solid var(--v4-ln);padding:9px 10px 10px;margin-bottom:12px}
.va-1-oct .k{font-size:10px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-1-oct .va-1-q{margin:7px 0 9px}
.va-1-oct .va-1-q>div{-webkit-line-clamp:1}
.va-1-oct.w{display:flex;align-items:center;gap:14px}
.va-1-oct.w .bd{flex:1;min-width:0}
.va-1-oct.w .va-1-q{margin:7px 0 0}
.va-1-oct.w .va-1-q>div{-webkit-line-clamp:2}
.va-1-cr{min-height:47px;cursor:pointer}
.va-1-cr .tx b{display:block;font-weight:500;font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-1-cr .tx i{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-1-cr .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.va-1-cr .end{color:var(--v4-t2)}
.va-1-cr .ico .v4-slot{min-width:20px;min-height:20px;width:20px;height:20px}
.va-1-cr .ico .v4-slot::before{width:9px;margin-left:-4.5px}.va-1-cr .ico .v4-slot::after{height:9px;margin-top:-4.5px}
.va-1-mono{width:26px;height:26px;flex:none;display:grid;place-items:center;border:1px solid var(--v4-ln2);font:400 13px/1 var(--fsr);color:var(--v4-t1)}
.va-1-mono.ch{width:22px}
.va-1-gap{height:9px}
.va-1-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px}
.va-1-g2 .v4-row+.v4-row{margin-top:0}
.va-1-g2>*{margin-bottom:4px}
.va-1-loading{padding:16px 4px;font-size:11px;color:var(--v4-t2)}
.va-1-noh{padding-top:34px}
/* 프로젝트 패널 */
.va-1-pp{display:flex;flex-direction:column;width:240px;padding:28px 10px 8px}
.va-1-pp.perm{position:absolute;left:0;top:0;bottom:0;width:213px;z-index:4;padding-top:12px;border-width:0 1px 0 0}
.va-1-pp .nm{padding:0 6px;font:400 17px/1.3 var(--fsr);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.va-1-pp .ln{width:38px;height:1px;background:var(--v4-ln2);margin:7px 6px 10px}
.va-1-sq{display:flex;gap:6px;margin:0 3px 8px}
.va-1-sq span{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln2);color:var(--v4-t2);cursor:pointer}
.va-1-sq span.mk{color:var(--v4-gold)}
.va-1-pp .va-1-find{margin:0 3px 6px;min-height:38px;font-size:11px}
.va-1-pp .v4-row{min-height:46px;font-size:12px;background:none;border:0;margin:0;padding-left:10px}
.va-1-pp .v4-row .end{font-size:10px}
.va-1-ps{flex:1;min-height:0;overflow:hidden;margin-top:4px;border-top:1px solid var(--v4-ln);-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.va-1-pl{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;padding:10px 10px 3px}
.va-1-pd{display:flex;align-items:center;min-height:38px;padding:0 10px;font-size:11px;color:var(--v4-t2);cursor:pointer}
.va-1-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.va-1-pd .t em{font-style:normal;font-weight:600;color:var(--v4-t1)}
.va-1-pd .va-1-dot{margin-left:7px}
.va-1-pp .foot{flex:none;margin-top:4px}
/* 새 문서 시트 */
.va-1-ns{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none;padding-bottom:14px}
.va-1-ns::-webkit-scrollbar{display:none}
.va-1-kinds{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:14px;position:relative}
.va-1-kd{height:38px;border:1px solid var(--v4-ln2)!important;background:var(--v4-in)!important;color:var(--v4-t2)!important;font:400 11.5px var(--fs)!important;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:2px;padding:0}
.va-1-kd.on{border-color:var(--v4-gold)!important;color:var(--v4-t1)!important}
.va-1-km{position:absolute;right:0;top:88px;width:150px;padding:4px;z-index:7}
.va-1-ns .v4-in{margin-top:16px}
.va-1-ns .v4-in+.v4-in{margin-top:16px}
.va-1-ns .v4-in .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-1-dd{flex:none;color:var(--v4-t2);margin-right:-4px}
.va-1-help{font-size:9.5px;color:var(--v4-t3);line-height:1.45;margin-top:5px}
.va-1-yr{display:flex;gap:8px;align-items:center;margin-top:16px}
.va-1-yr .v4-in{flex:1;margin:0!important}
.va-1-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:11.5px;color:var(--v4-t1)}
.va-1-ck i{width:15px;height:15px;border:1px solid var(--v4-ln2);display:grid;place-items:center;font-style:normal;font-size:10px;color:#202020}
.va-1-ck.on i{background:var(--v4-gold);border-color:var(--v4-gold)}
/* 펼친 화면(개요) */
.va-1-wc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.va-1-wc .v4-top{top:0}
.va-1-wc .va-1-osc{top:50px;padding:8px 21px 80px}
.va-1-wc .va-1-ocv{width:146px}
.va-1-wc .va-1-ott .t{font-size:22px}
"""


# ═══════════════════════════ 공통 ═══════════════════════════
def fig(body, dark=True, cls="", label="", sub="", tag=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-nav va-1{' ' + cls if cls else ''}", label=label, sub=sub, tag=tag)


def wfig(body, dark=True, cls="", label="", sub="", w=640, h=540):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h)
    return f.replace('class="pf wide"', f'class="pf wide v4 v4g-nav va-1{" " + cls if cls else ""}"', 1)


RPL = '<button type="button" data-va1r>새 효과 다시 보기</button>'


def rpl(f):
    return f.replace("</figcaption>", btns(RPL) + "</figcaption>", 1)


def btns(*items):
    return '<div class="va-1-btns">' + "".join(items) + "</div>"


def menu_panel(rows_html, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn va-1-mn {cls}"{st}>{rows_html}</div>'


def dim(cls=""):
    return f'<div class="v4-dim {cls}"></div>'


def main_panel(cur="서재", perm=False, counts=("진행 중 5", "4")):
    """앱 사이드 패널(서재 패널) — Civilight → 사무소 · 서재 · 즐겨찾기 · 조사 수첩 → 구분선 → 기밀 서고 → (빈 칸) → 웹에 연결 · 설정."""
    def r(t, i, end=""):
        return row(t, icon=i, end=end, cls="v4-cur" if t == cur else "")
    inner = ('<span class="va-1-wm">Civilight</span>' if perm else '<div class="va-1-ph"><b>Civilight</b></div>')
    inner += (r("사무소", "hour") + r("서재", "book", counts[0]) + r("즐겨찾기", "va-1-staro", counts[1]) + r("조사 수첩", "va-1-books")
              + "<hr>" + r("기밀 서고", "lock") + '<span class="va-1-sp"></span>' + r("웹에 연결", "va-1-qr") + r("설정", "set"))
    if perm:
        return f'<div class="va-1-mp">{inner}</div>'
    return f'<div class="v4-pn v4-drw va-1-drw va-1-in">{inner}</div>'


# ═══════════════════════════ 사무소 ═══════════════════════════
# (이름, 한 줄 소개, 날짜, 표지, 원고 장, 위키, 빛 색) — 즐겨찾기 넷 = home.js 빛 색 순서
PROJ = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:41", "palace", 3, 12, "#8FB2F2"),
        ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 23:12", "archive", 2, 9, "#C2AE98"),
        ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#BDB6CF"),
        ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "11월 30일", "lab", 1, 7, "#8F72E6")]
N = len(PROJ)
RECENT_CH = [("2장 · 연회 다음 날", "3장 · 동쪽 회랑", "1장 · 연회"), ("2장 · 감찰관의 장부", "1장 · 미결 서랍"),
             ("1장 · 회랑",), ("1장 · 녹는점",)]


def stage(lit=1, k=0, static=False, wide_=False):
    hue = HUES[k] if lit else "1,1,1,0"
    cls = "lqst hm6 fb" + (" hmb" if static else "")
    ex = ' data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6"' if wide_ else ""
    bud = 230000 if wide_ else (60000 if static else 160000)
    pon = static and not lit
    pst = ' style="opacity:1;transform:none"' if pon else ""
    return (f'<div class="{cls}" data-bud="{bud}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga" data-bgc="{NAVY}"{ex}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus{" on" if pon else ""}" data-va1="new" aria-label="새 프로젝트"{pst}>{ic("plus", 22, 1.6)}</button></div>')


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
    out = []
    for i in range(N):
        out.append(f'<i data-k="{i}" class="{"on" if i == k else ""}"></i>')
    out.append(f'<i class="pl{" on" if k == N else ""}" data-k="{N}">{ic("plus", 9, 2.2)}</i>')
    return '<div class="hmdots" aria-hidden="true">' + "".join(out) + "</div>"


def ctl(k, live=False):
    prev = f'<button type="button" class="va-1-rd{" off" if k == 0 else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("va-1-l", 18, 1.6)}</button>'
    nxt = f'<button type="button" class="va-1-rd{" off" if k >= N else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button>'
    opn = pill("열기", "pr", icon="book", cls="hmgo va-1-open", attrs='data-va1="open" style="pointer-events:auto"')
    new = pill("새 프로젝트", "pr", icon="plus", cls="va-1-newb", attrs='data-va1="new" style="pointer-events:auto"')
    if live:
        mid = opn + new.replace('class="v4-pill', 'class="va-1-hide v4-pill', 1)
    else:
        mid = opn if k < N else new
    return f'<div class="va-1-ctl">{prev}{mid}{nxt}</div>'


def top_icons():
    return (f'<div class="va-1-tp"><button type="button" class="va-1-ib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>'
            f'<button type="button" class="va-1-ib" aria-label="서재">{ic("book", 19, 1.5)}</button></div>')


def home_ui(k=0, live=False, empty_=False, icons=True):
    tp = top_icons() if icons else ""
    if empty_:
        bt = ('<div class="va-1-bt"><div class="va-1-emp"><b>사무소가 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div>'
              + pill("서재로", "pr", icon="book", attrs='style="pointer-events:auto"') + "</div>")
    else:
        texts = "".join(hmt(i, show=(i == k)) for i in range(N + 1)) if live else hmt(k, True)
        bt = f'<div class="va-1-bt"><div class="hmts">{texts}</div>{ctl(k, live)}{dots(None if live else k)}</div>'
    return f'<div class="va-1-ui">{tp}{bt}</div>'


def new_sheet(hidden=False):
    h = " va-1-hide" if hidden else ""
    return (f'<div class="v4-dim va-1-shd{h}" data-va1="cancel"></div>'
            f'<div class="v4-pn v4-sheet va-1-sh va-1-in{h}"><span class="hdl"></span>' + band("새 프로젝트")
            + '<div class="va-1-fl"><div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
            + '<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
            + '<div class="v4-acts half">' + pill("취소", attrs='data-va1="cancel"') + pill("만들기", "pr", attrs='data-va1="cancel"') + "</div></div>")


def arrange(hidden=False, open_row=None, removed=False):
    """사무소 정리(길게 누르기). open_row = 처음부터 ⋮ 메뉴를 펼친 줄."""
    done = pill("완료", "pr", attrs='data-va1="done"')
    tb = (f'<div class="v4-top"><button type="button" class="ld" data-va1="done" aria-label="닫기" style="background:none">{needle_x(18)}</button>'
          f'<span class="tt"><small class="va-1-cnt2">즐겨찾기 {N}개</small><b>사무소 정리</b></span>{done}</div>')
    rows = ""
    for i, t in enumerate(PROJ):
        rows += (f'<div class="v4-row va-1-arow" data-i="{i}"><span class="va-1-gr">{ic("drag", 18, 1.5)}</span>'
                 f'<span class="va-1-mcv">{art(t[3], 30, 41)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<button type="button" class="va-1-mo2" data-amo aria-label="메뉴">{ic("v4_more", 17, 1.6)}</button></div>')
    tail = f'<div class="va-1-tail"><span class="v4-slot"></span>새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = menu_panel("", cls="va-1-amn", style="right:14px")
    ts = toast("사무소에서 뺐어요", action="되돌리기", cls="va-1-ats", style="bottom:18px")
    h = " va-1-hide" if hidden else ""
    op = f' data-open="{open_row}"' if open_row is not None else ""
    return (f'<div class="va-1-ar va-1-live{h}"{op}>{tb}<div class="bd"><div class="va-1-hint">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
            f'<div class="va-1-list">{rows}</div>{tail}</div>{mn}{ts}</div>')


def hph(f, start=0, cls="va-1-hph"):
    """home.js가 넘기기를 맡는 휴대폰 — .ph에 hm · data-hmp."""
    return f.replace('class="ph ', f'data-hmp="fb" data-start="{start}" data-face="0" class="ph hm {cls} ', 1)


def home_live():
    trA = sw(stage(1, 0)) + home_ui(0, live=True)
    trB = '<div class="v4-v v4-s va-1-ovbg">' + ov_inner(live_name=True) + "</div>"
    body = ('<div class="v4-v v4-s">'
            f'<div class="lqt tr-hmopen va-1-lqt" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{trB}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            + new_sheet(hidden=True) + arrange(hidden=True) + "</div>")
    f = fig(body, cls="va-1-h",
            label="① 사무소 — 기본 (눌러 보기 · 앱 무대 원본)",
            sub="무대는 앱 효과 원본(실시간 유리 모래시계)을 남흑 바탕으로 띄웠다. 좌우로 끌거나 ‹ › 로 넘기면 빛 색 · 이름이 바뀌고, 끝 칸에서 빛이 꺼지며 가운데 빈 칸 「+」. "
                "「열기」 → 모래시계가 녹아 화면을 덮고 밀려 올라가며 개요(앱 녹는 전환 그대로, 1.8초). 무대를 길게 누르면 사무소 정리, 「+」 · 「새 프로젝트」 → 시트(붓질 띠가 그어지며 — 새 효과). "
                "얇은 층: 아이보리 육각 알약 「열기」 38px · 1px 고리 ‹ › 38px · 빈 칸 「+」 50px. 제목 세리프 19px(24sp) 2줄까지 · 소개 11px · 날짜 9.5px.",
            tag="(새 효과) 붓질 띠 그어짐")
    f = f.replace("</figcaption>", btns('<button type="button" data-va1b="back">개요에서 돌아가기(거꾸로)</button>',
                                        '<button type="button" data-lq2="slow:1" aria-pressed="false">3배 천천히</button>') + "</figcaption>", 1)
    return hph(f)


def home_end():
    body = ('<div class="v4-v v4-s">' + sw(stage(0, N, static=True)) + home_ui(N) + "</div>")
    return fig(body, cls="va-1-h", label="② 끝 칸 — 빛 꺼짐 + 빈 칸 「+」",
               sub="끝까지 넘기면 빛이 꺼져 은회색(모래가 멈춤 — 앱 효과 그대로), 가운데 「+」는 4판 빈 칸 문법(가는 선 사각 50px = 64dp + 가운데 +, 단서판 빈 칸 · 신문 기사 자리 · 파트너 편성 · 가상 실험). "
                   "「열기」 자리에 「+ 새 프로젝트」, › 는 꺼짐(.35), 점 줄 끝 「+」가 밝다. 정지 그림(무대를 한 번만 그림).")


def home_sheet():
    body = ('<div class="v4-v v4-s">' + sw(stage(0, N, static=True)) + home_ui(N) + new_sheet() + "</div>")
    return fig(body, cls="va-1-h", label="③ 「새 프로젝트」 시트 — 붓질 띠 제목",
               sub="남흑 판 + 위 1px 테, 손잡이 32×3px. 제목 「새 프로젝트」 뒤로 남청 붓질 띠가 왼→오로 그어진다(450ms · 강조 감속 · 시트가 오른 뒤 140ms — 새 효과). "
                   "고른 칸 = 금 테 + 라벨이 테에 얹힘(앱 OutlinedTextField). 취소(먹) | 만들기(아이보리) 반반 38px. 글은 앱 그대로(Library.kt 485–523). 글쇠판은 그리지 않음.",
               tag="(새 효과) 붓질 띠 그어짐")


def home_arrange():
    body = '<div class="v4-v v4-s">' + arrange(open_row=0) + "</div>"
    return fig(body, cls="va-1-h", label="④ 사무소 정리 — ⋮ 메뉴 (눌러 보기)",
               sub="길게 누르면 열린다(①에서도). 위 막대 = 바늘 ✕ · 2단 머리(「즐겨찾기 4개」 / 「사무소 정리」) · 아이보리 「완료」. 줄 57px(72dp) = 짙은 반투명 행 + 1px 테: 끌기 손잡이 · 표지(1px 테) · 세리프 제목 · 소개 · 날짜 · ⋮. "
                   "⋮ → 판 메뉴(첫 줄은 「앞으로 옮기기」 꺼짐). 「즐겨찾기에서 빼기」 → 줄이 빠지고 괘선 사이 알림 「사무소에서 뺐어요 · 되돌리기」(괘선이 가운데에서 양쪽으로 그어짐 — 새 효과). 맨 끝 칸은 빈 칸 문법.",
               tag="(새 효과) 괘선 그어짐")


def home_empty():
    body = '<div class="v4-v v4-s">' + sw(stage(0, N, static=True)) + home_ui(empty_=True) + "</div>"
    return fig(body, cls="va-1-h", label="⑤ 빈 사무소 — 즐겨찾기가 없을 때",
               sub="무대 가운데 빈 칸 「+」(누르면 새 프로젝트), 아래 세리프 「사무소가 비어 있어요」 18px + 안내 + 아이보리 「서재로」. ‹ › · 점 줄은 없다(앱 그대로).")


def home_light():
    tb = top("사무소", small="CIVILIGHT", lead="menu", right=("book",))
    st = '<div class="va-1-in-st">' + sw(stage(1, 1, static=True)) + home_ui(1, icons=False) + "</div>"
    body = '<div class="v4-v v4-s">' + tb + st + "</div>"
    return fig(body, dark=False, cls="va-1-h", label="⑥ 밝게 — 「무대 안」 배치",
               sub="앱은 밝은 테마에서도 무대가 어둡다(StageInk). 테마를 따르는 곳은 「무대 안」 배치의 위 막대뿐이라, 아이보리 종이 위 막대(≡ · 2단 머리 「CIVILIGHT / 사무소」 · 서재) 아래 남흑 무대를 그렸다. "
                   "무대 위 부품은 어둡게와 같다. 전체 화면 배치(기본)에서는 ①과 똑같이 보인다.")


def home_wide():
    sums = ""
    for k in range(N + 1):
        if k < N:
            n, intro, d, _cv, ch, wk, _c = PROJ[k]
            rc = "".join(f'<div class="va-1-rc">{ic("pen", 13, 1.5)}<span>{c}</span></div>' for c in RECENT_CH[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}">' + band(n, sm=True)
                     + f'<span class="i">{intro}</span><small>{d} · 원고 {ch}장 · 위키 {wk}</small>'
                     + f'<div class="va-1-sl">최근에 쓴 곳</div>{rc}' + pill("열기", "pr", icon="book") + "</div>")
        else:
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="true">' + band("새 프로젝트", sm=True)
                     + '<span class="i">여기서 새 프로젝트를 시작해요</span><small>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</small>'
                     + pill("새 프로젝트", "pr", icon="plus", attrs='data-va1="new"') + "</div>")
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i style="background:{PROJ[k][6]}"></i>{PROJ[k][0]}</button>' for k in range(N))
    summ = (f'<div class="va-1-sum"><span class="va-1-ib va-1-lib" style="color:var(--v4-t2)">{ic("book", 18, 1.5)}</span>'
            f'<div class="hmsums">{sums}</div><div class="va-1-sl">프로젝트 바로 가기</div><div class="hmjs">{jump}</div></div>')
    area = (f'<div class="va-1-warea"><button type="button" class="va-1-rd off" data-hm="prev" aria-label="이전 프로젝트">{ic("va-1-l", 18, 1.6)}</button>'
            f'{dots()}<button type="button" class="va-1-rd" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button></div>')
    body = ('<div class="v4-v v4-s va-1-w">' + sw(stage(1, 0, wide_=True), style="left:213px")
            + main_panel("사무소", perm=True) + summ + area + "</div>")
    f = wfig(body, cls="va-1-h", label="⑦ 펼친 화면(폴드8 안쪽) — 패널 · 무대 · 옆 요약 (눌러 보기)",
             sub="앱 그대로 왼쪽 패널은 늘 보이고(≡ 없음, 지금 「사무소」 = 남청 판 + 세로 띠), 무대는 패널 오른쪽 끝까지 남흑, 모래시계는 무대 58% 영역 가운데, 그 아래 ‹ 점 › . "
                 "오른쪽 요약 판 = 남흑 판 + 1px 테(뒤 무대가 조금 비침): 붓질 띠 제목 · 소개 · 날짜 · 원고 N장 · 위키 N · 「최근에 쓴 곳」 줄 38px · 아이보리 「열기」, 「프로젝트 바로 가기」 줄 38px(지금 = 남청 판, 점 = 앱 표지 빛 색). 두 목록 줄은 목록 하한 46px보다 낮은 38px(= 앱 48dp, 누르는 하한은 지킴). "
                 "넘기거나 바로 가기를 눌러 보세요. 「열기」 연출은 ①에서.")
    return f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph hm va-1-hph ', 1)


HOME_JS = r"""<script>
document.addEventListener('DOMContentLoaded',()=>{
  const MAP={'유리등 항로':'은빛 궁전의 밤','소금 공국 연대기':'왕립 감찰원 기록','잿빛 정원의 아이들':'동쪽 회랑의 편지','등대지기 노트':'실버리움 연구 노트'};
  const fix=s=>{let o=s||'';for(const k in MAP)o=o.split(k).join(MAP[k]);return o;};
  const replay=el=>{if(!el)return;el.classList.remove('va-1-in');void el.offsetWidth;el.classList.add('va-1-in');};
  const P=__PROJ__, N=P.length;
  // 「열기」 녹는 전환 — 묶음의 data-lq2 「tr:hmopen」은 같은 이름의 다른 보기(움직임 모듈)까지 함께 돌리므로, 내 보기에만 진행을 건다
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const rmOn=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const slow=()=>document.querySelector('[data-lq2="slow:1"][aria-pressed="true"]')?3:1;
  const melt=(ph,back)=>{const l=L(),cv=ph.querySelector('.va-1-lqt canvas.lqo'),v=l&&cv?l.views.find(x=>x.el===cv):null;if(!v)return;
    const at=v.t||0;if(back&&at<.5)return;if(!back&&at>.5)return;v.freeze=null;
    if(rmOn()){const h=ph.querySelector('.va-1-lqt');h.style.transition='opacity 150ms linear';h.style.opacity='0';
      setTimeout(()=>{v.an={m:{t0:-1e9,dur:1,rev:!!back}};v.dirty=true;l.freeze('.va-1-nil',null);h.style.opacity='1';},150);return;}
    const d=(back?1500:1800)*slow();v.an={m:{t0:performance.now(),dur:d,rev:!!back}};v.dirty=true;l.freeze('.va-1-nil',null);
    setTimeout(()=>{v.dirty=true;l.freeze('.va-1-nil',null);},d+60);};   // 끝 프레임(t = 0 · 1)을 확실히 그림
  document.querySelectorAll('[data-va1b=back]').forEach(b=>b.addEventListener('click',()=>{const ph=b.closest('figure').querySelector('.ph');if(ph)melt(ph,true);}));
  document.querySelectorAll('.ph.va-1-hph').forEach(ph=>{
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
      ph.querySelectorAll('.va-1-open').forEach(b=>b.classList.toggle('va-1-hide',k>=N));
      ph.querySelectorAll('.va-1-newb').forEach(b=>b.classList.toggle('va-1-hide',k<N));};
    ph.querySelectorAll('.hmt,.hmsum').forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));
    sync();
    const sh=ph.querySelector('.va-1-sh'),shd=ph.querySelector('.va-1-shd'),ar=ph.querySelector('.va-1-ar');
    const sheet=on=>{if(!sh)return;sh.classList.toggle('va-1-hide',!on);shd.classList.toggle('va-1-hide',!on);if(on)replay(sh);};
    ph.addEventListener('click',e=>{const b=e.target.closest('[data-va1]');if(!b)return;const a=b.dataset.va1;
      if(a==='new')sheet(true);
      else if(a==='cancel')sheet(false);
      else if(a==='done'&&ar&&ph.contains(ar)&&ph.querySelector('.lqt'))ar.classList.add('va-1-hide');
      else if(a==='open'){const k=cur();if(k>=N)return;
        ph.querySelectorAll('.va-1-ovn').forEach(x=>x.textContent=P[k][0]);ph.querySelectorAll('.va-1-ovi').forEach(x=>x.textContent=P[k][1]);
        melt(ph,false);}});
    // Enter = 열기(끝 칸이면 새 프로젝트 시트) — 묶음 home.js의 안내 알림 대신 이 화면의 동작으로
    if(sw)ph.addEventListener('keydown',e=>{if(e.key!=='Enter'||e.target!==sw)return;e.preventDefault();e.stopPropagation();const k=cur();
      if(k>=N){sheet(true);return;}ph.querySelectorAll('.va-1-ovn').forEach(x=>x.textContent=P[k][0]);ph.querySelectorAll('.va-1-ovi').forEach(x=>x.textContent=P[k][1]);melt(ph,false);},true);
    // 길게 누르기(500ms, 8px 안) = 사무소 정리
    if(sw&&ar){let lp=null,x0=0,y0=0;
      sw.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;x0=e.clientX;y0=e.clientY;clearTimeout(lp);
        lp=setTimeout(()=>{lp=null;ar.classList.remove('va-1-hide');},500);});
      sw.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-x0,e.clientY-y0)>8){clearTimeout(lp);lp=null;}});
      ['pointerup','pointercancel'].forEach(t=>sw.addEventListener(t,()=>{clearTimeout(lp);lp=null;}));}
  });
  // 캡션 「다시 보기」 — 정지 화면의 새 효과(붓질 띠 · 괘선)를 다시 그림
  document.querySelectorAll('[data-va1r]').forEach(b=>b.addEventListener('click',()=>b.closest('figure').querySelectorAll('.va-1-in').forEach(replay)));
  // 사무소 정리 — ⋮ 메뉴 · 옮기기 · 빼기 + 되돌리기
  const MI=__MI__;
  document.querySelectorAll('.va-1-ar').forEach(ar=>{
    const list=ar.querySelector('.va-1-list'),mn=ar.querySelector('.va-1-amn'),ts=ar.querySelector('.va-1-ats'),cnt=ar.querySelector('.va-1-cnt2');
    let open=null,undo=null,tt=null;
    const rows=()=>[...list.querySelectorAll('.va-1-arow')];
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
      const m=e.target.closest('[data-amo]'),a=e.target.closest('[data-act]'),u=e.target.closest('.va-1-ats .v4-pill');
      if(a&&open){const r=open,v=a.dataset.act;close();
        if(v==='up'&&r.previousElementSibling)list.insertBefore(r,r.previousElementSibling);
        if(v==='dn'&&r.nextElementSibling)list.insertBefore(r.nextElementSibling,r);
        if(v==='rm'){undo={r,next:r.nextElementSibling};r.remove();count();say();}
        return;}
      if(m){show(m.closest('.va-1-arow'));return;}
      if(mn.classList.contains('on')){close();return;}
      if(u&&undo){list.insertBefore(undo.r,undo.next);undo=null;count();ts.classList.remove('on');}
    });
    if(ar.dataset.open!=null)requestAnimationFrame(()=>show(rows()[+ar.dataset.open]));
  });
});
</script>"""
HOME_JS = (HOME_JS.replace("__PROJ__", json.dumps([[p[0], p[1]] for p in PROJ], ensure_ascii=False))
           .replace("__MI__", json.dumps({"up": ic("va-1-up", 17, 1.5), "dn": ic("va-1-dn", 17, 1.5), "book": ic("book", 17, 1.5),
                                          "star": ic("va-1-staro", 17, 1.5)}, ensure_ascii=False)))

HOME_REF = [
    ("바탕 · 무대", "앱 효과 원본(실시간 유리 모래시계 · 녹는 「열기」)을 남흑 바탕 #181924로 — 화면 끝까지", "바탕 남흑: 설정 밤하늘 · 확인 창 판 · 의뢰 상세 판 · 캐릭터 · 편지 책상 — 5", "무대 · 빛 색(프로젝트 표지 색) · 끝 칸 빛 꺼짐 · 넘기기 320ms · ‹ › 420ms · 「열기」 1800ms(Home.kt · core/effects)"),
    ("위", "≡ · 서재 아이콘만, 막대 · 제목 없음(38px)", "—(앱 그대로, 4판 2단 머리는 「무대 안」 배치에만)", "PlainIcon 48dp 두 개(Home.kt 472–480)"),
    ("이름 · 소개 · 날짜", "세리프 19px 2줄 · 11px · 9.5px, 글자 그림자만", "—", "건너뛰는 페이드(나가는 이름 처음 절반, 들어오는 이름 나머지 절반)"),
    ("‹ ›", "1px 고리 38px 원 + 짙은 반투명 속(첫 · 끝 칸 꺼짐 .35)", "아이콘 탭 줄 지금 = 고리: 설정 · 의뢰 · 캐릭터 — 3", "RoundIcon 48dp(반투명 유리 + 머리카락 테) 자리 · 꺼짐 조건"),
    ("열기 · 새 프로젝트 · 서재로", "아이보리 육각 알약 38px(양 끝 안 마름모 점)", "뽑기 · 관찰 · 의뢰 「추적 취소」 · 확인 창 · 가상 실험 — 5", "StageButton 흰 알약 48dp · 글 · 아이콘"),
    ("끝 칸 「+」", "빈 칸 = 가는 선 사각 50px + 가운데 +", "단서판 빈 칸 · 신문 기사 자리 · 파트너 편성 · 가상 실험 — 4", "PlusOnStage 64dp · 빛이 반쯤 꺼진 뒤 나타남(0.92 → 1배)"),
    ("점 줄", "앱 그대로(지금 = 긴 점, 끝 +) — 금 · 남청 없음", "—", "PageDots(8칸 넘으면 「2 / 9」)"),
    ("새 프로젝트 시트", "남흑 판 · 붓질 띠 제목 · 금 테 고른 칸 · 먹 | 아이보리 알약", "붓질 띠 — 5 · 금 테 — 5+ · 알약 — 5", "제목 · 한 줄 소개 · 취소 | 만들기(NewProjectSheet)"),
    ("사무소 정리", "2단 머리 · 바늘 ✕ · 짙은 행 57px · 판 메뉴 · 괘선 알림 · 빈 칸 끝 줄", "2단 머리 — 5 · 바늘 ✕ — 3+ · 행 — 3 · 괘선 알림 — 4", "글 · 메뉴 넷 · 꺼짐 조건 · 알림 · 되돌리기(HomeArrange.kt)"),
    ("펼친 화면", "앱 패널(지금 = 남청) · 남흑 무대 · 남흑 요약 판 + 붓질 띠 제목", "지금 항목 남청 — 4 · 붓질 띠 — 5", "패널 늘 보임 · 요약 판 구성(Home.kt 752–) · 패널 280dp · 무대 58%(3·4판 모듈에서 옮김, 재확인 안 함)"),
    ("움직임", "시트가 뜰 때 붓질 띠 450ms · 알림 괘선 300ms(새 효과)", "—", "무대 효과 · 녹는 전환 · 넘기기 곡선은 앱 그대로"),
]

HOME_SPEC = [
    ("무대 위 ≡ · 서재", "38px(48dp) · 아이콘 19px(24dp) · 바탕 · 테 없음", "—", "—"),
    ("‹ ›", "38px 원 · 1px 테 rgba(238,238,238,.30) · 속 rgba(5,6,12,.38) · 간격 11px(14dp)", "꺼짐 .35 · 눌림 밝기 .9", "—"),
    ("「열기」 알약", "높이 38px(36 + 테 1px×2) · 양 끝 11px 뾰족 · 마름모 점 4px · 세리프 12.5px", "눌림 밝기 .9 · 포커스 2px 테두리", "—"),
    ("빈 칸 「+」", "50px(64dp) · 1px 테 .36 · 속 rgba(5,6,12,.42) · + 22px", "—", "빛이 반쯤 꺼진 뒤 0.92 → 1배 + 페이드(앱 home.js 그대로)"),
    ("시트", "판 #1d1f2c · 위 테 1px · 안쪽 8 · 16 · 16px · 칸 사이 13px · 단추 위 16px", "고른 칸 = 금 테 #C2AE98 · 라벨 9px 금", "오름 450ms (0.05, 0.7, 0.1, 1) → 붓질 띠 420ms (0.2, 0, 0, 1) 140ms 뒤 · 동작 줄이기 = 150ms 투명도만"),
    ("괘선 알림", "높이 ≥ 38px · 위 · 아래 1px 선(양 끝 옅게) + 가운데 마름모 5px · 글 11.5px", "「되돌리기」 먹 알약 38px", "오름 6px 200ms + 괘선 가운데에서 양쪽 280ms + 글 160ms 뒤 페이드 · 4초 뒤 사라짐"),
    ("정리 줄", "57px(72dp) · 손잡이 38×46 · 표지 32×43 · ⋮ 38×46", "꺼진 메뉴 줄 .38", "메뉴 150ms 4px 내려오며 페이드"),
]


# ═══════════════════════════ 서재 ═══════════════════════════
RECENT = "p1"
BOOKS = [  # 즐겨찾기가 맨 앞(favoritesFirst), 그다음 홈 순서 — 사무소 즐겨찾기 넷과 같은 세계
    {"id": "p1", "t": "은빛 궁전의 밤", "k": "palace", "d": "오늘 9:41", "fav": True, "arch": False},
    {"id": "p2", "t": "왕립 감찰원 기록", "k": "archive", "d": "어제 23:12", "fav": True, "arch": False},
    {"id": "p3", "t": "동쪽 회랑의 편지", "k": "letters", "d": "12월 14일", "fav": True, "arch": False},
    {"id": "p4", "t": "실버리움 연구 노트", "k": "lab", "d": "11월 30일", "fav": True, "arch": False},
    {"id": "p5", "t": "회색 탑의 겨울", "k": "silver", "d": "11월 21일", "fav": False, "arch": False},
    {"id": "p6", "t": "유리 정원 초고", "k": "cabinet", "d": "10월 2일", "fav": False, "arch": True},
]
CW, CH_ = 80, 106


def cover(kind, w, h):
    return f'<span class="va-1-cv">{art(kind, w, h)}</span>'


def book(b, w=CW, h=CH_, writing=False):
    st = f'<span class="va-1-st">{ic("va-1-starf", 10, 1.2)}</span>' if b["fav"] else ""
    wr = '<span class="va-1-dot" style="display:inline-block;margin-left:4px;vertical-align:-1px"></span>' if writing else ""
    return (f'<div class="va-1-bk" data-id="{b["id"]}" style="width:{w + 2}px">{cover(b["k"], w, h)}'
            f'<span class="va-1-cp"><span class="va-1-tl">{st}{b["t"]}{wr}</span><i>{b["d"]}</i>'
            f'<span class="va-1-mo" data-mo aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></span></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def lib_hero(pillar=False):
    cvw = 96 if pillar else 68
    q = ('<div class="va-1-q"><div><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>')
    return (f'<div class="va-1-hero va-1-tap" data-hero><div class="va-1-r1">{cover("palace", cvw, int(cvw * 4 / 3))}'
            '<div class="va-1-inf"><span class="va-1-lb">이어 쓰기</span><span class="va-1-t">은빛 궁전의 밤</span>'
            '<span class="va-1-ch"><span class="va-1-dot"></span>2장 · 연회 다음 날</span>'
            '<span class="va-1-me">오늘 9:41 · 원고 3장 · 위키 12</span></div></div>'
            + q + pill("이어 쓰기", "pr", icon="quill", cls="wd") + "</div>")


def lib_head(tab=0, active=5, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="va-1-hd">{band(t)}<span class="va-1-ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div>'


def lib_top():
    return top("서재", small="CIVILIGHT", lead="menu", right=("va-1-fopen",))


def lib_counts(a=5, r=1):
    return f'<div class="va-1-cnt">진행 중 {num(a)}보관 {num(r)}</div>'


def library_body(tab=0, extra=""):
    return ('<div class="v4-v v4-s">' + lib_top() + '<div class="va-1-lsc">' + lib_counts()
            + lib_hero() + lib_head(tab) + f'<div class="va-1-shelf">{shelf_books(tab)}</div></div>'
            + pill("새 프로젝트", "pr", icon="plus", cls="va-1-fab") + extra + "</div>")


def lib_menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(row("즐겨찾기 해제" if fav else "즐겨찾기에 추가", icon=("va-1-starf" if fav else "va-1-staro"), attrs='data-act="fav"'))
    rows.append(row("이름 · 소개 수정", icon="va-1-edit", attrs='data-act="ren"'))
    rows.append(row("파일로 내보내기", icon="va-1-export", attrs='data-act="exp"'))
    if not archived:
        rows.append(row("보관", icon="va-1-arch", attrs='data-act="arc"'))
    else:
        rows.append(row("되돌리기", icon="va-1-unarch", attrs='data-act="res"'))
        rows.append(row("삭제", icon="va-1-del", cls="dg", attrs='data-act="del"'))
    return "".join(rows)


def lib_live():
    extra = menu_panel("", cls="va-1-lmn") + toast("「회색 탑의 겨울」을 보관했어요", action="되돌리기", cls="va-1-lts")
    return fig(library_body(0, extra), cls="va-1-live va-1-l",
               label="① 서재 — 남흑 (눌러 보기)",
               sub="⋮ 또는 표지를 길게 누르면 판 메뉴(내려오며 150ms). 「보관」 → 책이 빠지고 괘선 사이 알림 + 「되돌리기」(괘선이 가운데에서 그어짐 — 새 효과). 「보관 1 ›」 → 같은 자리에 보관 책장, 「진행 중」 붓질 띠는 바뀔 때 다시 그어진다. "
                   "책장은 이어 쓰기 작품을 빼고 즐겨찾기가 앞(가로로 넘침 — 앱 LazyRow). 수 「5 · 1」 = 금 가는 세리프 26px.",
               tag="(새 효과) 괘선 · 붓질 띠 그어짐")


def lib_drawer():
    return fig(library_body(0, dim() + main_panel("서재")), cls="va-1-l",
               label="② 서재 패널 — 지금 = 남청 판 + 세로 띠",
               sub="남흑 판(폭 240px = 304dp) + 오른쪽 1px 테 · 세리프 「Civilight」 + 가는 선 · 산세리프 행 46px. 지금 있는 곳(서재)만 남청 판 + 왼쪽 세로 띠 3px(앱 보라 막대 자리). "
                   "순서 · 글 · 끝 숫자 · 구분선 · 아래로 내린 두 줄은 앱 그대로. 패널은 왼쪽에서 260ms 미끄러져 들어옴(3·4판 모듈에서 옮김, 재확인 안 함).")


def lib_sheet():
    sheet = ('<div class="v4-pn v4-sheet va-1-sh va-1-in"><span class="hdl"></span>' + band("새 프로젝트")
             + '<div class="va-1-fl"><div class="v4-in on"><span class="lb">제목</span>은빛<span class="cur"></span></div>'
             + '<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + "</div></div>")
    return fig(library_body(0, dim() + sheet), cls="va-1-l",
               label="③ 「새 프로젝트」 시트 — 입력 중",
               sub="떠 있는 아이보리 「새 프로젝트」(44px = 56dp)를 누르면. 제목 칸에 「은빛」 입력 중(금 테 · 라벨 금 9px), 둘째 칸은 비어 라벨이 칸 안 회색. 붓질 띠는 시트가 오른 뒤 그어진다(새 효과). "
                   "만들기는 늘 켜짐(앱 그대로 — 제목이 비어도 만들 수 있음).",
               tag="(새 효과) 붓질 띠 그어짐")


def lib_delete():
    d = ('<div class="v4-pn v4-dlg va-1-dlg va-1-in">' + band("「유리 정원 초고」를 삭제할까요?", sm=True)
         + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n'
           '남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
         + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + "</div></div>")
    return fig(library_body(1, dim() + d), cls="va-1-l",
               label="④ 보관 책 「삭제」 → 영구 삭제 확인 창",
               sub="보관 책장 ⋮ › 삭제. 남흑 판 + 1px 테 + 그림자 · 붓질 띠 제목 15px(두 줄이면 줄마다 띠). 단추는 앱 자리 그대로 오른쪽 아래 「취소」 · 「영구 삭제」 — 위험 단추는 먹 알약 + 붉은 글 #F2B8B5(칠하지 않음). "
                   "창은 200ms 0.96 → 1배 + 페이드, 띠는 140ms 뒤 그어짐(새 효과).",
               tag="(새 효과) 붓질 띠 그어짐")


def lib_light():
    mn = menu_panel(lib_menu_rows(fav=True), cls="va-1-in", style="left:13px;top:356px")
    return fig(library_body(0, mn), dark=False, cls="va-1-l",
               label="⑤ 밝게 — 메뉴 열린 모습",
               sub="바탕 아이보리 종이 #F4F1EA + 먹 글. 아이보리 주 단추는 바탕과 같아져 먹 알약 + 아이보리 글로 뒤집는다. 붓질 띠 · 금 숫자는 앱 밝은 토큰(#8FB2F2 → #ECEEF7 · #76685A). "
                   "판 메뉴 = 흰 판 #fcfcfc + 1px 테 + 옅은 그림자. 게임에는 밝은 판이 없다.")


def lib_empty():
    acts = '<div class="v4-acts">' + pill("새 프로젝트", "pr", cls="wd") + pill("예시 세계 만들기", cls="wd") + "</div>"
    body = ('<div class="v4-v v4-s">' + lib_top()
            + '<div class="va-1-first">' + empty(
                "book", "첫 세계를 만들어 보세요",
                "프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>"
                "처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.", acts)
            + "</div></div>")
    return fig(body, cls="va-1-l", label="⑥ 빈 서재 — 첫 실행",
               sub="가는 선 아이콘 30px + 명조 한 줄 16px + 다음 안내 11px(신문 「소식 없음」 — 게임의 유일한 실례). 글 · 두 단추는 앱 그대로, 떠 있는 「새 프로젝트」는 앱처럼 없다. "
                   "아이콘 하나는 앱에 없던 것.")


def lib_wide():
    order = [b for b in BOOKS if not b["arch"]]   # 펼친 격자는 이어 쓰기 작품도 함께(Library.kt 364)
    grid = "".join(book(b, 85, 113, writing=(b["id"] == RECENT)) for b in order)
    pil = ('<div class="va-1-pil">' + top("서재", small="CIVILIGHT", lead="menu") + lib_counts() + lib_hero(pillar=True) + "</div>")
    rc = ('<div class="va-1-rc2"><div class="va-1-tools"><span class="v4-x" style="color:var(--v4-t2)">' + ic("va-1-fopen", 18, 1.5) + "</span></div>"
          + lib_head(0) + f'<div class="va-1-grid">{grid}</div>'
          + pill("새 프로젝트", "pr", icon="plus", cls="va-1-fab", attrs='style="right:16px;bottom:16px"') + "</div>")
    body = '<div class="v4-v v4-s">' + pil + rc + "</div>"
    return wfig(body, cls="va-1-l", label="⑦ 펼친 화면(폴드8 안쪽) — 왼쪽 기둥 + 오른쪽 격자",
                sub="앱 그대로 왼쪽 기둥(300dp — ≡ · 2단 머리 · 수 · 이어 쓰기가 높이를 다 씀) + 오른쪽(파일 열기 · 「진행 중」 붓질 띠 머리 · 112dp 격자 3열). 격자에는 이어 쓰는 작품도 들어가 「쓰는 중」 점이 보인다. "
                    "구분은 1px 선 하나(판을 겹치지 않음).")


LIB_ART = {b["k"]: art(b["k"], CW, CH_) for b in BOOKS}
LIB_IC = {k: ic(k, 17, 1.5) for k in ("va-1-staro", "va-1-starf", "va-1-edit", "va-1-export", "va-1-arch", "va-1-unarch", "va-1-del")}
LIB_IC["more"] = ic("v4_more", 16, 1.6)
LIB_IC["chev"] = ic("chevr", 13, 1.6)
LIB_IC["sm"] = ic("va-1-starf", 10, 1.2)

LIB_JS = ("<script>(()=>{\nconst ART=" + json.dumps(LIB_ART, ensure_ascii=False) + ",IC=" + json.dumps(LIB_IC, ensure_ascii=False)
          + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
const replay=el=>{el.classList.remove('va-1-in');void el.offsetWidth;el.classList.add('va-1-in');};
document.querySelectorAll('.pf.va-1-l.va-1-live .ph').forEach(ph=>{
  const S=ph.querySelector('.v4-s'), sh=ph.querySelector('.va-1-shelf'), hd=ph.querySelector('.va-1-hd'),
        mn=ph.querySelector('.va-1-lmn'), ts=ph.querySelector('.va-1-lts'), cnt=ph.querySelector('.va-1-cnt'), hero=ph.querySelector('[data-hero]');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null;
  const li=(act,label,icon,cls='')=>`<div class="v4-row ${cls}" data-act="${act}"><span class="ico">${IC[icon]}</span><span class="tx">${label}</span></div>`;
  const bk=b=>`<div class="va-1-bk" data-id="${b.id}" style="width:82px"><span class="va-1-cv">${ART[b.k]}</span><span class="va-1-cp"><span class="va-1-tl">${b.fav?`<span class="va-1-st">${IC.sm}</span>`:''}${b.t}</span><i>${b.d}</i><span class="va-1-mo" data-mo aria-label="메뉴">${IC.more}</span></span></div>`;
  const render=(redraw)=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    cnt.innerHTML=`진행 중 <span class="v4-num">${act.length}</span>보관 <span class="v4-num">${arc.length}</span>`;
    hd.innerHTML=`<div class="v4-h"><span class="v4-band">${tab?'보관':'진행 중'}</span></div><span class="va-1-ac" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;
    if(redraw) replay(hd);
    sh.innerHTML=list.length?list.map(bk).join(''):(tab
      ?'<div class="va-1-lempty"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요.</span></div>'
      :'<div class="va-1-lempty"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</span></div>');
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.v4-pill');p.style.display=act?'':'none';ts.classList.add('on');replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'va-1-starf':'va-1-staro'))+li('ren','이름 · 소개 수정','va-1-edit')+li('exp','파일로 내보내기','va-1-export')
      +(b.arch?li('res','되돌리기','va-1-unarch')+li('del','삭제','va-1-del','dg'):li('arc','보관','va-1-arch'));
    mn.classList.add('on'); replay(mn);
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k, left=(r.left-s.left)/k;
    if(top+h>612) top=(r.top-s.top)/k-h;
    mn.style.top=Math.max(78,top)+'px'; mn.style.left=Math.max(8,Math.min(left,300-184))+'px';
  };
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.va-1-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.va-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.va-1-lts .v4-pill');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.va-1-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){tab=1-tab;render(true);return;}
  });
  render();
});
})();</script>""")

LIB_REF = [
    ("바탕", "남흑 · 밝게는 아이보리 종이", "설정 밤하늘 · 확인 창 판 · 의뢰 상세 판 · 캐릭터 · 편지 책상 — 5", "먹 바탕 #111111(정해 주실 것)"),
    ("위 막대", "≡ + 가는 세로 선 + 2단 머리 「CIVILIGHT / 서재」 + 파일 열기", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "≡ · 글자표 · 파일 열기, 위 줄 고정(Library.kt 277–284)"),
    ("진행 중 · 보관 수", "큰 가는 세리프 숫자(금 26px)", "메뉴 평판 · 조사 3/3 · 일정 · 부동산 · 캐릭터 · 기억 금고 · 단계 카드 — 7", "「진행 중 N · 보관 M」(LibraryShelf.kt 102–112)"),
    ("이어 쓰기", "짙은 반투명 판 + 1px 테 · 인용 왼쪽 가는 선 · 아이보리 알약", "설정 행 · 대화 선택지 · 의뢰 상세 판 — 3 / 알약 5", "표지 · 라벨 · 제목 · 장 줄 · 메타 · 인용 · 단추"),
    ("구역 머리", "「진행 중」 · 「보관」 남청 붓질 띠(바꿀 때 다시 그어짐)", "확인 창 · 도움말 창 · 위험 레이더 · 모티브 소제목 · 의뢰 상세 — 5", "「진행 중」 + 「보관 N ›」 자리 바꾸기(Library.kt 211–215)"),
    ("메뉴", "판 + 1px 테 + 산세리프 행 46px, 삭제만 붉은 글", "설정 행 · 확인 창 판 — 3+", "드롭다운 네 줄(Library.kt 446–480)"),
    ("서재 패널", "남흑 판 · 세리프 이름 + 가는 선 · 지금 = 남청 판 + 세로 띠", "의뢰 목록 · 캐릭터 레일 · 일정 · 상점 탭 — 4", "일곱 자리 · 구분선 · 아래 두 줄(ProjectPanel.kt)"),
    ("시트 · 확인 창", "붓질 띠 제목 · 금 테 고른 칸 · 먹 / 아이보리 / 붉은 글 알약", "붓질 띠 — 5 · 금 테 — 5+ · 알약 — 5", "글 · 단추 자리(Library.kt 395–403 · 485–523, Common.kt 73–98)"),
    ("알림", "괘선 사이 알림 + 「되돌리기」 먹 알약", "토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "스낵바 「…를 보관했어요 · 되돌리기」"),
    ("빈 서재", "가는 선 아이콘 + 명조 한 줄 + 안내 + 두 단추", "신문 「소식 없음」 — 1(유일한 실례)", "FirstRun 글 · 두 단추(Library.kt 418–438)"),
    ("펼친 화면", "기둥 + 격자, 구분 1px 선", "—", "기둥 300dp · 격자 Adaptive 112dp(Library.kt 129–130, 357)"),
    ("상태 표식", "즐겨찾기 별 · 「쓰는 중」 점은 앱 금 그대로", "—", "mark 별 · WritingOrb"),
]

LIB_SPEC = [
    ("위 막대", "50px(64dp) · ≡ 38px · 세로 선 1px · 작은 줄 세리프 9px 자간 .06em · 제목 세리프 15px", "—", "—"),
    ("수", "금 #C2AE98 가는 세리프(굵기 200) 26px · 라벨 10px", "밝게 #76685A", "—"),
    ("붓질 띠", "글 뒤 72% 높이 · 왼쪽 #3A4A8C → #283152 → 투명 · 오른쪽 22px 여유", "밝게 #8FB2F2 → #ECEEF7", "탭 바꿈 · 시트 · 확인 창이 뜰 때 0 → 100% 폭 420ms (0.2, 0, 0, 1)"),
    ("책 한 칸", "표지 80×106 + 1px 테 · 제목 11px 두 줄 · 날짜 9px · ⋮ 38px", "눌림 = 메뉴 450ms 길게", "—"),
    ("판 메뉴", "폭 176px · 안쪽 4px · 행 46px · 그림자 0 14 30 .5", "삭제 = 붉은 글", "150ms 4px 내려오며 페이드"),
    ("떠 있는 단추", "아이보리 육각 알약 높이 44px(56dp) · 그림자 0 4 10 .45", "밝게 = 먹 알약", "—"),
    ("확인 창", "좌우 20px · 안쪽 18 · 16 · 12px · 제목 15px · 본문 11px 줄 1.6", "위험 = 먹 + #F2B8B5", "200ms 0.96 → 1배 + 페이드, 띠 140ms 뒤"),
]


# ═══════════════════════════ 개요 ═══════════════════════════
# (제목, 보조 글, 아이콘, 화살표) — Overview.kt CategoryList 순서 · categorySummary 형식
CATS = [
    ("원고", "장 3 · 블록 48", "pen", True),
    ("인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "1개 · 왕립 감찰원", "shield", True),
    ("장소", "2곳 · 동쪽 회랑, 식기장", "pin", True),
    ("용어", "1개 · 실버리움", "book", True),
    ("사건", "1개 · 은 식기 도난", "event", True),
    ("물건", "아직 없음", "va-1-gem", True),
    ("추리 보드", "노드 6 · 연결 4", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", None, False),
]
ARCH = ("보관한 문서", "2개 · 장 · 위키 문서", "va-1-box", True)
CHAPTERS = [("1장", " · 연회", False), ("2장", " · 연회 다음 날", True), ("3장", " · 동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]


def crow(title, sub, icon, chev=True, mono=None, two=False, chap=False):
    if mono:
        cell = f'<span class="va-1-mono{" ch" if chap else ""}">{mono}</span>'
    elif icon is None:
        cell = '<span class="ico"><span class="v4-slot"></span></span>'
    else:
        cell = f'<span class="ico">{ic(icon, 17, 1.5)}</span>'
    end = f'<span class="end">{ic("chevr", 15, 1.6)}</span>' if chev else ""
    return (f'<div class="v4-row va-1-cr va-1-tap">{cell}<span class="tx"><b>{title}</b>'
            f'<i{" class=two" if two else ""}>{sub}</i></span>{end}</div>')


def cats_html(cols=1, rows=None):
    rs = [crow(t, s, i, c) for t, s, i, c in (rows or CATS)]
    arch = crow(*ARCH)
    if cols == 2:
        return f'<div class="va-1-g2">{"".join(rs)}</div><div class="va-1-gap"></div><div class="va-1-g2">{arch}<span></span></div>'
    return "".join(rs) + '<div class="va-1-gap"></div>' + arch


def ov_top(lead="menu"):
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    return (f'<div class="v4-top">{ld}<span class="tt"><small>서재</small><b class="va-1-ovn">은빛 궁전의 밤</b></span>'
            f'<span class="va-1-save">{ic("check", 12, 1.8)}저장됨</span></div>')


def ov_header(wide_=False):
    w = 144 if wide_ else 86
    return ('<div class="va-1-ohd">'
            f'<div class="va-1-ocv">{art("palace", w, int(w * 9 / 16))}<span class="pen">{ic("pen", 10, 1.8)}</span></div>'
            '<div class="va-1-ott"><div class="t va-1-ovn">은빛 궁전의 밤</div>'
            '<div class="l va-1-ovi">연회 다음 날 아침, 은 식기 넷이 사라졌다.</div></div></div>')


def find_field(q=None, focus=False, ph="이 프로젝트 검색 · 이름 · 본문", cls=""):
    if q is not None:
        inner = f'<span class="q">{q}</span><span class="cur"></span><button type="button" class="v4-x" aria-label="지우기" style="background:none">{needle_x(15)}</button>'
    else:
        inner = f"<span>{ph}</span>"
    return f'<div class="va-1-find{" on" if focus else ""}{" " + cls if cls else ""}">{ic("search", 15, 1.5)}{inner}</div>'


def ov_cont(wide_=False):
    if wide_:
        return ('<div class="va-1-oct w"><div class="bd"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
                '<div class="va-1-q"><div><b>마거릿 인</b>아침에 열어 보니 식기장이 비어 있었어요. <b>리안</b>자물쇠는 처음부터 잠겨 있었습니다.</div></div></div>'
                + pill("이어 쓰기", "pr", icon="pen") + "</div>")
    return ('<div class="va-1-oct"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="va-1-q"><div><b>리안</b>자물쇠는 처음부터 잠겨 있었습니다.</div></div>'
            + pill("이어 쓰기", "pr", icon="pen", cls="wd") + "</div>")


def ov_fab(style=""):
    return pill("새 문서", "pr", icon="plus", cls="va-1-fab", attrs=f'style="{style}"' if style else "")


def ov_inner(extra="", live_name=False, body=None):
    b = body if body is not None else (ov_header() + find_field() + ov_cont() + cats_html())
    return ov_top() + f'<div class="va-1-osc">{b}</div>' + ov_fab() + extra


def ov_body(extra="", body=None):
    return '<div class="v4-v v4-s">' + ov_inner(extra, body=body) + "</div>"


def ov_main():
    return fig(ov_body(), cls="va-1-o", label="① 개요 — 첫 화면",
               sub="위 막대 2단 머리(「서재」 / 프로젝트 이름) + 오른쪽 「저장됨」 9.5px. 표지 16:9 + 1px 테 + 연필 표식(누르면 표지 고르기), 제목 세리프 20px · 소개 11.5px(둘 다 누르면 그 자리에서 고치기). "
                   "찾기 칸 42px(짙은 칸 + 1px 테) · 이어 쓰기 판(인용 한 줄 + 아이보리 알약) · 분류 줄 47px(60dp, 짙은 반투명 행 + 1px 테 + 산세리프) · 「분류 추가」 = 빈 칸 문법 · 떠 있는 「새 문서」. "
                   "사무소에서 열면 녹는 전환이 이 화면을 연다(①-사무소).")


HITS = [("실버리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", "실", False, False),
        ("은 식기 도난", "위키 · 사건 · …식기장 문틈에 실버리움 자국이 남아 있었다…", "은", True, False),
        ("2장 · 연회 다음 날", "원고 · …실버리움은 녹으면 틈으로 스며요…", "2", True, True),
        ("1장 · 연회", "원고 · …왕비가 실버리움 잔을 들어 올렸다…", "1", True, True)]


def ov_search():
    hits = "".join(crow(t, s, None, False, mono=m, two=two, chap=ch) for t, s, m, two, ch in HITS)
    body = ov_header() + find_field("실버", focus=True, cls="va-1-sf") + f'<div class="va-1-res">{hits}</div>'
    f = fig(ov_body(body=body), cls="va-1-o va-1-srch", label="② 찾기 — 결과 · 없음 · 검색 중 (아래 단추로 바꿔 보기)",
            sub="찾기 칸을 누르면 금 테(고른 칸) + 바늘 ✕ 지우기 38px. 글자를 멈추면 0.2초 뒤 찾고, 이어 쓰기 · 분류 목록 자리에 결과(앱 그대로). 줄 왼쪽 = 첫 글자 표식 26px 1px 테(장은 좁은 칸). "
                "결과 없음 = 가는 선 아이콘 + 명조 한 줄 + 안내(Overview.kt 328–331). 검색 중 = 「검색 중…」 한 줄(324, 장식 없음). 글쇠판은 그리지 않음.")
    return f.replace("</figcaption>", btns('<button type="button" data-q="hit" aria-pressed="true">「실버」 결과</button>',
                                           '<button type="button" data-q="none" aria-pressed="false">「유리등」 없음</button>',
                                           '<button type="button" data-q="load" aria-pressed="false">검색 중</button>') + "</figcaption>", 1)


KIND = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"),
        ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def _in(label, inner, data="", dd=False, ph0=True):
    d = f'<span class="va-1-dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return (f'<div class="v4-in" {data}><span class="lb">{label}</span><span class="grow{" ph0" if ph0 else ""}">{inner}</span>{d}</div>')


def ov_sheet():
    kinds = "".join(f'<button type="button" class="va-1-kd{" on" if k == "person" else ""}" data-k="{k}">{n}</button>' for k, n in KIND)
    km = ('<div class="v4-pn va-1-mn va-1-km va-1-hide">'
          + row("물건", icon="va-1-gem", end="", attrs='data-k="item"') + row("분류 추가", icon="plus", attrs='data-k="add"') + "</div>")
    name = ('<div class="v4-in on" data-f="name"><span class="lb" data-t="nl">이름</span><span class="cur"></span><span class="ph0" data-t="np">인물 이름</span></div>')
    sub = _in("한 줄 설명 (선택)", '<span data-t="sp">예: 견습 항해사</span>', data='data-f="sub"')
    aff = ('<div data-f="aff">' + _in('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True, ph0=False)
           + '<div class="va-1-help va-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ev = ('<div class="va-1-hide" data-f="ev"><div class="va-1-yr"><div class="v4-in"><span class="lb">시점 (선택)</span><span class="grow ph0">연도</span><span class="ph0">년</span></div>'
          '<span class="va-1-ck" data-ck><i></i>~경</span></div>'
          + _in("표시 텍스트 (선택)", "예: 제국력 312년 봄")
          + '<div class="va-1-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
          + _in("상위 사건 (선택)", "없음 (단독 사건)", dd=True, ph0=False) + "</div>")
    acts = '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr", cls="va-1-off", attrs="data-mk") + "</div>"
    sheet = (dim() + '<div class="v4-pn v4-sheet va-1-ns va-1-in"><span class="hdl"></span>' + band("새 문서")
             + f'<div class="va-1-kinds">{kinds}{km}</div>' + name + sub + aff + ev + acts + "</div>")
    return fig(ov_body(extra=sheet), cls="va-1-o va-1-nlive", label="③ 「새 문서」 시트 (종류를 눌러 보기) (흐름 변경)",
               sub="붓질 띠 「새 문서」. 종류 여덟 칸 = 1px 테 칩 38px 4 × 2(앱은 한 줄 긴 캡슐 — 칸 너비 48dp를 지키려고 두 줄), 고른 칸 = 금 테(대화 선택지 · 탭 지금 칸). "
                   "종류에 따라 칸이 바뀐다(앱 그대로): 장 = 「장 제목」만 · 국가 · 장소 · 용어 = 소속 없음 · 세력 = 「속한 국가」 + 안내 · 사건 = 시점 · 표시 텍스트 · 상위 사건. "
                   "「기타 ▾」 = 사용자 분류(물건) + 「분류 추가」. 이름이 비면 「만들기」 꺼짐(.38, 장은 켜짐). ~경 체크 = 금 칸.",
               tag="(새 효과) 붓질 띠 그어짐")


def ov_delete():
    rows = CATS[4:]
    body = '<div style="margin-top:-6px">' + cats_html(rows=rows) + "</div>"
    d = ('<div class="v4-pn v4-dlg va-1-dlg va-1-in">' + band("「물건」 분류를 삭제할까요?", sm=True)
         + '<p class="d">비어 있는 분류라 이름과 아이콘만 삭제돼요.</p>'
         + '<div class="v4-acts">' + pill("취소") + pill("삭제", "dg") + "</div></div>")
    return fig(ov_body(extra=dim() + d, body=body), cls="va-1-o", label="④ 분류 삭제 확인 창",
               sub="사용자 분류 「물건」을 길게 → 분류 편집 › 분류 삭제 → 이 창(Overview.kt 684–686). 남흑 판 + 붓질 띠 제목 + 본문 한 줄 · 오른쪽 아래 취소 · 삭제(먹 + 붉은 글). "
                   "문서가 있는 분류는 지울 수 없어 알림 「문서가 있는 분류는 삭제할 수 없어요」가 뜬다(괘선 알림).",
               tag="(새 효과) 붓질 띠 그어짐")


def project_panel(perm=False):
    items = [("va-1-dash", "개요", True, ""), ("pen", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("va-1-staro", "즐겨찾기", False, "2")]
    it = "".join(row(n, icon=i, end=tr, cls="v4-cur" if on else "") for i, n, on, tr in items)
    ch = "".join(f'<div class="va-1-pd va-1-tap"><span class="t"><em>{a}</em>{b}</span>{"<span class=va-1-dot></span>" if w else ""}</div>'
                 for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="va-1-pd va-1-tap"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="va-1-sq"><span aria-label="서재">{ic("book", 18, 1.5)}</span><span aria-label="프로젝트 설정">{ic("va-1-tune", 18, 1.5)}</span>'
          f'<span class="mk" aria-label="즐겨찾기 해제">{ic("va-1-starf", 18, 1.5)}</span></div>')
    cls = "v4-pn va-1-pp perm" if perm else "v4-pn v4-drw va-1-pp va-1-in"
    return (f'<div class="{cls}"><div class="nm">은빛 궁전의 밤</div><div class="ln"></div>'
            + sq + find_field(ph="이 프로젝트 검색") + it
            + f'<div class="va-1-ps"><div class="va-1-pl">장</div>{ch}<div class="va-1-pl">최근 위키 문서</div>{dc}</div>'
            + row("앱 설정", icon="va-1-tune", cls="foot") + "</div>")


def ov_panel():
    return fig(ov_body(extra=dim() + project_panel()), cls="va-1-o", label="⑤ ≡ → 프로젝트 패널",
               sub="남흑 판 + 오른쪽 1px 테 · 세리프 프로젝트 이름 17px + 짧은 가는 선 38px. 정사각 단추 셋 38px(서재 · 프로젝트 설정 · 즐겨찾기 — 켜진 별은 앱 금 표식) · 행 46px · 「이 프로젝트 검색」 · "
                   "개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 2 · 「장」(쓰는 중 점) · 「최근 위키 문서」(그 사이만 스크롤 — 줄 38px = 앱 48dp, 목록 하한 46px보다 낮음) · 아래 끝 「앱 설정」. 지금 「개요」 = 남청 판 + 세로 띠.")


def ov_light():
    rows = CATS[3:]
    body = '<div style="margin-top:-16px">' + cats_html(rows=rows) + "</div>"
    ts = toast("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", cls="va-1-in", style="bottom:72px")
    return fig(ov_body(extra=ts, body=body), dark=False, cls="va-1-o", label="⑥ 밝게 — 목록 끝 + 처음 열 때 알림",
               sub="목록을 끝까지 내린 모습: … 물건(사용자 분류) · 추리 보드 · 「분류 추가」(빈 칸 문법, 화살표 없음) · 한 칸 띄우고 「보관한 문서」. "
                   "사무소 「+」로 만든 프로젝트를 처음 열면 괘선 알림 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」(Overview.kt 181 — 괘선이 그어지며, 새 효과). 밝게 = 아이보리 종이 + 흰 행 + 먹 알약.",
               tag="(새 효과) 괘선 그어짐")


def ov_wide():
    content = ('<div class="va-1-wc">' + ov_top(lead=None)
               + '<div class="va-1-osc">' + ov_header(True) + find_field() + ov_cont(True) + cats_html(2) + "</div>"
               + ov_fab("right:16px;bottom:14px") + "</div>")
    body = '<div class="v4-v v4-s">' + project_panel(perm=True) + content + "</div>"
    return wfig(body, cls="va-1-o", label="⑦ 펼친 화면(폴드8 안쪽) — 패널 늘 보임 + 두 칸 격자",
                sub="앱 그대로 넓은 화면에서는 프로젝트 패널(280dp(3·4판 모듈에서 옮김, 재확인 안 함))이 늘 보이고 위 막대에 ≡가 없다. 표지 192dp · 이어 쓰기는 인용 두 줄 + 단추 오른쪽 · 분류 목록 두 칸 격자(「보관한 문서」는 반 칸).")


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
const replay=el=>{el.classList.remove('va-1-in');void el.offsetWidth;el.classList.add('va-1-in');};
document.querySelectorAll('.pf.va-1-nlive .ph').forEach(ph=>{
  const sh=ph.querySelector('.va-1-ns'), menu=sh.querySelector('.va-1-km'), more=sh.querySelector('.va-1-kd[data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.va-1-kd').forEach(p=>p.classList.toggle('on',p.dataset.k===k||(k==='item'&&p===more)));
    more.textContent=(k==='item'?'물건':'기타')+' ▾';
    {const it=menu.querySelector('[data-k=item]');let e=it.querySelector('.end');if(!e){e=document.createElement('span');e.className='end';it.appendChild(e);}e.textContent=k==='item'?'✓':'';}
    t('nl').textContent=c.nl;t('np').textContent=c.np;if(c.sp!==undefined)t('sp').textContent=c.sp;
    f('sub').classList.toggle('va-1-hide',!c.sub);f('aff').classList.toggle('va-1-hide',!c.aff);f('ev').classList.toggle('va-1-hide',!c.ev);
    f('fh').classList.toggle('va-1-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('va-1-off',!c.mk);sh.scrollTop=0;};
  sh.addEventListener('click',e=>{
    const ck=e.target.closest('[data-ck]'); if(ck){ck.classList.toggle('on');ck.querySelector('i').textContent=ck.classList.contains('on')?'✓':'';return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.add('va-1-hide');return;}
    const k=p.dataset.k;
    if(k==='more'){const on=menu.classList.toggle('va-1-hide');if(!on)replay(menu);return;}
    menu.classList.add('va-1-hide');
    if(k==='add')return;
    pick(k);
  });
});
document.querySelectorAll('.pf.va-1-srch').forEach(fg=>{
  const ph=fg.querySelector('.ph'), res=ph.querySelector('.va-1-res'), qx=ph.querySelector('.va-1-sf .q'), hit=res.innerHTML;
  const S={hit:['실버',hit],
    none:['유리등','<div class="va-1-noh">'+__EMPTY__+'</div>'],
    load:['실버리','<div class="va-1-loading">검색 중…</div>']};
  fg.querySelectorAll('[data-q]').forEach(b=>b.addEventListener('click',()=>{const s=S[b.dataset.q];qx.textContent=s[0];res.innerHTML=s[1];
    fg.querySelectorAll('[data-q]').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));}));
});
})();</script>"""
OV_JS = OV_JS.replace("__EMPTY__", json.dumps(empty("search", "「유리등」에 맞는 문서가 없어요",
                                                    "이름이나 본문의 다른 단어로 검색해 보세요. 보관한 문서는 검색하지 않아요."), ensure_ascii=False))

OV_REF = [
    ("위 막대", "≡ · 2단 머리(작은 줄 「서재」 / 프로젝트 이름) · 「저장됨」", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "≡ · 프로젝트 이름 · 저장 상태(Overview.kt 193–197, 펼친 화면은 ≡ 없음)"),
    ("표지", "16:9 그림 + 1px 회색 테 + 연필 표식(흰 테 사진 카드 아님)", "—(행 · 판의 1px 테와 같은 선)", "112dp(펼침 192dp), 누르면 표지 고르기"),
    ("제목 · 소개", "세리프 20px + 회색 11.5px", "—", "누르면 그 자리에서 고치기, 빈 소개 = 「한 줄 소개 쓰기」(362–371)"),
    ("찾기", "짙은 칸 + 1px 테 42px, 고른 칸 = 금 테 · 바늘 ✕ 지우기", "금 테 — 5+ · 바늘 ✕ — 3+", "「이 프로젝트 검색 · 이름 · 본문」 · 0.2초 뒤 · 검색 중… · 없음(248, 324–331)"),
    ("이어 쓰기", "짙은 반투명 판 · 인용 왼쪽 가는 선 · 아이보리 알약", "행 · 판 — 3 · 알약 — 5", "「이어 쓰기 · 장」 · 블록 1줄(펼침 2줄) · 단추(511–525)"),
    ("분류 목록", "짙은 반투명 행 + 1px 테 47px · 산세리프", "설정 행 · 대화 선택지 · 의뢰 상세 판 — 3", "원고 · 분류들 · 추리 보드 · 분류 추가 · 보관한 문서, 펼침 2칸(607–656)"),
    ("분류 추가", "빈 칸 문법(가는 선 사각 + 가운데 +)", "단서판 빈 칸 · 신문 기사 자리 · 파트너 편성 · 가상 실험 — 4", "화살표 없음 · 누르면 분류 추가 창(634–635)"),
    ("새 문서 시트", "붓질 띠 제목 · 1px 칩 4 × 2(고른 칸 금 테) · 짙은 입력칸 · 취소 | 만들기", "붓질 띠 — 5 · 아이콘 탭 줄 — 3 · 금 테 — 5+", "종류 · 종류별 칸 · 「기타 ▾」 · 만들기 꺼짐(core/ui NewDocSheet.kt)"),
    ("확인 창 · 알림", "붓질 띠 제목 · 붉은 글 먹 알약 / 괘선 사이 알림", "확인 창 — 5 · 괘선 알림 — 4", "글 · 단추 자리(684–686 · 181 · 299)"),
    ("패널", "남흑 판 · 세리프 이름 + 짧은 선 · 1px 정사각 단추 셋 · 행 46px, 지금 = 남청 판", "지금 항목 남청 — 4", "구성 · 순서(ProjectPanel.kt) · 폭 300dp(펼침 280dp 늘 보임)(3·4판 모듈에서 옮김, 재확인 안 함)"),
    ("상태 표식", "「쓰는 중」 점 · 켜진 별 = 앱 금 그대로", "—", "WritingOrb · mark 별"),
    ("움직임", "시트 · 확인 창 · 알림이 뜰 때만 붓질 띠 · 괘선 그어짐(새 효과)", "—", "녹는 전환(사무소 → 개요) · 패널 미끄러짐"),
]

OV_SPEC = [
    ("찾기 칸", "42px · 1px 테 .30 · 속 rgba(5,6,12,.38) · 글 11.5px · ✕ 38px", "고른 칸 금 테 · 커서 1×14px", "—"),
    ("분류 줄", "47px(60dp) · 1px 테 .16 · 속 rgba(5,6,12,.34) · 아이콘 17px · 제목 12px 500 · 보조 9.5px", "눌림 밝기 +8% · 끝 › 15px", "—"),
    ("이어 쓰기 판", "안쪽 9 · 10px · 라벨 10px · 인용 세리프 11px 왼쪽 1px 선 · 알약 38px 꽉 참", "—", "—"),
    ("종류 칩", "38px · 1px 테 · 4열 간격 6px · 글 11.5px", "고름 = 금 테 #C2AE98 + 흰 글 · 끔 .38", "칩 바꿈 즉시(앱 SegmentedButton과 같음)"),
    ("패널 행", "46px · 아이콘 17px · 글 12px · 장 · 최근 줄 38px · 작은 머리 세리프 9.5px", "지금 = 남청 판 #283152 + 세로 띠 3px #8FB2F2", "패널 260ms 왼쪽에서(3·4판 모듈에서 옮김, 재확인 안 함)"),
    ("결과 없음", "아이콘 30px · 명조 16px · 안내 11px 줄 1.6 · 위 34px", "—", "—"),
]


# ═══════════════════════════ 검토 ═══════════════════════════
def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과", "비고"))


HOME_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 서재 · ‹ › · 알약 38px(48dp) · 「+」 50px · 정리 줄 57px · 메뉴 46px", "앱과 같음"),
    ("사용성", "글 · 대비", "제목 19px · 소개 11px · 날짜 9.5px. 평면 남흑 위 날짜 #a9a9b3 7.5:1(측정). 빛 위 대비는 측정 못 함 — 그림으로 보아 글 자리는 빛 고리 아래 어두운 곳이고 글자 그림자도 있어 읽힘(눈 판단)", "모래시계 빛 바로 아래 글은 없음"),
    ("사용성", "흐름 · 손가락 자리", "위 아이콘 · 아래 ‹ 열기 › · 길게 = 정리 · 끝 칸 「+」 앱 그대로", "흐름 변경 없음"),
    ("사용성", "동작 줄이기", "붓질 띠 · 괘선 = 그리지 않고 즉시, 시트 · 알림 = 150ms 투명도만. 무대 · 녹는 전환은 앱 대체(150ms 교차 페이드)", "body.rm · prefers-reduced-motion"),
    ("난잡함", "장식 종류(한 화면)", "① 알약 · 빈 칸 · 고리 = 3 / 정리 2단 머리 · 행 · 괘선 알림 = 3", "본문 영역 장식 없음"),
    ("난잡함", "금 · 남청 · 보라", "금: 시트 고른 칸 1 / 남청: 시트 붓질 띠 1 · 펼침 지금 항목 1 · 요약 띠 1 / 보라: 0", "모래시계 빛 색은 앱 효과(프로젝트 표지 색)"),
]
LIB_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 파일 열기 · ⋮ · 「보관 1 ›」 38px · 메뉴 · 패널 행 46px · 떠 있는 단추 44px", "앱과 같음"),
    ("사용성", "글 · 대비", "본문 11–12px · 보조 9–9.5px · 제목 15–17px, 남흑 위 #eeeeee 약 15:1 · 보조 #8c8c94 약 5:1", "밝게 보조 글은 키트 #7a7a7a(3.8:1) → #6b6b6b(4.7:1, 측정)로 올림"),
    ("사용성", "흐름", "요소 · 순서 · 글 앱 그대로(위 막대 글자표 + 「서재」 큰 제목만 2단 머리로 합침)", "v4_library와 같음"),
    ("사용성", "위험 단추", "「영구 삭제」 오른쪽 아래 · 칠하지 않은 붉은 글", "앱 자리 그대로"),
    ("난잡함", "장식 종류", "2단 머리 · 숫자 · 붓질 띠 · 알약 = 4 (책장 · 이어 쓰기 판에는 없음)", "괘선은 알림이 뜰 때만"),
    ("난잡함", "금 · 남청 · 보라", "금: 숫자 2 + 별 3(앱 표식) · 쓰는 중 점 1 / 남청: 띠 1(패널을 열면 지금 항목 +1) / 보라: 0", "별 · 점은 앱 상태 표식"),
]
OV_REVIEW = [
    ("사용성", "누르는 크기", "≡ · ✕ · 정사각 단추 38px · 분류 줄 47px · 패널 행 46px · 종류 칩 38px · 알약 38px · 패널 장 · 최근 줄 38px", "장 · 최근 줄 38px = 앱 48dp. 패널 행을 46px로 지켜 「최근 위키 문서」는 스크롤해야 보임(앱도 그 사이만 스크롤)"),
    ("사용성", "글 · 대비", "분류 제목 12px · 보조 9.5px · 결과 두 줄 9.5px · 제목 20px", "보조 #8c8c94 남흑 위 약 5:1"),
    ("사용성", "흐름", "찾기 · 이어 쓰기 · 분류 · 새 문서 · 패널 · 확인 창 · 알림 순서 · 글 앱 그대로", "흐름 변경 없음"),
    ("사용성", "끔 · 오류", "만들기 꺼짐 .38 · 확인 창 붉은 글 · 지울 수 없는 분류 알림", "—"),
    ("난잡함", "장식 종류", "2단 머리 · 빈 칸 · 알약 = 3 (분류 줄은 행만, 장식 없음) / 시트 + 붓질 띠 · 금 테 칩", "본문 영역 장식 없음"),
    ("난잡함", "금 · 남청 · 보라", "금: 고른 칸 1(+ 고른 칩 1) / 남청: 띠 1 또는 패널 지금 1 / 보라: 0", "—"),
]


def notes(ref, spec, review, js, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>'
            + ref_table(ref, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))
            + '<h3 style="margin-top:18px">사양 — Compose로 옮길 값(폭 300px = 380dp, ×0.79)</h3>'
            + ref_table(spec, head=("부품", "크기 · 간격 · 글", "상태(눌림 · 고름 · 끔 · 포커스)", "움직임(ms · 이징)"))
            + '<h3 style="margin-top:18px">검토 — 사용성 · 난잡함</h3>' + review_table(review) + extra + js)


SECTIONS = [
    {"id": "va-home", "nav": "사무소", "title": "사무소 — 앱 무대 원본을 남흑으로, 그 위에 4판 얇은 층",
     "lede": "무대는 그림이 아니라 앱 효과 원본(실시간 유리 모래시계 · 넘기면 빛 색 · 끝 칸 빛 꺼짐 · 「열기」 녹아 덮음)을 남흑 바탕으로 띄웠다. "
             "그 위 얇은 층만 4판 부품: 아이보리 육각 알약 · 1px 고리 ‹ › · 빈 칸 「+」. 전체 화면 배치엔 막대 · 제목이 없어(앱 그대로) 2단 머리 · 붓질 띠는 시트 · 정리 · 「무대 안」 배치에만. "
             "구성 · 글 · 순서는 Home.kt · HomeArrange.kt 그대로.",
     "items": [home_live(), home_end(), rpl(home_sheet()), rpl(home_arrange()), home_empty(), home_light(), home_wide()],
     "notes": notes(HOME_REF, HOME_SPEC, HOME_REVIEW, HOME_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 무대 바탕을 먹(StageInk) 대신 남흑 #181924로(앱 효과의 바탕 색 한 값만 바꿈 — 빛 세기가 0.75배로 조금 낮아짐). '
                    '② 끝 칸 「+」를 둥근 흰 단추 대신 빈 칸 문법(가는 선 사각)으로. ③ 「무대 안」 배치 위 막대를 2단 머리로(작은 줄 「CIVILIGHT」는 앱에 없는 글).</p>')},
    {"id": "va-library", "nav": "서재", "title": "서재 — 남흑 · 붓질 띠 머리 · 금 숫자",
     "lede": "v4_library 견본의 구성 · 글 · 눌러 보기를 그대로 두고 변형 A의 움직임(시트 · 확인 창 · 알림 · 탭 바꿈 때 붓질 띠 · 괘선이 그어짐)과 펼친 화면 · 밝은 메뉴를 더했다. "
             "예시 세계는 사무소와 같다(진행 중 5 · 보관 1 · 즐겨찾기 4).",
     "items": [lib_live(), lib_drawer(), rpl(lib_sheet()), rpl(lib_delete()), lib_light(), lib_empty(), lib_wide()],
     "notes": notes(LIB_REF, LIB_SPEC, LIB_REVIEW, LIB_JS)},
    {"id": "va-overview", "nav": "개요", "title": "개요 — 짙은 행 목록 · 빈 칸 「분류 추가」 · 붓질 띠 시트",
     "lede": "프로젝트 첫 화면(개요) · 찾기(결과 · 없음 · 검색 중) · 「새 문서」 시트 · 분류 삭제 확인 창 · 프로젝트 패널 · 처음 열 때 알림. 무엇이 어디 있는지 · 순서 · 글은 Overview.kt · NewDocSheet.kt · ProjectPanel.kt 그대로, "
             "겉만 4판(짙은 반투명 행 · 1px 테 표지 · 빈 칸 · 금 테 고른 칸 · 남청 지금 항목). 3판의 회백 종이 띠 · 흰 테 사진 · 새긴 액자는 뺐다.",
     "items": [ov_main(), ov_search(), rpl(ov_sheet()), rpl(ov_delete()), ov_panel(), rpl(ov_light()), ov_wide()],
     "notes": notes(OV_REF, OV_SPEC, OV_REVIEW, OV_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 작은 줄 「서재」는 앱에 없는 글(앱은 프로젝트 이름만). ② 「새 문서」 종류 칸을 한 줄 긴 캡슐 대신 4 × 2 칩으로(흐름 변경 — 칸 너비 48dp를 지키려고). ③ 표지 · 분류 「+」를 흰 테 사진 · 둥근 단추 대신 1px 테 · 빈 칸 문법으로. <b>남은 것</b> · 「프로젝트를 열 수 없어요」 오류 화면 · 원고가 빌 때 「첫 장 쓰기」 · 분류 추가 · 편집 창은 그리지 않았다.</p>')},
]
