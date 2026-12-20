"""4판 변형 B 「먹과 아이보리」 — 부품 · 아이콘 · 토큰.

바탕은 지금 앱의 먹(#111111). 게임에서 네 곳 이상 되풀이되는 「읽는 것은 아이보리 종이(짙은 머리 띠 + 밝은 몸)」
(뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문 — research/sp-v4-whole-ui-grammar.md 2절)를 넓게 써서,
글을 읽고 쓰는 면(원고 · 위키 본문 · 긴 목록 창 · 시트 몸)은 아이보리 종이 #F4F1EA + 남청 머리 띠 #283152, 나머지는 먹.

구역 세 개
1. vb-components — 앱이 쓰는 부품 전부를 이 변형 겉으로. 상태(기본 · 눌림 · 고름 · 끔 · 포커스 · 오류 · 불러오는 중) × 어둡게 · 밝게.
2. vb-icons      — 앱 코드에서 쓰는 Material 아이콘을 24dp 격자 · 1.5dp 펜 선으로 다시 그린 세트(먹 위 · 종이 위).
3. vb-tokens     — 글꼴 · 간격 · 모서리 · 선 · 색 토큰과 아이보리 종이 위 대비 · 눈부심 검토(대비는 생성할 때 계산).

크기: 견본 판은 휴대폰 틀과 같은 축척(380dp = 300px, ×0.79). 사양 표의 dp · sp는 이 축척으로 되돌린 값.
앱 기준(읽기만): core/designsystem Components.kt · Segmented.kt · Theme.kt, core/ui Overlays.kt · NewDocSheet.kt · ColorPicker.kt 등.
"""

from base import ic, IC
from v4_kit import top, band, pill, toast, num, needle_x, BAND_L

USES_DM = False

INK, PANEL, PAPER, NAVY = "#111111", "#191919", "#F4F1EA", "#283152"
LIGHT_BG = "#F4F1EA"          # 밝게 바탕 = 4판 키트 밝게(.ph.lt)와 같은 아이보리(앱 background #f9f9f9 아님)
LT_PAPER = "#fcfcfc"          # 밝게에서 종이 몸 = 앱 surface(바탕과 같아지지 않게)


# ───────────────────────── 대비 계산(WCAG 2.x) ─────────────────────────
def _lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# ───────────────────────── 아이콘 — 24dp 격자 · 1.5dp 펜 선 ─────────────────────────
# 규칙: 살아 있는 면 3–21(바깥 3dp는 비움) · 선 1.5dp · 끝 · 꺾임 둥글게 · 채움 없음.
# 이 변형의 표식 하나: 점은 작은 마름모(◆ 글머리 — 조사 목록 · 일정 · 확률 창 · 의뢰, 4곳). 상태(즐겨찾기 켬)만 채움.
def _d(x, y, r=1.35):
    """작은 마름모 점(채움)."""
    return f'<path d="M{x} {y - r}l{r} {r}-{r} {r}-{r}-{r}z" fill="currentColor" stroke="none"/>'


STAR = "M12 3.6l2.5 5.2 5.7.8-4.1 4 1 5.7L12 16.6l-5.1 2.7 1-5.7-4.1-4 5.7-.8z"
BIN = "M5 7h14M9.5 7V4.5h5V7M7 7l1 13h8l1-13"
PAGE = "M6.5 3.5h7.5l4 4v13h-11.5z M14 3.5v4h4"
ICONS = [  # (키, 한국어 이름, 앱 이름, 그림)
    ("menu", "사이드 패널", "Menu", '<path d="M4 7h16M4 12h16M4 17h11"/>'),
    ("back", "뒤로", "ArrowBack", '<path d="M20 12H5M11 6l-6 6 6 6"/>'),
    ("add", "새로 만들기", "Add", '<path d="M12 5v14M5 12h14"/>'),
    ("close", "닫기(바늘 ✕)", "Close", None),
    ("search", "찾기", "Search", '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>'),
    ("more", "더 보기", "MoreVert", _d(12, 5.5) + _d(12, 12) + _d(12, 18.5)),
    ("edit", "고치기", "Edit", '<path d="M4.5 19.5l1-4L16 5l3 3L8.5 18.5z"/><path d="M14 7l3 3"/>'),
    ("staro", "즐겨찾기", "StarOutline", f'<path d="{STAR}"/>'),
    ("starf", "즐겨찾기 켬", "Star", f'<path d="{STAR}" fill="currentColor"/>'),
    ("check", "확인 · 고름", "Check", '<path d="M5 12.5l4.5 4.5L19 7"/>'),
    ("book", "서재 · 원고 책", "AutoStories", '<path d="M12 7c-2.6-1.8-5.6-2-8.5-1v13c2.9-1 5.9-.8 8.5 1 2.6-1.8 5.6-2 8.5-1V6c-2.9-1-5.9-.8-8.5 1zM12 7v13"/>'),
    ("chevr", "들어가기", "ChevronRight · KeyboardArrowRight", '<path d="M9.5 5.5L16 12l-6.5 6.5"/>'),
    ("chevl", "앞으로", "ChevronLeft", '<path d="M14.5 5.5L8 12l6.5 6.5"/>'),
    ("expm", "펼치기", "ExpandMore · KeyboardArrowDown", '<path d="M5.5 9.5L12 16l6.5-6.5"/>'),
    ("expl", "접기", "ExpandLess · KeyboardArrowUp", '<path d="M5.5 14.5L12 8l6.5 6.5"/>'),
    ("lock", "기밀 서고 · 잠금", "Lock", '<rect x="5" y="10.5" width="14" height="9.5" rx="1"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5M12 14v2.5"/>'),
    ("unlock", "잠금 풀기", "LockOpen", '<rect x="5" y="10.5" width="14" height="9.5" rx="1"/><path d="M8 10.5V8a4 4 0 0 1 7.7-1.6M12 14v2.5"/>'),
    ("link", "링크", "Link", '<path d="M10 14l4-4M9.5 7.6l1.6-1.6a4 4 0 0 1 5.7 5.7l-1.6 1.6M14.5 16.4l-1.6 1.6a4 4 0 0 1-5.7-5.7l1.6-1.6"/>'),
    ("unlink", "링크 끊기", "LinkOff", '<path d="M9.5 7.6l1.6-1.6a4 4 0 0 1 5.7 5.7l-1.6 1.6M14.5 16.4l-1.6 1.6a4 4 0 0 1-5.7-5.7l1.6-1.6M4.5 4.5l15 15"/>'),
    ("hub", "노트맵", "Hub", '<circle cx="12" cy="12" r="2.3"/><circle cx="12" cy="4.8" r="1.8"/><circle cx="5.3" cy="17" r="1.8"/><circle cx="18.7" cy="17" r="1.8"/><path d="M12 6.6v3.1M10 13.2l-3.2 2.4M14 13.2l3.2 2.4"/>'),
    ("tree", "추리 보드", "AccountTree", '<rect x="3.5" y="4" width="6" height="5" rx=".5"/><rect x="14.5" y="4" width="6" height="5" rx=".5"/><rect x="14.5" y="15" width="6" height="5" rx=".5"/><path d="M9.5 6.5h5M12 6.5v11h2.5"/>'),
    ("delf", "영구 삭제", "DeleteForever", f'<path d="{BIN}M10 11l4 5M14 11l-4 5"/>'),
    ("del", "삭제", "DeleteOutline · Delete", f'<path d="{BIN}M10 11v5.5M14 11v5.5"/>'),
    ("image", "사진", "Image", '<rect x="3.5" y="5" width="17" height="14" rx="1"/><path d="M3.5 16.5l5-5 4 4 2.5-2.5 5.5 5.5"/>' + _d(15.5, 9.2, 1.3)),
    ("photos", "사진 고르기", "PhotoLibrary", '<rect x="7" y="3.5" width="13.5" height="13.5" rx="1"/><path d="M3.5 7v13.5H17M7 14l3.5-3.5 3 3 2-2 3 3"/>'),
    ("send", "보내기", "Send", '<path d="M3.5 4.5L20.5 12 3.5 19.5 6 12zM6 12h6"/>'),
    ("ext", "밖에서 열기", "OpenInNew", '<path d="M14 4h6v6M20 4l-8.5 8.5M18 14v6H4V6h6"/>'),
    ("ms", "원고", "EditNote", '<path d="M4 7h11M4 11h11M4 15h6M13 20l.8-2.8 5.6-5.6 2 2-5.6 5.6z"/>'),
    ("pin", "고정", "PushPin", '<path d="M9 3.5h6l-1 6.5 3 3H7l3-3zM12 13v7.5"/>'),
    ("inv", "보관(장 · 개요)", "Inventory2", '<path d="M3.5 4.5h17v4h-17zM5 8.5v11h14v-11M10 12h4"/>' + _d(12, 6.5, 1.1)),
    ("note", "메모", "StickyNote2", '<path d="M4.5 4.5h15v10l-5 5h-10zM14.5 19.5v-5h5M8 9h8M8 12.5h4"/>'),
    ("rename", "제목 수정", "DriveFileRenameOutline", '<path d="M4 20l1-3.5L15.5 6l2.5 2.5L7.5 19zM13.5 8l2.5 2.5M12 20h8"/>'),
    ("personoff", "이름 없음", "PersonOff", '<circle cx="12" cy="8.5" r="3.6"/><path d="M5 20c1-3.7 3.8-5.6 7-5.6s6 1.9 7 5.6M4 4l16 16"/>'),
    ("arch", "보관", "Archive", '<rect x="3.5" y="4.5" width="17" height="4" rx=".5"/><path d="M5 8.5V19.5h14V8.5M10 12h4"/>'),
    ("unarch", "되돌리기", "Unarchive", '<rect x="3.5" y="4.5" width="17" height="4" rx=".5"/><path d="M5 8.5V19.5h14V8.5M12 17v-5M9.5 14l2.5-2.5 2.5 2.5"/>'),
    ("swap", "유형 변경", "SwapHoriz", '<path d="M4 8.5h15l-3.5-3.5M20 15.5H5l3.5 3.5"/>'),
    ("sup", "각주 달기", "Superscript", '<path d="M4 8l8 11M12 8l-8 11M16 5.3a1.9 1.9 0 0 1 3.6.6c0 1.6-3.6 2.3-3.6 4.1h3.8"/>'),
    ("palette", "색 · 테마", "Palette", '<path d="M12 3.5a8.5 8.5 0 1 0 0 17c1.4 0 2-1.1 1.4-2.3-.6-1.3.3-2.7 1.8-2.7H17a3.5 3.5 0 0 0 3.5-3.5c0-4.8-3.8-8.5-8.5-8.5z"/>' + _d(7.8, 11, 1.2) + _d(10.5, 7.2, 1.2) + _d(15, 7.6, 1.2)),
    ("info", "알림 · 안내", "Info", '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5"/>' + _d(12, 7.9, 1.2)),
    ("hour", "사건 · 사무소", "HourglassEmpty", '<path d="M7 3.5h10M7 20.5h10M8 3.5c0 4.3 8 4.3 8 8.5s-8 4.2-8 8.5M16 3.5c0 4.3-8 4.3-8 8.5s8 4.2 8 8.5"/>'),
    ("chap", "장", "HistoryEdu", '<path d="M6.5 4.5h11a2 2 0 0 1 0 4H8.5M6.5 4.5a2 2 0 0 0 0 4h2v10a1.5 1.5 0 0 0 3 0V17h8"/><path d="M12 12.5h5"/>'),
    ("doc", "문서", "Description", f'<path d="{PAGE}M9.5 12.5h5M9.5 16h5"/>'),
    ("wiki", "위키", "Article", '<rect x="4.5" y="3.5" width="15" height="17" rx="1"/><path d="M8 8h8M8 12h8M8 16h5"/>'),
    ("dash", "개요", "Dashboard", '<rect x="4" y="4" width="7" height="9" rx=".5"/><rect x="13" y="4" width="7" height="5" rx=".5"/><rect x="13" y="11" width="7" height="9" rx=".5"/><rect x="4" y="15" width="7" height="5" rx=".5"/>'),
    ("up", "위로 옮기기", "ArrowUpward", '<path d="M12 20V5M6 11l6-6 6 6"/>'),
    ("down", "아래로 옮기기", "ArrowDownward", '<path d="M12 4v15M6 13l6 6 6-6"/>'),
    ("below", "아래에 삽입", "VerticalAlignBottom", '<path d="M5 20h14M12 4v11M8 11l4 4 4-4"/>'),
    ("addbox", "블록 넣기", "AddBox", '<rect x="4" y="4" width="16" height="16" rx="1"/><path d="M12 8v8M8 12h8"/>'),
    ("wifi", "웹에 연결", "Wifi", '<path d="M3.5 9.5a12 12 0 0 1 17 0M6.5 12.8a8 8 0 0 1 11 0M9.4 16a3.8 3.8 0 0 1 5.2 0"/>' + _d(12, 19, 1.3)),
    ("qr", "QR 읽기", "QrCodeScanner", '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>'),
    ("tune", "앱 설정", "Tune", '<path d="M4 7h9M17.5 7H20M4 17h3.5M12 17h8"/><path d="M15.2 4.6L17.6 7l-2.4 2.4L12.8 7zM9.7 14.6l2.4 2.4-2.4 2.4L7.3 17z"/>'),
    ("set", "설정", "Settings", '<path d="M12 3.5l1.7 2.2 2.7-.6.6 2.7 2.2 1.7-1.2 2.5 1.2 2.5-2.2 1.7-.6 2.7-2.7-.6L12 20.5l-1.7-2.2-2.7.6-.6-2.7-2.2-1.7 1.2-2.5-1.2-2.5 2.2-1.7.6-2.7 2.7.6z"/><circle cx="12" cy="12" r="2.8"/>'),
    ("restore", "되살리기", "Restore", '<path d="M4.7 13.5A7.5 7.5 0 1 0 6.7 6.7L4.5 9M4.5 4.5V9H9M12 8v4.5l3 2"/>'),
    ("globe", "링크 블록", "Public", '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c-3.2 3.2-3.2 13.8 0 17M12 3.5c3.2 3.2 3.2 13.8 0 17"/>'),
    ("notes", "글 블록", "Notes", '<path d="M4 6h16M4 10h16M4 14h16M4 18h10"/>'),
    ("share", "파일로 내보내기", "IosShare", '<path d="M12 3.5v11M8 7.5l4-4 4 4M8 10.5H5.5v10h13v-10H16"/>'),
    ("quote", "인용", "FormatQuote", '<path d="M5 17.5l2-5H5V7h5v5.5l-2 5zM14 17.5l2-5h-2V7h5v5.5l-2 5z"/>'),
    ("fopen", "파일 열기", "FileOpen", f'<path d="{PAGE}M9 14.5h6M13 12l2.5 2.5L13 17"/>'),
    ("err", "오류", "ErrorOutline", '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5"/>' + _d(12, 16.3, 1.2)),
    ("cat", "분류", "Category", '<path d="M12 3.5l4 6.5H8z"/><circle cx="16.8" cy="16.8" r="3.3"/><rect x="4" y="13.5" width="6.5" height="6.5" rx=".5"/>'),
    ("person", "인물", "Person", '<circle cx="12" cy="8.5" r="3.6"/><path d="M5 20c1-3.7 3.8-5.6 7-5.6s6 1.9 7 5.6"/>'),
    ("flag", "국가", "Flag", '<path d="M6.5 21V3.5M6.5 4.5h11l-2.5 4 2.5 4h-11"/>'),
    ("shield", "세력", "Shield", '<path d="M12 3.5l7 2.6v5.4c0 4.4-3 7.6-7 9-4-1.4-7-4.6-7-9V6.1z"/>'),
    ("place", "장소", "Place", '<path d="M12 20.5s-6-5.4-6-10a6 6 0 0 1 12 0c0 4.6-6 10-6 10z"/>' + _d(12, 10.5, 1.6)),
    ("mark", "용어 · 책갈피", "Bookmark", '<path d="M7 3.5h10v17l-5-3.6-5 3.6z"/>'),
    ("saved", "저장됨", "CloudDone", '<path d="M7.5 18.5a4.5 4.5 0 0 1-.6-9 5.5 5.5 0 0 1 10.6 1.4 3.8 3.8 0 0 1-.5 7.6z"/><path d="M9.6 13.8l1.9 1.9 3.4-3.4"/>'),
    ("sync", "저장 중", "Sync", '<path d="M5 12a7 7 0 0 1 12.2-4.7M19 12a7 7 0 0 1-12.2 4.7M17.5 3.5v4h-4M6.5 20.5v-4h4"/>'),
    ("eye", "보기", "Visibility", '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>'),
    ("drag", "끌어 옮기기", "DragIndicator", _d(9, 6.5, 1.3) + _d(15, 6.5, 1.3) + _d(9, 12, 1.3) + _d(15, 12, 1.3) + _d(9, 17.5, 1.3) + _d(15, 17.5, 1.3)),
    ("copy", "복사", "ContentCopy", '<rect x="8.5" y="8.5" width="11" height="12" rx="1"/><path d="M15.5 8.5V4.5h-11v12h4"/>'),
    ("help", "도움말", "HelpOutline", '<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.6a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .9-1 1.6v.4"/>' + _d(12, 16.7, 1.15)),
    ("key", "열쇠", "Key", '<circle cx="8" cy="15.5" r="3.8"/><path d="M10.7 12.8L19.5 4M16.5 7l2.5 2.5M14.2 9.3l2 2"/>'),
    ("sun", "밝게", "WbSunny", '<circle cx="12" cy="12" r="3.6"/><path d="M12 3.5v2M12 18.5v2M3.5 12h2M18.5 12h2M6 6l1.4 1.4M16.6 16.6L18 18M6 18l1.4-1.4M16.6 7.4L18 6"/>'),
    ("moon", "어둡게", "NightsStay", '<path d="M19.5 14.6A7.8 7.8 0 1 1 9.4 4.5a6.2 6.2 0 0 0 10.1 10.1z"/>'),
]
for _k, _ko, _app, _svg in ICONS:
    IC.setdefault("vbp_" + _k, _svg if _svg is not None else IC["v4_x"])


def vi(k, size=18, sw=1.5):
    """변형 B 아이콘(24dp 격자). 휴대폰 틀에서 24dp = 19px."""
    return ic("vbp_" + k, size, sw)


def vrow(title, sub="", icon=None, end="", cls="", attrs=""):
    """키트 row()와 같은 모양 — 아이콘만 변형 B 세트."""
    ico = f'<span class="ico">{vi(icon, 17)}</span>' if icon else ""
    sb = f"<i>{sub}</i>" if sub else ""
    en = f'<span class="end">{end}</span>' if end else ""
    return f'<div class="v4-row{" " + cls if cls else ""}" {attrs}>{ico}<span class="tx">{title}{sb}</span>{en}</div>'


def vempty(icon, title, body):
    return f'<div class="v4-empty"><span class="ei">{vi(icon, 30, 1.1)}</span><b>{title}</b><p>{body}</p></div>'


# ───────────────────────── CSS ─────────────────────────
CSS = r"""
/* ═════ 변형 B · 부품 ═════ 견본 판(축척 ×0.79) · 아이보리 종이 범위 · 상태 */
.vb-p-card{margin:0;display:flex;flex-direction:column;gap:10px;width:620px}
.vb-p-card.solo{width:300px}
.vb-p-pair{display:flex;gap:20px;align-items:stretch}
.vb-p-pl{position:relative;width:300px;box-sizing:border-box;padding:12px 14px 16px;border-radius:6px;overflow:hidden;display:flex;flex-direction:column;gap:10px;--vb-bg:#111111;--vb-ac:#C4B8F4;--vb-cont:#222222}
.vb-p-pl.ink{background:#111111;box-shadow:inset 0 0 0 1px rgba(238,238,238,.14)}
.vb-p-pl.lt{background:#F4F1EA;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08);--vb-bg:#F4F1EA;--vb-ac:#4B3AA6;--vb-cont:#ebe7de}
.vb-p-pl.lt .vb-p-pb{background:#fcfcfc;--vb-bg:#fcfcfc;--v4-pn:#fcfcfc;--v4-solid:#fcfcfc;--vb-cont:#f0f0f0}
.vb-p-md{font:600 9px/1 var(--fs);letter-spacing:.1em;color:var(--v4-t3);margin-bottom:2px}
.vb-p-st{display:block;font:400 9px/1.3 var(--fs);color:var(--v4-t3);margin:0 0 4px;font-style:normal}
.vb-p-g{display:flex;flex-direction:column;gap:2px}
.vb-p-line{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.vb-p-p3{display:flex;flex-direction:column;gap:8px}
.v4-v .vb-p-p3 .v4-pill>span{padding:0 19px}
.vb-p-cap{font-size:12.5px;line-height:1.5;max-width:620px}
.vb-p-cap b{display:block;font-size:13.5px;font-weight:600}
.vb-p-cap>span{display:block;color:var(--ink2);margin-top:2px}
.vb-p-cap .tg{display:inline-block;font-size:11px;border:1px solid var(--ln);border-radius:3px;padding:0 5px;margin-left:6px;color:var(--ink2);font-weight:400}
table.vb-p-spec{border-collapse:collapse;width:100%;font-size:11.5px;line-height:1.45;margin-top:6px}
table.vb-p-spec td,table.vb-p-spec th{border-top:1px solid var(--ln,#ddd);padding:4px 6px;text-align:left;vertical-align:top}
table.vb-p-spec th{font-weight:600;color:var(--ink2);font-size:11px}
table.vb-p-spec td:first-child{white-space:nowrap;color:var(--ink2)}
table.vb-p-spec code,.vb-p-ref code{font-family:ui-monospace,Menlo,monospace;font-size:.92em}
.vb-p-pl .v4-top{position:relative;top:auto;left:auto;right:auto;margin:0 -10px}
.vb-p-pl .v4-pn{position:relative}

/* ── 아이보리 종이: 남청 머리 띠 + 아이보리 몸. 몸 안은 밝은 토큰으로 다시 선언(먹 화면 안에서도) ── */
.vb-p-paper{border:1px solid var(--v4-ln2);box-sizing:border-box;position:relative}
.vb-p-ph{position:relative;display:flex;align-items:center;gap:6px;min-height:38px;padding:0 4px 0 12px;background:#283152;color:#eeeeee;font:400 15px/1.3 var(--fsr)}
.vb-p-ph .tt{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-p-ph small{display:block;font:400 9px/1.3 var(--fsr);color:#b4b4b4;letter-spacing:.06em}
.vb-p-ph .ib{width:38px;height:38px;display:grid;place-items:center;color:#eeeeee;flex:none}
.vb-p-ph .hdl{position:absolute;left:50%;top:4px;width:26px;height:3px;margin-left:-13px;background:rgba(238,238,238,.42)}
.vb-p-ph.hs{padding-top:9px;min-height:44px}
.vb-p-pb{--vb-bg:#F4F1EA;--vb-ac:#4B3AA6;--vb-cont:#ebe7de;
  --v4-t1:#202020;--v4-t2:#646464;--v4-t3:#646464;--v4-ln:rgba(32,32,32,.16);--v4-ln2:rgba(32,32,32,.34);
  --v4-pn:#F4F1EA;--v4-solid:#F4F1EA;--v4-row:transparent;--v4-in:#fcfcfc;--v4-band:%BAND_L%;
  --v4-cur:#ECEEF7;--v4-curbar:#3A4A8C;--v4-gold:#76685A;--v4-danger:#B3261E;
  background:#F4F1EA;color:#202020;padding:10px 12px 12px;font-size:11px;line-height:1.55}
.v4-v .vb-p-pb .v4-pill{--d:rgba(32,32,32,.4)}
.v4-v .vb-p-pb .v4-pill.pr{--b:#202020;--f:#202020;--t:#F4F1EA;--d:rgba(244,241,234,.5)}
.vb-p-body{font:400 12.6px/1.75 var(--fsr);color:#202020;margin:0}
.vb-p-body+.vb-p-body{margin-top:7px}
.vb-p-body a,.vb-p-lk{color:#4B3AA6;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:2px}
.vb-p-prow{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 2px;border-bottom:1px solid var(--v4-ln);box-sizing:border-box}
.vb-p-prow:last-child{border-bottom:0}
.vb-p-prow.vb-p-dn{background:rgba(32,32,32,.08);margin:0 -12px;padding-left:14px;padding-right:14px}
.vb-p-prow .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vb-p-prow .tx{flex:1;min-width:0;font-size:11.5px;color:var(--v4-t1)}
.vb-p-prow .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-p-prow .end{font-size:9.5px;color:var(--v4-t2)}
.vb-p-prow .st{color:var(--v4-gold);display:inline-block;vertical-align:-1px;margin-left:3px}

/* ── 상태 공통 ── */
.vb-p-off{opacity:.38;pointer-events:none}
/* 포커스 고리 — 2dp, 글 색(먹 위 #eeeeee · 종이 위 #202020), 바탕과 2dp 띄움 */
.vb-p-fr{display:inline-block;padding:2px;background:var(--v4-t1);flex:none;
  clip-path:polygon(13.3px 0,calc(100% - 13.3px) 0,100% 50%,calc(100% - 13.3px) 100%,13.3px 100%,0 50%)}
.vb-p-fr>i{display:block;padding:2px;background:var(--vb-bg);font-style:normal;
  clip-path:polygon(12.2px 0,calc(100% - 12.2px) 0,100% 50%,calc(100% - 12.2px) 100%,12.2px 100%,0 50%)}
.vb-p-fr>i>.v4-pill{display:block}
.vb-p-fbox{box-shadow:0 0 0 2px var(--vb-bg),0 0 0 4px var(--v4-t1)!important}
/* 눌림 — 알약: 면에 글 색 12% 겹침 + 0.97배 */
.vb-p-pl .v4-pill{transition:transform 100ms cubic-bezier(.2,0,0,1)}
.vb-p-pl .v4-pill>span{transition:background-color 100ms linear}
.v4-v .v4-pill.vb-p-dn,.v4-v .vb-p-live .v4-pill:active{transform:scale(.97)}
.v4-v .v4-pill.vb-p-dn>span,.v4-v .vb-p-live .v4-pill:active>span{background:color-mix(in srgb,var(--f) 88%,var(--t))}
.vb-p-spin{display:inline-block;width:14px;height:14px;flex:none}
.vb-p-spin svg{display:block}

/* ── 아이콘 단추 · 48dp. 눌림 = 원 고리 + 옅은 면(게임 아이콘 탭 줄의 고리), 켬 = 금 고리 ── */
.vb-p-ib{position:relative;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none;border-radius:50%;cursor:pointer}
.vb-p-ib::before{content:"";position:absolute;inset:3px;border-radius:50%;border:1px solid transparent;transition:background-color 100ms linear,border-color 100ms linear}
.vb-p-ib>svg{position:relative}
.vb-p-ib.vb-p-dn::before,.vb-p-live .vb-p-ib:active::before{background:color-mix(in srgb,var(--v4-t1) 12%,transparent);border-color:var(--v4-ln2)}
.vb-p-ib.on{color:var(--v4-t1)}.vb-p-ib.on::before{border-color:var(--v4-gold)}
.vb-p-ib.fav{color:var(--v4-gold)}
.vb-p-ib.vb-p-fbox{border-radius:50%}

/* ── 저장 상태 ── */
.vb-p-save{display:inline-flex;align-items:center;gap:3px;font:500 9.5px/1 var(--fs);color:var(--v4-t2);padding:0 6px;white-space:nowrap}
.vb-p-save.bad{color:var(--v4-danger)}

/* ── 떠 있는 단추 — 아이보리 육각(먹 위) / 먹 육각(밝게) ── */
.vb-p-fab{filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
.vb-p-pl.lt .vb-p-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.16))}
.v4-v .v4-pill.vb-p-fab>span{height:42px;padding:0 24px;font-size:12.5px}
.v4-v .v4-pill.vb-p-fab.ico>span{padding:0 16px}
.v4-v .v4-pill.vb-p-fab.ico>span::before,.v4-v .v4-pill.vb-p-fab.ico>span::after{display:none}

/* ── 분류 칩 — 작은 육각, 고름 = 금 테 ── */
.vb-p-chips{display:flex;gap:5px;flex-wrap:wrap}
.vb-p-chip{--b:var(--v4-ln2);display:inline-block;background:var(--b);padding:1px;flex:none;cursor:pointer;
  clip-path:polygon(8px 0,calc(100% - 8px) 0,100% 50%,calc(100% - 8px) 100%,8px 100%,0 50%)}
.vb-p-chip>span{display:flex;align-items:center;gap:4px;height:25px;padding:0 12px 0 11px;background:var(--vb-bg);color:var(--v4-t2);font:400 11px/1 var(--fs);white-space:nowrap;
  clip-path:polygon(7.6px 0,calc(100% - 7.6px) 0,100% 50%,calc(100% - 7.6px) 100%,7.6px 100%,0 50%);transition:background-color 100ms linear}
.vb-p-chip>span b{font-weight:400;color:var(--v4-t3);margin-left:1px}
.vb-p-chip.on{--b:var(--v4-gold)}.vb-p-chip.on>span{color:var(--v4-t1)}.vb-p-chip.on>span b{color:var(--v4-gold)}
.vb-p-chip.vb-p-dn>span,.vb-p-live .vb-p-chip:active>span{background:color-mix(in srgb,var(--v4-t1) 12%,var(--vb-bg))}
.vb-p-chip.vb-p-fc{--b:var(--v4-t1);padding:2px}
/* 고르기 막대(CvSegmented) — 가는 홈 + 고른 칸 금 테 */
.vb-p-seg{display:flex;gap:2px;padding:2px;border:1px solid var(--v4-ln2);box-sizing:border-box}
.vb-p-seg span{flex:1;height:32px;display:grid;place-items:center;font:400 11px/1 var(--fs);color:var(--v4-t2);border:1px solid transparent;cursor:pointer;white-space:nowrap}
.vb-p-seg span.on{border-color:var(--v4-gold);color:var(--v4-t1);font-weight:600;background:color-mix(in srgb,var(--v4-t1) 6%,transparent)}
.vb-p-seg span.vb-p-dn{background:color-mix(in srgb,var(--v4-t1) 12%,transparent)}

/* ── 목록 줄 ── */
.vb-p-pl .v4-row .tx i{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vb-p-pl .v4-row.vb-p-dn,.vb-p-live .v4-row:active{background:color-mix(in srgb,var(--v4-t1) 10%,transparent)}
.vb-p-pl .v4-row.v4-gold{border-color:transparent}

/* ── 스위치 · 체크 · 라디오 · 슬라이더 ── */
.vb-p-hit{position:relative;width:38px;height:38px;display:grid;place-items:center;flex:none;border-radius:50%;cursor:pointer}
.vb-p-hit.vb-p-dn{background:color-mix(in srgb,var(--v4-t1) 12%,transparent)}
.vb-p-sw{position:relative;display:inline-block;width:40px;height:24px;flex:none;background:var(--v4-ln2);cursor:pointer;
  clip-path:polygon(9px 0,31px 0,40px 50%,31px 100%,9px 100%,0 50%);transition:background-color 150ms linear}
.vb-p-sw::before{content:"";position:absolute;inset:1px;background:var(--vb-bg);transition:background-color 150ms linear;
  clip-path:polygon(8.6px 0,calc(100% - 8.6px) 0,100% 50%,calc(100% - 8.6px) 100%,8.6px 100%,0 50%)}
.vb-p-sw::after{content:"";position:absolute;top:50%;left:9px;width:8px;height:8px;margin-top:-4px;background:var(--v4-t2);transform:rotate(45deg);
  transition:left 150ms cubic-bezier(.2,0,0,1),background-color 150ms linear}
.vb-p-sw.on{background:var(--v4-t1)}.vb-p-sw.on::before{background:var(--v4-t1)}.vb-p-sw.on::after{left:23px;background:var(--vb-bg)}
.vb-p-sw.vb-p-dn::after{width:10px;height:10px;margin-top:-5px}
.vb-p-cb{width:15px;height:15px;border:1.5px solid var(--v4-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;color:transparent;transition:background-color 100ms linear}
.vb-p-cb.on{background:var(--v4-t1);border-color:var(--v4-t1);color:var(--vb-bg)}
.vb-p-cb svg{display:block}
.vb-p-rd{position:relative;width:16px;height:16px;border-radius:50%;border:1.5px solid var(--v4-t2);box-sizing:border-box;flex:none}
.vb-p-rd.on{border-color:var(--v4-t1)}
.vb-p-rd.on::after{content:"";position:absolute;left:50%;top:50%;width:6px;height:6px;margin:-3px 0 0 -3px;background:var(--v4-t1);transform:rotate(45deg)}
.vb-p-err .vb-p-cb,.vb-p-err .vb-p-rd{border-color:var(--v4-danger)}
.vb-p-rrow{display:flex;gap:6px;padding:6px 8px 6px 2px;border:1px solid var(--v4-ln);background:var(--v4-row);box-sizing:border-box;cursor:pointer}
.vb-p-rrow+.vb-p-rrow{margin-top:4px}
.vb-p-rrow.on{border-color:var(--v4-gold)}
.vb-p-rrow .tx{flex:1;min-width:0;font-size:11px;line-height:1.4;padding-top:9px}
.vb-p-rrow .tx b{display:block;font-weight:600;font-size:11.5px}
.vb-p-rrow .tx i{display:block;font-style:normal;color:var(--v4-t2);font-size:9.5px}
.vb-p-sl{display:flex;flex-direction:column;gap:2px}
.vb-p-sl .hd{display:flex;justify-content:space-between;font-size:10.5px;color:var(--v4-t1)}
.vb-p-sl .hd i{font-style:normal;color:var(--v4-t2);font-variant-numeric:tabular-nums}
.vb-p-sl .tr{position:relative;height:30px;cursor:pointer}
.vb-p-sl .tr::before{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:var(--v4-ln2)}
.vb-p-sl .tr>b{position:absolute;left:0;top:50%;height:2px;margin-top:-1px;background:var(--v4-t1)}
.vb-p-sl .tr>i{position:absolute;top:50%;width:11px;height:11px;margin:-5.5px 0 0 -5.5px;background:var(--v4-t1);transform:rotate(45deg);box-shadow:0 0 0 3px var(--vb-bg)}
.vb-p-sl.vb-p-dn .tr>i{width:14px;height:14px;margin:-7px 0 0 -7px}

/* ── 입력칸(OutlinedTextField) · 찾기 칸 ── */
.vb-p-fl .v4-in{min-height:42px}
.vb-p-fl .v4-in+.v4-in{margin-top:0}
.vb-p-fl .v4-in.bad{border-color:var(--v4-danger)}.vb-p-fl .v4-in.bad .lb{color:var(--v4-danger)}
.vb-p-fl .v4-in .tl{margin-left:auto;color:var(--v4-danger);display:grid}
.vb-p-help{display:flex;gap:4px;font-size:9.5px;line-height:1.45;color:var(--v4-t2);margin:3px 0 0 2px}
.vb-p-help.bad{color:var(--v4-danger)}
.vb-p-help .ct{margin-left:auto;font-variant-numeric:tabular-nums}
.vb-p-fl .v4-in.vb-p-off{opacity:.38}
.vb-p-find{position:relative;display:flex;align-items:center;gap:8px;height:44px;padding:0 4px 0 12px;border:1px solid var(--v4-ln2);background:var(--v4-in);box-sizing:border-box;color:var(--v4-t1);font-size:11.5px}
.vb-p-find>svg{color:var(--v4-t2);flex:none}
.vb-p-find .q{flex:1;min-width:0;white-space:nowrap;overflow:hidden}
.vb-p-find .ph0{color:var(--v4-t3)}
.vb-p-find .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);vertical-align:-3px;margin:0 1px}
.vb-p-find.on{border-color:var(--v4-gold)}
.vb-p-find .x{width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2)}

/* ── 메뉴 · 확인 창 · 시트 ── */
.vb-p-menu{width:200px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5)}
.vb-p-pl.lt .vb-p-menu{box-shadow:0 12px 26px rgba(0,0,0,.16)}
.vb-p-menu .v4-row{background:none;border-color:transparent;font-size:11.5px;padding-left:8px;min-height:38px}
.vb-p-menu .v4-row+.v4-row{margin-top:0}
.vb-p-menu .v4-row.vb-p-dn{background:color-mix(in srgb,var(--v4-t1) 10%,transparent)}
.vb-p-menu .v4-row .end{color:var(--v4-gold);display:grid}
.vb-p-ml{display:block;padding:8px 8px 2px;font-size:9.5px;color:var(--v4-t2)}
.vb-p-dlg{padding:16px 16px 12px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.vb-p-pl.lt .vb-p-dlg{box-shadow:0 14px 30px rgba(0,0,0,.16)}
.vb-p-dlg .v4-band{font-size:15px;line-height:1.55}
.vb-p-dlg .v4-acts{margin-top:14px}
.vb-p-scr{position:relative;height:430px;margin:-6px -14px -16px;overflow:hidden}
.vb-p-scr>.bg{position:absolute;inset:0;padding:12px 14px;display:flex;flex-direction:column;gap:4px}
.vb-p-scr .v4-dim{z-index:2}
.vb-p-pl.lt .v4-dim{background:rgba(32,32,32,.32)}
.vb-p-scr .vb-p-sheet{position:absolute;left:0;right:0;bottom:0;z-index:3;border-width:1px 0 0}
.vb-p-sheet .vb-p-pb{padding:14px 16px 16px;display:flex;flex-direction:column;gap:13px}
.vb-p-sheet .v4-acts{display:flex;gap:8px;margin-top:2px}
.vb-p-sheet .v4-acts>.v4-pill{flex:1}.vb-p-sheet .v4-acts>.v4-pill>span{width:100%;box-sizing:border-box}
.vb-p-sheet .v4-in{min-height:42px}.vb-p-sheet .v4-in+.v4-in{margin-top:0}
.vb-p-pl .vb-p-rp.rp{position:absolute;right:10px;top:10px;bottom:auto;left:auto;width:auto;height:auto;border-radius:0;z-index:6;font:400 10.5px/1 var(--fs);color:var(--v4-t1);border:1px solid var(--v4-ln2);background:var(--vb-bg);padding:7px 10px;cursor:pointer}

/* ── 아바타 · 개수 ── */
.vb-p-av{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--vb-cont);border:1px solid var(--v4-ln2);box-sizing:border-box;font:400 12px/1 var(--fsr);color:var(--v4-t1);flex:none}
.vb-p-av.on{border:2px solid var(--vb-ac)}
.vb-p-av.lg{width:36px;height:36px;font-size:15px}
.vb-p-nums{display:flex;align-items:flex-end;gap:20px;flex-wrap:wrap}
.vb-p-nums .k{display:block;font-size:9.5px;color:var(--v4-t2);margin-bottom:3px}
.vb-p-nums .u{font-size:11px;color:var(--v4-t2);margin-left:3px}
.vb-p-nums .v4-num.sm{font-size:24px}

/* ── 움직임: 시트가 아래에서 올라오며 종이 몸이 펴짐 · 진행 원 ── */
@keyframes vbpRise{from{transform:translateY(100%)}to{transform:none}}
@keyframes vbpOpen{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes vbpDim{from{opacity:0}to{opacity:1}}
@keyframes vbpFade{from{opacity:0}to{opacity:1}}
@keyframes vbpTurn{to{transform:rotate(360deg)}}
.mv.go .vb-p-sheet{animation:vbpRise 300ms cubic-bezier(.05,.7,.1,1) both}
.mv.go .vb-p-sheet .vb-p-pb{animation:vbpOpen 300ms cubic-bezier(.05,.7,.1,1) 90ms both}
.mv.go .vb-p-scr .v4-dim{animation:vbpDim 300ms linear both}
.vb-p-spin.go svg,.mv.go .vb-p-spin svg{animation:vbpTurn 900ms linear 3}
.vb-p-spin.hold svg{animation:none}
@media (prefers-reduced-motion:reduce){
  .mv.go .vb-p-sheet,.mv.go .vb-p-sheet .vb-p-pb{animation:vbpFade 150ms linear both}
  .vb-p-spin.go svg,.mv.go .vb-p-spin svg{animation:none}
  .vb-p-pl *{transition-duration:1ms!important}}
body.rm .mv.go .vb-p-sheet,body.rm .mv.go .vb-p-sheet .vb-p-pb{animation:vbpFade 150ms linear both}
body.rm .vb-p-spin.go svg,body.rm .mv.go .vb-p-spin svg{animation:none}
body.rm .vb-p-pl *{transition-duration:1ms!important}

/* ── 아이콘 판 ── */
.vb-p-icb{width:1180px;max-width:100%;border-radius:6px;overflow:hidden;box-sizing:border-box}
.vb-p-icb.ink{background:#111111;padding:16px 18px 10px}
.vb-p-icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:4px 6px}
.vb-p-ic{display:flex;flex-direction:column;align-items:center;gap:5px;padding:10px 2px 8px;text-align:center}
.vb-p-ic .z{display:flex;align-items:center;gap:10px;color:var(--v4-t1)}
.vb-p-ic .z .r{color:var(--v4-t2)}
.vb-p-ic b{font:400 10px/1.3 var(--fs);color:var(--v4-t1)}
.vb-p-ic code{font:400 9px/1.2 ui-monospace,Menlo,monospace;color:var(--v4-t2);background:none!important;padding:0!important}
.vb-p-kl{display:flex;gap:18px;flex-wrap:wrap;margin:4px 0 6px}
.vb-p-kl figure{margin:0;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:11px;color:var(--ink2)}
.vb-p-kl .kb{position:relative;width:96px;height:96px;background:#111111;color:#eeeeee;border-radius:4px;
  background-image:linear-gradient(rgba(238,238,238,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(238,238,238,.08) 1px,transparent 1px);background-size:4px 4px}
.vb-p-kl .kb::before{content:"";position:absolute;inset:12px;border:1px dashed rgba(143,178,242,.55)}
.vb-p-kl .kb svg{position:absolute;inset:0}

/* ── 토큰 표 · 견본 ── */
.vb-p-ref{font-size:12.5px;line-height:1.65;max-width:1180px}
table.vb-p-t{border-collapse:collapse;font-size:12px;width:100%;max-width:1180px;margin:8px 0 6px}
table.vb-p-t td,table.vb-p-t th{border-top:1px solid var(--ln,#ddd);padding:5px 8px;text-align:left;vertical-align:middle}
table.vb-p-t th{font-size:11.5px;color:var(--ink2,#666);font-weight:600}
table.vb-p-t td.ok{color:inherit}table.vb-p-t td.ng{color:var(--cr,#B3261E);font-weight:600}
.vb-p-sw2{display:inline-block;width:16px;height:16px;border-radius:3px;vertical-align:-3px;margin-right:6px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.18)}
.vb-p-sp{display:flex;align-items:center;gap:10px;font-size:11.5px;margin:3px 0}
.vb-p-sp i{display:block;height:10px;background:#283152}
.vb-p-sp code{width:44px}
.vb-p-tyb{display:flex;gap:20px;flex-wrap:wrap}
.vb-p-ty{width:560px;border-radius:6px;overflow:hidden}
.vb-p-ty>.in{padding:12px 16px}
.vb-p-glare{display:flex;gap:18px;flex-wrap:wrap;margin:10px 0}
.vb-p-glare figure{margin:0;width:150px;font-size:11.5px;line-height:1.45;color:var(--ink2)}
.vb-p-glare figure b{display:block;color:var(--ink);font-weight:600}
.vb-p-mini{position:relative;width:150px;height:300px;border-radius:12px;background:#111111;overflow:hidden;margin-bottom:6px;box-shadow:0 0 0 1px rgba(128,128,128,.45)}
.vb-p-mini i{position:absolute;left:0;right:0;display:block}
""".replace("%BAND_L%", BAND_L)


# ───────────────────────── 조각 함수 ─────────────────────────
def plate(inner, mode="ink", cls="", style=""):
    md = {"ink": "어둡게 · 먹", "lt": "밝게 · 바탕 아이보리 · 종이 몸은 흰 면"}[mode]
    st = f' style="{style}"' if style else ""
    return f'<div class="vb-p-pl v4-v {mode}{" " + cls if cls else ""}"{st}><span class="vb-p-md">{md}</span>{inner}</div>'


def both(fn, cls="", style=""):
    """같은 부품을 어둡게(먹) · 밝게 두 판으로. fn(mode) → HTML."""
    return f'<div class="vb-p-pair">{plate(fn("ink"), "ink", cls, style)}{plate(fn("lt"), "lt", cls, style)}</div>'


def spec(rows):
    h = "<tr><th>부분</th><th>변형 B</th><th>앱 지금(파일:줄)</th></tr>"
    return '<table class="vb-p-spec">' + h + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows) + "</table>"


def card(pair, name, desc, rows, tag="", solo=False):
    tg = f'<span class="tg">{tag}</span>' if tag else ""
    return (f'<figure class="vb-p-card{" solo" if solo else ""}">{pair}<figcaption class="vb-p-cap"><b>{name}{tg}</b>'
            f'<span>{desc}</span>{spec(rows)}</figcaption></figure>')


def st(label):
    return f'<i class="vb-p-st">{label}</i>'


def g(label, html):
    return f'<div class="vb-p-g">{st(label)}{html}</div>'


def paper(head, body, small="", right=(), handle=False, cls=""):
    sm = f"<small>{small}</small>" if small else ""
    rt = "".join(f'<span class="ib">{vi(r, 17)}</span>' for r in right)
    hd = '<span class="hdl"></span>' if handle else ""
    return (f'<div class="vb-p-paper{" " + cls if cls else ""}"><div class="vb-p-ph{" hs" if handle else ""}">{hd}'
            f'<span class="tt">{sm}{head}</span>{rt}</div><div class="vb-p-pb">{body}</div></div>')


def focus_pill(label, kind=""):
    return f'<span class="vb-p-fr"><i>{pill(label, kind)}</i></span>'


def spinner(size=14, cls=""):
    return (f'<span class="vb-p-spin{" " + cls if cls else ""}" style="width:{size}px;height:{size}px" role="progressbar" aria-label="불러오는 중">'
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
            f'<circle cx="12" cy="12" r="9" opacity=".22"/><path d="M12 3a9 9 0 0 1 9 9"/></svg></span>')


def save_status(kind):
    if kind == "ok":
        return f'<span class="vb-p-save">{vi("saved", 13, 1.5)}저장됨</span>'
    if kind == "ing":
        return f'<span class="vb-p-save">{spinner(12)}저장 중</span>'
    return f'<span class="vb-p-save bad">{vi("err", 13, 1.5)}저장 실패</span>'


def ibtn(icon, cls="", size=18):
    return f'<span class="vb-p-ib{" " + cls if cls else ""}">{vi(icon, size)}</span>'


def chip(label, n=None, icon=None, cls=""):
    i = vi(icon, 13, 1.5) if icon else ""
    c = f"<b>{n}</b>" if n is not None else ""
    return f'<span class="vb-p-chip{" " + cls if cls else ""}" role="button"><span>{i}{label}{c}</span></span>'


def seg(opts, on=0, cls="", dn=None):
    return ('<div class="vb-p-seg' + (" " + cls if cls else "") + '">' + "".join(
        f'<span class="{"on" if i == on else ""}{" vb-p-dn" if i == dn else ""}">{o}</span>' for i, o in enumerate(opts)) + "</div>")


def sw(on=False, cls=""):
    return f'<span class="vb-p-sw{" on" if on else ""}{" " + cls if cls else ""}" role="switch" aria-checked="{"true" if on else "false"}"></span>'


CHECK = '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg>'


def cb(on=False):
    return f'<span class="vb-p-cb{" on" if on else ""}" role="checkbox" aria-checked="{"true" if on else "false"}">{CHECK}</span>'


def rd(on=False):
    return f'<span class="vb-p-rd{" on" if on else ""}" role="radio" aria-checked="{"true" if on else "false"}"></span>'


def hit(inner, cls=""):
    return f'<span class="vb-p-hit{" " + cls if cls else ""}">{inner}</span>'


def fld(label, value="", ph="", state=""):
    """state: "" 비어 있음 · "on" 포커스 · "fill" 채움 · "bad" 오류 · "off" 끔."""
    if state == "" and not value:
        return f'<div class="v4-in"><span class="ph0">{label}</span></div>'
    cls = {"on": " on", "bad": " bad", "off": " vb-p-off", "fill": ""}[state]
    if state == "on" and not value:
        body = f'<span class="cur"></span><span class="ph0">{ph}</span>'
    elif state == "on":
        body = f'{value}<span class="cur" style="margin-left:1px"></span>'
    else:
        body = value
    tail = f'<span class="tl">{vi("err", 15)}</span>' if state == "bad" else ""
    return f'<div class="v4-in{cls}"><span class="lb">{label}</span>{body}{tail}</div>'


# ───────────────────────── 1. 컴포넌트 ─────────────────────────
def c_topbar():
    def f(m):
        a = top("서재", small="CIVILIGHT", lead="vbp_menu", right=("vbp_fopen",))
        b = ('<div class="v4-top"><span class="ld">' + vi("back", 18) + '</span><span class="tt"><small>은빛 궁전의 밤 · 원고</small>'
             '<b>2장 · 연회 다음 날</b></span>' + save_status("ok") + ibtn("more", size=17) + '</div>')
        c = ('<div class="v4-top" style="border-bottom:1px solid var(--v4-ln)"><span class="ld">' + vi("back", 18) + '</span>'
             '<span class="tt"><small>위키 · 인물</small><b>에드먼드 그레이</b></span>' + save_status("ing")
             + ibtn("more", "vb-p-dn", 17) + '</div>')
        d = '<div class="vb-p-line" style="gap:4px">' + save_status("ok") + save_status("ing") + save_status("bad") + '</div>'
        return g("기본 — 앞 ≡ · 2단 머리 · 오른쪽 아이콘", a) + g("하위 화면 — ← · 저장 상태 · ⋮", b) + g("스크롤됨(아래 1dp 선) · ⋮ 눌림", c) + g("저장 상태 세 가지", d)
    return card(both(f), "위 막대 — 2단 머리",
                "막대는 먹 그대로(종이가 아님). 상위 이름(작은 회색 명조) 위, 지금 이름(명조) 아래 — 게임 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 5곳. "
                "앱처럼 64dp · 아이콘 칸 48dp, 저장 상태는 「저장됨 · 저장 중 · 저장 실패」 그대로(실패만 붉은 글).",
                [("높이 · 여백", "64dp · 좌우 4dp · 앞 칸 뒤 1dp 세로 선 + 12dp", "64dp · 4dp (Components.kt:133–134)"),
                 ("지금 이름", "Noto Serif KR 20sp 보통(400) · 한 줄 말줄임", "titleLarge 명조 20sp 굵게 (Theme.kt:158)"),
                 ("상위 이름", "명조 11sp · 자간 .06em · 보조 글 #8c8c94 / #646464", "subtitle bodySmall (Components.kt:140)"),
                 ("저장 상태", "아이콘 16dp(진행 원) + 12sp 500 · 실패 #F2B8B5 / #B3261E", "SaveStatus 16dp · labelSmall (Components.kt:311–323)"),
                 ("스크롤됨", "아래 1dp 선 rgba(238,238,238,.14) / rgba(32,32,32,.16)", "topBar 면 색 그대로")])


def c_pills():
    def f(m):
        rows = [("기본", pill("만들기", "pr"), pill("취소"), pill("영구 삭제", "dg")),
                ("눌림", pill("만들기", "pr", cls="vb-p-dn"), pill("취소", cls="vb-p-dn"), pill("영구 삭제", "dg", cls="vb-p-dn")),
                ("포커스", focus_pill("만들기", "pr"), focus_pill("취소"), focus_pill("영구 삭제", "dg")),
                ("끔", pill("만들기", "pr", cls="vb-p-off"), pill("취소", cls="vb-p-off"), pill("영구 삭제", "dg", cls="vb-p-off"))]
        g3 = '<div class="vb-p-p3 vb-p-live">' + "".join(g(a + " — 주 · 보조 · 위험", f'<div class="vb-p-line" style="gap:6px">{b}{c}{d}</div>') for a, b, c, d in rows) + "</div>"
        wide = g("넓게(이어 쓰기) · 아이콘", pill("이어 쓰기", "pr", icon="vbp_ms", cls="wd"))
        pp = paper("시트 몸 위 — 주 단추는 먹(셋째 = 눌림)", '<div class="vb-p-line">'
                   + pill("취소") + pill("만들기", "pr") + pill("만들기", "pr", cls="vb-p-dn") + "</div>")
        return g3 + wide + pp
    return card(both(f, cls="vb-p-live"), "알약 단추 — 주 · 보조 · 위험",
                "양 끝 뾰족한 육각(뽑기 · 관찰 · 의뢰 · 확인 창 5곳). 주 = 아이보리(먹 위) / 먹(밝게 · 종이 위), 보조 = 바탕색 + 가는 테, 위험 = 보조 + 붉은 글 — 색 면으로 칠하지 않는다. "
                "직접 눌러 보면 눌림이 보인다. 앱의 「불러오는 중」 단추는 없다(만들기는 이름이 비면 꺼질 뿐 — NewDocSheet.kt:326).",
                [("높이 · 끝", "48dp(틀 38px) · 끝 뾰족 14dp · 안쪽 마름모 점 5dp", "Button · OutlinedButton 48dp, 알약 모양 (NewDocSheet.kt:325–326)"),
                 ("글", "명조 15sp 400 · 좌우 30dp", "labelLarge 14sp 산세리프"),
                 ("눌림", "면 + 글 색 12% · 0.97배 · 100ms Standard(0.2,0,0,1)", "M3 상태 층 10%"),
                 ("포커스", "2dp 고리(글 색) · 바탕과 2dp 띄움, 육각 모양 따라", "M3 기본"),
                 ("끔", "불투명도 38%", "enabled=false (NewDocSheet.kt:326 canCreate)"),
                 ("위험", "글 #F2B8B5 / #B3261E · 테는 보조와 같음", "TextButton + error 색 (Common.kt:73–98)")])


def c_iconbtn():
    def f(m):
        a = '<div class="vb-p-line vb-p-live">' + "".join(g(l, x) for l, x in (
            ("기본", ibtn("search")), ("눌림", ibtn("search", "vb-p-dn")), ("포커스", ibtn("search", "vb-p-fbox")),
            ("끔", ibtn("search", "vb-p-off")), ("켬(즐겨찾기)", ibtn("starf", "fav")))) + "</div>"
        b = g("아이콘 탭 줄 — 지금 = 금 고리(넓은 화면 레일 · 고르기)", '<div class="vb-p-line" style="gap:2px">' + ibtn("dash") + ibtn("ms", "on") + ibtn("tree") + ibtn("wiki") + "</div>")
        c = g("종이 머리 띠 위 — 글 색 #eeeeee 고정", paper("에드먼드 그레이", '<span style="font-size:10px;color:#646464">머리 띠 아이콘은 띠 색 위에서 늘 밝은 글 색</span>', small="위키 · 인물", right=("pin", "more")))
        return a + b + c
    return card(both(f), "아이콘 단추",
                "48dp 칸에 24dp 아이콘. 눌림은 원 고리 + 옅은 면(게임 아이콘 탭 줄의 고리 — 설정 · 의뢰 · 캐릭터 3곳), 지금 고른 탭만 금 고리. "
                "켬 상태(즐겨찾기 · 고정)는 아이콘을 채우고 금 고리는 쓰지 않는다(금이 한 화면에 늘지 않게).",
                [("크기", "칸 48dp · 아이콘 24dp · 선 1.5dp", "IconButton 48dp (Components.kt:147–156)"),
                 ("보통 색", "#b4b4b4 / #646464(보조 글)", "onSurfaceVariant"),
                 ("눌림", "지름 40dp 원 · 1dp 테 + 글 색 12% · 100ms", "M3 상태 층 원"),
                 ("지금 탭", "1dp 금 고리 #C2AE98 / #76685A", "보라 막대(ProjectPanel.kt:169)"),
                 ("포커스", "2dp 고리 · 2dp 띄움", "M3 기본")])


def c_fab():
    def f(m):
        a = '<div class="vb-p-line vb-p-live" style="gap:14px;align-items:flex-end">' + g("기본(넓게)", pill("새 프로젝트", "pr", icon="vbp_add", cls="vb-p-fab")) \
            + g("눌림", pill("새 프로젝트", "pr", icon="vbp_add", cls="vb-p-fab vb-p-dn")) + "</div>"
        b = '<div class="vb-p-line vb-p-live" style="gap:14px;align-items:flex-end">' + g("아이콘만(개요 · 분류)", pill("", "pr", icon="vbp_add", cls="vb-p-fab ico")) \
            + g("포커스", '<span class="vb-p-fr"><i>' + pill("", "pr", icon="vbp_add", cls="vb-p-fab ico") + "</i></span>") \
            + g("읽기 전용(웹 편집 중)", '<span style="font-size:10px;color:var(--v4-t2)">감춤 — 앱 그대로</span>') + "</div>"
        return a + b
    return card(both(f), "떠 있는 단추",
                "오른쪽 아래 하나. 먹 위에서는 아이보리 육각 알약(뽑기 · 관찰의 아이보리 단추), 밝게에서는 먹 알약. "
                "앱의 「떠 있는 종이(흰 면 + 머리카락 테)」 생각은 그대로 — 주 동작(이어 쓰기 · 보내기)과 겹치면 그 화면의 주 단추에 양보.",
                [("높이", "56dp(틀 44px) · 넓게 좌우 30dp / 아이콘만 폭 64dp", "FloatingActionButton 56dp · 모서리 16dp (Components.kt:160–177)"),
                 ("면 · 글", "#F4F1EA + #202020 / #202020 + #F4F1EA", "surface + onSurface + 1dp hairline"),
                 ("그림자", "아래 4dp · 흐림 10dp · 45%(먹) / 16%(밝게)", "elevation 2–3dp"),
                 ("자리", "오른쪽 아래 16dp — 앱 그대로", "Library.kt:258 · Overview.kt:200 · Category.kt:169")])


def c_chips():
    def f(m):
        a = g("분류 칩 줄 — 「전체 24」 고름", '<div class="vb-p-chips vb-p-live" data-chips>' + chip("전체", 24, cls="on") + chip("인물", 9, "person")
              + chip("장소", 6, "place") + chip("사건", 4, "hour") + chip("용어", 5, "mark") + "</div>")
        b = '<div class="vb-p-line">' + g("눌림", chip("인물", 9, "person", "vb-p-dn")) + g("포커스", chip("인물", 9, "person", "vb-p-fc")) \
            + g("고름", chip("인물", 9, "person", "on")) + "</div>"
        c = g("고르기 막대 — 서리유리 세기", seg(["강하게", "적당히", "약하게"], 1, "vb-p-live"))
        d = g("끔 — 「서리유리를 고르면 켜져요」", seg(["강하게", "적당히", "약하게"], 1, "vb-p-off"))
        e = g("눌림 — 사진 | 아이콘", seg(["사진", "아이콘"], 0, dn=1))
        return a + b + c + d + e
    return card(both(f, cls="vb-p-live"), "분류 칩 · 고르기 막대(탭)",
                "칩은 작은 육각 + 가는 테, 고른 칩만 금 테(대화 선택지 · 탭 줄 지금 칸 5곳 이상). 숫자는 칩 안에서 회색(고르면 금). "
                "앱에 탭 줄(TabRow)은 없다 — 탭 자리는 고르기 막대(CvSegmented)라 그것을 그렸다. 칩 · 막대는 눌러 보면 고름이 바뀐다.",
                [("칩", "보이는 높이 34dp(틀 27px) · 누르는 영역 48dp(M3 최소 터치) · 끝 10dp · 1dp 테", "FilterChip 32dp · 고름 1dp subtle 테 (WikiListScreen.kt:123–140, AccentColors.kt:43–61)"),
                 ("칩 글", "산세리프 14sp · 아이콘 16dp · 칩 사이 6dp", "label 14sp · leadingIcon 18dp · 6dp"),
                 ("고르기 막대", "홈 1dp 테 · 칸 42dp + 3dp = 48dp · 고른 칸 1dp 금 테 + 글 600", "고른 칸만 흰 알약 · 42dp (Segmented.kt:40–86)"),
                 ("끔", "38%", "alpha 0.38 (Segmented.kt:52)")])


def c_rows():
    def f(m):
        a = '<div class="vb-p-live">' + vrow("표지", "사진 · 아이콘 · 모래시계 색", icon="image", end=vi("chevr", 14)) \
            + vrow("분류", "추가 · 이름 · 아이콘", icon="cat", end=vi("chevr", 14), cls="vb-p-dn") \
            + vrow("서재", icon="book", end="진행 중 3", cls="v4-cur") \
            + vrow("이름 · 소개 수정", icon="edit", cls="v4-gold") \
            + vrow("인물 대표색 보이기", "원고 프로필 테 · 화자 목록 · 노드 점에 문서의 대표색을 써요", icon="palette", cls="vb-p-off") \
            + vrow("영구 삭제", icon="delf", cls="dg") + "</div>"
        lab = '<div style="display:flex;justify-content:space-between;font-size:9px;color:var(--v4-t3);margin-bottom:-4px"><span>기본 · 눌림 · 지금(남청) · 고름(금) · 끔 · 위험</span></div>'
        sr = g("스위치 줄 — 줄 전체를 눌러도 바뀜", '<div class="v4-row vb-p-live" data-sw><span class="ico">' + vi("hour", 17) + '</span><span class="tx">큰 연출<i>봉인 · 모래시계 · 금 리본 · 액체 은</i></span>' + sw(True) + "</div>")
        return lab + a + sr
    return card(both(f), "목록 줄 — 먹 위(설정 · 패널 · 메뉴)",
                "짙은 반투명 행 + 1px 회색 테, 글은 산세리프(설정 행 · 대화 선택지 · 의뢰 상세 3곳). 지금 있는 곳 = 남청 판 + 세로 띠(앱 보라 막대 자리), "
                "고른 것 = 금 테. 긴 목록(위키 · 분류 문서 목록)은 다음 「종이 면」에서 괘선 줄로.",
                [("높이 · 여백", "56dp 이상 · 좌 12dp 우 10dp · 줄 사이 4dp", "ListRow 56dp · 16/10dp · 사이 14dp (Components.kt:202–235)"),
                 ("제목 · 보조", "산세리프 15sp / 12sp 회색 · 보조 한 줄 말줄임", "titleMedium 16sp SemiBold / bodyMedium 14sp (Theme.kt:159–162)"),
                 ("지금", "판 #283152 / #ECEEF7 → 오른쪽으로 옅게 · 세로 띠 3dp #8FB2F2 / #3A4A8C", "보라 막대 (ProjectPanel.kt:169)"),
                 ("눌림 · 끔", "글 색 10% 겹침 · 38%", "clickable 물결 · enabled=!readOnly (ProjectSettings.kt:152–159)"),
                 ("스위치 줄", "줄 전체 toggleable · 56dp", "SwitchRow (EffectsContent.kt:280–297)")])


def c_paper():
    body = ('<p class="vb-p-body">서른 해째 <a>식기장</a>의 은 식기를 맡아 온 집사. 연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.</p>'
            '<p class="vb-p-body">열쇠는 늘 허리춤에 지닌다고 말하지만, <a>마거릿 인</a>도 같은 열쇠를 맡았다.</p>')

    def f(m):
        a = g("위키 문서 본문 — 머리 띠(2단) + 아이보리 몸 · 링크만 보라", paper("에드먼드 그레이", body, small="위키 · 인물", right=("pin", "more")))
        rows = "".join(f'<div class="vb-p-prow{" vb-p-dn" if dn else ""}"><span class="ico">{vi(ico, 17)}</span><span class="tx">{t}{star}<i>{s}</i></span></div>'
                       for t, s, ico, star, dn in (
                           ("에드먼드 그레이", "연회장 집사. 서른 해째 은 식기를 맡았다.", "person", f'<span class="st">{vi("starf", 11)}</span>', False),
                           ("리안", "왕궁에 불려 온 탐정.", "person", "", True),
                           ("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person", "", False)))
        b = g("긴 목록 창 — 괘선 줄 · 둘째 줄 눌림", paper("인물 <span style=\"font:400 10px var(--fs);color:#b4b4b4\">9</span>", rows, small="은빛 궁전의 밤 · 위키", right=("search",)))
        return a + b
    return card(both(f), "종이 면 — 이 변형의 바탕 규칙",
                "글을 읽고 쓰는 면만 아이보리 종이(뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문 4곳: 짙은 머리 띠 + 밝은 몸). 머리 띠는 남청 #283152에 밝은 명조, 몸은 #F4F1EA에 먹 글. "
                "종이 안에는 붓질 띠 · 금 테 · 판 테를 넣지 않는다(본문에 장식 없음). 몸 안 색은 앱 밝은 토큰으로 바뀐다(금 #76685A · 링크 #4B3AA6 · 위험 #B3261E). 밝게에서는 바탕이 이미 아이보리라 종이 몸을 흰 면 #fcfcfc(앱 surface) + 1dp 선으로 가르고, 머리 띠는 같은 남청.",
                [("머리 띠", "#283152 · 높이 48dp(손잡이 있으면 56dp) · 명조 19sp #eeeeee · 상위 이름 11sp #b4b4b4(대비 6.1:1)", "— (앱은 topBar 면 하나)"),
                 ("몸", "#F4F1EA(어둡게) / #fcfcfc(밝게) · 좌우 16dp · 위 12dp", "card 면 (Components.kt:249–266)"),
                 ("본문", "명조 16sp / 줄 28sp · #202020(14.4:1)", "bodyLarge 16/25sp 산세리프 (Theme.kt:161) — 글꼴은 앱 그대로 두고 견본만 명조"),
                 ("괘선 줄", "56dp 이상 · 아래 1dp rgba(32,32,32,.16) · 보조 글 #646464(5.3:1)", "DocRow (Category.kt:229–)"),
                 ("바깥 테", "1dp rgba(238,238,238,.28) / rgba(32,32,32,.34)", "1dp hairline"),
                 ("모서리", "0dp(종이는 직각)", "medium 16dp (Theme.kt:98)")])


def c_fields():
    def f(m):
        a = (g("비어 있음", fld("이름")) + g("포커스 · 빈 칸", fld("이름", ph="인물 이름", state="on"))
             + g("채움", fld("한 줄 설명 (선택)", "연회장 집사", state="fill"))
             + g("오류 — 헥스", fld("헥스", "#12G4", state="bad") + f'<div class="vb-p-help bad">{vi("err", 12)}0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</div>')
             + g("끔 — 읽기 전용(웹에서 고치는 동안)", fld("이름", "에드먼드 그레이", state="off"))
             + g("글자 수 — 앱에 없음(참고만)", fld("한 줄 설명 (선택)", "연회장 집사. 서른 해째 은 식기를 맡았다", state="on") + '<div class="vb-p-help"><span>넣지 않길 권함</span><span class="ct">21 / 40</span></div>'))
        inner = f'<div class="vb-p-fl" style="display:flex;flex-direction:column;gap:9px">{a}</div>'
        if m == "ink":
            return '<div class="v4-pn" style="padding:12px 12px 14px;border-color:var(--v4-ln)">' + st("먹 판 위(확인 창 · 이름 바꾸기 창)") + inner + "</div>"
        return paper("새 인물", inner, small="종이 위(시트 몸 — 어둡게 · 밝게 같음)")
    return card(both(f), "입력칸",
                "직각 칸 + 1dp 테 · 라벨은 테 위에 얹음(앱 OutlinedTextField). 포커스 = 금 테(대화 선택지 · 탭 지금 칸), 오류 = 붉은 테 + 끝 ! + 아래 안내 한 줄(앱 문구 그대로). "
                "시트의 칸은 종이 위라 오른쪽 판처럼 밝다. 글자 수 표시는 앱에 없다 — 견본에만 회색 꼬리표로.",
                [("높이 · 여백", "56dp(틀 44px) · 좌우 16dp · 칸 사이 16dp", "OutlinedTextField 56dp · 모서리 12dp (ColorPicker.kt:505–509)"),
                 ("라벨", "산세리프 12sp · 테 위 · 포커스면 금", "label (NewDocSheet.kt:279 · 290)"),
                 ("테", "1dp rgba(238,238,238,.28) / rgba(32,32,32,.34) · 포커스 1dp 금 #C2AE98(8.8:1) / #76685A(4.8:1)", "M3 1dp → 포커스 2dp primary"),
                 ("오류", "테 · 라벨 · 안내 #F2B8B5 / #B3261E(5.8:1) · ErrorOutline 20dp", "isError + 안내 Text (ColorPicker.kt:500 · 518–521)"),
                 ("끔", "38%", "enabled=false(읽기 전용)"),
                 ("모서리", "0dp", "12dp")])


def c_search():
    def f(m):
        return (g("비어 있음", f'<div class="vb-p-find">{vi("search", 17)}<span class="q ph0">이름 · 본문 검색</span></div>')
                + g("포커스", f'<div class="vb-p-find on">{vi("search", 17)}<span class="q"><span class="cur"></span><span class="ph0">이름 · 본문 검색</span></span></div>')
                + g("입력 중 — 바늘 ✕로 지우기", f'<div class="vb-p-find on">{vi("search", 17)}<span class="q">유리<span class="cur"></span></span><span class="x">{needle_x(15)}</span></div>')
                + g("결과 없음", '<div style="padding:4px 0 2px">' + vempty("search", "「유리」에 맞는 인물 문서가 없어요", "이름이나 한 줄 설명의 다른 단어로 검색해 보세요.") + "</div>"))
    return card(both(f), "찾기 칸",
                "앱은 둥근 알약 칸(999dp)이다. 이 변형은 직각 칸 + 1dp 테로 바꿔 단추(육각 알약)와 헷갈리지 않게 했다. 지우기는 바늘 ✕(게임의 모든 닫기). 결과 없음 문구는 앱 그대로.",
                [("높이", "56dp(틀 44px) · 좌 16dp · 아이콘 24dp", "TextField 56dp · 999dp 알약 (Components.kt:268–294)"),
                 ("면", "#161616 / #fcfcfc + 1dp 테 · 포커스 금 테", "surfaceContainer · 밑줄 없음"),
                 ("지우기", "바늘 ✕ 18dp · 48dp 칸 · 글이 있을 때만", "Close 「검색어 삭제」 (Components.kt:282)"),
                 ("결과 없음", "가는 선 아이콘 + 명조 한 줄 + 안내", "EmptyState (Category.kt:222–225)")],
                tag="모양 바꿈")


def c_menu():
    def f(m):
        rows = (vrow("제목 수정", icon="rename") + vrow("위로 옮기기", icon="up", cls="vb-p-off") + vrow("아래로 옮기기", icon="down", cls="vb-p-dn")
                + vrow("보관", icon="inv"))
        a = g("원고 장 메뉴 — 맨 위 장이라 「위로 옮기기」 끔 · 셋째 줄 눌림", f'<div class="v4-pn vb-p-menu">{rows}</div>')
        ok = f'<span style="color:var(--vb-ac);display:grid">{vi("check", 15)}</span>'
        sp = lambda n, on: (f'<div class="v4-row"><span class="ico"><span class="vb-p-av{" on" if on else ""}" style="width:25px;height:25px;font-size:11px">{n[0]}</span></span>'
                            f'<span class="tx">{n}</span>{ok if on else ""}</div>')
        b = g("화자 고르기 — 지금 화자 ✓ · 보라(앱 그대로)", '<div class="v4-pn vb-p-menu"><span class="vb-p-ml">이 장의 화자 · 최근 쓴 순</span>' + sp("에드먼드 그레이", True) + sp("리안", False)
              + '<hr><span class="vb-p-ml">인물</span>' + sp("마거릿 인", False) + '<hr>' + vrow("이름 없음", icon="personoff") + "</div>")
        c = g("원고 블록 메뉴 — 삭제만 붉은 글", '<div class="v4-pn vb-p-menu">' + vrow("수정", icon="edit") + vrow("지침으로 변경", icon="swap") + vrow("아래에 삽입", icon="below") + "<hr>" + vrow("삭제", icon="del", cls="dg") + "</div>")
        return a + b + c
    return card(both(f), "메뉴",
                "짧은 고르기라 먹 판(읽는 면이 아님). 판 + 1px 회색 테 + 산세리프 행, 구분선 1dp, 삭제만 붉은 글. 세 판 모두 앱 메뉴 그대로 — 원고 장 메뉴(맨 위 장이면 「위로 옮기기」가 꺼짐), "
                "화자 고르기(지금 화자 ✓는 앱처럼 보라 — 보라가 남는 자리), 원고 블록 메뉴.",
                [("판", "#191919 / #fcfcfc · 1dp 테 · 모서리 0 · 안쪽 4dp · 그림자 아래 14dp", "CvDropdownMenu · shapes.large (Overlays.kt:203, Manuscript.kt:244)"),
                 ("줄", "48dp(틀 38px) · 아이콘 24dp · 산세리프 15sp — 목록 줄 하한 46px보다 낮지만 누르는 것 하한(38px)은 지킴, 앱 메뉴 높이 그대로", "DropdownMenuItem 48dp (Pickers.kt:72–77)"),
                 ("묶음 이름", "산세리프 12sp 보조 글 · 위 8dp", "MenuLabel (Pickers.kt:80)"),
                 ("눌림 · 끔", "글 색 10% · 38%", "enabled = canUp (Manuscript.kt:246)"),
                 ("지금 화자 ✓", "보라 #C4B8F4 / #4B3AA6", "Check tint accent (Pickers.kt:75)"),
                 ("위험", "#F2B8B5 / #B3261E 글 · 아이콘", "삭제 cs.error (Editor.kt:662–666)")])


def c_sheet():
    def f(m):
        bg = ('<div class="bg">' + "".join(vrow(t, s, icon=i) for t, s, i in (
            ("에드먼드 그레이", "연회장 집사", "person"), ("리안", "왕궁에 불려 온 탐정", "person"), ("마거릿 인", "식기장 열쇠를 맡은 하녀", "person"),
            ("왕비 엘리너", "연회를 연 왕비", "person"))) + "</div>")
        empty_ = m == "ink"
        fields = (fld("이름", ph="인물 이름", state="on") if empty_ else fld("이름", "엘리너의 시녀", state="fill"))
        fields += fld("한 줄 설명 (선택)") if empty_ else fld("한 줄 설명 (선택)", ph="예: 견습 항해사", state="on")
        mk = pill("만들기", "pr", cls="vb-p-off") if empty_ else pill("만들기", "pr")
        sh = paper("새 인물", fields + '<div class="v4-acts">' + pill("취소") + mk + "</div>", handle=True, cls="vb-p-sheet")
        lab = "이름 비어 있음 → 「만들기」 끔" if empty_ else "이름 채움 → 「만들기」 켬"
        return (f'{st(lab)}<div class="vb-p-scr"><span class="vb-p-rp rp" role="button">다시 보기</span>{bg}<div class="v4-dim"></div>{sh}</div>')
    return card(both(f, cls="mv"), "바텀 시트 — 남청 머리 띠 + 아이보리 몸",
                "시트 몸은 쓰는 면이라 종이. 끌기 손잡이 · 제목은 남청 띠에, 칸 · 단추는 종이 몸에. 종이 위라 주 단추 「만들기」는 먹 알약. "
                "움직임(이 변형의 성격): 시트가 아래에서 올라오고(300ms, EmphasizedDecelerate 0.05,0.7,0.1,1) 종이 몸이 위에서 아래로 펴진다(240ms, 90ms 늦게). 동작 줄이기면 150ms 나타남만. "
                "「다시 보기」로 다시 튼다. 닫기는 앱처럼 아래로 끌기 · 바깥 누르기 · 「취소」.",
                [("머리 띠", "#283152 · 56dp · 손잡이 32×4dp rgba(238,238,238,.42) · 명조 19sp", "titleLarge 20sp 「새 $kindName」 (NewDocSheet.kt:265)"),
                 ("몸", "#F4F1EA · 좌우 20dp · 아래 20dp · 사이 16dp", "20dp · spacedBy 16dp (NewDocSheet.kt:262–263)"),
                 ("단추", "취소(보조) | 만들기(주, 먹) 반반 · 48dp", "OutlinedButton | Button weight 1 (NewDocSheet.kt:325–326)"),
                 ("뒤", "먹 60% / 먹 32% 어둡게 — 뒤 배경 처리 설정 따름", "M3 스크림 · 블러 · 서리유리 (Overlays.kt:175–200)"),
                 ("모서리", "0dp(앱은 위 28dp 둥긂)", "BottomSheetDefaults.ExpandedShape")],
                tag="(새 효과) 종이 펴짐")


def c_dialog():
    def f(m):
        a = g("위험 — 영구 삭제", '<div class="v4-pn vb-p-dlg">' + band("「실버리움 연구 노트」를 삭제할까요?", sm=True)
              + '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.</p><div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + "</div></div>")
        b = g("되돌릴 수 있는 일 — 주 단추(먹 · 아이보리)", '<div class="v4-pn vb-p-dlg">' + band("기밀 해제를 할까요?", sm=True)
              + '<div class="v4-row" style="margin-top:10px">' + f'<span class="ico">{vi("book", 17)}</span><span class="tx">왕립 감찰원 기록</span></div>'
              + '<p class="d">서재 · 검색에 다시 나타나고 지문 · PIN 없이 열려요.</p><div class="v4-acts">' + pill("취소") + pill("기밀 해제", "pr") + "</div></div>")
        return a + b
    return card(both(f), "확인 창",
                "결정의 순간이라 종이가 아니라 먹 판(게임 확인 창도 짙은 판 + 흰 테). 제목 뒤 남청 붓질 띠(확인 창 · 도움말 창 5곳). 단추 자리는 앱 그대로 오른쪽 아래, 위험은 붉은 글. "
                "두 번째 창은 되돌릴 수 있는 일(기밀 해제 — LibraryLists.kt:366–372, inkButton) — 앱은 먹으로 채운 단추라 이 변형에서는 주 알약.",
                [("판", "#191919 / #fcfcfc · 1dp 테 · 좌우 16dp 위 18dp · 모서리 0", "AlertDialog 28dp 둥긂 (Overlays.kt:136)"),
                 ("제목", "명조 19sp + 붓질 띠 #3A4A8C→#283152 / #8FB2F2→#ECEEF7", "headlineSmall"),
                 ("본문", "산세리프 14sp · 보조 글", "bodyMedium"),
                 ("단추", "오른쪽 끝 · 사이 8dp · 위험 = 보조 + 붉은 글 / 되돌릴 수 있음 = 주", "confirm error 글 · inkButton 먹 채움 (Common.kt:73–98)")])


def c_toast():
    def f(m):
        a = g("글만", toast("파일로 내보냈어요", cls="static"))
        b = g("되돌리기 — 단추 눌림", '<div class="vb-p-live">' + toast("「동쪽 회랑의 편지」를 보관했어요", "되돌리기", cls="static").replace('class="v4-pill"', 'class="v4-pill vb-p-dn"', 1) + "</div>")
        c = g("두 줄 · 길게 — 「즐겨찾기」", toast("서재에 넣었어요 · 즐겨찾기하면 사무소에 떠요", "즐겨찾기", cls="static"))
        d = g("되돌렸어요 · 열기", toast("「식기장」을 되돌렸어요", "열기", cls="static"))
        return a + b + c + d
    return card(both(f), "토스트 + 되돌리기",
                "괘선 사이 알림(토스트 · 「Connecting」 · 관찰 근접 안내 · 사고 공간 4곳): 위 · 아래 가는 선 + 가운데 작은 마름모, 사이에 한 줄. 단추는 먹 알약 38px. 글 · 단추는 앱 스낵바 그대로.",
                [("높이 · 자리", "48dp 이상 · 좌우 12dp · 자리는 앱 Scaffold 그대로(아래)", "SnackbarHost (SettingsContent.kt:119)"),
                 ("괘선", "1dp rgba(238,238,238,.30) / rgba(32,32,32,.34) · 양 끝 옅어짐 · 가운데 마름모 6dp", "—"),
                 ("글", "산세리프 14.5sp #eeeeee / #202020", "M3 스낵바 inverseSurface"),
                 ("시간", "앱 그대로 — 기본값, 「즐겨찾기」 알림만 Long", "SnackbarDuration.Long (Overview.kt:180–184) · 기본 (Archive.kt:100)")])


def c_controls():
    def f(m):
        swg = '<div class="vb-p-line vb-p-live">' + "".join(g(l, hit(x, c)) for l, x, c in (
            ("꺼짐", sw(False), ""), ("켜짐", sw(True), ""), ("눌림", sw(True, "vb-p-dn"), "vb-p-dn"), ("포커스", sw(False), "vb-p-fbox"), ("끔", sw(True), "vb-p-off"))) + "</div>"
        cbg = '<div class="vb-p-line">' + "".join(g(l, hit(x, c)) for l, x, c in (
            ("안 고름", cb(False), ""), ("고름", cb(True), ""), ("눌림", cb(True), "vb-p-dn"), ("포커스", cb(False), "vb-p-fbox"), ("끔", cb(True), "vb-p-off"))) + "</div>"
        rdg = '<div class="vb-p-line">' + "".join(g(l, hit(x, c)) for l, x, c in (
            ("안 고름", rd(False), ""), ("고름", rd(True), ""), ("눌림", rd(True), "vb-p-dn"), ("포커스", rd(False), "vb-p-fbox"), ("끔", rd(True), "vb-p-off"))) + "</div>"
        radios = '<div class="vb-p-live" data-radio>' + "".join(
            f'<div class="vb-p-rrow{" on" if i == 1 else ""}">{hit(rd(i == 1))}<span class="tx"><b>{t}</b><i>{s}</i><i>{h}</i></span></div>'
            for i, (t, s, h) in enumerate((("어둡게만", "흐림 없이 뒤 화면을 어둡게 해요", "처음 값 · 가장 가벼워요"),
                                           ("배경 블러", "뒤 화면만 흐리게, 앞 면은 종이 그대로", "글자가 늘 또렷해요")))) + "</div>"
        pick = ('<div class="v4-row vb-p-live" data-cb style="padding-left:2px">' + hit(cb(True)) + '<span class="ico">' + vi("chap", 17)
                + '</span><span class="tx">1장 · 연회<i>장</i></span></div>')
        return g("스위치", swg) + g("체크", cbg) + g("라디오", rdg) + g("라디오 줄(뒤 배경 처리) — 고른 줄 금 테 · 눌러 보기", radios) + g("체크 줄(노드에 장 추가) — 눌러 보기", pick)
    return card(both(f, cls="vb-p-live"), "스위치 · 체크 · 라디오",
                "점은 ◆ 마름모(조사 목록 · 일정 · 확률 창 · 의뢰 4곳). 스위치 = 양 끝 뾰족한 홈 + ◆ 손잡이(알약과 같은 끝), 켜면 홈이 글 색으로 차고 ◆가 오른쪽으로 150ms. "
                "체크 = 직각 칸, 라디오 = 원 + 가운데 ◆. 앱은 고름을 보라(accent)로 칠하지만 이 변형은 글 색(아이보리 / 먹)으로, 고른 줄은 금 테 — 보라는 보내기 · 지금 화자 · 링크에만 남긴다.",
                [("스위치", "52×32dp(틀 40×24) · 손잡이 ◆ 10dp · 150ms Standard", "M3 Switch 52×32dp (EffectsContent.kt:295 · ProjectSettings.kt:286)"),
                 ("체크", "18dp 칸 · 선 2dp · 고름 = 글 색 채움 + 바탕색 ✓", "Checkbox accent 보라 (Events.kt:139 · mindmap Dialogs.kt:314)"),
                 ("라디오", "20dp 원 · 선 2dp · 고름 = 가운데 ◆ 8dp", "RadioButton (EffectsContent.kt:240)"),
                 ("라디오 줄", "고른 줄 1dp 금 테 · 모서리 0 · 56dp 이상", "accentContainer + 2dp accent 테 · 14dp 둥긂 (EffectsContent.kt:227–245)"),
                 ("누르는 영역", "48dp 원 · 눌림 글 색 12%", "M3")],
                tag="보라 → 글 색")


def c_progress():
    def f(m):
        sl = (f'<div class="vb-p-sl vb-p-live" data-sl><div class="hd"><span>확대</span><i>140%</i></div><div class="tr"><b style="width:40%"></b><i style="left:40%"></i></div></div>'
              f'<div class="vb-p-sl vb-p-dn"><div class="hd"><span>기울기 — 끄는 중</span><i>-4°</i></div><div class="tr"><b style="width:46%"></b><i style="left:46%"></i></div></div>'
              f'<div class="vb-p-sl vb-p-off"><div class="hd"><span>밝기 — 끔</span><i>+0</i></div><div class="tr"><b style="width:50%"></b><i style="left:50%"></i></div></div>')
        sp = ('<div class="vb-p-line" style="gap:16px;align-items:center">'
              + g("사진 자르는 중(창 가운데)", '<span data-spin style="display:inline-grid;place-items:center;width:46px;height:46px;color:var(--v4-t1);cursor:pointer">' + spinner(30) + "</span>")
              + g("저장 중", save_status("ing"))
              + g("읽기 전", '<span style="font-size:10px;color:var(--v4-t2)">아무것도 그리지 않음</span>') + "</div>")
        return g("슬라이더(사진 자르기) — 끌어 보기", sl) + g("진행 원 · 불러오는 중 — 원을 누르면 세 바퀴만", sp)
    return card(both(f, cls="vb-p-live"), "진행 표시 · 슬라이더",
                "앱의 불러오는 중은 세 가지뿐: 다 읽기 전에는 비었다고 그리지 않는다(Category.kt:184), 사진 자르는 동안 원(ImageCropDialog.kt:96), 노드 읽는 동안 원(NodesScreen.kt:470). 막대형 진행 · 뼈대 화면은 앱에 없어 그리지 않았다. "
                "원은 2dp 가는 호(늘 도는 장식이 아니라 기다리는 동안만), 동작 줄이기면 돌지 않고 멈춘 호. 슬라이더 손잡이는 ◆.",
                [("진행 원", "지름 36dp · 선 2.5dp · 바탕 원 22% · 900ms 한 바퀴 linear", "CircularProgressIndicator 40dp"),
                 ("저장 중", "16dp 원 + 「저장 중」", "SaveStatus Sync (Components.kt:314)"),
                 ("슬라이더", "홈 1dp · 찬 쪽 2dp 글 색 · 손잡이 ◆ 14dp(끌면 18dp) · 바탕색 4dp 띄움", "Slider · LabeledSlider 확대 · 기울기 · 밝기 · 대비 (CropScreen.kt:341–398)"),
                 ("동작 줄이기", "회전 없음 · 전환 1ms", "Cv.reducedMotion → 0 (Components.kt:78)")])


def c_empty():
    def f(m):
        a = g("먹 위 — 보관함", '<div style="padding:6px 0">' + vempty("arch", "보관한 문서가 없어요", "장이나 위키 문서를 보관하면 이곳에 모여요. 삭제하지 않고 치워 두는 곳이라 언제든 되돌릴 수 있어요.") + "</div>")
        b = g("종이 위 — 분류 문서 목록", paper("인물", '<div style="padding:10px 0 6px">' + vempty("person", "아직 인물 문서가 없어요", "오른쪽 아래 + 버튼으로 첫 문서를 만드세요. 이름 한 칸이면 돼요.") + "</div>", small="은빛 궁전의 밤 · 위키"))
        return a + b
    return card(both(f), "빈 화면",
                "가는 선 아이콘 하나 + 명조 한 줄 + 다음 안내(신문 「소식 없음」 — 게임의 유일한 실례, 참고). 글은 앱 EmptyState 그대로, 아이콘 하나만 더했다. 긴 목록 창 안이면 종이 위에.",
                [("여백", "좌우 32dp · 위아래 40dp · 사이 8dp", "EmptyState 32/40dp · 8dp (Components.kt:296–307)"),
                 ("제목", "명조 20sp 400", "titleLarge 명조 굵게"),
                 ("본문", "산세리프 14sp 보조 글", "bodyMedium"),
                 ("아이콘", "38dp · 선 1.4dp · 보조 글 색", "— (앱에 없음, 더함)")],
                tag="아이콘 더함")


def c_numbers():
    def f(m):
        a = ('<div class="vb-p-nums"><span><span class="k">진행 중</span>' + num(3) + '</span><span><span class="k">보관</span>' + num(1) + "</span></div>")
        b = paper("은빛 궁전의 밤", '<div class="vb-p-nums"><span><span class="k">원고</span>' + num(3).replace("v4-num", "v4-num sm")
                  + '<span class="u">장</span></span><span><span class="k">위키</span>' + num(12).replace("v4-num", "v4-num sm") + "</span></div>",
                  small="종이 위 — 금 #76685A")
        c = g("목록 끝 · 칩 안 숫자 — 금 아님(회색)", '<div class="vb-p-line">' + chip("인물", 9, "person") + '<span style="font-size:10px;color:var(--v4-t2)">서재 · 진행 중 3 · 즐겨찾기 1</span></div>')
        return g("서재 머리 — 「진행 중 3 · 보관 1」", a) + g("이어 쓰기 카드 메타 — 「원고 3장 · 위키 12」", b) + c
    return card(both(f), "개수 숫자",
                "큰 가는 세리프 숫자(메뉴 평판 · 조사 3/3 · 일정 · 부동산 · 캐릭터 1/20 · 기억 금고 7/57 · 단계 카드 7곳). 화면 머리의 큰 개수에만 금, 목록 끝 · 칩 안 숫자는 회색 — 금이 한 화면에 셋을 넘지 않게. "
                "분수(3/12)는 앱에 쓸 자리가 없어 그리지 않았다.",
                [("큰 숫자", "제목체(실버니아 → 송명) 200 · 43sp · 금 #C2AE98(8.8:1) / #76685A(4.8:1)", "「진행 중 N · 보관 M」 보통 글 (LibraryShelf.kt:104)"),
                 ("작은 숫자", "종이 위 30sp · 단위(장)는 산세리프 14sp 회색", "원고 N장 · 위키 M 메타 줄"),
                 ("목록 끝", "산세리프 12sp 회색", "끝 글 (ProjectPanel.kt:172)")])


def c_avatar():
    def f(m):
        a = '<div class="vb-p-line">' + "".join(g(l, f'<span class="vb-p-av lg{c}">{n}</span>') for l, n, c in (
            ("기본", "에", ""), ("지금 화자", "리", " on"), ("이름 없음", "?", ""))) + "</div>"
        b = g("화자 줄", '<div class="vb-p-line" style="gap:6px">' + "".join(f'<span class="vb-p-av{" on" if i == 1 else ""}">{n}</span>' for i, n in enumerate("에리마엘")) + "</div>")
        return a + b
    return card(both(f), "화자 아바타",
                "이름 첫 글자 원(앱 그대로). 지금 화자만 보라 2dp 고리 — 보라가 남는 몇 안 되는 자리(보내기 · 지금 화자 · 링크). 사진 · 아이콘 초상은 앱 그대로.",
                [("크기", "36dp(틀 28px) · 큰 것 46dp", "Avatar 36dp (Components.kt:180–200)"),
                 ("면 · 테", "#222222 / #f0f0f0 · 1dp 테", "surfaceContainer · 1dp hairline"),
                 ("지금 화자", "2dp #C4B8F4 / #4B3AA6", "2dp primary"),
                 ("글", "명조 지름 × 0.42", "명조 size × 0.42 (Components.kt:194)")],
                solo=False)


# ───────────────────────── 2. 아이콘 ─────────────────────────
def icon_board(mode):
    cells = "".join(
        f'<div class="vb-p-ic"><span class="z">{vi(k, 19)}<span class="r">{vi(k, 28, 1.3)}</span></span><b>{ko}</b><code>{app}</code></div>'
        for k, ko, app, _ in ICONS)
    grid = f'<div class="vb-p-icg">{cells}</div>'
    if mode == "ink":
        return f'<div class="vb-p-icb ink v4-v ink"><span class="vb-p-md">먹 위 · 왼쪽 실제 크기(24dp = 19px) · 오른쪽 크게</span>{grid}</div>'
    return ('<div class="vb-p-icb v4-v ink" style="padding:0">' + paper(
        "아이콘 — 종이 위", '<span class="vb-p-md" style="color:#646464">종이 위 · #202020 · 같은 선</span>' + grid,
        small="머리 띠 위 아이콘은 #eeeeee", right=("search", "more")) + "</div>")


def keylines():
    out = []
    for k, note in (("book", "살아 있는 면 3–21"), ("staro", "채움 없음 · 끝 둥글게"), ("more", "점 = ◆ 마름모"), ("close", "닫기 = 바늘 ✕"), ("tune", "손잡이도 ◆"), ("place", "핀 가운데 ◆")):
        out.append(f'<figure><span class="kb">{vi(k, 96, 1.5)}</span>{note}</figure>')
    return '<div class="vb-p-kl">' + "".join(out) + "</div>"


# ───────────────────────── 3. 토큰 ─────────────────────────
TYPE = [  # 역할, 글꼴, sp, 줄, 굵기, 자리, 앱
    ("큰 숫자", "제목체(실버니아 → 송명)", 43, "43", 200, "화면 머리 개수", "—"),
    ("화면 제목(2단 아래)", "Noto Serif KR", 20, "26", 400, "위 막대", "titleLarge 명조 20sp 굵게"),
    ("붓질 띠 제목", "Noto Serif KR", 21, "32", 400, "확인 창 · 구역 머리", "headlineSmall 22sp 굵게"),
    ("종이 머리 띠", "Noto Serif KR", 19, "24", 400, "시트 · 위키 · 긴 목록", "titleLarge 20sp(시트 제목)"),
    ("종이 본문", "Noto Serif KR(견본)", 16, "28", 400, "위키 본문 · 원고", "bodyLarge 16/25 산세리프"),
    ("줄 제목", "Noto Sans KR", 15, "21", 400, "목록 줄 · 메뉴", "titleMedium 16sp 600"),
    ("본문 · 안내", "Noto Sans KR", 14, "22", 400, "확인 창 · 빈 화면", "bodyMedium 14/21"),
    ("단추", "Noto Serif KR", 15, "15", 400, "알약", "labelLarge 14sp"),
    ("칩 · 고르기", "Noto Sans KR", 14, "14", 400, "칩 · 고르기 막대", "labelLarge 14sp"),
    ("보조 · 상위 이름", "Noto Serif / Sans KR", 12, "17", 400, "2단 위 · 줄 보조", "bodySmall 12sp"),
    ("저장 상태 · 꼬리표", "Noto Sans KR", 12, "12", 500, "위 막대 끝", "labelSmall 11sp 500"),
]
SPACE = [(4, "아이콘과 글 · 줄 사이"), (8, "알약 사이 · 빈 화면 사이"), (12, "줄 안쪽 왼쪽 · 칩 줄과 목록"), (16, "화면 좌우 · 칸 사이 · 시트 사이"),
         (20, "시트 몸 좌우 · 아래"), (24, "넓은 화면 좌우"), (32, "빈 화면 좌우 · 구역 사이")]
SHAPE = [("판 · 종이 · 확인 창 · 시트 · 메뉴", "0dp(직각)", "medium 16 · large 24 · 시트 위 28dp"),
         ("입력칸 · 찾기 칸", "0dp", "12dp · 999dp 알약"),
         ("알약 단추 · 떠 있는 단추", "양 끝 뾰족 — 높이의 0.29배(48dp → 14dp)", "알약 · FAB 16dp"),
         ("칩 · 스위치 홈", "양 끝 뾰족 10dp · 11dp", "칩 8dp · 스위치 알약"),
         ("아바타 · 라디오 · 아이콘 단추 눌림", "원", "원"),
         ("표지 · 사진", "0dp + 1dp 테", "small 8dp")]
LINE = [("머리카락 선", "1dp", "rgba(238,238,238,.14) / rgba(32,32,32,.16)", "Hairline 1dp (Components.kt:246)"),
        ("테(칸 · 알약 · 판)", "1dp", "rgba(238,238,238,.28) / rgba(32,32,32,.34)", "1dp hairline"),
        ("고른 것", "1dp", "금 #C2AE98 / #76685A", "2dp accent(보라)"),
        ("포커스", "2dp + 2dp 띄움", "글 색 #eeeeee / #202020", "M3 기본"),
        ("지금 항목 세로 띠", "3dp", "#8FB2F2 / #3A4A8C", "보라 막대"),
        ("아이콘", "1.5dp", "currentColor", "Material Outlined 2dp 상당")]
COLORS = [  # 이름, 어둡게, 밝게, 역할
    ("바탕", INK, LIGHT_BG, "넓은 면 — 어둡게 앱 background 먹 · 밝게는 4판 키트와 같은 아이보리(markContainer)"),
    ("판", PANEL, "#fcfcfc", "메뉴 · 확인 창 — 앱 surface"),
    ("종이 몸", PAPER, LT_PAPER, "읽고 쓰는 면 몸 — 어둡게 아이보리(markContainer) · 밝게는 바탕과 같아지므로 흰 면(surface)"),
    ("남청 머리 띠", NAVY, NAVY, "종이 머리 띠 — linkContainer(어두움). 밝게에서도 같은 짙은 띠"),
    ("글", "#eeeeee", "#202020", "onSurface (종이 위는 늘 #202020)"),
    ("보조 글", "#b4b4b4", "#646464", "onSurfaceVariant (종이 위는 늘 #646464)"),
    ("금", "#C2AE98", "#76685A", "고른 것 테 · 큰 숫자 · 즐겨찾기 별 — mark"),
    ("남청 띠 · 지금", "#283152", "#ECEEF7", "붓질 띠 · 지금 항목 판 — linkContainer"),
    ("지금 세로 띠", "#8FB2F2", "#3A4A8C", "link"),
    ("보라", "#C4B8F4", "#4B3AA6", "보내기 · 지금 화자 · 링크 — accent"),
    ("위험", "#F2B8B5", "#B3261E", "M3 기본 error(앱 테마에 없음)"),
]
CONTRAST = [  # 글, 바탕, 쓰임, 기준
    ("#202020", PAPER, "종이 본문", 4.5), ("#646464", PAPER, "종이 보조 글", 4.5), ("#7a7a7a", PAPER, "4판 키트 밝게 t3 — 종이에서 안 씀", 4.5),
    ("#76685A", PAPER, "종이 위 금(숫자 · 별 · 포커스 테)", 3.0), ("#C2AE98", PAPER, "어두운 금을 종이에 그대로 쓰면", 3.0),
    ("#B3261E", PAPER, "종이 위 위험 · 오류", 4.5), ("#4B3AA6", PAPER, "종이 위 링크", 4.5), ("#3A4A8C", PAPER, "종이 위 지금 세로 띠", 3.0),
    ("#8FB2F2", PAPER, "어두운 link를 종이에 그대로 쓰면", 3.0), ("#F2B8B5", PAPER, "어두운 error를 종이에 그대로 쓰면", 4.5),
    ("#eeeeee", NAVY, "머리 띠 제목", 4.5), ("#b4b4b4", NAVY, "머리 띠 상위 이름", 4.5),
    ("#eeeeee", INK, "먹 본문", 4.5), ("#b4b4b4", INK, "먹 보조 글", 4.5), ("#8c8c94", INK, "먹 상위 이름(t3)", 4.5),
    ("#C2AE98", INK, "먹 위 금 · 포커스 테", 3.0), ("#F2B8B5", INK, "먹 위 위험", 4.5),
    ("#202020", PAPER, "먹 위 아이보리 알약 글 · 밝게 바탕 본문", 4.5), ("#202020", LT_PAPER, "밝게 종이 몸 본문", 4.5), ("#76685A", LT_PAPER, "밝게 종이 몸 금", 3.0),
    (LT_PAPER, PAPER, "밝게: 종이 몸 대 바탕 — 면 차이만으로는 안 보여 1dp 선 + 남청 띠로 가름", None), ("#f9f9f9", PAPER, "참고: 앱 밝은 바탕 #f9f9f9 대 아이보리 종이", None),
    (NAVY, PAPER, "밝게: 남청 머리 띠 대 아이보리 바탕", 3.0),
]


def tokens_html():
    ty_rows = "".join(f"<tr><td>{r}</td><td>{f}</td><td>{s}sp</td><td>{round(s * .79, 1)}px</td><td>{lh}</td><td>{w}</td><td>{where}</td><td>{app}</td></tr>"
                      for r, f, s, lh, w, where, app in TYPE)
    ty = ('<table class="vb-p-t"><tr><th>역할</th><th>글꼴</th><th>크기</th><th>틀(×0.79)</th><th>줄 높이(sp)</th><th>굵기</th><th>자리</th><th>앱 지금(Theme.kt:152–172)</th></tr>'
          + ty_rows + "</table>")
    sample = ('<div class="vb-p-tyb">'
              '<div class="vb-p-ty v4-v ink" style="background:#111111;box-shadow:inset 0 0 0 1px rgba(238,238,238,.14)"><div class="in">'
              '<div style="font:400 9px var(--fsr);color:#8c8c94;letter-spacing:.06em">은빛 궁전의 밤 · 원고</div>'
              '<div style="font:400 15.8px/1.3 var(--fsr);color:#eeeeee">2장 · 연회 다음 날</div>'
              '<div style="margin-top:8px">' + band("「실버리움 연구 노트」를 삭제할까요?", sm=True) + '</div>'
              '<div style="font:400 11px/1.6 var(--fs);color:#b4b4b4;margin-top:6px">보관함에서 언제든 되돌릴 수 있어요. 줄 제목 15sp · 본문 14sp · 보조 12sp.</div>'
              '<div style="margin-top:8px">' + num(3) + '<span style="font-size:9.5px;color:#b4b4b4;margin-left:6px">진행 중</span></div></div></div>'
              '<div class="vb-p-ty v4-v ink" style="background:#111111;padding:10px">' + paper(
                  "에드먼드 그레이", '<p class="vb-p-body">서른 해째 <a>식기장</a>의 은 식기를 맡아 온 집사. 연회 다음 날 아침 가장 먼저 빈자리를 알아챘다. 종이 본문 16sp · 줄 28sp · #202020.</p>'
                  '<p class="vb-p-body" style="font:400 9.5px/1.5 var(--fs);color:#646464;margin-top:6px">보조 12sp · #646464 · 5.3:1</p>', small="위키 · 인물") + "</div></div>")
    sp = "".join(f'<div class="vb-p-sp"><code>{d}dp</code><i style="width:{d * 3}px"></i><span>{u}</span></div>' for d, u in SPACE)
    shp = '<table class="vb-p-t"><tr><th>부품</th><th>변형 B</th><th>앱 지금(CvShapes 8 · 16 · 24 — Theme.kt:98)</th></tr>' + "".join(
        f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in SHAPE) + "</table>"
    ln = '<table class="vb-p-t"><tr><th>선</th><th>굵기</th><th>색 어둡게 / 밝게</th><th>앱 지금</th></tr>' + "".join(
        f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in LINE) + "</table>"
    col = '<table class="vb-p-t"><tr><th>토큰</th><th>어둡게</th><th>밝게</th><th>역할 — 앱 토큰</th></tr>' + "".join(
        f'<tr><td>{n}</td><td><span class="vb-p-sw2" style="background:{d}"></span>{d}</td><td><span class="vb-p-sw2" style="background:{l}"></span>{l}</td><td>{r}</td></tr>'
        for n, d, l, r in COLORS) + "</table>"
    cr = '<table class="vb-p-t"><tr><th>글 / 선</th><th>바탕</th><th>쓰임</th><th>대비</th><th>기준</th><th>결과</th></tr>'
    for fg, bg, use, need in CONTRAST:
        v = contrast(fg, bg)
        if need is None:
            cr += (f'<tr><td><span class="vb-p-sw2" style="background:{fg}"></span>{fg}</td><td><span class="vb-p-sw2" style="background:{bg}"></span>{bg}</td>'
                   f'<td>{use}</td><td>{v:.2f}:1</td><td>—</td><td>참고(면 차이)</td></tr>')
            continue
        ok = v >= need
        cr += (f'<tr><td><span class="vb-p-sw2" style="background:{fg}"></span>{fg}</td><td><span class="vb-p-sw2" style="background:{bg}"></span>{bg}</td>'
               f'<td>{use}</td><td>{v:.2f}:1</td><td>{need}:1{" (선 · 큰 글)" if need == 3.0 else ""}</td><td class="{"ok" if ok else "ng"}">{"통과" if ok else "안 됨 — 쓰지 않음"}</td></tr>')
    cr += "</table>"
    # 눈부심 — 화면에서 아이보리가 차지하는 넓이 × 밝기
    lp, li, ll = _lum(PAPER), _lum(INK), _lum(LIGHT_BG)
    shots = [("서재 · 사무소", 0.0, []), ("확인 창 · 메뉴", 0.0, []),
             ("시트를 연 화면", 0.48, [(52, 48, PAPER), (46, 6, NAVY)]),
             ("분류 문서 목록(긴 목록 창)", 0.80, [(12, 80, PAPER), (8, 4, NAVY)]),
             ("위키 문서 · 원고 본문", 0.84, [(10, 84, PAPER), (6, 4, NAVY)])]
    figs = ""
    for name, area, blocks in shots:
        avg = area * lp + (1 - area) * li
        rel = avg / lp * 100
        bl = "".join(f'<i style="top:{t}%;height:{h}%;background:{c}"></i>' for t, h, c in blocks)
        figs += (f'<figure><div class="vb-p-mini">{bl}</div><b>{name}</b>아이보리 넓이 약 {int(area * 100)}%(어림) · 화면 평균 밝기 = 밝게 화면의 약 {rel:.0f}%</figure>')
    glare = (f'<div class="vb-p-glare">{figs}</div>'
             f'<p class="vb-p-ref">숫자 · 아이보리 #F4F1EA 상대 밝기 {lp:.3f}(= 밝게 바탕), 먹 #111111 {li:.4f}, 앱 밝은 바탕 #f9f9f9 {ll:.3f}. 종이와 먹의 대비 {contrast(PAPER, INK):.1f}:1. '
             f'넓이는 화면 틀에서 어림한 값이다. 어두운 테마인데 위키 · 원고 화면은 밝게 화면의 약 {0.84 * 100 + 0.16 * li / lp * 100:.0f}% 밝기가 된다 — 밤에 어두운 테마를 고른 사람에게는 눈부실 수 있다. '
             '새 색(더 어두운 종이)은 더하지 않았다 — 고를 길은 아래 「정해 주실 것」.</p>')
    return ty, sample, sp, shp, ln, col, cr, glare


# ───────────────────────── 눌러 보기 ─────────────────────────
JS = r"""<script>(()=>{
const root=document.getElementById('vb-components'); if(!root) return;
root.querySelectorAll('[data-chips]').forEach(r=>r.addEventListener('click',e=>{const c=e.target.closest('.vb-p-chip');if(!c)return;r.querySelectorAll('.vb-p-chip').forEach(x=>x.classList.toggle('on',x===c));}));
root.querySelectorAll('.vb-p-seg.vb-p-live').forEach(s=>s.addEventListener('click',e=>{const c=e.target.closest('span');if(!c)return;s.querySelectorAll('span').forEach(x=>x.classList.toggle('on',x===c));}));
root.querySelectorAll('.vb-p-pl .vb-p-sw').forEach(w=>{const host=w.closest('[data-sw]')||w.closest('.vb-p-hit');if(!host||w.closest('.vb-p-off'))return;
  host.style.cursor='pointer';host.addEventListener('click',()=>{const on=!w.classList.contains('on');w.classList.toggle('on',on);w.setAttribute('aria-checked',on);});});
root.querySelectorAll('[data-cb]').forEach(r=>r.addEventListener('click',()=>{const b=r.querySelector('.vb-p-cb');const on=!b.classList.contains('on');b.classList.toggle('on',on);b.setAttribute('aria-checked',on);}));
root.querySelectorAll('[data-radio]').forEach(g=>g.addEventListener('click',e=>{const r=e.target.closest('.vb-p-rrow');if(!r)return;
  g.querySelectorAll('.vb-p-rrow').forEach(x=>{const on=x===r;x.classList.toggle('on',on);const d=x.querySelector('.vb-p-rd');d.classList.toggle('on',on);d.setAttribute('aria-checked',on);});}));
root.querySelectorAll('[data-sl] .tr').forEach(t=>{const fill=t.querySelector('b'),th=t.querySelector('i'),val=t.parentNode.querySelector('.hd i');let drag=false;
  const set=e=>{const r=t.getBoundingClientRect();let p=Math.min(1,Math.max(0,(e.clientX-r.left)/r.width));const pc=(p*100).toFixed(1)+'%';fill.style.width=pc;th.style.left=pc;val.textContent=Math.round(100+p*200)+'%';};
  t.addEventListener('pointerdown',e=>{drag=true;t.setPointerCapture(e.pointerId);t.parentNode.classList.add('vb-p-dn');set(e);});
  t.addEventListener('pointermove',e=>{if(drag)set(e);});
  ['pointerup','pointercancel'].forEach(k=>t.addEventListener(k,()=>{drag=false;t.parentNode.classList.remove('vb-p-dn');}));});
root.querySelectorAll('[data-spin]').forEach(b=>b.addEventListener('click',()=>{const s=b.querySelector('.vb-p-spin');s.classList.remove('go');void s.offsetWidth;s.classList.add('go');}));
})();</script>"""


def components_items():
    return [c_topbar(), c_pills(), c_iconbtn(), c_fab(), c_chips(), c_rows(), c_paper(), c_fields(), c_search(),
            c_menu(), c_sheet(), c_dialog(), c_toast(), c_controls(), c_progress(), c_empty(), c_numbers(), c_avatar()]


_TY, _SAMPLE, _SP, _SHP, _LN, _COL, _CR, _GLARE = tokens_html()

SECTIONS = [
    {"id": "vb-components", "nav": "B 부품", "title": "컴포넌트 — 앱이 쓰는 부품 전부, 먹과 아이보리 겉으로",
     "lede": "앱 코드(core/designsystem · core/ui · 각 기능 모듈)에서 실제로 쓰는 부품만 그렸다. 위 막대 · 알약 단추 · 아이콘 단추 · 떠 있는 단추 · 칩 · 고르기 막대 · 목록 줄 · 종이 면 · 입력칸 · 찾기 칸 · 메뉴 · 바텀 시트 · 확인 창 · 토스트 · 스위치 · 체크 · 라디오 · 진행 원 · 슬라이더 · 빈 화면 · 개수 · 아바타. "
             "부품마다 왼쪽 = 어둡게(먹), 오른쪽 = 밝게, 아래 표 = 변형 B 값(dp · sp · 색)과 앱 지금 값(파일:줄). 크기는 휴대폰 틀과 같은 축척(×0.79). "
             "이 변형의 규칙은 하나 — <b>읽고 쓰는 면만 아이보리 종이(남청 머리 띠 + 밝은 몸), 나머지는 먹</b>. 그래서 시트 몸 · 위키 본문 · 긴 목록 창은 어두운 테마에서도 밝다. 칩 · 고르기 막대 · 스위치 · 라디오 · 슬라이더 · 진행 원은 눌러 보기가 된다.",
     "items": components_items(),
     "notes": '<p class="note vb-p-ref"><b>앱에 없어 그리지 않은 것</b> · 탭 줄(TabRow — 탭 자리는 고르기 막대) · 막대형 진행 · 뼈대(스켈레톤) 화면 · 단추의 불러오는 중 · 배지 숫자. '
              '<b>앱에 없지만 견본에 꼬리표로만</b> · 입력칸 글자 수 · 시트 머리 띠의 ✕ · 빈 화면 아이콘.</p>' + JS},
    {"id": "vb-icons", "nav": "B 아이콘", "title": "아이콘 — 앱이 쓰는 아이콘을 24dp 격자 · 1.5dp 펜 선으로",
     "lede": f"앱 코드에서 쓰는 Material 아이콘 102가지 중 {len(ICONS)}개를 다시 그렸다 — 자주 쓰는 것(Edit 12곳 · Star 11 · Check 11 · AutoStories 11 · Add 10 …)과 패널 · 분류 · 블록 · 메뉴 자리 아이콘. 같은 그림을 쓰는 이름은 한 칸에 묶었다(ChevronRight · KeyboardArrowRight 등). 빠진 것은 한 번씩만 쓰는 초상 · 편집 도구 아이콘(Castle · Anchor · Crop · Colorize …). "
             "규칙 — 24dp 격자, 살아 있는 면 3–21dp, 선 1.5dp, 끝 · 꺾임 둥글게, 채움 없음(즐겨찾기 켬만 채움). 이 변형의 표식은 하나뿐: <b>점은 작은 ◆ 마름모</b>(⋮ · 끌기 손잡이 · 안내 i · 핀 가운데). 닫기는 4판 공통 바늘 ✕. "
             "아래 이름은 앱 쓰임 · 앱 아이콘 이름.",
     "items": [keylines(), icon_board("ink"), icon_board("paper")],
     "notes": '<p class="note vb-p-ref">실제 크기(왼쪽 19px)에서 읽히는지 먼저 봤다. 아이콘 단추 · 목록 줄 · 칩 안 아이콘은 이 세트를 쓴다. 분류 아이콘(인물 · 국가 · 세력 · 장소 · 용어 · 사건)은 CvIcons.category(Components.kt:98–110) 자리. '
              '초상용 장식 아이콘(Castle · Anchor · Forest · Pets · Diamond)은 앱 그대로 둔다.</p>'},
    {"id": "vb-tokens", "nav": "B 토큰", "title": "글꼴 · 간격 · 모서리 · 선 · 색 — 그리고 종이 위 대비 · 눈부심",
     "lede": "Compose로 옮길 값. 글꼴은 앱처럼 명조(Noto Serif KR) · 산세리프(Noto Sans KR) 두 갈래에, 큰 숫자만 제목체. 모서리는 판 · 종이 · 칸 모두 직각, 누르는 것만 양 끝 뾰족. 색은 앱 토큰만(새 색 없음). "
             "대비는 이 페이지를 만들 때 계산한 값이다.",
     "items": [],
     "notes": "<h3>글꼴</h3>" + _TY + _SAMPLE
              + "<h3>간격(4dp 단위)</h3>" + _SP
              + "<h3>모서리</h3>" + _SHP
              + "<h3>선</h3>" + _LN
              + "<h3>색 토큰</h3>" + _COL
              + "<h3>대비 — 아이보리 종이 · 남청 머리 띠 · 먹</h3>" + _CR
              + '<p class="note vb-p-ref">어두운 테마 토큰 중 금 #C2AE98 · link #8FB2F2 · error #F2B8B5 · 키트 t3 #7a7a7a는 종이 위에서 기준에 못 미친다 — 종이 몸 안에서는 밝은 테마 값(#76685A · #3A4A8C · #B3261E · #646464)으로 바꿔 쓴다(위 부품 전부 그렇게 그렸다).</p>'
              + "<h3>눈부심 — 어두운 테마에서 종이가 차지하는 넓이</h3>" + _GLARE},
]
