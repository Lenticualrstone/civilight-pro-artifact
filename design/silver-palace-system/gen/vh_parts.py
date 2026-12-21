"""4판 변형 H 「움직이는 은빛」 — 부품 · 아이콘 · 토큰 (gen/variant.py h --only vh_parts).

세 구역
1. vh-components — 앱이 실제로 쓰는 부품 전부를 H 겉으로. 상태(기본 · 눌림 · 고름 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중)
   × 어둡게(먹 #111111) · 밝게(#F9F9F9). 판마다 사양 표(dp · sp · 300 틀 px · 색 토큰 · 앱 파일:줄)와
   「누르면 무엇이 움직이나」 한 줄 + 눌러 보기(작은 움직임 = 앱 CvMotion 값).
2. vh-icons      — 앱 코드의 Icons.* 107가지(디버그 화면 제외)를 H 선 규칙으로.
3. vh-tokens     — 글꼴 · 간격 · 모서리 · 선 · 움직임(작은 움직임 = CvMotion, 큰 효과 목록과 길이) · 색(대비 계산).

H의 값(variant-brief-4 「먼저 정해 두는 값」 + 「H」 절 그대로)
- 멈춘 화면 = 4판 공통 문법 일곱: 2단 머리 · 육각 알약 · 괘선 알림 · 큰 가는 숫자 · ◆ · 바늘 ✕ · 남청 붓질 띠(확인 창 제목만).
- 바탕 = 앱 먹 #111111 / #F9F9F9, 판 = 앱 surface #191919 / #fcfcfc.
- 고름: 체크 · 라디오 · 분류 라디오 · 입력 포커스(accentTextFieldColors) · 보내기 · 지금 화자 = 앱 보라.
  칩 고름 = 앱 라일락 subtle(WikiListScreen.kt:123–137 · wiki AccentColors.kt:41–61). 종류 칸 · 고르기 막대 = 앱 그대로(surface + outline / hairline). 금 테 고름 없음. 금 = 즐겨찾기 별 · 쓰는 중 점 · 인포박스 금 선 · 사건 시점만.
- 패널 = 앱 그대로(반대 색 띠, 지금 = 보라 막대 + bandSelection 면).
- 이 모듈은 앱 효과 셰이더를 싣지 않는다(USES_DM = False). 큰 효과는 화면 모듈(vh_motion · vh_s1 · vh_s2)이 원본으로 돌리고,
  여기서는 부품마다 「어느 큰 효과로 이어지나」를 글로 적고 토큰 구역에 길이 표만 둔다.

앱 코드에서 확인한 것(앱 저장소 · 읽기만, 파일:줄 — 이 시안을 만든 날 직접 연 줄만)
- core/designsystem Components.kt — CvMotion 79–88 · CvIcons 91–113 · CvTopBar 121–145(64dp 133) · BackButton 148 · MenuButton 153
  · CvFab 160–176(모서리 16 · 그림자 2/3dp 166–167) · Avatar 181–198(고름 primary 2dp 183) · ListRow 203–234(56dp 216)
  · SectionLabel 238–243 · Hairline 246 · CvCard 250–265 · SearchField 269–293(999dp · 테 없음) · EmptyState 297–307 · SaveStatus 312–323
- core/designsystem Segmented.kt 40–86(홈 surfaceContainer · 고른 칸 surface + hairline 1dp · 끔 0.38 · 보라 없음) · Theme.kt 152–166(글꼴)
- core/ui Overlays.kt 136 CvAlertDialog · 175 CvModalBottomSheet · 203 CvDropdownMenu · NewDocSheet.kt 112–121 accentTextFieldColors · 360–385 종류 칸(40dp · 고른 칸 surface + outline 1dp)
- core/ui Events.kt 139–141 체크(accent) · ColorPicker.kt 500–505 헥스 오류(isError · 12dp) · ImageCropDialog.kt 96 · mindmap NodesScreen.kt 470 진행 고리
- core/effects Backdrop.kt 60–64(열기 200 · 닫기 150 · 흐림 16dp · 덮개 .32 / .40) · Moments.kt 55–63(스플래시 1600 + 350 · 저장 · 해결 · 연결 900 · 단서 700) · 95(재생 끝 +32ms)
  · Transitions.kt 43–47(물결 960/700 · 검은 태양 900/650 · 수은 막 760/570) · HomeMelt.kt 193(열기 1800 · 닫기 1500 · 저사양 960/700) · WaxSeal.kt 72–73(봉인 1500 · 풀기 1100)
- wiki Solved.kt 31–32 · 45–53(금 리본 1800 머묾 + 350 사라짐, 누르면 바로 닫힘)
- app Root.kt 371–372(패널 들어옴 300 강조 감속 · 나감 200 강조 가속) · 407–413(화면 밀어 넣기 300 · 뒤로 200) · LiquidNav.kt 40–47(전환을 쓰는 곳)
- app ProjectPanel.kt 151–153(찾기 막대 52dp · 14dp) · 256–279 PanelSquare(40dp · 12dp) · 281–330 PanelItem(지금 = accentOnBand 3dp 막대 + bandSelection · 48dp)
- feature/home Common.kt 57–65 스낵바(동작 글 accent · 14dp) · 71–92 ConfirmDialog(destructive · inkButton) · LibraryShelf.kt 416–421 InkFab(18dp)
  · Library.kt 192 보관 알림(되돌리기 · Long) · 213–214 「진행 중 · 보관 N」 · 397–402 삭제 확인 · 444–478 프로젝트 메뉴 · 481–528 새 프로젝트 시트 · HomeArrange.kt 314–321(끄는 줄) · 331 손잡이
- feature/scenario Composer.kt 215–224 보내기(accent 원 · 끔 surfaceContainer) · 236–245 화자 고리 900 · Portraits.kt 47–50 지금 화자 보라 바깥 고리 · Blocks.kt 94–100 저장 빛 900
  · Util.kt 40–52 EditorMotion(200 · 240 · 60 · 200)
- feature/settings EffectsContent.kt 228–240 RadioRow · 281–295 SwitchRow(M3 기본 = 먹)
- feature/wiki WikiListScreen.kt 121–137 찾기 · 분류 칩 · 147–160 빈 화면 · AccentColors.kt 43–61 칩 고름(subtle) · Dialogs.kt 68 CategoryBadge · 178 · 230 라디오(accent)
- core/ui AppCopy.kt 25 · 48–51(프로젝트 · 즐겨찾기에 추가 · 보관)

게임 근거: research/sp-v4-whole-ui-grammar.md 2절 — 2단 머리(5곳) · 육각 알약(5) · 괘선 사이 알림(4) · 큰 가는 세리프 숫자(7) ·
◆ 글머리(4) · 바늘 ✕(3+) · 남청 붓질 띠(5 — H는 확인 창 제목만). 게임 캡처는 넣지 않는다(© Elementa Games).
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


# ═════════════════════════════ 아이콘 — H의 선 ═════════════════════════════
# 규칙 한 줄: 24dp 격자 · 살아 있는 칸 3–21 · 한 굵기 1.4dp · 끝 둥글게(round) · 꺾임 뾰족(miter 4) · 점 = 작은 찬 원 ·
# 선은 읽는 차례(왼→오, 위→아래)로 이어 그려 두고, 켜지는 순간(즐겨찾기 별 · 체크 · 저장됨 · 고정)에만 그 차례로 300ms 그어진다.
SW = {14: 1.75, 18: 1.6, 20: 1.5, 24: 1.4, 32: 1.2, 40: 1.05}


def _sw(dp):
    for k in (14, 18, 20, 24, 32):
        if dp <= k + 1:
            return SW[k]
    return SW[40]


def P(d):
    return f'<path d="{d}"/>'


def D(x, y, r=1.15):
    """점 = 작은 찬 원."""
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="currentColor" stroke="none"/>'


def C(cx, cy, r):
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}"/>'


def F(d):
    return f'<path d="{d}" fill="currentColor" stroke="none"/>'


def _star(cx=12, cy=12.6, ro=8.6, ri=3.7):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = ro if i % 2 == 0 else ri
        pts.append(f"{cx + r * math.cos(a):.2f} {cy + r * math.sin(a):.2f}")
    return "M" + "L".join(pts) + "z"


def _gear():
    pts = []
    for i in range(8):
        t = i * math.pi / 4 + math.pi / 8
        for r, da in ((6.3, -.36), (8.6, -.17), (8.6, .17), (6.3, .36)):
            pts.append(f"{12 + r * math.cos(t + da):.2f} {12 + r * math.sin(t + da):.2f}")
    return P("M" + "L".join(pts) + "z") + C(12, 12, 2.8)


STAR = _star()
NEEDLE = ('<path d="M4 4L12.9 11.1 20 20 11.1 12.9z" fill="currentColor" stroke="none"/>'
          '<path d="M20 4L12.9 12.9 4 20 11.1 11.1z" fill="currentColor" stroke="none"/>'
          '<path d="M12 8.3l.8 2.9 2.9.8-2.9.8-.8 2.9-.8-2.9-2.9-.8 2.9-.8z" fill="currentColor" stroke="none"/>')
BIN = "M4.5 7h15M9.5 7V4.5h5V7M6.5 7l.9 13h9.2l.9-13"
CLOUD = "M7.2 18.5h10a3.7 3.7 0 0 0 .6-7.35A5.6 5.6 0 0 0 7 10.4a4.05 4.05 0 0 0 .2 8.1z"
PIN = "M9 4h6l-1 5.5 3.5 3.5h-11L10 9.5z"
PERSON = C(12, 8.2, 3.5) + P("M5 20c.7-3.8 3.5-6 7-6s6.3 2.2 7 6z")
BOX_LID = "M4 4.5h16v4H4zM5.5 8.5V20h13V8.5"
SEND = "M4 4.5L20.5 12 4 19.5l2.6-7.5z"

# (Material 이름, 앱 이름 · 쓰는 곳, 그림)
ICONS = [
    # ── 화면 틀 · 공통 동작 (CvIcons 91–97)
    ("Outlined.Menu", "사이드 패널 열기 ≡", P("M4 6.5h16M4 12h16M4 17.5h16")),
    ("AutoMirrored.Outlined.ArrowBack", "뒤로 ←", P("M19.5 12H5M11 6l-6 6 6 6")),
    ("Outlined.Add", "새 문서 · 새 프로젝트 +", P("M12 4.5v15M4.5 12h15")),
    ("Outlined.Close", "닫기 · 취소 · 검색어 삭제(바늘 ✕)", NEEDLE),
    ("Outlined.Search", "찾기", C(10.5, 10.5, 6) + P("M15 15l5 5")),
    ("Outlined.Bookmark", "표식(CvIcons.Mark)", P("M7 4h10v16l-5-4-5 4z")),
    ("Outlined.MoreVert", "더 보기 ⋮", D(12, 5.5, 1.5) + D(12, 12, 1.5) + D(12, 18.5, 1.5)),
    ("Outlined.Check", "고름 ✓ · 색 확인 · 쪽지 완료", P("M5 12.5l4.5 4.5L19 7.5")),
    ("Filled.Check", "앱 아이콘 고름 ✓", '<path d="M5 12.5l4.5 4.5L19 7.5" stroke-width="2.3"/>'),
    ("Filled.CheckCircle", "고른 테마", '<circle cx="12" cy="12" r="8.6" fill="currentColor" stroke="none"/><path class="ko" d="M7.8 12.3l3 3 5.4-5.6"/>'),
    ("Outlined.ChevronRight", "다음 프로젝트 › · 줄 끝", P("M9.5 6l6 6-6 6")),
    ("Outlined.ChevronLeft", "이전 프로젝트 ‹", P("M14.5 6l-6 6 6 6")),
    ("AutoMirrored.Outlined.KeyboardArrowRight", "설정 · 개요 줄 끝 ›", P("M10 8l4 4-4 4")),
    ("Outlined.KeyboardArrowUp", "위로(블록 · 칸)", P("M8 14l4-4 4 4")),
    ("Outlined.KeyboardArrowDown", "아래로(블록 · 칸)", P("M8 10l4 4 4-4")),
    ("Outlined.ExpandMore", "펼치기", P("M6 9.5l6 6 6-6")),
    ("Outlined.ExpandLess", "접기", P("M6 14.5l6-6 6 6")),
    ("Outlined.ArrowDropDown", "고르기 ▾(종류 · 시점)", F("M7.5 10h9L12 15z")),
    ("Outlined.ArrowUpward", "앞으로 옮기기", P("M12 19.5V5M6.5 10.5L12 5l5.5 5.5")),
    ("Outlined.ArrowDownward", "뒤로 옮기기", P("M12 4.5V19M6.5 13.5L12 19l5.5-5.5")),
    ("Outlined.DragIndicator", "끌기 손잡이", "".join(D(x, y, 1.35) for y in (6, 12, 18) for x in (9, 15))),
    ("Outlined.Edit", "편집 · 이름 · 소개 수정", P("M4.5 19.5l1-4 10-10 3 3-10 10zM13.5 7.5l3 3")),
    ("Outlined.DriveFileRenameOutline", "장 제목 수정", P("M4.5 19.5V17L14 7.5l2.5 2.5L7 19.5zM12 19.5h7.5")),
    ("Outlined.Restore", "처음 값으로 · 프리셋으로 되돌리기", P("M5 12a7 7 0 1 1 2.05 4.95M5 12l-2-2M5 12l2-2M12 8.5V12l2.5 1.5")),
    # ── 사무소 · 서재 · 패널
    ("Outlined.HourglassEmpty", "사무소 · 사건", P("M6.5 4h11M6.5 20h11M8 4v2.5c0 2.2 4 3.3 4 5.5s-4 3.3-4 5.5V20M16 4v2.5c0 2.2-4 3.3-4 5.5s4 3.3 4 5.5V20")),
    ("Outlined.AutoStories", "서재 · 분류 「책」", P("M12 7c-2-1.6-5-2-8-1.5v13c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5v-13c-3-.5-6-.1-8 1.5zM12 7v13")),
    ("Outlined.Dashboard", "개요", P("M4 4h7v8H4zM13 4h7v5h-7zM13 11h7v9h-7zM4 14h7v6H4z")),
    ("Outlined.EditNote", "원고 · 이어 쓰기", P("M4 7h11M4 11h11M4 15h6M13 20v-2.5l5.5-5.5 2.5 2.5-5.5 5.5z")),
    ("Outlined.AccountTree", "추리 보드", P("M4 4h6v5H4zM14 10.5h6v5h-6zM14 17h6v3.5h-6zM7 9v9.75h7M7 13h7")),
    ("Outlined.Article", "위키(패널)", P("M5 4h14v16H5zM8.5 8.5h7M8.5 12h7M8.5 15.5h4")),
    ("AutoMirrored.Outlined.LibraryBooks", "조사 수첩", P("M8 4h12v12H8zM4 8v12h12M11 8h6M11 11h6M11 14h3.5")),
    ("Outlined.Lock", "기밀 서고 · 잠그기", P("M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3") + D(12, 15.5, 1.3)),
    ("Outlined.LockOpen", "기밀 해제 · 잠금 풀림", P("M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 6.8-1.2") + D(12, 15.5, 1.3)),
    ("Outlined.Fingerprint", "지문으로 열기(웹 서고)", P("M5.5 9a8 8 0 0 1 13 0M7 18.5a8.5 8.5 0 0 1-.8-5.5 5.8 5.8 0 0 1 11.6 0v.5M10 20.3a11 11 0 0 1-1.2-7.3 3.2 3.2 0 0 1 6.4 0c0 2.3.3 4.2 1 6M12 13c0 3 .5 5.4 1.6 7.4")),
    ("Outlined.QrCodeScanner", "웹에 연결", P("M4 8.5V4h4.5M15.5 4H20v4.5M20 15.5V20h-4.5M8.5 20H4v-4.5M8 8h3v3H8zM13 8h3v3h-3zM8 13h3v3H8z") + D(14.5, 14.5, 1.4)),
    ("Outlined.Link", "링크 · 연결", P("M10.2 13.8a4 4 0 0 0 5.65 0l3-3a4 4 0 0 0-5.65-5.65l-1.2 1.2M13.8 10.2a4 4 0 0 0-5.65 0l-3 3a4 4 0 0 0 5.65 5.65l1.2-1.2")),
    ("Outlined.LinkOff", "연결 끊기", P("M14.2 6.4l.1-.1a4 4 0 0 1 5.65 5.65l-2 2M9.8 17.6l-.1.1a4 4 0 0 1-5.65-5.65l2-2M4.5 4.5l15 15")),
    ("Outlined.Wifi", "같은 와이파이", P("M3.5 9.5a12.5 12.5 0 0 1 17 0M6.5 12.8a8.2 8.2 0 0 1 11 0M9.4 16a4 4 0 0 1 5.2 0") + D(12, 19, 1.4)),
    ("Outlined.Tune", "앱 설정 · 보정", P("M4 7h9M17 7h3M4 17h3M11 17h9M15 4.5v5M9 14.5v5")),
    ("Outlined.Settings", "프로젝트 설정", _gear()),
    ("Outlined.StarOutline", "즐겨찾기에 추가", P(STAR)),
    ("Filled.Star", "즐겨찾기 됨(앱 금)", F(STAR)),
    ("Outlined.Star", "분류 아이콘 「별」(Material 원래 찬 별)", F(STAR)),
    # ── 파일 · 정리
    ("Outlined.Archive", "보관", P(BOX_LID + "M12 11v6M9.5 14.5L12 17l2.5-2.5")),
    ("Outlined.Unarchive", "되돌리기(보관에서)", P(BOX_LID + "M12 17.5v-6M9.5 14L12 11.5l2.5 2.5")),
    ("Outlined.Inventory2", "보관(장 · 개요 보관함)", P(BOX_LID + "M9.5 12h5")),
    ("Outlined.Delete", "삭제", P(BIN + "M10.2 10.5v6.5M13.8 10.5v6.5")),
    ("Outlined.DeleteOutline", "삭제(블록 · 노드)", P(BIN)),
    ("Outlined.DeleteForever", "영구 삭제", P(BIN + "M10 11l4 5.5M14 11l-4 5.5")),
    ("Outlined.IosShare", "파일로 내보내기", P("M12 4v10.5M8.3 7.7L12 4l3.7 3.7M8.5 10.5H5.5v9.5h13v-9.5h-3")),
    ("Outlined.FileOpen", "파일 열기", P("M6 4h8l4.5 4.5V12M14 4v4.5h4.5M6 4v16h6M15 16h5.5M18 13.3l2.7 2.7-2.7 2.7")),
    ("Outlined.Description", "문서 연결 · 라이선스", P("M6 4h8l4.5 4.5V20H6zM14 4v4.5h4.5M9 12.5h6M9 16h6")),
    ("Outlined.OpenInNew", "열기(기밀 서고 · 블록 링크)", P("M13.5 4.5h6v6M19.5 4.5l-8.5 8.5M17.5 14v5.5h-13v-13H10")),
    ("AutoMirrored.Outlined.OpenInNew", "열기(노드) · 바깥 링크(설정)", P("M13.5 4.5h6v6M19.5 4.5l-8.5 8.5M17.5 14v5.5h-13v-13H10")),
    ("Outlined.ContentCopy", "헥스 복사", P("M9 9h10.5v11H9zM15 9V4.5H4.5V15H9")),
    # ── 저장 · 알림
    ("Outlined.CloudDone", "저장됨", P(CLOUD) + P("M9.5 14l2 2 3.5-3.6")),
    ("Outlined.Sync", "저장 중", P("M18.6 12a6.6 6.6 0 0 1-11.6 4.3M5.4 12A6.6 6.6 0 0 1 17 7.7M17.5 4v3.9h-3.9M6.5 20v-3.9h3.9")),
    ("Outlined.ErrorOutline", "저장 실패 · 주의 상자", C(12, 12, 8.3) + P("M12 7.5v5.6") + D(12, 16.3, 1.2)),
    ("Outlined.Info", "앱 정보 · 메모 상자", C(12, 12, 8.3) + P("M12 10.8v5.6") + D(12, 7.8, 1.2)),
    ("Outlined.HelpOutline", "할 일 상자(미해결)", C(12, 12, 8.3) + P("M9.6 9.7a2.5 2.5 0 1 1 3.5 2.3c-.8.4-1.1.9-1.1 1.7v.5") + D(12, 16.8, 1.15)),
    # ── 위키 분류(CvIcons.category 100–112)
    ("Outlined.Person", "분류 · 인물", PERSON),
    ("Outlined.Flag", "분류 · 국가", P("M6 20.5V4M6 5h12l-2.8 4 2.8 4H6")),
    ("Outlined.Shield", "분류 · 세력", P("M12 4l7 2.7V12c0 4.2-3 7-7 8.5-4-1.5-7-4.3-7-8.5V6.7z")),
    ("Outlined.Place", "분류 · 장소", P("M12 20.5s-6.3-5.8-6.3-10.6a6.3 6.3 0 0 1 12.6 0c0 4.8-6.3 10.6-6.3 10.6z") + D(12, 9.9, 1.7)),
    ("Outlined.Pets", "분류 · 동물", P("M12 13.3c-2.7 0-5.3 3.1-5.3 5.2 0 1.2.9 1.8 2.2 1.8 1.2 0 1.9-.6 3.1-.6s1.9.6 3.1.6c1.3 0 2.2-.6 2.2-1.8 0-2.1-2.6-5.2-5.3-5.2z") + D(8.7, 7, 1.6) + D(15.3, 7, 1.6) + D(5.2, 10.8, 1.5) + D(18.8, 10.8, 1.5)),
    ("Outlined.Diamond", "분류 · 보석", P("M7.5 5h9l3.5 4.5L12 19.5 4 9.5zM4 9.5h16M9.8 5L8.5 9.5 12 19.5l3.5-10L14.2 5")),
    ("AutoMirrored.Outlined.Label", "분류 · 기타", P("M4 6.5h11.5l4.5 5.5-4.5 5.5H4z")),
    ("Outlined.Category", "분류 · 분류 변경", P("M12 4l4.3 7H7.7z") + C(16.8, 16.8, 3.3) + P("M4 13.5h6.6v6.6H4z")),
    # ── 원고 · 위키 편집 · 추리 보드
    ("AutoMirrored.Outlined.Send", "보낸 표식 · 보내기(메뉴)", P(SEND + "M6.6 12h5.6")),
    ("AutoMirrored.Filled.Send", "보내기(원고 입력 · 앱 보라 원)", F(SEND)),
    ("Outlined.PushPin", "고정", P(PIN + "M12 13v7.5")),
    ("Filled.PushPin", "고정됨(앱 금)", F(PIN) + P("M12 13v7.5")),
    ("Outlined.StickyNote2", "메모 · 쪽지", P("M4.5 4.5h15v10l-5 5h-10zM14.5 19.5v-5h5")),
    ("Outlined.Hub", "새 추리 보드 · 추리 보드에서 보기", C(12, 12, 2.5) + C(5.5, 6, 1.7) + C(18.5, 6, 1.7) + C(12, 19.5, 1.7) + P("M6.8 7.2l3.4 3.1M17.2 7.2l-3.4 3.1M12 14.5v3.3")),
    ("AutoMirrored.Outlined.ViewList", "목록으로 보기", D(5.5, 7, 1.2) + D(5.5, 12, 1.2) + D(5.5, 17, 1.2) + P("M9 7h11M9 12h11M9 17h11")),
    ("Outlined.FitScreen", "화면에 맞추기", P("M4 8.5V4h4.5M15.5 4H20v4.5M20 15.5V20h-4.5M8.5 20H4v-4.5M8 9h8v6H8z")),
    ("Outlined.HistoryEdu", "장(노드 · 고르기)", P("M19.5 4.5c-6 1-10.5 5-12.5 11.5l-2 4M19.5 4.5c-1 4-3 6.8-6.8 8.8M9.2 14.8l2.4 2.3")),
    ("Outlined.AddBox", "블록 넣기", P("M4.5 4.5h15v15h-15zM12 8.3v7.4M8.3 12h7.4")),
    ("Outlined.Superscript", "각주", P("M4.5 9l7 10M11.5 9l-7 10M15 5.6a1.9 1.9 0 0 1 3.8.4c0 1.6-3.8 2.5-3.8 4.5h3.8")),
    ("Outlined.SwapHoriz", "유형 변경", P("M4.5 8.5h14.5M15.5 5l3.5 3.5-3.5 3.5M19.5 15.5H5M8.5 12L5 15.5 8.5 19")),
    ("Outlined.KeyboardHide", "키보드 내리기", P("M4 4.5h16v9.5H4zM7.5 11h9M9.2 17.5l2.8 2.8 2.8-2.8") + D(7.5, 7.5, 1) + D(10.5, 7.5, 1) + D(13.5, 7.5, 1) + D(16.5, 7.5, 1)),
    ("Outlined.AttachFile", "문서 붙이기(원고 입력)", P("M16.5 8v8a4.5 4.5 0 0 1-9 0V7a3 3 0 0 1 6 0v8.5a1.5 1.5 0 0 1-3 0V8")),
    ("Outlined.FormatQuote", "인용 블록 · 말투", P("M5 17.5l2.3-4.5H5V7h5.5v6l-2.3 4.5zM13.5 17.5l2.3-4.5h-2.3V7H19v6l-2.3 4.5z")),
    ("Outlined.Title", "제목 블록", P("M5.5 5.5h13M12 5.5V19")),
    ("Outlined.TextFields", "소제목 블록", P("M4 6h9.5M8.75 6v12.5M13.5 12h6.5M16.75 12v6.5")),
    ("AutoMirrored.Outlined.Notes", "본문 블록 · 글 노드", P("M4 7h16M4 11h16M4 15h16M4 19h9")),
    ("Outlined.VerticalAlignBottom", "아래에 삽입", P("M4.5 20h15M12 4v12M7.5 11.5L12 16l4.5-4.5")),
    ("Outlined.Public", "링크 블록", C(12, 12, 8.3) + P("M3.7 12h16.6M12 3.7c2.3 2.3 3.4 5 3.4 8.3s-1.1 6-3.4 8.3c-2.3-2.3-3.4-5-3.4-8.3s1.1-6 3.4-8.3z")),
    # ── 표지 · 인물 · 그림
    ("Outlined.Image", "표지 · 그림 블록 · 앱 아이콘", P("M4 5.5h16v13H4zM4 15.5l5-4.5 4 3.5 2.5-2 4.5 4") + D(15.5, 9, 1.4)),
    ("Outlined.PhotoLibrary", "이미지 변경 · 사진 고르기", P("M8 4h12v12H8zM4 8v12h12M8 13l3.2-3 2.8 2.6 2-1.6 4 3.5")),
    ("Outlined.Palette", "아이콘 · 바탕색 · 인물 대표색", P("M12 4a8 8 0 0 0 0 16c1.1 0 1.7-.7 1.7-1.6 0-1.2-1-1.5-1-2.5 0-.9.7-1.5 1.6-1.5h2a3.7 3.7 0 0 0 3.7-3.7C20 7 16.4 4 12 4z") + D(7.8, 11.2, 1.2) + D(10.2, 7.8, 1.2) + D(14.6, 7.8, 1.2)),
    ("Outlined.Colorize", "색 뽑기", P("M14.5 4.8l4.7 4.7M13.3 6l4.7 4.7M15.6 8.4l-8.5 8.5H4.6v-2.5l8.5-8.5")),
    ("Outlined.Crop", "다시 자르기", P("M7.5 4v12.5H20M4 7.5h12.5V20")),
    ("Outlined.RotateLeft", "왼쪽으로 돌리기", P("M7.6 8.2A6.6 6.6 0 1 1 5.6 14M7.6 8.2V4.3M7.6 8.2h3.9")),
    ("Outlined.RotateRight", "오른쪽으로 돌리기", P("M16.4 8.2A6.6 6.6 0 1 0 18.4 14M16.4 8.2V4.3M16.4 8.2h-3.9")),
    ("Outlined.AccountCircle", "프로필 그림", C(12, 12, 8.3) + C(12, 9.7, 2.9) + P("M6.6 17.8c1.2-2 3.1-3.2 5.4-3.2s4.2 1.2 5.4 3.2")),
    ("Outlined.PersonAdd", "새 인물…", C(9.5, 8.2, 3.3) + P("M3.5 20c.7-3.6 3.2-5.7 6-5.7s5.3 2.1 6 5.7zM18.5 7.5v6M15.5 10.5h6")),
    ("Outlined.PersonOff", "화자 없음", PERSON + P("M4 4l16 16")),
    ("Outlined.Visibility", "화면 효과", P("M3 12s3.4-6 9-6 9 6 9 6-3.4 6-9 6-9-6-9-6z") + C(12, 12, 2.8)),
    # 표지 아이콘 여덟(core/ui PortraitView.kt 141–148)
    ("Outlined.Castle", "표지 아이콘 · 성", P("M4 20V10h2.8v2h2.4v-2h5.6v2h2.4v-2H20v10zM10 20v-3.8h4V20M9.6 10V5h4.8v5")),
    ("Outlined.Forest", "표지 아이콘 · 숲", P("M8 4l-4.2 7.5h2.4L3.5 16.5h9L9.8 11.5h2.4zM8 16.5V20M15.8 6.5l3.7 6.5h-1.8l2.3 3.5H14.5M16.5 16.5V20")),
    ("Outlined.Anchor", "표지 아이콘 · 닻", C(12, 5.7, 1.8) + P("M12 7.5V20M8.8 10.5h6.4M5 13.5c0 3.8 3.1 6.5 7 6.5s7-2.7 7-6.5M3.5 15.3l1.5-1.8 1.7 1.7M20.5 15.3L19 13.5l-1.7 1.7")),
    ("Outlined.WbSunny", "표지 아이콘 · 해", C(12, 12, 3.8) + P("M12 3v2.4M12 18.6V21M3 12h2.4M18.6 12H21M5.6 5.6l1.7 1.7M16.7 16.7l1.7 1.7M5.6 18.4l1.7-1.7M16.7 7.3l1.7-1.7")),
    ("Outlined.NightsStay", "표지 아이콘 · 달", P("M14.5 4.2a7.8 7.8 0 1 0 5.3 12.3 6.8 6.8 0 0 1-5.3-12.3z")),
    ("Outlined.LocalFireDepartment", "표지 아이콘 · 불꽃", P("M12 20.5c-3.7 0-6.2-2.6-6.2-6 0-3.8 3.1-5.8 4-9.8 2.1 1.3 3.1 3.2 3.2 5.1.9-.6 1.5-1.5 1.7-2.5 1.9 1.7 3.5 4.2 3.5 7.2 0 3.4-2.5 6-6.2 6zM12 20.5c-1.4 0-2.5-1-2.5-2.5 0-1.6 1.3-2.5 2.5-4.2 1.2 1.7 2.5 2.6 2.5 4.2 0 1.5-1.1 2.5-2.5 2.5z")),
    ("Outlined.MusicNote", "표지 아이콘 · 음표", C(9, 17.3, 2.8) + P("M11.8 17.3V4h6v3.8h-6")),
    ("Outlined.Key", "표지 아이콘 · 열쇠", C(7.7, 12, 3.8) + P("M11.5 12h9M17.5 12v3.3M20.5 12v2.4")),
]
ICON_MAP = {k: (n, s) for k, n, s in ICONS}

_SHORT = {
    "menu": "Outlined.Menu", "back": "AutoMirrored.Outlined.ArrowBack", "add": "Outlined.Add", "close": "Outlined.Close",
    "search": "Outlined.Search", "more": "Outlined.MoreVert", "check": "Outlined.Check", "chev": "AutoMirrored.Outlined.KeyboardArrowRight",
    "star_o": "Outlined.StarOutline", "star_f": "Filled.Star", "hour": "Outlined.HourglassEmpty", "library": "Outlined.AutoStories",
    "notes": "AutoMirrored.Outlined.LibraryBooks", "lock": "Outlined.Lock", "unlock": "Outlined.LockOpen", "gear": "Outlined.Settings",
    "tune": "Outlined.Tune", "image": "Outlined.Image", "edit": "Outlined.Edit", "category": "Outlined.Category", "palette": "Outlined.Palette",
    "archive": "Outlined.Archive", "unarchive": "Outlined.Unarchive", "share": "Outlined.IosShare", "delete_f": "Outlined.DeleteForever",
    "fileopen": "Outlined.FileOpen", "openin": "Outlined.OpenInNew", "cloud": "Outlined.CloudDone", "sync": "Outlined.Sync",
    "error": "Outlined.ErrorOutline", "person": "Outlined.Person", "flag": "Outlined.Flag", "shield": "Outlined.Shield", "place": "Outlined.Place",
    "send_f": "AutoMirrored.Filled.Send", "drag": "Outlined.DragIndicator", "manus": "Outlined.EditNote", "board": "Outlined.AccountTree",
    "wiki": "Outlined.Article", "dash": "Outlined.Dashboard", "pin_f": "Filled.PushPin", "eye": "Outlined.Visibility",
    "inventory": "Outlined.Inventory2", "qr": "Outlined.QrCodeScanner", "book": "Outlined.AutoStories", "drop": "Outlined.ArrowDropDown",
    "attach": "Outlined.AttachFile", "hub": "Outlined.Hub",
}
_DRAW = {"Filled.Star", "Outlined.Check", "Outlined.CloudDone", "Filled.PushPin"}   # 켜질 때 그어지는 그림


def _svg(body, size, sw, cls="vh-p-i", draw=False):
    b = body.replace('<path d=', '<path pathLength="1" d=') if draw else body
    return (f'<svg class="{cls}" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="miter" stroke-miterlimit="4">{b}</svg>')


def vi(name, size=19, cls="", draw=False):
    """H의 아이콘. size는 화면 px(폭 300 틀에서 24dp = 19px). 선 굵기는 dp 크기로 광학 보정."""
    key = _SHORT.get(name, name)
    return _svg(ICON_MAP[key][1], size, _sw(size / K), "vh-p-i" + (" " + cls if cls else ""), draw)


def vi_dp(key, dp, cls=""):
    """아이콘 구역 — 1:1(dp = px)."""
    return _svg(ICON_MAP[key][1], dp, _sw(dp), "vh-p-i" + (" " + cls if cls else ""))


for _k, _n, _s in ICONS:
    IC.setdefault("vh_p_" + _k.replace(".", "_"), _s)


# ═════════════════════════════ CSS ═════════════════════════════
EASE_D = "cubic-bezier(.05,.7,.1,1)"    # 강조 감속(CvMotion.EmphasizedDecelerate)
EASE_A = "cubic-bezier(.3,0,.8,.15)"    # 강조 가속(CvMotion.EmphasizedAccelerate)
EASE_S = "cubic-bezier(.2,0,0,1)"       # 표준(CvMotion.Standard)

from v4_kit import BAND_L  # noqa: E402

CSS = r"""
/* ═════ 변형 H · 부품(vh-p-) ═════ 키트 변수(--v4-*)를 H 값으로 덮고 H만의 변수(--vh-*)를 더한다. 맨 이름 「vh」는 페이지 머리 클래스라 쓰지 않는다 */
.v4-v.vh-p-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#9a9aa3;--v4-ln:#3a3a3a;--v4-ln2:#606060;--v4-pn:#191919;--v4-solid:#222222;
  --v4-row:transparent;--v4-in:transparent;--v4-gold:#C2AE98;--v4-ivory:#F4F1EA;--v4-danger:#F2B8B5;
  --vh-bg:#111111;--vh-sf:#191919;--vh-sc:#222222;--vh-hl:#3a3a3a;--vh-ol:#606060;--vh-tap:#8c8c8c;
  --vh-acc:#C4B8F4;--vh-onacc:#1E1A36;--vh-accc:#251F3D;--vh-link:#8FB2F2;
  --vh-band:#eeeeee;--vh-onband:#111111;--vh-onbandv:rgba(17,17,17,.68);--vh-bsel:#D7D5E4;--vh-accb:#4B3AA6;--vh-subb:#6E6491;--vh-markb:#76685A;
  --vh-press:rgba(238,238,238,.10);--vh-fo:#eeeeee;--vh-sub:#BDB6CF;--vh-subc:#24212E}
.v4-v.vh-p-v.lt,.ph.lt .v4-v.vh-p-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln:#d9d9d9;--v4-ln2:#bbbbbb;--v4-pn:#fcfcfc;--v4-solid:#f0f0f0;
  --v4-gold:#76685A;--v4-danger:#B3261E;--v4-band:%BAND_L%;
  --vh-bg:#F9F9F9;--vh-sf:#fcfcfc;--vh-sc:#f0f0f0;--vh-hl:#d9d9d9;--vh-ol:#bbbbbb;--vh-tap:#7a7a7a;
  --vh-acc:#4B3AA6;--vh-onacc:#fcfcfc;--vh-accc:#F1EEFB;--vh-link:#3A4A8C;
  --vh-band:#202020;--vh-onband:#fcfcfc;--vh-onbandv:rgba(252,252,252,.68);--vh-bsel:#3A3842;--vh-accb:#C4B8F4;--vh-subb:#BDB6CF;--vh-markb:#C2AE98;
  --vh-press:rgba(32,32,32,.10);--vh-fo:#202020;--vh-sub:#6E6491;--vh-subc:#EFECF6}
.pf.vh-p-ph .ph.dk{background:#111111!important}
.pf.vh-p-ph .ph.lt{background:#F9F9F9!important}
.vh-p-v button{background:none;padding:0;margin:0;outline:none;-webkit-tap-highlight-color:transparent}
.vh-p-v .vh-p-i{display:block;flex:none}
.vh-p-v .vh-p-i .ko{stroke:var(--vh-bg)}
.vh-p-v .is-off{opacity:.38;pointer-events:none}

/* ── 판(휴대폰 밖 견본) ── */
.vh-p-fig{margin:0;display:flex;flex-direction:column;gap:10px}
.vh-p-pl{display:flex;border-radius:6px;overflow:hidden;box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent)}
.vh-p-hf{flex:1 1 0;min-width:0;position:relative;padding:28px 16px 18px;box-sizing:border-box}
.vh-p-hf.vh-p-dk{background:#111111}
.vh-p-hf.vh-p-lt{background:#F9F9F9}
.vh-p-hf>.vh-p-md{position:absolute;right:10px;top:8px;font:400 9px/1 var(--fsr);letter-spacing:.08em;color:var(--v4-t3)}
.vh-p-cap{font-size:12.5px;line-height:1.5;max-width:100%}
.vh-p-cap>b{display:block;font-size:13.5px;font-weight:600}
.vh-p-cap>span{display:block;color:var(--ink2);margin-top:2px;max-width:1000px}
.vh-p-cap>p.vh-p-mvl{margin:6px 0 0;padding:5px 10px;border-left:2px solid color-mix(in srgb,var(--ink) 35%,transparent);background:color-mix(in srgb,var(--ink) 4%,transparent);font-size:12px;max-width:1000px}
.vh-p-cap>p.vh-p-mvl b{font-weight:600;margin-right:6px}
table.vh-p-spec{border-collapse:collapse;font-size:11.5px;line-height:1.45;margin-top:8px;width:100%}
table.vh-p-spec th,table.vh-p-spec td{border-top:1px solid var(--ln);padding:4px 8px 4px 0;text-align:left;vertical-align:top}
table.vh-p-spec th{font-weight:600;color:var(--ink2);font-size:11px}
table.vh-p-spec td:first-child{white-space:nowrap;font-weight:500}
table.vh-p-spec td:last-child{color:var(--ink2);font-size:10.5px}
table.vh-p-spec code{font-size:.92em}
.vh-p-na{display:inline-block;font:500 9.5px/1.3 var(--fs);padding:0 5px;border:1px dashed currentColor;color:var(--v4-t3);white-space:nowrap}
.vh-p-grid{display:grid;grid-template-columns:54px repeat(var(--c,3),minmax(0,1fr));gap:10px;align-items:center}
.vh-p-grid>.vh-p-rh,.vh-p-grid>.vh-p-ch{font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3)}
.vh-p-grid>.vh-p-ch{text-align:center}
.vh-p-grid>.vh-p-c{display:flex;justify-content:center;align-items:center;min-height:38px}
.vh-p-stack{display:flex;flex-direction:column;gap:8px}
.vh-p-rowx{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.vh-p-sw{display:flex;flex-direction:column;align-items:center;gap:5px}
.vh-p-sw.full{align-items:stretch}
.vh-p-sw>i{font:400 9px/1.2 var(--fsr);font-style:normal;color:var(--v4-t3);white-space:nowrap}
.vh-p-sw.full>i{text-align:left}
.vh-p-sub{font:400 10px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.04em;margin:6px 0 2px}
#vh-components .vh-p-brk{flex-basis:100%;height:0}
#vh-components .vh-p-pair{display:flex;gap:30px 26px;align-items:flex-start}

/* 눌림 물결(앱 M3 리플 그대로 — 누른 자리에서 퍼짐 300 표준, 떼면 150 투명) · 정지 그림의 눌림 = 상태층 10% */
.vh-p-tap{position:relative;overflow:hidden;isolation:isolate}
.vh-p-rip{position:absolute;border-radius:50%;background:currentColor;opacity:.12;pointer-events:none;transform:scale(0);z-index:-1;
  animation:vh-p-rip .3s %EASE_S% forwards}
.vh-p-rip.out{transition:opacity .15s linear;opacity:0}
@keyframes vh-p-rip{to{transform:scale(1)}}

/* ① 위 막대 — 2단 머리(키트) · 판 안에서는 흐름 배치 */
.vh-p-hf .v4-top{position:relative;top:auto;left:auto;right:auto;margin:0 -12px}
.vh-p-v .v4-top .ld{border-radius:50%;color:var(--v4-t1)}
.vh-p-v .v4-top .ld.is-pr{background:var(--vh-press)}
.vh-p-v .v4-top .ld.is-fo{box-shadow:0 0 0 2px var(--vh-fo)}
.vh-p-v .v4-top .vh-p-rt{display:flex;align-items:center;flex:none}
.vh-p-save{position:relative;display:flex;align-items:center;gap:3px;height:38px;padding:0 6px;font:500 9px/1 var(--fs);color:var(--v4-t2);white-space:nowrap}
.vh-p-save.is-err{color:var(--v4-danger)}

/* ② 아이콘 단추 · 글 단추 · 보내기 */
.vh-p-v .vh-p-ib{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--v4-t2);flex:none;cursor:pointer}
.vh-p-v .vh-p-ib.is-pr{background:var(--vh-press)}
.vh-p-v .vh-p-ib.is-fo,.vh-p-v .vh-p-ib:focus-visible{box-shadow:0 0 0 2px var(--vh-fo)}
.vh-p-v .vh-p-ib.gd{color:var(--v4-gold)}
.vh-p-v .vh-p-ib.t1{color:var(--v4-t1)}
.vh-p-v .vh-p-tb{height:38px;display:inline-flex;align-items:center;gap:2px;padding:0 6px 0 10px;font:600 11px/1 var(--fs);color:var(--v4-t1);cursor:pointer}
.vh-p-v .vh-p-tb.is-pr{background:var(--vh-press)}
.vh-p-v .vh-p-tb.is-fo,.vh-p-v .vh-p-tb:focus-visible{box-shadow:inset 0 0 0 2px var(--vh-fo)}
.vh-p-v .vh-p-tb.acc{color:var(--vh-acc)}
.vh-p-v .vh-p-tb.sub{color:var(--v4-t2);font-weight:500}
.vh-p-send{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--vh-acc);color:var(--vh-onacc);flex:none;cursor:pointer}
.vh-p-send.is-pr{box-shadow:inset 0 0 0 99px rgba(0,0,0,.14)}
.vh-p-send.is-fo{box-shadow:0 0 0 2px var(--vh-bg),0 0 0 4px var(--vh-fo)}
.vh-p-send.is-off{background:var(--vh-sc);color:var(--v4-t2);opacity:1}
/* 켜질 때 그어지는 그림(별 · 체크 · 저장됨 · 고정 — 300 강조 감속, 새 효과) */
.vh-p-v svg.vh-p-dr path{stroke-dasharray:1;stroke-dashoffset:0}
.vh-p-v .vh-p-drgo svg.vh-p-dr path{animation:vh-p-draw .3s %EASE_D% both}
.vh-p-v .vh-p-drgo svg.vh-p-dr path[fill=currentColor]{animation:vh-p-fill .3s %EASE_D% both}
@keyframes vh-p-draw{from{stroke-dashoffset:1}}
@keyframes vh-p-fill{from{opacity:0;transform:scale(.6)}}
.vh-p-v svg.vh-p-dr path[fill=currentColor]{transform-origin:12px 12.6px}

/* ③ 육각 알약 — 키트 위에 상태만. 눌림 = 상태층 + 양 끝 마름모 점이 안쪽으로 2dp(150 표준, 새 효과) */
.vh-p-v .v4-pill{cursor:pointer}
.vh-p-v .v4-pill>span{overflow:hidden;isolation:isolate}
.vh-p-v .v4-pill>span::before,.vh-p-v .v4-pill>span::after{transition:transform .15s %EASE_S%}
.vh-p-v .v4-pill.is-pr>span,.vh-p-v .v4-pill.dn>span{box-shadow:inset 0 0 0 99px color-mix(in srgb,currentColor 10%,transparent)}
.vh-p-v .v4-pill.is-pr>span::before,.vh-p-v .v4-pill.dn>span::before{transform:translateX(2px) rotate(45deg)}
.vh-p-v .v4-pill.is-pr>span::after,.vh-p-v .v4-pill.dn>span::after{transform:translateX(-2px) rotate(45deg)}
.vh-p-v .v4-pill>span::before,.vh-p-v .v4-pill>span::after{transform:rotate(45deg)}
.vh-p-v .v4-pill:focus-visible{--b:var(--vh-fo)!important;padding:2px}
.vh-p-v .v4-pill:focus-visible>span{height:34px}
.vh-p-fr{display:inline-block;padding:2px;background:var(--vh-fo);clip-path:polygon(13.3px 0,calc(100% - 13.3px) 0,100% 50%,calc(100% - 13.3px) 100%,13.3px 100%,0 50%)}
.vh-p-fr>span{display:block;padding:2px;background:var(--vh-bg);clip-path:polygon(12.2px 0,calc(100% - 12.2px) 0,100% 50%,calc(100% - 12.2px) 100%,12.2px 100%,0 50%)}
.vh-p-fr .v4-pill{display:block}
.vh-p-v .v4-pill.is-off>span::before,.vh-p-v .v4-pill.is-off>span::after{display:none}
.vh-p-v .v4-pill:not(.pr){--b:var(--vh-tap)}
/* 떠 있는 단추(앱 CvFab = 판 + 테 · InkFab = 주) */
.vh-p-v .v4-pill.vh-p-fab{filter:drop-shadow(0 3px 5px rgba(0,0,0,.5))}
.vh-p-v.lt .v4-pill.vh-p-fab,.ph.lt .vh-p-v .v4-pill.vh-p-fab{filter:drop-shadow(0 2px 4px rgba(0,0,0,.16))}
.vh-p-v .v4-pill.vh-p-fab:not(.pr){--f:var(--vh-sf)}
.vh-p-v .v4-pill.vh-p-fab>span{height:42px;padding:0 24px}
.vh-p-v .v4-pill.vh-p-fab.sq>span{width:44px;padding:0}
.vh-p-v .v4-pill.vh-p-fab.sq>span::before,.vh-p-v .v4-pill.vh-p-fab.sq>span::after{display:none}

/* ④ 칩(위키 분류 · 관계 제안) — 고름 = 앱 라일락 subtle(면 subtleContainer · 테 · 글 · 그림 subtle) · 종류 칸 = 앱 surface + outline 1dp · 모서리 0 */
.vh-p-chips{display:flex;gap:5px;overflow:hidden}
.vh-p-v .vh-p-chip{height:38px;display:inline-flex;align-items:center;flex:none;cursor:pointer}
.vh-p-v .vh-p-chip>span{display:inline-flex;align-items:center;gap:4px;height:25px;padding:0 9px;border:1px solid var(--vh-tap);box-sizing:border-box;
  font:500 10.5px/1 var(--fs);color:var(--v4-t2);white-space:nowrap;transition:background-color .15s %EASE_S%,color .15s %EASE_S%}
.vh-p-v .vh-p-chip>span .vh-p-i{color:var(--v4-t2)}
.vh-p-v .vh-p-chip.on>span{background:var(--vh-subc);border-color:var(--vh-sub);color:var(--vh-sub)}
.vh-p-v .vh-p-chip.on>span .vh-p-i,.vh-p-v .vh-p-chip.on s{color:var(--vh-sub)}
.vh-p-v .vh-p-chip.is-pr>span{box-shadow:inset 0 0 0 99px var(--vh-press)}
.vh-p-v .vh-p-chip.is-fo>span{box-shadow:0 0 0 2px var(--vh-fo)}
.vh-p-v .vh-p-chip s{text-decoration:none;color:var(--v4-t3);font-weight:500}
.vh-p-kind{position:relative;display:flex;gap:2px;padding:2px;background:var(--vh-sc);box-sizing:border-box}
.vh-p-v .vh-p-kind button{position:relative;z-index:1;flex:1;height:31px;font:600 10px/1 var(--fs);color:var(--v4-t2);cursor:pointer;white-space:nowrap}
.vh-p-v .vh-p-kind button.on{color:var(--v4-t1)}
.vh-p-v .vh-p-kind button.is-pr{background:var(--vh-press)}
.vh-p-v .vh-p-kind button.is-fo{box-shadow:inset 0 0 0 2px var(--vh-fo)}
/* 고른 칸 = 한 장의 면이 옮겨 감(고르기 막대 · 종류 칸 공통, 300 강조 감속 — 새 움직임, 앱은 바로 바뀜) */
.vh-p-thumb{position:absolute;top:2px;bottom:2px;left:2px;background:var(--vh-sf);box-shadow:inset 0 0 0 1px var(--vh-ol);z-index:0;
  transition:transform .3s %EASE_D%,width .3s %EASE_D%;pointer-events:none}

/* ⑤ 고르기 막대(앱 CvSegmented) — 홈 surfaceContainer · 고른 칸 surface + hairline 1dp + 그림자 1dp(앱 그대로) · 모서리 0 */
.vh-p-seg{position:relative;display:flex;gap:2px;padding:3px;background:var(--vh-sc);box-sizing:border-box}
.vh-p-v .vh-p-seg button{position:relative;z-index:1;flex:1;height:33px;font:500 11px/1 var(--fs);color:var(--v4-t2);cursor:pointer}
.vh-p-v .vh-p-seg button.on{color:var(--v4-t1);font-weight:600}
.vh-p-v .vh-p-seg button.is-pr{background:var(--vh-press)}
.vh-p-v .vh-p-seg button.is-fo{box-shadow:inset 0 0 0 2px var(--vh-fo)}
.vh-p-seg .vh-p-thumb{top:3px;bottom:3px;left:3px;box-shadow:inset 0 0 0 1px var(--vh-hl),0 1px 1px rgba(0,0,0,.25)}
.vh-p-seg.is-off{opacity:.38}

/* ⑥ 목록 줄 — 앱 ListRow 그대로(테 없는 줄 · 56dp) */
.vh-p-v .vh-p-li{display:flex;align-items:center;gap:11px;min-height:46px;padding:4px 10px;color:var(--v4-t1);cursor:pointer;box-sizing:border-box}
.vh-p-v .vh-p-li .ico{color:var(--v4-t2);flex:none}
.vh-p-v .vh-p-li .tx{flex:1;min-width:0;font:600 12px/1.3 var(--fs)}
.vh-p-v .vh-p-li .tx i{display:block;font:400 10.5px/1.4 var(--fs);font-style:normal;color:var(--v4-t2);margin-top:1px}
.vh-p-v .vh-p-li .tx b{display:block;font:400 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-p-v .vh-p-li .tx em{display:block;font:400 9.5px/1.4 var(--fs);font-style:normal;color:var(--v4-t3)}
.vh-p-v .vh-p-li.is-pr{background:var(--vh-press)}
.vh-p-v .vh-p-li.is-fo{box-shadow:inset 0 0 0 2px var(--vh-fo)}
.vh-p-v .vh-p-li.dg,.vh-p-v .vh-p-li.dg .ico{color:var(--v4-danger)}
.vh-p-v .vh-p-li+.vh-p-li{border-top:1px solid var(--vh-hl)}
.vh-p-v .vh-p-li.arr{border:1px solid var(--vh-hl);background:var(--vh-sc);padding-left:2px}
.vh-p-v .vh-p-li.arr+.vh-p-li.arr{margin-top:6px}
.vh-p-v .vh-p-li.arr.lift{background:var(--vh-sf);border:1.5px solid var(--v4-t1);filter:drop-shadow(0 5px 8px rgba(0,0,0,.5))}
.vh-p-v.lt .vh-p-li.arr.lift{filter:drop-shadow(0 4px 7px rgba(0,0,0,.14))}
.vh-p-grip{width:28px;align-self:stretch;display:grid;place-items:center;color:var(--v4-t2);flex:none;cursor:grab}
.vh-p-cv{flex:none;border:1px solid var(--vh-hl);line-height:0;box-sizing:border-box;overflow:hidden}
.vh-p-cv svg{display:block}
.vh-p-badge{width:28px;height:28px;border:1px solid var(--vh-hl);display:grid;place-items:center;color:var(--v4-t2);flex:none;box-sizing:border-box}
.vh-p-card{border:1px solid var(--vh-hl);background:var(--vh-sf);padding:10px 11px 11px;display:flex;flex-direction:column;gap:3px;cursor:pointer}
.vh-p-card .k{display:flex;align-items:center;gap:7px;font-size:9.5px;color:var(--v4-t3)}
.vh-p-card b{font:400 13.5px/1.35 var(--fsr);color:var(--v4-t1);display:flex;align-items:center;gap:4px}
.vh-p-card b .vh-p-i{color:var(--v4-gold)}
.vh-p-card p{margin:0;font-size:11px;line-height:1.55;color:var(--v4-t2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vh-p-card.is-pr{box-shadow:inset 0 0 0 99px var(--vh-press)}
/* 라디오 줄(앱 RadioRow — 고름 = 앱 보라 2dp 테 + accentContainer, 모서리 0) */
.vh-p-v .vh-p-rr{display:flex;gap:6px;align-items:flex-start;padding:7px 8px;background:var(--vh-sf);cursor:pointer;transition:background-color .15s %EASE_S%,box-shadow .15s %EASE_S%}
.vh-p-v .vh-p-rr+.vh-p-rr{margin-top:5px}
.vh-p-v .vh-p-rr.on{box-shadow:inset 0 0 0 1.6px var(--vh-acc);background:var(--vh-accc)}
.vh-p-v .vh-p-rr .vh-p-rad{margin:2px 4px 0}
.vh-p-v .vh-p-rr .tx{flex:1;font-size:11px;color:var(--v4-t1);line-height:1.4}
.vh-p-v .vh-p-rr .tx b{display:block;font-weight:700}
.vh-p-v .vh-p-rr .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2)}
.vh-p-v .vh-p-rr .tx i+i{color:var(--v4-t3)}

/* ⑦ 패널(앱 그대로 — 반대 색 띠 · 지금 = 보라 막대 + bandSelection · 모서리 12dp) */
.vh-p-band{background:var(--vh-band);color:var(--vh-onband);padding:8px 0 10px;width:236px;box-sizing:border-box}
.vh-p-band .hd{padding:6px 14px 11px 19px}
.vh-p-band .hd b{display:block;font:400 15px/1.3 var(--fsr);color:var(--vh-onband)}
.vh-p-band .hd .gl{display:block;width:38px;height:1px;margin-top:6px;background:var(--vh-markb)}
.vh-p-v .vh-p-pi{position:relative;display:flex;align-items:center;gap:11px;margin:2px 8px;min-height:38px;padding:0 11px;border-radius:9.5px;cursor:pointer;
  font:600 12px/1.3 var(--fs);color:var(--vh-onband);transition:background-color .15s %EASE_S%}
.vh-p-v .vh-p-pi .vh-p-i{color:var(--vh-subb)}
.vh-p-v .vh-p-pi .tr{margin-left:auto;font-size:9.5px;color:var(--vh-onbandv)}
.vh-p-v .vh-p-pi.on{background:var(--vh-bsel);font-weight:700}
.vh-p-v .vh-p-pi.on .vh-p-i{color:var(--vh-accb)}
.vh-p-v .vh-p-pi.on::before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:2.4px;border-radius:2px;background:var(--vh-accb)}
.vh-p-v .vh-p-pi.is-pr{background:color-mix(in srgb,var(--vh-onband) 10%,transparent)}
.vh-p-v .vh-p-pi.is-fo{box-shadow:0 0 0 2px var(--vh-onband)}
.vh-p-band .sqs{display:flex;gap:6px;margin:0 13px 7px}
.vh-p-v .vh-p-sq{flex:1;height:32px;display:grid;place-items:center;border-radius:9.5px;background:color-mix(in srgb,var(--vh-onband) 4%,transparent);
  border:1px solid color-mix(in srgb,var(--vh-onband) 16%,transparent);color:var(--vh-onband);box-sizing:border-box;cursor:pointer;margin:3px 0}
.vh-p-v .vh-p-sq.gd{color:var(--v4-gold)}
.vh-p-band .sch{display:flex;align-items:center;gap:8px;margin:0 13px 8px;height:41px;padding:0 11px;border-radius:11px;border:1px solid color-mix(in srgb,var(--vh-onband) 22%,transparent);
  font-size:11px;color:var(--vh-onbandv)}
.vh-p-v .vh-p-sq.gd{color:var(--vh-markb)}

/* ⑧ 입력칸 · 찾기 칸 — 모서리 0, 이름은 테 위(앱 OutlinedTextField) */
.vh-p-in{position:relative;display:flex;align-items:center;min-height:42px;border:1px solid var(--vh-tap);padding:0 12px;font-size:11.5px;color:var(--v4-t1);box-sizing:border-box;
  transition:border-color .15s %EASE_S%,box-shadow .15s %EASE_S%}
.vh-p-in .lb{position:absolute;left:8px;top:-7px;padding:0 4px;font-size:9px;line-height:12px;color:var(--v4-t2);background:var(--vh-bg)}
.vh-p-sc .vh-p-in .lb,.v4-pn .vh-p-in .lb{background:var(--v4-pn)}
.vh-p-in .ph0{color:var(--v4-t3)}
.vh-p-in .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);margin-right:1px;vertical-align:-3px}
.vh-p-in.acc{border-color:var(--vh-acc);box-shadow:inset 0 0 0 1px var(--vh-acc)}
.vh-p-in.acc .lb{color:var(--vh-acc)}.vh-p-in.acc .cur{background:var(--vh-acc)}
.vh-p-in.ink{border-color:var(--v4-t1);box-shadow:inset 0 0 0 1px var(--v4-t1)}
.vh-p-in.ink .lb{color:var(--v4-t1)}
.vh-p-in.is-err{border-color:var(--v4-danger);box-shadow:inset 0 0 0 1px var(--v4-danger)}
.vh-p-in.is-err .lb{color:var(--v4-danger)}
.vh-p-in .mono{font-family:ui-monospace,Menlo,monospace;letter-spacing:.04em}
.vh-p-in input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--v4-t1);caret-color:var(--vh-acc);padding:0;height:40px}
.vh-p-in input::placeholder{color:var(--v4-t3)}
.vh-p-in.ink input,.vh-p-in.ink{caret-color:var(--v4-t1)}
.vh-p-sw.full{min-width:0}
.vh-p-sw.full>i{white-space:normal}
.vh-p-in:focus-within{border-color:var(--vh-acc);box-shadow:inset 0 0 0 1px var(--vh-acc)}
.vh-p-in:focus-within .lb{color:var(--vh-acc)}
.vh-p-help{font-size:9.5px;line-height:1.45;color:var(--v4-t2);margin:3px 2px 0}
.vh-p-help.err{color:var(--v4-danger)}
.vh-p-v .vh-p-sf{display:flex;align-items:center;gap:8px;height:44px;padding:0 2px 0 12px;background:var(--vh-sc);box-sizing:border-box;font-size:11.5px;color:var(--v4-t1);cursor:text}
.vh-p-v .vh-p-sf>.vh-p-i{color:var(--v4-t2)}
.vh-p-v .vh-p-sf .ph0{flex:1;color:var(--v4-t3)}
.vh-p-v .vh-p-sf .vl{flex:1}
.vh-p-v .vh-p-sf .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);vertical-align:-3px}
.vh-p-v .vh-p-sf input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--v4-t1);caret-color:var(--v4-t1);padding:0}
.vh-p-v .vh-p-sf input::placeholder{color:var(--v4-t3)}
.vh-p-v .vh-p-sf .vh-p-ib{color:var(--v4-t1)}
.vh-p-v .vh-p-dd{display:flex;align-items:center;min-height:46px;padding:0 6px 0 12px;background:var(--vh-sc);cursor:pointer}
.vh-p-v .vh-p-dd .tx{flex:1;font-size:12px;color:var(--v4-t1)}
.vh-p-v .vh-p-dd .tx small{display:block;font-size:9px;color:var(--v4-t2)}

/* ⑨ 스위치(앱 M3 기본 = 먹) · 체크(앱 보라) · 라디오(앱 보라 / RadioRow 안은 먹) */
.vh-p-v .vh-p-swc{position:relative;width:41px;height:25px;flex:none;cursor:pointer;box-sizing:border-box;border-radius:13px;border:1.5px solid var(--vh-tap);
  transition:background-color .15s %EASE_S%,border-color .15s %EASE_S%}
.vh-p-v .vh-p-swc::after{content:"";position:absolute;top:50%;left:5px;width:11px;height:11px;margin-top:-5.5px;border-radius:50%;background:var(--vh-tap);
  transition:left .15s %EASE_S%,width .15s %EASE_S%,height .15s %EASE_S%,margin .15s %EASE_S%,background-color .15s %EASE_S%}
.vh-p-v .vh-p-swc.on{background:var(--v4-t1);border-color:var(--v4-t1)}
.vh-p-v .vh-p-swc.on::after{left:19px;width:15px;height:15px;margin-top:-7.5px;background:var(--vh-bg)}
.vh-p-v .vh-p-swc.is-pr::after{width:17px;height:17px;margin-top:-8.5px}
.vh-p-v .vh-p-swc.on.is-pr::after{left:18px}
.vh-p-v .vh-p-swc.is-fo{box-shadow:0 0 0 2px var(--vh-bg),0 0 0 4px var(--vh-fo)}
.vh-p-v .vh-p-chk{width:14px;height:14px;border:1.5px solid var(--v4-t2);border-radius:2px;box-sizing:border-box;display:grid;place-items:center;flex:none;transition:background-color .15s %EASE_S%,border-color .15s %EASE_S%}
.vh-p-v .vh-p-chk svg{width:11px;height:11px;stroke:var(--vh-onacc);stroke-width:2;fill:none;stroke-linecap:round;stroke-dasharray:16;stroke-dashoffset:16;transition:stroke-dashoffset .15s %EASE_S%}
.vh-p-v .on>.vh-p-chk,.vh-p-v .vh-p-chk.on,.vh-p-v .on>.vh-p-ctl>.vh-p-chk{background:var(--vh-acc);border-color:var(--vh-acc)}
.vh-p-v .on>.vh-p-chk svg,.vh-p-v .vh-p-chk.on svg,.vh-p-v .on>.vh-p-ctl>.vh-p-chk svg{stroke-dashoffset:0}
.vh-p-v .vh-p-rad{width:16px;height:16px;border-radius:50%;border:1.5px solid var(--v4-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;transition:border-color .15s %EASE_S%}
.vh-p-v .vh-p-rad::after{content:"";width:7px;height:7px;border-radius:50%;background:var(--vh-acc);transform:scale(0);transition:transform .15s %EASE_S%}
.vh-p-v .on>.vh-p-rad,.vh-p-v .vh-p-rad.on,.vh-p-v .on>.vh-p-ctl>.vh-p-rad{border-color:var(--vh-acc)}
.vh-p-v .on>.vh-p-rad::after,.vh-p-v .vh-p-rad.on::after,.vh-p-v .on>.vh-p-ctl>.vh-p-rad::after{transform:scale(1)}
.vh-p-v .vh-p-rad.ink{--vh-acc:var(--v4-t1)}
.vh-p-ctl{width:38px;height:38px;display:grid;place-items:center;border-radius:50%;flex:none;cursor:pointer}
.vh-p-v .vh-p-ctl.is-pr{background:var(--vh-press)}
.vh-p-v .vh-p-ctl.is-fo{box-shadow:inset 0 0 0 2px var(--vh-fo)}
.vh-p-v .vh-p-set{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 2px;cursor:pointer}
.vh-p-v .vh-p-set .tx{flex:1;min-width:0;font-size:12px;color:var(--v4-t1);line-height:1.35}
.vh-p-v .vh-p-set .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2);margin-top:1px}

/* ⑩ 빈 화면 · 진행 · 큰 숫자 · ◆ */
.vh-p-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:6px 20px}
.vh-p-empty b{font:400 16px/1.35 var(--fsr);color:var(--v4-t1)}
.vh-p-empty p{margin:0;font-size:11px;line-height:1.6;color:var(--v4-t2)}
.vh-p-spin{width:30px;height:30px;flex:none;color:var(--v4-t1)}
.vh-p-spin svg{width:100%;height:100%;animation:vh-p-rot 1.33s linear infinite}
.vh-p-spin.st svg{animation:none}
@keyframes vh-p-rot{to{transform:rotate(360deg)}}
.vh-p-v .v4-num{font:200 34px/1 var(--fd);color:var(--v4-t1);font-variant-numeric:lining-nums}
.vh-p-ct{display:inline-grid;overflow:hidden;vertical-align:bottom;line-height:1}
.vh-p-ct>i{grid-area:1/1;font-style:normal}
.vh-p-ct>i.in{animation:vh-p-numin .3s %EASE_D% both}.vh-p-ct>i.out{animation:vh-p-numout .15s %EASE_A% both}
@keyframes vh-p-numin{from{transform:translateY(35%);opacity:0}}@keyframes vh-p-numout{to{opacity:0}}
.vh-p-v .v4-dia li{font-size:11px;color:var(--v4-t2)}
.vh-p-v .v4-dia li b{font-weight:400;color:var(--v4-t1)}
.vh-p-sum{display:flex;align-items:flex-end;gap:16px;padding:8px 2px 8px;border-bottom:1px solid var(--vh-hl)}
.vh-p-sum .k{font-size:9.5px;color:var(--v4-t2);display:block;margin-bottom:5px}
.vh-p-sum .v4-num{font-size:30px}
.vh-p-sl{font:600 10.5px/1.3 var(--fs);color:var(--v4-t2);padding:10px 0 4px}
.vh-p-hl{height:1px;background:var(--vh-hl)}
.vh-p-av{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font:400 12px/1 var(--fsr);color:var(--v4-t1);background:var(--vh-sc);box-shadow:0 0 0 1px var(--vh-hl);flex:none;transition:box-shadow .15s %EASE_S%}
.vh-p-av.ink{box-shadow:0 0 0 1.6px var(--v4-t1)}
.vh-p-av.on{box-shadow:0 0 0 2.4px var(--vh-bg),0 0 0 4px var(--vh-acc)}
.vh-p-meta{font-size:9.5px;color:var(--v4-t3)}
.vh-p-dot{width:6px;height:6px;border-radius:50%;background:var(--v4-gold);display:inline-block}

/* ⑪ 괘선 사이 알림(앱 스낵바 자리) — 괘선이 가운데에서 양쪽으로 300 표준(새 효과), 글은 150 뒤 투명도 150 */
.vh-p-v .v4-toast{background:var(--v4-solid);padding:4px 4px 4px 14px;min-height:44px;box-sizing:border-box}
.vh-p-v .v4-toast.static{position:relative;left:auto;right:auto;bottom:auto;z-index:0}
.vh-p-v .v4-toast b{font-size:11px;font-weight:400}
.vh-p-v .v4-toast .rl{background:linear-gradient(90deg,transparent,var(--v4-ln2) 14%,var(--v4-ln2) 86%,transparent)}
.vh-p-tgo .v4-toast .rl{animation:vh-p-rule .3s %EASE_S% both}
.vh-p-tgo .v4-toast .rl::after{animation:vh-p-fade .15s .2s both}
.vh-p-tgo .v4-toast b,.vh-p-tgo .v4-toast .vh-p-tb{animation:vh-p-fade .15s .15s both}
.vh-p-tgo .v4-toast{animation:vh-p-fade .15s both}
@keyframes vh-p-rule{from{transform:scaleX(0)}}
@keyframes vh-p-fade{from{opacity:0}}
.vh-p-v .v4-toast.off{opacity:0;transition:opacity .15s linear}

/* ── 휴대폰 안: 메뉴 · 시트 · 확인 창 ── */
.vh-p-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:2px 12px 0;overflow:hidden}
.vh-p-pr{display:flex;align-items:center;gap:11px;min-height:62px;padding:6px 0;border-bottom:1px solid var(--vh-hl)}
.vh-p-pr .tx{flex:1;min-width:0}
.vh-p-pr .tx b{display:block;font:400 13px/1.3 var(--fsr);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-p-pr .tx i{display:block;font-style:normal;font-size:9.5px;line-height:1.4;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vh-p-pr .tx i+i{color:var(--v4-t3)}
.vh-p-v .v4-pn{border-color:var(--vh-ol)}
.vh-p-mn{width:184px;padding:4px 0;box-shadow:0 10px 24px rgba(0,0,0,.5);transform-origin:top left}
.ph.lt .vh-p-mn{box-shadow:0 8px 20px rgba(0,0,0,.14)}
.vh-p-v .vh-p-mn .vh-p-li{min-height:38px;padding:0 12px;border:0}
.vh-p-v .vh-p-mn .vh-p-li .tx{font:400 11.5px/1.3 var(--fs)}
.vh-p-live .vh-p-mn{display:none}
.vh-p-live .vh-p-mn.on{display:block}
.vh-p-live .vh-p-mn.on.anim{animation:vh-p-mnin .15s %EASE_S%}
@keyframes vh-p-mnin{from{opacity:0;transform:scale(.92)}}
.vh-p-v .v4-pn.v4-sheet{padding:8px 18px 18px}
.vh-p-shh{font:400 16px/1.3 var(--fsr);color:var(--v4-t1);margin:2px 0 18px}
.vh-p-dlg{top:50%;transform:translateY(-50%)}
.vh-p-dlg .v4-band{font-size:15px;line-height:1.55;background-size:100% 72%}
.vh-p-pchip{display:flex;align-items:center;gap:9px;margin-top:12px}
.vh-p-pchip b{font:400 12.5px var(--fsr)}
/* 시트 오름 450 강조 감속 / 내림 300 강조 가속 · 확인 창 300 / 150 · 덮개 200 / 150(Backdrop.kt) */
.vh-p-shgo .v4-sheet{animation:vh-p-rise .45s %EASE_D% both}
.vh-p-shgo .v4-dim{animation:vh-p-fade .2s linear both}
.vh-p-shout .v4-sheet{animation:vh-p-sink .3s %EASE_A% both}
.vh-p-shout .v4-dim{animation:vh-p-fade .15s linear reverse both}
@keyframes vh-p-rise{from{transform:translateY(100%)}}
@keyframes vh-p-sink{to{transform:translateY(100%)}}
.vh-p-dgo .vh-p-dlg{animation:vh-p-dlgin .3s %EASE_D% both}
.vh-p-dgo .v4-dim{animation:vh-p-fade .2s linear both}
.vh-p-dout .vh-p-dlg{animation:vh-p-dlgout .15s %EASE_A% both}
.vh-p-dout .v4-dim{animation:vh-p-fade .15s linear reverse both}
@keyframes vh-p-dlgin{from{opacity:0;transform:translateY(-50%) scale(.94)}}
@keyframes vh-p-dlgout{to{opacity:0;transform:translateY(-50%) scale(.98)}}
/* 확인 창 제목 붓질 띠 — 창이 선 뒤 왼→오로 그어짐 300 표준(새 효과) */
.vh-p-dgo .vh-p-dlg .v4-band{animation:vh-p-band .3s .15s %EASE_S% both}
@keyframes vh-p-band{from{background-size:0% 72%}}
.vh-p-mvv{position:absolute;left:12px;bottom:12px;right:12px;font:400 9px/1.4 var(--fs);color:var(--v4-t3);z-index:7}

/* 동작 줄이기 — 작은 움직임은 즉시, 시트 · 확인 창은 투명도 150 */
.vh-p-rm .vh-p-tgo .v4-toast .rl,.vh-p-rm .vh-p-tgo .v4-toast .rl::after,.vh-p-rm .vh-p-tgo .v4-toast b,.vh-p-rm .vh-p-tgo .v4-toast .vh-p-tb,
.vh-p-rm .vh-p-live .vh-p-mn.on.anim,.vh-p-rm .vh-p-ct>i,.vh-p-rm .vh-p-drgo svg.vh-p-dr path,.vh-p-rm .vh-p-dgo .vh-p-dlg .v4-band,.vh-p-rm .vh-p-rip{animation:none!important}
.vh-p-rm .vh-p-rip{display:none}
.vh-p-rm .vh-p-shgo .v4-sheet,.vh-p-rm .vh-p-dgo .vh-p-dlg{animation:vh-p-fade .15s linear both!important}
.vh-p-rm .vh-p-shout .v4-sheet,.vh-p-rm .vh-p-dout .vh-p-dlg{animation:vh-p-fade .15s linear reverse both!important}
.vh-p-rm .vh-p-v *,.vh-p-rm .vh-p-v *::before,.vh-p-rm .vh-p-v *::after{transition-duration:1ms!important}
.vh-p-rm .vh-p-spin svg{animation:none}
@media (prefers-reduced-motion:reduce){
  .vh-p-tgo .v4-toast .rl,.vh-p-tgo .v4-toast .rl::after,.vh-p-live .vh-p-mn.on.anim,.vh-p-ct>i,.vh-p-drgo svg.vh-p-dr path,.vh-p-dgo .vh-p-dlg .v4-band{animation:none!important}
  .vh-p-rip{display:none}
  .vh-p-shgo .v4-sheet,.vh-p-dgo .vh-p-dlg{animation:vh-p-fade .15s linear both!important}
  .vh-p-shout .v4-sheet,.vh-p-dout .vh-p-dlg{animation:vh-p-fade .15s linear reverse both!important}
  .vh-p-v *,.vh-p-v *::before,.vh-p-v *::after{transition-duration:1ms!important}
  .vh-p-spin svg{animation:none}
}
body.rm .vh-p-tgo .v4-toast .rl,body.rm .vh-p-live .vh-p-mn.on.anim,body.rm .vh-p-ct>i,body.rm .vh-p-spin svg,body.rm .vh-p-drgo svg.vh-p-dr path,body.rm .vh-p-dgo .vh-p-dlg .v4-band{animation:none!important}
body.rm .vh-p-rip{display:none}

/* 미리보기 조작 줄(페이지 쪽) */
.vh-p-ctlbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:12.5px;margin:4px 0 0}
.vh-p-ctlbar button{font:inherit;font-size:12px;border:1px solid var(--ln);background:transparent;color:var(--ink);border-radius:14px;padding:3px 12px;cursor:pointer}
.vh-p-ctlbar label{display:flex;gap:6px;align-items:center;color:var(--ink2)}

/* ═════ 아이콘 구역 ═════ */
.vh-p-icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:1px;background:#3a3a3a;border:1px solid #3a3a3a}
.vh-p-icg.lt{background:#d9d9d9;border-color:#d9d9d9}
.vh-p-icc{display:flex;flex-direction:column;align-items:center;gap:5px;padding:14px 6px 9px;text-align:center;background:#111111;color:var(--v4-t1);cursor:pointer}
.vh-p-icg.lt .vh-p-icc{background:#F9F9F9}
.vh-p-icc b{font:500 10.5px/1.3 var(--fs);color:var(--v4-t1)}
.vh-p-icc code{font:400 9px/1.2 ui-monospace,Menlo,monospace;color:var(--v4-t3);background:none;padding:0;word-break:break-all}
.vh-p-icc .gd{color:var(--v4-gold)}.vh-p-icc .ac{color:var(--vh-acc)}
.vh-p-icc .vh-p-i path{stroke-dasharray:none}
.vh-p-icc.go .vh-p-i path:not([fill]){stroke-dasharray:1;animation:vh-p-draw .3s %EASE_D% both}
.vh-p-szr{display:grid;grid-template-columns:86px repeat(8,1fr);gap:10px 6px;align-items:center;justify-items:center;padding:14px 16px;background:#111111}
.vh-p-szr.lt{background:#F9F9F9}
.vh-p-szr>.vh-p-rh{justify-self:start;font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3)}
.vh-p-szr .vh-p-i{color:var(--v4-t1)}
.vh-p-kl{display:flex;gap:24px;align-items:flex-start;flex-wrap:wrap;padding:16px;background:#111111}
.vh-p-kl>div{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:10px;color:var(--v4-t3);max-width:110px;text-align:center}

/* ═════ 토큰 구역 ═════ */
table.vh-p-tk{border-collapse:collapse;width:100%;font-size:12px;line-height:1.45}
table.vh-p-tk th,table.vh-p-tk td{border-top:1px solid var(--ln);padding:6px 10px 6px 0;text-align:left;vertical-align:middle}
table.vh-p-tk th{font-size:11px;color:var(--ink2);font-weight:600}
table.vh-p-tk td.smp{background:#111111;color:#eeeeee;padding:8px 12px;min-width:240px}
table.vh-p-tk code{font-size:.9em}
.vh-p-spx{display:block;height:10px;background:#606060}
.vh-p-rd{display:block;width:46px;height:28px;border:1px solid #8c8c8c;box-sizing:border-box}
.vh-p-sw2{display:inline-block;width:16px;height:16px;vertical-align:-3px;margin-right:6px;box-shadow:inset 0 0 0 1px rgba(127,127,127,.4)}
.vh-p-tl{position:relative;height:16px;min-width:300px;background:color-mix(in srgb,var(--ink) 6%,transparent)}
.vh-p-tl>i{position:absolute;top:3px;bottom:3px;left:0;background:color-mix(in srgb,var(--ink) 45%,transparent)}
.vh-p-tl>i.nw{background:repeating-linear-gradient(90deg,color-mix(in srgb,var(--ink) 45%,transparent) 0 4px,transparent 4px 6px)}
.vh-p-tl>b{position:absolute;top:0;bottom:0;width:2px;background:#B3261E}
.vh-p-tl>s{position:absolute;top:0;bottom:0;width:1px;background:color-mix(in srgb,var(--ink) 30%,transparent)}
""".replace("%BAND_L%", BAND_L).replace("%EASE_D%", EASE_D).replace("%EASE_A%", EASE_A).replace("%EASE_S%", EASE_S)


# ═════════════════════════════ 조각 함수 ═════════════════════════════
def pb(label, kind="", icon=None, st="", cls="", attrs=""):
    """육각 알약. kind: pr(주) · ""(보조) · dg(위험). st: is-pr · is-fo · is-off."""
    i = vi(icon, 15) if icon else ""
    fo = "is-fo" in st
    st = st.replace("is-fo", "").strip()
    c = " ".join(x for x in ("v4-pill", kind, st, cls) if x)
    b = f'<button class="{c}" {attrs}><span>{i}{label}</span></button>'
    return fo_wrap(b) if fo else b


def fo_wrap(html):
    """포커스 고리 — 육각을 따라 바깥 2dp 1단 글색 + 2dp 띄움(주 알약도 보이게)."""
    return f'<span class="vh-p-fr"><span>{html}</span></span>'


def ib(icon, st="", label="", cls="", attrs=""):
    c = " ".join(x for x in ("vh-p-ib", st, cls) if x)
    return f'<button class="{c}" aria-label="{label}" {attrs}>{vi(icon, 19)}</button>'


def tb(label, st="", cls="", chev=False, attrs=""):
    c = " ".join(x for x in ("vh-p-tb", st, cls) if x)
    return f'<button class="{c}" {attrs}>{label}{vi("chev", 14) if chev else ""}</button>'


def save(state, attrs=""):
    ic_, lb, c = {"ok": ("cloud", "저장됨", ""), "ing": ("sync", "저장 중", ""), "err": ("error", "저장 실패", " is-err")}[state]
    dr = state == "ok"
    return f'<span class="vh-p-save{c}" {attrs}>{vi(ic_, 13, "vh-p-dr" if dr else "", draw=dr)}<span>{lb}</span></span>'


def tbar(title, small="", lead="menu", right="", lead_st=""):
    """위 막대 — 2단 머리(키트 v4-top 그대로) + H 아이콘."""
    ld = f'<span class="ld vh-p-tap {lead_st}" role="button" tabindex="0">{vi(lead, 19)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    return f'<div class="v4-top">{ld}<span class="tt">{sm}<b>{title}</b></span><span class="vh-p-rt">{right}</span></div>'


def sw(inner, label, full=False):
    return f'<div class="vh-p-sw{" full" if full else ""}">{inner}<i>{label}</i></div>'


def spec(rows):
    h = "<tr><th>항목</th><th>값 (dp · sp · ms)</th><th>300 틀 (px)</th><th>색 · 토큰 (어둡게 / 밝게)</th><th>앱 파일:줄</th></tr>"
    return '<table class="vh-p-spec">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


def plate(title, body, rows=None, desc="", moves="", w=1060, live=True, cls=""):
    """같은 body 함수를 어둡게 · 밝게 두 번 찍는다. moves = 「누르면 무엇이 움직이나」 한 줄."""
    lv = " vh-p-live" if live else ""
    sp = spec(rows) if rows else ""
    mv = f'<p class="vh-p-mvl"><b>누르면</b>{moves}</p>' if moves else ""
    return (f'<figure class="vh-p-fig{lv} {cls}" style="width:{w}px;max-width:100%"><div class="vh-p-pl">'
            f'<div class="vh-p-hf vh-p-dk v4-v vh-p-v"><span class="vh-p-md">어둡게 · 먹 #111111</span>{body(True)}</div>'
            f'<div class="vh-p-hf vh-p-lt v4-v lt vh-p-v"><span class="vh-p-md">밝게 · #F9F9F9</span>{body(False)}</div></div>'
            f'<figcaption class="vh-p-cap"><b>{title}</b>{f"<span>{desc}</span>" if desc else ""}{mv}{sp}</figcaption></figure>')


def grid(cols, rows):
    h = '<span></span>' + "".join(f'<span class="vh-p-ch">{x}</span>' for x in cols)
    b = "".join(f'<span class="vh-p-rh">{r}</span>' + "".join(f'<span class="vh-p-c">{x}</span>' for x in xs) for r, xs in rows)
    return f'<div class="vh-p-grid" style="--c:{len(cols)}">{h}{b}</div>'


def cover(k, w=30, h=40):
    return f'<span class="vh-p-cv" style="width:{w + 2}px;height:{h + 2}px">{art(k, w, h)}</span>'


def NA(t="앱에 없음"):
    return f'<span class="vh-p-na">{t}</span>'


CHK = '<svg viewBox="0 0 12 12"><path d="M2 6.3l2.6 2.6L10 3.4"/></svg>'


def star_btn(on, live=True):
    """즐겨찾기 별 단추 — 켬 = 앱 금 · 켜질 때 별 테가 그어지고 면이 차오름(300 강조 감속)."""
    body = (f'<svg class="vh-p-i vh-p-dr" aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{_sw(24)}" stroke-linecap="round" stroke-linejoin="miter"><path pathLength="1" d="{STAR}"/>'
            f'<path class="fl" d="{STAR}" fill="currentColor" stroke="none" style="{"" if on else "opacity:0"}"/></svg>')
    a = ' data-vh-star' if live else ""
    return (f'<button class="vh-p-ib vh-p-tap{" gd" if on else ""}" aria-pressed="{str(on).lower()}" '
            f'aria-label="{"즐겨찾기 해제" if on else "즐겨찾기에 추가"}"{a}>{body}</button>')


# ═════════════════════════════ 컴포넌트 판 ═════════════════════════════
def p_topbar():
    def b(dark):
        return ('<div class="vh-p-stack" style="gap:2px">'
                + '<div class="vh-p-sub">즐겨찾기 — ≡ + 2단 머리(위 줄 = 앱 부제 「즐겨찾기한 프로젝트 2」를 제목 위로)</div>'
                + tbar("즐겨찾기", "즐겨찾기한 프로젝트 2")
                + '<div class="vh-p-sub" style="margin-top:12px">원고 장 — 위 줄 = 앱 부제 「원고」 · 저장 상태 셋(오른쪽 끝, 「저장됨」을 누르면 저장 중 → 저장됨)</div>'
                + tbar("연회 다음 날", "원고", "back", save("ok", "data-vh-save role=button tabindex=0"))
                + tbar("연회 다음 날", "원고", "back", save("ing"), lead_st="is-pr")
                + tbar("연회 다음 날", "원고", "back", save("err"))
                + '<div class="vh-p-sub" style="margin-top:12px">하위 화면 — ← (앞 칸 포커스) · 위 줄 = 상위 화면 이름</div>'
                + tbar("화면 효과", "설정", "back", "", lead_st="is-fo")
                + '</div>')
    rows = [
        ("높이", "64dp", px(64), "바탕 = 화면 바탕(surfaceMap topBar = surface)", "Components.kt:133"),
        ("앞 칸 ≡ · ←", "48dp 칸 · 그림 24dp", f"{px(48)} · {px(24)}", "<code>--v4-t1</code> #eeeeee / #202020", "Components.kt:148–155"),
        ("앞 칸 뒤 세로 괘선", "1dp × 28dp", "1 · 22", "hairline #3a3a3a / #d9d9d9", "키트 v4-top"),
        ("2단 머리 위 줄", "11.5sp 명조 400 · 자간 .06em", "9", "3단 글 #9a9aa3 / #6b6b6b — 앱 부제(제목 아래 → 위로) · 상위 화면 이름만", "Components.kt:140 · Editor.kt:620–621"),
        ("2단 머리 아래 줄", "19sp 명조 400 · 한 줄 말줄임", "15", "1단 글", "Components.kt:139 titleLarge(앱 20sp Bold)"),
        ("저장 상태", "그림 16dp + 4dp + 11.5sp 고딕 500", "13 · 9", "2단 글 · 실패 = error #F2B8B5 / #B3261E", "Components.kt:312–323"),
        ("눌림 · 포커스", "M3 물결(상태층 10%) · 바깥 2dp 1단 글색 고리", "38 · 2", "<code>--vh-press</code> · <code>--vh-fo</code>", "앱 M3 기본 · 고리는 H가 정한 값"),
    ]
    return plate("① 위 막대 · 저장 상태 — 앱 CvTopBar · SaveStatus", b, rows,
                 "자리 · 순서 · 글은 앱 그대로. 바뀐 것은 2단 머리(게임 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 5곳)와 앞 칸 뒤 세로 괘선뿐. "
                 "앱 부제(「즐겨찾기한 프로젝트 2」 · 장 화면의 「원고」)는 제목 아래 → 위 줄로 올라가고(자리 바뀜), 부제 없는 하위 화면은 상위 화면 이름(앱에 있는 글)만 올린다. 「저장 중」 그림은 돌리지 않는다(앱 그대로).",
                 "≡ = 패널이 왼쪽에서 들어옴 300 강조 감속 · 나갈 때 200 강조 가속(Root.kt:371–372) + 덮개 200/150(Backdrop.kt:60–61). "
                 "← = 지금 화면이 1/8 밀려나며 200 강조 가속으로 사라지고 앞 화면이 300 나타남(Root.kt:412–413). "
                 "저장이 끝나면 원고에서는 앱 「저장」 순간 900ms(은 방울, 기다림 0 — 계속 쓸 수 있음). 이 판의 작은 움직임은 「저장됨」 ✓가 300ms 그어지는 것 하나(새 효과).", w=900)


def p_buttons():
    def b(dark):
        kinds = [("만들기", "pr"), ("취소", ""), ("영구 삭제", "dg")]
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림"), ("is-fo", "포커스"), ("is-off", "끔")):
            rows.append((nm, [pb(l, k, st=st) for l, k in kinds]))
        rows.append(("그림 포함", [pb("이어 쓰기", "pr", icon="manus"), pb("파일 열기", icon="fileopen"), pb("삭제", "dg", icon="delete_f")]))
        rows.append(("눌러 보기", [pb("만들기", "pr", cls="vh-p-press"), pb("취소", cls="vh-p-press"), pb("영구 삭제", "dg", cls="vh-p-press")]))
        rows.append(("불러오는 중", [NA(), NA(), NA()]))
        return grid(["주 · 아이보리(밝게 먹)", "보조 · 먹 + 무채 테", "위험 · 먹 + 붉은 글"], rows)
    rows = [
        ("높이 · 누르는 칸", "48dp", px(48), "—", "Library.kt:523–524 heightIn 48"),
        ("양 끝 꼭짓점", "가로 14dp × 높이 절반 깎음(육각 GenericShape)", "11", "앱 둥근 알약 → 육각", "키트 v4-pill"),
        ("테", "1dp · 포커스 2dp", "1 · 2", "주 = 면 색 · 보조/위험 = 누르는 칸 테 #8c8c8c / #7a7a7a(3:1) · 포커스 1단 글색", "브리프 4"),
        ("글", "15sp 명조 400 · 좌우 30dp", "12 · 24", "주 #202020 on #F4F1EA · 밝게 #F4F1EA on #202020", "앱 labelLarge(고딕 SemiBold) → 명조 400"),
        ("안쪽 마름모 점", "5dp, 끝에서 14dp · 눌림 때 안쪽으로 2dp", "4 · 11 · 1.6", "주 rgba(32,32,32,.42) / 보조 rgba(238,238,238,.45)", "게임 알약"),
        ("눌림", "상태층 10% + 마름모 2dp 모임 · 150ms 표준", "—", "cubic-bezier(.2,0,0,1)", "CvMotion.Short · Standard"),
        ("끔", "0.38 · 마름모 숨김", "—", "M3 disabled", "NewDocSheet.kt:326 enabled = canCreate"),
        ("불러오는 중", NA(), "—", "앱 단추에는 불러오는 중 상태가 없음 — 그리지 않음", "—"),
    ]
    return plate("② 육각 알약 — 주 · 보조 · 위험 (앱 Button · OutlinedButton · 확인 창 TextButton)", b, rows,
                 "주 = 아이보리(뽑기 · 관찰 「Record Evidence」), 보조 = 먹 + 가는 테(확인 창 「Cancel」), 위험 = 보조 모양 + 붉은 글(게임도 위험을 면 색으로 칠하지 않음). "
                 "확인 창의 「취소」 · 「영구 삭제」 자리 · 순서는 앱 그대로 오른쪽 아래.",
                 "누르는 동안 상태층 10% + 양 끝 마름모 점이 안쪽으로 2dp 모임(150 표준, 새 효과), 떼면 150으로 돌아옴. "
                 "「만들기」 → 시트 내림 300 강조 가속, 「영구 삭제」 → 창 사라짐 150 강조 가속 — 되돌릴 수 없는 일에는 큰 효과를 붙이지 않는다. 「눌러 보기」 줄을 길게 눌러 보기.", w=1060)


def p_iconbtn():
    def b(dark):
        s = '<span class="vh-p-meta">—</span>'
        g = grid(["더 보기 ⋮", "즐겨찾기", "닫기(바늘 ✕)", "보내기(앱 보라 원)"], [
            ("기본", [ib("more", label="메뉴", cls="vh-p-tap"), star_btn(False, False), ib("close", label="닫기", cls="t1 vh-p-tap"),
                     f'<span class="vh-p-send vh-p-tap">{vi("send_f", 17)}</span>']),
            ("눌림", [ib("more", "is-pr"), ib("star_o", "is-pr"), ib("close", "is-pr", cls="t1"), f'<span class="vh-p-send is-pr">{vi("send_f", 17)}</span>']),
            ("켬(눌러 보기)", [s, star_btn(True), s, s]),
            ("포커스", [ib("more", "is-fo"), ib("star_o", "is-fo"), ib("close", "is-fo", cls="t1"), f'<span class="vh-p-send is-fo">{vi("send_f", 17)}</span>']),
            ("끔", [ib("more", "is-off"), ib("star_o", "is-off"), ib("close", "is-off", cls="t1"), f'<span class="vh-p-send is-off">{vi("send_f", 17)}</span>']),
        ])
        tbs = ('<div class="vh-p-sub" style="margin-top:14px">글 단추 — 「보관 1 ›」(책장 머리) · 「되돌리기」(알림 동작 = 앱 보라)</div><div class="vh-p-rowx">'
               + sw(tb("보관 1", cls="sub vh-p-tap", chev=True), "기본") + sw(tb("보관 1", "is-pr", cls="sub", chev=True), "눌림")
               + sw(tb("보관 1", "is-fo", cls="sub", chev=True), "포커스") + sw(tb("되돌리기", cls="acc vh-p-tap"), "알림 동작") + '</div>')
        return g + tbs
    rows = [
        ("누르는 칸", "48dp 원", px(48), "—", "M3 IconButton"),
        ("그림", "24dp · 선 1.4", px(24), "2단 글 · ✕만 1단 글", "—"),
        ("즐겨찾기 됨", "찬 별", "—", "앱 금 <code>mark</code> #C2AE98 / #76685A", "Library.kt:461–462 · LibraryLists.kt:166–167"),
        ("보내기", "48dp 찬 원 · 끔 = surfaceContainer + 2단 글", px(48), "앱 보라 #C4B8F4 / #4B3AA6 · 그림 onAccent · 끔 #222222 / #f0f0f0", "Composer.kt:215–224"),
        ("글 단추", "48dp 높이 · 13sp 고딕 · 끝 › 16dp", "38 · 11 · 13", "2단 글 · 알림 동작 = 앱 보라", "LibraryShelf.kt:123–140 · Common.kt:63"),
        ("별 켬", "별 테 그어짐 + 면 차오름 300 강조 감속 · 끔은 즉시", "—", "금", "새 효과"),
    ]
    return plate("③ 아이콘 단추 · 글 단추 · 보내기 — 앱 IconButton · FilledIconButton · TextButton", b, rows,
                 "게임 아이콘 줄처럼 테 없는 가는 선 그림. 보라는 앱이 보라를 쓴 보내기 · 알림 동작에만, 금은 즐겨찾기 별에만.",
                 "모든 단추 = 누른 자리에서 물결 300(앱 M3). 별 켬 = 별 테가 읽는 차례로 그어지고 금 면이 차오름 300 강조 감속(새 효과), 끔 = 즉시. "
                 "보내기 → 원고에 새 블록 = 잉크 한 방울 번짐 300(큰 효과 — 원고 화면 구역). 화자가 바뀌면 앱 화자 고리 900(Composer.kt:244). 별을 눌러 보기.", w=880)


def p_fab():
    def b(dark):
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림"), ("is-fo", "포커스")):
            w = fo_wrap if st == "is-fo" else (lambda h: h)
            st = "" if st == "is-fo" else st
            rows.append((nm, [
                w(f'<button class="v4-pill vh-p-fab sq {st}" aria-label="새 문서"><span>{vi("add", 19)}</span></button>'),
                w(f'<button class="v4-pill vh-p-fab {st}"><span>{vi("add", 17)}새 문서</span></button>'),
                w(f'<button class="v4-pill pr vh-p-fab {st}"><span>{vi("add", 17)}새 프로젝트</span></button>')]))
        rows.append(("눌러 보기", [
            f'<button class="v4-pill vh-p-fab sq vh-p-press" aria-label="새 문서"><span>{vi("add", 19)}</span></button>',
            f'<button class="v4-pill vh-p-fab vh-p-press"><span>{vi("add", 17)}새 문서</span></button>',
            f'<button class="v4-pill pr vh-p-fab vh-p-press"><span>{vi("add", 17)}새 프로젝트</span></button>']))
        return grid(["CvFab · 그림만", "CvFab · 글 포함", "InkFab · 서재 주 동작"], rows)
    rows = [
        ("크기", "56dp(그림만 56 × 56 · 글 포함 높이 56)", px(56), "—", "M3 FAB 56"),
        ("꼭짓점", "가로 14dp × 높이 절반 깎음", "11", "앱 모서리 16 · 18dp → 육각", "Components.kt:165 · LibraryShelf.kt:421"),
        ("면", "CvFab = surface + 무채 테(보조) · InkFab = 아이보리(주)", "—", "#191919 / #fcfcfc + #8c8c8c / #7a7a7a · 주 #F4F1EA / #202020", "Components.kt:163–168"),
        ("그림자", "아래 3dp · 흐림 5dp — 떠 있는 것만", "y3 · 5", "rgba(0,0,0,.5) / rgba(0,0,0,.16)", "Components.kt:167 elevation 2/3dp"),
        ("자리", "오른쪽 아래 16dp", "13", "앱 그대로 — 화면마다 하나", "Components.kt:158 주석"),
    ]
    return plate("④ 떠 있는 단추 — 앱 CvFab(흰 면 + 테) · InkFab(먹 채움)", b, rows,
                 "앱이 「먹 채움은 화면의 주 동작에 양보한다」(Components.kt:163)로 나눈 두 단계를 그대로: 「새 문서」 = 보조, 서재의 「새 프로젝트」만 주.",
                 "누름 = 알약과 같음(상태층 + 마름모 2dp, 150). 「새 프로젝트」 · 「새 문서」 → 시트가 450 강조 감속으로 오르고, 서재 · 개요에서는 그 밑에서 수은 막이 차오름 450(큰 효과 — 서재 · 개요 화면 구역). "
                 "단추 자체는 사라지거나 모양이 바뀌지 않는다(앱 그대로).", w=1000)


def p_chips():
    def b(dark):
        def chip(lbl, n, icon=None, on=False, st="", live=True):
            i = vi(icon, 14) if icon else ""
            c = " ".join(x for x in ("vh-p-chip", "on" if on else "", st, "vh-p-tap" if live else "") if x)
            a = " data-vh-chip" if live else ""
            return f'<button class="{c}"{a} aria-pressed="{str(on).lower()}"><span>{i}{lbl} <s>{n}</s></span></button>'
        live = ('<div class="vh-p-sub">위키 분류(눌러 보기) — 줄은 가로로 넘어감(앱 LazyRow)</div><div class="vh-p-chips" data-vh-chips>'
                + chip("전체", 12, on=True) + chip("인물", 4, "person") + chip("국가", 2, "flag") + chip("세력", 1, "shield") + chip("장소", 3, "place") + '</div>')
        sts = ('<div class="vh-p-rowx" style="gap:8px;margin-top:4px">'
               + sw(chip("인물", 4, "person", live=False), "기본") + sw(chip("인물", 4, "person", on=True, live=False), "고름")
               + sw(chip("인물", 4, "person", st="is-pr", live=False), "눌림") + sw(chip("인물", 4, "person", st="is-fo", live=False), "포커스")
               + sw(NA(), "끔") + '</div>')
        kinds = ["장", "인물", "국가", "세력", "장소", "용어", "사건"]
        kd = ('<div class="vh-p-sub" style="margin-top:12px">「새 문서」 종류 칸(눌러 보기) — 고른 면 한 장이 옮겨 감 · 칸 높이 앱 40dp(31px)</div>'
              '<div class="vh-p-kind" data-vh-slide><i class="vh-p-thumb"></i>'
              + "".join(f'<button class="vh-p-tap{" on" if i == 1 else ""}">{k}</button>' for i, k in enumerate(kinds)) + '</div>'
              '<div class="vh-p-rowx" style="gap:10px;margin-top:6px">'
              + sw('<div class="vh-p-kind" style="width:110px"><i class="vh-p-thumb" style="width:52px"></i><button class="on">인물</button><button class="is-pr">국가</button></div>', "고름 · 눌림")
              + sw('<div class="vh-p-kind" style="width:110px"><i class="vh-p-thumb" style="width:52px"></i><button class="on">인물</button><button class="is-fo">국가</button></div>', "포커스") + '</div>')
        return '<div class="vh-p-stack" style="gap:4px">' + live + sts + kd + '</div>'
    rows = [
        ("칩", "높이 32dp(누르는 칸 48) · 사이 6dp · 그림 18dp · 모서리 0(앱 8)", "25 · 38 · 5 · 14", "안 고른 테 = 누르는 칸 테 #8c8c8c / #7a7a7a(3:1 — 앱 M3 기본 테 자리)", "WikiListScreen.kt:123–137"),
        ("칩 고름", "라일락 옅은 면 + 라일락 1dp 테 · 글 · 그림 라일락(굵기는 그대로)", "1", "subtle #BDB6CF / #6E6491 · subtleContainer #24212E / #EFECF6(앱 그대로)", "wiki AccentColors.kt:41–61"),
        ("칩 글 · 개수", "13sp 고딕 500 · 개수 3단 글", "10.5", "2단 → 고름 라일락 · 개수 #9a9aa3 / #6b6b6b → 고름 라일락", "WikiListScreen.kt:127 · 134 「전체 12」 · 「인물 4」"),
        ("종류 칸", "칸 40dp(48 아래 — 앱 그대로) · 홈 3dp · 사이 2dp · 13sp 600", "31 · 2 · 10", "홈 surfaceContainerHigh(= surfaceContainer, Theme.kt:129 · 140) · 고른 칸 surface + outline 1dp #606060 / #bbbbbb · 글 1단 / 2단", "NewDocSheet.kt:364–385"),
        ("고른 면 옮김", "300ms 강조 감속(새 움직임 — 앱은 바로 바뀜)", "—", "cubic-bezier(.05,.7,.1,1)", "CvMotion.Medium"),
        ("칩 고름 바뀜", "면 · 글 150ms 표준", "—", "—", "CvMotion.Short"),
        ("끔", NA(), "—", "분류 칩 · 종류 칸은 끄지 않음", "—"),
    ]
    return plate("⑤ 칩 · 종류 칸 — 앱 FilterChip(위키 분류 · 관계 이름 제안) · 「새 문서」 KindCapsule", b, rows,
                 "고름 색은 앱 코드 그대로: 위키 칩 = 라일락 subtle 면 · 테 · 글, 종류 칸 = surface + outline 테(색 없음). 금 테 · 보라 없음. H가 바꾼 것은 모서리 0과 안 고른 칩 테(3:1)뿐. "
                 "글 · 개수 · 순서 · 가로 넘김은 앱 그대로.",
                 "칩 = 물결 300 + 면 · 글 굵기 150 표준, 아래 문서 목록은 바로 바뀜(앱 그대로 — 행이 차례로 놓이는 효과를 더하지 않는다). "
                 "종류 칸 = 고른 면 한 장이 새 칸으로 미끄러져 감 300 강조 감속(새 움직임). 이름 칸의 자리 표시 글(「인물 이름」)은 바로 바뀜.", w=1060)


def p_seg():
    def b(dark):
        return ('<div class="vh-p-stack" style="gap:6px">'
                '<div class="vh-p-sub">설정 「밝기」(눌러 보기)</div>'
                '<div class="vh-p-seg" data-vh-slide role="tablist"><i class="vh-p-thumb"></i><button class="vh-p-tap">시스템</button><button class="vh-p-tap on">라이트</button><button class="vh-p-tap">다크</button></div>'
                '<div class="vh-p-sub">원고 입력 방식 — 눌림 · 포커스</div>'
                '<div class="vh-p-seg" data-vh-slide><i class="vh-p-thumb"></i><button class="on">대사</button><button class="is-pr">지침</button><button class="is-fo">장면</button></div>'
                '<div class="vh-p-sub">끔 — 서리유리 세기(서리유리를 고를 때만 켜짐)</div>'
                '<div class="vh-p-seg is-off" data-vh-slide><i class="vh-p-thumb"></i><button>강하게</button><button class="on">적당히</button><button>약하게</button></div></div>')
    rows = [
        ("칸 · 홈", "칸 42dp + 홈 3dp = 48dp", f"{px(42)} · 바깥 38", "홈 surfaceContainer #222222 / #f0f0f0", "Segmented.kt:45 · 56–58"),
        ("고른 칸", "surface 면 + hairline 1dp + 그림자 1dp + 글 600 · 모서리 0(앱 온전한 알약)", "1", "#191919 / #fcfcfc + #3a3a3a / #d9d9d9 — 색 없음(앱 그대로)", "Segmented.kt:63–68"),
        ("글", "14sp 고딕 500 / 고름 600", "11", "onSurfaceVariant → onSurface", "Segmented.kt:74–76"),
        ("끔", "전체 0.38(고른 칸 보임)", "—", "—", "Segmented.kt:52"),
        ("고른 칸 옮김", "300ms 강조 감속(새 움직임 — 앱은 바로 바뀜)", "—", "—", "CvMotion.Medium"),
    ]
    return plate("⑥ 고르기 막대 — 앱 CvSegmented", b, rows,
                 "앱이 일부러 보라를 빼고 먹 · 종이 · 회색으로만 그린 부품이라 H도 색 · 테를 앱 그대로 둔다. 바꾼 것은 모서리 0뿐.",
                 "누름 = 물결 300, 고른 칸 면이 새 칸으로 미끄러져 감 300 강조 감속(새 움직임). 서리유리 세기는 「서리유리」를 고르면 0.38 → 1이 150 표준으로(앱은 바로). 큰 효과 없음.", w=820)


def p_rows():
    def b(dark):
        def li(icon, t, sub="", st="", end=None):
            e = end if end is not None else vi("chev", 15)
            sb = f"<i>{sub}</i>" if sub else ""
            return f'<div class="vh-p-li vh-p-tap {st}"><span class="ico">{vi(icon, 17)}</span><span class="tx">{t}{sb}</span>{e}</div>'
        a = ('<div class="vh-p-sub">프로젝트 설정 줄(앱 SettingRow) — 위부터 기본 · 눌림 · 포커스 · 끔(읽기 전용)</div><div>'
             + li("image", "표지", "사진 · 아이콘 · 모래시계 색") + li("category", "분류", "추가 · 이름 · 아이콘", st="is-pr")
             + li("share", "파일로 내보내기", st="is-fo") + li("image", "표지", "사진 · 아이콘 · 모래시계 색", st="is-off") + '</div>')
        ov = ('<div class="vh-p-sub" style="margin-top:10px">개요 줄 — 앱 글 그대로</div>'
              + li("manus", "원고", "장 3 · 블록 48") + li("inventory", "보관한 문서", "2개 · 장 · 위키 문서"))
        proj = ('<div class="vh-p-sub">프로젝트 줄(앱 ProjectRow) — 표지 · 명조 제목 · 소개 · 고친 때 · 끝 별(앱 금, 눌러 보기)</div>'
                f'<div class="vh-p-li vh-p-tap" style="padding:7px 2px 7px 4px">{cover("palace", 38, 51)}<span class="tx"><b>은빛 궁전의 밤</b><i>왕궁 연회 다음 날의 추리극</i><em>오늘 9:41</em></span>{star_btn(True)}</div>')
        arr = ('<div class="vh-p-sub" style="margin-top:10px">홈 정리 줄 — 손잡이 · ⋮ / 끄는 중(1.5dp 1단 글 테 + 그림자 6dp, 앱 그대로)</div>'
               f'<div class="vh-p-li arr">{"<span class=vh-p-grip>" + vi("drag", 16) + "</span>"}{cover("letters", 26, 34)}<span class="tx"><b>동쪽 회랑의 편지</b><em>12월 14일</em></span>{ib("more")}</div>'
               f'<div class="vh-p-li arr lift">{"<span class=vh-p-grip>" + vi("drag", 16) + "</span>"}{cover("archive", 26, 34)}<span class="tx"><b>왕립 감찰원 기록</b><em>어제 23:12</em></span>{ib("more")}</div>')
        rr = ('<div class="vh-p-sub" style="margin-top:10px">라디오 줄(앱 RadioRow) — 고름 = 앱 보라 테 + 보라 옅은 면(눌러 보기)</div><div data-vh-rg>'
              '<div class="vh-p-rr on" data-vh-r><span class="vh-p-rad ink"></span><span class="tx"><b>어둡게만</b><i>흐림 없이 뒤 화면을 어둡게 해요</i><i>처음 값 · 가장 가벼워요</i></span></div>'
              '<div class="vh-p-rr" data-vh-r><span class="vh-p-rad ink"></span><span class="tx"><b>배경 블러</b><i>뒤 화면만 흐리게, 앞 면은 종이 그대로</i><i>글자가 늘 또렷해요</i></span></div></div>')
        card = ('<div class="vh-p-sub" style="margin-top:10px">위키 문서 카드(CvCard) — 분류 상자 · 분류 · 제목(고정 = 앱 금 핀) · 두 줄</div>'
                f'<div class="vh-p-card vh-p-tap"><span class="k"><span class="vh-p-badge">{vi("person", 15)}</span>인물</span>'
                f'<b>에드먼드 그레이{vi("pin_f", 12)}</b><p>왕궁 식기장의 열쇠를 맡은 집사장. 연회 다음 날 아침 가장 먼저 식당에 들어갔다.</p></div>')
        return ('<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:4px 16px">'
                f'<div class="vh-p-stack" style="gap:2px">{a}{ov}</div>'
                f'<div class="vh-p-stack" style="gap:2px">{proj}{arr}{rr}{card}</div></div>')
    rows = [
        ("높이", "56dp 이상(설정 줄) · 프로젝트 줄 84dp", "46 · 66", "—", "Components.kt:216 · LibraryLists.kt:108–111"),
        ("줄 사이", "1dp 머리카락 괘선(앱 HorizontalDivider)", "1", "hairline #3a3a3a / #d9d9d9", "LibraryLists.kt:127"),
        ("안 간격", "좌우 16dp · 그림과 글 14dp", "13 · 11", "—", "Components.kt:217–219"),
        ("제목 · 보조", "설정 줄 16sp 고딕 600 · 보조 14sp / 프로젝트 줄 16sp 명조 · 소개 12sp · 때 12sp", "12 · 10.5 / 12.5 · 10.5 · 9.5", "1단 · 2단 · 3단", "Components.kt:225–229 · LibraryLists.kt:113–124"),
        ("끝 별", "48dp 칸 · 앱 금", "38", "#C2AE98 / #76685A", "LibraryLists.kt:165–167"),
        ("홈 정리 줄", "surfaceContainer + 1dp hairline · 끄는 중 surface + 1.5dp 1단 글 테 + 그림자 6dp", "1 · 1.2", "—", "HomeArrange.kt:314–321"),
        ("라디오 줄 고름", "2dp 테 + 면 · 모서리 0(앱 14)", "1.6", "앱 보라 + accentContainer #251F3D / #F1EEFB", "EffectsContent.kt:228–240"),
        ("카드", "surface + 1dp hairline · 모서리 0(앱 16) · 그림자 없음(앱 1dp)", "1", "고정 핀 = 앱 금", "Components.kt:250–265"),
        ("분류 상자", "36dp · 1dp 테 · 모서리 0(앱 8)", "28", "hairline", "wiki Dialogs.kt:68"),
        ("눌림 · 포커스 · 끔", "물결 · 안쪽 2dp 1단 글색 고리 · 0.38", "—", "150 · 300", "—"),
    ]
    return plate("⑦ 목록 줄 · 카드 — 앱 ListRow · ProjectRow · 홈 정리 줄 · RadioRow · CvCard", b, rows,
                 "H는 목록 줄을 앱 그대로 둔다(테 없는 줄 + 머리카락 괘선) — 화면이 조용해야 누른 순간의 움직임이 보인다. 줄 안에 장식을 넣지 않는다. 카드 · 라디오 줄 모서리만 0.",
                 "줄 = 누른 자리에서 물결 300 → 다음 화면이 1/8 밀려 들어옴 300 강조 감속(Root.kt:407–408). "
                 "⋮ › 「보관」 = 그 줄(표지)이 잉크로 번지며 사라짐 450(큰 효과 — 서재 화면 구역) → 괘선 알림. 끌기 = 바로 들림(앱 그대로). 라디오 줄 = 테 · 면 150 표준.", w=1180)


def p_panel():
    def b(dark):
        def pi(icon, t, on=False, tr="", st=""):
            c = " ".join(x for x in ("vh-p-pi", "vh-p-tap", "on" if on else "", st) if x)
            return f'<div class="{c}" data-vh-pi>{vi(icon, 17)}<span>{t}</span>{f"<span class=tr>{tr}</span>" if tr else ""}</div>'
        band = ('<div class="vh-p-band" data-vh-pg><div class="hd"><b>은빛 궁전의 밤</b><i class="gl"></i></div>'
                + f'<div class="sqs"><span class="vh-p-sq vh-p-tap">{vi("library", 16)}</span><span class="vh-p-sq vh-p-tap">{vi("gear", 16)}</span>'
                f'<span class="vh-p-sq gd vh-p-tap">{vi("star_f", 16)}</span></div>'
                f'<div class="sch">{vi("search", 15)}이 프로젝트 검색</div>'
                + pi("dash", "개요") + pi("manus", "원고", True) + pi("board", "추리 보드") + pi("wiki", "위키") + pi("star_o", "즐겨찾기", tr="2") + '</div>')
        sts = ('<div class="vh-p-band" style="width:200px;padding:6px 0">' + pi("dash", "개요", st="is-pr") + pi("dash", "개요", st="is-fo") + '</div>')
        return f'<div class="vh-p-rowx" style="align-items:flex-start;gap:16px">{band}<div class="vh-p-stack" style="gap:4px"><div class="vh-p-sub">눌림 · 포커스</div>{sts}</div></div>'
    rows = [
        ("바탕", "앱 반대 색 띠(surfaceMap navigation = inverse)", "—", "#eeeeee / #202020 · 글 #111111 / #fcfcfc", "ProjectPanel.kt · 테마 surfaceMap"),
        ("항목", "48dp · 좌우 14dp · 그림 22dp · 16sp 600 · 모서리 12dp(앱 그대로)", "38 · 11 · 17 · 12 · 9.5", "그림 subtleOnBand #6E6491 / #BDB6CF", "ProjectPanel.kt:281–330"),
        ("지금", "왼쪽 3dp 막대(위아래 10dp 띄움) + 면 + 글 700", "2.4", "막대 · 그림 accentOnBand #4B3AA6 / #C4B8F4 · 면 bandSelection #D7D5E4 / #3A3842", "ProjectPanel.kt:292–306"),
        ("네모 단추", "40dp · 1dp 테 16% · 면 4% · 모서리 12dp", "32", "별 켬 = markOnBand #76685A / #C2AE98", "ProjectPanel.kt:256–279"),
        ("찾기 막대", "52dp · 1dp 테 22% · 모서리 14dp", "41", "—", "ProjectPanel.kt:151–153"),
        ("머리", "프로젝트 이름 20sp 명조 Bold → 400 + 금 머리카락 선 48 × 1dp(앱 그대로)", "15 · 38", "선 markOnBand #76685A / #C2AE98", "ProjectPanel.kt:125–131"),
    ]
    return plate("⑧ 프로젝트 패널 — 앱 ProjectPanel · PanelItem · PanelSquare(앱 그대로)", b, rows,
                 "브리프 4: G · H는 패널 색을 바꾸지 않는다 — 반대 색 띠 · 보라 막대 · bandSelection 면 · 둥근 모서리까지 앱 그대로. H가 바꾼 것은 이름 굵기(명조 Bold → 400)와 아이콘 선뿐 — 패널 머리에는 2단 머리를 더하지 않는다(앱에 위 줄 글이 없음).",
                 "항목 = 물결 300 → 패널 닫힘(M3 서랍) → 같은 높이 목적지끼리(개요 · 원고 · 추리 보드 · 위키)는 앱 수은 막 전환 760 / 거꾸로 570(LiquidNav.kt:44–45 · Transitions.kt:46) — H는 길이를 바꾸지 않는다. "
                 "펼친 화면(고정 패널)은 지금 면이 바로 옮겨 감(앱 그대로). 항목을 눌러 보기.", w=700)


def p_fields():
    def b(dark):
        f_empty = '<div class="vh-p-in"><span class="ph0">관계 이름</span></div>'
        f_acc = '<div class="vh-p-in acc"><span class="lb">이름</span><span class="cur"></span><span class="ph0">인물 이름</span></div>'
        f_ink = '<div class="vh-p-in ink"><span class="lb">제목</span><span class="cur"></span><span class="ph0">예: 유리등 항로</span></div>'
        f_fill = '<div class="vh-p-in"><span class="lb">제목</span>은빛 궁전의 밤</div>'
        f_err = ('<div class="vh-p-in is-err"><span class="lb">헥스</span><span class="mono">#C2AE9G</span></div>'
                 '<p class="vh-p-help err">0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</p>')
        f_off = '<div class="vh-p-in is-off"><span class="lb">한 줄 소개</span>왕궁 연회 다음 날의 추리극</div>'
        f_live = '<div class="vh-p-in"><span class="lb">관계 이름</span><input placeholder="예: 스승" aria-label="관계 이름"></div>'
        left = ('<div class="vh-p-stack" style="gap:12px">'
                + sw(f_empty, "비어 있음 — 이름이 칸 안에", True)
                + sw(f_acc, "포커스 — 앱 보라(새 문서 · 사건 · 위키)", True)
                + sw(f_ink, "포커스 — M3 먹(새 프로젝트 · 이름 수정)", True)
                + sw(f_fill, "채움", True) + sw(f_err, "오류 — 붉은 테 · 이름 + 아래 안내", True)
                + sw(f_off, "끔 · 읽기 전용", True) + sw(f_live, "눌러 보기", True) + '</div>')
        s_empty = f'<label class="vh-p-sf">{vi("search", 17)}<span class="ph0">이름 · 본문 검색</span></label>'
        s_focus = f'<label class="vh-p-sf">{vi("search", 17)}<span class="ph0"><span class="cur"></span> 이름 · 본문 검색</span></label>'
        s_fill = f'<label class="vh-p-sf">{vi("search", 17)}<span class="vl">등불</span>{ib("close", label="검색어 삭제")}</label>'
        s_live = (f'<label class="vh-p-sf">{vi("search", 17)}<input placeholder="이름 · 본문 검색" aria-label="찾기" data-vh-q>'
                  f'<button class="vh-p-ib" aria-label="검색어 삭제" data-vh-clr style="visibility:hidden">{vi("close", 19)}</button></label>')
        dd = (f'<div class="vh-p-dd vh-p-tap"><span class="tx"><small>소속 (선택)</small>없음</span>{vi("drop", 19)}</div>')
        right = ('<div class="vh-p-stack" style="gap:12px">' + sw(s_empty, "찾기 칸 · 비어 있음", True) + sw(s_focus, "포커스 — 커서만(앱 그대로, 테 없음)", True)
                 + sw(s_fill, "채움 — 끝 바늘 ✕(검색어 삭제)", True) + sw(s_live, "눌러 보기", True)
                 + sw('<div class="vh-p-empty" style="padding:4px 0"><b>「등불」에 맞는 문서가 없어요</b><p>다른 단어로 검색해 보세요. 제목 · 한 줄 설명 · 본문을 함께 검색해요.</p></div>', "결과 없음(빈 화면)", True)
                 + sw(dd, "고르기 칸(소속 (선택) ▾ — 누르면 메뉴)", True) + '</div>')
        return f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px">{left}{right}</div>'
    rows = [
        ("입력칸 높이", "56dp(한 줄)", f"{px(56)} → 그림 42 + 이름 자리", "—", "M3 OutlinedTextField"),
        ("테", "기본 1dp · 포커스 · 오류 2dp · 모서리 0(앱 4 · 헥스 12)", "1 · 2", "기본 = 누르는 칸 테 #8c8c8c / #7a7a7a(3:1)", "ColorPicker.kt:505"),
        ("포커스 색", "테 · 이름 · 커서", "—", "앱 보라 #C4B8F4 / #4B3AA6(accentTextFieldColors) · 그 밖 칸 = M3 primary 먹", "NewDocSheet.kt:112–121 · Library.kt:509–521"),
        ("이름(라벨)", "칸 안 16sp → 테 위 12sp", "11.5 → 9", "2단 글 · 포커스 = 테 색 · 오류 붉음", "M3"),
        ("오류", "테 · 이름 붉음 + 아래 안내 12sp", "9.5", "error #F2B8B5 / #B3261E", "ColorPicker.kt:500 · 518–524"),
        ("찾기 칸", "56dp · surfaceContainer 면 · 테 없음 · 모서리 0(앱 999) · 그림 24dp · ✕ 48dp", "44 · 19 · 38", "#222222 / #f0f0f0 · 포커스 = 커서만(1단 글)", "Components.kt:269–293"),
        ("고르기 칸", "이름 12sp + 값 16sp + ▾ · surfaceContainer", "9 · 12", "—", "NewDocSheet.kt:140–153"),
        ("글자 수 · 도움말", NA(), "—", "앱에 없는 칸은 그리지 않음", "—"),
    ]
    return plate("⑨ 입력칸 · 찾기 칸 · 고르기 칸 — 앱 OutlinedTextField · SearchField · 소속 고르기", b, rows,
                 "포커스 색은 앱 코드대로 세 가지: accentTextFieldColors 칸 = 보라, 그 밖 OutlinedTextField = M3 먹, 찾기 칸 = 커서만. 모서리만 0. 찾기 칸은 앱처럼 면만(테 없음).",
                 "칸을 누르면 이름이 테 위로 오르고 테가 굵어짐 150(M3 그대로 · CvMotion.Short 값). 찾기 = 결과가 바로 바뀜(행 놓임 효과 없음). 오류는 흔들지 않는다 — 테 · 글 색만 150. 칸에 적어 보기.", w=1000)


def p_controls():
    def b(dark):
        sw_rows = ('<div class="vh-p-sub">스위치 줄 — 앱 설정 「화면 효과」(눌러 보기)</div>'
                   '<div class="vh-p-set vh-p-tap" data-vh-tg><span class="tx">큰 연출<i>봉인 · 모래시계 · 금 리본 · 액체 은</i></span><span class="vh-p-swc on"></span></div>'
                   '<div class="vh-p-set vh-p-tap" data-vh-tg><span class="tx">자동 해상도 조절<i>끊기거나 뜨거워지면 해상도를 낮춤 · 끄면 연출 품질 그대로</i></span><span class="vh-p-swc"></span></div>')
        sw_st = ('<div class="vh-p-rowx" style="gap:14px;margin-top:6px">'
                 + sw('<span class="vh-p-swc"></span>', "꺼짐") + sw('<span class="vh-p-swc on"></span>', "켜짐")
                 + sw('<span class="vh-p-swc on is-pr"></span>', "누르는 중") + sw('<span class="vh-p-swc on is-fo"></span>', "포커스")
                 + sw('<span class="vh-p-swc on is-off"></span>', "끔") + '</div>')
        chk = ('<div class="vh-p-sub" style="margin-top:14px">체크 — 사건 날짜 「~경」 · 문서 고르기(눌러 보기)</div><div class="vh-p-rowx" style="gap:6px">'
               f'<span class="vh-p-set" data-vh-tg style="gap:2px"><span class="vh-p-ctl vh-p-tap"><span class="vh-p-chk">{CHK}</span></span><span class="tx">~경</span></span>'
               + sw(f'<span class="vh-p-ctl"><span class="vh-p-chk">{CHK}</span></span>', "꺼짐")
               + sw(f'<span class="vh-p-ctl"><span class="vh-p-chk on">{CHK}</span></span>', "켜짐")
               + sw(f'<span class="vh-p-ctl is-pr"><span class="vh-p-chk on">{CHK}</span></span>', "눌림")
               + sw(f'<span class="vh-p-ctl is-fo"><span class="vh-p-chk on">{CHK}</span></span>', "포커스")
               + sw(f'<span class="vh-p-ctl is-off"><span class="vh-p-chk on">{CHK}</span></span>', "끔") + '</div>')
        rad = ('<div class="vh-p-sub" style="margin-top:10px">라디오 — 분류 고르기(눌러 보기)</div><div data-vh-rg>'
               f'<div class="vh-p-set vh-p-tap on" data-vh-r><span class="vh-p-rad"></span>{vi("person", 17)}<span class="tx">인물</span></div>'
               f'<div class="vh-p-set vh-p-tap" data-vh-r><span class="vh-p-rad"></span>{vi("flag", 17)}<span class="tx">국가</span></div></div>'
               '<div class="vh-p-rowx" style="gap:6px;margin-top:4px">'
               + sw('<span class="vh-p-ctl"><span class="vh-p-rad"></span></span>', "안 고름") + sw('<span class="vh-p-ctl"><span class="vh-p-rad on"></span></span>', "고름")
               + sw('<span class="vh-p-ctl is-pr"><span class="vh-p-rad on"></span></span>', "눌림") + sw('<span class="vh-p-ctl is-fo"><span class="vh-p-rad on"></span></span>', "포커스")
               + sw('<span class="vh-p-ctl"><span class="vh-p-rad ink on"></span></span>', "RadioRow 안(먹)") + '</div>')
        return sw_rows + sw_st + chk + rad
    rows = [
        ("스위치", "52 × 32dp · 2dp 테 · 손잡이 16 → 24dp(앱 M3 모양 그대로)", "41 × 25 · 11 → 15", "꺼짐 테 · 손잡이 #8c8c8c / #7a7a7a · 켜짐 면 = 앱 primary 먹", "EffectsContent.kt:295"),
        ("체크", "18dp · 테 2dp · 모서리 2dp(M3)", "14 · 1.5", "켜짐 면 = 앱 보라 · 표 onAccent", "Events.kt:139–141 · mindmap Dialogs.kt:314"),
        ("라디오", "20dp 원 · 테 2dp · 가운데 10dp 점", "16 · 7", "고름 = 앱 보라(분류 · 문서 고르기) · RadioRow 안은 M3 기본 먹", "wiki Dialogs.kt:178 · 230 · EffectsContent.kt:240"),
        ("누르는 칸", "48dp — 줄 전체를 눌러도 바뀜(toggleable · selectable)", px(48), "물결 · 포커스 2dp", "EffectsContent.kt:281–290"),
        ("움직임", "손잡이 · 체크 표 · 점 150ms 표준", "—", "동작 줄이기면 즉시", "CvMotion.Short(M3 기본과 같은 자리)"),
    ]
    return plate("⑩ 스위치 · 체크 · 라디오 — 앱 Switch · Checkbox · RadioButton", b, rows,
                 "모양 · 색 모두 앱 그대로(M3 스위치 · 체크 · 라디오는 누구나 아는 꼴이라 육각 · 네모로 바꾸지 않는다). 테만 3:1 무채 테.",
                 "줄 전체가 물결 300 → 손잡이가 미끄러지며 커짐 · 체크 표가 그어짐 · 라디오 점이 커짐, 모두 150 표준. 「큰 연출」을 끄면 그 순간부터 화면의 큰 효과가 앱 기본 전환으로 바뀜(앱 그대로). 줄을 눌러 보기.", w=1060)


def p_misc():
    def b(dark):
        spin = ('<svg viewBox="0 0 30 30" fill="none"><circle cx="15" cy="15" r="12" stroke="currentColor" stroke-opacity=".16" stroke-width="1.6"/>'
                '<path d="M15 3A12 12 0 0 1 27 15" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>')
        emp = ('<div class="vh-p-sub">빈 화면 — 제목 + 안내 글(앱 EmptyState, 그림 없음)</div>'
               '<div class="vh-p-empty"><b>즐겨찾기한 프로젝트가 없어요</b><p>서재에서 표지 아래 ⋮ › 「즐겨찾기에 추가」를 누르면 여기에 모여요. 서재 책장에서도 맨 앞에 놓여요.</p></div>')
        prog = ('<div class="vh-p-sub" style="margin-top:14px">불러오는 중 — 추리 보드 · 그림 자르기(앱 원형 진행 두 곳)</div><div class="vh-p-rowx" style="gap:22px">'
                + sw(f'<span class="vh-p-spin">{spin}</span>', "도는 중(M3 기본)") + sw(f'<span class="vh-p-spin st">{spin}</span>', "동작 줄이기 — 멈춘 호")
                + sw('<span class="vh-p-meta">(빈 칸)</span>', "목록 — 앱은 다 읽기 전까지 비워 둠") + '</div>')
        cnt = ('<div class="vh-p-sub" style="margin-top:14px">큰 가는 숫자 — 개요 「원고」 줄의 장 · 블록 수(오른쪽 시안 조작 단추로 값 바꿔 보기)</div>'
               '<div class="vh-p-sum"><span><span class="k">장</span><span class="v4-num">3</span></span>'
               '<span><span class="k">블록</span><span class="v4-num"><span class="vh-p-ct" data-vh-count><i>48</i></span></span></span>'
               '<button class="vh-p-again vh-p-demo" data-vh-num>숫자 바꿔 보기(시안 조작)</button></div>')
        dia = ('<div class="vh-p-sub" style="margin-top:12px">◆ 요약 줄 — 앱에 있는 글만</div>'
               '<ul class="v4-dia"><li><b>원고</b> · 장 3 · 블록 48</li><li><b>추리 보드</b> · 노드 9 · 연결 7</li>'
               '<li><b>보관한 문서</b> · 2개 · 장 · 위키 문서</li></ul>')
        return emp + prog + cnt + dia
    rows = [
        ("빈 화면", "제목 20sp 명조 400 · 안내 14sp/22 · 좌우 32dp · 그림 없음", "16 · 11 · 25", "1단 · 2단", "Components.kt:297–307 · LibraryLists.kt:150–157"),
        ("진행 고리", "40dp · 선 4dp → 1.6dp · M3 기본 회전", "30 · 1.6", "1단 글(앱 primary 먹) — 기능 표시라 도는 것 허용 · 동작 줄이기면 멈춤", "NodesScreen.kt:470 · ImageCropDialog.kt:96"),
        ("목록 불러오는 중", NA("앱에 없음 — 비워 둠"), "—", "뼈대 그림을 새로 넣지 않음", "NodesScreen.kt:470 !loaded"),
        ("큰 숫자", "38sp 가는 세리프(200) · 이름은 12sp 위에", "30 · 9.5", "1단 글 #eeeeee / #202020 — 금 아님(브리프 4: 금은 앱 금 표식만)", "Overview.kt:607 「장 3 · 블록 48」"),
        ("숫자 바뀜", "새 숫자가 아래에서 올라옴 300 강조 감속 · 옛 숫자 150 투명(새 효과)", "—", "값이 바뀌는 순간만 · 동작 줄이기면 즉시", "CvMotion.Medium · Short"),
        ("◆ 글머리", "5dp 마름모 · 글과 14dp · 14sp", "4 · 11 · 11", "마름모 2단 글 · 앞말 1단 글", "Overview.kt:607 · 627 · 656"),
    ]
    return plate("⑪ 빈 화면 · 진행 · 큰 숫자 · ◆ 요약 줄 — 앱 EmptyState · CircularProgressIndicator · 개요 요약", b, rows,
                 "숫자는 게임 7곳(평판 「8」 · 일정 「100」 · 캐릭터 「1/20」 …)처럼 크고 가늘게 — 다만 H는 금을 앱 금 표식에만 쓰므로 숫자는 먹/흰 글. ◆는 개요 요약 줄에만, 새 글은 만들지 않는다.",
                 "진행 고리만 불러오는 동안 돈다(기능). 숫자가 바뀌는 순간 새 숫자가 아래에서 올라옴 300(새 효과). 빈 화면 · ◆는 움직이지 않는다. 「숫자 바꿔 보기」(시안 조작 — 앱 부품 아님)를 눌러 보기.", w=1000)


def p_other():
    def b(dark):
        return (f'<div class="vh-p-sl">묶음 이름(SectionLabel)</div><div class="vh-p-hl"></div>'
                '<div class="vh-p-sub" style="margin-top:12px">화자 원 — 기본 · 공용 고름(먹 2dp) · 지금 화자(앱 보라 바깥 고리, 눌러 보기)</div><div class="vh-p-rowx" style="gap:16px" data-vh-av>'
                + sw('<span class="vh-p-av vh-p-tap" data-vh-a>에</span>', "기본") + sw('<span class="vh-p-av ink">에</span>', "공용 Avatar 고름")
                + sw('<span class="vh-p-av on vh-p-tap" data-vh-a>릴</span>', "지금 화자")
                + sw(f'<span class="vh-p-badge">{vi("shield", 15)}</span>', "분류 상자") + sw('<span class="vh-p-dot"></span>', "쓰는 중 점(앱 금)")
                + sw('<span class="vh-p-meta">오늘 9:41</span>', "메타 글") + '</div>')
    rows = [
        ("묶음 이름", "14sp 고딕 600 · 위 20dp 아래 6dp", "10.5", "2단 글", "Components.kt:238–243"),
        ("머리카락 괘선", "1dp", "1", "hairline #3a3a3a / #d9d9d9", "Components.kt:246"),
        ("화자 원", "36dp · 1dp 테 · 이름 첫 글자 명조", "28", "면 surfaceContainer · 공용 고름 = primary 먹 2dp · 지금 화자 = 앱 보라 2dp, 원 밖 3dp", "Components.kt:181–198 · Portraits.kt:47–50"),
        ("쓰는 중 점", "12dp 구슬 · 금 테(앱)", "6", "앱 금", "LibraryShelf.kt:143–150"),
        ("메타 글", "12sp", "9.5", "meta #ADB0B7 / #6F727A 자리 → 3단 글", "LibraryShelf.kt:117–118"),
    ]
    return plate("⑫ 그 밖의 작은 부품 — SectionLabel · Hairline · 화자 원 · 분류 상자 · 쓰는 중 점 · 메타 글", b, rows,
                 "모두 앱 그대로. 지금 화자 고리 · 쓰는 중 점만 색(보라 · 금)을 가진다.",
                 "화자를 바꾸면 보라 바깥 고리가 옮겨 감 150 + 앱 화자 고리 순간 900(Composer.kt:236–245, 기다림 0). 그 밖은 움직이지 않는다. 화자 원을 눌러 보기.", w=880)


def p_toasts():
    def b(dark):
        return ('<div class="vh-p-stack" style="gap:12px">'
                + sw('<div class="v4-toast static"><i class="rl t"></i><i class="rl b"></i><b>「은빛 궁전의 밤」을 진행 중으로 옮겼어요</b></div>', "글만", True)
                + sw(f'<div class="v4-toast static"><i class="rl t"></i><i class="rl b"></i><b>「은빛 궁전의 밤」을 보관했어요</b>{tb("되돌리기", cls="acc")}</div>', "동작 포함(되돌리기 = 앱 보라 글)", True)
                + '</div>')
    rows = [
        ("높이", "48dp 이상 · 글 두 줄까지", "38 · 두 줄 50", "면 surfaceContainer #222222 / #f0f0f0", "Common.kt:57–61"),
        ("괘선", "위 · 아래 1dp, 양 끝 14%까지 흐려짐 + 가운데 5dp 마름모", "1 · 4", "outline #606060 / #bbbbbb · 마름모 2단 글", "키트 v4-toast"),
        ("글 · 동작", "14sp 고딕 · 동작 = 글 단추", "11", "1단 글 · 동작 앱 보라", "Common.kt:62–63"),
        ("모서리", "0(앱 14)", "0", "—", "Common.kt:65"),
        ("나타남", "괘선 가운데→양쪽 300 표준 · 글 150 뒤 투명도 150(새 효과)", "—", "동작 줄이기 = 투명도 150만", "CvMotion.Medium · Short"),
        ("사라짐", "투명도 150 · 앱 길이(보관 알림 = Long)", "—", "—", "Library.kt:192"),
    ]
    return plate("⑬ 괘선 사이 알림 — 앱 스낵바(CvSnackbarHost)", b, rows,
                 "게임 토스트 · 「Connecting」 · 근접 안내 · 조사 프롬프트(4곳)의 괘선 두 줄. 화면 아래 자리 · 글 · 되돌리기 동작은 앱 그대로.",
                 "나타날 때 괘선이 가운데에서 양쪽으로 그어짐 300 표준(새 효과), 「되돌리기」 = 알림 사라짐 150 → 보관했던 표지가 제자리에 다시 놓임 150 투명(큰 효과를 거꾸로 돌리지 않는다). 휴대폰 견본에서 눌러 보기.", w=900)


# ═════════════════════════════ 휴대폰 견본 ═════════════════════════════
def _ph(inner, dark, label, sub, extra=""):
    lt = "" if dark else " lt"
    return phone(f'<div class="v4-s v4-v vh-p-v{lt}">{inner}</div>', "ink", dark,
                 cls=f"v4 vh-p-ph vh-p-live {extra}", label=label, sub=sub, h=560)


def _lib_head(arch=1, archived_tab=False):
    return ('<div class="v4-top"><span class="ld vh-p-tap" role="button" tabindex="0">' + vi("menu", 19) + '</span>'
            '<span class="tt"><span class="vh-p-wm">CIVILIGHT</span></span><span class="vh-p-rt">'
            + ib("fileopen", label="파일 열기", cls="vh-p-tap") + '</span></div>'
            '<div class="vh-p-sc"><div class="vh-p-ltt"><b>서재</b><span class="vh-p-meta">진행 중 3 · 보관 ' + str(arch) + '</span></div>'
            '<div class="vh-p-shd"><b>' + ("보관" if archived_tab else "진행 중") + '</b>'
            + tb("진행 중 3" if archived_tab else f"보관 {arch}", cls="sub", chev=True) + '</div>')


def _shelf(items, menu_at=None, gone=None):
    out = '<div class="vh-p-shelf">'
    for i, (k, t, w, fav, wr) in enumerate(items):
        st = f' data-vh-cv="{i}"' if gone is not None else ""
        star = vi("star_f", 10, "vh-p-gs") if fav else ""
        dot = '<span class="vh-p-dot"></span>' if wr else ""
        mb = (f'<button class="vh-p-km vh-p-tap" aria-label="「{t}」 메뉴"{" data-vh-menu" if i == menu_at else ""}>{vi("more", 14)}</button>')
        out += (f'<div class="vh-p-si"{st}>{cover(k, 76, 101)}<div class="r">{star}<b>{t}</b>{dot}{mb}</div>'
                f'<span class="vh-p-meta">{w}</span></div>')
    return out + '</div>'


SHELF = [("palace", "은빛 궁전의 밤", "오늘 9:41", True, True), ("letters", "동쪽 회랑의 편지", "12월 14일", False, False),
         ("archive", "왕립 감찰원 기록", "어제 23:12", False, False)]


def _menu(archived=False):
    if archived:
        items = [("unarchive", "되돌리기", ""), ("edit", "이름 · 소개 수정", ""), ("share", "파일로 내보내기", ""), ("delete_f", "삭제", " dg")]
    else:
        items = [("star_o", "즐겨찾기 해제", ""), ("edit", "이름 · 소개 수정", ""), ("share", "파일로 내보내기", ""), ("archive", "보관", "")]
    rows = ""
    for icon, t, c in items:
        ico = vi("star_f", 17, "vh-p-gd") if icon == "star_o" else vi(icon, 17)
        rows += f'<div class="vh-p-li vh-p-tap{c}"{" data-vh-arch" if t == "보관" else ""}><span class="ico">{ico}</span><span class="tx">{t}</span></div>'
    return rows


def ph_menu(dark):
    m = f'<div class="v4-pn vh-p-mn" data-vh-mn style="left:12px;top:302px">{_menu()}</div>'
    toast = ('<div class="v4-toast off" data-vh-toast><i class="rl t"></i><i class="rl b"></i><b>「은빛 궁전의 밤」을 보관했어요</b>'
             + tb("되돌리기", cls="acc vh-p-tap", attrs="data-vh-undo") + '</div>')
    inner = (_lib_head() + _shelf(SHELF, menu_at=0, gone=True) + '</div>' + m + toast
             + f'<button class="v4-pill pr vh-p-fab vh-p-fabpos" style="right:12px;bottom:14px"><span>{vi("add", 17)}새 프로젝트</span></button>')
    return _ph(inner, dark, "서재 · ⋮ 메뉴 → 보관 → 알림",
               "표지 아래 ⋮를 눌러 메뉴 → 「보관」 → 표지가 사라지고 괘선 알림 → 「되돌리기」. 앱 ProjectMenu 항목 · 순서 그대로(즐겨찾기 해제는 금 별).",
               "vh-p-phmenu")


def ph_sheet(dark):
    sheet = ('<div class="v4-dim"></div><div class="v4-pn v4-sheet"><span class="hdl"></span>'
             '<div class="vh-p-shh">새 프로젝트</div>'
             '<div class="vh-p-stack" style="gap:14px">'
             '<div class="vh-p-in ink"><span class="lb">제목</span><input placeholder="예: 유리등 항로" aria-label="제목"></div>'
             '<div class="vh-p-in"><span class="ph0">한 줄 소개 (나중에 써도 돼요)</span></div></div>'
             '<div class="v4-acts half">' + pb("취소", attrs="data-vh-close") + pb("만들기", "pr", attrs="data-vh-close") + '</div></div>')
    inner = _lib_head() + _shelf(SHELF) + '</div>' + f'<div data-vh-ov="sh">{sheet}</div>' + '<button class="vh-p-again" data-vh-again>다시 보기</button>'
    return _ph(inner, dark, "새 프로젝트 시트",
               "시트 450 강조 감속으로 오름 · 덮개 200(.32) · 「취소」 = 300 강조 가속으로 내림. 이름 칸은 M3 먹 포커스(앱 그대로).",
               "vh-p-phsh")


def ph_delete(dark):
    dlg = ('<div class="v4-dim"></div><div class="v4-pn v4-dlg vh-p-dlg">'
           '<div class="v4-h"><span class="v4-band sm">「왕립 감찰원 기록」을 삭제할까요?</span></div>'
           '<p class="d">프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
           '<div class="v4-acts">' + pb("취소", attrs="data-vh-close") + pb("영구 삭제", "dg", attrs="data-vh-close") + '</div></div>')
    inner = (_lib_head(archived_tab=True)
             + _shelf([("archive", "왕립 감찰원 기록", "어제 23:12", False, False)]) + '</div>'
             + f'<div data-vh-ov="dl">{dlg}</div><button class="vh-p-again" data-vh-again>다시 보기</button>')
    return _ph(inner, dark, "삭제 확인 창(보관 › ⋮ › 삭제)",
               "창 300 강조 감속 · 제목 남청 붓질 띠가 150 뒤 왼쪽에서 그어짐 300(새 효과) · 「영구 삭제」 = 붉은 글, 큰 효과 없이 150으로 닫힘.",
               "vh-p-phdl")


def ph_ink(dark):
    dlg = ('<div class="v4-dim"></div><div class="v4-pn v4-dlg vh-p-dlg">'
           '<div class="v4-h"><span class="v4-band sm">이 프로젝트를 기밀 서고로 옮길까요?</span></div>'
           f'<div class="vh-p-pchip">{cover("palace", 22, 29)}<b>은빛 궁전의 밤</b></div>'
           '<p class="d">서재 · 즐겨찾기 · 검색에서 사라지고, 서재 패널의 「기밀 서고」에서 지문 · PIN으로만 열려요.\n앱 안의 잠금일 뿐 파일이 암호화되진 않아요. 이미 내보낸 파일은 숨겨지지 않아요.</p>'
           '<div class="v4-acts">' + pb("취소", attrs="data-vh-close") + pb("기밀로 숨기기", "pr", attrs="data-vh-close") + '</div></div>')
    bg = (tbar("프로젝트 설정", "은빛 궁전의 밤", "back") + '<div class="vh-p-sc">'
          + ''.join(f'<div class="vh-p-li"><span class="ico">{vi(i, 17)}</span><span class="tx">{t}</span>{vi("chev", 15)}</div>'
                    for i, t in (("image", "표지"), ("category", "분류"), ("lock", "기밀로 숨기기"))) + '</div>')
    inner = bg + f'<div data-vh-ov="ik">{dlg}</div><button class="vh-p-again" data-vh-again>다시 보기</button>'
    return _ph(inner, dark, "먹 단추 확인 창(프로젝트 설정 › 기밀로 숨기기)",
               "앱 ConfirmDialog inkButton = 주 알약. 프로젝트 칩(표지 + 이름)은 앱 lead 그대로. 「기밀로 숨기기」 → 서재로 돌아감 — 기밀 서고의 검은 해(BlackSun)는 서고 안에서만.",
               "vh-p-phik")


def phones():
    out = '<div class="vh-p-phs">'
    for f in (ph_menu, ph_sheet, ph_delete, ph_ink):
        out += f'<div class="vh-p-phpair">{f(True)}{f(False)}</div>'
    return out + '</div>'


# ═════════════════════════════ 앱 → H 대응 표 ═════════════════════════════
MAP = [
    ("CvTopBar", "2단 머리 + 앞 칸 뒤 괘선", "게임 설정 · 단서판 · 일정 · 캐릭터 · 의뢰 머리(5곳)", "64dp · 자리 · 글 · 저장 상태"),
    ("Button / OutlinedButton / 확인 창 단추", "육각 알약(주 아이보리 · 보조 먹 + 테 · 위험 붉은 글)", "뽑기 · 관찰 · 확인 창 단추(4곳)", "48dp · 순서 · 글"),
    ("CvFab · InkFab", "육각 알약 떠 있는 단추", "게임 하단 주 단추", "오른쪽 아래 · 보조/주 두 단계"),
    ("IconButton", "가는 선 그림 · ✕만 바늘", "게임 아이콘 줄 · 바늘 ✕(상점 · 설정)", "48dp 칸"),
    ("FilterChip · KindCapsule · CvSegmented", "모서리 0만", "게임 탭 · 필터", "고름 색(칩 라일락 · 칸 무채) · 개수 · 순서 · 가로 넘김"),
    ("ListRow · ProjectRow · CvCard", "앱 그대로(카드 모서리만 0)", "— (게임 목록은 판 위에 놓임, H는 따르지 않음)", "전부"),
    ("ProjectPanel", "앱 그대로 · 이름 굵기만", "—", "반대 색 띠 · 보라 막대 · 둥근 12dp"),
    ("OutlinedTextField · SearchField", "모서리 0 · 3:1 테", "게임 입력칸(이름 짓기)", "포커스 색 세 가지 · 찾기 칸 면"),
    ("Switch · Checkbox · RadioButton", "앱 그대로", "—", "전부"),
    ("Snackbar", "괘선 사이 알림", "토스트 · Connecting · 근접 안내 · 조사 프롬프트(4곳)", "자리 · 글 · 동작 · 길이"),
    ("AlertDialog 제목", "남청 붓질 띠(확인 창 제목만)", "게임 확인 창 제목 띠", "글 · 단추 순서"),
    ("개요 숫자", "큰 가는 숫자(먹/흰)", "평판 · 일정 · 캐릭터 숫자(7곳)", "값"),
]


def map_table():
    h = "<tr><th>앱 부품</th><th>H에서</th><th>게임 근거(글로만 — 캡처 없음)</th><th>앱에서 그대로 두는 것</th></tr>"
    return '<table class="vh-p-spec vh-p-map">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in MAP) + "</table>"


def ctlbar():
    return ('<div class="vh-p-ctlbar"><label><input type="checkbox" id="vh-p-rm"> 동작 줄이기로 보기</label>'
            '<span>판마다 「눌러 보기」 표시가 있는 칸은 실제로 눌러 볼 수 있다. 큰 효과(셰이더)는 이 구역에 없고 화면 구역에서 본다.</span></div>')


CSS += r"""
/* ── 휴대폰 견본: 서재 · 메뉴 · 시트 · 확인 창 ── */
.vh-p-phs{display:flex;flex-direction:column;gap:26px;width:100%}
.vh-p-phpair{display:flex;gap:22px;flex-wrap:wrap;align-items:flex-start}
.vh-p-phpair .pf{max-width:300px}
.vh-p-v .vh-p-wm{font:600 9px/1 var(--fsr);letter-spacing:2.4px;color:var(--v4-t2)}
.vh-p-v .v4-top .ld+.tt:has(.vh-p-wm){border-left:0}
.vh-p-ltt{padding:4px 4px 10px}
.vh-p-ltt b{display:block;font:400 23.5px/1.2 var(--fsr);color:var(--v4-t1)}
.vh-p-shd{display:flex;justify-content:space-between;align-items:center;padding:0 0 4px 4px;min-height:38px}
.vh-p-shd>b{font:600 11.8px/1 var(--fs);color:var(--v4-t1)}
.vh-p-shelf{display:grid;grid-template-columns:repeat(3,1fr);gap:12px 10px;padding:0 2px}
.vh-p-si{display:flex;flex-direction:column;gap:3px;transition:opacity .15s linear}
.vh-p-si .vh-p-cv{width:100%!important;height:auto!important;aspect-ratio:3/4}
.vh-p-si .vh-p-cv svg{width:100%;height:100%}
.vh-p-si .r{display:flex;align-items:flex-start;gap:3px}
.vh-p-si .r b{flex:1;min-width:0;font:700 10.3px/14px var(--fs);color:var(--v4-t1);padding-top:4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vh-p-si .r .vh-p-gs{color:var(--v4-gold);margin-top:6px}
.vh-p-si .r .vh-p-dot{margin-top:8px}
.vh-p-km{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;color:var(--v4-t2);flex:none;cursor:pointer}
.vh-p-km::after{content:"";position:absolute;inset:-4px}
.vh-p-si.gone{animation:vh-p-gone .45s %EASE_A% both}
@keyframes vh-p-gone{to{opacity:0;filter:blur(3px) contrast(1.4);transform:scale(.97)}}
.vh-p-si.back{animation:vh-p-fade .15s linear both}
.vh-p-gd{color:var(--v4-gold)}
.vh-p-v .vh-p-mn .vh-p-li.dg .tx,.vh-p-v .vh-p-mn .vh-p-li.dg .ico{color:var(--v4-danger)}
.vh-p-fabpos{position:absolute!important;z-index:3}
.vh-p-v .v4-toast:not(.static){bottom:72px;z-index:6}
.vh-p-again{position:absolute;left:50%;transform:translateX(-50%);top:3px;z-index:9;background:var(--vh-bg)!important;font:500 9.5px/1 var(--fs);color:var(--v4-t2);border:1px solid var(--vh-tap)!important;padding:5px 9px!important;cursor:pointer}
.vh-p-live [data-vh-ov].hid{display:none}
.vh-p-again.vh-p-demo{position:static;transform:none;margin-left:auto;align-self:center;background:transparent!important}
.vh-p-v .v4-pn.v4-dlg .p,.vh-p-v .v4-pn p.d{font-size:10.5px;line-height:1.6}
table.vh-p-map td:first-child{white-space:nowrap}
.vh-p-ctlbar>span{color:var(--ink2)}
.vh-p-icw{display:flex;flex-direction:column;gap:14px;width:100%}
.vh-p-icw h3{font:600 13px/1.3 var(--fs);margin:6px 0 0}
"""


# ═════════════════════════════ 아이콘 구역 ═════════════════════════════
def _icon_cell(k, n, s, dark):
    tone = " gd" if k in ("Filled.Star", "Filled.PushPin") else (" ac" if k in ("AutoMirrored.Filled.Send",) else "")
    d = " data-vh-auto" if k in _DRAW else ""
    svg = _svg(s, 24, _sw(24), "vh-p-i" + tone, True)
    return f'<div class="vh-p-icc" data-vh-ic{d} title="눌러서 그리는 차례 보기">{svg}<b>{n}</b><code>{k}</code></div>'


def icon_grid(dark):
    lt = "" if dark else " lt"
    return (f'<div class="v4-v vh-p-v{lt}" style="width:100%"><div class="vh-p-icg{lt}">'
            + "".join(_icon_cell(k, n, s, dark) for k, n, s in ICONS) + '</div></div>')


def icon_sizes(dark):
    lt = "" if dark else " lt"
    keys = ["Outlined.Menu", "Outlined.Close", "Outlined.Search", "Outlined.StarOutline", "Outlined.EditNote", "Outlined.AccountTree", "Outlined.Archive", "Outlined.Settings"]
    out = f'<div class="v4-v vh-p-v{lt}"><div class="vh-p-szr{lt}">'
    for dp in (18, 20, 24, 32):
        out += f'<span class="vh-p-rh">{dp}dp · 선 {SW[dp]}</span>' + "".join(f'<span>{vi_dp(k, dp)}</span>' for k in keys)
    return out + '</div></div>'


def keyline():
    grid_ = ('<svg width="96" height="96" viewBox="0 0 24 24" fill="none">'
             + "".join(f'<path d="M{i} 0V24M0 {i}H24" stroke="#3a3a3a" stroke-width=".05"/>' for i in range(1, 24))
             + '<rect x="3" y="3" width="18" height="18" stroke="#9a9aa3" stroke-width=".1" stroke-dasharray=".4 .4"/>'
             + '<circle cx="12" cy="12" r="9" stroke="#9a9aa3" stroke-width=".1" stroke-dasharray=".4 .4"/></svg>')
    def big(k):
        return f'<div style="position:relative;width:96px;height:96px">{grid_}<span style="position:absolute;inset:0;color:#eeeeee">{_svg(ICON_MAP[k][1], 96, 1.4, "vh-p-i")}</span></div>'
    cells = [("Outlined.Menu", "선 셋 — 위에서 아래로 긋는다"), ("Filled.Star", "켜질 때만 테 → 면(300 강조 감속)"),
             ("Outlined.Close", "바늘 ✕ — 굵기 0에서 가운데로 부푼 두 바늘"), ("Outlined.Check", "체크 — 왼쪽 아래에서 오른쪽 위로")]
    return ('<div class="v4-v vh-p-v"><div class="vh-p-kl">' + "".join(f'<div>{big(k)}<span>{t}</span></div>' for k, t in cells) + '</div></div>')


ICON_RULE = [
    "24dp 판 · 그림 자리 3–21dp(18dp) · 둥근 그림은 지름 18 원, 네모는 18 × 18 안.",
    "선은 한 굵기 1.4dp(24dp 기준). 작게 쓰면 광학 보정: 18dp 1.6 · 20dp 1.5 · 32dp 1.2 · 40dp 1.05.",
    "끝은 둥글게(round cap), 꺾임은 각지게(miter, 한계 4) — 은 세공처럼 각진 모서리 + 부드러운 끝.",
    "점은 선이 아니라 작은 찬 원(지름 2.3dp). 면은 「켜짐」 뜻일 때만(앱 Filled 아이콘 네 개 + 보내기).",
    "선은 읽는 차례(왼→오, 위→아래)로 그린다. 켜지는 순간(별 · 체크 · 저장됨 · 고정 핀)에만 300ms 강조 감속으로 그어지고, 그 밖에는 아이콘이 움직이지 않는다.",
    "닫기만 바늘 ✕(가운데가 부푼 두 바늘). 나머지는 같은 굵기 선 — 바늘 모양을 다른 아이콘에 번지지 않게.",
    "색: 2단 글(기본) · 1단 글(닫기 · 위 막대) · 앱 금(찬 별 · 고정 핀) · 앱 보라(보내기). 아이콘에 새 색을 더하지 않는다.",
]


# ═════════════════════════════ 토큰 구역 ═════════════════════════════
def _lum(h):
    h = h.lstrip("#")
    def ch(c):
        c = int(c, 16) / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(h[i:i + 2]) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def cr(a, b):
    la, lb = _lum(a), _lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def _tk(head, rows):
    return ('<table class="vh-p-tk"><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>")


TYPE = [
    ("2단 머리 위 줄", "명조 400 · 11.5sp · 자간 .06em", "9", "앱 부제 bodySmall 12sp(Components.kt:140)", '<span style="font:400 9px var(--fsr);letter-spacing:.06em;color:#9a9aa3">원고</span>'),
    ("화면 제목", "명조 400 · 19sp", "15", "titleLarge 명조 Bold 20sp(Theme.kt:152–166)", '<span style="font:400 15px var(--fsr)">연회 다음 날</span>'),
    ("시트 · 창 제목", "명조 400 · 20sp · 확인 창은 남청 붓질 띠", "16", "titleLarge", '<span style="font:400 16px var(--fsr)">새 프로젝트</span>'),
    ("서재 큰 제목", "명조 400 · 30sp", "23.5", "명조 Bold 30sp(LibraryShelf.kt:107–110)", '<span style="font:400 23.5px var(--fsr)">서재</span>'),
    ("목록 제목", "고딕 600 · 16sp / 프로젝트 줄 명조 400 16sp", "12.6", "titleMedium(Components.kt:225)", '<span style="font:600 12.6px var(--fs)">표지</span>'),
    ("본문 · 보조", "고딕 400 · 14sp / 행간 22", "11", "bodyMedium", '<span style="font:400 11px var(--fs);color:#b4b4b4">사진 · 아이콘 · 모래시계 색</span>'),
    ("메타", "고딕 400 · 12sp", "9.5", "MetaText(LibraryShelf.kt:117)", '<span style="font:400 9.5px var(--fs);color:#9a9aa3">오늘 9:41</span>'),
    ("알약 글", "명조 400 · 15sp", "12", "labelLarge 고딕 → 명조", '<span style="font:400 12px var(--fsr)">만들기</span>'),
    ("칩 · 칸 글", "고딕 500 · 13–14sp / 고르기 막대 고름 600 · 종류 칸 600", "10.3–11", "WikiListScreen · Segmented.kt:78", '<span style="font:500 10.3px var(--fs)">인물 <span style="color:#9a9aa3">4</span></span>'),
    ("큰 가는 숫자", "세리프 200 · 38sp", "30", "개요 요약(Overview.kt:607)", '<span class="v4-num" style="font-size:30px;color:#eeeeee">48</span>'),
]
SPACE = [(4, "아이콘과 글 · 칩 안"), (8, "부품 사이 · 메뉴 위아래"), (12, "카드 안 · 서재 칸 사이"), (14, "줄 그림과 글 · 알약 꼭짓점"),
         (16, "화면 좌우 · 줄 좌우"), (20, "묶음 이름 위"), (24, "시트 좌우 · 패널 머리")]
CORNER = [
    ("0", "시트 · 확인 창 · 메뉴 · 알림 · 카드 · 입력칸 · 찾기 칸 · 칩 · 고르기 막대 · 라디오 줄", "앱 4–28 → 0", "border-radius:0"),
    ("육각", "알약 단추 · 떠 있는 단추 — 양 끝 가로 14dp × 높이 절반", "앱 999 · 16 · 18 → 육각", "clip-path:polygon(14px 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,14px 100%,0 50%)"),
    ("12dp", "패널 항목 · 네모 단추(앱 그대로)", "앱 그대로", "border-radius:9.5px"),
    ("6dp", "서재 표지(앱 그대로)", "앱 그대로", "border-radius:4.7px"),
    ("원", "스위치 · 라디오 · 화자 원 · 보내기 · 아이콘 단추 물결(M3 그대로)", "앱 그대로", "border-radius:50%"),
]
STROKE = [
    ("머리카락 괘선", "1dp", "#3a3a3a / #d9d9d9", "줄 사이 · 카드 테 · 앞 칸 뒤 세로 괘선 — 꾸밈"),
    ("괘선(outline)", "1dp", "#606060 / #bbbbbb", "알림 괘선 · 시트 위 테 · 손잡이 — 꾸밈"),
    ("누르는 칸 테", "1dp", "#8c8c8c / #7a7a7a", "보조 알약 · 칩 · 입력칸 · 스위치 꺼짐 — 3:1 이상"),
    ("포커스 고리", "2dp(바깥 2dp 띄움)", "1단 글", "키보드 포커스 전부(H가 정한 값)"),
    ("입력 포커스", "2dp", "앱 보라 / M3 먹", "accentTextFieldColors 칸 / 그 밖 칸"),
    ("지금 막대", "3dp", "accentOnBand", "패널 지금 항목(앱 그대로)"),
    ("아이콘 선", "1.4dp @24", "—", "광학 보정 18 1.6 · 20 1.5 · 32 1.2"),
]
MOTION = [
    ("CvMotion.Short", "150ms", "표준 (.2,0,0,1)", "앱", "눌림 · 칩 고름 · 스위치 · 체크 · 알림 사라짐 · 메뉴 열림(H가 고름 — M3 메뉴 기본 120/75 대신)"),
    ("CvMotion.Medium", "300ms", "강조 감속 (.05,.7,.1,1)", "앱", "고른 면 옮김 · 숫자 바뀜 · 확인 창 · 아이콘 그어짐 · 물결"),
    ("CvMotion.Long", "450ms", "강조 감속", "앱", "시트 오름(H가 고름 — M3 시트 기본 대신)"),
    ("CvMotion.Moment", "900ms", "—", "앱", "화자 고리(Composer.kt:244) · 저장 빛(Blocks.kt:94–100)"),
    ("덮개", "열림 200 · 닫힘 150 · 흐림 16dp · .32 / .40", "—", "앱", "Backdrop.kt:60–64"),
    ("패널", "들어옴 300 강조 감속 · 나감 200 강조 가속", "—", "앱", "Root.kt:371–372"),
    ("화면 밀기", "앞으로 1/8 밀림 + 투명 300 · 나감 150 / 뒤로 300 + 200 강조 가속", "—", "앱", "Root.kt:407–413"),
    ("편집기", "단추 크기 200 · 크기 240 · 늦춤 60 · 바꿈 200", "—", "앱", "Util.kt:40–48 EditorMotion"),
    ("시트 내림", "300ms 강조 가속", "(.3,0,.8,.15)", "H가 고름", "CvMotion.Medium 값"),
    ("알림 괘선", "300 표준 + 글 150", "—", "새 효과", "괘선 사이 알림"),
    ("붓질 띠 그어짐", "150 뒤 300 표준", "—", "새 효과", "확인 창 제목"),
    ("알약 마름모 모임", "150 표준 · 2dp", "—", "새 효과", "알약 · 떠 있는 단추"),
]
BIG_APP = [
    ("사무소 열기 — 액체 은 녹음", 1800, 0, "HomeMelt.kt:193 · 저품질 960 / 거꾸로 1500 · 700", "—"),
    ("장 넘김 — 종이 물결", 960, 0, "Transitions.kt:43–47 · 거꾸로 700", "—"),
    ("패널 목적지 — 수은 막", 760, 0, "Transitions.kt:46 · 거꾸로 570 · LiquidNav.kt:44–45", "—"),
    ("기밀 서고 — 검은 해", 900, 0, "Transitions.kt:43–47 · 거꾸로 650 · 서고 안에서만(LiquidNav.kt:40–47)", "—"),
    ("저장", 900, 0, "Moments.kt:55–63 · 막지 않음(계속 쓸 수 있음)", "기다림 0"),
    ("은 줄 연결", 900, 630, "Moments.kt:55–63 LINK · 이름 창은 0.7 지점에", "630ms 뒤 이름 창"),
    ("단서", 700, 0, "Moments.kt:55–63", "—"),
    ("사건 해결 — 금 리본", 2150, 0, "Solved.kt · 머무름 1800 + 사라짐 350 · 눌러 닫기", "누르면 바로 닫힘"),
    ("밀랍 봉인", 1500, 0, "WaxSeal.kt:72–73 · 거꾸로 1100", "—"),
    ("시작 화면", 1950, 0, "Moments.kt:55–63 · 1600 + 겹침 350", "—"),
]
BIG_NEW = [
    ("시트 — 수은 막(서재 · 개요의 새 프로젝트 · 새 문서)", 450, 0, "CvMotion.Long과 같은 길이 · 시트 오름과 함께 끝남", "기다림 0"),
    ("보관 — 잉크 번짐(표지가 번지며 사라짐)", 450, 0, "알림은 번짐이 끝난 뒤", "되돌리기 = 투명 150"),
    ("새 블록 — 잉크 한 방울", 300, 0, "CvMotion.Medium · 보내기 뒤", "기다림 0"),
    ("위키 문서 열기 — 수은 막", 450, 0, "화면 밀기 300 대신", "기다림 0"),
]


def _tl(ms, wait=0, new=False):
    W = 2200
    w = ms / W * 100
    t = "".join(f'<s style="left:{x / W * 100:.2f}%"></s>' for x in (300, 600))
    b = f'<b style="left:{wait / W * 100:.2f}%"></b>' if wait else ""
    return f'<div class="vh-p-tl">{t}<i class="{"nw" if new else ""}" style="width:{w:.2f}%"></i>{b}</div>'


def big_table():
    head = ["큰 효과(화면 구역에서 셰이더로)", "길이", "0 — 300 — 600 — 2200ms", "근거", "기다림"]
    rows = [(n, f"{ms}ms", _tl(ms, w), r, wt) for n, ms, w, r, wt in BIG_APP]
    rows += [(f"{n} <em class='vh-p-na'>새 효과</em>", f"{ms}ms", _tl(ms, w, True), r, wt) for n, ms, w, r, wt in BIG_NEW]
    return _tk(head, rows)


COLORS = [
    ("1단 글 t1", "#eeeeee", "#202020"), ("2단 글 t2", "#b4b4b4", "#646464"), ("3단 글 t3", "#9a9aa3", "#6b6b6b"),
    ("누르는 칸 테", "#8c8c8c", "#7a7a7a"), ("괘선 outline", "#606060", "#bbbbbb"), ("머리카락 hairline", "#3a3a3a", "#d9d9d9"),
    ("보라 accent", "#C4B8F4", "#4B3AA6"), ("금 mark", "#C2AE98", "#76685A"), ("오류 error", "#F2B8B5", "#B3261E"),
]
BG = (("바탕", "#111111", "#F9F9F9"), ("판", "#191919", "#fcfcfc"), ("칸 면", "#222222", "#f0f0f0"))


def _sw2(c):
    return f'<span class="vh-p-sw2" style="background:{c}"></span><code>{c}</code>'


def color_table():
    head = ["토큰", "어둡게", "밝게", "대비(어둡게: 바탕 · 판 · 칸 면)", "대비(밝게: 바탕 · 판 · 칸 면)", "기준"]
    rows = []
    for n, d, l in COLORS:
        need = 3.0 if n in ("누르는 칸 테",) else (None if n.startswith(("괘선", "머리카락")) else 4.5)
        def cell(c, bgs):
            out = []
            for bg in bgs:
                v = cr(c, bg)
                mk = "" if need is None else (" ✓" if v >= need else " ✗")
                out.append(f"{v:.2f}{mk}")
            return " · ".join(out)
        rows.append((n, _sw2(d), _sw2(l), cell(d, [b[1] for b in BG]), cell(l, [b[2] for b in BG]),
                     "꾸밈 — 기준 없음" if need is None else f"{need}:1 이상"))
    rows.append(("보라 위 글 onAccent", _sw2("#1E1A36"), _sw2("#fcfcfc"), f"{cr('#1E1A36', '#C4B8F4'):.2f} ✓(보라 면 위)", f"{cr('#fcfcfc', '#4B3AA6'):.2f} ✓(보라 면 위)", "4.5:1"))
    rows.append(("주 알약 글", _sw2("#202020"), _sw2("#F4F1EA"), f"{cr('#202020', '#F4F1EA'):.2f} ✓(아이보리 위)", f"{cr('#F4F1EA', '#202020'):.2f} ✓(먹 위)", "4.5:1"))
    rows.append(("패널 지금 막대 accentOnBand", _sw2("#4B3AA6"), _sw2("#C4B8F4"), f"{cr('#4B3AA6', '#D7D5E4'):.2f} (bandSelection 위)", f"{cr('#C4B8F4', '#3A3842'):.2f} (bandSelection 위)", "3:1 — 앱 그대로"))
    rows.append(("패널 글 onBand", _sw2("#111111"), _sw2("#fcfcfc"), f"{cr('#111111', '#eeeeee'):.2f} ✓(띠 위)", f"{cr('#fcfcfc', '#202020'):.2f} ✓(띠 위)", "4.5:1"))
    return _tk(head, rows)


def tokens():
    t = _tk(["쓰임", "H 값", "300 틀 px", "앱 값", "견본"], [(a, b, c, d, f'<span style="display:inline-block;background:#111111;color:#eeeeee;padding:6px 10px">{e}</span>') for a, b, c, d, e in TYPE])
    s = _tk(["dp", "px", "쓰임", ""], [(f"{d}dp", px(d), u, f'<span class="vh-p-spx" style="width:{px(d) * 3}px"></span>') for d, u in SPACE])
    c = _tk(["모서리", "어디에", "앱과", "CSS"], [(a, b, x, f"<code>{y}</code>") for a, b, x, y in CORNER])
    st = _tk(["선", "굵기", "색", "어디에"], STROKE)
    mo = _tk(["작은 움직임", "길이", "곡선", "출처", "어디에"], MOTION)
    return (f'<div class="vh-p-icw"><h3>글자</h3>{t}<h3>간격(4dp 단위)</h3>{s}<h3>모서리</h3>{c}<h3>선</h3>{st}'
            f'<h3>작은 움직임 — 앱 CvMotion(Components.kt:79–88)이 기준</h3>{mo}'
            f'<h3>큰 효과 — 길이표(앱 값 / H가 더한 새 효과는 600ms 이하)</h3>{big_table()}'
            '<p class="vh-p-meta" style="font-size:11px">세로 붉은 선 = 다음 동작을 할 수 있는 때(기다림). 점선 막대 = H의 새 효과. 한 화면에 큰 효과는 하나 — 늘 도는 꾸밈은 없다. '
            '동작 줄이기: 큰 효과는 끝 장면 또는 투명 150, 작은 움직임은 즉시(Moments.kt REDUCED_FADE 150).</p>'
            f'<h3>색 — 브리프 4 「먼저 정해 두는 값」 + lilac-raven 테마</h3>{color_table()}</div>')


# ═════════════════════════════ 눌러 보기(이 구역 안에서만) ═════════════════════════════
JS = r"""
(function(){
var R=document.getElementById('vh-components'),I=document.getElementById('vh-icons');
if(!R)return;
var rmOn=function(){return document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches};
var cb=document.getElementById('vh-p-rm');
if(cb){cb.checked=document.body.classList.contains('rm');cb.addEventListener('change',function(){document.body.classList.toggle('rm',cb.checked)})}
var replay=function(el,c){el.classList.remove(c);void el.offsetWidth;el.classList.add(c)};
/* 물결(M3) — 누른 자리에서 300 표준, 떼면 150 투명 */
R.addEventListener('pointerdown',function(e){
  var p=e.target.closest('.v4-pill');if(p&&R.contains(p))p.classList.add('dn');
  var t=e.target.closest('.vh-p-tap');if(!t||!R.contains(t)||rmOn())return;
  var r=t.getBoundingClientRect(),d=Math.hypot(Math.max(e.clientX-r.left,r.right-e.clientX),Math.max(e.clientY-r.top,r.bottom-e.clientY))*2;
  var s=document.createElement('i');s.className='vh-p-rip';s.style.width=s.style.height=d+'px';
  s.style.left=(e.clientX-r.left-d/2)+'px';s.style.top=(e.clientY-r.top-d/2)+'px';t.appendChild(s);
  var up=function(){s.classList.add('out');setTimeout(function(){s.remove()},320);window.removeEventListener('pointerup',up);window.removeEventListener('pointercancel',up)};
  window.addEventListener('pointerup',up);window.addEventListener('pointercancel',up);
});
var undn=function(){R.querySelectorAll('.v4-pill.dn').forEach(function(p){p.classList.remove('dn')})};
window.addEventListener('pointerup',undn);window.addEventListener('pointercancel',undn);
/* 별: 켤 때 그어짐 300 강조 감속, 끌 때 즉시 */
R.querySelectorAll('[data-vh-star]').forEach(function(b){b.addEventListener('click',function(){
  var on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);b.classList.toggle('gd',on);
  b.setAttribute('aria-label',on?'즐겨찾기 해제':'즐겨찾기에 추가');
  var f=b.querySelector('.fl');if(f)f.style.opacity=on?'':'0';
  if(on)replay(b,'vh-p-drgo');else b.classList.remove('vh-p-drgo');
})});
/* 저장 상태: 저장 중 → 저장됨(✓ 그어짐) */
R.querySelectorAll('[data-vh-save]').forEach(function(s){s.addEventListener('click',function(){
  if(s.dataset.busy)return;s.dataset.busy=1;var ok=s.innerHTML,sy=s.parentNode.parentNode.parentNode.querySelector('.vh-p-save:not([data-vh-save])');
  if(sy){s.innerHTML=sy.innerHTML}
  setTimeout(function(){s.innerHTML=ok;replay(s,'vh-p-drgo');delete s.dataset.busy},900);
})});
/* 칩 */
R.querySelectorAll('[data-vh-chips]').forEach(function(g){g.addEventListener('click',function(e){
  var c=e.target.closest('[data-vh-chip]');if(!c)return;
  g.querySelectorAll('[data-vh-chip]').forEach(function(x){x.classList.toggle('on',x===c);x.setAttribute('aria-pressed',x===c)});
})});
/* 고른 면 옮김(종류 칸 · 고르기 막대) */
var place=function(g,b){var th=g.querySelector('.vh-p-thumb');if(!th||!b)return;th.style.width=b.offsetWidth+'px';th.style.transform='translateX('+(b.offsetLeft-th.offsetLeft)+'px)'};
R.querySelectorAll('[data-vh-slide]').forEach(function(g){
  var th=g.querySelector('.vh-p-thumb');if(th){th.style.transition='none';place(g,g.querySelector('button.on'));void th.offsetWidth;th.style.transition=''}
  g.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||g.classList.contains('is-off'))return;
    g.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});place(g,b)});
});
/* 라디오 묶음 */
R.querySelectorAll('[data-vh-rg]').forEach(function(g){g.addEventListener('click',function(e){
  var r=e.target.closest('[data-vh-r]');if(!r)return;g.querySelectorAll('[data-vh-r]').forEach(function(x){x.classList.toggle('on',x===r)});
  g.querySelectorAll('.vh-p-rad').forEach(function(x){x.classList.toggle('on',x.closest('[data-vh-r]')===r)});
})});
/* 스위치 · 체크 줄 */
R.querySelectorAll('[data-vh-tg]').forEach(function(t){t.addEventListener('click',function(){
  var s=t.querySelector('.vh-p-swc');if(s)s.classList.toggle('on');else t.classList.toggle('on');
})});
/* 패널 지금 항목 */
R.querySelectorAll('[data-vh-pg]').forEach(function(g){g.addEventListener('click',function(e){
  var p=e.target.closest('[data-vh-pi]');if(!p)return;g.querySelectorAll('[data-vh-pi]').forEach(function(x){x.classList.toggle('on',x===p)});
})});
/* 화자 */
R.querySelectorAll('[data-vh-av]').forEach(function(g){g.addEventListener('click',function(e){
  var a=e.target.closest('[data-vh-a]');if(!a)return;g.querySelectorAll('[data-vh-a]').forEach(function(x){x.classList.toggle('on',x===a)});
})});
/* 큰 숫자 바뀜 */
R.querySelectorAll('[data-vh-num]').forEach(function(b){b.addEventListener('click',function(){
  var f=b.closest('.vh-p-hf').querySelector('[data-vh-count]'),o=f.querySelector('i:last-child'),n=parseInt(o.textContent,10)+1;
  f.querySelectorAll('i.old').forEach(function(x){x.remove()});o.classList.add('old');
  var i=document.createElement('i');i.textContent=n;f.appendChild(i);setTimeout(function(){o.remove()},320);
})});
/* 찾기 칸 ✕ */
R.querySelectorAll('[data-vh-q]').forEach(function(q){var c=q.parentNode.querySelector('[data-vh-clr]');
  q.addEventListener('input',function(){c.style.visibility=q.value?'visible':'hidden'});
  c.addEventListener('click',function(e){e.preventDefault();q.value='';c.style.visibility='hidden';q.focus()});
});
/* 서재: ⋮ 메뉴 → 보관 → 잉크 번짐 자리(표지 사라짐) → 괘선 알림 → 되돌리기 */
R.querySelectorAll('.vh-p-phmenu').forEach(function(ph){
  var mn=ph.querySelector('[data-vh-mn]'),to=ph.querySelector('[data-vh-toast]'),cv=ph.querySelector('[data-vh-cv="0"]'),tm;
  mn.classList.add('on');
  ph.querySelector('[data-vh-menu]').addEventListener('click',function(){mn.classList.toggle('on');replay(mn,'anim')});
  ph.querySelector('[data-vh-arch]').addEventListener('click',function(){
    mn.classList.remove('on');cv.classList.remove('back');cv.classList.add('gone');
    setTimeout(function(){to.classList.remove('off');replay(to.parentNode,'vh-p-tgo')},rmOn()?0:450);
    clearTimeout(tm);tm=setTimeout(function(){to.classList.add('off')},6000);
  });
  ph.querySelector('[data-vh-undo]').addEventListener('click',function(){
    clearTimeout(tm);to.classList.add('off');cv.classList.remove('gone');cv.classList.add('back');
  });
});
/* 시트 · 확인 창: 다시 보기 / 닫기 */
R.querySelectorAll('[data-vh-ov]').forEach(function(ov){
  var ph=ov.parentNode,kind=ov.dataset.vhOv==='sh'?['vh-p-shgo','vh-p-shout']:['vh-p-dgo','vh-p-dout'];
  var open=function(){ov.classList.remove('hid',kind[1]);replay(ov,kind[0])};
  ov.querySelectorAll('[data-vh-close]').forEach(function(b){b.addEventListener('click',function(){
    ov.classList.remove(kind[0]);ov.classList.add(kind[1]);setTimeout(function(){ov.classList.add('hid')},rmOn()?150:(kind[0]==='vh-p-shgo'?300:150));
  })});
  var ag=ph.querySelector('[data-vh-again]');if(ag)ag.addEventListener('click',open);
  ov._open=open;
});
/* 화면에 들어오면 한 번: 시트 · 창 · 알림 */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;
  if(e.target._open)e.target._open();io.unobserve(e.target)})},{threshold:.5});
R.querySelectorAll('[data-vh-ov]').forEach(function(o){io.observe(o)});
/* 아이콘: 누르면 그리는 차례, 켜짐 아이콘은 들어올 때 한 번 */
if(I){I.addEventListener('click',function(e){var c=e.target.closest('[data-vh-ic]');if(c)replay(c,'go')});
  var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){replay(e.target,'go');io2.unobserve(e.target)}})},{threshold:.6});
  I.querySelectorAll('[data-vh-auto]').forEach(function(c){io2.observe(c)});}
})();
"""

CSS += r"""
.vh-p-ct{display:inline-grid;overflow:hidden;vertical-align:bottom}
.vh-p-ct>i{grid-area:1/1;font-style:normal;animation:vh-p-up .3s %EASE_D% both}
.vh-p-ct>i:only-child{animation:none}
.vh-p-ct>i.old{animation:vh-p-out .15s linear both}
@keyframes vh-p-up{from{transform:translateY(60%);opacity:0}}
@keyframes vh-p-out{to{opacity:0;transform:translateY(-30%)}}
body.rm .vh-p-si.gone{animation:vh-p-fade .15s linear reverse both}
""".replace("%EASE_D%", EASE_D)


# ═════════════════════════════ 구역 ═════════════════════════════
COMPONENT_PLATES = [p_topbar, p_buttons, p_iconbtn, p_fab, p_chips, p_seg, p_rows, p_panel, p_fields, p_controls, p_misc, p_other, p_toasts]

DIFF = [
    "모서리 0: 시트 · 확인 창 · 메뉴 · 알림 · 카드 · 입력칸 · 찾기 칸 · 칩 · 고르기 막대 · 라디오 줄. 알약 · 떠 있는 단추만 육각. 패널 · 표지 · 스위치 · 라디오 · 화자 원은 앱 그대로.",
    "목록 줄 · 패널 · 스위치 · 체크 · 라디오는 앱 그대로 — H의 개성은 「누른 순간」에 둔다(조용한 정지 화면 + 움직이는 순간).",
    "새 작은 효과 여섯: 알림 괘선 그어짐 · 확인 창 붓질 띠 그어짐 · 알약 마름모 모임 · 켜짐 아이콘 그어짐 · 고른 면 옮김 · 숫자 바뀜. 모두 CvMotion 값(150 / 300).",
    "큰 숫자는 금이 아니라 1단 글(브리프 4: 금은 즐겨찾기 별 · 쓰는 중 점 · 정보 상자 금 선 · 사건 시점에만).",
    "서재 글자표 CIVILIGHT는 앱이 금(Cv.colors.mark)으로 칠하지만 H는 2단 글 — 금 사용처 4곳 규칙을 따름.",
    "메뉴 열림은 CvMotion.Short 150 표준(M3 메뉴 기본 120 / 75 대신) · 시트는 Long 450 강조 감속 / 내림 300 강조 가속(H가 고른 값).",
]


def _comp_notes():
    return ('<div class="vh-p-icw" style="margin-top:20px"><h3>휴대폰 견본 — 부품이 실제 흐름에서 움직이는 모습(어둡게 · 밝게)</h3>' + phones()
            + '<h3>앱 부품 → H 대응</h3>' + map_table()
            + '<h3>일부러 다르게 한 것</h3><ul>' + "".join(f"<li>{x}</li>" for x in DIFF) + '</ul></div>')


SECTIONS = [
    {"id": "vh-components", "nav": "H 부품",
     "title": "H 부품 — 앱이 쓰는 모든 부품과 상태(어둡게 · 밝게)",
     "lede": "부품마다 기본 · 눌림 · 고름 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중을 앱에 있는 것만 그렸다. 판 아래 표 = dp · sp · 300 틀 px · 색 토큰 · 앱 파일:줄, 「누르면」 줄 = 작은 움직임(CvMotion)과 그 뒤 이어지는 큰 효과. 「눌러 보기」 칸은 실제로 누를 수 있다.",
     "pre": ctlbar(),
     "items": [f() for f in COMPONENT_PLATES],
     "notes": _comp_notes()},
    {"id": "vh-icons", "nav": "H 아이콘",
     "title": f"H 아이콘 — 앱 아이콘 {len(ICONS)}개를 한 선 규칙으로",
     "lede": "칸마다 앱에서의 쓰임(이름)과 앱 Material 이름. 칸을 누르면 선이 그려지는 차례가 보인다 — 앱에서 실제로 그어지는 것은 켜지는 순간의 별 · 체크 · 저장됨 · 고정 핀뿐(들어올 때 한 번 재생).",
     "pre": '<ul class="vh-p-rule">' + "".join(f"<li>{x}</li>" for x in ICON_RULE) + '</ul>' + keyline(),
     "items": [],
     "notes": ('<div class="vh-p-icw"><h3>어둡게 · 먹 #111111</h3>' + icon_grid(True) + '<h3>밝게 · #F9F9F9</h3>' + icon_grid(False)
               + '<h3>크기별 광학 보정(1:1 px)</h3>' + icon_sizes(True) + icon_sizes(False)
               + '<p class="vh-p-meta" style="font-size:11px">빠진 것: 앱 실행 아이콘 · 알림 막대 아이콘(core/brand 그림 파일 — 이 규칙 밖). 알림 막대 「웹 연결」 아이콘은 Link와 같은 꼴.</p></div>')},
    {"id": "vh-tokens", "nav": "H 토큰",
     "title": "H 토큰 — 글자 · 간격 · 모서리 · 선 · 움직임 · 색",
     "lede": "300 틀 px = dp × 0.79. 움직임은 앱 CvMotion이 기준이고, H가 더한 큰 효과는 600ms를 넘기지 않는다. 대비는 WCAG 계산(✓ = 기준 통과).",
     "items": [],
     "notes": tokens() + f"<script>{JS}</script>"},
]

CSS += """
.vh-p-rule{margin:8px 0 14px;padding-left:18px;font-size:12.5px;line-height:1.7;color:var(--ink2);max-width:980px}
"""

CSS = CSS.replace("%BAND_L%", BAND_L).replace("%EASE_D%", EASE_D).replace("%EASE_A%", EASE_A).replace("%EASE_S%", EASE_S)
