"""4판 변형 H 「움직이는 은빛」 — 움직임 모듈(접두사 vh-m-): 스플래시 · 모션 · 효과(VFX · 렌더링).

이 변형의 핵심 모듈. 멈춘 화면은 4판 공통 문법으로 절제하고, 사용자가 한 일에 반응하는 「큰 효과 한 번」을 화면마다
앱 셰이더 원본(탐정 모션 시안 WebGL = 앱 core/effects AGSL의 원본, dm.py 묶음)으로 실제로 돌린다. 늘 도는 장식 움직임은 더하지 않는다.

변형 값: 브리프 4 「먼저 정해 두는 값」 + H 절 그대로 — 바탕 앱 먹 #111111 / #F9F9F9, 글 #eeeeee · #b4b4b4 · #9a9aa3 / #202020 · #646464 · #6b6b6b,
덮개 검정 .32(200 / 150), 고름 · 입력 포커스 · 보내기 · 지금 화자 = 앱 보라 #C4B8F4 / #4B3AA6, 금 = 즐겨찾기 별 · 쓰는 중 점 · 인포박스 금 선만.
새로 정한 값(브리프에 없음): 큰 가는 숫자 색 = 글 1단(금 아님 — 브리프 4의 금 자리 목록에 숫자가 없어서).

앱 코드에서 확인한 것(읽기 전용, 앱 저장소):
- CvMotion: core/designsystem Components.kt 78–88(표준 · 강조 감속 · 강조 가속 · 150 · 300 · 450 · 순간 900)
- 덮개: core/effects backdrop/Backdrop.kt 59–65(열기 200 · 닫기 150 · .32), core/ui Overlays.kt 175–199(시트 = M3 ModalBottomSheet) · 201–216(메뉴 = M3 DropdownMenu)
- 화면 이동: app Root.kt 400–417(앞으로 1/8 밀림 + 나타남 300 강조 감속 · 나감 150 / 뒤로 200 강조 가속)
- 액체 전환 고르기: app LiquidNav.kt 41–79(장 → 장 물결 · 패널 같은 높이 이동 수은 막 · 그 밖 노드 → 문서 등은 Material 기본)
- 시작 장면: app Root.kt 250–267 · 445–466 SilverSplash(1600 → onFade → 350 선형 사라짐), core/effects liquid/Moments.kt 54–66(SPLASH 1600 · CROSSFADE 350 · REDUCED_FADE 150 · 끝 문턱 스플래시 .92)
- 전환 길이: liquid/Transitions.kt 36–47(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570, 동작 줄이기 150)
- 녹는 전환: melt/HomeMelt.kt 166(열기 1800 · 돌아오기 1500 · 품질 낮음 960/700), feature/home Home.kt 252–261 · 404(액자 누르기 · 모래시계 기울기)
- 액자 누름: card/DevelopFrameStage.kt 60 · 187(320ms 3.5%) · 봉인: seal/WaxSeal.kt 57 · 72–73 · 104(잠금 1500 · 풀기 1100 · 동작 줄이기 끝 그림), feature/home LibraryLists.kt 228–234
- 금 리본: ribbon/GoldRibbonStage.kt 33 · 69(1800 강조 감속), feature/wiki Solved.kt 32–41(띠 1800 머묾 + 350 사라짐, 큰 연출 끔 · 동작 줄이기면 부르지 않음)
- 연결: feature/mindmap NodesScreen.kt 194 · 494–498(LinkMoment, done .7에 선 보임)
- 저장: feature/scenario Editor.kt 593–597(저장이 끝날 때마다 물결, 재생 중이면 건너뜀) · 300(보내기 = addBlock), core/data ProjectStore.kt 104–111 · 347–355(블록 더하기 = 바로 디스크에 씀 → 저장 끝 → 물결)
- 새 프로젝트 시트: feature/home Library.kt 485–523(120ms 뒤 제목 칸 포커스 · 글쇠판), 보관: Library.kt 190–193(「…」을 보관했어요 + 되돌리기, Long)
- 성능 실측: core/effects stage/StageLadder.kt 21–28(폴드8 커버 홈 무대 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19) — 그 밖은 잰 적 없음

효과 보기는 dm.py 묶음을 불러 이 모듈의 보기에만 진행값을 넘긴다. 같은 페이지 다른 모듈의 data-lq2 단추(같은 이름 전환을 함께 돌림)가
내 보기를 건드리지 못하게 보기마다 freeze를 이 모듈만 바꿀 수 있게 묶는다(ve_motion · va_s1 melt 방식). 새 효과 셋(시트 수은 막 · 보관 흩어짐 · 새 블록 방울)은
앱 셰이더의 부품(띠 · 원 · 상자 · 고리)을 그대로 쓰고 모양의 시간표만 새로 짰다.
"""
import json

from base import ic, phone, IC
from v4_kit import top, band, pill, toast, art
import dm

PREFIX = "vh-m-"
USES_DM = True

with dm.ctx() as _m:
    _HM = _m["home"]
    FB = _HM.FB
    HUE0 = _HM._hue_of("#8FB2F2")
    MARKL = dict(_m["gl"].TOK)["markL"]

INK = "--bg:#111111;--prim:#111111;--shc:#111111"   # 앱 LiqOverlay.kt 53: uInk · uShc = 먹 #111111
LITE = "--bg:#F9F9F9;--prim:#111111;--shc:#111111"

IC.setdefault("vh_m_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vh_m_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("vh_m_starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')
IC.setdefault("vh_m_export", '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>')
IC.setdefault("vh_m_send", '<path d="M4 12l16-7-6 16-3-7z"/><path d="M11 14l9-9"/>')

# ───────────────────────── CSS ─────────────────────────
CSS = r"""
/* ═════ 변형 H · 움직임(vh-m-) ═════ */
.pf.v4.vh-m .ph.lt{background:#F9F9F9!important}
.pf.vh-m .v4-v.vh-m-v{position:absolute;inset:0;--v4-t3:#9a9aa3;--v4-pn:#1a1a1a;--v4-solid:#111111;--vh-ac:#C4B8F4;--vh-gold:#C2AE98;--vh-link:#8FB2F2}
.pf.vh-m .ph.lt .v4-v.vh-m-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-pn:#FFFFFF;--v4-solid:#F9F9F9;--v4-in:#FFFFFF;--v4-row:#FFFFFF;--vh-ac:#4B3AA6;--vh-gold:#76685A;--vh-link:#3A4A8C}
.pf.vh-m .v4-in.on{border-color:var(--vh-ac)}.pf.vh-m .v4-in.on .lb{color:var(--vh-ac)}
.pf.vh-m .v4-in .lb{background:var(--v4-pn)}
.pf.vh-m .v4-in .cur{background:var(--vh-ac)}
.pf.vh-m .vh-m-num{font:200 30px/1 var(--fd);color:var(--v4-t1);font-variant-numeric:lining-nums}
.vh-m .scr{overflow:hidden}
.vh-m-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:4px 12px 0}
/* 손가락 자리(시안 표시) */
.vh-m-tap{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:1.5px solid rgba(238,238,238,.7);background:rgba(238,238,238,.14);z-index:30;opacity:0;pointer-events:none}
.ph.lt .vh-m-tap{border-color:rgba(32,32,32,.55);background:rgba(32,32,32,.1)}
/* 효과 층 공통 */
.vh-m .lqm6{position:absolute;pointer-events:none}
.vh-m .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%;transition:none}
.vh-m .lqm6 [data-a]{position:absolute;display:block}
.vh-m .lqt{position:absolute;inset:0}
.vh-m .lqt.vh-m-off{visibility:hidden}
.vh-m-cover{inset:0;z-index:12}
/* 시안 도구(앱 화면 아님) */
.vh-m-ctl{display:flex;align-items:center;gap:6px;flex-wrap:wrap;width:300px;font-size:12px;margin-top:2px}
.vh-m-ctl button{font:inherit;font-size:12px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:3px 11px;cursor:pointer}
.vh-m-ctl button.main{border-color:var(--ink)}
.vh-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.vh-m-scr{display:flex;align-items:center;gap:8px;width:300px;font-size:12px;color:var(--ink2)}
.vh-m-scr input{flex:1;accent-color:var(--ink2)}
.vh-m-scr output{font:11px ui-monospace,Menlo,monospace;min-width:54px;text-align:right}
.vh-m-say{margin:0;min-height:1.4em;font-size:11.5px;color:var(--ink2);width:300px}
.vh-m-spec{margin:4px 0 0;display:grid;grid-template-columns:auto 1fr;gap:3px 8px;font-size:11.5px;line-height:1.5;color:var(--ink2);width:300px}
.vh-m-spec dt{font-weight:600;color:var(--ink);white-space:nowrap}
.vh-m-spec dd{margin:0}
.vh-m-spec dd.wait{color:var(--ink)}
table.vh-m-tb{border-collapse:collapse;font-size:11.5px;width:300px;margin-top:4px}
table.vh-m-tb td,table.vh-m-tb th{border-top:1px solid var(--ln);padding:3px 5px;text-align:left;vertical-align:top}
table.vh-m-tb th{font-weight:600;color:var(--ink2)}
table.vh-m-tb td.ms{font:11px ui-monospace,Menlo,monospace;white-space:nowrap}
.vh-m-cx{margin:4px 0 0;font-size:11.5px;line-height:1.5;color:var(--ink2);width:300px}
.vh-m-cx code{font-size:11px;white-space:normal}
.vh-m-ref{max-width:1100px;font-size:13px;line-height:1.7}
.vh-m-ref h3{margin:22px 0 6px}
.vh-m-ref ul{padding-left:18px}

/* ───── 사무소(정지 그림 · 무대 위 글) ───── */
.vh-m-home{position:absolute;inset:0;background:#111111}
.vh-m-home .fr{position:absolute;left:50%;top:150px;width:136px;height:182px;margin-left:-68px;padding:8px;box-sizing:border-box;border:1px solid rgba(238,238,238,.26);background:rgba(238,238,238,.04);box-shadow:0 22px 40px rgba(0,0,0,.5)}
.vh-m-home .fr svg{display:block;width:100%;height:100%}
.vh-m-hui{position:absolute;inset:0;z-index:4;pointer-events:none;opacity:var(--uio,1)}
.vh-m-hui .tp{position:absolute;left:6px;right:6px;top:28px;height:40px;display:flex;justify-content:space-between;color:#eeeeee}
.vh-m-hui .tp span{width:38px;height:38px;display:grid;place-items:center}
.vh-m-hui .bt{position:absolute;left:0;right:0;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:9px;text-align:center;padding:0 24px}
.vh-m-hui .bt b{font:400 17px/1.3 var(--fsr);color:#eeeeee}
.vh-m-hui .bt p{margin:0;font-size:11px;line-height:1.5;color:#b4b4b4}
.vh-m-hui .bt>i{font-style:normal;font-size:9.5px;color:#9a9aa3}
.vh-m-hui .nv{display:flex;align-items:center;gap:6px;pointer-events:auto}
.vh-m-hui .nv>span{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.vh-m-hui .dt{display:flex;gap:7px;align-items:center}
.vh-m-hui .dt i{width:5px;height:5px;border-radius:50%;background:rgba(238,238,238,.3)}
.vh-m-hui .dt i.on{background:#eeeeee}
.pf.vh-m .ph .vh-m-hui .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
.vh-m-hui .dt em{font-style:normal;font-size:11px;line-height:1;color:#9a9aa3;margin-left:2px}
.vh-m .lqst.hm6.vh-m-stg{position:absolute;inset:0;height:auto;width:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#111111}
.vh-m .lqst.hm6.vh-m-stg .lqfb{position:absolute;inset:0;display:grid;place-items:center}
.vh-m .lqst.hm6.vh-m-stg .hmplus{display:none}
.vh-m-hit{position:absolute;left:40px;right:40px;top:110px;height:300px;z-index:5;cursor:pointer}

/* ───── 1. 스플래시 ───── */
.vh-m-spl{position:absolute;inset:0;z-index:10;background:var(--bg)}
.vh-m-spl .lqm6{inset:0}
.vh-m-spl .nm0{position:absolute;left:0;right:0;top:300px;text-align:center;font:400 18px var(--fsr);letter-spacing:.3em;color:#b4b4b4;opacity:0}
.vh-m-spl:not(.lqon-any) .nm0{opacity:0}
.vh-m .ph.vh-m-sbd .sbar{color:#3a3a3a}
.vh-m-sp .sbar{z-index:14}
.vh-m-filmf{width:auto}.vh-m-filmf figcaption{width:auto;max-width:860px}
.vh-m-film{display:flex;gap:10px;padding:14px;justify-content:center;background:#0c0c0c;border-radius:14px;width:max-content;max-width:100%;overflow-x:auto}
.vh-m-film .fm{display:flex;flex-direction:column;gap:5px;align-items:center}
.vh-m-film .bx{position:relative;width:100px;height:207px;overflow:hidden;border-radius:10px;background:#111;outline:1px solid rgba(238,238,238,.12)}
.vh-m-film .bx>.in{position:absolute;left:0;top:0;width:300px;height:620px;transform:scale(.3333);transform-origin:0 0}
.vh-m-film .fc{font:11px/1.35 ui-monospace,Menlo,monospace;color:#b4b4b4;text-align:center;max-width:104px}
.vh-m-film .fc b{display:block;font:400 10.5px/1.35 var(--fs);color:#eeeeee}

/* ───── 2. 모션 — 서재 ───── */
.vh-m-cnt{display:flex;gap:18px;align-items:flex-end;padding:2px 4px 10px;border-bottom:1px solid var(--v4-ln);margin-bottom:10px}
.vh-m-cnt>span{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2)}
.vh-m-hero{display:flex;gap:10px;align-items:center;padding:8px;border:1px solid var(--v4-ln);margin-bottom:6px}
.vh-m-hero .cv{flex:none;width:52px;height:70px;line-height:0;overflow:hidden}
.vh-m-hero .tx{flex:1;min-width:0}
.vh-m-hero small{display:block;font:400 9px var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vh-m-hero b{display:block;font:400 14px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-m-hero i{display:flex;align-items:center;gap:5px;font-style:normal;font-size:9.5px;color:var(--v4-t2)}
.vh-m-hero i::before{content:"";width:5px;height:5px;border-radius:50%;background:var(--vh-gold)}
.vh-m-sh{display:flex;justify-content:space-between;align-items:center;height:38px;padding:0 4px}
.vh-m-sh b{font:400 13px var(--fsr);color:var(--v4-t1)}
.vh-m-sh span{font-size:10.5px;color:var(--v4-t2)}
.vh-m-shelf{display:flex;gap:12px;padding:2px 4px}
.vh-m-bk{width:82px;flex:none;position:relative}
.vh-m-bk .cv{display:block;width:80px;height:106px;line-height:0;overflow:hidden;border:1px solid var(--v4-ln)}
.vh-m-bk .cv svg{width:100%;height:100%}
.vh-m-bk .tl{display:flex;align-items:flex-start;gap:2px;margin-top:6px;font-size:10.5px;line-height:1.35;color:var(--v4-t1)}
.vh-m-bk .tl b{flex:1;font-weight:400}
.vh-m-bk .st{color:var(--vh-gold);flex:none;margin-top:1px}
.vh-m-bk .mo{flex:none;width:22px;height:22px;margin:-3px -6px 0 0;display:grid;place-items:center;color:var(--v4-t2)}
.vh-m-bk>i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.vh-m-fab{position:absolute;right:14px;bottom:20px;z-index:3}
.vh-m-dim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:4;opacity:0;pointer-events:none}
.vh-m-sheet .fl{margin:10px 0 0}
.vh-m-sheet .fl .v4-in+.v4-in{margin-top:16px}
.vh-m-h2{line-height:1.2}
.vh-m-h2 small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vh-m-h2 b{display:block;font:400 17px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-m-menu{right:14px;width:176px;padding:4px 0;z-index:6;transform-origin:100% 0;opacity:0}
.vh-m-menu .mi{display:flex;align-items:center;gap:10px;height:38px;padding:0 12px;font-size:11px;color:var(--v4-t1)}
.vh-m-menu .mi span{color:var(--v4-t2);display:grid;place-items:center}
.vh-m .v4-toast.vh-m-t{opacity:0}
.vh-m .v4-toast.vh-m-t .rl{transform:scaleX(0)}

/* ───── 원고 ───── */
.vh-m-sv{font-size:9.5px;color:var(--v4-t2);padding:0 4px 3px;flex:none}
.vh-m-msl{position:absolute;left:0;right:0;bottom:112px;padding:0 14px;display:flex;flex-direction:column}
.vh-m-bl{display:flex;gap:9px;padding:7px 0}
.vh-m-bl .pt{flex:none;width:30px;height:30px;border-radius:50%;overflow:hidden;line-height:0;border:1px solid var(--v4-ln2)}
.vh-m-bl .pt svg{width:100%;height:100%}
.vh-m-bl .tx{flex:1;min-width:0}
.vh-m-bl .tx b{display:block;font:400 11.5px/1.3 var(--fsr);color:var(--v4-t1)}
.vh-m-bl .tx p{margin:1px 0 0;font-size:11.5px;line-height:1.55;color:var(--v4-t1)}
.vh-m-bl.nr p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2);font-style:italic}
.vh-m-cmp{position:absolute;left:0;right:0;bottom:0;padding:6px 10px 12px;border-top:1px solid var(--v4-ln);background:var(--v4-solid);z-index:3}
.vh-m-cmp .md{display:flex;gap:4px;margin-bottom:6px}
.vh-m-cmp .md span{height:26px;padding:0 10px;display:grid;place-items:center;font-size:10.5px;color:var(--v4-t2);border:1px solid var(--v4-ln)}
.vh-m-cmp .md span.on{color:var(--v4-t1);border-color:#8c8c8c;background:rgba(238,238,238,.06)}
.ph.lt .vh-m-cmp .md span.on{border-color:#7a7a7a;background:rgba(32,32,32,.05)}
.vh-m-cmp .rw{display:flex;align-items:center;gap:8px}
.vh-m-cmp .who{flex:none;width:38px;height:38px;display:grid;place-items:center}
.vh-m-cmp .who i{width:32px;height:32px;border-radius:50%;overflow:hidden;line-height:0;box-shadow:0 0 0 2px var(--v4-solid),0 0 0 3.5px var(--vh-ac)}
.vh-m-cmp .who svg{width:100%;height:100%}
.vh-m-cmp .inp{flex:1;min-width:0;height:38px;display:flex;align-items:center;padding:0 10px;border:1px solid #8c8c8c;font-size:11px;color:var(--v4-t1);white-space:nowrap;overflow:hidden}
.ph.lt .vh-m-cmp .inp{border-color:#7a7a7a}
.vh-m-cmp .inp .ph0{color:var(--v4-t3)}
.vh-m-cmp .snd{flex:none;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--vh-ac);color:#111111}
.ph.lt .vh-m-cmp .snd{color:#ffffff}

/* ───── 위키 ───── */
.vh-m-srch{display:flex;align-items:center;gap:8px;height:38px;padding:0 10px;border:1px solid var(--v4-ln2);font-size:11px;color:var(--v4-t3);margin-bottom:8px}
.vh-m-chips{display:flex;gap:5px;margin-bottom:10px;overflow:hidden}
.vh-m-chips span{flex:none;height:30px;padding:0 10px;display:flex;align-items:center;gap:4px;font-size:10.5px;color:var(--v4-t2);border:1px solid var(--v4-ln)}
.vh-m-chips span.on{color:var(--v4-t1);border-color:#8c8c8c;background:rgba(238,238,238,.06)}
.vh-m-cards{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.vh-m-card{border:1px solid var(--v4-ln);padding:8px;min-height:96px;box-sizing:border-box;background:var(--v4-row)}
.vh-m-card .hd{display:flex;align-items:center;gap:6px}
.vh-m-card .pt{width:26px;height:26px;border-radius:50%;overflow:hidden;line-height:0;flex:none}
.vh-m-card .pt svg{width:100%;height:100%}
.vh-m-card small{display:block;font-size:9px;color:var(--v4-t3)}
.vh-m-card b{display:flex;align-items:center;gap:3px;font:400 12px/1.3 var(--fsr);color:var(--v4-t1)}
.vh-m-card b .st{color:var(--vh-gold)}
.vh-m-card p{margin:6px 0 0;font-size:10px;line-height:1.5;color:var(--v4-t2)}
.vh-m-dh{display:flex;gap:10px;align-items:center;margin:4px 0 10px}
.vh-m-dh .pt{width:56px;height:56px;border-radius:50%;overflow:hidden;line-height:0;flex:none;border:1px solid var(--v4-ln2)}
.vh-m-dh .pt svg{width:100%;height:100%}
.vh-m-dh b{display:block;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vh-m-dh p{margin:2px 0 0;font-size:10.5px;line-height:1.5;color:var(--v4-t2)}
.vh-m-ib{border-left:2px solid #A08F7C;padding:4px 0 4px 10px;margin:0 0 10px;display:grid;grid-template-columns:auto 1fr;gap:3px 10px;font-size:10.5px;color:var(--v4-t1)}
.vh-m-ib i{font-style:normal;color:var(--v4-t3)}
.vh-m-ib .lk{color:var(--vh-link)}
.vh-m-pp{margin:0 0 8px;font-size:11.5px;line-height:1.65;color:var(--v4-t1)}
/* 확인 창 */
.vh-m-dlg{top:178px;opacity:0;transform-origin:50% 50%}
.vh-m-dlg .v4-acts{margin-top:14px}
/* 효과 구역 */
.vh-m-lock{position:absolute;left:0;right:0;top:100px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px}
.vh-m-lock>b{margin-top:14px;font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-m-lock p{margin:8px 0 16px;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vh-m-seal{position:relative;width:139px;height:139px}
.vh-m-seal canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.vh-m-seal canvas.on{opacity:1}
.vh-m-seal .fb{position:absolute;inset:22px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#b8404f,#6d1520 70%)}
.vh-m-seal canvas.on+.fb{opacity:0}
.vh-m-note{font-size:10.5px;line-height:1.55;color:var(--v4-t2);margin:0 2px 8px}
.vh-m-row{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 10px;border:1px solid var(--v4-ln);font-size:11.5px;color:var(--v4-t1);box-sizing:border-box}
.vh-m-row+.vh-m-row{margin-top:4px}
.vh-m-row .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vh-m-row .tx{flex:1;min-width:0}.vh-m-row .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3)}
.vh-m-band{position:absolute;left:0;right:0;top:220px;height:174px;z-index:8;pointer-events:none;opacity:0;background:#111111}
.vh-m-band .st6{position:absolute;inset:0}
.vh-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.vh-m-band .st6.lqon canvas{opacity:1}
.vh-m-band .lqm6{inset:0}
.vh-m-nd{position:absolute;width:124px;box-sizing:border-box;padding:8px 10px;background:var(--v4-row);border:1px solid var(--v4-ln2);font-size:11px;line-height:1.4;z-index:3;color:var(--v4-t1)}
.vh-m-nd small{display:block;font-size:9px;color:var(--v4-t3)}
.vh-m-nd b{display:block;font:400 12.5px var(--fsr)}
.vh-m-ln{position:absolute;height:1px;background:rgba(238,238,238,.45);transform-origin:0 50%;z-index:2;opacity:0}
.vh-m-lsv{position:absolute;height:1px;background:#A08F7C}
"""


# ───────────────────────── 공통 조각 ─────────────────────────
def tap(x, y, n="a"):
    """손가락 자리(시안 표시) — JS가 그 시각에만 보인다."""
    return f'<i class="vh-m-tap" data-n="{n}" style="left:{x}px;top:{y}px" aria-hidden="true"></i>'


def h2(small, title):
    """2단 머리(시트 제목 — 붓질 띠 없이). 위 줄 = 앱에 있는 상위 화면 이름."""
    return f'<div class="vh-m-h2"><small>{small}</small><b>{title}</b></div>'


def fig(key, body, label, sub, runs, *, wait, rows=(), where="", rm="", perf="", overlap="", compose="", lt_btn=True, extra="",
        dflt=0, light=False, cls="", spec=None):
    """움직이는 보기 한 대 — 「다시」 · 「동작 줄이기」 · 「밝게」 · 시간 끌기 + 다음 동작까지 · 단계 표 · Compose 한 줄."""
    f = phone(f'<div class="v4-v vh-m-v">{body}</div>', "ink", not light, cls=f"v4 v4g-ink vh-m {cls}".strip(), label=label, sub=sub)
    f = f.replace('<figure class="pf ', f'<figure data-vhx="{key}" data-def="{dflt}" class="pf ', 1)
    b = "".join(f'<button type="button" data-vhx-run="{k}"{" class=\"main\"" if i == 0 else ""}>{n}</button>' for i, (k, n) in enumerate(runs))
    b += '<button type="button" data-vhx-rm aria-pressed="false">동작 줄이기</button>'
    if lt_btn:
        b += f'<button type="button" data-vhx-lt aria-pressed="{"true" if light else "false"}">밝게</button>'
    b += extra
    sp = [("다음 동작까지", wait, "wait")] + [(a, c, "") for a, c in (spec or [])]
    if where:
        sp.append(("H에서 쓰는 곳", where, ""))
    if rm:
        sp.append(("동작 줄이기", rm, ""))
    if perf:
        sp.append(("폴드8", perf, ""))
    if overlap:
        sp.append(("겹침", overlap, ""))
    dl = '<dl class="vh-m-spec">' + "".join(f'<dt>{a}</dt><dd class="{k}">{c}</dd>' for a, c, k in sp) + "</dl>"
    tb = ('<table class="vh-m-tb"><tr><th>단계</th><th>ms</th><th>곡선</th></tr>'
          + "".join(f'<tr><td>{a}</td><td class="ms">{m}</td><td>{e}</td></tr>' for a, m, e in rows) + "</table>") if rows else ""
    cx = f'<p class="vh-m-cx">Compose: <code>{compose}</code></p>' if compose else ""
    ctl = (f'<div class="vh-m-ctl">{b}</div>'
           f'<label class="vh-m-scr"><span>시간 끌기</span><input type="range" min="0" max="1000" step="1" value="{dflt}" data-vhx-scrub aria-label="시간 끌기"><output>{dflt}ms</output></label>'
           f'<p class="vh-m-say" aria-live="polite"></p>{dl}{tb}{cx}')
    return f.replace("</figure>", ctl + "</figure>")


def lq_cover(style=INK, extra=""):
    """새 효과용 그림 층 — 앱 셰이더(liq)를 그대로 쓰고 모양만 이 모듈이 짠다(보기 build를 이 모듈 것으로 바꿈)."""
    return f'<div class="lqm6 vh-m-cover vh-m-lq" data-mo="save" data-grp="vh-m-own" style="{style}">{extra}<canvas class="lqo" aria-hidden="true"></canvas></div>'


# 사무소
def home_ui(btn_attrs=""):
    return ('<div class="vh-m-hui">'
            f'<div class="tp"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
            '<div class="bt"><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p><i>오늘 9:41</i>'
            f'<div class="nv"><span>{ic("chev", 18, 1.6, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs=btn_attrs)}<span>{ic("chevr", 18, 1.6)}</span></div>'
            '<div class="dt"><i class="on"></i><i></i><i></i><i></i><em>+</em></div></div></div>')


def home_still():
    """사무소 정지 그림(현상 액자 보기 — 앱 처음 값). 무대 자리는 표지 그림 액자로 대신."""
    return f'<div class="vh-m-home"><div class="fr">{art("palace", 120, 166)}</div>{home_ui()}</div>'


# 서재
BOOKS = [("왕립 감찰원 기록", "어제 23:12", "archive", True), ("동쪽 회랑의 편지", "12월 14일", "letters", False)]


def book(t, d, k, fav, i):
    st = f'<span class="st">{ic("vh_m_starf", 10, 1.2)}</span>' if fav else ""
    return (f'<div class="vh-m-bk" data-b="{i}"><span class="cv">{art(k, 80, 106)}</span>'
            f'<span class="tl">{st}<b>{t}</b><span class="mo">{ic("more", 15, 1.6)}</span></span><i>{d}</i></div>')


def library():
    return (top("서재", small="CIVILIGHT", right=("v4_fopen",)) + '<div class="vh-m-sc">'
            '<div class="vh-m-cnt"><span>진행 중 <b class="vh-m-num" data-c="act">3</b></span><span>보관 <b class="vh-m-num" data-c="arc">1</b></span></div>'
            f'<div class="vh-m-hero"><span class="cv">{art("palace", 52, 70)}</span><span class="tx"><small>이어 쓰기</small><b>은빛 궁전의 밤</b><i>2장 · 사라진 은 식기</i></span></div>'
            '<div class="vh-m-sh"><b>진행 중</b><span>보관 <x data-c="arc2">1</x> ›</span></div>'
            '<div class="vh-m-shelf">' + "".join(book(*b, i) for i, b in enumerate(BOOKS)) + '</div></div>'
            + pill("새 프로젝트", "pr", icon="plus", cls="vh-m-fab"))


# ═════════════════════════ 1. 스플래시 ═════════════════════════
def splash_layers(light=False):
    st = LITE if light else INK
    return (home_still()
            + f'<div class="vh-m-spl" style="{st}"><div class="lqm6 vh-m-lq" data-mo="splash" data-grp="vh-m" style="{st}"><canvas class="lqo" aria-hidden="true"></canvas></div></div>'
            + lq_cover(st))


SP_ROWS = [("액체 은: 물방울 → 「C」", "0–800", "강조 감속(모양 섞기)"), ("「C」 → 「Civilight」 글자", "800–1472", "강조 감속"),
           ("끝 그림 — 글자가 머묾", "1472–1600", "—"), ("수은 막이 아래에서 쓸고 올라가며 그 아래 사무소 (새 그림)", "1600–1950", "대칭(.4, 0, .2, 1)")]


def splash_live(light=False):
    lab = ("② 밝게 — 바탕 #F9F9F9, 아래 사무소 무대는 먹(앱 그대로)" if light else
           "① 시작 장면 — 액체 은 → 수은 막이 걷히며 사무소 (1600 + 350)")
    sub = ("같은 시간표. 은 반사는 밝은 환경(앱 dark = fx.dark 규칙). 막이 지나가면 밝은 바탕 아래 먹 무대가 드러난다 — 지금 앱 교차 페이드에서도 같은 바뀜." if light else
           "앱 SilverSplash 1600ms(물방울 → 「C」 → Civilight)는 셰이더 원본 그대로. 바뀌는 것은 끝 350ms 하나: 지금 앱은 스플래시 전체를 투명도로 지우는데(선형), "
           "H는 <b>같은 350ms 동안 수은 막(앱 수은 막 전환 부품)이 아래에서 쓸고 올라가며</b> 그 아래 사무소를 드러낸다. 합 1950 그대로 · 강제 재생 · 누르기로 건너뛰지 않음(앱 규칙). "
           "처음 그림은 1250ms(글자가 맺히는 때) — 「다시」로 처음부터.")
    return fig("sp", splash_layers(light), lab, sub, [("play", "다시")], dflt=1250, light=light, lt_btn=False, cls="vh-m-sp",
               wait="1950 — 지금 앱과 같음(스플래시는 원래 강제 재생). 동작 줄이기면 0", rows=SP_ROWS if not light else (),
               rm="장면 없음 — 시스템 스플래시 다음 바로 사무소(Root.kt 266, Fx.live = 큰 연출 && !동작 줄이기)",
               perf="스플래시 = 아틀라스 거리장 2D 1600ms(미측정) · 끝 350ms는 띠 하나 2D + 아래 사무소 무대가 그리기 시작(둘이 겹치는 350ms — 미측정)",
               compose=("SilverSplash: state.play(); delay(1600); onFade(); veil.forward() — LiquidTransition(MercuryVeil, durationMs = 350 /* 새 인자 */, outgoing = { SplashEnd() }, incoming = { 첫 화면 })"
                        if not light else ""))


def splash_rm():
    return phone('<div class="v4-v vh-m-v">' + home_still() + '</div>', "ink", True, cls="v4 v4g-ink vh-m",
                 label="③ 동작 줄이기 — 장면 없음(앱 그대로)",
                 sub="시스템 「애니메이션 삭제」면 장면을 그리지 않고 시스템 스플래시(먹 단색) 다음 바로 사무소. 「큰 연출」만 끈 경우는 지금 앱처럼 먹 한 방울(InkDropSplash, Root.kt 267)이 대신 돈다 — H도 그대로.")


FILM = [(0, "먹 위 은 방울 — 앱 첫 프레임"), (400, "방울이 「C」로"), (800, "「C」"), (1250, "글자가 맺힘"), (1600, "끝 그림 · 막 시작"),
        (1775, "막이 가운데 — 위 글자 · 아래 사무소"), (1950, "사무소")]


def splash_film():
    fr = "".join(f'<div class="fm"><div class="bx"><div class="in" data-ms="{t}" style="--bg:#111111">{splash_layers()}</div></div>'
                 f'<div class="fc">{t}ms<b>{cap}</b></div></div>' for t, cap in FILM)
    return (f'<figure class="pf vh-m vh-m-filmf v4 v4g-ink"><div class="vh-m-film"><div class="v4-v vh-m-v" style="position:static;display:contents">{fr}</div></div>'
            '<figcaption><b>④ 단계별 멈춘 그림 — 같은 셰이더를 그 시각에 멈춰 뽑은 일곱 장</b>'
            '<span>①과 같은 진행값을 그 시각에 고정(1/3 축소). 바탕은 시스템 스플래시 단색(#111111 — 앱 themes.xml splash_bg)과 같아 이어받는 순간 바탕 이음매가 없고, 첫 프레임에 은 방울이 바로 맺힌다(앱 그대로). 사무소 무대는 정지 그림(액자)으로 대신.</span></figcaption></figure>')


SPLASH_TABLE = [
    ("0", "—", "시스템 스플래시 = 먹 #111111 / 밝게 #F9F9F9, 아이콘 투명(themes.xml) — 그대로", "그대로"),
    ("0–1600", "1600", "액체 은 순간 효과 「스플래시」(Moments.kt SPLASH) — 셰이더 · 시간표 앱 그대로", "그리지 않음"),
    ("1472", "—", "끝 문턱 .92 — 글자 완성(앱 MomentState doneAt)", "—"),
    ("1600–1950", "350", "<b>(새 그림)</b> 앱은 투명도 350 선형으로 사라짐 → H는 수은 막(Transitions.kt MercuryVeil 부품) 350으로 걷힘. 길이는 앱 값", "—"),
    ("1950", "—", "사무소(첫 화면) — 무대가 돌기 시작", "바로 사무소"),
]


def splash_notes():
    h = "<tr><th>ms</th><th>길이</th><th>무엇이</th><th>동작 줄이기</th></tr>"
    tb = '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in SPLASH_TABLE) + "</table>"
    return ('<div class="vh-m-ref"><h3>시간표 — 합 1950ms(앱 1600 + 350 그대로)</h3>' + tb
            + '<p><b>왜 끝 350만 바꾸나.</b> H의 규칙은 「한 화면 큰 효과 한 번 · 앱에 있는 값은 그대로」다. 액체 은 스플래시는 이미 앱의 큰 효과라 손대지 않고, '
              '스플래시 → 사무소 사이 이음(지금은 투명도)을 앱이 이미 가진 수은 막 부품으로 바꿔 「은이 걷히며 장면이 열린다」로 읽히게 했다. 길이가 같아 기다림은 늘지 않는다. '
              '게임 근거: 게임스컴 2026 트레일러의 「은 물질이 방 전체를 덮으며 다음 장면으로 넘어감」(research/sp-motion-vfx.md 1.1 S1) — 화면 하나를 은이 덮고 지나가는 전환은 게임에서 본 유일한 액체 은 연출.</p>'
              '<p><b>안드로이드에서.</b> 시스템 스플래시는 단색 + 아이콘뿐이라 장면은 앱이 창을 이어받은 뒤 Compose로 그린다(지금과 같음 — MainActivity installSplashScreen → Root.kt 265). '
              '수은 막을 쓰려면 SilverSplash 끝의 alpha 애니메이션을 LiquidTransition(MercuryVeil)로 바꾸고, 나가는 쪽 = 스플래시 끝 그림, 들어오는 쪽 = 첫 화면으로 둔다. '
              'MercuryVeil은 지금 760 / 570 고정(Transitions.kt 43–47)이라 길이 인자 하나가 새로 필요하다.</p></div>')


# ═════════════════════════ 2. 모션 ═════════════════════════
def m_sheet():
    sheet = ('<div class="v4-pn v4-sheet vh-m-sheet"><span class="hdl"></span>' + h2("서재", "새 프로젝트")
             + '<div class="fl"><div class="v4-in" data-f="t"><span class="lb">제목</span><span class="cur" style="opacity:0"></span><span class="ph0">예: 유리등 항로</span></div>'
             + '<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             + '<div class="v4-acts half">' + pill("취소", attrs='data-vhx-go="close"') + pill("만들기", "pr") + '</div></div>')
    body = (library() + '<div class="vh-m-dim"></div>' + sheet + lq_cover() + tap(236, 575, "a") + tap(80, 578, "b"))
    return fig("sheet", body, "M1 · 서재 「새 프로젝트」 — 수은 막이 아래에서 차오르며 시트 (450, 새 값)",
               "떠 있는 「새 프로젝트」를 누르면 덮개(앱 200)와 함께 은 띠가 화면 아래에서 올라와 시트 윗변에서 멈추며 엷어지고, 띠가 지나간 아래에 시트가 남는다. "
               "시트 판 · 글 · 단추 · 제목 칸 포커스(120ms, 보라 테)는 앱 그대로. 「취소」는 작은 움직임(300 강조 가속, 띠 없음). 게임 근거: 「패널을 열 때마다 수사 노트를 펼치는 느낌」(sp-motion-vfx 1.1 S6) + 은이 덮는 전환(S1).",
               [("open", "열기"), ("close", "취소")], dflt=300,
               wait="입력 120(앱 그대로 — 포커스 · 글쇠판) · 제목 칸이 다 보이는 때 ≈ 400 (주의: 앱 M3 시트는 스프링, 길이 미확인)",
               rows=[("덮개 .32", "0–200", "표준"), ("은 띠가 아래 → 시트 윗변", "0–450", "강조 감속"), ("띠 엷어짐(굵기 → 0)", "320–450", "—"),
                     ("제목 칸 포커스 · 보라 테", "120", "즉시"), ("취소: 시트 내려감 · 덮개", "0–300 · 0–150", "강조 가속 · 표준")],
               compose="CvModalBottomSheet { VeilReveal(p = tween(450, EmphasizedDecelerate)) { 내용 } } — LiqOverlay에 BAND 한 칸(MercuryVeil과 같은 부품), 시트 위쪽 clip = 띠 아래")


def m_arch():
    menu = ('<div class="v4-pn vh-m-menu" style="top:318px">'
            + "".join(f'<div class="mi" data-mi="{k}"><span>{ic(i, 16, 1.5)}</span>{t}</div>' for k, i, t in
                      (("fav", "vh_m_starf", "즐겨찾기 해제"), ("ren", "pen", "이름 · 소개 수정"), ("exp", "vh_m_export", "파일로 내보내기"), ("arc", "vh_m_arch", "보관")))
            + '</div>')
    t = toast("「왕립 감찰원 기록」을 보관했어요", "되돌리기", cls="vh-m-t")
    body = library() + menu + lq_cover() + t + tap(97, 314, "a") + tap(80, 448, "b")
    return fig("arch", body, "M2 · 서재 ⋮ › 보관 — 표지가 은 방울로 흩어지며 사라짐 (450, 새 값)",
               "책 ⋮ → 메뉴(150) → 「보관」: 메뉴가 닫히는 순간 표지가 녹아 내려앉고 방울로 흩어진다(450). 이어 옆 책이 빈자리로 옮겨 가고(300) 괘선 알림 「…을 보관했어요 · 되돌리기」(앱 Long). "
               "개수 「진행 중 3 · 보관 1」은 누른 순간 바뀐다(앱 그대로). 게임 근거: 트레일러의 「시체가 깨지며 방울이 흩어짐」(S1).",
               [("play", "⋮ → 보관")], dflt=700,
               wait="0 — 흩어지는 동안 다른 책 · 되돌리기 모두 누를 수 있음(효과는 손을 막지 않는 덧그림). 되돌리기가 보이는 때 600",
               rows=[("⋮ 누름 → 메뉴 열림", "0–150", "표준(.92 → 1 · 투명도)"), ("「보관」 누름 → 메뉴 닫힘", "450–600", "표준 투명도"),
                     ("표지 → 은으로 녹아 내려앉음", "450–700", "강조 감속"), ("방울 열이 흩어지며 사라짐", "480–900", "강조 감속"),
                     ("옆 책이 빈자리로", "900–1200", "표준"), ("괘선 알림(가운데 → 양쪽) · 글", "600–900", "표준")],
               compose="ArchiveMoment(rect = 표지 마지막 자리, 450) — LiqOverlay BOX + CIR × 10(Moments.kt del 계열), 목록은 바로 archive() · animateItem")


def m_block():
    who = art("detective", 40, 40)
    bl = [("nr", "", "", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."),
          ("", "butler", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."),
          ("", "detective", "리안", "그럼 문은 누가 열었을까요?")]
    rows = "".join((f'<div class="vh-m-bl nr"><p>{t}</p></div>' if c == "nr" else
                    f'<div class="vh-m-bl"><span class="pt">{art(k, 40, 40)}</span><span class="tx"><b>{n}</b><p>{t}</p></span></div>') for c, k, n, t in bl)
    new = f'<div class="vh-m-bl vh-m-new"><span class="pt">{who}</span><span class="tx"><b>리안</b><p>자물쇠는 처음부터 잠겨 있었군요.</p></span></div>'
    tb = ('<div class="v4-top"><span class="ld">' + ic("back", 18, 1.5) + '</span><span class="tt"><small>원고</small><b>사라진 은 식기</b></span>'
          '<span class="vh-m-sv">저장됨</span><span class="ib">' + ic("more", 18, 1.5) + '</span></div>')
    cmp = ('<div class="vh-m-cmp"><div class="md"><span class="on">대사</span><span>지침</span><span>장면</span></div>'
           f'<div class="rw"><span class="who"><i>{who}</i></span><span class="inp"><span class="tv">자물쇠는 처음부터 잠겨 있었군요.</span><span class="ph0" style="display:none">리안의 대사</span></span>'
           f'<span class="snd">{ic("vh_m_send", 17, 1.6)}</span></div></div>')
    save = (f'<div class="lqm6 vh-m-lq vh-m-svm" data-mo="save" data-grp="vh-m" style="left:0;right:0;top:0;height:140px;{INK}">'
            '<i data-a="line" class="vh-m-svl"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = tb + f'<div class="vh-m-msl">{rows}{new}</div>' + cmp + lq_cover() + save + tap(268, 584, "a")
    extra = ''
    return fig("blk", body, "M3 · 원고 보내기 → 새 블록에 은 한 방울 (300, 새 값)",
               "보내기를 누르면 새 블록이 아래에 놓이고(앞 블록은 위로 비켜남 300), 그 첫 줄 앞에 은 한 방울이 떨어져 고리로 번지며 사라진다(300). 글은 방울이 닿은 뒤 나타남(150). "
               "<b>겹침 규칙</b>: 블록을 더하면 앱은 바로 디스크에 쓰고 저장 물결(900)을 튼다 — H에서는 그 저장의 물결을 300 늦춰 방울이 끝난 뒤(300–1200)에 튼다 — 한 순간에 큰 효과는 하나. 「겹침 보기」로 규칙이 없을 때를 비교.",
               [("send", "보내기(H 규칙 · 물결 300 늦춤)"), ("both", "겹침 보기(규칙 없음)")], dflt=130,
               wait="0 — 입력칸은 보내는 순간 비고 바로 다음 줄을 쓸 수 있음(앱 그대로)",
               rows=[("앞 블록 위로 비켜남", "0–300", "표준"), ("방울이 떨어져 닿음", "0–90", "강조 가속"), ("고리로 번지며 엷어짐", "90–300", "강조 감속"),
                     ("새 블록 글 나타남", "90–240", "선형"), ("저장 물결(300 늦춤 — 규칙)", "300–1200", "앱 그대로")],
               compose="NewBlockMoment(at = 새 블록 첫 줄 앞, 300) — LiqOverlay CIR + RING · Editor.kt 596 저장 물결을 블록 더한 저장이면 delay(300) 뒤 재생(방울과 겹치지 않게)")


def m_wiki():
    cards = [("butler", "인물", "에드먼드 그레이", True, "연회장 집사. 서른 해째 은 식기를 맡았다."),
             (None, "사건", "은 식기 도난", True, "연회 다음 날 아침, 은 식기 넷이 사라졌다."),
             ("detective", "인물", "리안", False, "왕궁에 불려 온 탐정."),
             ("cabinet", "장소", "식기장", False, "연회장 옆 은 식기 보관장.")]
    cd = ""
    for k, c, t, fav, d in cards:
        pt = f'<span class="pt">{art(k, 40, 40)}</span>' if k else f'<span class="pt" style="display:grid;place-items:center;color:var(--v4-t2);border:1px solid var(--v4-ln)">{ic("event", 15, 1.5)}</span>'
        st = f'<span class="st">{ic("vh_m_starf", 10, 1.2)}</span>' if fav else ""
        cd += f'<div class="vh-m-card"><div class="hd">{pt}<span><small>{c}</small><b>{t}{st}</b></span></div><p>{d}</p></div>'
    lst = (top("위키", small="은빛 궁전의 밤") + '<div class="vh-m-sc">'
           f'<div class="vh-m-srch">{ic("search", 15, 1.5)}이름 · 본문 검색</div>'
           '<div class="vh-m-chips"><span class="on">전체 9</span><span>인물 5</span><span>장소 2</span><span>사건 1</span></div>'
           f'<div class="vh-m-cards">{cd}</div></div>')
    doc = (top("에드먼드 그레이", small="위키 · 인물", lead="back", right=("vh_m_starf", "lock", "more")).replace('<span class="ib">', '<span class="ib" style="color:var(--vh-gold)">', 1) + '<div class="vh-m-sc">'
           f'<div class="vh-m-dh"><span class="pt">{art("butler", 64, 64)}</span><div><b>에드먼드 그레이</b><p>연회장 집사. 서른 해째 은 식기를 맡았다.</p></div></div>'
           '<div class="vh-m-ib"><i>소속</i><span class="lk">궁전 시종단</span><i>맡은 일</i><span>은 식기 · 연회장 열쇠</span></div>'
           '<p class="vh-m-pp">연회가 끝난 밤, 마지막으로 식기를 센 사람이 그였다. 열쇠는 밤새 허리춤에 있었다고 말한다.</p>'
           '<p class="vh-m-pp">식기장 자물쇠는 아침까지 잠겨 있었다.</p></div>')
    body = (f'<div class="lqt vh-m-lq vh-m-wk" data-tr="sweep" style="{INK}"><div class="trL trA">{lst}</div><div class="trL trB">{doc}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>' + tap(78, 268, "a"))
    return fig("wiki", body, "M4 · 위키 문서 열기 — 수은 막 전환 (450, 새 값)",
               "카드를 누르면 앱 수은 막 전환(Transitions.kt MercuryVeil 셰이더 그대로)이 450ms로 돌며 문서가 아래에서 드러난다. 앱은 지금 문서 열기에 액체 전환을 쓰지 않는다(Material 기본 — 1/8 밀림 + 나타남 300). "
               "「앱 그대로」로 비교. 뒤로 가기는 앱처럼 수은 막 없이(LiquidNav.kt 64).",
               [("veil", "카드 → 문서(H)"), ("push", "앱 그대로 300")], dflt=160,
               wait="450 — <b>앱 300보다 150 늘어남(주의)</b>. 막이 지나가는 동안 문서는 이미 놓여 있어 위쪽부터 스크롤 · 누름 가능(액체 전환 덧그림은 손을 막지 않음 — LiquidNav 그대로 가정)",
               rows=[("은 띠가 아래에서 쓸고 올라감", "0–450", "대칭(.4, 0, .2, 1)"), ("띠 아래 = 문서, 위 = 목록", "0–450", "—"), ("앱 비교: 1/8 밀림 + 나타남 · 나감 150", "300", "강조 감속")],
               compose="pickLiquid(…, to is PageKey) → LiquidPick(MercuryVeil, forward = true, ms = 450) — LiquidTransitionKind에 길이 인자 필요")


def m_dialog():
    books = ('<div class="vh-m-shelf"><div class="vh-m-bk"><span class="cv">' + art("lab", 80, 106) + '</span><span class="tl"><b>실버리움 연구 노트</b>'
             f'<span class="mo">{ic("more", 15, 1.6)}</span></span><i>11월 30일</i></div></div>')
    body = (top("서재", small="CIVILIGHT", right=("v4_fopen",)) + '<div class="vh-m-sc">'
            '<div class="vh-m-cnt"><span>진행 중 <b class="vh-m-num">3</b></span><span>보관 <b class="vh-m-num">1</b></span></div>'
            '<div class="vh-m-sh"><b>보관</b><span>진행 중 3 ›</span></div>' + books + '</div>'
            '<div class="vh-m-dim"></div><div class="v4-pn v4-dlg vh-m-dlg">' + band("「실버리움 연구 노트」를 삭제할까요?", sm=True)
            + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
            + '<div class="v4-acts">' + pill("취소", attrs='data-vhx-go="close"') + pill("영구 삭제", "dg") + '</div></div>' + tap(150, 434, "b"))
    return fig("dlg", body, "M5 · 작은 움직임 — 확인 창(앱 CvMotion) · 큰 효과 없음",
               "위험한 확인 앞에서는 큰 효과를 쓰지 않는다 — 읽고 고를 때 기다리게 하지 않으려고. 열기: 덮개 200 · 창 300 강조 감속(투명도 · .96 → 1), 붓질 띠는 창과 함께(따로 안 움직임). "
               "닫기: 창 150 강조 가속 · 덮개 150. 글 · 위험 단추 자리(오른쪽)는 앱 그대로(Library.kt 395–403). 영구 삭제 뒤 표지에도 효과 없음(보관과 구분).",
               [("open", "열기"), ("close", "취소")], dflt=300,
               wait="0 — 창이 나타나는 동안에도 단추를 누를 수 있음(앱 AlertDialog 그대로)",
               rows=[("덮개 .32", "0–200", "표준"), ("창 투명도 · .96 → 1", "0–300", "강조 감속"), ("닫기: 창 → .98 · 투명도", "0–150", "강조 가속")],
               compose="CvAlertDialog 내용 graphicsLayer { alpha = a; scaleX = s; scaleY = s } — tween(300, EmphasizedDecelerate) / 닫기 tween(150, EmphasizedAccelerate)")


TOK_S = [
    ("눌림", "앱 그대로(M3 리플 · 눌림 상태)", "—", "시스템"),
    ("메뉴", "열기 150 표준(투명도 · .92 → 1, 오른쪽 위 기준) / 닫기 150 투명도", "CvMotion.Short — 앱 메뉴는 M3 기본(Overlays.kt 216)", "즉시"),
    ("확인 창", "열기 300 강조 감속(투명도 · .96 → 1) / 닫기 150 강조 가속", "CvMotion.Medium · Short", "투명도 150"),
    ("시트 닫기", "300 강조 가속(아래로) — 열기는 큰 효과 M1", "CvMotion.Medium", "즉시"),
    ("덮개", "검정 .32 · 열기 200 / 닫기 150 표준", "Backdrop.kt 59–65 그대로", "즉시"),
    ("화면 이동", "앞으로 1/8 밀림 + 나타남 300 강조 감속 · 나감 150 / 뒤로 200 강조 가속", "Root.kt 400–417 그대로", "즉시"),
    ("목록 비켜남", "300 표준(보관 뒤 옆 책 · 새 블록 앞 줄)", "앱 animateItem(기본 스프링) 자리", "즉시"),
    ("입력 포커스", "보라 테 · 커서 바로", "M3 OutlinedTextField 그대로", "즉시"),
    ("괘선 알림", "괘선 가운데 → 양쪽 300 표준 + 글 150", "(새 효과 — 4판 공통 문법)", "다 그린 선"),
]
TOK_B = [
    ("시작", "앱 열기", "액체 은 → 수은 막이 걷히며 사무소", "1600 + 350", "앱 값(끝 350 그림만 새로)", "1950(앱과 같음)", "스플래시 ①"),
    ("사무소", "「열기」 · 돌아오기", "녹는 전환", "1800 / 1500", "앱 값", "1800(누르면 빨리 감기 — 앱)", "효과 Ⓐ"),
    ("사무소", "무대 · 액자 누르기", "기울기 · 눌림 320", "320", "앱 값", "0", "효과 Ⓐ"),
    ("서재", "「새 프로젝트」", "수은 막이 차오르며 시트", "450", "<b>새 값</b>", "입력 120 · 칸 보임 ≈ 400", "모션 M1"),
    ("서재 · 개요", "⋮ › 보관", "은 방울로 흩어지며 사라짐", "450", "<b>새 값</b>", "0", "모션 M2"),
    ("서재 › 기밀 서고", "인증 · 잠그기", "밀랍 봉인 → 검은 태양", "1100 + 900 / 650 + 1500", "앱 값", "2000 / 650", "효과 Ⓓ"),
    ("원고", "장 → 장", "물결", "960 / 700", "앱 값", "960", "효과 Ⓑ"),
    ("원고 · 개요 · 위키 · 보드", "패널로 옮겨 감", "수은 막", "760 / 570", "앱 값", "760", "효과 Ⓑ"),
    ("원고", "보내기(새 블록)", "은 한 방울", "300", "<b>새 값</b>", "0", "모션 M3"),
    ("원고", "저장 끝(블록 더하기는 300 늦춤)", "저장 물결", "900", "앱 값 + 규칙", "0", "효과 Ⓒ"),
    ("추리 보드", "연결", "은 줄", "900(+32 끝 그림)", "앱 값", "630(관계 시트)", "효과 Ⓕ"),
    ("위키", "문서 열기", "수은 막 전환", "450", "<b>새 값</b>(앱 밀기 300)", "450 — 주의 +150", "모션 M4"),
    ("위키", "사건 문서 보관", "금 리본 + 해결 줄기", "1800 + 350", "앱 값", "0(띠 누르면 닫힘)", "효과 Ⓔ"),
    ("확인 창 · 메뉴", "—", "없음(작은 움직임만)", "150 · 300", "앱 CvMotion", "0", "모션 M5"),
]


def tokens_html():
    hs = "<tr><th>작은 움직임</th><th>값</th><th>앱 근거</th><th>동작 줄이기</th></tr>"
    ts = '<table class="v4-t">' + hs + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in TOK_S) + "</table>"
    hb = "<tr><th>화면</th><th>사용자 동작</th><th>큰 효과 한 번</th><th>길이 ms</th><th>앱 값 / 새 값</th><th>다음 동작까지 ms</th><th>보기</th></tr>"
    tb = '<table class="v4-t">' + hb + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in TOK_B) + "</table>"
    return ('<div class="vh-m-ref"><h3 style="margin-top:4px">작은 움직임 — 앱 CvMotion(150 · 300 · 450, 표준 · 강조 감속 · 강조 가속)</h3>' + ts
            + '<h3>큰 효과 — 화면마다 사용자 동작 하나에 하나(같은 순간에 둘은 없음)</h3>' + tb
            + '<p>새 값 넷(시트 막 · 보관 · 새 블록 · 문서 열기)은 모두 450 이하(상한 600). 앱에 이미 있는 효과는 길이 · 셰이더 · 켜지는 자리를 그대로 두었다. '
              '「다음 동작까지」 = 효과가 시작된 뒤 사용자가 다음 것을 누르거나 쓸 수 있을 때까지. 효과는 모두 덧그림이라 손을 막지 않고, 막는 것은 화면이 아직 안 보이는 시간뿐이다.</p></div>')


# ═════════════════════════ 3. 효과 · VFX ═════════════════════════
def _stage():
    return (f'<div class="lqst hm6 fb vh-m-stg" data-bud="160000" data-lit="1" data-hue="{HUE0}" data-cmode="ga" data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6">'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="빛나는 수정 모래시계 · 현상 액자"></canvas>'
            '<canvas class="cardcv" aria-hidden="true"></canvas></div>')


def _overview(lead_attrs=""):
    rows = "".join(f'<div class="vh-m-row"><span class="ico">{ic(i, 17, 1.5)}</span><span class="tx">{t}<i>{s}</i></span></div>'
                   for i, t, s in (("quill", "원고", "5장 · 마지막: 사라진 은 식기"), ("wiki", "위키", "9문서"), ("nodes", "추리 보드", "카드 6 · 연결 5")))
    return (top("은빛 궁전의 밤", small="프로젝트", lead="back", right=("more",), lead_attrs=lead_attrs)
            + f'<div class="vh-m-sc" style="padding-top:10px">{rows}</div>')


def v_home():
    host = (f'<div class="lqt vh-m-hm" data-tr="hmopen" style="{INK}"><div class="trL trA" style="background:#111111">{_stage()}'
            '<div class="vh-m-hit" data-vhx-nudge role="button" aria-label="무대 누르기"></div>' + home_ui('data-vhx-go="open"') + '</div>'
            f'<div class="trL trB" style="background:#111111">{_overview(lead_attrs="data-vhx-go=close")}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    return fig("home", host, "Ⓐ 사무소 — 현상 액자 · 모래시계 무대 · 「열기」 녹는 전환 (앱 값)",
               "앱 3D 무대 원본. 이 칸의 처음 그림은 녹는 모습이 잘 보이게 모래시계 보기(앱 처음 값은 현상 액자 — 「액자로」). 현상 액자는 누르면 320ms 3.5% 눌림 + 무지개 띠 한 번, 모래시계는 누르면 기울었다 돌아옴. "
               "「열기」 = 무대가 녹아 화면을 덮고 끝이 말리며 올라가 개요(1800), 개요 ← = 거꾸로 1500. H는 이 화면에 아무것도 더하지 않는다 — 무대가 이미 큰 효과다.",
               [("open", "열기 1800"), ("close", "돌아오기 1500"), ("toHg", "모래시계로"), ("toFr", "액자로"), ("nudge", "누르기")], dflt=1150, lt_btn=False,
               wait="열기 1800(누르면 남은 녹기 3배 빨리 — 앱 ff .39) · 누르기 0",
               where="사무소 — 처음 보기 · 「열기」(Home.kt 252–261 · 404)",
               rm="무대 정지 그림 · 열기 / 돌아오기 = 150 교차 페이드(HomeMelt)",
               perf="<b>실측</b>(커버 · 홈 무대): 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19 → 자동 해상도 사다리 1.34 → 1.0 → 0.8 → 0.67, 넘치면 30fps까지(StageLadder.kt 21–28). 녹는 전환 · 펼친 화면 · 120Hz는 미측정",
               overlap="무대는 사무소에 있는 동안 앱 그대로 느리게 움직임(앱이 원래 그런 것 — H가 더한 장식 아님, 동작 줄이기면 멈춤). 「열기」는 그 무대가 녹는 것이라 다른 효과와 겹치지 않음. 스플래시 끝 350ms에만 수은 막과 무대가 함께 그려짐",
               rows=[("보기 바꿈: 녹기 → 퍼짐 → 굳음", "1000 / 800", "셰이더 안 단계"), ("열기 ① 녹아 처지고 흘러내림", "0–850", "smootherstep"),
                     ("열기 ② 웅덩이가 화면을 덮음 · 너울", "700–1510", "smootherstep"), ("열기 ③ 끝이 말리며 올라감 → 개요", "1400–1800", "대칭")],
               compose="HomeStage(view = Frame | Hourglass) · HomeOpenMelt(state, onCovered = { 개요로 }) — 바뀌는 것 없음")


def _chapter(no, title, blocks):
    rows = "".join((f'<div class="vh-m-bl nr"><p>{t}</p></div>' if not n else
                    f'<div class="vh-m-bl"><span class="pt">{art(k, 40, 40)}</span><span class="tx"><b>{n}</b><p>{t}</p></span></div>') for k, n, t in blocks)
    return (top(title, small=f"원고 · {no}장", lead="back", right=("more",))
            + f'<div class="vh-m-sc" style="padding-top:8px">{rows}</div>')


def v_wave():
    c2 = _chapter(2, "사라진 은 식기", [("butler", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), (None, "", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."),
                                       ("detective", "리안", "자물쇠는 처음부터 잠겨 있었군요.")])
    c3 = _chapter(3, "동쪽 회랑", [(None, "", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("detective", "리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")])
    rows = "".join(f'<div class="vh-m-row"><span class="tx">{t}<i>{s}</i></span><span class="ico">{ic("more", 16, 1.6)}</span></div>'
                   for t, s in (("1장 · 연회가 끝난 밤", "블록 14 · 마지막: 왕비가 잔을 내려놓았다."), ("2장 · 사라진 은 식기", "블록 9 · 마지막: 자물쇠는 처음부터…"),
                                ("3장 · 동쪽 회랑", "블록 6 · 마지막: 은은 실버리움처럼…")))
    ms = top("원고", small="은빛 궁전의 밤") + f'<div class="vh-m-sc" style="padding-top:10px">{rows}</div>'
    wave = f'<div class="lqt vh-m-lq vh-m-wv" data-tr="wave" style="{INK}"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    veil = f'<div class="lqt vh-m-lq vh-m-sw vh-m-off" data-tr="sweep" style="{INK}"><div class="trL trA">{_overview()}</div><div class="trL trB">{ms}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return fig("wave", wave + veil, "Ⓑ 원고 — 장 넘기기 물결 · 패널 이동 수은 막 (앱 값)",
               "앱이 고르는 규칙 그대로(LiquidNav.kt 41–79): 같은 프로젝트 장 → 장 = 물결(쓸고 들어옴 345 → 덮고 너울 135 → 밀려 올라가며 다음 장 480), "
               "개요 · 원고 · 추리 보드 · 위키 사이 패널 이동 = 수은 막(760, 반대 방향 570). 위키 문서 열기 450(모션 M4)은 이 수은 막을 짧게 쓴 새 자리.",
               [("wave", "물결 2장 → 3장"), ("waveb", "물결 거꾸로"), ("sweep", "수은 막 개요 → 원고")], dflt=700,
               wait="물결 960 · 수은 막 760(앱 그대로)",
               where="원고 장 → 장 · 프로젝트 패널 · 서재 패널의 같은 높이 이동",
               rm="150 교차 페이드 → 앱은 바로 바뀜(Root.kt 405)",
               perf="2D 거리장 전체 화면 한 번, 도는 동안 전환 주사율(처음 120). 미측정",
               overlap="화면을 바꾸는 순간이라 그 화면의 다른 효과(새 블록 · 저장)는 아직 시작 전 — 겹치지 않음",
               rows=[("물결 ① 쓸고 들어옴", "0–345", "대칭"), ("물결 ② 가득 덮고 너울", "345–480", "—"), ("물결 ③ 밀려 올라가며 다음 장", "480–960", "대칭"),
                     ("수은 막 — 아래에서 은 띠가 쓸고 올라감", "760 / 570", "대칭")],
               compose="LiquidTransition(kind = PageWave | MercuryVeil, dark = fx.dark) — 바뀌는 것 없음")


def v_save():
    tb = ('<div class="v4-top"><span class="ld">' + ic("back", 18, 1.5) + '</span><span class="tt"><small>원고</small><b>사라진 은 식기</b></span>'
          '<span class="vh-m-sv">저장됨</span><span class="ib">' + ic("more", 18, 1.5) + '</span></div>')
    bl = "".join(f'<div class="vh-m-bl"><span class="pt">{art(k, 40, 40)}</span><span class="tx"><b>{n}</b><p>{t}</p></span></div>'
                 for k, n, t in (("butler", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), ("detective", "리안", "자물쇠는 처음부터 잠겨 있었군요.")))
    mo = (f'<div class="lqm6 vh-m-lq vh-m-svm" data-mo="save" data-grp="vh-m" style="left:0;right:0;top:0;height:140px;{INK}">'
          '<i data-a="line" class="vh-m-svl"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    return fig("save", tb + f'<div class="vh-m-sc" style="padding-top:10px">{bl}</div>' + mo, "Ⓒ 원고 — 저장 물결 (앱 값 · 블록 더한 저장은 300 늦춤)",
               "앱 그대로: 저장이 끝난 순간 은 방울이 떨어져(강조 가속) 「저장됨」 밑선에 닿아 퍼짐(강조 감속). H 위 막대는 띠 없이 화면 바탕(먹)이라 지금 앱과 같은 그림. "
               "H 규칙 하나: 보내기 · 아래에 삽입으로 블록을 더한 저장은 새 블록 방울(M3, 300)이 끝난 뒤 물결을 튼다(300 늦춤).",
               [("play", "저장 900")], dflt=380,
               wait="0 — 쓰는 손을 막지 않음",
               where="원고 편집 위 막대 — 글 고침 · 옮기기 · 삭제 뒤 저장이 끝날 때(Editor.kt 593–597). 블록 더하기는 300 늦춰서",
               rm="「저장됨」 글자만(앱 그대로)",
               perf="위 막대 높이만 그리는 작은 2D 900ms. 미측정",
               overlap="<b>앱 그대로면 겹침</b>: 블록 더하기 = 바로 디스크 쓰기(ProjectStore.kt 347–355) → 저장 물결. H는 이 경우 물결을 300 늦춰 방울 뒤로(M3 「겹침 보기」 비교)",
               rows=[("은 방울이 떨어짐", "0–378", "강조 가속"), ("「저장됨」 밑선에 닿아 번짐", "378–900", "강조 감속"), ("끝 문턱(저장됨 보임)", "720", "—")],
               compose="SaveMoment(line, state, dark = bg.luminance() < .5f) — 앱 그대로 + 부르는 조건 하나")


def v_vault():
    lock = (top("기밀 서고", small="CIVILIGHT") + '<div class="vh-m-lock">'
            '<div class="vh-m-seal"><canvas class="vh-m-sealcv" aria-hidden="true"></canvas><i class="fb"></i></div>'
            '<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            + pill("열기", "pr", icon="unlock", attrs='data-vhx-go="open"') + '</div>')
    inside = (top("기밀 서고", small="CIVILIGHT", right=("lock",)) + '<div class="vh-m-sc" style="padding-top:8px">'
              '<p class="vh-m-note">잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</p>'
              + "".join(f'<div class="vh-m-row"><span class="ico">{ic(i, 17, 1.5)}</span><span class="tx">{t}<i>{s}</i></span></div>'
                        for i, t, s in (("vault", "은빛 궁전의 밤 · 외전", "1장까지 · 어제"), ("scroll", "에일라 왕국 연대기", "초고 B · 12월 3일"))) + '</div>')
    host = (f'<div class="lqt vh-m-lq tr-sun" data-tr="sun" style="{INK}"><div class="trL trA">{lock}</div><div class="trL trB">{inside}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    return fig("vault", host, "Ⓓ 기밀 서고 — 밀랍 봉인 → 검은 태양 (앱 값)",
               "앱 순서 그대로: 인증 → 봉인에 금이 가고 조각이 밀려남(1100) → 검은 태양 문(은 고리 + 바늘 72개)이 열림(900) → 안. 잠글 때: 문이 닫힘(650) → 봉인이 붓고 눌려 굳음(1500). 밀랍 진홍은 사용자 결정 색 그대로. 인증 창은 생략.",
               [("open", "풀기"), ("lock", "잠그기")], dflt=700, lt_btn=False,
               wait="풀기 2000(인증이 끝난 뒤 — 앱 그대로) · 잠그기 650(문이 닫힌 뒤 바로 다른 화면으로 갈 수 있음)",
               where="서재 패널 › 기밀 서고(LibraryLists.kt 228–234)",
               rm="끝 그림으로 바로(WaxSeal.kt 104), 문은 150 교차 페이드",
               perf="봉인 = 176dp 원 안 셰이더(끝나면 정지 그림) · 문 = 전체 화면 2D 한 번. 미측정",
               overlap="봉인 → 문은 한 줄로 이어진 한 번(앱 그대로). 같은 화면 다른 효과 없음",
               rows=[("봉인 풀기 — 금 · 조각", "0–1100", "셰이더 안 단계"), ("검은 태양 열림", "1100–2000", "강조 감속 · 대칭"),
                     ("잠그기: 문 닫힘", "0–650", "대칭"), ("봉인 붓기 · 누름 · 굳음", "650–2150", "셰이더 안 단계")],
               compose="WaxSeal(paper = colorScheme.background) → LiquidTransitionHost(BlackSun, dark = fx.dark) — 앱 그대로")


def v_solve():
    doc = (top("은 식기 도난", small="위키 · 사건", lead="back", right=("vh_m_starf", "lock", "more")).replace('<span class="ib">', '<span class="ib" style="color:var(--vh-gold)">', 1) + '<div class="vh-m-sc">'
           f'<div class="vh-m-dh"><span class="pt" style="display:grid;place-items:center;color:var(--v4-t2)">{ic("event", 26, 1.2)}</span><div><b>은 식기 도난</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p></div></div>'
           '<div class="vh-m-ib"><i>때</i><span>에일라 력 1872 · 연회 다음 날 아침</span><i>장소</i><span><span class="lk">식기장</span> · 동쪽 회랑</span></div>'
           '<p class="vh-m-pp">연회가 끝난 다음 날 아침, 식기장에서 선왕의 은 식기 넷이 사라졌다. 자물쇠는 잠겨 있었고 열쇠는 집사의 허리춤에 있었다.</p>'
           '<p class="vh-m-pp">동쪽 회랑 바닥의 은빛 얼룩은 실버리움이었다.</p></div>')
    bnd = ('<div class="vh-m-band" aria-hidden="true"><div class="st6" data-st6="rib" data-bud="80000"><canvas aria-hidden="true"></canvas></div>'
           f'<div class="lqm6 vh-m-lq" data-mo="solve" data-grp="vh-m" style="{INK}"><i data-a="na" style="left:14%;top:50%;width:1px;height:1px"></i><i data-a="nb" style="left:86%;top:50%;width:1px;height:1px"></i>'
           '<canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    t = toast("「은 식기 도난」을 보관했어요", "되돌리기", cls="vh-m-t")
    return fig("solve", doc + bnd + t, "Ⓔ 위키 — 사건 문서 보관 = 금 리본 + 해결 줄기 (앱 값)",
               "앱 그대로: 사건 분류 문서를 ⋮ › 보관하면 문서 가운데 220dp 띠에 금 액체 리본이 감기고(1800) 띠 가운데 은 줄기 둘이 자라 맞붙음(900) → 띠가 걷힘(350). 띠를 누르면 바로 닫힘. "
               "H 문서는 앱 먹 바탕이라 띠(먹 고정)와 이음매가 없다 — 지금 앱과 같은 그림. 금 리본 = 사용자 결정 색.",
               [("solve", "보관(사건 해결)")], dflt=1000, lt_btn=False,
               wait="0 — 보관 알림 · 되돌리기는 바로(띠는 덧그림, 누르면 닫힘)",
               where="위키 › 사건 문서 ⋮ › 보관(Solved.kt 32–41)",
               rm="띠 없이 알림만(앱 그대로 — 부르지 않음)",
               perf="220dp 띠 안 3D 레이마칭 1.8초 · 리본 무대 예산 30만 px · 무대 주사율 상한. 미측정",
               overlap="이 화면의 다른 큰 효과(문서 열기 수은 막 450)는 들어올 때 이미 끝남 — 보관은 그 뒤 메뉴로만 가능해 겹치지 않음",
               rows=[("띠가 나타남", "0–120", "선형"), ("해결 — 은 줄기 둘이 맞붙음", "0–900", "강조 감속"), ("금 리본이 감김(3D)", "0–1800", "강조 감속"),
                     ("띠가 사라짐", "1800–2150", "강조 가속"), ("괘선 알림 「…을 보관했어요」", "200–500", "표준")],
               compose="CaseSolvedBand(fx, onDone) = GoldRibbonStage + SolveMoment(dark = true) — 바뀌는 것 없음")


def v_link():
    a = '<div class="vh-m-nd" style="left:16px;top:190px" data-n="a"><small>인물</small><b>에드먼드 그레이</b>연회장 집사</div>'
    b = '<div class="vh-m-nd" style="left:160px;top:320px" data-n="b"><small>장소</small><b>식기장</b>은 식기 보관장</div>'
    mo = (f'<div class="lqm6 vh-m-lq" data-mo="link" data-grp="vh-m" style="inset:0;{INK}"><i data-a="na"></i><i data-a="nb"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = top("추리 보드", small="은빛 궁전의 밤", right=("list",)) + a + b + '<i class="vh-m-ln" aria-hidden="true"></i>' + mo
    return fig("link", body, "Ⓕ 추리 보드 — 연결 은 줄 (앱 값)",
               "앱 그대로: 두 카드를 이으면 앞 카드에서 은 줄이 뻗어 뒤 카드에 닿고(강조 감속) 방울 하나가 줄을 따라 건너감. done(630)에 보드의 진짜 연결선이 보이고 관계 시트가 열림. 카드 모양은 추리 보드 모듈 몫 — 여기선 자리만.",
               [("play", "잇기 900")], dflt=400,
               wait="630 — done에 관계 시트(NodesScreen.kt 194 · 494–498)",
               where="추리 보드 노드 › 연결 → 다른 노드",
               rm="끝 그림 150 페이드(Moments.kt REDUCED_FADE)",
               perf="줄 둘레만 그리는 2D 900ms. 미측정",
               overlap="같은 화면의 다른 큰 효과 없음(보드 진입 수은 막은 들어올 때 끝남)",
               rows=[("은 줄이 앞 카드에서 자라 닿음", "0–495", "강조 감속"), ("방울이 줄을 따라 건너감", "450–900", "강조 감속"), ("done — 연결선 · 관계 시트", "630", "즉시")],
               compose="LinkMoment(from, to, state, thickness = fx.link, dark = fx.dark) — 바뀌는 것 없음")


PERF = [
    ("모래시계 무대 · 현상 액자", "사무소", "늘(앱 무대) · 누름 320", "<b>실측</b> 커버 홈 무대 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19. 펼친 화면 · 120Hz 미측정", "스플래시 끝 350ms만 함께"),
    ("녹는 전환", "사무소 「열기」 · 돌아오기", "1800 / 1500", "무대와 같은 3D 셰이더 — 미측정", "없음(무대 자신이 녹음)"),
    ("물결 · 수은 막", "장 → 장 · 패널 이동 · (새) 문서 열기 · (새) 스플래시 끝", "960 · 760 · 450 · 350", "2D 전체 화면 한 번 — 미측정", "없음(화면 바뀌는 순간)"),
    ("저장 물결", "원고 저장 끝", "900", "작은 2D — 미측정", "<b>새 블록 방울과 겹침 → 300 늦춰 차례로</b>"),
    ("밀랍 봉인 · 검은 태양", "기밀 서고", "1100 + 900 · 650 + 1500", "작은 원 셰이더(끝나면 정지) + 2D 한 번 — 미측정", "없음(한 줄로 이어짐)"),
    ("금 리본 · 해결 줄기", "위키 사건 문서 보관", "1800 + 350 · 900", "3D 띠 예산 30만 px — 미측정", "없음"),
    ("연결 은 줄", "추리 보드 연결", "900", "작은 2D — 미측정", "없음"),
    ("(새) 시트 수은 막", "서재 「새 프로젝트」", "450", "띠 하나 2D(전체 화면 캔버스, 띠 둘레만) — 미측정", "없음(시트가 모달)"),
    ("(새) 보관 흩어짐", "서재 · 개요 ⋮ › 보관", "450", "표지 둘레 작은 2D — 미측정", "괘선 알림(작은 움직임)과 함께 — 큰 효과는 하나"),
    ("(새) 새 블록 방울", "원고 보내기", "300", "점 둘레 작은 2D — 미측정", "저장 물결과 — 물결을 300 늦춰 차례로"),
]


def perf_html():
    h = "<tr><th>효과</th><th>H에서 쓰는 곳</th><th>길이 ms</th><th>폴드8 성능</th><th>같은 화면 다른 효과와 겹침</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in PERF) + "</table>"


REVIEW = [
    ("사용성", "누르는 순서 · 항목 · 글 · 위험 단추 자리", "앱 그대로", "효과는 모두 덧그림 — 누르는 곳 · 순서를 바꾸지 않음"),
    ("사용성", "기다림(다음 동작까지)", "주의 한 곳", "위키 문서 열기 450(앱 300보다 +150). 시트 칸이 다 보이는 때 ≈ 400(입력은 앱처럼 120). 나머지 새 효과는 0"),
    ("사용성", "크기 하한(300 틀)", "맞음", "누름 38 · 목록 줄 46 · 메뉴 줄 38 · 본문 11 이상 · 보조 9 이상. 원고 「대사 · 지침 · 장면」 칸 높이 26(앱 칩 자리 — 주의)"),
    ("사용성", "대비", "맞음", "글 3단 #9a9aa3 / #6b6b6b(판 위 4.5:1), 누르는 칸 테 #8c8c8c / #7a7a7a"),
    ("사용성", "동작 줄이기", "맞음", "보기마다 단추 + body.rm + 시스템 설정. 큰 효과 = 끝 그림 + 투명도 150, 작은 움직임 = 즉시, 스플래시 = 장면 없음"),
    ("난잡함", "늘 도는 장식 움직임", "없음", "사무소 무대의 느린 움직임은 앱 무대 그대로(H가 더한 것 아님 · 동작 줄이기면 멈춤)"),
    ("난잡함", "한 순간에 큰 효과 둘", "없음(규칙 하나)", "원고: 블록 더하기 → 저장 물결이 함께 도는 앱 동작을 물결 300 늦춤으로 차례로(방울 0–300 · 물결 300–1200)"),
    ("난잡함", "새 효과 길이", "맞음", "새 값 넷 모두 450 이하(상한 600). 앱 값(1800 · 1600 · 1500 …)은 그대로"),
    ("난잡함", "광택 · 흐림 · 안개 · 먼지", "없음", "은 반사는 앱 셰이더 그대로(새 광택 없음). 덮개 흐림은 앱 설정(시안은 흐림 없이 .32)"),
    ("난잡함", "색", "맞음", "보라 = 보내기 · 지금 화자 · 포커스, 금 = 즐겨찾기 별 · 쓰는 중 점 · 인포박스 선, 링크 = 링크 색. 큰 숫자는 금 대신 글 색(새 값)"),
]


def review_html():
    h = "<tr><th>갈래</th><th>항목</th><th>결과</th><th>비고</th></tr>"
    return ('<div class="vh-m-ref"><h3>보여 드리기 전 검토 — 이 모듈</h3><table class="v4-t">' + h
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in REVIEW) + "</table></div>")


VX_NOTES = ('<div class="vh-m-ref"><h3>효과마다 — H에서 쓰는 곳 · 길이 · 폴드8 · 겹침</h3>' + perf_html()
            + '<ul><li><b>잰 값과 짐작.</b> 폴드8에서 잰 값은 커버 화면 홈 무대 하나뿐(StageLadder.kt 21). 나머지는 모두 「미측정」 — 이 페이지의 브라우저 속도는 기기 값이 아니다. '
              '120Hz 프레임 예산 8.3ms — 늘 도는 무대는 평소 60 상한 + 해상도 사다리, 전환 · 순간은 짧게 한 번만 전환 주사율(앱 지금 규칙). H의 새 효과 넷은 모두 띠 · 점 · 표지 둘레만 그리는 2D라 지금 전환보다 가볍다고 짐작(미측정).</li>'
              '<li><b>H가 바꾼 것은 넷뿐.</b> 시트 수은 막 · 보관 흩어짐 · 새 블록 방울 · 문서 열기 수은 막(모션 M1–M4)과 스플래시 끝 350의 그림. 셰이더는 새로 만들지 않았다 — 앱 액체 셰이더의 띠 · 원 · 상자 · 고리 부품을 그대로 쓰고 시간표만 새로 짰다.</li>'
              '<li><b>「잉크」라는 말.</b> 브리프의 「잉크로 번짐 · 잉크 한 방울」은 앱 셰이더로 그리면 <b>은(수은)</b>으로 보인다 — 앱 액체 셰이더는 밝게 · 어둡게 모두 은 반사만 그린다(uDark는 반사 환경만 바꿈). '
              '먹 잉크로 하려면 Canvas 그리기(앱 InkDropScene.kt 「먹 한 방울」과 같은 방식)를 새로 짜야 해서 정해 주실 것에 올렸다.</li>'
              '<li><b>이 칸들은</b> 같은 페이지의 다른 모듈 단추(data-lq2)가 건드리지 못하게 진행값을 이 모듈만 바꾼다.</li></ul></div>'
            + review_html()
            + "<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
              "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")


# ═════════════════════════ JS ═════════════════════════
JS = r"""
(() => {
  const MARKL = __MARKL__;
  const $ = (r, s) => r.querySelector(s), $$ = (r, s) => [...r.querySelectorAll(s)];
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, t) => a + (b - a) * t;
  const bez = (x1, y1, x2, y2) => (x) => { x = cl(x); let lo = 0, hi = 1, t = .5; for (let i = 0; i < 30; i++) { t = (lo + hi) / 2; const bx = 3 * (1 - t) * (1 - t) * t * x1 + 3 * (1 - t) * t * t * x2 + t * t * t; if (bx < x) lo = t; else hi = t; }
    return 3 * (1 - t) * (1 - t) * t * y1 + 3 * (1 - t) * t * t * y2 + t * t * t; };
  const E = { emd: bez(.05, .7, .1, 1), ema: bez(.3, 0, .8, .15), std: bez(.2, 0, 0, 1), sp: bez(.4, 0, .2, 1) };
  const hs = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const rmOn = (f) => document.body.classList.contains('rm') || (f && f.classList.contains('vh-m-rmon')) || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const setOut = (f, t, max) => { const r = $(f, '[data-vhx-scrub]'), o = $(f, '.vh-m-scr output'); if (r) { if (max != null) r.max = Math.max(1, Math.round(max)); r.value = Math.round(t); } if (o) o.textContent = Math.round(t) + 'ms'; };
  const say = (f, t) => { const el = $(f, '.vh-m-say'); if (el) el.textContent = t; };
  // ── 앱 셰이더(LQ2 · GLX) — 내 보기만 ──
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.vh-m-kick-none', null); };
  const pin = (v) => { if (!v || v.__vhm) return; let fz = v.freeze; Object.defineProperty(v, 'freeze', { get() { return fz; }, set(x) { if (v.__vhmOwn) fz = x; } }); v.__vhm = 1; };
  const lqAt = (cv, t) => { const v = viewOf(cv); if (!v) return false; pin(v); v.__vhmOwn = 1; v.freeze = t; v.__vhmOwn = 0; v.an = {}; v.dirty = true; kick(); return true; };
  const BAND = (y0, y1, amp, fr, ph, W, k = 0) => ({ r: [0, y0, y1, 0], k: [7, amp, fr, ph], q: [W, k, 0, 0] });
  const CIR = (cx, cy, r, k = 0, W) => ({ r: [cx, cy, Math.max(r, -4), 0], k: [3, 0, 0, 0], q: [W ?? Math.max(r, .5), k, 0, 0] });
  const SEG = (ax, ay, bx, by, ra, rb, W, k = 0, top = 0) => ({ r: [ax, ay, bx, by], k: [4, ra, rb, 0], q: [W, k, 0, top] });
  const BOX = (cx, cy, hw, hh, rad, sq, W, F, k = 0) => ({ r: [cx, cy, hw, hh], k: [1, rad, sq, 0], q: [W, k, F, 0] });
  const RING = (cx, cy, hw, hh, rad, th, W, k = 0) => ({ r: [cx, cy, hw, hh], k: [2, rad, th, 0], q: [W, k, 0, 0] });
  const rel = (el, rc) => { const r = el.getBoundingClientRect(); const x = r.left - rc.left, y = r.top - rc.top; return { x, y, w: r.width, h: r.height, cx: x + r.width / 2, cy: y + r.height / 2 }; };
  // 새 효과 — 보기의 build를 이 모듈 것으로(셰이더 · 부품은 앱 그대로, 모양 시간표만 새로)
  const own = (cv, fn) => { const v = viewOf(cv); if (!v) return null; pin(v); v.__fn = fn;
    if (!v.__vhmB) { v.__vhmB = 1; v.atlas = false; v.build = (now, rc, vv) => { const t = vv.freeze ?? 0; const r = vv.__fn ? vv.__fn(t, rc, vv) : null; return Object.assign({ t: 2 + t, parts: [] }, r || {}); }; }
    return v; };
  // 수은 막 띠 — 앱 sweep과 같은 부품 · 같은 비례(띠 16dp, 물결 .028/px), 축소 그림에서는 k배
  const veil = (lead, Hb, u, W, k) => { const amp = (8 * Math.sin(Math.PI * u) + 2) * k, ph = u * 7, out = [BAND(lead, lead + Hb, amp, .028 / k, ph, Hb * .62)];
    for (let i = 0; i < 3; i++) { const x = W * (.2 + .3 * i), y = lead + Hb + 6 * k + 8 * k * Math.sin(u * 9 + i); out.push(CIR(x, y, 3.2 * k * Math.sin(Math.PI * u), 9 * k)); } return out; };
  const tapAt = (f, n, ms, t0) => { const el = $(f, `.vh-m-tap[data-n="${n}"]`); if (!el) return; const u = (ms - t0) / 260; el.style.opacity = (u < 0 || u > 1 || rmOn(f)) ? 0 : (u < .25 ? u / .25 : u > .75 ? (1 - u) / .25 : 1).toFixed(3); el.style.transform = `scale(${(.7 + .3 * cl(u / .25)).toFixed(3)})`; };
  const isLt = (f) => !!$(f, '.ph.lt');
  const VX = {};

  // ═════ 스플래시 ═════
  const spState = (root, ms) => {
    const spl = $(root, '.vh-m-spl'), scv = $(spl, 'canvas.lqo'), cov = $(root, '.vh-m-cover'), vcv = $(cov, 'canvas.lqo');
    lqAt(scv, cl(ms / 1600)); scv.style.opacity = 1;
    const u = sg(ms, 1600, 1950), H = cov.offsetHeight || 620, Hb = 16, lead = H + 8 - E.sp(u) * (H + Hb + 24);
    spl.style.clipPath = u <= 0 ? 'none' : `inset(0 0 ${Math.max(0, H - (lead + Hb * .5)).toFixed(1)}px 0)`;
    spl.style.visibility = u >= 1 ? 'hidden' : 'visible';
    own(vcv, (t, rc) => { const k = rc.height / H; return (t <= 0 || t >= 1) ? { parts: [] } : { parts: veil(lead * k, Hb * k, t, rc.width, k) }; });
    lqAt(vcv, u);
    const ph = root.closest('.ph'); if (ph && /F9F9F9/i.test(spl.getAttribute('style') || '')) ph.classList.toggle('vh-m-sbd', E.sp(u) < .5);
  };
  VX.sp = { len: { play: 1950 }, seek(f, a, ms) { spState($(f, '.scr'), ms); },
    rmEnd(f) { const spl = $(f, '.vh-m-spl'); spl.style.visibility = 'hidden'; lqAt($(f, '.vh-m-cover canvas.lqo'), 0); const ph = $(f, '.ph'); ph.classList.remove('vh-m-sbd'); } };

  // ═════ M1 시트 수은 막 ═════
  VX.sheet = { len: { open: 450, close: 300 },
    seek(f, a, ms) {
      const dim = $(f, '.vh-m-dim'), sh = $(f, '.vh-m-sheet'), cov = $(f, '.vh-m-cover'), cv = $(cov, 'canvas.lqo'), fld = $(f, '[data-f=t]'), cur = $(fld, '.cur');
      tapAt(f, 'a', ms, a === 'open' ? 0 : -999); tapAt(f, 'b', ms, a === 'close' ? 0 : -999);
      const H = cov.offsetHeight, top = sh.offsetTop, Hb = 16;
      if (a === 'open') {
        dim.style.opacity = E.std(sg(ms, 0, 200)).toFixed(3); sh.style.transform = 'none';
        const u = cl(ms / 450), c = mix(H + Hb, top, E.emd(u)), th = 1 - sg(u, .71, 1);
        sh.style.clipPath = u >= 1 ? 'none' : `inset(${Math.max(0, c - top).toFixed(1)}px 0 0 0)`;
        own(cv, (t, rc) => { const k = rc.height / H; if (t <= 0 || t >= 1 || th <= .01) return { parts: [] };
          const hb = Hb * k * (.25 + .75 * th), lead = c * k - hb / 2, amp = (3 + 4 * Math.sin(Math.PI * t)) * k * th;
          return { parts: [BAND(lead, lead + hb, amp, .028 / k, t * 6, hb * .62)] }; });
        lqAt(cv, u); const on = ms >= 120; fld.classList.toggle('on', on); cur.style.opacity = on ? 1 : 0;
      } else {
        lqAt(cv, 0); sh.style.clipPath = 'none'; dim.style.opacity = (1 - E.std(sg(ms, 0, 150))).toFixed(3);
        sh.style.transform = `translateY(${(100 * E.ema(sg(ms, 0, 300))).toFixed(2)}%)`; fld.classList.toggle('on', ms < 1); cur.style.opacity = 0;
      } } };

  // ═════ M2 보관 흩어짐 ═════
  VX.arch = { len: { play: 1300 },
    seek(f, a, ms) {
      const menu = $(f, '.vh-m-menu'), cov = $(f, '.vh-m-cover'), cv = $(cov, 'canvas.lqo'), b0 = $(f, '.vh-m-bk[data-b="0"]'), b1 = $(f, '.vh-m-bk[data-b="1"]'), t = $(f, '.vh-m-t');
      tapAt(f, 'a', ms, 0); tapAt(f, 'b', ms, 450);
      const mi = E.std(sg(ms, 0, 150)), mo = 1 - sg(ms, 450, 600);
      menu.style.opacity = (ms < 450 ? mi : mo).toFixed(3); menu.style.transform = `scale(${(.92 + .08 * (ms < 450 ? mi : 1)).toFixed(3)})`; menu.style.visibility = (ms <= 0 || ms >= 600) ? 'hidden' : 'visible';
      $(f, '[data-mi=arc]').style.background = ms >= 430 && ms < 600 ? 'rgba(238,238,238,.08)' : '';
      const on = ms >= 450; $(f, '[data-c=act]').textContent = on ? 2 : 3; $(f, '[data-c=arc]').textContent = on ? 2 : 1; $(f, '[data-c=arc2]').textContent = on ? 2 : 1;
      const u = sg(ms, 450, 900);
      b0.style.opacity = (1 - sg(u, .02, .22)).toFixed(3); b0.style.visibility = ms >= 900 ? 'hidden' : 'visible';
      const dx = b1.offsetLeft - b0.offsetLeft; b1.style.transform = `translateX(${(-dx * E.std(sg(ms, 900, 1200))).toFixed(2)}px)`;
      own(cv, (tt, rc) => { if (tt <= 0 || tt >= 1) return { parts: [] }; const R0 = rel($(b0, '.cv'), rc), R = R0, out = [];
        const k = rc.height / (cov.offsetHeight || 620), m = E.emd(sg(tt, 0, .55)), sh = 1 - E.emd(sg(tt, .1, .62));
        if (sh > .01) out.push(BOX(R.cx, mix(R.cy, R.y + R.h - 6 * k, m), R.w / 2 * (.4 + .6 * sh), Math.max(R.h / 2 * sh * (1 - .5 * m), 3 * k * sh), (4 + 10 * m) * k * sh, 0, (6 * sh + .5) * k, 0, 0));
        for (let i = 0; i < 10; i++) { const w = sg(tt, .06 + .025 * i, .8 + .02 * i); if (w <= 0 || w >= 1) continue;
          const x0 = R.x + R.w * (.1 + .8 * hs(i)), y0 = R.y + R.h * (.55 + .4 * hs(i + 9)), ang = -Math.PI / 2 + (hs(i + 3) - .5) * 2.4, d = (14 + 30 * hs(i + 5)) * k * E.emd(w);
          out.push(CIR(x0 + Math.cos(ang) * d, y0 + Math.sin(ang) * d, (2.6 + 3.6 * hs(i + 7)) * k * Math.pow(1 - w, .8), 7 * k)); }
        return { parts: out.slice(0, 12) }; });
      lqAt(cv, u);
      const tu = E.std(sg(ms, 600, 900)); t.style.opacity = ms >= 600 ? Math.min(1, sg(ms, 600, 750) * 1.2 + .001).toFixed(3) : 0;
      $$(t, '.rl').forEach((r) => { r.style.transform = `scaleX(${tu.toFixed(3)})`; }); $$(t, 'b,.v4-pill').forEach((x) => { x.style.opacity = sg(ms, 750, 900).toFixed(3); });
    } };

  // ═════ M3 새 블록 방울 (+ 저장 물결 겹침 비교) ═════
  VX.blk = { len: { send: 1200, both: 930 },
    seek(f, a, ms) {
      const nb = $(f, '.vh-m-new'), list = $(f, '.vh-m-msl'), cov = $(f, '.vh-m-cover'), cv = $(cov, 'canvas.lqo'), sv = $(f, '.vh-m-svm canvas.lqo'), inp = $(f, '.vh-m-cmp .inp');
      tapAt(f, 'a', ms, 0);
      const sent = ms > 0; $(inp, '.tv').style.display = sent ? 'none' : ''; $(inp, '.ph0').style.display = sent ? '' : 'none';
      const nh = nb.offsetHeight; nb.style.visibility = sent ? 'visible' : 'hidden'; nb.style.position = sent ? '' : 'absolute';
      $$(list, '.vh-m-bl:not(.vh-m-new)').forEach((x) => { x.style.transform = `translateY(${(sent ? nh * (1 - E.std(sg(ms, 0, 300))) : 0).toFixed(2)}px)`; });
      $(nb, '.tx').style.opacity = sent ? sg(ms, 90, 240).toFixed(3) : 0; $(nb, '.pt').style.opacity = sent ? sg(ms, 40, 190).toFixed(3) : 0;
      own(cv, (t, rc) => { if (t <= 0 || t >= 1) return { parts: [] }; const P = rel($(nb, '.tx p'), rc), k = rc.height / (cov.offsetHeight || 620);
        const x = P.x + 3 * k, y = P.cy + 2 * k, d = sg(t, 0, .3), s = sg(t, .3, 1), out = [];
        if (t < .3) { const yy = mix(y - 34 * k, y, E.ema(d)), len = (4 + 10 * E.ema(d)) * k; out.push(SEG(x, yy - len, x, yy, 1.4 * k, 3.4 * k, 5 * k)); }
        else { const e = E.emd(s), r = mix(3.4, 13, e) * k; out.push(RING(x, y, r, r, r, Math.max(.2, 2.6 * (1 - s)) * k, 3 * k)); if (s < .9) out.push(CIR(x, y, 3.4 * k * (1 - e), 5 * k)); }
        return { parts: out, rip: t > .3 ? [x, y, (t - .3) * .6, .8] : null }; });
      lqAt(cv, cl(ms / 300));
      const both = a === 'both', s0 = both ? 30 : 300; $(f, '.vh-m-svm').style.visibility = 'visible'; lqAt(sv, sg(ms, s0, s0 + 900));
      sv.style.opacity = ms > s0 && ms < s0 + 900 ? 1 : 0;
    }, init(f) { placeLine(f); } };

  // ═════ M4 위키 문서 수은 막 ═════
  VX.wiki = { len: { veil: 450, push: 300 },
    seek(f, a, ms) {
      const h = $(f, '.vh-m-wk'), cv = $(h, ':scope>canvas.lqo'), A = $(h, '.trA'), B = $(h, '.trB');
      tapAt(f, 'a', ms, 0);
      if (a === 'veil') { cv.style.visibility = 'visible'; A.style.opacity = 1; B.style.transform = 'none'; B.style.opacity = 1; lqAt(cv, cl(ms / 450)); if (ms >= 450) B.style.clipPath = 'none'; }
      else { lqAt(cv, 0); cv.style.visibility = 'hidden'; B.style.clipPath = ms > 0 ? 'none' : 'inset(100% 0 0 0)';
        const p = E.emd(sg(ms, 0, 300)); B.style.opacity = sg(ms, 0, 300).toFixed(3); B.style.transform = `translateX(${(12.5 * (1 - p)).toFixed(2)}%)`; A.style.opacity = (1 - sg(ms, 0, 150)).toFixed(3); }
    } };

  // ═════ M5 확인 창 ═════
  VX.dlg = { len: { open: 300, close: 150 },
    seek(f, a, ms) { const dim = $(f, '.vh-m-dim'), d = $(f, '.vh-m-dlg'); tapAt(f, 'b', ms, a === 'close' ? 0 : -999);
      if (a === 'open') { const p = E.emd(sg(ms, 0, 300)); dim.style.opacity = E.std(sg(ms, 0, 200)).toFixed(3); d.style.opacity = sg(ms, 0, 300) > 0 ? Math.min(1, p * 1.1).toFixed(3) : 0; d.style.transform = `scale(${(.96 + .04 * p).toFixed(4)})`; }
      else { const p = E.ema(sg(ms, 0, 150)); dim.style.opacity = (1 - E.std(sg(ms, 0, 150))).toFixed(3); d.style.opacity = (1 - p).toFixed(3); d.style.transform = `scale(${(1 - .02 * p).toFixed(4)})`; } } };

  // ═════ Ⓐ 사무소 ═════
  VX.home = { len: { open: 1800, close: 1500, toHg: 1000, toFr: 800, nudge: 320 },
    flipSet(f, x) { const h = $(f, '.lqst.hm6'), cc = $(h, 'canvas.cardcv'); h.dataset.flip = x.toFixed(3); cc.style.display = x <= .001 ? 'none' : 'block'; cc.style.opacity = sg(x, .66, .92).toFixed(3);
      h.querySelectorAll('canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); },
    seek(f, a, ms) { const cv = $(f, '.lqt > canvas.lqo');
      if (a === 'open' || a === 'close') { const p = a === 'open' ? ms / 1800 : 1 - ms / 1500; if (!lqAt(cv, cl(p))) $(f, '.lqt .trB').style.clipPath = p > .7 ? 'none' : ''; }
      if (a === 'toHg' || a === 'toFr') { lqAt(cv, 0); $(f, '.lqt .trB').style.clipPath = ''; VX.home.flipSet(f, a === 'toHg' ? 1 - cl(ms / 1000) : cl(ms / 800)); }
      if (a === 'nudge' && ms <= 0) { lqAt(cv, 0); const st = $(f, '.lqst.hm6'); if (!rmOn(f)) { st.dataset.nudge = performance.now(); st.querySelectorAll('canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); } } },
    init(f) { VX.home.flipSet(f, 0); } };

  // ═════ Ⓑ 물결 · 수은 막 ═════
  VX.wave = { len: { wave: 960, waveb: 700, sweep: 760 },
    seek(f, a, ms) { const w = $(f, '.vh-m-wv'), s = $(f, '.vh-m-sw');
      if (a === 'sweep') { w.classList.add('vh-m-off'); s.classList.remove('vh-m-off'); lqAt($(s, ':scope>canvas.lqo'), cl(ms / 760)); }
      else { s.classList.add('vh-m-off'); w.classList.remove('vh-m-off'); lqAt($(w, ':scope>canvas.lqo'), a === 'wave' ? cl(ms / 960) : 1 - cl(ms / 700)); } } };

  // ═════ Ⓒ 저장 물결 ═════
  const placeLine = (f) => { const host = $(f, '.vh-m-svm'), sv = $(f, '.vh-m-sv'), i = $(host, '[data-a=line]'); if (!host || !sv) return; const r0 = host.getBoundingClientRect(), r = sv.getBoundingClientRect();
    const k = host.offsetWidth / (r0.width || 1); i.style.cssText = `left:${(r.left - r0.left) * k + 4}px;top:${(r.bottom - r0.top) * k + 1}px;width:${Math.max(8, r.width * k - 8)}px;height:2px`; };
  VX.save = { len: { play: 900 }, seek(f, a, ms) { const cv = $(f, '.vh-m-svm canvas.lqo'); lqAt(cv, cl(ms / 900)); cv.style.opacity = ms >= 900 ? 0 : 1; }, init(f) { placeLine(f); } };

  // ═════ Ⓓ 기밀 서고 ═════
  const drawSeal = (cv, t, b) => {
    if (typeof GLX === 'undefined' || !GLX || GLX.lost) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return false;
    const d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(MARKL), uMet: .06, uPaper: GLX.lin('#111111'), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); cv.classList.add('on'); return true; };
  VX.vault = { len: { open: 2000, lock: 2150 },
    sun(f, t) { const cv = $(f, '.lqt.tr-sun > canvas.lqo'); if (!lqAt(cv, t)) $(f, '.lqt.tr-sun .trB').style.clipPath = t > .5 ? 'none' : ''; },
    seek(f, a, ms) { const sc = $(f, 'canvas.vh-m-sealcv');
      if (a === 'open') { drawSeal(sc, 1, cl(ms / 1100)); VX.vault.sun(f, sg(ms, 1100, 2000)); }
      else { VX.vault.sun(f, 1 - sg(ms, 0, 650)); drawSeal(sc, ms < 650 ? 0 : sg(ms, 650, 2150), 0); } },
    init(f) { let n = 120; const go = () => { if (!drawSeal($(f, 'canvas.vh-m-sealcv'), 1, sg(+f.dataset.def, 0, 1100)) && n-- > 0) requestAnimationFrame(go); }; go(); } };

  // ═════ Ⓔ 사건 해결 ═════
  VX.solve = { len: { solve: 2150 },
    seek(f, a, ms, playing) { const band = $(f, '.vh-m-band'), sn = $(f, '.vh-m-t'), cv = $(f, '.lqm6[data-mo=solve] canvas.lqo');
      band.style.opacity = (sg(ms, 0, 120) * (1 - E.ema(sg(ms, 1800, 2150)))).toFixed(3);
      sn.style.opacity = E.emd(sg(ms, 200, 500)).toFixed(3); $$(sn, '.rl').forEach((r) => { r.style.transform = `scaleX(${E.std(sg(ms, 200, 500)).toFixed(3)})`; });
      const v = viewOf($(f, '.st6 canvas')); if (v) { v.still = !playing; v.an = { m: { t0: performance.now() - Math.min(ms, 1800), dur: 1800 } }; v.dirty = true; kick(); }
      lqAt(cv, sg(ms, 0, 900)); cv.style.opacity = 1; } };

  // ═════ Ⓕ 연결 ═════
  VX.link = { len: { play: 900 },
    seek(f, a, ms) { const cv = $(f, '.lqm6[data-mo=link] canvas.lqo'), ln = $(f, '.vh-m-ln'); lqAt(cv, cl(ms / 900)); cv.style.opacity = ms >= 900 ? 0 : 1; ln.style.opacity = ms >= 630 ? 1 : 0; },
    init(f) { const a = $(f, '.vh-m-nd[data-n=a]'), b = $(f, '.vh-m-nd[data-n=b]'), ln = $(f, '.vh-m-ln'), m = $(f, '.lqm6[data-mo=link]');
      const x1 = a.offsetLeft + a.offsetWidth, y1 = a.offsetTop + a.offsetHeight / 2, x2 = b.offsetLeft, y2 = b.offsetTop + b.offsetHeight / 2;
      ln.style.left = x1 + 'px'; ln.style.top = y1 + 'px'; ln.style.width = Math.hypot(x2 - x1, y2 - y1) + 'px'; ln.style.transform = `rotate(${Math.atan2(y2 - y1, x2 - x1)}rad)`;
      $(m, '[data-a=na]').setAttribute('style', `left:${a.offsetLeft}px;top:${a.offsetTop}px;width:${a.offsetWidth}px;height:${a.offsetHeight}px`);
      $(m, '[data-a=nb]').setAttribute('style', `left:${b.offsetLeft}px;top:${b.offsetTop}px;width:${b.offsetWidth}px;height:${b.offsetHeight}px`); } };

  // ═════ 공통 — 재생 · 시간 끌기 · 동작 줄이기 · 밝게 ═════
  const RAF = new WeakMap();
  const lenOf = (f, a) => { const X = VX[f.dataset.vhx]; return X.len[a] ?? X.len[Object.keys(X.len)[0]]; };
  const run = (f, a) => {
    const X = VX[f.dataset.vhx]; if (!X) return; a = a || f.dataset.act || Object.keys(X.len)[0]; f.dataset.act = a; const ms = lenOf(f, a);
    cancelAnimationFrame(RAF.get(f)); setOut(f, 0, ms);
    if (rmOn(f)) { X.seek(f, a, ms, false); if (X.rmEnd) X.rmEnd(f); const s = $(f, '.scr'); s.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150, easing: 'linear' }); setOut(f, ms); say(f, '동작 줄이기 — 끝 그림 · 투명도 150'); return; }
    say(f, `${$(f, `[data-vhx-run="${a}"]`)?.textContent || a} — ${ms}ms`);
    const t0 = performance.now();
    const tick = (now) => { const t = Math.min(ms, now - t0); X.seek(f, a, t, t < ms); setOut(f, t); if (t < ms) RAF.set(f, requestAnimationFrame(tick)); };
    RAF.set(f, requestAnimationFrame(tick));
  };
  const setLight = (f, on) => { const p = $(f, '.ph'); p.classList.toggle('lt', on); p.classList.toggle('dk', !on);
    $$(f, '.vh-m-lq').forEach((h) => h.style.setProperty('--bg', on ? '#F9F9F9' : '#111111'));
    $$(f, 'canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); };
  document.addEventListener('click', (e) => {
    const r = e.target.closest('[data-vhx-run]'); if (r) { run(r.closest('[data-vhx]'), r.dataset.vhxRun); return; }
    const m = e.target.closest('[data-vhx-rm]'); if (m) { const f = m.closest('[data-vhx]'); const on = m.getAttribute('aria-pressed') !== 'true'; m.setAttribute('aria-pressed', on ? 'true' : 'false'); f.classList.toggle('vh-m-rmon', on);
      if (f.dataset.vhx === 'home') { const l = L(); if (l) l.views.filter((v) => v.live && f.contains(v.el)).forEach((v) => { v.still = on; v.dirty = true; }); kick(); }
      run(f); return; }
    const lt = e.target.closest('[data-vhx-lt]'); if (lt) { const f = lt.closest('[data-vhx]'); const on = lt.getAttribute('aria-pressed') !== 'true'; lt.setAttribute('aria-pressed', on ? 'true' : 'false'); setLight(f, on);
      const X = VX[f.dataset.vhx], a = f.dataset.act || Object.keys(X.len)[0], v = +$(f, '[data-vhx-scrub]').value; setTimeout(() => X.seek(f, a, v, false), 30); return; }
    const nd = e.target.closest('[data-vhx-nudge]'); if (nd) { run(nd.closest('[data-vhx]'), 'nudge'); return; }
    const g = e.target.closest('[data-vhx-go]'); if (g) { const f = g.closest('[data-vhx]'); if (f) { e.preventDefault(); run(f, g.dataset.vhxGo); } }
  });
  document.addEventListener('input', (e) => { const r = e.target.closest('[data-vhx-scrub]'); if (!r) return; const f = r.closest('[data-vhx]'), X = VX[f.dataset.vhx];
    const a = f.dataset.act || Object.keys(X.len)[0]; f.dataset.act = a; r.max = lenOf(f, a); cancelAnimationFrame(RAF.get(f)); X.seek(f, a, +r.value, false); setOut(f, +r.value); });
  // 처음 그림 = 효과가 보이는 시각(data-def)
  const initAll = () => {
    { const l = L(); if (l) l.views.filter((v) => v.el && v.el.closest('.vh-m')).forEach(pin); }
    document.querySelectorAll('figure[data-vhx]').forEach((f) => { const X = VX[f.dataset.vhx]; if (!X) return; try { if (X.init) X.init(f); const a = Object.keys(X.len)[0], d = +f.dataset.def || 0; f.dataset.act = a; setOut(f, d, X.len[a]); X.seek(f, a, d, false); } catch (err) { console.warn('vh-m init', f.dataset.vhx, err); } });
    document.querySelectorAll('.vh-m-film .in[data-ms]').forEach((el) => { try { spState(el, +el.dataset.ms); } catch (err) { console.warn('vh-m film', err); } });
  };
  const wait = (n = 120) => { if (L() || n <= 0) { initAll(); setTimeout(initAll, 500); return; } requestAnimationFrame(() => wait(n - 1)); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => wait()); else wait();
})();
"""


def _js():
    return "<script>" + JS.replace("__MARKL__", json.dumps(MARKL)) + "</script>"


SECTIONS = [
    {"id": "vh-splash", "nav": "스플래시", "title": "스플래시 — 액체 은이 글자가 되고, 수은 막이 걷히며 사무소",
     "lede": "지금 앱의 액체 은 스플래시(1600ms)를 셰이더 원본 그대로 두고, 끝 350ms의 투명도 사라짐만 <b>수은 막이 아래에서 쓸고 올라가는 그림</b>으로 바꾼다. "
             "합 1950 · 강제 재생 · 동작 줄이기면 장면 없음은 앱 규칙 그대로. 보기마다 「다시」 · 「동작 줄이기」 · 시간 끌기(막대를 끌면 셰이더가 그 시각에 멈춤).",
     "items": [splash_live(), splash_live(light=True), splash_rm(), splash_film()],
     "notes": splash_notes()},
    {"id": "vh-motion", "nav": "모션", "title": "모션 — 작은 움직임은 앱 값, 큰 효과는 화면마다 동작 하나에 한 번",
     "lede": "시트 · 확인 창 · 메뉴 · 덮개 · 화면 이동은 앱 CvMotion 그대로. 사용자가 무언가를 만들거나 치우거나 여는 순간에만 앱 셰이더로 큰 효과 하나를 쓴다. "
             "아래 다섯 대는 H가 새로 정한 큰 효과 넷(시트 막 · 보관 · 새 블록 · 문서 열기)과 큰 효과를 일부러 쓰지 않는 확인 창. 앱 값 그대로인 효과는 다음 구역에서 돈다. "
             "보기마다 「다시」 · 「동작 줄이기」 · 「밝게」 · 시간 끌기 · 다음 동작까지 ms · Compose 한 줄. 동그라미 = 손가락 자리(시안 표시).",
     "pre": tokens_html(),
     "items": [m_sheet(), m_arch(), m_block(), m_wiki(), m_dialog()],
     "notes": '<div class="vh-m-ref"><p><b>앱 흐름에서 바꾸지 않은 것</b> · 보관은 ⋮ 메뉴 → 괘선 알림 「되돌리기」(밀어서 지우기 없음), 시트 글 · 단추 · 포커스 시각(120), 보내기 뒤 입력칸 비움, 뒤로 가기는 액체 전환 없음, 위험 단추 자리 · 글. '
              '효과는 모두 덧그림이라 누르는 곳을 막지 않는다. <b>동작 줄이기</b> · 큰 효과 = 끝 그림 + 투명도 150, 작은 움직임 = 즉시(앱 Cv.reducedMotion → snap · tween(0)).</p></div>'},
    {"id": "vh-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과 원본 전부를 H 화면 위에서",
     "lede": "모래시계 무대 · 현상 액자 · 녹는 전환 · 물결 · 수은 막 · 저장 물결 · 밀랍 봉인 · 검은 태양 · 금 리본 · 연결 은 줄을 셰이더 원본 그대로 돌린다. "
             "H 바탕은 앱 먹 그대로라 효과는 지금 앱과 같은 그림이고, 둘레 화면만 4판 문법이다. 칸마다 H에서 쓰는 곳 · 길이 · 동작 줄이기 · 폴드8 · 겹침을 적었다.",
     "items": [v_home(), v_wave(), v_save(), v_vault(), v_solve(), v_link()],
     "notes": VX_NOTES + _js()},
]
