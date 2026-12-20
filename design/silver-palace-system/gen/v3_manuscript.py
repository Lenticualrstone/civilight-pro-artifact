"""3판 — 원고(장 편집기 + 장 목록). 게임 대화 화면 문법(판 없는 자막 · 선택지 알약)으로 겉만 바꾸고, 구성 · 흐름은 지금 앱(feature/scenario) 그대로.

지금 앱(바꾸지 않는 것):
- 장 편집기 위 막대: ← · 장 제목(누르면 「장 제목 수정」) + 「원고」 · 저장 상태(저장 순간 물결) — Editor.kt EditorTopBar 579
- 본문: 최신 블록이 아래(reverseLayout, Editor.kt 468). 대사(화자 초상 · 이름 · 글) · 지침(점선 테) · 장면(띠) — Blocks.kt BlockBody
  짧게 누름 = 아무 일 없음([[링크]]만 열림), 길게 = 블록 메뉴, 길게 누른 채 움직이기 = 순서 바꾸기 — Blocks.kt 148
- 블록 메뉴: 수정 · (지금 종류 빼고) ○○로 변경 · 위로 옮기기 · 아래로 옮기기 · 아래에 삽입 · 괘선 · 삭제 — Editor.kt BlockMenu 642
- 삭제 확인 「블록을 삭제할까요?」 → 「블록을 삭제했어요」 + 되돌리기 — Editor.kt 536 · 368
- 입력 묶음: (수정 중 + 취소 / 「…」 아래에 삽입 중 + 끝내기) · 대사 · 지침 · 장면 · [왼쪽 칸 · 입력칸 · 보내기] — Composer.kt 89–344
  왼쪽 칸: 대사 = 화자 초상(누르면 화자 메뉴), 지침 = 문서 연결 클립, 장면 = 없음(입력칸이 그 자리까지)
- 화자 메뉴: 「이 장의 화자 · 최근 쓴 순」 → 「인물」 → 이름 없음 · 새 인물… — Pickers.kt SpeakerMenu 55
- 원고 목록: ≡ · 「원고」 · 저장 상태, 장 줄(제목 · 「블록 N · 마지막 줄」 2줄 · ⋮), FAB 「새 장」 — Manuscript.kt 72 · 198
- 펼친 화면: 프로젝트 패널(280dp, 늘 보임) + 편집기. 편집기 칸이 840dp보다 좁으면 장 목록 칸은 없다 — Editor.kt 124, Root.kt
"""
from base import ic, phone, wide, IC
from v3_kit import (top, pill, fab, toast, ref_table, art)

PREFIX = "v3m-"
USES_DM = False

# 앱 아이콘 자리(Material Outlined)에 맞춘 선 아이콘 — 이 모듈에서만
IC.setdefault("v3m_swap", '<path d="M5 9h13l-4-4M19 15H6l4 4"/>')
IC.setdefault("v3m_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("v3m_down", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("v3m_ins", '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>')
IC.setdefault("v3m_send", '<path d="M4 12l16-7-6 16-3-7z"/><path d="M11 14l9-9"/>')
IC.setdefault("v3m_cloud", '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>')
IC.setdefault("v3m_noname", '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>')
IC.setdefault("v3m_padd", '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>')
IC.setdefault("v3m_box", '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>')
IC.setdefault("v3m_dash", '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="4" y="15" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/>')
IC.setdefault("v3m_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1.1 5.8L12 16.8l-5.3 2.8 1.1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("v3m_tune", '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>')
IC.setdefault("v3m_note", '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>')

CSS = r"""
/* ═════ 원고 ═════ 바탕은 무늬 없는 숯빛. 본문은 대화 자막 문법(판 없음) */
.v3m-bd{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,100px);clip-path:inset(0 -40px -600px -40px);display:flex;flex-direction:column;justify-content:flex-end;gap:6px;padding:0 10px 8px}
/* 대사 — 판 없는 자막: 작은 이름 + 글. 화자 초상은 앱 그대로 */
.v3m-b{position:relative;flex:none;padding:3px;border-radius:2px}
.v3m-dl{display:flex;gap:8px;align-items:flex-start}
.v3m-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:0 0 0 1px #5a5a61;background:#2b2b30;display:grid;place-items:center;font:400 12px var(--fsr);color:#d6d6da}
.v3m-av svg.art{display:block;width:100%;height:100%}
.v3m-dl .cl{flex:1;min-width:0}
.v3m-nm{display:block;font-size:9.5px;line-height:1.3;color:#9a9aa1;letter-spacing:.04em;margin:1px 0 1px}
.v3m-tx{font-size:12.5px;line-height:1.55;color:#e8e8ea}
/* 지침 — 앱처럼 가는 점선 테 */
.v3m-dr{border:1px dashed #66666d;padding:6px 10px;font-size:11px;line-height:1.5;color:#a9a9b0}
/* 장면 — 앱의 띠 자리 = 새긴 액자 띠 + 세리프 */
.v3m-sc{display:block!important;place-items:unset;padding:9px 12px;font:600 12.5px/1.5 var(--fsr);color:#ececee;letter-spacing:.01em}
.v3m-lk{color:#c9c3e8;text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
/* 들린 블록(블록 메뉴가 열린 것) — 앱: 그림자 + 1.01배 */
.v3m-b.lift{z-index:4;background:#1b1b1f;transform:scale(1.01);box-shadow:0 8px 18px rgba(0,0,0,.6),0 0 0 1px #2c2c31}
/* 고른 블록(수정 중 · 삽입 기준) — 금 꺾쇠(.v3-sel) */
.v3m-b .v3-sel{inset:-3px}
.v3m-b.gone{display:none}
.v3m-bd.mo{z-index:6}

/* 블록 메뉴 · 화자 메뉴 — 먹 판 + 가는 괘선 줄(앱의 떠 있는 메뉴 자리) */
.v3m-menu{position:absolute;z-index:6;width:196px;padding:4px 10px;box-shadow:0 14px 30px rgba(0,0,0,.6);border:1px solid #3a3a40}
.v3m-menu .v3-li{cursor:pointer;padding:0 2px}
.v3m-menu .v3-li:last-child{border-bottom:0}
.v3m-menu .v3-li.off{opacity:.38}
.v3m-menu hr{margin:0;height:1px;background:#3a3a40}
.v3m-menu .ml{font-size:9px;color:#85858c;padding:8px 2px 3px}
.v3m-menu .v3-li .v3m-av{width:26px;height:26px}
.v3m-menu .v3-li .ck{color:#ececee;display:grid;place-items:center;width:20px}
.v3m-bm{left:30px;top:calc(100% + 4px)}
.v3m-bm[data-t=dl] .to-dl,.v3m-bm[data-t=dr] .to-dr,.v3m-bm[data-t=sc] .to-sc{display:none}
.v3m-spk{left:6px;bottom:calc(100% + 4px);width:206px}

/* 입력 묶음 — 아래 고정 */
.v3m-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:#0d0d0f;border-top:1px solid #2a2a2f;padding:6px 10px 9px;display:flex;flex-direction:column;gap:6px}
.v3m-ctx{display:flex;align-items:center;gap:7px;height:38px;background:#1a1a1e;padding-left:10px;font-size:11px;color:#dcdce0}
.v3m-ctx .ic{color:#9a9aa1;flex:none}
.v3m-ctx b{flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3m-mode{display:flex;gap:4px}
.v3m-mode .v3-pill>span{padding:0 17px}
.v3m-ir{display:flex;align-items:flex-end;gap:0}
.v3m-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) .06s}
.v3m-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.v3m-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.5px #d6d6da}
.v3m-who .v3m-av{width:30px;height:30px;box-shadow:none}
.v3m-att{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;border:1px solid #77777e;background:#141416;color:#d6d6da;opacity:0;transform:scale(.6)}
.v3m-cp[data-m=dr] .v3m-who{opacity:0;transform:scale(.6);pointer-events:none}
.v3m-cp[data-m=dr] .v3m-att{opacity:1;transform:none}
.v3m-cp[data-m=sc] .v3m-slot{width:0;transition-delay:.06s}
.v3m-cp[data-m=sc] .v3m-slot>*{opacity:0;transform:scale(0);pointer-events:none}
/* 입력칸 — 모양이 보낼 블록을 따른다(앱 그대로): 대사 = 양 끝 뾰족한 알약 · 지침 = 점선 · 장면 = 새긴 액자 */
.v3m-fd{flex:1;min-width:0;background:#6e6e75;padding:1px;
  clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.v3m-fi{min-height:36px;display:flex;align-items:center;padding:6px 18px;font-size:12px;line-height:1.45;color:#e8e8ea;background:#121215;
  clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.v3m-fi>span{min-width:0}
.v3m-fi .pt{color:#77777e;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3m-fi .cur{display:inline-block;width:1px;height:14px;background:#e8e8ea;margin-left:1px;vertical-align:-2px;animation:v3blink 1s steps(1) infinite}
.v3m-cp[data-m=dr] .v3m-fd{background:none;clip-path:none;padding:0;border:1px dashed #85858c}
.v3m-cp[data-m=dr] .v3m-fi{clip-path:none;padding:6px 12px}
.v3m-cp[data-m=sc] .v3m-fd{background:#a5a5ac;clip-path:polygon(3px 0,calc(100% - 3px) 0,100% 3px,100% calc(100% - 3px),calc(100% - 3px) 100%,3px 100%,0 calc(100% - 3px),0 3px)}
.v3m-cp[data-m=sc] .v3m-fi{clip-path:polygon(3px 0,calc(100% - 3px) 0,100% 3px,100% calc(100% - 3px),calc(100% - 3px) 100%,3px 100%,0 calc(100% - 3px),0 3px);
  box-shadow:inset 0 0 0 2px #121215,inset 0 0 0 2.6px #45454b;padding:6px 12px;font-family:var(--fsr);font-weight:600}
.v3m-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:#1f1f23;color:#6e6e75}
.v3m-send.go{background:#dcdbd7;color:#17171a}
body.rm .v3m-fi .cur{animation:none}
@media (prefers-reduced-motion:reduce){.v3m-fi .cur{animation:none}.v3m-slot,.v3m-slot>*{transition:none}}

/* 저장 상태(아이콘 + 글) */
.v3m-sv{display:inline-flex;align-items:center;gap:3px}

/* 원고 목록 — 가는 괘선 줄(앱의 머리카락 선) */
.v3m-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding-top:3px}
.v3m-ch{position:relative;display:flex;align-items:center;min-height:52px;padding:7px 2px 7px 13px;margin:0 0 0;cursor:pointer}
.v3m-ch::after{content:"";position:absolute;left:13px;right:13px;bottom:0;border-bottom:1px solid #26262b}
.v3m-ch .tx{flex:1;min-width:0}
.v3m-ch .tx b{display:block;font:400 13.5px/1.35 var(--fsr);color:#ececee;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3m-ch .tx i{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-style:normal;font-size:11px;line-height:1.45;color:#9a9aa1;margin-top:1px}
.v3m-ch .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:#a9a9b0;cursor:pointer}
.v3m-ch.sel{background:#1d1d21}
.v3m-ch .v3-sel{inset:2px 6px}
.v3m-cm{right:10px;top:calc(100% - 6px);width:178px}
.v3m-cm[hidden]{display:none}

/* 펼친 화면 — 프로젝트 패널(앱: 반대 색 띠 280dp) = 먹 판 서랍 */
.v3m-pp{position:absolute;left:0;top:0;bottom:0;width:213px;background:#0b0b0d;border-right:1px solid #3a3a40;padding:12px 10px 8px;display:flex;flex-direction:column}
.v3m-pp h4{margin:0 4px;font:400 17px/1.25 var(--fd);color:#ececee}
.v3m-pp .rl{width:36px;height:1px;background:#55555c;margin:7px 4px 10px}
.v3m-pp .sq{display:flex;gap:6px;margin-bottom:8px}
.v3m-pp .sq .v3-eng{flex:1;height:38px}
.v3m-pp .v3-find{height:38px;margin-bottom:4px}
.v3m-pi{position:relative;display:flex;align-items:center;gap:9px;min-height:38px;padding:0 8px;font-size:11px;color:#cfcfd3}
.v3m-pi .ic{color:#9a9aa1;flex:none}
.v3m-pi.sel{background:#1d1d21;color:#f2f2f4}
.v3m-pi.sel .ic{color:#ececee}
.v3m-pi .v3-sel{inset:0}
.v3m-pi .n{width:14px;text-align:right;font:400 11px var(--fsr);color:#85858c;flex:none}
.v3m-pi .w{margin-left:auto;font-size:9px;color:#9a9aa1;display:flex;align-items:center;gap:4px}
.v3m-pi .w::before{content:"";width:6px;height:6px;border-radius:50%;box-shadow:0 0 0 1px #d6d6da}
.v3m-pp .lb{font-size:9px;color:#85858c;margin:8px 8px 2px}
.v3m-pi .t{margin-left:auto;font-size:9px;color:#9a9aa1;font-weight:600}
.v3m-sc2{flex:1;min-height:0;overflow:hidden}
.v3m-pp .ft{margin-top:auto;border-top:1px solid #26262b;padding-top:2px}
.v3m-ed{position:absolute;left:213px;right:0;top:0;bottom:0}

/* 상태별 보이기(눌러 보는 휴대폰) */
.v3m-live .v3m-spk[hidden],.v3m-dm [hidden]{display:none!important}

/* ── 밝게 ── */
.ph.lt .v3m-av{box-shadow:0 0 0 1px #9a9aa0;background:#dcdbd5;color:#2a2a2f}
.ph.lt .v3m-nm{color:#66666d}
.ph.lt .v3m-tx{color:#1c1c20}
.ph.lt .v3m-dr{border-color:#8a8a90;color:#4a4a50}
.ph.lt .v3m-sc{color:#141416}
.ph.lt .v3m-lk{color:#4b44a8}
.ph.lt .v3m-b.lift{background:#f4f3f0;box-shadow:0 8px 18px rgba(0,0,0,.18),0 0 0 1px #d4d3cd}
.ph.lt .v3m-menu{border-color:#c9c8c2;box-shadow:0 14px 30px rgba(0,0,0,.18)}
.ph.lt .v3m-menu hr{background:#c9c8c2}
.ph.lt .v3m-menu .ml{color:#6a6a70}
.ph.lt .v3m-menu .v3-li .ck{color:#1c1c20}
.ph.lt .v3m-cp{background:#f4f3f0;border-color:#d4d3cd}
.ph.lt .v3m-ctx{background:#e4e3de;color:#26262b}
.ph.lt .v3m-ctx .ic{color:#55555c}
.ph.lt .v3m-who{box-shadow:inset 0 0 0 1.5px #1c1c20}
.ph.lt .v3m-att{border-color:#77777e;background:#fff;color:#2a2a2f}
.ph.lt .v3m-fd{background:#77777e}
.ph.lt .v3m-fi{background:#fff;color:#1c1c20}
.ph.lt .v3m-fi .pt{color:#85858c}
.ph.lt .v3m-fi .cur{background:#1c1c20}
.ph.lt .v3m-cp[data-m=dr] .v3m-fd{background:none;border-color:#77777e}
.ph.lt .v3m-cp[data-m=sc] .v3m-fd{background:#6c6c73}
.ph.lt .v3m-cp[data-m=sc] .v3m-fi{box-shadow:inset 0 0 0 2px #fff,inset 0 0 0 2.6px #b9b8b2}
.ph.lt .v3m-send{background:#e4e3de;color:#9a9aa0}
.ph.lt .v3m-send.go{background:#1c1c20;color:#f4f3f0}
.ph.lt .v3m-ch::after{border-color:#d4d3cd}
.ph.lt .v3m-ch .tx b{color:#141416}
.ph.lt .v3m-ch .tx i{color:#5f5f66}
.ph.lt .v3m-ch .mo{color:#55555c}
.ph.lt .v3m-ch.sel{background:#e0dfda}
.ph.lt .v3m-pp{background:#f6f5f2;border-color:#c9c8c2}
.ph.lt .v3m-pp h4{color:#141416}
.ph.lt .v3m-pi{color:#26262b}.ph.lt .v3m-pi.sel{background:#e0dfda;color:#141416}
"""

# ── 예시 장 「사라진 은 식기」 (오래된 것 → 최신 순, 최신이 아래) ──
PORTRAIT = {"에드먼드 그레이": "butler", "리안": "detective", "마거릿 인": "maid", "왕비 엘리너": None}
BLOCKS = [
    ("a1", "sc", None, "연회장, 자정 무렵"),
    ("a2", "dr", None, "에드먼드가 식탁 끝의 은 식기를 하나씩 센다."),
    ("b1", "dl", "에드먼드 그레이", "연회는 끝났습니다. 은 식기는 제가 직접 세어 식기장에 넣겠습니다."),
    ("b2", "sc", None, "연회 다음 날 아침, [[식기장]] 앞"),
    ("b3", "dr", None, "마거릿이 빈 칸을 가리키며 한 걸음 물러선다."),
    ("b4", "dl", "마거릿 인", "어젯밤 마지막으로 문을 닫은 건 분명 저예요."),
    ("b5", "dl", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."),
    ("b6", "dr", None, "리안이 자물쇠를 들여다보다 [[동쪽 회랑]] 쪽 창을 돌아본다."),
    ("b7", "dl", "리안", "자물쇠는 처음부터 잠겨 있었군요. 그렇다면 은은 [[실버리움]]처럼 틈으로 스며 나간 겁니다."),
]


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="v3m-av"{st}>{inner}</span>'


def linked(t):
    import re
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="v3m-lk">\1</span>', t)


def preview(b):
    """앱 preview(): 「이름: 글」 18자 + …"""
    _, t, who, text = b
    raw = (f"{who}: " if t == "dl" else "") + text.replace("[[", "").replace("]]", "")
    return raw[:18] + "…" if len(raw) > 18 else raw


def block(b, cls="", extra=""):
    bid, t, who, text = b
    c = f'v3m-b{(" " + cls) if cls else ""}'
    pv = preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="v3m-dl">{av(who)}<div class="cl"><span class="v3m-nm">{who}</span>'
                 f'<div class="v3m-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="v3m-dr">{linked(text)}</div>'
    else:
        inner = f'<div class="v3-eng v3m-sc">{linked(text)}</div>'
    return f'<div class="{c}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}<span class="v3-sel"></span>{extra}</div>'


def body(blocks=BLOCKS, lift=None, sel=None, menu="", cb=96, gone=(), style=""):
    out = []
    for b in blocks:
        if b[0] in gone:
            continue
        cls = []
        if b[0] == lift:
            cls.append("lift")
        if b[0] == sel:
            cls.append("on")
        out.append(block(b, " ".join(cls), menu if b[0] == lift else ""))
    mo = " mo" if (lift and menu) else ""
    return f'<div class="v3m-bd{mo}" style="--cb:{cb}px;{style}">{"".join(out)}</div>'


def save_html(state="저장됨"):
    return f'<span class="v3m-sv">{ic("v3m_cloud", 13, 1.5)}{state}</span>'


def topbar(title="사라진 은 식기", lead="back", top_px=24):
    return top(title, small="원고", lead=lead, save=save_html(), top_px=top_px)


def li_(label, icon, cls="", end="", attrs=""):
    return (f'<div class="v3-li{(" " + cls) if cls else ""}" {attrs}><span class="ico">{ic(icon, 17, 1.5)}</span>'
            f'<span class="tx">{label}</span>{end}</div>')


def block_menu(t="dl", up=False):
    rows = (li_("수정", "pen", attrs='data-a="edit"')
            + li_("대사로 변경", "v3m_swap", "to-dl")
            + li_("지침으로 변경", "v3m_swap", "to-dr")
            + li_("장면으로 변경", "v3m_swap", "to-sc")
            + li_("위로 옮기기", "v3m_up")
            + li_("아래로 옮기기", "v3m_down")
            + li_("아래에 삽입", "v3m_ins")
            + "<hr>"
            + li_("삭제", "trash", "danger", attrs='data-a="del"'))
    return f'<div class="v3-pn v3m-menu v3m-bm{" up" if up else ""}" data-t="{t}">{rows}</div>'


def speaker_menu(current="리안", hidden=False):
    def person(n):
        ck = f'<span class="ck">{ic("check", 16, 1.8)}</span>' if n == current else '<span class="ck"></span>'
        return (f'<div class="v3-li" data-who="{n}"><span class="ico">{av(n, 26)}</span>'
                f'<span class="tx">{n}</span>{ck}</div>')
    rows = ('<div class="ml">이 장의 화자 · 최근 쓴 순</div>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<hr><div class="ml">인물</div>' + person("왕비 엘리너")
            + '<hr>' + li_("이름 없음", "v3m_noname", attrs='data-who=""') + li_("새 인물…", "v3m_padd"))
    return f'<div class="v3-pn v3m-menu v3m-spk"{" hidden" if hidden else ""}>{rows}</div>'


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, spk=""):
    """ctx = ("edit", "수정 중", "취소") 또는 ("ins", "「…」 아래에 삽입 중", "끝내기")."""
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="v3m-ctx">{ic("pen" if k == "edit" else "v3m_ins", 15, 1.5)}<b>{label}</b>{pill(act)}</div>'
    modes = "".join(pill(n, cls="on" if m == mode else "", attrs=f'data-m="{m}"') for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = (f'<span>{text}<span class="cur"></span></span>' if text else f'<span class="pt">{ph}</span>')
    send = "v3m-send go" if text else "v3m-send"
    return (f'<div class="v3m-cp" data-m="{mode}">{spk}{c}<div class="v3m-mode">{modes}</div>'
            f'<div class="v3m-ir"><div class="v3m-slot"><span class="v3m-who" data-a="who">{av(who)}</span>'
            f'<span class="v3m-att">{ic("clip", 18, 1.5)}</span></div>'
            f'<div class="v3m-fd"><div class="v3m-fi">{fd}</div></div><span class="{send}">{ic("v3m_send", 17, 1.5)}</span></div></div>')


# ── ① 장 편집기 기본(눌러 보기) ──
def ed_live():
    b = ('<div class="v3-s">' + topbar() + body(cb=96)
         + composer("dl", "리안", spk=speaker_menu(hidden=True)) + '</div>')
    return phone(b, "board", True, cls="v3 v3m-live",
                 label="① 장 편집기 — 대사 · 지침 · 장면 (눌러 보기)",
                 sub="본문은 앱처럼 최신 블록이 아래. 대사 = 판 없는 자막(초상 · 작은 이름 · 글), 지침 = 가는 점선 테, 장면 = 새긴 액자 띠 + 세리프. "
                     "아래 알약 「대사 · 지침 · 장면」을 누르면 왼쪽 칸(화자 초상 → 문서 연결 클립 → 없음)과 입력칸 모양 · 자리 글이 앱 그대로 바뀐다(칸이 줄어드는 0.24초도 앱 효과 그대로). "
                     "대사일 때 초상을 누르면 화자 메뉴. 위 막대 「저장됨」 밑 물결(저장 순간)은 앱 효과 그대로.")


# ── ② 블록 길게 → 블록 메뉴(→ 삭제 확인) ──
def ed_menu():
    dlg = ('<div class="v3-dim" hidden></div><div class="v3-pn dlg v3m-del" style="top:236px" hidden>'
           f'<h4>블록을 삭제할까요?</h4><p class="d" style="font-size:11px;color:#b5b5bb;margin-top:8px" data-pv>「{preview(BLOCKS[2])}」</p>'
           '<p class="d" style="font-size:10px">삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.</p>'
           f'<div style="display:flex;justify-content:flex-end;gap:6px;margin-top:12px">{pill("취소", attrs="data-a=no")}{pill("삭제", cls="danger", attrs="data-a=yes")}</div></div>')
    tst = toast("블록을 삭제했어요", action="되돌리기", style="bottom:108px").replace('class="v3-toast"', 'class="v3-toast" hidden', 1)
    b = ('<div class="v3-s">' + topbar() + body(lift="b1", menu=block_menu("dl"), cb=96)
         + composer("dl", "리안") + dlg + tst + '</div>')
    return phone(b, "board", True, cls="v3 v3m-dm",
                 label="② 블록을 길게 → 블록 메뉴 (눌러 보기)",
                 sub="길게 누른 블록이 살짝 들리고 그 자리에 먹 판 메뉴: 수정 · (지금 종류 빼고) 지침으로 · 장면으로 변경 · 위로 · 아래로 옮기기 · 아래에 삽입 · 괘선 · 삭제. "
                     "「삭제」 → 「블록을 삭제할까요?」 → 삭제 → 괘선 사이 알림 「되돌리기」. 다른 블록을 길게 누르면 메뉴가 옮겨 간다. 짧게 누름은 앱처럼 아무 일 없음(링크만), 길게 누른 채 움직이면 순서 바꾸기.")


# ── ③ 화자 메뉴 ──
def ed_speaker():
    b = ('<div class="v3-s">' + topbar() + body(cb=96)
         + composer("dl", "리안", spk=speaker_menu()) + '</div>')
    return phone(b, "board", True, cls="v3",
                 label="③ 화자 초상을 누름 → 화자 메뉴",
                 sub="초상 위로 먹 판 메뉴: 「이 장의 화자 · 최근 쓴 순」 → 「인물」 → 이름 없음 · 새 인물…, 지금 화자에 ✓. 초상이 없는 인물은 이름 첫 글자(앱 그대로). 메뉴 줄 46px.")


# ── ④ 원고(장) 목록 ──
CHAPTERS = [
    ("연회의 밤", "블록 31 · 왕비 엘리너: 오늘 밤의 은 식기는 선왕께서 남기신 것이에요. 하나도 빠짐없이 돌려놓으세요."),
    ("사라진 은 식기", "블록 24 · 리안: 자물쇠는 처음부터 잠겨 있었군요. 그렇다면 은은 실버리움처럼 틈으로 스며 나간 겁니다."),
    ("동쪽 회랑", "블록 12 · 회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩."),
    ("집사의 알리바이", "블록 3 · 에드먼드 그레이: 열쇠는 밤새 제 허리춤에 있었습니다."),
    ("왕비의 편지", "비어 있음"),
]


def ch_menu(i, n):
    return (f'<div class="v3-pn v3m-menu v3m-cm"{"" if i == 2 else " hidden"}>'
            + li_("제목 수정", "pen")
            + li_("위로 옮기기", "v3m_up", "off" if i == 0 else "")
            + li_("아래로 옮기기", "v3m_down", "off" if i == n - 1 else "")
            + li_("보관", "v3m_box") + '</div>')


def ch_rows(sel=None, menus=True):
    out = []
    for i, (t, s) in enumerate(CHAPTERS):
        mo = f'<span class="mo" data-a="more">{ic("more", 18, 1.6)}</span>{ch_menu(i, len(CHAPTERS))}' if menus else ""
        st = '<span class="v3-sel on"></span>' if sel == i else ""
        out.append(f'<div class="v3m-ch{" sel" if sel == i else ""}"><span class="tx"><b>{t}</b><i>{s}</i></span>{mo}{st}</div>')
    return "".join(out)


def ms_list():
    b = ('<div class="v3-s">' + top("원고", lead="menu", save=save_html())
         + f'<div class="v3m-ls">{ch_rows()}</div>'
         + fab("새 장", style="right:14px;bottom:18px") + '</div>')
    return phone(b, "board", True, cls="v3 v3m-cl",
                 label="④ 원고 — 장 목록 (⋮ 눌러 보기)",
                 sub="위 막대 ≡ · 「원고」 · 저장 상태. 장 줄 = 세리프 제목 + 「블록 N · 마지막 줄」 두 줄 + ⋮, 줄 사이 가는 괘선(앱의 머리카락 선). "
                     "⋮ → 제목 수정 · 위로 · 아래로 옮기기 · 보관(맨 위 줄은 「위로」가 흐림). 떠 있는 액자 단추 「새 장」은 앱의 FAB 자리 그대로.")


# ── ⑤ 밝게 — 수정 중 ──
def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = ('<div class="v3-s">' + topbar() + body(sel="b5", cb=151)
         + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt) + '</div>')
    return phone(b, "board", False, cls="v3",
                 label="⑤ 밝게 — 블록 메뉴 「수정」 뒤(수정 중)",
                 sub="고친 블록은 금 꺾쇠(앱은 보라 테). 입력 묶음 위에 「수정 중」 + 취소, 입력칸에 그 블록 글과 화자, 보내기 = 「수정 내용 저장」. 판 · 막대만 회백으로 뒤집고 문법은 그대로.")


# ── ⑥ 펼친 화면 ──
def wide_ed():
    panel = ('<div class="v3m-pp"><h4>은빛 궁전의 밤</h4><div class="rl"></div>'
             f'<div class="sq"><span class="v3-eng">{ic("book", 17, 1.5)}</span><span class="v3-eng">{ic("set", 17, 1.5)}</span><span class="v3-eng">{ic("v3m_staro", 16, 1.5)}</span></div>'
             f'<span class="v3-eng v3-find">{ic("search", 15, 1.5)}이 프로젝트 검색</span>'
             f'<div class="v3m-pi">{ic("v3m_dash", 16, 1.5)}개요</div>'
             f'<div class="v3m-pi sel">{ic("v3m_note", 16, 1.5)}원고<span class="v3-sel on"></span></div>'
             f'<div class="v3m-pi">{ic("nodes", 16, 1.5)}추리 보드</div>'
             f'<div class="v3m-pi">{ic("wiki", 16, 1.5)}위키</div>'
             f'<div class="v3m-pi">{ic("v3m_staro", 16, 1.5)}즐겨찾기<span class="t">2</span></div>'
             '<div class="v3m-sc2"><div class="lb">장</div>'
             '<div class="v3m-pi"><span class="n">1</span>연회의 밤</div>'
             '<div class="v3m-pi sel"><span class="n">2</span>사라진 은 식기<span class="w">쓰는 중</span><span class="v3-sel on"></span></div>'
             '<div class="v3m-pi"><span class="n">3</span>동쪽 회랑</div>'
             '<div class="v3m-pi"><span class="n">4</span>집사의 알리바이</div>'
             '<div class="v3m-pi"><span class="n">5</span>왕비의 편지</div>'
             '<div class="lb">최근 위키 문서</div>'
             '<div class="v3m-pi">실버리움</div><div class="v3m-pi">에드먼드 그레이</div></div>'
             f'<div class="ft"><div class="v3m-pi">{ic("v3m_tune", 16, 1.5)}앱 설정</div></div></div>')
    ins = "「" + preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="v3m-ed">' + topbar(top_px=0)
          + body(sel="b6", cb=140, style="top:50px;padding:0 14px 8px")
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')
    b = '<div class="v3-s">' + panel + ed + '</div>'
    return wide(b, "board", True, h=500, label="⑥ 펼친 화면 — 프로젝트 패널 + 편집기 (아래에 삽입 · 지침)",
                sub="앱 그대로 넓은 창(Expanded, 840dp 이상)에서는 프로젝트 패널(280dp)이 늘 보이고 편집기는 남은 칸 전부. 이 너비(편집기 칸 약 560dp)는 장 목록 칸이 생기는 840dp · 읽기 폭 720dp보다 좁아 본문은 양옆 16dp 여백으로 꽉 찬다(그보다 넓은 화면에서만 읽기 폭이 가운데로). "
                    "패널 = 먹 판 서랍, 지금 자리(원고 · 지금 장)는 금 꺾쇠. 편집기는 블록 메뉴 「아래에 삽입」 뒤 — 기준 블록 금 꺾쇠, 「…」 아래에 삽입 중 + 끝내기, 지침이라 왼쪽 칸은 문서 연결 클립.").replace('class="pf wide"', 'class="pf wide v3"', 1)


JS = r"""<script>(()=>{
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
/* ① 종류 알약 · 화자 메뉴 */
document.querySelectorAll('.pf.v3m-live .ph').forEach(ph=>{
  const cp=ph.querySelector('.v3m-cp'), menu=ph.querySelector('.v3m-spk'), pt=ph.querySelector('.v3m-fd .pt'), who=ph.querySelector('.v3m-who');
  let cur='리안';
  const setPh=()=>{pt.textContent=PH[cp.dataset.m](cur);};
  ph.addEventListener('click',e=>{
    const m=e.target.closest('[data-m]'), w=e.target.closest('[data-who]');
    if(m&&m.classList.contains('v3-pill')){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.v3m-mode .v3-pill').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;setPh();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('[data-who] .ck').forEach(c=>c.innerHTML='');
      const ck=w.querySelector('.ck'); if(ck) ck.innerHTML='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
      const a=w.querySelector('.v3m-av'); who.innerHTML=a?a.outerHTML:'<span class="v3m-av">?</span>';
      menu.hidden=true;setPh();return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;return;}
    if(!e.target.closest('.v3m-spk')) menu.hidden=true;
  });
});
/* ② 길게 = 블록 메뉴 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.v3m-dm .ph').forEach(ph=>{
  const bd=ph.querySelector('.v3m-bd'), menu=ph.querySelector('.v3m-bm'), dim=ph.querySelector('.v3-dim'), dlg=ph.querySelector('.v3m-del'), tst=ph.querySelector('.v3-toast');
  let lifted=bd.querySelector('.v3m-b.lift'), gone=null, timer=null;
  const place=b=>{ /* 아래에 자리가 있으면 아래, 없으면 위, 둘 다 없으면 화면 안으로 밀어 넣기(앱의 떠 있는 메뉴처럼) */
    const H=ph.querySelector('.scr').clientHeight-bd.offsetTop-6, h=menu.offsetHeight, bt=b.offsetTop, bh=b.offsetHeight;
    let t=bh+4;
    if(bt+bh+4+h>H) t=(bt-4-h>=0)?-4-h:Math.max(-bt,H-h-bt);
    menu.style.top=t+'px';};
  const close=()=>{menu.hidden=true;bd.classList.remove('mo');if(lifted)lifted.classList.remove('lift');};
  const open=b=>{if(lifted)lifted.classList.remove('lift');lifted=b;b.classList.add('lift');b.appendChild(menu);menu.dataset.t=b.dataset.t;
    menu.hidden=false;bd.classList.add('mo');place(b);};

  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.v3m-b');if(!b||e.target.closest('.v3m-bm'))return;clearTimeout(timer);timer=setTimeout(()=>open(b),450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>bd.addEventListener(t,()=>clearTimeout(timer)));
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」';menu.hidden=true;bd.classList.remove('mo');dim.hidden=false;dlg.hidden=false;return;}
    if(a&&a.dataset.a==='no'){dim.hidden=true;dlg.hidden=true;close();return;}
    if(a&&a.dataset.a==='yes'){dim.hidden=true;dlg.hidden=true;close();gone=lifted;gone.classList.add('gone');tst.hidden=false;return;}
    if(e.target.closest('.v3-toast .v3-pill')){if(gone)gone.classList.remove('gone');gone=null;tst.hidden=true;return;}
    if(e.target.closest('.v3m-bm')){close();return;}
    if(!e.target.closest('.v3m-b')) close();
  });
});
/* ④ ⋮ 메뉴 */
document.querySelectorAll('.pf.v3m-cl .ph').forEach(ph=>{
  ph.addEventListener('click',e=>{
    const mo=e.target.closest('[data-a=more]');
    ph.querySelectorAll('.v3m-cm').forEach(m=>{m.hidden=!(mo&&m.parentElement===mo.parentElement&&m.hidden);});
  });
});
})();</script>"""


REF = [
    ("위 막대", "먹 띠 + 새긴 액자 ← · 세리프 장 제목 · 「원고」 작은 글 · 저장 상태 + 점선 괘선", "먹 위 막대 + 액자 아이콘 + 점선(단서판 · 메뉴)", "← · 장 제목(누르면 「장 제목 수정」) · 「원고」 · 저장 상태 · 저장 순간 물결. <b>(자리)</b> 앱은 제목 아래 「원고」, 3판 공통 막대는 작은 글이 위"),
    ("대사", "판 없는 자막: 원형 초상 28px · 이름 9.5px · 글 12.5px(16sp)", "대화 자막(작은 이름 + 글, 바탕 판 없음)", "초상 · 이름 · 맨 글(말풍선 없음)"),
    ("지침", "가는 점선 테, 글 11px(14sp)", "— (기본 층)", "점선 테 상자"),
    ("장면", "새긴 액자 띠 + 세리프 12.5px", "새긴 액자(모서리 깎인 네모 + 겹선)", "띠(반대 색 면) · 세리프"),
    ("[[링크]]", "남보라 밑줄 글", "— (추리 보드 관계 이름과 같은 색)", "남보라 밑줄, 누르면 그 문서"),
    ("블록 메뉴 · 화자 메뉴 · ⋮", "먹 판 + 가는 괘선 줄 46px · 삭제만 붉은 글", "「Evidence Repository」 서랍", "떠 있는 메뉴(같은 항목 · 같은 순서)"),
    ("삭제 확인 · 알림", "먹 판 창 + 알약(취소 · 삭제) / 괘선 사이 알림 + 되돌리기", "선택지 알약 · 괘선 알림", "「블록을 삭제할까요?」 · 「블록을 삭제했어요」 되돌리기"),
    ("종류 고르기", "양 끝 뾰족한 알약 셋, 고른 것 밝은 테", "대화 선택지 알약", "대사 · 지침 · 장면 세그먼트(왼쪽, 보내기 위는 비움)"),
    ("입력칸", "대사 = 뾰족한 알약 · 지침 = 점선 · 장면 = 새긴 액자", "알약 · 액자", "대사 알약 · 지침 점선 · 장면 각진 굵은 테 — 모양이 모드를 따름"),
    ("보내기 · 지금 화자 · 고른 블록", "흰 원 · 흰 고리 · 금 꺾쇠", "주 버튼 흰 알약 · 고른 칸 금 꺾쇠", "<b>앱은 보라</b>(보내기 원 · 화자 고리 · 고른 블록 테)"),
    ("장 목록", "세리프 제목 + 두 줄 요약 + ⋮, 줄 사이 가는 괘선 · 액자 단추 「새 장」", "가는 괘선 줄 · 액자 단추", "제목 · 「블록 N · 마지막 줄」 · ⋮ · FAB 「새 장」"),
    ("펼친 화면", "프로젝트 패널 = 먹 판 서랍(지금 자리 금 꺾쇠) + 편집기", "서랍", "프로젝트 패널 280dp 늘 보임 · 편집기 칸 840dp 이상이면 장 목록 칸"),
    ("움직임", "새로 더한 것 없음", "—", "저장 순간 물결 · 블록 저장 순간 · 칸 줄어듦 0.24초 · 화자 고리 퍼짐 — 앱 효과 그대로"),
]


SECTIONS = [
    {"id": "v3-manuscript", "nav": "원고", "title": "원고 — 겉은 게임 대화 화면, 쓰는 법은 지금 앱",
     "lede": "장 편집기와 장 목록. 블록 종류 · 아래 입력 묶음 · 길게 눌러 여는 블록 메뉴 · 화자 메뉴 · 장 목록의 항목과 순서는 지금 앱 코드 그대로 두고, "
             "겉모습만 게임 대화 화면(판 없는 자막 · 선택지 알약)과 공통 먹 판으로 바꿨다. 원고 본문에는 종이 카드 · 점선 잇기 같은 단서판 문법을 쓰지 않았다(읽기 방해). "
             "누르는 것 38px(48dp) 이상, 대사 글 12.5px(16sp) · 지침 11px(14sp).",
     "items": [ed_live(), ed_menu(), ed_speaker(), ms_list(), ed_light(), wide_ed()],
     "notes": '<h3 style="margin-top:20px">실물에서 가져온 것 · 앱에서 그대로 둔 것</h3>' + ref_table(REF)
              + '<p class="note v3-ref"><b>정해 주실 것</b> · 앱에서 보라(「지금 · 나의 동작」)였던 보내기 원 · 지금 화자 고리 · 고른 블록 테를 3판은 흰 원 · 흰 고리 · 금 꺾쇠로 옮겼다(3판 색 규칙: 금은 두 군데뿐, 보라는 새 것 별과 링크만). 이대로 갈지, 보내기만은 보라로 둘지. '
                '또 3판 공통 위 막대는 작은 글이 제목 위라서 앱의 「장 제목 / 원고」 순서가 「원고 / 장 제목」으로 바뀐다 — 공통 막대를 따를지, 원고만 앱 순서로 둘지.</p>'
              + '<p class="note v3-ref"><b>출처</b> · 프레임: 대화 화면(판 없는 자막 · 선택지 알약 — 1판 조사 문서), allthings.how 단서판 갤러리의 「Evidence Repository」 서랍(이미지 © Elementa Games, 저장소에 넣지 않음). '
                '앱: feature/scenario Manuscript.kt(ManuscriptContent 72 · ChapterRow 198) · Editor.kt(ChapterContent 124 · 본문 468 · 알림 368 · 삭제 확인 536 · EditorTopBar 579 · BlockMenu 642) · Composer.kt(Composer 89 · ModeBar 147 · Field 285) · Blocks.kt(BlockItem 72 · 길게/끌기 148 · BlockBody 174) · Pickers.kt(SpeakerMenu 55) · Util.kt 103, app Root.kt 287(Expanded = 패널 늘 보임) · ProjectPanel.kt.</p>'
              + JS},
]
