"""4판 변형 G 「가장 가벼운 손길」 — 움직임 모듈(접두사 vg-m-): 스플래시 · 모션 · 효과(VFX · 렌더링).

움직임 성격(변형 G): 「앱 그대로」. 길이 · 곡선 · 순서는 지금 앱(CvMotion · M3 기본 · 앱 효과)에서 하나도 바꾸지 않고,
새 움직임은 괘선 알림의 괘선이 가운데에서 양쪽으로 그어지는 것(300 표준) 하나뿐이다. 스플래시는 앱 액체 은 그대로 + 끝 350ms에 괘선 한 줄.
겉에 얹는 것은 셋(2단 머리 · 주 단추 육각 알약 · 괘선 알림) — 데모 화면은 그 셋만 얹은 앱 모양으로 그린다.

변형 값(브리프 4 「먼저 정해 두는 값」 + 「G」): 바탕 #111111 · 판 #1a1a1a / #F9F9F9 · #FFFFFF, 글 #eeeeee · #b4b4b4 · #9a9aa3 / #202020 · #646464 · #6b6b6b,
장식선 #606060 / #bbbbbb, 누르는 칸 테 #8c8c8c / #7a7a7a, 덮개 검정 .32(흐림 없이), 체크 · 보내기 · 알림 동작 글자 = 앱 보라, 금 = 즐겨찾기 별만.
(vg_parts가 아직 없어도 미리보기가 되도록 이 값은 이 모듈 안 .pf.vg-m 범위에 둔다.)

앱 코드에서 직접 연 줄(읽기 전용, 앱 저장소):
- 모션 토큰: core/designsystem Components.kt 79–88 CvMotion(Standard (.2,0,0,1) · EmphasizedDecelerate (.05,.7,.1,1) · EmphasizedAccelerate (.3,0,.8,.15) · 150 · 300 · 450 · Moment 900)
- 화면 이동: app Root.kt 404–419(앞으로 = 폭 1/8에서 밀려 들어옴 300 강조 감속 + 나타남 300 · 나가는 화면 사라짐 150 / 뒤로 = 들어옴 나타남 300 · 나가는 화면 1/8 + 사라짐 200 강조 가속 / 동작 줄이기 · 액체 전환 = tween(0))
- 덮개: core/effects Backdrop.kt 59–65 BackdropMotion(열기 200 · 닫기 150 · .32 + 흐림 16dp / 흐림 못 하면 .40)
- 시트 · 확인 창 · 메뉴: core/ui Overlays.kt 152–229(CvAlertDialog · CvModalBottomSheet · CvDropdownMenu = M3 그대로, 길이 지정 없음 · 메뉴 shadowElevation = MenuDefaults.ShadowElevation)
- 알림: feature/home Common.kt 56–66 CvSnackbarHost(surfaceContainer · 동작 글자 accent · 모서리 14dp), Library.kt 189–194(「…」을 보관했어요 + 되돌리기, Long),
  scenario Manuscript.kt 131(장 보관 + 되돌리기, Long), wiki PageDetailScreen.kt 300–310(사건 문서 보관 + 되돌리기, Short)
- 목록 행: Manuscript.kt 164–250(장 행 64dp · 제목 titleMedium · 「블록 N · 마지막 줄」 · ⋮ 제목 수정 · 위로 옮기기 · 아래로 옮기기 · 보관 · 메뉴 면 surface · 행 사이 Hairline),
  feature 어디에도 animateItem 없음 → 보관한 행은 움직임 없이 바로 빠지고 되돌리면 바로 돌아온다(앱 그대로)
- 새 프로젝트 시트: Library.kt 485–530(제목 · 예: 유리등 항로 · 한 줄 소개 (나중에 써도 돼요) · 취소 OutlinedButton | 만들기 Button 48dp · 시트를 연 뒤 120ms에 첫 칸 포커스 · accentTextFieldColors 없음 = M3 기본 primary),
  주 단추 LibraryShelf.kt 413–427 InkFab(primary 채움 · 18dp), 그 밖의 떠 있는 단추 Components.kt 158–175 CvFab(surface · 16dp · 머리카락 테), 서재 머리 LibraryShelf.kt 102–113(서재 · 진행 중 N · 보관 M)
- 확인 창: feature/home Common.kt 70–98 ConfirmDialog(취소 TextButton · 확인 TextButton error 색), Archive.kt 159–166(「…」을 영구 삭제할까요? · 이 장과 안의 블록이 모두 삭제돼요. 되돌릴 수 없어요.) · 183–211(보관 행 = 첫 글자 표 · 제목 · 보조 · 되돌리기 · 영구 삭제 아이콘)
- 시작 장면: app Root.kt 250–268(탐정 테마 && fx.live면 SilverSplash, 아니면 먹 한 방울 · 둘 다 강제 재생 · 첫 화면은 교차 페이드 때부터 그림) · 446–468(SilverSplash = background 위 SplashMoment 1600 → onFade → 투명도 1→0 350 선형),
  core/effects liquid/Moments.kt 54–66(SPLASH 1600 · SPLASH_CROSSFADE 350 · REDUCED_FADE 150), app MainActivity.kt 41 · 54(installSplashScreen · 처음 열 때만),
  res values/themes.xml 5–12 · values-night/themes.xml 4–6(시스템 스플래시 = splash_bg #F9F9F9 / #111111 + 투명 아이콘)
- 효과: liquid/Transitions.kt 36–47 · 91(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570 · 동작 줄이기 150), app LiquidNav.kt 61–79(고르는 규칙),
  melt/HomeMelt.kt 166 · 193(열기 1800 · 돌아오기 1500 · 품질 낮음 960/700), seal/WaxSeal.kt 57 · 72–73 · 104(잠금 1500 · 풀기 1100 · 동작 줄이기 끝 그림),
  ribbon/GoldRibbonStage.kt 33 · 69(감기 1800 강조 감속), wiki Solved.kt 32–59(띠 220dp · 머무름 1800 · 사라짐 350 강조 가속), card/DevelopFrameStage.kt 60 · 187–189(누름 320 · 3.5%),
  stage/StageLadder.kt 18–30(폴드8 커버 실측 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19), core/ui Fx.kt 87(live = 큰 연출 && !동작 줄이기),
  켜지는 곳: scenario Editor.kt 593–596(저장), home LibraryLists.kt 228–234 · 270(봉인 176dp), wiki PageDetailScreen.kt 304 · 525(사건 해결 띠), mindmap NodesScreen.kt 194 · 307 · 498(연결 900 — LINK)

앱 효과(WebGL 원본 = 앱 AGSL의 원본)는 dm.py 묶음을 불러 이 모듈 보기에만 진행값(freeze)을 넘긴다. data-lq2 단추 · playTr를 쓰지 않고,
순간 효과는 data-grp="vg-m"로 떼고, 전환 보기의 freeze는 이 모듈만 바꿀 수 있게 고정한다(ve_motion 방식). 바탕은 앱 먹 그대로라 다시 칠하지 않는다.
"""
import json

from base import ic, phone, IC
from v4_kit import top, pill, art
import dm

PREFIX = "vg-m-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUE0 = _H._hue_of("#8FB2F2")
    MARKL = dict(_m["gl"].TOK)["markL"]

IC.setdefault("vg_m_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("vg_m_dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("vg_m_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vg_m_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vg_m_del", '<path d="M5 7h14M10 4h4M7 7l1 13h8l1-13"/><path d="M10 11l4 5M14 11l-4 5"/>')
IC.setdefault("vg_m_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')

# ───────────────────────── CSS ─────────────────────────
CSS = r"""
/* ═════ 변형 G · 움직임(vg-m-) — 앱 lilac-raven 그대로 + 셋만 ═════ */
.vg-m,.vg-m-filmf{--vg-std:cubic-bezier(.2,0,0,1);--vg-dec:cubic-bezier(.05,.7,.1,1);--vg-acc:cubic-bezier(.3,0,.8,.15);--vg-fos:cubic-bezier(.4,0,.2,1)}
.vg-m .scr{overflow:hidden}
.pf.vg-m .sbar{z-index:12}
.pf.v4.vg-m .ph.lt{background:#F9F9F9!important}
.pf.vg-m .v4-v.vg-m-v{position:absolute;inset:0;
  --vg-bg:#111111;--vg-sf:#1a1a1a;--vg-sc:#222222;--vg-t1:#eeeeee;--vg-t2:#b4b4b4;--vg-t3:#9a9aa3;--vg-hl:#3a3a3a;--vg-bd:#8c8c8c;--vg-meta:#ADB0B7;--vg-sub:#BDB6CF;
  --vg-ac:#C4B8F4;--vg-pr:#eeeeee;--vg-onpr:#111111;--vg-err:#F2B8B5;--vg-gold:#C2AE98;--vg-st:rgba(238,238,238,.10);--vg-stp:rgba(17,17,17,.10);--vg-ru:rgba(238,238,238,.36);
  --vg-sh1:0 1px 2px rgba(0,0,0,.5);--vg-sh3:0 2px 6px rgba(0,0,0,.5),0 1px 2px rgba(0,0,0,.4);--vg-fabs:drop-shadow(0 3px 4px rgba(0,0,0,.45));
  --v4-t1:var(--vg-t1);--v4-t2:var(--vg-t2);--v4-t3:var(--vg-t3);--v4-ln:var(--vg-hl);--v4-ln2:var(--vg-bd);--v4-solid:var(--vg-sf);--v4-pn:var(--vg-sf);--v4-gold:var(--vg-gold);--v4-danger:var(--vg-err)}
.pf.vg-m .ph.lt .v4-v.vg-m-v,.pf.vg-m .vg-m-film.lt .v4-v.vg-m-v{--vg-bg:#F9F9F9;--vg-sf:#FFFFFF;--vg-sc:#f0f0f0;--vg-t1:#202020;--vg-t2:#646464;--vg-t3:#6b6b6b;--vg-hl:#d9d9d9;--vg-bd:#7a7a7a;--vg-meta:#6F727A;--vg-sub:#6E6491;
  --vg-ac:#4B3AA6;--vg-pr:#202020;--vg-onpr:#fcfcfc;--vg-err:#B3261E;--vg-gold:#76685A;--vg-st:rgba(32,32,32,.10);--vg-stp:rgba(252,252,252,.10);--vg-ru:rgba(32,32,32,.32);
  --vg-sh1:0 1px 2px rgba(0,0,0,.12);--vg-sh3:0 2px 6px rgba(0,0,0,.14),0 1px 2px rgba(0,0,0,.08);--vg-fabs:drop-shadow(0 3px 4px rgba(0,0,0,.18))}
/* 육각 알약(G가 얹는 것 ②) — 주 단추만, 앱 primary 채움 */
.pf.vg-m .v4-v .v4-pill.pr{--b:var(--vg-pr);--f:var(--vg-pr);--t:var(--vg-onpr);--d:rgba(17,17,17,.38)}
.pf.vg-m .ph.lt .v4-v .v4-pill.pr{--d:rgba(252,252,252,.5)}
.pf.vg-m .v4-v .v4-pill.dg{--b:var(--vg-bd);--f:var(--vg-sf);--t:var(--vg-err);--d:var(--vg-bd)}
.vg-m-v .v4-pill>span>.sl{position:absolute;inset:0;background:var(--vg-st);opacity:0;pointer-events:none}
.vg-m-v .v4-pill.pr>span>.sl{background:var(--vg-stp)}
.vg-m-v .v4-pill>span>.rp{position:absolute;left:50%;top:50%;width:180px;height:180px;margin:-90px 0 0 -90px;border-radius:50%;background:var(--vg-stp);opacity:0;transform:scale(0);pointer-events:none}
/* 위 막대 — 앱 topBar = surface. 2단 머리(G가 얹는 것 ①)는 키트 top() 그대로 */
.vg-m-tb{position:absolute;left:0;right:0;top:0;height:74px;background:var(--vg-sf);z-index:2}
.vg-m-sc{position:absolute;left:0;right:0;top:74px;bottom:0}
/* 목록 행 — 앱 장 행(64dp · 머리카락 선) */
.vg-m-r{position:relative;display:flex;align-items:center;gap:10px;min-height:51px;padding:6px 3px 6px 13px;box-sizing:border-box;color:var(--vg-t1);overflow:hidden}
.vg-m-r::after{content:"";position:absolute;left:13px;right:13px;bottom:0;height:1px;background:var(--vg-hl)}
.vg-m-r>.sl{position:absolute;inset:0;background:var(--vg-st);opacity:0;pointer-events:none}
.vg-m-r .tx{flex:1;min-width:0}
.vg-m-r .tx b{display:block;font:500 12.5px/1.4 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-m-r .tx i{display:block;font-style:normal;font-size:11px;line-height:1.45;color:var(--vg-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-m-r .mo{position:relative;width:38px;height:38px;display:grid;place-items:center;color:var(--vg-t2);flex:none;border-radius:50%;overflow:hidden}
.vg-m-r .mo>.sl{position:absolute;inset:0;background:var(--vg-st);opacity:0}
.vg-m-r .tb{position:relative;height:38px;padding:0 8px;display:grid;place-items:center;font-size:11px;font-weight:500;color:var(--vg-pr);flex:none}
.vg-m-r .mono{width:26px;height:32px;border-radius:2px;background:var(--vg-sc);border:1px solid var(--vg-hl);display:grid;place-items:center;font:400 12px var(--fsr);color:var(--vg-t2);flex:none;box-sizing:border-box}
.vg-m-r .mono.pg{width:32px;border-radius:8px}.vg-m-r .mono.ps{width:32px;border-radius:50%}
.vg-m-lbl{font-size:10px;color:var(--vg-t2);padding:10px 13px 2px;font-weight:500}
/* 떠 있는 단추 = 육각 알약(56dp → 44px). 그림자는 감싼 칸의 drop-shadow로 */
.vg-m-fab{position:absolute;right:13px;bottom:16px;z-index:4;filter:var(--vg-fabs)}
.vg-m-fab .v4-pill>span{height:42px;padding:0 22px}
.vg-m-fab.io .v4-pill>span{padding:0 26px}
/* 시안 도구(앱 화면 아님): 조작 줄 · 손가락 자리 */
.vg-m-ctl{display:flex;align-items:center;gap:6px;flex-wrap:wrap;width:300px;font-size:12px;margin-top:6px}
.vg-m-ctl button{font:inherit;font-size:12px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:3px 11px;cursor:pointer}
.vg-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.vg-m-ctl input[type=range]{flex:1;min-width:90px;accent-color:var(--ink2)}
.vg-m-ctl output{font:11px ui-monospace,Menlo,monospace;color:var(--ink2);min-width:54px;text-align:right}
.vg-m-cp{margin:5px 0 0;font-size:11.5px;line-height:1.5;color:var(--ink2)}
.vg-m-cp code{font-size:11px;white-space:normal}
.pf figcaption .vg-m-tag,.vg-m-tag{display:inline-block;width:auto;font-size:10.5px;line-height:1;padding:3px 6px;border:1px solid var(--ln);border-radius:9px;color:var(--ink2);margin-right:4px;vertical-align:1px}
.vg-m-tap{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:1.5px solid rgba(238,238,238,.7);background:rgba(238,238,238,.14);z-index:20;opacity:0;pointer-events:none}
.ph.lt .vg-m-tap{border-color:rgba(32,32,32,.55);background:rgba(32,32,32,.1)}
@keyframes vg-m-tapk{0%{opacity:0;transform:scale(.6)}25%{opacity:1;transform:scale(1)}75%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(1.15)}}

/* 공통 키프레임 */
@keyframes vg-m-fi{from{opacity:0}to{opacity:1}}
@keyframes vg-m-fo{from{opacity:1}to{opacity:0}}
@keyframes vg-m-sheetin{from{transform:translateY(100%)}to{transform:none}}
@keyframes vg-m-sheetout{from{transform:none}to{transform:translateY(100%)}}
@keyframes vg-m-popin{from{opacity:0;transform:scale(.8)}to{opacity:1;transform:none}}
@keyframes vg-m-dlgin{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:none}}
@keyframes vg-m-rulek{from{clip-path:inset(-4px calc(50% - 4px))}to{clip-path:inset(-4px 0)}}
@keyframes vg-m-rip{from{transform:scale(0)}to{transform:scale(1)}}
@keyframes vg-m-col{from{height:51px;min-height:51px;padding-top:6px;padding-bottom:6px}to{height:0;min-height:0;padding-top:0;padding-bottom:0}}
@keyframes vg-m-exp{from{height:0;min-height:0;padding-top:0;padding-bottom:0}to{height:51px;min-height:51px;padding-top:6px;padding-bottom:6px}}
@keyframes vg-m-wcol{from{width:84px;margin-right:0}to{width:0;margin-right:-10px}}
@keyframes vg-m-fabup{from{transform:none}to{transform:translateY(-52px)}}
@keyframes vg-m-fabdn{from{transform:translateY(-52px)}to{transform:none}}
@keyframes vg-m-push{from{transform:translateX(12.5%)}to{transform:none}}
@keyframes vg-m-popout{from{transform:none}to{transform:translateX(12.5%)}}
@keyframes vg-m-bw{from{border-width:1px;padding:0 11px}to{border-width:2px;padding:0 10px}}
@keyframes vg-m-bc{from{border-color:var(--vg-bd)}to{border-color:var(--vg-pr)}}
@keyframes vg-m-lbup{from{top:13px;font-size:11.5px;color:var(--vg-t2)}to{top:-7px;font-size:9px;color:var(--vg-pr)}}

/* ───── 1. 스플래시 ───── */
.vg-m-spl{position:absolute;inset:0;z-index:10;background:var(--vg-bg);pointer-events:none}
.vg-m-spl .lqm6{position:absolute;inset:0}
.vg-m-spl canvas.lqo{position:absolute;inset:0;width:100%;height:100%}
.vg-m-sru{position:absolute;left:50%;top:356px;width:188px;height:9px;margin-left:-94px;clip-path:inset(-4px 50%)}
.vg-m-sru::before{content:"";position:absolute;left:0;right:0;top:4px;height:1px;background:linear-gradient(90deg,transparent,var(--vg-ru) 16%,var(--vg-ru) 84%,transparent)}
.vg-m-sp .sbar,.vg-m-spw .sbar{z-index:12}
.vg-m-home{position:absolute;inset:0;background:#111111;visibility:hidden}
.vg-m-home.on{visibility:visible}
.vg-m-home .tp,.vg-m-hui .tp{position:absolute;left:6px;right:6px;top:28px;height:40px;display:flex;justify-content:space-between;color:#eeeeee}
.vg-m-home .tp span,.vg-m-hui .tp span{width:38px;height:38px;display:grid;place-items:center}
.vg-m-home .fr{position:absolute;left:50%;top:150px;width:136px;height:182px;margin-left:-68px;padding:8px;box-sizing:border-box;border:1px solid rgba(238,238,238,.26);background:rgba(238,238,238,.04);box-shadow:0 22px 40px rgba(0,0,0,.5)}
.vg-m-home .fr svg{display:block;width:100%;height:100%}
.vg-m-hui{position:absolute;inset:0;z-index:4;pointer-events:none}
.vg-m-bt{position:absolute;left:0;right:0;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:9px;text-align:center;padding:0 24px}
.vg-m-bt b{font:400 17px/1.3 var(--fsr);color:#eeeeee}
.vg-m-bt p{margin:0;font-size:11px;line-height:1.5;color:#b4b4b4}
.vg-m-bt>i{font-style:normal;font-size:9.5px;color:#9a9aa3}
.vg-m-bt .nv{display:flex;align-items:center;gap:6px;pointer-events:auto}
.vg-m-bt .nv>span{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.vg-m-bt .dt{display:flex;gap:7px;align-items:center}
.vg-m-bt .dt i{width:5px;height:5px;border-radius:50%;background:rgba(238,238,238,.3)}
.vg-m-bt .dt i.on{background:#eeeeee}
.vg-m-bt .dt em{font-style:normal;font-size:11px;line-height:1;color:#9a9aa3;margin-left:2px}
/* 사무소 무대는 밝은 테마에서도 먹(앱 StageInk) — 무대 위 단추는 어둡게 값 */
.pf.vg-m .ph.lt .vg-m-home .v4-pill.pr,.pf.vg-m .ph.lt .vg-m-hui .v4-pill.pr{--b:#eeeeee;--f:#eeeeee;--t:#111111;--d:rgba(17,17,17,.38)}
/* 멈춘 그림 띠 */
.vg-m-filmf{width:auto}.vg-m-filmf figcaption{width:auto;max-width:900px}
.vg-m-film{display:flex;gap:10px;padding:14px;justify-content:center;background:#0c0c0c;border-radius:14px;width:max-content;max-width:100%;overflow-x:auto}
.vg-m-film.lt{background:#e9e9e9}
.vg-m-film .fm{margin:0;display:flex;flex-direction:column;gap:5px;align-items:center}
.vg-m-film .bx{position:relative;width:100px;height:207px;overflow:hidden;border-radius:10px;outline:1px solid rgba(128,128,128,.25)}
.vg-m-film .bx>.in{position:absolute;left:0;top:0;width:300px;height:620px;transform:scale(.3333);transform-origin:0 0;overflow:hidden}
.vg-m-film .fc{font:11px/1.35 ui-monospace,Menlo,monospace;color:#b4b4b4;text-align:center;max-width:100px}
.vg-m-film.lt .fc{color:#555}
.vg-m-film .fc b{display:block;font:400 10.5px/1.35 var(--fs);color:#eeeeee}
.vg-m-film.lt .fc b{color:#202020}

/* ───── 2. 모션 데모 — 앱 모양 부품 ───── */
/* 서재 */
.vg-m-lib{position:absolute;inset:0}
.vg-m-lib .tp{position:absolute;left:4px;right:4px;top:26px;height:40px;display:flex;align-items:center;color:var(--vg-t1)}
.vg-m-lib .tp span{width:38px;height:38px;display:grid;place-items:center}.vg-m-lib .tp .g{flex:1}
.vg-m-lib .hd{position:absolute;left:13px;right:13px;top:72px}
.vg-m-lib .hd b{display:block;font:700 24px/1.2 var(--fsr);color:var(--vg-t1)}
.vg-m-lib .hd small{display:grid;font-size:9.5px;color:var(--vg-meta);margin-top:3px}
.vg-m-lib .hd small>span{grid-area:1/1}
.vg-m-cont{position:absolute;left:13px;right:13px;top:132px;display:flex;gap:10px;padding:10px;background:var(--vg-sf);border:1px solid var(--vg-hl);border-radius:13px;box-shadow:var(--vg-sh1);box-sizing:border-box}
.vg-m-cont .cv{width:48px;height:64px;flex:none;line-height:0;overflow:hidden;border-radius:2px}
.vg-m-cont .cv svg{width:100%;height:100%}
.vg-m-cont small{display:block;font-size:9.5px;font-weight:700;color:var(--vg-sub)}
.vg-m-cont b{display:block;font:400 13px/1.35 var(--fsr);color:var(--vg-t1);margin-top:2px}
.vg-m-cont i{display:block;font-style:normal;font-size:10px;color:var(--vg-t2);margin-top:2px}
.vg-m-shh{position:absolute;left:13px;right:13px;top:228px;font:500 11.5px var(--fs);color:var(--vg-t1)}
.vg-m-shelf{position:absolute;left:13px;right:0;top:252px;display:flex;gap:10px;overflow:hidden}
.vg-m-bk{position:relative;width:84px;flex:none;display:flex;flex-direction:column;gap:5px;overflow:hidden}
.vg-m-bk .cv{display:block;height:112px;line-height:0;overflow:hidden;border-radius:2px;box-shadow:var(--vg-sh1)}
.vg-m-bk .cv svg{width:100%;height:100%}
.vg-m-bk .tl{display:flex;gap:2px;align-items:flex-start}
.vg-m-bk .tl b{flex:1;min-width:0;font:400 11px/1.35 var(--fsr);color:var(--vg-t1);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vg-m-bk .tl .st{color:var(--vg-gold);line-height:0;padding-top:2px}
.vg-m-bk>i{font-style:normal;font-size:9.5px;color:var(--vg-t2)}
.vg-m-sw>.n{opacity:0}
/* 덮개 — 키트 .v4-dim 그대로(.32), 처음엔 안 보임 */
.vg-m .v4-dim{opacity:0}
/* 시트(M3 · 위 모서리 28dp) */
.vg-m-sh{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--vg-sf);border-radius:22px 22px 0 0;padding:0 16px 16px;transform:translateY(100%);box-sizing:border-box}
.vg-m-sh .hdl{display:block;width:25px;height:3px;border-radius:2px;background:var(--vg-t2);opacity:.4;margin:9px auto 14px}
.vg-m-sh h4{margin:0 0 12px;font:400 17px/1.3 var(--fsr);color:var(--vg-t1)}
.vg-m-in{position:relative;display:flex;align-items:center;height:44px;border:1px solid var(--vg-bd);border-radius:3px;padding:0 11px;box-sizing:border-box;font-size:11.5px;color:var(--vg-t1)}
.vg-m-in+.vg-m-in{margin-top:12px}
.vg-m-in .lb{position:absolute;left:8px;top:13px;padding:0 3px;font-size:11.5px;line-height:14px;color:var(--vg-t2);background:var(--vg-sf);white-space:nowrap}
.vg-m-in .ph0{color:var(--vg-t3);opacity:0}
.vg-m-in .cur{display:inline-block;width:1px;height:14px;background:var(--vg-pr);margin-right:1px;vertical-align:-3px;opacity:0}
.vg-m-acts{display:flex;gap:8px;margin-top:14px}
.vg-m-acts>*{flex:1}
.vg-m-ob{position:relative;height:38px;border-radius:19px;border:1px solid var(--vg-bd);display:grid;place-items:center;font-size:11.5px;font-weight:500;color:var(--vg-pr);overflow:hidden}
.vg-m-ob>.sl,.vg-m-txb>.sl{position:absolute;inset:0;background:var(--vg-st);opacity:0}
.vg-m-acts .v4-pill{display:block}.vg-m-acts .v4-pill>span{width:100%;box-sizing:border-box}
/* 확인 창(M3 · 28dp) */
.vg-m-dl{position:absolute;left:24px;right:24px;top:50%;margin-top:-92px;z-index:5;background:var(--vg-sf);border-radius:22px;padding:19px 16px 12px 19px;opacity:0;box-sizing:border-box}
.vg-m-dl h4{margin:0;font:400 16px/1.4 var(--fsr);color:var(--vg-t1)}
.vg-m-dl p{margin:12px 0 0;font-size:11px;line-height:1.6;color:var(--vg-t2)}
.vg-m-dl .ac{display:flex;justify-content:flex-end;align-items:center;gap:6px;margin-top:18px}
.vg-m-txb{position:relative;height:38px;padding:0 11px;display:grid;place-items:center;font-size:11.5px;font-weight:500;color:var(--vg-pr);border-radius:19px;overflow:hidden}
/* 메뉴(M3 · 4dp · 그림자 3dp · 면 surface) */
.vg-m-mn{position:absolute;right:12px;width:158px;padding:6px 0;z-index:7;background:var(--vg-sf);border-radius:3px;box-shadow:var(--vg-sh3);opacity:0;transform-origin:100% 0;box-sizing:border-box}
.vg-m-mn .it{position:relative;display:flex;align-items:center;gap:10px;height:38px;padding:0 13px;font-size:11.5px;color:var(--vg-t1)}
.vg-m-mn .it .ico{color:var(--vg-t2);line-height:0}
.vg-m-mn .it.off{opacity:.38}
.vg-m-mn .it>.sl{position:absolute;inset:0;background:var(--vg-st);opacity:0}
/* 괘선 알림(G가 얹는 것 ③) — 앱 스낵바 자리 · 면 surfaceContainer · 동작 글자 보라, 모양만 위아래 1px 괘선 */
.vg-m-t{position:absolute;left:10px;right:10px;bottom:12px;z-index:6;display:flex;align-items:center;gap:4px;min-height:42px;padding:2px 4px 2px 14px;background:var(--vg-sc);box-sizing:border-box;opacity:0;box-shadow:var(--vg-sh3)}
.vg-m-t .rl{position:absolute;left:0;right:0;height:9px}
.vg-m-t .rl.t{top:-4px}.vg-m-t .rl.b{bottom:-4px}
.vg-m-t .rl::before{content:"";position:absolute;left:0;right:0;top:4px;height:1px;background:linear-gradient(90deg,transparent,var(--vg-ru) 12%,var(--vg-ru) 88%,transparent)}
.vg-m-t .rl::after{content:"";position:absolute;left:50%;top:2px;width:5px;height:5px;margin-left:-2.5px;background:var(--vg-t2);transform:rotate(45deg)}
.vg-m-t>b{flex:1;min-width:0;font:400 11px/1.4 var(--fs);color:var(--vg-t1)}
.vg-m-t .ua{position:relative;height:38px;padding:0 10px;display:grid;place-items:center;font-size:11.5px;font-weight:500;color:var(--vg-ac);border-radius:19px;overflow:hidden}
.vg-m-t .ua>.sl{position:absolute;inset:0;background:var(--vg-st);opacity:0}
.vg-m-t.static{position:relative;left:auto;right:auto;bottom:auto;opacity:1}
/* 위키 · 문서 */
.vg-m-pa,.vg-m-pb{position:absolute;inset:0;background:var(--vg-bg)}
.vg-m-pb{opacity:0;z-index:5}
.vg-m-doc{padding:14px 16px 0}
.vg-m-doc .hd{display:flex;gap:10px;align-items:center}
.vg-m-doc .hd .mono{width:40px;height:40px;border-radius:50%;background:var(--vg-sc);border:1px solid var(--vg-hl);display:grid;place-items:center;font:400 16px var(--fsr);color:var(--vg-t2);flex:none}
.vg-m-doc .hd b{display:block;font:400 17px/1.3 var(--fsr);color:var(--vg-t1)}
.vg-m-doc .hd i{display:block;font-style:normal;font-size:10px;color:var(--vg-t2)}
.vg-m-doc p{margin:12px 0 0;font-size:11px;line-height:1.7;color:var(--vg-t1)}
.vg-m-tags{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 0}
.vg-m-tags span{font-size:10px;line-height:1;padding:6px 9px;border:1px solid var(--vg-hl);border-radius:7px;color:var(--vg-t2)}
/* 사양 표 */
.vg-m-spec{margin:6px 0 0;display:grid;grid-template-columns:auto 1fr;gap:2px 8px;font-size:11.5px;line-height:1.5;color:var(--ink2);max-width:300px}
.vg-m-spec dt{font-weight:600;color:var(--ink);white-space:nowrap}
.vg-m-spec dd{margin:0}
.vg-m-cmp{display:flex;flex-direction:column;gap:14px;padding:96px 12px 0}
.vg-m-cmp small{display:block;font-size:9.5px;color:var(--vg-t2);margin:0 0 6px 2px}
.vg-m-old{display:flex;align-items:center;gap:4px;min-height:42px;padding:2px 4px 2px 14px;background:var(--vg-sc);border-radius:11px;box-shadow:var(--vg-sh3)}
.vg-m-old>b{flex:1;font:400 11px/1.4 var(--fs);color:var(--vg-t1)}
.vg-m-old .ua{height:38px;padding:0 10px;display:grid;place-items:center;font-size:11.5px;font-weight:500;color:var(--vg-ac)}

/* ───── 3. 효과 — 앱 그대로(먹 무대) ───── */
.vg-m-fx{position:absolute;inset:0;--bg:#111111;--prim:#eeeeee;--shc:#000000}
.vg-m .lqst.hm6.vg-m-stg{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#111111}
.vg-m .lqst.hm6.vg-m-stg[data-flip="1"] canvas.cardcv{display:block;opacity:1}
.vg-m .lqst.hm6.vg-m-stg .lqfb{position:absolute;inset:0;display:grid;place-items:center}
.vg-m .trL{background:#111111;isolation:isolate}
.vg-m .lqt{position:absolute;inset:0}
.vg-m .hmsw.vg-m-sw2{position:absolute;inset:0;cursor:default;flex:none}
.vg-m .lqt.vg-m-off{visibility:hidden}
.vg-m .vg-m-mo{position:absolute;inset:0;pointer-events:none;z-index:6}
.vg-m .vg-m-mo i{position:absolute;display:block}
.vg-m-hit2{position:absolute;left:40px;right:40px;top:120px;height:330px;z-index:5;cursor:pointer}
.vg-m-ovw{position:absolute;inset:0}
.vg-m-lk{position:absolute;left:0;right:0;top:100px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px}
.vg-m-lk>b{margin-top:14px;font:400 16px/1.35 var(--fsr);color:#eeeeee}
.vg-m-lk p{margin:8px 0 16px;font-size:11px;line-height:1.6;color:#b4b4b4}
.vg-m-seal{position:relative;width:139px;height:139px}
.vg-m-seal canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .25s;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.vg-m-seal canvas.on{opacity:1}
.vg-m-seal .fb{position:absolute;inset:22px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#b8404f,#6d1520 70%);transition:opacity .25s}
.vg-m-seal canvas.on+.fb{opacity:0}
.vg-m-band{position:absolute;left:0;right:0;top:220px;height:174px;z-index:8;pointer-events:none;opacity:0;background:#111111}
.vg-m-band .st6{position:absolute;inset:0}
.vg-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.vg-m-band .st6.lqon canvas{opacity:1}
.vg-m-band .lqm6{position:absolute;inset:0}
.vg-m-band .lqm6 i{position:absolute;top:50%;height:2px;margin-top:-1px;width:6%}
.vg-m-nd{position:absolute;width:124px;box-sizing:border-box;padding:8px 10px;background:#1a1a1a;border:1px solid #3a3a3a;border-radius:13px;font-size:11px;line-height:1.4;z-index:3;color:#eeeeee}
.vg-m-nd small{display:block;font-size:9px;color:#9a9aa3}
.vg-m-nd b{display:block;font:400 12.5px var(--fsr)}
.vg-m-ln{position:absolute;height:1px;background:rgba(238,238,238,.45);transform-origin:0 50%;z-index:2;opacity:0}
.vg-m-ln.on{opacity:1}
.vg-m-sv{position:relative;display:inline-block;font-size:9.5px;color:var(--vg-t2);padding:0 2px 4px;margin-right:2px}
.vg-m-blk{margin:0 0 9px;font:400 11.5px/1.65 var(--fsr);color:var(--vg-t1)}
.vg-m-blk b{display:block;font:600 9.5px var(--fs);color:var(--vg-t2);margin-bottom:1px}
.vg-m-pp{font:400 11px/1.65 var(--fs);color:var(--vg-t1);margin:0 2px 8px}
.vg-m-fade{animation:vg-m-fi 150ms linear both}
table.vg-m-tt th,table.vg-m-tt td:nth-child(-n+3),table.vg-m-tt td:nth-child(5),table.vg-m-tt td:nth-child(6){white-space:nowrap}
.vg-m-fx .vg-m-t{opacity:1}
"""


# ───────────── 데모 시간표 CSS(보통 / 동작 줄이기 두 갈래) ─────────────
def K(keys, sel, full, rm=None):
    """keys = 데모 키 하나 또는 여럿. rm=None이면 두 갈래 같음, ""이면 동작 줄이기 때 움직임 없음."""
    out = ""
    for k in (keys if isinstance(keys, (list, tuple)) else [keys]):
        if rm is None:
            out += f".vg-m-go.vg-m-{k} {sel}{{animation:{full}}}\n"
        else:
            out += f".vg-m-go.vg-m-{k}:not(.vg-m-rmv) {sel}{{animation:{full}}}\n"
            if rm:
                out += f".vg-m-go.vg-m-{k}.vg-m-rmv {sel}{{animation:{rm}}}\n"
    return out


D = "var(--vg-dec)"
A = "var(--vg-acc)"
S = "var(--vg-std)"
F = "var(--vg-fos)"
I1 = "1ms steps(1,start)"   # 즉시


def press(keys, sel, t0, t1):
    """M3 눌림 — 물결(리플)이 곧 눌림 상태 층(.10). 육각 알약은 물결(.rp), 그 밖은 상태 층(.sl) 하나만 — 겹쳐 진해지지 않게.
    동작 줄이기에는 물결 대신 상태 층이 바로 켜짐(색 바뀜만)."""
    if "v4-pill" in sel:
        return (K(keys, f"{sel}>.rp", f"vg-m-fi 1ms linear {t0}ms both,vg-m-rip 300ms {D} {t0}ms both,vg-m-fo 150ms linear {t1}ms forwards", "")
                + K(keys, f"{sel}>.sl", "none", f"vg-m-fi 1ms linear {t0}ms both,vg-m-fo 150ms linear {t1}ms forwards"))
    return K(keys, f"{sel}>.sl", f"vg-m-fi 60ms linear {t0}ms both,vg-m-fo 150ms linear {t1}ms forwards")


TL = (
    # D1 시트 — 서재 「새 프로젝트」 (어둡게)
    press("d1", ".vg-m-fab .v4-pill>span", 0, 250)
    + K("d1", ".v4-dim", f"vg-m-fi 200ms {S} 150ms both,vg-m-fo 150ms {S} 2050ms forwards", f"vg-m-fi {I1} 150ms both,vg-m-fo {I1} 2050ms forwards")
    + K("d1", ".vg-m-sh", f"vg-m-sheetin 300ms {F} 150ms both,vg-m-sheetout 300ms {F} 2000ms forwards", f"vg-m-sheetin {I1} 150ms both,vg-m-sheetout {I1} 2000ms forwards")
    + K("d1", ".vg-m-in.on", f"vg-m-bw 150ms {S} 270ms both,vg-m-bc 150ms {S} 270ms both", f"vg-m-bw {I1} 270ms both,vg-m-bc {I1} 270ms both")
    + K("d1", ".vg-m-in.on .lb", f"vg-m-lbup 150ms {S} 270ms both", f"vg-m-lbup {I1} 270ms both")
    + K("d1", ".vg-m-in.on .ph0,.vg-m-go.vg-m-d1 .vg-m-in.on .cur", f"vg-m-fi 150ms {S} 370ms both")
    + press("d1", ".vg-m-ob", 1750, 1900)
    + K("d1", ".vg-m-tap.a", "vg-m-tapk 300ms linear 0ms both")
    + K("d1", ".vg-m-tap.b", "vg-m-tapk 300ms linear 1700ms both")
    # D2 확인 창 — 보관한 문서 › 영구 삭제 (어둡게)
    + press("d2", ".vg-m-r.p .mo", 100, 300)
    + K("d2", ".v4-dim", f"vg-m-fi 200ms {S} 250ms both,vg-m-fo 150ms {S} 1900ms forwards", f"vg-m-fi {I1} 250ms both,vg-m-fo {I1} 1900ms forwards")
    + K("d2", ".vg-m-dl", f"vg-m-dlgin 200ms {D} 250ms both,vg-m-fo 150ms linear 1900ms forwards", f"vg-m-fi {I1} 250ms both,vg-m-fo {I1} 1900ms forwards")
    + press("d2", ".vg-m-dl .vg-m-txb", 1750, 1900)
    + K("d2", ".vg-m-tap.a", "vg-m-tapk 300ms linear 50ms both")
    + K("d2", ".vg-m-tap.b", "vg-m-tapk 300ms linear 1700ms both")
    # D3 메뉴 — 원고 장 ⋮ (어둡게)
    + press("d3", ".vg-m-r.p .mo", 150, 300)
    + K("d3", ".vg-m-mn", f"vg-m-popin 120ms {F} 300ms both,vg-m-fo 75ms linear 1450ms forwards", f"vg-m-fi {I1} 300ms both,vg-m-fo {I1} 1450ms forwards")
    + K("d3", ".vg-m-tap.a", "vg-m-tapk 300ms linear 100ms both")
    + K("d3", ".vg-m-tap.b", "vg-m-tapk 300ms linear 1350ms both")
    # D4 보관 → 괘선 알림 → 되돌리기 — 원고 장 (어둡게)
    + K("d4", ".vg-m-mn", f"vg-m-fi 1ms linear 0ms both,vg-m-fo 75ms linear 350ms forwards")
    + press("d4", ".vg-m-mn .it.a", 250, 350)
    + K("d4", ".vg-m-r.x", f"vg-m-col {I1} 425ms forwards,vg-m-exp {I1} 2575ms forwards")
    + K("d4", ".vg-m-t", f"vg-m-popin 150ms {F} 450ms both,vg-m-fo 75ms linear 2500ms forwards", f"vg-m-fi 150ms linear 450ms both,vg-m-fo 75ms linear 2500ms forwards")
    + K("d4", ".vg-m-t .rl", f"vg-m-rulek 300ms {S} 450ms both", "")
    + K("d4", ".vg-m-fab", f"vg-m-fabup {I1} 450ms forwards,vg-m-fabdn {I1} 2575ms forwards")
    + press("d4", ".vg-m-t .ua", 2350, 2500)
    + K("d4", ".vg-m-tap.a", "vg-m-tapk 300ms linear 200ms both")
    + K("d4", ".vg-m-tap.b", "vg-m-tapk 300ms linear 2300ms both")
    # D5 보관 밝게 — 서재 책
    + K("d5", ".vg-m-bk.x", f"vg-m-wcol {I1} 300ms forwards")
    + K("d5", ".vg-m-sw>.o", f"vg-m-fo {I1} 300ms forwards")
    + K("d5", ".vg-m-sw>.n", f"vg-m-fi {I1} 300ms both")
    + K("d5", ".vg-m-t", f"vg-m-popin 150ms {F} 320ms both", "vg-m-fi 150ms linear 320ms both")
    + K("d5", ".vg-m-t .rl", f"vg-m-rulek 300ms {S} 320ms both", "")
    + K("d5", ".vg-m-fab", f"vg-m-fabup {I1} 320ms forwards")
    + K("d5", ".vg-m-tap.a", "vg-m-tapk 300ms linear 100ms both")
    # D6 화면 이동 — 위키 목록 → 문서 (어둡게)
    + press("d6", ".vg-m-pa .vg-m-r.p", 50, 200)
    + K("d6", ".vg-m-pa", f"vg-m-fo 150ms {F} 250ms both", f"vg-m-fo {I1} 250ms both")
    + K("d6", ".vg-m-pb", f"vg-m-push 300ms {D} 250ms both,vg-m-fi 300ms {F} 250ms both", f"vg-m-fi {I1} 250ms both")
    + K("d6", ".vg-m-tap.a", "vg-m-tapk 300ms linear 0ms both")
    # D7 뒤로 — 문서 → 위키 목록 (밝게)
    + K("d7", ".vg-m-pb", f"vg-m-fi 1ms linear 0ms both,vg-m-popout 200ms {A} 250ms forwards,vg-m-fo 200ms {F} 250ms forwards",
        f"vg-m-fi 1ms linear 0ms both,vg-m-fo {I1} 250ms forwards")
    + K("d7", ".vg-m-pa", f"vg-m-fi 300ms {F} 250ms both", f"vg-m-fi {I1} 250ms both")
    + press("d7", ".vg-m-pb .v4-top .ld", 50, 200)
    + K("d7", ".vg-m-tap.a", "vg-m-tapk 300ms linear 0ms both")
    # D8 주 단추 누름 — 위키 「새 문서」 (밝게)
    + press("d8", ".vg-m-fab .v4-pill>span", 200, 750)
    + K("d8", ".vg-m-tap.a", "vg-m-tapk 700ms linear 150ms both")
)
CSS += "\n/* 데모 시간표 */\n" + TL + """
.vg-m-d7 .vg-m-pb{opacity:1}
.vg-m-d7 .vg-m-pb .v4-top .ld{position:relative;border-radius:50%;overflow:hidden}
.vg-m-d7 .vg-m-pb .v4-top .ld>.sl{position:absolute;inset:0;background:var(--vg-st);opacity:0}
"""


# ───────────────────────── 부품 ─────────────────────────
def tap(x, y, cls=""):
    return f'<i class="vg-m-tap{" " + cls if cls else ""}" style="left:{x}px;top:{y}px" aria-hidden="true"></i>'


def bar(title, small="", lead="menu", right=()):
    """앱 위 막대(surface) + 2단 머리(키트 top — 위 줄은 앱에 있는 글만)."""
    return '<div class="vg-m-tb"></div>' + top(title, small=small, lead=lead, right=right)


def r1(title, sub="", cls="", mono=None, mshape="", end="", more=True, icon_more="more"):
    lead = f'<span class="mono{" " + mshape if mshape else ""}">{mono}</span>' if mono else ""
    mo = f'<span class="mo"><i class="sl"></i>{ic(icon_more, 17, 1.5)}</span>' if more else ""
    return (f'<div class="vg-m-r{" " + cls if cls else ""}"><i class="sl"></i>{lead}<span class="tx"><b>{title}</b>'
            f'{f"<i>{sub}</i>" if sub else ""}</span>{end}{mo}</div>')


def hexbtn(label, kind="pr", icon=None, text=True, cls="", aria=None):
    """육각 알약 — 키트 pill에 상태 층 · 물결 자리를 더한 것."""
    i = ic(icon, 16, 1.5) if icon else ""
    a = f' aria-label="{aria or label}"'
    c = "v4-pill" + (" " + kind if kind else "") + (" " + cls if cls else "")
    return f'<button class="{c}"{a}><span><i class="sl"></i><i class="rp"></i>{i}{label if text else ""}</span></button>'


def fab(label, icon="plus", text=True):
    return f'<span class="vg-m-fab{"" if text else " io"}">{hexbtn(label, "pr", icon, text)}</span>'


def gtoast(text, action="되돌리기", cls=""):
    """괘선 알림 — 앱 스낵바 자리 · 면 · 글 그대로, 모서리 대신 위아래 1px 괘선(가운데 작은 마름모)."""
    ua = f'<span class="ua"><i class="sl"></i>{action}</span>' if action else ""
    return (f'<div class="vg-m-t{" " + cls if cls else ""}" role="status"><i class="rl t"></i><i class="rl b"></i>'
            f'<b>{text}</b>{ua}</div>')


def ctl(ms, rm=True, val=None, attr="vgm"):
    v = ms if val is None else val
    return (f'<div class="vg-m-ctl"><button type="button" data-{attr}-go>다시</button>'
            + (f'<button type="button" data-{attr}-rm aria-pressed="false">동작 줄이기</button>' if rm else "")
            + f'<input type="range" min="0" max="{ms}" step="10" value="{v}" data-{attr}-scrub aria-label="시간 끌기"><output>{v}ms</output></div>')


def demo(key, body, ms, label, sub, compose, light=False, rm=True, tags=()):
    """움직임 데모 한 대 — 「다시」 · 「동작 줄이기」 · 시간 끌기 + Compose 한 줄."""
    cls = "v4 vg-m" if light else "v4 v4g-ink vg-m"
    tg = "".join(f'<span class="vg-m-tag">{t}</span>' for t in tags)
    f = phone(f'<div class="v4-v vg-m-v">{body}</div>', "ink", not light, cls=cls, label=label, sub=tg + sub)
    f = f.replace('<figure class="pf ', f'<figure data-vgm="{key}" data-ms="{ms}" class="pf ', 1)
    f = f.replace('<div class="ph ', f'<div class="ph vg-m-{key} ', 1)
    if compose:
        f = f.replace("</figcaption>", f'<p class="vg-m-cp">Compose: <code>{compose}</code></p></figcaption>', 1)
    return f.replace("</figure>", ctl(ms, rm) + "</figure>")


# ═════════════════════════ 1. 스플래시 ═════════════════════════
def _tp():
    return f'<div class="tp"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'


def _bottom(btn_attrs=""):
    return ('<div class="vg-m-bt"><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p><i>오늘 9:12</i>'
            f'<div class="nv"><span>{ic("chev", 18, 1.6, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs=btn_attrs)}<span>{ic("chevr", 18, 1.6)}</span></div>'
            '<div class="dt"><i class="on"></i><i></i><i></i><i></i><em>+</em></div></div>')


def home_still(on=False):
    """사무소 정지 그림(현상 액자 보기 — 처음 값). 무대 자리는 표지 그림 액자로 대신(무대 원본은 3절 V1 · V2)."""
    return f'<div class="vg-m-home{" on" if on else ""}">{_tp()}<div class="fr">{art("palace", 120, 166)}</div>{_bottom()}</div>'


def splash_layer(light=False):
    st = "--bg:#f9f9f9;--prim:#202020;--shc:#000000" if light else "--bg:#111111;--prim:#eeeeee;--shc:#000000"
    return (f'<div class="vg-m-spl" role="img" aria-label="Civilight 시작 장면 — 액체 은 방울이 「C」를 거쳐 Civilight 글자가 되고 밑에 괘선 한 줄">'
            f'<div class="lqm6" data-mo="splash" data-grp="vg-m" style="{st}"><canvas class="lqo" aria-hidden="true"></canvas></div>'
            '<i class="vg-m-sru"></i></div>')


SPLASH_MS = 1950
SPLASH_AT = 1560   # 첫 보기 = 글자가 다 서고 괘선이 다 그어진 때


def splash_fig(key, light, label, sub):
    body = home_still() + splash_layer(light)
    cls = "v4 vg-m" if light else "v4 v4g-ink vg-m"
    f = phone(f'<div class="v4-v vg-m-v">{body}</div>', "ink", not light, cls=cls, label=label, sub=sub)
    f = f.replace('<figure class="pf ', f'<figure data-vgs="{key}" data-ms="{SPLASH_MS}" class="pf ', 1)
    f = f.replace('<div class="ph ', f'<div class="ph vg-m-{key} ', 1)
    f = f.replace("</figcaption>", '<p class="vg-m-cp">Compose: <code>SilverSplash { SplashMoment(state) ; Canvas { val e = CvMotion.Standard.transform(((t - 1250) / 300f).coerceIn(0f, 1f)); '
                  'drawLine(onSurfaceVariant.copy(alpha = .36f), Offset(cx - w / 2 * e, y), Offset(cx + w / 2 * e, y)) } } — 같은 Box 안이라 교차 페이드(graphicsLayer alpha)와 함께 사라짐</code></p></figcaption>', 1)
    return f.replace("</figure>", ctl(SPLASH_MS, True, SPLASH_AT, "vgs") + "</figure>")


def splash_live():
    return splash_fig("sp", False, "① 시작 장면 — 앱 액체 은 그대로 + 끝 350ms 괘선 (어둡게)",
                      "0–1600ms는 앱 SilverSplash 그대로(Root.kt 446–468): 바탕 #111111 위 은 물방울 → 「C」(0–720) → Civilight 글자(800–1472) → 머무름. "
                      "<b>G가 더한 것</b>: 장면 끝 350ms 안(1250–1550)에 글자 밑 1px 괘선이 가운데에서 양쪽으로 그어짐(300 표준 — 괘선 알림과 같은 움직임). "
                      "1600ms부터 앱 그대로 장면 전체가 350ms 선형으로 사라지며 아래에 사무소(첫 화면은 이때부터 그림). 처음 보기는 1560ms에 멈춰 둔 그림 — 「다시」로 처음부터.")


def splash_light():
    return splash_fig("spw", True, "② 밝게 — 바탕 #F9F9F9 (앱 시스템 스플래시와 같은 색)",
                      "같은 시간표. 셰이더는 밝은 바탕에서 은을 어둡게 비춘다(앱 SplashMoment dark = false — 원본 그대로). 괘선 rgba(32,32,32,.32). "
                      "사무소 무대는 밝은 테마에서도 먹(앱 StageInk)이라 교차 페이드 350ms 동안 밝은 바탕이 먹 무대로 바뀐다 — 지금 앱과 같다.")


def splash_rm():
    return phone('<div class="v4-v vg-m-v">' + home_still(True) + '</div>', "ink", True, cls="v4 v4g-ink vg-m",
                 label="③ 동작 줄이기 — 장면 없음(앱 그대로)",
                 sub="시스템 「애니메이션 삭제」면 fx.live가 거짓(Fx.kt 87)이라 액체 은 장면을 고르지 않고(Root.kt 252) 먹 한 방울 쪽으로 가는데, 그것도 동작 줄이기면 바로 끝난다 — "
                     "시스템 스플래시 단색 다음 바로 사무소. 괘선도 없다. 「큰 연출」만 끈 경우는 지금 앱처럼 먹 한 방울(Root.kt 267).")


FILM = [(0, "같은 바탕 위 은 방울"), (360, "방울이 「C」로"), (720, "「C」"), (1100, "Civilight 글자가 섬"),
        (1330, "괘선이 가운데서 양쪽으로"), (1560, "다 그어짐 — 머무름"), (1780, "사무소로 교차 페이드"), (1950, "사무소")]


def splash_film(light=False):
    fr = "".join(f'<div class="fm"><div class="bx"><div class="in" data-vgf="{t}">{home_still()}{splash_layer(light)}</div></div>'
                 f'<div class="fc">{t}ms<b>{cap}</b></div></div>' for t, cap in FILM)
    cls = "v4 vg-m vg-m-filmf" + ("" if light else " v4g-ink")
    nm = "⑤ 밝게 — 같은 여덟 장" if light else "④ 단계 띠 — 같은 시간표를 멈춰 뽑은 여덟 장"
    sub = ("밝은 바탕에서 같은 시각. 끝 두 장은 먹 무대로 넘어간다(앱 그대로)." if light else
           "①과 같은 함수로 그 시각에 멈춘 그림(1/3 축소) — 은 모양은 앱 효과 원본을 그 시각으로 얼린 것이다(선 그림 대역 아님). 0ms는 시스템 스플래시 단색과 같아 이어받는 순간 이음매가 없다(앱 그대로). 사무소 무대는 정지 그림(액자)으로 대신.")
    return (f'<figure class="pf {cls}"><div class="vg-m-film{" lt" if light else ""}"><div class="v4-v vg-m-v" style="display:contents">' + fr + '</div></div>'
            f'<figcaption><b>{nm}</b><span>{sub}</span></figcaption></figure>')


SPLASH_STEPS = [
    ("0", "—", "—", "시스템 스플래시 단색 #111111 / #F9F9F9 + 투명 아이콘(themes.xml 그대로) → 앱이 같은 색 바탕으로 이어받음", "앱 그대로", "—"),
    ("0–720", "720", "강조 감속(모양 섞기)", "은 물방울 → 「C」, 둘레 작은 방울 넷이 돎(SplashMoment)", "앱 그대로", "장면 없음"),
    ("800–1472", "672", "강조 감속", "「C」 → Civilight 글자, 크기가 글자 폭으로 자람", "앱 그대로", "장면 없음"),
    ("1250–1550", "300", "표준 (.2,0,0,1)", "<b>괘선 한 줄</b> — 글자 밑 1px(폭 238dp · 양 끝 옅게), 가운데 점에서 양쪽으로", "<b>G가 더함</b>", "장면 없음"),
    ("1472–1600", "128", "—", "머무름 — 글자와 괘선이 함께 읽힘", "앱 그대로", "—"),
    ("1600–1950", "350", "선형(LinearEasing)", "장면 전체(바탕 · 은 · 괘선) 투명도 1 → 0, 아래에 사무소(첫 화면은 이때부터 그림)", "앱 그대로", "—"),
]


def splash_table():
    h = "<tr><th>ms</th><th>길이</th><th>곡선</th><th>무엇이</th><th>출처</th><th>동작 줄이기</th></tr>"
    return '<table class="v4-t vg-m-tt">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in SPLASH_STEPS) + "</table>"


SPLASH_NOTES = (
    '<h3 style="margin-top:20px">시간표 — 합 1600 + 350 = 1950ms (지금 앱과 같음, 늘어난 기다림 0)</h3>' + splash_table()
    + '<p class="note v4-ref"><b>앱에서 바꾸지 않은 것</b> · 길이(1600 + 350) · 교차 페이드 곡선(선형) · 강제 재생(누르기로 건너뛰지 않음) · 처음 열 때만(MainActivity.kt 54) · 시스템 스플래시 색 · '
      '동작 줄이기면 장면 없음 · 「큰 연출」을 끄면 먹 한 방울. 시스템 스플래시는 손대지 않으므로 themes.xml도 그대로다.</p>'
    + '<p class="note v4-ref"><b>괘선을 놓은 자리</b> · 괘선은 SilverSplash의 같은 Box 안(장면 층)에 그린다 — 그래서 1600ms부터 은 글자와 함께 사라진다. '
      '「끝 350ms」는 장면(1600) 안의 마지막 350ms(1250–1600)로 읽었다: 교차 페이드 350ms 안에 그으면 사라지는 층 위에서 그어져 거의 보이지 않고, 층 밖에 두면 사무소 위에 선이 남거나 시간이 늘어난다. '
      '글자는 1472ms에 다 서므로 괘선은 글자가 마지막으로 자리 잡는 동안 함께 그어진다.</p>'
    + '<p class="note v4-ref"><b>「CIVILIGHT」 글자를 따로 얹지 않은 이유</b> · 셰이더 끝 그림이 이미 은 「Civilight」 글자라, 괘선 위 · 아래에 대문자 「CIVILIGHT」를 또 찍으면 같은 이름이 두 번 읽힌다. '
      '그래서 G의 「CIVILIGHT」 괘선은 은 글자 밑에 긋는 선 한 줄로 했다(정해 주실 것).</p>'
)


# ═════════════════════════ 2. 모션 ═════════════════════════
BOOKS = [("은빛 궁전의 밤", "오늘 9:41", "palace", True), ("왕립 감찰원 기록", "어제 23:12", "archive", False), ("실버리움 연구 노트", "12월 2일", "lab", False)]


def _library(x=None):
    star = f'<span class="st">{ic("star", 11)}</span>'
    books = "".join(f'<div class="vg-m-bk{" x" if i == x else ""}"><span class="cv">{art(k, 84, 112)}</span>'
                    f'<span class="tl">{star if fav else ""}<b>{t}</b></span><i>{d}</i></div>'
                    for i, (t, d, k, fav) in enumerate(BOOKS))
    meta = ('<span class="vg-m-sw" style="display:grid"><span class="o" style="grid-area:1/1">진행 중 3 · 보관 1</span><span class="n" style="grid-area:1/1">진행 중 2 · 보관 2</span></span>'
            if x is not None else "진행 중 3 · 보관 1")
    return ('<div class="vg-m-lib">'
            f'<div class="tp"><span>{ic("menu", 18, 1.5)}</span><i class="g"></i><span>{ic("v4_fopen", 18, 1.5)}</span><span>{ic("set", 18, 1.5)}</span></div>'
            f'<div class="hd"><b>서재</b><small>{meta}</small></div>'
            f'<div class="vg-m-cont"><span class="cv">{art("palace", 48, 64)}</span><span><small>이어 쓰기</small><b>은빛 궁전의 밤</b><i>2장 · 사라진 은 식기</i></span></div>'
            '<div class="vg-m-shh">진행 중</div>'
            f'<div class="vg-m-shelf">{books}</div></div>')


def d1_sheet():
    sh = ('<div class="vg-m-sh"><span class="hdl"></span><h4>새 프로젝트</h4>'
          '<div class="vg-m-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
          '<div class="vg-m-in"><span class="lb">한 줄 소개 (나중에 써도 돼요)</span></div>'
          '<div class="vg-m-acts"><span class="vg-m-ob"><i class="sl"></i>취소</span>' + hexbtn("만들기") + '</div></div>')
    body = _library() + fab("새 프로젝트") + '<div class="v4-dim"></div>' + sh + tap(222, 582, "a") + tap(77, 586, "b")
    return demo("d1", body, 2400, "D1 · 시트 — 서재 「새 프로젝트」",
                "떠 있는 단추(InkFab → 육각 알약) 누름 = M3 상태 층 + 물결 → 덮개 200 표준(앱 BackdropMotion) · 시트가 아래에서 올라옴 → 시트를 연 뒤 120ms에 「제목」 포커스(Library.kt 494–497): "
                "테 1 → 2dp · 라벨이 테 위로 = M3 기본 primary(이 시트엔 accentTextFieldColors 없음 — 보라 아님). 「취소」: 시트 내려감 · 덮개 150. 글쇠판은 그리지 않음.",
                "CvModalBottomSheet(onDismissRequest) { … } — 앱 그대로. 시트 길이는 M3 기본(Overlays.kt 173–193, 앱이 정하지 않음), 덮개만 BackdropMotion 200 / 150",
                tags=("앱 그대로", "시트 길이 = M3 기본 · 근사"))


def d2_dialog():
    dl = ('<div class="vg-m-dl" role="dialog"><h4>「동쪽 회랑」을 영구 삭제할까요?</h4><p>이 장과 안의 블록이 모두 삭제돼요. 되돌릴 수 없어요.</p>'
          '<div class="ac"><span class="vg-m-txb"><i class="sl"></i>취소</span>' + hexbtn("영구 삭제", "dg") + '</div></div>')
    rb = '<span class="tb">되돌리기</span>'
    rows = ('<div class="vg-m-lbl">원고</div>'
            + r1("동쪽 회랑", "원고 · 12월 14일 보관 · 블록 12", cls="p", mono="동", end=rb, icon_more="vg_m_del")
            + r1("하녀의 증언", "원고 · 12월 9일 보관 · 블록 5", mono="하", end=rb, icon_more="vg_m_del")
            + '<div class="vg-m-lbl">위키</div>'
            + r1("왕실 사냥터", "장소 · 11월 30일 보관", mono="왕", mshape="pg", end=rb, icon_more="vg_m_del"))
    body = (bar("보관한 문서", small="은빛 궁전의 밤", lead="back") + f'<div class="vg-m-sc">{rows}</div>'
            + '<div class="v4-dim"></div>' + dl + tap(268, 126, "a") + tap(186, 361, "b"))
    return demo("d2", body, 2100, "D2 · 확인 창 — 보관한 문서 › 영구 삭제",
                "영구 삭제 아이콘 누름(상태 층) → 덮개 200 표준 · 확인 창이 나타남(M3 AlertDialog — 창 애니메이션은 플랫폼 몫, 데모는 투명도 + .92 → 1 근사) → 「취소」 → 창 · 덮개 150. "
                "<b>G가 바꾼 것</b>: 주 단추 「영구 삭제」만 육각 알약(먹 면 + #8c8c8c 테 + 위험 글 #F2B8B5), 「취소」는 앱 글자 단추. 글 · 단추 자리(오른쪽 아래)는 앱 그대로(Archive.kt 159–166).",
                "ConfirmDialog(title, body, confirmLabel = \"영구 삭제\") — 확인 단추만 HexButton(border = 1.dp outlineStrong, contentColor = error)으로, 나머지 앱 그대로",
                tags=("앱 그대로", "창 애니메이션 = 플랫폼 기본 · 근사"))


CHS = [("연회의 밤", "블록 31 · 리안: 연회장 문은 몇 시에 닫혔습니까?"), ("사라진 은 식기", "블록 24 · 리안: 자물쇠는 처음부터 잠겨 있었군요."),
       ("동쪽 회랑", "블록 12 · 회랑 끝 창이 반쯤 열려 있다."), ("집사의 알리바이", "블록 3 · 에드먼드 그레이: 열쇠는 밤새…"), ("왕비의 편지", "비어 있음")]


def _chapters(p=None, x=None):
    return "".join(r1(t, s, cls=("p" if i == p else ("x" if i == x else ""))) for i, (t, s) in enumerate(CHS))


def _menu(top_px, first=False, arch_cls=""):
    up = ' off' if first else ''
    return (f'<div class="vg-m-mn" role="menu" style="top:{top_px}px">'
            f'<div class="it"><i class="sl"></i><span class="ico">{ic("vg_m_edit", 16, 1.5)}</span>제목 수정</div>'
            f'<div class="it{up}"><i class="sl"></i><span class="ico">{ic("vg_m_up", 16, 1.5)}</span>위로 옮기기</div>'
            f'<div class="it"><i class="sl"></i><span class="ico">{ic("vg_m_dn", 16, 1.5)}</span>아래로 옮기기</div>'
            f'<div class="it{" " + arch_cls if arch_cls else ""}"><i class="sl"></i><span class="ico">{ic("vg_m_arch", 16, 1.5)}</span>보관</div></div>')


def d3_menu():
    body = (bar("원고", small="은빛 궁전의 밤") + f'<div class="vg-m-sc">{_chapters(p=0)}</div>'
            + fab("새 장", text=False) + _menu(118, first=True) + tap(268, 100, "a") + tap(90, 420, "b"))
    return demo("d3", body, 1700, "D3 · 메뉴 — 원고 장 ⋮",
                "⋮ 누름(상태 층) → 메뉴가 ⋮ 쪽 위 모서리에서 커지며 나타남(M3 DropdownMenu: 크기 .8 → 1 + 투명도) → 바깥을 누르면 사라짐(투명도). "
                "첫 장이라 「위로 옮기기」는 끔(앱 enabled = canUp, 투명도 .38). 메뉴 면 = surface + 그림자(MenuDefaults.ShadowElevation) — 앱 그대로, G가 얹은 것 없음(메뉴 줄 38px = 48dp).",
                "CvDropdownMenu(expanded = menu, containerColor = cs.surface) { DropdownMenuItem(…) } — 앱 그대로(Manuscript.kt 241–247)",
                tags=("앱 그대로", "메뉴 길이 = M3 기본 · 근사 120 / 75"))


def d4_toast():
    body = (bar("원고", small="은빛 궁전의 밤") + f'<div class="vg-m-sc">{_chapters(x=2)}</div>'
            + fab("새 장", text=False) + _menu(220, arch_cls="a") + gtoast("「동쪽 회랑」을 보관했어요") + tap(80, 364, "a") + tap(262, 587, "b"))
    return demo("d4", body, 2800, "D4 · 보관 → 괘선 알림 → 되돌리기 — 원고 장 (괘선: G가 더함)",
                "「보관」 누름 → 메뉴 사라짐 → 행이 <b>움직임 없이 바로</b> 빠지고 아래 행이 올라옴(앱엔 animateItem이 없다 — 그대로) → 알림이 나타남(M3 스낵바: 투명도 + 크기 근사) "
                "<b>+ 위아래 괘선이 가운데 마름모에서 양쪽으로 300 표준(G가 더한 움직임 하나)</b>, 떠 있는 단추는 알림 위로 바로 비켜남(M3 Scaffold) → 「되돌리기」(앱 보라 글자) → 알림 사라짐 · 행이 바로 돌아옴. "
                "글은 Manuscript.kt 131 그대로, 앱은 「길게」(데모는 줄임).",
                "CvSnackbarHost → Snackbar(shape = RectangleShape, modifier = Modifier.drawWithContent { drawContent(); rules(p) }) — p = animateFloatAsState(tween(CvMotion.Medium, easing = CvMotion.Standard))",
                tags=("괘선 = G 새 움직임", "나머지 앱 그대로"))


def d5_archive_light():
    body = _library(x=2) + fab("새 프로젝트") + gtoast("「실버리움 연구 노트」를 보관했어요") + tap(222, 356, "a")
    return demo("d5", body, 1500, "D5 · 보관 — 서재 책 (밝게)",
                "책 ⋮ › 보관(메뉴 움직임은 D3과 같아 생략) → 책이 <b>바로</b> 빠지고 옆 책이 당겨짐(앱 그대로) · 「진행 중 2 · 보관 2」로 바로 바뀜 → 괘선 알림(밝게: 면 #f0f0f0 · 괘선 rgba(32,32,32,.32) · 「되돌리기」 #4B3AA6). "
                "떠 있는 단추(육각 알약 · 밝게 = 먹 #202020 면)는 알림 위로. 글은 Library.kt 192 그대로(앱 「길게」).",
                "Library.archive(meta) — 앱 그대로. 알림 모양만 D4와 같은 괘선",
                light=True, tags=("괘선 = G 새 움직임", "나머지 앱 그대로"))


WIKI = [("에드먼드 그레이", "인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.", "에", "ps"), ("은 식기 도난", "사건 · 연회 다음 날 아침, 은 식기 넷이 사라졌다.", "은", "pg"),
        ("리안", "인물 · 왕궁에 불려 온 탐정.", "리", "ps"), ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "식", "pg"), ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "마", "ps")]


def _wiki_list(p=None):
    rows = "".join(r1(t, s, mono=m, mshape=sh, cls="p" if i == p else "", more=False) for i, (t, s, m, sh) in enumerate(WIKI))
    return bar("위키", small="은빛 궁전의 밤") + f'<div class="vg-m-sc">{rows}</div>' + fab("새 문서", text=False)


def _wiki_doc():
    return (bar("에드먼드 그레이", small="위키 · 인물", lead="back", right=("vg_m_staro", "more"))
            + '<div class="vg-m-sc"><div class="vg-m-doc"><div class="hd"><span class="mono">에</span><span><b>에드먼드 그레이</b><i>인물</i></span></div>'
              '<p>서른 해째 연회장의 은 식기를 맡아 온 집사. 식기장 열쇠는 늘 허리춤에 두었다고 말한다. 연회 다음 날 아침, 가장 먼저 식기장이 비었음을 알렸다.</p>'
              '<div class="vg-m-tags"><span>은 식기 도난</span><span>식기장</span><span>마거릿 인</span></div></div></div>')


def d6_push():
    body = f'<div class="vg-m-pa">{_wiki_list(p=0)}</div><div class="vg-m-pb">{_wiki_doc()}</div>' + tap(150, 100, "a")
    return demo("d6", body, 900, "D6 · 화면 이동 — 위키 목록 → 문서",
                "앱 Root.kt 404–409 그대로: 들어오는 화면이 폭 1/8에서 밀려 들어옴(300 강조 감속) + 나타남(300), 나가는 화면은 사라짐(150). "
                "위키 목록 → 문서는 액체 전환이 아닌 기본 이동(LiquidNav.kt 61–79). 동작 줄이기 = 즉시(앱 tween(0)). 새 화면 위 막대의 위 줄 「위키 · 인물」이 G의 2단 머리.",
                "NavDisplay(transitionSpec = { slideInHorizontally(tween(CvMotion.Medium, easing = CvMotion.EmphasizedDecelerate)) { it / 8 } + fadeIn(tween(CvMotion.Medium)) togetherWith fadeOut(tween(CvMotion.Short)) }) — 앱 그대로",
                tags=("앱 CvMotion 그대로",))


def d7_pop():
    body = f'<div class="vg-m-pa">{_wiki_list()}</div><div class="vg-m-pb">{_wiki_doc()}</div>' + tap(24, 49, "a")
    body = body.replace('<span class="ld" >', '<span class="ld" ><i class="sl"></i>', 2)
    return demo("d7", body, 800, "D7 · 뒤로 — 문서 → 위키 목록 (밝게)",
                "앱 Root.kt 410–415 그대로: 나가는 화면이 폭 1/8만큼 밀려 나가며 사라짐(200 강조 가속), 돌아오는 화면은 나타남(300). 뒤로 가기에는 액체 전환을 쓰지 않음(LiquidNav.kt 68 pop). "
                "예측 뒤로(손으로 끄는 뒤로)는 같은 모양을 손가락 따라(Root.kt 416).",
                "popTransitionSpec = { fadeIn(tween(CvMotion.Medium)) togetherWith slideOutHorizontally(tween(200, easing = CvMotion.EmphasizedAccelerate)) { it / 8 } + fadeOut(tween(200)) } — 앱 그대로",
                light=True, tags=("앱 CvMotion 그대로",))


def d8_press():
    body = _wiki_list() + tap(254, 582, "a")
    return demo("d8", body, 1100, "D8 · 주 단추 누름 — 위키 「새 문서」 (밝게)",
                "누르는 동안 누른 자리에서 물결(M3 눌림 상태 층 = 글자색 .10)이 퍼짐 → 놓으면 150에 걷힘. 크기 · 그림자 · 자리 바뀜 없음(앱 그대로 — 지금 CvFab 눌림 높이도 평소와 같음, Components.kt 166). "
                "<b>G가 바꾼 것</b>: 모양만 — 16dp 둥근 흰 단추 → 먹 면 육각 알약(가로 64 · 세로 44px = 56dp). 물결은 육각 안에서만 보임(clip). 동작 줄이기에도 상태 층은 남음(색 바뀜이라 움직임 아님).",
                "CvFab(…, shape = HexPillShape) — FloatingActionButton의 indication(ripple) · interactionSource 그대로",
                light=True, tags=("눌림 = M3 기본 그대로", "모양만 G"))


TOKENS = [
    ("CvMotion.Standard", "cubic-bezier(.2,0,0,1)", "곡선", "괘선 알림 괘선(G) · 스플래시 괘선(G) · 덮개 열기 / 닫기", "앱 그대로"),
    ("CvMotion.EmphasizedDecelerate", "cubic-bezier(.05,.7,.1,1)", "곡선", "화면 이동 들어옴 · 금 리본 감기 · 순간 효과 모양 섞기", "앱 그대로"),
    ("CvMotion.EmphasizedAccelerate", "cubic-bezier(.3,0,.8,.15)", "곡선", "뒤로 나감 · 사건 해결 띠 사라짐", "앱 그대로"),
    ("CvMotion.Short", "150ms", "길이", "앞으로 갈 때 나가는 화면 · 덮개 닫기(BackdropMotion 150) · 동작 줄이기 교차 페이드(REDUCED_FADE 150)", "앱 그대로"),
    ("CvMotion.Medium", "300ms", "길이", "화면 이동 들어옴 · 뒤로 돌아옴 · <b>괘선 그어짐(G)</b>", "앱 그대로 + 괘선이 같은 값을 씀"),
    ("CvMotion.Long", "450ms", "길이", "앱 정의만(이 시안 데모엔 쓰는 곳 없음)", "앱 그대로"),
    ("CvMotion.Moment", "900ms", "길이", "저장 · 해결 · 연결 순간 효과(MomentDurations 900)", "앱 그대로"),
    ("뒤로 나감 200", "200ms", "길이(사다리 밖)", "Root.kt 412–413 — 앱이 이미 쓰는 값", "앱 그대로"),
    ("BackdropMotion", "열기 200 · 닫기 150 · 검정 .32(흐림 16dp) / .40", "덮개", "시트 · 확인 창 · 메뉴 뒤", "앱 그대로"),
    ("SPLASH / CROSSFADE", "1600 / 350 선형", "스플래시", "액체 은 장면 → 사무소", "앱 그대로"),
]
TOKENS_M3 = [
    ("시트 열고 닫기", "CvModalBottomSheet → M3 ModalBottomSheet(Overlays.kt 173–193)", "데모 = 300 FastOutSlowIn 근사"),
    ("확인 창", "CvAlertDialog → M3 AlertDialog(Overlays.kt 152–169) — 창 애니메이션은 플랫폼", "데모 = 200 투명도 + .92 → 1 근사 · 닫기 150"),
    ("메뉴", "CvDropdownMenu → M3 DropdownMenu(Overlays.kt 199–229)", "데모 = 120 크기 .8 → 1 + 투명도 / 75 근사"),
    ("알림 들고 남", "CvSnackbarHost → M3 SnackbarHost(Common.kt 56–66)", "데모 = 150 투명도 + .8 → 1 / 75 근사"),
    ("눌림", "M3 indication(ripple) + 상태 층", "데모 = 물결 300 · 걷힘 150 근사"),
]


def token_table():
    h = "<tr><th>앱 토큰</th><th>값</th><th>종류</th><th>이 시안에서 쓰는 곳</th><th>G</th></tr>"
    t1 = '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in TOKENS) + "</table>"
    g = ('<table class="v4-t"><tr><th>G가 더한 움직임</th><th>값</th><th>쓰는 곳</th><th>동작 줄이기</th></tr>'
         '<tr><td><b>vg.rule 괘선 그어짐 (새 효과)</b></td><td>300ms · Standard(.2,0,0,1) · 가운데 마름모(5px)에서 양쪽으로 clip</td>'
         '<td>괘선 알림이 나타날 때(알림 들어옴과 같은 때 시작) · 스플래시 끝 350ms 안(1250–1550)</td><td>다 그은 선으로 바로(알림은 투명도 150만)</td></tr></table>')
    m3 = ('<table class="v4-t"><tr><th>앱이 길이를 정하지 않은 곳 (M3 기본 · 그대로)</th><th>앱 코드</th><th>이 페이지 데모</th></tr>'
          + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in TOKENS_M3) + "</table>"
          + '<p class="note v4-ref">M3 기본 값은 앱 저장소에 없고(라이브러리 몫, 컴포즈 BOM 2026.12) 이 기기의 Gradle 캐시에도 소스가 없어 확인하지 못했다. '
            '데모는 그 모양을 근사한 것이고, G는 이 넷의 움직임을 바꾸지 않는다(앱에 고칠 코드 없음).</p>')
    return t1 + '<h3 style="margin-top:14px">G가 더한 것 — 하나</h3>' + g + '<h3 style="margin-top:14px">M3 기본 — 앱도 G도 손대지 않음</h3>' + m3


def toast_compare():
    body = (bar("원고", small="은빛 궁전의 밤") + '<div class="vg-m-cmp">'
            '<div><small>지금 앱 — CvSnackbarHost(14dp 둥근 면)</small><div class="vg-m-old"><b>「동쪽 회랑」을 보관했어요</b><span class="ua">되돌리기</span></div></div>'
            '<div><small>G — 괘선 알림(모서리 대신 위아래 1px 괘선 · 가운데 마름모)</small>' + gtoast("「동쪽 회랑」을 보관했어요", cls="static") + '</div>'
            '<div><small>G — 동작 없는 알림(파일로 내보냈어요 등)</small>' + gtoast("파일로 내보냈어요", action=None, cls="static") + '</div></div>')
    return phone(f'<div class="v4-v vg-m-v">{body}</div>', "ink", True, cls="v4 v4g-ink vg-m",
                 label="D0 · 괘선 알림 — 지금 앱과 나란히 (멈춘 그림)",
                 sub="면 #222222(surfaceContainer) · 글 #eeeeee 11px · 「되돌리기」 앱 보라 #C4B8F4 38px — 자리 · 글 · 색은 앱 그대로. 바뀐 것은 모양 하나: 모서리 14dp → 직각 + 위아래 1px 괘선(양 끝 12%씩 옅게, rgba(238,238,238,.36)) + 가운데 5px 마름모 #b4b4b4. "
                     "괘선은 알림 밖으로 4px 걸침 없이 테 자리에 놓인다. 대비: 글 13.7 : 1 · 보라 8.7 : 1(#222222 위).")


# ═════════════════════════ 3. 효과 ═════════════════════════
def vfx_fig(key, body, label, sub, acts, where, dur, rmtxt, perf):
    f = phone(f'<div class="v4-v vg-m-v"><div class="vg-m-fx" data-vgmx="{key}">{body}</div></div>', "ink", True,
              cls="v4 v4g-ink vg-m", label=label, sub='<span class="vg-m-tag">앱 그대로</span>' + sub)
    spec = (f'<dl class="vg-m-spec"><dt>켜지는 곳</dt><dd>{where}</dd><dt>길이</dt><dd>{dur}</dd>'
            f'<dt>동작 줄이기</dt><dd>{rmtxt}</dd><dt>폴드8</dt><dd>{perf}</dd></dl>')
    f = f.replace("</figcaption>", spec + "</figcaption>", 1)
    b = ('<div class="vg-m-ctl">' + "".join(f'<button type="button" data-vgmx-act="{key}:{a}">{t}</button>' for a, t in acts)
         + '<button type="button" data-vgmx-rm aria-pressed="false">동작 줄이기</button>'
         + f'<output data-vgmx-lab="{key}"></output></div>')
    return f.replace("</figure>", b + "</figure>")


def _home_ui(btn_attrs=""):
    return f'<div class="vg-m-hui">{_tp()}{_bottom(btn_attrs)}</div>'


def _stage(flip=False, bud=90000):
    card = '<canvas class="cardcv" aria-hidden="true"></canvas>' if flip else ""
    fl = ' data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6"' if flip else ""
    lab = "현상 액자 — 아크릴 두 장 사이의 표지 그림" if flip else "빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"
    return (f'<div class="lqst hm6 fb vg-m-stg" data-bud="{bud}" data-lit="1" data-hue="{HUE0}" data-cmode="ga"{fl}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="{lab}"></canvas>{card}</div>')


def v1_hourglass():
    body = _stage() + '<div class="vg-m-hit2" data-vgmx-nudge role="button" aria-label="무대 누르기"></div>' + _home_ui()
    return vfx_fig("hg", body, "V1 · 모래시계 무대 — 사무소(모래시계 보기)",
                   "앱 3D 레이마칭 무대 그대로(유리 · 수은 모래 · 빛 고리 · 매달린 실), 바탕도 앱 먹 그대로. 빛 색 = 프로젝트 색. 무대를 누르면 살짝 기울었다 돌아옴. G가 바꾼 것은 아래 「열기」 모양(육각 알약)뿐.",
                   (("nudge", "누르기"),),
                   "사무소(설정 › 화면 효과 › 사무소 보기 = 모래시계)",
                   "늘 돎(사용자가 고른 앱 무대 — 새로 더한 장식 아님) · 누르기 한 번",
                   "정지 그림(무대 멈춤)", "<b>실측</b>(커버, 홈 무대): 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19 → 자동 해상도 사다리(StageLadder.kt 18–30). 펼친 화면 · 120Hz 미측정")


def v2_frame():
    body = _stage(flip=True) + '<div class="vg-m-hit2" data-vgmx-nudge role="button" aria-label="액자 누르기"></div>' + _home_ui()
    return vfx_fig("fr", body, "V2 · 현상 액자 — 사무소(처음 보기)",
                   "앱 처음 값 「현상 액자」: 맑은 아크릴 두 장 사이 표지 그림 + 뒤 무대. 누르면 320ms 3.5% 눌림 + 무지개 띠 한 번(앱 그대로).",
                   (("nudge", "누르기 320"),),
                   "사무소(처음 보기) · 누르기",
                   "누름 320ms(DevelopFrameStage.kt 60 · 187–189)",
                   "눌림 없음 · 정지 그림", "같은 무대 셰이더 + 카드 층 — V1과 같은 사다리. 미측정")


def _overview():
    return ('<div class="vg-m-ovw" style="background:#111111">' + bar("은빛 궁전의 밤", small="프로젝트", lead="back", right=("more",))
            + '<div class="vg-m-sc">' + r1("원고", "5장", mono="원", more=False) + r1("위키", "9문서", mono="위", mshape="pg", more=False)
            + r1("추리 보드", "카드 6", mono="추", mshape="pg", more=False) + '</div></div>')


def v3_melt():
    trA = '<div class="hmsw vg-m-sw2">' + _stage(bud=70000) + '</div>' + _home_ui('data-vgmx-act="mt:fwd"')
    body = (f'<div class="lqt tr-hmopen" data-tr="hmopen"><div class="trL trA">{trA}</div><div class="trL trB">{_overview()}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    return vfx_fig("mt", body, "V3 · 녹는 전환 — 사무소 「열기」 → 개요",
                   "앱 「열기」 그대로: ① 녹기 0–850 → ② 퍼짐 700–1260 · 너울 1150–1510 → ③ 막 끝이 말리며 올라가 개요(1800). 돌아오기 1500(같은 길 거꾸로). 개요 쪽은 앱 행 + 2단 머리.",
                   (("fwd", "열기 1800"), ("back", "돌아오기 1500")),
                   "사무소 「열기」 → 개요",
                   "1800 / 돌아오기 1500 · 품질 낮음 = 960 / 700(HomeMelt.kt 166 · 193)",
                   "그리지 않음 → 150 교차 페이드", "3D 무대 셰이더 + 녹기 — 무대와 같은 등급. 미측정")


def _chapter(title, blocks):
    bl = "".join(f'<div class="vg-m-blk">{f"<b>{w}</b>" if w else ""}{t}</div>' for w, t in blocks)
    return ('<div class="vg-m-ovw" style="background:#111111">' + bar(title, small="원고", lead="back", right=("more",))
            + f'<div class="vg-m-sc" style="padding:12px 16px 0">{bl}</div></div>')


BLOCKS = [("리안", "자물쇠는 처음부터 잠겨 있었군요. 그렇다면 은은 실버리움처럼 틈으로 스며 나간 겁니다."),
          ("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), ("", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.")]


def v4_trans():
    c2 = _chapter("사라진 은 식기", BLOCKS)
    c3 = _chapter("동쪽 회랑", [("", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")])
    wave = f'<div class="lqt tr-wave" data-tr="wave"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    ms = '<div class="vg-m-ovw" style="background:#111111">' + bar("원고", small="은빛 궁전의 밤") + f'<div class="vg-m-sc">{_chapters()}</div></div>'
    veil = f'<div class="lqt tr-sweep vg-m-off" data-tr="sweep"><div class="trL trA">{_overview()}</div><div class="trL trB">{ms}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("tr", wave + veil, "V4 · 액체 전환 — 장 넘기기 물결 · 수은 막",
                   "앱이 고르는 규칙 그대로(LiquidNav.kt 61–79): 같은 프로젝트 장 → 장 = 물결(쓸고 들어옴 345 → 덮고 너울 135 → 밀려 올라가며 다음 장 480), "
                   "개요 · 원고 · 추리 보드 · 위키 사이 = 수은 막. 뒤로 가기에는 수은 막을 쓰지 않음. 액체가 그리는 동안 화면 이동은 즉시(Root.kt 406).",
                   (("wave", "물결 2장 → 3장"), ("waveb", "물결 거꾸로"), ("sweep", "수은 막 개요 → 원고")),
                   "장 → 장(원고) · 패널로 개요 · 원고 · 위키 · 추리 보드 이동 / 서재 쪽 화면 사이",
                   "물결 960 / 700 · 수은 막 760 / 570(Transitions.kt 43–47)",
                   "150 교차 페이드(Transitions.kt 91)", "2D 거리장, 전체 화면 1회. 미측정")


def v5_save():
    tb = ('<div class="vg-m-tb"></div><div class="v4-top"><span class="ld">' + ic("back", 18, 1.5) + '</span><span class="tt"><small>원고</small><b>사라진 은 식기</b></span>'
          '<span class="vg-m-sv">저장됨</span><span class="ib">' + ic("more", 18, 1.5) + '</span></div>')
    bl = "".join(f'<div class="vg-m-blk">{f"<b>{w}</b>" if w else ""}{t}</div>' for w, t in BLOCKS)
    mo = '<div class="lqm6 vg-m-mo" data-mo="save" data-grp="vg-m"><i data-a="line" class="vg-m-svl"></i><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("sv", tb + f'<div class="vg-m-sc" style="padding:12px 16px 0">{bl}</div>' + mo, "V5 · 저장 물결 — 원고 위 막대 「저장됨」",
                   "앱 그대로: 저장이 끝난 순간 은 방울이 떨어져(강조 가속) 「저장됨」 밑선에 닿아 퍼짐(강조 감속).",
                   (("play", "저장 900"),),
                   "원고 편집 위 막대 — 저장이 끝날 때마다(실패면 없음) · Editor.kt 593–596",
                   "900(Moments.kt SAVE)",
                   "「저장됨」 글자만(큰 연출 끔도 같음)", "위 막대 높이만 그리는 작은 2D — 순간에만. 미측정")


def v6_seal():
    lock = ('<div class="vg-m-ovw" style="background:#111111">' + bar("기밀 서고", small="CIVILIGHT") + '<div class="vg-m-lk">'
            '<div class="vg-m-seal"><canvas class="vg-m-sealcv" aria-hidden="true"></canvas><i class="fb"></i></div>'
            '<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            + pill("열기", "pr", icon="unlock", attrs='data-vgmx-act="sl:open"') + '</div></div>')
    inside = ('<div class="vg-m-ovw" style="background:#111111">' + bar("기밀 서고", small="CIVILIGHT", right=("lock",)) + '<div class="vg-m-sc" style="padding-top:10px">'
              '<p class="vg-m-pp" style="margin:0 13px 6px;color:#b4b4b4">잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</p>'
              + r1("은빛 궁전의 밤 · 외전", "1장까지 · 어제", mono="은", more=False) + r1("에일라 왕국 연대기", "초고 B · 12월 3일", mono="에", more=False) + '</div></div>')
    body = f'<div class="lqt tr-sun" data-tr="sun"><div class="trL trA">{lock}</div><div class="trL trB">{inside}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("sl", body, "V6 · 밀랍 봉인 + 검은 태양 — 기밀 서고",
                   "앱 순서 그대로: 인증 → 봉인에 금이 가고 조각이 밀려남 → 검은 태양 문(은 고리 + 바늘 72개)이 열림 → 안. 잠글 때: 문이 닫힘 → 봉인이 붓고 눌려 굳음. 밀랍 진홍은 사용자 결정 색 그대로. 인증 창은 생략.",
                   (("open", "풀기 1100 + 900"), ("close", "잠그기 650 + 1500")),
                   "서재 패널 › 기밀 서고 · LibraryLists.kt 228–234 · 270",
                   "풀기 1100 → 문 900 / 문 닫힘 650 → 잠금 1500(WaxSeal.kt 72–73)",
                   "끝 그림으로 바로(WaxSeal.kt 104) · 문은 150 교차 페이드", "봉인 176dp 원 안 셰이더, 끝나면 정지 그림 · 문 = 전체 화면 2D 1회. 미측정")


def v7_ribbon():
    doc = (bar("은 식기 도난", small="위키 · 사건", lead="back", right=("star", "more"))
           + '<div class="vg-m-sc"><div class="vg-m-doc"><div class="hd"><span class="mono" style="border-radius:8px">은</span><span><b>은 식기 도난</b><i>사건</i></span></div>'
             '<p>연회가 끝난 다음 날 아침, 식기장에서 선왕의 은 식기 넷이 사라졌다. 자물쇠는 잠겨 있었고 열쇠는 집사의 허리춤에 있었다. 회랑 끝 창틀에 은빛 얼룩이 남았다.</p></div></div>')
    bnd = ('<div class="vg-m-band" aria-hidden="true"><div class="st6" data-st6="rib" data-bud="80000"><canvas aria-hidden="true"></canvas></div>'
           '<div class="lqm6" data-mo="solve" data-grp="vg-m"><i data-a="na" style="left:14%"></i><i data-a="nb" style="left:80%"></i><canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    t = gtoast("「은 식기 도난」을 보관했어요", cls="vg-m-rbt").replace('role="status"', 'role="status" style="display:none"', 1)
    return vfx_fig("rb", doc + bnd + t, "V7 · 금 리본 + 사건 해결 — 사건 문서 보관",
                   "앱 그대로: 사건 분류 문서를 ⋮ › 보관하면 문서 가운데 220dp 띠에 금 액체 리본이 감기고 띠 가운데 은 줄기 둘이 자라 맞붙음 → 1.8초 뒤 350ms 걷힘 · 누르면 바로 닫힘. "
                   "알림은 G의 괘선 알림(앱 「짧게」 + 되돌리기). 금 리본 = 사용자 결정 색 그대로.",
                   (("play", "보관(사건 해결)"),),
                   "위키 › 사건 문서 ⋮ › 보관 · PageDetailScreen.kt 300–310 · 525, Solved.kt 32–59",
                   "리본 감기 1800 강조 감속(GoldRibbonStage.kt 69) · 해결 900 → 띠 사라짐 350 강조 가속",
                   "띠 없이 알림만(fx.live 조건, PageDetailScreen.kt 304)", "220dp 띠 안 3D 레이마칭 · 무대 주사율 상한. 미측정")


def v8_link():
    a = '<div class="vg-m-nd" style="left:16px;top:190px" data-a="na"><small>인물</small><b>에드먼드 그레이</b>연회장 집사</div>'
    b = '<div class="vg-m-nd" style="left:160px;top:310px" data-a="nb"><small>장소</small><b>식기장</b>은 식기 보관장</div>'
    mo = ('<div class="lqm6 vg-m-mo" data-mo="link" data-grp="vg-m"><i data-a="na"></i><i data-a="nb"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = bar("추리 보드", small="은빛 궁전의 밤", right=("list",)) + a + b + '<i class="vg-m-ln" aria-hidden="true"></i>' + mo
    return vfx_fig("lk", body, "V8 · 연결 은 줄 — 추리 보드",
                   "앱 그대로: 두 카드를 이으면 앞 카드에서 은 줄이 뻗어 뒤 카드에 닿고(강조 감속) 방울 하나가 줄을 따라 건너감. 끝나면 보드의 연결선. 카드 모양은 추리 보드 모듈 몫 — 여기선 자리만.",
                   (("play", "잇기 900"),),
                   "추리 보드 노드 › 연결 → 다른 노드 · NodesScreen.kt 194 · 307 · 498",
                   "900(Moments.kt LINK — 앱 코드에 932 없음)",
                   "끝 그림 150 페이드(Moments.kt 88)", "줄 둘레만 그리는 2D — 순간에만. 미측정")


PERF = [
    ("모래시계 무대 · 현상 액자", "사무소 — 늘 그림(앱 그대로)", "늘 돎 · 누름 320", "<b>실측</b>(커버, 홈 무대): 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19 → 사다리 1.34 → 1.0 → 0.8 → 0.67, 넘치면 30fps까지. 펼친 화면 · 120Hz 미측정"),
    ("녹는 전환", "사무소 「열기」 · 돌아오기", "1800 / 1500", "무대와 같은 3D 셰이더 — 미측정"),
    ("물결 · 수은 막 · 검은 태양", "장 → 장 · 패널 이동 · 기밀 서고 문", "960/700 · 760/570 · 900/650", "2D 거리장, 전체 화면 1회 — 미측정"),
    ("저장 물결 · 연결 은 줄 · 사건 해결", "원고 저장 · 보드 잇기 · 사건 보관", "900 · 900 · 900", "작은 면적 2D, 순간에만 — 미측정"),
    ("밀랍 봉인 · 금 리본", "기밀 서고 · 사건 보관 띠", "1500 / 1100 · 1800 + 350", "작은 원 셰이더 · 220dp 띠 3D — 미측정"),
    ("액체 은 스플래시", "앱 열 때(처음 열 때만)", "1600 + 350", "지금 앱과 같은 셰이더 — 미측정"),
    ("괘선 그어짐 (G 새 움직임)", "괘선 알림 · 스플래시 끝", "300", "1px 선 두 줄의 clip(그리기 범위)만 바뀜 — 다시 배치 · 셰이더 없음. 비용 무시할 만함(추정 · 미측정)"),
]


def perf_table():
    h = "<tr><th>효과</th><th>켜지는 곳</th><th>길이 ms</th><th>성능 메모 — 폴드8 120Hz</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in PERF) + "</table>"


# ═════════════════════════ JS ═════════════════════════
JS = r"""<script>(()=>{
if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;d.style.display='none';d.innerHTML='<canvas aria-hidden="true"></canvas>';document.currentScript.after(d);}
const MARKL=__MARKL__;
const cl=x=>Math.max(0,Math.min(1,x));
const sysRm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
// 곡선 — cubic-bezier 값 풀기(괘선 Standard)
const bez=(x1,y1,x2,y2)=>t=>{if(t<=0)return 0;if(t>=1)return 1;let a=0,b=1,u=t;for(let i=0;i<24;i++){u=(a+b)/2;const x=3*(1-u)*(1-u)*u*x1+3*(1-u)*u*u*x2+u*u*u;if(x<t)a=u;else b=u;}return 3*(1-u)*(1-u)*u*y1+3*(1-u)*u*u*y2+u*u*u;};
const STD=bez(.2,0,0,1);
// 앱 효과(LQ2 · GLX) — 내 보기에만 진행값을 넘긴다. 다른 모듈의 data-lq2 · playTr가 freeze를 풀지 못하게 고정(ve 방식)
const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
const viewOf=el=>{const l=L();return l&&el?l.views.find(v=>v.el===el):null;};
const kick=()=>{const l=L();if(l)l.freeze('.vg-m-kick-none',null);};
const pin=v=>{if(!v||v.__vgm)return;let fz=v.freeze;Object.defineProperty(v,'freeze',{get(){return fz;},set(x){if(v.__vgmOwn)fz=x;}});v.__vgm=1;};
const at=(cv,t)=>{const v=viewOf(cv);if(!v)return false;pin(v);v.__vgmOwn=1;v.freeze=t;v.__vgmOwn=0;v.an={};v.dirty=true;kick();return true;};

// ── 1절: 스플래시 — ms 하나로 셰이더 · 괘선 · 교차 페이드 · 사무소를 정한다 ──
const spAt=(root,ms)=>{const cv=root.querySelector('.vg-m-spl canvas.lqo'),ru=root.querySelector('.vg-m-sru'),sp=root.querySelector('.vg-m-spl'),hm=root.querySelector('.vg-m-home');
  const ok=at(cv,cl(ms/1600));const e=STD(cl((ms-1250)/300)),g=(50*(1-e)).toFixed(2);ru.style.clipPath=`inset(-4px ${g}% -4px ${g}%)`;
  sp.style.opacity=ms<=1600?'1':(1-cl((ms-1600)/350)).toFixed(3);hm.classList.toggle('on',ms>=1600);return ok;};
const spOut=(f,t)=>{const o=f.querySelector(':scope>.vg-m-ctl output');if(o)o.textContent=Math.round(t)+'ms';const r=f.querySelector('[data-vgs-scrub]');if(r)r.value=t;};
const spRm=f=>{const on=sysRm()||f.querySelector('[data-vgs-rm]')?.getAttribute('aria-pressed')==='true';return on;};
const spShow=(f,ms)=>{const ph=f.querySelector('.ph');if(spRm(f)){ph.querySelector('.vg-m-spl').style.opacity='0';ph.querySelector('.vg-m-home').classList.add('on');spOut(f,ms);return true;}const ok=spAt(ph,ms);spOut(f,ms);return ok;};
const spPlay=f=>{cancelAnimationFrame(f.__raf);const t0=performance.now(),ms=+f.dataset.ms;if(spRm(f)){spShow(f,ms);return;}
  const tick=now=>{const t=Math.min(ms,now-t0);spShow(f,t);if(t<ms)f.__raf=requestAnimationFrame(tick);};f.__raf=requestAnimationFrame(tick);};
const SPF=[...document.querySelectorAll('figure[data-vgs]')];
SPF.forEach(f=>{f.querySelector('[data-vgs-go]')?.addEventListener('click',()=>spPlay(f));
  const rb=f.querySelector('[data-vgs-rm]');if(rb&&sysRm())rb.setAttribute('aria-pressed','true');
  rb?.addEventListener('click',e=>{const on=e.currentTarget.getAttribute('aria-pressed')!=='true';e.currentTarget.setAttribute('aria-pressed',on);cancelAnimationFrame(f.__raf);
    if(!on){f.querySelector('.vg-m-spl').style.opacity='1';}spShow(f,+f.querySelector('[data-vgs-scrub]').value);});
  f.querySelector('[data-vgs-scrub]')?.addEventListener('input',e=>{cancelAnimationFrame(f.__raf);spShow(f,+e.target.value);});});
const FILMS=[...document.querySelectorAll('[data-vgf]')];
const spFirst=()=>{let ok=true;SPF.forEach(f=>{ok=spShow(f,+f.querySelector('[data-vgs-scrub]').value)&&ok;});FILMS.forEach(el=>{ok=spAt(el,+el.dataset.vgf)&&ok;});return ok;};
// 셰이더 묶음 · 글자 아틀라스가 준비될 때까지 몇 번 다시
{let n=0;const go=()=>{const ok=L()&&spFirst();if(!ok&&n++<240)requestAnimationFrame(go);else{setTimeout(spFirst,500);setTimeout(spFirst,1500);}};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();}

// ── 2절: CSS 시간표 데모 — 다시 · 동작 줄이기 · 시간 끌기 ──
const anims=f=>f.querySelector('.ph').getAnimations({subtree:true});
const out=(f,t)=>{const o=f.querySelector(':scope>.vg-m-ctl output');if(o)o.textContent=Math.round(t)+'ms';};
const play=f=>{const ph=f.querySelector('.ph');ph.classList.remove('vg-m-go');void ph.offsetWidth;ph.classList.add('vg-m-go');
  const ms=+f.dataset.ms,t0=performance.now(),r=f.querySelector('[data-vgm-scrub]');cancelAnimationFrame(f.__raf);
  const tick=now=>{const t=Math.min(ms,now-t0);out(f,t);if(r)r.value=t;if(t<ms)f.__raf=requestAnimationFrame(tick);};f.__raf=requestAnimationFrame(tick);};
const scrub=(f,t)=>{const ph=f.querySelector('.ph');cancelAnimationFrame(f.__raf);if(!ph.classList.contains('vg-m-go'))ph.classList.add('vg-m-go');
  anims(f).forEach(a=>{a.pause();a.currentTime=t;});out(f,t);};
document.querySelectorAll('figure[data-vgm]').forEach(f=>{
  const ph=f.querySelector('.ph'),rb=f.querySelector('[data-vgm-rm]');
  if(rb&&sysRm()){rb.setAttribute('aria-pressed','true');ph.classList.add('vg-m-rmv');}
  f.querySelector('[data-vgm-go]')?.addEventListener('click',()=>play(f));
  rb?.addEventListener('click',e=>{const on=e.currentTarget.getAttribute('aria-pressed')!=='true';e.currentTarget.setAttribute('aria-pressed',on);ph.classList.toggle('vg-m-rmv',on);play(f);});
  f.querySelector('[data-vgm-scrub]')?.addEventListener('input',e=>scrub(f,+e.target.value));
});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){play(e.target.closest('figure'));io.unobserve(e.target);}}),{threshold:.5});
document.querySelectorAll('figure[data-vgm] .ph').forEach(p=>io.observe(p));

// ── 3절: 지금 앱 효과 그대로 ──
const init=()=>{
  const fx=k=>document.querySelector(`.vg-m-fx[data-vgmx="${k}"]`);
  const figOf=k=>fx(k)?.closest('figure');
  const rmOn=k=>sysRm()||!!figOf(k)?.classList.contains('vg-m-rmon');
  const lab=(k,s)=>{const o=document.querySelector(`[data-vgmx-lab="${k}"]`);if(o)o.textContent=s;};
  const fade=k=>{const el=fx(k);if(!el)return;el.classList.remove('vg-m-fade');void el.offsetWidth;el.classList.add('vg-m-fade');};
  const run=(k,ms,fn)=>new Promise(res=>{if(rmOn(k)){fn(1);fade(k);res();return;}const t0=performance.now();const tick=now=>{const p=cl((now-t0)/ms);fn(p);if(p<1)requestAnimationFrame(tick);else res();};requestAnimationFrame(tick);});
  document.querySelectorAll('.vg-m-fx [data-vgmx-nudge]').forEach(h=>h.addEventListener('click',()=>{const k=h.closest('.vg-m-fx').dataset.vgmx;const st=h.parentElement.querySelector('.lqst.hm6');if(!st||rmOn(k)){lab(k,'동작 줄이기 — 움직임 없음');return;}st.dataset.nudge=performance.now();st.querySelectorAll('canvas').forEach(c=>{const v=viewOf(c);if(v)v.dirty=true;});kick();lab(k,k==='fr'?'눌림 320ms':'누르기');}));
  const sealCv=document.querySelector('.vg-m-sealcv');
  const drawSeal=(t,b)=>{if(!sealCv||typeof GLX==='undefined'||!GLX||GLX.lost)return false;const r=sealCv.getBoundingClientRect();if(r.width<2)return false;
    const d=Math.min(devicePixelRatio||1,1.5),w=Math.max(2,Math.round(sealCv.offsetWidth*d)),h=Math.max(2,Math.round(sealCv.offsetHeight*d));
    const src=GLX.draw('seal',w,h,{uT:t,uB:b,uAlb:GLX.lin('#8b1e2b'),uSpec:GLX.lin(MARKL),uMet:.06,uPaper:GLX.lin('#111111'),uEmb:1,uZoom:1.42,uQs:4});if(!src)return false;
    if(sealCv.width!==w||sealCv.height!==h){sealCv.width=w;sealCv.height=h;}const g=sealCv.getContext('2d');g.clearRect(0,0,w,h);g.drawImage(src,0,src.height-h,w,h,0,0,w,h);sealCv.classList.add('on');return true;};
  if(sealCv){let n=0;const io2=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const go=()=>{if(!drawSeal(1,0)&&n++<120)requestAnimationFrame(go);};go();io2.disconnect();}}),{rootMargin:'200px'});io2.observe(sealCv);}
  const tr=(k,sel)=>fx(k)?.querySelector(sel+' canvas.lqo');
  const ACT={
    'hg:nudge':()=>fx('hg').querySelector('[data-vgmx-nudge]').click(),
    'fr:nudge':()=>fx('fr').querySelector('[data-vgmx-nudge]').click(),
    'mt:fwd':async()=>{const cv=tr('mt','.lqt');lab('mt',rmOn('mt')?'동작 줄이기 — 150 교차 페이드':'열기 1800ms');await run('mt',1800,p=>at(cv,p));},
    'mt:back':async()=>{const cv=tr('mt','.lqt');lab('mt',rmOn('mt')?'동작 줄이기 — 150 교차 페이드':'돌아오기 1500ms');await run('mt',1500,p=>at(cv,1-p));},
    'tr:wave':async()=>{const f=fx('tr');f.querySelector('[data-tr=sweep]').classList.add('vg-m-off');f.querySelector('[data-tr=wave]').classList.remove('vg-m-off');lab('tr',rmOn('tr')?'동작 줄이기 — 150 교차 페이드':'물결 960ms');await run('tr',960,p=>at(tr('tr','[data-tr=wave]'),p));},
    'tr:waveb':async()=>{const f=fx('tr');f.querySelector('[data-tr=sweep]').classList.add('vg-m-off');f.querySelector('[data-tr=wave]').classList.remove('vg-m-off');lab('tr',rmOn('tr')?'동작 줄이기 — 150 교차 페이드':'물결 거꾸로 700ms');await run('tr',700,p=>at(tr('tr','[data-tr=wave]'),1-p));},
    'tr:sweep':async()=>{const f=fx('tr');f.querySelector('[data-tr=wave]').classList.add('vg-m-off');const s=f.querySelector('[data-tr=sweep]');s.classList.remove('vg-m-off');at(tr('tr','[data-tr=sweep]'),0);lab('tr',rmOn('tr')?'동작 줄이기 — 150 교차 페이드':'수은 막 760ms');await run('tr',760,p=>at(tr('tr','[data-tr=sweep]'),p));},
    'sv:play':async()=>{const cv=fx('sv').querySelector('.lqm6 canvas.lqo');if(rmOn('sv')){at(cv,1);lab('sv','동작 줄이기 — 「저장됨」 글자만');return;}lab('sv','저장 900ms');await run('sv',900,p=>at(cv,p));},
    'sl:open':async()=>{const cv=tr('sl','.lqt');at(cv,0);if(rmOn('sl')){drawSeal(1,1);at(cv,1);fade('sl');lab('sl','동작 줄이기 — 끝 그림');return;}lab('sl','봉인 풀기 1100ms');await run('sl',1100,p=>drawSeal(1,p));lab('sl','검은 태양 900ms');await run('sl',900,p=>at(cv,p));lab('sl','끝');},
    'sl:close':async()=>{const cv=tr('sl','.lqt');if(rmOn('sl')){at(cv,0);drawSeal(1,0);fade('sl');lab('sl','동작 줄이기 — 끝 그림');return;}lab('sl','문 닫힘 650ms');await run('sl',650,p=>at(cv,1-p));lab('sl','봉인 1500ms');await run('sl',1500,p=>drawSeal(p,0));lab('sl','끝');},
    'rb:play':async()=>{const f=fx('rb'),bnd=f.querySelector('.vg-m-band'),st=bnd.querySelector('.st6 canvas'),mo=bnd.querySelector('.lqm6 canvas.lqo'),t=f.querySelector('.vg-m-rbt');
      t.style.display='flex';if(!rmOn('rb'))t.querySelectorAll('.rl').forEach(r=>r.animate([{clipPath:'inset(-4px calc(50% - 4px))'},{clipPath:'inset(-4px 0)'}],{duration:300,easing:'cubic-bezier(.2,0,0,1)'}));
      if(rmOn('rb')){bnd.style.opacity='0';lab('rb','동작 줄이기 — 띠 없이 알림만');setTimeout(()=>t.style.display='none',2000);return;}
      bnd.style.transition='none';bnd.style.opacity='1';const v=viewOf(st);if(v){v.still=false;v.an.m={t0:performance.now(),dur:1800};v.dirty=true;}kick();
      lab('rb','리본 1800 · 해결 900');run('rb',900,p=>at(mo,p));await new Promise(r=>setTimeout(r,1800));
      bnd.style.transition='opacity 350ms cubic-bezier(.3,0,.8,.15)';bnd.style.opacity='0';setTimeout(()=>{t.style.display='none';if(v)v.still=true;},1200);lab('rb','350ms 사라짐');},
    'lk:play':async()=>{const f=fx('lk'),cv=f.querySelector('.lqm6 canvas.lqo'),ln=f.querySelector('.vg-m-ln');ln.classList.remove('on');
      if(rmOn('lk')){at(cv,1);ln.classList.add('on');fade('lk');lab('lk','동작 줄이기 — 끝 그림 150');return;}
      lab('lk','잇기 900ms');await run('lk',900,p=>{at(cv,p);if(p>=.7)ln.classList.add('on');});},
  };
  (()=>{const f=fx('lk');if(!f)return;const a=f.querySelector('.vg-m-nd[data-a=na]'),b=f.querySelector('.vg-m-nd[data-a=nb]'),ln=f.querySelector('.vg-m-ln');
    const x1=a.offsetLeft+a.offsetWidth,y1=a.offsetTop+a.offsetHeight/2,x2=b.offsetLeft,y2=b.offsetTop+b.offsetHeight/2;
    ln.style.left=x1+'px';ln.style.top=y1+'px';ln.style.width=Math.hypot(x2-x1,y2-y1)+'px';ln.style.transform=`rotate(${Math.atan2(y2-y1,x2-x1)}rad)`;
    const m=f.querySelector('.lqm6');m.querySelector('[data-a=na]').setAttribute('style',`left:${a.offsetLeft}px;top:${a.offsetTop}px;width:${a.offsetWidth}px;height:${a.offsetHeight}px`);
    m.querySelector('[data-a=nb]').setAttribute('style',`left:${b.offsetLeft}px;top:${b.offsetTop}px;width:${b.offsetWidth}px;height:${b.offsetHeight}px`);ln.classList.add('on');})();
  (()=>{const f=fx('sv');if(!f)return;const s=f.querySelector('.vg-m-sv'),i=f.querySelector('.vg-m-svl'),r0=f.getBoundingClientRect(),r=s.getBoundingClientRect();
    i.style.cssText=`left:${r.left-r0.left}px;top:${r.bottom-r0.top-1}px;width:${r.width}px;height:2px`;})();
  document.addEventListener('click',e=>{
    const r=e.target.closest('[data-vgmx-rm]');if(r){const on=r.getAttribute('aria-pressed')!=='true';r.setAttribute('aria-pressed',on);r.closest('figure').classList.toggle('vg-m-rmon',on);return;}
    const b=e.target.closest('[data-vgmx-act]');if(!b)return;const k=b.dataset.vgmxAct;if(ACT[k]){e.preventDefault();ACT[k]();}});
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
    {"id": "vg-splash", "nav": "스플래시", "title": "스플래시 — 앱 액체 은 그대로 + 끝에 괘선 한 줄",
     "lede": "지금 앱의 시작 장면(액체 은 방울 → 「C」 → Civilight, 1600ms → 사무소로 350ms 교차 페이드)을 한 프레임도 바꾸지 않고, 장면의 마지막 350ms 안에 "
             "은 글자 밑으로 1px 괘선 한 줄이 가운데에서 양쪽으로 그어진다(300 표준). 괘선은 장면 층 안이라 교차 페이드 때 글자와 함께 사라지고, 기다림은 늘지 않는다(합 1950 그대로). "
             "은 모양은 앱 효과 원본(WebGL — 앱 AGSL이 옮겨 온 것)을 그 시각으로 돌린 것이다. 게임 근거: 괘선 사이 알림 · 「Connecting」 · 관찰 근접 안내 · 사고 공간 프롬프트(4곳, 4판 근거 표 2절).",
     "items": [splash_live(), splash_light(), splash_rm(), splash_film()],
     "notes": SPLASH_NOTES},
    {"id": "vg-motion", "nav": "모션", "title": "모션 — 앱 값 그대로 · 더한 움직임은 괘선 하나",
     "lede": "G는 움직임 토큰을 새로 만들지 않는다. 아래 데모는 지금 앱의 길이 · 곡선 · 순서를 그대로 그리고, 그 위에 G가 얹은 겉(2단 머리 · 주 단추 육각 알약 · 괘선 알림)만 입혔다. "
             "새로 움직이는 것은 괘선 알림의 괘선이 그어지는 것(300 표준) 하나다. 시트 · 확인 창 · 메뉴 · 알림의 길이는 앱도 정하지 않은 M3 기본이라 데모는 근사로 그렸고 그렇다고 표시했다. "
             "데모마다 「다시」 · 「동작 줄이기」 · 시간 끌기, 캡션 끝에 Compose 한 줄. 동그라미 = 손가락 자리(시안 표시).",
     "pre": '<h3 style="margin-top:4px">모션 토큰 — 앱 CvMotion 그대로 + G가 더한 괘선 하나</h3>' + token_table(),
     "items": [toast_compare(), d1_sheet(), d2_dialog(), d3_menu(), d4_toast(), d5_archive_light(), d6_push(), d7_pop(), d8_press()],
     "notes": '<p class="note v4-ref"><b>앱 흐름에서 바꾸지 않은 것</b> · 보관은 ⋮ 메뉴 → 알림 「되돌리기」(밀어서 지우기 없음), 보관한 행은 움직임 없이 바로 빠짐(앱에 animateItem 없음), '
              '떠 있는 단추는 알림이 뜨면 그 위로 비켜남(M3 Scaffold), 위험 단추 자리 · 글, 원고 「새 장」은 시트 없이 바로 새 장(그래서 시트 데모는 서재 「새 프로젝트」). '
              '모양만 바꾼 곳 — 떠 있는 단추 · 시트 「만들기」 · 확인 창 주 단추(육각 알약), 알림(괘선), 위 막대 제목 위 작은 줄(2단 머리).</p>'
              '<p class="note v4-ref"><b>동작 줄이기</b> · 앱은 화면 이동을 즉시(tween(0)), 덮개는 바로 끝 값, 앱 효과는 끝 그림 또는 150 교차 페이드로 바꾼다. '
              '데모의 「동작 줄이기」도 그대로 — 시트 · 창 · 메뉴는 즉시, 알림은 투명도만, 괘선은 다 그은 선으로 나타남. 눌림 상태 층(색 바뀜)은 남는다. '
              '시스템 「애니메이션 삭제」가 켜져 있으면 처음부터 이 갈래로 돈다.</p>'},
    {"id": "vg-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과 그대로",
     "lede": "G는 효과를 바꾸지 않는다. 지금 앱 효과의 WebGL 원본(앱 AGSL이 옮겨 온 것)을 앱 먹 바탕 그대로 띄웠다 — 바탕을 다시 칠한 것도, 색 · 길이 · 켜지는 자리를 바꾼 것도 없다. "
             "효과 위 글 · 단추만 G의 겉(2단 머리 · 육각 「열기」 · 괘선 알림)이다. 무대 · 액자는 누르면 반응하고, 나머지는 아래 단추로 재생 · 「동작 줄이기」로 앱의 대체를 본다.",
     "items": [v1_hourglass(), v2_frame(), v3_melt(), v4_trans(), v5_save(), v6_seal(), v7_ribbon(), v8_link()],
     "notes": '<h3 style="margin-top:20px">켜지는 곳 · 길이 · 성능(폴드8 120Hz 기준)</h3>' + perf_table()
              + '<p class="note v4-ref"><b>잰 값과 짐작</b> · 폴드8에서 잰 값은 커버 화면 홈 무대 하나뿐이다(StageLadder.kt 20 주석). 나머지는 모두 「미측정」 — 이 페이지의 브라우저 속도는 기기 값이 아니다. '
                '120Hz 프레임 예산은 8.3ms라, 늘 도는 무대는 자동 해상도 사다리, 전환 · 순간은 짧게 한 번(앱 지금 규칙) — G는 여기에 무게를 더하지 않는다(괘선 두 줄의 clip뿐).</p>'
              + script()},
]
