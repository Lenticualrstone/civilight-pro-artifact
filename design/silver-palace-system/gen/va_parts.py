"""4판 변형 A 「남흑 밤하늘」 — 부품 · 아이콘 · 글꼴/간격/모서리 토큰 (gen/variant.py a --only va_parts).

세 구역:
1. 컴포넌트(va-components) — 앱이 쓰는 부품을 이 변형 겉으로, 상태별 · 어둡게/밝게 · 사양(dp · sp · px · 토큰).
2. 아이콘(va-icons) — 앱 코드의 Icons.* 를 이 변형의 선(가는 선 · 끝 자름 · 모서리 꺾음)으로 다시 그린 세트.
3. 글꼴 · 간격 · 모서리 토큰(va-tokens) — 표와 견본.

앱 코드에서 확인한 것(앱 저장소, 읽기만):
- core/designsystem Components.kt — CvMotion(81–91) · CvIcons(94–113) · CvTopBar 64dp(121–145) · BackButton/MenuButton(148–156)
  · CvFab 흰 면 + 머리카락 테 · 모서리 16dp(160–176) · Avatar 고른 것 2dp 고리(181–199) · ListRow 56dp(203–235)
  · SectionLabel(238–243) · Hairline 1dp(246) · CvCard(250–265) · SearchField 알약(269–294) · EmptyState(297–308) · SaveStatus(312–323)
- core/designsystem Segmented.kt — CvSegmented 칸 42dp + 홈 3dp, 끔 = 0.38(40–85)
- core/designsystem Theme.kt — 글꼴 크기(160–176) · ScriptText(179–183) · 모양 small 8 / medium 16 / large 24(212–220)
- feature/home LibraryShelf.kt 416–427 InkFab(먹 채움 확장 FAB) · Common.kt 52–66 스낵바 · 71–98 ConfirmDialog(inkButton)
- feature/home HomeArrange.kt 314–349 끌기 손잡이 줄 · 메뉴(앞으로 · 뒤로 옮기기 끔 상태 · 즐겨찾기에서 빼기)
- feature/home LibraryLists.kt 150–157 즐겨찾기 빈 화면 · ProjectSettings.kt 150–158 스위치 줄 · 186–195 기밀 서고 확인 창
- feature/settings EffectsContent.kt 226–296 라디오 줄 · 고르기 막대 줄 · 스위치 줄 / SettingsContent.kt 256–263 밝기 고르기
- feature/wiki WikiListScreen.kt 121–135 찾기 칸 · 분류 칩 / Dialogs.kt 68–79 분류 상자 · 307–314 체크 「~경」
- core/ui ColorPicker.kt 489–503 헥스 입력 오류 / feature/scenario Composer.kt 149 대사 · 지침 · 장면 · 215–224 보내기(보라 원)

게임 근거: research/sp-v4-whole-ui-grammar.md 2절, research/sp-gap-fill-browser.md 1.1(설정 탭 줄 「테 없는 흰 선 아이콘」) ·
1.3(메뉴 타일 흰 선 아이콘) · 1.5(확인 창 검정 + 흰 테 알약) · 1.9(선택지 금 테). 게임 캡처는 넣지 않는다(© Elementa Games).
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


# ═════════════════════════════ 아이콘 — 이 변형의 선 ═════════════════════════════
# 24dp 격자, 살아 있는 칸 20dp(가장자리 2dp 비움). 선 = 가는 흰 선(게임 설정 탭 줄 · 메뉴 타일 · 선택지),
# 끝 = 자름(butt) · 꺾임 = 뾰족(miter) — 바늘 ✕ · 육각 알약의 뾰족한 끝에 맞춘 것(게임에 선 끝을 적은 근거는 없음).
# 점은 동그라미 대신 작은 마름모(◆ 글머리 · 알약 안 마름모 점과 같은 말).
SW = {18: 1.6, 24: 1.3, 32: 1.15}   # viewBox 단위 → 실제 1.2 · 1.3 · 1.53px (작을수록 굵게 광학 보정)


def _dm(x, y, r=1.25):
    return f'<path d="M{x} {y - r}l{r} {r}-{r} {r}-{r}-{r}z" fill="currentColor" stroke="none"/>'


def _gear():
    pts = []
    for i in range(16):
        a0 = i * math.pi / 8
        r = 8.6 if i % 2 == 0 else 6.4
        for da in (-.17, .17):
            a = a0 + da
            pts.append((12 + r * math.cos(a), 12 + r * math.sin(a)))
    d = "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + "z"
    return f'<path d="{d}"/><circle cx="12" cy="12" r="2.8"/>'


_STAR = "M12 3.6l2.5 5.3 5.8.7-4.3 4 1.1 5.7L12 16.5l-5.1 2.8 1.1-5.7-4.3-4 5.8-.7z"
_NEEDLE = ('<path d="M3.4 3.4L13 11 20.6 20.6 11 13z" fill="currentColor" stroke="none"/>'
           '<path d="M20.6 3.4L13 13 3.4 20.6 11 11z" fill="currentColor" stroke="none"/>'
           '<path d="M12 7.6l.9 3.5 3.5.9-3.5.9-.9 3.5-.9-3.5-3.5-.9 3.5-.9z" fill="currentColor" stroke="none"/>')
_BIN = '<path d="M4.5 6.5h15M9.5 6.5V4h5v2.5M6.5 6.5l1 14h9l1-14"/>'
_CLOUD = "M7.2 18.5h10.3a3.6 3.6 0 0 0 .5-7.2 5.6 5.6 0 0 0-10.8-1.2A4.2 4.2 0 0 0 7.2 18.5z"

# (키, 앱 이름, Material 이름, 그림)
ICONS = [
    # ── 화면 틀 · 공통 동작
    ("menu", "사이드 패널", "Menu", '<path d="M3.5 6.5h17M3.5 12h17M3.5 17.5h17"/>'),
    ("back", "뒤로", "ArrowBack", '<path d="M20 12H4.8M10.5 6.2L4.7 12l5.8 5.8"/>'),
    ("close", "닫기 · 취소", "Close", _NEEDLE),
    ("add", "새 문서 · 더하기", "Add", '<path d="M12 4.5v15M4.5 12h15"/>'),
    ("search", "찾기", "Search", '<circle cx="10.5" cy="10.5" r="6"/><path d="M14.8 14.8l5.7 5.7"/>'),
    ("more", "더 보기 ⋮", "MoreVert", _dm(12, 5.5, 1.5) + _dm(12, 12, 1.5) + _dm(12, 18.5, 1.5)),
    ("edit", "편집", "Edit", '<path d="M4.5 19.5l.9-4.1L15.9 4.9l3.2 3.2L8.6 18.6z"/><path d="M13.8 7l3.2 3.2"/>'),
    ("check", "확인 · 고름", "Check", '<path d="M4.5 12.6l4.7 4.7L19.6 6.9"/>'),
    ("star_o", "즐겨찾기", "StarOutline", f'<path d="{_STAR}"/>'),
    ("star_f", "즐겨찾기 됨", "Star", f'<path d="{_STAR}" fill="currentColor"/>'),
    ("chev_r", "다음 ›", "ChevronRight", '<path d="M9.5 5.5L16 12l-6.5 6.5"/>'),
    ("chev_l", "이전", "ChevronLeft", '<path d="M14.5 5.5L8 12l6.5 6.5"/>'),
    ("exp_more", "펼치기", "ExpandMore", '<path d="M5.5 9.2L12 15.7l6.5-6.5"/>'),
    ("exp_less", "접기", "ExpandLess", '<path d="M5.5 14.8L12 8.3l6.5 6.5"/>'),
    ("up", "앞으로 옮기기", "ArrowUpward", '<path d="M12 20V4.8M6.2 10.5L12 4.7l5.8 5.8"/>'),
    ("down", "뒤로 옮기기", "ArrowDownward", '<path d="M12 4v15.2M6.2 13.5l5.8 5.8 5.8-5.8"/>'),
    ("drag", "끌기 손잡이", "DragIndicator", "".join(_dm(x, y, 1.35) for x in (9, 15) for y in (6, 12, 18))),
    # ── 사무소 · 서재 · 패널
    ("hour", "사무소 · 사건", "HourglassEmpty", '<path d="M6 3.5h12M6 20.5h12M7.5 3.5c0 4.6 4.5 5.8 4.5 8.5s-4.5 3.9-4.5 8.5M16.5 3.5c0 4.6-4.5 5.8-4.5 8.5s4.5 3.9 4.5 8.5"/>'),
    ("library", "서재 · 용어", "AutoStories", '<path d="M12 6.6C9.8 5 6.8 4.6 3.5 5.1v13.2c3.3-.5 6.3-.1 8.5 1.5 2.2-1.6 5.2-2 8.5-1.5V5.1C17.2 4.6 14.2 5 12 6.6zM12 6.6v13.2"/>'),
    ("dash", "개요", "Dashboard", '<path d="M4 4h7v9H4zM13 4h7v5h-7zM13 11h7v9h-7zM4 15h7v5H4z"/>'),
    ("manus", "원고", "EditNote", '<path d="M3.5 6.5h12M3.5 10.5h12M3.5 14.5h7"/><path d="M12.5 20.5l.7-2.9 5.6-5.6 2.2 2.2-5.6 5.6z"/>'),
    ("board", "추리 보드", "AccountTree", '<path d="M3.5 3.5h6v5h-6zM14.5 9.5h6v5h-6zM14.5 16h6v4.5h-6z"/><path d="M6.5 8.5v9.7h8M6.5 12h8"/>'),
    ("wiki", "위키", "Article", '<path d="M5 3.5h14v17H5z"/><path d="M8.2 8h7.6M8.2 12h7.6M8.2 16h4.6"/>'),
    ("notes", "조사 수첩", "LibraryBooks", '<path d="M7.5 3.5h13v13h-13z"/><path d="M3.5 7.5v13h13"/><path d="M10.5 7.5h7M10.5 10.8h7M10.5 14h4"/>'),
    ("lock", "기밀 서고", "Lock", '<path d="M5.5 10.5h13v10h-13zM8.2 10.5V7.6a3.8 3.8 0 0 1 7.6 0v2.9"/>' + _dm(12, 15.5, 1.4)),
    ("unlock", "기밀 해제", "LockOpen", '<path d="M5.5 10.5h13v10h-13zM8.2 10.5V7.6a3.8 3.8 0 0 1 7.4-1.2"/>' + _dm(12, 15.5, 1.4)),
    ("qr", "웹에 연결", "QrCodeScanner", '<path d="M3.5 8V3.5H8M16 3.5h4.5V8M20.5 16v4.5H16M8 20.5H3.5V16"/><path d="M8 8h3v3H8zM13 8h3v3h-3zM8 13h3v3H8zM13 13h3v3h-3z"/>'),
    ("link", "웹과 연결됨 · 링크", "Link", '<path d="M10.4 13.6a3.9 3.9 0 0 0 5.5 0l3.3-3.3a3.9 3.9 0 0 0-5.5-5.5l-1.4 1.4"/><path d="M13.6 10.4a3.9 3.9 0 0 0-5.5 0l-3.3 3.3a3.9 3.9 0 0 0 5.5 5.5l1.4-1.4"/>'),
    ("linkoff", "연결 끊기", "LinkOff", '<path d="M13.8 6.2l.1-.1a3.9 3.9 0 0 1 5.5 5.5l-2 2M10.2 17.8l-.1.1a3.9 3.9 0 0 1-5.5-5.5l2-2M4 4l16 16"/>'),
    ("tune", "앱 설정", "Tune", '<path d="M3.5 7h9.5M18.5 7h2M3.5 17h2M11 17h9.5"/>' + '<path d="M15.8 4.2l2.8 2.8-2.8 2.8-2.8-2.8z"/><path d="M8.2 14.2l2.8 2.8-2.8 2.8-2.8-2.8z"/>'),
    ("gear", "프로젝트 설정", "Settings", _gear()),
    # ── 파일 · 정리
    ("archive", "보관", "Archive", '<path d="M3.5 4.5h17v4h-17zM5 8.5v11.5h14V8.5M10 12h4"/>'),
    ("unarchive", "되돌리기", "Unarchive", '<path d="M3.5 4.5h17v4h-17zM5 8.5v11.5h14V8.5M12 17.5v-5.2M9.6 14.6l2.4-2.4 2.4 2.4"/>'),
    ("delete", "삭제", "Delete", _BIN + '<path d="M10.2 10.5v6.5M13.8 10.5v6.5"/>'),
    ("delete_f", "영구 삭제", "DeleteForever", _BIN + '<path d="M9.8 11l4.4 5.6M14.2 11l-4.4 5.6"/>'),
    ("share", "파일로 내보내기", "IosShare", '<path d="M12 3.5v11M8.2 7.3L12 3.5l3.8 3.8M8.5 10H5.5v10.5h13V10h-3"/>'),
    ("fileopen", "파일 열기", "FileOpen", '<path d="M3.5 5h6l2 2h8v3.5"/><path d="M3.5 5v14.5h14l3-9H7l-3.5 9"/>'),
    ("openin", "열기", "OpenInNew", '<path d="M13.5 4h6.5v6.5M20 4l-9 9M18 14v6H4V6h6"/>'),
    ("copy", "복사", "ContentCopy", '<path d="M8.5 8.5h11v12h-11zM15.5 8.5v-5h-12v12h5"/>'),
    # ── 저장 · 알림
    ("cloud", "저장됨", "CloudDone", f'<path d="{_CLOUD}"/><path d="M9.5 14.1l2 2 3.6-3.6"/>'),
    ("sync", "저장 중", "Sync", '<path d="M19 12a7 7 0 0 1-12.3 4.6M5 12a7 7 0 0 1 12.3-4.6"/><path d="M17.6 3.6v4h-4M6.4 20.4v-4h4"/>'),
    ("error", "저장 실패", "ErrorOutline", '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.2v6"/>' + _dm(12, 16.4, 1.3)),
    ("info", "정보", "Info", '<circle cx="12" cy="12" r="8.5"/><path d="M12 10.8v5.8"/>' + _dm(12, 7.8, 1.3)),
    ("help", "단서 · 도움말", "HelpOutline", '<circle cx="12" cy="12" r="8.5"/><path d="M9.5 9.6a2.6 2.6 0 1 1 3.6 2.4c-.8.4-1.1.9-1.1 1.8v.6"/>' + _dm(12, 16.9, 1.2)),
    # ── 위키 분류
    ("person", "인물", "Person", '<circle cx="12" cy="8.2" r="3.8"/><path d="M4.5 20.5c.8-4 3.8-6.4 7.5-6.4s6.7 2.4 7.5 6.4"/>'),
    ("flag", "국가", "Flag", '<path d="M5.5 21V3.5M5.5 4.5h12.5l-2.7 4 2.7 4H5.5"/>'),
    ("shield", "세력", "Shield", '<path d="M12 3.5l7.5 3v5.6c0 4.4-3.1 7.3-7.5 8.9-4.4-1.6-7.5-4.5-7.5-8.9V6.5z"/>'),
    ("place", "장소", "Place", '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/>' + _dm(12, 10, 2)),
    ("pets", "분류 · 동물", "Pets", '<path d="M12 13.2c-2.8 0-5.5 3.3-5.5 5.4 0 1.3 1 1.9 2.3 1.9 1.2 0 2-.6 3.2-.6s2 .6 3.2.6c1.3 0 2.3-.6 2.3-1.9 0-2.1-2.7-5.4-5.5-5.4z"/><path d="M8.6 5.2l1.3 1.6-1.3 1.6-1.3-1.6zM15.4 5.2l1.3 1.6-1.3 1.6-1.3-1.6zM4.6 9.6l1.3 1.6-1.3 1.6-1.3-1.6zM19.4 9.6l1.3 1.6-1.3 1.6-1.3-1.6z"/>'),
    ("diamond", "분류 · 보석", "Diamond", '<path d="M7 4.5h10l3.5 5L12 20 3.5 9.5zM3.5 9.5h17M9.5 4.5L8 9.5l4 10.5 4-10.5-1.5-5"/>'),
    ("label", "기타 분류", "Label", '<path d="M3.5 6.5h12l5 5.5-5 5.5h-12z"/>'),
    ("category", "분류", "Category", '<path d="M12 3.5l4.6 7.5H7.4z"/><circle cx="17" cy="17" r="3.5"/><path d="M3.5 13.5h7v7h-7z"/>'),
    # ── 원고 · 위키 편집
    ("send", "보내기", "Send", '<path d="M3.5 4.2l17.2 7.8-17.2 7.8 2.6-7.8z" fill="currentColor" stroke="none"/>'),
    ("pin", "고정", "PushPin", '<path d="M8.8 3.5h6.4l-1.1 5.3 3.4 3.7H6.5l3.4-3.7zM12 12.5v8.5"/>'),
    ("note", "메모", "StickyNote2", '<path d="M4 4h16v10.6L14.6 20H4zM14.6 20v-5.4H20"/>'),
    ("hub", "노드", "Hub", '<circle cx="12" cy="12" r="2.6"/><circle cx="5" cy="5.5" r="1.8"/><circle cx="19" cy="5.5" r="1.8"/><circle cx="12" cy="20" r="1.8"/><path d="M6.3 6.8l3.8 3.4M17.7 6.8l-3.8 3.4M12 14.6v3.6"/>'),
    ("chapter", "장", "HistoryEdu", '<path d="M20 4c-6 1-11 5-13 12l-2 4.5M20 4c-1 4-3 7-7 9M9.4 14.6l2.5 2.4"/>'),
    ("addbox", "블록 넣기", "AddBox", '<path d="M4 4h16v16H4zM12 8v8M8 12h8"/>'),
    ("sup", "각주", "Superscript", '<path d="M4 8.5l7.5 10.5M11.5 8.5L4 19"/><path d="M15 5.4a2 2 0 0 1 4 .4c0 1.7-4 2.6-4 4.7h4"/>'),
    ("swap", "유형 변경", "SwapHoriz", '<path d="M4 8.5h15.2M15.6 4.9l3.6 3.6-3.6 3.6M20 15.5H4.8M8.4 11.9l-3.6 3.6 3.6 3.6"/>'),
    ("kbhide", "키보드 내리기", "KeyboardHide", '<path d="M3.5 4h17v10h-17zM6.5 7h1.5M10.5 7H12M14.5 7H16M6.5 10.5h11M9 17l3 3 3-3"/>'),
    ("attach", "첨부", "AttachFile", '<path d="M16.5 7.5v8.5a4.5 4.5 0 0 1-9 0V6.5a3 3 0 0 1 6 0v9a1.5 1.5 0 0 1-3 0V8"/>'),
    ("quote", "인용", "FormatQuote", '<path d="M4.5 17.5l2.5-5H4.5V6.5h6v6l-2.5 5zM13.5 17.5l2.5-5h-2.5V6.5h6v6l-2.5 5z"/>'),
    ("rename", "제목 수정", "DriveFileRenameOutline", '<path d="M4.5 16.5l.7-3.2 8.6-8.6 2.5 2.5-8.6 8.6zM11.5 20h9"/>'),
    # ── 표지 · 인물 · 연결
    ("image", "표지 · 그림", "Image", '<path d="M3.5 5h17v14h-17zM3.5 16l5-5 4 4 3-3 5 5"/>' + _dm(16, 8.8, 1.3)),
    ("photos", "사진 고르기", "PhotoLibrary", '<path d="M7.5 3.5h13v13h-13zM3.5 7.5v13h13M7.5 13.5l3.5-3.5 3 3 2-2 4.5 4.5"/>'),
    ("person_add", "인물 넣기", "PersonAdd", '<circle cx="9.5" cy="8.2" r="3.6"/><path d="M3 20.5c.7-3.8 3.4-6 6.5-6s5.8 2.2 6.5 6M18.5 7.5v6M15.5 10.5h6"/>'),
    ("eye", "미리 보기", "Visibility", '<path d="M2.5 12S6 5.8 12 5.8 21.5 12 21.5 12 18 18.2 12 18.2 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>'),
    ("wifi", "같은 와이파이", "Wifi", '<path d="M3 9.5a13 13 0 0 1 18 0M6 12.8a8.6 8.6 0 0 1 12 0M9 16a4.2 4.2 0 0 1 6 0"/>' + _dm(12, 19, 1.4)),
    ("public", "세계", "Public", '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.3 3.6 5.1 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.1-3.6-8.5S9.6 5.8 12 3.5z"/>'),
    ("bookmark", "표식", "Bookmark", '<path d="M6.5 3.5h11v17L12 16.5l-5.5 4z"/>'),
]
ICON_MAP = {k: (n, m, s) for k, n, m, s in ICONS}
for _k, _n, _m, _s in ICONS:
    IC.setdefault("va_p_" + _k, _s)


def vi(name, size=19, sw=None, cls=""):
    """이 변형의 아이콘. size는 화면 px(폭 300 틀에서 24dp = 19px). 선 굵기는 dp 크기 기준 표(SW)에서."""
    body = ICON_MAP[name][2]
    if sw is None:
        dp = size / K
        sw = SW[18] if dp < 21 else (SW[24] if dp < 28 else SW[32])
    c = f' class="va-p-i {cls}"' if cls else ' class="va-p-i"'
    return (f'<svg{c} aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="4">{body}</svg>')


def vi_dp(name, dp, cls=""):
    """아이콘 구역 — 1:1(dp = px)로 그린다."""
    return (f'<svg class="va-p-i {cls}" aria-hidden="true" width="{dp}" height="{dp}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{SW[dp]}" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="4">{ICON_MAP[name][2]}</svg>')


# ═════════════════════════════ CSS ═════════════════════════════
CSS = r"""
/* ═════ 변형 A · 부품(va-p-) ═════ */
/* 변수 보정 — 밝게의 3단 글 #7a7a7a는 아이보리 위 3.8:1이라 #6b6b6b(4.7:1)로. 누르는 것의 테(입력 · 체크 · 스위치)는 3:1 넘게 --va-ln3 */
.va-p-v{--va-in:#12131b;--va-ln3:rgba(238,238,238,.46);--va-wash:rgba(238,238,238,.10);--va-acc:#C4B8F4;--va-mk:#A08F7C}
.ph.lt .va-p-v,.va-p-v.lt{--va-in:#fcfcfc;--v4-t3:#6b6b6b;--va-ln3:rgba(32,32,32,.52);--va-wash:rgba(32,32,32,.08);--va-acc:#4B3AA6;--va-mk:#A08F7C}
.va-p-v button{background:none;padding:0;margin:0;outline:none;-webkit-tap-highlight-color:transparent}
.va-p-v .va-p-i{display:block;flex:none}

/* ── 판(휴대폰 밖 견본) ── */
.va-p-fig{margin:0;display:flex;flex-direction:column;gap:10px}
.va-p-pl{display:flex;border-radius:6px;overflow:hidden;box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent)}
.va-p-hf{flex:1 1 0;min-width:0;position:relative;padding:28px 16px 18px;box-sizing:border-box}
.va-p-hf.va-p-dk{background:linear-gradient(180deg,#1b1c2a,#16171f);--va-bg:#1a1b28}
.va-p-hf.va-p-lt{background:#F4F1EA;--va-bg:#F4F1EA}
.va-p-hf>.va-p-md{position:absolute;right:10px;top:7px;font:400 9px/1 var(--fsr);letter-spacing:.08em;color:var(--v4-t3)}
.va-p-cap{font-size:12.5px;line-height:1.5;max-width:100%}
.va-p-cap>b{display:block;font-size:13.5px;font-weight:600}
.va-p-cap>span{display:block;color:var(--ink2);margin-top:2px;max-width:980px}
table.va-p-spec{border-collapse:collapse;font-size:11.5px;line-height:1.45;margin-top:8px;width:100%}
table.va-p-spec th,table.va-p-spec td{border-top:1px solid var(--ln);padding:4px 8px 4px 0;text-align:left;vertical-align:top}
table.va-p-spec th{font-weight:600;color:var(--ink2);font-size:11px}
table.va-p-spec td:first-child{white-space:nowrap;font-weight:500}
table.va-p-spec code{font-size:.92em}
.va-p-tag{display:inline-block;font:500 9px/1.3 var(--fs);padding:1px 5px;border:1px dashed currentColor;color:var(--v4-t3);margin-left:6px;vertical-align:1px;white-space:nowrap}

/* 상태 격자 — 왼쪽 상태 이름, 오른쪽 견본 */
.va-p-grid{display:grid;grid-template-columns:52px repeat(var(--c,3),minmax(0,1fr));gap:10px 10px;align-items:center}
.va-p-grid>.va-p-rh{font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.02em}
.va-p-grid>.va-p-ch{font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3);text-align:center}
.va-p-grid>.va-p-c{display:flex;justify-content:center;align-items:center;min-height:38px}
.va-p-stack{display:flex;flex-direction:column;gap:10px}
.va-p-rowx{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.va-p-sw{display:flex;flex-direction:column;align-items:center;gap:5px}
.va-p-sw.full{align-items:stretch}.va-p-sw.full>.v4-toast+i{margin-top:3px;padding-left:16px}.va-p-sw.full>i{text-align:left}
.va-p-sw>i{font:400 9px/1.2 var(--fsr);font-style:normal;color:var(--v4-t3);white-space:nowrap}
.va-p-sub{font:400 10px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.04em;margin:4px 0 6px}
.va-p-stack>.va-p-sub{margin:4px 0 -4px}
.va-p-sep{height:1px;background:var(--v4-ln);margin:4px 0}

/* ── 상태 공통 ── 눌림 = 글자색 10%(어둡게) · 8%(밝게) 덮개 / 포커스 = 남청 2px / 끔 = 0.38 */
.va-p-v .is-off{opacity:.38;pointer-events:none}

/* ① 위 막대(판 안에서는 흐름 배치) */
.va-p-hf .v4-top{position:relative;top:auto;left:auto;right:auto;margin:0 -12px}
.va-p-v .v4-top .ld{border-radius:50%;transition:background-color .1s;color:var(--v4-t1)}
.va-p-v .v4-top .tt b{font-size:15px}
.va-p-v .v4-top .va-p-rt{display:flex;align-items:center;flex:none}
.va-p-save{display:flex;align-items:center;gap:3px;height:38px;padding:0 6px;font:500 9px/1 var(--fs);color:var(--v4-t2);white-space:nowrap}
.va-p-save.is-err{color:var(--v4-danger)}

/* ② 아이콘 단추 — 38px(48dp) 칸, 그림 19px(24dp) */
.va-p-v .va-p-ib{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--v4-t2);flex:none;cursor:pointer;
  transition:background-color .1s cubic-bezier(.2,0,0,1),box-shadow .1s}
.va-p-v .va-p-ib.is-pr,.va-p-v .va-p-ib:active{background:var(--va-wash)}
.va-p-v .va-p-ib.is-fo,.va-p-v .va-p-ib:focus-visible{box-shadow:inset 0 0 0 2px var(--v4-curbar)}
.va-p-v .va-p-ib.on{color:var(--v4-gold)}
.va-p-v .va-p-ib.t1{color:var(--v4-t1)}

/* ③ 알약 — v4_kit 알약 위에 상태만 더한다 */
.va-p-v .v4-pill{cursor:pointer;transition:filter .15s}
.va-p-v .v4-pill>span{transition:box-shadow .1s cubic-bezier(.2,0,0,1)}
.va-p-v .v4-pill>span::before,.va-p-v .v4-pill>span::after{transition:transform .1s cubic-bezier(.2,0,0,1)}
.va-p-v .v4-pill.is-pr>span,.va-p-v .v4-pill:active>span{box-shadow:inset 0 0 0 99px color-mix(in srgb,currentColor 12%,transparent)}
.va-p-v .v4-pill.is-pr>span::before,.va-p-v .v4-pill:active>span::before{transform:translateX(-2px) rotate(45deg)}
.va-p-v .v4-pill.is-pr>span::after,.va-p-v .v4-pill:active>span::after{transform:translateX(2px) rotate(45deg)}
.va-p-v .v4-pill.is-fo,.va-p-v .v4-pill:focus-visible{--b:var(--v4-curbar)!important;padding:2px}
.va-p-v .v4-pill.is-fo>span,.va-p-v .v4-pill:focus-visible>span{height:34px}
.va-p-v .v4-pill.is-off>span::before,.va-p-v .v4-pill.is-off>span::after{display:none}
.va-p-v .v4-pill.nod>span::before,.va-p-v .v4-pill.nod>span::after{display:none}
/* 글 단추(앱 TextButton — 확인 창 밖) */
.va-p-v .va-p-tb{height:38px;display:inline-flex;align-items:center;gap:2px;padding:0 6px 0 10px;font:400 11px/1 var(--fs);color:var(--v4-t2);cursor:pointer;transition:background-color .1s}
.va-p-v .va-p-tb.is-pr,.va-p-v .va-p-tb:active{background:var(--va-wash)}
.va-p-v .va-p-tb.is-fo,.va-p-v .va-p-tb:focus-visible{box-shadow:inset 0 0 0 2px var(--v4-curbar)}

/* ④ 떠 있는 단추 — 작은 것 = 가로 육각 44×44(56dp), 확장 = 알약 44px. 앱 CvFab은 흰 면(보조) · InkFab은 먹 채움(주) 그대로 */
.va-p-v .v4-pill.va-p-fab{filter:drop-shadow(0 4px 8px rgba(0,0,0,.5))}
.va-p-v .v4-pill.va-p-fab:not(.pr){--f:var(--v4-pn)}
.va-p-v.lt .v4-pill.va-p-fab,.ph.lt .va-p-v .v4-pill.va-p-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.16))}
.va-p-v .v4-pill.va-p-fab>span{height:42px;padding:0 24px}
.va-p-v .v4-pill.va-p-fab.sq>span{width:46px;padding:0}
.va-p-v .v4-pill.va-p-fab.sq>span::before,.va-p-v .v4-pill.va-p-fab.sq>span::after{display:none}
.va-p-v .v4-pill.va-p-fab.is-fo>span,.va-p-v .v4-pill.va-p-fab:focus-visible>span{height:40px}
.va-p-v .v4-pill.va-p-fab.sq.is-fo>span,.va-p-v .v4-pill.va-p-fab.sq:focus-visible>span{width:44px}

/* ⑤ 분류 칩 — 작은 육각 25px(32dp), 누르는 칸은 위아래 6.5px 더해 38px */
.va-p-tt{display:inline-flex;padding:6.5px 0;cursor:pointer}
.va-p-v .v4-pill.va-p-chip{clip-path:polygon(8px 0,calc(100% - 8px) 0,100% 50%,calc(100% - 8px) 100%,8px 100%,0 50%);--b:var(--va-ln3);--f:transparent;--t:var(--v4-t2)}
.va-p-v .v4-pill.va-p-chip>span{height:23px;padding:0 13px;gap:4px;font:500 11px/1 var(--fs);
  clip-path:polygon(7.6px 0,calc(100% - 7.6px) 0,100% 50%,calc(100% - 7.6px) 100%,7.6px 100%,0 50%);background:var(--v4-solid)}
.va-p-v .va-p-hf .v4-pill.va-p-chip>span{background:var(--va-bg)}
.va-p-v .v4-pill.va-p-chip>span::before,.va-p-v .v4-pill.va-p-chip>span::after{display:none}
.va-p-v .v4-pill.va-p-chip em{font-style:normal;color:var(--v4-t3);font-variant-numeric:tabular-nums}
.va-p-v .v4-pill.va-p-chip.on{--b:var(--v4-gold);--t:var(--v4-t1)}
.va-p-v .v4-pill.va-p-chip.on em{color:var(--v4-t2)}
.va-p-v .v4-pill.va-p-chip.is-fo>span,.va-p-v .v4-pill.va-p-chip:focus-visible>span{height:21px}
.va-p-chips{display:flex;gap:6px;flex-wrap:wrap}

/* ⑥ 고르기 막대(앱 CvSegmented · 탭 자리) — 직사각 칸(게임 일정 탭), 고른 칸 = 금 테 */
.va-p-seg{display:flex;gap:2px;padding:2px;border:1px solid var(--v4-ln2);box-sizing:border-box}
.va-p-v .va-p-seg button{flex:1;height:33px;font:500 11px/1 var(--fs);color:var(--v4-t2);cursor:pointer;position:relative;
  transition:background-color .1s,box-shadow .15s cubic-bezier(.2,0,0,1),color .15s}
.va-p-v .va-p-seg button.on{color:var(--v4-t1);box-shadow:inset 0 0 0 1px var(--v4-gold);font-weight:600}
.va-p-v .va-p-seg button.is-pr,.va-p-v .va-p-seg button:active{background:var(--va-wash)}
.va-p-v .va-p-seg button.is-fo,.va-p-v .va-p-seg button:focus-visible{box-shadow:inset 0 0 0 2px var(--v4-curbar)}
.va-p-seg.is-off{opacity:.38}

/* ⑦ 목록 줄 */
.va-p-v .v4-row{transition:background-color .1s,box-shadow .15s;cursor:pointer}
.va-p-v .v4-row .ico{color:var(--v4-t2)}
.va-p-v .v4-row .tx{font-size:11.5px}
.va-p-v .v4-row.is-pr,.va-p-v .v4-row:active{background:color-mix(in srgb,var(--v4-t1) 8%,transparent)}
.va-p-v .v4-row.is-sel{border-color:transparent;box-shadow:0 0 0 1px var(--v4-gold)}
.va-p-v .v4-row.is-fo{box-shadow:inset 0 0 0 2px var(--v4-curbar)}
.va-p-v .v4-row.v4-cur{border-color:transparent}
.va-p-v .v4-row .va-p-ch{color:var(--v4-t3)}
.va-p-v .v4-row.lift{border:1.5px solid var(--v4-t1);background:var(--v4-pn);filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))}
.va-p-v.lt .v4-row.lift,.ph.lt .va-p-v .v4-row.lift{filter:drop-shadow(0 5px 8px rgba(0,0,0,.14))}
.va-p-v .va-p-grip{width:30px;align-self:stretch;display:grid;place-items:center;color:var(--v4-t3);margin-left:-6px;flex:none;cursor:grab}
.va-p-cv{flex:none;border:1px solid var(--v4-ln2);line-height:0;width:31px;height:42px;box-sizing:border-box;overflow:hidden}
.va-p-cv svg{display:block}
.va-p-v .v4-row .tx b{display:block;font:400 12.5px/1.3 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.va-p-v .v4-row .tx i{font-size:9.5px;line-height:1.35;color:var(--v4-t3)}
.va-p-v .v4-row .tx.ss{font-size:12px;color:var(--v4-t1)}
.va-p-v .v4-row .tx.ss i{font-size:9.5px}
.va-p-badge{width:25px;height:25px;border:1px solid var(--v4-ln2);display:grid;place-items:center;color:var(--v4-t2);flex:none;box-sizing:border-box}
.va-p-card{border:1px solid var(--v4-ln);background:var(--v4-row);padding:9px 10px 10px;display:flex;flex-direction:column;gap:3px;cursor:pointer;transition:background-color .1s}
.va-p-card .k{display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--v4-t3)}
.va-p-card b{font:400 13.5px/1.35 var(--fsr);color:var(--v4-t1);display:flex;align-items:center;gap:4px}
.va-p-card b .va-p-i{color:var(--v4-gold)}
.va-p-card p{margin:0;font-size:11px;line-height:1.55;color:var(--v4-t2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}

/* ⑧ 입력칸 · 찾기 칸 */
.va-p-v .v4-in{border-color:var(--va-ln3);transition:border-color .15s cubic-bezier(.2,0,0,1)}
.va-p-hf .v4-in .lb{background:var(--va-bg)}
.va-p-v .v4-in.on,.va-p-v .v4-in:focus-within{border-color:var(--v4-gold);box-shadow:inset 0 0 0 .5px var(--v4-gold)}
.va-p-v .v4-in:focus-within .lb{color:var(--v4-gold)}
.va-p-v .v4-in.is-err{border-color:var(--v4-danger);box-shadow:inset 0 0 0 .5px var(--v4-danger)}
.va-p-v .v4-in.is-err .lb{color:var(--v4-danger)}
.va-p-v .v4-in .va-p-mono{font-family:ui-monospace,Menlo,monospace;font-size:11.5px;letter-spacing:.04em}
.va-p-v .v4-in .cur{background:var(--v4-gold)}
.va-p-v .v4-in input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--v4-t1);caret-color:var(--v4-gold);padding:0;height:40px}
.va-p-v .v4-in input::placeholder{color:var(--v4-t3)}
.va-p-v .v4-in+.va-p-cnt{margin-top:3px}
.va-p-cnt{display:flex;justify-content:flex-end;align-items:center;gap:4px;font-size:9px;color:var(--v4-t3);font-variant-numeric:tabular-nums}
.va-p-v .v4-in+.v4-in{margin-top:14px}
/* 찾기 칸 = 양 끝 뾰족한 칸(알약과 같은 꼴, 칸이므로 안쪽 마름모 점 없음) */
.va-p-v .v4-pill.va-p-sf{--b:var(--va-ln3);--f:var(--va-in);--t:var(--v4-t1);display:block;width:100%;cursor:text}
.va-p-v .v4-pill.va-p-sf>span{justify-content:flex-start;gap:8px;height:42px;padding:0 3px 0 16px;font:400 11.5px/1 var(--fs)}
.va-p-v .v4-pill.va-p-sf>span::before,.va-p-v .v4-pill.va-p-sf>span::after{display:none}
.va-p-v .v4-pill.va-p-sf .va-p-i{color:var(--v4-t2)}
.va-p-v .v4-pill.va-p-sf .ph0{flex:1;color:var(--v4-t3)}
.va-p-v .v4-pill.va-p-sf .vl{flex:1;color:var(--v4-t1)}
.va-p-v .v4-pill.va-p-sf input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--v4-t1);caret-color:var(--v4-gold);padding:0}
.va-p-v .v4-pill.va-p-sf input::placeholder{color:var(--v4-t3)}
.va-p-v .v4-pill.va-p-sf.on,.va-p-v .v4-pill.va-p-sf:focus-within{--b:var(--v4-gold);padding:1.5px}
.va-p-v .v4-pill.va-p-sf.on>span,.va-p-v .v4-pill.va-p-sf:focus-within>span{height:41px}
.va-p-v .v4-pill.va-p-sf .va-p-ib{width:38px;height:38px;color:var(--v4-t1)}

/* ⑨ 스위치 · 체크 · 라디오 */
.va-p-v .va-p-swc{position:relative;width:41px;height:25px;flex:none;cursor:pointer;background:var(--va-ln3);padding:1px;box-sizing:border-box;
  clip-path:polygon(7px 0,calc(100% - 7px) 0,100% 50%,calc(100% - 7px) 100%,7px 100%,0 50%);transition:background-color .15s}
.va-p-v .va-p-swc::before{content:"";position:absolute;inset:1px;background:var(--va-bg,var(--v4-pn));
  clip-path:polygon(6.6px 0,calc(100% - 6.6px) 0,100% 50%,calc(100% - 6.6px) 100%,6.6px 100%,0 50%);transition:background-color .15s}
.va-p-v .va-p-swc::after{content:"";position:absolute;top:50%;left:9px;width:9px;height:9px;margin-top:-4.5px;box-sizing:border-box;
  border:1.5px solid var(--v4-t2);transform:rotate(45deg);transition:left .15s cubic-bezier(.2,0,0,1),width .15s,height .15s,margin .15s,background-color .15s,border-color .15s}
.va-p-v .va-p-swc.on{background:var(--v4-gold)}
.va-p-v .va-p-swc.on::before{background:color-mix(in srgb,var(--v4-gold) 18%,var(--va-bg,var(--v4-pn)))}
.va-p-v .va-p-swc.on::after{left:22px;width:12px;height:12px;margin-top:-6px;background:var(--v4-t1);border-color:var(--v4-t1)}
.va-p-v .va-p-swc.is-pr::after,.va-p-v .va-p-swc:active::after{width:13px;height:13px;margin-top:-6.5px}
.va-p-v .va-p-swc.is-fo,.va-p-v .va-p-swc:focus-visible{background:var(--v4-curbar);padding:2px}
.va-p-v .va-p-swc.is-fo::before,.va-p-v .va-p-swc:focus-visible::before{inset:2px}
.va-p-v .va-p-chk{width:14px;height:14px;border:1.5px solid var(--v4-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;transition:border-color .15s}
.va-p-v .va-p-chk svg{width:11px;height:11px;stroke:var(--v4-t1);stroke-width:1.8;fill:none;stroke-dasharray:16;stroke-dashoffset:16;transition:stroke-dashoffset .15s cubic-bezier(.2,0,0,1)}
.va-p-v .on>.va-p-chk,.va-p-v .va-p-chk.on{border-color:var(--v4-gold)}
.va-p-v .on>.va-p-chk svg,.va-p-v .va-p-chk.on svg{stroke-dashoffset:0}
.va-p-v .va-p-rad{width:16px;height:16px;border-radius:50%;border:1.5px solid var(--v4-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;transition:border-color .15s}
.va-p-v .va-p-rad::after{content:"";width:6px;height:6px;background:var(--v4-t1);transform:rotate(45deg) scale(0);transition:transform .15s cubic-bezier(.2,0,0,1)}
.va-p-v .on>.va-p-rad,.va-p-v .va-p-rad.on{border-color:var(--v4-gold)}
.va-p-v .on>.va-p-rad::after,.va-p-v .va-p-rad.on::after{transform:rotate(45deg) scale(1)}
.va-p-ctl{width:38px;height:38px;display:grid;place-items:center;border-radius:50%;flex:none;cursor:pointer;transition:background-color .1s}
.va-p-v .va-p-ctl.is-pr,.va-p-v .va-p-ctl:active{background:var(--va-wash)}
.va-p-v .va-p-ctl.is-fo,.va-p-v .va-p-ctl:focus-visible{box-shadow:inset 0 0 0 2px var(--v4-curbar)}
.va-p-v .va-p-set{display:flex;align-items:center;gap:10px;min-height:44px;padding:4px 2px;cursor:pointer}
.va-p-v .va-p-set .tx{flex:1;min-width:0;font-size:12px;color:var(--v4-t1);line-height:1.35}
.va-p-v .va-p-set .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);margin-top:1px}
.va-p-v .va-p-rr{display:flex;gap:6px;align-items:flex-start;padding:7px 8px;border:1px solid var(--v4-ln);background:var(--v4-row);cursor:pointer;transition:box-shadow .15s}
.va-p-v .va-p-rr+.va-p-rr{margin-top:5px}
.va-p-v .va-p-rr.on{border-color:transparent;box-shadow:0 0 0 1px var(--v4-gold)}
.va-p-v .va-p-rr .va-p-rad{margin:2px 4px 0}
.va-p-v .va-p-rr .tx{flex:1;font-size:11px;color:var(--v4-t1);line-height:1.4}
.va-p-v .va-p-rr .tx b{display:block;font-weight:600}
.va-p-v .va-p-rr .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2)}
.va-p-v .va-p-rr .tx i+i{color:var(--v4-t3)}

/* ⑩ 진행 표시 — 가는 고리(1.5dp) + 머리의 작은 마름모. 도는 것은 불러오는 동안만(기능 표시) */
.va-p-spin{width:30px;height:30px;position:relative;flex:none}
.va-p-spin svg{width:100%;height:100%;animation:va-p-rot 1.1s linear infinite}
.va-p-spin.st svg{animation:none}
@keyframes va-p-rot{to{transform:rotate(360deg)}}

/* ⑪ 개수 숫자 */
.va-p-v .v4-num{font-size:34px}
.va-p-cntrow{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2)}
.va-p-cntrow .v4-num{font-size:26px;margin-right:8px}
.va-p-trail{font-size:9.5px;color:var(--v4-t2);font-variant-numeric:tabular-nums}

/* ⑫ 그 밖의 부품 */
.va-p-av{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font:400 12px/1 var(--fsr);color:var(--v4-t1);background:var(--v4-pn);box-shadow:0 0 0 1px var(--v4-ln2);flex:none}
.va-p-av.on{box-shadow:0 0 0 2px var(--va-acc)}
.va-p-sl{font:400 10px/1.3 var(--fsr);color:var(--v4-t2);display:flex;align-items:center;gap:7px;letter-spacing:.02em}
.va-p-sl::before{content:"";width:5px;height:5px;background:var(--v4-t3);transform:rotate(45deg);flex:none}
.va-p-slider{position:relative;height:38px;display:flex;align-items:center}
.va-p-slider .tr{position:absolute;left:0;right:0;height:1px;background:var(--va-ln3)}
.va-p-slider .ac{position:absolute;left:0;height:1.5px;background:var(--v4-t1)}
.va-p-slider .th{position:absolute;width:12px;height:12px;margin-left:-6px;background:var(--v4-t1);transform:rotate(45deg)}
.va-p-slider .th.is-pr{box-shadow:0 0 0 6px var(--va-wash)}
.va-p-hl{height:1px;background:var(--v4-ln)}
.va-p-send{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--va-acc);color:#1b1c2a;flex:none}
.va-p-v.lt .va-p-send,.ph.lt .va-p-send{color:#F4F1EA}
.va-p-send.is-off{background:var(--v4-pn);color:var(--v4-t3);opacity:1;box-shadow:0 0 0 1px var(--v4-ln)}

/* ── 휴대폰 안: 메뉴 · 시트 · 확인 창 · 알림 ── */
.va-p-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:4px 13px 0;overflow:hidden}
.va-p-mn{width:190px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.5);transform-origin:top right}
.ph.lt .va-p-mn{box-shadow:0 12px 26px rgba(0,0,0,.16)}
.va-p-v .va-p-mn .v4-row{background:none;border-color:transparent;font-size:11.5px;padding-left:8px;margin:0}
.va-p-v .va-p-mn .v4-row.is-pr{background:color-mix(in srgb,var(--v4-t1) 8%,transparent)}
.va-p-mn hr{border:0;height:1px;background:var(--v4-ln);margin:3px 6px}
.va-p-live .va-p-mn{display:none}
.va-p-live .va-p-mn.on{display:block}
.va-p-live .va-p-mn.on.anim{animation:va-p-mnin .15s cubic-bezier(.2,0,0,1)}
@keyframes va-p-mnin{from{clip-path:inset(0 0 100% 0);opacity:.4}to{clip-path:inset(0 0 0 0);opacity:1}}
.va-p-sheet .v4-band{font-size:17px}
.va-p-dlg{top:50%;transform:translateY(-50%)}
.va-p-dlg .v4-band{font-size:15px;line-height:1.55}
.va-p-pchip{display:flex;align-items:center;gap:8px;margin-top:12px;padding:6px 8px;border:1px solid var(--v4-ln);font:400 12px var(--fsr)}
/* 붓질 띠가 그어지며 나타남(시트 · 확인 창 제목) — 붓을 왼쪽에서 오른쪽으로 450ms(va.band.draw) */
.va-p-go .v4-band{animation:va-p-brush .45s cubic-bezier(.05,.7,.1,1) .15s both}
@keyframes va-p-brush{from{background-size:0% 72%}to{background-size:100% 72%}}
.va-p-go .v4-sheet{animation:va-p-rise .45s cubic-bezier(.05,.7,.1,1) both}
@keyframes va-p-rise{from{transform:translateY(100%)}to{transform:none}}
/* 괘선 사이 알림 — 위 · 아래 괘선이 가운데에서 양쪽으로 그어지고(300ms, va.rule.draw) 글이 뒤따른다 */
.va-p-v .v4-toast .rl{transform-origin:50% 50%}
.va-p-v .v4-toast.static{left:auto;right:auto}
.va-p-tgo .v4-toast .rl{animation:va-p-rule .3s cubic-bezier(.2,0,0,1) both}
.va-p-tgo .v4-toast .rl::after{animation:va-p-pop .12s .2s both}
.va-p-tgo .v4-toast b,.va-p-tgo .v4-toast .v4-pill{animation:va-p-fade .15s .12s both}
.va-p-tgo .v4-toast{animation:va-p-bg .2s both}
@keyframes va-p-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes va-p-pop{from{transform:rotate(45deg) scale(0)}to{transform:rotate(45deg) scale(1)}}
@keyframes va-p-fade{from{opacity:0}to{opacity:1}}
@keyframes va-p-bg{from{background-color:transparent}}
.va-p-live .v4-toast.off{opacity:0;transition:opacity .15s}

/* 동작 줄이기 — 즉시 또는 투명도만 */
.va-p-rm .va-p-go .v4-band,.va-p-rm .va-p-go .v4-sheet,.va-p-rm .va-p-tgo .v4-toast .rl,.va-p-rm .va-p-tgo .v4-toast .rl::after,
.va-p-rm .va-p-live .va-p-mn.on.anim,.va-p-rm .va-p-tgo .v4-toast{animation:none!important}
.va-p-rm .va-p-tgo .v4-toast b,.va-p-rm .va-p-tgo .v4-toast .v4-pill{animation:va-p-fade .15s both!important}
.va-p-rm .va-p-v *,.va-p-rm .va-p-v *::before,.va-p-rm .va-p-v *::after{transition-duration:1ms!important}
.va-p-rm .va-p-spin svg{animation:none}
@media (prefers-reduced-motion:reduce){
  .va-p-go .v4-band,.va-p-go .v4-sheet,.va-p-tgo .v4-toast .rl,.va-p-tgo .v4-toast .rl::after,.va-p-live .va-p-mn.on.anim,.va-p-tgo .v4-toast{animation:none!important}
  .va-p-v *,.va-p-v *::before,.va-p-v *::after{transition-duration:1ms!important}
  .va-p-spin svg{animation:none}
}
body.rm .va-p-spin svg{animation:none}
body.rm .va-p-v *,body.rm .va-p-v *::before,body.rm .va-p-v *::after{transition-duration:1ms!important}
body.rm .va-p-go .v4-band,body.rm .va-p-go .v4-sheet,body.rm .va-p-tgo .v4-toast .rl,body.rm .va-p-tgo .v4-toast .rl::after,body.rm .va-p-live .va-p-mn.on.anim,body.rm .va-p-tgo .v4-toast{animation:none!important}

/* 미리보기 조작 줄(페이지 쪽) */
.va-p-ctlbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:12.5px;margin:4px 0 0}
.va-p-ctlbar button{font:inherit;font-size:12px;border:1px solid var(--ln);background:transparent;color:var(--ink);border-radius:14px;padding:3px 12px;cursor:pointer}
.va-p-ctlbar label{display:flex;gap:6px;align-items:center;color:var(--ink2)}

/* ═════ 아이콘 구역 ═════ */
.va-p-icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:0;background:#1a1b28;padding:1px 0 0 1px}
.va-p-icg.lt{background:#F4F1EA}
.va-p-icc{box-shadow:1px 0 0 rgba(238,238,238,.08),0 1px 0 rgba(238,238,238,.08),inset 1px 0 0 rgba(238,238,238,.08),inset 0 1px 0 rgba(238,238,238,.08)}
.va-p-icg.lt .va-p-icc{box-shadow:1px 0 0 rgba(32,32,32,.1),0 1px 0 rgba(32,32,32,.1),inset 1px 0 0 rgba(32,32,32,.1),inset 0 1px 0 rgba(32,32,32,.1)}
.va-p-icc{display:flex;flex-direction:column;align-items:center;gap:6px;padding:14px 6px 10px;text-align:center;background:#1a1b28;color:var(--v4-t1)}
.va-p-icg.lt .va-p-icc{background:#F4F1EA}
.va-p-icc b{font:500 10.5px/1.3 var(--fs);color:var(--v4-t1)}
.va-p-icc code{font:400 9px/1.2 ui-monospace,Menlo,monospace;color:var(--v4-t3);background:none;padding:0}
.va-p-icc .va-p-i{color:var(--v4-t1)}
.va-p-szr{display:grid;grid-template-columns:70px repeat(8,1fr);gap:8px 6px;align-items:center;justify-items:center}
.va-p-szr>.va-p-rh{justify-self:start;font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3)}
.va-p-szr .va-p-i{color:var(--v4-t1)}
.va-p-ist{display:flex;gap:18px;flex-wrap:wrap}
.va-p-ist .va-p-sw .va-p-i.t2{color:var(--v4-t2)}.va-p-ist .va-p-sw .va-p-i.t1{color:var(--v4-t1)}
.va-p-ist .va-p-sw .va-p-i.gd{color:var(--v4-gold)}.va-p-ist .va-p-sw .va-p-i.dg{color:var(--v4-danger)}
.va-p-ist .va-p-sw .va-p-i.ac{color:var(--va-acc)}.va-p-ist .va-p-sw .va-p-i.off{color:var(--v4-t2);opacity:.38}
.va-p-cmp{display:flex;gap:22px;align-items:center}
.va-p-cmp>div{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;flex:none}
.va-p-cmp svg{color:var(--v4-t1)}

/* ═════ 토큰 구역 ═════ */
table.va-p-tk{border-collapse:collapse;width:100%;font-size:12px;line-height:1.45}
table.va-p-tk th,table.va-p-tk td{border-top:1px solid var(--ln);padding:6px 10px 6px 0;text-align:left;vertical-align:middle}
table.va-p-tk th{font-size:11px;color:var(--ink2);font-weight:600}
table.va-p-tk td.smp{background:linear-gradient(180deg,#1b1c2a,#16171f);color:#eeeeee;padding:8px 12px;min-width:250px}
table.va-p-tk td.smp.lt{background:#F4F1EA;color:#202020}
table.va-p-tk code{font-size:.9em}
.va-p-sp{display:flex;align-items:center;gap:10px}
.va-p-sp i{display:block;height:10px;background:#3A4A8C;flex:none}
.va-p-rd{display:block;width:46px;height:30px;border:1px solid #8c8c94;box-sizing:border-box}
.va-p-sw2{display:inline-block;width:16px;height:16px;vertical-align:-3px;margin-right:6px;box-shadow:inset 0 0 0 1px rgba(127,127,127,.4)}
"""


# ═════════════════════════════ 조각 함수 ═════════════════════════════
def pb(label, kind="", icon=None, st="", cls="", attrs=""):
    """알약 단추. kind: pr(주) · ""(보조) · dg(위험). st: is-pr · is-fo · is-off."""
    i = vi(icon, 15) if icon else ""
    c = " ".join(x for x in ("v4-pill", kind, st, cls) if x)
    return f'<button class="{c}" {attrs}><span>{i}{label}</span></button>'


def ib(icon, st="", label="", cls="", attrs=""):
    c = " ".join(x for x in ("va-p-ib", st, cls) if x)
    return f'<button class="{c}" aria-label="{label}" {attrs}>{vi(icon, 19)}</button>'


def save(state):
    ic_, lb, c = {"ok": ("cloud", "저장됨", ""), "ing": ("sync", "저장 중", ""), "err": ("error", "저장 실패", " is-err")}[state]
    return f'<span class="va-p-save{c}">{vi(ic_, 13)}{lb}</span>'


def tbar(title, small="", lead="menu", right="", lead_st=""):
    """위 막대 — v4_kit 2단 머리 그대로, 아이콘만 이 변형 선."""
    ld = f'<span class="ld va-p-ib {lead_st}" role="button" tabindex="0">{vi(lead, 19)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    return f'<div class="v4-top">{ld}<span class="tt">{sm}<b>{title}</b></span><span class="va-p-rt">{right}</span></div>'


def sw(inner, label, full=False):
    return f'<div class="va-p-sw{" full" if full else ""}">{inner}<i>{label}</i></div>'


def spec(rows):
    h = "<tr><th>항목</th><th>값 (dp · sp)</th><th>폭 300 틀 (px)</th><th>색 · 토큰</th></tr>"
    return '<table class="va-p-spec">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


def plate(title, body, rows=None, desc="", w=1060, live=True):
    """같은 body 함수를 어둡게 · 밝게 두 번 찍는다."""
    dk = body(True)
    lt = body(False)
    lv = " va-p-live" if live else ""
    sp = spec(rows) if rows else ""
    return (f'<figure class="va-p-fig{lv}" style="width:{w}px;max-width:100%"><div class="va-p-pl">'
            f'<div class="va-p-hf va-p-dk v4-v va-p-v"><span class="va-p-md">어둡게 · 남흑</span>{dk}</div>'
            f'<div class="va-p-hf va-p-lt v4-v lt va-p-v"><span class="va-p-md">밝게 · 아이보리</span>{lt}</div></div>'
            f'<figcaption class="va-p-cap"><b>{title}</b>{f"<span>{desc}</span>" if desc else ""}{sp}</figcaption></figure>')


def grid(cols, rows, c=None):
    """cols = 머리 글 목록, rows = [(상태 이름, [칸 HTML …])]."""
    n = c or len(cols)
    h = '<span></span>' + "".join(f'<span class="va-p-ch">{x}</span>' for x in cols)
    b = "".join(f'<span class="va-p-rh">{r}</span>' + "".join(f'<span class="va-p-c">{x}</span>' for x in xs) for r, xs in rows)
    return f'<div class="va-p-grid" style="--c:{n}">{h}{b}</div>'




def cover(k, w=29, h=40):
    return f'<span class="va-p-cv" style="width:{w + 2}px;height:{h + 2}px">{art(k, w, h)}</span>'


# ═════════════════════════════ 컴포넌트 판 ═════════════════════════════
def p_topbar():
    def b(dark):
        return ('<div class="va-p-stack">'
                + '<div class="va-p-sub">서재 · ≡ + 2단 머리 + 파일 열기</div>'
                + tbar("서재", "CIVILIGHT", "menu", ib("fileopen", label="파일 열기"))
                + '<div class="va-p-sub">원고 · 저장 상태 셋</div>'
                + tbar("원고", "은빛 궁전의 밤", "menu", save("ok"))
                + tbar("원고", "은빛 궁전의 밤", "menu", save("ing"), lead_st="is-pr")
                + tbar("원고", "은빛 궁전의 밤", "menu", save("err"))
                + '<div class="va-p-sub">하위 화면 · ← (앞 칸 포커스)</div>'
                + tbar("화면 효과", "설정", "back", "", lead_st="is-fo")
                + '</div>')
    rows = [
        ("높이", "64dp", px(64), "바탕 투명(화면 바탕 그대로) — 앱 surfaceMap topBar 자리"),
        ("앞 칸 ≡ · ←", "48dp 칸 · 그림 24dp · 선 1.3", f"{px(48)} · {px(24)}", "글 1단 <code>--v4-t1</code>"),
        ("앞 칸 뒤 세로 선", "1dp × 28dp, 좌우 11dp", "1 · 22", "<code>--v4-ln</code> rgba(238,238,238,.16) / rgba(32,32,32,.16)"),
        ("2단 머리 위(상위 이름)", "11.5sp 명조 400 · 자간 0.06em · 줄 1.3", "9", "<code>--v4-t3</code> #8c8c94 / #6b6b6b"),
        ("2단 머리 아래(지금 이름)", "19sp 명조 400 · 한 줄 말줄임", "15", "<code>--v4-t1</code> #eeeeee / #202020"),
        ("저장 상태", "그림 16dp + 4dp + 11.5sp 고딕 500", "13 · 9", "저장됨 · 저장 중 = <code>--v4-t2</code>, 저장 실패 = <code>--v4-danger</code> #F2B8B5 / #B3261E"),
        ("눌림 · 포커스", "원 48dp 덮개 10% / 8% · 안쪽 2dp 고리", "38", "덮개 = 글자색, 고리 = <code>--v4-curbar</code> #8FB2F2 / #3A4A8C"),
    ]
    return plate("① 위 막대 · 저장 상태 — 앱 CvTopBar · SaveStatus", b, rows,
                 "앱 그대로: 앞 칸(≡ 또는 ←) · 제목 · 오른쪽 아이콘 · 저장 상태의 자리와 순서. 바뀐 것: 제목이 「작은 상위 이름 / 지금 이름」 2단 머리(설정 · 단서판 · 일정 · 캐릭터 · 의뢰 5곳), "
                 "앞 칸 뒤의 가는 세로 선. 「저장 중」의 동기화 그림은 앱처럼 돌리지 않는다(정지 아이콘).", w=900)


def p_buttons():
    def b(dark):
        kinds = [("만들기", "pr"), ("취소", ""), ("영구 삭제", "dg")]
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림"), ("is-fo", "포커스"), ("is-off", "끔")):
            rows.append((nm, [pb(l, k, st=st) for l, k in kinds]))
        rows.append(("그림 포함", [pb("이어 쓰기", "pr", icon="chapter"), pb("파일 열기", icon="fileopen"), pb("삭제", "dg", icon="delete")]))
        return grid(["주 · 아이보리", "보조 · 먹 가는 테", "위험 · 먹 + 붉은 글"], rows)
    rows = [
        ("높이 · 누르는 칸", "48dp", px(48), "—"),
        ("양 끝 꼭짓점", "가로 14dp × 세로 높이의 절반을 깎음 — Compose <code>GenericShape</code> 육각 경로(45°가 아니라 <code>CutCornerShape</code>로는 안 됨)", "11", "모서리 둥글림 없음"),
        ("테", "1dp(포커스는 2dp 남청)", "1 · 2", "주 = 면과 같은 색 · 보조/위험 = <code>--v4-ln2</code> .30"),
        ("안쪽 마름모 점", "5dp, 끝에서 14dp 안", "4 · 11", "주 rgba(32,32,32,.42) / 보조 rgba(238,238,238,.45)"),
        ("글", "15sp 명조 400 · 좌우 30dp", "12 · 24", "주 #202020 on 아이보리 #F4F1EA (14.4:1) · 밝게는 뒤집어 #F4F1EA on #202020"),
        ("그림", "19dp + 글과 8dp", "15 · 6", "글과 같은 색"),
        ("눌림", "글자색 12% 덮개 + 마름모 점이 바깥으로 2dp", "—", "100ms <code>Standard</code>(0.2,0,0,1) · 뗄 때 150ms"),
        ("끔", "불투명 0.38 · 마름모 점 숨김", "—", "M3 disabled 0.38 그대로"),
        ("불러오는 중", "앱에 없는 상태 — 그리지 않음", "—", "만들기 · 내보내기는 끝난 뒤 알림으로 알린다(앱 그대로)"),
    ]
    return plate("② 알약 단추 — 앱 Button · OutlinedButton · 확인 창의 TextButton", b, rows,
                 "주 = 아이보리(뽑기 · 관찰 「Record Evidence」 · 가상 실험), 보조 = 먹 + 가는 테(확인 창 「Cancel」), 위험 = 보조 모양 + 붉은 글(게임 확인 창도 강조를 색으로 칠하지 않는다). "
                 "앱의 확인 창 단추(TextButton 「취소」 · 「영구 삭제」)도 이 알약으로 바뀐다 — 자리 · 순서는 그대로 오른쪽 아래.", w=1060)


def p_iconbtn():
    def b(dark):
        g = grid(["더 보기 ⋮", "즐겨찾기", "닫기 ✕", "보내기(보라 원)"], [
            ("기본", [ib("more", label="메뉴"), ib("star_o", label="즐겨찾기"), ib("close", label="닫기", cls="t1"),
                     '<span class="va-p-send">' + vi("send", 17) + "</span>"]),
            ("눌림", [ib("more", "is-pr"), ib("star_o", "is-pr"), ib("close", "is-pr", cls="t1"),
                     '<span class="va-p-send" style="box-shadow:inset 0 0 0 99px rgba(0,0,0,.14)">' + vi("send", 17) + "</span>"]),
            ("고름 · 켬", ['<span class="va-p-trail">—</span>', ib("star_f", cls="on", attrs='data-va-tg'), '<span class="va-p-trail">—</span>',
                         '<span class="va-p-trail">—</span>']),
            ("포커스", [ib("more", "is-fo"), ib("star_o", "is-fo"), ib("close", "is-fo", cls="t1"),
                       '<span class="va-p-send" style="box-shadow:0 0 0 2px var(--va-bg),0 0 0 4px var(--v4-curbar)">' + vi("send", 17) + "</span>"]),
            ("끔", [ib("more", "is-off"), ib("star_o", "is-off"), ib("close", "is-off", cls="t1"),
                   '<span class="va-p-send is-off">' + vi("send", 17) + "</span>"]),
        ])
        tb = ('<div class="va-p-sub" style="margin-top:14px">글 단추(확인 창 밖 · 「보관 1 ›」 같은 줄 끝 동작)</div><div class="va-p-rowx">'
              + sw(f'<button class="va-p-tb">보관 1{vi("chev_r", 13)}</button>', "기본")
              + sw(f'<button class="va-p-tb is-pr">보관 1{vi("chev_r", 13)}</button>', "눌림")
              + sw(f'<button class="va-p-tb is-fo">보관 1{vi("chev_r", 13)}</button>', "포커스") + '</div>')
        return g + tb
    rows = [
        ("누르는 칸", "48dp 원", px(48), "—"),
        ("그림", "24dp · 선 1.3 · 끝 자름", px(24), "기본 <code>--v4-t2</code> #b4b4b4 / #646464 · 닫기 ✕는 <code>--v4-t1</code>"),
        ("즐겨찾기 됨", "채운 별", "—", "앱 표식 금 <code>mark</code> #C2AE98 / #76685A(앱 그대로)"),
        ("보내기", "48dp 채운 원(앱 FilledIconButton)", px(48), "앱 보라 <code>accent</code> #C4B8F4 / #4B3AA6 · 끔은 판 + 테(앱 surfaceContainer 자리)"),
        ("글 단추", "48dp 높이 · 14sp 고딕 · 끝 › 16dp", "38 · 11 · 13", "<code>--v4-t2</code>"),
    ]
    return plate("③ 아이콘 단추 · 글 단추 — 앱 IconButton · FilledIconButton(보내기) · TextButton", b, rows,
                 "게임 아이콘 줄처럼 테 없는 가는 선 그림. 눌림은 둥근 덮개 한 겹, 포커스는 남청 고리(지금 항목과 같은 색 = 「지금 여기」). "
                 "보라는 앱이 보라를 쓴 「보내기」 한 곳에만.", w=860)


def p_fab():
    def b(dark):
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림"), ("is-fo", "포커스")):
            rows.append((nm, [
                f'<button class="v4-pill va-p-fab sq {st}" aria-label="새 문서"><span>{vi("add", 19)}</span></button>',
                f'<button class="v4-pill va-p-fab {st}"><span>{vi("add", 17)}새 문서</span></button>',
                f'<button class="v4-pill pr va-p-fab {st}"><span>{vi("add", 17)}새 프로젝트</span></button>']))
        return grid(["CvFab · 그림만", "CvFab · 확장", "InkFab(서재 주 동작)"], rows)
    rows = [
        ("크기", "56dp(작은 것 56 × 56 가로 육각 · 확장 높이 56)", px(56), "—"),
        ("꼭짓점", "가로 14dp × 세로 절반 깎음(알약과 같은 <code>GenericShape</code>)", "11", "—"),
        ("면", "CvFab = 판(보조) · InkFab = 아이보리(주)", "—", "<code>--v4-pn</code> #1d1f2c / #fcfcfc · <code>--v4-ivory</code> #F4F1EA / 밝게 #202020"),
        ("그림자", "아래 4dp · 흐림 8dp", "y4 · 8", "rgba(0,0,0,.5) / rgba(0,0,0,.16) — 떠 있는 것만 그림자"),
        ("자리", "오른쪽 아래 16dp", "13", "앱 그대로 — 화면마다 하나"),
    ]
    return plate("④ 떠 있는 단추 — 앱 CvFab(흰 면 + 테) · InkFab(먹 채움)", b, rows,
                 "앱이 「먹 채움은 화면의 주 동작에 양보한다」(Components.kt 164)로 나눈 두 단계를 그대로: 일반 「새 문서」 · 「노드 추가」는 보조(판 + 테), "
                 "서재의 「새 프로젝트」만 주(아이보리).", w=1060)


def p_chips():
    def b(dark):
        def chip(lbl, n, icon=None, st="", on=False, live=False):
            c = " ".join(x for x in ("v4-pill va-p-chip", "on" if on else "", st) if x)
            i = vi(icon, 14) if icon else ""
            a = ' data-va-chip' if live else ""
            return f'<span class="va-p-tt"><button class="{c}"{a}><span>{i}{lbl} <em>{n}</em></span></button></span>'
        live = ('<div class="va-p-sub">위키 분류 칩(눌러 보기)</div><div class="va-p-chips" data-va-cg>'
                + chip("전체", 12, on=True, live=True) + chip("인물", 4, "person", live=True) + chip("국가", 2, "flag", live=True)
                + chip("세력", 1, "shield", live=True) + '</div>')
        sts = ('<div class="va-p-rowx" style="gap:8px">' + sw(chip("인물", 4, "person"), "기본") + sw(chip("인물", 4, "person", on=True), "고름")
               + sw(chip("인물", 4, "person", "is-pr"), "눌림") + sw(chip("인물", 4, "person", "is-fo"), "포커스")
               + sw(chip("인물", 4, "person", "is-off"), "끔") + '</div>')
        seg = ('<div class="va-p-sub" style="margin-top:10px">고르기 막대 — 앱 설정 「밝기」(눌러 보기)</div>'
               '<div class="va-p-seg" data-va-seg><button>시스템</button><button class="on">라이트</button><button>다크</button></div>'
               '<div class="va-p-sub">원고 입력 방식 — 눌림 · 포커스</div>'
               '<div class="va-p-seg"><button class="on">대사</button><button class="is-pr">지침</button><button class="is-fo">장면</button></div>'
               '<div class="va-p-sub">끔 — 서리유리 세기(서리유리를 고르면 켜져요)</div>'
               '<div class="va-p-seg is-off"><button>강하게</button><button class="on">적당히</button><button>약하게</button></div>')
        return '<div class="va-p-stack">' + live + sts + seg + '</div>'
    rows = [
        ("칩 높이 · 누르는 칸", "32dp · 48dp", f"{px(32)} · {px(48)}", "—"),
        ("칩 꼭짓점 · 테", "가로 10dp × 세로 절반 깎음 · 1dp", "8 · 1", "기본 <code>--va-ln3</code> · 고름 <code>--v4-gold</code> #C2AE98 / #76685A"),
        ("칩 글 · 숫자", "14sp 고딕 500(앱 labelLarge) · 숫자는 같은 크기 3단 글", "11", "기본 <code>--v4-t2</code> · 고름 <code>--v4-t1</code> · 숫자 <code>--v4-t3</code>(작은 개수는 금으로 칠하지 않음)"),
        ("칩 그림", "18dp 선 1.6", px(18), "글과 같은 색"),
        ("고르기 막대", "칸 42dp(앱 그대로) + 홈 3dp + 테 1dp = 바깥 50dp — 누르는 칸 48dp 충족", f"{px(42)} · 바깥 39", "바깥 테 <code>--v4-ln2</code> · 글 14sp = 11px"),
        ("고른 칸", "금 1dp 안쪽 테 · 글 600", "—", "<code>--v4-gold</code> · 150ms <code>Standard</code>"),
        ("끔", "막대 전체 0.38(고른 칸은 보임)", "—", "앱 CvSegmented(enabled=false) 그대로"),
    ]
    return plate("⑤ 분류 칩 · 고르기 막대(탭 자리) — 앱 FilterChip · CvSegmented", b, rows,
                 "앱에 탭(TabRow)은 없다. 탭 역할은 CvSegmented(밝기 · 대사/지침/장면 · 사진/아이콘)와 위키 분류 칩이 한다. "
                 "칩 = 작은 육각(알약과 같은 말), 고른 것 = 금 테(대화 선택지 · 설정 탭 줄 지금 칸). 고르기 막대 칸은 직사각(게임 일정 탭 — 게임의 지금 탭은 밝은 회색 판인데, 여기서는 「고른 것 = 금 테」로 맞췄다: 이 부분은 직접 근거 없음).", w=1000)


def p_rows():
    def b(dark):
        def li(icon, t, sub="", st="", end=None):
            e = end if end is not None else vi("chev_r", 15, cls="va-p-ch")
            sb = f"<i>{sub}</i>" if sub else ""
            return f'<div class="v4-row {st}"><span class="ico">{vi(icon, 17)}</span><span class="tx ss">{t}{sb}</span>{e}</div>'
        a = ('<div class="va-p-sub">설정 줄 — 그림 · 제목 · 보조 글 · › (상태 여섯)</div>'
             + li("image", "표지", "사진 · 아이콘 · 모래시계 색")
             + li("image", "표지", "눌림", st="is-pr")
             + li("category", "분류", "포커스", st="is-fo")
             + li("category", "분류", "끔 — 읽기 전용 프로젝트", st="is-off"))
        cur = ('<div class="va-p-sub">패널 줄 — 지금 있는 곳 = 남청 판 + 세로 띠</div><div class="v4-rows flat">'
               + li("library", "서재", end='<span class="va-p-trail">진행 중 3</span>', st="v4-cur")
               + li("star_o", "즐겨찾기", end='<span class="va-p-trail">1</span>') + '</div>')
        rr = ('<div class="va-p-sub">고르는 줄(라디오 줄) — 고른 것 = 금 테</div>'
              '<div class="va-p-rr on"><span class="va-p-rad"></span><span class="tx"><b>어둡게만</b><i>흐림 없이 뒤 화면을 어둡게 해요</i><i>처음 값 · 가장 가벼워요</i></span></div>')
        proj = ('<div class="va-p-sub">프로젝트 줄(즐겨찾기) — 표지 · 명조 제목 · 끝 별</div>'
                f'<div class="v4-row">{cover("palace")}<span class="tx"><b>은빛 궁전의 밤</b><i>오늘 9:41</i></span>{ib("star_f", cls="on")}</div>')
        arr = ('<div class="va-p-sub">홈 정리 줄 — 끌기 손잡이 · ⋮ / 끄는 중</div>'
               f'<div class="v4-row"><span class="va-p-grip">{vi("drag", 17)}</span>{cover("letters")}<span class="tx"><b>동쪽 회랑의 편지</b><i>12월 14일</i></span>{ib("more")}</div>'
               f'<div class="v4-row lift" style="margin-top:8px"><span class="va-p-grip">{vi("drag", 17)}</span>{cover("archive")}<span class="tx"><b>왕립 감찰원 기록</b><i>어제 23:12</i></span>{ib("more")}</div>')
        card = ('<div class="va-p-sub">위키 문서 카드 — 분류 상자 · 분류 이름 · 제목 · 두 줄 설명</div>'
                f'<div class="va-p-card"><span class="k"><span class="va-p-badge">{vi("person", 14)}</span>인물</span>'
                f'<b>에드먼드 그레이{vi("star_f", 12)}</b><p>왕궁 식기장의 열쇠를 맡은 집사장. 연회 다음 날 아침 가장 먼저 식당에 들어갔다.</p></div>')
        dg = ('<div class="va-p-sub">위험 줄(메뉴 안)</div><div class="v4-rows flat">'
              f'<div class="v4-row dg"><span class="ico">{vi("delete", 17)}</span><span class="tx ss">삭제</span></div></div>')
        return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px 14px">'
                f'<div class="va-p-stack" style="gap:4px">{a}{cur}{dg}</div>'
                f'<div class="va-p-stack" style="gap:4px">{proj}{arr}{rr}{card}</div></div>')
    rows = [
        ("높이", "56dp 이상(앱 ListRow) · 홈 정리 줄 고정 높이", f"{px(56)}", "—"),
        ("판 · 테", "짙은 반투명 + 1dp · 모서리 0", "1", "<code>--v4-row</code> rgba(5,6,12,.34) / rgba(255,255,255,.55) · <code>--v4-ln</code>"),
        ("안 간격", "좌 13dp · 우 10dp · 그림과 글 13dp", "10 · 8 · 10", "—"),
        ("제목 · 보조", "설정 줄 15sp 고딕 / 프로젝트 줄 16sp 명조 · 보조 12sp", "12 · 12.5 · 9.5", "<code>--v4-t1</code> · <code>--v4-t3</code>"),
        ("표지", "40 × 54dp + 1dp 테", "31 × 42", "<code>--v4-ln2</code>"),
        ("분류 상자", "32dp 정사각 · 1dp 테 · 그림 18dp", "25 · 14", "앱 CategoryBadge 모서리 8dp → 0"),
        ("지금 항목", "남청 판(오른쪽으로 옅어짐) + 왼쪽 4dp 세로 띠", "3", "<code>linkContainer</code> #283152 / #ECEEF7 + <code>link</code> #8FB2F2 / #3A4A8C"),
        ("고름(라디오 줄)", "금 1dp 테(앱은 보라 2dp 테 + 보라 면)", "1", "<code>--v4-gold</code>"),
        ("끄는 중", "테 1.5dp 1단 글 + 그림자 6dp(앱 그대로)", "1.5", "<code>--v4-t1</code>"),
        ("눌림 · 포커스 · 끔", "1단 글 8% 덮개 · 안쪽 2dp 남청 · 0.38", "—", "100ms"),
    ]
    return plate("⑥ 목록 줄 — 앱 ListRow · PanelItem · ProjectRow · 홈 정리 줄 · RadioRow · 위키 카드(CvCard)", b, rows,
                 "모두 「짙은 반투명 행 + 1px 회색 테, 글은 산세리프」(설정 행 · 대화 선택지 · 의뢰 상세 판). 프로젝트 · 문서 제목만 명조. "
                 "장식은 줄 안에 넣지 않는다 — 고른 것은 금 테 한 줄, 지금 항목은 남청 판 하나.", w=1180)


def p_fields():
    def b(dark):
        f_empty = '<div class="v4-in"><span class="ph0">제목</span></div>'
        f_focus = '<div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
        f_fill = '<div class="v4-in"><span class="lb">제목</span>은빛 궁전의 밤</div>'
        f_err = '<div class="v4-in is-err"><span class="lb">헥스</span><span class="va-p-mono">#C2AE9G</span></div>'
        f_off = '<div class="v4-in is-off"><span class="lb">한 줄 소개 (나중에 써도 돼요)</span>왕궁 연회 다음 날의 추리극</div>'
        f_cnt = ('<div class="v4-in"><span class="lb">한 줄 소개 (나중에 써도 돼요)</span>왕궁 연회 다음 날의 추리극</div>'
                 '<div class="va-p-cnt"><span class="va-p-tag">앱에 없음</span>14 / 80</div>')
        f_live = ('<div class="v4-in"><span class="lb">제목</span><input placeholder="예: 유리등 항로" aria-label="제목"></div>')
        left = ('<div class="va-p-stack" style="gap:12px">'
                + sw(f_empty, "비어 있음 — 이름이 칸 안에", True) + sw(f_focus, "포커스 — 이름이 테 위로 · 금 테 · 금 커서", True)
                + sw(f_fill, "채움", True) + sw(f_err, "오류 — 붉은 테 · 붉은 이름(앱 헥스 입력)", True)
                + sw(f_off, "끔 · 읽기 전용", True) + sw(f_cnt, "글자 수 — 앱에 없음, 참고로만", True) + sw(f_live, "눌러 보기", True) + '</div>')
        s_empty = f'<label class="v4-pill va-p-sf"><span>{vi("search", 17)}<span class="ph0">이름 · 본문 검색</span></span></label>'
        s_focus = f'<label class="v4-pill va-p-sf on"><span>{vi("search", 17)}<span class="cur" style="display:inline-block;width:1px;height:14px;background:var(--v4-gold)"></span><span class="ph0">이름 · 본문 검색</span></span></label>'
        s_fill = (f'<label class="v4-pill va-p-sf"><span>{vi("search", 17)}<span class="vl">등불</span>'
                  f'<button class="va-p-ib" aria-label="검색어 삭제">{vi("close", 15)}</button></span></label>')
        s_live = (f'<label class="v4-pill va-p-sf"><span>{vi("search", 17)}<input placeholder="이름 · 본문 검색" aria-label="찾기" data-va-q>'
                  f'<button class="va-p-ib" aria-label="검색어 삭제" data-va-clr style="visibility:hidden">{vi("close", 15)}</button></span></label>')
        right = ('<div class="va-p-stack" style="gap:12px">' + sw(s_empty, "찾기 칸 · 비어 있음", True) + sw(s_focus, "포커스", True)
                 + sw(s_fill, "채움 — 끝에 바늘 ✕(검색어 삭제)", True) + sw(s_live, "눌러 보기", True) + '</div>')
        return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">{left}{right}</div>'
    rows = [
        ("입력칸 높이", "56dp(한 줄)", px(56) + " (그림은 42 + 위 이름 자리)", "—"),
        ("테", "기본 1dp · 포커스 · 오류 1.5dp(안쪽 0.5dp 덧그림)", "1 · 1.5", "기본 <code>--va-ln3</code>(대비 3:1 넘김) · 포커스 <code>--v4-gold</code> · 오류 <code>--v4-danger</code>"),
        ("이름(라벨)", "칸 안 15sp → 테 위 12sp, 150ms", "11.5 → 9", "<code>--v4-t2</code> · 포커스 금 · 오류 붉음"),
        ("값 · 커서", "15sp 고딕 · 커서 1dp", "11.5 · 1", "<code>--v4-t1</code> · 커서 <code>--v4-gold</code>"),
        ("모서리", "0(앱 OutlinedTextField 4dp · 헥스 12dp → 0)", "0", "—"),
        ("찾기 칸", "56dp(앱 TextField 그대로) · 양 끝 육각 · 그림 22dp · ✕ 48dp 칸", f"{px(56)} · 17 · 38", "면 <code>--v4-in</code> · 테 <code>--va-ln3</code> · 포커스 금"),
        ("글자 수", "앱에 없다 — 넣지 않는다", "—", "<span class=\"va-p-tag\">앱에 없음</span> 그림은 참고"),
    ]
    return plate("⑦ 입력칸 · 찾기 칸 — 앱 OutlinedTextField · SearchField", b, rows,
                 "고른 칸 = 금 테(대화 선택지 · 이름 입력). 찾기 칸은 앱의 알약 모양을 양 끝 뾰족한 칸으로. 오류는 앱처럼 테 · 이름 색만 바꾼다(앱에 오류 설명 글은 없음).", w=1000)


def p_controls():
    def b(dark):
        sw_rows = ('<div class="va-p-sub">스위치 줄 — 앱 설정 「화면 효과」(눌러 보기)</div>'
                   '<div class="va-p-set" data-va-tg><span class="tx">큰 연출<i>봉인 · 모래시계 · 금 리본 · 액체 은</i></span><span class="va-p-swc on" data-va-sw></span></div>'
                   '<div class="va-p-set" data-va-tg><span class="tx">자동 해상도 조절<i>끊기거나 뜨거워지면 해상도를 낮춤 · 끄면 연출 품질 그대로</i></span><span class="va-p-swc" data-va-sw></span></div>')
        sw_st = ('<div class="va-p-rowx" style="gap:14px;margin-top:6px">'
                 + sw('<span class="va-p-swc"></span>', "끔 상태") + sw('<span class="va-p-swc on"></span>', "켬")
                 + sw('<span class="va-p-swc on is-pr"></span>', "누르는 중") + sw('<span class="va-p-swc on is-fo"></span>', "포커스")
                 + sw('<span class="va-p-swc on is-off"></span>', "끔(읽기 전용)") + '</div>')
        rad = ('<div class="va-p-sub" style="margin-top:16px">라디오 줄 — 뒤 배경 처리(눌러 보기)</div><div data-va-rg>'
               '<div class="va-p-rr on" data-va-r><span class="va-p-rad"></span><span class="tx"><b>어둡게만</b><i>흐림 없이 뒤 화면을 어둡게 해요</i><i>처음 값 · 가장 가벼워요</i></span></div>'
               '<div class="va-p-rr" data-va-r><span class="va-p-rad"></span><span class="tx"><b>배경 블러</b><i>뒤 화면만 흐리게, 앞 면은 종이 그대로</i><i>글자가 늘 또렷해요</i></span></div>'
               '<div class="va-p-rr" data-va-r><span class="va-p-rad"></span><span class="tx"><b>서리유리</b><i>앞 면 너머로 뒤가 비쳐요</i><i>세기는 아래에서 · GPU를 더 써요</i></span></div></div>')
        chk = ('<div class="va-p-sub" style="margin-top:10px">체크 — 사건 날짜 「~경」(눌러 보기) · 라디오 단독</div><div class="va-p-rowx" style="gap:6px">'
               '<span class="va-p-set" data-va-tg style="gap:2px"><span class="va-p-ctl"><span class="va-p-chk"><svg viewBox="0 0 12 12"><path d="M2 6.3l2.6 2.6L10 3.4"/></svg></span></span><span class="tx" style="font-size:12px">~경</span></span>'
               + sw('<span class="va-p-ctl"><span class="va-p-chk"><svg viewBox="0 0 12 12"><path d="M2 6.3l2.6 2.6L10 3.4"/></svg></span></span>', "꺼짐")
               + sw('<span class="va-p-ctl"><span class="va-p-chk on"><svg viewBox="0 0 12 12"><path d="M2 6.3l2.6 2.6L10 3.4"/></svg></span></span>', "켜짐")
               + sw('<span class="va-p-ctl is-fo"><span class="va-p-chk on"><svg viewBox="0 0 12 12"><path d="M2 6.3l2.6 2.6L10 3.4"/></svg></span></span>', "포커스")
               + sw('<span class="va-p-ctl"><span class="va-p-rad"></span></span>', "라디오")
               + sw('<span class="va-p-ctl is-pr"><span class="va-p-rad on"></span></span>', "고름 · 눌림")
               + sw('<span class="va-p-ctl is-off"><span class="va-p-rad on"></span></span>', "끔") + '</div>')
        return sw_rows + sw_st + rad + chk
    rows = [
        ("스위치 홈", "52 × 32dp · 양 끝 9dp 깎음 · 테 1dp", "41 × 25", "끔 <code>--va-ln3</code> · 켬 <code>--v4-gold</code> + 금 18% 면"),
        ("스위치 손잡이", "끔 = 빈 마름모 12dp(선 2dp) · 켬 = 찬 마름모 15dp · 누르는 중 16dp", "9 · 12 · 13", "끔 <code>--v4-t2</code> · 켬 <code>--v4-t1</code>"),
        ("체크", "18dp 정사각 · 선 2dp · 표 2.3dp", "14 · 1.5", "끔 <code>--v4-t2</code> · 켬 테 금 + 표 1단 글"),
        ("라디오", "20dp 원 · 선 2dp · 고름 = 가운데 8dp 마름모", "16 · 6", "끔 <code>--v4-t2</code> · 고름 테 금 + 마름모 1단 글"),
        ("누르는 칸", "48dp(줄 전체를 눌러도 바뀜 — 앱 toggleable 그대로)", px(48), "눌림 덮개 · 포커스 남청 2dp"),
        ("움직임", "손잡이 미끄러짐 · 표 그어짐 · 마름모 커짐 150ms", "—", "<code>Standard</code>(0.2,0,0,1) · 동작 줄이기면 즉시"),
    ]
    return plate("⑧ 스위치 · 체크 · 라디오 — 앱 Switch(설정 3곳) · Checkbox(2) · RadioButton(6)", b, rows,
                 "앱은 체크 · 라디오의 고름 색을 보라(accent)로 칠했다(wiki Dialogs.kt 178 · 314). 이 변형은 「고른 것 = 금 테」로 바꾸고, 켬/끔은 색만이 아니라 모양(빈 · 찬 마름모, 표 유무)으로도 가른다.", w=1060)


def p_misc():
    def b(dark):
        spin = ('<svg viewBox="0 0 30 30" fill="none"><circle cx="15" cy="15" r="11.5" stroke="currentColor" stroke-opacity=".18" stroke-width="1.2"/>'
                '<path d="M15 3.5A11.5 11.5 0 0 1 26.5 15" stroke="currentColor" stroke-width="1.3"/>'
                '<path d="M26.5 12.6l1.6 2.4-1.6 2.4-1.6-2.4z" fill="currentColor"/></svg>')
        prog = ('<div class="va-p-sub" style="margin-top:22px">진행 표시 — 추리 보드 불러오는 중 · 그림 다듬는 중</div><div class="va-p-rowx" style="gap:20px;color:var(--v4-t1)">'
                + sw(f'<span class="va-p-spin">{spin}</span>', "도는 중(1.1초 한 바퀴)") + sw(f'<span class="va-p-spin st">{spin}</span>', "동작 줄이기 — 멈춤") + '</div>')
        cnt = ('<div class="va-p-sub" style="margin-top:18px">개수 숫자 — 큰 것만 금</div>'
               '<div class="va-p-cntrow">진행 중 <span class="v4-num">3</span>보관 <span class="v4-num">1</span></div>'
               '<div class="va-p-rowx" style="gap:18px;margin-top:4px">'
               + sw('<span class="v4-num">2<small>/ 7</small></span>', "분수 · 장 수") + sw('<span class="va-p-trail">진행 중 3</span>', "패널 끝 글")
               + sw('<span class="va-p-trail" style="color:var(--v4-t3)">전체 12</span>', "칩 숫자") + '</div>')
        emp = ('<div class="va-p-sub" style="margin-top:12px">빈 화면</div><div style="padding:6px 0 2px">'
               f'<div class="v4-empty"><span class="ei">{vi("star_o", 26, sw=1.1)}</span><b>즐겨찾기한 프로젝트가 없어요</b>'
               '<p>서재에서 표지 아래 ⋮ › 「즐겨찾기에 추가」를 누르면 여기에 모여요. 서재 책장에서도 맨 앞에 놓여요.</p></div></div>'
               '<div style="padding:12px 0 0"><div class="v4-empty"><b>「등불」에 맞는 문서가 없어요</b>'
               '<p>다른 단어로 검색해 보세요. 제목 · 한 줄 설명 · 본문을 함께 검색해요.</p></div></div>')
        return emp + prog + cnt
    rows = [
        ("진행 고리", "40dp · 선 1.5dp · 머리 마름모 4dp · 바탕 고리 18%", "30 · 1.2", "<code>--v4-t1</code> · 1100ms 한 바퀴 linear — 기능 표시라 도는 것을 허용, 동작 줄이기면 멈춤"),
        ("빈 화면 그림", "32dp · 선 1.1(가는 선 하나)", "26", "<code>--v4-t2</code> — 앱 EmptyState에는 그림이 없다(서재 첫 실행 견본과 같게 더함)"),
        ("빈 화면 제목 · 본문", "20sp 명조 400 · 14sp/22 고딕", "16 · 11", "<code>--v4-t1</code> · <code>--v4-t2</code> · 좌우 32dp"),
        ("큰 숫자", "43sp Silvernia(한글 없음 → 숫자만) 200 · 분모 0.5배", "34 / 26", "<code>--v4-gold</code> — 24sp 이상만 금"),
        ("작은 개수", "12sp 고딕 · 고정폭 숫자", "9.5", "<code>--v4-t2</code> · 칩 안은 <code>--v4-t3</code>"),
    ]
    return plate("⑨ 빈 화면 · 진행 표시 · 개수 숫자 — 앱 EmptyState(30곳) · CircularProgressIndicator(2곳) · 끝 글 숫자", b, rows,
                 "빈 화면 = 가는 선 그림 하나 + 명조 한 줄 + 다음 안내(신문 「소식 없음」). 찾기 결과 없음은 그림 없이 글만 — 그림이 화면마다 붙어 시끄러워지지 않게. "
                 "앱에 막대 진행 표시(LinearProgressIndicator)는 없다.", w=860)


def p_other():
    def b(dark):
        av = ('<div class="va-p-sub">화자 원 — 지금 화자만 보라 고리(앱 그대로)</div><div class="va-p-rowx" style="gap:10px">'
              + sw('<span class="va-p-av">에</span>', "기본") + sw('<span class="va-p-av on">리</span>', "지금 화자")
              + sw(f'<span class="va-p-badge">{vi("shield", 14)}</span>', "분류 상자") + sw(f'<span class="va-p-badge">{vi("place", 14)}</span>', "장소") + '</div>')
        sl = ('<div class="va-p-sub" style="margin-top:16px">묶음 제목 · 머리카락 선</div>'
              '<div class="va-p-sl">뒤 배경 처리 — 창 · 시트를 열 때</div><div class="va-p-hl" style="margin:8px 0"></div><div class="va-p-sl">연출</div>')
        sld = ('<div class="va-p-sub" style="margin-top:16px">슬라이더 — 표지 자르기 「확대」</div>'
               '<div class="va-p-slider"><span class="tr"></span><span class="ac" style="width:42%"></span><span class="th" style="left:42%"></span></div>'
               '<div class="va-p-slider"><span class="tr"></span><span class="ac" style="width:70%"></span><span class="th is-pr" style="left:70%"></span></div>')
        return av + sl + sld
    rows = [
        ("화자 원", "36dp · 1dp 테 · 명조 첫 글자 15sp", "28 · 12", "면 <code>--v4-pn</code> · 지금 화자 2dp <code>accent</code> #C4B8F4 / #4B3AA6"),
        ("묶음 제목", "12.5sp 명조 + 앞 6dp 마름모(◆ 글머리)", "10 · 5", "<code>--v4-t2</code> · 마름모 <code>--v4-t3</code>"),
        ("머리카락 선", "1dp", "1", "<code>--v4-ln</code>"),
        ("슬라이더", "홈 1dp · 지난 쪽 1.5dp · 손잡이 15dp 마름모 · 누르는 중 고리 8dp", "1 · 12", "홈 <code>--va-ln3</code> · 지난 쪽 · 손잡이 <code>--v4-t1</code>"),
    ]
    return plate("⑩ 그 밖의 앱 부품 — Avatar · CategoryBadge · SectionLabel · Hairline · Slider", b, rows, "", w=760)


def p_toasts():
    def b(dark):
        return ('<div class="va-p-stack" style="gap:16px">'
                + sw('<div class="v4-toast static" style="width:100%"><i class="rl t"></i><i class="rl b"></i><b>「동쪽 회랑의 편지」를 보관했어요</b>'
                     + pb("되돌리기") + '</div>', "동작 하나 — 되돌리기", True)
                + sw('<div class="v4-toast static" style="width:100%"><i class="rl t"></i><i class="rl b"></i><b>파일로 내보냈어요</b></div>', "글만", True)
                + sw('<div class="v4-toast static" style="width:100%"><i class="rl t"></i><i class="rl b"></i><b>내보내지 못했어요. 다른 곳에 저장해 보세요.</b></div>', "실패도 같은 모양(앱 그대로 — 붉게 칠하지 않음)", True)
                + sw('<div class="v4-toast static" style="width:100%"><i class="rl t"></i><i class="rl b"></i><b>블록을 삭제했어요</b>'
                     + pb("되돌리기", st="is-fo") + '</div>', "되돌리기 포커스", True)
                + '</div>')
    rows = [
        ("판", "높이 60dp 이상(알약 48 + 위아래 6) · 좌 20dp", "48 · 16", "면 <code>--v4-solid</code> #16171f / #fcfcfc · 모서리 0(앱 14dp)"),
        ("괘선", "위 · 아래 1dp, 양 끝 14%씩 사라짐 + 가운데 6dp 마름모", "1 · 5", "선 <code>--v4-ln2</code> · 마름모 <code>--v4-t2</code>"),
        ("글", "14.5sp 고딕 · 두 줄까지", "11.5", "<code>--v4-t1</code>"),
        ("되돌리기", "보조 알약 48dp", "38", "앱은 보라 글 → 이 변형은 보조 알약(보라는 보내기 · 화자 · 링크에만)"),
        ("나타남", "괘선이 가운데에서 양쪽으로 300ms → 마름모 120ms → 글 150ms", "—", "<code>EmphasizedDecelerate</code>(0.05,0.7,0.1,1) · 동작 줄이기면 투명도 150ms만"),
        ("사라짐 · 자리", "투명도 150ms · 아래 16dp 위(떠 있는 단추가 있으면 그 위)", "—", "앱 SnackbarHost 자리 그대로"),
    ]
    return plate("⑪ 알림(토스트) + 되돌리기 — 앱 CvSnackbarHost", b, rows,
                 "괘선 사이 알림(토스트 · 「Connecting」 · 관찰 근접 안내 · 사고 공간 프롬프트 — 4곳). 아래 휴대폰 ⑯에서 나타나는 움직임을 눌러 본다.", w=880)


# ── 휴대폰 안 부품 ──
def _ph(body, dark, label, sub="", cls="", h=620):
    return phone(f'<div class="v4-v v4-s va-p-v">{body}</div>', "ink", dark, cls=f"v4 v4g-nav va-p-ph {cls}".strip(), label=label, sub=sub, h=h)


ARR = [("palace", "은빛 궁전의 밤", "왕궁 연회 다음 날의 추리극 · 오늘 9:41"), ("archive", "왕립 감찰원 기록", "어제 23:12"),
       ("letters", "동쪽 회랑의 편지", "12월 14일")]


def arrange_rows():
    out = ""
    for k, t, s in ARR:
        out += (f'<div class="v4-row" style="margin-top:6px"><span class="va-p-grip">{vi("drag", 17)}</span>{cover(k)}'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span><button class="va-p-ib" data-va-mo aria-label="메뉴">{vi("more", 19)}</button></div>')
    return out


def menu_html(pressed=False):
    def mi(icon, t, st=""):
        return f'<div class="v4-row {st}"><span class="ico">{vi(icon, 17)}</span><span class="tx ss">{t}</span></div>'
    return ('<div class="v4-pn va-p-mn{on}" style="right:16px;top:{top}px">'
            + mi("up", "앞으로 옮기기", "is-off") + mi("down", "뒤로 옮기기", "is-pr" if pressed else "")
            + mi("library", "서재에서 보기") + "<hr>" + mi("star_o", "즐겨찾기에서 빼기") + "</div>")


def ph_menu(dark):
    m = menu_html(pressed=dark).replace("{on}", " on").replace("{top}", "138")
    body = (tbar("사무소 정리", "CIVILIGHT", "back") + '<div class="va-p-sc">' + arrange_rows() + '</div>' + m)
    return _ph(body, dark, "⑫ 메뉴(⋮ 펼침) — 앱 DropdownMenu" + (" · 어둡게(눌러 보기)" if dark else " · 밝게"),
               ("판 + 1dp 회색 테 + 산세리프 행 46px, 모서리 0. 「앞으로 옮기기」는 첫 줄이라 끔(0.38, 앱 그대로), 「뒤로 옮기기」 눌림. "
                "구분선 · 순서 · 글은 앱 홈 정리 메뉴(HomeArrange.kt 344–348) 그대로. 펼침 = 위에서 아래로 150ms 열림. ⋮를 눌러 열고 닫아 본다.")
               if dark else "밝게: 판 #fcfcfc + 테 rgba(32,32,32,.30) · 그림자 0 12 26 /16%.",
               cls="va-p-live va-p-mnph", h=420)


def lib_rows():
    return '<div class="va-p-sc">' + "".join(f'<div class="v4-row" style="margin-top:6px">{cover(k)}<span class="tx"><b>{t}</b><i>{s}</i></span>{ib("more")}</div>' for k, t, s in ARR) + '</div>'


def ph_sheet(dark):
    sheet = ('<div class="v4-pn v4-sheet va-p-sheet"><span class="hdl"></span><div class="v4-h"><span class="v4-band">새 프로젝트</span></div>'
             '<div style="margin-top:18px">'
             '<div class="v4-in on"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
             '<div class="v4-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             '<div class="v4-acts half">' + pb("취소") + pb("만들기", "pr") + '</div></div>')
    body = tbar("서재", "CIVILIGHT", "menu", ib("fileopen", label="파일 열기")) + lib_rows() + '<div class="v4-dim"></div>' + sheet
    return _ph(body, dark, "⑬ 바텀 시트 — 앱 CvModalBottomSheet · 「새 프로젝트」" + (" · 어둡게" if dark else " · 밝게"),
               ("판 위 테 1dp + 손잡이 32 × 3dp(모서리 0). 제목 = 남청 붓질 띠 — 시트가 오른 뒤 150ms 쉬고 붓이 왼쪽에서 오른쪽으로 450ms 그어진다. "
                "「다시 보기」로 재생. 글 · 단추 순서는 앱 그대로(Library.kt 485–523). 뒤 화면은 부품을 보이려는 간이 목록이다(실제 서재는 이어 쓰기 카드 + 책장 — 화면 견본 참고).") if dark else
               "밝게: 붓질 띠 #8FB2F2 → #ECEEF7, 주 단추는 먹 알약 + 아이보리 글로 뒤집음.",
               cls="va-p-live va-p-shph" + (" va-p-play" if dark else ""), h=460)


def ph_dialog(kind, dark):
    if kind == "del":
        dlg = ('<div class="v4-pn v4-dlg va-p-dlg"><div class="v4-h"><span class="v4-band sm">「실버리움 연구 노트」를 삭제할까요?</span></div>'
               '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n'
               '남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
               '<div class="v4-acts">' + pb("취소") + pb("영구 삭제", "dg") + '</div></div>')
        lab = "⑭ 확인 창 — 되돌릴 수 없는 일(위험)" + (" · 어둡게" if dark else " · 밝게")
        sub = ("앱 ConfirmDialog(destructive): 확인 글자만 오류 색 → 먹 알약 + 붉은 글. 자리 오른쪽 아래 「취소」 · 「영구 삭제」 그대로. 판 좌우 16dp → 20px 여백 · 제목 붓질 띠 · 본문 14sp. 앱에서는 보관 책장의 ⋮ › 삭제에서 열린다 — 뒤 화면은 부품을 보이려는 간이 목록이다(실제 서재는 이어 쓰기 카드 + 책장 — 화면 견본 참고)."
               if dark else "밝게: 붉은 글 #B3261E(아이보리 위 5.8:1).")
    else:
        dlg = ('<div class="v4-pn v4-dlg va-p-dlg"><div class="v4-h"><span class="v4-band sm">이 프로젝트를 기밀 서고로 옮길까요?</span></div>'
               f'<div class="va-p-pchip">{cover("palace", 20, 28)}은빛 궁전의 밤</div>'
               '<p class="d">서재 · 즐겨찾기 · 검색에서 사라지고, 서재 패널의 「기밀 서고」에서 지문 · PIN으로만 열려요.\n'
               '앱 안의 잠금일 뿐 파일이 암호화되진 않아요. 이미 내보낸 파일은 숨겨지지 않아요.</p>'
               '<div class="v4-acts">' + pb("취소") + pb("기밀로 숨기기", "pr") + '</div></div>')
        lab = "⑮ 확인 창 — 되돌릴 수 있는 일(먹 단추)"
        sub = "앱 ConfirmDialog(inkButton) — 「빨강 대신 먹으로 채운 단추」 → 주 알약(아이보리). 앞에 프로젝트 칩(표지 + 제목) 그대로(ProjectSettings.kt 186–195)."
    under = ('<div class="va-p-sc">' + "".join(f'<div class="v4-row" style="margin-top:6px"><span class="ico">{vi(i, 17)}</span><span class="tx ss">{t}<i>{d}</i></span>{vi("chev_r", 15, cls="va-p-ch")}</div>'
                                         for i, t, d in (("share", "파일로 내보내기", ""), ("lock", "기밀로 숨기기", "서재와 검색에서 숨기고 잠금"), ("archive", "보관", "서재 「보관」 책장으로 옮기기"))) + '</div>')
    if kind == "del":
        body = tbar("서재", "CIVILIGHT", "menu", ib("fileopen", label="파일 열기")) + lib_rows() + '<div class="v4-dim"></div>' + dlg
    else:
        body = tbar("프로젝트 설정", "은빛 궁전의 밤", "back") + under + '<div class="v4-dim"></div>' + dlg
    return _ph(body, dark, lab, sub, cls="va-p-live" + (" va-p-play" if dark else ""), h=520)


def ph_toast():
    rows = "".join(f'<div class="v4-row" style="margin-top:6px">{cover(k)}<span class="tx"><b>{t}</b><i>{s}</i></span>{ib("more")}</div>' for k, t, s in ARR)
    body = (tbar("서재", "CIVILIGHT", "menu", ib("fileopen", label="파일 열기")) + '<div class="va-p-sc">' + rows + '</div>'
            + f'<button class="v4-pill va-p-fab pr" style="position:absolute;right:13px;bottom:16px;z-index:3"><span>{vi("add", 17)}새 프로젝트</span></button>'
            + '<div class="v4-toast" data-va-toast style="bottom:74px"><i class="rl t"></i><i class="rl b"></i><b>「동쪽 회랑의 편지」를 보관했어요</b>'
            + pb("되돌리기", attrs="data-va-undo") + '</div>')
    return _ph(body, True, "⑯ 알림이 나타남 — 괘선이 그어지며(눌러 보기)",
               "「다시 보기」 또는 되돌리기를 누른다. 괘선 300ms → 가운데 마름모 → 글 150ms. 떠 있는 「새 프로젝트」 위 16dp에 뜬다. "
               "앱은 4초 뒤 투명도 150ms로 사라진다(견본은 남겨 둠). 뒤 화면은 부품을 보이려는 간이 목록이다(실제 서재는 이어 쓰기 카드 + 책장 — 화면 견본 참고).", cls="va-p-live va-p-tph", h=420)


MAP = [
    ("CvTopBar · MenuButton · BackButton", "Components.kt 121–156", "① 위 막대 — 2단 머리 · 세로 선 · 이 변형 아이콘"),
    ("SaveStatus", "Components.kt 312–323 · Manuscript.kt 91 외 6곳", "① 저장 상태 — 그림 정지"),
    ("Button · OutlinedButton(193 · 21)", "각 화면", "② 알약 — 주 / 보조"),
    ("TextButton(66)", "확인 창 · 시트 · 줄 끝", "② 확인 창 안은 알약 · ③ 줄 끝은 글 단추"),
    ("IconButton · FilledIconButton(보내기)", "각 화면 · Composer.kt 215–224", "③ 아이콘 단추 · 보라 원"),
    ("CvFab · InkFab", "Components.kt 160–176 · LibraryShelf.kt 416–427", "④ 떠 있는 단추 — 보조 / 주"),
    ("FilterChip(7) · AssistChip(1)", "WikiListScreen.kt 126–135 외", "⑤ 분류 칩"),
    ("CvSegmented(6)", "Segmented.kt 40–85 · SettingsContent.kt 256–263 · Composer.kt 149", "⑤ 고르기 막대(탭 자리)"),
    ("ListRow · PanelItem · ProjectRow · 홈 정리 줄", "Components.kt 203–235 · ProjectPanel.kt · LibraryLists.kt · HomeArrange.kt 314–349", "⑥ 목록 줄"),
    ("CvCard · 위키 카드 · CategoryBadge", "Components.kt 250–265 · WikiListScreen.kt 194–225 · Dialogs.kt 68–79", "⑥ 카드 · 분류 상자"),
    ("OutlinedTextField(23)", "각 시트 · ColorPicker.kt 489–503(오류)", "⑦ 입력칸"),
    ("SearchField(10)", "Components.kt 269–294", "⑦ 찾기 칸"),
    ("Switch(3) · Checkbox(2) · RadioButton(6)", "EffectsContent.kt 226–296 · ProjectSettings.kt 152 · Dialogs.kt 307–314", "⑧"),
    ("EmptyState(30) · CircularProgressIndicator(2)", "Components.kt 297–308 · NodesScreen.kt 470 · ImageCropDialog.kt 96", "⑨"),
    ("Avatar · SectionLabel · Hairline · Slider", "Components.kt 181–246 · CropScreen.kt 392–400", "⑩"),
    ("CvSnackbarHost", "home Common.kt 52–66", "⑪ · ⑯ 괘선 사이 알림"),
    ("CvDropdownMenu(17)", "Library.kt 446–480 · HomeArrange.kt 343–349", "⑫ 메뉴"),
    ("CvModalBottomSheet(14)", "core/ui Overlays.kt 175 · Library.kt 485–523", "⑬ 바텀 시트"),
    ("ConfirmDialog · CvAlertDialog(23)", "home Common.kt 71–98", "⑭ · ⑮ 확인 창"),
    ("ModalNavigationDrawer(서재 · 프로젝트 패널)", "ProjectPanel.kt", "⑥ 패널 줄(지금 항목) — 패널 화면은 va_s1 · va_s2"),
]


def map_table():
    h = "<tr><th>앱 부품(쓰는 횟수)</th><th>앱 코드</th><th>이 변형</th></tr>"
    return '<table class="va-p-spec" style="max-width:1100px">' + h + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in MAP) + "</table>"


# ═════════════════════════════ 아이콘 구역 ═════════════════════════════
def icon_grid(light=False):
    cells = "".join(f'<div class="va-p-icc">{vi_dp(k, 24)}<b>{n}</b><code>{m}</code></div>' for k, n, m, _ in ICONS)
    return f'<div class="va-p-icg{" lt" if light else ""} v4-v va-p-v{" lt" if light else ""}">{cells}</div>'


SIZE_SET = ["close", "menu", "search", "star_o", "library", "board", "delete_f", "send"]


def size_plate():
    def b(dark):
        h = '<span></span>' + "".join(f'<span class="va-p-rh" style="justify-self:center">{ICON_MAP[k][0]}</span>' for k in SIZE_SET)
        r = ""
        for dp in (18, 24, 32):
            r += f'<span class="va-p-rh">{dp}dp · 선 {SW[dp]}</span>' + "".join(f"<span>{vi_dp(k, dp)}</span>" for k in SIZE_SET)
        st = ('<div class="va-p-sub" style="margin-top:14px">색 상태 — 24dp</div><div class="va-p-ist">'
              + sw(vi_dp("library", 24, "t2"), "기본 · 2단 글") + sw(vi_dp("library", 24, "t1"), "지금 · 1단 글")
              + sw(vi_dp("star_f", 24, "gd"), "앱 표식 · 금") + sw(vi_dp("delete_f", 24, "dg"), "위험 · 붉음")
              + sw(vi_dp("send", 24, "ac"), "보내기 · 보라") + sw(vi_dp("library", 24, "off"), "끔 · 0.38") + '</div>')
        return f'<div class="va-p-szr">{h}{r}</div>' + st
    rows = [
        ("격자 · 살아 있는 칸", "24dp · 가장자리 2dp 비움(20dp 안에 그림)", "—", "Material Symbols와 같은 격자 — 앱 그림과 자리 바꿈 가능"),
        ("선 굵기", "18dp 1.6 · 24dp 1.3 · 32dp 1.15(격자 단위)", "실제 1.2 · 1.3 · 1.53", "작을수록 굵게 광학 보정. Material Outlined(2)보다 가늘다"),
        ("끝 · 꺾임", "끝 자름(butt) · 꺾임 뾰족(miter, 한계 4)", "—", "바늘 ✕ · 육각 알약 꼭짓점과 같은 말"),
        ("점", "동그라미 점 대신 마름모(⋮ · 끌기 손잡이 · 정보 i · 그림의 해)", "—", "◆ 글머리 · 알약 안 마름모 점"),
        ("채움", "채운 별 · 보내기 · 바늘 ✕만 채움", "—", "앱이 Filled를 쓴 자리 그대로"),
        ("색", "기본 2단 글 · 지금 1단 글 · 앱 표식 금 · 위험 붉음 · 보내기 보라", "—", "색으로만 가르지 않는다(채움 · 모양도 다름)"),
    ]
    return plate("크기 18 · 24 · 32 — 어둡게 · 밝게", b, rows, "", w=1100, live=False)


def needle_cmp():
    def b(dark):
        x_m = ('<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>')
        return ('<div class="va-p-cmp">'
                f'<div>{x_m}지금 앱 Close<br>둥근 끝 · 2</div>'
                f'<div>{vi_dp("close", 32)}이 변형<br>바늘 ✕ · 32</div>'
                f'<div>{vi_dp("close", 18)}18</div>'
                '<div style="flex:1;white-space:normal;align-items:flex-start;text-align:left;line-height:1.5">가늘고 끝이 뾰족한 두 바늘이 엇갈리고 가운데 작은 별빛 — 게임의 모든 닫기(단서판 · 저장소 패널 · 확인 창). 시트 · 찾기 칸 · 선택 해제에 쓴다.</div>'
                '</div>')
    return plate("바늘 ✕", b, None, "", w=900, live=False)


# ═════════════════════════════ 토큰 구역 ═════════════════════════════
TYPE = [
    ("2단 머리 위 · 상위 이름", "— (새 역할)", "명조 400", 11.5, "1.3", "자간 0.06em · 3단 글", "CIVILIGHT", "font:400 9px/1.3 var(--fsr);letter-spacing:.06em;color:#8c8c94"),
    ("2단 머리 아래 · 화면 제목", "titleLarge 20 Bold", "명조 400", 19, "1.3", "게임 제목처럼 가늘게(굵게 → 보통)", "은빛 궁전의 밤", "font:400 15px/1.3 var(--fsr)"),
    ("붓질 띠 제목(시트 · 확인 창)", "headlineSmall 22 Bold", "명조 400", 21, "1.5", "띠 높이 = 글 줄의 72%", "새 프로젝트", "font:400 17px/1.5 var(--fsr)"),
    ("구역 제목(진행 중 · 보관)", "titleMedium 16", "명조 400", 19, "1.5", "붓질 띠 작은 것", "진행 중", "font:400 15px/1.5 var(--fsr)"),
    ("빈 화면 제목", "titleLarge 20 Bold", "명조 400", 20, "1.35", "", "첫 세계를 만들어 보세요", "font:400 16px/1.35 var(--fsr)"),
    ("프로젝트 · 문서 제목(줄)", "titleSmall 16 Bold 명조", "명조 400", 16, "1.3", "", "동쪽 회랑의 편지", "font:400 12.5px/1.3 var(--fsr)"),
    ("목록 · 설정 줄 제목", "titleMedium 16 SemiBold", "고딕 400", 15, "1.35", "", "자동 해상도 조절", "font:400 12px/1.35 var(--fs)"),
    ("본문", "bodyMedium 14 / 21", "고딕 400", 14, "1.6", "2단 글(보조 본문)", "흐림 없이 뒤 화면을 어둡게 해요", "font:400 11px/1.6 var(--fs)"),
    ("보조 · 메타", "bodySmall 12", "고딕 400", 12, "1.35", "3단 글", "오늘 9:41 · 원고 3장 · 위키 12", "font:400 9.5px/1.35 var(--fs);color:#8c8c94"),
    ("단추 글(알약)", "labelLarge 14 SemiBold 고딕", "명조 400", 15, "1", "게임 단추는 세리프", "이어 쓰기", "font:400 12px/1 var(--fsr)"),
    ("칩 · 고르기 막대 글", "labelLarge 14", "고딕 500", 14, "1", "고른 칸 600", "인물 4", "font:500 11px/1 var(--fs)"),
    ("큰 숫자", "—", "Silvernia 200(숫자만)", 43, "1", "금 · 한글은 명조로 떨어짐", "3", "font:200 34px/1 var(--fd);color:#C2AE98"),
    ("원고 대사 · 지침 · 장면", "ScriptText 16/25 · 14/21 · 명조 16/24 SemiBold", "그대로", 16, "1.56", "읽는 글은 바꾸지 않는다", "식기장 열쇠는 제가 늘 지니고 있습니다.", "font:400 12.6px/1.56 var(--fs)"),
]

SPACE = [(2, "알약 · 칩 사이 홈, 고르기 막대 칸 사이"), (4, "줄과 줄 사이 · 그림과 짧은 글"), (8, "알약 사이 · 칩 사이(6) · 판 안 작은 묶음"),
         (12, "줄 안 그림과 글 · 위 막대 세로 선 좌우(11)"), (16, "화면 좌우 여백 · 판 안 여백 · 떠 있는 단추 자리"),
         (20, "구역 머리 위 · 확인 창 판 좌우 여백"), (24, "판 사이 · 빈 화면 묶음"), (32, "빈 화면 좌우 · 큰 구역 사이"), (48, "누르는 칸 최소")]

CORNER = [
    ("판 · 시트 · 확인 창 · 메뉴 · 토스트", "앱 large 24 · 확인 창 28 · 스낵바 14", "0", "게임 판은 각진 직사각(설정 · 확인 창 · 의뢰 상세)"),
    ("목록 줄 · 카드 · 분류 상자 · 입력칸", "앱 medium 16 · CategoryBadge 8 · 입력 4/12", "0", "짙은 반투명 행 + 1px 테(설정 행 · 선택지)"),
    ("알약 · 떠 있는 단추 · 찾기 칸", "앱 원(999) · FAB 16/18", "양 끝 육각 — 가로 14dp × 세로 높이의 절반", "Compose <code>GenericShape</code> 경로(가로 · 세로 깎음 길이가 달라 <code>CutCornerShape</code>로는 안 됨)"),
    ("칩 · 스위치 홈", "앱 8 · 원", "양 끝 육각 — 가로 10dp · 9dp × 세로 절반", "<code>GenericShape</code> 같은 경로, 깎음 길이만 다름"),
    ("아이콘 단추 덮개 · 화자 원 · 라디오", "원", "원 그대로", "누르는 자리 · 사람 · 고르기 표식만 둥글다"),
    ("시트 손잡이 · 장면 블록", "앱 손잡이 둥근 · blockScene 0", "0", ""),
]

STROKE = [
    ("머리카락 선 · 판 테 · 줄 테", "1dp", "<code>--v4-ln</code> .16 / 판 <code>--v4-ln2</code> .30"),
    ("누르는 것의 테(입력 · 체크 · 스위치 · 찾기)", "1dp(체크 · 라디오 2dp)", "<code>--va-ln3</code> .46 / .52 — 3:1 넘김(이 모듈에서 새로 정함)"),
    ("고른 것 금 테", "1dp(입력 포커스 1.5dp)", "<code>mark</code> #C2AE98 / #76685A"),
    ("지금 항목 세로 띠", "4dp", "<code>link</code> #8FB2F2 / #3A4A8C"),
    ("포커스 고리", "2dp", "<code>link</code> #8FB2F2 / #3A4A8C"),
    ("오류 테", "1.5dp", "#F2B8B5 / #B3261E"),
    ("아이콘 선", "1.6 · 1.3 · 1.15(격자) = 1.2 · 1.3 · 1.53dp", "1단 · 2단 글"),
]

MOTION = [
    ("눌림 덮개 들어옴 · 빠짐", "100ms · 150ms", "Standard (0.2, 0, 0, 1)", "즉시"),
    ("고름 테 · 스위치 · 체크 · 라디오", "150ms", "Standard", "즉시"),
    ("메뉴 펼침", "150ms(위에서 아래로 열림)", "Standard", "즉시"),
    ("시트 오름", "450ms(닫힘 300ms 강조 가속)", "EmphasizedDecelerate (0.05, 0.7, 0.1, 1)", "즉시"),
    ("붓질 띠 그어짐(시트 · 확인 창 제목)", "150ms 쉼 + 450ms", "EmphasizedDecelerate", "없음(띠가 처음부터 있음)"),
    ("괘선 그어짐(알림)", "300ms → 마름모 120ms → 글 150ms", "EmphasizedDecelerate", "투명도 150ms"),
    ("알림 사라짐", "150ms", "투명도", "투명도"),
    ("진행 고리", "1100ms 한 바퀴 linear, 불러오는 동안만", "—", "멈춤"),
]

COLORS = [
    ("바탕(남흑)", "#1b1c2a → #16171f", "#F4F1EA", "앱 토큰 없음 — 정해 주실 것", ""),
    ("판", "#1d1f2c", "#fcfcfc", "<code>--v4-pn</code>", ""),
    ("1단 글", "#eeeeee", "#202020", "onSurface", "14.5 / 14.4"),
    ("2단 글", "#b4b4b4", "#646464", "onSurfaceVariant", "8.1 / 5.3"),
    ("3단 글", "#8c8c94", "#6b6b6b", "<code>--v4-t3</code>(밝게 #7a7a7a → #6b6b6b)", "5.1 / 4.7"),
    ("금(고름 · 큰 숫자 · 앱 표식)", "#C2AE98", "#76685A", "mark", "7.9 / 4.8"),
    ("남청(붓질 띠 · 지금 · 포커스)", "#3A4A8C → #283152 · 띠 #8FB2F2", "#8FB2F2 → #ECEEF7 · 띠 #3A4A8C", "linkOnBand · linkContainer · link", "7.9 / 7.3(띠)"),
    ("보라(보내기 · 지금 화자 · 링크)", "#C4B8F4", "#4B3AA6", "accent", "9.2 / 7.6"),
    ("위험", "#F2B8B5", "#B3261E", "M3 error 기본값", "9.9 / 5.8"),
    ("아이보리(주 알약)", "#F4F1EA", "#202020(뒤집음)", "markContainer", "글 14.4"),
]


def tokens_html():
    t = ('<h3>글꼴</h3><table class="va-p-tk"><tr><th>역할</th><th>지금 앱(M3 이름 · sp)</th><th>이 변형</th><th>크기 sp → px</th><th>줄 높이</th><th>비고</th><th>견본(어둡게)</th><th>견본(밝게)</th></tr>')
    for role, app, fam, sp, lh, note, s, st in TYPE:
        t += (f'<tr><td>{role}</td><td>{app}</td><td>{fam}</td><td>{sp} → {px(sp)}</td><td>{lh}</td><td>{note}</td>'
              f'<td class="smp"><span style="{st}">{s}</span></td><td class="smp lt"><span style="{st.replace("#8c8c94", "#6b6b6b").replace("#C2AE98", "#76685A")}">{s}</span></td></tr>')
    t += "</table>"
    t += '<p class="note v4-ref" style="max-width:1000px">글꼴 집합: 명조 = 시스템 Serif(앱 SerifFamily, 한글 Noto Serif CJK), 고딕 = 시스템 Sans(SansFamily). 큰 숫자만 Silvernia(라틴 숫자) — 시안 페이지에만 들어 있고 앱에 넣으려면 글꼴 허락이 필요하다(개인 · 비영리 팬 글꼴). 앱에서는 Noto Serif CJK ExtraLight로 대신할 수 있다.</p>'
    s = '<h3>간격 — 4dp 격자</h3><table class="va-p-tk"><tr><th>dp</th><th>px</th><th>견본</th><th>쓰는 곳</th></tr>'
    for dp, use in SPACE:
        s += f'<tr><td>{dp}</td><td>{px(dp)}</td><td><span class="va-p-sp"><i style="width:{dp * 2}px"></i></span></td><td>{use}</td></tr>'
    s += "</table>"
    c = '<h3>모서리</h3><table class="va-p-tk"><tr><th>부품</th><th>지금 앱(dp)</th><th>이 변형</th><th>견본</th><th>근거 · Compose</th></tr>'
    shapes = ['<span class="va-p-rd"></span>', '<span class="va-p-rd" style="height:20px"></span>',
              '<span class="va-p-rd" style="border:0;background:#8c8c94;clip-path:polygon(15px 0,calc(100% - 15px) 0,100% 50%,calc(100% - 15px) 100%,15px 100%,0 50%);width:70px"></span>',
              '<span class="va-p-rd" style="border:0;background:#8c8c94;clip-path:polygon(10px 0,calc(100% - 10px) 0,100% 50%,calc(100% - 10px) 100%,10px 100%,0 50%);width:56px;height:20px"></span>',
              '<span class="va-p-rd" style="border-radius:50%;width:30px"></span>', '<span class="va-p-rd" style="height:4px;width:30px;background:#8c8c94;border:0"></span>']
    for (a, b, v, n), shp in zip(CORNER, shapes):
        c += f"<tr><td>{a}</td><td>{b}</td><td>{v}</td><td>{shp}</td><td>{n}</td></tr>"
    c += "</table>"
    c += ('<p class="note v4-ref" style="max-width:1000px"><b>테마 데이터로 넣을 수 있는 것과 없는 것</b> · 모서리 0은 지금 테마 파일의 shape(small · medium · large · blockScene · blockNote, '
          'core/model Theme.kt 74–79)를 모두 0으로 두면 된다(데이터만). 양 끝 육각은 지금 테마에 「모양 종류」 키가 없어 데이터로는 못 넣는다 — 깎음 길이(가로 dp)를 받는 육각 <code>GenericShape</code>를 '
          'designsystem에 더하고 테마에 「pillShape: round | hex」 같은 키를 두어야 한다(코드 변경 · 정해 주실 것).</p>')
    w = '<h3>선 굵기</h3><table class="va-p-tk"><tr><th>쓰는 곳</th><th>굵기</th><th>색 · 토큰</th></tr>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c_}</td></tr>" for a, b, c_ in STROKE) + "</table>"
    m = ('<h3>움직임 — 앱 CvMotion 이징 + 짧은 길이</h3><table class="va-p-tk"><tr><th>무엇</th><th>길이</th><th>이징</th><th>동작 줄이기</th></tr>'
         + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c_}</td><td>{d}</td></tr>" for a, b, c_, d in MOTION) + "</table>"
         '<p class="note v4-ref" style="max-width:1000px">이징은 앱 CvMotion 세 가지(Standard · EmphasizedDecelerate · EmphasizedAccelerate)만. 길이는 CvMotion Short 150 · Medium 300에 더해 눌림 100 · 띠 360 · 괘선 240 · 마름모 120 · 진행 고리 1100을 새로 쓴다(CvMotion에 없는 값 — 정해 주실 것). 늘 도는 장식 움직임은 없다 — 진행 고리만 불러오는 동안 돈다. '
         '붓질 띠 · 괘선은 「(새 효과)」: 지금 앱에 없는 움직임.</p>')
    co = '<h3>색 — 부품이 쓰는 토큰 · 대비(바탕 위)</h3><table class="va-p-tk"><tr><th>역할</th><th>어둡게</th><th>밝게</th><th>앱 토큰</th><th>대비(어둡게 / 밝게)</th></tr>'
    for a, d, l, tk, cr in COLORS:
        def chip(v):
            first = v.split(" ")[0]
            return f'<span class="va-p-sw2" style="background:{first}"></span>{v}' if first.startswith("#") else v
        co += f"<tr><td>{a}</td><td>{chip(d)}</td><td>{chip(l)}</td><td>{tk}</td><td>{cr}</td></tr>"
    co += "</table>"
    return t + s + c + w + m + co


# ═════════════════════════════ 눌러 보기 ═════════════════════════════
JS = r"""<script>(()=>{
const sec=document.getElementById('va-components'); if(!sec) return;
// 동작 줄이기 미리보기(이 구역만)
const rm=document.getElementById('va-p-rm'); if(rm) rm.addEventListener('change',()=>{document.querySelectorAll('#va-components,#va-icons,#va-tokens').forEach(s=>s.classList.toggle('va-p-rm',rm.checked))});
const replay=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c)};
sec.querySelectorAll('[data-va-replay]').forEach(b=>b.addEventListener('click',()=>{
  sec.querySelectorAll('.va-p-live.va-p-play').forEach(f=>replay(f,'va-p-go'));
  const t=sec.querySelector('.va-p-tph'); if(t){const ts=t.querySelector('[data-va-toast]');ts.classList.remove('off');replay(t,'va-p-tgo');arm(ts)}
}));
// 켜고 끄기(스위치 줄 · 체크 줄 · 별)
sec.querySelectorAll('.va-p-live [data-va-tg]').forEach(r=>r.addEventListener('click',()=>{
  const s=r.querySelector('.va-p-swc,.va-p-chk'); if(s) s.classList.toggle('on'); else r.classList.toggle('on');
  if(r.classList.contains('va-p-ib')){const on=r.classList.contains('on');r.innerHTML=on?STAR_F:STAR_O;}
}));
// 라디오 줄
sec.querySelectorAll('[data-va-rg]').forEach(g=>g.querySelectorAll('[data-va-r]').forEach(r=>r.addEventListener('click',()=>{g.querySelectorAll('[data-va-r]').forEach(x=>x.classList.toggle('on',x===r))})));
// 칩 · 고르기 막대
sec.querySelectorAll('[data-va-cg]').forEach(g=>g.querySelectorAll('[data-va-chip]').forEach(c=>c.addEventListener('click',()=>{g.querySelectorAll('[data-va-chip]').forEach(x=>x.classList.toggle('on',x===c))})));
sec.querySelectorAll('[data-va-seg]').forEach(g=>g.querySelectorAll('button').forEach(c=>c.addEventListener('click',()=>{g.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===c))})));
// 찾기 칸 ✕
sec.querySelectorAll('[data-va-q]').forEach(q=>{const x=q.parentNode.querySelector('[data-va-clr]');
  q.addEventListener('input',()=>{x.style.visibility=q.value?'visible':'hidden'});
  x.addEventListener('click',e=>{e.preventDefault();q.value='';x.style.visibility='hidden';q.focus()})});
// 메뉴
sec.querySelectorAll('.va-p-mnph').forEach(f=>{const ph=f.querySelector('.ph.dk'); if(!ph) return; const mn=ph.querySelector('.va-p-mn');
  ph.addEventListener('click',e=>{const mo=e.target.closest('[data-va-mo]');
    if(mo){const r=mo.getBoundingClientRect(),s=ph.getBoundingClientRect(),k=s.width/300;
      const open=mn.classList.contains('on')&&mn.dataset.at===String(r.top); mn.classList.remove('on');
      if(!open){mn.style.top=((r.bottom-s.top)/k-4)+'px';mn.dataset.at=String(r.top);void mn.offsetWidth;mn.classList.add('on','anim');}
      return;}
    if(!e.target.closest('.va-p-mn')) mn.classList.remove('on'); else if(!e.target.closest('.is-off')) mn.classList.remove('on');
  })});
// 알림
let tt=null; const arm=ts=>{};   // 견본은 사라지지 않게 둔다(앱은 4초 뒤 사라짐)
sec.querySelectorAll('.va-p-tph').forEach(f=>{const ts=f.querySelector('[data-va-toast]'); arm(ts);
  f.querySelector('[data-va-undo]').addEventListener('click',()=>{ts.classList.add('off');clearTimeout(tt);setTimeout(()=>{ts.classList.remove('off');replay(f,'va-p-tgo');arm(ts)},700)})});
})();</script>"""
JS = JS.replace("(()=>{\nconst sec", "(()=>{\nconst STAR_F=" + json.dumps(vi("star_f", 19)) + ",STAR_O=" + json.dumps(vi("star_o", 19)) + ";\nconst sec", 1)


def ctlbar():
    return ('<div class="va-p-ctlbar"><button data-va-replay>다시 보기 — 시트 · 확인 창 붓질 띠 · 알림 괘선</button>'
            '<label><input type="checkbox" id="va-p-rm"> 동작 줄이기로 보기(이 페이지의 세 구역)</label></div>')


def components_items():
    return [
        p_topbar(), p_buttons(), p_iconbtn(), p_fab(), p_chips(), p_rows(), p_fields(), p_controls(), p_misc(), p_other(), p_toasts(),
        ph_menu(True), ph_menu(False), ph_sheet(True), ph_sheet(False), ph_dialog("del", True), ph_dialog("del", False), ph_dialog("ink", True),
        ph_toast(),
    ]


SECTIONS = [
    {"id": "va-components", "nav": "A · 컴포넌트", "title": "컴포넌트 — 앱이 쓰는 부품 전부를 남흑 밤하늘 겉으로",
     "lede": "앱 코드(core/designsystem · core/ui · feature/*)에서 실제 쓰는 부품만, 상태별(기본 · 눌림 · 고름 · 포커스 · 끔 · 오류 · 비어 있음 · 불러오는 중)로 어둡게 · 밝게 함께 그렸다. "
             "판의 크기는 휴대폰 틀과 같은 비율(380dp → 300px, ×0.79)이고 사양 표에 dp · sp · px · 토큰을 함께 적었다. 앱에 없는 상태는 그리지 않고 표에 「앱에 없음」으로 남겼다(글자 수 하나만 꼬리표를 달아 참고로 그림). "
             "견본의 맨 위 줄 · 「눌러 보기」 칸은 실제로 눌린다(누르는 동안 눌림, 키보드 Tab 이동 때 포커스 고리).",
     "pre": ctlbar(),
     "items": components_items(),
     "notes": '<h3 style="margin-top:28px">앱 부품 → 이 변형 대응표</h3>' + map_table()
              + '<p class="note v4-ref" style="max-width:1000px"><b>일부러 다르게 한 것</b> · ① 앱이 보라로 칠한 라디오 줄 고름 테 · 체크 · 라디오 · 스낵바 동작 글을 금 테 / 보조 알약으로 바꿨다(보라는 보내기 · 지금 화자 · 링크에만). '
                '② 모든 모서리를 0으로, 알약 · 칩 · 찾기 칸 · 떠 있는 단추 · 스위치 홈은 양 끝 깎음으로. ③ 화면 제목 · 단추 글을 굵은 명조 → 보통 굵기 명조로(게임 세리프). '
                '④ 밝게의 3단 글을 #7a7a7a → #6b6b6b로(대비 3.8 → 4.7:1), 누르는 것의 테를 .30 → .46 / .52로(3:1 넘김) — v4_kit 값과 다르다. '
                '⑤ 빈 화면에 가는 선 그림 하나를 더함(앱 EmptyState에는 없음, 찾기 결과 없음은 그림 없이). '
                '⑥ 색 규칙 밖 사용 — 남청을 포커스 고리(키보드 · 스위치 접근)에도 썼다(「지금 여기」라는 뜻으로 넓힘). 금을 스위치 켬의 홈 면(18%) · 입력 커서에도 썼다(「고른 칸」의 연장). 둘 다 정해 주실 것.</p>'
              + JS},
    {"id": "va-icons", "nav": "A · 아이콘", "title": "아이콘 — 앱 그림 " + str(len(ICONS)) + "개를 이 변형의 가는 선으로",
     "lede": "앱 코드의 <code>Icons.*</code>를 모두 모아(디버그 화면 제외) 같은 뜻 · 같은 자리로 다시 그렸다. 24dp 격자 · 가는 선 · 끝 자름 · 뾰족한 꺾임 · 점은 마름모. "
             "게임 근거: 설정 탭 줄 · 메뉴 타일 · 대화 선택지의 「테 없는 흰 선 아이콘」(가는 선), 바늘 ✕(뾰족한 끝). 끝 모양을 적은 게임 근거는 없어 바늘 ✕에 맞췄다. "
             "아래 격자는 1:1(24dp = 24px)로 그렸다. 같은 그림을 두 뜻에 쓰는 것(모래시계 = 사무소 · 사건, 펼친 책 = 서재 · 용어)은 앱 그대로.",
     "items": ['<div style="width:100%"><div class="va-p-sub" style="font-size:12px;margin:0 0 8px;color:var(--ink2)">어둡게 · 남흑</div>' + icon_grid(False)
               + '<div class="va-p-sub" style="font-size:12px;margin:18px 0 8px;color:var(--ink2)">밝게 · 아이보리</div>' + icon_grid(True) + '</div>',
               size_plate(), needle_cmp()],
     "notes": '<p class="note v4-ref" style="max-width:1000px"><b>앱 코드에서 모은 것</b> · grep <code>Icons.(Outlined|Filled|AutoMirrored).*</code> — 디버그 화면(EffectsLab) 제외 약 100가지. '
              '여기 그린 ' + str(len(ICONS)) + '개는 화면에서 자주 보이는 것과 위키 분류 아이콘 전부(CvIcons.category: 인물 · 국가 · 세력 · 장소 · 책 · 별 · 사건 · 동물 · 보석 · 기타). core/brand의 그림은 앱 아이콘(런처) 후보라 여기서 뺐다. 남은 것(자르기 · 회전 · 색 뽑기 · 팔레트 · 지문 · 화면 맞춤 · 표지 아이콘 여덟(성 · 숲 · 닻 · 해 · 달 · 불꽃 · 음표 · 열쇠) 등 한 화면에만 나오는 것)은 같은 규칙으로 옮기면 된다.</p>'},
    {"id": "va-tokens", "nav": "A · 토큰", "title": "글꼴 · 간격 · 모서리 · 선 · 움직임 · 색 토큰",
     "lede": "부품 판이 쓰는 값을 한곳에. 왼쪽은 지금 앱(core/designsystem Theme.kt · Components.kt), 오른쪽은 이 변형. 크기는 dp · sp, 괄호 안은 시안 틀(×0.79) px.",
     "items": ['<div style="width:100%;max-width:1240px">' + tokens_html() + '</div>']},
]
