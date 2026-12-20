"""3판 — 위키(목록 · 문서 · 편집). 게임 인물(장비) 화면 + 단서판 종이 문법으로 겉만 바꾸고,
화면 구성 · 글 · 순서 · 조건은 지금 앱(feature/wiki/impl) 그대로.

지금 앱(바꾸지 않는 것):
- 목록 WikiListScreen.kt: 위 막대 ≡ · 「위키」 · 저장 상태 / 찾기 칸 「이름 · 본문 검색」 / 분류 칩 줄(「전체 N」 + 분류마다 아이콘 · 「이름 N」, 가로 넘김,
  고른 칩을 다시 누르면 전체) / 카드 격자(폭 ÷ 168dp, 폰 2칸): 초상 32dp(없으면 분류 배지) · 분류 이름 · 제목 · ★ · 한 줄 설명 2줄 · 소속(방패) /
  즐겨찾기 먼저 / FAB 「새 문서」(칩 고르면 「새 <분류> 문서」) / 빈 분류는 빈 상태 글.
- 문서 PageDetailScreen.kt · PageParts.kt: 위 막대 ← · 제목 + 「위키 · 인물」 · 저장 상태 · ☆ · 자물쇠 · ⋮.
  폰 순서: 머리(초상 72dp · 제목 · ★ · 한 줄 설명 · 소속 · #태그) → 인포박스(머리 띠 없음) → 「기본 정보 · 인포박스」(풀렸을 때만)
  → 본문 블록 → 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건.
  펼친 화면(600dp 이상): 왼쪽 머리 · 블록 · 각주 / 오른쪽(min(40%, 320dp)) 인포박스(머리 띠 있음) · 관계 · 연루된 사건.
- 편집 EditorChrome.kt: 글쇠판 위 48dp 막대(블록 · 링크 · 각주 · 유형 변경 … 키보드 내리기). 「블록」 = 글쇠판 자리에 같은 높이로
  「블록 넣기 · 커서 아래에」 판(4칸 × 2줄 타일). 판과 막대는 함께 보이지 않는다.
"""
from base import ic, phone, wide, IC
from v3_kit import (top, pill, fab, find, art, li, ref_table)

PREFIX = "v3w-"
USES_DM = False

# 앱 아이콘 자리(머티리얼 아이콘 모양을 가는 선으로)
IC.setdefault("v3w-staro", '<path d="M12 3.5l2.6 5.5 6 .7-4.4 4.1 1.2 6L12 16.9l-5.4 2.9 1.2-6-4.4-4.1 6-.7z"/>')
IC.setdefault("v3w-addbox", '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M12 8v8M8 12h8"/>')
IC.setdefault("v3w-swap", '<path d="M5 9h13l-3-3M19 15H6l3 3"/>')
IC.setdefault("v3w-image", '<rect x="4" y="5" width="16" height="14" rx="1.5"/><circle cx="9" cy="10" r="1.6"/><path d="M5 17l5-5 4 4 2-2 3 3"/>')
IC.setdefault("v3w-title", '<path d="M5 6h14M12 6v13"/>')
IC.setdefault("v3w-sub", '<path d="M5 8h10M10 8v10M15 13h5M17.5 13v6"/>')
IC.setdefault("v3w-para", '<path d="M5 7h14M5 11h14M5 15h14M5 19h9"/>')
IC.setdefault("v3w-info", '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5M12 7.6v.4"/>')
IC.setdefault("v3w-warn", '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5M12 17.2v.3"/>')
IC.setdefault("v3w-swatch", '<rect x="4" y="4" width="11" height="16" rx="1"/><path d="M15 8l4 1.5-3.5 10"/><path d="M4 14h11"/>')
IC.setdefault("v3w-archive", '<rect x="3.5" y="5" width="17" height="4" rx="1"/><path d="M5 9v10h14V9M10 13h4"/>')
IC.setdefault("v3w-cat", '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>')
IC.setdefault("v3w-kbd", '<rect x="3" y="5" width="18" height="11" rx="1.5"/><path d="M7 9h1M11 9h1M15 9h1M8 12.5h8M9 19l3 2 3-2"/>')
IC.setdefault("v3w-up", '<path d="M6 15l6-6 6 6"/>')
IC.setdefault("v3w-cloud", '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.2 11 3.5 3.5 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>')

CAT_IC = {"person": "person", "nation": "flag", "faction": "shield", "place": "place", "term": "book", "event": "event"}
CATS = [("person", "인물"), ("nation", "국가"), ("faction", "세력"), ("place", "장소"), ("term", "용어"), ("event", "사건")]
CAT_NAME = dict(CATS)

# 예시 세계 「은빛 궁전의 밤」 — 즐겨찾기 먼저, 그다음 최근 고친 순(앱 정렬 그대로)
PAGES = [
    ("에드먼드 그레이", "person", "butler", True, "연회장 집사. 서른 해째 은 식기를 맡았다.", "궁전 시종단"),
    ("은 식기 도난", "event", None, True, "연회 다음 날 아침, 은 식기 넷이 사라졌다.", None),
    ("리안", "person", "detective", False, "왕궁에 불려 온 탐정.", None),
    ("식기장", "place", "cabinet", False, "연회장 옆 은 식기 보관장.", None),
    ("마거릿 인", "person", "maid", False, "식기장 열쇠를 맡은 하녀.", "궁전 시종단"),
    ("실버리움", "term", "silver", False, "녹으면 틈으로 스미는 은.", None),
    ("동쪽 회랑", "place", "hall", False, "식기장으로 이어지는 복도.", None),
    ("왕비 엘리너", "person", None, False, "연회를 연 왕비.", None),
    ("궁전 시종단", "faction", None, False, "궁전 살림을 맡은 시종들.", None),
]

LINK = "#c3bdf0"   # 앱의 링크색(남보라) 자리 — 글자에만

CSS = r"""
/* ── 내용 칸(위 막대 아래) ── */
.v3w-pg{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:8px 13px 0}
.v3w-pg.sc{overflow-y:auto;scrollbar-width:none}.v3w-pg.sc::-webkit-scrollbar{display:none}

/* kit의 `.v3-s button{background:none;padding:0}`이 알약 바깥 테를 지운다 — 이 모듈 안에서만 되살림 */
.v3-s .v3w-chips button.v3-pill,.v3-s .v3w-chip button.v3-pill{background:var(--b);padding:1px}
/* ── 목록: 분류 칩 줄(가로 넘김) ── */
.v3w-chips{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;margin:8px -13px 10px;padding:0 13px}
.v3w-chips::-webkit-scrollbar{display:none}
.v3w-chips .v3-pill>span{font:400 11.5px/1 var(--fs);padding:0 15px;gap:4px}
.v3w-chips .v3-pill .ic{opacity:.8}
/* ── 목록: 카드 격자(폰 2칸) ── */
.v3w-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.v3w-card{min-height:118px;padding:9px 9px 7px;cursor:pointer;display:flex;flex-direction:column;gap:3px;
  filter:drop-shadow(0 1px 1px rgba(0,0,0,.55)) drop-shadow(1px 3px 5px rgba(0,0,0,.3))}
.ph.lt .v3w-card{filter:drop-shadow(0 1px 1px rgba(0,0,0,.18)) drop-shadow(1px 3px 5px rgba(0,0,0,.12))}
.v3w-card .hd{display:flex;align-items:center;gap:6px;font-size:9px;color:#5f5f66}
.v3w-card .ti{display:flex;align-items:center;gap:3px;font:400 13.5px/1.3 var(--fsr);color:#1c1c20;margin-top:2px}
.v3w-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3w-card .ds{font-size:11px;line-height:1.4;color:#45454b;height:31px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.v3w-card .af{display:flex;align-items:center;gap:3px;font-size:9px;color:#55555c;height:15px;margin-top:auto}
/* 작은 초상 = 흰 테 사진 카드 / 없으면 새긴 액자 배지 */
.v3w-pt{flex:none;background:#e8e7e4;padding:2px;box-shadow:0 1px 2px rgba(0,0,0,.35)}
.v3w-pt svg.art{display:block}
.v3w-bd{flex:none;width:25px;height:25px}
.v3w-card .v3w-bd{background:#cfcfd2;color:#3a3a40;box-shadow:inset 0 0 0 1px #6c6c73,inset 0 0 0 3px #cfcfd2,inset 0 0 0 3.6px #a3a3a8}
.v3w-fav{color:#ececee;flex:none}.ph.lt .v3w-fav{color:#1c1c20}
.v3w-card .v3w-fav{color:#2a2a2f}
.ph.lt .v3w-fav{color:#1c1c20}
.v3w-empty{grid-column:1/-1;text-align:center;padding:40px 18px 0;display:none}
.v3w-empty b{display:block;font:400 15px/1.35 var(--fsr);color:#e6e6e8;margin-bottom:6px}
.v3w-empty span{font-size:11px;color:#8d8d94;line-height:1.5}
.ph.lt .v3w-empty b{color:#1c1c20}.ph.lt .v3w-empty span{color:#5f5f66}
.v3w-fbl{font-weight:400}

/* ── 문서: 머리 ── */
.v3w-head{display:flex;gap:12px;align-items:flex-start}
.v3w-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.v3w-head h3{margin:0;display:flex;align-items:center;gap:5px;font:400 21px/1.25 var(--fd);color:#ececee}
.v3w-head .v3w-sb{font-size:11.5px;line-height:1.45;color:#a3a3aa}
.v3w-aff{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:#a3a3aa}
.v3w-a{color:#c3bdf0;text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.v3w-a.b{font-weight:600}
.v3w-tags{display:flex;gap:5px;flex-wrap:wrap}
.v3w-tag{font-size:9.5px;color:#a3a3aa;border:1px solid #4a4a50;padding:2px 9px;border-radius:999px}
.ph.lt .v3w-head h3{color:#141416}.ph.lt .v3w-head .v3w-sb,.ph.lt .v3w-aff,.ph.lt .v3w-tag{color:#55555c}.ph.lt .v3w-tag{border-color:#b9b8b2}
.ph.lt .v3w-a{color:#4f47b8}
/* 인포박스 — 폰: 가는 괘선 표 */
.v3w-ib{border:1px solid #3a3a40;margin-top:12px;background:#121215}
.v3w-ib .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid #2a2a2f;font-size:11px;color:#e2e2e5}
.v3w-ib .r:first-of-type{border-top:0}
.v3w-ib .r.v3w-lkr{min-height:38px}
.v3w-ib .r i{font-style:normal;font-size:9px;color:#8d8d94;width:66px;flex:none}
.ph.lt .v3w-ib{background:#f6f5f2;border-color:#c9c8c2}.ph.lt .v3w-ib .r{border-color:#dcdbd5;color:#1c1c20}.ph.lt .v3w-ib .r i{color:#6a6a70}
/* 블록 */
.v3w-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;border-bottom:1px solid #3a3a40;font:400 16px/1.3 var(--fsr);color:#ececee}
.v3w-sec .no{margin-right:7px}
.v3w-sec .tx{flex:1}
.v3w-sec .v3w-fold{width:38px;height:38px;display:grid;place-items:center;color:#85858c;margin-right:-8px}
.v3w-p{font-size:12px;line-height:1.65;color:#dcdce0;margin:8px 0 0}
.v3w-fn{color:#c3bdf0;font-size:9px;vertical-align:super;font-weight:600}
.v3w-q{display:flex;gap:11px;margin-top:10px}
.v3w-q::before{content:"";width:2.5px;flex:none;background:rgba(200,200,206,.5)}
.v3w-q div{font:400 12.5px/1.6 var(--fsr);color:#e2e2e5}
.v3w-q small{display:block;font:10px var(--fs);color:#8d8d94;margin-top:3px}
.v3w-co{border:1px solid #3a3a40;padding:8px 10px;margin-top:10px;background:#121215}
.v3w-co .h{display:flex;align-items:center;gap:7px;font:400 12px var(--fsr);color:#ececee}
.v3w-co .h .ic{color:#cfcfd3}
.v3w-co p{margin:4px 0 0 25px;font-size:11px;line-height:1.55;color:#c9c9ce}
.ph.lt .v3w-sec{color:#141416;border-color:#c9c8c2}.ph.lt .v3w-p{color:#26262b}.ph.lt .v3w-q div{color:#1c1c20}
.ph.lt .v3w-co{background:#f6f5f2;border-color:#c9c8c2}.ph.lt .v3w-co .h{color:#141416}.ph.lt .v3w-co p{color:#3a3a40}
/* 아래쪽: 각주 · 관계 · 연루된 사건 */
.v3w-h{font:400 16px/1.3 var(--fsr);color:#ececee;margin:16px 0 4px}
.v3w-h.s{font-size:13px;color:#a3a3aa;margin-top:10px}
.v3w-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:#dcdce0;padding:4px 0;border-top:1px solid #3a3a40}
.v3w-fl b{color:#c3bdf0;font-weight:600;width:30px;flex:none}
.v3w-rl{display:flex;align-items:center;min-height:38px;border-top:1px solid #2a2a2f;gap:10px}
.v3w-rl .n{flex:1;font:400 12.5px var(--fsr);color:#ececee;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3w-rl .l{font-size:11px;color:#c3bdf0}
.v3w-ev{display:flex;gap:8px;min-height:38px;border-top:1px solid #2a2a2f;padding:6px 0;align-items:flex-start}
.v3w-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:#e2e2e5;line-height:1.4}
.v3w-ev .n{font:400 12.5px/1.3 var(--fsr);color:#ececee}
.v3w-ev .n small{display:block;font:9.5px var(--fs);color:#8d8d94;margin-top:2px}
.ph.lt .v3w-h{color:#141416}.ph.lt .v3w-h.s{color:#55555c}.ph.lt .v3w-fl{color:#26262b;border-color:#c9c8c2}
.ph.lt .v3w-rl,.ph.lt .v3w-ev{border-color:#dcdbd5}.ph.lt .v3w-rl .n,.ph.lt .v3w-ev .n{color:#141416}.ph.lt .v3w-ev .t{color:#1c1c20}
.ph.lt .v3w-fl b,.ph.lt .v3w-fn,.ph.lt .v3w-rl .l{color:#4f47b8}
/* ⋮ 메뉴(먹 판) */
.v3w-menu{position:absolute;right:6px;top:70px;width:184px;z-index:6;background:#0b0b0d;border:1px solid #3a3a40;padding:4px 10px;box-shadow:0 14px 30px rgba(0,0,0,.6);display:none}
.v3w-menu .v3-li:last-child{border-bottom:0}
.ph.v3w-menuon .v3w-menu{display:block}
.ph.v3w-menuon .v3w-mt{color:#f2f2f4}
.v3w-mt{cursor:pointer}

/* ── 편집 ── */
.v3w-chip{margin-top:10px}
.v3w-chip .v3-pill>span{font:400 11.5px/1 var(--fs)}
.v3w-edit{position:relative;margin-top:8px;padding:2px 0 4px;font-size:12px;line-height:1.65;color:#e6e6e8}
.v3w-edit .cur{display:inline-block;width:1.5px;height:14px;background:#e6e6e8;vertical-align:-2px;margin:0 1px;animation:v3blink 1s steps(1) infinite}
body.rm .v3w-edit .cur{animation:none}
@media (prefers-reduced-motion:reduce){.v3w-edit .cur{animation:none}}
.v3w-ed .v3w-pg{bottom:248px}
.v3w-ed .ph.v3w-sheet .v3w-pg{bottom:210px}
.v3w-tb{position:absolute;left:0;right:0;bottom:210px;height:38px;background:#0d0d0f;border-top:1px solid #3a3a40;display:flex;align-items:center;padding:0 2px 0 4px;z-index:4;overflow-x:auto;scrollbar-width:none}
.v3w-tb::-webkit-scrollbar{display:none}
.v3w-tb .v3w-tl{height:38px;display:flex;align-items:center;gap:3px;padding:0 7px;font-size:11px;color:#e2e2e5;flex:none;cursor:pointer;white-space:nowrap}
.v3w-tb .sp{flex:1}
.v3w-tb .kb{width:38px;height:38px;display:grid;place-items:center;color:#c9c9ce;flex:none}
.v3w-kb{position:absolute;left:0;right:0;bottom:0;height:210px;background:#1d1d21;z-index:4;display:grid;place-items:center;font-size:9px;color:#6a6a70}
/* 블록 넣기 판(글쇠판 자리, 같은 높이) */
.v3w-bs{position:absolute;left:0;right:0;bottom:0;height:210px;background:#0b0b0d;border-top:1px solid #3a3a40;z-index:5;padding:0 9px;display:none}
.v3w-bs .hd{display:flex;align-items:center;height:40px;padding-left:4px}
.v3w-bs .hd b{flex:1;font:400 13px var(--fsr);color:#ececee}
.v3w-bs .x{width:38px;height:38px;display:grid;place-items:center;color:#c9c9ce;cursor:pointer}
.v3w-tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.v3w-tile{min-height:72px;display:flex!important;flex-direction:column;align-items:flex-start!important;justify-content:flex-start;gap:2px;padding:8px 6px 6px 8px;cursor:pointer}
.v3w-tile b{font-weight:400;font-size:11px;line-height:1.25;color:#e6e6e8;white-space:nowrap;letter-spacing:-.02em}
.v3w-tile i{font-style:normal;font-size:9px;line-height:1.3;color:#8d8d94;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v3w-ed .ph.v3w-sheet .v3w-bs{display:block}
.v3w-ed .ph.v3w-sheet .v3w-tb,.v3w-ed .ph.v3w-sheet .v3w-kb{display:none}

/* ── 펼친 화면: 오른쪽 먹 칸 ── */
.v3w-wl{position:absolute;left:0;top:50px;bottom:0;right:244px;overflow:hidden;padding:14px 26px 0 22px}
.v3w-wr{position:absolute;right:0;top:50px;bottom:0;width:244px;background:#0b0b0d;border-left:1px solid #3a3a40;padding:12px 12px 0;overflow:hidden}
.v3w-wr .v3w-ib{margin-top:0;background:transparent}
.v3w-ibh{display:flex;align-items:center;gap:9px;padding:9px 10px;border-bottom:1px solid #3a3a40}
.v3w-ibh b{display:block;font:400 15px/1.25 var(--fd);color:#ececee}
.v3w-ibh small{display:block;font:400 10px var(--fsr);color:#a3a3aa;margin-top:1px}
.v3w-ibh .v3-eng{width:30px;height:30px;flex:none}
.v3w-wr .v3w-h{margin:9px 0 2px}.v3w-wr .v3w-h.s{margin-top:6px}
"""


# ───────── 부품 ─────────

def portrait(kind, px):
    return f'<span class="v3w-pt">{art(kind, px - 4, px - 4)}</span>'


def badge(cat, px=25, isz=14):
    return f'<span class="v3-eng v3w-bd" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.5)}</span>'


def fav_star(sz=12):
    return f'<span class="v3w-fav">{ic("star", sz)}</span>'


def card(p):
    title, cat, pic, fav, desc, aff = p
    lead = portrait(pic, 25) if pic else badge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="v3w-card v3-paper" data-k="{cat}">'
            f'<div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav_star(11) if fav else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def chips(sel=None):
    n = {c: sum(1 for p in PAGES if p[1] == c) for c, _ in CATS}
    out = [pill(f"전체 {len(PAGES)}", cls="on" if sel is None else "", attrs='data-c="all"')]
    for c, name in CATS:
        out.append(pill(f"{name} {n[c]}", icon=CAT_IC[c], cls="on" if sel == c else "", attrs=f'data-c="{c}"'))
    return '<div class="v3w-chips">' + "".join(out) + "</div>"


def list_body(sel=None):
    cards = "".join(card(p) for p in PAGES if sel is None or p[1] == sel)
    label = f"새 {CAT_NAME[sel]} 문서" if sel else "새 문서"
    return ('<div class="v3-s">' + top("위키", lead="menu", save="저장됨")
            + '<div class="v3w-pg">' + find("이름 · 본문 검색") + chips(sel)
            + f'<div class="v3w-grid">{cards}<div class="v3w-empty"><b></b><span></span></div></div></div>'
            + fab(f'<b class="v3w-fbl">{label}</b>', style="right:12px;bottom:16px")
            + '</div>')


def doc_top(save="저장됨", locked=True, menu_hook=False):
    t = top("에드먼드 그레이", small="위키 · 인물", lead="back", save=save,
            right=(("star", True), ("lock" if locked else "unlock"), "more"))
    if menu_hook:
        # ⋮ 를 누르면 메뉴(시안 안에서 눌러 보기)
        i = t.rfind('<span class="ib">')
        t = t[:i] + '<span class="ib v3w-mt" data-w="menu">' + t[i + len('<span class="ib">'):]
    return t


def head():
    return ('<div class="v3w-head">' + portrait("butler", 57)
            + '<div class="col"><h3>에드먼드 그레이' + fav_star(14) + '</h3>'
            + '<div class="v3w-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="v3w-aff">{ic("shield", 14, 1.5)}소속 <span class="v3w-a b">궁전 시종단</span></div>'
            + '<div class="v3w-tags"><span class="v3w-tag">#집사</span><span class="v3w-tag">#용의자</span></div>'
            + '</div></div>')


INFO = [("나이", "쉰둘", False), ("직책", "연회장 집사", False), ("소속", "궁전 시종단", True),
        ("맡은 일", "은 식기 · 식기장 열쇠", False), ("처음 나옴", "1장 · 연회", False)]


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = ('<div class="v3w-ibh">' + f'<span class="v3-eng">{ic("person", 15, 1.5)}</span>'
             + '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r{" v3w-lkr" if lk else ""}"><i>{k}</i>'
                + (f'<span class="v3w-a b">{v}</span>' if lk else v) + '</div>' for k, v, lk in rows)
    return f'<div class="v3w-ib">{h}{r}</div>'


def section(no, title):
    return (f'<div class="v3w-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="v3w-fold">{ic("v3w-up", 16, 1.5)}</span></div>')


P1 = ('서른 해째 <span class="v3w-a">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="v3w-fn">[1]</span>')


def menu_panel():
    return ('<div class="v3w-menu">'
            + li("추리 보드에서 보기", icon="nodes") + li("프로필 변경", icon="person")
            + li("분류 변경", icon="v3w-cat") + li("보관", icon="v3w-archive")
            + li("삭제", icon="trash", cls="danger") + '</div>')


# ───────── 화면 ─────────

def wiki_list():
    return phone(list_body(), "board", True, cls="v3 v3w-list",
                 label="① 위키 목록 — 분류 칩으로 거르기 (눌러 보기)",
                 sub="위에서부터 찾기 칸 · 분류 칩 줄(가로 넘김) · 카드 두 칸 · 「새 문서」 — 순서와 글은 앱 그대로. 카드 = 회백 종이 한 장, 초상 = 흰 테 사진(없으면 분류 배지). "
                     "칩을 누르면 그 분류만 남고 아래 단추가 「새 인물 문서」처럼 바뀐다. 고른 칩을 다시 누르면 전체. 「국가 0」은 빈 상태 글.")


def doc_view():
    body = ('<div class="v3-s">' + doc_top(menu_hook=True)
            + '<div class="v3w-pg" style="padding-top:12px">' + head() + infobox()
            + section(1, "개요") + f'<p class="v3w-p">{P1}</p>'
            + section(2, "연회 다음 날")
            + '<p class="v3w-p">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p>'
            + '</div>' + menu_panel() + '</div>')
    return phone(body, "board", True, cls="v3 v3w-doc",
                 label="② 인물 문서 — 잠김(보기 모드) · ⋮ 눌러 보기",
                 sub="머리(초상 72dp · 제목 · ★ · 한 줄 설명 · 소속 · #태그) → 인포박스(괘선 표, 라벨 회색 9px · 값 11px) → 섹션 · 문단. "
                     "잠김이라 「기본 정보 · 인포박스」 칩은 없다(앱 그대로). 위 막대 ⋮ → 추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제.")


def doc_bottom():
    body = ('<div class="v3-s">' + doc_top()
            + '<div class="v3w-pg" style="padding-top:2px">'
            + '<div class="v3w-q"><div>「자물쇠는 제가 직접 잠갔습니다.」<small>— 2장, 리안에게</small></div></div>'
            + f'<div class="v3w-co"><div class="h">{ic("v3w-warn", 16, 1.5)}주의</div><p>식기장 열쇠는 둘. 하나는 마거릿 인이 맡았다.</p></div>'
            + '<div class="v3w-h">각주</div><div class="v3w-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="v3w-h">관계</div>'
            + '<div class="v3w-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="v3w-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="v3w-h s">이 문서를 가리키는 관계</div>'
            + '<div class="v3w-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="v3w-h">연루된 사건</div>'
            + '<div class="v3w-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '</div></div>')
    return phone(body, "board", True, cls="v3",
                 label="③ 같은 문서 아래쪽 — 각주 · 관계 · 연루된 사건",
                 sub="본문 끝(인용 · 콜아웃) 다음 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 그대로). 각 줄 38px 이상, 누르면 그 문서로. "
                     "링크 · 각주 번호 · 관계 이름은 앱 링크색 자리(남보라 글자). 사건 시점은 앱의 금 글씨를 흰 굵은 글로(열린 질문).")


def doc_edit():
    tools = [("블록", "v3w-addbox", "sheet"), ("링크", "link", ""), ("각주", "sup", ""), ("유형 변경", "v3w-swap", "")]
    tb = ('<div class="v3w-tb">' + "".join(
        f'<span class="v3w-tl"{f" data-w={a}" if a else ""}>{ic(i, 16, 1.5)}{n}</span>' for n, i, a in tools)
        + f'<span class="sp"></span><span class="kb">{ic("v3w-kbd", 17, 1.5)}</span></div>')
    tiles = [("문단", "본문 글", "v3w-para"), ("섹션 제목", "1. 2.", "v3w-title"), ("소제목", "2.1", "v3w-sub"),
             ("인용", "출처 한 줄", "quote"), ("콜아웃", "비망록 · 주의 · 미확인", "v3w-info"), ("이미지", "자르고 캡션", "v3w-image"),
             ("추리 보드", "읽기 전용 창", "nodes"), ("색상 시안지", "색 · 이름", "v3w-swatch")]
    tl = "".join(f'<span class="v3-eng v3w-tile" data-w="pick">{ic(i, 17, 1.5)}<b>{n}</b><i>{s}</i></span>' for n, s, i in tiles)
    bs = (f'<div class="v3w-bs"><div class="hd"><b>블록 넣기 · 커서 아래에</b><span class="x" data-w="close">{ic("x", 17, 1.5)}</span></div>'
          f'<div class="v3w-tiles">{tl}</div></div>')
    body = ('<div class="v3-s">' + doc_top(save="저장 중", locked=False)
            + '<div class="v3w-pg" style="padding-top:2px">'
            + infobox(INFO[3:])
            + f'<div class="v3w-chip">{pill("기본 정보 · 인포박스", icon="pen")}</div>'
            + section(1, "개요")
            + '<div class="v3w-edit">서른 해째 <span class="v3w-a">식기장</span>의 은 식기를 맡아 온 집사. 연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="v3w-fn">[1]</span><span class="cur"></span></div>'
            + '</div>' + tb + '<div class="v3w-kb">키보드</div>' + bs + '</div>')
    return phone(body, "board", True, cls="v3 v3w-ed",
                 label="④ 편집 — 자물쇠 풀림 · 「블록」 눌러 보기",
                 sub="자물쇠가 풀리면 바로 고침: 인포박스 아래 「기본 정보 · 인포박스」 칩이 나오고, 글을 누르면 글쇠판 위 48dp 막대(블록 · 링크 · 각주 · 유형 변경 … 키보드 내리기). "
                     "「블록」을 누르면 글쇠판 자리에 같은 높이로 「블록 넣기」 판(새긴 액자 타일 4 × 2), ✕ 또는 타일을 누르면 돌아온다. [[ 를 치면 막대 위에 문서 후보 — 앱 그대로.")


def list_light():
    return phone(list_body("person"), "board", False, cls="v3",
                 label="⑤ 밝게 — 「인물」 칩을 고른 목록",
                 sub="판 · 막대만 회백으로 뒤집고 종이 카드 · 사진 · 알약은 그대로. 고른 칩은 진한 테, 아래 단추는 「새 인물 문서」.")


def wide_doc():
    rows = ('<div class="v3w-h">관계</div>'
            '<div class="v3w-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="v3w-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="v3w-h s">이 문서를 가리키는 관계</div>'
            '<div class="v3w-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            '<div class="v3w-h">연루된 사건</div>'
            '<div class="v3w-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="v3w-wl">' + head()
            + section(1, "개요") + f'<p class="v3w-p">{P1}</p>'
            + section(2, "연회 다음 날")
            + '<div class="v3w-q"><div>「자물쇠는 제가 직접 잠갔습니다.」<small>— 2장, 리안에게</small></div></div>'
            + '<div class="v3w-h">각주</div><div class="v3w-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '</div>')
    right = '<div class="v3w-wr">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    t = top("에드먼드 그레이", small="위키 · 인물", lead="back", save="저장됨",
            right=(("star", True), "lock", "more"), top_px=0)
    body = '<div class="v3-s">' + t + left + right + '</div>'
    return wide(body, "board", True, label="⑥ 펼친 화면 — 왼쪽 본문 + 오른쪽 먹 칸",
                sub="600dp 이상이면 앱 그대로 두 칸: 왼쪽 머리 · 본문 · 각주, 오른쪽(min(40%, 320dp)) 인포박스 · 관계 · 연루된 사건. "
                    "오른쪽 칸 = 게임 인물 화면의 가는 먹 칸. 인포박스는 여기서만 머리 띠(분류 배지 · 제목 · 「인물」)가 붙는다. 앱의 왼쪽 패널은 이 그림에선 생략.").replace('class="pf wide"', 'class="pf wide v3"', 1)


JS = r"""<script>(()=>{
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.v3w-list .ph').forEach(ph=>{
  let sel=null;
  const fl=ph.querySelector('.v3w-fbl'), em=ph.querySelector('.v3w-empty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.v3w-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fl.textContent=sel?('새 '+NAMES[sel]+' 문서'):'새 문서';
    em.style.display=n?'none':'block';
    if(!n){em.querySelector('b').textContent='아직 '+NAMES[sel]+' 문서가 없어요';em.querySelector('span').textContent='오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.';}
  });
});
document.querySelectorAll('.pf.v3w-doc .ph').forEach(ph=>{
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-w=menu]')){ph.classList.toggle('v3w-menuon');return;}
    ph.classList.remove('v3w-menuon');
  });
});
document.querySelectorAll('.pf.v3w-ed .ph').forEach(ph=>{
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-w]'); if(!a) return;
    if(a.dataset.w==='sheet') ph.classList.add('v3w-sheet');
    else if(a.dataset.w==='close'||a.dataset.w==='pick') ph.classList.remove('v3w-sheet');
  });
});
})();</script>"""


REF = [
    ("바탕 · 위 막대", "무늬 없는 숯빛 판 + 먹 띠 · 새긴 액자 ≡/← · 작은 글 위 세리프 제목 · 점선 괘선", "인물 화면의 어둡게 깐 판 · 단서판 위 막대", "목록: ≡ · 위키 · 저장 상태 / 문서: ← · 제목 + 「위키 · 인물」 · 저장 상태 · ☆ · 자물쇠 · ⋮"),
    ("목록 카드", "회백 종이 한 장(겹테) + 흰 테 작은 초상, 제목 세리프 13.5px · 설명 11px 2줄 · 소속 9px", "단서판 종이 · 사진 카드", "카드 격자(폭 ÷ 168dp) · 초상 32dp 또는 분류 배지 · 분류 이름 · 제목 · ★ · 설명 2줄 · 소속"),
    ("분류 칩", "양 끝 뾰족한 알약 38px, 고른 것 = 밝은 테(on), 가로 넘김", "인물 화면 모서리 깎인 알약", "「전체 N」 + 분류 칩(아이콘), 다시 누르면 전체, FAB 글이 따라 바뀜"),
    ("새 문서", "떠 있는 새긴 액자 단추", "단서판 액자 단추", "FAB 「새 문서」 / 「새 <분류> 문서」 → 새 문서 시트(NewDocSheet)"),
    ("문서 머리", "흰 테 사진 초상 57px(72dp) · 큰 세리프 제목 · 회색 설명 · 소속 링크 · 가는 테 #태그", "인물 화면의 인물 그림 + 이름", "초상 · 제목 · ★ · 한 줄 설명 · 소속(48dp 줄) · 태그"),
    ("인포박스", "폰: 가는 괘선 표(라벨 회색 9px · 값 11px, 줄 32px · 링크 줄 38px) / 펼침: 오른쪽 먹 칸 안, 머리 띠(배지 · 제목 · 분류)", "인물 화면 오른쪽 가는 먹 칸", "빈 값 줄 숨김 · 링크 값은 누르면 그 문서 · 폰은 머리 띠 생략"),
    ("본문 블록", "섹션 = 세리프 + 번호 + 아래 괘선 + 접기 / 인용 = 왼쪽 가는 줄 + 세리프 / 콜아웃 = 가는 테 먹 상자", "무채 괘선(단서판 서랍)", "섹션 제목 · 소제목 · 인용 · 콜아웃 · 이미지 · 노드 · 링크 · 색상 시안지 · 문단, 꾹 = 블록 메뉴"),
    ("각주 · 관계 · 사건", "세리프 소제목 + 가는 괘선 줄(38px 이상), 관계 이름 · 각주 번호 남보라 글", "서랍 목록의 괘선 줄", "각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건"),
    ("⋮ 메뉴", "먹 판 + 괘선 줄 46px, 삭제만 위험 글", "Evidence Repository 서랍 판", "추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제"),
    ("편집 막대 · 블록 판", "먹 띠 38px(48dp) · 블록 판 = 먹 판 + 새긴 액자 타일 4 × 2", "단서판 액자 칸", "블록 · 링크 · 각주 · 유형 변경 · 키보드 내리기 / 「블록 넣기 · 커서 아래에」, 판과 막대는 번갈아"),
    ("금", "즐겨찾기 금 별(앱에 있던 금, 유지)만. 인포박스 위 금 선 · 사건 시점 금 글씨는 무채로", "—", "앱은 인포박스 위 2dp 금 선 · 사건 시점 금 글씨 · 인포박스 머리 금 라벨"),
    ("움직임", "새로 더한 것 없음. 사건 문서를 보관한 순간 가운데 금 리본 띠(앱 효과 그대로, 이 시안엔 자리만 적음)", "—", "CaseSolvedBand(금 리본 1.8초 + 은 줄기)"),
]


SECTIONS = [
    {"id": "v3-wiki", "nav": "위키", "title": "위키 — 겉은 인물 화면 · 단서판 종이, 쓰는 법은 지금 앱",
     "lede": "목록 · 문서 · 편집의 구성 · 글 · 누르는 순서는 지금 앱 위키(코드 기준) 그대로 두고, 겉모습만 게임 인물(장비) 화면과 단서판 종이 문법으로 바꿨다. "
             "목록 카드는 회백 종이 한 장, 초상은 흰 테 사진, 인포박스는 폰에서 가는 괘선 표 · 펼친 화면에서 오른쪽 먹 칸. 누르는 것 48dp, 글 14sp 이상.",
     "items": [wiki_list(), doc_view(), doc_bottom(), doc_edit(), list_light(), wide_doc()],
     "notes": '<h3 style="margin-top:20px">실물에서 가져온 것 · 앱에서 그대로 둔 것</h3>' + ref_table(REF)
              + '<p class="note v3-ref"><b>열린 질문</b> · 앱의 금은 즐겨찾기 별 말고도 인포박스 위 2dp 선 · 사건 시점 글씨 · 인포박스 머리 라벨에 있다. 3판 금 규칙(두 군데 + 별)에 맞춰 이 시안에선 무채로 그렸다 — 앱에 반영할 때 그대로 뺄지 정해 주세요.</p>'
              + '<p class="note v3-ref"><b>출처</b> · 프레임: YouTube C0hyZBXbsv4 「COMPLETE Silver Palace Beginners Guide」 3:20 인물 화면, allthings.how 단서판 갤러리(이미지 © Elementa Games). 캡처는 넣지 않았다. '
                ' 앱: feature/wiki/impl WikiListScreen.kt · PageDetailScreen.kt · PageParts.kt · BlockList.kt · Blocks.kt · EditorChrome.kt · EventParts.kt · Solved.kt, core/ui AppCopy.kt.</p>'
              + JS},
]
