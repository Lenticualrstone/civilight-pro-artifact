"""4판 변형 F 「깊이 있는 판」 — 화면 1: 사무소 · 서재 · 개요 (접두사 vf-1-).

1판 「지나치게 평면」 평에 대한 답. 4판 공통 문법은 그대로 두고, 모든 부품을 세 높이 가운데 하나에 놓는다.
- h0 바닥: 바탕 그대로(남흑 #1b1c2a → #16171f · 밝게 #F4F1EA), 그림자 없음. 입력칸 · 구역 머리 · 숫자 줄 · 무대 위 아이콘.
- h1 판: 면 #1d1f2c / #FCFCFC + 1px 윗선 rgba(255,255,255,.07 / .9) + 그림자 0 1 0 .5 · 0 2 6 .35 (밝게 0 1 2 .08 · 0 2 6 .06).
  위 막대 · 목록 판 · 카드 · 책 표지 · 무대 아래 글 판 · 펼친 화면의 늘 보이는 패널.
- h2 떠 있음: 면 #23263a / #FFFFFF + 1px 윗선 .10 + 그림자 0 8 24 .55 · 0 2 6 .4 (밝게 0 8 24 .14 · 0 2 6 .08).
  시트 · 메뉴 · 확인 창 · 서랍 패널 · 떠 있는 단추 · 알림 · 무대 위 단추(‹ 열기 › · 「+」) · 끄는 줄.
- 판 안의 줄 · 단추는 그 판의 높이를 따른다(따로 그림자 없음). 판 안의 입력칸 · 종류 칸 줄은 h0(한 단 들어감).
- 눌림 = 한 단 내려앉음(그림자 줄고 1px 아래, 100ms) · 끌기 = 한 단 떠오름(150ms).
- 무대 빛: 사무소 밖 화면의 위쪽 95px(120dp)에 라디얼 rgba(143,178,242,.06) 고정. 흐림 · 광택 · 안개 없음.
- 육각 알약은 clip-path라 그림자가 잘리므로, h2 알약은 감싼 칸(.vf-1-ds2)에 drop-shadow를 건다.

색(앱 상태 그대로): 입력 포커스 · ~경 체크 = 앱 보라 #C4B8F4 / #4B3AA6 · 별 · 쓰는 중 점 · 인용 선 · 표지 액자 = 앱 금(markLine #A08F7C)
· 덮개 검정 .32(어둡게 · 밝게 같음, 앱은 뒤 흐림 16dp를 함께 씀 — 시안은 흐림 없이, 열기 200 · 닫기 150) · 누르는 칸의 테 #8c8c8c / #7a7a7a. 종류 칸 고른 칸 = h1로 떠오름 + 무채 테(테 색은 앱 그대로).
이 모듈이 정한 값: 3단 글 어둡게 #9a9aa3(키트 #8c8c94는 h2 #23263a 위 4.46:1로 미달 — #9a9aa3은 5.3:1), 밝게 #6b6b6b.

움직임 토큰(F): vf.rise 300 (0.05, 0.7, 0.1, 1) scale .98 → 1 + 그림자 h1 → h2 · vf.sink 200 (0.3, 0, 0.8, 0.15) · vf.press 100 · vf.lift 150
· vf.sheet 450/300 · vf.dialog 300/150 · vf.menu 150 · vf.rule 300 (0.2, 0, 0, 1) · vf.band 450(150 늦게). 동작 줄이기 = 즉시 또는 투명도 150, 그림자 바뀜 없음.

무대는 앱 효과 원본(탐정 모션 묶음 dm — 유리 모래시계 · 녹아 덮는 「열기」), 바탕만 남흑 #16171f(data-bgc).
화면 구성 · 글 · 누르는 순서 · 눌러 보기는 3판 모듈(v3_home · v3_library · v3_overview)과 2차 C(vc_s1)에서 가져와 겉만 F로 바꿨다.
앱 코드 대조(읽기 전용) — feature/home/impl:
- Home.kt 162–169 StageInk(무대 글 · 단추 색은 테마와 무관) · 311–330 정리 화면 전환(테마 바탕, 페이드 240 + 아래에서 1/10 320ms)
  · 469–509 전체 화면 / 「무대 안」 배치 · 593–608 PlusOnStage(64dp 유리 원 + 1px 선) · 612–660 HomeBottom(이름 · 소개 · 날짜 → ‹ 열기 › → 점, 간격 14dp)
  · 681–700 PageDots · 752–870 HomeWide(요약 판 · 최근에 쓴 곳 · 프로젝트 바로 가기)
- HomeArrange.kt 141–150(「사무소에서 뺐어요」 · 되돌리기 · 길게) · 155–160(제목 · 부제 「즐겨찾기 N개」 · 닫기 · 완료) · 172 안내 · 342–347 메뉴 넷
- LibraryShelf.kt 102–112 머리 · 160–175 FramedCover(금 머리카락 액자 1dp + 안쪽 3dp + 그림자 1dp) · 286–300 이어 쓰기 카드(shadowElevation 1dp)
- Library.kt 189–200 알림 · 211–215 진행 중 ↔ 보관 · 319 · 385–405 · 418–438 첫 실행 · 458–472 메뉴 · 485–530 새 프로젝트 시트
- Overview.kt 179–183 · 193–197 · 248 · 324–331 · 361–371 · 511–525 · 600–660(분류 보조 글 「장 3 · 블록 48」 · 「노드 6 · 연결 4」) · 683–686
- Common.kt 73–98 ConfirmDialog · 135–147 categorySummary(「4명 · 이름, 이름…」) · core/ui NewDocSheet.kt 342–410 KindCapsule(고른 칸 = 면 + 무채 테)
- core/effects Backdrop.kt 59–64 덮개 · app ProjectPanel.kt 101–105 · 169–249 · 281
"""
import json

from base import ic, phone, wide, IC
from v4_kit import (art, band, pill, toast, needle_x, ref_table, _brush_uri)
import dm

PREFIX = "vf-1-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUES = [_H._hue_of(c) for c in ("#8FB2F2", "#C2AE98", "#BDB6CF", "#8F72E6")]   # home.js 빛 색 순서

STAGE = "#16171f"   # 무대 바탕 = 남흑(바탕 아래 끝) — 다른 화면과 이음매 없게
# 어두운 h2(#23263a) 위 붓질 띠 — 키트 띠의 옅은 끝(#283152)이 h2 면과 거의 같아 사라지므로, 진한 쪽 linkOnBand #3A4A8C 한 색으로 그어 옅어지게(앱 토큰 그대로)
BAND_F = _brush_uri("#3A4A8C", "#3A4A8C")

for _k, _v in {
    "vf-1-l": '<path d="M15 6l-6 6 6 6"/>',
    "vf-1-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vf-1-dn": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vf-1-grip": '<circle cx="9" cy="7" r="1.2"/><circle cx="15" cy="7" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/><circle cx="9" cy="17" r="1.2"/><circle cx="15" cy="17" r="1.2"/>',
    "vf-1-staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vf-1-starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vf-1-edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vf-1-export": '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>',
    "vf-1-arch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>',
    "vf-1-unarch": '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>',
    "vf-1-del": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>',
    "vf-1-books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
    "vf-1-qr": '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>',
    "vf-1-box": '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>',
    "vf-1-dash": '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>',
    "vf-1-tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vf-1-gem": '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>',
    "vf-1-fopen": '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>',
}.items():
    IC.setdefault(_k, _v)

# ═══════════════════════════ CSS ═══════════════════════════
CSS = r"""
/* ═════ 변형 F · 화면 1 (vf-1-) ═════ 높이 세 단계 h0 · h1 · h2 */
.pf.vf-1 .v4-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#9a9aa3;--v4-ln:rgba(238,238,238,.12);--v4-ln2:rgba(238,238,238,.26);
  --v4-pn:#23263a;--v4-solid:#16171f;--v4-row:#1d1f2c;--v4-in:#16171f;--v4-cur:#283152;--v4-curbar:#8FB2F2;--v4-gold:#C2AE98;--v4-danger:#F2B8B5;
  --vf-fb:#8c8c8c;--vf-fo:#C4B8F4;--vf-mk:#A08F7C;
  --vf-h1:#1d1f2c;--vf-h1t:rgba(255,255,255,.07);--vf-h1s:0 1px 0 rgba(0,0,0,.5),0 2px 6px rgba(0,0,0,.35);
  --vf-h2:#23263a;--vf-h2t:rgba(255,255,255,.10);--vf-h2s:0 8px 24px rgba(0,0,0,.55),0 2px 6px rgba(0,0,0,.4);
  --vf-h1d:drop-shadow(0 1px 0 rgba(0,0,0,.5)) drop-shadow(0 2px 3px rgba(0,0,0,.35));
  --vf-h2d:drop-shadow(0 8px 12px rgba(0,0,0,.55)) drop-shadow(0 2px 3px rgba(0,0,0,.4));
  --vf-dim:rgba(0,0,0,.32)}
.pf.vf-1 .ph.lt .v4-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.26);
  --v4-pn:#FFFFFF;--v4-solid:#F4F1EA;--v4-row:#FCFCFC;--v4-in:#F4F1EA;--v4-cur:#ECEEF7;--v4-curbar:#3A4A8C;--v4-gold:#76685A;--v4-danger:#B3261E;
  --vf-fb:#7a7a7a;--vf-fo:#4B3AA6;
  --vf-h1:#FCFCFC;--vf-h1t:rgba(255,255,255,.9);--vf-h1s:0 1px 2px rgba(0,0,0,.08),0 2px 6px rgba(0,0,0,.06);
  --vf-h2:#FFFFFF;--vf-h2t:rgba(255,255,255,.9);--vf-h2s:0 8px 24px rgba(0,0,0,.14),0 2px 6px rgba(0,0,0,.08);
  --vf-h1d:drop-shadow(0 1px 1px rgba(0,0,0,.08)) drop-shadow(0 2px 3px rgba(0,0,0,.06));
  --vf-h2d:drop-shadow(0 8px 12px rgba(0,0,0,.14)) drop-shadow(0 2px 3px rgba(0,0,0,.08));
  --vf-dim:rgba(0,0,0,.32)}
.vf-1-hide{display:none!important}
/* 높이 — 부품은 이 셋 가운데 하나 */
.vf-1-h1{background:var(--vf-h1);box-shadow:inset 0 1px 0 var(--vf-h1t),var(--vf-h1s)}
.vf-1-h2{background:var(--vf-h2);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h2s)}
.vf-1-ds2{display:inline-flex;filter:var(--vf-h2d)}
/* 키트 판(시트 · 메뉴 · 확인 창 · 서랍) = h2: 테 대신 윗선 + 그림자 */
.pf.vf-1 .v4-pn{border:0;background:var(--vf-h2);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h2s)}
.pf.vf-1 .v4-pn.v4-sheet{padding:8px 16px 16px}
.pf.vf-1 .v4-pn.v4-sheet .hdl{background:var(--v4-ln2)}
.pf.vf-1 .v4-dim{background:var(--vf-dim)}
.pf.vf-1 .v4-pn hr{background:var(--v4-ln)}
.pf.vf-1 .ph.dk .v4-pn{--v4-band:%BANDF%}
/* 위 막대 = h1(상태 막대 아래 50px = 64dp) */
.pf.vf-1 .v4-top{background:var(--vf-h1);box-shadow:inset 0 1px 0 var(--vf-h1t),var(--vf-h1s)}
.pf.vf-1 .v4-top .ld,.pf.vf-1 .v4-top .ib{border-radius:50%}
/* 무대 빛 — 위쪽 95px(120dp), 고정 · 움직이지 않음 */
.vf-1-glow{position:absolute;left:0;right:0;top:0;height:95px;z-index:3;pointer-events:none;
  background:radial-gradient(ellipse 80% 100% at 50% 0,rgba(143,178,242,.06),rgba(143,178,242,0) 100%)}
/* 입력칸 = h0(판 안에서 한 단 들어감) · 테 #8c8c8c / #7a7a7a · 포커스 = 앱 보라 */
.pf.vf-1 .v4-in{border-color:var(--vf-fb);background:var(--v4-in)}
.pf.vf-1 .v4-in .lb{background:linear-gradient(transparent 50%,var(--v4-in) 50%),var(--v4-pn)}
.pf.vf-1 .v4-in.on{border-color:var(--vf-fo);box-shadow:inset 0 0 0 1px var(--vf-fo)}.pf.vf-1 .v4-in.on .lb{color:var(--vf-fo)}
.pf.vf-1 .v4-in .cur{background:var(--vf-fo)}
.pf.vf-1 .v4-v .v4-pill.pr>span{font-weight:500}
.pf.vf-1 button:focus-visible,.pf.vf-1 [tabindex]:focus-visible{outline:2px solid var(--v4-t1,#eee);outline-offset:2px}
.pf.vf-1 .vf-1-off{opacity:.38;pointer-events:none}

/* ── 눌림 vf.press = 한 단 내려앉음(1px 아래 · 그림자 줄어듦) 100ms ── */
.vf-1-p{transition:transform 100ms cubic-bezier(.2,0,0,1),box-shadow 100ms cubic-bezier(.2,0,0,1),filter 100ms cubic-bezier(.2,0,0,1)}
.vf-1-h1.vf-1-p:active{transform:translateY(1px);box-shadow:inset 0 1px 0 var(--vf-h1t)}
.vf-1-h2.vf-1-p:active{transform:translateY(1px);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h1s)}
.vf-1-ds2.vf-1-p:active{transform:translateY(1px);filter:var(--vf-h1d)}
.vf-1-flat .vf-1-r[data-act]:active,.vf-1-tap:active{background:rgba(238,238,238,.06)}
.ph.lt .vf-1-flat .vf-1-r[data-act]:active,.ph.lt .vf-1-tap:active{background:rgba(32,32,32,.05)}
@media (prefers-reduced-motion:reduce){.vf-1-p{transition:none}.vf-1-h1.vf-1-p:active,.vf-1-h2.vf-1-p:active,.vf-1-ds2.vf-1-p:active{transform:none;box-shadow:inherit;filter:inherit;opacity:.8}}
body.rm .vf-1-p{transition:none}
body.rm .vf-1-h1.vf-1-p:active{transform:none;box-shadow:inset 0 1px 0 var(--vf-h1t),var(--vf-h1s);opacity:.8}
body.rm .vf-1-h2.vf-1-p:active{transform:none;box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h2s);opacity:.8}
body.rm .vf-1-ds2.vf-1-p:active{transform:none;filter:var(--vf-h2d);opacity:.8}

/* ── 줄(목록 한 줄) — 판 안에서는 평평(판의 높이를 따름) · 46px 이상. 지금 = 남청 면 + 왼쪽 3dp 띠 ── */
.vf-1-r{position:relative;display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 8px 4px 12px;box-sizing:border-box;font-size:11.5px;color:var(--v4-t1);line-height:1.35}
.vf-1-r .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vf-1-r .tx{flex:1;min-width:0}
.vf-1-r .tx b{display:block;font-weight:500;font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-1-r .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-1-r .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vf-1-r .end{flex:none;font-size:9.5px;color:var(--v4-t2)}
.vf-1-r .chv{flex:none;color:var(--v4-t2);display:grid;place-items:center;width:16px}
.vf-1-r.dg,.vf-1-r.dg .ico{color:var(--v4-danger)}
.vf-1-r.off{opacity:.38;pointer-events:none}
.vf-1-r.on{background:var(--v4-cur);box-shadow:inset 3px 0 0 var(--v4-curbar)}
.vf-1-r.on .ico{color:var(--v4-t1)}
.vf-1-r.on .tx b{font-weight:700}
/* 한 장의 판(h1) 안에 줄을 머리카락 선으로 — 분류 목록 · 결과 */
.vf-1-plate{position:relative}
.vf-1-plate>.vf-1-r+.vf-1-r{border-top:1px solid var(--v4-ln)}

/* ── 큰 가는 세리프 숫자(앱에 있는 수만) ── */
.vf-1-n{display:inline-block;vertical-align:-2px;font:200 26px/1.08 var(--fd);color:var(--v4-gold);letter-spacing:.01em;font-variant-numeric:lining-nums tabular-nums}
.vf-1-tally{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2);white-space:nowrap}
.vf-1-tally .vf-1-n{margin-right:10px}
/* ── ◆ 글머리 — 다음 할 일(앱 글만) ── */
.vf-1-dia{position:relative;padding-left:14px}
.vf-1-dia::before{content:"";position:absolute;left:2px;top:50%;width:5px;height:5px;margin-top:-3px;background:var(--v4-t2);transform:rotate(45deg)}

/* ── 움직임 ── */
@keyframes vf-1-fade{from{opacity:0}to{opacity:1}}
@keyframes vf-1-fo{from{opacity:1}to{opacity:0}}
/* vf.rise — 뒤에서 앞으로: scale .98 → 1 + 그림자 h1 → h2 */
@keyframes vf-1-rise{from{opacity:0;transform:scale(.98);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h1s)}to{opacity:1;transform:none;box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h2s)}}
@keyframes vf-1-sink{from{opacity:1;transform:none}to{opacity:0;transform:scale(.98)}}
@keyframes vf-1-dlg{from{opacity:0;transform:translateY(-50%) scale(.98);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h1s)}to{opacity:1;transform:translateY(-50%);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h2s)}}
@keyframes vf-1-dlgx{from{opacity:1;transform:translateY(-50%)}to{opacity:0;transform:translateY(-50%) scale(.98)}}
@keyframes vf-1-up{from{transform:translateY(100%);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h1s)}to{transform:none;box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h2s)}}
@keyframes vf-1-down{from{transform:none}to{transform:translateY(100%)}}
@keyframes vf-1-drw{from{transform:translateX(-100%)}to{transform:none}}
@keyframes vf-1-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes vf-1-band{from{background-size:0% 72%}to{background-size:100% 72%}}
@keyframes vf-1-scr{from{opacity:0;transform:scale(.98)}to{opacity:1;transform:none}}
.vf-1-in.v4-sheet{animation:vf-1-up .45s cubic-bezier(.05,.7,.1,1) both}
.vf-1-out.v4-sheet{animation:vf-1-down .3s cubic-bezier(.3,0,.8,.15) both}
.vf-1-in.vf-1-dlg{animation:vf-1-dlg .3s cubic-bezier(.05,.7,.1,1) both}
.vf-1-out.vf-1-dlg{animation:vf-1-dlgx .15s cubic-bezier(.3,0,.8,.15) both}
.vf-1-in.vf-1-mn{transform-origin:top right;animation:vf-1-rise .15s cubic-bezier(.05,.7,.1,1) both}
.vf-1-in.v4-toast{animation:vf-1-rise .3s cubic-bezier(.05,.7,.1,1) both}
.vf-1-in.v4-toast .rl{animation:vf-1-rule .3s cubic-bezier(.2,0,0,1) both}
.vf-1-in.v4-toast b,.vf-1-in.v4-toast .v4-pill{animation:vf-1-fade .15s linear .15s both}
.vf-1-in.v4-drw{animation:vf-1-drw .45s cubic-bezier(.05,.7,.1,1) both}
.vf-1-in.v4-dim{animation:vf-1-fade .2s cubic-bezier(.2,0,0,1) both}
.vf-1-in .v4-band{animation:vf-1-band .45s cubic-bezier(.05,.7,.1,1) .15s both}
.vf-1-in.vf-1-ar{animation:vf-1-scr .3s cubic-bezier(.05,.7,.1,1) both}
@media (prefers-reduced-motion:reduce){
  .vf-1-in.v4-sheet,.vf-1-in.vf-1-mn,.vf-1-in.v4-toast,.vf-1-in.v4-drw,.vf-1-in.v4-dim,.vf-1-in.vf-1-ar{animation:vf-1-fade .15s linear both}
  .vf-1-in.vf-1-dlg{animation:vf-1-fade .15s linear both;transform:translateY(-50%)}
  .vf-1-in.v4-toast .rl,.vf-1-in .v4-band,.vf-1-in.v4-toast b,.vf-1-in.v4-toast .v4-pill{animation:none}
  .vf-1-out.v4-sheet,.vf-1-out.vf-1-dlg{animation:vf-1-fo .15s linear both}
  .vf-1-arow.lift,.vf-1-arow{transition:none!important}}
body.rm .vf-1-in.v4-sheet,body.rm .vf-1-in.vf-1-mn,body.rm .vf-1-in.v4-toast,body.rm .vf-1-in.v4-drw,body.rm .vf-1-in.v4-dim,body.rm .vf-1-in.vf-1-ar{animation:vf-1-fade .15s linear both}
body.rm .vf-1-in.vf-1-dlg{animation:vf-1-fade .15s linear both;transform:translateY(-50%)}
body.rm .vf-1-in.v4-toast .rl,body.rm .vf-1-in .v4-band,body.rm .vf-1-in.v4-toast b,body.rm .vf-1-in.v4-toast .v4-pill{animation:none}
body.rm .vf-1-out.v4-sheet,body.rm .vf-1-out.vf-1-dlg{animation:vf-1-fo .15s linear both}
body.rm .vf-1-arow{transition:none!important}

/* ── 판 · 시트 · 확인 창 · 메뉴 · 알림 ── */
.vf-1-st{margin:0 0 2px}
.vf-1-st .v4-band{font-size:17px}
.vf-1-fl{margin-top:18px}
.pf.vf-1 .v4-pn.vf-1-dlg{left:20px;right:20px;top:50%;transform:translateY(-50%);padding:18px 16px 12px}
.vf-1-dlg .v4-band{font-size:15px;line-height:1.55}
.pf.vf-1 .vf-1-mn{width:176px;padding:4px 0}
.vf-1-mn .vf-1-r{min-height:38px;padding:0 10px;cursor:pointer}
.vf-1-mn hr{margin:4px 0!important}
.vf-1-live .vf-1-mn{display:none}.vf-1-live .vf-1-mn.on{display:block}
/* 알림 = h2(괘선 사이) */
.pf.vf-1 .v4-toast{background:var(--vf-h2);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h2s)}
.pf.vf-1 .v4-toast .v4-pill{--f:var(--vf-h2)}
.vf-1-live .v4-toast{display:none}.vf-1-live .v4-toast.on{display:flex}
.vf-1-fab{position:absolute;right:13px;bottom:16px;z-index:3}
.vf-1-fab .v4-pill>span{height:42px!important;padding:0 26px!important}
.vf-1-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.vf-1-btns button{font:500 11px/1 var(--fs);padding:6px 10px;border-radius:12px;border:1px solid var(--ln,#ccc);background:none;cursor:pointer;color:inherit}
.vf-1-btns button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}
/* 빈 화면 = 제목 + 안내 글(앱 EmptyState — 그림 없음) */
.vf-1-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:0 24px}
.vf-1-empty b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vf-1-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vf-1-empty .v4-acts{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:10px}

/* ── 앱 패널(서재 패널) · 프로젝트 패널: 서랍 = h2 · 펼친 화면에서 늘 보이면 h1 ── */
.vf-1-pn{display:flex;flex-direction:column}
.vf-1-pn .nm{padding:0 8px;font:400 17px/1.3 var(--fsr);color:var(--v4-t1);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vf-1-pn .ln{width:38px;height:1px;background:var(--vf-mk);margin:7px 8px 10px}   /* 앱 짧은 금 선 */
.vf-1-pn .vf-1-r .tx b{font-weight:400}
.vf-1-pn hr{border:0;height:1px;background:var(--v4-ln);margin:6px 4px}
.vf-1-sp{flex:1}
.pf.vf-1 .v4-pn.v4-drw{width:240px;padding:30px 10px 10px}
.vf-1-pn.perm{position:absolute;left:0;top:0;bottom:0;width:213px;z-index:4;padding:14px 10px 10px;box-sizing:border-box}

/* ═════ 사무소 — 무대 = 앱 효과 원본(바탕 남흑), 아래 글 = h1 판 · 단추 = h2 ═════ */
.pf.vf-1-h .ph.dk,.pf.vf-1-h .ph.lt{background:%STAGE%!important}
.vf-1-h .hmsw.fbsw{position:absolute;inset:0;z-index:0}
.vf-1-h .lqst.hm6,.vf-1-h .lqst.hm6.hmb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:%STAGE%}
.vf-1-h .trL{background:%STAGE%}
.vf-1-h .trL.trB{background:linear-gradient(180deg,#1b1c2a,#16171f)}
/* 무대 위 부품은 StageInk처럼 테마와 무관(늘 어두운 값) */
.vf-1-stk{--s-h1:#1d1f2c;--s-h2:#23263a;--s-t:#F3F1EC;--s-b:#D2CFC8;--s-m:#A9A59D}
/* 끝 칸 「+」 = h2 원(앱 PlusOnStage 64dp = 50px) */
.vf-1-h .hmplus{width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;background:#23263a;color:#F3F1EC;box-shadow:inset 0 1px 0 rgba(255,255,255,.10),0 8px 24px rgba(0,0,0,.55),0 2px 6px rgba(0,0,0,.4)}
.vf-1-ui{position:absolute;inset:0;z-index:3;pointer-events:none;color:#F3F1EC}
.vf-1-ui button{pointer-events:auto}
.vf-1-tp{position:absolute;left:6px;right:6px;top:27px;height:38px;display:flex;justify-content:space-between}
.vf-1-ib{width:38px;height:38px;display:grid;place-items:center;color:#F3F1EC;background:none;border:0;cursor:pointer;border-radius:50%}
.vf-1-bt{position:absolute;left:12px;right:12px;bottom:12px;display:flex;flex-direction:column;align-items:center;gap:11px}
/* 아래 글 판 = h1(무대 위에 놓인 판). 글은 앱 StageInk 색 그대로, 글자 그림자는 뺌 */
.vf-1-plate.st{align-self:stretch;padding:10px 12px 11px;background:#1d1f2c;box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 1px 0 rgba(0,0,0,.5),0 2px 6px rgba(0,0,0,.35)}
.vf-1-h .hmts{position:relative;width:100%;height:74px;margin:0}
.vf-1-h .hmt{position:absolute;left:0;right:0;top:auto;bottom:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px;padding:0;pointer-events:none}
.vf-1-h .hmt b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font:500 19px/1.28 var(--fsr);color:#F3F1EC}
.vf-1-h .hmt span{font-size:11px;line-height:1.45;color:#D2CFC8}
.vf-1-h .hmt small{font-size:9.5px;line-height:1.4;color:#A9A59D}
.vf-1-ctl{display:flex;align-items:center;gap:11px;pointer-events:none}
/* ‹ › = h2 원 38px */
.vf-1-rd{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:#F3F1EC;border:0;cursor:pointer;background:#23263a;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.10),0 8px 24px rgba(0,0,0,.55),0 2px 6px rgba(0,0,0,.4);
  transition:transform 100ms cubic-bezier(.2,0,0,1),box-shadow 100ms cubic-bezier(.2,0,0,1)}
.vf-1-rd:active{transform:translateY(1px);box-shadow:inset 0 1px 0 rgba(255,255,255,.10),0 1px 0 rgba(0,0,0,.5),0 2px 6px rgba(0,0,0,.35)}
.vf-1-rd.off{opacity:.35;pointer-events:none!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.07)}
body.rm .vf-1-rd{transition:none}body.rm .vf-1-rd:active{transform:none;opacity:.8}
.vf-1-ctl .v4-pill>span{min-width:76px;font-size:12.5px}
.vf-1-ctl .vf-1-ds2,.vf-1-bt>.vf-1-ds2{pointer-events:auto}
.vf-1-h .hmdots{display:flex;gap:5px;align-items:center;justify-content:center;height:11px;margin:0}
.vf-1-h .hmdots i{width:4px;height:4px;border-radius:50%;background:rgba(243,241,236,.4);transition:width .2s,background .2s}
.vf-1-h .hmdots i.on{width:11px;border-radius:2px;background:#F3F1EC}
.vf-1-h .hmdots i.pl{width:9px;height:9px;border-radius:0;background:none;color:rgba(243,241,236,.5);display:grid;place-items:center}
.vf-1-h .hmdots i.pl.on{width:9px;color:#F3F1EC}
.vf-1-emp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px}
.vf-1-emp b{font:500 18px/1.3 var(--fsr);color:#F3F1EC}
.vf-1-emp span{font-size:11px;line-height:1.5;color:#D2CFC8}
/* 「무대 안」(밝게): 위 막대(테마 h1) 아래 무대 · 맨 아래 시스템 막대 높이 19px는 테마 바탕 */
.vf-1-stg{position:absolute;left:0;right:0;top:74px;bottom:19px;overflow:hidden;background:%STAGE%}
.vf-1-nvs{position:absolute;left:0;right:0;bottom:0;height:19px;display:grid;place-items:center;z-index:2;background:#F4F1EA}
.vf-1-nvs i{width:72px;height:3px;border-radius:2px;background:rgba(32,32,32,.42)}
.pf.vf-1-h .ph.lt .vf-1-sb{position:absolute;left:0;right:0;top:0;height:24px;background:#F4F1EA}
.pf.vf-1-h .ph.lt .sbar{color:#3a3a3a!important;z-index:9}
/* 사무소 정리 = 바닥(h0)이 무대 위로 떠오름(vf.rise 300) · 줄 = h1 판 · 끄는 줄 = h2 · 메뉴 · 알림 = h2 */
.vf-1-ar{position:absolute;inset:0;z-index:8;background:linear-gradient(180deg,#1b1c2a,#16171f);overflow:hidden}
.ph.lt .vf-1-ar{background:#F4F1EA}
.vf-1-ar .v4-top .v4-pill{margin-right:4px}
.vf-1-ar .bd{position:absolute;left:12px;right:12px;top:80px;bottom:0}
.vf-1-hint{font-size:11px;line-height:1.5;color:var(--v4-t2);padding:4px 4px 10px}
.vf-1-list{display:flex;flex-direction:column;gap:6px}
.vf-1-arow{min-height:57px;padding:4px 0 4px 2px;gap:6px;position:relative;
  transition:box-shadow 150ms cubic-bezier(.2,0,0,1)}
.vf-1-arow.lift{z-index:2;background:var(--vf-h2);box-shadow:inset 0 1px 0 var(--vf-h2t),var(--vf-h2s)}
.vf-1-gr{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t3);flex:none;cursor:grab;touch-action:none}
.vf-1-arow.lift .vf-1-gr{cursor:grabbing;color:var(--v4-t1)}
.vf-1-mcv{width:32px;height:43px;flex:none;line-height:0;box-sizing:border-box;padding:1px;border:1px solid var(--vf-mk)}
.vf-1-mcv svg.art{width:28px;height:39px;display:block}
.vf-1-arow .tx b{font:400 12.5px/1.3 var(--fsr)!important}
.vf-1-mo2{width:38px;height:46px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer;flex:none;background:none;border:0}
.vf-1-tail{min-height:46px;display:flex;align-items:center;gap:10px;padding:0 12px;border:1px dashed var(--v4-ln2);color:var(--v4-t2);font-size:11px;margin-top:6px;box-sizing:border-box}
.vf-1-ar .vf-1-mn{position:absolute;right:14px}
.vf-1-sub .vf-1-n{font:400 9px/1.3 var(--fsr);color:inherit;vertical-align:0;letter-spacing:.06em}
/* 펼친 화면(사무소): 패널 h1 · 무대 · 요약 판 h1 */
.vf-1-w .hmsw.fbsw{left:213px}
.vf-1-warea{position:absolute;left:213px;width:233px;bottom:16px;z-index:3;display:flex;justify-content:center;align-items:center;gap:11px}
.vf-1-sum{position:absolute;left:446px;right:10px;top:10px;bottom:10px;z-index:3;padding:12px 12px 10px;display:flex;flex-direction:column;box-sizing:border-box}
.vf-1-sum .vf-1-lib{align-self:flex-end;margin:-8px -8px -6px 0;flex:none;color:var(--v4-t2)}
.vf-1-sum .hmsums{position:relative;height:296px;flex:none}
.vf-1-sum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:3px;opacity:0}
.vf-1-sum .hmsum>b{font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.vf-1-sum .hmsum>span.i{font-size:11px;line-height:1.45;color:var(--v4-t2)}
.vf-1-sum .hmsum>small{font-size:9.5px;color:var(--v4-t3)}
.vf-1-sum .vf-1-sl{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;margin:10px 0 2px}
.vf-1-sum .vf-1-rc{display:flex;align-items:center;min-height:38px;font-size:11px;color:var(--v4-t1);border-bottom:1px solid var(--v4-ln);cursor:pointer}
.vf-1-sum .hmsum .vf-1-ds2{margin-top:auto;align-self:center;pointer-events:auto}
.vf-1-sum .hmjs{position:relative;display:flex;flex-direction:column;gap:0}
.vf-1-sum .hmj{position:relative;z-index:1;display:flex;align-items:center;gap:9px;min-height:38px;height:38px;border:0;border-radius:0;background:none!important;color:var(--v4-t2);
  font:400 11.5px var(--fs);text-align:left;padding:0 8px 0 12px;cursor:pointer}
.vf-1-sum .hmj.on{color:var(--v4-t1);font-weight:700}
.vf-1-sum .hmj i{width:6px;height:6px;border-radius:50%;flex:none}
.vf-1-ind{position:absolute;left:0;right:0;top:0;height:38px;z-index:0;background:var(--v4-cur);box-shadow:inset 3px 0 0 var(--v4-curbar);pointer-events:none}

/* ═════ 서재 ═════ */
.vf-1-lsc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding-top:10px}
.vf-1-lsc>.vf-1-tally{padding:0 16px 10px}
/* 책 표지 = h1: 앱 FramedCover(금 머리카락 액자 1dp + 안쪽 3dp) + 그림자 한 단 */
.vf-1-cv{display:block;flex:none;line-height:0;padding:2px;border:1px solid var(--vf-mk);background:var(--vf-h1);box-shadow:var(--vf-h1s)}
.vf-1-cv svg.art{display:block}
/* 이어 쓰기 카드 = h1 */
.vf-1-hero{position:relative;margin:0 13px 16px;padding:10px;cursor:pointer}
.vf-1-r1{display:flex;gap:12px}
.vf-1-inf{flex:1;min-width:0;padding-top:1px;display:flex;flex-direction:column;gap:3px}
.vf-1-lb{font:400 9.5px var(--fsr);color:var(--v4-t2);letter-spacing:.04em}
.vf-1-t{font:400 16px/1.25 var(--fsr);color:var(--v4-t1)}
.vf-1-ch{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-1-me{font-size:9.5px;color:var(--v4-t3);line-height:1.35}
.vf-1-q{margin:9px 0 10px;padding:0 0 0 10px;box-shadow:inset 2px 0 0 var(--vf-mk);font:400 11px/1.6 var(--fsr);color:var(--v4-t2)}   /* 앱 LastLine 2dp 금 선 */
.vf-1-q>div{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vf-1-q b{font:600 9.5px var(--fs);color:var(--v4-t1);margin-right:6px}
.vf-1-dot{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
.vf-1-hd{display:flex;align-items:center;justify-content:space-between;padding:0 6px 0 16px}
.vf-1-hd h3{margin:0;font:400 15px/1.2 var(--fsr);color:var(--v4-t1)}
.vf-1-ac{height:38px;display:flex;align-items:center;gap:2px;padding:0 6px 0 10px;font-size:10.5px;color:var(--v4-t2);cursor:pointer}
.vf-1-shelf{display:flex;gap:11px;padding:6px 13px 0;align-items:flex-start}
.vf-1-bk{position:relative;flex:none;cursor:pointer;touch-action:none}
.vf-1-bk:active .vf-1-cv{transform:translateY(1px);box-shadow:none}
body.rm .vf-1-bk:active .vf-1-cv{transform:none;box-shadow:var(--vf-h1s);opacity:.8}
.vf-1-cp{position:relative;display:block;padding:6px 20px 0 1px;font-size:11px;line-height:1.3;color:var(--v4-t1)}
.vf-1-tl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vf-1-st2{display:inline-block;vertical-align:-1px;margin-right:2px;color:#C2AE98}
.ph.lt .vf-1-st2{color:#76685A}
.vf-1-cp i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.vf-1-mo{position:absolute;right:-12px;top:-4px;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.vf-1-lempty{padding:20px 22px;text-align:center}
.vf-1-lempty b{display:block;font:400 13px/1.35 var(--fsr);color:var(--v4-t1)}
.vf-1-lempty span{display:block;font-size:10px;color:var(--v4-t2);margin-top:4px;line-height:1.5}
.vf-1-first{position:absolute;left:0;right:0;top:74px;bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:30px}
/* 펼친 화면(서재) */
.vf-1-pil{position:absolute;left:0;top:50px;bottom:0;width:228px;display:flex;flex-direction:column;z-index:2}
.vf-1-w2 .v4-top{top:0}
.vf-1-pil>.vf-1-tally{padding:12px 16px 10px}
.vf-1-pil .vf-1-hero{margin:0 12px 14px;flex:1;display:flex;flex-direction:column}
.vf-1-pil .vf-1-r1{flex-direction:column;align-items:flex-start;gap:8px}
.vf-1-pil .vf-1-q>div{-webkit-line-clamp:4}
.vf-1-pil .vf-1-hero .v4-pill{margin-top:auto}
.vf-1-rc2{position:absolute;left:228px;right:0;top:50px;bottom:0;padding-top:12px}
.vf-1-grid{display:grid;grid-template-columns:repeat(3,88px);gap:16px 18px;padding:8px 16px 0}

/* ═════ 개요 ═════ */
.vf-1-save{display:flex;align-items:center;gap:4px;padding:0 10px 0 4px;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;flex:none}
.vf-1-osc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:12px 13px 84px}
.vf-1-ohd{display:flex;gap:12px;align-items:flex-start}
.vf-1-ocv{position:relative;flex:none;width:88px;margin-top:4px;line-height:0;cursor:pointer;padding:1px;border:1px solid var(--vf-mk);box-shadow:var(--vf-h1s)}
.vf-1-ocv svg.art{display:block;width:100%;height:auto}
.vf-1-ocv .pen{position:absolute;right:4px;bottom:4px;width:17px;height:17px;border-radius:50%;background:var(--vf-h2);box-shadow:var(--vf-h1s);display:grid;place-items:center;color:var(--v4-t2)}
.vf-1-ott{flex:1;min-width:0}
.vf-1-ott .t{display:flex;align-items:center;min-height:38px;font:400 20px/1.2 var(--fsr);color:var(--v4-t1);cursor:text}
.vf-1-ott .l{display:flex;align-items:center;min-height:38px;font-size:11.5px;line-height:1.4;color:var(--v4-t2);cursor:text}
.vf-1-ott .l.ph0{color:var(--v4-t3)}
/* 찾기 칸 = h0(바닥에 판 칸) */
.vf-1-find{position:relative;display:flex;align-items:center;gap:8px;min-height:42px;margin:12px 0 12px;padding:0 4px 0 12px;border:1px solid var(--vf-fb);background:var(--v4-in);font-size:11.5px;color:var(--v4-t3);box-sizing:border-box}
.vf-1-find>svg{flex:none;color:var(--v4-t2)}
.vf-1-find.on{border-color:var(--vf-fo);box-shadow:inset 0 0 0 1px var(--vf-fo)}
.vf-1-find .q{color:var(--v4-t1)}
.vf-1-find .cur{display:inline-block;width:1px;height:14px;background:var(--vf-fo);margin-left:1px;vertical-align:-3px}
.vf-1-find .v4-x{margin-left:auto;color:var(--v4-t2)}
/* 이어 쓰기 판 = h1 */
.vf-1-oct{padding:9px 10px 10px;margin-bottom:14px}
.vf-1-oct .k{font-size:10.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-1-oct .bd2{margin:6px 0 9px;font-size:11px;line-height:1.5;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-1-oct.w{display:flex;align-items:center;gap:14px}
.vf-1-oct.w .bd{flex:1;min-width:0}
.vf-1-oct.w .bd2{white-space:normal;margin:6px 0 0}
.vf-1-cr{min-height:47px;cursor:pointer}
.vf-1-mono{width:26px;height:26px;flex:none;display:grid;place-items:center;border:1px solid var(--v4-ln2);font:400 13px/1 var(--fsr);color:var(--v4-t1);box-sizing:border-box}
.vf-1-mono.ch{width:22px}
.vf-1-gap{height:10px}
.vf-1-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px;align-items:start}
.vf-1-loading{padding:16px 4px;font-size:11px;color:var(--v4-t2)}
.vf-1-noh{padding-top:34px}
/* 프로젝트 패널 */
.vf-1-sq{display:flex;gap:6px;margin:0 3px 8px}
.vf-1-sq span{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--v4-ln2);color:var(--v4-t2);cursor:pointer}
.vf-1-sq span.mk{color:var(--v4-gold)}
.vf-1-pn .vf-1-find{margin:0 3px 6px;min-height:38px;font-size:11px}
.vf-1-ps{flex:1;min-height:0;overflow:hidden;margin-top:4px;border-top:1px solid var(--v4-ln);-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.vf-1-pl{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em;padding:10px 10px 3px}
.vf-1-pd{display:flex;align-items:center;min-height:38px;padding:0 10px;font-size:11px;color:var(--v4-t2);cursor:pointer}
.vf-1-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.vf-1-pd .t em{font-style:normal;font-weight:600;color:var(--v4-gold);margin-right:4px}
.vf-1-pd .vf-1-dot{margin-left:7px}
/* 새 문서 시트 — 종류 칸 한 줄(앱 KindCapsule): 줄 = h0, 고른 칸 = h1로 떠오름 + 무채 테(앱 그대로) */
.vf-1-ns{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none;padding-bottom:14px}
.vf-1-ns::-webkit-scrollbar{display:none}
.vf-1-kinds{display:flex;gap:2px;margin-top:14px;padding:2px;position:relative;background:var(--v4-in);box-shadow:inset 0 0 0 1px var(--vf-fb)}
.vf-1-tab{flex:1 1 0;min-width:0;height:36px;display:flex;align-items:center;justify-content:center;background:none;border:0;color:var(--v4-t2);cursor:pointer;
  padding:0;font:600 10.5px/1 var(--fs);transition:background-color 150ms cubic-bezier(.2,0,0,1),box-shadow 150ms cubic-bezier(.2,0,0,1)}
.vf-1-tab.x{flex-grow:1.4}
.vf-1-tab .lb{white-space:nowrap}
.vf-1-tab.on{color:var(--v4-t1);background:var(--vf-h1);box-shadow:inset 0 0 0 1px var(--vf-fb),var(--vf-h1s)}
body.rm .vf-1-tab{transition:none}
.vf-1-km{position:absolute;right:0;top:44px;width:150px;z-index:7}
.vf-1-ns .v4-in{margin-top:16px}
.vf-1-ns .v4-in+.v4-in{margin-top:16px}
.vf-1-ns .v4-in .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-1-dd{flex:none;color:var(--v4-t2);margin-right:-4px}
.vf-1-help{font-size:9.5px;color:var(--v4-t3);line-height:1.45;margin-top:5px}
.vf-1-yr{display:flex;gap:8px;align-items:center;margin-top:16px}
.vf-1-yr .v4-in{flex:1;margin:0!important}
.vf-1-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:11.5px;color:var(--v4-t1)}
.vf-1-ck i{width:15px;height:15px;border:1.5px solid var(--vf-fb);display:grid;place-items:center;font-style:normal;font-size:10px;color:#16171f;box-sizing:border-box}
.ph.lt .vf-1-ck i{color:#fff}
.vf-1-ck.on i{background:var(--vf-fo);border-color:var(--vf-fo)}
/* 펼친 화면(개요) */
.vf-1-wc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.vf-1-wc .v4-top{top:0}
.vf-1-wc .vf-1-osc{top:50px;padding:14px 21px 80px}
.vf-1-wc .vf-1-ocv{width:146px}
.vf-1-wc .vf-1-ott .t{font-size:22px}
""".replace("%STAGE%", STAGE).replace("%BANDF%", BAND_F)


# ═══════════════════════════ 공통 ═══════════════════════════
def fig(body, dark=True, cls="", label="", sub="", tag=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-nav vf-1{' ' + cls if cls else ''}", label=label, sub=sub, tag=tag)


def wfig(body, dark=True, cls="", label="", sub="", w=640, h=540):
    f = wide(body, "ink", dark, label=label, sub=sub, w=w, h=h)
    return f.replace('class="pf wide"', f'class="pf wide v4 v4g-nav vf-1{" " + cls if cls else ""}"', 1)


def btns(*items):
    return '<div class="vf-1-btns">' + "".join(items) + "</div>"


RPL = '<button type="button" data-vf1r>움직임 다시 보기</button>'


def rpl(f):
    """정지 화면에 들어간 움직임(떠오름 · 가라앉음 · 띠 · 괘선)을 다시 재생하는 단추. 화면에 처음 보일 때도 한 번 돈다."""
    return f.replace('class="pf ', 'data-vf1auto class="pf ', 1).replace("</figcaption>", btns(RPL) + "</figcaption>", 1)


GLOW = '<div class="vf-1-glow" aria-hidden="true"></div>'


def num(n, key=""):
    k = f' data-cnt="{key}"' if key else ""
    return f'<span class="vf-1-n"{k}><span class="v">{n}</span></span>'


def tally(*pairs):
    """(라벨, 수[, 키]) — 큰 가는 숫자 줄(앱 「진행 중 N · 보관 M」을 나눠 놓음)."""
    out = []
    for p in pairs:
        out.append(f'<span class="k">{p[0]}</span>{num(p[1], p[2] if len(p) > 2 else "")}')
    return '<div class="vf-1-tally">' + "".join(out) + "</div>"


def r(title, sub="", icon=None, end="", cls="", attrs="", chev=False, cell=None, two=False):
    """줄 — 판 안에서는 평평(판의 높이를 따름). cls "on" = 지금 항목(남청 면 + 왼쪽 3dp)."""
    if cell is not None:
        ico = cell
    elif icon:
        ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>'
    else:
        ico = ""
    sb = f'<i{" class=two" if two else ""}>{sub}</i>' if sub else ""
    en = f'<span class="end">{end}</span>' if end else ""
    cv = f'<span class="chv">{ic("chevr", 15, 1.6)}</span>' if chev else ""
    c = "vf-1-r" + (" " + cls if cls else "")
    return f'<div class="{c}" {attrs}>{ico}<span class="tx"><b>{title}</b>{sb}</span>{en}{cv}</div>'


def fab(label, icon, style="", attrs=""):
    """떠 있는 단추 = h2 알약(그림자는 감싼 칸에)."""
    st = f' style="{style}"' if style else ""
    return f'<span class="vf-1-fab vf-1-ds2 vf-1-p"{st}>{pill(label, "pr", icon=icon, attrs=attrs)}</span>'


def menu_panel(rows_html, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="v4-pn vf-1-mn vf-1-flat {cls}"{st}>{rows_html}</div>'


def dim(cls=""):
    return f'<div class="v4-dim {cls}"></div>'


def sheet_title(title):
    """시트 제목 = 남청 붓질 띠(떠 있는 판의 제목 — vf.band 450, 150 늦게)."""
    return band(title, tag="div").replace('class="v4-h"', 'class="v4-h vf-1-st"', 1)


def dialog(title, body, ok="삭제"):
    return ('<div class="v4-pn v4-dlg vf-1-dlg vf-1-in" role="dialog" aria-modal="true">' + band(title, sm=True)
            + f'<p class="d">{body}</p><div class="v4-acts">' + pill("취소") + pill(ok, "dg") + "</div></div>")


def empty(title, body, actions=""):
    return f'<div class="vf-1-empty"><b>{title}</b><p>{body}</p>{actions}</div>'


def main_panel(cur="서재", perm=False, counts=("진행 중 5", "4")):
    """앱 패널 — Civilight · 짧은 금 선 → 사무소 · 서재 · 즐겨찾기 · 조사 수첩 → 구분선 → 기밀 서고 → (빈 칸) → 웹에 연결 · 설정."""
    def rr(t, i, end=""):
        return r(t, icon=i, end=end, cls="on" if t == cur else "")
    inner = ('<div class="nm">Civilight</div><div class="ln"></div>'
             + rr("사무소", "hour") + rr("서재", "book", counts[0]) + rr("즐겨찾기", "vf-1-staro", counts[1]) + rr("조사 수첩", "vf-1-books")
             + "<hr>" + rr("기밀 서고", "lock") + '<span class="vf-1-sp"></span>' + rr("웹에 연결", "vf-1-qr") + rr("설정", "set"))
    if perm:
        return f'<div class="vf-1-pn vf-1-flat vf-1-h1 perm">{inner}</div>'
    return f'<div class="v4-pn v4-drw vf-1-pn vf-1-flat vf-1-in">{inner}</div>'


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
    return (f'<div class="{cls}" data-bud="{bud}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga" data-bgc="{STAGE}"{ex}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus{" on" if pon else ""}" data-vf1="new" aria-label="새 프로젝트"{pst}>{ic("plus", 22, 1.6)}</button></div>')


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
    prev = f'<button type="button" class="vf-1-rd{" off" if k == 0 else ""}" data-hm="prev" aria-label="이전 프로젝트">{ic("vf-1-l", 18, 1.6)}</button>'
    nxt = f'<button type="button" class="vf-1-rd{" off" if k >= N else ""}" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button>'
    opn = f'<span class="vf-1-ds2 vf-1-p vf-1-open">{pill("열기", "pr", icon="book", cls="hmgo", attrs='data-vf1="open"')}</span>'
    new = f'<span class="vf-1-ds2 vf-1-p vf-1-newb">{pill("새 프로젝트", "pr", icon="plus", attrs="data-vf1=new")}</span>'
    if live:
        mid = opn + new.replace('class="vf-1-ds2', 'class="vf-1-hide vf-1-ds2', 1)
    else:
        mid = opn if k < N else new
    return f'<div class="vf-1-ctl">{prev}{mid}{nxt}</div>'


def top_icons():
    return (f'<div class="vf-1-tp"><button type="button" class="vf-1-ib" aria-label="사이드 패널 열기">{ic("menu", 19, 1.5)}</button>'
            f'<button type="button" class="vf-1-ib" aria-label="서재">{ic("book", 19, 1.5)}</button></div>')


def home_ui(k=0, live=False, empty_=False, icons=True):
    tp = top_icons() if icons else ""
    if empty_:
        bt = ('<div class="vf-1-bt"><div class="vf-1-plate st"><div class="vf-1-emp"><b>사무소가 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span></div></div>'
              + f'<span class="vf-1-ds2 vf-1-p">{pill("서재로", "pr", icon="book")}</span></div>')
    else:
        texts = "".join(hmt(i, show=(i == k)) for i in range(N + 1)) if live else hmt(k, True)
        bt = f'<div class="vf-1-bt"><div class="vf-1-plate st"><div class="hmts">{texts}</div></div>{ctl(k, live)}{dots(None if live else k)}</div>'
    return f'<div class="vf-1-ui">{tp}{bt}</div>'


def new_sheet(hidden=False, typed=""):
    h = " vf-1-hide" if hidden else ""
    if typed:
        f1 = f'<div class="v4-in on"><span class="lb">제목</span>{typed}<span class="cur"></span></div>'
    else:
        f1 = '<div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
    return (f'<div class="v4-dim vf-1-shdim vf-1-in{h}" data-vf1="cancel"></div>'
            f'<div class="v4-pn v4-sheet vf-1-sh vf-1-in{h}"><span class="hdl"></span>' + sheet_title("새 프로젝트")
            + f'<div class="vf-1-fl">{f1}<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
            + '<div class="v4-acts half">' + pill("취소", attrs='data-vf1="cancel"') + pill("만들기", "pr", attrs='data-vf1="cancel"') + "</div></div>")


def arrange(hidden=False, open_row=None, removed=None, live=True, lift=None):
    """사무소 정리(길게 누르기). open_row = 처음부터 ⋮ 메뉴를 펼친 줄, removed = 이미 뺀 줄(알림이 뜬 모습), lift = 끄는 중인 줄."""
    cnt = N - (1 if removed is not None else 0)
    done = pill("완료", "pr", attrs='data-vf1="done"')
    tb = (f'<div class="v4-top"><button type="button" class="ld" data-vf1="done" aria-label="닫기" style="background:none">{needle_x(18)}</button>'
          f'<span class="tt"><small class="vf-1-sub">즐겨찾기 {num(cnt, "fav")}개</small><b>사무소 정리</b></span>{done}</div>')
    rows = ""
    for i, t in enumerate(PROJ):
        if removed is not None and i == removed:
            continue
        lc = " lift" if lift == i else ""
        st = ' style="transform:translateY(-14px)"' if lift == i else ""
        rows += (f'<div class="vf-1-r vf-1-h1 vf-1-arow{lc}" data-i="{i}"{st}><span class="vf-1-gr" aria-label="끌어서 순서 바꾸기">{ic("vf-1-grip", 16, 1)}</span>'
                 f'<span class="vf-1-mcv">{art(t[3], 28, 39)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<button type="button" class="vf-1-mo2" data-amo aria-label="메뉴">{ic("v4_more", 17, 1.6)}</button></div>')
    tail = f'<div class="vf-1-tail">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = menu_panel("", cls="vf-1-amn") if live else ""
    ts = toast("사무소에서 뺐어요", action="되돌리기", cls="vf-1-ats" + (" on vf-1-in" if removed is not None else ""), style="bottom:18px")
    h = " vf-1-hide" if hidden else ""
    op = f' data-open="{open_row}"' if open_row is not None else ""
    return (f'<div class="vf-1-ar{" vf-1-live" if live else ""}{h}"{op}>{tb}{GLOW}<div class="bd">'
            + '<div class="vf-1-hint">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
            f'<div class="vf-1-list">{rows}</div>{tail}</div>{mn}{ts}</div>')


def hph(f, start=0):
    return f.replace('class="ph ', f'data-hmp="fb" data-start="{start}" data-face="0" class="ph hm vf-1-hph ', 1)


def home_live():
    trA = '<div class="vf-1-stk" style="position:absolute;inset:0">' + sw(stage(1, 0)) + home_ui(0, live=True) + "</div>"
    trB = '<div class="v4-v v4-s">' + ov_inner() + "</div>"
    body = ('<div class="v4-v v4-s">'
            f'<div class="lqt tr-hmopen vf-1-lqt" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{trB}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            + new_sheet(hidden=True) + arrange(hidden=True) + "</div>")
    f = fig(body, cls="vf-1-h",
            label="① 사무소 — 기본 (눌러 보기 · 앱 무대 원본)",
            sub="무대는 앱 효과 원본(유리 모래시계)을 남흑 바탕으로. 무대 위에 높이가 둘 놓인다: 이름 · 소개 · 날짜는 h1 판(#1d1f2c + 윗선 + 그림자 한 단 — 글자 그림자는 뺌), ‹ 열기 › 는 h2(원 38px · 아이보리 알약에 떠 있는 그림자). "
                "무대 위 ≡ · 서재 아이콘과 점 줄은 h0(앱 그대로 링 · 바탕 없음). 좌우로 끌거나 ‹ › 로 넘기면 글이 판 안에서 바뀌고, 끝 칸에서 빛이 꺼지며 가운데 h2 「+」. "
                "「열기」 → 앱 녹는 전환 그대로 개요. 무대를 0.5초 길게 = 사무소 정리가 무대 위로 떠오름(vf.rise 300). 단추를 누르면 1px 내려앉고 그림자가 한 단 줄어든다(vf.press 100).")
    f = f.replace("</figcaption>", btns('<button type="button" data-vf1b="back">개요에서 돌아가기(거꾸로)</button>') + "</figcaption>", 1)
    return hph(f)


def home_sheet():
    body = '<div class="v4-v v4-s vf-1-stk">' + sw(stage(0, N, static=True)) + home_ui(N) + new_sheet() + "</div>"
    return rpl(fig(body, cls="vf-1-h", label="② 끝 칸 「+」 → 「새 프로젝트」 시트",
                   sub="끝 칸(빛 꺼짐 · 가운데 h2 「+」 · 아래 판 「새 프로젝트」)에서 누르면. 덮개 = 앱 값 검정 .32(무대 위도 같은 값 · 앱은 뒤 흐림 16dp 함께 — 시안은 흐림 없이). 시트 = h2(#23263a · 1px 윗선 · 그림자 0 8 24 .55 + 0 2 6 .4 — 테는 없앰). "
                       "제목 「새 프로젝트」 뒤 남청 붓질 띠가 시트가 다 오른 뒤 그어짐(vf.band 450, 150 늦게). 입력칸 = h0(시트 안에서 한 단 들어간 남흑 칸 + #8c8c8c 테), 입력 중 칸 = 앱 보라 테 · 라벨 · 커서. "
                       "오름 450ms 강조 감속 — 그림자가 h1에서 h2로 자라며 · 내림 300ms 강조 가속(vf.sheet). 글은 앱 그대로.",
                   tag="(새 효과) 떠오름 그림자"))


def home_arrange():
    body = '<div class="v4-v v4-s">' + arrange(open_row=0) + "</div>"
    return rpl(fig(body, cls="vf-1-h", label="③ 사무소 정리 — ⋮ 메뉴 · 끌기 (눌러 보기)",
                   sub="①에서 길게 누르면 이 화면이 무대 위로 떠오른다(scale .98 → 1 + 투명도, 300ms — 앱은 아래에서 1/10 미끄러짐 320ms). 바닥 = h0 남흑 · 위 막대 = h1(2단 머리: 위 줄 앱 부제 「즐겨찾기 4개」 / 「사무소 정리」 · 바늘 ✕ · 아이보리 「완료」). "
                       "줄 57px(72dp) = h1 판, 사이 6px로 판이 하나씩 떨어져 보인다. 왼쪽 손잡이를 끌면 그 줄이 h2로 떠오르고(vf.lift 150) 손을 따라 자리를 바꾼다. ⋮ → h2 메뉴(150ms, 첫 줄 「앞으로 옮기기」 꺼짐 .38). "
                       "「즐겨찾기에서 빼기」 → 줄이 빠지고 h2 괘선 알림 「사무소에서 뺐어요 · 되돌리기」.",
                   tag="(새 효과) 끌기 떠오름"))


def home_removed():
    body = '<div class="v4-v v4-s">' + arrange(removed=2, live=False, lift=1) + "</div>"
    return rpl(fig(body, cls="vf-1-h", label="④ 확인 창 자리 — 사무소는 알림 + 되돌리기 · 끄는 줄",
                   sub="사무소에는 확인 창이 없다(앱 그대로 — 빼기는 되돌릴 수 있어 알림으로 받음, HomeArrange.kt 141–150). 빼고 난 모습: 위 줄 「즐겨찾기 3개」 · 줄 셋 · "
                       "h2 괘선 알림(위 · 아래 1px 괘선이 가운데에서 양쪽으로 300ms — vf.rule · 가운데 마름모) + 「되돌리기」 먹 알약 38px, 앱처럼 길게(10초). "
                       "둘째 줄은 끄는 중(h2 — 면 #23263a · 그림자 0 8 24): 아래 h1 줄보다 한 단 위라 겹쳐도 어느 것이 손에 있는지 보인다.",
                   tag="(새 효과) 괘선 그어짐"))


def home_empty():
    body = '<div class="v4-v v4-s vf-1-stk">' + sw(stage(0, N, static=True)) + home_ui(empty_=True) + "</div>"
    return fig(body, cls="vf-1-h", label="⑤ 빈 사무소 — 즐겨찾기가 없을 때",
               sub="빛 꺼진 무대 가운데 h2 「+」(앱 그대로 — 누르면 새 프로젝트), 아래 h1 판에 세리프 「사무소가 비어 있어요」 18px + 안내 11px, 그 밑 h2 아이보리 「서재로」. "
                   "‹ › · 점 줄은 없다(앱 그대로). 그림을 더하지 않았다.")


def home_light():
    tb = ('<div class="vf-1-sb"></div><div class="v4-top"><span class="ld">' + ic("menu", 18, 1.5) + '</span><span class="tt"><b>사무소</b></span>'
          f'<span class="ib">{ic("book", 18, 1.5)}</span></div>')
    st = '<div class="vf-1-stg vf-1-stk">' + sw(stage(1, 1, static=True)) + home_ui(1, icons=False) + "</div>"
    body = '<div class="v4-v v4-s">' + st + tb + '<div class="vf-1-nvs"><i></i></div></div>'
    return fig(body, dark=False, cls="vf-1-h", label="⑥ 밝게 — 「무대 안」 배치",
               sub="앱은 밝은 테마에서도 무대가 어둡다(StageInk — Home.kt 162–169, 489–509). 테마를 따르는 곳은 위 막대와 맨 아래 시스템 막대 높이(19px)뿐 — 위 막대 = 밝은 h1(#FCFCFC + 그림자 0 1 2 .08 · 0 2 6 .06)이 아이보리 위에 얹혀 무대 쪽으로 옅은 그림자를 드리운다. "
                   "무대 위 판 · 단추는 어둡게와 같은 값(테마와 무관). 위 막대는 한 줄(앱 제목 그대로 — 위에 얹을 앱 글이 없음).")


def home_wide():
    sums = ""
    for k in range(N + 1):
        if k < N:
            n, intro, d, _cv, ch, wk, _c = PROJ[k]
            rc = "".join(f'<div class="vf-1-rc vf-1-tap"><span class="vf-1-dia">{c}</span></div>' for c in RECENT_CH[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><b>{n}</b>'
                     f'<span class="i">{intro}</span><small>{d} · 원고 {ch}장 · 위키 {wk}</small>'
                     + f'<div class="vf-1-sl">최근에 쓴 곳</div>{rc}<span class="vf-1-ds2 vf-1-p">' + pill("열기", "pr", icon="book") + "</span></div>")
        else:
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="true"><b>새 프로젝트</b>'
                     '<span class="i">여기서 새 프로젝트를 시작해요</span><small>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</small>'
                     + '<span class="vf-1-ds2 vf-1-p">' + pill("새 프로젝트", "pr", icon="plus", attrs='data-vf1="new"') + "</span></div>")
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i style="background:{PROJ[k][6]}"></i>{PROJ[k][0]}</button>' for k in range(N))
    summ = (f'<div class="vf-1-sum vf-1-h1"><span class="vf-1-ib vf-1-lib">{ic("book", 18, 1.5)}</span>'
            f'<div class="hmsums">{sums}</div><div class="vf-1-sl">프로젝트 바로 가기</div><div class="hmjs"><span class="vf-1-ind" aria-hidden="true"></span>{jump}</div></div>')
    area = (f'<div class="vf-1-warea"><button type="button" class="vf-1-rd off" data-hm="prev" aria-label="이전 프로젝트">{ic("vf-1-l", 18, 1.6)}</button>'
            f'{dots()}<button type="button" class="vf-1-rd" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button></div>')
    body = ('<div class="v4-v v4-s vf-1-w">' + sw(stage(1, 0, wide_=True), style="left:213px")
            + main_panel("사무소", perm=True) + summ + area + "</div>")
    f = wfig(body, cls="vf-1-h", label="⑦ 펼친 화면(폴드8 안쪽) — 패널 · 무대 · 옆 요약 (눌러 보기)",
             sub="앱 그대로 왼쪽 패널이 늘 보인다(≡ 없음). 늘 보이는 패널과 요약 판은 화면의 일부라 h1(떠 있는 서랍 h2와 구별), 무대 위 ‹ › 는 h2. 요약 판은 앱의 반투명 판 대신 불투명 h1(유리처럼 보이지 않게). "
                 "지금 「사무소」 · 바로 가기 지금 줄 = 남청 면 + 왼쪽 3dp 띠. 「최근에 쓴 곳」 장 셋 = ◆ 줄 38px, 메타 「날짜 · 원고 N장 · 위키 N」은 앱 그대로 한 줄. 앞 작은 점 = 앱 모래시계 빛 색. 넘기거나 바로 가기를 눌러 보세요.")
    return f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph hm vf-1-hph ', 1)


HOME_JS = r"""<script>
window.VF1=window.VF1||(()=>{
  const rm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay=(el,c='vf-1-in')=>{if(!el)return;el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
  const stag=el=>replay(el,'vf-1-go');
  // 숫자 — 값만 바뀜(F에는 숫자 움직임 토큰이 없음)
  const bump=(el,val)=>{if(!el)return;const cur=el.querySelector('.v');if(!cur)return;const old=cur.textContent;val=String(val);if(old===val)return;
    cur.textContent=val;return;
    el.querySelectorAll('.o').forEach(x=>x.remove());el.classList.remove('up','dn');
    const o=document.createElement('span');o.className='o';o.textContent=old;el.appendChild(o);cur.textContent=val;void el.offsetWidth;
    el.classList.add((+val)>(+old)?'up':'dn');setTimeout(()=>{o.remove();el.classList.remove('up','dn');},240);};
  const arm=()=>{
    document.querySelectorAll('[data-vf1r]').forEach(b=>b.addEventListener('click',()=>{const f=b.closest('figure');
      f.querySelectorAll('.vf-1-in').forEach(x=>replay(x));f.querySelectorAll('.vf-1-go').forEach(stag);}));
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const f=e.target;f.querySelectorAll('.vf-1-in').forEach(x=>replay(x));
      f.querySelectorAll('.vf-1-go').forEach(stag);io.unobserve(f);}}),{threshold:.45});
    document.querySelectorAll('figure[data-vf1auto]').forEach(f=>io.observe(f));};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',arm);else arm();
  return {rm,replay,stag,bump};
})();
document.addEventListener('DOMContentLoaded',()=>{
  const MAP={'유리등 항로':'은빛 궁전의 밤','소금 공국 연대기':'왕립 감찰원 기록','잿빛 정원의 아이들':'동쪽 회랑의 편지','등대지기 노트':'실버리움 연구 노트'};
  const fix=s=>{let o=s||'';for(const k in MAP)o=o.split(k).join(MAP[k]);return o;};
  const P=__PROJ__, N=P.length;
  // 「열기」 녹는 전환 — 묶음의 data-lq2 「tr:hmopen」은 같은 이름의 다른 보기까지 함께 돌리므로, 내 보기에만 진행을 건다
  const fill=(ph,k)=>{ph.querySelectorAll('.vf-1-ovn').forEach(x=>x.textContent=P[k][0]);ph.querySelectorAll('.vf-1-ovi').forEach(x=>x.textContent=P[k][1]);
    ph.querySelectorAll('.trB .vf-1-ocv svg.art').forEach(x=>{const t=document.createElement('template');t.innerHTML=P[k][2];x.replaceWith(t.content.firstElementChild);});};
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const melt=(ph,back)=>{const l=L(),cv=ph.querySelector('.vf-1-lqt canvas.lqo'),v=l&&cv?l.views.find(x=>x.el===cv):null;if(!v)return;
    const at=v.t||0;if(back&&at<.5)return;if(!back&&at>.5)return;v.freeze=null;
    if(VF1.rm()){const h=ph.querySelector('.vf-1-lqt');h.style.transition='opacity 150ms linear';h.style.opacity='0';
      setTimeout(()=>{v.an={m:{t0:-1e9,dur:1,rev:!!back}};v.dirty=true;l.freeze('.vf-1-nil',null);h.style.opacity='1';},150);return;}
    const d=back?1500:1800;v.an={m:{t0:performance.now(),dur:d,rev:!!back}};v.dirty=true;l.freeze('.vf-1-nil',null);
    setTimeout(()=>{v.dirty=true;l.freeze('.vf-1-nil',null);},d+60);};
  document.querySelectorAll('[data-vf1b=back]').forEach(b=>b.addEventListener('click',()=>{const ph=b.closest('figure').querySelector('.ph');if(ph)melt(ph,true);}));
  document.querySelectorAll('.ph.vf-1-hph').forEach(ph=>{
    const sw=ph.querySelector('.hmsw');
    const tidy=()=>{if(sw){const a=sw.getAttribute('aria-label'),b=fix(a);if(a!==b)sw.setAttribute('aria-label',b);}
      const lv=ph.querySelector('.hmlive');if(lv){const t=fix(lv.textContent);if(t!==lv.textContent)lv.textContent=t;}};
    if(sw)new MutationObserver(tidy).observe(sw,{attributes:true,attributeFilter:['aria-label']});
    const lv=ph.querySelector('.hmlive');if(lv)new MutationObserver(tidy).observe(lv,{childList:true,characterData:true,subtree:true});tidy();
    const cur=()=>{const t=ph.querySelector('.hmt[aria-hidden="false"],.hmsum[aria-hidden="false"]');return t?+t.dataset.k:0;};
    // 지금 항목 표시(바로 가기) — 줄 사이를 미끄러져 옮겨 감
    const ind=ph.querySelector('.vf-1-ind'), js=[...ph.querySelectorAll('.hmj')];
    const moveInd=k=>{if(!ind)return;const j=js[k];if(!j){ind.style.opacity='0';return;}ind.style.opacity='1';ind.style.transform=`translateY(${j.offsetTop}px)`;};
    let last=-1;
    const sync=()=>{const k=cur();if(k===last)return;last=k;
      ph.querySelectorAll('[data-hm=prev]').forEach(b=>b.classList.toggle('off',k===0));
      ph.querySelectorAll('[data-hm=next]').forEach(b=>b.classList.toggle('off',k>=N));
      ph.querySelectorAll('.vf-1-open').forEach(b=>b.classList.toggle('vf-1-hide',k>=N));
      ph.querySelectorAll('.vf-1-newb').forEach(b=>b.classList.toggle('vf-1-hide',k<N));
      js.forEach((j,i)=>j.classList.toggle('on',i===k));moveInd(k);};
    ph.querySelectorAll('.hmt,.hmsum').forEach(t=>new MutationObserver(sync).observe(t,{attributes:true,attributeFilter:['aria-hidden']}));
    sync();
    const sh=ph.querySelector('.vf-1-sh'),shd=ph.querySelector('.vf-1-shdim'),ar=ph.querySelector('.vf-1-ar');
    const sheet=on=>{if(!sh)return;if(on){sh.classList.remove('vf-1-hide','vf-1-out');shd.classList.remove('vf-1-hide');VF1.replay(sh);VF1.replay(shd);}
      else{sh.classList.remove('vf-1-in');sh.classList.add('vf-1-out');shd.classList.add('vf-1-hide');setTimeout(()=>{sh.classList.add('vf-1-hide');sh.classList.remove('vf-1-out');},VF1.rm()?150:300);}};
    const openAr=()=>{if(!ar)return;ar.classList.remove('vf-1-hide');VF1.replay(ar);};
    ph.addEventListener('click',e=>{const b=e.target.closest('[data-vf1]');if(!b)return;const a=b.dataset.vf1;
      if(a==='new')sheet(true);
      else if(a==='cancel')sheet(false);
      else if(a==='done'&&ar&&ph.querySelector('.lqt'))ar.classList.add('vf-1-hide');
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
  document.querySelectorAll('.vf-1-ar.vf-1-live').forEach(ar=>{
    const list=ar.querySelector('.vf-1-list'),mn=ar.querySelector('.vf-1-amn'),ts=ar.querySelector('.vf-1-ats'),cnt=ar.querySelector('[data-cnt=fav]');
    let open=null,undo=null,tt=null;
    const rows=()=>[...list.querySelectorAll('.vf-1-arow')];
    const li=(a,t,i,off)=>`<div class="vf-1-r${off?' off':''}" data-act="${a}"><span class="ico">${MI[i]}</span><span class="tx"><b>${t}</b></span></div>`;
    const close=()=>{mn.classList.remove('on');open=null;};
    const show=r=>{const rs=rows(),i=rs.indexOf(r);open=r;
      mn.innerHTML=li('up','앞으로 옮기기','up',i===0)+li('dn','뒤로 옮기기','dn',i===rs.length-1)+li('lib','서재에서 보기','book')+'<hr>'+li('rm','즐겨찾기에서 빼기','star');
      mn.classList.add('on');VF1.replay(mn);
      const k=ar.getBoundingClientRect().width/ar.offsetWidth,rr=r.getBoundingClientRect(),a=ar.getBoundingClientRect();
      let top=(rr.bottom-a.top)/k-6;const h=mn.offsetHeight;if(top+h>ar.offsetHeight-8)top=(rr.top-a.top)/k-h+6;mn.style.top=top+'px';};
    const count=()=>VF1.bump(cnt,rows().length);
    const say=()=>{ts.classList.add('on');VF1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},10000);};
    ar.addEventListener('click',e=>{
      const m=e.target.closest('[data-amo]'),a=e.target.closest('[data-act]'),u=e.target.closest('.vf-1-ats .v4-pill');
      if(a&&open){const r=open,v=a.dataset.act;close();
        if(v==='up'&&r.previousElementSibling)list.insertBefore(r,r.previousElementSibling);
        if(v==='dn'&&r.nextElementSibling)list.insertBefore(r.nextElementSibling,r);
        if(v==='rm'){undo={r,next:r.nextElementSibling};r.remove();count();say();}
        return;}
      if(m){show(m.closest('.vf-1-arow'));return;}
      if(mn.classList.contains('on')){close();return;}
      if(u&&undo){list.insertBefore(undo.r,undo.next);undo=null;count();ts.classList.remove('on');}
    });
    if(ar.dataset.open!=null)requestAnimationFrame(()=>show(rows()[+ar.dataset.open]));
    // 끌기 — 손잡이를 잡으면 그 줄이 h2로 떠오르고(vf.lift 150) 손을 따라 자리를 바꾼다
    list.addEventListener('pointerdown',e=>{const g=e.target.closest('.vf-1-gr');if(!g)return;const rw=g.closest('.vf-1-arow');e.preventDefault();close();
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
HOME_JS = (HOME_JS.replace("__PROJ__", json.dumps([[p[0], p[1], art(p[3], 86, 48)] for p in PROJ], ensure_ascii=False))
           .replace("__MI__", json.dumps({"up": ic("vf-1-up", 17, 1.5), "dn": ic("vf-1-dn", 17, 1.5), "book": ic("book", 17, 1.5),
                                          "star": ic("vf-1-staro", 17, 1.5)}, ensure_ascii=False)))

HOME_REF = [
    ("높이 세 단계", "h0 바닥 · h1 판 · h2 떠 있음 — 그림자 2겹 + 1px 윗선", "게임 근거 없음 — 1판 「지나치게 평면」 평에 대한 답(변형 F의 뜻)", "앱도 표지 · 이어 쓰기 카드에 그림자 1dp(LibraryShelf.kt 171 · 295) — 그 한 단을 셋으로 나눠 씀"),
    ("바탕 · 무대", "앱 효과 원본(유리 모래시계 · 녹는 「열기」), 바탕만 남흑 #16171f", "남흑 바탕: 설정 · 확인 창 · 의뢰 상세 · 캐릭터 · 편지 — 5", "무대 · 빛 색 · 끝 칸 빛 꺼짐 · 넘기기 320ms · 「열기」 1800ms(Home.kt · core/effects)"),
    ("아래 글", "h1 판에 이름 · 소개 · 날짜(StageInk 색 그대로, 글자 그림자 뺌)", "짙은 판 + 윗선: 의뢰 상세 판 · 확인 창 판 — 2(높이 문법 자체는 근거 없음)", "글 · 순서 · 건너뛰는 페이드(Home.kt 612–676)"),
    ("‹ 열기 › · 「+」 · 서재로", "h2 — 원 38px · 아이보리 육각 알약 · 원 50px", "육각 알약: 뽑기 · 관찰 · 의뢰 · 확인 창 · 가상 실험 — 5", "RoundIcon 48dp · StageButton · PlusOnStage 64dp(Home.kt 593–660)"),
    ("새 프로젝트 시트", "h2 시트 · 붓질 띠 제목 · h0 입력칸(보라 포커스) · 먹 | 아이보리 알약", "붓질 띠: 확인 창 · 도움말 창 · 위험 레이더 · 모티브 · 의뢰 상세 — 5", "제목 · 한 줄 소개 · 취소 | 만들기(Library.kt 485–530)"),
    ("사무소 정리", "h0 바닥이 무대 위로 떠오름 · 위 막대 h1 2단 머리 · 줄 h1 판 · 끄는 줄 h2 · 메뉴 h2", "2단 머리: 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "제목 · 부제 「즐겨찾기 N개」 · 안내 · 메뉴 넷 · 꺼짐 조건(HomeArrange.kt 155–172, 342–347)"),
    ("알림", "h2 괘선 사이 알림 + 먹 알약", "토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "스낵바 「사무소에서 뺐어요 · 되돌리기」 · 길게(141–150)"),
    ("펼친 화면", "늘 보이는 패널 · 요약 판 = h1 · 지금 = 남청 면 + 3dp · 최근에 쓴 곳 ◆", "지금 항목 남청: 의뢰 목록 · 캐릭터 레일 · 일정 · 상점 탭 — 4 / ◆ — 4", "패널 늘 보임 · 요약 판 구성 · 최근에 쓴 곳 = 장 셋(Home.kt 752–870)"),
]

HOME_SPEC = [
    ("h1 판(무대 아래 글)", "좌우 12px · 안쪽 10 · 12 · 11px · 면 #1d1f2c · 윗선 1px rgba(255,255,255,.07) · 그림자 0 1 0 .5 + 0 2 6 .35 · 글 19 / 11 / 9.5px", "—", "판은 그대로, 글만 앱 페이드로 바뀜"),
    ("‹ › (h2)", "38px 원 · 면 #23263a · 윗선 .10 · 그림자 0 8 24 .55 + 0 2 6 .4 · 간격 11px(14dp)", "눌림 = 1px 아래 + 그림자 h1 · 꺼짐 .35 + 그림자 없음", "눌림 100ms (0.2, 0, 0, 1)"),
    ("아이보리 알약(h2)", "38px · 글 12.5px 500 · 감싼 칸에 drop-shadow 0 8 12 .55 + 0 2 3 .4(clip-path라 box-shadow 대신)", "눌림 = 1px 아래 + 그림자 h1", "100ms"),
    ("「+」(h2)", "50px(64dp) 원 · 면 #23263a · 그림자 h2", "—", "앱 0.92 → 1배 그대로"),
    ("시트(h2)", "면 #23263a · 윗선 .10 · 테 없음 · 안쪽 8 · 16 · 16px · 띠 제목 17px · 칸 사이 13px", "입력칸 h0 #16171f + 테 #8c8c8c · 포커스 = 보라 #C4B8F4 1px + 안쪽 1px", "오름 450ms (0.05, 0.7, 0.1, 1) 그림자 h1 → h2 · 내림 300ms (0.3, 0, 0.8, 0.15) · 띠 450ms 150 늦게"),
    ("정리 줄(h1)", "57px(72dp) · 사이 6px · 손잡이 38×46 · 표지 32×43 + 금 머리카락 액자 · ⋮ 38×46", "끄는 중 = h2(면 #23263a · 그림자 h2) · 꺼진 메뉴 줄 .38", "떠오름 150ms(vf.lift) · 화면 들어옴 300ms scale .98 → 1"),
    ("메뉴(h2)", "폭 176px · 줄 38px(앱 48dp) · 구분선 1px", "꺼짐 .38", "150ms scale .98 → 1 + 그림자 h1 → h2(오른쪽 위 기준)"),
    ("알림(h2)", "높이 ≥ 38px · 괘선 1px(양 끝 옅게) + 마름모 5px · 글 11.5px", "「되돌리기」 먹 알약 38px", "떠오름 300ms · 괘선 300ms (0.2, 0, 0, 1) · 글 150 늦게 · 10초"),
    ("덮개", "검정 .32 하나(어둡게 · 밝게 같음 — 앱 Backdrop 59–87, 흐림 되는 기기는 뒤 흐림 16dp 함께 · .40은 흐림 못 쓰는 기기만. 시안은 흐림 없이)", "—", "열기 200ms · 닫기 150ms"),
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
CW, CH_ = 76, 101   # 액자(1px + 안쪽 2px)를 더하면 82px


def cover(kind, w, h):
    return f'<span class="vf-1-cv">{art(kind, w, h)}</span>'


def book(b, w=CW, h=CH_, writing=False):
    st = f'<span class="vf-1-st2">{ic("vf-1-starf", 10, 1.2)}</span>' if b["fav"] else ""
    wr = '<span class="vf-1-dot" style="display:inline-block;margin-left:4px;vertical-align:-1px"></span>' if writing else ""
    return (f'<div class="vf-1-bk" data-id="{b["id"]}" style="width:{w + 6}px">{cover(b["k"], w, h)}'
            f'<span class="vf-1-cp"><span class="vf-1-tl">{st}{b["t"]}{wr}</span><i>{b["d"]}</i>'
            f'<span class="vf-1-mo" data-mo aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></span></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def lib_hero(pillar=False):
    cvw = 92 if pillar else 62
    q = ('<div class="vf-1-q"><div><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>')
    return (f'<div class="vf-1-hero vf-1-h1 vf-1-p" data-hero><div class="vf-1-r1">{cover("palace", cvw, int(cvw * 4 / 3))}'
            '<div class="vf-1-inf"><span class="vf-1-lb">이어 쓰기</span><span class="vf-1-t">은빛 궁전의 밤</span>'
            '<span class="vf-1-ch"><span class="vf-1-dot"></span>2장 · 연회 다음 날</span>'
            '<span class="vf-1-me">오늘 9:41 · 원고 3장 · 위키 12</span></div></div>'
            + q + pill("이어 쓰기", "pr", icon="quill", cls="wd") + "</div>")


def lib_head(tab=0, active=5, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="vf-1-hd"><h3>{t}</h3><span class="vf-1-ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div>'


def lib_top(lead=True):
    ld = f'<span class="ld">{ic("menu", 18, 1.5)}</span>' if lead else ""
    return (f'<div class="v4-top">{ld}<span class="tt"><small>CIVILIGHT</small><b>서재</b></span>'
            f'<span class="ib">{ic("vf-1-fopen", 18, 1.5)}</span></div>')


def lib_counts(a=5, rr=1):
    return tally(("진행 중", a, "act"), ("보관", rr, "arc"))


def library_body(tab=0, extra=""):
    return ('<div class="v4-v v4-s">' + lib_top() + '<div class="vf-1-lsc">' + lib_counts()
            + lib_hero() + lib_head(tab) + f'<div class="vf-1-shelf">{shelf_books(tab)}</div></div>'
            + GLOW + fab("새 프로젝트", "plus") + extra + "</div>")


def lib_menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(r("즐겨찾기 해제" if fav else "즐겨찾기에 추가", icon=("vf-1-starf" if fav else "vf-1-staro"), attrs='data-act="fav"'))
    rows.append(r("이름 · 소개 수정", icon="vf-1-edit", attrs='data-act="ren"'))
    rows.append(r("파일로 내보내기", icon="vf-1-export", attrs='data-act="exp"'))
    if not archived:
        rows.append(r("보관", icon="vf-1-arch", attrs='data-act="arc"'))
    else:
        rows.append(r("되돌리기", icon="vf-1-unarch", attrs='data-act="res"'))
        rows.append(r("삭제", icon="vf-1-del", cls="dg", attrs='data-act="del"'))
    return "".join(rows)


def lib_live():
    extra = menu_panel("", cls="vf-1-lmn") + toast("「회색 탑의 겨울」을 보관했어요", action="되돌리기", cls="vf-1-lts")
    return fig(library_body(0, extra), cls="vf-1-live vf-1-l",
               label="① 서재 — 기본 (눌러 보기)",
               sub="세 높이: 바닥 h0(남흑 + 위쪽 무대 빛) — 숫자 줄 · 구역 머리 / 판 h1 — 위 막대 · 이어 쓰기 카드 · 책 표지(앱 금 머리카락 액자 + 그림자 한 단) / 떠 있음 h2 — 「새 프로젝트」 · 메뉴 · 알림. "
                   "위 막대 2단 머리(「CIVILIGHT」 / 「서재」), 앱 「진행 중 5 · 보관 1」은 큰 금 숫자 26px. 카드 · 표지를 누르면 1px 내려앉는다(vf.press). "
                   "⋮ 또는 표지를 길게 → h2 메뉴(150ms 떠오름). 「보관」 → 책이 빠지고 숫자 5 → 4 · 1 → 2, h2 괘선 알림 + 「되돌리기」. 「보관 1 ›」 → 같은 자리에 보관 책장.")


def lib_drawer():
    return rpl(fig(library_body(0, dim("vf-1-in") + main_panel("서재")), cls="vf-1-l",
                   label="② ≡ → 서재 패널 (서랍 = h2)",
                   sub="≡ 로 여는 앱 패널(폭 240px = 304dp) = h2 서랍: 면 #23263a · 그림자가 오른쪽 h1 화면 위로 떨어진다(덮개 .32). 「Civilight」 세리프 17px + 앱 짧은 금 선 · 줄 46px은 서랍 높이를 따라 평평. "
                       "지금(서재) = 남청 면 #283152 + 왼쪽 3dp #8FB2F2 + 굵게(앱 보라 막대 자리). 들어옴 450ms 강조 감속(vf.sheet). 순서 · 글 · 끝 숫자 · 구분선 · 아래 두 줄은 앱 그대로(ProjectPanel.kt 206–249).",
                   tag="(새 효과) 서랍 곡선 토큰"))


def lib_sheet():
    sheet = ('<div class="v4-pn v4-sheet vf-1-sh vf-1-in"><span class="hdl"></span>' + sheet_title("새 프로젝트")
             + '<div class="vf-1-fl"><div class="v4-in on"><span class="lb">제목</span>은빛<span class="cur"></span></div>'
             + '<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + "</div></div>")
    return rpl(fig(library_body(0, dim("vf-1-in") + sheet), cls="vf-1-l",
                   label="③ 「새 프로젝트」 시트 — 입력 중",
                   sub="떠 있는 「새 프로젝트」(44px = 56dp, h2)를 누르면. 시트 h2가 덮개 위로 올라오며 그림자가 자라고, 제목 띠가 150ms 늦게 그어진다. 제목 칸 「은빛」 입력 중 = 앱 보라 테 · 라벨 · 커서, 둘째 칸은 비어 라벨이 칸 안 회색. "
                       "입력칸은 시트보다 한 단 낮은 h0(남흑) — 칸이 판에 파인 것처럼 보인다. 만들기는 늘 켜짐(앱 그대로).",
                   tag="(새 효과) 떠오름 그림자 · 띠"))


def lib_menu():
    mn = menu_panel(lib_menu_rows(archived=True), cls="vf-1-in", style="left:100px;top:336px")
    return rpl(fig(library_body(1, mn), cls="vf-1-l",
                   label="④ 「보관 1 ›」 → 보관 책장 · 보관한 책의 ⋮ 메뉴",
                   sub="머리가 「보관」 + 「진행 중 5 ›」로 바뀐다. 메뉴 = h2(면 #23263a · 테 없음 · 그림자 0 8 24): 아래 h1 표지 위에 겹쳐도 판이 한 단 위로 보인다. 줄 38px(앱 48dp) · 이름 · 소개 수정 · 파일로 내보내기 · 되돌리기 · 삭제(붉은 글 #F2B8B5 — 칠하지 않음). "
                       "즐겨찾기 줄은 보관한 책에 없다(앱 그대로). 열림 150ms scale .98 → 1 + 그림자 h1 → h2.",
                   tag="(새 효과) 떠오름 그림자"))


def lib_delete():
    d = dialog("「유리 정원 초고」를 삭제할까요?",
               "프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.", ok="영구 삭제")
    return rpl(fig(library_body(1, dim("vf-1-in") + d), cls="vf-1-l",
                   label="⑤ 영구 삭제 확인 창",
                   sub="보관 책장 ⋮ › 삭제. 확인 창 = h2(덮개 .32 위), 제목 뒤 남청 붓질 띠 15px. 단추는 앱 자리 그대로 오른쪽 아래 「취소」 · 「영구 삭제」 — 위험 = 먹 알약 + 붉은 글. "
                       "열림 300ms: 뒤에서 앞으로(scale .98 → 1) 그림자가 h1 → h2로 자람 · 닫힘 150ms 가라앉음(vf.dialog). 글은 앱 그대로(Library.kt 396–404).",
                   tag="(새 효과) 떠오름 그림자"))


def lib_empty():
    acts = '<div class="v4-acts">' + pill("새 프로젝트", "pr", cls="wd") + pill("예시 세계 만들기", cls="wd") + "</div>"
    body = ('<div class="v4-v v4-s">' + lib_top()
            + '<div class="vf-1-first">' + empty(
                "첫 세계를 만들어 보세요",
                "프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>"
                "처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.", acts)
            + "</div>" + GLOW + "</div>")
    return fig(body, cls="vf-1-l", label="⑥ 빈 서재 — 첫 실행",
               sub="앱 EmptyState 그대로 = 명조 제목 16px + 안내 11px + 두 단추(그림 없음). 빈 화면은 h0 바닥에 글만 — 떠 있는 것이 없다(떠 있는 「새 프로젝트」는 앱처럼 없음, 숫자 줄도 없음). 판은 위 막대 하나뿐.")


def lib_light():
    mn = menu_panel(lib_menu_rows(fav=True), cls="vf-1-in", style="left:100px;top:337px")
    return rpl(fig(library_body(0, mn), dark=False, cls="vf-1-l",
                   label="⑦ 밝게 — 메뉴가 판 위에 겹친 모습",
                   sub="바닥 아이보리 #F4F1EA · h1 #FCFCFC(그림자 0 1 2 .08 + 0 2 6 .06) · h2 #FFFFFF(그림자 0 8 24 .14 + 0 2 6 .08). 흰 메뉴가 거의 흰 표지 · 카드 위에 겹치는 가장 약한 경우 — 경계는 그림자만으로 갈린다(검토 표). "
                       "3단 글 #6b6b6b(4.7:1) · 금 숫자 #76685A · 별 · 점 · 인용 선 = 앱 밝은 금. 아이보리 주 단추는 바탕과 붙어 먹 알약 + 아이보리 글로 뒤집음(키트 그대로)."))


def lib_wide():
    order = [b for b in BOOKS if not b["arch"]]
    grid = "".join(book(b, 82, 109, writing=(b["id"] == RECENT)) for b in order)
    pil = ('<div class="vf-1-pil">' + lib_counts() + lib_hero(pillar=True) + "</div>")
    rc = ('<div class="vf-1-rc2">' + lib_head(0) + f'<div class="vf-1-grid">{grid}</div>'
          + fab("새 프로젝트", "plus", style="right:16px;bottom:16px") + "</div>")
    body = '<div class="v4-v v4-s">' + pil + rc + GLOW + lib_top() + "</div>"
    return wfig(body, cls="vf-1-l vf-1-w2", label="⑧ 펼친 화면(폴드8 안쪽) — 위 막대 h1 · 왼쪽 기둥 · 오른쪽 격자",
                sub="앱 그대로 왼쪽 기둥(300dp — 큰 숫자 줄 · 이어 쓰기가 높이를 다 씀) + 오른쪽(「진행 중」 머리 · 112dp 격자 3열). 위 막대는 전체 폭 h1 한 장으로 이었다(≡ · 2단 머리는 왼쪽, 파일 열기는 오른쪽 끝 — 자리는 앱과 같음). "
                    "기둥과 격자는 같은 바닥(h0)이라 사이 선을 없애고, 기둥 안 이어 쓰기 카드(h1)와 표지(h1)만 떠 있다 — 판 안에 판을 겹치지 않음. (흐름 변경 없음)")


LIB_ART = {b["k"]: art(b["k"], CW, CH_) for b in BOOKS}
LIB_IC = {k: ic(k, 17, 1.5) for k in ("vf-1-staro", "vf-1-starf", "vf-1-edit", "vf-1-export", "vf-1-arch", "vf-1-unarch", "vf-1-del")}
LIB_IC["more"] = ic("v4_more", 16, 1.6)
LIB_IC["chev"] = ic("chevr", 13, 1.6)
LIB_IC["sm"] = ic("vf-1-starf", 10, 1.2)

LIB_JS = ("<script>(()=>{\nconst ART=" + json.dumps(LIB_ART, ensure_ascii=False) + ",IC=" + json.dumps(LIB_IC, ensure_ascii=False)
          + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
const go=()=>document.querySelectorAll('.pf.vf-1-l.vf-1-live .ph').forEach(ph=>{
  const S=ph.querySelector('.v4-s'), sh=ph.querySelector('.vf-1-shelf'), hd=ph.querySelector('.vf-1-hd'),
        mn=ph.querySelector('.vf-1-lmn'), ts=ph.querySelector('.vf-1-lts'), hero=ph.querySelector('[data-hero]'),
        ca=ph.querySelector('[data-cnt=act]'), cr=ph.querySelector('[data-cnt=arc]');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null;
  const li=(act,label,icon,cls='')=>`<div class="vf-1-r ${cls}" data-act="${act}"><span class="ico">${IC[icon]}</span><span class="tx"><b>${label}</b></span></div>`;
  const bk=b=>`<div class="vf-1-bk" data-id="${b.id}" style="width:82px"><span class="vf-1-cv">${ART[b.k]}</span><span class="vf-1-cp"><span class="vf-1-tl">${b.fav?`<span class="vf-1-st2">${IC.sm}</span>`:''}${b.t}</span><i>${b.d}</i><span class="vf-1-mo" data-mo aria-label="메뉴">${IC.more}</span></span></div>`;
  const render=(stagger)=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    VF1.bump(ca,act.length); VF1.bump(cr,arc.length);
    hd.innerHTML=`<h3>${tab?'보관':'진행 중'}</h3><span class="vf-1-ac" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;
    sh.innerHTML=list.length?list.map(bk).join(''):(tab
      ?'<div class="vf-1-lempty"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요.</span></div>'
      :'<div class="vf-1-lempty"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</span></div>');
    if(stagger) VF1.stag(sh);
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.v4-pill');p.style.display=act?'':'none';ts.classList.add('on');VF1.replay(ts);clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},act?10000:4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'vf-1-starf':'vf-1-staro'))+li('ren','이름 · 소개 수정','vf-1-edit')+li('exp','파일로 내보내기','vf-1-export')
      +(b.arch?li('res','되돌리기','vf-1-unarch')+li('del','삭제','vf-1-del','dg'):li('arc','보관','vf-1-arch'));
    mn.classList.add('on'); VF1.replay(mn);
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k, left=(r.left-s.left)/k;
    if(top+h>612) top=(r.top-s.top)/k-h;
    mn.style.top=Math.max(78,top)+'px'; mn.style.left=Math.max(8,Math.min(left,300-184))+'px';
  };
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.vf-1-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.vf-1-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.vf-1-lts .v4-pill');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.vf-1-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){tab=1-tab;render(true);return;}
  });
  render();
});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>""")

LIB_REF = [
    ("높이", "바닥 h0 = 숫자 줄 · 구역 머리 / h1 = 위 막대 · 이어 쓰기 카드 · 표지 / h2 = 떠 있는 단추 · 메뉴 · 시트 · 서랍 · 확인 창 · 알림", "게임 근거 없음 — 1판 평에 대한 답", "앱 표지 그림자 1dp · 카드 shadowElevation 1dp(LibraryShelf.kt 171, 295)"),
    ("위 막대", "h1 · ≡ + 가는 세로 선 + 2단 머리 「CIVILIGHT」 / 「서재」 + 파일 열기", "2단 머리 — 5", "≡ · 글자표 · 파일 열기(Library.kt 277–284)"),
    ("진행 중 · 보관 수", "큰 가는 세리프 숫자 금 26px", "메뉴 평판 · 조사 3/3 · 일정 · 부동산 · 캐릭터 1/20 · 기억 금고 7/57 · 단계 카드 — 7", "「진행 중 N · 보관 M」(LibraryShelf.kt 112)"),
    ("이어 쓰기", "h1 카드 · 표지 액자 · 메타 한 줄 · 인용(앱 2dp 금 선) · 아이보리 알약", "—", "표지 · 라벨 · 제목 · 쓰는 중 점 + 장 · 날짜 · 원고 N장 · 위키 N · 인용 · 단추(LibraryShelf.kt 253–395)"),
    ("책 표지", "h1 — 앱 금 머리카락 액자 1px + 안쪽 2px + 그림자 한 단", "고른 것 금 테(5+)와 겹치지 않게 액자는 앱 값 그대로", "FramedCover(LibraryShelf.kt 160–175)"),
    ("메뉴 · 시트 · 서랍 · 확인 창", "h2(테 없음, 윗선 + 그림자) · 시트 · 확인 창 제목 = 붓질 띠", "붓질 띠 — 5 · 확인 창 판 — 남흑", "드롭다운 · 시트 · 패널 · 확인 창 글과 단추 자리(Library.kt 396–404, 458–530)"),
    ("서재 패널", "h2 서랍 · 지금 = 남청 면 + 3dp + 굵게", "지금 항목 남청 — 4", "일곱 자리 · 구분선 · 아래 두 줄(ProjectPanel.kt 206–249, 281)"),
    ("알림", "h2 괘선 사이 알림 + 「되돌리기」", "괘선 알림 — 4", "스낵바 「…를 보관했어요 · 되돌리기」(Library.kt 189–200)"),
    ("빈 서재", "h0에 글만(그림 없음)", "—(앱 EmptyState 그대로)", "FirstRun(Library.kt 418–438)"),
    ("펼친 화면", "전체 폭 위 막대 h1 · 기둥 · 격자는 같은 바닥 h0(사이 선 없음) · 카드 · 표지만 h1", "—", "기둥 300dp · 격자 112dp · ≡ · 글자표 · 파일 열기 자리"),
]

LIB_SPEC = [
    ("위 막대(h1)", "50px(64dp) · 면 #1d1f2c / #FCFCFC · 윗선 1px · 그림자 0 1 0 .5 + 0 2 6 .35 · 제목 세리프 15px · 위 줄 9px", "—", "—"),
    ("무대 빛", "위쪽 95px(120dp) · 라디얼 타원 80% × 100% rgba(143,178,242,.06) → 0", "—", "고정(움직이지 않음)"),
    ("머리 셈", "가는 세리프 26px 금 #C2AE98 / #76685A · 라벨 10px", "—", "값만 바뀜(움직임 없음)"),
    ("이어 쓰기(h1)", "좌우 13px · 안쪽 10px · 표지 62px + 액자 · 제목 세리프 16px · 메타 9.5px · 인용 11px 2줄 + 왼쪽 2px 금 선 #A08F7C · 알약 38px 꽉 참", "눌림 = 1px 아래 + 그림자 윗선만", "100ms"),
    ("책 한 칸(h1)", "표지 76×101 + 액자 1px #A08F7C + 안쪽 2px = 82px · 제목 11px 두 줄 · 날짜 9px · ⋮ 38px · 간격 11px", "눌림 = 표지 1px 아래 + 그림자 없음", "100ms"),
    ("떠 있는 단추(h2)", "아이보리 알약 44px(56dp) · drop-shadow 0 8 12 .55 + 0 2 3 .4", "눌림 = 1px 아래 + h1 그림자 · 밝게 = 먹 알약", "100ms"),
    ("메뉴(h2)", "폭 176px · 줄 38px · 아이콘 17px · 글 11.5px", "삭제 = 붉은 글 #F2B8B5 / #B3261E", "150ms scale .98 → 1 + 그림자 h1 → h2"),
    ("서랍(h2)", "폭 240px · 줄 46px · 글 12px", "지금 = 면 #283152 / #ECEEF7 + 3px #8FB2F2 / #3A4A8C + 굵게", "450ms 강조 감속(들어옴)"),
    ("확인 창(h2)", "좌우 20px · 안쪽 18 · 16 · 12px · 띠 제목 15px · 본문 11px 줄 1.6", "위험 = 먹 + 붉은 글", "열림 300ms scale .98 → 1 + 그림자 · 닫힘 150ms · 띠 450ms 150 늦게"),
]


# ═══════════════════════════ 개요 ═══════════════════════════
# (제목, 보조 글(앱 categorySummary · Overview.kt 600–660 그대로), 아이콘, 화살표)
CATS = [
    ("원고", "장 3 · 블록 48", "pen", True),
    ("인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "1개 · 왕립 감찰원", "shield", True),
    ("장소", "2곳 · 동쪽 회랑, 식기장", "pin", True),
    ("용어", "1개 · 실버리움", "book", True),
    ("사건", "1개 · 은 식기 도난", "hour", True),
    ("물건", "아직 없음", "vf-1-gem", True),
    ("추리 보드", "노드 6 · 연결 4", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH = ("보관한 문서", "2개 · 장 · 위키 문서", "vf-1-box", True)
CATS_EMPTY = [
    ("원고", "아직 없음", "pen", True),
    ("인물", "아직 없음", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "아직 없음", "shield", True),
    ("장소", "아직 없음", "pin", True),
    ("용어", "아직 없음", "book", True),
    ("사건", "아직 없음", "hour", True),
    ("추리 보드", "문서 사이의 관계를 한눈에 봐요", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH_EMPTY = ("보관한 문서", "없음 · 보관한 장 · 위키 문서가 여기 모여요", "vf-1-box", True)
CHAPTERS = [("1장", " · 연회", False), ("2장", " · 연회 다음 날", True), ("3장", " · 동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]


def crow(t, sub, icon, chev=True):
    return r(t, sub, icon=icon, chev=chev, cls="vf-1-cr vf-1-tap")


def cats_html(cols=1, rows=None, arch=None):
    """분류 목록 = h1 판 한 장 + 머리카락 선(줄마다 그림자를 두지 않음) · 보관한 문서는 한 칸 띄운 따로 판."""
    rs = [crow(*c) for c in (rows or CATS)]
    a = crow(*(arch or ARCH))
    if cols == 2:
        h = (len(rs) + 1) // 2
        col = lambda xs: f'<div class="vf-1-plate vf-1-h1 vf-1-flat">{"".join(xs)}</div>'
        return (f'<div class="vf-1-g2">{col(rs[:h])}{col(rs[h:])}</div><div class="vf-1-gap"></div>'
                f'<div class="vf-1-g2"><div class="vf-1-plate vf-1-h1 vf-1-flat">{a}</div><span></span></div>')
    return (f'<div class="vf-1-plate vf-1-h1 vf-1-flat">{"".join(rs)}</div><div class="vf-1-gap"></div>'
            f'<div class="vf-1-plate vf-1-h1 vf-1-flat">{a}</div>')


def ov_top(lead="menu", name="은빛 궁전의 밤"):
    ld = f'<span class="ld">{ic(lead, 18, 1.5)}</span>' if lead else ""
    return (f'<div class="v4-top">{ld}<span class="tt"><small>서재</small><b class="vf-1-ovn">{name}</b></span>'
            f'<span class="vf-1-save">{ic("check", 12, 1.8)}저장됨</span></div>')


def ov_header(wide_=False, name="은빛 궁전의 밤", intro="연회 다음 날 아침, 은 식기 넷이 사라졌다.", kind="palace"):
    w = 144 if wide_ else 86
    lcls = "l vf-1-ovi" + ("" if intro != "한 줄 소개 쓰기" else " ph0")
    return ('<div class="vf-1-ohd">'
            f'<div class="vf-1-ocv">{art(kind, w, int(w * 9 / 16))}<span class="pen">{ic("pen", 10, 1.8)}</span></div>'
            f'<div class="vf-1-ott"><div class="t vf-1-ovn">{name}</div><div class="{lcls}">{intro}</div></div></div>')


def find_field(q=None, focus=False, ph="이 프로젝트 검색 · 이름 · 본문", cls=""):
    if q is not None:
        inner = f'<span class="q">{q}</span><span class="cur"></span><button type="button" class="v4-x" aria-label="지우기" style="background:none">{needle_x(15)}</button>'
    else:
        inner = f"<span>{ph}</span>"
    return f'<div class="vf-1-find{" on" if focus else ""}{" " + cls if cls else ""}">{ic("search", 15, 1.5)}{inner}</div>'


def ov_cont(wide_=False, empty_=False):
    if empty_:
        return ('<div class="vf-1-oct vf-1-h1"><div class="k vf-1-dia">원고가 비어 있어요</div><div style="height:8px"></div>'
                + pill("첫 장 쓰기", "pr", icon="pen", cls="wd") + "</div>")
    if wide_:
        return ('<div class="vf-1-oct vf-1-h1 vf-1-p w"><div class="bd"><div class="k vf-1-dia">이어 쓰기 · 2장 · 연회 다음 날</div>'
                '<div class="bd2">마거릿 인 「아침에 열어 보니 식기장이 비어 있었어요.」<br>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div></div>'
                + pill("이어 쓰기", "pr", icon="pen") + "</div>")
    return ('<div class="vf-1-oct vf-1-h1 vf-1-p"><div class="k vf-1-dia">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="bd2">리안 「자물쇠는 처음부터 잠겨 있었습니다.」</div>'
            + pill("이어 쓰기", "pr", icon="pen", cls="wd") + "</div>")


def ov_fab(style=""):
    return fab("새 문서", "plus", style=style)


def ov_inner(extra="", body=None):
    b = body if body is not None else (ov_header() + find_field() + ov_cont() + cats_html())
    return ov_top() + f'<div class="vf-1-osc">{b}</div>' + GLOW + ov_fab() + extra


def ov_body(extra="", body=None):
    return '<div class="v4-v v4-s">' + ov_inner(extra, body=body) + "</div>"


def ov_main():
    return fig(ov_body(), cls="vf-1-o", label="① 개요 — 첫 화면 (판을 눌러 보기)",
               sub="세 높이: h0 바닥 — 찾기 칸(남흑 칸 + #8c8c8c 테, 바닥에 판 칸) / h1 — 위 막대 · 표지(앱 금 머리카락 액자) · 이어 쓰기 판 · 분류 목록 판 한 장 · 보관한 문서 판 / h2 — 떠 있는 「새 문서」. "
                   "분류 목록은 줄마다 그림자를 주지 않고 판 한 장 + 머리카락 선(그림자 9개 → 1개). 보조 글은 앱 그대로(「4명 · 마거릿 인, …」 · 「장 3 · 블록 48」 · 「노드 6 · 연결 4」). "
                   "이어 쓰기 라벨 앞 ◆(다음 할 일). 이어 쓰기 판을 누르면 1px 내려앉음.")


HITS = [("실버리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", "실", False, False),
        ("은 식기 도난", "위키 · 사건 · …식기장 문틈에 실버리움 자국이 남아 있었다…", "은", True, False),
        ("2장 · 연회 다음 날", "원고 · …실버리움은 녹으면 틈으로 스며요…", "2", True, True),
        ("1장 · 연회", "원고 · …왕비가 실버리움 잔을 들어 올렸다…", "1", True, True)]


def hit_row(t, s, m, two, ch):
    cell = f'<span class="vf-1-mono{" ch" if ch else ""}">{m}</span>'
    return r(t, s, cell=cell, two=two, cls="vf-1-cr vf-1-tap")


def ov_search():
    hits = "".join(hit_row(*h) for h in HITS)
    body = ov_header() + find_field("실버", focus=True, cls="vf-1-sf") + f'<div class="vf-1-res"><div class="vf-1-plate vf-1-h1 vf-1-flat">{hits}</div></div>'
    f = fig(ov_body(body=body), cls="vf-1-o vf-1-srch", label="② 찾기 — 결과 · 없음 · 검색 중 (아래 단추로 바꿔 보기)",
            sub="찾기 칸을 누르면 앱 보라 테 + 커서 + 바늘 ✕ 지우기 38px. 글자를 멈추면 0.2초 뒤 찾고, 이어 쓰기 · 분류 목록 자리에 결과(앱 그대로) — 결과도 h1 판 한 장. "
                "줄 왼쪽 = 첫 글자 표식 26px(장은 좁은 칸). 결과 없음 = 명조 한 줄 + 안내(앱 EmptyState — h0에 글만, 판 없음). 검색 중 = 「검색 중…」 한 줄. 글쇠판은 그리지 않음.")
    return f.replace("</figcaption>", btns('<button type="button" data-q="hit" aria-pressed="true">「실버」 결과</button>',
                                           '<button type="button" data-q="none" aria-pressed="false">「유리등」 없음</button>',
                                           '<button type="button" data-q="load" aria-pressed="false">검색 중</button>') + "</figcaption>", 1)


KIND = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"),
        ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def _in(label, inner, data="", dd=False, ph0=True):
    d = f'<span class="vf-1-dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return (f'<div class="v4-in" {data}><span class="lb">{label}</span><span class="grow{" ph0" if ph0 else ""}">{inner}</span>{d}</div>')


def doc_sheet(sel="person", menu_open=False):
    kinds = "".join(f'<button type="button" role="tab" class="vf-1-tab{" x" if k == "more" else ""}{" on" if k == sel else ""}" data-k="{k}">'
                    f'<span class="lb">{n}</span></button>' for k, n in KIND)
    km = ('<div class="v4-pn vf-1-mn vf-1-flat vf-1-km' + ("" if menu_open else " vf-1-hide") + (" vf-1-in" if menu_open else "") + '">'
          + r("물건", icon="vf-1-gem", attrs='data-k="item"') + "<hr>" + r("분류 추가", icon="plus", attrs='data-k="add"') + "</div>")
    ev = sel == "event"
    name = ('<div class="v4-in on" data-f="name"><span class="lb" data-t="nl">이름</span><span class="cur"></span>'
            f'<span class="ph0" data-t="np">{"사건 이름" if ev else "인물 이름"}</span></div>')
    sub = _in("한 줄 설명 (선택)", f'<span data-t="sp">{"예: 겨울 내내 항구가 막힘" if ev else "예: 견습 항해사"}</span>', data='data-f="sub"')
    aff = (f'<div data-f="aff"{" class=vf-1-hide" if ev else ""}>' + _in('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True, ph0=False)
           + '<div class="vf-1-help vf-1-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ck = '<span class="vf-1-ck on" data-ck><i>✓</i>~경</span>' if ev else '<span class="vf-1-ck" data-ck><i></i>~경</span>'
    evh = (f'<div class="{"" if ev else "vf-1-hide"}" data-f="ev"><div class="vf-1-yr"><div class="v4-in"><span class="lb">시점 (선택)</span><span class="grow{" ph0" if not ev else ""}">{"312" if ev else "연도"}</span><span class="ph0">년</span></div>'
           + ck + "</div>"
           + _in("표시 텍스트 (선택)", "예: 제국력 312년 봄")
           + '<div class="vf-1-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
           + _in("상위 사건 (선택)", "없음 (단독 사건)", dd=True, ph0=False) + "</div>")
    acts = '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr", cls="vf-1-off", attrs="data-mk") + "</div>"
    return (dim("vf-1-in") + '<div class="v4-pn v4-sheet vf-1-ns vf-1-in"><span class="hdl"></span>' + sheet_title("새 문서")
            + f'<div class="vf-1-kinds" role="tablist" aria-label="종류">{kinds}{km}</div>' + name + sub + aff + evh + acts + "</div>")


def ov_sheet():
    return rpl(fig(ov_body(extra=doc_sheet()), cls="vf-1-o vf-1-nlive", label="③ 「새 문서」 시트 — 종류 칸 (종류를 눌러 보기)",
                   sub="h2 시트 · 띠 제목 「새 문서」. 종류 = 앱 KindCapsule 그대로 한 줄 · 칸 고르게(「기타 ▾」만 1.4배): 줄은 h0(시트에 파인 칸 + #8c8c8c 테), 고른 칸만 h1로 떠오르며 무채 테 1px #8c8c8c(앱 KindCapsule = 면 + 무채 테 — 테 색 그대로, 떠오름만 더함). 바뀔 때 150ms. "
                       "종류에 따라 칸이 바뀐다(앱 그대로): 장 = 「장 제목」만 · 국가 · 장소 · 용어 = 소속 없음 · 세력 = 「속한 국가」 + 안내 · 사건 = 시점 · 표시 텍스트 · 상위 사건. 「기타 ▾」 = h2 메뉴(물건 · 분류 추가). "
                       "이름이 비면 「만들기」 꺼짐(.38, 장은 켜짐). ~경 체크 = 앱 보라.",
                   tag="(새 효과) 떠오름 그림자"))


def ov_delete():
    body = '<div style="margin-top:-6px">' + cats_html(rows=CATS[3:]) + "</div>"
    d = dialog("「물건」 분류를 삭제할까요?", "비어 있는 분류라 이름과 아이콘만 삭제돼요.")
    return rpl(fig(ov_body(extra=dim("vf-1-in") + d, body=body), cls="vf-1-o", label="④ 분류 삭제 확인 창",
                   sub="사용자 분류 「물건」을 길게 → 분류 편집 › 분류 삭제 → 이 창(Overview.kt 683–686). h2 창 + 띠 제목 + 본문 한 줄 · 오른쪽 아래 취소 · 삭제(먹 + 붉은 글). "
                       "뒤 목록(h1 판)은 덮개 .32 아래로 가라앉아 보이고 창만 떠 있다. 문서가 있는 분류는 지울 수 없어 h2 괘선 알림 「문서가 있는 분류는 삭제할 수 없어요」.",
                   tag="(새 효과) 떠오름 그림자"))


def project_panel(perm=False):
    items = [("vf-1-dash", "개요", True, ""), ("pen", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("vf-1-staro", "즐겨찾기", False, "2")]
    it = "".join(r(n, icon=i, end=tr, cls="on" if on else "") for i, n, on, tr in items)
    ch = "".join(f'<div class="vf-1-pd vf-1-tap"><span class="t"><em>{a}</em>{b[3:]}</span>{"<span class=vf-1-dot></span>" if w else ""}</div>'
                 for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="vf-1-pd vf-1-tap"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="vf-1-sq"><span aria-label="서재">{ic("book", 18, 1.5)}</span><span aria-label="프로젝트 설정">{ic("vf-1-tune", 18, 1.5)}</span>'
          f'<span class="mk" aria-label="즐겨찾기 해제">{ic("vf-1-starf", 18, 1.5)}</span></div>')
    cls = "vf-1-pn vf-1-flat vf-1-h1 perm" if perm else "v4-pn v4-drw vf-1-pn vf-1-flat vf-1-in"
    return (f'<div class="{cls}"><div class="nm">은빛 궁전의 밤</div><div class="ln"></div>'
            + sq + find_field(ph="이 프로젝트 검색") + it
            + f'<div class="vf-1-ps"><div class="vf-1-pl">장</div>{ch}<div class="vf-1-pl">최근 위키 문서</div>{dc}</div>'
            + r("앱 설정", icon="vf-1-tune") + "</div>")


def ov_panel():
    return rpl(fig(ov_body(extra=dim("vf-1-in") + project_panel()), cls="vf-1-o", label="⑤ ≡ → 프로젝트 패널 (서랍 = h2)",
                   sub="h2 서랍(면 #23263a · 오른쪽으로 그림자) · 세리프 프로젝트 이름 17px + 앱 짧은 금 선 38px. 정사각 단추 셋 38px(서재 · 프로젝트 설정 · 즐겨찾기 — 켜진 별은 앱 금) · 「이 프로젝트 검색」(h0 — 서랍에 파인 칸) · "
                       "개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 2(46px — 지금 「개요」 = 남청 면 + 3dp + 굵게) · 「장」(장 번호 = 앱 금 · 쓰는 중 점) · 「최근 위키 문서」(그 사이만 스크롤 — 줄 38px) · 아래 끝 「앱 설정」. 들어옴 450ms.",
                   tag="(새 효과) 서랍 곡선 토큰"))


def ov_empty():
    body = (ov_header(name="새 프로젝트", intro="한 줄 소개 쓰기", kind="silver") + find_field() + ov_cont(empty_=True)
            + cats_html(rows=CATS_EMPTY, arch=ARCH_EMPTY))
    ts = toast("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", action="즐겨찾기", cls="vf-1-in", style="bottom:72px")
    inner = ov_top(name="새 프로젝트") + f'<div class="vf-1-osc">{body}</div>' + GLOW + ov_fab() + ts
    return rpl(fig('<div class="v4-v v4-s">' + inner + "</div>", cls="vf-1-o", label="⑥ 빈 상태 — 사무소 「+」로 막 만든 프로젝트",
                   sub="앱 그대로: 소개가 비면 회색 「한 줄 소개 쓰기」, 이어 쓰기 자리 = ◆ 「원고가 비어 있어요」 + 「첫 장 쓰기」, 분류는 모두 「아직 없음」. 판 구성은 첫 화면과 같다(빈 것도 같은 높이 — 자리가 흔들리지 않게). "
                       "처음 열 때 h2 괘선 알림 「서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요」 + 「즐겨찾기」(Overview.kt 179–183)가 「새 문서」 위로 떠오른다. 그림은 더하지 않았다.",
                   tag="(새 효과) 괘선 그어짐"))


def ov_light():
    return fig(ov_body(extra=doc_sheet(sel="person", menu_open=True)), dark=False, cls="vf-1-o",
               label="⑦ 밝게 — 「기타 ▾」 메뉴 (새 문서 시트 위)",
               sub="종류 칸 「기타 ▾」를 누른 모습(core/ui NewDocSheet.kt 393 — 앱 CvDropdownMenu): 물건 · 분류 추가 두 줄 38px. 메뉴 = h2 #FFFFFF가 같은 h2 시트(#FFFFFF) 위에 겹치는 가장 약한 경우 — 경계는 그림자(0 8 24 .14 + 0 2 6 .08)만으로 갈린다(검토 표). "
                   "밝게 = 아이보리 바닥 #F4F1EA · 위 막대 · 판 h1 #FCFCFC · 덮개 검정 .32 · 입력 포커스 = 앱 보라 #4B3AA6 · 3단 글 #6b6b6b(4.7:1) · 고른 칸 테 #7a7a7a. 개요의 다른 메뉴는 없다(분류 길게 = 분류 편집 창, Overview.kt 620 · 711).",
               tag="(새 효과) 떠오름 그림자")


def ov_wide():
    content = ('<div class="vf-1-wc">' + ov_top(lead=None)
               + '<div class="vf-1-osc">' + ov_header(True) + find_field() + ov_cont(True) + cats_html(2) + "</div>"
               + GLOW + ov_fab("right:16px;bottom:14px") + "</div>")
    body = '<div class="v4-v v4-s">' + project_panel(perm=True) + content + "</div>"
    return wfig(body, cls="vf-1-o", label="⑧ 펼친 화면(폴드8 안쪽) — 패널 늘 보임 h1 + 두 칸",
                sub="앱 그대로 넓은 화면에서는 프로젝트 패널이 늘 보이고(지금 「개요」 = 남청 면 + 3dp) 위 막대에 ≡가 없다. 늘 보이는 패널은 화면의 일부라 h1(서랍일 때만 h2). "
                    "표지 192dp · 이어 쓰기는 ◆ 라벨 + 블록 두 줄 + 단추 오른쪽 · 분류 목록은 판 두 장이 나란히(「보관한 문서」는 반 칸 판).")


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
document.querySelectorAll('.pf.vf-1-nlive .ph').forEach(ph=>{
  const sh=ph.querySelector('.vf-1-ns'), menu=sh.querySelector('.vf-1-km'), more=sh.querySelector('.vf-1-tab[data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.vf-1-tab').forEach(p=>p.classList.toggle('on',p.dataset.k===k||(k==='item'&&p===more)));
    more.querySelector('.lb').textContent=(k==='item'?'물건':'기타')+' ▾';
    {const it=menu.querySelector('[data-k=item]');let e=it.querySelector('.end');if(!e){e=document.createElement('span');e.className='end';it.appendChild(e);}e.textContent=k==='item'?'✓':'';}
    t('nl').textContent=c.nl;t('np').textContent=c.np;t('sp').textContent=c.sp||'';
    f('sub').classList.toggle('vf-1-hide',!c.sub);f('aff').classList.toggle('vf-1-hide',!c.aff);f('ev').classList.toggle('vf-1-hide',!c.ev);
    f('fh').classList.toggle('vf-1-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('vf-1-off',!c.mk);sh.scrollTop=0;};
  sh.addEventListener('click',e=>{
    const ck=e.target.closest('[data-ck]'); if(ck){ck.classList.toggle('on');ck.querySelector('i').textContent=ck.classList.contains('on')?'✓':'';return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.add('vf-1-hide');return;}
    const k=p.dataset.k;
    if(k==='more'){const hid=menu.classList.toggle('vf-1-hide');if(!hid)VF1.replay(menu);return;}
    menu.classList.add('vf-1-hide');
    if(k==='add')return;
    pick(k);
  });
});
document.querySelectorAll('.pf.vf-1-srch').forEach(fg=>{
  const ph=fg.querySelector('.ph'), res=ph.querySelector('.vf-1-res'), qx=ph.querySelector('.vf-1-sf .q'), hit=res.innerHTML;
  const S={hit:['실버',hit],
    none:['유리등','<div class="vf-1-noh">'+__EMPTY__+'</div>'],
    load:['실버리','<div class="vf-1-loading">검색 중…</div>']};
  fg.querySelectorAll('[data-q]').forEach(b=>b.addEventListener('click',()=>{const s=S[b.dataset.q];qx.textContent=s[0];res.innerHTML=s[1];
    if(b.dataset.q==='hit')VF1.stag(res);
    fg.querySelectorAll('[data-q]').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));}));
});};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>"""
OV_JS = OV_JS.replace("__EMPTY__", json.dumps(empty("「유리등」에 맞는 문서가 없어요",
                                                    "이름이나 본문의 다른 단어로 검색해 보세요. 보관한 문서는 검색하지 않아요."), ensure_ascii=False))

OV_REF = [
    ("높이", "h0 = 찾기 칸 · 빈 결과 / h1 = 위 막대 · 표지 · 이어 쓰기 · 분류 판 · 늘 보이는 패널 / h2 = 「새 문서」 · 시트 · 메뉴 · 서랍 · 확인 창 · 알림", "게임 근거 없음 — 1판 평에 대한 답", "분류 목록 · 이어 쓰기 구성 그대로(Overview.kt 511–660)"),
    ("위 막대", "h1 · ≡ · 2단 머리(위 줄 「서재」 = 상위 화면 / 프로젝트 이름) · 「저장됨」", "2단 머리 — 5", "≡ · 프로젝트 이름 · 저장 상태(193–197)"),
    ("표지 · 제목 · 소개", "16:9 그림 + 앱 금 머리카락 액자 + h1 그림자 · 연필 표식(h2 작은 원) · 세리프 20px", "—", "112dp(펼침 192dp) · 그 자리에서 고치기 · 「한 줄 소개 쓰기」(361–371)"),
    ("찾기", "h0 칸 + #8c8c8c 테 42px · 포커스 = 앱 보라 · 바늘 ✕", "바늘 ✕ — 3+", "「이 프로젝트 검색 · 이름 · 본문」 · 검색 중… · 없음(248, 324–331)"),
    ("이어 쓰기", "h1 판 · 라벨 앞 ◆ · 블록 한 줄 · 아이보리 알약", "◆: 조사 목록 · 일정 Progress · 확률 창 · 의뢰 할 일 — 4", "「이어 쓰기 · 장」 · 블록 1줄(펼침 2줄) · 「원고가 비어 있어요」 · 「첫 장 쓰기」(511–525)"),
    ("분류 목록", "h1 판 한 장 + 머리카락 선 · 보조 글 앱 그대로", "짙은 행 + 1px 테 — 3(판 하나로 묶음)", "원고 · 분류들 · 추리 보드 · 분류 추가 · 보관한 문서 · 글(categorySummary) · 펼침 2칸(602–660)"),
    ("새 문서 시트", "h2 · 띠 제목 · 종류 칸 줄 h0 + 고른 칸 h1 + 무채 테 · h0 입력칸", "고른 것 금 테 — 5+(여기선 쓰지 않음: 고름 색은 앱 그대로)", "종류 한 줄 · 종류별 칸 · 「기타 ▾」 · 만들기 꺼짐(core/ui NewDocSheet.kt 342–410)"),
    ("확인 창 · 알림", "h2 · 띠 제목 · 붉은 글 먹 알약 / 괘선 알림", "확인 창 — 5 · 괘선 알림 — 4", "글 · 단추 자리(683–686) · 「서재에 넣었어요 …」(179–183)"),
    ("패널", "서랍 h2 / 늘 보이면 h1 · 지금 = 남청 면 + 3dp", "지금 항목 남청 — 4", "구성 · 순서 · 장 번호 금 · 쓰는 중 구슬(ProjectPanel.kt 101–200)"),
    ("상태 표식", "쓰는 중 점 · 켜진 별 · 장 번호 · 짧은 선 · 액자 = 앱 금, ~경 체크 · 입력 포커스 = 앱 보라", "—", "WritingOrb · mark · markLine · accent"),
]

OV_SPEC = [
    ("찾기 칸(h0)", "42px · 1px 테 #8c8c8c / #7a7a7a · 속 = 바닥색 · 글 11.5px · ✕ 38px", "포커스 = 보라 1px + 안쪽 1px · 커서 보라 1×14px", "—"),
    ("분류 판(h1)", "판 한 장 · 줄 47px(60dp) · 머리카락 선 1px rgba(238,238,238,.12) · 아이콘 17px · 제목 12px 500 · 보조 9.5px · › 15px", "눌림 = 줄 면 +6%", "—"),
    ("이어 쓰기 판(h1)", "안쪽 9 · 10px · ◆ 5px · 라벨 10.5px · 블록 11px 한 줄 · 알약 38px 꽉 참", "눌림 = 1px 아래 + 그림자 윗선만", "100ms"),
    ("종류 칸 줄", "줄 h0 + 테 1px · 안쪽 2px · 칸 36px(+2 = 40px) · 칸 사이 2px · 글 10.5px 600", "고른 칸 = h1 면 + 무채 테 1px #8c8c8c / #7a7a7a + 그림자 h1 · 나머지 #b4b4b4", "150ms 표준"),
    ("체크(~경)", "15px 칸 · 1.5px 테", "켜짐 = 앱 보라 #C4B8F4 / #4B3AA6 + ✓", "즉시"),
    ("서랍(h2) · 패널(h1)", "폭 240px / 213px · 줄 46px · 장 · 최근 줄 38px · 작은 머리 세리프 9.5px", "지금 = 남청 면 + 3px + 굵게", "서랍 450ms 강조 감속"),
    ("결과 판(h1)", "줄 47px · 첫 글자 표식 26px(장 22px) · 보조 두 줄까지", "—", "—"),
]


# ═══════════════════════════ 검토 ═══════════════════════════
HOME_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 서재 · ‹ › · 알약 38px(48dp) · 「+」 50px · 정리 줄 57px · 손잡이 · ⋮ 38×46 · 메뉴 줄 38px", "메뉴 줄 38px = 앱 48dp"),
    ("사용성", "글 · 대비", "h1 판 #1d1f2c 위 제목 #F3F1EC 약 14:1 · 소개 #D2CFC8 약 10:1 · 날짜 #A9A59D 약 6.6:1 — 판이 생겨 빛 위 글자 대비 걱정이 사라짐", "글자 그림자 뺌"),
    ("사용성", "그림자가 글을 해치는지", "그림자는 판 바깥으로만 떨어지고 글은 모두 판 면 위 — 글 뒤에 그림자 없음. 끄는 줄(h2)이 아래 줄을 가릴 때도 위 판 글은 그 판 면 위", "—"),
    ("사용성", "흐름 · 손가락 자리", "위 아이콘 · 아래 ‹ 열기 › · 길게 = 정리 · 끝 칸 「+」 앱 그대로. 정리 화면 들어옴만 미끄러짐 → 떠오름", "무대 위 글 판은 겉(앱엔 판 없음)"),
    ("사용성", "동작 줄이기", "떠오름 · 시트 · 메뉴 · 알림 = 150ms 투명도, 그림자 자람 · 띠 · 괘선 = 없음, 눌림 = 투명도 .8(그림자 그대로), 녹는 전환 = 150ms 교차 페이드", "body.rm · prefers-reduced-motion"),
    ("난잡함", "판이 겹쳐 보이는지", "① 무대 → h1 글 판 → h2 단추가 세 겹으로 읽힘 · ③ 바닥 → h1 줄 → h2 메뉴 · ④ 끄는 줄이 h1 줄 위로 한 단 — 스크린샷 확인", "—"),
    ("난잡함", "장식 종류(한 화면)", "① 알약 · 판 = 2 / 정리: 2단 머리 · 알약 · 괘선 알림 = 3 / 펼침: 남청 지금 · ◆ · 알약 = 3", "본문 영역 장식 없음"),
    ("난잡함", "금 · 남청 · 보라", "금: 정리 표지 액자 3–4(앱 금 액자) / 남청: 시트 띠 1 · 펼침 지금 2 / 보라: 입력 포커스 1(시트)", "바로 가기 점 = 앱 효과 색"),
]
LIB_REVIEW = [
    ("사용성", "누르는 크기", "≡ · 파일 열기 · ⋮ · 「보관 1 ›」 38px · 서랍 줄 46px · 메뉴 줄 38px · 떠 있는 단추 44px", "메뉴 줄 = 앱 48dp"),
    ("사용성", "글 · 대비", "h0 위 #eeeeee 15:1 · h1 위 보조 #9a9aa3 5.9:1 · h2 위 5.3:1(키트 #8c8c94는 4.46:1 미달이라 바꿈) · 밝게 #6b6b6b 4.7–5.3:1", "남청 면 위 3단 글 없음"),
    ("사용성", "그림자가 글을 해치는지", "책 제목 · 날짜는 표지 아래 바닥(h0) — 표지 그림자(0 2 6)는 6px 안에서 사라져 글 자리(6px 아래)에 닿지 않음. 메뉴 그림자가 아래 표지 글 위에 지나가 대비가 조금 내려감(덮인 글이라 읽을 일 없음)", "—"),
    ("사용성", "흐름 · 위험 단추", "요소 · 순서 · 글 앱 그대로 · 「영구 삭제」 오른쪽 아래 칠하지 않은 붉은 글", "글자표 + 큰 제목은 2단 머리로 합침"),
    ("난잡함", "판이 겹쳐 보이는지", "어둡게: 바닥 · h1 · h2 밝기 차(#16171f · #1d1f2c · #23263a) + 그림자로 세 겹 또렷 / 밝게 ⑦: 흰 메뉴 · 거의 흰 표지 사이는 그림자만으로 가름 — 약하지만 구분됨(스크린샷)", "밝게 h2에 테를 더할지는 정해 주실 것"),
    ("난잡함", "장식 종류", "2단 머리 · 큰 숫자 · 알약 · 표지 액자(앱) = 4. 띠는 시트 · 확인 창에만", "—"),
    ("난잡함", "금 · 남청 · 보라", "금: 머리 숫자 2 + 별 4 + 쓰는 중 점 1 + 인용 선 1 + 표지 액자 5(앱 표식) / 남청: 0(서랍 열면 지금 1 · 시트 · 확인 창 띠 1) / 보라: 0(시트 포커스 1)", "액자 · 별 · 점은 앱 금 그대로"),
]
OV_REVIEW = [
    ("사용성", "누르는 크기", "≡ · ✕ · 정사각 단추 38px · 분류 줄 47px · 서랍 줄 46px · 알약 38px · 종류 칸 높이 40px", "종류 칸 폭 31px(= 앱 40dp, 48dp 미달 — 앱 그대로)"),
    ("사용성", "글 · 대비", "분류 제목 12px · 보조 9.5px #9a9aa3(h1 위 5.9:1) · 종류 글 10.5px · 제목 20px", "—"),
    ("사용성", "흐름", "찾기 · 이어 쓰기 · 분류 · 새 문서 · 패널 · 확인 창 · 알림 순서 · 글 앱 그대로. 종류 칸도 앱처럼 한 줄 · 글만", "분류 보조 글을 나누지 않음(앱 글 그대로)"),
    ("사용성", "끔 · 오류 · 빈 상태", "만들기 꺼짐 .38 · 확인 창 붉은 글 · 지울 수 없는 분류 알림 · 빈 프로젝트 · 결과 없음", "—"),
    ("난잡함", "판이 겹쳐 보이는지", "분류 목록 = 판 한 장(줄마다 그림자 9개를 두지 않음) — 그림자 개수가 화면당 4–5개로 줄어 겹침이 읽힘", "—"),
    ("난잡함", "장식 종류", "2단 머리 · ◆ · 알약 · 표지 액자 = 4", "분류 줄에 숫자 · 띠 없음"),
    ("난잡함", "금 · 남청 · 보라", "금: 표지 액자 1(개요 본문) / 남청: 0(패널 열면 1 · 시트 띠 1) / 보라: 시트 포커스 1 · 체크 1", "—"),
    ("사용성", "밝게 h2 위 h2(⑦)", "흰 메뉴가 흰 시트 위 — 테 없이 그림자만으로 갈림. 메뉴 글 #1d1d1d · 아이콘 그대로라 읽기는 됨", "경계가 가장 약한 곳 — 밝게 h2에 머리카락 테를 줄지 결정 필요"),
]


def notes(ref, spec, review, js, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — 이 변형 · 게임 근거 · 앱에서 그대로 둔 것</h3>'
            + ref_table(ref, head=("항목", "이 변형", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))
            + '<h3 style="margin-top:18px">사양 — Compose로 옮길 값(폭 300px = 380dp, ×0.79)</h3>'
            + ref_table(spec, head=("부품", "크기 · 간격 · 글", "상태(눌림 · 고름 · 끔 · 포커스)", "움직임(ms · 이징)"))
            + '<h3 style="margin-top:18px">검토 — 사용성 · 난잡함</h3>' + ref_table(review, head=("갈래", "항목", "결과", "비고")) + extra + js)


SECTIONS = [
    {"id": "vf-home", "nav": "사무소", "title": "사무소 — 무대 위에 글 판(h1)과 단추(h2)가 떠 있다",
     "lede": "무대는 앱 효과 원본(실시간 유리 모래시계 · 넘기면 빛 색 · 끝 칸 빛 꺼짐 · 「열기」 녹아 덮음)을 남흑 바탕으로 띄웠다. 그 위에 이름 · 소개 · 날짜는 h1 판, ‹ 열기 › · 「+」 · 「서재로」는 h2 단추로 올려 "
             "무대 → 판 → 단추 세 겹이 읽히게 했다. 사무소 정리는 h0 바닥이 무대 위로 떠오르고, 줄은 h1 판 · 끄는 줄 · 메뉴 · 알림은 h2. 구성 · 글 · 순서는 Home.kt · HomeArrange.kt 그대로.",
     "items": [home_live(), home_sheet(), home_arrange(), home_removed(), home_empty(), home_light(), home_wide()],
     "notes": notes(HOME_REF, HOME_SPEC, HOME_REVIEW, HOME_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 무대 아래 이름 · 소개 · 날짜 뒤에 h1 판을 깔고 글자 그림자를 뺌(앱은 판 없이 글자 그림자). ② ‹ › · 「+」를 유리 원(흰 .12 + 1px 선) 대신 불투명 h2 원으로. '
                    '③ 정리 화면 들어옴을 아래에서 미끄러짐(320ms) 대신 떠오름(scale .98 → 1, 300ms)으로. ④ 시트 제목에 붓질 띠 · 시트 테를 없애고 윗선 + 그림자로. ⑤ 펼친 요약 판을 반투명 대신 불투명 h1로.</p>')},
    {"id": "vf-library", "nav": "서재", "title": "서재 — 이어 쓰기 카드 · 책 표지 h1, 시트 · 메뉴 h2",
     "lede": "v4_library 견본 · C의 구성 · 글 · 눌러 보기를 그대로 두고 변형 F로 겉을 바꿨다: 남흑 바닥 + 위쪽 무대 빛, 위 막대 · 이어 쓰기 카드 · 책 표지(앱 금 머리카락 액자)는 h1, 떠 있는 「새 프로젝트」 · 메뉴 · 시트 · 서랍 · 확인 창 · 알림은 h2. "
             "테로 가르던 것을 밝기 차 + 그림자로 가른다. 예시 세계는 사무소와 같다(진행 중 5 · 보관 1 · 즐겨찾기 4).",
     "items": [lib_live(), lib_drawer(), lib_sheet(), lib_menu(), lib_delete(), lib_empty(), lib_light(), lib_wide()],
     "notes": notes(LIB_REF, LIB_SPEC, LIB_REVIEW, LIB_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대 글자표와 큰 제목 「서재」를 2단 머리 하나로(v4 견본과 같음), 「진행 중 N · 보관 M」은 큰 금 숫자 줄로. '
                    '② 판 · 시트 · 메뉴의 1px 테를 없애고 윗선 + 그림자로(표지 금 액자는 앱 그대로). ③ 펼친 화면: 기둥 · 격자 위 막대를 전체 폭 h1 한 장으로 잇고 사이 선을 없앰. ④ 시트 제목에 붓질 띠.</p>')},
    {"id": "vf-overview", "nav": "개요", "title": "개요 — 분류 목록은 판 한 장, 떠 있는 것만 그림자가 크다",
     "lede": "프로젝트 첫 화면(개요) · 찾기(결과 · 없음 · 검색 중) · 「새 문서」 시트 · 분류 삭제 확인 창 · 프로젝트 패널 · 빈 프로젝트. 무엇이 어디 있는지 · 순서 · 글은 Overview.kt · NewDocSheet.kt · ProjectPanel.kt 그대로. "
             "줄마다 판을 띄우면 그림자가 열 개 넘게 생겨 어지러우므로, 분류 목록 · 결과는 h1 판 한 장 + 머리카락 선으로 묶었다.",
     "items": [ov_main(), ov_search(), ov_sheet(), ov_delete(), ov_panel(), ov_empty(), ov_light(), ov_wide()],
     "notes": notes(OV_REF, OV_SPEC, OV_REVIEW, OV_JS,
                    '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 종류 칸 고른 칸 = h1로 떠오름(테는 앱 그대로 무채 — 금 테 고름은 후보로만). ② 위 막대 위 줄 「서재」(상위 화면 이름 — 앱은 프로젝트 이름만). ③ 이어 쓰기 라벨 앞 ◆. '
                    '④ 분류 목록 · 결과를 판 한 장으로 묶음(앱은 줄 사이 머리카락 선 — 같은 구조, 판 그림자만 더함). '
                    '<b>그리지 않은 것</b> · 「프로젝트를 열 수 없어요」 오류 화면 · 분류 추가 · 편집 창 · 읽기만 알림 · 이름 · 소개 수정 창.</p>')},
]
