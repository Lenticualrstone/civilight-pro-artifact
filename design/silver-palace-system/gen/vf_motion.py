"""4판 변형 F 「깊이 있는 판」 — 움직임 모듈(접두사 vf-m-): 스플래시 · 모션 · 효과(VFX · 렌더링).

움직임 성격(변형 F): 「높이가 바뀐다」. 모든 부품은 높이 셋(h0 바닥 · h1 판 · h2 떠 있음) 중 하나이고, 움직임은 그 사이를 오간다.
나타나는 것은 뒤에서 앞으로 떠오르고(그림자가 자라며), 닫히는 것은 가라앉고, 누르면 한 단계 내려앉고, 끌면 한 단계 떠오른다.
늘 도는 장식 움직임은 없다(사용자 동작 · 순간에만). 광택 · 유리 흐림(backdrop-filter) · 안개 · 먼지 없음.

변형 값: 브리프 3 「F」 절 그대로 — 바탕 남흑 #1b1c2a → #16171f(v4_kit .v4g-nav) / 밝게 #F4F1EA,
h1 면 #1d1f2c / #FCFCFC · 윗선 rgba(255,255,255,.07) / .9 · 그림자 0 1px 0 rgba(0,0,0,.5) + 0 2px 6px rgba(0,0,0,.35) / 밝게 .08 + .06,
h2 면 #23263a / #FFFFFF · 윗선 .10 · 그림자 0 8px 24px rgba(0,0,0,.55) + 0 2px 6px rgba(0,0,0,.4) / 밝게 .14 + .08,
무대 빛 = 위 가장자리 120dp에 라디얼 rgba(143,178,242,.06) 고정. 체크 · 라디오 · 고름 · 입력 포커스 = 앱 보라, 덮개 = 검정 .32 하나(앱은 흐림 되는 기기에서 .32 + 뒤 흐림 16dp, 흐림 못 하면 .40 — 시안은 흐림 없이 .32). 어두운 3단 글 = #9a9aa3.
(vf_parts가 아직 없어도 미리보기가 되도록 높이 값은 이 모듈 안 .pf.vf-m 범위에 따로 둔다.)

앱 코드에서 확인한 것(읽기 전용, 앱 저장소 — 직접 연 줄만):
- 길이 · 곡선: core/designsystem Components.kt 79–88 CvMotion(Standard (.2,0,0,1) · EmphasizedDecelerate (.05,.7,.1,1) · EmphasizedAccelerate (.3,0,.8,.15) · 150 · 300 · 450 · 900)
- 지금 앱의 높이: Components.kt 262 CvCard shadowElevation 1dp(테 + 옅은 그림자 한 겹) · 167 CvFab elevation(2, 2, 3, 3dp),
  core/ui Overlays.kt 149–226(확인 창 · 시트 · 메뉴 = M3 tonal/shadow 기본, 메뉴 shadowElevation = MenuDefaults.ShadowElevation),
  feature/home HomeArrange.kt 318–321(끄는 줄 = shadow 6dp + 면 surface + 1.5dp onSurface 테) · 257(비켜남 tween 160),
  feature/scenario Blocks.kt 113–116(끄는 블록 = shadowElevation 8dp + 1.01배), feature/home LibraryShelf.kt 171(표지 shadow 1dp)
- 덮개: core/effects backdrop/Backdrop.kt 59–87 BackdropMotion(열기 200 · 닫기 150 · .32 + 흐림 16dp / 흐림 못 하면 .40)
- 화면 이동: app Root.kt 400–417(앞으로 = 폭 1/8 + 나타남 300 강조 감속, 나가는 화면 150 / 뒤로 = 나가는 화면 1/8 + 200 강조 가속, 동작 줄이기 = tween(0))
- 액체 전환 고르는 규칙: app LiquidNav.kt 61–79(위키 목록 → 문서는 액체 전환이 아니라 기본 이동 — 그래서 D8에 씀)
- 시작 장면: app Root.kt 196(introDone) · 252(탐정 테마 && fx.live) · 260(첫 화면은 교차 페이드 때부터 그림) · 265–267 · 451–467(SilverSplash 1600 + 350 · 강제 재생),
  core/effects liquid/Moments.kt 55–63(SPLASH 1600 · SPLASH_CROSSFADE 350 · SAVE · SOLVE · LINK 900 · REDUCED_FADE 150),
  app MainActivity.kt 41(installSplashScreen) · 50–54(playIntro = savedInstanceState == null),
  res values/themes.xml 4–12 · values-night/themes.xml 4–6(windowSplashScreenBackground = splash_bg #F9F9F9 / #111111 · 아이콘 splash_blank),
  core/model Theme.kt 209(사무소 보기 처음 값 = 현상 액자)
- 글: feature/home Library.kt 189–195(「…」을 보관했어요 + 되돌리기, Long) · 459–476(책 ⋮) · 505–523(새 프로젝트 시트: 제목 · 예: 유리등 항로 · 한 줄 소개 (나중에 써도 돼요) · 취소 | 만들기),
  feature/scenario Manuscript.kt 94–101(떠 있는 + 「새 장」 = 시트 없이 바로 새 장) · 131(장 보관 + 되돌리기, Long) · 214–248(장 행 = 제목 · 「블록 N · 마지막 줄」, ⋮ 제목 수정 · 위로 · 아래로 · 보관),
  feature/home Archive.kt 89 · 159–168 · 183 · 191–215(보관한 문서 · 「…」을 영구 삭제할까요? · 이 장과 안의 블록이 모두 삭제돼요. 되돌릴 수 없어요.),
  HomeArrange.kt 126 · 142–144 · 156–200 · 344–348(사무소 정리 · 즐겨찾기 N개 · 완료 · 안내 글 · 「…」 — N번째 자리로),
  core/ui AppCopy.kt 37 · 51(탐정 테마 = 「사무소」 · 「보관」), WikiListScreen.kt 102–105(떠 있는 + 「새 문서」)
- 효과: liquid/Transitions.kt 36–47 · 91(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570 · 동작 줄이기 150 교차 페이드),
  melt/HomeMelt.kt 166 · 193(열기 1800 · 돌아오기 1500 · 품질 낮음 960/700), seal/WaxSeal.kt 57 · 72–73 · 104(잠금 1500 · 풀기 1100 · 동작 줄이기 끝 그림),
  ribbon/GoldRibbonStage.kt 33 · 69(감기 1800 강조 감속), card/DevelopFrameStage.kt 60 · 187–189(누름 320ms 3.5%),
  stage/StageLadder.kt 21–28(폴드8 커버 실측 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19), core/ui Fx.kt 87(live = 큰 연출 && !동작 줄이기),
  켜지는 곳: scenario Editor.kt 593–596(저장), home LibraryLists.kt 228–234(봉인), wiki Solved.kt 8–39 · PageDetailScreen.kt 300–311(사건 문서 보관 = 금 리본, 알림 Short),
  mindmap NodesScreen.kt 194(연결)

앱 효과(WebGL 원본 = 앱 AGSL의 원본)는 dm.py 묶음을 불러 이 모듈 보기(.vf-m-fx 안)에만 진행값을 넘겨 돌린다.
data-lq2 단추 · playTr를 쓰지 않고, 순간 효과는 data-grp="vf-m"로 떼어 둔다. 무대 바탕만 남흑으로 바꾼다(va 방식 — build 결과에 넣음).
"""
import json

from base import ic, phone, IC
from v4_kit import top, pill, row, toast, num, art, field
import dm

PREFIX = "vf-m-"
USES_DM = True

NAV = "#1b1c2a"          # 남흑(바탕 위쪽 색) — 무대 바탕
DARK0 = "#0d0e14"        # 스플래시 첫 어둠
with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUE0 = _H._hue_of("#8FB2F2")
    MARKL = dict(_m["gl"].TOK)["markL"]

IC.setdefault("vf_m_grip", '<circle cx="9" cy="6" r="1.2"/><circle cx="15" cy="6" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/>'
                           '<circle cx="9" cy="18" r="1.2"/><circle cx="15" cy="18" r="1.2"/>')
IC.setdefault("vf_m_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("vf_m_dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("vf_m_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vf_m_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vf_m_del", '<path d="M5 7h14M10 4h4M7 7l1 13h8l1-13"/><path d="M10 11l4 5M14 11l-4 5"/>')
IC.setdefault("vf_m_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')

# ───────────────────────── CSS ─────────────────────────
CSS = r"""
/* ═════ 변형 F · 움직임(vf-m-) ═════ */
.vf-m,.vf-m-filmf{--vf-std:cubic-bezier(.2,0,0,1);--vf-dec:cubic-bezier(.05,.7,.1,1);--vf-acc:cubic-bezier(.3,0,.8,.15);--vf-fos:cubic-bezier(.4,0,.2,1)}
.vf-m .scr{overflow:hidden}
/* 높이 세 단계(브리프 3 F) — 키트 값보다 앞서게 이 모듈 범위에 둔다 */
.vf-m-v,.vf-m-in{--vf-h1:#1d1f2c;--vf-h1l:rgba(255,255,255,.07);--vf-s1:0 1px 0 rgba(0,0,0,.5),0 2px 6px rgba(0,0,0,.35);
  --vf-h2:#23263a;--vf-h2l:rgba(255,255,255,.10);--vf-s2:0 8px 24px rgba(0,0,0,.55),0 2px 6px rgba(0,0,0,.4);
  --vf-s0:0 0 0 rgba(0,0,0,0),0 0 0 rgba(0,0,0,0);
  --vf-d1:drop-shadow(0 1px 0 rgba(0,0,0,.5)) drop-shadow(0 2px 3px rgba(0,0,0,.35));
  --vf-d2:drop-shadow(0 8px 12px rgba(0,0,0,.55)) drop-shadow(0 2px 3px rgba(0,0,0,.4));
  --vf-ac:#C4B8F4;--vf-st:rgba(238,238,238,.07);--vf-lift:#eeeeee;--v4-t3:#9a9aa3}
.pf.vf-m .v4-v.vf-m-v{position:absolute;inset:0}
.pf.vf-m .ph.lt .v4-v.vf-m-v{--vf-h1:#FCFCFC;--vf-h1l:rgba(255,255,255,.9);--vf-s1:0 1px 2px rgba(0,0,0,.08),0 2px 6px rgba(0,0,0,.06);
  --vf-h2:#FFFFFF;--vf-h2l:rgba(255,255,255,.9);--vf-s2:0 8px 24px rgba(0,0,0,.14),0 2px 6px rgba(0,0,0,.08);
  --vf-d1:drop-shadow(0 1px 1px rgba(0,0,0,.08)) drop-shadow(0 2px 3px rgba(0,0,0,.06));
  --vf-d2:drop-shadow(0 8px 12px rgba(0,0,0,.14)) drop-shadow(0 2px 3px rgba(0,0,0,.08));
  --vf-ac:#4B3AA6;--vf-st:rgba(32,32,32,.06);--vf-lift:#202020;--v4-t3:#6b6b6b}
/* 키트 부품을 F 높이로(판 = h2, 덮개 = 검정, 포커스 = 앱 보라) */
.pf.vf-m .v4-pn{background:var(--vf-h2);border:0;border-top:1px solid var(--vf-h2l);box-shadow:var(--vf-s2)}
.pf.vf-m .v4-in .lb{background:var(--vf-h2)}
.pf.vf-m .v4-in.on{border-color:var(--vf-ac)}.pf.vf-m .v4-in.on .lb{color:var(--vf-ac)}
.pf.vf-m .v4-in .cur{background:var(--vf-ac)}
.pf.vf-m .v4-dim{background:rgba(0,0,0,.32);opacity:0}
.pf.vf-m .v4-toast{background:var(--vf-h2);border-top:1px solid var(--vf-h2l);box-shadow:var(--vf-s2)}
.pf.vf-m .v4-num{font-size:26px}
/* h1 위 막대 + 무대 빛(고정 · 움직이지 않음 · 어둡게만) */
.vf-m-tb{position:absolute;left:0;right:0;top:0;height:74px;background:var(--vf-h1);box-shadow:var(--vf-s1);z-index:2}
.vf-m-glow{position:absolute;left:0;right:0;top:0;height:95px;z-index:2;pointer-events:none;background:radial-gradient(75% 100% at 50% 0,rgba(143,178,242,.06),rgba(143,178,242,0) 100%)}
.ph.lt .vf-m-glow{display:none}
.vf-m-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:9px 12px 0}
/* h1 행 */
.vf-m-r{position:relative;display:flex;align-items:center;gap:10px;min-height:51px;padding:5px 0 5px 12px;background:var(--vf-h1);border-top:1px solid var(--vf-h1l);box-shadow:var(--vf-s1);box-sizing:border-box;margin-bottom:6px;color:var(--v4-t1)}
.vf-m-r>.sl,.vf-m-sl{position:absolute;inset:0;background:var(--vf-st);opacity:0;pointer-events:none}
.vf-m-r .tx{flex:1;min-width:0}
.vf-m-r .tx b{display:block;font:400 13px/1.35 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-m-r .tx i{display:block;font-style:normal;font-size:9.5px;line-height:1.45;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-m-r .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vf-m-r .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vf-m-r .mono{width:30px;height:30px;border:1px solid var(--v4-ln2);display:grid;place-items:center;font:400 12px var(--fsr);color:var(--v4-t2);flex:none;box-sizing:border-box}
.vf-m-r .tb2{height:38px;padding:0 4px;display:grid;place-items:center;font-size:11px;color:var(--v4-t1);flex:none}
.vf-m-lbl{font-size:10px;color:var(--v4-t2);padding:2px 2px 6px;letter-spacing:.02em}
/* 떠 있는 단추(h2) — 육각 알약은 clip-path라 그림자는 감싼 칸의 drop-shadow로 */
.vf-m-fab{position:absolute;right:13px;bottom:16px;z-index:4;filter:var(--vf-d2)}
.vf-m-v .vf-m-fab .v4-pill:not(.pr){--f:var(--vf-h2);--b:var(--v4-ln2)}
.vf-m-v .vf-m-fab .v4-pill>span{height:42px;padding:0 22px}
.vf-m-fab .v4-pill>span>.sl{position:absolute;inset:0;background:var(--vf-st);opacity:0}
.vf-m-fab .pr .v4-pill>span>.sl,.vf-m-fab .v4-pill.pr>span>.sl{background:rgba(32,32,32,.08)}
/* 시안 도구(앱 화면 아님): 아래 조작 줄 · 손가락 자리 */
.vf-m-ctl{display:flex;align-items:center;gap:6px;flex-wrap:wrap;width:300px;font-size:12px;margin-top:6px}
.vf-m-ctl button{font:inherit;font-size:12px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:3px 11px;cursor:pointer}
.vf-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.vf-m-ctl input[type=range]{flex:1;min-width:90px;accent-color:var(--ink2)}
.vf-m-ctl output{font:11px ui-monospace,Menlo,monospace;color:var(--ink2);min-width:54px;text-align:right}
.vf-m-cp{margin:5px 0 0;font-size:11.5px;line-height:1.5;color:var(--ink2)}
.vf-m-cp code{font-size:11px;white-space:normal}
.vf-m-tap{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:1.5px solid rgba(238,238,238,.7);background:rgba(238,238,238,.14);z-index:20;opacity:0;pointer-events:none}
.ph.lt .vf-m-tap{border-color:rgba(32,32,32,.55);background:rgba(32,32,32,.1)}
@keyframes vf-m-tapk{0%{opacity:0;transform:scale(.6)}25%{opacity:1;transform:scale(1)}75%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(1.15)}}

/* 공통 키프레임 — 그림자는 늘 두 겹끼리 오간다(겹 수가 같아야 이어짐) */
@keyframes vf-m-fi{from{opacity:0}to{opacity:1}}
@keyframes vf-m-fo{from{opacity:1}to{opacity:0}}
@keyframes vf-m-rmin{from{opacity:0;transform:none}to{opacity:1;transform:none}}
@keyframes vf-m-rmout{from{opacity:1;transform:none}to{opacity:0;transform:none}}
@keyframes vf-m-sheetin{from{transform:translateY(100%);box-shadow:var(--vf-s1)}to{transform:none;box-shadow:var(--vf-s2)}}
@keyframes vf-m-sheetout{from{transform:none;box-shadow:var(--vf-s2)}to{transform:translateY(100%);box-shadow:var(--vf-s1)}}
@keyframes vf-m-rise{from{opacity:0;transform:scale(.98);box-shadow:var(--vf-s1)}to{opacity:1;transform:none;box-shadow:var(--vf-s2)}}
@keyframes vf-m-sinkout{from{opacity:1;transform:none;box-shadow:var(--vf-s2)}to{opacity:0;transform:scale(.98);box-shadow:var(--vf-s1)}}
@keyframes vf-m-press{from{box-shadow:var(--vf-s1);transform:none}to{box-shadow:var(--vf-s0);transform:translateY(1px)}}
@keyframes vf-m-unpress{from{box-shadow:var(--vf-s0);transform:translateY(1px)}to{box-shadow:var(--vf-s1);transform:none}}
@keyframes vf-m-fpress{from{filter:var(--vf-d2);transform:none}to{filter:var(--vf-d1);transform:translateY(1px)}}
@keyframes vf-m-funpress{from{filter:var(--vf-d1);transform:translateY(1px)}to{filter:var(--vf-d2);transform:none}}
@keyframes vf-m-rulek{from{clip-path:inset(-4px calc(50% - 4px))}to{clip-path:inset(-4px 0)}}
@keyframes vf-m-bandk{from{-webkit-mask-position:100% 0;mask-position:100% 0}to{-webkit-mask-position:0 0;mask-position:0 0}}
@keyframes vf-m-focus{from{border-color:var(--v4-ln2)}to{border-color:var(--vf-ac)}}
@keyframes vf-m-focusl{from{color:var(--v4-t2)}to{color:var(--vf-ac)}}

/* 붓질 띠(그어지는 판) — 글자는 처음부터 읽히고, 띠만 든 사본을 왼쪽에서 오른쪽으로 드러낸다 */
.vf-m-bw{position:relative}
.vf-m-bw>.vf-m-bx{position:relative}
.vf-m-bw>.vf-m-bx .v4-band{background:none}
.vf-m-bc{position:absolute;left:0;top:0;width:fit-content;max-width:100%;pointer-events:none;-webkit-mask-image:linear-gradient(90deg,#000 0 45%,transparent 55%);mask-image:linear-gradient(90deg,#000 0 45%,transparent 55%);
  -webkit-mask-size:220% 100%;mask-size:220% 100%;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;-webkit-mask-position:0 0;mask-position:0 0}
.vf-m-bc .v4-band{color:transparent}

/* ───── 1. 스플래시 ───── */
.vf-m-sp .sbar,.vf-m-spw .sbar{z-index:12}
.vf-m-spl{position:absolute;inset:0;z-index:10;pointer-events:none}
.vf-m-veil{position:absolute;inset:0;background:#0d0e14}
.vf-m-spl.lt .vf-m-veil{background:#F4F1EA}
.vf-m-zoom{position:absolute;inset:0;transform-origin:50% 45%}
.vf-m-ttl{position:absolute;left:0;right:0;top:438px;height:58px}
.vf-m-ttl .ru{position:absolute;left:50%;width:176px;margin-left:-88px;height:9px;opacity:0}
.vf-m-ttl .ru.t{top:0}.vf-m-ttl .ru.b{top:49px}
.vf-m-ttl .ru::before{content:"";position:absolute;left:0;right:0;top:4px;height:1px;background:linear-gradient(90deg,transparent,rgba(238,238,238,.4) 16%,rgba(238,238,238,.4) 84%,transparent)}
.vf-m-ttl .ru::after{content:"";position:absolute;left:50%;top:1.5px;width:5px;height:5px;margin-left:-2.5px;background:#b4b4b4;transform:rotate(45deg)}
.vf-m-ttl .nm{position:absolute;left:0;right:0;top:19px;text-align:center;font:400 19px/1.1 var(--fsr);letter-spacing:.46em;text-indent:.46em;color:#eeeeee;opacity:0}
/* 시간표(.vf-m-go가 붙으면 0ms부터) — --t로 멈춘 한 장을 뽑는다 */
.vf-m-go .vf-m-zoom{animation:vf-m-zin 700ms var(--vf-dec) calc(100ms + var(--t,0ms)) both}
@keyframes vf-m-zin{from{transform:scale(1.06)}to{transform:none}}
.vf-m-go .vf-m-veil{animation:vf-m-fo 700ms var(--vf-dec) calc(100ms + var(--t,0ms)) both}
.vf-m-go .vf-m-ttl .ru{animation:vf-m-fi 1ms linear calc(800ms + var(--t,0ms)) both,vf-m-fo 200ms var(--vf-acc) calc(1250ms + var(--t,0ms)) forwards}
.vf-m-go .vf-m-ttl .ru::before{animation:vf-m-rulek 300ms var(--vf-std) calc(800ms + var(--t,0ms)) both}
.vf-m-go .vf-m-ttl .nm{animation:vf-m-fi 150ms var(--vf-std) calc(900ms + var(--t,0ms)) both,vf-m-fo 200ms var(--vf-acc) calc(1250ms + var(--t,0ms)) forwards}
.vf-m-sp0 .vf-m-hui,.vf-m-film .vf-m-hui{opacity:0}
.vf-m-go .vf-m-sp0 .vf-m-hui,.vf-m-go.vf-m-in .vf-m-hui{animation:vf-m-fi 300ms var(--vf-std) calc(1300ms + var(--t,0ms)) both}
.vf-m-spw .sbar{color:#3a3a3a}
.vf-m-spw.vf-m-go .sbar{animation:vf-m-sbk 300ms linear 250ms both}
@keyframes vf-m-sbk{from{color:#3a3a3a}to{color:#d6d6da}}
body.rm .ph .vf-m-spl{display:none}body.rm .vf-m-sp0 .vf-m-hui{opacity:1!important;animation:none!important}
@media (prefers-reduced-motion:reduce){.ph .vf-m-spl{display:none}.vf-m-sp0 .vf-m-hui{opacity:1!important;animation:none!important}}
/* 사무소 글 · 단추(무대 위 — 밝은 테마에서도 무대는 어두우므로 어둡게 값) */
.vf-m-hui,.vf-m-home{position:absolute;inset:0;z-index:4;pointer-events:none}
.vf-m-home{z-index:0;background:linear-gradient(180deg,#1b1c2a,#16171f)}
.vf-m-hui .tp,.vf-m-home .tp{position:absolute;left:6px;right:6px;top:28px;height:40px;display:flex;justify-content:space-between;color:#eeeeee}
.vf-m-hui .tp span,.vf-m-home .tp span{width:38px;height:38px;display:grid;place-items:center}
.vf-m-bt{position:absolute;left:0;right:0;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center;padding:0 24px}
.vf-m-bt b{font:400 17px/1.3 var(--fsr);color:#eeeeee}
.vf-m-bt p{margin:0;font-size:11px;line-height:1.5;color:#b4b4b4}
.vf-m-bt>i{font-style:normal;font-size:9.5px;color:#9a9aa3}
.vf-m-bt .nv{display:flex;align-items:center;gap:6px;pointer-events:auto}
.vf-m-bt .nv>span{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.vf-m-bt .dt{display:flex;gap:7px;align-items:center}
.vf-m-bt .dt i{width:5px;height:5px;background:rgba(238,238,238,.3);transform:rotate(45deg)}
.vf-m-bt .dt i.on{background:#C2AE98}
.vf-m-bt .dt em{font-style:normal;font-size:11px;line-height:1;color:#9a9aa3;margin-left:2px}
.ph.lt .vf-m-hui .v4-pill.pr,.ph.lt .vf-m-home .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
.vf-m-home svg.hgs{position:absolute;inset:0;width:100%;height:100%}
.vf-m-home .fr{position:absolute;left:50%;top:180px;width:128px;height:170px;margin-left:-64px;padding:7px;box-sizing:border-box;border:1px solid rgba(238,238,238,.28);background:rgba(238,238,238,.04);box-shadow:0 22px 40px rgba(0,0,0,.45)}
.vf-m-home .fr svg{display:block;width:100%;height:100%}
/* 단계 띠(멈춘 그림) */
.vf-m-filmf{width:auto}.vf-m-filmf figcaption{width:auto;max-width:860px}
.vf-m-film{display:flex;gap:10px;padding:14px;justify-content:center;background:#101118;border-radius:14px;width:max-content;max-width:100%;overflow-x:auto}
.vf-m-film .fm{margin:0;display:flex;flex-direction:column;gap:5px;align-items:center}
.vf-m-film .bx{position:relative;width:100px;height:207px;overflow:hidden;border-radius:10px;background:#0d0e14;outline:1px solid rgba(238,238,238,.12)}
.vf-m-film .bx>.in{position:absolute;left:0;top:0;width:300px;height:620px;transform:scale(.3333);transform-origin:0 0;overflow:hidden}
.vf-m-film .bx *{animation-play-state:paused!important}
.vf-m-film .fc{font:11px/1.35 ui-monospace,Menlo,monospace;color:#b4b4b4;text-align:center;max-width:100px}
.vf-m-film .fc b{display:block;font:400 10.5px/1.35 var(--fs);color:#eeeeee}

/* ───── 2. 모션 데모 ───── */
.vf-m-tap.h{opacity:0}
/* D0 높이 세 단계 */
.vf-m-lad{display:flex;flex-direction:column;gap:12px}
.vf-m-lad .lv{position:relative;display:flex;gap:10px;align-items:center;min-height:52px;padding:6px 10px;box-sizing:border-box}
.vf-m-lad .lv.h1{background:var(--vf-h1);border-top:1px solid var(--vf-h1l);box-shadow:var(--vf-s1)}
.vf-m-lad .lv.h2{background:var(--vf-h2);border-top:1px solid var(--vf-h2l);box-shadow:var(--vf-s2)}
.vf-m-lad .lv.h0{border:1px dashed var(--v4-ln)}
.vf-m-lad .lv>b{font:400 18px/1 var(--fd);color:var(--v4-t1);width:26px;flex:none}
.vf-m-lad .lv>span{font-size:10px;line-height:1.45;color:var(--v4-t2)}
.vf-m-lad .lv>span em{font-style:normal;color:var(--v4-t1);font-size:11px}
.vf-m-d0x{position:absolute;left:12px;right:12px;top:330px}
.vf-m-d0x .vf-m-r{margin:0}
.vf-m-d0x .vf-m-r .bd{position:absolute;inset:-1px;border:1.5px solid var(--vf-lift);opacity:0;pointer-events:none}
.vf-m-labs{position:relative;height:30px;margin-top:16px}
.vf-m-labs span{position:absolute;left:0;right:0;top:0;font-size:11px;line-height:1.4;color:var(--v4-t1);opacity:0;text-align:center}
.vf-m-labs span small{display:block;font-size:9.5px;color:var(--v4-t2)}
.vf-m-labs span.s0{opacity:1}
/* D1 · D2 시트, D3 확인 창 */
.vf-m-sheet.v4-sheet{transform:translateY(100%)}
.vf-m-dlg.v4-dlg{top:50%;margin-top:-96px;opacity:0;transform-origin:50% 50%}
.vf-m-dlg .v4-acts{margin-top:18px}
/* 서재(배경) */
.vf-m-cnt{display:flex;gap:18px;align-items:flex-end;padding:0 2px 8px}
.vf-m-cnt>span{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2)}
.vf-m-go1{display:flex;gap:10px;align-items:center;padding:8px 10px;margin-bottom:10px}
.vf-m-go1 .cv{width:40px;height:53px;flex:none;line-height:0;overflow:hidden;box-shadow:var(--vf-s1)}
.vf-m-go1 .cv svg{width:100%;height:100%}
.vf-m-go1 small{display:block;font-size:9.5px;color:var(--v4-t2)}
.vf-m-go1 b{display:block;font:400 13px/1.35 var(--fsr)}
.vf-m-go1 i{display:block;font-style:normal;font-size:10px;color:var(--v4-t2)}
.vf-m-shh{display:flex;justify-content:space-between;align-items:center;height:30px;padding:0 2px}
.vf-m-shh b{font:400 13px var(--fsr);color:var(--v4-t1)}
.vf-m-shh span{font-size:10.5px;color:var(--v4-t2)}
.vf-m-shelf{display:flex;gap:10px;padding:4px 2px 0;overflow:hidden}
.vf-m-bk{position:relative;width:84px;flex:none;display:flex;flex-direction:column;gap:5px}
.vf-m-bk .cv{display:block;height:112px;line-height:0;overflow:hidden;background:var(--vf-h1);box-shadow:var(--vf-s1)}
.vf-m-bk .cv svg{width:100%;height:100%}
.vf-m-bk .tl{display:flex;gap:2px;align-items:flex-start}
.vf-m-bk .tl b{flex:1;min-width:0;font:400 11px/1.35 var(--fsr);color:var(--v4-t1);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vf-m-bk .tl .st{color:var(--v4-gold);line-height:0;padding-top:2px}
.vf-m-bk>i{font-style:normal;font-size:9.5px;color:var(--v4-t2)}
.vf-m-sw{display:inline-grid}.vf-m-sw>span{grid-area:1/1}.vf-m-sw>.n{opacity:0}
.vf-m-bk .tl .mo{color:var(--v4-t2);line-height:0;flex:none;width:24px;height:24px;margin:-4px -6px 0 0;display:flex;align-items:center;justify-content:center}
/* D5 메뉴 → 보관 */
.vf-m-rows .vf-m-r{height:51px}
.vf-m-mn{position:absolute;right:14px;top:232px;width:172px;padding:4px 0;z-index:7;opacity:0;transform-origin:100% 0}
.vf-m-mn .v4-row{background:none;border-color:transparent;min-height:38px;font-size:11.5px}
.vf-m-mn .v4-row+.v4-row{margin-top:0}
@keyframes vf-m-rowsink{from{opacity:1;box-shadow:var(--vf-s1);transform:none}to{opacity:0;box-shadow:var(--vf-s0);transform:translateY(2px)}}
@keyframes vf-m-rowrise{from{opacity:0;box-shadow:var(--vf-s0);transform:translateY(2px)}to{opacity:1;box-shadow:var(--vf-s1);transform:none}}
@keyframes vf-m-col{from{height:51px;min-height:51px;margin-bottom:6px;padding-top:5px;padding-bottom:5px;border-top-width:1px}to{height:0;min-height:0;margin-bottom:0;padding-top:0;padding-bottom:0;border-top-width:0}}
@keyframes vf-m-exp{from{height:0;min-height:0;margin-bottom:0;padding-top:0;padding-bottom:0;border-top-width:0}to{height:51px;min-height:51px;margin-bottom:6px;padding-top:5px;padding-bottom:5px;border-top-width:1px}}
.vf-m-rows .vf-m-r.x{overflow:hidden}
.vf-m .v4-toast.vf-m-t{opacity:0}
@keyframes vf-m-trise{from{opacity:0;transform:translateY(8px);box-shadow:var(--vf-s1)}to{opacity:1;transform:none;box-shadow:var(--vf-s2)}}
@keyframes vf-m-tsink{from{opacity:1;transform:none;box-shadow:var(--vf-s2)}to{opacity:0;transform:translateY(4px);box-shadow:var(--vf-s1)}}
@keyframes vf-m-wcol{from{width:84px;margin-right:0}to{width:0;margin-right:-10px}}
/* D7 끌어 옮기기 */
.vf-m-hn{position:absolute;left:16px;right:16px;top:84px;font-size:11px;line-height:1.5;color:var(--v4-t2)}
.vf-m-ar{position:absolute;left:12px;right:12px;top:122px;height:320px}
.vf-m-ar .r{position:absolute;left:0;right:0;height:57px}
.vf-m-ar .r.m{z-index:3}
.vf-m-ar .r .f{position:relative;display:flex;align-items:center;gap:8px;height:57px;padding-right:2px;background:var(--vf-h1);border-top:1px solid var(--vf-h1l);box-shadow:var(--vf-s1);box-sizing:border-box}
.vf-m-ar .r .gp{width:38px;height:57px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vf-m-ar .r .cv{width:32px;height:43px;flex:none;line-height:0;overflow:hidden}
.vf-m-ar .r .tx{flex:1;min-width:0}
.vf-m-ar .r .tx b{display:block;font:400 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-m-ar .r .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-m-ar .r .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vf-m-ar .r .bd{position:absolute;inset:-1px;border:1.5px solid var(--vf-lift);opacity:0;pointer-events:none}
.vf-m-ar .end{position:absolute;left:0;right:0;top:252px;height:46px;box-sizing:border-box;display:flex;align-items:center;gap:8px;padding:0 13px;border:1px dashed var(--v4-ln2);font-size:11px;color:var(--v4-t2)}
.vf-m-an{position:absolute;left:16px;right:16px;top:440px;font-size:10px;color:var(--v4-t2);opacity:0}
@keyframes vf-m-dlift{from{box-shadow:var(--vf-s1);background:var(--vf-h1);transform:none}to{box-shadow:var(--vf-s2);background:var(--vf-h2);transform:scale(1.02)}}
@keyframes vf-m-ddrop{from{box-shadow:var(--vf-s2);background:var(--vf-h2);transform:scale(1.02)}to{box-shadow:var(--vf-s1);background:var(--vf-h1);transform:none}}
@keyframes vf-m-dmove{from{transform:none}to{transform:translateY(-63px)}}
@keyframes vf-m-shift{from{transform:none}to{transform:translateY(63px)}}
@keyframes vf-m-dragk{0%{opacity:0;transform:scale(.6)}6%{opacity:1;transform:none}37%{transform:none}83%{transform:translateY(-63px)}93%{opacity:1;transform:translateY(-63px)}100%{opacity:0;transform:translateY(-63px)}}
/* D8 화면 이동 */
.vf-m-pa,.vf-m-pb{position:absolute;inset:0}
.vf-m-pb{opacity:0;background:linear-gradient(180deg,#1b1c2a,#16171f);z-index:5}
.ph.lt .vf-m-pb{background:#F4F1EA}
.vf-m-pb .edge{position:absolute;left:0;top:0;bottom:0;width:1px;box-shadow:-8px 0 24px rgba(0,0,0,.55),-2px 0 6px rgba(0,0,0,.4);opacity:0;z-index:9}
@keyframes vf-m-push{from{opacity:0;transform:translateX(12.5%)}to{opacity:1;transform:none}}
@keyframes vf-m-pop{from{opacity:1;transform:none}to{opacity:0;transform:translateX(12.5%)}}
.vf-m-cap{font-size:10px;color:var(--v4-t2);padding:4px 2px 10px;line-height:1.5}
.vf-m-body{padding:10px 12px;font:400 11px/1.7 var(--fsr);color:var(--v4-t1);background:var(--vf-h1);border-top:1px solid var(--vf-h1l);box-shadow:var(--vf-s1)}

/* ───── 3. 효과 ───── */
.vf-m-fx{position:absolute;inset:0;--bg:#1b1c2a;--prim:#eeeeee;--shc:#000000}
.vf-m .lqst.hm6.vf-m-stg{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#1b1c2a}
.vf-m .lqst.hm6.vf-m-stg[data-flip="1"] canvas.cardcv{display:block;opacity:1}
.vf-m .lqst.hm6.vf-m-stg .lqfb{position:absolute;inset:0;display:grid;place-items:center}
.vf-m .trL{background:linear-gradient(180deg,#1b1c2a,#16171f);isolation:isolate}
.vf-m .lqt{position:absolute;inset:0}
.vf-m .hmsw.vf-m-sw{position:absolute;inset:0;cursor:default;flex:none}
.vf-m .lqt.vf-m-off{visibility:hidden}
.vf-m .vf-m-mo{position:absolute;inset:0;pointer-events:none;z-index:6}
.vf-m .vf-m-mo i{position:absolute;display:block}
.vf-m-hit2{position:absolute;left:40px;right:40px;top:120px;height:330px;z-index:5;cursor:pointer}
.vf-m-ovw{position:absolute;inset:0}
.vf-m-lk{position:absolute;left:0;right:0;top:100px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px}
.vf-m-lk p{margin:8px 0 16px;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vf-m-lk .vf-m-bw{margin-top:14px}
.vf-m-seal{position:relative;width:139px;height:139px}
.vf-m-seal canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .25s;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.vf-m-seal canvas.on{opacity:1}
.vf-m-seal .fb{position:absolute;inset:22px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#b8404f,#6d1520 70%);transition:opacity .25s}
.vf-m-seal canvas.on+.fb{opacity:0}
.vf-m-band{position:absolute;left:0;right:0;top:220px;height:174px;z-index:8;pointer-events:none;opacity:0;background:#16171f}
.vf-m-band .st6{position:absolute;inset:0}
.vf-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.vf-m-band .st6.lqon canvas{opacity:1}
.vf-m-band .lqm6{position:absolute;inset:0}
.vf-m-band .lqm6 i{position:absolute;top:50%;height:2px;margin-top:-1px;width:6%}
.vf-m-nd{position:absolute;width:124px;box-sizing:border-box;padding:8px 10px;background:var(--vf-h1);border-top:1px solid var(--vf-h1l);box-shadow:var(--vf-s1);font-size:11px;line-height:1.4;z-index:3}
.vf-m-nd small{display:block;font-size:9px;color:var(--v4-t3)}
.vf-m-nd b{display:block;font:400 12.5px var(--fsr)}
.vf-m-ln{position:absolute;height:1px;background:rgba(238,238,238,.45);transform-origin:0 50%;z-index:2;opacity:0}
.vf-m-ln.on{opacity:1}
.vf-m-sv{position:relative;display:inline-block;font-size:9.5px;color:var(--v4-t2);padding:0 2px 4px;margin-right:2px}
.vf-m-blk{margin:0 0 9px;font:400 11.5px/1.65 var(--fsr);color:var(--v4-t1)}
.vf-m-blk b{display:block;font:600 9.5px var(--fs);color:var(--v4-t2);margin-bottom:1px}
.vf-m-spec{margin:6px 0 0;display:grid;grid-template-columns:auto 1fr;gap:2px 8px;font-size:11.5px;line-height:1.5;color:var(--ink2);max-width:300px}
.vf-m-spec dt{font-weight:600;color:var(--ink);white-space:nowrap}
.vf-m-spec dd{margin:0}
.vf-m-fade{animation:vf-m-fi 150ms linear both}
"""


# ───────────── 데모 시간표 CSS(보통 / 동작 줄이기 두 갈래) ─────────────
def K(keys, sel, full, rm=None):
    """keys = 데모 키 하나 또는 여럿. 보통은 :not(.vf-m-rmv), 동작 줄이기는 .vf-m-rmv(그림자 바뀜 없이 투명도만)."""
    out = ""
    for k in (keys if isinstance(keys, (list, tuple)) else [keys]):
        if rm is None:
            out += f".vf-m-go.vf-m-{k} {sel}{{animation:{full}}}\n"
        else:
            out += f".vf-m-go.vf-m-{k}:not(.vf-m-rmv) {sel}{{animation:{full}}}\n"
            if rm:
                out += f".vf-m-go.vf-m-{k}.vf-m-rmv {sel}{{animation:{rm}}}\n"
    return out


D = "var(--vf-dec)"
A = "var(--vf-acc)"
S = "var(--vf-std)"
I1 = "1ms steps(1,start)"   # 즉시

TL = (
    # D0 높이 세 단계 — 쉼 h1 → 눌림 h0 → 놓음 h1 → 들림 h2 → 놓음 h1
    K("d0", ".vf-m-d0x .vf-m-r", f"vf-m-press 100ms linear 300ms forwards,vf-m-unpress 150ms {S} 550ms forwards,vf-m-dlift 150ms {S} 950ms forwards,vf-m-ddrop 200ms {A} 1600ms forwards", "")
    + K("d0", ".vf-m-d0x .vf-m-r>.sl", f"vf-m-fi 100ms linear 300ms both,vf-m-fo 150ms linear 550ms forwards")
    + K("d0", ".vf-m-d0x .vf-m-r>.bd", f"vf-m-fi 150ms {S} 950ms both,vf-m-fo 200ms {A} 1600ms forwards", f"vf-m-fi {I1} 950ms both,vf-m-fo {I1} 1600ms forwards")
    + K("d0", ".vf-m-labs .s0", "vf-m-fo 1ms linear 300ms forwards")
    + K("d0", ".vf-m-labs .s1", "vf-m-fi 1ms linear 300ms both,vf-m-fo 1ms linear 550ms forwards")
    + K("d0", ".vf-m-labs .s2", "vf-m-fi 1ms linear 550ms both,vf-m-fo 1ms linear 950ms forwards")
    + K("d0", ".vf-m-labs .s3", "vf-m-fi 1ms linear 950ms both,vf-m-fo 1ms linear 1600ms forwards")
    + K("d0", ".vf-m-labs .s4", "vf-m-fi 1ms linear 1600ms both")
    + K("d0", ".vf-m-tap.a", "vf-m-tapk 400ms linear 200ms both")
    + K("d0", ".vf-m-tap.b", "vf-m-tapk 900ms linear 800ms both")
    # D1 · D2 시트 — 새 프로젝트(어둡게 · 밝게 같은 시간표)
    + K(("d1", "d2"), ".vf-m-fab", f"vf-m-fpress 100ms linear 0ms forwards,vf-m-funpress 150ms {S} 150ms forwards", "")
    + K(("d1", "d2"), ".vf-m-fab .sl", "vf-m-fi 100ms linear 0ms both,vf-m-fo 150ms linear 150ms forwards")
    + K(("d1", "d2"), ".v4-dim", f"vf-m-fi 200ms {S} 150ms both,vf-m-fo 150ms {S} 2200ms forwards", "vf-m-fi 150ms linear 150ms both,vf-m-fo 150ms linear 2200ms forwards")
    + K(("d1", "d2"), ".vf-m-sheet", f"vf-m-sheetin 450ms {D} 150ms both,vf-m-sheetout 300ms {A} 2050ms forwards", "vf-m-rmin 150ms linear 150ms both,vf-m-rmout 150ms linear 2050ms forwards")
    + K(("d1", "d2"), ".vf-m-sheet .vf-m-bc", f"vf-m-bandk 450ms {D} 300ms both", "")
    + K(("d1", "d2"), ".v4-in.on", f"vf-m-focus 150ms {S} 650ms both")
    + K(("d1", "d2"), ".v4-in.on .lb", f"vf-m-focusl 150ms {S} 650ms both")
    + K(("d1", "d2"), ".v4-in.on .cur", "vf-m-fi 1ms linear 650ms both")
    + K(("d1", "d2"), ".vf-m-tap.a", "vf-m-tapk 300ms linear 0ms both")
    + K(("d1", "d2"), ".vf-m-tap.b", "vf-m-tapk 300ms linear 1900ms both")
    # D3 확인 창 — 보관한 문서 › 영구 삭제
    + K("d3", ".v4-dim", f"vf-m-fi 200ms {S} 250ms both,vf-m-fo 150ms {S} 1950ms forwards", "vf-m-fi 150ms linear 250ms both,vf-m-fo 150ms linear 1950ms forwards")
    + K("d3", ".vf-m-dlg", f"vf-m-rise 300ms {D} 250ms both,vf-m-sinkout 150ms {A} 1950ms forwards", "vf-m-rmin 150ms linear 250ms both,vf-m-rmout 150ms linear 1950ms forwards")
    + K("d3", ".vf-m-dlg .vf-m-bc", f"vf-m-bandk 450ms {D} 400ms both", "")
    + K("d3", ".vf-m-r.p", f"vf-m-press 100ms linear 100ms forwards,vf-m-unpress 150ms {S} 250ms forwards", "")
    + K("d3", ".vf-m-tap.a", "vf-m-tapk 300ms linear 100ms both")
    + K("d3", ".vf-m-tap.b", "vf-m-tapk 300ms linear 1800ms both")
    # D4 눌림 — 원고 행 · 떠 있는 단추
    + K("d4", ".vf-m-r.p", f"vf-m-press 100ms linear 200ms forwards,vf-m-unpress 150ms {S} 650ms forwards", "")
    + K("d4", ".vf-m-r.p>.sl", "vf-m-fi 100ms linear 200ms both,vf-m-fo 150ms linear 650ms forwards")
    + K("d4", ".vf-m-fab", f"vf-m-fpress 100ms linear 1100ms forwards,vf-m-funpress 150ms {S} 1550ms forwards", "")
    + K("d4", ".vf-m-fab .sl", "vf-m-fi 100ms linear 1100ms both,vf-m-fo 150ms linear 1550ms forwards")
    + K("d4", ".vf-m-tap.a", "vf-m-tapk 550ms linear 150ms both")
    + K("d4", ".vf-m-tap.b", "vf-m-tapk 550ms linear 1050ms both")
    # D5 메뉴 → 보관 → 괘선 알림 → 되돌리기
    + K("d5", ".vf-m-mn", f"vf-m-rise 150ms {D} 250ms both,vf-m-sinkout 150ms {A} 950ms forwards", "vf-m-rmin 150ms linear 250ms both,vf-m-rmout 150ms linear 950ms forwards")
    + K("d5", ".vf-m-r.x", f"vf-m-rowsink 200ms {A} 1000ms forwards,vf-m-col 300ms {S} 1200ms forwards,vf-m-exp 300ms {S} 2650ms forwards,vf-m-rowrise 300ms {D} 2950ms forwards",
        f"vf-m-fo 150ms linear 1000ms forwards,vf-m-col {I1} 1200ms forwards,vf-m-exp {I1} 2650ms forwards,vf-m-fi 150ms linear 2950ms forwards")
    + K("d5", ".v4-toast.vf-m-t", f"vf-m-trise 300ms {D} 1400ms both,vf-m-tsink 200ms {A} 2650ms forwards", "vf-m-fi 150ms linear 1400ms both,vf-m-fo 150ms linear 2650ms forwards")
    + K("d5", ".v4-toast.vf-m-t .rl", f"vf-m-rulek 300ms {S} 1400ms both", "")
    + K("d5", ".v4-toast.vf-m-t>b,.vf-m-go.vf-m-d5:not(.vf-m-rmv) .v4-toast.vf-m-t>.v4-pill", f"vf-m-fi 150ms {S} 1550ms both", "")
    + K("d5", ".vf-m-tap.a", "vf-m-tapk 300ms linear 100ms both")
    + K("d5", ".vf-m-tap.b", "vf-m-tapk 300ms linear 800ms both")
    + K("d5", ".vf-m-tap.c", "vf-m-tapk 300ms linear 2500ms both")
    # D6 괘선 알림 밝게 — 서재 책 보관
    + K("d6", ".vf-m-bk.x", f"vf-m-rowsink 200ms {A} 200ms forwards,vf-m-wcol 300ms {S} 400ms forwards", f"vf-m-fo 150ms linear 200ms forwards,vf-m-wcol {I1} 400ms forwards")
    + K("d6", ".v4-toast.vf-m-t", f"vf-m-trise 300ms {D} 600ms both,vf-m-tsink 200ms {A} 2700ms forwards", "vf-m-fi 150ms linear 600ms both,vf-m-fo 150ms linear 2700ms forwards")
    + K("d6", ".v4-toast.vf-m-t .rl", f"vf-m-rulek 300ms {S} 600ms both", "")
    + K("d6", ".v4-toast.vf-m-t>b,.vf-m-go.vf-m-d6:not(.vf-m-rmv) .v4-toast.vf-m-t>.v4-pill", f"vf-m-fi 150ms {S} 750ms both", "")
    + K("d6", ".vf-m-sw>.o", "vf-m-fo 150ms linear 450ms forwards")
    + K("d6", ".vf-m-sw>.n", "vf-m-fi 150ms linear 450ms both")
    + K("d6", ".vf-m-tap.a", "vf-m-tapk 300ms linear 0ms both")
    # D7 끌어 순서 바꾸기 — 사무소 정리
    + K("d7", ".r.m", "vf-m-dmove 700ms cubic-bezier(.4,0,.6,1) 550ms both")
    + K("d7", ".r.m .f", f"vf-m-dlift 150ms {S} 400ms both,vf-m-ddrop 200ms {A} 1400ms forwards", "")
    + K("d7", ".r.m .bd", f"vf-m-fi 150ms {S} 400ms both,vf-m-fo 200ms {A} 1400ms forwards", f"vf-m-fi {I1} 400ms both,vf-m-fo {I1} 1400ms forwards")
    + K("d7", ".r.s", "vf-m-shift 160ms var(--vf-fos) 900ms both", f"vf-m-shift {I1} 900ms both")
    + K("d7", ".vf-m-tap.h", "vf-m-dragk 1500ms linear 0ms both")
    + K("d7", ".vf-m-an", f"vf-m-fi 150ms {S} 1650ms both")
    # D8 화면 이동 — 위키 목록 → 문서 → 뒤로
    + K("d8", ".vf-m-pa .vf-m-r.p", f"vf-m-press 100ms linear 50ms forwards,vf-m-unpress 150ms {S} 200ms forwards", "")
    + K("d8", ".vf-m-pa", f"vf-m-fo 150ms {S} 300ms both,vf-m-fi 300ms {S} 1850ms forwards", f"vf-m-fo {I1} 300ms both,vf-m-fi {I1} 1850ms forwards")
    + K("d8", ".vf-m-pb", f"vf-m-push 300ms {D} 300ms both,vf-m-pop 200ms {A} 1850ms forwards", f"vf-m-rmin {I1} 300ms both,vf-m-rmout {I1} 1850ms forwards")
    + K("d8", ".vf-m-pb .edge", f"vf-m-fo 450ms {D} 300ms both,vf-m-fi 1ms linear 1850ms forwards", "")
    + K("d8", ".vf-m-pb .vf-m-bc", f"vf-m-bandk 450ms {D} 420ms both", "")
    + K("d8", ".vf-m-tap.a", "vf-m-tapk 300ms linear 50ms both")
    + K("d8", ".vf-m-tap.b", "vf-m-tapk 300ms linear 1700ms both")
)
CSS += "\n/* 데모 시간표 */\n" + TL


# ───────────────────────── 부품 ─────────────────────────
def bandx(text, sm=False):
    """그어지는 붓질 띠 제목. 띠만 든 사본(글자 투명)을 마스크로 드러내고, 글자는 처음부터 보인다."""
    c = "v4-band" + (" sm" if sm else "")
    return (f'<div class="vf-m-bw"><div class="v4-h vf-m-bc" aria-hidden="true"><span class="{c}">{text}</span></div>'
            f'<div class="v4-h vf-m-bx"><span class="{c}">{text}</span></div></div>')


def tap(x, y, cls=""):
    return f'<i class="vf-m-tap{" " + cls if cls else ""}" style="left:{x}px;top:{y}px" aria-hidden="true"></i>'


def bar(title, small="", lead="menu", right=()):
    """h1 위 막대 + 무대 빛(위 가장자리, 고정)."""
    return '<div class="vf-m-tb"></div><div class="vf-m-glow"></div>' + top(title, small=small, lead=lead, right=right)


def r1(title, sub="", cls="", icon=None, mono=None, end="", more=True):
    """h1 행 — 제목 · 보조 줄 · ⋮(앱 행 그대로, 겉만 판)."""
    lead = f'<span class="ico">{ic(icon, 17, 1.5)}</span>' if icon else (f'<span class="mono">{mono}</span>' if mono else "")
    mo = f'<span class="mo">{ic("more", 16, 1.6)}</span>' if more else ""
    return (f'<div class="vf-m-r{" " + cls if cls else ""}"><i class="sl"></i>{lead}<span class="tx"><b>{title}</b>'
            f'{f"<i>{sub}</i>" if sub else ""}</span>{end}{mo}</div>')


def fab(label, kind="", icon="plus", aria=None, text=True):
    inner = ic(icon, 16, 1.5) + (label if text else "")
    a = f' aria-label="{aria or label}"'
    c = "v4-pill" + (" " + kind if kind else "")
    return f'<span class="vf-m-fab"><button class="{c}"{a}><span><i class="sl"></i>{inner}</span></button></span>'


def ctl(ms, rm=True):
    return (f'<div class="vf-m-ctl"><button type="button" data-vfm-go>다시</button>'
            + ('<button type="button" data-vfm-rm aria-pressed="false">동작 줄이기</button>' if rm else "")
            + f'<input type="range" min="0" max="{ms}" step="10" value="{ms}" data-vfm-scrub aria-label="시간 끌기"><output>{ms}ms</output></div>')


def demo(key, body, ms, label, sub, compose, light=False, rm=True, h=620):
    """움직임 데모 한 대 — 「다시」 · 「동작 줄이기」 · 시간 끌기 + Compose 한 줄."""
    cls = f"v4 vf-m" if light else f"v4 v4g-nav vf-m"
    f = phone(f'<div class="v4-v vf-m-v">{body}</div>', "ink", not light, cls=cls, label=label, sub=sub, h=h)
    f = f.replace('<figure class="pf ', f'<figure data-vfm="{key}" data-ms="{ms}" class="pf ', 1)
    f = f.replace('<div class="ph ', f'<div class="ph vf-m-{key} ', 1)
    if compose:
        f = f.replace("</figcaption>", f'<p class="vf-m-cp">Compose: <code>{compose}</code></p></figcaption>', 1)
    return f.replace("</figure>", ctl(ms, rm) + "</figure>")


# ═════════════════════════ 1. 스플래시 ═════════════════════════
def _bottom(btn_attrs=""):
    return ('<div class="vf-m-bt"><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p><i>오늘 9:12</i>'
            f'<div class="nv"><span>{ic("chev", 18, 1.6, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs=btn_attrs)}<span>{ic("chevr", 18, 1.6)}</span></div>'
            '<div class="dt"><i class="on"></i><i></i><i></i><i></i><em>+</em></div></div>')


def _tp():
    return f'<div class="tp"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'


def _home_ui(btn_attrs=""):
    return f'<div class="vf-m-hui">{_tp()}{_bottom(btn_attrs)}</div>'


def _stage(flip=False, bud=90000):
    card = '<canvas class="cardcv" aria-hidden="true"></canvas>' if flip else ""
    fl = ' data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6"' if flip else ""
    lab = "현상 액자 — 아크릴 두 장 사이의 표지 그림" if flip else "빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"
    return (f'<div class="lqst hm6 fb vf-m-stg" data-bud="{bud}" data-lit="1" data-hue="{HUE0}" data-cmode="ga"{fl}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="{lab}"></canvas>{card}</div>')


def splash_layer(light=False):
    cls = "vf-m-spl" + (" lt" if light else "")
    return (f'<div class="{cls}" role="img" aria-label="Civilight 시작 장면"><div class="vf-m-veil"></div>'
            '<div class="vf-m-ttl"><i class="ru t"></i><div class="nm">CIVILIGHT</div><i class="ru b"></i></div></div>')


NX, NY, SG = 150, 282, 1.12


def _glass_still():
    """단계 띠용 — 무대 모래시계 자리를 선 그림으로 대신(정지, WebGL 아님)."""
    k = lambda x, y: f"{NX + x * SG:.1f} {NY + y * SG:.1f}"
    d = "".join(f'M{k(5 * sx, 0)}L{k(5 * sx, 6 * sy)}L{k(45 * sx, 56 * sy)}L{k(50 * sx, 88 * sy)}' for sx in (1, -1) for sy in (-1, 1))
    d += "".join(f'M{k(-54, 90 * sy)}L{k(54, 90 * sy)}' for sy in (-1, 1))
    return (f'<svg class="hgs" viewBox="0 0 300 620" aria-hidden="true"><path d="{d}" fill="none" stroke="rgba(214,214,218,.75)" stroke-width="1.2"/>'
            f'<ellipse cx="{NX}" cy="{NY}" rx="96" ry="20" fill="none" stroke="rgba(200,215,255,.45)" stroke-width="1.5"/></svg>')


def splash_live():
    body = ('<div class="vf-m-fx vf-m-sp0"><div class="vf-m-zoom">' + _stage() + '</div>' + _home_ui() + '</div>' + splash_layer())
    return demo("sp", body, 1600,
                "① 시작 장면 — 어둠에서 사무소 무대가 다가옴 → 「CIVILIGHT」 괘선 → 사무소 (합 1600ms, 새 효과)",
                "0프레임 = 어둠 #0D0E14. 100ms부터 뒤의 실제 사무소 무대(앱 효과 원본 — 모래시계 보기)가 1.06배에서 1배로 다가오며 어둠 막이 걷힘(밝기 0→1, 700 강조 감속, 흐림 없음). "
                "800ms 위 · 아래 괘선이 가운데 마름모에서 양쪽으로(300 표준) · 900ms 「CIVILIGHT」(투명도 150) → 1250ms 이름 · 괘선이 사라지고(200 강조 가속) "
                "1300ms부터 사무소 글 · 단추가 나타남(300). 무대는 처음부터 그대로 이어져 교차 페이드가 없다. 강제 재생 · 누르기로 건너뛰지 않음(앱 그대로).",
                "Box(Modifier.graphicsLayer { scaleX = s; scaleY = s }.drawWithContent { drawContent(); drawRect(Color(0xFF0D0E14), alpha = 1f - b) }) — Animatable(0→1600) 하나에서 s · b · 괘선 p · 이름 a를 읽음",
                rm=False)


def splash_light():
    body = ('<div class="vf-m-fx vf-m-sp0"><div class="vf-m-zoom">' + _stage(flip=True) + '</div>' + _home_ui() + '</div>' + splash_layer(light=True))
    return demo("spw", body, 1600, "② 밝게 — 아이보리에서 무대가 다가옴(현상 액자 보기 — 처음 값)",
                "같은 시간표. 밝은 테마의 첫 막은 어둠이 아니라 아이보리 #F4F1EA — 사무소 무대는 밝은 테마에서도 어두우므로(앱 StageInk) 「밝아짐」 대신 「아이보리 막이 걷히며 무대가 다가옴」이 된다. "
                "상태 막대 글자는 250–550ms에 어두운 → 밝은 글로. 무대 위 글 · 단추는 어둡게 값(무대가 어두우니까).",
                "같음 — 막 색만 MaterialTheme.colorScheme.background", light=True, rm=False)


def splash_rm():
    body = ('<div class="vf-m-home">' + _tp() + '<div class="fr">' + art("palace", 112, 154) + '</div>' + _bottom() + '</div>')
    return phone(f'<div class="v4-v vf-m-v">{body}</div>', "ink", True, cls="v4 v4g-nav vf-m",
                 label="③ 동작 줄이기 — 장면 없음(앱 그대로)",
                 sub="시스템 「애니메이션 삭제」면 장면을 그리지 않고 시스템 스플래시 단색 다음 바로 사무소(Root.kt 252 · 265–267 — silver = 탐정 && fx.live, fx.live = 큰 연출 && !동작 줄이기, Fx.kt 87). "
                     "「큰 연출」만 끈 경우는 지금 앱처럼 먹 한 방울(InkDropSplash, Root.kt 267). 깜빡임 · 밝기 왕복 없음.")


FILM = [(0, "어둠 — 시스템 스플래시와 같은 단색"), (250, "무대가 다가옴"), (500, "밝기 거의 다"), (800, "1배 · 괘선 시작"),
        (1000, "「CIVILIGHT」"), (1250, "멈춤 — 읽힘"), (1450, "사무소 글이 나타남"), (1600, "사무소")]


def splash_film():
    still = '<div class="vf-m-home">' + _glass_still() + '</div>'
    fr = "".join(f'<div class="fm"><div class="bx"><div class="in vf-m-in vf-m-go" style="--t:-{t}ms"><div class="vf-m-zoom">{still}</div>'
                 f'<div class="vf-m-hui" style="opacity:0">{_tp()}{_bottom()}</div>{splash_layer()}</div></div>'
                 f'<div class="fc">{t}ms<b>{cap}</b></div></div>' for t, cap in FILM)
    return ('<figure class="pf vf-m vf-m-filmf"><div class="vf-m-film">' + fr + '</div>'
            '<figcaption><b>④ 단계 띠 — 같은 시간표를 멈춰 뽑은 여덟 장</b>'
            '<span>①과 같은 CSS 시간표를 그 시각에 멈춘 그림(1/3 축소). 무대는 WebGL을 여덟 번 띄우지 않으려고 모래시계 선 그림으로 대신했다(실제는 ①의 3D 무대). '
            '0ms는 시스템 스플래시 단색과 같아 이어받는 순간 이음매가 없다(themes.xml을 바꿀 때 — 아래 메모).</span></figcaption></figure>')


SPLASH_STEPS = [
    ("0", "—", "—", "시스템 스플래시 단색 #0D0E14(제안 — 지금 앱 #111111) · 아이콘 투명 splash_blank 그대로", "그대로"),
    ("0–100", "100", "—", "한 박 어둠 — 앱이 창을 이어받는 첫 프레임이 단색과 같게(그 사이 무대 셰이더 준비)", "—"),
    ("100–800", "700", "강조 감속 (.05,.7,.1,1)", "사무소 무대 scale 1.06 → 1 · 어둠 막 투명도 1 → 0(밝기 0 → 1). 흐림 · 초점 없음", "장면 없음"),
    ("800–1100", "300", "표준 (.2,0,0,1)", "위 · 아래 괘선(1dp, 폭 223dp, 양 끝 옅게)이 가운데 마름모(6dp)에서 양쪽으로 — 사무소 제목 자리", "장면 없음"),
    ("900–1050", "150", "표준", "「CIVILIGHT」 앱 세리프 24sp · 자간 .46em 찍힘(투명도만)", "장면 없음"),
    ("1050–1250", "200", "—", "멈춤 — 이름이 읽히는 시간", "—"),
    ("1250–1450", "200", "강조 가속", "이름 · 괘선 사라짐(가라앉음 — vf.sink)", "—"),
    ("1300–1600", "300", "표준", "사무소 글 · 단추 나타남. 무대는 0ms부터 같은 무대라 교차 페이드 없음", "—"),
]


def splash_table():
    h = "<tr><th>ms</th><th>길이</th><th>곡선</th><th>무엇이</th><th>동작 줄이기</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in SPLASH_STEPS) + "</table>"


SPLASH_NOTES = (
    '<h3 style="margin-top:20px">시간표 — 합 1600ms (지금 앱 1600 + 350 = 1950보다 350 짧음)</h3>' + splash_table()
    + '<p class="note v4-ref"><b>안드로이드 SplashScreen API에서 되는 것 · 안 되는 것 (앱 확인)</b><br>'
      '· 시스템 스플래시는 단색 하나(<code>windowSplashScreenBackground</code> = <code>splash_bg</code>)와 아이콘뿐이다. 지금 앱: 밝게 #F9F9F9(values/themes.xml 12) · 밤 #111111(values-night/themes.xml 6), 아이콘 <code>splash_blank</code>(투명, themes.xml 6).'
      '<br>· 이 변형의 0프레임은 어둠 #0D0E14 / 아이보리 #F4F1EA라 지금 단색과 다르다. 그대로 두면 시스템 → 앱 넘어갈 때 #111111 → #0D0E14로 한 번 바뀐다(어둡게는 거의 안 보임, 밝게는 #F9F9F9 → #F4F1EA로 보임). '
      '맞추려면 <code>splash_bg</code> 두 값을 바꾼다 — 이 단색은 테마별이 아니라 밝게 / 어둡게 두 벌이라 다른 테마의 시작도 이 색이 된다(정해 주실 것).'
      '<br>· 무대 · 괘선 · 글자는 시스템 스플래시 안에 넣을 수 없다(아이콘 자리 하나뿐). 장면은 앱이 이어받은 뒤 Compose로 — 지금 앱과 같은 방식(MainActivity.kt 41 <code>installSplashScreen()</code> → Root.kt 265–267).'
      '<br>· <b>구조 변경 한 가지</b>: 지금은 첫 화면을 교차 페이드 때부터 그린다(Root.kt 260 <code>introDone || fading</code>). 이 장면은 사무소 무대가 처음부터 보여야 하므로 첫 화면을 0ms부터 장면 아래에 그리고, 위에 어둠 막 · 괘선 · 이름만 얹는다. '
      '무대 셰이더 준비 시간이 어둠 0–100ms 안에 들어가지 않으면 그동안 막이 덮고 있다(기기 미측정).'
      '<br>· <code>setKeepOnScreenCondition</code>은 쓰지 않는다. 강제 재생(누르기로 건너뛰지 않음) · 액티비티를 새로 만들 때만(MainActivity.kt 50–54, 회전 · 접기로 다시 만들면 안 돎) · 동작 줄이기면 장면 없음 — 지금 앱 규칙 그대로.</p>'
    + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 지금 탐정 시작 장면(액체 은 방울 → 「C」 → Civilight)을 「무대가 다가옴」으로 바꾼다 — 「(새 효과)」. '
      '② 변형 정의 META는 「초점이 맞음」이라 적었지만 브리프 3 F는 「흐림 없이」 — 흐림을 쓰지 않았다(정해 주실 것). '
      '③ 이름은 사무소 제목이 놓일 자리에 두어, 이름이 사라진 자리에 프로젝트 제목이 들어선다. ④ 실버니아 글꼴은 앱에 넣을 수 없어 앱 세리프.</p>'
)


# ═════════════════════════ 2. 모션 ═════════════════════════
CHS = [("연회의 밤", "블록 31 · 리안: 「연회장 문은 몇 시에 닫혔습니까?」"), ("사라진 은 식기", "블록 24 · 「자물쇠는 처음부터 잠겨 있었군요.」"),
       ("동쪽 회랑", "블록 12 · 회랑 끝 창이 반쯤 열려 있다."), ("집사의 알리바이", "블록 3 · 에드먼드 그레이: 「열쇠는 밤새…」"), ("왕비의 편지", "비어 있음")]


def _chapters(p=None, x=None):
    return "".join(r1(t, s, cls=("p" if i == p else ("x" if i == x else ""))) for i, (t, s) in enumerate(CHS))


BOOKS = [("은빛 궁전의 밤", "오늘 9:41", "palace", True), ("왕립 감찰원 기록", "어제 23:12", "archive", False), ("실버리움 연구 노트", "12월 2일", "lab", False)]


def _sw(a, b):
    """숫자 바뀜(보관 뒤 3 → 2 등) — 두 값을 겹쳐 두고 투명도만 오감."""
    return f'<span class="vf-m-sw"><span class="o">{a}</span><span class="n">{b}</span></span>'


def _library(x=None):
    star = f'<span class="st">{ic("star", 11)}</span>'
    more = f'<span class="mo">{ic("more", 15, 1.6)}</span>'
    books = "".join(f'<div class="vf-m-bk{" x" if i == x else ""}"><span class="cv">{art(k, 84, 112)}</span>'
                    f'<span class="tl">{star if fav else ""}<b>{t}</b>{more}</span><i>{d}</i></div>'
                    for i, (t, d, k, fav) in enumerate(BOOKS))
    return (bar("서재", small="CIVILIGHT", right=("v4_fopen", "set")) + '<div class="vf-m-sc">'
            + (f'<div class="vf-m-cnt"><span>진행 중 {_sw(num("3"), num("2"))}</span><span>보관 {_sw(num("1"), num("2"))}</span></div>' if x is not None
               else f'<div class="vf-m-cnt"><span>진행 중 {num("3")}</span><span>보관 {num("1")}</span></div>')
            + f'<div class="vf-m-r vf-m-go1"><span class="cv">{art("palace", 40, 53)}</span><span class="tx"><small>이어 쓰기</small><b>은빛 궁전의 밤</b><i>2장 · 사라진 은 식기</i></span></div>'
            + f'<div class="vf-m-shh"><b>진행 중</b><span>보관 {_sw("1", "2") if x is not None else "1"} ›</span></div>'
            + f'<div class="vf-m-shelf">{books}</div></div>')


def d0_ladder():
    lad = ('<div class="vf-m-lad">'
           '<div class="lv h0"><b>0</b><span><em>바닥</em> · 바탕 그대로, 그림자 없음<br>글 · 구역 머리 · 사무소 무대</span></div>'
           '<div class="lv h1"><b>1</b><span><em>판</em> · #1D1F2C + 윗선 .07 + 그림자 0 1 0 / 0 2 6<br>목록 행 · 카드 · 표지 · 위 막대</span></div>'
           '<div class="lv h2"><b>2</b><span><em>떠 있음</em> · #23263A + 윗선 .10 + 그림자 0 8 24 / 0 2 6<br>시트 · 메뉴 · 확인 창 · 떠 있는 단추 · 알림 · 끄는 줄</span></div></div>')
    card = ('<div class="vf-m-d0x">' + r1("사라진 은 식기", "블록 24 · 「자물쇠는 처음부터 잠겨 있었군요.」").replace('</div>', '<i class="bd"></i></div>', 1)
            + '<div class="vf-m-labs"><span class="s0">h1 판 — 쉼</span><span class="s1">누름 → 한 단계 내려앉음(h0 · 1px 아래)<small>vf.press 100ms</small></span>'
              '<span class="s2">놓음 → h1<small>150ms 표준</small></span><span class="s3">길게 눌러 끎 → 한 단계 떠오름(h2 · 1.02배 · 1.5dp 테)<small>vf.lift 150ms</small></span>'
              '<span class="s4">놓음 → 가라앉음(h1)<small>vf.sink 200ms 강조 가속</small></span></div></div>')
    body = (bar("높이 세 단계", small="시안 · 변형 F", lead=None) + f'<div class="vf-m-sc" style="padding-top:12px">{lad}</div>' + card
            + tap(150, 356, "a") + tap(150, 356, "b"))
    return demo("d0", body, 2000, "D0 · 높이 세 단계 — 한 판이 바닥 · 판 · 떠 있음을 오감",
                "모든 부품은 셋 중 하나에 놓인다. 위 세 칸 = 사양(어둡게). 아래 행 하나가: 누름 100 → h0(그림자 0 · 1px 아래) · 놓음 150 → h1 · 길게 눌러 끎 150 → h2(1.02배 · 면 #23263A · 앱 1.5dp 테) · 놓음 200 강조 가속 → h1. "
                "그림자는 늘 두 겹끼리 오가고, 윗선은 그림자가 아닌 1px 선이라 높이와 함께 바뀌지 않는다.",
                "val e by animateDpAsState(when { pressed -> 0.dp; lifted -> 8.dp; else -> 1.dp }, tween(…)); Modifier.graphicsLayer { shadowElevation = e.toPx(); translationY = if (pressed) 1.dp.toPx() else 0f }",
                h=560)


def _new_project_sheet():
    return ('<div class="v4-pn v4-sheet vf-m-sheet"><span class="hdl"></span>' + bandx("새 프로젝트")
            + '<div style="margin-top:18px">' + field("제목", placeholder="예: 유리등 항로", focus=True) + field("한 줄 소개 (나중에 써도 돼요)") + '</div>'
            + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + '</div></div>')


def d1_sheet(light=False):
    body = (_library() + fab("새 프로젝트", "pr") + '<div class="v4-dim"></div>' + _new_project_sheet() + tap(222, 582, "a") + tap(81, 585, "b"))
    if light:
        return demo("d2", body, 2400, "D2 · 밝게 — 같은 시트, 아이보리 바탕",
                    "같은 시간표 · 같은 높이 규칙. h1 = #FCFCFC + 그림자 .08 / .06, h2 = #FFFFFF + .14 / .08, 덮개 검정 .32(어둡게와 같음). 그림자가 옅어 높이 차는 면 밝기(#F4F1EA → #FCFCFC → #FFFFFF)와 함께 읽힌다. "
                    "주 단추는 4판 밝게 규칙대로 먹(아이보리 바탕 위 아이보리 단추는 안 보여서).",
                    "같음 — 그림자 색만 밝게 값(Color.Black.copy(alpha = .14f))", light=True)
    return demo("d1", body, 2400, "D1 · 시트 떠오름 · 가라앉음 — 서재 「새 프로젝트」 (띠: 새 효과)",
                "떠 있는 단추를 누르면 한 단계 내려앉고(100) 놓임(150) → 덮개 200 표준(앱 BackdropMotion) · 시트 450 강조 감속으로 아래에서 오르며 그림자 h1 → h2로 자람 · 붓질 띠 450(150 늦게) · 첫 칸 포커스 = 앱 보라 150. "
                "「취소」: 시트 300 강조 가속으로 가라앉음(그림자 h2 → h1) · 덮개 150. 시트는 아래로 떨어지는 그림자가 화면 밖이라 위 가장자리 번짐만 보인다. 글은 Library.kt 505–523 그대로, 글쇠판은 그리지 않음.",
                "CvModalBottomSheet { … } + Modifier.graphicsLayer { shadowElevation = lerp(1.dp, 8.dp, sheetState.progress).toPx() } — 길이는 sheetState.show(tween(450, easing = CvMotion.EmphasizedDecelerate))")


def d3_dialog():
    dl = ('<div class="v4-pn v4-dlg vf-m-dlg">' + bandx("「동쪽 회랑」을 영구 삭제할까요?", sm=True)
          + '<p class="d">이 장과 안의 블록이 모두 삭제돼요. 되돌릴 수 없어요.</p>'
          + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + '</div></div>')
    rows = ('<div class="vf-m-lbl">원고 2</div>'
            + r1("동쪽 회랑", "원고 · 12월 14일 보관 · 블록 12", cls="p", mono="동", end='<span class="tb2">되돌리기</span>', more=False).replace('</span></div>', f'</span><span class="mo">{ic("vf_m_del", 17, 1.5)}</span></div>', 1)
            + r1("하녀의 증언", "원고 · 12월 9일 보관 · 블록 5", mono="하", end='<span class="tb2">되돌리기</span>', more=False).replace('</span></div>', f'</span><span class="mo">{ic("vf_m_del", 17, 1.5)}</span></div>', 1)
            + '<div class="vf-m-lbl" style="padding-top:8px">위키 1</div>'
            + r1("왕실 사냥터", "장소 · 11월 30일 보관", mono="왕", end='<span class="tb2">되돌리기</span>', more=False).replace('</span></div>', f'</span><span class="mo">{ic("vf_m_del", 17, 1.5)}</span></div>', 1))
    body = (bar("보관한 문서", small="장 · 위키 문서 3개", lead="back") + f'<div class="vf-m-sc">{rows}</div>'
            + '<div class="v4-dim"></div>' + dl + tap(269, 132, "a") + tap(119, 360, "b"))
    return demo("d3", body, 2200, "D3 · 확인 창 — 보관한 문서 › 영구 삭제 (띠: 새 효과)",
                "삭제 아이콘을 누르면 그 행이 내려앉았다 놓임 → 덮개 200 · 창이 뒤에서 앞으로 떠오름 300 강조 감속(투명도 0 → 1 · .98 → 1 · 그림자 h1 → h2) · 제목 띠 450(150 늦게). "
                "「취소」: 창 150 강조 가속으로 가라앉음(→ .98 · h1 · 투명도 0) · 덮개 150. 글 · 위험 단추 자리는 앱 그대로(Archive.kt 159–168, 오른쪽 아래).",
                "AnimatedVisibility(enter = fadeIn(tween(300)) + scaleIn(tween(300, easing = CvMotion.EmphasizedDecelerate), initialScale = .98f), exit = fadeOut(tween(150)) + scaleOut(targetScale = .98f)) + 같은 진행값으로 shadowElevation 1 → 8dp")


def d4_press():
    body = (bar("원고", small="은빛 궁전의 밤") + f'<div class="vf-m-sc">{_chapters(p=1)}</div>'
            + fab("새 장", text=False) + tap(150, 165, "a") + tap(257, 582, "b"))
    return demo("d4", body, 1800, "D4 · 눌림 내려앉음 — 원고 장 행 · 떠 있는 「새 장」 (새 효과)",
                "행: 누르는 동안 h1 → h0(그림자 두 겹이 0으로 · 1px 아래, 100 선형) + 상태 층, 놓으면 150 표준으로 제자리. 떠 있는 단추: h2 → h1(1px 아래) 100, 놓음 150. "
                "앱은 지금 눌림에 높이 바뀜이 없다(CvFab 눌림 2dp = 평소 2dp, Components.kt 167). 동작 줄이기: 그림자 · 자리 그대로, 상태 층(투명도)만.",
                "val pressed by interaction.collectIsPressedAsState(); val e by animateDpAsState(if (pressed) 0.dp else 1.dp, tween(if (pressed) 100 else 150)); Modifier.graphicsLayer { shadowElevation = e.toPx(); translationY = if (pressed) 1.dp.toPx() else 0f }")


def d5_archive():
    menu = ('<div class="v4-pn vf-m-mn">' + row("제목 수정", icon="vf_m_edit") + row("위로 옮기기", icon="vf_m_up")
            + row("아래로 옮기기", icon="vf_m_dn") + row("보관", icon="vf_m_arch") + '</div>')
    t = toast("「동쪽 회랑」을 보관했어요", "되돌리기", cls="vf-m-t")
    body = (bar("원고", small="은빛 궁전의 밤") + f'<div class="vf-m-sc vf-m-rows">{_chapters(x=2)}</div>'
            + fab("새 장", text=False) + menu + t + tap(269, 222, "a") + tap(200, 369, "b") + tap(240, 525, "c"))
    return demo("d5", body, 3300, "D5 · 메뉴 → 보관 → 괘선 알림 → 되돌리기 — 원고 장 (괘선: 새 효과)",
                "⋮ → 메뉴가 ⋮ 자리에서 떠오름 150 강조 감속(.98 → 1 · h1 → h2) → 「보관」 → 메뉴 가라앉음 150 · 행이 가라앉음 200 강조 가속(h1 → h0 · 투명도 0) → 빈자리가 닫힘 300 표준 → "
                "괘선 알림이 아래에서 떠오름 300 강조 감속(8dp · h1 → h2) + 괘선이 마름모에서 양쪽으로 300 → 「되돌리기」 → 알림 가라앉음 200 · 자리가 열림 300 · 행이 떠오름 300(h0 → h1). "
                "글 · 메뉴 항목은 Manuscript.kt 131 · 245–248 그대로, 알림은 앱 「길게」(데모는 줄임).",
                "LazyColumn { items(chapters, key = { it.id }) { ChapterRow(Modifier.animateItem(fadeOutSpec = tween(200, easing = CvMotion.EmphasizedAccelerate), placementSpec = tween(300, easing = CvMotion.Standard))) } } + 메뉴 shadowElevation 8.dp")


def d6_toast_light():
    t = toast("「실버리움 연구 노트」를 보관했어요", "되돌리기", cls="vf-m-t")
    body = _library(x=2) + fab("새 프로젝트", "pr") + t + tap(283, 356, "a")
    return demo("d6", body, 2900, "D6 · 밝게 — 서재 책 보관 + 괘선 알림",
                "책 ⋮(LibraryShelf.kt 236–243 · 표지를 길게 눌러도 같은 메뉴 210–214) › 보관(메뉴는 D5와 같은 움직임이라 생략, 항목은 Library.kt 459–476) → 표지가 가라앉음 200(그림자 → 0 · 투명도) → 숫자 「진행 중 2 · 보관 2」로 바뀜 → 책장 빈자리가 닫힘 300 표준 → 알림 떠오름 300(h2 밝게 = #FFFFFF + .14 / .08) + 괘선 300. "
                "글은 Library.kt 189–195 그대로(앱 「길게」 — 데모는 2초 뒤 가라앉음). 밝게에서 금은 즐겨찾기 별 한 곳.",
                "SnackbarHost { Snackbar(Modifier.graphicsLayer { shadowElevation = 8.dp.toPx(); translationY = (1f - p) * 8.dp.toPx(); alpha = p }) } — p = animateFloatAsState(tween(300, easing = CvMotion.EmphasizedDecelerate))",
                light=True)


AR = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘", "palace"),
      ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들. · 어제", "archive"),
      ("동쪽 회랑의 편지", "봉인된 편지 한 통. · 12월 14일", "letters"),
      ("실버리움 연구 노트", "틈으로 스미는 은. · 12월 2일", "lab")]


def d7_drag():
    rows = ""
    for i, (t, d, k) in enumerate(AR):
        cls = "m" if i == 2 else ("s" if i == 1 else "")
        rows += (f'<div class="r{" " + cls if cls else ""}" style="top:{i * 63}px"><div class="f"><span class="gp">{ic("vf_m_grip", 16, 1.2)}</span>'
                 f'<span class="cv">{art(k, 32, 43)}</span><span class="tx"><b>{t}</b><i>{d}</i></span>'
                 f'<span class="mo">{ic("more", 16, 1.6)}</span><i class="bd"></i></div></div>')
    head = ('<div class="vf-m-tb"></div><div class="vf-m-glow"></div><div class="v4-top" style="padding-right:8px"><span class="ld">' + ic("x", 18, 1.5) + '</span>'
            '<span class="tt"><small>즐겨찾기 4개</small><b>사무소 정리</b></span>' + pill("완료", "pr") + '</div>'
            '<div class="vf-m-hn">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>')
    body = (head + f'<div class="vf-m-ar">{rows}<div class="end">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div></div>'
            + '<div class="vf-m-an">「동쪽 회랑의 편지」 — 2번째 자리로</div>' + tap(31, 122 + 126 + 28, "h"))
    return demo("d7", body, 2100, "D7 · 끌어 순서 바꾸기 = 떠오름 — 사무소 정리",
                "손잡이를 길게 누름(400) → 들림 150: h1 → h2(그림자 · 면 #23263A · 1.02배) + 1.5dp 밝은 테(앱 HomeArrange.kt 321) → 손가락을 그대로 따라감 → 반 칸을 넘으면 옆 줄이 비켜남(앱 tween 160) → "
                "놓음: 200 강조 가속으로 가라앉아 h1 · 안내 줄 「… — 2번째 자리로」(앱 announce, HomeArrange.kt 126). 동작 줄이기: 그림자 · 크기 그대로, 테만 바로 켜고 끔(손 따라감은 그대로).",
                "Modifier.graphicsLayer { shadowElevation = lerp(1.dp, 8.dp, lift).toPx(); scaleX = 1f + .02f * lift; scaleY = scaleX } — lift = animateFloatAsState(if (dragging) 1f else 0f, tween(if (dragging) 150 else 200)) · 앱 지금 Modifier.shadow(6.dp)")


WIKI = [("에드먼드 그레이", "인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.", "person"), ("은 식기 도난", "사건 · 연회 다음 날 아침, 은 식기 넷이 사라졌다.", "event"),
        ("리안", "인물 · 왕궁에 불려 온 탐정.", "person"), ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "place"), ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "person")]


def d8_push():
    rows = "".join(r1(t, s, icon=k, cls="p" if i == 0 else "", more=False) for i, (t, s, k) in enumerate(WIKI))
    a = '<div class="vf-m-pa">' + bar("위키", small="은빛 궁전의 밤") + f'<div class="vf-m-sc">{rows}</div>' + fab("새 문서") + '</div>'
    b = ('<div class="vf-m-pb"><i class="edge"></i>' + bar("에드먼드 그레이", small="위키 · 인물", lead="back", right=("vf_m_staro", "more"))
         + '<div class="vf-m-sc" style="padding-top:12px">' + bandx("에드먼드 그레이")
         + '<div class="vf-m-cap">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
         + '<div class="vf-m-body">서른 해째 연회장의 은 식기를 맡아 온 집사. 식기장 열쇠는 늘 허리춤에 두었다고 말한다. 연회 다음 날 아침, 가장 먼저 식기장이 비었음을 알렸다.</div></div></div>')
    body = a + b + tap(150, 108, "a") + tap(24, 49, "b")
    return demo("d8", body, 2200, "D8 · 화면 이동 — 새 화면이 위 높이로 들어와 내려앉음 (가장자리 그림자 · 띠: 새 효과)",
                "앞으로(앱 그대로): 들어오는 화면이 폭 1/8에서 밀려 들어오며 300 강조 감속 · 나가는 화면 150 사라짐. 더한 것: 들어오는 화면 왼쪽 가장자리에 h2 그림자가 붙어 들어와 450 강조 감속으로 걷힘(위 높이 → 바닥) · 제목 띠 450. "
                "뒤로(앱 그대로): 나가는 화면 1/8 + 200 강조 가속, 가장자리 그림자를 다시 달고 나감. 위키 목록 → 문서는 액체 전환이 아닌 기본 이동(LiquidNav.kt 61–79). 동작 줄이기 = 즉시(앱 tween(0)).",
                "NavDisplay(transitionSpec = { 앱 그대로 }) + 문서 화면 Modifier.dropShadow(RectangleShape, Shadow(radius = 24.dp, offset = DpOffset((-8).dp, 0.dp), color = Color.Black.copy(alpha = .55f * edge))) — edge = transition.animateFloat(tween(450)) { if (it == EnterExitState.Visible) 0f else 1f }")


HEIGHTS = [
    ("h0 바닥", "바탕 #1B1C2A → #16171F / #F4F1EA", "없음", "없음", "글 · 구역 머리 · 사무소 무대 · 화면 자체", "바탕(앱 background)", "—"),
    ("h1 판", "#1D1F2C / #FCFCFC", "rgba(255,255,255,.07) / .9", "0 1px 0 rgba(0,0,0,.5) + 0 2px 6px .35 / 0 1px 2px .08 + 0 2px 6px .06",
     "목록 행 · 카드 · 표지 · 위 막대 · 이어 쓰기 카드", "CvCard shadowElevation 1dp(Components.kt 262) · 표지 1dp(LibraryShelf.kt 171)", "shadowElevation = 1.dp + drawLine(윗선)"),
    ("h2 떠 있음", "#23263A / #FFFFFF", "rgba(255,255,255,.10)", "0 8px 24px rgba(0,0,0,.55) + 0 2px 6px .4 / .14 + .08",
     "시트 · 메뉴 · 확인 창 · 떠 있는 단추 · 알림 · 끄는 줄", "CvFab 2–3dp(Components.kt 167) · 메뉴 MenuDefaults.ShadowElevation(Overlays.kt 226) · 끄는 줄 6dp(HomeArrange.kt 318) · 끄는 블록 8dp(Blocks.kt 115)",
     "shadowElevation = 8.dp (또는 dropShadow 두 겹)"),
]

TOKENS = [
    ("vf.rise 떠오름", "scale .98 → 1 + 투명도 + 그림자 h1 → h2 · 300 강조 감속", "Medium 300 · EmphasizedDecelerate (사다리 안)", "투명도 150 · 그림자 h2 고정"),
    ("vf.sink 가라앉음", "200 강조 가속 · 그림자 → 한 단계 아래 · .98", "<b>200 = 사다리 밖</b>(앱 뒤로 가기 200과 같음, Root.kt 411)", "투명도 150"),
    ("vf.press 눌림", "100 선형 · 한 단계 아래 + 1px 아래 · 놓음 150 표준", "<b>100 = 사다리 밖</b>(새 값) · 놓음 Short 150", "그림자 · 자리 그대로, 상태 층만"),
    ("vf.lift 끌기", "150 표준 · h1 → h2 + 1.02배 + 1.5dp 테(앱)", "Short 150 · 앱 지금 = shadow 6dp 즉시(HomeArrange.kt 318)", "테만 즉시"),
    ("vf.sheet", "450 강조 감속(오름) / 300 강조 가속(내림)", "Long / Medium — 앱은 M3 기본(Overlays.kt 193)", "투명도 150"),
    ("vf.dialog", "300 강조 감속(rise) / 150 강조 가속(sink)", "Medium / Short — 앱은 M3 기본(Overlays.kt 149)", "투명도 150"),
    ("vf.menu", "150 강조 감속(rise, ⋮ 자리에서) / 150 강조 가속", "Short — 앱은 M3 기본(Overlays.kt 226)", "투명도 150"),
    ("vf.rule 괘선 (새 효과)", "300 표준 · 가운데 마름모에서 양쪽 · 글 150(+150)", "Medium · Standard", "다 그린 선"),
    ("vf.band 붓질 띠 (새 효과)", "450 강조 감속 · 판보다 150 늦게", "Long · EmphasizedDecelerate", "다 그린 띠"),
    ("vf.edge 화면 가장자리 (새 효과)", "들어오는 화면 왼쪽 h2 그림자 → 0, 450 강조 감속", "Long", "없음(이동 즉시)"),
    ("scrim 덮개", "200 / 150 · 표준 · 검정 .32 하나(밝게 · 어둡게 같음). 시안은 흐림 없이 그림", "앱 BackdropMotion: 흐림 되는 기기(폴드8 포함, API 31+)는 .32 + 뒤 흐림 16dp, 흐림 못 하면 .40(Backdrop.kt 59–87)", "투명도 150 · 흐림 없음"),
    ("nav.push / pop", "1/8 + 300 강조 감속 · 나감 150 / 나감 1/8 + 200 강조 가속 · 들어옴 300", "앱 그대로(Root.kt 404–412)", "즉시(앱 tween(0))"),
    ("row.collapse / expand", "가라앉음 200 → 빈자리 300 표준 / 자리 300 → 떠오름 300", "Medium · Standard", "투명도 150 · 높이 즉시"),
    ("drag.shift 비켜남", "160 · FastOutSlowIn(.4,0,.2,1)", "<b>앱 값 그대로 160</b>(HomeArrange.kt 257, 사다리 밖)", "즉시"),
    ("splash", "100 어둠 → 700 다가옴 → 300 괘선 → 200 멈춤 → 350 사무소 = 1600", "앱 1600 + 350 = 1950보다 짧음", "장면 없음"),
]


def height_table():
    h = "<tr><th>높이</th><th>면(어둡게 / 밝게)</th><th>1px 윗선</th><th>그림자(어둡게 / 밝게)</th><th>쓰는 곳</th><th>앱 지금</th><th>Compose</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in HEIGHTS) + "</table>"


def token_table():
    h = "<tr><th>토큰</th><th>값</th><th>앱 CvMotion과 대조</th><th>동작 줄이기</th></tr>"
    return ('<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in TOKENS) + "</table>"
            + '<p class="note v4-ref"><b>스프링을 쓰지 않은 이유</b> · 변형 F의 움직임은 「높이」 — 그림자가 튀면 판이 출렁여 보인다. 되튐 없는 트윈만 쓰고, 손으로 끄는 것만 손가락을 그대로 따른다. '
              '<b>CSS 두 겹 ↔ Compose 한 겹</b>: 시안의 그림자 두 겹(가까운 짙은 겹 + 먼 옅은 겹)은 안드로이드 RenderNode 그림자(앰비언트 + 스폿) 한 번과 거의 같은 모양이다. 그래서 기본은 <code>shadowElevation</code>(1dp / 8dp)이고, '
              '값을 그대로 맞춰야 할 때만 <code>Modifier.dropShadow</code>(BOM 2026.12 — compose-ui 1.9+, 앱은 아직 안 씀)를 h2에만 쓴다.</p>')


# ═════════════════════════ 3. 효과 ═════════════════════════
def vfx_fig(key, body, label, sub, acts, where, dur, rmtxt, perf, level):
    f = phone(f'<div class="v4-v vf-m-v"><div class="vf-m-fx" data-vfmx="{key}">{body}</div></div>', "ink", True,
              cls="v4 v4g-nav vf-m", label=label, sub=sub)
    spec = (f'<dl class="vf-m-spec"><dt>켜지는 곳</dt><dd>{where}</dd><dt>길이</dt><dd>{dur}</dd><dt>높이</dt><dd>{level}</dd>'
            f'<dt>동작 줄이기</dt><dd>{rmtxt}</dd><dt>폴드8</dt><dd>{perf}</dd></dl>')
    f = f.replace("</figcaption>", spec + "</figcaption>", 1)
    b = ('<div class="vf-m-ctl">' + "".join(f'<button type="button" data-vfmx-act="{key}:{a}">{t}</button>' for a, t in acts)
         + '<button type="button" data-vfmx-rm aria-pressed="false">동작 줄이기</button>'
         + f'<output data-vfmx-lab="{key}"></output></div>')
    return f.replace("</figure>", b + "</figure>")


def v1_hourglass():
    body = _stage() + '<div class="vf-m-hit2" data-vfmx-nudge role="button" aria-label="무대 누르기"></div>' + _home_ui()
    return vfx_fig("hg", body, "V1 · 모래시계 무대 — 사무소(모래시계 보기)",
                   "앱 3D 레이마칭 무대 그대로(유리 · 수은 모래 · 빛 고리 · 매달린 실), 무대 바탕만 남흑 #1B1C2A로 다시 렌더링. 빛 색 = 프로젝트 색. 무대를 누르면 살짝 기울었다 돌아옴.",
                   (("nudge", "누르기"),),
                   "사무소(설정 › 화면 효과 › 사무소 보기 = 모래시계)",
                   "늘 돎(사용자가 고른 앱 무대 — 새로 더한 장식 아님) · 누르기 한 번",
                   "h0 — 무대가 곧 바닥. 위 글 · 단추도 h0(판 없음 — 무대를 가리지 않게)",
                   "정지 그림(무대 멈춤)", "<b>실측</b>(커버, 홈 무대): 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19 → 자동 해상도 사다리(StageLadder.kt 21–28). 펼친 화면 · 120Hz 미측정")


def v2_frame():
    body = _stage(flip=True) + '<div class="vf-m-hit2" data-vfmx-nudge role="button" aria-label="액자 누르기"></div>' + _home_ui()
    return vfx_fig("fr", body, "V2 · 현상 액자 — 사무소(처음 보기)",
                   "앱 처음 값 「현상 액자」(Theme.kt 209): 맑은 아크릴 두 장 사이 표지 그림 + 뒤 무대. 누르면 320ms 3.5% 눌림 + 무지개 띠 한 번(앱 그대로). "
                   "변형 F의 「눌림 = 내려앉음」과 같은 방향이라 그대로 둔다(그림자를 더하지 않음 — 액자 그림자는 무대 셰이더 안).",
                   (("nudge", "누르기 320"),),
                   "사무소(처음 보기) · 누르기",
                   "누름 320ms(DevelopFrameStage.kt 60 · 187–189)",
                   "h0 무대 안의 액자(셰이더가 그림자까지 그림)",
                   "눌림 없음 · 정지 그림", "같은 무대 셰이더 + 카드 층 — V1과 같은 사다리. 미측정")


def _overview():
    return ('<div class="vf-m-ovw">' + bar("은빛 궁전의 밤", small="프로젝트", lead="back", right=("more",))
            + '<div class="vf-m-sc">' + r1("원고", "5장", icon="quill", more=False) + r1("위키", "9문서", icon="wiki", more=False)
            + r1("추리 보드", "카드 6", icon="nodes", more=False) + '</div></div>')


def v3_melt():
    trA = '<div class="hmsw vf-m-sw">' + _stage(bud=70000) + '</div>' + _home_ui('data-vfmx-act="mt:fwd"')
    body = (f'<div class="lqt tr-hmopen" data-tr="hmopen"><div class="trL trA">{trA}</div><div class="trL trB">{_overview()}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    return vfx_fig("mt", body, "V3 · 녹는 전환 — 사무소 「열기」 → 개요",
                   "앱 「열기」 그대로: ① 녹기 0–850 → ② 퍼짐 700–1260 · 너울 → ③ 1400–1800 막 끝이 말리며 올라가 개요. 돌아오기 1500. 개요 쪽은 변형 F의 h1 위 막대 · 행.",
                   (("fwd", "열기 1800"), ("back", "돌아오기 1500")),
                   "사무소 「열기」 → 개요",
                   "1800 / 돌아오기 1500 · 품질 낮음 = 960 / 700(HomeMelt.kt 166 · 193)",
                   "화면 전체(h0 → h0) — 막 아래 개요의 h1 판은 막이 걷힌 뒤 그대로 보임(높이 움직임 더하지 않음)",
                   "그리지 않음 → 150 교차 페이드", "3D 무대 셰이더 + 녹기 — 무대와 같은 등급, 전환 주사율(처음 120). 미측정")


def _chapter(title, blocks):
    bl = "".join(f'<div class="vf-m-blk">{f"<b>{w}</b>" if w else ""}{t}</div>' for w, t in blocks)
    return bar(title, small="원고", lead="back", right=("more",)) + f'<div class="vf-m-sc" style="padding-top:12px">{bl}</div>'


BLOCKS = [("리안", "자물쇠는 처음부터 잠겨 있었군요. 그렇다면 은은 실버리움처럼 틈으로 스며 나간 겁니다."),
          ("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), ("", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.")]


def v4_trans():
    c2 = _chapter("사라진 은 식기", BLOCKS)
    c3 = _chapter("동쪽 회랑", [("", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")])
    wave = f'<div class="lqt tr-wave" data-tr="wave"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    ms = '<div class="vf-m-ovw">' + bar("원고", small="은빛 궁전의 밤") + f'<div class="vf-m-sc">{_chapters()}</div></div>'
    veil = f'<div class="lqt tr-sweep vf-m-off" data-tr="sweep"><div class="trL trA">{_overview()}</div><div class="trL trB">{ms}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("tr", wave + veil, "V4 · 액체 전환 — 장 넘기기 물결 · 수은 막",
                   "앱이 고르는 규칙 그대로(LiquidNav.kt 61–79): 같은 프로젝트 장 → 장 = 물결(쓸고 들어옴 345 → 덮고 너울 135 → 밀려 올라가며 다음 장 480), "
                   "개요 · 원고 · 추리 보드 · 위키 사이 패널 이동 = 수은 막. 뒤로 가기에는 수은 막을 쓰지 않음.",
                   (("wave", "물결 2장 → 3장"), ("waveb", "물결 거꾸로"), ("sweep", "수은 막 개요 → 원고")),
                   "장 → 장(원고) · 패널로 개요 · 원고 · 위키 · 추리 보드 이동 / 사무소 · 서재 · 즐겨찾기 · 조사 수첩 이동",
                   "물결 960 / 700 · 수은 막 760 / 570(Transitions.kt 43–47)",
                   "화면 전체 — 액체가 대신 그리는 동안 D8의 가장자리 그림자는 쓰지 않음(앱 liquid.instant와 같은 자리, Root.kt 404)",
                   "150 교차 페이드(Transitions.kt 91)", "2D 거리장, 전체 화면 1회 — 전환 주사율. 폴드8 미측정")


def v5_save():
    tb = ('<div class="vf-m-tb"></div><div class="vf-m-glow"></div><div class="v4-top"><span class="ld">' + ic("back", 18, 1.5) + '</span><span class="tt"><small>원고</small><b>사라진 은 식기</b></span>'
          '<span class="vf-m-sv">저장됨</span><span class="ib">' + ic("more", 18, 1.5) + '</span></div>')
    bl = "".join(f'<div class="vf-m-blk">{f"<b>{w}</b>" if w else ""}{t}</div>' for w, t in BLOCKS)
    mo = '<div class="lqm6 vf-m-mo" data-mo="save" data-grp="vf-m"><i data-a="line" class="vf-m-svl"></i><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("sv", tb + f'<div class="vf-m-sc" style="padding-top:12px">{bl}</div>' + mo, "V5 · 저장 물결 — 원고 위 막대 「저장됨」",
                   "앱 그대로: 저장이 끝난 순간 은 방울이 떨어져(강조 가속) 「저장됨」 밑선에 닿아 퍼짐(강조 감속).",
                   (("play", "저장 900"),),
                   "원고 편집 위 막대 — 저장이 끝날 때마다(실패면 없음) · Editor.kt 593–596",
                   "900(Moments.kt 58)",
                   "h1 위 막대 안 — 막대의 높이는 바뀌지 않음",
                   "「저장됨」 글자만(큰 연출 끔도 같음)", "위 막대 높이만 그리는 작은 2D — 순간에만. 미측정")


def v6_seal():
    lock = ('<div class="vf-m-ovw">' + bar("기밀 서고", small="CIVILIGHT") + '<div class="vf-m-lk">'
            '<div class="vf-m-seal"><canvas class="vf-m-sealcv" aria-hidden="true"></canvas><i class="fb"></i></div>'
            + bandx("기밀 서고가 잠겨 있어요", sm=True) + '<p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            + pill("열기", "pr", icon="unlock", attrs='data-vfmx-act="sl:open"') + '</div></div>')
    inside = ('<div class="vf-m-ovw">' + bar("기밀 서고", small="CIVILIGHT", right=("lock",)) + '<div class="vf-m-sc">'
              '<p style="font:400 10.5px/1.55 var(--fs);color:var(--v4-t2);margin:0 2px 8px">잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</p>'
              + r1("은빛 궁전의 밤 · 외전", "1장까지 · 어제", icon="vault") + r1("에일라 왕국 연대기", "초고 B · 12월 3일", icon="scroll") + '</div></div>')
    body = f'<div class="lqt tr-sun" data-tr="sun"><div class="trL trA">{lock}</div><div class="trL trB">{inside}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("sl", body, "V6 · 밀랍 봉인 + 검은 태양 — 기밀 서고",
                   "앱 순서 그대로: 인증 → 봉인에 금이 가고 조각이 밀려남 → 검은 태양 문(은 고리 + 바늘 72개)이 열림 → 안. 잠글 때: 문이 닫힘 → 봉인이 붓고 눌려 굳음. 밀랍 진홍은 사용자 결정 색 그대로, 봉인 둘레 종이만 남흑. 인증 창은 생략.",
                   (("open", "풀기 1100 + 900"), ("close", "잠그기 650 + 1500")),
                   "서재 패널 › 기밀 서고 · LibraryLists.kt 228–234",
                   "풀기 1100 → 문 900 / 문 닫힘 650 → 잠금 1500(WaxSeal.kt 72–73)",
                   "h0 바닥에 찍힌 봉인(셰이더가 돋움까지 그림) — 판을 더하지 않음",
                   "끝 그림으로 바로(WaxSeal.kt 104) · 문은 150 교차 페이드", "봉인 원 안 셰이더, 끝나면 정지 그림 · 문 = 전체 화면 2D 1회. 미측정")


def v7_ribbon():
    doc = (bar("은 식기 도난", small="위키 · 사건", lead="back", right=("star", "more")) + '<div class="vf-m-sc" style="padding-top:12px">' + bandx("은 식기 도난")
           + '<div class="vf-m-cap">연회 다음 날 아침, 은 식기 넷이 사라졌다.</div>'
           + '<div class="vf-m-body">연회가 끝난 다음 날 아침, 식기장에서 선왕의 은 식기 넷이 사라졌다. 자물쇠는 잠겨 있었고 열쇠는 집사의 허리춤에 있었다. 회랑 끝 창틀에 은빛 얼룩이 남았다.</div></div>')
    bnd = ('<div class="vf-m-band" aria-hidden="true"><div class="st6" data-st6="rib" data-bud="80000"><canvas aria-hidden="true"></canvas></div>'
           '<div class="lqm6" data-mo="solve" data-grp="vf-m"><i data-a="na" style="left:14%"></i><i data-a="nb" style="left:80%"></i><canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    t = toast("「은 식기 도난」을 보관했어요", "되돌리기", cls="vf-m-rbt", style="display:none")
    return vfx_fig("rb", doc + bnd + t, "V7 · 금 리본 + 사건 해결 — 사건 문서 보관",
                   "앱 그대로: 사건 분류 문서를 ⋮ › 보관하면 문서 가운데 220dp 띠에 금 액체 리본이 감기고 띠 가운데 은 줄기 둘이 자라 맞붙음 → 1.8초 뒤 띠가 걷힘 · 누르면 바로 닫힘. 알림 = 괘선 알림(앱 「짧게」). 금 리본 = 사용자 결정 색 그대로, 띠 바탕만 남흑.",
                   (("play", "보관(사건 해결)"),),
                   "위키 › 사건 문서 ⋮ › 보관 · PageDetailScreen.kt 300–311, Solved.kt 8–39",
                   "리본 감기 1800 강조 감속(GoldRibbonStage.kt 69) · 해결 900 → 띠 사라짐 350",
                   "띠는 문서 위에 겹치지만 그림자를 달지 않음(앱 그대로 — 띠가 곧 무대) · 알림만 h2",
                   "띠 없이 알림만(앱 fx.live 조건, PageDetailScreen.kt 302)", "220dp 띠 안 3D 레이마칭 · 무대 주사율 상한. 미측정")


def v8_link():
    a = '<div class="vf-m-nd" style="left:16px;top:190px" data-a="na"><small>인물</small><b>에드먼드 그레이</b>연회장 집사</div>'
    b = '<div class="vf-m-nd" style="left:160px;top:310px" data-a="nb"><small>장소</small><b>식기장</b>은 식기 보관장</div>'
    mo = ('<div class="lqm6 vf-m-mo" data-mo="link" data-grp="vf-m"><i data-a="na"></i><i data-a="nb"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = bar("추리 보드", small="은빛 궁전의 밤", right=("list",)) + a + b + '<i class="vf-m-ln" aria-hidden="true"></i>' + mo
    return vfx_fig("lk", body, "V8 · 연결 은 줄 — 추리 보드",
                   "앱 그대로: 두 카드를 이으면 앞 카드에서 은 줄이 뻗어 뒤 카드에 닿고(강조 감속) 방울 하나가 줄을 따라 건너감. 끝나면 보드의 연결선. 카드 모양은 추리 보드 모듈 몫 — 여기선 자리만(h1 판).",
                   (("play", "잇기 900"),),
                   "추리 보드 노드 › 연결 → 다른 노드 · NodesScreen.kt 194",
                   "900(Moments.kt 60)",
                   "h1 카드 사이 h0 바닥 위를 지나는 줄 — 카드보다 낮게(카드가 줄을 덮음)",
                   "끝 그림 150 페이드", "줄 둘레만 그리는 2D — 순간에만. 미측정")


PERF = [
    ("모래시계 무대 · 현상 액자", "사무소 — 늘 그림(앱 그대로)", "늘 돎 · 누름 320", "<b>실측</b>(커버, 홈 무대): 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19 → 사다리 1.34 → 1.0 → 0.8 → 0.67, 넘치면 30fps까지. 펼친 화면 · 120Hz 미측정"),
    ("녹는 전환", "사무소 「열기」 · 돌아오기", "1800 / 1500", "무대와 같은 3D 셰이더 — 미측정"),
    ("물결 · 수은 막 · 검은 태양", "장 → 장 · 패널 이동 · 기밀 서고 문", "960/700 · 760/570 · 900/650", "2D 거리장, 전체 화면 1회 — 미측정"),
    ("저장 물결 · 연결 은 줄 · 사건 해결", "원고 저장 · 보드 잇기 · 사건 보관", "900 · 900 · 900", "작은 면적 2D, 순간에만 — 미측정"),
    ("밀랍 봉인 · 금 리본", "기밀 서고 · 사건 보관 띠", "1500 / 1100 · 1800 + 350", "작은 원 셰이더 · 220dp 띠 3D — 미측정"),
    ("시작 장면 (새 효과)", "앱 열 때(액티비티 새로 만들 때)", "1600", "무대 셰이더를 0ms부터 그림 + 막 · 선 두 줄 · 글자 — 무대 첫 프레임 준비가 어둠 100ms 안인지 미측정. 지금 액체 은 스플래시(WebGL 한 번 더)보다 셰이더 하나가 적음(추정)"),
    ("높이 그림자 — h1 행 여럿 (새)", "목록 · 서재 · 원고 · 위키 — 한 화면 5–8장", "늘 있음(움직이지 않음)", "RenderNode 그림자(shadowElevation 1dp)는 RenderThread가 그려 비용이 낮다 — 앱 CvCard가 이미 씀. "
     "두 겹 흐림 그림자(dropShadow)를 행마다 달면 흐림 패스가 행 수만큼 늘어 120Hz 스크롤에서 부담이 될 수 있음 → <b>h1은 기본 그림자 한 겹 + 1px 윗선</b>, 두 겹은 h2(한 화면 1–2장)에만. 미측정"),
    ("높이 바뀜 — 떠오름 · 가라앉음 · 눌림 (새 효과)", "시트 · 확인 창 · 메뉴 · 알림 · 누를 때 · 끌 때", "100–450", "graphicsLayer의 shadowElevation · 크기 · 투명도만 바꿈(다시 배치 없음) — 그림자 모양만 다시 계산. "
     "빈자리 닫힘만 배치를 바꿈(animateItem). 120Hz 프레임 예산 8.3ms 안으로 추정 · 미측정"),
]


def perf_table():
    h = "<tr><th>효과</th><th>켜지는 곳</th><th>길이 ms</th><th>성능 메모 — 폴드8 120Hz</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in PERF) + "</table>"


# ═════════════════════════ JS ═════════════════════════
JS = r"""<script>(()=>{
if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;d.style.display='none';d.innerHTML='<canvas aria-hidden="true"></canvas>';document.currentScript.after(d);}
const NAV='__NAV__',MARKL=__MARKL__;
const cl=x=>Math.max(0,Math.min(1,x));
const sysRm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
// ── 1 · 2절: CSS 시간표 데모 — 다시 · 동작 줄이기 · 시간 끌기 ──
const anims=f=>f.querySelector('.ph').getAnimations({subtree:true}).filter(a=>{const t=a.effect&&a.effect.target;return !(t&&t.closest&&t.closest('.lqst,.lqt,.lqm6'));});
const out=(f,t)=>{const o=f.querySelector(':scope>.vf-m-ctl output');if(o)o.textContent=Math.round(t)+'ms';};
const play=f=>{const ph=f.querySelector('.ph');ph.classList.remove('vf-m-go');void ph.offsetWidth;ph.classList.add('vf-m-go');
  const ms=+f.dataset.ms,t0=performance.now(),r=f.querySelector('[data-vfm-scrub]');cancelAnimationFrame(f.__raf);
  const tick=now=>{const t=Math.min(ms,now-t0);out(f,t);if(r)r.value=t;if(t<ms)f.__raf=requestAnimationFrame(tick);};f.__raf=requestAnimationFrame(tick);};
const scrub=(f,t)=>{const ph=f.querySelector('.ph');cancelAnimationFrame(f.__raf);if(!ph.classList.contains('vf-m-go'))ph.classList.add('vf-m-go');
  anims(f).forEach(a=>{a.pause();a.currentTime=t;});out(f,t);};
document.querySelectorAll('figure[data-vfm]').forEach(f=>{
  const ph=f.querySelector('.ph'),rb=f.querySelector('[data-vfm-rm]');
  if(rb&&sysRm()){rb.setAttribute('aria-pressed','true');ph.classList.add('vf-m-rmv');}
  f.querySelector('[data-vfm-go]')?.addEventListener('click',()=>play(f));
  rb?.addEventListener('click',e=>{const on=e.currentTarget.getAttribute('aria-pressed')!=='true';e.currentTarget.setAttribute('aria-pressed',on);ph.classList.toggle('vf-m-rmv',on);play(f);});
  f.querySelector('[data-vfm-scrub]')?.addEventListener('input',e=>scrub(f,+e.target.value));
});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){play(e.target);io.unobserve(e.target);}}),{threshold:.45});
document.querySelectorAll('figure[data-vfm]').forEach(f=>io.observe(f));

// ── 3절: 지금 앱 효과(LQ2 · GLX) — 이 모듈 보기(.vf-m-fx 안)에만 진행값을 넘긴다 ──
const init=()=>{
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const viewOf=el=>{const l=L();return l&&el?l.views.find(v=>v.el===el):null;};
  const kick=()=>{const l=L();if(l)l.freeze('.vf-m-nil',null);};
  const mine=v=>v.el&&v.el.closest&&v.el.closest('.vf-m-fx');
  // 무대 바탕을 남흑으로(build 결과에 넣는다 — 밝은 무대용 data-bgc는 빛을 낮추므로 쓰지 않음)
  const tint=()=>{const l=L();if(!l||typeof GLX==='undefined'||!GLX)return false;l.views.forEach(v=>{if(v.__vfm||!mine(v)||typeof v.build!=='function')return;const b=v.build;
    v.build=(now,rc,vv)=>{const r=b(now,rc,vv)||{};if(!r.bgc)r.bgc=NAV;if(r.U&&r.U.uBg)r.U.uBg=GLX.lin(NAV);return r;};v.__vfm=1;v.dirty=true;});kick();return true;};
  let tries=0;const tryTint=()=>{if(!tint()&&tries++<120)requestAnimationFrame(tryTint);};tryTint();setTimeout(tint,800);
  const at=(cv,t)=>{const v=viewOf(cv);if(!v)return false;v.freeze=t;v.an={};v.dirty=true;kick();return true;};
  const fx=k=>document.querySelector(`.vf-m-fx[data-vfmx="${k}"]`);
  const figOf=k=>fx(k)?.closest('figure');
  const rmOn=k=>sysRm()||!!figOf(k)?.classList.contains('vf-m-rmon');
  const lab=(k,s)=>{const o=document.querySelector(`[data-vfmx-lab="${k}"]`);if(o)o.textContent=s;};
  const fade=k=>{const el=fx(k);if(!el)return;el.classList.remove('vf-m-fade');void el.offsetWidth;el.classList.add('vf-m-fade');};
  const run=(k,ms,fn)=>new Promise(res=>{if(rmOn(k)){fn(1);fade(k);res();return;}const t0=performance.now();const tick=now=>{const p=cl((now-t0)/ms);fn(p);if(p<1)requestAnimationFrame(tick);else res();};requestAnimationFrame(tick);});
  document.querySelectorAll('.vf-m-fx [data-vfmx-nudge]').forEach(h=>h.addEventListener('click',()=>{const k=h.closest('.vf-m-fx').dataset.vfmx;const st=h.parentElement.querySelector('.lqst.hm6');if(!st||rmOn(k)){lab(k,'동작 줄이기 — 움직임 없음');return;}st.dataset.nudge=performance.now();st.querySelectorAll('canvas').forEach(c=>{const v=viewOf(c);if(v)v.dirty=true;});kick();lab(k,k==='fr'?'눌림 320ms':'누르기');}));
  // 밀랍 봉인(GLX 'seal' 직접)
  const sealCv=document.querySelector('.vf-m-sealcv');
  const drawSeal=(t,b)=>{if(!sealCv||typeof GLX==='undefined'||!GLX||GLX.lost)return false;const r=sealCv.getBoundingClientRect();if(r.width<2)return false;
    const d=Math.min(devicePixelRatio||1,1.5),w=Math.max(2,Math.round(sealCv.offsetWidth*d)),h=Math.max(2,Math.round(sealCv.offsetHeight*d));
    const src=GLX.draw('seal',w,h,{uT:t,uB:b,uAlb:GLX.lin('#8b1e2b'),uSpec:GLX.lin(MARKL),uMet:.06,uPaper:GLX.lin(NAV),uEmb:1,uZoom:1.42,uQs:4});if(!src)return false;
    if(sealCv.width!==w||sealCv.height!==h){sealCv.width=w;sealCv.height=h;}const g=sealCv.getContext('2d');g.clearRect(0,0,w,h);g.drawImage(src,0,src.height-h,w,h,0,0,w,h);sealCv.classList.add('on');return true;};
  if(sealCv){let n=0;const io2=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const go=()=>{if(!drawSeal(1,0)&&n++<120)requestAnimationFrame(go);};go();io2.disconnect();}}),{rootMargin:'200px'});io2.observe(sealCv);}
  const tr=(k,sel)=>fx(k)?.querySelector(sel+' canvas.lqo');
  const ACT={
    'hg:nudge':()=>fx('hg').querySelector('[data-vfmx-nudge]').click(),
    'fr:nudge':()=>fx('fr').querySelector('[data-vfmx-nudge]').click(),
    'mt:fwd':async()=>{const cv=tr('mt','.lqt');lab('mt',rmOn('mt')?'동작 줄이기 — 150 교차 페이드':'열기 1800ms');await run('mt',1800,p=>at(cv,p));},
    'mt:back':async()=>{const cv=tr('mt','.lqt');lab('mt',rmOn('mt')?'동작 줄이기 — 150 교차 페이드':'돌아오기 1500ms');await run('mt',1500,p=>at(cv,1-p));},
    'tr:wave':async()=>{const f=fx('tr');f.querySelector('[data-tr=sweep]').classList.add('vf-m-off');f.querySelector('[data-tr=wave]').classList.remove('vf-m-off');lab('tr',rmOn('tr')?'동작 줄이기 — 150 교차 페이드':'물결 960ms');await run('tr',960,p=>at(tr('tr','[data-tr=wave]'),p));},
    'tr:waveb':async()=>{const f=fx('tr');f.querySelector('[data-tr=sweep]').classList.add('vf-m-off');f.querySelector('[data-tr=wave]').classList.remove('vf-m-off');lab('tr',rmOn('tr')?'동작 줄이기 — 150 교차 페이드':'물결 거꾸로 700ms');await run('tr',700,p=>at(tr('tr','[data-tr=wave]'),1-p));},
    'tr:sweep':async()=>{const f=fx('tr');f.querySelector('[data-tr=wave]').classList.add('vf-m-off');const s=f.querySelector('[data-tr=sweep]');s.classList.remove('vf-m-off');at(tr('tr','[data-tr=sweep]'),0);lab('tr',rmOn('tr')?'동작 줄이기 — 150 교차 페이드':'수은 막 760ms');await run('tr',760,p=>at(tr('tr','[data-tr=sweep]'),p));},
    'sv:play':async()=>{const cv=fx('sv').querySelector('.lqm6 canvas.lqo');if(rmOn('sv')){at(cv,1);lab('sv','동작 줄이기 — 「저장됨」 글자만');return;}lab('sv','저장 900ms');await run('sv',900,p=>at(cv,p));},
    'sl:open':async()=>{const cv=tr('sl','.lqt');at(cv,0);if(rmOn('sl')){drawSeal(1,1);at(cv,1);fade('sl');lab('sl','동작 줄이기 — 끝 그림');return;}lab('sl','봉인 풀기 1100ms');await run('sl',1100,p=>drawSeal(1,p));lab('sl','검은 태양 900ms');await run('sl',900,p=>at(cv,p));lab('sl','끝');},
    'sl:close':async()=>{const cv=tr('sl','.lqt');if(rmOn('sl')){at(cv,0);drawSeal(1,0);fade('sl');lab('sl','동작 줄이기 — 끝 그림');return;}lab('sl','문 닫힘 650ms');await run('sl',650,p=>at(cv,1-p));lab('sl','봉인 1500ms');await run('sl',1500,p=>drawSeal(p,0));lab('sl','끝');},
    'rb:play':async()=>{const f=fx('rb'),bnd=f.querySelector('.vf-m-band'),st=bnd.querySelector('.st6 canvas'),mo=bnd.querySelector('.lqm6 canvas.lqo'),t=f.querySelector('.vf-m-rbt');
      t.style.display='flex';t.style.opacity='1';
      if(rmOn('rb')){bnd.style.opacity='0';lab('rb','동작 줄이기 — 띠 없이 알림만');setTimeout(()=>t.style.display='none',2000);return;}
      bnd.style.transition='none';bnd.style.opacity='1';const v=viewOf(st);if(v){v.still=false;v.an.m={t0:performance.now(),dur:1800};v.dirty=true;}kick();
      lab('rb','리본 1800 · 해결 900');run('rb',900,p=>at(mo,p));await new Promise(r=>setTimeout(r,1800));
      bnd.style.transition='opacity 350ms cubic-bezier(.3,0,.8,.15)';bnd.style.opacity='0';setTimeout(()=>{t.style.display='none';if(v)v.still=true;},1200);lab('rb','350ms 사라짐');},
    'lk:play':async()=>{const f=fx('lk'),cv=f.querySelector('.lqm6 canvas.lqo'),ln=f.querySelector('.vf-m-ln');ln.classList.remove('on');
      if(rmOn('lk')){at(cv,1);ln.classList.add('on');fade('lk');lab('lk','동작 줄이기 — 끝 그림 150');return;}
      lab('lk','잇기 900ms');await run('lk',900,p=>{at(cv,p);if(p>=.7)ln.classList.add('on');});},
  };
  // 연결선 · 순간 자리
  (()=>{const f=fx('lk');if(!f)return;const a=f.querySelector('.vf-m-nd[data-a=na]'),b=f.querySelector('.vf-m-nd[data-a=nb]'),ln=f.querySelector('.vf-m-ln');
    const x1=a.offsetLeft+a.offsetWidth,y1=a.offsetTop+a.offsetHeight/2,x2=b.offsetLeft,y2=b.offsetTop+b.offsetHeight/2;
    ln.style.left=x1+'px';ln.style.top=y1+'px';ln.style.width=Math.hypot(x2-x1,y2-y1)+'px';ln.style.transform=`rotate(${Math.atan2(y2-y1,x2-x1)}rad)`;
    const m=f.querySelector('.lqm6');m.querySelector('[data-a=na]').setAttribute('style',`left:${a.offsetLeft}px;top:${a.offsetTop}px;width:${a.offsetWidth}px;height:${a.offsetHeight}px`);
    m.querySelector('[data-a=nb]').setAttribute('style',`left:${b.offsetLeft}px;top:${b.offsetTop}px;width:${b.offsetWidth}px;height:${b.offsetHeight}px`);ln.classList.add('on');})();
  (()=>{const f=fx('sv');if(!f)return;const s=f.querySelector('.vf-m-sv'),i=f.querySelector('.vf-m-svl'),r0=f.getBoundingClientRect(),r=s.getBoundingClientRect();
    i.style.cssText=`left:${r.left-r0.left}px;top:${r.bottom-r0.top-1}px;width:${r.width}px;height:2px`;})();
  document.addEventListener('click',e=>{
    const r=e.target.closest('[data-vfmx-rm]');if(r){const on=r.getAttribute('aria-pressed')!=='true';r.setAttribute('aria-pressed',on);r.closest('figure').classList.toggle('vf-m-rmon',on);return;}
    const b=e.target.closest('[data-vfmx-act]');if(!b)return;const k=b.dataset.vfmxAct;if(ACT[k]){e.preventDefault();ACT[k]();}});
  // 처음 그림: 전환은 0(앞 화면), 저장 · 연결은 끝 그림, 리본은 멈춤
  const first=()=>{['mt','sl'].forEach(k=>{const cv=tr(k,'.lqt');if(cv)at(cv,0);});const w=tr('tr','[data-tr=wave]'),s=tr('tr','[data-tr=sweep]');if(w)at(w,0);if(s)at(s,0);
    const sv=fx('sv')?.querySelector('.lqm6 canvas.lqo');if(sv)at(sv,1);const lk=fx('lk')?.querySelector('.lqm6 canvas.lqo');if(lk)at(lk,1);
    const rv=viewOf(fx('rb')?.querySelector('.st6 canvas'));if(rv)rv.still=true;};
  let n=0;const wait=()=>{if(L()||n++>120){first();setTimeout(first,400);return;}requestAnimationFrame(wait);};wait();
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();</script>"""


def script():
    return JS.replace("__NAV__", NAV).replace("__MARKL__", json.dumps(MARKL))


# ═════════════════════════ 구역 ═════════════════════════
SECTIONS = [
    {"id": "vf-splash", "nav": "스플래시", "title": "스플래시 — 어둠에서 사무소 무대가 다가오며 밝아짐",
     "lede": "깊이 있는 판의 첫 장면: 어둠(#0D0E14) 속에서 실제 사무소 무대가 1.06배에서 제 크기로 다가오며 밝아지고(흐림 없음), 제목 자리에 위 · 아래 괘선과 「CIVILIGHT」가 찍혔다가 "
             "그 자리에 프로젝트 제목이 들어선다. 무대는 처음부터 같은 무대라 교차 페이드가 없다. 합 1600ms(지금 앱 1600 + 350보다 짧음) · 강제 재생 · 동작 줄이기면 장면 없음은 앱 규칙 그대로. "
             "게임 근거: 괘선 사이 알림(토스트 · 「Connecting」 · 관찰 근접 안내 · 사고 공간 프롬프트 — 4곳, 4판 근거 표 2절) + 타이틀 화면의 넓은 자간 세리프(1.13).",
     "items": [splash_live(), splash_light(), splash_rm(), splash_film()],
     "notes": SPLASH_NOTES},
    {"id": "vf-motion", "nav": "모션", "title": "모션 — 높이 토큰과 높이가 바뀌는 데모 아홉 대",
     "lede": "변형 F의 움직임 성격은 「높이」 하나다. 나타나는 판은 뒤에서 앞으로 떠오르며 그림자가 자라고(h1 → h2), 닫히는 판은 가라앉고, 누르면 한 단계 내려앉고, 끌면 한 단계 떠오른다. "
             "길이 · 곡선은 앱 CvMotion 사다리 안에서 고르고(100 · 200 · 160만 사다리 밖 — 표에 표시), 화면 이동 · 덮개는 앱 값 그대로다. "
             "각 데모 아래 「다시」 · 「동작 줄이기」(그림자 바뀜 없이 투명도만) · 시간 끌기, 캡션 끝에 Compose 한 줄. 동그라미 = 손가락 자리(시안 표시).",
     "pre": '<h3 style="margin-top:4px">높이 세 단계 — 브리프 3 F 값 · 앱 지금 높이와 대조</h3>' + height_table()
            + '<h3 style="margin-top:18px">모션 토큰 — 브리프 3 F 값 ↔ 앱 CvMotion</h3>' + token_table(),
     "items": [d0_ladder(), d1_sheet(), d1_sheet(light=True), d3_dialog(), d4_press(), d5_archive(), d6_toast_light(), d7_drag(), d8_push()],
     "notes": '<p class="note v4-ref"><b>앱 흐름에서 바꾸지 않은 것</b> · 보관은 ⋮ 메뉴 → 알림 「되돌리기」(밀어서 지우기 없음), 끌어 옮기기는 사무소 정리의 손잡이 길게 누르기, '
              '위험 단추 자리 · 글, 원고 「새 장」은 시트 없이 바로 새 장(Manuscript.kt 94–101 — 그래서 시트 데모는 서재 「새 프로젝트」). '
              '길이를 바꾼 곳은 시트 · 확인 창 · 메뉴(앱은 M3 기본)이고, 새로 더한 움직임(눌림 내려앉음 · 화면 가장자리 그림자 · 괘선 · 붓질 띠)은 「(새 효과)」로 적었다. '
              '앱의 「흐림 · 서리유리」 덮개 설정(Overlays.kt 192)은 그대로 두되, 이 변형 시안은 「어둡게만」으로 그렸다(브리프 F — 유리 흐림 금지).</p>'
              '<p class="note v4-ref"><b>동작 줄이기</b> · 데모의 「동작 줄이기」는 따로 짠 시간표다: 나타나고 사라지는 판은 제자리에서 투명도 150만, 그림자는 끝 높이 그대로(바뀌지 않음), '
              '눌림은 상태 층(투명도)만, 끄는 줄은 1.5dp 테만 바로 켜고 끔(손 따라감은 그대로), 화면 이동은 즉시(앱 <code>fadeIn(tween(0))</code>). '
              '시스템 「애니메이션 삭제」가 켜져 있으면 처음부터 이 시간표로 돈다.</p>'},
    {"id": "vf-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과를 남흑 위에서, 높이 자리와 함께",
     "lede": "지금 앱 효과의 WebGL 원본(앱 AGSL이 옮겨 온 것)을 그대로 띄우고, 무대 바탕만 남흑 #1B1C2A로 바꿔 렌더링했다. 사용자가 정한 색(밀랍 진홍 · 금 리본 · 프로젝트 빛 색)은 손대지 않았다. "
             "켜지는 자리 · 길이 · 순서는 앱 코드 그대로이고 새 효과는 없다. 효과마다 「높이」 줄에 그 효과가 놓이는 층을 적었다 — 효과에는 그림자를 더하지 않는다. "
             "무대 · 액자는 누르면 반응하고, 나머지는 아래 단추로 재생 · 「동작 줄이기」로 앱의 대체를 본다.",
     "items": [v1_hourglass(), v2_frame(), v3_melt(), v4_trans(), v5_save(), v6_seal(), v7_ribbon(), v8_link()],
     "notes": '<h3 style="margin-top:20px">켜지는 곳 · 길이 · 성능(폴드8 120Hz 기준) — 높이 그림자 비용 포함</h3>' + perf_table()
              + '<p class="note v4-ref"><b>잰 값과 짐작</b> · 폴드8에서 잰 값은 커버 화면 홈 무대 하나뿐이다(StageLadder.kt 21 주석). 나머지는 모두 「미측정」 — 이 페이지의 브라우저 속도는 기기 값이 아니다. '
                '120Hz 프레임 예산은 8.3ms라, 늘 도는 무대는 평소 60 상한 + 자동 해상도 사다리, 전환 · 순간은 짧게 한 번(앱 지금 규칙), 높이 그림자는 h1 한 겹 · h2만 두 겹.</p>'
                '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · 앱 무대 바탕은 어느 테마에서나 먹(StageInk)이다. 변형 F는 남흑으로 칠했다 — 「바탕 남흑」 결정과 함께 정할 일. '
                '효과의 은 · 유리 · 반사는 바탕을 비추므로 남흑에서는 살짝 푸르게 읽힌다(광택을 더한 것은 아님).</p>'
              + script()},
]
