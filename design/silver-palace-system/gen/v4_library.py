"""4판 — 서재 견본. v3_library.py의 화면 구성 · 요소 · 글 · 누르는 순서 · 눌러 보기를 그대로 두고, 겉만 4판 공통 부품(v4_kit)으로 바꿨다.
3판의 단서판 부품(찢긴 종이 · 흰 테 사진 카드 · 점선 · 장미창 무늬 · 종이 띠 서랍)은 모두 뺐다.

지금 앱(바꾸지 않는 것) — feature/home Library.kt · LibraryShelf.kt, app ProjectPanel.kt:
- 위 줄(고정): ≡(서재 패널) · 「CIVILIGHT」 글자표 · 파일 열기 아이콘 (Library.kt 277–284)
- 「서재」 + 「진행 중 N · 보관 M」 (LibraryShelf.kt 104)
- 이어 쓰기 카드: 표지 · 「이어 쓰기」 · 제목 · 「쓰는 중」 점 + 장 제목 · 날짜 · 원고 N장 · 위키 M / 마지막 블록 인용 / 「이어 쓰기」 단추
- 구역 머리 「진행 중」 + 「보관 N ›」 ↔ 「보관」 + 「진행 중 N ›」, 폰 책장은 이어 쓰기 작품을 뺀다(Library.kt 320). 즐겨찾기가 맨 앞.
- 책 한 칸: 표지 → 별 · 제목 두 줄 · ⋮ → 날짜. 길게 또는 ⋮ = 메뉴(Library.kt 446)
- 「새 프로젝트」 떠 있는 단추(Library.kt 258, 프로젝트가 있을 때만)
- 새 프로젝트 시트(Library.kt 485–523) · 삭제 확인 창(Library.kt 395–403, Common.kt 73–98) · 첫 실행(Library.kt 418–438)
- 서재 패널: Civilight → 사무소 · 서재(진행 중 N) · 즐겨찾기(N) · 조사 수첩 → 구분선 → 기밀 서고 → (빈 칸) → 웹에 연결 · 설정
"""
import json

from base import ic, phone, IC
from v4_kit import (art, top, band, pill, row, toast, num, empty, ref_table)

PREFIX = "v4l-"
USES_DM = False

# 앱 아이콘 중 키트에 없는 것
IC.setdefault("v4l_arch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M10 12h4"/>')
IC.setdefault("v4l_unarch", '<rect x="3.5" y="4.5" width="17" height="4" rx=".6"/><path d="M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>')
IC.setdefault("v4l_edit", '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>')
IC.setdefault("v4l_export", '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v9h14v-9h-1"/>')
IC.setdefault("v4l_del", '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 5M14 11l-4 5"/>')
IC.setdefault("v4l_books", '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>')
IC.setdefault("v4l_qr", '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>')
IC.setdefault("v4l_staro", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>')
IC.setdefault("v4l_starf", '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>')

CSS = r"""
/* ═════ 4판 · 서재 ═════ */
.v4l-sc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden}
/* 「진행 중 3 · 보관 1」 — 큰 가는 숫자 */
.v4l-cnt{display:flex;align-items:baseline;gap:6px;padding:2px 16px 10px;font-size:10px;color:var(--v4-t2)}
.v4l-cnt .v4-num{font-size:26px;margin-right:8px}
/* 표지 — 그림 + 1px 회색 테 */
.v4l-cv{display:block;flex:none;border:1px solid var(--v4-ln2);line-height:0}
.v4l-cv svg.art{display:block}
/* 이어 쓰기 — 짙은 반투명 판 + 1px 회색 테 */
.v4l-hero{margin:0 13px 14px;background:var(--v4-row);border:1px solid var(--v4-ln);padding:10px;cursor:pointer}
.v4l-hero .v4l-r1{display:flex;gap:12px}
.v4l-hero .v4l-inf{flex:1;min-width:0;padding-top:1px;display:flex;flex-direction:column;gap:3px}
.v4l-hero .v4l-lb{font:400 9.5px var(--fsr);color:var(--v4-t3);letter-spacing:.04em}
.v4l-hero .v4l-t{font:400 16px/1.25 var(--fsr);color:var(--v4-t1)}
.v4l-hero .v4l-ch{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v4l-hero .v4l-me{font-size:9.5px;color:var(--v4-t2);line-height:1.35}
.v4l-q{margin:9px 0 10px;padding:0 0 0 10px;border-left:1px solid var(--v4-ln2);font:400 11px/1.6 var(--fsr);color:var(--v4-t2)}
.v4l-q>div{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v4l-q b{font:600 9.5px var(--fs);color:var(--v4-t1);margin-right:6px}
/* 「쓰는 중」 점 — 앱 표식 그대로(markLine 테 + 옅은 속) */
.v4l-dot{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box}
/* 구역 머리 — 붓질 띠 제목 */
.v4l-hd{display:flex;align-items:center;justify-content:space-between;padding:0 6px 0 16px}
.v4l-hd .v4-band{font-size:15px}
.v4l-hd .v4l-ac{height:38px;display:flex;align-items:center;gap:2px;padding:0 6px 0 10px;font-size:10.5px;color:var(--v4-t2);cursor:pointer}
/* 가로 책장 · 책 한 칸 */
.v4l-shelf{display:flex;gap:11px;padding:6px 13px 0;align-items:flex-start}
.v4l-bk{position:relative;flex:none;cursor:pointer;touch-action:none}
.v4l-bk .v4l-cp{position:relative;display:block;padding:5px 20px 0 1px;font-size:11px;line-height:1.3;color:var(--v4-t1)}
.v4l-bk .v4l-cp .v4l-tl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v4l-bk .v4l-cp .v4l-st{display:inline-block;vertical-align:-1px;margin-right:2px;color:var(--v4l-star)}
.v4l-bk .v4l-cp i{display:block;font-style:normal;font-size:9px;color:var(--v4-t3);margin-top:1px}
.v4l-bk .v4l-mo{position:absolute;right:-12px;top:-4px;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);cursor:pointer}
.v4l-v{--v4l-star:#C2AE98}.ph.lt .v4l-v{--v4l-star:#76685A}
.v4l-empty{padding:20px 22px;text-align:center}
.v4l-empty b{display:block;font:400 13px/1.35 var(--fsr);color:var(--v4-t1)}
.v4l-empty span{display:block;font-size:10px;color:var(--v4-t2);margin-top:4px;line-height:1.5}
/* 새 프로젝트 — 떠 있는 아이보리 알약 */
.v4l-fab{position:absolute;right:13px;bottom:16px;z-index:3;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.v4-v .v4-pill.v4l-fab>span{height:42px;padding:0 26px}   /* 앱 ExtendedFAB 56dp = 44px */
.ph.lt .v4l-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.14))}
/* 프로젝트 메뉴 — 표지에 붙어 뜨는 판 + 행 */
.v4l-mn{width:172px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5)}
.v4l-mn .v4-row{cursor:pointer;background:none;border-color:transparent;font-size:11.5px;padding-left:8px}
.v4l-mn .v4-row+.v4-row{margin-top:0;border-top-color:var(--v4-ln)}
.ph.lt .v4l-mn{box-shadow:0 12px 26px rgba(0,0,0,.16)}
/* 서재 패널 */
.v4l-drw .v4l-ph{padding:0 8px 10px;margin-bottom:6px;border-bottom:1px solid var(--v4-ln)}
.v4l-drw .v4l-ph small{display:block;font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.v4l-drw .v4l-ph b{display:block;font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.v4l-drw .v4-row{font-size:12px;background:none;border:0;margin:0;padding-left:10px}
.v4l-drw .v4l-sp{flex:1}
/* 시트 · 확인 창 */
.v4l-sheet .v4-band{font-size:17px}
.v4l-sheet .v4l-fl{margin-top:18px}
.v4l-dlg{top:50%;transform:translateY(-50%)}
.v4l-dlg .v4-band{font-size:15px;line-height:1.55}
/* 첫 실행 */
.v4l-first{position:absolute;left:0;right:0;top:74px;bottom:0;display:flex;align-items:center;justify-content:center;padding-bottom:30px}
.v4l-first .v4-acts{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:10px}

/* 밝게 */
.ph.lt .v4l-cv{border-color:rgba(32,32,32,.28)}

/* 눌러 보기 상태 */
.v4l-live .v4l-mn{display:none}
.v4l-live .v4l-mn.on{display:block}
.v4l-live .v4-toast{display:none}
.v4l-live .v4-toast.on{display:flex}
"""

# ── 예시 세계(모든 화면이 같은 수: 진행 중 3 · 보관 1 · 즐겨찾기 1) ──
RECENT = "p1"
BOOKS = [  # 즐겨찾기가 맨 앞(favoritesFirst), 그다음 홈 순서
    {"id": "p2", "t": "왕립 감찰원 기록", "k": "archive", "d": "어제 23:12", "fav": True, "arch": False},
    {"id": "p1", "t": "은빛 궁전의 밤", "k": "palace", "d": "오늘 9:41", "fav": False, "arch": False},
    {"id": "p3", "t": "동쪽 회랑의 편지", "k": "letters", "d": "12월 14일", "fav": False, "arch": False},
    {"id": "p4", "t": "실버리움 연구 노트", "k": "lab", "d": "11월 30일", "fav": False, "arch": True},
]
COVER_W, COVER_H = 80, 106      # 폰 책장: 104dp 폭 = 82px(테 1px 포함)


def cover(kind, w, h):
    return f'<span class="v4l-cv">{art(kind, w, h)}</span>'


def book(b, w=COVER_W, h=COVER_H):
    st = f'<span class="v4l-st">{ic("v4l_starf", 10, 1.2)}</span>' if b["fav"] else ""
    return (f'<div class="v4l-bk" data-id="{b["id"]}" style="width:{w + 2}px">{cover(b["k"], w, h)}'
            f'<span class="v4l-cp"><span class="v4l-tl">{st}{b["t"]}</span><i>{b["d"]}</i>'
            f'<span class="v4l-mo" data-mo aria-label="메뉴">{ic("v4_more", 16, 1.6)}</span></span></div>')


def shelf_books(tab=0):
    lst = [b for b in BOOKS if b["arch"] == (tab == 1)]
    if tab == 0 and len(lst) > 1:
        lst = [b for b in lst if b["id"] != RECENT]
    return "".join(book(b) for b in lst)


def hero():
    lab = '<span class="v4l-lb">이어 쓰기</span>'
    title = '<span class="v4l-t">은빛 궁전의 밤</span>'
    ch = '<span class="v4l-ch"><span class="v4l-dot"></span>2장 · 연회 다음 날</span>'
    me = '<span class="v4l-me">오늘 9:41 · 원고 3장 · 위키 12</span>'
    q = ('<div class="v4l-q"><div><b>에드먼드 그레이</b>'
         '식기장 열쇠는 제가 늘 지니고 있습니다. 어젯밤에도 허리춤에서 한 번도 떼지 않았지요.</div></div>')
    btn = pill("이어 쓰기", "pr", icon="quill", cls="wd")
    return (f'<div class="v4l-hero" data-hero><div class="v4l-r1">{cover("palace", 68, 91)}'
            f'<div class="v4l-inf">{lab}{title}{ch}{me}</div></div>{q}{btn}</div>')


def head(tab=0, active=3, archived=1):
    t, a = ("진행 중", f"보관 {archived}") if tab == 0 else ("보관", f"진행 중 {active}")
    return f'<div class="v4l-hd"><div class="v4-h"><span class="v4-band">{t}</span></div><span class="v4l-ac" data-tab>{a}{ic("chevr", 13, 1.6)}</span></div>'


def topbar():
    return top("서재", small="CIVILIGHT", lead="menu", right=("v4_fopen",))


def counts(active=3, archived=1):
    return f'<div class="v4l-cnt">진행 중 {num(active)}보관 {num(archived)}</div>'


def library_body(tab=0, extra=""):
    return ('<div class="v4-v v4-s v4l-v">' + topbar()
            + '<div class="v4l-sc">' + counts()
            + hero() + head(tab) + f'<div class="v4l-shelf">{shelf_books(tab)}</div></div>'
            + pill("새 프로젝트", "pr", icon="plus", cls="v4l-fab") + extra + '</div>')


def fig(body, dark=True, bg="nav", cls="", label="", sub=""):
    return phone(body, "ink", dark, cls=f"v4 v4g-{bg} v4l-pg{' ' + cls if cls else ''}", label=label, sub=sub)


def menu_rows(fav=False, archived=False):
    rows = []
    if not archived:
        rows.append(row("즐겨찾기 해제" if fav else "즐겨찾기에 추가", icon=("v4l_starf" if fav else "v4l_staro"), attrs='data-act="fav"'))
    rows.append(row("이름 · 소개 수정", icon="v4l_edit", attrs='data-act="ren"'))
    rows.append(row("파일로 내보내기", icon="v4l_export", attrs='data-act="exp"'))
    if not archived:
        rows.append(row("보관", icon="v4l_arch", attrs='data-act="arc"'))
    else:
        rows.append(row("되돌리기", icon="v4l_unarch", attrs='data-act="res"'))
        rows.append(row("삭제", icon="v4l_del", cls="dg", attrs='data-act="del"'))
    return "".join(rows)


# ── ① 서재 — 남흑(눌러 보기) ──
def lib_live():
    extra = ('<div class="v4-pn v4l-mn"></div>' + toast("「동쪽 회랑의 편지」를 보관했어요", action="되돌리기"))
    return fig(library_body(0, extra), cls="v4l-live",
               label="① 서재 — 남흑 바탕 (눌러 보기)",
               sub="⋮ 또는 표지를 길게 누르면 판 + 행 메뉴. 「보관」 → 책이 빠지고 괘선 사이 알림 + 「되돌리기」. 「보관 1 ›」 → 같은 자리에 보관 책장. "
                   "부품 · 근거: 2단 머리(설정 · 단서판 · 일정 · 캐릭터 · 의뢰) · 큰 가는 숫자(조사 3/3 · 일정 · 캐릭터 …) · 붓질 띠 「진행 중」(확인 창 · 의뢰 상세) · "
                   "아이보리 알약(뽑기 · 관찰 · 가상 실험) · 짙은 반투명 판(설정 행 · 의뢰 상세) · 괘선 사이 알림(토스트 · Connecting).")


# ── ② 같은 서재 — 먹 ──
def lib_ink():
    return fig(library_body(0), bg="ink",
               label="② 같은 서재 — 먹 바탕(지금 앱)",
               sub="①과 부품 · 배치가 같고 바탕만 먹(#111111). 판은 앱 surface #191919. 나란히 놓고 바탕만 비교하기 위한 정지 화면.")


# ── ③ 서재 패널 ──
def drawer():
    body = ('<div class="v4-pn v4-drw v4l-drw">'
            '<div class="v4l-ph"><b>Civilight</b></div>'
            + row("사무소", icon="hour") + row("서재", icon="book", end="진행 중 3", cls="v4-cur")
            + row("즐겨찾기", icon="v4l_staro", end="1") + row("조사 수첩", icon="v4l_books")
            + '<hr>' + row("기밀 서고", icon="lock")
            + '<span class="v4l-sp"></span>' + row("웹에 연결", icon="v4l_qr") + row("설정", icon="set")
            + '</div>')
    return fig(library_body(0, '<div class="v4-dim"></div>' + body),
               label="③ 서재 패널 — 지금 항목 = 남청 판 + 세로 띠",
               sub="남흑 판 + 1px 회색 테 · 행은 산세리프 46px. 지금 있는 곳(서재)만 남청 판 + 왼쪽 세로 띠(의뢰 목록 · 캐릭터 레일 · 일정 · 상점 탭). "
                   "앱의 보라 막대 자리. 순서 · 글 · 끝 숫자 · 구분선 · 아래로 내린 두 줄은 앱 그대로.")


# ── ④ 새 프로젝트 시트 ──
def new_sheet():
    sheet = ('<div class="v4-pn v4-sheet v4l-sheet"><span class="hdl"></span>' + band("새 프로젝트")
             + '<div class="v4l-fl">' + _field("제목", "예: 유리등 항로", focus=True)
             + _field("한 줄 소개 (나중에 써도 돼요)", "이 이야기는…") + '</div>'
             + '<div class="v4-acts half">' + pill("취소") + pill("만들기", "pr") + '</div></div>')
    return fig(library_body(0, '<div class="v4-dim"></div>' + sheet),
               label="④ 「새 프로젝트」 시트 — 붓질 띠 제목",
               sub="앱 글 그대로: 제목(예: 유리등 항로) · 한 줄 소개 (나중에 써도 돼요) · 취소 | 만들기 반반. 붓질 띠(확인 창 · 도움말 창) · 고른 칸 금 테(대화 선택지 · 탭 지금 칸) · "
                   "먹 알약 / 아이보리 알약(확인 창 · 뽑기). 앱은 글쇠판이 함께 올라온다(그리지 않음). 깜박이는 커서는 정지.")


def _field(label, placeholder, focus=False):
    if focus:
        return (f'<div class="v4-in on"><span class="lb">{label}</span><span class="cur"></span>'
                f'<span class="ph0">{placeholder}</span></div>')
    return f'<div class="v4-in"><span class="ph0">{label}</span></div>'


# ── ⑤ 영구 삭제 확인 창 ──
def delete_dialog():
    dlg = ('<div class="v4-pn v4-dlg v4l-dlg">' + band("「실버리움 연구 노트」를 삭제할까요?", sm=True)
           + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n'
             '남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
           + '<div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + '</div></div>')
    return fig(library_body(1, '<div class="v4-dim"></div>' + dlg),
               label="⑤ 보관 책 「삭제」 → 영구 삭제 확인 창",
               sub="보관 책장의 ⋮ › 삭제에서 열린다. 앱 문구 그대로, 단추도 앱 자리 그대로(오른쪽 아래 「취소」 · 「영구 삭제」). "
                   "남흑 판 + 1px 회색 테 + 붓질 띠 제목(확인 창 · 도움말 창). 위험 단추는 먹 알약 + 붉은 글 — 색으로 칠하지 않는다(게임 확인 창도 검정 + 흰 테).")


# ── ⑥ 밝게 ──
def lib_light():
    return fig(library_body(0), dark=False,
               label="⑥ 밝게 — 같은 서재",
               sub="바탕은 아이보리 종이 #F4F1EA + 먹 글. 아이보리 주 단추는 바탕과 같아지므로 먹 알약 + 아이보리 글로 뒤집었다. 붓질 띠 · 금 숫자는 앱 밝은 토큰(#8FB2F2→#ECEEF7 · #76685A). "
                   "게임에는 밝은 판이 없다.")


# ── ⑦ 빈 서재(첫 실행) ──
def lib_empty():
    acts = '<div class="v4-acts">' + pill("새 프로젝트", "pr", cls="wd") + pill("예시 세계 만들기", cls="wd") + '</div>'
    body = ('<div class="v4-v v4-s v4l-v">' + topbar()
            + '<div class="v4l-first">' + empty(
                "book", "첫 세계를 만들어 보세요",
                "프로젝트 하나에 원고(장) · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 문서가 함께 들어가요.<br>"
                "처음이라면 예시 세계 「유리등 항로」를 만들어 둘러봐도 좋아요. 다른 기기에서 내보낸 파일은 위의 「파일 열기」로 가져와요.", acts)
            + '</div></div>')
    return fig(body, label="⑦ 빈 서재 — 첫 실행",
               sub="가는 선 아이콘 + 명조 한 줄 + 다음 안내(신문 「소식 없음」 — 게임의 유일한 실례). 글 · 두 단추는 앱 그대로, 떠 있는 「새 프로젝트」는 앱처럼 없다. "
                   "아이콘 하나는 앱에 없던 것.")


# ── 눌러 보기 ──
ART_JS = {b["k"]: art(b["k"], COVER_W, COVER_H) for b in BOOKS}
ICON_JS = {k: ic(k, 17, 1.5) for k in ("v4l_staro", "v4l_starf", "v4l_edit", "v4l_export", "v4l_arch", "v4l_unarch", "v4l_del")}
ICON_JS["more"] = ic("v4_more", 16, 1.6)
ICON_JS["chev"] = ic("chevr", 13, 1.6)
ICON_JS["sm"] = ic("v4l_starf", 10, 1.2)

JS = ("<script>(()=>{\nconst ART=" + json.dumps(ART_JS, ensure_ascii=False) + ",IC=" + json.dumps(ICON_JS, ensure_ascii=False)
      + ",BOOKS=" + json.dumps(BOOKS, ensure_ascii=False) + ",RECENT='" + RECENT + "';\n" + r"""
const obj=t=>{const c=t.charCodeAt(t.length-1)-0xAC00;return (c>=0&&c<11172&&c%28)?'을':'를';};
document.querySelectorAll('.pf.v4l-live .ph').forEach(ph=>{
  const S=ph.querySelector('.v4-s'), sh=ph.querySelector('.v4l-shelf'), hd=ph.querySelector('.v4l-hd'),
        mn=ph.querySelector('.v4l-mn'), ts=ph.querySelector('.v4-toast'), cnt=ph.querySelector('.v4l-cnt'),
        hero=ph.querySelector('[data-hero]');
  const bs=BOOKS.map(b=>({...b}));
  let tab=0, open=null, undo=null, tt=null;
  const li=(act,label,icon,cls='')=>`<div class="v4-row ${cls}" data-act="${act}"><span class="ico">${IC[icon]}</span><span class="tx">${label}</span></div>`;
  const bk=b=>`<div class="v4l-bk" data-id="${b.id}" style="width:82px"><span class="v4l-cv">${ART[b.k]}</span><span class="v4l-cp"><span class="v4l-tl">${b.fav?`<span class="v4l-st">${IC.sm}</span>`:''}${b.t}</span><i>${b.d}</i><span class="v4l-mo" data-mo aria-label="메뉴">${IC.more}</span></span></div>`;
  const render=()=>{
    const act=bs.filter(b=>!b.arch).sort((a,b)=>(b.fav-a.fav)), arc=bs.filter(b=>b.arch);
    const recent=act.find(b=>b.id===RECENT);
    hero.style.display=recent?'':'none';
    let list=tab?arc:act; if(!tab&&recent&&list.length>1) list=list.filter(b=>b.id!==RECENT);
    cnt.innerHTML=`진행 중 <span class="v4-num">${act.length}</span>보관 <span class="v4-num">${arc.length}</span>`;
    hd.innerHTML=`<div class="v4-h"><span class="v4-band">${tab?'보관':'진행 중'}</span></div><span class="v4l-ac" data-tab>${tab?`진행 중 ${act.length}`:`보관 ${arc.length}`}${IC.chev}</span>`;
    sh.innerHTML=list.length?list.map(bk).join(''):(tab
      ?'<div class="v4l-empty"><b>보관한 프로젝트가 없어요</b><span>다 쓴 프로젝트는 표지를 길게 눌러 「보관」으로 옮겨 둬요.</span></div>'
      :'<div class="v4l-empty"><b>진행 중인 프로젝트가 없어요</b><span>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</span></div>');
  };
  const close=()=>{mn.classList.remove('on');open=null;};
  const say=(t,act)=>{ts.querySelector('b').textContent=t;const p=ts.querySelector('.v4-pill');p.style.display=act?'':'none';ts.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>{ts.classList.remove('on');undo=null;},4000);};
  const showMenu=el=>{
    const b=bs.find(x=>x.id===el.dataset.id); open=b;
    mn.innerHTML=(b.arch?'':li('fav',b.fav?'즐겨찾기 해제':'즐겨찾기에 추가',b.fav?'v4l_starf':'v4l_staro'))+li('ren','이름 · 소개 수정','v4l_edit')+li('exp','파일로 내보내기','v4l_export')
      +(b.arch?li('res','되돌리기','v4l_unarch')+li('del','삭제','v4l_del','dg'):li('arc','보관','v4l_arch'));
    mn.classList.add('on');
    const r=el.getBoundingClientRect(), s=S.getBoundingClientRect(), k=s.width/300, h=mn.offsetHeight;
    let top=(r.bottom-s.top)/k, left=(r.left-s.left)/k;
    if(top+h>612) top=(r.top-s.top)/k-h;           // 아래 자리가 모자라면 표지 위로(앱 드롭다운과 같음)
    mn.style.top=Math.max(78,top)+'px'; mn.style.left=Math.min(left,300-176)+'px';
  };
  let lp=null;
  S.addEventListener('pointerdown',e=>{const el=e.target.closest('.v4l-bk');if(!el||e.target.closest('[data-mo]'))return;lp=setTimeout(()=>{lp='done';showMenu(el);},450);});
  ['pointerup','pointerleave','pointercancel'].forEach(t=>S.addEventListener(t,()=>{if(lp&&lp!=='done')clearTimeout(lp);}));
  S.addEventListener('contextmenu',e=>{if(e.target.closest('.v4l-bk'))e.preventDefault();});
  S.addEventListener('click',e=>{
    if(lp==='done'){lp=null;return;} lp=null;
    const mo=e.target.closest('[data-mo]'), a=e.target.closest('[data-act]'), t=e.target.closest('[data-tab]'), u=e.target.closest('.v4-toast .v4-pill');
    if(a&&open){const b=open,v=a.dataset.act;close();
      if(v==='fav'){b.fav=!b.fav;render();}
      else if(v==='exp'){say('파일로 내보냈어요',false);}
      else if(v==='arc'){b.arch=true;render();undo=b;say(`「${b.t}」${obj(b.t)} 보관했어요`,true);}
      else if(v==='res'){b.arch=false;render();say(`「${b.t}」${obj(b.t)} 진행 중으로 옮겼어요`,false);}
      return;}
    if(mo){showMenu(mo.closest('.v4l-bk'));return;}
    if(mn.classList.contains('on')){close();return;}
    if(u&&undo){undo.arch=false;undo=null;render();ts.classList.remove('on');return;}
    if(t){tab=1-tab;render();return;}
  });
  render();
});
})();</script>""")


REF = [
    ("바탕", "남흑(①) / 먹(②) 나란히 · 밝게는 아이보리 종이", "설정 밤하늘 · 확인 창 판 · 의뢰 상세 판 · 캐릭터 · 편지 책상 — 5", "먹 바탕 #111111(정해 주실 것 1)"),
    ("위 막대", "앞 ≡ 칸 + 가는 세로 선 + 2단 머리 「CIVILIGHT」 / 「서재」 + 파일 열기", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰 — 5", "≡ · 글자표 · 파일 열기, 위 줄 고정(Library.kt 277–284)"),
    ("진행 중 · 보관 수", "큰 가는 세리프 숫자(금)", "메뉴 평판 · 조사 3/3 · 일정 · 부동산 · 캐릭터 · 기억 금고 · 단계 카드 — 7", "「진행 중 N · 보관 M」(LibraryShelf.kt 104)"),
    ("표지", "그림 + 1px 회색 테(흰 테 사진 카드 아님)", "—(테는 짙은 행 · 판의 1px 회색 테와 같은 선)", "표지 + 아래 별 · 제목 두 줄 · ⋮ · 날짜(ShelfItem)"),
    ("이어 쓰기", "짙은 반투명 판 + 1px 회색 테 · 인용은 왼쪽 가는 선 · 아이보리 알약", "설정 행 · 대화 선택지 · 의뢰 상세 판 — 3 / 알약 5", "표지 · 라벨 · 제목 · 장 줄 · 메타 · 인용 · 단추(ContinueHero)"),
    ("구역 머리", "「진행 중」 · 「보관」 뒤 남청 붓질 띠", "확인 창 · 도움말 창 · 위험 레이더 · 모티브 소제목 · 의뢰 상세 — 5", "「진행 중」 + 「보관 N ›」 자리 바꾸기(Library.kt 211–215)"),
    ("메뉴", "판 + 1px 회색 테 + 산세리프 행 46px, 삭제만 붉은 글", "설정 행 · 확인 창 판 — 3 이상", "드롭다운 네 줄(Library.kt 446–480)"),
    ("서재 패널", "남흑 판 + 1px 회색 테 · 세리프 「Civilight」 + 가는 선 · 산세리프 행, 지금 항목 = 남청 판 + 세로 띠", "의뢰 목록 · 캐릭터 레일 · 일정 · 상점 탭 — 4", "같은 일곱 자리 · 구분선 · 아래 두 줄(ProjectPanel.kt)"),
    ("새 프로젝트", "떠 있는 아이보리 알약 / 시트: 붓질 띠 제목 · 금 테 고른 칸 · 먹 · 아이보리 알약 반반", "뽑기 · 관찰 · 가상 실험 알약 — 5 / 붓질 띠 — 5 / 금 테 — 5+", "InkFab(Library.kt 258 · LibraryShelf.kt 416) · NewProjectSheet 글 · 순서(Library.kt 485–523)"),
    ("영구 삭제 확인 창", "남흑 판 + 붓질 띠 제목 · 취소(먹) · 영구 삭제(먹 + 붉은 글) 오른쪽 아래", "확인 창 · 도움말 창 — 5", "제목 · 본문 · 단추 자리(Library.kt 395–403, Common.kt 73–98)"),
    ("알림", "괘선 사이 알림 + 「되돌리기」 먹 알약 38px", "토스트 · Connecting · 관찰 근접 · 사고 공간 — 4", "스낵바 「…를 보관했어요 · 되돌리기」"),
    ("빈 서재", "가는 선 아이콘 + 명조 한 줄 + 다음 안내 + 두 단추", "신문 「소식 없음」 — 1(유일한 실례)", "FirstRun 글 · 두 단추 · 떠 있는 단추 없음(Library.kt 418–438)"),
    ("상태 표식", "즐겨찾기 별 · 「쓰는 중」 점은 앱 색 그대로", "—", "제목 앞 mark 별 · WritingOrb"),
    ("움직임", "새로 더한 것 없음(알림 · 시트가 뜨는 정도)", "—", "기밀 서고 밀랍 봉인 · 검은 태양 전환은 앱 효과 그대로"),
]

SECTIONS = [
    {"id": "v4-library", "nav": "서재 견본", "title": "서재 견본 — 게임 전반의 문법, 쓰는 법은 지금 앱",
     "lede": "위 줄 · 진행 중 · 보관 수 · 이어 쓰기 · 「진행 중」 책장 · 「보관 N ›」 · 「새 프로젝트」, 서재 패널 · 새 프로젝트 시트 · 영구 삭제 확인 창 · 첫 실행까지 요소 · 글 · 누르는 순서는 지금 앱 그대로다(위 막대의 글자표와 큰 제목 「서재」만 2단 머리 하나로 합침 — 아래 「일부러 다르게 한 것」). "
             "겉만 문법 판의 공통 부품으로 바꿨고, 3판의 단서판 부품(찢긴 종이 · 흰 테 사진 · 점선 · 장미창 · 종이 띠 서랍)은 모두 뺐다. 금은 고른 칸 테 · 숫자에만, 남청은 붓질 띠 · 지금 항목에만.<br>"
             "<b>정해 주실 것 1 — 바탕: 남흑(게임) / 먹(지금 앱)</b>",
     "items": [lib_live(), lib_ink(), drawer(), new_sheet(), delete_dialog(), lib_light(), lib_empty()],
     "notes": '<h3 style="margin-top:20px">항목별 — 4판 · 게임 근거 · 앱에서 그대로 둔 것</h3>' + ref_table(REF)
              + '<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위 막대의 글자표와 큰 제목 「서재」를 2단 머리(「CIVILIGHT」 / 「서재」) 하나로 합치고, 「진행 중 3 · 보관 1」은 큰 가는 숫자 줄로 남겼다(큰 제목 30sp가 빠짐). '
                '② 첫 실행에 가는 선 아이콘 하나를 더했다. ③ 즐겨찾기 별 · 「쓰는 중」 점은 앱 금빛 그대로라 「금은 테 · 숫자에만」을 넘는다.</p>'
              + '<p class="note v4-ref"><b>그리지 않은 것</b> · 펼친 화면 · 이름 · 소개 수정 창 · 기밀 서고 잠금 화면 · 글쇠판. 앱 효과(밀랍 봉인 · 검은 태양 전환)는 그대로 둔다.</p>'
              + JS},
]
