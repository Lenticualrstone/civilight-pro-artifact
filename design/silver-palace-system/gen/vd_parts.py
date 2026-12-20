"""4판 변형 D 「밝은 종이 우세」 — 부품 · 아이콘 · 토큰 (gen/variant.py d --only vd_parts).

밝게가 주 화면이다. 모든 판은 밝게(아이보리 바탕 #F4F1EA · 종이 #FCFCFC)를 왼쪽에 먼저, 어둡게(반전판 — 먹 #111111 · 판 #1a1a1a)를 오른쪽에 둔다.
게임에서 네 곳 이상 되풀이되는 「아이보리 종이 + 짙은 머리 띠」(뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문 —
research/sp-v4-whole-ui-grammar.md 2절)를 밝은 테마의 기본으로: 위 막대 = 전체 폭 남청 띠, 확인 창 제목 = 남청 띠, 나머지는 종이.

구역 세 개
1. vd-components — 앱이 쓰는 부품 전부. 상태(기본 · 눌림(vd.press) · 고름 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중) ×
   밝게 · 어둡게, 사양 표(dp · sp · 300 틀 px · 색 토큰 · 앱 파일:줄).
2. vd-icons      — 앱 코드의 Icons.* 전부(grep으로 모음)를 이 변형의 선 규칙 「활자 두 굵기」로: 종이 위 · 남청 띠 위 · 먹 위.
3. vd-tokens     — 2차 브리프 D 값 그대로 + 이 모듈이 새로 정한 값 + 대비(생성할 때 계산).

앱 코드(읽기만)에서 확인한 것
- core/designsystem Components.kt: CvMotion 78–88 · CvIcons 91–113 · CvTopBar 121–145(64dp 133, 제목 titleLarge 139, 아래 줄 bodySmall 140,
  띠 면이 상태 막대 밑까지 — windowInsetsPadding 132) · Back/MenuButton 148–156 · CvFab 160–177(흰 면 + 머리카락 테 16dp) ·
  Avatar 181–199(고름 2dp primary = 먹) · ListRow 203–235(56dp · 16/10dp · 사이 14dp) · CvCard 250–266 · SearchField 269–294(999dp 알약,
  지우기 「검색어 삭제」 282) · EmptyState 297–308(제목 + 글 + 선택 동작 — 그림 없음) · SaveStatus 312–323(Sync · CloudDone · ErrorOutline 16dp)
- core/designsystem Segmented.kt 40–86(칸 42dp + 홈 3dp, 끔 0.38 — 52) · Theme.kt 152–172(글꼴) · 98(모양 8/16/24)
- core/ui Overlays.kt 136(확인 창) · 175–200(시트 · 스크림) · 203(메뉴) / NewDocSheet.kt 112–119(입력칸 포커스 = accent 보라) · 234(canCreate) ·
  262–263(20dp · 사이 16dp) · 265(제목) · 276–296(이름 · 한 줄 설명) · 325–326(취소 | 만들기 48dp) / ColorPicker.kt 494–525(헥스 오류 문구) ·
  ImageCropDialog.kt 96(진행 원) · CropScreen.kt 341–398(슬라이더)
- feature/home Common.kt 57–66(스낵바 동작 글 = accent) · 73–98(ConfirmDialog, 위험 = error 글, 되돌릴 수 있으면 inkButton) ·
  LibraryShelf.kt 104(「진행 중 N · 보관 M」) · 416–427(InkFab 먹 채움 확장) · LibraryLists.kt 366–372(기밀 해제 확인) ·
  Archive.kt 124–129(보관 빈 화면) · 161–167(영구 삭제 확인) · HomeArrange.kt 141–143(「사무소에서 뺐어요」 + 되돌리기)
- feature/wiki WikiListScreen.kt 121(찾기 「이름 · 본문 검색」) · 126–138(분류 칩 「전체 N」 · 「인물 N」)
- feature/scenario Pickers.kt 72–106(화자 고르기 · 지금 화자 ✓ = accent · MenuLabel) · Manuscript.kt 244–249(장 메뉴, 위로 옮기기 enabled=canUp)
- feature/settings EffectsContent.kt 227–297(라디오 줄 · 스위치 줄) / home ProjectSettings.kt 286(스위치)
- app ProjectPanel.kt 281–310(지금 항목 = 왼쪽 3dp 막대)

게임 근거: research/sp-v4-whole-ui-grammar.md 2절(아이보리 종이 + 짙은 머리 띠 4곳 · 2단 머리 5곳 · 육각 알약 5곳 · 금 테 5곳 이상 ·
지금 항목 남청 4곳 · 괘선 알림 4곳 · 큰 가는 숫자 7곳 · 바늘 ✕ 3곳 이상). 게임 캡처는 넣지 않는다(© Elementa Games).
"""
from base import IC
from v4_kit import pill as _kit_pill, num, art  # noqa: F401

USES_DM = False
K = 0.79   # 380dp → 300px

# ── 2차 브리프 D 값 ──
LBG, PAPER, LLINE = "#F4F1EA", "#FCFCFC", "rgba(0,0,0,.12)"
T1, T2, T3 = "#202020", "#646464", "#6b6b6b"
NAVY, NAVY_D, BAR_T, BAR_T2 = "#283152", "#1E2640", "#EEEEEE", "#B9C3E0"
DBG, DPN, DLINE = "#111111", "#1a1a1a", "rgba(255,255,255,.12)"
GOLD_L, GOLD_D = "#76685A", "#C2AE98"
CUR_L = "#3A4A8C"
VIO_L, VIO_D = "#4B3AA6", "#C4B8F4"
ERR_L, ERR_D = "#B3261E", "#F2B8B5"
# ── 이 모듈이 새로 정한 값(보고에 적음) ──
CUR_D = "#8FB2F2"        # 어둡게 지금 항목 막대: #3A4A8C는 먹 위 2.2:1이라 앱 link(어두움)로
CTL_L, CTL_D = "#7a7a7a", "#8c8c8c"   # 입력칸 · 체크 · 라디오 · 스위치 테(비글자 3:1 이상)
DT2, DT3 = "#b4b4b4", "#8c8c94"       # 어둡게 보조 · 3단(키트 값)


def px(dp):
    v = dp * K
    return f"{v:.0f}" if abs(v - round(v)) < .05 else f"{v:.1f}"


# ───────────────────────── 대비(WCAG 2.x) ─────────────────────────
def _rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _lum(h):
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    r, g, b = (x / 255 for x in _rgb(h))
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def blend(rgba, bg):
    """'rgba(r,g,b,a)' 를 바탕 위에 섞은 #색."""
    r, g, b, a = [float(x) for x in rgba[rgba.index("(") + 1:-1].split(",")]
    br = _rgb(bg)
    return "#" + "".join(f"{round(c * a + d * (1 - a)):02x}" for c, d in zip((r, g, b), br))


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# ═════════════════════════ 아이콘 — 「활자 두 굵기」 ═════════════════════════
# 24dp 격자 · 살아 있는 면 3–21 · 바깥 윤곽 1.75dp + 안쪽 세부 1.2dp(신문 활자 · 판화처럼 두 굵기) · 끝 · 꺾임 둥글게 · 점은 작은 원.
# 밝은 종이 위에서 가는 선이 눈부심에 묻히지 않게 윤곽을 1.75dp로 굵히고, 세부만 가늘게. 켬 상태(즐겨찾기 · 고른 테마)만 채움.
# 닫기는 4판 공통 바늘 ✕(채운 모양 — 게임의 모든 닫기, 3곳 이상).
SW_O, SW_I = 1.75, 1.2


def _o(x, y, r=1.25):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>'


STAR = "M12 3.6l2.5 5.2 5.7.8-4.1 4 1 5.7L12 16.6l-5.1 2.7 1-5.7-4.1-4 5.7-.8z"
BIN = "M5 7h14M9.5 7V4.5h5V7M6.8 7l1 13h8.4l1-13"
PAGE = "M6.5 3.5h7.5l4 4v13h-11.5zM14 3.5v4h4"
PERSON = '<circle cx="12" cy="8.5" r="3.6"/><path d="M5 20c1-3.7 3.8-5.6 7-5.6s6 1.9 7 5.6"/>'
LINK = "M9.6 7.8l1.7-1.7a3.9 3.9 0 0 1 5.6 5.6l-1.7 1.7M14.4 16.2l-1.7 1.7a3.9 3.9 0 0 1-5.6-5.6l1.7-1.7"
LOCKB = '<rect x="5" y="10.5" width="14" height="10" rx="1.5"/>'
BOX = '<rect x="3.5" y="4.5" width="17" height="4" rx="1"/><path d="M5 8.5v11h14v-11"/>'
CLOUD = '<path d="M7.5 18.5a4.5 4.5 0 0 1-.6-9 5.5 5.5 0 0 1 10.6 1.4 3.8 3.8 0 0 1-.5 7.6z"/>'
NEEDLE = ('<path d="M3.4 3.4L13 11 20.6 20.6 11 13z" fill="currentColor" stroke="none"/>'
          '<path d="M20.6 3.4L13 13 3.4 20.6 11 11z" fill="currentColor" stroke="none"/>'
          '<path d="M12 7.6l.9 3.5 3.5.9-3.5.9-.9 3.5-.9-3.5-3.5-.9 3.5-.9z" fill="currentColor" stroke="none"/>')

# (키, 한국어 이름, 앱 Icons 이름, 바깥 윤곽 1.75, 안쪽 세부 1.2)
ICONS = [
    ("menu", "사이드 패널", "Menu", '<path d="M4 6.5h16M4 12h16M4 17.5h16"/>', ""),
    ("back", "뒤로", "ArrowBack", '<path d="M19.5 12H5M11 6l-6 6 6 6"/>', ""),
    ("add", "새로 만들기", "Add", '<path d="M12 4.5v15M4.5 12h15"/>', ""),
    ("close", "닫기(바늘 ✕)", "Close", NEEDLE, ""),
    ("search", "찾기", "Search", '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>', '<path d="M7.6 9.6a3.1 3.1 0 0 1 2.2-2.1"/>'),
    ("more", "더 보기", "MoreVert", _o(12, 5.5, 1.5) + _o(12, 12, 1.5) + _o(12, 18.5, 1.5), ""),
    ("edit", "고치기", "Edit", '<path d="M4.5 19.5l.9-4.1L15.8 5a1.4 1.4 0 0 1 2 0l1.2 1.2a1.4 1.4 0 0 1 0 2L8.6 18.6z"/>', '<path d="M14 6.8l3.2 3.2"/>'),
    ("staro", "즐겨찾기", "StarOutline", f'<path d="{STAR}"/>', ""),
    ("starf", "즐겨찾기 켬", "Star", f'<path d="{STAR}" fill="currentColor"/>', ""),
    ("check", "확인 · 고름", "Check", '<path d="M5 12.5l4.5 4.5L19 7.5"/>', ""),
    ("checkc", "고른 테마", "CheckCircle (채움)", '<circle cx="12" cy="12" r="8.6" fill="currentColor" stroke="none"/>',
     '<path d="M8 12.3l2.8 2.8L16.2 9.6" stroke="var(--vd-ko,#FCFCFC)" stroke-width="1.75"/>'),
    ("book", "서재 · 책", "AutoStories", '<path d="M12 6.8C9.6 5.2 6.6 4.9 3.5 5.8v13c3.1-.9 6.1-.6 8.5 1 2.4-1.6 5.4-1.9 8.5-1v-13c-3.1-.9-6.1-.6-8.5 1z"/>', '<path d="M12 6.8v13"/>'),
    ("libbooks", "조사 수첩", "LibraryBooks", '<rect x="7" y="3.5" width="13.5" height="13.5" rx="1.5"/><path d="M3.5 7v13.5H17"/>', '<path d="M10.5 7.5h6.5M10.5 10.5h6.5M10.5 13.5h4"/>'),
    ("kar", "들어가기(작게)", "KeyboardArrowRight", '<path d="M10 7l5 5-5 5"/>', ""),
    ("chevr", "들어가기", "ChevronRight", '<path d="M9.5 5.5l6.5 6.5-6.5 6.5"/>', ""),
    ("chevl", "앞으로", "ChevronLeft", '<path d="M14.5 5.5L8 12l6.5 6.5"/>', ""),
    ("kau", "접기(작게)", "KeyboardArrowUp", '<path d="M7 14.5l5-5 5 5"/>', ""),
    ("kad", "펼치기(작게)", "KeyboardArrowDown", '<path d="M7 9.5l5 5 5-5"/>', ""),
    ("expm", "펼치기", "ExpandMore", '<path d="M5.5 9l6.5 6.5L18.5 9"/>', ""),
    ("expl", "접기", "ExpandLess", '<path d="M5.5 15l6.5-6.5 6.5 6.5"/>', ""),
    ("dropd", "고르기 펼침", "ArrowDropDown", '<path d="M7 10l5 5 5-5z" fill="currentColor" stroke="none"/>', ""),
    ("lock", "기밀 서고 · 잠금", "Lock", LOCKB + '<path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>', '<path d="M12 14.3v2.6"/>'),
    ("unlock", "잠금 풀기", "LockOpen", LOCKB + '<path d="M8 10.5V8a4 4 0 0 1 7.7-1.5"/>', '<path d="M12 14.3v2.6"/>'),
    ("finger", "지문", "Fingerprint", '<path d="M4.6 10a8.5 8.5 0 0 1 14.8 0M6.6 5.6a10 10 0 0 1 10.8 0"/>',
     '<path d="M7.5 18c-.8-1.6-1-3-1-4.5a5.5 5.5 0 0 1 11 0v1M10 19.8c-.6-1.4-.9-2.8-.9-4.3v-2a2.9 2.9 0 0 1 5.8 0v1.5c0 1.6.3 3 .9 4.3M12 13.5v2c0 1.7.5 3.4 1.3 4.8"/>'),
    ("key", "열쇠", "Key", '<circle cx="8" cy="15.5" r="3.8"/><path d="M10.7 12.8L19.5 4"/>', '<path d="M16.5 7l2.5 2.5M14.2 9.3l2 2"/>'),
    ("link", "링크", "Link", f'<path d="{LINK}"/>', '<path d="M9.8 14.2l4.4-4.4"/>'),
    ("unlink", "링크 끊기", "LinkOff", f'<path d="{LINK}"/>', '<path d="M4.5 4.5l15 15"/>'),
    ("globe", "링크 블록", "Public", '<circle cx="12" cy="12" r="8.5"/>', '<path d="M3.5 12h17M12 3.5c-3.2 3.2-3.2 13.8 0 17M12 3.5c3.2 3.2 3.2 13.8 0 17"/>'),
    ("ext", "밖에서 열기", "OpenInNew", '<path d="M18 13.5V19a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5.5M14 4h6v6M20 4l-8.5 8.5"/>', ""),
    ("hub", "노트맵", "Hub", '<circle cx="12" cy="12" r="2.4"/>',
     '<circle cx="12" cy="4.8" r="1.8"/><circle cx="5.3" cy="17" r="1.8"/><circle cx="18.7" cy="17" r="1.8"/><path d="M12 6.6v3M10 13.3l-3.2 2.4M14 13.3l3.2 2.4"/>'),
    ("vlist", "목록으로 보기", "ViewList", '<rect x="4" y="5" width="3.2" height="3.2" rx=".6"/><rect x="4" y="10.4" width="3.2" height="3.2" rx=".6"/><rect x="4" y="15.8" width="3.2" height="3.2" rx=".6"/>',
     '<path d="M10.5 6.6H20M10.5 12H20M10.5 17.4H20"/>'),
    ("tree", "추리 보드", "AccountTree", '<rect x="3.5" y="4" width="6" height="5" rx="1"/><rect x="14.5" y="4" width="6" height="5" rx="1"/><rect x="14.5" y="15" width="6" height="5" rx="1"/>',
     '<path d="M9.5 6.5h5M12 6.5v11h2.5"/>'),
    ("fit", "화면에 맞추기", "FitScreen", '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/>',
     '<rect x="8" y="8.5" width="8" height="7" rx="1"/>'),
    ("delf", "영구 삭제", "DeleteForever", f'<path d="{BIN}"/>', '<path d="M10 11.2l4 5M14 11.2l-4 5"/>'),
    ("del", "삭제", "Delete", f'<path d="{BIN}"/>', '<path d="M10 11v6M14 11v6"/>'),
    ("delo", "삭제(빈 통)", "DeleteOutline", f'<path d="{BIN}"/>', ""),
    ("image", "사진", "Image", '<rect x="3.5" y="5" width="17" height="14" rx="1.5"/>', '<path d="M3.5 16.5l5-5 4 4 2.5-2.5 5.5 5.5"/>' + _o(15.5, 9.3, 1.3)),
    ("photos", "사진 고르기", "PhotoLibrary", '<rect x="7" y="3.5" width="13.5" height="13.5" rx="1.5"/><path d="M3.5 7v13.5H17"/>', '<path d="M7 14l3.5-3.5 3 3 2-2 3 3"/>'),
    ("crop", "다시 자르기", "Crop", '<path d="M6.5 3.5v13a1 1 0 0 0 1 1h13M3.5 6.5h13a1 1 0 0 1 1 1v13"/>', ""),
    ("rotl", "왼쪽 90도", "RotateLeft", '<path d="M5.6 13a6.5 6.5 0 1 0 2.1-5.3"/>', '<path d="M6.8 3.9v4.3h4.3"/>'),
    ("rotr", "오른쪽 90도", "RotateRight", '<path d="M18.4 13a6.5 6.5 0 1 1-2.1-5.3"/>', '<path d="M17.2 3.9v4.3h-4.3"/>'),
    ("colorize", "색 뽑기", "Colorize", '<path d="M14 8l2 2M15.5 9.5L7 18l-3 1.5L5.5 16.5 14 8"/><path d="M13 5l6 6M15.2 7.2l2.6-2.6a1.4 1.4 0 0 1 2 0l-.4-.4a1.4 1.4 0 0 1 0 2l-2.6 2.6"/>', ""),
    ("send", "보내기", "Send", '<path d="M3.5 4.5L20.5 12 3.5 19.5 6.2 12z"/>', '<path d="M6.2 12h6"/>'),
    ("attach", "첨부", "AttachFile", '<path d="M16.5 7v9.5a4.5 4.5 0 0 1-9 0V6a3 3 0 0 1 6 0v9.5a1.5 1.5 0 0 1-3 0V7.5"/>', ""),
    ("ms", "원고", "EditNote", '<path d="M12.8 20l.8-2.9 5.7-5.7a1.4 1.4 0 0 1 2 2l-5.7 5.7z"/>', '<path d="M4 7h11M4 11h11M4 15h6"/>'),
    ("chap", "장", "HistoryEdu", '<path d="M6.5 4.5h11a2 2 0 0 1 0 4H8.5M6.5 4.5a2 2 0 0 0 0 4h2v10a1.5 1.5 0 0 0 3 0V17h8"/>', '<path d="M12.5 12.5h5"/>'),
    ("doc", "문서", "Description", f'<path d="{PAGE}"/>', '<path d="M9.5 12.5h5M9.5 16h5"/>'),
    ("wiki", "위키", "Article", '<rect x="4.5" y="3.5" width="15" height="17" rx="1.5"/>', '<path d="M8 8h8M8 12h8M8 16h5"/>'),
    ("fopen", "파일 열기", "FileOpen", f'<path d="{PAGE}"/>', '<path d="M9 14.5h6M13 12l2.5 2.5L13 17"/>'),
    ("note", "메모", "StickyNote2", '<path d="M4.5 4.5h15v10l-5 5h-10zM14.5 19.5v-5h5"/>', '<path d="M8 9h8M8 12.5h4"/>'),
    ("notes", "글 블록", "Notes", '<path d="M4 6h16M4 10h16M4 14h16M4 18h10"/>', ""),
    ("title", "구역 제목 블록", "Title", '<path d="M5 6.5V4.5h14v2M12 4.5v15M9 19.5h6"/>', ""),
    ("textf", "작은 제목 블록", "TextFields", '<path d="M3.5 7V5h10v2M8.5 5v14M6.5 19h4"/>', '<path d="M14 11.2V9.5h7v1.7M17.5 9.5V19M16 19h3"/>'),
    ("quote", "인용", "FormatQuote", '<path d="M5.5 17l1.8-4.5H5V7h5v5.5L8.3 17zM14.5 17l1.8-4.5H14V7h5v5.5L17.3 17z"/>', ""),
    ("sup", "각주 달기", "Superscript", '<path d="M4 8.5l7.5 10.5M11.5 8.5L4 19"/>', '<path d="M15.5 5.2a1.9 1.9 0 0 1 3.7.6c0 1.6-3.7 2.3-3.7 4.2h3.9"/>'),
    ("rename", "제목 수정", "DriveFileRenameOutline", '<path d="M4 20l1-3.5L15.5 6l2.5 2.5L7.5 19z"/>', '<path d="M13.5 8l2.5 2.5M12 20h8"/>'),
    ("addbox", "블록 넣기", "AddBox", '<rect x="4" y="4" width="16" height="16" rx="1.5"/>', '<path d="M12 8v8M8 12h8"/>'),
    ("below", "아래에 삽입", "VerticalAlignBottom", '<path d="M5 20h14M12 4v11M8 11l4 4 4-4"/>', ""),
    ("up", "위로 옮기기", "ArrowUpward", '<path d="M12 20V5M6 11l6-6 6 6"/>', ""),
    ("down", "아래로 옮기기", "ArrowDownward", '<path d="M12 4v15M6 13l6 6 6-6"/>', ""),
    ("swap", "유형 변경", "SwapHoriz", '<path d="M4 8.5h15M15.5 5l3.5 3.5-3.5 3.5M20 15.5H5M8.5 12L5 15.5 8.5 19"/>', ""),
    ("drag", "끌어 옮기기", "DragIndicator", "".join(_o(x, y, 1.35) for x in (9, 15) for y in (6.5, 12, 17.5)), ""),
    ("copy", "복사", "ContentCopy", '<rect x="8.5" y="8.5" width="11" height="12" rx="1.5"/>', '<path d="M15.5 8.5V5.5a1 1 0 0 0-1-1h-9a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>'),
    ("kbhide", "키보드 내리기", "KeyboardHide", '<rect x="3.5" y="3.5" width="17" height="11" rx="1.5"/><path d="M9 18.5l3 2.5 3-2.5"/>',
     '<path d="M8 11.3h8"/>' + _o(7, 7.2, .9) + _o(10.3, 7.2, .9) + _o(13.7, 7.2, .9) + _o(17, 7.2, .9)),
    ("pin", "고정", "PushPin", '<path d="M9 3.5h6l-1 6.5 3 3H7l3-3z"/>', '<path d="M12 13v7.5"/>'),
    ("arch", "보관", "Archive", BOX, '<path d="M10 12h4"/>'),
    ("unarch", "되돌리기", "Unarchive", BOX, '<path d="M12 17.5v-5M9.6 14.6L12 12.2l2.4 2.4"/>'),
    ("inv", "보관(장 메뉴)", "Inventory2", BOX, '<path d="M10 12h4"/>' + _o(12, 6.5, 1)),
    ("restore", "되살리기", "Restore", '<path d="M4.7 13.5A7.5 7.5 0 1 0 6.7 6.7L4.5 9M4.5 4.5V9H9"/>', '<path d="M12 8v4.5l3 2"/>'),
    ("share", "파일로 내보내기", "IosShare", '<path d="M8.5 10.5H6v10h12v-10h-2.5M12 3.5v11M8.5 7l3.5-3.5L15.5 7"/>', ""),
    ("saved", "저장됨", "CloudDone", CLOUD, '<path d="M9.6 13.8l1.9 1.9 3.4-3.4"/>'),
    ("sync", "저장 중", "Sync", '<path d="M5 12a7 7 0 0 1 12.2-4.7M19 12a7 7 0 0 1-12.2 4.7"/>', '<path d="M17.5 3.5v4h-4M6.5 20.5v-4h4"/>'),
    ("err", "오류 · 저장 실패", "ErrorOutline", '<circle cx="12" cy="12" r="8.5"/>', '<path d="M12 7.5v5.5"/>' + _o(12, 16.4, 1.1)),
    ("info", "알림 · 안내", "Info", '<circle cx="12" cy="12" r="8.5"/>', '<path d="M12 11v5.5"/>' + _o(12, 7.9, 1.1)),
    ("help", "도움말", "HelpOutline", '<circle cx="12" cy="12" r="8.5"/>', '<path d="M9.6 9.6a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .9-1 1.6v.4"/>' + _o(12, 16.7, 1.05)),
    ("eye", "보기", "Visibility", '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/>', '<circle cx="12" cy="12" r="2.8"/>'),
    ("palette", "색 · 테마", "Palette", '<path d="M12 3.5a8.5 8.5 0 1 0 0 17c1.4 0 2-1.1 1.4-2.3-.6-1.3.3-2.7 1.8-2.7H17a3.5 3.5 0 0 0 3.5-3.5c0-4.8-3.8-8.5-8.5-8.5z"/>',
     _o(7.8, 11, 1.15) + _o(10.5, 7.2, 1.15) + _o(15, 7.6, 1.15)),
    ("tune", "앱 설정", "Tune", '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/>', '<circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>'),
    ("set", "설정", "Settings", '<path d="M12 3.5l1.7 2.2 2.7-.6.6 2.7 2.2 1.7-1.2 2.5 1.2 2.5-2.2 1.7-.6 2.7-2.7-.6L12 20.5l-1.7-2.2-2.7.6-.6-2.7-2.2-1.7 1.2-2.5-1.2-2.5 2.2-1.7.6-2.7 2.7.6z"/>',
     '<circle cx="12" cy="12" r="2.8"/>'),
    ("wifi", "웹에 연결", "Wifi", '<path d="M3.5 9.5a12 12 0 0 1 17 0"/>', '<path d="M6.5 12.8a8 8 0 0 1 11 0M9.4 16a3.8 3.8 0 0 1 5.2 0"/>' + _o(12, 19, 1.3)),
    ("qr", "QR 읽기", "QrCodeScanner", '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/>',
     '<rect x="8" y="8" width="3" height="3"/><rect x="13" y="8" width="3" height="3"/><rect x="8" y="13" width="3" height="3"/><path d="M13 13h3v3"/>'),
    ("sun", "밝게", "WbSunny", '<circle cx="12" cy="12" r="3.6"/>', '<path d="M12 3.5v2M12 18.5v2M3.5 12h2M18.5 12h2M6 6l1.4 1.4M16.6 16.6L18 18M6 18l1.4-1.4M16.6 7.4L18 6"/>'),
    ("moon", "어둡게", "NightsStay", '<path d="M19.5 14.6A7.8 7.8 0 1 1 9.4 4.5a6.2 6.2 0 0 0 10.1 10.1z"/>', '<path d="M17 4v2.6M15.7 5.3h2.6"/>'),
    ("dash", "개요", "Dashboard", '<rect x="4" y="4" width="7" height="9" rx="1"/><rect x="13" y="4" width="7" height="5" rx="1"/><rect x="13" y="11" width="7" height="9" rx="1"/><rect x="4" y="15" width="7" height="5" rx="1"/>', ""),
    ("hour", "사건 · 모래시계", "HourglassEmpty", '<path d="M6.5 3.5h11M6.5 20.5h11"/>', '<path d="M7.8 3.5c0 4.3 8.4 4.3 8.4 8.5s-8.4 4.2-8.4 8.5M16.2 3.5c0 4.3-8.4 4.3-8.4 8.5s8.4 4.2 8.4 8.5"/>'),
    ("cat", "분류", "Category", '<path d="M12 3.5l4 6.5H8z"/><circle cx="16.8" cy="16.8" r="3.3"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1"/>', ""),
    ("label", "분류(기본)", "Label", '<path d="M4 6.5h11.5l4.5 5.5-4.5 5.5H4z"/>', ""),
    ("mark", "용어 · 책갈피", "Bookmark", '<path d="M7 3.5h10v17l-5-3.6-5 3.6z"/>', ""),
    ("person", "인물", "Person", PERSON, ""),
    ("personadd", "인물 추가", "PersonAdd", '<circle cx="10" cy="8.5" r="3.5"/><path d="M3.5 20c.9-3.6 3.6-5.5 6.5-5.5s5.6 1.9 6.5 5.5"/>', '<path d="M19 7v6M16 10h6"/>'),
    ("personoff", "이름 없음", "PersonOff", PERSON, '<path d="M4 4l16 16"/>'),
    ("acct", "프로필", "AccountCircle", '<circle cx="12" cy="12" r="8.5"/>', '<circle cx="12" cy="10" r="3"/><path d="M6.6 18c1.2-2 3.1-3 5.4-3s4.2 1 5.4 3"/>'),
    ("flag", "국가", "Flag", '<path d="M6.5 21V3.5M6.5 4.5h11l-2.5 4 2.5 4h-11"/>', ""),
    ("shield", "세력", "Shield", '<path d="M12 3.5l7 2.6v5.4c0 4.4-3 7.6-7 9-4-1.4-7-4.6-7-9V6.1z"/>', ""),
    ("place", "장소", "Place", '<path d="M12 20.5s-6-5.4-6-10a6 6 0 0 1 12 0c0 4.6-6 10-6 10z"/>', '<circle cx="12" cy="10.5" r="2"/>'),
    ("pets", "동물", "Pets", '<path d="M12 13c-2.6 0-5 2.7-5 4.6 0 1.4 1.2 2 2.4 2 1 0 1.7-.5 2.6-.5s1.6.5 2.6.5c1.2 0 2.4-.6 2.4-2 0-1.9-2.4-4.6-5-4.6z"/>',
     '<circle cx="5.6" cy="10.6" r="1.6"/><circle cx="9.1" cy="6.6" r="1.7"/><circle cx="14.9" cy="6.6" r="1.7"/><circle cx="18.4" cy="10.6" r="1.6"/>'),
    ("diamond", "보석", "Diamond", '<path d="M7 4.5h10l3.5 5L12 20 3.5 9.5z"/>', '<path d="M3.5 9.5h17M9.5 4.5L8 9.5l4 10.5 4-10.5-1.5-5"/>'),
    ("castle", "성", "Castle", '<path d="M4.5 20.5v-11h3v2h3v-2h3v2h3v-2h3v11z"/>', '<path d="M10 20.5v-4a2 2 0 0 1 4 0v4M12 9.5V4h3l-1 1 1 1h-3"/>'),
    ("forest", "숲", "Forest", '<path d="M8.5 3.5L4 11h2.5L3.5 16h10L10.5 11H13zM16 7l3.5 6H18l2.5 4.5h-5"/>', '<path d="M8.5 16v4.5M17 17.5v3"/>'),
    ("anchor", "닻", "Anchor", '<circle cx="12" cy="5.5" r="2"/><path d="M12 7.5v13M5 13.5a7 7 0 0 0 14 0"/>', '<path d="M9 10.5h6M3.5 15l1.5-1.5L6.5 15M17.5 15l1.5-1.5 1.5 1.5"/>'),
    ("fire", "불꽃", "LocalFireDepartment", '<path d="M12 20.5c-3.6 0-6-2.5-6-5.8 0-3.6 3-5.5 3.5-9.2 2.3 1.4 3.3 3.5 3.3 5.3 1-.6 1.6-1.6 1.8-2.8 2 1.6 3.4 4 3.4 6.7 0 3.3-2.4 5.8-6 5.8z"/>',
     '<path d="M12 20.5c-1.5 0-2.5-1-2.5-2.4 0-1.6 1.2-2.4 2.5-3.8 1.3 1.4 2.5 2.2 2.5 3.8 0 1.4-1 2.4-2.5 2.4z"/>'),
    ("music", "음악", "MusicNote", '<circle cx="9.5" cy="16.5" r="2.7"/><path d="M12.2 16.5V4.5h5.3v3.2h-5.3"/>', ""),
]
for _k, _ko, _app, _o1, _i1 in ICONS:
    IC.setdefault("vdp_" + _k, _o1 + (f'<g stroke-width="{SW_I}">{_i1}</g>' if _i1 else ""))
_ICON = {k: (o, i) for k, _a, _b, o, i in ICONS}


def vi(k, size=19, cls=""):
    """변형 D 아이콘. 휴대폰 틀에서 24dp = 19px. 윤곽 1.75 · 세부 1.2(격자 단위)."""
    o, i = _ICON[k]
    inner = f'<g stroke-width="{SW_I}">{i}</g>' if i else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{SW_O}" stroke-linecap="round" stroke-linejoin="round">{o}{inner}</svg>')


# ═════════════════════════ CSS ═════════════════════════
CSS = r"""
/* ═════ 변형 D · 부품 ═════ 밝게(아이보리) 먼저, 어둡게(먹) 반전판. 견본 판 축척 ×0.79 */
.vd-p-card{margin:0;display:flex;flex-direction:column;gap:10px;width:620px}
.vd-p-pair{display:flex;gap:20px;align-items:stretch}
.vd-p-pl{position:relative;width:300px;box-sizing:border-box;padding:10px 14px 16px;border-radius:6px;overflow:hidden;display:flex;flex-direction:column;gap:10px}
.vd-p-pl.v4-v.lt{background:#F4F1EA;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08);
  --v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.30);
  --v4-pn:#FCFCFC;--v4-solid:#FCFCFC;--v4-row:#FCFCFC;--v4-in:#FCFCFC;--v4-gold:#76685A;--v4-danger:#B3261E;
  --vd-bg:#F4F1EA;--vd-pp:#FCFCFC;--vd-ctl:#7a7a7a;--vd-cur:#3A4A8C;--vd-gold:#76685A;--vd-on:#202020;--vd-onfg:#FCFCFC;
  --vd-vio:#4B3AA6;--vd-err:#B3261E;--vd-press:rgba(32,32,32,.07);--vd-ko:#FCFCFC;--vd-band:#283152;
  --vd-sh:0 1px 2px rgba(0,0,0,.06);--vd-sh2:0 12px 28px rgba(0,0,0,.16)}
.vd-p-pl.v4-v.dk{background:#111111;box-shadow:inset 0 0 0 1px rgba(238,238,238,.12);
  --v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#8c8c94;--v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(255,255,255,.28);
  --v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-row:#1a1a1a;--v4-in:#1a1a1a;--v4-gold:#C2AE98;--v4-danger:#F2B8B5;
  --vd-bg:#111111;--vd-pp:#1a1a1a;--vd-ctl:#8c8c8c;--vd-cur:#8FB2F2;--vd-gold:#C2AE98;--vd-on:#eeeeee;--vd-onfg:#111111;
  --vd-vio:#C4B8F4;--vd-err:#F2B8B5;--vd-press:rgba(238,238,238,.10);--vd-ko:#111111;--vd-band:#1E2640;
  --vd-sh:none;--vd-sh2:0 16px 36px rgba(0,0,0,.55)}
.vd-p-md{font:600 9px/1 var(--fs);letter-spacing:.1em;color:var(--v4-t3)}
.vd-p-st{display:block;font:400 9px/1.3 var(--fs);color:var(--v4-t3);margin:0 0 4px;font-style:normal}
.vd-p-g{display:flex;flex-direction:column;gap:2px}
.vd-p-line{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.vd-p-cap{font-size:12.5px;line-height:1.5;max-width:620px}
.vd-p-cap b{display:block;font-size:13.5px;font-weight:600}
.vd-p-cap>span{display:block;color:var(--ink2);margin-top:2px}
.vd-p-cap .tg{display:inline-block;font-size:11px;border:1px solid var(--ln);border-radius:3px;padding:0 5px;margin-left:6px;color:var(--ink2);font-weight:400}
table.vd-p-spec{border-collapse:collapse;width:100%;font-size:11px;line-height:1.45;margin-top:6px}
table.vd-p-spec td,table.vd-p-spec th{border-top:1px solid var(--ln,#ddd);padding:4px 5px;text-align:left;vertical-align:top}
table.vd-p-spec th{font-weight:600;color:var(--ink2);font-size:10.5px;white-space:nowrap}
table.vd-p-spec td:first-child{white-space:nowrap;color:var(--ink2)}
table.vd-p-spec td:nth-child(3){white-space:nowrap}
.vd-p-tgl{align-self:flex-start;font:inherit;font-size:11.5px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:4px;padding:3px 10px;cursor:pointer}
.vd-p-rm .vd-p-tgl,.vd-p-tgl[aria-pressed="true"]{background:var(--ink);color:var(--bg)}

/* ── 상태 공통: 끔 · vd.press(눌림 90ms 0.97배 → 놓임 150ms 표준, 되튐 없음) · 포커스 ── */
.vd-p-off{opacity:.38;pointer-events:none}
.vd-p-pl .v4-pill,.vd-p-chip,.vd-p-ib>svg,.vd-p-card2,.vd-p-fab{transition:transform 150ms cubic-bezier(.2,0,0,1)}
.vd-p-pl .v4-pill>span,.vd-p-chip,.vd-p-row,.vd-p-seg span,.vd-p-menu .vd-p-row{transition:background-color 150ms cubic-bezier(.2,0,0,1)}
.v4-v .v4-pill.vd-p-dn,.vd-p-live .v4-pill:active,.vd-p-chip.vd-p-dn,.vd-p-live .vd-p-chip:active,.vd-p-ib.vd-p-dn>svg,.vd-p-live .vd-p-ib:active>svg,
.vd-p-card2.vd-p-dn,.vd-p-live .vd-p-card2:active{transform:scale(.97);transition-duration:90ms}
.v4-v .v4-pill.vd-p-dn>span,.vd-p-live .v4-pill:active>span{background:color-mix(in srgb,var(--f) 90%,var(--t));transition-duration:90ms}
/* 포커스 = 2dp 글 색 고리 + 바탕과 2dp 띄움. 육각 알약은 모양을 따라 */
.vd-p-fr{display:inline-block;padding:2px;background:var(--v4-t1);flex:none;
  clip-path:polygon(13.3px 0,calc(100% - 13.3px) 0,100% 50%,calc(100% - 13.3px) 100%,13.3px 100%,0 50%)}
.vd-p-fr>i{display:block;padding:2px;background:var(--vd-bg);font-style:normal;
  clip-path:polygon(12.2px 0,calc(100% - 12.2px) 0,100% 50%,calc(100% - 12.2px) 100%,12.2px 100%,0 50%)}
.vd-p-fr.pp>i{background:var(--vd-pp)}
.vd-p-fr>i>.v4-pill{display:block}
.v4-v .vd-p-p3 .v4-pill>span{padding:0 20px}
.vd-p-fx{outline:2px solid var(--v4-t1);outline-offset:2px}

/* ── ① 위 막대 = 전체 폭 남청 띠(상태 막대 밑까지). 띠 위는 늘 밝은 글 ── */
.vd-p-bar{margin:0 -14px;background:var(--vd-band);color:#EEEEEE;
  --v4-t1:#EEEEEE;--v4-t2:#EEEEEE;--v4-t3:#B9C3E0;--vd-press:rgba(238,238,238,.14);--vd-err:#F2B8B5;--vd-bg:var(--vd-band)}
.vd-p-sb{display:flex;justify-content:space-between;align-items:center;height:20px;padding:0 14px;font:500 9.5px/1 var(--fs);color:#EEEEEE}
.vd-p-sb i{display:flex;align-items:center;gap:4px;font-style:normal}.vd-p-sb i b{display:block;width:12px;height:6px;border:1px solid #EEEEEE;border-radius:1px}
.vd-p-br{display:flex;align-items:center;gap:0;min-height:50px;padding:0 4px}
.vd-p-br .tt{flex:1;min-width:0;line-height:1.2;padding:0 6px 0 4px}
.vd-p-br .tt small{display:block;font:400 9.5px/1.3 var(--fsr);color:#B9C3E0;letter-spacing:.04em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-p-br .tt b{display:block;font:400 15.5px/1.3 var(--fsr);color:#EEEEEE;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-p-br .vd-p-ib{color:#EEEEEE}
.vd-p-save{display:inline-flex;align-items:center;gap:3px;font:500 9.5px/1 var(--fs);color:var(--v4-t2);padding:0 6px;white-space:nowrap;flex:none}
.vd-p-bar .vd-p-save{color:#B9C3E0}
.vd-p-save.bad,.vd-p-bar .vd-p-save.bad{color:var(--vd-err)}
.vd-p-bar.sh{box-shadow:0 1px 0 rgba(0,0,0,.25)}

/* ── 아이콘 단추 48dp: 눌림 = 옅은 원 + 아이콘 0.97배, 지금 탭 = 금 고리 ── */
.vd-p-ib{position:relative;width:38px;height:38px;display:grid;place-items:center;color:var(--v4-t2);flex:none;border-radius:50%;cursor:pointer}
.vd-p-ib::before{content:"";position:absolute;inset:3px;border-radius:50%;border:1px solid transparent;transition:background-color 150ms cubic-bezier(.2,0,0,1)}
.vd-p-ib>svg{position:relative}
.vd-p-ib.vd-p-dn::before,.vd-p-live .vd-p-ib:active::before{background:var(--vd-press);transition-duration:90ms}
.vd-p-ib.on{color:var(--v4-t1)}.vd-p-ib.on::before{border-color:var(--vd-gold)}
.vd-p-ib.fav{color:var(--vd-gold)}
.vd-p-ib.vd-p-fx{outline-offset:-1px;border-radius:50%}

/* ── 떠 있는 단추 — CvFab 종이(흰 면 + 테) / InkFab 먹 채움 ── */
.vd-p-pl .v4-pill.vd-p-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.18))}
.vd-p-pl.dk .v4-pill.vd-p-fab{filter:drop-shadow(0 4px 10px rgba(0,0,0,.6))}
.v4-v .v4-pill.vd-p-fab>span{height:42px;padding:0 24px;font-size:12.5px}
.v4-v .v4-pill.vd-p-fab.ico>span{padding:0 17px}
.v4-v .v4-pill.vd-p-fab.ico>span::before,.v4-v .v4-pill.vd-p-fab.ico>span::after{display:none}

/* ── 분류 칩 = 종이 꼬리표(직각) · 고르기 막대 ── */
.vd-p-chips{display:flex;gap:5px;flex-wrap:wrap}
.vd-p-chip{display:inline-flex;align-items:center;gap:4px;height:27px;padding:0 10px 0 9px;box-sizing:border-box;border:1px solid var(--v4-ln2);background:var(--vd-pp);
  color:var(--v4-t2);font:400 11px/1 var(--fs);white-space:nowrap;cursor:pointer;flex:none}
.vd-p-chip b{font-weight:400;color:var(--v4-t3)}
.vd-p-chip.on{border-color:var(--vd-gold);color:var(--v4-t1);font-weight:600;box-shadow:inset 0 0 0 .5px var(--vd-gold)}
.vd-p-chip.on b{color:var(--vd-gold);font-weight:600}
.vd-p-chip.vd-p-dn,.vd-p-live .vd-p-chip:active{background:color-mix(in srgb,var(--v4-t1) 8%,var(--vd-pp))}
.vd-p-seg{display:flex;gap:2px;padding:2px;border:1px solid var(--v4-ln2);box-sizing:border-box}
.vd-p-seg span{flex:1;height:33px;display:grid;place-items:center;font:500 11px/1 var(--fs);color:var(--v4-t2);border:1px solid transparent;cursor:pointer;white-space:nowrap}
.vd-p-seg span.on{border-color:var(--vd-gold);color:var(--v4-t1);font-weight:600;background:var(--vd-pp)}
.vd-p-seg span.vd-p-dn,.vd-p-live .vd-p-seg span:active{background:var(--vd-press)}

/* ── 목록 줄 — 종이 행 + 1px 선. 지금 = 왼쪽 3dp 남청, 고름 = 금 테. 가장자리가 붙는 것이라 눌림은 면 색만 ── */
.vd-p-row{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 8px 4px 11px;background:var(--vd-pp);border:1px solid var(--v4-ln);box-sizing:border-box;font-size:11.5px;color:var(--v4-t1)}
.vd-p-row+.vd-p-row{margin-top:4px}
.vd-p-row .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.vd-p-row .tx{flex:1;min-width:0}
.vd-p-row .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vd-p-row .end{flex:none;font-size:9.5px;color:var(--v4-t2);display:flex;align-items:center;gap:2px}
.vd-p-row.cur{box-shadow:inset 3px 0 0 var(--vd-cur);font-weight:600}.vd-p-row.cur .ico{color:var(--v4-t1)}
.vd-p-row.sel{border-color:var(--vd-gold);box-shadow:inset 0 0 0 .5px var(--vd-gold)}
.vd-p-row.vd-p-dn,.vd-p-live .vd-p-row:active{background:color-mix(in srgb,var(--v4-t1) 7%,var(--vd-pp));transition-duration:90ms}
.vd-p-row.dg,.vd-p-row.dg .ico{color:var(--vd-err)}
.vd-p-rows.flat .vd-p-row{border-color:transparent;border-bottom-color:var(--v4-ln);background:var(--vd-pp)}
.vd-p-rows.flat .vd-p-row+.vd-p-row{margin-top:0}
.vd-p-hd{font:600 10px/1.3 var(--fs);color:var(--v4-t2);margin:6px 0 2px 2px}

/* ── 종이 카드(CvCard) — 이어 쓰기 ── */
.vd-p-card2{background:var(--vd-pp);border:1px solid var(--v4-ln);box-shadow:var(--vd-sh);padding:10px 12px 12px;display:flex;flex-direction:column;gap:8px;cursor:pointer}
.vd-p-card2.sel{border-color:var(--vd-gold);box-shadow:inset 0 0 0 .5px var(--vd-gold)}
.vd-p-card2.vd-p-dn,.vd-p-live .vd-p-card2:active{background:color-mix(in srgb,var(--v4-t1) 4%,var(--vd-pp))}
.vd-p-card2 .r1{display:flex;gap:10px}
.vd-p-card2 .cv{flex:none;width:46px;height:62px;overflow:hidden;box-shadow:0 0 0 1px var(--v4-ln)}
.vd-p-card2 .cv svg{display:block;width:100%;height:100%}
.vd-p-card2 .lb{display:block;font:500 9.5px/1.3 var(--fs);color:var(--v4-t2)}
.vd-p-card2 .t{display:block;font:400 15px/1.3 var(--fsr);color:var(--v4-t1);margin:1px 0 2px}
.vd-p-card2 .ch{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--v4-t1)}
.vd-p-card2 .dot{width:6px;height:6px;border-radius:50%;background:var(--vd-gold)}
.vd-p-card2 .me{display:block;font-size:9.5px;color:var(--v4-t2);margin-top:2px}
.vd-p-card2 .q{font:400 11px/1.55 var(--fs);color:var(--v4-t1);border-left:1px solid var(--v4-ln2);padding-left:8px}
.vd-p-card2 .q b{display:block;font-weight:600;font-size:10px;color:var(--v4-t2)}

/* ── 입력칸(OutlinedTextField) · 찾기 ── */
.vd-p-in{position:relative;display:flex;align-items:center;min-height:44px;border:1px solid var(--vd-ctl);padding:0 12px;font-size:11.5px;color:var(--v4-t1);background:var(--vd-pp);box-sizing:border-box}
.vd-p-in .lb{position:absolute;left:8px;top:-7px;padding:0 4px;font-size:9.5px;line-height:12px;color:var(--v4-t2);background:linear-gradient(var(--vd-bg) 50%,var(--vd-pp) 50%)}
.vd-p-sheet .vd-p-in .lb{background:var(--vd-pp)}
.vd-p-in .ph0{color:var(--v4-t3)}
.vd-p-in .cur{display:inline-block;width:1px;height:14px;background:var(--vd-vio);vertical-align:-3px;margin:0 1px}
.vd-p-in.on{border:2px solid var(--vd-vio);padding:0 11px}.vd-p-in.on .lb{color:var(--vd-vio);left:7px;top:-8px}
.vd-p-in.bad{border:2px solid var(--vd-err);padding:0 11px}.vd-p-in.bad .lb{color:var(--vd-err);left:7px;top:-8px}
.vd-p-in .tl{margin-left:auto;color:var(--vd-err);display:grid}
.vd-p-in.mono{font-family:ui-monospace,Menlo,monospace}
.vd-p-help{display:flex;gap:4px;font-size:9.5px;line-height:1.45;color:var(--v4-t2);margin:3px 0 0 2px}
.vd-p-help.bad{color:var(--vd-err)}
.vd-p-fl{display:flex;flex-direction:column;gap:12px}
.vd-p-find{display:flex;align-items:center;gap:8px;height:44px;padding:0 3px 0 12px;border:1px solid var(--vd-ctl);background:var(--vd-pp);box-sizing:border-box;color:var(--v4-t1);font-size:11.5px}
.vd-p-find>svg{color:var(--v4-t2);flex:none}
.vd-p-find .q{flex:1;min-width:0;white-space:nowrap;overflow:hidden}
.vd-p-find .ph0{color:var(--v4-t3)}
.vd-p-find .cur{display:inline-block;width:1px;height:14px;background:var(--vd-vio);vertical-align:-3px;margin:0 1px}
.vd-p-find.on{border:2px solid var(--vd-vio);padding-left:11px}

/* ── 스위치(도장 손잡이) · 체크 · 라디오(금) ── */
.vd-p-hit{position:relative;width:38px;height:38px;display:grid;place-items:center;flex:none;border-radius:50%;cursor:pointer}
.vd-p-hit.vd-p-dn{background:var(--vd-press)}
.vd-p-hit.vd-p-fx{outline-offset:-2px}
.vd-p-hit.w{width:52px;border-radius:19px}
.vd-p-sw{position:relative;display:inline-block;width:40px;height:24px;flex:none;box-sizing:border-box;border:1.5px solid var(--vd-ctl);background:var(--vd-pp);cursor:pointer;
  transition:background-color 150ms cubic-bezier(.2,0,0,1),border-color 150ms cubic-bezier(.2,0,0,1)}
.vd-p-sw::after{content:"";position:absolute;top:50%;left:4px;width:10px;height:10px;margin-top:-5px;background:var(--vd-ctl);
  transition:left 150ms cubic-bezier(.2,0,0,1),width 90ms,height 90ms,margin 90ms,background-color 150ms}
.vd-p-sw.on{background:var(--vd-on);border-color:var(--vd-on)}
.vd-p-sw.on::after{left:21px;width:13px;height:13px;margin-top:-6.5px;background:var(--vd-onfg)}
.vd-p-sw.vd-p-dn::after{width:15px;height:15px;margin-top:-7.5px;left:20px}
.vd-p-cb{width:15px;height:15px;border:1.5px solid var(--vd-ctl);box-sizing:border-box;display:grid;place-items:center;flex:none;color:transparent;transition:background-color 150ms}
.vd-p-cb.on{background:var(--vd-gold);border-color:var(--vd-gold);color:var(--vd-ko)}
.vd-p-cb svg{display:block}
.vd-p-rd{position:relative;width:16px;height:16px;border-radius:50%;border:1.5px solid var(--vd-ctl);box-sizing:border-box;flex:none}
.vd-p-rd.on{border-color:var(--vd-gold)}
.vd-p-rd.on::after{content:"";position:absolute;left:50%;top:50%;width:7px;height:7px;margin:-3.5px 0 0 -3.5px;border-radius:50%;background:var(--vd-gold)}
.vd-p-rrow{display:flex;gap:4px;padding:5px 8px 6px 2px;border:1px solid var(--v4-ln);background:var(--vd-pp);box-sizing:border-box;cursor:pointer}
.vd-p-rrow+.vd-p-rrow{margin-top:4px}
.vd-p-rrow.on{border-color:var(--vd-gold);box-shadow:inset 0 0 0 .5px var(--vd-gold)}
.vd-p-rrow .tx{flex:1;min-width:0;font-size:11px;line-height:1.4;padding-top:9px;color:var(--v4-t1)}
.vd-p-rrow .tx b{display:block;font-weight:600;font-size:11.5px}
.vd-p-rrow .tx i{display:block;font-style:normal;color:var(--v4-t2);font-size:9.5px}

/* ── 진행 · 슬라이더 ── */
.vd-p-spin{display:inline-block;flex:none;color:var(--v4-t1)}.vd-p-spin svg{display:block}
@keyframes vdpTurn{to{transform:rotate(360deg)}}
.vd-p-spin.go svg{animation:vdpTurn 900ms linear 3}
.vd-p-sl{display:flex;flex-direction:column;gap:2px}
.vd-p-sl .hd{display:flex;justify-content:space-between;font-size:10.5px;color:var(--v4-t1)}
.vd-p-sl .hd i{font-style:normal;color:var(--v4-t2);font-variant-numeric:tabular-nums}
.vd-p-sl .tr{position:relative;height:30px;cursor:pointer;touch-action:none}
.vd-p-sl .tr::before{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:var(--vd-ctl)}
.vd-p-sl .tr>b{position:absolute;left:0;top:50%;height:2px;margin-top:-1px;background:var(--v4-t1)}
.vd-p-sl .tr>i{position:absolute;top:50%;width:11px;height:11px;margin:-5.5px 0 0 -5.5px;background:var(--v4-t1);box-shadow:0 0 0 3px var(--vd-bg)}
.vd-p-sl.vd-p-dn .tr>i{width:14px;height:14px;margin:-7px 0 0 -7px}

/* ── 빈 화면 = 제목 + 안내(앱 EmptyState 그대로, 그림 없음) ── */
.vd-p-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:18px 18px}
.vd-p-empty b{font:400 15.5px/1.35 var(--fsr);color:var(--v4-t1)}
.vd-p-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vd-p-empty .v4-pill{margin-top:6px}

/* ── 숫자 ── */
.vd-p-nums{display:flex;align-items:flex-end;gap:20px;flex-wrap:wrap}
.vd-p-nums .k{display:block;font-size:9.5px;color:var(--v4-t2);margin-bottom:3px}
.vd-p-nums .u{font-size:11px;color:var(--v4-t2);margin-left:3px}
.vd-p-pl .v4-num{color:var(--vd-gold)}
.vd-p-nums .v4-num.sm{font-size:24px}

/* ── 아바타 ── */
.vd-p-av{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--vd-pp);border:1px solid var(--v4-ln2);box-sizing:border-box;font:400 12px/1 var(--fsr);color:var(--v4-t1);flex:none}
.vd-p-av.on{border:2px solid var(--v4-t1)}
.vd-p-av.sp{outline:2px solid var(--vd-vio);outline-offset:2px}
.vd-p-av.lg{width:36px;height:36px;font-size:15px}

/* ── 메뉴 · 시트 · 확인 창 · 괘선 알림 ── */
.vd-p-menu{background:var(--vd-pp);border:1px solid var(--v4-ln2);box-shadow:var(--vd-sh2);padding:4px 0;width:196px;transform-origin:100% 0}
.vd-p-menu .vd-p-row{min-height:38px;border-color:transparent;background:none;padding-left:10px}
.vd-p-menu .vd-p-row+.vd-p-row{margin-top:0}
.vd-p-menu .vd-p-row.vd-p-dn{background:var(--vd-press)}
.vd-p-menu .vd-p-row .end{color:var(--vd-vio)}
.vd-p-menu hr{border:0;height:1px;background:var(--v4-ln);margin:4px 0}
.vd-p-ml{display:block;padding:7px 10px 2px;font-size:9.5px;color:var(--v4-t2)}
.vd-p-stage{position:relative;height:420px;margin:0 -14px -16px;overflow:hidden}
.vd-p-stage.mv{border:0;border-radius:0;background:none;display:block}
.vd-p-stage>.bg{position:absolute;inset:0;padding:10px 14px;display:flex;flex-direction:column;gap:4px}
.vd-p-dim{position:absolute;inset:0;z-index:2;background:rgba(32,32,32,.32)}
.vd-p-pl.dk .vd-p-dim{background:rgba(0,0,0,.6)}
.vd-p-sheet{position:absolute;left:0;right:0;bottom:0;z-index:3;background:var(--vd-pp);border-top:1px solid var(--v4-ln2);padding:6px 16px 16px;display:flex;flex-direction:column;gap:13px;box-shadow:0 -8px 24px rgba(0,0,0,.10)}
.vd-p-sheet .hdl{display:block;width:32px;height:3px;background:var(--v4-ln2);margin:2px auto 0}
.vd-p-sheet h4{margin:0;font:400 15.5px/1.3 var(--fsr);color:var(--v4-t1)}
.vd-p-acts{display:flex;gap:8px;justify-content:flex-end}
.vd-p-acts.half>.v4-pill{flex:1}.vd-p-acts.half>.v4-pill>span{width:100%;box-sizing:border-box}
.vd-p-stage .vd-p-rp.rp,.vd-p-stage .vd-p-cl{position:absolute;top:8px;bottom:auto;z-index:6;font:400 10.5px/1 var(--fs);color:var(--v4-t1);border:1px solid var(--v4-ln2);background:var(--vd-pp);padding:7px 10px;border-radius:0;cursor:pointer}
.vd-p-stage .vd-p-rp.rp{right:10px}.vd-p-stage .vd-p-cl{right:84px}
.vd-p-dlg{position:absolute;left:18px;right:18px;top:62px;z-index:3;background:var(--vd-pp);border:1px solid var(--v4-ln2);box-shadow:var(--vd-sh2)}
.vd-p-dh{position:relative;padding:11px 14px 10px;color:#EEEEEE}
.vd-p-dh .bd{position:absolute;inset:0;background:var(--vd-band)}
.vd-p-dh b{position:relative;display:block;font:400 14.5px/1.45 var(--fsr);color:#EEEEEE}
.vd-p-db{padding:10px 14px 12px}
.vd-p-db p{margin:0 0 4px;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vd-p-db .vd-p-row{margin:2px 0 8px}
.vd-p-pl .v4-toast.static{background:var(--vd-pp)}
.vd-p-pl .v4-toast .rl::after{background:var(--v4-t2)}

/* ── 움직임 토큰 vd.sheet 300/200 · vd.dialog 250/150 · vd.band 300 · vd.menu 150 · vd.rule 300 ── */
@keyframes vdpRise{from{transform:translateY(100%)}to{transform:none}}
@keyframes vdpFall{from{transform:none}to{transform:translateY(100%)}}
@keyframes vdpFadeIn{from{opacity:0}to{opacity:1}}
@keyframes vdpFadeOut{from{opacity:1}to{opacity:0}}
@keyframes vdpDlg{from{opacity:0;transform:scale(.96)}to{opacity:1;transform:none}}
@keyframes vdpBand{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes vdpStamp{0%{opacity:0;transform:scale(1.04)}100%{opacity:1;transform:none}}
@keyframes vdpMenu{from{opacity:0;transform:scale(.94)}to{opacity:1;transform:none}}
@keyframes vdpRule{from{transform:scaleX(0)}to{transform:none}}
.mv.go .vd-p-sheet{animation:vdpRise 300ms cubic-bezier(.05,.7,.1,1) both}
.mv.go .vd-p-sheet~.vd-p-dim,.mv.go .vd-p-dim{animation:vdpFadeIn 300ms linear both}
.mv.go.cl .vd-p-sheet{animation:vdpFall 200ms cubic-bezier(.3,0,.8,.15) both}
.mv.go.cl .vd-p-dim{animation:vdpFadeOut 200ms linear both}
.mv.go .vd-p-dlg{animation:vdpDlg 250ms cubic-bezier(.05,.7,.1,1) both}
.mv.go .vd-p-dh .bd{animation:vdpBand 300ms cubic-bezier(.05,.7,.1,1) 60ms both}
.mv.go .vd-p-dh b{animation:vdpStamp 150ms cubic-bezier(.2,0,0,1) 300ms both}
.mv.go.cl .vd-p-dlg{animation:vdpFadeOut 150ms linear both}
.mv.go .vd-p-menu{animation:vdpMenu 150ms cubic-bezier(.05,.7,.1,1) both}
.mv.go .vd-p-pl .v4-toast .rl{animation:vdpRule 300ms cubic-bezier(.2,0,0,1) both}
.mv.go .vd-p-pl .v4-toast b{animation:vdpFadeIn 150ms linear 150ms both}
.vd-p-mvcard.mv{border:0;border-radius:0;background:none;display:flex;flex-direction:column;overflow:visible}
/* 동작 줄이기 — 즉시 또는 투명도 150ms (body.rm · prefers-reduced-motion · 이 판의 「동작 줄이기로 보기」) */
@media (prefers-reduced-motion:reduce){
  .mv.go .vd-p-sheet,.mv.go .vd-p-dlg,.mv.go .vd-p-menu{animation:vdpFadeIn 150ms linear both}
  .mv.go .vd-p-dh .bd,.mv.go .vd-p-dh b,.mv.go .vd-p-pl .v4-toast .rl,.mv.go .vd-p-pl .v4-toast b{animation:none}
  .mv.go.cl .vd-p-sheet,.mv.go.cl .vd-p-dlg{animation:vdpFadeOut 150ms linear both}
  .vd-p-spin.go svg{animation:none}
  .vd-p-pl *{transition-duration:1ms!important}.vd-p-live .v4-pill:active,.vd-p-live .vd-p-chip:active,.vd-p-live .vd-p-card2:active,.vd-p-live .vd-p-ib:active>svg{transform:none}}
body.rm .mv.go .vd-p-sheet,body.rm .mv.go .vd-p-dlg,body.rm .mv.go .vd-p-menu,
.vd-p-rm .mv.go .vd-p-sheet,.vd-p-rm .mv.go .vd-p-dlg,.vd-p-rm .mv.go .vd-p-menu{animation:vdpFadeIn 150ms linear both}
body.rm .mv.go .vd-p-dh .bd,body.rm .mv.go .vd-p-dh b,body.rm .mv.go .vd-p-pl .v4-toast .rl,body.rm .mv.go .vd-p-pl .v4-toast b,
.vd-p-rm .mv.go .vd-p-dh .bd,.vd-p-rm .mv.go .vd-p-dh b,.vd-p-rm.mv.go .vd-p-pl .v4-toast .rl,.vd-p-rm.mv.go .vd-p-pl .v4-toast b{animation:none}
body.rm .mv.go.cl .vd-p-sheet,body.rm .mv.go.cl .vd-p-dlg,.vd-p-rm .mv.go.cl .vd-p-sheet,.vd-p-rm .mv.go.cl .vd-p-dlg{animation:vdpFadeOut 150ms linear both}
body.rm .vd-p-spin.go svg,.vd-p-rm .vd-p-spin.go svg{animation:none}
body.rm .vd-p-pl *,.vd-p-rm .vd-p-pl *{transition-duration:1ms!important}
body.rm .vd-p-live .v4-pill:active,body.rm .vd-p-live .vd-p-chip:active,body.rm .vd-p-live .vd-p-card2:active,body.rm .vd-p-live .vd-p-ib:active>svg,
.vd-p-rm .vd-p-live .v4-pill:active,.vd-p-rm .vd-p-live .vd-p-chip:active,.vd-p-rm .vd-p-live .vd-p-card2:active,.vd-p-rm .vd-p-live .vd-p-ib:active>svg{transform:none}

/* ── 아이콘 판 ── */
.vd-p-icb{width:1180px;max-width:100%;box-sizing:border-box;background:#F4F1EA;border-radius:6px;padding:14px 16px 10px;color:#202020}
.vd-p-icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:2px 6px}
.vd-p-ic{display:flex;flex-direction:column;align-items:center;gap:4px;padding:8px 2px 7px;text-align:center}
.vd-p-ic .z{display:flex;gap:3px}
.vd-p-ic .z>span{width:36px;height:36px;display:grid;place-items:center}
.vd-p-ic .z .p{background:#FCFCFC;color:#202020;box-shadow:inset 0 0 0 1px rgba(0,0,0,.12);--vd-ko:#FCFCFC}
.vd-p-ic .z .n{background:#283152;color:#EEEEEE;--vd-ko:#283152}
.vd-p-ic .z .k{background:#111111;color:#eeeeee;--vd-ko:#111111}
.vd-p-ic b{font:500 10px/1.3 var(--fs);color:#202020}
.vd-p-ic code{font:400 9px/1.2 ui-monospace,Menlo,monospace;color:#646464;background:none!important;padding:0!important}
.vd-p-icm{display:flex;gap:4px;margin:0 0 8px;font:600 9px/1 var(--fs);letter-spacing:.08em;color:#6b6b6b}
.vd-p-icm span{width:36px;text-align:center}
.vd-p-kl{display:flex;gap:18px;flex-wrap:wrap;margin:4px 0 8px}
.vd-p-kl figure{margin:0;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:11px;color:var(--ink2);max-width:150px;text-align:center}
.vd-p-kl .kb{position:relative;width:120px;height:120px;background:#FCFCFC;color:#202020;border-radius:4px;
  background-image:linear-gradient(rgba(0,0,0,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(0,0,0,.07) 1px,transparent 1px);background-size:5px 5px}
.vd-p-kl .kb.n{background-color:#283152;color:#EEEEEE;background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px)}
.vd-p-kl .kb::before{content:"";position:absolute;inset:15px;border:1px dashed rgba(58,74,140,.5)}
.vd-p-kl .kb svg{position:absolute;inset:0}
.vd-p-scale{display:flex;align-items:flex-end;gap:14px;margin:8px 0;padding:10px 14px;background:#F4F1EA;border-radius:6px;color:#202020;width:max-content}
.vd-p-scale figure{margin:0;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:10.5px;color:#646464}

/* ── 토큰 표 ── */
.vd-p-ref{font-size:12.5px;line-height:1.65;max-width:1180px}
table.vd-p-t{border-collapse:collapse;font-size:12px;width:100%;max-width:1180px;margin:8px 0 6px}
table.vd-p-t td,table.vd-p-t th{border-top:1px solid var(--ln,#ddd);padding:5px 8px;text-align:left;vertical-align:middle}
table.vd-p-t th{font-size:11.5px;color:var(--ink2,#666);font-weight:600}
table.vd-p-t td.ng{color:var(--cr,#B3261E);font-weight:600}
table.vd-p-t code{font-family:ui-monospace,Menlo,monospace;font-size:.92em}
.vd-p-sw2{display:inline-block;width:16px;height:16px;border-radius:3px;vertical-align:-3px;margin-right:6px;box-shadow:inset 0 0 0 1px rgba(128,128,128,.5)}
.vd-p-cs{display:inline-flex;align-items:center;justify-content:center;min-width:64px;height:22px;padding:0 8px;font-size:11px;border-radius:2px}
.vd-p-ty{display:flex;gap:20px;flex-wrap:wrap}
.vd-p-ty>div{width:560px;padding:12px 16px;border-radius:6px}
"""


# ═════════════════════════ 조각 함수 ═════════════════════════
def plate(inner, mode, cls=""):
    md = {"lt": "밝게 · 주 화면 — 아이보리 #F4F1EA · 종이 #FCFCFC", "dk": "어둡게 · 반전판 — 먹 #111111 · 판 #1a1a1a"}[mode]
    base = "lt" if mode == "lt" else "ink dk"
    return f'<div class="vd-p-pl v4-v {base}{" " + cls if cls else ""}"><span class="vd-p-md">{md}</span>{inner}</div>'


def pair(fn, cls=""):
    """밝게(왼쪽 · 먼저) → 어둡게(오른쪽)."""
    return f'<div class="vd-p-pair">{plate(fn("lt"), "lt", cls)}{plate(fn("dk"), "dk", cls)}</div>'


def spec(rows):
    h = "<tr><th>부분</th><th>dp · sp</th><th>300 틀 px</th><th>색 토큰(밝게 / 어둡게)</th><th>앱 지금(파일:줄)</th></tr>"
    return '<table class="vd-p-spec">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


def card(body, name, desc, rows, tag="", extra=""):
    tg = "".join(f'<span class="tg">{t}</span>' for t in tag.split("|") if t) if tag else ""
    return (f'<figure class="vd-p-card">{extra}{body}<figcaption class="vd-p-cap"><b>{name}{tg}</b>'
            f'<span>{desc}</span>{spec(rows)}</figcaption></figure>')


def st(label):
    return f'<i class="vd-p-st">{label}</i>'


def g(label, html):
    return f'<div class="vd-p-g">{st(label)}{html}</div>'


def pill(label, kind="", icon=None, cls="", attrs=""):
    i = vi(icon, 15) if icon else ""
    c = " ".join(x for x in ("v4-pill", kind, cls) if x)
    return f'<button class="{c}" {attrs}><span>{i}{label}</span></button>'


def fpill(label, kind="", pp=False):
    return f'<span class="vd-p-fr{" pp" if pp else ""}"><i>{pill(label, kind)}</i></span>'


def ib(icon, cls="", size=19, label=""):
    al = f' aria-label="{label}"' if label else ""
    return f'<span class="vd-p-ib{" " + cls if cls else ""}" role="button"{al}>{vi(icon, size)}</span>'


def save(kind):
    if kind == "ok":
        return f'<span class="vd-p-save">{vi("saved", 13)}저장됨</span>'
    if kind == "ing":
        return f'<span class="vd-p-save">{vi("sync", 13)}저장 중</span>'
    return f'<span class="vd-p-save bad">{vi("err", 13)}저장 실패</span>'


def bar(title, upper="", lead="menu", sv=None, right=(), status=False, dn=None, fx=None, cls=""):
    sb = (f'<div class="vd-p-sb"><span>9:41</span><i>{vi("wifi", 11)}<b></b></i></div>' if status else "")
    ld = ib(lead, ("vd-p-dn" if dn == lead else "") + (" vd-p-fx" if fx == lead else ""), 19) if lead else '<span style="width:12px"></span>'
    up = f"<small>{upper}</small>" if upper else ""
    s = save(sv) if sv else ""
    rt = "".join(ib(r, ("vd-p-dn" if dn == r else "") + (" vd-p-fx" if fx == r else ""), 19) for r in right)
    return (f'<div class="vd-p-bar{" " + cls if cls else ""}">{sb}<div class="vd-p-br">{ld}<span class="tt">{up}<b>{title}</b></span>{s}{rt}</div></div>')


def chip(label, n=None, icon=None, cls=""):
    i = vi(icon, 14) if icon else ""
    c = f"<b>{n}</b>" if n is not None else ""
    return f'<span class="vd-p-chip{" " + cls if cls else ""}" role="button">{i}{label}{c}</span>'


def seg(opts, on=0, cls="", dn=None, attrs=""):
    return (f'<div class="vd-p-seg{" " + cls if cls else ""}" role="tablist" {attrs}>' + "".join(
        f'<span role="tab" class="{"on" if i == on else ""}{" vd-p-dn" if i == dn else ""}">{o}</span>' for i, o in enumerate(opts)) + "</div>")


def row(title, sub="", icon=None, end="", cls="", attrs=""):
    ico = f'<span class="ico">{vi(icon, 18)}</span>' if icon else ""
    sb = f"<i>{sub}</i>" if sub else ""
    en = f'<span class="end">{end}</span>' if end else ""
    return f'<div class="vd-p-row{" " + cls if cls else ""}" {attrs}>{ico}<span class="tx">{title}{sb}</span>{en}</div>'


def sw(on=False, cls=""):
    return f'<span class="vd-p-sw{" on" if on else ""}{" " + cls if cls else ""}" role="switch" aria-checked="{"true" if on else "false"}"></span>'


CHK = ('<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" '
       'stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')


def cb(on=False):
    return f'<span class="vd-p-cb{" on" if on else ""}" role="checkbox" aria-checked="{"true" if on else "false"}">{CHK}</span>'


def rd(on=False):
    return f'<span class="vd-p-rd{" on" if on else ""}" role="radio" aria-checked="{"true" if on else "false"}"></span>'


def hit(inner, cls=""):
    return f'<span class="vd-p-hit{" " + cls if cls else ""}">{inner}</span>'


def fld(label, value="", ph="", state="", mono=False):
    """state: "" 비어 있음 · "on" 포커스 · "fill" 채움 · "bad" 오류 · "off" 끔."""
    m = " mono" if mono else ""
    if state == "" and not value:
        return f'<div class="vd-p-in{m}"><span class="ph0">{label}</span></div>'
    cls = {"on": " on", "bad": " bad", "off": " vd-p-off", "fill": ""}[state]
    if state == "on" and not value:
        body = f'<span class="cur"></span><span class="ph0">{ph}</span>'
    elif state == "on":
        body = f'{value}<span class="cur"></span>'
    else:
        body = value
    tail = f'<span class="tl">{vi("err", 17)}</span>' if state == "bad" else ""
    return f'<div class="vd-p-in{cls}{m}"><span class="lb">{label}</span>{body}{tail}</div>'


def spinner(size=30, cls=""):
    return (f'<span class="vd-p-spin{" " + cls if cls else ""}" style="width:{size}px;height:{size}px" role="progressbar" aria-label="불러오는 중">'
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
            f'<circle cx="12" cy="12" r="9" opacity=".2"/><path d="M12 3a9 9 0 0 1 9 9"/></svg></span>')


def empty(title, body, action=""):
    return f'<div class="vd-p-empty"><b>{title}</b><p>{body}</p>{action}</div>'


def toast(text, action=None, dn=False):
    ac = pill(action, cls="vd-p-dn" if dn else "") if action else ""
    return f'<div class="v4-toast static"><i class="rl t"></i><i class="rl b"></i><b>{text}</b>{ac}</div>'


def rm_toggle():
    return '<button class="vd-p-tgl" data-vd-rm aria-pressed="false">동작 줄이기로 보기</button>'


# ═════════════════════════ 1. 컴포넌트 ═════════════════════════
def c_bar():
    def f(m):
        return (g("기본 — 서재: ≡ · 2단 머리(위 줄 = 앱 글자 상표) · 파일 열기 · 상태 막대까지 한 띠", bar("서재", "CIVILIGHT", "menu", right=("fopen",), status=True))
                + g("하위 화면 — ← · 위 줄 = 상위 화면 이름 · 저장 상태 · ⋮", bar("2장 · 연회 다음 날", "원고", "back", sv="ok", right=("more",)))
                + g("눌림 ⋮(옅은 원 + 0.97배) · 포커스 ←(2dp 고리)", bar("모래시계 색", "은빛 궁전의 밤", "back", right=("more",), dn="more", fx="back"))
                + g("저장 중 · 저장 실패(띠 위는 어두운 쪽 오류 색) · 긴 제목 말줄임", bar("동쪽 회랑의 편지 — 세 번째 봉인을 뜯은 밤", "위키 · 사건", "back", sv="ing")
                    + bar("에드먼드 그레이", "위키 · 인물", "back", sv="bad", right=("more",)))
                + g("스크롤됨 — 띠 아래 1dp 그림자 선", bar("위키", "", "menu", sv="ok", cls="sh")))
    c1, c2 = contrast(BAR_T, NAVY), contrast(BAR_T2, NAVY)
    return card(pair(f), "위 막대 — 전체 폭 남청 띠 + 2단 머리",
                f"밝게에서도 막대 자체가 남청 띠(게임 신문 · 기록 창의 짙은 머리 띠). 화면 제목을 띠 아래에 다시 쓰지 않는다. 앱 CvTopBar는 면이 상태 막대 밑까지 깔리므로 띠도 그대로 위 끝까지 — "
                f"밝게에서도 상태 막대 아이콘은 밝은 색(정해 주실 것). 위 줄은 앱에 있는 글만(서재 = 글자 상표 「CIVILIGHT」, 그 밖은 상위 화면 · 프로젝트 이름). "
                f"대비: 제목 #EEEEEE {c1:.1f}:1 · 위 줄 #B9C3E0 {c2:.1f}:1(남청 #283152 위) — 어둡게 띠 #1E2640 위는 토큰 표.",
                [("높이 · 여백", "64dp · 좌우 4dp · 상태 막대 24dp 포함 띠", f"{px(64)} (+{px(24)}) · {px(4)}", "띠 #283152 / #1E2640", "CvTopBar 64dp · inset 패딩 (Components.kt:132–134)"),
                 ("제목", "명조 20sp 400 · 한 줄 말줄임", px(20), "#EEEEEE(둘 다)", "titleLarge 명조 굵게 (Components.kt:139, Theme.kt:158)"),
                 ("위 줄", "명조 12sp · 자간 .04em", px(12), "#B9C3E0(둘 다)", "앱은 제목 아래 bodySmall (Components.kt:140) — 자리만 위로"),
                 ("아이콘 칸", "48dp · 아이콘 24dp(윤곽 1.75dp)", f"{px(48)} · {px(24)}", "#EEEEEE · 눌림 rgba(238,238,238,.14)", "Back/MenuButton IconButton (Components.kt:148–156)"),
                 ("저장 상태", "아이콘 16dp + 12sp 500", f"{px(16)} · 9.5", "#B9C3E0 · 실패 #F2B8B5", "SaveStatus Sync · CloudDone · ErrorOutline (Components.kt:312–323)")],
                tag="띠 = 막대")


def c_pills():
    def f(m):
        rows = [("기본", pill("만들기", "pr"), pill("취소"), pill("영구 삭제", "dg")),
                ("눌림 · vd.press", pill("만들기", "pr", cls="vd-p-dn"), pill("취소", cls="vd-p-dn"), pill("영구 삭제", "dg", cls="vd-p-dn")),
                ("포커스", fpill("만들기", "pr"), fpill("취소"), fpill("영구 삭제", "dg")),
                ("끔 — 이름이 비면 「만들기」", pill("만들기", "pr", cls="vd-p-off"), pill("취소", cls="vd-p-off"), pill("영구 삭제", "dg", cls="vd-p-off"))]
        a = '<div class="vd-p-live vd-p-p3" style="display:flex;flex-direction:column;gap:8px">' + "".join(
            g(t + " — 주 · 보조 · 위험", f'<div class="vd-p-line" style="gap:5px">{x}{y}{z}</div>') for t, x, y, z in rows) + "</div>"
        b = g("넓게 · 아이콘(이어 쓰기 카드의 주 단추) — 눌러 보기", f'<div class="vd-p-live">{pill("이어 쓰기", "pr", icon="ms", cls="wd")}</div>')
        return a + b
    return card(pair(f), "알약 단추 — 주 · 보조 · 위험",
                "양 끝 뾰족한 육각(뽑기 · 관찰 · 의뢰 · 확인 창 5곳). 밝게 주 = 먹 면 + 아이보리 글(앱 primary 먹 그대로), 어둡게 주 = 아이보리 면 + 먹 글. 보조 = 종이 면 + 가는 테, 위험 = 보조 + 붉은 글(색 면 없음). "
                "눌림 = 도장처럼 90ms에 0.97배로 눌렸다가 150ms 표준 곡선으로 놓임, 되튐 없음. 앱에 「불러오는 중」 단추는 없다(만들기는 이름이 비면 꺼질 뿐 — NewDocSheet.kt:234). 직접 눌러 보세요.",
                [("높이 · 끝", "48dp · 끝 뾰족 14dp · 안쪽 마름모 5dp", f"{px(48)} · {px(14)} · 4", "—", "Button · OutlinedButton 48dp (NewDocSheet.kt:325–326)"),
                 ("글", "명조 15sp 400 · 좌우 30dp", f"{px(15)} · {px(30)}", "주 #F4F1EA on #202020 / #202020 on #F4F1EA", "labelLarge 14sp 산세리프"),
                 ("보조 · 위험", "1dp 테", "1", "테 rgba(0,0,0,.30) / rgba(255,255,255,.28) · 위험 글 #B3261E / #F2B8B5", "OutlinedButton · TextButton error (Common.kt:87–91)"),
                 ("눌림 vd.press", "0.97배 · 면에 글 색 10%", "—", "90ms 들어감 → 150ms 표준 cubic-bezier(.2,0,0,1)", "M3 상태 층"),
                 ("포커스", "2dp 고리(글 색) · 2dp 띄움, 육각 따라", "2 · 2", "#202020 / #EEEEEE", "M3 기본"),
                 ("끔", "38%", "—", "—", "enabled = canCreate (NewDocSheet.kt:326)")])


def c_iconbtn():
    def f(m):
        a = '<div class="vd-p-line vd-p-live" style="gap:4px">' + "".join(g(l, x) for l, x in (
            ("기본", ib("search")), ("눌림", ib("search", "vd-p-dn")), ("포커스", ib("search", "vd-p-fx")),
            ("끔", ib("search", "vd-p-off")), ("켬 · 즐겨찾기", ib("starf", "fav")))) + "</div>"
        b = g("지금 탭 = 금 고리(추리 보드 목록 ↔ 노트맵 같은 바꾸기)", '<div class="vd-p-line vd-p-live" style="gap:2px">' + ib("hub", "on") + ib("vlist") + "</div>")
        return a + b
    return card(pair(f), "아이콘 단추",
                "48dp 칸에 24dp 아이콘. 눌림 = 옅은 원 + 아이콘만 0.97배(vd.press). 고른 탭만 1dp 금 고리(게임 아이콘 탭 줄 3곳). "
                "켬(즐겨찾기)은 별을 금으로 채움 — 앱 금 표식 그대로. 띠 위 아이콘은 위 막대 카드 참고.",
                [("크기", "칸 48dp · 아이콘 24dp", f"{px(48)} · {px(24)}", "보통 #646464 / #b4b4b4", "IconButton (Components.kt:148–156)"),
                 ("눌림", "지름 42dp 원 · 아이콘 0.97배", px(42), "rgba(32,32,32,.07) / rgba(238,238,238,.10)", "M3 상태 층 원"),
                 ("지금 탭", "1dp 금 고리", "1", "#76685A / #C2AE98", "— (NodesScreen.kt:453 아이콘만 바뀜)"),
                 ("즐겨찾기 켬", "채운 별", "—", "#76685A / #C2AE98", "Star (앱 금 표식)")])


def c_fab():
    def f(m):
        a = '<div class="vd-p-line vd-p-live" style="gap:12px;align-items:flex-end">' + g("InkFab — 서재 「새 프로젝트」", pill("새 프로젝트", "pr", icon="add", cls="vd-p-fab")) \
            + g("눌림", pill("새 프로젝트", "pr", icon="add", cls="vd-p-fab vd-p-dn")) + "</div>"
        b = '<div class="vd-p-line vd-p-live" style="gap:12px;align-items:flex-end">' + g("CvFab — 종이 「새 문서」", pill("", "", icon="add", cls="vd-p-fab ico", attrs='aria-label="새 문서"')) \
            + g("눌림", pill("", "", icon="add", cls="vd-p-fab ico vd-p-dn")) \
            + g("포커스", '<span class="vd-p-fr"><i>' + pill("", "", icon="add", cls="vd-p-fab ico") + "</i></span>") + "</div>"
        return a + b + st("읽기 전용(웹에서 고치는 중)이면 감춤 — 앱 그대로")
    return card(pair(f), "떠 있는 단추",
                "앱은 둘: 서재의 InkFab(먹 채움 확장 — 화면의 주 동작)과 그 밖의 CvFab(흰 종이 + 머리카락 테, 「먹 채움은 주 동작에 양보」). 이 변형도 그대로 — InkFab은 주 알약, CvFab은 종이 알약. 자리는 오른쪽 아래.",
                [("높이", "56dp · 넓게 좌우 30dp · 아이콘만 폭 64dp", f"{px(56)} · {px(30)} · {px(64)}", "—", "FAB 56dp (Components.kt:160–177)"),
                 ("InkFab", "먹 / 아이보리 면", "—", "#202020 + #F4F1EA / #F4F1EA + #202020", "containerColor primary · 18dp (LibraryShelf.kt:416–427)"),
                 ("CvFab", "종이 면 + 1dp 테", "1", "#FCFCFC / #1a1a1a", "surface + hairline 16dp (Components.kt:164–168)"),
                 ("그림자", "아래 3dp 흐림 6dp", "—", "18% / 60%", "elevation 2–3dp")])


def c_chips():
    def f(m):
        a = g("분류 칩 줄 — 눌러 보기", '<div class="vd-p-chips vd-p-live" data-vd-chips>' + chip("전체", 24, cls="on") + chip("인물", 9, "person")
              + chip("장소", 6, "place") + chip("사건", 4, "hour") + chip("용어", 5, "mark") + "</div>")
        b = '<div class="vd-p-line">' + g("눌림", chip("인물", 9, "person", "vd-p-dn")) + g("포커스", chip("인물", 9, "person", "vd-p-fx")) \
            + g("고름", chip("인물", 9, "person", "on")) + g("끔", chip("인물", 9, "person", "vd-p-off")) + "</div>"
        c = g("고르기 막대 — 서리유리 세기(눌러 보기)", seg(["강하게", "적당히", "약하게"], 1, "vd-p-live", attrs="data-vd-seg"))
        d = g("끔 — 「서리유리」를 고를 때만 켜짐", seg(["강하게", "적당히", "약하게"], 1, "vd-p-off"))
        e = g("눌림 — 사진 | 아이콘", seg(["사진", "아이콘"], 0, dn=1))
        return a + b + c + d + e
    return card(pair(f), "분류 칩 · 고르기 막대",
                "칩 = 직각 종이 꼬리표(이 변형의 「종이」 — 육각은 단추에만 남겨 헷갈리지 않게). 고른 칩만 금 테 + 굵은 글 + 금 숫자. 칩 글 「전체 24」 · 「인물 9」는 앱 그대로. "
                "앱에 탭 줄(TabRow)은 없고 고르기 막대(CvSegmented)가 그 자리 — 고른 칸 = 종이 면 + 금 테.",
                [("칩", "보이는 34dp(틀 27px — 하한 38px 아래, 누르는 영역 48dp로 보충) · 좌우 12dp · 아이콘 18dp", f"27 · ({px(48)}) · {px(12)} · 14", "테 rgba(0,0,0,.30) · 고름 #76685A / #C2AE98", "FilterChip 32dp (WikiListScreen.kt:126–138)"),
                 ("칩 글", "산세리프 14sp · 고름 600", px(14), "#646464 → #202020 / #b4b4b4 → #eeeeee", "label 「전체 N」 · 「이름 N」"),
                 ("고르기 막대", "칸 42dp + 홈 3dp = 48dp · 고른 칸 1dp 금 테", f"{px(42)} + {px(3)}", "고른 칸 #FCFCFC / #1a1a1a", "CvSegmented (Segmented.kt:40–86)"),
                 ("끔", "38%", "—", "—", "alpha 0.38 (Segmented.kt:52)")],
                tag="칩 모양 바꿈")


def c_rows():
    def f(m):
        a = ('<div class="vd-p-live">' + row("표지", "사진 · 아이콘 · 모래시계 색", "image", vi("chevr", 15))
             + row("분류", "추가 · 이름 · 아이콘", "cat", vi("chevr", 15), cls="vd-p-dn")
             + row("서재", "", "book", "진행 중 3", cls="cur")
             + row("이름 · 소개 수정", "", "edit", cls="sel")
             + row("인물 대표색 보이기", "원고 프로필 테 · 화자 목록 · 추리 보드 점에 문서의 대표색을 써요.", "palette", cls="vd-p-off")
             + row("영구 삭제", "", "delf", cls="dg") + "</div>")
        lab = st("기본 · 눌림 · 지금(남청 3dp) · 고름(금 테) · 끔(읽기 전용 — 웹에서 고치는 중) · 위험")
        sw_ = g("스위치 줄 — 줄 어디를 눌러도 바뀜", '<div class="vd-p-row vd-p-live" data-vd-sw style="cursor:pointer"><span class="ico">' + vi("hour", 18)
                + '</span><span class="tx">큰 연출<i>봉인 · 모래시계 · 금 리본 · 액체 은</i></span>' + sw(True) + "</div>")
        fl = g("괘선 목록(긴 목록 창) — 줄 사이 1dp", '<div class="vd-p-rows flat">' + row("에드먼드 그레이", "연회장 집사", "person", vi("starf", 13).replace("<svg", '<svg style="color:var(--vd-gold)"'))
               + row("마거릿 인", "식기장 열쇠를 맡은 하녀", "person") + "</div>")
        return lab + a + sw_ + fl
    return card(pair(f), "목록 줄",
                "종이 행 + 1px 선(밝게) / 판 행(어둡게), 글은 산세리프(설정 행 · 대화 선택지 · 의뢰 상세 3곳). 지금 있는 곳 = 왼쪽 3dp 남청(앱 보라 막대 자리, ProjectPanel.kt:291–304), 고른 것 = 금 테. "
                "줄은 화면 가장자리에 붙어 크기가 줄면 어긋나 보이므로 눌림은 면 색만(같은 90/150ms).",
                [("높이 · 여백", "56dp 이상(견본은 하한 46px = 58dp로 그림) · 좌 14dp 우 10dp · 줄 사이 4dp", f"46 · {px(14)} / {px(10)} · {px(4)}", "종이 #FCFCFC / #1a1a1a · 선 rgba(0,0,0,.12) / rgba(255,255,255,.12)", "ListRow 56dp · 16/10 · 14 (Components.kt:203–235)"),
                 ("제목 · 보조", "15sp / 12sp", f"{px(15)} / {px(12)}", "#202020 · #646464 / #eeeeee · #b4b4b4", "titleMedium · bodyMedium (Theme.kt:159 · 162)"),
                 ("지금", "왼쪽 3dp 막대 + 제목 600", px(3), "#3A4A8C / #8FB2F2(D 공통)", "3dp accentOnBand 막대 (ProjectPanel.kt:291–304)"),
                 ("고름", "1dp 금 테(+0.5 안쪽)", "1", "#76685A / #C2AE98", "—"),
                 ("눌림 · 끔", "글 색 7% 겹침 · 38%", "—", "90 → 150ms", "clickable 물결 · enabled")])


def c_card():
    cover = art("palace", 46, 62)

    def body(cls="", loading=False):
        if loading:
            return ('<div class="vd-p-card2" style="cursor:default;min-height:62px;align-items:center;justify-content:center;border-style:dashed;box-shadow:none;background:none">'
                    '<span style="font-size:9.5px;color:var(--v4-t3)">자리만 비어 있음 — 앱은 다 읽기 전 카드를 그리지 않는다</span></div>')
        return (f'<div class="vd-p-card2 {cls}"><div class="r1"><span class="cv">{cover}</span><span style="flex:1;min-width:0">'
                '<span class="lb">이어 쓰기</span><span class="t">은빛 궁전의 밤</span>'
                '<span class="ch"><span class="dot"></span>2장 · 연회 다음 날</span><span class="me">오늘 9:41 · 원고 3장 · 위키 12</span></span></div>'
                '<div class="q"><b>에드먼드 그레이</b>식기장 열쇠는 제가 늘 지니고 있습니다.</div>'
                + pill("이어 쓰기", "pr", icon="ms", cls="wd") + "</div>")

    def f(m):
        return (g("기본 — 카드 전체를 눌러도 열림(눌러 보기)", f'<div class="vd-p-live">{body()}</div>')
                + g("눌림 — 카드 0.97배 + 면 4%", body("vd-p-dn"))
                + g("불러오는 중 — 그리지 않음(점선은 견본에서 자리 표시만)", body(loading=True)))
    return card(pair(f), "종이 카드 — 이어 쓰기",
                "읽는 것은 종이(뽑기 기록 · 확률 창 · 상점 카드 · 신문 4곳). 밝게 = 아이보리 바탕 위 흰 종이 + 1px 선 + 아주 옅은 그림자 한 겹, 어둡게 = 판. "
                "「쓰는 중」 점은 앱 금 그대로. 카드 안에는 띠 · 금 테 · 붓질을 넣지 않는다(본문 장식 없음). 불러오는 중은 앱처럼 아무것도 그리지 않는다(뼈대 화면 없음).",
                [("면 · 테", "1dp 테 · 모서리 0dp · 그림자 1dp", "1", "#FCFCFC + rgba(0,0,0,.12) / #1a1a1a + rgba(255,255,255,.12)", "CvCard medium 16dp · 1dp hairline · 그림자 1dp (Components.kt:250–266)"),
                 ("안쪽", "16dp · 사이 10dp", f"{px(16)} · {px(10)}", "—", "contentPadding 16dp (Components.kt:253)"),
                 ("제목", "명조 19sp 400", px(19), "#202020 / #eeeeee", "카드 제목 명조"),
                 ("쓰는 중 점", "8dp 원", px(8), "#76685A / #C2AE98(앱 금)", "앱 mark"),
                 ("눌림", "0.97배 + 글 색 4%", "—", "90 → 150ms", "clickable")])


def c_fields():
    def f(m):
        a = (g("비어 있음", fld("이름"))
             + g("포커스 · 빈 칸 — 2dp 보라 테(앱 그대로)", fld("이름", ph="인물 이름", state="on"))
             + g("채움", fld("한 줄 설명 (선택)", "연회장 집사", state="fill"))
             + g("오류 — 헥스", fld("헥스", "#12G4", state="bad", mono=True)
                 + f'<div class="vd-p-help bad">0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</div>')
             + g("끔 — 읽기 전용", fld("이름", "에드먼드 그레이", state="off")))
        return f'<div class="vd-p-fl">{a}</div>'
    c1, c2 = contrast(CTL_L, PAPER), contrast(CTL_D, DPN)
    return card(pair(f), "입력칸",
                f"직각 종이 칸 + 1dp 테, 라벨은 테 위(앱 OutlinedTextField). 테는 비글자 대비 3:1을 넘게 #7a7a7a({c1:.1f}:1) / #8c8c8c({c2:.1f}:1)로 진하게 — D 기본 선 rgba(0,0,0,.12)는 칸 경계로는 1.3:1이라 못 씀. "
                "포커스는 앱 그대로 보라(커서 · 2dp 테 · 라벨 모두 accent), 오류는 2dp 붉은 테 + 끝 ! + 앱 문구 그대로. 글자 수 표시는 앱에 없어 그리지 않았다.",
                [("높이 · 여백", "56dp · 좌우 16dp · 칸 사이 16dp", f"{px(56)} · {px(16)}", "면 #FCFCFC / #1a1a1a", "OutlinedTextField (NewDocSheet.kt:276–296)"),
                 ("테", "1dp → 포커스 · 오류 2dp", "1 → 2", "#7a7a7a / #8c8c8c(D 공통)", "unfocused 테 (NewDocSheet.kt:110–119)"),
                 ("포커스", "커서 · 2dp 테 · 라벨 = 보라(앱 그대로)", "2", "#4B3AA6 / #C4B8F4", "accentTextFieldColors = Cv.colors.accent (NewDocSheet.kt:110–119)"),
                 ("라벨 · 자리 글", "12sp / 15sp", f"{px(12)} / {px(15)}", "#646464 · 자리 글 #6b6b6b / #b4b4b4 · #8c8c94", "label · placeholder"),
                 ("오류", "2dp 테 · 끝 아이콘 24dp · 안내 12sp", f"2 · {px(24)} · 9.5", "#B3261E / #F2B8B5", "isError + bodySmall error (ColorPicker.kt:500 · 518–524)"),
                 ("모서리", "0dp", "0", "—", "M3 4dp · 헥스 12dp")])


def c_search():
    def f(m):
        return (g("비어 있음", f'<div class="vd-p-find">{vi("search", 18)}<span class="q ph0">이름 · 본문 검색</span></div>')
                + g("포커스", f'<div class="vd-p-find on">{vi("search", 18)}<span class="q"><span class="cur"></span><span class="ph0">이름 · 본문 검색</span></span></div>')
                + g("입력 중 — 바늘 ✕로 지우기", f'<div class="vd-p-find on">{vi("search", 18)}<span class="q">유리<span class="cur"></span></span>{ib("close", size=16, label="검색어 삭제")}</div>')
                + g("결과 없음 — 제목 + 안내만", empty("「유리」에 맞는 문서가 없어요", "다른 단어로 검색해 보세요. 제목 · 한 줄 설명 · 본문을 함께 검색해요.")))
    return card(pair(f), "찾기 칸",
                "앱은 둥근 알약 칸(999dp)이다. 이 변형은 직각 종이 칸으로 바꿔 육각 단추와 헷갈리지 않게 했다. 지우기는 바늘 ✕(게임의 모든 닫기). 결과 없음은 그림 없이 제목 + 안내.",
                [("높이", "56dp · 좌 16dp · 아이콘 24dp", f"{px(56)} · {px(16)} · {px(24)}", "면 #FCFCFC / #1a1a1a · 테 #7a7a7a / #8c8c8c(칸 테 — 3:1)", "TextField 999dp (Components.kt:269–294)"),
                 ("포커스", "2dp 보라 테 · 커서 보라(입력칸과 같게)", "2", "#4B3AA6 / #C4B8F4", "밑줄 없음 (Components.kt:287–289)"),
                 ("지우기", "바늘 ✕ 20dp · 48dp 칸 · 글이 있을 때만", f"{px(20)} · {px(48)}", "#646464 / #b4b4b4", "Close 「검색어 삭제」 (Components.kt:282)"),
                 ("결과 없음", "제목 + 안내", "—", "—", "EmptyState (WikiListScreen.kt:147–150)"),
                 ("자리 글", "15sp", px(15), "#6b6b6b / #8c8c94", "「이름 · 본문 검색」 (WikiListScreen.kt:121)")],
                tag="모양 바꿈")


def c_controls():
    def f(m):
        swg = '<div class="vd-p-line" style="gap:2px">' + "".join(g(l, hit(x, c)) for l, x, c in (
            ("꺼짐", sw(False), "w"), ("켜짐", sw(True), "w"), ("눌림", sw(True, "vd-p-dn"), "w vd-p-dn"), ("포커스", sw(False), "w vd-p-fx"), ("끔", sw(True), "w vd-p-off"))) + "</div>"
        cbg = '<div class="vd-p-line" style="gap:2px">' + "".join(g(l, hit(x, c)) for l, x, c in (
            ("안 고름", cb(False), ""), ("고름", cb(True), ""), ("눌림", cb(True), "vd-p-dn"), ("포커스", cb(False), "vd-p-fx"), ("끔", cb(True), "vd-p-off"))) + "</div>"
        rdg = '<div class="vd-p-line" style="gap:2px">' + "".join(g(l, hit(x, c)) for l, x, c in (
            ("안 고름", rd(False), ""), ("고름", rd(True), ""), ("눌림", rd(True), "vd-p-dn"), ("포커스", rd(False), "vd-p-fx"), ("끔", rd(True), "vd-p-off"))) + "</div>"
        radios = '<div class="vd-p-live" data-vd-radio>' + "".join(
            f'<div class="vd-p-rrow{" on" if i == 1 else ""}">{hit(rd(i == 1))}<span class="tx"><b>{t}</b><i>{s}</i></span></div>'
            for i, (t, s) in enumerate((("어둡게만", "흐림 없이 뒤 화면을 어둡게 해요"), ("배경 블러", "뒤 화면만 흐리게, 앞 면은 종이 그대로")))) + "</div>"
        pick = ('<div class="vd-p-row vd-p-live" data-vd-cb style="padding-left:2px;cursor:pointer">' + hit(cb(True)) + '<span class="ico">' + vi("chap", 18)
                + '</span><span class="tx">1장 · 연회<i>장</i></span></div>')
        return g("스위치", swg) + g("체크", cbg) + g("라디오", rdg) + g("라디오 줄 — 고른 줄 금 테(눌러 보기)", radios) + g("체크 줄 — 노드에 장 추가(눌러 보기)", pick)
    return card(pair(f), "스위치 · 체크 · 라디오",
                "스위치 = 직각 홈 + 네모 도장 손잡이. 켜면 홈이 먹(밝게) / 흰 글 색(어둡게)으로 차고 손잡이가 150ms 표준으로 오른쪽, 눌리는 동안 손잡이가 커짐(앱 M3 스위치 primary = 먹 그대로). "
                "체크 · 라디오는 금(2차 브리프 D — 「고름 = 금」에 맞춤). 앱은 체크 · 라디오 일부가 보라(accent), 나머지는 먹(primary)이다.",
                [("스위치", "52×32dp · 손잡이 16dp(켜짐) · 눌림 19dp", f"{px(52)}×{px(32)} · 13 · 15", "켜짐 #202020 + #FCFCFC / #eeeeee + #111111 · 꺼짐 테 #7a7a7a / #8c8c8c", "M3 Switch (EffectsContent.kt:295 · ProjectSettings.kt:286)"),
                 ("체크", "18dp 칸 · 선 2dp · 고름 = 금 채움 + 종이 ✓", f"{px(18)} · 1.5", "#76685A + #FCFCFC / #C2AE98 + #111111", "Checkbox accent 보라 (Events.kt:139 · mindmap Dialogs.kt:314)"),
                 ("라디오", "20dp 원 · 선 2dp · 고름 = 금 테 + 가운데 9dp", f"{px(20)} · {px(9)}", "#76685A / #C2AE98", "RadioButton primary · accent (EffectsContent.kt:240 · wiki Dialogs.kt:178)"),
                 ("라디오 줄", "고른 줄 1dp 금 테 · 56dp 이상", f"1 · {px(56)}", "—", "accentContainer + accent 테 (EffectsContent.kt:227–245)"),
                 ("누르는 영역", "48dp 원 · 눌림 7%", px(48), "—", "M3")],
                tag="(앱 색 바꿈) 체크 · 라디오 금")


def c_progress():
    def f(m):
        sl = (f'<div class="vd-p-sl vd-p-live" data-vd-sl><div class="hd"><span>확대</span><i>140%</i></div><div class="tr"><b style="width:40%"></b><i style="left:40%"></i></div></div>'
              f'<div class="vd-p-sl vd-p-dn"><div class="hd"><span>기울기 — 끄는 중</span><i>-4°</i></div><div class="tr"><b style="width:46%"></b><i style="left:46%"></i></div></div>'
              f'<div class="vd-p-sl vd-p-off"><div class="hd"><span>밝기 — 끔</span><i>+0</i></div><div class="tr"><b style="width:50%"></b><i style="left:50%"></i></div></div>')
        sp = ('<div class="vd-p-line" style="gap:16px;align-items:center">'
              + g("사진 자르는 중 · 노드 읽는 중", f'<span data-vd-spin style="display:inline-grid;place-items:center;width:46px;height:46px;cursor:pointer">{spinner(30)}</span>')
              + g("저장 중", save("ing")) + "</div>")
        return g("진행 원 — 눌러 보면 세 바퀴만", sp) + g("슬라이더(사진 자르기) — 끌어 보기", sl)
    return card(pair(f), "진행 표시 · 슬라이더",
                "앱의 불러오는 중은 셋뿐: 사진 자르는 동안 원(ImageCropDialog.kt:96), 노드 읽는 동안 원(NodesScreen.kt:470), 저장 중 Sync 아이콘(회전 없음). 막대형 · 뼈대 화면은 앱에 없어 넣지 않았다. "
                "원은 기다리는 동안만 돈다(늘 도는 장식 아님), 동작 줄이기면 멈춘 호. 슬라이더 손잡이는 네모 도장.",
                [("진행 원", "40dp · 선 2.5dp · 바탕 원 20%", f"{px(40)} · 2", "#202020 / #eeeeee", "CircularProgressIndicator (ImageCropDialog.kt:96 · NodesScreen.kt:470)"),
                 ("회전", "900ms 한 바퀴 linear", "—", "동작 줄이기 = 멈춤", "LocalReducedMotion (Theme.kt:100)"),
                 ("슬라이더", "홈 1dp · 찬 쪽 2dp · 손잡이 14dp(끌면 18dp)", "1 · 2 · 11 → 14", "홈 #7a7a7a / #8c8c8c · 찬 쪽 글 색", "LabeledSlider (CropScreen.kt:341–398)")])


def c_empty():
    def f(m):
        a = g("보관함 — 제목 + 안내", f'<div class="vd-p-card2" style="cursor:default;padding:0">{empty("보관한 문서가 없어요", "장이나 위키 문서를 보관하면 이곳에 모여요. 삭제하지 않고 치워 두는 곳이라 언제든 되돌릴 수 있어요.")}</div>')
        b = g("즐겨찾기 — 위 막대 아래 첫 화면", f'<div class="vd-p-card2" style="cursor:default;padding:0">'
              + empty("즐겨찾기한 프로젝트가 없어요", "서재에서 표지 아래 ⋮ › 「즐겨찾기에 추가」를 누르면 여기에 모여요. 서재 책장에서도 맨 앞에 놓여요.") + "</div>")
        c = g("동작이 있는 빈 화면 — 추리 보드(보조 알약 = 앱 OutlinedButton)", f'<div class="vd-p-card2" style="cursor:default;padding:0">'
              + empty("빈 추리 보드예요", "위키에서 인물 · 장소 같은 문서를 만들면 여기서 관계로 연결할 수 있어요. 오른쪽 아래 + 로 메모 · 분기를 먼저 추가해도 돼요.", '<span class="vd-p-live">' + pill("위키로 가기") + "</span>") + "</div>")
        return a + b + c
    return card(pair(f), "빈 화면",
                "앱 EmptyState 그대로: 명조 제목 한 줄 + 보조 글, 동작은 있을 때만. 그림을 더하지 않는다(2차 브리프 1절). 밝게에서는 종이 위에 놓아 「비어 있는 종이」로 읽히게.",
                [("여백", "좌우 32dp · 위아래 40dp · 사이 8dp", f"{px(32)} · {px(40)} · {px(8)}", "—", "EmptyState (Components.kt:297–308)"),
                 ("제목", "명조 20sp 400", px(20), "#202020 / #eeeeee", "titleLarge"),
                 ("안내", "14sp", px(14), "#646464 / #b4b4b4", "bodyMedium (Archive.kt:124–129 · LibraryLists.kt:151–157)"),
                 ("동작", "보조 알약 48dp", px(48), "—", "action OutlinedButton (NodesScreen.kt:704–710 · Components.kt:305)")])


def c_numbers():
    def f(m):
        a = '<div class="vd-p-nums"><span><span class="k">진행 중</span>' + num(3) + '</span><span><span class="k">보관</span>' + num(1) + "</span></div>"
        b = ('<div class="vd-p-nums"><span><span class="k">원고</span>' + num(3).replace("v4-num", "v4-num sm") + '<span class="u">장</span></span>'
             '<span><span class="k">위키</span>' + num(12).replace("v4-num", "v4-num sm") + "</span></div>")
        c = '<div class="vd-p-line">' + chip("인물", 9, "person") + f'<span style="font-size:10px;color:var(--v4-t2)">목록 끝 숫자는 회색</span></div>'
        return g("서재 머리 「진행 중 3 · 보관 1」", a) + g("프로젝트 개수 메타", b) + g("칩 · 목록 끝 — 금 아님", c)
    cg = contrast(GOLD_L, LBG)
    return card(pair(f), "개수 숫자",
                f"큰 가는 세리프 숫자(게임 7곳). 화면 머리의 큰 개수에만 금, 목록 끝 · 칩 안 숫자는 회색(고른 칩만 금). 금 #76685A는 아이보리 위 {cg:.1f}:1 — 큰 글이라 3:1 기준 통과.",
                [("큰 숫자", "제목체 200 · 43sp", "34", "#76685A / #C2AE98", "「진행 중 N · 보관 M」 보통 글 (LibraryShelf.kt:104)"),
                 ("작은 숫자", "30sp · 단위 14sp 회색", f"24 · {px(14)}", "같음 · 단위 #646464", "원고 N장 · 위키 M 메타"),
                 ("목록 끝", "12sp", px(12), "#646464 / #b4b4b4", "끝 글")])


def c_avatar():
    def f(m):
        a = '<div class="vd-p-line">' + "".join(g(l, f'<span class="vd-p-av lg{c}">{n}</span>') for l, n, c in (
            ("기본", "에", ""), ("고름 — 먹", "리", " on"), ("원고 화자 — 보라", "에", " sp"), ("이름 없음", "?", ""))) + "</div>"
        return g("화자 아바타 — 이름 첫 글자", a)
    return card(pair(f), "아바타",
                "이름 첫 글자 원(앱 그대로). 고름은 두 가지 — 일반 Avatar는 먹 2dp 고리, 원고 화자 초상(SpeakerAvatar)은 바깥에 보라 2dp 고리. 둘 다 앱 그대로.",
                [("크기", "36dp · 큰 것 46dp", f"{px(36)} · {px(46)}", "면 #FCFCFC / #1a1a1a · 테 1dp", "Avatar (Components.kt:181–199)"),
                 ("고름", "2dp 고리", "2", "#202020 / #eeeeee(앱 primary)", "BorderStroke(2.dp, cs.primary) (Components.kt:183)"),
                 ("원고 화자 고름", "바깥 2dp 고리(원 밖 3dp)", "2", "#4B3AA6 / #C4B8F4(앱 accent)", "SpeakerAvatar drawBehind (Portraits.kt:47–49)"),
                 ("고름 정리", "일반 Avatar 고름 = 먹, 원고 화자 초상 고름 = 보라 바깥 고리 — 둘 다 앱 그대로", "—", "—", "Components.kt:183 · Portraits.kt:47–49"),
                 ("글", "명조 지름 × 0.42", "15", "글 색", "Components.kt:194")])


def c_menu():
    def f(m):
        rows = (row("제목 수정", icon="rename") + row("위로 옮기기", icon="up", cls="vd-p-off") + row("아래로 옮기기", icon="down", cls="vd-p-dn") + row("보관", icon="inv"))
        a = g("원고 장 메뉴 — 맨 위 장이라 「위로 옮기기」 끔 · 셋째 줄 눌림", f'<div class="vd-p-menu">{rows}</div>')
        ok = vi("check", 16)
        sp = lambda n, on: row(n, icon=None, end=ok if on else "").replace('<span class="tx">', f'<span class="ico"><span class="vd-p-av" style="width:25px;height:25px;font-size:11px">{n[0]}</span></span><span class="tx">', 1)  # noqa: E731
        b = g("화자 고르기 — 지금 화자 ✓ = 앱 보라", '<div class="vd-p-menu"><span class="vd-p-ml">이 장의 화자 · 최근 쓴 순</span>' + sp("에드먼드 그레이", True) + sp("리안", False)
              + '<hr><span class="vd-p-ml">인물</span>' + sp("마거릿 인", False) + "<hr>" + row("이름 없음", icon="personoff") + row("새 인물…", icon="personadd") + "</div>")
        c = g("원고 블록 메뉴 — 삭제만 붉은 글", '<div class="vd-p-menu">' + row("수정", icon="edit") + row("지침으로 변경", icon="swap") + row("아래에 삽입", icon="below") + "<hr>" + row("삭제", icon="del", cls="dg") + "</div>")
        return f'<div class="vd-p-mvcard mv" style="gap:10px;display:flex;flex-direction:column">{a}</div>' + b + c
    return card(pair(f), "메뉴",
                "종이 쪽지(밝게 흰 종이 + 1px 테 + 그림자 / 어둡게 판). vd.menu = 150ms에 오른쪽 위 꼭짓점에서 펴짐(첫 판만, 보일 때). 줄 38px(앱 48dp), 구분선 1dp, 삭제만 붉은 글. "
                "세 판 모두 앱 메뉴 그대로 — 화자 고르기의 「새 인물…」(PersonAdd)도 앱에 있다(Pickers.kt:98–101).",
                [("판", "1dp 테 · 모서리 0 · 위아래 4dp · 그림자", "1 · 3", "#FCFCFC / #1a1a1a", "CvDropdownMenu (Overlays.kt:203) · surface (Manuscript.kt:244)"),
                 ("줄", "48dp · 아이콘 24dp · 15sp", f"{px(48)} · {px(24)} · {px(15)}", "#202020 / #eeeeee", "DropdownMenuItem (Pickers.kt:72–98)"),
                 ("묶음 이름", "12sp", px(12), "#646464 / #b4b4b4", "MenuLabel (Pickers.kt:106)"),
                 ("지금 화자 ✓", "24dp", px(24), "#4B3AA6 / #C4B8F4(앱 보라)", "Check tint accent (Pickers.kt:75 · 92)"),
                 ("끔 · 위험", "38% · 붉은 글", "—", "#B3261E / #F2B8B5", "enabled = canUp (Manuscript.kt:246) · 삭제 error"),
                 ("vd.menu", "150ms 강조 감속 · 0.94 → 1", "—", "동작 줄이기 = 투명도 150", "M3 기본 펴짐")])


def c_sheet():
    def f(m):
        bg = '<div class="bg">' + "".join(row(t, s, "person") for t, s in (
            ("에드먼드 그레이", "연회장 집사"), ("리안", "왕궁에 불려 온 탐정"), ("마거릿 인", "식기장 열쇠를 맡은 하녀"), ("왕비 엘리너", "연회를 연 왕비"))) + "</div>"
        emp = m == "lt"
        fields = (fld("이름", ph="인물 이름", state="on") + fld("한 줄 설명 (선택)")) if emp else (fld("이름", "엘리너의 시녀", state="fill") + fld("한 줄 설명 (선택)", ph="예: 견습 항해사", state="on"))
        mk = pill("만들기", "pr", cls="vd-p-off") if emp else pill("만들기", "pr")
        sh = (f'<div class="vd-p-sheet"><span class="hdl"></span><h4>새 인물</h4><div class="vd-p-fl">{fields}</div>'
              f'<div class="vd-p-acts half">{pill("취소")}{mk}</div></div>')
        lab = "이름 비어 있음 → 「만들기」 끔" if emp else "이름 채움 → 「만들기」 켬"
        return (f'{st(lab)}<div class="vd-p-stage mv"><button class="vd-p-rp rp">다시 열기</button><button class="vd-p-cl" data-vd-close>닫기</button>'
                f'{bg}<div class="vd-p-dim"></div>{sh}</div>')
    return card(pair(f), "바텀 시트 — 종이 한 장",
                "판마다 다른 상태(밝게 = 이름 빔 → 만들기 끔, 어둡게 = 채움 → 켬). 시트는 쓰는 면이라 종이 한 장(띠 없음 — D는 남청을 위 막대 · 확인 창 제목 · 지금 항목에만). 끌기 손잡이 + 명조 제목 「새 인물」 + 칸 + 취소 | 만들기(앱 그대로). "
                "vd.sheet: 열림 300ms 강조 감속(아래에서 올라옴) · 닫힘 200ms 강조 가속. 동작 줄이기면 투명도 150ms. 「다시 열기」 · 「닫기」로 돌려 보세요.",
                [("판", "위 테 1dp · 모서리 0 · 좌우 20dp · 아래 20dp · 사이 16dp", f"1 · {px(20)} · {px(16)}", "#FCFCFC / #1a1a1a", "CvModalBottomSheet (Overlays.kt:175–200) · 20dp · 16dp (NewDocSheet.kt:262–263)"),
                 ("손잡이", "32×4dp", f"{px(32)}×3", "rgba(0,0,0,.30) / rgba(255,255,255,.28)", "BottomSheetDefaults DragHandle"),
                 ("제목", "명조 20sp 400", px(20), "#202020 / #eeeeee", "titleLarge 「새 $kindName」 (NewDocSheet.kt:265)"),
                 ("단추", "취소 | 만들기 반반 · 48dp", px(48), "—", "OutlinedButton | Button weight 1 (NewDocSheet.kt:325–326)"),
                 ("뒤", "스크림", "—", "rgba(32,32,32,.32) / rgba(0,0,0,.6)", "뒤 배경 처리 설정 따름 (Overlays.kt:194)"),
                 ("vd.sheet", "300ms cubic-bezier(.05,.7,.1,1) / 200ms (.3,0,.8,.15)", "—", "—", "CvMotion Medium · Emphasized (Components.kt:79–85)")],
                tag="모서리 0", extra=rm_toggle())


def c_dialog():
    def dlg(title, body, acts, lead=""):
        return (f'<div class="vd-p-dlg"><div class="vd-p-dh"><i class="bd"></i><b>{title}</b></div><div class="vd-p-db">{lead}<p>{body}</p>'
                f'<div class="vd-p-acts">{acts}</div></div></div>')

    def f(m):
        bg = '<div class="bg">' + "".join(row(t, s, "doc") for t, s in (("연회장의 은 식기", "보관 · 12월 14일"), ("1장 · 연회", "보관 · 12월 2일"))) + "</div>"
        if m == "lt":
            d = dlg("「연회장의 은 식기」를 영구 삭제할까요?", "이 문서가 삭제되고, 다른 문서의 관계 · 소속에서도 빠져요. 되돌릴 수 없어요.",
                    pill("취소") + pill("영구 삭제", "dg"))
            lab = "위험 — 영구 삭제(붉은 글 · 오른쪽 끝, 앱 그대로)"
        else:
            d = dlg("기밀 해제를 할까요?", "서재 · 검색에 다시 나타나고 지문 · PIN 없이 열려요.", pill("취소") + pill("기밀 해제", "pr"),
                    lead=row("왕립 감찰원 기록", "", "book"))
            lab = "되돌릴 수 있는 일 — 주 알약(앱 inkButton)"
        return (f'{st(lab)}<div class="vd-p-stage mv" style="height:300px"><button class="vd-p-rp rp">다시 열기</button><button class="vd-p-cl" data-vd-close>닫기</button>'
                f'{bg}<div class="vd-p-dim"></div>{d}</div>')
    c1, c2 = contrast(BAR_T, NAVY), contrast(BAR_T, NAVY_D)
    return card(pair(f), "확인 창 — 남청 제목 띠 + 종이 몸",
                f"게임 확인 창 · 도움말 창의 제목 띠(5곳)를 D 식으로: 붓질 대신 위 막대와 같은 남청 직사각 띠를 창 머리 전체 폭에. 열릴 때 띠가 왼쪽에서 오른쪽으로 그어지고(vd.band 300ms 강조 감속), "
                f"그다음 제목이 찍힌다(150ms). 몸은 종이, 단추 자리는 앱 그대로 오른쪽 아래. 판마다 다른 경우 하나씩(밝게 = 위험, 어둡게 = 되돌릴 수 있음). 제목 #EEEEEE 대비 {c1:.1f}:1(#283152) / {c2:.1f}:1(#1E2640).",
                [("판", "1dp 테 · 모서리 0 · 좌우 18dp(창 폭이 좁아 앱 24dp보다 줄임)", f"1 · {px(18)}", "몸 #FCFCFC / #1a1a1a", "CvAlertDialog 28dp (Overlays.kt:136)"),
                 ("제목 띠", "전체 폭 · 위아래 14dp · 명조 18sp", f"{px(14)} · {px(18)}", "#283152 + #EEEEEE / #1E2640 + #EEEEEE", "headlineSmall 명조 (Theme.kt:157)"),
                 ("본문", "14sp", px(14), "#646464 / #b4b4b4", "bodyMedium · lead 칸 12dp (Common.kt:85–89)"),
                 ("단추", "오른쪽 끝 · 사이 8dp · 위험 = 보조 + 붉은 글 / 되돌릴 수 있음 = 주", px(8), "—", "TextButton error · inkButton (Common.kt:90–96)"),
                 ("vd.dialog · vd.band", "열림 250ms(0.96 → 1) · 띠 300ms(+60) · 제목 찍힘 150ms(+300) · 닫힘 150ms 투명도", "—", "—", "M3 기본 페이드")],
                tag="(새 효과) 띠 그어짐", extra=rm_toggle())


def c_toast():
    def f(m):
        return (g("글만", toast("파일로 내보냈어요"))
                + g("되돌리기 — 단추 눌림", toast("사무소에서 뺐어요", "되돌리기", dn=True))
                + g("되돌리기 — 기본", toast("「동쪽 회랑의 편지」를 보관했어요", "되돌리기")))
    return card(f'<div class="vd-p-mvcard mv">{pair(f)}</div>', "괘선 알림(스낵바)",
                "위 · 아래 가는 괘선 + 가운데 작은 마름모, 사이에 한 줄(게임 토스트 · 「Connecting」 · 관찰 근접 안내 · 사고 공간 4곳). 나타날 때 괘선이 가운데서 양쪽으로 그어짐(vd.rule 300ms 표준), 글은 150ms 뒤. "
                "동작 단추는 보조 알약 — 앱은 동작 글만 보라(accent)라 바꿈. 글은 앱 그대로(Library.kt:184 · HomeArrange.kt:142–143).",
                [("높이 · 자리", "48dp 이상 · 좌우 12dp · 자리 앱 그대로(아래)", f"{px(48)} · {px(12)}", "면 #FCFCFC / #1a1a1a", "CvSnackbarHost (Common.kt:57–66)"),
                 ("괘선", "1dp · 양 끝 옅어짐 · 가운데 마름모 6dp", f"1 · 5", "rgba(0,0,0,.30) / rgba(255,255,255,.28)", "—"),
                 ("글", "14.5sp", "11.5", "#202020 / #eeeeee", "surfaceContainer · onSurface"),
                 ("동작", "보조 알약 48dp", px(48), "글 #202020 / #eeeeee", "actionColor accent 보라 (Common.kt:63)"),
                 ("vd.rule", "300ms cubic-bezier(.2,0,0,1) · 글 150ms(+150)", "—", "동작 줄이기 = 즉시", "—")],
                tag="(앱 색 바꿈) 동작 글")


COMPONENTS = [c_bar, c_pills, c_iconbtn, c_fab, c_chips, c_rows, c_card, c_fields, c_search, c_controls,
              c_progress, c_empty, c_numbers, c_avatar, c_menu, c_sheet, c_dialog, c_toast]


# ═════════════════════════ 2. 아이콘 ═════════════════════════
def icon_board():
    cells = "".join(
        f'<div class="vd-p-ic"><span class="z"><span class="p">{vi(k, 19)}</span><span class="n">{vi(k, 19)}</span><span class="k">{vi(k, 19)}</span></span>'
        f'<b>{ko}</b><code>{app}</code></div>' for k, ko, app, _o1, _i1 in ICONS)
    head = '<div class="vd-p-icm"><span>종이</span><span>남청 띠</span><span>먹</span></div>'
    return f'<div class="vd-p-icb">{head}<div class="vd-p-icg">{cells}</div></div>'


def keylines():
    big = lambda k, cls="": f'<span class="kb {cls}">{vi(k, 120)}</span>'  # noqa: E731
    figs = [("book", "", "서재 · 책 — 윤곽 1.75 · 가운데 접힘 1.2"), ("lock", "", "잠금 — 몸 · 고리 1.75 · 열쇠 구멍 1.2"),
            ("tree", "n", "추리 보드 — 띠 위에서도 같은 두 굵기"), ("close", "", "닫기 = 바늘 ✕(채움 · 4판 공통)")]
    out = "".join(f'<figure>{big(k, c)}<span>{t}</span></figure>' for k, c, t in figs)
    sc = "".join(f'<figure>{vi("search", s)}<span>{d}dp = {s}px</span></figure>' for d, s in ((18, 14), (20, 16), (24, 19), (32, 25)))
    return (f'<div class="vd-p-kl">{out}</div>'
            f'<div class="vd-p-scale">{sc}<figure>{vi("staro", 19)}{vi("starf", 19)}<span>켬만 채움</span></figure>'
            f'<figure>{vi("checkc", 19)}<span>고른 테마(채움)</span></figure></div>')


def coverage():
    """앱 Icons.* 이름(앞서 grep으로 모은 98개) 중 이 세트에 없는 것."""
    app = ("Edit Star Check AutoStories Add StarOutline KeyboardArrowRight MoreVert Lock Link Hub DeleteForever Close ChevronRight Image Send OpenInNew "
           "EditNote Delete AccountTree PushPin LockOpen LinkOff Archive Unarchive SwapHoriz Superscript Search Palette Info HourglassEmpty HistoryEdu "
           "Description ArrowUpward ArrowDownward Wifi VerticalAlignBottom Tune StickyNote2 Settings Restore QrCodeScanner Public PhotoLibrary Notes Menu "
           "KeyboardArrowUp KeyboardArrowDown IosShare Inventory2 FormatQuote FileOpen ExpandMore ExpandLess ErrorOutline DeleteOutline ChevronLeft Category "
           "ArrowDropDown AddBox WbSunny Visibility ViewList Title TextFields Sync Shield RotateRight RotateLeft Place Pets PersonOff PersonAdd Person "
           "NightsStay MusicNote LocalFireDepartment LibraryBooks Label KeyboardHide Key HelpOutline Forest Flag FitScreen Fingerprint DriveFileRenameOutline "
           "DragIndicator Diamond Dashboard Crop ContentCopy Colorize CloudDone CheckCircle Castle Bookmark AttachFile Article ArrowBack Anchor AccountCircle").split()
    have = {a.split(" ")[0] for _k, _ko, a, _o1, _i1 in ICONS}
    return [a for a in app if a not in have], len(app)


# ═════════════════════════ 3. 토큰 ═════════════════════════
def _cs(fg, bg):
    return f'<span class="vd-p-cs" style="background:{bg};color:{fg};box-shadow:inset 0 0 0 1px rgba(128,128,128,.35)">가 Aa</span>'


def tokens_html():
    sw2 = lambda c: f'<span class="vd-p-sw2" style="background:{c}"></span><code>{c}</code>'  # noqa: E731
    colors = [
        ("바탕", LBG, DBG, "화면 바탕(밝게 아이보리가 주)"),
        ("종이 · 판", PAPER, DPN, "카드 · 시트 · 메뉴 · 확인 창 몸 · 목록 행 · 입력칸"),
        ("선", "rgba(0,0,0,.12)", "rgba(255,255,255,.12) (브리프에 없음 — 2차 C 값)", "종이 테 · 행 테 · 구분선(장식 선 — 칸 경계로는 안 씀)"),
        ("위 막대 띠", NAVY, NAVY_D, "위 막대(상태 막대까지) · 확인 창 제목 띠"),
        ("띠 위 글 · 위 줄", BAR_T + " · " + BAR_T2, BAR_T + " · " + BAR_T2, "띠 위 제목 · 아이콘 / 2단 머리 위 줄 · 저장 상태"),
        ("글 · 보조 · 3단", f"{T1} · {T2} · {T3}", f"#eeeeee · {DT2} · {DT3} (키트 값)", "본문 / 보조 / 자리 글 · 판 이름"),
        ("지금 항목 막대 3dp", CUR_L, CUR_D + " (D 공통)", "패널 · 목록의 지금 있는 곳"),
        ("금 — 고름 테 · 체크 · 라디오 · 숫자", GOLD_L, GOLD_D, "고른 칩 · 고른 칸 · 고른 줄 · 체크 · 라디오 · 큰 숫자 · 쓰는 중 점 · 즐겨찾기 별"),
        ("보라 — 앱 보라 자리", VIO_L, VIO_D, "보내기 · 지금 화자 ✓ · 원고 화자 고름 고리 · 입력 포커스 · 링크"),
        ("위험", ERR_L, ERR_D + " (띠 위에서도)", "삭제 글 · 오류 테 · 저장 실패"),
        ("칸 테(D 공통)", CTL_L, CTL_D, "입력칸 · 체크 · 라디오 · 스위치 꺼짐 · 슬라이더 홈 — 비글자 3:1"),
    ]
    def cell(v):
        return " · ".join(sw2(x.split(" ")[0]) + (" " + " ".join(x.split(" ")[1:]) if " " in x else "") for x in v.split(" · ")) if v.startswith("#") else f"<code>{v}</code>"
    t1 = "".join(f"<tr><td>{a}</td><td>{cell(b)}</td><td>{cell(c)}</td><td>{d}</td></tr>" for a, b, c, d in colors)

    pairs = [  # (무엇, 글/표식, 바탕, 기준)
        ("띠 위 제목 · 아이콘", BAR_T, NAVY, 4.5), ("띠 위 2단 머리 위 줄 · 저장 상태", BAR_T2, NAVY, 4.5), ("띠 위 저장 실패", ERR_D, NAVY, 4.5),
        ("어둡게 띠 위 제목", BAR_T, NAVY_D, 4.5), ("어둡게 띠 위 위 줄(브리프에 없음 — 밝게 값 그대로)", BAR_T2, NAVY_D, 4.5), ("어둡게 띠 위 저장 실패", ERR_D, NAVY_D, 4.5),
        ("본문 — 아이보리 위", T1, LBG, 4.5), ("보조 — 아이보리 위", T2, LBG, 4.5), ("3단 — 아이보리 위", T3, LBG, 4.5),
        ("보조 — 종이 위", T2, PAPER, 4.5), ("3단 — 종이 위", T3, PAPER, 4.5), ("키트 3단 #7a7a7a — 아이보리 위(안 씀)", "#7a7a7a", LBG, 4.5),
        ("위험 글 — 종이 위", ERR_L, PAPER, 4.5), ("링크 보라 — 종이 위", VIO_L, PAPER, 4.5),
        ("주 알약(밝게) 아이보리 글 / 먹 면", LBG, T1, 4.5), ("주 알약(어둡게) 먹 글 / 아이보리 면", T1, LBG, 4.5),
        ("금 큰 숫자 — 아이보리 위(큰 글)", GOLD_L, LBG, 3.0), ("금 고름 테 — 종이 위(비글자)", GOLD_L, PAPER, 3.0), ("체크 ✓ 종이 색 / 금 면", PAPER, GOLD_L, 3.0),
        ("지금 막대 #3A4A8C — 종이 위(비글자)", CUR_L, PAPER, 3.0), ("칸 테 #7a7a7a — 종이 위(비글자)", CTL_L, PAPER, 3.0),
        ("선 rgba(0,0,0,.12) — 종이 위(칸 경계로 쓰면)", blend(LLINE, PAPER), PAPER, 3.0),
        ("어둡게 본문 — 먹 위", "#eeeeee", DBG, 4.5), ("어둡게 보조 — 판 위(키트 값, 브리프에 없음)", DT2, DPN, 4.5), ("어둡게 3단 — 판 위(키트 값, 브리프에 없음)", DT3, DPN, 4.5),
        ("어둡게 위험 — 판 위", ERR_D, DPN, 4.5), ("어둡게 링크 보라 — 판 위", VIO_D, DPN, 4.5),
        ("어둡게 금 — 판 위", GOLD_D, DPN, 3.0), ("어둡게 지금 막대 #8FB2F2 — 먹 위", CUR_D, DBG, 3.0), ("어둡게 지금 막대 #3A4A8C — 먹 위(안 씀)", CUR_L, DBG, 3.0),
        ("어둡게 칸 테 #8c8c8c — 판 위", CTL_D, DPN, 3.0),
    ]
    t2 = ""
    for what, fg, bg, need in pairs:
        r = contrast(fg, bg)
        ok = r >= need
        t2 += (f'<tr><td>{what}</td><td>{_cs(fg, bg)}</td><td><code>{fg}</code> / <code>{bg}</code></td><td>{r:.2f}:1</td><td>{need:g}:1</td>'
               f'<td class="{"ok" if ok else "ng"}">{"통과" if ok else "미달 — 쓰지 않음"}</td></tr>')

    motion = [
        ("vd.press 눌림", "90ms 0.97배 → 놓임 150ms", "표준 cubic-bezier(.2,0,0,1) · 되튐 없음", "알약 · 칩 · 아이콘 · 카드(줄은 면 색만)", "투명도도 없이 즉시"),
        ("vd.slide 종이 겹침", "300ms", "강조 감속 (.05,.7,.1,1) · 아래 종이 투명도 .6", "화면 넘김(움직임 구역)", "투명도 150"),
        ("vd.sheet", "열림 300 / 닫힘 200", "강조 감속 / 강조 가속 (.3,0,.8,.15)", "바텀 시트", "투명도 150"),
        ("vd.dialog", "열림 250 / 닫힘 150", "강조 감속(0.96 → 1) / 투명도", "확인 창", "투명도 150"),
        ("vd.band", "300ms (+60)", "강조 감속 · 왼 → 오 그어짐", "확인 창 제목 띠 · 스플래시만", "즉시"),
        ("vd.menu", "150ms", "강조 감속 · 0.94 → 1 · 오른쪽 위에서", "메뉴", "투명도 150"),
        ("vd.rule", "300ms", "표준 · 가운데서 양쪽", "괘선 알림", "즉시"),
        ("진행 원", "900ms 한 바퀴", "linear · 기다리는 동안만", "사진 자르기 · 노드 읽기", "멈춘 호"),
    ]
    t3 = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in motion)

    type_ = [
        ("위 막대 제목", "명조 20sp 400", px(20), "#EEEEEE on 띠"), ("2단 머리 위 줄", "명조 12sp · 자간 .04em", px(12), "#B9C3E0 on 띠"),
        ("확인 창 제목", "명조 18sp 400", px(18), "#EEEEEE on 띠"), ("시트 · 빈 화면 제목", "명조 20sp 400", px(20), "#202020 / #eeeeee"),
        ("카드 제목", "명조 19sp 400", px(19), "#202020 / #eeeeee"), ("단추", "명조 15sp 400", px(15), "단추 글"),
        ("목록 제목", "산세리프 15sp", px(15), "#202020 / #eeeeee"), ("본문 · 안내", "산세리프 14sp", px(14), "#646464 / #b4b4b4"),
        ("보조 · 칩 · 라벨", "산세리프 12sp", px(12), "#646464 · #6b6b6b"), ("큰 숫자", "제목체 200 · 43sp", "34", "금"),
    ]
    t4 = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}px</td><td>{d}</td></tr>" for a, b, c, d in type_)
    space = [("모서리", "종이 · 칸 · 행 · 메뉴 · 시트 · 확인 창 = 0dp(종이는 직각) · 단추 = 육각 끝 14dp · 아바타 · 아이콘 단추 · 라디오 = 원"),
             ("선", "장식 · 종이 테 1dp rgba(0,0,0,.12) / rgba(255,255,255,.12) · 칸 테 1dp #7a7a7a / #8c8c8c · 포커스 · 오류 2dp · 지금 막대 3dp · 고름 1dp 금(+0.5 안쪽)"),
             ("간격", "4 · 8 · 12 · 16 · 20 · 24dp(앱 그대로) — 줄 사이 4 · 칸 사이 16 · 시트 안쪽 20 · 창 안쪽 24"),
             ("누르는 크기", "48dp 이상(틀 38px) — 칩은 보이는 34dp + 누르는 영역 48dp · 목록 줄 견본 46px(= 58dp, 앱 56dp보다 2dp 큼) · 메뉴 줄 38px(앱 48dp)"),
             ("그림자", "종이 카드 0 1 2 6% · 메뉴 · 확인 창 0 12 28 16%(밝게) / 0 16 36 55%(어둡게) · 떠 있는 단추 0 3 6 18%")]
    t5 = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in space)
    miss, n = coverage()
    return (f'<div class="vd-p-ref"><p>2차 브리프 D 값 그대로 + D 공통으로 채택한 값(「D 공통」 — 어둡게 지금 막대 #8FB2F2 · 칸 테 #7a7a7a / #8c8c8c). 대비는 생성할 때 WCAG 2.x 공식으로 계산했다. 아이콘 세트는 앱 Icons.* {n}가지 중 빠진 것 {len(miss)}개{(" — " + ", ".join(miss)) if miss else ""}.</p>'
            f'<b>색</b><table class="vd-p-t"><tr><th>역할</th><th>밝게(주)</th><th>어둡게(반전판)</th><th>쓰는 자리</th></tr>{t1}</table>'
            f'<b>대비</b><table class="vd-p-t"><tr><th>무엇</th><th>견본</th><th>글 / 바탕</th><th>비</th><th>기준</th><th>판정</th></tr>{t2}</table>'
            f'<b>움직임</b><table class="vd-p-t"><tr><th>토큰</th><th>시간</th><th>곡선</th><th>자리</th><th>동작 줄이기</th></tr>{t3}</table>'
            f'<b>글꼴</b><table class="vd-p-t"><tr><th>자리</th><th>sp</th><th>300 틀</th><th>색</th></tr>{t4}</table>'
            f'<b>모서리 · 선 · 간격 · 그림자</b><table class="vd-p-t">{t5}</table></div>')


# ═════════════════════════ 눌러 보기 JS (이 모듈 판에만) ═════════════════════════
JS = r"""<script>(()=>{
const R=document.querySelectorAll.bind(document);
R('[data-vd-chips]').forEach(w=>w.querySelectorAll('.vd-p-chip').forEach(c=>c.addEventListener('click',()=>{w.querySelectorAll('.vd-p-chip').forEach(x=>x.classList.toggle('on',x===c))})));
R('[data-vd-seg]').forEach(w=>w.querySelectorAll('span').forEach(c=>c.addEventListener('click',()=>{w.querySelectorAll('span').forEach(x=>x.classList.toggle('on',x===c))})));
R('[data-vd-sw]').forEach(r=>r.addEventListener('click',()=>{const s=r.querySelector('.vd-p-sw');const on=s.classList.toggle('on');s.setAttribute('aria-checked',on)}));
R('[data-vd-cb]').forEach(r=>r.addEventListener('click',()=>{const s=r.querySelector('.vd-p-cb');const on=s.classList.toggle('on');s.setAttribute('aria-checked',on)}));
R('[data-vd-radio]').forEach(w=>w.querySelectorAll('.vd-p-rrow').forEach(r=>r.addEventListener('click',()=>{w.querySelectorAll('.vd-p-rrow').forEach(x=>{const on=x===r;x.classList.toggle('on',on);const d=x.querySelector('.vd-p-rd');d.classList.toggle('on',on);d.setAttribute('aria-checked',on)})})));
R('[data-vd-spin]').forEach(b=>b.addEventListener('click',()=>{const s=b.querySelector('.vd-p-spin');s.classList.remove('go');void s.offsetWidth;s.classList.add('go')}));
R('[data-vd-sl]').forEach(sl=>{const tr=sl.querySelector('.tr'),fill=tr.querySelector('b'),k=tr.querySelector('i'),v=sl.querySelector('.hd i');
  const set=e=>{const r=tr.getBoundingClientRect();const p=Math.max(0,Math.min(1,(e.clientX-r.left)/r.width));fill.style.width=k.style.left=(p*100)+'%';v.textContent=Math.round(100+p*100)+'%'};
  tr.addEventListener('pointerdown',e=>{tr.setPointerCapture(e.pointerId);sl.classList.add('vd-p-dn');set(e)});
  tr.addEventListener('pointermove',e=>{if(tr.hasPointerCapture(e.pointerId))set(e)});
  tr.addEventListener('pointerup',()=>sl.classList.remove('vd-p-dn'));});
R('.vd-p-stage').forEach(s=>{const c=s.querySelector('[data-vd-close]'),o=s.querySelector('.vd-p-rp');
  if(c)c.addEventListener('click',()=>{s.classList.add('cl')});
  if(o)o.addEventListener('click',()=>{s.classList.remove('cl')},true);});
R('[data-vd-rm]').forEach(b=>b.addEventListener('click',()=>{const f=b.closest('.vd-p-card');const on=f.classList.toggle('vd-p-rm');b.setAttribute('aria-pressed',on);
  b.textContent=on?'동작 줄이기 끄기':'동작 줄이기로 보기';f.querySelectorAll('.mv').forEach(m=>{m.classList.remove('cl','go');void m.offsetWidth;m.classList.add('go')})}));
})();</script>"""

_miss, _n = coverage()
SECTIONS = [
    {"id": "vd-components", "nav": "D 부품", "title": "컴포넌트 — 앱이 쓰는 부품 전부, 밝은 종이 먼저",
     "lede": "판마다 왼쪽이 밝게(주 화면 — 아이보리 바탕 · 흰 종이 · 남청 위 막대), 오른쪽이 어둡게(반전판 — 먹 · 판 · 짙은 남청 위 막대). "
             "상태는 기본 · 눌림(vd.press) · 고름 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중을 앱에 있는 만큼. 사양 표의 px는 380dp → 300px(×0.79) 틀 값. "
             "단추 · 칩 · 스위치 · 체크 · 라디오 · 슬라이더 · 시트 · 확인 창은 직접 눌러 볼 수 있다.",
     "items": [c() for c in COMPONENTS], "notes": JS},
    {"id": "vd-icons", "nav": "D 아이콘", "title": "아이콘 — 앱 그림 전부를 「활자 두 굵기」로",
     "lede": f"앱 코드의 Icons.* {_n}가지(grep으로 모음 — 알림 막대 ic_stat_web_link는 Link와 같은 모양) 전부. 런처 아이콘 후보 8개(core/brand AppIcons · res/drawable ic_*_fg)는 상표 그림이라 선 규칙 대상이 아니어서 뺐다(스플래시 · 브랜드 쪽 몫). 24dp 격자 · 살아 있는 면 3–21dp · 바깥 윤곽 1.75dp + 안쪽 세부 1.2dp · 끝과 꺾임 둥글게 · 점은 작은 원 · 켬만 채움. "
             "밝은 종이 위에서 가는 선이 눈부심에 묻히지 않게 윤곽을 굵혔다(A는 가는 한 굵기 · 끝 자름, B는 1.5dp 한 굵기 · 마름모 점). 칸마다 종이 · 남청 띠 · 먹 세 바탕, 19px = 24dp 실제 크기.",
     "items": [keylines(), icon_board()], "notes": ""},
    {"id": "vd-tokens", "nav": "D 토큰", "title": "색 · 대비 · 움직임 · 글꼴 · 모서리 — 2차 브리프 D 값",
     "lede": "밝게가 주라서 대비를 아이보리 · 흰 종이 위에서 먼저 잰다. 남청 띠 위 글 · 아이콘과 아이보리 위 보조 글은 모두 4.5:1 이상.",
     "items": [tokens_html()], "notes": ""},
]
