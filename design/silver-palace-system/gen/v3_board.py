"""3판 — 추리 보드, 게임 실물 프레임 대조 시안. 접두사 v3-.

2판 기각 사유: 화면마다 무대 소품(장미창 · 천문 고리 · 빛 원뿔 · 먼지 · 안개 · 막 · 밀랍 · 리본 · 핀)을 얹어
「실버 팰리스 풍이 아니라 난잡한 판타지 테마」가 됨. 3판은 출시판 단서판 프레임(allthings.how 갤러리 2 · 3 · 7 · 8 · 9,
2026-12 게재)에 보이는 것만 쓴다:
- 판: 숯빛 한 면 + 같은 색조의 아주 옅은 장미창 무늬(장식은 이것 하나) · 늘 도는 것 없음
- 위 막대: 먹 띠 + 새긴 네모 액자 아이콘 + 작은 글 위 세리프 제목 + 아래 점선 괘선
- 카드: 회백 종이(찢긴 가장자리 · 안쪽 겹테 · 산세리프 글) / 흰 테 사진(삽화만 색) · 새 것은 남보라 네 갈래 별
- 잇기: 직각 점선 + 양 끝 작은 원
- 아래: 찢긴 띠로 판과 쟁반을 나눔 · 새긴 액자 단추(확대 막대 · 「Evidence Repository」)
- 금은 두 군데뿐: 안내 말풍선(가는 금 테 + 모서리 금 덩굴 하나), 고른 칸의 금 꺾쇠
- 보관함 서랍: 먹 판 + 세리프 제목 + 회색 설명 + 회백 종이 띠 목록
앱 흐름은 지금 그대로: 카드 누름 → 아래 막대(열기 · 연결 · 각주 · 제거) → 연결 → 이을 문서 누름.
"""
from base import ic, phone, wide, star4, use, torn_clip, IC
IC.setdefault("cards", '<rect x="4" y="6" width="11" height="14" rx="1"/><path d="M9 4h10a1 1 0 0 1 1 1v12"/><path d="M7 10h5M7 13h5"/>')

PREFIX = "v3-"
USES_DM = False

INK = "#1c1c1f"
GOLD = "#b8a06a"

CSS = r"""
/* 3판: 2판의 깊이 바탕(결 · 빛 원뿔 · 비네팅)을 끈다 — 게임 판은 평평한 숯빛 */
.pf.v3 .ph{background:#141416!important;background-image:none!important;color:#e6e6e8}
.pf.v3 .ph::after{box-shadow:inset 0 0 0 1px rgba(255,255,255,.05)!important}
.pf.v3 .ph.lt{background:#e9e8e4!important}
.pf.v3 .sbar{color:#cfcfd3}
.pf.v3 .ph.lt .sbar{color:#3a3a3f}
.v3-s{position:absolute;inset:0;font-family:var(--fs);-webkit-user-select:none;user-select:none}

/* 판 */
.v3-bd{position:absolute;left:0;right:0;top:68px;bottom:64px;background:#1c1c1f;overflow:hidden}
.ph.lt .v3-bd{background:#dddcd7}
.v3-bd .tr{position:absolute;color:#fff;opacity:.05;pointer-events:none}
.ph.lt .v3-bd .tr{color:#000;opacity:.05}
.v3-bd::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(120% 80% at 50% 45%,transparent 55%,rgba(0,0,0,.35))}
.ph.lt .v3-bd::after{background:radial-gradient(120% 80% at 50% 45%,transparent 60%,rgba(0,0,0,.07))}

/* 위 막대 */
.v3-top{position:absolute;left:0;right:0;top:24px;height:44px;background:#0d0d0f;display:flex;align-items:center;gap:9px;padding:0 12px}
.v3-top::after{content:"";position:absolute;left:8px;right:8px;bottom:3px;border-bottom:1px dashed rgba(255,255,255,.22)}
.ph.lt .v3-top{background:#f4f3f0}.ph.lt .v3-top::after{border-color:rgba(0,0,0,.22)}
.v3-top .tt{line-height:1.15;flex:1;min-width:0}
.v3-top .tt small{display:block;font-size:7.5px;color:#8d8d94;letter-spacing:.02em}
.v3-top .tt b{font:400 13px/1.2 var(--fsr);color:#ececee}
.ph.lt .v3-top .tt b{color:#1c1c20}
.v3-top .ib{width:26px;height:26px;display:grid;place-items:center;color:#c9c9ce}
.ph.lt .v3-top .ib{color:#3a3a40}

/* 새긴 액자(게임의 액자 단추 · 확대 막대 · 빈 칸) */
.v3-eng{position:relative;display:grid;place-items:center;color:#d6d6da;background:#131316;
  clip-path:polygon(3px 0,calc(100% - 3px) 0,100% 3px,100% calc(100% - 3px),calc(100% - 3px) 100%,3px 100%,0 calc(100% - 3px),0 3px);
  box-shadow:inset 0 0 0 1px #85858c,inset 0 0 0 3px #131316,inset 0 0 0 3.6px #45454b}
.ph.lt .v3-eng{background:#f4f3f0;color:#2a2a2f;box-shadow:inset 0 0 0 1px #6c6c73,inset 0 0 0 3px #f4f3f0,inset 0 0 0 3.6px #b9b8b2}

/* 종이 카드 · 사진 카드 */
.v3-c{position:absolute;cursor:pointer;filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.55)) drop-shadow(1px 4px 6px rgba(0,0,0,.35))}
.ph.lt .v3-c{filter:drop-shadow(0 1px 1px rgba(0,0,0,.18)) drop-shadow(1px 3px 5px rgba(0,0,0,.14))}
.v3-n{position:absolute;inset:0;background:linear-gradient(170deg,#d4d4d7,#c3c3c7);color:#26262b;padding:9px 10px 8px;font-size:9.3px;line-height:1.38}
.v3-n::before{content:"";position:absolute;inset:4px;border:1px solid rgba(0,0,0,.13);pointer-events:none}
.v3-n .k{display:block;font-size:6.8px;color:#6d6d74;letter-spacing:.04em;margin-bottom:3px}
.v3-n .ft{position:absolute;right:9px;bottom:7px;font-size:6.5px;color:#8a8a90}
.v3-p{position:absolute;inset:0;background:#e8e7e4;padding:4px 4px 0}
.v3-p svg.art{display:block;width:100%}
.v3-p .cp{display:block;padding:3px 2px 0;font-size:8.6px;line-height:1.2;color:#232327;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3-p .cp i{font-style:normal;color:#77777e;font-size:7.4px;margin-left:3px}
.v3-c .st4{position:absolute;right:-6px;top:-7px;filter:drop-shadow(0 0 1px rgba(255,255,255,.7))}

/* 직각 점선 잇기 */
.v3-ln{position:absolute;inset:0;pointer-events:none;overflow:visible}
.v3-ln path{fill:none;stroke:#8b8b92;stroke-width:1;stroke-dasharray:1.6 2.4}
.v3-ln circle{fill:#1c1c1f;stroke:#a5a5ac;stroke-width:1}
.ph.lt .v3-ln path{stroke:#6d6d74}.ph.lt .v3-ln circle{fill:#dddcd7;stroke:#55555c}
.v3-ln text{font:7px var(--fs);fill:#86868d}
.v3-ln .new{clip-path:inset(0 100% 0 0);transition:clip-path .45s cubic-bezier(.2,0,0,1)}
.v3-ln .new circle{transform-box:fill-box;transform-origin:center}
.ph.linked .v3-ln .new{clip-path:inset(0 0 0 0)}

/* 고른 칸 — 금 꺾쇠 + 가는 금 테 */
.v3-sel{position:absolute;inset:-6px;pointer-events:none;opacity:0;transition:opacity .15s;
  border:1px solid rgba(184,160,106,.3);
  background:linear-gradient(#b8a06a,#b8a06a) 0 0/10px 1.4px,linear-gradient(#b8a06a,#b8a06a) 0 0/1.4px 10px,
    linear-gradient(#b8a06a,#b8a06a) 100% 0/10px 1.4px,linear-gradient(#b8a06a,#b8a06a) 100% 0/1.4px 10px,
    linear-gradient(#b8a06a,#b8a06a) 0 100%/10px 1.4px,linear-gradient(#b8a06a,#b8a06a) 0 100%/1.4px 10px,
    linear-gradient(#b8a06a,#b8a06a) 100% 100%/10px 1.4px,linear-gradient(#b8a06a,#b8a06a) 100% 100%/1.4px 10px;background-repeat:no-repeat}
.v3-c.on .v3-sel{opacity:1}
/* 이을 수 있는 칸 — 게임의 「+」 액자 */
.v3-plus{position:absolute;right:-9px;top:50%;margin-top:-10px;width:20px;height:20px;opacity:0;transform:scale(.8);transition:opacity .2s,transform .2s;pointer-events:none}
.ph.linking .v3-c.cand .v3-plus{opacity:1;transform:none}

/* 아래 찢긴 띠 + 쟁반 */
.v3-band{position:absolute;left:0;right:0;bottom:58px;height:10px;background:#2c2c31}
.ph.lt .v3-band{background:#c9c8c2}
.v3-tray{position:absolute;left:0;right:0;bottom:0;height:60px;background:#0c0c0e;display:flex;align-items:center;justify-content:space-between;padding:0 12px 4px}
.ph.lt .v3-tray{background:#f4f3f0}
.v3-zoom{display:flex;align-items:center;gap:5px;color:#55555b;font-size:9px;letter-spacing:-1px}
.v3-zoom .v3-eng{width:118px;height:26px;display:flex;align-items:center;gap:6px;padding:0 6px;justify-content:space-between}
.v3-zoom .ci{width:15px;height:15px;border:1px solid #9a9aa1;border-radius:50%;display:grid;place-items:center;font-size:10px;line-height:1;color:#d6d6da}
.ph.lt .v3-zoom .ci{border-color:#55555c;color:#2a2a2f}
.v3-zoom .zb{flex:1;height:3px;background:#3a3a40;position:relative}
.v3-zoom .zb::after{content:"";position:absolute;left:0;top:0;bottom:0;width:58%;background:#d9d9dc}
.ph.lt .v3-zoom .zb{background:#cfcec8}.ph.lt .v3-zoom .zb::after{background:#2a2a2f}
.v3-rep{height:30px;display:flex!important;align-items:center;gap:7px;padding:0 11px 0 8px;font:400 10px var(--fsr);cursor:pointer}
.v3-rep small{display:block;font:7px var(--fs);color:#7e7e85}

/* 아래 막대(고른 뒤) — 양 끝 뾰족한 알약 */
.v3-acts{position:absolute;left:0;right:0;bottom:0;height:60px;background:#0c0c0e;display:flex;align-items:center;justify-content:center;gap:6px;padding-bottom:4px;opacity:0;pointer-events:none;transition:opacity .15s}
.ph.lt .v3-acts{background:#f4f3f0}
.ph.picked .v3-acts{opacity:1;pointer-events:auto}
.v3-pill{--b:#6e6e75;--f:#151518;--t:#e2e2e5;display:inline-block;background:var(--b);padding:1px;cursor:pointer;border:0;font:inherit;
  clip-path:polygon(9px 0,calc(100% - 9px) 0,100% 50%,calc(100% - 9px) 100%,9px 100%,0 50%)}
.v3-pill span{display:block;background:var(--f);color:var(--t);font:400 10px/1 var(--fsr);padding:7px 15px;
  clip-path:polygon(9px 0,calc(100% - 9px) 0,100% 50%,calc(100% - 9px) 100%,9px 100%,0 50%)}
.v3-pill.pr{--b:#e4e3df;--f:#dcdbd7;--t:#17171a}
.ph.lt .v3-pill{--b:#77777e;--f:#f4f3f0;--t:#26262b}.ph.lt .v3-pill.pr{--b:#1c1c20;--f:#1c1c20;--t:#f4f3f0}

/* 안내 말풍선 — 금은 여기와 꺾쇠에만 */
.v3-hint{position:absolute;left:30px;right:22px;top:76px;background:rgba(13,13,15,.95);border:1px solid #b8a06a;border-radius:3px;
  padding:8px 12px 8px 26px;font-size:9.8px;line-height:1.4;color:#e9e7e1;opacity:0;transform:translateY(-4px);transition:opacity .2s,transform .2s;pointer-events:none;z-index:6}
.v3-hint svg{position:absolute;left:-13px;top:-15px}
.ph.linking .v3-hint{opacity:1;transform:none}

/* 괘선 사이 알림(토스트) */
.v3-toast{position:absolute;left:28px;right:28px;top:80px;text-align:center;padding:7px 0 8px;z-index:6;opacity:0;transition:opacity .25s;pointer-events:none;
  background:linear-gradient(90deg,transparent,rgba(10,10,12,.92) 18%,rgba(10,10,12,.92) 82%,transparent)}
.v3-toast::before,.v3-toast::after{content:"";position:absolute;left:6%;right:6%;height:1px;background:linear-gradient(90deg,transparent,rgba(230,230,234,.7) 15%,rgba(230,230,234,.7) 85%,transparent)}
.v3-toast::before{top:0}.v3-toast::after{bottom:0}
.v3-toast b{display:block;font:400 11.5px/1.3 var(--fsr);color:#f0f0f2}
.v3-toast span{font-size:8.6px;color:#9d9da4}
.ph.toast .v3-toast{opacity:1}

/* 보관함 서랍 */
.v3-drw{position:absolute;right:0;top:68px;bottom:0;width:186px;background:#0b0b0d;border-left:1px solid #3a3a40;z-index:4;padding:12px 10px 0 12px}
.v3-drw h4{margin:0;font:400 15px/1.2 var(--fd);color:#ececee}
.v3-drw p{margin:2px 0 8px;font-size:8px;color:#85858c;line-height:1.35}
.v3-drw .x{position:absolute;right:9px;top:11px;color:#d0d0d4}
.v3-drw hr{border:0;height:1px;background:#3a3a40;margin:0 0 9px;position:relative}
.v3-row{position:relative;height:40px;margin-bottom:7px;background:linear-gradient(170deg,#d0d0d3,#c0c0c4);display:flex;align-items:center;gap:8px;padding:0 8px 0 4px;color:#232327;font-size:9px;cursor:grab;
  filter:drop-shadow(0 1px 1px rgba(0,0,0,.6))}
.v3-row .th{width:32px;height:32px;flex:none;background:#e8e7e4;padding:2px}
.v3-row .th svg{display:block;width:100%;height:100%}
.v3-row i{display:block;font-style:normal;font-size:7px;color:#6f6f76}
.v3-row.used{opacity:.4}
.v3-row.lift.up{filter:drop-shadow(0 2px 2px rgba(0,0,0,.6)) drop-shadow(4px 14px 16px rgba(0,0,0,.6));scale:1.04}
.v3-row.snap{transition:translate .42s cubic-bezier(.3,1.3,.5,1),scale .3s}
.v3-ghost{position:absolute;border:1px dashed rgba(255,255,255,.28);background:rgba(0,0,0,.18);display:grid;place-items:center;color:rgba(255,255,255,.18);font:300 30px/1 var(--fd)}
.v3-ghost small{position:absolute;bottom:5px;left:0;right:0;text-align:center;font:7px var(--fs);color:rgba(255,255,255,.35)}
.ph.solved .v3-ghost{opacity:0;transition:opacity .2s}
.ph.solved .v3-row.lift{opacity:0;transition:opacity .25s .35s}
.v3-landed{position:absolute;opacity:0;transform:scale(.96);transition:opacity .25s .4s,transform .35s .4s}
.ph.solved .v3-landed{opacity:1;transform:none}

/* 상세(카드 크게) */
.v3-dim{position:absolute;left:0;right:0;top:68px;bottom:0;background:rgba(0,0,0,.55);z-index:3}
.v3-sheet{position:absolute;left:18px;right:18px;top:92px;bottom:76px;z-index:4;background:linear-gradient(170deg,#d6d6d9,#c4c4c8);color:#232327;padding:10px;
  filter:drop-shadow(0 2px 2px rgba(0,0,0,.6)) drop-shadow(2px 14px 22px rgba(0,0,0,.55))}
.v3-sheet::before{content:"";position:absolute;inset:5px;border:1px solid rgba(0,0,0,.14);pointer-events:none}
.v3-sheet .pic{background:#2b2b30;padding:5px;margin-bottom:8px}
.v3-sheet .pic svg{display:block;width:100%}
.v3-sheet .k{font-size:7.4px;color:#6b6b72}
.v3-sheet h5{margin:1px 0 6px;font:400 17px/1.2 var(--fd);color:#151518}
.v3-sheet .bx{border:1px solid rgba(0,0,0,.16);padding:7px 8px;font-size:9.6px;line-height:1.5;background:rgba(255,255,255,.18)}
.v3-sheet .rl{margin-top:7px;font-size:8.6px;color:#4a4a50;line-height:1.6}
.v3-sheet .rl b{font-weight:500;color:#232327}

/* 추론 · 연결 끝 큰 세리프 */
.v3-big{position:absolute;right:16px;bottom:84px;text-align:right;pointer-events:none}
.v3-big b{display:block;font:300 25px/1.1 var(--fd);color:#dcdce0;letter-spacing:.01em}
.v3-big span{font-size:8px;color:#76767d}

body.rm .v3-ln .new,body.rm .v3-hint,body.rm .v3-toast,body.rm .v3-landed,body.rm .v3-row.snap{transition:opacity .15s linear!important}
@media (prefers-reduced-motion:reduce){.v3-ln .new,.v3-hint,.v3-toast,.v3-landed{transition:opacity .15s linear!important}}

.v3-ref{font-size:12.5px;line-height:1.7}
table.v3-t{border-collapse:collapse;font-size:12.5px;width:100%;margin:8px 0 4px}
table.v3-t td,table.v3-t th{border-top:1px solid var(--line,#ddd);padding:6px 8px;text-align:left;vertical-align:top}
table.v3-t th{font-size:11.5px;color:var(--ink2,#666);font-weight:600}
"""


# ── 카드 속 삽화(게임: 종이 무대풍 컬러 삽화 — 색은 여기에만) ──
def art(kind, w=96, h=72):
    vb = f'viewBox="0 0 96 72" width="{w}" height="{h}"'
    if kind == "butler":
        body = ('<rect width="96" height="72" fill="#5b1f27"/><path d="M0 0h96v72H0z" fill="url(#v3cur)" opacity=".6"/>'
                '<path d="M14 72V30q34-30 68 0v42" fill="none" stroke="#b8955a" stroke-width="1.4"/>'
                '<ellipse cx="48" cy="40" rx="17" ry="21" fill="#e9dcc0"/><ellipse cx="48" cy="40" rx="17" ry="21" fill="none" stroke="#b8955a"/>'
                '<circle cx="48" cy="35" r="6.5" fill="#1b1b1f"/><path d="M35 58q13-15 26 0z" fill="#1b1b1f"/>'
                '<rect y="64" width="96" height="8" fill="#2a0f13"/>')
    elif kind == "detective":
        body = ('<rect width="96" height="72" fill="#1f2a44"/><path d="M14 72V30q34-30 68 0v42" fill="none" stroke="#b8955a" stroke-width="1.4"/>'
                '<ellipse cx="48" cy="40" rx="17" ry="21" fill="#d9d6e6"/><ellipse cx="48" cy="40" rx="17" ry="21" fill="none" stroke="#b8955a"/>'
                '<path d="M38 31h20l-3-6H41z" fill="#1b1b1f"/><circle cx="48" cy="36" r="6" fill="#1b1b1f"/><path d="M35 58q13-15 26 0z" fill="#1b1b1f"/>'
                '<rect y="64" width="96" height="8" fill="#141b2e"/>')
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
    else:  # hall
        body = ('<rect width="96" height="72" fill="#efe7d6"/><path d="M10 72V26q38-34 76 0v46" fill="#7a2a32"/>'
                '<path d="M22 72V34q26-22 52 0v38" fill="#efe7d6" stroke="#b8955a"/><rect x="40" y="46" width="16" height="26" fill="#1b1b1f"/>'
                '<path d="M0 72h96" stroke="#b8955a"/>')
    defs = '<defs><linearGradient id="v3cur" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></linearGradient></defs>' if kind == "butler" else ""
    return f'<svg class="art" {vb} preserveAspectRatio="xMidYMid slice" aria-hidden="true">{defs}{body}</svg>'


def note(cid, x, y, w, h, kind, text, new=False, foot="", seed=1, extra=""):
    tc = torn_clip(14, 1.8, seed, "all")
    return (f'<div class="v3-c" data-id="{cid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {extra}>'
            f'<div class="v3-n" style="clip-path:{tc}"><span class="k">{kind}</span>{text}'
            f'{f"<span class=ft>{foot}</span>" if foot else ""}</div>'
            f'{star4(15, fill="#7b74d8") if new else ""}<span class="v3-sel"></span>'
            f'<span class="v3-eng v3-plus">{ic("plus", 12, 1.6)}</span></div>')


def photo(cid, x, y, w, kind, name, role, new=False, extra=""):
    h = int(w * .75) + 8 + 16
    return (f'<div class="v3-c" data-id="{cid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {extra}>'
            f'<div class="v3-p">{art(kind, w - 8, int(w * .75))}<span class="cp">{name}<i>{role}</i></span></div>'
            f'{star4(15, fill="#7b74d8") if new else ""}<span class="v3-sel"></span>'
            f'<span class="v3-eng v3-plus">{ic("plus", 12, 1.6)}</span></div>')


def sprig():
    """안내 말풍선 모서리의 금 덩굴 하나(게임 튜토리얼 창 · 안내 말풍선)."""
    return (f'<svg width="30" height="40" viewBox="0 0 30 40" fill="none" stroke="{GOLD}" stroke-width="1.1" stroke-linecap="round" aria-hidden="true">'
            '<path d="M16 38C10 30 9 20 14 12c3-5 8-7 11-5 2 2 0 6-4 5"/><path d="M14 22c-4-1-7-4-7-8 3 0 6 2 7 6"/>'
            '<path d="M13 29c3-2 7-2 9 0-3 2-6 2-9 0z" fill="#b8a06a" fill-opacity=".25"/><circle cx="22" cy="6" r="1.4" fill="#b8a06a"/></svg>')


def top(title="은빛 궁전의 밤", small="추리 보드"):
    return (f'<div class="v3-top"><span class="v3-eng" style="width:26px;height:26px">{ic("menu", 13, 1.5)}</span>'
            f'<span class="tt"><small>{small}</small><b>{title}</b></span>'
            f'<span class="ib">{ic("search", 16, 1.5)}</span><span class="ib">{ic("more", 16, 1.5)}</span></div>')


def board_bg():
    return (f'<div class="tr" style="left:-120px;top:40px">{use("sy-rose", 380)}</div>'
            f'<div class="tr" style="right:-110px;bottom:-120px">{use("sy-rose", 300)}</div>')


def tray(rep_label="단서 보관함"):
    return (f'<div class="v3-band" style="clip-path:{torn_clip(26, 3, 7, "all")}"></div>'
            f'<div class="v3-tray"><span class="v3-zoom">|||<span class="v3-eng"><span class="ci">−</span><span class="zb"></span><span class="ci">+</span></span>|||</span>'
            f'<span class="v3-eng v3-rep" data-v3="rep">{ic("cards", 16, 1.4)}<span>{rep_label}<small>판에 놓을 문서</small></span></span></div>')


def links_svg(w, h, segs, pending=None):
    out = []
    for (x1, y1, x2, y2, lab) in segs:
        d = f"M{x1} {y1}" + (f"H{x2}" if y1 == y2 else (f"V{y2}" if x1 == x2 else f"H{(x1+x2)//2}V{y2}H{x2}"))
        out.append(f'<path d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.6"/><circle cx="{x2}" cy="{y2}" r="2.6"/>')
        if lab:
            out.append(f'<text x="{(x1+x2)/2 + (5 if x1 == x2 else 0)}" y="{(y1+y2)/2 - (3 if y1 == y2 else 0)}" text-anchor="{"start" if x1 == x2 else "middle"}">{lab}</text>')
    if pending:
        x1, y1, x2, y2, lab = pending
        out.append(f'<g class="new"><path d="M{x1} {y1}H{x2}"/><circle cx="{x1}" cy="{y1}" r="2.6"/><circle cx="{x2}" cy="{y2}" r="2.6"/>'
                   f'<text x="{(x1+x2)/2}" y="{y1-3}" text-anchor="middle">{lab}</text></g>')
    return f'<svg class="v3-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}</svg>'


# 판 위 배치(판 좌표: 판은 top 68 · 높이 488)
CARDS = [
    ("c1", "note", 18, 26, 118, 76, "사건", "연회가 끝난 다음 날 아침, 은 식기 넷이 사라졌다.", False, "사건 · 1"),
    ("c2", "photo", 168, 16, 104, "butler", "에드먼드 그레이", "집사"),
    ("c3", "photo", 18, 150, 104, "cabinet", "식기장", "장소"),
    ("c4", "note", 154, 162, 118, 76, "단서", "자물쇠는 처음부터 잠겨 있었다.", True, "단서 · 4"),
    ("c5", "photo", 168, 290, 104, "detective", "리안", "탐정"),
    ("c6", "note", 18, 312, 118, 66, "용어", "실버리움 — 녹으면 틈으로 스미는 은.", False, "용어"),
]
SEGS = [(136, 64, 168, 64, "용의"), (60, 102, 60, 150, "현장"), (122, 200, 154, 200, "발견"), (213, 238, 213, 290, "조사")]
PENDING = (136, 345, 168, 345, "추리")


def cards_html(skip=()):
    out = []
    for c in CARDS:
        if c[0] in skip:
            continue
        if c[1] == "note":
            cid, _, x, y, w, h, k, t, new, foot = c
            out.append(note(cid, x, y, w, h, k, t, new, foot, seed=int(cid[1]) + 2))
        else:
            cid, _, x, y, w, kind, name, role = c
            out.append(photo(cid, x, y, w, kind, name, role))
    return "".join(out)


def board_live():
    """① 기본 + 고르기 → 연결 → 잇기(지금 앱 흐름)."""
    body = ('<div class="v3-s">' + top()
            + '<div class="v3-bd">' + board_bg() + links_svg(300, 488, SEGS, PENDING) + cards_html() + '</div>'
            + tray()
            + '<div class="v3-acts"><button class="v3-pill" data-v3="open"><span>열기</span></button>'
              '<button class="v3-pill pr" data-v3="link"><span>연결</span></button>'
              '<button class="v3-pill" data-v3="note"><span>각주</span></button>'
              '<button class="v3-pill" data-v3="del"><span>제거</span></button></div>'
            + f'<div class="v3-hint">{sprig()}<b style="font-weight:500">「실버리움」과 이을 문서를 눌러 보세요.</b><br><span style="color:#9e9ca4">빈 곳을 누르면 그만둡니다.</span></div>'
            + '<div class="v3-toast"><b>연결했어요</b><span>실버리움 — 리안 · 「추리」</span></div>'
            + '</div>')
    f = phone(body, "board", True, cls="v3 v3-live",
              label="① 추리 보드 — 게임 단서판 그대로의 판 (눌러 보기)",
              sub="「실버리움」 쪽지를 누르면 금 꺾쇠가 서고 아래 막대가 알약 넷으로 바뀝니다 → 「연결」 → 금 테 안내 말풍선과 이을 수 있는 카드 옆 「+」 액자 → 「리안」을 누르면 점선이 그어지고 괘선 사이 알림. 빈 곳을 누르면 처음으로. 늘 움직이는 것 없음.")
    return f


def board_drawer():
    """② 단서 보관함 서랍 — 문서를 끌어 판에 놓기."""
    rows = [("silver", "실버리움", "용어", True), ("hall", "동쪽 회랑", "장소", False), ("butler", "마거릿 인", "인물 · 하녀", False),
            ("cabinet", "식기장 열쇠", "사물", False)]
    rh = ""
    for i, (k, n, cat, drag) in enumerate(rows):
        attrs = ' class="v3-row lift" data-drag data-ok="g1"' if i == 1 else ' class="v3-row"'
        rh += f'<div{attrs}><span class="th">{art(k, 28, 28)}</span><span>{n}<i>{cat}</i></span></div>'
    landed = note("n1", 22, 404, 112, 62, "장소", "동쪽 회랑 — 연회장에서 식기장으로 가는 길.", True, "장소", seed=9).replace('class="v3-c"', 'class="v3-c v3-landed"', 1)
    body = ('<div class="v3-s">' + top()
            + '<div class="v3-bd">' + board_bg()
            + links_svg(300, 488, SEGS[:3]) + cards_html(skip=("c2", "c4", "c5"))
            + '<div class="v3-ghost" data-slot="g1" style="left:22px;top:404px;width:112px;height:62px">?<small>여기에 놓기</small></div>'
            + landed + '</div>'
            + tray()
            + '<div class="v3-drw"><h4>단서 보관함</h4><span class="x">' + star4(13, fill="#d0d0d4") + '</span>'
              '<p>판에 아직 없는 문서. 끌어서 판에 놓으세요.</p><hr>' + rh + '</div>'
            + '</div>')
    f = phone(body, "board", True, cls="v3",
              label="② 단서 보관함 — 문서를 끌어 판에 놓기",
              sub="게임 「Evidence Repository」 서랍: 먹 판 + 세리프 제목 + 회색 한 줄 + 회백 종이 띠 목록. 「동쪽 회랑」 띠를 왼쪽 「?」 자리로 끌어 보세요 — 새 카드가 남보라 별을 달고 놓입니다. 「처음으로」로 되돌림. 지금 앱에서 문서를 판에 놓는 방법이 다르면 (흐름 변경).")
    f = f.replace('class="ph ', 'class="ph ', 1)
    return f.replace("</figcaption>", ' <button class="chip" data-reset>처음으로</button></figcaption>', 1)


def board_detail():
    """③ 카드를 열었을 때 — 게임 「카드 누름 = 상세」."""
    body = ('<div class="v3-s">' + top()
            + '<div class="v3-bd">' + board_bg() + links_svg(300, 488, SEGS) + cards_html() + '</div>'
            + tray()
            + '<div class="v3-dim"></div>'
            + '<div class="v3-sheet"><div class="pic">' + art("butler", 236, 120) + '</div>'
              '<span class="k">인물 · 왕궁 사람들</span><h5>에드먼드 그레이</h5>'
              '<div class="bx">왕궁 식기장을 맡은 집사. 연회 다음 날 아침 은 식기가 사라진 것을 처음 알렸다.</div>'
              '<div class="rl"><b>이어진 문서 3</b> · 은 식기 도난 「용의」 · 식기장 · 리안</div></div>'
            + '<div class="v3-acts" style="opacity:1;pointer-events:auto;z-index:5"><button class="v3-pill pr"><span>문서 열기</span></button>'
              '<button class="v3-pill"><span>연결</span></button><button class="v3-pill"><span>닫기</span></button></div>'
            + '</div>')
    return phone(body, "board", True, cls="v3",
                 label="③ 카드 크게 보기 — 종이 한 장이 앞으로",
                 sub="게임에서 카드를 누르면 왼쪽에 큰 종이(삽화 · 겹테 · 산세리프 설명 상자)가 뜬다. 뒤 판은 55% 어둡게만(흐림 없음). 이 화면이 지금 앱의 「고르면 요약」 자리다 — 새 기능 아님.")


def board_light():
    body = ('<div class="v3-s">' + top()
            + '<div class="v3-bd">' + board_bg() + links_svg(300, 488, SEGS) + cards_html() + '</div>'
            + tray() + '</div>')
    return phone(body, "board", False, cls="v3",
                 label="④ 밝게 — 같은 문법, 판만 회백",
                 sub="게임 단서판에는 밝은 판이 없다. 앱의 밝은 테마를 위해 판 · 막대만 뒤집고 종이 · 사진 · 별 · 점선은 그대로. 금은 고를 때만.")


def board_complete():
    """⑤ 잇기를 마친 뒤 — 게임 「Key Deduction Complete」의 큰 세리프만."""
    body = ('<div class="v3-s">' + top()
            + '<div class="v3-bd">' + board_bg() + links_svg(300, 488, SEGS + [PENDING]) + cards_html() + '</div>'
            + tray()
            + '<div class="v3-big"><b>연결했어요</b><span>실버리움 — 리안 · 「추리」</span></div>'
            + '</div>')
    return phone(body, "board", True, cls="v3",
                 label="⑤ (비교안) 알림 대신 큰 세리프",
                 sub="게임은 추론을 마치면 판 오른쪽에 「Key Deduction Complete」를 아주 가는 큰 세리프로 띄운다. 앱에서는 ① 괘선 사이 알림이 기본, 이 안은 비교용 — 큰 글이 판을 가려 고르지 않음을 권함.")


def wide_board():
    rows = "".join(f'<div class="v3-row"><span class="th">{art(k, 28, 28)}</span><span>{n}<i>{c}</i></span></div>'
                   for k, n, c in [("silver", "실버리움", "용어"), ("hall", "동쪽 회랑", "장소"), ("butler", "마거릿 인", "인물")])
    cards = cards_html()
    body = ('<div class="v3-s">'
            + '<div class="v3-top" style="top:0">' + f'<span class="v3-eng" style="width:26px;height:26px">{ic("menu", 13, 1.5)}</span>'
              '<span class="tt"><small>추리 보드</small><b>은빛 궁전의 밤</b></span><span class="ib">' + ic("search", 16, 1.5) + '</span></div>'
            + '<div class="v3-bd" style="top:44px;right:200px">' + board_bg()
            + '<div style="position:absolute;left:70px;top:6px;transform:scale(.8);transform-origin:0 0">' + links_svg(300, 488, SEGS) + cards + '</div></div>'
            + '<div class="v3-band" style="right:200px;clip-path:' + torn_clip(30, 3, 7, "all") + '"></div>'
            + '<div class="v3-tray" style="right:200px">' + '<span class="v3-zoom">|||<span class="v3-eng"><span class="ci">−</span><span class="zb"></span><span class="ci">+</span></span>|||</span></div>'
            + '<div class="v3-drw" style="top:0;width:200px"><h4>단서 보관함</h4><span class="x">' + star4(13, fill="#d0d0d4") + '</span>'
              '<p>판에 아직 없는 문서. 끌어서 판에 놓으세요.</p><hr>' + rows + '</div>'
            + '</div>')
    return wide(body, "board", True, label="⑥ 펼친 화면 — 게임 프레임과 같은 가로 구도",
                sub="판 왼쪽 · 보관함 오른쪽에 늘 열림. 게임 갤러리 7번과 나란히 놓고 색 · 장식 · 움직이는 것 개수를 맞췄다(아래 표).").replace('class="pf wide"', 'class="pf wide v3"', 1)


JS = r"""<script>(()=>{
document.querySelectorAll('.pf.v3-live .ph').forEach(ph=>{
  let mode='', sel=null, tm=0;
  const clear=()=>{ph.classList.remove('picked','linking');ph.querySelectorAll('.v3-c').forEach(c=>c.classList.remove('on','cand'));sel=null;mode='';};
  ph.addEventListener('click',e=>{
    const act=e.target.closest('[data-v3]'); const c=e.target.closest('.v3-c');
    if(act&&act.dataset.v3==='link'&&sel){mode='link';ph.classList.add('linking');
      ph.querySelectorAll('.v3-c').forEach(x=>{if(x!==sel&&x.dataset.id==='c5')x.classList.add('cand');});return;}
    if(act) return;
    if(c&&mode==='link'){ if(c.classList.contains('cand')){ clear(); ph.classList.add('linked','toast'); clearTimeout(tm); tm=setTimeout(()=>ph.classList.remove('toast'),2400);} return;}
    if(c&&c.dataset.id==='c6'&&!ph.classList.contains('linked')){clear();sel=c;c.classList.add('on');ph.classList.add('picked');return;}
    if(c){clear();sel=c;c.classList.add('on');ph.classList.add('picked');return;}
    clear(); if(!c&&e.target.closest('.v3-bd')&&ph.classList.contains('linked')){ph.classList.remove('linked','toast');}
  });
});
})();</script>"""


REF = [
    ("바탕", "숯빛 한 면(#1C1C1F) + 같은 색조 장미창 무늬 5%", "같은 무늬가 판 전체에 아주 옅게(갤러리 7 · 8)", "Box 배경색 + 벡터 한 장 알파 0.05"),
    ("위 막대", "먹 띠 + 새긴 네모 액자 + 작은 글 위 세리프 제목 + 점선 괘선", "「Evidence Board / Main Cases」 + 점선(7)", "Row + drawBehind 점선"),
    ("카드", "회백 종이 · 찢긴 가장자리 · 안쪽 겹테 · 산세리프 9.3px / 흰 테 사진 + 캡션", "질문 종이 · 삽화 카드(8 · 9)", "GenericShape(찢김) + border 1dp"),
    ("새 것", "남보라 네 갈래 별 하나", "카드 모서리 별(3 · 8)", "작은 Path"),
    ("잇기", "직각 점선 + 양 끝 원 2.6px, 관계 이름은 회색 7px", "양 끝 원 점선(7 · 8)", "PathEffect.dashPathEffect"),
    ("아래", "찢긴 띠 + 새긴 액자(확대 막대 · 보관함 단추)", "확대 막대 · Evidence Repository(8)", "—"),
    ("금", "안내 말풍선 테 + 모서리 덩굴, 고른 칸 꺾쇠 — 두 군데뿐", "튜토리얼 말풍선 · 고른 칸(2 · 3)", "—"),
    ("움직임", "누를 때만: 꺾쇠 0.15초 · 점선 그어짐 0.45초 · 알림 2.4초. 늘 도는 것 0", "판에 상시 움직임 없음", "animate*AsState"),
]


SECTIONS = [
    {"id": "v3", "title": "추리 보드 — 게임 단서판 실물 대조 시안",
     "lede": "2판은 화면마다 무대 소품을 얹어 「실버 팰리스 풍이 아니라 난잡한 판타지 테마」가 됐다. 출시판 단서판 프레임을 다시 열어 보니 게임 UI는 <b>숯빛 판 · 회백 종이 · 가는 점선 · 세리프 제목</b>이 거의 전부이고, 색은 카드 속 삽화와 남보라 별, 금은 안내 말풍선과 고른 칸뿐이었다. 3판은 그 목록 밖의 것을 쓰지 않는다. 우선 이 화면 하나로 방향을 확인받고, 맞으면 나머지 화면을 같은 방식(실물 프레임 → 목록 → 그 안에서만)으로 다시 그린다.",
     "items": [board_live(), board_drawer(), board_detail(), board_light(), board_complete(), wide_board()],
     "notes": '<h3 style="margin-top:20px">실물에서 가져온 것 — 이 밖의 것은 넣지 않음</h3><table class="v3-t"><tr><th>항목</th><th>3판</th><th>게임 프레임(allthings.how 갤러리 번호)</th><th>앱(Compose)</th></tr>'
              + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in REF) + "</table>"
              + '<p class="note v3-ref"><b>대조 숫자</b> · 색: 판 무채 + 삽화 + 남보라 1 + 금 1(두 군데). 장식: 장미창 무늬 1종. 늘 움직이는 것: 0. 2판 추리 보드는 장미창 + 천문 고리 회전 · 빛 원뿔 · 먼지 30 · LS 흐름 · 핀 · 테이프 · 음각 판 · 쟁반이었다.<br>'
                '<b>출처</b> · 프레임: allthings.how 「Silver Palace: How to Solve the Evidence Board…」(2026-12-15, 이미지 © Elementa Games) 갤러리 2 · 3 · 7 · 8 · 9, 메인 메뉴 · Journey 화면: YouTube C0hyZBXbsv4 0:50 · 2:00. 캡처는 저장소 · 아티팩트에 넣지 않았다.<br>'
                '<b>지금 앱 효과</b> · 연결 순간의 액체 은(지금 앱 「연결」 순간)은 그대로 둔다 — 이 시안의 점선 그어짐은 그 아래 바탕 움직임만 보인 것.</p>'
              + JS},
]
