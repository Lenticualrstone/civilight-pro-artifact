"""4판 변형 A 「남흑 밤하늘」 — 움직임 모듈(접두사 va-m-): 스플래시 · 모션 · 효과(VFX · 렌더링).

움직임 성격(변형 A): 「그어지며 나타남」 — 붓질 띠는 왼쪽에서 오른쪽으로 한 번 그어지고, 괘선은 가운데 마름모에서 양쪽으로,
금 테는 위 가운데에서 양쪽으로 돌아 아래에서 만난다. 늘 도는 장식 움직임은 없다(사용자 동작 · 순간에만).

앱 코드에서 확인한 것(읽기 전용, 앱 저장소):
- 길이 · 곡선: core/designsystem Components.kt 79–88 CvMotion(150 · 300 · 450 · 900, 표준 · 강조 감속 · 강조 가속),
  core/effects Motion.kt Ease.SP(.4,0,.2,1), backdrop/Backdrop.kt BackdropMotion(열기 200 · 닫기 150 · 스크림 검정 .32 — .40은 흐림 못 하는 기기만)
- 화면 이동: app Root.kt 404–418(밀어 넣기 = 폭 1/8 + 나타남 300 강조 감속, 나가는 화면 150 사라짐 / 뒤로 = 200 강조 가속)
- 시작 장면: app Root.kt 250–268 · 451–467(액체 은 스플래시 1600ms + 교차 페이드 350ms, 강제 재생, 첫 화면 = HomeKey(Root.kt 197)),
  res values/themes.xml(시스템 스플래시 = 바탕만 · 아이콘 투명 splash_blank, 바탕 #F9F9F9 / 밤 #111111)
- 효과 · 길이: core/effects liquid/Moments.kt(저장 900 · 해결 900 · 연결 900 · 스플래시 1600), liquid/Transitions.kt(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570),
  melt/HomeMelt.kt 166–225(열기 1800 · 돌아오기 1500), seal/WaxSeal.kt(잠금 1500 · 풀기 1100), ribbon/GoldRibbonStage.kt(감기 1800),
  card/DevelopFrameStage.kt(누르면 320ms 3.5% 눌림 + 무지개 띠), core/model Theme.kt FrameRates(무대 30/60/120 · 처음 60, 전환 60/120 · 처음 120)
- 켜지는 자리: feature/home Home.kt 402–406(홈 무대 · 액자 누르기) · 249–270(열기), feature/scenario Editor.kt 593–629(저장),
  feature/home LibraryLists.kt 228–240(기밀 서고 봉인 + 검은 태양 문), feature/wiki Solved.kt 32–75 · PageDetailScreen.kt 300–311(사건 종결 띠),
  feature/mindmap NodesScreen.kt 194 · 498(연결), app LiquidNav.kt 56–79(물결 · 수은 막을 고르는 규칙)
- 목록 · 알림 문구: feature/home HomeArrange.kt 126 · 134–150 · 296–330(사무소 정리 · 「사무소에서 뺐어요」 + 되돌리기 · 끌어 옮기기),
  Library.kt 189–195(보관 + 되돌리기), core/ui NewDocSheet.kt(「새 장」 · 장 제목 · 비워 두면 「N장」 · 취소 | 만들기),
  feature/settings EffectsContent.kt 182–197(사무소 보기 모래시계 | 현상 액자)

앱 효과(WebGL 원본 = 앱 AGSL의 원본)는 dm.py 묶음을 불러 이 모듈의 보기에만 진행값을 넘겨 돌린다(다른 모듈과 얽히지 않게 data-lq2 단추 · playTr를 쓰지 않음).
환경 바탕만 남흑으로 바꾸고, 사용자가 정한 색(밀랍 진홍 · 금 리본 · 프로젝트 빛 색)은 그대로 둔다.
"""
import math

from base import ic, phone, wide, IC
from v4_kit import top, pill, row, toast, num
import dm

PREFIX = "va-m-"
USES_DM = True

NAV = "#1b1c2a"          # 남흑(변형 A 바탕 위쪽 색 · 시스템 스플래시 단색 제안)
with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUE0 = _H._hue_of("#8FB2F2")
    MARKL = dict(_m["gl"].TOK)["markL"]

IC.setdefault("va_m_grip", '<circle cx="9" cy="6" r="1.2"/><circle cx="15" cy="6" r="1.2"/><circle cx="9" cy="12" r="1.2"/><circle cx="15" cy="12" r="1.2"/>'
                           '<circle cx="9" cy="18" r="1.2"/><circle cx="15" cy="18" r="1.2"/>')
IC.setdefault("va_m_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("va_m_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("va_m_dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("va_m_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')

# ───────────────────────── CSS ─────────────────────────
CSS = r"""
/* ═════ 변형 A · 움직임(va-m-) ═════ */
.va-m,.va-m-filmf{--va-std:cubic-bezier(.2,0,0,1);--va-dec:cubic-bezier(.05,.7,.1,1);--va-acc:cubic-bezier(.3,0,.8,.15);--va-sp:cubic-bezier(.4,0,.2,1)}
.va-m .scr{overflow:hidden}
.va-m-sp .sbar,.va-m-spw .sbar{z-index:12}
.va-m .v4-v{position:absolute;inset:0}
/* 아래 조작 줄(시안 도구 — 앱 화면 아님) */
.va-m-ctl{display:flex;align-items:center;gap:6px;flex-wrap:wrap;width:300px;font-size:12px}
.va-m-ctl button{font:inherit;font-size:12px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:3px 11px;cursor:pointer}
.va-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.va-m-ctl input[type=range]{flex:1;min-width:90px;accent-color:var(--ink2)}
.va-m-ctl output{font:11px ui-monospace,Menlo,monospace;color:var(--ink2);min-width:54px;text-align:right}
/* 손가락 자리 표시(시안 표시 — 앱에 없음) */
.va-m-tap{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:1.5px solid rgba(238,238,238,.7);background:rgba(238,238,238,.14);z-index:20;opacity:0;pointer-events:none}
.ph.lt .va-m-tap{border-color:rgba(32,32,32,.55);background:rgba(32,32,32,.1)}
@keyframes va-m-tapk{0%{opacity:0;transform:scale(.6)}25%{opacity:1;transform:scale(1)}75%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(1.15)}}
@keyframes va-m-hold{0%{opacity:0;transform:scale(.6)}12%{opacity:1;transform:scale(1)}88%{opacity:1;transform:scale(1)}100%{opacity:0}}

/* 공통 키프레임 */
@keyframes va-m-fi{from{opacity:0}to{opacity:1}}
@keyframes va-m-fo{from{opacity:1}to{opacity:0}}
@keyframes va-m-up{from{transform:translateY(100%)}to{transform:none}}
@keyframes va-m-dn{from{transform:none}to{transform:translateY(100%)}}
@keyframes va-m-draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes va-m-undraw{from{stroke-dashoffset:0}to{stroke-dashoffset:1}}
@keyframes va-m-bandk{from{-webkit-mask-position:100% 0;mask-position:100% 0}to{-webkit-mask-position:0 0;mask-position:0 0}}
@keyframes va-m-rulek{from{clip-path:inset(-4px calc(50% - 4px))}to{clip-path:inset(-4px 0)}}

/* 붓질 띠(그어지는 판) — 글자는 처음부터 읽히고, 띠만 든 사본을 왼쪽에서 오른쪽으로 드러낸다(늘이지 않음 · 여러 줄이면 줄마다 함께) */
.va-m-bw{position:relative}
.va-m-bw>.va-m-bx{position:relative}
.va-m-bw>.va-m-bx .v4-band{background:none}
.va-m-bc{position:absolute;left:0;top:0;width:fit-content;max-width:100%;pointer-events:none;-webkit-mask-image:linear-gradient(90deg,#000 0 45%,transparent 55%);mask-image:linear-gradient(90deg,#000 0 45%,transparent 55%);
  -webkit-mask-size:220% 100%;mask-size:220% 100%;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;-webkit-mask-position:0 0;mask-position:0 0}
.va-m-bc .v4-band{color:transparent}
/* 금 테(그어지는 판) — 위 가운데에서 양쪽으로 돌아 아래 가운데에서 만남 */
.va-m-ring{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none;fill:none;stroke:var(--v4-gold);stroke-width:1}
.va-m-ring path{stroke-dasharray:1 1;stroke-dashoffset:0;vector-effect:non-scaling-stroke}

/* ───── 1. 스플래시 ───── */
.va-m-spl{position:absolute;inset:0;z-index:10;background:#1b1c2a;--c0:#06070b;--rim:#C2AE98;--fl:#c9ccd6;--gl:#d6d6da;--nm:#eeeeee;--ru:rgba(238,238,238,.34)}
.va-m-spl.lt{background:#F4F1EA;--c0:#202020;--rim:#76685A;--fl:#55555c;--gl:#3a3a3a;--nm:#202020;--ru:rgba(32,32,32,.34)}
.va-m-spl svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.va-m-spl .c{fill:var(--c0);transform-box:fill-box;transform-origin:center}
.va-m-spl .rim,.va-m-spl .fl,.va-m-spl .gl,.va-m-spl .pl,.va-m-spl .th{fill:none;stroke-dasharray:1 1;stroke-dashoffset:1;stroke-linecap:round}
.va-m-spl .rim{stroke:var(--rim);stroke-width:1}
.va-m-spl .fl{stroke:var(--fl);stroke-width:.75}
.va-m-spl .gl{stroke:var(--gl);stroke-width:1.1;stroke-linejoin:round}
.va-m-spl .pl{stroke:var(--gl);stroke-width:1.4}
.va-m-spl .th{stroke:var(--fl);stroke-width:1}
.va-m-spl .md{fill:var(--fl);opacity:0}
.va-m-spl .nm{position:absolute;left:0;right:0;top:426px;text-align:center;font:400 17px/1 var(--fsr);letter-spacing:.42em;text-indent:.42em;color:var(--nm);opacity:0}
.va-m-spl .ru{position:absolute;left:50%;top:452px;width:128px;margin-left:-64px;height:9px;opacity:0}
.va-m-spl .ru::before{content:"";position:absolute;left:0;right:0;top:4px;height:1px;background:linear-gradient(90deg,transparent,var(--ru) 18%,var(--ru) 82%,transparent)}
.va-m-spl .ru::after{content:"";position:absolute;left:50%;top:1.5px;width:5px;height:5px;margin-left:-2.5px;background:var(--fl);transform:rotate(45deg)}
/* 시간표(.va-m-go가 붙으면 0ms부터) — 띠 그림(--t)로 멈춘 한 장을 뽑는다 */
.va-m-go .va-m-spl .c{animation:va-m-cin 450ms var(--va-dec) calc(0ms + var(--t,0ms)) both}
@keyframes va-m-cin{from{opacity:0;transform:scale(.94)}to{opacity:1;transform:none}}
.va-m-go .va-m-spl .rim{animation:va-m-draw 450ms var(--va-dec) calc(0ms + var(--t,0ms)) both}
.va-m-go .va-m-spl .fl{animation:va-m-draw 600ms var(--va-std) calc(var(--d) + var(--t,0ms)) both,va-m-dim 300ms var(--va-std) calc(1250ms + var(--t,0ms)) both}
@keyframes va-m-dim{from{opacity:1}to{opacity:.38}}
.va-m-go .va-m-spl .gl{animation:va-m-draw 400ms var(--va-dec) calc(850ms + var(--t,0ms)) both}
.va-m-go .va-m-spl .pl{animation:va-m-draw 300ms var(--va-std) calc(1000ms + var(--t,0ms)) both}
.va-m-go .va-m-spl .th{animation:va-m-draw 300ms var(--va-std) calc(1050ms + var(--t,0ms)) both}
.va-m-go .va-m-spl .md{animation:va-m-mdk 300ms var(--va-dec) calc(1150ms + var(--t,0ms)) both}
@keyframes va-m-mdk{from{opacity:0}to{opacity:.3}}
.va-m-go .va-m-spl .nm{animation:va-m-nmk 450ms var(--va-dec) calc(950ms + var(--t,0ms)) both}
@keyframes va-m-nmk{from{opacity:0;letter-spacing:.62em;text-indent:.62em}to{opacity:1;letter-spacing:.42em;text-indent:.42em}}
.va-m-go .va-m-spl .ru{animation:va-m-fi 1ms linear calc(1100ms + var(--t,0ms)) both}
.va-m-go .va-m-spl .ru::before{animation:va-m-rulek 300ms var(--va-std) calc(1100ms + var(--t,0ms)) both}
.va-m-go .va-m-spl.x{animation:va-m-fo 350ms linear calc(1600ms + var(--t,0ms)) both}
/* 첫 화면(사무소 · 현상 액자 — 정지 그림) */
.va-m-home{position:absolute;inset:0}
.va-m-home .tp{position:absolute;left:6px;right:6px;top:28px;height:40px;display:flex;justify-content:space-between;color:#eeeeee}
.va-m-home .tp span{width:38px;height:38px;display:grid;place-items:center}
.va-m-home svg.hgs{position:absolute;inset:0;width:100%;height:100%}
.va-m-sp0 .va-m-hui .bt{bottom:22px}
body.rm .ph .va-m-spl{display:none}
@media (prefers-reduced-motion:reduce){.ph .va-m-spl{display:none}}
.va-m-home .fr{position:absolute;left:50%;top:186px;width:128px;height:170px;margin-left:-64px;padding:7px;box-sizing:border-box;
  border:1px solid rgba(238,238,238,.28);background:rgba(238,238,238,.04);box-shadow:0 22px 40px rgba(0,0,0,.45)}
.va-m-home .fr svg.art{display:block;width:100%;height:100%}
.va-m-home .bt{position:absolute;left:0;right:0;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:11px;text-align:center;padding:0 24px}
.va-m-home .bt b{font:400 17px/1.3 var(--fsr);color:#eeeeee}
.va-m-home .bt p{margin:0;font-size:11px;line-height:1.5;color:#b4b4b4}
.va-m-home .bt i{font-style:normal;font-size:9.5px;color:#8c8c94}
.va-m-home .nv{display:flex;align-items:center;gap:6px}
.va-m-home .nv>span{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.va-m-home .dt{display:flex;gap:7px;align-items:center}
.va-m-home .dt i{width:5px;height:5px;background:rgba(238,238,238,.3);transform:rotate(45deg)}
.va-m-home .dt i.on{background:#C2AE98}
.va-m-home .dt em{font-style:normal;font-size:11px;line-height:1;color:#8c8c94;margin-left:2px}
/* 단계 띠(멈춘 그림 여섯 장) */
.va-m-filmf{width:auto}.va-m-filmf figcaption{width:auto;max-width:700px}
.va-m-film{display:flex;gap:10px;padding:14px;justify-content:center;background:#101118;border-radius:14px;width:max-content}
.va-m-film .fm{margin:0;display:flex;flex-direction:column;gap:5px;align-items:center}
.va-m-film .bx{position:relative;width:100px;height:207px;overflow:hidden;border-radius:10px;background:#1b1c2a;outline:1px solid rgba(238,238,238,.12)}
.va-m-film .bx>.in{position:absolute;left:0;top:0;width:300px;height:620px;transform:scale(.3333);transform-origin:0 0}
.va-m-film .bx *{animation-play-state:paused!important}
.va-m-film .fc{font:11px/1.35 ui-monospace,Menlo,monospace;color:#b4b4b4;text-align:center;max-width:100px}
.va-m-film .fc b{display:block;font:400 10.5px/1.35 var(--fs);color:#eeeeee}

/* ───── 2. 모션 데모 ───── */
.va-m-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:6px 13px 0}
.va-m-sc .v4-row{position:relative}
.va-m-cap{font-size:10px;color:var(--v4-t2);padding:2px 3px 8px;line-height:1.5}
.va-m-ch{display:flex;align-items:center;gap:9px;min-height:46px;padding:0 4px;border-bottom:1px solid var(--v4-ln)}
.va-m-ch .v4-num{font-size:20px;width:22px;text-align:right}
.va-m-ch b{font:400 13px/1.3 var(--fsr);flex:1;min-width:0}
.va-m-ch i{font-style:normal;font-size:9.5px;color:var(--v4-t3)}
.va-m .v4-dim{opacity:0}
/* D1 시트 */
.va-m-d1 .v4-sheet{transform:translateY(100%)}
.va-m-go.va-m-d1 .v4-dim{animation:va-m-fi 200ms var(--va-std) 0ms both,va-m-fo 150ms var(--va-std) 2050ms forwards}
.va-m-go.va-m-d1 .v4-sheet{animation:va-m-up 450ms var(--va-dec) 0ms both,va-m-dn 300ms var(--va-acc) 1900ms forwards}
.va-m-go.va-m-d1 .va-m-bc{animation:va-m-bandk 450ms var(--va-dec) 150ms both}
.va-m-d1 .v4-in.on{border-color:var(--v4-ln2)}.va-m-d1 .v4-in.on .lb{color:var(--v4-t2)}
.va-m-go.va-m-d1 .v4-in.on{animation:va-m-focus 150ms var(--va-std) 600ms both}
@keyframes va-m-focus{to{border-color:var(--v4-gold)}}
.va-m-go.va-m-d1 .v4-in.on .lb{animation:va-m-focusl 150ms var(--va-std) 600ms both}
@keyframes va-m-focusl{to{color:var(--v4-gold)}}
.va-m-go.va-m-d1 .va-m-tap{animation:va-m-tapk 300ms linear 1600ms both}
/* D2 확인 창 */
.va-m-d2 .v4-dlg{top:50%;margin-top:-120px;opacity:0}
.va-m-go.va-m-d2 .v4-dim{animation:va-m-fi 200ms var(--va-std) 0ms both,va-m-fo 150ms var(--va-std) 1900ms forwards}
.va-m-go.va-m-d2 .v4-dlg{animation:va-m-dlgi 300ms var(--va-dec) 0ms both,va-m-dlgo 150ms var(--va-acc) 1850ms forwards}
@keyframes va-m-dlgi{from{opacity:0;transform:scale(.96)}to{opacity:1;transform:none}}
@keyframes va-m-dlgo{from{opacity:1;transform:none}to{opacity:0;transform:scale(.98)}}
.va-m-go.va-m-d2 .va-m-bc{animation:va-m-bandk 450ms var(--va-dec) 120ms both}
.va-m-go.va-m-d2 .va-m-tap{animation:va-m-tapk 300ms linear 1550ms both}
/* D3 · D6 알림 — 괘선이 마름모에서 양쪽으로 */
.va-m .v4-toast.va-m-t{opacity:0}
.va-m-go .v4-toast.va-m-t .rl{animation:va-m-rulek 300ms var(--va-std) var(--ti,0ms) both}
.va-m-go .v4-toast.va-m-t>b,.va-m-go .v4-toast.va-m-t>.v4-pill{animation:va-m-fi 150ms var(--va-std) calc(var(--ti,0ms) + 150ms) both}
.va-m-go:is(.va-m-d3,.va-m-d3l) .v4-toast.va-m-t{--ti:200ms;animation:va-m-fi 150ms var(--va-std) 200ms both,va-m-fo 150ms var(--va-acc) 2700ms forwards}
/* D4 화면 밀어 넣기 */
.va-m-d4 .va-m-pa,.va-m-d4 .va-m-pb{position:absolute;inset:0}
.va-m-d4 .va-m-pb{opacity:0}
.va-m-go.va-m-d4 .va-m-pa{animation:va-m-fo 150ms var(--va-std) 350ms both,va-m-fi 300ms var(--va-std) 1900ms forwards}
.va-m-go.va-m-d4 .va-m-pb{animation:va-m-push 300ms var(--va-dec) 350ms both,va-m-pop 200ms var(--va-acc) 1900ms forwards}
@keyframes va-m-push{from{opacity:0;transform:translateX(12.5%)}to{opacity:1;transform:none}}
@keyframes va-m-pop{from{opacity:1;transform:none}to{opacity:0;transform:translateX(12.5%)}}
.va-m-go.va-m-d4 .va-m-pb .va-m-bc{animation:va-m-bandk 450ms var(--va-dec) 470ms both}
.va-m-go.va-m-d4 .va-m-tap.a{animation:va-m-tapk 300ms linear 50ms both}
.va-m-go.va-m-d4 .va-m-tap.b{animation:va-m-tapk 300ms linear 1600ms both}
.va-m-go.va-m-d4 .va-m-hit{animation:va-m-press 300ms linear 50ms both}
@keyframes va-m-press{0%,100%{background:var(--v4-row)}30%,60%{background:rgba(238,238,238,.08)}}
.va-m-paper{margin-top:10px;background:#F4F1EA;color:#202020;padding:10px 12px;font:400 11px/1.65 var(--fsr);border:1px solid var(--v4-ln2)}
.va-m-paper b{font-weight:600}
/* D5 고름 — 금 테 */
.va-m-seg{display:flex;gap:6px;margin:6px 0 16px}
.va-m-seg>span{position:relative;flex:1;height:38px;display:grid;place-items:center;font:400 12px var(--fsr);color:var(--v4-t2);border:1px solid var(--v4-ln);box-sizing:border-box}
.va-m-seg>span.on{color:var(--v4-t1)}
.va-m-seg .va-m-ring path{stroke-dashoffset:1}
.va-m-seg>span.on .va-m-ring path{stroke-dashoffset:0}
.va-m-rl{display:flex;justify-content:space-between;align-items:baseline;padding:8px 2px 0}
.va-m-rl b{font:400 12.5px var(--fsr)}.va-m-rl i{font-style:normal;font-size:9.5px;color:var(--v4-t3)}
.va-m-go.va-m-d5 .s1 .a .va-m-ring path{animation:va-m-undraw 150ms var(--va-std) 450ms both}
.va-m-go.va-m-d5 .s1 .a{animation:va-m-txo 150ms var(--va-std) 450ms both}
.va-m-go.va-m-d5 .s1 .b .va-m-ring path{animation:va-m-draw 300ms var(--va-std) 480ms both}
.va-m-go.va-m-d5 .s1 .b{animation:va-m-txi 150ms var(--va-std) 480ms both}
.va-m-go.va-m-d5 .s2 .a .va-m-ring path{animation:va-m-undraw 150ms var(--va-std) 1450ms both}
.va-m-go.va-m-d5 .s2 .a{animation:va-m-txo 150ms var(--va-std) 1450ms both}
.va-m-go.va-m-d5 .s2 .b .va-m-ring path{animation:va-m-draw 300ms var(--va-std) 1480ms both}
.va-m-go.va-m-d5 .s2 .b{animation:va-m-txi 150ms var(--va-std) 1480ms both}
@keyframes va-m-txo{to{color:var(--v4-t2)}}
@keyframes va-m-txi{to{color:var(--v4-t1)}}
.va-m-go.va-m-d5 .va-m-tap.a{animation:va-m-tapk 300ms linear 300ms both}
.va-m-go.va-m-d5 .va-m-tap.b{animation:va-m-tapk 300ms linear 1300ms both}
/* D6 · D9 사무소 정리 */
.va-m-ar{position:absolute;left:13px;right:13px;top:118px}
.va-m-ar .r{position:relative;display:flex;align-items:center;gap:8px;height:57px;padding-right:2px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box;margin-bottom:6px;overflow:hidden}
.va-m-ar .r .gp{width:38px;height:57px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.va-m-ar .r .cv{width:32px;height:43px;flex:none;border:1px solid var(--v4-ln2);line-height:0;overflow:hidden}
.va-m-ar .r .tx{flex:1;min-width:0}
.va-m-ar .r .tx b{display:block;font:400 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-m-ar .r .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-m-ar .r .mo{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.va-m-ar .end{height:46px;box-sizing:border-box;display:flex;align-items:center;gap:8px;padding:0 13px;border:1px dashed var(--v4-ln2);font-size:11px;color:var(--v4-t3)}
.va-m-hn{position:absolute;left:16px;right:16px;top:80px;font-size:11px;line-height:1.5;color:var(--v4-t2)}
.va-m-an{position:absolute;left:16px;right:16px;font-size:9.5px;color:var(--v4-t2);opacity:0}
.va-m-mn{position:absolute;right:20px;top:208px;width:178px;padding:4px;z-index:7;box-shadow:0 14px 30px rgba(0,0,0,.5);opacity:0;transform-origin:100% 0}
.va-m-mn .v4-row{background:none;border-color:transparent;min-height:38px;font-size:11px}
.va-m-mn .v4-row.dis{color:var(--v4-t3)}.va-m-mn .v4-row.dis .ico{color:var(--v4-t3)}
.va-m-mn hr{border:0;height:1px;background:var(--v4-ln);margin:3px 4px}
@keyframes va-m-mni{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:none}}
.va-m-go.va-m-d6 .va-m-mn{animation:va-m-mni 150ms var(--va-dec) 350ms both,va-m-fo 150ms var(--va-acc) 1000ms forwards}
.va-m-go.va-m-d6 .va-m-tap.a{animation:va-m-tapk 300ms linear 100ms both}
.va-m-go.va-m-d6 .va-m-tap.b{animation:va-m-tapk 300ms linear 800ms both}
.va-m-go.va-m-d6 .va-m-tap.c{animation:va-m-tapk 300ms linear 2450ms both}
.va-m-go.va-m-d6 .r.x{animation:va-m-col 300ms var(--va-acc) 1150ms both,va-m-exp 300ms var(--va-dec) 2650ms forwards}
@keyframes va-m-col{0%{height:57px;margin-bottom:6px;opacity:1}50%{opacity:0}100%{height:0;margin-bottom:0;opacity:0;border-width:0}}
@keyframes va-m-exp{0%{height:0;margin-bottom:0;opacity:0;border-width:0}50%{opacity:0;height:57px;margin-bottom:6px;border-width:1px}100%{height:57px;margin-bottom:6px;opacity:1;border-width:1px}}
.va-m-go.va-m-d6 .v4-toast.va-m-t{--ti:1450ms;animation:va-m-fi 150ms var(--va-std) 1450ms both,va-m-fo 150ms var(--va-acc) 2600ms forwards}
.va-m-go.va-m-d6 .v4-toast.va-m-t .v4-pill{animation:va-m-fi 150ms var(--va-std) 1600ms both,va-m-pp 200ms linear 2450ms forwards}
@keyframes va-m-pp{0%,100%{filter:none}40%,70%{filter:brightness(1.6)}}
/* D9 끌어 옮기기 */
.va-m-d9 .va-m-ar{height:300px}
.va-m-d9 .va-m-ar .r{position:absolute;left:0;right:0;margin:0}
.va-m-d9 .va-m-ar .r .va-m-ring path{stroke-dashoffset:1}
.va-m-go.va-m-d9 .r.m{animation:va-m-lift 1500ms linear 400ms both;z-index:3}
@keyframes va-m-lift{0%{transform:none;box-shadow:none}10%{transform:scale(1.02);box-shadow:0 10px 22px rgba(0,0,0,.55)}20%{transform:scale(1.02)}66.7%{transform:translateY(-63px) scale(1.02);box-shadow:0 10px 22px rgba(0,0,0,.55)}80%{transform:translateY(-63px) scale(1.02)}100%{transform:translateY(-63px);box-shadow:none}}
.va-m-go.va-m-d9 .r.m .va-m-ring path{animation:va-m-draw 300ms var(--va-std) 400ms both,va-m-undraw 150ms var(--va-std) 1750ms forwards}
.va-m-go.va-m-d9 .r.s{animation:va-m-shift 300ms var(--va-std) 900ms both}
@keyframes va-m-shift{to{transform:translateY(63px)}}
.va-m-go.va-m-d9 .va-m-tap.h{animation:va-m-drag 1500ms linear 0ms both}
@keyframes va-m-drag{0%{opacity:0;transform:scale(.6)}6%{opacity:1;transform:scale(1)}27%{transform:none}73%{transform:translateY(-63px)}85%{opacity:1;transform:translateY(-63px)}100%{opacity:0;transform:translateY(-63px)}}
.va-m-go.va-m-d9 .va-m-an{animation:va-m-fi 150ms var(--va-std) 1750ms both}
/* D7 칩 바꾸기 */
.va-m-chips{display:flex;gap:6px;overflow:hidden;margin:8px -13px 10px 0}
/* 칩은 육각 알약이라 테(1dp 바탕 띠)를 가운데에서 양쪽으로 넓혀 그린다 */
.va-m-v .va-m-chips .v4-pill{background:linear-gradient(var(--v4-gold),var(--v4-gold)) 50% 0/0% 100% no-repeat,var(--v4-ln2)}
.va-m-v .va-m-chips .v4-pill.on{background-size:100% 100%,auto}
.va-m-v .va-m-chips .v4-pill>span{font-size:11.5px;padding:0 20px}
@keyframes va-m-chi{from{background-size:0% 100%,auto}to{background-size:100% 100%,auto}}
@keyframes va-m-cho{from{background-size:100% 100%,auto}to{background-size:0% 100%,auto}}
.va-m-d7 .gA,.va-m-d7 .gB{position:absolute;left:13px;right:13px;top:176px}
.va-m-d7 .gB{opacity:0}
.va-m-d7 .gB .v4-row{opacity:0}
.va-m-go.va-m-d7 .c0{animation:va-m-cho 150ms var(--va-std) 400ms both}
.va-m-go.va-m-d7 .c1{animation:va-m-chi 300ms var(--va-std) 430ms both}
.va-m-go.va-m-d7 .gA{animation:va-m-fo 150ms var(--va-std) 400ms both}
.va-m-go.va-m-d7 .gB{animation:va-m-fi 1ms linear 550ms both}
.va-m-go.va-m-d7 .gB .v4-row{animation:va-m-rowi 300ms var(--va-dec) calc(550ms + var(--i) * 40ms) both}
@keyframes va-m-rowi{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.va-m-go.va-m-d7 .va-m-tap{animation:va-m-tapk 300ms linear 250ms both}
.va-m-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.va-m-v .v4-pill.va-m-fab>span{height:42px;padding:0 24px}
.va-m-fab .l2{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:6px;opacity:0}
.va-m-go.va-m-d7 .va-m-fab .l1{animation:va-m-fo 150ms var(--va-std) 450ms both}
.va-m-go.va-m-d7 .va-m-fab .l2{animation:va-m-fi 150ms var(--va-std) 450ms both}
.va-m-go.va-m-d7 .va-m-fab>span{animation:va-m-fabw 300ms var(--va-std) 450ms both}
@keyframes va-m-fabw{from{min-width:var(--w0)}to{min-width:var(--w1)}}
/* D8 떠 있는 단추 → 시트 */
.va-m-d8 .v4-sheet{transform:translateY(100%)}
.va-m-go.va-m-d8 .va-m-fab{animation:va-m-fabo 150ms var(--va-acc) 300ms both}
@keyframes va-m-fabo{to{opacity:0;transform:scale(.92)}}
.va-m-go.va-m-d8 .v4-dim{animation:va-m-fi 200ms var(--va-std) 300ms both}
.va-m-go.va-m-d8 .v4-sheet{animation:va-m-up 450ms var(--va-dec) 300ms both}
.va-m-go.va-m-d8 .va-m-bc{animation:va-m-bandk 450ms var(--va-dec) 450ms both}
.va-m-go.va-m-d8 .va-m-tap{animation:va-m-tapk 300ms linear 0ms both}
.va-m-go.va-m-d8 .va-m-fab>span{animation:va-m-pp 200ms linear 60ms both}
/* D10 붓질 띠 */
.va-m-d10 .bl{display:flex;flex-direction:column;gap:20px;padding:22px 16px}
.va-m-d10 .bl small{display:block;font-size:9.5px;color:var(--v4-t3);margin-bottom:3px}
.va-m-go.va-m-d10 .k3 .va-m-bc{animation:va-m-bandk 300ms var(--va-std) 200ms both}
.va-m-go.va-m-d10 .k4 .va-m-bc{animation:va-m-bandk 450ms var(--va-dec) 200ms both}
.va-m-go.va-m-d10 .k6 .va-m-bc{animation:va-m-bandk 600ms var(--va-dec) 200ms both}
.va-m-go.va-m-d10 .km .va-m-bc{animation:va-m-bandk 450ms var(--va-dec) calc(200ms + var(--i) * 40ms) both}
/* 동작 줄이기 판: 모든 움직임을 즉시로(자리 · 투명도가 그 시각에 바로 바뀜) */
.va-m-rmv *,.va-m-rmv{animation-timing-function:steps(1,start)!important}

/* ───── 3. 효과 ───── */
.va-m-fx{position:absolute;inset:0;--bg:#1b1c2a;--prim:#eeeeee;--shc:#000000}
.va-m .lqst.hm6.va-m-stg{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#1b1c2a}
.va-m .lqst.hm6.va-m-stg[data-flip="1"] canvas.cardcv{display:block;opacity:1}
.va-m .lqst.hm6.va-m-stg .lqfb{position:absolute;inset:0;display:grid;place-items:center}
.va-m .trL{background:linear-gradient(180deg,#1b1c2a,#16171f)}
.va-m .lqt{position:absolute;inset:0}
.va-m .hmsw.va-m-sw{position:absolute;inset:0;cursor:default;flex:none}
.va-m .lqt.va-m-off{visibility:hidden}
.va-m .va-m-mo{position:absolute;inset:0;pointer-events:none;z-index:6}
.va-m .va-m-mo i{position:absolute;display:block}
.va-m-hui{position:absolute;inset:0;z-index:4;pointer-events:none;opacity:var(--uio,1)}
.va-m-hui .tp{position:absolute;left:6px;right:6px;top:28px;height:40px;display:flex;justify-content:space-between;color:#eeeeee}
.va-m-hui .tp span{width:38px;height:38px;display:grid;place-items:center}
.va-m-hui .bt{position:absolute;left:0;right:0;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center;padding:0 24px}
.va-m-hui .bt b{font:400 17px/1.3 var(--fsr);color:#eeeeee}
.va-m-hui .bt p{margin:0;font-size:11px;line-height:1.5;color:#b4b4b4}
.va-m-hui .nv{display:flex;align-items:center;gap:6px;pointer-events:auto}
.va-m-hui .nv>span{width:38px;height:38px;display:grid;place-items:center;color:#b4b4b4}
.va-m-hui .v4-pill{pointer-events:auto}
.va-m-hit2{position:absolute;left:40px;right:40px;top:120px;height:330px;z-index:5;cursor:pointer}
.va-m-ov{position:absolute;inset:0}
.va-m-ov .bd{position:absolute;left:13px;right:13px;top:80px}
.va-m-lk{position:absolute;left:0;right:0;top:94px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 26px}
.va-m-seal{position:relative;width:126px;height:126px}
.va-m-seal canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .25s;-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 71%);mask-image:radial-gradient(circle,#000 58%,transparent 71%)}
.va-m-seal canvas.on{opacity:1}
.va-m-seal .fb{position:absolute;inset:22px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#b8404f,#6d1520 70%);transition:opacity .25s}
.va-m-seal canvas.on+.fb{opacity:0}
.va-m-lk .va-m-bw{margin-top:16px}
.va-m-lk p{margin:8px 0 16px;font-size:11px;line-height:1.6;color:#b4b4b4}
.va-m-band{position:absolute;left:0;right:0;top:150px;height:174px;z-index:8;pointer-events:none;opacity:0;background:#16171f}
.va-m-band.on{opacity:1}
.va-m-band .st6{position:absolute;inset:0}
.va-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.va-m-band .st6.lqon canvas{opacity:1}
.va-m-band .lqm6{position:absolute;inset:0}
.va-m-band .lqm6 i{position:absolute;top:50%;height:2px;margin-top:-1px;width:6%}
.va-m-nd{position:absolute;width:124px;box-sizing:border-box;padding:8px 10px;background:var(--v4-row);border:1px solid var(--v4-ln2);font-size:11px;line-height:1.4;z-index:3}
.va-m-nd small{display:block;font-size:9px;color:var(--v4-t3)}
.va-m-nd b{display:block;font:400 12.5px var(--fsr)}
.va-m-ln{position:absolute;height:1px;background:rgba(238,238,238,.45);transform-origin:0 50%;z-index:2;opacity:0}
.va-m-ln.on{opacity:1}
.va-m-sv{position:relative;display:inline-block;font-size:9.5px;color:var(--v4-t2);padding:0 2px 4px}
.va-m-sv>i{position:absolute;left:0;right:0;bottom:0;height:1px}
.va-m-st0{position:absolute;right:8px;top:28px;height:40px;display:flex;align-items:center;gap:4px;z-index:5}
.va-m-blk{margin:0 0 9px;font:400 11.5px/1.65 var(--fsr);color:var(--v4-t1)}
.va-m-blk b{display:block;font:600 9.5px var(--fs);color:var(--v4-t2);margin-bottom:1px}
.va-m-fxb{display:flex;gap:6px;flex-wrap:wrap}
"""


# ───────────────────────── 부품 ─────────────────────────
def bandx(text, sm=False):
    """그어지는 붓질 띠 제목. 띠만 든 사본(글자 투명)을 마스크로 드러내고, 글자는 처음부터 보인다."""
    c = "v4-band" + (" sm" if sm else "")
    return (f'<div class="va-m-bw"><div class="v4-h va-m-bc" aria-hidden="true"><span class="{c}">{text}</span></div>'
            f'<div class="v4-h va-m-bx"><span class="{c}">{text}</span></div></div>')


def ring():
    """금 테 — 위 가운데에서 양쪽으로 돌아 아래 가운데에서 만나는 두 반쪽."""
    return ('<svg class="va-m-ring" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">'
            '<path d="M50 0H100V100H50" pathLength="1"/><path d="M50 0H0V100H50" pathLength="1"/></svg>')


def tap(x, y, cls=""):
    return f'<i class="va-m-tap{" " + cls if cls else ""}" style="left:{x}px;top:{y}px" aria-hidden="true"></i>'


def ctl(ms, rm=True):
    b = ('<div class="va-m-ctl"><button type="button" data-vam-go>다시</button>'
         + ('<button type="button" data-vam-rm aria-pressed="false">동작 줄이기</button>' if rm else "")
         + f'<input type="range" min="0" max="{ms}" step="10" value="{ms}" data-vam-scrub aria-label="시간"><output>{ms}ms</output></div>')
    return b


def demo(key, body, ms, label, sub, h=620, light=False, rm=True):
    """움직임 데모 한 대 — 「다시」 · 동작 줄이기 · 시간 끌기."""
    cls = f"v4 va-m va-m-{key}" if light and key != "spw" else f"v4 v4g-nav va-m va-m-{key}"
    f = phone(f'<div class="v4-v va-m-v">{body}</div>', "ink", not light, cls=cls, label=label, sub=sub, h=h)
    f = f.replace('<figure class="pf ', f'<figure data-vam="{key}" data-ms="{ms}" class="pf ', 1)
    return f.replace("</figure>", ctl(ms, rm) + "</figure>")


# ═════════════════════════ 1. 스플래시 ═════════════════════════
CX, CY, CR = 150, 100, 36          # 검은 원
NX, NY = 150, 282                  # 모래시계 목 = 사무소 무대(3D)에서 잰 모래시계 목 자리(무대 300×620, 화면에서 잼)
S = 1.12                           # 무대 모래시계 위아래 판이 목에서 약 ±100px — 같은 크기


def _flows():
    out = []
    n = 9
    for i in range(n):
        a = math.radians(28 + i * (124 / (n - 1)))
        x0, y0 = CX + CR * math.cos(a), CY + CR * math.sin(a)
        dx = x0 - CX
        c1 = (x0 + dx * .55, y0 + 62)
        c2 = (NX + dx * .12, NY - 78)
        d = f"M{x0:.1f} {y0:.1f}C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {NX} {NY - 6}"
        dl = 250 + abs(i - (n - 1) / 2) * 34      # 가운데 줄이 먼저, 바깥 줄이 늦게
        out.append(f'<path class="fl" d="{d}" pathLength="1" style="--d:{dl:.0f}ms"/>')
    return "".join(out)


def _glass():
    k = lambda x, y: f"{NX + x * S:.1f} {NY + y * S:.1f}"
    segs = []
    for sx in (1, -1):
        for sy in (-1, 1):
            segs.append(f'<path class="gl" d="M{k(5 * sx, 0)}L{k(5 * sx, 6 * sy)}L{k(45 * sx, 56 * sy)}L{k(50 * sx, 88 * sy)}" pathLength="1"/>')
    for sy in (-1, 1):
        for sx in (1, -1):
            segs.append(f'<path class="pl" d="M{k(0, 90 * sy)}L{k(54 * sx, 90 * sy)}" pathLength="1"/>')
    thread = f'<path class="th" d="M{k(0, 6)}L{k(0, 74)}" pathLength="1"/>'
    mound = f'<path class="md" d="M{k(-30, 88)}Q{k(0, 66)} {k(30, 88)}Z"/>'
    return "".join(segs) + thread + mound


def splash_layer(light=False, x=True):
    rim = (f'<path class="rim" d="M{CX} {CY + CR}A{CR} {CR} 0 0 1 {CX} {CY - CR}" pathLength="1"/>'
           f'<path class="rim" d="M{CX} {CY + CR}A{CR} {CR} 0 0 0 {CX} {CY - CR}" pathLength="1"/>')
    svg = (f'<svg viewBox="0 0 300 620" aria-hidden="true"><circle class="c" cx="{CX}" cy="{CY}" r="{CR}"/>{rim}{_flows()}{_glass()}</svg>')
    cls = "va-m-spl" + (" lt" if light else "") + (" x" if x else "")
    return f'<div class="{cls}" role="img" aria-label="Civilight 시작 장면">{svg}<div class="nm">CIVILIGHT</div><i class="ru"></i></div>'


def _glass_still():
    """단계 띠용 — 무대 모래시계 자리를 선 그림으로 대신(정지)."""
    k = lambda x, y: f"{NX + x * S:.1f} {NY + y * S:.1f}"
    d = "".join(f'M{k(5 * sx, 0)}L{k(5 * sx, 6 * sy)}L{k(45 * sx, 56 * sy)}L{k(50 * sx, 88 * sy)}' for sx in (1, -1) for sy in (-1, 1))
    d += "".join(f'M{k(-54, 90 * sy)}L{k(54, 90 * sy)}' for sy in (-1, 1))
    return (f'<svg class="hgs" viewBox="0 0 300 620" aria-hidden="true"><path d="{d}" fill="none" stroke="rgba(214,214,218,.75)" stroke-width="1.2"/>'
            f'<ellipse cx="{NX}" cy="{NY}" rx="96" ry="20" fill="none" stroke="rgba(200,215,255,.45)" stroke-width="1.5"/></svg>')


def home_static(light=False, hg=False):
    from v4_kit import art
    dots = '<i class="on"></i><i></i><i></i><i></i><em>+</em>'
    mid = _glass_still() if hg else f'<div class="fr">{art("palace", 112, 154)}</div>'
    return ('<div class="va-m-home">'
            f'<div class="tp"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
            f'{mid}'
            '<div class="bt"><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p><i>오늘 9:12</i>'
            f'<div class="nv"><span>{ic("chev", 18, 1.6, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book")}<span>{ic("chevr", 18, 1.6)}</span></div>'
            f'<div class="dt">{dots}</div></div></div>')


def splash_live():
    body = '<div class="va-m-fx va-m-sp0">' + _stage() + _home_ui() + '</div>' + splash_layer()
    return demo("sp", body, 1950,
                "① 시작 장면 — 남흑 타이틀(1600 + 350ms) (새 효과)",
                "게임 타이틀 화면 문법: 남흑 바탕 · 위 가운데 검은 원 + 가는 금 테 · 은빛 가는 선 아홉 줄이 아래로 흘러 하나로 모임 · 넓은 자간 세리프. "
                "선이 모이는 자리 · 모래시계 테 크기 = 사무소 「모래시계 보기」 무대의 목 · 유리(무대에서 잰 값)라, 교차 페이드 350ms 동안 선 그림이 뒤의 실제 무대(앱 효과 그대로)로 이어진다. "
                "처음 값 「현상 액자 보기」에서는 액자가 같은 자리에 들어선다(④ 끝 칸과 정해 주실 것). "
                "누르면 건너뛰기(앱 그대로). 금 테는 「금은 고른 것 · 숫자에만」의 예외 — 타이틀 화면 한 곳에만(정해 주실 것).", rm=False)


def splash_light():
    body = ('<div class="va-m-home" style="background:#F4F1EA"></div>' + splash_layer(light=True, x=False))
    return demo("spw", body, 1600,
                "② 밝게 — 아이보리 바탕",
                "같은 시간표. 바탕 #F4F1EA(앱 markContainer 밝음), 검은 원 = 먹 #202020, 테 = mark 밝음 #76685A, 선 = 먹 회색. "
                "밝은 테마의 첫 화면 무대는 먹(앱 그대로)이라 교차 페이드는 ①과 같다(여기선 생략).", light=True, rm=False)


def splash_rm():
    f = phone('<div class="v4-v va-m-v">' + home_static() + '</div>', "ink", True, cls="v4 v4g-nav va-m",
              label="③ 동작 줄이기 — 장면 없음(앱 그대로)",
              sub="시스템 「애니메이션 삭제」면 시작 장면을 그리지 않고 시스템 스플래시 바탕(단색) 다음 바로 사무소. "
                  "앱도 지금 그렇다(Root.kt — 큰 연출 · 동작 줄이기 조건). 깜빡임 · 밝기 왕복 없음.")
    return f


FILM = [(0, "0", "시스템 스플래시 단색"), (300, "300", "원 · 금 테"), (700, "700", "선이 흘러내림"),
        (1100, "1100", "모래시계 테 · 이름"), (1500, "1500", "다 그림 · 멈춤"), (1800, "1800", "사무소로 교차 페이드")]


def splash_film():
    fr = "".join(f'<div class="fm"><div class="bx"><div class="in va-m-go" style="--t:-{t}ms">{home_static(hg=True)}{splash_layer()}</div></div>'
                 f'<div class="fc">{ms}ms<b>{cap}</b></div></div>' for t, ms, cap in FILM)
    return ('<figure class="pf va-m-filmf"><div class="va-m-film">' + fr + '</div>'
            '<figcaption><b>④ 단계 띠 — 같은 시간표를 멈춰 뽑은 여섯 장</b>'
            '<span>① 휴대폰과 같은 CSS 시간표를 그 시각에 멈춘 그림(축소 1/3). 0ms는 시스템 스플래시와 같은 단색이라 이어받는 순간 이음매가 없다. 끝 칸의 무대 모래시계는 선 그림으로 대신했다(실제는 ①의 3D 무대).</span></figcaption></figure>')


SPLASH_STEPS = [
    ("0", "—", "—", "시스템 스플래시 = 단색 남흑 #1B1C2A, 아이콘 투명(splash_blank 그대로)", "그대로"),
    ("0–450", "450", "강조 감속", "검은 원 나타남(투명도 0→1 · 크기 .94→1) + 금 테가 아래에서 양쪽으로 그어져 위에서 만남(1dp)", "없음"),
    ("250–990", "600 × 9", "표준", "은빛 선 아홉 줄(0.95dp)이 원 아래 반원에서 흘러 목에서 하나로 — 가운데 줄 먼저, 바깥 줄 34ms씩 늦게", "없음"),
    ("850–1250", "400", "강조 감속", "모래시계 테가 목에서 위아래로 그어짐(1.4dp) · 1000–1300 위아래 판이 가운데서 양쪽으로(1.8dp)", "없음"),
    ("1050–1450", "300 + 300", "표준 · 강조 감속", "목 아래 실 한 줄 + 아래 모래 둔덕(투명도 .3) · 1250–1550 선 다발이 .38로 옅어짐", "없음"),
    ("950–1400", "450", "강조 감속", "「CIVILIGHT」 17sp 세리프, 자간 .62em → .42em + 나타남", "없음"),
    ("1100–1400", "300", "표준", "괘선(160dp)이 가운데 마름모에서 양쪽으로", "없음"),
    ("1400–1600", "200", "—", "멈춤(한 박)", "—"),
    ("1600–1950", "350", "선형", "사무소로 교차 페이드(앱 SPLASH_CROSSFADE 그대로)", "—"),
]


def splash_table():
    h = "<tr><th>ms</th><th>길이</th><th>곡선</th><th>무엇이</th><th>동작 줄이기</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in SPLASH_STEPS) + "</table>"


SPLASH_NOTES = (
    '<h3 style="margin-top:20px">시간표 — 합 1600 + 350ms (앱 길이 그대로)</h3>' + splash_table()
    + '<p class="note v4-ref"><b>안드로이드 SplashScreen API에서 되는 것 · 안 되는 것</b><br>'
      '· 시스템 스플래시는 <b>단색 하나</b>(<code>windowSplashScreenBackground</code>)와 아이콘뿐이다. 남흑의 위→아래 그러데이션은 0프레임이 될 수 없어 '
      '단색 #1B1C2A로 시작하고, 앱이 이어받은 뒤 그러데이션 바탕으로 바뀐다(차이 ΔE 2 안팎이라 이음매가 안 보임). '
      '<br>· 이 단색은 테마별이 아니라 <b>밝게/어둡게 두 가지</b>(values · values-night)로만 고정된다. 지금 앱은 #F9F9F9 / #111111 — 이 변형은 밝음 #F9F9F9 → #F4F1EA(②의 아이보리), 어두움 #111111 → #1B1C2A로 바꾸자는 제안이고, '
      '그러면 탐정 테마가 아닌 다른 테마의 시작도 이 두 색이 된다(정해 주실 것).'
      '<br>· 아이콘은 지금처럼 투명(<code>splash_blank</code>) — 앱이 빈 바탕부터 그린다. 별칭(activity-alias) 아이콘은 스플래시 테마를 못 가지므로 아이콘별 장면은 어차피 앱 쪽에서.'
      '<br>· 이어받기: <code>installSplashScreen()</code> 뒤 첫 프레임에 같은 단색 + 장면 0프레임(빈 화면). <code>setKeepOnScreenCondition</code>은 쓰지 않는다(덜 그린 화면을 보이지 않으면 충분).'
      '<br>· 강제 재생 · 누르면 건너뛰기 · 핫 스타트엔 안 나옴 · 동작 줄이기면 장면 없음 — 모두 앱 지금 규칙 그대로.'
      '<br>· Compose로 옮길 때: <code>Canvas</code> + <code>PathMeasure.getSegment</code>(선 그리기) · <code>graphicsLayer</code>(원 · 이름) · 시간은 <code>Animatable</code> 하나(0→1600) — 셰이더 없음, 120Hz에서 비용이 가장 낮은 축.</p>'
    + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 지금 앱의 탐정 시작 장면(액체 은 방울 → 「C」 → Civilight, WebGL)을 선 그림 장면으로 바꾼다 — 「(새 효과)」. 길이 · 교차 페이드 · 강제 재생은 그대로. '
      '② 게임 타이틀의 코발트 붓 그림 · 픽셀 조각으로 흩어지는 도시 · 「CLICK TO START」 · 서버 칸은 가져오지 않는다(앱에 없는 요소 · 늘 도는 움직임). '
      '③ 상징은 런처 아이콘(펜촉 불꽃)이 아니라 사무소 무대의 모래시계 — 첫 화면으로 이어지게. ④ 이름은 앱 위 막대 글자표처럼 대문자 「CIVILIGHT」, 앱 세리프(실버니아 글꼴은 앱에 넣을 수 없음).</p>'
)


# ═════════════════════════ 2. 모션 ═════════════════════════
def _ms_top(title, small, lead="menu", right=()):
    return top(title, small=small, lead=lead, right=right)


CHS = [("1", "연회의 밤", "블록 31"), ("2", "사라진 은 식기", "블록 24"), ("3", "동쪽 회랑", "블록 12"), ("4", "집사의 알리바이", "블록 3"), ("5", "왕비의 편지", "비어 있음")]


def _chapters():
    return "".join(f'<div class="va-m-ch">{num(n)}<b>{t}</b><i>{s}</i></div>' for n, t, s in CHS)


def d1_sheet():
    sheet = ('<div class="v4-pn v4-sheet"><span class="hdl"></span>' + bandx("새 장")
             + '<div style="margin-top:18px"><div class="v4-in on"><span class="lb">장 제목</span><span class="cur"></span><span class="ph0">비워 두면 「6장」</span></div></div>'
             + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + '</div></div>')
    body = (_ms_top("원고", "은빛 궁전의 밤", right=("plus",)) + f'<div class="va-m-sc">{_chapters()}</div>'
            + '<div class="v4-dim"></div>' + sheet + tap(78, 578))
    return demo("d1", body, 2400, "D1 · 시트 열고 닫기 — 원고 「새 장」 (띠 · 테: 새 효과)",
                "열기: 스크림 200 표준(앱 BackdropMotion) · 시트 450 강조 감속(아래에서) · 붓질 띠 450 강조 감속(150ms부터, 새 효과) · 칸 금 테 150. "
                "닫기(「취소」): 시트 300 강조 가속 · 스크림 150. 글쇠판은 그리지 않음.")


def d2_dialog():
    dlg = ('<div class="v4-pn v4-dlg">' + bandx("「실버리움 연구 노트」를 삭제할까요?", sm=True)
           + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.<br>남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
           + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + '</div></div>')
    body = (_ms_top("서재", "CIVILIGHT", right=("v4_fopen",)) + '<div class="va-m-sc">'
            + row("실버리움 연구 노트", "보관 · 11월 30일", icon="va_m_arch") + row("왕립 감찰원 기록", "어제 23:12", icon="book")
            + '</div><div class="v4-dim"></div>' + dlg + tap(178, 378))
    return demo("d2", body, 2100, "D2 · 확인 창 — 영구 삭제 (띠: 새 효과)",
                "열기: 스크림 200 · 창 300 강조 감속(투명도 0→1 · 크기 .96→1) · 제목 띠 450(120ms부터). 닫기(「취소」): 창 150 강조 가속(→ .98) · 스크림 150. "
                "위험 단추 자리 · 글은 앱 그대로(오른쪽 아래).")


def d3_toast():
    t = toast("「동쪽 회랑의 편지」를 보관했어요", "되돌리기", cls="va-m-t")
    body = (_ms_top("서재", "CIVILIGHT", right=("v4_fopen",)) + '<div class="va-m-sc">'
            + row("왕립 감찰원 기록", "어제 23:12", icon="book") + row("은빛 궁전의 밤", "오늘 9:41", icon="book")
            + '</div>' + t)
    return demo("d3", body, 2900, "D3 · 알림 — 괘선이 마름모에서 양쪽으로 (새 효과)",
                "200ms부터: 위 · 아래 괘선 300 표준(가운데 마름모만 먼저 보이고 양쪽으로 잘라 드러냄 — 마름모가 찌그러지지 않게 늘이지 않음) · 판 150 · 글 · 「되돌리기」 150(+150). "
                "사라짐 150 강조 가속. 앱은 「길게」(10초) — 데모는 줄임.")


def d3_light():
    t = toast("「동쪽 회랑의 편지」를 보관했어요", "되돌리기", cls="va-m-t")
    body = (_ms_top("서재", "CIVILIGHT", right=("v4_fopen",)) + '<div class="va-m-sc">'
            + row("왕립 감찰원 기록", "어제 23:12", icon="book") + row("은빛 궁전의 밤", "오늘 9:41", icon="book")
            + '</div>' + t)
    return demo("d3l", body, 2900, "D3 · 밝게 — 같은 알림, 아이보리 바탕",
                "밝은 테마에서도 같은 시간표 · 같은 그어짐. 괘선 · 마름모는 먹 회색, 붓질 띠 · 금 테가 없는 화면이라 금은 0곳. "
                "바탕은 4판 밝음(앱 토큰) — 남흑은 어두운 테마에만.", light=True)


WIKI = [("에드먼드 그레이", "인물", "연회장 집사. 서른 해째 은 식기를 맡았다."), ("은 식기 도난", "사건", "연회 다음 날 아침, 은 식기 넷이 사라졌다."),
        ("리안", "인물", "왕궁에 불려 온 탐정."), ("식기장", "장소", "연회장 옆 은 식기 보관장."), ("마거릿 인", "인물", "식기장 열쇠를 맡은 하녀.")]


def d4_push():
    rows = "".join(row(t, f"{k} · {d}", icon="person" if k == "인물" else ("event" if k == "사건" else "place"),
                       cls="va-m-hit" if i == 0 else "") for i, (t, k, d) in enumerate(WIKI))
    a = '<div class="va-m-pa">' + _ms_top("위키", "은빛 궁전의 밤") + f'<div class="va-m-sc">{rows}</div></div>'
    b = ('<div class="va-m-pb">' + top("에드먼드 그레이", small="위키 · 인물", lead="back", right=("va_m_staro", "more"))
         + '<div class="va-m-sc">' + bandx("에드먼드 그레이")
         + '<div class="va-m-cap" style="padding-top:4px">연회장 집사. 서른 해째 은 식기를 맡았다. · 궁전 시종단</div>'
         + '<div class="va-m-paper"><b>서른 해째</b> 연회장의 은 식기를 맡아 온 집사. 식기장 열쇠는 늘 허리춤에 두었다고 말한다. '
           '연회 다음 날 아침, 가장 먼저 식기장이 비었음을 알렸다.</div></div></div>')
    body = a + b + tap(70, 108, "a") + tap(24, 49, "b")
    return demo("d4", body, 2200, "D4 · 화면 밀어 넣기 — 위키 목록 → 문서 → 뒤로 (띠: 새 효과)",
                "앞으로(앱 그대로): 들어오는 화면 폭 1/8에서 밀려 들어옴 + 나타남 300 강조 감속, 나가는 화면 150 사라짐. "
                "더한 것: 문서 제목 띠 450(120ms 뒤, 새 효과). 뒤로(앱 그대로): 나가는 화면 1/8 밀려 나감 + 사라짐 200 강조 가속, 들어오는 화면 300 나타남.")


def _seg(cls, a, b, sel_a=True):
    sa = ' class="a on"' if sel_a else ' class="a"'
    sb = ' class="b"' if sel_a else ' class="b on"'
    return f'<div class="va-m-seg {cls}"><span{sb}>{b}{ring()}</span><span{sa}>{a}{ring()}</span></div>'


def d5_select():
    seg2 = ('<div class="va-m-seg s2"><span class="a on">높음' + ring() + '</span><span class="b">보통' + ring() + '</span><span>낮음' + ring() + '</span></div>')
    body = (top("화면 효과", small="설정", lead="back") + '<div class="va-m-sc">'
            + '<div class="va-m-rl"><b>연출 품질</b><i>낮음 = 발열 · 배터리 절약</i></div>' + seg2
            + '<div class="va-m-cap" style="padding-top:2px">⋯ 자동 해상도 조절 · 홈 배치 등 사이 줄 생략 ⋯</div>'
            + '<div class="va-m-rl"><b>사무소 보기</b><i>넘기기 · 색은 어느 쪽이든 같아요</i></div>'
            + _seg("s1", "현상 액자", "모래시계")
            + '<div class="va-m-cap">시스템 「애니메이션 삭제」가 켜져 있으면 끝 그림만 보여요.</div></div>'
            + tap(94, 267, "a") + tap(150, 163, "b"))
    return demo("d5", body, 1900, "D5 · 고름 — 금 테가 그어짐 (새 효과)",
                "누르면: 앞 칸 금 테 150 표준으로 지워짐 · 새 칸 금 테 300 표준으로 위 가운데에서 양쪽으로 그어져 아래에서 만남(30ms 늦게) · 글 색 150. "
                "설정 › 화면 효과 발췌 — 두 SegRow의 순서 · 글은 앱 그대로, 사이 줄은 생략. 금 테 1dp = 묶음마다 고른 것 한 칸에만.")


AR = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다. · 오늘", "palace"),
      ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들. · 어제", "archive"),
      ("동쪽 회랑의 편지", "봉인된 편지 한 통. · 12월 14일", "letters"),
      ("실버리움 연구 노트", "틈으로 스미는 은. · 12월 2일", "lab")]


def _arrow(i, t, d, k, cls="", style=""):
    from v4_kit import art
    return (f'<div class="r{" " + cls if cls else ""}" style="{style}"><span class="gp">{ic("va_m_grip", 16, 1.2)}</span>'
            f'<span class="cv">{art(k, 32, 43)}</span><span class="tx"><b>{t}</b><i>{d}</i></span>'
            f'<span class="mo">{ic("more", 16, 1.6)}</span>{ring() if "m" in cls.split() else ""}</div>')


def _ar_head():
    return ('<div class="v4-top" style="padding-right:8px"><span class="ld">' + ic("x", 18, 1.5) + '</span>'
            '<span class="tt"><small>즐겨찾기 4개</small><b>사무소 정리</b></span>' + pill("완료", "pr") + '</div>'
            '<div class="va-m-hn">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>')


def d6_remove():
    rows = "".join(_arrow(i, t, d, k, "x" if i == 1 else "") for i, (t, d, k) in enumerate(AR))
    menu = ('<div class="v4-pn va-m-mn">' + row("앞으로 옮기기", icon="va_m_up")
            + row("뒤로 옮기기", icon="va_m_dn") + row("서재에서 보기", icon="book") + '<hr>' + row("즐겨찾기에서 빼기", icon="va_m_staro") + '</div>')
    t = toast("사무소에서 뺐어요", "되돌리기", cls="va-m-t")
    body = (_ar_head() + f'<div class="va-m-ar">{rows}<div class="end">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div></div>'
            + menu + t + tap(262, 210, "a") + tap(150, 352, "b") + tap(250, 527, "c"))
    return demo("d6", body, 3000, "D6 · 목록 줄 빼기 · 보관 + 되돌리기",
                "⋮ → 메뉴 150 강조 감속(⋮ 자리에서 펴짐) → 「즐겨찾기에서 빼기」 → 줄이 접힘 300 강조 가속(투명도 먼저 150) · 아래 줄이 따라 올라옴 → "
                "알림 「사무소에서 뺐어요」 + 되돌리기(괘선 그어짐) → 되돌리기 → 줄이 제자리에서 펴짐 300 강조 감속. 서재 「보관」 + 되돌리기도 같은 움직임(책 칸은 가로로 접힘).")


def d7_chips():
    from v4_kit import pill as _p
    chips = ('<div class="va-m-chips">' + _p("전체 9", cls="c0 on") + _p("인물 4", icon="person", cls="c1")
             + _p("장소 2", icon="place") + _p("사건 1", icon="event") + '</div>')
    ga = "".join(row(t, f"{k} · {d}", icon="person" if k == "인물" else ("event" if k == "사건" else "place")) for t, k, d in WIKI)
    pp = [w for w in WIKI if w[1] == "인물"] + [("왕비 엘리너", "인물", "연회를 연 왕비.")]
    gb = "".join(row(t, f"{k} · {d}", icon="person", attrs=f'style="--i:{i}"') for i, (t, k, d) in enumerate(pp))
    fab = ('<button class="v4-pill pr va-m-fab" style="--w0:118px;--w1:150px"><span><b class="l1" style="display:flex;align-items:center;gap:6px;font-weight:400">'
           + ic("plus", 15, 1.5) + '새 문서</b><b class="l2" style="font-weight:400">' + ic("plus", 15, 1.5) + '새 인물 문서</b></span></button>')
    body = (_ms_top("위키", "은빛 궁전의 밤") + '<div class="va-m-sc">' + '<div class="v4-in" style="min-height:38px"><span class="ph0">이름 · 본문 검색</span></div>'
            + chips + '</div>' + f'<div class="gA">{ga}</div><div class="gB">{gb}</div>' + fab + tap(156, 172))
    return demo("d7", body, 1500, "D7 · 칩 바꾸기 — 위키 분류 (테 · 목록 차례로: 새 효과)",
                "「인물」을 누르면: 「전체」 금 테 150으로 지워짐 · 「인물」 금 테 300 그어짐 · 목록 150 사라짐 → 새 목록 줄마다 300 강조 감속(6dp 올라옴, 40ms 간격, 최대 6줄) · "
                "떠 있는 단추 글 「새 문서」 → 「새 인물 문서」 150 겹쳐 바뀜 + 폭 300 표준. 고른 칩을 다시 누르면 전체(앱 그대로).")


def d8_fab():
    sheet = ('<div class="v4-pn v4-sheet"><span class="hdl"></span>' + bandx("새 문서")
             + '<div style="margin-top:18px"><div class="v4-in on"><span class="lb">이름</span><span class="cur"></span><span class="ph0">인물 이름</span></div>'
             + '<div class="v4-in"><span class="ph0">한 줄 설명 (선택)</span></div></div>'
             + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + '</div></div>')
    ga = "".join(row(t, f"{k} · {d}", icon="person" if k == "인물" else ("event" if k == "사건" else "place")) for t, k, d in WIKI)
    fab = '<button class="v4-pill pr va-m-fab"><span>' + ic("plus", 15, 1.5) + '새 문서</span></button>'
    body = (_ms_top("위키", "은빛 궁전의 밤") + f'<div class="va-m-sc" style="top:80px">{ga}</div>' + fab
            + '<div class="v4-dim"></div>' + sheet + tap(236, 562))
    return demo("d8", body, 1500, "D8 · 떠 있는 단추 → 시트 (띠: 새 효과)",
                "누름 표시 200 → 단추 150 강조 가속으로 줄며 사라짐(.92) · 같은 순간 스크림 200 · 시트 450 강조 감속 · 띠 450(150ms 늦게). "
                "단추가 시트로 「늘어나는」 컨테이너 변환은 쓰지 않음 — 두 면의 모양(육각 알약 ↔ 판)이 달라 흉내가 지저분해짐.")


def d9_drag():
    pos = [0, 63, 126, 189]
    order = AR
    rows = ""
    for i, (t, d, k) in enumerate(order):
        cls = "m" if i == 2 else ("s" if i == 1 else "")
        rows += _arrow(i, t, d, k, cls, f"top:{pos[i]}px")
    body = (_ar_head() + f'<div class="va-m-ar">{rows}<div class="end" style="position:absolute;left:0;right:0;top:252px">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div></div>'
            + '<div class="va-m-an" style="top:430px">「동쪽 회랑의 편지」 — 2번째 자리로</div>' + tap(30, 118 + 126 + 28, "h"))
    return demo("d9", body, 2000, "D9 · 끌어 순서 바꾸기 — 사무소 정리 (금 테: 새 효과)",
                "길게 누름(400) → 들림 150: 1.02배 + 그림자 + 금 테 300(고른 것) → 손가락을 따라 이동(앱처럼 손을 따라감) · 반 칸을 넘으면 옆 줄이 300 표준으로 비켜남 → "
                "놓음: 제자리 150 · 금 테 150 지워짐 · 안내 줄 「… — 2번째 자리로」(앱 announce 문구). 앱은 들린 줄 = 1.5dp 진한 테 + 6dp 그림자.")


def d10_band():
    km = ("".join(f'<div class="km" style="--i:{i}">{bandx(t, sm=True)}</div>' for i, t in enumerate(["진행 중", "보관", "이어 쓰기"])))
    body = (top("붓질 띠 — 속도 비교", small="시안", lead=None) + '<div class="bl" style="position:absolute;top:74px;left:0;right:0">'
            + '<div class="k3"><small>300ms · 표준</small>' + bandx("새 프로젝트") + '</div>'
            + '<div class="k4"><small>450ms · 강조 감속 — 제안</small>' + bandx("새 프로젝트") + '</div>'
            + '<div class="k6"><small>600ms · 강조 감속</small>' + bandx("새 프로젝트") + '</div>'
            + '<div><small>구역 제목 여럿 — 40ms 간격(최대 3)</small><div style="display:flex;flex-direction:column;gap:6px">' + km + '</div></div></div>')
    return demo("d10", body, 900, "D10 · 붓질 띠 제목 등장 — 길이 비교 (새 효과)",
                "띠만 왼쪽에서 오른쪽으로 잘라 드러냄(늘이지 않음) — 글자는 0ms부터 읽힌다. 450 강조 감속이 「한 번 쓱」에 가장 가깝고, 600은 느려서 띠를 기다리게 된다. "
                "시트 · 확인 창 · 문서 제목은 그 판이 자리 잡는 동안(120–150ms 늦게) 한 번. 목록 · 스크롤 중에는 다시 그리지 않음.", h=520)


TOKENS = [
    ("dur.short / medium / long / moment", "150 / 300 / 450 / 900ms", "앱 CvMotion 그대로", "0(즉시)"),
    ("ease.std", "cubic-bezier(.2, 0, 0, 1)", "앱 Standard — 상태 바뀜 · 금 테 · 괘선", "—"),
    ("ease.emph.dec", "(.05, .7, .1, 1)", "앱 EmphasizedDecelerate — 들어옴 · 붓질 띠", "—"),
    ("ease.emph.acc", "(.3, 0, .8, .15)", "앱 EmphasizedAccelerate — 나감", "—"),
    ("ease.sp", "(.4, 0, .2, 1)", "앱 효과 Ease.SP — 액체 전환 이동", "—"),
    ("scrim.open / close", "200 / 150 · 표준 · 어둡게 .32(흐림 못 하면 .40)", "앱 BackdropMotion 그대로", "즉시"),
    ("nav.push", "1/8 밀려 들어옴 + 나타남 300 강조 감속 · 나가는 화면 150", "앱 Root.kt 그대로", "즉시"),
    ("nav.pop", "들어옴 300 나타남 · 나가는 화면 1/8 + 사라짐 200 강조 가속", "앱 Root.kt 그대로", "즉시"),
    ("va.sheet.in / out", "450 강조 감속 / 300 강조 가속", "변형 제안(앱은 M3 기본)", "즉시"),
    ("va.dialog.in / out", "300 강조 감속(.96→1 + 투명도) / 150 강조 가속(→ .98)", "변형 제안(앱은 M3 기본)", "즉시"),
    ("va.band.draw (새 효과)", "450 강조 감속, 판보다 120–150 늦게, 여럿이면 40 간격 최대 3", "붓질 띠 · 시트 · 확인 창 · 문서 제목", "다 그린 띠"),
    ("va.rule.draw (새 효과)", "300 표준, 가운데 마름모에서 양쪽 · 글 150(+150)", "괘선 알림 · 시작 장면 괘선", "다 그린 선"),
    ("va.ring.draw (새 효과)", "새 칸 300 표준(위 가운데 → 아래 가운데) · 앞 칸 150 지움", "고른 것 금 테 · 들린 줄", "끝 테"),
    ("va.row.collapse / expand", "300 강조 가속(투명도 먼저 150) / 300 강조 감속(투명도 나중 150)", "줄 빼기 · 보관 · 되돌리기", "즉시"),
    ("va.list.stagger", "줄마다 300 강조 감속 · 6dp 올라옴 · 40ms 간격 최대 6", "칩 · 탭 바꾼 뒤 목록", "간격 0 · 즉시"),
    ("va.drag.lift / drop", "들림 150(1.02배 + 그림자) · 비켜남 300 표준 · 놓음 150 — 손 따라감은 손가락 그대로", "끌어 옮기기", "들림 표시만"),
    ("va.splash", "1600 + 350 교차(9단계 — 1절 표)", "앱 길이 그대로, 장면만 새 효과", "장면 없음"),
]


def token_table():
    h = "<tr><th>토큰</th><th>값</th><th>쓰임 · 근거</th><th>동작 줄이기</th></tr>"
    return ('<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in TOKENS) + "</table>"
            + '<p class="note v4-ref"><b>스프링을 쓰지 않은 이유</b> · 변형 A의 움직임은 「그어짐」 — 선이 끝에서 튀면 붓이 미끄러진 것처럼 보인다. 그래서 되튐 없는 트윈만 쓰고 길이는 앱 사다리(150/300/450) 안에서 고른다. '
              '손으로 끄는 것(시트 끌어 내리기 · 끌어 옮기기)만 손가락을 그대로 따라가고, 놓은 뒤는 M3 표준 공간 스프링(감쇠 0.9 · 강성 700, 약 193ms — research/sp-motion-vfx.md 표, 되튐 거의 없음)으로 제자리 — 웹 데모는 같은 길이의 트윈으로 그렸다.</p>')


# ═════════════════════════ 3. 효과 ═════════════════════════
def _stage(extra="", flip=False, bud=90000):
    card = '<canvas class="cardcv" aria-hidden="true"></canvas>' if flip else ""
    fl = ' data-flip="1" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6"' if flip else ""
    lab = "현상 액자 — 아크릴 두 장 사이의 표지 그림" if flip else "빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"
    return (f'<div class="lqst hm6 fb va-m-stg" data-bud="{bud}" data-lit="1" data-hue="{HUE0}" data-cmode="ga"{fl}{extra}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="{lab}"></canvas>{card}</div>')


def _home_ui(btn_attrs=""):
    dots = '<div class="va-m-home" style="position:static"><div class="dt" style="display:flex;gap:7px;align-items:center"><i class="on"></i><i></i><i></i><i></i><em>+</em></div></div>'
    return ('<div class="va-m-hui">'
            f'<div class="tp"><span>{ic("menu", 18, 1.5)}</span><span>{ic("book", 18, 1.5)}</span></div>'
            '<div class="bt"><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p>'
            f'<div class="nv"><span>{ic("chev", 18, 1.6, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs=btn_attrs)}<span>{ic("chevr", 18, 1.6)}</span></div>'
            f'{dots}</div></div>')


def vfx_fig(key, body, label, sub, acts=()):
    f = phone(f'<div class="v4-v va-m-v"><div class="va-m-fx" data-vfx="{key}">{body}</div></div>', "ink", True, cls="v4 v4g-nav va-m", label=label, sub=sub)
    if acts:
        b = '<div class="va-m-ctl">' + "".join(f'<button type="button" data-vfx-act="{key}:{a}">{t}</button>' for a, t in acts) + '<output data-vfx-lab="' + key + '"></output></div>'
        f = f.replace("</figure>", b + "</figure>")
    return f


def v1_hourglass():
    body = _stage() + '<div class="va-m-hit2" data-vfx-nudge role="button" aria-label="무대 누르기"></div>' + _home_ui()
    return vfx_fig("hg", body, "V1 · 모래시계 무대 — 사무소(모래시계 보기)",
                   "앱 3D 레이마칭 무대 그대로(유리 · 수은 모래 · 빛 고리 · 매달린 실), 바탕만 남흑으로 다시 렌더링. 빛 색 = 프로젝트 색(그대로). "
                   "무대를 누르면 살짝 기울었다 돌아옴(340ms). 늘 도는 무대는 앱에 이미 있는 효과라 그대로 둔다(60fps 상한).", (("nudge", "누르기"),))


def v2_frame():
    body = _stage(flip=True) + '<div class="va-m-hit2" data-vfx-nudge role="button" aria-label="액자 누르기"></div>' + _home_ui()
    return vfx_fig("fr", body, "V2 · 현상 액자 — 사무소(처음 보기)",
                   "앱 처음 값 「현상 액자」: 맑은 아크릴 두 장 사이 표지 그림 + 뒤 무대(실 · 번짐 · 옅은 금 먼지). 누르면 320ms 3.5% 눌림 + 무지개 띠 한 번(앱 그대로). "
                   "바탕만 남흑.", (("nudge", "누르기"),))


def _overview():
    return ('<div class="va-m-ov">' + top("은빛 궁전의 밤", small="프로젝트", lead="back", right=("more",))
            + '<div class="bd">' + bandx("이어 쓰기", sm=True)
            + '<div class="va-m-cap" style="padding-top:6px">2장 · 사라진 은 식기 — 「자물쇠는 처음부터 잠겨 있었군요.」</div>'
            + row("원고", "5장", icon="quill") + row("위키", "9문서", icon="wiki") + row("추리 보드", "카드 6", icon="nodes") + '</div></div>')


def v3_melt():
    trA = '<div class="hmsw va-m-sw">' + _stage(bud=70000) + '</div>' + _home_ui('data-vfx-act="mt:fwd"')
    body = (f'<div class="lqt tr-hmopen" data-tr="hmopen"><div class="trL trA">{trA}</div><div class="trL trB">{_overview()}</div>'
            '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    return vfx_fig("mt", body, "V3 · 녹는 전환 — 사무소 「열기」 → 개요",
                   "앱 「열기」 그대로: ① 녹기 0–850(위부터 처지고 줄기 다섯이 흘러내려 고임) → ② 퍼짐 700–1260(웅덩이가 화면을 덮음) · 너울 → ③ 1400–1800 막 끝이 말리며 올라가 개요. "
                   "돌아오기 1500(같은 길 거꾸로). 바탕 · 막 아래 화면만 남흑. 녹는 동안 누르면 남은 녹기를 3배로 빨리 감음(앱).",
                   (("fwd", "열기 1800"), ("back", "돌아오기 1500")))


def _chapter(no, title, blocks):
    bl = "".join(f'<div class="va-m-blk"><b>{w}</b>{t}</div>' for w, t in blocks)
    return (top(title, small=f"원고 · {no}장", lead="back", right=("more",)) + f'<div class="va-m-sc" style="padding-top:12px">{bl}</div>')


def v4_trans():
    c2 = _chapter(2, "사라진 은 식기", [("리안", "자물쇠는 처음부터 잠겨 있었군요."), ("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."),
                                     ("", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.")])
    c3 = _chapter(3, "동쪽 회랑", [("", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")])
    wave = (f'<div class="lqt tr-wave" data-tr="wave"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    ov = _overview()
    ms = '<div class="va-m-ov">' + top("원고", small="은빛 궁전의 밤", lead="menu", right=("plus",)) + f'<div class="va-m-sc">{_chapters()}</div></div>'
    veil = (f'<div class="lqt tr-sweep va-m-off" data-tr="sweep"><div class="trL trA">{ov}</div><div class="trL trB">{ms}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    return vfx_fig("tr", wave + veil, "V4 · 액체 전환 — 장 넘기기 물결 · 수은 막",
                   "앱이 고르는 규칙 그대로(LiquidNav.kt): 같은 프로젝트의 장 → 장 = 물결(960 · 뒤로 700, 세 박자: 쓸고 들어옴 345 → 덮고 너울 135 → 밀려 올라가며 다음 장 480), "
                   "개요 · 원고 · 위키 · 추리 보드 사이 패널 이동 = 수은 막(760 · 570). 뒤로 가기에는 수은 막을 쓰지 않음.",
                   (("wave", "물결 2장 → 3장"), ("waveb", "물결 거꾸로"), ("sweep", "수은 막 개요 → 원고")))


def v5_save():
    blocks = [("리안", "자물쇠는 처음부터 잠겨 있었군요. 그렇다면 은은 실버리움처럼 틈으로 스며 나간 겁니다."),
              ("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), ("", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.")]
    bl = "".join(f'<div class="va-m-blk"><b>{w}</b>{t}</div>' for w, t in blocks)
    tb = ('<div class="v4-top"><span class="ld">' + ic("back", 18, 1.5) + '</span><span class="tt"><small>원고 · 2장</small><b>사라진 은 식기</b></span>'
          '<span class="va-m-sv">저장됨<i data-a="line"></i></span><span class="ib">' + ic("more", 18, 1.5) + '</span></div>')
    mo = '<div class="lqm6 va-m-mo" data-mo="save" data-grp="va-m"><i data-a="line" class="va-m-svl"></i><canvas class="lqo" aria-hidden="true"></canvas></div>'
    body = tb + f'<div class="va-m-sc" style="padding-top:12px">{bl}</div>' + mo
    return vfx_fig("sv", body, "V5 · 저장 물결 — 원고 위 막대 「저장됨」",
                   "앱 그대로(Editor.kt): 저장이 끝난 순간 은 방울이 떨어져(강조 가속, 0–380) 「저장됨」 밑선 62% 자리에 닿아 퍼짐(강조 감속), 900ms. "
                   "큰 연출을 끄거나 동작 줄이기면 「저장됨」 글자만. 밑선은 은빛 2dp — 바탕만 남흑.", (("play", "저장 900"),))


def v6_seal():
    lock = ('<div class="va-m-ov">' + top("기밀 서고", small="CIVILIGHT", lead="menu") + '<div class="va-m-lk">'
            '<div class="va-m-seal"><canvas class="va-m-sealcv" aria-hidden="true"></canvas><i class="fb"></i></div>'
            + bandx("기밀 서고가 잠겨 있어요", sm=True) + '<p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            + pill("열기", "pr", icon="unlock", attrs='data-vfx-act="sl:open"') + '</div></div>')
    inside = ('<div class="va-m-ov">' + top("기밀 서고", small="CIVILIGHT", lead="menu") + '<div class="va-m-sc">'
              '<div class="va-m-cap">잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요. 이 화면과 기밀 프로젝트는 화면 캡처 · 최근 앱 미리보기에 나오지 않아요.</div>'
              + row("왕비의 비밀 일기", "12월 9일", icon="lock") + row("감찰원 내부 감사", "11월 22일", icon="lock") + '</div></div>')
    body = f'<div class="lqt tr-sun" data-tr="sun"><div class="trL trA">{lock}</div><div class="trL trB">{inside}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return vfx_fig("sl", body, "V6 · 밀랍 봉인 + 검은 태양 — 기밀 서고",
                   "앱 순서 그대로(LibraryLists.kt): 인증 → 봉인에 금이 가고 조각이 밀려남 1100 → 검은 태양 문(은 고리 + 바늘 72개)이 열림 900 → 안. "
                   "잠글 때: 문이 닫힘 650 → 봉인이 붓고 눌려 굳음 1500. 밀랍 진홍은 사용자 결정 색 그대로, 종이 자리(봉인 둘레)만 남흑. 인증 창은 생략.",
                   (("open", "풀기 1100 + 900"), ("close", "잠그기 650 + 1500")))


def v7_ribbon():
    doc = (top("은 식기 도난", small="위키 · 사건", lead="back", right=("va_m_staro", "more")) + '<div class="va-m-sc">' + bandx("은 식기 도난")
           + '<div class="va-m-cap" style="padding-top:4px">연회 다음 날 아침, 은 식기 넷이 사라졌다.</div>'
           + '<div class="va-m-paper">연회가 끝난 다음 날 아침, 식기장에서 선왕의 은 식기 넷이 사라졌다. 자물쇠는 잠겨 있었고 열쇠는 집사의 허리춤에 있었다. '
             '회랑 끝 창틀에 은빛 얼룩이 남았다.</div></div>')
    band = ('<div class="va-m-band" aria-hidden="true"><div class="st6" data-st6="rib" data-bud="80000"><canvas aria-hidden="true"></canvas></div>'
            '<div class="lqm6" data-mo="solve" data-grp="va-m"><i data-a="na" style="left:14%"></i><i data-a="nb" style="left:80%"></i><canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    t = toast("「은 식기 도난」을 종결했어요", "되돌리기", cls="va-m-rbt", style="display:none")
    return vfx_fig("rb", doc + band + t, "V7 · 금 리본 + 사건 해결 — 사건 문서 종결",
                   "앱 그대로(Solved.kt): 사건 분류 문서를 ⋮ › 종결하면 문서 위 가운데 220dp 띠에 금 액체 리본이 감기고(1800, 강조 감속) 띠 가운데 은 줄기 둘이 자라 맞붙음(900) → "
                   "1.8초 뒤 350ms 사라짐 · 누르면 바로 닫힘. 알림은 괘선 알림(짧게). 금 리본 = 사용자 결정 색 그대로, 띠 바탕만 남흑.", (("play", "종결"),))


def v8_link():
    a = '<div class="va-m-nd" style="left:16px;top:190px" data-a="na"><small>인물</small><b>에드먼드 그레이</b>연회장 집사</div>'
    b = '<div class="va-m-nd" style="left:160px;top:310px" data-a="nb"><small>장소</small><b>식기장</b>은 식기 보관장</div>'
    mo = ('<div class="lqm6 va-m-mo" data-mo="link" data-grp="va-m"><i data-a="na" style="left:22px;top:190px;width:126px;height:60px"></i>'
          '<i data-a="nb" style="left:172px;top:300px;width:126px;height:60px"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    ln = '<i class="va-m-ln" aria-hidden="true"></i>'
    body = top("추리 보드", small="은빛 궁전의 밤", lead="back", right=("more",)) + a + b + ln + mo
    return vfx_fig("lk", body, "V8 · 연결 은 줄 — 추리 보드",
                   "앱 그대로(NodesScreen.kt): 두 카드를 이으면 앞 카드에서 은 줄이 뻗어 뒤 카드에 닿고(강조 감속 0–495) 방울 하나가 줄을 따라 건너감(450–900). "
                   "630ms부터 보드의 연결선이 그 자리에 보임. 카드 모양은 추리 보드 모듈 몫 — 여기선 자리만.", (("play", "잇기 900"),))


PERF = [
    ("모래시계 무대 · 현상 액자", "사무소(홈) — 늘 그림", "늘 돎 · 평소 무대 주사율 30/60/120(처음 60)", "3D 레이마칭, 전체 화면. 잰 값: 커버 화면 0.67px/dp에서 62fps(60 상한), 2.0px/dp에서 19fps → 자동 해상도 사다리. 펼친 화면 · 120 미측정"),
    ("녹는 전환(열기)", "사무소 「열기」 · 돌아오기", "1800 / 1500 · 전환 주사율 60/120(처음 120)", "같은 3D 무대 셰이더 + 녹기 거리장 — 무대와 같은 등급. 품질 낮음 = 물결 세 박자 960/700. 미측정"),
    ("장 넘기기 물결 · 수은 막 · 검은 태양", "장 → 장 · 패널 이동 · 기밀 서고 문", "960/700 · 760/570 · 900/650", "2D 거리장(레이마칭 없음), 전체 화면 1회성. 폴드8 미측정"),
    ("저장 물결 · 연결 은 줄 · 사건 해결", "원고 저장 · 보드 잇기 · 사건 종결", "900 · 900 · 900", "작은 면적 2D, 순간에만. 미측정(낮은 비용 등급 추정)"),
    ("밀랍 봉인", "기밀 서고 잠금 · 풀기", "1500 · 1100", "126dp 원 안 셰이더, 끝나면 정지 그림. 미측정"),
    ("금 리본", "사건 종결 띠(220dp)", "1800 감기 + 머묾 → 350 사라짐", "3D 띠 조각 46개 · 무대 주사율 상한. 띠 높이만 그림. 미측정"),
    ("시작 장면(새 효과)", "앱 열 때(콜드 · 웜)", "1600 + 350", "선 그림(Canvas 경로 자르기) — 셰이더 없음. 지금 액체 은 스플래시보다 가벼움(추정)"),
]


def perf_table():
    h = "<tr><th>효과</th><th>켜지는 곳(앱 그대로)</th><th>길이 ms</th><th>성능 메모 — 폴드8 120Hz</th></tr>"
    return '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in PERF) + "</table>"


# ═════════════════════════ JS ═════════════════════════
JS = r"""<script>(()=>{
if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;d.style.display='none';d.innerHTML='<canvas aria-hidden="true"></canvas>';document.currentScript.after(d);}
const NAV='__NAV__', MARKL=__MARKL__;
const cl=x=>Math.max(0,Math.min(1,x));
const rmOn=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
// ── 1 · 2절: CSS 시간표 데모 — 다시 · 동작 줄이기 · 시간 끌기 ──
const anims=f=>f.querySelector('.ph').getAnimations({subtree:true});
const play=f=>{const ph=f.querySelector('.ph');ph.classList.remove('va-m-go');void ph.offsetWidth;ph.classList.add('va-m-go');
  const ms=+f.dataset.ms,t0=performance.now(),o=f.querySelector('.va-m-ctl output'),r=f.querySelector('[data-vam-scrub]');
  cancelAnimationFrame(f.__raf);const tick=now=>{const t=Math.min(ms,now-t0);if(o)o.textContent=Math.round(t)+'ms';if(r)r.value=t;if(t<ms)f.__raf=requestAnimationFrame(tick);};f.__raf=requestAnimationFrame(tick);};
const scrub=(f,t)=>{const ph=f.querySelector('.ph');cancelAnimationFrame(f.__raf);if(!ph.classList.contains('va-m-go')){ph.classList.add('va-m-go');}
  anims(f).forEach(a=>{a.pause();a.currentTime=t;});const o=f.querySelector('.va-m-ctl output');if(o)o.textContent=Math.round(t)+'ms';};
document.querySelectorAll('figure[data-vam]').forEach(f=>{
  const ph=f.querySelector('.ph');ph.classList.add('va-m-'+f.dataset.vam);
  f.querySelector('[data-vam-go]')?.addEventListener('click',()=>play(f));
  f.querySelector('[data-vam-rm]')?.addEventListener('click',e=>{const on=e.currentTarget.getAttribute('aria-pressed')!=='true';e.currentTarget.setAttribute('aria-pressed',on);ph.classList.toggle('va-m-rmv',on);play(f);});
  f.querySelector('[data-vam-scrub]')?.addEventListener('input',e=>scrub(f,+e.target.value));
});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){play(e.target);io.unobserve(e.target);}}),{threshold:.45});
document.querySelectorAll('figure[data-vam]').forEach(f=>io.observe(f));

// ── 3절: 지금 앱 효과(LQ2 · GLX) — 내 보기에만 진행값을 넘긴다 ──
const init=()=>{
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const mine=v=>v.el.closest&&v.el.closest('.va-m-fx');
  const viewOf=el=>{const l=L();return l&&el?l.views.find(v=>v.el===el):null;};
  const kick=()=>{const l=L();if(l)l.freeze('.va-m-nil',null);};
  // 환경 바탕을 남흑으로(밝은 무대용 data-bgc는 빛을 낮추므로 쓰지 않고 build 결과에 넣는다)
  const tint=()=>{const l=L();if(!l)return false;l.views.forEach(v=>{if(v.__vam||!mine(v))return;const b=v.build;v.build=(now,rc,vv)=>{const r=b(now,rc,vv)||{};if(!r.bgc)r.bgc=NAV;if(r.U&&r.U.uBg)r.U.uBg=GLX.lin(NAV);return r;};v.__vam=1;v.dirty=true;});kick();return true;};
  let tries=0;const tryTint=()=>{if(!tint()&&tries++<120)requestAnimationFrame(tryTint);};tryTint();
  const at=(cv,t)=>{const v=viewOf(cv);if(!v)return false;v.freeze=t;v.an={};v.dirty=true;kick();return true;};
  const lab=(k,s)=>{const o=document.querySelector(`[data-vfx-lab="${k}"]`);if(o)o.textContent=s;};
  const run=(ms,fn,done)=>new Promise(res=>{if(rmOn()){fn(1);done&&done();res();return;}const t0=performance.now();const tick=now=>{const p=cl((now-t0)/ms);fn(p);if(p<1)requestAnimationFrame(tick);else{done&&done();res();}};requestAnimationFrame(tick);});
  const fx=k=>document.querySelector(`.va-m-fx[data-vfx="${k}"]`);
  // 누르기(무대 · 액자)
  document.querySelectorAll('.va-m-fx [data-vfx-nudge]').forEach(h=>h.addEventListener('click',()=>{const st=h.parentElement.querySelector('.lqst.hm6');if(!st||rmOn())return;st.dataset.nudge=performance.now();st.querySelectorAll('canvas').forEach(c=>{const v=viewOf(c);if(v)v.dirty=true;});kick();}));
  // 밀랍 봉인(GLX 'seal' 직접)
  const sealCv=document.querySelector('.va-m-sealcv');
  const drawSeal=(t,b)=>{if(!sealCv||typeof GLX==='undefined'||!GLX||GLX.lost)return false;const r=sealCv.getBoundingClientRect();if(r.width<2)return false;
    const d=Math.min(devicePixelRatio||1,1.5),w=Math.max(2,Math.round(sealCv.offsetWidth*d)),h=Math.max(2,Math.round(sealCv.offsetHeight*d));
    const src=GLX.draw('seal',w,h,{uT:t,uB:b,uAlb:GLX.lin('#8b1e2b'),uSpec:GLX.lin(MARKL),uMet:.06,uPaper:GLX.lin(NAV),uEmb:1,uZoom:1.42,uQs:4});if(!src)return false;
    if(sealCv.width!==w||sealCv.height!==h){sealCv.width=w;sealCv.height=h;}const g=sealCv.getContext('2d');g.clearRect(0,0,w,h);g.drawImage(src,0,src.height-h,w,h,0,0,w,h);sealCv.classList.add('on');return true;};
  if(sealCv){let n=0;const io2=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const go=()=>{if(!drawSeal(1,0)&&n++<120)requestAnimationFrame(go);};go();io2.disconnect();}}),{rootMargin:'200px'});io2.observe(sealCv);}
  const tr=(k,sel)=>fx(k)?.querySelector(sel+' canvas.lqo');
  const ACT={
    'mt:fwd':async()=>{const cv=tr('mt','.lqt');lab('mt','열기 1800ms');await run(1800,p=>at(cv,p));},
    'mt:back':async()=>{const cv=tr('mt','.lqt');lab('mt','돌아오기 1500ms');await run(1500,p=>at(cv,1-p));},
    'tr:wave':async()=>{const f=fx('tr');f.querySelector('[data-tr=sweep]').classList.add('va-m-off');f.querySelector('[data-tr=wave]').classList.remove('va-m-off');lab('tr','물결 960ms');await run(960,p=>at(tr('tr','[data-tr=wave]'),p));},
    'tr:waveb':async()=>{const f=fx('tr');f.querySelector('[data-tr=sweep]').classList.add('va-m-off');f.querySelector('[data-tr=wave]').classList.remove('va-m-off');lab('tr','물결 거꾸로 700ms');await run(700,p=>at(tr('tr','[data-tr=wave]'),1-p));},
    'tr:sweep':async()=>{const f=fx('tr');f.querySelector('[data-tr=wave]').classList.add('va-m-off');const s=f.querySelector('[data-tr=sweep]');s.classList.remove('va-m-off');at(tr('tr','[data-tr=sweep]'),0);lab('tr','수은 막 760ms');await run(760,p=>at(tr('tr','[data-tr=sweep]'),p));},
    'sv:play':async()=>{const cv=fx('sv').querySelector('.lqm6 canvas.lqo');lab('sv','저장 900ms');await run(900,p=>at(cv,p));},
    'sl:open':async()=>{const cv=tr('sl','.lqt');at(cv,0);lab('sl','봉인 풀기 1100ms');await run(1100,p=>drawSeal(1,p));lab('sl','검은 태양 900ms');await run(900,p=>at(cv,p));lab('sl','끝');},
    'sl:close':async()=>{const cv=tr('sl','.lqt');lab('sl','문 닫힘 650ms');await run(650,p=>at(cv,1-p));lab('sl','봉인 1500ms');await run(1500,p=>drawSeal(p,0));lab('sl','끝');},
    'rb:play':async()=>{const f=fx('rb'),band=f.querySelector('.va-m-band'),st=band.querySelector('.st6 canvas'),mo=band.querySelector('.lqm6 canvas.lqo'),t=f.querySelector('.va-m-rbt');
      if(rmOn()){t.style.display='flex';setTimeout(()=>t.style.display='none',2000);return;}
      band.style.transition='none';band.style.opacity='1';const v=viewOf(st);if(v){v.an.m={t0:performance.now(),dur:1800};v.dirty=true;}kick();
      t.style.display='flex';lab('rb','리본 1800 · 해결 900');run(900,p=>at(mo,p));await new Promise(r=>setTimeout(r,1800));
      band.style.transition='opacity 350ms cubic-bezier(.3,0,.8,.15)';band.style.opacity='0';setTimeout(()=>{t.style.display='none';},1200);lab('rb','350ms 사라짐');},
    'lk:play':async()=>{const f=fx('lk'),cv=f.querySelector('.lqm6 canvas.lqo'),ln=f.querySelector('.va-m-ln');ln.classList.remove('on');lab('lk','잇기 900ms');await run(900,p=>{at(cv,p);if(p>=.7)ln.classList.add('on');});},
  };
  // 연결선(보드의 실제 선 — 630ms부터) 자리
  (()=>{const f=fx('lk');if(!f)return;const a=f.querySelector('.va-m-nd[data-a=na]'),b=f.querySelector('.va-m-nd[data-a=nb]'),ln=f.querySelector('.va-m-ln');
    const x1=a.offsetLeft+a.offsetWidth,y1=a.offsetTop+a.offsetHeight/2,x2=b.offsetLeft,y2=b.offsetTop+b.offsetHeight/2;
    ln.style.left=x1+'px';ln.style.top=y1+'px';ln.style.width=Math.hypot(x2-x1,y2-y1)+'px';ln.style.transform=`rotate(${Math.atan2(y2-y1,x2-x1)}rad)`;
    const m=f.querySelector('.lqm6');m.querySelector('[data-a=na]').setAttribute('style',`left:${a.offsetLeft}px;top:${a.offsetTop}px;width:${a.offsetWidth}px;height:${a.offsetHeight}px`);
    m.querySelector('[data-a=nb]').setAttribute('style',`left:${b.offsetLeft}px;top:${b.offsetTop}px;width:${b.offsetWidth}px;height:${b.offsetHeight}px`);ln.classList.add('on');})();
  // 저장 밑선 자리 = 「저장됨」 글자 밑
  (()=>{const f=fx('sv');if(!f)return;const s=f.querySelector('.va-m-sv'),i=f.querySelector('.va-m-svl'),r0=f.getBoundingClientRect(),r=s.getBoundingClientRect();
    i.style.cssText=`left:${r.left-r0.left}px;top:${r.bottom-r0.top-1}px;width:${r.width}px;height:2px`;})();
  ACT['hg:nudge']=()=>fx('hg').querySelector('[data-vfx-nudge]').click();ACT['fr:nudge']=()=>fx('fr').querySelector('[data-vfx-nudge]').click();
  document.addEventListener('click',e=>{const b=e.target.closest('[data-vfx-act]');if(!b)return;const k=b.dataset.vfxAct;if(ACT[k]){e.preventDefault();ACT[k]();}});
  // 처음 그림: 전환은 0(앞 화면), 저장 · 연결은 끝 그림
  setTimeout(()=>{['mt','sl'].forEach(k=>{const cv=tr(k,'.lqt');if(cv)at(cv,0);});const w=tr('tr','[data-tr=wave]'),s=tr('tr','[data-tr=sweep]');if(w)at(w,0);if(s)at(s,0);
    const sv=fx('sv')?.querySelector('.lqm6 canvas.lqo');if(sv)at(sv,1);const lk=fx('lk')?.querySelector('.lqm6 canvas.lqo');if(lk)at(lk,1);},60);
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();</script>"""


def script():
    import json
    return JS.replace("__NAV__", NAV).replace("__MARKL__", json.dumps(MARKL))


# ═════════════════════════ 구역 ═════════════════════════
SECTIONS = [
    {"id": "va-splash", "nav": "스플래시", "title": "스플래시 — 앱을 열 때, 게임 타이틀 화면 문법으로",
     "lede": "남흑 바탕 위 가운데 검은 원 + 가는 금 테에서 은빛 가는 선 다발이 아래로 흘러 하나로 모이고, 그 자리가 곧 사무소 무대의 모래시계 목이 된다. "
             "길이(1600 + 350ms) · 강제 재생 · 누르면 건너뛰기 · 동작 줄이기면 장면 없음은 지금 앱 그대로다. 게임 근거: 타이틀 화면(sp-gap-fill-browser 1.13 — 일식 같은 검은 원 + 금빛 테, 은백색 물줄기가 한 점으로 모임, 넓은 자간 세리프).",
     "items": [splash_live(), splash_light(), splash_rm(), splash_film()],
     "notes": SPLASH_NOTES},
    {"id": "va-motion", "nav": "모션", "title": "모션 — 토큰과 움직이는 데모 열 개",
     "lede": "변형 A의 움직임 성격은 「그어지며 나타남」 하나다. 붓질 띠는 왼쪽에서 오른쪽으로 한 번, 괘선은 가운데 마름모에서 양쪽으로, 금 테는 위 가운데에서 양쪽으로 돌아 아래에서 만난다. "
             "길이 · 곡선은 앱 사다리(150 / 300 / 450 / 900, 표준 · 강조 감속 · 강조 가속)만 쓰고, 화면 이동 · 스크림은 앱 값 그대로다. 각 데모 아래 「다시」 · 「동작 줄이기」(즉시로 바뀜) · 시간 끌기. 동그라미 = 손가락 자리 표시(시안 표시).",
     "pre": '<h3 style="margin-top:4px">모션 토큰 — Compose로 옮길 값</h3>' + token_table(),
     "items": [d1_sheet(), d2_dialog(), d3_toast(), d3_light(), d4_push(), d5_select(), d6_remove(), d7_chips(), d8_fab(), d9_drag(), d10_band()],
     "notes": '<p class="note v4-ref"><b>앱 흐름에서 바꾸지 않은 것</b> · 보관 · 빼기는 ⋮ 메뉴 → 알림 「되돌리기」(앱에 밀어서 지우기 없음), 끌어 옮기기는 사무소 정리의 손잡이 길게 누르기, '
              '위험 단추 자리 · 글, 칩을 다시 누르면 전체, 단추 글 「새 <분류> 문서」. 길이를 바꾼 곳은 시트 · 확인 창(앱은 M3 기본)뿐이고, 화면 이동 · 스크림은 앱 값 그대로다.</p>'
              '<p class="note v4-ref"><b>동작 줄이기</b> · 데모의 「동작 줄이기」는 모든 움직임을 그 시각에 즉시 바뀌게 한다(자리 · 투명도). 앱에서는 <code>Cv.reducedMotion</code>이면 <code>snap()</code> · '
              '<code>fadeIn(tween(0))</code>(지금 앱 규칙) — 띠 · 괘선 · 금 테는 다 그린 모습으로 바로.</p>'},
    {"id": "va-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과를 남흑으로 다시 돌려 보기",
     "lede": "지금 앱 효과의 WebGL 원본(앱 AGSL이 옮겨 온 것)을 그대로 띄우고, 환경 바탕만 남흑 #1B1C2A로 바꿔 렌더링했다. 사용자가 정한 색(밀랍 진홍 · 금 리본 · 프로젝트 빛 색)은 손대지 않았다. "
             "켜지는 자리 · 길이 · 순서는 앱 코드 그대로이고, 새로 만든 효과는 없다. 무대 · 액자는 누르면 반응하고, 나머지는 아래 단추로 재생한다.",
     "items": [v1_hourglass(), v2_frame(), v3_melt(), v4_trans(), v5_save(), v6_seal(), v7_ribbon(), v8_link()],
     "notes": '<h3 style="margin-top:20px">켜지는 곳 · 길이 · 성능(폴드8 120Hz 기준)</h3>' + perf_table()
              + '<p class="note v4-ref"><b>잰 값과 짐작</b> · 폴드8에서 잰 값은 커버 화면 홈 무대(3D, 60fps 상한) 하나뿐이다(research/adaptive-refresh-and-shader-cost.md · sp-motion-vfx.md). '
                '나머지는 「미측정」 — 이 페이지의 브라우저 ms는 기기 값이 아니다. 120Hz에서 프레임 예산은 8.3ms라, 늘 도는 무대는 60 상한 + 자동 해상도 사다리, 전환 · 순간은 짧게 한 번이 원칙(앱 지금 규칙).</p>'
                '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · 앱 무대 바탕은 어느 테마에서나 먹(StageInk)이다. 변형 A는 남흑으로 칠했다 — 정해 주실 것 「바탕 남흑을 앱 기본 어두운 테마로 할지」와 함께 정할 일. '
                '효과의 은 · 유리 · 반사는 바탕을 비추므로 남흑에서는 살짝 푸르게 읽힌다(광택을 더한 것은 아님).</p>'
              + script()},
]
