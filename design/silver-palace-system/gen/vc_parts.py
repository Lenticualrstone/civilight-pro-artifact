"""4판 변형 C 「의뢰 서류철」 — 부품 · 아이콘 · 토큰 (gen/variant.py c --only vc_parts).

세 구역
1. vc-components — 앱이 실제로 쓰는 부품 전부를 이 변형 겉으로. 상태(기본 · 눌림 · 고름 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중)
   × 어둡게(먹 #111111) · 밝게(#F9F9F9). 사양 표 = dp · sp · 300 틀 px · 색 토큰 · 앱 파일:줄.
2. vc-icons      — 앱 그림(core/designsystem CvIcons + 화면에서 쓰는 Material 아이콘, 디버그 화면 제외 106가지)을
   이 변형의 선 규칙(1.35dp 가는 선 · 끝 네모 · 꺾임 뾰족 · 네모 귀퉁이 45° 깎음 · 점 = 작은 정사각)으로 다시 그림.
3. vc-tokens     — 글꼴 · 간격 · 모서리 · 선 · 움직임 · 색 토큰(variant-brief-2 「변형별 값」 C 절 그대로).

C의 값(브리프 2): 바탕 어둡게 #111111 · 판 #1a1a1a · 행 rgba(255,255,255,.04) + 1px rgba(255,255,255,.12)
/ 밝게 바탕 #F9F9F9 · 행 #FFFFFF + 1px rgba(0,0,0,.12). 지금 항목 = 앞 ▶ 6px + 왼쪽 3dp 남청 띠(#283152 면 + #8FB2F2 띠 / #ECEEF7 면 + #3A4A8C 띠).
고름 · 체크 · 라디오 = 앱 보라. 금 = 숫자 · 앱 금 표식(즐겨찾기 별 · 고정 핀)만. 붓질 띠 = 확인 창 제목 한 곳.

앱 코드에서 확인한 것(앱 저장소 · 읽기만, 파일:줄):
- core/designsystem Components.kt — CvMotion 79–88 · CvIcons 91–113 · CvTopBar 64dp 120–145 · Back/MenuButton 147–155 · CvFab 159–176
  · Avatar 180–198 · ListRow 56dp 202–234 · SectionLabel 237–243 · Hairline 246 · CvCard 249–265 · SearchField 268–293 · EmptyState 296–307 · SaveStatus 311–323
- core/designsystem Segmented.kt 39–86(고르기 막대 — 보라 없음, 끔 0.38) · Theme.kt 152–166(글꼴) · 210–219(모양)
- core/ui Overlays.kt 135–168 CvAlertDialog · 173–198 CvModalBottomSheet · 202–227 CvDropdownMenu · NewDocSheet.kt 112–121 accentTextFieldColors(입력 초점 = 보라)
- core/ui ColorPicker.kt 493–523 헥스 입력 오류 + 안내 글
- feature/home Common.kt 56–68 스낵바(동작 글 = 보라) · 72–93 ConfirmDialog(destructive · inkButton) · Library.kt 189–195 보관 알림 · 396–402 삭제 확인 · 455–479 프로젝트 메뉴 · 500–525 새 프로젝트 시트
- feature/home LibraryShelf.kt 416–427 InkFab · LibraryLists.kt 104–128 ProjectRow · 145–157 즐겨찾기 빈 화면 · 325–345 기밀 서고 메뉴 · ProjectSettings.kt 186–199 기밀로 숨기기(inkButton) · 224–287 SettingRow · 스위치
- feature/home HomeArrange.kt 331–345 끌기 손잡이 · ⋮ · 앞으로/뒤로 옮기기 · Overview.kt 523 이어 쓰기 · 607 「장 3 · 블록 48」 · 656 「2개 · 장 · 위키 문서」
- feature/settings EffectsContent.kt 228–246 RadioRow(보라 2dp 테 + accentContainer, 라디오는 기본 먹) · 251–276 SegRow · 281–297 SwitchRow
- feature/wiki WikiListScreen.kt 121–137 찾기 · 분류 칩(고름 = subtle 1dp 테) · 147–163 빈 화면 · AccentColors.kt 43–61 · Dialogs.kt 68–77 CategoryBadge · 178 · 230 라디오(보라)
- feature/mindmap Dialogs.kt 314 · core/ui Events.kt 139 체크(보라) · feature/scenario Composer.kt 215–224 보내기(보라 원) · Portraits.kt 37–55 지금 화자 보라 고리
- app ProjectPanel.kt 125–175 프로젝트 패널 · 281–320 PanelItem(지금 = 보라 3dp 막대 + bandSelection 면)

게임 근거: research/sp-v4-whole-ui-grammar.md 2절 — 의뢰 목록 ▶ + 남청 띠(지금 항목 4곳) · 큰 가는 세리프 숫자(7곳) · ◆ 글머리(4곳) ·
짙은 반투명 행 + 1px 테(3곳) · 아이콘 탭 줄, 지금 = 고리(3곳) · 괘선 사이 알림(4곳) · 남청 붓질 띠(5곳 — 이 변형은 확인 창 제목만).
게임 캡처는 넣지 않는다(© Elementa Games).
"""
import json
import math

from base import phone, IC
from v4_kit import art, BAND_L

USES_DM = False
K = 0.79   # 380dp → 300px


def px(dp):
    v = dp * K
    return f"{v:.0f}" if abs(v - round(v)) < .05 else f"{v:.1f}"


# ═════════════════════════════ 아이콘 — 이 변형의 선 ═════════════════════════════
# 24dp 격자, 살아 있는 칸 3–21(가장자리 3dp 비움). 선 1.35(24dp) — 작게 쓸수록 굵게 광학 보정(SW).
# 끝 = 네모(square), 꺾임 = 뾰족(miter). 네모 테의 네 귀퉁이는 45°로 1.5 깎는다(서류철 · 양 끝 뾰족한 알약과 같은 말).
# 점은 작은 정사각(◆ 글머리와 겹치지 않게 회전하지 않음). 원은 원 그대로(돋보기 · 시계 · 고리).
SW = {14: 1.75, 18: 1.6, 20: 1.5, 24: 1.35, 32: 1.15, 40: 1.0}


def _sw(dp):
    for k in (14, 18, 20, 24, 32):
        if dp <= k + 1:
            return SW[k]
    return SW[40]


def R(x, y, w, h, c=1.5):
    """귀퉁이를 45°로 c만큼 깎은 네모(닫힌 경로)."""
    return f"M{x + c} {y}H{x + w - c}L{x + w} {y + c}V{y + h - c}L{x + w - c} {y + h}H{x + c}L{x} {y + h - c}V{y + c}Z"


def P(d):
    return f'<path d="{d}"/>'


def Q(x, y, s=2.0):
    """작은 정사각 점(채움)."""
    return f'<path d="M{x - s / 2:g} {y - s / 2:g}h{s:g}v{s:g}h-{s:g}z" fill="currentColor" stroke="none"/>'


def C(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'


def F(d):
    return f'<path d="{d}" fill="currentColor" stroke="none"/>'


def _gear():
    pts = []
    for i in range(8):
        t = i * math.pi / 4
        for r, da in ((6.6, -.42), (8.9, -.2), (8.9, .2), (6.6, .42)):
            pts.append((12 + r * math.cos(t + da), 12 + r * math.sin(t + da)))
    return '<path d="M' + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + 'z"/>' + C(12, 12, 3)


_STAR = "M12 3.4l2.6 5.5 6 .8-4.4 4.1 1.1 5.9L12 16.8l-5.3 2.9 1.1-5.9-4.4-4.1 6-.8z"
_NEEDLE = ('<path d="M3.6 3.6L13 11.1 20.4 20.4 10.9 13z" fill="currentColor" stroke="none"/>'
           '<path d="M20.4 3.6L13 13 3.6 20.4 11 10.9z" fill="currentColor" stroke="none"/>')
_BIN = "M4 6.5h16M9.5 6.5V4h5v2.5M6 6.5l1 14h10l1-14"
_CLOUD = "M7 18.5h10.5a3.6 3.6 0 0 0 .5-7.2 5.6 5.6 0 0 0-10.8-1.2A4.2 4.2 0 0 0 7 18.5z"
_PEN = "M4.5 19.5v-3.6L15.4 5l3.6 3.6L8.1 19.5z"
_PERSON = C(12, 8, 3.6) + P("M4.5 20.5c.6-4 3.6-6.5 7.5-6.5s6.9 2.5 7.5 6.5z")
_PIN = "M9 3.5h6l-.9 5.5 3.4 3.5H6.5L9.9 9z"

# (Material 이름, 앱 이름 · 쓰는 곳, 그림)
ICONS = [
    # ── 화면 틀 · 공통 동작 (CvIcons 91–97)
    ("Outlined.Menu", "사이드 패널 ≡", P("M3.5 6.5h17M3.5 12h17M3.5 17.5h11")),
    ("AutoMirrored.Outlined.ArrowBack", "뒤로 ←", P("M20 12H4.6M10.2 6.4L4.6 12l5.6 5.6")),
    ("Outlined.Add", "새 문서 · 새 프로젝트 +", P("M12 4v16M4 12h16")),
    ("Outlined.Close", "닫기 · 취소 · 검색어 삭제", _NEEDLE),
    ("Outlined.Search", "찾기", C(10.5, 10.5, 6.2) + P("M15 15l5.5 5.5")),
    ("Outlined.Bookmark", "표식(CvIcons.Mark)", P("M6.5 3.5h11v17L12 16.2l-5.5 4.3z")),
    ("Outlined.MoreVert", "더 보기 ⋮", Q(12, 5.5, 2.4) + Q(12, 12, 2.4) + Q(12, 18.5, 2.4)),
    ("Outlined.Check", "고름 ✓ · 지금 화자 ✓", P("M4.5 12.6l5 5 10-10.2")),
    ("Filled.Check", "앱 아이콘 고름 ✓", '<path d="M4.5 12.6l5 5 10-10.2" stroke-width="2.2"/>'),
    ("Filled.CheckCircle", "고른 테마", f'<circle cx="12" cy="12" r="9" fill="currentColor" stroke="none"/><path class="ko" d="M7.6 12.4l3 3 5.8-6"/>'),
    ("Outlined.ChevronRight", "다음 ›", P("M9.5 5.5L16 12l-6.5 6.5")),
    ("Outlined.ChevronLeft", "이전 ‹", P("M14.5 5.5L8 12l6.5 6.5")),
    ("AutoMirrored.Outlined.KeyboardArrowRight", "설정 줄 끝 ›", P("M10 7.5l4.5 4.5-4.5 4.5")),
    ("Outlined.KeyboardArrowUp", "위로", P("M7.5 14l4.5-4.5 4.5 4.5")),
    ("Outlined.KeyboardArrowDown", "아래로", P("M7.5 10l4.5 4.5 4.5-4.5")),
    ("Outlined.ExpandMore", "펼치기", P("M5.5 9.2L12 15.7l6.5-6.5")),
    ("Outlined.ExpandLess", "접기", P("M5.5 14.8L12 8.3l6.5 6.5")),
    ("Outlined.ArrowDropDown", "고르기 ▾", F("M7 10h10l-5 5.5z")),
    ("Outlined.ArrowUpward", "앞으로 옮기기", P("M12 20V4.6M6.4 10.2L12 4.6l5.6 5.6")),
    ("Outlined.ArrowDownward", "뒤로 옮기기", P("M12 4v15.4M6.4 13.8l5.6 5.6 5.6-5.6")),
    ("Outlined.DragIndicator", "끌기 손잡이", "".join(Q(x, y, 2.4) for x in (9, 15) for y in (6, 12, 18))),
    ("Outlined.Edit", "편집 · 이름 · 소개 수정", P(_PEN) + P("M13 7.4l3.6 3.6")),
    ("Outlined.DriveFileRenameOutline", "장 제목 수정", P("M4.5 16.6v-3l8.8-8.8 3 3-8.8 8.8zM11.5 20.5h9")),
    ("Outlined.Restore", "처음 값으로", P("M4.6 12a7.4 7.4 0 1 1 2.2 5.3M4.6 12l-1.8-2M4.6 12l2-1.8M12 8v4.4l3 1.8")),
    # ── 사무소 · 서재 · 패널
    ("Outlined.HourglassEmpty", "사무소 · 사건", P("M6 3.5h12M6 20.5h12M7.5 3.5V6l4.5 6-4.5 6v2.5M16.5 3.5V6L12 12l4.5 6v2.5")),
    ("Outlined.AutoStories", "서재 · 용어", P("M12 6.6C9.8 5 6.8 4.6 3.5 5v13.6c3.3-.4 6.3 0 8.5 1.6 2.2-1.6 5.2-2 8.5-1.6V5c-3.3-.4-6.3 0-8.5 1.6zM12 6.6v13.6")),
    ("Outlined.Dashboard", "개요", P(R(4, 4, 7, 9, 1)) + P(R(13, 4, 7, 5, 1)) + P(R(13, 11, 7, 9, 1)) + P(R(4, 15, 7, 5, 1))),
    ("Outlined.EditNote", "원고", P("M3.5 6.5h12M3.5 10.5h12M3.5 14.5h7M12.5 20.5v-2.8l5.9-5.9 2.8 2.8-5.9 5.9z")),
    ("Outlined.AccountTree", "추리 보드", P(R(3.5, 3.5, 6, 5, 1)) + P(R(14.5, 9.5, 6, 5, 1)) + P(R(14.5, 16, 6, 4.5, 1)) + P("M6.5 8.5v9.7h8M6.5 12h8")),
    ("AutoMirrored.Outlined.Article", "위키", P(R(4.5, 3.5, 15, 17)) + P("M8 8h8M8 12h8M8 16h5")),
    ("AutoMirrored.Outlined.LibraryBooks", "조사 수첩", P(R(7.5, 3.5, 13, 13)) + P("M3.5 7.5v13h13M10.5 7.5h7M10.5 10.8h7M10.5 14h4")),
    ("Outlined.Lock", "기밀 서고", P(R(5.5, 10.5, 13, 10)) + P("M8.2 10.5V7.6a3.8 3.8 0 0 1 7.6 0v2.9") + Q(12, 15.5, 2.2)),
    ("Outlined.LockOpen", "기밀 해제", P(R(5.5, 10.5, 13, 10)) + P("M8.2 10.5V7.6a3.8 3.8 0 0 1 7.4-1.2") + Q(12, 15.5, 2.2)),
    ("Outlined.Fingerprint", "지문으로 열기", P("M5 8.6a8.6 8.6 0 0 1 14 0M6.6 18.6A9 9 0 0 1 5.8 13a6.2 6.2 0 0 1 12.4 0v.6M9.6 20.4a12 12 0 0 1-1.1-7.4 3.5 3.5 0 0 1 7 0c0 2.4.3 4.4 1 6.3M12 12.8c0 3.1.5 5.6 1.7 7.8")),
    ("Outlined.QrCodeScanner", "웹에 연결", P("M3.5 8V3.5H8M16 3.5h4.5V8M20.5 16v4.5H16M8 20.5H3.5V16") + P("M8 8h3v3H8zM13 8h3v3h-3zM8 13h3v3H8z") + Q(14.5, 14.5, 3)),
    ("Outlined.Link", "웹과 연결됨 · 링크", P("M10.4 13.6a3.9 3.9 0 0 0 5.5 0l3.3-3.3a3.9 3.9 0 0 0-5.5-5.5l-1.4 1.4M13.6 10.4a3.9 3.9 0 0 0-5.5 0l-3.3 3.3a3.9 3.9 0 0 0 5.5 5.5l1.4-1.4")),
    ("Outlined.LinkOff", "연결 끊기", P("M13.8 6.2l.1-.1a3.9 3.9 0 0 1 5.5 5.5l-2 2M10.2 17.8l-.1.1a3.9 3.9 0 0 1-5.5-5.5l2-2M4 4l16 16")),
    ("Outlined.Wifi", "같은 와이파이", P("M3 9.5a13 13 0 0 1 18 0M6 12.8a8.6 8.6 0 0 1 12 0M9 16a4.2 4.2 0 0 1 6 0") + Q(12, 19, 2.4)),
    ("Outlined.Tune", "앱 설정 · 보정", P("M3.5 7h9M17.5 7h3M3.5 17h3M10.5 17h10M14.5 4.5v5M8.5 14.5v5")),
    ("Outlined.Settings", "설정 · 프로젝트 설정", _gear()),
    ("Outlined.StarOutline", "즐겨찾기", P(_STAR)),
    ("Filled.Star", "즐겨찾기 됨(앱 금)", F(_STAR)),
    ("Outlined.Star", "분류 · 별(Material 「Star」는 찬 별)", F(_STAR)),
    # ── 파일 · 정리
    ("Outlined.Archive", "보관", P(R(3.5, 4, 17, 4.5, 1)) + P("M5 8.5V20h14V8.5M12 11v6M9.6 14.6l2.4 2.4 2.4-2.4")),
    ("Outlined.Unarchive", "되돌리기", P(R(3.5, 4, 17, 4.5, 1)) + P("M5 8.5V20h14V8.5M12 17.5v-6M9.6 13.9l2.4-2.4 2.4 2.4")),
    ("Outlined.Inventory2", "보관(원고 · 보관한 문서)", P(R(3.5, 4, 17, 4.5, 1)) + P("M5 8.5V20h14V8.5M9.5 12h5")),
    ("Outlined.Delete", "삭제", P(_BIN) + P("M10.2 10.5v6.5M13.8 10.5v6.5")),
    ("Outlined.DeleteOutline", "삭제(블록 · 노드)", P(_BIN)),
    ("Outlined.DeleteForever", "영구 삭제", P(_BIN) + P("M9.8 11l4.4 5.6M14.2 11l-4.4 5.6")),
    ("Outlined.IosShare", "파일로 내보내기", P("M12 3.5v11M8.2 7.3L12 3.5l3.8 3.8M8.5 10H5.5v10.5h13V10h-3")),
    ("Outlined.FileOpen", "파일 열기 · 테마 파일 열기", P("M6 3.5h8l4.5 4.5v4M14 3.5V8h4.5M6 3.5v17h6") + P("M15 15.5h5.5M17.8 12.8l2.7 2.7-2.7 2.7")),
    ("Outlined.Description", "문서 · 라이선스", P("M6 3.5h8l4.5 4.5v12.5H6zM14 3.5V8h4.5M9 12.5h6M9 16h6")),
    ("Outlined.OpenInNew", "열기 · 바깥 링크", P("M13.5 4h6.5v6.5M20 4l-9 9M18 14v6H4V6h6")),
    ("Outlined.ContentCopy", "복사", P(R(8.5, 8.5, 11, 12)) + P("M15.5 8.5v-5h-12v12h5")),
    # ── 저장 · 알림
    ("Outlined.CloudDone", "저장됨", P(_CLOUD) + P("M9.5 14.1l2 2 3.6-3.6")),
    ("Outlined.Sync", "저장 중", P("M19 12a7 7 0 0 1-12.3 4.6M5 12a7 7 0 0 1 12.3-4.6M17.6 3.6v4h-4M6.4 20.4v-4h4")),
    ("Outlined.ErrorOutline", "저장 실패", C(12, 12, 8.5) + P("M12 7.2v6") + Q(12, 16.4, 2.2)),
    ("Outlined.Info", "정보 · 비망록", C(12, 12, 8.5) + P("M12 10.8v5.8") + Q(12, 7.8, 2.2)),
    ("Outlined.HelpOutline", "미확인 · 물음", C(12, 12, 8.5) + P("M9.5 9.6a2.6 2.6 0 1 1 3.6 2.4c-.8.4-1.1.9-1.1 1.8v.6") + Q(12, 16.9, 2)),
    # ── 위키 분류(CvIcons.category 100–112)
    ("Outlined.Person", "인물", _PERSON),
    ("Outlined.Flag", "국가", P("M5.5 21V3.5M5.5 4.5h13l-3 4 3 4h-13")),
    ("Outlined.Shield", "세력", P("M12 3.5l7.5 2.8V12c0 4.4-3.1 7.4-7.5 9-4.4-1.6-7.5-4.6-7.5-9V6.3z")),
    ("Outlined.Place", "장소", P("M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z") + Q(12, 10, 2.8)),
    ("Outlined.Pets", "분류 · 동물", P("M12 13.2c-2.8 0-5.5 3.3-5.5 5.4 0 1.3 1 1.9 2.3 1.9 1.2 0 2-.6 3.2-.6s2 .6 3.2.6c1.3 0 2.3-.6 2.3-1.9 0-2.1-2.7-5.4-5.5-5.4z") + Q(8.5, 6.5, 2.6) + Q(15.5, 6.5, 2.6) + Q(4.8, 10.6, 2.6) + Q(19.2, 10.6, 2.6)),
    ("Outlined.Diamond", "분류 · 보석", P("M7 4.5h10l3.5 5L12 20 3.5 9.5zM3.5 9.5h17M9.5 4.5L8 9.5l4 10.5 4-10.5-1.5-5")),
    ("AutoMirrored.Outlined.Label", "기타 분류", P("M3.5 6.5h12l5 5.5-5 5.5h-12z")),
    ("Outlined.Category", "분류 · 분류 변경", P("M12 3.5l4.6 7.5H7.4z") + C(17, 17, 3.5) + P(R(3.5, 13.5, 7, 7, 1))),
    # ── 원고 · 위키 편집 · 추리 보드
    ("Outlined.Send", "보내기(메뉴 · 보낸 표식)", P("M3.5 4.2l17 7.8-17 7.8 2.6-7.8zM6.1 12h6")),
    ("AutoMirrored.Filled.Send", "보내기(원고 입력 · 보라 원)", F("M3.5 4.2l17 7.8-17 7.8 2.6-7.8z")),
    ("Outlined.PushPin", "고정", P(_PIN) + P("M12 12.5V21")),
    ("Filled.PushPin", "고정됨(앱 금)", F(_PIN) + P("M12 12.5V21")),
    ("Outlined.StickyNote2", "메모 · 단서", P("M4 4h16v10.6L14.6 20H4zM14.6 20v-5.4H20")),
    ("Outlined.Hub", "추리 보드에서 보기 · 노드", C(12, 12, 2.6) + C(5, 5.5, 1.8) + C(19, 5.5, 1.8) + C(12, 20, 1.8) + P("M6.3 6.8l3.8 3.4M17.7 6.8l-3.8 3.4M12 14.6v3.6")),
    ("AutoMirrored.Outlined.ViewList", "목록으로 보기", Q(5, 6.5, 2.4) + Q(5, 12, 2.4) + Q(5, 17.5, 2.4) + P("M9 6.5h11.5M9 12h11.5M9 17.5h11.5")),
    ("Outlined.FitScreen", "맞추기", P("M3.5 8V3.5H8M16 3.5h4.5V8M20.5 16v4.5H16M8 20.5H3.5V16") + P(R(7.5, 8.5, 9, 7, 1))),
    ("Outlined.HistoryEdu", "장(노드)", P("M20 4c-6 1-11 5-13 12l-2 4.5M20 4c-1 4-3 7-7 9M9.4 14.6l2.5 2.4")),
    ("Outlined.AddBox", "블록 넣기", P(R(4, 4, 16, 16)) + P("M12 8v8M8 12h8")),
    ("Outlined.Superscript", "각주", P("M4 8.5l7.5 10.5M11.5 8.5L4 19M15 5.4a2 2 0 0 1 4 .4c0 1.7-4 2.6-4 4.7h4")),
    ("Outlined.SwapHoriz", "유형 변경", P("M4 8.5h15.2M15.6 4.9l3.6 3.6-3.6 3.6M20 15.5H4.8M8.4 11.9l-3.6 3.6 3.6 3.6")),
    ("Outlined.KeyboardHide", "키보드 내리기", P(R(3.5, 4, 17, 10, 1)) + P("M7 10.5h10M9 17l3 3 3-3") + Q(7, 7, 1.6) + Q(10.3, 7, 1.6) + Q(13.7, 7, 1.6) + Q(17, 7, 1.6)),
    ("Outlined.AttachFile", "문서 연결", P("M16.5 7.5v8.5a4.5 4.5 0 0 1-9 0V6.5a3 3 0 0 1 6 0v9a1.5 1.5 0 0 1-3 0V8")),
    ("Outlined.FormatQuote", "용어 · 말투", P("M4.5 17.5l2.5-5H4.5V6.5h6v6l-2.5 5zM13.5 17.5l2.5-5h-2.5V6.5h6v6l-2.5 5z")),
    ("Outlined.Title", "제목 블록", P("M5 5.5h14M12 5.5v14")),
    ("Outlined.TextFields", "소제목 블록", P("M3.5 5.5h10M8.5 5.5v13M13.5 11.5h7M17 11.5v7")),
    ("AutoMirrored.Outlined.Notes", "본문 블록 · 메모 노드", P("M3.5 6.5h17M3.5 11h17M3.5 15.5h17M3.5 20h10")),
    ("Outlined.VerticalAlignBottom", "아래에 삽입", P("M4 20.5h16M12 3.5v12.5M7.5 11.5l4.5 4.5 4.5-4.5")),
    ("Outlined.Public", "링크 블록 · 세계", C(12, 12, 8.5) + P("M3.5 12h17M12 3.5c2.4 2.3 3.6 5.1 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.1-3.6-8.5S9.6 5.8 12 3.5z")),
    # ── 표지 · 인물 · 그림
    ("Outlined.Image", "표지 · 앱 아이콘 · 그림", P(R(3.5, 5, 17, 14)) + P("M3.5 16l5-5 4 4 3-3 5 5") + Q(16, 8.8, 2.4)),
    ("Outlined.PhotoLibrary", "사진 고르기", P(R(7.5, 3.5, 13, 13)) + P("M3.5 7.5v13h13M7.5 13.5l3.5-3.5 3 3 2-2 4.5 4.5")),
    ("Outlined.Palette", "아이콘 · 바탕색 · 대표색", P("M12 3.5a8.5 8.5 0 0 0 0 17c1.2 0 1.8-.8 1.8-1.7 0-1.3-1.1-1.6-1.1-2.7 0-.9.8-1.6 1.7-1.6h2.1a4 4 0 0 0 4-4c0-4-3.8-7-8.5-7z") + Q(7.5, 11, 2.2) + Q(10, 7.5, 2.2) + Q(14.5, 7.5, 2.2)),
    ("Outlined.Colorize", "색 뽑기", P("M14.6 4.4l5 5M13.2 5.8l5 5M15.7 8.3l-8.9 8.9H4.3v-2.5l8.9-8.9")),
    ("Outlined.Crop", "다시 자르기", P("M7 3.5V17h13.5M3.5 7H17v13.5")),
    ("Outlined.RotateLeft", "왼쪽으로 돌리기", P("M7.5 7.8A7 7 0 1 1 5.2 14M7.5 7.8V3.8M7.5 7.8h4")),
    ("Outlined.RotateRight", "오른쪽으로 돌리기", P("M16.5 7.8A7 7 0 1 0 18.8 14M16.5 7.8V3.8M16.5 7.8h-4")),
    ("Outlined.AccountCircle", "프로필 변경", C(12, 12, 8.5) + C(12, 9.6, 3) + P("M6.4 18c1.3-2.2 3.3-3.4 5.6-3.4s4.3 1.2 5.6 3.4")),
    ("Outlined.PersonAdd", "새 인물…", C(9.5, 8, 3.4) + P("M3 20.5c.7-3.8 3.4-6 6.5-6s5.8 2.2 6.5 6zM18.5 7.5v6M15.5 10.5h6")),
    ("Outlined.PersonOff", "화자 없음", C(12, 8, 3.6) + P("M4.5 20.5c.6-4 3.6-6.5 7.5-6.5s6.9 2.5 7.5 6.5zM3.5 3.5l17 17")),
    ("Outlined.Visibility", "화면 효과 · 보이기", P("M2.5 12S6 5.8 12 5.8 21.5 12 21.5 12 18 18.2 12 18.2 2.5 12 2.5 12z") + C(12, 12, 3)),
    # 표지 아이콘 여덟(core/ui PortraitView.kt 141–148)
    ("Outlined.Castle", "표지 아이콘 · 성", P("M3.5 20.5v-11h3v2h2.5v-2h6v2h2.5v-2h3v11zM10 20.5v-4h4v4M9.5 9.5V4.5h5v5")),
    ("Outlined.Forest", "표지 아이콘 · 숲", P("M8 3.5l-4.5 8H6L3 17h10l-3-5.5h2.5zM8 17v3.5M15.5 6l4 7h-2l2.5 4h-6M16.5 17v3.5")),
    ("Outlined.Anchor", "표지 아이콘 · 닻", C(12, 5.5, 2) + P("M12 7.5v13M8.5 10.5h7M4.5 13.5c0 4 3.4 7 7.5 7s7.5-3 7.5-7M3 15.5l1.5-2 1.8 1.8M21 15.5l-1.5-2-1.8 1.8")),
    ("Outlined.WbSunny", "표지 아이콘 · 해", C(12, 12, 4) + P("M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8")),
    ("Outlined.NightsStay", "표지 아이콘 · 달", P("M14.5 4a8 8 0 1 0 5.5 12.5A7 7 0 0 1 14.5 4z")),
    ("Outlined.LocalFireDepartment", "표지 아이콘 · 불꽃", P("M12 21c-3.9 0-6.5-2.7-6.5-6.2 0-4 3.3-6 4.2-10.3 2.2 1.4 3.3 3.4 3.4 5.4 1-.6 1.6-1.6 1.8-2.6 2 1.8 3.6 4.4 3.6 7.5 0 3.5-2.6 6.2-6.5 6.2zM12 21c-1.5 0-2.6-1-2.6-2.6 0-1.7 1.4-2.6 2.6-4.4 1.2 1.8 2.6 2.7 2.6 4.4 0 1.6-1.1 2.6-2.6 2.6z")),
    ("Outlined.MusicNote", "표지 아이콘 · 음표", C(9, 17.5, 3) + P("M12 17.5V3.5h6v4h-6")),
    ("Outlined.Key", "표지 아이콘 · 열쇠", C(7.5, 12, 4) + P("M11.5 12h9M17.5 12v3.5M20.5 12v2.5")),
]
ICON_MAP = {k: (n, s) for k, n, s in ICONS}
for _k, _n, _s in ICONS:
    IC.setdefault("vc_p_" + _k.split(".")[-1] + ("_f" if _k.startswith(("Filled", "AutoMirrored.Filled")) else ""), _s)

# 짧은 이름 → Material 이름
_SHORT = {
    "menu": "Outlined.Menu", "back": "AutoMirrored.Outlined.ArrowBack", "add": "Outlined.Add", "close": "Outlined.Close",
    "search": "Outlined.Search", "more": "Outlined.MoreVert", "check": "Outlined.Check", "chev": "AutoMirrored.Outlined.KeyboardArrowRight",
    "star_o": "Outlined.StarOutline", "star_f": "Filled.Star", "hour": "Outlined.HourglassEmpty", "library": "Outlined.AutoStories",
    "notes": "AutoMirrored.Outlined.LibraryBooks", "lock": "Outlined.Lock", "unlock": "Outlined.LockOpen", "gear": "Outlined.Settings",
    "tune": "Outlined.Tune", "image": "Outlined.Image", "edit": "Outlined.Edit", "category": "Outlined.Category", "palette": "Outlined.Palette",
    "archive": "Outlined.Archive", "unarchive": "Outlined.Unarchive", "share": "Outlined.IosShare", "delete_f": "Outlined.DeleteForever",
    "fileopen": "Outlined.FileOpen", "openin": "Outlined.OpenInNew", "cloud": "Outlined.CloudDone", "sync": "Outlined.Sync",
    "error": "Outlined.ErrorOutline", "person": "Outlined.Person", "flag": "Outlined.Flag", "shield": "Outlined.Shield", "place": "Outlined.Place",
    "send_f": "AutoMirrored.Filled.Send", "drag": "Outlined.DragIndicator", "up": "Outlined.ArrowUpward", "down": "Outlined.ArrowDownward",
    "manus": "Outlined.EditNote", "board": "Outlined.AccountTree", "wiki": "AutoMirrored.Outlined.Article", "dash": "Outlined.Dashboard",
    "pin_f": "Filled.PushPin", "eye": "Outlined.Visibility", "inventory": "Outlined.Inventory2", "info": "Outlined.Info", "qr": "Outlined.QrCodeScanner",
    "label": "AutoMirrored.Outlined.Label", "book": "Outlined.AutoStories", "hub": "Outlined.Hub", "restore": "Outlined.Restore",
}


def vi(name, size=19, cls=""):
    """이 변형의 아이콘. size는 화면 px(폭 300 틀에서 24dp = 19px). 선 굵기는 dp 크기로 광학 보정."""
    key = _SHORT.get(name, name)
    body = ICON_MAP[key][1]
    sw = _sw(size / K)
    c = f' class="vc-p-i {cls}"' if cls else ' class="vc-p-i"'
    return (f'<svg{c} aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="square" stroke-linejoin="miter" stroke-miterlimit="4">{body}</svg>')


def vi_dp(key, dp):
    """아이콘 구역 — 1:1(dp = px)."""
    return (f'<svg class="vc-p-i" aria-hidden="true" width="{dp}" height="{dp}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{_sw(dp)}" stroke-linecap="square" stroke-linejoin="miter" stroke-miterlimit="4">{ICON_MAP[key][1]}</svg>')


# ═════════════════════════════ CSS ═════════════════════════════
EASE_D = "cubic-bezier(.05,.7,.1,1)"    # 강조 감속(CvMotion.EmphasizedDecelerate)
EASE_A = "cubic-bezier(.3,0,.8,.15)"    # 강조 가속(CvMotion.EmphasizedAccelerate)
EASE_S = "cubic-bezier(.2,0,0,1)"       # 표준(CvMotion.Standard)

CSS = r"""
/* ═════ 변형 C · 부품(vc-p-) ═════ 키트 변수(--v4-*)를 C 값으로 덮고, C만의 변수(--vc-*)를 더한다 */
.v4-v.vc-p-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#8c8c8c;--v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(255,255,255,.28);
  --v4-pn:#1a1a1a;--v4-solid:#111111;--v4-row:rgba(255,255,255,.04);--v4-in:#161616;--v4-cur:#283152;--v4-curbar:#8FB2F2;
  --v4-gold:#C2AE98;--v4-danger:#F2B8B5;
  --vc-bg:#111111;--vc-ln3:rgba(255,255,255,.42);--vc-wash:rgba(255,255,255,.08);--vc-acc:#C4B8F4;--vc-onacc:#1E1A36;--vc-accc:#251F3D;
  --vc-sub:#BDB6CF;--vc-subc:#24212E;--vc-fo:#eeeeee;--vc-off:#222222}
.v4-v.vc-p-v.lt,.ph.lt .v4-v.vc-p-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.28);
  --v4-pn:#ffffff;--v4-solid:#ffffff;--v4-row:#ffffff;--v4-in:#ffffff;--v4-band:%BAND_L%;--v4-cur:#ECEEF7;--v4-curbar:#3A4A8C;
  --v4-gold:#76685A;--v4-danger:#B3261E;
  --vc-bg:#F9F9F9;--vc-ln3:rgba(0,0,0,.42);--vc-wash:rgba(0,0,0,.06);--vc-acc:#4B3AA6;--vc-onacc:#fcfcfc;--vc-accc:#F1EEFB;
  --vc-sub:#6E6491;--vc-subc:#EFECF6;--vc-fo:#202020;--vc-off:#f0f0f0}
.pf.vc-p-ph .ph.lt{background:#F9F9F9!important}
.vc-p-v button{background:none;padding:0;margin:0;outline:none;-webkit-tap-highlight-color:transparent}
.vc-p-v .vc-p-i{display:block;flex:none}
.vc-p-v .vc-p-i .ko{stroke:var(--vc-bg)}
/* 공통 상태 — 눌림 = 글자색 8%(밝게 6%) 덮개 · 포커스 = 바깥 2dp 먹 고리(남청은 지금 항목 전용이라 쓰지 않음) · 끔 = 0.38 */
.vc-p-v .is-off{opacity:.38;pointer-events:none}

/* ── 판(휴대폰 밖 견본) ── */
.vc-p-fig{margin:0;display:flex;flex-direction:column;gap:10px}
.vc-p-pl{display:flex;border-radius:6px;overflow:hidden;box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent)}
.vc-p-hf{flex:1 1 0;min-width:0;position:relative;padding:28px 16px 18px;box-sizing:border-box}
.vc-p-hf.vc-p-dk{background:#111111}
.vc-p-hf.vc-p-lt{background:#F9F9F9}
.vc-p-hf>.vc-p-md{position:absolute;right:10px;top:8px;font:400 9px/1 var(--fsr);letter-spacing:.08em;color:var(--v4-t3)}
.vc-p-cap{font-size:12.5px;line-height:1.5;max-width:100%}
.vc-p-cap>b{display:block;font-size:13.5px;font-weight:600}
.vc-p-cap>span{display:block;color:var(--ink2);margin-top:2px;max-width:1000px}
table.vc-p-spec{border-collapse:collapse;font-size:11.5px;line-height:1.45;margin-top:8px;width:100%}
table.vc-p-spec th,table.vc-p-spec td{border-top:1px solid var(--ln);padding:4px 8px 4px 0;text-align:left;vertical-align:top}
table.vc-p-spec th{font-weight:600;color:var(--ink2);font-size:11px}
table.vc-p-spec td:first-child{white-space:nowrap;font-weight:500}
table.vc-p-spec td:last-child{color:var(--ink2);font-size:10.5px}
table.vc-p-spec code{font-size:.92em}
.vc-p-na{display:inline-block;font:500 9.5px/1.3 var(--fs);padding:0 5px;border:1px dashed currentColor;color:var(--ink2);white-space:nowrap}
.vc-p-grid{display:grid;grid-template-columns:54px repeat(var(--c,3),minmax(0,1fr));gap:10px;align-items:center}
.vc-p-grid>.vc-p-rh{font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3)}
.vc-p-grid>.vc-p-ch{font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3);text-align:center}
.vc-p-grid>.vc-p-c{display:flex;justify-content:center;align-items:center;min-height:38px}
.vc-p-stack{display:flex;flex-direction:column;gap:8px}
.vc-p-rowx{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.vc-p-sw{display:flex;flex-direction:column;align-items:center;gap:5px}
.vc-p-sw.full{align-items:stretch}
.vc-p-sw>i{font:400 9px/1.2 var(--fsr);font-style:normal;color:var(--v4-t3);white-space:nowrap}
.vc-p-sw.full>i{text-align:left}
.vc-p-sub{font:400 10px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.04em;margin:6px 0 2px}

/* ① 위 막대 — 2단 머리 + 앞 칸 뒤 세로 괘선 */
.vc-p-hf .v4-top{position:relative;top:auto;left:auto;right:auto;margin:0 -12px}
.vc-p-v .v4-top .ld{border-radius:50%;color:var(--v4-t1);transition:background-color .15s}
.vc-p-v .v4-top .vc-p-rt{display:flex;align-items:center;flex:none}
.vc-p-save{display:flex;align-items:center;gap:3px;height:38px;padding:0 6px;font:500 9px/1 var(--fs);color:var(--v4-t2);white-space:nowrap}
.vc-p-save.is-err{color:var(--v4-danger)}
.vc-p-cnth{display:flex;align-items:baseline;gap:8px;padding:2px 4px 0 14px;font-size:11px;color:var(--v4-t2)}
.vc-p-cnth .v4-num{font-size:28px}
.vc-p-cnth .vc-p-tb{margin-left:auto}

/* ② 아이콘 단추 · 글 단추 */
.vc-p-v .vc-p-ib{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--v4-t2);flex:none;cursor:pointer;transition:background-color .15s,box-shadow .15s}
.vc-p-v .vc-p-ib.is-pr,.vc-p-v .vc-p-ib:active,.vc-p-v .v4-top .ld.is-pr{background:var(--vc-wash)}
.vc-p-v .vc-p-ib.is-fo,.vc-p-v .vc-p-ib:focus-visible,.vc-p-v .v4-top .ld.is-fo{box-shadow:0 0 0 2px var(--vc-fo)}
.vc-p-v .vc-p-ib.gd{color:var(--v4-gold)}
.vc-p-v .vc-p-ib.t1{color:var(--v4-t1)}
.vc-p-v .vc-p-tb{height:38px;display:inline-flex;align-items:center;gap:2px;padding:0 4px 0 10px;font:500 11px/1 var(--fs);color:var(--v4-t2);cursor:pointer;transition:background-color .15s}
.vc-p-v .vc-p-tb.is-pr,.vc-p-v .vc-p-tb:active{background:var(--vc-wash)}
.vc-p-v .vc-p-tb.is-fo,.vc-p-v .vc-p-tb:focus-visible{box-shadow:inset 0 0 0 2px var(--vc-fo)}
.vc-p-v .vc-p-tb.acc{color:var(--vc-acc)}
.vc-p-send{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--vc-acc);color:var(--vc-onacc);flex:none}
.vc-p-send.is-pr{box-shadow:inset 0 0 0 99px rgba(0,0,0,.14)}
.vc-p-send.is-fo{box-shadow:0 0 0 2px var(--vc-bg),0 0 0 4px var(--vc-fo)}
.vc-p-send.is-off{background:var(--vc-off);color:var(--v4-t2);opacity:1}
/* 패널 네모 단추(앱 PanelSquare — 서재 · 프로젝트 설정 · 즐겨찾기) = 짙은 반투명 칸 + 1px 테, 모서리 0 */
.vc-p-sq{flex:1;height:32px;display:grid;place-items:center;background:var(--v4-row);border:1px solid var(--v4-ln);color:var(--v4-t1);box-sizing:border-box;cursor:pointer;margin:3px 0}
.vc-p-sq.gd{color:var(--v4-gold)}
.vc-p-sq.is-pr{background:var(--vc-wash)}
.vc-p-sq.is-fo{box-shadow:0 0 0 2px var(--vc-fo)}

/* ③ 알약 — v4 키트 육각 알약 위에 상태만 */
.vc-p-v .v4-pill{cursor:pointer}
.vc-p-v .v4-pill>span{transition:box-shadow .15s}
.vc-p-v .v4-pill.is-pr>span,.vc-p-v .v4-pill:active>span{box-shadow:inset 0 0 0 99px color-mix(in srgb,currentColor 12%,transparent)}
.vc-p-v .v4-pill.is-fo,.vc-p-v .v4-pill:focus-visible{--b:var(--vc-fo)!important;padding:2px}
.vc-p-v .v4-pill.is-fo>span,.vc-p-v .v4-pill:focus-visible>span{height:34px}
.vc-p-v .v4-pill.is-off>span::before,.vc-p-v .v4-pill.is-off>span::after{display:none}
/* 떠 있는 단추 */
.vc-p-v .v4-pill.vc-p-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.55))}
.vc-p-v.lt .v4-pill.vc-p-fab,.ph.lt .vc-p-v .v4-pill.vc-p-fab{filter:drop-shadow(0 3px 6px rgba(0,0,0,.16))}
.vc-p-v .v4-pill.vc-p-fab:not(.pr){--f:var(--v4-pn)}
.vc-p-v .v4-pill.vc-p-fab>span{height:42px;padding:0 24px}
.vc-p-v .v4-pill.vc-p-fab.sq>span{width:44px;padding:0}
.vc-p-v .v4-pill.vc-p-fab.sq>span::before,.vc-p-v .v4-pill.vc-p-fab.sq>span::after{display:none}
.vc-p-v .v4-pill.vc-p-fab.is-fo>span{height:40px}
.vc-p-v .v4-pill.vc-p-fab.sq.is-fo>span{width:42px}

/* ④ 아이콘 탭 줄(분류 칩 자리) — 원 48dp + 아래 짧은 글. 지금 = 1px 고리(앱 칩 고름 색 subtle) + 글 진하게 */
.vc-p-tabs{display:flex;gap:2px;overflow:hidden}
.vc-p-v .vc-p-tab{width:46px;flex:none;display:flex;flex-direction:column;align-items:center;gap:2px;cursor:pointer;color:var(--v4-t2)}
.vc-p-v .vc-p-tab .o{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;box-sizing:border-box;border:1px solid transparent;transition:border-color .15s,background-color .15s,color .15s}
.vc-p-v .vc-p-tab .o b{font:400 10px/1 var(--fsr);color:inherit}
.vc-p-v .vc-p-tab em{font:400 9.5px/1.25 var(--fs);font-style:normal;white-space:nowrap;color:var(--v4-t2)}
.vc-p-v .vc-p-tab em s{text-decoration:none;color:var(--v4-t3);font-variant-numeric:tabular-nums}
.vc-p-v .vc-p-tab.on{color:var(--v4-t1)}
.vc-p-v .vc-p-tab.on .o{border-color:var(--vc-sub)}
.vc-p-v .vc-p-tab.on em{color:var(--v4-t1);font-weight:700}
.vc-p-v .vc-p-tab.is-pr .o,.vc-p-v .vc-p-tab:active .o{background:var(--vc-wash)}
.vc-p-v .vc-p-tab.is-fo .o,.vc-p-v .vc-p-tab:focus-visible .o{box-shadow:0 0 0 2px var(--vc-fo)}
/* 글만 있는 칩(관계 이름 제안 · 보정) — 같은 규칙, 네모 테 없이 글 + 고리 */
.vc-p-v .vc-p-tt{height:38px;display:inline-flex;align-items:center;cursor:pointer}
.vc-p-v .vc-p-tt>span{display:inline-flex;align-items:center;gap:4px;height:26px;padding:0 11px;border-radius:13px;border:1px solid transparent;font:500 11px/1 var(--fs);color:var(--v4-t2);transition:border-color .15s}
.vc-p-v .vc-p-tt.on>span{border-color:var(--vc-sub);color:var(--v4-t1);font-weight:700}
.vc-p-v .vc-p-tt.is-pr>span{background:var(--vc-wash)}
.vc-p-v .vc-p-tt.is-fo>span{box-shadow:0 0 0 2px var(--vc-fo)}

/* ⑤ 고르기 막대(앱 CvSegmented) — 행 면 홈 + 1px 테, 고른 칸 = 판 면 + 테 + 글 600. 색 없음(앱 그대로) */
.vc-p-seg{display:flex;gap:2px;padding:2px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box}
.vc-p-v .vc-p-seg button{flex:1;height:33px;font:500 11px/1 var(--fs);color:var(--v4-t2);cursor:pointer;border:1px solid transparent;box-sizing:border-box;transition:background-color .15s,border-color .15s,color .15s}
.vc-p-v .vc-p-seg button.on{background:var(--v4-pn);border-color:var(--v4-ln2);color:var(--v4-t1);font-weight:700}
.vc-p-v.lt .vc-p-seg,.ph.lt .vc-p-v .vc-p-seg{background:#f0f0f0}
.vc-p-v .vc-p-seg button.is-pr,.vc-p-v .vc-p-seg button:active{background:var(--vc-wash)}
.vc-p-v .vc-p-seg button.is-fo,.vc-p-v .vc-p-seg button:focus-visible{box-shadow:inset 0 0 0 2px var(--vc-fo)}
.vc-p-seg.is-off{opacity:.38}

/* ⑥ 목록 줄 — 짙은 반투명 행 + 1px 테 · 46px 이상 */
.vc-p-v .v4-row{min-height:46px;cursor:pointer;transition:background-color .15s,box-shadow .15s;position:relative}
.vc-p-v .v4-row+.v4-row{margin-top:3px}
.vc-p-v .v4-row .ico{color:var(--v4-t2)}
.vc-p-v .v4-row .tx{font-size:11.5px}
.vc-p-v .v4-row .tx i{font-size:9.5px;line-height:1.35}
.vc-p-v .v4-row.is-pr,.vc-p-v .v4-row:active{background:color-mix(in srgb,var(--v4-t1) 8%,var(--vc-bg))}
.vc-p-v .v4-row.is-fo{box-shadow:0 0 0 2px var(--vc-fo)}
.vc-p-v .v4-row .tx b{display:block;font:400 12.5px/1.3 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-p-v .v4-row .end{color:var(--v4-t2);font-size:9.5px}
.vc-p-v .v4-row.dg,.vc-p-v .v4-row.dg .ico{color:var(--v4-danger)}
/* 지금 항목 = 앞 ▶ 6dp + 왼쪽 3dp 남청 띠 + 남청 면. ▶ 칸은 모든 줄에 비워 두어 글이 움직이지 않는다 */
.vc-p-v .vc-p-tri{width:6px;height:8px;flex:none;margin:0 -4px 0 -2px;background:var(--v4-curbar);clip-path:polygon(0 0,100% 50%,0 100%);visibility:hidden}
.vc-p-v .v4-row.vc-p-cur{background:var(--v4-cur);border-color:transparent;box-shadow:inset 2.4px 0 0 var(--v4-curbar)}
.vc-p-v .v4-row.vc-p-cur .vc-p-tri{visibility:visible}
.vc-p-v .v4-row.vc-p-cur .ico{color:var(--v4-t1)}
/* 움직이는 지금 띠(vc.indicator 300ms 강조 감속) — 줄은 투명, 띠 한 장이 미끄러져 옮겨 감 */
.vc-p-ind{position:relative}
.vc-p-ind .v4-row{background:transparent;border-color:transparent}
.vc-p-ind .v4-row+.v4-row{margin-top:0}
.vc-p-ind .v4-row{padding-left:22px}
#vc-components .vc-p-brk{flex-basis:100%;height:0}
#vc-components .vc-p-pair{display:flex;gap:30px 26px;align-items:flex-start}
.vc-p-ind>.vc-p-bar{position:absolute;left:0;right:0;top:0;height:46px;background:var(--v4-cur);box-shadow:inset 2.4px 0 0 var(--v4-curbar);
  transition:transform .3s %EASE_D%,height .3s %EASE_D%;pointer-events:none}
.vc-p-ind>.vc-p-bar::after{content:"";position:absolute;left:8px;top:50%;width:6px;height:8px;margin-top:-4px;background:var(--v4-curbar);clip-path:polygon(0 0,100% 50%,0 100%)}
.vc-p-ind .v4-row.on .ico{color:var(--v4-t1)}
/* 표지 · 분류 상자 · 카드 */
.vc-p-cv{flex:none;border:1px solid var(--v4-ln2);line-height:0;box-sizing:border-box;overflow:hidden}
.vc-p-cv svg{display:block}
.vc-p-badge{width:25px;height:25px;border:1px solid var(--v4-ln2);display:grid;place-items:center;color:var(--v4-t2);flex:none;box-sizing:border-box}
.vc-p-card{border:1px solid var(--v4-ln);background:var(--v4-row);padding:9px 10px 10px;display:flex;flex-direction:column;gap:3px;cursor:pointer}
.vc-p-card .k{display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--v4-t3)}
.vc-p-card b{font:400 13.5px/1.35 var(--fsr);color:var(--v4-t1);display:flex;align-items:center;gap:4px}
.vc-p-card b .vc-p-i{color:var(--v4-gold)}
.vc-p-card p{margin:0;font-size:11px;line-height:1.55;color:var(--v4-t2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vc-p-v .v4-row.lift{border-color:var(--v4-t1);background:var(--v4-pn);filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))}
.vc-p-v.lt .v4-row.lift{filter:drop-shadow(0 5px 8px rgba(0,0,0,.14))}
.vc-p-grip{width:28px;align-self:stretch;display:grid;place-items:center;color:var(--v4-t3);margin-left:-6px;flex:none;cursor:grab}
/* 라디오 줄(앱 RadioRow — 고름 = 앱 보라 2dp 테 + accentContainer 면, 앱 그대로) */
.vc-p-v .vc-p-rr{display:flex;gap:6px;align-items:flex-start;padding:7px 8px;border:1px solid var(--v4-ln);background:var(--v4-row);cursor:pointer;transition:background-color .15s,box-shadow .15s}
.vc-p-v .vc-p-rr+.vc-p-rr{margin-top:5px}
.vc-p-v .vc-p-rr.on{border-color:transparent;box-shadow:0 0 0 1.6px var(--vc-acc);background:var(--vc-accc)}
.vc-p-v .vc-p-rr .vc-p-rad{margin:2px 4px 0}
.vc-p-v .vc-p-rr .tx{flex:1;font-size:11px;color:var(--v4-t1);line-height:1.4}
.vc-p-v .vc-p-rr .tx b{display:block;font-weight:700}
.vc-p-v .vc-p-rr .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2)}
.vc-p-v .vc-p-rr .tx i+i{color:var(--v4-t3)}
/* 행이 차례로 놓임(vc.rows 200ms 강조 감속 · 30ms 간격, 6줄까지) */
.vc-p-go [data-vc-st]>:not(.vc-p-bar){animation:vc-p-place .2s %EASE_D% both}
.vc-p-go [data-vc-st]>*:nth-child(2){animation-delay:30ms}.vc-p-go [data-vc-st]>*:nth-child(3){animation-delay:60ms}
.vc-p-go [data-vc-st]>*:nth-child(4){animation-delay:90ms}.vc-p-go [data-vc-st]>*:nth-child(5){animation-delay:120ms}
.vc-p-go [data-vc-st]>*:nth-child(n+6){animation-delay:150ms}
@keyframes vc-p-place{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}

/* ⑦ 입력칸 · 찾기 칸 — 모서리 0, 라벨은 테 위 */
.vc-p-v .v4-in{border-color:var(--vc-ln3);transition:border-color .15s,box-shadow .15s;background:transparent}
.vc-p-hf .v4-in .lb{background:var(--vc-bg)}
.vc-p-v .v4-in .lb{background:var(--v4-pn)}
.vc-p-hf .v4-in .lb{background:var(--vc-bg)}
.vc-p-v .v4-in.on{border-color:var(--vc-acc);box-shadow:inset 0 0 0 1px var(--vc-acc)}
.vc-p-v .v4-in.on .lb{color:var(--vc-acc)}
.vc-p-v .v4-in.on .cur{background:var(--vc-acc)}
.vc-p-v .v4-in.ink{border-color:var(--v4-t1);box-shadow:inset 0 0 0 1px var(--v4-t1)}
.vc-p-v .v4-in.ink .lb{color:var(--v4-t1)}
.vc-p-v .v4-in.ink .cur{background:var(--v4-t1)}
.vc-p-v .v4-in:focus-within{border-color:var(--vc-acc);box-shadow:inset 0 0 0 1px var(--vc-acc)}
.vc-p-v .v4-in:focus-within .lb{color:var(--vc-acc)}
.vc-p-v .v4-in.is-err{border-color:var(--v4-danger);box-shadow:inset 0 0 0 1px var(--v4-danger)}
.vc-p-v .v4-in.is-err .lb{color:var(--v4-danger)}
.vc-p-v .v4-in .mono{font-family:ui-monospace,Menlo,monospace;letter-spacing:.04em}
.vc-p-v .v4-in input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--v4-t1);caret-color:var(--vc-acc);padding:0;height:40px}
.vc-p-v .v4-in input::placeholder{color:var(--v4-t3)}
.vc-p-help{font-size:9.5px;line-height:1.45;color:var(--v4-t2);margin:3px 2px 0}
.vc-p-help.err{color:var(--v4-danger)}
.vc-p-v .vc-p-sf{display:flex;align-items:center;gap:8px;height:44px;padding:0 2px 0 12px;background:var(--v4-row);border:1px solid var(--v4-ln);box-sizing:border-box;font-size:11.5px;color:var(--v4-t1);cursor:text;transition:border-color .15s}
.vc-p-v .vc-p-sf .vc-p-i{color:var(--v4-t2)}
.vc-p-v .vc-p-sf .ph0{flex:1;color:var(--v4-t3)}
.vc-p-v .vc-p-sf .vl{flex:1}
.vc-p-v .vc-p-sf .cur{display:inline-block;width:1px;height:14px;background:var(--vc-acc);vertical-align:-3px}
.vc-p-v .vc-p-sf.on,.vc-p-v .vc-p-sf:focus-within{border-color:var(--v4-t2)}
.vc-p-v .vc-p-sf input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--v4-t1);caret-color:var(--v4-t1);padding:0}
.vc-p-v .vc-p-sf input::placeholder{color:var(--v4-t3)}
.vc-p-v .vc-p-sf .vc-p-ib{color:var(--v4-t1)}

/* ⑧ 스위치(앱 기본 = 먹) · 체크(앱 보라) · 라디오(앱 보라 / RadioRow 안은 먹) */
.vc-p-v .vc-p-swc{position:relative;width:41px;height:25px;flex:none;cursor:pointer;box-sizing:border-box;border:1.5px solid var(--vc-ln3);background:transparent;transition:background-color .15s,border-color .15s}
.vc-p-v .vc-p-swc::after{content:"";position:absolute;top:50%;left:4px;width:11px;height:11px;margin-top:-5.5px;background:var(--v4-t2);transition:left .15s %EASE_S%,width .15s,height .15s,margin .15s,background-color .15s}
.vc-p-v .vc-p-swc.on{background:var(--v4-t1);border-color:var(--v4-t1)}
.vc-p-v .vc-p-swc.on::after{left:20px;width:15px;height:15px;margin-top:-7.5px;background:var(--vc-bg)}
.vc-p-v .vc-p-swc.is-pr::after{width:16px;height:16px;margin-top:-8px}
.vc-p-v .vc-p-swc.on.is-pr::after{left:19px}
.vc-p-v .vc-p-swc.is-fo{box-shadow:0 0 0 2px var(--vc-bg),0 0 0 4px var(--vc-fo)}
.vc-p-v .vc-p-chk{width:14px;height:14px;border:1.5px solid var(--v4-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;transition:background-color .15s,border-color .15s}
.vc-p-v .vc-p-chk svg{width:11px;height:11px;stroke:var(--vc-onacc);stroke-width:1.8;fill:none;stroke-dasharray:16;stroke-dashoffset:16;transition:stroke-dashoffset .15s %EASE_S%}
.vc-p-v .on>.vc-p-chk,.vc-p-v .vc-p-chk.on{background:var(--vc-acc);border-color:var(--vc-acc)}
.vc-p-v .on>.vc-p-chk svg,.vc-p-v .vc-p-chk.on svg{stroke-dashoffset:0}
.vc-p-v .vc-p-rad{width:16px;height:16px;border-radius:50%;border:1.5px solid var(--v4-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;transition:border-color .15s}
.vc-p-v .vc-p-rad::after{content:"";width:7px;height:7px;border-radius:50%;background:var(--vc-acc);transform:scale(0);transition:transform .15s %EASE_S%}
.vc-p-v .on>.vc-p-rad,.vc-p-v .vc-p-rad.on{border-color:var(--vc-acc)}
.vc-p-v .on>.vc-p-rad::after,.vc-p-v .vc-p-rad.on::after{transform:scale(1)}
.vc-p-v .vc-p-rad.ink{--vc-acc:var(--v4-t1)}
.vc-p-ctl{width:38px;height:38px;display:grid;place-items:center;border-radius:50%;flex:none;cursor:pointer;transition:background-color .15s}
.vc-p-v .vc-p-ctl.is-pr{background:var(--vc-wash)}
.vc-p-v .vc-p-ctl.is-fo{box-shadow:inset 0 0 0 2px var(--vc-fo)}
.vc-p-v .vc-p-set{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 2px;cursor:pointer}
.vc-p-v .vc-p-set .tx{flex:1;min-width:0;font-size:12px;color:var(--v4-t1);line-height:1.35}
.vc-p-v .vc-p-set .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);margin-top:1px}
.vc-p-v .vc-p-set+.vc-p-set{border-top:1px solid var(--v4-ln)}

/* ⑨ 빈 화면 · 진행 · 큰 숫자 · ◆ */
.vc-p-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:6px 20px}
.vc-p-empty b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vc-p-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vc-p-spin{width:30px;height:30px;flex:none;color:var(--v4-t1)}
.vc-p-spin svg{width:100%;height:100%;animation:vc-p-rot 1.2s linear infinite}
.vc-p-spin.st svg{animation:none}
@keyframes vc-p-rot{to{transform:rotate(360deg)}}
.vc-p-v .v4-num{font:200 34px/1 var(--fd);color:var(--v4-gold);font-variant-numeric:lining-nums}
.vc-p-ct{display:inline-grid;overflow:hidden;vertical-align:bottom;line-height:1}
.vc-p-ct>i{grid-area:1/1;font-style:normal}
.vc-p-ct>i.in-up{animation:vc-p-inup .2s %EASE_D% both}.vc-p-ct>i.out-up{animation:vc-p-outup .2s %EASE_D% both}
.vc-p-ct>i.in-dn{animation:vc-p-indn .2s %EASE_D% both}.vc-p-ct>i.out-dn{animation:vc-p-outdn .2s %EASE_D% both}
@keyframes vc-p-inup{from{transform:translateY(70%);opacity:0}}@keyframes vc-p-outup{to{transform:translateY(-70%);opacity:0}}
@keyframes vc-p-indn{from{transform:translateY(-70%);opacity:0}}@keyframes vc-p-outdn{to{transform:translateY(70%);opacity:0}}
.vc-p-v .v4-dia li{font-size:11px;color:var(--v4-t2)}
.vc-p-v .v4-dia li b{font-weight:400;color:var(--v4-t1)}
.vc-p-v .v4-dia li::before{background:var(--v4-t2);top:.6em}
.vc-p-sum{display:flex;align-items:flex-end;gap:14px;padding:8px 2px 6px;border-bottom:1px solid var(--v4-ln)}
.vc-p-sum .k{font-size:9.5px;color:var(--v4-t3);display:block;margin-bottom:5px}
.vc-p-sum .v4-num{font-size:30px}
.vc-p-sum .v4-num small{font-size:11px;color:var(--v4-t2);margin-left:4px;font-family:var(--fs);font-weight:400}

/* ⑩ 기타 — 묶음 이름 · 괘선 · 화자 · 분류 상자 */
.vc-p-sl{font:500 10.5px/1.3 var(--fs);color:var(--v4-t2);letter-spacing:.02em;padding:10px 0 4px}
.vc-p-hl{height:1px;background:var(--v4-ln)}
.vc-p-av{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font:400 12px/1 var(--fsr);color:var(--v4-t1);background:var(--vc-off);box-shadow:0 0 0 1px var(--v4-ln2);flex:none}
.vc-p-av.on{box-shadow:0 0 0 2.4px var(--vc-bg),0 0 0 4px var(--vc-acc)}
.vc-p-meta{font-size:9.5px;color:var(--v4-t3)}

/* ⑪ 괘선 알림(스낵바) — 위 · 아래 괘선이 가운데에서 양쪽으로 그어짐(vc.rule 300ms 표준) */
.vc-p-v .v4-toast{background:var(--v4-pn);padding:4px 4px 4px 14px;min-height:44px;box-sizing:border-box}
.vc-p-v .v4-toast.static{left:auto;right:auto}
.vc-p-v .v4-toast b{font-size:11px;font-weight:400}
.vc-p-v .v4-toast .rl{transform-origin:50% 50%}
.vc-p-tgo .v4-toast .rl{animation:vc-p-rule .3s %EASE_S% both}
.vc-p-tgo .v4-toast .rl::after{animation:vc-p-fade .15s .2s both}
.vc-p-tgo .v4-toast b,.vc-p-tgo .v4-toast .vc-p-tb{animation:vc-p-fade .15s .15s both}
.vc-p-tgo .v4-toast{animation:vc-p-bg .2s both}
@keyframes vc-p-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes vc-p-fade{from{opacity:0}to{opacity:1}}
@keyframes vc-p-bg{from{background-color:transparent}}
.vc-p-live .v4-toast.off{opacity:0;transition:opacity .15s}

/* ── 휴대폰 안: 메뉴 · 시트 · 확인 창 ── */
.vc-p-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:2px 12px 0;overflow:hidden}
.vc-p-note{display:flex;gap:8px;align-items:flex-start;padding:8px 10px;border:1px solid var(--v4-ln);background:var(--v4-row);font-size:10px;line-height:1.5;color:var(--v4-t2);margin-bottom:6px}
.vc-p-note .vc-p-i{color:var(--vc-acc);margin-top:1px}
.vc-p-pr{display:flex;align-items:center;gap:11px;min-height:62px;padding:6px 0;border-bottom:1px solid var(--v4-ln)}
.vc-p-pr .tx{flex:1;min-width:0}
.vc-p-pr .tx b{display:block;font:400 13px/1.3 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-p-pr .tx i{display:block;font-style:normal;font-size:9.5px;line-height:1.4;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vc-p-pr .tx i+i{color:var(--v4-t3)}
.vc-p-mn{width:178px;padding:4px 0;box-shadow:0 12px 28px rgba(0,0,0,.55);transform-origin:top right}
.ph.lt .vc-p-mn,.vc-p-v.lt .vc-p-mn{box-shadow:0 10px 24px rgba(0,0,0,.14)}
.vc-p-v .vc-p-mn .v4-row{min-height:38px;background:none;border-color:transparent;font-size:11.5px;padding:0 10px;margin:0}
.vc-p-v .vc-p-mn .v4-row .ico{width:19px}
.vc-p-v .vc-p-mn .v4-row.is-pr{background:var(--vc-wash)}
.vc-p-mn hr{border:0;height:1px;background:var(--v4-ln);margin:3px 0}
.vc-p-live .vc-p-mn{display:none}
.vc-p-live .vc-p-mn.on{display:block}
.vc-p-live .vc-p-mn.on.anim{animation:vc-p-mnin .15s %EASE_S%}
@keyframes vc-p-mnin{from{clip-path:inset(0 0 100% 0);opacity:.4}to{clip-path:inset(0 0 0 0);opacity:1}}
.vc-p-v .v4-pn.v4-sheet{padding:8px 18px 18px}
.vc-p-shh{display:flex;flex-direction:column;gap:2px;margin:2px 0 16px}
.vc-p-shh small{font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.vc-p-shh b{font:400 16px/1.3 var(--fsr);color:var(--v4-t1)}
.vc-p-dlg{top:50%;transform:translateY(-50%)}
.vc-p-dlg .v4-band{font-size:15px;line-height:1.55}
.vc-p-pchip{display:flex;align-items:center;gap:9px;margin-top:12px}
.vc-p-pchip b{font:400 12.5px var(--fsr)}
/* 시트 오름 450 강조 감속 / 내림 300 강조 가속 · 확인 창 300 / 150 */
.vc-p-shgo .v4-sheet{animation:vc-p-rise .45s %EASE_D% both}
.vc-p-shgo .v4-dim{animation:vc-p-fade .3s both}
.vc-p-shout .v4-sheet{animation:vc-p-sink .3s %EASE_A% both}
.vc-p-shout .v4-dim{animation:vc-p-fade .3s reverse both}
@keyframes vc-p-rise{from{transform:translateY(100%)}to{transform:none}}
@keyframes vc-p-sink{from{transform:none}to{transform:translateY(100%)}}
.vc-p-dgo .vc-p-dlg{animation:vc-p-dlgin .3s %EASE_D% both}
.vc-p-dgo .v4-dim{animation:vc-p-fade .3s both}
.vc-p-dout .vc-p-dlg{animation:vc-p-dlgout .15s %EASE_A% both}
.vc-p-dout .v4-dim{animation:vc-p-fade .15s reverse both}
@keyframes vc-p-dlgin{from{opacity:0;transform:translateY(-50%) scale(.94)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vc-p-dlgout{from{opacity:1}to{opacity:0;transform:translateY(-50%) scale(.98)}}

/* 동작 줄이기 — 즉시 또는 투명도 150 */
.vc-p-rm .vc-p-go [data-vc-st]>:not(.vc-p-bar),.vc-p-rm .vc-p-tgo .v4-toast .rl,.vc-p-rm .vc-p-tgo .v4-toast .rl::after,.vc-p-rm .vc-p-tgo .v4-toast,
.vc-p-rm .vc-p-live .vc-p-mn.on.anim,.vc-p-rm .vc-p-ct>i{animation:none!important}
.vc-p-rm .vc-p-shgo .v4-sheet,.vc-p-rm .vc-p-dgo .vc-p-dlg{animation:vc-p-fade .15s both!important}
.vc-p-rm .vc-p-shout .v4-sheet,.vc-p-rm .vc-p-dout .vc-p-dlg{animation:vc-p-fade .15s reverse both!important}
.vc-p-rm .vc-p-ind>.vc-p-bar{transition:none}
.vc-p-rm .vc-p-v *,.vc-p-rm .vc-p-v *::before,.vc-p-rm .vc-p-v *::after{transition-duration:1ms!important}
.vc-p-rm .vc-p-spin svg{animation:none}
@media (prefers-reduced-motion:reduce){
  .vc-p-go [data-vc-st]>:not(.vc-p-bar),.vc-p-tgo .v4-toast .rl,.vc-p-tgo .v4-toast .rl::after,.vc-p-tgo .v4-toast,.vc-p-live .vc-p-mn.on.anim,.vc-p-ct>i{animation:none!important}
  .vc-p-shgo .v4-sheet,.vc-p-dgo .vc-p-dlg{animation:vc-p-fade .15s both!important}
  .vc-p-shout .v4-sheet,.vc-p-dout .vc-p-dlg{animation:vc-p-fade .15s reverse both!important}
  .vc-p-ind>.vc-p-bar{transition:none}
  .vc-p-v *,.vc-p-v *::before,.vc-p-v *::after{transition-duration:1ms!important}
  .vc-p-spin svg{animation:none}
}
body.rm .vc-p-go [data-vc-st]>:not(.vc-p-bar),body.rm .vc-p-tgo .v4-toast .rl,body.rm .vc-p-tgo .v4-toast,body.rm .vc-p-live .vc-p-mn.on.anim,body.rm .vc-p-ct>i,body.rm .vc-p-spin svg{animation:none!important}
body.rm .vc-p-ind>.vc-p-bar{transition:none}

/* 미리보기 조작 줄(페이지 쪽) */
.vc-p-ctlbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:12.5px;margin:4px 0 0}
.vc-p-ctlbar button{font:inherit;font-size:12px;border:1px solid var(--ln);background:transparent;color:var(--ink);border-radius:14px;padding:3px 12px;cursor:pointer}
.vc-p-ctlbar label{display:flex;gap:6px;align-items:center;color:var(--ink2)}

/* ═════ 아이콘 구역 ═════ */
.vc-p-icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:1px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.12)}
.vc-p-icg.lt{background:rgba(0,0,0,.12);border-color:rgba(0,0,0,.12)}
.vc-p-icc{display:flex;flex-direction:column;align-items:center;gap:5px;padding:14px 6px 9px;text-align:center;background:#111111;color:var(--v4-t1)}
.vc-p-icg.lt .vc-p-icc{background:#F9F9F9}
.vc-p-icc b{font:500 10.5px/1.3 var(--fs);color:var(--v4-t1)}
.vc-p-icc code{font:400 8.5px/1.2 ui-monospace,Menlo,monospace;color:var(--v4-t3);background:none;padding:0;word-break:break-all}
.vc-p-icc .gd{color:var(--v4-gold)}.vc-p-icc .ac{color:var(--vc-acc)}
.vc-p-szr{display:grid;grid-template-columns:86px repeat(8,1fr);gap:10px 6px;align-items:center;justify-items:center;padding:14px 16px;background:#111111}
.vc-p-szr.lt{background:#F9F9F9}
.vc-p-szr>.vc-p-rh{justify-self:start;font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3)}
.vc-p-szr .vc-p-i{color:var(--v4-t1)}
.vc-p-kl{display:flex;gap:24px;align-items:flex-start;flex-wrap:wrap;padding:16px;background:#111111}
.vc-p-kl>div{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:10px;color:var(--v4-t3)}

/* ═════ 토큰 구역 ═════ */
table.vc-p-tk{border-collapse:collapse;width:100%;font-size:12px;line-height:1.45}
table.vc-p-tk th,table.vc-p-tk td{border-top:1px solid var(--ln);padding:6px 10px 6px 0;text-align:left;vertical-align:middle}
table.vc-p-tk th{font-size:11px;color:var(--ink2);font-weight:600}
table.vc-p-tk td.smp{background:#111111;color:#eeeeee;padding:8px 12px;min-width:240px}
table.vc-p-tk td.smp.lt{background:#F9F9F9;color:#202020}
table.vc-p-tk code{font-size:.9em}
.vc-p-spx{display:block;height:10px;background:#3A4A8C}
.vc-p-rd{display:block;width:46px;height:28px;border:1px solid #8c8c8c;box-sizing:border-box}
.vc-p-sw2{display:inline-block;width:16px;height:16px;vertical-align:-3px;margin-right:6px;box-shadow:inset 0 0 0 1px rgba(127,127,127,.4)}
""".replace("%BAND_L%", BAND_L).replace("%EASE_D%", EASE_D).replace("%EASE_A%", EASE_A).replace("%EASE_S%", EASE_S)


# ═════════════════════════════ 조각 함수 ═════════════════════════════
def pb(label, kind="", icon=None, st="", cls="", attrs=""):
    """알약 단추. kind: pr(주) · ""(보조) · dg(위험). st: is-pr · is-fo · is-off."""
    i = vi(icon, 15) if icon else ""
    c = " ".join(x for x in ("v4-pill", kind, st, cls) if x)
    return f'<button class="{c}" {attrs}><span>{i}{label}</span></button>'


def ib(icon, st="", label="", cls="", attrs=""):
    c = " ".join(x for x in ("vc-p-ib", st, cls) if x)
    return f'<button class="{c}" aria-label="{label}" {attrs}>{vi(icon, 19)}</button>'


def tb(label, st="", cls="", chev=False, attrs=""):
    c = " ".join(x for x in ("vc-p-tb", st, cls) if x)
    return f'<button class="{c}" {attrs}>{label}{vi("chev", 14) if chev else ""}</button>'


def save(state):
    ic_, lb, c = {"ok": ("cloud", "저장됨", ""), "ing": ("sync", "저장 중", ""), "err": ("error", "저장 실패", " is-err")}[state]
    return f'<span class="vc-p-save{c}">{vi(ic_, 13)}{lb}</span>'


def tbar(title, small="", lead="menu", right="", lead_st=""):
    """위 막대 — 2단 머리(키트 v4-top 그대로) + 이 변형 아이콘."""
    ld = f'<span class="ld {lead_st}" role="button" tabindex="0">{vi(lead, 19)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    return f'<div class="v4-top">{ld}<span class="tt">{sm}<b>{title}</b></span><span class="vc-p-rt">{right}</span></div>'


def sw(inner, label, full=False):
    return f'<div class="vc-p-sw{" full" if full else ""}">{inner}<i>{label}</i></div>'


def spec(rows):
    h = "<tr><th>항목</th><th>값 (dp · sp · ms)</th><th>300 틀 (px)</th><th>색 · 토큰 (어둡게 / 밝게)</th><th>앱 파일:줄</th></tr>"
    return '<table class="vc-p-spec">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


def plate(title, body, rows=None, desc="", w=1060, live=True, cls=""):
    """같은 body 함수를 어둡게 · 밝게 두 번 찍는다."""
    lv = " vc-p-live" if live else ""
    sp = spec(rows) if rows else ""
    return (f'<figure class="vc-p-fig{lv} {cls}" style="width:{w}px;max-width:100%"><div class="vc-p-pl">'
            f'<div class="vc-p-hf vc-p-dk v4-v vc-p-v"><span class="vc-p-md">어둡게 · 먹 #111111</span>{body(True)}</div>'
            f'<div class="vc-p-hf vc-p-lt v4-v lt vc-p-v"><span class="vc-p-md">밝게 · #F9F9F9</span>{body(False)}</div></div>'
            f'<figcaption class="vc-p-cap"><b>{title}</b>{f"<span>{desc}</span>" if desc else ""}{sp}</figcaption></figure>')


def grid(cols, rows):
    h = '<span></span>' + "".join(f'<span class="vc-p-ch">{x}</span>' for x in cols)
    b = "".join(f'<span class="vc-p-rh">{r}</span>' + "".join(f'<span class="vc-p-c">{x}</span>' for x in xs) for r, xs in rows)
    return f'<div class="vc-p-grid" style="--c:{len(cols)}">{h}{b}</div>'


def cover(k, w=30, h=40):
    return f'<span class="vc-p-cv" style="width:{w + 2}px;height:{h + 2}px">{art(k, w, h)}</span>'


def tri():
    return '<i class="vc-p-tri"></i>'


def NA(t="앱에 없음"):
    return f'<span class="vc-p-na">{t}</span>'


# ═════════════════════════════ 컴포넌트 판 ═════════════════════════════
def p_topbar():
    def b(dark):
        return ('<div class="vc-p-stack" style="gap:2px">'
                + '<div class="vc-p-sub">즐겨찾기 · ≡ + 2단 머리, 앱 부제(개수)는 막대 아래 큰 숫자 줄로</div>'
                + tbar("즐겨찾기", "Civilight")
                + f'<div class="vc-p-cnth">즐겨찾기한 프로젝트 <span class="v4-num">2</span></div>'
                + '<div class="vc-p-sub" style="margin-top:12px">원고 · 저장 상태 셋(오른쪽 끝) — 위 줄 = 프로젝트 이름</div>'
                + tbar("원고", "은빛 궁전의 밤", "menu", save("ok"))
                + tbar("원고", "은빛 궁전의 밤", "menu", save("ing"), lead_st="is-pr")
                + tbar("원고", "은빛 궁전의 밤", "menu", save("err"))
                + '<div class="vc-p-sub" style="margin-top:12px">하위 화면 · ← (앞 칸 포커스)</div>'
                + tbar("화면 효과", "설정", "back", "", lead_st="is-fo")
                + '</div>')
    rows = [
        ("높이", "64dp", px(64), "바탕 = 화면 바탕(앱 surfaceMap topBar)", "Components.kt:133"),
        ("앞 칸 ≡ · ←", "48dp 칸 · 그림 24dp", f"{px(48)} · {px(24)}", "<code>--v4-t1</code> #eeeeee / #202020", "Components.kt:147–155"),
        ("앞 칸 뒤 세로 괘선", "1dp × 28dp", "1 · 22", "<code>--v4-ln</code> rgba(255,255,255,.12) / rgba(0,0,0,.12)", "키트 v4-top"),
        ("2단 머리 위 줄", "11.5sp 명조 400 · 자간 .06em", "9", "<code>--v4-t3</code> #8c8c8c / #6b6b6b — 상위 화면 · 프로젝트 이름만", "앱 subtitle 자리(140)"),
        ("2단 머리 아래 줄", "19sp 명조 400 · 한 줄 말줄임", "15", "<code>--v4-t1</code>", "titleLarge 139 (앱 20sp Bold)"),
        ("개수 줄", "14sp 고딕 + 큰 숫자 36sp 가는 세리프", "11 · 28", "숫자 <code>--v4-gold</code> #C2AE98 / #76685A", "LibraryLists.kt:145 부제"),
        ("저장 상태", "그림 16dp + 4dp + 11.5sp 고딕 500", "13 · 9", "<code>--v4-t2</code> · 실패 <code>--v4-danger</code> #F2B8B5 / #B3261E", "Components.kt:311–323"),
        ("눌림 · 포커스", "원 48dp 덮개 8% / 6% · 바깥 2dp 먹 고리", "38 · 2", "덮개 <code>--vc-wash</code> · 고리 <code>--vc-fo</code> = 1단 글색", "표에 없어 정한 값"),
    ]
    return plate("① 위 막대 · 저장 상태 — 앱 CvTopBar · SaveStatus", b, rows,
                 "앱 그대로: 앞 칸 · 제목 · 오른쪽 동작 · 저장 상태의 자리와 순서. 바뀐 것: 2단 머리(설정 · 단서판 · 일정 · 캐릭터 · 의뢰 5곳), 앞 칸 뒤 세로 괘선. "
                 "앱의 부제(「즐겨찾기한 프로젝트 2」)는 막대 아래 한 줄로 내려 개수를 큰 가는 숫자로 쓴다 <b>(흐름 변경)</b> — 2단 머리 위 줄과 겹치지 않게. "
                 "「저장 중」 동기화 그림은 앱처럼 돌리지 않는다.", w=900)


def p_buttons():
    def b(dark):
        kinds = [("만들기", "pr"), ("취소", ""), ("영구 삭제", "dg")]
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림"), ("is-fo", "포커스"), ("is-off", "끔")):
            rows.append((nm, [pb(l, k, st=st) for l, k in kinds]))
        rows.append(("그림 포함", [pb("이어 쓰기", "pr", icon="manus"), pb("파일 열기", icon="fileopen"), pb("삭제", "dg", icon="delete_f")]))
        rows.append(("불러오는 중", [NA(), NA(), NA()]))
        return grid(["주 · 아이보리(밝게 먹)", "보조 · 먹 + 가는 테", "위험 · 먹 + 붉은 글"], rows)
    rows = [
        ("높이 · 누르는 칸", "48dp", px(48), "—", "Library.kt:523–524 heightIn 48"),
        ("양 끝 꼭짓점", "가로 14dp × 높이 절반 깎음(<code>GenericShape</code> 육각)", "11", "모서리 둥글림 없음", "키트 v4-pill"),
        ("테", "1dp · 포커스 2dp", "1 · 2", "주 = 면 색 · 보조/위험 <code>--v4-ln2</code> rgba(255,255,255,.28) / rgba(0,0,0,.28) · 포커스 <code>--vc-fo</code>", "—"),
        ("글", "15sp 명조 400 · 좌우 30dp", "12 · 24", "주 #202020 on #F4F1EA (14.4:1) · 밝게 #F4F1EA on #202020", "앱 labelLarge"),
        ("안쪽 마름모 점", "5dp, 끝에서 14dp", "4 · 11", "주 rgba(32,32,32,.42) / 보조 rgba(238,238,238,.45)", "게임 알약"),
        ("눌림", "글자색 12% 덮개", "—", "150ms 표준 (0.2,0,0,1)", "CvMotion.Short"),
        ("끔", "불투명 0.38 · 마름모 점 숨김", "—", "M3 disabled", "Library.kt:540 enabled"),
        ("불러오는 중", NA(), "—", "만들기 · 내보내기는 끝난 뒤 알림으로 알림(앱 그대로)", "Library.kt:184"),
    ]
    return plate("② 알약 단추 — 주 · 보조 · 위험 (앱 Button · OutlinedButton · 확인 창 TextButton)", b, rows,
                 "주 = 아이보리(뽑기 · 관찰 「Record Evidence」), 보조 = 먹 + 가는 테(확인 창 「Cancel」), 위험 = 보조 모양 + 붉은 글(게임도 위험을 면 색으로 칠하지 않음). "
                 "확인 창의 TextButton 「취소」 · 「영구 삭제」도 알약으로 — 자리 · 순서는 앱 그대로 오른쪽 아래.", w=1060)


def p_iconbtn():
    def b(dark):
        s = '<span class="vc-p-meta">—</span>'
        g = grid(["더 보기 ⋮", "즐겨찾기", "닫기(바늘 ✕)", "보내기(앱 보라 원)"], [
            ("기본", [ib("more", label="메뉴"), ib("star_o", label="즐겨찾기에 추가"), ib("close", label="닫기", cls="t1"),
                     f'<span class="vc-p-send">{vi("send_f", 17)}</span>']),
            ("눌림", [ib("more", "is-pr"), ib("star_o", "is-pr"), ib("close", "is-pr", cls="t1"), f'<span class="vc-p-send is-pr">{vi("send_f", 17)}</span>']),
            ("켬", [s, ib("star_f", cls="gd", label="즐겨찾기 해제", attrs="data-vc-star"), s, s]),
            ("포커스", [ib("more", "is-fo"), ib("star_o", "is-fo"), ib("close", "is-fo", cls="t1"), f'<span class="vc-p-send is-fo">{vi("send_f", 17)}</span>']),
            ("끔", [ib("more", "is-off"), ib("star_o", "is-off"), ib("close", "is-off", cls="t1"), f'<span class="vc-p-send is-off">{vi("send_f", 17)}</span>']),
        ])
        tbs = ('<div class="vc-p-sub" style="margin-top:14px">글 단추 — 「보관 1 ›」 · 「되돌리기」(알림 동작 = 앱 보라)</div><div class="vc-p-rowx">'
               + sw(tb("보관 1", chev=True), "기본") + sw(tb("보관 1", "is-pr", chev=True), "눌림") + sw(tb("보관 1", "is-fo", chev=True), "포커스")
               + sw(tb("되돌리기", cls="acc"), "알림 동작") + '</div>')
        sq = ('<div class="vc-p-sub" style="margin-top:10px">패널 네모 단추 셋 — 서재 · 프로젝트 설정 · 즐겨찾기(켬 = 앱 금)</div>'
              f'<div class="vc-p-rowx" style="gap:6px;flex-wrap:nowrap"><span class="vc-p-sq">{vi("library", 16)}</span>'
              f'<span class="vc-p-sq is-pr">{vi("gear", 16)}</span><span class="vc-p-sq gd is-fo">{vi("star_f", 16)}</span></div>')
        return g + tbs + sq
    rows = [
        ("누르는 칸", "48dp 원", px(48), "—", "M3 IconButton"),
        ("그림", "24dp · 선 1.35", px(24), "<code>--v4-t2</code> #b4b4b4 / #646464 · ✕만 <code>--v4-t1</code>", "—"),
        ("즐겨찾기 됨", "찬 별", "—", "앱 금 <code>mark</code> #C2AE98 / #76685A(앱 그대로)", "LibraryLists.kt:166–167"),
        ("보내기", "48dp 찬 원 · 끔 = surfaceContainer + 2단 글", px(48), "앱 보라 <code>accent</code> #C4B8F4 / #4B3AA6 · 그림 <code>onAccent</code> · 끔 #222222 / #f0f0f0", "Composer.kt:215–224"),
        ("글 단추", "48dp 높이 · 14sp 고딕 500 · 끝 › 18dp", "38 · 11 · 14", "<code>--v4-t2</code> · 알림 동작 = 앱 보라", "home Common.kt:63 actionColor"),
        ("패널 네모 단추", "40dp 높이(위아래 4dp 더해 48) · 1dp 테 · 모서리 12 → 0", "32 · 1", "면 <code>--v4-row</code> · 테 <code>--v4-ln</code> · 별 켬 = 금", "ProjectPanel.kt:288–303"),
    ]
    return plate("③ 아이콘 단추 · 글 단추 · 패널 네모 단추 — 앱 IconButton · FilledIconButton · TextButton · PanelSquare", b, rows,
                 "게임 아이콘 줄처럼 테 없는 가는 선 그림. 눌림은 둥근 덮개 한 겹, 포커스는 먹 고리(남청은 「지금 항목」 전용으로 아낀다). 보라는 앱이 보라를 쓴 보내기 · 알림 동작에만.", w=880)


def p_fab():
    def b(dark):
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림"), ("is-fo", "포커스")):
            rows.append((nm, [
                f'<button class="v4-pill vc-p-fab sq {st}" aria-label="새 문서"><span>{vi("add", 19)}</span></button>',
                f'<button class="v4-pill vc-p-fab {st}"><span>{vi("add", 17)}새 문서</span></button>',
                f'<button class="v4-pill pr vc-p-fab {st}"><span>{vi("add", 17)}새 프로젝트</span></button>']))
        return grid(["CvFab · 그림만", "CvFab · 글 포함", "InkFab · 서재 주 동작"], rows)
    rows = [
        ("크기", "56dp(그림만 56 × 56 육각 · 글 포함 높이 56)", px(56), "—", "M3 FAB 56"),
        ("꼭짓점", "가로 14dp × 높이 절반 깎음", "11", "앱 모서리 16 · 18dp → 육각", "Components.kt:166 · LibraryShelf.kt:422"),
        ("면", "CvFab = 판(보조) · InkFab = 아이보리(주)", "—", "<code>--v4-pn</code> #1a1a1a / #ffffff + 테 <code>--v4-ln2</code> · 주 #F4F1EA / #202020", "Components.kt:164 · LibraryShelf.kt:423"),
        ("그림자", "아래 3dp · 흐림 6dp", "y3 · 6", "rgba(0,0,0,.55) / rgba(0,0,0,.16) — 떠 있는 것만", "Components.kt:167"),
        ("자리", "오른쪽 아래 16dp", "13", "앱 그대로 — 화면마다 하나", "—"),
    ]
    return plate("④ 떠 있는 단추 — 앱 CvFab(흰 면 + 테) · InkFab(먹 채움)", b, rows,
                 "앱이 「먹 채움은 화면의 주 동작에 양보한다」(Components.kt:163)로 나눈 두 단계를 그대로: 「새 문서」 · 「노드 추가」 = 보조, 서재의 「새 프로젝트」만 주.", w=1000)


def p_tabs():
    def b(dark):
        def tab(lbl, n, icon=None, on=False, st="", live=True):
            o = vi(icon, 16) if icon else f"<b>{lbl}</b>"
            c = " ".join(x for x in ("vc-p-tab", "on" if on else "", st) if x)
            a = " data-vc-tab" if live else ""
            return f'<button class="{c}"{a} aria-pressed="{str(on).lower()}"><span class="o">{o}</span><em>{lbl} <s>{n}</s></em></button>'
        live = ('<div class="vc-p-sub">위키 분류(눌러 보기) — 줄은 가로로 넘어감(앱 LazyRow)</div><div class="vc-p-tabs" data-vc-tabs>'
                + tab("전체", 12, on=True) + tab("인물", 4, "person") + tab("국가", 2, "flag") + tab("세력", 1, "shield")
                + tab("장소", 3, "place") + tab("용어", 2, "book") + '</div>')
        sts = ('<div class="vc-p-sub" style="margin-top:8px">상태</div><div class="vc-p-rowx" style="gap:8px">'
               + sw(tab("인물", 4, "person", live=False), "기본") + sw(tab("인물", 4, "person", on=True, live=False), "지금(고름)")
               + sw(tab("인물", 4, "person", st="is-pr", live=False), "눌림") + sw(tab("인물", 4, "person", st="is-fo", live=False), "포커스")
               + sw(NA(), "끔") + '</div>')
        txt = ('<div class="vc-p-sub" style="margin-top:8px">글만 있는 칩 — 관계 이름 제안(눌러 보기) · 자르기 「보정」</div><div class="vc-p-rowx" style="gap:0" data-vc-tabs>'
               + "".join(f'<button class="vc-p-tt{" on" if i == 0 else ""}" data-vc-tab><span>{t}</span></button>' for i, t in enumerate(("스승", "제자", "동료", "적", "가족", "소속")))
               + f'</div><div class="vc-p-rowx" style="gap:0"><button class="vc-p-tt on"><span>{vi("tune", 14)}보정</span></button>'
               f'<button class="vc-p-tt is-pr"><span>{vi("tune", 14)}보정</span></button><button class="vc-p-tt is-fo"><span>{vi("tune", 14)}보정</span></button></div>')
        return '<div class="vc-p-stack" style="gap:4px">' + live + sts + txt + '</div>'
    rows = [
        ("탭 한 칸", "폭 58dp · 원 48dp · 아래 글 12sp", "46 · 38 · 9.5", "—", "WikiListScreen.kt:124–137"),
        ("그림", "20dp · 선 1.5", "16", "기본 <code>--v4-t2</code> · 지금 <code>--v4-t1</code>", "CvIcons.category"),
        ("지금 고리", "1dp 원 테", "1", "앱 칩 고름 색 <code>subtle</code> #BDB6CF / #6E6491(앱 그대로)", "AccentColors.kt:55–61"),
        ("글", "12sp 고딕 · 지금 700 · 개수는 3단 글", "9.5", "<code>--v4-t2</code> → <code>--v4-t1</code> · 개수 <code>--v4-t3</code>", "「전체 12」 · 「인물 4」"),
        ("「전체」", "그림이 없어 원 안에 「전체」 글(10sp 명조)", "10", "앱에 전체 아이콘 없음 — 새 그림 넣지 않음", "WikiListScreen.kt:126–129"),
        ("글만 칩", "높이 26dp 알약 + 누르는 칸 48dp", "26 · 38", "지금 = 같은 subtle 1dp 고리", "wiki Dialogs.kt:246–252 · CropScreen.kt:362"),
        ("움직임", "고리 · 글 굵기 150ms 표준", "—", "동작 줄이기면 즉시", "CvMotion.Short"),
        ("끔", NA(), "—", "분류 칩은 끄지 않음", "—"),
    ]
    return plate("⑤ 아이콘 탭 줄(분류 칩 자리) — 앱 FilterChip", b, rows,
                 "게임 설정 · 의뢰 · 캐릭터 초상 줄의 「아이콘 탭 줄, 지금 = 고리」(3곳). 앱의 「아이콘 + 글 칩」을 원 아이콘 + 아래 짧은 글로 — 글 · 개수 · 순서는 앱 그대로. "
                 "고리 색은 앱이 칩 고름에 쓰는 subtle(라일락 회색)을 그대로 — 금 · 보라 · 남청을 쓰지 않는다. 한 화면에 보이는 칸은 앱 칩(5–6개)과 비슷하다.", w=1060)


def p_seg():
    def b(dark):
        return ('<div class="vc-p-stack" style="gap:6px">'
                '<div class="vc-p-sub">설정 「밝기」(눌러 보기)</div>'
                '<div class="vc-p-seg" data-vc-seg role="tablist"><button>시스템</button><button class="on">라이트</button><button>다크</button></div>'
                '<div class="vc-p-sub">원고 입력 방식 — 눌림 · 포커스</div>'
                '<div class="vc-p-seg"><button class="on">대사</button><button class="is-pr">지침</button><button class="is-fo">장면</button></div>'
                '<div class="vc-p-sub">끔 — 서리유리 세기(서리유리를 고를 때만 켜짐)</div>'
                '<div class="vc-p-seg is-off"><button>강하게</button><button class="on">적당히</button><button>약하게</button></div></div>')
    rows = [
        ("칸 · 홈", "칸 42dp + 홈 3dp + 테 1dp = 50dp(누르는 칸 48 충족)", f"{px(42)} · 바깥 39", "홈 <code>--v4-row</code>(밝게 #f0f0f0) + <code>--v4-ln</code>", "Segmented.kt:45 · 56"),
        ("고른 칸", "판 면 + 1dp 테 + 글 700 · 모서리 0(앱 온전한 알약)", "1", "<code>--v4-pn</code> + <code>--v4-ln2</code> — 색 없음(앱 「보라 없음」 그대로)", "Segmented.kt:32–33 · 63–68"),
        ("글", "14sp 고딕 500 / 고름 700", "11", "<code>--v4-t2</code> → <code>--v4-t1</code>", "Segmented.kt:78"),
        ("끔", "전체 0.38(고른 칸 보임)", "—", "—", "Segmented.kt:52"),
        ("움직임", "고른 칸 면 · 테 150ms 표준", "—", "—", "—"),
    ]
    return plate("⑥ 고르기 막대 — 앱 CvSegmented(탭 자리)", b, rows,
                 "앱에 TabRow는 없다(설정 밝기 · 대사/지침/장면 · 서리유리 세기). 앱이 일부러 보라를 빼고 먹 · 종이 · 회색으로만 그린 부품이라 C도 색을 더하지 않는다 — 고른 칸은 판 한 장.", w=820)


def p_rows():
    def b(dark):
        def li(icon, t, sub="", st="", end=None):
            e = end if end is not None else vi("chev", 15)
            sb = f"<i>{sub}</i>" if sub else ""
            return f'<div class="v4-row {st}"><span class="ico">{vi(icon, 17)}</span><span class="tx">{t}{sb}</span>{e}</div>'
        a = ('<div class="vc-p-sub">설정 줄 — 그림 · 제목 · 보조 글 · ›</div><div data-vc-st>'
             + li("image", "표지", "사진 · 아이콘 · 모래시계 색") + li("image", "표지", "눌림", st="is-pr")
             + li("category", "분류", "포커스", st="is-fo") + li("category", "분류", "끔 — 읽기 전용 프로젝트", st="is-off") + '</div>')
        def pi(icon, t, end="", on=False):
            e = f'<span class="end">{end}</span>' if end else ""
            return f'<div class="v4-row{" on" if on else ""}" data-vc-ir><span class="ico">{vi(icon, 17)}</span><span class="tx">{t}</span>{e}</div>'
        ind = ('<div class="vc-p-sub">패널 줄 — 지금 = ▶ + 남청 띠(눌러 보기: 띠가 옮겨 감)</div>'
               '<div class="vc-p-ind" data-vc-ind data-vc-st><i class="vc-p-bar" style="transform:translateY(46px)"></i>'
               + pi("hour", "사무소") + pi("library", "서재", "진행 중 3", True) + pi("star_o", "즐겨찾기", "2") + pi("notes", "조사 수첩") + '</div>')
        cur = ('<div class="vc-p-sub">지금 항목(정지 그림)</div>'
               f'<div class="v4-row vc-p-cur">{tri()}<span class="ico">{vi("dash", 17)}</span><span class="tx">개요</span></div>')
        dg = ('<div class="vc-p-sub">위험 줄(메뉴 안)</div>'
              f'<div class="v4-row dg" style="background:none;border-color:transparent"><span class="ico">{vi("delete_f", 17)}</span><span class="tx">삭제</span></div>')
        proj = ('<div class="vc-p-sub">프로젝트 줄 — 표지 · 명조 제목 · 소개 · 고친 때 · 끝 별(앱 금)</div>'
                f'<div class="v4-row" style="padding:6px 4px 6px 8px">{cover("palace")}<span class="tx"><b>은빛 궁전의 밤</b><i>왕궁 연회 다음 날의 추리극</i><i>오늘 9:41</i></span>{ib("star_f", cls="gd", label="즐겨찾기 해제")}</div>')
        arr = ('<div class="vc-p-sub">홈 정리 줄 — 손잡이 · ⋮ / 끄는 중</div>'
               f'<div class="v4-row"><span class="vc-p-grip">{vi("drag", 17)}</span>{cover("letters", 26, 34)}<span class="tx"><b>동쪽 회랑의 편지</b><i>12월 14일</i></span>{ib("more")}</div>'
               f'<div class="v4-row lift" style="margin-top:7px"><span class="vc-p-grip">{vi("drag", 17)}</span>{cover("archive", 26, 34)}<span class="tx"><b>왕립 감찰원 기록</b><i>어제 23:12</i></span>{ib("more")}</div>')
        rr = ('<div class="vc-p-sub">라디오 줄 — 고름 = 앱 보라 테 + 보라 옅은 면(앱 그대로)</div>'
              '<div class="vc-p-rr on"><span class="vc-p-rad ink"></span><span class="tx"><b>어둡게만</b><i>흐림 없이 뒤 화면을 어둡게 해요</i><i>처음 값 · 가장 가벼워요</i></span></div>'
              '<div class="vc-p-rr"><span class="vc-p-rad ink"></span><span class="tx"><b>배경 블러</b><i>뒤 화면만 흐리게, 앞 면은 종이 그대로</i></span></div>')
        card = ('<div class="vc-p-sub">위키 문서 카드 — 분류 상자 · 분류 · 제목(고정 = 앱 금 핀) · 두 줄</div>'
                f'<div class="vc-p-card"><span class="k"><span class="vc-p-badge">{vi("person", 14)}</span>인물</span>'
                f'<b>에드먼드 그레이{vi("pin_f", 12)}</b><p>왕궁 식기장의 열쇠를 맡은 집사장. 연회 다음 날 아침 가장 먼저 식당에 들어갔다.</p></div>')
        return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:4px 14px">'
                f'<div class="vc-p-stack" style="gap:4px">{a}{ind}{cur}{dg}</div>'
                f'<div class="vc-p-stack" style="gap:4px">{proj}{arr}{rr}{card}</div></div>')
    rows = [
        ("높이", "58dp 이상(앱 ListRow 56 → 300 틀 46px 하한)", "46", "—", "Components.kt:216"),
        ("행 면 · 테", "1dp · 모서리 0", "1", "rgba(255,255,255,.04) + rgba(255,255,255,.12) / #FFFFFF + rgba(0,0,0,.12)", "C 표 그대로"),
        ("안 간격", "좌 13dp · 우 10dp · 그림과 글 13dp", "10 · 8 · 10", "—", "Components.kt:217–219"),
        ("제목 · 보조", "설정 줄 15sp 고딕 / 프로젝트 줄 16sp 명조 · 보조 12sp", "11.5 · 12.5 · 9.5", "<code>--v4-t1</code> · <code>--v4-t3</code>", "LibraryLists.kt:113–122"),
        ("지금 항목", "▶ 6 × 8dp + 왼쪽 3dp 띠 + 면(오른쪽까지 같은 면)", "6 · 2.4", "면 #283152 / #ECEEF7 · 띠 · ▶ #8FB2F2 / #3A4A8C", "PanelItem 293–306(앱 보라 막대 자리)"),
        ("▶ 자리", "모든 줄에 8dp 비워 둠 — 지금 항목이 바뀌어도 글이 움직이지 않음", "6", "—", "표에 없어 정한 값"),
        ("지금 띠 옮김", "vc.indicator 300ms 강조 감속", "—", "cubic-bezier(.05,.7,.1,1)", "CvMotion.Medium · EmphasizedDecelerate"),
        ("행 놓임", "vc.rows 200ms 강조 감속 · 30ms 간격 · 6줄까지 · 아래 8dp에서", "6", "화면을 열 때 · 목록이 바뀔 때만", "새 효과"),
        ("라디오 줄 고름", "2dp 테 + 면", "1.6", "앱 보라 <code>accent</code> + <code>accentContainer</code> #251F3D / #F1EEFB(앱 그대로)", "EffectsContent.kt:228–246"),
        ("끄는 중", "테 1dp 1단 글 + 그림자 6dp", "1", "<code>--v4-t1</code>", "HomeArrange.kt:314–349"),
        ("분류 상자", "32dp · 1dp 테 · 모서리 8 → 0", "25", "<code>--v4-ln2</code>", "wiki Dialogs.kt:68–77"),
        ("눌림 · 포커스 · 끔", "1단 글 8% 덮개 · 바깥 2dp 먹 고리 · 0.38", "—", "150ms", "—"),
    ]
    return plate("⑦ 목록 줄 — 앱 ListRow · PanelItem · ProjectRow · 홈 정리 줄 · RadioRow · 위키 카드(CvCard)", b, rows,
                 "모두 「짙은 반투명 행 + 1px 회색 테」(설정 행 · 대화 선택지 · 의뢰 상세 판). 지금 항목은 게임 의뢰 목록처럼 ▶ + 남청 세로 띠 — 앱의 보라 막대 자리를 C 표에 따라 남청으로. "
                 "고름(라디오 줄)은 앱 보라 그대로라 「지금」(남청)과 「고름」(보라)이 갈린다. 줄 안에 장식을 넣지 않는다.", w=1180, cls="vc-p-play")


def p_fields():
    def b(dark):
        f_empty = '<div class="v4-in"><span class="ph0">관계 이름</span></div>'
        f_focus = '<div class="v4-in on"><span class="lb">관계 이름</span><span class="cur"></span><span class="ph0">예: 스승</span></div>'
        f_ink = '<div class="v4-in ink"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
        f_fill = '<div class="v4-in"><span class="lb">제목</span>은빛 궁전의 밤</div>'
        f_err = ('<div class="v4-in is-err"><span class="lb">헥스</span><span class="mono">#C2AE9G</span></div>'
                 '<p class="vc-p-help err">0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</p>')
        f_off = '<div class="v4-in is-off"><span class="lb">한 줄 소개</span>왕궁 연회 다음 날의 추리극</div>'
        f_live = '<div class="v4-in"><span class="lb">관계 이름</span><input placeholder="예: 스승" aria-label="관계 이름"></div>'
        left = ('<div class="vc-p-stack" style="gap:12px">'
                + sw(f_empty, "비어 있음 — 이름이 칸 안에", True)
                + sw(f_focus, "포커스 — 앱 보라(위키 · 원고 · 추리 보드 · 새 문서)", True)
                + sw(f_ink, "포커스 — 앱 먹(새 프로젝트 · 이름 수정, M3 기본)", True)
                + sw(f_fill, "채움", True) + sw(f_err, "오류 — 붉은 테 · 이름 + 아래 안내(앱 헥스)", True)
                + sw(f_off, "끔 · 읽기 전용", True) + sw(f_live, "눌러 보기", True) + '</div>')
        s_empty = f'<label class="vc-p-sf">{vi("search", 17)}<span class="ph0">이름 · 본문 검색</span></label>'
        s_focus = f'<label class="vc-p-sf on">{vi("search", 17)}<span class="ph0"><span class="cur" style="background:var(--v4-t1)"></span> 이름 · 본문 검색</span></label>'
        s_fill = f'<label class="vc-p-sf">{vi("search", 17)}<span class="vl">등불</span>{ib("close", label="검색어 삭제")}</label>'
        s_live = (f'<label class="vc-p-sf">{vi("search", 17)}<input placeholder="이름 · 본문 검색" aria-label="찾기" data-vc-q>'
                  f'<button class="vc-p-ib" aria-label="검색어 삭제" data-vc-clr style="visibility:hidden">{vi("close", 19)}</button></label>')
        s_panel = f'<label class="vc-p-sf">{vi("search", 17)}<span class="ph0">이 프로젝트 검색</span></label>'
        right = ('<div class="vc-p-stack" style="gap:12px">' + sw(s_empty, "찾기 칸 · 비어 있음", True) + sw(s_focus, "포커스 — 테가 2단 글색으로", True)
                 + sw(s_fill, "채움 — 끝 바늘 ✕(검색어 삭제)", True) + sw(s_live, "눌러 보기", True)
                 + sw(s_panel, "프로젝트 패널 찾기 막대(누르면 개요 찾기로)", True)
                 + sw(f'<div class="vc-p-empty" style="padding:4px 0"><b>「등불」에 맞는 문서가 없어요</b><p>다른 단어로 검색해 보세요. 제목 · 한 줄 설명 · 본문을 함께 검색해요.</p></div>', "결과 없음(빈 화면)", True)
                 + '</div>')
        return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">{left}{right}</div>'
    rows = [
        ("입력칸 높이", "56dp(한 줄)", f"{px(56)} → 그림 42 + 이름 자리", "—", "M3 OutlinedTextField"),
        ("테", "기본 1dp · 포커스 · 오류 2dp", "1 · 2", "기본 <code>--vc-ln3</code> rgba(255,255,255,.42) / rgba(0,0,0,.42)(3:1 넘김)", "—"),
        ("포커스 색", "테 · 이름 · 커서", "—", "앱 보라 #C4B8F4 / #4B3AA6(accentTextFieldColors) · 새 프로젝트 · 이름 수정은 앱 먹 <code>primary</code>", "NewDocSheet.kt:112–121 · Library.kt:509–521"),
        ("이름(라벨)", "칸 안 15sp → 테 위 12sp, 150ms", "11.5 → 9", "<code>--v4-t2</code> · 포커스 = 테 색 · 오류 붉음", "—"),
        ("오류", "테 · 이름 붉음 + 아래 안내 12sp", "9.5", "<code>--v4-danger</code> #F2B8B5 / #B3261E", "ColorPicker.kt:493–523"),
        ("모서리", "0(앱 4dp · 헥스 12dp)", "0", "—", "ColorPicker.kt:503"),
        ("찾기 칸", "56dp · 행 면 + 1dp 테 · 모서리 0(앱 알약 999dp) · 그림 22dp · ✕ 48dp", f"44 · 17 · 38", "면 <code>--v4-row</code> · 테 <code>--v4-ln</code> · 포커스 테 <code>--v4-t2</code>", "Components.kt:268–293"),
        ("패널 찾기 막대", "52dp · 1dp 테(앱 14dp 모서리 → 0)", "41", "같은 찾기 칸 모양", "ProjectPanel.kt:147–160"),
        ("글자 수 · 도움말", NA(), "—", "앱에 없는 칸은 그리지 않음(시점 안내는 칸 밖 글)", "—"),
    ]
    return plate("⑧ 입력칸 · 찾기 칸 — 앱 OutlinedTextField · SearchField", b, rows,
                 "입력칸은 앱처럼 이름이 테 위로 오르는 칸, 모서리만 0. 포커스 색은 앱이 정한 두 가지(보라 · 먹)를 그대로 둔다. "
                 "찾기 칸은 알약 대신 목록 행과 같은 「짙은 반투명 칸 + 1px 테」(의뢰 상세 판)로 — 목록 위에 놓여 한 묶음으로 읽힌다.", w=1000)


def p_controls():
    def b(dark):
        chk_svg = '<svg viewBox="0 0 12 12"><path d="M2 6.3l2.6 2.6L10 3.4"/></svg>'
        sw_rows = ('<div class="vc-p-sub">스위치 줄 — 앱 설정 「화면 효과」(눌러 보기)</div>'
                   '<div class="vc-p-set" data-vc-tg><span class="tx">큰 연출<i>봉인 · 모래시계 · 금 리본 · 액체 은</i></span><span class="vc-p-swc on"></span></div>'
                   '<div class="vc-p-set" data-vc-tg><span class="tx">자동 해상도 조절<i>끊기거나 뜨거워지면 해상도를 낮춤</i></span><span class="vc-p-swc"></span></div>')
        sw_st = ('<div class="vc-p-rowx" style="gap:14px;margin-top:6px">'
                 + sw('<span class="vc-p-swc"></span>', "꺼짐") + sw('<span class="vc-p-swc on"></span>', "켜짐")
                 + sw('<span class="vc-p-swc on is-pr"></span>', "누르는 중") + sw('<span class="vc-p-swc on is-fo"></span>', "포커스")
                 + sw('<span class="vc-p-swc on is-off"></span>', "끔(읽기 전용)") + '</div>')
        chk = ('<div class="vc-p-sub" style="margin-top:14px">체크 — 사건 날짜 「~경」 · 문서 고르기(눌러 보기)</div><div class="vc-p-rowx" style="gap:6px">'
               f'<span class="vc-p-set" data-vc-tg style="gap:2px"><span class="vc-p-ctl"><span class="vc-p-chk">{chk_svg}</span></span><span class="tx">~경</span></span>'
               + sw(f'<span class="vc-p-ctl"><span class="vc-p-chk">{chk_svg}</span></span>', "꺼짐")
               + sw(f'<span class="vc-p-ctl"><span class="vc-p-chk on">{chk_svg}</span></span>', "켜짐")
               + sw(f'<span class="vc-p-ctl is-pr"><span class="vc-p-chk on">{chk_svg}</span></span>', "눌림")
               + sw(f'<span class="vc-p-ctl is-fo"><span class="vc-p-chk on">{chk_svg}</span></span>', "포커스")
               + sw(f'<span class="vc-p-ctl is-off"><span class="vc-p-chk on">{chk_svg}</span></span>', "끔") + '</div>')
        rad = ('<div class="vc-p-sub" style="margin-top:10px">라디오 — 분류 고르기(눌러 보기)</div><div data-vc-rg>'
               f'<div class="vc-p-set on" data-vc-r><span class="vc-p-rad"></span>{vi("person", 17)}<span class="tx">인물</span></div>'
               f'<div class="vc-p-set" data-vc-r><span class="vc-p-rad"></span>{vi("flag", 17)}<span class="tx">국가</span></div></div>'
               '<div class="vc-p-rowx" style="gap:6px;margin-top:4px">'
               + sw('<span class="vc-p-ctl"><span class="vc-p-rad"></span></span>', "안 고름") + sw('<span class="vc-p-ctl"><span class="vc-p-rad on"></span></span>', "고름")
               + sw('<span class="vc-p-ctl is-pr"><span class="vc-p-rad on"></span></span>', "눌림") + sw('<span class="vc-p-ctl is-fo"><span class="vc-p-rad on"></span></span>', "포커스")
               + sw('<span class="vc-p-ctl"><span class="vc-p-rad ink on"></span></span>', "RadioRow 안(먹)") + '</div>')
        return sw_rows + sw_st + chk + rad
    rows = [
        ("스위치 홈", "52 × 32dp · 1.5dp 테 · 모서리 0(앱 알약)", "41 × 25", "꺼짐 테 <code>--vc-ln3</code> · 켜짐 면 = 앱 <code>primary</code> 먹 #eeeeee / #202020(앱 그대로)", "EffectsContent.kt:295 · ProjectSettings.kt:286"),
        ("스위치 손잡이", "꺼짐 14dp 정사각 2단 글 · 켜짐 19dp 바탕색 · 누르는 중 20dp", "11 · 15 · 16", "앱 M3 손잡이 커짐 그대로", "—"),
        ("체크", "18dp 정사각 · 테 2dp · 모서리 0", "14 · 1.5", "켜짐 면 = 앱 보라 <code>accent</code> · 표 <code>onAccent</code>", "Events.kt:139–142 · mindmap Dialogs.kt:314"),
        ("라디오", "20dp 원 · 테 2dp · 가운데 10dp 점", "16 · 7", "고름 = 앱 보라(분류 · 문서 고르기) · RadioRow 안은 M3 기본 먹", "wiki Dialogs.kt:178 · 230 · EffectsContent.kt:240"),
        ("누르는 칸", "48dp — 줄 전체를 눌러도 바뀜(앱 toggleable · selectable)", px(48), "눌림 덮개 · 포커스 먹 2dp", "EffectsContent.kt:281–297"),
        ("움직임", "손잡이 · 표 · 점 150ms 표준", "—", "동작 줄이기면 즉시", "CvMotion.Short"),
    ]
    return plate("⑨ 스위치 · 체크 · 라디오 — 앱 Switch(3곳) · Checkbox(2) · RadioButton(6)", b, rows,
                 "색은 앱 그대로: 스위치는 M3 기본(먹), 체크 · 분류 라디오는 앱 보라. 모양만 C의 네모 문법으로 — 스위치 홈 · 손잡이를 정사각으로. 라디오는 원 그대로(누구나 아는 꼴).", w=1060)


def p_misc():
    def b(dark):
        spin = ('<svg viewBox="0 0 30 30" fill="none"><circle cx="15" cy="15" r="12" stroke="currentColor" stroke-opacity=".16" stroke-width="1.2"/>'
                '<path d="M15 3A12 12 0 0 1 27 15" stroke="currentColor" stroke-width="1.4" stroke-linecap="square"/></svg>')
        emp = ('<div class="vc-p-sub">빈 화면 — 제목 + 안내 글(앱 EmptyState, 그림 없음)</div>'
               '<div class="vc-p-empty"><b>즐겨찾기한 프로젝트가 없어요</b><p>서재에서 표지 아래 ⋮ › 「즐겨찾기에 추가」를 누르면 여기에 모여요. 서재 책장에서도 맨 앞에 놓여요.</p></div>')
        prog = ('<div class="vc-p-sub" style="margin-top:14px">불러오는 중 — 추리 보드 · 그림 자르기(앱 원형 진행 두 곳)</div><div class="vc-p-rowx" style="gap:22px">'
                + sw(f'<span class="vc-p-spin">{spin}</span>', "도는 중(1.2초 한 바퀴)") + sw(f'<span class="vc-p-spin st">{spin}</span>', "동작 줄이기 — 멈춘 호")
                + sw(f'<span class="vc-p-meta">(빈 칸)</span>', "개요 · 목록 — 앱은 다 읽기 전까지 비워 둠") + '</div>')
        cnt = ('<div class="vc-p-sub" style="margin-top:14px">큰 숫자 — 개수(값이 바뀌면 위아래로 미끄러짐, 위 「숫자 바꿔 보기」)</div>'
               '<div class="vc-p-sum">'
               '<span><span class="k">진행 중</span><span class="v4-num"><span class="vc-p-ct" data-vc-count><i class="cur">3</i></span></span></span>'
               '<span><span class="k">보관</span><span class="v4-num"><span class="vc-p-ct" data-vc-count-b><i class="cur">1</i></span></span></span>'
               f'<span style="margin-left:auto">{tb("보관 1", chev=True)}</span></div>')
        dia = ('<div class="vc-p-sub" style="margin-top:12px">◆ 요약 줄 · 다음 할 일 — 앱에 있는 글만</div>'
               '<ul class="v4-dia"><li><b>원고</b> · 장 3 · 블록 48</li><li><b>보관한 문서</b> · 2개 · 장 · 위키 문서</li>'
               '<li><b>이어 쓰기</b> · 2장 · 연회 다음 날</li></ul>')
        return emp + prog + cnt + dia
    rows = [
        ("빈 화면", "제목 20sp 명조 400 · 안내 14sp/22 · 좌우 32dp · 그림 없음", "16 · 11 · 25", "<code>--v4-t1</code> · <code>--v4-t2</code>", "Components.kt:296–307 · LibraryLists.kt:150–157"),
        ("진행 고리", "40dp · 선 1.5dp · 바탕 고리 16% · 1200ms 한 바퀴 linear", "30 · 1.2", "<code>--v4-t1</code>(앱 primary 먹) — 기능 표시라 도는 것 허용 · 동작 줄이기면 멈춤", "NodesScreen.kt:470 · ImageCropDialog.kt:96"),
        ("목록 불러오는 중", NA("앱에 없음 — 비워 둠"), "—", "뼈대(스켈레톤) 그림을 새로 넣지 않음", "Overview.kt:216 if (loaded)"),
        ("큰 숫자", "개수 38sp 가는 세리프(200) · 이름은 12sp 위에", "30 · 9.5", "<code>--v4-gold</code> #C2AE98 / #76685A", "Library.kt:213–214 「진행 중 · 보관 N」"),
        ("숫자 바뀜", "vc.count 200ms 강조 감속 — 늘면 아래→위, 줄면 위→아래, 70% 거리 + 투명도", "—", "값이 바뀌는 순간만 · 동작 줄이기면 즉시", "새 효과"),
        ("분수 「3/12」", NA(), "—", "앱에 「몇 중 몇」 글이 없어 그리지 않음", "—"),
        ("◆ 글머리", "5dp 마름모 · 글과 13dp · 14sp", "4 · 10 · 11", "마름모 <code>--v4-t2</code> · 앞말 1단 글", "Overview.kt:523 · 607 · 656"),
    ]
    return plate("⑩ 빈 화면 · 진행 · 큰 숫자 · ◆ 요약 줄 — 앱 EmptyState · CircularProgressIndicator · 개수 글", b, rows,
                 "숫자는 게임 7곳(평판 「8」 · 일정 「100」 · 캐릭터 「1/20」 …)처럼 크고 가늘게, 금은 숫자에만. ◆는 앱 개요의 요약(「장 3 · 블록 48」)과 이어 쓰기 줄에만 — 새 글을 만들지 않는다.", w=1000)


def p_other():
    def b(dark):
        sl = (f'<div class="vc-p-sl">묶음 이름(SectionLabel)</div><div class="vc-p-hl"></div>'
              '<div class="vc-p-sub" style="margin-top:12px">화자 — 이름 첫 글자 원 · 지금 화자 = 앱 보라 고리(틈 2dp + 테 2dp)</div><div class="vc-p-rowx" style="gap:16px">'
              + sw('<span class="vc-p-av">에</span>', "기본") + sw('<span class="vc-p-av on">에</span>', "지금 화자")
              + sw(f'<span class="vc-p-badge">{vi("shield", 14)}</span>', "분류 상자") + sw('<span class="vc-p-meta">오늘 9:41</span>', "메타 글") + '</div>')
        return sl
    rows = [
        ("묶음 이름", "14sp 고딕 600 · 위 20dp 아래 6dp", "10.5", "<code>--v4-t2</code>", "Components.kt:237–243"),
        ("머리카락 괘선", "1dp", "1", "<code>--v4-ln</code>", "Components.kt:246"),
        ("화자 원", "36dp · 1dp 테 · 이름 첫 글자 명조", "28", "면 #222222 / #f0f0f0 · 지금 = 앱 보라 2dp 고리(대화 화자 원 그대로, 틈 3dp) — 공용 Avatar의 지금은 먹 2dp", "scenario Portraits.kt:47–50 · Avatar Components.kt:180–198"),
        ("메타 글", "12sp", "9.5", "<code>--v4-t3</code>", "LibraryLists.kt:124"),
    ]
    return plate("⑪ 그 밖의 작은 부품 — SectionLabel · Hairline · 화자 원 · 분류 상자 · 메타 글", b, rows, w=820)


def p_toasts():
    def b(dark):
        return ('<div class="vc-p-stack" style="gap:12px">'
                + sw('<div class="v4-toast static"><i class="rl t"></i><i class="rl b"></i><b>파일로 내보냈어요</b></div>', "글만", True)
                + sw(f'<div class="v4-toast static"><i class="rl t"></i><i class="rl b"></i><b>「은빛 궁전의 밤」을 보관했어요</b>{tb("되돌리기", cls="acc")}</div>', "동작 포함(되돌리기 = 앱 보라 글)", True)
                + sw('<div class="v4-toast static"><i class="rl t"></i><i class="rl b"></i><b>내보내지 못했어요. 다른 곳에 저장해 보세요.</b></div>', "두 줄까지", True)
                + '</div>')
    rows = [
        ("높이", "48dp 이상 · 글 두 줄까지", "38 · 두 줄 50", "면 <code>--v4-pn</code> #1a1a1a / #ffffff(앱 surfaceContainer 자리)", "home Common.kt:56–68"),
        ("괘선", "위 · 아래 1dp, 양 끝 14%까지 흐려짐 + 가운데 5dp 마름모", "1 · 4", "<code>--v4-ln2</code> · 마름모 <code>--v4-t2</code>", "키트 v4-toast"),
        ("글 · 동작", "14sp 고딕 · 동작 = 글 단추", "11", "<code>--v4-t1</code> · 동작 앱 보라 <code>accent</code>", "home Common.kt:63"),
        ("모서리", "0(앱 14dp)", "0", "—", "home Common.kt:65"),
        ("나타남", "vc.rule 괘선 가운데→양쪽 300ms 표준 · 마름모 · 글 투명도 150ms(150ms 뒤)", "—", "cubic-bezier(.2,0,0,1) · 동작 줄이기 = 투명도 150만", "새 효과"),
        ("사라짐", "투명도 150ms · 앱 길이(짧게 4초)", "—", "—", "M3 SnackbarDuration"),
    ]
    return plate("⑫ 괘선 사이 알림 — 앱 스낵바(CvSnackbarHost)", b, rows,
                 "게임 토스트 · 「Connecting」 · 근접 안내 · 조사 프롬프트(4곳)의 괘선 두 줄. 화면 아래 자리 · 글 · 되돌리기 동작은 앱 그대로.", w=900)


# ═════════════════════════════ 휴대폰 화면 — 메뉴 · 시트 · 확인 창 · 알림 ═════════════════════════════
def _ph(body, dark, label, sub="", cls="", h=560):
    inner = f'<div class="v4-s v4-v vc-p-v{"" if dark else " lt"}">{body}</div>'
    return phone(inner, "ink", dark, cls=f"v4 v4g-ink vc-p-ph {cls}", label=label, sub=sub, h=h)


def _hidden_list(menu_on=True):
    rows = [("palace", "은빛 궁전의 밤", "왕궁 연회 다음 날의 추리극", "오늘 9:41"),
            ("archive", "왕립 감찰원 기록", "닫힌 서고의 장부 넷", "어제 23:12"),
            ("letters", "동쪽 회랑의 편지", "", "12월 14일")]
    r = "".join(f'<div class="vc-p-pr">{cover(k, 30, 40)}<span class="tx"><b>{t}</b>{f"<i>{s}</i>" if s else ""}<i>{w}</i></span>'
                f'{ib("more", label="메뉴", attrs="data-vc-mo" if menu_on else "")}</div>' for k, t, s, w in rows)
    note = (f'<div class="vc-p-note">{vi("lock", 14)}<span>잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요.</span></div>')
    return note + r


def menu_html(pressed=False):
    p = " is-pr" if pressed else ""
    return (f'<div class="v4-pn vc-p-mn{" on" if not pressed else " on"}" style="right:12px;top:186px" role="menu">'
            f'<div class="v4-row{p}"><span class="ico">{vi("openin", 17)}</span><span class="tx">열기</span></div>'
            f'<div class="v4-row"><span class="ico">{vi("unlock", 17)}</span><span class="tx">기밀 해제</span></div><hr>'
            f'<div class="v4-row dg"><span class="ico">{vi("delete_f", 17)}</span><span class="tx">삭제</span></div></div>')


def ph_menu(dark):
    body = (tbar("기밀 서고", "Civilight", "menu", ib("lock", label="잠그기")) + '<div class="vc-p-sc">' + _hidden_list() + '</div>'
            + menu_html(pressed=not dark))
    sub = ("메뉴 = 판 #1a1a1a + 1px 테, 줄 38px(48dp) · 그림 · 글 · 위험 줄 붉음 · 구분 괘선. 열림 vc.menu 150ms 표준(위에서 아래로 펼쳐짐). "
           "앱 그대로: ⋮ › 열기 · 기밀 해제 · 삭제 순서와 자리(LibraryLists.kt:331–343), 잠금 안내의 보라 자물쇠(앱 accent). "
           + ("⋮를 눌러 보기." if dark else "밝게 · 첫 줄 눌림."))
    return f'<div class="vc-p-mnph vc-p-live">{_ph(body, dark, "메뉴 — " + ("어둡게" if dark else "밝게"), sub)}</div>'


def ph_sheet(dark):
    back = (tbar("서재", "Civilight", "menu", ib("fileopen", label="파일 열기"))
            + '<div class="vc-p-sc"><div class="vc-p-sum" style="border:0"><span><span class="k">진행 중</span><span class="v4-num">3</span></span></div></div>')
    sheet = ('<div class="v4-dim"></div><div class="v4-pn v4-sheet"><span class="hdl"></span>'
             '<div class="vc-p-shh"><small>서재</small><b>새 프로젝트</b></div>'
             '<div class="v4-in ink"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
             '<div class="v4-in" style="margin-top:14px"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div>'
             '<div class="v4-acts half" style="margin-top:16px">' + pb("취소", attrs="data-vc-shx") + pb("만들기", "pr") + '</div></div>')
    sub = ("시트 = 판 + 위 1px 테 · 손잡이 · 제목은 붓질 띠 없이 2단 머리(위 줄 = 상위 화면 「서재」). 글 · 칸 · 단추 순서는 앱 그대로(Library.kt:500–525). "
           "오름 vc.sheet 450ms 강조 감속 / 내림 300ms 강조 가속 — " + ("「취소」를 눌러 보기." if dark else "밝게."))
    return f'<div class="vc-p-shph">{_ph(back + sheet, dark, "시트 — 새 프로젝트 · " + ("어둡게" if dark else "밝게"), sub)}</div>'


def ph_dialog(kind, dark):
    back = (tbar("기밀 서고", "Civilight", "menu", ib("lock", label="잠그기")) + '<div class="vc-p-sc">' + _hidden_list(False) + '</div>')
    if kind == "del":
        dlg = ('<div class="v4-dim"></div><div class="v4-pn v4-dlg vc-p-dlg" role="alertdialog">'
               '<h4 class="v4-h"><span class="v4-band">「은빛 궁전의 밤」을 삭제할까요?</span></h4>'
               '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
               '<div class="v4-acts">' + pb("취소", attrs="data-vc-dx") + pb("영구 삭제", "dg") + '</div></div>')
        lab = "확인 창 — 영구 삭제 · " + ("어둡게" if dark else "밝게")
        sub = ("붓질 띠는 이 변형에서 확인 창 제목 한 곳에만(게임 확인 창 · 도움말 창). 위험 = 보조 알약 + 붉은 글, 자리 · 순서는 앱 그대로 오른쪽 아래(Library.kt:396–402 · home Common.kt:72–93). "
               "나타남 vc.dialog 300ms 강조 감속 · 사라짐 150ms 강조 가속 — " + ("「취소」를 눌러 보기." if dark else "밝게."))
    else:
        dlg = ('<div class="v4-dim"></div><div class="v4-pn v4-dlg vc-p-dlg" role="alertdialog">'
               '<h4 class="v4-h"><span class="v4-band">이 프로젝트를 기밀 서고로 옮길까요?</span></h4>'
               f'<div class="vc-p-pchip">{cover("palace", 28, 37)}<b>은빛 궁전의 밤</b></div>'
               '<p class="d">서재 · 즐겨찾기 · 검색에서 사라지고, 서재 패널의 「기밀 서고」에서 지문 · PIN으로만 열려요.\n앱 안의 잠금일 뿐 파일이 암호화되진 않아요.</p>'
               '<div class="v4-acts">' + pb("취소") + pb("기밀로 숨기기", "pr") + '</div></div>')
        lab = "확인 창 — 되돌릴 수 있는 일(먹 채운 단추 자리) · 어둡게"
        sub = "앱 inkButton(가리기 · 풀기 — 붉은 글 대신 채운 단추) = 주 알약. 프로젝트 칩 · 글은 앱 그대로(ProjectSettings.kt:186–199)."
    return f'<div class="vc-p-dph">{_ph(back + dlg, dark, lab, sub)}</div>'


def ph_toast():
    body = (tbar("서재", "Civilight", "menu", ib("fileopen", label="파일 열기"))
            + '<div class="vc-p-sc"><div class="vc-p-sum" style="border:0"><span><span class="k">진행 중</span><span class="v4-num">2</span></span>'
            f'<span style="margin-left:auto">{tb("보관 2", chev=True)}</span></div></div>'
            + f'<div class="v4-toast" data-vc-toast style="bottom:22px"><i class="rl t"></i><i class="rl b"></i><b>「은빛 궁전의 밤」을 보관했어요</b>{tb("되돌리기", cls="acc", attrs="data-vc-undo")}</div>')
    sub = ("화면 아래 괘선 사이 알림. 괘선이 가운데에서 양쪽으로 그어지고(vc.rule 300ms 표준) 글이 뒤따름. 「되돌리기」를 누르면 사라졌다가 다시 나타남(견본). "
           "앱 그대로: 글 · 되돌리기 동작 · 자리(Library.kt:189–195).")
    return f'<div class="vc-p-tph vc-p-live">{_ph(body, True, "괘선 알림 — 보관 · 되돌리기", sub)}</div>'


# ═════════════════════════════ 대응표 ═════════════════════════════
MAP = [
    ("CvTopBar · SaveStatus", "2단 머리 + 앞 칸 뒤 세로 괘선 · 부제 → 막대 아래 개수 줄", "설정 · 단서판 · 일정 · 캐릭터 · 의뢰(5)", "자리 · 순서 · 저장 상태 글"),
    ("Button · OutlinedButton · TextButton(확인 창)", "양 끝 뾰족한 육각 알약(주 아이보리 · 보조 먹 · 위험 붉은 글)", "뽑기 · 관찰 · 의뢰 · 확인 창(5)", "글 · 순서 · 48dp"),
    ("CvFab · InkFab", "육각 알약(보조 판 / 주 아이보리)", "알약과 같음", "오른쪽 아래 · 주/보조 나눔"),
    ("FilterChip(위키 분류 · 관계 제안 · 보정)", "아이콘 탭 줄 — 원 + 아래 글, 지금 = subtle 1px 고리", "설정 · 의뢰 · 캐릭터 초상 줄(3)", "글 · 개수 · 고름 색(subtle)"),
    ("CvSegmented", "행 면 홈 + 고른 칸 판 · 모서리 0", "일정 탭(직접 근거 약함)", "보라 없음 · 끔 0.38"),
    ("ListRow · SettingRow · ProjectRow", "짙은 반투명 행 + 1px 테", "설정 행 · 대화 선택지 · 의뢰 상세 판(3)", "높이 · 그림 · 글 · ›"),
    ("PanelItem(지금)", "▶ + 왼쪽 3dp 남청 띠 + 남청 면 (앱 색 바꿈: 보라 → 남청, C 표)", "의뢰 목록 ▶ · 캐릭터 레일 · 일정 · 상점(4)", "줄 · 끝 개수"),
    ("RadioRow · Checkbox · RadioButton", "모양만 네모 · 색 앱 보라", "—", "앱 보라 고름"),
    ("Switch", "정사각 홈 · 손잡이 · 먹", "—", "M3 기본 먹"),
    ("OutlinedTextField · SearchField", "모서리 0 입력칸 · 행 모양 찾기 칸", "의뢰 상세 판", "포커스 색 둘(보라 · 먹) · 오류 안내"),
    ("EmptyState", "명조 제목 + 안내(그림 없음)", "신문 「소식 없음」(1)", "글 그대로"),
    ("개수 글(진행 중 N · 부제 N)", "큰 가는 세리프 숫자(금)", "평판 · 조사 · 일정 · 캐릭터 …(7)", "글 · 값"),
    ("개요 요약 줄 · 이어 쓰기", "◆ 글머리", "조사 목록 · 일정 · 확률 창 · 의뢰(4)", "글 그대로"),
    ("CvDropdownMenu", "판 + 1px 테 · 줄 38px", "—", "항목 · 순서 · 위험 붉음"),
    ("CvModalBottomSheet", "판 + 위 테 · 제목 2단 머리(띠 없음)", "—", "칸 · 단추 순서"),
    ("CvAlertDialog · ConfirmDialog", "판 + 붓질 띠 제목(이 변형 유일한 띠)", "확인 창 · 도움말 창(5)", "글 · 단추 자리"),
    ("Snackbar", "괘선 사이 알림", "토스트 · 연결 · 근접 안내 · 조사 프롬프트(4)", "글 · 되돌리기 · 자리"),
]


def map_table():
    h = "<tr><th>앱 부품</th><th>C 「의뢰 서류철」</th><th>게임 근거(화면 · 횟수)</th><th>앱 그대로 둔 것</th></tr>"
    return '<table class="vc-p-tk" style="max-width:1180px">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in MAP) + "</table>"


# ═════════════════════════════ 아이콘 구역 ═════════════════════════════
_GOLD = {"Filled.Star", "Filled.PushPin"}
_ACC = {"AutoMirrored.Filled.Send", "Filled.CheckCircle"}


def icon_grid(light=False):
    cells = []
    for k, n, _ in ICONS:
        cl = "gd" if k in _GOLD else ("ac" if k in _ACC else "")
        cells.append(f'<div class="vc-p-icc"><span class="{cl}">{vi_dp(k, 24)}</span><b>{n}</b><code>{k.replace("AutoMirrored.", "AM.")}</code></div>')
    lt = " lt" if light else ""
    return f'<div class="vc-p-icg v4-v vc-p-v{lt}">' + "".join(cells) + "</div>"


def size_plate():
    keys = ["Outlined.Menu", "Outlined.Search", "Outlined.Person", "Outlined.Archive", "Outlined.Settings", "Outlined.HourglassEmpty", "Outlined.Lock", "Filled.Star"]
    out = []
    for light in (False, True):
        r = ""
        for dp in (18, 20, 24, 32):
            r += f'<span class="vc-p-rh">{dp}dp · 선 {_sw(dp)}</span>' + "".join(f'<span{" class=gd" if k in _GOLD else ""} style="{"color:var(--v4-gold)" if k in _GOLD else ""}">{vi_dp(k, dp)}</span>' for k in keys)
        out.append(f'<div class="vc-p-szr v4-v vc-p-v{" lt" if light else ""}">{r}</div>')
    return ('<figure class="vc-p-fig" style="width:820px;max-width:100%">' + "".join(out) +
            '<figcaption class="vc-p-cap"><b>크기별 선 굵기 — 18 · 20 · 24 · 32dp(1:1)</b><span>작게 쓸수록 viewBox 선을 굵게(1.6 → 1.15) 해서 실제 선이 0.9–1.5px 사이에 머문다. '
            '폭 300 틀의 24dp(19px)에서 실제 선 ≈ 1.07px. 메뉴 줄 · 탭 칸 18–20dp, 위 막대 · 목록 24dp, 빈 화면 그림은 쓰지 않음.</span></figcaption></figure>')


def keyline_plate():
    def frame(key, note):
        g = ('<svg width="96" height="96" viewBox="0 0 24 24" style="position:absolute;inset:0" aria-hidden="true">'
             '<rect x="0" y="0" width="24" height="24" fill="none" stroke="rgba(143,178,242,.35)" stroke-width=".06"/>'
             '<rect x="3" y="3" width="18" height="18" fill="none" stroke="rgba(143,178,242,.55)" stroke-width=".08" stroke-dasharray=".4 .3"/>'
             '<circle cx="12" cy="12" r="9" fill="none" stroke="rgba(143,178,242,.35)" stroke-width=".06"/></svg>')
        body = ICON_MAP[key][1]
        ico = (f'<svg width="96" height="96" viewBox="0 0 24 24" fill="none" stroke="#eeeeee" stroke-width="{_sw(24)}" stroke-linecap="square" '
               f'stroke-linejoin="miter" style="position:relative" aria-hidden="true">{body}</svg>')
        return f'<div><span style="position:relative;width:96px;height:96px;display:block">{g}{ico}</span>{note}</div>'
    return ('<figure class="vc-p-fig" style="width:820px;max-width:100%"><div class="vc-p-kl v4-v vc-p-v">'
            + frame("Outlined.Archive", "네모 귀퉁이 45° 1.5 깎음") + frame("Outlined.MoreVert", "점 = 정사각 2.4") + frame("Outlined.Search", "원은 원 그대로")
            + frame("Outlined.Close", "닫기 = 바늘 ✕(4판 공통)") + frame("Outlined.Menu", "끝 네모 · 마지막 줄 짧게")
            + '</div><figcaption class="vc-p-cap"><b>선 규칙 — 24dp 격자 · 살아 있는 칸 18dp(점선) · 원 18dp</b>'
            '<span>① 선 1.35dp(24dp 기준), 끝 네모 · 꺾임 뾰족. ② 네모 테의 귀퉁이는 45°로 1.5dp 깎는다 — 양 끝 뾰족한 알약 · 서류철 귀퉁이와 같은 말. '
            '③ 점은 작은 정사각(◆ 글머리 · 알약 마름모와 헷갈리지 않게 돌리지 않음). ④ 앱이 찬 그림을 쓰는 곳(찬 별 · 고정 핀 · 보내기 · 고른 테마)만 채운다. '
            '게임 근거: 설정 탭 줄 · 메뉴 타일 · 대화 선택지의 「테 없는 흰 선 아이콘」. 귀퉁이 깎음 · 끝 네모는 게임에 적힌 근거가 없어 이 변형이 정한 값이다(A = 끝 자름 · 마름모 점, B = 둥근 펜).</span></figcaption></figure>')


# ═════════════════════════════ 토큰 구역 ═════════════════════════════
def _lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def cr(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return f"{(la + 0.05) / (lb + 0.05):.1f}:1"


TYPE = [
    ("화면 제목(2단 머리 아래)", "19sp 명조 400", "15px", "앱 titleLarge 20sp Bold 명조 → 가는 명조(게임 세리프)", "은빛 궁전의 밤", "font:400 15px/1.3 var(--fsr)"),
    ("2단 머리 위 줄", "11.5sp 명조 400 · 자간 .06em", "9px", "앱 subtitle bodySmall 자리", "Civilight", "font:400 9px/1.3 var(--fsr);letter-spacing:.06em;color:#8c8c8c"),
    ("확인 창 제목(띠 위)", "19sp 명조 400", "15px", "앱 AlertDialog headlineSmall", "「은빛 궁전의 밤」을 삭제할까요?", "font:400 15px/1.5 var(--fsr)"),
    ("목록 제목(프로젝트 · 문서)", "16sp 명조 400", "12.5px", "앱 16sp 명조 Bold", "동쪽 회랑의 편지", "font:400 12.5px/1.3 var(--fsr)"),
    ("목록 제목(설정)", "15sp 고딕 400", "11.5px", "앱 titleMedium 16sp SemiBold", "화면 효과", "font:400 11.5px/1.3 var(--fs)"),
    ("본문 · 안내", "14sp/22 고딕", "11px", "앱 bodyMedium 14/21", "다른 단어로 검색해 보세요.", "font:400 11px/1.6 var(--fs);color:#b4b4b4"),
    ("보조 · 메타", "12sp 고딕", "9.5px", "앱 bodySmall", "오늘 9:41", "font:400 9.5px/1.4 var(--fs);color:#8c8c8c"),
    ("단추 글", "15sp 명조 400", "12px", "앱 labelLarge 고딕 SemiBold → 명조", "영구 삭제", "font:400 12px/1 var(--fsr)"),
    ("탭 · 칩 글", "12sp 고딕 · 지금 700", "9.5px", "앱 labelLarge", "인물 4", "font:700 9.5px/1 var(--fs)"),
    ("큰 숫자", "38sp 가는 세리프 200(Silvernia, 숫자만)", "30px", "새 역할 — 앱 Noto Serif CJK ExtraLight로 대신 가능", "3 · 48 · 12", "font:200 30px/1 var(--fd);color:#C2AE98"),
]
SPACE = [(4, "아이콘과 글 사이(작은 것) · 행 사이 간격"), (8, "칩 · 탭 사이 · 시트 안 줄 사이"), (13, "행 안 좌우 · 그림과 글"), (16, "화면 좌우 여백 · 떠 있는 단추"),
         (20, "시트 · 확인 창 안쪽"), (24, "구역 사이"), (32, "빈 화면 좌우")]
CORNER = [("행 · 카드 · 입력칸 · 찾기 칸 · 시트 · 확인 창 · 메뉴", "8 · 16 · 24 · 999", "0", "모서리 없음 — 의뢰 상세 판 · 설정 행"),
          ("알약 · 떠 있는 단추", "999 · 16 · 18", "양 끝 14dp 깎음", "육각 <code>GenericShape</code>(테마 데이터로는 못 넣음 — 정해 주실 것)"),
          ("글만 칩", "8", "13(높이 절반)", "탭 줄의 원과 맞춤"),
          ("아이콘 탭 원 · 화자 원 · 라디오", "원", "원", "그대로"),
          ("스위치 홈 · 손잡이 · 체크", "999 · 2", "0", "네모 문법")]
STROKE = [("행 · 카드 · 메뉴 · 시트 테", "1dp", "rgba(255,255,255,.12) / rgba(0,0,0,.12)"),
          ("입력칸 · 체크 · 스위치 테(누르는 것)", "1–1.5dp", "rgba(255,255,255,.42) / rgba(0,0,0,.42) — 3:1 넘김"),
          ("포커스 고리", "2dp 바깥", "1단 글색 #eeeeee / #202020(표에 없어 정한 값)"),
          ("지금 항목 띠", "3dp 왼쪽", "#8FB2F2 / #3A4A8C"),
          ("탭 지금 고리", "1dp", "subtle #BDB6CF / #6E6491"),
          ("괘선 알림", "1dp × 2 + 마름모 5dp", "rgba(255,255,255,.28) / rgba(0,0,0,.28)"),
          ("아이콘", "1.35dp(24dp) · 작을수록 굵게", "글색")]
MOTION = [("vc.rows — 행이 차례로 놓임", "200ms · 간격 30ms(최대 6줄)", "강조 감속 cubic-bezier(.05,.7,.1,1)", "즉시"),
          ("vc.indicator — 지금 띠 옮겨 감", "300ms", "강조 감속", "즉시"),
          ("vc.sheet — 시트 오름 / 내림", "450 / 300ms", "강조 감속 / 강조 가속 cubic-bezier(.3,0,.8,.15)", "투명도 150"),
          ("vc.dialog — 확인 창 나타남 / 사라짐", "300 / 150ms", "강조 감속(0.94배 → 1) / 강조 가속", "투명도 150"),
          ("vc.menu — 메뉴 펼침", "150ms", "표준 cubic-bezier(.2,0,0,1)", "즉시"),
          ("vc.rule — 괘선 알림", "300ms(글 투명도 150, 150ms 뒤)", "표준", "투명도 150만"),
          ("vc.count — 숫자 바뀜(새 효과)", "200ms · 70% 거리", "강조 감속", "즉시"),
          ("상태 바뀜(눌림 · 고름 · 스위치 · 체크)", "150ms", "표준", "즉시"),
          ("진행 고리(불러오는 동안만)", "1200ms 한 바퀴", "linear", "멈춘 호")]
COLORS = [("바탕", "#111111", "#F9F9F9", "background", ("#eeeeee", "#111111"), ("#202020", "#F9F9F9")),
          ("판(시트 · 확인 창 · 메뉴 · 알림)", "#1a1a1a", "#FFFFFF", "C 표(앱 surface #191919 / #fcfcfc 근처)", ("#eeeeee", "#1a1a1a"), ("#202020", "#ffffff")),
          ("행 면", "rgba(255,255,255,.04)", "#FFFFFF", "C 표", ("#eeeeee", "#1b1b1b"), ("#202020", "#ffffff")),
          ("1단 글", "#eeeeee", "#202020", "onSurface", ("#eeeeee", "#111111"), ("#202020", "#F9F9F9")),
          ("2단 글", "#b4b4b4", "#646464", "onSurfaceVariant", ("#b4b4b4", "#111111"), ("#646464", "#F9F9F9")),
          ("3단 글", "#8c8c8c", "#6b6b6b", "meta 자리(브리프 2: 밝게 #6b6b6b)", ("#8c8c8c", "#111111"), ("#6b6b6b", "#F9F9F9")),
          ("지금 항목 면", "#283152", "#ECEEF7", "linkContainer", ("#eeeeee", "#283152"), ("#202020", "#ECEEF7")),
          ("지금 띠 · ▶", "#8FB2F2", "#3A4A8C", "link", ("#8FB2F2", "#283152"), ("#3A4A8C", "#ECEEF7")),
          ("고름 · 체크 · 라디오 · 보내기 · 알림 동작", "#C4B8F4", "#4B3AA6", "accent", ("#C4B8F4", "#111111"), ("#4B3AA6", "#F9F9F9")),
          ("라디오 줄 고름 면", "#251F3D", "#F1EEFB", "accentContainer", ("#eeeeee", "#251F3D"), ("#202020", "#F1EEFB")),
          ("탭 지금 고리", "#BDB6CF", "#6E6491", "subtle", ("#BDB6CF", "#111111"), ("#6E6491", "#F9F9F9")),
          ("숫자 · 즐겨찾기 별 · 고정 핀", "#C2AE98", "#76685A", "tertiary(mark)", ("#C2AE98", "#111111"), ("#76685A", "#F9F9F9")),
          ("위험 글", "#F2B8B5", "#B3261E", "M3 error 기본(앱 테마에 없음)", ("#F2B8B5", "#1a1a1a"), ("#B3261E", "#ffffff")),
          ("주 알약", "#F4F1EA", "#202020", "markContainer(밝음) / primary", ("#202020", "#F4F1EA"), ("#F4F1EA", "#202020"))]


def tokens_html():
    t = '<h3>글꼴</h3><table class="vc-p-tk"><tr><th>역할</th><th>값</th><th>300 틀</th><th>지금 앱</th><th>견본(어둡게)</th></tr>'
    for a, v, p_, app, s, st in TYPE:
        t += f'<tr><td>{a}</td><td>{v}</td><td>{p_}</td><td>{app}</td><td class="smp"><span style="{st}">{s}</span></td></tr>'
    t += "</table>"
    t += ('<p class="note v4-ref" style="max-width:1000px">글꼴 집합은 앱 그대로: 명조 = 시스템 Serif(한글 Noto Serif CJK), 고딕 = 시스템 Sans(Theme.kt:148–150). '
          '굵기만 바꾼다 — 제목 Bold → 400(게임 세리프의 가는 획). 큰 숫자 Silvernia는 시안 페이지에만 있고 앱에 넣으려면 글꼴 허락이 필요하다(앱은 Noto Serif CJK ExtraLight로 대신).</p>')
    s = '<h3>간격 — 4dp 격자(앱 값 그대로)</h3><table class="vc-p-tk"><tr><th>dp</th><th>300 틀 px</th><th>견본</th><th>쓰는 곳</th></tr>'
    for dp, use in SPACE:
        s += f'<tr><td>{dp}</td><td>{px(dp)}</td><td><span class="vc-p-spx" style="width:{dp * 3}px"></span></td><td>{use}</td></tr>'
    s += "</table>"
    shapes = ['<span class="vc-p-rd"></span>',
              '<span class="vc-p-rd" style="border:0;background:#8c8c8c;width:70px;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)"></span>',
              '<span class="vc-p-rd" style="border-radius:13px;width:56px;height:24px"></span>',
              '<span class="vc-p-rd" style="border-radius:50%;width:28px"></span>',
              '<span class="vc-p-rd" style="width:40px;height:24px"></span>']
    c = '<h3>모서리</h3><table class="vc-p-tk"><tr><th>부품</th><th>지금 앱(dp)</th><th>C</th><th>견본</th><th>근거 · 옮기는 법</th></tr>'
    for (a, b, v, n), shp in zip(CORNER, shapes):
        c += f"<tr><td>{a}</td><td>{b}</td><td>{v}</td><td>{shp}</td><td>{n}</td></tr>"
    c += "</table>"
    c += ('<p class="note v4-ref" style="max-width:1000px">모서리 0은 테마 파일 shape(cornerSmall · cornerMedium · cornerLarge = 0dp, lilac-raven.theme.json)만 바꾸면 된다(데이터). '
          '단 cornerFull 999dp(찾기 칸 · 칩 · 스위치)와 육각 알약은 코드(designsystem 모양 추가 · 테마 키)가 필요하다 — 정해 주실 것.</p>')
    w = '<h3>선</h3><table class="vc-p-tk"><tr><th>쓰는 곳</th><th>굵기</th><th>색</th></tr>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c_}</td></tr>" for a, b, c_ in STROKE) + "</table>"
    m = ('<h3>움직임 — vc.* (브리프 2 C 절 그대로)</h3><table class="vc-p-tk"><tr><th>토큰</th><th>길이</th><th>이징</th><th>동작 줄이기</th></tr>'
         + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c_}</td><td>{d}</td></tr>" for a, b, c_, d in MOTION) + "</table>"
         '<p class="note v4-ref" style="max-width:1000px">이징 셋은 앱 CvMotion(Components.kt:79–88)과 같은 값. 길이 150 · 300 · 450도 CvMotion Short · Medium · Long. '
         '200ms(행 놓임 · 숫자)와 1200ms(진행 고리)만 CvMotion에 없는 값이다. 늘 도는 장식 움직임은 없다 — 진행 고리만 불러오는 동안 돈다. 행 놓임 · 괘선 · 숫자는 「(새 효과)」.</p>')
    co = '<h3>색 — 부품이 쓰는 토큰 · 대비(WCAG, 생성할 때 계산)</h3><table class="vc-p-tk"><tr><th>역할</th><th>어둡게</th><th>밝게</th><th>앱 토큰</th><th>대비(어둡게 / 밝게)</th></tr>'
    for a, d, l, tk, cd, cl in COLORS:
        def chip(v):
            return f'<span class="vc-p-sw2" style="background:{v}"></span>{v}'
        co += f"<tr><td>{a}</td><td>{chip(d)}</td><td>{chip(l)}</td><td>{tk}</td><td>{cr(*cd)} / {cr(*cl)}</td></tr>"
    co += "</table>"
    co += ('<p class="note v4-ref" style="max-width:1000px">대비 칸: 글 · 표식 색을 그 자리 바탕(바탕 · 판 · 지금 면)에 놓았을 때. 행 면 rgba(255,255,255,.04)는 먹 위에서 #1b1b1b로 계산. '
           '한 화면에 쓰는 색 수(예: 패널) — 남청 1곳(지금 항목) · 금 1–2곳(숫자 · 별) · 보라 0–1곳(보내기 · 알림 동작).</p>')
    return t + s + c + w + m + co


# ═════════════════════════════ 눌러 보기 ═════════════════════════════
JS = r"""<script>(()=>{
const secs=['vc-components','vc-icons','vc-tokens'].map(i=>document.getElementById(i)).filter(Boolean);
const sec=document.getElementById('vc-components'); if(!sec) return;
const rmOn=()=>document.body.classList.contains('rm')||sec.classList.contains('vc-p-rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
const rm=document.getElementById('vc-p-rm'); if(rm) rm.addEventListener('change',()=>secs.forEach(s=>s.classList.toggle('vc-p-rm',rm.checked)));
const replay=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c)};
// 다시 보기 — 행 놓임 · 괘선 알림
sec.querySelectorAll('[data-vc-replay]').forEach(b=>b.addEventListener('click',()=>{
  sec.querySelectorAll('.vc-p-play').forEach(f=>replay(f,'vc-p-go'));
  sec.querySelectorAll('.vc-p-tph').forEach(t=>{const ts=t.querySelector('[data-vc-toast]');ts.classList.remove('off');replay(t,'vc-p-tgo')});
}));
// 켜고 끄기
sec.querySelectorAll('.vc-p-live [data-vc-tg]').forEach(r=>r.addEventListener('click',()=>{
  const s=r.querySelector('.vc-p-swc,.vc-p-chk'); if(s) s.classList.toggle('on');
}));
sec.querySelectorAll('.vc-p-live [data-vc-star]').forEach(b=>b.addEventListener('click',()=>{
  const on=b.classList.toggle('gd'); b.innerHTML=on?STAR_F:STAR_O; b.setAttribute('aria-label',on?'즐겨찾기 해제':'즐겨찾기에 추가');
}));
sec.querySelectorAll('[data-vc-rg]').forEach(g=>g.querySelectorAll('[data-vc-r]').forEach(r=>r.addEventListener('click',()=>g.querySelectorAll('[data-vc-r]').forEach(x=>x.classList.toggle('on',x===r)))));
sec.querySelectorAll('[data-vc-tabs]').forEach(g=>g.querySelectorAll('[data-vc-tab]').forEach(c=>c.addEventListener('click',()=>g.querySelectorAll('[data-vc-tab]').forEach(x=>{x.classList.toggle('on',x===c);x.setAttribute('aria-pressed',String(x===c))}))));
sec.querySelectorAll('[data-vc-seg]').forEach(g=>g.querySelectorAll('button').forEach(c=>c.addEventListener('click',()=>g.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===c)))));
// 지금 띠 옮겨 감
sec.querySelectorAll('[data-vc-ind]').forEach(g=>{const bar=g.querySelector('.vc-p-bar');const rows=[...g.querySelectorAll('[data-vc-ir]')];
  const put=r=>{bar.style.transform='translateY('+r.offsetTop+'px)';bar.style.height=r.offsetHeight+'px';rows.forEach(x=>x.classList.toggle('on',x===r))};
  const cur=rows.find(x=>x.classList.contains('on'))||rows[0]; bar.style.transition='none';put(cur);void bar.offsetWidth;bar.style.transition='';
  rows.forEach(r=>r.addEventListener('click',()=>put(r)))});
// 찾기 칸 ✕
sec.querySelectorAll('[data-vc-q]').forEach(q=>{const x=q.parentNode.querySelector('[data-vc-clr]');
  q.addEventListener('input',()=>{x.style.visibility=q.value?'visible':'hidden'});
  x.addEventListener('click',e=>{e.preventDefault();q.value='';x.style.visibility='hidden';q.focus()})});
// 숫자 바뀜
const setN=(el,n)=>{const old=el.querySelector('i.cur'); const o=+old.textContent; if(o===n) return;
  const nu=document.createElement('i'); nu.className='cur'; nu.textContent=n;
  if(rmOn()){old.replaceWith(nu);return}
  const up=n>o; old.classList.remove('cur'); old.classList.add(up?'out-up':'out-dn'); nu.classList.add(up?'in-up':'in-dn'); el.appendChild(nu);
  setTimeout(()=>old.remove(),220)};
let act=3, arc=1;
sec.querySelectorAll('[data-vc-num]').forEach(b=>b.addEventListener('click',()=>{const d=+b.dataset.vcNum; if(act-d<0||arc+d<0) return; act-=d; arc+=d;
  sec.querySelectorAll('[data-vc-count]').forEach(e=>setN(e,act)); sec.querySelectorAll('[data-vc-count-b]').forEach(e=>setN(e,arc));
  sec.querySelectorAll('.vc-p-sum .vc-p-tb').forEach(t=>{t.firstChild.textContent='보관 '+arc})}));
// 메뉴
sec.querySelectorAll('.vc-p-mnph').forEach(f=>{const ph=f.querySelector('.ph.dk'); if(!ph) return; const mn=ph.querySelector('.vc-p-mn');
  ph.addEventListener('click',e=>{const mo=e.target.closest('[data-vc-mo]');
    if(mo){const r=mo.getBoundingClientRect(),s=ph.getBoundingClientRect(),k=s.width/300;
      const open=mn.classList.contains('on')&&mn.dataset.at===String(Math.round(r.top)); mn.classList.remove('on','anim');
      if(!open){mn.style.top=((r.bottom-s.top)/k-6)+'px';mn.dataset.at=String(Math.round(r.top));void mn.offsetWidth;mn.classList.add('on','anim')}
      return}
    mn.classList.remove('on')})});
// 시트 · 확인 창 — 닫았다가 다시 열기(견본)
const cycle=(wrap,btnSel,inC,outC,outMs)=>{wrap.querySelectorAll(btnSel).forEach(b=>b.addEventListener('click',()=>{
  const ph=wrap.querySelector('.ph'); ph.classList.remove(inC); ph.classList.add(outC);
  setTimeout(()=>{ph.classList.remove(outC); setTimeout(()=>replay(ph,inC),500)},outMs)}))};
sec.querySelectorAll('.vc-p-shph').forEach(w=>cycle(w,'[data-vc-shx]','vc-p-shgo','vc-p-shout',rmOn()?150:300));
sec.querySelectorAll('.vc-p-dph').forEach(w=>cycle(w,'[data-vc-dx]','vc-p-dgo','vc-p-dout',150));
// 알림 — 되돌리기
sec.querySelectorAll('.vc-p-tph').forEach(f=>{const ts=f.querySelector('[data-vc-toast]');
  f.querySelector('[data-vc-undo]').addEventListener('click',()=>{ts.classList.add('off');setTimeout(()=>{ts.classList.remove('off');replay(f,'vc-p-tgo')},700)})});
// 처음 보일 때 한 번
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting) return; const t=e.target;
  if(t.classList.contains('vc-p-play')) replay(t,'vc-p-go');
  if(t.classList.contains('vc-p-tph')) replay(t,'vc-p-tgo');
  const ph=t.querySelector&&t.querySelector('.ph'); if(t.classList.contains('vc-p-shph')) replay(ph,'vc-p-shgo'); if(t.classList.contains('vc-p-dph')) replay(ph,'vc-p-dgo');
  io.unobserve(t)}),{threshold:.4});
sec.querySelectorAll('.vc-p-play,.vc-p-tph,.vc-p-shph,.vc-p-dph').forEach(x=>io.observe(x));
})();</script>"""
JS = JS.replace("(()=>{\nconst secs", "(()=>{\nconst STAR_F=" + json.dumps(vi("star_f", 19)) + ",STAR_O=" + json.dumps(vi("star_o", 19)) + ";\nconst secs", 1)


def ctlbar():
    return ('<div class="vc-p-ctlbar"><button data-vc-replay>다시 보기 — 행 놓임 · 괘선 알림</button>'
            '<button data-vc-num="1">숫자 바꿔 보기 — 하나 보관</button><button data-vc-num="-1">하나 되돌리기</button>'
            '<label><input type="checkbox" id="vc-p-rm"> 동작 줄이기로 보기(이 페이지의 세 구역)</label></div>')


def components_items():
    return [
        p_topbar(), p_buttons(), p_iconbtn(), p_fab(), p_tabs(), p_seg(), p_rows(), p_fields(), p_controls(), p_misc(), p_other(), p_toasts(),
        '<div class="vc-p-brk"></div>',
        _pair(ph_menu(True), ph_menu(False)), _pair(ph_sheet(True), ph_sheet(False)),
        _pair(ph_dialog("del", True), ph_dialog("del", False)), _pair(ph_dialog("ink", True), ph_toast()),
    ]


def _pair(a, b):
    """어둡게 · 밝게 한 쌍이 줄바꿈에 갈라지지 않게 묶는다."""
    return f'<div class="vc-p-pair">{a}{b}</div>'


SECTIONS = [
    {"id": "vc-components", "nav": "C · 컴포넌트", "title": "컴포넌트 — 앱이 쓰는 부품 전부를 의뢰 서류철 겉으로",
     "lede": "앱 코드(core/designsystem · core/ui · feature/*)에서 실제 쓰는 부품만, 상태별(기본 · 눌림 · 고름 · 포커스 · 끔 · 오류 · 비어 있음 · 불러오는 중)로 어둡게(먹) · 밝게 나란히. "
             "판은 휴대폰 틀과 같은 축척(380dp → 300px, ×0.79), 사양 표에 dp · sp · px · 색 토큰 · 앱 파일:줄. 앱에 없는 상태는 그리지 않고 「앱에 없음」으로 남겼다. "
             "C의 중심 장식은 목록 · 숫자 · ◆ — 붓질 띠는 확인 창 제목 한 곳뿐이고, 고름 · 체크 · 라디오 색은 앱 그대로(보라)다. 「눌러 보기」라고 적힌 칸은 실제로 눌린다.",
     "pre": ctlbar(),
     "items": components_items(),
     "notes": '<h3 style="margin-top:28px">앱 부품 → C 대응표</h3>' + map_table()
              + '<p class="note v4-ref" style="max-width:1000px"><b>일부러 다르게 한 것</b> · ① 지금 항목을 앱 보라 막대 → ▶ + 남청 띠로(C 표 · 게임 의뢰 목록) — 「고름」(보라)과 「지금」(남청)이 갈린다. '
                '② 모서리를 모두 0으로, 단추 · 떠 있는 단추만 육각, 스위치 · 체크를 정사각으로. ③ 화면 제목 · 단추 글을 굵은 명조 → 400 명조로. '
                '④ 앱 부제(개수)를 위 막대 아래 큰 숫자 줄로 내림(흐름 변경). ⑤ 찾기 칸을 알약 → 행 모양 칸으로. '
                '⑥ 표에 없어 정한 값: 포커스 고리 = 바깥 2dp 1단 글색(남청은 지금 항목 전용) · 눌림 덮개 8% / 6% · 탭 지금 고리 = 앱 subtle · 아이콘 선 규칙(끝 네모 · 귀퉁이 45° 깎음 · 정사각 점) · 입력 테 .42(3:1). '
                '⑦ 빈 화면에 그림을 넣지 않음(앱 EmptyState 그대로) — 4판 키트 empty()와 다르다.</p>'
              + JS},
    {"id": "vc-icons", "nav": "C · 아이콘", "title": "아이콘 — 앱 그림 " + str(len(ICONS)) + "가지를 서류철 선으로",
     "lede": "앱 코드의 <code>Icons.*</code>를 디버그 화면(EffectsLab · LinkLab)을 빼고 모두 모아(" + str(len(ICONS)) + "가지 — CvIcons 6 + 분류 10 + 화면 90) 같은 뜻 · 같은 자리로 다시 그렸다. "
             "칸마다 앱 이름(쓰는 곳)과 Material 이름. 금 칸 = 앱이 금으로 칠하는 그림(찬 별 · 고정 핀), 보라 칸 = 앱이 보라로 칠하는 그림(보내기 · 고른 테마). 격자는 1:1(24dp = 24px).",
     "items": ['<div style="width:100%"><div class="vc-p-sub" style="font-size:12px;margin:0 0 8px;color:var(--ink2)">어둡게 · 먹</div>' + icon_grid(False)
               + '<div class="vc-p-sub" style="font-size:12px;margin:18px 0 8px;color:var(--ink2)">밝게 · #F9F9F9</div>' + icon_grid(True) + '</div>',
               keyline_plate(), size_plate()],
     "notes": '<p class="note v4-ref" style="max-width:1000px"><b>모은 방법</b> · 앱 저장소에서 <code>Icons.(Outlined|Filled|AutoMirrored.*)</code>를 찾아(디버그 · 시험 폴더 제외) 이름 106가지 — 여기 그린 수와 같다. '
              '같은 Material 그림의 Outlined · Filled를 앱이 둘 다 쓰는 곳(별 · 고정 핀 · 보내기 · ✓)은 따로 그렸다. Material 「Outlined.Star」는 원래 찬 별이라 찬 별로 둔다(분류 아이콘 「별」). '
              'core/brand의 런처 아이콘 그림은 앱 아이콘(스플래시 · 런처) 몫이라 여기서 뺐다.</p>'},
    {"id": "vc-tokens", "nav": "C · 토큰", "title": "글꼴 · 간격 · 모서리 · 선 · 움직임 · 색 토큰",
     "lede": "부품 판이 쓰는 값을 한곳에. 색 · 움직임은 브리프 2 「변형별 값」 C 절 그대로, 나머지는 앱 값에서 바꾼 것만. 크기는 dp · sp, 괄호 안은 300 틀 px(×0.79).",
     "items": ['<div style="width:100%;max-width:1240px">' + tokens_html() + '</div>']},
]
