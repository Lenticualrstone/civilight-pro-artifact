"""3판 공통 부품 — 게임 실물 프레임에 있는 것만. 화면 모듈(v3_*.py)은 여기 것을 쓰고, 화면 배치만 더한다.

크기 하한(사용성 — 지금 앱과 같게): 휴대폰 틀은 380dp를 300px로 줄여 그린다(×0.79).
- 누르는 것: 높이 · 너비 38px 이상(= 48dp). 목록 줄 46px 이상(= 56~60dp).
- 본문 글 11px 이상(= 14sp), 보조 글 9px 이상(= 11sp). 제목 15px 이상.
- 쓰지 않는 것: 소품(장미창 외 장식 · 빛 원뿔 · 먼지 · 안개 · 막 · 밀랍 장식 · 리본 장식 · 핀 · 테이프), 늘 도는 움직임.
  앱에 이미 있는 효과(모래시계 · 현상 액자 · 녹는 전환 · 저장 물결 · 밀랍 봉인 · 금 리본 · 연결 은 줄)는 그 자리에만.
- 금은 두 군데: 안내 말풍선(가는 금 테 + 모서리 덩굴), 고른 것의 금 꺾쇠. 그 밖의 강조는 흰 알약(주 버튼).
게임 실물(allthings.how 단서판 갤러리 · YouTube C0hyZBXbsv4 메뉴 · Journey · 인물 화면)에서 가져온 문법:
- 먹 위 막대 + 새긴 네모 액자 아이콘 + 작은 글 위 세리프 제목 + 아래 점선 괘선
- 새긴 액자(모서리 깎인 네모 + 겹선) 단추 · 양 끝 뾰족한 알약 · 회백 종이(찢긴 가장자리 · 안쪽 겹테)
- 먹 판 패널(세리프 제목 + 회색 한 줄 + 가는 괘선 + 회백 종이 띠 목록) · 흰 테 사진 카드 · 남보라 네 갈래 별
- 큰 가는 세리프 숫자(Journey) · 괘선 사이 알림
"""
from base import ic, star4, use, torn_clip, IC

IC.setdefault("cards", '<rect x="4" y="6" width="11" height="14" rx="1"/><path d="M9 4h10a1 1 0 0 1 1 1v12"/><path d="M7 10h5M7 13h5"/>')
IC.setdefault("fit", '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>')
IC.setdefault("link", '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>')
IC.setdefault("branch", '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>')
IC.setdefault("sup", '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>')
IC.setdefault("trash", '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>')
IC.setdefault("open", '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>')
IC.setdefault("file", '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13l3-3 3 3M12 10v7"/>')
IC.setdefault("check", '<path d="M5 12l5 5 9-10"/>')
IC.setdefault("drag", '<circle cx="9" cy="6" r="1"/><circle cx="15" cy="6" r="1"/><circle cx="9" cy="12" r="1"/><circle cx="15" cy="12" r="1"/><circle cx="9" cy="18" r="1"/><circle cx="15" cy="18" r="1"/>')
IC.setdefault("kbd", '<rect x="3" y="6" width="18" height="11" rx="1"/><path d="M7 10h1M11 10h1M15 10h1M8 14h8M9 20l3 2 3-2"/>')

GOLD = "#b8a06a"
VIOLET = "#7b74d8"

CSS = r"""
/* ═════ 3판 공통 ═════ 2판의 깊이 바탕(결 · 빛 원뿔 · 비네팅)을 끈다 — 게임 판은 평평한 숯빛 */
.pf.v3 .ph{background:#141416!important;background-image:none!important;color:#e6e6e8}
.pf.v3 .ph::after{box-shadow:inset 0 0 0 1px rgba(255,255,255,.05)!important}
.pf.v3 .ph.lt{background:#e9e8e4!important;color:#1c1c20}
.pf.v3 .sbar{color:#cfcfd3}
.pf.v3 .ph.lt .sbar{color:#3a3a3f}
.v3-s{position:absolute;inset:0;font-family:var(--fs);-webkit-user-select:none;user-select:none;font-size:11px;line-height:1.45}
.v3-s button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}
.v3-s .v3-pill{padding:1px;background:var(--b)}

/* 위 막대 — 64dp = 50px */
.v3-top{position:absolute;left:0;right:0;top:24px;height:50px;background:#0d0d0f;display:flex;align-items:center;gap:6px;padding:0 6px 0 8px;z-index:3}
.v3-top::after{content:"";position:absolute;left:8px;right:8px;bottom:3px;border-bottom:1px dashed rgba(255,255,255,.22)}
.ph.lt .v3-top{background:#f4f3f0}.ph.lt .v3-top::after{border-color:rgba(0,0,0,.22)}
.v3-top .tt{line-height:1.2;flex:1;min-width:0;padding-left:2px}
.v3-top .tt small{display:block;font-size:9px;color:#8d8d94}
.v3-top .tt b{display:block;font:400 15px/1.25 var(--fsr);color:#ececee;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ph.lt .v3-top .tt b{color:#1c1c20}
.v3-top .ib{width:38px;height:38px;display:grid;place-items:center;color:#c9c9ce;flex:none}
.ph.lt .v3-top .ib{color:#3a3a40}
.v3-top .ib.on{color:#fff}.ph.lt .v3-top .ib.on{color:#000}
.v3-top .sv{font-size:9px;color:#8d8d94;flex:none;padding:0 4px}
.v3-top .wm{font:400 9px var(--fsr);letter-spacing:.32em;color:#a9a9b0}
.v3-top .v3-eng.lead{width:38px;height:38px;flex:none}

/* 새긴 액자(게임의 액자 단추 · 빈 칸) */
.v3-eng{position:relative;display:grid;place-items:center;color:#d6d6da;background:#131316;
  clip-path:polygon(3px 0,calc(100% - 3px) 0,100% 3px,100% calc(100% - 3px),calc(100% - 3px) 100%,3px 100%,0 calc(100% - 3px),0 3px);
  box-shadow:inset 0 0 0 1px #85858c,inset 0 0 0 3px #131316,inset 0 0 0 3.6px #45454b}
.ph.lt .v3-eng{background:#f4f3f0;color:#2a2a2f;box-shadow:inset 0 0 0 1px #6c6c73,inset 0 0 0 3px #f4f3f0,inset 0 0 0 3.6px #b9b8b2}
/* 액자 단추(아이콘 + 세리프 글) — FAB · 맞추기 같은 떠 있는 단추 */
.v3-fb{position:absolute;z-index:3;height:44px;display:flex!important;align-items:center;gap:8px;padding:0 16px 0 13px;font:400 12.5px var(--fsr);cursor:pointer;
  filter:drop-shadow(0 4px 8px rgba(0,0,0,.5))}
.v3-fb.sm{height:38px;font-size:11.5px;padding:0 12px 0 10px}
.ph.lt .v3-fb{filter:drop-shadow(0 3px 6px rgba(0,0,0,.15))}

/* 양 끝 뾰족한 알약 — 버튼 · 선택지 · 칩. 높이 38px */
.v3-pill{--b:#6e6e75;--f:#151518;--t:#e2e2e5;display:inline-block;background:var(--b);padding:1px;cursor:pointer;border:0;font:inherit;flex:none;
  clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.v3-pill>span{display:flex;align-items:center;justify-content:center;gap:5px;height:36px;background:var(--f);color:var(--t);font:400 12px/1 var(--fsr);padding:0 18px;white-space:nowrap;
  clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.v3-pill.pr{--b:#e4e3df;--f:#dcdbd7;--t:#17171a}
.v3-pill.on{--b:#d6d6da;--f:#2b2b30;--t:#f2f2f4}
.v3-pill.sm>span{height:32px;font-size:11px;padding:0 14px}
.v3-pill.danger{--t:#e7a0a0}
.ph.lt .v3-pill{--b:#77777e;--f:#f4f3f0;--t:#26262b}.ph.lt .v3-pill.pr{--b:#1c1c20;--f:#1c1c20;--t:#f4f3f0}
.ph.lt .v3-pill.on{--b:#1c1c20;--f:#dcdbd5;--t:#1c1c20}.ph.lt .v3-pill.danger{--t:#a33a3a}
.v3-pills{display:flex;gap:6px;flex-wrap:wrap}

/* 회백 종이(찢긴 가장자리 · 안쪽 겹테) */
.v3-c{position:absolute;cursor:pointer;filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.55)) drop-shadow(1px 4px 6px rgba(0,0,0,.35))}
.ph.lt .v3-c{filter:drop-shadow(0 1px 1px rgba(0,0,0,.18)) drop-shadow(1px 3px 5px rgba(0,0,0,.14))}
.v3-n{position:absolute;inset:0;background:linear-gradient(170deg,#d4d4d7,#c3c3c7);color:#26262b;padding:10px 11px 9px;font-size:11px;line-height:1.4}
.v3-n::before{content:"";position:absolute;inset:4px;border:1px solid rgba(0,0,0,.13);pointer-events:none}
.v3-n .k{display:block;font-size:9px;color:#5f5f66;margin-bottom:2px}
.v3-n .ft{position:absolute;right:10px;bottom:7px;font-size:9px;color:#77777e}
.v3-paper{position:relative;background:linear-gradient(170deg,#d4d4d7,#c3c3c7);color:#26262b}
.v3-paper::before{content:"";position:absolute;inset:4px;border:1px solid rgba(0,0,0,.13);pointer-events:none}
/* 흰 테 사진 카드 */
.v3-p{position:absolute;inset:0;background:#e8e7e4;padding:4px 4px 0}
.v3-p svg.art,.v3-p img{display:block;width:100%}
.v3-p .cp{display:block;padding:3px 2px 0;font-size:11px;line-height:1.25;color:#232327;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3-p .cp i{font-style:normal;color:#66666d;font-size:9px;margin-left:4px}
.v3-c .st4{position:absolute;right:-6px;top:-7px;filter:drop-shadow(0 0 1px rgba(255,255,255,.7))}

/* 고른 것 — 금 꺾쇠 + 가는 금 테 (금 두 군데 중 하나) */
.v3-sel{position:absolute;inset:-6px;pointer-events:none;opacity:0;transition:opacity .15s;
  border:1px solid rgba(184,160,106,.3);
  background:linear-gradient(#b8a06a,#b8a06a) 0 0/11px 1.5px,linear-gradient(#b8a06a,#b8a06a) 0 0/1.5px 11px,
    linear-gradient(#b8a06a,#b8a06a) 100% 0/11px 1.5px,linear-gradient(#b8a06a,#b8a06a) 100% 0/1.5px 11px,
    linear-gradient(#b8a06a,#b8a06a) 0 100%/11px 1.5px,linear-gradient(#b8a06a,#b8a06a) 0 100%/1.5px 11px,
    linear-gradient(#b8a06a,#b8a06a) 100% 100%/11px 1.5px,linear-gradient(#b8a06a,#b8a06a) 100% 100%/1.5px 11px;background-repeat:no-repeat}
.on>.v3-sel,.v3-sel.on{opacity:1}

/* 안내 말풍선 — 금은 여기와 꺾쇠에만 */
.v3-hint{position:absolute;left:14px;right:14px;top:84px;background:rgba(13,13,15,.96);border:1px solid #b8a06a;border-radius:3px;z-index:6;
  display:flex;align-items:center;gap:8px;padding:6px 6px 6px 28px;font-size:11px;line-height:1.4;color:#e9e7e1}
.v3-hint>svg{position:absolute;left:-12px;top:-16px}
.v3-hint .tx{flex:1;min-width:0}
.ph.lt .v3-hint{background:rgba(250,249,246,.97);color:#1c1c20}

/* 괘선 사이 알림(스낵바) */
.v3-toast{position:absolute;left:16px;right:16px;bottom:86px;display:flex;align-items:center;gap:10px;padding:7px 6px 7px 14px;z-index:6;
  background:linear-gradient(90deg,transparent,rgba(10,10,12,.94) 10%,rgba(10,10,12,.94) 90%,transparent)}
.v3-toast::before,.v3-toast::after{content:"";position:absolute;left:4%;right:4%;height:1px;background:linear-gradient(90deg,transparent,rgba(230,230,234,.7) 15%,rgba(230,230,234,.7) 85%,transparent)}
.v3-toast::before{top:0}.v3-toast::after{bottom:0}
.v3-toast b{flex:1;font:400 12px/1.3 var(--fsr);color:#f0f0f2}
.v3-toast b span{display:block;font:9px var(--fs);color:#9d9da4}

/* 먹 판 패널(게임 「Evidence Repository」 서랍) — 시트 · 대화상자 · 서랍 · 오른쪽 칸 공통 */
.v3-pn{position:absolute;background:#0b0b0d;color:#e6e6e8;z-index:5;padding:14px 14px 12px}
.v3-pn.sheet{left:0;right:0;bottom:0;border-top:1px solid #3a3a40;padding-top:10px}
.v3-pn.sheet::before{content:"";display:block;width:34px;height:3px;background:#3a3a40;margin:0 auto 10px}
.v3-pn.dlg{left:18px;right:18px;border:1px solid #3a3a40;box-shadow:0 18px 40px rgba(0,0,0,.6)}
.v3-pn.drw{left:0;top:0;bottom:0;width:240px;border-right:1px solid #3a3a40;padding-top:34px}
.v3-pn h4{margin:0;font:400 17px/1.25 var(--fd);color:#ececee}
.v3-pn h4 small{display:block;font:9px var(--fs);color:#85858c;margin-top:2px}
.v3-pn p.d{margin:3px 0 0;font-size:9.5px;color:#8b8b92;line-height:1.45}
.v3-pn hr{border:0;height:1px;background:#3a3a40;margin:10px 0}
.v3-pn .lb{font-size:9px;color:#85858c;margin:10px 0 5px}
.ph.lt .v3-pn{background:#f6f5f2;color:#1c1c20}.ph.lt .v3-pn h4{color:#141416}
.ph.lt .v3-pn.sheet,.ph.lt .v3-pn.dlg,.ph.lt .v3-pn.drw{border-color:#c9c8c2}.ph.lt .v3-pn hr,.ph.lt .v3-pn.sheet::before{background:#c9c8c2}
.v3-dim{position:absolute;inset:0;background:rgba(0,0,0,.55);z-index:4}

/* 회백 종이 띠 목록 줄 — 46px 이상 */
.v3-row{position:relative;min-height:46px;margin-bottom:6px;background:linear-gradient(170deg,#d0d0d3,#c0c0c4);display:flex;align-items:center;gap:9px;padding:5px 6px 5px 6px;color:#232327;font-size:11px;line-height:1.3;
  filter:drop-shadow(0 1px 1px rgba(0,0,0,.6))}
.v3-row .th{width:34px;height:34px;flex:none;background:#e8e7e4;padding:2px;display:grid;place-items:center;color:#3a3a40}
.v3-row .th svg{display:block;width:100%;height:100%}
.v3-row .th.ic svg{width:18px;height:18px}
.v3-row .tx{flex:1;min-width:0}
.v3-row .tx i{display:block;font-style:normal;font-size:9px;color:#5f5f66;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3-row .tx b{font-weight:500}
.v3-row .end{flex:none;color:#55555c;display:grid;place-items:center;min-width:30px;height:38px}
.v3-row.dim{opacity:.45}
.ph.lt .v3-row{filter:drop-shadow(0 1px 1px rgba(0,0,0,.2))}
/* 먹 줄 목록(종이 아닌 가는 괘선 줄 — 메뉴 · 설정 같은 곳) */
.v3-li{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 2px;border-bottom:1px solid #26262b;font-size:11px;color:#dcdce0}
.v3-li .ico{width:20px;display:grid;place-items:center;color:#a9a9b0;flex:none}
.v3-li .tx{flex:1;min-width:0}.v3-li .tx i{display:block;font-style:normal;font-size:9px;color:#85858c}
.v3-li .end{color:#77777e;font-size:9.5px}
.v3-li.danger{color:#e7a0a0}
.ph.lt .v3-li{border-color:#dcdbd5;color:#26262b}.ph.lt .v3-li .ico{color:#55555c}

/* 찾기 칸 — 새긴 액자 안 */
.v3-find{height:40px;display:flex!important;align-items:center;gap:8px;padding:0 12px;justify-content:flex-start;font-size:11px;color:#8d8d94}
.ph.lt .v3-find{color:#6a6a70}

/* 세리프 큰 글 · 가는 큰 숫자(Journey) */
.v3-num{font:200 44px/1 var(--fd);letter-spacing:.01em;color:#ececee}
.ph.lt .v3-num{color:#1c1c20}
.v3-h{font:400 20px/1.25 var(--fd);color:#ececee;margin:0}
.ph.lt .v3-h{color:#141416}

/* 가는 반투명 막대(Journey 진행 막대) */
.v3-bar{height:3px;background:rgba(255,255,255,.18);position:relative}
.v3-bar>i{position:absolute;left:0;top:0;bottom:0;background:#e6e6e8}
.ph.lt .v3-bar{background:rgba(0,0,0,.15)}.ph.lt .v3-bar>i{background:#1c1c20}

/* 고른 것 아래 막대 칸(아이콘 + 글, 56dp = 44px) */
.v3-acts{position:absolute;left:8px;right:8px;bottom:10px;z-index:5;background:#0b0b0d;border:1px solid #3a3a40;padding:7px 7px 7px;filter:drop-shadow(0 8px 18px rgba(0,0,0,.5))}
.v3-acts .hd{font:400 12px/1.3 var(--fsr);color:#ececee;padding:0 3px 6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3-acts .hd i{font:9px var(--fs);font-style:normal;color:#85858c;margin-left:5px}
.v3-acts .v3-ac.off{opacity:.35;pointer-events:none}
.v3-acts .row{display:flex;gap:4px}
.v3-ac{flex:1;height:46px;display:flex!important;flex-direction:column;gap:3px;font-size:9.5px;cursor:pointer}
.v3-ac.pr{background:#dcdbd7;color:#17171a;box-shadow:inset 0 0 0 1px #fff,inset 0 0 0 3px #dcdbd7,inset 0 0 0 3.6px #9c9b96}
.ph.lt .v3-acts{background:#f6f5f2;border-color:#c9c8c2}
.ph.lt .v3-ac.pr{background:#1c1c20;color:#f4f3f0;box-shadow:none}

/* 입력칸(먹 · 가는 테) */
.v3-in{display:flex;align-items:center;min-height:38px;border:1px solid #55555c;padding:6px 10px;font-size:11px;color:#e6e6e8;background:#121215}
.v3-in.ph0{color:#77777e}
.v3-in .cur{display:inline-block;width:1px;height:13px;background:#e6e6e8;margin-left:1px;vertical-align:-2px;animation:v3blink 1s steps(1) infinite}
@keyframes v3blink{50%{opacity:0}}
.ph.lt .v3-in{background:#fff;border-color:#9a9aa0;color:#1c1c20}

body.rm .v3-in .cur{animation:none}
@media (prefers-reduced-motion:reduce){.v3-in .cur{animation:none}}

.v3-ref{font-size:12.5px;line-height:1.7}
table.v3-t{border-collapse:collapse;font-size:12.5px;width:100%;margin:8px 0 4px}
table.v3-t td,table.v3-t th{border-top:1px solid var(--line,#ddd);padding:6px 8px;text-align:left;vertical-align:top}
table.v3-t th{font-size:11.5px;color:var(--ink2,#666);font-weight:600}
"""


# ── 삽화(게임: 종이 무대풍 컬러 삽화 — 화면에서 색은 여기에만) ──
def art(kind, w=96, h=72):
    vb = f'viewBox="0 0 96 72" width="{w}" height="{h}"'
    if kind == "butler":
        body = ('<rect width="96" height="72" fill="#5b1f27"/>'
                '<path d="M14 72V30q34-30 68 0v42" fill="none" stroke="#b8955a" stroke-width="1.4"/>'
                '<ellipse cx="48" cy="40" rx="17" ry="21" fill="#e9dcc0"/><ellipse cx="48" cy="40" rx="17" ry="21" fill="none" stroke="#b8955a"/>'
                '<circle cx="48" cy="35" r="6.5" fill="#1b1b1f"/><path d="M35 58q13-15 26 0z" fill="#1b1b1f"/>'
                '<rect y="64" width="96" height="8" fill="#2a0f13"/>')
    elif kind == "detective":
        body = ('<rect width="96" height="72" fill="#1f2a44"/><path d="M14 72V30q34-30 68 0v42" fill="none" stroke="#b8955a" stroke-width="1.4"/>'
                '<ellipse cx="48" cy="40" rx="17" ry="21" fill="#d9d6e6"/><ellipse cx="48" cy="40" rx="17" ry="21" fill="none" stroke="#b8955a"/>'
                '<path d="M38 31h20l-3-6H41z" fill="#1b1b1f"/><circle cx="48" cy="36" r="6" fill="#1b1b1f"/><path d="M35 58q13-15 26 0z" fill="#1b1b1f"/>'
                '<rect y="64" width="96" height="8" fill="#141b2e"/>')
    elif kind == "maid":
        body = ('<rect width="96" height="72" fill="#3b4a3a"/><path d="M14 72V30q34-30 68 0v42" fill="none" stroke="#b8955a" stroke-width="1.4"/>'
                '<ellipse cx="48" cy="40" rx="17" ry="21" fill="#ece2cf"/><ellipse cx="48" cy="40" rx="17" ry="21" fill="none" stroke="#b8955a"/>'
                '<path d="M39 30q9-8 18 0v4H39z" fill="#f4f1ea"/><circle cx="48" cy="37" r="5.5" fill="#1b1b1f"/><path d="M35 58q13-15 26 0z" fill="#1b1b1f"/>'
                '<rect y="64" width="96" height="8" fill="#223022"/>')
    elif kind == "cabinet":
        body = ('<rect width="96" height="72" fill="#6a2a2e"/><rect x="28" y="10" width="40" height="56" fill="#2a1a14" stroke="#b8955a"/>'
                '<path d="M28 28h40M28 46h40" stroke="#b8955a" stroke-width=".9"/>'
                '<ellipse cx="38" cy="25" rx="6" ry="2.2" fill="#d8d8de"/><ellipse cx="54" cy="25" rx="6" ry="2.2" fill="#d8d8de"/>'
                '<ellipse cx="46" cy="43" rx="6" ry="2.2" fill="#d8d8de"/><circle cx="64" cy="38" r="1.6" fill="#d1b26e"/>'
                '<rect y="64" width="96" height="8" fill="#e6d7b5"/><path d="M0 64h96" stroke="#b8955a"/>')
    elif kind == "silver":
        body = ('<rect width="96" height="72" fill="#18203a"/><path d="M48 14q14 22 14 32a14 14 0 0 1-28 0q0-10 14-32z" fill="#cfd3de"/>'
                '<path d="M42 44q2 8 9 9" stroke="#fff" stroke-width="1.6" fill="none" opacity=".8"/>'
                '<path d="M8 62q20-8 40 0t40 0" stroke="#5c78c4" stroke-width="1.2" fill="none"/>')
    elif kind == "palace":   # 표지 — 밤의 궁전
        body = ('<rect width="96" height="72" fill="#141b33"/><circle cx="72" cy="16" r="7" fill="#e9e3cf"/>'
                '<path d="M10 72V40h10V28l6-8 6 8v12h12V24l4-10 4 10v16h12V30l6-8 6 8v42z" fill="#0a0e1c"/>'
                '<path d="M45 46h6v8h-6zM24 50h4v6h-4zM68 50h4v6h-4z" fill="#d9b25e"/>')
    elif kind == "letters":  # 표지 — 편지
        body = ('<rect width="96" height="72" fill="#d9cfb8"/><rect x="18" y="14" width="52" height="38" fill="#efe7d4" stroke="#8a6a35" stroke-width=".8" transform="rotate(-6 44 33)"/>'
                '<rect x="28" y="22" width="52" height="38" fill="#f6f0e2" stroke="#8a6a35" stroke-width=".8"/><path d="M28 22l26 20 26-20" fill="none" stroke="#8a6a35" stroke-width=".8"/>'
                '<circle cx="54" cy="44" r="5" fill="#7a2a32"/>')
    elif kind == "archive":  # 표지 — 감찰원 서고
        body = ('<rect width="96" height="72" fill="#2b2620"/>'
                + "".join(f'<rect x="{8 + i * 11}" y="{14 + (i % 3) * 2}" width="9" height="{44 - (i % 3) * 2}" fill="{c}"/>'
                          for i, c in enumerate(["#6a2a2e", "#3b4a3a", "#8a6a35", "#1f2a44", "#5b1f27", "#6c6455", "#3a3540"]))
                + '<path d="M4 60h88" stroke="#b8955a"/>')
    elif kind == "lab":      # 표지 — 실험 노트
        body = ('<rect width="96" height="72" fill="#1d2430"/><path d="M40 12h16M44 12v20l-14 26h36L52 32V12" fill="none" stroke="#cfd3de" stroke-width="1.4"/>'
                '<path d="M34 50h28l4 8H30z" fill="#9aa6c8"/>')
    else:  # hall
        body = ('<rect width="96" height="72" fill="#efe7d6"/><path d="M10 72V26q38-34 76 0v46" fill="#7a2a32"/>'
                '<path d="M22 72V34q26-22 52 0v38" fill="#efe7d6" stroke="#b8955a"/><rect x="40" y="46" width="16" height="26" fill="#1b1b1f"/>'
                '<path d="M0 72h96" stroke="#b8955a"/>')
    return f'<svg class="art" {vb} preserveAspectRatio="xMidYMid slice" aria-hidden="true">{body}</svg>'


def sprig():
    """안내 말풍선 모서리의 금 덩굴 하나(게임 튜토리얼 창 · 안내 말풍선)."""
    return (f'<svg width="30" height="40" viewBox="0 0 30 40" fill="none" stroke="{GOLD}" stroke-width="1.1" stroke-linecap="round" aria-hidden="true">'
            '<path d="M16 38C10 30 9 20 14 12c3-5 8-7 11-5 2 2 0 6-4 5"/><path d="M14 22c-4-1-7-4-7-8 3 0 6 2 7 6"/>'
            '<path d="M13 29c3-2 7-2 9 0-3 2-6 2-9 0z" fill="#b8a06a" fill-opacity=".25"/><circle cx="22" cy="6" r="1.4" fill="#b8a06a"/></svg>')


def top(title, small="", lead="menu", right=(), save=None, wordmark=None, top_px=24):
    """위 막대. lead: "menu"(≡, 최상위) · "back"(←, 아래 화면) · None.
    right: 아이콘 이름 목록(("star", True) 처럼 켜짐 표시 가능). save: 「저장됨」 같은 저장 상태 글."""
    ld = ""
    if lead:
        ld = f'<span class="v3-eng lead">{ic(lead, 16, 1.5)}</span>'
    rt = ""
    if save:
        rt += f'<span class="sv">{save}</span>'
    for r in right:
        name, on = (r if isinstance(r, tuple) else (r, False))
        rt += f'<span class="ib{" on" if on else ""}">{ic(name, 18, 1.5)}</span>'
    sm = f"<small>{small}</small>" if small else ""
    tt = f'<span class="tt">{sm}<b>{title}</b></span>' if title else '<span class="tt"></span>'
    if wordmark:
        tt = f'<span class="tt"><span class="wm">{wordmark}</span></span>'
    st = f' style="top:{top_px}px"' if top_px != 24 else ""
    return f'<div class="v3-top"{st}>{ld}{tt}{rt}</div>'


def pill(label, pr=False, cls="", icon=None, attrs=""):
    i = ic(icon, 14, 1.5) if icon else ""
    return f'<button class="v3-pill{" pr" if pr else ""}{" " + cls if cls else ""}" {attrs}><span>{i}{label}</span></button>'


def fab(label, icon="plus", style="right:14px;bottom:18px", attrs=""):
    """떠 있는 액자 단추(앱의 FAB 자리 그대로)."""
    return f'<span class="v3-eng v3-fb" style="{style}" {attrs}>{ic(icon, 17, 1.5)}{label}</span>'


def note(cid, x, y, w, h, kind, text, new=False, foot="", seed=1, extra=""):
    tc = torn_clip(14, 1.8, seed, "all")
    return (f'<div class="v3-c" data-id="{cid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {extra}>'
            f'<div class="v3-n" style="clip-path:{tc}"><span class="k">{kind}</span>{text}'
            f'{f"<span class=ft>{foot}</span>" if foot else ""}</div>'
            f'{star4(15, fill=VIOLET) if new else ""}<span class="v3-sel"></span></div>')


def photo(cid, x, y, w, kind, name, role, new=False, extra=""):
    h = int(w * .75) + 8 + 18
    return (f'<div class="v3-c" data-id="{cid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {extra}>'
            f'<div class="v3-p">{art(kind, w - 8, int(w * .75))}<span class="cp">{name}<i>{role}</i></span></div>'
            f'{star4(15, fill=VIOLET) if new else ""}<span class="v3-sel"></span></div>')


def row(title, sub="", thumb=None, icon=None, end="", cls=""):
    """회백 종이 띠 한 줄. thumb = art 종류, icon = 아이콘 이름."""
    th = ""
    if thumb:
        th = f'<span class="th">{art(thumb, 30, 30)}</span>'
    elif icon:
        th = f'<span class="th ic">{ic(icon, 18, 1.5)}</span>'
    sb = f"<i>{sub}</i>" if sub else ""
    en = f'<span class="end">{end}</span>' if end else ""
    return f'<div class="v3-row{" " + cls if cls else ""}">{th}<span class="tx"><b>{title}</b>{sb}</span>{en}</div>'


def li(title, sub="", icon=None, end="", cls=""):
    """먹 줄 한 줄(가는 괘선)."""
    ico = f'<span class="ico">{ic(icon, 17, 1.5)}</span>' if icon else ""
    sb = f"<i>{sub}</i>" if sub else ""
    en = f'<span class="end">{end}</span>' if end else ""
    return f'<div class="v3-li{" " + cls if cls else ""}">{ico}<span class="tx">{title}{sb}</span>{en}</div>'


def hint(text, cancel="취소", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="v3-hint"{st}>{sprig()}<span class="tx">{text}</span>{pill(cancel, cls="sm") if cancel else ""}</div>'


def toast(text, sub="", action=None, style=""):
    st = f' style="{style}"' if style else ""
    sb = f"<span>{sub}</span>" if sub else ""
    ac = pill(action, cls="sm") if action else ""
    return f'<div class="v3-toast"{st}><b>{text}{sb}</b>{ac}</div>'


def find(placeholder, style=""):
    st = f' style="{style}"' if style else ""
    return f'<span class="v3-eng v3-find"{st}>{ic("search", 15, 1.5)}{placeholder}</span>'


def rose_bg(pos=("left:-120px;top:40px", "right:-110px;bottom:-120px"), sizes=(380, 300)):
    """같은 색조의 아주 옅은 장미창 무늬(게임 판 바탕 — 장식은 이것 하나)."""
    return "".join(f'<div class="v3-tr" style="{p}">{use("sy-rose", s)}</div>' for p, s in zip(pos, sizes))


ROSE_CSS = """
.v3-tr{position:absolute;color:#fff;opacity:.05;pointer-events:none;z-index:0}
.ph.lt .v3-tr{color:#000}
"""
CSS += ROSE_CSS


def ref_table(rows):
    """(항목, 3판, 게임 프레임, 지금 앱) 표."""
    head = "<tr><th>항목</th><th>3판</th><th>게임 실물(프레임)</th><th>지금 앱(바꾸지 않는 것)</th></tr>"
    return '<table class="v3-t">' + head + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"
SECTIONS = []
