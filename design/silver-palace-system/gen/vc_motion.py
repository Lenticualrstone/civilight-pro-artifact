"""4판 변형 C 「의뢰 서류철」 — 움직임 모듈(접두사 vc-m-): 스플래시 · 모션 · 효과(VFX · 렌더링).

움직임 성격(변형 C): 「목록이 놓이고, 지금 항목 띠가 옮겨 간다」. 행은 위에서부터 차례로 놓이고(200ms, 30ms 간격, 최대 6),
지금 항목의 ▶ + 남청 세로 띠는 다음 자리로 미끄러져 간다(300ms). 괘선은 가운데 마름모에서 양쪽으로, 숫자는 바뀌는 순간 위아래로 미끄러진다.
붓질 띠는 확인 창 제목 한 곳에만 있고, 그 띠는 움직이지 않는다(창과 함께 나타남). 늘 도는 장식 움직임은 없다.

변형 값: 브리프 2 「변형별 값」 C 절 그대로(바탕 먹 #111111 · 판 #1a1a1a · 행 rgba(255,255,255,.04) + 1px .12 /
밝게 #F9F9F9 · 행 #FFFFFF + 1px rgba(0,0,0,.12) · 지금 항목 ▶ 6px + 3dp 남청 띠 · 고름 = 앱 보라 · 금 = 숫자 · 앱 금 표식만).

앱 코드에서 확인한 것(읽기 전용, 앱 저장소):
- 모션 토큰: core/designsystem Components.kt 79–88 CvMotion(Standard · EmphasizedDecelerate · EmphasizedAccelerate · 150 · 300 · 450 · 900)
- 스크림: core/effects backdrop/Backdrop.kt 59–65 BackdropMotion(열기 200 · 닫기 150 · .32 / 흐림 없으면 .40)
- 화면 이동: app Root.kt 400–417(앞으로 = 폭 1/8 밀려 들어옴 + 나타남 300 강조 감속, 나가는 화면 150 사라짐 / 뒤로 = 나가는 화면 1/8 + 사라짐 200 강조 가속, 들어옴 300)
- 패널: app Root.kt 352–372(폰 = ModalDrawerSheet, 항목 누르면 onNavigated = 닫힘 / 펼친 화면 = 늘 보이는 패널, 프로젝트 패널 들어옴 300 강조 감속 · 나감 200 강조 가속),
  ProjectPanel.kt 161–172(개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 N) · 281–311(PanelItem 지금 항목 = 3dp 보라 막대 + 옅은 면, 움직임 없이 바로 바뀜)
- 시작 장면: app Root.kt 250–267 · 445–466(탐정 테마 + 큰 연출 = 액체 은 스플래시 1600 → 교차 페이드 350, 아니면 먹 한 방울 · 둘 다 강제 재생),
  core/effects liquid/Moments.kt 54–66(SPLASH 1600 · SPLASH_CROSSFADE 350 · REDUCED_FADE 150), core/ui Fx.kt 33–34 · 87(live = 큰 연출 && !동작 줄이기),
  core/brand AppIcons.kt 56–57(먹 한 방울: 동작 줄이기면 장면 없이 바로), app MainActivity.kt 41(installSplashScreen),
  res values/themes.xml · values-night/themes.xml(시스템 스플래시 = 바탕만 · 아이콘 splash_blank, splash_bg #F9F9F9 / #111111)
- 목록 · 알림 글: feature/home Library.kt 192(「…」를 보관했어요 + 되돌리기, Long) · 505–523(새 프로젝트 시트: 제목 · 예: 유리등 항로 · 한 줄 소개 (나중에 써도 돼요)),
  LibraryShelf.kt 102–112(서재 + 「진행 중 N · 보관 M」), feature/scenario Manuscript.kt 101(FAB 「새 장」) · 131(장 보관 + 되돌리기, Long) · 164–248(장 행 = 제목 · 「블록 N · 마지막 줄」, ⋮ 제목 수정 · 위로 · 아래로 · 보관),
  Editor.kt 368(블록을 삭제했어요 + 되돌리기, Long), feature/home HomeArrange.kt 101–102(줄 72dp · 틈 8dp) · 126(「…」 — N번째 자리로) · 156–172(사무소 정리 · 즐겨찾기 N개 · 완료 · 안내 글) · 199(끝 칸)
  · 257(비켜남 tween 160) · 318–321(들린 줄 = 그림자 6dp + 1.5dp 진한 테), core/ui AppCopy.kt 37(탐정 테마 home = 「사무소」)
- 효과: core/effects liquid/Transitions.kt 36–47(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570 · 동작 줄이기 150 교차 페이드), app LiquidNav.kt 56–79(고르는 규칙),
  melt/HomeMelt.kt 166–225(열기 1800 · 돌아오기 1500 · 품질 낮음 960/700 · 동작 줄이기 = 그리지 않음), seal/WaxSeal.kt 57–73 · 104(잠금 1500 · 풀기 1100),
  ribbon/GoldRibbonStage.kt 33 · 69(감기 1800 강조 감속), card/DevelopFrameStage.kt 60 · 187–189(누름 320ms 3.5%), liquid/Moments.kt(저장 · 해결 · 연결 900),
  stage/StageLadder.kt(폴드8 커버 실측 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19), core/model Theme.kt 135–141(무대 30/60/120 · 처음 60, 전환 60/120 · 처음 120)
- 켜지는 자리: feature/home Home.kt 261(열기 녹음) · 404(무대 · 액자 누르기) · 535(무대), feature/scenario Editor.kt 593–629(저장), feature/home LibraryLists.kt 228 · 238 · 269 · 354(봉인 · 검은 태양),
  feature/wiki PageDetailScreen.kt 300–308 · 525 + Solved.kt 43(사건 보관 = 금 리본 띠), feature/mindmap NodesScreen.kt 194 · 498(연결)

앱 효과(WebGL 원본 = 앱 AGSL의 원본)는 dm.py 묶음을 불러 이 모듈의 보기(.vc-m-fx 안)에만 진행값을 넘겨 돌린다.
data-lq2 단추 · playTr를 쓰지 않고, 순간 효과는 data-grp="vc-m"로 묶음 단추와 떼어 둔다. 바탕은 앱 먹 그대로라 색을 바꾸지 않는다.
"""
import json

from base import ic, phone, wide, IC
from v4_kit import top, band, pill, row, toast, num, art
import dm

PREFIX = "vc-m-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUE0 = _H._hue_of("#8FB2F2")
    MARKL = dict(_m["gl"].TOK)["markL"]

IC.setdefault("vc_m_grip", '<circle cx="9" cy="6" r="1.2"/><circle cx="15" cy="6" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/>'
                           '<circle cx="9" cy="18" r="1.2"/><circle cx="15" cy="18" r="1.2"/>')
IC.setdefault("vc_m_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("vc_m_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("vc_m_dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("vc_m_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vc_m_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vc_m_export", '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>')
IC.setdefault("vc_m_dash", '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>')
IC.setdefault("vc_m_tune", '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>')
IC.setdefault("vc_m_all", '<rect x="4" y="4" width="7" height="7"/><rect x="13" y="4" width="7" height="7"/><rect x="4" y="13" width="7" height="7"/><rect x="13" y="13" width="7" height="7"/>')
IC.setdefault("vc_m_shield", '<path d="M12 3.5l7 2.5v5.5c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6z"/>')

# ───────────────────────── CSS ─────────────────────────
CSS = r"""
/* ═════ 변형 C · 움직임(vc-m-) ═════ */
.vc-m,.vc-m-filmf{--vc-std:cubic-bezier(.2,0,0,1);--vc-dec:cubic-bezier(.05,.7,.1,1);--vc-acc:cubic-bezier(.3,0,.8,.15)}
.vc-m .scr{overflow:hidden}
/* 변형 C 바탕 · 판 · 행(브리프 2 C 절) — 키트 값보다 앞서게 */
.pf.v4.vc-m .ph.lt{background:#F9F9F9!important}
.pf.vc-m .v4-v.vc-m-v{position:absolute;inset:0;--v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-row:rgba(255,255,255,.04);--v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(255,255,255,.26);
  --v4-in:#161616;--v4-t3:#8c8c94;--vc-cur:#283152;--vc-bar:#8FB2F2;--vc-ac:#C4B8F4;--vc-gold:#C2AE98;--vc-lift:#eeeeee}
.pf.vc-m .ph.lt .v4-v.vc-m-v{--v4-pn:#FFFFFF;--v4-solid:#FFFFFF;--v4-row:#FFFFFF;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.26);
  --v4-in:#FFFFFF;--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--vc-cur:#ECEEF7;--vc-bar:#3A4A8C;--vc-ac:#4B3AA6;--vc-gold:#76685A;--vc-lift:#202020}
.pf.vc-m .v4-in.on{border-color:var(--vc-ac)}.pf.vc-m .v4-in.on .lb{color:var(--vc-ac)}
.pf.vc-m .v4-in .lb{background:var(--v4-pn)}
.pf.vc-m .v4-dim{background:rgba(0,0,0,.32);opacity:0}
.pf.vc-m .ph.lt .v4-dim{background:rgba(0,0,0,.32)}
.pf.vc-m .v4-num{color:var(--vc-gold)}
.vc-m-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:6px 12px 0}
/* 지금 항목 = ▶ 6px + 3dp 남청 띠 + 남청 면(평평) */
.vc-m-cur{position:relative;background:var(--vc-cur)!important;box-shadow:inset 3px 0 0 var(--vc-bar)}
.vc-m-tri{position:absolute;left:9px;top:50%;width:6px;height:7px;margin-top:-3.5px;background:var(--vc-bar);clip-path:polygon(0 0,100% 50%,0 100%)}
/* 시안 도구(앱 화면 아님): 아래 조작 줄 · 손가락 자리 */
.vc-m-ctl{display:flex;align-items:center;gap:6px;flex-wrap:wrap;width:300px;font-size:12px;margin-top:6px}
.pf.wide .vc-m-ctl,.vc-m-ctl.w{width:auto;max-width:640px}
.vc-m-ctl button{font:inherit;font-size:12px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:3px 11px;cursor:pointer}
.vc-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.vc-m-ctl input[type=range]{flex:1;min-width:90px;accent-color:var(--ink2)}
.vc-m-ctl output{font:11px ui-monospace,Menlo,monospace;color:var(--ink2);min-width:54px;text-align:right}
.vc-m-cp{margin:5px 0 0;font-size:11.5px;line-height:1.5;color:var(--ink2)}
.vc-m-cp code{font-size:11px;white-space:normal}
.vc-m-tap{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:1.5px solid rgba(238,238,238,.7);background:rgba(238,238,238,.14);z-index:20;opacity:0;pointer-events:none}
.ph.lt .vc-m-tap{border-color:rgba(32,32,32,.55);background:rgba(32,32,32,.1)}
@keyframes vc-m-tapk{0%{opacity:0;transform:scale(.6)}25%{opacity:1;transform:scale(1)}75%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(1.15)}}
@keyframes vc-m-fi{from{opacity:0}to{opacity:1}}
@keyframes vc-m-fo{from{opacity:1}to{opacity:0}}
@keyframes vc-m-up{from{transform:translateY(100%)}to{transform:none}}
@keyframes vc-m-dn{from{transform:none}to{transform:translateY(100%)}}
@keyframes vc-m-rulek{from{clip-path:inset(-4px calc(50% - 4px))}to{clip-path:inset(-4px 0)}}
@keyframes vc-m-lay{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes vc-m-mni{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:none}}
@keyframes vc-m-press{0%,100%{filter:none}35%,65%{filter:brightness(1.35)}}
/* 동작 줄이기 판: 모든 움직임이 그 시각에 즉시 바뀜(자리 · 투명도) */
.vc-m-rmv,.vc-m-rmv *{animation-timing-function:steps(1,start)!important}
body.rm figure[data-vcm] .ph,body.rm figure[data-vcm] .ph *{animation-timing-function:steps(1,start)!important}
@media (prefers-reduced-motion:reduce){figure[data-vcm] .ph,figure[data-vcm] .ph *{animation-timing-function:steps(1,start)!important}}

/* 2단 머리(시트 제목 — 띠 없이) */
.vc-m-h2{line-height:1.2;margin:0 0 2px}
.vc-m-h2 small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vc-m-h2 b{display:block;font:400 17px/1.35 var(--fsr);color:var(--v4-t1)}
/* 괘선 사이 알림(그어지는 판) */
.vc-m .v4-toast.vc-m-t{opacity:0}
.vc-m .v4-toast.vc-m-t>b,.vc-m .v4-toast.vc-m-t>.v4-pill{opacity:0}
/* 큰 가는 숫자 — 바뀌는 순간 위아래로 미끄러짐(띠 안에 두 숫자) */
.vc-m-cn{display:inline-block;height:1.02em;line-height:1;overflow:hidden;vertical-align:-.12em}
.vc-m-cn>span{display:flex;flex-direction:column}
.vc-m-cn>span>i{font-style:normal;height:1.02em;line-height:1.02}

/* ───── 1. 스플래시 ───── */
.vc-m-spl{position:absolute;inset:0;z-index:10;background:#111111;--nm:#eeeeee;--ru:rgba(238,238,238,.42);--dm:#b4b4b4}
.vc-m-spl.lt{background:#F9F9F9;--nm:#202020;--ru:rgba(32,32,32,.42);--dm:#646464}
.vc-m-spl .ru{position:absolute;left:50%;width:176px;margin-left:-88px;height:9px;opacity:0}
.vc-m-spl .ru.t{top:281px}.vc-m-spl .ru.b{top:329px}
.vc-m-spl .ru::before{content:"";position:absolute;left:0;right:0;top:4px;height:1px;background:linear-gradient(90deg,transparent,var(--ru) 16%,var(--ru) 84%,transparent)}
.vc-m-spl .ru::after{content:"";position:absolute;left:50%;top:1.5px;width:5px;height:5px;margin-left:-2.5px;background:var(--dm);transform:rotate(45deg)}
.vc-m-spl .nm{position:absolute;left:0;right:0;top:300px;text-align:center;font:400 19px/1.1 var(--fsr);letter-spacing:.46em;text-indent:.46em;color:var(--nm);opacity:0}
.vc-m-go .vc-m-spl .ru{animation:vc-m-fi 1ms linear calc(150ms + var(--t,0ms)) both}
.vc-m-go .vc-m-spl .ru::before,.vc-m-go .vc-m-spl .ru::after{animation:vc-m-rulek 300ms var(--vc-std) calc(150ms + var(--t,0ms)) both}
.vc-m-go .vc-m-spl .ru::after{animation-name:vc-m-fi;animation-duration:1ms}
.vc-m-go .vc-m-spl .nm{animation:vc-m-fi 150ms var(--vc-std) calc(450ms + var(--t,0ms)) both}
.vc-m-go .vc-m-spl.x{animation:vc-m-fo 350ms linear calc(1250ms + var(--t,0ms)) both}
.vc-m-sp .sbar,.vc-m-spw .sbar{z-index:12}
.vc-m-spw .sbar{color:#3a3a3a}
.vc-m-spw .ph.vc-m-go .sbar{animation:vc-m-sbk 350ms linear 1250ms both}
@keyframes vc-m-sbk{from{color:#3a3a3a}to{color:#d6d6da}}
body.rm .ph .vc-m-spl{display:none}
@media (prefers-reduced-motion:reduce){.ph .vc-m-spl{display:none}}
/* 첫 화면(사무소 · 현상 액자 — 정지 그림 / 실제 무대 위 글) */
.vc-m-home,.vc-m-hui{position:absolute;inset:0;background:#111111}
.vc-m-hui{background:none;z-index:4;pointer-events:none}
.vc-m-home .tp,.vc-m-hui .tp{position:absolute;left:6px;right:6px;top:28px;height:40px;display:flex;justify-content:space-between;color:#eeeeee}
.vc-m-home .tp span,.vc-m-hui .tp span{width:38px;height:38px;display:grid;place-items:center}
.vc-m-home .fr{position:absolute;left:50%;top:150px;width:136px;height:182px;margin-left:-68px;padding:8px;box-sizing:border-box;border:1px solid rgba(238,238,238,.26);background:rgba(238,238,238,.04);box-shadow:0 22px 40px rgba(0,0,0,.5)}
.vc-m-home .fr svg{display:block;width:100%;height:100%}
.vc-m-bt{position:absolute;left:0;right:0;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:9px;text-align:center;padding:0 24px}
.vc-m-bt b{font:400 17px/1.3 var(--fsr);color:#eeeeee}
.vc-m-bt p{margin:0;font-size:11px;line-height:1.5;color:#b4b4b4}
.vc-m-bt>i{font-style:normal;font-size:9.5px;color:#8c8c94}
.vc-m-bt .nv{display:flex;align-items:center;gap:6px;pointer-events:auto}
.vc-m-bt .nv>span{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.vc-m-bt .dt{display:flex;gap:7px;align-items:center}
.vc-m-bt .dt i{width:5px;height:5px;border-radius:50%;background:rgba(238,238,238,.3)}
.vc-m-bt .dt i.on{background:#eeeeee}
.vc-m-bt .dt em{font-style:normal;font-size:11px;line-height:1;color:#8c8c94;margin-left:2px}
/* 단계 띠(멈춘 그림) */
.vc-m-filmf{width:auto}.vc-m-filmf figcaption{width:auto;max-width:820px}
.vc-m-film{display:flex;gap:10px;padding:14px;justify-content:center;background:#0c0c0c;border-radius:14px;width:max-content;max-width:100%;overflow-x:auto}
.vc-m-film.lt{background:#e9e9e9}
.vc-m-film .fm{margin:0;display:flex;flex-direction:column;gap:5px;align-items:center}
.vc-m-film .bx{position:relative;width:100px;height:207px;overflow:hidden;border-radius:10px;background:#111;outline:1px solid rgba(238,238,238,.12)}
.vc-m-film .bx>.in{position:absolute;left:0;top:0;width:300px;height:620px;transform:scale(.3333);transform-origin:0 0}
.vc-m-film .bx *{animation-play-state:paused!important}
.vc-m-film .fc{font:11px/1.35 ui-monospace,Menlo,monospace;color:#b4b4b4;text-align:center;max-width:100px}
.vc-m-film.lt .fc{color:#555}
.vc-m-film .fc b{display:block;font:400 10.5px/1.35 var(--fs);color:#eeeeee}
.vc-m-film.lt .fc b{color:#202020}

/* ───── 2. 모션 데모 ───── */
/* 서재 */
.vc-m-cnt{display:flex;gap:18px;align-items:flex-end;padding:4px 4px 10px;border-bottom:1px solid var(--v4-ln);margin-bottom:10px}
.vc-m-cnt>span{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2)}
.vc-m-cnt .v4-num{font-size:28px}
.vc-m-sh{display:flex;justify-content:space-between;align-items:center;height:38px;padding:0 4px}
.vc-m-sh b{font:400 13px var(--fsr);color:var(--v4-t1)}
.vc-m-sh span{font-size:10.5px;color:var(--v4-t2)}
.vc-m-shelf{display:grid;grid-template-columns:repeat(3,1fr);gap:10px 9px;padding:2px 2px 0}
.vc-m-bk{position:relative;display:flex;flex-direction:column;gap:4px}
.vc-m-bk .cv{display:block;height:112px;border:1px solid var(--v4-ln);line-height:0;overflow:hidden}
.vc-m-bk .cv svg{width:100%;height:100%}
.vc-m-bk .tl{display:flex;align-items:flex-start;gap:2px}
.vc-m-bk .tl b{flex:1;min-width:0;font:400 11px/1.35 var(--fsr);color:var(--v4-t1);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vc-m-bk .tl .mo{width:38px;height:38px;margin:-10px -13px 0 -10px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vc-m-bk .tl .st{color:var(--vc-gold);flex:none;margin-top:1px}
.vc-m-bk>i{font-style:normal;font-size:9.5px;color:var(--v4-t3)}
.vc-m-fab{position:absolute;right:12px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.pf.vc-m .v4-pill.vc-m-fab>span{height:42px;padding:0 22px}
.ph.lt .vc-m-fab{filter:drop-shadow(0 3px 8px rgba(0,0,0,.16))}
/* 시트 · 확인 창 */
.vc-m-d1 .v4-sheet{transform:translateY(100%)}
.vc-m-d1 .vc-m-fl{margin-top:16px}
.vc-m-d1 .ph.vc-m-go .v4-dim{animation:vc-m-fi 200ms var(--vc-std) 100ms both,vc-m-fo 150ms var(--vc-std) 1950ms forwards}
.vc-m-d1 .ph.vc-m-go .v4-sheet{animation:vc-m-up 450ms var(--vc-dec) 100ms both,vc-m-dn 300ms var(--vc-acc) 1800ms forwards}
.vc-m-d1 .v4-in.on{border-color:var(--v4-ln2)}.vc-m-d1 .v4-in.on .lb{color:var(--v4-t2)}
.vc-m-d1 .ph.vc-m-go .v4-in.on{animation:vc-m-focus 150ms var(--vc-std) 550ms both}
.vc-m-d1 .ph.vc-m-go .v4-in.on .lb{animation:vc-m-focusl 150ms var(--vc-std) 550ms both}
@keyframes vc-m-focus{to{border-color:var(--vc-ac)}}
@keyframes vc-m-focusl{to{color:var(--vc-ac)}}
.vc-m-d1 .ph.vc-m-go .vc-m-tap.a{animation:vc-m-tapk 300ms linear 0ms both}
.vc-m-d1 .ph.vc-m-go .vc-m-tap.b{animation:vc-m-tapk 300ms linear 1600ms both}
.vc-m-d1 .ph.vc-m-go .vc-m-fab{animation:vc-m-press 200ms linear 40ms both}
.vc-m-d2 .v4-dlg{top:50%;margin-top:-122px;opacity:0}
.vc-m-d2 .ph.vc-m-go .v4-dim{animation:vc-m-fi 200ms var(--vc-std) 100ms both,vc-m-fo 150ms var(--vc-std) 1700ms forwards}
.vc-m-d2 .ph.vc-m-go .v4-dlg{animation:vc-m-dlgi 300ms var(--vc-dec) 100ms both,vc-m-dlgo 150ms var(--vc-acc) 1700ms forwards}
@keyframes vc-m-dlgi{from{opacity:0;transform:scale(.96)}to{opacity:1;transform:none}}
@keyframes vc-m-dlgo{from{opacity:1;transform:none}to{opacity:0;transform:scale(.98)}}
.vc-m-d2 .ph.vc-m-go .vc-m-tap.b{animation:vc-m-tapk 300ms linear 1500ms both}
.vc-m-mn{position:absolute;width:188px;padding:4px;z-index:7;box-shadow:0 14px 30px rgba(0,0,0,.5);opacity:0;transform-origin:100% 0}
.ph.lt .vc-m-mn{box-shadow:0 10px 24px rgba(0,0,0,.14)}
.vc-m-mn .v4-row{background:none!important;border-color:transparent!important;min-height:38px;font-size:11px;margin:0!important}
/* D3 괘선 알림 — 원고 편집 */
.vc-m-blk{position:relative;margin:0 0 4px;padding:5px 4px 6px;font:400 11.5px/1.6 var(--fsr);color:var(--v4-t1);overflow:hidden;box-sizing:border-box}
.vc-m-blk b{display:block;font:600 9.5px var(--fs);color:var(--v4-t2);margin-bottom:1px}
.vc-m-d3 .vc-m-blk.x{height:69px}
.vc-m-d3 .ph.vc-m-go .vc-m-blk.x{animation:vc-m-col 350ms var(--vc-acc) 100ms both}
@keyframes vc-m-col{0%{opacity:1;height:var(--h,69px);margin-bottom:4px}43%{opacity:0;height:var(--h,69px);margin-bottom:4px}100%{opacity:0;height:0;margin-bottom:0;padding-top:0;padding-bottom:0;border-width:0}}
@keyframes vc-m-exp{0%{opacity:0;height:0;margin-bottom:0;padding-top:0;padding-bottom:0;border-width:0}50%{opacity:0;height:var(--h,69px);margin-bottom:4px}100%{opacity:1;height:var(--h,69px);margin-bottom:4px}}
.vc-m-d3 .ph.vc-m-go .v4-toast.vc-m-t{animation:vc-m-fi 150ms var(--vc-std) 450ms both,vc-m-fo 150ms var(--vc-acc) 2600ms forwards}
.vc-m-d3 .ph.vc-m-go .v4-toast.vc-m-t .rl{animation:vc-m-rulek 300ms var(--vc-std) 450ms both}
.vc-m-d3 .ph.vc-m-go .v4-toast.vc-m-t>b,.vc-m-d3 .ph.vc-m-go .v4-toast.vc-m-t>.v4-pill{animation:vc-m-fi 150ms var(--vc-std) 600ms both}
/* D4 행이 차례로 놓임 — 원고 장 목록 */
.vc-m-ch{position:relative;display:flex;align-items:center;gap:6px;height:50px;padding:0 2px 0 12px;margin-bottom:4px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box;overflow:hidden}
.vc-m-ch .tx{flex:1;min-width:0}
.vc-m-ch .tx b{display:block;font:400 13px/1.3 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-m-ch .tx i{display:block;font-style:normal;font-size:10px;line-height:1.4;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-m-ch .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vc-m-d4 .vc-m-ch,.vc-m-d4l .vc-m-ch{opacity:0}
.vc-m-d4 .ph.vc-m-go .vc-m-ch,.vc-m-d4l .ph.vc-m-go .vc-m-ch{animation:vc-m-lay 200ms var(--vc-dec) calc(100ms + var(--i) * 30ms) both}
.vc-m-d4 .ph.vc-m-go .vc-m-fab,.vc-m-d4l .ph.vc-m-go .vc-m-fab{animation:vc-m-fi 150ms var(--vc-std) 100ms both}
/* D5 지금 항목 띠 — 펼친 화면 프로젝트 패널 */
.vc-m-wp{position:absolute;left:0;top:0;bottom:0;width:229px;background:var(--v4-pn);border-right:1px solid var(--v4-ln);padding:12px 8px 8px;box-sizing:border-box;display:flex;flex-direction:column}
.vc-m-wp h4{margin:0 6px;font:400 15px/1.3 var(--fsr);color:var(--v4-t1)}
.vc-m-wp .ln{width:34px;height:1px;background:var(--v4-ln2);margin:6px 6px 8px}
.vc-m-wp .sq{display:flex;gap:6px;margin:0 6px 8px}
.vc-m-wp .sq span{width:38px;height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln);color:var(--v4-t2)}
.vc-m-wp .fd{display:flex;align-items:center;gap:8px;height:38px;margin:0 6px 6px;padding:0 10px;border:1px solid var(--v4-ln2);font-size:11px;color:var(--v4-t2)}
.vc-m-pl{position:relative}
.vc-m-pi{position:relative;z-index:1;display:flex;align-items:center;gap:10px;height:37px;margin-bottom:2px;padding:0 10px 0 22px;font-size:11.5px;color:var(--v4-t1)}
.vc-m-pi .ic{color:var(--v4-t2)}
.vc-m-pi .e{margin-left:auto;font-size:10px;color:var(--v4-t2)}
.vc-m-pi.on .ic{color:var(--vc-bar)}
.vc-m-ind{position:absolute;left:0;right:0;top:0;height:37px;background:var(--vc-cur);box-shadow:inset 3px 0 0 var(--vc-bar);z-index:0}
.vc-m-lb{font-size:9.5px;color:var(--v4-t3);margin:8px 8px 3px}
.vc-m-pd{display:flex;align-items:center;gap:8px;height:37px;padding:0 10px 0 12px;font-size:11px;color:var(--v4-t1)}
.vc-m-pd .v4-num{font-size:16px;width:14px;text-align:right}
.vc-m-pd .w{width:5px;height:5px;border-radius:50%;background:var(--vc-gold);margin-left:auto}
.vc-m-wr{position:absolute;left:229px;right:0;top:0;bottom:0}
.vc-m-wr .v4-top{top:0}
.vc-m-wr .pane{position:absolute;left:0;right:0;top:50px;bottom:0;padding:8px 22px 0;opacity:0}
.vc-m-wr .pane.p0{opacity:1}
.vc-m-ov{display:flex;flex-direction:column;gap:4px}
.vc-m-d5 .ph.vc-m-go .vc-m-ind{animation:vc-m-ind1 300ms var(--vc-dec) 300ms both,vc-m-ind2 300ms var(--vc-dec) 1500ms forwards}
@keyframes vc-m-ind1{from{transform:none}to{transform:translateY(39px)}}
@keyframes vc-m-ind2{from{transform:translateY(39px)}to{transform:translateY(117px)}}
.vc-m-d5 .ph.vc-m-go .pi0 .ic{animation:vc-m-icoff 150ms var(--vc-std) 300ms both}
.vc-m-d5 .ph.vc-m-go .pi1 .ic{animation:vc-m-icon 150ms var(--vc-std) 300ms both,vc-m-icoff 150ms var(--vc-std) 1500ms forwards}
.vc-m-d5 .ph.vc-m-go .pi3 .ic{animation:vc-m-icon 150ms var(--vc-std) 1500ms both}
@keyframes vc-m-icon{from{color:var(--v4-t2)}to{color:var(--vc-bar)}}
@keyframes vc-m-icoff{from{color:var(--vc-bar)}to{color:var(--v4-t2)}}
.vc-m-d5 .ph.vc-m-go .pane.p0{animation:vc-m-fo 150ms var(--vc-std) 300ms both}
.vc-m-d5 .ph.vc-m-go .pane.p1{animation:vc-m-fi 150ms var(--vc-std) 380ms both,vc-m-fo 150ms var(--vc-std) 1500ms forwards}
.vc-m-d5 .ph.vc-m-go .pane.p2{animation:vc-m-fi 150ms var(--vc-std) 1580ms both}
.vc-m-d5 .ph.vc-m-go .tt0{animation:vc-m-fo 1ms linear 300ms both}
.vc-m-d5 .ph.vc-m-go .tt1{animation:vc-m-fi 1ms linear 300ms both,vc-m-fo 1ms linear 1500ms forwards}
.vc-m-d5 .ph.vc-m-go .tt2{animation:vc-m-fi 1ms linear 1500ms both}
.vc-m-d5 .tt1,.vc-m-d5 .tt2{opacity:0}
.vc-m-d5 .vc-m-wr .v4-top .tt{position:relative}
.vc-m-d5 .vc-m-wr .v4-top .tt b{position:absolute;left:10px;top:13px}
.vc-m-d5 .vc-m-wr .v4-top .tt b.tt0{position:static}
.vc-m-d5 .ph.vc-m-go .vc-m-tap.a{animation:vc-m-tapk 300ms linear 120ms both}
.vc-m-d5 .ph.vc-m-go .vc-m-tap.b{animation:vc-m-tapk 300ms linear 1320ms both}
/* D6 숫자 바뀜 — 서재 */
.vc-m-d6 .cA>span{transform:translateY(-1.02em)}
.vc-m-sh .vc-m-cn{vertical-align:-.2em}
.vc-m-d6 .ph.vc-m-go .cA>span{animation:vc-m-cdn 200ms var(--vc-dec) 1050ms both,vc-m-cup 200ms var(--vc-dec) 2700ms forwards}
.vc-m-d6 .ph.vc-m-go .cB>span{animation:vc-m-cup0 200ms var(--vc-dec) 1050ms both,vc-m-cdn0 200ms var(--vc-dec) 2700ms forwards}
@keyframes vc-m-cdn{from{transform:translateY(-1.02em)}to{transform:none}}
@keyframes vc-m-cup{from{transform:none}to{transform:translateY(-1.02em)}}
@keyframes vc-m-cup0{from{transform:none}to{transform:translateY(-1.02em)}}
@keyframes vc-m-cdn0{from{transform:translateY(-1.02em)}to{transform:none}}
.vc-m-d6 .ph.vc-m-go .vc-m-mn{animation:vc-m-mni 150ms var(--vc-dec) 200ms both,vc-m-fo 150ms var(--vc-acc) 950ms forwards}
.vc-m-d6 .ph.vc-m-go .vc-m-bk.x{animation:vc-m-bkout 200ms var(--vc-acc) 1050ms both,vc-m-lay 200ms var(--vc-dec) 2700ms forwards}
@keyframes vc-m-bkout{from{opacity:1;transform:none}to{opacity:0;transform:translateY(8px)}}
.vc-m-d6 .ph.vc-m-go .v4-toast.vc-m-t{animation:vc-m-fi 150ms var(--vc-std) 1250ms both,vc-m-fo 150ms var(--vc-acc) 2650ms forwards}
.vc-m-d6 .ph.vc-m-go .v4-toast.vc-m-t .rl{animation:vc-m-rulek 300ms var(--vc-std) 1250ms both}
.vc-m-d6 .ph.vc-m-go .v4-toast.vc-m-t>b,.vc-m-d6 .ph.vc-m-go .v4-toast.vc-m-t>.v4-pill{animation:vc-m-fi 150ms var(--vc-std) 1400ms both}
.vc-m-d6 .ph.vc-m-go .vc-m-tap.a{animation:vc-m-tapk 300ms linear 0ms both}
.vc-m-d6 .ph.vc-m-go .vc-m-tap.b{animation:vc-m-tapk 300ms linear 750ms both}
.vc-m-d6 .ph.vc-m-go .vc-m-tap.c{animation:vc-m-tapk 300ms linear 2450ms both}
/* D7 칩(아이콘 탭 줄) → 목록 — 위키 */
.vc-m-srch{display:flex;align-items:center;gap:8px;height:38px;padding:0 12px;border:1px solid var(--v4-ln2);background:var(--v4-in);font-size:11px;color:var(--v4-t3);box-sizing:border-box}
.vc-m-tabs{position:relative;display:flex;gap:2px;margin:8px -12px 10px 0;overflow:hidden;white-space:nowrap}
.vc-m-tabs>span .o{width:32px;height:32px;border-radius:50%;display:grid;place-items:center}
.vc-m-tabs>span .lb{font-size:9.5px;line-height:1.2}.vc-m-tabs>span .lb em{font-style:normal;color:var(--v4-t3);margin-left:2px}
.vc-m-tabs>span{position:relative;z-index:1;flex:none;width:44px;min-height:52px;display:flex;flex-direction:column;align-items:center;gap:3px;color:var(--v4-t2)}
.vc-m-tabs>span.on{color:var(--v4-t1)}.vc-m-tabs>span.on .lb{font-weight:700}
.vc-m-ring{position:absolute;left:0;top:0;height:32px;width:32px;transform:translateX(var(--x0,0px));border:1px solid var(--v4-t1);border-radius:50%;box-sizing:border-box}
.vc-m-grid{position:absolute;left:12px;right:12px;top:182px;display:grid;grid-template-columns:1fr 1fr;gap:6px}
.vc-m-cd{position:relative;min-height:82px;padding:7px 9px 8px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box}
.vc-m-cd .h{display:flex;align-items:center;gap:4px;font-style:normal;font-size:9.5px;color:var(--v4-t3)}
.vc-m-cd b{display:flex;align-items:center;gap:3px;font:400 12.5px/1.35 var(--fsr);color:var(--v4-t1);margin:3px 0 2px}
.vc-m-cd b .st{color:var(--vc-gold)}
.vc-m-cd span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-size:10px;line-height:1.4;color:var(--v4-t2)}
.vc-m-d7 .gB{opacity:0}.vc-m-d7 .gB .vc-m-cd{opacity:0}
.vc-m-d7 .ph.vc-m-go .vc-m-ring{animation:vc-m-ringk 300ms var(--vc-dec) 250ms both}
@keyframes vc-m-ringk{from{transform:translateX(var(--x0,0px))}to{transform:translateX(var(--x1,60px))}}
.vc-m-d7 .ph.vc-m-go .t0,.vc-m-d7 .ph.vc-m-go .t0 .lb{animation:vc-m-tof 150ms var(--vc-std) 250ms both}
.vc-m-d7 .ph.vc-m-go .t1,.vc-m-d7 .ph.vc-m-go .t1 .lb{animation:vc-m-ton 150ms var(--vc-std) 250ms both}
@keyframes vc-m-tof{from{color:var(--v4-t1);font-weight:700}to{color:var(--v4-t2);font-weight:400}}
@keyframes vc-m-ton{from{color:var(--v4-t2);font-weight:400}to{color:var(--v4-t1);font-weight:700}}
.vc-m-d7 .ph.vc-m-go .gA{animation:vc-m-fo 150ms var(--vc-std) 250ms both}
.vc-m-d7 .ph.vc-m-go .gB{animation:vc-m-fi 1ms linear 400ms both}
.vc-m-d7 .ph.vc-m-go .gB .vc-m-cd{animation:vc-m-lay 200ms var(--vc-dec) calc(400ms + var(--i) * 30ms) both}
.vc-m-d7 .ph.vc-m-go .vc-m-tap{animation:vc-m-tapk 300ms linear 100ms both}
.vc-m-fab .l2{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:6px;opacity:0}
.vc-m-fab .l1{display:flex;align-items:center;gap:6px;font-weight:400}
.vc-m-d7 .ph.vc-m-go .vc-m-fab .l1{animation:vc-m-fo 150ms var(--vc-std) 300ms both}
.vc-m-d7 .ph.vc-m-go .vc-m-fab .l2{animation:vc-m-fi 150ms var(--vc-std) 300ms both}
.vc-m-d7 .ph.vc-m-go .vc-m-fab>span{animation:vc-m-fabw 300ms var(--vc-std) 300ms both}
@keyframes vc-m-fabw{from{min-width:var(--fw0)}to{min-width:var(--fw1)}}
/* D8 보관 + 되돌리기 — 원고 장 목록 */
.vc-m-d8 .ph.vc-m-go .vc-m-mn{animation:vc-m-mni 150ms var(--vc-dec) 200ms both,vc-m-fo 150ms var(--vc-acc) 950ms forwards}
.vc-m-d8 .ph.vc-m-go .vc-m-ch.x{--h:50px;animation:vc-m-col 350ms var(--vc-acc) 1050ms both,vc-m-exp 400ms var(--vc-dec) 2700ms forwards}
.vc-m-d8 .ph.vc-m-go .v4-toast.vc-m-t{animation:vc-m-fi 150ms var(--vc-std) 1350ms both,vc-m-fo 150ms var(--vc-acc) 2650ms forwards}
.vc-m-d8 .ph.vc-m-go .v4-toast.vc-m-t .rl{animation:vc-m-rulek 300ms var(--vc-std) 1350ms both}
.vc-m-d8 .ph.vc-m-go .v4-toast.vc-m-t>b,.vc-m-d8 .ph.vc-m-go .v4-toast.vc-m-t>.v4-pill{animation:vc-m-fi 150ms var(--vc-std) 1500ms both}
.vc-m-d8 .ph.vc-m-go .vc-m-tap.a{animation:vc-m-tapk 300ms linear 0ms both}
.vc-m-d8 .ph.vc-m-go .vc-m-tap.b{animation:vc-m-tapk 300ms linear 750ms both}
.vc-m-d8 .ph.vc-m-go .vc-m-tap.c{animation:vc-m-tapk 300ms linear 2450ms both}
/* D9 끌어 순서 바꾸기 — 사무소 정리 */
.vc-m-hn{position:absolute;left:16px;right:16px;top:80px;font-size:11px;line-height:1.5;color:var(--v4-t2)}
.vc-m-ar{position:absolute;left:12px;right:12px;top:118px;height:300px}
.vc-m-ar .r{position:absolute;left:0;right:0;display:flex;align-items:center;gap:8px;height:57px;padding-right:2px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box}
.ph.dk .vc-m-ar .r{background:#161616}
.vc-m-ar .r .gp{width:38px;height:55px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vc-m-ar .r .cv{width:32px;height:43px;flex:none;border:1px solid var(--v4-ln2);line-height:0;overflow:hidden}
.vc-m-ar .r .cv svg{width:100%;height:100%}
.vc-m-ar .r .tx{flex:1;min-width:0}
.vc-m-ar .r .tx b{display:block;font:400 12.5px/1.3 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-m-ar .r .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-m-ar .r .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vc-m-ar .end{position:absolute;left:0;right:0;top:252px;height:46px;box-sizing:border-box;display:flex;align-items:center;gap:8px;padding:0 13px;border:1px dashed var(--v4-ln2);font-size:11px;color:var(--v4-t3)}
.vc-m-an{position:absolute;left:16px;right:16px;top:430px;font-size:10px;color:var(--v4-t2);opacity:0}
.vc-m-d9 .ph.vc-m-go .r.m{animation:vc-m-lift 1500ms linear 400ms both;z-index:3}
@keyframes vc-m-lift{0%{transform:none;box-shadow:none;border-color:var(--v4-ln);border-width:1px}.1%{transform:none;box-shadow:0 8px 18px rgba(0,0,0,.5);border-color:var(--vc-lift);border-width:1.5px}20%{transform:none}
  66.7%{transform:translateY(-63px);box-shadow:0 8px 18px rgba(0,0,0,.5);border-color:var(--vc-lift);border-width:1.5px}79.9%{transform:translateY(-63px);border-color:var(--vc-lift);border-width:1.5px}80%,100%{transform:translateY(-63px);box-shadow:none;border-color:var(--v4-ln);border-width:1px}}
.ph.lt .vc-m-ar .r.m{--sh:rgba(0,0,0,.16)}
.vc-m-d9 .ph.vc-m-go .r.s{animation:vc-m-shift 160ms linear 1000ms both}
@keyframes vc-m-shift{to{transform:translateY(63px)}}
.vc-m-d9 .ph.vc-m-go .vc-m-tap.h{animation:vc-m-drag 1500ms linear 0ms both}
@keyframes vc-m-drag{0%{opacity:0;transform:scale(.6)}6%{opacity:1;transform:scale(1)}27%{transform:none}73%{transform:translateY(-63px)}85%{opacity:1;transform:translateY(-63px)}100%{opacity:0;transform:translateY(-63px)}}
.vc-m-d9 .ph.vc-m-go .vc-m-an{animation:vc-m-fi 150ms var(--vc-std) 1750ms both}
/* D10 화면 이동 — 위키 목록 → 문서 → 뒤로 */
.vc-m-pa,.vc-m-pb{position:absolute;inset:0}
.vc-m-pb{opacity:0}
.vc-m-d10 .vc-m-pa .vc-m-grid{top:126px}
.vc-m-d10 .ph.vc-m-go .vc-m-pa{animation:vc-m-fo 150ms linear 350ms both,vc-m-fi 300ms linear 1900ms forwards}
.vc-m-d10 .ph.vc-m-go .vc-m-pb{animation:vc-m-push 300ms var(--vc-dec) 350ms both,vc-m-pop 200ms var(--vc-acc) 1900ms forwards}
@keyframes vc-m-push{from{opacity:0;transform:translateX(12.5%)}to{opacity:1;transform:none}}
@keyframes vc-m-pop{from{opacity:1;transform:none}to{opacity:0;transform:translateX(12.5%)}}
.vc-m-d10 .ph.vc-m-go .vc-m-tap.a{animation:vc-m-tapk 300ms linear 50ms both}
.vc-m-d10 .ph.vc-m-go .vc-m-tap.b{animation:vc-m-tapk 300ms linear 1600ms both}
.vc-m-d10 .ph.vc-m-go .vc-m-hit{animation:vc-m-press 300ms linear 50ms both}
.vc-m-dh{display:flex;gap:12px;align-items:flex-start;padding:6px 2px 10px}
.vc-m-dh .pt{width:56px;height:56px;flex:none;border:1px solid var(--v4-ln2);line-height:0;overflow:hidden}
.vc-m-dh .pt svg{width:100%;height:100%}
.vc-m-dh b{display:flex;align-items:center;gap:4px;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vc-m-dh b .st{color:var(--vc-gold)}
.vc-m-dh p{margin:3px 0 0;font-size:11px;line-height:1.5;color:var(--v4-t2)}
.vc-m-ib{border:1px solid var(--v4-ln);margin-bottom:10px}
.vc-m-ib div{display:flex;gap:10px;min-height:30px;align-items:center;padding:0 10px;font-size:11px;border-top:1px solid var(--v4-ln)}
.vc-m-ib div:first-child{border-top:0}
.vc-m-ib div i{font-style:normal;width:52px;flex:none;color:var(--v4-t2);font-size:10px}
.vc-m-pp{margin:0;font:400 11.5px/1.7 var(--fsr);color:var(--v4-t1)}

/* ───── 3. 효과 ───── */
.vc-m-fx{position:absolute;inset:0;--bg:#111111;--prim:#eeeeee;--shc:#000000}
.vc-m .lqst.hm6.vc-m-stg{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#111111}
.vc-m .lqst.hm6.vc-m-stg[data-flip="1"] canvas.cardcv{display:block;opacity:1}
.vc-m .lqst.hm6.vc-m-stg .lqfb{position:absolute;inset:0;display:grid;place-items:center}
.vc-m .trL{background:#111111;isolation:isolate}
.vc-m .lqt{position:absolute;inset:0}
.vc-m .hmsw.vc-m-sw{position:absolute;inset:0;cursor:default;flex:none}
.vc-m .lqt.vc-m-off{visibility:hidden}
.vc-m .vc-m-mo{position:absolute;inset:0;pointer-events:none;z-index:6}
.vc-m .vc-m-mo i{position:absolute;display:block}
.vc-m-hit2{position:absolute;left:40px;right:40px;top:120px;height:330px;z-index:5;cursor:pointer}
.vc-m-ovw{position:absolute;inset:0}
.vc-m-lk{position:absolute;left:0;right:0;top:100px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px}
.vc-m-lk>b{margin-top:14px;font:400 16px/1.35 var(--fsr);color:#eeeeee}
.vc-m-lk p{margin:8px 0 16px;font-size:11px;line-height:1.6;color:#b4b4b4}
.vc-m-seal{position:relative;width:139px;height:139px}
.vc-m-seal canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .25s;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.vc-m-seal canvas.on{opacity:1}
.vc-m-seal .fb{position:absolute;inset:22px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#b8404f,#6d1520 70%);transition:opacity .25s}
.vc-m-seal canvas.on+.fb{opacity:0}
.vc-m-band{position:absolute;left:0;right:0;top:220px;height:174px;z-index:8;pointer-events:none;opacity:0;background:#111111}
.vc-m-band .st6{position:absolute;inset:0}
.vc-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.vc-m-band .st6.lqon canvas{opacity:1}
.vc-m-band .lqm6{position:absolute;inset:0}
.vc-m-band .lqm6 i{position:absolute;top:50%;height:2px;margin-top:-1px;width:6%}
.vc-m-nd{position:absolute;width:124px;box-sizing:border-box;padding:8px 10px;background:var(--v4-row);border:1px solid var(--v4-ln2);font-size:11px;line-height:1.4;z-index:3}
.vc-m-nd small{display:block;font-size:9px;color:var(--v4-t3)}
.vc-m-nd b{display:block;font:400 12.5px var(--fsr)}
.vc-m-ln{position:absolute;height:1px;background:rgba(238,238,238,.45);transform-origin:0 50%;z-index:2;opacity:0}
.vc-m-ln.on{opacity:1}
.vc-m-sv{position:relative;display:inline-block;font-size:9.5px;color:var(--v4-t2);padding:0 2px 4px;margin-right:2px}
.vc-m-blk2{margin:0 0 9px;font:400 11.5px/1.65 var(--fsr);color:var(--v4-t1)}
.vc-m-blk2 b{display:block;font:600 9.5px var(--fs);color:var(--v4-t2);margin-bottom:1px}
.vc-m-spec{margin:6px 0 0;display:grid;grid-template-columns:auto 1fr;gap:2px 8px;font-size:11.5px;line-height:1.5;color:var(--ink2);max-width:300px}
.vc-m-spec dt{font-weight:600;color:var(--ink);white-space:nowrap}
.vc-m-spec dd{margin:0}
.vc-m-fade{animation:vc-m-fi 150ms linear both}
"""


# ───────────────────────── 부품 ─────────────────────────
def tap(x, y, cls=""):
    return f'<i class="vc-m-tap{" " + cls if cls else ""}" style="left:{x}px;top:{y}px" aria-hidden="true"></i>'


def h2(small, title):
    """2단 머리(시트 제목) — 위 줄 = 앱에 이미 있는 상위 화면 이름."""
    return f'<div class="vc-m-h2"><small>{small}</small><b>{title}</b></div>'


def tri():
    return '<i class="vc-m-tri" aria-hidden="true"></i>'


def cnt(a, b, cls):
    """숫자 띠 — 위 a · 아래 b 두 숫자. transform으로 어느 쪽을 보일지 정한다."""
    return f'<span class="vc-m-cn {cls}"><span><i>{a}</i><i>{b}</i></span></span>'


def ctl(ms, rm=True, w=False):
    return (f'<div class="vc-m-ctl{" w" if w else ""}"><button type="button" data-vcm-go>다시</button>'
            + ('<button type="button" data-vcm-rm aria-pressed="false">동작 줄이기</button>' if rm else "")
            + f'<input type="range" min="0" max="{ms}" step="10" value="{ms}" data-vcm-scrub aria-label="시간 끌기"><output>{ms}ms</output></div>')


def demo(key, body, ms, label, sub, compose, light=False, rm=True, h=620):
    """움직임 데모 한 대 — 「다시」 · 「동작 줄이기」 · 시간 끌기 + Compose 한 줄."""
    cls = f"v4 v4g-ink vc-m vc-m-{key}"
    f = phone(f'<div class="v4-v vc-m-v">{body}</div>', "ink", not light, cls=cls, label=label, sub=sub, h=h)
    f = f.replace('<figure class="pf ', f'<figure data-vcm="{key}" data-ms="{ms}" class="pf ', 1)
    f = f.replace("</figcaption>", f'<p class="vc-m-cp">Compose: <code>{compose}</code></p></figcaption>', 1) if compose else f
    return f.replace("</figure>", ctl(ms, rm) + "</figure>")


# ═════════════════════════ 1. 스플래시 ═════════════════════════
def splash_layer(light=False, x=True):
    cls = "vc-m-spl" + (" lt" if light else "") + (" x" if x else "")
    return (f'<div class="{cls}" role="img" aria-label="Civilight 시작 장면">'
            '<i class="ru t"></i><div class="nm">CIVILIGHT</div><i class="ru b"></i></div>')


def _bottom(btn_attrs=""):
    return ('<div class="vc-m-bt"><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p><i>오늘 9:12</i>'
            f'<div class="nv"><span>{ic("chev", 18, 1.6, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs=btn_attrs)}<span>{ic("chevr", 18, 1.6)}</span></div>'
            '<div class="dt"><i class="on"></i><i></i><i></i><i></i><em>+</em></div></div>')


def _tp():
    return f'<div class="tp"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'


def home_still():
    """사무소 정지 그림(현상 액자 보기 — 처음 값). 무대 자리는 표지 그림 액자로 대신."""
    return f'<div class="vc-m-home">{_tp()}<div class="fr">{art("palace", 120, 166)}</div>{_bottom()}</div>'


def _home_ui(btn_attrs=""):
    return f'<div class="vc-m-hui">{_tp()}{_bottom(btn_attrs)}</div>'


def _stage(flip=False, bud=90000):
    card = '<canvas class="cardcv" aria-hidden="true"></canvas>' if flip else ""
    fl = ' data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6"' if flip else ""
    lab = "현상 액자 — 아크릴 두 장 사이의 표지 그림" if flip else "빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"
    return (f'<div class="lqst hm6 fb vc-m-stg" data-bud="{bud}" data-lit="1" data-hue="{HUE0}" data-cmode="ga"{fl}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="{lab}"></canvas>{card}</div>')


def splash_live():
    body = '<div class="vc-m-fx">' + _stage(flip=True) + _home_ui() + '</div>' + splash_layer()
    return demo("sp", body, 1600, "① 시작 장면 — 먹 위 괘선 → 「CIVILIGHT」 → 사무소 (합 1600ms, 새 효과)",
                "0프레임 = 시스템 스플래시와 같은 먹 #111111. 150ms부터 위 · 아래 괘선이 가운데 마름모에서 양쪽으로 그어지고(300 표준), "
                "450ms에 「CIVILIGHT」가 찍힌다(투명도 150). 650ms 멈춰 읽힌 뒤 1250ms부터 사무소로 교차 페이드 350(선형). "
                "뒤의 사무소 무대는 앱 효과 원본 그대로(현상 액자 보기 — 처음 값). 강제 재생 · 누르기로 건너뛰지 않음(앱 그대로).",
                "Box { Canvas { drawLine(가운데 ± w/2 · p) } ; Text(alpha = a) } — Animatable 하나(0→1600)로 p · a · 교차 페이드를 모두 읽음, 셰이더 없음",
                rm=False)


def splash_light():
    body = home_still() + splash_layer(light=True)
    return demo("spw", body, 1600, "② 밝게 — 바탕 #F9F9F9(앱 시스템 스플래시 그대로)",
                "같은 시간표. 괘선 rgba(32,32,32,.42) · 마름모 #646464 · 글 #202020. 사무소 무대는 밝은 테마에서도 먹(앱 StageInk)이라, "
                "교차 페이드 350ms 동안 밝은 바탕이 먹 무대로 바뀐다 — 지금 앱의 액체 은 스플래시도 같다(앱 그대로).",
                "같음 — 색만 MaterialTheme.colorScheme(background · onSurfaceVariant)", light=True, rm=False)


def splash_rm():
    return phone('<div class="v4-v vc-m-v">' + home_still() + '</div>', "ink", True, cls="v4 v4g-ink vc-m",
                 label="③ 동작 줄이기 — 장면 없음(앱 그대로)",
                 sub="시스템 「애니메이션 삭제」면 장면을 그리지 않고, 시스템 스플래시(먹 단색) 다음 바로 사무소(Root.kt 266–267). 「큰 연출」만 끈 경우는 지금 앱처럼 먹 한 방울(InkDropSplash, Root.kt 252)이 대신 돈다. "
                     "앱 Fx.live = 큰 연출 && !동작 줄이기(Fx.kt 87), 먹 한 방울도 동작 줄이기면 바로 끝(AppIcons.kt 57).")


FILM = [(0, "시스템 스플래시와 같은 먹"), (300, "괘선이 가운데서 양쪽으로"), (450, "괘선 다 그음"), (525, "「CIVILIGHT」 찍히는 중"),
        (900, "멈춤 — 읽힘"), (1425, "사무소로 교차 페이드"), (1600, "사무소")]


def splash_film(light=False):
    fr = "".join(f'<div class="fm"><div class="bx"><div class="in vc-m-go" style="--t:-{t}ms">{home_still()}{splash_layer(light=light)}</div></div>'
                 f'<div class="fc">{t}ms<b>{cap}</b></div></div>' for t, cap in FILM)
    nm = "⑤ 밝게 — 같은 일곱 장" if light else "④ 단계 띠 — 같은 시간표를 멈춰 뽑은 일곱 장"
    sub = ("밝은 바탕에서 같은 시각. 끝 두 장은 먹 무대로 넘어간다(앱 그대로)." if light else
           "①과 같은 CSS 시간표를 그 시각에 멈춘 그림(1/3 축소). 0ms는 시스템 스플래시 단색과 같아 이어받는 순간 이음매가 없다. 사무소 무대는 정지 그림(액자)으로 대신.")
    return (f'<figure class="pf vc-m vc-m-filmf"><div class="vc-m-film{" lt" if light else ""}">' + fr + '</div>'
            f'<figcaption><b>{nm}</b><span>{sub}</span></figcaption></figure>')


SPLASH_STEPS = [
    ("0", "—", "—", "시스템 스플래시 = 먹 #111111(밝게 #F9F9F9), 아이콘 투명 — 앱 themes.xml 그대로, 바꿀 것 없음", "그대로"),
    ("0–150", "150", "—", "한 박 멈춤 — 앱이 창을 이어받는 첫 프레임이 단색과 같게", "—"),
    ("150–450", "300", "표준 (.2, 0, 0, 1)", "위 · 아래 괘선(1dp, 폭 224dp, 양 끝 옅게)이 가운데 마름모(6dp)에서 양쪽으로 — 마름모는 150ms에 바로", "그리지 않음"),
    ("450–600", "150", "표준", "「CIVILIGHT」 세리프 24sp · 자간 .46em 찍힘(투명도만)", "그리지 않음"),
    ("600–1250", "650", "—", "멈춤 — 이름이 읽히는 시간", "—"),
    ("1250–1600", "350", "선형", "사무소로 교차 페이드(앱 SPLASH_CROSSFADE 350 그대로)", "—"),
]


def splash_table():
    h = "<tr><th>ms</th><th>길이</th><th>곡선</th><th>무엇이</th><th>동작 줄이기</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in SPLASH_STEPS) + "</table>"


SPLASH_NOTES = (
    '<h3 style="margin-top:20px">시간표 — 합 1600ms (지금 앱 1600 + 350 = 1950보다 350 짧음)</h3>' + splash_table()
    + '<p class="note v4-ref"><b>안드로이드 SplashScreen API에서 되는 것 · 안 되는 것</b><br>'
      '· 시스템 스플래시는 단색 하나(<code>windowSplashScreenBackground</code>)와 아이콘뿐이다. 지금 앱은 <code>splash_bg</code> 밝게 #F9F9F9 / 밤 #111111, 아이콘 <code>splash_blank</code>(투명) — '
      '변형 C의 바탕(먹 #111111 · 밝게 #F9F9F9)과 <b>똑같아서 themes.xml은 바꿀 것이 없다</b>.'
      '<br>· 이 단색은 테마별이 아니라 밝게 / 어둡게 두 벌로만 고정된다 — 탐정 테마가 아닌 다른 테마도 같은 단색으로 시작한다(지금도 그렇다).'
      '<br>· 괘선 · 글자는 시스템 스플래시 안에 넣을 수 없다(아이콘 자리 하나뿐이고 애니메이션 아이콘은 API 31+ AVD 한 개 · 1000ms 상한). 그래서 장면은 앱이 이어받은 뒤 Compose로 그린다 — 지금 앱과 같은 방식(MainActivity.kt 41 <code>installSplashScreen()</code> → Root.kt 265–267).'
      '<br>· <code>setKeepOnScreenCondition</code>은 쓰지 않는다. 0–150ms를 단색으로 두어 시스템 스플래시 → 앱 첫 프레임이 같은 그림이 되게 했다.'
      '<br>· 강제 재생(누르기로 건너뛰지 않음 · 일찍 끊지 않음) · 액티비티를 새로 만들 때마다(MainActivity.kt 54 playIntro = firstLaunch = savedInstanceState == null — 회전 · 접기로 다시 만들면 안 돎) · 동작 줄이기면 장면 없음 — 모두 지금 앱 규칙 그대로.</p>'
    + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 지금 앱 탐정 시작 장면(액체 은 방울 → 「C」 → Civilight, WebGL)을 괘선 + 글자 장면으로 바꾼다 — 「(새 효과)」. '
      '② 길이를 1600 + 350에서 합 1600으로 줄였다(브리프 C 「합계 1600ms 이하」). ③ 변형 정의(var_c META)의 「큰 가는 숫자」는 넣지 않았다 — 시작 장면에 보일 앱 숫자가 없고 브리프 2 C 절은 괘선 · 글자만 말한다. '
      '④ 이름은 앱 세리프로(실버니아 글꼴은 앱에 넣을 수 없음).</p>'
)


# ═════════════════════════ 2. 모션 ═════════════════════════
BOOKS = [("은빛 궁전의 밤", "오늘 9:41", "palace", True), ("왕립 감찰원 기록", "어제 23:12", "archive", False), ("실버리움 연구 노트", "12월 2일", "lab", False)]


def _book(t, d, k, fav, cls=""):
    st = f'<span class="st">{ic("star", 11)}</span>' if fav else ""
    return (f'<div class="vc-m-bk{" " + cls if cls else ""}"><span class="cv">{art(k, 84, 112)}</span>'
            f'<span class="tl">{st}<b>{t}</b><span class="mo">{ic("more", 15, 1.6)}</span></span><i>{d}</i></div>')


def _library(active="3", arch="1", counts=None, x_last=False, arch_link=None):
    c = counts or (f'<span>진행 중 {num(active)}</span><span>보관 {num(arch)}</span>')
    books = "".join(_book(*b, cls="x" if (x_last and i == 2) else "") for i, b in enumerate(BOOKS))
    return (top("서재", small="CIVILIGHT", right=("v4_fopen",)) + '<div class="vc-m-sc">'
            + f'<div class="vc-m-cnt">{c}</div>'
            + f'<div class="vc-m-sh"><b>진행 중</b><span>보관 {arch_link or arch} ›</span></div>'
            + f'<div class="vc-m-shelf">{books}</div></div>')


def d1_sheet():
    sheet = ('<div class="v4-pn v4-sheet"><span class="hdl"></span>' + h2("서재", "새 프로젝트")
             + '<div class="vc-m-fl"><div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
             + '<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + '</div></div>')
    body = (_library() + pill("새 프로젝트", "pr", icon="plus", cls="vc-m-fab") + '<div class="v4-dim"></div>' + sheet
            + tap(232, 575, "a") + tap(78, 578, "b"))
    return demo("d1", body, 2200, "D1 · 시트 열고 닫기 — 서재 「새 프로젝트」",
                "누르면: 스크림 200 표준(앱 BackdropMotion) · 시트 450 강조 감속(아래에서) · 제목 칸 보라 테 150(앱 보라 — 고름). "
                "「취소」: 시트 300 강조 가속 · 스크림 150. 시트 제목은 띠 없이 2단 머리(위 줄 = 상위 화면 「서재」). 글쇠판은 그리지 않음.",
                "AnimatedVisibility(slideInVertically(tween(450, EmphasizedDecelerate)) { it }, slideOutVertically(tween(300, EmphasizedAccelerate)) { it }) — 앱 ModalBottomSheet 기본 움직임을 바꾸려면 시트 판을 직접 그려야 함")


def d2_dialog():
    dlg = ('<div class="v4-pn v4-dlg">' + band("「실버리움 연구 노트」를 삭제할까요?", sm=True)
           + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
           + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + '</div></div>')
    books = _book("실버리움 연구 노트", "12월 2일", "lab", False) + _book("동쪽 회랑의 편지", "11월 30일", "letters", False)
    body = (top("서재", small="CIVILIGHT", right=("v4_fopen",)) + '<div class="vc-m-sc">'
            + f'<div class="vc-m-cnt"><span>진행 중 {num(3)}</span><span>보관 {num(2)}</span></div>'
            + '<div class="vc-m-sh"><b>보관</b><span>진행 중 3 ›</span></div>'
            + f'<div class="vc-m-shelf">{books}</div></div>'
            + '<div class="v4-dim"></div>' + dlg + tap(118, 367, "b"))
    return demo("d2", body, 2000, "D2 · 확인 창 — 영구 삭제 (붓질 띠는 이 제목 한 곳)",
                "책 ⋮ › 「삭제」(Library.kt 474)를 고른 다음부터. 열기: 스크림 200 · 창 300 강조 감속(투명도 0→1 · 크기 .96→1). 붓질 띠는 창과 함께 나타나고 따로 움직이지 않는다. "
                "닫기(「취소」): 창 150 강조 가속(→ .98) · 스크림 150. 글 · 위험 단추 자리(오른쪽)는 앱 그대로(Library.kt 395–403).",
                "CvAlertDialog 내용에 graphicsLayer { alpha = a; scaleX = s; scaleY = s } — Animatable(tween(300, EmphasizedDecelerate)) / 닫기 tween(150, EmphasizedAccelerate)")


BLOCKS = [("리안", "자물쇠는 처음부터 잠겨 있었군요."), ("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."),
          ("", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."), ("리안", "그렇다면 은은 틈으로 스며 나간 겁니다.")]


def _blocks(x=None):
    out = ""
    for i, (w, t) in enumerate(BLOCKS):
        b = f"<b>{w}</b>" if w else ""
        out += f'<div class="vc-m-blk{" x" if i == x else ""}">{b}{t}</div>'
    return out


def d3_toast():
    t = toast("블록을 삭제했어요", "되돌리기", cls="vc-m-t")
    body = (top("사라진 은 식기", small="원고", lead="back", right=("more",)) + f'<div class="vc-m-sc" style="padding-top:10px">{_blocks(x=1)}</div>' + t)
    return demo("d3", body, 2800, "D3 · 괘선 알림 — 원고 「블록을 삭제했어요」 (새 효과)",
                "블록 메뉴 › 삭제 뒤: 블록이 150 사라지고 높이 200 강조 가속으로 접힘 → 450ms부터 알림 판 150 · 위 · 아래 괘선 300 표준(가운데 마름모만 먼저, 양쪽으로 잘라 드러냄 — 늘이지 않음) · "
                "글 · 「되돌리기」 150(+150). 사라짐 150 강조 가속. 앱은 「길게」(10초, Editor.kt 368) — 데모는 줄임.",
                "CvSnackbarHost 안 Canvas { drawLine(Offset(cx − w/2 · p, y), Offset(cx + w/2 · p, y)) }, p = animateFloatAsState(tween(300, easing = Standard)); 글 AnimatedVisibility(fadeIn(tween(150, 150)))")


CHS = [("연회의 밤", "블록 31 · 왕비 엘리너: 오늘 밤의 은 식기는 선왕께서 남기신 것이에요."), ("사라진 은 식기", "블록 24 · 리안: 자물쇠는 처음부터 잠겨 있었군요."),
       ("동쪽 회랑", "블록 12 · 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("집사의 알리바이", "블록 3 · 에드먼드 그레이: 열쇠는 밤새 제 허리춤에 있었습니다."),
       ("왕비의 편지", "비어 있음"), ("시종단의 증언", "블록 8 · 마거릿 인: 식기장 열쇠는 둘이에요."), ("새벽의 회랑", "비어 있음")]


def _chrow(t, s, i=0, cls=""):
    return (f'<div class="vc-m-ch{" " + cls if cls else ""}" style="--i:{min(i, 5)}"><span class="tx"><b>{t}</b><i>{s}</i></span>'
            f'<span class="mo">{ic("more", 16, 1.6)}</span></div>')


def _chlist(n=7, x=None):
    return "".join(_chrow(t, s, i, "x" if i == x else "") for i, (t, s) in enumerate(CHS[:n]))


def d4_rows(light=False):
    body = (top("원고", small="은빛 궁전의 밤", right=()) + f'<div class="vc-m-sc">{_chlist()}</div>'
            + pill("새 장", "pr", icon="plus", cls="vc-m-fab"))
    key = "d4l" if light else "d4"
    if light:
        return demo(key, body, 500, "D4 · 밝게 — 같은 놓임, 바탕 #F9F9F9 · 행 #FFFFFF",
                    "같은 시간표. 행 = 흰 판 + 1px rgba(0,0,0,.12), 보조 글 #646464. 금 · 남청 0곳(지금 항목이 없는 목록).",
                    "D4와 같음", light=True)
    return demo(key, body, 500, "D4 · 행이 차례로 놓임 — 원고 장 목록 (새 효과)",
                "화면에 들어오거나 목록이 바뀐 순간 한 번: 행마다 200ms 강조 감속(8dp 아래에서 · 투명도 0→1), 30ms 간격, 여섯째부터는 함께(최대 6). "
                "스크롤로 새로 보이는 행 · 되돌아온 화면에는 다시 하지 않음. 장 행 글(제목 · 블록 N · 마지막 줄 · ⋮) · FAB 「새 장」은 앱 그대로.",
                "LazyColumn itemsIndexed { i, c -> Modifier.graphicsLayer { alpha = p; translationY = 8.dp.toPx() * (1 − p) } }, p = Animatable(0f).animateTo(1f, tween(200, delayMillis = min(i, 5) * 30, easing = EmphasizedDecelerate))")


def d5_indicator():
    items = [("vc_m_dash", "개요"), ("quill", "원고"), ("nodes", "추리 보드"), ("wiki", "위키"), ("vc_m_staro", "즐겨찾기", "2")]
    pis = "".join(f'<div class="vc-m-pi pi{i}{" on" if i == 0 else ""}">{ic(it[0], 17, 1.5)}{it[1]}'
                  + (f'<span class="e">{it[2]}</span>' if len(it) > 2 else "") + '</div>' for i, it in enumerate(items))
    panel = ('<div class="vc-m-wp"><h4>은빛 궁전의 밤</h4><i class="ln"></i>'
             f'<div class="sq"><span>{ic("book", 16, 1.5)}</span><span>{ic("vc_m_tune", 16, 1.5)}</span><span>{ic("vc_m_staro", 16, 1.5)}</span></div>'
             f'<div class="fd">{ic("search", 14, 1.5)}이 프로젝트 검색</div>'
             f'<div class="vc-m-pl"><div class="vc-m-ind">{tri()}</div>{pis}</div>'
             '<div class="vc-m-lb">장</div>'
             f'<div class="vc-m-pd">{num(1)}연회의 밤</div><div class="vc-m-pd">{num(2)}사라진 은 식기<i class="w" aria-label="쓰는 중"></i></div>'
             '</div>')
    head = ('<div class="v4-top"><span class="tt"><small>은빛 궁전의 밤</small><b class="tt0">개요</b><b class="tt1">원고</b><b class="tt2">위키</b></span>'
            f'<span class="ib">{ic("more", 18, 1.5)}</span></div>')
    p0 = ('<div class="pane p0"><div class="vc-m-ov">' + row("원고", "5장", icon="quill") + row("위키", "9문서", icon="wiki")
          + row("추리 보드", "카드 6", icon="nodes") + '</div></div>')
    p1 = '<div class="pane p1">' + "".join(_chrow(t, s) for t, s in CHS[:5]) + '</div>'
    p2 = ('<div class="pane p2"><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px">'
          + "".join(_card(*p) for p in PAGES[:6]) + '</div></div>')
    body = panel + f'<div class="vc-m-wr">{head}{p0}{p1}{p2}</div>' + tap(70, 194, "a") + tap(70, 272, "b")
    f = wide(f'<div class="v4-v vc-m-v">{body}</div>', "ink", True,
             label="D5 · 지금 항목 띠 옮겨 감 — 펼친 화면 프로젝트 패널 (새 효과)",
             sub="폰은 패널 항목을 누르면 서랍이 닫혀(Root.kt 357 onNavigated = 닫힘) 띠가 옮겨 가는 것이 보이지 않는다 — 그래서 늘 보이는 펼친 화면 패널(폴드8 안쪽)로 그렸다. "
                 "누르면 ▶ + 3dp 남청 띠 + 남청 면이 한 덩이로 다음 줄로 300ms 강조 감속, 아이콘 색 150. 앱은 지금 바로 바뀜(ProjectPanel.kt 299). "
                 "오른쪽 화면 바뀜은 여기선 150 교차 페이드 — 실제 앱은 개요 · 원고 · 위키 사이 = 수은 막 760(효과 구역 V4). 축척 ×0.76(840dp → 640px)이라 48dp 줄 = 37px. 패널은 발췌 — 앱의 장 3–5 · 「최근 위키 문서」 · 「앱 설정」은 줄였다.",
             w=640, h=460)
    f = f.replace('<figure class="pf wide">', '<figure data-vcm="d5" data-ms="2000" class="pf wide v4 v4g-ink vc-m vc-m-d5">', 1)
    f = f.replace("</figcaption>", '<p class="vc-m-cp">Compose: <code>패널 목록 위 한 겹 Box(Modifier.offset { IntOffset(0, y.roundToPx()) }), y = animateDpAsState(줄 높이 × 고른 차례, tween(300, easing = EmphasizedDecelerate)) — PanelItem의 면 · 막대는 그리지 않고 이 한 겹이 대신</code></p></figcaption>', 1)
    return f.replace("</figure>", ctl(2000, True, w=True) + "</figure>")


def d6_count():
    c = (f'<span>진행 중 <span class="v4-num">{cnt(2, 3, "cA")}</span></span>'
         f'<span>보관 <span class="v4-num">{cnt(1, 2, "cB")}</span></span>')
    menu = ('<div class="v4-pn vc-m-mn" style="right:14px;top:326px">' + row("즐겨찾기에 추가", icon="vc_m_staro") + row("이름 · 소개 수정", icon="vc_m_edit")
            + row("파일로 내보내기", icon="vc_m_export") + row("보관", icon="vc_m_arch") + '</div>')
    t = toast("「실버리움 연구 노트」를 보관했어요", "되돌리기", cls="vc-m-t")
    body = _library(arch="1", counts=c, x_last=True, arch_link=cnt(1, 2, "cB")) + menu + t + tap(280, 307, "a") + tap(110, 468, "b") + tap(248, 527, "c")
    return demo("d6", body, 3000, "D6 · 숫자 바뀜 — 서재 「진행 중 · 보관」 (새 효과)",
                "⋮ → 메뉴 150 강조 감속(⋮ 자리에서 펴짐) → 「보관」 → 책이 200 강조 가속으로 빠짐 · 같은 순간 큰 숫자가 바뀜: 줄면 새 숫자가 위에서 내려오고(진행 중 3 → 2), "
                "늘면 아래에서 올라옴(보관 1 → 2), 200ms 강조 감속 → 괘선 알림 + 되돌리기 → 되돌리면 거꾸로. 값이 바뀌는 순간에만 — 처음 보일 때 · 스크롤에는 움직이지 않음.",
                "AnimatedContent(count, transitionSpec = { val up = targetState > initialState; (slideInVertically(tween(200, easing = EmphasizedDecelerate)) { if (up) it else −it } + fadeIn(tween(200))) togetherWith (slideOutVertically(tween(200)) { if (up) −it else it } + fadeOut(tween(150))) })")


CAT_IC = {"person": "person", "nation": "flag", "faction": "vc_m_shield", "place": "place", "term": "book", "event": "event"}
CATS = [("person", "인물"), ("nation", "국가"), ("faction", "세력"), ("place", "장소"), ("term", "용어"), ("event", "사건")]
CAT_NAME = dict(CATS)
PAGES = [("에드먼드 그레이", "person", True, "연회장 집사. 서른 해째 은 식기를 맡았다."), ("은 식기 도난", "event", True, "연회 다음 날 아침, 은 식기 넷이 사라졌다."),
         ("리안", "person", False, "왕궁에 불려 온 탐정."), ("식기장", "place", False, "연회장 옆 은 식기 보관장."),
         ("마거릿 인", "person", False, "식기장 열쇠를 맡은 하녀."), ("실버리움", "term", False, "녹으면 틈으로 스미는 은."),
         ("동쪽 회랑", "place", False, "식기장으로 이어지는 복도."), ("왕비 엘리너", "person", False, "연회를 연 왕비."),
         ("궁전 시종단", "faction", False, "궁전 살림을 맡은 시종들.")]


def _card(t, cat, fav, desc, i=0, cls=""):
    st = f'<span class="st">{ic("star", 11)}</span>' if fav else ""
    return (f'<div class="vc-m-cd{" " + cls if cls else ""}" style="--i:{min(i, 5)}"><i class="h">{ic(CAT_IC[cat], 12, 1.5)}{CAT_NAME[cat]}</i>'
            f'<b>{t}{st}</b><span>{desc}</span></div>')


def _tabs(sel="all"):
    n = {c: sum(1 for p in PAGES if p[1] == c) for c, _ in CATS}
    out = [f'<span class="t0{" on" if sel == "all" else ""}" data-t="all"><span class="o">{ic("vc_m_all", 16, 1.5)}</span><span class="lb">전체<em>{len(PAGES)}</em></span></span>']
    for i, (c, name) in enumerate(CATS):
        out.append(f'<span class="{"t1" if c == "person" else ""}{" on" if sel == c else ""}" data-t="{c}"><span class="o">{ic(CAT_IC[c], 16, 1.5)}</span><span class="lb">{name}<em>{n[c]}</em></span></span>')
    return '<div class="vc-m-tabs"><i class="vc-m-ring" aria-hidden="true"></i>' + "".join(out) + "</div>"


def d7_chips():
    ga = "".join(_card(*p) for p in PAGES[:6])
    gb = "".join(_card(*p, i=i) for i, p in enumerate([p for p in PAGES if p[1] == "person"]))
    fab = ('<button class="v4-pill pr vc-m-fab" style="--fw0:110px;--fw1:140px"><span><b class="l1">'
           + ic("plus", 15, 1.5) + '새 문서</b><b class="l2" style="font-weight:400">' + ic("plus", 15, 1.5) + '새 인물 문서</b></span></button>')
    body = (top("위키", small="은빛 궁전의 밤") + '<div class="vc-m-sc">' + f'<div class="vc-m-srch">{ic("search", 14, 1.5)}이름 · 본문 검색</div>'
            + _tabs() + '</div>' + f'<div class="vc-m-grid gA">{ga}</div><div class="vc-m-grid gB">{gb}</div>' + fab + tap(80, 142))
    return demo("d7", body, 900, "D7 · 분류 탭 → 목록 — 위키 (새 효과)",
                "「인물」을 누르면: 지금 고리(1px 원 — 위키 화면 탭과 같은 모양)가 「전체」에서 「인물」로 300 강조 감속으로 미끄러지고 글 진하게 150 · 앞 카드 150 사라짐 → "
                "인물 카드가 D4처럼 차례로 놓임(200 · 30ms 간격) · 떠 있는 단추 글 「새 문서」 → 「새 인물 문서」 150 겹쳐 바뀜 + 폭 300 표준. 고른 탭을 다시 누르면 전체(앱 그대로).",
                "탭 줄 뒤 한 겹 고리: x = animateDpAsState(tween(300, easing = EmphasizedDecelerate)); 카드 = D4의 놓임; FAB 글 AnimatedContent(fadeIn(tween(150)) togetherWith fadeOut(tween(150))) + animateContentSize(tween(300, easing = Standard))")


def d8_archive():
    menu = ('<div class="v4-pn vc-m-mn" style="right:14px;top:218px">' + row("제목 수정", icon="vc_m_edit") + row("위로 옮기기", icon="vc_m_up")
            + row("아래로 옮기기", icon="vc_m_dn") + row("보관", icon="vc_m_arch") + '</div>')
    t = toast("「동쪽 회랑」을 보관했어요", "되돌리기", cls="vc-m-t")
    body = (top("원고", small="은빛 궁전의 밤", right=()) + f'<div class="vc-m-sc">{_chlist(5, x=2)}</div>'
            + pill("새 장", "pr", icon="plus", cls="vc-m-fab") + menu + t + tap(268, 210, "a") + tap(110, 357, "b") + tap(248, 527, "c"))
    return demo("d8", body, 3200, "D8 · 보관 + 되돌리기 — 원고 장 목록",
                "⋮ → 메뉴 150 강조 감속 → 「보관」 → 행이 150 사라지고 높이 200 강조 가속으로 접힘(아래 행이 따라 올라옴) → 괘선 알림 「「동쪽 회랑」을 보관했어요」 + 되돌리기(Manuscript.kt 131) → "
                "되돌리면 자리가 200 강조 감속으로 벌어지고 행이 다시 놓임(투명도 나중). 밀어서 보관하기는 없음(앱 그대로 ⋮ 메뉴).",
                "LazyColumn items(key = id) { Modifier.animateItem(fadeInSpec = tween(200, easing = EmphasizedDecelerate), fadeOutSpec = tween(150), placementSpec = tween(200, easing = EmphasizedAccelerate)) }")


AR = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘", "palace"),
      ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들. · 어제", "archive"),
      ("동쪽 회랑의 편지", "봉인된 편지 한 통. · 12월 14일", "letters"),
      ("실버리움 연구 노트", "틈으로 스미는 은. · 12월 2일", "lab")]


def d9_drag():
    rows = ""
    for i, (t, d, k) in enumerate(AR):
        cls = "m" if i == 2 else ("s" if i == 1 else "")
        rows += (f'<div class="r{" " + cls if cls else ""}" style="top:{i * 63}px"><span class="gp">{ic("vc_m_grip", 16, 1.2)}</span>'
                 f'<span class="cv">{art(k, 32, 43)}</span><span class="tx"><b>{t}</b><i>{d}</i></span><span class="mo">{ic("more", 16, 1.6)}</span></div>')
    head = ('<div class="v4-top" style="padding-right:8px"><span class="ld">' + ic("x", 18, 1.5) + '</span>'
            '<span class="tt"><small>즐겨찾기 4개</small><b>사무소 정리</b></span>' + pill("완료", "pr") + '</div>'
            '<div class="vc-m-hn">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>')
    body = (head + f'<div class="vc-m-ar">{rows}<div class="end">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div></div>'
            + '<div class="vc-m-an">「동쪽 회랑의 편지」 — 2번째 자리로</div>' + tap(31, 118 + 126 + 28, "h"))
    return demo("d9", body, 2000, "D9 · 끌어 순서 바꾸기 — 사무소 정리 (앱 그대로)",
                "손잡이를 끌면 바로(행 몸통은 길게 누른 뒤 — 앱 HomeArrange.kt 259 · 276) 들림: 크기 그대로 + 그림자 6dp + 테 1.5dp 진하게 + 바탕 한 단 밝게, 전환 없이 바로(앱 318–321 — 변형 C에서 금 · 보라를 더하지 않음) → 손가락을 그대로 따라감 → "
                "반 칸을 넘으면 옆 줄이 160ms로 비켜남(앱 257) → 놓으면 바로 제자리(앱 snap — 놓임 움직임 없음) · 안내 「… — 2번째 자리로」(앱 126). 행 바탕만 변형 C.",
                "앱 그대로: Modifier.shadow(6.dp) + border(1.5.dp, onSurface) · 비켜남 animateDpAsState(tween(160)) · 놓을 때 · 손을 따라가는 줄은 snap()")


def d10_push():
    cards = "".join(_card(*p, cls="vc-m-hit" if i == 0 else "") for i, p in enumerate(PAGES[:6]))
    a = ('<div class="vc-m-pa">' + top("위키", small="은빛 궁전의 밤")
         + f'<div class="vc-m-sc"><div class="vc-m-srch">{ic("search", 14, 1.5)}이름 · 본문 검색</div></div><div class="vc-m-grid">{cards}</div></div>')
    b = ('<div class="vc-m-pb">' + top("에드먼드 그레이", small="위키 · 인물", lead="back", right=("star", "lock", "more"))
         + '<div class="vc-m-sc"><div class="vc-m-dh"><span class="pt">' + art("butler", 56, 56) + '</span><div><b>에드먼드 그레이<span class="st">' + ic("star", 12) + '</span></b>'
         '<p>연회장 집사. 서른 해째 은 식기를 맡았다.</p></div></div>'
         '<div class="vc-m-ib"><div><i>소속</i>궁전 시종단</div><div><i>직책</i>연회장 집사</div></div>'
         '<p class="vc-m-pp">서른 해째 연회장의 은 식기를 맡아 온 집사. 식기장 열쇠는 늘 허리춤에 두었다고 말한다. 연회 다음 날 아침, 가장 먼저 식기장이 비었음을 알렸다.</p></div></div>')
    body = a + b + tap(80, 165, "a") + tap(24, 49, "b")
    return demo("d10", body, 2200, "D10 · 화면 이동 — 위키 목록 → 문서 → 뒤로 (앱 그대로)",
                "앞으로: 들어오는 화면이 폭 1/8에서 밀려 들어옴 + 나타남 300 강조 감속, 나가는 화면 150 사라짐. 뒤로: 나가는 화면 1/8 밀려 나감 + 사라짐 200 강조 가속, 들어오는 화면 300 나타남. "
                "값은 앱 Root.kt 404–413 그대로 — 변형 C는 화면 이동을 바꾸지 않는다.",
                "앱 그대로: slideInHorizontally(tween(300, easing = EmphasizedDecelerate)) { it / 8 } + fadeIn(tween(300)) togetherWith fadeOut(tween(150))")


TOKENS = [
    ("CvMotion (앱)", "Standard (.2, 0, 0, 1) · EmphasizedDecelerate (.05, .7, .1, 1) · EmphasizedAccelerate (.3, 0, .8, .15) · 150 / 300 / 450 / 900", "앱 Components.kt 79–88 그대로", "0(즉시)"),
    ("vc.rows (새 효과)", "200 강조 감속 · 8dp 아래에서 + 투명도 · 30ms 간격, 최대 6", "<b>200은 앱 사다리 밖</b>(앱은 나가는 화면 200에만 씀). 앱 목록은 지금 등장 움직임 없음", "즉시(간격 0)"),
    ("vc.indicator (새 효과)", "300 강조 감속 — ▶ · 띠 · 면이 한 덩이로", "= CvMotion.Medium + EmphasizedDecelerate. 앱 PanelItem은 바로 바뀜", "즉시"),
    ("vc.sheet", "오름 450 강조 감속 / 내림 300 강조 가속", "= Long / Medium. 앱은 M3 ModalBottomSheet 기본(값은 확인하지 않음 — M3 기본 스프링)", "즉시"),
    ("vc.dialog", "300 강조 감속(.96→1 + 투명도) / 150 강조 가속(→ .98)", "= Medium / Short. 앱 CvAlertDialog(Overlays.kt 136) — M3 기본, 값 확인 안 함", "즉시"),
    ("vc.menu", "150 강조 감속(⋮ 자리에서 .92→1) / 150 강조 가속", "= Short. 앱 DropdownMenu M3 기본", "즉시"),
    ("vc.rule (새 효과)", "300 표준 — 가운데 마름모에서 양쪽 · 글 150(+150)", "= Medium + Standard. 괘선 알림 · 시작 장면", "다 그린 선"),
    ("vc.count (새 효과)", "200 강조 감속 — 늘면 아래에서, 줄면 위에서", "<b>200은 사다리 밖</b>. 값이 바뀌는 순간에만", "즉시"),
    ("vc.collapse · restore (이 모듈에서 정함)", "접힘: 투명도 150 → 높이 200 강조 가속 / 되돌림: 높이 200 강조 감속 → 투명도", "브리프 표에 없는 값 — vc.rows와 같은 200에 맞춤", "즉시"),
    ("스크림", "열기 200 · 닫기 150 표준 · 검정 .32(흐림 되는 기기는 + 흐림 16dp, .40은 흐림 못 하는 기기만 — 시안은 흐림 없이)", "앱 BackdropMotion(Backdrop.kt 59–65) 그대로", "즉시"),
    ("화면 이동", "앞 = 1/8 + 나타남 300 강조 감속 · 나감 150 / 뒤 = 1/8 + 사라짐 200 강조 가속 · 들어옴 300", "앱 Root.kt 404–413 그대로", "즉시"),
    ("끌어 옮기기", "들림 = 그림자 6dp + 1.5dp 테 · 비켜남 160", "앱 HomeArrange.kt 257 · 318–321 그대로", "비켜남 즉시"),
    ("시작 장면 (새 효과)", "멈춤 150 → 괘선 300 → 글 150 → 멈춤 650 → 교차 350 = 1600", "앱 1600 + 350 = 1950보다 짧음", "장면 없음"),
]


def token_table():
    h = "<tr><th>토큰</th><th>값</th><th>앱 CvMotion과 대조</th><th>동작 줄이기</th></tr>"
    return ('<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in TOKENS) + "</table>"
            + '<p class="note v4-ref"><b>스프링을 쓰지 않은 이유</b> · 변형 C의 움직임은 「놓임」 — 서류가 책상에 놓이듯 끝에서 멈춘다. 튀면 목록이 흔들려 읽기 어렵다. '
              '그래서 되튐 없는 트윈만 쓰고, 손으로 끄는 것(끌어 옮기기)만 손가락을 그대로 따른다.</p>')


# ═════════════════════════ 3. 효과 ═════════════════════════
def vfx_fig(key, body, label, sub, acts, where, dur, rmtxt, perf):
    f = phone(f'<div class="v4-v vc-m-v"><div class="vc-m-fx" data-vfx="{key}">{body}</div></div>', "ink", True,
              cls="v4 v4g-ink vc-m", label=label, sub=sub)
    f = f.replace('<figure class="pf ', f'<figure data-vcx="{key}" class="pf ', 1)
    spec = (f'<dl class="vc-m-spec"><dt>켜지는 곳</dt><dd>{where}</dd><dt>길이</dt><dd>{dur}</dd>'
            f'<dt>동작 줄이기</dt><dd>{rmtxt}</dd><dt>폴드8</dt><dd>{perf}</dd></dl>')
    f = f.replace("</figcaption>", spec + "</figcaption>", 1)
    b = ('<div class="vc-m-ctl">' + "".join(f'<button type="button" data-vcx-act="{key}:{a}">{t}</button>' for a, t in acts)
         + '<button type="button" data-vcx-rm aria-pressed="false">동작 줄이기</button>'
         + f'<output data-vcx-lab="{key}"></output></div>')
    return f.replace("</figure>", b + "</figure>")


def v1_hourglass():
    body = _stage() + '<div class="vc-m-hit2" data-vcx-nudge role="button" aria-label="무대 누르기"></div>' + _home_ui()
    return vfx_fig("hg", body, "V1 · 모래시계 무대 — 사무소(모래시계 보기)",
                   "앱 3D 레이마칭 무대 그대로(유리 · 수은 모래 · 빛 고리 · 매달린 실). 바탕이 앱 먹 그대로라 다시 칠한 것 없음. 빛 색 = 프로젝트 색. 무대를 누르면 살짝 기울었다 돌아옴.",
                   (("nudge", "누르기"),),
                   "사무소(설정 › 화면 효과 › 사무소 보기 = 모래시계) · Home.kt 535 · 누르기 404",
                   "늘 돎(사용자가 고른 앱 무대 — 새로 더한 장식 아님) · 누르기 한 번",
                   "정지 그림(무대 멈춤)", "실측(커버, 홈 무대): 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19 → 자동 해상도 사다리(StageLadder). 평소 무대 상한 60(처음 값). 펼친 화면 · 120Hz는 미측정")


def v2_frame():
    body = _stage(flip=True) + '<div class="vc-m-hit2" data-vcx-nudge role="button" aria-label="액자 누르기"></div>' + _home_ui()
    return vfx_fig("fr", body, "V2 · 현상 액자 — 사무소(처음 보기)",
                   "앱 처음 값 「현상 액자」: 맑은 아크릴 두 장 사이 표지 그림 + 뒤 무대. 누르면 320ms 3.5% 눌림 + 무지개 띠 한 번(앱 그대로).",
                   (("nudge", "누르기 320"),),
                   "사무소(처음 보기) · Home.kt 404 frame.press()",
                   "누름 320ms(DevelopFrameStage.kt 60 · 187–189)",
                   "눌림 없음 · 정지 그림", "같은 무대 셰이더 + 카드 층 — V1과 같은 사다리. 미측정")


def _overview():
    return ('<div class="vc-m-ovw">' + top("은빛 궁전의 밤", small="프로젝트", lead="back", right=("more",))
            + '<div class="vc-m-sc"><div class="vc-m-ov">' + row("원고", "5장", icon="quill") + row("위키", "9문서", icon="wiki")
            + row("추리 보드", "카드 6", icon="nodes") + '</div></div></div>')


def v3_melt():
    trA = '<div class="hmsw vc-m-sw">' + _stage(bud=70000) + '</div>' + _home_ui('data-vcx-act="mt:fwd"')
    body = (f'<div class="lqt tr-hmopen" data-tr="hmopen"><div class="trL trA">{trA}</div><div class="trL trB">{_overview()}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    return vfx_fig("mt", body, "V3 · 녹는 전환 — 사무소 「열기」 → 개요",
                   "앱 「열기」 그대로: ① 녹기 0–850 → ② 퍼짐 700–1260 · 너울 → ③ 1400–1800 막 끝이 말리며 올라가 개요. 돌아오기 1500(같은 길 거꾸로). 개요 쪽은 변형 C 행.",
                   (("fwd", "열기 1800"), ("back", "돌아오기 1500")),
                   "사무소 「열기」 → 개요 · Home.kt 261 HomeOpenMelt",
                   "1800 / 돌아오기 1500 · 품질 낮음 = 물결 960 / 700(HomeMelt.kt 193)",
                   "그리지 않음 → 150 교차 페이드(HomeMelt.kt 225)", "3D 무대 셰이더 + 녹기 — 무대와 같은 등급, 도는 동안 전환 주사율(처음 120). 미측정")


def _chapter(title, blocks):
    bl = "".join(f'<div class="vc-m-blk2">{f"<b>{w}</b>" if w else ""}{t}</div>' for w, t in blocks)
    return top(title, small="원고", lead="back", right=("more",)) + f'<div class="vc-m-sc" style="padding-top:12px">{bl}</div>'


def v4_trans():
    c2 = _chapter("사라진 은 식기", BLOCKS[:3])
    c3 = _chapter("동쪽 회랑", [("", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")])
    wave = f'<div class="lqt tr-wave" data-tr="wave"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    ms = '<div class="vc-m-ovw">' + top("원고", small="은빛 궁전의 밤") + f'<div class="vc-m-sc">{_chlist(5)}</div></div>'
    veil = f'<div class="lqt tr-sweep vc-m-off" data-tr="sweep"><div class="trL trA">{_overview()}</div><div class="trL trB">{ms}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("tr", wave + veil, "V4 · 액체 전환 — 장 넘기기 물결 · 수은 막",
                   "앱이 고르는 규칙 그대로(LiquidNav.kt 56–79): 같은 프로젝트 장 → 장 = 물결(세 박자: 쓸고 들어옴 345 → 덮고 너울 135 → 밀려 올라가며 다음 장 480), "
                   "개요 · 원고 · 추리 보드 · 위키 사이 패널 이동 = 수은 막. 뒤로 가기에는 수은 막을 쓰지 않음.",
                   (("wave", "물결 2장 → 3장"), ("waveb", "물결 거꾸로"), ("sweep", "수은 막 개요 → 원고")),
                   "장 → 장(원고) · 패널로 개요 · 원고 · 위키 · 추리 보드 이동 / 서재 쪽 사무소 · 서재 · 즐겨찾기 · 조사 수첩 이동",
                   "물결 960 / 700 · 수은 막 760 / 570(Transitions.kt 43–47)",
                   "150 교차 페이드(Transitions.kt 91)", "2D 거리장, 전체 화면 1회 — 전환 주사율. 폴드8 미측정")


def v5_save():
    tb = ('<div class="v4-top"><span class="ld">' + ic("back", 18, 1.5) + '</span><span class="tt"><small>원고</small><b>사라진 은 식기</b></span>'
          '<span class="vc-m-sv">저장됨</span><span class="ib">' + ic("more", 18, 1.5) + '</span></div>')
    bl = "".join(f'<div class="vc-m-blk2">{f"<b>{w}</b>" if w else ""}{t}</div>' for w, t in BLOCKS)
    mo = '<div class="lqm6 vc-m-mo" data-mo="save" data-grp="vc-m"><i data-a="line" class="vc-m-svl"></i><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("sv", tb + f'<div class="vc-m-sc" style="padding-top:12px">{bl}</div>' + mo, "V5 · 저장 물결 — 원고 위 막대 「저장됨」",
                   "앱 그대로: 저장이 끝난 순간 은 방울이 떨어져(강조 가속) 「저장됨」 밑선에 닿아 퍼짐(강조 감속).",
                   (("play", "저장 900"),),
                   "원고 편집 위 막대 — 저장이 끝날 때마다(실패면 없음) · Editor.kt 593–629",
                   "900(Moments.kt SAVE)",
                   "「저장됨」 글자만(큰 연출 끔도 같음)", "위 막대 높이만 그리는 작은 2D — 순간에만. 미측정")


def v6_seal():
    lock = ('<div class="vc-m-ovw">' + top("기밀 서고", small="CIVILIGHT") + '<div class="vc-m-lk">'
            '<div class="vc-m-seal"><canvas class="vc-m-sealcv" aria-hidden="true"></canvas><i class="fb"></i></div>'
            '<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            + pill("열기", "pr", icon="unlock", attrs='data-vcx-act="sl:open"') + '</div></div>')
    inside = ('<div class="vc-m-ovw">' + top("기밀 서고", small="CIVILIGHT", right=("lock",)) + '<div class="vc-m-sc">'
              '<p class="vc-m-pp" style="font:400 10.5px/1.55 var(--fs);color:var(--v4-t2);margin:0 2px 8px">잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</p>'
              + row("은빛 궁전의 밤 · 외전", "1장까지 · 어제", icon="vault") + row("에일라 왕국 연대기", "초고 B · 12월 3일", icon="scroll") + '</div></div>')
    body = f'<div class="lqt tr-sun" data-tr="sun"><div class="trL trA">{lock}</div><div class="trL trB">{inside}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("sl", body, "V6 · 밀랍 봉인 + 검은 태양 — 기밀 서고",
                   "앱 순서 그대로: 인증 → 봉인에 금이 가고 조각이 밀려남 → 검은 태양 문(은 고리 + 바늘 72개)이 열림 → 안. 잠글 때: 문이 닫힘 → 봉인이 붓고 눌려 굳음. 밀랍 진홍은 사용자 결정 색 그대로. 인증 창은 생략.",
                   (("open", "풀기 1100 + 900"), ("close", "잠그기 650 + 1500")),
                   "서재 패널 › 기밀 서고 · LibraryLists.kt 228 · 238 · 269 · 354",
                   "풀기 1100 → 문 900 / 문 닫힘 650 → 잠금 1500(WaxSeal.kt 72–73)",
                   "끝 그림으로 바로(WaxSeal.kt 104) · 문은 150 교차 페이드", "봉인 = 176dp(LibraryLists.kt 269) 원 안 셰이더, 끝나면 정지 그림 · 문 = 전체 화면 2D 1회. 미측정")


def v7_ribbon():
    doc = (top("은 식기 도난", small="위키 · 사건", lead="back", right=("star", "lock", "more")) + '<div class="vc-m-sc">'
           + '<div class="vc-m-dh"><span class="pt">' + art("silver", 56, 56) + '</span><div><b>은 식기 도난</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p></div></div>'
           + '<div class="vc-m-ib"><div><i>때</i>에일라 력 1872 · 연회 다음 날 아침</div><div><i>장소</i>식기장 · 동쪽 회랑</div></div>'
           + '<p class="vc-m-pp">연회가 끝난 다음 날 아침, 식기장에서 선왕의 은 식기 넷이 사라졌다. 자물쇠는 잠겨 있었고 열쇠는 집사의 허리춤에 있었다.</p></div>')
    bnd = ('<div class="vc-m-band" aria-hidden="true"><div class="st6" data-st6="rib" data-bud="80000"><canvas aria-hidden="true"></canvas></div>'
           '<div class="lqm6" data-mo="solve" data-grp="vc-m"><i data-a="na" style="left:14%"></i><i data-a="nb" style="left:80%"></i><canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    t = toast("「은 식기 도난」을 보관했어요", "되돌리기", cls="vc-m-rbt", style="display:none")
    return vfx_fig("rb", doc + bnd + t, "V7 · 금 리본 + 사건 해결 — 사건 문서 보관",
                   "앱 그대로: 사건 분류 문서를 ⋮ › 보관하면 문서 가운데 220dp 띠에 금 액체 리본이 감기고 띠 가운데 은 줄기 둘이 자라 맞붙음 → 띠가 걷힘 · 누르면 바로 닫힘. 알림 = 괘선 알림(앱 Short). 금 리본 = 사용자 결정 색 그대로.",
                   (("play", "보관(사건 해결)"),),
                   "위키 › 사건 문서 ⋮ › 보관 · PageDetailScreen.kt 300–308 · 525, Solved.kt 43",
                   "리본 감기 1800 강조 감속(GoldRibbonStage.kt 69) · 해결 900 → 띠 사라짐 350",
                   "띠 없이 알림만", "220dp 띠 안 3D 레이마칭 · 리본 무대 예산 30만 px · 무대 주사율 상한. 미측정")


def v8_link():
    a = '<div class="vc-m-nd" style="left:16px;top:190px" data-a="na"><small>인물</small><b>에드먼드 그레이</b>연회장 집사</div>'
    b = '<div class="vc-m-nd" style="left:160px;top:310px" data-a="nb"><small>장소</small><b>식기장</b>은 식기 보관장</div>'
    mo = ('<div class="lqm6 vc-m-mo" data-mo="link" data-grp="vc-m"><i data-a="na"></i><i data-a="nb"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = top("추리 보드", small="은빛 궁전의 밤", right=("list",)) + a + b + '<i class="vc-m-ln" aria-hidden="true"></i>' + mo
    return vfx_fig("lk", body, "V8 · 연결 은 줄 — 추리 보드",
                   "앱 그대로: 두 카드를 이으면 앞 카드에서 은 줄이 뻗어 뒤 카드에 닿고(강조 감속) 방울 하나가 줄을 따라 건너감. 끝나면 보드의 연결선. 카드 모양은 추리 보드 모듈 몫 — 여기선 자리만.",
                   (("play", "잇기 900"),),
                   "추리 보드 노드 › 연결 → 다른 노드 · NodesScreen.kt 194 · 498",
                   "900(Moments.kt LINK) — 줄 0–495 · 방울 450–900(Moments.kt 188–189 LinkMoment, 겹침 45ms)",
                   "끝 그림 150 페이드(Moments.kt 86–89)", "줄 둘레만 그리는 2D — 순간에만. 미측정")


PERF = [
    ("모래시계 무대 · 현상 액자", "사무소 — 늘 그림(앱 그대로)", "늘 돎 · 누름 320", "<b>실측</b>(커버, 홈 무대): 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19 → 자동 해상도 사다리 1.34 → 1.0 → 0.8 → 0.67, 넘치면 30fps까지. 평소 무대 30/60/120(처음 60). 펼친 화면 · 120Hz 미측정"),
    ("녹는 전환", "사무소 「열기」 · 돌아오기", "1800 / 1500", "무대와 같은 3D 셰이더 — 미측정. 전환 주사율 60/120(처음 120)"),
    ("물결 · 수은 막 · 검은 태양", "장 → 장 · 패널 이동 · 기밀 서고 문", "960/700 · 760/570 · 900/650", "2D 거리장, 전체 화면 1회 — 미측정"),
    ("저장 물결 · 연결 은 줄 · 사건 해결", "원고 저장 · 보드 잇기 · 사건 보관", "900 · 900 · 900", "작은 면적 2D, 순간에만 — 미측정"),
    ("밀랍 봉인", "기밀 서고 잠금 · 풀기", "1500 · 1100", "작은 원 셰이더, 끝나면 정지 그림 — 미측정"),
    ("금 리본", "사건 보관 띠(220dp)", "1800 + 350", "3D 띠, 예산 30만 px — 미측정"),
    ("시작 장면 (새 효과)", "앱 열 때(액티비티 새로 만들 때)", "1600", "선 두 줄 + 글자 투명도 — 셰이더 없음, 지금 액체 은 스플래시보다 가벼움(추정 · 미측정)"),
    ("목록 놓임 · 띠 옮김 · 숫자 · 괘선 (새 효과)", "목록 · 패널 · 서재 머리 · 알림", "150–300", "graphicsLayer 변환 · 투명도만(다시 배치 없음) — 120Hz에서 프레임당 비용 낮음(추정 · 미측정). 접힘만 높이를 바꿈(animateItem 배치)"),
]


def perf_table():
    h = "<tr><th>효과</th><th>켜지는 곳</th><th>길이 ms</th><th>성능 메모 — 폴드8 120Hz</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in PERF) + "</table>"


# ═════════════════════════ JS ═════════════════════════
JS = r"""<script>(()=>{
if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;d.style.display='none';d.innerHTML='<canvas aria-hidden="true"></canvas>';document.currentScript.after(d);}
const MARKL=__MARKL__;
const cl=x=>Math.max(0,Math.min(1,x));
// ── 1 · 2절: CSS 시간표 데모 — 다시 · 동작 줄이기 · 시간 끌기 ──
const anims=f=>f.querySelector('.ph').getAnimations({subtree:true});
const out=(f,t)=>{const o=f.querySelector(':scope>.vc-m-ctl output');if(o)o.textContent=Math.round(t)+'ms';};
const play=f=>{const ph=f.querySelector('.ph');ph.classList.remove('vc-m-go');void ph.offsetWidth;ph.classList.add('vc-m-go');
  const ms=+f.dataset.ms,t0=performance.now(),r=f.querySelector('[data-vcm-scrub]');
  cancelAnimationFrame(f.__raf);const tick=now=>{const t=Math.min(ms,now-t0);out(f,t);if(r)r.value=t;if(t<ms)f.__raf=requestAnimationFrame(tick);};f.__raf=requestAnimationFrame(tick);};
const scrub=(f,t)=>{const ph=f.querySelector('.ph');cancelAnimationFrame(f.__raf);if(!ph.classList.contains('vc-m-go'))ph.classList.add('vc-m-go');
  anims(f).forEach(a=>{const tg=a.effect&&a.effect.target;if(tg&&tg.closest&&tg.closest('.vc-m-fx'))return;a.pause();a.currentTime=t;});out(f,t);};
// 고리 자리(위키 탭) — 글꼴이 뜬 뒤 잰다
const ring=f=>{f.querySelectorAll('.vc-m-tabs').forEach(tb=>{const r=tb.querySelector('.vc-m-ring'),a=tb.querySelector('.t0'),b=tb.querySelector('.t1');if(!r||!a||!b)return;
  const o=e=>e.offsetLeft+(e.offsetWidth-32)/2;r.style.setProperty('--x0',o(a)+'px');r.style.setProperty('--x1',o(b)+'px');});};
document.querySelectorAll('figure[data-vcm]').forEach(f=>{
  ring(f);
  f.querySelector('[data-vcm-go]')?.addEventListener('click',()=>play(f));
  f.querySelector('[data-vcm-rm]')?.addEventListener('click',e=>{const on=e.currentTarget.getAttribute('aria-pressed')!=='true';e.currentTarget.setAttribute('aria-pressed',on);f.querySelector('.ph').classList.toggle('vc-m-rmv',on);play(f);});
  f.querySelector('[data-vcm-scrub]')?.addEventListener('input',e=>scrub(f,+e.target.value));
});
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>document.querySelectorAll('figure[data-vcm]').forEach(ring));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){play(e.target);io.unobserve(e.target);}}),{threshold:.45});
document.querySelectorAll('figure[data-vcm]').forEach(f=>io.observe(f));

// ── 3절: 지금 앱 효과(LQ2 · GLX) — 이 모듈 보기(.vc-m-fx 안)에만 진행값을 넘긴다 ──
const init=()=>{
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const viewOf=el=>{const l=L();return l&&el?l.views.find(v=>v.el===el):null;};
  const kick=()=>{const l=L();if(l)l.freeze('.vc-m-nil',null);};
  const at=(cv,t)=>{const v=viewOf(cv);if(!v)return false;v.freeze=t;v.an={};v.dirty=true;kick();return true;};
  const fx=k=>document.querySelector(`.vc-m-fx[data-vfx="${k}"]`);
  const figOf=k=>fx(k)?.closest('figure');
  const rmOn=k=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches||!!figOf(k)?.classList.contains('vc-m-rmon');
  const lab=(k,s)=>{const o=document.querySelector(`[data-vcx-lab="${k}"]`);if(o)o.textContent=s;};
  const fade=k=>{const el=fx(k);if(!el)return;el.classList.remove('vc-m-fade');void el.offsetWidth;el.classList.add('vc-m-fade');};
  const run=(k,ms,fn)=>new Promise(res=>{if(rmOn(k)){fn(1);fade(k);res();return;}const t0=performance.now();const tick=now=>{const p=cl((now-t0)/ms);fn(p);if(p<1)requestAnimationFrame(tick);else res();};requestAnimationFrame(tick);});
  // 누르기(무대 · 액자)
  document.querySelectorAll('.vc-m-fx [data-vcx-nudge]').forEach(h=>h.addEventListener('click',()=>{const k=h.closest('.vc-m-fx').dataset.vfx;const st=h.parentElement.querySelector('.lqst.hm6');if(!st||rmOn(k)){lab(k,'동작 줄이기 — 움직임 없음');return;}st.dataset.nudge=performance.now();st.querySelectorAll('canvas').forEach(c=>{const v=viewOf(c);if(v)v.dirty=true;});kick();lab(k,k==='fr'?'눌림 320ms':'누르기');}));
  // 밀랍 봉인(GLX 'seal' 직접)
  const sealCv=document.querySelector('.vc-m-sealcv');
  const drawSeal=(t,b)=>{if(!sealCv||typeof GLX==='undefined'||!GLX||GLX.lost)return false;const r=sealCv.getBoundingClientRect();if(r.width<2)return false;
    const d=Math.min(devicePixelRatio||1,1.5),w=Math.max(2,Math.round(sealCv.offsetWidth*d)),h=Math.max(2,Math.round(sealCv.offsetHeight*d));
    const src=GLX.draw('seal',w,h,{uT:t,uB:b,uAlb:GLX.lin('#8b1e2b'),uSpec:GLX.lin(MARKL),uMet:.06,uPaper:GLX.lin('#111111'),uEmb:1,uZoom:1.42,uQs:4});if(!src)return false;
    if(sealCv.width!==w||sealCv.height!==h){sealCv.width=w;sealCv.height=h;}const g=sealCv.getContext('2d');g.clearRect(0,0,w,h);g.drawImage(src,0,src.height-h,w,h,0,0,w,h);sealCv.classList.add('on');return true;};
  if(sealCv){let n=0;const io2=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const go=()=>{if(!drawSeal(1,0)&&n++<120)requestAnimationFrame(go);};go();io2.disconnect();}}),{rootMargin:'200px'});io2.observe(sealCv);}
  const tr=(k,sel)=>fx(k)?.querySelector(sel+' canvas.lqo');
  const ACT={
    'hg:nudge':()=>fx('hg').querySelector('[data-vcx-nudge]').click(),
    'fr:nudge':()=>fx('fr').querySelector('[data-vcx-nudge]').click(),
    'mt:fwd':async()=>{const cv=tr('mt','.lqt');lab('mt',rmOn('mt')?'동작 줄이기 — 150 교차 페이드':'열기 1800ms');await run('mt',1800,p=>at(cv,p));},
    'mt:back':async()=>{const cv=tr('mt','.lqt');lab('mt',rmOn('mt')?'동작 줄이기 — 150 교차 페이드':'돌아오기 1500ms');await run('mt',1500,p=>at(cv,1-p));},
    'tr:wave':async()=>{const f=fx('tr');f.querySelector('[data-tr=sweep]').classList.add('vc-m-off');f.querySelector('[data-tr=wave]').classList.remove('vc-m-off');lab('tr','물결 960ms');await run('tr',960,p=>at(tr('tr','[data-tr=wave]'),p));},
    'tr:waveb':async()=>{const f=fx('tr');f.querySelector('[data-tr=sweep]').classList.add('vc-m-off');f.querySelector('[data-tr=wave]').classList.remove('vc-m-off');lab('tr','물결 거꾸로 700ms');await run('tr',700,p=>at(tr('tr','[data-tr=wave]'),1-p));},
    'tr:sweep':async()=>{const f=fx('tr');f.querySelector('[data-tr=wave]').classList.add('vc-m-off');const s=f.querySelector('[data-tr=sweep]');s.classList.remove('vc-m-off');at(tr('tr','[data-tr=sweep]'),0);lab('tr','수은 막 760ms');await run('tr',760,p=>at(tr('tr','[data-tr=sweep]'),p));},
    'sv:play':async()=>{const cv=fx('sv').querySelector('.lqm6 canvas.lqo');if(rmOn('sv')){at(cv,1);lab('sv','동작 줄이기 — 「저장됨」 글자만');return;}lab('sv','저장 900ms');await run('sv',900,p=>at(cv,p));},
    'sl:open':async()=>{const cv=tr('sl','.lqt');at(cv,0);if(rmOn('sl')){drawSeal(1,1);at(cv,1);fade('sl');lab('sl','동작 줄이기 — 끝 그림');return;}lab('sl','봉인 풀기 1100ms');await run('sl',1100,p=>drawSeal(1,p));lab('sl','검은 태양 900ms');await run('sl',900,p=>at(cv,p));lab('sl','끝');},
    'sl:close':async()=>{const cv=tr('sl','.lqt');if(rmOn('sl')){at(cv,0);drawSeal(1,0);fade('sl');lab('sl','동작 줄이기 — 끝 그림');return;}lab('sl','문 닫힘 650ms');await run('sl',650,p=>at(cv,1-p));lab('sl','봉인 1500ms');await run('sl',1500,p=>drawSeal(p,0));lab('sl','끝');},
    'rb:play':async()=>{const f=fx('rb'),bnd=f.querySelector('.vc-m-band'),st=bnd.querySelector('.st6 canvas'),mo=bnd.querySelector('.lqm6 canvas.lqo'),t=f.querySelector('.vc-m-rbt');
      t.style.display='flex';
      if(rmOn('rb')){bnd.style.opacity='0';lab('rb','동작 줄이기 — 띠 없이 알림만');setTimeout(()=>t.style.display='none',2000);return;}
      bnd.style.transition='none';bnd.style.opacity='1';const v=viewOf(st);if(v){v.still=false;v.an.m={t0:performance.now(),dur:1800};v.dirty=true;}kick();
      lab('rb','리본 1800 · 해결 900');run('rb',900,p=>at(mo,p));await new Promise(r=>setTimeout(r,1800));
      bnd.style.transition='opacity 350ms cubic-bezier(.3,0,.8,.15)';bnd.style.opacity='0';setTimeout(()=>{t.style.display='none';if(v)v.still=true;},1200);lab('rb','350ms 사라짐');},
    'lk:play':async()=>{const f=fx('lk'),cv=f.querySelector('.lqm6 canvas.lqo'),ln=f.querySelector('.vc-m-ln');ln.classList.remove('on');
      if(rmOn('lk')){at(cv,1);ln.classList.add('on');fade('lk');lab('lk','동작 줄이기 — 끝 그림 150');return;}
      lab('lk','잇기 900ms');await run('lk',900,p=>{at(cv,p);if(p>=.7)ln.classList.add('on');});},
  };
  // 연결선 · 순간 자리
  (()=>{const f=fx('lk');if(!f)return;const a=f.querySelector('.vc-m-nd[data-a=na]'),b=f.querySelector('.vc-m-nd[data-a=nb]'),ln=f.querySelector('.vc-m-ln');
    const x1=a.offsetLeft+a.offsetWidth,y1=a.offsetTop+a.offsetHeight/2,x2=b.offsetLeft,y2=b.offsetTop+b.offsetHeight/2;
    ln.style.left=x1+'px';ln.style.top=y1+'px';ln.style.width=Math.hypot(x2-x1,y2-y1)+'px';ln.style.transform=`rotate(${Math.atan2(y2-y1,x2-x1)}rad)`;
    const m=f.querySelector('.lqm6');m.querySelector('[data-a=na]').setAttribute('style',`left:${a.offsetLeft}px;top:${a.offsetTop}px;width:${a.offsetWidth}px;height:${a.offsetHeight}px`);
    m.querySelector('[data-a=nb]').setAttribute('style',`left:${b.offsetLeft}px;top:${b.offsetTop}px;width:${b.offsetWidth}px;height:${b.offsetHeight}px`);ln.classList.add('on');})();
  (()=>{const f=fx('sv');if(!f)return;const s=f.querySelector('.vc-m-sv'),i=f.querySelector('.vc-m-svl');
    i.style.cssText=`left:${s.offsetLeft+s.offsetParent.offsetLeft}px;top:${s.offsetTop+s.offsetParent.offsetTop+s.offsetHeight-1}px;width:${s.offsetWidth}px;height:2px`;})();
  document.addEventListener('click',e=>{
    const r=e.target.closest('[data-vcx-rm]');if(r){const on=r.getAttribute('aria-pressed')!=='true';r.setAttribute('aria-pressed',on);r.closest('figure').classList.toggle('vc-m-rmon',on);return;}
    const b=e.target.closest('[data-vcx-act]');if(!b)return;const k=b.dataset.vcxAct;if(ACT[k]){e.preventDefault();ACT[k]();}});
  // 처음 그림: 전환은 0(앞 화면), 저장 · 연결은 끝 그림, 리본은 멈춤
  const first=()=>{['mt','sl'].forEach(k=>{const cv=tr(k,'.lqt');if(cv)at(cv,0);});const w=tr('tr','[data-tr=wave]'),s=tr('tr','[data-tr=sweep]');if(w)at(w,0);if(s)at(s,0);
    const sv=fx('sv')?.querySelector('.lqm6 canvas.lqo');if(sv)at(sv,1);const lk=fx('lk')?.querySelector('.lqm6 canvas.lqo');if(lk)at(lk,1);
    const rv=viewOf(fx('rb')?.querySelector('.st6 canvas'));if(rv)rv.still=true;};
  let n=0;const wait=()=>{if(L()||n++>120){first();setTimeout(first,400);return;}requestAnimationFrame(wait);};wait();
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();</script>"""


def script():
    return JS.replace("__MARKL__", json.dumps(MARKL))


# ═════════════════════════ 구역 ═════════════════════════
SECTIONS = [
    {"id": "vc-splash", "nav": "스플래시", "title": "스플래시 — 먹 위 괘선 두 줄, 「CIVILIGHT」가 찍힘",
     "lede": "서류철 첫 장처럼: 시스템 스플래시와 같은 먹에서 위 · 아래 괘선이 가운데 마름모에서 양쪽으로 그어지고, 그 사이에 이름이 찍힌 뒤 사무소로 넘어간다. "
             "합 1600ms(지금 앱 1600 + 350보다 짧음) · 강제 재생 · 동작 줄이기면 장면 없음은 앱 규칙 그대로. 게임 근거: 괘선 사이 알림(토스트 · 「Connecting」 · 관찰 근접 안내 · 사고 공간 프롬프트 — 4곳, 4판 근거 표 2절).",
     "items": [splash_live(), splash_light(), splash_rm(), splash_film(), splash_film(light=True)],
     "notes": SPLASH_NOTES},
    {"id": "vc-motion", "nav": "모션", "title": "모션 — 토큰과 움직이는 데모 열한 대",
     "lede": "변형 C의 움직임 성격은 「놓임과 옮겨 감」 하나다. 행은 위에서부터 차례로 놓이고, 지금 항목 띠는 다음 자리로 미끄러지고, 숫자는 바뀌는 순간 위아래로 밀린다. "
             "길이 · 곡선은 앱 CvMotion 사다리를 쓰고(200만 사다리 밖 — 표에 표시), 화면 이동 · 스크림 · 끌어 옮기기는 앱 값 그대로다. "
             "각 데모 아래 「다시」 · 「동작 줄이기」(즉시로 바뀜) · 시간 끌기, 캡션 끝에 Compose 한 줄. 동그라미 = 손가락 자리(시안 표시).",
     "pre": '<h3 style="margin-top:4px">모션 토큰 — 브리프 2 C 값 · 앱 CvMotion과 대조</h3>' + token_table(),
     "items": [d1_sheet(), d2_dialog(), d3_toast(), d4_rows(), d4_rows(light=True), d5_indicator(), d6_count(), d7_chips(), d8_archive(), d9_drag(), d10_push()],
     "notes": '<p class="note v4-ref"><b>앱 흐름에서 바꾸지 않은 것</b> · 보관은 ⋮ 메뉴 → 알림 「되돌리기」(밀어서 지우기 없음), 끌어 옮기기는 사무소 정리의 손잡이, '
              '위험 단추 자리 · 글, 고른 탭을 다시 누르면 전체, 떠 있는 단추 글 「새 &lt;분류&gt; 문서」, 원고 「새 장」은 시트 없이 바로 새 장(Manuscript.kt 96–101). '
              '길이를 바꾼 곳은 시트 · 확인 창 · 메뉴(앱은 M3 기본)이고, 새로 더한 움직임(행 놓임 · 띠 옮김 · 숫자 · 괘선)은 「(새 효과)」로 적었다.</p>'
              '<p class="note v4-ref"><b>동작 줄이기</b> · 데모의 「동작 줄이기」는 모든 움직임을 그 시각에 즉시 바뀌게 한다. 앱에서는 <code>Cv.reducedMotion</code>이면 <code>snap()</code> · '
              '<code>fadeIn(tween(0))</code>(지금 앱 규칙) — 놓임 간격 0, 띠 · 고리는 새 자리에 바로, 숫자는 바로 바뀜, 괘선은 다 그린 선.</p>'},
    {"id": "vc-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과를 변형 C 화면 위에서 그대로",
     "lede": "변형 C의 바탕은 지금 앱의 먹(#111111)이라, 앱 효과의 WebGL 원본(앱 AGSL이 옮겨 온 것)을 색 하나 바꾸지 않고 그대로 띄웠다. 바뀐 것은 효과 둘레의 화면(행 · 2단 머리)뿐이다. "
             "켜지는 자리 · 길이 · 순서는 앱 코드 그대로이고 새 효과는 없다. 무대 · 액자는 누르면 반응하고, 나머지는 아래 단추로 재생 · 「동작 줄이기」로 앱의 대체를 본다.",
     "items": [v1_hourglass(), v2_frame(), v3_melt(), v4_trans(), v5_save(), v6_seal(), v7_ribbon(), v8_link()],
     "notes": '<h3 style="margin-top:20px">켜지는 곳 · 길이 · 성능(폴드8 120Hz 기준)</h3>' + perf_table()
              + '<p class="note v4-ref"><b>잰 값과 짐작</b> · 폴드8에서 잰 값은 커버 화면 홈 무대 하나뿐이다(StageLadder.kt 주석). 나머지는 모두 「미측정」 — 이 페이지의 브라우저 속도는 기기 값이 아니다. '
                '120Hz에서 프레임 예산은 8.3ms라, 늘 도는 무대는 평소 60 상한 + 자동 해상도 사다리, 전환 · 순간은 짧게 한 번만 전환 주사율(처음 120)로 — 앱 지금 규칙 그대로.</p>'
                '<p class="note v4-ref"><b>A · B와 다른 점</b> · A는 효과 바탕을 남흑으로 다시 칠했고 B는 효과 둘레를 아이보리 종이로 바꿨다. C는 둘 다 하지 않는다 — 효과가 지금 앱과 픽셀까지 같다. '
                '그래서 C의 효과 구역에는 정해 주실 것이 없다.</p>'
              + script()},
]
