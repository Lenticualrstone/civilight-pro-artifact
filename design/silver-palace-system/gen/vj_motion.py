"""4판 변형 J 「또렷한 판」 — 움직임 모듈(접두사 vj-m-): 스플래시 · 모션 · 효과(VFX · 렌더링).

J는 새 움직임을 만들지 않는다. 길이 · 곡선 · 효과는 모두 앱 그대로이고, 이 모듈이 하는 일은 셋이다.
1) 앱 움직임을 J 화면(글 115% · 48dp · 대비 7 : 1) 위에서 「보통」과 「동작 줄이기」를 나란히 보여 준다.
2) 효과마다 깜빡임(초당 3회 넘는 밝기 왕복) · 큰 면 움직임 · 끝 그림 · 다음 동작까지 기다림 · 폴드8을 적는다.
3) 앱이 길이를 정하지 않은 곳(M3 기본 시트 · 메뉴 · 확인 창 · 알림)은 「근사」로 표시한다.

앱 코드에서 확인한 것(읽기 전용, 앱 저장소 · 파일:줄):
- CvMotion: core/designsystem Components.kt 78–88(표준 · 강조 감속 · 강조 가속 · 150 · 300 · 450 · 순간 900, 「Cv.reducedMotion이면 0」)
- 동작 줄이기 판단: core/effects Motion.kt 8–18(애니메이터 길이 배율 0), core/ui Fx.kt 32–38 · 86–87(live = 큰 연출 && !동작 줄이기)
- 스플래시: app Root.kt 256–266(silver = 탐정 테마 && fx.live, 아니면 InkDropSplash) · 448–466(SilverSplash: 1600 → onFade → 투명도 350 선형 → onFinished),
  liquid/Moments.kt 54–66(SPLASH 1600 · SPLASH_CROSSFADE 350 · 끝 문턱 .92) · 115–122(글자 크기 = 화면 폭 · 높이 기준, sp 아님),
  core/brand AppIcons.kt 56–61(동작 줄이기면 장면 없이 바로 onFinished), res values(-night)/themes.xml(시스템 스플래시 #F9F9F9 / #111111, 아이콘 투명)
- 화면 이동: app Root.kt 403–418(앞으로 1/8 밀림 + 나타남 300 강조 감속 · 나감 150 / 뒤로 나타남 300 · 밀려 나감 200 강조 가속, 동작 줄이기 = tween(0))
- 액체 전환 고르기: app LiquidNav.kt 41–79 · 99 · 107(장 → 장 물결 · 같은 높이 패널 이동 수은 막, fx.live 아니면 기본 전환)
- 전환 길이: liquid/Transitions.kt 36–47(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570) · 91(동작 줄이기 150 — 부르는 쪽이 fx.live일 때만 불러 실제로는 닿지 않음)
- 사무소: feature/home Home.kt 386–391(동작 줄이기 · 큰 연출 끔 = 멈춘 그림) · 199–205(스냅샷 없으면 바로 개요) · 400–404(누르기 = 액자 눌림 / 모래시계 기울기),
  melt/HomeMelt.kt 110–112(보기 바꿈, 동작 줄이기면 바로) · 166 · 186–203(열기 1800 · 돌아오기 1500 · 녹는 중 누르면 .39까지 3배), card/DevelopFrameStage.kt 60 · 186–190(320ms 3.5%, rm이면 눌림 · 흔들림 없음)
- 기밀 서고: feature/home LibraryLists.kt 225–242(봉인 풀기 1100 → 검은 태양, 잠그기 문 650 → 봉인 1500, fx.live 아니면 문 없이 바로) · 269–275(봉인 종이 = 화면 바탕),
  seal/WaxSeal.kt 56–75 · 101–106(동작 줄이기 = 끝 그림으로 바로)
- 사건 해결: feature/wiki PageDetailScreen.kt 300–308(사건 문서 보관 && fx.live일 때만, 알림 Short) · Solved.kt 32–67(띠 220dp · 1800 머묾 · 350 강조 가속 사라짐 · 누르면 175로 닫힘),
  ribbon/GoldRibbonStage.kt 33–37(감기 1800 강조 감속)
- 저장: feature/scenario Editor.kt 588–597(저장 끝마다 900 물결, fx.live && 재생 중 아님일 때만)
- 연결: feature/mindmap NodesScreen.kt 192–201 · 301–308(fx.live일 때만 은 줄, 아니면 선 이름 창 바로) · 494–505
- 새 단서: feature/home Notes.kt 174–186(fx.live일 때만) · 283–286, Moments.kt 195–207(700)
- 덮개: core/effects backdrop/Backdrop.kt 57–64(앱 껍데기 덮개 200 / 150 · 검정 .32 · 흐림 16dp, 동작 줄이기면 바로), core/ui Overlays.kt 172–199(시트 = M3, 「어둡게만」이면 M3 덮개 그대로) · 201–216(메뉴 = M3)
- 보관 알림: feature/home Library.kt 189–195(「…」을 보관했어요 + 되돌리기, Long), Common.kt 56–66(알림 = surfaceContainer · 동작 글 = 보라)
- 폴드8 실측: core/effects stage/StageLadder.kt 18–28(커버 화면 홈 무대 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19) — 그 밖은 잰 적 없음

J 값(앱 lilac-raven 값에서 J만 올린 것 — 다른 J 모듈과 다를 수 있음):
- J 색은 부품 모듈(vj_parts) 값: 2단 글 밝게 #4d4d4d(바탕 위 8.0 : 1), 3단 글 밝게 #62656d(칸 면 #f0f0f0 위 5.1 : 1), 누르는 칸 테 어둡게 #8c8c8c(4.7–5.6 : 1) · 밝게 #7a7a7a(3.8–4.2 : 1), 포커스 고리 = 1단 글색.
- 어둡게 2단 #b4b4b4 · 3단 #ADB0B7은 앱 값 그대로(칸 면 위 7.7 · 7.3 : 1).
- 글 = 앱 sp × 1.15(×0.79 틀). 「글꼴 130%」 단추 = 시스템 글꼴 배율 1.3을 J 글에 더 곱함(앱 크기의 약 1.5배).

효과 보기는 dm.py 묶음(탐정 모션 시안 WebGL = 앱 core/effects AGSL의 원본)을 불러 이 모듈 보기에만 진행값을 넘긴다.
보기마다 freeze 값을 이 모듈만 바꿀 수 있게 묶어 같은 페이지 다른 모듈의 data-lq2 단추가 건드리지 못하게 한다.
"""
import json

from base import ic, phone, IC
from v4_kit import top, pill, toast, art
import dm

PREFIX = "vj-m-"
USES_DM = True

with dm.ctx() as _m:
    _HM = _m["home"]
    FB = _HM.FB
    HUE0 = _HM._hue_of("#8FB2F2")
    MARKL = dict(_m["gl"].TOK)["markL"]

INK = "--bg:#111111;--prim:#111111;--shc:#111111"   # 앱 LiqOverlay: uInk · uShc = 먹
LITE = "--bg:#F9F9F9;--prim:#111111;--shc:#111111"

IC.setdefault("vj_m_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("vj_m_starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')
IC.setdefault("vj_m_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("vj_m_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("vj_m_export", '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>')
IC.setdefault("vj_m_del", '<path d="M5 7h14M10 7V4.5h4V7M7 7l1 13h8l1-13"/>')
IC.setdefault("vj_m_fopen", '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>')
IC.setdefault("vj_m_hub", '<circle cx="12" cy="12" r="2.4"/><circle cx="5" cy="6" r="1.8"/><circle cx="19" cy="6" r="1.8"/><circle cx="12" cy="20" r="1.8"/><path d="M6.4 7.2l3.8 3.2M17.6 7.2l-3.8 3.2M12 14.4v3.8"/>')
IC.setdefault("vj_m_memo", '<path d="M5 4h14v10l-6 6H5z"/><path d="M13 20v-6h6M8 9h8M8 12.5h5"/>')
IC.setdefault("vj_m_sync", '<path d="M4 12a8 8 0 0 1 14-5.3L20 9M20 4v5h-5M20 12a8 8 0 0 1-14 5.3L4 15M4 20v-5h5"/>')
IC.setdefault("vj_m_cloud", '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.2 9.6 4.2 4.2 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>')
IC.setdefault("vj_m_warn", '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5M12 17.2v.3"/>')

# ═════════════════════════ CSS ═════════════════════════
CSS = r"""
/* ═════ 변형 J · 움직임(vj-m-) ═════ */
.pf.v4.vj-m .ph.lt{background:#f9f9f9!important}
.pf.vj-m .v4-v.vj-m-v{position:absolute;inset:0;--k:1;
  --v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#ADB0B7;--v4-pn:#191919;--v4-solid:#111111;--v4-in:#222222;--v4-row:#191919;
  --v4-ln:#3a3a3a;--v4-ln2:#8c8c8c;--vj-ac:#C4B8F4;--vj-acc:#251F3D;--vj-gold:#C2AE98;--vj-link:#8FB2F2;--vj-sc:#222222;--vj-ring:#eeeeee;--v4-danger:#F2B8B5;
  font-size:calc(12.7px*var(--k))}
.pf.vj-m .ph.lt .v4-v.vj-m-v{--v4-t1:#202020;--v4-t2:#4d4d4d;--v4-t3:#62656d;--v4-pn:#fcfcfc;--v4-solid:#f9f9f9;--v4-in:#f0f0f0;--v4-row:#fcfcfc;
  --v4-ln:#d9d9d9;--v4-ln2:#7a7a7a;--vj-ac:#4B3AA6;--vj-acc:#F1EEFB;--vj-gold:#76685A;--vj-link:#3A4A8C;--vj-sc:#f0f0f0;--vj-ring:#202020;--v4-danger:#B3261E}
.vj-m-duo.fs .v4-v.vj-m-v{--k:1.3}
.vj-m .scr{overflow:hidden}
.pf.vj-m .scr>.sbar{position:relative;z-index:14}
/* J 크기: 앱 sp × 1.15(× 0.79 틀) × 글꼴 배율 */
.vj-m-v .v4-top .tt small{font-size:calc(10.4px*var(--k))}
.vj-m-v .v4-top .tt b{font-size:calc(17.3px*var(--k))}
.vj-m-v .v4-top .ib,.vj-m-v .v4-top .ld{color:var(--v4-t1)}
.vj-m-v .v4-pill>span{font-size:calc(12.7px*var(--k));padding:0 22px}
.vj-m-v .v4-pill:not(.pr){--b:var(--v4-ln2)}
.vj-m-v .v4-toast b{font-size:calc(12.7px*var(--k))}
.vj-m-v .v4-toast .v4-pill>span{color:var(--vj-ac)}
.vj-m-v .v4-pn{border-color:var(--v4-ln2)}
.vj-m-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:6px 14px 0}
.vj-m-num{font:200 calc(30px*var(--k))/1 var(--fd);color:var(--v4-t1);font-variant-numeric:lining-nums}
.vj-m-h2{line-height:1.25}
.vj-m-h2 small{display:block;font:400 calc(10.4px*var(--k))/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vj-m-h2 b{display:block;font:400 calc(19.5px*var(--k))/1.3 var(--fsr);color:var(--v4-t1)}
/* 손가락 자리(시안 표시) */
.vj-m-tap{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;border:1.5px solid rgba(238,238,238,.75);background:rgba(238,238,238,.14);z-index:30;opacity:0;pointer-events:none}
.ph.lt .vj-m-tap{border-color:rgba(32,32,32,.6);background:rgba(32,32,32,.1)}
/* 효과 층 */
.vj-m .lqm6{position:absolute;pointer-events:none}
.vj-m .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%;transition:none}
.vj-m .lqm6 [data-a]{position:absolute;display:block}
.vj-m .lqt{position:absolute;inset:0}
.vj-m .lqt.vj-m-off{visibility:hidden}

/* ── 나란히 두 대(보통 | 동작 줄이기) + 시안 도구 ── */
.vj-m-duo{margin:0;display:flex;flex-direction:column;gap:6px;width:626px;max-width:100%}
.vj-m-pair{display:flex;gap:26px;flex-wrap:wrap}
.vj-m-col{position:relative}
.vj-m-col>.pf figcaption{width:300px}
.vj-m-col>.pf figcaption b{display:flex;gap:6px;align-items:center}
.vj-m-col[data-col=r]>.pf figcaption b::before{content:"";width:7px;height:7px;border:1px solid currentColor;transform:rotate(45deg)}
.vj-m-duo>figcaption{font-size:13px;line-height:1.6;max-width:626px}
.vj-m-duo>figcaption b{display:block;font-size:14px;margin-bottom:2px}
.vj-m-ctl{display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-size:12px}
.vj-m-ctl button{font:inherit;font-size:12px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:3px 11px;cursor:pointer;min-height:26px}
.vj-m-ctl button.main{border-color:var(--ink)}
.vj-m-ctl button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.vj-m-ctl button:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
.vj-m-scr{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--ink2);max-width:626px}
.vj-m-scr input{flex:1;accent-color:var(--ink2)}
.vj-m-scr output{font:11px ui-monospace,Menlo,monospace;min-width:60px;text-align:right}
.vj-m-say{margin:0;min-height:1.4em;font-size:12px;color:var(--ink2)}
.vj-m-spec{margin:2px 0 0;display:grid;grid-template-columns:auto 1fr;gap:3px 10px;font-size:12px;line-height:1.55;color:var(--ink2);max-width:626px}
.vj-m-spec dt{font-weight:600;color:var(--ink);white-space:nowrap}
.vj-m-spec dd{margin:0}
.vj-m-spec dd.app{color:var(--ink)}
table.vj-m-tb{border-collapse:collapse;font-size:12px;max-width:626px;width:100%;margin-top:2px}
table.vj-m-tb td,table.vj-m-tb th{border-top:1px solid var(--ln);padding:3px 6px;text-align:left;vertical-align:top}
table.vj-m-tb th{font-weight:600;color:var(--ink2)}
table.vj-m-tb td.ms{font:11px ui-monospace,Menlo,monospace;white-space:nowrap}
.vj-m-ref{max-width:1100px;font-size:13px;line-height:1.7}
.vj-m-ref h3{margin:22px 0 6px}
.vj-m-ref ul{padding-left:18px}
.vj-m-ref td.ms{font:12px ui-monospace,Menlo,monospace;white-space:nowrap}

/* ── 사무소 ── */
.vj-m-home{position:absolute;inset:0;background:#111111}
.ph.lt .vj-m-home{background:#111111}
.vj-m-home .fr{position:absolute;left:50%;top:128px;width:136px;height:182px;margin-left:-68px;padding:8px;box-sizing:border-box;border:1px solid rgba(238,238,238,.26);background:rgba(238,238,238,.04)}
.vj-m-home .fr svg{display:block;width:100%;height:100%}
.vj-m-hui{position:absolute;inset:0;z-index:4;pointer-events:none;opacity:var(--uio,1);font-size:calc(12.7px*var(--k))}
.vj-m-hui .tp{position:absolute;left:6px;right:6px;top:28px;height:40px;display:flex;justify-content:space-between;color:#eeeeee}
.vj-m-hui .tp span{width:38px;height:38px;display:grid;place-items:center}
.vj-m-hui .bt{position:absolute;left:0;right:0;bottom:18px;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;padding:0 22px}
.vj-m-hui .bt b{font:400 calc(19.5px*var(--k))/1.3 var(--fsr);color:#eeeeee}
.vj-m-hui .bt p{margin:0;font-size:calc(12.7px*var(--k));line-height:1.5;color:#b4b4b4}
.vj-m-hui .bt>i{font-style:normal;font-size:calc(10.9px*var(--k));color:#ADB0B7}
.vj-m-hui .nv{display:flex;align-items:center;gap:8px;pointer-events:auto}
.vj-m-hui .nv>span{width:38px;height:38px;display:grid;place-items:center;color:#eeeeee}
.pf.vj-m .ph .vj-m-hui .v4-pill.pr{--b:#F4F1EA;--f:#F4F1EA;--t:#202020;--d:rgba(32,32,32,.42)}
.vj-m-hui .dt{display:flex;gap:8px;align-items:center}
.vj-m-hui .dt i{width:6px;height:6px;border-radius:50%;background:rgba(238,238,238,.38)}
.vj-m-hui .dt i.on{background:#eeeeee;box-shadow:0 0 0 2px #111111,0 0 0 3px #eeeeee}
.vj-m-hui .dt em{font-style:normal;font-size:calc(12px*var(--k));line-height:1;color:#ADB0B7;margin-left:2px}
.vj-m .lqst.hm6.vj-m-stg{position:absolute;inset:0;height:auto;width:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:#111111}
.vj-m .lqst.hm6.vj-m-stg .lqfb{position:absolute;inset:0;display:grid;place-items:center}
.vj-m .lqst.hm6.vj-m-stg .hmplus{display:none}

/* ── 스플래시 ── */
.vj-m-spl{position:absolute;inset:0;z-index:10;background:var(--bg)}
.vj-m-spl .lqm6{inset:0}
.vj-m-sfb{position:absolute;left:0;right:0;top:50%;margin-top:-24px;text-align:center;font:400 44px/48px var(--fd);letter-spacing:.02em;color:#b4b4b4;opacity:var(--sfb,0)}
.ph.lt .vj-m-sfb{color:#646464}
.vj-m-spl.vj-m-drawn .vj-m-sfb{display:none}
.vj-m-film{display:flex;gap:10px;padding:14px;background:#0c0c0c;border-radius:14px;width:max-content;max-width:100%;overflow-x:auto}
.vj-m-film .fm{display:flex;flex-direction:column;gap:5px;align-items:center}
.vj-m-film .bx{position:relative;width:100px;height:207px;overflow:hidden;border-radius:10px;background:#111;outline:1px solid rgba(238,238,238,.12)}
.vj-m-film .bx>.in{position:absolute;left:0;top:0;width:300px;height:620px;transform:scale(.3333);transform-origin:0 0}
.vj-m-film .fc{font:11px/1.35 ui-monospace,Menlo,monospace;color:#b4b4b4;text-align:center;max-width:104px}
.vj-m-film .fc b{display:block;font:400 11px/1.35 var(--fs);color:#eeeeee}
.vj-m-filmf{margin:0;max-width:100%}.vj-m-filmf figcaption{width:auto;max-width:900px;font-size:13px;line-height:1.6}
.vj-m-sys{position:absolute;inset:0;z-index:11;background:#111111;opacity:0}
.ph.lt .vj-m-sys{background:#f9f9f9}

/* ── 서재(움직임 자리만 — 화면 세부는 화면 모듈 몫) ── */
.vj-m-cnt{display:flex;gap:20px;align-items:flex-end;padding:2px 2px 10px;border-bottom:1px solid var(--v4-ln);margin-bottom:10px}
.vj-m-cnt>span{display:flex;align-items:baseline;gap:6px;font-size:calc(10.9px*var(--k));color:var(--v4-t2)}
.vj-m-hero{position:relative;display:flex;gap:10px;align-items:center;padding:8px;border:1px solid var(--v4-ln2);margin-bottom:6px;min-height:52px}
.vj-m-hero .cv{flex:none;width:46px;height:62px;line-height:0;overflow:hidden}
.vj-m-hero .tx{flex:1;min-width:0}
.vj-m-hero small{display:block;font:400 calc(10px*var(--k)) var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vj-m-hero b{display:block;font:400 calc(16px*var(--k))/1.3 var(--fsr);color:var(--v4-t1)}
.vj-m-hero i{display:flex;align-items:center;gap:5px;font-style:normal;font-size:calc(10.9px*var(--k));color:var(--v4-t2)}
.vj-m-hero i::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--vj-gold);flex:none}
.vj-m-sh{display:flex;justify-content:space-between;align-items:center;min-height:38px;padding:0 0 0 2px}
.vj-m-sh b{font:400 calc(15px*var(--k)) var(--fsr);color:var(--v4-t1)}
.vj-m-sh span{display:flex;align-items:center;min-height:38px;padding:0 6px;font-size:calc(12px*var(--k));color:var(--v4-t1)}
.vj-m-sh span em{font-style:normal;text-decoration:underline;text-underline-offset:3px;text-decoration-color:var(--v4-ln2)}
.vj-m-shelf{display:flex;gap:14px;padding:2px 2px}
.vj-m-bk{width:96px;flex:none;position:relative}
.vj-m-bk .cv{display:block;width:94px;height:124px;line-height:0;overflow:hidden;border:1px solid var(--v4-ln2)}
.vj-m-bk .cv svg{width:100%;height:100%}
.vj-m-bk .tl{display:block;margin-top:6px;font-size:calc(12.7px*var(--k));line-height:1.35;color:var(--v4-t1)}
.vj-m-bk .st{color:var(--vj-gold);display:inline-block;vertical-align:-1px;margin-right:2px}
.vj-m-bk .mt{display:flex;align-items:center;justify-content:space-between;gap:2px}
.vj-m-bk .mt i{font-style:normal;font-size:calc(10px*var(--k));color:var(--v4-t3)}
.vj-m-bk .mo{flex:none;width:38px;height:38px;margin-right:-8px;display:grid;place-items:center;color:var(--v4-t1)}
.vj-m-fab{position:absolute;right:14px;bottom:20px;z-index:3}
.vj-m-dim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:4;opacity:0;pointer-events:none}
.vj-m-sheet{visibility:hidden}
.vj-m-sheet .fl{margin:12px 0 0}
.vj-m-in{position:relative;display:flex;align-items:center;min-height:48px;border:1px solid var(--v4-ln2);padding:0 12px;font-size:calc(12.7px*var(--k));color:var(--v4-t1);background:var(--v4-pn);box-sizing:border-box}
.vj-m-in+.vj-m-in{margin-top:16px}
.vj-m-in .lb{position:absolute;left:8px;top:calc(-7px*var(--k));padding:0 4px;font-size:calc(10px*var(--k));line-height:1.3;color:var(--v4-t2);background:var(--v4-pn)}
.vj-m-in .ph0{color:var(--v4-t3)}
.vj-m-in .cur{display:inline-block;width:1.5px;height:1.1em;background:var(--vj-ac);margin-right:1px;opacity:0}
.vj-m-in.on{border:2px solid var(--vj-ac);padding:0 11px}.vj-m-in.on .lb{color:var(--vj-ac)}
.vj-m-menu{right:70px;width:196px;padding:4px 0;z-index:6;transform-origin:100% 0;visibility:hidden}
.vj-m-menu .mi{display:flex;align-items:center;gap:12px;min-height:38px;padding:0 12px;font-size:calc(12.7px*var(--k));color:var(--v4-t1)}
.vj-m-menu .mi span{color:var(--v4-t2);display:grid;place-items:center}
.vj-m-menu .mi.dg{color:var(--v4-danger)}.vj-m-menu .mi.dg span{color:var(--v4-danger)}
.vj-m .v4-toast.vj-m-t{visibility:hidden;bottom:24px}
.vj-m-dlg{top:150px;visibility:hidden}
.vj-m-dlg .v4-band{font-size:calc(17px*var(--k))}
.vj-m-dlg p.d{font-size:calc(12.7px*var(--k))!important;color:var(--v4-t2)!important}
.vj-m-dlg .dw{display:flex;gap:6px;align-items:flex-start;margin-top:8px;font-size:calc(12px*var(--k));color:var(--v4-danger)}
.vj-m-dlg .dw svg{flex:none;margin-top:2px}
.vj-m-dlg .v4-acts{margin-top:14px}
.vj-m-hid{position:absolute;inset:0;background:var(--v4-solid)}
/* 개요 · 목록 행 */
.vj-m-row{display:flex;align-items:center;gap:12px;min-height:60px;padding:6px 10px;border:1px solid var(--v4-ln2);background:var(--v4-row);box-sizing:border-box}
.vj-m-row+.vj-m-row{margin-top:8px}
.vj-m-row .ico{width:22px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vj-m-row .tx{flex:1;min-width:0;font-size:calc(14.5px*var(--k));color:var(--v4-t1);line-height:1.35}
.vj-m-row .tx i{display:block;font-style:normal;font-size:calc(10.9px*var(--k));color:var(--v4-t2)}
.vj-m-row .end{flex:none;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t1)}
/* 포커스 고리(J — 2dp 고리 + 2dp 띄움, 움직이지 않고 옮겨 감) */
.vj-m-ring{position:absolute;z-index:40;pointer-events:none;display:none}
.vj-m-ring.box{border:2px solid var(--vj-ring);box-shadow:0 0 0 2px var(--v4-solid) inset}
.vj-m-ring svg{position:absolute;inset:0;overflow:visible}
.vj-m-ring svg polygon{fill:none;stroke:var(--vj-ring);stroke-width:2}
.vj-m-fl{position:absolute;left:10px;right:10px;bottom:14px;z-index:8;font:11px/1.4 ui-monospace,Menlo,monospace;color:var(--v4-t2);text-align:center}
/* 원고 */
.vj-m-bl{display:flex;gap:10px;padding:8px 0}
.vj-m-bl .pt{flex:none;width:34px;height:34px;border-radius:50%;overflow:hidden;line-height:0;border:1px solid var(--v4-ln2)}
.vj-m-bl .pt svg{width:100%;height:100%}
.vj-m-bl .tx{flex:1;min-width:0}
.vj-m-bl .tx b{display:block;font:400 calc(12.7px*var(--k))/1.3 var(--fsr);color:var(--v4-t1)}
.vj-m-bl .tx p{margin:2px 0 0;font-size:calc(12.7px*var(--k));line-height:1.55;color:var(--v4-t1)}
.vj-m-bl.nr p{margin:0;font-size:calc(12.7px*var(--k));line-height:1.6;color:var(--v4-t2);font-style:italic}
.vj-m-sv{flex:none;display:flex;align-items:center;gap:3px;padding:0 4px 2px;font-size:calc(10px*var(--k));font-weight:500;color:var(--v4-t2)}
.vj-m-sv .b,.vj-m-sv.on .a{display:none}.vj-m-sv.on .b{display:inline}
.vj-m-sv svg{vertical-align:-2px;margin-right:3px}
/* 기밀 서고 */
.vj-m-lock{position:absolute;left:0;right:0;top:96px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 24px}
.vj-m-lock>b{margin-top:12px;font:400 calc(17.3px*var(--k))/1.35 var(--fsr);color:var(--v4-t1)}
.vj-m-lock p{margin:8px 0 16px;font-size:calc(12.7px*var(--k));line-height:1.6;color:var(--v4-t2)}
.vj-m-seal{position:relative;width:139px;height:139px}
.vj-m-seal canvas{position:absolute;inset:0;width:100%;height:100%}
.vj-m-note{margin:0 0 10px;font-size:calc(10.9px*var(--k));line-height:1.55;color:var(--v4-t2)}
/* 위키 사건 문서 */
.vj-m-dh{display:flex;gap:10px;align-items:center;margin:4px 0 10px}
.vj-m-dh .pt{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;flex:none;border:1px solid var(--v4-ln2);color:var(--v4-t2)}
.vj-m-dh b{display:block;font:400 calc(17.3px*var(--k))/1.3 var(--fsr);color:var(--v4-t1)}
.vj-m-dh p{margin:2px 0 0;font-size:calc(10.9px*var(--k));line-height:1.5;color:var(--v4-t2)}
.vj-m-ib{border-left:2px solid #A08F7C;padding:4px 0 4px 10px;margin:0 0 10px;display:grid;grid-template-columns:auto 1fr;gap:3px 10px;font-size:calc(10.9px*var(--k));color:var(--v4-t1)}
.vj-m-ib i{font-style:normal;color:var(--v4-t3)}
.vj-m-ib .lk{color:var(--vj-link);text-decoration:underline;text-underline-offset:2px}
.vj-m-pp{margin:0 0 8px;font-size:calc(12.7px*var(--k));line-height:1.65;color:var(--v4-t1)}
.vj-m-band{position:absolute;left:0;right:0;top:226px;height:174px;z-index:5;opacity:0;pointer-events:none;background:#111111}
.vj-m-band .st6{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0;background:transparent}
.vj-m-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%}
.vj-m-band .lqm6{inset:0}
/* 추리 보드 */
.vj-m-nd{position:absolute;width:122px;padding:8px 10px;border:1px solid var(--v4-ln2);background:var(--v4-pn);font-size:calc(10.9px*var(--k));line-height:1.4;color:var(--v4-t2);z-index:2}
.vj-m-nd small{display:block;font-size:calc(10px*var(--k));color:var(--v4-t3)}
.vj-m-nd b{display:block;font:400 calc(13.8px*var(--k))/1.3 var(--fsr);color:var(--v4-t1)}
.vj-m-ln{position:absolute;height:2px;margin-top:-1px;background:var(--v4-t2);transform-origin:0 50%;opacity:0;z-index:1}
/* 조사 수첩 */
.vj-m-nr{display:flex;gap:12px;align-items:flex-start;min-height:60px;padding:10px 8px;box-sizing:border-box;border-bottom:1px solid var(--v4-ln)}
.vj-m-nr .ico{flex:none;width:20px;height:20px;margin-top:2px;color:var(--v4-t2)}
.vj-m-nr .tx{flex:1;min-width:0}
.vj-m-nr .tx b{display:block;font-weight:400;font-size:calc(14.5px*var(--k));color:var(--v4-t1)}
.vj-m-nr .tx i{display:block;font-style:normal;font-size:calc(10.9px*var(--k));color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-m-wb{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;gap:6px;padding:6px 4px 10px 12px;border-top:1px solid var(--v4-ln);background:var(--v4-pn)}
.vj-m-wb>span{flex:1;min-height:38px;display:flex;align-items:center;padding:0 14px;border-radius:19px;background:var(--vj-sc);border:1px solid var(--v4-ln2);font-size:calc(12.7px*var(--k));color:var(--v4-t2)}
.vj-m-wb>i{flex:none;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t1)}
"""


# ═════════════════════════ 조각 ═════════════════════════
def tap(x, y, n="a"):
    return f'<i class="vj-m-tap" data-n="{n}" style="left:{x}px;top:{y}px" aria-hidden="true"></i>'


def h2(small, title):
    """2단 머리(시트 제목 — J는 붓질 띠를 확인 창 제목에만)."""
    return f'<div class="vj-m-h2"><small>{small}</small><b>{title}</b></div>'


def ph(body, label, sub="", light=False, cls=""):
    return phone(f'<div class="v4-v vj-m-v">{body}</div>', "ink", not light, cls=f"v4 v4g-ink vj-m {cls}".strip(), label=label, sub=sub)


def duo(key, n_body, r_body, label, sub, runs, *, spec=(), rows=(), dflt=0, act=None, light=False, fs=False,
        r_label="동작 줄이기", r_sub="", n_label="보통", n_sub="", extra_btn="", compose=""):
    """「보통 | 동작 줄이기」 두 대 + 다시 · 밝게 · 글꼴 130% · 시간 끌기 · 사양 · 단계 표.

    spec = [(이름, 글, 앱 값이면 True)] — 「앱」 줄과 「이 페이지」 줄을 따로 적는다.
    """
    n = ph(n_body, n_label, n_sub, light)
    r = ph(r_body, r_label, r_sub, light)
    btn = "".join(f'<button type="button" data-vjx-run="{k}"{" class=\"main\"" if i == 0 else ""}>{t}</button>' for i, (k, t) in enumerate(runs))
    btn += f'<button type="button" data-vjx-lt aria-pressed="{"true" if light else "false"}">밝게</button>'
    btn += f'<button type="button" data-vjx-fs aria-pressed="{"true" if fs else "false"}">글꼴 130%</button>' + extra_btn
    dl = '<dl class="vj-m-spec">' + "".join(f'<dt>{a}</dt><dd class="{"app" if k else ""}">{c}</dd>' for a, c, k in spec) + "</dl>"
    tb = ('<table class="vj-m-tb"><tr><th>단계</th><th>ms</th><th>곡선</th></tr>'
          + "".join(f'<tr><td>{a}</td><td class="ms">{m}</td><td>{e}</td></tr>' for a, m, e in rows) + "</table>") if rows else ""
    cx = f'<p class="vj-m-say" style="color:var(--ink2)">Compose: <code>{compose}</code></p>' if compose else ""
    a0 = act or runs[0][0]
    return (f'<figure class="vj-m-duo{" fs" if fs else ""}" data-vjx="{key}" data-def="{dflt}" data-act0="{a0}">'
            f'<div class="vj-m-pair"><div class="vj-m-col" data-col="n">{n}</div><div class="vj-m-col" data-col="r">{r}</div></div>'
            f'<figcaption><b>{label}</b>{sub}</figcaption>'
            f'<div class="vj-m-ctl">{btn}</div>'
            f'<label class="vj-m-scr"><span>시간 끌기(보통)</span><input type="range" min="0" max="1000" step="1" value="{dflt}" data-vjx-scrub aria-label="시간 끌기"><output>{dflt}ms</output></label>'
            f'<p class="vj-m-say" aria-live="polite"></p>{dl}{tb}{cx}</figure>')


def S(name, text, app=False):
    return (name, text, app)


# ── 사무소 ──
def home_ui(btn_attrs=""):
    return ('<div class="vj-m-hui">'
            f'<div class="tp"><span>{ic("menu", 20, 1.6)}</span><span>{ic("book", 20, 1.6)}</span></div>'
            '<div class="bt"><b>은빛 궁전의 밤</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p><i>오늘 9:41</i>'
            f'<div class="nv"><span>{ic("chev", 20, 1.7, "transform:rotate(90deg)")}</span>{pill("열기", "pr", icon="book", attrs=btn_attrs)}<span>{ic("chevr", 20, 1.7)}</span></div>'
            '<div class="dt"><i class="on"></i><i></i><i></i><i></i><em>+</em></div></div></div>')


def home_still():
    return f'<div class="vj-m-home"><div class="fr">{art("palace", 120, 166)}</div>{home_ui()}</div>'


def stage(still=False):
    return (f'<div class="lqst hm6 fb vj-m-stg{" vj-m-still" if still else ""}" data-bud="160000" data-lit="1" data-hue="{HUE0}" data-cmode="ga" data-flip="1" '
            f'data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6">'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="빛나는 수정 모래시계 · 현상 액자"></canvas>'
            '<canvas class="cardcv" aria-hidden="true"></canvas></div>')


def overview(lead_attrs=""):
    rows = "".join(f'<div class="vj-m-row"><span class="ico">{ic(i, 19, 1.5)}</span><span class="tx">{t}<i>{s}</i></span></div>'
                   for i, t, s in (("quill", "원고", "5장 · 마지막: 사라진 은 식기"), ("wiki", "위키", "9문서"), ("nodes", "추리 보드", "카드 6 · 연결 5")))
    return (top("은빛 궁전의 밤", small="프로젝트", lead="back", right=("more",), lead_attrs=lead_attrs)
            + f'<div class="vj-m-sc" style="padding-top:12px">{rows}</div>')


# ── 서재 ──
BOOKS = [("왕립 감찰원 기록", "어제 23:12", "archive", True), ("동쪽 회랑의 편지", "12월 14일", "letters", False)]


def book(t, d, k, fav, i):
    st = f'<span class="st">{ic("vj_m_starf", 11, 1.2)}</span>' if fav else ""
    return (f'<div class="vj-m-bk" data-b="{i}" data-fk="bk{i}"><span class="cv">{art(k, 94, 124)}</span>'
            f'<span class="tl">{st}{t}</span><span class="mt"><i>{d}</i><span class="mo" data-fk="mo{i}">{ic("v4_more", 18, 1.7)}</span></span></div>')


def library(extra=""):
    return (top("서재", small="CIVILIGHT", right=("vj_m_fopen",)).replace('<span class="ld"', '<span class="ld" data-fk="menu"', 1)
            .replace('<span class="ib">', '<span class="ib" data-fk="file">', 1)
            + '<div class="vj-m-sc">'
            '<div class="vj-m-cnt"><span>진행 중 <b class="vj-m-num" data-c="act">3</b></span><span>보관 <b class="vj-m-num" data-c="arc">1</b></span></div>'
            f'<div class="vj-m-hero" data-fk="hero"><span class="cv">{art("palace", 46, 62)}</span><span class="tx"><small>이어 쓰기</small><b>은빛 궁전의 밤</b><i>2장 · 연회 다음 날</i></span></div>'
            '<div class="vj-m-sh"><b>진행 중</b><span data-fk="arcl"><em>보관 <x data-c="arc2">1</x> ›</em></span></div>'
            '<div class="vj-m-shelf">' + "".join(book(*b, i) for i, b in enumerate(BOOKS)) + '</div></div>'
            + pill("새 프로젝트", "pr", icon="plus", cls="vj-m-fab", attrs='data-fk="fab"') + extra)


# ═════════════════════════ 1. 스플래시 ═════════════════════════
def splash_layers(light=False, fb=False):
    st = LITE if light else INK
    f = '<b class="vj-m-sfb" aria-hidden="true">Civilight</b>' if fb else ""
    return (home_still() + '<i class="vj-m-sys"></i>'
            + f'<div class="vj-m-spl" style="{st}">{f}<div class="lqm6 vj-m-lq" data-mo="splash" style="{st}"><canvas class="lqo" aria-hidden="true"></canvas></div></div>')


SP_ROWS = [("시스템 스플래시(단색 · 아이콘 투명)", "0", "—"), ("물방울 → 「C」", "0–720", "강조 감속(모양 섞기 5–45%)"),
           ("「C」 → 「Civilight」", "800–1472", "강조 감속(50–92%)"), ("끝 그림 — 글자가 머묾(끝 문턱 .92)", "1472–1600", "—"),
           ("onFade — 아래에 사무소를 그리기 시작", "1600", "—"), ("스플래시 전체가 투명도로 사라짐", "1600–1950", "선형"), ("onFinished — 사무소", "1950", "—")]

SPLASH_RM = ("앱: 장면 없음 — 시스템 스플래시 다음 바로 사무소(Root.kt 258–260: silver = 탐정 테마 && fx.live → 거짓이면 InkDropSplash, "
             "AppIcons.kt 56–57: 동작 줄이기면 장면 없이 바로 onFinished). 투명도 페이드도 없다.")


def splash_duo(key, light=False, fs=False, dflt=1250):
    st = LITE if light else INK
    rbody = home_still() + f'<i class="vj-m-sys" style="opacity:1"></i>'
    if key == "sp":
        lab = "① 어둡게 — 앱 SilverSplash 그대로 (1600 + 350)"
        sub = ("셰이더 원본 그대로: 먹 위 은 방울 → 「C」 → 「Civilight」(1600) → 끝 그림을 둔 채 아래에 사무소를 그리고, 스플래시 전체가 <b>투명도 350ms 선형</b>으로 사라진다. "
               "강제 재생(누르기로 건너뛰지 않음). 처음 그림은 1250ms(글자가 맺히는 때) — 「다시」로 처음부터. 아래 사무소 무대 자리는 정지 그림(액자)으로 대신.")
    elif key == "spl":
        lab = "② 밝게 — 바탕 #F9F9F9, 같은 시간표"
        sub = ("시스템 스플래시 · SilverSplash 바탕 = 화면 바탕(#F9F9F9). 은 반사는 밝은 환경(fx.dark 거짓). 사무소는 밝게에서도 어두운 무대라 "
               "사라지는 350ms 동안 밝은 면이 먹으로 바뀐다 — 지금 앱과 같은 그림(J가 더한 것 없음).")
    else:
        lab = "③ 글꼴 130% — 스플래시는 같고, 이어지는 사무소 글만 커짐"
        sub = ("「Civilight」 글자는 셰이더 그림이라 크기가 화면 폭 · 높이로 정해진다(Moments.kt 116–117, sp 아님) — 글꼴 배율과 상관없음. "
               "처음 그림 1775ms = 사라지는 중간(투명도 50%): 위 스플래시와 아래 사무소(글 J 115% × 1.3)가 겹쳐 보인다. 사무소 제목 · 소개 · 「열기」 줄바꿈 확인용.")
    return duo(key, splash_layers(light, fb=True), rbody, lab, sub, [("play", "다시")], dflt=dflt, light=light, fs=fs,
               r_sub="시스템 스플래시 단색 다음 바로 사무소. 이 칸은 「다시」를 누르면 0ms에 사무소로 바뀐다.",
               spec=[S("앱", "1600 스플래시 + 350 투명도(선형) = 1950, 강제 재생", True),
                     S("동작 줄이기(앱)", SPLASH_RM, True),
                     S("큰 연출만 끔(앱)", "먹 한 방울(InkDropSplash) 1.6초 + 퇴장 0.25초 — 이 페이지에는 그리지 않음", True),
                     S("이 페이지", "보통 칸은 진행값을 그 시각에 고정해 그림(시간 끌기). 페이지 「동작 줄이기」가 켜져 있으면 「다시」도 끝 그림만. 셰이더 준비 전(첫 1–2초)에는 끝 글자를 정지 그림으로 먼저 보임"),
                     S("깜빡임", "<span data-vj-flash=\"splash\">재는 중</span>"),
                     S("다음 동작까지", "1950 — 지금 앱과 같음. 동작 줄이기면 0")],
               rows=SP_ROWS if key == "sp" else (),
               compose=("SilverSplash — 바뀌는 것 없음(J 글 크기는 사무소 쪽 Typography에서만)" if key == "sp" else ""))


FILM = [(0, "첫 프레임 — 먹 위 은 방울"), (400, "방울이 「C」로"), (800, "「C」"), (1250, "글자가 맺힘"), (1472, "끝 문턱 .92"),
        (1600, "끝 그림 · 사라지기 시작"), (1775, "투명도 50% — 아래 사무소"), (1950, "사무소")]


def splash_film():
    fr = "".join(f'<div class="fm"><div class="bx"><div class="in" data-ms="{t}">{splash_layers()}</div></div>'
                 f'<div class="fc">{t}ms<b>{cap}</b></div></div>' for t, cap in FILM)
    return (f'<figure class="pf vj-m vj-m-filmf v4 v4g-ink"><div class="vj-m-film"><div class="v4-v vj-m-v" style="position:static;display:contents">{fr}</div></div>'
            '<figcaption><b>④ 단계별 멈춘 그림 — 같은 셰이더를 그 시각에 멈춰 뽑은 여덟 장(1/3 축소)</b>'
            '바탕은 시스템 스플래시 단색(#111111)과 같아 이어받는 순간 이음매가 없고, 첫 프레임에 은 방울이 바로 맺힌다 — 첫 보기가 빈 먹 화면으로 오래 남지 않음. '
            '1600–1950은 스플래시 전체의 투명도만 바뀐다(선형, 큰 면이지만 한 방향 한 번).</figcaption></figure>')


SPLASH_TABLE = [
    ("0", "—", "시스템 스플래시 = #F9F9F9 / #111111, 아이콘 투명(themes.xml)", "그대로", "그대로"),
    ("0–1600", "1600", "액체 은 순간 효과 「스플래시」(Moments.kt SPLASH) — 셰이더 · 시간표 앱 그대로", "그리지 않음", "그대로"),
    ("1472", "—", "끝 문턱 .92 — 글자 완성(MomentState doneAt)", "—", "—"),
    ("1600", "—", "onFade — 첫 화면(사무소)을 아래에 그리기 시작", "바로 사무소", "—"),
    ("1600–1950", "350", "스플래시 전체 투명도 1 → 0, 선형(Root.kt 461)", "—", "그대로"),
    ("1950", "—", "onFinished — 사무소(무대가 돌기 시작)", "—", "사무소 글만 J 크기"),
]


def splash_notes():
    h = "<tr><th>ms</th><th>길이</th><th>무엇이</th><th>동작 줄이기(앱)</th><th>J</th></tr>"
    tb = '<table class="v4-t">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in SPLASH_TABLE) + "</table>"
    return ('<div class="vj-m-ref"><h3>시간표 — 합 1950ms(앱 그대로)</h3>' + tb
            + '<p><b>J가 바꾼 것 없음.</b> 스플래시는 앱의 큰 효과이고 J는 새 움직임을 넣지 않는다. 글자는 셰이더 그림이라 J의 글 115% · 글꼴 130%와 상관없고, '
              '이어지는 사무소 글만 커진다(③). 동작 줄이기면 장면이 아예 없고(투명도 페이드도 없음), 「큰 연출」만 끈 경우는 먹 한 방울이 대신 돈다.</p>'
              '<p><b>게임 근거.</b> 게임은 시작 화면에서 로고가 한 번 맺히고 머문 뒤 넘어간다(research/sp-motion-vfx.md 1.1 S2 「짧은 정지 화면 뒤 공개」 · 0절 8 「밝기 깜빡임 대신」). '
              '앱 스플래시의 「끝 그림 128ms 머묾 → 한 번 사라짐」이 같은 리듬이라 그대로 둔다.</p></div>')


# ═════════════════════════ 2. 모션 ═════════════════════════
TOK = [
    ("Standard", "cubic-bezier(.2, 0, 0, 1)", "저장 순간 보라 걷기(Blocks.kt 99) · cvTween 기본(Util.kt 52)", "snap(0)"),
    ("EmphasizedDecelerate", "cubic-bezier(.05, .7, .1, 1)", "화면 들어옴(Root.kt 407) · 펼친 화면 프로젝트 칸(Root.kt 371)", "tween(0)"),
    ("EmphasizedAccelerate", "cubic-bezier(.3, 0, .8, .15)", "뒤로 밀려 나감(Root.kt 413) · 사건 띠 사라짐(Solved.kt 53)", "tween(0) · 띠는 부르지 않음"),
    ("Short", "150", "앞으로 갈 때 나가는 화면 투명도(Root.kt 408)", "0"),
    ("Medium", "300", "들어오는 화면 밀림 · 투명도(Root.kt 407 · 412)", "0"),
    ("Long", "450", "부르는 곳 없음(정의만)", "—"),
    ("Moment", "900", "저장 순간 보라(Blocks.kt 98–99) · 화자 바뀜 고리(Composer.kt 244) · 연결 · 저장 순간 효과 길이", "보라는 900 머물다 끔 · 고리 없음"),
]
M3 = [
    ("시트 열기 · 닫기", "≈ 300, FastOutSlowIn(.4, 0, .2, 1)", "M3 ModalBottomSheet 기본 — 앱이 정하지 않음(Overlays.kt 172–199)", "근사"),
    ("시트 덮개", "검정 .32, 시트와 함께 ≈ 300", "「어둡게만」 = M3 덮개(Overlays.kt 193), 흐림 모드는 앱 껍데기 덮개 200 / 150(Backdrop.kt 59–64)", "근사 / 앱 값"),
    ("메뉴", "열기 ≈ 120(.8 → 1 크기 + 투명도 30) · 닫기 ≈ 75 투명도", "M3 DropdownMenu 기본(Overlays.kt 201–216)", "근사"),
    ("확인 창", "≈ 150 투명도 · 살짝 커짐(시스템 창 애니메이션)", "M3 AlertDialog = 플랫폼 창 — 기기마다 다름", "근사"),
    ("알림", "나타남 ≈ 150(투명도 + .8 → 1) · 사라짐 ≈ 75 · 머묾 서재 Long 10초 / 위키 Short 4초", "M3 SnackbarHost 기본 · 머묾은 접근성 「조치를 취할 시간」 설정을 따름", "근사(머묾은 앱 값)"),
    ("포커스", "앱 지금: M3 상태 층(옅은 면) · J: 2dp 고리 + 2dp 띄움, 옮겨 갈 때 움직임 없음", "M3 indication 기본 / J 새 그림(움직임 아님)", "근사 / J"),
]


def tokens_html():
    h = "<tr><th>CvMotion</th><th>값</th><th>앱에서 쓰는 곳</th><th>동작 줄이기(앱)</th></tr>"
    t1 = '<table class="v4-t">' + h + "".join(f'<tr><td>{a}</td><td class="ms">{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in TOK) + "</table>"
    h2_ = "<tr><th>움직임</th><th>길이 · 곡선</th><th>어디서 정해지나</th><th>표시</th></tr>"
    t2 = '<table class="v4-t">' + h2_ + "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in M3) + "</table>"
    return ('<div class="vj-m-ref"><h3>움직임 토큰 — 앱 CvMotion 그대로(Components.kt 78–88), J는 새 토큰 없음</h3>' + t1
            + '<h3>앱이 길이를 정하지 않은 움직임 — Material 3 기본(「근사」)</h3>' + t2
            + '<p><b>동작 줄이기에서 앱이 하는 일.</b> 시스템 애니메이터 배율이 0이면(Motion.kt 8–18) 앱 연출은 <b>즉시</b>(tween(0) · snap), '
              'M3 기본 움직임도 Compose가 같은 배율을 따라 즉시 끝난다(근사 — Compose 동작). 효과 묶음 안에는 「동작 줄이기면 150 교차 페이드」(Transitions.kt 91 · Moments.kt 84–90)가 있지만 '
              '부르는 쪽이 모두 fx.live(= 큰 연출 && !동작 줄이기)일 때만 불러 실제로는 닿지 않는다. 그래서 아래 「동작 줄이기」 칸은 모두 0ms로 바뀐다.</p>'
              '<p><b>이 페이지에서.</b> 시안 페이지 공통 규칙상 body.rm(또는 기기의 동작 줄이기)이면 휴대폰 틀 안 CSS 전환이 1ms가 된다. '
              '이 모듈의 보기는 CSS 전환이 아니라 진행값을 직접 그리므로 그 규칙에 눌리지 않고, 대신 페이지 동작 줄이기가 켜져 있으면 「다시」를 눌러도 끝 그림만 보인다(시간 끌기로는 볼 수 있음).</p>'
              '<p><b>J가 커져도 길이는 같다.</b> 시트 · 메뉴 · 화면 이동은 거리와 상관없는 고정 길이라, 글 115% · 48dp로 시트가 높아져도 300 그대로다.</p></div>')


def m_sheet():
    sheet = ('<div class="v4-pn v4-sheet vj-m-sheet"><span class="hdl"></span>' + h2("서재", "새 프로젝트")
             + '<div class="fl"><div class="vj-m-in" data-f="t"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
             + '<div class="vj-m-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + '</div></div>')
    body = library('<div class="vj-m-dim"></div>' + sheet + tap(226, 579, "a") + tap(76, 580, "b"))
    return duo("sheet", body, body.replace('data-n="a"', 'data-n="x"').replace('data-n="b"', 'data-n="y"'),
               "M1 · 서재 「새 프로젝트」 → 시트 → 「취소」",
               "앱 흐름 그대로: 떠 있는 단추 → 시트가 아래에서 올라오고 120ms 뒤 제목 칸에 포커스(보라 2dp 테 + 커서 · 글쇠판은 그리지 않음) → 「취소」로 내려감. "
               "J 시트 = 판 #191919 + 2단 머리(붓질 띠 없음) · 입력칸 48dp · 단추 48dp 반반.",
               [("open", "열기 ≈ 300"), ("close", "취소 ≈ 300")], dflt=180,
               spec=[S("앱", "시트 = M3 ModalBottomSheet 기본 ≈ 300(<b>근사</b>) · 덮개 검정 .32 · 120ms 뒤 제목 포커스(Library.kt 485–523)", True),
                     S("동작 줄이기(앱)", "시트 · 덮개 즉시(배율 0). 포커스도 120ms 기다림만 남고 테는 바로", True),
                     S("이 페이지", "보통 칸은 ≈ 300 FastOutSlowIn을 직접 그림. 오른쪽은 0ms"),
                     S("다음 동작까지", "제목 입력 120 · 시트 다 보임 ≈ 300 / 동작 줄이기 120")],
               rows=[("덮개 0 → .32", "0–300", "≈ FastOutSlowIn(근사)"), ("시트 아래 → 제자리", "0–300", "≈ FastOutSlowIn(근사)"), ("제목 칸 포커스", "120", "즉시")],
               compose="CvModalBottomSheet — 바뀌는 것 없음(J 크기는 내용 쪽)")


def m_menu_body(extra=""):
    menu = ('<div class="v4-pn vj-m-menu" style="top:444px">'
            f'<div class="mi"><span>{ic("vj_m_staro", 18, 1.5)}</span>즐겨찾기에 추가</div>'
            f'<div class="mi"><span>{ic("vj_m_edit", 18, 1.5)}</span>이름 · 소개 수정</div>'
            f'<div class="mi"><span>{ic("vj_m_export", 18, 1.5)}</span>파일로 내보내기</div>'
            f'<div class="mi" data-mi="arc"><span>{ic("vj_m_arch", 18, 1.5)}</span>보관</div></div>')
    t = toast("「동쪽 회랑의 편지」를 보관했어요", "되돌리기", cls="vj-m-t")
    return library(menu + t + extra)


def m_menu():
    body = m_menu_body(tap(211, 425, "a"))
    return duo("menu", body, body.replace('data-n="a"', 'data-n="x"'), "M2 · 책 ⋮ → 메뉴",
               "책 오른쪽 아래 ⋮(J 48dp, 앱 28dp보다 커짐) → 오른쪽 위를 기준으로 메뉴. 메뉴 줄 48dp(38px) · 글 115%. 항목 · 순서는 앱 그대로.",
               [("open", "열기 ≈ 120"), ("close", "닫기 ≈ 75")], dflt=60,
               spec=[S("앱", "M3 DropdownMenu 기본: 열기 ≈ 120(.8 → 1 크기, 오른쪽 위 기준) + 투명도 ≈ 30 · 닫기 ≈ 75 투명도(<b>근사</b>)", True),
                     S("동작 줄이기(앱)", "즉시(배율 0)", True),
                     S("다음 동작까지", "≈ 120 / 0")],
               rows=[("크기 .8 → 1", "0–120", "≈ LinearOutSlowIn(근사)"), ("투명도 0 → 1", "0–30", "선형(근사)"), ("닫기 투명도", "0–75", "선형(근사)")])


def m_arch():
    body = m_menu_body(tap(211, 425, "a") + tap(80, 582, "b") + tap(252, 571, "c"))
    return duo("arch", body, body.replace('data-n=', 'data-nn='), "M3 · ⋮ › 보관 → 괘선 알림 → 「되돌리기」",
               "앱 흐름 그대로: ⋮ → 「보관」 → 메뉴 닫힘 · 책이 <b>그 자리에서 바로</b> 빠지고(서재 책장에 항목 움직임 없음) 「진행 중 3 → 2 · 보관 1 → 2」 → 알림 「「…」을 보관했어요」 + 「되돌리기」(앱 보라 글). "
               "「되돌리기」 → 알림이 사라지고 책이 바로 돌아옴. 밀어서 지우기 없음.",
               [("arc", "보관 ≈ 900"), ("undo", "되돌리기 ≈ 300")], dflt=640,
               spec=[S("앱", "보관 = 바로 저장(Library.kt 191) → 알림 Long(10초, 접근성 설정이면 더 김) · 「되돌리기」 = 다시 진행 중. 책 빠짐 · 돌아옴은 움직임 없음(서재 LazyRow에 animateItem 없음)", True),
                     S("동작 줄이기(앱)", "메뉴 · 알림 즉시. 책 빠짐은 원래 즉시", True),
                     S("이 페이지", "알림 ≈ 150(투명도 + .8 → 1) · 사라짐 ≈ 75 — M3 기본 <b>근사</b>"),
                     S("다음 동작까지", "「되돌리기」를 누를 수 있을 때 ≈ 퇴장 75 + 등장 150 뒤 / 동작 줄이기 0")],
               rows=[("⋮ 누름 → 메뉴", "0–120", "≈ 근사"), ("「보관」 누름 → 메뉴 닫힘", "450–525", "≈ 근사"), ("책 빠짐 · 숫자 바뀜", "450", "즉시(앱)"),
                     ("알림 나타남", "460–610", "≈ FastOutSlowIn(근사)"), ("「되돌리기」 → 알림 사라짐 · 책 돌아옴", "0–75", "≈ 근사 · 책 즉시")])


def m_dialog():
    dlg = ('<div class="v4-pn v4-dlg vj-m-dlg">' + '<div class="v4-h"><span class="v4-band sm">「실버리움 연구 노트」를 삭제할까요?</span></div>'
           + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.</p>'
           + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg", icon="vj_m_del") + '</div></div>')
    body = library('<div class="vj-m-dim"></div>' + dlg + tap(150, 398, "b"))
    return duo("dlg", body, body.replace('data-n="b"', 'data-n="y"'), "M4 · 보관 책 ⋮ › 삭제 → 영구 삭제 확인 창",
               "J에서 남청 붓질 띠는 확인 창 제목 한 곳에만. 위험 단추 = 먹 알약 + 붉은 글 + 휴지통 아이콘(색만으로 구분하지 않음). 단추 자리 · 글은 앱 그대로(오른쪽 아래 「취소」 · 「영구 삭제」).",
               [("open", "열기 ≈ 150"), ("close", "취소 ≈ 150")], dflt=90,
               spec=[S("앱", "M3 AlertDialog = 플랫폼 창 애니메이션(앱이 정하지 않음 — <b>근사</b> 150 투명도 + .95 → 1)", True),
                     S("동작 줄이기(앱)", "즉시(창 애니메이션도 시스템 배율 0)", True),
                     S("다음 동작까지", "≈ 150 / 0")],
               rows=[("덮개 · 창 나타남", "0–150", "≈ FastOutSlowIn(근사)"), ("닫힘", "0–150", "≈ 근사")])


def m_nav():
    a = f'<div class="vj-m-nva" style="position:absolute;inset:0;background:var(--v4-solid)">{library(tap(150, 160, "a"))}</div>'
    b = f'<div class="vj-m-nvb" style="position:absolute;inset:0;background:var(--v4-solid);visibility:hidden">{overview()}{tap(26, 49, "b")}</div>'
    return duo("nav", a + b, (a + b).replace('data-n=', 'data-nn='), "M5 · 화면 이동 — 서재 「이어 쓰기」 → 개요 → ←",
               "앱 NavDisplay 그대로: 앞으로 = 새 화면이 오른쪽 1/8에서 밀려 들어오며 나타남(300 강조 감속) + 앞 화면은 150에 사라짐. 뒤로 = 앞 화면이 나타나고(300) 지금 화면은 1/8 밀려 나가며 사라짐(200 강조 가속). "
               "서재 → 개요는 액체 전환 자리가 아니다(LiquidNav.kt 47).",
               [("fwd", "앞으로 300"), ("back", "뒤로 300")], dflt=110,
               spec=[S("앱", "Root.kt 403–418 — CvMotion.Medium · Short · 200, 강조 감속 / 강조 가속(앱 값)", True),
                     S("동작 줄이기(앱)", "fadeIn(tween(0)) — 즉시(Root.kt 405 · 411)", True),
                     S("다음 동작까지", "300 / 0 — 새 화면은 첫 프레임부터 누를 수 있음")],
               rows=[("새 화면 밀림 12.5% → 0", "0–300", "강조 감속"), ("새 화면 투명도", "0–300", "FastOutSlowIn(tween 기본)"), ("앞 화면 사라짐", "0–150", "FastOutSlowIn"),
                     ("뒤로: 지금 화면 밀려 나감 · 사라짐", "0–200", "강조 가속"), ("뒤로: 앞 화면 나타남", "0–300", "FastOutSlowIn")],
               compose="NavDisplay transitionSpec — 바뀌는 것 없음")


FOCUS_ORDER = ["menu", "file", "hero", "arcl", "bk0", "mo0", "bk1", "mo1", "fab"]


def m_focus():
    body = library('<i class="vj-m-ring" aria-hidden="true"></i>')
    btn = ('<button type="button" data-vjf="1">Tab — 다음</button><button type="button" data-vjf="-1">Shift+Tab — 앞</button>')
    return duo("focus", body, body, "M6 · 포커스 고리 옮겨 감 — 키보드 · 스위치 접근",
               "J 포커스 = 2dp 고리(1단 글색) + 2dp 띄움, 육각 알약은 모양을 따라. <b>옮겨 갈 때 움직이지 않는다</b> — 고리는 다음 칸에 바로 나타난다(보통 · 동작 줄이기 같음, 새 움직임 없음). "
               "차례 = 화면 읽기 차례: ≡ → 파일 열기 → 이어 쓰기 → 보관 1 › → 책 → ⋮ → 책 → ⋮ → 새 프로젝트. 이 칸에 포커스를 두고 Tab / Shift+Tab 키로도 옮길 수 있다.",
               [("show", "처음 칸")], dflt=1, extra_btn=btn,
               spec=[S("앱 지금", "M3 기본 포커스 = 상태 층(옅은 면)만, 고리 없음 — 앱이 정하지 않음(<b>근사</b>)", True),
                     S("J", "고리 2dp · 띄움 2dp · 색 #eeeeee / #202020(바탕 대비 16 : 1 · 15 : 1). 알약은 육각 고리, 그 밖은 네모 고리"),
                     S("스위치 접근", "시스템이 자기 테두리를 따로 그린다(앱 고리와 별개 — 겹칠 수 있음, 기기 확인 필요). 앱 고리는 키보드 · D패드 포커스"),
                     S("동작 줄이기", "같음 — 고리는 원래 움직이지 않음")])


# ═════════════════════════ 3. 효과 · VFX ═════════════════════════
def v_home():
    n = (f'<div class="lqt vj-m-hm" data-tr="hmopen" style="{INK}"><div class="trL trA" style="background:#111111">{stage()}'
         + home_ui() + '</div>'
         f'<div class="trL trB" style="background:#111111">{overview()}</div><canvas class="lqo" aria-hidden="true"></canvas></div>' + tap(150, 525, "a"))
    r = (f'<div class="vj-m-rst" style="position:absolute;inset:0;background:#111111">{stage(still=True)}{home_ui()}</div>'
         f'<div class="vj-m-rov vj-m-hid" style="visibility:hidden">{overview()}</div>')
    return duo("home", n, r, "Ⓐ 사무소 — 모래시계 무대 · 현상 액자 · 녹는 전환 (앱 값)",
               "앱 3D 무대 원본. 앱 처음 보기 = 현상 액자. 액자를 누르면 320ms 3.5% 눌림 + 무지개 띠 한 번, 모래시계는 340ms 기울었다 돌아옴. "
               "「열기」 = 무대가 녹아 화면을 덮고 끝이 말리며 올라가 개요(1800), 개요 ← = 거꾸로 1500. 무대의 느린 흔들림은 앱 무대 자체 움직임(J가 더한 것 아님).",
               [("toFr", "액자로 1000"), ("toHg", "모래시계로 800"), ("nudge", "누르기 320"), ("open", "열기 1800"), ("close", "돌아오기 1500")], dflt=1000,
               r_sub="멈춘 그림 · 보기 바꿈 즉시 · 누르기 반응 없음 · 「열기」 = 바로 개요",
               spec=[S("앱", "무대 늘(60 상한 + 해상도 사다리) · 액자 눌림 320 · 보기 바꿈(설정 › 화면 효과 › 홈 보기) = 녹아 다시 굳음, 액자로 1000 / 모래시계로 800(HomeMelt.kt 114) · 열기 1800 · 돌아오기 1500(녹는 중 누르면 .39까지 3배)", True),
                     S("동작 줄이기(앱)", "무대 멈춘 그림(Home.kt 388–389, DevelopFrameStage.kt 186–190) · 보기 바꿈 즉시(HomeMelt.kt 112) · 「열기」 스냅샷 없음 → 바로 개요, 기본 전환도 0(Home.kt 199–205 · Root.kt 405)", True),
                     S("깜빡임", '<span data-vj-flash="home">재는 중</span> · 녹는 전환 <span data-vj-flash="melt">재는 중</span>'),
                     S("큰 면 움직임", "무대 = 화면 거의 전체가 늘 천천히(앱) · 녹는 전환 = 화면 전체를 1.8초 덮음"),
                     S("끝 그림", "현상 액자 정지 · 개요"),
                     S("다음 동작까지", "누르기 0 · 열기 1800(누르면 빨라짐) / 동작 줄이기 0"),
                     S("폴드8", "<b>실측</b> 커버 홈 무대 0.67 px/dp → 60fps · 1.34 → 약 40 · 2.0 → 19(StageLadder.kt 21). 녹는 전환 · 펼친 화면 · 120Hz 미측정")],
               rows=[("① 녹아 처지고 흘러내림", "0–850", "smootherstep"), ("② 웅덩이가 화면을 덮음 · 너울", "700–1510", "smootherstep"), ("③ 끝이 말리며 올라감 → 개요", "1400–1800", "대칭")])


def _chapter(no, title, blocks, sv=False):
    rows = "".join((f'<div class="vj-m-bl nr"><p>{t}</p></div>' if not n else
                    f'<div class="vj-m-bl"><span class="pt">{art(k, 40, 40)}</span><span class="tx"><b>{n}</b><p>{t}</p></span></div>') for k, n, t in blocks)
    tb = top(title, small=f"원고 · {no}장", lead="back", right=("more",))
    if sv:
        tb = tb.replace('<span class="ib">', f'<span class="vj-m-sv"><i class="a">{ic("vj_m_sync", 13, 1.6)}저장 중</i><i class="b">{ic("vj_m_cloud", 13, 1.6)}저장됨</i></span><span class="ib">', 1)
    return tb + f'<div class="vj-m-sc" style="padding-top:8px">{rows}</div>'


C2 = [("butler", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), (None, "", "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."),
      ("detective", "리안", "자물쇠는 처음부터 잠겨 있었군요.")]
C3 = [(None, "", "동쪽 회랑은 식기장으로 이어진다. 바닥 얼룩이 창틀까지 길게 끌려 있다."), ("detective", "리안", "은은 실버리움처럼 틈으로 스며 나간 겁니다.")]


def _ms_list():
    rows = "".join(f'<div class="vj-m-row"><span class="tx">{t}<i>{s}</i></span><span class="end">{ic("more", 18, 1.7)}</span></div>'
                   for t, s in (("1장 · 연회가 끝난 밤", "블록 14"), ("2장 · 사라진 은 식기", "블록 9"), ("3장 · 동쪽 회랑", "블록 6")))
    return top("원고", small="은빛 궁전의 밤", lead="menu") + f'<div class="vj-m-sc" style="padding-top:12px">{rows}</div>'


def v_wave():
    c2, c3 = _chapter(2, "사라진 은 식기", C2), _chapter(3, "동쪽 회랑", C3)
    n = (f'<div class="lqt vj-m-wv" data-tr="wave" style="{INK}"><div class="trL trA">{c2}</div><div class="trL trB">{c3}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
         f'<div class="lqt vj-m-sw vj-m-off" data-tr="sweep" style="{INK}"><div class="trL trA">{overview()}</div><div class="trL trB">{_ms_list()}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    r = (f'<div class="vj-m-ra" style="position:absolute;inset:0;background:var(--v4-solid)">{c2}</div>'
         f'<div class="vj-m-rb vj-m-hid" style="visibility:hidden">{c3}</div>'
         f'<div class="vj-m-rc vj-m-hid" style="visibility:hidden">{overview()}</div><div class="vj-m-rd vj-m-hid" style="visibility:hidden">{_ms_list()}</div>')
    return duo("wave", n, r, "Ⓑ 원고 — 장 넘기기 물결 · 패널 이동 수은 막 (앱 값)",
               "앱 고르는 규칙 그대로(LiquidNav.kt 41–79): 같은 프로젝트 장 → 장 = 물결(쓸고 들어옴 345 → 덮고 너울 135 → 밀려 올라가며 다음 장 480), "
               "개요 · 원고 · 추리 보드 · 위키 사이 패널 이동 = 수은 막(760, 반대 방향 570).",
               [("wave", "물결 2장 → 3장 960"), ("waveb", "물결 거꾸로 700"), ("sweep", "수은 막 개요 → 원고 760")], dflt=400,
               r_sub="액체 전환을 부르지 않음 → 기본 전환도 0 → 바로 바뀜",
               spec=[S("앱", "물결 960 / 700 · 수은 막 760 / 570(Transitions.kt 42–45), 도는 동안 전환 주사율", True),
                     S("동작 줄이기(앱)", "액체 전환을 쓰지 않음(LiquidNav.kt 99 · 107: fx.live 아니면 바로 apply) → NavDisplay tween(0) — 즉시. Transitions.kt 91의 150 교차 페이드는 닿지 않음", True),
                     S("깜빡임", '<span data-vj-flash="wave">재는 중</span> · 수은 막 <span data-vj-flash="sweep">재는 중</span>'),
                     S("큰 면 움직임", "물결 = 화면 전체를 덮었다 걷힘 · 수은 막 = 화면 폭 띠가 아래에서 위로 한 번"),
                     S("끝 그림", "다음 장 · 원고 목록(효과 층 사라짐)"),
                     S("다음 동작까지", "960 · 760(앱) / 0"),
                     S("폴드8", "미측정 — 2D 거리장 전체 화면 한 번")],
               rows=[("물결 ① 쓸고 들어옴", "0–345", "대칭"), ("물결 ② 가득 덮고 너울", "345–480", "—"), ("물결 ③ 밀려 올라가며 다음 장", "480–960", "대칭"),
                     ("수은 막 — 아래에서 은 띠가 쓸고 올라감", "0–760", "대칭")])


def v_save():
    c = _chapter(2, "사라진 은 식기", C2[:1] + C2[2:], sv=True)
    n = (c + f'<div class="lqm6 vj-m-lq vj-m-svm" data-mo="save" style="left:0;right:0;top:0;height:140px;{INK}">'
         '<i data-a="line"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    return duo("save", n, c, "Ⓒ 원고 — 저장 물결 (앱 값)",
               "앱 그대로: 저장이 끝난 순간 은 방울이 떨어져(강조 가속) 「저장됨」 밑선에 닿아 퍼짐(강조 감속). 「저장 중 → 저장됨」 글은 저장이 끝난 순간 바뀌고(SaveStatus) 방울은 그 밑선에 떨어진다. J 위 막대는 띠 없이 바탕(먹)이라 지금 앱과 같은 그림.",
               [("play", "저장 900")], dflt=380, r_sub="효과 없이 「저장됨」 아이콘 + 글자만 — 저장이 끝난 순간 바로",
               spec=[S("앱", "900(MomentDurations.SAVE) — 저장 끝마다, 재생 중이면 건너뜀(Editor.kt 595–597)", True),
                     S("동작 줄이기(앱)", "부르지 않음(fx.live 조건) → 「저장됨」 아이콘 + 글자만", True),
                     S("깜빡임", '<span data-vj-flash="save">재는 중</span>'),
                     S("큰 면 움직임", "없음 — 위 막대 높이 안 작은 방울 하나"),
                     S("끝 그림", "「저장됨」 아이콘 + 글자(앱 SaveStatus — 저장 중 → 저장됨, 실패는 오류 색 + 아이콘 + 글)"),
                     S("다음 동작까지", "0 — 쓰는 손을 막지 않음"),
                     S("폴드8", "미측정 — 위 막대 높이만 그리는 작은 2D")],
               rows=[("은 방울이 떨어짐", "0–378", "강조 가속"), ("밑선에 닿아 번짐", "378–900", "강조 감속"), ("「저장됨」 보임(끝 문턱 .8)", "720", "—")])


def _lock(seal_cls):
    return (top("기밀 서고", small="CIVILIGHT") + '<div class="vj-m-lock">'
            f'<div class="vj-m-seal"><canvas class="{seal_cls}" aria-hidden="true"></canvas></div>'
            '<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            + pill("열기", "pr", icon="unlock") + '</div>')


def _inside():
    return (top("기밀 서고", small="CIVILIGHT", right=("lock",)) + '<div class="vj-m-sc" style="padding-top:10px">'
            '<p class="vj-m-note">잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</p>'
            + "".join(f'<div class="vj-m-row"><span class="ico">{ic(i, 19, 1.5)}</span><span class="tx">{t}<i>{s}</i></span></div>'
                      for i, t, s in (("vault", "은빛 궁전의 밤 · 외전", "1장까지 · 어제"), ("scroll", "에일라 왕국 연대기", "초고 B · 12월 3일"))) + '</div>')


def v_vault():
    n = (f'<div class="lqt vj-m-sun" data-tr="sun" style="{INK}"><div class="trL trA">{_lock("vj-m-sealcv")}</div><div class="trL trB">{_inside()}</div>'
         '<canvas class="lqo" aria-hidden="true"></canvas></div>')
    r = (f'<div class="vj-m-ra" style="position:absolute;inset:0;background:var(--v4-solid)">{_lock("vj-m-sealr")}</div>'
         f'<div class="vj-m-rb vj-m-hid" style="visibility:hidden">{_inside()}</div>')
    return duo("vault", n, r, "Ⓓ 기밀 서고 — 밀랍 봉인 → 검은 태양 (앱 값)",
               "앱 순서 그대로: 인증 → 봉인에 금이 가고 조각이 밀려남(1100) → 검은 태양 문(은 고리 + 바늘 72개)이 열림(900) → 안. 잠글 때: 문이 닫힘(650) → 봉인이 붓고 눌려 굳음(1500). "
               "밀랍 진홍은 사용자 결정 색. 인증 창은 생략.",
               [("open", "풀기 2000"), ("lock", "잠그기 2150")], dflt=700,
               r_sub="봉인은 끝 그림으로 바로 · 문 없이 바로 안 / 밖",
               spec=[S("앱", "봉인 풀기 1100 → 문 900 · 문 닫힘 650 → 봉인 1500(LibraryLists.kt 230–241)", True),
                     S("동작 줄이기(앱)", "봉인 = 끝 그림으로 바로(WaxSeal.kt 101–104) · 문은 부르지 않음(fx.live) → 같은 순간 안 / 밖이 바뀜", True),
                     S("깜빡임", '<span data-vj-flash="vault">재는 중</span>'),
                     S("큰 면 움직임", "봉인 = 176dp 원 안 · 검은 태양 = 화면 가운데에서 전체로 열림(900)"),
                     S("끝 그림", "갈라진 봉인 → 서고 안 / 굳은 봉인"),
                     S("다음 동작까지", "풀기 2000 · 잠그기 690(문이 닫히면 다른 화면으로 갈 수 있음) / 0"),
                     S("폴드8", "미측정 — 봉인 원 셰이더(끝나면 정지) + 2D 한 번")],
               rows=[("봉인 풀기 — 금 · 조각", "0–1100", "셰이더 안 단계"), ("검은 태양 열림", "1100–2000", "셰이더 안 단계"),
                     ("잠그기: 문 닫힘", "0–650", "셰이더 안 단계"), ("봉인 붓기 · 누름 · 굳음", "650–2150", "셰이더 안 단계")])


def _doc():
    t = top("은 식기 도난", small="위키 · 사건", lead="back", right=("vj_m_starf", "lock", "more")).replace('<span class="ib">', '<span class="ib" style="color:var(--vj-gold)">', 1)
    return (t + '<div class="vj-m-sc">'
            f'<div class="vj-m-dh"><span class="pt">{ic("event", 26, 1.2)}</span><div><b>은 식기 도난</b><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p></div></div>'
            '<div class="vj-m-ib"><i>때</i><span>에일라 력 1872 · 연회 다음 날 아침</span><i>장소</i><span><span class="lk">식기장</span> · 동쪽 회랑</span></div>'
            '<p class="vj-m-pp">연회가 끝난 다음 날 아침, 식기장에서 선왕의 은 식기 넷이 사라졌다. 자물쇠는 잠겨 있었고 열쇠는 집사의 허리춤에 있었다.</p>'
            '<p class="vj-m-pp">동쪽 회랑 바닥의 은빛 얼룩은 실버리움이었다.</p></div>')


def v_solve():
    t = toast("「은 식기 도난」을 보관했어요", "되돌리기", cls="vj-m-t")
    bnd = ('<div class="vj-m-band" aria-hidden="true"><div class="st6" data-st6="rib" data-bud="80000"><canvas aria-hidden="true"></canvas></div>'
           f'<div class="lqm6 vj-m-lq" data-mo="solve" style="{INK}"><i data-a="na" style="left:20%;top:50%;width:1px;height:1px"></i><i data-a="nb" style="left:80%;top:50%;width:1px;height:1px"></i>'
           '<canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    return duo("solve", _doc() + bnd + t, _doc() + t, "Ⓔ 위키 — 사건 문서 보관 = 금 리본 + 해결 줄기 (앱 값)",
               "앱 그대로: 사건 분류 문서를 ⋮ › 보관하면 문서 가운데 220dp 띠에 금 액체 리본이 감기고(1800) 띠 가운데 은 줄기 둘이 자라 맞붙음(900) → 띠가 사라짐(350). 띠를 누르면 바로 닫힘. "
               "보관 알림 · 「되돌리기」는 띠와 상관없이 바로(앱 Short 4초).",
               [("solve", "보관 2150")], dflt=1000, r_sub="띠 없이 알림만(앱이 부르지 않음)",
               spec=[S("앱", "띠 머묾 1800 + 사라짐 350 강조 가속 · 해결 줄기 900 · 누르면 175로 닫힘(Solved.kt 32–67)", True),
                     S("동작 줄이기(앱)", "부르지 않음(PageDetailScreen.kt 304: 사건 && fx.live) → 알림만", True),
                     S("깜빡임", '<span data-vj-flash="solve">재는 중</span>'),
                     S("큰 면 움직임", "220dp 띠(화면 높이의 약 1/4) 안에서 리본이 1.8초 감김 — 문서 가운데를 가림"),
                     S("끝 그림", "띠가 사라지고 문서 · 알림"),
                     S("다음 동작까지", "0 — 알림 「되돌리기」는 바로(띠는 덧그림, 띠 자리 누름 = 닫기)"),
                     S("폴드8", "미측정 — 3D 레이마칭 띠, 무대 예산 30만 px")],
               rows=[("띠 나타남", "0–120", "선형"), ("해결 — 은 줄기 둘이 맞붙음", "0–900", "강조 감속"), ("금 리본 감김(3D)", "0–1800", "강조 감속"),
                     ("띠 사라짐", "1800–2150", "강조 가속"), ("알림", "0–150", "≈ 근사")])


def v_link():
    a = '<div class="vj-m-nd" style="left:14px;top:176px" data-n="a"><small>인물</small><b>에드먼드 그레이</b>연회장 집사</div>'
    b = '<div class="vj-m-nd" style="left:158px;top:318px" data-n="b"><small>장소</small><b>식기장</b>은 식기 보관장</div>'
    base = top("추리 보드", small="은빛 궁전의 밤", right=("list",)) + a + b + '<i class="vj-m-ln" aria-hidden="true"></i>'
    mo = f'<div class="lqm6 vj-m-lq" data-mo="link" style="inset:0;{INK}"><i data-a="na"></i><i data-a="nb"></i><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return duo("link", base + mo, base, "Ⓕ 추리 보드 — 연결 은 줄 900 (앱 값)",
               "앱 그대로: 두 카드를 이으면 앞 카드에서 은 줄이 뻗어 뒤 카드에 닿고(강조 감속) 방울이 줄을 따라 건너감. 끝 문턱 .7(630)에 보드의 진짜 연결선이 보이고 선 이름 창이 열린다(창은 그리지 않음). "
               "카드 모양은 추리 보드 화면 모듈 몫 — 여기선 자리만.",
               [("play", "잇기 900")], dflt=400, r_sub="은 줄 없이 연결선이 바로 보이고 선 이름 창이 바로 열림",
               spec=[S("앱", "900(Moments.kt LINK) · done .7 = 630에 선 · 이름 창(NodesScreen.kt 197–201)", True),
                     S("동작 줄이기(앱)", "부르지 않음(NodesScreen.kt 303: fx.live) → 선 이름 창 바로", True),
                     S("깜빡임", '<span data-vj-flash="link">재는 중</span>'),
                     S("큰 면 움직임", "없음 — 두 카드 사이 줄 둘레만"),
                     S("끝 그림", "보드 연결선 + 선 이름 창"),
                     S("다음 동작까지", "630 / 0"),
                     S("폴드8", "미측정 — 줄 둘레만 그리는 작은 2D")],
               rows=[("은 줄이 앞 카드에서 자라 닿음", "0–495", "강조 감속"), ("방울이 줄을 따라 건너감", "450–900", "강조 감속"), ("done — 연결선 · 이름 창", "630", "즉시")])


def _notes():
    rows = (f'<div class="vj-m-nr"><span class="ico" data-badge>{ic("vj_m_memo", 20, 1.5)}</span><span class="tx"><b>회랑 창틀의 얼룩</b><i>창틀까지 길게 끌린 은빛 자국 — 실버리움?</i></span></div>'
            f'<div class="vj-m-nr"><span class="ico">{ic("vj_m_hub", 20, 1.5)}</span><span class="tx"><b>열쇠의 행방</b><i>노드 4</i></span></div>'
            f'<div class="vj-m-nr"><span class="ico">{ic("vj_m_memo", 20, 1.5)}</span><span class="tx"><b>집사의 증언</b><i>열쇠는 밤새 허리춤에 있었다고 함</i></span></div>')
    wb = f'<div class="vj-m-wb"><span>단서 적기…</span><i>{ic("vj_m_hub", 20, 1.5)}</i></div>'
    return top("조사 수첩", small="CIVILIGHT") + f'<div class="vj-m-sc" style="padding-top:6px">{rows}</div>' + wb


def v_clue():
    mo = f'<div class="lqm6 vj-m-lq" data-mo="clue" style="inset:0;{INK}"><i data-a="badge"></i><canvas class="lqo" aria-hidden="true"></canvas></div>'
    return duo("clue", _notes() + mo, _notes(), "Ⓖ 조사 수첩 — 새 단서 700 (앱 값)",
               "앱 그대로: 공유받거나 새로 적은 단서가 목록에 처음 보이면 오른쪽 밖에서 은 방울이 미끄러져 와 그 단서 아이콘 자리에 내려앉음(감쇠 진동), 작은 방울 둘이 뒤따름. "
               "단서 이름 · 내용은 예시.",
               [("play", "새 단서 700")], dflt=260, r_sub="효과 없이 목록 그대로",
               spec=[S("앱", "700(Moments.kt CLUE) · 조사 수첩이 맨 위일 때 한 번(Notes.kt 174–186)", True),
                     S("동작 줄이기(앱)", "부르지 않음(Notes.kt 182: fx.live) — 목록만", True),
                     S("깜빡임", '<span data-vj-flash="clue">재는 중</span>'),
                     S("큰 면 움직임", "없음 — 한 줄 높이 안"),
                     S("끝 그림", "목록(효과 층 사라짐)"),
                     S("다음 동작까지", "0"),
                     S("폴드8", "미측정 — 작은 2D")],
               rows=[("방울이 오른쪽 밖 → 아이콘(감쇠)", "0–700", "1 − e^(−7.5t)·cos(6.5t)"), ("작은 방울 둘", "84–483", "강조 감속")])


# ── 효과 표 ──
FXT = [
    ("모래시계 무대 · 현상 액자", "사무소", "늘 · 누름 320/340", "home", "화면 거의 전체 · 느리게 늘(앱 무대)", "멈춘 그림", "0", "<b>실측</b> 0.67 → 60 · 1.34 → 약 40 · 2.0 → 19fps(커버)"),
    ("녹는 전환", "사무소 「열기」 · 돌아오기", "1800 / 1500", "melt", "화면 전체를 덮음", "바로 개요", "1800(누르면 빨라짐)", "미측정"),
    ("장 넘기기 물결", "원고 장 → 장", "960 / 700", "wave", "화면 전체를 덮었다 걷힘", "바로 다음 장", "960", "미측정"),
    ("수은 막", "패널 같은 높이 이동", "760 / 570", "sweep", "화면 폭 띠가 한 번 지나감", "바로", "760", "미측정"),
    ("저장 물결", "원고 저장 끝", "900", "save", "없음(위 막대 안)", "「저장됨」만", "0", "미측정"),
    ("밀랍 봉인 · 검은 태양", "기밀 서고", "1100 + 900 · 650 + 1500", "vault", "원 176dp · 문은 전체로 열림", "봉인 끝 그림 · 문 없음", "2000 · 690", "미측정"),
    ("금 리본 · 해결 줄기", "위키 사건 문서 보관", "1800 + 350 · 900", "solve", "220dp 띠", "부르지 않음(알림만)", "0", "미측정"),
    ("연결 은 줄", "추리 보드 연결", "900", "link", "없음", "부르지 않음(이름 창 바로)", "630", "미측정"),
    ("새 단서", "조사 수첩", "700", "clue", "없음", "부르지 않음", "0", "미측정"),
    ("스플래시", "앱 시작", "1600 + 350", "splash", "화면 가운데 글자 · 끝 350은 전체 투명도", "장면 없음", "1950", "미측정"),
]


def fx_table():
    h = "<tr><th>효과</th><th>쓰는 곳</th><th>길이 ms</th><th>깜빡임(잰 값)</th><th>큰 면 움직임</th><th>동작 줄이기(앱)</th><th>다음 동작까지</th><th>폴드8</th></tr>"
    return ('<table class="v4-t">' + h + "".join(
        f'<tr><td>{a}</td><td>{b}</td><td class="ms">{c}</td><td><span data-vj-flash="{k}">재는 중</span></td><td>{e}</td><td>{f}</td><td>{g}</td><td>{p}</td></tr>'
        for a, b, c, k, e, f, g, p in FXT) + "</table>")


VX_NOTES = ('<div class="vj-m-ref"><h3>효과마다 — 깜빡임 · 큰 면 · 끝 그림 · 기다림 · 폴드8</h3>' + fx_table()
            + '<ul><li><b>깜빡임을 잰 방법.</b> 각 효과의 「보통」 칸 효과 층(셰이더 원본 캔버스)을 바탕색 위에 합성해, 시계를 1/60초씩 넘기며 한 장씩 멈춰 그렸다(무대의 늘 움직임도 같은 시계). '
              'WCAG 2.3.1 — 1초 안에 서로 반대인 상대 휘도 변화(0.1 이상, 어두운 쪽 0.80 미만) 한 쌍을 1회로 세어 3회를 넘는지. '
              '면은 화면의 약 5%(가로 1/4 × 세로 1/5) 칸을 옮겨 가며 칸 평균으로 셌다 — 30cm 거리 0.006 sr ≈ 5.4cm² ≈ 커버 화면의 약 5%. '
              '「반짝인 점」 = 픽셀 하나 단위로 초당 3회를 넘은 면적(가장자리 · 은빛 반사). 브라우저 셰이더 값이고 폴드8 화면 값이 아니다. 글 · 단추(HTML)는 셈에 넣지 않았다. 스플래시 말고는 어둡게에서만 쟀다(밝게는 미측정).</li>'
              '<li><b>폴드8.</b> 잰 값은 커버 화면 홈 무대 하나뿐(StageLadder.kt 21). 나머지는 「미측정」 — 이 페이지의 속도는 기기 값이 아니다.</li>'
              '<li><b>J가 바꾼 것 없음.</b> 효과 · 길이 · 쓰는 곳 · 동작 줄이기 처리 모두 앱 그대로. J 화면(글 115% · 48dp · 대비)이 효과 아래에 깔릴 뿐이다.</li>'
              '<li><b>이 칸들은</b> 같은 페이지의 다른 모듈 단추(data-lq2)가 건드리지 못하게 진행값을 이 모듈만 바꾼다.</li></ul></div>'
            + "<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
              "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")


# ═════════════════════════ JS ═════════════════════════
JS = r"""
(() => {
  const MARKL = __MARKL__, FOCUS = __FOCUS__, FLASH = __FLASH__;
  const $ = (r, s) => r && r.querySelector(s), $$ = (r, s) => r ? [...r.querySelectorAll(s)] : [];
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, t) => a + (b - a) * t;
  const bez = (x1, y1, x2, y2) => (x) => { x = cl(x); let lo = 0, hi = 1, t = .5; for (let i = 0; i < 28; i++) { t = (lo + hi) / 2; const bx = 3 * (1 - t) * (1 - t) * t * x1 + 3 * (1 - t) * t * t * x2 + t * t * t; if (bx < x) lo = t; else hi = t; }
    return 3 * (1 - t) * (1 - t) * t * y1 + 3 * (1 - t) * t * t * y2 + t * t * t; };
  const E = { emd: bez(.05, .7, .1, 1), ema: bez(.3, 0, .8, .15), std: bez(.2, 0, 0, 1), fos: bez(.4, 0, .2, 1), los: bez(0, 0, .2, 1) };
  const pageRm = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  // ── 앱 셰이더(LQ2 · GLX) — 내 보기만 ──
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.vj-m-kick-none', null); };
  const pin = (v) => { if (!v || v.__vjm) return; let fz = v.freeze ?? 0; Object.defineProperty(v, 'freeze', { configurable: true, get() { return fz; }, set(x) { if (v.__vjmOwn) fz = x; } }); v.__vjm = 1; };
  const at = (cv, t) => { const v = viewOf(cv); if (!v) return false; pin(v); v.__vjmOwn = 1; v.freeze = t; v.__vjmOwn = 0; v.an = {}; v.dirty = true; kick(); return true; };
  const tapAt = (col, n, ms, t0) => { const el = $(col, `.vj-m-tap[data-n="${n}"]`); if (!el) return; const u = (ms - t0) / 260; el.style.opacity = (u < 0 || u > 1) ? 0 : (u < .25 ? u / .25 : u > .75 ? (1 - u) / .25 : 1).toFixed(3); el.style.transform = `scale(${(.7 + .3 * cl(u / .25)).toFixed(3)})`; };
  const vis = (el, on) => { if (el) el.style.visibility = on ? 'visible' : 'hidden'; };
  const VX = {};

  // ═════ 스플래시 ═════
  const spAt = (root, ms, R) => {
    const spl = $(root, '.vj-m-spl'), sys = $(root, '.vj-m-sys');
    if (R) { if (spl) vis(spl, false); if (sys) sys.style.opacity = ms > 0 ? 0 : 1; return; }
    const cv = $(spl, 'canvas.lqo'); at(cv, cl(ms / 1600)); sys.style.opacity = 0;
    spl.style.opacity = (1 - sg(ms, 1600, 1950)).toFixed(3); vis(spl, ms < 1950);
  };
  const SP = { len: { play: 1950 }, seek(col, a, ms, R) { spAt(col, ms, R); } };
  VX.sp = SP; VX.spl = SP; VX.spf = SP;

  // ═════ M1 시트 ═════
  VX.sheet = { len: { open: 300, close: 300 },
    seek(col, a, ms, R) { const dim = $(col, '.vj-m-dim'), sh = $(col, '.vj-m-sheet'), fld = $(col, '[data-f=t]'), cur = $(fld, '.cur');
      tapAt(col, 'a', ms, a === 'open' ? 0 : -999); tapAt(col, 'b', ms, a === 'close' ? 0 : -999);
      const p = a === 'open' ? E.fos(sg(ms, 0, 300)) : 1 - E.fos(sg(ms, 0, 300));
      dim.style.opacity = p.toFixed(3); sh.style.transform = `translateY(${(100 * (1 - p)).toFixed(2)}%)`; vis(sh, p > 0.001);
      const on = a === 'open' && ms >= 120; fld.classList.toggle('on', on); cur.style.opacity = on ? 1 : 0; } };

  // ═════ M2 메뉴 · M3 보관 ═════
  const menuAt = (col, op, sc) => { const m = $(col, '.vj-m-menu'); m.style.opacity = op.toFixed(3); m.style.transform = `scale(${sc.toFixed(3)})`; vis(m, op > .001); };
  const menuOpen = (ms) => ({ op: sg(ms, 0, 30), sc: .8 + .2 * E.los(sg(ms, 0, 120)) });
  VX.menu = { len: { open: 120, close: 75 },
    seek(col, a, ms) { tapAt(col, 'a', ms, a === 'open' ? 0 : -999);
      if (a === 'open') { const o = menuOpen(ms); menuAt(col, ms > 0 ? o.op : 0, o.sc); } else menuAt(col, 1 - sg(ms, 0, 75), 1); } };
  const books = (col, on) => { const b0 = $(col, '.vj-m-bk[data-b="1"]'); vis(b0, !on); b0.style.position = on ? 'absolute' : '';
    $(col, '[data-c=act]').textContent = on ? 2 : 3; $(col, '[data-c=arc]').textContent = on ? 2 : 1; $(col, '[data-c=arc2]').textContent = on ? 2 : 1; };
  const toastAt = (col, p, out) => { const t = $(col, '.vj-m-t'); const o = out ? 1 - sg(p, 0, 1) : sg(p, 0, 1); t.style.opacity = o.toFixed(3);
    const fab = $(col, '.vj-m-fab'); if (fab) fab.style.transform = o > .001 ? `translateY(-${t.offsetHeight + 4}px)` : 'none';
    t.style.transform = out ? 'none' : `scale(${(.8 + .2 * E.fos(sg(p, 0, 1))).toFixed(3)})`; vis(t, o > .001); };
  VX.arch = { len: { arc: 900, undo: 300 },
    seek(col, a, ms, R) {
      if (a === 'arc') { tapAt(col, 'a', ms, 0); tapAt(col, 'b', ms, 450); tapAt(col, 'c', ms, -999);
        if (ms < 450) { const o = menuOpen(ms); menuAt(col, ms > 0 ? o.op : 0, o.sc); } else menuAt(col, 1 - sg(ms, 450, 525), 1);
        $(col, '[data-mi=arc]').style.background = ms >= 430 && ms < 525 ? 'rgba(128,128,128,.16)' : '';
        books(col, ms >= 450); toastAt(col, ms < 460 ? -1 : (ms - 460) / 150, false);
      } else { tapAt(col, 'a', ms, -999); tapAt(col, 'b', ms, -999); tapAt(col, 'c', ms, 0); menuAt(col, 0, 1); books(col, ms <= 0); toastAt(col, ms / 75, true); } } };

  // ═════ M4 확인 창 ═════
  VX.dlg = { len: { open: 150, close: 150 },
    seek(col, a, ms) { const dim = $(col, '.vj-m-dim'), d = $(col, '.vj-m-dlg'); tapAt(col, 'b', ms, a === 'close' ? 0 : -999);
      const p = a === 'open' ? E.fos(sg(ms, 0, 150)) : 1 - E.fos(sg(ms, 0, 150));
      dim.style.opacity = p.toFixed(3); d.style.opacity = p.toFixed(3); d.style.transform = `scale(${(.95 + .05 * p).toFixed(4)})`; vis(d, p > .001); } };

  // ═════ M5 화면 이동 ═════
  VX.nav = { len: { fwd: 300, back: 300 },
    seek(col, a, ms) { const A = $(col, '.vj-m-nva'), B = $(col, '.vj-m-nvb'); tapAt(col, 'a', ms, a === 'fwd' ? 0 : -999); tapAt(col, 'b', ms, a === 'back' ? 0 : -999);
      if (a === 'fwd') { const s = E.emd(sg(ms, 0, 300)); B.style.zIndex = 2; A.style.zIndex = 1;
        B.style.transform = `translateX(${(12.5 * (1 - s)).toFixed(2)}%)`; B.style.opacity = E.fos(sg(ms, 0, 300)).toFixed(3); vis(B, ms > 0);
        A.style.transform = 'none'; A.style.opacity = (1 - E.fos(sg(ms, 0, 150))).toFixed(3); vis(A, ms < 150); }
      else { const s = E.ema(sg(ms, 0, 200)); B.style.zIndex = 2; A.style.zIndex = 1;
        B.style.transform = `translateX(${(12.5 * s).toFixed(2)}%)`; B.style.opacity = (1 - E.fos(sg(ms, 0, 200))).toFixed(3); vis(B, ms < 200);
        A.style.transform = 'none'; A.style.opacity = E.fos(sg(ms, 0, 300)).toFixed(3); vis(A, true); } } };

  // ═════ M6 포커스 고리 ═════
  const ringAt = (col, i) => {
    const r = $(col, '.vj-m-ring'), scr = $(col, '.scr'), lab = $(col, '.vj-m-fl'); if (!r || !scr) return;
    const el = $(col, `[data-fk="${FOCUS[(i + FOCUS.length) % FOCUS.length]}"]`); if (!el) return;
    const s = scr.getBoundingClientRect(), b = el.getBoundingClientRect(), k = scr.offsetWidth / (s.width || 1), g = 4;
    const x = (b.left - s.left) * k - g, y = (b.top - s.top) * k - g, w = b.width * k + 2 * g, h = b.height * k + 2 * g;
    r.style.cssText = `display:block;left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${w.toFixed(1)}px;height:${h.toFixed(1)}px`;
    if (el.classList.contains('v4-pill')) { r.classList.remove('box'); const c = 11 + g * .55, y0 = 1, y1 = h - 1, m = h / 2;
      r.innerHTML = `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" aria-hidden="true"><polygon points="${c},${y0} ${w - c},${y0} ${w - 1},${m} ${w - c},${y1} ${c},${y1} 1,${m}"/></svg>`; }
    else { r.classList.add('box'); r.innerHTML = ''; }
    const f = col.closest('[data-vjx]'); if (f && col.dataset.col === 'n') say(f, `포커스 ${((i % FOCUS.length) + FOCUS.length) % FOCUS.length + 1} / ${FOCUS.length} — ${el.textContent.trim().replace(/\s+/g, ' ').slice(0, 24) || '아이콘'}`);
  };
  VX.focus = { len: { show: 1 }, seek(col, a, ms) { const f = col.closest('[data-vjx]'); ringAt(col, +(f.dataset.fi || 0)); } };

  // ═════ Ⓐ 사무소 ═════
  const flipSet = (st, x) => { if (!st) return; const cc = $(st, 'canvas.cardcv'); st.dataset.flip = x.toFixed(3); if (cc) { cc.style.display = x > .68 ? 'block' : 'none'; cc.style.opacity = 1; }   // 앱 HomeMelt.kt 145–147: 굳기(.68–1)부터 카드를 그대로 그림(페이드 없음)
    $$(st, 'canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); };
  VX.home = { len: { toFr: 1000, toHg: 800, nudge: 320, open: 1800, close: 1500 },
    seek(col, a, ms, R, playing) { const f = col.closest('[data-vjx]');
      if (R) { const st = $(col, '.vj-m-rst .lqst'), ov = $(col, '.vj-m-rov');
        if (a === 'toFr' || a === 'toHg') { f.dataset.view = a; flipSet(st, a === 'toFr' ? 1 : 0); }
        vis(ov, (a === 'open' && ms > 0) || (a === 'close' && ms <= 0)); return; }
      const cv = $(col, '.lqt > canvas.lqo'), st = $(col, '.trA .lqst'); tapAt(col, 'a', ms, a === 'open' ? 0 : -999);
      if (a === 'open' || a === 'close') { const p = a === 'open' ? ms / 1800 : 1 - ms / 1500; at(cv, cl(p)); }
      if (a === 'toHg' || a === 'toFr') { at(cv, 0); flipSet(st, a === 'toHg' ? 1 - cl(ms / 800) : cl(ms / 1000)); }
      if (a === 'nudge') { at(cv, 0); if (ms <= 0 || !playing) return; if (!st.__vjn) { st.__vjn = 1; st.dataset.nudge = performance.now(); $$(st, 'canvas').forEach((c) => { const v = viewOf(c); if (v) v.dirty = true; }); kick(); } }
    },
    pre(f, a) { const st = $(f, '[data-col=n] .trA .lqst'); if (st) st.__vjn = 0; } };

  // ═════ Ⓑ 물결 · 수은 막 ═════
  const rSwap = (col, show) => ['.vj-m-ra', '.vj-m-rb', '.vj-m-rc', '.vj-m-rd'].forEach((s) => vis($(col, s), s === show));
  VX.wave = { len: { wave: 960, waveb: 700, sweep: 760 },
    seek(col, a, ms, R) {
      if (R) { rSwap(col, a === 'sweep' ? (ms > 0 ? '.vj-m-rd' : '.vj-m-rc') : a === 'wave' ? (ms > 0 ? '.vj-m-rb' : '.vj-m-ra') : (ms > 0 ? '.vj-m-ra' : '.vj-m-rb')); return; }
      const w = $(col, '.vj-m-wv'), s = $(col, '.vj-m-sw');
      if (a === 'sweep') { w.classList.add('vj-m-off'); s.classList.remove('vj-m-off'); at($(s, ':scope>canvas.lqo'), cl(ms / 760)); }
      else { s.classList.add('vj-m-off'); w.classList.remove('vj-m-off'); at($(w, ':scope>canvas.lqo'), a === 'wave' ? cl(ms / 960) : 1 - cl(ms / 700)); } } };

  // ═════ Ⓒ 저장 물결 ═════
  const placeLine = (col) => { const host = $(col, '.vj-m-svm'), sv = $(col, '.vj-m-sv'), i = $(host, '[data-a=line]'); if (!host || !sv) return;
    const r0 = host.getBoundingClientRect(), r = sv.getBoundingClientRect(), k = host.offsetWidth / (r0.width || 1);
    i.style.cssText = `left:${(r.left - r0.left) * k + 4}px;top:${(r.bottom - r0.top) * k + 1}px;width:${Math.max(8, r.width * k - 8)}px;height:2px`; };
  VX.save = { len: { play: 900 },
    seek(col, a, ms, R) { const sv = $(col, '.vj-m-sv');
      if (R) { sv.classList.toggle('on', ms > 0); return; }
      const cv = $(col, '.vj-m-svm canvas.lqo'); sv.classList.toggle('on', ms > 0); placeLine(col); at(cv, cl(ms / 900)); cv.style.opacity = ms > 0 && ms < 900 ? 1 : 0; } };

  // ═════ Ⓓ 기밀 서고 ═════
  const drawSeal = (cv, t, b) => {
    if (typeof GLX === 'undefined' || !GLX || GLX.lost || !cv) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return false;
    const lt = !!cv.closest('.ph.lt'), d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(MARKL), uMet: .06, uPaper: GLX.lin(lt ? '#f9f9f9' : '#111111'), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); return true; };
  VX.vault = { len: { open: 2000, lock: 2150 },
    seek(col, a, ms, R) {
      if (R) { const inside = a === 'open' ? ms > 0 : ms <= 0; rSwap(col, inside ? '.vj-m-rb' : '.vj-m-ra'); drawSeal($(col, 'canvas.vj-m-sealr'), 1, a === 'open' && ms > 0 ? 1 : 0); return; }
      const sc = $(col, 'canvas.vj-m-sealcv'), cv = $(col, '.lqt.vj-m-sun > canvas.lqo');
      if (a === 'open') { drawSeal(sc, 1, cl(ms / 1100)); at(cv, sg(ms, 1100, 2000)); }
      else { at(cv, 1 - sg(ms, 0, 650)); drawSeal(sc, ms < 650 ? 0 : sg(ms, 650, 2150), 0); } } };

  // ═════ Ⓔ 사건 해결 ═════
  VX.solve = { len: { solve: 2150 },
    seek(col, a, ms, R, playing) { const sn = $(col, '.vj-m-t'); const o = E.fos(sg(ms, 0, 150)); sn.style.opacity = o.toFixed(3); sn.style.transform = `scale(${(.8 + .2 * o).toFixed(3)})`; vis(sn, ms > 0);
      if (R) return;
      const band = $(col, '.vj-m-band'), cv = $(col, '.lqm6[data-mo=solve] canvas.lqo');
      band.style.opacity = (sg(ms, 0, 120) * (1 - E.ema(sg(ms, 1800, 2150)))).toFixed(3);
      const v = viewOf($(col, '.st6 canvas')); if (v) { v.still = !playing; v.an = { m: { t0: performance.now() - Math.min(ms, 1800), dur: 1800 } }; v.dirty = true; kick(); }
      at(cv, sg(ms, 0, 900)); } };

  // ═════ Ⓕ 연결 ═════
  const linkInit = (col) => { const a = $(col, '.vj-m-nd[data-n=a]'), b = $(col, '.vj-m-nd[data-n=b]'), ln = $(col, '.vj-m-ln'), m = $(col, '.lqm6[data-mo=link]'); if (!a || !b) return;
    const x1 = a.offsetLeft + a.offsetWidth, y1 = a.offsetTop + a.offsetHeight / 2, x2 = b.offsetLeft, y2 = b.offsetTop + b.offsetHeight / 2;
    ln.style.left = x1 + 'px'; ln.style.top = y1 + 'px'; ln.style.width = Math.hypot(x2 - x1, y2 - y1) + 'px'; ln.style.transform = `rotate(${Math.atan2(y2 - y1, x2 - x1)}rad)`;
    if (m) { $(m, '[data-a=na]').setAttribute('style', `left:${a.offsetLeft}px;top:${a.offsetTop}px;width:${a.offsetWidth}px;height:${a.offsetHeight}px`);
      $(m, '[data-a=nb]').setAttribute('style', `left:${b.offsetLeft}px;top:${b.offsetTop}px;width:${b.offsetWidth}px;height:${b.offsetHeight}px`); } };
  VX.link = { len: { play: 900 },
    seek(col, a, ms, R) { linkInit(col); const ln = $(col, '.vj-m-ln');
      if (R) { ln.style.opacity = ms > 0 ? 1 : 0; return; }
      const cv = $(col, '.lqm6[data-mo=link] canvas.lqo'); at(cv, cl(ms / 900)); cv.style.opacity = ms > 0 && ms < 900 ? 1 : 0; ln.style.opacity = ms >= 630 ? 1 : 0; } };

  // ═════ Ⓖ 새 단서 ═════
  VX.clue = { len: { play: 700 },
    seek(col, a, ms, R) { if (R) return; const m = $(col, '.lqm6[data-mo=clue]'), bd = $(col, '[data-badge]'), i = $(m, '[data-a=badge]');
      const r0 = m.getBoundingClientRect(), r = bd.getBoundingClientRect(), k = m.offsetWidth / (r0.width || 1);
      i.style.cssText = `left:${(r.left - r0.left) * k}px;top:${(r.top - r0.top) * k}px;width:${r.width * k}px;height:${r.height * k}px`;
      const cv = $(m, 'canvas.lqo'); at(cv, cl(ms / 700)); cv.style.opacity = ms > 0 && ms < 700 ? 1 : 0; } };

  // ═════ 공통 — 두 칸을 함께 ═════
  const RAF = new WeakMap();
  const cols = (f) => [$(f, '[data-col=n]'), $(f, '[data-col=r]')];
  const lenOf = (f, a) => { const X = VX[f.dataset.vjx]; return X.len[a] ?? X.len[Object.keys(X.len)[0]]; };
  const setOut = (f, t, max) => { const r = $(f, '[data-vjx-scrub]'), o = $(f, '.vj-m-scr output'); if (r) { if (max != null) r.max = Math.max(1, Math.round(max)); r.value = Math.round(t); } if (o) o.textContent = Math.round(t) + 'ms'; };
  const say = (f, t) => { const el = $(f, '.vj-m-say'); if (el) el.textContent = t; };
  const seekBoth = (f, a, t, playing) => { const X = VX[f.dataset.vjx], [n, r] = cols(f), len = lenOf(f, a);
    X.seek(n, a, t, false, playing); X.seek(r, a, t > 0 ? len : 0, true, false); };
  const run = (f, a) => {
    const X = VX[f.dataset.vjx]; if (!X) return; a = a || f.dataset.act || f.dataset.act0; f.dataset.act = a; const ms = lenOf(f, a);
    cancelAnimationFrame(RAF.get(f)); if (X.pre) X.pre(f, a); setOut(f, 0, ms);
    const lab = $(f, `[data-vjx-run="${a}"]`)?.textContent || a;
    if (pageRm()) { seekBoth(f, a, ms, false); setOut(f, ms); say(f, `${lab} — 이 페이지 「동작 줄이기」가 켜져 있어 끝 그림만(시간 끌기로 볼 수 있음). 오른쪽 칸은 앱처럼 0ms`); return; }
    say(f, `${lab} — 보통 ${ms}ms · 동작 줄이기 0ms`);
    seekBoth(f, a, 0.001, true);
    const t0 = performance.now();
    const tick = (now) => { const t = Math.min(ms, now - t0); X.seek(cols(f)[0], a, t, false, t < ms); setOut(f, t); if (t < ms) RAF.set(f, requestAnimationFrame(tick)); };
    RAF.set(f, requestAnimationFrame(tick));
  };
  const refresh = (f) => { const X = VX[f.dataset.vjx], a = f.dataset.act || f.dataset.act0, v = +$(f, '[data-vjx-scrub]').value;
    $$(f, 'canvas').forEach((c) => { const vv = viewOf(c); if (vv) vv.dirty = true; }); kick(); setTimeout(() => seekBoth(f, a, v, false), 40); };
  const setLight = (f, on) => { $$(f, '.ph').forEach((p) => { p.classList.toggle('lt', on); p.classList.toggle('dk', !on); });
    $$(f, '.vj-m-lq, .vj-m-spl, .lqt').forEach((h) => { if (h.closest('.vj-m-home, .trA[style*="#111111"], .vj-m-band')) return; h.style.setProperty('--bg', on ? '#F9F9F9' : '#111111'); }); refresh(f); };
  document.addEventListener('click', (e) => {
    const r = e.target.closest('[data-vjx-run]'); if (r) { const f = r.closest('[data-vjx]'); if (f.dataset.vjx === 'focus') { f.dataset.fi = 0; cols(f).forEach((c) => ringAt(c, 0)); f.focus({ preventScroll: true }); return; } run(f, r.dataset.vjxRun); return; }
    const lt = e.target.closest('[data-vjx-lt]'); if (lt) { const f = lt.closest('[data-vjx]'); const on = lt.getAttribute('aria-pressed') !== 'true'; lt.setAttribute('aria-pressed', on); setLight(f, on); return; }
    const fs = e.target.closest('[data-vjx-fs]'); if (fs) { const f = fs.closest('[data-vjx]'); const on = fs.getAttribute('aria-pressed') !== 'true'; fs.setAttribute('aria-pressed', on); f.classList.toggle('fs', on); refresh(f); return; }
    const fk = e.target.closest('[data-vjf]'); if (fk) { const f = fk.closest('[data-vjx]'); f.dataset.fi = (+(f.dataset.fi || 0) + +fk.dataset.vjf + FOCUS.length) % FOCUS.length; cols(f).forEach((c) => ringAt(c, +f.dataset.fi)); return; }
  });
  document.addEventListener('keydown', (e) => { if (e.key !== 'Tab') return; const f = e.target.closest && e.target.closest('figure[data-vjx="focus"]'); if (!f || e.target !== f) return;
    e.preventDefault(); f.dataset.fi = (+(f.dataset.fi || 0) + (e.shiftKey ? -1 : 1) + FOCUS.length) % FOCUS.length; cols(f).forEach((c) => ringAt(c, +f.dataset.fi)); });
  document.addEventListener('input', (e) => { const r = e.target.closest('[data-vjx-scrub]'); if (!r) return; const f = r.closest('[data-vjx]'), X = VX[f.dataset.vjx]; if (!X) return;
    const a = f.dataset.act || f.dataset.act0; f.dataset.act = a; r.max = lenOf(f, a); cancelAnimationFrame(RAF.get(f)); if (X.pre) X.pre(f, a); seekBoth(f, a, +r.value, false); setOut(f, +r.value); });
  // 깜빡임 잰 값(이 모듈 생성기가 적어 넣음)
  const fillFlash = () => $$(document, '[data-vj-flash]').forEach((el) => { const k = el.dataset.vjFlash, m = FLASH[k]; el.textContent = m || '미측정'; });
  // 처음 그림 = 효과가 보이는 시각(data-def). 내 보기는 모두 처음부터 묶는다.
  const initAll = () => {
    { const l = L(); if (l) l.views.filter((v) => v.el && v.el.closest('.vj-m')).forEach((v) => { pin(v); if (v.el.closest('.vj-m-still')) { v.still = true; v.dirty = true; } }); kick(); }
    $$(document, 'figure[data-vjx]').forEach((f) => { const X = VX[f.dataset.vjx]; if (!X) return; try {
      if (f.dataset.vjx === 'focus') { f.tabIndex = 0; f.setAttribute('aria-label', '포커스 고리 보기 — Tab / Shift+Tab'); }
      if (f.querySelector('[data-vjx-lt][aria-pressed=true]')) $$(f, '.vj-m-lq, .vj-m-spl').forEach((h) => h.style.setProperty('--bg', '#F9F9F9'));
      const a = f.dataset.act || f.dataset.act0, d = +f.dataset.def || 0; f.dataset.act = a; setOut(f, d, lenOf(f, a)); seekBoth(f, a, d, false); } catch (err) { console.warn('vj-m init', f.dataset.vjx, err); } });
    $$(document, '.vj-m-film .in[data-ms]').forEach((el) => { try { spAt(el, +el.dataset.ms, false); } catch (err) { console.warn('vj-m film', err); } });
    fillFlash();
  };
  // 셰이더가 처음 그려지기 전(컴파일 1–2초) 스플래시 칸이 빈 먹으로 남지 않게 — 끝 글자 정지 그림을 먼저, 그려지면 걷음
  const fbWatch = (n = 0) => { let left = 0; $$(document, '.vj-m-duo .vj-m-spl').forEach((h) => { const v = viewOf($(h, 'canvas.lqo'));
      if (v && v.drawn) h.classList.add('vj-m-drawn'); else { left++; const t = v ? (v.freeze ?? 0) : 0; h.style.setProperty('--sfb', t >= .6 ? 1 : 0); } });
    if (left) setTimeout(() => fbWatch(n + 1), n < 40 ? 150 : 400); };
  const wait = (n = 150) => { if (L() || n <= 0) { initAll(); fbWatch(); setTimeout(initAll, 600); return; } requestAnimationFrame(() => wait(n - 1)); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => wait()); else wait();
  window.__vjm = { VX, seekBoth, at, viewOf, cols };
})();
"""

# 깜빡임 잰 값 — 2026-12-21 이 페이지(브라우저 셰이더)에서 1/60초 간격으로 셈. 비어 있으면 「미측정」.
FLASH = {
    "splash": "없음 — 5% 칸 0회/초 · 화면 평균 왕복 0. 초당 3회 넘게 반짝인 점 0.18%(어둡게) · 0.61%(밝게)",
    "home": "보기 바꿈(설정 › 홈 보기에서 고를 때만) 2.5–3.5회/초 — 액자로 3번 모두 2.5, 모래시계로 3번 중 1번 3.5(녹기 시작 100–300ms). 기준 3 경계 — 정해 주실 것. 누르기 0 · 무대 2초 0",
    "melt": "2회/초(5% 칸) · 화면 평균은 한 방향으로 한 번",
    "wave": "2회/초(5% 칸) · 화면 평균 0.006 → 0.24 → 0.006 한 번",
    "sweep": "없음 — 0회/초",
    "save": "없음 — 0회/초",
    "vault": "없음 — 봉인 · 문 모두 0회/초",
    "solve": "없음 — 0회/초 · 반짝인 점 0.27%",
    "link": "없음 — 0회/초",
    "clue": "없음 — 0회/초",
}


def _js():
    return ("<script>" + JS.replace("__MARKL__", json.dumps(MARKL)).replace("__FOCUS__", json.dumps(FOCUS_ORDER))
            .replace("__FLASH__", json.dumps(FLASH, ensure_ascii=False)) + "</script>")


REVIEW = [
    ("사용성", "흐름 · 자리 · 글", "앱 그대로", "효과 · 길이 · 쓰는 곳 · 누르는 순서 바꾸지 않음. 서재 ⋮만 앱 28dp → 48dp(날짜 줄 오른쪽)"),
    ("사용성", "누르는 칸", "잰 값 48.1dp", "멈춘 그림에서 가장 작은 칸 48.1dp(메뉴 줄 · ⋮ · 단추 · 시트 · 확인 창). 열리는 중에만 잠깐 작음 — 메뉴 .8→1 크기라 첫 프레임 38.5dp, 확인 창 .95→1"),
    ("사용성", "글 크기", "잰 값", "가장 작은 글 12.7sp(작은 머리글 · 날짜) — 130%에서 16.5sp. 130%에서 말줄임 셋: 원고 위 막대 「사라진 은 식기」 · 위키 제목 「은 식기 도난」 · 조사 수첩 줄 「창틀까지 길게 끌린 은빛 자국」(앱 한 줄 규칙) — 정해 주실 것"),
    ("사용성", "동작 줄이기", "앱 그대로 — 즉시", "앱은 모든 효과를 부르지 않고 기본 전환도 0. 효과 안 「150 교차 페이드」는 닿지 않는 길(정해 주실 것)"),
    ("사용성", "기다림", "앱 값", "녹는 전환 1800 · 서고 풀기 2000 · 물결 960 · 수은 막 760 · 연결 630 · 그 밖 0. 동작 줄이기면 모두 0"),
    ("사용성", "깜빡임", "잰 값 — 하나가 경계", "홈 보기 바꿈 2.5–3.5회/초(설정에서 고를 때만, 앱 무대 그대로) · 녹는 전환 · 물결 2회/초 · 나머지 0. 어둡게만 잼(스플래시는 밝게도)"),
    ("사용성", "포커스", "J 새 그림", "2dp 고리 + 2dp 띄움, 대비 16 : 1 / 15 : 1. 옮겨 갈 때 움직임 없음"),
    ("난잡함", "새 움직임 · 늘 도는 장식", "없음", "사무소 무대의 느린 움직임은 앱 무대(동작 줄이기면 멈춤). 무대 2초 깜빡임 0"),
    ("난잡함", "광택 · 흐림 · 안개 · 먼지", "더한 것 없음", "은 반사 · 액자 보기의 먼지 일곱 점은 앱 무대 원본 그대로"),
]


def review_html():
    h = "<tr><th>갈래</th><th>항목</th><th>결과</th><th>비고</th></tr>"
    return ('<div class="vj-m-ref"><h3>보여 드리기 전 검토 — 이 모듈</h3><table class="v4-t">' + h
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in REVIEW) + "</table></div>")


SECTIONS = [
    {"id": "vj-splash", "nav": "스플래시", "title": "스플래시 — 앱 SilverSplash 그대로, 동작 줄이기 · 밝게 · 글꼴 130%",
     "lede": "J는 스플래시를 바꾸지 않는다. 셰이더 원본(1600) + 투명도 350 선형 = 1950, 강제 재생. 칸마다 왼쪽 「보통」 · 오른쪽 「동작 줄이기」(앱은 장면 없음). "
             "「다시」 · 「밝게」 · 「글꼴 130%」 · 시간 끌기(막대를 끌면 셰이더가 그 시각에 멈춤).",
     "items": [splash_duo("sp"), splash_duo("spl", light=True), splash_duo("spf", fs=True, dflt=1775), splash_film()],
     "notes": splash_notes()},
    {"id": "vj-motion", "nav": "모션", "title": "모션 — 앱 CvMotion 그대로, 「보통 | 동작 줄이기」 나란히",
     "lede": "J에는 새 움직임이 없다. 시트 · 메뉴 · 보관 → 알림 → 되돌리기 · 확인 창 · 화면 이동을 J 화면(글 115% · 48dp · 대비) 위에서 앱 길이로 돌리고, 오른쪽은 앱의 동작 줄이기(0ms). "
             "앱이 길이를 정하지 않은 M3 기본은 「근사」. 동그라미 = 손가락 자리(시안 표시).",
     "pre": tokens_html(),
     "items": [m_sheet(), m_menu(), m_arch(), m_dialog(), m_nav(), m_focus()],
     "notes": '<div class="vj-m-ref"><p><b>앱 흐름에서 바꾸지 않은 것</b> · 보관은 ⋮ 메뉴 → 알림 「되돌리기」(밀어서 지우기 없음), 시트 글 · 단추 · 포커스 시각(120), 위험 단추 자리 · 글, 뒤로 가기는 액체 전환 없음. '
              '<b>J가 바꾼 것</b> · 그림 크기(글 115% · 단추 · 칸 · ⋮ 48dp) · 대비(2단 · 3단 · 테) · 포커스 고리. 움직임 길이 · 곡선은 앱 그대로.</p></div>'},
    {"id": "vj-vfx", "nav": "효과 · VFX", "title": "효과 · VFX · 렌더링 — 앱 효과 원본 전부, 「보통 | 동작 줄이기」 나란히",
     "lede": "모래시계 무대 · 현상 액자 · 녹는 전환 · 물결 · 수은 막 · 저장 물결 · 밀랍 봉인 · 검은 태양 · 금 리본 · 연결 은 줄 · 새 단서를 셰이더 원본 그대로 돌린다. "
             "오른쪽 칸 = 앱이 동작 줄이기에서 실제로 보여 주는 그림(대부분 효과를 부르지 않음). 칸마다 깜빡임 · 큰 면 움직임 · 끝 그림 · 다음 동작까지 · 폴드8.",
     "items": [v_home(), v_wave(), v_save(), v_vault(), v_solve(), v_link(), v_clue()],
     "notes": VX_NOTES + review_html() + "__VJ_JS__"},
]


def _finish():
    for s in SECTIONS:
        if "__VJ_JS__" in s.get("notes", ""):
            s["notes"] = s["notes"].replace("__VJ_JS__", _js())


_finish()
