"""4판 변형 I 「활자와 괘선」 — 화면 1: 사무소 · 서재 · 개요 (접두사 vi-1-).

게임에서 세 곳 이상 되풀이되는 문법 가운데 글자와 선만 쓴다. 칠한 면 · 그림자 · 그림 장식을 걷고 위계를 글자 크기 · 굵기 · 자간과 괘선으로 만든다.
  쓰는 것: 2단 머리(위 줄 9px 명조 자간 .08em / 아래 줄 명조 제목) · 괘선(1dp hairline) · 큰 가는 숫자(명조 Noto Serif KR 400, 1단 글색 — vi_parts와 같은 값) · ◆(묶음 머리 앞, 3단 글색)
          · 테만 있는 육각 알약(1dp, 주 단추도 칠하지 않음 — 글 700) · 바늘 ✕(닫기 · 지우기만).
  쓰지 않는 것: 붓질 띠 · 금 테 · 남청 · 짙은 반투명 행 · 그림자 · 새 셰이더. 사무소 무대 · 「열기」 녹는 전환은 앱 효과 원본(dm) 그대로.
  칸 면(surfaceContainer)은 찾기 칸 · 확인 창 · 메뉴에만(입력칸은 앱 OutlinedTextField 테 그대로, 모서리 0)(겹쳐 뜨는 것은 뒤를 가려야 하므로). 시트는 앱 surface.

색 = 앱 테마 파일(core/data … themes/lilac-raven.theme.json)에서 직접 읽은 값(어둡게 / 밝게):
  바탕 #111111 / #f9f9f9 · 판 #191919 / #fcfcfc · 칸 면 #222222 / #f0f0f0 · 1단 #eeeeee / #202020 · 2단 #b4b4b4 / #646464 · 3단 meta #ADB0B7 / #6F727A
  · 테 outline #606060 / #bbbbbb · 가는 선 hairline #3a3a3a / #d9d9d9 · 보라 #C4B8F4 / #4B3AA6 · 라일락 #BDB6CF / #6E6491 · 금 #C2AE98 / #76685A · 선 #A08F7C
  · 반대 색 띠 #eeeeee / #202020 + 글 #111111 / #fcfcfc · 띠 위 지금 #D7D5E4 / #3A3842 · 띠 위 보라 #4B3AA6 / #C4B8F4 · error(M3) #F2B8B5 / #B3261E.
움직임 = 앱 CvMotion(Components.kt 79–88) + 새 하나: 괘선이 가운데에서 양쪽으로 그어짐 300ms 표준(시트 머리 · 알림 · 화면 들어올 때 묶음 머리).
시트 · 확인 창 · 메뉴 길이는 앱이 정하지 않음(M3 기본) — 시안 값은 근사.

앱 코드 대조(읽기 전용, 이 모듈에서 직접 읽은 줄):
- feature/home/impl Home.kt 162–169 StageInk · 612–659 HomeBottom · 662–677 StageTexts · 680–698 PageDots · 714–726 RoundIcon · 728–746 StageButton
- HomeArrange.kt 134–152 빼기 + 되돌리기 알림 · 155–160 CvTopBar(제목 · 부제 · 닫기 · 「완료」) · 172 안내 · 292–350 ArrangeRow(14dp · surfaceContainer · 들면 1.5dp + 그림자 6dp)
- LibraryShelf.kt 85–94 Wordmark(11sp · 자간 3sp · mark) · 102–113 LibraryTitle(30sp) · 121–140 ShelfSectionHead · 165 FramedCover · 257–330 ContinueHero(16dp · hairline · 그림자 1dp) · 416–428 InkFab(18dp · primary)
- Library.kt 189–200 보관 알림 · 396–410 영구 삭제 창 · 418–440 FirstRun · 446–478 ProjectMenu · 485–528 NewProjectSheet(제목 · 한 줄 소개 · 취소 | 만들기, 간격 16dp · 10dp)
- Overview.kt 179–185 첫 알림 · 191–205 CvTopBar · CvFab · 346–375 머리 · 486–548 OverviewContinue · 602–690 분류 목록 · 683–690 분류 삭제 창 · 695–729 CatRow(60dp · 36dp 칸 · Hairline)
- Common.kt 57–67 CvSnackbarHost(surfaceContainer · 14dp · 동작 accent) · 71–98 ConfirmDialog(TextButton · 위험 = error)
- core/designsystem Components.kt 79–88 CvMotion · 121–145 CvTopBar(64dp · surface) · 160–177 CvFab(surface · 16dp · hairline) · 246 Hairline
- core/ui NewDocSheet.kt 112 accentTextFieldColors · 206 · 282 · 293 · 326 · 347–410 KindCapsule(40dp) · app ProjectPanel.kt 100–140 · 211–252 LibraryPanel · 281–330 PanelItem(48dp · 3dp 막대)
"""
import json

from base import ic, phone, wide, IC
from v4_kit import art, ref_table, needle_x
import dm

PREFIX = "vi-1-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUES = [_H._hue_of(c) for c in ("#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6")]   # home.js 빛 색 순서

STAGE = "#0A0A0C"   # StageInk.ground(Home.kt 163)

for _k, _v in {
    "vi-1-l": '<path d="M15 6l-6 6 6 6"/>',
    "vi-1-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vi-1-dn": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vi-1-grip": '<circle cx="9" cy="7" r="1.2"/><circle cx="15" cy="7" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="17" r="1.2"/><circle cx="15" cy="17" r="1.2"/>',
    "vi-1-staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vi-1-starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vi-1-edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vi-1-export": '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>',
    "vi-1-arch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>',
    "vi-1-unarch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>',
    "vi-1-del": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>',
    "vi-1-books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
    "vi-1-qr": '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>',
    "vi-1-box": '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>',
    "vi-1-dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>',
    "vi-1-tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vi-1-gem": '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>',
    "vi-1-fopen": '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>',
    "vi-1-note": '<path d="M4 6h10M4 11h10M4 16h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vi-1-cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8 5.5 5.5 0 0 0-10.6 1.5A3.3 3.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
}.items():
    IC.setdefault(_k, _v)

# ═══════════════════════════ CSS ═══════════════════════════
CSS = r"""
/* ═════ 변형 I · 화면 1 (vi-1-) ═════ 활자와 괘선 — 면 · 그림자를 걷고 글자 · 선으로 */
.pf.v4.vi-1 .ph.dk{background:#111111!important;color:#eeeeee}
.pf.v4.vi-1 .ph.lt{background:#f9f9f9!important;color:#202020}
.vi-1-v{--i-bg:#111111;--i-sf:#191919;--i-sc:#222222;--i-hl:#3a3a3a;--i-ol:#606060;
  --i-t1:#eeeeee;--i-t2:#b4b4b4;--i-t3:#ADB0B7;--i-sub:#BDB6CF;--i-mk:#C2AE98;--i-ml:#A08F7C;--i-ac:#C4B8F4;--i-er:#F2B8B5;
  --i-pr:#eeeeee;--i-onpr:#111111;--i-band:#eeeeee;--i-onb:#111111;--i-onbv:rgba(17,17,17,.68);--i-bsel:#D7D5E4;--i-acb:#4B3AA6;--i-subb:#6E6491;--i-mkb:#76685A;
  --i-state:rgba(238,238,238,.10);
  position:absolute;inset:0;font-family:var(--fs);color:var(--i-t1);font-size:11px;line-height:1.45;-webkit-user-select:none;user-select:none}
.ph.lt .vi-1-v{--i-bg:#f9f9f9;--i-sf:#fcfcfc;--i-sc:#f0f0f0;--i-hl:#d9d9d9;--i-ol:#bbbbbb;
  --i-t1:#202020;--i-t2:#646464;--i-t3:#6F727A;--i-sub:#6E6491;--i-mk:#76685A;--i-ac:#4B3AA6;--i-er:#B3261E;
  --i-pr:#202020;--i-onpr:#fcfcfc;--i-band:#202020;--i-onb:#fcfcfc;--i-onbv:rgba(252,252,252,.68);--i-bsel:#3A3842;--i-acb:#C4B8F4;--i-subb:#BDB6CF;--i-mkb:#C2AE98;
  --i-state:rgba(32,32,32,.08)}
.vi-1-v button{font:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer}
.vi-1-hide{display:none!important}
.pf.vi-1 .sbar{z-index:9}
.vi-1-v button:focus-visible,.vi-1-v [tabindex]:focus-visible{outline:2px solid var(--i-t1);outline-offset:2px}

/* ── 괘선 — 모든 선은 이 한 클래스(1dp hairline). 가운데에서 양쪽으로 300ms 표준(새 효과) ── */
.vi-1-rl{display:block;height:1px;background:var(--i-hl);transform-origin:50% 50%;flex:none}
@keyframes vi-1-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.vi-1-in .vi-1-rl.dr,.vi-1-rl.dr.vi-1-in{animation:vi-1-rule .3s cubic-bezier(.2,0,0,1) both}
/* ◆ — 묶음 머리 앞(3단 글색) */
.vi-1-dm{display:inline-block;width:5px;height:5px;background:var(--i-t3);transform:rotate(45deg);flex:none;margin:0 7px 0 1px}
/* 큰 숫자 — 명조 400(vi_parts .vi-p-num과 같은 글꼴 · 실버니아는 라틴 표지에만), 1단 글색 */
.vi-1-n{font:400 17px/1 var(--fsr);color:var(--i-t1);font-variant-numeric:lining-nums;letter-spacing:0;margin:0 0 0 2px}

/* ── 위 막대 = 2단 머리. 면을 걷어 바탕 그대로(앱 CvTopBar = surface) · 64dp = 50px ── */
.vi-1-top{position:absolute;left:0;right:0;top:0;height:74px;padding:24px 3px 0;box-sizing:border-box;display:flex;align-items:center;z-index:3;background:var(--i-bg)}
.vi-1-top .ib{width:38px;height:38px;display:grid;place-items:center;color:var(--i-t1);flex:none;border-radius:50%}
.vi-1-top .tt{flex:1;min-width:0;padding:0 4px;display:flex;flex-direction:column;justify-content:center}
.vi-1-top .tt.pl{padding-left:10px}
.vi-1-top .tt small{display:block;font:400 9px/1.3 var(--fsr);letter-spacing:.08em;color:var(--i-t2);margin-bottom:1px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-top .tt b{display:block;font:700 16px/1.25 var(--fsr);color:var(--i-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-top .tt i{display:block;font:400 9.5px/1.3 var(--fs);font-style:normal;color:var(--i-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-save{display:flex;align-items:center;gap:3px;padding:0 9px 0 4px;font:500 9px var(--fs);color:var(--i-t2);white-space:nowrap;flex:none}

/* ── 육각 알약 — 테만(1dp). 양 끝 = 고정 폭 12px 선(늘어나도 각이 같게), 가운데 = 위아래 1px 선. 속은 칠하지 않음 ──
   단계는 둘(조정자 결정): 주(앱 채움 primary) = 1단 글색 테 + 글 700 · 보조(앱 테 단추 · CvFab) = 2단 글색 테 + 600. outline 테 500 단계는 대비 3 : 1 미달이라 없앰. 위험 = error 테 + error 글 600 */
.vi-1-hx{--hb:var(--i-t1);--ht:var(--i-t1);--hf:transparent;--hw:700;--h:38px;--fz:11px;
  position:relative;display:inline-flex;align-items:stretch;height:var(--h);flex:none;color:var(--ht);vertical-align:middle}
.vi-1-hx>svg{flex:none;width:12px;height:100%;overflow:visible;display:block}
.vi-1-hx>svg .f{fill:var(--hf);stroke:none;transition:fill 150ms cubic-bezier(.2,0,0,1)}
.vi-1-hx>svg .s{fill:none;stroke:var(--hb);stroke-width:1;vector-effect:non-scaling-stroke}
.vi-1-hx>svg .d{fill:var(--hb);stroke:none}
.vi-1-hx>svg.r{transform:scaleX(-1)}
.vi-1-hx>.m{flex:1 1 auto;display:flex;align-items:center;justify-content:center;gap:6px;padding:0 8px;min-width:0;box-sizing:border-box;
  background:var(--hf);box-shadow:inset 0 1px 0 var(--hb),inset 0 -1px 0 var(--hb);font:var(--hw) var(--fz)/1 var(--fs);color:var(--ht);white-space:nowrap;
  transition:background 150ms cubic-bezier(.2,0,0,1)}
.vi-1-hx:active{--hf:color-mix(in srgb,var(--ht) 12%,transparent)}
.vi-1-hx.bg{--hf:var(--i-bg)}.vi-1-hx.bg:active{--hf:color-mix(in srgb,var(--ht) 12%,var(--i-bg))}
.vi-1-hx.pp{--hb:var(--i-t2);--hw:600}
.vi-1-hx.er{--hb:var(--i-er);--ht:var(--i-er);--hw:600}
.vi-1-hx.st{--hb:#F3F1EC;--ht:#F3F1EC;--fz:12px}
.vi-1-hx.vi-1-fb{--h:44px}
.vi-1-hx.sm{--h:32px}
.vi-1-hx.wd{display:flex;width:100%}
.vi-1-hx.off{opacity:.38;pointer-events:none}
.vi-1-hx:focus-visible{outline:none}
.vi-1-hx:focus-visible>svg .s{stroke-width:2}.vi-1-hx:focus-visible>.m{box-shadow:inset 0 2px 0 var(--hb),inset 0 -2px 0 var(--hb)}
body.rm .vi-1-hx>svg .f,body.rm .vi-1-hx>.m{transition:none}
.vi-1-fab{position:absolute;right:13px;bottom:16px;z-index:3;display:inline-flex}

/* ── 앱 모양 단추(「앱 지금」 그림 · 글 단추) ── */
.vi-1-b{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:38px;padding:0 19px;border-radius:19px;font:600 11px/1 var(--fs)!important;white-space:nowrap;box-sizing:border-box;flex:none}
.vi-1-b.fill{background:var(--i-pr)!important;color:var(--i-onpr)!important}
.vi-1-b.out{border:1px solid var(--i-ol)!important;color:var(--i-pr)!important}
.vi-1-b.txt{color:var(--i-pr)!important;padding:0 10px}
.vi-1-b.txt.er{color:var(--i-er)!important}
.vi-1-b.st{background:#F3F1EC!important;color:#0A0A0C!important;font:700 12px/1 var(--fs)!important;padding:0 17px}
.vi-1-b.ink{height:44px;border-radius:14px;padding:0 16px 0 13px;background:var(--i-pr)!important;color:var(--i-onpr)!important;box-shadow:0 3px 5px rgba(0,0,0,.3)}
.vi-1-b.paper{height:44px;border-radius:13px;padding:0 13px;background:var(--i-sf)!important;color:var(--i-t1)!important;border:1px solid var(--i-hl)!important;box-shadow:0 2px 3px rgba(0,0,0,.3)}
.vi-1-b.wd{display:flex;width:100%}
.vi-1-b:active{filter:brightness(.92)}

/* ── 괘선 알림 — 앱 스낵바(칸 면 · 14dp · 그림자)를 걷고 바탕색 띠 + 위 · 아래 괘선(앱 Hairline 1dp, 끝 흐림 없음 · 가운데 마름모 = 3단 글 meta) + 가운데 글 ── */
.vi-1-sn{position:absolute;left:10px;right:10px;bottom:16px;z-index:6;display:flex;align-items:center;gap:4px;min-height:42px;padding:6px 4px 6px 13px;box-sizing:border-box;background:var(--i-bg);color:var(--i-t1)}
.vi-1-sn.na{padding:6px 13px}
.vi-1-sn>b{flex:1;min-width:0;font:400 11px/1.4 var(--fs);text-align:center}
.vi-1-sn .sa{height:38px;padding:0 10px;color:var(--i-ac)!important;font:600 11px/1 var(--fs)!important;flex:none}
.vi-1-sn>.vi-1-rl{position:absolute;left:0;right:0;background:var(--i-hl)}
.vi-1-sn>.vi-1-rl.t{top:0}.vi-1-sn>.vi-1-rl.b{bottom:0}
.vi-1-sn>.vi-1-rl::after{content:"";position:absolute;left:50%;top:50%;width:5px;height:5px;margin:-2.5px 0 0 -2.5px;background:var(--i-t3);transform:rotate(45deg)}
.vi-1-live .vi-1-sn{display:none}.vi-1-live .vi-1-sn.on{display:flex}

/* ── 덮개 · 시트 · 확인 창 · 메뉴 ── 그림자 없음 · 모서리 0 */
.vi-1-dim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:4}
.vi-1-sh{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--i-sf);padding:0 16px 16px;box-sizing:border-box;box-shadow:inset 0 1px 0 var(--i-ol)}
.vi-1-sh .hdl{display:block;width:25px;height:3px;border-radius:2px;background:var(--i-t2);opacity:.4;margin:13px auto 13px}
.vi-1-sh .st{margin:0;font:700 16px/1.3 var(--fsr);color:var(--i-t1);text-align:center}
.vi-1-sh .st small{display:block;font:400 9px/1.3 var(--fsr);letter-spacing:.08em;color:var(--i-t2);margin-bottom:2px}
.vi-1-sh .st+.vi-1-rl{margin:9px 0 13px}
.vi-1-acts{display:flex;gap:8px;margin-top:13px}
.vi-1-acts>*{flex:1 1 0}
.vi-1-dlg{position:absolute;left:24px;right:24px;top:50%;transform:translateY(-50%);z-index:5;background:var(--i-sc);padding:19px 19px 12px;box-sizing:border-box}
.vi-1-dlg h4{margin:0;font:700 16px/1.4 var(--fsr);color:var(--i-t1)}
.vi-1-dlg h4+.vi-1-rl{margin:10px 0 0}
.vi-1-dlg p{margin:10px 0 0;font:400 11px/1.6 var(--fs);color:var(--i-t2);white-space:pre-line}
.vi-1-dlg .da{display:flex;justify-content:flex-end;align-items:center;gap:6px;margin-top:17px}
.vi-1-mn{position:absolute;z-index:7;min-width:150px;padding:4px 0;background:var(--i-sc);box-shadow:inset 0 0 0 1px var(--i-ol);box-sizing:border-box}
.vi-1-mi{display:flex;align-items:center;gap:10px;height:38px;padding:0 13px 0 10px;font:400 11px/1 var(--fs);color:var(--i-t1);cursor:pointer;white-space:nowrap}
.vi-1-mi .ico{width:19px;display:grid;place-items:center;color:var(--i-t2);flex:none}
.vi-1-mi .ico.mk{color:var(--i-mk)}
.vi-1-mi.er,.vi-1-mi.er .ico{color:var(--i-er)}
.vi-1-mi.off{opacity:.38;pointer-events:none}
.vi-1-mi .end{margin-left:auto;color:var(--i-t2)}
.vi-1-mi:active{background:var(--i-state)}
.vi-1-mn>.vi-1-rl{margin:4px 1px}
.vi-1-live .vi-1-mn{display:none}.vi-1-live .vi-1-mn.on{display:block}

/* ── 입력칸 — 앱 OutlinedTextField(Library.kt 509–516 · NewDocSheet.kt 276–287) 테 1dp 그대로, 모서리 4dp → 0(vi_parts .vi-p-in과 같음). 포커스 = 테 2dp + 라벨 색(새 프로젝트 = primary, 새 문서 = 보라) ── */
.vi-1-fld{position:relative;display:flex;align-items:center;min-height:44px;padding:0 12px;background:none;border:1px solid var(--i-ol);font:400 12px/1.3 var(--fs);color:var(--i-t1);box-sizing:border-box}
.vi-1-fld+.vi-1-fld{margin-top:13px}
.vi-1-fld .lb{position:absolute;left:8.5px;top:-6px;padding:0 3px;font:400 9.5px/12px var(--fs);color:var(--i-t2);background:var(--i-sf)}
.vi-1-fld .ph0{color:var(--i-t2)}
.vi-1-fld.e{align-items:center}
.vi-1-fld .cur{display:inline-block;width:1px;height:14px;background:var(--fc,var(--i-pr));vertical-align:-3px;margin:0 1px}
.vi-1-fld.on{border:1.6px solid var(--fc,var(--i-pr));padding:0 11.4px}.vi-1-fld.on .lb{color:var(--fc,var(--i-pr));left:7.9px;top:-6.6px}
.vi-1-fld.ac{--fc:var(--i-ac)}
.vi-1-fld .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-fld .dd{flex:none;color:var(--i-t2);margin-right:-4px}

/* ── 앱 패널(반대 색 띠) — 앱 그대로 ── */
.vi-1-pn{position:absolute;left:0;top:0;bottom:0;width:240px;z-index:5;background:var(--i-band);color:var(--i-onb);display:flex;flex-direction:column;padding:30px 0 8px;box-sizing:border-box}
.vi-1-pn.perm{width:213px;z-index:3;padding-top:14px}
.vi-1-pn .nm{padding:6px 13px 0 19px;font:700 17px/1.3 var(--fsr);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vi-1-pn .ln{width:38px;height:1px;background:var(--i-mkb);margin:8px 0 12px 19px}
.vi-1-pi{position:relative;display:flex;align-items:center;gap:11px;min-height:38px;margin:1.5px 8px;padding:0 11px;border-radius:9px;cursor:pointer;box-sizing:border-box}
.vi-1-pi .ico{width:17px;display:grid;place-items:center;color:var(--i-subb);flex:none}
.vi-1-pi b{flex:1;min-width:0;font:600 12.5px/1.3 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-pi .end{font:600 9.5px var(--fs);color:var(--i-onbv);flex:none}
.vi-1-pi.on{background:var(--i-bsel)}
.vi-1-pi.on::before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:3px;border-radius:3px;background:var(--i-acb)}
.vi-1-pi.on .ico{color:var(--i-acb)}.vi-1-pi.on b{font-weight:700}
.vi-1-pn hr{border:0;height:1px;background:var(--i-onb);opacity:.12;margin:6px 16px}
.vi-1-sp{flex:1}
.vi-1-sq{display:flex;gap:6px;margin:0 13px 9px}
.vi-1-sq span{flex:1;height:32px;display:grid;place-items:center;border-radius:9px;border:1px solid color-mix(in srgb,var(--i-onb) 16%,transparent);background:color-mix(in srgb,var(--i-onb) 4%,transparent);color:var(--i-onb)}
.vi-1-sq span.mk{color:var(--i-mkb)}
.vi-1-pfind{display:flex;align-items:center;gap:8px;height:38px;margin:0 13px 6px;padding:0 11px;border-radius:19px;background:color-mix(in srgb,var(--i-onb) 6%,transparent);color:var(--i-onbv);font:400 11px var(--fs)}
.vi-1-pl{font:600 9.5px var(--fs);color:var(--i-subb);padding:10px 19px 3px}
.vi-1-pd{display:flex;align-items:center;gap:6px;min-height:38px;margin:0 8px;padding:0 11px;font:400 11px var(--fs);color:var(--i-onb);border-radius:9px}
.vi-1-pd em{font-style:normal;font-weight:600;color:var(--i-mkb);min-width:9px}
.vi-1-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vi-1-ps{flex:1;min-height:0;overflow:hidden;margin-top:4px;-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
/* 쓰는 중 구슬(앱 WritingOrb — 발광 점 + 금 테) */
.vi-1-orb{display:inline-block;width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:radial-gradient(circle,#E6E0FF 0 30%,#8F72E6 70%);box-sizing:border-box;flex:none}

/* ── 움직임 — 앱 CvMotion · M3 기본(근사) ── */
@keyframes vi-1-fade{from{opacity:0}to{opacity:1}}
@keyframes vi-1-fo{from{opacity:1}to{opacity:0}}
@keyframes vi-1-up{from{transform:translateY(100%)}to{transform:none}}
@keyframes vi-1-down{from{transform:none}to{transform:translateY(100%)}}
@keyframes vi-1-dlg{from{opacity:0;transform:translateY(-50%) scale(.9)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vi-1-mn{from{opacity:0;transform:scale(.8)}to{opacity:1;transform:none}}
@keyframes vi-1-drw{from{transform:translateX(-100%)}to{transform:none}}
@keyframes vi-1-ar{from{opacity:0;transform:translateY(10%)}to{opacity:1;transform:none}}
.vi-1-in.vi-1-sh{animation:vi-1-up .45s cubic-bezier(.05,.7,.1,1) both}
.vi-1-out.vi-1-sh{animation:vi-1-down .3s cubic-bezier(.3,0,.8,.15) both}
.vi-1-in.vi-1-dim{animation:vi-1-fade .2s cubic-bezier(.2,0,0,1) both}
.vi-1-in.vi-1-dlg{animation:vi-1-dlg .3s cubic-bezier(.05,.7,.1,1) both}
.vi-1-in.vi-1-mn{animation:vi-1-mn .15s cubic-bezier(.05,.7,.1,1) both}
.vi-1-in.vi-1-sn{animation:vi-1-fade .15s cubic-bezier(.2,0,0,1) both}
.vi-1-in.vi-1-sn>.vi-1-rl{animation:vi-1-rule .3s cubic-bezier(.2,0,0,1) both}
.vi-1-in.vi-1-sh .vi-1-rl.dr{animation:vi-1-rule .3s cubic-bezier(.2,0,0,1) .15s both}
.vi-1-in.vi-1-dlg .vi-1-rl.dr{animation:vi-1-rule .3s cubic-bezier(.2,0,0,1) .1s both}
.vi-1-in.vi-1-pn{animation:vi-1-drw .3s cubic-bezier(.05,.7,.1,1) both}
.vi-1-in.vi-1-ar{animation:vi-1-ar .32s cubic-bezier(.05,.7,.1,1) both}
@media (prefers-reduced-motion:reduce){
  .vi-1-in.vi-1-sh,.vi-1-in.vi-1-mn,.vi-1-in.vi-1-sn,.vi-1-in.vi-1-pn,.vi-1-in.vi-1-dim,.vi-1-in.vi-1-ar,.vi-1-in.vi-1-dlg{animation:vi-1-fade .15s linear both}
  .vi-1-in .vi-1-rl.dr,.vi-1-rl.dr.vi-1-in,.vi-1-in.vi-1-sn>.vi-1-rl,.vi-1-in.vi-1-sh .vi-1-rl.dr,.vi-1-in.vi-1-dlg .vi-1-rl.dr{animation:none}
  .vi-1-out.vi-1-sh{animation:vi-1-fo .15s linear both}}
body.rm .vi-1-in.vi-1-sh,body.rm .vi-1-in.vi-1-mn,body.rm .vi-1-in.vi-1-sn,body.rm .vi-1-in.vi-1-pn,body.rm .vi-1-in.vi-1-dim,body.rm .vi-1-in.vi-1-ar,body.rm .vi-1-in.vi-1-dlg{animation:vi-1-fade .15s linear both}
body.rm .vi-1-in .vi-1-rl.dr,body.rm .vi-1-rl.dr.vi-1-in,body.rm .vi-1-in.vi-1-sn>.vi-1-rl,body.rm .vi-1-in.vi-1-sh .vi-1-rl.dr,body.rm .vi-1-in.vi-1-dlg .vi-1-rl.dr{animation:none}
body.rm .vi-1-out.vi-1-sh{animation:vi-1-fo .15s linear both}

/* 그림 옆 단추 · 「앱 지금」 꼬리표 */
.vi-1-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.vi-1-btns button{font:500 11px/1 var(--fs);padding:6px 10px;border-radius:12px;border:1px solid var(--ln,#ccc);background:none;cursor:pointer;color:inherit}
.vi-1-btns button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}
.pf.vi-1-now>.tag{background:#e8e8e8;color:#202020}

/* 빈 화면 = 앱 EmptyState(제목 + 안내 · 그림 없음) */
.vi-1-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:0 25px}
.vi-1-empty b{font:700 16px/1.35 var(--fsr);color:var(--i-t1)}
.vi-1-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--i-t2)}
.vi-1-empty .ac{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:12px}

/* 표지 = 앱 FramedCover(markLine 1dp 액자 · 안쪽 2px) — I는 그림자만 걷음 */
.vi-1-cv{display:block;flex:none;line-height:0;padding:2px;border:1px solid var(--i-ml);border-radius:5px;background:var(--i-sf)}
.vi-1-cv svg.art{display:block;border-radius:2px}
.vi-1-app .vi-1-cv{box-shadow:0 1px 2px rgba(0,0,0,.3)}
.ph.lt .vi-1-app .vi-1-cv{box-shadow:0 1px 2px rgba(0,0,0,.12)}

/* 묶음 머리 — 괘선 위 + ◆ + 글(서재 구역 머리 · 사무소 정리 · 펼친 사무소 요약) */
.vi-1-gh{display:flex;flex-direction:column}
.vi-1-gh .vi-1-ghr{display:flex;align-items:center;justify-content:space-between;min-height:38px}
/* 글 = 앱 SectionLabel(Components.kt 237–243): labelLarge 14sp 600 · onSurfaceVariant(2단 글색) */
.vi-1-gh h3{margin:0;display:flex;align-items:center;font:600 11px/1.2 var(--fs);color:var(--i-t2);letter-spacing:.007em}
/* 서재 구역 머리는 앱 ShelfSectionHead(LibraryShelf.kt 121–140): 15sp Bold · 1단 글색 그대로 */
.vi-1-lgh .vi-1-gh h3{font:700 12px/1.2 var(--fs);color:var(--i-t1);letter-spacing:.02em}
.vi-1-gh .ac{height:38px;display:flex;align-items:center;gap:1px;padding:0 0 0 8px;font-size:10px;color:var(--i-t2);cursor:pointer}
.vi-1-app .vi-1-gh .vi-1-rl,.vi-1-app .vi-1-dm{display:none}
.vi-1-app .vi-1-n{font:inherit;margin:0}
"""


# ═══════════════════════════ 공통 ═══════════════════════════
def fig(body, dark=True, cls="", label="", sub="", tag="", now=False):
    c = f"v4 vi-1{' vi-1-now' if now else ''}{' ' + cls if cls else ''}"
    return phone(body, "ink", dark, cls=c, label=("앱 지금 · " + label) if now else label, sub=sub, tag=tag or ("앱 지금" if now else ""))


def wfig(body, dark=True, cls="", label="", sub="", w=640, h=540, tag=""):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h, tag=tag)
    return f.replace('class="pf wide"', f'class="pf wide v4 vi-1{" " + cls if cls else ""}"', 1)


def btns(*items):
    return '<div class="vi-1-btns">' + "".join(items) + "</div>"


RPL = '<button type="button" data-vi1r>움직임 다시 보기</button>'


def rpl(f):
    """정지 그림 안의 움직임(시트 · 창 · 메뉴 · 알림 · 괘선)을 다시 재생. 화면에 처음 보일 때도 한 번 돈다."""
    return f.replace('class="pf ', 'data-vi1auto class="pf ', 1).replace("</figcaption>", btns(RPL) + "</figcaption>", 1)


def V(inner, cls="", app=False):
    c = " ".join(x for x in ("vi-1-v", "vi-1-app" if app else "", cls) if x)
    return f'<div class="{c}">{inner}</div>'


def rl(cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<i class="vi-1-rl{" " + cls if cls else ""}"{st} aria-hidden="true"></i>'


def num(n):
    return f'<span class="vi-1-n">{n}</span>'


DM = '<i class="vi-1-dm" aria-hidden="true"></i>'


def _cap(h):
    """육각 끝 한쪽(12 × h) — 면(.f) · 선(.s) · 안쪽 작은 마름모(.d)."""
    m = h / 2
    return (f'<svg viewBox="0 0 12 {h}" preserveAspectRatio="none" aria-hidden="true">'
            f'<path class="f" d="M12 0L0 {m}L12 {h}Z"/><path class="s" d="M12 .5L.7 {m}L12 {h - .5}"/>'
            f'<path class="d" d="M9.6 {m - 2.1}L11.7 {m}L9.6 {m + 2.1}L7.5 {m}Z"/></svg>')


def hx(label, kind="", icon=None, cls="", attrs="", isz=15, h=None):
    """테만 있는 육각 알약. kind: ""(주) · "pp"(보조 — 2단 글색 600) · "er"(위험) · "st"(무대). outline 단계 없음. cls에 vi-1-fb · sm · wd · bg · off."""
    if h is None:
        h = 44 if "vi-1-fb" in cls else (32 if "sm" in cls else 38)
    i = ic(icon, isz, 1.6) if icon else ""
    c = " ".join(x for x in ("vi-1-hx", kind, cls) if x)
    cap = _cap(h)
    capr = cap.replace("<svg ", '<svg class="r" ', 1)
    return f'<button type="button" class="{c}" {attrs}>{cap}<span class="m">{i}{label}</span>{capr}</button>'


def ab(label, kind="fill", icon=None, cls="", attrs="", isz=15):
    """앱 모양 단추(「앱 지금」 그림 · 확인 창 「취소」 같은 글 단추)."""
    i = ic(icon, isz, 1.6) if icon else ""
    c = " ".join(x for x in ("vi-1-b", kind, cls) if x)
    return f'<button type="button" class="{c}" {attrs}>{i}{label}</button>'


def top(title, small="", sub="", lead="menu", right="", lead_label="사이드 패널 열기", app=False, lead_html=None):
    """2단 머리(I) / 앱 CvTopBar(app — 제목 아래 부제)."""
    if lead_html is not None:
        ld = lead_html
    else:
        ld = f'<button type="button" class="ib" aria-label="{lead_label}">{ic(lead, 19, 1.5)}</button>' if lead else ""
    if not app and small:
        tt = f"<small>{small}</small><b>{title}</b>"
    else:
        tt = f"<b>{title}</b>" + (f"<i>{sub}</i>" if sub else "")
    st = ' style="background:var(--i-sf)"' if app else ""
    return f'<div class="vi-1-top"{st}>{ld}<span class="tt{"" if (lead or lead_html) else " pl"}">{tt}</span>{right}</div>'


def snack(text, action=None, cls="", style="", attrs=""):
    st = f' style="{style}"' if style else ""
    ac = f'<button type="button" class="sa">{action}</button>' if action else ""
    c = "vi-1-sn" + ("" if action else " na") + (" " + cls if cls else "")
    return f'<div class="{c}"{st} {attrs} role="status">{rl("t")}{rl("b")}<b>{text}</b>{ac}</div>'


def dim(cls=""):
    return f'<div class="vi-1-dim {cls}"></div>'


def dialog(title, body, ok, cls="vi-1-in"):
    """앱 ConfirmDialog — 취소(글 단추, 앱 그대로) · 확인(위험 = 테만 육각 + error 글)."""
    return (f'<div class="vi-1-dlg {cls}" role="dialog" aria-modal="true"><h4>{title}</h4>{rl("dr")}<p>{body}</p><div class="da">'
            + ab("취소", "txt") + hx(ok, "er") + "</div></div>")


def menu(rows, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="vi-1-mn {cls}"{st} role="menu">{rows}</div>'


def mi(label, icon=None, cls="", attrs="", end="", icls=""):
    i = f'<span class="ico {icls}">{ic(icon, 17, 1.5)}</span>' if icon else ""
    e = f'<span class="end">{end}</span>' if end else ""
    return f'<div class="vi-1-mi {cls}" role="menuitem" {attrs}>{i}<span>{label}</span>{e}</div>'


def empty(title, body, actions=""):
    ac = f'<div class="ac">{actions}</div>' if actions else ""
    return f'<div class="vi-1-empty"><b>{title}</b><p>{body}</p>{ac}</div>'


def pi(label, icon, on=False, end=""):
    e = f'<span class="end">{end}</span>' if end else ""
    return f'<div class="vi-1-pi{" on" if on else ""}"><span class="ico">{ic(icon, 17, 1.5)}</span><b>{label}</b>{e}</div>'


def lib_panel(cur="서재", perm=False, active=5, fav=4, cls="vi-1-in"):
    """앱 LibraryPanel 그대로(ProjectPanel.kt 211–252)."""
    inner = ('<div class="nm">Civilight</div><div class="ln"></div>'
             + pi("사무소", "hour", cur == "사무소") + pi("서재", "book", cur == "서재", f"진행 중 {active}")
             + pi("즐겨찾기", "vi-1-staro", cur == "즐겨찾기", str(fav)) + pi("조사 수첩", "vi-1-books")
             + "<hr>" + pi("기밀 서고", "lock") + '<span class="vi-1-sp"></span>' + pi("웹에 연결", "vi-1-qr") + pi("설정", "set"))
    return f'<div class="vi-1-pn{" perm" if perm else " " + cls}">{inner}</div>'


def notes(ref, spec, review, js, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — I · 게임 근거 · 앱에서 그대로 둔 것</h3>'
            + ref_table(ref, head=("항목", "I", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것(파일:줄)"))
            + '<h3 style="margin-top:18px">사양 — Compose로 옮길 값(폭 300px = 380dp, ×0.79)</h3>'
            + ref_table(spec, head=("부품", "크기 · 간격 · 글(px ← dp · sp)", "상태(눌림 · 고름 · 끔 · 포커스)", "움직임(ms · 이징)"))
            + '<h3 style="margin-top:18px">검토 — 사용성 · 난잡함(잰 값)</h3>' + ref_table(review, head=("갈래", "항목", "결과", "비고")) + extra + js)


COMMON_JS = r"""<script>
window.VI1=window.VI1||(()=>{
  const rm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay=(el,c='vi-1-in')=>{if(!el)return;el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
  const arm=()=>{
    document.querySelectorAll('[data-vi1r]').forEach(b=>b.addEventListener('click',()=>{const f=b.closest('figure');f.querySelectorAll('.vi-1-in').forEach(x=>replay(x));}));
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.querySelectorAll('.vi-1-in').forEach(x=>replay(x));io.unobserve(e.target);}}),{threshold:.45});
    document.querySelectorAll('figure[data-vi1auto]').forEach(f=>io.observe(f));};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',arm);else arm();
  return {rm,replay};
})();
</script>"""


# ═══════════════════════════ 사무소 ═══════════════════════════
CSS += r"""
/* ═════ 사무소 — 무대 = 앱 효과 원본(StageInk #0A0A0C) · 무대 위 부품은 테마와 무관 ═════ */
.pf.vi-1-h .ph.dk,.pf.vi-1-h .ph.lt{background:%STAGE%!important}
.vi-1-h .hmsw.fbsw{position:absolute;inset:0;z-index:0}
.vi-1-h .lqst.hm6,.vi-1-h .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:%STAGE%}
.vi-1-h .trL{background:%STAGE%}
.vi-1-h .trL.trB{background:#111111}
/* 끝 칸 「+」 = 앱 PlusOnStage(64dp = 50px). I: 유리 면을 걷고 선 원만 */
/* 「+」는 앱 유리 면(흰 .12)을 남김 — 걷으면 모래시계 유리 위에서 보이지 않음(검토 표) */
.vi-1-h .hmplus{width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.35);color:#F3F1EC;box-shadow:none}
.vi-1-ui{position:absolute;inset:0;z-index:3;pointer-events:none;color:#F3F1EC}
.vi-1-ui button{pointer-events:auto}
.vi-1-tp{position:absolute;left:3px;right:3px;top:27px;height:38px;display:flex;justify-content:space-between}
.vi-1-pib{width:38px;height:38px;display:grid;place-items:center;color:#F3F1EC;border-radius:50%}
.vi-1-bt{position:absolute;left:16px;right:16px;bottom:16px;display:flex;flex-direction:column;align-items:center;gap:11px}
.vi-1-h .hmts{position:relative;width:100%;height:76px;margin:0}
.vi-1-h .hmt{position:absolute;left:0;right:0;top:auto;bottom:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px;padding:0;pointer-events:none}
.vi-1-h .hmt b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font:700 19px/1.28 var(--fsr);color:#F3F1EC;text-shadow:none}
.vi-1-h .hmt span{font-size:11px;line-height:1.45;color:#D2CFC8;text-shadow:none}
.vi-1-h .hmt small{font-size:9.5px;line-height:1.4;color:#A9A59D;text-shadow:none}
.vi-1-ctl{display:flex;align-items:center;gap:11px}
.vi-1-ctl>*{pointer-events:auto}
/* ‹ › = 앱 RoundIcon(48dp). I: 유리 면(흰 .12)을 걷고 선 원(흰 .35)만 */
.vi-1-rd{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:#F3F1EC;background:none!important;border:1px solid rgba(255,255,255,.35)!important;box-sizing:border-box}
.vi-1-rd:active{background:rgba(255,255,255,.12)!important}
.vi-1-app .vi-1-rd{background:rgba(255,255,255,.12)!important}
.vi-1-rd.off{pointer-events:none!important}.vi-1-rd.off svg{opacity:.35}
.vi-1-h .hmdots{display:flex;gap:5px;align-items:center;justify-content:center;height:11px;margin:0}
.vi-1-h .hmdots i{width:4px;height:4px;border-radius:2px;background:rgba(243,241,236,.4);transition:width .2s,background .2s}
.vi-1-h .hmdots i.on{width:11px;background:#F3F1EC}
.vi-1-h .hmdots i.pl{width:8px;height:8px;border-radius:0;background:none;color:rgba(243,241,236,.4);display:grid;place-items:center}
.vi-1-h .hmdots i.pl.on{width:8px;color:#F3F1EC}
.vi-1-emp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:5px}
.vi-1-emp b{font:700 17px/1.3 var(--fsr);color:#F3F1EC}
.vi-1-emp span{font-size:11px;line-height:1.5;color:#D2CFC8}
/* 「무대 안」 배치(설정): 위 막대(테마) 아래 무대 · 맨 아래 시스템 막대 */
.vi-1-stg{position:absolute;left:0;right:0;top:74px;bottom:19px;overflow:hidden;background:%STAGE%}
.vi-1-nvs{position:absolute;left:0;right:0;bottom:0;height:19px;display:grid;place-items:center;z-index:2;background:var(--i-bg)}
.vi-1-nvs i{width:72px;height:3px;border-radius:2px;background:var(--i-t2);opacity:.6}
.pf.vi-1-h .ph.lt .sbar{color:#3a3a3a!important;z-index:9}
/* 사무소 정리 — 앱 줄(칸 면 + 14dp + 테)을 걷고 괘선 사이 줄로 */
.vi-1-ar{position:absolute;inset:0;z-index:8;overflow:hidden}
.vi-1-ar>.vi-1-v{position:absolute;inset:0;background:var(--i-bg)}
.vi-1-ar .bd{position:absolute;left:13px;right:13px;top:76px;bottom:0}
.vi-1-hint{font-size:11px;line-height:1.5;color:var(--i-t2);padding:0 3px 8px}
.vi-1-list{display:flex;flex-direction:column}
.vi-1-arow{position:relative;display:flex;align-items:center;gap:8px;height:57px;padding:0 3px 0 0;box-sizing:border-box;box-shadow:inset 0 -1px 0 var(--i-hl);background:var(--i-bg);transition:box-shadow 150ms cubic-bezier(.2,0,0,1)}
.vi-1-arow.lift{z-index:2;box-shadow:inset 0 1px 0 var(--i-t1),inset 0 -1px 0 var(--i-t1)}
.vi-1-gr{width:35px;height:57px;display:grid;place-items:center;color:var(--i-t2);flex:none;cursor:grab;touch-action:none}
.vi-1-arow .tx{flex:1;min-width:0}
.vi-1-arow .tx b{display:block;font:700 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-arow .tx i{display:block;font:400 9.5px/1.35 var(--fs);font-style:normal;color:var(--i-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-mo2{width:38px;height:46px;display:grid;place-items:center;color:var(--i-t1);flex:none}
.vi-1-tail{height:44px;display:flex;align-items:center;gap:8px;padding:0 3px 0 10px;color:var(--i-t2);font-size:11px;box-sizing:border-box;opacity:.85;border-bottom:1px dashed var(--i-hl)}
/* 펼친 화면(사무소): 앱 패널 늘 보임 · 무대 · 옆 요약. I: 요약 판(먹 .72 + 선 · 20dp)을 걷고 무대 위 글 + 괘선 */
.vi-1-w .hmsw.fbsw{left:213px}
.vi-1-warea{position:absolute;left:213px;width:236px;bottom:14px;z-index:3;display:flex;justify-content:center;align-items:center;gap:11px}
.vi-1-sum{position:absolute;left:452px;right:14px;top:10px;bottom:10px;z-index:3;padding:6px 4px 12px 10px;display:flex;flex-direction:column;box-sizing:border-box;color:#F3F1EC}
.vi-1-sum .lib{align-self:flex-end;margin:-4px -6px 0 0}
.vi-1-sum .hmsums{position:relative;height:296px;flex:none}
.vi-1-sum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:3px;opacity:0}
.vi-1-sum .hmsum>b{font:700 17px/1.3 var(--fsr);color:#F3F1EC}
.vi-1-sum .hmsum>span.i{font-size:11px;line-height:1.45;color:#D2CFC8}
.vi-1-sum .hmsum>small{font-size:9.5px;color:#A9A59D}
.vi-1-sum .vi-1-rl{background:rgba(255,255,255,.35)} /* 무대 위 = 앱 StageInk.line 0x59FFFFFF(Home.kt 167) */
.vi-1-sum .sl{display:flex;align-items:center;font:600 9.5px var(--fs);letter-spacing:.06em;color:#D2CFC8;margin:5px 0 1px;min-height:22px}
.vi-1-sum .vi-1-dm{background:#A9A59D}
.vi-1-sum .rc{display:flex;align-items:center;gap:8px;min-height:35px;padding:0 3px;font-size:11px;color:#D2CFC8;cursor:pointer}
.vi-1-sum .rc svg{color:#A9A59D}
.vi-1-sum .hmsum>.vi-1-hx{margin-top:auto;align-self:flex-start;pointer-events:auto}
.vi-1-sum .hmj{display:flex;align-items:center;gap:8px;min-height:35px;height:35px;border:0;background:none!important;color:#D2CFC8;font:400 11px var(--fs);text-align:left;padding:0 3px;cursor:pointer}
.vi-1-sum .hmj.on{color:#F3F1EC;font-weight:700}
.vi-1-sum .hmj i{width:6px;height:6px;border-radius:50%;flex:none}
""".replace("%STAGE%", STAGE)

# (이름, 한 줄 소개, 날짜, 표지, 원고 장, 위키, 빛 색) — 즐겨찾기 넷 = home.js 빛 색 순서
PROJ = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:41", "palace", 3, 12, "#8FB2F2"),
        ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 23:12", "archive", 2, 9, "#C2AE98"),
        ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#BDB6CF"),
        ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "11월 30일", "lab", 1, 7, "#8F72E6")]
N = len(PROJ)
RECENT_CH = [("2장 · 연회 다음 날", "3장 · 동쪽 회랑", "1장 · 연회"), ("2장 · 감찰관의 장부", "1장 · 미결 서랍"),
             ("2장 · 봉인", "1장 · 회랑"), ("1장 · 녹는점",)]


def stage(lit=1, k=0, static=False, wide_=False, app=False):
    hue = HUES[k] if lit else "1,1,1,0"
    cls = "lqst hm6 fb" + (" hmb" if static else "")
    ex = ' data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6"' if wide_ else ""
    bud = 230000 if wide_ else (60000 if static else 160000)
    pon = static and not lit
    pst = ' style="opacity:1;transform:none"' if pon else ""
    return (f'<div class="{cls}" data-bud="{bud}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga" data-bgc="{STAGE}"{ex}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus{" on" if pon else ""}{" app" if app else ""}" data-vi1="new" aria-label="새 프로젝트"{pst}>{ic("plus", 22, 1.6)}</button></div>')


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


def stage_btn(label, icon, app=False, cls="", attrs=""):
    if app:
        return ab(label, "st", icon=icon, cls=cls, attrs=attrs, isz=14)
    return hx(label, "st", icon=icon, cls=cls, attrs=attrs, isz=14)


def ctl(k, live=False, app=False):
    prev = f'<button type="button" class="vi-1-rd{" off" if k == 0 else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("vi-1-l", 17, 1.6)}</button>'
    nxt = f'<button type="button" class="vi-1-rd{" off" if k >= N else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 17, 1.6)}</button>'
    opn = stage_btn("열기", "book", app, cls="vi-1-open", attrs='data-vi1="open"')
    new = stage_btn("새 프로젝트", "plus", app, cls="vi-1-newb", attrs='data-vi1="new"')
    if live:
        mid = opn + new.replace('class="', 'class="vi-1-hide ', 1)
    else:
        mid = opn if k < N else new
    return f'<div class="vi-1-ctl">{prev}{mid}{nxt}</div>'


def top_icons():
    return (f'<div class="vi-1-tp"><button type="button" class="vi-1-pib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>'
            f'<button type="button" class="vi-1-pib" aria-label="서재">{ic("book", 19, 1.5)}</button></div>')


def home_ui(k=0, live=False, empty_=False, icons=True, app=False):
    tp = top_icons() if icons else ""
    if empty_:
        bt = ('<div class="vi-1-bt"><div class="vi-1-emp"><b>사무소가 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div>'
              + stage_btn("서재로", "book", app) + "</div>")
    else:
        texts = "".join(hmt(i, show=(i == k)) for i in range(N + 1)) if live else hmt(k, True)
        bt = f'<div class="vi-1-bt"><div class="hmts">{texts}</div>{ctl(k, live, app)}{dots(None if live else k)}</div>'
    return f'<div class="vi-1-ui">{tp}{bt}</div>'


def new_sheet(hidden=False, typed=""):
    """앱 NewProjectSheet — 제목 · 한 줄 소개 · 취소 | 만들기. 포커스 = M3 기본 primary(이 시트는 accentTextFieldColors를 쓰지 않음)."""
    h = " vi-1-hide" if hidden else ""
    if typed:
        f1 = f'<div class="vi-1-fld on"><span class="lb">제목</span>{typed}<span class="cur"></span></div>'
    else:
        f1 = '<div class="vi-1-fld on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
    return (f'<div class="vi-1-dim vi-1-shdim vi-1-in{h}" data-vi1="cancel"></div>'
            f'<div class="vi-1-sh vi-1-nps vi-1-in{h}" role="dialog" aria-label="새 프로젝트"><span class="hdl"></span><div class="st">새 프로젝트</div>{rl("dr")}'
            + f1 + '<div class="vi-1-fld e"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div>'
            + '<div class="vi-1-acts">' + hx("취소", "pp", attrs='data-vi1="cancel"') + hx("만들기", "", attrs='data-vi1="cancel"') + "</div></div>")


def arrange(hidden=False, open_row=None, removed=None, live=True, lift=None):
    """사무소 정리(길게 누르기) — 2단 머리 「사무소 / 사무소 정리」, 앱 부제 「즐겨찾기 N개」는 목록 묶음 머리로(자리 옮김)."""
    cnt = N - (1 if removed is not None else 0)
    done = hx("완료", "", cls="sm", attrs='data-vi1="done"')
    right = f'<span style="margin-right:6px;display:inline-flex">{done}</span>'
    xb = f'<button type="button" class="ib" data-vi1="done" aria-label="닫기">{needle_x(18)}</button>'
    tb = top("사무소 정리", small="사무소", right=right, lead_html=xb)
    rows = ""
    for i, t in enumerate(PROJ):
        if removed is not None and i == removed:
            continue
        lc = " lift" if lift == i else ""
        st = ' style="transform:translateY(-14px)"' if lift == i else ""
        rows += (f'<div class="vi-1-arow{lc}" data-i="{i}"{st}><span class="vi-1-gr" aria-label="끌어서 순서 바꾸기">{ic("vi-1-grip", 16, 1)}</span>'
                 f'<span class="vi-1-cv">{art(t[3], 26, 37)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<button type="button" class="vi-1-mo2" data-amo aria-label="메뉴">{ic("more", 17, 1.6)}</button></div>')
    tail = f'<div class="vi-1-tail">{ic("plus", 14, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = menu("", cls="vi-1-amn") if live else ""
    ts = snack("사무소에서 뺐어요", "되돌리기", cls="vi-1-ats" + (" on vi-1-in" if removed is not None else ""))
    h = " vi-1-hide" if hidden else ""
    op = f' data-open="{open_row}"' if open_row is not None else ""
    gh = (f'<div class="vi-1-gh vi-1-in">{rl("dr")}<div class="vi-1-ghr"><h3>{DM}<span>즐겨찾기 {num(f"<span data-cnt=fav>{cnt}</span>")}개</span></h3></div></div>')
    return (f'<div class="vi-1-ar{" vi-1-live" if live else ""}{h}"{op}>' + V(
        tb + f'<div class="bd">{gh}<div class="vi-1-hint">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
        f'{rl()}<div class="vi-1-list">{rows}</div>{tail}</div>{mn}{ts}') + "</div>")


def hph(f, start=0):
    return f.replace('class="ph ', f'data-hmp="fb" data-start="{start}" data-face="0" class="ph hm vi-1-hph ', 1)


def home_now():
    body = V('<div style="position:absolute;inset:0">' + sw(stage(1, 0, static=True, app=True)) + home_ui(0, app=True) + "</div>", app=True)
    return fig(body, cls="vi-1-h", now=True, label="사무소(정지 그림)",
               sub="앱 HomeBottom 그대로: 무대 위 ≡ · 서재, 아래 이름 · 소개 · 날짜 → 유리 원 ‹ › (흰 .12 면 + .35 선) 사이 흰 알약 「열기」(24dp · 먹 글 15sp 굵게) → 점.")


def home_live():
    trA = '<div style="position:absolute;inset:0">' + sw(stage(1, 0)) + home_ui(0, live=True) + "</div>"
    trB = V(ov_inner())
    body = ('<div class="vi-1-v">'
            f'<div class="lqt tr-hmopen vi-1-lqt" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{trB}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            + new_sheet(hidden=True) + arrange(hidden=True) + "</div>")
    f = fig(body, cls="vi-1-h",
            label="① 사무소 — 기본 (눌러 보기 · 앱 무대 원본)",
            sub="무대 · 넘기기 · 빛 색 · 끝 칸 빛 꺼짐 · 「열기」 녹는 전환(1800ms)은 앱 효과 원본. I가 걷은 것: 「열기」의 흰 면(→ 테만 육각, 글 #F3F1EC 700), ‹ ›의 유리 면(→ 선 원만 — 「+」는 유리 면을 남김, 검토 표). "
                "좌우로 끌거나 ‹ › 로 넘기고, 끝 칸에서 「새 프로젝트」 · 「+」 → ② 시트, 무대를 0.5초 길게 → ③ 사무소 정리, 「열기」 → 개요로 녹아 덮음.")
    f = f.replace("</figcaption>", btns('<button type="button" data-vi1b="back">개요에서 돌아가기(거꾸로)</button>') + "</figcaption>", 1)
    return hph(f)


def home_sheet():
    body = V('<div style="position:absolute;inset:0">' + sw(stage(0, N, static=True)) + home_ui(N) + "</div>" + new_sheet())
    return rpl(fig(body, cls="vi-1-h", label="② 끝 칸 「+」 → 「새 프로젝트」 시트",
                   sub="빛 꺼진 끝 칸에서 「새 프로젝트」(테만 육각). 시트 = 앱 surface #191919, 위 모서리 28dp → 0 + 위 1px outline 선(그림자 대신). 제목 아래 괘선이 가운데에서 양쪽으로(300 표준, 150 늦게). "
                       "입력칸 = 앱 테 칸 그대로(모서리 0), 포커스 = primary 테 2dp + 라벨(이 시트는 앱도 보라가 아님). 「취소」 = 보조(2단 글색 테 600) · 「만들기」 = 주(1단 글색 테 700) — 둘 다 칠하지 않음."))


def home_arrange():
    body = V(arrange(open_row=0))
    return rpl(fig(body, cls="vi-1-h", label="③ 사무소 정리 — ⋮ 메뉴 · 끌기 (눌러 보기)",
                   sub="2단 머리 = 위 줄 「사무소」(상위 화면) / 「사무소 정리」. 앱 부제 「즐겨찾기 4개」는 목록 위 묶음 머리로 옮김(괘선 + ◆ + 큰 가는 숫자 4) — 자리 옮김. "
                       "닫기 = 바늘 ✕, 「완료」 = 테만 육각 32px(앱 40dp). 줄 = 앱 칸 면 · 테 · 14dp를 걷고 괘선 사이 57px(72dp). ⋮ → 메뉴(칸 면 + 1px outline, 그림자 없음). 손잡이를 끌면 줄 위아래 선이 1단 글색으로(그림자 대신)."))


def home_removed():
    body = V(arrange(removed=2, live=False, lift=1))
    return rpl(fig(body, cls="vi-1-h", label="④ 확인 창 자리 — 사무소는 알림 + 되돌리기",
                   sub="사무소에는 확인 창이 없다(앱 그대로 — 빼기는 되돌릴 수 있어 알림, HomeArrange.kt 134–152). 뺀 뒤 묶음 머리 「즐겨찾기 3개」, 둘째 줄은 끄는 중(위아래 선 1단 글색). "
                       "아래 = 괘선 알림: 스낵바 면 · 모서리 · 그림자를 걷고 바탕색 띠 + 위 · 아래 hairline 괘선(가운데 마름모 = 3단 글 meta)이 가운데에서 양쪽으로 300ms, 글 가운데, 「되돌리기」 = 앱 보라 글(오른쪽, 10초).",
                   tag="(새 효과) 괘선 그어짐"))


def home_empty():
    body = V('<div style="position:absolute;inset:0">' + sw(stage(0, N, static=True)) + home_ui(empty_=True) + "</div>")
    return fig(body, cls="vi-1-h", label="⑤ 빈 사무소 — 즐겨찾기가 없을 때",
               sub="앱 그대로: 빛 꺼진 무대 가운데 「+」(유리 면 남김 — 걷으면 모래시계 유리 위에서 안 보임), 명조 「사무소가 비어 있어요」 + 안내 + 「서재로」(테만 육각). ‹ › · 점 줄은 없다. 그림을 더하지 않았다.")


def home_light():
    tb = top("사무소", right=f'<button type="button" class="ib" aria-label="서재">{ic("book", 19, 1.5)}</button>')
    st = '<div class="vi-1-stg">' + sw(stage(1, 1, static=True)) + home_ui(1, icons=False) + "</div>"
    body = V(st + tb + '<div class="vi-1-nvs"><i></i></div>')
    return fig(body, dark=False, cls="vi-1-h", label="⑥ 밝게 — 「무대 안」 배치(설정)",
               sub="기본(전체 화면)은 밝게에서도 먹 무대라 그림이 같다(Home.kt 469 — 배치는 설정). 밝게가 드러나는 곳은 「무대 안」: 위 막대 · 맨 아래 막대만 테마. "
                   "위 막대는 면을 걷어 바탕 #f9f9f9 그대로, 루트 화면이라 한 줄 「사무소」(위에 얹을 앱 글이 없음). 무대 위 글 · 단추는 테마와 무관(StageInk).")


def home_wide():
    sums = ""
    for k in range(N + 1):
        if k < N:
            n, intro, d, _cv, ch, wk, _c = PROJ[k]
            rc = "".join(f'<div class="rc">{ic("vi-1-note", 13, 1.5)}{c}</div>' for c in RECENT_CH[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><b>{n}</b>'
                     f'<span class="i">{intro}</span><small>{d} · 원고 {ch}장 · 위키 {wk}</small>'
                     + f'{rl("", "margin-top:9px")}<div class="sl">{DM}최근에 쓴 곳</div>{rc}' + hx("열기", "st", icon="book", attrs='data-vi1="open"', isz=14) + "</div>")
        else:
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="true"><b>새 프로젝트</b>'
                     '<span class="i">여기서 새 프로젝트를 시작해요</span><small>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</small>'
                     + hx("새 프로젝트", "st", icon="plus", attrs='data-vi1="new"', isz=14) + "</div>")
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i style="background:{PROJ[k][6]}"></i>{PROJ[k][0]}</button>' for k in range(N))
    summ = (f'<div class="vi-1-sum"><span class="vi-1-pib lib">{ic("book", 19, 1.5)}</span>'
            f'<div class="hmsums">{sums}</div>{rl()}<div class="sl">{DM}프로젝트 바로 가기</div><div class="hmjs">{jump}</div></div>')
    area = (f'<div class="vi-1-warea"><button type="button" class="vi-1-rd off" data-hm="prev" aria-label="이전 프로젝트">{ic("vi-1-l", 17, 1.6)}</button>'
            f'{dots()}<button type="button" class="vi-1-rd" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 17, 1.6)}</button></div>')
    body = V(sw(stage(1, 0, wide_=True), style="left:213px") + lib_panel("사무소", perm=True) + summ + area, cls="vi-1-w")
    f = wfig(body, cls="vi-1-h", label="⑦ 펼친 화면(폴드8 안쪽) — 패널 · 무대 · 옆 요약 (눌러 보기)",
             sub="앱 HomeWide 배치 그대로: 왼쪽 앱 패널(반대 색 띠 · 지금 「사무소」 = 띠 위 지금 면 + 보라 3dp 막대 — 앱 그대로) · 가운데 무대 · 오른쪽 요약. "
                 "I: 요약 판(먹 .72 + 선 · 20dp 모서리)을 걷고 무대 위에 글 · 괘선(앱 StageInk.line 흰 .35)만 — 「최근에 쓴 곳」 · 「프로젝트 바로 가기」 앞에 ◆. 「열기」 테만 육각. 줄 35px(44dp)는 앱 그대로.")
    return f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph hm vi-1-hph ', 1)


HOME_JS = r"""<script>
document.addEventListener('DOMContentLoaded',()=>{
  const MAP={'유리등 항로':'은빛 궁전의 밤','소금 공국 연대기':'왕립 감찰원 기록','잿빛 정원의 아이들':'동쪽 회랑의 편지','등대지기 노트':'실버리움 연구 노트'};
  const fix=s=>{let o=s||'';for(const k in MAP)o=o.split(k).join(MAP[k]);return o;};
  const P=__PROJ__, N=P.length;
  // 「열기」 녹는 전환 — 묶음의 data-lq2 「tr:hmopen」은 같은 이름의 다른 보기까지 돌리므로, 내 보기(.vi-1-lqt)에만 진행을 건다
  const fill=(ph,k)=>{ph.querySelectorAll('.vi-1-ovn').forEach(x=>x.textContent=P[k][0]);ph.querySelectorAll('.vi-1-ovi').forEach(x=>x.textContent=P[k][1]);
    ph.querySelectorAll('.trB .vi-1-ocv svg.art').forEach(x=>{const t=document.createElement('template');t.innerHTML=P[k][2];x.replaceWith(t.content.firstElementChild);});};
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const melt=(ph,back)=>{const l=L(),cv=ph.querySelector('.vi-1-lqt canvas.lqo'),v=l&&cv?l.views.find(x=>x.el===cv):null;if(!v)return;
    const at=v.t||0;if(back&&at<.5)return;if(!back&&at>.5)return;v.freeze=null;
    if(VI1.rm()){const h=ph.querySelector('.vi-1-lqt');h.style.transition='opacity 150ms linear';h.style.opacity='0';
      setTimeout(()=>{v.an={m:{t0:-1e9,dur:1,rev:!!back}};v.dirty=true;l.freeze('.vi-1-nil',null);h.style.opacity='1';},150);return;}
    const d=back?1500:1800;v.an={m:{t0:performance.now(),dur:d,rev:!!back}};v.dirty=true;l.freeze('.vi-1-nil',null);
    setTimeout(()=>{v.dirty=true;l.freeze('.vi-1-nil',null);},d+60);};
  document.querySelectorAll('[data-vi1b=back]').forEach(b=>b.addEventListener('click',()=>{const ph=b.closest('figure').querySelector('.ph');if(ph)melt(ph,true);}));
  document.querySelectorAll('.ph.vi-1-hph').forEach(ph=>{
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
      ph.querySelectorAll('.vi-1-ctl .vi-1-open').forEach(b=>b.classList.toggle('vi-1-hide',k>=N));
      ph.querySelectorAll('.vi-1-ctl .vi-1-newb').forEach(b=>b.classList.toggle('vi-1-hide',k<N));
      js.forEach((j,i)=>j.classList.toggle('on',i===k));};
    ph.querySelectorAll('.hmt,.hmsum').forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));
    sync();
    const sh=ph.querySelector('.vi-1-nps'),shd=ph.querySelector('.vi-1-shdim'),ar=ph.querySelector('.vi-1-ar');
    const sheet=on=>{if(!sh)return;if(on){sh.classList.remove('vi-1-hide','vi-1-out');shd.classList.remove('vi-1-hide');VI1.replay(sh);VI1.replay(shd);}
      else{sh.classList.remove('vi-1-in');sh.classList.add('vi-1-out');shd.classList.add('vi-1-hide');setTimeout(()=>{sh.classList.add('vi-1-hide');sh.classList.remove('vi-1-out');},VI1.rm()?150:300);}};
    const openAr=()=>{if(!ar)return;ar.classList.remove('vi-1-hide');VI1.replay(ar);ar.querySelectorAll('.vi-1-gh').forEach(g=>VI1.replay(g));};
    ph.addEventListener('click',e=>{const b=e.target.closest('[data-vi1]');if(!b)return;const a=b.dataset.vi1;
      if(a==='new')sheet(true);
      else if(a==='cancel')sheet(false);
      else if(a==='done'&&ar&&ph.querySelector('.lqt'))ar.classList.add('vi-1-hide');
      else if(a==='open'){const k=cur();if(k>=N)return;fill(ph,k);melt(ph,false);}});
    if(sw)ph.addEventListener('keydown',e=>{if(e.key!=='Enter'||e.target!==sw)return;e.preventDefault();e.stopPropagation();const k=cur();
      if(k>=N){sheet(true);return;}fill(ph,k);melt(ph,false);},true);
    if(sw&&ar){let lp=null,x0=0,y0=0;
      sw.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;x0=e.clientX;y0=e.clientY;clearTimeout(lp);lp=setTimeout(()=>{lp=null;openAr();},500);});
      sw.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-x0,e.clientY-y0)>8){clearTimeout(lp);lp=null;}});
      ['pointerup','pointercancel'].forEach(t=>sw.addEventListener(t,()=>{clearTimeout(lp);lp=null;}));}
  });
  // 사무소 정리 — ⋮ 메뉴 · 옮기기 · 빼기 + 되돌리기 · 끌기
  const MI=__MI__;
  document.querySelectorAll('.vi-1-ar.vi-1-live').forEach(ar=>{
    const list=ar.querySelector('.vi-1-list'),mn=ar.querySelector('.vi-1-amn'),ts=ar.querySelector('.vi-1-ats'),cnts=ar.querySelectorAll('[data-cnt=fav]');
    let open=null,undo=null,tt=null;
    const rows=()=>[...list.querySelectorAll('.vi-1-arow')];
    const li=(a,t,i,off)=>`<div class="vi-1-mi${off?' off':''}" role="menuitem" data-act="${a}"><span class="ico">${MI[i]}</span><span>${t}</span></div>`;
    const close=()=>{mn.classList.remove('on');open=null;};
    const show=r=>{const rs=rows(),i=rs.indexOf(r);open=r;
      mn.innerHTML=li('up','앞으로 옮기기','up',i===0)+li('dn','뒤로 옮기기','dn',i===rs.length-1)+li('lib','서재에서 보기','book')+'<i class="vi-1-rl" aria-hidden="true"></i>'+li('rm','즐겨찾기에서 빼기','star');
      mn.classList.add('on');VI1.replay(mn);
      const k=ar.getBoundingClientRect().width/ar.offsetWidth,rr=r.getBoundingClientRect(),a=ar.getBoundingClientRect();
      let top=(rr.bottom-a.top)/k-8;const h=mn.offsetHeight;if(top+h>ar.offsetHeight-8)top=(rr.top-a.top)/k-h+8;mn.style.top=top+'px';mn.style.right='16px';mn.style.transformOrigin='top right';};
    const count=()=>cnts.forEach(c=>c.textContent=rows().length);
    const say=()=>{ts.classList.add('on');VI1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},10000);};
    ar.addEventListener('click',e=>{
      const m=e.target.closest('[data-amo]'),a=e.target.closest('[data-act]'),u=e.target.closest('.vi-1-ats .sa');
      if(a&&open){const r=open,v=a.dataset.act;close();
        if(v==='up'&&r.previousElementSibling)list.insertBefore(r,r.previousElementSibling);
        if(v==='dn'&&r.nextElementSibling)list.insertBefore(r.nextElementSibling,r);
        if(v==='rm'){undo={r,next:r.nextElementSibling};r.remove();count();say();}
        return;}
      if(m){show(m.closest('.vi-1-arow'));return;}
      if(mn.classList.contains('on')){close();return;}
      if(u&&undo){list.insertBefore(undo.r,undo.next);undo=null;count();ts.classList.remove('on');}
    });
    if(ar.dataset.open!=null)requestAnimationFrame(()=>show(rows()[+ar.dataset.open]));
    list.addEventListener('pointerdown',e=>{const g=e.target.closest('.vi-1-gr');if(!g)return;const rw=g.closest('.vi-1-arow');e.preventDefault();close();
      const k=ar.getBoundingClientRect().width/ar.offsetWidth;let y0=e.clientY;rw.classList.add('lift');try{g.setPointerCapture(e.pointerId);}catch(_){}
      const mv=ev=>{let dy=(ev.clientY-y0)/k;const h=rw.offsetHeight;
        if(dy>h/2&&rw.nextElementSibling){list.insertBefore(rw.nextElementSibling,rw);y0+=h*k;dy-=h;}
        else if(dy<-h/2&&rw.previousElementSibling){list.insertBefore(rw,rw.previousElementSibling);y0-=h*k;dy+=h;}
        rw.style.transform=`translateY(${dy}px)`;};
      const up=()=>{rw.classList.remove('lift');rw.style.transform='';g.removeEventListener('pointermove',mv);g.removeEventListener('pointerup',up);g.removeEventListener('pointercancel',up);};
      g.addEventListener('pointermove',mv);g.addEventListener('pointerup',up);g.addEventListener('pointercancel',up);});
  });
});
</script>"""
HOME_JS = (HOME_JS.replace("__PROJ__", json.dumps([[p[0], p[1], art(p[3], 88, 50)] for p in PROJ], ensure_ascii=False))
           .replace("__MI__", json.dumps({"up": ic("vi-1-up", 17, 1.5), "dn": ic("vi-1-dn", 17, 1.5), "book": ic("book", 17, 1.5),
                                          "star": ic("vi-1-staro", 17, 1.5)}, ensure_ascii=False)))

HOME_REF = [
    ("무대 · 넘기기 · 「열기」 전환", "앱 효과 원본 그대로", "—", "유리 모래시계 · 빛 색 · 끝 칸 빛 꺼짐 · 넘기기 320ms · 녹는 전환 1800ms(Home.kt · core/effects)"),
    ("무대 아래 글", "앱 그대로(판 · 그림자 없음 — 이미 글자만)", "—", "이름 24sp 명조 · 소개 14sp · 날짜 12sp(Home.kt 662–677)"),
    ("「열기」 · 「새 프로젝트」 · 「서재로」", "흰 면을 걷은 테만 육각 — 테 · 글 #F3F1EC, 글 12px(15sp) 700, 높이 38px(48dp)", "육각 알약: 뽑기 · 관찰 · 의뢰 · 확인 창 · 가상 실험 — 5", "자리 · 아이콘 · 글 · 높이(StageButton, Home.kt 728–746)"),
    ("‹ › · 「+」", "‹ › = 유리 면(흰 .12)을 걷고 선 원(흰 .35)만 · 「+」 = 앱 유리 면 그대로(걷으면 안 보여 되살림)", "—", "48dp · 64dp · 아이콘 · 꺼짐 .35(RoundIcon 714–726 · PlusOnStage 593–608)"),
    ("새 프로젝트 시트", "모서리 0 + 위 1px 선 · 제목 아래 괘선 · 입력칸 = 앱 테 칸(모서리 0) · 단추 둘 다 테만 육각", "육각 알약 — 5 · 괘선 — 4", "제목 · 칸 둘 · 포커스 primary · 취소 | 만들기 · 간격 16 / 10dp(Library.kt 485–528)"),
    ("사무소 정리 위 막대", "2단 머리 「사무소 / 사무소 정리」 · 닫기 바늘 ✕ · 「완료」 테만 육각", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5 · 바늘 ✕ — 3+", "닫기 · 「완료」 자리(HomeArrange.kt 155–160)"),
    ("「즐겨찾기 N개」", "부제 → 목록 위 묶음 머리(괘선 + ◆ + 큰 가는 숫자) — 자리 옮김", "큰 숫자 — 7 · ◆ — 4", "글 「즐겨찾기 N개」(HomeArrange.kt 157)"),
    ("정리 줄 · 끌기", "칸 면 · 테 · 14dp를 걷고 괘선 사이 줄, 끄는 줄 = 위아래 선 1단 글색(그림자 대신)", "괘선 — 4", "72dp · 손잡이 · 표지 액자 · ⋮ · 메뉴 넷 · 꺼짐 조건(ArrangeRow 292–350)"),
    ("알림", "괘선 알림 · 「되돌리기」 앱 보라 글", "괘선 알림: 토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "글 · 길게(10초) · 동작 자리(HomeArrange.kt 134–152 · Common.kt 57–67)"),
    ("펼친 화면 요약", "판 면을 걷고 무대 위 글 + 괘선 + ◆ 둘", "◆ — 4", "구성 · 글 · 바로 가기 · 패널(Home.kt 764– HomeWide · ProjectPanel.kt 211–330)"),
]
HOME_SPEC = [
    ("육각(무대)", "높이 38px(48dp) · 양 끝 12px(선 1px #F3F1EC · 안쪽 마름모 4px) · 가운데 위아래 1px · 좌우 8 + 12px · 아이콘 14px · 글 12px(15sp) 700 · 면 없음", "눌림 = 글색 12% 면 · 포커스 = 선 2px", "눌림 150 표준"),
    ("‹ › · 「+」", "38px 원 · 1px 흰 .35 · 면 없음 · 아이콘 17px / 「+」 50px · 흰 .12 면 + .35 선(앱) · 22px", "눌림 = 흰 .12 · 꺼짐 = 아이콘 .35", "—"),
    ("시트", "surface #191919 / #fcfcfc · 모서리 0 · 위 1px outline · 끌개 25×3 · 좌우 16px(20dp) · 제목 16px(20sp) 명조 700 가운데 · 제목 아래 괘선 1px hairline(위 9 · 아래 13px)", "—", "오름 450 강조 감속 · 내림 300 강조 가속(근사 — 앱 M3 기본) · 괘선 300 표준 150 늦게"),
    ("입력칸", "44px(56dp) · 면 없음 · 테 1px outline · 라벨 9.5px 테 위(시트 면으로 끊음) · 글 12px · 모서리 0(앱 4dp)", "포커스 = 테 1.6px(2dp) primary(새 프로젝트) · 라벨 같은 색", "—"),
    ("2단 머리", "막대 50px(64dp) · 면 없음(바탕) · 위 줄 9px 명조 400 자간 .08em 2단 글색 · 아래 줄 16px(20sp) 명조 700", "—", "—"),
    ("묶음 머리", "괘선 1px hairline → 38px 줄: ◆ 5px(3단 글색) + 글 11px(14sp) 600 2단 글색 #b4b4b4 / #646464(앱 SectionLabel) + 큰 숫자 17px 명조 400(1단 글색)", "—", "괘선 300 표준(화면 들어올 때)"),
    ("정리 줄", "57px(72dp) · 아래 1px hairline · 손잡이 35px · 표지 32×43 · ⋮ 38×46", "끄는 중 = 위아래 1px 1단 글색 · 메뉴 꺼짐 .38", "선 150 표준"),
    ("메뉴", "칸 면 · 1px outline 테(그림자 대신) · 모서리 0 · 줄 38px(48dp) · 구분 괘선", "꺼짐 .38 · 눌림 state", "0.8 → 1배 + 투명도 150 강조 감속(근사)"),
    ("괘선 알림", "좌우 10px · ≥ 42px · 면 = 바탕색 · 위아래 1px hairline #3a3a3a / #d9d9d9(끝 흐림 없음) + 가운데 마름모 5px meta #ADB0B7 / #6F727A · 글 11px 가운데 · 동작 38px 보라 600", "—", "투명도 150 + 괘선 300 표준(가운데 → 양쪽, 새 효과) · 10초"),
    ("덮개", "검정 .32(흐림 기기는 뒤 흐림 16dp — 시안은 흐림 없이)", "—", "열기 200 · 닫기 150(Backdrop.kt)"),
]
HOME_REVIEW = [
    ("난잡함", "한 화면 괘선 수(브라우저에서 잰 값 · 같은 높이는 하나로)", "앱 지금 0 · ① 0(열면 개요 8) · ② 시트 6 · ③ 정리 + 메뉴 7 · ④ 알림 9 · ⑤ 0 · ⑥ 0 · ⑦ 2(미리보기 · 전체 빌드 같은 값)", "무대 위에는 괘선을 긋지 않음. ② 6 중 4 = 앱 입력칸 테(OutlinedTextField 그대로). ④ 9 = 줄 사이 4 + 머리 · 묶음 · 알림 위아래"),
    ("난잡함", "면을 걷은 것", "「열기」 흰 알약 · ‹ › 유리 원 · 정리 줄 칸 면(surfaceContainer) · 시트 · 메뉴 모서리", "「+」만 예외 — 유리 면을 걷으면 모래시계 유리 위에서 안 보여 앱 면(흰 .12) 유지. 남긴 뒤에도 목 부분에서 희미함(앱도 같음)"),
    ("사용성", "단추가 누를 수 있게 보이나", "「열기」 = 육각 테 + 글 700 · 네 빛 색 + 빈 칸 화면에서 눈으로 확인", "테 #F3F1EC는 바닥 #0A0A0C에서 17.5 : 1. 빛줄기 바로 위는 측정 못 함(캔버스)"),
    ("사용성", "테만 있는 주 단추가 눈에 띄나", "시트: 「만들기」 1단 글색 테 · 700(16.3 : 1 / 밝게 15.5 : 1) / 「취소」 2단 글색 테 · 600(9.1 : 1 / 밝게 5.6 : 1)", "육각은 두 단(조정자 결정 — outline 500 단계는 3 : 1 미달로 없앰). 칠한 면 없이 밝기 · 굵기로 갈림 — 두 단 차이는 전보다 좁음. 칠한 단추보다는 약함 — 정해 주실 것"),
    ("사용성", "누르는 자리 최소(누를 수 있는 것 전부)", "48dp — 「완료」 41dp(앱 상단 Button 40dp) · ⑦ 옆 요약 줄 44dp(앱 그대로)만 밑돎", "글 9sp 미만 0개"),
    ("난잡함", "괘선 자체의 대비", "hairline #3a3a3a / #111111 = 1.7 : 1 · #d9d9d9 / #f9f9f9 = 1.3 : 1(앱 값)", "면을 걷은 줄을 묶는 것은 이 흐린 선뿐 — 줄 묶음은 간격 · 글 굵기가 더 많이 맡음"),
    ("정합", "콘솔 오류 · 중복 id · 눌러 보기", "0 · 0 · 단추 171개 모두 눌러 오류 없음", "빛 색 = 앱 home.js 프로젝트 색 그대로, 남색 · 금 테 새로 0"),
]

# ═══════════════════════════ 서재 ═══════════════════════════
CSS += r"""
/* ═════ 서재 — 앱 배치 그대로(≡ · 글자표 · 파일 열기 → 큰 「서재」 → 이어 쓰기 → 구역 머리 → 책장) ═════ */
.vi-1-lrow{position:absolute;left:3px;right:3px;top:28px;height:38px;display:flex;align-items:center;z-index:2}
.vi-1-lrow .ib{width:38px;height:38px;display:grid;place-items:center;color:var(--i-t1);flex:none;border-radius:50%}
.vi-1-wm{flex:1;padding-left:3px;font:400 10px/1 var(--fd);letter-spacing:.24em;color:var(--i-mk)}
.vi-1-app .vi-1-wm{font:600 9px/1 var(--fsr);letter-spacing:2.4px}
.vi-1-lsc{position:absolute;left:0;right:0;top:70px;bottom:0;overflow:hidden}
.vi-1-ltt{padding:0 16px 10px}
.vi-1-ltt b{display:block;font:700 24px/28px var(--fsr);color:var(--i-t1)}
.vi-1-ltt i{display:flex;align-items:baseline;font-style:normal;font-size:9.5px;color:var(--i-t3);margin-top:3px;gap:2px}
.vi-1-app .vi-1-ltt i{margin-top:1px}
/* 이어 쓰기 — 카드 면 · 테 · 그림자 · 16dp를 걷고 괘선 위 줄로(누르는 자리 = 줄 전체 그대로) */
.vi-1-hero{margin:0 13px 6px;padding:11px 0 12px;cursor:pointer;display:flex;flex-direction:column;gap:9px;box-sizing:border-box;position:relative}
.vi-1-hero:active{background:var(--i-state)}
.vi-1-app .vi-1-hero{padding:13px;background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-hl),0 1px 2px rgba(0,0,0,.3);border-radius:13px;margin-bottom:11px}
.ph.lt .vi-1-app .vi-1-hero{box-shadow:inset 0 0 0 1px var(--i-hl),0 1px 2px rgba(0,0,0,.1)}
.vi-1-hr1{display:flex;gap:13px}
.vi-1-hinf{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px;padding-top:2px}
.vi-1-hl{font:700 9.5px/1.3 var(--fs);color:var(--i-sub);letter-spacing:.04em}
.vi-1-ht{font:700 16px/20px var(--fsr);color:var(--i-t1);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vi-1-hc{display:flex;align-items:center;gap:5px;font:600 11px/1.4 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-hm{font-size:9.5px;color:var(--i-t3);line-height:1.35}
.vi-1-q{padding:2px 0 2px 9px;box-shadow:inset 2px 0 0 var(--i-ml);font:400 11px/18px var(--fsr);color:var(--i-t2);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.vi-1-q b{font:700 9.5px var(--fs);color:var(--i-t2);margin-right:5px}
.vi-1-lgh{padding:0 6px 0 13px}
.vi-1-lgh .vi-1-gh .vi-1-ghr{padding-right:0}
.vi-1-shelf{display:flex;gap:11px;padding:3px 13px 0;align-items:flex-start;overflow-x:auto;scrollbar-width:none}
.vi-1-shelf::-webkit-scrollbar{display:none}
.vi-1-bk{flex:none;cursor:pointer;display:flex;flex-direction:column;gap:5px;touch-action:pan-x}
.vi-1-bk .vi-1-cv{box-sizing:border-box}
.vi-1-cp{display:flex;align-items:flex-start;gap:3px}
.vi-1-cp .tl{flex:1;min-width:0;font:700 10.5px/14px var(--fs);color:var(--i-t1);padding-top:4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vi-1-bst{color:var(--i-mk);padding-top:5px;flex:none;line-height:0}
.vi-1-cp .vi-1-orb{margin-top:6px}
.vi-1-cp .mo{width:22px;height:22px;display:grid;place-items:center;color:var(--i-t2);flex:none;border-radius:50%;margin-right:-4px}
.vi-1-dt{font-style:normal;font-size:9.5px;color:var(--i-t3);line-height:1.3}
.vi-1-lempty{width:100%;padding:6px 0}
.vi-1-first{position:absolute;left:0;right:0;top:70px;bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:20px}
/* 펼친 화면(서재): 왼쪽 기둥 + 오른쪽 격자 */
.vi-1-pil{position:absolute;left:22px;top:12px;bottom:18px;width:205px;display:flex;flex-direction:column;gap:6px}
.vi-1-pil .vi-1-lrow{position:static;height:38px;margin-left:-8px}
.vi-1-pil .vi-1-ltt{padding:0 0 4px}
.vi-1-pil .vi-1-hero{margin:0;flex:1;padding:12px 0;justify-content:space-between}
.vi-1-pil .vi-1-hero .vi-1-cv{align-self:center}
.vi-1-pil .vi-1-q{-webkit-line-clamp:4}
.vi-1-rc2{position:absolute;left:249px;right:0;top:0;bottom:0}
.vi-1-rc2 .tools{display:flex;justify-content:flex-end;padding:5px 3px 0}
.vi-1-rc2 .vi-1-lgh{padding:0 10px 0 0}
.vi-1-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px 16px;padding:8px 22px 0 0}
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
    return f'<span class="vi-1-cv" style="width:{w}px;height:{h}px">{art(kind, w - 6, h - 6)}</span>'


def book(b, w=BW, writing=False):
    h = round(w * 4 / 3)
    star = f'<span class="vi-1-bst">{ic("vi-1-starf", 10, 1.2)}</span>' if b["fav"] else ""
    orb = '<span class="vi-1-orb"></span>' if writing else ""
    return (f'<div class="vi-1-bk" data-id="{b["id"]}" style="width:{w}px">{cover(b["k"], w, h)}'
            f'<div class="vi-1-cp">{star}<span class="tl">{b["t"]}</span>{orb}<span class="mo" data-mo aria-label="메뉴">{ic("more", 14, 1.6)}</span></div>'
            f'<i class="vi-1-dt">{b["d"]}</i></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def lib_row(lead=True, fopen=True):
    ld = f'<button type="button" class="ib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>' if lead else ""
    return (f'<div class="vi-1-lrow">{ld}<span class="vi-1-wm">CIVILIGHT</span>'
            + (f'<button type="button" class="ib" aria-label="파일 열기">{ic("vi-1-fopen", 19, 1.5)}</button>' if fopen else "") + '</div>')


def lib_title(a=5, r=1):
    return f'<div class="vi-1-ltt"><b>서재</b><i data-cnt="meta">진행 중 {num(a)} · 보관 {num(r)}</i></div>'


def lib_hero(pillar=False, app=False):
    cw = 92 if pillar else 76
    q = ('<div class="vi-1-q"><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div>')
    inf = ('<span class="vi-1-hl">이어 쓰기</span><span class="vi-1-ht">은빛 궁전의 밤</span>'
           '<span class="vi-1-hc"><span class="vi-1-orb"></span>2장 · 연회 다음 날</span>'
           '<span class="vi-1-hm">오늘 9:41 · 원고 3장 · 위키 12</span>')
    btn = ab("이어 쓰기", "fill", icon="vi-1-note", cls="wd") if app else hx("이어 쓰기", "", icon="vi-1-note", cls="wd")
    top_rule = "" if app else rl("dr")
    if pillar:
        return (f'{top_rule}<div class="vi-1-hero" data-hero><div style="display:flex;flex-direction:column;gap:8px"><span class="vi-1-hl">이어 쓰기</span>'
                f'{cover("palace", cw, round(cw * 4 / 3))}<span class="vi-1-ht">은빛 궁전의 밤</span>'
                '<span class="vi-1-hc"><span class="vi-1-orb"></span>2장 · 연회 다음 날</span><span class="vi-1-hm">오늘 9:41 · 원고 3장 · 위키 12</span></div>'
                f'<div style="display:flex;flex-direction:column;gap:9px">{q}{btn}</div></div>')
    return (f'<div style="padding:0 13px">{top_rule}</div><div class="vi-1-hero" data-hero><div class="vi-1-hr1">{cover("palace", cw, round(cw * 4 / 3))}'
            f'<div class="vi-1-hinf">{inf}</div></div>{q}{btn}</div>')


def lib_head(tab=0, active=5, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return (f'<div class="vi-1-lgh"><div class="vi-1-gh">{rl("dr")}<div class="vi-1-ghr"><h3>{DM}<span data-gh>{t}</span></h3>'
            f'<span class="ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div></div></div>')


def library_body(tab=0, extra="", app=False):
    fab_ = (f'<span class="vi-1-fab">{ab("새 프로젝트", "ink", icon="plus", isz=17)}</span>' if app
            else f'<span class="vi-1-fab">{hx("새 프로젝트", "", icon="plus", cls="vi-1-fb bg", isz=17)}</span>')
    return V(lib_row() + '<div class="vi-1-lsc">' + lib_title() + lib_hero(app=app) + lib_head(tab)
             + f'<div class="vi-1-shelf">{shelf_books(tab)}</div></div>' + fab_ + extra, cls="vi-1-in", app=app)


def lib_menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(mi("즐겨찾기 해제" if fav else "즐겨찾기에 추가", "vi-1-starf" if fav else "vi-1-staro", icls="mk", attrs='data-act="fav"'))
    rows.append(mi("이름 · 소개 수정", "vi-1-edit", attrs='data-act="ren"'))
    rows.append(mi("파일로 내보내기", "vi-1-export", attrs='data-act="exp"'))
    if not archived:
        rows.append(mi("보관", "vi-1-arch", attrs='data-act="arc"'))
    else:
        rows.append(mi("되돌리기", "vi-1-unarch", attrs='data-act="res"'))
        rows.append(mi("삭제", "vi-1-del", cls="er", attrs='data-act="del"'))
    return "".join(rows)


def lib_now():
    return fig(library_body(app=True), cls="vi-1-l", now=True, label="서재",
               sub="앱 그대로: 위 줄 ≡ · 금 글자표 「CIVILIGHT」 · 파일 열기 → 큰 명조 「서재」(30sp) + 「진행 중 5 · 보관 1」(12sp) → 이어 쓰기 카드(surface · 16dp · hairline 테 · 그림자 1dp) → 「진행 중 / 보관 1 ›」 → 책장 · 떠 있는 먹 채움 「새 프로젝트」(18dp).")


def lib_live():
    extra = menu("", cls="vi-1-lmn") + snack("「회색 탑의 겨울」을 보관했어요", "되돌리기", cls="vi-1-lts", style="bottom:74px")
    return fig(library_body(0, extra), cls="vi-1-live vi-1-l",
               label="① 서재 — 기본 (눌러 보기)",
               sub="걷은 것: 이어 쓰기 카드의 면 · 테 · 그림자 · 모서리(→ 위 괘선 하나, 누르는 자리는 줄 전체 그대로), 채움 단추 둘(→ 테만 육각, 1단 글색 테 + 글 700), 떠 있는 단추 그림자(→ 속은 바탕색, 아래 책이 비치지 않게). "
                   "더한 것: 「진행 중 5 · 보관 1」의 수를 큰 가는 숫자로, 구역 머리 앞 ◆ + 괘선. 글자표는 실버니아(라틴 표지). "
                   "⋮ 또는 표지 길게 → 메뉴, 「보관」 → 책이 빠지고 괘선 알림 + 보라 「되돌리기」, 「보관 1 ›」 → 보관 책장.")


def lib_sheet():
    return rpl(fig(library_body(0, new_sheet(typed="은빛")), cls="vi-1-l",
                   label="② 「새 프로젝트」 시트 — 입력 중",
                   sub="떠 있는 「새 프로젝트」 → 앱 NewProjectSheet(사무소 끝 칸과 같은 시트). 제목 칸 「은빛」 입력 중 = primary 테 2dp · 라벨 · 커서, 둘째 칸은 비어 안내 글만 칸 가운데. "
                       "「만들기」는 늘 켜짐(앱 그대로). 시트 위 1px outline 선 · 제목 아래 괘선이 그어짐."))


def lib_menu():
    mn = menu(lib_menu_rows(archived=True), cls="vi-1-in", style="left:40px;top:330px;transform-origin:bottom left")
    return rpl(fig(library_body(1, mn), cls="vi-1-l",
                   label="③ 「보관 1 ›」 → 보관 책장 · ⋮ 메뉴",
                   sub="구역 머리가 「◆ 보관」 + 「진행 중 5 ›」로. 메뉴 = 앱 CvDropdownMenu 순서 · 글 그대로(이름 · 소개 수정 · 파일로 내보내기 · 되돌리기 · 삭제 = error 글), "
                       "면 = 칸 면, 그림자 대신 1px outline 테 · 모서리 0 · 줄 38px(48dp). 보관한 책엔 즐겨찾기 줄이 없다(앱 그대로)."))


def lib_delete():
    d = dialog("「유리 정원 초고」를 삭제할까요?",
               "프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.", "영구 삭제")
    return rpl(fig(library_body(1, dim("vi-1-in") + d), cls="vi-1-l",
                   label="④ 영구 삭제 확인 창",
                   sub="보관 책장 ⋮ › 삭제(Library.kt 396–410). 창 = 칸 면 #222(앱) · 모서리 28dp → 0 · 그림자 없음, 제목 명조 + 아래 괘선. 앱은 두 단추 모두 글 단추라 「취소」는 그대로 글 단추, "
                       "「영구 삭제」만 테만 육각(error 테 · error 글 600) — 칠하지 않아 위험 단추가 가장 무거워지지 않는다. 자리는 앱 그대로(오른쪽 끝)."))


def lib_empty():
    acts = hx("새 프로젝트", "", cls="wd") + hx("예시 세계 만들기", "pp", cls="wd")
    body = V(lib_row() + '<div class="vi-1-first">' + empty(
        "첫 세계를 만들어 보세요",
        "프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>"
        "처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.", acts) + "</div>")
    return fig(body, cls="vi-1-l", label="⑤ 빈 서재 — 첫 실행",
               sub="앱 FirstRun = EmptyState 그대로(명조 제목 + 안내 + 단추 둘, 그림 없음 · 떠 있는 단추 없음). 「새 프로젝트」(앱 채움) = 1단 글색 테 700, 「예시 세계 만들기」(앱 테 단추) = 보조(2단 글색 테 600). 그림 · 아이콘을 더하지 않았다.")


def lib_light():
    ts = snack("「회색 탑의 겨울」을 보관했어요", "되돌리기", cls="vi-1-in", style="bottom:74px")
    return rpl(fig(library_body(0, ts), dark=False, cls="vi-1-l",
                   label="⑥ 밝게 — 보관한 뒤 괘선 알림",
                   sub="밝게: 바탕 #f9f9f9 · 글 #202020 / #646464 / meta #6F727A · 괘선 hairline #d9d9d9 · 주 육각 테 #202020(16 : 1) · 알림 괘선도 hairline #d9d9d9(마름모 meta #6F727A). "
                       "떠 있는 「새 프로젝트」 속은 바탕색 #f9f9f9. 알림 띠 면도 바탕색이라 위 · 아래 괘선만으로 책장과 갈린다(검토 표). "
                       "서재 패널(≡)은 앱 반대 색 띠 그대로라 I가 바꾸는 것이 없어 ⑦ 사무소 펼친 화면의 패널로 대신한다."))


def lib_wide():
    order = [b for b in BOOKS if not b["arch"]]
    grid = "".join(book(b, 104, writing=(b["id"] == RECENT)).replace('style="width:104px"', 'style="width:auto"', 1) for b in order)
    pil = '<div class="vi-1-pil">' + lib_row(fopen=False) + lib_title() + lib_hero(pillar=True) + "</div>"
    rc = ('<div class="vi-1-rc2"><div class="tools"><button type="button" class="ib" style="width:38px;height:38px;display:grid;place-items:center" aria-label="파일 열기">'
          + ic("vi-1-fopen", 19, 1.5) + '</button></div>' + lib_head(0) + f'<div class="vi-1-grid">{grid}</div></div>'
          + f'<span class="vi-1-fab" style="right:16px;bottom:16px">{hx("새 프로젝트", "", icon="plus", cls="vi-1-fb bg", isz=17)}</span>')
    body = V(pil + rc, cls="vi-1-in")
    return wfig(body, cls="vi-1-l", label="⑦ 펼친 화면(폴드8 안쪽) — 왼쪽 기둥 · 오른쪽 격자",
                sub="앱 배치 그대로: 왼쪽 기둥(260dp — ≡ · 글자표 · 큰 「서재」 · 이어 쓰기가 남은 높이를 다 씀) + 오른쪽(파일 열기 · 구역 머리 · 112dp 격자). "
                    "기둥의 이어 쓰기 카드 면을 걷어 괘선 아래 글 · 표지 · 단추만. 쓰는 중 구슬은 격자의 그 책에.")


LIB_ART = {b["k"]: art(b["k"], BW - 6, round(BW * 4 / 3) - 6) for b in BOOKS}
LIB_IC = {k: ic(k, 17, 1.5) for k in ("vi-1-staro", "vi-1-starf", "vi-1-edit", "vi-1-export", "vi-1-arch", "vi-1-unarch", "vi-1-del")}
LIB_IC["more"] = ic("more", 14, 1.6)
LIB_IC["chev"] = ic("chevr", 13, 1.6)
LIB_IC["sm"] = ic("vi-1-starf", 10, 1.2)
LIB_EMPTY = [empty("진행 중인 프로젝트가 없어요", "오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요."),
             empty("보관한 프로젝트가 없어요", "다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요. 삭제하지 않고 치워 두는 곳이에요.")]

LIB_JS = ("<script>(()=>{\nconst ART=" + json.dumps(LIB_ART, ensure_ascii=False) + ",IC=" + json.dumps(LIB_IC, ensure_ascii=False)
          + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",EMP=" + json.dumps(LIB_EMPTY, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
const N=n=>`<span class="vi-1-n">${n}</span>`;
const go=()=>document.querySelectorAll('.pf.vi-1-l.vi-1-live .ph').forEach(ph=>{
  const S=ph.querySelector('.vi-1-v'), sh=ph.querySelector('.vi-1-shelf'), gh=ph.querySelector('[data-gh]'), ac=ph.querySelector('[data-tab]'),
        mn=ph.querySelector('.vi-1-lmn'), ts=ph.querySelector('.vi-1-lts'), hero=ph.querySelector('[data-hero]'), meta=ph.querySelector('[data-cnt=meta]');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null;
  const li=(act,label,icon,cls='',icls='')=>`<div class="vi-1-mi ${cls}" role="menuitem" data-act="${act}"><span class="ico ${icls}">${IC[icon]}</span><span>${label}</span></div>`;
  const bk=b=>`<div class="vi-1-bk" data-id="${b.id}" style="width:82px"><span class="vi-1-cv" style="width:82px;height:109px">${ART[b.k]}</span><div class="vi-1-cp">${b.fav?`<span class="vi-1-bst">${IC.sm}</span>`:''}<span class="tl">${b.t}</span><span class="mo" data-mo aria-label="메뉴">${IC.more}</span></div><i class="vi-1-dt">${b.d}</i></div>`;
  const render=()=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    meta.innerHTML=`진행 중 ${N(act.length)} · 보관 ${N(arc.length)}`;
    gh.textContent=tab?'보관':'진행 중';
    ac.innerHTML=(tab?`진행 중 ${act.length}`:`보관 ${arc.length}`)+IC.chev;
    sh.innerHTML=list.length?list.map(bk).join(''):`<div class="vi-1-lempty">${EMP[tab]}</div>`;
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.sa');p.style.display=act?'':'none';ts.classList.toggle('na',!act);ts.classList.add('on');VI1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},act?10000:4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'vi-1-starf':'vi-1-staro','','mk'))+li('ren','이름 · 소개 수정','vi-1-edit')+li('exp','파일로 내보내기','vi-1-export')
      +(b.arch?li('res','되돌리기','vi-1-unarch')+li('del','삭제','vi-1-del','er'):li('arc','보관','vi-1-arch'));
    mn.classList.add('on'); VI1.replay(mn);
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k-28, left=(r.left-s.left)/k;
    if(top+h>600) top=(r.top-s.top)/k-h+4;
    mn.style.top=Math.max(70,top)+'px'; mn.style.left=Math.max(8,Math.min(left,300-158))+'px'; mn.style.transformOrigin='top left';
  };
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.vi-1-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.vi-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.vi-1-lts .sa');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.vi-1-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){tab=1-tab;render();ph.querySelectorAll('.vi-1-lgh .vi-1-rl').forEach(x=>VI1.replay(x));return;}
  });
  render();
});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>""")

LIB_REF = [
    ("위 줄 · 큰 제목", "앱 그대로 두 단(글자표 위 · 큰 「서재」 아래). 글자표만 실버니아(라틴 표지)", "2단 머리 — 5(앱이 이미 같은 문법)", "≡ · 금 글자표 11sp 자간 3sp · 파일 열기 · 30sp 제목(LibraryShelf.kt 85–113)"),
    ("「진행 중 5 · 보관 1」", "수만 큰 숫자(17px 명조 400 · 1단 글색), 글은 meta 그대로", "큰 숫자: 메뉴 평판 · 조사 3/3 · 일정 · 캐릭터 1/20 … — 7", "글 · 자리(LibraryTitle 112)"),
    ("이어 쓰기", "카드 면 · 테 · 그림자 · 16dp를 걷고 위 괘선 하나. 단추 = 테만 육각(주)", "괘선 — 4 · 육각 — 5", "표지 액자 · 라벨 라일락 · 구슬 · 인용 2dp 금 선 · 누르는 자리 = 줄 전체(ContinueHero 257–330)"),
    ("구역 머리", "괘선 + ◆ + 「진행 중」", "◆: 조사 목록 · 일정 · 확률 창 · 의뢰 — 4", "제목 15sp 굵게 · 「보관 1 ›」 48dp(ShelfSectionHead 121–140)"),
    ("떠 있는 「새 프로젝트」", "테만 육각(주) — 속은 바탕색(아래 책이 비치지 않게), 그림자 없음", "육각 알약 — 5", "자리(오른쪽 아래) · 56dp · 아이콘 + 글(InkFab 416–428)"),
    ("책장 · 메뉴", "표지 그림자만 걷음 · 메뉴 = 칸 면 + 1px outline 테 · 모서리 0", "—", "104dp 칸 · 금 별 · ⋮ 28dp · 메뉴 순서 · 글(ShelfItem 194– · Library.kt 446–478)"),
    ("시트 · 확인 창", "모서리 0 · 그림자 대신 선 · 제목 아래 괘선 · 단추 테만 육각(취소 = 글 단추 그대로)", "육각 — 5 · 괘선 — 4", "글 · 단추 자리 · 위험 = error(Library.kt 396–410 · 485–528 · Common.kt 71–98)"),
    ("알림", "괘선 알림(면 = 바탕색) · 「되돌리기」 앱 보라 글", "괘선 알림 — 4", "글 · 길게 · 떠 있는 단추 위 자리(Library.kt 189–200)"),
    ("빈 서재", "단추 둘 테만 육각(주 / 보조)", "—", "제목 · 안내 · 단추 둘 · 그림 없음(FirstRun 418–440)"),
    ("서재 패널", "앱 그대로(반대 색 띠)", "—", "순서 · 글 · 지금 = 띠 위 지금 면 + 보라 3dp 막대(ProjectPanel.kt 211–330)"),
]
LIB_SPEC = [
    ("육각(주)", "38px(48dp) · 끝 12px · 선 1px 1단 글색 #eeeeee / #202020 · 안쪽 마름모 4px · 글 11px(14sp) 700 1단 글색 · 면 없음", "눌림 = 글색 12% 면 · 끔 .38 · 포커스 = 선 2px", "눌림 150 표준"),
    ("육각(떠 있는 단추)", "44px(56dp) · 속 = 바탕색 #111111 / #f9f9f9 · 그 밖 주와 같음 · 오른쪽 13 · 아래 16px", "같음", "—"),
    ("육각(보조 · 위험)", "38px · 보조 = 선 2단 글색 #b4b4b4 / #646464 · 글 600 / 위험 = 선 · 글 error #F2B8B5 / #B3261E · 600", "같음", "—"),
    ("큰 숫자", "17px 명조 Noto Serif KR 400 · 1단 글색 · 글줄 9.5px meta와 밑줄 맞춤", "값이 바뀌면 글만 바뀜(움직임 없음)", "—"),
    ("이어 쓰기 줄", "위 괘선 1px hairline · 위 11 · 아래 12px · 표지 76×101 · 제목 16px(20sp) 명조 · 인용 2px 금 선(앱)", "눌림 = state 면", "괘선 300 표준(화면 들어올 때)"),
    ("구역 머리", "괘선 1px → 38px 줄 · ◆ 5px · 글 12px 700 · 「보관 1 ›」 10px 2단 글", "—", "괘선 300 표준"),
    ("확인 창", "칸 면 · 좌우 24px · 모서리 0 · 안쪽 19px · 제목 16px 명조 700 · 아래 괘선(위 10px) · 본문 11px 2단 글 · 단추 줄 오른쪽", "—", "투명도 + 0.9 → 1배 300 강조 감속(근사) · 괘선 300 100 늦게"),
    ("앱 그대로 둔 값", "표지 5px(6dp) 액자 1px #A08F7C + 안쪽 2px · 책 칸 82px(104dp) · 칸 사이 11px · ⋮ 22px(28dp) · 큰 제목 24px(30sp)", "삭제 줄 error", "—"),
]
LIB_REVIEW = [
    ("난잡함", "한 화면 괘선 수", "앱 지금 2 · ① 2 · ② 시트 8 · ③ 메뉴 4 · ④ 확인 창 3 · ⑤ 0 · ⑥ 알림 4 · ⑦ 2(미리보기 · 전체 빌드 같은 값)", "앱 이어 쓰기 카드 테(위 · 아래 2)를 괘선 2로 바꿔 수는 같음. ② 8 중 4 = 앱 입력칸 테. 표지 금 테는 그림 액자라 셈에서 뺌"),
    ("난잡함", "면을 걷은 것", "이어 쓰기 카드 면 · 테 · 그림자 · 16dp 모서리 / 「이어 쓰기」 흰 채움 / 「새 프로젝트」 먹 채움 / 메뉴 그림자 → 1px 테", "책장 표지 · 금 테 · 구슬 · 인용 금 선은 앱 그대로"),
    ("사용성", "카드가 사라져도 이어 쓰기가 한 덩어리로 읽히나", "위 괘선 + 표지 · 제목 · 인용 · 단추가 한 열로 붙어 읽힘", "카드 테가 없어 눌리는 자리(앱 = 줄 전체)가 덜 드러남 — 단추가 따로 있어 과업은 막히지 않음"),
    ("사용성", "테만 있는 주 단추가 눈에 띄나", "「이어 쓰기」 폭 가득 · 1단 글색 테 700(16.3 : 1 / 밝게 15.5 : 1) — 화면에서 가장 밝은 선", "떠 있는 「새 프로젝트」도 같은 단 — 둘이 겹쳐 보이면 위계가 같아짐(①에서 아래로 떨어져 있어 갈림)"),
    ("사용성", "확인 창 위험 단추", "「영구 삭제」 error 테 · 글 600(9.3 : 1) / 「취소」 글 단추", "칠한 빨강 없이 테만 — 앱 TextButton보다는 강하고 칠한 단추보다는 약함"),
    ("사용성", "알림(밝게) 괘선 대비", "hairline #d9d9d9 / #f9f9f9 = 1.3 : 1 · 어둡게 #3a3a3a / #111111 = 1.7 : 1 — 주의", "알림 면이 바탕색이라 흐린 괘선 · 가운데 마름모(meta) · 가운데 글로만 갈림 — 띠가 책장과 덜 갈림"),
    ("난잡함", "알림이 책 제목 줄을 가로지름", "① · ⑥ 알림 띠(바탕색 면)가 책 제목 · 날짜 줄 위에 걸침 — 위아래 괘선이 표지를 자름", "앱 스낵바도 같은 자리에 뜨지만 칸 면 + 모서리라 덩어리로 읽힘. I는 띠가 책장 일부처럼 보일 수 있음(주의)"),
    ("사용성", "누르는 자리 최소 · 작은 글", "48dp · 9sp 미만 0개", "—"),
]

# ═══════════════════════════ 개요 ═══════════════════════════
CSS += r"""
/* ═════ 개요 — 앱 배치 그대로(위 막대 → 표지 · 제목 → 찾기 → 이어 쓰기 → 분류 목록) ═════ */
.vi-1-osc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:4px 13px 84px}
.vi-1-ohd{display:flex;gap:13px;align-items:flex-start;padding-top:3px}
.vi-1-ocv{position:relative;flex:none;width:88px;margin-top:5px;line-height:0;cursor:pointer;border-radius:8px;overflow:hidden}
.vi-1-ocv svg.art{display:block;width:100%;height:auto}
.vi-1-ocv .pen{position:absolute;right:3px;bottom:3px;width:17px;height:17px;border-radius:50%;background:var(--i-sf);border:1px solid var(--i-hl);display:grid;place-items:center;color:var(--i-t2);box-sizing:border-box}
.vi-1-ott{flex:1;min-width:0}
.vi-1-ott .t{display:flex;align-items:center;min-height:38px;font:700 20px/1.2 var(--fsr);color:var(--i-t1)}
.vi-1-ott .l{display:flex;align-items:center;min-height:38px;font-size:12.5px;line-height:1.4;color:var(--i-t2)}
.vi-1-ott .l.ph0 span{border-bottom:1px dashed var(--i-hl)}
/* 찾기 칸 = 칸 면(허용) · 모서리 0 */
.vi-1-find{display:flex;align-items:center;gap:10px;height:44px;margin:12px 0 10px;padding:0 4px 0 13px;background:var(--i-sc);font-size:12px;color:var(--i-t2);box-sizing:border-box}
.vi-1-app .vi-1-find{border-radius:22px}
.vi-1-find>svg{flex:none;color:var(--i-t2)}
.vi-1-find .q{color:var(--i-t1)}
.vi-1-find .cur{display:inline-block;width:1px;height:15px;background:var(--i-pr);margin-left:1px;vertical-align:-3px}
.vi-1-find .x{margin-left:auto;width:38px;height:38px;display:grid;place-items:center;color:var(--i-t2)}
/* 이어 쓰기 — CvCard 면 · 테 · 그림자를 걷고 위 괘선 */
.vi-1-card{padding:10px 0 12px;margin-bottom:4px;display:flex;flex-direction:column;gap:7px;box-sizing:border-box}
.vi-1-app .vi-1-card{padding:13px;background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-hl),0 1px 2px rgba(0,0,0,.3);border-radius:13px;margin-bottom:6px}
.vi-1-card .k{font:600 11px/1.3 var(--fs);color:var(--i-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-card .bd2{font:400 11px/1.5 var(--fs);color:var(--i-t1);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.vi-1-card.w{flex-direction:row;align-items:center;gap:16px}
.vi-1-card.w .bd{flex:1;min-width:0;display:flex;flex-direction:column;gap:5px}
/* 분류 줄 = 앱 CatRow(60dp · 아래 Hairline). I: 36dp 아이콘 칸 면을 걷고 아이콘만 */
.vi-1-cr{display:flex;align-items:center;gap:9px;min-height:47px;padding:6px 3px;box-shadow:inset 0 -1px 0 var(--i-hl);cursor:pointer;box-sizing:border-box}
.vi-1-cr:active{background:var(--i-state)}
.vi-1-cr .ib2{width:28px;height:28px;display:grid;place-items:center;color:var(--i-t2);flex:none}
.vi-1-app .vi-1-cr .ib2{border-radius:8px;background:var(--i-sc)}
.vi-1-cr .tx{flex:1;min-width:0}
.vi-1-cr .tx b{display:block;font:500 12.5px/1.3 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-cr .tx i{display:block;font:400 9.5px/1.35 var(--fs);font-style:normal;color:var(--i-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-1-cr .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vi-1-cr .chv{flex:none;color:var(--i-t2);display:grid;place-items:center}
/* 찾은 결과 첫 글자 표 — 면을 걷고 선(인물 원 · 문서 둥근 네모 · 장 좁은 네모) */
.vi-1-mono{width:29px;height:29px;flex:none;display:grid;place-items:center;border-radius:50%;box-shadow:inset 0 0 0 1px var(--i-hl);font:400 12.5px/1 var(--fsr);color:var(--i-t2);box-sizing:border-box}
.vi-1-mono.pg{border-radius:0}.vi-1-mono.ch{width:23px;border-radius:0}
.vi-1-gap{height:9px}
.vi-1-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:19px;align-items:start}
.vi-1-loading{padding:13px 3px;font-size:11px;color:var(--i-t2)}
.vi-1-noh{padding-top:30px}
/* 새 문서 시트 — 종류 = 앱 KindCapsule(홈 칸 면 + 고른 칸 surface + outline 1dp). I: 칸 면을 걷고 바깥 1dp 괘선 틀(vi_parts .vi-p-kind), 고른 칸 = 밑줄 2dp 1단 글색 + 700 */
.vi-1-ns{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none}
.vi-1-ns::-webkit-scrollbar{display:none}
.vi-1-kinds{display:flex;gap:0;margin:0 0 14px;position:relative;border:1px solid var(--i-hl)}
.vi-1-tab{flex:1 1 0;min-width:0;height:32px;display:flex;align-items:center;justify-content:center;color:var(--i-t2)!important;
  font:500 10px/1 var(--fs)!important;white-space:nowrap;box-sizing:border-box}
.vi-1-tab.x{flex-grow:1.4}
.vi-1-tab.on{position:relative;color:var(--i-t1)!important;font-weight:700!important}
.vi-1-tab.on::after{content:"";position:absolute;left:4.5px;right:4.5px;bottom:3px;height:1.6px;background:var(--i-t1)}
.vi-1-km{right:0;top:36px;width:150px}
.vi-1-ns .vi-1-fld+.vi-1-fld,.vi-1-ns [data-f]{margin-top:13px}
.vi-1-help{font-size:9.5px;color:var(--i-t2);line-height:1.45;margin-top:4px;padding:0 12px}
.vi-1-yr{display:flex;gap:8px;align-items:center}
.vi-1-yr .vi-1-fld{flex:1;margin:0!important}
.vi-1-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:11.5px;color:var(--i-t1)}
.vi-1-ck i{width:14px;height:14px;border:2px solid var(--i-t2);border-radius:2px;display:grid;place-items:center;font-style:normal;font-size:10px;color:#1E1A36;box-sizing:border-box}
.ph.lt .vi-1-ck i{color:#fff}
.vi-1-ck.on i{background:var(--i-ac);border-color:var(--i-ac)}
/* 펼친 화면(개요) */
.vi-1-wc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.vi-1-wc .vi-1-top{height:50px;padding-top:0}
.vi-1-wc .vi-1-osc{top:50px;padding:4px 22px 80px}
.vi-1-wc .vi-1-ocv{width:152px}
.vi-1-wc .vi-1-ott .t{font-size:21px}
"""

CATS = [
    ("원고", "장 3 · 블록 48", "pen", True),
    ("인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "1개 · 왕립 감찰원", "shield", True),
    ("장소", "2곳 · 동쪽 회랑, 식기장", "pin", True),
    ("용어", "1개 · 실버리움", "book", True),
    ("사건", "1개 · 은 식기 도난", "event", True),
    ("물건", "아직 없음", "vi-1-gem", True),
    ("추리 보드", "노드 6 · 연결 4", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH = ("보관한 문서", "2개 · 장 · 위키 문서", "vi-1-box", True)
CATS_EMPTY = [(t, "아직 없음", i, c) for t, _s, i, c in CATS[:7]] + [
    ("추리 보드", "문서 사이의 관계를 한눈에 봐요", "nodes", True), CATS[-1]]
ARCH_EMPTY = ("보관한 문서", "없음 · 보관한 장 · 위키 문서가 여기 모여요", "vi-1-box", True)
CHAPTERS = [("1", "연회", False), ("2", "연회 다음 날", True), ("3", "동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]


def crow(t, sub, icon, chev=True, cell=None, two=False):
    c = cell if cell is not None else f'<span class="ib2">{ic(icon, 16, 1.5)}</span>'
    cv = f'<span class="chv">{ic("chevr", 16, 1.6)}</span>' if chev else ""
    return f'<div class="vi-1-cr" role="button" tabindex="0">{c}<span class="tx"><b>{t}</b><i{" class=two" if two else ""}>{sub}</i></span>{cv}</div>'


def cats_html(cols=1, rows=None, arch=None):
    rs = [crow(*c) for c in (rows or CATS)]
    a = crow(*(arch or ARCH))
    if cols == 2:
        pairs = "".join(f'<div class="vi-1-g2">{rs[i]}{rs[i + 1] if i + 1 < len(rs) else "<span></span>"}</div>' for i in range(0, len(rs), 2))
        return pairs + f'<div class="vi-1-gap"></div><div class="vi-1-g2">{a}<span></span></div>'
    return "".join(rs) + f'<div class="vi-1-gap"></div>{a}'


SAVE = f'<span class="vi-1-save">{ic("vi-1-cloud", 13, 1.5)}저장됨</span>'


def ov_top(name="은빛 궁전의 밤", lead="menu", app=False):
    return top(f'<span class="vi-1-ovn">{name}</span>', small="서재", lead=lead, right=SAVE, app=app)


def ov_header(wide_=False, name="은빛 궁전의 밤", intro="연회 다음 날 아침, 은 식기 넷이 사라졌다.", kind="palace"):
    w = 152 if wide_ else 88
    if intro == "한 줄 소개 쓰기":
        lt = f'<div class="l ph0"><span>{intro}</span></div>'
    else:
        lt = f'<div class="l vi-1-ovi">{intro}</div>'
    return ('<div class="vi-1-ohd">'
            f'<div class="vi-1-ocv">{art(kind, w, round(w * 9 / 16))}<span class="pen">{ic("vi-1-edit", 10, 1.8)}</span></div>'
            f'<div class="vi-1-ott"><div class="t vi-1-ovn">{name}</div>{lt}</div></div>')


def find_field(q=None, ph="이 프로젝트 검색 · 이름 · 본문"):
    if q is not None:
        inner = f'<span><span class="q">{q}</span><span class="cur"></span></span><button type="button" class="x" aria-label="검색어 삭제">{needle_x(16)}</button>'
    else:
        inner = f"<span>{ph}</span>"
    return f'<div class="vi-1-find">{ic("search", 17, 1.6)}{inner}</div>'


def ov_cont(wide_=False, empty_=False, app=False):
    def b(label, wd=True):
        if app:
            return ab(label, "fill", icon="vi-1-note", cls="wd" if wd else "")
        return hx(label, "", icon="vi-1-note", cls="wd" if wd else "")
    r = "" if app else rl("dr")
    if empty_:
        return r + '<div class="vi-1-card"><div class="k">원고가 비어 있어요</div>' + b("첫 장 쓰기") + "</div>"
    if wide_:
        return (r + '<div class="vi-1-card w"><div class="bd"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
                '<div class="bd2">마거릿 인 「아침에 열어 보니 식기장이 비어 있었어요.」<br>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div></div>'
                + b("이어 쓰기", False) + "</div>")
    return (r + '<div class="vi-1-card"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="bd2">리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div>' + b("이어 쓰기") + "</div>")


def ov_fab(style="", app=False):
    st = f' style="{style}"' if style else ""
    if app:
        return f'<span class="vi-1-fab"{st}>{ab("새 문서", "paper", icon="plus", isz=17)}</span>'
    return f'<span class="vi-1-fab"{st}>{hx("새 문서", "pp", icon="plus", cls="vi-1-fb bg", isz=17)}</span>'


def ov_inner(extra="", body=None, name="은빛 궁전의 밤", app=False):
    b = body if body is not None else (ov_header() + find_field() + ov_cont(app=app) + cats_html())
    return ov_top(name, app=app) + f'<div class="vi-1-osc">{b}</div>' + ov_fab(app=app) + extra


def ov_now():
    return fig(V(ov_inner(app=True), app=True), cls="vi-1-o", now=True, label="개요",
               sub="앱 그대로: CvTopBar(surface · ≡ · 프로젝트 이름 한 줄 · 저장됨) → 표지 16:9 · 명조 제목 · 소개 → 찾기 알약(칸 면) → 이어 쓰기 카드(surface · 16dp · hairline · 채움 단추) → 분류 줄(36dp 칸 면 아이콘 · hairline) · 떠 있는 흰 종이 「새 문서」.")


HITS = [("실버리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", "실", "pg", False),
        ("은 식기 도난", "위키 · 사건 · …식기장 문틈에 실버리움 자국이 남아 있었다…", "은", "pg", True),
        ("2장 · 연회 다음 날", "원고 · …실버리움은 녹으면 틈으로 스며요…", "2", "ch", True),
        ("1장 · 연회", "원고 · …왕비가 실버리움 잔을 들어 올렸다…", "1", "ch", True)]


def ov_main():
    body = ov_header() + f'<div class="vi-1-fslot">{find_field()}</div><div class="vi-1-res">' + ov_cont() + cats_html() + "</div>"
    f = fig(V(ov_inner(body=body), cls="vi-1-in"), cls="vi-1-o vi-1-srch", label="① 개요 — 기본 · 찾기 (아래 단추로 바꿔 보기)",
            sub="2단 머리: 위 줄 「서재」(상위 화면 — 앱 글) / 프로젝트 이름, 위 막대 면을 걷음. 이어 쓰기 카드 면 · 테 · 그림자를 걷고 위 괘선 하나, 단추 = 테만 육각(주). "
                "분류 줄은 앱이 이미 hairline 사이 줄이라 아이콘 칸 면만 걷음. 떠 있는 「새 문서」(앱 흰 종이) = 2단 글색 테 600 육각(속 바탕색). "
                "찾기: 글자를 멈추면 0.2초 뒤 찾고 이어 쓰기 · 분류 자리에 결과(첫 글자 표 = 선만), 없음 = EmptyState, 검색 중 = 한 줄.")
    return f.replace("</figcaption>", btns('<button type="button" data-q="base" aria-pressed="true">기본</button>',
                                           '<button type="button" data-q="hit" aria-pressed="false">「실버」 결과</button>',
                                           '<button type="button" data-q="none" aria-pressed="false">「유리등」 없음</button>',
                                           '<button type="button" data-q="load" aria-pressed="false">검색 중</button>') + "</figcaption>", 1)


KIND = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"),
        ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def _in(label, inner, data="", dd=False, ph0=True):
    d = f'<span class="dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return f'<div class="vi-1-fld ac" {data}><span class="lb">{label}</span><span class="grow{" ph0" if ph0 else ""}">{inner}</span>{d}</div>'


def doc_sheet(sel="person", menu_open=False):
    kinds = "".join(f'<button type="button" role="tab" aria-selected="{"true" if k == sel else "false"}" class="vi-1-tab{" x" if k == "more" else ""}{" on" if k == sel else ""}" data-k="{k}">'
                    f'<span class="lb">{n}</span></button>' for k, n in KIND)
    km = menu(mi("물건", "vi-1-gem", attrs='data-k="item"') + rl() + mi("분류 추가", "plus", attrs='data-k="add"'),
              cls="vi-1-km" + ("" if menu_open else " vi-1-hide") + (" vi-1-in" if menu_open else ""), style="transform-origin:top right")
    ev = sel == "event"
    name = ('<div class="vi-1-fld ac on" data-f="name"><span class="lb" data-t="nl">이름</span><span class="cur"></span>'
            f'<span class="ph0" data-t="np">{"사건 이름" if ev else "인물 이름"}</span></div>')
    sub = _in("한 줄 설명 (선택)", f'<span data-t="sp">{"예: 겨울 내내 항구가 막힘" if ev else "예: 견습 항해사"}</span>', data='data-f="sub"')
    aff = (f'<div data-f="aff"{" class=vi-1-hide" if ev else ""}>' + _in('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True, ph0=False)
           + '<div class="vi-1-help vi-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ck = '<span class="vi-1-ck on" data-ck><i>✓</i>~경</span>' if ev else '<span class="vi-1-ck" data-ck><i></i>~경</span>'
    evh = (f'<div class="{"" if ev else "vi-1-hide"}" data-f="ev"><div class="vi-1-yr"><div class="vi-1-fld ac"><span class="lb">시점 (선택)</span><span class="grow{" ph0" if not ev else ""}">{"312" if ev else "연도"}</span><span class="ph0">년</span></div>'
           + ck + "</div>"
           + _in("표시 텍스트 (선택)", "예: 제국력 312년 봄")
           + '<div class="vi-1-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
           + _in("상위 사건 (선택)", "없음 (단독 사건)", dd=True, ph0=False) + "</div>")
    acts = '<div class="vi-1-acts">' + hx("취소", "pp") + hx("만들기", "", cls="off", attrs="data-mk") + "</div>"
    return (dim("vi-1-in") + f'<div class="vi-1-sh vi-1-ns vi-1-in" role="dialog" aria-label="새 문서"><span class="hdl"></span><div class="st">새 문서</div>{rl("dr")}'
            + f'<div class="vi-1-kinds" role="tablist" aria-label="종류">{kinds}{km}</div>' + name + sub + aff + evh + acts + "</div>")


def ov_sheet():
    return rpl(fig(V(ov_inner(extra=doc_sheet())), cls="vi-1-o vi-1-nlive", label="② 「새 문서」 시트 — 종류 칸 (종류를 눌러 보기)",
                   sub="앱 NewDocSheet 그대로의 칸 · 글 · 순서. 종류 칸(앱: 칸 면 캡슐 + 고른 칸 surface + outline 1dp, 40dp)의 면을 걷고 바깥 1dp 괘선 틀(vi_parts와 같음), 고른 칸 = 밑줄 2dp 1단 글색 + 700(높이 32px = 앱 40dp). "
                       "입력칸 = 앱 테 칸(모서리 0), 포커스 = 앱 보라 테 2dp(accentTextFieldColors) · ~경 체크 = 보라. 종류에 따라 칸이 바뀐다(장 · 세력 · 사건). 이름이 비면 「만들기」 꺼짐(.38, 장은 켜짐)."))


def ov_menu():
    return rpl(fig(V(ov_inner(extra=doc_sheet(sel="person", menu_open=True))), cls="vi-1-o", label="③ 메뉴 — 「기타 ▾」 (새 문서 시트 위)",
                   sub="종류 칸 「기타 ▾」를 누른 모습(core/ui NewDocSheet.kt 391–408): 사용자 분류 「물건」 · 구분 괘선 · 「분류 추가」, 줄 38px(48dp). "
                       "면 = 칸 면 + 1px outline 테(그림자 대신) · 모서리 0. 열림 = 0.8 → 1배 + 투명도(오른쪽 위 기준, 근사)."))


def ov_delete():
    body = '<div style="margin-top:-4px">' + cats_html(rows=CATS[3:]) + "</div>"
    d = dialog("「물건」 분류를 삭제할까요?", "비어 있는 분류라 이름과 아이콘만 삭제돼요.", "삭제")
    return rpl(fig(V(ov_inner(extra=dim("vi-1-in") + d, body=body)), cls="vi-1-o", label="④ 분류 삭제 확인 창",
                   sub="사용자 분류 「물건」 길게 → 분류 편집 › 분류 삭제 → 이 창(Overview.kt 683–690). 칸 면 · 모서리 0 · 그림자 없음, 제목 아래 괘선, 「취소」 글 단추 · 「삭제」 테만 육각(error). "
                       "문서가 있는 분류는 지울 수 없어 괘선 알림 「문서가 있는 분류는 삭제할 수 없어요」(앱 글)."))


def ov_empty():
    body = (ov_header(name="새 프로젝트", intro="한 줄 소개 쓰기", kind="silver") + find_field() + ov_cont(empty_=True)
            + cats_html(rows=CATS_EMPTY, arch=ARCH_EMPTY))
    ts = snack("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", "즐겨찾기", cls="vi-1-in", style="bottom:72px")
    return rpl(fig(V(ov_inner(extra=ts, body=body, name="새 프로젝트"), cls="vi-1-in"), cls="vi-1-o", label="⑤ 빈 상태 — 사무소 「+」로 막 만든 프로젝트",
                   sub="앱 그대로: 소개가 비면 점선 밑줄 「한 줄 소개 쓰기」, 이어 쓰기 자리 = 「원고가 비어 있어요」 + 「첫 장 쓰기」(테만 육각), 분류는 모두 「아직 없음」. "
                       "처음 열 때 괘선 알림 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」 + 보라 「즐겨찾기」(Overview.kt 179–185)가 떠 있는 「새 문서」 위로. 그림을 더하지 않았다.",
                   tag="(새 효과) 괘선 그어짐"))


def ov_light():
    ts = snack("「물건」 분류를 만들었어요", None, cls="vi-1-in", style="bottom:72px")
    return rpl(fig(V(ov_inner(extra=ts), cls="vi-1-in"), dark=False, cls="vi-1-o", label="⑥ 밝게 — 2단 머리 · 육각 · 괘선 알림",
                   sub="밝게 = 바탕 #f9f9f9 · 찾기 칸 #f0f0f0 · 괘선 #d9d9d9 · 글 #202020 / #646464 / meta #6F727A. 육각 테: 주 #202020 · 「새 문서」 #646464(5.7 : 1). "
                       "동작 없는 알림(분류 추가 뒤, Overview.kt 299)은 괘선 띠에 글만 가운데."))


def project_panel(perm=False, cls="vi-1-in"):
    items = [("vi-1-dash", "개요", True, ""), ("pen", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("vi-1-staro", "즐겨찾기", False, "2")]
    it = "".join(pi(n, i, on, tr) for i, n, on, tr in items)
    ch = "".join(f'<div class="vi-1-pd"><em>{a}</em><span class="t">{b}</span>{"<span class=vi-1-orb></span>" if w else ""}</div>' for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="vi-1-pd"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="vi-1-sq"><span aria-label="서재로">{ic("book", 17, 1.5)}</span><span aria-label="프로젝트 설정">{ic("set", 17, 1.5)}</span>'
          f'<span class="mk" aria-label="즐겨찾기 해제">{ic("vi-1-starf", 17, 1.5)}</span></div>')
    return (f'<div class="vi-1-pn{" perm" if perm else " " + cls}"><div class="nm">은빛 궁전의 밤</div><div class="ln"></div>'
            + sq + f'<div class="vi-1-pfind">{ic("search", 15, 1.6)}이 프로젝트 검색</div>' + it
            + f'<div class="vi-1-ps"><div class="vi-1-pl">장</div>{ch}<div class="vi-1-pl">최근 위키 문서</div>{dc}</div>'
            + pi("앱 설정", "set") + "</div>")


def ov_wide():
    content = ('<div class="vi-1-wc">' + ov_top(lead=None)
               + '<div class="vi-1-osc">' + ov_header(True) + find_field() + ov_cont(True) + cats_html(2) + "</div>"
               + ov_fab("right:16px;bottom:14px") + "</div>")
    body = V(project_panel(perm=True) + content, cls="vi-1-in")
    return wfig(body, cls="vi-1-o", label="⑦ 펼친 화면(폴드8 안쪽) — 프로젝트 패널 늘 보임 + 두 칸",
                sub="앱 배치 그대로: 프로젝트 패널(반대 색 띠 · 지금 「개요」 = 띠 위 지금 면 + 보라 막대 · 장 번호 금 · 정사각 단추 셋 — 앱 그대로)이 늘 보이고 위 막대에 ≡가 없다. "
                    "표지 192dp · 이어 쓰기는 글 왼쪽 · 단추 오른쪽 · 분류 목록 두 칸(사이 24dp). I: 2단 머리 · 이어 쓰기 위 괘선 · 아이콘 칸 면 걷음 · 육각 둘.")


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
document.querySelectorAll('.pf.vi-1-nlive .ph').forEach(ph=>{
  const sh=ph.querySelector('.vi-1-ns'), menu=sh.querySelector('.vi-1-km'), more=sh.querySelector('.vi-1-tab[data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.vi-1-tab').forEach(p=>{const on=p.dataset.k===k||(k==='item'&&p===more);p.classList.toggle('on',on);p.setAttribute('aria-selected',on?'true':'false');});
    more.querySelector('.lb').textContent=(k==='item'?'물건':'기타')+' ▾';
    {const it=menu.querySelector('[data-k=item]');let e=it.querySelector('.end');if(!e){e=document.createElement('span');e.className='end';it.appendChild(e);}e.textContent=k==='item'?'✓':'';}
    t('nl').textContent=c.nl;t('np').textContent=c.np;t('sp').textContent=c.sp||'';
    f('sub').classList.toggle('vi-1-hide',!c.sub);f('aff').classList.toggle('vi-1-hide',!c.aff);f('ev').classList.toggle('vi-1-hide',!c.ev);
    f('fh').classList.toggle('vi-1-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('off',!c.mk);sh.scrollTop=0;};
  sh.addEventListener('click',e=>{
    const ck=e.target.closest('[data-ck]'); if(ck){ck.classList.toggle('on');ck.querySelector('i').textContent=ck.classList.contains('on')?'✓':'';return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.add('vi-1-hide');return;}
    const k=p.dataset.k;
    if(k==='more'){const hid=menu.classList.toggle('vi-1-hide');if(!hid)VI1.replay(menu);return;}
    menu.classList.add('vi-1-hide');
    if(k==='add')return;
    pick(k);
  });
});
document.querySelectorAll('.pf.vi-1-srch').forEach(fg=>{
  const ph=fg.querySelector('.ph'), res=ph.querySelector('.vi-1-res'), slot=ph.querySelector('.vi-1-fslot'), base=res.innerHTML, f0=slot.innerHTML;
  const S={base:[f0,base],hit:[__F1__,__HITS__],none:[__F2__,'<div class="vi-1-noh">'+__EMPTY__+'</div>'],load:[__F3__,'<div class="vi-1-loading">검색 중…</div>']};
  fg.querySelectorAll('[data-q]').forEach(b=>b.addEventListener('click',()=>{const s=S[b.dataset.q];slot.innerHTML=s[0];res.innerHTML=s[1];
    fg.querySelectorAll('[data-q]').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));}));
});};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>"""


def _hit(t, s, m, shape, two):
    return crow(t, s, None, chev=False, cell=f'<span class="vi-1-mono {shape}">{m}</span>', two=two)


OV_JS = (OV_JS.replace("__EMPTY__", json.dumps(empty("「유리등」에 맞는 문서가 없어요", "이름이나 본문의 다른 단어로 검색해 보세요. 보관한 문서는 검색하지 않아요."), ensure_ascii=False))
         .replace("__HITS__", json.dumps("".join(_hit(*h) for h in HITS), ensure_ascii=False))
         .replace("__F1__", json.dumps(find_field("실버"), ensure_ascii=False))
         .replace("__F2__", json.dumps(find_field("유리등"), ensure_ascii=False))
         .replace("__F3__", json.dumps(find_field("실버리"), ensure_ascii=False)))

OV_REF = [
    ("위 막대", "2단 머리: 위 줄 「서재」(상위 화면 이름 — 앱 글) / 프로젝트 이름 · 막대 면(surface)을 걷어 바탕", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "≡ · 이름 한 줄 · 저장됨 자리(Overview.kt 191–199 · Components.kt 121–145)"),
    ("이어 쓰기", "CvCard 면 · 테 · 그림자 · 16dp를 걷고 위 괘선, 단추 = 테만 육각(주)", "괘선 — 4 · 육각 — 5", "글 · 단추 글 · 넓으면 단추 오른쪽(OverviewContinue 486–548)"),
    ("분류 줄", "36dp 아이콘 칸 면만 걷음(아이콘 · 글 · › · hairline은 앱 그대로)", "—(앱이 이미 괘선 사이 줄)", "60dp · titleMedium · bodySmall · Hairline(CatRow 695–729)"),
    ("찾기 칸 · 결과", "찾기 칸 = 칸 면(허용) · 모서리 0 · 지우기 바늘 ✕, 첫 글자 표 = 면 대신 hairline 테(vi_parts ⑩과 같음)", "바늘 ✕ — 3+", "글 · 0.2초 · 결과 · 없음 · 검색 중(Overview.kt 245–)"),
    ("떠 있는 「새 문서」", "테만 육각 — 2단 글색 테 600(앱 흰 종이가 채움 단추보다 가벼운 뜻을 지킴), 속 바탕색", "육각 알약 — 5", "자리 · 아이콘 · 글(CvFab Components.kt 160–177)"),
    ("새 문서 시트", "종류 칸 면을 걷고 바깥 괘선 틀, 고른 칸 = 밑줄 2dp + 700 · 입력 = 앱 테 칸(모서리 0 · 포커스 보라) · 단추 테만 육각", "육각 — 5 · 괘선 — 4", "종류 순서 · 「기타 ▾」 1.4배 · 종류별 칸 · 만들기 꺼짐 · 체크 보라(core/ui NewDocSheet.kt 206–410)"),
    ("메뉴 · 확인 창", "모서리 0 · 그림자 대신 1px outline(메뉴) · 제목 아래 괘선(창)", "괘선 — 4", "글 · 단추 자리 · error(NewDocSheet.kt 391–408 · Overview.kt 683–690)"),
    ("알림", "괘선 알림 · 동작 보라 글 · 동작 없으면 글만 가운데", "괘선 알림 — 4", "글(Overview.kt 179–185 · 299)"),
    ("프로젝트 패널", "앱 그대로(반대 색 띠)", "—", "구성 · 순서 · 장 번호 금 · 구슬(ProjectPanel.kt 100–140 · 281–330)"),
]
OV_SPEC = [
    ("2단 머리", "50px(64dp) + 상태 막대 · 면 없음 · 위 줄 9px(11sp) 명조 400 자간 .08em 2단 글 · 아래 줄 16px(20sp) 명조 700 한 줄 말줄임 · 「저장됨」 9px", "—", "—"),
    ("이어 쓰기 줄", "위 괘선 1px hairline · 위 10 · 아래 12px · 라벨 11px 600 2단 글 · 본문 11px · 단추 38px 폭 전체", "눌림 12%", "괘선 300 표준(화면 들어올 때)"),
    ("「새 문서」 육각", "44px(56dp) · 선 1px 2단 글색 #b4b4b4 / #646464 · 속 바탕색 · 글 1단 11px 600 · + 17px", "눌림 12%", "—"),
    ("종류 줄", "32px(40dp) · 바깥 틀 1px hairline · 글 10px(13sp) 500 2단 글 · 「기타 ▾」 1.4배", "고른 칸 = 밑줄 2px 1단 글색 + 700 1단 글 · aria-selected", "—(앱 즉시)"),
    ("입력칸(새 문서)", "44px(56dp) · 면 없음 · 테 1px outline · 모서리 0(앱 4dp)", "포커스 = 보라 테 1.6px(2dp) · 라벨 보라 · 체크 켜짐 보라", "—"),
    ("찾기 칸", "44px(56dp) · 칸 면 · 모서리 0(앱 999) · 아이콘 17px · ✕ 38px 바늘", "입력 중 = 커서 primary", "—"),
    ("분류 줄", "47px(60dp) · 아이콘 16px(20dp) 28px 자리 · 제목 12.5px(16sp) 500 · 보조 9.5px(12sp) · › 16px · 아래 hairline 1px", "눌림 = state 면", "—"),
    ("첫 글자 표(결과)", "29px · 1px outline 선 · 인물 원 / 문서 7px / 장 23px 폭 2px · 명조 12.5px", "—", "—"),
]
OV_REVIEW = [
    ("난잡함", "한 화면 괘선 수", "앱 지금 11 · ① 8 · ② 시트 18 · ③ 메뉴 21 · ④ 9 · ⑤ 10 · ⑥ 10 · ⑦ 7(미리보기 · 전체 빌드 같은 값)", "앱이 이미 분류 줄마다 hairline이라 괘선이 가장 많은 구역. ② · ③ = 종류 틀 + 입력칸 테 셋(앱 OutlinedTextField) + 메뉴 테 + 덮개 아래 목록 — 가장 붐비는 화면(주의)"),
    ("난잡함", "면을 걷은 것", "분류 줄 36dp 아이콘 칸 면 · 이어 쓰기 카드 면 · 테 · 모서리 · 위 막대 surface · 종류 칸 캡슐 면", "찾기 칸 · 시트 입력칸 면은 남김(브리프: 칸 면은 입력에만)"),
    ("사용성", "아이콘 칸 면을 걷은 분류 줄이 누를 수 있게 보이나", "줄 끝 › 와 줄 사이 괘선이 남아 목록으로 읽힘", "아이콘이 글 왼쪽에 떠 보임 — 앱보다 덜 '단추'처럼 보임"),
    ("사용성", "종류 칸(밑줄)", "고른 칸 = 1단 글 700 + 밑줄 2dp / 나머지 2단 글 · 높이 32px(40dp = 앱과 같음)", "캡슐 면을 걷어 고른 칸이 덜 튐 — 밑줄 2dp로 보충"),
    ("사용성", "테만 있는 주 단추가 눈에 띄나", "「이어 쓰기」 1단 글색 테 700(16.3 : 1) / 「새 문서」 떠 있는 육각 = 2단 글색 600(9.1 : 1)", "앱도 「새 문서」를 흰 종이(밝은 면)로 약하게 둠 — 같은 순서 유지"),
    ("사용성", "누르는 자리 최소 · 작은 글", "48dp — 종류 칸만 40 × 41dp(앱 KindCapsule 40dp 높이 · 한 줄 8칸) · 9sp 미만 0개", "—"),
    ("난잡함", "⑤ · ⑥ 알림 괘선", "알림 위아래 괘선이 분류 줄 hairline과 나란히 놓임 — 어느 선이 알림인지 가운데 마름모로만 갈림", "주의 — 알림 괘선도 앱 hairline이라 선 굵기 · 색으로는 갈리지 않음"),
    ("정합", "콘솔 오류 · 중복 id", "0 · 0", "—"),
]


SECTIONS = [
    {"id": "vi-home", "nav": "사무소", "title": "사무소 — 무대는 앱 그대로, 무대 위 단추의 면만 걷는다",
     "lede": "왼쪽 첫 장 = 지금 앱(같은 생성 함수에서 면을 되살린 그림). 무대(실시간 유리 모래시계 · 빛 색 · 끝 칸 빛 꺼짐 · 「열기」 녹아 덮음) · 무대 아래 글은 앱 그대로이고, "
             "흰 알약 「열기」 · 유리 원 ‹ ›의 면이 걷혀 선만 남는다(「+」는 모래시계 유리 위라 면을 남김). 사무소 정리에서 2단 머리 · 묶음 머리(◆ + 큰 가는 숫자) · 괘선 사이 줄 · 괘선 알림이 보인다.",
     "items": [home_now(), home_live(), home_sheet(), home_arrange(), home_removed(), home_empty(), home_light(), home_wide()],
     "notes": "%HOME_NOTES%"},
    {"id": "vi-library", "nav": "서재", "title": "서재 — 카드가 괘선 아래 줄로, 단추는 테만",
     "lede": "왼쪽 첫 장 = 지금 앱. 서재는 앱이 이미 글자표(위) · 큰 「서재」(아래) 두 단이라 위 막대는 그대로. 이어 쓰기 카드의 면 · 테 · 그림자가 걷혀 위 괘선 하나가 남고, "
             "채움 단추 둘(이어 쓰기 · 떠 있는 「새 프로젝트」)이 테만 있는 육각이 된다. 수는 큰 가는 숫자, 구역 머리는 ◆ + 괘선. 예시 세계는 사무소와 같다(진행 중 5 · 보관 1 · 즐겨찾기 4).",
     "items": [lib_now(), lib_live(), lib_sheet(), lib_menu(), lib_delete(), lib_empty(), lib_light(), lib_wide()],
     "notes": "%LIB_NOTES%"},
    {"id": "vi-overview", "nav": "개요", "title": "개요 — 앱이 이미 괘선 사이 목록, 머리와 카드만 바뀐다",
     "lede": "왼쪽 첫 장 = 지금 앱. 위 막대가 면 없는 「서재 / 은빛 궁전의 밤」 두 단이 되고, 이어 쓰기 카드가 괘선 아래 줄로, 분류 줄의 아이콘 칸 면이 걷힌다. "
             "분류 목록의 hairline은 앱에 이미 있는 선이라 I가 더한 괘선은 이어 쓰기 위 하나뿐이다.",
     "items": [ov_now(), ov_main(), ov_sheet(), ov_menu(), ov_delete(), ov_empty(), ov_light(), ov_wide()],
     "notes": "%OV_NOTES%"},
]

HOME_DIFF = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 사무소 정리: 앱 부제 「즐겨찾기 4개」를 위 막대에서 목록 위 묶음 머리로 옮김(2단 머리 위 줄을 앱 상위 화면 이름 「사무소」로 쓰려고 — 세 줄 머리를 피함). '
             '② 시트 · 메뉴 · 알림 모서리 → 0, 그림자 → 선. ③ 무대 위 단추의 흰 면 · 유리 면을 걷음 — 빛 위에서 읽히는지는 검토 표. '
             '<b>그대로 둔 것</b> · 무대 효과 · 무대 아래 글 · 점 · 패널 · 덮개 · 끌기 동작 · 메뉴 순서.</p>')
LIB_DIFF = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 큰 숫자는 키트 --fd(실버니아 첫 순위) 대신 명조 400(vi_parts와 같음) — 실버니아는 라틴 표지(글자표)에만 쓰라는 규칙 때문. 명조는 300 굵기가 없어 「가는」 느낌은 크기로만 냄. '
            '② 떠 있는 단추 속을 바탕색으로 — 「칠하지 않음」이지만 아래 책장이 비치면 단추가 읽히지 않아서. '
            '③ 확인 창 「취소」는 앱 글 단추 그대로(테를 두르면 단추 둘의 무게가 같아짐). <b>그대로 둔 것</b> · 표지 금 액자 · 금 별 · 구슬 · 인용 금 선 · 패널.</p>')
OV_DIFF = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 위 줄 「서재」 — 앱 개요 막대엔 없는 줄이지만 앱에 있는 글(상위 화면 이름). '
           '② 「새 문서」 육각은 2단 글색 테(주 단추보다 한 단 가볍게) — 앱이 흰 종이 FAB를 이어 쓰기 채움 단추보다 가볍게 둔 위계를 옮김. '
           '③ 종류 칸 → 바깥 괘선 틀 + 밑줄 탭(면 · 캡슐을 걷음 — 고른 칸은 밑줄 + 굵게 둘로 구분, 색만이 아님. vi_parts 종류 칸과 같은 모양). '
           '<b>그리지 않은 것</b> · 「프로젝트를 열 수 없어요」 오류 화면 · 분류 추가 · 편집 창 · 읽기만 알림 · 이름 · 소개 수정 창.</p>')


def _fill_notes():
    SECTIONS[0]["notes"] = notes(HOME_REF, HOME_SPEC, HOME_REVIEW, COMMON_JS + HOME_JS, HOME_DIFF)
    SECTIONS[1]["notes"] = notes(LIB_REF, LIB_SPEC, LIB_REVIEW, LIB_JS, LIB_DIFF)
    SECTIONS[2]["notes"] = notes(OV_REF, OV_SPEC, OV_REVIEW, OV_JS, OV_DIFF)


_fill_notes()
