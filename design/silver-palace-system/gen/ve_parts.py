"""4판 변형 E 「화면마다 제 장면」 — 부품 · 아이콘 · 토큰 (gen/variant.py e --only ve_parts).

세 구역
1. ve-components — 앱이 쓰는 부품 전부, 상태(기본 · 눌림 · 고름 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중)를 어둡게(먹 #111111) · 밝게(#F9F9F9) 나란히.
   공통 문법은 넷만(2단 머리 · 육각 알약 · 괘선 알림 · 바늘 ✕) — 나머지 앱 부품은 앱 모양 · 앱 색 그대로.
   화면별 장면 부품 판은 「쓰는 화면」을 하나씩 적는다: 원고(대화 자막 · 세로 선택지 행) · 추리 보드(단서판) · 위키(기록 종이 + 머리 띠)
   · 서재 · 개요(의뢰 목록 행 + 큰 가는 숫자 · 덮개 패널 ▶ + 남청 띠) · 펼친 화면 패널(캐릭터 레일 + 남청 빛 꼬리).
2. ve-icons      — 앱 코드의 Icons.* 전부(디버그 폴더 제외, 생성할 때 개수 확인)를 이 변형의 선 「가는 자막 펜」으로.
3. ve-tokens     — 글꼴 · 간격 · 모서리 · 선 · 움직임(브리프 3 E 절 ve.*) · 색(대비는 생성할 때 계산).

E의 값(브리프 3): 바탕 #111111 · 판 #1a1a1a / 밝게 #F9F9F9 · 판 #FFFFFF. 앱 상태 색 전부 그대로(입력 포커스 · 체크 · 분류 라디오 · 고른 블록 · 노드 · 보내기
· 지금 화자 = 앱 보라, 설정 라디오 · 스위치 = 먹, 링크 = 앱 link, 즐겨찾기 별 · 쓰는 중 · 인포박스 선 = 앱 금, 덮개 = 검정 .32 하나 — 흐림 못 쓰는 기기만 .40).

앱 코드에서 확인한 것(앱 저장소 · 읽기만, 파일:줄):
- core/designsystem Components.kt — CvMotion 79–88 · CvIcons 91–113 · CvTopBar 121–145(64dp 135, 제목 titleLarge 141, 아래 줄 bodySmall 142)
  · BackButton 148 · MenuButton 153 · CvFab 160–177(흰 면 + 머리카락 테 16dp) · Avatar 181–199 · ListRow 203–235(56dp) · SectionLabel 238–243
  · Hairline 246 · CvCard 250–266 · SearchField 269–294(999dp · 「검색어 삭제」 282) · EmptyState 297–308 · SaveStatus 312–323
- core/designsystem Segmented.kt 40–86(홈 3dp · 끔 0.38) · Theme.kt 152–166(글꼴) · 169–173(ScriptText) · 212–218(모양 4/8/16/24/28)
- core/ui Overlays.kt 136(확인 창) · 175(시트) · 203(메뉴) · NewDocSheet.kt 112–120(accentTextFieldColors = 보라) · Events.kt 139–141(체크 보라)
- core/effects backdrop/Backdrop.kt 59–65(덮개 .32 / .40 · 열기 200 · 닫기 150)
- feature/home Common.kt 55–67(스낵바: surfaceContainer · 14dp · 동작 글 보라) · 72–98(ConfirmDialog · inkButton) · Library.kt 192(보관 알림 + 되돌리기)
  · 396–400(삭제 확인 글) · LibraryShelf.kt 102–112(「진행 중 N · 보관 M」) · LibraryLists.kt 103–128(ProjectRow) · Overview.kt 602–660(분류 목록 · 「장 3 · 블록 48」 607)
  · 695–730(CatRow 60dp · 아이콘 칸 36dp)
- feature/settings EffectsContent.kt 228–247(RadioRow: 보라 2dp 테 + accentContainer, 라디오는 기본 먹) · 281–297(SwitchRow)
- feature/wiki WikiListScreen.kt 120–138(찾기 · 분류 칩) · Dialogs.kt 178(분류 라디오 보라) · PageParts.kt 106–160(머리: 제목 headlineMedium · 금 별 · 소속 링크)
  · 209–218(태그 칩 라일락) · 228–325(인포박스: 위 2dp 금 선 · 머리 띠 · 행) · 327–361(행 84dp 라벨 · 링크 · 금) · PageDetailScreen.kt 374–376(위 막대 「위키 · 분류」)
- feature/scenario Blocks.kt 71–171(블록: 고름 보라 1.5dp · 들림 1.01배 + 그림자 8dp · 저장 순간 발광 .16 → 0, 900ms) · 173–200(대사 · 지침 · 장면)
  · 202–233(링크) · Pickers.kt 54–111(화자 메뉴: 「이 장의 화자 · 최근 쓴 순」 · 「인물」 · 「이름 없음」 · 「새 인물…」 · 지금 화자 ✓ 보라 · 48dp)
  · Portraits.kt 36–55 · Composer.kt 145–152(모드 막대) · 215–224(보내기 보라 원) · 228–266(화자 단추 보라 고리 · 바뀌면 한 번 퍼짐) · Util.kt 34(「이름 없음」)
- feature/mindmap MapCanvas.kt 216–290(점 격자 · 선 = subtle, 1.5dp / 고른 노드 쪽 2.5dp, 실선 + 화살촉 7dp = 관계, 점선 = 각주 · 분기) · 438(분기 마름모)
  · 452–530(노드: 문서 12dp · 장 4dp · 메모 = 테 없는 글 상자 · 각주 = 점선 상자 · 분기 = 마름모 · 고름 = 보라 2dp + 옅은 보라 면 · 없는 문서 = 점선 + LinkOff)
  · 532–542(관계 이름표 = link 글 · 999dp) · MapLogic.kt 53–61(문서 168×56 · 각주 152×48 · 분기 152×80 · 메모 폭 200) · 118–124(역할 이름)
- app ProjectPanel.kt 100–200(프로젝트 패널) · 206–249(앱 패널) · 253–275(PanelSquare 40dp) · 277–320(PanelItem: 지금 = 보라 3dp 막대 + bandSelection)
  · 327–388(PanelLabel · PanelDoc: 금 장 번호 · 「쓰는 중」 구슬)
- core/data assets/themes/lilac-raven.theme.json(색 · 모양 · surfaceMap: 패널 · 장면 블록 = 반대 색 띠)

게임 근거: research/sp-v4-whole-ui-grammar.md 2절(2단 머리 5곳 · 육각 알약 5곳 · 괘선 알림 4곳 · 바늘 ✕ 3곳 이상 · 큰 가는 숫자 7곳 · 의뢰 목록 ▶ + 남청 띠 ·
짙은 반투명 행 + 1px 테 3곳 · 읽는 것은 종이 + 짙은 머리 띠 4곳) · 3절(한 화면 부품: 단서판 · 대화 · 캐릭터 레일). 게임 캡처는 넣지 않는다(© Elementa Games).
"""
import json
import math

from base import IC, phone, torn_clip
from v4_kit import art  # noqa: F401  (표지 · 프로필 그림 — 이 변형은 붓질 띠를 쓰지 않는다)
from v3_manuscript import PORTRAIT   # 견본 인물 → 프로필 그림(읽기만)

USES_DM = False
K = 0.79   # 380dp → 300px

EASE_D = "cubic-bezier(.05,.7,.1,1)"    # 강조 감속(CvMotion.EmphasizedDecelerate)
EASE_A = "cubic-bezier(.3,0,.8,.15)"    # 강조 가속(CvMotion.EmphasizedAccelerate)
EASE_S = "cubic-bezier(.2,0,0,1)"       # 표준(CvMotion.Standard)


def px(dp):
    v = dp * K
    return f"{v:.0f}" if abs(v - round(v)) < .05 else f"{v:.1f}"


# ═════════════════════════════ 아이콘 — 「가는 자막 펜」 ═════════════════════════════
# 24dp 격자 · 살아 있는 칸 3.5–20.5. 한 굵기 1.25dp(24dp 기준 — 작게 쓸수록 굵게 광학 보정), 끝 · 꺾임 둥글게, 네모 귀 1–1.5 둥글림,
# 점 = 작은 찬 원. 이음 그림(Hub)의 끝만 작은 빈 원 — 추리 보드 「양 끝 원 점선」과 같은 말. 앱이 찬 그림을 쓰는 곳만 채운다.
# 닫기 = 4판 공통 바늘 ✕(채운 모양, 키트 v4_x와 같은 꼴).
SW = {14: 1.6, 18: 1.45, 20: 1.35, 24: 1.25, 32: 1.1, 40: 1.0}


def _sw(dp):
    for k in (14, 18, 20, 24, 32):
        if dp <= k + 1:
            return SW[k]
    return SW[40]


def P(d):
    return f'<path d="{d}"/>'


def F(d):
    return f'<path d="{d}" fill="currentColor" stroke="none"/>'


def C(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'


def D(x, y, r=1.2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>'


def O(x, y, r=1.8):
    return f'<circle cx="{x}" cy="{y}" r="{r}"/>'


def RR(x, y, w, h, r=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'


def _gear():
    pts = []
    n = 8
    for i in range(n):
        t = i * 2 * math.pi / n
        for r, da in ((6.4, -.36), (8.6, -.2), (8.6, .2), (6.4, .36)):
            pts.append((12 + r * math.cos(t + da), 12 + r * math.sin(t + da)))
    return '<path d="M' + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + 'z"/>' + C(12, 12, 3)


_STAR = "M12 3.6l2.55 5.3 5.85.8-4.25 4.05 1.05 5.8L12 16.75l-5.2 2.8 1.05-5.8L3.6 9.7l5.85-.8z"
_NEEDLE = ('<path d="M3.4 3.4L13 11 20.6 20.6 11 13z" fill="currentColor" stroke="none"/>'
           '<path d="M20.6 3.4L13 13 3.4 20.6 11 11z" fill="currentColor" stroke="none"/>'
           '<path d="M12 7.6l.9 3.5 3.5.9-3.5.9-.9 3.5-.9-3.5-3.5-.9 3.5-.9z" fill="currentColor" stroke="none"/>')
_BIN = "M4 6.5h16M9.5 6.5v-2a1 1 0 0 1 1-1h3a1 1 0 0 1 1 1v2M6 6.5l.9 13a1 1 0 0 0 1 .9h8.2a1 1 0 0 0 1-.9l.9-13"
_CLOUD = "M7.2 18.5a4.2 4.2 0 0 1-.4-8.4 5.6 5.6 0 0 1 10.8 1.3 3.6 3.6 0 0 1-.2 7.1z"
_PIN = "M9 3.5h6l-.8 5.3 3.3 3.7a.6.6 0 0 1-.45 1H6.95a.6.6 0 0 1-.45-1l3.3-3.7z"
_PERSON = C(12, 8, 3.6) + P("M4.8 20c.7-3.7 3.6-6 7.2-6s6.5 2.3 7.2 6")
_BOX = RR(3.5, 4, 17, 4.5, 1) + P("M5 8.5V19a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8.5")
_OPEN = P("M14 4h6v6M20 4l-8.5 8.5M18 13.5V19a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5.5")
_SEND = "M4 4.5l16.5 7.5L4 19.5l2.2-7.5z"

# (앱 이름, 쓰는 곳(앱 이름), 그림, 앱 색 — ""(글색) · "gd"(앱 금) · "ac"(앱 보라))
ICONS = [
    # ── 화면 틀 · 공통 동작
    ("Outlined.Menu", "사이드 패널 ≡", P("M4 7h16M4 12h16M4 17h16"), ""),
    ("AutoMirrored.Outlined.ArrowBack", "뒤로", P("M19.5 12H4.8M10.5 6.2L4.8 12l5.7 5.8"), ""),
    ("Outlined.Add", "새 문서 · 분류 추가 · 항목 추가", P("M12 4.5v15M4.5 12h15"), ""),
    ("Outlined.Close", "닫기 · 취소 · 검색어 삭제(바늘 ✕)", _NEEDLE, ""),
    ("Outlined.Search", "찾기", C(10.5, 10.5, 6.2) + P("M15 15l5.5 5.5"), ""),
    ("Outlined.Bookmark", "표식(CvIcons.Mark)", P("M7.5 3.5h9a1 1 0 0 1 1 1v16L12 16.3l-5.5 4.2v-16a1 1 0 0 1 1-1z"), ""),
    ("Outlined.MoreVert", "더 보기 ⋮", D(12, 5.5, 1.5) + D(12, 12, 1.5) + D(12, 18.5, 1.5), ""),
    ("Outlined.Check", "고름 ✓ · 지금 화자 ✓(보라)", P("M5 12.5l4.5 4.5L19 7.5"), "ac"),
    ("Filled.Check", "앱 아이콘 고름 ✓", '<path d="M5 12.5l4.5 4.5L19 7.5" stroke-width="2.3"/>', ""),
    ("Filled.CheckCircle", "고른 테마(먹)", '<circle cx="12" cy="12" r="8.8" fill="currentColor" stroke="none"/><path class="ko" d="M8 12.3l2.8 2.8 5.2-5.4"/>', ""),
    ("Outlined.ChevronRight", "다음 ›", P("M9.5 5.5L16 12l-6.5 6.5"), ""),
    ("Outlined.ChevronLeft", "이전 ‹", P("M14.5 5.5L8 12l6.5 6.5"), ""),
    ("AutoMirrored.Outlined.KeyboardArrowRight", "줄 끝 ›(분류 · 설정)", P("M10 7.2l4.8 4.8-4.8 4.8"), ""),
    ("Outlined.KeyboardArrowUp", "위로(인포박스 · 블록)", P("M7.5 14l4.5-4.5 4.5 4.5"), ""),
    ("Outlined.KeyboardArrowDown", "아래로(인포박스 · 블록)", P("M7.5 10l4.5 4.5 4.5-4.5"), ""),
    ("Outlined.ExpandMore", "펼치기", P("M6 9l6 6 6-6"), ""),
    ("Outlined.ExpandLess", "접기", P("M6 15l6-6 6 6"), ""),
    ("Outlined.ArrowDropDown", "고르기 ▾(종류 · 시점)", F("M7 10h10l-5 5.5z"), ""),
    ("Outlined.ArrowUpward", "앞으로 옮기기 · 위로 옮기기", P("M12 19.5v-15M6.5 10L12 4.5l5.5 5.5"), ""),
    ("Outlined.ArrowDownward", "뒤로 옮기기 · 아래로 옮기기", P("M12 4.5v15M6.5 14l5.5 5.5 5.5-5.5"), ""),
    ("Outlined.DragIndicator", "끌기 손잡이", "".join(D(x, y, 1.4) for x in (9, 15) for y in (6, 12, 18)), ""),
    ("Outlined.Edit", "고치기 · 수정 중", P("M4.5 19.5l1-4L15.6 5.4a1.5 1.5 0 0 1 2.1 0l.9.9a1.5 1.5 0 0 1 0 2.1L8.5 18.5zM13.8 7.2l3 3"), ""),
    ("Outlined.DriveFileRenameOutline", "장 제목 바꾸기", P("M4.5 17v-3l9-9 3 3-9 9zM11.5 20h9"), ""),
    ("Outlined.Restore", "처음 값으로", P("M4.8 12a7.2 7.2 0 1 1 2.1 5.1M4.8 12l-2-2M4.8 12l2-2M12 8v4.4l3 1.8"), ""),
    # ── 사무소 · 서재 · 패널
    ("Outlined.HourglassEmpty", "사무소 · 사건", P("M6.5 3.5h11M6.5 20.5h11M8 3.5v3l4 5.5-4 5.5v3M16 3.5v3L12 12l4 5.5v3"), ""),
    ("Outlined.AutoStories", "서재 · 용어", P("M12 6.6C9.8 5 6.8 4.6 3.5 5.2v13.4c3.3-.6 6.3-.2 8.5 1.4 2.2-1.6 5.2-2 8.5-1.4V5.2C17.2 4.6 14.2 5 12 6.6zM12 6.6V20"), ""),
    ("Outlined.Dashboard", "개요", RR(4, 4, 7, 9, 1) + RR(13, 4, 7, 5, 1) + RR(13, 11, 7, 9, 1) + RR(4, 15, 7, 5, 1), ""),
    ("Outlined.EditNote", "원고", P("M4 7h11M4 11h11M4 15h6M13 20v-2.6l5.6-5.6a1.3 1.3 0 0 1 1.8 0l.8.8a1.3 1.3 0 0 1 0 1.8L15.6 20z"), ""),
    ("Outlined.AccountTree", "추리 보드 · 분기 추가", RR(3.5, 4, 6, 5, 1) + RR(14.5, 9.5, 6, 5, 1) + RR(14.5, 16, 6, 4.5, 1) + P("M6.5 9v9.2h8M6.5 12h8"), ""),
    ("Outlined.Article", "위키(패널)", RR(4.5, 3.5, 15, 17) + P("M8 8h8M8 12h8M8 16h5"), ""),
    ("AutoMirrored.Outlined.LibraryBooks", "조사 수첩", RR(7.5, 3.5, 13, 13) + P("M3.5 7.5V19a1.5 1.5 0 0 0 1.5 1.5h11.5M10.5 7.5h6.5M10.5 10.5h6.5M10.5 13.5h4"), ""),
    ("Outlined.Lock", "기밀 서고 · 잠김", RR(5.5, 10.5, 13, 10) + P("M8.2 10.5V8a3.8 3.8 0 0 1 7.6 0v2.5") + D(12, 15.5, 1.3), ""),
    ("Outlined.LockOpen", "기밀 해제 · 열기", RR(5.5, 10.5, 13, 10) + P("M8.2 10.5V8a3.8 3.8 0 0 1 7.4-1.2") + D(12, 15.5, 1.3), ""),
    ("Outlined.Fingerprint", "지문으로 열기", P("M5.5 8.5a8 8 0 0 1 13 0M6.5 18.5a10 10 0 0 1-.8-5.5 6.3 6.3 0 0 1 12.6 0M9.4 20.3a12 12 0 0 1-.9-7.3 3.5 3.5 0 0 1 7 0c0 2.3.3 4.3 1 6M12 13c0 3 .5 5.4 1.6 7.4"), ""),
    ("Outlined.QrCodeScanner", "웹에 연결", P("M3.5 8V5a1.5 1.5 0 0 1 1.5-1.5h3M16 3.5h3A1.5 1.5 0 0 1 20.5 5v3M20.5 16v3a1.5 1.5 0 0 1-1.5 1.5h-3M8 20.5H5A1.5 1.5 0 0 1 3.5 19v-3")
     + RR(7.5, 7.5, 3.5, 3.5, .6) + RR(13, 7.5, 3.5, 3.5, .6) + RR(7.5, 13, 3.5, 3.5, .6) + D(14.8, 14.8, 1.4), ""),
    ("Outlined.Link", "웹과 연결됨 · 연결", P("M10.4 13.6a3.8 3.8 0 0 0 5.4 0l3.3-3.3a3.8 3.8 0 0 0-5.4-5.4l-1.3 1.3M13.6 10.4a3.8 3.8 0 0 0-5.4 0l-3.3 3.3a3.8 3.8 0 0 0 5.4 5.4l1.3-1.3"), ""),
    ("Outlined.LinkOff", "없는 문서 · 연결 끊기", P("M13.6 6.4l.2-.2a3.8 3.8 0 0 1 5.4 5.4l-1.6 1.6M10.4 17.6l-.2.2a3.8 3.8 0 0 1-5.4-5.4l1.6-1.6M4 4l16 16"), ""),
    ("Outlined.Wifi", "같은 와이파이", P("M3 9.6a13 13 0 0 1 18 0M6 12.9a8.6 8.6 0 0 1 12 0M9 16.1a4.2 4.2 0 0 1 6 0") + D(12, 19, 1.4), ""),
    ("Outlined.Tune", "앱 설정 · 보정", P("M4 7h9M17 7h3M4 17h3M11 17h9") + C(15, 7, 2) + C(9, 17, 2), ""),
    ("Outlined.Settings", "프로젝트 설정 · 설정", _gear(), ""),
    ("Outlined.StarOutline", "즐겨찾기", P(_STAR), ""),
    ("Filled.Star", "즐겨찾기 됨(앱 금)", F(_STAR), "gd"),
    ("Outlined.Star", "분류 아이콘 「별」(Material은 찬 별)", F(_STAR), ""),
    # ── 파일 · 정리
    ("Outlined.Archive", "보관", _BOX + P("M12 11.5v5.5M9.6 14.6l2.4 2.4 2.4-2.4"), ""),
    ("Outlined.Unarchive", "보관 해제 · 되돌리기", _BOX + P("M12 17v-5.5M9.6 13.9l2.4-2.4 2.4 2.4"), ""),
    ("Outlined.Inventory2", "보관한 문서 · 보관한 장", _BOX + P("M9.5 12h5"), ""),
    ("Outlined.Delete", "삭제", P(_BIN) + P("M10 10.5v6.5M14 10.5v6.5"), ""),
    ("Outlined.DeleteOutline", "삭제(블록 · 노드)", P(_BIN), ""),
    ("Outlined.DeleteForever", "영구 삭제", P(_BIN) + P("M9.8 11l4.4 5.6M14.2 11l-4.4 5.6"), ""),
    ("Outlined.IosShare", "파일로 내보내기", P("M12 3.5v11M8.3 7.2L12 3.5l3.7 3.7M8.5 10h-2a1 1 0 0 0-1 1v8.5a1 1 0 0 0 1 1h11a1 1 0 0 0 1-1V11a1 1 0 0 0-1-1h-2"), ""),
    ("Outlined.FileOpen", "파일 열기 · 테마 파일 열기", P("M13.5 3.5h-7a1 1 0 0 0-1 1v15a1 1 0 0 0 1 1h6M13.5 3.5V8H18M13.5 3.5L18 8v4.5M15 17h5.5M18 14.5l2.5 2.5-2.5 2.5"), ""),
    ("Outlined.Description", "문서 · 라이선스", P("M6.5 3.5H14l4.5 4.5v11.5a1 1 0 0 1-1 1h-11a1 1 0 0 1-1-1v-15a1 1 0 0 1 1-1zM14 3.5V8h4.5M9 12.5h6M9 16h6"), ""),
    ("Outlined.OpenInNew", "열기(링크 블록 · 프로젝트 메뉴)", _OPEN, ""),
    ("AutoMirrored.Outlined.OpenInNew", "열기(노드 · 바깥 링크) — 위와 같은 꼴", _OPEN, ""),
    ("Outlined.ContentCopy", "복사(색 코드)", RR(8.5, 8.5, 11, 12) + P("M15.5 8.5V5A1.5 1.5 0 0 0 14 3.5H5A1.5 1.5 0 0 0 3.5 5v10A1.5 1.5 0 0 0 5 16.5h3.5"), ""),
    # ── 저장 · 알림
    ("Outlined.CloudDone", "저장됨", P(_CLOUD) + P("M9.5 14l2 2 3.8-3.8"), ""),
    ("Outlined.Sync", "저장 중", P("M18.8 12a6.8 6.8 0 0 1-12 4.4M5.2 12a6.8 6.8 0 0 1 12-4.4M17.2 3.8v3.8h-3.8M6.8 20.2v-3.8h3.8"), ""),
    ("Outlined.ErrorOutline", "저장 실패 · 블록 오류", C(12, 12, 8.5) + P("M12 7.5V13") + D(12, 16.2), ""),
    ("Outlined.Info", "정보 블록 · 앱 정보", C(12, 12, 8.5) + P("M12 11v5.5") + D(12, 7.8), ""),
    ("Outlined.HelpOutline", "물음 블록", C(12, 12, 8.5) + P("M9.6 9.6a2.5 2.5 0 1 1 3.4 2.3c-.7.3-1 .8-1 1.6v.6") + D(12, 16.8), ""),
    # ── 위키 분류(CvIcons.category)
    ("Outlined.Person", "인물 · 화자", _PERSON, ""),
    ("Outlined.Flag", "국가", P("M5.5 21V4M5.5 4.5H18l-2.8 4 2.8 4H5.5"), ""),
    ("Outlined.Shield", "세력", P("M12 3.5l7.5 2.8v5.5c0 4.4-3.1 7.5-7.5 9.2-4.4-1.7-7.5-4.8-7.5-9.2V6.3z"), ""),
    ("Outlined.Place", "장소", P("M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z") + C(12, 10, 2.3), ""),
    ("Outlined.Pets", "분류 아이콘 「발자국」", P("M12 13.2c-2.8 0-5.5 3.2-5.5 5.3 0 1.3 1 2 2.3 2 1.2 0 2-.6 3.2-.6s2 .6 3.2.6c1.3 0 2.3-.7 2.3-2 0-2.1-2.7-5.3-5.5-5.3z")
     + C(8.5, 7, 1.8) + C(15.5, 7, 1.8) + C(5, 11, 1.7) + C(19, 11, 1.7), ""),
    ("Outlined.Diamond", "분류 아이콘 「보석」", P("M7 4.5h10l3.5 5L12 20 3.5 9.5zM3.5 9.5h17M10 4.5l-2 5 4 10.5 4-10.5-2-5"), ""),
    ("AutoMirrored.Outlined.Label", "기타 분류 · 태그", P("M4 6.5h11.2l4.8 5.5-4.8 5.5H4z"), ""),
    ("Outlined.Category", "분류 변경", P("M12 3.8l4.5 7.4h-9z") + C(17, 17, 3.5) + RR(3.5, 13.5, 7, 7, 1), ""),
    # ── 원고 · 위키 편집 · 추리 보드
    ("AutoMirrored.Filled.Send", "보내기(원고 입력 · 보라 원)", F(_SEND), "ac"),
    ("AutoMirrored.Outlined.Send", "보내기(메뉴 · 프로젝트로 보내기)", P(_SEND) + P("M6.2 12h6.3"), ""),
    ("Outlined.AttachFile", "문서 연결(지침 칸)", P("M16.5 7v9a4.5 4.5 0 0 1-9 0V6.5a3 3 0 0 1 6 0v9a1.5 1.5 0 0 1-3 0V8"), ""),
    ("Outlined.VerticalAlignBottom", "아래에 삽입", P("M4.5 20h15M12 4v12M7.5 11.5L12 16l4.5-4.5"), ""),
    ("Outlined.PushPin", "고정", P(_PIN) + P("M12 13.5v7"), ""),
    ("Filled.PushPin", "고정됨(앱 금)", F(_PIN) + P("M12 13.5v7"), "gd"),
    ("Outlined.StickyNote2", "단서(메모) · 단서 카드", P("M4.5 4.5h15v10l-5 5h-10zM14.5 19.5v-5h5"), ""),
    ("Outlined.Hub", "추리 보드에서 보기", C(12, 12, 2.8) + O(5, 6) + O(19, 6) + O(12, 20) + P("M6.4 7.2l3.4 3M17.6 7.2l-3.4 3M12 14.8v3.4"), ""),
    ("AutoMirrored.Outlined.ViewList", "목록으로 보기", D(5, 7) + D(5, 12) + D(5, 17) + P("M9 7h11M9 12h11M9 17h11"), ""),
    ("Outlined.FitScreen", "맞추기", P("M4 8.5V5a1 1 0 0 1 1-1h3.5M15.5 4H19a1 1 0 0 1 1 1v3.5M20 15.5V19a1 1 0 0 1-1 1h-3.5M8.5 20H5a1 1 0 0 1-1-1v-3.5") + RR(8, 8.5, 8, 7, 1), ""),
    ("Outlined.HistoryEdu", "장(노드 · 연결)", P("M19.5 4.5c-5.5.7-10 4.6-12 11.2L6 20M19.5 4.5c-.8 3.8-3 6.8-6.8 8.6M9.3 14.4l2.3 2.3"), ""),
    ("Outlined.AddBox", "블록 넣기", RR(4, 4, 16, 16, 2) + P("M12 8v8M8 12h8"), ""),
    ("Outlined.Superscript", "각주 · 각주 달기", P("M4 8.5l7 10.5M11 8.5L4 19M14.8 5.5a2 2 0 0 1 3.9.5c0 1.7-3.9 2.5-3.9 4.5h4"), ""),
    ("Outlined.SwapHoriz", "유형 변경", P("M4 8.5h15M15.5 5l3.5 3.5-3.5 3.5M20 15.5H5M8.5 12L5 15.5 8.5 19"), ""),
    ("Outlined.KeyboardHide", "키보드 내리기", RR(3.5, 4, 17, 10) + P("M7.5 10.8h9M9 17.5l3 3 3-3") + "".join(D(x, 7.3, .9) for x in (7.2, 10.4, 13.6, 16.8)), ""),
    ("Outlined.FormatQuote", "인용 블록 · 말투", P("M5 17l2-4.5H4.8V7h5.4v5.5L8 17zM13.8 17l2-4.5h-2.2V7H19v5.5L16.8 17z"), ""),
    ("Outlined.Title", "제목 블록", P("M5 5.5h14M12 5.5v14"), ""),
    ("Outlined.TextFields", "소제목 블록", P("M3.5 5.5h10M8.5 5.5v13M13.5 11.5h7M17 11.5v7"), ""),
    ("AutoMirrored.Outlined.Notes", "본문 블록 · 단서 노드", P("M4 7h16M4 11.5h16M4 16h10"), ""),
    ("Outlined.Public", "링크 블록", C(12, 12, 8.5) + P("M3.5 12h17M12 3.5c2.3 2.3 3.5 5.2 3.5 8.5s-1.2 6.2-3.5 8.5c-2.3-2.3-3.5-5.2-3.5-8.5s1.2-6.2 3.5-8.5z"), ""),
    ("Outlined.Key", "열쇠 블록 · 표지 「열쇠」", C(7.5, 12, 4) + P("M11.5 12h9M17.5 12v3.5M20.5 12v2.5"), ""),
    # ── 표지 · 인물 · 그림
    ("Outlined.Image", "표지 · 그림 블록 · 앱 아이콘", RR(3.5, 5, 17, 14) + P("M3.5 16l5-5 4 4 3-3 5 5") + C(16, 9, 1.6), ""),
    ("Outlined.PhotoLibrary", "사진 고르기", RR(7.5, 3.5, 13, 13) + P("M3.5 7.5V19a1.5 1.5 0 0 0 1.5 1.5h11.5M7.5 13.5l3.3-3.3 3 3 2-2 4.7 4.7"), ""),
    ("Outlined.Palette", "표지 · 바탕색 · 대표색", P("M12 3.5a8.5 8.5 0 0 0 0 17c1.1 0 1.8-.8 1.8-1.7 0-1.2-1-1.6-1-2.7 0-.9.7-1.6 1.6-1.6h2.1a4 4 0 0 0 4-4c0-3.9-3.8-7-8.5-7z")
     + D(7.5, 11) + D(9.8, 7.5) + D(14.3, 7.5), ""),
    ("Outlined.Colorize", "색 뽑기", P("M16.2 3.8a2.1 2.1 0 0 1 3 3l-2 2-3-3zM15.2 9.8l-8.7 8.7H4v-2.5l8.7-8.7M12.4 5.6l6 6"), ""),
    ("Outlined.Crop", "다시 자르기", P("M7 3.5V16a1 1 0 0 0 1 1h12.5M3.5 7H16a1 1 0 0 1 1 1v12.5"), ""),
    ("Outlined.RotateLeft", "왼쪽으로 돌리기", P("M7.6 7.6A7 7 0 1 1 5.1 14M7.6 7.6V3.8M7.6 7.6h3.8"), ""),
    ("Outlined.RotateRight", "오른쪽으로 돌리기", P("M16.4 7.6A7 7 0 1 0 18.9 14M16.4 7.6V3.8M16.4 7.6h-3.8"), ""),
    ("Outlined.AccountCircle", "프로필 변경", C(12, 12, 8.5) + C(12, 9.8, 3) + P("M6.3 17.8c1.4-2 3.4-3.1 5.7-3.1s4.3 1.1 5.7 3.1"), ""),
    ("Outlined.PersonAdd", "새 인물…", C(9.5, 8, 3.4) + P("M3 20c.7-3.5 3.3-5.6 6.5-5.6s5.8 2.1 6.5 5.6M18.5 7.5v6M15.5 10.5h6"), ""),
    ("Outlined.PersonOff", "이름 없음(화자)", _PERSON + P("M4 4l16 16"), ""),
    ("Outlined.Visibility", "화면 효과 · 미리 보기", P("M2.8 12S6.2 5.8 12 5.8 21.2 12 21.2 12 17.8 18.2 12 18.2 2.8 12 2.8 12z") + C(12, 12, 3), ""),
    # 표지 아이콘(core/ui PortraitView)
    ("Outlined.Castle", "표지 아이콘 「성」", P("M3.5 20.5v-11h3v2H9v-2h6v2h2.5v-2h3v11zM10 20.5V17a2 2 0 0 1 4 0v3.5M9.5 9.5v-5h5v5"), ""),
    ("Outlined.Forest", "표지 아이콘 「숲」", P("M8 3.5l-4.5 8H6L3 17h10l-3-5.5h2.5zM8 17v3.5M15.5 6.5l4 6.5h-2l2.5 4h-6M16.5 17v3.5"), ""),
    ("Outlined.Anchor", "표지 아이콘 「닻」", C(12, 5.6, 1.9) + P("M12 7.5v13M8.5 10.5h7M4.5 13.5a7.5 7 0 0 0 15 0M3.5 15.5l1-2 2 1M20.5 15.5l-1-2-2 1"), ""),
    ("Outlined.WbSunny", "표지 아이콘 「해」", C(12, 12, 4) + P("M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M5.5 18.5l1.7-1.7M16.8 7.2l1.7-1.7"), ""),
    ("Outlined.NightsStay", "표지 아이콘 「달」", P("M14.5 4a8 8 0 1 0 5.5 12.5A7 7 0 0 1 14.5 4z"), ""),
    ("Outlined.LocalFireDepartment", "표지 아이콘 「불꽃」", P("M12 20.8c-3.8 0-6.5-2.6-6.5-6.2 0-4 3.3-6 4.2-10.4 2.2 1.4 3.3 3.4 3.4 5.4 1-.6 1.6-1.6 1.8-2.6 2 1.8 3.6 4.5 3.6 7.6 0 3.6-2.7 6.2-6.5 6.2zM12 20.8c-1.5 0-2.6-1-2.6-2.6 0-1.7 1.4-2.6 2.6-4.4 1.2 1.8 2.6 2.7 2.6 4.4 0 1.6-1.1 2.6-2.6 2.6z"), ""),
    ("Outlined.MusicNote", "표지 아이콘 「음표」", C(9, 17.5, 3) + P("M12 17.5V4h6v4h-6"), ""),
]
ICON_MAP = {k: (n, s, c) for k, n, s, c in ICONS}

# 앱 저장소에서 모은 이름(디버그 폴더 제외 grep — 생성할 때 그린 목록과 같은지 확인)
APP_ICON_NAMES = set("""
AutoMirrored.Filled.Send AutoMirrored.Outlined.ArrowBack AutoMirrored.Outlined.KeyboardArrowRight AutoMirrored.Outlined.Label
AutoMirrored.Outlined.LibraryBooks AutoMirrored.Outlined.Notes AutoMirrored.Outlined.OpenInNew AutoMirrored.Outlined.Send
AutoMirrored.Outlined.ViewList Filled.Check Filled.CheckCircle Filled.PushPin Filled.Star Outlined.AccountCircle Outlined.AccountTree
Outlined.Add Outlined.AddBox Outlined.Anchor Outlined.Archive Outlined.ArrowDownward Outlined.ArrowDropDown Outlined.ArrowUpward
Outlined.Article Outlined.AttachFile Outlined.AutoStories Outlined.Bookmark Outlined.Castle Outlined.Category Outlined.Check
Outlined.ChevronLeft Outlined.ChevronRight Outlined.Close Outlined.CloudDone Outlined.Colorize Outlined.ContentCopy Outlined.Crop
Outlined.Dashboard Outlined.Delete Outlined.DeleteForever Outlined.DeleteOutline Outlined.Description Outlined.Diamond
Outlined.DragIndicator Outlined.DriveFileRenameOutline Outlined.Edit Outlined.EditNote Outlined.ErrorOutline Outlined.ExpandLess
Outlined.ExpandMore Outlined.FileOpen Outlined.Fingerprint Outlined.FitScreen Outlined.Flag Outlined.Forest Outlined.FormatQuote
Outlined.HelpOutline Outlined.HistoryEdu Outlined.HourglassEmpty Outlined.Hub Outlined.Image Outlined.Info Outlined.Inventory2
Outlined.IosShare Outlined.Key Outlined.KeyboardArrowDown Outlined.KeyboardArrowUp Outlined.KeyboardHide Outlined.Link
Outlined.LinkOff Outlined.LocalFireDepartment Outlined.Lock Outlined.LockOpen Outlined.Menu Outlined.MoreVert Outlined.MusicNote
Outlined.NightsStay Outlined.OpenInNew Outlined.Palette Outlined.Person Outlined.PersonAdd Outlined.PersonOff Outlined.Pets
Outlined.PhotoLibrary Outlined.Place Outlined.Public Outlined.PushPin Outlined.QrCodeScanner Outlined.Restore Outlined.RotateLeft
Outlined.RotateRight Outlined.Search Outlined.Settings Outlined.Shield Outlined.Star Outlined.StarOutline Outlined.StickyNote2
Outlined.Superscript Outlined.SwapHoriz Outlined.Sync Outlined.TextFields Outlined.Title Outlined.Tune Outlined.Unarchive
Outlined.VerticalAlignBottom Outlined.Visibility Outlined.WbSunny Outlined.Wifi
""".split())
assert set(ICON_MAP) == APP_ICON_NAMES, (sorted(set(ICON_MAP) ^ APP_ICON_NAMES))
assert len(ICONS) == len(ICON_MAP)

_SHORT = {
    "menu": "Outlined.Menu", "back": "AutoMirrored.Outlined.ArrowBack", "add": "Outlined.Add", "close": "Outlined.Close",
    "search": "Outlined.Search", "more": "Outlined.MoreVert", "check": "Outlined.Check", "chev": "AutoMirrored.Outlined.KeyboardArrowRight",
    "star_o": "Outlined.StarOutline", "star_f": "Filled.Star", "hour": "Outlined.HourglassEmpty", "library": "Outlined.AutoStories",
    "notes": "AutoMirrored.Outlined.LibraryBooks", "lock": "Outlined.Lock", "gear": "Outlined.Settings", "tune": "Outlined.Tune",
    "edit": "Outlined.Edit", "archive": "Outlined.Archive", "share": "Outlined.IosShare", "delete_f": "Outlined.DeleteForever",
    "fileopen": "Outlined.FileOpen", "cloud": "Outlined.CloudDone", "sync": "Outlined.Sync", "error": "Outlined.ErrorOutline",
    "person": "Outlined.Person", "flag": "Outlined.Flag", "shield": "Outlined.Shield", "place": "Outlined.Place",
    "send_f": "AutoMirrored.Filled.Send", "manus": "Outlined.EditNote", "board": "Outlined.AccountTree", "wiki": "Outlined.Article",
    "dash": "Outlined.Dashboard", "inventory": "Outlined.Inventory2", "label": "AutoMirrored.Outlined.Label", "book": "Outlined.AutoStories",
    "event": "Outlined.HourglassEmpty", "noname": "Outlined.PersonOff", "padd": "Outlined.PersonAdd", "quill": "Outlined.HistoryEdu",
    "linkoff": "Outlined.LinkOff", "attach": "Outlined.AttachFile", "qr": "Outlined.QrCodeScanner", "drag": "Outlined.DragIndicator",
    "up": "Outlined.ArrowUpward", "down": "Outlined.ArrowDownward", "unarchive": "Outlined.Unarchive", "pin": "Outlined.PushPin",
}


def vi(name, size=19, cls=""):
    """이 변형의 아이콘. size는 화면 px(폭 300 틀에서 24dp = 19px). 선 굵기는 dp 크기로 광학 보정."""
    key = _SHORT.get(name, name)
    body = ICON_MAP[key][1]
    sw = _sw(size / K)
    c = f' class="ve-p-i {cls}"' if cls else ' class="ve-p-i"'
    return (f'<svg{c} aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


def vi_dp(key, dp):
    """아이콘 구역 — 1:1(dp = px)."""
    return (f'<svg class="ve-p-i" aria-hidden="true" width="{dp}" height="{dp}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{_sw(dp)}" stroke-linecap="round" stroke-linejoin="round">{ICON_MAP[key][1]}</svg>')


for _k, _n, _s, _c in ICONS:
    IC.setdefault("ve_p_" + _k.replace(".", "_"), _s)


# ═════════════════════════════ CSS ═════════════════════════════
CSS = r"""
/* ═════ 변형 E · 부품(ve-p-) ═════ 키트 변수(--v4-*)를 E 값으로 덮고, E 변수(--ve-*)를 더한다 — 모두 .ve-p-v 안에서만 */
.v4-v.ve-p-v{--v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#8c8c8c;--v4-ln:rgba(255,255,255,.12);--v4-ln2:rgba(255,255,255,.28);
  --v4-pn:#1a1a1a;--v4-solid:#1a1a1a;--v4-row:rgba(255,255,255,.035);--v4-in:#111111;--v4-gold:#C2AE98;--v4-danger:#F2B8B5;--v4-ivory:#F4F1EA;
  --ve-bg:#111111;--ve-sf:#191919;--ve-sc:#222222;--ve-ol:#8c8c8c;--ve-olv:#3a3a3a;--ve-hl:rgba(255,255,255,.12);--ve-wash:rgba(238,238,238,.10);
  --ve-pr:#eeeeee;--ve-onpr:#111111;--ve-acc:#C4B8F4;--ve-onacc:#1E1A36;--ve-accc:#251F3D;--ve-lk:#8FB2F2;--ve-lkc:#283152;
  --ve-sub:#BDB6CF;--ve-subc:#24212E;--ve-mk:#C2AE98;--ve-mkl:#A08F7C;--ve-glow:#8F72E6;--ve-band:#eeeeee;--ve-onband:#111111;--ve-fo:#eeeeee;
  --ve-scrim:rgba(0,0,0,.32);--ve-shadow:0 10px 28px rgba(0,0,0,.55)}
.v4-v.ve-p-v.lt,.ph.lt .v4-v.ve-p-v{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b;--v4-ln:rgba(0,0,0,.12);--v4-ln2:rgba(0,0,0,.28);
  --v4-pn:#ffffff;--v4-solid:#ffffff;--v4-row:#ffffff;--v4-in:#ffffff;--v4-gold:#76685A;--v4-danger:#B3261E;
  --ve-bg:#F9F9F9;--ve-sf:#fcfcfc;--ve-sc:#f0f0f0;--ve-ol:#7a7a7a;--ve-olv:#d9d9d9;--ve-hl:rgba(0,0,0,.12);--ve-wash:rgba(32,32,32,.08);
  --ve-pr:#202020;--ve-onpr:#fcfcfc;--ve-acc:#4B3AA6;--ve-onacc:#fcfcfc;--ve-accc:#F1EEFB;--ve-lk:#3A4A8C;--ve-lkc:#ECEEF7;
  --ve-sub:#6E6491;--ve-subc:#EFECF6;--ve-mk:#76685A;--ve-mkl:#A08F7C;--ve-glow:#6C46C4;--ve-band:#202020;--ve-onband:#fcfcfc;--ve-fo:#202020;
  --ve-scrim:rgba(0,0,0,.32);--ve-shadow:0 8px 22px rgba(0,0,0,.16)}
/* 어둡게에서도 밝은 종이(위키 종이 · 쪽지) 위는 밝게 토큰 */
.ve-p-v .ve-p-onpaper{--v4-t1:#202020;--v4-t2:#646464;--v4-t3:#646464;--ve-lk:#3A4A8C;--ve-lkc:#ECEEF7;--ve-mk:#76685A;--ve-sub:#6E6491;--ve-acc:#4B3AA6;--ve-hl:rgba(0,0,0,.12);color:#202020}
.pf.ve-p-ph .ph.dk{background:#111111!important;color:#eeeeee}
.pf.ve-p-ph .ph.lt{background:#F9F9F9!important;color:#202020}
.pf.ve-p-ph .ph{background-image:none!important}
.pf.ve-p-ph .ph.dk .scr{background:#111111}
.pf.ve-p-ph .ph.lt .scr{background:#F9F9F9}
.ve-p-v button{background:none;padding:0;margin:0;outline:none;font:inherit;color:inherit;border:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
.ve-p-v .ve-p-i{display:block;flex:none}
.ve-p-v .ve-p-i .ko{stroke:var(--ve-bg)}
.ve-p-v .is-off{opacity:.38;pointer-events:none}

/* ── 판(휴대폰 밖 견본) ── */
.ve-p-fig{margin:0;display:flex;flex-direction:column;gap:10px}
.ve-p-pl{display:flex;border-radius:6px;overflow:hidden;box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent)}
.ve-p-hf{flex:1 1 0;min-width:0;position:relative;padding:30px 16px 18px;box-sizing:border-box}
.ve-p-hf.ve-p-dk{background:#111111}
.ve-p-hf.ve-p-lt{background:#F9F9F9}
.ve-p-hf>.ve-p-md{position:absolute;right:10px;top:9px;font:400 9px/1 var(--fsr);letter-spacing:.08em;color:var(--v4-t3)}
.ve-p-cap{font-size:12.5px;line-height:1.5;max-width:100%}
.ve-p-cap>b{display:block;font-size:13.5px;font-weight:600}
.ve-p-cap>span{display:block;color:var(--ink2);margin-top:2px;max-width:1000px}
.ve-p-where{display:inline-block;margin:0 0 4px;font:600 11px/1.5 var(--fs);padding:1px 8px;border:1px solid var(--ink2);border-radius:10px;color:var(--ink)}
.ve-p-where.cm{border-style:dashed;color:var(--ink2)}
.ve-p-cap>span.ve-p-where{display:inline-block;color:var(--ink);margin-top:0}
.ve-p-cap>span.ve-p-where.cm{color:var(--ink2)}
table.ve-p-spec{border-collapse:collapse;font-size:11.5px;line-height:1.45;margin-top:8px;width:100%}
table.ve-p-spec th,table.ve-p-spec td{border-top:1px solid var(--ln);padding:4px 8px 4px 0;text-align:left;vertical-align:top}
table.ve-p-spec th{font-weight:600;color:var(--ink2);font-size:11px}
table.ve-p-spec td:first-child{white-space:nowrap;font-weight:500}
table.ve-p-spec td:last-child{color:var(--ink2);font-size:10.5px}
table.ve-p-spec code{font-size:.92em}
.ve-p-na{display:inline-block;font:500 9.5px/1.3 var(--fs);padding:0 5px;border:1px dashed currentColor;color:var(--v4-t3);white-space:nowrap}
.ve-p-grid{display:grid;grid-template-columns:54px repeat(var(--c,3),minmax(0,1fr));gap:10px;align-items:center}
.ve-p-grid>.ve-p-rh{font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3)}
.ve-p-grid>.ve-p-gh{font:400 9.5px/1.3 var(--fsr);color:var(--v4-t3);text-align:center}
.ve-p-grid>.ve-p-gc{display:flex;justify-content:center;align-items:center;min-height:38px}
.ve-p-stack{display:flex;flex-direction:column;gap:8px}
.ve-p-rowx{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.ve-p-sw{display:flex;flex-direction:column;align-items:center;gap:5px}
.ve-p-sw.full{align-items:stretch}
.ve-p-sw>i{font:400 9px/1.25 var(--fsr);font-style:normal;color:var(--v4-t3);white-space:nowrap}
.ve-p-sw.full>i{text-align:left;white-space:normal}
.ve-p-sub{font:400 10px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.04em;margin:6px 0 3px}
.ve-p-col{width:300px;max-width:100%;position:relative}
#ve-components .ve-p-brk{flex-basis:100%;height:0}
#ve-components .ve-p-pair{display:flex;gap:30px 26px;align-items:flex-start;flex-wrap:wrap}
#ve-components h3.ve-p-h3{flex-basis:100%;margin:18px 0 -8px;font:400 19px/1.3 var(--fd)}
#ve-components p.ve-p-h3p{flex-basis:100%;margin:6px 0 -6px;max-width:1000px;color:var(--ink2);font-size:13px}

/* ① 위 막대 — 2단 머리(공통 문법) */
.ve-p-hf .v4-top{position:relative;top:auto;left:auto;right:auto;margin:0 -12px}
.ve-p-v .v4-top .tt small{color:var(--v4-t3)}
.ve-p-v .v4-top .ld{border-radius:50%;transition:background-color .15s}
.ve-p-v .v4-top .ld.is-pr{background:var(--ve-wash)}
.ve-p-v .v4-top .ld.is-fo{box-shadow:0 0 0 2px var(--ve-fo)}
.ve-p-v .v4-top .ve-p-rt{display:flex;align-items:center;flex:none}
.ve-p-save{display:flex;align-items:center;gap:3px;height:38px;padding:0 6px;font:500 9px/1 var(--fs);color:var(--v4-t2);white-space:nowrap}
.ve-p-save.is-err{color:var(--v4-danger)}

/* ② 아이콘 단추 · 글 단추 · 보내기 원 · 떠 있는 단추 */
.ve-p-v .ve-p-ib{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--v4-t2);flex:none;transition:background-color .15s,box-shadow .15s}
.ve-p-v .ve-p-ib.t1{color:var(--v4-t1)}
.ve-p-v .ve-p-ib.gd{color:var(--ve-mk)}
.ve-p-v .ve-p-ib.is-pr,.ve-p-v .ve-p-ib:active{background:var(--ve-wash)}
.ve-p-v .ve-p-ib.is-fo,.ve-p-v .ve-p-ib:focus-visible{box-shadow:0 0 0 2px var(--ve-fo)}
.ve-p-v .ve-p-tb{height:38px;display:inline-flex;align-items:center;padding:0 10px;border-radius:19px;font:600 11px/1 var(--fs);color:var(--ve-acc);transition:background-color .15s}
.ve-p-v .ve-p-tb.t2{color:var(--v4-t2)}
.ve-p-v .ve-p-tb.is-pr,.ve-p-v .ve-p-tb:active{background:color-mix(in srgb,var(--ve-acc) 12%,transparent)}
.ve-p-v .ve-p-tb.is-fo{box-shadow:inset 0 0 0 2px var(--ve-fo)}
.ve-p-send{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--ve-acc);color:var(--ve-onacc);flex:none}
.ve-p-send.is-pr{box-shadow:inset 0 0 0 99px rgba(0,0,0,.14)}
.ve-p-send.is-fo{box-shadow:0 0 0 2px var(--ve-bg),0 0 0 4px var(--ve-fo)}
.ve-p-send.is-off{background:var(--ve-sc);color:var(--v4-t2)}

/* ③ 육각 알약(공통 문법) — 키트 v4-pill 위에 상태만. 먹 채움(앱 inkButton) = 1단 글색 면 */
.ve-p-v .v4-pill>span{transition:box-shadow .15s}
.ve-p-v .v4-pill.is-pr>span,.ve-p-v .v4-pill:active>span{box-shadow:inset 0 0 0 99px color-mix(in srgb,currentColor 12%,transparent)}
.ve-p-fring{display:inline-block;padding:2px;background:var(--ve-fo);line-height:0;clip-path:polygon(12.5px 0,calc(100% - 12.5px) 0,100% 50%,calc(100% - 12.5px) 100%,12.5px 100%,0 50%)}
.ve-p-fring>i{display:inline-block;font-style:normal;padding:1.5px;background:var(--ve-bg);line-height:0;clip-path:polygon(11.8px 0,calc(100% - 11.8px) 0,100% 50%,calc(100% - 11.8px) 100%,11.8px 100%,0 50%)}
.ve-p-v .v4-pill.is-off>span::before,.ve-p-v .v4-pill.is-off>span::after{display:none}
.ve-p-v .v4-pill.ink{--b:var(--ve-pr);--f:var(--ve-pr);--t:var(--ve-onpr);--d:color-mix(in srgb,var(--ve-onpr) 45%,transparent)}
.ve-p-fabw{display:inline-block;filter:drop-shadow(0 2px 3px rgba(0,0,0,.55))}
.ve-p-v.lt .ve-p-fabw{filter:drop-shadow(0 2px 3px rgba(0,0,0,.16))}
.ve-p-v .v4-pill.ve-p-fab:not(.pr){--f:var(--ve-sf);--b:var(--ve-hl)}
.ve-p-v .v4-pill.ve-p-fab>span{height:42px;padding:0 24px}
.ve-p-v .v4-pill.ve-p-fab.sq>span{width:46px;padding:0}
.ve-p-v .v4-pill.ve-p-fab.sq>span::before,.ve-p-v .v4-pill.ve-p-fab.sq>span::after{display:none}

/* ④ 괘선 알림(공통 문법) — 판 + 위 · 아래 괘선 + 가운데 마름모, 동작 글 = 앱 보라 */
.ve-p-toast{position:relative;display:flex;align-items:center;gap:6px;min-height:44px;padding:4px 4px 4px 14px;background:var(--v4-pn);box-sizing:border-box}
.ve-p-toast .rl{position:absolute;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--v4-ln2) 14%,var(--v4-ln2) 86%,transparent);transform-origin:50% 50%}
.ve-p-toast .rl.t{top:0}.ve-p-toast .rl.b{bottom:0}
.ve-p-toast .rl::after{content:"";position:absolute;left:50%;top:50%;width:5px;height:5px;margin:-2.5px 0 0 -2.5px;background:var(--v4-t2);transform:rotate(45deg)}
.ve-p-toast b{flex:1;min-width:0;font:400 11px/1.4 var(--fs);color:var(--v4-t1)}
.ve-p-go .ve-p-toast .rl{animation:ve-p-rule .3s %EASE_S% both}
.ve-p-go .ve-p-toast .rl::after{animation:ve-p-fade .15s .2s both}
.ve-p-go .ve-p-toast b,.ve-p-go .ve-p-toast .ve-p-tb{animation:ve-p-fade .15s .15s both}
.ve-p-go .ve-p-toast{animation:ve-p-bgin .2s both}
.ve-p-toast.off{opacity:0;transition:opacity .15s}
@keyframes ve-p-rule{from{transform:scaleX(0)}to{transform:none}}
@keyframes ve-p-fade{from{opacity:0}to{opacity:1}}
@keyframes ve-p-bgin{from{background-color:transparent}}

/* ⑤ 입력칸 · 찾기 칸 — 키트 v4-in 꼴(각진 1dp 테, 화면 모듈과 같게) · 포커스 = 앱 보라 */
.ve-p-fld{position:relative;display:flex;align-items:center;min-height:42px;border:1px solid var(--ve-ol);border-radius:0;background:var(--v4-in);padding:0 12px;font-size:12px;color:var(--v4-t1);box-sizing:border-box;transition:border-color .15s,box-shadow .15s}
.ve-p-fld .lb{position:absolute;left:8px;top:-7px;padding:0 4px;font-size:9.5px;line-height:12px;color:var(--v4-t2);background:var(--ve-bgx,var(--ve-bg))}
.ve-p-fld .ph0{color:var(--v4-t2)}
.ve-p-fld .cur{display:inline-block;width:1px;height:14px;background:var(--ve-acc);margin-right:1px;vertical-align:-3px}
.ve-p-fld.on{border-color:var(--ve-acc);box-shadow:inset 0 0 0 1px var(--ve-acc)}.ve-p-fld.on .lb{color:var(--ve-acc)}
.ve-p-fld.err{border-color:var(--v4-danger);box-shadow:inset 0 0 0 1px var(--v4-danger)}.ve-p-fld.err .lb{color:var(--v4-danger)}
.ve-p-fld.dis{opacity:.38}
.ve-p-help{font-size:9.5px;line-height:1.45;color:var(--v4-t2);margin:3px 4px 0}
.ve-p-help.err{color:var(--v4-danger)}
.ve-p-v .ve-p-fld input{flex:1;min-width:0;border:0;background:none;outline:none;font:inherit;color:var(--v4-t1);caret-color:var(--ve-acc);padding:0;height:42px}
.ve-p-v .ve-p-fld:focus-within{border-color:var(--ve-acc);box-shadow:inset 0 0 0 1px var(--ve-acc)}.ve-p-v .ve-p-fld:focus-within .lb{color:var(--ve-acc)}
.ve-p-srch{display:flex;align-items:center;gap:8px;min-height:42px;padding:0 4px 0 12px;border:1px solid var(--ve-ol);background:var(--v4-in);font-size:12px;color:var(--v4-t1);box-sizing:border-box}
.ve-p-srch .ve-p-i{color:var(--v4-t2)}
.ve-p-srch .ph0{flex:1;color:var(--v4-t2)}
.ve-p-srch .vl{flex:1}
.ve-p-srch .cur{display:inline-block;width:1px;height:14px;background:var(--v4-t1);vertical-align:-3px}

/* ⑥ 스위치(M3 기본 = 먹) · 체크(앱 보라) · 라디오 · 라디오 줄 · 고르기 막대 · 분류 칩 */
.ve-p-v .ve-p-swc{position:relative;display:inline-block;vertical-align:middle;width:41px;height:25px;border-radius:13px;flex:none;box-sizing:border-box;border:1.6px solid var(--ve-ol);background:var(--ve-sc);transition:background-color .15s,border-color .15s}
.ve-p-v .ve-p-swc::after{content:"";position:absolute;top:50%;left:4px;width:12.6px;height:12.6px;margin-top:-6.3px;border-radius:50%;background:var(--ve-ol);transition:left .15s %EASE_S%,width .15s,height .15s,margin .15s,background-color .15s}
.ve-p-v .ve-p-swc.on{background:var(--ve-pr);border-color:var(--ve-pr)}
.ve-p-v .ve-p-swc.on::after{left:19px;width:19px;height:19px;margin-top:-9.5px;background:var(--ve-onpr)}
.ve-p-v .ve-p-swc.is-pr::after{width:22px;height:22px;margin-top:-11px;left:1px}
.ve-p-v .ve-p-swc.on.is-pr::after{left:17px}
.ve-p-v .ve-p-swc.is-fo{box-shadow:0 0 0 2px var(--ve-bg),0 0 0 4px var(--ve-fo)}
.ve-p-v .ve-p-chk{width:14px;height:14px;border:1.6px solid var(--v4-t2);border-radius:2px;box-sizing:border-box;display:grid;place-items:center;flex:none;transition:background-color .15s,border-color .15s}
.ve-p-v .ve-p-chk svg{width:11px;height:11px;stroke:var(--ve-onacc);stroke-width:2.2;fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:16;stroke-dashoffset:16;transition:stroke-dashoffset .15s %EASE_S%}
.ve-p-v .ve-p-chk.on{background:var(--ve-acc);border-color:var(--ve-acc)}
.ve-p-v .ve-p-chk.on svg{stroke-dashoffset:0}
.ve-p-v .ve-p-rad{width:16px;height:16px;border-radius:50%;border:1.6px solid var(--v4-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;transition:border-color .15s}
.ve-p-v .ve-p-rad::after{content:"";width:8px;height:8px;border-radius:50%;background:var(--ve-rc,var(--ve-acc));transform:scale(0);transition:transform .15s %EASE_S%}
.ve-p-v .ve-p-rad.on{border-color:var(--ve-rc,var(--ve-acc))}
.ve-p-v .ve-p-rad.on::after{transform:scale(1)}
.ve-p-v .ve-p-rad.ink{--ve-rc:var(--ve-pr)}
.ve-p-v .ve-p-ctl{width:38px;height:38px;display:grid;place-items:center;border-radius:50%;flex:none;transition:background-color .15s}
.ve-p-v .ve-p-ctl.is-pr{background:var(--ve-wash)}
.ve-p-v .ve-p-ctl.is-fo{box-shadow:inset 0 0 0 2px var(--ve-fo)}
.ve-p-v .ve-p-rr{display:flex;gap:6px;align-items:flex-start;padding:7px 8px;border-radius:11px;background:var(--ve-sf);transition:background-color .15s,box-shadow .15s}
.ve-p-v .ve-p-rr+.ve-p-rr{margin-top:5px}
.ve-p-v .ve-p-rr.on{box-shadow:inset 0 0 0 1.6px var(--ve-acc);background:var(--ve-accc)}
.ve-p-v .ve-p-rr .ve-p-rad{margin:2px 4px 0}
.ve-p-v .ve-p-rr .tx{flex:1;font-size:11px;color:var(--v4-t1);line-height:1.4}
.ve-p-v .ve-p-rr .tx b{display:block;font-weight:700}
.ve-p-v .ve-p-rr .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2)}
.ve-p-v .ve-p-rr .tx i.h{color:var(--v4-t3);margin-top:1px}
.ve-p-v .ve-p-set{display:flex;align-items:center;gap:10px;min-height:46px;padding:4px 2px}
.ve-p-v .ve-p-set .tx{flex:1;min-width:0;font-size:12px;color:var(--v4-t1);line-height:1.35}
.ve-p-v .ve-p-set .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t2);margin-top:1px}
.ve-p-v .v4-pill.sm>span{height:36px;padding:0 15px;font-size:11.5px}
.ve-p-v .v4-pill.sm>span::before,.ve-p-v .v4-pill.sm>span::after{display:none}
.ve-p-seg{display:flex;gap:2px;width:171px}
.ve-p-seg .v4-pill{flex:1;--b:transparent;--f:transparent;--t:var(--v4-t2)}
.ve-p-seg .v4-pill>span{width:100%;box-sizing:border-box;padding:0 8px}
.ve-p-seg .v4-pill.on{--b:var(--v4-ln2);--f:var(--ve-hi);--t:var(--v4-t1)}
.ve-p-seg .v4-pill.is-pr{--f:var(--ve-wash)}
.ve-p-seg.is-off{opacity:.38}
.ve-p-chips{display:flex;flex-wrap:wrap;gap:5px}
.ve-p-v .v4-pill.sub{--b:var(--ve-sub);--f:var(--ve-subc);--t:var(--ve-sub)}
.ve-p-v .v4-pill.sm>span .ve-p-i{margin-right:-1px}

/* ⑦ 목록 줄 · 묶음 이름 · 빈 화면 · 진행 원 (앱 모양 그대로) */
.ve-p-v .ve-p-lr{display:flex;align-items:center;gap:11px;min-height:44px;padding:8px 13px;box-sizing:border-box;border-bottom:1px solid var(--ve-hl);transition:background-color .15s}
.ve-p-v .ve-p-lr .ico{color:var(--v4-t2);flex:none}
.ve-p-v .ve-p-lr .tx{flex:1;min-width:0}
.ve-p-v .ve-p-lr .tx b{display:block;font:600 12.6px/1.3 var(--fs);color:var(--v4-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-p-v .ve-p-lr .tx i{display:block;font-style:normal;font-size:11px;line-height:1.45;color:var(--v4-t2)}
.ve-p-v .ve-p-lr.is-pr{background:var(--ve-wash)}
.ve-p-v .ve-p-lr.is-fo{box-shadow:inset 0 0 0 2px var(--ve-fo)}
.ve-p-sl{font:600 11px/1.3 var(--fs);color:var(--v4-t2);padding:14px 13px 5px}
.ve-p-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:6px 25px}
.ve-p-empty b{font:700 15.8px/1.35 var(--fsr);color:var(--v4-t1)}
.ve-p-empty p{margin:0;font-size:11px;line-height:1.55;color:var(--v4-t2)}
.ve-p-spin{width:30px;height:30px;flex:none;color:var(--v4-t1)}
.ve-p-spin svg{width:100%;height:100%;animation:ve-p-rot 1.2s linear infinite}
.ve-p-spin.st svg{animation:none}
@keyframes ve-p-rot{to{transform:rotate(360deg)}}

/* ⑧ 휴대폰 안 판: 메뉴 · 시트 · 확인 창(앱 모서리 4 · 28 · 28), 덮개 = 검정 .32(흐림 없이 그림) */
.ve-p-sc{position:absolute;left:0;right:0;top:74px;bottom:0;padding:2px 12px 0;overflow:hidden}
.ve-p-dim{position:absolute;inset:0;background:var(--ve-scrim);z-index:4}
.ve-p-pn{position:absolute;background:var(--ve-sf);color:var(--v4-t1);z-index:5;box-sizing:border-box}
.ve-p-mn{min-width:150px;padding:6px 0;border-radius:3px;box-shadow:var(--ve-shadow)}
.ve-p-mn.lg{border-radius:19px}
.ve-p-v .ve-p-mi{display:flex;align-items:center;gap:10px;min-height:38px;padding:0 12px;font-size:11.5px;color:var(--v4-t1);width:100%;box-sizing:border-box;text-align:left}
.ve-p-v .ve-p-mi .ico{color:var(--v4-t2);flex:none}
.ve-p-v .ve-p-mi.dg{color:var(--v4-danger)}.ve-p-v .ve-p-mi.dg .ico{color:var(--v4-danger)}
.ve-p-v .ve-p-mi.is-pr{background:var(--ve-wash)}
.ve-p-v .ve-p-mi.is-off{opacity:.38}
.ve-p-mn hr{border:0;height:1px;background:var(--ve-hl);margin:4px 0}
.ve-p-shee{left:0;right:0;bottom:0;border-radius:22px 22px 0 0;padding:8px 16px 16px;box-shadow:var(--ve-shadow)}
.ve-p-shee .hdl{display:block;width:25px;height:3px;border-radius:2px;background:var(--v4-t3);opacity:.6;margin:2px auto 12px}
.ve-p-shh{display:flex;flex-direction:column;gap:1px;margin:0 0 14px}
.ve-p-shh small{font:400 9px/1.3 var(--fsr);color:var(--v4-t3);letter-spacing:.06em}
.ve-p-shh b{font:400 15px/1.3 var(--fsr);color:var(--v4-t1)}
.ve-p-dlg{left:20px;right:20px;top:50%;transform:translateY(-50%);border-radius:22px;padding:19px 19px 12px;box-shadow:var(--ve-shadow)}
.ve-p-dlg h4{margin:0;font:400 15.8px/1.4 var(--fsr);color:var(--v4-t1)}
.ve-p-dlg p{margin:12px 0 0;font-size:11px;line-height:1.6;color:var(--v4-t2);white-space:pre-line}
.ve-p-acts{display:flex;justify-content:flex-end;gap:8px;margin-top:18px;flex-wrap:wrap}
.ve-p-acts.half>.v4-pill{flex:1}.ve-p-acts.half>.v4-pill>span{width:100%;box-sizing:border-box}
.ve-p-shgo .ve-p-shee{animation:ve-p-rise .3s %EASE_D% both}
.ve-p-shgo .ve-p-dim{animation:ve-p-fade .2s both}
.ve-p-shout .ve-p-shee{animation:ve-p-sink .2s %EASE_A% both}
.ve-p-shout .ve-p-dim{animation:ve-p-fade .15s reverse both}
@keyframes ve-p-rise{from{transform:translateY(100%)}to{transform:none}}
@keyframes ve-p-sink{from{transform:none}to{transform:translateY(100%)}}
.ve-p-dgo .ve-p-dlg{animation:ve-p-dlgin .25s %EASE_D% both}
.ve-p-dgo .ve-p-dim{animation:ve-p-fade .2s both}
.ve-p-dout .ve-p-dlg{animation:ve-p-dlgout .15s %EASE_A% both}
.ve-p-dout .ve-p-dim{animation:ve-p-fade .15s reverse both}
@keyframes ve-p-dlgin{from{opacity:0;transform:translateY(-50%) scale(.96)}to{opacity:1;transform:translateY(-50%)}}
@keyframes ve-p-dlgout{from{opacity:1}to{opacity:0;transform:translateY(-50%) scale(.98)}}
.ve-p-mgo .ve-p-mn{animation:ve-p-mnin .15s %EASE_S% both;transform-origin:top right}
@keyframes ve-p-mnin{from{opacity:0;transform:scale(.96)}to{opacity:1;transform:none}}
"""

CSS_SCENE = r"""
/* ═════ 장면 부품 — 화면 하나에만 ═════ */
/* (가) 원고 · 대화 자막 — 값은 화면 모듈 ve_s2와 같게: 초상 | 가는 세로 선(아래로 옅어짐) | 이름(흰 명조) + 글 */
.ve-p-v .ve-p-blk{position:relative;padding:3px 4px;margin:0 0 8px;transition:box-shadow .15s,transform .15s,background-color .15s}
.ve-p-v .ve-p-blk.sel{box-shadow:0 0 0 1.5px var(--ve-acc);border-radius:3px}
.ve-p-v .ve-p-blk.lift{z-index:2;background:var(--v4-pn);transform:scale(1.01);box-shadow:0 6px 16px rgba(0,0,0,.45),0 0 0 1px var(--v4-ln2)}
.ve-p-v.lt .ve-p-blk.lift{box-shadow:0 6px 16px rgba(0,0,0,.14),0 0 0 1px var(--v4-ln2)}
.ve-p-blk>.mo{position:absolute;inset:0;border-radius:3px;background:var(--ve-glow);opacity:0;pointer-events:none}
.ve-p-blk.mom>.mo{animation:ve-p-mom .9s %EASE_S% both}
@keyframes ve-p-mom{from{opacity:.16}to{opacity:0}}
.ve-p-dl{display:flex;align-items:stretch}
.ve-p-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;display:grid;place-items:center;font:400 12px/1 var(--fsr);color:var(--v4-t1);background:var(--ve-sc);box-shadow:0 0 0 1px var(--v4-ln2);position:relative}
.ve-p-av svg{display:block;width:100%;height:100%}
.ve-p-av.sel{box-shadow:0 0 0 1px var(--v4-pn),0 0 0 3px var(--ve-acc)}
.ve-p-av.nn{color:var(--v4-t2)}
.ve-p-vl{width:1px;flex:none;margin:1px 9px 2px;background:linear-gradient(180deg,var(--v4-ln2),var(--v4-ln2) 70%,transparent)}
.ve-p-dlc{flex:1;min-width:0}
.ve-p-dlc .nm{display:block;font:400 12px/1.3 var(--fsr);color:var(--v4-t1);letter-spacing:.02em;margin:1px 0 3px}
.ve-p-dlc .nm.nn{color:var(--v4-t2)}
.ve-p-dlc .tx{display:block;font-size:12.5px;line-height:1.6;color:var(--v4-t1)}
.ve-p-lk{color:var(--ve-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px;border-radius:2px}
.ve-p-lk.is-pr{background:var(--ve-lkc)}
.ve-p-dr{border:1.2px dashed var(--ve-olb,#606060);border-radius:3px;padding:6px 10px;font-size:11px;line-height:1.55;color:var(--v4-t2)}
.ve-p-v.lt .ve-p-dr{--ve-olb:#bbbbbb}
.ve-p-scn{background:var(--ve-band);color:var(--ve-onband);border-radius:3px;padding:9px 12px;font:600 12.5px/1.5 var(--fsr)}
.ve-p-scn .ve-p-lk{color:#3A4A8C}
.ve-p-v.lt .ve-p-scn .ve-p-lk{color:#8FB2F2}
.ve-p-go .ve-p-new{animation:ve-p-line .2s %EASE_D% both}
@keyframes ve-p-line{from{opacity:0;transform:translateY(6.3px)}to{opacity:1;transform:none}}

/* (나) 원고 · 세로 선택지 행 — 판 없이 떠 있는 행(ve_s2와 같게) */
.ve-p-chs{width:204px;display:flex;flex-direction:column;gap:3px;padding:4px;background:rgba(17,17,17,.9);box-sizing:border-box;transform-origin:20px 100%}
.ve-p-v.lt .ve-p-chs{background:rgba(249,249,249,.92)}
.ve-p-chs .lab{align-self:flex-start;font-size:9px;color:var(--v4-t2);padding:4px 2px 1px;margin-top:2px}
.ve-p-chs .lab:first-child{margin-top:0}
.ve-p-v .ve-p-ch{display:flex;align-items:center;gap:9px;width:100%;height:38px;padding:0 6px 0 7px;background:var(--v4-pn);border:1px solid var(--v4-ln2);box-sizing:border-box;font-size:11.5px;color:var(--v4-t1);text-align:left;
  box-shadow:0 4px 12px rgba(0,0,0,.45);transition:background-color .12s,transform .12s %EASE_S%}
.ve-p-v.lt .ve-p-ch{box-shadow:0 3px 8px rgba(0,0,0,.1)}
.ve-p-v .ve-p-ch .ico{width:26px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.ve-p-v .ve-p-ch .ico .ve-p-av{width:25px;height:25px}
.ve-p-v .ve-p-ch .tx{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-p-v .ve-p-ch .ck{width:18px;display:grid;place-items:center;color:var(--ve-acc);flex:none;visibility:hidden}
.ve-p-v .ve-p-ch.on .ck{visibility:visible}
.ve-p-v .ve-p-ch.is-pr,.ve-p-v .ve-p-ch:active{background:var(--ve-hi);transform:translateX(3px)}
.ve-p-v .ve-p-ch.is-fo{outline:2px solid var(--ve-fo);outline-offset:-2px}
.ve-p-v{--ve-hi:#2a2a2a}.ve-p-v.lt{--ve-hi:#ebebeb}
.ve-p-play .ve-p-chs.op>*{animation:ve-p-line .15s %EASE_D% both}
.ve-p-cpr{display:flex;align-items:flex-end;gap:6px;width:280px;max-width:100%}
.ve-p-spk{position:relative;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;flex:none;box-shadow:inset 0 0 0 1.5px var(--ve-acc)}
.ve-p-spk .ve-p-av{width:30px;height:30px;box-shadow:none}
.ve-p-spk>i{position:absolute;inset:0;border-radius:50%;border:0 solid var(--ve-acc);opacity:0;pointer-events:none}
.ve-p-spk.ring>i{animation:ve-p-ring .9s cubic-bezier(0,0,0,1) both}
@keyframes ve-p-ring{from{opacity:.55;border-width:1px;inset:0}to{opacity:0;border-width:8px;inset:-8px}}
.ve-p-hexf{flex:1;min-width:0;background:var(--ve-ol);padding:1px;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.ve-p-hexf>span{display:flex;align-items:center;min-height:36px;padding:0 18px;font-size:12px;color:var(--v4-t3);background:var(--ve-bg);white-space:nowrap;overflow:hidden;
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}

/* (다) 추리 보드 · 단서판 — 값은 ve_s2와 같게: 판 #1c1c1e / 밝게 #DDDBD5, 쪽지 · 흰 테 사진, 앱 선(관계 실선 + 화살촉 · 각주 점선)에 끝 원 */
.ve-p-board{position:relative;overflow:hidden;--ve-board:#1c1c1e;--ve-note:#E9E6DF;--ve-photo:#F5F4F0;--ve-thread:#BDB6CF;--ve-dot:rgba(255,255,255,.10);
  background:radial-gradient(circle,var(--ve-dot) 0 .9px,transparent 1.1px) 0 0/19px 19px,var(--ve-board)}
.ve-p-v.lt .ve-p-board{--ve-board:#DDDBD5;--ve-note:#FCFCFC;--ve-photo:#FFFFFF;--ve-thread:#6E6491;--ve-dot:rgba(0,0,0,.14)}
.ve-p-board svg.ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.ve-p-board svg.ln path{fill:none;stroke:var(--ve-thread);stroke-width:1.2;stroke-linecap:round}
.ve-p-board svg.ln .st path{stroke-width:2}
.ve-p-board svg.ln .ft path{stroke-dasharray:4 3.2}
.ve-p-board svg.ln circle{fill:var(--ve-board);stroke:var(--ve-thread);stroke-width:1.1}
.ve-p-board svg.ln polygon{fill:var(--ve-thread);stroke:none}
.ve-p-board svg.ln text{font:600 9.5px var(--fs);fill:var(--ve-lk);paint-order:stroke;stroke:var(--ve-board);stroke-width:3px;stroke-linejoin:round}
.ve-p-board svg.ln .st text{font-weight:700}
.ve-p-go .ve-p-board svg.ln g{animation:ve-p-dash .45s %EASE_S% both}
.ve-p-go .ve-p-board svg.ln g text{animation:ve-p-fade .2s .38s both}
@keyframes ve-p-dash{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
.ve-p-c{position:absolute;cursor:pointer;filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.55)) drop-shadow(1px 4px 6px rgba(0,0,0,.35));transition:transform .14s %EASE_S%}
.ve-p-v.lt .ve-p-c{filter:drop-shadow(0 1px 1px rgba(0,0,0,.22)) drop-shadow(1px 3px 5px rgba(0,0,0,.16))}
.ve-p-c.rel{position:relative}
.ve-p-board .ve-p-sw>i{color:var(--v4-t2)}
.ve-p-n{position:absolute;inset:0;background:var(--ve-note);color:#202020;padding:10px 11px 9px;font-size:11px;line-height:1.4;box-sizing:border-box}
.ve-p-n .k{display:block;font-size:9px;color:#646464;margin-bottom:2px}
.ve-p-n.ph0{color:#646464}
.ve-p-p{position:absolute;inset:0;background:var(--ve-photo);padding:4px 4px 0}
.ve-p-p svg{display:block;width:100%}
.ve-p-p .win{display:grid;place-items:center;background:#2a2a2c;color:#d0d0d0}
.ve-p-p .cp{display:block;padding:3px 2px 0;font-size:11px;line-height:1.25;color:#202020;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-p-p .cp i{font-style:normal;color:#646464;font-size:9px;margin-left:4px}
.ve-p-fn2{position:absolute;inset:0;background:var(--ve-note);color:#202020;padding:6px 9px;font-size:9.5px;line-height:1.4;box-sizing:border-box;outline:1px dashed rgba(32,32,32,.5);outline-offset:-3px}
.ve-p-brn{position:absolute;inset:0;display:grid;place-items:center}
.ve-p-brn svg{position:absolute;inset:0}
.ve-p-brn polygon{fill:var(--ve-photo);stroke:#8c8c8c;stroke-width:1.2}
.ve-p-brn b{position:relative;font:500 9.5px/1.3 var(--fs);color:#202020}
.ve-p-c .sel{position:absolute;inset:-5px;border:1.5px solid var(--ve-acc);opacity:0;transition:opacity .12s;pointer-events:none}
.ve-p-c.on .sel{opacity:1}
.ve-p-c.on{transform:translateY(-2px)}
.ve-p-c.miss{filter:none;opacity:.55}
.ve-p-c.miss .ve-p-p{background:none;outline:1px dashed var(--ve-ol);outline-offset:-1px}
.ve-p-c.miss .ve-p-p .win{opacity:.35}
.ve-p-c.miss .cp{color:var(--v4-t1)}.ve-p-c.miss .cp i{color:var(--v4-t2)}
.ve-p-go .ve-p-pin{animation:ve-p-pin .2s %EASE_D% both}
@keyframes ve-p-pin{from{opacity:0;transform:translateY(-4.7px)}to{opacity:1;transform:none}}

/* (라) 위키 · 기록 종이 — 값은 ve_s2와 같게: 머리 띠 #283152(분류만) + 흰 몸(어둡게 #FCFCFC · 밝게 #FFFFFF) */
.ve-p-rec{display:flex;flex-direction:column;box-shadow:0 0 0 1px rgba(255,255,255,.08),0 8px 22px rgba(0,0,0,.5)}
.ve-p-v.lt .ve-p-rec{box-shadow:0 0 0 1px rgba(0,0,0,.12),0 4px 14px rgba(0,0,0,.08)}
.ve-p-rec>.hb{flex:none;display:flex;align-items:center;gap:8px;height:30px;padding:0 12px;background:#283152;color:#EEEEEE;font:600 11px/1 var(--fsr);letter-spacing:.06em;transform-origin:top}
.ve-p-rec>.hb .bx{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #B9C3E0;color:#B9C3E0}
.ve-p-rec>.bd{background:#FCFCFC;padding:12px 13px 14px;color:#202020;--ve-lk:#3A4A8C;--ve-lkc:#ECEEF7;--v4-t1:#202020;--v4-t2:#646464}
.ve-p-v.lt .ve-p-rec>.bd{background:#FFFFFF}
.ve-p-rec .head{display:flex;gap:12px;align-items:flex-start}
.ve-p-rec .head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.ve-p-rec .pt{flex:none;line-height:0;box-shadow:0 0 0 1px rgba(0,0,0,.28);border-radius:50%;overflow:hidden}
.ve-p-rec h4{margin:0;word-break:keep-all;display:flex;align-items:center;gap:5px;font:400 21px/1.25 var(--fd);color:#202020}
.ve-p-rec h4 .ve-p-i{color:#76685A}
.ve-p-rec .when{display:block;font:600 11px/1.4 var(--fs);color:#76685A}
.ve-p-rec .sb{font-size:11.5px;line-height:1.45;color:#646464}
.ve-p-rec .af{display:flex;align-items:center;gap:5px;min-height:38px;font-size:11px;color:#646464}
.ve-p-rec .af .ve-p-lk{font-weight:600}
.ve-p-rec .tags{display:flex;gap:5px;flex-wrap:wrap}
.ve-p-rec .tags span{font-size:9.5px;color:#6E6491;border:1px solid rgba(110,100,145,.6);padding:2px 9px;border-radius:999px}
.ve-p-ib2{position:relative;border:1px solid rgba(0,0,0,.12);margin-top:12px;background:inherit;border-radius:3px;overflow:hidden}
.ve-p-ib2::before{content:"";position:absolute;left:0;right:0;top:0;height:1.6px;background:#A08F7C}
.ve-p-ib2 .r{display:flex;align-items:center;min-height:32px;padding:0 11px;border-top:1px solid rgba(0,0,0,.12);font-size:11px;color:#202020}
.ve-p-ib2 .r:first-child{border-top:0}
.ve-p-ib2 .r.lkr{min-height:38px}
.ve-p-ib2 .r>i{font-style:normal;font-size:9.5px;color:#646464;width:66px;flex:none}
.ve-p-ib2 .r>b{font-weight:400}
.ve-p-ib2 .r>b.lkv{font-weight:600;color:#3A4A8C;text-decoration:underline;text-underline-offset:2px}
.ve-p-ib2 .r>b.bl{color:#646464}
.ve-p-rec .pp{font-size:12px;line-height:1.65;color:#202020;margin:10px 0 0}
.ve-p-rec .fn{color:#3A4A8C;font-size:9px;vertical-align:super;font-weight:600}
.ve-p-go .ve-p-rec>.hb{animation:ve-p-unhd .3s %EASE_D% both}
.ve-p-go .ve-p-rec>.bd{animation:ve-p-unbd .3s 90ms %EASE_D% both}
@keyframes ve-p-unhd{from{transform:scaleY(0);opacity:.4}to{transform:none;opacity:1}}
@keyframes ve-p-unbd{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}

/* (마) 서재 · 개요 · 의뢰 목록 행 — 값은 ve_s1과 같게: 46px+ · 짙은 반투명 + 1px 테 · 오른쪽 큰 가는 숫자 */
.ve-p-v .ve-p-cr{position:relative;display:flex;align-items:center;gap:10px;width:100%;min-height:47px;padding:4px 8px 4px 12px;background:var(--ve-row);border:1px solid var(--v4-ln);box-sizing:border-box;text-align:left;font-size:11.5px;color:var(--v4-t1);line-height:1.35;transition:background-color .15s}
.ve-p-v{--ve-row:rgba(255,255,255,.04)}.ve-p-v.lt{--ve-row:#FFFFFF}
.ve-p-v .ve-p-cr+.ve-p-cr{margin-top:4px}
.ve-p-v .ve-p-cr .ico{width:20px;display:grid;place-items:center;color:var(--v4-t2);flex:none}
.ve-p-v .ve-p-cr .tx{flex:1;min-width:0}
.ve-p-v .ve-p-cr .tx b{display:block;font-weight:500;font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-p-v .ve-p-cr .tx i{display:block;font-style:normal;font-size:9.5px;color:var(--v4-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-p-v .ve-p-cr .rn{flex:none;display:flex;align-items:baseline;gap:2px;min-width:26px;justify-content:flex-end}
.ve-p-v .ve-p-cr .rn small{font-size:9.5px;color:var(--v4-t3)}
.ve-p-v .ve-p-cr .chv{flex:none;color:var(--v4-t2);display:grid;place-items:center;width:16px}
.ve-p-v .ve-p-cr.is-pr{background:var(--ve-hi)}
.ve-p-v .ve-p-cr.is-fo{box-shadow:0 0 0 2px var(--ve-fo)}
.ve-p-gap{height:9.5px}
.ve-p-libh{display:flex;flex-direction:column;gap:6px;padding:0 2px 10px}
.ve-p-libh>b{font:400 17px/1.3 var(--fsr);color:var(--v4-t1)}
.ve-p-cnt{display:flex;align-items:baseline;gap:6px;font-size:10px;color:var(--v4-t2);white-space:nowrap}
.ve-p-num{display:inline-block;font:200 26px/1.08 var(--fd);color:var(--v4-t1);letter-spacing:.01em;font-variant-numeric:lining-nums tabular-nums;vertical-align:-2px;margin-right:12px}
.ve-p-num.w{font-size:20px;margin-right:0}
.ve-p-num.sm{font-size:20px}
.ve-p-cvr{width:38px;height:50.5px;flex:none;box-shadow:0 0 0 1px var(--v4-ln2);line-height:0;overflow:hidden}
.ve-p-cvr svg{width:100%;height:100%}

/* 프로젝트 패널 — 판 #1a1a1a / #FFFFFF(모드 따라), 값은 화면 모듈 ve_s1과 같게 */
.ve-p-panel{background:var(--v4-pn);color:var(--v4-t1);padding:12px 8px 8px;box-shadow:0 0 0 1px var(--v4-ln2);--ve-tap:#8c8c8c;--ve-cur:#283152;--ve-curbar:#8FB2F2;--ve-tail:rgba(40,49,82,0)}
.ve-p-v.lt .ve-p-panel{--ve-tap:#7a7a7a;--ve-cur:#ECEEF7;--ve-curbar:#3A4A8C;--ve-tail:rgba(236,238,247,0)}
.ve-p-panel .pt{padding:0 8px;font:400 17px/1.3 var(--fsr)}
.ve-p-panel .pln{width:38px;height:1px;background:var(--ve-mkl);margin:7px 8px 10px}
.ve-p-sqs{display:flex;gap:6px;margin:0 3px 8px}
.ve-p-v .ve-p-sqb{flex:1;height:38px;display:grid;place-items:center;border:1px solid var(--ve-tap);color:var(--v4-t2);box-sizing:border-box}
.ve-p-v .ve-p-sqb.gd{color:var(--v4-gold)}
.ve-p-v .ve-p-pi{position:relative;display:flex;align-items:center;gap:10px;width:100%;min-height:46px;padding:0 8px 0 20px;box-sizing:border-box;text-align:left;font-size:12px;color:var(--v4-t1);transition:background-color .15s}
.ve-p-v .ve-p-pi .ve-p-i{color:var(--v4-t2)}
.ve-p-v .ve-p-pi .lb{flex:1;font-weight:400}
.ve-p-v .ve-p-pi .tr{font-size:9.5px;color:var(--v4-t2)}
.ve-p-v .ve-p-pi.cur{background:var(--ve-cur);box-shadow:inset 3px 0 0 var(--ve-curbar)}
.ve-p-v .ve-p-pi.cur::before{content:"";position:absolute;left:8px;top:50%;margin-top:-4px;border-style:solid;border-width:4px 0 4px 6px;border-color:transparent transparent transparent var(--ve-curbar)}
.ve-p-v .ve-p-pi.cur .ve-p-i{color:var(--v4-t1)}
.ve-p-v .ve-p-pi.cur .lb{font-weight:700}
.ve-p-v .ve-p-pi.is-pr{background:var(--ve-wash)}
.ve-p-v .ve-p-pi.is-fo{box-shadow:inset 0 0 0 2px var(--ve-fo)}
.ve-p-panel hr{border:0;height:1px;background:var(--v4-ln);margin:6px 4px}
/* (바) 캐릭터 레일 — 줄 46 · 원 25(32dp) + 글, 지금 = 1.5px 남청 고리 + 원 가운데 → 오른쪽 끝 꼬리(위아래 7px 들임, 멈춤) */
.ve-p-v .ve-p-ri{position:relative;display:flex;align-items:center;gap:10px;width:100%;min-height:46px;padding:0 8px;box-sizing:border-box;text-align:left;font-size:12px;color:var(--v4-t1);transition:background-color .15s}
.ve-p-v .ve-p-ri .o{position:relative;z-index:1;width:25px;height:25px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--v4-pn);box-shadow:inset 0 0 0 1px var(--v4-ln2);color:var(--v4-t2)}
.ve-p-v .ve-p-ri .lb{position:relative;z-index:1;flex:1;min-width:0;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ve-p-v .ve-p-ri .tr{position:relative;z-index:1;font-size:9.5px;color:var(--v4-t2)}
.ve-p-v .ve-p-ri.cur::before{content:"";position:absolute;left:20.5px;right:0;top:7px;bottom:7px;background:linear-gradient(90deg,var(--ve-cur) 0%,var(--ve-cur) 18%,var(--ve-tail) 100%)}
.ve-p-v .ve-p-ri.cur .o{color:var(--v4-t1);box-shadow:inset 0 0 0 1.5px var(--ve-curbar),0 0 0 2px var(--v4-pn)}
.ve-p-v .ve-p-ri.cur .lb{font-weight:700}
.ve-p-v .ve-p-ri.is-pr{background:var(--ve-wash)}
.ve-p-v .ve-p-ri.is-fo .o{box-shadow:inset 0 0 0 1px var(--v4-ln2),0 0 0 2px var(--v4-pn),0 0 0 4px var(--ve-fo)}
.ve-p-plb{font:400 9.5px/1.3 var(--fs);color:var(--v4-t3);padding:10px 10px 3px}
.ve-p-pd{display:flex;align-items:center;min-height:38px;padding:0 10px;font-size:11px;color:var(--v4-t2)}
.ve-p-panel.rail .ve-p-pd{padding-left:12px}
.ve-p-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.ve-p-pd .t em{font-style:normal;font-weight:600;font-family:var(--fsr);color:var(--v4-gold);margin-right:6px}
.ve-p-pd.cur{color:var(--v4-t1)}
.ve-p-pd .orb{width:9px;height:9px;border-radius:50%;border:1.3px solid #A08F7C;background:#F4F1EA;flex:none;box-sizing:border-box;margin-left:7px}

/* 동작 줄이기 — 즉시 또는 투명도 150 */
.ve-p-rm .ve-p-go .ve-p-toast .rl,.ve-p-rm .ve-p-go .ve-p-toast .rl::after,.ve-p-rm .ve-p-go .ve-p-toast,.ve-p-rm .ve-p-go .ve-p-toast b,.ve-p-rm .ve-p-go .ve-p-toast .ve-p-tb,
.ve-p-rm .ve-p-go .ve-p-pin,.ve-p-rm .ve-p-go .ve-p-board svg.ln g,.ve-p-rm .ve-p-go .ve-p-board svg.ln g text,.ve-p-rm .ve-p-play .ve-p-chs.op>*,.ve-p-rm .ve-p-spk.ring>i,.ve-p-rm .ve-p-mgo .ve-p-mn{animation:none!important}
.ve-p-rm .ve-p-go .ve-p-new,.ve-p-rm .ve-p-go .ve-p-rec>.hb,.ve-p-rm .ve-p-go .ve-p-rec>.bd,.ve-p-rm .ve-p-shgo .ve-p-shee,.ve-p-rm .ve-p-dgo .ve-p-dlg{animation:ve-p-fade .15s both!important}
.ve-p-rm .ve-p-dgo .ve-p-dlg{transform:translateY(-50%)}
.ve-p-rm .ve-p-shout .ve-p-shee,.ve-p-rm .ve-p-dout .ve-p-dlg{animation:ve-p-fade .15s reverse both!important}
.ve-p-rm .ve-p-blk.mom>.mo{animation:ve-p-momrm .9s steps(1,end) both!important}
@keyframes ve-p-momrm{from{opacity:.16}to{opacity:0}}
.ve-p-rm .ve-p-v *,.ve-p-rm .ve-p-v *::before,.ve-p-rm .ve-p-v *::after{transition-duration:1ms!important}
.ve-p-rm .ve-p-spin svg{animation:none}
body.rm .ve-p-go .ve-p-toast .rl,body.rm .ve-p-go .ve-p-pin,body.rm .ve-p-go .ve-p-board svg.ln g,body.rm .ve-p-go .ve-p-board svg.ln g text,body.rm .ve-p-play .ve-p-chs.op>*,body.rm .ve-p-spk.ring>i,body.rm .ve-p-spin svg{animation:none!important}
body.rm .ve-p-go .ve-p-new,body.rm .ve-p-go .ve-p-rec>.hb,body.rm .ve-p-go .ve-p-rec>.bd{animation:ve-p-fade .15s both!important}
@media (prefers-reduced-motion:reduce){
  .ve-p-go .ve-p-toast .rl,.ve-p-go .ve-p-toast .rl::after,.ve-p-go .ve-p-pin,.ve-p-go .ve-p-board svg.ln g,.ve-p-go .ve-p-board svg.ln g text,.ve-p-play .ve-p-chs.op>*,.ve-p-spk.ring>i,.ve-p-mgo .ve-p-mn,.ve-p-spin svg{animation:none!important}
  .ve-p-go .ve-p-new,.ve-p-go .ve-p-rec>.hb,.ve-p-go .ve-p-rec>.bd,.ve-p-shgo .ve-p-shee,.ve-p-dgo .ve-p-dlg{animation:ve-p-fade .15s both!important}
  .ve-p-dgo .ve-p-dlg{transform:translateY(-50%)}
  .ve-p-shout .ve-p-shee,.ve-p-dout .ve-p-dlg{animation:ve-p-fade .15s reverse both!important}
  .ve-p-blk.mom>.mo{animation:ve-p-momrm .9s steps(1,end) both!important}
  .ve-p-v *,.ve-p-v *::before,.ve-p-v *::after{transition-duration:1ms!important}
}

/* 미리보기 조작 줄(페이지 쪽) */
.ve-p-ctlbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:12.5px;margin:4px 0 0}
.ve-p-ctlbar button{font:inherit;font-size:12px;border:1px solid var(--ln);background:transparent;color:var(--ink);border-radius:14px;padding:3px 12px;cursor:pointer}
.ve-p-ctlbar label{display:flex;gap:6px;align-items:center;color:var(--ink2)}

/* ═════ 아이콘 구역 ═════ */
h3.ve-p-h3{flex-basis:100%;margin:18px 0 -8px;font:400 19px/1.3 var(--fd)}
p.ve-p-h3p{flex-basis:100%;margin:6px 0 -6px;max-width:1000px;color:var(--ink2);font-size:13px}
.ve-p-icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:1px;background:color-mix(in srgb,var(--ink) 14%,transparent);border:1px solid color-mix(in srgb,var(--ink) 14%,transparent)}
.ve-p-icc{display:flex;flex-direction:column;align-items:stretch;gap:5px;padding:0 0 8px;text-align:center;background:var(--bg,#fff)}
.ve-p-icc .pr{display:flex}
.ve-p-icc .pr>span{flex:1;display:grid;place-items:center;height:52px}
.ve-p-icc .pr .d{background:#111111;color:#eeeeee}
.ve-p-icc .pr .l{background:#F9F9F9;color:#202020}
.ve-p-icc .pr .d .gd{color:#C2AE98}.ve-p-icc .pr .l .gd{color:#76685A}
.ve-p-icc .pr .d .ac{color:#C4B8F4}.ve-p-icc .pr .l .ac{color:#4B3AA6}
.ve-p-icc .pr .d .ko{stroke:#111111}.ve-p-icc .pr .l .ko{stroke:#F9F9F9}
.ve-p-icc .pr span>span{display:grid}
.ve-p-icc b{font:500 10.5px/1.35 var(--fs);color:var(--ink);padding:0 6px}
.ve-p-icc code{font:400 8.5px/1.25 ui-monospace,Menlo,monospace;color:var(--ink2);background:none;padding:0 6px;word-break:break-all}
.ve-p-szr{display:grid;grid-template-columns:96px repeat(6,1fr) 0 0;gap:12px 6px;align-items:center;justify-items:center;padding:14px 16px;background:#111111}
.ve-p-szr.lt{background:#F9F9F9}
.ve-p-szr>.ve-p-rh{justify-self:start;font:400 9.5px/1.3 var(--fsr);color:#8c8c8c}
.ve-p-szr.lt>.ve-p-rh{color:#6b6b6b}
.ve-p-kl{display:flex;gap:26px;align-items:flex-end;flex-wrap:wrap;padding:18px;background:#111111;width:100%;box-sizing:border-box}
.ve-p-kl>div{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:10px;color:#b4b4b4;max-width:150px;text-align:center}

/* ═════ 토큰 구역 ═════ */
table.ve-p-tk{border-collapse:collapse;width:100%;font-size:12px;line-height:1.45;margin-top:8px}
table.ve-p-tk th,table.ve-p-tk td{border-top:1px solid var(--ln);padding:6px 10px 6px 0;text-align:left;vertical-align:middle}
table.ve-p-tk th{font-size:11px;color:var(--ink2);font-weight:600}
table.ve-p-tk td.smp{background:#111111;color:#eeeeee;padding:8px 12px;min-width:220px}
table.ve-p-tk code{font-size:.9em}
.ve-p-spx{display:block;height:10px;background:#3A4A8C}
.ve-p-rd{display:block;width:46px;height:28px;border:1px solid #8c8c8c;box-sizing:border-box}
.ve-p-sw2{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:4px;box-shadow:inset 0 0 0 1px rgba(127,127,127,.5)}
.ve-p-mvb{font:500 11px/1 var(--fs);padding:5px 10px;border-radius:12px;border:1px solid #8c8c8c;background:none;color:#eeeeee;cursor:pointer;margin-right:10px}
.ve-p-trk{display:inline-block;position:relative;width:120px;height:10px;vertical-align:middle;border-bottom:1px solid rgba(255,255,255,.2)}
.ve-p-trk i{position:absolute;left:0;top:1px;width:8px;height:8px;background:#eeeeee;transform:rotate(45deg)}
"""

CSS = (CSS + CSS_SCENE).replace("%EASE_D%", EASE_D).replace("%EASE_A%", EASE_A).replace("%EASE_S%", EASE_S)


# ═════════════════════════════ 조각 함수 ═════════════════════════════
_uid = [0]


def uid(p="m"):
    _uid[0] += 1
    return f"ve-p-{p}{_uid[0]}"


def pb(label, kind="", icon=None, st="", cls="", attrs=""):
    """육각 알약. kind: pr(주 · 아이보리 / 밝게 먹) · ""(보조) · dg(위험 글) · ink(앱 inkButton 먹 채움). st: is-pr · is-fo · is-off."""
    i = vi(icon, 15) if icon else ""
    c = " ".join(x for x in ("v4-pill", kind, st, cls) if x)
    b = f'<button class="{c}" {attrs}><span>{i}{label}</span></button>'
    if "is-fo" in st:
        b = f'<span class="ve-p-fring"><i>{b}</i></span>'
    return f'<span class="ve-p-fabw">{b}</span>' if "ve-p-fab" in cls else b


def ib(icon, st="", label="", cls="", attrs=""):
    c = " ".join(x for x in ("ve-p-ib", st, cls) if x)
    return f'<button class="{c}" aria-label="{label}" {attrs}>{vi(icon, 19)}</button>'


def tb(label, st="", cls="", attrs=""):
    c = " ".join(x for x in ("ve-p-tb", st, cls) if x)
    return f'<button class="{c}" {attrs}>{label}</button>'


def save(state):
    ic_, lb, c = {"ok": ("cloud", "저장됨", ""), "ing": ("sync", "저장 중", ""), "err": ("error", "저장 실패", " is-err")}[state]
    return f'<span class="ve-p-save{c}">{vi(ic_, 13)}{lb}</span>'


def tbar(title, small="", lead="menu", right="", lead_st=""):
    """위 막대 — 2단 머리(키트 v4-top 자리 그대로) + 이 변형 아이콘."""
    ld = f'<span class="ld {lead_st}" role="button" tabindex="0">{vi(lead, 19)}</span>' if lead else ""
    sm = f"<small>{small}</small>" if small else ""
    return f'<div class="v4-top">{ld}<span class="tt">{sm}<b>{title}</b></span><span class="ve-p-rt">{right}</span></div>'


def sw(inner, label, full=False):
    return f'<div class="ve-p-sw{" full" if full else ""}">{inner}<i>{label}</i></div>'


def spec(rows):
    h = "<tr><th>항목</th><th>값 (dp · sp · ms)</th><th>300 틀 (px)</th><th>색 · 토큰 (어둡게 / 밝게)</th><th>앱 파일:줄</th></tr>"
    return '<table class="ve-p-spec">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


def plate(title, body, rows=None, desc="", w=1060, where="", cls="", common=False):
    """같은 body 함수를 어둡게 · 밝게 두 번 찍는다. where = 이 부품을 쓰는 앱 화면."""
    sp = spec(rows) if rows else ""
    wh = f'<span class="ve-p-where{" cm" if common else ""}">{where}</span>' if where else ""
    return (f'<figure class="ve-p-fig {cls}" style="width:{w}px;max-width:100%"><div class="ve-p-pl">'
            f'<div class="ve-p-hf ve-p-dk v4-v ve-p-v"><span class="ve-p-md">어둡게 · 먹 #111111</span>{body(True)}</div>'
            f'<div class="ve-p-hf ve-p-lt v4-v lt ve-p-v"><span class="ve-p-md">밝게 · #F9F9F9</span>{body(False)}</div></div>'
            f'<figcaption class="ve-p-cap">{wh}<b>{title}</b>{f"<span>{desc}</span>" if desc else ""}{sp}</figcaption></figure>')


def grid(cols, rows):
    h = '<span></span>' + "".join(f'<span class="ve-p-gh">{x}</span>' for x in cols)
    b = "".join(f'<span class="ve-p-rh">{r}</span>' + "".join(f'<span class="ve-p-gc">{x}</span>' for x in xs) for r, xs in rows)
    return f'<div class="ve-p-grid" style="--c:{len(cols)}">{h}{b}</div>'


def NA(t="앱에 없음"):
    return f'<span class="ve-p-na">{t}</span>'


def lk(t, st=""):
    return f'<span class="ve-p-lk {st}">{t}</span>'


def chk(on=False):
    return f'<span class="ve-p-chk{" on" if on else ""}"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>'


def rad(on=False, ink=False):
    return f'<span class="ve-p-rad{" on" if on else ""}{" ink" if ink else ""}"></span>'


def swc(on=False, st=""):
    return f'<span class="ve-p-swc{" on" if on else ""}{" " + st if st else ""}"></span>'


def toast_html(text, action=None, cls=""):
    ac = tb(action, attrs="data-ve-undo") if action else ""
    return f'<div class="ve-p-toast {cls}" data-ve-toast><i class="rl t"></i><i class="rl b"></i><b>{text}</b>{ac}</div>'


SPIN = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round">'
        '<path d="M12 3a9 9 0 1 1-8.2 5.3" /></svg>')


# ═════════════════════════════ 공통 부품 판 ═════════════════════════════
CM = "공통 — 모든 화면"


def p_topbar():
    def b(dark):
        return ('<div class="ve-p-stack" style="gap:2px">'
                + '<div class="ve-p-sub">위키 문서 — 위 줄 = 앱 부제 「위키 · 분류」, ⋮ · 저장 상태(오른쪽 끝)</div>'
                + tbar("리안", "위키 · 인물", "back", ib("more", label="메뉴") + save("ok"))
                + '<div class="ve-p-sub" style="margin-top:10px">원고 장 — 위 줄 = 앱 부제 「원고」 · 저장 상태 셋 · 앞 칸 눌림</div>'
                + tbar("연회 다음 날", "원고", "back", save("ok"))
                + tbar("연회 다음 날", "원고", "back", save("ing"), lead_st="is-pr")
                + tbar("연회 다음 날", "원고", "back", save("err"))
                + '<div class="ve-p-sub" style="margin-top:10px">개요 — 앱 부제 없음 → 위 줄 = 상위 화면 「서재」 · ≡ · 앞 칸 포커스</div>'
                + tbar("은빛 궁전의 밤", "서재", "menu", save("ok"), lead_st="is-fo")
                + '</div>')
    rows = [
        ("높이", "64dp", px(64), "바탕 = 화면 바탕(surfaceMap topBar = surface)", "Components.kt:135 · Editor.kt:576–622"),
        ("앞 칸 ≡ · ←", "48dp 칸 · 그림 24dp", f"{px(48)} · {px(24)}", "<code>--v4-t1</code> #eeeeee / #202020", "Components.kt:148–155"),
        ("앞 칸 뒤 세로 괘선", "1dp × 28dp", "1 · 22", "#ffffff 12% / #000000 12%", "키트 v4-top"),
        ("2단 머리 위 줄", "11.5sp 명조 400 · 자간 .06em · 한 줄", "9", "<code>--v4-t3</code> #8c8c8c / #6b6b6b — 앱 subtitle 글 그대로(없으면 상위 화면 이름)", "Components.kt:142"),
        ("2단 머리 아래 줄", "19sp 명조 400 · 한 줄 말줄임", "15", "<code>--v4-t1</code>", "Components.kt:141 (앱 titleLarge 20sp Bold)"),
        ("저장 상태", "그림 16dp + 4dp + 11.5sp 고딕 500", "13 · 9", "<code>--v4-t2</code> · 실패 #F2B8B5 / #B3261E", "Components.kt:312–323"),
        ("눌림 · 포커스", "원 48dp 덮개 10% / 8% · 바깥 2dp 고리", "38 · 2", "덮개 1단 글색 · 고리 1단 글색(표에 없어 정한 값)", "—"),
    ]
    return plate("① 위 막대 — 2단 머리(공통 문법 1)", b, rows,
                 "앱 그대로: 앞 칸 · 제목 · 오른쪽 동작 · 저장 상태의 자리와 순서. 바뀐 것: 앱의 부제(작은 글 · 제목 아래)를 제목 <b>위</b> 작은 명조 줄로 올리고, 제목을 굵은 명조 → 가는 명조로. "
                 "위 줄에는 앱이 이미 쓰는 글만 — 앱 부제, 부제가 없으면 상위 화면 이름(화면 모듈 ve_s1과 같게). 「저장 중」 그림은 앱처럼 돌리지 않는다.",
                 w=900, where=CM, common=True)


def p_pills():
    def b(dark):
        kinds = [("만들기", "pr"), ("취소", ""), ("영구 삭제", "dg")]
        rows = []
        for st, nm in (("", "기본"), ("is-pr", "눌림"), ("is-fo", "포커스"), ("is-off", "끔")):
            rows.append((nm, [pb(l, k, st=st) for l, k in kinds]))
        rows.append(("그림 포함", [pb("이어 쓰기", "pr", icon="manus"), pb("파일 열기", icon="fileopen"), pb("삭제", "dg", icon="delete_f")]))
        rows.append(("불러오는 중", [NA(), NA(), NA()]))
        return grid(["주 · Button", "보조 · Outlined · Text", "위험 · error 글"], rows)
    rows = [
        ("높이 · 누르는 칸", "48dp(앱 heightIn 48)", px(48), "—", "Library.kt:525–526"),
        ("양 끝 꼭짓점", "가로 14dp × 높이 절반 깎음(육각)", "11", "모서리 둥글림 없음", "키트 v4-pill"),
        ("테 · 포커스", "1dp · 포커스 = 1.5dp 틈 + 바깥 2dp 육각 고리", "1 · 2", "주 = 면 색 · 보조 · 위험 #ffffff 28% / #000000 28% · 고리 1단 글색", "—"),
        ("글", "15sp 명조 400 · 좌우 30dp", "12 · 24", "주 #202020 on #F4F1EA / #F4F1EA on #202020", "앱 labelLarge 14sp SemiBold"),
        ("안쪽 마름모 점", "5dp, 끝에서 14dp", "4 · 11", "글색 42–45%", "게임 알약"),
        ("눌림 · 끔", "글색 12% 덮개 150ms · 불투명 0.38 + 마름모 점 숨김", "—", "표준 (0.2,0,0,1)", "Common.kt:91–96 · NewDocSheet.kt:326 enabled"),
        ("먹 채움(되돌릴 수 있는 일)", "주와 같은 꼴(앱도 같은 M3 Button)", "—", "기밀로 숨기기 · 기밀 해제", "Common.kt:79 inkButton"),
    ]
    return plate("② 육각 알약 — 주 · 보조 · 위험 (공통 문법 2)", b, rows,
                 "주 = 아이보리(밝게는 먹), 보조 = 먹 + 가는 테, 위험 = 보조 꼴 + 붉은 글(게임도 위험을 면 색으로 칠하지 않음). 앱의 TextButton(확인 창 「취소」 · 「삭제」)도 알약으로 — 자리 · 순서는 앱 그대로 오른쪽 아래. "
                 "불러오는 중 상태는 앱에 없다(만들기 · 내보내기는 끝난 뒤 알림).", w=1060, where=CM, common=True)


def p_iconbtn():
    def b(dark):
        s = '<span class="ve-p-na">—</span>'
        send = lambda st="": f'<span class="ve-p-send {st}">{vi("send_f", 17)}</span>'  # noqa: E731
        g = grid(["더 보기 ⋮", "즐겨찾기", "닫기 · 바늘 ✕(공통 4)", "보내기(앱 보라 원)"], [
            ("기본", [ib("more", label="메뉴"), ib("star_o", label="즐겨찾기에 추가"), ib("close", label="닫기", cls="t1"), send()]),
            ("눌림", [ib("more", "is-pr"), ib("star_o", "is-pr"), ib("close", "is-pr", cls="t1"), send("is-pr")]),
            ("켬", [s, ib("star_f", cls="gd", label="즐겨찾기 해제"), s, s]),
            ("포커스", [ib("more", "is-fo"), ib("star_o", "is-fo"), ib("close", "is-fo", cls="t1"), send("is-fo")]),
            ("끔", [ib("more", "is-off"), ib("star_o", "is-off"), ib("close", "is-off", cls="t1"), send("is-off")]),
        ])
        fab = ('<div class="ve-p-sub" style="margin-top:14px">떠 있는 단추(앱 CvFab — 흰 면 + 머리카락 테) → 육각 알약 판 + 옅은 그림자</div>'
               '<div class="ve-p-rowx">'
               + sw(pb("새 문서", icon="add", cls="ve-p-fab"), "확장 · 기본")
               + sw(pb("새 문서", icon="add", cls="ve-p-fab", st="is-pr"), "눌림")
               + sw(pb("새 문서", icon="add", cls="ve-p-fab", st="is-fo"), "포커스")
               + sw(pb(vi("add", 19), cls="ve-p-fab sq"), "+ 만") + '</div>')
        return g + fab
    rows = [
        ("아이콘 단추", "48dp 칸 · 그림 24dp · 원 덮개", f"{px(48)} · {px(24)}", "그림 <code>--v4-t2</code> · 바늘 ✕ = 1단 글색", "M3 IconButton"),
        ("즐겨찾기 켬", "찬 별", "19", "앱 금 #C2AE98 / #76685A", "Library.kt:461–462"),
        ("바늘 ✕", "끝이 뾰족한 두 바늘 + 가운데 작은 별빛(채운 모양)", "19", "1단 글색", "CvIcons.Close · 키트 v4_x"),
        ("보내기", "48dp 원 · 찬 보내기 그림", "38", "accent #C4B8F4 / #4B3AA6 · 끔 = surfaceContainer + onSurfaceVariant", "Composer.kt:215–224"),
        ("떠 있는 단추", "56dp 높이 · 확장은 그림 + 글 · 그림자 2dp", "42–44", "판 #191919 / #fcfcfc + 머리카락 테", "Components.kt:160–177"),
    ]
    return plate("③ 아이콘 단추 · 바늘 ✕(공통 문법 4) · 보내기 · 떠 있는 단추", b, rows,
                 "닫기 · 취소 · 검색어 삭제 그림은 모두 바늘 ✕(게임 설정 기록: 모든 화면 · 창의 닫기). 앱 상태 색 그대로: 즐겨찾기 켬 = 금, 보내기 = 보라 원. "
                 "떠 있는 단추는 단추이므로 육각 알약 꼴로 — 자리(오른쪽 아래)와 글(「새 문서」 · 「새 프로젝트」 · 「노드 추가」)은 앱 그대로.",
                 w=1060, where=CM, common=True)


def p_toasts():
    def b(dark):
        return ('<div class="ve-p-stack ve-p-play ve-p-tph" style="gap:14px">'
                + toast_html("파일로 내보냈어요")
                + toast_html("「은빛 궁전의 밤」을 보관했어요", "되돌리기")
                + toast_html("내보내지 못했어요. 다른 곳에 저장해 보세요.")
                + '</div>')
    rows = [
        ("높이 · 자리", "최소 56dp · 화면 아래(앱 SnackbarHost 그대로)", "44", "판 #1a1a1a / #ffffff(앱 surfaceContainer 자리)", "Common.kt:55–67"),
        ("괘선 둘 + 마름모", "1dp × 2 · 양 끝 14%에서 옅어짐 · 가운데 마름모 6dp", "1 · 5", "#ffffff 28% / #000000 28% · 마름모 2단 글색", "게임 토스트 · 연결 · 관찰 안내 · 조사 프롬프트(4곳)"),
        ("글", "14sp 고딕 · 왼쪽 18dp", "11 · 14", "1단 글색", "앱 그대로"),
        ("동작 글", "14sp 고딕 600 · 48dp 칸", "11 · 38", "앱 보라 #C4B8F4 / #4B3AA6", "Common.kt:62 actionColor"),
        ("나타남(ve.rule)", "괘선이 가운데서 양쪽으로 300ms 표준 → 글 투명도 150(150ms 뒤)", "—", "동작 줄이기 = 투명도만", "앱 M3 스낵바 등장 자리"),
    ]
    return plate("④ 괘선 알림 — 스낵바 (공통 문법 3)", b, rows,
                 "앱의 둥근 회색 띠(14dp) → 판 + 위 · 아래 괘선. 동작 글 「되돌리기」는 앱처럼 보라 글(알약으로 만들지 않음 — 알림 한 줄을 가볍게). "
                 "「되돌리기」를 누르면 사라졌다가 다시 나타난다(눌러 보기).", w=900, where=CM, common=True)


def p_fields():
    def b(dark):
        bgx = "#111111" if dark else "#F9F9F9"
        f = lambda cls, lb, body: f'<div class="ve-p-fld {cls}" style="--ve-bgx:{bgx}"><span class="lb">{lb}</span>{body}</div>'  # noqa: E731
        col1 = ('<div class="ve-p-stack" style="gap:14px">'
                + sw(f'<div class="ve-p-fld" style="--ve-bgx:{bgx}"><span class="ph0">이름</span></div>', "비어 있음 — 라벨이 칸 안", True)
                + sw(f("on", "이름", '<span class="cur"></span><span class="ph0">인물 이름</span>'), "포커스 — 앱 보라(테 2dp · 라벨 · 커서)", True)
                + sw(f("", "한 줄 설명 (선택)", "왕립 감찰원 소속 탐정"), "값 있음", True)
                + sw(f("err", "헥스", '<span style="font-family:ui-monospace,Menlo,monospace">#C4B8F</span>')
                     + '<p class="ve-p-help err">0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</p>', "오류(색 고르기)", True)
                + sw(f'<div class="ve-p-fld" style="--ve-bgx:{bgx}"><input placeholder="눌러서 써 보기" aria-label="시험 입력칸"></div>', "눌러 보기 — 포커스 = 보라", True)
                + '</div>')
        col2 = ('<div class="ve-p-stack" style="gap:14px">'
                + sw(f'<div class="ve-p-srch">{vi("search", 17)}<span class="ph0">이름 · 본문 검색</span></div>', "찾기 칸 · 비어 있음", True)
                + sw(f'<div class="ve-p-srch">{vi("search", 17)}<span class="vl">실버<span class="cur"></span></span>{ib("close", label="검색어 삭제", cls="t1")}</div>',
                     "입력 중 — 끝에 바늘 ✕ 「검색어 삭제」", True)
                + sw(NA(), "찾기 칸 끔")
                + '</div>')
        return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{col1}{col2}</div>'
    rows = [
        ("입력칸", "53dp · 테 1dp(포커스 2dp) · 모서리 0(앱 4dp)", "42 · 1", "테 #8c8c8c / #7a7a7a(3:1 이상) · 면 #111111 / #FFFFFF · 포커스 accent", "NewDocSheet.kt:112–120 · 279–291"),
        ("라벨 · 힌트", "12sp 고딕 · 테 위에 얹음", "9.5", "2단 글 · 포커스 accent · 오류 error", "M3 OutlinedTextField"),
        ("오류 · 안내 글", "12sp 고딕 · 칸 아래 4dp", "9.5", "#F2B8B5 / #B3261E", "ColorPicker.kt:500–520"),
        ("찾기 칸", "53dp · 모서리 0(앱 999dp 알약) · 테 1dp · 그림 24dp", "42 · 19", "테 #8c8c8c / #7a7a7a · 면 #111111 / #FFFFFF(앱 surfaceContainer)", "Components.kt:269–294"),
        ("검색어 삭제", "48dp 칸 · 바늘 ✕", "38", "1단 글색", "Components.kt:282"),
    ]
    return plate("⑤ 입력칸 · 찾기 칸 — 각진 1dp 테", b, rows,
                 "자리 · 라벨 · 자리표시 · 오류 글 · 포커스 보라는 앱 그대로, 모서리만 0으로(4판 키트 입력칸 — 화면 모듈 ve_s1 · ve_s2와 같게). 찾기 칸도 알약 대신 같은 각진 칸 — 둥근 것은 스위치 · 칩 · 원 단추에만 남는다.",
                 w=1060, where=CM, common=True)


def p_controls():
    def b(dark):
        sws = grid(["끔", "켬"], [
            ("기본", [swc(), swc(True)]), ("눌림", [swc(st="is-pr"), swc(True, "is-pr")]),
            ("포커스", [swc(st="is-fo"), swc(True, "is-fo")]),
            ("끔", [f'<span class="is-off">{swc()}</span>', f'<span class="is-off">{swc(True)}</span>'])])
        ck = grid(["체크(보라)", "분류 라디오(보라)"], [
            ("안 고름", [f'<span class="ve-p-ctl">{chk()}</span>', f'<span class="ve-p-ctl">{rad()}</span>']),
            ("고름", [f'<span class="ve-p-ctl" data-ve-tg>{chk(True)}</span>', f'<span class="ve-p-ctl">{rad(True)}</span>']),
            ("눌림", [f'<span class="ve-p-ctl is-pr">{chk(True)}</span>', f'<span class="ve-p-ctl is-pr">{rad(True)}</span>']),
            ("포커스", [f'<span class="ve-p-ctl is-fo">{chk()}</span>', f'<span class="ve-p-ctl is-fo">{rad()}</span>'])])
        rr = ('<div data-ve-rg>'
              '<div class="ve-p-rr on" data-ve-r>' + rad(True, ink=True) + '<span class="tx"><b>어둡게만</b><i>흐림 없이 뒤 화면을 어둡게 해요</i><i class="h">처음 값 · 가장 가벼워요</i></span></div>'
              '<div class="ve-p-rr" data-ve-r>' + rad(False, ink=True) + '<span class="tx"><b>배경 블러</b><i>뒤 화면만 흐리게, 앞 면은 종이 그대로</i><i class="h">글자가 늘 또렷해요</i></span></div></div>')
        seg = ('<div class="ve-p-seg" data-ve-seg>' + pb("대사", cls="sm on") + pb("지침", cls="sm") + pb("장면", cls="sm") + '</div>'
               '<div class="ve-p-rowx" style="margin-top:8px;gap:14px">' + sw('<div class="ve-p-seg">' + pb("대사", cls="sm on") + pb("지침", cls="sm", st="is-pr") + pb("장면", cls="sm") + '</div>', "눌림 = 지침")
               + sw('<div class="ve-p-seg">' + pb("대사", cls="sm on", st="is-fo") + pb("지침", cls="sm") + pb("장면", cls="sm") + '</div>', "포커스 = 대사") + '</div>')
        chips = ('<div class="ve-p-chips" data-ve-chips>'
                 + pb("전체 9", cls="sm sub") + pb("인물 4", icon="person", cls="sm") + pb("장소 2", icon="place", cls="sm")
                 + pb("사건 1", icon="event", cls="sm", st="is-pr") + '</div>')
        sets = ('<div class="ve-p-set" data-ve-tg><span class="tx">큰 연출<i>봉인 · 모래시계 · 금 리본 · 액체 은</i></span>' + swc(True) + '</div>'
                '<div class="ve-p-set" data-ve-tg><span class="tx">자동 해상도 조절<i>끊기거나 뜨거워지면 해상도를 낮춤 · 끄면 연출 품질 그대로</i></span>' + swc() + '</div>')
        return (f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px 20px">'
                f'<div><div class="ve-p-sub">스위치 — M3 기본(먹)</div>{sws}</div>'
                f'<div><div class="ve-p-sub">체크 · 분류 라디오</div>{ck}</div>'
                f'<div><div class="ve-p-sub">설정 라디오 줄 — 고름 = 보라 테 + 보라 면, 라디오는 먹 (눌러 보기)</div>{rr}</div>'
                f'<div><div class="ve-p-sub">설정 스위치 줄 (눌러 보기)</div>{sets}</div>'
                f'<div><div class="ve-p-sub">고르기 막대(원고 모드 · 눌러 보기)</div>{seg}</div>'
                f'<div><div class="ve-p-sub">분류 칩(위키 목록 · 눌러 보기)</div>{chips}</div></div>')
    rows = [
        ("스위치", "52×32dp · 손잡이 16 → 24dp", "41×25", "켬 = primary #eeeeee / #202020 · 끔 = 테 outline", "EffectsContent.kt:281–297"),
        ("체크", "18dp · 테 2dp · 모서리 2dp", "14", "accent · ✓ onAccent", "Events.kt:139–141 · mindmap Dialogs.kt:314"),
        ("라디오", "20dp · 안 점 10dp", "16 · 8", "분류 = accent / 설정 줄 = primary(먹)", "wiki Dialogs.kt:178 · EffectsContent.kt:240"),
        ("설정 라디오 줄", "모서리 14dp · 고름 테 2dp", "11 · 1.6", "accent 테 + accentContainer #251F3D / #F1EEFB", "EffectsContent.kt:228–247"),
        ("고르기 막대", "폭 216dp · 칸 = 작은 육각 알약 45dp(앱 원고 36dp 칸 · 999dp 홈)", "171 · 36", "고른 칸 = #2a2a2a / #ebebeb 면 + 2단 테 · 나머지 2단 글 · 보라 없음", "Segmented.kt:40–86 · Composer.kt:149"),
        ("분류 칩", "작은 육각 알약 45dp(앱 32dp · 8dp FilterChip) · 그림 18dp · 마름모 점 없음", "36 · 14", "고름 = subtle #BDB6CF / #6E6491 테 + subtleContainer 면 + subtle 글", "WikiListScreen.kt:126–138 · AccentColors.kt:43–61"),
    ]
    return plate("⑥ 스위치 · 체크 · 라디오 · 고르기 막대 · 분류 칩", b, rows,
                 "E는 고름 표시를 금 테로 바꾸지 않는다. 앱의 색 역할 그대로: 체크 · 분류 라디오 = 보라, 설정 라디오 · 스위치 = 먹, 분류 칩 = 라일락. "
                 "스위치 · 체크 · 라디오는 앱 모양 그대로, 고르기 막대 · 분류 칩은 누르는 칸이라 작은 육각 알약(화면 모듈 ve_s2와 같게).",
                 w=1060, where=CM, common=True)


def p_misc():
    def b(dark):
        lr = ('<div class="ve-p-sl">' + "위키" + '</div>'
              f'<div class="ve-p-lr">{vi("person", 19, "ico")}<span class="tx"><b>리안</b><i>인물 · 왕립 감찰원 소속 탐정</i></span></div>'
              f'<div class="ve-p-lr is-pr">{vi("place", 19, "ico")}<span class="tx"><b>식기장</b><i>장소</i></span></div>'
              '<div class="ve-p-sl">원고</div>'
              f'<div class="ve-p-lr is-fo">{vi("book", 19, "ico")}<span class="tx"><b>동쪽 회랑</b><i>장 · 블록 9</i></span></div>')
        em = ('<div class="ve-p-empty"><b>진행 중인 프로젝트가 없어요</b><p>오른쪽 아래 「새 프로젝트」로 시작하거나, 「보관」에서 되돌려요.</p></div>')
        ld = f'<div class="ve-p-rowx" style="justify-content:center;gap:24px">{sw(f"<span class=ve-p-spin>{SPIN}</span>", "불러오는 중(진행 원)")}{sw(f"<span class=\'ve-p-spin st\'>{SPIN}</span>", "동작 줄이기 = 멈춘 호")}</div>'
        return (f'<div style="display:grid;grid-template-columns:1.1fr 1fr;gap:18px">'
                f'<div><div class="ve-p-sub">목록 줄(문서 연결 시트) — 기본 · 눌림 · 포커스</div>{lr}</div>'
                f'<div class="ve-p-stack" style="gap:16px"><div><div class="ve-p-sub">빈 화면(서재) — 제목 + 글, 그림 없음</div>{em}</div>{ld}</div></div>')
    rows = [
        ("목록 줄", "최소 56dp · 좌우 16 · 그림 24 · 사이 14", "44 · 13 · 19", "제목 titleMedium 16sp 600 · 보조 14sp 2단 · 머리카락 선", "Components.kt:203–235 · Pickers.kt:191–208"),
        ("묶음 이름", "14sp 600 · 위 20 · 아래 6", "11", "2단 글", "Components.kt:238–243"),
        ("빈 화면", "좌우 32 · 위아래 40 · 사이 8 · 그림 없음", "25 · 32 · 6", "제목 titleLarge 명조 Bold · 글 2단", "Components.kt:297–308 · Library.kt:240–245"),
        ("진행 원", "40dp · 선 2dp(앱 M3 기본)", "30", "1단 글색 · 1.2초 한 바퀴(불러오는 동안만)", "ImageCropDialog.kt:96 · NodesScreen.kt:470"),
    ]
    return plate("⑦ 목록 줄 · 묶음 이름 · 빈 화면 · 진행 원 — 앱 그대로", b, rows,
                 "장면 부품이 없는 화면(설정 · 시트 안 목록 · 조사 수첩)은 앱 목록 줄 그대로 — 행 문법(테 있는 짙은 행)은 서재 · 개요에만 쓴다(아래 장면 판 (마)). 빈 화면에 그림을 넣지 않는다(앱 EmptyState).",
                 w=1060, where=CM, common=True)


# ═════════════════════════════ 휴대폰 안: 메뉴 · 시트 · 확인 창 ═════════════════════════════
CHAPTERS = [("연회", "블록 12 · 에드먼드 그레이 · 연회는 끝났습니다. 은 식기는…"),
            ("연회 다음 날", "블록 27 · 리안 · 자물쇠는 처음부터 잠겨 있었군요…"),
            ("동쪽 회랑", "블록 9 · 마거릿 인 · 어젯밤 마지막으로 문을 닫은 건…")]


def _vroot(dark, inner):
    return f'<div class="v4-v ve-p-v{"" if dark else " lt"}" style="position:absolute;inset:0">{inner}</div>'


def _ch_list():
    rows = "".join(f'<div style="display:flex;align-items:center;min-height:50.5px;padding:6px 2px 6px 13px;box-sizing:border-box">'
                   f'<span style="flex:1;min-width:0"><b style="display:block;font:600 12.6px/1.3 var(--fs);color:var(--v4-t1)">{t}</b>'
                   f'<i style="display:block;font-style:normal;font-size:11px;line-height:1.45;color:var(--v4-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{s}</i></span>'
                   f'{ib("more", label="「" + t + "」 메뉴", attrs="data-ve-mo" if i == 0 else "")}</div>'
                   for i, (t, s) in enumerate(CHAPTERS))
    return (tbar("원고", "", "menu", save("ok")) + f'<div class="ve-p-sc" style="padding:2px 0 0">{rows}</div>'
            + f'<div style="position:absolute;right:13px;bottom:18px">{pb("새 장", icon="add", cls="ve-p-fab")}</div>')


def ph_menu(dark):
    mn = ('<div class="ve-p-pn ve-p-mn" style="right:12px;top:118px">'
          f'<button class="ve-p-mi">{vi("Outlined.DriveFileRenameOutline", 18, "ico")}제목 수정</button>'
          f'<button class="ve-p-mi is-off">{vi("up", 18, "ico")}위로 옮기기</button>'
          f'<button class="ve-p-mi is-pr">{vi("down", 18, "ico")}아래로 옮기기</button>'
          f'<button class="ve-p-mi">{vi("inventory", 18, "ico")}보관</button></div>')
    body = _vroot(dark, _ch_list() + mn)
    return phone(f'<div class="ve-p-mgo ve-p-play" style="position:absolute;inset:0">{body}</div>', "ink", dark, cls="ve-p-ph",
                 label=f"⑧-1 메뉴 — 원고 장 ⋮ ({'어둡게' if dark else '밝게'})",
                 sub="앱 CvDropdownMenu 그대로(판 · 모서리 4dp · 그림자, 줄 48dp). 첫 장이라 「위로 옮기기」 끔(0.38), 「아래로 옮기기」 눌림. 펼침 150ms 표준.")


def ph_sheet(dark):
    bgx = "#1a1a1a" if dark else "#fcfcfc"
    fld = lambda lb, ph, on=False: (f'<div class="ve-p-fld{" on" if on else ""}" style="--ve-bgx:{bgx}"><span class="lb">{lb}</span>'  # noqa: E731
                                     f'{"<span class=cur></span>" if on else ""}<span class="ph0">{ph}</span></div>')
    sheet = ('<div class="ve-p-dim"></div><div class="ve-p-pn ve-p-shee"><span class="hdl"></span>'
             '<div class="ve-p-shh"><small>서재</small><b>새 프로젝트</b></div>'
             + fld("제목", "예: 유리등 항로", True) + '<div style="height:13px"></div>' + fld("한 줄 소개 (나중에 써도 돼요)", "이 이야기는…")
             + f'<div class="ve-p-acts half">{pb("취소", attrs="data-ve-shx")}{pb("만들기", "pr", attrs="data-ve-shx")}</div></div>')
    lib = (tbar("서재", "", "menu", ib("fileopen", label="파일 열기"))
           + '<div class="ve-p-sc"><div class="ve-p-libh"><b>서재</b><span class="ve-p-cnt">진행 중 <span class="ve-p-num sm">3</span>보관 <span class="ve-p-num sm">1</span></span></div></div>')
    return phone(f'<div class="ve-p-shph ve-p-shgo" style="position:absolute;inset:0">{_vroot(dark, lib + sheet)}</div>', "ink", dark, cls="ve-p-ph",
                 label=f"⑧-2 시트 — 새 프로젝트 ({'어둡게' if dark else '밝게'} · 눌러 보기)",
                 sub="앱 ModalBottomSheet 자리 · 순서 그대로(위 28dp 둥글림 · 손잡이). 제목만 2단 머리(위 줄 = 상위 화면 「서재」). 단추 둘은 반씩 육각 알약. 덮개 = 검정 .32(앱은 뒤 흐림 16dp를 더함 · 시안은 흐림 없이). 오름 300 강조 감속 · 내림 200 강조 가속(ve.sheet).")


def ph_dialog(dark):
    dlg = ('<div class="ve-p-dim"></div><div class="ve-p-pn ve-p-dlg">'
           '<h4>「실버리움 연구 노트」를 삭제할까요?</h4>'
           '<p>프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
           f'<div class="ve-p-acts">{pb("취소", attrs="data-ve-dx")}{pb("영구 삭제", "dg", attrs="data-ve-dx")}</div></div>')
    lib = (tbar("서재", "", "menu", ib("fileopen", label="파일 열기"))
           + '<div class="ve-p-sc"><div class="ve-p-libh"><b>보관</b><span class="ve-p-cnt">진행 중 <span class="ve-p-num sm">3</span></span></div></div>')
    return phone(f'<div class="ve-p-dph ve-p-dgo" style="position:absolute;inset:0">{_vroot(dark, lib + dlg)}</div>', "ink", dark, cls="ve-p-ph",
                 label=f"⑧-3 확인 창 — 영구 삭제 ({'어둡게' if dark else '밝게'} · 눌러 보기)",
                 sub="앱 AlertDialog 그대로(모서리 28dp · 제목 · 글 · 오른쪽 아래 단추). 제목에 붓질 띠 없음 — E는 붓질 띠를 쓰지 않는다. 「취소」 보조 · 「영구 삭제」 위험 알약. 나타남 250 / 사라짐 150(ve.dialog).")


# ═════════════════════════════ 장면 부품 판 ═════════════════════════════
def _blk(inner, cls="", attrs=""):
    return f'<div class="ve-p-blk {cls}" {attrs}><i class="mo"></i>{inner}</div>'


def av(name, cls=""):
    """초상 — 인물 문서 프로필 그림(있을 때) 또는 이름 첫 글자. 이름 없음 = 「?」 2단 글."""
    kind = PORTRAIT.get(name) if name else None
    inner = art(kind, 30, 30) if kind else (name[:1] if name else "?")
    nn = "" if name else " nn"
    return f'<span class="ve-p-av {cls}{nn}">{inner}</span>'


def _dl(name, text):
    nn = "" if name else " nn"
    return (f'<div class="ve-p-dl">{av(name)}<i class="ve-p-vl"></i><div class="ve-p-dlc"><span class="nm{nn}">{name or "이름 없음"}</span>'
            f'<span class="tx">{text}</span></div></div>')


def p_dialogue():
    def b(dark):
        return ('<div class="ve-p-play" data-ve-blocks>'
                + '<div class="ve-p-sub">장면 · 지침 — 앱 꼴(반대 색 띠 · 점선 칸), 모서리 3px</div>'
                + _blk(f'<div class="ve-p-scn">연회 다음 날 아침, {lk("식기장")} 앞</div>', attrs="data-ve-b")
                + _blk('<div class="ve-p-dr">마거릿이 빈 칸을 가리키며 한 걸음 물러선다.</div>', attrs="data-ve-b")
                + '<div class="ve-p-sub">대사 = 자막 — 기본 · 고름(블록을 눌러 보기)</div>'
                + _blk(_dl("마거릿 인", "어젯밤 마지막으로 문을 닫은 건 분명 저예요."), attrs="data-ve-b")
                + _blk(_dl("에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다."), "sel", attrs="data-ve-b")
                + '<div class="ve-p-sub">들림(꾹 눌러 끌기) · 링크 눌림 · 이름 없음</div>'
                + _blk(_dl("리안", f'자물쇠는 처음부터 잠겨 있었군요. 그렇다면 은은 {lk("실버리움", "is-pr")}처럼 틈으로 스며 나간 겁니다.'), "lift")
                + _blk(_dl("", "누가 거기 있었지?"))
                + '<div class="ve-p-sub">보낸 블록 — 아래 8dp에서 올라옴 200ms(ve.line) → 저장 순간 빛 900ms</div>'
                + _blk(_dl("리안", f'오늘 밤 {lk("동쪽 회랑")}을 다시 걸어 보죠.'), "ve-p-new", attrs="data-ve-new")
                + '</div>')
    rows = [
        ("초상", "36dp 원 · 인물 프로필 그림, 없으면 이름 첫 글자 · 테 1dp", "28", "면 surfaceContainer · 테 #ffffff 26% / #000000 28%", "Blocks.kt:180–186 · Portraits.kt:36–55"),
        ("가는 세로 선", "초상과 「이름 · 글」 묶음 사이 1dp, 아래 30%에서 옅어짐 · 양옆 12dp", "1 · 9", "2단 테 색", "게임 대화 자막(초상 · 이름 · 세로 선)"),
        ("이름", "15sp 명조 400 · 자간 .02em(앱 labelLarge 고딕 600) · 이름 없음 = 「이름 없음」", "12", "1단 글(흰 명조 — 금 아님) · 이름 없음 2단 글", "Blocks.kt:188 · Util.kt:34"),
        ("대사 글", "16sp / 1.6", "12.5", "1단 글", "Theme.kt:169–173"),
        ("지침 · 장면", "앱 꼴 그대로(점선 1.5dp 칸 · 반대 색 띠), 모서리 14 · 0dp → 4dp", "3", "점선 outline #606060 / #bbbbbb · 띠 #eeeeee / #202020", "Blocks.kt:190–200"),
        ("링크 [[이름]]", "밑줄 1dp · 눌림 = linkContainer 면", "—", "#8FB2F2 / #3A4A8C · 띠 위 = linkOnBand", "Blocks.kt:202–233"),
        ("고름", "보라 테 1.5dp(바깥) · 모서리 4dp", "1.5 · 3", "accent #C4B8F4 / #4B3AA6", "Blocks.kt:95–110"),
        ("들림", "1.01배 + 그림자 + 판 면 + 1dp 테", "—", "판 #1a1a1a / #FFFFFF", "Blocks.kt:112–130"),
        ("저장 순간", "glow 면 .16 → 0, 900ms · 동작 줄이기 = 900ms 뒤 한 번에 꺼짐", "—", "glow #8F72E6 / #6C46C4", "Blocks.kt:132–150"),
        ("보낸 블록(ve.line)", "아래 8dp → 0 + 투명도, 200ms 강조 감속 · 동작 줄이기 = 투명도 150", "6.3", "—", "(새 효과) 앱은 바로 나타남"),
    ]
    return plate("(가) 대화 자막 — 원고 대사 블록", b, rows,
                 "판 없는 자막: 초상 | 가는 세로 선 | 이름(흰 명조) + 대사. 역할 표시 · 이름 띠 · 말풍선은 없다. 지침 · 장면 블록과 고름 · 들림 · 저장 순간은 앱 동작 그대로 — 자막 꼴은 대사에만. "
                 "「다시 보기」로 보낸 블록 올라옴 → 저장 순간 빛을 돌려 볼 수 있다. 값은 원고 화면(ve_s2)과 같다.",
                 w=1060, where="원고 장 편집기에만")


def _ch(n, cur, st=""):
    on = n == cur
    return (f'<button class="ve-p-ch{" on" if on else ""}{" " + st if st else ""}" data-ve-n="{n}"><span class="ico">{av(n, "sel" if on else "")}</span>'
            f'<span class="tx">{n}</span><span class="ck">{vi("check", 16)}</span></button>')


def _speaker_menu(cur="에드먼드 그레이"):
    rows = ('<span class="lab">이 장의 화자 · 최근 쓴 순</span>' + _ch("에드먼드 그레이", cur) + _ch("마거릿 인", cur) + _ch("리안", cur)
            + '<span class="lab">인물</span>' + _ch("왕비 엘리너", cur)
            + f'<button class="ve-p-ch" data-ve-n="" style="margin-top:6px"><span class="ico">{vi("noname", 16)}</span><span class="tx">이름 없음</span><span class="ck">{vi("check", 16)}</span></button>'
            + f'<button class="ve-p-ch"><span class="ico">{vi("padd", 16)}</span><span class="tx">새 인물…</span><span class="ck"></span></button>')
    return f'<div class="ve-p-chs op" data-ve-spk role="menu">{rows}</div>'


def p_choices():
    def b(dark):
        states = ('<div class="ve-p-chs" style="background:none;padding:0;gap:10px">'
                  + sw(_ch("마거릿 인", ""), "기본", True) + sw(_ch("마거릿 인", "", "is-pr"), "눌림 — 면 밝게 · 오른쪽으로 3px 밀림", True)
                  + sw(_ch("마거릿 인", "", "is-fo"), "포커스 — 안쪽 2dp 고리", True)
                  + sw(_ch("에드먼드 그레이", "에드먼드 그레이"), "지금 화자 — 초상 보라 고리 · 보라 ✓", True) + '</div>')
        comp = ('<div class="ve-p-cpr" style="margin-top:10px">'
                f'<span class="ve-p-spk" data-ve-ring>{av("에드먼드 그레이")}<i></i></span>'
                '<span class="ve-p-hexf"><span>에드먼드 그레이의 대사</span></span>'
                f'<span class="ve-p-send is-off">{vi("send_f", 17)}</span></div>')
        return (f'<div style="display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:start">'
                f'<div><div class="ve-p-sub">화자 메뉴(눌러 보기) — 판 없이 떠 있는 행</div>{_speaker_menu()}{comp}</div>'
                f'<div><div class="ve-p-sub">행 상태</div>{states}</div></div>')
    rows = [
        ("자리", "입력칸 왼쪽 화자 단추 위(앱 그대로) · 판 대신 바탕 90% 덮개 띠", "폭 204", "#111111 90% / #F9F9F9 92%", "Pickers.kt:54–111"),
        ("묶음 이름", "「이 장의 화자 · 최근 쓴 순」 · 「인물」", "9", "2단 글", "Pickers.kt:62 · 80"),
        ("선택지 행", "48dp · 행마다 판 면 + 1px 테 + 그림자 · 모서리 0 · 사이 4dp", "38 · 1 · 3", "판 #1a1a1a / #FFFFFF · 테 #ffffff 26% / #000000 28%", "게임 대화 선택지(세로 행)"),
        ("아바타 · 지금 고리", "32dp · 지금 화자 = 보라 고리(원 밖 2dp 띄우고 2dp)", "25 · 3", "accent", "Portraits.kt:36–55"),
        ("지금 화자 ✓", "오른쪽 끝 ✓ 20dp", "16", "accent", "Pickers.kt:96–100"),
        ("눌림", "면 밝게 + 오른쪽 3px 밀림 120ms", "3", "#2a2a2a / #ebebeb", "게임 선택지 눌림"),
        ("펼침", "행이 아래에서 차례로 올라옴 150ms(15ms씩) · 동작 줄이기 = 투명도", "—", "—", "(새 효과)"),
        ("화자 단추", "48dp · 아바타 40dp · 늘 보라 고리 · 바뀌면 10dp 퍼짐 900ms 한 번", "38 · 30", "accent · 동작 줄이기 = 퍼짐 없음", "Composer.kt:228–266"),
        ("대사 입력칸", "육각 알약 꼴 · 테 1dp · 자리표시 「X의 대사」", "38", "테 #8c8c8c / #7a7a7a · 자리표시 3단 글", "Composer.kt:283–343 · 화면 모듈 ve_s2 값"),
    ]
    return plate("(나) 세로 선택지 행 — 원고 화자 고르기", b, rows,
                 "앱 메뉴의 자리 · 항목 · 순서 · 보라 ✓는 그대로 두고, 판 없이 떠 있는 테 두른 행으로 — 게임 대화 선택지처럼 한 줄씩 끊어 읽힌다. "
                 "행을 누르면 지금 화자가 옮겨 가고 아래 화자 단추 고리가 한 번 퍼진다(눌러 보기). 값은 원고 화면(ve_s2)과 같다.",
                 w=1060, where="원고 장 편집기에만 (입력칸 화자 단추)")


# ── 추리 보드 · 단서판 ──
def _arrow(x1, y1, x2, y2):
    """받는 쪽 화살촉 7dp ≈ 5.5px."""
    h, w = 5.5, 3.0
    if y1 == y2:
        sg = 1 if x2 > x1 else -1
        return f'<polygon points="{x2},{y2} {x2 - sg * h},{y2 - w} {x2 - sg * h},{y2 + w}"/>'
    sg = 1 if y2 > y1 else -1
    return f'<polygon points="{x2},{y2} {x2 - w},{y2 - sg * h} {x2 + w},{y2 - sg * h}"/>'


def _links(segs, w, h):
    """segs: (x1, y1, x2, y2, 이름, 종류 rel|ft, 굵게). 앱 선 = 가로 · 세로로 꺾임. 관계 = 실선 + 시작 빈 원 + 받는 쪽 화살촉, 각주 = 점선 + 양 끝 빈 원."""
    out = []
    for i, seg in enumerate(segs):
        x1, y1, x2, y2, lab, kind, strong = seg[:7]
        ids = seg[7] if len(seg) > 7 else ""
        d = f"M{x1} {y1}" + (f"H{x2}" if y1 == y2 else (f"V{y2}" if x1 == x2 else f"H{(x1 + x2) // 2}V{y2}H{x2}"))
        cls = ("ft " if kind == "ft" else "") + ("st" if strong else "")
        dl = f' style="animation-delay:{80 * i}ms"'
        if kind == "ft":
            body = f'<path d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.6"/><circle cx="{x2}" cy="{y2}" r="2.6"/>'
        else:
            body = f'<path d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.6"/>' + _arrow(x1, y1, x2, y2)
        if lab:
            tx = (x1 + x2) / 2 + (6 if x1 == x2 else 0)
            ty = (y1 + y2) / 2 + (3 if x1 == x2 else -4)
            body += f'<text x="{tx:.0f}" y="{ty:.0f}" text-anchor="{"start" if x1 == x2 else "middle"}">{lab}</text>'
        out.append(f'<g class="{cls.strip()}" data-e="{ids}"{dl}>{body}</g>')
    return f'<svg class="ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}</svg>'


def _note(x, y, w, h, kind, text, seed=3, cls="", ph0=False, delay=0, attrs=""):
    pos = f"left:{x}px;top:{y}px;" if x is not None else ""
    dl = f"animation-delay:{delay}ms;" if delay else ""
    return (f'<div class="ve-p-c ve-p-pin{" rel" if x is None else ""} {cls}" style="{pos}{dl}width:{w}px;height:{h}px" {attrs}>'
            f'<div class="ve-p-n{" ph0" if ph0 else ""}" style="clip-path:{torn_clip(14, 1.8, seed, "all")}">'
            f'{f"<span class=k>{kind}</span>" if kind else ""}{text}</div><span class="sel"></span></div>')


def _photo(x, y, w, kind, name, role, icon="person", cls="", delay=0, attrs=""):
    """흰 테 사진 — 인물 문서 프로필 그림이 있으면 그 그림, 없으면 어두운 창에 분류 그림(앱 노드 그림)."""
    ph = int(w * .75)
    h = ph + 8 + 18
    pos = f"left:{x}px;top:{y}px;" if x is not None else ""
    dl = f"animation-delay:{delay}ms;" if delay else ""
    pic = art(kind, w - 8, ph) if kind else f'<span class="win" style="height:{ph}px">{vi(icon, 22)}</span>'
    return (f'<div class="ve-p-c ve-p-pin{" rel" if x is None else ""} {cls}" style="{pos}{dl}width:{w}px;height:{h}px" {attrs}>'
            f'<div class="ve-p-p">{pic}<span class="cp">{name}<i>{role}</i></span></div><span class="sel"></span></div>')


def board_scene(w=466, h=286):
    segs = [(142, 50, 176, 50, "용의", "rel", True, "n1 n2"),
            (72, 104, 72, 170, "현장", "rel", False, "n1 n4"),
            (142, 222, 176, 222, "발견", "ft", False, "n4 n5"),
            (294, 50, 330, 50, "등장", "rel", True, "n2 n3")]
    nodes = (_note(14, 16, 128, 88, "사건", "연회가 끝난 다음 날 아침, 은 식기 넷이 사라졌다.", 5, attrs='data-ve-node="n1"')
             + _photo(176, 12, 118, "butler", "에드먼드 그레이", "인물", cls="on", delay=40, attrs='data-ve-node="n2"')
             + _photo(330, 12, 118, None, "연회 다음 날", "원고", icon="quill", delay=80, attrs='data-ve-node="n3"')
             + _photo(24, 170, 118, "cabinet", "식기장", "장소", delay=120, attrs='data-ve-node="n4"')
             + _note(176, 186, 128, 74, "메모", "자물쇠는 처음부터 잠겨 있었다.", 6, delay=160, attrs='data-ve-node="n5"'))
    return f'<div class="ve-p-board" style="width:{w}px;height:{h}px;max-width:100%">{_links(segs, w, h)}{nodes}</div>'


def p_board():
    def b(dark):
        return ('<div class="ve-p-play" data-ve-board>'
                + '<div class="ve-p-sub">숯빛 판(밝게 = 옅은 회갈 판) — 쪽지 · 흰 테 사진 · 앱 선 + 끝 원 (노드를 눌러 보기)</div>'
                + board_scene() + '</div>')
    rows = [
        ("판 · 점 격자", "점 1.5dp, 24dp 간격", "1.8 · 19", "#1c1c1e · 점 #ffffff 10% / #DDDBD5 · 점 #000000 14%", "MapCanvas.kt:216–230"),
        ("단서 쪽지(메모)", "네 변 찢긴 가장자리 · 위에 종류 작은 글 · 그림자 둘", "폭 128", "#E9E6DF / #FCFCFC · 글 #202020(13.07:1) · 종류 #646464", "MapLogic.kt:53–61 · MapCanvas.kt:505–515"),
        ("문서 노드 = 흰 테 사진", "테 5dp · 프로필 그림(없으면 어두운 창 + 분류 그림) · 아래 이름 + 분류", "폭 118(상태 판은 칸 폭 때문에 104) · 테 4", "#F5F4F0 / #FFFFFF · 창 #2a2a2c + 그림 #d0d0d0(9.29:1) · 이름 #202020 · 분류 #646464", "MapCanvas.kt:452–500 · MapLogic.kt:145–159"),
        ("장 노드", "같은 사진 · 창에 장 그림(HistoryEdu) · 부제 「원고」", "—", "—", "MapLogic.kt:161–172"),
        ("관계 선", "1.5dp 실선 · 고른 노드 쪽 2.5dp · 시작 빈 원 3.3dp · 받는 쪽 화살촉 7dp", "1.2 / 2 · r2.6 · 5.5", "subtle #BDB6CF / #6E6491", "MapCanvas.kt:240–290"),
        ("각주 선", "점선 5/4dp · 양 끝 빈 원 · 화살촉 없음", "4/3.2", "subtle", "MapCanvas.kt:262–270"),
        ("관계 이름", "선 위 글 · 판 색 테두리로 띄움(앱 알약 → 글만)", "9.5", "link #8FB2F2 / #3A4A8C", "MapCanvas.kt:532–542"),
        ("고름", "바깥 5px 보라 테 1.5dp + 2px 들림 · 면은 종이 그대로(앱 = accentContainer 면)", "1.5", "accent", "MapCanvas.kt:518–525"),
        ("놓임(ve.pin)", "위 6dp에서 내려앉음 200ms 강조 감속, 40ms씩", "4.7", "동작 줄이기 = 즉시", "(새 효과) 앱은 바로 나타남"),
        ("선 그어짐(ve.dash)", "시작 → 끝으로 드러남 450ms 표준, 이름은 380ms 뒤", "—", "동작 줄이기 = 즉시", "(새 효과)"),
    ]
    return plate("(다) 단서판 — 추리 보드 캔버스", b, rows,
                 "게임 추리 보드의 문법: 판 위에 찢긴 쪽지 · 흰 테 사진 · 끝에 원 단 선. 핀 · 장미창 · 붉은 실은 쓰지 않는다. 사진에는 앱에 있는 인물 프로필만 — 없으면 앱 노드 그림. "
                 "고른 노드에 닿은 선이 굵어진다(노드를 눌러 보기). 값은 추리 보드 화면(ve_s2)과 같다.",
                 w=1060, where="추리 보드 캔버스에만")


def p_board_states():
    def b(dark):
        def cell(inner, lab):
            return f'<div class="ve-p-sw" style="gap:10px">{inner}<i>{lab}</i></div>'
        brn = ('<div class="ve-p-c rel" style="width:120px;height:63px"><div class="ve-p-brn"><svg viewBox="0 0 120 63" width="120" height="63">'
               '<polygon points="60,2 118,31.5 60,61 2,31.5"/></svg><b>분기</b></div><span class="sel"></span></div>')
        fn = '<div class="ve-p-c rel" style="width:120px;height:38px"><div class="ve-p-fn2">빈 각주</div><span class="sel"></span></div>'
        return ('<div class="ve-p-board" style="padding:18px 12px 14px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px 8px;justify-items:center;align-items:end">'
                + cell(_note(None, None, 104, 60, "", "빈 메모", 7, ph0=True), "쪽지 · 비어 있음")
                + cell(_note(None, None, 104, 60, "메모", "열쇠는 하나뿐.", 9, cls="on"), "쪽지 · 고름")
                + cell(fn, "각주 · 비어 있음")
                + cell(brn, "분기")
                + cell(_photo(None, None, 104, "cabinet", "식기장", "장소", cls="on"), "문서 · 고름")
                + cell(_photo(None, None, 104, None, "왕비 엘리너", "인물 · 보관됨"), "보관한 문서(프로필 없음)")
                + cell(_photo(None, None, 104, None, "없는 문서", "삭제된 문서", icon="linkoff", cls="miss"), "지운 문서")
                + cell(_photo(None, None, 104, None, "연회", "원고", icon="quill"), "장")
                + '</div>')
    rows = [
        ("각주", "152×48dp · 작은 종이 + 안쪽 점선 테", "120×38", "쪽지 면 · 점선 #202020 50%", "MapCanvas.kt:480–490"),
        ("분기", "152×80dp 마름모 · 테 1.5dp · 「분기」", "120×63 · 1.2", "사진 면 · 테 #8c8c8c", "MapCanvas.kt:490–500"),
        ("빈 메모 · 빈 각주", "자리표시 글", "—", "#646464(종이 위 4.75:1) — 밝게 3단 #6b6b6b은 종이 위 4.28:1이라 쓰지 않음", "MapCanvas.kt:505–515"),
        ("보관한 문서", "부제 「분류 · 보관됨」", "—", "부제 #646464", "MapLogic.kt:154"),
        ("지운 문서", "투명도 .55 · 점선 테 · 「없는 문서」 / 「삭제된 문서」 · LinkOff", "—", "테 #8c8c8c / #7a7a7a", "MapLogic.kt:151–153 · MapCanvas.kt:470–478"),
    ]
    return plate("(다-2) 단서판 노드 상태 — 빈 · 고름 · 보관 · 지움 · 각주 · 분기 · 장", b, rows,
                 "부품 판에서 더한 값: 프로필 없는 문서 · 장 노드의 어두운 창(앱 노드 그림), 각주 · 분기 꼴 — 화면 모듈에 아직 없는 상태.",
                 w=1060, where="추리 보드 캔버스에만")


# ── 위키 · 기록 종이 ──
def _paper(cat_icon, cat_name, inner):
    return f'<div class="ve-p-rec"><div class="hb"><span class="bx">{vi(cat_icon, 12)}</span>{cat_name}</div><div class="bd">{inner}</div></div>'


def record_person():
    head = ('<div class="head"><span class="pt">' + art("butler", 55, 55) + '</span><div class="col">'
            f'<h4>에드먼드 그레이{vi("star_f", 14)}</h4>'
            '<div class="sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            f'<div class="af">{vi("shield", 14)}소속 {lk("궁전 시종단")}</div>'
            '<div class="tags"><span>#집사</span><span>#용의자</span></div></div></div>')
    ib = ('<div class="ve-p-ib2"><div class="r"><i>나이</i><b>쉰둘</b></div><div class="r"><i>직책</i><b>연회장 집사</b></div>'
          '<div class="r lkr"><i>소속</i><b class="lkv">궁전 시종단</b></div><div class="r"><i>처음 나옴</i><b class="bl">비어 있음</b></div></div>')
    pp = f'<p class="pp">서른 해째 {lk("식기장")}의 은 식기를 맡아 온 집사. 연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="fn">[1]</span></p>'
    return _paper("person", "인물", head + ib + pp)


def record_event():
    return _paper("event", "사건", '<span class="when">연회 다음 날 아침</span>'
                  f'<h4>은 식기 도난{vi("star_f", 14)}</h4><div class="sb">연회 다음 날 아침, 은 식기 넷이 사라졌다.</div>')


def p_record():
    def b(dark):
        return ('<div class="ve-p-play" data-ve-rec>'
                + '<div class="ve-p-sub">인물 문서 — 머리 띠(분류만) · 프로필 · 제목 · 부제 · 소속 · 태그 · 정보 상자 · 본문</div>'
                + record_person()
                + '<div class="ve-p-sub" style="margin-top:14px">사건 문서 — 때(금)는 제목 위 앱 자리 그대로</div>'
                + record_event() + '</div>')
    rows = [
        ("종이", "본문 칸 전체 · 안쪽 여백 16dp · 모서리 0 · 그림자", "13", "#FCFCFC / #FFFFFF — 어둡게 화면에서도 흰 종이(종이 안 글은 밝게 토큰)", "PageDetailScreen.kt:374–376 자리"),
        ("머리 띠", "38dp · 원 배지 26dp(분류 그림) + 분류 이름 14sp 명조 600 · 제목은 되풀이하지 않음", "30 · 20 · 11", "#283152 면 · 글 #EEEEEE(10.96:1) · 배지 #B9C3E0(7.23:1)", "PageParts.kt:228–260 머리 띠 자리"),
        ("프로필", "72dp 원(있을 때만)", "55", "테 #000000 28%", "PageParts.kt:110–116"),
        ("제목", "26sp Silvernia 400 + 금 별(즐겨찾기일 때)", "21 · 14", "#202020 · 별 #76685A(5.25:1)", "PageParts.kt:126–140"),
        ("때(사건)", "labelLarge SemiBold · 제목 위", "11", "#76685A", "PageParts.kt:118–124"),
        ("부제 · 소속", "bodyLarge → 14.5sp · 「소속 」 + 링크 SemiBold 밑줄 · 줄 48dp", "11.5 · 11 · 38", "#646464(5.77:1) · 링크 #3A4A8C(8.06:1)", "PageParts.kt:142–152"),
        ("태그", "999dp · subtle .6 테 · 「#태그」", "9.5", "#6E6491(5.26:1)", "PageParts.kt:209–218"),
        ("정보 상자", "모서리 4dp · 머리카락 테 · 위 2dp 금 선 · 라벨 84dp · 줄 40dp(링크 줄 48dp)", "3 · 1.6 · 66 · 32", "선 #A08F7C · 「비어 있음」 #646464", "PageParts.kt:228–361"),
        ("펼침(ve.unfold)", "머리 띠가 위에서 펴짐 300 → 90ms 늦게 몸이 위에서 아래로 드러남 300, 강조 감속", "—", "동작 줄이기 = 투명도 150", "(새 효과) 앱은 바로 나타남"),
    ]
    return plate("(라) 기록 종이 + 머리 띠 — 위키 문서 본문", b, rows,
                 "게임 기록 화면의 짙은 남청 머리 띠 + 흰 종이. 띠에는 분류만 — 제목 · 부제 · 소속 · 태그 · 정보 상자 · 본문은 앱 순서 그대로 종이 안에. 위키 목록 화면은 먹 그대로(종이 없음). "
                 "「다시 보기」로 펼침을 돌려 볼 수 있다. 값은 위키 화면(ve_s2)과 같다.",
                 w=1060, where="위키 문서 화면에만")


# ── 서재 · 개요 · 의뢰 목록 행 ──
CATROWS = [("manus", "원고", 3, "장", "블록 48"), ("person", "인물", 4, "명", "마거릿 인, 리안, 에드먼드 그레이…"),
           ("flag", "국가", None, "", "아직 없음"), ("place", "장소", 2, "곳", "동쪽 회랑, 식기장"), ("board", "추리 보드", 6, "노드", "연결 4")]


def _cr(icon, title, n, unit, sub, st="", chev=True):
    nn = f'<span class="rn"><span class="ve-p-num w">{n}</span><small>{unit}</small></span>' if n is not None else ""
    ch = f'<span class="chv">{vi("chev", 15)}</span>' if chev else ""
    return (f'<button class="ve-p-cr{" " + st if st else ""}"><span class="ico">{vi(icon, 17)}</span>'
            f'<span class="tx"><b>{title}</b><i>{sub}</i></span>{nn}{ch}</button>')


def _cover(kind):
    return f'<span class="ve-p-cvr">{art(kind, 38, 50).replace("<svg ", '<svg preserveAspectRatio="xMidYMid slice" ', 1)}</span>'


def p_rows():
    def b(dark):
        lib = ('<div class="ve-p-libh"><b>서재</b><span class="ve-p-cnt">진행 중 <span class="ve-p-num">3</span>보관 <span class="ve-p-num">1</span></span></div>'
               f'<button class="ve-p-cr" style="min-height:62px">{_cover("palace")}<span class="tx"><b style="font:700 12.6px/1.3 var(--fsr)">은빛 궁전의 밤</b>'
               '<i>오늘 9:41</i></span></button>'
               f'<button class="ve-p-cr is-pr" style="min-height:62px">{_cover("letters")}<span class="tx"><b style="font:700 12.6px/1.3 var(--fsr)">동쪽 회랑의 편지</b>'
               '<i>12월 14일</i></span></button>')
        ov = "".join(_cr(i, t, n, u, sb, "is-fo" if t == "장소" else "") for i, t, n, u, sb in CATROWS)
        ov += _cr("add", "분류 추가", None, "", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", chev=False)
        ov += '<div class="ve-p-gap"></div>' + _cr("inventory", "보관한 문서", 2, "개", "장 · 위키 문서")
        return (f'<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:14px">'
                f'<div><div class="ve-p-sub">서재 머리 · 목록 보기 줄(기본 · 눌림)</div>{lib}</div>'
                f'<div><div class="ve-p-sub">개요 분류 목록(포커스 = 장소)</div>{ov}</div></div>')
    rows = [
        ("행", "58dp 이상 · 모서리 0 · 사이 4dp · 왼쪽 16dp", "46–47 · 4 · 12", "#ffffff 4% 면 + 12% 테 / #FFFFFF 면 + #000000 12% 테", "Overview.kt:695–730 · LibraryLists.kt:103–128"),
        ("그림", "24dp(앱 36dp 둥근 칸 → 칸 없이)", "17", "2단 글", "Overview.kt:705–712"),
        ("제목 · 보조", "15sp 500 · 12sp 한 줄", "12 · 9.5", "1단 · 3단 글", "Overview.kt:714–722"),
        ("오른쪽 큰 가는 숫자", "Silvernia 200 25sp + 세는 말 12sp(앱 글 「4명 · …」을 수 · 이름으로 나눔)", "20 · 9.5", "1단 글(금 아님) · 세는 말 3단", "Overview.kt:607 · categorySummary"),
        ("서재 머리 수", "Silvernia 200 33sp · 「진행 중 · 보관」", "26", "1단 글", "LibraryShelf.kt:102–112"),
        ("› · 분류 추가 · 보관", "› 20dp · 분류 추가는 › 없음 · 보관 줄 앞 12dp 띄움", "15 · 9.5", "2단 글", "Overview.kt:602–660"),
        ("표지(목록 보기)", "48×64dp · 테 1px", "38×50", "#ffffff 26% / #000000 28%", "LibraryLists.kt:108"),
    ]
    return plate("(마) 의뢰 목록 행 + 큰 가는 숫자 — 서재 · 개요", b, rows,
                 "게임 의뢰 목록처럼 한 줄씩 테로 끊긴 짙은 반투명 행. 행 안의 글 · 순서 · ›는 앱 그대로, 앱 보조 글의 수만 오른쪽 큰 가는 숫자로 옮긴다(수 없는 분류는 숫자 없음). 값은 서재 · 개요 화면(ve_s1)과 같다.",
                 w=1060, where="서재 · 개요에만")


# ── 프로젝트 패널: 폰 덮개 = ▶ 띠 · 펼친 화면(늘 보임) = 캐릭터 레일 — 값은 화면 모듈(ve_s1)과 같게 ──
PANEL_NAV = [("dash", "개요"), ("manus", "원고"), ("board", "추리 보드"), ("wiki", "위키")]


def _panel_top():
    return ('<div class="pt">은빛 궁전의 밤</div><div class="pln"></div>'
            f'<div class="ve-p-sqs"><button class="ve-p-sqb" aria-label="서재로">{vi("library", 17)}</button>'
            f'<button class="ve-p-sqb" aria-label="프로젝트 설정">{vi("gear", 17)}</button>'
            f'<button class="ve-p-sqb gd" aria-label="즐겨찾기 해제 (지금 켜짐)">{vi("star_f", 17)}</button></div>'
            f'<div class="ve-p-srch" style="margin:0 3px 8px">{vi("search", 17)}<span class="ph0">이 프로젝트 검색</span></div>')


def _panel_docs():
    return ('<div class="ve-p-plb">장</div>'
            '<div class="ve-p-pd"><span class="t"><em>1</em> 연회</span></div>'
            '<div class="ve-p-pd cur"><span class="t"><em>2</em> 연회 다음 날</span><span class="orb"></span></div>'
            '<div class="ve-p-pd"><span class="t"><em>3</em> 동쪽 회랑</span></div>'
            '<div class="ve-p-plb">최근 위키 문서</div>'
            '<div class="ve-p-pd"><span class="t">실버리움</span></div><div class="ve-p-pd"><span class="t">리안</span></div>')


def panel_drawer(cur="원고", st=None):
    st = st or {}
    items = "".join(f'<button class="ve-p-pi{" cur" if n == cur else ""}{" " + st[n] if n in st else ""}" data-ve-pi>{vi(i, 18)}<span class="lb">{n}</span></button>'
                    for i, n in PANEL_NAV)
    items += f'<button class="ve-p-pi" data-ve-pi>{vi("star_o", 18)}<span class="lb">즐겨찾기</span><span class="tr">1</span></button>'
    return (f'<div class="ve-p-panel" data-ve-panel>{_panel_top()}{items}{_panel_docs()}<hr>'
            f'<button class="ve-p-pi">{vi("tune", 18)}<span class="lb">앱 설정</span></button></div>')


def panel_rail(cur="원고", st=None):
    st = st or {}
    items = "".join(f'<button class="ve-p-ri{" cur" if n == cur else ""}{" " + st[n] if n in st else ""}" data-ve-ri><span class="o">{vi(i, 15)}</span><span class="lb">{n}</span></button>'
                    for i, n in PANEL_NAV)
    items += f'<button class="ve-p-ri" data-ve-ri><span class="o">{vi("star_o", 15)}</span><span class="lb">즐겨찾기</span><span class="tr">1</span></button>'
    return (f'<div class="ve-p-panel rail" data-ve-panel>{_panel_top()}{items}{_panel_docs()}<hr>'
            f'<button class="ve-p-ri"><span class="o">{vi("tune", 15)}</span><span class="lb">앱 설정</span></button></div>')


PANEL_ROWS_COMMON = [
    ("패널 면", "앱 반대 색 띠 → E 판", "—", "#1a1a1a / #FFFFFF (앱 색 바꿈: 앱은 어둡게 흰 띠 · 밝게 검은 띠)", "ProjectPanel.kt:100–200 · surfaceMap navigation"),
    ("패널 이름 + 금 선", "21.5sp 명조 400 · 금 선 48dp", "17 · 38", "1단 글 · 선 #A08F7C", "ProjectPanel.kt:120–132"),
    ("정사각 단추 셋", "48dp · 모서리 0 · 테 1dp(누르는 칸 3:1)", "38", "테 #8c8c8c / #7a7a7a · 즐겨찾기 금 #C2AE98 / #76685A", "ProjectPanel.kt:136–150 · 256–278"),
    ("장 · 최근 문서 줄", "48dp · 원 · 꼬리 없음 · 고름은 글색만 · 금 「N장」 · 쓰는 중 구슬", "38", "2단 글 · 번호 금", "ProjectPanel.kt:178–198 · 335–388"),
]


def p_drawer():
    def b(dark):
        return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">'
                f'<div><div class="ve-p-sub">지금 = 원고(눌러 보기)</div>{panel_drawer()}</div>'
                f'<div><div class="ve-p-sub">눌림 = 개요 · 포커스 = 위키</div>{panel_drawer("원고", {"개요": "is-pr", "위키": "is-fo"})}</div></div>')
    rows = [
        ("항목", "58dp 줄 · 그림 24dp · 글 15sp", "46 · 19 · 12", "그림 2단 글 · 글 1단", "ProjectPanel.kt:281–332"),
        ("지금", "▶ 6px + 왼쪽 3dp 띠 + 남청 면 · 글 Bold", "6 · 3", "▶ · 띠 #8FB2F2 / #3A4A8C · 면 #283152 / #ECEEF7 (앱 색 바꿈: 보라 막대 → 남청)", "ProjectPanel.kt:300–318"),
    ] + PANEL_ROWS_COMMON
    return plate("(마-2) ▶ + 남청 띠 — 휴대폰 사이드 패널(≡ 덮개)", b, rows,
                 "「지금」이 있는 곳에만 ▶ + 남청 띠 — ≡로 여닫는 덮개 패널. 장 목록은 앱처럼 글색만 바뀐다(▶ 없음). 지금 색(보라 → 남청)은 앱 색 바꿈.",
                 w=900, where="휴대폰 사이드 패널(≡)에만")


def p_rail():
    def b(dark):
        return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">'
                f'<div><div class="ve-p-sub">지금 = 원고(눌러 보기)</div>{panel_rail()}</div>'
                f'<div><div class="ve-p-sub">눌림 = 개요 · 포커스 = 위키</div>{panel_rail("원고", {"개요": "is-pr", "위키": "is-fo"})}</div></div>')
    rows = [
        ("레일 줄", "58dp · 원 32dp(테 1dp) + 그림 18dp + 글(글은 빼지 않음) · 사이 12dp", "46 · 25 · 15 · 10", "원 테 #ffffff 26% / #000000 26% · 그림 2단 글", "ProjectPanel.kt:281–332"),
        ("지금 = 원 고리", "1.5px 고리 · 그림 1단 글색 · 글 Bold", "1.5", "#8FB2F2 / #3A4A8C", "게임 캐릭터 레일(원 아이콘 + 지금 고리)"),
        ("빛 꼬리", "원 가운데 → 오른쪽 끝, 위아래 7px 들임 · 움직이지 않음", "—", "#283152 / #ECEEF7 → 투명", "(새 효과) 앱은 bandSelection 면 + 보라 막대"),
        ("눌림 · 포커스", "줄 덮개 10% · 원 바깥 2dp 고리", "—", "1단 글색", "—"),
    ] + PANEL_ROWS_COMMON
    return plate("(바) 캐릭터 레일 — 펼친 화면에서 늘 보이는 패널", b, rows,
                 "펼친 화면에서 늘 떠 있는 같은 패널만 레일로: 원 아이콘 + 글, 지금 = 원 고리 + 남청 빛 꼬리(멈춤). 여닫는 덮개(폰 ≡)는 ▶ 띠. 규칙: 늘 보이는 패널 = 레일, 여닫는 덮개 = 목록.",
                 w=900, where="펼친 화면 패널에만")


# ═════════════════════════════ 휴대폰 판 묶음 ═════════════════════════════
def overlays_items():
    out = []
    for f in (ph_menu, ph_sheet, ph_dialog):
        out.append(f(True))
        out.append(f(False))
    return out


# ═════════════════════════════ 아이콘 구역 ═════════════════════════════
def _icon_groups():
    """ICONS 목록의 「# ── 묶음」 주석으로 묶는다(이 파일 원문에서 읽음)."""
    import re
    src = open(__file__, encoding="utf-8").read()
    blk = src[src.index("ICONS = ["):src.index("ICON_MAP = ")]
    groups, cur = [], None
    for line in blk.splitlines():
        m = re.match(r"\s*# ── (.+)", line)
        if m:
            cur = (m.group(1).strip(), [])
            groups.append(cur)
            continue
        m = re.match(r'\s*\("((?:AutoMirrored\.)?(?:Outlined|Filled)\.[A-Za-z0-9]+)",', line)
        if m and cur:
            cur[1].append(m.group(1))
    return groups


def _icc(key):
    name, where, body, col = key, ICON_MAP[key][0], ICON_MAP[key][1], ICON_MAP[key][2]
    c = f' class="{col}"' if col else ""
    return (f'<div class="ve-p-icc"><div class="pr"><span class="d"><span{c}>{vi_dp(key, 24)}</span></span>'
            f'<span class="l"><span{c}>{vi_dp(key, 24)}</span></span></div><b>{where}</b><code>Icons.{name}</code></div>')


def icons_items():
    groups = _icon_groups()
    n = sum(len(g[1]) for g in groups)
    assert n == len(ICONS) == len(APP_ICON_NAMES), (n, len(ICONS), len(APP_ICON_NAMES))
    out = []
    for title, keys in groups:
        out.append(f'<h3 class="ve-p-h3">{title} <small style="font:400 12px var(--fs);color:var(--ink2)">{len(keys)}</small></h3>'
                   f'<div class="ve-p-icg v4-v ve-p-v" style="flex-basis:100%">{"".join(_icc(k) for k in keys)}</div>')
    return out


def icon_rules():
    keys = ["Outlined.Search", "Outlined.Close", "Outlined.Hub", "Outlined.MoreVert", "Outlined.Inventory2", "Filled.Star", "Outlined.AccountTree", "AutoMirrored.Filled.Send"]
    keys = [k for k in keys if k in ICON_MAP]
    sizes = [14, 18, 20, 24, 32, 40]

    def sz_rows(lt):
        h = '<span class="ve-p-rh"></span>' + "".join(f'<span class="ve-p-rh" style="justify-self:center">{s}dp · {_sw(s)}</span>' for s in sizes) + "<span></span><span></span>"
        for k in keys[:5]:
            h += f'<span class="ve-p-rh">{ICON_MAP[k][0][:12]}</span>' + "".join(f'<span>{vi_dp(k, s)}</span>' for s in sizes) + "<span></span><span></span>"
        return f'<div class="ve-p-szr v4-v ve-p-v{" lt" if lt else ""}{" " if lt else ""}"{" style=color:#202020" if lt else " style=color:#eeeeee"}>{h}</div>'

    grid24 = ('<svg width="144" height="144" viewBox="0 0 24 24" aria-hidden="true">'
              + "".join(f'<path d="M{i} 0V24M0 {i}H24" stroke="#2a2a2a" stroke-width=".05"/>' for i in range(25))
              + '<rect x="3.5" y="3.5" width="17" height="17" fill="none" stroke="#3A4A8C" stroke-width=".12" stroke-dasharray=".4 .3"/>'
              + f'<g fill="none" stroke="#eeeeee" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round">{ICON_MAP["Outlined.Search"][1]}</g></svg>')
    demo = lambda k, cap: f'<div>{vi_dp(k, 40)}<span>{cap}</span></div>'  # noqa: E731
    kl = ('<div class="ve-p-kl" style="color:#eeeeee">'
          f'<div>{grid24}<span>24dp 격자 · 살아 있는 칸 3.5–20.5(남청 점선)</span></div>'
          + demo("Outlined.MoreVert", "점 = 찬 원")
          + demo("Outlined.Hub", "이음 끝 = 작은 빈 원")
          + demo("Outlined.Close", "닫기 = 바늘 ✕(채움)")
          + demo("Outlined.Inventory2", "네모 귀 1–1.5 둥글림")
          + f'<div><span style="color:#C2AE98">{vi_dp("Filled.Star", 40)}</span><span>앱이 찬 그림 = 채움(금)</span></div>'
          + '</div>')
    return [
        f'<figure class="ve-p-fig" style="width:1060px;max-width:100%"><div class="ve-p-pl">{kl}</div>'
        '<figcaption class="ve-p-cap"><b>선 규칙 「가는 자막 펜」</b><span>한 굵기(24dp에서 1.25dp — 게임 자막 · 괘선처럼 가늘게), 끝 · 꺾임 둥글게, 점은 찬 원. '
        '추리 보드 선과 같은 말로 이음 그림(Hub)의 끝만 작은 빈 원. 닫기는 4판 공통 바늘 ✕. 앱이 찬 그림을 쓰는 곳(즐겨찾기 켬 ★ · 고정 · 보내기 · 확인 원)만 채운다. '
        '장식(광택 · 겹선 · 그림자)은 넣지 않는다.</span></figcaption></figure>',
        f'<figure class="ve-p-fig" style="width:1060px;max-width:100%"><div class="ve-p-pl" style="flex-direction:column">{sz_rows(False)}{sz_rows(True)}</div>'
        '<figcaption class="ve-p-cap"><b>크기별 굵기 — 작을수록 조금 굵게(광학 보정)</b><span>14dp 1.6 · 18dp 1.45 · 20dp 1.35 · 24dp 1.25 · 32dp 1.1 · 40dp 1.0 (24 격자 단위). '
        '위 = 어둡게 #111111, 아래 = 밝게 #F9F9F9. 앱 크기: 패널 22–24dp · 줄 앞 24dp · 저장 상태 16dp · 칩 18dp · 노드 20dp.</span></figcaption></figure>',
    ]


# ═════════════════════════════ 토큰 구역 ═════════════════════════════
def _lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4  # noqa: E731
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


def cr(a, b):
    la, lb = _lum(a), _lum(b)
    return (max(la, lb) + .05) / (min(la, lb) + .05)


def _tk(head, rows):
    return ('<table class="ve-p-tk"><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
            + "".join("<tr>" + "".join(f"<td{' class=smp' if (isinstance(c, tuple)) else ''}>{c[0] if isinstance(c, tuple) else c}</td>" for c in r) + "</tr>" for r in rows) + "</table>")


def tokens_items():
    out = []
    # 글꼴
    T = [
        ("위 막대 위 줄(2단 머리)", "명조 400 · 11.5sp · 자간 .06em", "9", ('<span style="font:400 9px var(--fsr);letter-spacing:.06em;color:#8c8c8c">위키 · 인물</span>',), "Components.kt:142"),
        ("위 막대 제목", "명조 400 · 19sp", "15", ('<span style="font:400 15px var(--fsr)">연회 다음 날</span>',), "Components.kt:141"),
        ("시트 · 창 제목", "명조 400 · 19–20sp", "15–15.8", ('<span style="font:400 15.8px var(--fsr)">새 프로젝트</span>',), "Overlays.kt:136 · 175"),
        ("문서 제목", "Silvernia 400 · 26sp", "21", ('<span style="font:400 21px var(--fd)">에드먼드 그레이</span>',), "PageParts.kt:126"),
        ("큰 가는 숫자", "Silvernia 200 · 33 / 25sp", "26 / 20", ('<span style="font:200 26px var(--fd)">3</span> <span style="font:200 20px var(--fd)">48</span>',), "LibraryShelf.kt:104"),
        ("자막 이름", "명조 400 · 15sp", "12", ('<span style="font:400 12px var(--fsr)">마거릿 인</span>',), "Blocks.kt:188"),
        ("본문 · 대사", "고딕 400 · 16sp / 1.6", "12.5", ('<span style="font-size:12.5px">어젯밤 마지막으로 문을 닫은 건 분명 저예요.</span>',), "Theme.kt:169–173"),
        ("알약 글", "명조 400 · 15sp", "12", ('<span style="font:400 12px var(--fsr)">만들기</span>',), "키트 v4-pill"),
        ("줄 글 · 보조", "고딕 500 / 400 · 15 / 12sp", "12 / 9.5", ('<span style="font-size:12px;font-weight:500">인물</span> <span style="font-size:9.5px;color:#b4b4b4">마거릿 인, 리안…</span>',), "Overview.kt:714–722"),
        ("가장 작은 글", "고딕 · 11.5sp(앱 11sp 이름표도 여기로 올림)", "9", ('<span style="font-size:9px;color:#b4b4b4">이 장의 화자 · 최근 쓴 순</span>',), "하한 보조 ≥ 9px"),
    ]
    out.append(_fig_tk("글꼴 — 명조(제목 · 이름 · 알약) · 고딕(읽는 글) · Silvernia(숫자 · 문서 제목)", _tk(["쓰임", "값", "300 틀 px", "견본(어둡게)", "앱"], T),
                       "실버니아 글꼴은 페이지가 이미 싣는 것을 쓴다(따로 복사하지 않음). 제목을 굵은 명조 → 가는 명조 400으로 바꾼 것이 E의 글꼴 차이 전부."))
    # 간격
    S = [(d, px(d), (f'<span class="ve-p-spx" style="width:{float(px(d)) * 2:.0f}px"></span>',), u) for d, u in
         ((2, "고름 고리 · 알약 테"), (4, "행 사이 · 알약 사이"), (8, "묶음 안"), (12, "행 안 좌우 · 그림 ↔ 글"), (16, "화면 좌우 여백 · 종이 안쪽"), (24, "묶음 사이"), (32, "빈 화면 좌우"))]
    out.append(_fig_tk("간격 — 앱 4dp 격자 그대로", _tk(["dp", "px", "견본(×2)", "쓰임"], S), "간격은 앱 값을 바꾸지 않는다."))
    # 모서리
    R = [
        ("0", ('<span class="ve-p-rd"></span>',), "행 · 종이 · 쪽지 · 정사각 단추 · 패널 · 입력칸 · 찾기 칸", "E 장면 문법 · 4판 키트 입력칸(게임 판은 각짐)"),
        ("4dp (3px)", ('<span class="ve-p-rd" style="border-radius:3px"></span>',), "메뉴 · 지침 · 장면 블록 · 고른 블록 · 정보 상자", "앱 extraSmall 4 · 블록 12–14 → 4"),
        ("12–16dp", ('<span class="ve-p-rd" style="border-radius:11px"></span>',), "설정 라디오 줄 · 카드", "앱 medium 16"),
        ("28dp", ('<span class="ve-p-rd" style="border-radius:22px 22px 0 0"></span>',), "시트 위 · 확인 창", "앱 extraLarge 28 그대로"),
        ("999dp", ('<span class="ve-p-rd" style="border-radius:999px"></span>',), "스위치 · 태그 · 원 단추", "앱 그대로(앱의 고르기 막대 · 칩 999dp · 8dp는 E에서 육각 알약)"),
        ("육각 알약", ('<span style="display:block;width:64px;height:28px;background:#8c8c8c;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)"></span>',), "단추 · 떠 있는 단추 · 대사 입력칸 · 고르기 막대 · 분류 칩", "공통 문법 2 — 양 끝 11px 깎음"),
    ]
    out.append(_fig_tk("모서리", _tk(["값", "견본", "쓰는 곳", "근거"], R), "둥근 모서리는 앱 부품에 남기고, 게임 판 문법을 입힌 것(행 · 종이 · 쪽지 · 패널)만 0."))
    # 선
    L = [
        ("머리카락 선", "1dp", "#ffffff 12% / #000000 12%", "행 테 · 구분선 · 판 테"),
        ("2단 테", "1dp", "#ffffff 26–28% / #000000 28%", "보조 알약 · 선택지 행 · 초상 테 · 자막 세로 선"),
        ("누르는 칸 테", "1dp", f"#8c8c8c on #111111 {cr('#8c8c8c', '#111111'):.2f}:1 / #7a7a7a on #F9F9F9 {cr('#7a7a7a', '#F9F9F9'):.2f}:1", "입력칸 · 정사각 단추 · 대사 입력칸(3:1 이상)"),
        ("고름", "1.5–2dp", "accent", "블록 · 노드 · 라디오 줄"),
        ("포커스", "2dp 바깥", "1단 글색 #eeeeee / #202020", "모든 누르는 것(표에 없어 정한 값)"),
        ("괘선 알림", "1dp × 2 + 마름모 6dp", "2단 테 · 양 끝 14%에서 옅어짐", "스낵바"),
        ("보드 선", "1.5 / 2.5dp · 점선 5/4", "subtle #BDB6CF / #6E6491", "관계 · 각주"),
    ]
    out.append(_fig_tk("선", _tk(["이름", "굵기", "색", "쓰는 곳"], L), ""))
    # 움직임
    M = [
        ("ve.sheet", "300 / 200", "강조 감속 / 강조 가속", "시트 오름 · 내림", "투명도 150"),
        ("ve.dialog", "250 / 150", "강조 감속 / 강조 가속", "확인 창(.96 → 1 + 투명도)", "투명도 150"),
        ("ve.menu", "150", "표준", "메뉴 펼침(.96 → 1, 오른쪽 위 기준)", "즉시"),
        ("ve.rule", "300", "표준", "괘선 알림: 괘선이 가운데서 양쪽으로 → 글 150", "투명도만"),
        ("ve.line", "200", "강조 감속", "보낸 블록 · 선택지 행: 아래 8dp → 0", "투명도 150"),
        ("ve.pin", "200", "강조 감속", "보드 노드 놓임: 위 6dp → 0, 40ms씩", "즉시"),
        ("ve.dash", "450", "표준", "보드 선 그어짐 · 이름 380ms 뒤", "즉시"),
        ("ve.unfold", "300 + 300(90 늦게)", "강조 감속", "위키 종이: 머리 띠 → 몸", "투명도 150"),
        ("덮개", "200 / 150", "표준", "검정 .32(앱은 뒤 흐림 16dp를 더함 · 흐림을 못 쓰는 기기만 .40, 모드 구분 없음) — 시안은 흐림 없이 .32", "그대로(투명도뿐)"),
        ("저장 순간 · 화자 퍼짐", "900", "표준 / 감속", "앱 CvMotion.Moment 그대로", "빛 = 900ms 뒤 꺼짐 · 퍼짐 없음"),
    ]
    rows = [(f"<code>{a}</code>", b, c, d, e, (f'<button class="ve-p-mvb" data-ve-mv="{b.split()[0]}" data-ve-ez="{c.split(" /")[0]}">돌려 보기</button><span class="ve-p-trk"><i></i></span>',)) for a, b, c, d, e in M]
    out.append(_fig_tk("움직임 — 브리프 3 E 값(ms)", _tk(["이름", "길이", "이징", "쓰임", "동작 줄이기", "견본"], rows),
                       f"이징: 강조 감속 {EASE_D} · 강조 가속 {EASE_A} · 표준 {EASE_S}(Components.kt CvMotion 79–88). 늘 도는 장식 움직임은 없다(진행 원은 불러오는 동안만). "
                       "덮개 값은 Backdrop.kt 59–87."))
    # 색 · 대비
    pairs = [
        ("1단 글", "#eeeeee", "#111111", "#202020", "#F9F9F9"),
        ("2단 글", "#b4b4b4", "#111111", "#646464", "#F9F9F9"),
        ("3단 글", "#8c8c8c", "#111111", "#6b6b6b", "#F9F9F9"),
        ("판 위 1단", "#eeeeee", "#1a1a1a", "#202020", "#FFFFFF"),
        ("보라(accent)", "#C4B8F4", "#111111", "#4B3AA6", "#F9F9F9"),
        ("링크", "#8FB2F2", "#111111", "#3A4A8C", "#F9F9F9"),
        ("금(mark)", "#C2AE98", "#111111", "#76685A", "#F9F9F9"),
        ("위험", "#F2B8B5", "#111111", "#B3261E", "#F9F9F9"),
        ("지금 항목 글(남청 면)", "#eeeeee", "#283152", "#202020", "#ECEEF7"),
        ("지금 ▶ · 고리", "#8FB2F2", "#1a1a1a", "#3A4A8C", "#FFFFFF"),
        ("주 알약 글", "#202020", "#F4F1EA", "#F4F1EA", "#202020"),
        ("보내기 그림", "#1E1A36", "#C4B8F4", "#fcfcfc", "#4B3AA6"),
        ("쪽지 글", "#202020", "#E9E6DF", "#202020", "#FCFCFC"),
        ("쪽지 보조", "#646464", "#E9E6DF", "#646464", "#FCFCFC"),
        ("보드 선", "#BDB6CF", "#1c1c1e", "#6E6491", "#DDDBD5"),
        ("관계 이름", "#8FB2F2", "#1c1c1e", "#3A4A8C", "#DDDBD5"),
        ("종이 머리 띠 글", "#EEEEEE", "#283152", "#EEEEEE", "#283152"),
        ("종이 링크", "#3A4A8C", "#FCFCFC", "#3A4A8C", "#FFFFFF"),
        ("종이 금 · 태그", "#76685A", "#FCFCFC", "#6E6491", "#FFFFFF"),
    ]

    def chip(fg, bg):
        r_ = cr(fg, bg)
        ok = "통과" if r_ >= 4.5 else ("큰 글 · 그림만" if r_ >= 3 else "미달")
        return (f'<span class="ve-p-sw2" style="background:{bg}"></span><span style="background:{bg};color:{fg};padding:2px 8px">가 Aa</span> '
                f'<code>{fg} on {bg}</code> <b>{r_:.2f}:1</b> {ok}')
    crow = [(n, chip(a, b), chip(c, d)) for n, a, b, c, d in pairs]
    out.append(_fig_tk("색과 대비 — 생성할 때 계산(WCAG 2.x)", _tk(["쓰임", "어둡게", "밝게"], crow),
                       "앱 상태 색은 그대로. 바꾼 것은 둘: 패널 지금 항목 보라 막대 → 남청(▶ · 띠 · 고리) · 패널 반대 색 띠 → E 판 면(앱 색 바꿈). "
                       "보드는 밝게에서 옅은 판 #DDDBD5(화면 모듈과 같게). 밝게 3단 #6b6b6b은 종이(#E9E6DF) 위에서 4.28:1이라 종이 위 보조 글은 #646464."))
    return out


def _fig_tk(title, table, cap):
    return (f'<figure class="ve-p-fig" style="width:1060px;max-width:100%"><figcaption class="ve-p-cap"><b>{title}</b>'
            f'{f"<span>{cap}</span>" if cap else ""}</figcaption>{table}</figure>')


# ═════════════════════════════ 조작 · JS ═════════════════════════════
CTL = ('<div class="ve-p-ctlbar"><button type="button" id="ve-p-replay">다시 보기(움직임 전부)</button>'
       '<label><input type="checkbox" id="ve-p-rmtg"> 동작 줄이기 — 즉시 또는 투명도만</label>'
       '<span style="color:var(--ink2)">판 안의 블록 · 화자 행 · 노드 · 패널 항목 · 스위치 · 칩 · 알림 「되돌리기」 · 시트 · 창 단추를 눌러 볼 수 있다.</span></div>')

JS = r"""
const R=document.getElementById('ve-components');
if(R){
const T=document.getElementById('ve-tokens');
const rm=()=>R.classList.contains('ve-p-rm')||document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
const go=el=>{el.classList.remove('ve-p-go');void el.offsetWidth;el.classList.add('ve-p-go');
  el.querySelectorAll('[data-ve-new]').forEach(b=>{b.classList.remove('mom');setTimeout(()=>{void b.offsetWidth;b.classList.add('mom')},rm()?0:200)})};
const swap=(el,a,b)=>{el.classList.remove(a,b);void el.offsetWidth;el.classList.add(a)};
const plays=()=>R.querySelectorAll('.ve-p-play');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){go(e.target);io.unobserve(e.target)}}),{threshold:.35});
plays().forEach(p=>io.observe(p));
const replay=()=>{plays().forEach(go);
  R.querySelectorAll('.ve-p-shph').forEach(x=>swap(x,'ve-p-shgo','ve-p-shout'));
  R.querySelectorAll('.ve-p-dph').forEach(x=>swap(x,'ve-p-dgo','ve-p-dout'));
  R.querySelectorAll('.ve-p-mgo').forEach(x=>{x.classList.remove('ve-p-mgo');void x.offsetWidth;x.classList.add('ve-p-mgo')});};
const rb=document.getElementById('ve-p-replay');if(rb)rb.addEventListener('click',replay);
const tg=document.getElementById('ve-p-rmtg');if(tg)tg.addEventListener('change',()=>{R.classList.toggle('ve-p-rm',tg.checked);if(T)T.classList.toggle('ve-p-rm',tg.checked);replay()});
const one=(scope,sel,cls,el)=>{scope.querySelectorAll(sel).forEach(x=>x.classList.toggle(cls,x===el))};
R.addEventListener('click',ev=>{const t=ev.target;
  let el;
  if((el=t.closest('[data-ve-blocks] .ve-p-blk'))){one(el.closest('[data-ve-blocks]'),'.ve-p-blk','sel',el);return}
  if((el=t.closest('[data-ve-spk] .ve-p-ch[data-ve-n]'))){const box=el.closest('[data-ve-spk]');
    box.querySelectorAll('.ve-p-ch').forEach(x=>{const on=x===el;x.classList.toggle('on',on);const a=x.querySelector('.ve-p-av');if(a)a.classList.toggle('sel',on)});
    const host=box.parentElement;const spk=host.querySelector('[data-ve-ring]');const n=el.dataset.veN;
    if(spk){const a=el.querySelector('.ve-p-av');const old=spk.querySelector('.ve-p-av');
      if(old){if(a){const c=a.cloneNode(true);c.classList.remove('sel');old.replaceWith(c)}else{old.className='ve-p-av nn';old.textContent='?'}}
      const f=host.querySelector('.ve-p-hexf>span');if(f)f.textContent=n?n+'의 대사':'대사';
      if(!rm()){spk.classList.remove('ring');void spk.offsetWidth;spk.classList.add('ring')}}
    return}
  if((el=t.closest('[data-ve-node]'))){const bd=el.closest('.ve-p-board');one(bd,'[data-ve-node]','on',el);
    const id=el.dataset.veNode;bd.querySelectorAll('svg.ln g[data-e]').forEach(g=>g.classList.toggle('st',g.dataset.e.split(' ').includes(id)));return}
  if((el=t.closest('[data-ve-pi]'))){one(el.closest('.ve-p-panel'),'[data-ve-pi]','cur',el);return}
  if((el=t.closest('[data-ve-ri]'))){one(el.closest('.ve-p-panel'),'[data-ve-ri]','cur',el);return}
  if((el=t.closest('[data-ve-undo]'))){const ts=el.closest('[data-ve-toast]');ts.classList.add('off');
    setTimeout(()=>{ts.classList.remove('off');const p=ts.closest('.ve-p-play');if(p)go(p)},rm()?150:500);return}
  if((el=t.closest('[data-ve-tg]'))){const c=el.querySelector('.ve-p-swc,.ve-p-chk');if(c)c.classList.toggle('on');return}
  if((el=t.closest('[data-ve-rg] [data-ve-r]'))){const g=el.closest('[data-ve-rg]');g.querySelectorAll('[data-ve-r]').forEach(x=>{const on=x===el;x.classList.toggle('on',on);x.querySelector('.ve-p-rad').classList.toggle('on',on)});return}
  if((el=t.closest('[data-ve-seg] .v4-pill'))){one(el.parentElement,'.v4-pill','on',el);return}
  if((el=t.closest('[data-ve-chips] .v4-pill'))){one(el.parentElement,'.v4-pill','sub',el);return}
  if((el=t.closest('[data-ve-shx]'))){const ph=el.closest('.ve-p-shph');swap(ph,'ve-p-shout','ve-p-shgo');setTimeout(()=>swap(ph,'ve-p-shgo','ve-p-shout'),900);return}
  if((el=t.closest('[data-ve-dx]'))){const ph=el.closest('.ve-p-dph');swap(ph,'ve-p-dout','ve-p-dgo');setTimeout(()=>swap(ph,'ve-p-dgo','ve-p-dout'),900);return}
  if((el=t.closest('[data-ve-mo]'))){const ph=el.closest('.ve-p-mgo,.ve-p-mwrap');if(ph){ph.classList.remove('ve-p-mgo');void ph.offsetWidth;ph.classList.add('ve-p-mgo')}return}
});
if(T){const EZ={'강조 감속':'%EASE_D%','강조 가속':'%EASE_A%','표준':'%EASE_S%'};
  T.addEventListener('click',ev=>{const b=ev.target.closest('.ve-p-mvb');if(!b)return;const i=b.parentElement.querySelector('.ve-p-trk i');
    const d=parseInt(b.dataset.veMv,10)||300;
    if(rm()){i.animate([{opacity:0},{opacity:1}],{duration:150,easing:'linear'});return}
    i.animate([{transform:'translateX(0) rotate(45deg)'},{transform:'translateX(112px) rotate(45deg)'}],{duration:d,easing:EZ[b.dataset.veEz]||'%EASE_S%',fill:'forwards'})});}
}
""".replace("%EASE_D%", EASE_D).replace("%EASE_A%", EASE_A).replace("%EASE_S%", EASE_S)


SCENE_MAP = ('<table class="ve-p-spec" style="max-width:1060px"><tr><th>장면 부품</th><th>쓰는 화면(여기에만)</th><th>게임 화면</th><th>앱 부품</th></tr>'
             '<tr><td>(가) 대화 자막</td><td>원고 장 편집기 — 대사 블록</td><td>대화 자막(초상 · 이름 · 세로 선)</td><td>Blocks.kt BlockBody</td></tr>'
             '<tr><td>(나) 세로 선택지 행</td><td>원고 장 편집기 — 화자 메뉴</td><td>대화 선택지</td><td>Pickers.kt SpeakerMenu</td></tr>'
             '<tr><td>(다) 단서판(쪽지 · 흰 테 사진 · 끝 원 선)</td><td>추리 보드 캔버스</td><td>추리 보드</td><td>MapCanvas.kt NodeView · 선</td></tr>'
             '<tr><td>(라) 기록 종이 + 머리 띠</td><td>위키 문서 본문(목록은 아님)</td><td>기록 · 신문</td><td>PageParts.kt</td></tr>'
             '<tr><td>(마) 의뢰 목록 행 + 큰 가는 숫자</td><td>서재 · 개요</td><td>의뢰 목록</td><td>Overview.kt CatRow · LibraryLists.kt</td></tr>'
             '<tr><td>(마-2) ▶ + 남청 띠</td><td>휴대폰 사이드 패널(≡ 덮개)</td><td>의뢰 목록 지금 항목</td><td>ProjectPanel.kt PanelItem</td></tr>'
             '<tr><td>(바) 캐릭터 레일</td><td>펼친 화면에서 늘 보이는 패널</td><td>캐릭터 화면 레일</td><td>ProjectPanel.kt PanelItem</td></tr>'
             '<tr><td colspan="4" style="color:var(--ink2)">사무소 · 설정 · 조사 수첩 · 기밀 서고 · 시트 · 창은 장면 부품 없이 공통 넷 + 앱 부품만.</td></tr></table>')


def components_items():
    h = lambda t, p="": f'<h3 class="ve-p-h3">{t}</h3>' + (f'<p class="ve-p-h3p">{p}</p>' if p else "")  # noqa: E731
    return ([h("공통 문법 넷 — 모든 화면", "2단 머리 · 육각 알약 · 괘선 알림 · 바늘 ✕. 이 넷만 화면을 가리지 않고 쓴다.")]
            + [p_topbar(), p_pills(), p_iconbtn(), p_toasts()]
            + [h("앱 부품 — 앱 모양 · 앱 색 그대로", "입력 · 찾기 · 스위치 · 체크 · 라디오 · 고르기 막대 · 칩 · 목록 줄 · 메뉴 · 시트 · 확인 창. E 바탕 위에서 상태 · 대비만 확인한다.")]
            + [p_fields(), p_controls(), p_misc()] + overlays_items()
            + [h("화면별 장면 부품 — 화면 하나에만", "게임의 「한 화면 부품」을 그 화면에만 깊게 쓴다. 값은 화면 모듈(ve_s1 · ve_s2)과 같다."),
               f'<div style="flex-basis:100%">{SCENE_MAP}</div>']
            + [p_dialogue(), p_choices(), p_board(), p_board_states(), p_record(), p_rows(), p_drawer(), p_rail()])


SECTIONS = [
    {"id": "ve-components", "nav": "부품", "title": "부품 — 공통 넷 · 앱 부품 · 화면별 장면 부품",
     "lede": "앱이 쓰는 부품 전부를 상태(기본 · 눌림 · 고름 · 켬 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중)별로 어둡게(먹 #111111) · 밝게(#F9F9F9) 나란히. "
             "판마다 「쓰는 화면」 꼬리표와 사양표(dp · sp · 300 틀 px · 색 · 앱 파일:줄). 앱에 없는 상태는 점선 꼬리표 「앱에 없음」.",
     "pre": CTL, "items": components_items(), "notes": ""},
    {"id": "ve-icons", "nav": "아이콘", "title": f"아이콘 — 앱 아이콘 {len(ICONS)}개를 「가는 자막 펜」으로",
     "lede": "앱 코드의 Icons.* 전부(디버그 폴더 제외 — 생성할 때 앱 목록과 개수를 맞춰 봄). 칸마다 왼쪽 어둡게 · 오른쪽 밝게, 쓰는 곳 · 앱 이름(Icons.…). 금 = 앱 금, 보라 = 앱 보라.",
     "items": icon_rules() + icons_items(), "notes": ""},
    {"id": "ve-tokens", "nav": "토큰", "title": "토큰 — 글꼴 · 간격 · 모서리 · 선 · 움직임 · 색",
     "lede": "E의 값. 대비는 이 페이지를 만들 때 계산한다. 움직임은 「돌려 보기」로 길이 · 이징을 본다(동작 줄이기를 켜면 투명도만).",
     "items": tokens_items(), "notes": "<script>(()=>{" + JS + "})();</script>"},
]
