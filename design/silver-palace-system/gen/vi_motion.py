"""4판 변형 I 「활자와 괘선」 — 움직임 모듈(접두사 vi-m-): 스플래시 · 모션 · 효과(VFX · 렌더링).

I는 칠한 면 · 그림 장식을 걷고 글자와 선만 남기는 변형이다. 움직임도 같다 — 앱 CvMotion은 그대로 두고, 새로 더하는 것은
「괘선이 가운데에서 양쪽으로 그어짐(300 표준)」 하나뿐이다. 쓰는 곳 셋: 시트 머리 · 괘선 알림 · 화면에 처음 들어올 때 묶음 머리.
큰 효과(앱 셰이더)는 바꾸지 않는다 — 효과 구역은 앱 효과 원본(탐정 모션 시안 WebGL = 앱 core/effects AGSL의 원본, dm.py 묶음)을
I 화면 위에서 그대로 돌려, 면 없는 화면 위에서 어떻게 보이는지만 본다. 늘 도는 장식 움직임 · 광택 · 흐림 · 안개 · 먼지 없음.

값(브리프 5 「앱 값」 — 테마 파일 lilac-raven에서 직접 읽은 값, 앞 브리프의 #1a1a1a · #9a9aa3 · #6b6b6b · #8c8c8c는 쓰지 않음):
- 어둡게 바탕 #111111 · 판 #191919 · 칸 면 #222222 · 글 #eeeeee / #b4b4b4 / #ADB0B7 · 테 #606060 · 가는 선 #3a3a3a
- 밝게 바탕 #f9f9f9 · 판 #fcfcfc · 칸 면 #f0f0f0 · 글 #202020 / #646464 / #6F727A · 테 #bbbbbb · 가는 선 #d9d9d9
- 보라 #C4B8F4 / #4B3AA6(입력 포커스 · 알림 동작 글자), 금 #C2AE98 / #76685A(즐겨찾기 별 · 쓰는 중 점만), 덮개 검정 .32

앱 코드에서 확인한 것(읽기 전용, 앱 저장소):
- CvMotion: core/designsystem Components.kt 79–88(표준 · 강조 감속 · 강조 가속 · 150 · 300 · 450 · 순간 900, 동작 줄이기면 0)
- 묶음 머리 · 가는 선: Components.kt 238–246(SectionLabel = labelLarge · onSurfaceVariant · 위 20 아래 6dp, Hairline = 1dp hairline)
- 화면 이동: app Root.kt 400–417(앞으로 1/8 밀림 + 나타남 300 강조 감속 · 나감 150 / 뒤로 들어옴 300 · 나감 1/8 + 200 강조 가속, 동작 줄이기 tween(0))
- 덮개: core/effects backdrop/Backdrop.kt 59–65(열기 200 · 닫기 150 · .32), 시트 · 메뉴 · 확인 창 = core/ui Overlays.kt 136 · 175–197 · 203–216(M3 기본 — 길이를 앱이 정하지 않음)
- 알림: feature/home Common.kt 57–68(M3 SnackbarHost, 동작 글자 보라), Library.kt 184(내보냄) · 192–193(보관 + 되돌리기, Long) · 496(시트 열고 120ms 뒤 제목 칸 포커스)
- 시작 장면: Root.kt 250–267 · 445–466 SilverSplash(1600 → onFade → 350 선형 사라짐, 강제 재생), liquid/Moments.kt 54–63(SPLASH 1600 · CROSSFADE 350 · REDUCED_FADE 150 · 끝 문턱 .92),
  app res values(-night)/themes.xml splash_bg #F9F9F9 / #111111, core/brand InkDropScene.kt 145–162(큰 연출 끔 = 먹 한 방울, 동작 줄이기 = 그리지 않음)
- 효과: liquid/Transitions.kt 36–47(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570), app LiquidNav.kt 41–79(고르는 규칙), melt/HomeMelt.kt 166 · 193 · 243(열기 1800 · 돌아오기 1500 · 낮음 960/700 · 동작 줄이기 150),
  card/DevelopFrameStage.kt 60 · 187(320ms), seal/WaxSeal.kt 57 · 72–73 · 104, feature/home LibraryLists.kt 228–238, ribbon/GoldRibbonStage.kt 33 · 69, feature/wiki Solved.kt 32–60,
  feature/scenario Editor.kt 593–640(저장 물결), feature/mindmap NodesScreen.kt 194–201 · 494–498(연결), stage/StageLadder.kt 21–28(폴드8 커버 홈 무대 실측 — 그 밖은 잰 적 없음)

효과 보기는 dm.py 묶음을 불러 이 모듈의 보기에만 진행값을 넘긴다. 같은 페이지의 다른 모듈(data-lq2 단추 · LQ2.freeze)이 내 보기를
건드리지 못하게, .vi-m 안 보기의 freeze는 이 모듈만 바꿀 수 있게 묶는다.
"""
import json

from base import ic, phone, IC
from v4_kit import top, pill, art
import dm

PREFIX = "vi-m-"
USES_DM = True

with dm.ctx() as _m:
    _HM = _m["home"]
    FB = _HM.FB
    HUE0 = _HM._hue_of("#8FB2F2")
    MARKL = dict(_m["gl"].TOK)["markL"]

INK = "--bg:#111111;--prim:#111111;--shc:#111111"   # 앱 LiqOverlay: uInk · uShc = 먹
LITE = "--bg:#F9F9F9;--prim:#111111;--shc:#111111"

IC.setdefault("vi_m_fopen", '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>')
IC.setdefault("vi_m_starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')
IC.setdefault("vi_m_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("vi_m_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vi_m_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vi_m_export", '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>')
IC.setdefault("vi_m_img", '<rect x="4" y="5" width="16" height="14" rx="1"/><circle cx="9" cy="10" r="1.6"/><path d="M5 17l5-4 3 3 2-2 4 3"/>')

# ───────────────────────── CSS ─────────────────────────
CSS = r"""
/* ═════ 변형 I · 움직임(vi-m-) ═════ 앱 lilac-raven 값 */
.pf.v4.vi-m .ph.lt{background:#F9F9F9!important}
.pf.v4.vi-m .ph.dk{background:#111111!important}
.pf.vi-m .v4-v.vi-m-v{position:absolute;inset:0;--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#ADB0B7;--v4-ln:#3a3a3a;--v4-ln2:#606060;
  --v4-pn:#191919;--v4-solid:#111111;--v4-in:#111111;--v4-row:transparent;--vi-sc:#222222;--vi-ac:#C4B8F4;--vi-gold:#C2AE98;--vi-link:#8FB2F2}
.pf.vi-m .ph.lt .v4-v.vi-m-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6F727A;--v4-ln:#d9d9d9;--v4-ln2:#bbbbbb;
  --v4-pn:#fcfcfc;--v4-solid:#F9F9F9;--v4-in:#F9F9F9;--vi-sc:#f0f0f0;--vi-ac:#4B3AA6;--vi-gold:#76685A;--vi-link:#3A4A8C}
.vi-m .scr{overflow:hidden}
/* 2단 머리 — 위 줄 자간 .08em(3단 글), 아래 줄 세리프 */
.pf.vi-m .v4-top .tt small{letter-spacing:.08em;color:var(--v4-t3)}
.pf.vi-m .v4-top .ld+.tt{border-left:0;padding-left:4px}
/* 육각 알약 — 테만(1dp). 주 = 1단 글색 테 + 굵기 700, 보조 = 테 색 테 + 400. 안쪽은 놓인 바탕 그대로 */
.pf.vi-m .v4-v .v4-pill,.pf.vi-m .ph.lt .v4-v .v4-pill{--b:var(--v4-ln2);--f:var(--v4-solid);--t:var(--v4-t1);--d:var(--v4-t3)}
.pf.vi-m .v4-v .v4-pill.pr,.pf.vi-m .ph.lt .v4-v .v4-pill.pr{--b:var(--v4-t1);--f:var(--v4-solid);--t:var(--v4-t1);--d:var(--v4-t2)}
.pf.vi-m .v4-v .v4-pill.pr>span{font-weight:700}
.pf.vi-m .v4-v .vi-m-acc{--t:var(--vi-ac)}
/* 괘선 — 1dp 가는 선. 그어짐 = scaleX 0 → 1(가운데 기준) */
.vi-m-rl{display:block;height:1px;background:var(--v4-ln);transform-origin:50% 50%}
/* 큰 가는 숫자(1단 글색) · ◆(3단 글색) */
.pf.vi-m .vi-m-num{font:200 28px/1 var(--fd);color:var(--v4-t1);font-variant-numeric:lining-nums}
.vi-m-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:2px 14px 0}
.vi-m-cnt{display:flex;gap:18px;align-items:baseline;padding:2px 2px 10px}
.vi-m-cnt>span{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2)}
.vi-m-gh{position:relative;display:flex;align-items:center;justify-content:space-between;padding:12px 2px 6px}
.vi-m-gh>.vi-m-rl{position:absolute;left:0;right:0;top:0}
.vi-m-gh b{font:400 13px/1.3 var(--fsr);color:var(--v4-t1);display:flex;align-items:center;gap:7px}
.vi-m-gh b::before{content:"";width:5px;height:5px;background:var(--v4-t3);transform:rotate(45deg);flex:none}
.vi-m-gh>span{font-size:10px;color:var(--v4-t2);display:flex;align-items:center;min-height:38px;padding-left:10px}
/* 이어 쓰기(카드 면 · 테 없음) */
.vi-m-hero{display:flex;gap:11px;padding:2px 2px 10px}
.vi-m-hero .cv{flex:none;width:52px;height:70px;line-height:0;overflow:hidden;outline:1px solid var(--v4-ln)}
.vi-m-hero .tx{min-width:0;display:flex;flex-direction:column;gap:2px}
.vi-m-hero small{font:400 9px var(--fsr);letter-spacing:.08em;color:var(--v4-t3)}
.vi-m-hero b{font:400 15px/1.3 var(--fsr);color:var(--v4-t1)}
.vi-m-hero i{font-style:normal;font-size:10px;color:var(--v4-t2);display:flex;align-items:center;gap:5px}
.vi-m-hero i.m{font-size:9.5px;color:var(--v4-t3)}
.vi-m-dot{width:5px;height:5px;border-radius:50%;background:var(--vi-gold);flex:none}
.vi-m-q{font-size:10.5px;line-height:1.5;color:var(--v4-t2);padding:0 2px 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-m-q b{font:400 10.5px var(--fsr);color:var(--v4-t1);margin-right:5px}
/* 책장 */
.vi-m-shelf{display:flex;gap:14px;padding:4px 2px 0}
.vi-m-bk{width:82px;flex:none}
.vi-m-bk .cv{display:block;width:80px;height:106px;line-height:0;overflow:hidden;outline:1px solid var(--v4-ln)}
.vi-m-bk .tl{display:flex;align-items:flex-start;gap:3px;margin-top:6px;font-size:10.5px;line-height:1.35;color:var(--v4-t1)}
.vi-m-bk .tl b{font-weight:400;flex:1;min-width:0}
.vi-m-bk .tl .st{color:var(--vi-gold);flex:none;margin-top:1px}
.vi-m-bk .mo{flex:none;width:22px;height:22px;display:grid;place-items:center;color:var(--v4-t2);margin:-3px -6px 0 0}
.vi-m-bk>i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.vi-m-fab{position:absolute;right:12px;bottom:16px;z-index:3}
.pf.vi-m .v4-toast{background:var(--v4-solid);bottom:64px;padding:5px 4px 5px 14px;transform-origin:50% 100%}
/* 괘선 알림(조정자 결정으로 세 모듈 같게): 앱 Hairline 1dp · 끝 흐림 없음 · 가운데 ◆ 5dp 3단 글색 · 글 가운데 · 「되돌리기」 앱 자리(오른쪽 보라 글) · 면 = 바탕 */
.pf.vi-m .v4-toast .rl{background:var(--v4-ln);transform-origin:50% 50%}
.pf.vi-m .v4-toast .rl::after{background:var(--v4-t3)}
.pf.vi-m .v4-toast b{font-size:11px;text-align:center}
.pf.vi-m .v4-toast:not(:has(.v4-pill)){padding:5px 14px}
.pf.vi-m .v4-toast .v4-pill,.pf.vi-m .ph.lt .v4-v .v4-toast .v4-pill{--b:transparent}
.pf.vi-m .v4-toast .v4-pill>span{padding:0 14px;color:var(--vi-ac)}
.pf.vi-m .v4-toast .v4-pill>span::before,.pf.vi-m .v4-toast .v4-pill>span::after{display:none}
/* 메뉴 · 시트(면은 시트 · 메뉴 · 입력칸에만, 그림자 없음). 메뉴 = 앱 surfaceContainer + 1dp outline 테 · 모서리 0(세 모듈 공통) */
.vi-m-menu{position:absolute;z-index:6;width:168px;padding:6px 0;background:var(--vi-sc);border:1px solid var(--v4-ln2);border-radius:0;box-shadow:none;transform-origin:100% 0}
.vi-m-menu>div{display:flex;align-items:center;gap:10px;height:38px;padding:0 14px;font-size:11px;color:var(--v4-t1)}
.vi-m-menu>div svg{color:var(--v4-t2)}
.vi-m-dim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:4;opacity:0}
.vi-m-sheet{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--vi-sc);border-radius:22px 22px 0 0;padding:8px 18px 18px;--v4-solid:var(--vi-sc)}
.vi-m-sheet .hdl{display:block;width:26px;height:3px;border-radius:2px;background:var(--v4-ln2);margin:0 auto 12px}
.vi-m-h2{text-align:center;padding-bottom:10px}
.vi-m-h2 small{display:block;font:400 9px/1.3 var(--fsr);letter-spacing:.08em;color:var(--v4-t3)}
.vi-m-h2 b{display:block;font:400 17px/1.35 var(--fsr);color:var(--v4-t1)}
.vi-m-sheet .vi-m-rl{margin:0 0 16px}
.vi-m-in{position:relative;display:flex;align-items:center;min-height:44px;border:1px solid var(--v4-ln2);border-radius:3px;padding:0 12px;font-size:11.5px;color:var(--v4-t1);box-sizing:border-box}
.vi-m-in+.vi-m-in{margin-top:13px}
.vi-m-in .lb{position:absolute;left:8px;top:-7px;padding:0 4px;font-size:9px;line-height:12px;color:var(--v4-t2);background:var(--vi-sc)}
.vi-m-in .ph0{color:var(--v4-t3)}
.vi-m-in .cur{display:inline-block;width:1px;height:14px;background:var(--vi-ac);margin-right:1px;opacity:0}
.vi-m-in.on{border-color:var(--vi-ac);box-shadow:inset 0 0 0 .6px var(--vi-ac)}.vi-m-in.on .lb{color:var(--vi-ac)}.vi-m-in.on .cur{opacity:1}
.vi-m-acts{display:flex;gap:8px;margin-top:18px}.vi-m-acts>.v4-pill{flex:1}.vi-m-acts>.v4-pill>span{width:100%;box-sizing:border-box}
/* 설정 */
.vi-m-seg{display:flex;border:1px solid var(--v4-ln2);border-radius:20px;padding:2px;margin:2px 2px 4px}
.vi-m-seg span{flex:1;height:33px;display:grid;place-items:center;font-size:11px;color:var(--v4-t2);border-radius:16px}
.vi-m-seg span.on{color:var(--v4-t1);font-weight:700;box-shadow:inset 0 0 0 1px var(--v4-ln2)}
.vi-m-th{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:2px 2px 6px}
.vi-m-th>div{border:1px solid var(--v4-ln);border-radius:8px;padding:7px;font-size:10.5px;color:var(--v4-t1)}
.vi-m-th>div.on{border:2px solid var(--v4-t1);padding:6px}
.vi-m-th .sw{display:flex;height:34px;margin-bottom:6px;border-radius:4px;overflow:hidden}
.vi-m-th .sw i{flex:1}
.vi-m-row{display:flex;align-items:center;gap:12px;min-height:50px;padding:0 2px;font-size:11.5px;color:var(--v4-t1)}
.vi-m-row .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vi-m-row .tx{flex:1;min-width:0}.vi-m-row .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-m-row .end{color:var(--v4-t2);flex:none}
/* 개요 */
.vi-m-ovh{display:flex;gap:11px;align-items:center;padding:4px 2px 10px}
.vi-m-ovh .cv{flex:none;width:82px;height:46px;line-height:0;overflow:hidden;outline:1px solid var(--v4-ln)}
.vi-m-ovh b{display:block;font:400 15px/1.3 var(--fsr);color:var(--v4-t1)}
.vi-m-ovh p{margin:2px 0 0;font-size:10px;line-height:1.45;color:var(--v4-t2)}
.vi-m-find{display:flex;align-items:center;gap:8px;height:38px;padding:0 12px;background:var(--vi-sc);border-radius:19px;font-size:10.5px;color:var(--v4-t3);margin:0 0 8px}
/* 화면 겹침(화면 이동 보기) */
.vi-m-scrn{position:absolute;inset:0;background:var(--v4-solid)}
/* 원고 · 위키 · 보드 · 서고 */
.vi-m-sv{font-size:9.5px;color:var(--v4-t2);padding:0 4px 3px;flex:none}
.vi-m-bl{display:flex;gap:10px;padding:8px 2px}
.vi-m-bl .pt{flex:none;width:36px;height:36px;border-radius:50%;overflow:hidden;line-height:0}
.vi-m-bl .tx b{display:block;font:400 11.5px/1.3 var(--fsr);color:var(--v4-t1)}
.vi-m-bl p{margin:2px 0 0;font-size:11px;line-height:1.55;color:var(--v4-t1)}
.vi-m-bl.nr p{color:var(--v4-t2);font-style:italic}
.vi-m-dh{display:flex;gap:10px;align-items:center;padding:6px 2px 10px}
.vi-m-dh b{display:block;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vi-m-dh p{margin:2px 0 0;font-size:10px;color:var(--v4-t2)}
.vi-m-ib{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;padding:8px 2px 8px 12px;border-left:2px solid #A08F7C;font-size:10.5px;color:var(--v4-t1);margin-bottom:10px}
.vi-m-ib i{font-style:normal;color:var(--v4-t3)}
.vi-m-ib .lk{color:var(--vi-link)}
.vi-m-pp{margin:0 2px 8px;font-size:11px;line-height:1.7;color:var(--v4-t1)}
.vi-m-lock{position:absolute;left:0;right:0;top:110px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px}
.vi-m-lock>b{margin-top:14px;font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vi-m-lock p{margin:8px 0 16px;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vi-m-seal{position:relative;width:139px;height:139px}
.vi-m-seal canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.vi-m-seal canvas.on{opacity:1}
.vi-m-seal .fb{position:absolute;inset:22px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#b8404f,#6d1520 70%)}
.vi-m-seal canvas.on+.fb{opacity:0}
.vi-m-note{font-size:10px;line-height:1.5;color:var(--v4-t2);margin:2px 2px 8px}
.vi-m-band{position:absolute;left:0;right:0;top:230px;height:174px;z-index:8;pointer-events:none;opacity:0;background:#111111}
.vi-m-band .st6{position:absolute;inset:0}
.vi-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.vi-m-band .st6.lqon canvas{opacity:1}
.vi-m-band .lqm6{inset:0}
.vi-m-nd{position:absolute;width:124px;box-sizing:border-box;padding:7px 10px;border:1px solid var(--v4-ln2);background:var(--v4-solid);font-size:10.5px;line-height:1.4;z-index:3;color:var(--v4-t1)}
.vi-m-nd small{display:block;font-size:9px;letter-spacing:.08em;color:var(--v4-t3)}
.vi-m-nd b{display:block;font:400 12.5px var(--fsr)}
.vi-m-ln{position:absolute;height:1px;background:var(--v4-t2);transform-origin:0 50%;z-index:2;opacity:0}
/* 사무소(무대 위 글 — 면 없음) */
.vi-m-home{position:absolute;inset:0;background:#111111}
.vi-m-home .fr{position:absolute;left:50%;top:132px;width:136px;height:182px;margin-left:-68px;padding:8px;box-sizing:border-box;border:1px solid #3a3a3a}
.vi-m-home .fr svg{display:block;width:100%;height:100%}
.vi-m-hui{position:absolute;inset:0;z-index:4;pointer-events:none;opacity:var(--uio,1);--v4-solid:#111111}
.vi-m-hui .tp{position:absolute;left:6px;right:6px;top:28px;height:40px;display:flex;justify-content:space-between;color:#eeeeee}
.vi-m-hui .tp span{width:38px;height:38px;display:grid;place-items:center}
.vi-m-hui .bt{position:absolute;left:0;right:0;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;padding:0 24px}
.vi-m-hui .bt b{font:400 17px/1.3 var(--fsr);color:#eeeeee}
.vi-m-hui .bt p{margin:0;font-size:11px;line-height:1.5;color:#b4b4b4}
.vi-m-hui .bt>i{font-style:normal;font-size:9.5px;color:#ADB0B7}
.vi-m-hui .nv{display:flex;align-items:center;gap:6px;pointer-events:auto}
.vi-m-hui .nv>span{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.vi-m-hui .dt{display:flex;gap:7px;align-items:center}
.vi-m-hui .dt i{width:5px;height:5px;border-radius:50%;background:#3a3a3a}
.vi-m-hui .dt i.on{background:#eeeeee}
.vi-m-hui .dt em{font-style:normal;font-size:11px;line-height:1;color:#ADB0B7;margin-left:2px}
.pf.vi-m .vi-m-hui .v4-pill.pr{--b:#eeeeee;--f:#111111;--t:#eeeeee;--d:#b4b4b4}
.vi-m .lqst.hm6.vi-m-stg{position:absolute;inset:0;height:auto;width:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#111111}
.vi-m .lqst.hm6.vi-m-stg .lqfb{position:absolute;inset:0;display:grid;place-items:center}
.vi-m .lqst.hm6.vi-m-stg .hmplus{display:none}
.vi-m-hit{position:absolute;left:40px;right:40px;top:110px;height:300px;z-index:5;cursor:pointer}
/* 효과 층 */
.vi-m .lqm6{position:absolute;pointer-events:none}
.vi-m .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%;transition:none}
.vi-m .lqm6 [data-a]{position:absolute;display:block}
.vi-m .lqt{position:absolute;inset:0}
.vi-m .lqt.vi-m-off{visibility:hidden}
/* 손가락 자리(시안 표시) */
.vi-m-tap{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:1.5px solid rgba(238,238,238,.7);background:rgba(238,238,238,.14);z-index:30;opacity:0;pointer-events:none}
.ph.lt .vi-m-tap{border-color:rgba(32,32,32,.55);background:rgba(32,32,32,.1)}

/* ───── 스플래시 ───── */
.vi-m .ph .sbar{z-index:14}
/* 액체 전환 아래층(trA)이 자기 쌓임 맥락을 갖게 — 위 막대(z-index)가 위층(trB) 위로 새어 나오지 않도록 */
.pf.vi-m .lqt>.trA{z-index:0}
.vi-m-spl{position:absolute;inset:0;z-index:10;background:var(--bg)}
.vi-m-spl .lqm6{inset:0}
.vi-m-sprl{position:absolute;left:50%;top:358px;width:112px;margin-left:-56px;height:1px;background:#b4b4b4;transform:scaleX(0);transform-origin:50% 50%;z-index:3}
.vi-m-spl.lt .vi-m-sprl{background:#646464}
.vi-m-filmf{width:auto}.vi-m-filmf figcaption{width:auto;max-width:900px}
.vi-m-film{display:flex;gap:10px;padding:14px;justify-content:center;background:#0c0c0c;border-radius:14px;width:max-content;max-width:100%;overflow-x:auto}
.vi-m-film .fm{display:flex;flex-direction:column;gap:5px;align-items:center}
.vi-m-film .bx{position:relative;width:100px;height:207px;overflow:hidden;border-radius:10px;background:#111;outline:1px solid rgba(238,238,238,.12)}
.vi-m-film .bx>.in{position:absolute;left:0;top:0;width:300px;height:620px;transform:scale(.3333);transform-origin:0 0}
.vi-m-film .fc{font:11px/1.35 ui-monospace,Menlo,monospace;color:#b4b4b4;text-align:center;max-width:104px}
.vi-m-film .fc b{display:block;font:400 10.5px/1.35 var(--fs);color:#eeeeee}

/* 시안 도구(앱 화면 아님) */
.vi-m-ctl{display:flex;align-items:center;gap:6px;flex-wrap:wrap;width:300px;font-size:12px;margin-top:2px}
.vi-m-ctl button{font:inherit;font-size:12px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:3px 11px;cursor:pointer}
.vi-m-ctl button.main{border-color:var(--ink)}
.vi-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.vi-m-scr{display:flex;align-items:center;gap:8px;width:300px;font-size:12px;color:var(--ink2)}
.vi-m-scr input{flex:1;accent-color:var(--ink2)}
.vi-m-scr output{font:11px ui-monospace,Menlo,monospace;min-width:54px;text-align:right}
.vi-m-say{margin:0;min-height:1.4em;font-size:11.5px;color:var(--ink2);width:300px}
.vi-m-spec{margin:4px 0 0;display:grid;grid-template-columns:auto 1fr;gap:3px 8px;font-size:11.5px;line-height:1.5;color:var(--ink2);width:300px}
.vi-m-spec dt{font-weight:600;color:var(--ink);white-space:nowrap}
.vi-m-spec dd{margin:0}
table.vi-m-tb{border-collapse:collapse;font-size:11.5px;width:300px;margin-top:4px}
table.vi-m-tb td,table.vi-m-tb th{border-top:1px solid var(--ln);padding:3px 5px;text-align:left;vertical-align:top}
table.vi-m-tb th{font-weight:600;color:var(--ink2)}
table.vi-m-tb td.ms{font:11px ui-monospace,Menlo,monospace;white-space:nowrap}
.vi-m-cx{margin:4px 0 0;font-size:11.5px;line-height:1.5;color:var(--ink2);width:300px}
.vi-m-cx code{font-size:11px;white-space:normal}
.vi-m-ref{max-width:1100px;font-size:13px;line-height:1.7}
.vi-m-ref h3{margin:22px 0 6px}
.vi-m-ref ul{padding-left:18px}
.vi-m-ref td.k{white-space:nowrap}
.vi-m-ref table.v4-t td:first-child{white-space:nowrap}
"""


# ───────────────────────── 공통 조각 ─────────────────────────
def rule(cls="", attrs=""):
    return f'<i class="vi-m-rl{" " + cls if cls else ""}" {attrs} aria-hidden="true"></i>'


def tap(x, y, n="a"):
    return f'<i class="vi-m-tap" data-n="{n}" style="left:{x}px;top:{y}px" aria-hidden="true"></i>'


def toast(text, action=None, cls=""):
    ac = pill(action) if action else ""
    return (f'<div class="v4-toast {cls}" role="status"><i class="rl t"></i><i class="rl b"></i><b>{text}</b>{ac}</div>')


def gh(title, end="", attrs=""):
    """묶음 머리 — 위 괘선 + ◆ + 세리프 이름(+ 오른쪽 앱 글)."""
    e = f'<span>{end}</span>' if end else ""
    return f'<div class="vi-m-gh">{rule(attrs=attrs)}<b>{title}</b>{e}</div>'


def fig(key, body, label, sub, runs, *, rows=(), spec=(), compose="", lt_btn=True, dflt=0, light=False, cls=""):
    """움직이는 보기 한 대 — 「다시」 · 「동작 줄이기」 · 「밝게」 · 시간 끌기 + 사양 · 단계 표 · Compose 한 줄."""
    f = phone(f'<div class="v4-v vi-m-v">{body}</div>', "ink", not light, cls=f"v4 v4g-ink vi-m {cls}".strip(), label=label, sub=sub)
    f = f.replace('<figure class="pf ', f'<figure data-vix="{key}" data-def="{dflt}" class="pf ', 1)
    b = "".join(f'<button type="button" data-vix-run="{k}"{" class=main" if i == 0 else ""}>{n}</button>' for i, (k, n) in enumerate(runs))
    b += '<button type="button" data-vix-rm aria-pressed="false">동작 줄이기</button>'
    if lt_btn:
        b += f'<button type="button" data-vix-lt aria-pressed="{"true" if light else "false"}">밝게</button>'
    dl = ('<dl class="vi-m-spec">' + "".join(f"<dt>{a}</dt><dd>{c}</dd>" for a, c in spec) + "</dl>") if spec else ""
    tb = ('<table class="vi-m-tb"><tr><th>단계</th><th>ms</th><th>곡선 · 근거</th></tr>'
          + "".join(f'<tr><td>{a}</td><td class="ms">{m}</td><td>{e}</td></tr>' for a, m, e in rows) + "</table>") if rows else ""
    cx = f'<p class="vi-m-cx">Compose: <code>{compose}</code></p>' if compose else ""
    ctl = (f'<div class="vi-m-ctl">{b}</div>'
           f'<label class="vi-m-scr"><span>시간 끌기</span><input type="range" min="0" max="1000" step="1" value="{dflt}" data-vix-scrub aria-label="시간 끌기"><output>{dflt}ms</output></label>'
           f'<p class="vi-m-say" aria-live="polite"></p>{dl}{tb}{cx}')
    return f.replace("</figure>", ctl + "</figure>")


def table(head, rows):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


# ── I 화면들(겉만 I — 화면 구성 · 글은 앱 그대로, 자세한 화면은 화면 모듈 몫) ──
def home_ui(btn_attrs=""):
    return ('<div class="vi-m-hui">'
            f'<div class="tp"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
            '<div class="bt"><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p><i>오늘 9:41</i>'
            f'<div class="nv"><span>{ic("chev", 18, 1.6, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs=btn_attrs)}<span>{ic("chevr", 18, 1.6)}</span></div>'
            '<div class="dt"><i class="on"></i><i></i><i></i><i></i><em>+</em></div></div></div>')


def home_still():
    return f'<div class="vi-m-home"><div class="fr">{art("palace", 118, 164)}</div>{home_ui()}</div>'


BOOKS = [("왕립 감찰원 기록", "어제 23:12", "archive", True), ("동쪽 회랑의 편지", "12월 14일", "letters", False)]


def book(t, d, k, fav, i):
    st = f'<span class="st">{ic("vi_m_starf", 10, 1.2)}</span>' if fav else ""
    return (f'<div class="vi-m-bk" data-b="{i}"><span class="cv">{art(k, 80, 106)}</span>'
            f'<span class="tl">{st}<b>{t}</b><span class="mo">{ic("more", 15, 1.6)}</span></span><i>{d}</i></div>')


def library(rule_attrs=""):
    return (top("서재", small="CIVILIGHT", right=("vi_m_fopen",)) + '<div class="vi-m-sc">'
            '<div class="vi-m-cnt"><span>진행 중 <b class="vi-m-num" data-c="act">3</b></span><span>보관 <b class="vi-m-num" data-c="arc">1</b></span></div>'
            f'<div class="vi-m-hero"><span class="cv">{art("palace", 52, 70)}</span><span class="tx"><small>이어 쓰기</small><b>은빛 궁전의 밤</b>'
            '<i><span class="vi-m-dot"></span>2장 · 연회 다음 날</i><i class="m">오늘 9:41 · 원고 3장 · 위키 12</i></span></div>'
            '<div class="vi-m-q"><b>에드먼드 그레이</b>식기장 열쇠는 제가 늘 지니고 있습니다.</div>'
            + pill("이어 쓰기", "pr", icon="quill", cls="wd")
            + '<div style="height:8px"></div>'
            + gh("진행 중", f'보관&nbsp;<x data-c="arc2">1</x>&nbsp;›', rule_attrs)
            + '<div class="vi-m-shelf">' + "".join(book(*b, i) for i, b in enumerate(BOOKS)) + '</div></div>'
            + pill("새 프로젝트", "pr", icon="plus", cls="vi-m-fab"))


CATS = [("pen", "원고", "장 3 · 블록 48"), ("person", "인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…"), ("flag", "국가", "아직 없음"),
        ("shield", "세력", "1개 · 왕립 감찰원"), ("pin", "장소", "2곳 · 동쪽 회랑, 식기장"), ("book", "용어", "1개 · 실버리움")]


def overview(lead="menu", lead_attrs=""):
    rows = "".join(f'<div class="vi-m-row"><span class="ico">{ic(i, 17, 1.5)}</span><span class="tx">{t}<i>{s}</i></span><span class="end">{ic("chevr", 14, 1.6)}</span></div>'
                   for i, t, s in CATS)
    return (top("은빛 궁전의 밤", small="서재", lead=lead, lead_attrs=lead_attrs).replace('</span></div>', '</span><span class="vi-m-sv">저장됨</span></div>', 1)
            + '<div class="vi-m-sc">'
            f'<div class="vi-m-ovh"><span class="cv">{art("palace", 82, 46)}</span><span><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p></span></div>'
            f'<div class="vi-m-find">{ic("search", 15, 1.5)}이 프로젝트 검색 · 이름 · 본문</div>{rows}</div>')


def settings(rule_attrs=""):
    th = ('<div class="vi-m-th"><div class="on"><span class="sw"><i style="background:#111111"></i><i style="background:#C4B8F4"></i><i style="background:#C2AE98"></i></span>탐정</div>'
          '<div><span class="sw"><i style="background:#16171f"></i><i style="background:#8FB2F2"></i><i style="background:#eeeeee"></i></span>시빌라이트 네이비</div></div>')
    return (top("설정", small="CIVILIGHT", lead="back") + '<div class="vi-m-sc">'
            + gh("밝기", attrs=rule_attrs) + '<div class="vi-m-seg"><span class="on">시스템</span><span>라이트</span><span>다크</span></div>'
            + gh("테마", attrs=rule_attrs) + th
            + pill("파일에서 테마 불러오기", icon="folder", cls="wd")
            + '<div class="vi-m-row" style="margin-top:6px"><span class="ico">' + ic("vi_m_img", 17, 1.5) + '</span><span class="tx">앱 아이콘<i>은빛 · 시작 화면도 함께</i></span><span class="end">' + ic("chevr", 14, 1.6) + '</span></div>'
            + '</div>')


def appicon():
    rows = "".join(f'<div class="vi-m-row"><span class="ico">{ic("vi_m_img", 17, 1.5)}</span><span class="tx">{t}<i>{s}</i></span></div>'
                   for t, s in (("은빛", "지금 쓰는 아이콘"), ("먹", "흑백 아이콘")))
    return top("앱 아이콘", small="설정", lead="back") + f'<div class="vi-m-sc">{rows}</div>'


# ═════════════════════════ 1. 스플래시 ═════════════════════════
def splash_layers(light=False):
    st = LITE if light else INK
    return (home_still()
            + f'<div class="vi-m-spl{" lt" if light else ""}" style="{st}"><div class="lqm6" data-mo="splash" data-grp="vi-m" style="{st}"><canvas class="lqo" aria-hidden="true"></canvas></div>'
              '<i class="vi-m-sprl" aria-hidden="true"></i></div>')


SP_ROWS = [("액체 은: 물방울 → 「C」", "0–800", "셰이더 안 강조 감속 — 앱 그대로"), ("「C」 → 「Civilight」 글자", "800–1472", "강조 감속 — 앱 그대로"),
           ("<b>(I 새)</b> 글자 아래 괘선이 가운데에서 양쪽으로", "1300–1600", "표준 300"), ("끝 그림을 둔 채 스플래시 전체가 사라짐 · 아래 사무소", "1600–1950", "선형 350 — 앱 그대로")]


def splash_live(light=False):
    lab = ("② 밝게 — 바탕 #F9F9F9(시스템 스플래시 밝게와 같은 색)" if light else
           "① 시작 장면 — 액체 은 「Civilight」 + 아래 괘선 한 줄 (합 1950, 앱 값)")
    sub = ("같은 시간표. 괘선 = 2단 글 #646464(밝게 가는 선 #d9d9d9는 #F9F9F9 위 1.3:1이라 안 보임 — 정해 주실 것). 은 반사는 앱 dark = fx.dark 규칙대로 밝은 환경." if light else
           "앱 SilverSplash(물방울 → 「C」 → Civilight, 1600) 셰이더 원본 그대로. I가 더한 것은 <strong>글자 아래 괘선 한 줄</strong>뿐 — 글자가 거의 맺힌 1300ms부터 가운데에서 양쪽으로 그어져 1600에 끝나고, "
           "스플래시와 함께 350ms 선형으로 사라진다. 이름은 셰이더 글자 하나뿐(따로 쓰는 글 없음). 길이 · 강제 재생 · 누르기로 건너뛰지 않음은 앱 그대로. 처음 그림 = 1600(끝 그림).")
    return fig("sp" + ("l" if light else ""), splash_layers(light), lab, sub, [("play", "다시")], dflt=1600, light=light, lt_btn=False,
               rows=SP_ROWS if not light else (),
               spec=[("합", "1950 — 앱 1600 + 350 그대로(괘선은 1600 안에서 끝남)"),
                     ("괘선", "1dp · 폭 142dp(글자 폭의 약 절반) · 글자 아랫선에서 약 14dp 아래 · 2단 글색 #b4b4b4 / #646464"),
                     ("동작 줄이기", "장면 없음 — 시스템 스플래시 다음 바로 사무소(Root.kt 252 · 266, fx.live 거짓). 괘선도 없음"),
                     ("폴드8", "스플래시 = 아틀라스 거리장 2D 1600ms — 미측정. 괘선은 1dp 사각 하나(비용 거의 없음, 미측정)")],
               compose=("SilverSplash 안: val k by animateFloatAsState(if (state.progress &gt;= .8125f) 1f else 0f, tween(CvMotion.Medium, easing = CvMotion.Standard)); "
                        "Hairline(Modifier.width(142.dp).graphicsLayer { scaleX = k }.offset(y = …))" if not light else ""))


def splash_rm():
    return phone('<div class="v4-v vi-m-v">' + home_still() + '</div>', "ink", True, cls="v4 v4g-ink vi-m",
                 label="③ 동작 줄이기 — 장면 없음(앱 그대로)",
                 sub="시스템 「애니메이션 삭제」면 액체 은도 괘선도 없이, 시스템 스플래시(먹 단색) 다음 바로 사무소. 「큰 연출」만 끈 경우는 지금 앱처럼 먹 한 방울(InkDropScene)이 돈다 — 그 장면엔 글자가 없어 괘선도 없다.")


FILM = [(0, "먹 위 은 방울"), (400, "방울이 「C」로"), (800, "「C」"), (1300, "글자 · 괘선 시작"), (1450, "괘선이 양쪽으로"),
        (1600, "끝 그림 · 사라지기 시작"), (1775, "반쯤 사라짐 — 아래 사무소"), (1950, "사무소")]


def splash_film():
    fr = "".join(f'<div class="fm"><div class="bx"><div class="in" data-ms="{t}">{splash_layers()}</div></div>'
                 f'<div class="fc">{t}ms<b>{cap}</b></div></div>' for t, cap in FILM)
    return (f'<figure class="pf vi-m vi-m-filmf v4 v4g-ink"><div class="vi-m-film"><div class="v4-v vi-m-v" style="position:static;display:contents">{fr}</div></div>'
            '<figcaption><b>④ 단계별 멈춘 그림 — 같은 셰이더를 그 시각에 멈춰 뽑은 여덟 장</b>'
            '<span>①과 같은 진행값을 그 시각에 고정(1/3 축소). 바탕은 시스템 스플래시 단색(#111111)과 같아 이어받는 순간 이음매가 없다(앱 그대로). 사무소 무대는 정지 그림(액자)으로 대신.</span></figcaption></figure>')


SPLASH_TABLE = [
    ("0", "—", "시스템 스플래시 = 먹 #111111 / 밝게 #F9F9F9, 아이콘 투명(themes.xml) — 그대로", "그대로"),
    ("0–1600", "1600", "액체 은 순간 효과 「스플래시」(Moments.kt SPLASH) — 셰이더 · 시간표 앱 그대로", "그리지 않음"),
    ("1300–1600", "300", "<b>(I 새)</b> 글자 아래 괘선 1dp가 가운데에서 양쪽으로 — 표준 곡선(CvMotion.Standard · Medium)", "그리지 않음"),
    ("1472", "—", "끝 문턱 .92 — 글자 완성(앱 MomentState doneAt)", "—"),
    ("1600–1950", "350", "끝 그림(글자 + 괘선)을 둔 채 스플래시 전체가 선형으로 사라지고 아래에 사무소(앱 그대로)", "—"),
    ("1950", "—", "사무소 — 무대가 돌기 시작", "바로 사무소"),
]


def splash_notes():
    return ('<div class="vi-m-ref"><h3>시간표 — 합 1950ms(앱 1600 + 350 그대로)</h3>'
            + table(("ms", "길이", "무엇이", "동작 줄이기"), SPLASH_TABLE)
            + '<p><b>왜 1300부터.</b> 괘선(300)이 1600 안에 끝나야 합이 늘지 않는다. 1472(끝 문턱)에 맞추면 128ms밖에 없어 그어지는 것이 보이지 않는다. '
              '1300은 「C」가 글자로 풀려 단어 폭이 거의 다 잡힌 때(④의 1300 그림) — 글자가 맺히는 마지막 172ms와 괘선이 겹친다. 시작 시각은 정해 주실 것.</p>'
              '<p><b>이름 두 번 금지.</b> 셰이더가 이미 「Civilight」를 그리므로 2단 머리 위 줄(「CIVILIGHT」)도, 따로 쓰는 글자도 넣지 않았다. 괘선 하나가 「글자와 선」 변형의 서명이다.</p>'
              '<p><b>안드로이드에서.</b> SilverSplash Box 안, SplashMoment 위에 Hairline 하나(폭 142dp, 글자 아래)를 두고 진행값 .8125(=1300/1600)에서 scaleX 0 → 1. '
              '사라짐은 바깥 Box의 alpha가 함께 처리한다 — 새 코드는 그 한 줄뿐이다.</p></div>')


# ═════════════════════════ 2. 모션 ═════════════════════════
TOK = [
    ("표준", "cubic-bezier(.2, 0, 0, 1)", "Components.kt 80", "—"),
    ("강조 감속", "cubic-bezier(.05, .7, .1, 1)", "Components.kt 81", "—"),
    ("강조 가속", "cubic-bezier(.3, 0, .8, .15)", "Components.kt 82", "—"),
    ("Short · Medium · Long · Moment", "150 · 300 · 450 · 900", "Components.kt 83–87", "길이 0(Cv.reducedMotion)"),
    ("화면 앞으로", "들어옴 1/8 밀림 + 나타남 300 강조 감속 · 나감 사라짐 150", "Root.kt 405–407", "tween(0) — 바로 바뀜"),
    ("화면 뒤로", "들어옴 나타남 300 · 나감 1/8 밀림 + 사라짐 200 강조 가속", "Root.kt 409–413", "tween(0)"),
    ("덮개", "검정 .32 · 열기 200 · 닫기 150 표준", "Backdrop.kt 59–65", "바로 끝 값"),
    ("시트 (근사)", "M3 ModalBottomSheet — 오름 ≈300 · 내림 ≈300 (앱이 길이를 정하지 않음)", "Overlays.kt 175–197", "M3 — 애니메이터 배율 0이면 바로"),
    ("메뉴 (근사)", "M3 DropdownMenu — 열림 ≈120 크기 .8 → 1 · 닫힘 ≈75", "Overlays.kt 203–216", "M3"),
    ("알림 (근사)", "M3 SnackbarHost — 나타남 ≈150(투명도 선형 + 크기 .8 → 1) · 사라짐 ≈75 · 머묾 Short ≈4000 / Long ≈10000", "Common.kt 57–68 · Library.kt 192", "M3"),
    ("시트 입력 포커스", "열고 120ms 뒤 제목 칸 포커스 · 글쇠판", "Library.kt 496", "그대로"),
    ("<b>I 새 · vi.rule</b>", "<b>괘선 그어짐 — 가운데에서 양쪽으로 scaleX 0 → 1, 300 표준</b>", "새 값(앱에 없음)", "바로 그어진 상태(길이 0)"),
]

RULE_USE = [
    ("시트 머리", "시트가 오르기 시작한 뒤 150 → 450에 끝(오름 ≈300과 겹침)", "시트를 열 때마다 한 번", "M1"),
    ("괘선 알림", "알림이 나타나는 순간 0 → 300(위 · 아래 두 줄 함께)", "알림마다 한 번", "M2 · M4"),
    ("묶음 머리", "화면이 들어오는 300과 같이 0 → 300 — 보이는 묶음 머리가 모두 함께(차례 두기 없음)", "그 화면에 <b>앞으로</b> 처음 들어올 때만. 뒤로 돌아오기 · 스크롤 · 다시 그리기에는 긋지 않음. 액체 전환으로 들어오면 긋지 않음(은이 걷히며 이미 그어진 선이 드러남)", "M3"),
]


def tokens_html():
    return ('<div class="vi-m-ref"><h3 style="margin-top:4px">토큰 — 앱 CvMotion 그대로 + I 새 움직임 하나</h3>'
            + table(("이름", "값", "앱 근거", "동작 줄이기(앱)"), TOK)
            + '<h3>vi.rule을 쓰는 곳 — 셋뿐</h3>' + table(("자리", "언제 · 길이", "몇 번", "보기"), RULE_USE)
            + '<p>「근사」 = 앱이 길이를 정하지 않아 Material 3 기본을 그대로 쓰는 곳. 시안은 그 근삿값으로 그렸고 앱은 바꾸지 않는다. '
              '보기의 「동작 줄이기」 단추는 앱의 끝 상태를 바로 보인다(앱은 길이 0). 시안 페이지의 body.rm 규칙은 CSS 전환을 1ms로 바꾸지만, 이 모듈의 보기는 모두 스크립트로 시각을 그리므로 영향이 없다.</p></div>')


def m_sheet():
    sh = ('<div class="vi-m-sheet"><span class="hdl"></span><div class="vi-m-h2"><small>서재</small><b>새 프로젝트</b></div>' + rule(attrs='data-r="sh"')
          + '<div class="vi-m-in" data-f="t"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
          + '<div class="vi-m-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div>'
          + '<div class="vi-m-acts">' + pill("취소", attrs='data-vix-go="close"') + pill("만들기", "pr") + '</div></div>')
    body = library() + '<div class="vi-m-dim"></div>' + sh + tap(236, 579, "a") + tap(80, 572, "b")
    return fig("sheet", body, "M1 · 서재 「새 프로젝트」 시트 — 머리 아래 괘선이 그어짐",
               "시트 오름 · 덮개 · 포커스 시각은 앱 그대로(시트는 M3 기본 — 근사). I가 더한 것: 2단 머리(서재 / 새 프로젝트) 아래 괘선이 시트가 오르는 도중 150ms에 시작해 450ms에 다 그어짐. "
               "시트 면 = 칸 면 #222222 / #f0f0f0(I에서 면을 쓰는 몇 안 되는 자리), 주 단추 「만들기」 = 테 1dp + 굵게.",
               [("open", "열기"), ("close", "닫기")], dflt=330,
               rows=[("덮개 .32", "0–200", "표준 — Backdrop.kt"), ("시트 오름", "0–300", "M3 기본(근사)"), ("제목 칸 포커스 · 커서", "120", "Library.kt 496"),
                     ("<b>머리 괘선</b>", "150–450", "표준 300 (I 새)"), ("닫기: 시트 내림 · 덮개", "0–300 · 0–150", "M3(근사) · 표준")],
               spec=[("다음 동작까지", "120 — 포커스 뒤 바로 쓸 수 있음(앱 그대로). 괘선은 손을 막지 않음"),
                     ("동작 줄이기", "앱: 시트 · 덮개 바로, 괘선 바로 그어진 상태"),
                     ("닫을 때", "괘선은 따로 움직이지 않고 시트와 함께 내려감")],
               compose="var drawn by remember { mutableStateOf(false) }; LaunchedEffect(Unit) { delay(150); drawn = true }; "
                       "val k by animateFloatAsState(if (drawn) 1f else 0f, tween(if (Cv.reducedMotion) 0 else CvMotion.Medium, easing = CvMotion.Standard)); Hairline(Modifier.graphicsLayer { scaleX = k })")


def m_toast():
    body = library() + toast("파일로 내보냈어요", cls="vi-m-t") + tap(150, 300, "a")
    return fig("toast", body, "M2 · 괘선 알림 — 위 · 아래 두 줄이 가운데에서 양쪽으로",
               "앱 알림 띠(칸 면 · 둥근 14dp)를 I에서는 바탕색 판 + 위 · 아래 괘선(앱 Hairline 1dp, 끝 흐림 없음, 가운데 ◆ 5dp 3단 글색)으로, 글은 가운데 · 「되돌리기」는 앱 자리(오른쪽 보라 글). 나타남 · 사라짐 · 머묾은 M3 SnackbarHost 그대로(근사). "
               "괘선만 300 동안 그어진다 — 글은 M3 나타남(150)과 함께 보여 읽기를 기다리게 하지 않는다. 글: 서재 「파일로 내보냈어요」(Library.kt 184).",
               [("in", "나타남"), ("out", "사라짐")], dflt=180,
               rows=[("투명도 0 → 1 · 크기 .8 → 1", "0–150", "선형 · FastOutSlowIn — M3(근사)"), ("<b>위 · 아래 괘선</b>", "0–300", "표준 300 (I 새)"),
                     ("머묾(Short)", "≈4000", "M3(근사)"), ("사라짐: 투명도 · 크기 .8", "0–75", "M3(근사)")],
               spec=[("다음 동작까지", "0 — 알림은 손을 막지 않음"), ("동작 줄이기", "앱: 바로 보임 · 바로 그어진 상태"),
                     ("괘선 색", "앱 Hairline #3a3a3a / #d9d9d9 그대로(세 모듈 공통) — 판 끝은 괘선 · ◆로 읽힘, 대비 1.66 / 1.34 : 1은 아래 검토 표")],
               compose="CvSnackbarHost 안 Snackbar 대신 Column { RuleLine(k); Row { Text; TextButton(color = Cv.colors.accent) }; RuleLine(k) } — k는 M1과 같은 animateFloatAsState")


def m_entry():
    body = (f'<div class="vi-m-scrn" data-s="a">{library()}</div>'
            f'<div class="vi-m-scrn" data-s="b">{settings(rule_attrs="data-r=gh")}</div>'
            f'<div class="vi-m-scrn" data-s="c">{appicon()}</div>' + tap(26, 50, "b"))
    return fig("entry", body, "M3 · 화면에 들어올 때 묶음 머리 괘선 — 설정",
               "서재 패널 › 설정(Material 기본 이동 — LiquidNav 목록 밖). 화면이 1/8 밀려 들어오는 300 동안 보이는 묶음 머리(밝기 · 테마) 위 괘선 둘이 함께 그어진다 — 화면이 멈춘 뒤 움직이는 것이 없도록 들어옴과 같은 길이 · 차례 두기 없음. "
               "「돌아옴」 = 앱 아이콘 화면에서 ← 로 돌아올 때 — 이미 본 화면이라 긋지 않는다. 설정 화면 모양은 화면 모듈 몫, 여기선 괘선만.",
               [("enter", "들어옴"), ("back", "돌아옴")], dflt=170,
               rows=[("설정 들어옴: 1/8 밀림 + 나타남", "0–300", "강조 감속 · Root.kt 405"), ("서재 나감: 사라짐", "0–150", "Root.kt 407"),
                     ("<b>묶음 머리 괘선 둘(함께)</b>", "0–300", "표준 300 (I 새)"), ("돌아옴: 설정 나타남 · 앱 아이콘 1/8 + 사라짐", "0–300 · 0–200", "Root.kt 409–413 — 괘선 없음")],
               spec=[("다음 동작까지", "0 — 앱 그대로(화면 전환 중에도 누를 수 있음)"), ("한 번에 그어지는 수", "보이는 묶음 머리만 — 이 화면 2(정보는 아래라 안 보임 · 스크롤해도 긋지 않음)"),
                     ("동작 줄이기", "앱: 화면 바로 바뀜(tween(0)), 괘선 처음부터 그어진 상태")],
               compose="SectionLabel 위 Hairline에 rememberSaveable { mutableStateOf(false) } 한 번 켜기 — 돌아올 때는 저장된 값이 참이라 다시 긋지 않음")


def m_arch():
    menu = ('<div class="vi-m-menu" style="right:30px;top:430px">'
            + "".join(f'<div data-mi="{k}">{ic(i, 16, 1.5)}{t}</div>' for k, i, t in
                      (("fav", "vi_m_staro", "즐겨찾기에 추가"), ("ren", "vi_m_edit", "이름 · 소개 수정"), ("exp", "vi_m_export", "파일로 내보내기"), ("arc", "vi_m_arch", "보관")))
            + '</div>')
    body = library() + menu + toast("「동쪽 회랑의 편지」를 보관했어요", "되돌리기", cls="vi-m-t") + tap(196, 440, "a") + tap(190, 569, "b") + tap(252, 544, "c")
    return fig("arch", body, "M4 · 보관 → 괘선 알림 → 되돌리기 (앱 흐름 그대로)",
               "⋮ → 메뉴(M3, 근사) → 「보관」 → 책이 책장에서 바로 빠지고(앱은 목록 움직임 없음) 숫자가 바뀜 → 괘선 알림 「…을 보관했어요」 + 보라 「되돌리기」(Long). "
               "「되돌리기」를 누르면 알림이 사라지고 책이 제자리에. I가 더한 움직임은 알림 괘선 하나 — 책 빠짐에 새 효과를 넣지 않았다.",
               [("arch", "보관"), ("undo", "되돌리기")], dflt=700,
               rows=[("⋮ 누름 → 메뉴 열림", "0–120", "M3(근사)"), ("「보관」 누름 → 메뉴 닫힘", "450–525", "M3(근사)"), ("책 빠짐 · 숫자 3→2 · 1→2", "450", "바로 — 앱 그대로"),
                     ("알림 나타남", "500–650", "M3(근사)"), ("<b>알림 괘선</b>", "500–800", "표준 300 (I 새)"), ("되돌리기: 알림 사라짐 → 책 돌아옴", "0–75 → 75", "M3(근사) · 바로")],
               spec=[("다음 동작까지", "0 — 「되돌리기」는 알림이 보이는 순간부터 누를 수 있음(Long ≈10초)"), ("동작 줄이기", "앱: 메뉴 · 알림 바로, 괘선 바로 그어진 상태"),
                     ("흐름", "밀어서 지우기 없음 · 위험 단추 없음 · 되돌리기 자리(알림 오른쪽) 앱 그대로")],
               compose="Library.kt 192 showSnackbar(…, actionLabel = \"되돌리기\", duration = Long) 그대로 — 바뀌는 것은 CvSnackbarHost 모양(M2)뿐")


def m_nav():
    body = (f'<div class="vi-m-scrn" data-s="a">{library()}</div>'
            f'<div class="vi-m-scrn" data-s="b">{overview(lead="back")}</div>' + tap(80, 345, "a") + tap(26, 50, "b"))
    return fig("nav", body, "M5 · 화면 이동 — 서재 → 개요 → ← (Material 기본, 앱 값)",
               "서재에서 책을 누르면 개요가 1/8 밀려 들어오고(300 강조 감속) 서재는 150에 사라짐. ← 는 개요가 1/8 밀려 나가며 200에 사라지고 서재가 300에 나타남. "
               "개요에는 묶음 머리가 없어 괘선이 그어지지 않는다 — vi.rule은 앱에 묶음 머리(SectionLabel)가 있는 화면에서만. "
               "같은 높이 패널 이동(수은 막) · 장 넘기기(물결) · 사무소 「열기」(녹는 전환)는 다음 구역에서 앱 셰이더로.",
               [("push", "앞으로"), ("pop", "뒤로")], dflt=120,
               rows=[("개요 들어옴: 1/8 밀림 + 나타남", "0–300", "강조 감속 · Root.kt 405"), ("서재 나감: 사라짐", "0–150", "Root.kt 407"),
                     ("뒤로: 서재 나타남", "0–300", "Root.kt 411"), ("뒤로: 개요 1/8 밀림 + 사라짐", "0–200", "강조 가속 · Root.kt 412")],
               spec=[("다음 동작까지", "0 — 앱 그대로"), ("동작 줄이기", "앱: tween(0) — 바로 바뀜"), ("I가 바꾼 것", "없음(겉만 I 화면)")],
               compose="NavDisplay transitionSpec — 바뀌는 것 없음")


# ═════════════════════════ 3. 효과 · VFX ═════════════════════════
def _stage():
    return (f'<div class="lqst hm6 fb vi-m-stg" data-bud="160000" data-lit="1" data-hue="{HUE0}" data-cmode="ga" data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6">'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="빛나는 수정 모래시계 · 현상 액자"></canvas>'
            '<canvas class="cardcv" aria-hidden="true"></canvas></div>')


def _chapter(no, title, blocks):
    rows = "".join((f'<div class="vi-m-bl nr"><p>{t}</p></div>' if not n else
                    f'<div class="vi-m-bl"><span class="pt">{art(k, 36, 36)}</span><span class="tx"><b>{n}</b><p>{t}</p></span></div>') for k, n, t in blocks)
    return (top(title, small="원고", lead="back", right=("more",)).replace('<span class="ib">', '<span class="vi-m-sv">저장됨</span><span class="ib">', 1)
            + f'<div class="vi-m-sc" style="padding-top:8px">{rows}</div>')


def v_home():
    host = (f'<div class="lqt" data-tr="hmopen" style="{INK}"><div class="trL trA" style="background:#111111">{_stage()}'
            '<div class="vi-m-hit" data-vix-nudge role="button" aria-label="무대 누르기"></div>' + home_ui('data-vix-go="open"') + '</div>'
            f'<div class="trL trB">{overview(lead_attrs="data-vix-go=close")}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    return fig("home", host, "Ⓐ 사무소 — 모래시계 무대 · 현상 액자 · 「열기」 녹는 전환 (앱 그대로)",
               "앱 3D 무대 원본. 처음 그림은 녹는 모습이 잘 보이게 모래시계 보기(앱 처음 값은 현상 액자 — 「액자로」). 액자 누르기 = 320ms 3.5% 눌림 + 무지개 띠 한 번, 모래시계 누르기 = 기울었다 돌아옴. "
               "「열기」 = 무대가 녹아 화면을 덮고 끝이 말리며 올라가 개요(1800), 개요 ← = 거꾸로 1500. "
               "<strong>면 없는 I 위에서</strong>: 아래 글 · 단추에 판이 없어 무대가 화면의 유일한 덩어리 — 무대가 더 또렷하고, 녹기 시작하면 글이 함께 옅어져(앱 그대로) 덮개 없이 은만 남는다.",
               [("open", "열기 1800"), ("close", "돌아오기 1500"), ("toHg", "모래시계로"), ("toFr", "액자로"), ("nudge", "누르기")], dflt=1150, lt_btn=False,
               rows=[("열기 ① 녹아 처지고 흘러내림", "0–850", "smootherstep"), ("열기 ② 웅덩이가 화면을 덮음 · 너울", "700–1510", "smootherstep"),
                     ("열기 ③ 끝이 말리며 올라감 → 개요", "1400–1800", "대칭"), ("보기 바꿈: 녹기 → 퍼짐 → 굳음", "1000 / 800", "셰이더 안")],
               spec=[("쓰는 곳", "사무소 — 처음 보기 · 「열기」(Home.kt 250–262 · 402–405)"), ("길이", "열기 1800 · 돌아오기 1500 · 품질 낮음 960 / 700(HomeMelt.kt 193) · 누름 320"),
                     ("동작 줄이기", "무대 정지 그림, 열기 · 돌아오기 = 그리지 않고 150 뒤 끝(HomeMelt.kt 243)"),
                     ("폴드8", "<b>실측</b>(커버 · 홈 무대): 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19 → 해상도 사다리 1.34 → 1.0 → 0.8 → 0.67, 넘치면 30fps까지(StageLadder.kt 21–28). 녹는 전환 · 펼친 화면 · 120Hz는 미측정"),
                     ("늘 도는 것", "무대의 느린 움직임은 앱 무대 그대로(I가 더한 것 아님 · 동작 줄이기면 멈춤)")],
               compose="HomeStage · HomeOpenMelt — 바뀌는 것 없음")


def v_wave():
    c2 = _chapter(2, "연회 다음 날", [("butler", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), (None, "", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."),
                                    ("detective", "리안", "자물쇠는 처음부터 잠겨 있었군요.")])
    c3 = _chapter(3, "동쪽 회랑", [(None, "", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("detective", "리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")])
    rows = "".join(f'<div class="vi-m-row"><span class="tx">{t}<i>{s}</i></span><span class="end">{ic("more", 15, 1.6)}</span></div>'
                   for t, s in (("1장 · 연회가 끝난 밤", "블록 14 · 마지막: 왕비가 잔을 내려놓았다."), ("2장 · 연회 다음 날", "블록 9 · 마지막: 자물쇠는 처음부터…"),
                                ("3장 · 동쪽 회랑", "블록 6 · 마지막: 은은 실버리움처럼…")))
    ms = top("원고", small="은빛 궁전의 밤") + f'<div class="vi-m-sc" style="padding-top:6px">{gh("장", attrs="data-r=x")}{rows}</div>'
    wave = f'<div class="lqt vi-m-wv" data-tr="wave" style="{INK}"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    veil = f'<div class="lqt vi-m-sw vi-m-off" data-tr="sweep" style="{INK}"><div class="trL trA">{overview()}</div><div class="trL trB">{ms}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return fig("wave", wave + veil, "Ⓑ 원고 — 장 넘기기 물결 · 패널 이동 수은 막 (앱 그대로)",
               "앱 고르는 규칙 그대로(LiquidNav.kt 41–79): 같은 프로젝트 장 → 장 = 물결(쓸고 들어옴 345 → 덮고 너울 135 → 밀려 올라가며 다음 장 480), "
               "개요 · 원고 · 추리 보드 · 위키 사이 패널 이동 = 수은 막(760, 반대 방향 570). "
               "<strong>면 없는 I 위에서</strong>: 물결 · 막의 앞끝이 가로 띠라 I의 가로 괘선과 방향이 같다 — 막이 지나간 자리에 괘선이 이어 나타나 한 결로 읽힌다. 액체로 들어온 화면은 묶음 머리 괘선을 다시 긋지 않는다(원고의 「장」 괘선은 이미 그어진 채 드러남).",
               [("wave", "물결 2장 → 3장"), ("waveb", "물결 거꾸로"), ("sweep", "수은 막 개요 → 원고")], dflt=700, lt_btn=True,
               rows=[("물결 ① 쓸고 들어옴", "0–345", "대칭"), ("물결 ② 가득 덮고 너울", "345–480", "—"), ("물결 ③ 밀려 올라가며 다음 장", "480–960", "대칭"),
                     ("수은 막 — 아래에서 은 띠가 쓸고 올라감", "760 / 570", "대칭")],
               spec=[("쓰는 곳", "원고 장 → 장 · 프로젝트 패널 · 서재 패널의 같은 높이 이동"), ("길이", "물결 960 / 700 · 수은 막 760 / 570(Transitions.kt 43–47)"),
                     ("동작 줄이기", "앱: 액체 전환을 쓰지 않고 기본 전환 → 동작 줄이기라 tween(0), 바로 바뀜(LiquidNav.kt 47 · Root.kt 405)"),
                     ("폴드8", "2D 거리장 전체 화면 한 번, 도는 동안 전환 주사율 — 미측정")],
               compose="LiquidTransition(kind = PageWave | MercuryVeil, dark = fx.dark) — 바뀌는 것 없음")


def v_save():
    tb = ('<div class="v4-top"><span class="ld">' + ic("back", 18, 1.5) + '</span><span class="tt"><small>원고</small><b>연회 다음 날</b></span>'
          '<span class="vi-m-sv" data-sv>저장됨</span><span class="ib">' + ic("more", 18, 1.5) + '</span></div>')
    bl = "".join(f'<div class="vi-m-bl"><span class="pt">{art(k, 36, 36)}</span><span class="tx"><b>{n}</b><p>{t}</p></span></div>'
                 for k, n, t in (("butler", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), ("detective", "리안", "자물쇠는 처음부터 잠겨 있었군요.")))
    mo = (f'<div class="lqm6 vi-m-svm" data-mo="save" data-grp="vi-m" style="left:0;right:0;top:0;height:140px;{INK}">'
          '<i data-a="line"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    return fig("save", tb + f'<div class="vi-m-sc" style="padding-top:10px">{bl}</div>' + mo, "Ⓒ 원고 — 저장 물결 (앱 그대로)",
               "앱 그대로: 저장이 끝난 순간 은 방울이 떨어져(강조 가속) 「저장됨」 밑선에 닿아 퍼짐(강조 감속). "
               "<strong>면 없는 I 위에서</strong>: I 위 막대는 띠 · 밑줄이 없어(2단 머리만) 은 밑선이 그 자리의 유일한 선 — 괘선(1dp)보다 굵은 은 선이 900ms 동안 또렷이 보였다 사라지고, 괘선과 헷갈리지 않는다.",
               [("play", "저장 900")], dflt=380, lt_btn=True,
               rows=[("은 방울이 떨어짐", "0–378", "강조 가속"), ("「저장됨」 밑선에 닿아 번짐", "378–900", "강조 감속"), ("끝 문턱(저장됨 보임)", "720", "—")],
               spec=[("쓰는 곳", "원고 편집 위 막대 — 저장이 끝날 때마다(Editor.kt 593–597, 재생 중이면 건너뜀)"), ("길이", "900(Moments.kt SAVE)"),
                     ("동작 줄이기", "「저장됨」 글자만(앱 그대로 — 부르지 않음)"), ("폴드8", "위 막대 높이만 그리는 작은 2D — 미측정")],
               compose="SaveMoment(line, state, dark = bg.luminance() &lt; .5f) — 바뀌는 것 없음")


def v_vault():
    lock = (top("기밀 서고", small="CIVILIGHT") + '<div class="vi-m-lock">'
            '<div class="vi-m-seal"><canvas class="vi-m-sealcv" aria-hidden="true"></canvas><i class="fb"></i></div>'
            '<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            + pill("열기", "pr", icon="unlock", attrs='data-vix-go="open"') + '</div>')
    inside = (top("기밀 서고", small="CIVILIGHT", right=("lock",)) + '<div class="vi-m-sc" style="padding-top:8px">'
              '<p class="vi-m-note">잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</p>'
              + "".join(f'<div class="vi-m-row"><span class="ico">{ic(i, 17, 1.5)}</span><span class="tx">{t}<i>{s}</i></span></div>'
                        for i, t, s in (("vault", "은빛 궁전의 밤 · 외전", "1장까지 · 어제"), ("scroll", "에일라 왕국 연대기", "초고 B · 12월 3일"))) + '</div>')
    host = (f'<div class="lqt tr-sun" data-tr="sun" style="{INK}"><div class="trL trA">{lock}</div><div class="trL trB">{inside}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    return fig("vault", host, "Ⓓ 기밀 서고 — 밀랍 봉인 → 검은 태양 (앱 그대로)",
               "앱 순서 그대로: 인증 → 봉인에 금이 가고 조각이 밀려남(1100) → 검은 태양 문이 열림(900) → 안. 잠글 때: 문이 닫힘(650) → 봉인이 붓고 눌려 굳음(1500). 밀랍 진홍은 사용자 결정 색. 인증 창은 생략. "
               "<strong>면 없는 I 위에서</strong>: 화면에 칠한 것이 봉인 하나뿐이라 진홍 원이 가장 센 덩어리가 된다 — I의 「면 없음」과 맞서지만 앱 결정 색이라 그대로 두고 검토 표에 적었다.",
               [("open", "풀기"), ("lock", "잠그기")], dflt=700, lt_btn=False,
               rows=[("봉인 풀기 — 금 · 조각", "0–1100", "셰이더 안"), ("검은 태양 열림", "1100–2000", "강조 감속 · 대칭"),
                     ("잠그기: 문 닫힘", "0–650", "대칭"), ("봉인 붓기 · 누름 · 굳음", "650–2150", "셰이더 안")],
               spec=[("쓰는 곳", "서재 패널 › 기밀 서고(LibraryLists.kt 228–238)"), ("길이", "풀기 1100 + 900 · 잠그기 650 + 1500(WaxSeal.kt 72–73 · Transitions.kt 45)"),
                     ("동작 줄이기", "봉인 끝 그림으로 바로(WaxSeal.kt 104), 문은 그리지 않음"), ("폴드8", "봉인 = 176dp 원 셰이더(끝나면 정지) · 문 = 전체 화면 2D 한 번 — 미측정")],
               compose="WaxSeal → LiquidTransitionHost(BlackSun) — 바뀌는 것 없음")


def v_solve():
    doc = (top("은 식기 도난", small="위키 · 사건", lead="back", right=("vi_m_starf", "lock", "more")).replace('<span class="ib">', '<span class="ib" style="color:var(--vi-gold)">', 1)
           + '<div class="vi-m-sc">'
           f'<div class="vi-m-dh"><span style="display:grid;place-items:center;width:40px;color:var(--v4-t2)">{ic("event", 26, 1.2)}</span><div><b>은 식기 도난</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p></div></div>'
           '<div class="vi-m-ib"><i>때</i><span>에일라 력 1872 · 연회 다음 날 아침</span><i>장소</i><span><span class="lk">식기장</span> · 동쪽 회랑</span></div>'
           '<p class="vi-m-pp">연회가 끝난 다음 날 아침, 식기장에서 선왕의 은 식기 넷이 사라졌다. 자물쇠는 잠겨 있었고 열쇠는 집사의 허리춤에 있었다.</p>'
           '<p class="vi-m-pp">동쪽 회랑 바닥의 은빛 얼룩은 실버리움이었다.</p></div>')
    bnd = ('<div class="vi-m-band" aria-hidden="true"><div class="st6" data-st6="rib" data-bud="80000"><canvas aria-hidden="true"></canvas></div>'
           f'<div class="lqm6" data-mo="solve" data-grp="vi-m" style="{INK}"><i data-a="na" style="left:14%;top:50%;width:1px;height:1px"></i><i data-a="nb" style="left:86%;top:50%;width:1px;height:1px"></i>'
           '<canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    t = toast("「은 식기 도난」을 보관했어요", "되돌리기", cls="vi-m-t")
    return fig("solve", doc + bnd + t, "Ⓔ 위키 — 사건 문서 보관 = 금 리본 + 해결 줄기 (앱 그대로)",
               "앱 그대로: 사건 분류 문서를 ⋮ › 보관하면 문서 가운데 220dp 띠에 금 액체 리본이 감기고(1800) 띠 가운데 은 줄기 둘이 자라 맞붙음(900) → 띠가 사라짐(350). 띠를 누르면 바로 닫힘. 금 리본 = 사용자 결정 색. "
               "<strong>면 없는 I 위에서</strong>: 띠(먹 고정)가 문서 위에 놓이는 유일한 판이라 위 · 아래 끝이 곧 가로 경계가 된다 — 괘선과 같은 결이라 따로 테를 두지 않았다. 아래 괘선 알림은 띠와 함께 나온다(M2).",
               [("solve", "보관(사건 해결)")], dflt=1000, lt_btn=False,
               rows=[("띠가 나타남", "0–120", "선형"), ("해결 — 은 줄기 둘이 맞붙음", "0–900", "강조 감속"), ("금 리본이 감김(3D)", "0–1800", "강조 감속"),
                     ("띠가 사라짐", "1800–2150", "강조 가속"), ("괘선 알림 「…을 보관했어요」(괘선 300)", "200–500", "표준")],
               spec=[("쓰는 곳", "위키 › 사건 문서 ⋮ › 보관(Solved.kt 32–60 · PageDetailScreen.kt 525)"), ("길이", "리본 1800 + 사라짐 350 · 줄기 900"),
                     ("동작 줄이기", "띠 없이 알림만(앱 그대로 — 부르지 않음)"), ("폴드8", "220dp 띠 안 3D 레이마칭 1.8초 · 리본 무대 예산 30만 px — 미측정")],
               compose="CaseSolvedBand(fx, onDone) — 바뀌는 것 없음")


def v_link():
    a = '<div class="vi-m-nd" style="left:16px;top:190px" data-n="a"><small>인물</small><b>에드먼드 그레이</b>연회장 집사</div>'
    b = '<div class="vi-m-nd" style="left:160px;top:320px" data-n="b"><small>장소</small><b>식기장</b>은 식기 보관장</div>'
    mo = f'<div class="lqm6" data-mo="link" data-grp="vi-m" style="inset:0;{INK}"><i data-a="na"></i><i data-a="nb"></i><canvas class="lqo" aria-hidden="true"></canvas></div>'
    body = top("추리 보드", small="은빛 궁전의 밤", right=("list",)) + a + b + '<i class="vi-m-ln" aria-hidden="true"></i>' + mo
    return fig("link", body, "Ⓕ 추리 보드 — 연결 은 줄 900 (앱 그대로)",
               "앱 그대로: 두 카드를 이으면 앞 카드에서 은 줄이 뻗어 뒤 카드에 닿고(강조 감속) 방울 하나가 줄을 따라 건너감. done(630)에 보드의 진짜 연결선이 보이고 관계 시트가 열림. 카드 모양은 추리 보드 화면 몫 — 여기선 자리만. "
               "<strong>면 없는 I 위에서</strong>: 카드가 1dp 테뿐이라 900ms 동안은 은 줄(약 3.5dp)이 카드보다 굵게 읽힌다 — 끝나면 1dp 연결선으로 돌아와 카드 테와 굵기가 맞는다.",
               [("play", "잇기 900")], dflt=400, lt_btn=True,
               rows=[("은 줄이 앞 카드에서 자라 닿음", "0–495", "강조 감속"), ("방울이 줄을 따라 건너감", "450–900", "강조 감속"), ("done — 연결선 · 관계 시트", "630", "바로")],
               spec=[("쓰는 곳", "추리 보드 노드 › 연결 → 다른 노드(NodesScreen.kt 194–201 · 494–498)"), ("길이", "900(Moments.kt LINK) · 끝 문턱 .7"),
                     ("동작 줄이기", "앱: 부르지 않음(fx.live 거짓) — 연결선이 바로"), ("폴드8", "줄 둘레만 그리는 2D — 미측정")],
               compose="LinkMoment(from, to, state, thickness = fx.link, dark = fx.dark) — 바뀌는 것 없음")


PERF = [
    ("모래시계 무대 · 현상 액자", "사무소", "늘(앱 무대) · 누름 320", "<b>실측</b> 커버 홈 무대 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19. 펼친 화면 · 120Hz 미측정", "무대가 유일한 덩어리 — 더 또렷"),
    ("녹는 전환", "사무소 「열기」 · 돌아오기", "1800 / 1500", "미측정", "덮개 없이 은만 — 글은 앱처럼 함께 옅어짐"),
    ("물결 · 수은 막", "장 → 장 · 패널 같은 높이 이동", "960 / 700 · 760 / 570", "미측정", "가로 띠 = 괘선과 같은 방향, 지나간 자리에 괘선이 이어짐"),
    ("저장 물결", "원고 저장 끝", "900", "미측정", "위 막대에 다른 선이 없어 은 밑선이 또렷 — 괘선과 안 헷갈림"),
    ("밀랍 봉인 · 검은 태양", "기밀 서고", "1100 + 900 · 650 + 1500", "미측정", "진홍 원이 화면 유일한 칠 — 가장 셈(앱 결정 색)"),
    ("금 리본 · 해결 줄기", "위키 사건 문서 보관", "1800 + 350 · 900", "미측정", "먹 띠가 유일한 판 — 띠 끝이 가로 경계"),
    ("연결 은 줄", "추리 보드 연결", "900", "미측정", "줄이 1dp 카드 테보다 굵게 보였다가 1dp 선으로"),
]


def perf_html():
    return table(("효과", "쓰는 곳", "길이 ms", "폴드8", "면 없는 I 위에서"), PERF)


REVIEW = [
    ("사용성", "누르는 순서 · 항목 · 글 · 위험 단추 자리", "앱 그대로", "움직임은 모두 덧그림 — vi.rule은 손을 막지 않고, 보관 · 되돌리기 · 시트 흐름 · 글은 앱 그대로"),
    ("사용성", "기다림(다음 동작까지)", "늘지 않음", "괘선 300은 시트 오름 · 알림 나타남 · 화면 들어옴과 겹쳐 끝남(시트 450 = CvMotion.Long). 스플래시 합 1950 그대로"),
    ("사용성", "크기(잰 값, 300 틀)", "주의 한 곳(앱 값)", "알약 38 · 메뉴 줄 38 · 목록 줄 50 · 묶음 머리 「보관 1 ›」 38 · 입력칸 44 · 찾기 칸 38 · 고르기 막대 칸 33(앱 42dp). 책 ⋮ 그림 22(앱 28dp — 누르는 자리 48dp). 글 최소 9px(2단 머리 위 줄 · 보조)"),
    ("사용성", "대비(계산)", "주의 셋(앱 값)", "어둡게 1단 16.3 · 2단 9.1 · 3단 8.7 · 칸 면 위 3단 7.3 · 보라 10.4 : 1. 밝게 1단 15.5 · 2단 5.6 · 3단 4.57 · <strong>칸 면 위 3단 4.22</strong>(시트 자리표시 글). 보조 단추 테: 어둡게 3.0 · <strong>시트 위 2.53</strong> · <strong>밝게 #bbbbbb 1.82</strong>. 괘선(누르는 것 아님) 1.66 / 1.34"),
    ("사용성", "테만 있는 주 단추가 눈에 띄는가", "맞음(어둡게) · 주의(밝게)", "주 = 1단 글색 테(16.3 / 15.5 : 1) + 굵기 700, 보조 = 테 색(3.0 / 1.82 : 1) + 400. 밝게에서는 보조 단추 테가 옅어 「취소」가 단추로 덜 읽힘 — 앱 outline 값이라 고치지 않음"),
    ("사용성", "동작 줄이기", "맞음", "보기마다 단추. 앱: 작은 움직임 · 화면 이동 = 길이 0, 괘선 = 바로 그어진 상태, 큰 효과 = 앱 규칙(부르지 않음 · 끝 그림 · 150), 스플래시 = 장면 없음"),
    ("난잡함", "한 화면 괘선 수(셈)", "최대 3", "서재 1(묶음 머리) · 서재 + 알림 3 · 서재 + 시트 2 · 설정 2 · 개요 0 · 원고 목록 1 · 스플래시 1. 목록 줄마다 선을 긋지 않아 줄무늬 없음"),
    ("난잡함", "한 순간에 움직이는 괘선", "최대 2", "알림 위 · 아래(함께) 또는 설정 묶음 머리 둘(함께). 차례 두기 없음"),
    ("난잡함", "늘 도는 장식 움직임", "없음", "사무소 무대의 느린 움직임은 앱 그대로(동작 줄이기면 멈춤)"),
    ("난잡함", "새 큰 효과 · 광택 · 흐림 · 안개 · 먼지", "없음", "효과 구역은 앱 셰이더 원본만, 덮개는 .32 흐림 없이"),
    ("난잡함", "색(한 화면)", "맞음", "보라 = 알림 「되돌리기」 · 입력 포커스, 금 = 즐겨찾기 별 · 쓰는 중 점, 링크 = 인포박스 링크. 남청 · 금 테 · 붓질 띠 없음"),
]


def review_html():
    h = "<tr><th>갈래</th><th>항목</th><th>결과</th><th>비고</th></tr>"
    return ('<div class="vi-m-ref"><h3>보여 드리기 전 검토 — 이 모듈</h3><table class="v4-t" data-vix-review>' + h
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in REVIEW) + "</table></div>")


VX_NOTES = ('<div class="vi-m-ref"><h3>효과마다 — 쓰는 곳 · 길이 · 폴드8 · 면 없는 I 위에서</h3>' + perf_html()
            + '<ul><li><b>잰 값과 짐작.</b> 폴드8에서 잰 값은 커버 화면 홈 무대 하나뿐(StageLadder.kt 21–28). 나머지는 모두 「미측정」 — 이 페이지의 브라우저 속도는 기기 값이 아니다.</li>'
              '<li><b>I가 바꾼 효과는 없다.</b> 셰이더 · 길이 · 켜지는 자리 · 동작 줄이기 규칙 모두 앱 그대로. I가 정한 것은 「액체 전환으로 들어온 화면은 묶음 머리 괘선을 다시 긋지 않는다」 한 줄(작은 움직임 규칙)뿐.</li>'
              '<li><b>이 칸들은</b> 같은 페이지의 다른 모듈 단추(data-lq2) · LQ2.freeze가 건드리지 못하게 진행값을 이 모듈만 바꾼다.</li></ul></div>'
            + review_html()
            + "<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
              "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")


# ═════════════════════════ JS ═════════════════════════
JS = r"""
(() => {
  const MARKL = __MARKL__;
  const $ = (r, s) => r.querySelector(s), $$ = (r, s) => [...r.querySelectorAll(s)];
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a));
  const bez = (x1, y1, x2, y2) => (x) => { x = cl(x); let lo = 0, hi = 1, t = .5; for (let i = 0; i < 28; i++) { t = (lo + hi) / 2; const bx = 3 * (1 - t) * (1 - t) * t * x1 + 3 * (1 - t) * t * t * x2 + t * t * t; if (bx < x) lo = t; else hi = t; }
    return 3 * (1 - t) * (1 - t) * t * y1 + 3 * (1 - t) * t * t * y2 + t * t * t; };
  const E = { std: bez(.2, 0, 0, 1), emd: bez(.05, .7, .1, 1), ema: bez(.3, 0, .8, .15), fos: bez(.4, 0, .2, 1) };
  const rmOn = (f) => (f && f.classList.contains('vi-m-rmon')) || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const px = (n) => n.toFixed(2) + 'px';
  // ── 앱 셰이더(LQ2) — 내 보기만, 남이 freeze를 못 바꾸게 ──
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.vi-m-kick-none', null); };
  const guard = (v) => { if (!v || v.__vim) return; let fz = v.freeze; Object.defineProperty(v, 'freeze', { configurable: true, get() { return fz; }, set(x) { if (v.__vimOwn) fz = x; } }); v.__vim = 1; };
  const at = (cv, t) => { const v = viewOf(cv); if (!v) return false; guard(v); v.__vimOwn = 1; v.freeze = t; v.__vimOwn = 0; v.an = {}; v.dirty = true; kick(); return true; };
  const RL = (el, u) => { if (el) el.style.transform = `scaleX(${cl(u).toFixed(3)})`; };
  const tapAt = (f, n, ms, t0) => { const el = $(f, `.vi-m-tap[data-n="${n}"]`); if (!el) return; const u = (ms - t0) / 260;
    el.style.opacity = (u < 0 || u > 1 || rmOn(f)) ? 0 : (u < .25 ? u / .25 : u > .75 ? (1 - u) / .25 : 1).toFixed(3); el.style.transform = `scale(${(.7 + .3 * cl(u / .25)).toFixed(3)})`; };
  const X = {};

  // ═════ 스플래시 ═════
  const spSeek = (root, ms) => {
    const spl = $(root, '.vi-m-spl'), cv = $(spl, 'canvas.lqo');
    at(cv, Math.min(.999, ms / 1600)); cv.style.opacity = 1;   // 앱 holdEnd — 1600 뒤에도 끝 그림(셰이더 원본은 t = 1에서 지움)
    RL($(spl, '.vi-m-sprl'), E.std(sg(ms, 1300, 1600)));
    spl.style.opacity = (1 - sg(ms, 1600, 1950)).toFixed(3); spl.style.visibility = ms >= 1950 ? 'hidden' : 'visible';
  };
  const SP = { len: { play: 1950 }, seek(f, a, ms) { spSeek($(f, '.scr'), ms); }, rmEnd(f) { const s = $(f, '.vi-m-spl'); s.style.visibility = 'hidden'; } };
  X.sp = SP; X.spl = SP;

  // ═════ M1 시트 ═════
  X.sheet = { len: { open: 450, close: 300 },
    seek(f, a, ms) { const dim = $(f, '.vi-m-dim'), sh = $(f, '.vi-m-sheet'), fl = $(f, '[data-f=t]'), r = $(f, '[data-r=sh]');
      tapAt(f, 'a', ms, a === 'open' ? 0 : -999); tapAt(f, 'b', ms, a === 'close' ? 0 : -999);
      if (a === 'open') { dim.style.opacity = E.std(sg(ms, 0, 200)).toFixed(3); sh.style.transform = `translateY(${(100 * (1 - E.fos(sg(ms, 0, 300)))).toFixed(2)}%)`;
        fl.classList.toggle('on', ms >= 120); RL(r, E.std(sg(ms, 150, 450))); }
      else { dim.style.opacity = (1 - E.std(sg(ms, 0, 150))).toFixed(3); sh.style.transform = `translateY(${(100 * E.fos(sg(ms, 0, 300))).toFixed(2)}%)`; fl.classList.toggle('on', ms < 1); RL(r, 1); } } };

  // ═════ M2 괘선 알림 ═════
  const toastAt = (t, k, out) => { if (!out) { const o = sg(k, 0, 150); t.style.opacity = o.toFixed(3); t.style.transform = `scale(${(.8 + .2 * E.fos(o)).toFixed(3)})`; $$(t, '.rl').forEach((r) => RL(r, E.std(sg(k, 0, 300)))); }
    else { const o = sg(k, 0, 75); t.style.opacity = (1 - o).toFixed(3); t.style.transform = `scale(${(1 - .2 * o).toFixed(3)})`; $$(t, '.rl').forEach((r) => RL(r, 1)); } };
  X.toast = { len: { in: 300, out: 75 }, seek(f, a, ms) { toastAt($(f, '.vi-m-t'), ms, a === 'out'); } };

  // ═════ M3 묶음 머리 ═════
  const scr = (f, s) => $(f, `.vi-m-scrn[data-s="${s}"]`);
  X.entry = { len: { enter: 300, back: 300 },
    seek(f, a, ms) { const A = scr(f, 'a'), B = scr(f, 'b'), C = scr(f, 'c'), W = B.offsetWidth; tapAt(f, 'a', ms, a === 'enter' ? 0 : -999); tapAt(f, 'b', ms, a === 'back' ? 0 : -999);
      if (a === 'enter') { C.style.visibility = 'hidden'; A.style.visibility = 'visible'; A.style.zIndex = 1; A.style.transform = 'none'; A.style.opacity = (1 - sg(ms, 0, 150)).toFixed(3);
        B.style.visibility = 'visible'; B.style.zIndex = 2; const p = E.emd(sg(ms, 0, 300)); B.style.opacity = sg(ms, 0, 300).toFixed(3); B.style.transform = `translateX(${px(W / 8 * (1 - p))})`;
        $$(B, '[data-r=gh]').forEach((r) => RL(r, E.std(sg(ms, 0, 300)))); }
      else { A.style.visibility = 'hidden'; B.style.visibility = 'visible'; B.style.zIndex = 1; B.style.transform = 'none'; B.style.opacity = E.fos(sg(ms, 0, 300)).toFixed(3); $$(B, '[data-r=gh]').forEach((r) => RL(r, 1));
        C.style.visibility = 'visible'; C.style.zIndex = 2; const q = E.ema(sg(ms, 0, 200)); C.style.opacity = (1 - sg(ms, 0, 200)).toFixed(3); C.style.transform = `translateX(${px(W / 8 * q)})`; } } };

  // ═════ M4 보관 → 알림 → 되돌리기 ═════
  X.arch = { len: { arch: 900, undo: 300 },
    seek(f, a, ms) { const m = $(f, '.vi-m-menu'), t = $(f, '.vi-m-t'), b1 = $(f, '.vi-m-bk[data-b="1"]'), set = (n) => { $(f, '[data-c=act]').textContent = n ? 2 : 3; $(f, '[data-c=arc]').textContent = n ? 2 : 1; $(f, '[data-c=arc2]').textContent = n ? 2 : 1; };
      tapAt(f, 'a', ms, a === 'arch' ? 0 : -999); tapAt(f, 'b', ms, a === 'arch' ? 450 : -999); tapAt(f, 'c', ms, a === 'undo' ? 0 : -999);
      if (a === 'arch') { const oi = sg(ms, 0, 120), oo = sg(ms, 450, 525); m.style.visibility = ms <= 0 || ms >= 525 ? 'hidden' : 'visible';
        m.style.opacity = (ms < 450 ? Math.min(1, oi * 4) : 1 - oo).toFixed(3); m.style.transform = `scale(${(ms < 450 ? .8 + .2 * E.fos(oi) : 1).toFixed(3)})`;
        $(f, '[data-mi=arc]').style.background = ms >= 430 && ms < 525 ? 'rgba(127,127,127,.16)' : '';
        const gone = ms >= 450; set(gone); b1.style.display = gone ? 'none' : '';
        t.style.visibility = ms >= 500 ? 'visible' : 'hidden'; toastAt(t, ms - 500, false); }
      else { m.style.visibility = 'hidden'; t.style.visibility = ms >= 75 ? 'hidden' : 'visible'; toastAt(t, ms, true); const back = ms >= 75; set(!back); b1.style.display = back ? '' : 'none'; } } };

  // ═════ M5 화면 이동 ═════
  X.nav = { len: { push: 300, pop: 300 },
    seek(f, a, ms) { const A = scr(f, 'a'), B = scr(f, 'b'), W = B.offsetWidth; tapAt(f, 'a', ms, a === 'push' ? 0 : -999); tapAt(f, 'b', ms, a === 'pop' ? 0 : -999);
      if (a === 'push') { A.style.zIndex = 1; A.style.transform = 'none'; A.style.opacity = (1 - sg(ms, 0, 150)).toFixed(3); B.style.zIndex = 2; const p = E.emd(sg(ms, 0, 300));
        B.style.opacity = sg(ms, 0, 300).toFixed(3); B.style.transform = `translateX(${px(W / 8 * (1 - p))})`; }
      else { A.style.zIndex = 1; A.style.transform = 'none'; A.style.opacity = E.fos(sg(ms, 0, 300)).toFixed(3); B.style.zIndex = 2; const q = E.ema(sg(ms, 0, 200));
        B.style.opacity = (1 - sg(ms, 0, 200)).toFixed(3); B.style.transform = `translateX(${px(W / 8 * q)})`; } } };

  // ═════ Ⓐ 사무소 ═════
  X.home = { len: { open: 1800, close: 1500, toHg: 1000, toFr: 800, nudge: 320 },
    flip(f, x) { const h = $(f, '.lqst.hm6'), cc = $(h, 'canvas.cardcv'); h.dataset.flip = x.toFixed(3); cc.style.display = x <= .001 ? 'none' : 'block'; cc.style.opacity = sg(x, .66, .92).toFixed(3);
      h.querySelectorAll('canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); },
    seek(f, a, ms) { const cv = $(f, '.lqt > canvas.lqo');
      if (a === 'open' || a === 'close') { const p = a === 'open' ? ms / 1800 : 1 - ms / 1500; if (!at(cv, cl(p))) $(f, '.lqt .trB').style.clipPath = p > .7 ? 'none' : ''; }
      if (a === 'toHg' || a === 'toFr') { at(cv, 0); $(f, '.lqt .trB').style.clipPath = ''; X.home.flip(f, a === 'toHg' ? 1 - cl(ms / 1000) : cl(ms / 800)); }
      if (a === 'nudge' && ms <= 0) { at(cv, 0); const st = $(f, '.lqst.hm6'); if (!rmOn(f)) { st.dataset.nudge = performance.now(); st.querySelectorAll('canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); } } },
    rmEnd(f) { const l = L(); if (l) l.views.filter((v) => v.live && f.contains(v.el)).forEach((v) => { v.still = rmOn(f); v.dirty = true; }); kick(); },
    init(f) { X.home.flip(f, 0); } };

  // ═════ Ⓑ 물결 · 수은 막 ═════
  X.wave = { len: { wave: 960, waveb: 700, sweep: 760 },
    seek(f, a, ms) { const w = $(f, '.vi-m-wv'), s = $(f, '.vi-m-sw');
      if (a === 'sweep') { w.classList.add('vi-m-off'); s.classList.remove('vi-m-off'); at($(s, ':scope>canvas.lqo'), cl(ms / 760)); }
      else { s.classList.add('vi-m-off'); w.classList.remove('vi-m-off'); at($(w, ':scope>canvas.lqo'), a === 'wave' ? cl(ms / 960) : 1 - cl(ms / 700)); } } };

  // ═════ Ⓒ 저장 물결 ═════
  const placeLine = (f) => { const host = $(f, '.vi-m-svm'), sv = $(f, '[data-sv]'), i = $(host, '[data-a=line]'); if (!host || !sv) return; const r0 = host.getBoundingClientRect(), r = sv.getBoundingClientRect();
    const k = host.offsetWidth / (r0.width || 1); i.style.cssText = `left:${(r.left - r0.left) * k + 4}px;top:${(r.bottom - r0.top) * k + 1}px;width:${Math.max(8, r.width * k - 8)}px;height:2px`; };
  X.save = { len: { play: 900 }, seek(f, a, ms) { const cv = $(f, '.vi-m-svm canvas.lqo'); at(cv, cl(ms / 900)); cv.style.opacity = ms >= 900 ? 0 : 1; }, init(f) { placeLine(f); } };

  // ═════ Ⓓ 기밀 서고 ═════
  const drawSeal = (cv, t, b) => {
    if (typeof GLX === 'undefined' || !GLX || GLX.lost) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return false;
    const d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(MARKL), uMet: .06, uPaper: GLX.lin('#111111'), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); cv.classList.add('on'); return true; };
  X.vault = { len: { open: 2000, lock: 2150 },
    sun(f, t) { const cv = $(f, '.lqt.tr-sun > canvas.lqo'); if (!at(cv, t)) $(f, '.lqt.tr-sun .trB').style.clipPath = t > .5 ? 'none' : ''; },
    seek(f, a, ms) { const sc = $(f, 'canvas.vi-m-sealcv');
      if (a === 'open') { drawSeal(sc, 1, cl(ms / 1100)); X.vault.sun(f, sg(ms, 1100, 2000)); }
      else { X.vault.sun(f, 1 - sg(ms, 0, 650)); drawSeal(sc, ms < 650 ? 0 : sg(ms, 650, 2150), 0); } },
    init(f) { let n = 120; const go = () => { if (!drawSeal($(f, 'canvas.vi-m-sealcv'), 1, sg(+f.dataset.def, 0, 1100)) && n-- > 0) requestAnimationFrame(go); }; go(); } };

  // ═════ Ⓔ 사건 해결 ═════
  X.solve = { len: { solve: 2150 },
    seek(f, a, ms, playing) { const band = $(f, '.vi-m-band'), t = $(f, '.vi-m-t'), cv = $(f, '.lqm6[data-mo=solve] canvas.lqo');
      band.style.opacity = (sg(ms, 0, 120) * (1 - E.ema(sg(ms, 1800, 2150)))).toFixed(3);
      t.style.visibility = ms >= 200 ? 'visible' : 'hidden'; toastAt(t, ms - 200, false);
      const v = viewOf($(f, '.st6 canvas')); if (v) { v.still = !playing; v.an = { m: { t0: performance.now() - Math.min(ms, 1800), dur: 1800 } }; v.dirty = true; kick(); }
      at(cv, sg(ms, 0, 900)); cv.style.opacity = 1; } };

  // ═════ Ⓕ 연결 ═════
  X.link = { len: { play: 900 },
    seek(f, a, ms) { const cv = $(f, '.lqm6[data-mo=link] canvas.lqo'); at(cv, cl(ms / 900)); cv.style.opacity = ms >= 900 ? 0 : 1; $(f, '.vi-m-ln').style.opacity = ms >= 630 ? 1 : 0; },
    init(f) { const a = $(f, '.vi-m-nd[data-n=a]'), b = $(f, '.vi-m-nd[data-n=b]'), ln = $(f, '.vi-m-ln'), m = $(f, '.lqm6[data-mo=link]');
      const x1 = a.offsetLeft + a.offsetWidth, y1 = a.offsetTop + a.offsetHeight / 2, x2 = b.offsetLeft, y2 = b.offsetTop + b.offsetHeight / 2;
      ln.style.left = x1 + 'px'; ln.style.top = y1 + 'px'; ln.style.width = Math.hypot(x2 - x1, y2 - y1) + 'px'; ln.style.transform = `rotate(${Math.atan2(y2 - y1, x2 - x1)}rad)`;
      $(m, '[data-a=na]').setAttribute('style', `left:${a.offsetLeft}px;top:${a.offsetTop}px;width:${a.offsetWidth}px;height:${a.offsetHeight}px`);
      $(m, '[data-a=nb]').setAttribute('style', `left:${b.offsetLeft}px;top:${b.offsetTop}px;width:${b.offsetWidth}px;height:${b.offsetHeight}px`); } };

  // ═════ 공통 — 재생 · 시간 끌기 · 동작 줄이기 · 밝게 ═════
  const RAF = new WeakMap();
  const C = (f) => X[f.dataset.vix];
  const lenOf = (f, a) => C(f).len[a] ?? C(f).len[Object.keys(C(f).len)[0]];
  const out = (f, t, max) => { const r = $(f, '[data-vix-scrub]'), o = $(f, '.vi-m-scr output'); if (r) { if (max != null) r.max = Math.max(1, Math.round(max)); r.value = Math.round(t); } if (o) o.textContent = Math.round(t) + 'ms'; };
  const say = (f, t) => { const el = $(f, '.vi-m-say'); if (el) el.textContent = t; };
  const run = (f, a) => {
    const x = C(f); if (!x) return; a = a || f.dataset.act || Object.keys(x.len)[0]; f.dataset.act = a; const ms = lenOf(f, a);
    cancelAnimationFrame(RAF.get(f)); out(f, 0, ms);
    if (rmOn(f)) { x.seek(f, a, ms, false); if (x.rmEnd) x.rmEnd(f); out(f, ms); say(f, '동작 줄이기 — 앱 끝 상태를 바로(작은 움직임 · 괘선 = 길이 0)'); return; }
    say(f, `${$(f, `[data-vix-run="${a}"]`)?.textContent || a} — ${ms}ms`);
    const t0 = performance.now();
    const tick = (now) => { const t = Math.min(ms, now - t0); x.seek(f, a, t, t < ms); out(f, t); if (t < ms) RAF.set(f, requestAnimationFrame(tick)); };
    RAF.set(f, requestAnimationFrame(tick));
  };
  const setLight = (f, on) => { const p = $(f, '.ph'); p.classList.toggle('lt', on); p.classList.toggle('dk', !on);
    $$(f, '.lqm6, .lqt').forEach((h) => h.style.setProperty('--bg', on ? '#F9F9F9' : '#111111'));
    $$(f, 'canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); };
  document.addEventListener('click', (e) => {
    const r = e.target.closest('[data-vix-run]'); if (r) { run(r.closest('[data-vix]'), r.dataset.vixRun); return; }
    const m = e.target.closest('[data-vix-rm]'); if (m) { const f = m.closest('[data-vix]'); const on = m.getAttribute('aria-pressed') !== 'true'; m.setAttribute('aria-pressed', on ? 'true' : 'false'); f.classList.toggle('vi-m-rmon', on);
      if (!on) { const x = C(f); if (x.rmEnd && f.dataset.vix === 'home') x.rmEnd(f); if (f.dataset.vix.startsWith('sp')) $(f, '.vi-m-spl').style.visibility = 'visible'; say(f, ''); const a0 = f.dataset.act || Object.keys(x.len)[0], d0 = +f.dataset.def || 0; out(f, d0, lenOf(f, a0)); x.seek(f, a0, d0, false); return; }
      run(f); return; }
    const lt = e.target.closest('[data-vix-lt]'); if (lt) { const f = lt.closest('[data-vix]'); const on = lt.getAttribute('aria-pressed') !== 'true'; lt.setAttribute('aria-pressed', on ? 'true' : 'false'); setLight(f, on);
      const x = C(f), a = f.dataset.act || Object.keys(x.len)[0], v = +$(f, '[data-vix-scrub]').value; setTimeout(() => { if (x.init && f.dataset.vix !== 'home') x.init(f); x.seek(f, a, v, false); }, 30); return; }
    const nd = e.target.closest('[data-vix-nudge]'); if (nd) { run(nd.closest('[data-vix]'), 'nudge'); return; }
    const g = e.target.closest('[data-vix-go]'); if (g) { const f = g.closest('[data-vix]'); if (f) { e.preventDefault(); run(f, g.dataset.vixGo); } }
  });
  document.addEventListener('input', (e) => { const r = e.target.closest('[data-vix-scrub]'); if (!r) return; const f = r.closest('[data-vix]'), x = C(f);
    const a = f.dataset.act || Object.keys(x.len)[0]; f.dataset.act = a; r.max = lenOf(f, a); cancelAnimationFrame(RAF.get(f)); x.seek(f, a, +r.value, false); out(f, +r.value); });
  // 처음 그림 = data-def 시각(빈 화면이 아니게)
  const initAll = () => {
    { const l = L(); if (l) l.views.filter((v) => v.el && v.el.closest('.vi-m')).forEach(guard); }
    document.querySelectorAll('figure[data-vix]').forEach((f) => { const x = C(f); if (!x) return; try { if (x.init) x.init(f); const a = f.dataset.act || Object.keys(x.len)[0], d = f.__vimInit ? +$(f, '[data-vix-scrub]').value : +f.dataset.def || 0; f.__vimInit = 1; f.dataset.act = a; out(f, d, lenOf(f, a)); x.seek(f, a, d, false); } catch (err) { console.warn('vi-m init', f.dataset.vix, err); } });
    document.querySelectorAll('.vi-m-film .in[data-ms]').forEach((el) => { try { spSeek(el, +el.dataset.ms); } catch (err) { console.warn('vi-m film', err); } });
  };
  window.__viM = { X, at, viewOf };
  const wait = (n = 120) => { if (L() || n <= 0) { initAll(); setTimeout(initAll, 500); return; } requestAnimationFrame(() => wait(n - 1)); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => wait()); else wait();
})();
"""


def _js():
    return "<script>" + JS.replace("__MARKL__", json.dumps(MARKL)) + "</script>"


SECTIONS = [
    {"id": "vi-splash", "nav": "스플래시", "title": "스플래시 — 앱 액체 은 그대로, 끝에 「Civilight」 아래 괘선 한 줄",
     "lede": "지금 앱의 액체 은 스플래시(1600ms + 350 사라짐)를 셰이더 · 시간표 그대로 두고, 글자가 맺히는 1300–1600에 <strong>글자 아래 괘선 한 줄</strong>만 가운데에서 양쪽으로 긋는다. "
             "이름은 셰이더 글자 하나(따로 쓰는 글 없음). 합 1950 · 강제 재생 · 동작 줄이기면 장면 없음은 앱 규칙 그대로. 보기마다 「다시」 · 「동작 줄이기」 · 시간 끌기(끌면 셰이더가 그 시각에 멈춤).",
     "items": [splash_live(), splash_live(light=True), splash_rm(), splash_film()],
     "notes": splash_notes()},
    {"id": "vi-motion", "nav": "모션", "title": "모션 — 앱 CvMotion 그대로 + 괘선 그어짐(300 표준) 하나",
     "lede": "시트 · 메뉴 · 덮개 · 알림 · 화면 이동은 앱 값(앱이 정하지 않은 M3 기본은 「근사」). I가 더한 움직임은 괘선이 가운데에서 양쪽으로 그어지는 것 하나 — 시트 머리 · 괘선 알림 · 화면에 처음 들어올 때 묶음 머리 세 곳에만. "
             "보기마다 「다시」 · 「동작 줄이기」 · 「밝게」 · 시간 끌기 · 단계 표 · Compose 한 줄. 동그라미 = 손가락 자리(시안 표시).",
     "pre": tokens_html(),
     "items": [m_sheet(), m_toast(), m_entry(), m_arch(), m_nav()],
     "notes": '<div class="vi-m-ref"><p><b>앱 흐름에서 바꾸지 않은 것</b> · 보관은 ⋮ 메뉴 → 알림 「되돌리기」(밀어서 지우기 없음), 시트 글 · 단추 · 포커스 시각(120), 화면 이동 길이 · 방향, 위험 단추 자리 · 글. '
              '<b>게임 근거</b> · 괘선 사이 알림(토스트 · Connecting · 관찰 근접 안내 · 사고 공간 — 4곳)과 설정 분류 머리의 「작은 세리프 + 아래 가는 괘선」. 괘선이 그어지는 <b>움직임 자체는 게임 자료에 근거가 없다</b> — 이 변형이 정한 것(가운데 기준 대칭은 10연 결과 화면의 「가운데에서 꺾여 만나는 가는 선」 장식 모양에서).</p></div>'},
    {"id": "vi-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과 원본 그대로, 면 없는 I 화면 위에서",
     "lede": "모래시계 무대 · 현상 액자 · 녹는 전환 · 물결 · 수은 막 · 저장 물결 · 밀랍 봉인 · 검은 태양 · 금 리본 · 연결 은 줄을 셰이더 원본 그대로 돌린다. I는 효과를 바꾸지 않는다 — "
             "칸마다 쓰는 곳 · 길이 · 동작 줄이기 · 폴드8(재지 않은 것은 「미측정」)과, 면을 걷은 I 화면 위에서 효과가 어떻게 읽히는지 한 줄.",
     "items": [v_home(), v_wave(), v_save(), v_vault(), v_solve(), v_link()],
     "notes": VX_NOTES + _js()},
]
