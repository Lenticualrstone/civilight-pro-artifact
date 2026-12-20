"""4판 변형 C 「의뢰 서류철」 — 화면 1: 사무소 · 서재 · 개요 (접두사 vc-1-).

이 변형의 성격(게임의 의뢰 · 일정 · 조사 목록에서 되풀이되는 「목록과 진행」 문법):
- 바탕 = 지금 앱의 먹(#111111, .v4g-ink) · 판 #1a1a1a · 행 rgba(255,255,255,.04) + 1px rgba(255,255,255,.12).
  밝게 = 앱 바탕 #F9F9F9 · 행 #FFFFFF + 1px rgba(0,0,0,.12) · 3단 글 #6b6b6b.
- 목록 = 짙은 반투명 행. 지금 항목 = 앞 ▶(6px 남청 #8FB2F2 / #3A4A8C) + 왼쪽 3dp 남청 세로 띠 + 남청 면(#283152 / #ECEEF7).
  지금 항목은 앱에 「지금」이 있는 자리만: 패널의 지금 화면 · 펼친 사무소의 지금 프로젝트 · 서재의 이어 쓰기(마지막으로 연 프로젝트).
- 개수 · 진행 = 큰 가는 세리프 숫자(앱에 있는 수만). 머리 셈(한 화면 한 무리)은 금 26px, 줄 안 수는 흰 20px — 금 자리를 줄이려고(이 모듈에서 정한 값).
- 요약 · 다음 할 일 = ◆ 글머리(앱에 있는 글만): 개요 「이어 쓰기 · 장」 · 펼친 사무소 「최근에 쓴 곳」.
- 분류 칩 = 아이콘 탭 줄(앱 아이콘 + 짧은 글, 지금 = 1px 고리 + 글 진하게) — 앱처럼 한 줄(흐름 그대로).
- 붓질 띠는 확인 창 제목 한 곳만. 시트 제목은 띠 없이 2단 머리(위 줄 = 상위 화면 이름 · 프로젝트 이름).
- 앱 상태 색 그대로: 체크 = 앱 보라 #C4B8F4 / #4B3AA6, 즐겨찾기 별 · 쓰는 중 점 · 인용 금 선 · 패널 짧은 금 선 = 앱 금.
  입력칸 포커스 테 = 앱 primary(#eeeeee / #202020 — 흑백 테마의 주색).
- 움직임 토큰(변형 C 공통 값): vc.rows 200ms (0.05, 0.7, 0.1, 1) 간격 30ms(최대 6) · vc.indicator 300ms 같은 곡선 ·
  vc.sheet 450/300 · vc.dialog 300/150 · vc.menu 150 · vc.rule 300 (0.2, 0, 0, 1) · vc.count 200ms(새 효과, 값이 바뀌는 순간만) ·
  동작 줄이기 = 즉시 또는 투명도 150. 이 모듈이 더 정한 값: 패널(서랍) 300ms 강조 감속(토큰 표에 없음).

사무소 무대는 앱 효과 원본(탐정 모션 묶음 dm — 유리 모래시계 · 녹아 덮는 「열기」)을 앱 먹 바탕 그대로 띄운다.
화면 구성 · 글 · 누르는 순서는 3판 모듈(v3_home · v3_library · v3_overview)과 4판 견본(v4_library)에서 가져오고 앱 코드로 다시 확인했다.

앱 코드 대조(읽기 전용) — feature/home/impl:
- Home.kt 610–660 HomeBottom(빈 홈 글 · ‹ 열기 › · 끝 칸 「새 프로젝트」) · 662–676 StageTexts · 681–700 PageDots(8칸 넘으면 「2 / 9」)
  · 752–830 HomeWide(요약 판 · 「최근에 쓴 곳」 = 최근 고친 장 셋 · 「프로젝트 바로 가기」 지금 = 굵게) · 842–856 projectAmount(원고 N장 · 위키 N)
- HomeArrange.kt 142–143(「사무소에서 뺐어요」 · 되돌리기) · 156–159(제목 · 부제 「즐겨찾기 N개」 · 닫기 · 완료) · 172 안내 · 199 끝 칸 · 344–346 메뉴
- LibraryShelf.kt 102–112(「서재」 + 「진행 중 N · 보관 M」) · 121–135 구역 머리 · 253–330 ContinueHero · 375–395 LastLine(왼쪽 2dp 금 선)
- Library.kt 189–200(보관 · 되돌리기 알림) · 211–215(진행 중 ↔ 보관) · 319(폰 책장은 이어 쓰기 작품을 뺌) · 385–405(이름 · 소개 수정 · 영구 삭제) · 418–438 FirstRun · 458–472 메뉴 · 485–530 새 프로젝트 시트
- Overview.kt 179–183(「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」 + 「즐겨찾기」) · 193–197 위 막대 · 248 찾기 · 324–331 검색 중 · 없음
  · 361–371 「한 줄 소개 쓰기」 · 511–525 이어 쓰기(비면 「원고가 비어 있어요」 · 「첫 장 쓰기」) · 602–660 분류 목록 · 683–686 분류 삭제
- Common.kt 73–98 ConfirmDialog · 135–147 categorySummary(「4명 · 이름, 이름…」) · core/ui NewDocSheet.kt 342–410 KindCapsule(한 줄 · 고른 칸 = 테)
- app ProjectPanel.kt 101–105 · 169–200 · 206–249 · 281 PanelItem(패널 순서 · 「진행 중 N」 · 짧은 금 선) · core/designsystem Components.kt 100–112(분류 아이콘)
"""
import json

from base import ic, phone, wide, IC
from v4_kit import (art, top, band, pill, toast, needle_x, ref_table)
import dm

PREFIX = "vc-1-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUES = [_H._hue_of(c) for c in ("#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6")]   # home.js 빛 색 순서

INK = "#111111"   # 앱 먹(background) = 무대 StageInk.ground

for _k, _v in {
    "vc-1-l": '<path d="M15 6l-6 6 6 6"/>',
    "vc-1-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vc-1-dn": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vc-1-grip": '<circle cx="9" cy="7" r="1.2"/><circle cx="15" cy="7" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="17" r="1.2"/><circle cx="15" cy="17" r="1.2"/>',
    "vc-1-staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vc-1-starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vc-1-edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vc-1-export": '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>',
    "vc-1-arch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>',
    "vc-1-unarch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>',
    "vc-1-del": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>',
    "vc-1-books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
    "vc-1-qr": '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>',
    "vc-1-box": '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>',
    "vc-1-dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>',
    "vc-1-tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vc-1-gem": '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>',
    "vc-1-fopen": '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>',
    "vc-1-dots": '<circle cx="5.5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="18.5" cy="12" r="1.3"/>',
}.items():
    IC.setdefault(_k, _v)

# ═══════════════════════════ CSS ═══════════════════════════
CSS = r"""
/* ═════ 변형 C · 화면 1 (vc-1-) ═════ 바탕 = 먹, 행 = 짙은 반투명 + 1px 테 */
.pf.vc-1 .v4-v{--v4-pn:#1a1a1a;--v4-solid:#111111;--v4-row:rgba(255,255,255,.04);--v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(255,255,255,.26);
  --v4-in:#161616;--v4-cur:#283152;--v4-curbar:#8FB2F2;--vc-acc:#C4B8F4;--vc-mk:#A08F7C;--vc-prim:#eeeeee}
.pf.vc-1 .ph.lt{background:#F9F9F9!important}
.pf.vc-1 .ph.lt .v4-v{--v4-pn:#fcfcfc;--v4-solid:#F9F9F9;--v4-row:#FFFFFF;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.26);
  --v4-in:#FFFFFF;--v4-t3:#6b6b6b;--v4-cur:#ECEEF7;--v4-curbar:#3A4A8C;--vc-acc:#4B3AA6;--vc-prim:#202020}
.vc-1-hide{display:none!important}
/* 눌림 · 포커스 · 끔 */
.pf.vc-1 .v4-pill:active>span{filter:brightness(.9)}
.pf.vc-1 .vc-1-tap:active,.pf.vc-1 .vc-1-r[data-act]:active{background:rgba(238,238,238,.08)}
.pf.vc-1 .ph.lt .vc-1-tap:active,.pf.vc-1 .ph.lt .vc-1-r[data-act]:active{background:rgba(32,32,32,.06)}
.pf.vc-1 button:focus-visible,.pf.vc-1 [tabindex]:focus-visible{outline:2px solid var(--v4-t1,#eee);outline-offset:2px}
.pf.vc-1 .vc-1-off{opacity:.38;pointer-events:none}

/* ── 행(목록 한 줄) — 46px 이상. 지금 = ▶ + 남청 세로 띠 + 남청 면 ── */
.vc-1-r{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 8px 4px 18px;background:var(--v4-row);
  border:1px solid var(--v4-ln);box-sizing:border-box;font-size:11.5px;color:var(--v4-t1);line-height:1.35}
.vc-1-r+.vc-1-r{margin-top:4px}
.vc-1-r .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vc-1-r .tx{flex:1;min-width:0}
.vc-1-r .tx b{display:block;font-weight:500;font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-1-r .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-1-r .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vc-1-r .end{flex:none;font-size:9.5px;color:var(--v4-t2)}
.vc-1-r .chv{flex:none;color:var(--v4-t2);display:grid;place-items:center;width:16px}
.vc-1-r.dg,.vc-1-r.dg .ico{color:var(--v4-danger)}
.vc-1-r.off{opacity:.38;pointer-events:none}
.vc-1-r.on,.vc-1-cur{background:var(--v4-cur)!important;border-color:transparent!important;box-shadow:inset 3px 0 0 var(--v4-curbar)}
.vc-1-r.on .ico{color:var(--v4-t1)}
.vc-1-r.on::before,.vc-1-tri{content:"";position:absolute;left:8px;top:50%;margin-top:-4px;width:0;height:0;border-style:solid;border-width:4px 0 4px 6px;border-color:transparent transparent transparent var(--v4-curbar)}
.vc-1-flat .vc-1-r{background:none;border-color:transparent;margin-top:0}
.vc-1-flat .vc-1-r+.vc-1-r{margin-top:0}

/* ── 큰 가는 세리프 숫자 — 머리 셈 = 금 26px, 줄 안 수 = 흰 20px. 숫자가 바뀌면 위아래로 미끄러짐(vc.count, 새 효과) ── */
.vc-1-n{position:relative;display:inline-block;overflow:hidden;vertical-align:-2px;font:200 26px/1.08 var(--fd);color:var(--v4-gold);
  letter-spacing:.01em;font-variant-numeric:lining-nums tabular-nums}
.vc-1-n>span{display:inline-block}
.vc-1-n.w{font-size:20px;color:var(--v4-t1)}
.vc-1-n.s{font-size:17px}
.vc-1-n>.o{position:absolute;left:0;top:0}
@keyframes vc-1-nin-u{from{transform:translateY(100%)}to{transform:none}}
@keyframes vc-1-nout-u{from{transform:none}to{transform:translateY(-100%)}}
@keyframes vc-1-nin-d{from{transform:translateY(-100%)}to{transform:none}}
@keyframes vc-1-nout-d{from{transform:none}to{transform:translateY(100%)}}
.vc-1-n.up>.v{animation:vc-1-nin-u .2s cubic-bezier(.05,.7,.1,1) both}.vc-1-n.up>.o{animation:vc-1-nout-u .2s cubic-bezier(.05,.7,.1,1) both}
.vc-1-n.dn>.v{animation:vc-1-nin-d .2s cubic-bezier(.05,.7,.1,1) both}.vc-1-n.dn>.o{animation:vc-1-nout-d .2s cubic-bezier(.05,.7,.1,1) both}
.vc-1-tally{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2);white-space:nowrap}
.vc-1-tally .vc-1-n{margin-right:10px}
.vc-1-tally .u{margin:0 10px 0 -8px;color:var(--v4-t3);font-size:9.5px}
/* 줄 끝 셈 칸 — 수 + 작은 세는 말(앱 글을 나눠 놓음) */
.vc-1-rn{flex:none;display:flex;align-items:baseline;gap:2px;min-width:26px;justify-content:flex-end}
.vc-1-rn small{font-size:9.5px;color:var(--v4-t3)}

/* ── ◆ 글머리 — 요약 · 다음 할 일(앱 글만) ── */
.vc-1-dia{position:relative;padding-left:14px}
.vc-1-dia::before{content:"";position:absolute;left:2px;top:50%;width:5px;height:5px;margin-top:-3px;background:var(--v4-t2);transform:rotate(45deg)}

/* ── 아이콘 탭 줄(분류 칩) — 앱처럼 한 줄 · 칸 고르게. 지금 = 아이콘 둘레 1px 고리 + 글 진하게 ── */
.vc-1-tabs{display:flex;gap:2px;margin-top:12px;position:relative}
.vc-1-tab{flex:1 1 0;min-width:0;height:46px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;
  background:none!important;border:0;color:var(--v4-t2)!important;cursor:pointer;padding:0!important;font:400 10px/1.2 var(--fs)!important}
.vc-1-tab.x{flex-grow:1.4}
.vc-1-tab .ring{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px transparent;transition:box-shadow .15s}
.vc-1-tab .lb{white-space:nowrap}
.vc-1-tab.on{color:var(--v4-t1)!important}
.vc-1-tab.on .ring{box-shadow:inset 0 0 0 1px var(--v4-t1)}
.vc-1-tab.on .lb{font-weight:700}

/* ── 움직임 — vc.rows · vc.sheet · vc.dialog · vc.menu · vc.rule · 패널 ── */
@keyframes vc-1-row{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:none}}
@keyframes vc-1-fade{from{opacity:0}to{opacity:1}}
@keyframes vc-1-up{from{transform:translateY(100%)}to{transform:none}}
@keyframes vc-1-down{from{transform:none}to{transform:translateY(100%)}}
@keyframes vc-1-pop{from{opacity:0;transform:translateY(-50%) scale(.96)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vc-1-popout{from{opacity:1}to{opacity:0}}
@keyframes vc-1-drop{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
@keyframes vc-1-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes vc-1-rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@keyframes vc-1-drw{from{transform:translateX(-100%)}to{transform:none}}
.vc-1-go>*{animation:vc-1-row .2s cubic-bezier(.05,.7,.1,1) both}
.vc-1-go>*:nth-child(2){animation-delay:30ms}.vc-1-go>*:nth-child(3){animation-delay:60ms}.vc-1-go>*:nth-child(4){animation-delay:90ms}
.vc-1-go>*:nth-child(5){animation-delay:120ms}.vc-1-go>*:nth-child(n+6){animation-delay:150ms}
.vc-1-in.v4-sheet{animation:vc-1-up .45s cubic-bezier(.05,.7,.1,1) both}
.vc-1-out.v4-sheet{animation:vc-1-down .3s cubic-bezier(.3,0,.8,.15) both}
.vc-1-in.vc-1-dlg{animation:vc-1-pop .3s cubic-bezier(.05,.7,.1,1) both}
.vc-1-out.vc-1-dlg{animation:vc-1-popout .15s linear both}
.vc-1-in.vc-1-mn{animation:vc-1-drop .15s cubic-bezier(.2,0,0,1) both}
.vc-1-in.v4-toast{animation:vc-1-rise .2s cubic-bezier(.2,0,0,1) both}
.vc-1-in.v4-toast .rl{animation:vc-1-rule .3s cubic-bezier(.2,0,0,1) both}
.vc-1-in.v4-toast b,.vc-1-in.v4-toast .v4-pill{animation:vc-1-fade .15s linear .15s both}
.vc-1-in.v4-drw,.vc-1-in.vc-1-pp{animation:vc-1-drw .3s cubic-bezier(.05,.7,.1,1) both}
.vc-1-in.v4-dim{animation:vc-1-fade .2s linear both}
@media (prefers-reduced-motion:reduce){
  .vc-1-go>*,.vc-1-in.v4-toast .rl,.vc-1-n.up>*,.vc-1-n.dn>*{animation:none!important}
  .vc-1-in.v4-sheet,.vc-1-in.vc-1-mn,.vc-1-in.v4-toast,.vc-1-in.v4-drw,.vc-1-in.vc-1-pp,.vc-1-in.vc-1-dlg{animation:vc-1-fade .15s linear both}
  .vc-1-out.v4-sheet{animation:vc-1-popout .15s linear both}
  .vc-1-ind{transition:none!important}}
body.rm .vc-1-go>*,body.rm .vc-1-in.v4-toast .rl,body.rm .vc-1-n.up>*,body.rm .vc-1-n.dn>*{animation:none!important}
body.rm .vc-1-in.v4-sheet,body.rm .vc-1-in.vc-1-mn,body.rm .vc-1-in.v4-toast,body.rm .vc-1-in.v4-drw,body.rm .vc-1-in.vc-1-pp,body.rm .vc-1-in.vc-1-dlg{animation:vc-1-fade .15s linear both}
body.rm .vc-1-out.v4-sheet{animation:vc-1-popout .15s linear both}
body.rm .vc-1-ind{transition:none!important}

/* ── 판 · 시트 · 확인 창 · 메뉴 ── */
.vc-1-shd{display:flex;flex-direction:column;gap:1px;padding:0 2px 2px}
.vc-1-shd small{font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vc-1-shd b{font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vc-1-fl{margin-top:18px}
.pf.vc-1 .v4-in.on{border-color:var(--vc-prim)}.pf.vc-1 .v4-in.on .lb{color:var(--vc-prim)}
.vc-1-dlg{top:50%;transform:translateY(-50%)}
.vc-1-dlg .v4-band{font-size:15px;line-height:1.55}
.vc-1-mn{width:176px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5)}
.vc-1-mn .vc-1-r{min-height:38px;background:none;border-color:transparent;padding-left:10px;margin:0;cursor:pointer}
.vc-1-mn .vc-1-r+.vc-1-r{margin-top:0}
.vc-1-mn hr{border:0;height:1px;background:var(--v4-ln);margin:2px 4px}
.ph.lt .vc-1-mn{box-shadow:0 12px 26px rgba(0,0,0,.16)}
.vc-1-live .vc-1-mn{display:none}.vc-1-live .vc-1-mn.on{display:block}
.vc-1-live .v4-toast{display:none}.vc-1-live .v4-toast.on{display:flex}
.vc-1-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.v4-v .v4-pill.vc-1-fab>span{height:42px;padding:0 26px}
.ph.lt .vc-1-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}
.vc-1-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.vc-1-btns button{font:500 11px/1 var(--fs);padding:6px 10px;border-radius:12px;border:1px solid var(--ln,#ccc);background:none;cursor:pointer;color:inherit}
.vc-1-btns button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}
/* 빈 화면 = 제목 + 안내 글(앱 EmptyState — 그림 없음) */
.vc-1-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:0 24px}
.vc-1-empty b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vc-1-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vc-1-empty .v4-acts{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:10px}

/* ── 앱 패널(서재 패널) · 프로젝트 패널 ── */
.vc-1-pn{display:flex;flex-direction:column}
.vc-1-pn .nm{padding:0 8px;font:400 17px/1.3 var(--fsr);color:var(--v4-t1);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vc-1-pn .ln{width:38px;height:1px;background:var(--vc-mk);margin:7px 8px 10px}   /* 앱 짧은 금 선 */
.vc-1-pn .vc-1-r{font-size:12px}
.vc-1-pn .vc-1-r .tx b{font-weight:400;font-size:12px}
.vc-1-pn .vc-1-r.on .tx b{font-weight:700}
.vc-1-pn hr{border:0;height:1px;background:var(--v4-ln);margin:6px 4px}
.vc-1-sp{flex:1}
.vc-1-pn.perm{position:absolute;left:0;top:0;bottom:0;width:213px;z-index:4;background:var(--v4-pn);border-right:1px solid var(--v4-ln2);padding:14px 10px 10px;box-sizing:border-box}
.vc-1-drw{padding-top:30px}

/* ═════ 사무소 — 무대 = 앱 효과 원본(먹 바탕) ═════ */
.pf.vc-1-h .ph.dk{background:#111111!important}
.pf.vc-1-h .scr{background:#111111}
.pf.vc-1-h .ph.lt .scr{background:#F9F9F9}
.vc-1-h .hmsw.fbsw{position:absolute;inset:0;z-index:0}
.vc-1-h .lqst.hm6,.vc-1-h .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#111111}
.vc-1-h .trL{background:#111111}
/* 끝 칸 「+」 — 앱 PlusOnStage 64dp(둥근 단추) 자리, 겉은 1px 고리 */
.vc-1-h .hmplus{width:50px;height:50px;margin:-25px 0 0 -25px;background:rgba(17,17,17,.82);color:#eeeeee;box-shadow:inset 0 0 0 1px rgba(238,238,238,.55),0 6px 18px rgba(0,0,0,.45)}
.vc-1-ui{position:absolute;inset:0;z-index:3;pointer-events:none;color:#eeeeee}
.vc-1-ui button{pointer-events:auto}
.vc-1-tp{position:absolute;left:6px;right:6px;top:27px;height:38px;display:flex;justify-content:space-between}
.vc-1-ib{width:38px;height:38px;display:grid;place-items:center;color:#eeeeee;background:none;border:0;cursor:pointer}
.vc-1-bt{position:absolute;left:16px;right:16px;bottom:14px;display:flex;flex-direction:column;align-items:center;gap:11px}
.vc-1-h .hmts{position:relative;width:100%;height:78px;margin:0}
.vc-1-h .hmt{position:absolute;left:0;right:0;top:auto;bottom:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px;padding:0;pointer-events:none}
.vc-1-h .hmt b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font:500 19px/1.28 var(--fsr);color:#f1f1f4;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.vc-1-h .hmt span{font-size:11px;line-height:1.45;color:#d4d4da;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.vc-1-h .hmt small{font-size:9.5px;line-height:1.4;color:#a9a9b3;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.vc-1-ctl{display:flex;align-items:center;gap:11px;pointer-events:none}
.vc-1-rd{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:#eeeeee;border:0;cursor:pointer;
  background:rgba(17,17,17,.42);box-shadow:inset 0 0 0 1px rgba(238,238,238,.30)}
.vc-1-rd.off{opacity:.35;pointer-events:none!important}
.vc-1-ctl .v4-pill>span{min-width:76px;font-size:12.5px}
.vc-1-h .hmdots{display:flex;gap:5px;align-items:center;justify-content:center;height:11px;margin:0}
.vc-1-h .hmdots i{width:4px;height:4px;border-radius:50%;background:rgba(241,241,244,.4);transition:width .2s,background .2s}
.vc-1-h .hmdots i.on{width:11px;border-radius:2px;background:#f1f1f4}
.vc-1-h .hmdots i.pl{width:9px;height:9px;border-radius:0;background:none;color:rgba(241,241,244,.5);display:grid;place-items:center}
.vc-1-h .hmdots i.pl.on{width:9px;color:#f1f1f4}
.vc-1-emp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px}
.vc-1-emp b{font:500 18px/1.3 var(--fsr);color:#f1f1f4;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.vc-1-emp span{font-size:11px;line-height:1.5;color:#d4d4da}
.vc-1-emp+.v4-pill{pointer-events:auto}
.vc-1-in-st{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.pf.vc-1-h .ph.lt .v4-top{background:#F9F9F9;border-bottom:1px solid rgba(0,0,0,.12)}
.ph.lt .vc-1-ui .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
/* 사무소 정리 */
.vc-1-ar{position:absolute;left:0;right:0;top:24px;bottom:0;z-index:8;background:var(--v4-solid)}
.vc-1-ar .v4-top{top:0}
.vc-1-ar .v4-top .v4-pill{margin-right:4px}
.vc-1-ar .bd{position:absolute;left:12px;right:12px;top:52px;bottom:0}
.vc-1-ar .vc-1-tally{padding:2px 4px 6px}
.vc-1-hint{font-size:11px;line-height:1.5;color:var(--v4-t2);padding:0 4px 10px}
.vc-1-arow{min-height:57px;padding:4px 0 4px 2px;gap:6px}
.vc-1-gr{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t3);flex:none;cursor:grab}
.vc-1-mcv{width:32px;height:43px;flex:none;border:1px solid var(--v4-ln2);line-height:0;box-sizing:border-box}
.vc-1-mcv svg.art{width:30px;height:41px;display:block}
.vc-1-arow .tx b{font:400 12.5px/1.3 var(--fsr)!important}
.vc-1-mo2{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer;flex:none;background:none;border:0}
.vc-1-tail{min-height:46px;display:flex;align-items:center;gap:10px;padding:0 12px;border:1px dashed var(--v4-ln2);color:var(--v4-t2);font-size:11px;margin-top:4px;box-sizing:border-box}
.vc-1-ar .vc-1-mn{position:absolute;right:14px}
/* 펼친 화면(사무소) */
.vc-1-w .hmsw.fbsw{left:213px}
.vc-1-warea{position:absolute;left:213px;width:233px;bottom:16px;z-index:3;display:flex;justify-content:center;align-items:center;gap:11px}
.vc-1-sum{position:absolute;left:446px;right:10px;top:10px;bottom:10px;z-index:3;padding:12px 12px 10px;background:rgba(26,26,26,.72);border:1px solid var(--v4-ln2);display:flex;flex-direction:column;box-sizing:border-box}
.vc-1-sum .vc-1-lib{align-self:flex-end;margin:-8px -8px -6px 0;flex:none;color:var(--v4-t2)}
.vc-1-sum .hmsums{position:relative;height:296px;flex:none}
.vc-1-sum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:3px;opacity:0}
.vc-1-sum .hmsum>b{font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vc-1-sum .hmsum>span.i{font-size:11px;line-height:1.45;color:var(--v4-t2)}
.vc-1-sum .hmsum>small{font-size:9.5px;color:var(--v4-t3)}
.vc-1-sum .vc-1-tally{margin:4px 0 0}
.vc-1-sum .vc-1-sl{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;margin:8px 0 2px}
.vc-1-sum .vc-1-rc{display:flex;align-items:center;min-height:38px;font-size:11px;color:var(--v4-t1);border-bottom:1px solid var(--v4-ln);cursor:pointer}
.vc-1-sum .hmsum .v4-pill{margin-top:auto;align-self:center;pointer-events:auto}
.vc-1-sum .hmjs{position:relative;display:flex;flex-direction:column;gap:0}
.vc-1-sum .hmj{position:relative;z-index:1;display:flex;align-items:center;gap:9px;min-height:38px;height:38px;border:0;border-radius:0;background:none!important;color:var(--v4-t2);
  font:400 11.5px var(--fs);text-align:left;padding:0 8px 0 18px;cursor:pointer}
.vc-1-sum .hmj.on{color:var(--v4-t1);font-weight:700}
.vc-1-sum .hmj i{width:6px;height:6px;border-radius:50%;flex:none}
/* 지금 항목 표시 — 줄 사이를 미끄러져 옮겨 감(vc.indicator 300ms) */
.vc-1-ind{position:absolute;left:0;right:0;top:0;height:38px;z-index:0;background:var(--v4-cur);box-shadow:inset 3px 0 0 var(--v4-curbar);
  transition:transform .3s cubic-bezier(.05,.7,.1,1);pointer-events:none}
.vc-1-ind::before{content:"";position:absolute;left:8px;top:50%;margin-top:-4px;border-style:solid;border-width:4px 0 4px 6px;border-color:transparent transparent transparent var(--v4-curbar)}

/* ═════ 서재 ═════ */
.vc-1-lsc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.vc-1-lsc>.vc-1-tally{padding:0 16px 10px}
.vc-1-cv{display:block;flex:none;border:1px solid var(--v4-ln2);line-height:0}
.vc-1-cv svg.art{display:block}
/* 이어 쓰기 = 지금 항목(마지막으로 연 프로젝트): 행 면 + 왼쪽 3dp 남청 띠 + 라벨 앞 ▶ — 넓은 면은 먹 그대로 */
.vc-1-hero{position:relative;margin:0 13px 14px;background:var(--v4-row);border:1px solid var(--v4-ln);border-left-color:transparent;box-shadow:inset 3px 0 0 var(--v4-curbar);padding:10px 10px 10px 14px;cursor:pointer}
.vc-1-r1{display:flex;gap:12px}
.vc-1-inf{flex:1;min-width:0;padding-top:1px;display:flex;flex-direction:column;gap:3px}
.vc-1-lb{position:relative;padding-left:11px;font:400 9.5px var(--fsr);color:var(--v4-t2);letter-spacing:.04em}
.vc-1-lb .vc-1-tri{left:0}
.vc-1-t{font:400 16px/1.25 var(--fsr);color:var(--v4-t1)}
.vc-1-ch{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-1-me{font-size:9.5px;color:var(--v4-t3);line-height:1.35}
.vc-1-hero .vc-1-tally{font-size:9.5px;margin-top:1px}
.vc-1-hero .vc-1-tally .vc-1-n{margin-right:2px}
.vc-1-q{margin:9px 0 10px;padding:0 0 0 10px;box-shadow:inset 2px 0 0 var(--vc-mk);font:400 11px/1.6 var(--fsr);color:var(--v4-t2)}   /* 앱 LastLine 2dp 금 선 */
.vc-1-q>div{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vc-1-q b{font:600 9.5px var(--fs);color:var(--v4-t1);margin-right:6px}
.vc-1-dot{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
.vc-1-hd{display:flex;align-items:center;justify-content:space-between;padding:0 6px 0 16px}
.vc-1-hd h3{margin:0;font:400 15px/1.2 var(--fsr);color:var(--v4-t1)}
.vc-1-ac{height:38px;display:flex;align-items:center;gap:2px;padding:0 6px 0 10px;font-size:10.5px;color:var(--v4-t2);cursor:pointer}
.vc-1-shelf{display:flex;gap:11px;padding:6px 13px 0;align-items:flex-start}
.vc-1-bk{position:relative;flex:none;cursor:pointer;touch-action:none}
.vc-1-cp{position:relative;display:block;padding:5px 20px 0 1px;font-size:11px;line-height:1.3;color:var(--v4-t1)}
.vc-1-tl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vc-1-st{display:inline-block;vertical-align:-1px;margin-right:2px;color:#C2AE98}
.ph.lt .vc-1-st{color:#76685A}
.vc-1-cp i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.vc-1-mo{position:absolute;right:-12px;top:-4px;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.vc-1-lempty{padding:20px 22px;text-align:center}
.vc-1-lempty b{display:block;font:400 13px/1.35 var(--fsr);color:var(--v4-t1)}
.vc-1-lempty span{display:block;font-size:10px;color:var(--v4-t2);margin-top:4px;line-height:1.5}
.vc-1-first{position:absolute;left:0;right:0;top:74px;bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:30px}
.ph.lt .vc-1-cv,.ph.lt .vc-1-mcv{border-color:rgba(32,32,32,.28)}
/* 펼친 화면(서재) */
.vc-1-pil{position:absolute;left:0;top:0;bottom:0;width:228px;border-right:1px solid var(--v4-ln);display:flex;flex-direction:column}
.vc-1-pil .v4-top{position:relative;top:auto;margin-top:6px}
.vc-1-pil>.vc-1-tally{padding:0 16px 10px}
.vc-1-pil .vc-1-hero{margin:0 12px 12px;flex:1;display:flex;flex-direction:column}
.vc-1-pil .vc-1-r1{flex-direction:column;align-items:flex-start;gap:8px}
.vc-1-pil .vc-1-q>div{-webkit-line-clamp:4}
.vc-1-pil .vc-1-hero .v4-pill{margin-top:auto}
.vc-1-rc2{position:absolute;left:228px;right:0;top:0;bottom:0}
.vc-1-tools{display:flex;justify-content:flex-end;padding:6px 8px 0}
.vc-1-grid{display:grid;grid-template-columns:repeat(3,87px);gap:16px 18px;padding:8px 16px 0}

/* ═════ 개요 ═════ */
.vc-1-ovbg{background:#111111}
.ph.lt .vc-1-ovbg{background:#F9F9F9}
.vc-1-save{display:flex;align-items:center;gap:4px;padding:0 10px 0 4px;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;flex:none}
.vc-1-osc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:6px 13px 84px}
.vc-1-ohd{display:flex;gap:12px;align-items:flex-start}
.vc-1-ocv{position:relative;flex:none;width:88px;margin-top:4px;border:1px solid var(--v4-ln2);line-height:0;cursor:pointer}
.vc-1-ocv svg.art{display:block;width:100%;height:auto}
.vc-1-ocv .pen{position:absolute;right:4px;bottom:4px;width:17px;height:17px;border-radius:50%;background:var(--v4-solid);border:1px solid var(--v4-ln2);display:grid;place-items:center;color:var(--v4-t2)}
.vc-1-ott{flex:1;min-width:0}
.vc-1-ott .t{display:flex;align-items:center;min-height:38px;font:400 20px/1.2 var(--fsr);color:var(--v4-t1);cursor:text}
.vc-1-ott .l{display:flex;align-items:center;min-height:38px;font-size:11.5px;line-height:1.4;color:var(--v4-t2);cursor:text}
.vc-1-ott .l.ph0{color:var(--v4-t3)}
.vc-1-find{position:relative;display:flex;align-items:center;gap:8px;min-height:42px;margin:12px 0 10px;padding:0 4px 0 12px;border:1px solid var(--v4-ln2);background:var(--v4-in);font-size:11.5px;color:var(--v4-t3);box-sizing:border-box}
.vc-1-find>svg{flex:none;color:var(--v4-t2)}
.vc-1-find.on{border-color:var(--vc-prim)}
.vc-1-find .q{color:var(--v4-t1)}
.vc-1-find .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-left:1px;vertical-align:-3px}
.vc-1-find .v4-x{margin-left:auto;color:var(--v4-t2)}
.vc-1-oct{background:var(--v4-row);border:1px solid var(--v4-ln);padding:9px 10px 10px;margin-bottom:12px}
.vc-1-oct .k{font-size:10.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-1-oct .bd2{margin:6px 0 9px;font-size:11px;line-height:1.5;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-1-oct.w{display:flex;align-items:center;gap:14px}
.vc-1-oct.w .bd{flex:1;min-width:0}
.vc-1-oct.w .bd2{white-space:normal;margin:6px 0 0}
.vc-1-cr{min-height:47px;cursor:pointer}
.vc-1-mono{width:26px;height:26px;flex:none;display:grid;place-items:center;border:1px solid var(--v4-ln2);font:400 13px/1 var(--fsr);color:var(--v4-t1)}
.vc-1-mono.ch{width:22px}
.vc-1-gap{height:9px}
.vc-1-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px}
.vc-1-g2 .vc-1-r+.vc-1-r{margin-top:0}
.vc-1-g2>*{margin-bottom:4px}
.vc-1-loading{padding:16px 4px;font-size:11px;color:var(--v4-t2)}
.vc-1-noh{padding-top:34px}
/* 프로젝트 패널 */
.vc-1-pp{width:240px;padding:28px 10px 8px}
.vc-1-sq{display:flex;gap:6px;margin:0 3px 8px}
.vc-1-sq span{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln2);color:var(--v4-t2);cursor:pointer}
.vc-1-sq span.mk{color:var(--v4-gold)}
.vc-1-pp .vc-1-find{margin:0 3px 6px;min-height:38px;font-size:11px}
.vc-1-ps{flex:1;min-height:0;overflow:hidden;margin-top:4px;border-top:1px solid var(--v4-ln);-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.vc-1-pl{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;padding:10px 10px 3px}
.vc-1-pd{display:flex;align-items:center;min-height:38px;padding:0 10px;font-size:11px;color:var(--v4-t2);cursor:pointer}
.vc-1-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vc-1-pd .t em{font-style:normal;font-weight:600;color:var(--v4-gold);margin-right:4px}
.vc-1-pd .vc-1-dot{margin-left:7px}
/* 새 문서 시트 */
.vc-1-ns{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none;padding-bottom:14px}
.vc-1-ns::-webkit-scrollbar{display:none}
.vc-1-km{position:absolute;right:0;top:50px;width:150px;padding:4px;z-index:7}
.vc-1-ns .v4-in{margin-top:16px}
.vc-1-ns .v4-in+.v4-in{margin-top:16px}
.vc-1-ns .v4-in .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-1-dd{flex:none;color:var(--v4-t2);margin-right:-4px}
.vc-1-help{font-size:9.5px;color:var(--v4-t3);line-height:1.45;margin-top:5px}
.vc-1-yr{display:flex;gap:8px;align-items:center;margin-top:16px}
.vc-1-yr .v4-in{flex:1;margin:0!important}
.vc-1-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:11.5px;color:var(--v4-t1)}
.vc-1-ck i{width:15px;height:15px;border:1.5px solid var(--v4-t2);display:grid;place-items:center;font-style:normal;font-size:10px;color:#111;box-sizing:border-box}
.vc-1-ck.on i{background:var(--vc-acc);border-color:var(--vc-acc)}
/* 펼친 화면(개요) */
.vc-1-wc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.vc-1-wc .v4-top{top:0}
.vc-1-wc .vc-1-osc{top:50px;padding:8px 21px 80px}
.vc-1-wc .vc-1-ocv{width:146px}
.vc-1-wc .vc-1-ott .t{font-size:22px}
.vc-1-pn.perm .vc-1-find{margin:0 3px 6px;min-height:38px;font-size:11px}
"""


# ═══════════════════════════ 공통 ═══════════════════════════
def fig(body, dark=True, cls="", label="", sub="", tag=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vc-1{' ' + cls if cls else ''}", label=label, sub=sub, tag=tag)


def wfig(body, dark=True, cls="", label="", sub="", w=640, h=540):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h)
    return f.replace('class="pf wide"', f'class="pf wide v4 v4g-ink vc-1{" " + cls if cls else ""}"', 1)


def btns(*items):
    return '<div class="vc-1-btns">' + "".join(items) + "</div>"


RPL = '<button type="button" data-vc1r>움직임 다시 보기</button>'


def rpl(f):
    """정지 화면에 들어간 움직임(시트 오름 · 창 · 메뉴 · 행 차례 · 괘선)을 다시 재생하는 단추. 화면에 처음 보일 때도 한 번 돈다."""
    return f.replace('class="pf ', 'data-vc1auto class="pf ', 1).replace("</figcaption>", btns(RPL) + "</figcaption>", 1)


def num(n, cls="", key=""):
    k = f' data-cnt="{key}"' if key else ""
    return f'<span class="vc-1-n{" " + cls if cls else ""}"{k}><span class="v">{n}</span></span>'


def tally(*pairs, cls=""):
    """(라벨, 수[, 세는 말]) — 큰 가는 숫자 줄. 앱 「진행 중 N · 보관 M」 같은 글을 나눠 놓음."""
    out = []
    for p in pairs:
        lab, n = p[0], p[1]
        unit = p[2] if len(p) > 2 else ""
        key = p[3] if len(p) > 3 else ""
        out.append(f'<span class="k">{lab}</span>{num(n, cls, key)}' + (f'<span class="u">{unit}</span>' if unit else ""))
    return '<div class="vc-1-tally">' + "".join(out) + "</div>"


def r(title, sub="", icon=None, end="", cls="", attrs="", n=None, unit="", chev=False, cell=None, two=False):
    """행 — 짙은 반투명 + 1px 테. cls "on" = 지금 항목(▶ + 남청 띠 + 남청 면)."""
    if cell is not None:
        ico = cell
    elif icon:
        ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>'
    else:
        ico = ""
    sb = f'<i{" class=two" if two else ""}>{sub}</i>' if sub else ""
    nn = f'<span class="vc-1-rn">{num(n, "w")}<small>{unit}</small></span>' if n is not None else ""
    en = f'<span class="end">{end}</span>' if end else ""
    cv = f'<span class="chv">{ic("chevr", 15, 1.6)}</span>' if chev else ""
    c = "vc-1-r" + (" " + cls if cls else "")
    return f'<div class="{c}" {attrs}>{ico}<span class="tx"><b>{title}</b>{sb}</span>{nn}{en}{cv}</div>'


def menu_panel(rows_html, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn vc-1-mn {cls}"{st}>{rows_html}</div>'


def dim(cls=""):
    return f'<div class="v4-dim {cls}"></div>'


def sheet_head(small, title):
    """시트 제목 — 붓질 띠 없이 2단 머리(위 줄 = 앱에 있는 상위 화면 이름 · 프로젝트 이름)."""
    return f'<div class="vc-1-shd"><small>{small}</small><b>{title}</b></div>'


def empty(title, body, actions=""):
    return f'<div class="vc-1-empty"><b>{title}</b><p>{body}</p>{actions}</div>'


def main_panel(cur="서재", perm=False, counts=("진행 중 5", "4"), go=False):
    """앱 패널 — Civilight · 짧은 금 선 → 사무소 · 서재 · 즐겨찾기 · 조사 수첩 → 구분선 → 기밀 서고 → (빈 칸) → 웹에 연결 · 설정."""
    def rr(t, i, end=""):
        return r(t, icon=i, end=end, cls="on" if t == cur else "")
    top_rows = rr("사무소", "hour") + rr("서재", "book", counts[0]) + rr("즐겨찾기", "vc-1-staro", counts[1]) + rr("조사 수첩", "vc-1-books")
    inner = ('<div class="nm">Civilight</div><div class="ln"></div>'
             + f'<div class="{"vc-1-go" if go else ""}">{top_rows}</div>'
             + "<hr>" + rr("기밀 서고", "lock") + '<span class="vc-1-sp"></span>' + rr("웹에 연결", "vc-1-qr") + rr("설정", "set"))
    if perm:
        return f'<div class="vc-1-pn vc-1-flat perm">{inner}</div>'
    return f'<div class="v4-pn v4-drw vc-1-pn vc-1-flat vc-1-drw vc-1-in">{inner}</div>'


# ═══════════════════════════ 사무소 ═══════════════════════════
# (이름, 한 줄 소개, 날짜, 표지, 원고 장, 위키, 빛 색) — 즐겨찾기 넷 = home.js 빛 색 순서
PROJ = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:41", "palace", 3, 12, "#8FB2F2"),
        ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 23:12", "archive", 2, 9, "#C2AE98"),
        ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#BDB6CF"),
        ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "11월 30일", "lab", 1, 7, "#8F72E6")]
N = len(PROJ)
# 「최근에 쓴 곳」 = 최근 고친 장 셋(Home.kt RecentPlaces — 장만)
RECENT_CH = [("2장 · 연회 다음 날", "3장 · 동쪽 회랑", "1장 · 연회"), ("2장 · 감찰관의 장부", "1장 · 미결 서랍"),
             ("2장 · 봉인", "1장 · 회랑"), ("1장 · 녹는점",)]


def stage(lit=1, k=0, static=False, wide_=False):
    hue = HUES[k] if lit else "1,1,1,0"
    cls = "lqst hm6 fb" + (" hmb" if static else "")
    ex = ' data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6"' if wide_ else ""
    bud = 230000 if wide_ else (60000 if static else 160000)
    pon = static and not lit
    pst = ' style="opacity:1;transform:none"' if pon else ""
    return (f'<div class="{cls}" data-bud="{bud}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga" data-bgc="{INK}"{ex}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus{" on" if pon else ""}" data-vc1="new" aria-label="새 프로젝트"{pst}>{ic("plus", 22, 1.6)}</button></div>')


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
    prev = f'<button type="button" class="vc-1-rd{" off" if k == 0 else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("vc-1-l", 18, 1.6)}</button>'
    nxt = f'<button type="button" class="vc-1-rd{" off" if k >= N else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button>'
    opn = pill("열기", "pr", icon="book", cls="hmgo vc-1-open", attrs='data-vc1="open" style="pointer-events:auto"')
    new = pill("새 프로젝트", "pr", icon="plus", cls="vc-1-newb", attrs='data-vc1="new" style="pointer-events:auto"')
    if live:
        mid = opn + new.replace('class="v4-pill', 'class="vc-1-hide v4-pill', 1)
    else:
        mid = opn if k < N else new
    return f'<div class="vc-1-ctl">{prev}{mid}{nxt}</div>'


def top_icons():
    return (f'<div class="vc-1-tp"><button type="button" class="vc-1-ib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>'
            f'<button type="button" class="vc-1-ib" aria-label="서재">{ic("book", 19, 1.5)}</button></div>')


def home_ui(k=0, live=False, empty_=False, icons=True):
    tp = top_icons() if icons else ""
    if empty_:
        bt = ('<div class="vc-1-bt"><div class="vc-1-emp"><b>사무소가 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div>'
              + pill("서재로", "pr", icon="book", attrs='style="pointer-events:auto"') + "</div>")
    else:
        texts = "".join(hmt(i, show=(i == k)) for i in range(N + 1)) if live else hmt(k, True)
        bt = f'<div class="vc-1-bt"><div class="hmts">{texts}</div>{ctl(k, live)}{dots(None if live else k)}</div>'
    return f'<div class="vc-1-ui">{tp}{bt}</div>'


def new_sheet(small="사무소", hidden=False, typed=""):
    h = " vc-1-hide" if hidden else ""
    if typed:
        f1 = f'<div class="v4-in on"><span class="lb">제목</span>{typed}<span class="cur"></span></div>'
    else:
        f1 = '<div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
    return (f'<div class="v4-dim vc-1-shdim{h}" data-vc1="cancel"></div>'
            f'<div class="v4-pn v4-sheet vc-1-sh vc-1-in{h}"><span class="hdl"></span>' + sheet_head(small, "새 프로젝트")
            + f'<div class="vc-1-fl">{f1}<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
            + '<div class="v4-acts half">' + pill("취소", attrs='data-vc1="cancel"') + pill("만들기", "pr", attrs='data-vc1="cancel"') + "</div></div>")


def arrange(hidden=False, open_row=None, removed=None, live=True):
    """사무소 정리(길게 누르기). open_row = 처음부터 ⋮ 메뉴를 펼친 줄, removed = 이미 뺀 줄(알림이 뜬 모습)."""
    done = pill("완료", "pr", attrs='data-vc1="done"')
    tb = (f'<div class="v4-top"><button type="button" class="ld" data-vc1="done" aria-label="닫기" style="background:none">{needle_x(18)}</button>'
          f'<span class="tt"><b>사무소 정리</b></span>{done}</div>')
    rows = ""
    for i, t in enumerate(PROJ):
        if removed is not None and i == removed:
            continue
        rows += (f'<div class="vc-1-r vc-1-arow" data-i="{i}"><span class="vc-1-gr">{ic("vc-1-grip", 16, 1)}</span>'
                 f'<span class="vc-1-mcv">{art(t[3], 30, 41)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<button type="button" class="vc-1-mo2" data-amo aria-label="메뉴">{ic("v4_more", 17, 1.6)}</button></div>')
    cnt = N - (1 if removed is not None else 0)
    tail = f'<div class="vc-1-tail">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = menu_panel("", cls="vc-1-amn") if live else ""
    ts = toast("사무소에서 뺐어요", action="되돌리기", cls="vc-1-ats" + (" on vc-1-in" if removed is not None else ""), style="bottom:18px")
    h = " vc-1-hide" if hidden else ""
    op = f' data-open="{open_row}"' if open_row is not None else ""
    return (f'<div class="vc-1-ar{" vc-1-live" if live else ""}{h}"{op}>{tb}<div class="bd">'
            + tally(("즐겨찾기", cnt, "개", "fav"))
            + '<div class="vc-1-hint">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
            f'<div class="vc-1-list vc-1-go">{rows}</div>{tail}</div>{mn}{ts}</div>')


def hph(f, start=0):
    return f.replace('class="ph ', f'data-hmp="fb" data-start="{start}" data-face="0" class="ph hm vc-1-hph ', 1)


def home_live():
    trA = sw(stage(1, 0)) + home_ui(0, live=True)
    trB = '<div class="v4-v v4-s vc-1-ovbg">' + ov_inner() + "</div>"
    body = ('<div class="v4-v v4-s">'
            f'<div class="lqt tr-hmopen vc-1-lqt" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{trB}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            + new_sheet(hidden=True) + arrange(hidden=True) + "</div>")
    f = fig(body, cls="vc-1-h",
            label="① 사무소 — 기본 (눌러 보기 · 앱 무대 원본)",
            sub="무대는 앱 효과 원본(유리 모래시계)을 앱 먹 #111111 그대로 띄웠다. 좌우로 끌거나 ‹ › 로 넘기면 빛 색 · 이름이 바뀌고, 끝 칸에서 빛이 꺼지며 가운데 「+」. "
                "「열기」 → 모래시계가 녹아 화면을 덮고 개요가 열린다(앱 녹는 전환 그대로, 1.8초). 무대를 0.5초 길게 누르면 사무소 정리, 「+」 · 「새 프로젝트」 → 시트. "
                "전체 화면 배치엔 막대 · 목록이 없어(앱 그대로) 이 변형의 목록 · 숫자 문법은 정리 · 펼친 화면에만 나온다. 점 줄은 앱 그대로(숫자로 바꾸지 않음 — 앱은 8칸이 넘을 때만 「2 / 9」).")
    f = f.replace("</figcaption>", btns('<button type="button" data-vc1b="back">개요에서 돌아가기(거꾸로)</button>') + "</figcaption>", 1)
    return hph(f)


def home_sheet():
    body = '<div class="v4-v v4-s">' + sw(stage(0, N, static=True)) + home_ui(N) + new_sheet() + "</div>"
    return rpl(fig(body, cls="vc-1-h", label="② 끝 칸 → 「새 프로젝트」 시트",
                   sub="끝 칸(빛 꺼짐 · 가운데 「+」 · 「열기」 자리에 「새 프로젝트」 · › 꺼짐)에서 누르면. 시트 = 판 #1a1a1a + 위 1px 테, 제목은 붓질 띠 없이 2단 머리(위 줄 「사무소」 = 연 화면 이름 / 「새 프로젝트」). "
                       "고른 칸 = 앱 primary 흰 테 + 라벨이 테에 얹힘(앱 OutlinedTextField). 취소(먹) | 만들기(아이보리) 반반 38px. 글은 앱 그대로. 오름 450ms 강조 감속 · 내림 300ms 강조 가속(vc.sheet).",
                   tag="(새 효과) 시트 곡선 토큰"))


def home_arrange():
    body = '<div class="v4-v v4-s">' + arrange(open_row=0) + "</div>"
    return rpl(fig(body, cls="vc-1-h", label="③ 사무소 정리 — ⋮ 메뉴 (눌러 보기)",
                   sub="길게 누르면 열린다(①에서도). 위 막대 = 바늘 ✕ · 「사무소 정리」 · 아이보리 「완료」. 앱 부제 「즐겨찾기 4개」는 목록 위 큰 숫자 줄로(금 26px). 줄 57px(72dp) = 짙은 반투명 행: 손잡이 · 표지 · 세리프 제목 · 소개 · 날짜 · ⋮ — 열릴 때 행이 30ms 간격으로 차례로 놓인다(vc.rows). "
                       "⋮ → 판 메뉴 150ms(첫 줄은 「앞으로 옮기기」 꺼짐). 「즐겨찾기에서 빼기」 → 줄이 빠지고 숫자 4 → 3이 아래로 미끄러지며(vc.count) 괘선 알림 「사무소에서 뺐어요 · 되돌리기」. 끝 칸 점선은 앱 그대로.",
                   tag="(새 효과) 행 차례 · 숫자 미끄러짐"))


def home_removed():
    body = '<div class="v4-v v4-s">' + arrange(removed=2, live=False) + "</div>"
    return rpl(fig(body, cls="vc-1-h", label="④ 확인 창 자리 — 사무소는 알림 + 되돌리기",
                   sub="사무소에는 확인 창이 없다(앱 그대로 — 즐겨찾기에서 빼기는 되돌릴 수 있어 묻지 않고 알림으로 받음, HomeArrange.kt 142–143). 빼고 난 모습: 「즐겨찾기 3개」 · 줄 셋 · "
                       "괘선 사이 알림(위 · 아래 1px 괘선이 가운데에서 양쪽으로 300ms — vc.rule · 가운데 작은 마름모) + 「되돌리기」 먹 알약 38px. 앱처럼 길게(10초) 머문다. 확인 창 문법(붓질 띠 제목)은 서재 · 개요의 영구 삭제 · 분류 삭제에.",
                   tag="(새 효과) 괘선 그어짐"))


def home_empty():
    body = '<div class="v4-v v4-s">' + sw(stage(0, N, static=True)) + home_ui(empty_=True) + "</div>"
    return fig(body, cls="vc-1-h", label="⑤ 빈 사무소 — 즐겨찾기가 없을 때",
               sub="빛 꺼진 무대 가운데 「+」(앱 그대로 — 누르면 새 프로젝트), 아래 세리프 「사무소가 비어 있어요」 18px + 안내 11px + 아이보리 「서재로」. ‹ › · 점 줄 · 숫자는 없다(앱 그대로, 셀 것이 없으면 숫자 줄도 없음). 그림을 더하지 않았다.")


def home_light():
    tb = top("사무소", lead="menu", right=("book",))
    st = '<div class="vc-1-in-st">' + sw(stage(1, 1, static=True)) + home_ui(1, icons=False) + "</div>"
    body = '<div class="v4-v v4-s">' + tb + st + "</div>"
    return fig(body, dark=False, cls="vc-1-h", label="⑥ 밝게 — 「무대 안」 배치",
               sub="앱은 밝은 테마에서도 무대가 먹이다(StageInk). 테마를 따르는 곳은 「무대 안」 배치의 위 막대뿐 — 앱 바탕 #F9F9F9 + 아래 1px 선 rgba(0,0,0,.12) 위 막대(≡ · 「사무소」 · 서재) 아래 먹 무대. "
                   "위 막대는 위 줄 없이 한 줄(앱 제목 그대로 — 위에 얹을 앱 글이 없음). 무대 위 부품은 어둡게와 같다.")


def home_wide():
    sums = ""
    for k in range(N + 1):
        if k < N:
            n, intro, d, _cv, ch, wk, _c = PROJ[k]
            rc = "".join(f'<div class="vc-1-rc vc-1-tap"><span class="vc-1-dia">{c}</span></div>' for c in RECENT_CH[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><b>{n}</b>'
                     f'<span class="i">{intro}</span><small>{d}</small>'
                     + tally(("원고", ch, "장"), ("위키", wk))
                     + f'<div class="vc-1-sl">최근에 쓴 곳</div>{rc}' + pill("열기", "pr", icon="book") + "</div>")
        else:
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="true"><b>새 프로젝트</b>'
                     '<span class="i">여기서 새 프로젝트를 시작해요</span><small>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</small>'
                     + pill("새 프로젝트", "pr", icon="plus", attrs='data-vc1="new"') + "</div>")
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i style="background:{PROJ[k][6]}"></i>{PROJ[k][0]}</button>' for k in range(N))
    summ = (f'<div class="vc-1-sum"><span class="vc-1-ib vc-1-lib">{ic("book", 18, 1.5)}</span>'
            f'<div class="hmsums">{sums}</div><div class="vc-1-sl">프로젝트 바로 가기</div><div class="hmjs"><span class="vc-1-ind" aria-hidden="true"></span>{jump}</div></div>')
    area = (f'<div class="vc-1-warea"><button type="button" class="vc-1-rd off" data-hm="prev" aria-label="이전 프로젝트">{ic("vc-1-l", 18, 1.6)}</button>'
            f'{dots()}<button type="button" class="vc-1-rd" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button></div>')
    body = ('<div class="v4-v v4-s vc-1-w">' + sw(stage(1, 0, wide_=True), style="left:213px")
            + main_panel("사무소", perm=True) + summ + area + "</div>")
    f = wfig(body, cls="vc-1-h", label="⑦ 펼친 화면(폴드8 안쪽) — 패널 · 무대 · 옆 요약 (눌러 보기)",
             sub="앱 그대로 왼쪽 패널이 늘 보이고(≡ 없음) 지금 「사무소」 = ▶ + 남청 띠 + 남청 면. 오른쪽 요약 판(반투명 먹 판 + 1px 테 — 앱 「뒤 배경 처리 · 어둡게만」): 세리프 제목 · 소개 · 날짜, "
                 "앱의 「원고 N장 · 위키 N」을 큰 금 숫자 줄로, 「최근에 쓴 곳」 장 셋은 ◆ 줄 38px(다음 할 일), 아이보리 「열기」. 「프로젝트 바로 가기」 지금 줄 = ▶ + 남청 띠가 줄 사이를 300ms에 미끄러져 옮겨 감(vc.indicator, 새 효과). "
                 "앞 작은 점 = 앱 모래시계 빛 색(앱 상태). 넘기거나 바로 가기를 눌러 보세요.")
    return f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph hm vc-1-hph ', 1)


HOME_JS = r"""<script>
window.VC1=window.VC1||(()=>{
  const rm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay=(el,c='vc-1-in')=>{if(!el)return;el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
  const stag=el=>replay(el,'vc-1-go');
  // vc.count — 숫자가 바뀌는 순간만 위아래로 미끄러짐(늘면 아래에서 위로, 줄면 위에서 아래로)
  const bump=(el,val)=>{if(!el)return;const cur=el.querySelector('.v');if(!cur)return;const old=cur.textContent;val=String(val);if(old===val)return;
    if(rm()){cur.textContent=val;return;}
    el.querySelectorAll('.o').forEach(x=>x.remove());el.classList.remove('up','dn');
    const o=document.createElement('span');o.className='o';o.textContent=old;el.appendChild(o);cur.textContent=val;void el.offsetWidth;
    el.classList.add((+val)>(+old)?'up':'dn');setTimeout(()=>{o.remove();el.classList.remove('up','dn');},240);};
  const arm=()=>{
    document.querySelectorAll('[data-vc1r]').forEach(b=>b.addEventListener('click',()=>{const f=b.closest('figure');
      f.querySelectorAll('.vc-1-in').forEach(x=>replay(x));f.querySelectorAll('.vc-1-go').forEach(stag);}));
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const f=e.target;f.querySelectorAll('.vc-1-in').forEach(x=>replay(x));
      f.querySelectorAll('.vc-1-go').forEach(stag);io.unobserve(f);}}),{threshold:.45});
    document.querySelectorAll('figure[data-vc1auto]').forEach(f=>io.observe(f));};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',arm);else arm();
  return {rm,replay,stag,bump};
})();
document.addEventListener('DOMContentLoaded',()=>{
  const MAP={'유리등 항로':'은빛 궁전의 밤','소금 공국 연대기':'왕립 감찰원 기록','잿빛 정원의 아이들':'동쪽 회랑의 편지','등대지기 노트':'실버리움 연구 노트'};
  const fix=s=>{let o=s||'';for(const k in MAP)o=o.split(k).join(MAP[k]);return o;};
  const P=__PROJ__, N=P.length;
  // 「열기」 녹는 전환 — 묶음의 data-lq2 「tr:hmopen」은 같은 이름의 다른 보기까지 함께 돌리므로, 내 보기에만 진행을 건다
  const fill=(ph,k)=>{ph.querySelectorAll('.vc-1-ovn').forEach(x=>x.textContent=P[k][0]);ph.querySelectorAll('.vc-1-ovi').forEach(x=>x.textContent=P[k][1]);
    ph.querySelectorAll('.trB .vc-1-ocv svg.art').forEach(x=>{const t=document.createElement('template');t.innerHTML=P[k][2];x.replaceWith(t.content.firstElementChild);});};
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const melt=(ph,back)=>{const l=L(),cv=ph.querySelector('.vc-1-lqt canvas.lqo'),v=l&&cv?l.views.find(x=>x.el===cv):null;if(!v)return;
    const at=v.t||0;if(back&&at<.5)return;if(!back&&at>.5)return;v.freeze=null;
    if(VC1.rm()){const h=ph.querySelector('.vc-1-lqt');h.style.transition='opacity 150ms linear';h.style.opacity='0';
      setTimeout(()=>{v.an={m:{t0:-1e9,dur:1,rev:!!back}};v.dirty=true;l.freeze('.vc-1-nil',null);h.style.opacity='1';},150);return;}
    const d=back?1500:1800;v.an={m:{t0:performance.now(),dur:d,rev:!!back}};v.dirty=true;l.freeze('.vc-1-nil',null);
    setTimeout(()=>{v.dirty=true;l.freeze('.vc-1-nil',null);},d+60);};
  document.querySelectorAll('[data-vc1b=back]').forEach(b=>b.addEventListener('click',()=>{const ph=b.closest('figure').querySelector('.ph');if(ph)melt(ph,true);}));
  document.querySelectorAll('.ph.vc-1-hph').forEach(ph=>{
    const sw=ph.querySelector('.hmsw');
    const tidy=()=>{if(sw){const a=sw.getAttribute('aria-label'),b=fix(a);if(a!==b)sw.setAttribute('aria-label',b);}
      const lv=ph.querySelector('.hmlive');if(lv){const t=fix(lv.textContent);if(t!==lv.textContent)lv.textContent=t;}};
    if(sw)new MutationObserver(tidy).observe(sw,{attributes:true,attributeFilter:['aria-label']});
    const lv=ph.querySelector('.hmlive');if(lv)new MutationObserver(tidy).observe(lv,{childList:true,characterData:true,subtree:true});tidy();
    const cur=()=>{const t=ph.querySelector('.hmt[aria-hidden="false"],.hmsum[aria-hidden="false"]');return t?+t.dataset.k:0;};
    // 지금 항목 표시(바로 가기) — 줄 사이를 미끄러져 옮겨 감
    const ind=ph.querySelector('.vc-1-ind'), js=[...ph.querySelectorAll('.hmj')];
    const moveInd=k=>{if(!ind)return;const j=js[k];if(!j){ind.style.opacity='0';return;}ind.style.opacity='1';ind.style.transform=`translateY(${j.offsetTop}px)`;};
    let last=-1;
    const sync=()=>{const k=cur();if(k===last)return;last=k;
      ph.querySelectorAll('[data-hm=prev]').forEach(b=>b.classList.toggle('off',k===0));
      ph.querySelectorAll('[data-hm=next]').forEach(b=>b.classList.toggle('off',k>=N));
      ph.querySelectorAll('.vc-1-open').forEach(b=>b.classList.toggle('vc-1-hide',k>=N));
      ph.querySelectorAll('.vc-1-newb').forEach(b=>b.classList.toggle('vc-1-hide',k<N));
      js.forEach((j,i)=>j.classList.toggle('on',i===k));moveInd(k);};
    ph.querySelectorAll('.hmt,.hmsum').forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));
    sync();
    const sh=ph.querySelector('.vc-1-sh'),shd=ph.querySelector('.vc-1-shdim'),ar=ph.querySelector('.vc-1-ar');
    const sheet=on=>{if(!sh)return;if(on){sh.classList.remove('vc-1-hide','vc-1-out');shd.classList.remove('vc-1-hide');VC1.replay(sh);VC1.replay(shd);}
      else{sh.classList.remove('vc-1-in');sh.classList.add('vc-1-out');shd.classList.add('vc-1-hide');setTimeout(()=>{sh.classList.add('vc-1-hide');sh.classList.remove('vc-1-out');},VC1.rm()?150:300);}};
    const openAr=()=>{if(!ar)return;ar.classList.remove('vc-1-hide');const l=ar.querySelector('.vc-1-list');if(l)VC1.stag(l);};
    ph.addEventListener('click',e=>{const b=e.target.closest('[data-vc1]');if(!b)return;const a=b.dataset.vc1;
      if(a==='new')sheet(true);
      else if(a==='cancel')sheet(false);
      else if(a==='done'&&ar&&ph.querySelector('.lqt'))ar.classList.add('vc-1-hide');
      else if(a==='open'){const k=cur();if(k>=N)return;
        fill(ph,k);
        melt(ph,false);}});
    if(sw)ph.addEventListener('keydown',e=>{if(e.key!=='Enter'||e.target!==sw)return;e.preventDefault();e.stopPropagation();const k=cur();
      if(k>=N){sheet(true);return;}fill(ph,k);melt(ph,false);},true);
    if(sw&&ar){let lp=null,x0=0,y0=0;
      sw.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;x0=e.clientX;y0=e.clientY;clearTimeout(lp);
        lp=setTimeout(()=>{lp=null;openAr();},500);});
      sw.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-x0,e.clientY-y0)>8){clearTimeout(lp);lp=null;}});
      ['pointerup','pointercancel'].forEach(t=>sw.addEventListener(t,()=>{clearTimeout(lp);lp=null;}));}
  });
  // 사무소 정리 — ⋮ 메뉴 · 옮기기 · 빼기 + 되돌리기 · 숫자 미끄러짐
  const MI=__MI__;
  document.querySelectorAll('.vc-1-ar.vc-1-live').forEach(ar=>{
    const list=ar.querySelector('.vc-1-list'),mn=ar.querySelector('.vc-1-amn'),ts=ar.querySelector('.vc-1-ats'),cnt=ar.querySelector('[data-cnt=fav]');
    let open=null,undo=null,tt=null;
    const rows=()=>[...list.querySelectorAll('.vc-1-arow')];
    const li=(a,t,i,off)=>`<div class="vc-1-r${off?' off':''}" data-act="${a}"><span class="ico">${MI[i]}</span><span class="tx"><b>${t}</b></span></div>`;
    const close=()=>{mn.classList.remove('on');open=null;};
    const show=r=>{const rs=rows(),i=rs.indexOf(r);open=r;
      mn.innerHTML=li('up','앞으로 옮기기','up',i===0)+li('dn','뒤로 옮기기','dn',i===rs.length-1)+li('lib','서재에서 보기','book')+'<hr>'+li('rm','즐겨찾기에서 빼기','star');
      mn.classList.add('on');VC1.replay(mn);
      const k=ar.getBoundingClientRect().width/ar.offsetWidth,rr=r.getBoundingClientRect(),a=ar.getBoundingClientRect();
      let top=(rr.bottom-a.top)/k-6;const h=mn.offsetHeight;if(top+h>ar.offsetHeight-8)top=(rr.top-a.top)/k-h+6;mn.style.top=top+'px';};
    const count=()=>VC1.bump(cnt,rows().length);
    const say=()=>{ts.classList.add('on');VC1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},10000);};
    ar.addEventListener('click',e=>{
      const m=e.target.closest('[data-amo]'),a=e.target.closest('[data-act]'),u=e.target.closest('.vc-1-ats .v4-pill');
      if(a&&open){const r=open,v=a.dataset.act;close();
        if(v==='up'&&r.previousElementSibling)list.insertBefore(r,r.previousElementSibling);
        if(v==='dn'&&r.nextElementSibling)list.insertBefore(r.nextElementSibling,r);
        if(v==='rm'){undo={r,next:r.nextElementSibling};r.remove();count();say();}
        return;}
      if(m){show(m.closest('.vc-1-arow'));return;}
      if(mn.classList.contains('on')){close();return;}
      if(u&&undo){list.insertBefore(undo.r,undo.next);undo=null;count();ts.classList.remove('on');}
    });
    if(ar.dataset.open!=null)requestAnimationFrame(()=>show(rows()[+ar.dataset.open]));
  });
});
</script>"""
HOME_JS = (HOME_JS.replace("__PROJ__", json.dumps([[p[0], p[1], art(p[3], 86, 48)] for p in PROJ], ensure_ascii=False))
           .replace("__MI__", json.dumps({"up": ic("vc-1-up", 17, 1.5), "dn": ic("vc-1-dn", 17, 1.5), "book": ic("book", 17, 1.5),
                                          "star": ic("vc-1-staro", 17, 1.5)}, ensure_ascii=False)))

HOME_REF = [
    ("바탕 · 무대", "앱 효과 원본(유리 모래시계 · 녹는 「열기」)을 앱 먹 #111111 바탕 그대로 — 화면 끝까지", "바탕 남흑(5곳)을 이 변형은 앱 먹으로 둠", "무대 · 빛 색 · 끝 칸 빛 꺼짐 · 넘기기 320ms · ‹ › 420ms · 「열기」 1800ms(Home.kt · core/effects)"),
    ("위", "≡ · 서재 아이콘만 38px, 막대 · 제목 없음", "—(앱 그대로)", "PlainIcon 48dp 두 개(Home.kt 472–480)"),
    ("이름 · 소개 · 날짜", "세리프 19px 2줄 · 11px · 9.5px, 글자 그림자만", "—", "건너뛰는 페이드(Home.kt 641–648)"),
    ("‹ › · 점 줄", "1px 고리 38px 원(꺼짐 .35) · 점 줄 앱 그대로", "아이콘 탭 줄 지금 = 고리: 설정 · 의뢰 · 캐릭터 — 3", "RoundIcon 48dp · PageDots(8칸 넘으면 「2 / 9」 — 숫자로 바꾸지 않음)"),
    ("열기 · 새 프로젝트 · 서재로", "아이보리 육각 알약 38px", "뽑기 · 관찰 · 의뢰 「추적 취소」 · 확인 창 · 가상 실험 — 5", "StageButton 흰 알약 48dp · 글 · 아이콘"),
    ("새 프로젝트 시트", "판 #1a1a1a · 2단 머리 제목(띠 없음) · 흰 테 고른 칸 · 먹 | 아이보리 알약", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "제목 · 한 줄 소개 · 취소 | 만들기(Library.kt NewProjectSheet)"),
    ("사무소 정리", "짙은 반투명 행 57px · 「즐겨찾기 N개」 큰 금 숫자 · 행 차례로 놓임 · 숫자 미끄러짐", "짙은 행 — 3 · 큰 가는 숫자 — 7(조사 3/3 · 일정 · 캐릭터 1/20 …)", "제목 · 부제 · 안내 · 메뉴 넷 · 꺼짐 조건 · 알림 · 되돌리기(HomeArrange.kt)"),
    ("알림", "괘선 사이 알림(괘선이 가운데에서 그어짐) + 먹 알약", "토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "스낵바 「사무소에서 뺐어요 · 되돌리기」"),
    ("펼친 화면", "앱 패널 지금 = ▶ + 남청 띠 · 요약 판 「원고 · 위키」 큰 금 숫자 · 「최근에 쓴 곳」 ◆ · 바로 가기 ▶ 띠가 미끄러져 옮겨 감", "의뢰 목록 ▶ + 남청 띠 · 캐릭터 레일 · 일정 · 상점 탭 — 4 / ◆ 조사 목록 · 일정 Progress · 확률 창 · 의뢰 할 일 — 4", "패널 늘 보임 · 요약 판 구성 · 최근에 쓴 곳 = 장 셋(Home.kt 752–870)"),
    ("상태 색", "바로 가기 점 = 앱 모래시계 빛 색, 금 · 보라 그대로", "—", "hourglassSet().light"),
]

HOME_SPEC = [
    ("무대 위 ≡ · 서재", "38px(48dp) · 아이콘 19px(24dp)", "—", "—"),
    ("‹ ›", "38px 원 · 1px 테 rgba(238,238,238,.30) · 속 rgba(17,17,17,.42) · 간격 11px(14dp)", "꺼짐 .35 · 눌림 밝기 .9", "—"),
    ("시트", "판 #1a1a1a · 위 테 1px · 안쪽 8 · 16 · 16px · 2단 머리 9px / 17px 세리프 · 칸 사이 13px", "고른 칸 = 흰 테 #eeeeee(밝게 #202020) · 라벨 9px", "오름 450ms (0.05, 0.7, 0.1, 1) · 내림 300ms (0.3, 0, 0.8, 0.15) · 동작 줄이기 = 150ms 투명도"),
    ("정리 줄", "57px(72dp) · 손잡이 38×46 · 표지 32×43 · ⋮ 38×46 · 행 사이 4px", "꺼진 메뉴 줄 .38", "열릴 때 행 200ms 5px 위로 + 페이드, 30ms 간격(최대 6)"),
    ("큰 숫자(머리 셈)", "가는 세리프(굵기 200) 26px · 금 #C2AE98 / #76685A · 라벨 10px · 세는 말 9.5px", "—", "값이 바뀔 때만 200ms 위아래로(늘면 ↑, 줄면 ↓) · 동작 줄이기 = 즉시"),
    ("판 메뉴", "폭 176px · 안쪽 4px · 줄 38px(앱 48dp) · 그림자 0 14 30 .5", "꺼짐 .38", "150ms 4px 내려오며 페이드"),
    ("괘선 알림", "높이 ≥ 38px · 위 · 아래 1px(양 끝 옅게) + 가운데 마름모 5px · 글 11.5px", "「되돌리기」 먹 알약 38px", "오름 6px 200ms · 괘선 300ms (0.2, 0, 0, 1) · 글 150ms 뒤 · 되돌리기가 있는 알림은 앱처럼 길게(10초)"),
    ("펼친 요약 판", "rgba(26,26,26,.72) + 1px 테 · 제목 세리프 17px · 수 금 26px · ◆ 줄 38px · 바로 가기 줄 38px", "지금 = ▶ 6px + 띠 3px #8FB2F2 + 면 #283152 + 굵게", "지금 표시 300ms (0.05, 0.7, 0.1, 1)로 옮겨 감 · 동작 줄이기 = 즉시"),
]


# ═══════════════════════════ 서재 ═══════════════════════════
RECENT = "p1"
BOOKS = [  # 즐겨찾기가 맨 앞, 그다음 홈 순서 — 사무소 즐겨찾기 넷과 같은 세계(진행 중 5 · 보관 1)
    {"id": "p1", "t": "은빛 궁전의 밤", "k": "palace", "d": "오늘 9:41", "fav": True, "arch": False},
    {"id": "p2", "t": "왕립 감찰원 기록", "k": "archive", "d": "어제 23:12", "fav": True, "arch": False},
    {"id": "p3", "t": "동쪽 회랑의 편지", "k": "letters", "d": "12월 14일", "fav": True, "arch": False},
    {"id": "p4", "t": "실버리움 연구 노트", "k": "lab", "d": "11월 30일", "fav": True, "arch": False},
    {"id": "p5", "t": "회색 탑의 겨울", "k": "silver", "d": "11월 21일", "fav": False, "arch": False},
    {"id": "p6", "t": "유리 정원 초고", "k": "cabinet", "d": "10월 2일", "fav": False, "arch": True},
]
CW, CH_ = 80, 106


def cover(kind, w, h):
    return f'<span class="vc-1-cv">{art(kind, w, h)}</span>'


def book(b, w=CW, h=CH_, writing=False):
    st = f'<span class="vc-1-st">{ic("vc-1-starf", 10, 1.2)}</span>' if b["fav"] else ""
    wr = '<span class="vc-1-dot" style="display:inline-block;margin-left:4px;vertical-align:-1px"></span>' if writing else ""
    return (f'<div class="vc-1-bk" data-id="{b["id"]}" style="width:{w + 2}px">{cover(b["k"], w, h)}'
            f'<span class="vc-1-cp"><span class="vc-1-tl">{st}{b["t"]}{wr}</span><i>{b["d"]}</i>'
            f'<span class="vc-1-mo" data-mo aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></span></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def lib_hero(pillar=False):
    cvw = 96 if pillar else 68
    q = ('<div class="vc-1-q"><div><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>')
    return (f'<div class="vc-1-hero vc-1-tap" data-hero><div class="vc-1-r1">{cover("palace", cvw, int(cvw * 4 / 3))}'
            '<div class="vc-1-inf"><span class="vc-1-lb"><i class="vc-1-tri"></i>이어 쓰기</span><span class="vc-1-t">은빛 궁전의 밤</span>'
            '<span class="vc-1-ch"><span class="vc-1-dot"></span>2장 · 연회 다음 날</span>'
            '<span class="vc-1-me">오늘 9:41</span>' + tally(("원고", 3, "장"), ("위키", 12), cls="w s") + '</div></div>'
            + q + pill("이어 쓰기", "pr", icon="quill", cls="wd") + "</div>")


def lib_head(tab=0, active=5, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="vc-1-hd"><h3>{t}</h3><span class="vc-1-ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div>'


def lib_top():
    return top("서재", small="CIVILIGHT", lead="menu", right=("vc-1-fopen",))


def lib_counts(a=5, rr=1):
    return tally(("진행 중", a, "", "act"), ("보관", rr, "", "arc"))


def library_body(tab=0, extra=""):
    return ('<div class="v4-v v4-s">' + lib_top() + '<div class="vc-1-lsc">' + lib_counts()
            + lib_hero() + lib_head(tab) + f'<div class="vc-1-shelf">{shelf_books(tab)}</div></div>'
            + pill("새 프로젝트", "pr", icon="plus", cls="vc-1-fab") + extra + "</div>")


def lib_menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(r("즐겨찾기 해제" if fav else "즐겨찾기에 추가", icon=("vc-1-starf" if fav else "vc-1-staro"), attrs='data-act="fav"'))
    rows.append(r("이름 · 소개 수정", icon="vc-1-edit", attrs='data-act="ren"'))
    rows.append(r("파일로 내보내기", icon="vc-1-export", attrs='data-act="exp"'))
    if not archived:
        rows.append(r("보관", icon="vc-1-arch", attrs='data-act="arc"'))
    else:
        rows.append(r("되돌리기", icon="vc-1-unarch", attrs='data-act="res"'))
        rows.append(r("삭제", icon="vc-1-del", cls="dg", attrs='data-act="del"'))
    return "".join(rows)


def lib_live():
    extra = menu_panel("", cls="vc-1-lmn") + toast("「회색 탑의 겨울」을 보관했어요", action="되돌리기", cls="vc-1-lts")
    return fig(library_body(0, extra), cls="vc-1-live vc-1-l",
               label="① 서재 — 기본 (눌러 보기)",
               sub="위 막대 2단 머리(「CIVILIGHT」 글자표 / 「서재」) · 앱 「진행 중 5 · 보관 1」을 큰 금 숫자 줄로. 이어 쓰기 = 지금 항목(마지막으로 연 프로젝트 — 의뢰 목록의 「추적 중」 ▶ 자리): 왼쪽 3dp 남청 띠 + 라벨 앞 ▶, 넓은 면은 먹 그대로. "
                   "⋮ 또는 표지를 길게 → 판 메뉴 150ms. 「보관」 → 책이 빠지고 숫자 진행 중 5 → 4(아래로) · 보관 1 → 2(위로)가 미끄러지며(vc.count) 괘선 알림 + 「되돌리기」. 「보관 1 ›」 → 같은 자리에 보관 책장(표지가 30ms 간격으로 차례로 놓임 — vc.rows).",
               tag="(새 효과) 숫자 미끄러짐 · 행 차례")


def lib_drawer():
    return rpl(fig(library_body(0, dim("vc-1-in") + main_panel("서재", go=True)), cls="vc-1-l",
                   label="② 서재 패널 — 지금 = ▶ + 남청 띠 (메뉴)",
                   sub="≡ 로 여는 앱 패널(폭 240px = 304dp, 판 #1a1a1a + 오른쪽 1px 테). 「Civilight」 세리프 17px + 앱 짧은 금 선 · 행 46px(산세리프, 테 없는 평행). 지금 있는 곳(서재)만 ▶ 6px + 왼쪽 3dp 남청 띠 + 남청 면 + 굵게(앱 보라 막대 자리). "
                       "패널이 왼쪽에서 300ms에 들어오고 위 네 줄이 차례로 놓인다. 순서 · 글 · 끝 숫자 · 구분선 · 아래로 내린 두 줄은 앱 그대로(ProjectPanel.kt 206–249).",
                   tag="(새 효과) 행 차례"))


def lib_sheet():
    sheet = ('<div class="v4-pn v4-sheet vc-1-sh vc-1-in"><span class="hdl"></span>' + sheet_head("서재", "새 프로젝트")
             + '<div class="vc-1-fl"><div class="v4-in on"><span class="lb">제목</span>은빛<span class="cur"></span></div>'
             + '<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + "</div></div>")
    return rpl(fig(library_body(0, dim("vc-1-in") + sheet), cls="vc-1-l",
                   label="③ 「새 프로젝트」 시트 — 입력 중",
                   sub="떠 있는 아이보리 「새 프로젝트」(44px = 56dp)를 누르면. 2단 머리 「서재 / 새 프로젝트」(띠 없음). 제목 칸에 「은빛」 입력 중(흰 테 · 라벨 흰 9px), 둘째 칸은 비어 라벨이 칸 안 회색. "
                       "만들기는 늘 켜짐(앱 그대로 — 제목이 비어도 만들 수 있음). 오름 450ms.",
                   tag="(새 효과) 시트 곡선 토큰"))


def lib_menu():
    mn = menu_panel(lib_menu_rows(archived=True), cls="vc-1-in", style="left:13px;top:330px")
    return rpl(fig(library_body(1, mn).replace('<div class="vc-1-shelf">', '<div class="vc-1-shelf vc-1-go">', 1), cls="vc-1-l",
                   label="④ 「보관 1 ›」 → 보관 책장 · 보관한 책의 ⋮ 메뉴",
                   sub="머리가 「보관」 + 「진행 중 5 ›」로 바뀌고 표지가 차례로 놓인다. 보관한 책 메뉴 = 이름 · 소개 수정 · 파일로 내보내기 · 되돌리기 · 삭제(붉은 글 #F2B8B5 — 칠하지 않음). "
                       "줄 38px(앱 메뉴 48dp), 판 #1a1a1a + 1px 테 + 그림자. 즐겨찾기 줄은 보관한 책에 없다(앱 그대로).",
                   tag="(새 효과) 행 차례"))


def lib_delete():
    d = ('<div class="v4-pn v4-dlg vc-1-dlg vc-1-in">' + band("「유리 정원 초고」를 삭제할까요?", sm=True)
         + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n'
           '남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
         + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + "</div></div>")
    return rpl(fig(library_body(1, dim("vc-1-in") + d), cls="vc-1-l",
                   label="⑤ 영구 삭제 확인 창 — 붓질 띠는 여기 한 곳",
                   sub="보관 책장 ⋮ › 삭제. 판 #1a1a1a + 1px 테 + 그림자 · 제목 뒤 남청 붓질 띠 15px(이 변형에서 띠가 나오는 유일한 자리). 단추는 앱 자리 그대로 오른쪽 아래 「취소」 · 「영구 삭제」 — 위험 = 먹 알약 + 붉은 글. "
                       "창 300ms 0.96 → 1배 + 페이드, 닫힘 150ms 투명도(vc.dialog). 글은 앱 그대로(Library.kt 396–404).",
                   tag="(새 효과) 창 곡선 토큰"))


def lib_empty():
    acts = '<div class="v4-acts">' + pill("새 프로젝트", "pr", cls="wd") + pill("예시 세계 만들기", cls="wd") + "</div>"
    body = ('<div class="v4-v v4-s">' + lib_top()
            + '<div class="vc-1-first">' + empty(
                "첫 세계를 만들어 보세요",
                "프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>"
                "처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.", acts)
            + "</div></div>")
    return fig(body, cls="vc-1-l", label="⑥ 빈 서재 — 첫 실행",
               sub="앱 EmptyState 그대로 = 명조 제목 16px + 안내 11px + 두 단추(그림 없음). 셀 것이 없어 숫자 줄도 없다(앱: 진행 중 + 보관 > 0일 때만). 떠 있는 「새 프로젝트」는 앱처럼 없다.")


def lib_light():
    mn = menu_panel(lib_menu_rows(fav=True), cls="vc-1-in", style="left:13px;top:372px")
    return rpl(fig(library_body(0, mn), dark=False, cls="vc-1-l",
                   label="⑦ 밝게 — 메뉴 열린 모습",
                   sub="앱 바탕 #F9F9F9 · 행 · 판 #FFFFFF + 1px rgba(0,0,0,.12) · 3단 글 #6b6b6b(4.9:1). 이어 쓰기 띠 = #3A4A8C, ▶ 같은 색. 금 숫자 = #76685A, 별 · 쓰는 중 점 · 인용 금 선 = 앱 밝은 금. "
                       "아이보리 주 단추는 바탕과 붙어 먹 알약 + 아이보리 글로 뒤집음(키트 그대로)."))


def lib_wide():
    order = [b for b in BOOKS if not b["arch"]]
    grid = "".join(book(b, 85, 113, writing=(b["id"] == RECENT)) for b in order)
    pil = ('<div class="vc-1-pil">' + top("서재", small="CIVILIGHT", lead="menu") + lib_counts() + lib_hero(pillar=True) + "</div>")
    rc = ('<div class="vc-1-rc2"><div class="vc-1-tools"><span class="v4-x" style="color:var(--v4-t2)">' + ic("vc-1-fopen", 18, 1.5) + "</span></div>"
          + lib_head(0) + f'<div class="vc-1-grid">{grid}</div>'
          + pill("새 프로젝트", "pr", icon="plus", cls="vc-1-fab", attrs='style="right:16px;bottom:16px"') + "</div>")
    body = '<div class="v4-v v4-s">' + pil + rc + "</div>"
    return wfig(body, cls="vc-1-l", label="⑧ 펼친 화면(폴드8 안쪽) — 왼쪽 기둥 + 오른쪽 격자",
                sub="앱 그대로 왼쪽 기둥(300dp — ≡ · 2단 머리 · 큰 숫자 줄 · 이어 쓰기가 높이를 다 씀) + 오른쪽(파일 열기 · 「진행 중」 머리 · 112dp 격자 3열). 격자에는 이어 쓰는 작품도 들어가 「쓰는 중」 점이 보인다. 구분은 1px 선 하나.")


LIB_ART = {b["k"]: art(b["k"], CW, CH_) for b in BOOKS}
LIB_IC = {k: ic(k, 17, 1.5) for k in ("vc-1-staro", "vc-1-starf", "vc-1-edit", "vc-1-export", "vc-1-arch", "vc-1-unarch", "vc-1-del")}
LIB_IC["more"] = ic("v4_more", 16, 1.6)
LIB_IC["chev"] = ic("chevr", 13, 1.6)
LIB_IC["sm"] = ic("vc-1-starf", 10, 1.2)

LIB_JS = ("<script>(()=>{\nconst ART=" + json.dumps(LIB_ART, ensure_ascii=False) + ",IC=" + json.dumps(LIB_IC, ensure_ascii=False)
          + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
const go=()=>document.querySelectorAll('.pf.vc-1-l.vc-1-live .ph').forEach(ph=>{
  const S=ph.querySelector('.v4-s'), sh=ph.querySelector('.vc-1-shelf'), hd=ph.querySelector('.vc-1-hd'),
        mn=ph.querySelector('.vc-1-lmn'), ts=ph.querySelector('.vc-1-lts'), hero=ph.querySelector('[data-hero]'),
        ca=ph.querySelector('[data-cnt=act]'), cr=ph.querySelector('[data-cnt=arc]');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null;
  const li=(act,label,icon,cls='')=>`<div class="vc-1-r ${cls}" data-act="${act}"><span class="ico">${IC[icon]}</span><span class="tx"><b>${label}</b></span></div>`;
  const bk=b=>`<div class="vc-1-bk" data-id="${b.id}" style="width:82px"><span class="vc-1-cv">${ART[b.k]}</span><span class="vc-1-cp"><span class="vc-1-tl">${b.fav?`<span class="vc-1-st">${IC.sm}</span>`:''}${b.t}</span><i>${b.d}</i><span class="vc-1-mo" data-mo aria-label="메뉴">${IC.more}</span></span></div>`;
  const render=(stagger)=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    VC1.bump(ca,act.length); VC1.bump(cr,arc.length);
    hd.innerHTML=`<h3>${tab?'보관':'진행 중'}</h3><span class="vc-1-ac" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;
    sh.innerHTML=list.length?list.map(bk).join(''):(tab
      ?'<div class="vc-1-lempty"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요.</span></div>'
      :'<div class="vc-1-lempty"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</span></div>');
    if(stagger) VC1.stag(sh);
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.v4-pill');p.style.display=act?'':'none';ts.classList.add('on');VC1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},act?10000:4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'vc-1-starf':'vc-1-staro'))+li('ren','이름 · 소개 수정','vc-1-edit')+li('exp','파일로 내보내기','vc-1-export')
      +(b.arch?li('res','되돌리기','vc-1-unarch')+li('del','삭제','vc-1-del','dg'):li('arc','보관','vc-1-arch'));
    mn.classList.add('on'); VC1.replay(mn);
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k, left=(r.left-s.left)/k;
    if(top+h>612) top=(r.top-s.top)/k-h;
    mn.style.top=Math.max(78,top)+'px'; mn.style.left=Math.max(8,Math.min(left,300-184))+'px';
  };
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.vc-1-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.vc-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.vc-1-lts .v4-pill');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.vc-1-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){tab=1-tab;render(true);return;}
  });
  render();
});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>""")

LIB_REF = [
    ("바탕", "앱 먹 #111111 · 판 #1a1a1a · 밝게 앱 #F9F9F9", "남흑 5곳 — 이 변형은 앱 먹", "background #111111 / #f9f9f9"),
    ("위 막대", "≡ + 가는 세로 선 + 2단 머리 「CIVILIGHT」 / 「서재」 + 파일 열기", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "≡ · 글자표 · 파일 열기, 위 줄 고정(Library.kt 277–284)"),
    ("진행 중 · 보관 수", "큰 가는 세리프 숫자 금 26px — 바뀌면 위아래로 미끄러짐", "메뉴 평판 · 조사 3/3 · 일정 · 부동산 · 캐릭터 1/20 · 기억 금고 7/57 · 단계 카드 — 7", "「진행 중 N · 보관 M」(LibraryShelf.kt 112)"),
    ("이어 쓰기", "지금 항목: 행 면 + 왼쪽 3dp 남청 띠 + 라벨 앞 ▶ · 「원고 3장 · 위키 12」는 흰 숫자 17px · 인용 앱 금 선 · 아이보리 알약", "의뢰 목록 ▶ + 남청 띠 — 4 · 숫자 — 7", "표지 · 라벨 · 제목 · 쓰는 중 점 + 장 · 날짜 · 원고 N장 · 위키 N · 인용(2dp 금 선) · 단추(LibraryShelf.kt 253–395)"),
    ("구역 머리", "세리프 15px + 「보관 N ›」 — 띠 없음", "—(띠는 확인 창에만)", "「진행 중」 ↔ 「보관」(Library.kt 211–215)"),
    ("책장", "표지 + 1px 테 · 별 · 제목 두 줄 · 날짜 · ⋮ — 탭을 바꾸면 차례로 놓임", "—", "가로 책장 · 이어 쓰기 작품 뺌(Library.kt 319)"),
    ("메뉴", "판 + 1px 테 + 행 38px, 삭제만 붉은 글", "설정 행 · 확인 창 판 — 3+", "드롭다운(Library.kt 458–472)"),
    ("서재 패널", "판 #1a1a1a · 세리프 이름 + 앱 짧은 금 선 · 평행 46px, 지금 = ▶ + 남청 띠 + 면 + 굵게", "의뢰 목록 · 캐릭터 레일 · 일정 · 상점 탭 — 4", "일곱 자리 · 구분선 · 아래 두 줄 · 지금 = 굵게(ProjectPanel.kt 206–249, 281)"),
    ("시트", "2단 머리(띠 없음) · 흰 테 고른 칸 · 먹 | 아이보리 반반", "2단 머리 — 5", "글 · 순서(Library.kt NewProjectSheet)"),
    ("영구 삭제 확인 창", "붓질 띠 제목(이 변형의 유일한 띠) · 취소 · 영구 삭제(붉은 글) 오른쪽 아래", "확인 창 · 도움말 창 · 위험 레이더 · 모티브 · 의뢰 상세 — 5", "글 · 단추 자리(Library.kt 396–404, Common.kt 73–98)"),
    ("알림", "괘선 사이 알림 + 「되돌리기」 먹 알약", "토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "스낵바 「…를 보관했어요 · 되돌리기」"),
    ("빈 서재", "명조 제목 + 안내 + 두 단추(그림 없음)", "—(앱 EmptyState 그대로)", "FirstRun(Library.kt 418–438)"),
    ("펼친 화면", "기둥 + 격자, 구분 1px 선", "—", "기둥 300dp · 격자 112dp(Library.kt 128–130)"),
]

LIB_SPEC = [
    ("위 막대", "50px(64dp) · ≡ 38px · 세로 선 1px · 위 줄 세리프 9px 자간 .06em · 제목 세리프 15px", "—", "—"),
    ("머리 셈", "가는 세리프 26px 금 · 라벨 10px #b4b4b4 · 수 뒤 10px 띄움", "밝게 금 #76685A", "값이 바뀔 때만 200ms 위아래로"),
    ("이어 쓰기", "안쪽 10 · 10 · 10 · 14px · 띠 3px #8FB2F2 · ▶ 6×8 · 제목 세리프 16px · 수 흰 17px · 인용 세리프 11px 2줄 + 왼쪽 2px 금 선 #A08F7C · 알약 38px 꽉 참", "눌림 = 면 +8%", "—"),
    ("책 한 칸", "표지 80×106 + 1px 테 · 제목 11px 두 줄 · 날짜 9px · ⋮ 38px · 간격 11px", "길게 누르기(시스템 기본) = 메뉴", "탭 바꿈: 칸마다 200ms, 30ms 간격(최대 6)"),
    ("판 메뉴", "폭 176px · 안쪽 4px · 줄 38px · 아이콘 17px · 글 11.5px", "삭제 = 붉은 글 #F2B8B5 / #B3261E", "150ms 4px 내려오며 페이드"),
    ("패널 행", "46px · 아이콘 17px · 글 12px · 끝 수 9.5px", "지금 = ▶ + 띠 3px + 면 #283152 / #ECEEF7 + 굵게", "패널 300ms 왼쪽에서 · 위 네 줄 차례"),
    ("떠 있는 단추", "아이보리 육각 알약 44px(56dp) · 그림자 0 4 10 .45", "밝게 = 먹 알약", "—"),
    ("확인 창", "좌우 20px · 안쪽 18 · 16 · 12px · 띠 제목 15px · 본문 11px 줄 1.6", "위험 = 먹 + 붉은 글", "열림 300ms 0.96 → 1 + 페이드 · 닫힘 150ms"),
]


# ═══════════════════════════ 개요 ═══════════════════════════
# (제목, 수, 세는 말, 보조 글, 아이콘, 화살표) — 앱 categorySummary 「4명 · 마거릿 인, …」을 수와 이름으로 나눠 놓음
CATS = [
    ("원고", 3, "장", "블록 48", "pen", True),
    ("인물", 4, "명", "마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", None, "", "아직 없음", "flag", True),
    ("세력", 1, "개", "왕립 감찰원", "shield", True),
    ("장소", 2, "곳", "동쪽 회랑, 식기장", "pin", True),
    ("용어", 1, "개", "실버리움", "book", True),
    ("사건", 1, "개", "은 식기 도난", "hour", True),
    ("물건", None, "", "아직 없음", "vc-1-gem", True),
    ("추리 보드", 6, "노드", "연결 4", "nodes", True),
    ("분류 추가", None, "", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH = ("보관한 문서", 2, "개", "장 · 위키 문서", "vc-1-box", True)
CATS_EMPTY = [
    ("원고", None, "", "아직 없음", "pen", True),
    ("인물", None, "", "아직 없음", "person", True),
    ("국가", None, "", "아직 없음", "flag", True),
    ("세력", None, "", "아직 없음", "shield", True),
    ("장소", None, "", "아직 없음", "pin", True),
    ("용어", None, "", "아직 없음", "book", True),
    ("사건", None, "", "아직 없음", "hour", True),
    ("추리 보드", None, "", "문서 사이의 관계를 한눈에 봐요", "nodes", True),
    ("분류 추가", None, "", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH_EMPTY = ("보관한 문서", None, "", "없음 · 보관한 장 · 위키 문서가 여기 모여요", "vc-1-box", True)
CHAPTERS = [("1장", " · 연회", False), ("2장", " · 연회 다음 날", True), ("3장", " · 동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]


def crow(t, n, unit, sub, icon, chev=True):
    return r(t, sub, icon=icon, n=n, unit=unit, chev=chev, cls="vc-1-cr vc-1-tap")


def cats_html(cols=1, rows=None, arch=None):
    rs = [crow(*c) for c in (rows or CATS)]
    a = crow(*(arch or ARCH))
    if cols == 2:
        return f'<div class="vc-1-g2">{"".join(rs)}</div><div class="vc-1-gap"></div><div class="vc-1-g2">{a}<span></span></div>'
    return "".join(rs) + '<div class="vc-1-gap"></div>' + a


def ov_top(lead="menu", name="은빛 궁전의 밤"):
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    return (f'<div class="v4-top">{ld}<span class="tt"><small>서재</small><b class="vc-1-ovn">{name}</b></span>'
            f'<span class="vc-1-save">{ic("check", 12, 1.8)}저장됨</span></div>')


def ov_header(wide_=False, name="은빛 궁전의 밤", intro="연회 다음 날 아침, 은 식기 넷이 사라졌다.", kind="palace"):
    w = 144 if wide_ else 86
    lcls = "l vc-1-ovi" + ("" if intro != "한 줄 소개 쓰기" else " ph0")
    return ('<div class="vc-1-ohd">'
            f'<div class="vc-1-ocv">{art(kind, w, int(w * 9 / 16))}<span class="pen">{ic("pen", 10, 1.8)}</span></div>'
            f'<div class="vc-1-ott"><div class="t vc-1-ovn">{name}</div><div class="{lcls}">{intro}</div></div></div>')


def find_field(q=None, focus=False, ph="이 프로젝트 검색 · 이름 · 본문", cls=""):
    if q is not None:
        inner = f'<span class="q">{q}</span><span class="cur"></span><button type="button" class="v4-x" aria-label="지우기" style="background:none">{needle_x(15)}</button>'
    else:
        inner = f"<span>{ph}</span>"
    return f'<div class="vc-1-find{" on" if focus else ""}{" " + cls if cls else ""}">{ic("search", 15, 1.5)}{inner}</div>'


def ov_cont(wide_=False, empty_=False):
    if empty_:
        return ('<div class="vc-1-oct"><div class="k vc-1-dia">원고가 비어 있어요</div><div style="height:8px"></div>'
                + pill("첫 장 쓰기", "pr", icon="pen", cls="wd") + "</div>")
    if wide_:
        return ('<div class="vc-1-oct w"><div class="bd"><div class="k vc-1-dia">이어 쓰기 · 2장 · 연회 다음 날</div>'
                '<div class="bd2">마거릿 인 「아침에 열어 보니 식기장이 비어 있었어요.」<br>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div></div>'
                + pill("이어 쓰기", "pr", icon="pen") + "</div>")
    return ('<div class="vc-1-oct"><div class="k vc-1-dia">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="bd2">리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div>'
            + pill("이어 쓰기", "pr", icon="pen", cls="wd") + "</div>")


def ov_fab(style=""):
    return pill("새 문서", "pr", icon="plus", cls="vc-1-fab", attrs=f'style="{style}"' if style else "")


def ov_inner(extra="", body=None):
    b = body if body is not None else (ov_header() + find_field() + ov_cont() + cats_html())
    return ov_top() + f'<div class="vc-1-osc">{b}</div>' + ov_fab() + extra


def ov_body(extra="", body=None):
    return '<div class="v4-v v4-s">' + ov_inner(extra, body=body) + "</div>"


def ov_main():
    return fig(ov_body(), cls="vc-1-o", label="① 개요 — 첫 화면",
               sub="위 막대 2단 머리(「서재」 / 프로젝트 이름) + 「저장됨」. 표지 16:9 + 1px 테 + 연필 표식 · 제목 세리프 20px · 소개 11.5px(누르면 그 자리에서 고치기). 찾기 칸 42px · 이어 쓰기 판 — 앱 라벨 「이어 쓰기 · 2장 …」 앞 ◆(다음 할 일) · 블록 한 줄 · 아이보리 알약. "
                   "분류 줄 47px(60dp) = 짙은 반투명 행: 아이콘 · 이름 · 이름들 · 오른쪽 큰 흰 숫자 + 세는 말(앱 「4명 · 마거릿 인, …」을 나눠 놓음) · ›. 「아직 없음」은 숫자 없이 글만. 떠 있는 「새 문서」.")


HITS = [("실버리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", "실", False, False),
        ("은 식기 도난", "위키 · 사건 · …식기장 문틈에 실버리움 자국이 남아 있었다…", "은", True, False),
        ("2장 · 연회 다음 날", "원고 · …실버리움은 녹으면 틈으로 스며요…", "2", True, True),
        ("1장 · 연회", "원고 · …왕비가 실버리움 잔을 들어 올렸다…", "1", True, True)]


def hit_row(t, s, m, two, ch):
    cell = f'<span class="vc-1-mono{" ch" if ch else ""}">{m}</span>'
    return r(t, s, cell=cell, two=two, cls="vc-1-cr vc-1-tap")


def ov_search():
    hits = "".join(hit_row(*h) for h in HITS)
    body = ov_header() + find_field("실버", focus=True, cls="vc-1-sf") + f'<div class="vc-1-res vc-1-go">{hits}</div>'
    f = fig(ov_body(body=body), cls="vc-1-o vc-1-srch", label="② 찾기 — 결과 · 없음 · 검색 중 (아래 단추로 바꿔 보기)",
            sub="찾기 칸을 누르면 흰 테(앱 primary) + 바늘 ✕ 지우기 38px. 글자를 멈추면 0.2초 뒤 찾고, 이어 쓰기 · 분류 목록 자리에 결과(앱 그대로) — 결과 줄이 30ms 간격으로 차례로 놓인다(vc.rows). "
                "줄 왼쪽 = 첫 글자 표식 26px 1px 테(장은 좁은 칸). 결과 없음 = 명조 한 줄 + 안내(앱 EmptyState — 그림 없음). 검색 중 = 「검색 중…」 한 줄. 글쇠판은 그리지 않음.")
    f = f.replace('class="pf ', 'data-vc1auto class="pf ', 1)
    return f.replace("</figcaption>", btns('<button type="button" data-q="hit" aria-pressed="true">「실버」 결과</button>',
                                           '<button type="button" data-q="none" aria-pressed="false">「유리등」 없음</button>',
                                           '<button type="button" data-q="load" aria-pressed="false">검색 중</button>') + "</figcaption>", 1)


KIND = [("ch", "장", "pen"), ("person", "인물", "person"), ("nation", "국가", "flag"), ("faction", "세력", "shield"),
        ("place", "장소", "pin"), ("term", "용어", "book"), ("event", "사건", "hour"), ("more", "기타 ▾", "vc-1-dots")]


def _in(label, inner, data="", dd=False, ph0=True):
    d = f'<span class="vc-1-dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return (f'<div class="v4-in" {data}><span class="lb">{label}</span><span class="grow{" ph0" if ph0 else ""}">{inner}</span>{d}</div>')


def doc_sheet(sel="person", menu_open=False):
    kinds = "".join(f'<button type="button" class="vc-1-tab{" x" if k == "more" else ""}{" on" if k == sel else ""}" data-k="{k}">'
                    f'<span class="ring">{ic(i, 15, 1.5)}</span><span class="lb">{n}</span></button>' for k, n, i in KIND)
    km = ('<div class="v4-pn vc-1-mn vc-1-km' + ("" if menu_open else " vc-1-hide") + (" vc-1-in" if menu_open else "") + '">'
          + r("물건", icon="vc-1-gem", attrs='data-k="item"') + "<hr>" + r("분류 추가", icon="plus", attrs='data-k="add"') + "</div>")
    ev = sel == "event"
    name = ('<div class="v4-in on" data-f="name"><span class="lb" data-t="nl">이름</span><span class="cur"></span>'
            f'<span class="ph0" data-t="np">{"사건 이름" if ev else "인물 이름"}</span></div>')
    sub = _in("한 줄 설명 (선택)", f'<span data-t="sp">{"예: 겨울 내내 항구가 막힘" if ev else "예: 견습 항해사"}</span>', data='data-f="sub"')
    aff = (f'<div data-f="aff"{" class=vc-1-hide" if ev else ""}>' + _in('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True, ph0=False)
           + '<div class="vc-1-help vc-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ck = '<span class="vc-1-ck on" data-ck><i>✓</i>~경</span>' if ev else '<span class="vc-1-ck" data-ck><i></i>~경</span>'
    evh = (f'<div class="{"" if ev else "vc-1-hide"}" data-f="ev"><div class="vc-1-yr"><div class="v4-in"><span class="lb">시점 (선택)</span><span class="grow{" ph0" if not ev else ""}">{"312" if ev else "연도"}</span><span class="ph0">년</span></div>'
           + ck + "</div>"
           + _in("표시 텍스트 (선택)", "예: 제국력 312년 봄")
           + '<div class="vc-1-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
           + _in("상위 사건 (선택)", "없음 (단독 사건)", dd=True, ph0=False) + "</div>")
    acts = '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr", cls="vc-1-off", attrs="data-mk") + "</div>"
    return (dim("vc-1-in") + '<div class="v4-pn v4-sheet vc-1-ns vc-1-in"><span class="hdl"></span>' + sheet_head("은빛 궁전의 밤", "새 문서")
            + f'<div class="vc-1-tabs" role="tablist">{kinds}{km}</div>' + name + sub + aff + evh + acts + "</div>")


def ov_sheet():
    return rpl(fig(ov_body(extra=doc_sheet()), cls="vc-1-o vc-1-nlive", label="③ 「새 문서」 시트 — 아이콘 탭 줄 (종류를 눌러 보기)",
                   sub="2단 머리 「은빛 궁전의 밤 / 새 문서」(띠 없음). 종류 = 아이콘 탭 줄: 앱처럼 한 줄 · 칸 고르게(「기타 ▾」만 1.4배), 아이콘은 개요 분류 줄과 같은 앱 분류 아이콘, 지금 = 아이콘 둘레 1px 고리 + 글 굵게(앱: 고른 칸만 흰 면 + 테). "
                       "종류에 따라 칸이 바뀐다(앱 그대로): 장 = 「장 제목」만 · 국가 · 장소 · 용어 = 소속 없음 · 세력 = 「속한 국가」 + 안내 · 사건 = 시점 · 표시 텍스트 · 상위 사건. 「기타 ▾」 = 사용자 분류(물건) + 「분류 추가」 메뉴(150ms). "
                       "이름이 비면 「만들기」 꺼짐(.38, 장은 켜짐). ~경 체크 = 앱 보라.",
                   tag="(새 효과) 시트 곡선 토큰"))


def ov_delete():
    rows = CATS[4:]
    body = '<div style="margin-top:-6px">' + cats_html(rows=rows) + "</div>"
    d = ('<div class="v4-pn v4-dlg vc-1-dlg vc-1-in">' + band("「물건」 분류를 삭제할까요?", sm=True)
         + '<p class="d">비어 있는 분류라 이름과 아이콘만 삭제돼요.</p>'
         + '<div class="v4-acts">' + pill("취소") + pill("삭제", "dg") + "</div></div>")
    return rpl(fig(ov_body(extra=dim("vc-1-in") + d, body=body), cls="vc-1-o", label="④ 분류 삭제 확인 창",
                   sub="사용자 분류 「물건」을 길게 → 분류 편집 › 분류 삭제 → 이 창(Overview.kt 683–686). 판 + 붓질 띠 제목 + 본문 한 줄 · 오른쪽 아래 취소 · 삭제(먹 + 붉은 글). "
                       "문서가 있는 분류는 지울 수 없어 괘선 알림 「문서가 있는 분류는 삭제할 수 없어요」가 뜬다. 뒤 목록 = 내린 모습(세력 1개 … 추리 보드 6 노드).",
                   tag="(새 효과) 창 곡선 토큰"))


def project_panel(perm=False, go=False):
    items = [("vc-1-dash", "개요", True, ""), ("pen", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("vc-1-staro", "즐겨찾기", False, "2")]
    it = "".join(r(n, icon=i, end=tr, cls="on" if on else "") for i, n, on, tr in items)
    ch = "".join(f'<div class="vc-1-pd vc-1-tap"><span class="t"><em>{a}</em>{b[3:]}</span>{"<span class=vc-1-dot></span>" if w else ""}</div>'
                 for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="vc-1-pd vc-1-tap"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="vc-1-sq"><span aria-label="서재">{ic("book", 18, 1.5)}</span><span aria-label="프로젝트 설정">{ic("vc-1-tune", 18, 1.5)}</span>'
          f'<span class="mk" aria-label="즐겨찾기 해제">{ic("vc-1-starf", 18, 1.5)}</span></div>')
    cls = "vc-1-pn vc-1-flat perm" if perm else "v4-pn v4-drw vc-1-pn vc-1-flat vc-1-pp vc-1-in"
    return (f'<div class="{cls}"><div class="nm">은빛 궁전의 밤</div><div class="ln"></div>'
            + sq + find_field(ph="이 프로젝트 검색") + f'<div class="{"vc-1-go" if go else ""}">{it}</div>'
            + f'<div class="vc-1-ps"><div class="vc-1-pl">장</div>{ch}<div class="vc-1-pl">최근 위키 문서</div>{dc}</div>'
            + r("앱 설정", icon="vc-1-tune") + "</div>")


def ov_panel():
    return rpl(fig(ov_body(extra=dim("vc-1-in") + project_panel(go=True)), cls="vc-1-o", label="⑤ ≡ → 프로젝트 패널",
                   sub="판 #1a1a1a + 오른쪽 1px 테 · 세리프 프로젝트 이름 17px + 앱 짧은 금 선 38px. 정사각 단추 셋 38px(서재 · 프로젝트 설정 · 즐겨찾기 — 켜진 별은 앱 금) · 「이 프로젝트 검색」 · "
                       "개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 2(평행 46px — 지금 「개요」 = ▶ + 남청 띠 + 면 + 굵게, 차례로 놓임) · 「장」(장 번호 = 앱 금 · 쓰는 중 점) · 「최근 위키 문서」(그 사이만 스크롤 — 줄 38px = 앱 48dp) · 아래 끝 「앱 설정」.",
                   tag="(새 효과) 행 차례"))


def ov_empty():
    body = (ov_header(name="새 프로젝트", intro="한 줄 소개 쓰기", kind="silver") + find_field() + ov_cont(empty_=True)
            + cats_html(rows=CATS_EMPTY, arch=ARCH_EMPTY))
    ts = toast("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", action="즐겨찾기", cls="vc-1-in", style="bottom:72px")
    inner = ov_top(name="새 프로젝트") + f'<div class="vc-1-osc">{body}</div>' + ov_fab() + ts
    return rpl(fig('<div class="v4-v v4-s">' + inner + "</div>", cls="vc-1-o", label="⑥ 빈 상태 — 사무소 「+」로 막 만든 프로젝트",
                   sub="앱 그대로: 소개가 비면 회색 「한 줄 소개 쓰기」, 이어 쓰기 자리 = ◆ 「원고가 비어 있어요」 + 「첫 장 쓰기」, 분류는 모두 「아직 없음」 — 셀 것이 없으니 큰 숫자가 하나도 없다(숫자는 앱에 수가 있을 때만). "
                       "처음 열 때 괘선 알림 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」 + 「즐겨찾기」(Overview.kt 179–183 — 누르면 즐겨찾기 켜짐). 그림은 더하지 않았다.",
                   tag="(새 효과) 괘선 그어짐"))


def ov_light():
    rows = CATS[3:]
    body = '<div style="margin-top:-16px">' + cats_html(rows=rows) + "</div>"
    return fig(ov_body(body=body), dark=False, cls="vc-1-o", label="⑦ 밝게 — 분류 목록 끝",
               sub="목록을 끝까지 내린 모습: 세력 · 장소 · 용어 · 사건 · 물건(사용자 분류) · 추리 보드 · 「분류 추가」(화살표 없음) · 한 칸 띄우고 「보관한 문서」. "
                   "밝게 = 앱 바탕 #F9F9F9 + 흰 행 + 1px rgba(0,0,0,.12) · 줄 안 숫자 #202020 가는 세리프 · 세는 말 #6b6b6b · 먹 알약.")


def ov_wide():
    content = ('<div class="vc-1-wc">' + ov_top(lead=None)
               + '<div class="vc-1-osc">' + ov_header(True) + find_field() + ov_cont(True) + cats_html(2) + "</div>"
               + ov_fab("right:16px;bottom:14px") + "</div>")
    body = '<div class="v4-v v4-s">' + project_panel(perm=True) + content + "</div>"
    return wfig(body, cls="vc-1-o", label="⑧ 펼친 화면(폴드8 안쪽) — 패널 늘 보임 + 두 칸 격자",
                sub="앱 그대로 넓은 화면에서는 프로젝트 패널이 늘 보이고(지금 「개요」 = ▶ + 남청 띠) 위 막대에 ≡가 없다. 표지 192dp · 이어 쓰기는 ◆ 라벨 + 블록 두 줄 + 단추 오른쪽 · 분류 목록 두 칸 격자(「보관한 문서」는 반 칸) — 숫자 열이 두 줄로 나란히 맞는다.")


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
const go=()=>{
document.querySelectorAll('.pf.vc-1-nlive .ph').forEach(ph=>{
  const sh=ph.querySelector('.vc-1-ns'), menu=sh.querySelector('.vc-1-km'), more=sh.querySelector('.vc-1-tab[data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.vc-1-tab').forEach(p=>p.classList.toggle('on',p.dataset.k===k||(k==='item'&&p===more)));
    more.querySelector('.lb').textContent=(k==='item'?'물건':'기타')+' ▾';
    {const it=menu.querySelector('[data-k=item]');let e=it.querySelector('.end');if(!e){e=document.createElement('span');e.className='end';it.appendChild(e);}e.textContent=k==='item'?'✓':'';}
    t('nl').textContent=c.nl;t('np').textContent=c.np;t('sp').textContent=c.sp||'';
    f('sub').classList.toggle('vc-1-hide',!c.sub);f('aff').classList.toggle('vc-1-hide',!c.aff);f('ev').classList.toggle('vc-1-hide',!c.ev);
    f('fh').classList.toggle('vc-1-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('vc-1-off',!c.mk);sh.scrollTop=0;};
  sh.addEventListener('click',e=>{
    const ck=e.target.closest('[data-ck]'); if(ck){ck.classList.toggle('on');ck.querySelector('i').textContent=ck.classList.contains('on')?'✓':'';return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.add('vc-1-hide');return;}
    const k=p.dataset.k;
    if(k==='more'){const hid=menu.classList.toggle('vc-1-hide');if(!hid)VC1.replay(menu);return;}
    menu.classList.add('vc-1-hide');
    if(k==='add')return;
    pick(k);
  });
});
document.querySelectorAll('.pf.vc-1-srch').forEach(fg=>{
  const ph=fg.querySelector('.ph'), res=ph.querySelector('.vc-1-res'), qx=ph.querySelector('.vc-1-sf .q'), hit=res.innerHTML;
  const S={hit:['실버',hit],
    none:['유리등','<div class="vc-1-noh">'+__EMPTY__+'</div>'],
    load:['실버리','<div class="vc-1-loading">검색 중…</div>']};
  fg.querySelectorAll('[data-q]').forEach(b=>b.addEventListener('click',()=>{const s=S[b.dataset.q];qx.textContent=s[0];res.innerHTML=s[1];
    if(b.dataset.q==='hit')VC1.stag(res);
    fg.querySelectorAll('[data-q]').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));}));
});};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>"""
OV_JS = OV_JS.replace("__EMPTY__", json.dumps(empty("「유리등」에 맞는 문서가 없어요",
                                                    "이름이나 본문의 다른 단어로 검색해 보세요. 보관한 문서는 검색하지 않아요."), ensure_ascii=False))

OV_REF = [
    ("위 막대", "≡ · 2단 머리(위 줄 「서재」 = 상위 화면 / 프로젝트 이름) · 「저장됨」", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "≡ · 프로젝트 이름 · 저장 상태(Overview.kt 193–197)"),
    ("표지 · 제목 · 소개", "16:9 그림 + 1px 테 + 연필 · 세리프 20px · 회색 11.5px", "—", "112dp(펼침 192dp) · 그 자리에서 고치기 · 빈 소개 「한 줄 소개 쓰기」(361–371)"),
    ("찾기", "짙은 칸 + 1px 테 42px, 고른 칸 = 흰 테 · 바늘 ✕", "바늘 ✕ — 3+", "「이 프로젝트 검색 · 이름 · 본문」 · 검색 중… · 없음(248, 324–331)"),
    ("이어 쓰기", "행 면 판 · 라벨 앞 ◆(다음 할 일) · 블록 한 줄 · 아이보리 알약", "◆: 조사 목록 · 일정 Progress · 확률 창 · 의뢰 할 일 — 4", "「이어 쓰기 · 장」 · 블록 1줄(펼침 2줄) · 비면 「원고가 비어 있어요」 · 「첫 장 쓰기」(511–525)"),
    ("분류 목록", "짙은 반투명 행 47px · 오른쪽 큰 흰 숫자 + 세는 말 · 이름들은 보조 줄", "짙은 행 — 3 · 큰 가는 숫자: 조사 3/3 · 일정 · 캐릭터 1/20 … — 7", "원고 · 분류들 · 추리 보드 · 분류 추가 · 보관한 문서 · 글(categorySummary) · 펼침 2칸(602–660)"),
    ("새 문서 시트", "2단 머리 · 아이콘 탭 줄 한 줄(지금 = 1px 고리 + 굵게) · 짙은 입력칸 · 취소 | 만들기", "아이콘 탭 줄 지금 = 고리: 설정 · 의뢰 · 캐릭터 — 3", "종류 한 줄 · 종류별 칸 · 「기타 ▾」 · 만들기 꺼짐(core/ui NewDocSheet.kt 342–410)"),
    ("확인 창", "붓질 띠 제목 · 붉은 글 먹 알약 오른쪽 아래", "확인 창 — 5", "글 · 단추 자리(683–686)"),
    ("알림", "괘선 사이 알림 + 「즐겨찾기」 먹 알약", "괘선 알림 — 4", "「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」 + 동작(179–183)"),
    ("패널", "판 · 세리프 이름 + 앱 짧은 금 선 · 1px 정사각 단추 셋 · 평행 46px, 지금 = ▶ + 남청 띠 + 면", "지금 항목 남청 — 4", "구성 · 순서 · 장 번호 금 · 쓰는 중 구슬(ProjectPanel.kt 101–200)"),
    ("상태 표식", "쓰는 중 점 · 켜진 별 · 장 번호 · 짧은 선 = 앱 금, ~경 체크 = 앱 보라", "—", "WritingOrb · mark · accent"),
]

OV_SPEC = [
    ("찾기 칸", "42px · 1px 테 · 속 #161616 / #FFFFFF · 글 11.5px · ✕ 38px", "고른 칸 = 흰 테 #eeeeee / #202020 · 커서 1×14px", "—"),
    ("분류 줄", "47px(60dp) · 1px 테 · 아이콘 17px · 제목 12px 500 · 보조 9.5px · 수 가는 세리프 20px 흰 + 세는 말 9.5px · › 15px", "눌림 = 면 +8%", "—"),
    ("이어 쓰기 판", "안쪽 9 · 10px · ◆ 5px #b4b4b4 · 라벨 10.5px · 블록 11px 한 줄 · 알약 38px 꽉 참", "—", "—"),
    ("아이콘 탭 줄", "한 줄 · 칸 고르게(기타 1.4배) · 높이 46px · 아이콘 15px · 고리 26px · 글 10px", "지금 = 1px 고리 #eeeeee + 글 굵게 #eeeeee · 나머지 #b4b4b4", "고리 150ms 페이드"),
    ("체크(~경)", "15px 칸 · 1.5px 테", "켜짐 = 앱 보라 #C4B8F4 / #4B3AA6 + ✓", "즉시"),
    ("패널 행", "46px · 아이콘 17px · 글 12px · 장 · 최근 줄 38px · 작은 머리 세리프 9.5px", "지금 = ▶ + 띠 3px + 면 + 굵게", "패널 300ms · 다섯 줄 차례"),
    ("결과 줄", "47px · 첫 글자 표식 26px(장 22px) · 보조 두 줄까지", "—", "결과가 올 때 차례로(최대 6)"),
]


# ═══════════════════════════ 검토 ═══════════════════════════
HOME_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 서재 · ‹ › · 알약 38px(48dp) · 「+」 50px · 정리 줄 57px · ⋮ 38×46 · 메뉴 줄 38px", "메뉴 줄 38px = 앱 48dp(목록 하한 46px보다 낮음 — 앱 그대로)"),
    ("사용성", "글 · 대비", "제목 19px · 소개 11px · 날짜 9.5px. 먹 위 날짜 #a9a9b3 약 8:1 · 남청 면 위 흰 글 약 11:1. 빛 위는 측정 못 함(글 자리는 빛 고리 아래 어두운 곳 + 그림자)", "—"),
    ("사용성", "흐름 · 손가락 자리", "위 아이콘 · 아래 ‹ 열기 › · 길게 = 정리 · 끝 칸 「+」 앱 그대로", "부제 「즐겨찾기 N개」만 위 막대 → 목록 위 숫자 줄"),
    ("사용성", "동작 줄이기", "행 차례 · 숫자 미끄러짐 · 괘선 · 지금 표시 이동 = 즉시, 시트 · 알림 = 150ms 투명도, 녹는 전환 = 150ms 교차 페이드", "body.rm · prefers-reduced-motion"),
    ("난잡함", "장식 종류(한 화면)", "① 알약 · 고리 = 2 / 정리: 행 · 큰 숫자 · 괘선 알림 = 3 / 펼침: ▶ 띠 · 큰 숫자 · ◆ · 알약 = 4", "본문 영역 장식 없음"),
    ("난잡함", "금 · 남청 · 보라", "금: 정리 숫자 1 · 펼침 숫자 2 / 남청: 펼침 지금 2(패널 · 바로 가기) / 보라: 0", "모래시계 빛 · 바로 가기 점은 앱 효과 색"),
]
LIB_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 파일 열기 · ⋮ · 「보관 1 ›」 38px · 패널 행 46px · 메뉴 줄 38px · 떠 있는 단추 44px", "메뉴 줄 = 앱 48dp"),
    ("사용성", "글 · 대비", "본문 11–12px · 보조 9–9.5px · 제목 15–17px. 먹 위 #eeeeee 약 16:1 · 보조 #8c8c94 약 5.6:1 · 밝게 #6b6b6b 4.9:1", "남청 면 위에는 3단 글을 두지 않음"),
    ("사용성", "흐름", "요소 · 순서 · 글 앱 그대로(글자표 + 큰 제목 「서재」만 2단 머리로 합침 — v4_library와 같음)", "—"),
    ("사용성", "위험 단추", "「영구 삭제」 오른쪽 아래 · 칠하지 않은 붉은 글", "앱 자리 그대로"),
    ("난잡함", "장식 종류", "2단 머리 · 큰 숫자 · ▶ 띠(이어 쓰기 1) · 알약 = 4. 책장 · 메뉴에는 없음", "붓질 띠는 확인 창 ⑤에만"),
    ("난잡함", "금 · 남청 · 보라", "금: 머리 숫자 2 + 별 4 + 쓰는 중 점 1 + 인용 선 1(앱 표식) / 남청: 이어 쓰기 띠 1(패널을 열면 +1) / 보라: 0", "별 · 점 · 인용 선은 앱 상태 · 앱 금"),
]
OV_REVIEW = [
    ("사용성", "누르는 크기", "≡ · ✕ · 정사각 단추 38px · 분류 줄 47px · 패널 행 46px · 알약 38px · 장 · 최근 줄 38px", "아이콘 탭 칸 폭 31px(= 앱 40dp, 48dp 미달 — 앱 그대로), 높이 46px"),
    ("사용성", "글 · 대비", "분류 제목 12px · 보조 9.5px · 수 20px · 탭 글 10px · 제목 20px", "보조 #8c8c94 먹 위 약 5.6:1"),
    ("사용성", "흐름", "찾기 · 이어 쓰기 · 분류 · 새 문서 · 패널 · 확인 창 · 알림 순서 · 글 앱 그대로. 종류 칸도 앱처럼 한 줄(흐름 변경 없음)", "분류 줄 글은 수와 이름으로 나눠 놓음(글은 같음)"),
    ("사용성", "끔 · 오류 · 빈 상태", "만들기 꺼짐 .38 · 확인 창 붉은 글 · 지울 수 없는 분류 알림 · 빈 프로젝트(숫자 없음)", "—"),
    ("난잡함", "장식 종류", "2단 머리 · ◆ · 큰 숫자(줄마다 흰 1) · 알약 = 4. 분류 줄에 테 · 띠 없음", "숫자 열이 오른쪽 한 줄로 맞아 표처럼 읽힘"),
    ("난잡함", "금 · 남청 · 보라", "금: 0(개요 본문) — 패널을 열면 짧은 선 · 장 번호 · 별 / 남청: 패널 지금 1 / 보라: 시트 체크 1", "줄 안 숫자를 금으로 하면 한 화면 금 8곳 → 흰색으로 정함"),
]


def notes(ref, spec, review, js, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>'
            + ref_table(ref, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))
            + '<h3 style="margin-top:18px">사양 — Compose로 옮길 값(폭 300px = 380dp, ×0.79)</h3>'
            + ref_table(spec, head=("부품", "크기 · 간격 · 글", "상태(눌림 · 고름 · 끔 · 포커스)", "움직임(ms · 이징)"))
            + '<h3 style="margin-top:18px">검토 — 사용성 · 난잡함</h3>' + ref_table(review, head=("갈래", "항목", "결과", "비고")) + extra + js)


SECTIONS = [
    {"id": "vc-home", "nav": "사무소", "title": "사무소 — 앱 무대 원본 그대로, 목록 · 숫자는 정리와 펼친 화면에",
     "lede": "무대는 앱 효과 원본(실시간 유리 모래시계 · 넘기면 빛 색 · 끝 칸 빛 꺼짐 · 「열기」 녹아 덮음)을 앱 먹 바탕 그대로 띄웠다. 전체 화면 배치는 막대 · 목록이 없는 앱 화면이라 얇은 층(아이보리 알약 · 1px 고리 ‹ ›)만 바꿨고, "
             "이 변형의 문법(짙은 행 · 지금 ▶ 띠 · 큰 숫자 · ◆)은 사무소 정리와 펼친 화면에서 나온다. 구성 · 글 · 순서는 Home.kt · HomeArrange.kt 그대로.",
     "items": [home_live(), home_sheet(), home_arrange(), home_removed(), home_empty(), home_light(), home_wide()],
     "notes": notes(HOME_REF, HOME_SPEC, HOME_REVIEW, HOME_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 사무소 정리의 부제 「즐겨찾기 N개」를 위 막대에서 목록 위 큰 숫자 줄로 옮김. ② 끝 칸 「+」를 둥근 흰 단추 대신 1px 고리 단추로(크기 · 자리 그대로). '
                    '③ 펼친 요약 판의 「원고 N장 · 위키 N」을 메타 줄에서 큰 숫자 줄로, 「최근에 쓴 곳」 줄 아이콘(EditNote)을 ◆로. ④ 시트 제목 위 줄 「사무소」(연 화면 이름 — 앱 시트에는 제목만).</p>')},
    {"id": "vc-library", "nav": "서재", "title": "서재 — 금 숫자 머리 · 이어 쓰기 = 지금 항목 · 띠는 확인 창에만",
     "lede": "v4_library 견본의 구성 · 글 · 눌러 보기를 그대로 두고 변형 C로 겉을 바꿨다: 앱 먹 바탕, 「진행 중 · 보관」 큰 금 숫자(바뀌면 미끄러짐), 이어 쓰기 카드 = 지금 항목(▶ + 남청 띠), 구역 머리는 띠 없이 세리프만, 붓질 띠는 영구 삭제 확인 창 한 곳. "
             "예시 세계는 사무소와 같다(진행 중 5 · 보관 1 · 즐겨찾기 4).",
     "items": [lib_live(), lib_drawer(), lib_sheet(), lib_menu(), lib_delete(), lib_empty(), lib_light(), lib_wide()],
     "notes": notes(LIB_REF, LIB_SPEC, LIB_REVIEW, LIB_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 글자표와 큰 제목 「서재」를 2단 머리 하나로(v4 견본과 같음), 「진행 중 N · 보관 M」은 큰 숫자 줄로. '
                    '② 이어 쓰기 카드에 지금 항목 표시(▶ + 왼쪽 띠) — 앱에는 없는 표식이지만 「마지막으로 연 프로젝트」라는 앱 상태를 그대로 가리킴. ③ 이어 쓰기 메타 「원고 3장 · 위키 12」를 흰 숫자 줄로.</p>')},
    {"id": "vc-overview", "nav": "개요", "title": "개요 — 분류 줄 끝 숫자 열 · ◆ 다음 할 일 · 아이콘 탭 줄 시트",
     "lede": "프로젝트 첫 화면(개요) · 찾기(결과 · 없음 · 검색 중) · 「새 문서」 시트 · 분류 삭제 확인 창 · 프로젝트 패널 · 빈 프로젝트. 무엇이 어디 있는지 · 순서 · 글은 Overview.kt · NewDocSheet.kt · ProjectPanel.kt 그대로, "
             "겉만 변형 C(짙은 반투명 행 + 오른쪽 숫자 열 · ◆ 이어 쓰기 · 아이콘 탭 줄 · 패널 지금 ▶ 띠). 종류 칸은 앱처럼 한 줄이라 1차 묶음의 「(흐름 변경)」이 없다.",
     "items": [ov_main(), ov_search(), ov_sheet(), ov_delete(), ov_panel(), ov_empty(), ov_light(), ov_wide()],
     "notes": notes(OV_REF, OV_SPEC, OV_REVIEW, OV_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 분류 줄 보조 글 「4명 · 마거릿 인, …」을 수(오른쪽 큰 숫자 + 세는 말)와 이름(보조 줄)으로 나눠 놓음 — 「장 3 · 블록 48」은 「3장」 + 「블록 48」, 「노드 6 · 연결 4」는 「6 노드」 + 「연결 4」. '
                    '② 위 막대 위 줄 「서재」(상위 화면 이름 — 앱은 프로젝트 이름만). ③ 종류 칸에 앱 분류 아이콘을 얹음(앱은 글만), 「기타 ▾」 아이콘은 ⋯. ④ 이어 쓰기 라벨 앞 ◆. '
                    '<b>그리지 않은 것</b> · 「프로젝트를 열 수 없어요」 오류 화면 · 분류 추가 · 편집 창 · 읽기만 알림 · 이름 · 소개 수정 창.</p>')},
]
