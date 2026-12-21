"""4판 변형 J 「또렷한 판」 — 화면 1: 사무소 · 서재 · 개요 (접두사 vj-1-).

이 변형의 성격: 4판 공통 문법(2단 머리 · 육각 알약 · 괘선 알림 · 큰 숫자 · ◆ · 바늘 ✕, 확인 창 제목만 남청 붓질 띠)을
「잘 보이고 잘 눌리는」 쪽으로 — 앱 사용자 대부분에게도 이득이 되는 범위에서.
- 글: 본문 · 목록 · 라벨 = 앱 sp × 1.15(안드로이드 글꼴 크기 한 단계 = 1.15), 최소 10px. 제목(세리프 20sp 이상)은 앱 크기 그대로.
  줄 높이도 같은 배율 → 목록 줄 높이가 늘어난다(줄 수는 같음).
- 크기는 모두 dp · sp에서 계산한다: 휴대폰 틀 0.79px / dp(380dp = 300px), 펼친 틀 0.762px / dp(840dp = 640px).
  CSS 변수 --u(px / dp) · --k(본문 배율 1.15) · --kt(제목 배율 1). 글꼴 130% 그림은 같은 마크업에 --k 1.495 · --kt 1.3만 바꾼다
  (시스템 글꼴 1.3 × J 1.15 — 글자만 커지고 dp 크기는 그대로, 안드로이드와 같음).
- 대비: 1 · 2단 글 7 : 1 이상, 3단 4.5 : 1 이상, 누르는 것의 테 3 : 1 이상 — 못 미치는 앱 값만 J에서 올린다(표에 앱 / J 나란히).
- 누르는 것: 그림부터 48dp. 앱 28dp ⋮ · 40dp 종류 칸도 48dp로(앱보다 커짐). 단추 사이 8dp 이상.
- 고름 = 색 + 모양: 패널 지금 = 막대 + 굵게(앱 그대로), 종류 칸 = 면 + 2dp 테 + 굵게, 점 줄 지금 = 긴 막대(앱 그대로), 오류 = 색 + ⚠ + 글.
- 포커스 고리 2dp + 2dp 띄움, 육각 알약은 모양을 따라.
- 움직임 = 앱 CvMotion 그대로(150 · 300 · 450, 표준 · 강조 감속 · 강조 가속), 새 효과 없음. 큰 효과 = 사무소 무대 · 「열기」 녹는 전환(앱 원본).

앱 코드 대조(읽기 전용, 이번에 직접 연 곳):
- core/designsystem Theme.kt 152–166(글 크기) · 203–204(band · onBandVariant = onBand 68%) · Components.kt 79–88(CvMotion) · 121–145(CvTopBar 64dp · titleLarge) · 297–307(EmptyState = 제목 + 글)
- core/data assets/themes/lilac-raven.theme.json(색)
- feature/home/impl Home.kt 162–170(StageInk) · 612–660(HomeBottom) · 662–678(StageTexts) · 681(PageDots) · 715–726(RoundIcon 48dp) · 730–742(StageButton 48dp · 15sp) · 752–800(HomeWide)
- HomeArrange.kt 142–143(「사무소에서 뺐어요」 · 되돌리기) · 156–159(제목 · 부제 · 닫기 · 완료) · 172(안내) · 191–199(끝 칸 56dp) · 330–347(손잡이 44dp · 표지 40×54dp · 메뉴 넷)
- LibraryShelf.kt 96–113(파일 열기 · 「서재」 30sp · 「진행 중 N · 보관 M」 12sp) · 195–245(책 한 칸 · 제목 13sp · ⋮ 28dp) · 290–330(이어 쓰기 카드) · 416–427(InkFab)
- Library.kt 192 · 200(알림) · 213–214(구역 머리) · 258(떠 있는 단추) · 270–284(위 줄) · 397–402(영구 삭제) · 422–434(첫 실행) · 455–480(메뉴) · 508–526(새 프로젝트 시트)
- Overview.kt 181(알림) · 193–203(위 막대 · 새 문서) · 248(찾기 칸) · 345–375(머리) · 486–545(이어 쓰기) · 595–660(분류 줄) · 684–687(분류 삭제) · 695–728(CatRow 60dp · 아이콘 칸 36dp)
- Common.kt 70–97(ConfirmDialog) · 143–147(categorySummary)
- core/ui NewDocSheet.kt 340–410(KindCapsule: 40dp · 13sp · 고른 칸 = surface + 1dp outline) · Fx.kt 86–89(큰 연출 = 켬 && !동작 줄이기)
- core/effects Motion.kt 8–11(동작 줄이기 = 늘 도는 연출은 멈춘 그림, 전환은 150 교차 페이드) · melt/HomeMelt.kt 110–112
- app ProjectPanel.kt 281–330(PanelItem 48dp · 지금 = bandSelection + accentOnBand 3dp 막대 + 굵게) · LiquidNav.kt 70–78 · 98–100
"""
import json
import re

from base import ic, phone, wide, IC
from v4_kit import art, band, toast, needle_x, ref_table
import dm

PREFIX = "vj-1-"
USES_DM = True

with dm.ctx() as _m:
    FB = _m["home"].FB

for _k, _v in {
    "vj-1-l": '<path d="M15 6l-6 6 6 6"/>',
    "vj-1-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vj-1-dn": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vj-1-grip": '<circle cx="9" cy="7" r="1.2"/><circle cx="15" cy="7" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="17" r="1.2"/><circle cx="15" cy="17" r="1.2"/>',
    "vj-1-staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vj-1-starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vj-1-edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vj-1-export": '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>',
    "vj-1-arch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>',
    "vj-1-unarch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>',
    "vj-1-del": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>',
    "vj-1-books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
    "vj-1-qr": '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>',
    "vj-1-box": '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>',
    "vj-1-dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>',
    "vj-1-tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vj-1-gem": '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>',
    "vj-1-fopen": '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>',
    "vj-1-note": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 12h8M8 16h5"/>',
    "vj-1-warn": '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5"/><circle cx="12" cy="17.3" r=".9" fill="currentColor"/>',
}.items():
    IC.setdefault(_k, _v)


# ═══════════════════════════ 크기 — dp · sp에서 계산 ═══════════════════════════
def _px(css):
    """«s14» = 본문 sp(× --k, 최소 10px) · «t20» = 제목 sp(× --kt) · «d48» = dp · «l21» = 본문 줄 높이 · «m26» = 제목 줄 높이."""
    css = re.sub(r"«s([\d.]+)»", lambda m: f"max(10px,calc(var(--u)*{m.group(1)}*var(--k)))", css)
    css = re.sub(r"«t([\d.]+)»", lambda m: f"calc(var(--u)*{m.group(1)}*var(--kt))", css)
    css = re.sub(r"«l([\d.]+)»", lambda m: f"calc(var(--u)*{m.group(1)}*var(--k))", css)
    css = re.sub(r"«m([\d.]+)»", lambda m: f"calc(var(--u)*{m.group(1)}*var(--kt))", css)
    css = re.sub(r"«d(-?[\d.]+)»", lambda m: f"calc(var(--u)*{m.group(1)})", css)
    return css


STAGE = "#0A0A0C"   # 앱 StageInk.ground(Home.kt 163)

# ═══════════════════════════ CSS ═══════════════════════════
CSS = _px(r"""
/* ═════ 변형 J · 화면 1 (vj-1-) ═════ */
.pf.vj-1{--u:.79px;--k:1.15;--kt:1}
.pf.wide.vj-1{--u:.762px}
.pf.vj-1.vj-1-f130{--k:1.495;--kt:1.3}
.pf.vj-1.vj-1-app{--k:1;--kt:1}
/* 색 — 앱 lilac-raven 값, J가 올린 것만 바꿈(표: 앱 / J) */
.pf.vj-1 .ph.dk{--j-bg:#111111;--j-sf:#191919;--j-fill:#222222;--j-t1:#eeeeee;--j-t2:#b4b4b4;--j-t3:#ADB0B7;--j-tap:#8c8c8c;--j-hair:#3a3a3a;
  --j-acc:#C4B8F4;--j-sub:#BDB6CF;--j-mk:#C2AE98;--j-mkl:#A08F7C;--j-link:#8FB2F2;--j-dg:#F2B8B5;--j-prim:#eeeeee;--j-onprim:#111111;--j-ivory:#F4F1EA;
  --j-band:#eeeeee;--j-onband:#111111;--j-onbandv:#323232;--j-bsel:#D7D5E4;--j-bacc:#4B3AA6;--j-bsub:#6E6491;--j-bmk:#76685A;--j-btap:#808080;--j-press:rgba(238,238,238,.10);--j-ring:#eeeeee}
.pf.vj-1 .ph.lt{--j-bg:#f9f9f9;--j-sf:#fcfcfc;--j-fill:#f0f0f0;--j-t1:#202020;--j-t2:#4d4d4d;--j-t3:#62656d;--j-tap:#7a7a7a;--j-hair:#d9d9d9;
  --j-acc:#4B3AA6;--j-sub:#6E6491;--j-mk:#76685A;--j-mkl:#A08F7C;--j-link:#3A4A8C;--j-dg:#B3261E;--j-prim:#202020;--j-onprim:#fcfcfc;--j-ivory:#202020;
  --j-band:#202020;--j-onband:#fcfcfc;--j-onbandv:#dbdbdb;--j-bsel:#3A3842;--j-bacc:#C4B8F4;--j-bsub:#BDB6CF;--j-bmk:#C2AE98;--j-btap:#8e8e8e;--j-press:rgba(32,32,32,.08);--j-ring:#202020}
.pf.vj-1 .ph.lt{background:#f9f9f9!important}
.pf.vj-1 .ph.dk{background:#111111!important}
.pf.vj-1 .ph .v4-v{--v4-t1:var(--j-t1);--v4-t2:var(--j-t2);--v4-t3:var(--j-t3);--v4-ln:var(--j-hair);--v4-ln2:var(--j-tap);--v4-pn:var(--j-sf);
  --v4-solid:var(--j-bg);--v4-row:var(--j-sf);--v4-in:var(--j-sf);--v4-danger:var(--j-dg);--v4-gold:var(--j-mk);font-size:«s14»;line-height:1.5}
.vj-1-hide{display:none!important}
.vj-1-s{position:absolute;inset:0;background:var(--j-bg);color:var(--j-t1)}
.vj-1-s button{font:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer}
/* 포커스 — 2dp 고리 + 2dp 띄움 */
.pf.vj-1 :is(button,[tabindex],[role=button]):focus-visible,.pf.vj-1 .vj-1-fv{outline:«d2» solid var(--j-ring)!important;outline-offset:«d2»}
.pf.vj-1 .vj-1-off{opacity:.38;pointer-events:none}

/* ── 육각 알약 — 앱 단추 자리, 48dp. 주 = 아이보리(어둡게) / 먹(밝게) · 보조 = 누르는 테 3 : 1 · 위험 = 붉은 글 ── */
.vj-1-pb{position:relative;display:inline-flex;flex:none;outline:none!important;height:«d48»}
.vj-1-pb.wd{display:flex;width:100%}
.vj-1-pb>.v4-pill{position:relative;z-index:1;flex:1;display:block}
.pf.vj-1 .vj-1-pb .v4-pill{--b:var(--j-tap);--f:var(--j-bg);--t:var(--j-t1);--d:color-mix(in srgb,var(--j-t1) 45%,transparent)}
.pf.vj-1 .vj-1-pb .v4-pill.pr{--b:var(--j-ivory);--f:var(--j-ivory);--t:var(--j-bg);--d:color-mix(in srgb,var(--j-bg) 42%,transparent)}
.pf.vj-1 .vj-1-pb .v4-pill.dg{--t:var(--j-dg)}
.pf.vj-1 .vj-1-pb .v4-pill>span{height:calc(«d48» - 2px);padding:0 «d24»;font:600 «s14»/1 var(--fs);gap:«d8»;box-sizing:border-box;
  clip-path:polygon(«d13» 0,calc(100% - «d13») 0,100% 50%,calc(100% - «d13») 100%,«d13» 100%,0 50%)}
.pf.vj-1 .vj-1-pb .v4-pill{clip-path:polygon(«d14» 0,calc(100% - «d14») 0,100% 50%,calc(100% - «d14») 100%,«d14» 100%,0 50%)}
.pf.vj-1 .vj-1-pb .v4-pill>span::before{left:«d12»}.pf.vj-1 .vj-1-pb .v4-pill>span::after{right:«d12»}
.vj-1-pb.wd .v4-pill>span{width:100%}
.vj-1-pb:active .v4-pill>span{filter:brightness(.88)}
/* 알약 포커스 고리 — 모양을 따라: 고리색 육각(4dp 밖) 위에 바탕색 육각(2dp 밖) */
.vj-1-pb::before,.vj-1-pb::after{content:"";position:absolute;display:none;pointer-events:none}
.vj-1-pb::before{inset:«d-4»;background:var(--j-ring);clip-path:polygon(«d16» 0,calc(100% - «d16») 0,100% 50%,calc(100% - «d16») 100%,«d16» 100%,0 50%)}
.vj-1-pb::after{inset:«d-2»;background:var(--j-under,var(--j-bg));clip-path:polygon(«d15» 0,calc(100% - «d15») 0,100% 50%,calc(100% - «d15») 100%,«d15» 100%,0 50%)}
.vj-1-pb:focus-visible::before,.vj-1-pb:focus-visible::after,.vj-1-pb.vj-1-fr::before,.vj-1-pb.vj-1-fr::after{display:block}
.pf.vj-1 .vj-1-pb:focus-visible{outline:none!important}
.vj-1-acts{display:flex;justify-content:flex-end;gap:«d8»;margin-top:«d20»}
.vj-1-acts.half>.vj-1-pb{flex:1}
.vj-1-acts.half>.vj-1-pb .v4-pill>span{width:100%}

/* ── 위 막대 — 2단 머리, 64dp · 앞 · 오른쪽 아이콘 48dp ── */
.vj-1-top{position:absolute;left:0;right:0;top:24px;min-height:«d64»;display:flex;align-items:center;padding:0 «d4»;z-index:3;box-sizing:border-box}
.vj-1-ib{width:«d48»;height:«d48»;display:grid;place-items:center;color:var(--j-t1);flex:none;border-radius:50%}
.vj-1-ib:active{background:var(--j-press)}
.vj-1-tt{flex:1;min-width:0;padding:0 «d8»;line-height:1.2}
.vj-1-ib+.vj-1-tt{border-left:1px solid var(--j-hair);margin-left:«d2»}
.vj-1-tt small{display:block;font:500 «s12»/1.3 var(--fsr);color:var(--j-t3);letter-spacing:.06em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-tt b{display:block;font:400 «t20»/1.3 var(--fsr);color:var(--j-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-save{display:flex;align-items:center;gap:«d4»;padding:0 «d8» 0 «d4»;font-size:«s12»;color:var(--j-t3);white-space:nowrap;flex:none}

/* ── 행 · 판 ── */
.vj-1-r{position:relative;display:flex;align-items:center;gap:«d12»;min-height:«d56»;padding:«d6» «d8» «d6» «d12»;background:var(--j-sf);
  border:1px solid var(--j-hair);box-sizing:border-box;color:var(--j-t1);font-size:«s14»;line-height:«l20»}
.vj-1-r+.vj-1-r{margin-top:«d4»}
.vj-1-r[data-act]:active,.vj-1-r.tap:active{background:var(--j-press)}
.vj-1-r .ico{width:«d24»;display:grid;place-items:center;color:var(--j-t2);flex:none}
.vj-1-r .tx{flex:1;min-width:0}
.vj-1-r .tx b{display:block;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-r .tx i{display:block;font-style:normal;font-size:«s12»;line-height:«l16»;color:var(--j-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-r .chv{flex:none;color:var(--j-t2);display:grid;place-items:center}
.vj-1-r.dg,.vj-1-r.dg .ico{color:var(--j-dg)}
.vj-1-r.off{opacity:.38;pointer-events:none}
.vj-1-n{font:300 «s26»/1 var(--fd);color:var(--j-t1);font-variant-numeric:lining-nums tabular-nums}
.vj-1-tally{display:flex;align-items:baseline;gap:«d6»;font-size:«s12»;color:var(--j-t2);white-space:nowrap;flex-wrap:wrap}
.vj-1-tally .vj-1-n{margin-right:«d10»}
.vj-1-dia{position:relative;padding-left:«d16»}
.vj-1-dia::before{content:"";position:absolute;left:«d2»;top:.62em;width:«d6»;height:«d6»;background:var(--j-t2);transform:rotate(45deg)}

/* 판 — 시트 · 확인 창 · 메뉴 */
.vj-1-sheet{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--j-sf);border-top:1px solid var(--j-tap);padding:«d8» «d16» «d20»;--j-under:var(--j-sf);box-sizing:border-box}
.vj-1-sheet .hdl{display:block;width:«d32»;height:«d4»;background:var(--j-tap);margin:0 auto «d14»}
.vj-1-shd small{display:block;font:500 «s12»/1.3 var(--fsr);color:var(--j-t3);letter-spacing:.06em}
.vj-1-shd b{display:block;font:400 «t22»/1.3 var(--fsr);color:var(--j-t1)}
.vj-1-dlg{position:absolute;left:«d24»;right:«d24»;top:50%;transform:translateY(-50%);z-index:5;background:var(--j-sf);border:1px solid var(--j-tap);padding:«d24» «d20» «d16»;
  --j-under:var(--j-sf);box-shadow:0 18px 40px rgba(0,0,0,.5);box-sizing:border-box}
.ph.lt .vj-1-dlg{box-shadow:0 14px 30px rgba(0,0,0,.16)}
.pf.vj-1 .vj-1-dlg .v4-band{font:400 «t24»/1.45 var(--fsr);color:var(--j-t1)}
.vj-1-dlg p{margin:«d14» 0 0;font-size:«s14»;line-height:«l21»;color:var(--j-t2);white-space:pre-line}
.vj-1-mn{position:absolute;z-index:6;min-width:«d200»;padding:«d6» 0;background:var(--j-sf);border:1px solid var(--j-tap);box-shadow:0 14px 30px rgba(0,0,0,.5);box-sizing:border-box}
.ph.lt .vj-1-mn{box-shadow:0 12px 26px rgba(0,0,0,.16)}
.vj-1-mn .vj-1-r{min-height:«d48»;background:none;border:0;margin:0;padding:0 «d14» 0 «d12»}
.vj-1-mn hr{border:0;height:1px;background:var(--j-hair);margin:«d4» 0}
.vj-1-dim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:4}
/* 입력칸 — 56dp · 테 3 : 1 · 포커스 = 앱 primary(새 프로젝트) / 보라(새 문서 .ac) 2dp */
.vj-1-in{position:relative;display:flex;align-items:center;min-height:«d56»;border:1px solid var(--j-tap);padding:0 «d14»;font-size:«s16»;color:var(--j-t1);box-sizing:border-box;margin-top:«d16»}
.vj-1-in .lb{position:absolute;left:«d10»;top:0;transform:translateY(-55%);padding:0 «d4»;font-size:«s12»;line-height:1.2;color:var(--j-t2);background:var(--j-under,var(--j-sf));white-space:nowrap}
.vj-1-in .ph0{color:var(--j-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-in .cur{display:inline-block;width:1.5px;height:1.15em;background:var(--j-prim);margin-right:1px;vertical-align:-.2em}
.vj-1-in.on{border:2px solid var(--j-prim);padding:0 calc(«d14» - 1px)}
.vj-1-in.on .lb{color:var(--j-prim);font-weight:600}
.vj-1-in.on.ac{border-color:var(--j-acc)}.vj-1-in.on.ac .lb{color:var(--j-acc)}.vj-1-in.on.ac .cur{background:var(--j-acc)}
.vj-1-in .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* 괘선 사이 알림(키트) — 글 14sp */
.pf.vj-1 .v4-toast{left:«d12»;right:«d12»;bottom:«d84»;gap:«d8»;padding:«d6» «d6» «d6» «d16»;background:var(--j-bg);min-height:«d56»;box-sizing:border-box}
.pf.vj-1 .v4-toast b{font:400 «s14»/«l20» var(--fs);color:var(--j-t1)}
.pf.vj-1 .v4-toast .rl{background:linear-gradient(90deg,transparent,var(--j-tap) 14%,var(--j-tap) 86%,transparent)}
.pf.vj-1 .v4-toast .rl::after{background:var(--j-t2)}
.vj-1-err b{color:var(--j-dg)!important;display:flex!important;align-items:center;gap:«d8»}
.vj-1-live .v4-toast{display:none}.vj-1-live .v4-toast.on{display:flex}
.vj-1-live .vj-1-mn{display:none}.vj-1-live .vj-1-mn.on{display:block}
/* 떠 있는 단추 — ExtendedFAB 56dp */
.vj-1-fab{position:absolute;right:«d16»;bottom:«d16»;z-index:3;height:«d56»;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.pf.vj-1 .vj-1-fab .v4-pill>span{height:calc(«d56» - 2px);padding:0 «d26»}
.ph.lt .vj-1-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.16))}
/* 빈 상태 — 앱 EmptyState(제목 + 글, 그림 없음) */
.vj-1-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:«d8»;padding:0 «d32»}
.vj-1-empty b{font:700 «t20»/1.35 var(--fsr);color:var(--j-t1)}
.vj-1-empty p{margin:0;font-size:«s14»;line-height:«l21»;color:var(--j-t2);white-space:pre-line}

/* ═════ 패널 — 앱 그대로: 반대 색 띠 · 지금 = 3dp 보라 막대 + 면 + 굵게 (ProjectPanel.kt 281–330) ═════ */
.vj-1-band{background:var(--j-band);color:var(--j-onband);display:flex;flex-direction:column;box-sizing:border-box;--j-ring:var(--j-onband)}
.vj-1-band .nm{padding:«d4» «d16» 0 «d24»;font:700 «t22»/1.3 var(--fsr);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vj-1-band .ln{width:«d48»;height:1px;background:var(--j-bmk);margin:«d10» 0 «d14» «d24»;flex:none}
.vj-1-pi{position:relative;display:flex;align-items:center;gap:«d14»;min-height:«d48»;margin:«d2» «d10»;padding:0 «d14»;border-radius:«d12»;box-sizing:border-box;
  font:600 «s16»/1.3 var(--fs);cursor:pointer;flex:none}
.vj-1-pi .ico{display:grid;place-items:center;color:var(--j-bsub);flex:none}
.vj-1-pi .tx{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-pi .tr{flex:none;font:600 «s12» var(--fs);color:var(--j-onbandv)}
.vj-1-pi.on{background:var(--j-bsel);font-weight:800}
.vj-1-pi.on .ico{color:var(--j-bacc)}
.vj-1-pi.on::before{content:"";position:absolute;left:0;top:«d10»;bottom:«d10»;width:«d3»;border-radius:«d3»;background:var(--j-bacc)}
.vj-1-pi:not(.on):active{background:color-mix(in srgb,var(--j-onband) 8%,transparent)}
.vj-1-band hr{border:0;height:1px;background:color-mix(in srgb,var(--j-onband) 14%,transparent);margin:«d6» «d20»;flex:none}
.vj-1-sp{flex:1}
.vj-1-sq{display:flex;gap:«d8»;margin:0 «d16» «d10»;flex:none}
.vj-1-sq span{flex:1;height:«d48»;display:grid;place-items:center;border-radius:«d12»;background:color-mix(in srgb,var(--j-onband) 4%,transparent);
  box-shadow:inset 0 0 0 1px var(--j-btap);color:var(--j-onband);cursor:pointer}
.vj-1-sq span.mk{color:var(--j-bmk)}
.vj-1-psr{display:flex;align-items:center;gap:«d10»;min-height:«d52»;margin:0 «d16» «d8»;padding:0 «d14»;border-radius:«d14»;box-sizing:border-box;flex:none;
  box-shadow:inset 0 0 0 1px var(--j-btap);font-size:«s14»;color:var(--j-onbandv)}
.vj-1-psr svg{color:var(--j-bsub);flex:none}
.vj-1-pl{font:500 «s12» var(--fs);color:var(--j-onbandv);padding:«d14» «d24» «d4»}
.vj-1-pd{display:flex;align-items:center;gap:«d8»;min-height:«d48»;margin:0 «d10»;padding:0 «d14»;border-radius:«d12»;font-size:«s14»;cursor:pointer}
.vj-1-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vj-1-pd em{font:600 «s14» var(--fsr);font-style:normal;color:var(--j-bmk);flex:none;min-width:«d12»}
.vj-1-dot{width:«d10»;height:«d10»;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
.vj-1-ps{flex:1;min-height:0;overflow:hidden;-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.vj-1-drw{position:absolute;left:0;top:0;bottom:0;width:«d300»;z-index:5;padding:«d40» 0 «d8»}
.vj-1-perm{position:absolute;left:0;top:0;bottom:0;width:«d280»;z-index:4;padding:«d16» 0 «d8»}
.vj-1-perm.w300{width:«d300»}

/* ═════ 사무소 — 무대 = 앱 효과 원본(먹 #0A0A0C, 기본 보기 = 현상 액자) ═════ */
.pf.vj-1-h .ph.dk,.pf.vj-1-h .scr{background:#0A0A0C}
.pf.vj-1-h .ph.lt .scr{background:#f9f9f9}
.vj-1-h .hmsw.fbsw{position:absolute;inset:0;z-index:0}
.vj-1-h .lqst.hm6,.vj-1-h .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#0A0A0C}
.vj-1-h .lqst.hm6[data-flip="1"][data-lit="1"] canvas.cardcv{display:block!important;opacity:1!important}
.vj-1-h .trL{background:#0A0A0C}
.vj-1-h .trB{background:#111111}
.vj-1-h .hmplus{width:«d64»;height:«d64»;margin:calc(«d-32») 0 0 calc(«d-32»);border-radius:50%;background:rgba(255,255,255,.12);color:#F3F1EC;box-shadow:inset 0 0 0 1px rgba(255,255,255,.35)}
.vj-1-ui{position:absolute;inset:0;z-index:3;pointer-events:none;color:#F3F1EC;transform:translateZ(0)}
.vj-1-ui button,.vj-1-ui .vj-1-pb{pointer-events:auto}
.vj-1-tp{position:absolute;left:«d4»;right:«d4»;top:28px;display:flex;justify-content:space-between}
.vj-1-tp .vj-1-ib{color:#F3F1EC}
.vj-1-bt{position:absolute;left:«d20»;right:«d20»;bottom:«d16»;display:flex;flex-direction:column;align-items:center;gap:«d14»;--j-under:#0A0A0C;--j-ring:#F3F1EC}
.vj-1-h .hmts{position:relative;width:100%;height:auto;min-height:«d96»;margin:0}
.vj-1-h .hmt{position:absolute;left:0;right:0;top:auto;bottom:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:«d4»;padding:0;pointer-events:none}
.vj-1-h .hmts.st .hmt{position:relative}
.vj-1-h .hmt b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font:700 «t24»/1.28 var(--fsr);color:#F3F1EC;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.vj-1-h .hmt span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-size:«s14»;line-height:«l21»;color:#D2CFC8;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.vj-1-h .hmt small{font-size:«s12»;line-height:«l16»;color:#A9A59D;text-shadow:0 1px 2px rgba(0,0,0,.7)}
.vj-1-ctl{display:flex;align-items:center;gap:«d14»}
.vj-1-rd{width:«d48»;height:«d48»;border-radius:50%;display:grid;place-items:center;color:#F3F1EC;background:rgba(255,255,255,.12)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.35);flex:none}
.vj-1-rd.off{opacity:.35;pointer-events:none!important}
.pf.vj-1 .vj-1-bt .vj-1-pb .v4-pill.pr{--b:#F3F1EC;--f:#F3F1EC;--t:#0A0A0C;--d:rgba(10,10,12,.42)}
.pf.vj-1 .vj-1-bt .vj-1-pb .v4-pill>span{font-weight:700;font-size:«s15»;min-width:«d96»}
.vj-1-h .hmdots{display:flex;gap:«d6»;align-items:center;justify-content:center;height:«d14»;margin:0}
.vj-1-h .hmdots i{width:«d6»;height:«d6»;border-radius:50%;background:rgba(243,241,236,.4);transition:width .15s,background .15s}
.vj-1-h .hmdots i.on{width:«d18»;border-radius:«d3»;background:#F3F1EC}
.vj-1-h .hmdots i.pl{width:«d10»;height:«d10»;border-radius:0;background:none;color:rgba(243,241,236,.4);display:grid;place-items:center}
.vj-1-h .hmdots i.pl.on{color:#F3F1EC}
.vj-1-emp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:«d6»}
.vj-1-emp b{font:700 «t22»/1.3 var(--fsr);color:#F3F1EC;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.vj-1-emp span{font-size:«s14»;line-height:«l21»;color:#D2CFC8}
.vj-1-in-st{position:absolute;left:0;right:0;top:calc(24px + «d64»);bottom:0;overflow:hidden}
.pf.vj-1-h .ph.lt .vj-1-top{background:#f9f9f9;border-bottom:1px solid #d9d9d9}
/* 사무소 정리 */
.vj-1-ar{position:absolute;left:0;right:0;top:24px;bottom:0;z-index:8;background:var(--j-bg);color:var(--j-t1)}
.vj-1-ar>.vj-1-top{top:0}
.vj-1-ar .bd{position:absolute;left:«d16»;right:«d16»;top:«d64»;bottom:0}
.vj-1-ar .vj-1-tally{padding:0 «d4» «d6»}
.vj-1-hint{font-size:«s14»;line-height:«l21»;color:var(--j-t2);padding:0 «d4» «d12»}
.vj-1-arow{min-height:«d72»;padding:«d4» 0;gap:«d8»}
.vj-1-gr{width:«d48»;height:«d64»;display:grid;place-items:center;color:var(--j-t2);flex:none;cursor:grab}
.vj-1-mcv{width:«d40»;height:«d54»;flex:none;border:1px solid var(--j-tap);line-height:0;box-sizing:border-box;overflow:hidden}
.vj-1-mcv svg.art{width:100%;height:100%;display:block}
.vj-1-arow .tx b{font:600 «s16»/1.3 var(--fs)!important}
.vj-1-mo2{width:«d48»;height:«d48»;display:grid;place-items:center;color:var(--j-t2);flex:none;border-radius:50%}
.vj-1-tail{min-height:«d56»;display:flex;align-items:center;gap:«d10»;padding:0 «d16»;border:1px dashed var(--j-tap);color:var(--j-t2);font-size:«s14»;margin-top:«d6»;box-sizing:border-box}
.vj-1-ar .vj-1-mn{right:«d16»}
.vj-1-ar .v4-toast{bottom:«d20»}
/* 펼친 화면(사무소) */
.vj-1-w .hmsw.fbsw{left:«d300»}
.vj-1-warea{transform:translateZ(0);position:absolute;left:«d300»;width:«d312»;bottom:«d16»;z-index:3;display:flex;justify-content:center;align-items:center;gap:«d14»;pointer-events:none}
.vj-1-warea .vj-1-rd{pointer-events:auto}
.vj-1-sum{transform:translateZ(0);position:absolute;left:«d616»;right:«d16»;top:«d12»;bottom:«d12»;z-index:3;padding:«d20»;background:rgba(17,17,20,.72);border:1px solid rgba(255,255,255,.2);
  display:flex;flex-direction:column;box-sizing:border-box;color:#F3F1EC;gap:«d4»;overflow:hidden;--j-under:#111114;--j-ring:#F3F1EC}
.vj-1-sum .lib{align-self:flex-end;margin:calc(«d-10») calc(«d-10») 0 0}
.vj-1-sum>b{font:700 «t22»/1.28 var(--fsr)}
.vj-1-sum>span{font-size:«s14»;line-height:«l21»;color:#D2CFC8}
.vj-1-sum>small{font-size:«s12»;color:#A9A59D}
.vj-1-sum .sl{font:500 «s12» var(--fs);color:#A9A59D;margin-top:«d8»}
.vj-1-sum .rc{display:flex;align-items:center;min-height:«d48»;font-size:«s14»;border-bottom:1px solid #2a2a2e;cursor:pointer}
.vj-1-sum .op{display:flex;justify-content:center;margin:«d10» 0 «d4»}
.vj-1-sum .js{display:flex;align-items:center;gap:«d10»;min-height:«d48»;font-size:«s14»;color:#D2CFC8;padding:0 «d8»;cursor:pointer}
.vj-1-sum .js.on{color:#F3F1EC;font-weight:800}
.vj-1-sum .js i{width:«d8»;height:«d8»;border-radius:50%;flex:none}
.vj-1-sum .js.on i{box-shadow:0 0 0 «d2» #F3F1EC}
/* 동작 줄이기 그림 — 열기의 150ms 교차 페이드 한가운데(75ms) */
.vj-1-xf{position:absolute;inset:0;opacity:.5}

/* ═════ 서재 ═════ */
.vj-1-lsc{position:absolute;left:0;right:0;top:calc(24px + «d64»);bottom:0;overflow:hidden}
.vj-1-lsc>.vj-1-tally{padding:0 «d20» «d12»}
.vj-1-cv{display:block;flex:none;border:1px solid var(--j-tap);line-height:0;overflow:hidden;box-sizing:border-box}
.vj-1-cv svg.art{display:block;width:100%;height:100%}
.vj-1-hero{position:relative;margin:0 «d16» «d16»;background:var(--j-sf);border:1px solid var(--j-hair);padding:«d16»;cursor:pointer;display:flex;flex-direction:column;gap:«d12»}
.vj-1-r1{display:flex;gap:«d16»}
.vj-1-inf{flex:1;min-width:0;padding-top:«d2»;display:flex;flex-direction:column;gap:«d4»}
.vj-1-lb{font:700 «s12»/1.3 var(--fs);color:var(--j-sub);letter-spacing:.02em}
.vj-1-t{font:700 «t20»/1.3 var(--fsr);color:var(--j-t1);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vj-1-ch{display:flex;align-items:center;gap:«d6»;font:600 «s14»/«l20» var(--fs);color:var(--j-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-me{font-size:«s12»;color:var(--j-t3);line-height:«l16»}
.vj-1-q{margin:0;padding:«d2» 0 «d2» «d12»;box-shadow:inset «d2» 0 0 var(--j-mkl);font:400 «s14»/«l23» var(--fsr);color:var(--j-t2)}
.vj-1-q>div{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.vj-1-q b{font:700 «s12» var(--fs);color:var(--j-t2);margin-right:«d6»}
.vj-1-hd{display:flex;align-items:center;justify-content:space-between;padding:0 «d4» 0 «d20»}
.vj-1-hd h3{margin:0;font:700 «t20»/1.2 var(--fsr);color:var(--j-t1)}
.vj-1-ac{min-height:«d48»;display:flex;align-items:center;gap:«d2»;padding:0 «d10» 0 «d12»;font:600 «s14» var(--fs);color:var(--j-t2);cursor:pointer}
.vj-1-shelf{position:relative;display:flex;gap:«d18»;padding:«d6» «d16» 0;align-items:flex-start}
.vj-1-bk{position:relative;flex:none;width:«d104»;cursor:pointer;touch-action:none}
.vj-1-bk .vj-1-cv{width:«d104»;height:«d138»}
.vj-1-cp{display:flex;gap:«d4»;align-items:flex-start;padding-top:«d6»;font:700 «s13»/«l18» var(--fs);color:var(--j-t1)}
.vj-1-tl{flex:1;min-width:0;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vj-1-st{flex:none;margin-top:«d3»;color:var(--j-mk)}
/* 날짜 줄 + ⋮ 48dp — 앱은 ⋮(28dp)이 제목 줄 끝. J는 48dp로 키워 날짜 줄로 옮김(흐름 변경 — 정해 주실 것) */
.vj-1-dl{display:flex;align-items:center;justify-content:space-between;gap:«d2»;margin-top:«d2»}
.vj-1-dl i{font-style:normal;font-size:«s12»;color:var(--j-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vj-1-mo{width:«d48»;height:«d48»;display:grid;place-items:center;color:var(--j-t2);flex:none;margin-right:calc(«d-10»);border-radius:50%}
.vj-1-mo:active{background:var(--j-press)}
.vj-1-lempty{padding:«d24» «d24»;text-align:center}
.vj-1-lempty b{display:block;font:600 «s16»/1.35 var(--fs);color:var(--j-t1)}
.vj-1-lempty span{display:block;font-size:«s14»;color:var(--j-t2);margin-top:«d4»;line-height:«l21»}
.vj-1-first{position:absolute;left:0;right:0;top:calc(24px + «d64»);bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:«d40»}
.vj-1-first .vj-1-acts{flex-direction:column;width:100%;margin-top:«d8»}
.vj-1-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:«d20»;padding:«d10» «d28» 0 0}
.vj-1-grid .vj-1-bk{width:auto}
.vj-1-grid .vj-1-bk .vj-1-cv{width:100%;height:auto;aspect-ratio:3/4}
.vj-1-pil{position:absolute;left:«d28»;top:0;bottom:«d24»;width:«d300»;padding-top:«d20»;display:flex;flex-direction:column;gap:«d16»;box-sizing:border-box}
.vj-1-pil .vj-1-hero{flex:1;margin:0}
.vj-1-pil .vj-1-r1{flex-direction:column}
.vj-1-pil .vj-1-cv.big{width:«d140»;height:«d186»}
.vj-1-ph{display:flex;align-items:center;gap:«d4»}
.vj-1-ph .vj-1-tt{padding-left:«d8»}
.vj-1-pil .vj-1-tally{padding:0 «d4»}
.vj-1-rc2{position:absolute;left:«d356»;right:0;top:0;bottom:0}
.vj-1-rc2 .vj-1-hd{padding:0 «d20» 0 0}

/* ═════ 개요 ═════ */
.vj-1-osc{position:absolute;left:0;right:0;top:calc(24px + «d64»);bottom:0;overflow:hidden;padding:«d8» «d16» «d96»;box-sizing:border-box}
.vj-1-ohd{display:flex;gap:«d16»;align-items:flex-start;padding-top:«d4»}
.vj-1-ocv{position:relative;flex:none;width:«d112»;margin-top:«d6»;border:1px solid var(--j-tap);line-height:0;cursor:pointer;aspect-ratio:16/9;overflow:hidden;box-sizing:border-box}
.vj-1-ocv svg.art{display:block;width:100%;height:100%}
.vj-1-ott{flex:1;min-width:0;display:flex;flex-direction:column;gap:«d4»}
.vj-1-ott .t{font:700 «t26»/1.25 var(--fsr);color:var(--j-t1);min-height:«d48»;display:flex;align-items:center}
.vj-1-ott .l{font-size:«s16»;line-height:«l25»;color:var(--j-t2);min-height:«d48»;display:flex;align-items:center}
.vj-1-ott .l.ph0{color:var(--j-t2);text-decoration:underline dashed var(--j-tap) 1px;text-underline-offset:«d6»}
.vj-1-find{display:flex;align-items:center;gap:«d10»;min-height:«d52»;margin:«d16» 0 «d12»;padding:0 «d4» 0 «d16»;background:var(--j-fill);font-size:«s16»;color:var(--j-t3);box-sizing:border-box}
.vj-1-find>svg{flex:none;color:var(--j-t2)}
.vj-1-find span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vj-1-oct{background:var(--j-sf);border:1px solid var(--j-hair);padding:«d16»;margin-bottom:«d8»;display:flex;flex-direction:column;gap:«d8»}
.vj-1-oct .k{font:600 «s14»/«l20» var(--fs);color:var(--j-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-oct .bd2{font-size:«s14»;line-height:«l21»;color:var(--j-t1);display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}
.vj-1-oct.w{flex-direction:row;align-items:center;gap:«d20»}
.vj-1-oct.w .bd{flex:1;min-width:0;display:flex;flex-direction:column;gap:«d6»}
.vj-1-oct.w .bd2{-webkit-line-clamp:3}
/* 분류 줄 — 앱 CatRow: 60dp 이상 · 아이콘 칸 36dp · 제목 16sp · 보조 12sp · 아래 가는 선 */
.vj-1-cr{display:flex;align-items:center;gap:«d12»;min-height:«d60»;padding:«d8» «d4»;border-bottom:1px solid var(--j-hair);box-sizing:border-box;cursor:pointer}
.vj-1-cr:active{background:var(--j-press)}
.vj-1-cr .ib2{width:«d36»;height:«d36»;flex:none;display:grid;place-items:center;background:var(--j-fill);color:var(--j-t2)}
.vj-1-cr .tx{flex:1;min-width:0}
.vj-1-cr .tx b{display:block;font:600 «s16»/«l24» var(--fs);color:var(--j-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-cr .tx i{display:block;font-style:normal;font-size:«s12»;line-height:«l16»;color:var(--j-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-1-cr .chv{flex:none;color:var(--j-t2)}
.vj-1-gap{height:«d12»}
.vj-1-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:«d24»}
/* 새 문서 시트 — 종류 칸 = 앱 KindCapsule 구성(한 줄 · 칸 고르게 · 「기타 ▾」 1.4배), J: 48dp · 고른 칸 = 면 + 2dp 테 + 굵게 */
.vj-1-ns{max-height:calc(100% - 24px);overflow-y:auto;scrollbar-width:none}
.vj-1-ns::-webkit-scrollbar{display:none}
.vj-1-kc{position:relative;display:flex;gap:«d2»;padding:«d3»;margin-top:«d14»;background:var(--j-fill);border-radius:999px;box-shadow:inset 0 0 0 1px var(--j-tap)}
.vj-1-kc button{flex:1 1 0;min-width:0;height:«d48»;border-radius:999px;font:600 «s13»/1 var(--fs)!important;color:var(--j-t2)!important;white-space:nowrap;overflow:hidden;text-overflow:clip}
.vj-1-kc button.x{flex-grow:1.4}
.vj-1-kc button.on{background:var(--j-sf)!important;box-shadow:inset 0 0 0 «d2» var(--j-t1);color:var(--j-t1)!important;font-weight:800!important}
.vj-1-km{right:0;top:calc(100% + «d4»)}
.vj-1-kc.two{flex-wrap:wrap;border-radius:«d26»;row-gap:«d2»}
.vj-1-kc.two button{flex:1 1 calc(25% - «d2»)}
.vj-1-kc.two button.x{flex-grow:1}
.vj-1-help{font-size:«s12»;color:var(--j-t3);line-height:«l16»;margin-top:«d6»}
.vj-1-wc{position:absolute;left:«d280»;right:0;top:0;bottom:0;overflow:hidden}
.vj-1-wc .vj-1-top{top:0}
.vj-1-wc .vj-1-osc{top:«d64»;padding:«d8» «d28» «d96»}
.vj-1-wc .vj-1-ocv{width:«d192»}

/* 표 · 단추 줄 */
.vj-1-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.vj-1-btns button{font:500 11px/1 var(--fs);padding:6px 10px;border-radius:12px;border:1px solid var(--ln,#ccc);background:none;cursor:pointer;color:inherit}
.vj-1-btns button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}
""")


# ═══════════════════════════ 공통 ═══════════════════════════
def fig(body, dark=True, cls="", label="", sub="", tag=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vj-1{' ' + cls if cls else ''}", label=label, sub=sub, tag=tag)


def wfig(body, dark=True, cls="", label="", sub="", w=640, h=540):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h)
    return f.replace('class="pf wide"', f'class="pf wide v4 v4g-ink vj-1{" " + cls if cls else ""}"', 1)


def btns(*items):
    return '<div class="vj-1-btns">' + "".join(items) + "</div>"


def with_btns(f, *items):
    return f.replace("</figcaption>", btns(*items) + "</figcaption>", 1)


def pill(label, kind="", icon=None, cls="", attrs="", wd=False, fr=False):
    """육각 알약 48dp. 겉 단추(포커스 고리 · 누르는 자리) + 키트 알약 그림. kind: pr(주) · ""(보조) · dg(위험)."""
    i = ic(icon, 18, 1.6) if icon else ""
    k = " ".join(x for x in ("v4-pill", kind) if x)
    c = " ".join(x for x in ("vj-1-pb", "wd" if wd else "", "vj-1-fr" if fr else "", cls) if x)
    return f'<button type="button" class="{c}" {attrs}><span class="{k}"><span>{i}{label}</span></span></button>'


def ib(icon, label, attrs="", cls="", size=22):
    return f'<button type="button" class="vj-1-ib{" " + cls if cls else ""}" aria-label="{label}" {attrs}>{ic(icon, size, 1.6)}</button>'


def jtop(title, small="", lead="menu", lead_label="사이드 패널 열기", right="", style=""):
    ld = ib(lead, lead_label) if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    st = f' style="{style}"' if style else ""
    return f'<div class="vj-1-top"{st}>{ld}<span class="vj-1-tt">{sm}<b>{title}</b></span>{right}</div>'


def num(n, key=""):
    k = f' data-cnt="{key}"' if key else ""
    return f'<span class="vj-1-n"{k}>{n}</span>'


def r(title, sub="", icon=None, end="", cls="", attrs="", chev=False):
    ico = f'<span class="ico">{ic(icon, 22, 1.5)}</span>' if icon else ""
    sb = f"<i>{sub}</i>" if sub else ""
    en = f'<span class="end">{end}</span>' if end else ""
    cv = f'<span class="chv">{ic("chevr", 18, 1.6)}</span>' if chev else ""
    return f'<div class="vj-1-r{" " + cls if cls else ""}" {attrs}>{ico}<span class="tx"><b>{title}</b>{sb}</span>{en}{cv}</div>'


def menu(rows_html, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="vj-1-mn {cls}"{st} role="menu">{rows_html}</div>'


def dim(cls="", attrs=""):
    return f'<div class="vj-1-dim {cls}" {attrs}></div>'


def sheet_head(small, title):
    return f'<div class="vj-1-shd"><small>{small}</small><b>{title}</b></div>'


def field(label, placeholder="", value="", focus=False, ac=False, dd=False, attrs=""):
    cls = "vj-1-in" + (" on" if focus else "") + (" ac" if ac else "")
    lb = f'<span class="lb">{label}</span>' if (focus or value) else ""
    if value:
        body = f'<span class="grow">{value}</span>'
    elif focus:
        body = f'<span class="cur"></span><span class="ph0 grow">{placeholder}</span>'
    else:
        body = f'<span class="ph0 grow">{label}</span>'
    d = f'{ic("chev", 20, 1.6)}' if dd else ""
    return f'<div class="{cls}" {attrs}>{lb}{body}{d}</div>'


def dialog(title, body, cancel="취소", ok="삭제", kind="dg"):
    return ('<div class="vj-1-dlg" role="alertdialog">' + band(title, sm=True)
            + f'<p>{body}</p><div class="vj-1-acts">{pill(cancel)}{pill(ok, kind)}</div></div>')


def tag_f130(f):
    return f.replace('class="pf ', 'class="pf vj-1-f130 ', 1)


def pitem(title, icon, on=False, trail=""):
    tr = f'<span class="tr">{trail}</span>' if trail else ""
    return (f'<div class="vj-1-pi{" on" if on else ""}" role="tab" aria-selected="{"true" if on else "false"}" tabindex="0">'
            f'<span class="ico">{ic(icon, 22, 1.5)}</span><span class="tx">{title}</span>{tr}</div>')


def lib_panel(cur="서재", perm=False, active=5, fav=4):
    """앱 LibraryPanel(ProjectPanel.kt) — 반대 색 띠 · Civilight + 짧은 금 선 → 사무소 · 서재 · 즐겨찾기 · 조사 수첩 → 구분선 → 기밀 서고 → 빈 칸 → 웹에 연결 · 설정."""
    def p(t, i, tr=""):
        return pitem(t, i, on=(t == cur), trail=tr)
    inner = ('<div class="nm">Civilight</div><div class="ln"></div>'
             + p("사무소", "hour") + p("서재", "book", f"진행 중 {active}") + p("즐겨찾기", "vj-1-staro", str(fav)) + p("조사 수첩", "vj-1-books")
             + "<hr>" + p("기밀 서고", "lock") + '<span class="vj-1-sp"></span>' + p("웹에 연결", "vj-1-qr") + p("설정", "set"))
    cls = "vj-1-band vj-1-perm w300" if perm else "vj-1-band vj-1-drw"
    return f'<div class="{cls}">{inner}</div>'


# ═══════════════════════════ 사무소 ═══════════════════════════
PROJ = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:41", "palace", 3, 12, "#8FB2F2"),
        ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 23:12", "archive", 2, 9, "#C2AE98"),
        ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#BDB6CF"),
        ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "11월 30일", "lab", 1, 7, "#8F72E6")]
N = len(PROJ)
HUES_HEX = ["#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6"]
RECENT_CH = [("2장 · 연회 다음 날", "3장 · 동쪽 회랑", "1장 · 연회"), ("2장 · 감찰관의 장부", "1장 · 미결 서랍"),
             ("2장 · 봉인", "1장 · 회랑"), ("1장 · 녹는점",)]

with dm.ctx() as _m:
    _H = _m["home"]
    HUES = [_H._hue_of(c) for c in HUES_HEX]


def stage(k=0, lit=1, live=False, wide_=False, hmb=False):
    """앱 무대 원본. 기본 보기 = 현상 액자(HomeView.Frame) → 유리 카드 면(data-flip 1). hmb = 정지 그림 한 장(모래시계 면)."""
    hue = HUES[min(k, N - 1)] if lit else "1,1,1,0"
    tex = f"p{min(k, 4)}" if lit else "p4"
    cls = "lqst hm6 fb" + (" hmb" if hmb else "")
    ex = ' data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6"' if wide_ else ""
    bud = 230000 if wide_ else 160000
    fl = "" if (live or hmb) else f' data-flip="1" data-ta="{tex}" data-tb="{tex}" data-tm="0" data-ka="{1 if k >= 2 else 0}" data-kb="{1 if k >= 2 else 0}"'
    plus_on = not lit
    pst = ' style="opacity:1;transform:none"' if plus_on else ""
    card = "" if hmb else '<canvas class="cardcv" aria-hidden="true"></canvas>'
    return (f'<div class="{cls}" data-bud="{bud}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga" data-bgc="{STAGE}"{ex}{fl}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="현상 액자 무대 — 지금 프로젝트의 표지"></canvas>' + card
            + f'<button type="button" class="hmplus{" on" if plus_on else ""}" data-vj1="new" aria-label="새 프로젝트"{pst}>{ic("plus", 26, 1.6)}</button></div>')


def sw(inner):
    return (f'<div class="hmsw fbsw" tabindex="0" role="group" aria-roledescription="프로젝트 넘기기" '
            f'aria-label="{PROJ[0][0]}, {N + 1}개 가운데 1번째">{inner}</div>')


def hmt(k, show=False):
    if k < N:
        n, intro, meta = PROJ[k][0], PROJ[k][1], PROJ[k][2]
        tail = f"<small>{meta}</small>"
    else:
        n, intro = "새 프로젝트", "여기서 새 프로젝트를 시작해요"
        tail = "<small>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</small>"
    st = ' style="opacity:1"' if show else ""
    return (f'<div class="hmt" data-k="{k}" aria-hidden="{"false" if show else "true"}"{st}>'
            f'<b>{n}</b><span>{intro}</span>{tail}</div>')


def dots(k=None):
    out = [f'<i data-k="{i}" class="{"on" if i == k else ""}"></i>' for i in range(N)]
    out.append(f'<i class="pl{" on" if k == N else ""}" data-k="{N}">{ic("plus", 10, 2.2)}</i>')
    return '<div class="hmdots" aria-hidden="true">' + "".join(out) + "</div>"


def ctl(k, live=False):
    prev = f'<button type="button" class="vj-1-rd{" off" if k == 0 else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("vj-1-l", 22, 1.6)}</button>'
    nxt = f'<button type="button" class="vj-1-rd{" off" if k >= N else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 22, 1.6)}</button>'
    opn = pill("열기", "pr", icon="book", cls="vj-1-open", attrs='data-vj1="open"')
    new = pill("새 프로젝트", "pr", icon="plus", cls="vj-1-newb", attrs='data-vj1="new"')
    if live:
        mid = opn + new.replace('class="vj-1-pb', 'class="vj-1-hide vj-1-pb', 1)
    else:
        mid = opn if k < N else new
    return f'<div class="vj-1-ctl">{prev}{mid}{nxt}</div>'


def top_icons():
    return f'<div class="vj-1-tp">{ib("menu", "사이드 패널 열기")}{ib("book", "서재")}</div>'


def home_ui(k=0, live=False, empty_=False, icons=True):
    tp = top_icons() if icons else ""
    if empty_:
        bt = ('<div class="vj-1-bt"><div class="vj-1-emp"><b>사무소가 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div>'
              + pill("서재로", "pr", icon="book") + "</div>")
    else:
        texts = "".join(hmt(i, show=(i == k)) for i in range(N + 1)) if live else hmt(k, True)
        bt = f'<div class="vj-1-bt"><div class="hmts{"" if live else " st"}">{texts}</div>{ctl(k, live)}{dots(None if live else k)}</div>'
    return f'<div class="vj-1-ui">{tp}{bt}</div>'


def new_sheet(small="사무소", hidden=False, live=False, focus_btn=False):
    """새 프로젝트 시트(Library.kt 508–526) — 제목 칸 포커스 = 앱 primary(OutlinedTextField 기본), 2dp."""
    h = " vj-1-hide" if hidden else ""
    act = ' data-vj1="cancel"' if live else ""
    return (f'<div class="vj-1-dim vj-1-shdim{h}"{act}></div>'
            f'<div class="vj-1-sheet vj-1-sh{h}" role="dialog"><span class="hdl"></span>' + sheet_head(small, "새 프로젝트")
            + field("제목", "예: 유리등 항로", focus=not focus_btn) + field("한 줄 소개 (나중에 써도 돼요)", "이 이야기는…")
            + '<div class="vj-1-acts half">' + pill("취소", attrs=act) + pill("만들기", "pr", attrs=act, fr=focus_btn) + "</div></div>")


def arrange(hidden=False, open_row=None, removed=None, live=True):
    done = pill("완료", "pr", attrs='data-vj1="done"')
    tb = jtop("사무소 정리", lead="v4_x", lead_label="닫기", right=done)
    tb = tb.replace('aria-label="닫기"', 'aria-label="닫기" data-vj1="done"', 1)
    rows = ""
    for i, t in enumerate(PROJ):
        if removed is not None and i == removed:
            continue
        rows += (f'<div class="vj-1-r vj-1-arow" data-i="{i}"><span class="vj-1-gr">{ic("vj-1-grip", 20, 1)}</span>'
                 f'<span class="vj-1-mcv">{art(t[3], 40, 54)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<button type="button" class="vj-1-mo2" data-amo aria-label="「{t[0]}」 메뉴">{ic("v4_more", 22, 1.6)}</button></div>')
    cnt = N - (1 if removed is not None else 0)
    tail = f'<div class="vj-1-tail">{ic("plus", 18, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = ""
    if open_row is not None and not live:
        y = 50.6 + 37 + 38 + open_row * 60 + 50
        mn = menu(mrow("앞으로 옮기기", "vj-1-up", off=open_row == 0) + mrow("뒤로 옮기기", "vj-1-dn", off=open_row == N - 1)
                  + mrow("서재에서 보기", "book") + "<hr>" + mrow("즐겨찾기에서 빼기", "vj-1-staro"), style=f"top:{y:.0f}px")
    elif live:
        mn = menu("", cls="vj-1-amn")
    ts = toast("사무소에서 뺐어요", action=None, cls="vj-1-ats" + (" on" if removed is not None else ""))
    ts = ts.replace("</b>", "</b>" + pill("되돌리기", attrs='data-vj1="undo"'), 1)
    if not live and removed is None:
        ts = ""
    h = " vj-1-hide" if hidden else ""
    return (f'<div class="vj-1-ar v4-v{" vj-1-live" if live else ""}{h}">{tb}<div class="bd">'
            f'<div class="vj-1-tally">즐겨찾기 {num(cnt, "fav")}개</div>'
            '<div class="vj-1-hint">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
            f'<div class="vj-1-list">{rows}</div>{tail}</div>{mn}{ts}</div>')


def mrow(t, icon, off=False, dg=False, act=""):
    a = f'data-act="{act}"' if act else ""
    return r(t, icon=icon, cls=("off " if off else "") + ("dg" if dg else ""), attrs=a + ' role="menuitem"')




def hph(f, start=0):
    return f.replace('class="ph ', f'data-hmp="fb" data-start="{start}" data-face="1" class="ph hm vj-1-hph ', 1)


def home_live():
    trA = sw(stage(0, live=True)) + home_ui(0, live=True)
    trB = '<div class="v4-v vj-1-s">' + ov_inner() + "</div>"
    body = ('<div class="v4-v vj-1-s" style="background:#0A0A0C">'
            f'<div class="lqt tr-hmopen vj-1-lqt" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{trB}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            + new_sheet(hidden=True, live=True) + arrange(hidden=True) + "</div>")
    f = fig(body, cls="vj-1-h vj-1-hl",
            label="① 사무소 — 기본 (눌러 보기)",
            sub="무대 = 앱 효과 원본, 기본 보기 「현상 액자」(유리 카드에 표지) · 무대 먹 #0A0A0C(앱 StageInk). ‹ › 48dp 원(앱 그대로) · 「열기」 48dp 아이보리 육각 알약(앱 StageButton 48dp 자리) · 이름 24sp 세리프 · 소개 14sp → 12.7px · 날짜 12sp → 10.9px(115%). "
                "좌우로 끌기 · ‹ › = 넘기기(앱 320 / 420ms), 「열기」 = 앱 녹는 전환 1800ms(녹는 동안 누르면 3배 빨리), 끝 칸 「+」 · 「새 프로젝트」 → 시트, 무대를 0.5초 길게 = 사무소 정리. Tab 키로 옮기면 포커스 고리.")
    f = with_btns(f, '<button type="button" data-vj1b="back">개요에서 돌아가기(거꾸로 1500)</button>')
    return hph(f)


def home_sheet():
    body = '<div class="v4-v vj-1-s" style="background:#0A0A0C">' + sw(stage(N, lit=0)) + home_ui(N) + new_sheet(focus_btn=True) + "</div>"
    return fig(body, cls="vj-1-h", label="② 시트 — 끝 칸 → 「새 프로젝트」 (포커스 고리 보기)",
               sub="판 #191919 + 위 1px 테 #8c8c8c(앱 outline #606060은 판 위 2.8 : 1 → J 5.2 : 1). 제목 = 2단 머리(「사무소」 / 「새 프로젝트」 22sp). 입력칸 56dp · 글 16sp → 14.5px · 라벨 12sp → 10.9px. "
                   "취소 | 만들기 48dp 반반(앱 그대로) · 사이 8dp. 「만들기」에 키보드 포커스 고리: 육각 모양을 따라 2dp 고리 + 2dp 띄움. 앱 시트 오름 = M3 기본(근사 300ms 강조 감속), 덮개 .32 200ms.")


def home_arrange():
    body = '<div class="v4-v vj-1-s">' + arrange(open_row=0, live=False) + "</div>"
    return fig(body, cls="vj-1-h", label="③ 메뉴 — 사무소 정리 ⋮",
               sub="위 막대 = 바늘 ✕ 48dp · 「사무소 정리」 · 아이보리 「완료」. 부제 「즐겨찾기 4개」는 목록 위 큰 숫자 줄(같은 글). 줄 72dp(앱 RowH) · 손잡이 44 → 48dp(앱보다 커짐) · 표지 40×54dp(앱) · 제목 16sp → 14.5px · ⋮ 48dp. "
                   "메뉴 줄 48dp · 글 14sp → 12.7px · 첫 줄 「앞으로 옮기기」 끔 .38(앱 그대로).")


def home_removed():
    body = '<div class="v4-v vj-1-s">' + arrange(removed=2, live=False) + "</div>"
    return fig(body, cls="vj-1-h", label="④ 확인 창 자리 — 사무소는 알림 + 되돌리기",
               sub="사무소에는 확인 창이 없다 — 되돌릴 수 있어 묻지 않는다(HomeArrange.kt 142–143). 뺀 뒤 「즐겨찾기 3개」 · 줄 셋 · 괘선 사이 알림 56dp(글 14sp → 12.7px) + 「되돌리기」 48dp 알약. "
                   "앱 스낵바는 되돌리기를 보라 글로 그리지만 J는 4판 알약(테 3 : 1).")


def home_empty():
    body = '<div class="v4-v vj-1-s" style="background:#0A0A0C">' + sw(stage(N, lit=0)) + home_ui(empty_=True) + "</div>"
    return fig(body, cls="vj-1-h", label="⑤ 빈 상태 — 즐겨찾기가 없는 사무소",
               sub="빛 꺼진 무대 가운데 「+」 64dp(앱 그대로) · 세리프 22sp 「사무소가 비어 있어요」 · 안내 14sp → 12.7px · 「서재로」 48dp. ‹ › · 점 줄 없음. 그림을 더하지 않았다.")


def home_light():
    tb = jtop("사무소", right=ib("book", "서재"))
    st = '<div class="vj-1-in-st">' + sw(stage(1)) + home_ui(1, icons=False) + "</div>"
    body = '<div class="v4-v vj-1-s">' + tb + st + "</div>"
    return fig(body, dark=False, cls="vj-1-h", label="⑥ 밝게 — 「무대 안」 배치",
               sub="앱은 밝은 테마에서도 무대가 먹이다(StageInk). 테마를 따르는 곳은 「무대 안」 배치의 위 막대뿐 — #f9f9f9 + 아래 1px #d9d9d9, ≡ · 「사무소」 20sp · 서재 48dp. 무대 아래 글 · 단추는 어둡게와 같다.")


def home_wide():
    k = 0
    n, intro, d, _cv, ch, wk, _c = PROJ[k]
    rc = "".join(f'<div class="rc"><span class="vj-1-dia">{c}</span></div>' for c in RECENT_CH[k])
    js = "".join(f'<div class="js{" on" if i == k else ""}"><i style="background:{p[6]}"></i>{p[0]}</div>' for i, p in enumerate(PROJ))
    summ = (f'<div class="vj-1-sum">{ib("book", "서재", cls="lib")}<b>{n}</b><span>{intro}</span>'
            f'<small>{d} · 원고 {ch}장 · 위키 {wk}</small><div class="sl">최근에 쓴 곳</div>{rc}'
            f'<div class="op">{pill("열기", "pr", icon="book")}</div><div class="sl">프로젝트 바로 가기</div>{js}</div>')
    area = (f'<div class="vj-1-warea"><button type="button" class="vj-1-rd off" aria-label="이전 프로젝트">{ic("vj-1-l", 22, 1.6)}</button>'
            f'<div class="vj-1-h">{dots(k)}</div><button type="button" class="vj-1-rd" aria-label="다음 프로젝트">{ic("chevr", 22, 1.6)}</button></div>')
    body = ('<div class="v4-v vj-1-s" style="background:#0A0A0C">' + lib_panel(cur="사무소", perm=True)
            + sw(stage(k, wide_=True)) + area + summ + "</div>")
    return wfig(body, cls="vj-1-h vj-1-w", label="⑦ 펼친 화면(폴드8 안쪽, 840dp = 640px · 0.762px / dp)",
                sub="앱 그대로 패널이 늘 보인다(반대 색 띠 · 지금 「사무소」 = 보라 막대 + 면 + 굵게). 무대 아래 ‹ 점 › 48dp(= 36.6px). 오른쪽 요약 판: 이름 22sp · 소개 · 날짜 · 원고 N장 · 위키 N · 「최근에 쓴 곳」 줄 48dp · 「열기」 · 「프로젝트 바로 가기」 줄 48dp(지금 = 굵게 + 점 둘레 고리). "
                    "판 뒤 흐림은 앱 설정. 115%에서는 바로 가기 넷이 다 보이고, 130%에서는 하나만 보인다(판을 굴림 · 검토 표).")


def home_f130():
    body = '<div class="v4-v vj-1-s" style="background:#0A0A0C">' + sw(stage(1)) + home_ui(1) + "</div>"
    return tag_f130(fig(body, cls="vj-1-h", label="⑧ 글꼴 130% — 시스템 글꼴 1.3 × J 1.15",
                        sub="dp는 그대로, 글만 커짐: 이름 24sp → 24.6px(2줄까지) · 소개 14sp → 16.5px(2줄까지) · 날짜 → 14.2px · 「열기」 15sp → 17.7px. 글 상자는 96dp에서 위로 자란다 — 이름 한 줄이면 액자와 떨어져 있고, 이름이 두 줄이면 액자 아래 끝에 닿는다(검토 표)."))


def home_rm():
    trA = sw(stage(0)) + home_ui(0)
    trB = '<div class="v4-v vj-1-s">' + ov_inner() + "</div>"
    body = (f'<div class="v4-v vj-1-s" style="background:#0A0A0C"><div class="vj-1-xf" style="opacity:1">{trA}</div>'
            f'<div class="vj-1-xf">{trB}</div></div>')
    f = fig(body, cls="vj-1-h", label="⑨ 동작 줄이기 — 「열기」가 150ms 교차 페이드일 때(75ms 지점)",
            sub="앱: 동작 줄이기면 큰 연출이 꺼져(Fx.kt 86–89) 무대는 멈춘 그림 — 기울기 · 누름 반응 없음(모래시계 보기는 모래 반쯤, HourglassStage.kt 61). 「열기」 녹는 전환 1800ms는 150ms 교차 페이드(Motion.kt 10 · HomeMelt.kt 112), 넘기기 글은 150 교차 페이드(Home.kt 644). "
                "그림: 멈춘 현상 액자 위로 개요가 반쯤 겹친 순간. 아래 단추는 페이지 전체를 동작 줄이기로 바꿔 ①의 실제 무대 · 「열기」가 어떻게 바뀌는지 눌러 볼 수 있게 한다.")
    return with_btns(f, '<button type="button" data-vj1rm aria-pressed="false">페이지 동작 줄이기 켜기</button>')


# ═══════════════════════════ 서재 ═══════════════════════════
RECENT = "p1"
BOOKS = [
    {"id": "p1", "t": "은빛 궁전의 밤", "k": "palace", "d": "오늘 9:41", "fav": True, "arch": False},
    {"id": "p2", "t": "왕립 감찰원 기록", "k": "archive", "d": "어제 23:12", "fav": True, "arch": False},
    {"id": "p3", "t": "동쪽 회랑의 편지", "k": "letters", "d": "12월 14일", "fav": True, "arch": False},
    {"id": "p4", "t": "실버리움 연구 노트", "k": "lab", "d": "11월 30일", "fav": True, "arch": False},
    {"id": "p5", "t": "회색 탑의 겨울", "k": "silver", "d": "11월 21일", "fav": False, "arch": False},
    {"id": "p6", "t": "유리 정원 초고", "k": "cabinet", "d": "10월 2일", "fav": False, "arch": True},
]


def cover(kind, w, h, cls=""):
    return f'<span class="vj-1-cv{" " + cls if cls else ""}">{art(kind, w, h)}</span>'


def book(b, w=104, h=138):
    st = f'<span class="vj-1-st">{ic("vj-1-starf", 13, 1.2)}</span>' if b["fav"] else ""
    return (f'<div class="vj-1-bk" data-id="{b["id"]}">{cover(b["k"], w, h)}'
            f'<div class="vj-1-cp">{st}<span class="vj-1-tl">{b["t"]}</span></div>'
            f'<div class="vj-1-dl"><i>{b["d"]}</i><button type="button" class="vj-1-mo" data-mo aria-label="「{b["t"]}」 메뉴">{ic("v4_more", 20, 1.6)}</button></div></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def lib_hero(pillar=False):
    cv = cover("palace", 140, 186, "big") if pillar else cover("palace", 96, 128)
    if not pillar:
        cv = cv.replace('class="vj-1-cv"', 'class="vj-1-cv" style="width:calc(var(--u)*96);height:calc(var(--u)*128)"', 1)
    return ('<div class="vj-1-hero" data-hero tabindex="0" role="button"><div class="vj-1-r1">' + cv
            + '<div class="vj-1-inf"><span class="vj-1-lb">이어 쓰기</span><span class="vj-1-t">은빛 궁전의 밤</span>'
              '<span class="vj-1-ch"><span class="vj-1-dot"></span>2장 · 연회 다음 날</span>'
              '<span class="vj-1-me">오늘 9:41 · 원고 3장 · 위키 12</span></div></div>'
              '<div class="vj-1-q"><div><b>에드먼드 그레이</b>식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>'
            + pill("이어 쓰기", "pr", icon="vj-1-note", wd=True) + "</div>")


def lib_head(tab=0, active=5, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="vj-1-hd"><h3>{t}</h3><button type="button" class="vj-1-ac" data-tab>{a}{ic("chevr", 18, 1.6)}</button></div>'


def lib_top():
    return jtop("서재", small="CIVILIGHT", lead="menu", lead_label="서재 패널 열기", right=ib("vj-1-fopen", "파일 열기"))


def lib_counts(a=5, rr=1):
    return f'<div class="vj-1-tally">진행 중 {num(a, "act")}보관 {num(rr, "arc")}</div>'


def library_body(tab=0, extra="", live=False):
    return ('<div class="v4-v vj-1-s' + (' vj-1-live' if live else '') + '">' + lib_top()
            + '<div class="vj-1-lsc">' + lib_counts() + lib_hero() + lib_head(tab) + f'<div class="vj-1-shelf">{shelf_books(tab)}</div></div>'
            + pill("새 프로젝트", "pr", icon="plus", cls="vj-1-fab", attrs='data-vj1="lnew"') + extra + "</div>")


def lib_menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(mrow("즐겨찾기 해제" if fav else "즐겨찾기에 추가", "vj-1-starf" if fav else "vj-1-staro", act="fav"))
    rows.append(mrow("이름 · 소개 수정", "vj-1-edit", act="ren"))
    rows.append(mrow("파일로 내보내기", "vj-1-export", act="exp"))
    if not archived:
        rows.append(mrow("보관", "vj-1-arch", act="arc"))
    else:
        rows.append(mrow("되돌리기", "vj-1-unarch", act="res"))
        rows.append(mrow("삭제", "vj-1-del", dg=True, act="del"))
    return "".join(rows)


def lib_toast():
    t = toast("「동쪽 회랑의 편지」를 보관했어요", cls="vj-1-lts")
    return t.replace("</b>", "</b>" + pill("되돌리기", attrs='data-vj1="lundo"'), 1)


def lib_live():
    extra = menu("", cls="vj-1-lmn") + lib_toast() + new_sheet(small="서재", hidden=True, live=True)
    return fig(library_body(0, extra, live=True), cls="vj-1-l vj-1-llive",
               label="① 서재 — 기본 (눌러 보기)",
               sub="2단 머리 「CIVILIGHT」 / 「서재」(앱의 글자표 · 큰 제목을 한 줄로) · ≡ · 파일 열기 48dp. 「진행 중 5 · 보관 1」 = 큰 숫자(1단 글색). 이어 쓰기 카드: 표지 96×128dp · 「이어 쓰기」 12sp 라일락 · 제목 20sp · 장 줄 14sp → 12.7px · 인용 3줄 · 단추 48dp. "
                   "책 104dp 폭: 별 · 제목 13sp → 11.8px 두 줄 · 날짜 줄 끝 ⋮ 48dp. ⋮ 또는 표지를 길게 = 메뉴, 「보관」 → 괘선 알림 + 되돌리기, 「보관 1 ›」 → 보관 책장, 「새 프로젝트」 → 시트.")


def lib_sheet():
    return fig(library_body(0, dim() + new_sheet(small="서재")), cls="vj-1-l", label="② 시트 — 「새 프로젝트」",
               sub="사무소 ②와 같은 시트(위 줄만 「서재」). 제목 칸 포커스 = 앱 primary #eeeeee 2dp + 라벨이 테에 얹힘(M3 OutlinedTextField). 덮개 = 검정 .32(앱). "
                   "동작 줄이기: 앱 CvMotion은 0, 시트는 M3 기본이라 시스템 「애니메이션 삭제」를 따른다.")


def lib_menu():
    b = BOOKS[2]
    mn = menu(lib_menu_rows(fav=True), style="left:calc(var(--u)*134);bottom:calc(var(--u)*100)")
    return fig(library_body(0, mn), cls="vj-1-l", label="③ 메뉴 — 책 ⋮",
               sub=f"「{b['t']}」의 ⋮ 48dp를 누르면 표지 옆에 판 메뉴(폭 200dp 이상 · 줄 48dp · 글 14sp → 12.7px · 아이콘 24dp). 별 아이콘 = 앱 금 #C2AE98. 순서 · 글은 앱 그대로(Library.kt 455–480). 메뉴 150ms 표준(근사 — M3 기본).")


def lib_delete():
    d = dialog("「유리 정원 초고」를 삭제할까요?",
               "프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.", ok="영구 삭제")
    return fig(library_body(1, dim() + d), cls="vj-1-l", label="④ 확인 창 — 보관 책 「삭제」 → 영구 삭제",
               sub="판 #191919 + 1px 테 #8c8c8c · 제목 = 남청 붓질 띠(이 변형에서 띠는 확인 창 제목에만) 24sp · 본문 14sp → 12.7px · 줄 높이 21sp → 19.1px. "
                   "단추 자리 앱 그대로(오른쪽 아래 「취소」 · 「영구 삭제」), 위험 = 붉은 글 #F2B8B5(칠하지 않음). 창 300 강조 감속 · 닫힘 150(근사).")


def lib_empty():
    acts = '<div class="vj-1-acts">' + pill("새 프로젝트", "pr", wd=True) + pill("예시 세계 만들기", wd=True) + "</div>"
    body = ('<div class="v4-v vj-1-s">' + lib_top() + '<div class="vj-1-first"><div class="vj-1-empty"><b>첫 세계를 만들어 보세요</b>'
            '<p>프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.\n'
            '처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.</p>'
            + acts + "</div></div></div>")
    return fig(body, cls="vj-1-l", label="⑤ 빈 상태 — 첫 실행",
               sub="앱 EmptyState 그대로: 제목 20sp + 글 14sp → 12.7px, 그림 없음(4판 키트의 아이콘을 쓰지 않음). 두 단추 48dp 전체 폭 · 사이 8dp. 떠 있는 「새 프로젝트」는 앱처럼 없다.")


def lib_light():
    return fig(library_body(0), dark=False, cls="vj-1-l", label="⑥ 밝게",
               sub="바탕 #f9f9f9 · 카드 #fcfcfc. J가 올린 색(칸 면 #f0f0f0 위 기준): 2단 글 #646464 → #4d4d4d(5.2 → 7.4 : 1) · 3단 #6F727A → #62656d(4.2 → 5.1 : 1) · 누르는 테 #bbbbbb → #7a7a7a(1.7 → 3.8 : 1). "
                   "주 알약 = 먹 #202020 + 흰 글. 「이어 쓰기」 라벨 라일락 #6E6491(4.7 : 1 — 3단 기준 통과, 그대로). 별 = 앱 금 #76685A.")


def lib_drawer():
    return fig(library_body(0, dim() + lib_panel()), cls="vj-1-l", label="⑦ 서재 패널 — 지금 = 막대 + 면 + 굵게",
               sub="앱 ProjectPanel 그대로: 반대 색 띠(어둡게 = 밝은 띠 #eeeeee) · 「Civilight」 22sp + 짧은 금 선 · 줄 48dp · 글 16sp → 14.5px. 지금 「서재」 = 3dp 보라 막대 + 면 #D7D5E4 + 보라 아이콘 + 굵게(색 + 모양). "
                   "J가 올린 것: 끝 글 「진행 중 5」 onBandVariant(onBand 68%) → J onBand 85% #585858 → #323232(띠 위 6.1 → 11.1 : 1, 지금 면 위 4.9 → 8.9 : 1). 패널 300 강조 감속 · 덮개 200.")


def lib_wide():
    order = sorted([b for b in BOOKS if not b["arch"] and b["id"] != RECENT], key=lambda b: not b["fav"])
    grid = "".join(book(b, 120, 160) for b in order)
    pil = ('<div class="vj-1-pil"><div class="vj-1-ph">' + ib("menu", "서재 패널 열기") + '<span class="vj-1-tt"><small>CIVILIGHT</small><b>서재</b></span></div>'
           + lib_counts() + lib_hero(pillar=True) + "</div>")
    rc = ('<div class="vj-1-rc2"><div style="display:flex;justify-content:flex-end;padding:calc(var(--u)*6) calc(var(--u)*4) 0 0">' + ib("vj-1-fopen", "파일 열기") + "</div>"
          + lib_head(0) + f'<div class="vj-1-grid">{grid}</div></div>')
    body = '<div class="v4-v vj-1-s">' + pil + rc + pill("새 프로젝트", "pr", icon="plus", cls="vj-1-fab") + "</div>"
    return wfig(body, cls="vj-1-l", label="⑧ 펼친 화면 — 이어 쓰기 기둥 · 책 격자",
                sub="앱 그대로(Library.kt 332–362): 서재는 펼친 화면에서도 패널을 덮개로 연다(≡). 왼쪽 기둥 300dp = 2단 머리 · 큰 숫자 · 이어 쓰기(표지 · 인용 4줄), 오른쪽 = 파일 열기 · 구역 머리 · 표지 격자(최소 112dp, 840dp에서 3열 · 사이 20dp). "
                    "48dp = 36.6px(펼친 틀). 책 약 139dp 폭에서도 ⋮은 날짜 줄.")


def lib_f130():
    return tag_f130(fig(library_body(0), cls="vj-1-l", label="⑨ 글꼴 130% — 시스템 글꼴 1.3 × J 1.15",
                        sub="위 막대 64dp 안에 2단 머리(12sp → 14.2px · 20sp → 20.5px)가 들어가는지 · 이어 쓰기 카드 · 책 제목 두 줄 · 날짜 + ⋮ 줄. 무엇이 잘리고 몇 줄 보이는지는 검토 표."))


# ═══════════════════════════ 개요 ═══════════════════════════
CATS = [
    ("원고", "장 3 · 블록 48", "vj-1-note", True),
    ("인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "1개 · 왕립 감찰원", "shield", True),
    ("장소", "2곳 · 동쪽 회랑, 식기장", "pin", True),
    ("용어", "1개 · 실버리움", "book", True),
    ("사건", "1개 · 은 식기 도난", "hour", True),
    ("물건", "아직 없음", "vj-1-gem", True),
    ("추리 보드", "노드 6 · 연결 4", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH = ("보관한 문서", "2개 · 장 · 위키 문서", "vj-1-box", True)
CATS_EMPTY = [(c[0], "아직 없음" if c[0] not in ("추리 보드", "분류 추가") else c[1], c[2], c[3]) for c in CATS if c[0] != "물건"]
CATS_EMPTY = [(t, "문서 사이의 관계를 한눈에 봐요" if t == "추리 보드" else s, i, ch) for t, s, i, ch in CATS_EMPTY]
ARCH_EMPTY = ("보관한 문서", "없음 · 보관한 장 · 위키 문서가 여기 모여요", "vj-1-box", True)
CHAPTERS = [("1", "연회", False), ("2", "연회 다음 날", True), ("3", "동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]


def crow(t, s, icon, chev=True):
    cv = f'<span class="chv">{ic("chevr", 22, 1.6)}</span>' if chev else ""
    return (f'<div class="vj-1-cr" role="button" tabindex="0"><span class="ib2">{ic(icon, 20, 1.5)}</span>'
            f'<span class="tx"><b>{t}</b><i>{s}</i></span>{cv}</div>')


def cats_html(cols=1, rows=None, arch=None):
    rs = [crow(*c) for c in (rows or CATS)]
    a = crow(*(arch or ARCH))
    if cols == 2:
        return f'<div class="vj-1-g2">{"".join(rs)}</div><div class="vj-1-gap"></div><div class="vj-1-g2">{a}<span></span></div>'
    return "".join(rs) + '<div class="vj-1-gap"></div>' + a


def ov_top(lead="menu", name="은빛 궁전의 밤"):
    sv = f'<span class="vj-1-save">{ic("check", 14, 1.8)}저장됨</span>'
    return jtop(name, small="서재", lead=lead, lead_label="프로젝트 패널 열기", right=sv)


def ov_header(wide_=False, name="은빛 궁전의 밤", intro="연회 다음 날 아침, 은 식기 넷이 사라졌다.", kind="palace"):
    w = 192 if wide_ else 112
    lcls = "l" + (" ph0" if intro == "한 줄 소개 쓰기" else "")
    return ('<div class="vj-1-ohd">'
            f'<div class="vj-1-ocv" role="button" tabindex="0" aria-label="표지 고르기">{art(kind, w, int(w * 9 / 16))}</div>'
            f'<div class="vj-1-ott"><div class="t">{name}</div><div class="{lcls}">{intro}</div></div></div>')


def find_field():
    return f'<div class="vj-1-find">{ic("search", 20, 1.5)}<span>이 프로젝트 검색 · 이름 · 본문</span></div>'


def ov_cont(wide_=False, empty_=False):
    if empty_:
        return ('<div class="vj-1-oct"><div class="k vj-1-dia">원고가 비어 있어요</div>'
                + pill("첫 장 쓰기", "pr", icon="vj-1-note", wd=True) + "</div>")
    if wide_:
        return ('<div class="vj-1-oct w"><div class="bd"><div class="k vj-1-dia">이어 쓰기 · 2장 · 연회 다음 날</div>'
                '<div class="bd2">마거릿 인 「아침에 열어 보니 식기장이 비어 있었어요.」<br>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div></div>'
                + pill("이어 쓰기", "pr", icon="vj-1-note") + "</div>")
    return ('<div class="vj-1-oct"><div class="k vj-1-dia">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="bd2">리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div>'
            + pill("이어 쓰기", "pr", icon="vj-1-note", wd=True) + "</div>")


def ov_fab(live=False, style=""):
    a = 'data-vj1="onew"' if live else ""
    if style:
        a += f' style="{style}"'
    return pill("새 문서", "pr", icon="plus", cls="vj-1-fab", attrs=a)


def ov_inner(extra="", body=None, live=False):
    b = body if body is not None else (ov_header() + find_field() + ov_cont() + cats_html())
    return ov_top() + f'<div class="vj-1-osc">{b}</div>' + ov_fab(live=live) + extra


def ov_body(extra="", body=None, live=False):
    return '<div class="v4-v vj-1-s' + (' vj-1-live' if live else '') + '">' + ov_inner(extra, body=body, live=live) + "</div>"


KIND = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"), ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def doc_sheet_html(sel="person", hidden=False, two=False):
    """새 문서 시트(core/ui NewDocSheet.kt) — 종류 = KindCapsule 구성, 입력 포커스 = 앱 보라(accentTextFieldColors)."""
    kinds = "".join(f'<button type="button" role="tab" aria-selected="{"true" if k == sel else "false"}" class="{"x " if k == "more" else ""}{"on" if k == sel else ""}" data-k="{k}">{n}</button>'
                    for k, n in KIND)
    km = menu(mrow("물건", "vj-1-gem", act="item") + "<hr>" + mrow("분류 추가", "plus", act="add"), cls="vj-1-km vj-1-hide")
    name = ('<div class="vj-1-in on ac" data-f="name"><span class="lb" data-t="nl">이름</span><span class="cur"></span>'
            '<span class="ph0 grow" data-t="np">인물 이름</span></div>')
    sub = f'<div data-f="sub">{field("한 줄 설명 (선택)", value="")}</div>'.replace('<span class="ph0 grow">한 줄 설명 (선택)</span>',
                                                                                  '<span class="ph0 grow" data-t="sp">한 줄 설명 (선택)</span>', 1)
    aff = ('<div data-f="aff"><div class="vj-1-in"><span class="lb" data-t="al">소속 (선택)</span><span class="grow" data-t="av">없음</span>'
           + ic("chev", 20, 1.6) + '</div><div class="vj-1-help vj-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    acts = '<div class="vj-1-acts half">' + pill("취소", attrs='data-vj1="oclose"') + pill("만들기", "pr", cls="vj-1-off", attrs='data-mk data-vj1="oclose"') + "</div>"
    h = " vj-1-hide" if hidden else ""
    return (f'<div class="vj-1-sheet vj-1-ns{h}" role="dialog"><span class="hdl"></span>' + sheet_head("은빛 궁전의 밤", "새 문서")
            + f'<div class="vj-1-kc{" two" if two else ""}" role="tablist">{kinds}{km}</div>' + name + sub + aff + acts + "</div>")


def ov_main():
    extra = dim("vj-1-odim vj-1-hide", 'data-vj1="oclose"') + doc_sheet_html(hidden=True)
    return fig(ov_body(extra=extra, live=True), cls="vj-1-o vj-1-olive",
               label="① 개요 — 기본 (눌러 보기)",
               sub="2단 머리(「서재」 / 프로젝트 이름 20sp) + 「저장됨」 · 표지 112dp 16:9 · 제목 26sp · 소개 16sp → 14.5px · 찾기 칸 52dp · 이어 쓰기 판(◆ 라벨 14sp · 블록 한 줄 · 단추 48dp) · 분류 줄 60dp 이상(제목 16sp → 14.5px · 보조 12sp → 10.9px). "
                   "「새 문서」 → 시트(종류 칸을 눌러 보기 — 칸이 바뀐다, 「기타 ▾」 = 메뉴).")


def ov_sheet():
    return fig(ov_body(extra=dim() + doc_sheet_html()), cls="vj-1-o", label="② 시트 — 「새 문서」",
               sub="종류 칸 = 앱 KindCapsule 구성 그대로(한 줄 · 칸 고르게 · 「기타 ▾」 1.4배 · 글 13sp 한 줄). J: 칸 높이 40dp → 48dp(앱보다 커짐 — 폭은 한 줄 여덟 칸이라 앱과 같은 약 40dp, ⑩ 참고) · 바깥 테 #808080 · 고른 칸 = 면 + 2dp 테 + 굵게 800(앱은 면 + 1dp outline #606060 — 테가 2.5 : 1). "
                   "이름 칸 포커스 = 앱 보라 2dp. 이름이 비면 「만들기」 끔 .38(앱 그대로).")


def project_panel(perm=False):
    items = [("vj-1-dash", "개요", True, ""), ("vj-1-note", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("vj-1-staro", "즐겨찾기", False, "2")]
    it = "".join(pitem(n, i, on=on, trail=tr) for i, n, on, tr in items)
    ch = "".join(f'<div class="vj-1-pd"><em>{a}</em><span class="t">{b}</span>{"<span class=vj-1-dot></span>" if w else ""}</div>' for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="vj-1-pd"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="vj-1-sq"><span aria-label="서재" role="button">{ic("book", 22, 1.5)}</span><span aria-label="프로젝트 설정" role="button">{ic("set", 22, 1.5)}</span>'
          f'<span class="mk" aria-label="즐겨찾기 해제 (지금 켜짐)" role="button">{ic("vj-1-starf", 22, 1.5)}</span></div>')
    srch = f'<div class="vj-1-psr">{ic("search", 20, 1.5)}<span>이 프로젝트 검색</span></div>'
    cls = "vj-1-band vj-1-perm" if perm else "vj-1-band vj-1-drw"
    return (f'<div class="{cls}"><div class="nm">은빛 궁전의 밤</div><div class="ln"></div>' + sq + srch + it
            + f'<div class="vj-1-ps"><div class="vj-1-pl">장</div>{ch}<div class="vj-1-pl">최근 위키 문서</div>{dc}</div>'
            + pitem("앱 설정", "vj-1-tune") + "</div>")


def ov_panel():
    return fig(ov_body(extra=dim() + project_panel()), cls="vj-1-o", label="③ 메뉴 — ≡ 프로젝트 패널",
               sub="앱 ProjectPanel 구성 그대로: 이름 22sp + 금 선 · 둥근 네모 셋 48dp(테 = onBand 16% → J onBand 50% #808080, 1.4 → 3.4 : 1) · 「이 프로젝트 검색」 52dp · 개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 2(줄 48dp · 지금 = 막대 + 면 + 굵게) · 「장」(번호 금 · 쓰는 중 구슬) · 「최근 위키 문서」 · 「앱 설정」.")


def ov_delete():
    body = '<div style="margin-top:-8px">' + cats_html(rows=CATS[5:]) + "</div>"
    d = dialog("「물건」 분류를 삭제할까요?", "비어 있는 분류라 이름과 아이콘만 삭제돼요.")
    err = toast(f'{ic("vj-1-warn", 20, 1.6)}문서가 있는 분류는 삭제할 수 없어요', cls="vj-1-err vj-1-oerr vj-1-hide")
    f = fig(ov_body(extra=dim("vj-1-odd") + d.replace('class="vj-1-dlg"', 'class="vj-1-dlg vj-1-odlg"', 1) + err, body=body), cls="vj-1-o vj-1-odel",
            label="④ 확인 창 — 분류 삭제 · 지울 수 없을 때(단추로 바꿔 보기)",
            sub="사용자 분류 「물건」을 길게 → 분류 편집 › 분류 삭제 → 이 창(Overview.kt 684–687). 띠 제목 24sp · 본문 14sp → 12.7px · 「삭제」 붉은 글. "
                "문서가 있는 분류면 알림 — 오류 = 색 + ⚠ + 글(J: 앱 스낵바는 글만, 아이콘 · 붉은 글을 더함).")
    return with_btns(f, '<button type="button" data-od="dlg" aria-pressed="true">확인 창</button>',
                     '<button type="button" data-od="err" aria-pressed="false">지울 수 없을 때</button>')


def ov_empty():
    body = (ov_header(name="새 프로젝트", intro="한 줄 소개 쓰기", kind="silver") + find_field() + ov_cont(empty_=True)
            + cats_html(rows=CATS_EMPTY, arch=ARCH_EMPTY))
    ts = toast("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요")
    ts = ts.replace("</b>", "</b>" + pill("즐겨찾기"), 1)
    inner = ov_top(name="새 프로젝트") + f'<div class="vj-1-osc">{body}</div>' + ov_fab() + ts
    return fig('<div class="v4-v vj-1-s">' + inner + "</div>", cls="vj-1-o", label="⑤ 빈 상태 — 막 만든 프로젝트",
               sub="앱 그대로: 빈 소개 = 2단 글 + 점선 밑줄 「한 줄 소개 쓰기」, 이어 쓰기 자리 = ◆ 「원고가 비어 있어요」 + 「첫 장 쓰기」, 분류 = 「아직 없음」. 처음 열 때 괘선 알림 + 「즐겨찾기」(Overview.kt 181). 알림 글이 115%라 두 줄로 접힌다.")


def ov_light():
    extra = dim("vj-1-odim vj-1-hide", 'data-vj1="oclose"') + doc_sheet_html(hidden=True)
    return fig(ov_body(extra=extra, live=True), dark=False, cls="vj-1-o vj-1-olive", label="⑥ 밝게 (눌러 보기)",
               sub="#f9f9f9 · 판 #fcfcfc · 찾기 칸 #f0f0f0 · 2단 #4d4d4d · 3단 #62656d · 누르는 테 #7a7a7a(J 값). 주 알약 = 먹. 「새 문서」 → 시트 · 종류 칸 고름 = #fcfcfc 면 + 2dp 먹 테 + 굵게 · 포커스 = 보라 #4B3AA6.")


def ov_wide():
    content = ('<div class="vj-1-wc">' + ov_top(lead=None)
               + '<div class="vj-1-osc">' + ov_header(True) + find_field() + ov_cont(True) + cats_html(2) + "</div>"
               + ov_fab() + "</div>")
    body = '<div class="v4-v vj-1-s">' + project_panel(perm=True) + content + "</div>"
    return wfig(body, cls="vj-1-o", label="⑦ 펼친 화면 — 패널 늘 보임 + 두 칸 격자",
                sub="앱 그대로 넓은 화면에선 프로젝트 패널이 늘 보이고 ≡가 없다. 표지 192dp · 이어 쓰기 = 글 왼쪽 · 단추 오른쪽 · 블록 두 줄 · 분류 두 칸 격자. 48dp = 36.6px.")


def ov_f130():
    return tag_f130(fig(ov_body(), cls="vj-1-o", label="⑧ 글꼴 130% — 개요",
                        sub="위 막대 2단 머리 · 「저장됨」 · 제목 26sp → 26.7px · 소개 · 찾기 칸 안내 · 분류 줄 보조 글. 줄바꿈 · 말줄임 · 보이는 줄 수는 검토 표."))


def ov_two():
    return fig(ov_body(extra=dim() + doc_sheet_html(two=True)), cls="vj-1-o", label="⑩ 정해 주실 것 — 종류 칸 두 줄 4 + 4 (흐름 변경)",
               sub="앱 구성(한 줄 여덟 칸)으로는 칸 폭이 앱과 같은 40dp(31px)라 48dp 높이만 맞춘다(②). 이 그림은 J가 폭까지 48dp를 넘기려면 필요한 배치 — 칸 폭 약 85dp · 높이 48dp, 시트가 50dp 높아진다. "
                   "같은 칸 · 같은 순서 · 같은 글, 줄만 둘. 앱 KindCapsule 구성을 바꾸는 것이라 확인이 필요하다.")


def ov_f130_sheet():
    return tag_f130(fig(ov_body(extra=dim() + doc_sheet_html()), cls="vj-1-o", label="⑨ 글꼴 130% — 「새 문서」 시트 · 종류 칸",
                        sub="종류 칸 여덟 칸이 한 줄에 남는지(앱 = 한 줄 · softWrap 없음 — 넘치면 잘림), 2단 머리 · 입력칸 라벨 · 단추 글. 결과는 검토 표."))


# ═══════════════════════════ 눌러 보기 JS ═══════════════════════════
MI = {k: ic(k, 22, 1.5) for k in ("vj-1-up", "vj-1-dn", "book", "vj-1-staro", "vj-1-starf", "vj-1-edit", "vj-1-export", "vj-1-arch", "vj-1-unarch", "vj-1-del")}
BK = {b["id"]: book(b) for b in BOOKS}

JS = ("<script>(()=>{\nconst MI=" + json.dumps(MI, ensure_ascii=False) + ",BKH=" + json.dumps(BK, ensure_ascii=False)
      + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",RECENT='" + RECENT + "',N=" + str(N) + ";\n" + r"""
const rm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
const view=cv=>{const l=L();return l&&cv?l.views.find(x=>x.el===cv):null;};
const kick=()=>{const l=L();if(l)l.freeze('.vj-1-nil',null);};
// 내 녹는 전환 보기만 — 묶음의 data-lq2 「tr:hmopen」 단추가 함께 돌리지 않게 id를 바꿔 둠
const own=()=>{document.querySelectorAll('.vj-1-lqt canvas.lqo').forEach(cv=>{const v=view(cv);if(v&&v.id&&!String(v.id).startsWith('vj-1:'))v.id='vj-1:'+v.id;});};
setTimeout(own,600);setTimeout(own,2000);
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
const li=(a,t,i,cls='')=>`<div class="vj-1-r ${cls}" data-act="${a}" role="menuitem"><span class="ico">${MI[i]}</span><span class="tx"><b>${t}</b></span></div>`;
const place=(mn,host,el,below=true)=>{const k=host.getBoundingClientRect().width/host.offsetWidth||1,h=host.getBoundingClientRect(),e=el.getBoundingClientRect();
  mn.style.top='0px';mn.style.left='auto';const mh=mn.offsetHeight,mw=mn.offsetWidth;let top=(e.bottom-h.top)/k-4;if(top+mh>host.offsetHeight-8)top=(e.top-h.top)/k-mh+4;
  let left=(e.right-h.left)/k-mw;left=Math.max(8,Math.min(left,host.offsetWidth-mw-8));mn.style.top=Math.max(30,top)+'px';mn.style.left=left+'px';mn.style.right='auto';};
// ── 사무소 ① ──
const melt=(ph,back)=>{const cv=ph.querySelector('.vj-1-lqt canvas.lqo'),v=view(cv);if(!v)return;own();const m=v.an&&v.an.m,at=m?(m.rev?1-Math.min(1,(performance.now()-m.t0)/m.dur):Math.min(1,(performance.now()-m.t0)/m.dur)):(v.t||0);if(back&&at<.5)return;if(!back&&at>.5){v.an={};v.t=0;}v.freeze=null;
  if(rm()){const h=ph.querySelector('.vj-1-lqt');h.style.transition='opacity 150ms linear';h.style.opacity='0';setTimeout(()=>{v.an={m:{t0:-1e9,dur:1,rev:!!back}};v.dirty=true;kick();h.style.opacity='1';},150);return;}
  const d=back?1500:1800;v.an={m:{t0:performance.now(),dur:d,rev:!!back}};v.dirty=true;kick();setTimeout(()=>{v.dirty=true;kick();},d+60);};
document.querySelectorAll('[data-vj1b=back]').forEach(b=>b.addEventListener('click',()=>{const ph=b.closest('figure').querySelector('.ph');if(ph)melt(ph,true);}));
document.querySelectorAll('.ph.vj-1-hph').forEach(ph=>{
  const sw=ph.querySelector('.hmsw');
  const cur=()=>{const t=ph.querySelector('.hmt[aria-hidden="false"]');return t?+t.dataset.k:0;};
  let last=-1;const sync=()=>{const k=cur();if(k===last)return;last=k;
    ph.querySelectorAll('.trA [data-hm=prev]').forEach(b=>b.classList.toggle('off',k===0));
    ph.querySelectorAll('.trA [data-hm=next]').forEach(b=>b.classList.toggle('off',k>=N));
    ph.querySelectorAll('.vj-1-open').forEach(b=>b.classList.toggle('vj-1-hide',k>=N));
    ph.querySelectorAll('.vj-1-newb').forEach(b=>b.classList.toggle('vj-1-hide',k<N));};
  ph.querySelectorAll('.hmt').forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));sync();
  const sh=ph.querySelector('.vj-1-sh'),shd=ph.querySelector('.vj-1-shdim'),ar=ph.querySelector('.vj-1-ar');
  const sheet=on=>{sh.classList.toggle('vj-1-hide',!on);shd.classList.toggle('vj-1-hide',!on);if(on)setTimeout(()=>{const f=sh.querySelector('.vj-1-pb');if(f)f.focus({preventScroll:true});},30);};
  ph.addEventListener('click',e=>{const b=e.target.closest('[data-vj1]');if(!b)return;const a=b.dataset.vj1;
    if(a==='new')sheet(true);else if(a==='cancel')sheet(false);else if(a==='done')ar.classList.add('vj-1-hide');
    else if(a==='open'){if(cur()<N)melt(ph,false);}});
  let lp=null,x0=0,y0=0;
  sw.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;x0=e.clientX;y0=e.clientY;clearTimeout(lp);lp=setTimeout(()=>{lp=null;ar.classList.remove('vj-1-hide');},500);});
  sw.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-x0,e.clientY-y0)>8){clearTimeout(lp);lp=null;}});
  ['pointerup','pointercancel'].forEach(t=>sw.addEventListener(t,()=>{clearTimeout(lp);lp=null;}));
});
document.querySelectorAll('.vj-1-ar.vj-1-live').forEach(ar=>{
  const list=ar.querySelector('.vj-1-list'),mn=ar.querySelector('.vj-1-amn'),ts=ar.querySelector('.vj-1-ats'),cnt=ar.querySelector('[data-cnt=fav]');
  let open=null,undo=null,tt=null;const rows=()=>[...list.querySelectorAll('.vj-1-arow')];
  const close=()=>{mn.classList.remove('on');open=null;};
  ar.addEventListener('click',e=>{
    const mo=e.target.closest('[data-amo]'),a=e.target.closest('[data-act]'),u=e.target.closest('[data-vj1=undo]');
    if(a&&open){const r=open,v=a.dataset.act,rs=rows(),i=rs.indexOf(r);close();
      if(v==='up'&&i>0)list.insertBefore(r,rs[i-1]);else if(v==='dn'&&i<rs.length-1)rs[i+1].after(r);
      else if(v==='rm'){undo={r,next:r.nextElementSibling};r.remove();cnt.textContent=rows().length;ts.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},6000);}
      return;}
    if(u&&undo){undo.next?list.insertBefore(undo.r,undo.next):list.appendChild(undo.r);cnt.textContent=rows().length;undo=null;ts.classList.remove('on');return;}
    if(mo){const r=mo.closest('.vj-1-arow'),rs=rows(),i=rs.indexOf(r);open=r;
      mn.innerHTML=li('up','앞으로 옮기기','vj-1-up',i===0?'off':'')+li('dn','뒤로 옮기기','vj-1-dn',i===rs.length-1?'off':'')+li('lib','서재에서 보기','book')+'<hr>'+li('rm','즐겨찾기에서 빼기','vj-1-staro');
      mn.classList.add('on');place(mn,ar,mo);return;}
    if(mn.classList.contains('on'))close();
  });
});
// ── 서재 ① ──
document.querySelectorAll('.pf.vj-1-llive .ph').forEach(ph=>{
  const S=ph.querySelector('.vj-1-s'),sh=S.querySelector('.vj-1-shelf'),hd=S.querySelector('.vj-1-hd'),mn=S.querySelector('.vj-1-lmn'),ts=S.querySelector('.vj-1-lts'),
        ca=S.querySelector('[data-cnt=act]'),cr=S.querySelector('[data-cnt=arc]'),hero=S.querySelector('[data-hero]'),
        nsh=S.querySelector('.vj-1-sh'),nsd=S.querySelector('.vj-1-shdim');
  const bs=BOOKS.map(b=>({...b}));let tab=0,open=null,undo=null,tt=null;
  const bk=b=>{const t=document.createElement('template');t.innerHTML=BKH[b.id];const el=t.content.firstElementChild;
    const st=el.querySelector('.vj-1-st');if(st&&!b.fav)st.remove();
    if(b.fav&&!st){const s=document.createElement('template');s.innerHTML=BKH['p1'];const ss=s.content.querySelector('.vj-1-st');el.querySelector('.vj-1-cp').prepend(ss);}
    return el.outerHTML;};
  const render=()=>{const act=bs.filter(b=>!b.arch).sort((a,b)=>b.fav-a.fav),arc=bs.filter(b=>b.arch),recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';let list=tab?arc:act;if(!tab&&recent&&list.length>1)list=list.filter(b=>b.id!==RECENT);
    ca.textContent=act.length;cr.textContent=arc.length;
    hd.querySelector('h3').textContent=tab?'보관':'진행 중';hd.querySelector('[data-tab]').firstChild.textContent=tab?`진행 중 ${act.length}`:`보관 ${arc.length}`;
    sh.innerHTML=list.length?list.map(bk).join(''):(tab?'<div class="vj-1-lempty"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 보관으로 옮겨 둬요. 삭제하지 않고 치워 두는 곳이에요.</span></div>'
      :'<div class="vj-1-lempty"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 보관에서 되돌려요.</span></div>');};
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;ts.querySelector('.vj-1-pb').style.display=act?'':'none';ts.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},6000);};
  const showMenu=el=>{const b=bs.find(x=>x.id===el.dataset.id);open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'vj-1-starf':'vj-1-staro'))+li('ren','이름 · 소개 수정','vj-1-edit')+li('exp','파일로 내보내기','vj-1-export')
      +(b.arch?li('res','되돌리기','vj-1-unarch')+li('del','삭제','vj-1-del','dg'):li('arc','보관','vj-1-arch'));
    mn.querySelectorAll('[data-act=fav] .ico').forEach(x=>x.style.color='var(--j-mk)');
    mn.classList.add('on');place(mn,S,el.querySelector('.vj-1-cv'));};
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.vj-1-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.vj-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;}lp=null;
    const mo=e.target.closest('[data-mo]'),a=e.target.closest('[data-act]'),t=e.target.closest('[data-tab]'),u=e.target.closest('[data-vj1=lundo]'),q=e.target.closest('[data-vj1]');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.vj-1-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(q&&q.dataset.vj1==='lnew'){nsh.classList.remove('vj-1-hide');nsd.classList.remove('vj-1-hide');return;}
    if(q&&q.dataset.vj1==='cancel'){nsh.classList.add('vj-1-hide');nsd.classList.add('vj-1-hide');return;}
    if(t){tab=1-tab;render();return;}
  });
  render();
});
// ── 개요 ①⑥ — 새 문서 시트 · 종류 칸 ──
const K={ch:{nl:'장 제목',np:'비워 두면 「4장」',sub:0,aff:0,mk:1},person:{nl:'이름',np:'인물 이름',sp:'예: 견습 항해사',sub:1,aff:1,al:'소속 (선택)',av:'없음'},
 nation:{nl:'이름',np:'국가 이름',sp:'예: 등대로 이어진 북쪽 섬나라',sub:1,aff:0},faction:{nl:'이름',np:'세력 이름',sp:'예: 안개 속 항로를 파는 사람들',sub:1,aff:1,al:'속한 국가 (선택)',av:'선택할 국가 · 세력 문서가 아직 없어요',fh:1},
 place:{nl:'이름',np:'장소 이름',sp:'예: 북해 연합의 큰 항구',sub:1,aff:0},term:{nl:'이름',np:'용어 이름',sp:'예: 안개 속에서 들리는 목소리',sub:1,aff:0},
 event:{nl:'이름',np:'사건 이름',sp:'예: 겨울 내내 항구가 막힘',sub:1,aff:0},item:{nl:'이름',np:'물건 이름',sp:'한 줄 설명 (선택)',sub:1,aff:1,al:'소속 (선택)',av:'없음'}};
document.querySelectorAll('.vj-1-ns').forEach(sh=>{
  const menu=sh.querySelector('.vj-1-km'),more=sh.querySelector('.vj-1-kc [data-k=more]'),q=s=>sh.querySelector(s),t=n=>q('[data-t='+n+']'),f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];sh.querySelectorAll('.vj-1-kc>button').forEach(p=>{const on=p.dataset.k===k||(k==='item'&&p===more);p.classList.toggle('on',on);p.setAttribute('aria-selected',on);});
    more.textContent=(k==='item'?'물건':'기타')+' ▾';t('nl').textContent=c.nl;t('np').textContent=c.np;if(t('sp'))t('sp').textContent=c.sp||'한 줄 설명 (선택)';
    f('sub').classList.toggle('vj-1-hide',!c.sub);f('aff').classList.toggle('vj-1-hide',!c.aff);f('fh').classList.toggle('vj-1-hide',!c.fh);
    if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}q('[data-mk]').classList.toggle('vj-1-off',!c.mk);};
  sh.addEventListener('click',e=>{if(e.target.closest('[data-vj1]'))return;const p=e.target.closest('[data-k],[data-act]');if(!p){menu.classList.add('vj-1-hide');return;}
    const k=p.dataset.k||p.dataset.act;if(k==='more'){menu.classList.toggle('vj-1-hide');return;}menu.classList.add('vj-1-hide');if(k==='add')return;pick(k);});
});
document.querySelectorAll('.pf.vj-1-olive .ph').forEach(ph=>{const sh=ph.querySelector('.vj-1-ns'),d=ph.querySelector('.vj-1-odim');
  ph.addEventListener('click',e=>{const b=e.target.closest('[data-vj1]');if(!b)return;const a=b.dataset.vj1;
    if(a==='onew'){sh.classList.remove('vj-1-hide');d.classList.remove('vj-1-hide');}else if(a==='oclose'){sh.classList.add('vj-1-hide');d.classList.add('vj-1-hide');}});});
document.querySelectorAll('.pf.vj-1-odel').forEach(fg=>{fg.querySelectorAll('[data-od]').forEach(b=>b.addEventListener('click',()=>{const er=b.dataset.od==='err';
  fg.querySelector('.vj-1-odlg').classList.toggle('vj-1-hide',er);fg.querySelector('.vj-1-odd').classList.toggle('vj-1-hide',er);fg.querySelector('.vj-1-oerr').classList.toggle('vj-1-hide',!er);
  fg.querySelectorAll('[data-od]').forEach(x=>x.setAttribute('aria-pressed',x===b));}));});
document.querySelectorAll('[data-vj1rm]').forEach(b=>b.addEventListener('click',()=>{const on=!document.body.classList.contains('rm');document.body.classList.toggle('rm',on);
  document.querySelectorAll('[data-vj1rm]').forEach(x=>{x.setAttribute('aria-pressed',on);x.textContent=on?'페이지 동작 줄이기 끄기':'페이지 동작 줄이기 켜기';});
  const l=L();if(l)l.views.forEach(v=>{v.dirty=true;});kick();}));
})();</script>""")


# ═══════════════════════════ 표 ═══════════════════════════
def notes(ref, spec, review, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — J · 게임 근거 · 앱에서 그대로 둔 것</h3>'
            + ref_table(ref, head=("항목", "J", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))
            + '<h3 style="margin-top:18px">사양 — dp · sp · 대비(휴대폰 380dp = 300px ×0.79, 펼친 840dp = 640px ×0.762)</h3>'
            + ref_table(spec, head=("부품", "크기(dp) · 글(sp → J px)", "대비(앱 → J)", "상태 · 움직임"))
            + '<h3 style="margin-top:18px">검토 — 보이는 줄 · 130% 줄바꿈 · 커진 곳 · 답답함</h3>'
            + ref_table(review, head=("항목", "잰 값(앱 글 크기 / J 115% / 130%)", "판단", "비고")) + extra)


HOME_REF = [
    ("무대", "앱 효과 원본 · 기본 보기 현상 액자 · 먹 #0A0A0C", "—(앱 효과)", "현상 액자 · 기울기 · 빛 · 넘길 때 표지 섞임 · 녹는 전환 1800 / 1500(Home.kt · HomeMelt.kt)"),
    ("‹ ›", "48dp 원 + 1px 35% 흰 테(앱 그대로)", "—", "RoundIcon 48dp · 끝에서 흐림 .35(Home.kt 715–726)"),
    ("열기 · 새 프로젝트 · 서재로", "아이보리 육각 알약 48dp · 글 15sp → 13.6px 굵게", "육각 알약 — 뽑기 · 관찰 · 의뢰 · 확인 창 5", "StageButton 48dp 자리 · 글(Home.kt 730–742)"),
    ("이름 · 소개 · 날짜", "세리프 24sp(앱 크기) · 소개 14sp · 날짜 12sp → 115%", "—", "2줄 · 2줄 · 1줄, 96dp 글 상자(Home.kt 641–678)"),
    ("점 줄", "지금 = 긴 막대(모양) + 밝음(색)", "—", "PageDots · 끝 +(Home.kt 681)"),
    ("사무소 정리", "2단 머리 없이 「사무소 정리」 · 바늘 ✕ · 「즐겨찾기 4개」 큰 숫자 · 줄 72dp · ⋮ 48dp", "2단 머리 · 큰 숫자 · 바늘 ✕ — 5 · 7 · 3+", "제목 · 부제 · 닫기 · 완료 · 안내 · 끝 칸 · 메뉴 넷(HomeArrange.kt 156–199 · 344–347)"),
    ("알림", "괘선 사이 알림 56dp + 되돌리기 알약", "괘선 알림 — 4", "「사무소에서 뺐어요」 · 되돌리기(HomeArrange.kt 142–143)"),
    ("펼친 화면", "패널 · 무대 · 요약 판 줄 48dp", "—", "HomeWide 구성 · 최근에 쓴 곳 · 바로 가기(Home.kt 752–870)"),
]
HOME_SPEC = [
    ("‹ › 원", "48 × 48dp · 아이콘 22dp", "테 35% 흰 #606061 / 무대 3.1 : 1(앱 그대로, 통과)", "흐림 .35 · 넘기기 420 표준"),
    ("「열기」 알약", "48dp · 좌우 24dp · 아이콘 18dp", "#0A0A0C / #F3F1EC 17.5 : 1", "눌림 = 밝기 .88 · 포커스 = 육각 고리 2dp + 2dp"),
    ("이름 / 소개 / 날짜", "24sp → 19px / 14sp → 12.7px / 12sp → 10.9px", "#F3F1EC 17.5 · #D2CFC8 12.7 · #A9A59D 8.1 : 1(앱 그대로, 모두 통과)", "동작 줄이기 = 150 교차 페이드(Home.kt 644)"),
    ("글 상자", "96dp 이상(앱 heightIn) · 줄 사이 4dp", "—", "—"),
    ("점", "6dp · 지금 18 × 6dp · 사이 6dp · 끝 + 10dp", "지금 #F3F1EC / 나머지 40%", "—"),
    ("정리 줄", "72dp · 손잡이 48dp(앱 44dp) · 표지 40 × 54dp · ⋮ 48dp · 제목 16sp → 14.5px", "판 #191919 · 테 #3a3a3a(장식) · ⋮ #b4b4b4", "끌기 160(앱)"),
    ("메뉴", "폭 ≥ 200dp · 줄 48dp · 글 14sp → 12.7px · 아이콘 24dp", "테 #606060 → #8c8c8c(판 위 2.8 → 5.2 : 1)", "끔 .38 · 150 근사"),
    ("알림", "56dp · 글 14sp → 12.7px · 되돌리기 알약 48dp", "#eeeeee 16.3 : 1", "괘선 #8c8c8c"),
    ("시트", "입력 56dp · 라벨 12sp → 10.9px · 글 16sp → 14.5px · 단추 48dp 반반", "입력 테 #606060 → #8c8c8c(판 위 2.8 → 5.2 : 1) · 포커스 primary 2dp", "덮개 .32 200 / 150"),
]
HOME_REVIEW = [
    ("잰 방법", "브라우저에서 같은 마크업의 글 배율만 바꿔 잼: 앱 = 1 · J = 1.15 · 앱 130% = 1.3 · J 130% = 1.495(제목 1 / 1 / 1.3 / 1.3). 폰 틀 620px 높이", "—", "dp 크기는 네 경우 모두 같음"),
    ("보이는 줄 — 사무소 정리", "줄 4개 + 끝 칸 모두 보임: 앱 / J / 앱130 / J130 = 4 / 4 / 4 / 4. 끝 칸 아래 끝 421 / 445 / 453 / 464px", "같음", "줄 높이 72dp 고정 — 안내 문장만 1 → 2줄"),
    ("무대 글 상자 — 이름 한 줄", "글 상자 위 끝 460 / 460 / 460 / 455px(높이 76 / 76 / 76 / 82px)", "통과", "96dp 최소 높이 안에서 자람 — 액자와 떨어져 있음"),
    ("무대 글 상자 — 이름 두 줄 + 소개 두 줄", "위 끝 436 / 429 / 407 / 398px(높이 101 / 108 / 129 / 138px)", "주의", "J130은 앱보다 38px 위로 — 액자 아래 끝을 덮음(눈으로 확인, 시험용 긴 이름). 앱130도 29px 덮음"),
    ("130% 줄바꿈 · 잘림", "「열기」 · 「서재로」 · 「새 프로젝트」 알약 글 넘침 0 · 정리 화면 위 막대 한 줄 · 보조 글 말줄임 4줄(앱에서도 말줄임)", "통과", "알약 글 15sp → 17.7px"),
    ("누르는 자리 · 사이", "38px(48dp) 미만 0개 · 이웃한 누르는 것 사이 8dp 미만 0곳 — 9장 모두", "통과", "‹ › · 「+」 · 알약 · ⋮ · 메뉴 줄 · 손잡이(44 → 48dp) · 요약 판 줄"),
    ("앱보다 커진 곳", "글(115%) · 정리 손잡이 44 → 48dp. ‹ › · 「열기」 · 「+」 · 정리 ⋮은 앱도 48 / 64dp", "—", "—"),
    ("최소 글", "10px 미만 0(가장 작은 글 10.5px = 펼친 틀의 12sp · 상태 막대 시각)", "통과", "휴대폰 12sp = 10.9px"),
    ("펼친 화면 — 요약 판", "다 보이는 「최근에 쓴 곳」 3 / 3 / 3 / 3 · 「바로 가기」 4 / 4 / 2 / 1", "주의", "130%에서 바로 가기는 판을 굴려야 보임 — 앱도 판이 verticalScroll"),
    ("답답함 · 난잡함", "장식 종류: 알약 · 점 줄 · 큰 숫자(정리) = 3. 금 0 · 남청 0 · 보라 1(펼친 패널 지금 막대)", "통과", "무대 빛 색은 앱 효과 그대로"),
    ("동작 줄이기", "페이지 동작 줄이기에서 「열기」 = 150ms 교차 페이드, 돌아오기도 같음(눌러 확인)", "그대로", "Motion.kt 10 · HomeMelt.kt 112"),
]

LIB_REF = [
    ("위 막대", "≡ · 2단 머리 「CIVILIGHT」(12sp) / 「서재」(20sp) · 파일 열기 48dp", "2단 머리 — 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 5", "≡ · 글자표 · 파일 열기(Library.kt 270–284)"),
    ("진행 중 · 보관 수", "큰 가는 숫자 26sp, 1단 글색(금 아님)", "큰 숫자 — 7", "「진행 중 N · 보관 M」 12sp(LibraryShelf.kt 112)"),
    ("이어 쓰기 카드", "판 #191919 + 1px 가는 선 · 표지 96×128dp · 인용 왼쪽 금 선", "짙은 행 · 판 — 3", "라벨 · 제목 · 장 줄 · 메타 · 인용 · 단추(LibraryShelf.kt 290–330)"),
    ("구역 머리", "「진행 중」 20sp + 「보관 1 ›」 48dp", "—(띠는 확인 창에만)", "자리 바꾸기(Library.kt 213–214)"),
    ("책 한 칸", "104dp · 제목 13sp → 11.8px 두 줄 · 날짜 줄 끝 ⋮ 48dp", "—", "표지 3:4 · 별 · 제목 두 줄 · 날짜(LibraryShelf.kt 195–245) — ⋮ 자리만 바꿈"),
    ("메뉴", "판 + 테 #8c8c8c · 줄 48dp · 삭제 붉은 글", "판 — 설정 행 · 확인 창 3+", "순서 · 글 · 금 별(Library.kt 455–480)"),
    ("확인 창", "남청 붓질 띠 제목 · 붉은 글 알약 오른쪽 아래", "붓질 띠 — 확인 창 · 도움말 창 · 의뢰 상세 5", "글 · 단추 자리(Library.kt 397–402 · Common.kt 70–97)"),
    ("떠 있는 단추", "아이보리 육각 알약 56dp", "육각 알약 5", "ExtendedFAB 56dp · 프로젝트가 있을 때만(Library.kt 258)"),
    ("서재 패널", "앱 그대로(반대 색 띠 · 막대 + 면 + 굵게) · 폭 300dp", "—", "덮개 패널 · 펼친 화면에서도 덮개(Root.kt 287–332 · ProjectPanel.kt 281–330)"),
    ("첫 실행", "앱 EmptyState(제목 + 글) · 두 단추", "—(그림 없음)", "Library.kt 422–434"),
]
LIB_SPEC = [
    ("2단 머리", "64dp · 위 줄 12sp → 10.9px / 제목 20sp → 15.8px · 아이콘 48dp", "위 줄 #ADB0B7 8.7 : 1(앱 meta, 통과)", "—"),
    ("큰 숫자", "26sp → 23.6px 세리프 300 · 단위 12sp", "#eeeeee 16.3 : 1", "값은 누른 순간 바뀜"),
    ("이어 쓰기", "안쪽 16dp · 라벨 12sp 굵게 · 제목 20sp · 장 14sp 600 · 메타 12sp · 인용 14sp 3줄 · 단추 48dp", "라벨 #BDB6CF 9.0 : 1 / 밝게 #6E6491 5.3 : 1(3단 기준 통과, 앱 그대로)", "—"),
    ("책", "104 × 138dp · 제목 13sp → 11.8px · 날짜 12sp → 10.9px · ⋮ 48dp(앱 28dp)", "표지 테 #8c8c8c / 밝게 #7a7a7a", "길게 450ms = 메뉴"),
    ("메뉴 줄", "48dp · 글 14sp → 12.7px · 아이콘 24dp", "테 #606060 → #8c8c8c(2.8 → 5.2 : 1)", "150 근사"),
    ("확인 창", "좌우 24dp · 안쪽 24 / 20dp · 제목 24sp · 본문 14sp / 줄 21sp", "본문 #b4b4b4 8.5 : 1 · 「영구 삭제」 #F2B8B5 10.3 : 1 / 밝게 #B3261E 6.4 : 1(앱 그대로)", "300 / 150 근사"),
    ("떠 있는 단추", "56dp · 좌우 26dp", "#111111 / #F4F1EA 16.7 : 1", "—"),
    ("패널 줄", "48dp · 글 16sp → 14.5px · 끝 글 12sp", "끝 글 onBand 68% → 85%: #585858 → #323232(지금 면 위 4.9 → 8.9 : 1) / 밝게 #b6b6b6 → #dbdbdb(5.7 → 8.3 : 1)", "300 강조 감속"),
    ("밝게 글", "—", "칸 면 #f0f0f0 위: 2단 #646464 → #4d4d4d(5.2 → 7.4) · 3단 #6F727A → #62656d(4.2 → 5.1) · 누르는 테 #bbbbbb → #7a7a7a(1.7 → 3.8)", "—"),
]
LIB_REVIEW = [
    ("보이는 줄 — 휴대폰 ①", "책 표지 위 끝 404 / 415 / 432 / 457px · 책 칸 아래 끝 585 / 601 / 613 / 653px(폰 620) · 이어 쓰기 카드 243 / 251 / 265 / 286px", "주의", "J는 앱보다 16px 내려가도 책 한 줄이 다 보임. 앱130은 2px, J130은 33px 잘림 — 굴리면 보임"),
    ("130% 줄바꿈 · 잘림", "말줄임 앱 / J / 앱130 / J130 = 0 / 0 / 4 / 7곳. 130%의 넷 = 책 날짜(⋮ 옆, 「어제 23:12」 → 「어제 2…」), J130은 + 인용 3줄 끝 · 책 제목 둘째 줄 끝 둘", "주의", "날짜 잘림은 ⋮을 날짜 줄로 옮긴 값 — 앱은 날짜가 칸 폭을 다 씀. 위 막대 2단 머리는 64dp 안에 들어감"),
    ("누르는 자리 · 사이", "38px 미만 0개 · 사이 8dp 미만 0곳 — 책 ⋮도 48dp, ⋮ 끝과 옆 책 사이 8dp(책 사이 14 → 18dp)", "통과", "앱 ⋮ 28dp(22px)"),
    ("앱보다 커진 곳", "책 ⋮ 28 → 48dp(자리도 날짜 줄로) · 메뉴 · 입력 테 색 · 밝게 2 · 3단 글 · 누르는 테 · 패널 끝 글 · 패널 네모 테 색", "—", "흐름 변경: ⋮ 자리"),
    ("최소 글", "10px 미만 0(가장 작은 글 10.5px = 펼친 틀의 12sp)", "통과", "휴대폰 날짜 10.9px"),
    ("펼친 화면", "책 4권(2줄) 다 보임 — 앱 / J / 앱130 / J130 모두 4 / 4 · 이어 쓰기 기둥 인용 4줄", "통과", "앱 그대로 패널은 덮개(≡)"),
    ("답답함 · 난잡함", "장식: 2단 머리 · 큰 숫자 · 알약 = 3(띠는 확인 창 1). 금: 별 4 · 쓰는 중 점 1 · 인용 선 1(모두 앱 표식) · 남청 0(확인 창 띠 1) · 보라 0(패널 막대 1)", "통과", "—"),
]

OV_REF = [
    ("위 막대", "≡ · 2단 머리 「서재」 / 프로젝트 이름 20sp · 저장됨", "2단 머리 — 5", "≡ · 이름 · 저장 상태(Overview.kt 193–197)"),
    ("머리", "표지 112dp 16:9 · 제목 26sp · 소개 16sp → 14.5px", "—", "그 자리에서 고치기 · 빈 소개 「한 줄 소개 쓰기」(Overview.kt 345–375)"),
    ("찾기", "채운 칸 52dp · 테 없음", "—", "SearchField · 안내 글(Overview.kt 248)"),
    ("이어 쓰기", "판 + ◆ 라벨 · 블록 1줄(펼침 2줄) · 알약 48dp", "◆ — 조사 · 일정 · 확률 창 · 의뢰 4", "라벨 · 블록 · 단추 · 빈 원고(Overview.kt 486–545)"),
    ("분류 줄", "앱 CatRow 그대로(60dp · 아이콘 칸 36dp · 아래 가는 선), 글 115%", "—", "원고 · 분류 · 추리 보드 · 분류 추가 · 보관한 문서 · 보조 글(Overview.kt 595–728 · Common.kt 143)"),
    ("새 문서 시트 · 종류 칸", "KindCapsule 구성 · 48dp · 고른 칸 면 + 2dp 테 + 굵게", "고른 것 표시 — 탭 줄 지금 칸 3", "한 줄 · 칸 고르게 · 「기타 ▾」 1.4배 · 13sp · softWrap 없음(NewDocSheet.kt 340–410)"),
    ("입력 포커스", "앱 보라 2dp", "—", "accentTextFieldColors"),
    ("확인 창", "남청 붓질 띠 제목 · 붉은 글", "붓질 띠 5", "글 · 단추(Overview.kt 684–687)"),
    ("오류 알림", "괘선 알림 + ⚠ + 붉은 글", "괘선 알림 4", "「문서가 있는 분류는 삭제할 수 없어요」(Overview.kt 687)"),
    ("패널", "앱 ProjectPanel 구성", "—", "ProjectPanel.kt"),
]
OV_SPEC = [
    ("찾기 칸", "52dp · 글 16sp → 14.5px · 아이콘 20dp", "안내 #ADB0B7 / #222222 7.3 : 1 · 밝게 #62656d / #f0f0f0 5.1 : 1", "포커스 = 커서만(앱)"),
    ("분류 줄", "60dp 이상 · 안쪽 8 / 4dp · 아이콘 칸 36dp · 제목 16sp → 14.5px · 보조 12sp → 10.9px · › 24dp", "보조 #b4b4b4 9.1 : 1 / 밝게 #4d4d4d 8.0 : 1", "눌림 = 면 10%"),
    ("이어 쓰기 판", "안쪽 16dp · 라벨 14sp 600 · 블록 14sp · 단추 48dp", "라벨 2단 7 : 1 이상", "—"),
    ("종류 칸", "높이 48dp(앱 40dp) · 폭 약 40dp(앱과 같음) · 바깥 안쪽 3dp · 칸 사이 2dp · 글 13sp → 11.8px 600(고름 800)", "바깥 테 #8c8c8c / 칸 면 #222222 4.7 : 1 · 밝게 #7a7a7a / #f0f0f0 3.8 : 1 / 고른 칸 2dp #eeeeee(앱 1dp #606060 2.5 : 1)", "즉시(앱)"),
    ("입력칸", "56dp · 라벨 12sp · 글 16sp", "테 #8c8c8c / 밝게 #7a7a7a · 포커스 보라 #C4B8F4 / #4B3AA6 2dp", "—"),
    ("확인 창", "제목 24sp · 본문 14sp · 단추 48dp", "「삭제」 #F2B8B5 / 밝게 #B3261E(앱 그대로)", "300 / 150 근사"),
    ("오류 알림", "56dp · ⚠ 20dp · 글 14sp 붉은 색", "#F2B8B5 11 : 1 / #B3261E 6.2 : 1(앱 그대로)", "—"),
    ("패널", "덮개 300dp · 펼친 화면 280dp · 줄 48dp · 둥근 네모 48dp · 찾기 막대 52dp", "둥근 네모 · 찾기 막대 테 onBand 16 · 22% → 50%: #808080(1.4 → 3.4 : 1) / 밝게 #8e8e8e(1.7 → 5.0 : 1)", "300 강조 감속"),
]
OV_REVIEW = [
    ("보이는 줄 — 분류 목록(휴대폰)", "「새 문서」 단추 위로 다 보이는 분류 줄 4 / 4 / 3 / 3 · 화면 안 5 / 5 / 4 / 3. 첫 분류 줄 y 344 / 355 / 366 / 380px", "주의", "J는 앱과 같은 줄 수, J130은 앱130보다 1줄 적음"),
    ("보이는 줄 — 펼친 화면", "다 보이는 분류 칸 10 / 8 / 8 / 6(11칸 중)", "주의", "J가 앱보다 2칸 적음 — 115%로 줄이 60dp 최소보다 커짐"),
    ("130% 줄바꿈 · 잘림", "말줄임 4곳: 찾기 칸 안내 · 이어 쓰기 블록 · 「인물」 보조 글 · 「분류 추가」 보조 글. 위 막대 2단 머리 · 「저장됨」 · 제목 26sp 한 줄", "주의", "찾기 칸 안내가 「이 프로젝트 검색 · 이름 · …」로 잘림"),
    ("종류 칸 130%", "여덟 칸 한 줄 유지 · 칸 폭 31px(약 40dp)에 글 15.4px 두 글자 → 칸 사이 여백 거의 0, 「기타 ▾」 끝이 잘림", "깨짐", "⑩ 두 줄 안이면 칸 약 85 × 48dp, 130%에서도 여유"),
    ("누르는 자리 · 사이", "38px 미만 = 종류 칸 8개(폭 31px · 높이 38px), 그 밖 0. 사이 8dp 미만 0곳(종류 칸끼리 2dp는 앱 그대로 한 덩이 캡슐)", "주의", "높이만 48dp, 폭은 앱과 같음 — 정해 주실 것(⑩)"),
    ("앱보다 커진 곳", "종류 칸 높이 40 → 48dp · 고른 칸 2dp 테 · 둥근 네모 테 색 · 입력 테 색 · 밝게 글 색 · 오류 알림 ⚠", "—", "—"),
    ("최소 글", "10px 미만 0(가장 작은 글 10.5px = 펼친 틀의 12sp)", "통과", "—"),
    ("목록 줄 높이 — 읽은 방법", "글 줄 높이(line-height)는 × 1.15, 줄 최소 높이(분류 60 · 정리 72 · 메뉴 · 패널 48dp)는 앱 dp 그대로. 글이 최소 높이를 넘는 곳만 늘어남 — 분류 줄 앱 / J / 앱130 / J130 = 47.4 / 50.0 / 54.7 / 60.9px, 정리 줄은 네 경우 모두 59px", "—", "줄을 일부러 더 키우지 않음 — 보이는 줄 수를 지키려고"),
    ("답답함 · 난잡함", "장식: 2단 머리 · ◆ · 알약 = 3(띠는 확인 창 1). 금 0(본문) · 남청 0 · 보라: 시트 포커스 1 · 패널 막대 1", "통과", "분류 줄은 앱 모양 그대로라 장식이 늘지 않음"),
]

SECTIONS = [
    {"id": "vj-home", "nav": "사무소", "title": "사무소 — 무대는 앱 그대로, 글과 단추를 또렷하게",
     "lede": "무대는 앱 효과 원본(기본 보기 「현상 액자」 · 먹 #0A0A0C)이고 「열기」는 앱 녹는 전환 그대로다. 사무소는 앱이 이미 ‹ › · 「열기」 · 「+」를 48 / 64dp로 그려서 J가 키운 것은 글(115%)과 정리 화면 정도다. "
             "모든 크기는 dp · sp로 계산했고(휴대폰 ×0.79), ⑧은 같은 마크업에 글만 시스템 1.3배를 더 얹었다. 구성 · 글 · 순서는 Home.kt · HomeArrange.kt 그대로. ①은 눌러 볼 수 있다.",
     "items": [home_live(), home_sheet(), home_arrange(), home_removed(), home_empty(), home_light(), home_wide(), home_f130(), home_rm()],
     "notes": notes(HOME_REF, HOME_SPEC, HOME_REVIEW,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 「열기」 · 「새 프로젝트」 · 「서재로」 = 앱의 둥근 흰 단추 자리에 아이보리 육각 알약(4판 문법). ② 사무소 정리 부제 「즐겨찾기 N개」를 목록 위 큰 숫자 줄로. '
                    '③ 알림의 「되돌리기」를 알약으로. ④ 시트 제목 위 줄 「사무소」. ⑤ 펼친 화면 바로 가기 지금 항목 = 굵게 + 점 둘레 고리(앱은 굵게만).</p>')},
    {"id": "vj-library", "nav": "서재", "title": "서재 — 누르기 쉬운 ⋮, 7 : 1 글",
     "lede": "4판 문법(2단 머리 · 큰 숫자 · 육각 알약 · 확인 창에만 붓질 띠)에 J 값을 얹었다. 앱보다 크게 바뀐 곳은 책의 ⋮(28 → 48dp, 자리를 날짜 줄로)와 밝게의 2 · 3단 글 · 누르는 테 색이다. "
             "서재에는 큰 효과가 없다 — 화면 사이 수은 막 760ms(LiquidNav)는 동작 줄이기면 쓰지 않는다(Fx.kt 87 · LiquidNav.kt 100). ①은 눌러 볼 수 있다.",
     "items": [lib_live(), lib_sheet(), lib_menu(), lib_delete(), lib_empty(), lib_light(), lib_drawer(), lib_wide(), lib_f130()],
     "notes": notes(LIB_REF, LIB_SPEC, LIB_REVIEW,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① ⋮을 48dp로 키우며 제목 줄 끝 → 날짜 줄 끝으로 옮김(흐름 변경 — 104dp 칸에 48dp ⋮을 제목 줄에 두면 제목이 한 줄에 3자). '
                    '② 위 막대 글자표와 「서재」를 2단 머리 하나로, 「진행 중 N · 보관 M」을 큰 숫자 줄로. ③ 밝게 2 · 3단 글 · 누르는 테 색을 대비 기준까지 진하게(앱 색 바꿈 — 위험 글은 앱 그대로). ④ 패널 끝 글 onBandVariant를 진하게(앱 색 바꿈).</p>')},
    {"id": "vj-overview", "nav": "개요", "title": "개요 — 분류 줄은 앱 그대로, 종류 칸은 48dp",
     "lede": "구성 · 글은 Overview.kt · NewDocSheet.kt · ProjectPanel.kt 그대로이고, 분류 줄은 앱 CatRow 모양(아이콘 칸 · 제목 · 보조 글 · 아래 가는 선)을 바꾸지 않고 글만 115%로 키웠다. "
             "앱보다 커진 곳은 「새 문서」 종류 칸 높이(40 → 48dp)와 고른 칸 표시(면 + 2dp 테 + 굵게). 개요에도 큰 효과가 없다. ① · ⑥은 눌러 볼 수 있다.",
     "items": [ov_main(), ov_sheet(), ov_panel(), ov_delete(), ov_empty(), ov_light(), ov_wide(), ov_f130(), ov_f130_sheet(), ov_two()],
     "notes": notes(OV_REF, OV_SPEC, OV_REVIEW,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 위 줄 「서재」(상위 화면 이름). ② 이어 쓰기 라벨 앞 ◆. ③ 종류 칸 48dp · 고른 칸 2dp 테 + 굵게. ④ 오류 알림에 ⚠ + 붉은 글. ⑤ 찾기 칸 모서리를 네모로(채운 칸 · 테 없음은 앱 그대로).</p>' + JS)},
]
