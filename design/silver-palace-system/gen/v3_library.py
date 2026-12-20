"""3판 — 서재 + 서재 패널(왼쪽 서랍). 겉은 게임 단서판의 흰 테 사진 카드 · 「Evidence Repository」 서랍, 화면 구성 · 흐름은 지금 앱 그대로.

지금 앱(바꾸지 않는 것) — feature/home Library.kt · LibraryShelf.kt, app ProjectPanel.kt:
- 위 줄(고정): ≡(서재 패널) · 「CIVILIGHT」 글자표 · 파일 열기 아이콘 (Library.kt 277–284)
- 「서재」 + 「진행 중 N · 보관 M」 (LibraryShelf.kt 104)
- 이어 쓰기 카드: 표지 96×128 · 「이어 쓰기」 · 제목 · 「쓰는 중」 점 + 장 제목 · 날짜 · 원고 N장 · 위키 M / 마지막 블록 인용 / 「이어 쓰기」 단추 (257)
- 구역 머리 「진행 중」 + 「보관 N ›」 ↔ 「보관」 + 「진행 중 N ›」 (123, Library.kt 211–215)
- 폰 가로 책장(표지 104dp · 간격 14dp)은 이어 쓰기 카드의 작품을 뺀다(Library.kt 320). 즐겨찾기가 맨 앞.
- 책 한 칸: 표지 → 별(즐겨찾기) · 제목 두 줄 · 「쓰는 중」 점 · ⋮ → 날짜. 누르면 열기, 길게 또는 ⋮ = 메뉴(드롭다운, 446)
- 「새 프로젝트」 떠 있는 단추(258). 펼친 화면: 왼쪽 기둥(≡ · 글자표 · 서재 · 이어 쓰기) + 오른쪽(파일 열기 · 머리 · 격자 112dp)
- 서재 패널: Civilight · 짧은 선 → 사무소 · 서재(진행 중 N) · 즐겨찾기(N) · 조사 수첩 → 구분선 → 기밀 서고 → (빈 칸) → 웹에 연결 · 설정
"""
import json

from base import ic, phone, wide, IC
from v3_kit import (art, top, pill, fab, li, toast, ref_table)

PREFIX = "v3l-"
USES_DM = False

# 앱 아이콘 중 키트에 없는 것(이름에 접두사)
IC.setdefault("v3l_fopen", '<path d="M4 6a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v3"/><path d="M4 6v12h13l3-7H7l-3 7"/>')
IC.setdefault("v3l_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("v3l_unarch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>')
IC.setdefault("v3l_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("v3l_export", '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>')
IC.setdefault("v3l_del", '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>')
IC.setdefault("v3l_books", '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>')
IC.setdefault("v3l_qr", '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>')
IC.setdefault("v3l_more", '<circle cx="12" cy="5.5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="18.5" r="1.3"/>')
IC.setdefault("v3l_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("v3l_starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')

CSS = r"""
/* ═════ 3판 · 서재 ═════ */
.v3l-sc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
.v3l-ttl{padding:4px 16px 7px}
.v3l-ttl h2{margin:0;font:400 25px/1.15 var(--fd);color:#ececee}
.v3l-ttl .v3l-m{display:block;font-size:9.5px;color:#8d8d94;margin-top:2px}
/* 흰 테 사진 카드 — 표지(3:4) */
.v3l-cv{background:#e8e7e4;padding:3px;flex:none;filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.55)) drop-shadow(1px 4px 6px rgba(0,0,0,.35))}
.v3l-cv svg.art{display:block}
/* 이어 쓰기 — 먹 판 + 사진 카드 + 종이 한 장 */
.v3l-hero{margin:0 13px 9px;background:#0b0b0d;border:1px solid #3a3a40;padding:10px;cursor:pointer}
.v3l-hero .v3l-r1{display:flex;gap:12px}
.v3l-hero .v3l-inf{flex:1;min-width:0;padding-top:1px;display:flex;flex-direction:column;gap:3px}
.v3l-hero .v3l-lb{font-size:9.5px;color:#8d8d94}
.v3l-hero .v3l-t{font:400 16px/1.25 var(--fd);color:#ececee}
.v3l-hero .v3l-ch{display:flex;align-items:center;gap:5px;font-size:11px;color:#dcdce0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3l-hero .v3l-me{font-size:9.5px;color:#8d8d94;line-height:1.35}
.v3l-q{margin:7px 0 8px;padding:7px 10px 8px;font:400 11px/1.55 var(--fsr);color:#26262b;filter:drop-shadow(0 1px 1px rgba(0,0,0,.6))}
.v3l-q>div{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v3l-q b{font:600 9.5px var(--fs);color:#3a3a40;margin-right:6px}
.v3l-hero .v3-pill{display:block;width:100%;padding:1px}
/* 「쓰는 중」 점 — 앱 표식 그대로(markLine 테 + 옅은 속) */
.v3l-dot{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
/* 구역 머리 */
.v3l-hd{display:flex;align-items:center;justify-content:space-between;padding:0 6px 0 16px;position:relative}
.v3l-hd h3{margin:0;font:400 15px/1.2 var(--fsr);color:#ececee}
.v3l-hd .v3l-ac{height:38px;display:flex;align-items:center;gap:2px;padding:0 4px 0 10px;font-size:10.5px;color:#a9a9b0;cursor:pointer}
/* 가로 책장 · 책 한 칸 */
.v3l-shelf{display:flex;gap:11px;padding:3px 13px 0;align-items:flex-start}
.v3l-bk{position:relative;flex:none;cursor:pointer;touch-action:none}
.v3l-bk .v3l-cv{padding:3px 3px 0}
.v3l-bk .v3l-cp{position:relative;display:block;padding:4px 18px 4px 2px;font-size:11px;line-height:1.3;color:#232327}
.v3l-bk .v3l-cp .v3l-tl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v3l-bk .v3l-cp .v3l-st{display:inline-block;vertical-align:-1px;margin-right:2px;color:#76685A}
.v3l-bk .v3l-cp .v3l-dot{display:inline-block;vertical-align:0;margin-left:3px}
.v3l-bk .v3l-cp i{display:block;font-style:normal;font-size:9px;color:#66666d;margin-top:1px}
.v3l-bk .v3l-mo{position:absolute;right:-12px;top:-6px;width:38px;height:38px;display:grid;place-items:center;color:#55555c;cursor:pointer}
.v3l-empty{padding:20px 22px;text-align:center}
.v3l-empty b{display:block;font:400 13px/1.35 var(--fsr);color:#ececee}
.v3l-empty span{display:block;font-size:10px;color:#8d8d94;margin-top:4px;line-height:1.5}
/* 프로젝트 메뉴 — 표지에 붙어 뜨는 먹 판(앱의 드롭다운 자리) */
.v3l-mn{position:absolute;z-index:6;width:172px;background:#0b0b0d;border:1px solid #3a3a40;padding:2px 10px;box-shadow:0 14px 30px rgba(0,0,0,.6)}
.v3l-mn .v3-li{cursor:pointer;font-size:11.5px}
.v3l-mn .v3-li:last-child{border-bottom:0}
.v3l-mn .v3-li.danger .ico{color:#e7a0a0}
/* 서재 패널 — 「Evidence Repository」 서랍 */
.v3-pn.v3l-drw{display:flex;flex-direction:column;padding:34px 12px 10px}
.v3l-drw h4{padding-left:6px}
.v3l-drw .v3l-rl{width:38px;height:1px;background:#55555c;margin:8px 0 10px 6px}
.v3l-drw .v3-li{font-size:12px;padding:4px 6px;border-bottom:0}
.v3l-drw .v3-li .end{font-size:9.5px;color:#8d8d94}
.v3l-drw .v3-row{margin:0;font-size:12px;padding-left:10px;box-shadow:inset 3px 0 0 #4B3AA6}
.v3l-drw .v3-row .ico{width:20px;display:grid;place-items:center;color:#232327}
.v3l-drw .v3-row .end{font-size:9.5px;color:#55555c;min-width:0;height:auto;padding-right:6px}
.v3l-drw hr{margin:6px 6px}
.v3l-drw .v3l-sp{flex:1}
/* 첫 줄 아래 펼친 화면 */
.v3l-pil{position:absolute;left:21px;top:12px;bottom:18px;width:228px;display:flex;flex-direction:column;gap:12px}
.v3l-pil .v3l-wmr{display:flex;align-items:center;gap:6px}
.v3l-pil .v3l-wmr .v3l-wm{font:400 9px var(--fsr);letter-spacing:.32em;color:#a9a9b0}
.v3l-pil .v3l-ttl{padding:2px 0 0}
.v3l-pil .v3l-hero{margin:0;flex:1;display:flex;flex-direction:column;padding:12px 14px 14px}
.v3l-pil .v3l-hero .v3l-inf{gap:4px}
.v3l-pil .v3l-hero .v3l-cv{align-self:center;margin:6px 0 8px}
.v3l-pil .v3l-hero .v3l-gap{flex:1}
.v3l-pil .v3l-q>div{-webkit-line-clamp:4}
.v3l-rc{position:absolute;left:270px;right:0;top:0;bottom:0}
.v3l-rc .v3l-tools{display:flex;justify-content:flex-end;padding:5px 8px 0}
.v3l-rc .v3l-tools .v3l-ib{width:38px;height:38px;display:grid;place-items:center;color:#c9c9ce}
.v3l-rc .v3l-hd{padding:0 16px 0 0}
.v3l-grid{display:grid;grid-template-columns:repeat(3,106px);gap:15px;padding:8px 0 0}
.v3l-lead{width:38px;height:38px;flex:none}

/* 밝게 */
.ph.lt .v3l-ttl h2,.ph.lt .v3l-hd h3,.ph.lt .v3l-hero .v3l-t,.ph.lt .v3l-empty b{color:#141416}
.ph.lt .v3l-ttl .v3l-m,.ph.lt .v3l-hero .v3l-lb,.ph.lt .v3l-hero .v3l-me{color:#6a6a70}
.ph.lt .v3l-hero{background:#f6f5f2;border-color:#c9c8c2}
.ph.lt .v3l-hero .v3l-ch{color:#26262b}
.ph.lt .v3l-hd .v3l-ac{color:#4a4a50}
.ph.lt .v3l-cv{background:#fbfaf7;filter:drop-shadow(0 1px 1px rgba(0,0,0,.2)) drop-shadow(1px 3px 5px rgba(0,0,0,.14))}
.ph.lt .v3l-q{filter:drop-shadow(0 1px 1px rgba(0,0,0,.2))}
.ph.lt .v3l-mn{background:#f6f5f2;border-color:#c9c8c2;box-shadow:0 12px 26px rgba(0,0,0,.18)}
.ph.lt .v3l-mn .v3-li.danger,.ph.lt .v3l-mn .v3-li.danger .ico{color:#a33a3a}
.pf.v3l-pg .ph.lt .v3-top .wm,.ph.lt .v3l-pil .v3l-wmr .v3l-wm{color:#4a4a50}
.ph.lt .v3l-drw .v3l-rl{background:#b9b8b2}
.ph.lt .v3l-rc .v3l-tools .v3l-ib{color:#3a3a40}

/* 눌러 보기 상태 */
.v3l-live .v3l-mn{display:none}
.v3l-live .v3l-mn.on{display:block}
.v3l-live .v3-toast{display:none}
.v3l-live .v3-toast.on{display:flex}
"""

# ── 예시 세계(모든 화면이 같은 수: 진행 중 3 · 보관 1 · 즐겨찾기 1) ──
RECENT = "p1"
BOOKS = [  # 즐겨찾기가 맨 앞(favoritesFirst), 그다음 홈 순서
    {"id": "p2", "t": "왕립 감찰원 기록", "k": "archive", "d": "어제 23:12", "fav": True, "arch": False},
    {"id": "p1", "t": "은빛 궁전의 밤", "k": "palace", "d": "오늘 9:41", "fav": False, "arch": False},
    {"id": "p3", "t": "동쪽 회랑의 편지", "k": "letters", "d": "12월 14일", "fav": False, "arch": False},
    {"id": "p4", "t": "실버리움 연구 노트", "k": "lab", "d": "11월 30일", "fav": False, "arch": True},
]
COVER_W, COVER_H = 76, 101      # 폰 책장: 104dp 폭 = 82px, 흰 테 3px
GRID_W, GRID_H = 100, 133       # 펼친 화면 격자 칸 106px


def cover(kind, w, h):
    return f'<span class="v3l-cv">{art(kind, w, h)}</span>'


def book(b, w=COVER_W, h=COVER_H, writing=False):
    st = f'<span class="v3l-st">{ic("v3l_starf", 10, 1.2)}</span>' if b["fav"] else ""
    dot = '<span class="v3l-dot" title="쓰는 중"></span>' if writing else ""
    return (f'<div class="v3l-bk" data-id="{b["id"]}" style="width:{w + 6}px">'
            f'<div class="v3l-cv">{art(b["k"], w, h)}'
            f'<span class="v3l-cp"><span class="v3l-tl">{st}{b["t"]}{dot}</span><i>{b["d"]}</i>'
            f'<span class="v3l-mo" data-mo aria-label="메뉴">{ic("v3l_more", 16, 1.6)}</span></span></div></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def hero(pillar=False):
    lab = '<span class="v3l-lb">이어 쓰기</span>'
    title = '<span class="v3l-t">은빛 궁전의 밤</span>'
    ch = '<span class="v3l-ch"><span class="v3l-dot"></span>2장 · 연회 다음 날</span>'
    me = '<span class="v3l-me">오늘 9:41 · 원고 3장 · 위키 12</span>'
    from base import torn_clip
    q = (f'<div class="v3l-q v3-paper" style="clip-path:{torn_clip(18, 1.6, 7, "all")}"><div><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>')
    btn = pill("이어 쓰기", pr=True, icon="quill")
    if not pillar:
        return (f'<div class="v3l-hero" data-hero><div class="v3l-r1">{cover("palace", 70, 95)}'
                f'<div class="v3l-inf">{lab}{title}{ch}{me}</div></div>{q}{btn}</div>')
    return (f'<div class="v3l-hero"><div class="v3l-inf">{lab}{cover("palace", 104, 139)}{title}{ch}{me}</div>'
            f'<span class="v3l-gap"></span>{q}{btn}</div>')


def head(tab=0, active=3, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="v3l-hd"><h3>{t}</h3><span class="v3l-ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div>'


def topbar():
    return top("", lead="menu", wordmark="CIVILIGHT", right=("v3l_fopen",))


def library_body(tab=0, extra=""):
    return ('<div class="v3-s">' + topbar()
            + '<div class="v3l-sc"><div class="v3l-ttl"><h2>서재</h2><span class="v3l-m">진행 중 3 · 보관 1</span></div>'
            + hero() + head(tab) + f'<div class="v3l-shelf">{shelf_books(tab)}</div></div>'
            + fab("새 프로젝트", style="right:13px;bottom:14px") + extra + '</div>')


def menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(li("즐겨찾기 해제" if fav else "즐겨찾기에 추가", icon=("v3l_starf" if fav else "v3l_staro")).replace('class="v3-li"', 'class="v3-li" data-act="fav"', 1))
    rows.append(li("이름 · 소개 수정", icon="v3l_edit").replace('class="v3-li"', 'class="v3-li" data-act="ren"', 1))
    rows.append(li("파일로 내보내기", icon="v3l_export").replace('class="v3-li"', 'class="v3-li" data-act="exp"', 1))
    if not archived:
        rows.append(li("보관", icon="v3l_arch").replace('class="v3-li"', 'class="v3-li" data-act="arc"', 1))
    else:
        rows.append(li("되돌리기", icon="v3l_unarch").replace('class="v3-li"', 'class="v3-li" data-act="res"', 1))
        rows.append(li("삭제", icon="v3l_del", cls="danger").replace('class="v3-li danger"', 'class="v3-li danger" data-act="del"', 1))
    return "".join(rows)


# ── ① 서재 기본(눌러 보기) ──
def lib_live():
    extra = ('<div class="v3l-mn"></div>'
             + toast("「동쪽 회랑의 편지」를 보관했어요", action="되돌리기").replace('class="v3-toast"', 'class="v3-toast" style="bottom:70px"', 1))
    return phone(library_body(0, extra), "board", True, cls="v3 v3l-live v3l-pg",
                 label="① 서재 — 이어 쓰기 · 책장 · 메뉴 (눌러 보기)",
                 sub="⋮ 또는 표지를 길게 누르면 표지 위에 먹 판 메뉴. 「보관」 → 책이 빠지고 알림 「되돌리기」. 「보관 N ›」 → 같은 자리에 보관 책장. "
                     "앱에서 표지를 짧게 누르면 개요가 열린다(그리지 않음). 폰 책장은 이어 쓰기 작품을 빼는 앱 규칙 그대로라 「쓰는 중」 점은 카드의 장 줄에만 있다.")


# ── ② 서재 패널(서랍 열림) ──
def drawer():
    cur = ('<div class="v3-row"><span class="ico">' + ic("book", 17, 1.5) + '</span>'
           '<span class="tx"><b>서재</b></span><span class="end">진행 중 3</span></div>')
    body = ('<div class="v3l-drw v3-pn drw">'
            '<h4>Civilight</h4><span class="v3l-rl"></span>'
            + li("사무소", icon="hour") + cur + li("즐겨찾기", icon="v3l_staro", end="1") + li("조사 수첩", icon="v3l_books")
            + '<hr>' + li("기밀 서고", icon="lock")
            + '<span class="v3l-sp"></span>' + li("웹에 연결", icon="v3l_qr") + li("설정", icon="set")
            + '</div>')
    page = library_body(0, '<div class="v3-dim"></div>' + body)
    return phone(page, "board", True, cls="v3 v3l-pg",
                 label="② 서재 패널 — ≡로 여는 서랍",
                 sub="먹 판 · 세리프 「Civilight」 · 짧은 괘선 · 가는 줄. 지금 있는 곳(서재)만 회백 종이 띠로 들어 올렸다(앱의 보라 막대 자리). "
                     "순서 · 글 · 끝 숫자 · 구분선 · 아래로 내린 두 줄은 앱 그대로. 기밀 서고의 밀랍 봉인은 앱 효과 그대로.")


# ── ③ 보관 책장 + 보관한 책 메뉴 ──
def lib_archive():
    mn = ('<div class="v3l-mn" style="left:100px;top:410px">' + menu_rows(archived=True) + '</div>')
    return phone(library_body(1, mn), "board", True, cls="v3 v3l-pg",
                 label="③ 「보관 1 ›」 → 보관 책장 · 보관한 책의 메뉴",
                 sub="같은 화면에서 머리만 「보관」 + 「진행 중 3 ›」로 바뀐다(뒤로 = 진행 중 책장). 보관한 책의 메뉴는 이름 · 소개 수정 · 파일로 내보내기 · 되돌리기 · 삭제 — "
                     "삭제만 위험 글(붉은 글)이고 누르면 「영구 삭제」 확인 창(앱 그대로).")


# ── ④ 밝게 ──
def lib_light():
    return phone(library_body(0), "board", False, cls="v3 v3l-pg",
                 label="④ 밝게 — 같은 문법, 판만 회백",
                 sub="게임에는 밝은 판이 없다. 앱의 밝은 테마를 위해 바탕 · 막대 · 먹 판만 뒤집고 흰 테 표지 · 종이 인용 · 알약은 그대로.")


# ── ⑤ 펼친 화면 ──
def lib_wide():
    order = [BOOKS[0], BOOKS[1], BOOKS[2]]   # 펼친 격자는 이어 쓰기 작품도 함께(Library.kt 364)
    grid = "".join(book(b, GRID_W, GRID_H, writing=(b["id"] == RECENT)) for b in order)
    pil = ('<div class="v3l-pil"><div><div class="v3l-wmr"><span class="v3-eng v3l-lead">' + ic("menu", 16, 1.5) + '</span>'
           '<span class="v3l-wm">CIVILIGHT</span></div>'
           '<div class="v3l-ttl"><h2>서재</h2><span class="v3l-m">진행 중 3 · 보관 1</span></div></div>'
           + hero(pillar=True) + '</div>')
    rc = ('<div class="v3l-rc"><div class="v3l-tools"><span class="v3l-ib">' + ic("v3l_fopen", 18, 1.5) + '</span></div>'
          + head(0) + f'<div class="v3l-grid">{grid}</div>'
          + fab("새 프로젝트", style="right:16px;bottom:16px") + '</div>')
    body = '<div class="v3-s">' + pil + rc + '</div>'
    return wide(body, "board", True, h=540, label="⑤ 펼친 화면 — 왼쪽 기둥 + 오른쪽 격자",
                sub="앱 그대로 왼쪽 기둥(≡ · 글자표 · 서재 · 이어 쓰기가 높이를 다 씀) + 오른쪽(파일 열기 · 머리 · 112dp 격자 3열). 격자에는 이어 쓰는 작품도 들어가 「쓰는 중」 점이 보인다. "
                    "펼친 화면은 폴드 안쪽 비율에 맞춰 높이를 540으로 그렸다(기둥 표지가 앱에서 보이는 높이).").replace('class="pf wide"', 'class="pf wide v3 v3l-pg"', 1)


# ── 눌러 보기 ──
ART_JS = {b["k"]: art(b["k"], COVER_W, COVER_H) for b in BOOKS}
ICON_JS = {k: ic(k, 17, 1.5) for k in ("v3l_staro", "v3l_starf", "v3l_edit", "v3l_export", "v3l_arch", "v3l_unarch", "v3l_del")}
ICON_JS["more"] = ic("v3l_more", 16, 1.6)
ICON_JS["chev"] = ic("chevr", 13, 1.6)
ICON_JS["sm"] = ic("v3l_starf", 10, 1.2)

JS = ("<script>(()=>{\nconst ART=" + json.dumps(ART_JS, ensure_ascii=False) + ",IC=" + json.dumps(ICON_JS, ensure_ascii=False)
      + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
document.querySelectorAll('.pf.v3l-live .ph').forEach(ph=>{
  const S=ph.querySelector('.v3-s'), sh=ph.querySelector('.v3l-shelf'), hd=ph.querySelector('.v3l-hd'),
        mn=ph.querySelector('.v3l-mn'), ts=ph.querySelector('.v3-toast'), m=ph.querySelector('.v3l-ttl .v3l-m'),
        hero=ph.querySelector('[data-hero]');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null;
  const li=(act,label,icon,cls='')=>`<div class="v3-li ${cls}" data-act="${act}"><span class="ico">${IC[icon]}</span><span class="tx">${label}</span></div>`;
  const bk=b=>`<div class="v3l-bk" data-id="${b.id}" style="width:82px"><div class="v3l-cv">${ART[b.k]}<span class="v3l-cp"><span class="v3l-tl">${b.fav?`<span class="v3l-st">${IC.sm}</span>`:''}${b.t}</span><i>${b.d}</i><span class="v3l-mo" data-mo aria-label="메뉴">${IC.more}</span></span></div></div>`;
  const render=()=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    m.textContent=`진행 중 ${act.length} · 보관 ${arc.length}`;
    hd.innerHTML=`<h3>${tab?'보관':'진행 중'}</h3><span class="v3l-ac" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;
    sh.innerHTML=list.length?list.map(bk).join(''):(tab
      ?'<div class="v3l-empty"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요.</span></div>'
      :'<div class="v3l-empty"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</span></div>');
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').firstChild.textContent=t;const p=ts.querySelector('.v3-pill');p.style.display=act?'':'none';ts.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'v3l_starf':'v3l_staro'))+li('ren','이름 · 소개 수정','v3l_edit')+li('exp','파일로 내보내기','v3l_export')
      +(b.arch?li('res','되돌리기','v3l_unarch')+li('del','삭제','v3l_del','danger'):li('arc','보관','v3l_arch'));
    mn.classList.add('on');
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k, left=(r.left-s.left)/k;
    if(top+h>612) top=(r.top-s.top)/k-h;           // 아래 자리가 모자라면 표지 위로(앱 드롭다운과 같음)
    mn.style.top=Math.max(78,top)+'px'; mn.style.left=Math.min(left,300-176)+'px';
  };
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.v3l-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.v3l-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.v3-toast .v3-pill');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.v3l-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){tab=1-tab;render();return;}
  });
  render();
});
})();</script>""")


REF = [
    ("바탕 · 위 막대", "무늬 없는 숯빛 + 먹 띠 · 새긴 액자 ≡ · 넓은 자간 「CIVILIGHT」 · 파일 열기 · 점선 괘선", "「Evidence Board」 위 막대 + 점선(갤러리 7)", "≡ · 글자표 · 파일 열기, 위 줄 고정(Library.kt 277–284)"),
    ("제목", "「서재」 가는 세리프 + 회색 「진행 중 3 · 보관 1」", "작은 글 위 세리프 제목", "「서재」 30sp + 진행 중 · 보관 수(LibraryShelf.kt 104)"),
    ("표지", "흰 테 사진 카드(3:4) — 아래 흰 띠에 별 · 제목 두 줄 · ⋮ · 날짜", "단서판 흰 테 사진 카드(8 · 9)", "금 액자 표지 + 아래 별 · 제목 · ⋮ · 날짜(ShelfItem 194)"),
    ("이어 쓰기", "먹 판 + 표지 사진 카드 + 마지막 블록은 회백 종이 한 장(두 줄) + 흰 알약", "서랍 먹 판 · 질문 종이", "표지 · 라벨 · 제목 · 장 줄 · 메타 · 인용(금 선) · 단추(ContinueHero 257)"),
    ("즐겨찾기 별", "흰 띠 위 먹색 별(금 대신)", "—(금은 두 군데만)", "제목 앞 금 별"),
    ("「쓰는 중」 점", "앱 표식 그대로(금빛 테 작은 점)", "—", "WritingOrb(LibraryShelf.kt 147)"),
    ("메뉴", "표지에 붙는 작은 먹 판 + 가는 줄(46px)", "「Evidence Repository」 먹 판", "드롭다운 네 줄 — 진행 중: 즐겨찾기 · 이름 · 내보내기 · 보관, 보관한 것: 이름 · 내보내기 · 되돌리기 · 삭제(붉은 글)(Library.kt 446)"),
    ("서재 패널", "먹 판 · 세리프 「Civilight」 · 짧은 회색 괘선 · 가는 줄, 지금 있는 곳 = 회백 종이 띠", "「Evidence Repository」 서랍", "같은 일곱 자리 · 구분선 · 아래로 내린 두 줄(ProjectPanel.kt 211)"),
    ("단추", "「새 프로젝트」 새긴 액자 단추 · 「이어 쓰기」 흰 알약", "액자 단추 · 밝은 알약", "InkFab · Button 48dp"),
    ("알림", "괘선 사이 알림 + 「되돌리기」", "괘선 사이 알림", "스낵바 「…를 보관했어요 · 되돌리기」"),
    ("움직임", "새로 더한 것 없음", "—", "기밀 서고의 밀랍 봉인 · 검은 태양 전환(LibraryLists.kt 228–269)은 앱 효과 그대로"),
]

SECTIONS = [
    {"id": "v3-library", "nav": "서재", "title": "서재 — 표지는 단서판 사진 카드, 쓰는 법은 지금 앱",
     "lede": "위 줄 · 「서재」 · 이어 쓰기 · 「진행 중」 책장 · 「보관 N ›」 · 「새 프로젝트」, 그리고 ≡로 여는 서재 패널까지 구성 · 글 · 누르는 순서는 지금 앱 그대로다. "
             "겉만 단서판의 흰 테 사진 카드(표지)와 「Evidence Repository」 서랍(먹 판 · 세리프 제목 · 가는 줄 · 종이 띠)으로 바꿨다. "
             "상태 표식(즐겨찾기 별 · 「쓰는 중」 점 · 패널 지금 항목 보라 막대)은 앱 색 그대로 두고, 장식 금(글자표 · 인용 선)만 무채로 돌렸다.",
     "items": [lib_live(), drawer(), lib_archive(), lib_light(), lib_wide()],
     "notes": '<h3 style="margin-top:20px">실물에서 가져온 것 · 앱에서 그대로 둔 것</h3>' + ref_table(REF)
              + '<p class="note v3-ref"><b>출처</b> · 프레임: allthings.how 「Silver Palace: How to Solve the Evidence Board…」(2026-12-15, 이미지 © Elementa Games) 갤러리 7 · 8 · 9 — 흰 테 사진 카드 · 「Evidence Repository」 서랍. 캡처는 저장소 · 아티팩트에 넣지 않았다. '
                ' 앱: feature/home Library.kt(LibraryContent · FirstRun · ProjectMenu) · LibraryShelf.kt(Wordmark · LibraryTitle · ShelfSectionHead · ShelfItem · ContinueHero) · LibraryLists.kt(기밀 서고) · app ProjectPanel.kt(LibraryPanel).</p>'
                '<p class="note v3-ref"><b>그리지 않은 것</b> · 첫 실행(「첫 세계를 만들어 보세요」 + 「새 프로젝트」 · 「예시 세계 만들기」)은 같은 위 줄 아래 가운데 안내 한 덩이라 이번 판에선 뺐다. 이름 · 소개 수정 창 · 새 프로젝트 시트 · 영구 삭제 확인 창 · 기밀 서고 잠금 화면도 앱 그대로라 그리지 않았다.</p>'
              + JS},
]
