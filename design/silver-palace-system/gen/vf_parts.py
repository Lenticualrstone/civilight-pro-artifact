"""4판 변형 F 「깊이 있는 판」 — 부품 · 아이콘 · 토큰 (gen/variant.py f --only vf_parts).

세 구역:
1. 컴포넌트(vf-components) — 맨 앞 「높이 세 단계」 판, 그다음 앱이 쓰는 부품 전부를 h0 · h1 · h2 중 하나로, 상태별 · 어둡게/밝게 · 사양 표.
2. 아이콘(vf-icons) — 앱 코드의 Icons.* 전부를 이 변형의 선 규칙(둥근 끝 + 판 한 겹)으로, h1 판 · h2 판 두 바탕 위에.
3. 토큰(vf-tokens) — 글꼴 · 간격 · 모서리 · 선 · 높이와 그림자 · 움직임 · 색(대비 계산).

높이 값은 브리프 3 「F」 절 그대로(더 진하게 하지 않음). 이 모듈에서 새로 정한 값은 「파임」(h0 눌림 · 입력칸 바닥) 하나와
누르는 칸 테 #8c8c8c / #7a7a7a(브리프 3 공통 값) — 보고의 「정해 주실 것」.

앱 코드에서 확인한 것(앱 저장소, 읽기만 · 줄은 이 시안을 만든 날 기준):
- core/designsystem Components.kt — CvMotion 79–88 · CvIcons 91–114 · CvTopBar 120–145 · CvFab 160–176(그림자 2 · 2 · 3 · 3dp 167)
  · Avatar 181–198(고름 2dp primary 183) · ListRow 203–234(56dp) · SectionLabel 238–243 · Hairline 246 · CvCard 250–265(shadowElevation 1dp 262)
  · SearchField 269–293 · EmptyState 297–307 · SaveStatus 312–323
- core/designsystem Segmented.kt 39–85 — 홈 위 고른 칸만 떠 있음(shadowElevation 1dp)
- core/ui Overlays.kt — CvAlertDialog 136 · CvModalBottomSheet 175 · CvDropdownMenu 203(shadowElevation 226)
- core/effects Backdrop.kt 59–87 — 덮개 검정 .32 + 뒤 흐림 16dp(흐림 되는 기기) · 흐림 못 쓰면 .40 · 열기 200 · 닫기 150
- core/ui NewDocSheet.kt 112–120 — 입력 포커스 = accent(커서 · 테 · 라벨) · Events.kt 139–141 체크 = accent
- feature/home HomeArrange.kt 318–321 — 끌고 있는 줄: 그림자 6dp + 면 surface + 1.5dp onSurface 테 · 343–348 정리 메뉴 · 141–143 「사무소에서 뺐어요」 + 되돌리기
- feature/home Common.kt 57–68 스낵바(동작 글 = accent) · 73–100 ConfirmDialog(destructive · inkButton) · LibraryShelf.kt 416–427 InkFab
- feature/home Library.kt 508–527 새 프로젝트 시트 · 397–399 삭제 확인 창
- feature/scenario Composer.kt 215–224 보내기(보라 원) · Portraits.kt 47–49 지금 화자 보라 바깥 고리
- feature/settings EffectsContent.kt 240 · 295 라디오 · 스위치(M3 기본 = 먹) / feature/wiki Dialogs.kt 178 · 230 분류 라디오(accent)
- feature/wiki WikiListScreen.kt 126–137 분류 칩 · AccentColors.kt 43–61 subtle 칩 / core/ui ColorPicker.kt 493–523 헥스 오류
- app ProjectPanel.kt 281–330 PanelItem(지금 = 왼쪽 3dp 막대 + 띠 면)

게임 근거: research/sp-v4-whole-ui-grammar.md 2절(공통 문법) · 2절 「바탕 = 남흑」(설정 밤하늘 · 확인 창 판 · 의뢰 상세 판이 바탕 위에 떠 있음).
게임 캡처는 넣지 않는다(© Elementa Games).
"""
import json
import math

from base import phone, IC
from v4_kit import art

USES_DM = False
K = 0.79   # 380dp → 300px


def px(dp):
    v = dp * K
    return f"{v:.0f}" if abs(v - round(v)) < .05 else f"{v:.1f}"


# ═════════════════════════════ 높이 값(브리프 3 F 그대로) ═════════════════════════════
LV = {
    "dk": {"bg": "#16171f", "bg2": "#1b1c2a", "h1": "#1d1f2c", "h2": "#23263a",
           "h1top": "rgba(255,255,255,.07)", "h2top": "rgba(255,255,255,.10)",
           "h1sh": "0 1px 0 rgba(0,0,0,.5), 0 2px 6px rgba(0,0,0,.35)",
           "h2sh": "0 8px 24px rgba(0,0,0,.55), 0 2px 6px rgba(0,0,0,.4)",
           "pit": "inset 0 1px 2px rgba(0,0,0,.45) · 면 rgba(0,0,0,.18)"},
    "lt": {"bg": "#F4F1EA", "bg2": "#F4F1EA", "h1": "#FCFCFC", "h2": "#FFFFFF",
           "h1top": "rgba(255,255,255,.9)", "h2top": "rgba(255,255,255,.9)",
           "h1sh": "0 1px 2px rgba(0,0,0,.08), 0 2px 6px rgba(0,0,0,.06)",
           "h2sh": "0 8px 24px rgba(0,0,0,.14), 0 2px 6px rgba(0,0,0,.08)",
           "pit": "inset 0 1px 2px rgba(0,0,0,.10) · 면 rgba(0,0,0,.035)"},
}


# ═════════════════════════════ 대비 계산 ═════════════════════════════
def _lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4   # noqa: E731
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


def cr(a, b):
    la, lb = _lum(a), _lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + .05) / (lo + .05)


def crs(fg, surfaces):
    return min(cr(fg, s) for s in surfaces)


# ═════════════════════════════ 아이콘 — 이 변형의 선 ═════════════════════════════
# 24dp 격자, 살아 있는 칸 20dp(가장자리 2dp 비움). 선 = 1.5(격자 단위) · 끝 둥글게(round) · 꺾임 둥글게(round).
# 「판 한 겹」: 그림의 몸(책 · 상자 · 문서 · 자물쇠 몸 …)에 글자색 14%(밝게 10%) 면을 깔아, 아이콘도 얇은 판 하나가 겹친 물건처럼 보이게.
# 켬/끔을 가르는 그림(별 · 즐겨찾기)에는 판을 깔지 않는다(빈 별과 채운 별이 헷갈리지 않게). 점은 원. 닫기만 4판 공통 바늘 ✕.
SW = {18: 1.7, 24: 1.5, 32: 1.35}   # 격자 단위 → 실제 1.28 · 1.5 · 1.8dp(작을수록 굵게 광학 보정)


def _dot(x, y, r=1.25):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>'


def _gear():
    pts = []
    for i in range(8):
        a0 = i * math.pi / 4
        for da, r in ((-.30, 6.6), (-.17, 8.7), (.17, 8.7), (.30, 6.6)):
            a = a0 + da
            pts.append((12 + r * math.cos(a), 12 + r * math.sin(a)))
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + "z"


_GEAR = _gear()
_STAR = "M12 3.8l2.5 5.2 5.7.8-4.1 4 1 5.7L12 16.8l-5.1 2.7 1-5.7-4.1-4 5.7-.8z"
_NEEDLE = ('<path d="M3.4 3.4L13 11 20.6 20.6 11 13z" fill="currentColor" stroke="none"/>'
           '<path d="M20.6 3.4L13 13 3.4 20.6 11 11z" fill="currentColor" stroke="none"/>'
           '<path d="M12 7.6l.9 3.5 3.5.9-3.5.9-.9 3.5-.9-3.5-3.5-.9 3.5-.9z" fill="currentColor" stroke="none"/>')
_CAN = "M7 7.2l1 12.8h8l1-12.8"
_CANP = "M7 7.2h10l-1 12.8H8z"
_BOX = "M5.5 8.5V20h13V8.5"
_LID = "M4 4.5h16v4H4z"
_CLOUD = "M7.3 18.5h10.2a3.6 3.6 0 0 0 .5-7.2 5.6 5.6 0 0 0-10.8-1.2A4.2 4.2 0 0 0 7.3 18.5z"
_CIRC = "M12 3.5a8.5 8.5 0 1 1 0 17 8.5 8.5 0 0 1 0-17z"
_BOOK = "M12 7C10 5.4 7.1 5 4 5.5v13c3.1-.5 6-.1 8 1.5 2-1.6 4.9-2 8-1.5v-13C16.9 5 14 5.4 12 7z"
_EYE = "M2.5 12S6 6 12 6s9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6z"
_PIN = "M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"
_SHIELD = "M12 3.5l7.5 3v5.5c0 4.4-3.1 7.3-7.5 9-4.4-1.7-7.5-4.6-7.5-9V6.5z"
_PALETTE = "M12 3.8a8.2 8.2 0 0 0 0 16.4c1.3 0 1.9-.8 1.9-1.8 0-1.3-1-1.5-1-2.6 0-1 .8-1.7 1.8-1.7H17a3.5 3.5 0 0 0 3.5-3.5C20.5 7 16.8 3.8 12 3.8z"
_FLAME = "M12 20.5c-3.5 0-6-2.5-6-5.8 0-3.7 3-5.6 3.6-9.8 1.6 1.4 2.6 3 2.7 4.9 1-.6 1.6-1.7 1.8-3.1 2.3 1.9 3.9 4.7 3.9 8 0 3.3-2.5 5.8-6 5.8z"

# (키, 앱에서 쓰는 이름, Material 이름(앱 코드), 선, 판(채움 14%) 경로 또는 "")
ICONS = [
    # ── 화면 틀 · 공통 동작
    ("menu", "사이드 패널", "Menu", '<path d="M4 7h16M4 12h16M4 17h16"/>', ""),
    ("back", "뒤로", "ArrowBack", '<path d="M19.5 12H5M11 6l-6 6 6 6"/>', ""),
    ("close", "닫기 · 취소", "Close", _NEEDLE, ""),
    ("add", "새 문서 · 더하기", "Add", '<path d="M12 5v14M5 12h14"/>', ""),
    ("search", "찾기", "Search", '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>', "M10.5 4.5a6 6 0 1 1 0 12 6 6 0 0 1 0-12z"),
    ("more", "더 보기 ⋮", "MoreVert", _dot(12, 5.5, 1.5) + _dot(12, 12, 1.5) + _dot(12, 18.5, 1.5), ""),
    ("edit", "편집 · 이름 수정", "Edit", '<path d="M5 19l1-4L15.5 5.5a1.4 1.4 0 0 1 2 0l1 1a1.4 1.4 0 0 1 0 2L9 18z"/><path d="M14 7l3 3"/>', "M5 19l1-4 9.5-9.5 3 3L9 18z"),
    ("check", "확인 · 고름", "Check", '<path d="M5 12.5l4.5 4.5L19 7.5"/>', ""),
    ("check_c", "고른 테마", "CheckCircle", f'<path d="{_CIRC}" fill="currentColor" stroke="none"/><path class="vf-p-cut" d="M8 12.2l2.8 2.8 5.2-5.4"/>', ""),
    ("star_o", "즐겨찾기", "StarOutline", f'<path d="{_STAR}"/>', ""),
    ("star_f", "즐겨찾기 됨 · 분류 별", "Star", f'<path d="{_STAR}" fill="currentColor"/>', ""),
    ("bookmark", "표식(CvIcons.Mark)", "Bookmark", '<path d="M6.5 4h11v16.5L12 16.5l-5.5 4z"/>', "M6.5 4h11v16.5L12 16.5l-5.5 4z"),
    ("chev_r", "다음 ›", "ChevronRight", '<path d="M10 6l6 6-6 6"/>', ""),
    ("kb_r", "설정 줄 ›", "KeyboardArrowRight", '<path d="M9.5 7l5 5-5 5"/>', ""),
    ("chev_l", "이전", "ChevronLeft", '<path d="M14 6l-6 6 6 6"/>', ""),
    ("exp_more", "펼치기", "ExpandMore", '<path d="M6 9.5l6 6 6-6"/>', ""),
    ("exp_less", "접기", "ExpandLess", '<path d="M6 14.5l6-6 6 6"/>', ""),
    ("kb_up", "위로(블록)", "KeyboardArrowUp", '<path d="M7 14.5l5-5 5 5"/>', ""),
    ("kb_down", "아래로(블록)", "KeyboardArrowDown", '<path d="M7 9.5l5 5 5-5"/>', ""),
    ("up", "앞으로 옮기기", "ArrowUpward", '<path d="M12 19.5V5M6 11l6-6 6 6"/>', ""),
    ("down", "뒤로 옮기기", "ArrowDownward", '<path d="M12 4.5V19M6 13l6 6 6-6"/>', ""),
    ("drop", "고르기 ▾", "ArrowDropDown", '<path d="M7.5 10h9L12 15z" fill="currentColor"/>', ""),
    ("drag", "끌기 손잡이", "DragIndicator", "".join(_dot(x, y, 1.4) for x in (9, 15) for y in (6, 12, 18)), ""),
    # ── 사무소 · 서재 · 패널
    ("hour", "사무소 · 사건", "HourglassEmpty", '<path d="M6.5 3.5h11M6.5 20.5h11M8 3.5V6c0 2.6 4 4 4 6s-4 3.4-4 6v2.5M16 3.5V6c0 2.6-4 4-4 6s4 3.4 4 6v2.5"/>',
     "M8 3.5h8V6c0 2.6-4 4-4 6s4 3.4 4 6v2.5H8V18c0-2.6 4-4 4-6S8 8.6 8 6z"),
    ("library", "서재 · 분류 책", "AutoStories", f'<path d="{_BOOK}"/><path d="M12 7v13"/>', _BOOK),
    ("dash", "개요", "Dashboard", '<path d="M4 4h7v9H4zM13 4h7v5h-7zM13 11h7v9h-7zM4 15h7v5H4z"/>', "M4 4h7v9H4z"),
    ("manus", "원고", "EditNote", '<path d="M4 7h11M4 11h11M4 15h7"/><path d="M13 20l.6-2.6 5.2-5.2 2 2-5.2 5.2z"/>', "M13 20l.6-2.6 5.2-5.2 2 2-5.2 5.2z"),
    ("board", "추리 보드", "AccountTree", '<path d="M4 4h6v5H4zM14 10h6v5h-6zM14 16.5h6v4h-6z"/><path d="M7 9v9.5h7M7 12.5h7"/>', "M4 4h6v5H4z"),
    ("wiki", "위키", "Article", '<path d="M5.5 4h13v16h-13z"/><path d="M8.5 8.5h7M8.5 12h7M8.5 15.5h4.5"/>', "M5.5 4h13v16h-13z"),
    ("notes", "조사 수첩", "LibraryBooks", '<path d="M8 4h12v12H8z"/><path d="M4.5 7.5v12h12M11 8h6M11 11h6M11 14h3.5"/>', "M8 4h12v12H8z"),
    ("lock", "기밀 서고", "Lock", '<path d="M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3"/>' + _dot(12, 15.5, 1.3), "M6 11h12v9H6z"),
    ("unlock", "기밀 해제", "LockOpen", '<path d="M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 6.8-1.2"/>' + _dot(12, 15.5, 1.3), "M6 11h12v9H6z"),
    ("finger", "지문으로 열기", "Fingerprint", '<path d="M6.8 5.6a8.8 8.8 0 0 1 10.6.1M5.2 12.3a6.8 6.8 0 0 1 13.6 0c0 1.2.1 2.4.3 3.5M7 18c-1.2-1.7-1.8-3.6-1.8-5.7M9 19.5c-.6-1.4-.9-3.3-.9-5.5a3.9 3.9 0 0 1 7.8 0v1M12 12v1.8c0 2.4.8 4.4 2 6"/>', ""),
    ("qr", "웹에 연결", "QrCodeScanner", '<path d="M4 8.5V4h4.5M15.5 4H20v4.5M20 15.5V20h-4.5M8.5 20H4v-4.5"/><path d="M8 8h3v3H8zM13 8h3v3h-3zM8 13h3v3H8zM13 13h3v3h-3z"/>', "M8 8h3v3H8zM13 13h3v3h-3z"),
    ("link", "웹과 연결됨 · 링크", "Link", '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.3 1.3M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.3-1.3"/>', ""),
    ("linkoff", "연결 끊기", "LinkOff", '<path d="M13.5 6.6l.2-.2a4 4 0 0 1 5.7 5.7l-1.8 1.8M10.5 17.4l-.2.2a4 4 0 0 1-5.7-5.7l1.8-1.8M4.5 4.5l15 15"/>', ""),
    ("wifi", "같은 와이파이", "Wifi", '<path d="M3 9.5a13 13 0 0 1 18 0M6 12.8a8.6 8.6 0 0 1 12 0M9 16a4.2 4.2 0 0 1 6 0"/>' + _dot(12, 19, 1.4), ""),
    ("tune", "앱 설정 · 조정", "Tune", '<path d="M4 7h9.3M17.7 7H20M4 17h2.3M10.7 17H20"/><circle cx="15.5" cy="7" r="2.2"/><circle cx="8.5" cy="17" r="2.2"/>',
     "M15.5 4.8a2.2 2.2 0 1 1 0 4.4 2.2 2.2 0 0 1 0-4.4zM8.5 14.8a2.2 2.2 0 1 1 0 4.4 2.2 2.2 0 0 1 0-4.4z"),
    ("gear", "설정 · 프로젝트 설정", "Settings", f'<path d="{_GEAR}"/><circle cx="12" cy="12" r="2.8"/>', _GEAR),
    ("eye", "화면 효과", "Visibility", f'<path d="{_EYE}"/><circle cx="12" cy="12" r="3"/>', "M12 9a3 3 0 1 1 0 6 3 3 0 0 1 0-6z"),
    ("image", "표지 · 그림 · 앱 아이콘", "Image", '<path d="M4 5h16v14H4z"/><path d="M4 16l5-5 4 4 2.5-2.5L20 17"/><circle cx="15.8" cy="8.8" r="1.4"/>', "M4 5h16v14H4z"),
    ("quote", "인용 · 용어 · 말투", "FormatQuote", '<path d="M5 17.5L7.3 13H5V7h5.5v6l-2.3 4.5zM13.5 17.5l2.3-4.5h-2.3V7H19v6l-2.3 4.5z"/>',
     "M5 17.5L7.3 13H5V7h5.5v6l-2.3 4.5zM13.5 17.5l2.3-4.5h-2.3V7H19v6l-2.3 4.5z"),
    ("info", "정보 · 메모 상자", "Info", f'<path d="{_CIRC}"/><path d="M12 11v5.5"/>' + _dot(12, 8, 1.3), _CIRC),
    ("help", "단서 · 미해결 상자", "HelpOutline", f'<path d="{_CIRC}"/><path d="M9.6 9.7a2.5 2.5 0 1 1 3.5 2.3c-.8.4-1.1.9-1.1 1.7v.5"/>' + _dot(12, 16.8, 1.2), _CIRC),
    # ── 파일 · 정리
    ("archive", "보관", "Archive", f'<path d="{_LID}"/><path d="{_BOX}"/><path d="M12 11.5v5.5M9.6 14.6l2.4 2.4 2.4-2.4"/>', _LID),
    ("unarchive", "보관 풀기", "Unarchive", f'<path d="{_LID}"/><path d="{_BOX}"/><path d="M12 17.5v-5.5M9.6 14.4L12 12l2.4 2.4"/>', _LID),
    ("inventory", "보관함 · 보관 책장", "Inventory2", '<path d="M3.5 4.5h17v4h-17z"/><path d="M5 8.5V20h14V8.5M9.5 12.5h5"/>', "M3.5 4.5h17v4h-17z"),
    ("delete", "삭제", "Delete", f'<path d="M5 7.2h14M9.5 7.2V4.5h5v2.7"/><path d="{_CAN}"/><path d="M10.3 10.5v6M13.7 10.5v6"/>', _CANP),
    ("delete_o", "블록 · 노드 삭제", "DeleteOutline", f'<path d="M5 7.2h14M9.5 7.2V4.5h5v2.7"/><path d="{_CAN}"/>', ""),
    ("delete_f", "영구 삭제", "DeleteForever", f'<path d="M5 7.2h14M9.5 7.2V4.5h5v2.7"/><path d="{_CAN}"/><path d="M10 11l4 5M14 11l-4 5"/>', _CANP),
    ("share", "파일로 내보내기", "IosShare", '<path d="M12 4v11M8.5 7.5L12 4l3.5 3.5M9 10.5H6V20h12v-9.5h-3"/>', ""),
    ("fileopen", "파일 열기", "FileOpen", '<path d="M4 18.5V5.5h5.5l2 2H18v3"/><path d="M4 18.5l2.6-7.5H21l-2.6 7.5z"/>', "M4 18.5l2.6-7.5H21l-2.6 7.5z"),
    ("openin", "열기 · 바깥에서 열기", "OpenInNew", '<path d="M13.5 4.5h6v6M19.5 4.5L11 13M17.5 14v5.5h-13v-13H10"/>', ""),
    ("copy", "복사", "ContentCopy", '<path d="M9 9h10.5v11H9zM15 9V4.5H4.5V15H9"/>', "M9 9h10.5v11H9z"),
    ("desc", "문서", "Description", '<path d="M6 3.5h8l4.5 4.5v12.5H6z"/><path d="M14 3.5V8h4.5M9 12.5h6M9 16h6"/>', "M6 3.5h8l4.5 4.5v12.5H6z"),
    ("restore", "되돌리기 · 기본값", "Restore", '<path d="M4.6 12.5A7.5 7.5 0 1 0 6.7 6.7L4.5 9M4.5 4.8V9h4.2M12 8.5V12l2.5 2"/>', ""),
    # ── 저장 · 알림
    ("cloud", "저장됨", "CloudDone", f'<path d="{_CLOUD}"/><path d="M9.6 14.1l1.9 1.9 3.6-3.6"/>', _CLOUD),
    ("sync", "저장 중", "Sync", '<path d="M19 12a7 7 0 0 1-12.3 4.6M5 12a7 7 0 0 1 12.3-4.6"/><path d="M17.6 3.6v4h-4M6.4 20.4v-4h4"/>', ""),
    ("error", "저장 실패 · 오류", "ErrorOutline", f'<path d="{_CIRC}"/><path d="M12 7.5V13"/>' + _dot(12, 16.3, 1.3), _CIRC),
    # ── 위키 분류(CvIcons.category)
    ("person", "인물", "Person", '<circle cx="12" cy="8.5" r="3.7"/><path d="M5 20c.8-3.8 3.6-6 7-6s6.2 2.2 7 6"/>', "M12 4.8a3.7 3.7 0 1 1 0 7.4 3.7 3.7 0 0 1 0-7.4z"),
    ("flag", "국가", "Flag", '<path d="M6 20.5V4M6 5h11.5L15 8.8l2.5 3.8H6"/>', "M6 5h11.5L15 8.8l2.5 3.8H6z"),
    ("shield", "세력", "Shield", f'<path d="{_SHIELD}"/>', _SHIELD),
    ("place", "장소", "Place", f'<path d="{_PIN}"/><circle cx="12" cy="10" r="2.2"/>', _PIN),
    ("pets", "동물", "Pets", '<path d="M12 13.2c-2.8 0-5.5 3.3-5.5 5.4 0 1.3 1 1.9 2.3 1.9 1.2 0 2-.6 3.2-.6s2 .6 3.2.6c1.3 0 2.3-.6 2.3-1.9 0-2.1-2.7-5.4-5.5-5.4z"/>'
     '<ellipse cx="9" cy="6.8" rx="1.6" ry="2"/><ellipse cx="15" cy="6.8" rx="1.6" ry="2"/><ellipse cx="5" cy="11" rx="1.5" ry="1.8"/><ellipse cx="19" cy="11" rx="1.5" ry="1.8"/>',
     "M12 13.2c-2.8 0-5.5 3.3-5.5 5.4 0 1.3 1 1.9 2.3 1.9 1.2 0 2-.6 3.2-.6s2 .6 3.2.6c1.3 0 2.3-.6 2.3-1.9 0-2.1-2.7-5.4-5.5-5.4z"),
    ("diamond", "보석", "Diamond", '<path d="M7 4.5h10l3.5 5L12 20 3.5 9.5zM3.5 9.5h17M9.5 4.5L8 9.5l4 10.5 4-10.5-1.5-5"/>', "M7 4.5h10l3.5 5h-17z"),
    ("label", "기타 분류", "Label", '<path d="M4 6.5h11.5l4.5 5.5-4.5 5.5H4z"/>', "M4 6.5h11.5l4.5 5.5-4.5 5.5H4z"),
    ("category", "분류 · 분류 변경", "Category", '<path d="M12 4l4.5 7.5h-9z"/><circle cx="16.8" cy="16.8" r="3.3"/><path d="M4 13.5h6.5V20H4z"/>', "M12 4l4.5 7.5h-9z"),
    ("account", "프로필 변경", "AccountCircle", f'<path d="{_CIRC}"/><circle cx="12" cy="10" r="3"/><path d="M6.3 18c1.3-2.2 3.3-3.3 5.7-3.3s4.4 1.1 5.7 3.3"/>', _CIRC),
    ("person_add", "인물 넣기", "PersonAdd", '<circle cx="10" cy="8.5" r="3.5"/><path d="M3.5 20c.7-3.5 3.3-5.6 6.5-5.6s5.8 2.1 6.5 5.6M18.5 8v6M15.5 11h6"/>', "M10 5a3.5 3.5 0 1 1 0 7 3.5 3.5 0 0 1 0-7z"),
    ("person_off", "화자 없음", "PersonOff", '<circle cx="12" cy="8.5" r="3.7"/><path d="M5 20c.8-3.8 3.6-6 7-6s6.2 2.2 7 6M4 4l16 16"/>', ""),
    # ── 원고 · 위키 편집
    ("send", "보내기", "Send", '<path d="M4 4.5l16.5 7.5L4 19.5l2.8-7.5z" fill="currentColor"/>', ""),
    ("attach", "첨부", "AttachFile", '<path d="M16.5 7.5v8.5a4.5 4.5 0 0 1-9 0V6.5a3 3 0 0 1 6 0v9a1.5 1.5 0 0 1-3 0V8"/>', ""),
    ("vab", "아래에 삽입", "VerticalAlignBottom", '<path d="M12 4v11M8.5 11.5L12 15l3.5-3.5M5 19.5h14"/>', ""),
    ("pin", "고정", "PushPin", '<path d="M9 4h6l-1 5 3.5 3.5h-11L10 9z"/><path d="M12 12.5V20"/>', "M9 4h6l-1 5 3.5 3.5h-11L10 9z"),
    ("note", "메모", "StickyNote2", '<path d="M4.5 4.5h15v10l-5 5h-10z"/><path d="M14.5 19.5v-5h5"/>', "M4.5 4.5h15v10l-5 5h-10z"),
    ("hub", "노드 · 노드 지도", "Hub", '<circle cx="12" cy="12" r="2.6"/><circle cx="5" cy="5.5" r="1.8"/><circle cx="19" cy="5.5" r="1.8"/><circle cx="12" cy="20" r="1.8"/><path d="M6.3 6.8l3.8 3.4M17.7 6.8l-3.8 3.4M12 14.6v3.6"/>',
     "M12 9.4a2.6 2.6 0 1 1 0 5.2 2.6 2.6 0 0 1 0-5.2z"),
    ("viewlist", "목록으로 보기", "ViewList", '<path d="M4 5.5h3v3H4zM4 10.5h3v3H4zM4 15.5h3v3H4zM9.5 7H20M9.5 12H20M9.5 17H20"/>', ""),
    ("fit", "화면 맞춤", "FitScreen", '<path d="M4 8.5V5h3.5M16.5 5H20v3.5M20 15.5V19h-3.5M7.5 19H4v-3.5"/><path d="M8 9h8v6H8z"/>', "M8 9h8v6H8z"),
    ("chapter", "장", "HistoryEdu", '<path d="M19.5 4.5C13.5 5.5 9 9.5 7 16l-2 4M19.5 4.5c-1 4-3 6.6-6.8 8.7M9 14.8l2.2 2.2"/>', "M19.5 4.5C13.5 5.5 9 9.5 7 16c5-1.3 10.4-5 12.5-11.5z"),
    ("addbox", "블록 넣기", "AddBox", '<path d="M4.5 4.5h15v15h-15z"/><path d="M12 8.5v7M8.5 12h7"/>', "M4.5 4.5h15v15h-15z"),
    ("notes_blk", "글 블록", "Notes", '<path d="M4 7h16M4 11h16M4 15h16M4 19h10"/>', ""),
    ("title", "큰 제목 블록", "Title", '<path d="M5 5.5h14M12 5.5v14"/>', ""),
    ("textf", "작은 제목 블록", "TextFields", '<path d="M3.5 5.5h11M9 5.5V19M14.5 10.5h6M17.5 10.5V19"/>', ""),
    ("public", "링크 블록 · 세계", "Public", f'<path d="{_CIRC}"/><path d="M3.5 12h17M12 3.5c2.4 2.3 3.6 5.1 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.1-3.6-8.5S9.6 5.8 12 3.5z"/>', _CIRC),
    ("sup", "각주", "Superscript", '<path d="M4.5 9l7 10M11.5 9l-7 10"/><path d="M15 5.6a1.9 1.9 0 0 1 3.8.3c0 1.6-3.8 2.5-3.8 4.6h3.8"/>', ""),
    ("swap", "유형 변경", "SwapHoriz", '<path d="M4.5 8.5H19M15.5 5L19 8.5 15.5 12M19.5 15.5H5M8.5 12L5 15.5 8.5 19"/>', ""),
    ("kbhide", "키보드 내리기", "KeyboardHide", '<path d="M3.5 4.5h17v10h-17z"/><path d="M7 8h1M11.5 8h1M16 8h1M7 11.5h10M9 17.5l3 3 3-3"/>', "M3.5 4.5h17v10h-17z"),
    ("rename", "제목 수정", "DriveFileRenameOutline", '<path d="M4.5 17l.8-3.4 8.5-8.5 2.6 2.6-8.5 8.5z"/><path d="M11.5 19.5H20"/>', "M4.5 17l.8-3.4 8.5-8.5 2.6 2.6-8.5 8.5z"),
    # ── 그림 · 색 · 자르기
    ("photos", "사진 고르기 · 이미지 변경", "PhotoLibrary", '<path d="M8 4h12v12H8z"/><path d="M4.5 7.5v12h12M8 13l3-3 3 3 2-2 4 4"/>', "M8 4h12v12H8z"),
    ("crop", "다시 자르기", "Crop", '<path d="M6.5 3v14.5H21M3 6.5h14.5V21"/>', ""),
    ("rot_r", "오른쪽 90도 회전", "RotateRight", '<path d="M18.6 13A7 7 0 1 1 16 6.6"/><path d="M16.5 3v4h4"/>', ""),
    ("rot_l", "왼쪽 90도 회전", "RotateLeft", '<path d="M5.4 13A7 7 0 1 0 8 6.6"/><path d="M7.5 3v4h-4"/>', ""),
    ("palette", "색 · 인물 대표색", "Palette", f'<path d="{_PALETTE}"/>' + _dot(7.6, 11.6, 1.2) + _dot(9.6, 7.8, 1.2) + _dot(14.4, 7.8, 1.2), _PALETTE),
    ("colorize", "색 뽑기", "Colorize", '<path d="M14.6 5.8l3.6 3.6M16.6 3.8a1.9 1.9 0 0 1 2.7 0l.9.9a1.9 1.9 0 0 1 0 2.7l-2.4 2.4-3.6-3.6z"/><path d="M13.2 8.2L5 16.4V19h2.6l8.2-8.2"/>',
     "M16.6 3.8a1.9 1.9 0 0 1 2.7 0l.9.9a1.9 1.9 0 0 1 0 2.7l-2.4 2.4-3.6-3.6z"),
    # ── 표지 아이콘(core/ui PortraitView 141–148)
    ("castle", "표지 · 성", "Castle", '<path d="M4 20.5v-12h3V11h2.5V8.5h5V11H17V8.5h3v12z"/><path d="M10 20.5v-4a2 2 0 0 1 4 0v4"/>', "M4 20.5v-12h3V11h2.5V8.5h5V11H17V8.5h3v12z"),
    ("forest", "표지 · 숲", "Forest", '<path d="M8.5 4l4 6h-2.2l3 5H3.7l3-5H4.5z"/><path d="M8.5 15v5M16 8l3.6 5.4h-1.8l2.4 4.1h-8.4"/><path d="M16 17.5V20"/>', "M8.5 4l4 6h-2.2l3 5H3.7l3-5H4.5z"),
    ("anchor", "표지 · 닻", "Anchor", '<circle cx="12" cy="5.5" r="1.8"/><path d="M12 7.3V20M8 10.5h8M4.5 13.5c0 3.8 3.4 6.5 7.5 6.5s7.5-2.7 7.5-6.5"/>', ""),
    ("sun", "표지 · 해", "WbSunny", '<circle cx="12" cy="12" r="3.8"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>',
     "M12 8.2a3.8 3.8 0 1 1 0 7.6 3.8 3.8 0 0 1 0-7.6z"),
    ("moon", "표지 · 달", "NightsStay", '<path d="M18.5 14.5A7.5 7.5 0 0 1 9.5 5.5a7.5 7.5 0 1 0 9 9z"/>', "M18.5 14.5A7.5 7.5 0 0 1 9.5 5.5a7.5 7.5 0 1 0 9 9z"),
    ("fire", "표지 · 불꽃", "LocalFireDepartment", f'<path d="{_FLAME}"/><path d="M12 20.5c-1.5 0-2.5-1-2.5-2.5 0-1.8 2.5-3 2.5-4.5 1 1 2.5 2.3 2.5 4.5 0 1.5-1 2.5-2.5 2.5z"/>', _FLAME),
    ("music", "표지 · 음표", "MusicNote", '<path d="M9.8 17.5V5.2l9.7-1.6v11.9"/><circle cx="7.5" cy="17.5" r="2.3"/><circle cx="17.2" cy="15.5" r="2.3"/>',
     "M7.5 15.2a2.3 2.3 0 1 1 0 4.6 2.3 2.3 0 0 1 0-4.6zM17.2 13.2a2.3 2.3 0 1 1 0 4.6 2.3 2.3 0 0 1 0-4.6z"),
    ("key", "표지 · 열쇠", "Key", '<circle cx="8" cy="12" r="3.6"/><path d="M11.6 12h8.9M17.5 12v3M20.5 12v2.5"/>', "M8 8.4a3.6 3.6 0 1 1 0 7.2 3.6 3.6 0 0 1 0-7.2z"),
]
ICON_MAP = {k: (n, m, s, p) for k, n, m, s, p in ICONS}
APP_ICON_NAMES = {m for _, _, m, _, _ in ICONS}


def vi(name, size=19, cls=""):
    """이 변형의 아이콘. size = 화면 px(폭 300 틀에서 24dp = 19px)."""
    n, m, body, plate = ICON_MAP[name]
    dp = size / K
    sw = SW[18] if dp < 21 else (SW[24] if dp < 28 else SW[32])
    pl = f'<path class="vf-p-pl" d="{plate}" fill="currentColor" stroke="none"/>' if plate else ""
    c = f"vf-p-i {cls}".strip()
    return (f'<svg class="{c}" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{pl}{body}</svg>')


def vi_dp(name, dp, cls=""):
    """아이콘 구역 — 1:1(dp = px)."""
    n, m, body, plate = ICON_MAP[name]
    pl = f'<path class="vf-p-pl" d="{plate}" fill="currentColor" stroke="none"/>' if plate else ""
    return (f'<svg class="vf-p-i {cls}" aria-hidden="true" width="{dp}" height="{dp}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{SW[dp]}" stroke-linecap="round" stroke-linejoin="round">{pl}{body}</svg>')


for _k in ICON_MAP:
    IC.setdefault("vf_p_" + _k, ICON_MAP[_k][2])


# ═════════════════════════════ CSS ═════════════════════════════
CSS = r"""
/* ═════ 변형 F · 부품(vf-p-) ═════ */
/* 높이 세 단계 — 값은 브리프 3 「F」 그대로. --vfp-surf = 지금 부품 아래 면(라벨 홈 · 잘라낸 글자색용) */
.vf-p-v{--vfp-bg:#16171f;--vfp-h1:#1d1f2c;--vfp-h2:#23263a;--vfp-surf:#191a26;
  --vfp-h1top:rgba(255,255,255,.07);--vfp-h2top:rgba(255,255,255,.10);
  --vfp-h1sh:0 1px 0 rgba(0,0,0,.5),0 2px 6px rgba(0,0,0,.35);
  --vfp-h2sh:0 8px 24px rgba(0,0,0,.55),0 2px 6px rgba(0,0,0,.4);
  --vfp-h1ds:drop-shadow(0 1px 0 rgba(0,0,0,.5)) drop-shadow(0 2px 3px rgba(0,0,0,.35));
  --vfp-h2ds:drop-shadow(0 2px 3px rgba(0,0,0,.4)) drop-shadow(0 8px 12px rgba(0,0,0,.55));
  --vfp-pit:inset 0 1px 2px rgba(0,0,0,.45);--vfp-pitbg:rgba(0,0,0,.18);
  --vfp-t1:#eeeeee;--vfp-t2:#b4b4b4;--vfp-t3:#9a9aa3;--vfp-ln:rgba(238,238,238,.14);--vfp-cb:#8c8c8c;
  --vfp-gold:#C2AE98;--vfp-acc:#C4B8F4;--vfp-onacc:#1b1c2a;--vfp-link:#8FB2F2;--vfp-cur:#283152;--vfp-dg:#F2B8B5;--vfp-ivory:#F4F1EA;
  --vfp-scrim:rgba(0,0,0,.32);--vfp-ipl:.14;
  --v4-t1:var(--vfp-t1);--v4-t2:var(--vfp-t2);--v4-t3:var(--vfp-t3);--v4-pn:var(--vfp-h2);--v4-solid:var(--vfp-h2);--v4-ln:var(--vfp-ln);
  --v4-gold:var(--vfp-gold);--v4-danger:var(--vfp-dg)}
.ph.lt .vf-p-v,.vf-p-v.lt{--vfp-bg:#F4F1EA;--vfp-h1:#FCFCFC;--vfp-h2:#FFFFFF;--vfp-surf:#F4F1EA;
  --vfp-h1top:rgba(255,255,255,.9);--vfp-h2top:rgba(255,255,255,.9);
  --vfp-h1sh:0 1px 2px rgba(0,0,0,.08),0 2px 6px rgba(0,0,0,.06);
  --vfp-h2sh:0 8px 24px rgba(0,0,0,.14),0 2px 6px rgba(0,0,0,.08);
  --vfp-h1ds:drop-shadow(0 1px 1px rgba(0,0,0,.08)) drop-shadow(0 2px 3px rgba(0,0,0,.06));
  --vfp-h2ds:drop-shadow(0 2px 3px rgba(0,0,0,.08)) drop-shadow(0 8px 12px rgba(0,0,0,.14));
  --vfp-pit:inset 0 1px 2px rgba(0,0,0,.10);--vfp-pitbg:rgba(0,0,0,.035);
  --vfp-t1:#202020;--vfp-t2:#646464;--vfp-t3:#6b6b6b;--vfp-ln:rgba(32,32,32,.14);--vfp-cb:#7a7a7a;
  --vfp-gold:#76685A;--vfp-acc:#4B3AA6;--vfp-onacc:#ffffff;--vfp-link:#3A4A8C;--vfp-cur:#ECEEF7;--vfp-dg:#B3261E;
  --vfp-scrim:rgba(0,0,0,.32);--vfp-ipl:.10}
.vf-p-v{font-family:var(--fs);color:var(--vfp-t1)}
.vf-p-v button{background:none;padding:0;margin:0;border:0;font:inherit;color:inherit;outline:none;-webkit-tap-highlight-color:transparent}
.vf-p-v .vf-p-i{display:block;flex:none}
.vf-p-v .vf-p-pl{opacity:var(--vfp-ipl)}
.vf-p-v .vf-p-cut{stroke:var(--vfp-surf)}

/* ── 세 높이 ── */
.vf-p-h1{background:var(--vfp-h1);box-shadow:inset 0 1px 0 var(--vfp-h1top),var(--vfp-h1sh)}
.vf-p-h2{background:var(--vfp-h2);box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h2sh)}
.vf-p-pit{background:var(--vfp-pitbg);box-shadow:var(--vfp-pit)}
.vf-p-h1,.vf-p-h2,.vf-p-tap{transition:transform .1s cubic-bezier(.2,0,0,1),box-shadow .1s cubic-bezier(.2,0,0,1),background-color .1s}
/* 눌림 = 한 단계 내려앉음: h1 → h0(그림자 없음) · h2 → h1, 1px 아래로, 100ms 표준 */
.vf-p-v .vf-p-h1.is-pr,.vf-p-v .vf-p-h1.vf-p-tap:active{transform:translateY(1px);box-shadow:inset 0 1px 0 var(--vfp-h1top),0 0 0 transparent,0 0 0 transparent}
.vf-p-v .vf-p-h2.is-pr,.vf-p-v .vf-p-h2.vf-p-tap:active{transform:translateY(1px);box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h1sh)}
/* h0 부품의 눌림 = 파임(안쪽 그림자) */
.vf-p-v .vf-p-h0.is-pr,.vf-p-v .vf-p-h0.vf-p-tap:active{background:var(--vfp-pitbg);box-shadow:var(--vfp-pit);transform:translateY(1px)}
/* 끌기 = 한 단계 떠오름(h1 → h2) + 앱 그대로 1.5dp 1단 글 테 · 150ms */
.vf-p-v .vf-p-h1.is-lift{background:var(--vfp-h2);box-shadow:inset 0 0 0 1.2px var(--vfp-t1),inset 0 1px 0 var(--vfp-h2top),var(--vfp-h2sh);transform:translateY(-1px);
  transition:transform .15s cubic-bezier(.05,.7,.1,1),box-shadow .15s cubic-bezier(.05,.7,.1,1),background-color .15s}
/* 끔 · 포커스(1단 글색 2dp 고리, 바탕과 2dp 띄움) */
.vf-p-v .is-off{opacity:.38;pointer-events:none}
.vf-p-v .is-fo,.vf-p-v .vf-p-tap:focus-visible{outline:2px solid var(--vfp-t1);outline-offset:2px}

/* ── 견본 판(휴대폰 밖) ── */
.vf-p-fig{margin:0;display:flex;flex-direction:column;gap:10px}
.vf-p-pl2{display:flex;border-radius:6px;overflow:hidden;box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent)}
.vf-p-hf{flex:1 1 0;min-width:0;position:relative;padding:30px 22px 32px;box-sizing:border-box}
.vf-p-hf.vf-p-dk{background:linear-gradient(180deg,#1b1c2a,#16171f);--vfp-surf:#191a26}
.vf-p-hf.vf-p-lt{background:#F4F1EA}
.vf-p-hf>.vf-p-md{position:absolute;right:12px;top:9px;font:400 9px/1 var(--fsr);letter-spacing:.08em;color:var(--vfp-t3)}
.vf-p-cap{font-size:12.5px;line-height:1.5;max-width:100%}
.vf-p-cap>b{display:block;font-size:13.5px;font-weight:600}
.vf-p-cap>span{display:block;color:var(--ink2);margin-top:2px;max-width:1000px}
table.vf-p-spec{border-collapse:collapse;font-size:11.5px;line-height:1.45;margin-top:8px;width:100%}
table.vf-p-spec th,table.vf-p-spec td{border-top:1px solid var(--ln);padding:4px 8px 4px 0;text-align:left;vertical-align:top}
table.vf-p-spec th{font-weight:600;color:var(--ink2);font-size:11px;white-space:nowrap}
table.vf-p-spec td:first-child{white-space:nowrap;font-weight:500}
table.vf-p-spec code{font-size:.92em}
.vf-p-lvt{display:inline-block;font:600 9.5px/1.4 var(--fs);padding:0 5px;border:1px solid currentColor;color:var(--ink2);white-space:nowrap}
.vf-p-tag{display:inline-block;font:500 9px/1.3 var(--fs);padding:1px 5px;border:1px dashed currentColor;color:var(--vfp-t3);margin-left:6px;vertical-align:1px;white-space:nowrap}

/* 상태 격자 */
.vf-p-grid{display:grid;grid-template-columns:54px repeat(var(--c,3),minmax(0,1fr));gap:14px 12px;align-items:center}
.vf-p-grid>.vf-p-rh{font:400 9.5px/1.3 var(--fsr);color:var(--vfp-t3);letter-spacing:.02em}
.vf-p-grid>.vf-p-ch{font:400 9.5px/1.3 var(--fsr);color:var(--vfp-t3);text-align:center}
.vf-p-grid>.vf-p-c{display:flex;justify-content:center;align-items:center;min-height:38px}
.vf-p-stack{display:flex;flex-direction:column;gap:12px}
.vf-p-rowx{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.vf-p-sw{display:flex;flex-direction:column;align-items:center;gap:6px}
.vf-p-sw>i{font:400 9px/1.2 var(--fsr);font-style:normal;color:var(--vfp-t3);white-space:nowrap}
.vf-p-sw.full{align-items:stretch}.vf-p-sw.full>i{text-align:left}
.vf-p-sub{font:400 10px/1.3 var(--fsr);color:var(--vfp-t3);letter-spacing:.04em;margin:6px 0 2px}

/* ⓪ 높이 세 단계 판 */
.vf-p-lv3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px 16px;align-items:start}
.vf-p-lv3>.vf-p-lh{font:400 10px/1.3 var(--fsr);color:var(--vfp-t2);letter-spacing:.04em;display:flex;flex-direction:column;gap:2px}
.vf-p-lv3>.vf-p-lh i{font:400 9px/1.3 var(--fs);font-style:normal;color:var(--vfp-t3)}
.vf-p-tile{height:54px;display:grid;place-items:center;font:400 9.5px/1 var(--fsr);color:var(--vfp-t3)}
.vf-p-tile.h0{box-shadow:inset 0 0 0 1px var(--vfp-ln)}
.vf-p-mini{display:flex;align-items:center;gap:8px;min-height:46px;padding:4px 8px;box-sizing:border-box}
.vf-p-mini .tx{flex:1;min-width:0}
.vf-p-mini .tx b{display:block;font:400 12px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-p-mini .tx i{display:block;font:400 9.5px/1.3 var(--fs);font-style:normal;color:var(--vfp-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-p-cv{flex:none;line-height:0;overflow:hidden;box-shadow:0 0 0 1px var(--vfp-ln)}
.vf-p-cv svg{display:block}
.vf-p-stk{position:relative;height:168px}
.vf-p-stk .a{position:absolute;left:0;top:8px;right:44%;padding:12px 12px}
.vf-p-stk .a p{margin:6px 0 0;font-size:10.5px;line-height:1.55;color:var(--vfp-t2)}
.vf-p-stk .a b{font:400 13px/1.3 var(--fsr)}
.vf-p-stk .b{position:absolute;right:0;top:44px;width:56%;padding:4px}
.vf-p-stk .lb{position:absolute;font:400 9px/1 var(--fsr);color:var(--vfp-t3);letter-spacing:.04em}
.vf-p-strip{display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap}
.vf-p-strip>.vf-p-sw{flex:1 1 0;min-width:0}
.vf-p-strip .vf-p-mini{width:100%}

/* ① 위 막대 — h1 판. 판 안 견본에서는 흐름 배치 */
.vf-p-v .v4-top.vf-p-bar{background:var(--vfp-h1);box-shadow:inset 0 1px 0 var(--vfp-h1top),var(--vfp-h1sh)}
.vf-p-hf .v4-top{position:relative;top:auto;left:auto;right:auto;margin:0 -10px}
.vf-p-v .v4-top .ld{border-radius:50%}
.vf-p-v .v4-top .tt b{font-size:15px}
.vf-p-v .v4-top .vf-p-rt{display:flex;align-items:center;flex:none}
.vf-p-save{display:flex;align-items:center;gap:3px;height:38px;padding:0 6px;font:500 9px/1 var(--fs);color:var(--vfp-t2);white-space:nowrap}
.vf-p-save.is-err{color:var(--vfp-dg)}

/* ② 알약 — v4 육각 알약. 그림자는 잘리지 않는 겉 칸(.vf-p-pw)에. 주 = h1, 보조 · 위험 = h0 */
.vf-p-pw{display:inline-flex;flex:none;transition:filter .1s cubic-bezier(.2,0,0,1),transform .1s cubic-bezier(.2,0,0,1)}
.vf-p-pw.h1{filter:var(--vfp-h1ds)}
.vf-p-pw.h2{filter:var(--vfp-h2ds)}
.vf-p-pw.h1.is-pr,.vf-p-pw.h1:active{filter:none;transform:translateY(1px)}
.vf-p-pw.h2.is-pr,.vf-p-pw.h2:active{filter:var(--vfp-h1ds);transform:translateY(1px)}
.vf-p-v .v4-pill{cursor:pointer;--b:var(--vfp-cb);--f:var(--vfp-surf)}
.vf-p-v .v4-pill.pr{--b:var(--vfp-ivory);--f:var(--vfp-ivory)}
.ph.lt .vf-p-v .v4-pill.pr,.vf-p-v.lt .v4-pill.pr{--b:#202020;--f:#202020}
.vf-p-v .v4-pill>span{transition:box-shadow .1s cubic-bezier(.2,0,0,1),transform .1s}
.vf-p-v .v4-pill.pr>span{box-shadow:inset 0 1px 0 rgba(255,255,255,.6)}
.ph.lt .vf-p-v .v4-pill.pr>span,.vf-p-v.lt .v4-pill.pr>span{box-shadow:inset 0 1px 0 rgba(255,255,255,.14)}
.vf-p-pw.h0.is-pr .v4-pill>span,.vf-p-pw.h0:active .v4-pill>span{background:color-mix(in srgb,#000 18%,var(--f));box-shadow:var(--vfp-pit);transform:translateY(1px)}
.vf-p-v.lt .vf-p-pw.h0.is-pr .v4-pill>span,.ph.lt .vf-p-v .vf-p-pw.h0.is-pr .v4-pill>span,.vf-p-v.lt .vf-p-pw.h0:active .v4-pill>span{background:color-mix(in srgb,#000 4%,var(--f))}
.vf-p-pw{position:relative;--fc:14px;--fc2:12.5px}
.vf-p-pw>.v4-pill{position:relative;z-index:1}
.vf-p-v .vf-p-pw.is-fo{outline:none}
.vf-p-pw.is-fo::before,.vf-p-pw:has(.v4-pill:focus-visible)::before,.vf-p-pw.is-fo::after,.vf-p-pw:has(.v4-pill:focus-visible)::after{content:"";position:absolute;z-index:0}
.vf-p-pw.is-fo::before,.vf-p-pw:has(.v4-pill:focus-visible)::before{inset:-4px -6px;background:var(--vfp-t1);clip-path:polygon(var(--fc) 0,calc(100% - var(--fc)) 0,100% 50%,calc(100% - var(--fc)) 100%,var(--fc) 100%,0 50%)}
.vf-p-pw.is-fo::after,.vf-p-pw:has(.v4-pill:focus-visible)::after{inset:-2px -3px;background:var(--vfp-surf);clip-path:polygon(var(--fc2) 0,calc(100% - var(--fc2)) 0,100% 50%,calc(100% - var(--fc2)) 100%,var(--fc2) 100%,0 50%)}
.vf-p-tt .vf-p-pw{--fc:10.5px;--fc2:9.3px}
.vf-p-v .v4-acts.half>.vf-p-pw{flex:1}.vf-p-v .v4-acts.half>.vf-p-pw>.v4-pill{width:100%}.vf-p-v .v4-acts.half>.vf-p-pw>.v4-pill>span{width:100%;box-sizing:border-box}
.vf-p-pw.is-off{opacity:.38;filter:none;pointer-events:none}
.vf-p-pw.is-off .v4-pill>span::before,.vf-p-pw.is-off .v4-pill>span::after{display:none}
.vf-p-v .v4-pill.dg{--t:var(--vfp-dg)}
/* 글 단추(앱 TextButton — 줄 끝 · 알림 동작) = h0 */
.vf-p-v .vf-p-tb{height:38px;display:inline-flex;align-items:center;gap:2px;padding:0 8px 0 10px;font:500 11px/1 var(--fs);color:var(--vfp-t2);cursor:pointer}
.vf-p-v .vf-p-tb.acc{color:var(--vfp-acc)}

/* ③ 아이콘 단추 = h0, 눌림 = 둥근 파임 */
.vf-p-v .vf-p-ib{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--vfp-t2);flex:none;cursor:pointer}
.vf-p-v .vf-p-ib.t1{color:var(--vfp-t1)}
.vf-p-v .vf-p-ib.on{color:var(--vfp-gold)}
/* 보내기 = h1 보라 원(앱 FilledIconButton) */
.vf-p-send{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--vfp-acc)!important;color:var(--vfp-onacc);flex:none;cursor:pointer}
.vf-p-send.vf-p-h1{box-shadow:inset 0 1px 0 rgba(255,255,255,.35),var(--vfp-h1sh)}
.vf-p-v .vf-p-send.is-pr{box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 0 0 transparent}
.vf-p-send.dis{background:var(--vfp-pitbg)!important;box-shadow:var(--vfp-pit)!important;color:var(--vfp-t2)}.vf-p-send.dis svg{opacity:.6}

/* ④ 떠 있는 단추 = h2 */
.vf-p-v .v4-pill.vf-p-fab{--b:var(--vfp-h2);--f:var(--vfp-h2)}
.vf-p-v .v4-pill.vf-p-fab>span{height:44px;padding:0 24px;box-shadow:inset 0 1px 0 var(--vfp-h2top)}
.vf-p-v .v4-pill.vf-p-fab.pr{--b:var(--vfp-ivory);--f:var(--vfp-ivory)}
.ph.lt .vf-p-v .v4-pill.vf-p-fab.pr,.vf-p-v.lt .v4-pill.vf-p-fab.pr{--b:#202020;--f:#202020}
.vf-p-v .v4-pill.vf-p-fab.pr>span{box-shadow:inset 0 1px 0 rgba(255,255,255,.6)}
.ph.lt .vf-p-v .v4-pill.vf-p-fab:not(.pr),.vf-p-v.lt .v4-pill.vf-p-fab:not(.pr){--b:rgba(32,32,32,.14)}
.vf-p-v .v4-pill.vf-p-fab.sq>span{width:46px;padding:0}
.vf-p-v .v4-pill.vf-p-fab.sq>span::before,.vf-p-v .v4-pill.vf-p-fab.sq>span::after{display:none}

/* ⑤ 분류 칩 — 테는 앱처럼 무채(#8c8c8c / #7a7a7a), 고름 = h1로 떠오름(vf_s1 종류 칸과 같음) */
.vf-p-tt{display:inline-flex;padding:6.5px 0;cursor:pointer}
.vf-p-v .v4-pill.vf-p-chip{clip-path:polygon(8px 0,calc(100% - 8px) 0,100% 50%,calc(100% - 8px) 100%,8px 100%,0 50%);--t:var(--vfp-t2)}
.vf-p-v .v4-pill.vf-p-chip>span{height:23px;padding:0 13px;gap:4px;font:500 11px/1 var(--fs);
  clip-path:polygon(7.6px 0,calc(100% - 7.6px) 0,100% 50%,calc(100% - 7.6px) 100%,7.6px 100%,0 50%)}
.vf-p-v .v4-pill.vf-p-chip>span::before,.vf-p-v .v4-pill.vf-p-chip>span::after{display:none}
.vf-p-v .v4-pill.vf-p-chip em{font-style:normal;color:var(--vfp-t3);font-variant-numeric:tabular-nums}
.vf-p-v .v4-pill.vf-p-chip.on{--b:var(--vfp-cb);--f:var(--vfp-h1);--t:var(--vfp-t1)}
.vf-p-v .v4-pill.vf-p-chip.on>span{box-shadow:inset 0 1px 0 var(--vfp-h1top)}
.vf-p-v .v4-pill.vf-p-chip.on em{color:var(--vfp-t2)}
.vf-p-chips{display:flex;gap:6px;flex-wrap:wrap}

/* ⑥ 고르기 막대 — 홈 = 파임, 고른 칸 = h1 + 금 테(앱도 고른 칸만 1dp 떠 있음) */
.vf-p-seg{display:flex;gap:2px;padding:3px;box-sizing:border-box}
.vf-p-v .vf-p-seg button{flex:1;height:33px;font:500 11px/1 var(--fs);color:var(--vfp-t2);cursor:pointer;position:relative}
.vf-p-v .vf-p-seg button.on{color:var(--vfp-t1);font-weight:600;background:var(--vfp-h1);box-shadow:inset 0 0 0 1px var(--vfp-gold),inset 0 1px 0 var(--vfp-h1top),var(--vfp-h1sh)}
.vf-p-v .vf-p-seg button.on.is-pr,.vf-p-v .vf-p-seg button.on:active{box-shadow:inset 0 0 0 1px var(--vfp-gold),inset 0 1px 0 var(--vfp-h1top);transform:translateY(1px)}
.vf-p-v .vf-p-seg button:not(.on).is-pr,.vf-p-v .vf-p-seg button:not(.on):active{background:var(--vfp-pitbg);box-shadow:var(--vfp-pit)}
.vf-p-seg.is-off{opacity:.38}

/* ⑦ 목록 줄 = h1 · 카드 = h1 */
.vf-p-row{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 6px 4px 10px;box-sizing:border-box;cursor:pointer;color:var(--vfp-t1)}
.vf-p-row+.vf-p-row{margin-top:6px}
.vf-p-row .ico{width:20px;display:grid;place-items:center;color:var(--vfp-t2);flex:none}
.vf-p-row .tx{flex:1;min-width:0;font-size:11.5px;line-height:1.35}
.vf-p-row .tx b{display:block;font:400 12.5px/1.3 var(--fsr);color:var(--vfp-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-p-row .tx i{display:block;font-style:normal;font-size:9.5px;line-height:1.35;color:var(--vfp-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vf-p-row .tx.ss{font-size:12px}
.vf-p-row .end{flex:none;font-size:9.5px;color:var(--vfp-t2)}
.vf-p-v .vf-p-row.is-sel{box-shadow:inset 0 0 0 1px var(--vfp-gold),inset 0 1px 0 var(--vfp-h1top),var(--vfp-h1sh)}
.vf-p-row.dg,.vf-p-row.dg .ico{color:var(--vfp-dg)}
.vf-p-grip{width:28px;align-self:stretch;display:grid;place-items:center;color:var(--vfp-t3);margin-left:-6px;flex:none;cursor:grab;touch-action:none}
.vf-p-card{padding:10px 12px 11px;display:flex;flex-direction:column;gap:3px;cursor:pointer}
.vf-p-card .k{display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--vfp-t3)}
.vf-p-card b{font:400 13.5px/1.35 var(--fsr);color:var(--vfp-t1);display:flex;align-items:center;gap:4px}
.vf-p-card b .vf-p-i{color:var(--vfp-gold)}
.vf-p-card p{margin:0;font-size:11px;line-height:1.55;color:var(--vfp-t2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vf-p-badge{width:25px;height:25px;display:grid;place-items:center;color:var(--vfp-t2);flex:none}
/* 서랍(h2) 안 패널 줄 — 판 없이, 지금 = 남청 띠 + 3dp 막대 */
.vf-p-pn{padding:6px 4px}
.vf-p-pi{display:flex;align-items:center;gap:11px;min-height:38px;padding:0 10px;font-size:12px;color:var(--vfp-t1);cursor:pointer;position:relative}
.vf-p-pi .vf-p-i{color:var(--vfp-t2)}
.vf-p-pi .tr{margin-left:auto;font-size:9.5px;color:var(--vfp-t2)}
.vf-p-pi.now{background:linear-gradient(90deg,var(--vfp-cur) 0%,var(--vfp-cur) 55%,transparent 100%);font-weight:600}
.vf-p-pi.now::before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:3px;background:var(--vfp-link)}
.vf-p-pi.now .vf-p-i{color:var(--vfp-link)}
.vf-p-pi.is-pr{background:var(--vfp-pitbg);box-shadow:var(--vfp-pit)}

/* ⑧ 입력칸 = 파임 + 누르는 칸 테 · 포커스 = 앱 보라 */
.vf-p-in{position:relative;display:flex;align-items:center;min-height:42px;border:1px solid var(--vfp-cb);padding:0 12px;font-size:11.5px;color:var(--vfp-t1);
  background:var(--vfp-pitbg);box-shadow:var(--vfp-pit);box-sizing:border-box;transition:border-color .15s cubic-bezier(.2,0,0,1)}
.vf-p-in+.vf-p-in{margin-top:14px}
.vf-p-in .lb{position:absolute;left:8px;top:-7px;padding:0 4px;font-size:9px;line-height:12px;color:var(--vfp-t2);background:var(--vfp-surf)}
.vf-p-in .ph0{color:var(--vfp-t3)}
.vf-p-in .cur{display:inline-block;width:1.5px;height:14px;background:var(--vfp-acc);margin-right:1px;vertical-align:-3px}
.vf-p-in.on,.vf-p-in:focus-within{border-color:var(--vfp-acc);box-shadow:inset 0 0 0 1px var(--vfp-acc),var(--vfp-pit)}
.vf-p-in.on .lb,.vf-p-in:focus-within .lb{color:var(--vfp-acc)}
.vf-p-in.is-err{border-color:var(--vfp-dg);box-shadow:inset 0 0 0 1px var(--vfp-dg),var(--vfp-pit)}
.vf-p-in.is-err .lb{color:var(--vfp-dg)}
.vf-p-in input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--vfp-t1);caret-color:var(--vfp-acc);padding:0;height:40px}
.vf-p-in input::placeholder{color:var(--vfp-t3)}
.vf-p-in .mono{font-family:ui-monospace,Menlo,monospace;letter-spacing:.04em}
.vf-p-help{font-size:9.5px;line-height:1.4;margin-top:3px;color:var(--vfp-t3)}
.vf-p-help.err{color:var(--vfp-dg)}
/* 찾기 칸 — 양 끝 육각 파임 */
.vf-p-v .v4-pill.vf-p-sf{--b:var(--vfp-cb);--f:var(--vfp-surf);display:block;width:100%;cursor:text}
.vf-p-v .v4-pill.vf-p-sf>span{justify-content:flex-start;gap:8px;height:42px;padding:0 3px 0 16px;font:400 11.5px/1 var(--fs);
  background:linear-gradient(var(--vfp-pitbg),var(--vfp-pitbg)),var(--f);box-shadow:var(--vfp-pit)}
.vf-p-v .v4-pill.vf-p-sf>span::before,.vf-p-v .v4-pill.vf-p-sf>span::after{display:none}
.vf-p-v .v4-pill.vf-p-sf .vf-p-i{color:var(--vfp-t2)}
.vf-p-v .v4-pill.vf-p-sf .ph0{flex:1;color:var(--vfp-t3)}
.vf-p-v .v4-pill.vf-p-sf .vl{flex:1;color:var(--vfp-t1)}
.vf-p-v .v4-pill.vf-p-sf input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--vfp-t1);caret-color:var(--vfp-acc);padding:0}
.vf-p-v .v4-pill.vf-p-sf input::placeholder{color:var(--vfp-t3)}
.vf-p-v .v4-pill.vf-p-sf.on,.vf-p-v .v4-pill.vf-p-sf:focus-within{--b:var(--vfp-acc);padding:2px}
.vf-p-v .v4-pill.vf-p-sf.on>span,.vf-p-v .v4-pill.vf-p-sf:focus-within>span{height:40px}

/* ⑨ 스위치(먹) — 홈 = 파임 육각, 손잡이 = h1 마름모 / 체크 · 분류 라디오 = 앱 보라 / 설정 라디오 = 먹 */
.vf-p-swc{position:relative;width:42px;height:25px;flex:none;cursor:pointer;display:block}
.vf-p-swc .tr{position:absolute;inset:0;background:var(--vfp-cb);clip-path:polygon(7px 0,calc(100% - 7px) 0,100% 50%,calc(100% - 7px) 100%,7px 100%,0 50%);transition:background-color .15s}
.vf-p-swc .tr::before{content:"";position:absolute;inset:1px;background:linear-gradient(var(--vfp-pitbg),var(--vfp-pitbg)),var(--vfp-surf);box-shadow:var(--vfp-pit);
  clip-path:polygon(6.6px 0,calc(100% - 6.6px) 0,100% 50%,calc(100% - 6.6px) 100%,6.6px 100%,0 50%);transition:background .15s}
.vf-p-swc .th{position:absolute;top:50%;left:7px;width:10px;height:10px;margin-top:-5px;box-sizing:border-box;border:1.5px solid var(--vfp-t2);transform:rotate(45deg);
  transition:left .15s cubic-bezier(.2,0,0,1),background-color .15s,border-color .15s,box-shadow .15s,width .15s,height .15s,margin .15s}
.vf-p-swc.on .tr{background:var(--vfp-t1)}
.vf-p-swc.on .tr::before{background:var(--vfp-t1);box-shadow:none}
.vf-p-swc.on .th{left:22px;width:13px;height:13px;margin-top:-6.5px;border:0;background:var(--vfp-h1);box-shadow:inset 0 1px 0 var(--vfp-h1top),var(--vfp-h1sh)}
.vf-p-swc.is-pr .th,.vf-p-swc:active .th{box-shadow:none;transform:rotate(45deg) translate(.7px,.7px)}
.vf-p-chk{width:15px;height:15px;border:1.6px solid var(--vfp-cb);box-sizing:border-box;display:grid;place-items:center;flex:none;transition:background-color .15s,border-color .15s}
.vf-p-chk svg{width:11px;height:11px;stroke:var(--vfp-onacc);stroke-width:2;fill:none;stroke-dasharray:16;stroke-dashoffset:16;transition:stroke-dashoffset .15s cubic-bezier(.2,0,0,1)}
.vf-p-v .on>.vf-p-chk,.vf-p-v .vf-p-chk.on{border-color:var(--vfp-acc);background:var(--vfp-acc)}
.vf-p-v .on>.vf-p-chk svg,.vf-p-v .vf-p-chk.on svg{stroke-dashoffset:0}
.vf-p-rad{width:16px;height:16px;border-radius:50%;border:1.6px solid var(--vfp-cb);box-sizing:border-box;display:grid;place-items:center;flex:none;transition:border-color .15s}
.vf-p-rad::after{content:"";width:7px;height:7px;border-radius:50%;background:var(--vfp-rc,var(--vfp-t1));transform:scale(0);transition:transform .15s cubic-bezier(.2,0,0,1)}
.vf-p-rad.acc{--vfp-rc:var(--vfp-acc)}
.vf-p-v .on>.vf-p-rad,.vf-p-v .vf-p-rad.on{border-color:var(--vfp-rc,var(--vfp-t1))}
.vf-p-v .on>.vf-p-rad::after,.vf-p-v .vf-p-rad.on::after{transform:scale(1)}
.vf-p-ctl{width:38px;height:38px;display:grid;place-items:center;border-radius:50%;flex:none;cursor:pointer}
.vf-p-set{display:flex;align-items:center;gap:10px;min-height:44px;padding:4px 10px;cursor:pointer}
.vf-p-set+.vf-p-set{border-top:1px solid var(--vfp-ln)}
.vf-p-set .tx{flex:1;min-width:0;font-size:12px;color:var(--vfp-t1);line-height:1.35}
.vf-p-set .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--vfp-t3);margin-top:1px}
.vf-p-grp{padding:2px 0}

/* ⑩ 진행 · 빈 화면 · 그 밖 */
.vf-p-spin{width:30px;height:30px;flex:none;color:var(--vfp-t1)}
.vf-p-spin svg{width:100%;height:100%;animation:vf-p-rot 1.1s linear infinite}
.vf-p-spin.st svg{animation:none}
@keyframes vf-p-rot{to{transform:rotate(360deg)}}
.vf-p-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:6px 18px}
.vf-p-empty b{font:400 16px/1.35 var(--fsr);color:var(--vfp-t1)}
.vf-p-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--vfp-t2)}
.vf-p-av{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font:400 12px/1 var(--fsr);color:var(--vfp-t1);background:var(--vfp-h1);
  box-shadow:inset 0 0 0 1px var(--vfp-ln),var(--vfp-h1sh);flex:none}
.vf-p-av.on{box-shadow:inset 0 0 0 2px var(--vfp-t1),var(--vfp-h1sh)}
.vf-p-por{width:30px;height:30px;border-radius:50%;flex:none;box-shadow:inset 0 0 0 1.6px #9a8bd8,var(--vfp-h1sh);background:linear-gradient(160deg,#3b3550,#1f1d2a);display:grid;place-items:center;font:400 12px/1 var(--fsr);color:#eeeeee}
.vf-p-por.on{box-shadow:inset 0 0 0 1.6px #9a8bd8,0 0 0 2.4px var(--vfp-surf),0 0 0 4px var(--vfp-acc),var(--vfp-h1sh)}
.vf-p-sl{font:500 11px/1.3 var(--fs);color:var(--vfp-t2)}
.vf-p-hl{height:1px;background:var(--vfp-ln)}
.vf-p-slider{position:relative;height:38px;display:flex;align-items:center}
.vf-p-slider .tk{position:absolute;left:0;right:0;height:4px;background:color-mix(in srgb,var(--vfp-cb) 45%,transparent);box-shadow:var(--vfp-pit)}
.vf-p-slider .ac{position:absolute;left:0;height:4px;background:var(--vfp-t1)}
.vf-p-slider .th{position:absolute;width:13px;height:13px;margin-left:-6.5px;background:var(--vfp-h1);transform:rotate(45deg);box-shadow:inset 0 0 0 1.5px var(--vfp-t1),var(--vfp-h1sh)}
.vf-p-slider .th.is-pr{background:var(--vfp-h2);box-shadow:inset 0 0 0 1.5px var(--vfp-t1),var(--vfp-h2sh)}
.vf-p-link{color:var(--vfp-link);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vf-p-v .v4-num{font-size:34px;color:var(--vfp-gold)}
.vf-p-cnt{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--vfp-t2)}
.vf-p-cnt .v4-num{font-size:26px;margin-right:6px}
.vf-p-v .v4-dia li{color:var(--vfp-t1)}
.vf-p-v .v4-dia li::before{background:var(--vfp-t2)}
.vf-p-v .v4-slot{border-color:var(--vfp-cb);color:var(--vfp-t2);background:var(--vfp-pitbg);box-shadow:var(--vfp-pit)}
.vf-p-v .v4-band{color:var(--vfp-t1)}

/* ⑪ 알림(괘선 사이) = h2 · 동작 = 앱 보라 글 단추 */
.vf-p-v .v4-toast{background:var(--vfp-h2);box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h2sh);padding:8px 4px 8px 16px;min-height:52px;box-sizing:border-box}
.vf-p-v .v4-toast.static{left:auto;right:auto}
.vf-p-v .v4-toast .rl{transform-origin:50% 50%;left:8px;right:8px}
.vf-p-v .v4-toast .rl.t{top:6px}.vf-p-v .v4-toast .rl.b{bottom:6px}
.vf-p-v .v4-toast b{font:400 11.5px/1.35 var(--fs)}

/* ── 휴대폰 안 ── */
.vf-p-ph .ph.dk .scr::before{content:"";position:absolute;left:0;right:0;top:0;height:95px;z-index:3;pointer-events:none;
  background:radial-gradient(70% 100% at 50% 0%,rgba(143,178,242,.06),rgba(143,178,242,0) 100%)}
.vf-p-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:10px 13px 0;overflow:hidden}
.vf-p-v .v4-top{z-index:2}
.vf-p-dim{position:absolute;inset:0;background:var(--vfp-scrim);z-index:4}
.vf-p-v .v4-pn{border:0;background:var(--vfp-h2);box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h2sh)}
.vf-p-mn{width:188px;padding:4px 0;transform-origin:top right}
.vf-p-mn .vf-p-mi{display:flex;align-items:center;gap:10px;min-height:38px;padding:0 12px;font-size:11.5px;color:var(--vfp-t1);cursor:pointer}
.vf-p-mn .vf-p-mi .vf-p-i{color:var(--vfp-t2)}
.vf-p-mn .vf-p-mi.is-pr,.vf-p-mn .vf-p-mi:active{background:var(--vfp-pitbg);box-shadow:var(--vfp-pit)}
.vf-p-mn hr{border:0;height:1px;background:var(--vfp-ln);margin:3px 0}
.vf-p-live .vf-p-mn{display:none}
.vf-p-live .vf-p-mn.on{display:block}
.vf-p-sheet{border-radius:0}
.vf-p-sheet .hdl{display:block;width:32px;height:3px;background:var(--vfp-cb);opacity:.6;margin:0 auto 12px}
.vf-p-dlgw{position:absolute;inset:0;z-index:5;display:flex;align-items:center;padding:0 20px;pointer-events:none}
.vf-p-dlgw .v4-pn.v4-dlg{position:relative;left:auto;right:auto;width:100%;pointer-events:auto}
.vf-p-dlgw .v4-band{font-size:15px;line-height:1.55}
.vf-p-pchip{display:flex;align-items:center;gap:8px;margin-top:12px;padding:6px 8px;font:400 12px var(--fsr)}

/* ── 움직임(브리프 3 F 토큰) ── */
/* vf.rise 떠오름 = scale .98 → 1 + 그림자 h1 → h2, 300 강조 감속 · vf.sink 가라앉음 = 200 강조 가속 */
@keyframes vf-p-rise{from{transform:scale(.98);opacity:0;box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h1sh)}to{transform:none;opacity:1;box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h2sh)}}
@keyframes vf-p-sink{from{transform:none;opacity:1;box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h2sh)}to{transform:scale(.98);opacity:0;box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h1sh)}}
@keyframes vf-p-sheetup{from{transform:translateY(100%);box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h1sh)}to{transform:none;box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h2sh)}}
@keyframes vf-p-sheetdn{from{transform:none}to{transform:translateY(100%)}}
@keyframes vf-p-band{from{background-size:0% 72%}to{background-size:100% 72%}}
@keyframes vf-p-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes vf-p-fade{from{opacity:0}to{opacity:1}}
@keyframes vf-p-fadeo{from{opacity:1}to{opacity:0}}
.vf-p-go .v4-dlg{animation:vf-p-rise .3s cubic-bezier(.05,.7,.1,1) both}
.vf-p-go .vf-p-dim{animation:vf-p-fade .2s cubic-bezier(.2,0,0,1) both}
.vf-p-go .v4-sheet{animation:vf-p-sheetup .45s cubic-bezier(.05,.7,.1,1) both}
.vf-p-go .v4-band{animation:vf-p-band .45s cubic-bezier(.05,.7,.1,1) .15s both}
.vf-p-out .v4-dlg{animation:vf-p-sink .15s cubic-bezier(.3,0,.8,.15) both}
.vf-p-out .v4-sheet{animation:vf-p-sheetdn .3s cubic-bezier(.3,0,.8,.15) both}
.vf-p-out .vf-p-dim{animation:vf-p-fadeo .15s cubic-bezier(.2,0,0,1) both}
.vf-p-mn.on.anim{animation:vf-p-rise .15s cubic-bezier(.05,.7,.1,1) both}
.vf-p-tgo .v4-toast{animation:vf-p-rise .3s cubic-bezier(.05,.7,.1,1) both}
.vf-p-tgo .v4-toast .rl{animation:vf-p-rule .3s cubic-bezier(.2,0,0,1) .1s both}
.vf-p-v .v4-toast.off{animation:vf-p-sink .2s cubic-bezier(.3,0,.8,.15) both}
.vf-p-v .vf-p-row.drop{transition:transform .2s cubic-bezier(.3,0,.8,.15),box-shadow .2s cubic-bezier(.3,0,.8,.15),background-color .2s}

/* 동작 줄이기 — 즉시 또는 투명도 150 · 그림자 바뀜 없음 */
.vf-p-rm .vf-p-v *,.vf-p-rm .vf-p-v *::before,.vf-p-rm .vf-p-v *::after,.vf-p-rm .vf-p-pw{transition-duration:1ms!important}
.vf-p-rm .vf-p-go .v4-dlg,.vf-p-rm .vf-p-go .v4-sheet,.vf-p-rm .vf-p-mn.on.anim,.vf-p-rm .vf-p-tgo .v4-toast{animation:vf-p-fade .15s linear both!important}
.vf-p-rm .vf-p-out .v4-dlg,.vf-p-rm .vf-p-out .v4-sheet,.vf-p-rm .vf-p-v .v4-toast.off{animation:vf-p-fadeo .15s linear both!important}
.vf-p-rm .vf-p-go .v4-band,.vf-p-rm .vf-p-tgo .v4-toast .rl{animation:none!important}
.vf-p-rm .vf-p-spin svg{animation:none}
.vf-p-rm .vf-p-v .is-pr,.vf-p-rm .vf-p-v :active{transform:none!important}
body.rm .vf-p-v *,body.rm .vf-p-v *::before,body.rm .vf-p-v *::after,body.rm .vf-p-pw{transition-duration:1ms!important}
body.rm .vf-p-go .v4-dlg,body.rm .vf-p-go .v4-sheet,body.rm .vf-p-mn.on.anim,body.rm .vf-p-tgo .v4-toast{animation:vf-p-fade .15s linear both!important}
body.rm .vf-p-go .v4-band,body.rm .vf-p-tgo .v4-toast .rl,body.rm .vf-p-spin svg{animation:none!important}
@media (prefers-reduced-motion:reduce){
  .vf-p-v *,.vf-p-v *::before,.vf-p-v *::after,.vf-p-pw{transition-duration:1ms!important}
  .vf-p-go .v4-dlg,.vf-p-go .v4-sheet,.vf-p-mn.on.anim,.vf-p-tgo .v4-toast{animation:vf-p-fade .15s linear both!important}
  .vf-p-out .v4-dlg,.vf-p-out .v4-sheet,.vf-p-v .v4-toast.off{animation:vf-p-fadeo .15s linear both!important}
  .vf-p-go .v4-band,.vf-p-tgo .v4-toast .rl,.vf-p-spin svg{animation:none!important}
}

/* 조작 줄(페이지 쪽) */
.vf-p-ctlbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:12.5px;margin:4px 0 0}
.vf-p-ctlbar button{font:inherit;font-size:12px;border:1px solid var(--ln);background:transparent;color:var(--ink);border-radius:14px;padding:3px 12px;cursor:pointer}
.vf-p-ctlbar label{display:flex;gap:6px;align-items:center;color:var(--ink2)}

/* ═════ 아이콘 구역 ═════ */
.vf-p-icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:12px;padding:16px;background:linear-gradient(180deg,#1b1c2a,#16171f)}
.vf-p-icg.lt{background:#F4F1EA}
.vf-p-icc{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}
.vf-p-icc .pr2{display:flex;gap:8px}
.vf-p-icc .pr2>span{width:44px;height:44px;display:grid;place-items:center;color:var(--vfp-t1)}
.vf-p-icc .pr2>span.h1{background:var(--vfp-h1);box-shadow:inset 0 1px 0 var(--vfp-h1top),var(--vfp-h1sh);--vfp-surf:var(--vfp-h1)}
.vf-p-icc .pr2>span.h2{background:var(--vfp-h2);box-shadow:inset 0 1px 0 var(--vfp-h2top),var(--vfp-h2sh);--vfp-surf:var(--vfp-h2)}
.vf-p-icc b{font:500 10.5px/1.3 var(--fs);color:var(--vfp-t1)}
.vf-p-icc code{font:400 9px/1.2 ui-monospace,Menlo,monospace;color:var(--vfp-t3);background:none;padding:0}
.vf-p-szr{display:grid;grid-template-columns:76px repeat(8,1fr);gap:10px 6px;align-items:center;justify-items:center}
.vf-p-szr>.vf-p-rh{justify-self:start;font:400 9.5px/1.3 var(--fsr);color:var(--vfp-t3)}
.vf-p-szr .vf-p-i{color:var(--vfp-t1)}
.vf-p-ist{display:flex;gap:18px;flex-wrap:wrap}
.vf-p-ist .vf-p-i.t2{color:var(--vfp-t2)}.vf-p-ist .vf-p-i.t1{color:var(--vfp-t1)}.vf-p-ist .vf-p-i.gd{color:var(--vfp-gold)}
.vf-p-ist .vf-p-i.dg{color:var(--vfp-dg)}.vf-p-ist .vf-p-i.ac{color:var(--vfp-acc)}.vf-p-ist .vf-p-i.lk{color:var(--vfp-link)}.vf-p-ist .vf-p-i.off{color:var(--vfp-t2);opacity:.38}
.vf-p-cmp{display:flex;gap:22px;align-items:center}
.vf-p-cmp>div{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:9.5px;color:var(--vfp-t3);white-space:nowrap;flex:none}
.vf-p-cmp svg{color:var(--vfp-t1)}

/* ═════ 토큰 구역 ═════ */
table.vf-p-tk{border-collapse:collapse;width:100%;font-size:12px;line-height:1.45}
table.vf-p-tk th,table.vf-p-tk td{border-top:1px solid var(--ln);padding:6px 10px 6px 0;text-align:left;vertical-align:middle}
table.vf-p-tk th{font-size:11px;color:var(--ink2);font-weight:600}
table.vf-p-tk td.smp{background:linear-gradient(180deg,#1b1c2a,#16171f);color:#eeeeee;padding:8px 12px;min-width:230px}
table.vf-p-tk td.smp.lt{background:#F4F1EA;color:#202020}
table.vf-p-tk td.lvs{padding:14px 16px;min-width:120px}
table.vf-p-tk code{font-size:.9em}
.vf-p-spb{display:flex;align-items:center;gap:10px}
.vf-p-spb i{display:block;height:10px;background:#3A4A8C;flex:none}
.vf-p-rd{display:block;width:46px;height:30px;border:1px solid #9a9aa3;box-sizing:border-box}
.vf-p-sw2{display:inline-block;width:16px;height:16px;vertical-align:-3px;margin-right:6px;box-shadow:inset 0 0 0 1px rgba(127,127,127,.4)}
.vf-p-ok{color:var(--ink)}.vf-p-ng{color:var(--cr);font-weight:600}
.vf-p-mv{display:flex;gap:10px;align-items:center}
.vf-p-mv .box{width:54px;height:34px}
"""


# ═════════════════════════════ 조각 함수 ═════════════════════════════
def pb(label, kind="", icon=None, st="", lv=None, attrs=""):
    """알약. kind: pr(주 · 아이보리 · h1) · ""(보조 · h0) · dg(위험 · h0). st: is-pr · is-fo · is-off."""
    lv = lv or ("h1" if kind == "pr" else "h0")
    i = vi(icon, 15) if icon else ""
    c = " ".join(x for x in ("v4-pill", kind) if x)
    w = " ".join(x for x in ("vf-p-pw", lv, st) if x)
    return f'<span class="{w}" {attrs}><button class="{c}"><span>{i}{label}</span></button></span>'


def ib(icon, st="", label="", cls="", attrs=""):
    c = " ".join(x for x in ("vf-p-ib vf-p-h0 vf-p-tap", st, cls) if x)
    return f'<button class="{c}" aria-label="{label}" {attrs}>{vi(icon, 19)}</button>'


def save(state):
    ic_, lb, c = {"ok": ("cloud", "저장됨", ""), "ing": ("sync", "저장 중", ""), "err": ("error", "저장 실패", " is-err")}[state]
    return f'<span class="vf-p-save{c}">{vi(ic_, 13)}{lb}</span>'


def tbar(title, small="", lead="menu", right="", lead_st=""):
    ld = f'<span class="ld vf-p-ib vf-p-h0 vf-p-tap t1 {lead_st}" role="button" tabindex="0">{vi(lead, 19)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    return f'<div class="v4-top vf-p-bar">{ld}<span class="tt">{sm}<b>{title}</b></span><span class="vf-p-rt">{right}</span></div>'


def sw(inner, label, full=False):
    return f'<div class="vf-p-sw{" full" if full else ""}">{inner}<i>{label}</i></div>'


def lvt(x):
    return f'<span class="vf-p-lvt">{x}</span>'


def spec(rows):
    h = "<tr><th>항목</th><th>값 (dp · sp)</th><th>300 틀 px</th><th>색 · 토큰</th><th>높이 · 그림자</th><th>앱 파일:줄</th></tr>"
    return '<table class="vf-p-spec">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


def plate(title, body, rows=None, desc="", w=1100, live=True):
    dk, lt = body(True), body(False)
    lv = " vf-p-live" if live else ""
    sp = spec(rows) if rows else ""
    return (f'<figure class="vf-p-fig{lv}" style="width:{w}px;max-width:100%"><div class="vf-p-pl2">'
            f'<div class="vf-p-hf vf-p-dk v4-v vf-p-v"><span class="vf-p-md">어둡게 · 남흑</span>{dk}</div>'
            f'<div class="vf-p-hf vf-p-lt v4-v lt vf-p-v"><span class="vf-p-md">밝게 · 아이보리</span>{lt}</div></div>'
            f'<figcaption class="vf-p-cap"><b>{title}</b>{f"<span>{desc}</span>" if desc else ""}{sp}</figcaption></figure>')


def grid(cols, rows, c=None):
    n = c or len(cols)
    h = '<span></span>' + "".join(f'<span class="vf-p-ch">{x}</span>' for x in cols)
    b = "".join(f'<span class="vf-p-rh">{r}</span>' + "".join(f'<span class="vf-p-c">{x}</span>' for x in xs) for r, xs in rows)
    return f'<div class="vf-p-grid" style="--c:{n}">{h}{b}</div>'


def cover(k, w=27, h=37):
    return f'<span class="vf-p-cv" style="width:{w}px;height:{h}px">{art(k, w, h)}</span>'


H1 = f'{lvt("h1")} 면 <code>#1d1f2c</code> / <code>#FCFCFC</code> · 윗선 1dp .07 / .9 · 그림자 h1'
H2 = f'{lvt("h2")} 면 <code>#23263a</code> / <code>#FFFFFF</code> · 윗선 1dp .10 · 그림자 h2'
H0 = f'{lvt("h0")} 면 없음 · 그림자 없음'
PIT = f'{lvt("파임")} 면 rgba(0,0,0,.18) / .035 + 안쪽 0 1 2 .45 / .10'


# ═════════════════════════════ ⓪ 높이 세 단계 ═════════════════════════════
def p_levels():
    def mini(cls, k="palace", t="은빛 궁전의 밤", s="오늘 9:41", extra=""):
        return (f'<div class="vf-p-mini {cls}"{extra}>{cover(k, 22, 30)}<span class="tx"><b>{t}</b><i>{s}</i></span></div>')

    def b(dark):
        head = ('<div class="vf-p-lh">h0 바닥<i>바탕 그대로 · 그림자 없음</i></div>'
                '<div class="vf-p-lh">h1 판<i>목록 행 · 카드 · 위 막대</i></div>'
                '<div class="vf-p-lh">h2 떠 있음<i>시트 · 메뉴 · 확인 창 · 떠 있는 단추 · 알림</i></div>')
        same = mini("") + mini("vf-p-h1") + mini("vf-p-h2")
        tiles = '<div class="vf-p-tile h0">면 없음</div><div class="vf-p-tile vf-p-h1">h1</div><div class="vf-p-tile vf-p-h2">h2</div>'
        stack = ('<div class="vf-p-sub" style="margin-top:22px">겹쳐 놓으면 — 바닥 위 카드(h1), 그 위 메뉴(h2)</div><div class="vf-p-stk">'
                 '<div class="a vf-p-h1"><b>동쪽 회랑의 편지</b><p>왕궁 연회 다음 날, 식기장 열쇠가 사라졌다. 집사는 마지막으로 본 사람을 기억하지 못한다.</p></div>'
                 '<div class="b vf-p-h2 vf-p-mn" style="display:block">'
                 f'<div class="vf-p-mi">{vi("up", 17)}앞으로 옮기기</div><div class="vf-p-mi">{vi("down", 17)}뒤로 옮기기</div>'
                 f'<div class="vf-p-mi">{vi("library", 17)}서재에서 보기</div></div></div>')
        st = ('<div class="vf-p-sub" style="margin-top:14px">상태로 옮겨 가기 — 눌림은 한 단계 아래, 끌기는 한 단계 위</div><div class="vf-p-strip">'
              + sw(mini("vf-p-h1"), "h1 기본")
              + sw(mini("vf-p-h1 is-pr"), "눌림 → h0 · 1px 아래")
              + sw(mini("vf-p-h1 is-lift"), "끌기 → h2 + 테")
              + sw(mini("vf-p-h0 is-pr", extra=' style="padding-left:8px"'), "h0 눌림 → 파임")
              + '</div>')
        return f'<div class="vf-p-lv3">{head}{same}{tiles}</div>{stack}{st}'

    rows = [
        ("h0 바닥", "—", "—", "어둡게 #1b1c2a → #16171f(위 → 아래) / 밝게 #F4F1EA", H0,
         "화면 바탕 · 글 · 아이콘 단추 · 보조 알약 · 구분선 · 서랍 안 줄"),
        ("h1 판", "윗선 1dp", "1", "면 #1d1f2c / #FCFCFC · 윗선 rgba(255,255,255,.07) / .9",
         "<code>0 1 0 rgba(0,0,0,.5), 0 2 6 rgba(0,0,0,.35)</code> / <code>0 1 2 rgba(0,0,0,.08), 0 2 6 rgba(0,0,0,.06)</code>",
         "앱도 이 자리에 1dp: CvCard Components.kt 262 · 고른 칸 Segmented.kt 75"),
        ("h2 떠 있음", "윗선 1dp", "1", "면 #23263a / #FFFFFF · 윗선 rgba(255,255,255,.10)",
         "<code>0 8 24 rgba(0,0,0,.55), 0 2 6 rgba(0,0,0,.4)</code> / <code>0 8 24 rgba(0,0,0,.14), 0 2 6 rgba(0,0,0,.08)</code>",
         "앱: CvFab 2–3dp Components.kt 167 · 끌기 6dp HomeArrange.kt 318 · 메뉴 Overlays.kt 226"),
        ("파임 <span class='vf-p-tag'>새 값</span>", "—", "—", "면 rgba(0,0,0,.18) / rgba(0,0,0,.035)",
         "<code>inset 0 1 2 rgba(0,0,0,.45)</code> / <code>.10</code>", "h0 부품의 눌림 · 입력칸 · 고르기 막대 홈 · 스위치 홈 — 브리프에 없는 값"),
        ("눌림", "1dp 아래", "1", "—", "한 단계 아래(h2 → h1 · h1 → h0 · h0 → 파임), vf.press 100ms 표준", "—"),
        ("끌기", "1dp 위", "1", "+ 1.5dp 1단 글 테(앱 그대로)", "h1 → h2, vf.lift 150ms 강조 감속 · 놓으면 vf.sink 200 강조 가속", "HomeArrange.kt 318–321"),
        ("Compose로 옮길 때", "—", "—", "—", "<code>Modifier.dropShadow(shape, Shadow(…))</code> 두 번(그림자 두 겹) · 파임은 <code>innerShadow</code>. 육각 알약은 같은 <code>GenericShape</code>를 그림자 모양으로",
         "앱 Compose BOM 2026.12 — dropShadow · innerShadow 있음(Compose 1.9+)"),
    ]
    return plate("⓪ 높이 세 단계 — 같은 부품을 h0 · h1 · h2로", b, rows,
                 "이 변형의 핵심. 모든 부품은 셋 중 하나에 놓인다: 바닥(h0) · 판(h1) · 떠 있음(h2). 갈리는 수단은 면 밝기 · 1dp 윗선 · 그림자 두 겹 — 광택 · 유리 흐림 없이. "
                 "밝게에서는 면이 #FCFCFC / #FFFFFF로 바탕 #F4F1EA와 거의 같아 <b>그림자만으로</b> 갈린다(아래 판 오른쪽에서 확인 — 정해 주실 것 1). "
                 "눌림은 한 단계 내려앉고(그림자가 줄며 1px 아래로), 끌면 한 단계 떠오른다.", w=1180)


# ═════════════════════════════ ① 위 막대 ═════════════════════════════
def p_topbar():
    def b(dark):
        return ('<div class="vf-p-stack">'
                + '<div class="vf-p-sub">서재 · ≡ + 2단 머리 + 파일 열기</div>'
                + tbar("서재", "CIVILIGHT", "menu", ib("fileopen", label="파일 열기"))
                + '<div class="vf-p-sub">원고 · 저장 상태 셋(≡ 눌림)</div>'
                + tbar("원고", "은빛 궁전의 밤", "menu", save("ok"))
                + tbar("원고", "은빛 궁전의 밤", "menu", save("ing"), lead_st="is-pr")
                + tbar("원고", "은빛 궁전의 밤", "menu", save("err"))
                + '<div class="vf-p-sub">하위 화면 · ← (포커스)</div>'
                + tbar("화면 효과", "설정", "back", "", lead_st="is-fo")
                + '</div>')
    rows = [
        ("높이", "64dp", px(64), "면 h1", H1 + " — 아래 가장자리에만 보임", "Components.kt 120–145(heightIn 64)"),
        ("앞 칸 ≡ · ←", "48dp 칸 · 그림 24dp", f"{px(48)} · {px(24)}", "1단 글 #eeeeee / #202020", H0 + " · 눌림 = 둥근 파임", "Components.kt 148–155"),
        ("앞 칸 뒤 세로 선", "1dp × 28dp", "1 · 22", "<code>--vfp-ln</code> rgba(238,238,238,.14) / rgba(32,32,32,.14)", "—", "4판 2단 머리"),
        ("2단 머리 위 · 아래", "11.5sp 명조 · 19sp 명조 400", "9 · 15", "3단 글 #9a9aa3 / #6b6b6b · 1단 글", "—", "앱 subtitle bodySmall · title titleLarge(Components.kt 137–138)"),
        ("저장 상태", "16dp 그림 + 4dp + 11.5sp 500", "13 · 9", "2단 글 · 실패 = #F2B8B5 / #B3261E", "—", "Components.kt 312–323"),
        ("무대 빛", "위 가장자리 120dp", "95", "라디얼 rgba(143,178,242,.06) — 어둡게만, 움직이지 않음", "판 위에도 덮임(빛은 물건 위에 떨어진다)", "브리프 3 F"),
    ]
    return plate("① 위 막대 · 저장 상태 — 앱 CvTopBar · SaveStatus", b, rows,
                 "자리 · 순서 · 글은 앱 그대로. 위 막대는 h1 판 — 목록이 그 아래로 지나가면 막대의 그림자가 경계가 된다(지금 앱은 같은 색 면). "
                 "「저장 중」 그림은 돌리지 않는다(늘 도는 장식 금지).")


# ═════════════════════════════ ② 알약 ═════════════════════════════
def p_buttons():
    def b(dark):
        kinds = [("만들기", "pr"), ("취소", ""), ("영구 삭제", "dg")]
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림"), ("is-fo", "포커스"), ("is-off", "끔")):
            rows.append((nm, [pb(l, k, st=st) for l, k in kinds]))
        rows.append(("그림 포함", [pb("이어 쓰기", "pr", icon="chapter"), pb("파일 열기", icon="fileopen"), pb("삭제", "dg", icon="delete")]))
        g = grid(["주 · 아이보리 · h1", "보조 · h0", "위험 · h0 + 붉은 글"], rows)
        tb = ('<div class="vf-p-sub" style="margin-top:16px">글 단추(줄 끝 · 알림 동작) = h0</div><div class="vf-p-rowx">'
              + sw(f'<button class="vf-p-tb vf-p-h0 vf-p-tap">보관 1{vi("chev_r", 13)}</button>', "기본")
              + sw(f'<button class="vf-p-tb vf-p-h0 vf-p-tap is-pr">보관 1{vi("chev_r", 13)}</button>', "눌림 = 파임")
              + sw('<button class="vf-p-tb acc vf-p-h0 vf-p-tap">되돌리기</button>', "알림 동작 = 앱 보라")
              + sw('<button class="vf-p-tb vf-p-h0 vf-p-tap is-fo">보관 1</button>', "포커스") + '</div>')
        return g + tb
    rows = [
        ("높이 · 누르는 칸", "48dp", px(48), "—", "주 " + lvt("h1") + " · 보조 · 위험 " + lvt("h0"), "Library.kt 524–525(heightIn 48)"),
        ("양 끝 꼭짓점", "가로 14dp × 세로 절반", "11", "—", "그림자도 같은 육각 모양(겉 칸에 drop-shadow)", "4판 육각 알약"),
        ("테", "1dp", "1", "보조 · 위험 = 누르는 칸 테 #8c8c8c / #7a7a7a(3:1)", "—", "브리프 3 공통 값"),
        ("주 면 · 글", "15sp 명조 400 · 좌우 30dp", "12 · 24", "#F4F1EA 위 #202020 / 밝게 뒤집어 #202020 위 #F4F1EA", "윗선 1dp rgba(255,255,255,.6) / .14", "앱 Button(primary 먹)"),
        ("눌림", "주 h1 → h0 · 보조 h0 → 파임, 1dp 아래", "1", "—", "100ms 표준(0.2,0,0,1) · 놓으면 150ms", "—"),
        ("포커스", "2dp 고리 · 3dp 띄움", "2 · 2.4", "1단 글색", "—", "앱 M3 기본(고리 없음) → 고리 더함"),
        ("끔", "불투명 .38 · 안쪽 마름모 점 숨김 · 그림자 없음", "—", "—", lvt("h0"), "M3 disabled .38"),
        ("불러오는 중", "앱에 없는 상태 — 그리지 않음", "—", "—", "—", "만들기 · 내보내기는 끝난 뒤 알림"),
    ]
    return plate("② 알약 단추 — 앱 Button · OutlinedButton · 확인 창 TextButton", b, rows,
                 "주 동작만 판(h1)으로 살짝 떠 있고, 보조 · 위험은 바닥(h0)에 그린 테. 누르면 주 알약은 바닥까지 내려앉고 보조 알약은 바닥이 파인다. "
                 "위험을 색 면으로 칠하지 않는다(게임 확인 창도 글색만).")


# ═════════════════════════════ ③ 아이콘 단추 · 보내기 ═════════════════════════════
def p_iconbtn():
    def b(dark):
        send = lambda st="": f'<button class="vf-p-send vf-p-h1 vf-p-tap {st}" aria-label="보내기">{vi("send", 17)}</button>'  # noqa: E731
        g = grid(["더 보기 ⋮ · h0", "즐겨찾기 · h0", "닫기 ✕ · h0", "보내기 · h1 보라"], [
            ("기본", [ib("more", label="메뉴"), ib("star_o", label="즐겨찾기", attrs="data-vf-p-tg"), ib("close", label="닫기", cls="t1"), send()]),
            ("눌림", [ib("more", "is-pr"), ib("star_o", "is-pr"), ib("close", "is-pr", cls="t1"), send("is-pr")]),
            ("켬", ['<span class="vf-p-sl">—</span>', ib("star_f", cls="on", attrs="data-vf-p-tg"), '<span class="vf-p-sl">—</span>', '<span class="vf-p-sl">—</span>']),
            ("포커스", [ib("more", "is-fo"), ib("star_o", "is-fo"), ib("close", "is-fo", cls="t1"), send("is-fo")]),
            ("끔", [ib("more", "is-off"), ib("star_o", "is-off"), ib("close", "is-off", cls="t1"),
                   f'<button class="vf-p-send dis" aria-label="보내기">{vi("send", 17)}</button>']),
        ])
        return g
    rows = [
        ("누르는 칸", "48dp 원", px(48), "—", H0 + " · 눌림 = 둥근 파임", "각 화면 IconButton"),
        ("그림", "24dp · 선 1.5 · 둥근 끝", px(24), "2단 글 #b4b4b4 / #646464 · 닫기 1단 글", "—", "Components.kt 91–97"),
        ("즐겨찾기 됨", "채운 별", "—", "앱 금 mark #C2AE98 / #76685A", "—", "ProjectPanel.kt 139"),
        ("보내기", "48dp 채운 원", px(48), "앱 보라 accent #C4B8F4 / #4B3AA6 · 글 onAccent", H1 + " · 끔 = 파임 + 2단 글", "Composer.kt 215–224"),
    ]
    return plate("③ 아이콘 단추 · 보내기 — 앱 IconButton · FilledIconButton", b, rows,
                 "테 없는 선 그림은 바닥(h0). 보내기만 「지금 · 나의 동작」이라 보라 원 판(h1)으로 떠 있다 — 끄면 바닥에 파인 자리만 남는다. 별을 눌러 켜고 끈다.", w=980)


# ═════════════════════════════ ④ 떠 있는 단추 ═════════════════════════════
def p_fab():
    def b(dark):
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림 → h1"), ("is-fo", "포커스")):
            rows.append((nm, [
                f'<span class="vf-p-pw h2 {st}"><button class="v4-pill vf-p-fab sq" aria-label="새 문서"><span>{vi("add", 19)}</span></button></span>',
                f'<span class="vf-p-pw h2 {st}"><button class="v4-pill vf-p-fab"><span>{vi("add", 17)}새 문서</span></button></span>',
                f'<span class="vf-p-pw h2 {st}"><button class="v4-pill vf-p-fab pr"><span>{vi("add", 17)}새 프로젝트</span></button></span>']))
        return grid(["CvFab · 그림만", "CvFab · 확장", "InkFab(서재 주 동작)"], rows)
    rows = [
        ("크기", "56dp(작은 것 56 × 56 · 확장 높이 56)", px(56), "—", lvt("h2"), "Components.kt 160–176"),
        ("면", "CvFab = h2 면 · InkFab = 아이보리(주)", "—", "#23263a / #FFFFFF(+ 1dp rgba(32,32,32,.14) 테) · #F4F1EA / #202020", H2, "LibraryShelf.kt 416–427"),
        ("눌림", "h2 → h1 · 1dp 아래", "1", "—", "100ms 표준", "앱 elevation 2 → 3dp(Components.kt 167)"),
        ("자리", "오른쪽 아래 16dp", "13", "—", "—", "앱 그대로"),
    ]
    return plate("④ 떠 있는 단추 — 앱 CvFab · InkFab", b, rows,
                 "떠 있는 것(h2). 앱이 나눈 두 단계 그대로: 일반 「새 문서」는 h2 면, 서재의 「새 프로젝트」만 아이보리(주). 밝게의 CvFab은 흰 면이 흰 판과 섞여 1dp 테를 남겼다(앱도 머리카락 테).", w=980)


# ═════════════════════════════ ⑤ 칩 · 고르기 막대 ═════════════════════════════
def p_chips():
    def chip(lbl, n, icon=None, st="", on=False, live=False):
        c = " ".join(x for x in ("v4-pill vf-p-chip", "on" if on else "") if x)
        w = "vf-p-pw " + ("h1" if on else "h0") + (" " + st if st else "")
        i = vi(icon, 14) if icon else ""
        a = " data-vf-p-chip" if live else ""
        return f'<span class="vf-p-tt"><span class="{w}"{a}><button class="{c}"><span>{i}{lbl} <em>{n}</em></span></button></span></span>'

    def b(dark):
        live = ('<div class="vf-p-sub">위키 분류 칩(눌러 보기)</div><div class="vf-p-chips" data-vf-p-cg>'
                + chip("전체", 12, on=True, live=True) + chip("인물", 4, "person", live=True) + chip("국가", 2, "flag", live=True)
                + chip("세력", 1, "shield", live=True) + '</div>')
        st = ('<div class="vf-p-sub" style="margin-top:8px">상태</div><div class="vf-p-rowx">'
              + sw(chip("인물", 4, "person"), "기본 · h0") + sw(chip("인물", 4, "person", on=True), "고름 · h1로 떠오름")
              + sw(chip("인물", 4, "person", st="is-pr"), "눌림 · 파임") + sw(chip("인물", 4, "person", st="is-fo"), "포커스")
              + sw(chip("인물", 4, "person", st="is-off"), "끔") + '</div>')
        seg = ('<div class="vf-p-sub" style="margin-top:14px">고르기 막대(밝기 · 원고 입력 종류) — 홈 = 파임, 고른 칸 = h1 + 금 테</div>'
               '<div class="vf-p-seg vf-p-pit" data-vf-p-seg><button>시스템</button><button class="on">밝게</button><button>어둡게</button></div>'
               '<div class="vf-p-rowx" style="margin-top:10px;align-items:flex-start">'
               + sw('<div class="vf-p-seg vf-p-pit" style="width:150px"><button class="on is-pr">대사</button><button>지침</button></div>', "고른 칸 눌림 → h0")
               + sw('<div class="vf-p-seg vf-p-pit" style="width:150px"><button class="on">대사</button><button class="is-pr">지침</button></div>', "다른 칸 눌림 · 파임")
               + sw('<div class="vf-p-seg vf-p-pit is-off" style="width:150px"><button class="on">약하게</button><button>강하게</button></div>', "끔 .38") + '</div>')
        return live + st + seg
    rows = [
        ("칩 높이 · 누르는 칸", "32dp · 위아래 8dp 더해 48dp", f"{px(32)} → 25 · 38", "—", "안 고름 " + lvt("h0") + " · 고름 " + lvt("h1"), "WikiListScreen.kt 126–137"),
        ("칩 꼴", "양 끝 육각(가로 10dp)", "8", "테 #8c8c8c / #7a7a7a(고름도 같은 테) · 고름 면 h1", "—", "앱 subtle 칩 AccentColors.kt 43–61 — 고름 색 앱 그대로"),
        ("칩 글 · 수", "14sp 고딕 500 · 수 3단 글", "11", "고름 1단 글", "—", "—"),
        ("고르기 막대", "칸 42dp + 홈 3dp", "33 + 3", "고른 칸 면 h1 + 금 테 1dp · 글 600", "홈 " + lvt("파임") + " · 고른 칸 " + lvt("h1"), "Segmented.kt 39–85(고른 칸 shadow 1dp)"),
        ("끔", "불투명 .38", "—", "—", "—", "Segmented.kt 61"),
    ]
    return plate("⑤ 분류 칩 · 고르기 막대 — 앱 FilterChip · CvSegmented", b, rows,
                 "「고른 것은 떠오른다」 — 앱의 고르기 막대가 이미 고른 칸만 1dp 띄우는 것을 칩까지 넓혔다. 고름 색은 앱 그대로(무채 테) — 고른 칩만 h1로 떠오른다(vf_s1 종류 칸과 같은 방식).")


# ═════════════════════════════ ⑥ 목록 줄 · 카드 · 패널 ═════════════════════════════
def p_rows():
    def b(dark):
        def prow(st="", k="palace", t="은빛 궁전의 밤", s="왕궁 연회 다음 날의 추리극 · 오늘 9:41"):
            return (f'<div class="vf-p-row vf-p-h1 vf-p-tap {st}">{cover(k)}<span class="tx"><b>{t}</b><i>{s}</i></span>{ib("more", label="메뉴")}</div>')
        s = ('<div class="vf-p-stack" style="gap:8px">'
             + '<div class="vf-p-sub">프로젝트 줄 — 기본 · 눌림 · 고름 · 포커스 · 끔</div>'
             + prow() + prow("is-pr", "archive", "왕립 감찰원 기록", "어제 23:12") + prow("is-sel", "letters", "동쪽 회랑의 편지", "12월 14일")
             + prow("is-fo", "palace", "실버리움 연구 노트", "12월 2일") + prow("is-off", "archive", "읽기 전용 사본", "11월 30일")
             + '<div class="vf-p-sub">카드(위키 문서) · 분류 상자</div>'
             + f'<div class="vf-p-card vf-p-h1 vf-p-tap"><span class="k"><span class="vf-p-badge vf-p-pit">{vi("person", 15)}</span>인물 · 3일 전</span>'
               f'<b>에드먼드 그레이 {vi("star_f", 13)}</b><p>왕궁 집사장. 식기장 열쇠를 늘 지니고 다닌다고 말하지만, 연회 밤의 행적은 비어 있다.</p></div>'
             + '<div class="vf-p-sub">서랍(h2) 안 패널 줄 — 판 없이, 지금 = 남청 띠 + 3dp 막대 · 눌림 = 파임</div>'
             + '<div class="vf-p-pn vf-p-h2">'
             + f'<div class="vf-p-pi">{vi("dash", 18)}개요</div>'
             + f'<div class="vf-p-pi now">{vi("manus", 18)}원고<span class="tr">3장</span></div>'
             + f'<div class="vf-p-pi is-pr">{vi("board", 18)}추리 보드</div>'
             + f'<div class="vf-p-pi">{vi("wiki", 18)}위키<span class="tr">12</span></div></div>'
             + '</div>')
        return s
    rows = [
        ("줄 높이", "56dp 이상(앱 ListRow) · 이 판 46px", "≥46", "—", H1, "Components.kt 203–234"),
        ("줄 사이", "8dp", "6", "—", "그림자가 겹치지 않게 띄움", "—"),
        ("제목 · 보조", "16sp 명조 400 · 12sp", "12.5 · 9.5", "1단 글 · 3단 글", "—", "LibraryLists.kt · HomeArrange.kt 336–339"),
        ("눌림", "h1 → h0 · 1dp 아래", "1", "—", "100ms 표준", "—"),
        ("고름", "금 테 1dp(안쪽)", "1", "mark #C2AE98 / #76685A", lvt("h1") + " 그대로", "4판 금 테"),
        ("카드", "안 여백 16dp", "12", "—", H1, "CvCard Components.kt 250–265(shadowElevation 1dp)"),
        ("분류 상자", "32dp", "25", "2단 글", lvt("파임"), "wiki Dialogs.kt 68–79"),
        ("패널 줄", "48dp", "38", "지금 = 띠 linkContainer #283152 / #ECEEF7 + 막대 link #8FB2F2 / #3A4A8C", "서랍 " + lvt("h2") + " 안 · 줄은 판 없음", "ProjectPanel.kt 281–330(앱 보라 막대 → 남청)"),
    ]
    return plate("⑥ 목록 줄 · 카드 · 패널 줄 — 앱 ListRow · ProjectRow · CvCard · PanelItem", b, rows,
                 "목록 줄과 카드는 판(h1) 하나씩. 서랍 · 메뉴처럼 이미 떠 있는 판(h2) 안의 줄은 판을 또 만들지 않는다 — 한 화면에 그림자 층이 셋을 넘지 않게. "
                 "패널의 지금 항목은 4판 공통 문법(남청 띠 + 막대)이라 「앱 색 바꿈」(앱은 보라 막대). ▶ 표식은 서랍 안에서 막대와 겹쳐 뺐다.")


# ═════════════════════════════ ⑦ 입력칸 · 찾기 ═════════════════════════════
def p_fields():
    def b(dark):
        f = ('<div class="vf-p-stack" style="gap:16px">'
             '<div class="vf-p-sub">입력칸 — 빈 칸 · 포커스(눌러 써 보기) · 값 · 오류 · 끔</div>'
             '<div class="vf-p-in"><span class="ph0">제목</span></div>'
             '<div class="vf-p-in"><span class="lb">한 줄 소개 (나중에 써도 돼요)</span><input placeholder="이 이야기는…" aria-label="한 줄 소개"></div>'
             '<div class="vf-p-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
             '<div class="vf-p-in"><span class="lb">제목</span>은빛 궁전의 밤</div>'
             '<div><div class="vf-p-in is-err"><span class="lb">헥스</span><span class="mono">#C2AE9</span></div>'
             '<div class="vf-p-help err">0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</div></div>'
             '<div class="vf-p-in is-off"><span class="lb">제목</span>읽기 전용</div>'
             '<div class="vf-p-sub">찾기 칸 — 빈 칸 · 포커스 · 값(✕로 지움)</div>'
             f'<span class="v4-pill vf-p-sf"><span>{vi("search", 17)}<span class="ph0">위키에서 찾기</span></span></span>'
             f'<span class="v4-pill vf-p-sf"><span>{vi("search", 17)}<input placeholder="위키에서 찾기" aria-label="찾기" data-vf-p-q>'
             f'<button class="vf-p-ib vf-p-h0 vf-p-tap t1" data-vf-p-clr style="visibility:hidden" aria-label="검색어 삭제">{vi("close", 15)}</button></span></span>'
             f'<span class="v4-pill vf-p-sf"><span>{vi("search", 17)}<span class="vl">집사</span><span class="vf-p-ib t1">{vi("close", 15)}</span></span></span>'
             '</div>')
        return f
    rows = [
        ("입력칸 높이", "56dp(앱 OutlinedTextField)", "42", "—", lvt("파임"), "Library.kt 509–527"),
        ("테", "1dp · 포커스 · 오류 2dp", "1 · 2", "#8c8c8c / #7a7a7a(3:1) · 포커스 앱 보라 #C4B8F4 / #4B3AA6 · 오류 #F2B8B5 / #B3261E", "—", "NewDocSheet.kt 112–120(accent)"),
        ("라벨", "12sp, 테 위에 얹음", "9", "2단 글 · 포커스 = 보라 · 오류 = 붉음", "라벨 홈 = 아래 판 면", "—"),
        ("커서", "2dp", "1.5", "앱 보라", "—", "NewDocSheet.kt 115"),
        ("오류 안내", "12sp, 칸 아래 4dp", "9.5", "#F2B8B5 / #B3261E", "—", "ColorPicker.kt 518–523"),
        ("찾기 칸", "56dp · 양 끝 육각", "42", "테 #8c8c8c · 포커스 보라 2dp", lvt("파임"), "Components.kt 269–293(앱은 회색 알약, 포커스 표시 없음)"),
    ]
    return plate("⑦ 입력칸 · 찾기 칸 — 앱 OutlinedTextField · SearchField", b, rows,
                 "글을 쓰는 자리는 바닥이 살짝 파인 홈(파임) — 판(h1)과 반대 방향의 깊이라 「눌러 쓰는 곳」으로 읽힌다. 포커스는 앱 그대로 보라(테 · 라벨 · 커서). 두 번째 칸 · 찾기 칸에 직접 써 본다.")


# ═════════════════════════════ ⑧ 스위치 · 체크 · 라디오 ═════════════════════════════
def p_controls():
    def swc(on=False, st=""):
        return f'<span class="vf-p-swc {"on" if on else ""} {st}"><i class="tr"></i><i class="th"></i></span>'
    chk = '<span class="vf-p-chk"><svg viewBox="0 0 12 12"><path d="M2 6.2l2.6 2.6L10 3.4"/></svg></span>'

    def b(dark):
        g = grid(["스위치 · 먹", "체크 · 보라", "설정 라디오 · 먹", "분류 라디오 · 보라"], [
            ("끔", [swc(), f'<span class="vf-p-ctl">{chk}</span>', '<span class="vf-p-ctl"><span class="vf-p-rad"></span></span>', '<span class="vf-p-ctl"><span class="vf-p-rad acc"></span></span>']),
            ("켬 · 고름", [swc(True), f'<span class="vf-p-ctl on">{chk}</span>', '<span class="vf-p-ctl on"><span class="vf-p-rad"></span></span>', '<span class="vf-p-ctl on"><span class="vf-p-rad acc"></span></span>']),
            ("눌림", [swc(True, "is-pr"), f'<span class="vf-p-ctl vf-p-h0 is-pr on">{chk}</span>', '<span class="vf-p-ctl vf-p-h0 is-pr"><span class="vf-p-rad"></span></span>', '<span class="vf-p-ctl vf-p-h0 is-pr"><span class="vf-p-rad acc"></span></span>']),
            ("포커스", [f'<span style="outline:2px solid var(--vfp-t1);outline-offset:3px;display:inline-flex">{swc()}</span>', f'<span class="vf-p-ctl is-fo">{chk}</span>', '<span class="vf-p-ctl is-fo"><span class="vf-p-rad"></span></span>', '<span class="vf-p-ctl is-fo"><span class="vf-p-rad acc"></span></span>']),
            ("끔(비활성)", [f'<span class="is-off" style="display:inline-flex">{swc(True)}</span>', f'<span class="vf-p-ctl is-off on">{chk}</span>', '<span class="vf-p-ctl is-off on"><span class="vf-p-rad"></span></span>', '<span class="vf-p-ctl is-off"><span class="vf-p-rad acc"></span></span>']),
        ])
        grp = ('<div class="vf-p-sub" style="margin-top:16px">설정 묶음(눌러 보기) — 묶음 하나가 h1 판, 안의 줄은 판 없이 구분선</div>'
               '<div class="vf-p-sl" style="margin:2px 0 6px">화면 효과</div>'
               '<div class="vf-p-grp vf-p-h1">'
               f'<div class="vf-p-set" data-vf-p-tg><span class="tx">자동 해상도 조절<i>기기가 느려지면 효과를 덜 그려요</i></span>{swc(True)}</div>'
               f'<div class="vf-p-set" data-vf-p-tg><span class="tx">동작 줄이기<i>움직임을 바로 끝내요</i></span>{swc()}</div></div>'
               '<div class="vf-p-grp vf-p-h1" style="margin-top:10px" data-vf-p-rg>'
               '<div class="vf-p-set on" data-vf-p-r><span class="vf-p-rad"></span><span class="tx">흐림 없이 어둡게<i>뒤 화면을 어둡게만 해요</i></span></div>'
               '<div class="vf-p-set" data-vf-p-r><span class="vf-p-rad"></span><span class="tx">서리유리<i>뒤 화면을 흐리게(API 31 이상)</i></span></div></div>'
               f'<div class="vf-p-set" style="padding-left:0;margin-top:8px" data-vf-p-tg><span class="vf-p-ctl" style="margin:-8px -6px -8px -10px">{chk}</span><span class="tx">~경 (대략 그 무렵)</span></div>')
        return g + grp
    rows = [
        ("스위치", "52 × 32dp · 홈 양 끝 육각", "42 × 25", "끔: 테 #8c8c8c / #7a7a7a · 손잡이 2단 글 / 켬: 홈 1단 글(먹) · 손잡이 h1 면",
         "홈 " + lvt("파임") + " · 손잡이 " + lvt("h1") + " · 눌림 = 손잡이 그림자 없음", "EffectsContent.kt 295 · ProjectSettings.kt 286(M3 기본)"),
        ("체크", "18dp · 테 2dp", "15", "켬: 앱 보라 면 + onAccent 표", lvt("h0") + " · 누르는 칸 48dp 원 눌림 = 파임", "Events.kt 139–141 · mindmap Dialogs.kt 314"),
        ("라디오", "20dp · 테 2dp · 점 10dp", "16 · 7", "설정 = 먹(1단 글) · 분류 = 앱 보라", lvt("h0"), "EffectsContent.kt 240 · wiki Dialogs.kt 178 · 230"),
        ("설정 묶음", "줄 56dp · 구분선 1dp", "44", "구분선 <code>--vfp-ln</code>", "묶음 하나 " + lvt("h1"), "EffectsContent.kt 226–296"),
        ("움직임", "150ms 표준", "—", "—", "동작 줄이기 = 즉시", "—"),
    ]
    return plate("⑧ 스위치 · 체크 · 라디오 — 앱 Switch · Checkbox · RadioButton", b, rows,
                 "색은 앱 그대로: 체크 · 분류 라디오 = 보라, 설정 라디오 · 스위치 = 먹. 깊이만 더했다 — 스위치 홈은 파이고 손잡이(◆)는 판 위에 얹힌다. "
                 "설정 줄은 한 줄씩 판을 만들지 않고 묶음 하나를 판으로(그림자 수를 줄임).")


# ═════════════════════════════ ⑨ 빈 화면 · 불러오는 중 · 그 밖 ═════════════════════════════
def p_misc():
    ring = ('<svg viewBox="0 0 30 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">'
            '<circle cx="15" cy="15" r="11" opacity=".18"/><path d="M15 4a11 11 0 0 1 11 11"/></svg>')

    def b(dark):
        e = ('<div class="vf-p-rowx" style="align-items:stretch;gap:16px">'
             + '<div style="flex:1.2" class="vf-p-sw full"><div class="vf-p-empty"><b>즐겨찾기한 프로젝트가 없어요</b>'
               '<p>서재에서 표지의 ☆를 누르면 여기에 모여요.</p></div><i>비어 있음 — 제목 + 안내(앱 그대로, 그림 없음)</i></div>'
             + f'<div style="flex:.8" class="vf-p-sw"><span class="vf-p-spin" data-vf-p-spin>{ring}</span><i>불러오는 중 — 도는 동안만</i>'
               f'<span class="vf-p-spin st" style="margin-top:6px">{ring}</span><i>동작 줄이기 = 멈춘 고리</i></div></div>')
        o = ('<div class="vf-p-sub" style="margin-top:14px">아바타 · 화자 초상 · 구역 이름 · 구분선 · 밀대 · 링크</div><div class="vf-p-rowx">'
             + sw('<span class="vf-p-av">에</span>', "아바타 · h1") + sw('<span class="vf-p-av on">에</span>', "고름 = 먹 2dp")
             + sw('<span class="vf-p-por">에</span>', "화자 초상") + sw('<span class="vf-p-por on">에</span>', "지금 화자 = 보라 바깥 고리")
             + sw('<span class="vf-p-sl">진행 중</span>', "구역 이름")
             + '</div><div class="vf-p-hl" style="margin:12px 0 4px"></div>'
             + '<div class="vf-p-rowx" style="align-items:center">'
             + '<div class="vf-p-slider" style="flex:1"><span class="tk"></span><span class="ac" style="width:40%"></span><span class="th" style="left:40%"></span></div>'
             + '<div class="vf-p-slider" style="flex:1"><span class="tk"></span><span class="ac" style="width:62%"></span><span class="th is-pr" style="left:62%"></span></div>'
             + '</div><div class="vf-p-rowx" style="justify-content:space-around;margin-top:-4px"><span class="vf-p-sl" style="font-size:9px;color:var(--vfp-t3)">밀대 · 홈 파임 · 손잡이 h1</span>'
               '<span class="vf-p-sl" style="font-size:9px;color:var(--vfp-t3)">끄는 중 → h2</span></div>'
             + '<p style="font-size:11px;line-height:1.6;margin:10px 0 0;color:var(--vfp-t2)">문서 본문 속 <span class="vf-p-link">에드먼드 그레이</span> 링크 — 앱 link 색</p>')
        return e + o
    rows = [
        ("빈 화면", "제목 20sp 명조 · 안내 14sp · 좌우 32dp", "16 · 11 · 25", "1단 · 2단 글", H0 + " — 판을 깔지 않음", "Components.kt 297–307 · LibraryLists.kt 150–157"),
        ("진행 고리", "40dp · 선 4dp", "30 · 2.4", "1단 글(앱 primary = 먹)", H0 + " · 1100ms 한 바퀴, 불러오는 동안만", "NodesScreen.kt 470 · ImageCropDialog.kt 96"),
        ("아바타", "36dp · 고름 2dp 고리", "28", "고름 = 먹(1단 글)", lvt("h1"), "Components.kt 181–198(183)"),
        ("화자 초상", "고름 = 2dp 보라, 원 밖 3dp", "1.6 · 2.4", "앱 보라 · 안쪽 고리 = 인물 대표색(견본은 임의 색)", lvt("h1"), "scenario Portraits.kt 47–49"),
        ("구역 이름", "14sp 고딕 500", "11", "2단 글", "—", "Components.kt 238–243"),
        ("구분선", "1dp", "1", "<code>--vfp-ln</code>", "—", "Components.kt 246"),
        ("밀대", "홈 4dp · 손잡이 16dp ◆", "3 · 13", "켠 쪽 1단 글", "홈 " + lvt("파임") + " · 손잡이 " + lvt("h1") + " → 끄는 동안 " + lvt("h2"), "CropScreen.kt 398"),
        ("링크", "밑줄 1dp", "—", "link #8FB2F2 / #3A4A8C", "—", "Cv.colors.link"),
    ]
    return plate("⑨ 빈 화면 · 불러오는 중 · 아바타 · 밀대 · 링크", b, rows,
                 "빈 화면은 앱 EmptyState 그대로 제목 + 안내만(그림 없음). 진행 고리만 불러오는 동안 돈다 — 그 밖에 늘 도는 움직임은 없다.")


# ═════════════════════════════ ⑩ 4판 공통 문법 · 알림 ═════════════════════════════
def p_grammar():
    def b(dark):
        return ('<div class="vf-p-stack" style="gap:14px">'
                + '<div class="vf-p-sub">붓질 띠 제목(시트 · 확인 창만) · 큰 숫자 · ◆ 글머리 · 빈 칸 · 바늘 ✕</div>'
                + '<div class="v4-h"><span class="v4-band">새 프로젝트</span></div>'
                + '<div class="vf-p-rowx" style="gap:22px;align-items:flex-end">'
                + '<div class="vf-p-cnt"><span class="v4-num">3</span>원고 장</div>'
                + '<div class="vf-p-cnt"><span class="v4-num">12<small>/ 40</small></span>블록</div>'
                + f'<span class="v4-slot" style="width:46px;height:60px"></span>'
                + f'<span class="vf-p-ib vf-p-h0 t1">{vi("close", 19)}</span></div>'
                + '<ul class="v4-dia"><li>2장 「식기장」 이어 쓰기</li><li>에드먼드 그레이 — 행적 비어 있음</li></ul>'
                + '<div class="vf-p-sub">알림(괘선 사이) = h2 · 동작은 앱 그대로 보라 글</div>'
                + '<div class="v4-toast static"><i class="rl t"></i><i class="rl b"></i><b>사무소에서 뺐어요</b><button class="vf-p-tb acc vf-p-h0 vf-p-tap">되돌리기</button></div>'
                + '<div class="v4-toast static"><i class="rl t"></i><i class="rl b"></i><b>파일로 내보냈어요</b></div>'
                + '</div>')
    rows = [
        ("붓질 띠", "제목 21sp 명조 · 띠 = 글 줄 72%", "17", "linkOnBand → linkContainer(v4_kit)", "—", "시트 · 확인 창 제목만(4판)"),
        ("큰 숫자", "43sp Silvernia 200", "34", "금 #C2AE98 / #76685A", "—", "앱에 있는 수만(장 · 블록 · 문서)"),
        ("◆ 글머리", "점 6dp", "5", "2단 글", "—", "요약 줄 · 다음 할 일"),
        ("빈 칸 +", "가는 테 + 「+」", "—", "테 #8c8c8c / #7a7a7a", lvt("파임"), "새로 만들기 칸"),
        ("알림", "높이 56dp 이상(시안 66dp) · 괘선 2줄 + ◆", "44↑ · 시안 52", "면 h2 · 글 1단 · 동작 앱 보라 글(accent)", H2, "home Common.kt 57–68(actionColor accent)"),
        ("알림 자리", "떠 있는 단추 위 16dp · 4초 뒤 사라짐", "13", "—", "나타남 vf.rise 300 · 괘선 vf.rule 300 · 사라짐 vf.sink 200", "앱 SnackbarDuration"),
    ]
    return plate("⑩ 4판 공통 문법 · 알림 — 붓질 띠 · 큰 숫자 · ◆ · 빈 칸 · 바늘 ✕ · 괘선 알림", b, rows,
                 "4판 공통 문법은 그대로 두고 높이만 맞췄다: 알림은 떠 있는 판(h2) 안에 괘선, 빈 칸은 파인 자리.", w=980)


# ═════════════════════════════ 휴대폰 견본 ═════════════════════════════
ARR = [("palace", "은빛 궁전의 밤", "왕궁 연회 다음 날의 추리극 · 오늘 9:41"), ("archive", "왕립 감찰원 기록", "어제 23:12"),
       ("letters", "동쪽 회랑의 편지", "12월 14일"), ("palace", "실버리움 연구 노트", "12월 2일")]


def _ph(body, dark, label, sub="", cls="", h=620):
    return phone(f'<div class="v4-v v4-s vf-p-v">{body}</div>', "ink", dark, cls=f"v4 v4g-nav vf-p-ph {cls}".strip(), label=label, sub=sub, h=h)


def arrange_rows(lift=None):
    out = ""
    for i, (k, t, s) in enumerate(ARR):
        st = " is-lift" if lift == i else ""
        out += (f'<div class="vf-p-row vf-p-h1{st}" data-vf-p-drow style="position:relative"><span class="vf-p-grip" data-vf-p-grip>{vi("drag", 17)}</span>{cover(k)}'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span><button class="vf-p-ib vf-p-h0 vf-p-tap" data-vf-p-mo aria-label="메뉴">{vi("more", 19)}</button></div>')
    return out


def menu_html(top, on=True, pressed=False, first=True):
    def mi(icon, t, st=""):
        return f'<div class="vf-p-mi {st}">{vi(icon, 17)}{t}</div>'
    return (f'<div class="v4-pn vf-p-mn{" on" if on else ""}" style="right:16px;top:{top}px">'
            + mi("up", "앞으로 옮기기", "is-off" if first else "") + mi("down", "뒤로 옮기기", "is-pr" if pressed else "")
            + mi("library", "서재에서 보기") + "<hr>" + mi("star_o", "즐겨찾기에서 빼기") + "</div>")


def ph_arrange(dark):
    if dark:
        body = tbar("사무소 정리", "CIVILIGHT", "back") + '<div class="vf-p-sc" data-vf-p-list>' + arrange_rows() + '</div>' + menu_html(140, on=False)
        return _ph(body, True, "⑪ 사무소 정리 — 끌기(떠오름) · ⋮ 메뉴(h2) — 눌러 보기",
                   "손잡이(⠿)를 잡고 위아래로 끈다: 줄이 h1 → h2로 떠오르고(150ms) 놓으면 가라앉는다(200ms 강조 가속). ⋮를 누르면 메뉴가 떠오른다(vf.menu 150, scale .98 → 1 + 그림자). "
                   "메뉴 글 · 순서 · 끔(첫 줄의 「앞으로 옮기기」)은 앱 그대로(HomeArrange.kt 343–348).",
                   cls="vf-p-live vf-p-arph", h=470)
    body = tbar("사무소 정리", "CIVILIGHT", "back") + '<div class="vf-p-sc">' + arrange_rows(lift=0) + '</div>' + menu_html(252, pressed=True, first=False)
    return _ph(body, False, "⑪ 밝게 — 끌고 있는 줄 · 메뉴 펼침(정지)",
               "밝게: 떠오른 줄(맨 위)은 흰 면 + 1단 글 테 + h2 그림자, 셋째 줄 ⋮ 메뉴는 흰 판 h2 그림자(가운데 줄이라 두 옮기기 모두 켬). 판과 바탕(#F4F1EA)의 차는 그림자뿐.", h=470)


def lib_rows():
    return '<div class="vf-p-sc">' + "".join(f'<div class="vf-p-row vf-p-h1">{cover(k)}<span class="tx"><b>{t}</b><i>{s}</i></span>{ib("more", label="메뉴")}</div>' for k, t, s in ARR) + '</div>'


def ph_sheet(dark):
    sheet = ('<div class="v4-pn v4-sheet vf-p-sheet"><span class="hdl"></span><div class="v4-h"><span class="v4-band">새 프로젝트</span></div>'
             '<div style="margin-top:18px">'
             '<div class="vf-p-in on" style="--vfp-surf:var(--vfp-h2)"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
             '<div class="vf-p-in" style="--vfp-surf:var(--vfp-h2);margin-top:14px"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             '<div class="v4-acts half">' + pb("취소") + pb("만들기", "pr") + '</div></div>')
    body = (tbar("서재", "CIVILIGHT", "menu", ib("fileopen", label="파일 열기")) + lib_rows()
            + '<div class="vf-p-dim" data-vf-p-close></div>' + sheet)
    lab = "⑫ 바텀 시트(h2) — 「새 프로젝트」" + (" · 어둡게(다시 보기 · 덮개를 누르면 닫힘)" if dark else " · 밝게")
    sub = ("시트가 아래에서 오르며 그림자가 h1 → h2로 자란다(vf.sheet 450 강조 감속), 150ms 뒤 붓질 띠(vf.band 450). 닫으면 300 강조 가속으로 내려간다. "
           "덮개 = 검정 .32(Backdrop.kt 59–87: 앱은 흐림 되는 기기에서 .32 + 뒤 흐림 16dp, 시안은 흐림 없이 그림). 새 덮개 색 없음. 글 · 단추 순서는 앱 그대로(Library.kt 508–527). 뒤 화면은 부품을 보이려는 간이 목록이다."
           if dark else "밝게: 덮개 검정 .32(어둡게와 같음) · 시트 흰 면 + 그림자 h2 · 주 단추 먹 알약.")
    return _ph(body, dark, lab, sub, cls="vf-p-live" + (" vf-p-play" if dark else ""), h=470)


def ph_dialog(kind, dark):
    if kind == "del":
        dlg = ('<div class="vf-p-dlgw"><div class="v4-pn v4-dlg"><div class="v4-h"><span class="v4-band sm">「실버리움 연구 노트」를 삭제할까요?</span></div>'
               '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n'
               '남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
               '<div class="v4-acts">' + pb("취소", attrs="data-vf-p-close") + pb("영구 삭제", "dg", attrs="data-vf-p-close") + '</div></div></div>')
        lab = "⑬ 확인 창(h2) — 되돌릴 수 없는 일" + (" · 어둡게(다시 보기 · 취소로 닫힘)" if dark else " · 밝게")
        sub = ("떠오름 vf.dialog 300(scale .98 → 1 + 그림자 h1 → h2, 강조 감속) · 닫힘 150 강조 가속으로 가라앉음. "
               "앱 ConfirmDialog(destructive): 확인 글자만 오류 색 → 보조 알약 + 붉은 글, 자리 오른쪽 아래 그대로(Library.kt 397–399 · Common.kt 73–100)."
               if dark else "밝게: 흰 판 + h2 그림자, 덮개 .32. 붉은 글 #B3261E.")
        body = tbar("서재", "CIVILIGHT", "menu", ib("fileopen", label="파일 열기")) + lib_rows() + '<div class="vf-p-dim"></div>' + dlg
    else:
        dlg = ('<div class="vf-p-dlgw"><div class="v4-pn v4-dlg"><div class="v4-h"><span class="v4-band sm">이 프로젝트를 기밀 서고로 옮길까요?</span></div>'
               f'<div class="vf-p-pchip vf-p-h1">{cover("palace", 20, 28)}은빛 궁전의 밤</div>'
               '<p class="d">서재 · 즐겨찾기 · 검색에서 사라지고, 서재 패널의 「기밀 서고」에서 지문 · PIN으로만 열려요.\n'
               '앱 안의 잠금일 뿐 파일이 암호화되진 않아요. 이미 내보낸 파일은 숨겨지지 않아요.</p>'
               '<div class="v4-acts">' + pb("취소") + pb("기밀로 숨기기", "pr") + '</div></div></div>')
        lab = "⑭ 확인 창 — 되돌릴 수 있는 일(먹 단추)"
        sub = "앱 ConfirmDialog(inkButton) → 주 알약(h1). 앞의 프로젝트 칩은 h2 판 위 h1 — 한 판 안에 높이가 둘(ProjectSettings.kt 186–195)."
        under = '<div class="vf-p-sc"><div class="vf-p-grp vf-p-h1">' + "".join(
            f'<div class="vf-p-set"><span style="color:var(--vfp-t2)">{vi(i, 17)}</span><span class="tx">{t}<i>{d}</i></span>{vi("kb_r", 15)}</div>'
            for i, t, d in (("share", "파일로 내보내기", ""), ("lock", "기밀로 숨기기", "서재와 검색에서 숨기고 잠금"), ("archive", "보관", "서재 「보관」 책장으로 옮기기"))) + '</div></div>'
        body = tbar("프로젝트 설정", "은빛 궁전의 밤", "back") + under + '<div class="vf-p-dim"></div>' + dlg
    return _ph(body, dark, lab, sub, cls="vf-p-live" + (" vf-p-play" if dark and kind == "del" else ""), h=470)


def ph_toast():
    rows = "".join(f'<div class="vf-p-row vf-p-h1">{cover(k)}<span class="tx"><b>{t}</b><i>{s}</i></span>{ib("more")}</div>' for k, t, s in ARR[:3])
    body = (tbar("사무소", "CIVILIGHT", "menu") + '<div class="vf-p-sc">' + rows + '</div>'
            + f'<span class="vf-p-pw h2" style="position:absolute;right:13px;bottom:16px;z-index:3"><button class="v4-pill vf-p-fab"><span>{vi("add", 17)}새 문서</span></button></span>'
            + '<div class="v4-toast" data-vf-p-toast style="bottom:76px"><i class="rl t"></i><i class="rl b"></i><b>사무소에서 뺐어요</b>'
            + '<button class="vf-p-tb acc vf-p-h0 vf-p-tap" data-vf-p-undo>되돌리기</button></div>')
    return _ph(body, True, "⑮ 알림(h2)이 떠오름 — 눌러 보기",
               "떠 있는 단추 위 16dp에 h2 판이 떠오르고(vf.rise 300) 괘선이 가운데서 양쪽으로 그어진다(vf.rule 300). 「되돌리기」를 누르면 가라앉았다가(vf.sink 200) 다시 보여 준다. "
               "글 · 동작은 앱 그대로(HomeArrange.kt 141–143). 앱은 길게(SnackbarDuration.Long) 둔 뒤 사라진다.", cls="vf-p-live vf-p-tph", h=470)


MAP = [
    ("CvTopBar · MenuButton · BackButton", "Components.kt 120–155", "① 위 막대 h1", "h1"),
    ("SaveStatus", "Components.kt 312–323", "① 저장 상태(그림 정지)", "—"),
    ("Button · OutlinedButton · TextButton", "각 화면 · Common.kt 73–100", "② 주 알약 h1 · 보조/위험 h0 · 글 단추 h0", "h1 / h0"),
    ("IconButton · FilledIconButton(보내기)", "각 화면 · Composer.kt 215–224", "③ 아이콘 단추 h0 · 보내기 h1 보라", "h0 / h1"),
    ("CvFab · InkFab", "Components.kt 160–176 · LibraryShelf.kt 416–427", "④ 떠 있는 단추", "h2"),
    ("FilterChip", "WikiListScreen.kt 126–137 · AccentColors.kt 43–61", "⑤ 칩 — 무채 테, 고름 h1로 떠오름", "h0 / h1"),
    ("CvSegmented", "Segmented.kt 39–85", "⑤ 홈 파임 · 고른 칸 h1", "파임 / h1"),
    ("ListRow · 프로젝트 줄 · 홈 정리 줄", "Components.kt 203–234 · HomeArrange.kt 296–349", "⑥ 목록 줄 · 끌기 h2", "h1 → h2"),
    ("CvCard · CategoryBadge", "Components.kt 250–265 · wiki Dialogs.kt 68–79", "⑥ 카드 h1 · 분류 상자 파임", "h1 / 파임"),
    ("PanelItem(서랍)", "ProjectPanel.kt 281–330", "⑥ 서랍 h2 안 줄(판 없음) · 지금 남청", "h2 안"),
    ("OutlinedTextField · SearchField", "NewDocSheet.kt 112–120 · Components.kt 269–293 · ColorPicker.kt 493–523", "⑦ 파임 · 포커스 보라", "파임"),
    ("Switch · Checkbox · RadioButton", "EffectsContent.kt 240 · 295 · Events.kt 139–141 · wiki Dialogs.kt 178 · 230", "⑧", "파임 / h1 / h0"),
    ("EmptyState · CircularProgressIndicator", "Components.kt 297–307 · NodesScreen.kt 470 · ImageCropDialog.kt 96", "⑨", "h0"),
    ("Avatar · 화자 초상 · SectionLabel · Hairline · Slider", "Components.kt 181–246 · Portraits.kt 47–49 · CropScreen.kt 398", "⑨", "h1 / h0"),
    ("CvSnackbarHost", "home Common.kt 57–68", "⑩ · ⑮ 괘선 알림", "h2"),
    ("CvDropdownMenu", "Overlays.kt 203–226 · HomeArrange.kt 343–348", "⑪ 메뉴", "h2"),
    ("CvModalBottomSheet", "Overlays.kt 175–195 · Library.kt 508–527", "⑫ 시트", "h2"),
    ("ConfirmDialog · CvAlertDialog", "Common.kt 73–100 · Overlays.kt 136–167", "⑬ · ⑭ 확인 창", "h2"),
    ("덮개(스크림)", "Backdrop.kt 59–87 · Overlays.kt 127", "검정 .32 하나(밝게 · 어둡게 같음). 앱은 흐림 되는 기기(폴드8 포함)에서 .32 + 뒤 흐림 16dp, 흐림을 못 쓰는 기기만 .40. 시안은 흐림 없이 .32", "—"),
]


def map_table():
    h = "<tr><th>앱 부품</th><th>앱 코드</th><th>이 변형</th><th>높이</th></tr>"
    return '<table class="vf-p-spec" style="max-width:1150px">' + h + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in MAP) + "</table>"


# ═════════════════════════════ 아이콘 구역 ═════════════════════════════
def icon_grid(light=False):
    cells = "".join(f'<div class="vf-p-icc"><div class="pr2"><span class="h1">{vi_dp(k, 24)}</span><span class="h2">{vi_dp(k, 24)}</span></div>'
                    f'<b>{n}</b><code>{m}</code></div>' for k, n, m, _, _ in ICONS)
    return f'<div class="vf-p-icg v4-v vf-p-v{" lt" if light else ""}">{cells}</div>'


SIZE_SET = ["close", "menu", "search", "star_o", "library", "board", "delete_f", "send"]


def size_plate():
    def b(dark):
        h = '<span></span>' + "".join(f'<span class="vf-p-rh" style="justify-self:center">{ICON_MAP[k][0].split(" · ")[0]}</span>' for k in SIZE_SET)
        r = ""
        for dp in (18, 24, 32):
            r += f'<span class="vf-p-rh">{dp}dp · 선 {SW[dp]}</span>' + "".join(f"<span>{vi_dp(k, dp)}</span>" for k in SIZE_SET)
        st = ('<div class="vf-p-sub" style="margin-top:16px">색 상태 — 24dp</div><div class="vf-p-ist">'
              + sw(vi_dp("library", 24, "t2"), "기본 · 2단 글") + sw(vi_dp("library", 24, "t1"), "지금 · 1단 글")
              + sw(vi_dp("star_f", 24, "gd"), "앱 표식 · 금") + sw(vi_dp("delete_f", 24, "dg"), "위험 · 붉음")
              + sw(vi_dp("send", 24, "ac"), "보내기 · 보라") + sw(vi_dp("manus", 24, "lk"), "패널 지금 · 남청") + sw(vi_dp("library", 24, "off"), "끔 · .38") + '</div>')
        return f'<div class="vf-p-szr">{h}{r}</div>' + st
    rows = [
        ("격자", "24dp · 가장자리 2dp 비움", "—", "—", "—", "Material Symbols와 같은 격자 — 앱 그림과 바로 바꿔 끼움"),
        ("선", "18dp 1.7 · 24dp 1.5 · 32dp 1.35(격자 단위)", "실제 1.28 · 1.5 · 1.8dp", "1단 · 2단 글", "—", "작을수록 굵게 광학 보정"),
        ("끝 · 꺾임", "둥근 끝 · 둥근 꺾임", "—", "—", "—", "닫기만 4판 바늘 ✕(뾰족)"),
        ("판 한 겹", "그림의 몸에 글자색 면", "—", "불투명 .14 / 밝게 .10", "아이콘도 판 하나가 겹친 물건으로", "켬/끔 그림(별)에는 깔지 않음"),
        ("점", "원", "—", "—", "—", "⋮ · 끌기 손잡이 · i · ?"),
        ("채움", "채운 별 · 보내기 · 고른 테마 · ▾ · 바늘 ✕", "—", "—", "—", "앱이 Filled를 쓴 자리 그대로"),
    ]
    return plate("크기 18 · 24 · 32 · 색 상태 — 어둡게 · 밝게", b, rows, "", w=1100, live=False)


def needle_cmp():
    def b(dark):
        x_m = ('<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square"><path d="M6 6l12 12M18 6L6 18"/></svg>')
        bk = ('<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 7C10 5.4 7.1 5 4 5.5v13c3.1-.5 6-.1 8 1.5 2-1.6 4.9-2 8-1.5v-13C16.9 5 14 5.4 12 7zM12 7v13"/></svg>')
        return ('<div class="vf-p-cmp">'
                f'<div>{bk}지금 앱 AutoStories<br>Outlined · 2</div>'
                f'<div><span style="display:grid;place-items:center;width:52px;height:52px" class="vf-p-h1">{vi_dp("library", 32)}</span>이 변형 · h1 위</div>'
                f'<div>{x_m}지금 앱 Close</div>'
                f'<div>{vi_dp("close", 32)}바늘 ✕</div>'
                '<div style="flex:1;white-space:normal;align-items:flex-start;text-align:left;line-height:1.5">선은 앱보다 가늘고(2 → 1.5) 끝이 둥글다. 판 한 겹이 있어 h1 · h2 판 위에서도 그림이 바탕에 묻히지 않는다 — 광택 · 그림자는 넣지 않는다. 닫기는 4판 공통 바늘 ✕.</div>'
                '</div>')
    return plate("지금 앱 그림과 견주기", b, None, "", w=1000, live=False)


# ═════════════════════════════ 토큰 구역 ═════════════════════════════
TYPE = [
    ("2단 머리 위 · 상위 이름", "— (새 역할)", "명조 400", 11.5, "1.3", "자간 0.06em · 3단 글", "CIVILIGHT", "font:400 9px/1.3 var(--fsr);letter-spacing:.06em;color:#9a9aa3"),
    ("2단 머리 아래 · 화면 제목", "titleLarge 20 Bold", "명조 400", 19, "1.3", "", "은빛 궁전의 밤", "font:400 15px/1.3 var(--fsr)"),
    ("붓질 띠 제목(시트 · 확인 창)", "titleLarge 20 Bold", "명조 400", 21, "1.5", "띠 = 글 줄의 72%", "새 프로젝트", "font:400 17px/1.5 var(--fsr)"),
    ("빈 화면 제목", "titleLarge 20 Bold", "명조 400", 20, "1.35", "", "즐겨찾기한 프로젝트가 없어요", "font:400 16px/1.35 var(--fsr)"),
    ("프로젝트 · 문서 제목(줄)", "titleSmall 16 Bold 명조", "명조 400", 16, "1.3", "", "동쪽 회랑의 편지", "font:400 12.5px/1.3 var(--fsr)"),
    ("목록 · 설정 줄 제목", "titleMedium 16 SemiBold", "고딕 400", 15, "1.35", "", "자동 해상도 조절", "font:400 12px/1.35 var(--fs)"),
    ("본문", "bodyMedium 14 / 21", "고딕 400", 14, "1.6", "2단 글", "뒤 화면을 어둡게만 해요", "font:400 11px/1.6 var(--fs);color:#b4b4b4"),
    ("보조 · 메타", "bodySmall 12", "고딕 400", 12, "1.35", "3단 글", "오늘 9:41 · 원고 3장", "font:400 9.5px/1.35 var(--fs);color:#9a9aa3"),
    ("단추 글(알약)", "labelLarge 14 SemiBold", "명조 400", 15, "1", "", "이어 쓰기", "font:400 12px/1 var(--fsr)"),
    ("칩 · 고르기 막대 글", "labelLarge 14", "고딕 500", 14, "1", "고른 칸 600", "인물 4", "font:500 11px/1 var(--fs)"),
    ("큰 숫자", "—", "Silvernia 200(숫자만)", 43, "1", "금", "3", "font:200 34px/1 var(--fd);color:#C2AE98"),
    ("원고 대사 · 지침 · 장면", "ScriptText 16/25 · 14/21 · 명조 16/24", "그대로", 16, "1.56", "읽는 글은 바꾸지 않음", "식기장 열쇠는 제가 늘 지니고 있습니다.", "font:400 12.6px/1.56 var(--fs)"),
]

SPACE = [(2, "칸 사이 홈"), (4, "그림과 짧은 글"), (8, "알약 사이 · 줄 사이(그림자가 겹치지 않는 최소)"), (12, "줄 안 그림과 글"),
         (16, "화면 좌우 · 판 안 여백 · 떠 있는 단추 자리"), (20, "확인 창 판 좌우"), (24, "판 사이 · h2 그림자 흐림 반경과 같음"), (32, "빈 화면 좌우"), (48, "누르는 칸 최소")]

CORNER = [
    ("판 · 시트 · 확인 창 · 메뉴 · 알림 · 줄 · 카드 · 입력칸", "앱 8 · 16 · 24 · 28 · 14", "0", "게임 판은 각진 직사각. 그림자도 각진 모양"),
    ("알약 · 떠 있는 단추 · 찾기 칸", "앱 원 · FAB 16 / 18", "양 끝 육각(가로 14dp × 세로 절반)", "<code>GenericShape</code> — 그림자도 같은 모양(<code>dropShadow(shape)</code>)"),
    ("칩 · 스위치 홈", "앱 8 · 원", "양 끝 육각(가로 10 · 9dp)", "같은 경로, 깎음 길이만 다름"),
    ("아이콘 단추 눌림 · 아바타 · 라디오", "원", "원 그대로", "누르는 자리 · 사람 · 고르기 표식만 둥글다"),
    ("스위치 손잡이 · 밀대 손잡이", "원", "◆ 마름모", "4판 ◆ 글머리 · 알약 안 점과 같은 말"),
]

STROKE = [
    ("판의 윗선", "1dp", "h1 rgba(255,255,255,.07) / .9 · h2 .10 — 위에서 오는 빛"),
    ("머리카락 선 · 구분선", "1dp", "<code>--vfp-ln</code> .14"),
    ("누르는 칸 테(입력 · 체크 · 라디오 · 스위치 · 보조 알약 · 칩)", "1dp(체크 · 라디오 2dp)", "#8c8c8c / #7a7a7a — 3:1(아래 표)"),
    ("고른 것 금 테", "1dp", "mark #C2AE98 / #76685A"),
    ("입력 포커스", "2dp", "앱 보라 accent"),
    ("키보드 포커스 고리", "2dp · 2–3dp 띄움", "1단 글색(정해 주실 것)"),
    ("끌고 있는 줄 테", "1.5dp", "1단 글(앱 그대로)"),
    ("지금 항목 막대", "3dp", "link #8FB2F2 / #3A4A8C"),
    ("아이콘 선", "1.28 · 1.5 · 1.8dp", "1단 · 2단 글"),
]

MOTION = [
    ("vf.press 눌림 — 한 단계 내려앉음", "100ms · 놓음 150", "표준 (0.2, 0, 0, 1)", "그림자 줄고 1dp 아래", "즉시"),
    ("vf.lift 끌기 — 한 단계 떠오름", "150ms", "강조 감속 (0.05, 0.7, 0.1, 1)", "h1 → h2 + 1dp 위", "즉시"),
    ("vf.rise 떠오름(알림 등)", "300ms", "강조 감속", "scale .98 → 1 · 그림자 h1 → h2 · 투명도", "투명도 150"),
    ("vf.sink 가라앉음", "200ms", "강조 가속 (0.3, 0, 0.8, 0.15)", "반대로", "투명도 150"),
    ("vf.sheet 시트", "450 오름 / 300 내림", "강조 감속 / 강조 가속", "아래에서 + 그림자 자람", "투명도 150"),
    ("vf.dialog 확인 창", "300 / 150", "강조 감속 / 강조 가속", "vf.rise와 같은 꼴", "투명도 150"),
    ("vf.menu 메뉴", "150", "강조 감속", "오른쪽 위 기준 vf.rise", "투명도 150"),
    ("vf.rule 괘선", "300", "표준", "가운데서 양쪽으로", "없음(처음부터 있음)"),
    ("vf.band 붓질 띠", "150 쉼 + 450", "강조 감속", "왼 → 오", "없음"),
    ("덮개", "200 / 150", "표준", "투명도 · 검정 .32(+ 앱 뒤 흐림 16dp, Backdrop.kt 59–87)", "즉시"),
    ("진행 고리", "1100 한 바퀴 linear", "—", "불러오는 동안만", "멈춤"),
]


def _colors():
    d_s = ["#1b1c2a", "#16171f"]     # 바탕 위 · 아래
    l_s = ["#F4F1EA"]
    rows = [
        ("1단 글", "#eeeeee", "#202020", "onSurface"),
        ("2단 글", "#b4b4b4", "#646464", "onSurfaceVariant"),
        ("3단 글", "#9a9aa3", "#6b6b6b", "F 공통(vf_s1): 어둡게 #9a9aa3 → #9a9aa3(h2 위 4.46 → 5.3) · 밝게 #6b6b6b"),
        ("누르는 칸 테", "#8c8c8c", "#7a7a7a", "브리프 3 공통 · 3:1 기준"),
        ("금(고름 · 숫자 · 앱 표식)", "#C2AE98", "#76685A", "mark"),
        ("보라(보내기 · 체크 · 입력 포커스 · 지금 화자)", "#C4B8F4", "#4B3AA6", "accent"),
        ("남청(지금 막대 · 링크)", "#8FB2F2", "#3A4A8C", "link"),
        ("위험", "#F2B8B5", "#B3261E", "M3 error"),
    ]
    out = []
    for name, d, l, tk in rows:
        cd = {"h0": crs(d, d_s), "h1": cr(d, "#1d1f2c"), "h2": cr(d, "#23263a")}
        cl = {"h0": cr(l, "#F4F1EA"), "h1": cr(l, "#FCFCFC"), "h2": cr(l, "#FFFFFF")}
        need = 3.0 if name in ("누르는 칸 테",) else 4.5
        out.append((name, d, l, tk, cd, cl, need))
    return out


def _cell(v, need):
    c = "vf-p-ok" if v >= need else "vf-p-ng"
    return f'<span class="{c}">{v:.1f}</span>'


def tokens_html():
    t = ('<h3>글꼴</h3><table class="vf-p-tk"><tr><th>역할</th><th>지금 앱(M3 · sp)</th><th>이 변형</th><th>sp → px</th><th>줄 높이</th><th>비고</th><th>견본 · 어둡게</th><th>견본 · 밝게</th></tr>')
    for role, app, fam, sp, lh, note, s, st in TYPE:
        t += (f'<tr><td>{role}</td><td>{app}</td><td>{fam}</td><td>{sp} → {px(sp)}</td><td>{lh}</td><td>{note}</td>'
              f'<td class="smp"><span style="{st}">{s}</span></td><td class="smp lt"><span style="{st.replace("#9a9aa3", "#6b6b6b").replace("#C2AE98", "#76685A").replace("#b4b4b4", "#646464")}">{s}</span></td></tr>')
    t += "</table>"
    t += '<p class="note v4-ref" style="max-width:1000px">명조 = 앱 SerifFamily(시스템 Serif · Noto Serif CJK), 고딕 = SansFamily. 큰 숫자만 Silvernia(시안 페이지에만 있음 — 앱에는 글꼴 허락이 필요, 대신 Noto Serif CJK ExtraLight).</p>'
    s = '<h3>간격 — 4dp 격자</h3><table class="vf-p-tk"><tr><th>dp</th><th>px</th><th>견본</th><th>쓰는 곳</th></tr>'
    for dp, use in SPACE:
        s += f'<tr><td>{dp}</td><td>{px(dp)}</td><td><span class="vf-p-spb"><i style="width:{dp * 2}px"></i></span></td><td>{use}</td></tr>'
    s += "</table>"
    c = '<h3>모서리</h3><table class="vf-p-tk"><tr><th>부품</th><th>지금 앱(dp)</th><th>이 변형</th><th>견본</th><th>근거 · Compose</th></tr>'
    shapes = ['<span class="vf-p-rd"></span>',
              '<span class="vf-p-rd" style="border:0;background:#9a9aa3;clip-path:polygon(15px 0,calc(100% - 15px) 0,100% 50%,calc(100% - 15px) 100%,15px 100%,0 50%);width:70px"></span>',
              '<span class="vf-p-rd" style="border:0;background:#9a9aa3;clip-path:polygon(10px 0,calc(100% - 10px) 0,100% 50%,calc(100% - 10px) 100%,10px 100%,0 50%);width:56px;height:20px"></span>',
              '<span class="vf-p-rd" style="border-radius:50%;width:30px"></span>',
              '<span class="vf-p-rd" style="width:14px;height:14px;transform:rotate(45deg);background:#9a9aa3;border:0;margin-left:8px"></span>']
    for (a, b, v, n), shp in zip(CORNER, shapes):
        c += f"<tr><td>{a}</td><td>{b}</td><td>{v}</td><td>{shp}</td><td>{n}</td></tr>"
    c += "</table>"
    w = '<h3>선 굵기</h3><table class="vf-p-tk"><tr><th>쓰는 곳</th><th>굵기</th><th>색 · 토큰</th></tr>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c_}</td></tr>" for a, b, c_ in STROKE) + "</table>"

    # 높이와 그림자
    def lvbox(cls, dark):
        bg = "linear-gradient(180deg,#1b1c2a,#16171f)" if dark else "#F4F1EA"
        return (f'<td class="lvs" style="background:{bg}"><div class="v4-v vf-p-v{"" if dark else " lt"}" style="display:flex;gap:10px">'
                f'<span class="vf-p-tile {cls}" style="width:70px;height:40px">{ {"vf-p-pit": "파임"}.get(cls, cls.replace("vf-p-", ""))}</span></div></td>')
    e = ('<h3>높이와 그림자 — 브리프 3 「F」 값 그대로</h3><table class="vf-p-tk"><tr><th>단계</th><th>면</th><th>1dp 윗선</th><th>그림자(어둡게)</th><th>그림자(밝게)</th><th>견본 · 어둡게</th><th>견본 · 밝게</th></tr>')
    for nm, cls, face, top, shd, shl in (
            ("h0 바닥", "h0", "바탕 #1b1c2a → #16171f / #F4F1EA", "—", "없음", "없음"),
            ("h1 판", "vf-p-h1", "#1d1f2c / #FCFCFC", "rgba(255,255,255,.07) / .9", LV["dk"]["h1sh"], LV["lt"]["h1sh"]),
            ("h2 떠 있음", "vf-p-h2", "#23263a / #FFFFFF", "rgba(255,255,255,.10) / .9(밝게는 보이지 않음)", LV["dk"]["h2sh"], LV["lt"]["h2sh"]),
            ("파임 (새 값)", "vf-p-pit", "rgba(0,0,0,.18) / .035 덮음", "—", "inset 0 1px 2px rgba(0,0,0,.45)", "inset 0 1px 2px rgba(0,0,0,.10)")):
        e += (f"<tr><td>{nm}</td><td>{face}</td><td>{top}</td><td><code>{shd}</code></td><td><code>{shl}</code></td>"
              + lvbox(cls if cls != "h0" else "h0", True) + lvbox(cls if cls != "h0" else "h0", False) + "</tr>")
    e += "</table>"
    e += ('<p class="note v4-ref" style="max-width:1060px"><b>육각 알약 · 칩 · 떠 있는 단추</b>는 잘린 모양(clip-path)이라 시안에서는 겉 칸의 <code>filter: drop-shadow</code>로 그렸다. 시안 브라우저에서 box-shadow와 나란히 견줘 보니 drop-shadow는 흐림 값의 절반이 같은 퍼짐이라 '
          '6 → 3 · 24 → 12로 적었다(같은 그림자를 그리려는 것, 값을 바꾼 것이 아님). 앱에서는 <code>Modifier.dropShadow(GenericShape, …)</code>에 위 표의 값을 그대로 쓴다. '
          '그림자는 두 겹 모두 아래로만 떨어진다(빛은 위 — 판의 1dp 윗선과 같은 방향).</p>')
    m = ('<h3>움직임 — 브리프 3 「F」 토큰</h3><table class="vf-p-tk"><tr><th>토큰 · 무엇</th><th>길이</th><th>이징(앱 CvMotion)</th><th>모양</th><th>동작 줄이기</th></tr>'
         + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c_}</td><td>{d}</td><td>{x}</td></tr>" for a, b, c_, d, x in MOTION) + "</table>"
         '<p class="note v4-ref" style="max-width:1000px">이징은 앱 CvMotion 세 가지만(Components.kt 79–88). 길이 150 · 300 · 450은 CvMotion Short · Medium · Long, 100 · 200은 새 값. '
         '동작 줄이기면 그림자는 바뀌지 않고(끝 값 그대로) 투명도 150만. 늘 도는 장식 움직임 없음 — 진행 고리만 불러오는 동안.</p>')
    co = ('<h3>색 — 대비(계산) · 바탕 h0 · 판 h1 · 떠 있음 h2 위</h3>'
          '<table class="vf-p-tk"><tr><th>역할</th><th>어둡게</th><th>밝게</th><th>앱 토큰</th><th>어둡게 h0 · h1 · h2</th><th>밝게 h0 · h1 · h2</th><th>기준</th></tr>')
    for name, d, l, tk, cd, cl, need in _colors():
        co += (f'<tr><td>{name}</td><td><span class="vf-p-sw2" style="background:{d}"></span>{d}</td><td><span class="vf-p-sw2" style="background:{l}"></span>{l}</td><td>{tk}</td>'
               f'<td>{_cell(cd["h0"], need)} · {_cell(cd["h1"], need)} · {_cell(cd["h2"], need)}</td>'
               f'<td>{_cell(cl["h0"], need)} · {_cell(cl["h1"], need)} · {_cell(cl["h2"], need)}</td><td>{need:.1f}:1</td></tr>')
    co += "</table>"
    iv = cr("#202020", "#F4F1EA")
    on = cr("#1b1c2a", "#C4B8F4")
    co += (f'<p class="note v4-ref" style="max-width:1060px">그 밖: 아이보리 주 알약 글 #202020 on #F4F1EA {iv:.1f}:1 · 보내기 그림 #1b1c2a on #C4B8F4 {on:.1f}:1 · 밝게 보내기 #FFFFFF on #4B3AA6 {cr("#FFFFFF", "#4B3AA6"):.1f}:1. '
           f'판끼리의 차(밝기): 어둡게 h0 #16171f → h1 #1d1f2c {cr("#16171f", "#1d1f2c"):.2f}:1 → h2 #23263a {cr("#1d1f2c", "#23263a"):.2f}:1 · '
           f'밝게 #F4F1EA → #FCFCFC {cr("#F4F1EA", "#FCFCFC"):.2f}:1 → #FFFFFF {cr("#FCFCFC", "#FFFFFF"):.2f}:1 — 밝게는 면 차가 거의 없어 그림자에 기댄다(정해 주실 것). '
           '어둡게 h0은 위 · 아래 끝(#1b1c2a · #16171f) 가운데 낮은 쪽. 붉은 표시는 기준 미달.</p>')
    return t + s + c + w + e + m + co


# ═════════════════════════════ 눌러 보기 ═════════════════════════════
JS = r"""<script>(()=>{
const sec=document.getElementById('vf-components'); if(!sec) return;
const rm=document.getElementById('vf-p-rm'); if(rm) rm.addEventListener('change',()=>{document.querySelectorAll('#vf-components,#vf-icons,#vf-tokens').forEach(s=>s.classList.toggle('vf-p-rm',rm.checked))});
const replay=(el,c)=>{el.classList.remove('vf-p-out');el.classList.remove(c);void el.offsetWidth;el.classList.add(c)};
const playAll=()=>{sec.querySelectorAll('.vf-p-live.vf-p-play').forEach(f=>replay(f,'vf-p-go'));
  sec.querySelectorAll('.vf-p-tph').forEach(t=>{const ts=t.querySelector('[data-vf-p-toast]');ts.classList.remove('off');replay(t,'vf-p-tgo')})};
sec.querySelectorAll('[data-vf-p-replay]').forEach(b=>b.addEventListener('click',playAll));
// 닫기 → 가라앉고 잠시 뒤 다시
sec.querySelectorAll('.vf-p-live.vf-p-play').forEach(f=>f.addEventListener('click',e=>{
  if(!e.target.closest('[data-vf-p-close]')) return; f.classList.remove('vf-p-go');f.classList.add('vf-p-out');
  setTimeout(()=>replay(f,'vf-p-go'),900)}));
// 켜고 끄기
sec.querySelectorAll('.vf-p-live [data-vf-p-tg]').forEach(r=>r.addEventListener('click',()=>{
  const s=r.querySelector('.vf-p-swc'); if(s){s.classList.toggle('on');return}
  const c=r.querySelector('.vf-p-ctl'); if(c){c.classList.toggle('on');return}
  if(r.classList.contains('vf-p-ib')){r.classList.toggle('on');r.innerHTML=r.classList.contains('on')?STAR_F:STAR_O}
}));
sec.querySelectorAll('[data-vf-p-rg]').forEach(g=>g.querySelectorAll('[data-vf-p-r]').forEach(r=>r.addEventListener('click',()=>{g.querySelectorAll('[data-vf-p-r]').forEach(x=>x.classList.toggle('on',x===r))})));
// 칩 · 고르기 막대
sec.querySelectorAll('[data-vf-p-cg]').forEach(g=>g.querySelectorAll('[data-vf-p-chip]').forEach(c=>c.addEventListener('click',()=>{
  g.querySelectorAll('[data-vf-p-chip]').forEach(x=>{const on=x===c;x.classList.toggle('h1',on);x.classList.toggle('h0',!on);x.querySelector('.v4-pill').classList.toggle('on',on)})})));
sec.querySelectorAll('[data-vf-p-seg]').forEach(g=>g.querySelectorAll('button').forEach(c=>c.addEventListener('click',()=>{g.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===c))})));
// 찾기 칸 ✕
sec.querySelectorAll('[data-vf-p-q]').forEach(q=>{const x=q.parentNode.querySelector('[data-vf-p-clr]');
  q.addEventListener('input',()=>{x.style.visibility=q.value?'visible':'hidden'});
  x.addEventListener('click',e=>{e.preventDefault();q.value='';x.style.visibility='hidden';q.focus()})});
// 사무소 정리 — ⋮ 메뉴 · 손잡이 끌기
sec.querySelectorAll('.vf-p-arph').forEach(f=>{const ph=f.querySelector('.ph.dk'); if(!ph) return;
  const mn=ph.querySelector('.vf-p-mn'), list=ph.querySelector('[data-vf-p-list]');
  ph.addEventListener('click',e=>{const mo=e.target.closest('[data-vf-p-mo]');
    if(mo){const r=mo.getBoundingClientRect(),s=ph.getBoundingClientRect(),k=s.width/300;
      const open=mn.classList.contains('on')&&mn.dataset.at===mo.closest('[data-vf-p-drow]').dataset.i; mn.classList.remove('on','anim');
      if(!open){const rs=rows(),ix=rs.indexOf(mo.closest('[data-vf-p-drow]')),it=mn.querySelectorAll('.vf-p-mi');
        it[0].classList.toggle('is-off',ix===0); it[1].classList.toggle('is-off',ix===rs.length-1); it[1].classList.remove('is-pr');
        mn.style.top=((r.bottom-s.top)/k-4)+'px';mn.dataset.at=mo.closest('[data-vf-p-drow]').dataset.i;void mn.offsetWidth;mn.classList.add('on','anim');}
      return;}
    if(!e.target.closest('.vf-p-mn')||!e.target.closest('.is-off')) mn.classList.remove('on','anim');
  });
  const rows=()=>[...list.querySelectorAll('[data-vf-p-drow]')]; rows().forEach((r,i)=>r.dataset.i=i);
  let drag=null;
  list.addEventListener('pointerdown',e=>{const g=e.target.closest('[data-vf-p-grip]'); if(!g) return; e.preventDefault();
    mn.classList.remove('on','anim'); const row=g.closest('[data-vf-p-drow]'); const k=ph.getBoundingClientRect().width/300;
    drag={row,y0:e.clientY,k,h:row.offsetHeight+6}; row.classList.remove('drop'); row.classList.add('is-lift'); row.style.zIndex=2;
    g.setPointerCapture(e.pointerId)});
  list.addEventListener('pointermove',e=>{if(!drag) return; const dy=(e.clientY-drag.y0)/drag.k; drag.row.style.transform=`translateY(${dy-1}px)`;
    const rs=rows(), i=rs.indexOf(drag.row), step=Math.round(dy/drag.h);
    if(step!==0){const j=Math.max(0,Math.min(rs.length-1,i+step)); if(j!==i){
      if(j>i) rs[j].after(drag.row); else rs[j].before(drag.row); drag.y0+=(j-i)*drag.h*drag.k; drag.row.style.transform=`translateY(${(e.clientY-drag.y0)/drag.k-1}px)`;}}});
  const end=()=>{if(!drag) return; const r=drag.row; drag=null; r.classList.add('drop'); r.classList.remove('is-lift'); r.style.transform='';
    setTimeout(()=>{r.classList.remove('drop');r.style.zIndex=''},220)};
  list.addEventListener('pointerup',end); list.addEventListener('pointercancel',end);
});
// 알림
sec.querySelectorAll('.vf-p-tph').forEach(f=>{const ts=f.querySelector('[data-vf-p-toast]');
  f.querySelector('[data-vf-p-undo]').addEventListener('click',()=>{ts.classList.add('off');setTimeout(()=>{ts.classList.remove('off');replay(f,'vf-p-tgo')},800)})});
// 처음 보일 때 한 번 재생
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const f=e.target;
  if(f.classList.contains('vf-p-play')) replay(f,'vf-p-go'); if(f.classList.contains('vf-p-tph')) replay(f,'vf-p-tgo'); io.unobserve(f)}}),{threshold:.4});
sec.querySelectorAll('.vf-p-live.vf-p-play,.vf-p-tph').forEach(f=>io.observe(f));
})();</script>"""
JS = JS.replace("(()=>{\nconst sec", "(()=>{\nconst STAR_F=" + json.dumps(vi("star_f", 19)) + ",STAR_O=" + json.dumps(vi("star_o", 19)) + ";\nconst sec", 1)


def ctlbar():
    return ('<div class="vf-p-ctlbar"><button data-vf-p-replay>다시 보기 — 시트 · 확인 창 · 알림</button>'
            '<label><input type="checkbox" id="vf-p-rm"> 동작 줄이기로 보기(이 변형의 세 구역)</label></div>')


def components_items():
    return [
        p_levels(), p_topbar(), p_buttons(), p_iconbtn(), p_fab(), p_chips(), p_rows(), p_fields(), p_controls(), p_misc(), p_grammar(),
        ph_arrange(True), ph_arrange(False), ph_sheet(True), ph_sheet(False), ph_dialog("del", True), ph_dialog("del", False), ph_dialog("ink", True),
        ph_toast(),
    ]


SECTIONS = [
    {"id": "vf-components", "nav": "F · 컴포넌트", "title": "컴포넌트 — 앱이 쓰는 부품 전부를 세 높이(바닥 · 판 · 떠 있음)로",
     "lede": "맨 앞 판이 이 변형의 규칙이다: 모든 부품은 h0 바닥 · h1 판 · h2 떠 있음 가운데 하나에 놓이고, 눌리면 한 단계 내려앉고 끌면 한 단계 떠오른다. "
             "그다음은 앱 코드(core/designsystem · core/ui · feature/*)에서 실제 쓰는 부품을 상태별(기본 · 눌림 · 고름 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중 · 끌기)로 어둡게 · 밝게 나란히. "
             "크기는 휴대폰 틀과 같은 비율(380dp → 300px, ×0.79), 사양 표에 dp · sp · px · 토큰 · 높이 · 앱 파일:줄. 견본의 칸 · 줄은 실제로 눌린다(누르는 동안 내려앉음).",
     "pre": ctlbar(),
     "items": components_items(),
     "notes": '<h3 style="margin-top:28px">앱 부품 → 이 변형 대응표</h3>' + map_table()
              + '<p class="note v4-ref" style="max-width:1060px"><b>일부러 다르게 한 것</b> · ① 앱 색 바꿈 하나: 패널 지금 항목 보라 막대 → 남청 띠 + 3dp 막대(4판 공통 문법). 분류 칩은 고름 색 앱 그대로(무채 테), 고른 칩만 h1로 떠오른다. 고름에 금 테를 쓸지는 후보로만 남김(정해 주실 것). 체크 · 분류 라디오 · 입력 포커스 · 보내기 · 지금 화자 · 알림 동작은 앱 보라 그대로. '
                '② 키보드 포커스 고리를 더함(앱은 M3 기본 덮개만) — 색은 새 색을 만들지 않으려고 1단 글색. ③ 「파임」 — h0 부품의 눌림 · 입력칸 · 홈에 쓰는 안쪽 그림자(브리프에 없는 새 값). '
                '④ 설정 줄은 한 줄씩이 아니라 묶음 하나를 h1 판으로 — 줄마다 그림자를 주면 화면에 그림자가 열 겹을 넘는다. 서랍 · 메뉴 안의 줄도 판을 따로 만들지 않는다. '
                '⑤ 육각 알약 · 칩 · 떠 있는 단추의 그림자는 drop-shadow(흐림 절반 값)로 — box-shadow 값과 같은 퍼짐. ⑥ 모서리 0 · 알약 양 끝 육각(4판). ⑦ 빈 화면은 앱 그대로 그림 없음(v4_kit empty의 그림은 쓰지 않음).</p>'
              + JS},
    {"id": "vf-icons", "nav": "F · 아이콘", "title": "아이콘 — 앱 그림 " + str(len(ICONS)) + "개 전부를 이 변형의 선으로",
     "lede": "앱 코드의 <code>Icons.*</code>를 모두 모아(grep, 디버그 화면 제외 · core/brand 런처 아이콘 제외) 같은 뜻 · 같은 자리로 다시 그렸다. "
             "선 규칙: 24dp 격자 · 선 1.5 · 둥근 끝 · 둥근 꺾임 · 점은 원 · 그림의 몸에 글자색 14%(밝게 10%) 「판 한 겹」. 닫기만 4판 공통 바늘 ✕. "
             "칸마다 왼쪽 = h1 판 위, 오른쪽 = h2 판 위(1:1, 24dp = 24px). 같은 그림을 두 뜻에 쓰는 것(모래시계 = 사무소 · 사건)은 앱 그대로.",
     "items": ['<div style="width:100%"><div class="vf-p-sub" style="font-size:12px;margin:0 0 8px;color:var(--ink2)">어둡게 · 남흑 — 칸마다 h1 판 | h2 판</div>' + icon_grid(False)
               + '<div class="vf-p-sub" style="font-size:12px;margin:18px 0 8px;color:var(--ink2)">밝게 · 아이보리 — 칸마다 h1 판 | h2 판</div>' + icon_grid(True) + '</div>',
               size_plate(), needle_cmp()],
     "notes": '<p class="note v4-ref" style="max-width:1060px"><b>앱 코드에서 모은 것</b> · grep <code>Icons.(Outlined|Filled|AutoMirrored.*).이름</code> — 서로 다른 이름 '
              + str(len(APP_ICON_NAMES)) + '가지, 여기 ' + str(len(ICONS)) + '칸(빠짐없음). 이름 옆 「앱에서 쓰는 이름」은 그 그림을 부르는 화면의 글(예: Visibility = 설정 「화면 효과」, FormatQuote = 「용어 · 말투」 · 인용 블록). '
              '같은 Material 그림을 앱이 Outlined · Filled 둘로 쓰는 것(별 · 고정)은 한 칸에 채움 여부로 나눴다.</p>'},
    {"id": "vf-tokens", "nav": "F · 토큰", "title": "글꼴 · 간격 · 모서리 · 선 · 높이와 그림자 · 움직임 · 색",
     "lede": "부품 판이 쓰는 값을 한곳에. 높이 · 그림자 · 움직임은 브리프 3 「F」 값 그대로, 대비는 이 페이지를 만들 때 계산했다(WCAG 상대 휘도). 크기는 dp · sp, 괄호 안은 시안 틀(×0.79) px.",
     "items": ['<div style="width:100%;max-width:1240px">' + tokens_html() + '</div>']},
]
