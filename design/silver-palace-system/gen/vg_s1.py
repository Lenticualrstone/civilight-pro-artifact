"""4판 변형 G 「가장 가벼운 손길」 — 화면 1: 사무소 · 서재 · 개요 (접두사 vg-1-).

여섯 시안 가운데 지금 앱에 가장 가까운 기준선. 앱 겉(색 · 모서리 · 테 · 그림자 · 글꼴 · 자리)을 그대로 그리고, 얹는 것은 셋뿐이다.
  1. 2단 머리 — CvTopBar 제목 위 작은 세리프 한 줄(11sp → 9px, 자간 .06em, onSurfaceVariant). 앱에 이미 있는 글만:
     개요 = 「서재」(상위 화면) / 사무소 정리 = 앱 부제 「즐겨찾기 N개」를 제목 위로 옮김. 루트(사무소 「무대 안」 막대)는 앱 그대로 한 줄.
     서재는 CvTopBar가 없고 앱이 이미 「CIVILIGHT」 글자표 위 · 큰 「서재」 아래로 두 단이라 손대지 않았다.
  2. 육각 알약 — 면마다 주 단추 하나만(이 모듈이 정한 규칙): 떠 있는 단추(서재 「새 프로젝트」 · 개요 「새 문서」) · 무대 단추
     (「열기」 · 「새 프로젝트」 · 「서재로」 — 사무소엔 떠 있는 단추가 없음) · 시트 「만들기」 · 확인 창 확인 · 사무소 정리 「완료」 · 첫 실행 「새 프로젝트」.
     카드 안 「이어 쓰기」 · 「첫 장 쓰기」, 보조 단추(취소 · 예시 세계), 칩 · 종류 칸은 앱 모양 그대로.
     알약 색은 앱 색 그대로(키트의 아이보리가 아님): 채움 = primary #eeeeee / #202020, 무대 = StageInk #F3F1EC + #0A0A0C,
     개요 CvFab = surface + 머리카락 테(앱이 일부러 흰 종이로 둔 것 — 모양만 육각), 확인 창 = 칠하지 않은 육각 + 앱 글 색(위험 = error).
  3. 괘선 알림 — 앱 스낵바(surfaceContainer · 14dp)를 모서리 없는 띠 + 위아래 1px 괘선(가운데 작은 마름모) + 가운데 글로.
     동작(「되돌리기」 · 「즐겨찾기」)은 앱 그대로 오른쪽 보라 글 단추(Common.kt 63 actionColor = accent). 새 움직임 = 괘선이 가운데에서 양쪽으로 300ms 표준.

앱 그대로 둔 값(lilac-raven · 다크 / 라이트): 바탕 #111111 / #F9F9F9 · 판 #1a1a1a / #FFFFFF(브리프 값 — 테마 파일 surface는 #191919 / #fcfcfc, 눈으로 구별 안 됨)
· surfaceContainer #222222 / #f0f0f0(시트 아닌 창 · 메뉴 · 알림 · 찾기 칸 · 아이콘 칸) · 머리카락 #3a3a3a / #d9d9d9 · outline #606060 / #bbbbbb
· 글 1단 #eeeeee / #202020 · 2단 #b4b4b4 / #646464 · 3단 #9a9aa3 / #6b6b6b · meta #ADB0B7 / #6F727A · subtle #BDB6CF / #6E6491
· 앱 금 mark #C2AE98 / #76685A · markLine #A08F7C · 앱 보라 accent #C4B8F4 / #4B3AA6 · error(M3 기본) #F2B8B5 / #B3261E
· 패널 = 반대 색 띠 #eeeeee / #202020 + 글 #111111 / #fcfcfc, 지금 = bandSelection #D7D5E4 / #3A3842 + 3dp 막대 accentOnBand #4B3AA6 / #C4B8F4
· 덮개 검정 .32(어둡게 · 밝게 같음, 앱은 흐림 되는 기기에서 뒤 흐림 16dp 함께 — 시안은 흐림 없이).
· 모서리: 카드 16dp · 이어 쓰기 16 / 18dp · 표지 6dp · 정리 줄 14dp · 스낵바 14dp · InkFab 18dp · CvFab 16dp · 시트 · 확인 창 28dp(extraLarge = large+4)
  · 메뉴 · 입력칸 4dp(extraSmall = small/2) · 단추 · 찾기 칸 · 종류 캡슐 999.
· 입력 포커스: 새 프로젝트 시트 = M3 기본 primary(accentTextFieldColors 없음 — Library.kt 505–520), 새 문서 시트 = 앱 보라(core/ui NewDocSheet.kt 282 · 293),
  찾기 칸 = 테 없는 알약 · 커서만(Components.kt 269–293).
· 움직임 = 앱 CvMotion(Components.kt 79–88: Standard (0.2,0,0,1) · EmphasizedDecelerate (0.05,0.7,0.1,1) · EmphasizedAccelerate (0.3,0,0.8,0.15)
  · Short 150 · Medium 300 · Long 450) + M3 부품 기본값. 사무소 무대 · 넘기기 · 「열기」 녹는 전환은 앱 효과 원본(dm).

앱 코드 대조(읽기 전용):
- feature/home/impl Home.kt 162–169 StageInk(ground #0A0A0C · 글 #F3F1EC / #D2CFC8 / #A9A59D · 유리 흰 .12 · 선 흰 .35) · 302 fullScreen(설정 — 테마와 무관)
  · 469–509 전체 화면 / 「무대 안」 · 593–608 PlusOnStage 64dp · 612–658 HomeBottom(간격 14dp) · 662–678 StageTexts(24sp · 14sp · 12sp)
  · 681–700 PageDots · 703–747 PlainIcon · RoundIcon 48dp · StageButton(48dp · 24dp 모서리 · 15sp 굵게) · 764–850 HomeWide · RecentPlaces
- HomeArrange.kt 141–150 스낵바 · 155–160 CvTopBar(제목 「사무소 정리」 + 부제 「즐겨찾기 N개」 · 닫기 · 「완료」 Button) · 172 안내 · 199–214 끝 칸 · 303–345 ArrangeRow · 메뉴
- LibraryShelf.kt 84–93 Wordmark · 103–115 LibraryTitle(30sp) · 117–140 구역 머리 · 160–186 FramedCover · 253–330 ContinueHero · 375–395 LastLine · 414–430 InkFab
- Library.kt 189–200 스낵바 · 255–360 배치 · 394–413 영구 삭제 · 418–440 FirstRun · 444–478 ProjectMenu · 482–530 NewProjectSheet
- Overview.kt 179–185 스낵바 · 191–205 CvTopBar · CvFab · 346–372 머리 · 484–548 OverviewContinue · 600–690 분류 목록 · 683–690 분류 삭제 · 696–728 CatRow
- Common.kt 57–67 CvSnackbarHost · 71–98 ConfirmDialog · core/designsystem Components.kt 79–88 CvMotion · 121–144 CvTopBar · 160–177 CvFab · 269–293 SearchField
- core/ui Overlays.kt 136–224(M3 AlertDialog · ModalBottomSheet · DropdownMenu 기본값) · NewDocSheet.kt 265–326 · 342–410 KindCapsule
- app ProjectPanel.kt 101–110 · 160–200 · 206–252 LibraryPanel · 281–330 PanelItem · core/designsystem Theme.kt 128–140 · 203–217(반대 색 띠 · 모양)
"""
import json

from base import ic, phone, wide, IC
from v4_kit import art, ref_table
import dm

PREFIX = "vg-1-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUES = [_H._hue_of(c) for c in ("#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6")]   # home.js 빛 색 순서

STAGE = "#0A0A0C"   # 앱 StageInk.ground(Home.kt 163) — 무대는 테마와 무관

for _k, _v in {
    "vg-1-l": '<path d="M15 6l-6 6 6 6"/>',
    "vg-1-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vg-1-dn": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vg-1-grip": '<circle cx="9" cy="7" r="1.2"/><circle cx="15" cy="7" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="17" r="1.2"/><circle cx="15" cy="17" r="1.2"/>',
    "vg-1-staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vg-1-starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vg-1-edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vg-1-export": '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>',
    "vg-1-arch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>',
    "vg-1-unarch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>',
    "vg-1-del": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>',
    "vg-1-books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
    "vg-1-qr": '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>',
    "vg-1-box": '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>',
    "vg-1-dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>',
    "vg-1-tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vg-1-gem": '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>',
    "vg-1-fopen": '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>',
    "vg-1-note": '<path d="M4 6h10M4 11h10M4 16h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vg-1-done": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "vg-1-cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8 5.5 5.5 0 0 0-10.6 1.5A3.3 3.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
}.items():
    IC.setdefault(_k, _v)

# ═══════════════════════════ CSS ═══════════════════════════
CSS = r"""
/* ═════ 변형 G · 화면 1 (vg-1-) ═════ 앱 겉 그대로 + 얹는 셋(2단 머리 · 육각 알약 · 괘선 알림) */
.pf.v4.vg-1 .ph.dk{background:#111111!important;color:#eeeeee}
.pf.v4.vg-1 .ph.lt{background:#F9F9F9!important;color:#202020}
.vg-1-v{--g-bg:#111111;--g-sf:#1a1a1a;--g-sc:#222222;--g-hl:#3a3a3a;--g-ol:#606060;--g-fb:#8c8c8c;
  --g-t1:#eeeeee;--g-t2:#b4b4b4;--g-t3:#9a9aa3;--g-meta:#ADB0B7;--g-sub:#BDB6CF;--g-mk:#C2AE98;--g-ml:#A08F7C;--g-ac:#C4B8F4;--g-er:#F2B8B5;
  --g-pr:#eeeeee;--g-onpr:#111111;--g-band:#eeeeee;--g-onb:#111111;--g-onbv:rgba(17,17,17,.68);--g-bsel:#D7D5E4;--g-acb:#4B3AA6;--g-subb:#6E6491;--g-mkb:#76685A;
  --g-state:rgba(238,238,238,.10);--g-fab-sh:drop-shadow(0 1px 1.5px rgba(0,0,0,.45)) drop-shadow(0 3px 4px rgba(0,0,0,.3));
  position:absolute;inset:0;font-family:var(--fs);color:var(--g-t1);font-size:11px;line-height:1.45;-webkit-user-select:none;user-select:none}
.ph.lt .vg-1-v{--g-bg:#F9F9F9;--g-sf:#FFFFFF;--g-sc:#f0f0f0;--g-hl:#d9d9d9;--g-ol:#bbbbbb;--g-fb:#7a7a7a;
  --g-t1:#202020;--g-t2:#646464;--g-t3:#6b6b6b;--g-meta:#6F727A;--g-sub:#6E6491;--g-mk:#76685A;--g-ac:#4B3AA6;--g-er:#B3261E;
  --g-pr:#202020;--g-onpr:#fcfcfc;--g-band:#202020;--g-onb:#fcfcfc;--g-onbv:rgba(252,252,252,.68);--g-bsel:#3A3842;--g-acb:#C4B8F4;--g-subb:#BDB6CF;--g-mkb:#C2AE98;
  --g-state:rgba(32,32,32,.08);--g-fab-sh:drop-shadow(0 1px 1.5px rgba(0,0,0,.18)) drop-shadow(0 3px 4px rgba(0,0,0,.12))}
.vg-1-v button{font:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer}
.vg-1-hide{display:none!important}
.pf.vg-1 .sbar{z-index:9}
.vg-1-v button:focus-visible,.vg-1-v [tabindex]:focus-visible{outline:2px solid var(--g-t1);outline-offset:2px}

/* ── 위 막대 = 앱 CvTopBar(64dp = 50px · 면 surface · 상태 막대 뒤까지) ── */
.vg-1-top{position:absolute;left:0;right:0;top:0;height:74px;padding:24px 3px 0;box-sizing:border-box;display:flex;align-items:center;background:var(--g-sf);z-index:3}
.vg-1-top .ib{width:38px;height:38px;display:grid;place-items:center;color:var(--g-t1);flex:none;border-radius:50%}
.vg-1-top .ib.v{color:var(--g-t2)}
.vg-1-top .tt{flex:1;min-width:0;padding:0 3px;display:flex;flex-direction:column;justify-content:center}
.vg-1-top .tt.pl{padding-left:10px}
.vg-1-top .tt b{display:block;font:700 16px/1.25 var(--fsr);color:var(--g-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-top .tt i{display:block;font:400 9.5px/1.3 var(--fs);font-style:normal;color:var(--g-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* 얹는 것 1 · 2단 머리 — 제목 위 작은 세리프(11sp → 9px · 자간 .06em · 2단 글색) */
.vg-1-top .tt small{display:block;font:400 9px/1.3 var(--fsr);letter-spacing:.06em;color:var(--g-t2);margin-bottom:1px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-save{display:flex;align-items:center;gap:3px;padding:0 9px 0 4px;font:500 9px var(--fs);color:var(--g-t2);white-space:nowrap;flex:none}

/* ── 단추 — 앱 모양(M3 Button 999 · 48dp = 38px) ── */
.vg-1-b{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:38px;padding:0 19px;border-radius:19px;font:600 11px/1 var(--fs)!important;white-space:nowrap;box-sizing:border-box;flex:none;position:relative;overflow:hidden}
.vg-1-b.fill{background:var(--g-pr)!important;color:var(--g-onpr)!important}
.vg-1-b.out{border:1px solid var(--g-ol)!important;color:var(--g-pr)!important}
.vg-1-b.txt{color:var(--g-pr)!important;padding:0 10px}
.vg-1-b.txt.er{color:var(--g-er)!important}
.vg-1-b.st{background:#F3F1EC!important;color:#0A0A0C!important;font:700 12px/1 var(--fs)!important;padding:0 17px}
.vg-1-b.sm{height:32px;padding:0 19px}
.vg-1-b.wd{display:flex;width:100%}
.vg-1-b.ink{height:44px;border-radius:14px;padding:0 16px 0 13px;background:var(--g-pr)!important;color:var(--g-onpr)!important;font-size:11px!important}
.vg-1-b.paper{height:44px;border-radius:13px;padding:0 13px;background:var(--g-sf)!important;color:var(--g-t1)!important;border:1px solid var(--g-hl)!important}
.vg-1-b::after{content:"";position:absolute;inset:0;background:currentColor;opacity:0;transition:opacity 150ms cubic-bezier(.2,0,0,1);pointer-events:none}
.vg-1-b:active::after{opacity:.12}
.vg-1-b.off{opacity:.38;pointer-events:none}

/* 얹는 것 2 · 육각 알약 — 양 끝 뾰족 + 안쪽 작은 마름모 점. 색 · 높이 · 글은 그 자리 앱 단추 그대로 */
.vg-1-hx{--b:var(--g-pr);--f:var(--g-pr);--t:var(--g-onpr);--d:rgba(127,127,127,.55);--h:38px;--fz:11px;--fw:600;
  display:inline-block;padding:1px!important;background:var(--b)!important;flex:none;position:relative;
  clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.vg-1-hx>span{position:relative;display:flex;align-items:center;justify-content:center;gap:6px;height:calc(var(--h) - 2px);padding:0 24px;box-sizing:border-box;
  background:var(--f);color:var(--t);font:var(--fw) var(--fz)/1 var(--fs);white-space:nowrap;
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.vg-1-hx>span::before,.vg-1-hx>span::after{content:"";position:absolute;top:50%;width:4px;height:4px;margin-top:-2px;background:var(--d);transform:rotate(45deg)}
.vg-1-hx>span::before{left:11px}.vg-1-hx>span::after{right:11px}
.vg-1-hx>span>i.sl{position:absolute;inset:0;background:var(--t);opacity:0;transition:opacity 150ms cubic-bezier(.2,0,0,1);pointer-events:none}
.vg-1-hx:active>span>i.sl{opacity:.12}
.vg-1-hx.st{--b:#F3F1EC;--f:#F3F1EC;--t:#0A0A0C;--d:rgba(10,10,12,.4);--fz:12px;--fw:700}
.vg-1-hx.st>span{padding:0 24px}
.vg-1-hx.ink{--h:44px}
.vg-1-hx.paper{--b:var(--g-hl);--f:var(--g-sf);--t:var(--g-t1);--h:44px}
.vg-1-hx.line{--b:var(--g-fb);--f:var(--g-sc);--t:var(--g-pr);--d:var(--g-fb)}
.vg-1-hx.line.er{--t:var(--g-er)}
.vg-1-hx.sm{--h:32px}
.vg-1-hx.wd{display:block;width:100%}
.vg-1-hx.off{opacity:.38;pointer-events:none}
body.rm .vg-1-hx>span>i.sl,body.rm .vg-1-b::after{transition:none}
/* 떠 있는 단추 자리(앱 그림자 — clip-path라 감싼 칸에 drop-shadow) */
.vg-1-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:var(--g-fab-sh);display:inline-flex}

/* ── 알림 — 앱 스낵바(surfaceContainer · 14dp = 11px · 그림자 6dp · 동작 = 보라 글) ── */
.vg-1-sn{position:absolute;left:10px;right:10px;bottom:16px;z-index:6;display:flex;align-items:center;gap:4px;min-height:38px;padding:4px 4px 4px 13px;box-sizing:border-box;
  background:var(--g-sc);color:var(--g-t1);border-radius:11px;box-shadow:0 3px 5px rgba(0,0,0,.3),0 1px 2px rgba(0,0,0,.2)}
.vg-1-sn b{flex:1;min-width:0;font:400 11px/1.4 var(--fs)}
.vg-1-sn .sa{height:38px;padding:0 10px;border-radius:19px;color:var(--g-ac)!important;font:600 11px/1 var(--fs)!important;flex:none}
/* 얹는 것 3 · 괘선 알림 — 모서리 없는 띠 + 위 · 아래 1px 괘선(양 끝 옅게 · 가운데 작은 마름모) + 가운데 글 */
.vg-1-sn.g{border-radius:0;padding:6px 4px 6px 13px;min-height:42px}
.vg-1-sn.g b{text-align:center}
.vg-1-sn.g.na{padding:6px 13px}
.vg-1-sn .rl{position:absolute;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--g-ol) 14%,var(--g-ol) 86%,transparent)}
.vg-1-sn .rl.t{top:0}.vg-1-sn .rl.b{bottom:0}
.vg-1-sn .rl::after{content:"";position:absolute;left:50%;top:50%;width:5px;height:5px;margin:-2.5px 0 0 -2.5px;background:var(--g-t2);transform:rotate(45deg)}
.vg-1-live .vg-1-sn{display:none}.vg-1-live .vg-1-sn.on{display:flex}

/* ── 덮개 · 시트 · 확인 창 · 메뉴 — M3 기본값 그대로 ── */
.vg-1-dim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:4}
.vg-1-sh{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--g-sf);border-radius:22px 22px 0 0;padding:0 16px 16px;box-sizing:border-box}
.vg-1-sh .hdl{display:block;width:25px;height:3px;border-radius:2px;background:var(--g-t2);opacity:.4;margin:17px auto 17px}
.vg-1-sh .st{margin:0 0 13px;font:700 16px/1.3 var(--fsr);color:var(--g-t1)}
.vg-1-acts{display:flex;gap:8px;margin-top:13px}
.vg-1-acts>*{flex:1}
.vg-1-acts>.vg-1-hx>span{width:100%}
.vg-1-dlg{position:absolute;left:24px;right:24px;top:50%;transform:translateY(-50%);z-index:5;background:var(--g-sc);border-radius:22px;padding:19px 19px 14px;box-sizing:border-box}
.vg-1-dlg h4{margin:0;font:700 17px/1.35 var(--fsr);color:var(--g-t1)}
.vg-1-dlg p{margin:12px 0 0;font:400 11px/1.6 var(--fs);color:var(--g-t2);white-space:pre-line}
.vg-1-dlg .da{display:flex;justify-content:flex-end;align-items:center;gap:6px;margin-top:19px}
.vg-1-mn{position:absolute;z-index:7;min-width:150px;padding:6px 0;background:var(--g-sc);border-radius:3px;box-shadow:0 3px 6px rgba(0,0,0,.35),0 1px 2px rgba(0,0,0,.25);box-sizing:border-box}
.ph.lt .vg-1-mn{box-shadow:0 3px 6px rgba(0,0,0,.14),0 1px 2px rgba(0,0,0,.1)}
.vg-1-mi{display:flex;align-items:center;gap:10px;height:38px;padding:0 13px 0 10px;font:400 11px/1 var(--fs);color:var(--g-t1);cursor:pointer;white-space:nowrap}
.vg-1-mi .ico{width:19px;display:grid;place-items:center;color:var(--g-t2);flex:none}
.vg-1-mi .ico.mk{color:var(--g-mk)}
.vg-1-mi.er,.vg-1-mi.er .ico{color:var(--g-er)}
.vg-1-mi.off{opacity:.38;pointer-events:none}
.vg-1-mi .end{margin-left:auto;color:var(--g-t2)}
.vg-1-mi:active{background:var(--g-state)}
.vg-1-mn hr{border:0;height:1px;background:var(--g-hl);margin:6px 0}
.vg-1-live .vg-1-mn{display:none}.vg-1-live .vg-1-mn.on{display:block}

/* ── 입력칸 — M3 OutlinedTextField(56dp = 44px · 4dp = 3px · 테 outline · 포커스 2dp) ── */
.vg-1-fld{position:relative;display:flex;align-items:center;min-height:44px;border:1px solid var(--g-ol);border-radius:3px;padding:0 12px;font:400 12px var(--fs);color:var(--g-t1);box-sizing:border-box}
.vg-1-fld+.vg-1-fld{margin-top:13px}
.vg-1-fld .lb{position:absolute;left:8px;top:-7px;padding:0 4px;font:400 9.5px/12px var(--fs);color:var(--g-t2);background:var(--g-sf)}
.vg-1-fld .ph0{color:var(--g-t2)}
.vg-1-fld .cur{display:inline-block;width:1px;height:15px;background:var(--fc,var(--g-pr));vertical-align:-3px;margin:0 1px}
.vg-1-fld.on{border:2px solid var(--fc,var(--g-pr));padding:0 11px}.vg-1-fld.on .lb{color:var(--fc,var(--g-pr))}
.vg-1-fld.ac{--fc:var(--g-ac)}
.vg-1-fld .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-fld .dd{flex:none;color:var(--g-t2);margin-right:-4px}

/* ── 앱 패널(LibraryPanel) · 프로젝트 패널 — 반대 색 띠 ── */
.vg-1-pn{position:absolute;left:0;top:0;bottom:0;width:240px;z-index:5;background:var(--g-band);color:var(--g-onb);display:flex;flex-direction:column;padding:30px 0 8px;box-sizing:border-box}
.vg-1-pn.perm{width:213px;z-index:3;padding-top:14px}
.vg-1-pn .nm{padding:6px 13px 0 19px;font:700 17px/1.3 var(--fsr);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vg-1-pn .ln{width:38px;height:1px;background:var(--g-mkb);margin:8px 0 13px 19px}
.vg-1-pi{position:relative;display:flex;align-items:center;gap:11px;min-height:46px;margin:1px 8px;padding:0 11px;border-radius:9px;cursor:pointer;box-sizing:border-box}
.vg-1-pi .ico{width:17px;display:grid;place-items:center;color:var(--g-subb);flex:none}
.vg-1-pi b{flex:1;min-width:0;font:600 12.5px/1.3 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-pi .end{font:600 9.5px var(--fs);color:var(--g-onbv);flex:none}
.vg-1-pi.on{background:var(--g-bsel)}
.vg-1-pi.on::before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:3px;border-radius:3px;background:var(--g-acb)}
.vg-1-pi.on .ico{color:var(--g-acb)}.vg-1-pi.on b{font-weight:700}
.vg-1-pn hr{border:0;height:1px;background:var(--g-onb);opacity:.12;margin:6px 16px}
.vg-1-sp{flex:1}
.vg-1-sq{display:flex;gap:6px;margin:0 13px 8px 15px}
.vg-1-sq span{flex:1;height:32px;display:grid;place-items:center;border-radius:9px;border:1px solid color-mix(in srgb,var(--g-onb) 16%,transparent);background:color-mix(in srgb,var(--g-onb) 4%,transparent);color:var(--g-onb)}
.vg-1-sq span.mk{color:var(--g-mkb)}
.vg-1-pfind{display:flex;align-items:center;gap:8px;height:38px;margin:0 13px 6px 15px;padding:0 11px;border-radius:19px;background:color-mix(in srgb,var(--g-onb) 6%,transparent);color:var(--g-onbv);font:400 11px var(--fs)}
.vg-1-pl{font:600 9.5px var(--fs);color:var(--g-subb);padding:10px 19px 3px}
.vg-1-pd{display:flex;align-items:center;gap:6px;min-height:38px;margin:0 8px;padding:0 11px;font:400 11px var(--fs);color:var(--g-onb);cursor:pointer;border-radius:9px}
.vg-1-pd em{font-style:normal;font-weight:600;color:var(--g-mkb);min-width:9px}
.vg-1-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vg-1-ps{flex:1;min-height:0;overflow:hidden;margin-top:4px;-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
/* 쓰는 중 구슬(발광 점 + 금 테) */
.vg-1-orb{display:inline-block;width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:radial-gradient(circle,#E6E0FF 0 30%,#8F72E6 70%);box-sizing:border-box;flex:none}

/* ── 움직임 — 앱 CvMotion · M3 기본값 ── */
@keyframes vg-1-fade{from{opacity:0}to{opacity:1}}
@keyframes vg-1-fo{from{opacity:1}to{opacity:0}}
@keyframes vg-1-up{from{transform:translateY(100%)}to{transform:none}}
@keyframes vg-1-down{from{transform:none}to{transform:translateY(100%)}}
@keyframes vg-1-dlg{from{opacity:0;transform:translateY(-50%) scale(.9)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vg-1-mn{from{opacity:0;transform:scale(.8)}to{opacity:1;transform:none}}
@keyframes vg-1-snk{from{opacity:0;transform:scale(.8)}to{opacity:1;transform:none}}
@keyframes vg-1-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes vg-1-drw{from{transform:translateX(-100%)}to{transform:none}}
@keyframes vg-1-ar{from{opacity:0;transform:translateY(10%)}to{opacity:1;transform:none}}
.vg-1-in.vg-1-sh{animation:vg-1-up .45s cubic-bezier(.05,.7,.1,1) both}
.vg-1-out.vg-1-sh{animation:vg-1-down .3s cubic-bezier(.3,0,.8,.15) both}
.vg-1-in.vg-1-dim{animation:vg-1-fade .2s cubic-bezier(.2,0,0,1) both}
.vg-1-in.vg-1-dlg{animation:vg-1-dlg .3s cubic-bezier(.05,.7,.1,1) both}
.vg-1-in.vg-1-mn{animation:vg-1-mn .15s cubic-bezier(.05,.7,.1,1) both}
.vg-1-in.vg-1-sn{animation:vg-1-snk .15s cubic-bezier(.05,.7,.1,1) both}
.vg-1-in.vg-1-sn .rl{animation:vg-1-rule .3s cubic-bezier(.2,0,0,1) both}
.vg-1-in.vg-1-pn{animation:vg-1-drw .3s cubic-bezier(.05,.7,.1,1) both}
.vg-1-in.vg-1-ar{animation:vg-1-ar .32s cubic-bezier(.05,.7,.1,1) both}
@media (prefers-reduced-motion:reduce){
  .vg-1-in.vg-1-sh,.vg-1-in.vg-1-mn,.vg-1-in.vg-1-sn,.vg-1-in.vg-1-pn,.vg-1-in.vg-1-dim,.vg-1-in.vg-1-ar{animation:vg-1-fade .15s linear both}
  .vg-1-in.vg-1-dlg{animation:vg-1-fade .15s linear both}
  .vg-1-in.vg-1-sn .rl{animation:none}
  .vg-1-out.vg-1-sh{animation:vg-1-fo .15s linear both}}
body.rm .vg-1-in.vg-1-sh,body.rm .vg-1-in.vg-1-mn,body.rm .vg-1-in.vg-1-sn,body.rm .vg-1-in.vg-1-pn,body.rm .vg-1-in.vg-1-dim,body.rm .vg-1-in.vg-1-ar{animation:vg-1-fade .15s linear both}
body.rm .vg-1-in.vg-1-dlg{animation:vg-1-fade .15s linear both}
body.rm .vg-1-in.vg-1-sn .rl{animation:none}
body.rm .vg-1-out.vg-1-sh{animation:vg-1-fo .15s linear both}

/* 그림 옆 단추 · 「앱 지금」 꼬리표 */
.vg-1-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.vg-1-btns button{font:500 11px/1 var(--fs);padding:6px 10px;border-radius:12px;border:1px solid var(--ln,#ccc);background:none;cursor:pointer;color:inherit}
.vg-1-btns button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}
.pf.vg-1-now>.tag{background:#e8e8e8;color:#202020}
.pf.vg-1-now figcaption b::before{content:"앱 지금 · ";color:var(--ink2,#666);font-weight:400}

/* 빈 화면 = 앱 EmptyState(제목 titleLarge + 안내 bodyMedium · 그림 없음) */
.vg-1-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:0 25px}
.vg-1-empty b{font:700 16px/1.35 var(--fsr);color:var(--g-t1)}
.vg-1-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--g-t2)}
.vg-1-empty .ac{display:flex;flex-direction:column;gap:6px;width:100%;margin-top:12px}
.vg-1-empty .ac>.vg-1-hx>span{width:100%}

/* ═════ 사무소 — 무대 = 앱 효과 원본(바탕 StageInk #0A0A0C) · 무대 위 부품은 테마와 무관 ═════ */
.pf.vg-1-h .ph.dk,.pf.vg-1-h .ph.lt{background:%STAGE%!important}
.vg-1-h .hmsw.fbsw{position:absolute;inset:0;z-index:0}
.vg-1-h .lqst.hm6,.vg-1-h .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:%STAGE%}
.vg-1-h .trL{background:%STAGE%}
.vg-1-h .trL.trB{background:#111111}
/* 끝 칸 「+」 = 앱 PlusOnStage(64dp = 50px · 유리 흰 .12 + 선 흰 .35) */
.vg-1-h .hmplus{width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.35);color:#F3F1EC;box-shadow:none}
.vg-1-ui{position:absolute;inset:0;z-index:3;pointer-events:none;color:#F3F1EC}
.vg-1-ui button{pointer-events:auto}
.vg-1-tp{position:absolute;left:3px;right:3px;top:27px;height:38px;display:flex;justify-content:space-between}
.vg-1-pib{width:38px;height:38px;display:grid;place-items:center;color:#F3F1EC;border-radius:50%}
.vg-1-bt{position:absolute;left:16px;right:16px;bottom:16px;display:flex;flex-direction:column;align-items:center;gap:11px}
.vg-1-h .hmts{position:relative;width:100%;height:76px;margin:0}
.vg-1-h .hmt{position:absolute;left:0;right:0;top:auto;bottom:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px;padding:0;pointer-events:none}
.vg-1-h .hmt b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font:700 19px/1.28 var(--fsr);color:#F3F1EC;text-shadow:none}
.vg-1-h .hmt span{font-size:11px;line-height:1.45;color:#D2CFC8;text-shadow:none}
.vg-1-h .hmt small{font-size:9.5px;line-height:1.4;color:#A9A59D;text-shadow:none}
.vg-1-ctl{display:flex;align-items:center;gap:11px}
.vg-1-ctl>*{pointer-events:auto}
/* ‹ › = 앱 RoundIcon(48dp = 38px · 유리 원) */
.vg-1-rd{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:#F3F1EC;background:rgba(255,255,255,.12)!important;border:1px solid rgba(255,255,255,.35)!important;box-sizing:border-box}
.vg-1-rd:active{background:rgba(255,255,255,.22)!important}
.vg-1-rd.off{pointer-events:none!important}.vg-1-rd.off svg{opacity:.35}
.vg-1-h .hmdots{display:flex;gap:5px;align-items:center;justify-content:center;height:11px;margin:0}
.vg-1-h .hmdots i{width:4px;height:4px;border-radius:2px;background:rgba(243,241,236,.4);transition:width .2s,background .2s}
.vg-1-h .hmdots i.on{width:11px;background:#F3F1EC}
.vg-1-h .hmdots i.pl{width:8px;height:8px;border-radius:0;background:none;color:rgba(243,241,236,.4);display:grid;place-items:center}
.vg-1-h .hmdots i.pl.on{width:8px;color:#F3F1EC}
.vg-1-emp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:5px}
.vg-1-emp b{font:700 17px/1.3 var(--fsr);color:#F3F1EC}
.vg-1-emp span{font-size:11px;line-height:1.5;color:#D2CFC8}
.vg-1-bt>.vg-1-hx,.vg-1-bt>.vg-1-b{pointer-events:auto}
/* 「무대 안」 배치(설정): 위 막대(테마) 아래 무대 · 맨 아래 시스템 막대 높이는 테마 바탕 */
.vg-1-stg{position:absolute;left:0;right:0;top:74px;bottom:19px;overflow:hidden;background:%STAGE%}
.vg-1-nvs{position:absolute;left:0;right:0;bottom:0;height:19px;display:grid;place-items:center;z-index:2;background:var(--g-bg)}
.vg-1-nvs i{width:72px;height:3px;border-radius:2px;background:var(--g-t2);opacity:.6}
.pf.vg-1-h .ph.lt .sbar{color:#3a3a3a!important;z-index:9}
/* 사무소 정리 — 앱 화면(테마 바탕) · 줄 = surfaceContainer + 14dp + 머리카락 테 · 끄는 줄 = surface + 1.5dp 먹 테 + 그림자 6dp */
.vg-1-ar{position:absolute;inset:0;z-index:8;overflow:hidden}
.vg-1-ar>.vg-1-v{position:absolute;inset:0;background:var(--g-bg)}
.vg-1-ar .bd{position:absolute;left:13px;right:13px;top:80px;bottom:0}
.vg-1-hint{font-size:11px;line-height:1.5;color:var(--g-t2);padding:3px 3px 9px}
.vg-1-list{display:flex;flex-direction:column;gap:6px}
.vg-1-arow{position:relative;display:flex;align-items:center;gap:8px;height:57px;padding:0 3px 0 0;border-radius:11px;background:var(--g-sc);border:1px solid var(--g-hl);box-sizing:border-box;transition:box-shadow 150ms cubic-bezier(.2,0,0,1)}
.vg-1-arow.lift{z-index:2;background:var(--g-sf);border:1.5px solid var(--g-t1);box-shadow:0 6px 12px rgba(0,0,0,.4),0 2px 4px rgba(0,0,0,.3)}
.ph.lt .vg-1-arow.lift{box-shadow:0 6px 12px rgba(0,0,0,.16),0 2px 4px rgba(0,0,0,.1)}
.vg-1-gr{width:35px;height:57px;display:grid;place-items:center;color:var(--g-t2);flex:none;cursor:grab;touch-action:none}
.vg-1-arow .tx{flex:1;min-width:0}
.vg-1-arow .tx b{display:block;font:700 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-arow .tx i{display:block;font:400 9.5px/1.35 var(--fs);font-style:normal;color:var(--g-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-mo2{width:38px;height:46px;display:grid;place-items:center;color:var(--g-t1);flex:none}
.vg-1-tail{height:44px;display:flex;align-items:center;gap:8px;padding:0 13px;border:1px dashed var(--g-hl);border-radius:11px;color:var(--g-t2);font-size:11px;margin-top:6px;box-sizing:border-box;opacity:.85}
/* 표지 = 앱 FramedCover(6dp · markLine 1dp · 안쪽 3dp · 그림자 1dp) */
.vg-1-cv{display:block;flex:none;line-height:0;padding:2px;border:1px solid var(--g-ml);border-radius:5px;background:var(--g-sf);box-shadow:0 1px 2px rgba(0,0,0,.3)}
.ph.lt .vg-1-cv{box-shadow:0 1px 2px rgba(0,0,0,.12)}
.vg-1-cv svg.art{display:block;border-radius:2px}
/* 펼친 화면(사무소): 앱 패널 늘 보임 · 무대 · 옆 요약 판(StageInk.panel .72 + 선 · 20dp) */
.vg-1-w .hmsw.fbsw{left:213px}
.vg-1-warea{position:absolute;left:213px;width:236px;bottom:14px;z-index:3;display:flex;justify-content:center;align-items:center;gap:11px}
.vg-1-sum{position:absolute;left:452px;right:12px;top:10px;bottom:10px;z-index:3;padding:10px 14px 12px;display:flex;flex-direction:column;box-sizing:border-box;
  border-radius:16px;background:rgba(17,17,20,.72);border:1px solid rgba(255,255,255,.07);color:#F3F1EC}
.vg-1-sum .lib{align-self:flex-end;margin:-4px -8px 0 0}
.vg-1-sum .hmsums{position:relative;height:300px;flex:none}
.vg-1-sum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:3px;opacity:0}
.vg-1-sum .hmsum>b{font:700 17px/1.3 var(--fsr);color:#F3F1EC}
.vg-1-sum .hmsum>span.i{font-size:11px;line-height:1.45;color:#D2CFC8}
.vg-1-sum .hmsum>small{font-size:9.5px;color:#A9A59D}
.vg-1-sum .sl{font:500 9.5px var(--fs);color:#A9A59D;margin:10px 0 1px}
.vg-1-sum .rc{display:flex;align-items:center;gap:8px;min-height:35px;padding:0 5px;font-size:11px;color:#D2CFC8;border-radius:8px;cursor:pointer}
.vg-1-sum .rc svg{color:#A9A59D}
.vg-1-sum .hmsum>.vg-1-hx,.vg-1-sum .hmsum>.vg-1-b{margin-top:auto;align-self:center;pointer-events:auto}
.vg-1-sum .hmj{display:flex;align-items:center;gap:8px;min-height:35px;height:35px;border:0;border-radius:8px;background:none!important;color:#D2CFC8;font:400 11px var(--fs);text-align:left;padding:0 5px;cursor:pointer}
.vg-1-sum .hmj.on{color:#F3F1EC;font-weight:700}
.vg-1-sum .hmj i{width:6px;height:6px;border-radius:50%;flex:none}
""".replace("%STAGE%", STAGE)


# ═══════════════════════════ 공통 ═══════════════════════════
def fig(body, dark=True, cls="", label="", sub="", tag="", now=False):
    c = f"v4 vg-1{' vg-1-now' if now else ''}{' ' + cls if cls else ''}"
    return phone(body, "ink", dark, cls=c, label=label, sub=sub, tag=tag or ("앱 지금" if now else ""))


def wfig(body, dark=True, cls="", label="", sub="", w=640, h=540, tag=""):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h, tag=tag)
    return f.replace('class="pf wide"', f'class="pf wide v4 vg-1{" " + cls if cls else ""}"', 1)


def btns(*items):
    return '<div class="vg-1-btns">' + "".join(items) + "</div>"


RPL = '<button type="button" data-vg1r>움직임 다시 보기</button>'


def rpl(f):
    """정지 화면에 들어간 움직임(시트 · 창 · 메뉴 · 알림 괘선)을 다시 재생하는 단추. 화면에 처음 보일 때도 한 번 돈다."""
    return f.replace('class="pf ', 'data-vg1auto class="pf ', 1).replace("</figcaption>", btns(RPL) + "</figcaption>", 1)


def V(inner, cls=""):
    return f'<div class="vg-1-v{" " + cls if cls else ""}">{inner}</div>'


def main_btn(label, kind="fill", g=True, icon=None, cls="", attrs="", isz=15):
    """화면의 주 단추. g면 육각 알약(색 · 높이 · 글은 앱 단추 그대로), 아니면 앱 모양."""
    i = ic(icon, isz, 1.6) if icon else ""
    if g:
        c = " ".join(x for x in ("vg-1-hx", kind if kind != "fill" else "", cls) if x)
        return f'<button type="button" class="{c}" {attrs}><span><i class="sl"></i>{i}{label}</span></button>'
    k = {"line": "txt", "line er": "txt er"}.get(kind, kind)
    c = " ".join(x for x in ("vg-1-b", k, cls) if x)
    return f'<button type="button" class="{c}" {attrs}>{i}{label}</button>'


def app_btn(label, kind="out", icon=None, cls="", attrs="", isz=15):
    """보조 · 카드 안 단추 — 늘 앱 모양."""
    i = ic(icon, isz, 1.6) if icon else ""
    c = " ".join(x for x in ("vg-1-b", kind, cls) if x)
    return f'<button type="button" class="{c}" {attrs}>{i}{label}</button>'


def fab(label, g=True, kind="ink", style="", attrs=""):
    st = f' style="{style}"' if style else ""
    return f'<span class="vg-1-fab"{st}>{main_btn(label, kind, g, icon="plus", attrs=attrs, isz=17)}</span>'


def top(title, small="", sub="", g=True, lead="menu", right="", lead_label="사이드 패널 열기"):
    """앱 CvTopBar. g면 2단 머리(small을 제목 위 작은 세리프로), 아니면 앱 그대로(sub = 제목 아래 부제)."""
    ld = f'<button type="button" class="ib" aria-label="{lead_label}">{ic(lead, 19, 1.5)}</button>' if lead else ""
    if g and small:
        tt = f"<small>{small}</small><b>{title}</b>"
    else:
        tt = f"<b>{title}</b>" + (f"<i>{sub}</i>" if sub else "")
    return f'<div class="vg-1-top">{ld}<span class="tt{"" if lead else " pl"}">{tt}</span>{right}</div>'


def snack(text, action=None, g=True, cls="", style="", attrs=""):
    """앱 스낵바 / 괘선 알림. 동작은 늘 앱 보라 글 단추."""
    st = f' style="{style}"' if style else ""
    rl = '<i class="rl t"></i><i class="rl b"></i>' if g else ""
    ac = f'<button type="button" class="sa">{action}</button>' if action else ""
    c = "vg-1-sn" + (" g" if g else "") + ("" if action else " na") + (" " + cls if cls else "")
    return f'<div class="{c}"{st} {attrs}>{rl}<b>{text}</b>{ac}</div>'


def dim(cls=""):
    return f'<div class="vg-1-dim {cls}"></div>'


def dialog(title, body, ok, g=True, cls="vg-1-in"):
    """앱 ConfirmDialog — 취소(TextButton) · 확인(TextButton + error 글). g면 확인만 칠하지 않은 육각."""
    return (f'<div class="vg-1-dlg {cls}" role="dialog" aria-modal="true"><h4>{title}</h4><p>{body}</p><div class="da">'
            + app_btn("취소", "txt") + main_btn(ok, "line er", g) + "</div></div>")


def menu(rows, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="vg-1-mn {cls}"{st}>{rows}</div>'


def mi(label, icon=None, cls="", attrs="", end="", icls=""):
    i = f'<span class="ico {icls}">{ic(icon, 17, 1.5)}</span>' if icon else ""
    e = f'<span class="end">{end}</span>' if end else ""
    return f'<div class="vg-1-mi {cls}" {attrs}>{i}<span>{label}</span>{e}</div>'


def empty(title, body, actions=""):
    ac = f'<div class="ac">{actions}</div>' if actions else ""
    return f'<div class="vg-1-empty"><b>{title}</b><p>{body}</p>{ac}</div>'


def pi(label, icon, on=False, end=""):
    e = f'<span class="end">{end}</span>' if end else ""
    return f'<div class="vg-1-pi{" on" if on else ""}"><span class="ico">{ic(icon, 17, 1.5)}</span><b>{label}</b>{e}</div>'


def lib_panel(cur="서재", perm=False, active=5, fav=4, cls="vg-1-in"):
    """앱 패널(LibraryPanel) — 반대 색 띠. Civilight · 짧은 금 선 → 사무소 · 서재 · 즐겨찾기 · 조사 수첩 → 구분선 → 기밀 서고 → 빈 칸 → 웹에 연결 · 설정."""
    inner = ('<div class="nm">Civilight</div><div class="ln"></div>'
             + pi("사무소", "hour", cur == "사무소") + pi("서재", "book", cur == "서재", f"진행 중 {active}")
             + pi("즐겨찾기", "vg-1-staro", cur == "즐겨찾기", str(fav)) + pi("조사 수첩", "vg-1-books")
             + "<hr>" + pi("기밀 서고", "lock") + '<span class="vg-1-sp"></span>' + pi("웹에 연결", "vg-1-qr") + pi("설정", "set"))
    return f'<div class="vg-1-pn{" perm" if perm else " " + cls}">{inner}</div>'


# ═══════════════════════════ 사무소 ═══════════════════════════
# (이름, 한 줄 소개, 날짜, 표지, 원고 장, 위키, 빛 색) — 즐겨찾기 넷 = home.js 빛 색 순서
PROJ = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:41", "palace", 3, 12, "#8FB2F2"),
        ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 23:12", "archive", 2, 9, "#C2AE98"),
        ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#BDB6CF"),
        ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "11월 30일", "lab", 1, 7, "#8F72E6")]
N = len(PROJ)
RECENT_CH = [("2장 · 연회 다음 날", "3장 · 동쪽 회랑", "1장 · 연회"), ("2장 · 감찰관의 장부", "1장 · 미결 서랍"),
             ("2장 · 봉인", "1장 · 회랑"), ("1장 · 녹는점",)]


def stage(lit=1, k=0, static=False, wide_=False):
    hue = HUES[k] if lit else "1,1,1,0"
    cls = "lqst hm6 fb" + (" hmb" if static else "")
    ex = ' data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6"' if wide_ else ""
    bud = 230000 if wide_ else (60000 if static else 160000)
    pon = static and not lit
    pst = ' style="opacity:1;transform:none"' if pon else ""
    return (f'<div class="{cls}" data-bud="{bud}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga" data-bgc="{STAGE}"{ex}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus{" on" if pon else ""}" data-vg1="new" aria-label="새 프로젝트"{pst}>{ic("plus", 22, 1.6)}</button></div>')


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
    out.append(f'<i class="pl{" on" if k == N else ""}" data-k="{N}">{ic("plus", 8, 2.2)}</i>')
    return '<div class="hmdots" aria-hidden="true">' + "".join(out) + "</div>"


def ctl(k, g=True, live=False):
    prev = f'<button type="button" class="vg-1-rd{" off" if k == 0 else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("vg-1-l", 17, 1.6)}</button>'
    nxt = f'<button type="button" class="vg-1-rd{" off" if k >= N else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 17, 1.6)}</button>'
    opn = main_btn("열기", "st", g, icon="book", cls="vg-1-open", attrs='data-vg1="open"', isz=14)
    new = main_btn("새 프로젝트", "st", g, icon="plus", cls="vg-1-newb", attrs='data-vg1="new"', isz=14)
    if live:
        mid = opn + new.replace('class="', 'class="vg-1-hide ', 1)
    else:
        mid = opn if k < N else new
    return f'<div class="vg-1-ctl">{prev}{mid}{nxt}</div>'


def top_icons():
    return (f'<div class="vg-1-tp"><button type="button" class="vg-1-pib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>'
            f'<button type="button" class="vg-1-pib" aria-label="서재">{ic("book", 19, 1.5)}</button></div>')


def home_ui(k=0, g=True, live=False, empty_=False, icons=True):
    tp = top_icons() if icons else ""
    if empty_:
        bt = ('<div class="vg-1-bt"><div class="vg-1-emp"><b>사무소가 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div>'
              + main_btn("서재로", "st", g, icon="book", isz=14) + "</div>")
    else:
        texts = "".join(hmt(i, show=(i == k)) for i in range(N + 1)) if live else hmt(k, True)
        bt = f'<div class="vg-1-bt"><div class="hmts">{texts}</div>{ctl(k, g, live)}{dots(None if live else k)}</div>'
    return f'<div class="vg-1-ui">{tp}{bt}</div>'


def new_sheet(g=True, hidden=False, typed=""):
    """앱 NewProjectSheet — 제목 · 한 줄 소개 · 취소 | 만들기. 포커스 = M3 기본 primary(accentTextFieldColors 없음)."""
    h = " vg-1-hide" if hidden else ""
    if typed:
        f1 = f'<div class="vg-1-fld on"><span class="lb">제목</span>{typed}<span class="cur"></span></div>'
    else:
        f1 = '<div class="vg-1-fld on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
    return (f'<div class="vg-1-dim vg-1-shdim vg-1-in{h}" data-vg1="cancel"></div>'
            f'<div class="vg-1-sh vg-1-nps vg-1-in{h}"><span class="hdl"></span><div class="st">새 프로젝트</div>'
            + f1 + '<div class="vg-1-fld"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div>'
            + '<div class="vg-1-acts">' + app_btn("취소", "out", attrs='data-vg1="cancel"') + main_btn("만들기", "fill", g, attrs='data-vg1="cancel"') + "</div></div>")


def arrange(g=True, hidden=False, open_row=None, removed=None, live=True, lift=None):
    """사무소 정리(길게 누르기) — 앱 HomeArrange. g면 부제를 제목 위로(2단 머리) · 「완료」 육각 · 알림 괘선."""
    cnt = N - (1 if removed is not None else 0)
    done = main_btn("완료", "fill", g, cls="sm", attrs='data-vg1="done"')
    right = f'<span style="margin-right:6px;display:inline-flex">{done}</span>'
    tb = top("사무소 정리", small=f'즐겨찾기 <span data-cnt="fav">{cnt}</span>개', sub=f'즐겨찾기 <span data-cnt="fav">{cnt}</span>개',
             g=g, lead="x", right=right, lead_label="닫기").replace('class="ib"', 'class="ib" data-vg1="done"', 1)
    rows = ""
    for i, t in enumerate(PROJ):
        if removed is not None and i == removed:
            continue
        lc = " lift" if lift == i else ""
        st = ' style="transform:translateY(-14px)"' if lift == i else ""
        rows += (f'<div class="vg-1-arow{lc}" data-i="{i}"{st}><span class="vg-1-gr" aria-label="끌어서 순서 바꾸기">{ic("vg-1-grip", 16, 1)}</span>'
                 f'<span class="vg-1-cv">{art(t[3], 26, 37)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<button type="button" class="vg-1-mo2" data-amo aria-label="메뉴">{ic("more", 17, 1.6)}</button></div>')
    tail = f'<div class="vg-1-tail">{ic("plus", 14, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = menu("", cls="vg-1-amn") if live else ""
    ts = snack("사무소에서 뺐어요", "되돌리기", g, cls="vg-1-ats" + (" on vg-1-in" if removed is not None else ""))
    h = " vg-1-hide" if hidden else ""
    op = f' data-open="{open_row}"' if open_row is not None else ""
    return (f'<div class="vg-1-ar{" vg-1-live" if live else ""}{h}"{op}>' + V(
        tb + '<div class="bd"><div class="vg-1-hint">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
        f'<div class="vg-1-list">{rows}</div>{tail}</div>{mn}{ts}') + "</div>")


def hph(f, start=0):
    return f.replace('class="ph ', f'data-hmp="fb" data-start="{start}" data-face="0" class="ph hm vg-1-hph ', 1)


def home_now():
    body = V('<div style="position:absolute;inset:0">' + sw(stage(1, 0, static=True)) + home_ui(0, g=False) + "</div>")
    return fig(body, cls="vg-1-h", now=True, label="사무소(정지 그림)",
               sub="앱 HomeBottom 그대로: 무대 위 ≡ · 서재(링 없음), 아래 이름 · 소개 · 날짜(판 없음 · 글자 그림자 없음) → 유리 원 ‹ › 사이 흰 알약 「열기」(24dp 모서리) → 점. "
                   "오른쪽 ① G와 다른 곳은 「열기」 모양 하나뿐이다(사무소 기본 화면엔 위 막대 · 알림이 없음).")


def home_live():
    trA = '<div style="position:absolute;inset:0">' + sw(stage(1, 0)) + home_ui(0, live=True) + "</div>"
    trB = V(ov_inner())
    body = ('<div class="vg-1-v">'
            f'<div class="lqt tr-hmopen vg-1-lqt" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{trB}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            + new_sheet(hidden=True) + arrange(hidden=True) + "</div>")
    f = fig(body, cls="vg-1-h",
            label="① 사무소 — 기본 (눌러 보기 · 앱 무대 원본)",
            sub="무대 · 넘기기 · 빛 색 · 끝 칸 빛 꺼짐 · 「열기」 녹는 전환(1800ms)은 앱 효과 원본 그대로. 바뀐 것은 가운데 주 단추 하나 — 흰 알약 「열기」가 같은 색 · 같은 높이(38px = 48dp) · 같은 글(15sp 굵게)의 육각 알약으로. "
                "‹ › 유리 원 · 점 · 위 아이콘은 앱 모양. 좌우로 끌거나 ‹ › 로 넘기고, 끝 칸에서 「새 프로젝트」 · 가운데 「+」 → ② 시트, 무대를 0.5초 길게 → 사무소 정리(③), 「열기」 → 개요로 녹아 덮음.")
    f = f.replace("</figcaption>", btns('<button type="button" data-vg1b="back">개요에서 돌아가기(거꾸로)</button>') + "</figcaption>", 1)
    return hph(f)


def home_sheet():
    body = V('<div style="position:absolute;inset:0">' + sw(stage(0, N, static=True)) + home_ui(N) + "</div>" + new_sheet())
    return rpl(fig(body, cls="vg-1-h", label="② 끝 칸 「+」 → 「새 프로젝트」 시트",
                   sub="앱 NewProjectSheet 그대로: 덮개 검정 .32(무대 위도 같은 값) · 시트 = surface #1a1a1a + 위 모서리 28dp(22px) + 끌개 · 제목 명조 20sp · OutlinedTextField 둘(56dp · 4dp · 테 outline) · 취소(테 단추) | 만들기. "
                       "입력 중 칸 = M3 기본 primary 테 2dp · 라벨 · 커서(#eeeeee — 이 시트는 accentTextFieldColors를 쓰지 않아 보라가 아님). 얹은 것: 「만들기」만 육각(앱 채움 primary 그대로). "
                       "시트 위 제목에 2단 머리를 두지 않았다(위 막대가 아님). 오름 450 강조 감속 · 내림 300 강조 가속."))


def home_arrange():
    body = V(arrange(open_row=0))
    return rpl(fig(body, cls="vg-1-h", label="③ 사무소 정리 — ⋮ 메뉴 · 끌기 (눌러 보기)",
                   sub="①에서 길게 누르면(앱: 아래에서 1/10 + 페이드 320ms). 2단 머리: 앱이 제목 아래 두던 부제 「즐겨찾기 4개」를 제목 위 작은 세리프 줄로 옮김(같은 글). 「완료」(앱 채움 Button 40dp = 32px)는 육각. "
                       "줄 = 앱 그대로 surfaceContainer + 14dp + 머리카락 테 · 57px(72dp) · 손잡이 · 표지 액자(앱 금) · ⋮. ⋮ → M3 메뉴(surfaceContainer · 4dp · 줄 38px = 48dp · 첫 줄 「앞으로 옮기기」 꺼짐 .38). "
                       "손잡이를 끌면 줄이 surface + 1.5dp 먹 테 + 그림자 6dp(앱 끌기 그대로). 「즐겨찾기에서 빼기」 → 괘선 알림(④)."))


def home_removed():
    body = V(arrange(removed=2, live=False, lift=1))
    return rpl(fig(body, cls="vg-1-h", label="④ 확인 창 자리 — 사무소는 알림 + 되돌리기",
                   sub="사무소에는 확인 창이 없다(앱 그대로 — 빼기는 되돌릴 수 있어 알림, HomeArrange.kt 141–150). 뺀 뒤: 위 줄 「즐겨찾기 3개」 · 줄 셋 · 둘째 줄은 끄는 중. "
                       "아래 괘선 알림 = 앱 스낵바(surfaceContainer #222)를 모서리 없는 띠로, 위 · 아래 1px 괘선(outline #606060, 양 끝 옅게 · 가운데 5px 마름모)이 가운데에서 양쪽으로 300ms 표준(새 효과), 글은 가운데. "
                       "「되돌리기」는 앱 자리(오른쪽) · 앱 보라 글 단추 · 길게(10초).",
                   tag="(새 효과) 괘선 그어짐"))


def home_empty():
    body = V('<div style="position:absolute;inset:0">' + sw(stage(0, N, static=True)) + home_ui(empty_=True) + "</div>")
    return fig(body, cls="vg-1-h", label="⑤ 빈 사무소 — 즐겨찾기가 없을 때",
               sub="앱 그대로: 빛 꺼진 무대 가운데 유리 「+」, 아래 명조 「사무소가 비어 있어요」(22sp → 17px) + 안내 + 「서재로」. ‹ › · 점 줄은 없다. 얹은 것은 「서재로」 육각 하나(무대 위 주 단추). 그림을 더하지 않았다.")


def home_light():
    tb = top("사무소", right=f'<button type="button" class="ib" aria-label="서재">{ic("book", 19, 1.5)}</button>')
    st = '<div class="vg-1-stg">' + sw(stage(1, 1, static=True)) + home_ui(1, icons=False) + "</div>"
    body = V(st + tb + '<div class="vg-1-nvs"><i></i></div>')
    return fig(body, dark=False, cls="vg-1-h", label="⑥ 밝게 — 「무대 안」 배치(설정)",
               sub="기본(전체 화면)은 밝게에서도 화면 끝까지 같은 먹 무대라 어둡게와 그림이 같다(Home.kt 302 — 배치는 설정, 테마와 무관). 밝게가 드러나는 곳은 「무대 안」 배치: 위 막대(surface #FFFFFF) · 맨 아래 시스템 막대 높이만 테마. "
                   "위 막대는 루트 화면이라 앱 그대로 한 줄 「사무소」(위에 얹을 앱 글이 없음). 무대 위 단추 · 글은 테마와 무관(StageInk).")


def home_wide():
    sums = ""
    for k in range(N + 1):
        if k < N:
            n, intro, d, _cv, ch, wk, _c = PROJ[k]
            rc = "".join(f'<div class="rc">{ic("vg-1-note", 13, 1.5)}{c}</div>' for c in RECENT_CH[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><b>{n}</b>'
                     f'<span class="i">{intro}</span><small>{d} · 원고 {ch}장 · 위키 {wk}</small>'
                     + f'<div class="sl">최근에 쓴 곳</div>{rc}' + main_btn("열기", "st", True, icon="book", attrs='data-vg1="open"', isz=14) + "</div>")
        else:
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="true"><b>새 프로젝트</b>'
                     '<span class="i">여기서 새 프로젝트를 시작해요</span><small>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</small>'
                     + main_btn("새 프로젝트", "st", True, icon="plus", attrs='data-vg1="new"', isz=14) + "</div>")
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i style="background:{PROJ[k][6]}"></i>{PROJ[k][0]}</button>' for k in range(N))
    summ = (f'<div class="vg-1-sum"><span class="vg-1-pib lib">{ic("book", 19, 1.5)}</span>'
            f'<div class="hmsums">{sums}</div><div class="sl">프로젝트 바로 가기</div><div class="hmjs">{jump}</div></div>')
    area = (f'<div class="vg-1-warea"><button type="button" class="vg-1-rd off" data-hm="prev" aria-label="이전 프로젝트">{ic("vg-1-l", 17, 1.6)}</button>'
            f'{dots()}<button type="button" class="vg-1-rd" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 17, 1.6)}</button></div>')
    body = V(sw(stage(1, 0, wide_=True), style="left:213px") + lib_panel("사무소", perm=True) + summ + area, cls="vg-1-w")
    f = wfig(body, cls="vg-1-h", label="⑦ 펼친 화면(폴드8 안쪽) — 패널 · 무대 · 옆 요약 (눌러 보기)",
             sub="앱 HomeWide 그대로: 왼쪽 앱 패널이 늘 보임(반대 색 띠 #eeeeee · 지금 「사무소」 = bandSelection 면 + 보라 3dp 막대) · 가운데 무대 · 오른쪽 요약 판(StageInk.panel .72 + 옅은 선 · 20dp — 앱은 흐림 설정이면 뒤 무대를 흐림). "
                 "요약: 이름 · 소개 · 「날짜 · 원고 N장 · 위키 N」 · 「최근에 쓴 곳」 장 셋 · 「열기」 · 「프로젝트 바로 가기」(지금 = 굵게). 얹은 것: 「열기」 육각 하나. 줄 44dp(35px)는 앱 그대로(검토 표).")
    return f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph hm vg-1-hph ', 1)


HOME_JS = r"""<script>
window.VG1=window.VG1||(()=>{
  const rm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay=(el,c='vg-1-in')=>{if(!el)return;el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
  const arm=()=>{
    document.querySelectorAll('[data-vg1r]').forEach(b=>b.addEventListener('click',()=>{const f=b.closest('figure');f.querySelectorAll('.vg-1-in').forEach(x=>replay(x));}));
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.querySelectorAll('.vg-1-in').forEach(x=>replay(x));io.unobserve(e.target);}}),{threshold:.45});
    document.querySelectorAll('figure[data-vg1auto]').forEach(f=>io.observe(f));};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',arm);else arm();
  return {rm,replay};
})();
document.addEventListener('DOMContentLoaded',()=>{
  const MAP={'유리등 항로':'은빛 궁전의 밤','소금 공국 연대기':'왕립 감찰원 기록','잿빛 정원의 아이들':'동쪽 회랑의 편지','등대지기 노트':'실버리움 연구 노트'};
  const fix=s=>{let o=s||'';for(const k in MAP)o=o.split(k).join(MAP[k]);return o;};
  const P=__PROJ__, N=P.length;
  // 「열기」 녹는 전환 — 묶음의 data-lq2 「tr:hmopen」은 같은 이름의 다른 보기까지 함께 돌리므로, 내 보기에만 진행을 건다
  const fill=(ph,k)=>{ph.querySelectorAll('.vg-1-ovn').forEach(x=>x.textContent=P[k][0]);ph.querySelectorAll('.vg-1-ovi').forEach(x=>x.textContent=P[k][1]);
    ph.querySelectorAll('.trB .vg-1-ocv svg.art').forEach(x=>{const t=document.createElement('template');t.innerHTML=P[k][2];x.replaceWith(t.content.firstElementChild);});};
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const melt=(ph,back)=>{const l=L(),cv=ph.querySelector('.vg-1-lqt canvas.lqo'),v=l&&cv?l.views.find(x=>x.el===cv):null;if(!v)return;
    const at=v.t||0;if(back&&at<.5)return;if(!back&&at>.5)return;v.freeze=null;
    if(VG1.rm()){const h=ph.querySelector('.vg-1-lqt');h.style.transition='opacity 150ms linear';h.style.opacity='0';
      setTimeout(()=>{v.an={m:{t0:-1e9,dur:1,rev:!!back}};v.dirty=true;l.freeze('.vg-1-nil',null);h.style.opacity='1';},150);return;}
    const d=back?1500:1800;v.an={m:{t0:performance.now(),dur:d,rev:!!back}};v.dirty=true;l.freeze('.vg-1-nil',null);
    setTimeout(()=>{v.dirty=true;l.freeze('.vg-1-nil',null);},d+60);};
  document.querySelectorAll('[data-vg1b=back]').forEach(b=>b.addEventListener('click',()=>{const ph=b.closest('figure').querySelector('.ph');if(ph)melt(ph,true);}));
  document.querySelectorAll('.ph.vg-1-hph').forEach(ph=>{
    const sw=ph.querySelector('.hmsw');
    const tidy=()=>{if(sw){const a=sw.getAttribute('aria-label'),b=fix(a);if(a!==b)sw.setAttribute('aria-label',b);}
      const lv=ph.querySelector('.hmlive');if(lv){const t=fix(lv.textContent);if(t!==lv.textContent)lv.textContent=t;}};
    if(sw)new MutationObserver(tidy).observe(sw,{attributes:true,attributeFilter:['aria-label']});
    const lv=ph.querySelector('.hmlive');if(lv)new MutationObserver(tidy).observe(lv,{childList:true,characterData:true,subtree:true});tidy();
    const cur=()=>{const t=ph.querySelector('.hmt[aria-hidden="false"],.hmsum[aria-hidden="false"]');return t?+t.dataset.k:0;};
    const js=[...ph.querySelectorAll('.hmj')];
    let last=-1;
    const sync=()=>{const k=cur();if(k===last)return;last=k;
      ph.querySelectorAll('[data-hm=prev]').forEach(b=>b.classList.toggle('off',k===0));
      ph.querySelectorAll('[data-hm=next]').forEach(b=>b.classList.toggle('off',k>=N));
      ph.querySelectorAll('.vg-1-ctl .vg-1-open').forEach(b=>b.classList.toggle('vg-1-hide',k>=N));
      ph.querySelectorAll('.vg-1-ctl .vg-1-newb').forEach(b=>b.classList.toggle('vg-1-hide',k<N));
      js.forEach((j,i)=>j.classList.toggle('on',i===k));};
    ph.querySelectorAll('.hmt,.hmsum').forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));
    sync();
    const sh=ph.querySelector('.vg-1-nps'),shd=ph.querySelector('.vg-1-shdim'),ar=ph.querySelector('.vg-1-ar');
    const sheet=on=>{if(!sh)return;if(on){sh.classList.remove('vg-1-hide','vg-1-out');shd.classList.remove('vg-1-hide');VG1.replay(sh);VG1.replay(shd);}
      else{sh.classList.remove('vg-1-in');sh.classList.add('vg-1-out');shd.classList.add('vg-1-hide');setTimeout(()=>{sh.classList.add('vg-1-hide');sh.classList.remove('vg-1-out');},VG1.rm()?150:300);}};
    const openAr=()=>{if(!ar)return;ar.classList.remove('vg-1-hide');VG1.replay(ar);};
    ph.addEventListener('click',e=>{const b=e.target.closest('[data-vg1]');if(!b)return;const a=b.dataset.vg1;
      if(a==='new')sheet(true);
      else if(a==='cancel')sheet(false);
      else if(a==='done'&&ar&&ph.querySelector('.lqt'))ar.classList.add('vg-1-hide');
      else if(a==='open'){const k=cur();if(k>=N)return;fill(ph,k);melt(ph,false);}});
    if(sw)ph.addEventListener('keydown',e=>{if(e.key!=='Enter'||e.target!==sw)return;e.preventDefault();e.stopPropagation();const k=cur();
      if(k>=N){sheet(true);return;}fill(ph,k);melt(ph,false);},true);
    if(sw&&ar){let lp=null,x0=0,y0=0;
      sw.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;x0=e.clientX;y0=e.clientY;clearTimeout(lp);
        lp=setTimeout(()=>{lp=null;openAr();},500);});
      sw.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-x0,e.clientY-y0)>8){clearTimeout(lp);lp=null;}});
      ['pointerup','pointercancel'].forEach(t=>sw.addEventListener(t,()=>{clearTimeout(lp);lp=null;}));}
  });
  // 사무소 정리 — ⋮ 메뉴 · 옮기기 · 빼기 + 되돌리기
  const MI=__MI__;
  document.querySelectorAll('.vg-1-ar.vg-1-live').forEach(ar=>{
    const list=ar.querySelector('.vg-1-list'),mn=ar.querySelector('.vg-1-amn'),ts=ar.querySelector('.vg-1-ats'),cnts=ar.querySelectorAll('[data-cnt=fav]');
    let open=null,undo=null,tt=null;
    const rows=()=>[...list.querySelectorAll('.vg-1-arow')];
    const li=(a,t,i,off)=>`<div class="vg-1-mi${off?' off':''}" data-act="${a}"><span class="ico">${MI[i]}</span><span>${t}</span></div>`;
    const close=()=>{mn.classList.remove('on');open=null;};
    const show=r=>{const rs=rows(),i=rs.indexOf(r);open=r;
      mn.innerHTML=li('up','앞으로 옮기기','up',i===0)+li('dn','뒤로 옮기기','dn',i===rs.length-1)+li('lib','서재에서 보기','book')+'<hr>'+li('rm','즐겨찾기에서 빼기','star');
      mn.classList.add('on');VG1.replay(mn);
      const k=ar.getBoundingClientRect().width/ar.offsetWidth,rr=r.getBoundingClientRect(),a=ar.getBoundingClientRect();
      let top=(rr.bottom-a.top)/k-8;const h=mn.offsetHeight;if(top+h>ar.offsetHeight-8)top=(rr.top-a.top)/k-h+8;mn.style.top=top+'px';mn.style.right='16px';mn.style.transformOrigin='top right';};
    const count=()=>cnts.forEach(c=>c.textContent=rows().length);
    const say=()=>{ts.classList.add('on');VG1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},10000);};
    ar.addEventListener('click',e=>{
      const m=e.target.closest('[data-amo]'),a=e.target.closest('[data-act]'),u=e.target.closest('.vg-1-ats .sa');
      if(a&&open){const r=open,v=a.dataset.act;close();
        if(v==='up'&&r.previousElementSibling)list.insertBefore(r,r.previousElementSibling);
        if(v==='dn'&&r.nextElementSibling)list.insertBefore(r.nextElementSibling,r);
        if(v==='rm'){undo={r,next:r.nextElementSibling};r.remove();count();say();}
        return;}
      if(m){show(m.closest('.vg-1-arow'));return;}
      if(mn.classList.contains('on')){close();return;}
      if(u&&undo){list.insertBefore(undo.r,undo.next);undo=null;count();ts.classList.remove('on');}
    });
    if(ar.dataset.open!=null)requestAnimationFrame(()=>show(rows()[+ar.dataset.open]));
    // 끌기 — 손잡이를 잡으면 그 줄이 앱 끌기 모양(surface + 1.5dp 먹 테 + 그림자 6dp)으로 손을 따라 자리를 바꾼다
    list.addEventListener('pointerdown',e=>{const g=e.target.closest('.vg-1-gr');if(!g)return;const rw=g.closest('.vg-1-arow');e.preventDefault();close();
      const k=ar.getBoundingClientRect().width/ar.offsetWidth;let y0=e.clientY;rw.classList.add('lift');try{g.setPointerCapture(e.pointerId);}catch(_){}
      const mv=ev=>{let dy=(ev.clientY-y0)/k;const h=rw.offsetHeight+6;
        if(dy>h/2&&rw.nextElementSibling){list.insertBefore(rw.nextElementSibling,rw);y0+=h*k;dy-=h;}
        else if(dy<-h/2&&rw.previousElementSibling){list.insertBefore(rw,rw.previousElementSibling);y0-=h*k;dy+=h;}
        rw.style.transform=`translateY(${dy}px)`;};
      const up=()=>{rw.classList.remove('lift');rw.style.transform='';g.removeEventListener('pointermove',mv);g.removeEventListener('pointerup',up);g.removeEventListener('pointercancel',up);};
      g.addEventListener('pointermove',mv);g.addEventListener('pointerup',up);g.addEventListener('pointercancel',up);});
  });
});
</script>"""
HOME_JS = (HOME_JS.replace("__PROJ__", json.dumps([[p[0], p[1], art(p[3], 88, 50)] for p in PROJ], ensure_ascii=False))
           .replace("__MI__", json.dumps({"up": ic("vg-1-up", 17, 1.5), "dn": ic("vg-1-dn", 17, 1.5), "book": ic("book", 17, 1.5),
                                          "star": ic("vg-1-staro", 17, 1.5)}, ensure_ascii=False)))

# ═══ 사무소 표 ═══
HOME_REF = [
    ("무대 · 넘기기 · 「열기」 전환", "앱 효과 원본 그대로(바탕 StageInk #0A0A0C)", "—(얹지 않음)", "유리 모래시계 · 빛 색 · 끝 칸 빛 꺼짐 · 넘기기 320ms · 녹는 전환 1800ms(Home.kt · core/effects)"),
    ("무대 아래 글", "앱 그대로(판 · 그림자 없음)", "—", "이름 24sp · 소개 14sp · 날짜 12sp · 건너뛰는 페이드(Home.kt 662–678)"),
    ("「열기」 · 「새 프로젝트」 · 「서재로」", "육각 알약 — 앱 흰 알약과 같은 색 #F3F1EC · 글 #0A0A0C · 48dp · 15sp 굵게", "육각 알약: 뽑기 · 관찰 · 의뢰 · 확인 창 · 가상 실험 — 5", "자리 · 아이콘 · 글(StageButton, Home.kt 730–747)"),
    ("‹ › · 「+」 · 점", "앱 그대로(유리 원)", "—", "RoundIcon 48dp · PlusOnStage 64dp · PageDots(593–700)"),
    ("새 프로젝트 시트", "「만들기」만 육각 · 나머지 앱 M3 시트", "육각 알약 — 5", "시트 · 제목 · 입력칸 두 개 · 포커스 primary · 취소 | 만들기(Library.kt 482–530)"),
    ("사무소 정리 위 막대", "2단 머리: 앱 부제 「즐겨찾기 N개」를 제목 위 작은 세리프로 · 「완료」 육각", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "닫기 · 제목 · 부제 글 · 「완료」 자리(HomeArrange.kt 155–160)"),
    ("정리 줄 · 메뉴 · 끌기", "앱 그대로", "—", "72dp 줄 · 14dp · 표지 액자 · 메뉴 넷 · 꺼짐 조건 · 끌기 그림자 6dp(303–345)"),
    ("알림", "괘선 알림(모서리 없는 띠 + 위아래 괘선 + 가운데 글) · 되돌리기 = 앱 보라 글", "괘선 알림: 토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "글 · 길게(10초) · 동작 자리(141–150)"),
    ("펼친 화면", "「열기」 육각 하나 · 그 밖 앱 그대로", "—", "패널 반대 색 띠 · 요약 판(.72 + 선 · 20dp) · 최근에 쓴 곳 · 바로 가기(764–850)"),
]
HOME_SPEC = [
    ("육각 알약(무대)", "높이 38px(48dp) · 양 끝 11px 뾰족 · 안쪽 마름모 4px(#0A0A0C .4) · 좌우 24px · 아이콘 14px · 글 12px(15sp) 700 · 면 #F3F1EC", "눌림 = 글색 .12 덮음(앱 리플 자리)", "150ms 표준(덮음만)"),
    ("‹ › (앱)", "38px 원 · 흰 .12 + 1px 흰 .35 · 아이콘 17px(22dp) · 간격 11px(14dp)", "꺼짐 = 아이콘 .35", "—"),
    ("「+」(앱)", "50px(64dp) · 흰 .12 + 1px 흰 .35 · + 22px", "—", "빛 반쯤 꺼진 뒤 0.92 → 1배(앱)"),
    ("시트(앱 M3)", "surface #1a1a1a / #FFFFFF · 위 모서리 22px(28dp) · 끌개 25×3px · 좌우 16px(20dp) · 제목 16px(20sp) 명조 700 · 칸 44px(56dp) 3px(4dp) · 칸 사이 13px(16dp)", "포커스 = primary 2dp 테 · 라벨 · 커서", "오름 450 강조 감속 · 내림 300 강조 가속(M3 기본은 스프링 — 시안 근사)"),
    ("위 막대 2단 머리", "막대 50px(64dp) · 위 줄 9px(11sp) 명조 400 자간 .06em #b4b4b4 / #646464 · 아래 줄 16px(20sp) 명조 700 · 두 줄 사이 1px", "—", "—"),
    ("「완료」 육각", "32px(40dp — 누르는 자리는 48dp) · 채움 primary · 글 11px(14sp) 600", "눌림 .12", "—"),
    ("정리 줄(앱)", "57px(72dp) · 11px(14dp) 모서리 · surfaceContainer + 1px 머리카락 · 손잡이 35×57 · 표지 32×43 액자 · ⋮ 38px", "끄는 중 = surface + 1.5dp 먹 테 + 그림자 6dp · 메뉴 꺼짐 .38", "그림자 150ms 표준"),
    ("메뉴(앱 M3)", "surfaceContainer · 3px(4dp) · 위아래 6px · 줄 38px(48dp) · 아이콘 17px · 글 11px · 구분선 1px 머리카락", "꺼짐 .38", "150ms 강조 감속 0.8 → 1배 + 투명도(오른쪽 위 기준)"),
    ("괘선 알림", "좌우 10px · 높이 ≥ 42px · 면 surfaceContainer · 모서리 0 · 괘선 1px outline(양 끝 14%에서 옅어짐) + 가운데 마름모 5px #b4b4b4 · 글 11px 가운데 · 동작 38px 보라 600", "—", "들어옴 150 강조 감속(0.8 → 1배) · 괘선 300 표준(가운데 → 양쪽, 새 효과) · 10초"),
    ("덮개", "검정 .32(어둡게 · 밝게 같음 — 흐림 기기는 뒤 흐림 16dp 함께, 시안은 흐림 없이)", "—", "열기 200 · 닫기 150"),
]
HOME_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 서재 · ‹ › · 「열기」 38px(48dp) · 「+」 50px · 정리 줄 57px · ⋮ 38×46 · 메뉴 줄 38px · 「완료」 32px(누르는 자리 48dp)", "펼친 요약의 장 · 바로 가기 줄 35px = 앱 44dp(앱 그대로, 48dp 미달)"),
    ("사용성", "글 · 대비", "무대 글은 앱 그대로(판 없이 빛 위) — 제목 #F3F1EC · 소개 #D2CFC8는 빛 가운데서도 읽힘, 날짜 #A9A59D는 빛 띠와 겹치면 대비가 내려감(앱과 같음) · 알림 글 #eeeeee / #222 13:1", "G는 무대 글을 건드리지 않음"),
    ("사용성", "육각이 누르기 · 읽기를 해치는지", "양 끝 11px씩 뾰족해져 눌리는 면이 약 7% 줄지만 높이 · 폭 · 글은 앱과 같음. 뾰족한 끝은 손가락보다 작아 누름 판정은 감싼 칸 전체", "—"),
    ("사용성", "흐름 · 손가락 자리", "모두 앱 그대로 — 바뀐 것은 단추 윤곽 · 부제 자리 · 알림 윤곽뿐", "—"),
    ("사용성", "동작 줄이기", "시트 · 메뉴 · 알림 = 투명도 150, 괘선 그어짐 = 없음(바로 다 그어진 선), 녹는 전환 = 150ms 교차 페이드(앱 규칙)", "body.rm · prefers-reduced-motion"),
    ("난잡함", "장식 종류(한 화면)", "① 육각 1 / ② 육각 1(시트) / ③ 2단 머리 · 육각 = 2 / ④ 2단 머리 · 육각 · 괘선 = 3 / ⑦ 육각 1", "본문 영역 장식 0"),
    ("난잡함", "금 · 남청 · 보라", "금: 정리 표지 액자 3–4(앱) / 남청: 0 / 보라: 알림 동작 1 · 펼침 패널 막대 1(앱)", "모두 앱 표식 그대로"),
    ("느낌", "은빛 궁전 느낌이 나는가", "사무소 ①은 앱과 다른 곳이 「열기」 윤곽 하나라, 나란히 놓지 않으면 알아보기 어렵다. 무대(액체 은 · 유리)가 이미 앱의 은빛을 맡고 있어 G가 더한 것은 거의 묻힌다. ③ · ④(2단 머리 + 괘선)에서야 게임 화면의 머리 · 토스트가 떠오른다.", "솔직한 평: 사무소에서는 「느낌」이 거의 늘지 않음"),
]


# ═══════════════════════════ 서재 ═══════════════════════════
CSS += r"""
/* ═════ 서재 — 앱 배치 그대로(위 줄 ≡ · 글자표 · 파일 열기 → 큰 「서재」 → 이어 쓰기 카드 → 구역 머리 → 책장) ═════ */
.vg-1-lrow{position:absolute;left:3px;right:3px;top:28px;height:38px;display:flex;align-items:center;z-index:2}
.vg-1-lrow .ib{width:38px;height:38px;display:grid;place-items:center;color:var(--g-t1);flex:none;border-radius:50%}
.vg-1-wm{flex:1;padding-left:3px;font:600 9px/1 var(--fsr);letter-spacing:2.4px;color:var(--g-mk)}
.vg-1-lsc{position:absolute;left:0;right:0;top:70px;bottom:0;overflow:hidden}
.vg-1-ltt{padding:0 16px 9px}
.vg-1-ltt b{display:block;font:700 24px/28px var(--fsr);color:var(--g-t1)}
.vg-1-ltt i{display:block;font-style:normal;font-size:9.5px;color:var(--g-meta);margin-top:1px}
.vg-1-hero{margin:0 13px 11px;padding:13px;background:var(--g-sf);border:1px solid var(--g-hl);border-radius:13px;box-shadow:0 1px 2px rgba(0,0,0,.3);cursor:pointer;display:flex;flex-direction:column;gap:9px;box-sizing:border-box}
.ph.lt .vg-1-hero{box-shadow:0 1px 2px rgba(0,0,0,.1)}
.vg-1-hr1{display:flex;gap:13px}
.vg-1-hinf{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px;padding-top:2px}
.vg-1-hl{font:700 9.5px/1.3 var(--fs);color:var(--g-sub)}
.vg-1-ht{font:700 16px/20px var(--fsr);color:var(--g-t1);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vg-1-hc{display:flex;align-items:center;gap:5px;font:600 11px/1.4 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-hm{font-size:9.5px;color:var(--g-meta);line-height:1.35}
.vg-1-q{padding:2px 0 2px 9px;box-shadow:inset 2px 0 0 var(--g-ml);font:400 11px/18px var(--fsr);color:var(--g-t2);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.vg-1-q b{font:700 9.5px var(--fs);color:var(--g-t2);margin-right:5px}
.vg-1-shd{display:flex;align-items:center;justify-content:space-between;padding:0 6px 0 13px}
.vg-1-shd h3{margin:0;font:700 12px/1.2 var(--fs);color:var(--g-t1)}
.vg-1-shd .ac{height:38px;display:flex;align-items:center;gap:1px;padding:0 3px 0 8px;font-size:10px;color:var(--g-t2);cursor:pointer;border-radius:8px}
.vg-1-shelf{display:flex;gap:11px;padding:3px 13px 0;align-items:flex-start;overflow-x:auto;scrollbar-width:none}
.vg-1-shelf::-webkit-scrollbar{display:none}
.vg-1-bk{flex:none;cursor:pointer;display:flex;flex-direction:column;gap:5px;touch-action:pan-x}
.vg-1-bk .vg-1-cv{box-sizing:border-box}
.vg-1-cp{display:flex;align-items:flex-start;gap:3px}
.vg-1-cp .tl{flex:1;min-width:0;font:700 10.5px/14px var(--fs);color:var(--g-t1);padding-top:4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vg-1-bst{color:var(--g-mk);padding-top:5px;flex:none;line-height:0}
.vg-1-cp .vg-1-orb{margin-top:6px}
.vg-1-cp .mo{width:22px;height:22px;display:grid;place-items:center;color:var(--g-t2);flex:none;border-radius:50%;margin-right:-4px}
.vg-1-dt{font-style:normal;font-size:9.5px;color:var(--g-meta);line-height:1.3}
.vg-1-lempty{width:100%;padding:6px 0}
.vg-1-first{position:absolute;left:0;right:0;top:70px;bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:20px}
/* 펼친 화면(서재): 왼쪽 기둥 + 오른쪽 격자 */
.vg-1-pil{position:absolute;left:22px;top:12px;bottom:18px;width:205px;display:flex;flex-direction:column;gap:13px}
.vg-1-pil .vg-1-lrow{position:static;height:38px;margin-left:-8px}
.vg-1-pil .vg-1-ltt{padding:0}
.vg-1-pil .vg-1-hero{margin:0;flex:1;padding:14px;border-radius:14px;justify-content:space-between}
.vg-1-pil .vg-1-hero .vg-1-cv{align-self:center}
.vg-1-pil .vg-1-q{-webkit-line-clamp:4}
.vg-1-rc2{position:absolute;left:249px;right:0;top:0;bottom:0}
.vg-1-rc2 .tools{display:flex;justify-content:flex-end;padding:5px 3px 0}
.vg-1-rc2 .vg-1-shd{padding:0 10px 0 0}
.vg-1-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px 16px;padding:8px 22px 0 0}
"""

RECENT = "p1"
BOOKS = [  # 즐겨찾기가 맨 앞, 그다음 홈 순서 — 사무소 즐겨찾기 넷과 같은 세계(진행 중 5 · 보관 1)
    {"id": "p1", "t": "은빛 궁전의 밤", "k": "palace", "d": "오늘 9:41", "fav": True, "arch": False},
    {"id": "p2", "t": "왕립 감찰원 기록", "k": "archive", "d": "어제 23:12", "fav": True, "arch": False},
    {"id": "p3", "t": "동쪽 회랑의 편지", "k": "letters", "d": "12월 14일", "fav": True, "arch": False},
    {"id": "p4", "t": "실버리움 연구 노트", "k": "lab", "d": "11월 30일", "fav": True, "arch": False},
    {"id": "p5", "t": "회색 탑의 겨울", "k": "silver", "d": "11월 21일", "fav": False, "arch": False},
    {"id": "p6", "t": "유리 정원 초고", "k": "cabinet", "d": "10월 2일", "fav": False, "arch": True},
]
BW = 82   # 폰 책장 한 칸 104dp


def cover(kind, w, h):
    """앱 FramedCover — 밖 w×h(액자 1px + 안쪽 2px 포함)."""
    return f'<span class="vg-1-cv" style="width:{w}px;height:{h}px">{art(kind, w - 6, h - 6)}</span>'


def book(b, w=BW, writing=False):
    h = round(w * 4 / 3)
    star = f'<span class="vg-1-bst">{ic("vg-1-starf", 10, 1.2)}</span>' if b["fav"] else ""
    orb = '<span class="vg-1-orb"></span>' if writing else ""
    return (f'<div class="vg-1-bk" data-id="{b["id"]}" style="width:{w}px">{cover(b["k"], w, h)}'
            f'<div class="vg-1-cp">{star}<span class="tl">{b["t"]}</span>{orb}<span class="mo" data-mo aria-label="메뉴">{ic("more", 14, 1.6)}</span></div>'
            f'<i class="vg-1-dt">{b["d"]}</i></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def lib_row(lead=True, fopen=True):
    ld = f'<button type="button" class="ib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>' if lead else ""
    return (f'<div class="vg-1-lrow">{ld}<span class="vg-1-wm">CIVILIGHT</span>'
            + (f'<button type="button" class="ib" aria-label="파일 열기">{ic("vg-1-fopen", 19, 1.5)}</button>' if fopen else "") + '</div>')


def lib_title(a=5, r=1):
    return f'<div class="vg-1-ltt"><b>서재</b><i data-cnt="meta">진행 중 {a} · 보관 {r}</i></div>'


def lib_hero(pillar=False):
    cw = 92 if pillar else 76
    q = ('<div class="vg-1-q"><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div>')
    inf = ('<span class="vg-1-hl">이어 쓰기</span><span class="vg-1-ht">은빛 궁전의 밤</span>'
           '<span class="vg-1-hc"><span class="vg-1-orb"></span>2장 · 연회 다음 날</span>'
           '<span class="vg-1-hm">오늘 9:41 · 원고 3장 · 위키 12</span>')
    btn = app_btn("이어 쓰기", "fill", icon="vg-1-note", cls="wd")
    if pillar:
        return (f'<div class="vg-1-hero" data-hero><div style="display:flex;flex-direction:column;gap:8px"><span class="vg-1-hl">이어 쓰기</span>'
                f'{cover("palace", cw, round(cw * 4 / 3))}<span class="vg-1-ht">은빛 궁전의 밤</span>'
                '<span class="vg-1-hc"><span class="vg-1-orb"></span>2장 · 연회 다음 날</span><span class="vg-1-hm">오늘 9:41 · 원고 3장 · 위키 12</span></div>'
                f'<div style="display:flex;flex-direction:column;gap:9px">{q}{btn}</div></div>')
    return (f'<div class="vg-1-hero" data-hero><div class="vg-1-hr1">{cover("palace", cw, round(cw * 4 / 3))}'
            f'<div class="vg-1-hinf">{inf}</div></div>{q}{btn}</div>')


def lib_head(tab=0, active=5, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="vg-1-shd"><h3>{t}</h3><span class="ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div>'


def library_body(g=True, tab=0, extra=""):
    return V(lib_row() + '<div class="vg-1-lsc">' + lib_title() + lib_hero() + lib_head(tab)
             + f'<div class="vg-1-shelf">{shelf_books(tab)}</div></div>'
             + fab("새 프로젝트", g, "ink") + extra)


def lib_menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(mi("즐겨찾기 해제" if fav else "즐겨찾기에 추가", "vg-1-starf" if fav else "vg-1-staro", icls="mk", attrs='data-act="fav"'))
    rows.append(mi("이름 · 소개 수정", "vg-1-edit", attrs='data-act="ren"'))
    rows.append(mi("파일로 내보내기", "vg-1-export", attrs='data-act="exp"'))
    if not archived:
        rows.append(mi("보관", "vg-1-arch", attrs='data-act="arc"'))
    else:
        rows.append(mi("되돌리기", "vg-1-unarch", attrs='data-act="res"'))
        rows.append(mi("삭제", "vg-1-del", cls="er", attrs='data-act="del"'))
    return "".join(rows)


def lib_now():
    return fig(library_body(False), cls="vg-1-l", now=True, label="서재",
               sub="앱 그대로: 위 줄 ≡ · 금 글자표 「CIVILIGHT」 · 파일 열기 → 큰 명조 「서재」(30sp) + 「진행 중 5 · 보관 1」 → 이어 쓰기 카드(16dp · 머리카락 테 · 그림자 1dp) → 「진행 중 / 보관 1 ›」 → 책장(104dp · 금 액자) · 떠 있는 먹 단추 「새 프로젝트」(18dp 모서리).")


def lib_live():
    extra = menu("", cls="vg-1-lmn") + snack("「회색 탑의 겨울」을 보관했어요", "되돌리기", cls="vg-1-lts", style="bottom:74px")
    return fig(library_body(True, 0, extra), cls="vg-1-live vg-1-l",
               label="① 서재 — 기본 (눌러 보기)",
               sub="앱과 다른 곳은 둘: 떠 있는 「새 프로젝트」가 같은 먹 채움 · 같은 높이(44px = 56dp)의 육각 알약, 알림이 괘선 알림. 위 줄 · 큰 제목은 앱이 이미 글자표(위) · 큰 「서재」(아래) 두 단이라 그대로 뒀다. "
                   "⋮ 또는 표지를 길게 → 앱 메뉴. 「보관」 → 책이 빠지고 「진행 중 4 · 보관 2」, 괘선 알림 + 보라 「되돌리기」(떠 있는 단추 위 — 앱 Scaffold 자리). 「보관 1 ›」 → 같은 자리에 보관 책장.")


def lib_sheet():
    return rpl(fig(library_body(True, 0, new_sheet(typed="은빛")), cls="vg-1-l",
                   label="② 「새 프로젝트」 시트 — 입력 중",
                   sub="떠 있는 「새 프로젝트」를 누르면(앱 NewProjectSheet — 사무소 끝 칸과 같은 시트). 제목 칸 「은빛」 입력 중 = M3 기본 primary 2dp 테 · 라벨 · 커서, 둘째 칸은 비어 라벨이 칸 안. "
                       "「만들기」는 늘 켜짐(앱 그대로 — 비면 이름 없이 만들지 않고 제목을 채움). 얹은 것: 「만들기」 육각 · 시트 뒤 떠 있는 단추 육각(덮개 아래)."))


def lib_menu():
    mn = menu(lib_menu_rows(archived=True), cls="vg-1-in", style="left:40px;top:372px;transform-origin:bottom left")
    return rpl(fig(library_body(True, 1, mn), cls="vg-1-l",
                   label="③ 「보관 1 ›」 → 보관 책장 · ⋮ 메뉴",
                   sub="머리가 「보관」 + 「진행 중 5 ›」로 바뀐다. 메뉴 = 앱 CvDropdownMenu 그대로(surfaceContainer #222 · 4dp · 그림자 3dp · 줄 38px = 48dp): 이름 · 소개 수정 · 파일로 내보내기 · 되돌리기 · 삭제(error 글 · 칠하지 않음). "
                       "보관한 책엔 즐겨찾기 줄이 없다(앱 그대로). 메뉴에는 G가 얹는 것이 없다."))


def lib_delete():
    d = dialog("「유리 정원 초고」를 삭제할까요?",
               "프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.", "영구 삭제")
    return rpl(fig(library_body(True, 1, dim("vg-1-in") + d), cls="vg-1-l",
                   label="④ 영구 삭제 확인 창",
                   sub="보관 책장 ⋮ › 삭제. 창 = 앱 M3 AlertDialog 그대로(surfaceContainer #222 · 28dp · 제목 명조 22sp · 본문). 앱은 두 단추 모두 글 단추(TextButton)라, G는 확인 「영구 삭제」만 "
                       "칠하지 않은 육각(테 #8c8c8c 3 : 1 · 글 error #F2B8B5)으로 — 채우면 위험 단추가 화면에서 가장 무거워지므로 채우지 않았다. 「취소」는 앱 글 단추 그대로, 자리도 앱 그대로(오른쪽 아래, 확인이 끝)."))


def lib_empty(g=True):
    acts = main_btn("새 프로젝트", "fill", g, cls="wd") + app_btn("예시 세계 만들기", "out", cls="wd")
    body = V(lib_row() + '<div class="vg-1-first">' + empty(
        "첫 세계를 만들어 보세요",
        "프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>"
        "처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.", acts) + "</div>")
    return fig(body, cls="vg-1-l", label="⑤ 빈 서재 — 첫 실행",
               sub="앱 FirstRun = EmptyState 그대로(명조 제목 + 안내 + 단추 둘, 그림 없음 · 떠 있는 단추 없음). 이 면의 주 단추 「새 프로젝트」(채움)만 육각, 「예시 세계 만들기」(테 단추)는 앱 모양. "
                   "흐린 아이콘 · 장식을 더하지 않았다.")


def lib_light():
    return rpl(fig(library_body(True, 0, dim("vg-1-in") + lib_panel("서재")), dark=False, cls="vg-1-l",
                   label="⑥ 밝게 — ≡ → 서재 패널",
                   sub="밝게: 바탕 #F9F9F9 · 카드 #FFFFFF · 글 #202020 / #646464 · 금 #76685A. 패널 = 앱 반대 색 띠 그대로(밝게에서 먹 #202020 · 글 #fcfcfc), 지금 「서재」 = bandSelection #3A3842 + 보라 3dp 막대 #C4B8F4 · 줄 46px. "
                       "패널에는 G가 얹는 것이 없다(위 막대가 아님). 덮개 .32 아래로 떠 있는 「새 프로젝트」 육각(먹 채움)이 비친다."))


def lib_wide():
    order = [b for b in BOOKS if not b["arch"]]
    grid = "".join(book(b, 104, writing=(b["id"] == RECENT)).replace('style="width:104px"', 'style="width:auto"', 1) for b in order)
    pil = '<div class="vg-1-pil">' + lib_row(fopen=False) + lib_title() + lib_hero(pillar=True) + "</div>"
    rc = ('<div class="vg-1-rc2"><div class="tools"><button type="button" class="ib" style="width:38px;height:38px;display:grid;place-items:center" aria-label="파일 열기">'
          + ic("vg-1-fopen", 19, 1.5) + '</button></div>' + lib_head(0) + f'<div class="vg-1-grid">{grid}</div></div>'
          + fab("새 프로젝트", True, "ink", style="right:16px;bottom:16px"))
    body = V(pil + rc)
    return wfig(body, cls="vg-1-l", label="⑦ 펼친 화면(폴드8 안쪽) — 왼쪽 기둥 · 오른쪽 격자",
                sub="앱 그대로: 왼쪽 기둥(260dp — ≡ · 글자표 · 큰 「서재」 · 이어 쓰기가 남은 높이를 다 씀) + 오른쪽(파일 열기 · 구역 머리 · 112dp 격자). 기둥과 격자 사이 선 없음 · 쓰는 중 구슬은 격자의 그 책에. "
                    "얹은 것: 떠 있는 「새 프로젝트」 육각 하나(이어 쓰기 카드 단추는 앱 모양).")


LIB_ART = {b["k"]: art(b["k"], BW - 6, round(BW * 4 / 3) - 6) for b in BOOKS}
LIB_IC = {k: ic(k, 17, 1.5) for k in ("vg-1-staro", "vg-1-starf", "vg-1-edit", "vg-1-export", "vg-1-arch", "vg-1-unarch", "vg-1-del")}
LIB_IC["more"] = ic("more", 14, 1.6)
LIB_IC["chev"] = ic("chevr", 13, 1.6)
LIB_IC["sm"] = ic("vg-1-starf", 10, 1.2)
LIB_EMPTY = [empty("진행 중인 프로젝트가 없어요", "오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요."),
             empty("보관한 프로젝트가 없어요", "다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요. 삭제하지 않고 치워 두는 곳이에요.")]

LIB_JS = ("<script>(()=>{\nconst ART=" + json.dumps(LIB_ART, ensure_ascii=False) + ",IC=" + json.dumps(LIB_IC, ensure_ascii=False)
          + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",EMP=" + json.dumps(LIB_EMPTY, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
const go=()=>document.querySelectorAll('.pf.vg-1-l.vg-1-live .ph').forEach(ph=>{
  const S=ph.querySelector('.vg-1-v'), sh=ph.querySelector('.vg-1-shelf'), hd=ph.querySelector('.vg-1-shd'),
        mn=ph.querySelector('.vg-1-lmn'), ts=ph.querySelector('.vg-1-lts'), hero=ph.querySelector('[data-hero]'), meta=ph.querySelector('[data-cnt=meta]');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null;
  const li=(act,label,icon,cls='',icls='')=>`<div class="vg-1-mi ${cls}" data-act="${act}"><span class="ico ${icls}">${IC[icon]}</span><span>${label}</span></div>`;
  const bk=b=>`<div class="vg-1-bk" data-id="${b.id}" style="width:82px"><span class="vg-1-cv" style="width:82px;height:109px">${ART[b.k]}</span><div class="vg-1-cp">${b.fav?`<span class="vg-1-bst">${IC.sm}</span>`:''}<span class="tl">${b.t}</span><span class="mo" data-mo aria-label="메뉴">${IC.more}</span></div><i class="vg-1-dt">${b.d}</i></div>`;
  const render=()=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    meta.textContent=`진행 중 ${act.length} · 보관 ${arc.length}`;
    hd.innerHTML=`<h3>${tab?'보관':'진행 중'}</h3><span class="ac" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;
    sh.innerHTML=list.length?list.map(bk).join(''):`<div class="vg-1-lempty">${EMP[tab]}</div>`;
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.sa');p.style.display=act?'':'none';ts.classList.toggle('na',!act);ts.classList.add('on');VG1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},act?10000:4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'vg-1-starf':'vg-1-staro','','mk'))+li('ren','이름 · 소개 수정','vg-1-edit')+li('exp','파일로 내보내기','vg-1-export')
      +(b.arch?li('res','되돌리기','vg-1-unarch')+li('del','삭제','vg-1-del','er'):li('arc','보관','vg-1-arch'));
    mn.classList.add('on'); VG1.replay(mn);
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k-28, left=(r.left-s.left)/k;
    if(top+h>600) top=(r.top-s.top)/k-h+4;
    mn.style.top=Math.max(70,top)+'px'; mn.style.left=Math.max(8,Math.min(left,300-158))+'px'; mn.style.transformOrigin='top left';
  };
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.vg-1-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.vg-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.vg-1-lts .sa');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.vg-1-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){tab=1-tab;render();return;}
  });
  render();
});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>""")

LIB_REF = [
    ("위 줄 · 큰 제목", "앱 그대로 — 이미 「CIVILIGHT」(위 · 작은 금 세리프) / 「서재」(아래 · 큰 명조) 두 단", "2단 머리 — 5(앱이 이미 같은 문법이라 얹지 않음)", "≡ · 글자표 · 파일 열기 · 30sp 제목 · 「진행 중 N · 보관 M」(Library.kt 277–312 · LibraryShelf.kt 84–115)"),
    ("떠 있는 「새 프로젝트」", "육각 알약 — 앱 InkFab과 같은 먹 채움 · 56dp · 아이콘 + 글", "육각 알약: 뽑기 · 관찰 · 의뢰 · 확인 창 · 가상 실험 — 5", "자리(오른쪽 아래) · 색 · 그림자(LibraryShelf.kt 414–430)"),
    ("이어 쓰기 카드", "앱 그대로(카드 안 「이어 쓰기」 단추도 앱 둥근 모양)", "—", "카드 16dp · 표지 액자 · 라벨 subtle · 쓰는 중 구슬 · 인용 2dp 금 선 · 단추(253–395)"),
    ("책장 · 메뉴", "앱 그대로", "—", "104dp 칸 · 금 별 · ⋮ 28dp · 메뉴 줄 · 보관한 책 메뉴(ShelfItem 194–250 · Library.kt 444–478)"),
    ("새 프로젝트 시트", "「만들기」 육각만", "육각 알약 — 5", "M3 시트 · 포커스 primary · 취소 | 만들기(482–530)"),
    ("영구 삭제 확인 창", "확인만 칠하지 않은 육각 + error 글 · 취소 앱 글 단추", "확인 창 육각 단추 — 게임 확인 창(1.5)", "M3 AlertDialog · 글 · 단추 자리(394–413 · Common.kt 71–98)"),
    ("알림", "괘선 알림 · 「되돌리기」 앱 보라 글", "괘선 알림 — 4", "글 · 길게 · 떠 있는 단추 위 자리(Library.kt 189–200)"),
    ("빈 서재", "주 단추 「새 프로젝트」 육각 · 나머지 앱 EmptyState", "—", "제목 · 안내 · 단추 둘(418–440)"),
    ("서재 패널", "앱 그대로(반대 색 띠)", "—", "순서 · 글 · 지금 = bandSelection + 보라 막대(ProjectPanel.kt 206–330)"),
]
LIB_SPEC = [
    ("떠 있는 단추 육각", "44px(56dp) · 먹 채움 primary #eeeeee / #202020 · 글 onPrimary 11px(14sp) 600 · + 17px · 오른쪽 · 아래 13 / 16px · 그림자 = 감싼 칸 drop-shadow(앱 6dp 근사)", "눌림 = 글색 .12 덮음", "—(앱 FAB 기본)"),
    ("시트 「만들기」 육각", "38px(48dp) · 반 폭(취소와 1 : 1, 사이 8px = 10dp) · 채움 primary", "포커스 칸 = primary 2dp", "시트 450 / 300"),
    ("확인 창 육각(칠하지 않음)", "38px · 1px 테 #8c8c8c / #7a7a7a(3 : 1) · 속 = 창 면 surfaceContainer · 글 error #F2B8B5 / #B3261E 11px 600 · 안쪽 마름모 = 테 색", "눌림 .12", "창 = M3 기본(투명도 + 0.9 → 1배, 시안 300 강조 감속)"),
    ("괘선 알림", "떠 있는 단추 위 13px · 좌우 10px · 면 surfaceContainer · 괘선 outline #606060 / #bbbbbb · 글 가운데 11px · 「되돌리기」 보라 #C4B8F4 / #4B3AA6", "—", "150 강조 감속 + 괘선 300 표준 · 길게 10초 / 짧게 4초"),
    ("앱 그대로 둔 값", "카드 13px(16dp) · 표지 5px(6dp) 액자 1px #A08F7C + 안쪽 2px · 책 칸 82px(104dp) · 칸 사이 11px(14dp) · ⋮ 22px(28dp) · 메뉴 줄 38px · 큰 제목 24px(30sp)", "삭제 줄 error 글", "—"),
]
LIB_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 파일 열기 · 「보관 1 ›」 38px · 떠 있는 단추 44px · 메뉴 줄 38px · 패널 줄 46px", "책 ⋮ = 앱 28dp(22px) — 표지 길게도 메뉴라 앱 그대로 둠"),
    ("사용성", "글 · 대비", "앱 값 그대로 — 1단 #eeeeee 15:1 · 2단 #b4b4b4 9:1 · meta #ADB0B7 8:1 / 밝게 #646464 5.9:1 · 확인 창 붉은 글 #F2B8B5 / #222 9:1", "—"),
    ("사용성", "육각 위험 단추", "「영구 삭제」를 칠하지 않아 앱처럼 가장 가벼운 단추로 남김 · 자리 오른쪽 끝 그대로", "채운 육각은 기각(위험 강조가 올라감)"),
    ("사용성", "흐름", "요소 · 순서 · 글 · 자리 모두 앱 그대로(위 줄을 위 막대로 합치지 않음 — 흐름 변경 없음)", "—"),
    ("난잡함", "장식 종류(한 화면)", "① 육각 · 괘선 = 2 / ② 육각 2(시트 + 덮개 아래 떠 있는 단추) / ④ 육각 2(창 + 덮개 아래) / ⑤ 육각 1", "본문 영역 장식 0"),
    ("난잡함", "금 · 남청 · 보라", "금: 글자표 1 · 별 4 · 구슬 1 · 인용 선 1 · 표지 액자 5(모두 앱) / 남청 0 / 보라: 알림 동작 1", "G가 더한 색 0"),
    ("느낌", "은빛 궁전 느낌이 나는가", "서재 첫 화면에서 G가 보이는 곳은 오른쪽 아래 단추 끝 두 뾰족과 알림 괘선뿐. 글자표 + 큰 명조 제목이 이미 게임 2단 머리와 닮아 「게임 같다」는 인상은 앱 원래 모습에서 온다.", "느낌은 아주 조금 — 기준선 역할로는 맞음"),
]

# ═══════════════════════════ 개요 ═══════════════════════════
CSS += r"""
/* ═════ 개요 — 앱 배치 그대로(위 막대 → 표지 · 제목 → 찾기 → 이어 쓰기 카드 → 분류 목록) ═════ */
.vg-1-osc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:6px 13px 84px}
.vg-1-ohd{display:flex;gap:13px;align-items:flex-start;padding-top:3px}
.vg-1-ocv{position:relative;flex:none;width:88px;margin-top:5px;line-height:0;cursor:pointer;border-radius:8px;overflow:hidden}
.vg-1-ocv svg.art{display:block;width:100%;height:auto}
.vg-1-ocv .pen{position:absolute;right:3px;bottom:3px;width:17px;height:17px;border-radius:50%;background:var(--g-sf);border:1px solid var(--g-hl);display:grid;place-items:center;color:var(--g-t2);box-sizing:border-box}
.vg-1-ott{flex:1;min-width:0}
.vg-1-ott .t{display:flex;align-items:center;min-height:38px;font:700 20px/1.2 var(--fsr);color:var(--g-t1)}
.vg-1-ott .l{display:flex;align-items:center;min-height:38px;font-size:12.5px;line-height:1.4;color:var(--g-t2)}
.vg-1-ott .l.ph0 span{border-bottom:1px dashed var(--g-hl)}
/* 찾기 칸 = 앱 SearchField(테 없는 surfaceContainer 알약 56dp · 커서만) */
.vg-1-find{display:flex;align-items:center;gap:10px;height:44px;margin:13px 0 9px;padding:0 4px 0 13px;border-radius:22px;background:var(--g-sc);font-size:12px;color:var(--g-t2);box-sizing:border-box}
.vg-1-find>svg{flex:none;color:var(--g-t2)}
.vg-1-find .q{color:var(--g-t1)}
.vg-1-find .cur{display:inline-block;width:1px;height:15px;background:var(--g-pr);margin-left:1px;vertical-align:-3px}
.vg-1-find .x{margin-left:auto;width:38px;height:38px;display:grid;place-items:center;color:var(--g-t2);border-radius:50%}
/* 이어 쓰기 = 앱 CvCard(surface · 16dp · 머리카락 테 · 그림자 1dp · 안쪽 16dp) */
.vg-1-card{padding:13px;background:var(--g-sf);border:1px solid var(--g-hl);border-radius:13px;box-shadow:0 1px 2px rgba(0,0,0,.3);margin-bottom:6px;display:flex;flex-direction:column;gap:6px;box-sizing:border-box}
.ph.lt .vg-1-card{box-shadow:0 1px 2px rgba(0,0,0,.1)}
.vg-1-card .k{font:600 11px/1.3 var(--fs);color:var(--g-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-card .bd2{font:400 11px/1.5 var(--fs);color:var(--g-t1);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.vg-1-card.w{flex-direction:row;align-items:center;gap:16px}
.vg-1-card.w>.vg-1-b{flex:none;white-space:nowrap;padding:0 18px}
.vg-1-card.w .bd{flex:1;min-width:0;display:flex;flex-direction:column;gap:5px}
/* 분류 줄 = 앱 CatRow(60dp · 36dp 아이콘 칸 · 머리카락 선) */
.vg-1-cr{display:flex;align-items:center;gap:9px;min-height:47px;padding:6px 3px;border-bottom:1px solid var(--g-hl);cursor:pointer;box-sizing:border-box}
.vg-1-cr:active{background:var(--g-state)}
.vg-1-cr .ib2{width:28px;height:28px;border-radius:8px;background:var(--g-sc);display:grid;place-items:center;color:var(--g-t2);flex:none}
.vg-1-cr .tx{flex:1;min-width:0}
.vg-1-cr .tx b{display:block;font:600 12.5px/1.3 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-cr .tx i{display:block;font:400 9.5px/1.35 var(--fs);font-style:normal;color:var(--g-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-1-cr .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vg-1-cr .chv{flex:none;color:var(--g-t2);display:grid;place-items:center}
.vg-1-mono{width:31px;height:31px;flex:none;display:grid;place-items:center;border-radius:50%;background:var(--g-sc);border:1px solid var(--g-hl);font:400 12.5px/1 var(--fsr);color:var(--g-t2);box-sizing:border-box}
.vg-1-mono.pg{border-radius:8px}.vg-1-mono.ch{width:25px;border-radius:2px}
.vg-1-gap{height:9px}
.vg-1-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:19px;align-items:start}
.vg-1-loading{padding:13px;font-size:11px;color:var(--g-t2)}
.vg-1-noh{padding-top:30px}
/* 새 문서 시트 — 종류 = 앱 KindCapsule(999 캡슐 · 고른 칸 = surface + 1dp outline) */
.vg-1-ns{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none}
.vg-1-ns::-webkit-scrollbar{display:none}
.vg-1-kinds{display:flex;gap:2px;margin:0 0 16px;padding:2px;border-radius:20px;background:var(--g-sc);position:relative}
.vg-1-tab{flex:1 1 0;min-width:0;height:32px;display:flex;align-items:center;justify-content:center;border-radius:16px!important;color:var(--g-t2)!important;
  font:600 10px/1 var(--fs)!important;white-space:nowrap;box-sizing:border-box}
.vg-1-tab.x{flex-grow:1.4}
.vg-1-tab.on{background:var(--g-sf)!important;border:1px solid var(--g-ol)!important;color:var(--g-t1)!important}
.vg-1-km{right:0;top:50px;width:150px}
.vg-1-ns .vg-1-fld{margin-top:0}
.vg-1-ns .vg-1-fld+.vg-1-fld,.vg-1-ns [data-f]{margin-top:13px}
.vg-1-ns .vg-1-fld .lb{background:var(--g-sf)}
.vg-1-help{font-size:9.5px;color:var(--g-t2);line-height:1.45;margin-top:4px;padding:0 12px}
.vg-1-yr{display:flex;gap:8px;align-items:center}
.vg-1-yr .vg-1-fld{flex:1;margin:0!important}
.vg-1-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:11.5px;color:var(--g-t1)}
.vg-1-ck i{width:14px;height:14px;border:2px solid var(--g-t2);border-radius:2px;display:grid;place-items:center;font-style:normal;font-size:10px;color:#1E1A36;box-sizing:border-box}
.ph.lt .vg-1-ck i{color:#fff}
.vg-1-ck.on i{background:var(--g-ac);border-color:var(--g-ac)}
/* 펼친 화면(개요) */
.vg-1-wc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.vg-1-wc .vg-1-top{height:50px;padding-top:0}
.vg-1-wc .vg-1-osc{top:50px;padding:6px 22px 80px}
.vg-1-wc .vg-1-ocv{width:152px}
.vg-1-wc .vg-1-ott .t{font-size:21px}
"""

CATS = [
    ("원고", "장 3 · 블록 48", "pen", True),
    ("인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "1개 · 왕립 감찰원", "shield", True),
    ("장소", "2곳 · 동쪽 회랑, 식기장", "pin", True),
    ("용어", "1개 · 실버리움", "book", True),
    ("사건", "1개 · 은 식기 도난", "event", True),
    ("물건", "아직 없음", "vg-1-gem", True),
    ("추리 보드", "노드 6 · 연결 4", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH = ("보관한 문서", "2개 · 장 · 위키 문서", "vg-1-box", True)
CATS_EMPTY = [(t, "아직 없음", i, c) for t, _s, i, c in CATS[:7]] + [
    ("추리 보드", "문서 사이의 관계를 한눈에 봐요", "nodes", True), CATS[-1]]
ARCH_EMPTY = ("보관한 문서", "없음 · 보관한 장 · 위키 문서가 여기 모여요", "vg-1-box", True)
CHAPTERS = [("1", "연회", False), ("2", "연회 다음 날", True), ("3", "동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]


def crow(t, sub, icon, chev=True, cell=None, two=False):
    c = cell if cell is not None else f'<span class="ib2">{ic(icon, 16, 1.5)}</span>'
    cv = f'<span class="chv">{ic("chevr", 16, 1.6)}</span>' if chev else ""
    return f'<div class="vg-1-cr">{c}<span class="tx"><b>{t}</b><i{" class=two" if two else ""}>{sub}</i></span>{cv}</div>'


def cats_html(cols=1, rows=None, arch=None):
    rs = [crow(*c) for c in (rows or CATS)]
    a = crow(*(arch or ARCH))
    if cols == 2:
        pairs = "".join(f'<div class="vg-1-g2">{rs[i]}{rs[i + 1] if i + 1 < len(rs) else "<span></span>"}</div>' for i in range(0, len(rs), 2))
        return pairs + f'<div class="vg-1-gap"></div><div class="vg-1-g2">{a}<span></span></div>'
    return "".join(rs) + f'<div class="vg-1-gap"></div>{a}'


SAVE = f'<span class="vg-1-save">{ic("vg-1-cloud", 13, 1.5)}저장됨</span>'


def ov_top(g=True, name="은빛 궁전의 밤", lead="menu"):
    return top(f'<span class="vg-1-ovn">{name}</span>', small="서재", g=g, lead=lead, right=SAVE)


def ov_header(wide_=False, name="은빛 궁전의 밤", intro="연회 다음 날 아침, 은 식기 넷이 사라졌다.", kind="palace"):
    w = 152 if wide_ else 88
    if intro == "한 줄 소개 쓰기":
        lt = f'<div class="l ph0"><span>{intro}</span></div>'
    else:
        lt = f'<div class="l vg-1-ovi">{intro}</div>'
    return ('<div class="vg-1-ohd">'
            f'<div class="vg-1-ocv">{art(kind, w, round(w * 9 / 16))}<span class="pen">{ic("vg-1-edit", 10, 1.8)}</span></div>'
            f'<div class="vg-1-ott"><div class="t vg-1-ovn">{name}</div>{lt}</div></div>')


def find_field(q=None, ph="이 프로젝트 검색 · 이름 · 본문", cls=""):
    if q is not None:
        inner = f'<span><span class="q">{q}</span><span class="cur"></span></span><button type="button" class="x" aria-label="검색어 삭제">{ic("x", 17, 1.6)}</button>'
    else:
        inner = f"<span>{ph}</span>"
    return f'<div class="vg-1-find{" " + cls if cls else ""}">{ic("search", 17, 1.6)}{inner}</div>'


def ov_cont(wide_=False, empty_=False):
    if empty_:
        return '<div class="vg-1-card"><div class="k">원고가 비어 있어요</div>' + app_btn("첫 장 쓰기", "fill", icon="vg-1-note", cls="wd") + "</div>"
    if wide_:
        return ('<div class="vg-1-card w"><div class="bd"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
                '<div class="bd2">마거릿 인 「아침에 열어 보니 식기장이 비어 있었어요.」<br>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div></div>'
                + app_btn("이어 쓰기", "fill", icon="vg-1-note") + "</div>")
    return ('<div class="vg-1-card"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="bd2">리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div>'
            + app_btn("이어 쓰기", "fill", icon="vg-1-note", cls="wd") + "</div>")


def ov_fab(g=True, style=""):
    return fab("새 문서", g, "paper", style=style)


def ov_inner(g=True, extra="", body=None, name="은빛 궁전의 밤"):
    b = body if body is not None else (ov_header() + find_field() + ov_cont() + cats_html())
    return ov_top(g, name) + f'<div class="vg-1-osc">{b}</div>' + ov_fab(g) + extra


def ov_now():
    return fig(V(ov_inner(False)), cls="vg-1-o", now=True, label="개요",
               sub="앱 그대로: CvTopBar(≡ · 프로젝트 이름 한 줄 · 저장됨) → 표지 16:9 · 명조 제목 · 소개 → 테 없는 찾기 알약 → 이어 쓰기 카드(채움 단추) → 분류 줄(36dp 아이콘 칸 · 머리카락 선) · 떠 있는 흰 종이 「새 문서」(16dp · 머리카락 테).")


HITS = [("실버리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", "실", "pg", False),
        ("은 식기 도난", "위키 · 사건 · …식기장 문틈에 실버리움 자국이 남아 있었다…", "은", "pg", True),
        ("2장 · 연회 다음 날", "원고 · …실버리움은 녹으면 틈으로 스며요…", "2", "ch", True),
        ("1장 · 연회", "원고 · …왕비가 실버리움 잔을 들어 올렸다…", "1", "ch", True)]


def ov_main():
    body = ov_header() + f'<div class="vg-1-fslot">{find_field()}</div><div class="vg-1-res">' + ov_cont() + cats_html() + "</div>"
    f = fig(V(ov_inner(True, body=body)), cls="vg-1-o vg-1-srch", label="① 개요 — 기본 · 찾기 (아래 단추로 바꿔 보기)",
            sub="얹은 것 둘: 위 막대 2단 머리(위 줄 「서재」 = 상위 화면 이름 — 앱 글, 아래 줄 프로젝트 이름) · 떠 있는 「새 문서」가 앱 흰 종이(surface + 머리카락 테) 그대로의 육각. "
                "나머지(찾기 알약 · 카드 · 분류 줄 · 「저장됨」)는 앱 그대로. 찾기: 글자를 멈추면 0.2초 뒤 찾고 이어 쓰기 · 분류 자리에 결과(첫 글자 표 = 인물 원 · 문서 둥근 네모 · 장 좁은 네모), 없음 = EmptyState, 검색 중 = 한 줄.")
    return f.replace("</figcaption>", btns('<button type="button" data-q="base" aria-pressed="true">기본</button>',
                                           '<button type="button" data-q="hit" aria-pressed="false">「실버」 결과</button>',
                                           '<button type="button" data-q="none" aria-pressed="false">「유리등」 없음</button>',
                                           '<button type="button" data-q="load" aria-pressed="false">검색 중</button>') + "</figcaption>", 1)


KIND = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"),
        ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def _in(label, inner, data="", dd=False, ph0=True):
    d = f'<span class="dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return f'<div class="vg-1-fld ac" {data}><span class="lb">{label}</span><span class="grow{" ph0" if ph0 else ""}">{inner}</span>{d}</div>'


def doc_sheet(g=True, sel="person", menu_open=False):
    kinds = "".join(f'<button type="button" role="tab" class="vg-1-tab{" x" if k == "more" else ""}{" on" if k == sel else ""}" data-k="{k}">'
                    f'<span class="lb">{n}</span></button>' for k, n in KIND)
    km = menu(mi("물건", "vg-1-gem", attrs='data-k="item"') + "<hr>" + mi("분류 추가", "plus", attrs='data-k="add"'),
              cls="vg-1-km" + ("" if menu_open else " vg-1-hide") + (" vg-1-in" if menu_open else ""), style="transform-origin:top right")
    ev = sel == "event"
    name = ('<div class="vg-1-fld ac on" data-f="name"><span class="lb" data-t="nl">이름</span><span class="cur"></span>'
            f'<span class="ph0" data-t="np">{"사건 이름" if ev else "인물 이름"}</span></div>')
    sub = _in("한 줄 설명 (선택)", f'<span data-t="sp">{"예: 겨울 내내 항구가 막힘" if ev else "예: 견습 항해사"}</span>', data='data-f="sub"')
    aff = (f'<div data-f="aff"{" class=vg-1-hide" if ev else ""}>' + _in('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True, ph0=False)
           + '<div class="vg-1-help vg-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ck = '<span class="vg-1-ck on" data-ck><i>✓</i>~경</span>' if ev else '<span class="vg-1-ck" data-ck><i></i>~경</span>'
    evh = (f'<div class="{"" if ev else "vg-1-hide"}" data-f="ev"><div class="vg-1-yr"><div class="vg-1-fld ac"><span class="lb">시점 (선택)</span><span class="grow{" ph0" if not ev else ""}">{"312" if ev else "연도"}</span><span class="ph0">년</span></div>'
           + ck + "</div>"
           + _in("표시 텍스트 (선택)", "예: 제국력 312년 봄")
           + '<div class="vg-1-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
           + _in("상위 사건 (선택)", "없음 (단독 사건)", dd=True, ph0=False) + "</div>")
    acts = '<div class="vg-1-acts">' + app_btn("취소", "out") + main_btn("만들기", "fill", g, cls="off", attrs="data-mk") + "</div>"
    return (dim("vg-1-in") + '<div class="vg-1-sh vg-1-ns vg-1-in"><span class="hdl"></span><div class="st">새 문서</div>'
            + f'<div class="vg-1-kinds" role="tablist" aria-label="종류">{kinds}{km}</div>' + name + sub + aff + evh + acts + "</div>")


def ov_sheet():
    return rpl(fig(V(ov_inner(True, extra=doc_sheet())), cls="vg-1-o vg-1-nlive", label="② 「새 문서」 시트 — 종류 칸 (종류를 눌러 보기)",
                   sub="앱 NewDocSheet 그대로: 종류 = 999 캡슐 한 줄(칸 고르게 · 「기타 ▾」만 1.4배), 고른 칸 = surface + 1dp outline · 칸 높이 40dp(32px — 앱 값, 검토 표 주의). 입력 포커스 = 앱 보라(accentTextFieldColors) · ~경 체크 = 보라. "
                       "종류에 따라 칸이 바뀐다(장 = 「장 제목」만 · 세력 = 「속한 국가」 + 안내 · 사건 = 시점 · 표시 텍스트 · 상위 사건). 이름이 비면 「만들기」 꺼짐(.38, 장은 켜짐). 얹은 것: 「만들기」 육각 하나."))


def ov_menu():
    return rpl(fig(V(ov_inner(True, extra=doc_sheet(sel="person", menu_open=True))), cls="vg-1-o", label="③ 메뉴 — 「기타 ▾」 (새 문서 시트 위)",
                   sub="종류 칸 「기타 ▾」를 누른 모습(core/ui NewDocSheet.kt 391–408 — 앱 CvDropdownMenu): 사용자 분류 「물건」 · 구분선 · 「분류 추가」, 줄 38px(48dp). "
                       "개요의 다른 메뉴는 없다(분류 길게 = 분류 편집 창). 메뉴는 앱 그대로 — G가 얹는 것 없음. 열림 = M3 0.8 → 1배 + 투명도(오른쪽 위 기준)."))


def ov_delete():
    body = '<div style="margin-top:-4px">' + cats_html(rows=CATS[3:]) + "</div>"
    d = dialog("「물건」 분류를 삭제할까요?", "비어 있는 분류라 이름과 아이콘만 삭제돼요.", "삭제")
    return rpl(fig(V(ov_inner(True, extra=dim("vg-1-in") + d, body=body)), cls="vg-1-o", label="④ 분류 삭제 확인 창",
                   sub="사용자 분류 「물건」을 길게 → 분류 편집 › 분류 삭제 → 이 창(Overview.kt 683–690). 앱 AlertDialog 그대로 + 확인 「삭제」만 칠하지 않은 육각(error 글). "
                       "문서가 있는 분류는 지울 수 없어 괘선 알림 「문서가 있는 분류는 삭제할 수 없어요」(앱 글)."))


def ov_empty():
    body = (ov_header(name="새 프로젝트", intro="한 줄 소개 쓰기", kind="silver") + find_field() + ov_cont(empty_=True)
            + cats_html(rows=CATS_EMPTY, arch=ARCH_EMPTY))
    ts = snack("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", "즐겨찾기", True, cls="vg-1-in", style="bottom:72px")
    return rpl(fig(V(ov_inner(True, extra=ts, body=body, name="새 프로젝트")), cls="vg-1-o", label="⑤ 빈 상태 — 사무소 「+」로 막 만든 프로젝트",
                   sub="앱 그대로: 소개가 비면 점선 밑줄 「한 줄 소개 쓰기」, 이어 쓰기 자리 = 「원고가 비어 있어요」 + 「첫 장 쓰기」(카드 안 — 앱 둥근 단추), 분류는 모두 「아직 없음」. "
                       "처음 열 때 괘선 알림 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」 + 보라 「즐겨찾기」(Overview.kt 179–185)가 떠 있는 「새 문서」 위로. 그림을 더하지 않았다.",
                   tag="(새 효과) 괘선 그어짐"))


def ov_light():
    ts = snack("「물건」 분류를 만들었어요", None, True, cls="vg-1-in", style="bottom:72px")
    return rpl(fig(V(ov_inner(True, extra=ts)), dark=False, cls="vg-1-o", label="⑥ 밝게 — 2단 머리 · 육각 · 괘선 알림",
                   sub="밝게 = 바탕 #F9F9F9 · 위 막대 · 카드 #FFFFFF · 찾기 · 아이콘 칸 #f0f0f0 · 머리카락 #d9d9d9 · 글 #202020 / #646464. 2단 머리 위 줄 #646464(5.9 : 1). "
                       "「새 문서」 육각 = 흰 종이 + 머리카락 테 #d9d9d9(앱 CvFab 그대로 — 바탕과 대비가 약해 그림자로 갈림). 동작 없는 알림(분류 추가 뒤, Overview.kt 299)은 괘선 띠에 글만 가운데."))


def project_panel(perm=False, cls="vg-1-in"):
    items = [("vg-1-dash", "개요", True, ""), ("pen", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("vg-1-staro", "즐겨찾기", False, "2")]
    it = "".join(pi(n, i, on, tr) for i, n, on, tr in items)
    ch = "".join(f'<div class="vg-1-pd"><em>{a}</em><span class="t">{b}</span>{"<span class=vg-1-orb></span>" if w else ""}</div>' for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="vg-1-pd"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="vg-1-sq"><span aria-label="서재">{ic("book", 17, 1.5)}</span><span aria-label="프로젝트 설정">{ic("vg-1-tune", 17, 1.5)}</span>'
          f'<span class="mk" aria-label="즐겨찾기 해제">{ic("vg-1-starf", 17, 1.5)}</span></div>')
    return (f'<div class="vg-1-pn{" perm" if perm else " " + cls}"><div class="nm">은빛 궁전의 밤</div><div class="ln"></div>'
            + sq + f'<div class="vg-1-pfind">{ic("search", 15, 1.6)}이 프로젝트 검색</div>' + it
            + f'<div class="vg-1-ps"><div class="vg-1-pl">장</div>{ch}<div class="vg-1-pl">최근 위키 문서</div>{dc}</div>'
            + pi("앱 설정", "vg-1-tune") + "</div>")


def ov_wide():
    content = ('<div class="vg-1-wc">' + ov_top(True, lead=None)
               + '<div class="vg-1-osc">' + ov_header(True) + find_field() + ov_cont(True) + cats_html(2) + "</div>"
               + ov_fab(True, "right:16px;bottom:14px") + "</div>")
    body = V(project_panel(perm=True) + content)
    return wfig(body, cls="vg-1-o", label="⑦ 펼친 화면(폴드8 안쪽) — 프로젝트 패널 늘 보임 + 두 칸",
                sub="앱 그대로: 프로젝트 패널(반대 색 띠 · 지금 「개요」 = bandSelection + 보라 막대 · 장 번호 · 정사각 단추 셋 · 「이 프로젝트 검색」)이 늘 보이고 위 막대에 ≡가 없다. "
                    "표지 192dp · 이어 쓰기는 글 왼쪽 · 단추 오른쪽 · 분류 목록 두 칸(사이 24dp). 얹은 것: 위 막대 2단 머리 · 「새 문서」 육각. 패널에는 얹지 않았다.")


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
document.querySelectorAll('.pf.vg-1-nlive .ph').forEach(ph=>{
  const sh=ph.querySelector('.vg-1-ns'), menu=sh.querySelector('.vg-1-km'), more=sh.querySelector('.vg-1-tab[data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.vg-1-tab').forEach(p=>p.classList.toggle('on',p.dataset.k===k||(k==='item'&&p===more)));
    more.querySelector('.lb').textContent=(k==='item'?'물건':'기타')+' ▾';
    {const it=menu.querySelector('[data-k=item]');let e=it.querySelector('.end');if(!e){e=document.createElement('span');e.className='end';it.appendChild(e);}e.textContent=k==='item'?'✓':'';}
    t('nl').textContent=c.nl;t('np').textContent=c.np;t('sp').textContent=c.sp||'';
    f('sub').classList.toggle('vg-1-hide',!c.sub);f('aff').classList.toggle('vg-1-hide',!c.aff);f('ev').classList.toggle('vg-1-hide',!c.ev);
    f('fh').classList.toggle('vg-1-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('off',!c.mk);sh.scrollTop=0;};
  sh.addEventListener('click',e=>{
    const ck=e.target.closest('[data-ck]'); if(ck){ck.classList.toggle('on');ck.querySelector('i').textContent=ck.classList.contains('on')?'✓':'';return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.add('vg-1-hide');return;}
    const k=p.dataset.k;
    if(k==='more'){const hid=menu.classList.toggle('vg-1-hide');if(!hid)VG1.replay(menu);return;}
    menu.classList.add('vg-1-hide');
    if(k==='add')return;
    pick(k);
  });
});
document.querySelectorAll('.pf.vg-1-srch').forEach(fg=>{
  const ph=fg.querySelector('.ph'), res=ph.querySelector('.vg-1-res'), slot=ph.querySelector('.vg-1-fslot'), base=res.innerHTML, f0=slot.innerHTML;
  const S={base:[f0,base],hit:[__F1__,__HITS__],none:[__F2__,'<div class="vg-1-noh">'+__EMPTY__+'</div>'],load:[__F3__,'<div class="vg-1-loading">검색 중…</div>']};
  fg.querySelectorAll('[data-q]').forEach(b=>b.addEventListener('click',()=>{const s=S[b.dataset.q];slot.innerHTML=s[0];res.innerHTML=s[1];
    fg.querySelectorAll('[data-q]').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));}));
});};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>"""


def _hit(t, s, m, shape, two):
    return crow(t, s, None, chev=False, cell=f'<span class="vg-1-mono {shape}">{m}</span>', two=two)


OV_JS = (OV_JS.replace("__EMPTY__", json.dumps(empty("「유리등」에 맞는 문서가 없어요", "이름이나 본문의 다른 단어로 검색해 보세요. 보관한 문서는 검색하지 않아요."), ensure_ascii=False))
         .replace("__HITS__", json.dumps("".join(_hit(*h) for h in HITS), ensure_ascii=False))
         .replace("__F1__", json.dumps(find_field("실버"), ensure_ascii=False))
         .replace("__F2__", json.dumps(find_field("유리등"), ensure_ascii=False))
         .replace("__F3__", json.dumps(find_field("실버리"), ensure_ascii=False)))

OV_REF = [
    ("위 막대", "2단 머리: 위 줄 「서재」(상위 화면 이름 — 앱 글) / 아래 줄 프로젝트 이름 · ≡ · 「저장됨」 그대로", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "CvTopBar · 프로젝트 이름 · SaveStatus 자리(Overview.kt 191–205)"),
    ("떠 있는 「새 문서」", "육각 알약 — 앱 CvFab 그대로 흰 종이(surface) + 머리카락 테 + 그림자 2dp", "육각 알약 — 5", "자리 · 아이콘 · 글 · 색(Components.kt 160–177)"),
    ("머리 · 찾기 · 이어 쓰기 · 분류", "앱 그대로", "—", "표지 112dp 10dp · 26sp 제목 · SearchField 알약 · CvCard · CatRow 60dp(346–372 · 484–548 · 696–728)"),
    ("새 문서 시트", "「만들기」 육각만 · 종류 캡슐 · 포커스 보라 · 체크 보라 그대로", "육각 알약 — 5", "KindCapsule · 종류별 칸 · 「기타 ▾」 · 만들기 꺼짐(core/ui NewDocSheet.kt 265–410)"),
    ("메뉴", "앱 그대로", "—", "물건 · 분류 추가(391–408)"),
    ("분류 삭제 확인 창", "확인만 칠하지 않은 육각 + error 글", "확인 창 — 1.5", "글 · 단추 자리(683–690)"),
    ("알림", "괘선 알림 · 동작 보라 글 · 동작 없으면 글만 가운데", "괘선 알림 — 4", "「서재에 넣었어요 …」 + 즐겨찾기(179–185) · 「…분류를 만들었어요」(299)"),
    ("프로젝트 패널", "앱 그대로(반대 색 띠)", "—", "구성 · 순서 · 장 번호 금 · 쓰는 중 구슬(ProjectPanel.kt 101–200)"),
]
OV_SPEC = [
    ("2단 머리", "막대 50px(64dp) + 상태 막대 · 위 줄 9px(11sp) 명조 400 자간 .06em onSurfaceVariant · 아래 줄 16px(20sp) 명조 700 한 줄 말줄임 · 오른쪽 「저장됨」 9px", "—", "—"),
    ("「새 문서」 육각", "44px(56dp) · 테 1px 머리카락 #3a3a3a / #d9d9d9 · 속 surface · 글 #eeeeee / #202020 11px 600 · + 17px · 양 끝 11px", "눌림 .12", "—"),
    ("종류 캡슐(앱)", "999 · 안쪽 2px(3dp) · 칸 32px(40dp) · 칸 사이 2px · 글 10px(13sp) 600", "고른 칸 = surface + 1px outline #606060 / #bbbbbb · 나머지 글 #b4b4b4", "—(앱 즉시)"),
    ("입력칸(새 문서)", "44px(56dp) · 3px · 테 outline", "포커스 = 보라 2dp · 라벨 · 커서 · 체크 켜짐 = 보라", "—"),
    ("찾기 알약(앱)", "44px(56dp) · 999 · surfaceContainer · 테 없음 · 아이콘 17px · ✕ 38px", "입력 중 = 커서 primary만", "—"),
    ("분류 줄(앱)", "47px(60dp) · 아이콘 칸 28px(36dp) 8px · 제목 12.5px(16sp) 600 · 보조 9.5px(12sp) · › 16px · 머리카락 1px", "눌림 = 면 +state", "—"),
    ("괘선 알림", "떠 있는 단추 위 · 면 surfaceContainer · 괘선 1px outline + 마름모 5px · 글 가운데", "—", "150 + 괘선 300 표준"),
]
OV_REVIEW = [
    ("사용성", "누르는 크기", "≡ · ✕ · 분류 줄 47px · 「새 문서」 44px · 메뉴 줄 38px · 패널 줄 46px · 정사각 단추 눌림 38px(보이는 높이 32px = 40dp)", "종류 칸 높이 32px(= 앱 40dp, 48dp 미달 — 앱 그대로 · 주의)"),
    ("사용성", "글 · 대비", "2단 머리 위 줄 9px #b4b4b4 / #1a1a1a 8.6 : 1 · 밝게 #646464 / #FFFFFF 5.9 : 1 · 분류 보조 9.5px #b4b4b4 9 : 1", "위 줄 9px = 하한(11sp × .79 = 8.7 → 9로 올림)"),
    ("사용성", "2단 머리가 제목을 밀어내는지", "위 줄이 생겨도 막대 높이 64dp 그대로 · 제목 한 줄 말줄임 그대로 · 「저장됨」 자리 그대로", "—"),
    ("사용성", "흐름", "요소 · 순서 · 글 · 자리 앱 그대로. 바뀐 곳은 위 막대 위 줄 · 「새 문서」 윤곽 · 확인 창 확인 윤곽 · 알림 윤곽", "—"),
    ("사용성", "끔 · 오류 · 빈 상태", "만들기 꺼짐 .38 · 확인 창 error 글 · 빈 프로젝트 · 결과 없음 · 검색 중", "—"),
    ("난잡함", "장식 종류(한 화면)", "① 2단 머리 · 육각 = 2 / ② ③ 2단 머리 · 육각 2(시트 + 덮개 아래) / ⑤ 2단 머리 · 육각 · 괘선 = 3", "본문 영역 장식 0"),
    ("난잡함", "금 · 남청 · 보라", "금: 0(본문) · 패널 장 번호 · 구슬(앱) / 남청 0 / 보라: 시트 포커스 1 · 체크 1 · 알림 동작 1", "G가 더한 색 0"),
    ("느낌", "은빛 궁전 느낌이 나는가", "세 구역 가운데 가장 많이 보이는 곳 — 「서재 / 은빛 궁전의 밤」 2단 머리가 게임의 설정 · 의뢰 머리와 바로 닮는다. 그래도 바탕 · 줄 · 카드가 앱 그대로라 화면 전체 인상은 지금 앱.", "느낌 = 머리 한 줄만큼"),
]


def notes(ref, spec, review, js, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — G · 게임 근거 · 앱에서 그대로 둔 것</h3>'
            + ref_table(ref, head=("항목", "G", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것(파일:줄)"))
            + '<h3 style="margin-top:18px">사양 — Compose로 옮길 값(폭 300px = 380dp, ×0.79)</h3>'
            + ref_table(spec, head=("부품", "크기 · 간격 · 글(px ← dp · sp)", "상태(눌림 · 고름 · 끔 · 포커스)", "움직임(ms · 이징)"))
            + '<h3 style="margin-top:18px">검토 — 사용성 · 난잡함</h3>' + ref_table(review, head=("갈래", "항목", "결과", "비고")) + extra + js)


SECTIONS = [
    {"id": "vg-home", "nav": "사무소", "title": "사무소 — 무대는 앱 그대로, 주 단추 윤곽만 육각",
     "lede": "왼쪽 첫 장 = 지금 앱(같은 생성 함수에서 얹는 셋만 끈 그림). 무대(실시간 유리 모래시계 · 빛 색 · 끝 칸 빛 꺼짐 · 「열기」 녹아 덮음) · 글 · 유리 원 · 점은 앱 그대로이고, "
             "무대 위 주 단추(「열기」 · 「새 프로젝트」 · 「서재로」)가 같은 색 · 같은 크기의 육각 알약이 된다. 사무소 정리에서만 2단 머리(앱 부제를 제목 위로)와 괘선 알림이 보인다.",
     "items": [home_now(), home_live(), home_sheet(), home_arrange(), home_removed(), home_empty(), home_light(), home_wide()],
     "notes": notes(HOME_REF, HOME_SPEC, HOME_REVIEW, HOME_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 정리 화면 위 막대: 앱은 제목 아래 고딕 부제, G는 같은 글을 제목 위 명조 작은 줄로(순서가 바뀜 — 위 줄이 「상위 · 묶음」, 아래 줄이 「지금」인 게임 2단 머리 문법). '
                    '② 알림 모서리 14dp → 0(괘선 띠). <b>그대로 둔 것</b> · 무대 위 모든 것의 색 · 그림자 · 유리 · 글자, 시트 · 메뉴 · 덮개 · 끌기.</p>')},
    {"id": "vg-library", "nav": "서재", "title": "서재 — 앱이 이미 두 단 머리, 떠 있는 단추와 알림만 바뀐다",
     "lede": "왼쪽 첫 장 = 지금 앱. 서재는 CvTopBar가 없고 앱이 이미 「CIVILIGHT」 글자표(위) · 큰 명조 「서재」(아래) 두 단이라 2단 머리를 얹지 않았다. "
             "바뀌는 것은 떠 있는 「새 프로젝트」(같은 먹 채움의 육각) · 시트 「만들기」 · 확인 창 확인 · 첫 실행 주 단추의 윤곽과 알림(괘선). 카드 · 책장 · 메뉴 · 패널은 앱 그대로. 예시 세계는 사무소와 같다(진행 중 5 · 보관 1 · 즐겨찾기 4).",
     "items": [lib_now(), lib_live(), lib_sheet(), lib_menu(), lib_delete(), lib_empty(), lib_light(), lib_wide()],
     "notes": notes(LIB_REF, LIB_SPEC, LIB_REVIEW, LIB_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 확인 창 「영구 삭제」: 앱은 글 단추, G는 칠하지 않은 육각(테 3 : 1) — 「확인 창 주 단추 = 육각」 규칙을 지키되 위험 단추를 무겁게 만들지 않으려고. '
                    '② 알림 모서리 14dp → 0 + 괘선. <b>얹지 않은 곳</b> · 이어 쓰기 카드 안 「이어 쓰기」 채움 단추(면마다 주 단추 하나 규칙 — 떠 있는 단추가 그 면의 주 단추), 글자표 · 큰 제목(이미 두 단).</p>')},
    {"id": "vg-overview", "nav": "개요", "title": "개요 — 2단 머리가 가장 잘 보이는 화면",
     "lede": "왼쪽 첫 장 = 지금 앱. 위 막대가 「서재 / 은빛 궁전의 밤」 두 단이 되고, 떠 있는 「새 문서」(앱의 흰 종이 그대로)가 육각이 된다. "
             "찾기 알약 · 이어 쓰기 카드 · 분류 줄 · 새 문서 시트 · 메뉴 · 프로젝트 패널은 Overview.kt · NewDocSheet.kt · ProjectPanel.kt 그대로.",
     "items": [ov_now(), ov_main(), ov_sheet(), ov_menu(), ov_delete(), ov_empty(), ov_light(), ov_wide()],
     "notes": notes(OV_REF, OV_SPEC, OV_REVIEW, OV_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 위 줄 「서재」 — 앱 개요 막대엔 없는 줄이지만 앱에 있는 글(상위 화면 이름)이라 브리프 규칙 안. '
                    '② 「새 문서」 육각은 앱 색(흰 종이 + 머리카락 테) 그대로 — 먹으로 채우지 않음(앱이 먹 채움을 이어 쓰기에 양보한 뜻을 지킴). '
                    '<b>그리지 않은 것</b> · 「프로젝트를 열 수 없어요」 오류 화면 · 분류 추가 · 편집 창 · 읽기만 알림 · 이름 · 소개 수정 창 · 프로젝트 패널 서랍(펼친 화면의 늘 보이는 패널로 대신).</p>')},
]
