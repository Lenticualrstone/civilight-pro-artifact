"""4판 변형 I 「활자와 괘선」 — 부품 · 아이콘 · 토큰 (gen/variant.py i --only vi_parts).

세 구역
1. vi-components — 앱이 쓰는 부품 전부를 I 겉으로. 상태(기본 · 눌림 · 고름 · 끔 · 포커스 · 오류 · 비어 있음 · 불러오는 중)를
   어둡게(#111111) · 밝게(#f9f9f9) 나란히. 바뀐 부품은 「앱 → I」 전후 비교, 면을 걷은 판마다 「누를 수 있음」 한 줄(잰 대비 값).
2. vi-icons      — 앱 아이콘 전부를 앱 그대로(Material 107 + 알림 막대 1 + 런처 8, 칸마다 앱 이름) + I의 활자 표식 판
   (괘선 · 묶음 머리 ◆ · 큰 가는 숫자 · 바늘 ✕ · 테만 있는 육각 알약).
3. vi-tokens     — 글꼴 단계표(크기 · 굵기 · 자간 — 이 변형의 핵심) · 간격 · 괘선 · 모서리 · 움직임 · 색(대비는 생성할 때 계산).
   칸마다 「앱 값」과 「I 값」을 나누고 I가 바꾼 줄만 표시.

I의 값(variant-brief-5 「앱 값」 + 「I」 절 그대로)
- 색 = 앱 lilac-raven 테마 파일 값(아래 DARK · LIGHT, 판 #191919 / #fcfcfc · 3단 글 meta #ADB0B7 / #6F727A · 테 outline #606060 / #bbbbbb).
- 쓰는 것: 2단 머리 · 괘선(1dp hairline) · 큰 가는 세리프 숫자(1단 글색) · ◆(묶음 머리 앞, 3단 글색) · 테만 있는 육각 알약(주 = 글 700) · 바늘 ✕.
- 쓰지 않는 것: 붓질 띠 · 금 테 · 남청 · 짙은 반투명 행 · 그림자 · 큰 효과 셰이더(이 모듈은 USES_DM = False).
- 고름 색은 앱 그대로: 체크 · 분류 라디오 · 입력 포커스(accentTextFieldColors) · 보내기 · 지금 화자 = 보라, 분류 칩 = 라일락 subtle,
  설정 라디오 · 스위치 = 먹(M3 기본), 즐겨찾기 별 · 쓰는 중 점 · 인포박스 금 선 = 금, 패널 = 반대 색 띠 + bandSelection + accentOnBand 막대.
- 글꼴: 머리 · 숫자 = 세리프 Noto Serif KR(앱 heading 글꼴, 키트 --fsr). 키트 --fd는 실버니아가 첫 글꼴이고 실버니아 파일이
  한글 · 숫자까지 갖고 있어(글리프 11,333개) 「실버니아는 라틴 표지에만」과 부딪히므로 머리 · 숫자에 쓰지 않았다. 실버니아는 「CIVILIGHT」 글자표에만.

앱 코드에서 확인한 것(앱 저장소 · 읽기만, 이 시안을 만든 날 직접 연 줄)
- core/data assets/themes/lilac-raven.theme.json — schemes.dark / light 전부(색 표의 원본) · shape 8 / 16 / 24 / 999
- core/designsystem Components.kt — CvMotion 79–88 · CvIcons 91–113 · CvTopBar 121–145(64dp 133 · 좌우 4dp 134 · 제목 titleLarge 139 · 부제 bodySmall 140)
  · Back / MenuButton 148–155 · CvFab 160–176(surface · 16dp · 그림자 2/2/3/3 · 머리카락 테 168) · Avatar 181–198(고름 primary 2dp 183)
  · ListRow 203–234(56dp 216 · 16/10dp 217 · 사이 14 219) · SectionLabel 238–243(labelLarge · 20/6dp) · Hairline 246 · CvCard 250–265(medium · 테 · 그림자 1dp)
  · SearchField 269–293(999dp · surfaceContainer · 밑줄 없음) · EmptyState 297–307 · SaveStatus 312–323(16dp + labelSmall Medium)
- core/designsystem Theme.kt 121–145(대화 상자 · 메뉴 = surfaceContainerHigh = surfaceContainer, 시트 = surfaceContainerLow = surface)
  · 148–166 CvTypography · 168–173 ScriptText · 210–219 모양(extraSmall 4 · small 8 · medium 16 · large 24 · extraLarge 28)
- core/designsystem Segmented.kt 39–85(홈 surfaceContainer · 3dp · 칸 42dp · 고른 칸 surface + hairline + 그림자 1dp · 고름 SemiBold / 안 고름 Medium · 끔 .38)
- core/ui Overlays.kt 136–170 CvAlertDialog · 175–199 CvModalBottomSheet · 203–229 CvDropdownMenu(MenuDefaults.ShadowElevation)
- core/ui NewDocSheet.kt 110–120 accentTextFieldColors · 248–329(시트: 제목 titleLarge 265 · 칸 사이 16dp 263 · 취소 | 만들기 48dp 324–327 · canCreate 234)
  · 346–389 KindCapsule(홈 999dp 366 · 칸 40dp 374 · 고른 칸 surface + outline 1dp 376–378 · 13sp SemiBold 385)
- core/effects Backdrop.kt 58–65(열기 200 · 닫기 150 · 흐림 16dp · 덮개 .32 / .40) · Moments.kt 54–64(스플래시 1600 + 350 · 저장 · 해결 · 연결 900 · 단서 700 · 줄이기 150)
- feature/home Common.kt 56–68 CvSnackbarHost(surfaceContainer · 14dp · 동작 글 accent) · 72–99 ConfirmDialog(destructive = error 글 TextButton · inkButton = Button)
  · 106–128 Monogram(surfaceContainer + hairline · 명조 첫 글자)
  · LibraryShelf.kt 84–94 Wordmark(「CIVILIGHT」 명조 SemiBold 11sp · 자간 3sp · mark) · 98–100 파일 열기 · 103–114 「서재」 30/36 + 「진행 중 N · 보관 M」
  · 117–119 MetaText(12sp meta) · 122–142 ShelfSectionHead(15sp Bold · 48dp · 13sp + › 16dp) · 146–157 WritingOrb · 164–186 FramedCover(markLine 1dp · 그림자 1dp · 6dp)
  · 193–249 ShelfItem(⋮ 28dp 238 · 제목 13/18 Bold 230) · 400–411 EmptyHero(hairline · 18dp) · 415–427 InkFab(primary · 18dp)
  · LibraryLists.kt 103–129 ProjectRow(표지 48×64 · 명조 Bold 16 · 아래 hairline 128) · 145–158 즐겨찾기(부제 · 빈 화면)
  · Library.kt 189–195 보관 알림(되돌리기 · Long) · 395–402 삭제 확인 · 443–480 ProjectMenu · 482–530 NewProjectSheet(M3 기본 포커스)
  · HomeArrange.kt 154–158(「사무소 정리」 · 부제 「즐겨찾기 N개」 · ✕ 닫기) · 306–350 정리 줄(들림 = 그림자 6dp + 1.5dp onSurface · 손잡이 44dp · 메뉴 앞으로 옮기기 끔)
  · ProjectSettings.kt 220–289 SettingRow · SwitchRow(56dp · 36dp 칸 surfaceContainerHigh 10dp · 15sp SemiBold · 아래 hairline) · CoverSettings.kt 75(부제 「프로젝트 설정」)
  · HourglassColors.kt 127(부제 = 프로젝트 이름)
- feature/settings EffectsContent.kt 103(「화면 효과」 부제 없음) · 226–247 RadioRow(14dp · 고름 accentContainer + accent 2dp) · 250–277 SegRow · 280–297 SwitchRow
- feature/wiki WikiListScreen.kt 120–165(찾기 「이름 · 본문 검색」 · 분류 칩 6dp 사이 · 빈 화면 글) · AccentColors.kt 41–61(칩 고름 = subtle 면 + 글 + 1dp 테)
  · PageDetailScreen.kt 374–376(부제 「위키 · 분류」) · Blocks.kt 121–127(주의 · 미확인 · 비망록 칸)
- feature/scenario Composer.kt 81–82(칸 48dp · 사이 8dp) · 215–224 보내기(accent 원 · 끔 surfaceContainer) · Portraits.kt 36–55(지금 화자 = 보라 2dp 고리, 3dp 밖)
  · Events.kt 132–145 「~경」 체크(accent · 48dp 줄) · ColorPicker.kt 495–525 헥스 칸(isError · 12dp · 안내 polite) · Util.kt 40–52 EditorMotion
- app ProjectPanel.kt 123–200(프로젝트 패널 · 금 선 131 · 네모 단추 135–145 · 찾기 막대 52dp 147–161) · 210–250 LibraryPanel · 254–278 PanelSquare(40dp · 12dp)
  · 280–332 PanelItem(지금 = bandSelection + accentOnBand 3dp · 48dp · titleMedium Bold/SemiBold) · 334–337 PanelLabel(labelMedium subtleOnBand)
  · 343–388 PanelDoc(장 번호 명조 SemiBold labelMedium markOnBand · 26dp 칸 · 쓰는 중 12dp)
  · Root.kt 371–372(패널 300 강조 감속 / 200 강조 가속) · 406–417(화면 들어옴 300 + 투명도 · 나감 150 / 뒤로 200) · 461(스플래시 교차 페이드)
- Material 3 글꼴 기본값(androidx.compose.material3 1.5.0 TypeScaleTokens — Gradle 캐시의 클래스에서 읽음): 크기 · 줄 높이 · 자간.
  CvTypography의 copy()는 자간 · 줄 높이를 건드리지 않으므로 앱 자간 = M3 기본값.

아이콘 그림 자료: 변형 G 모듈(vg_parts.py)의 _MI · _BRAND · _STAT · LABELS를 그대로 가져다 쓴다(앱 material-icons 1.7.8 ImageVector 경로, Apache-2.0).
앱 코드의 Icons.* 107가지와 하나도 어긋나지 않음(이 시안을 만든 날 대조), LABELS의 파일:줄도 앱 줄과 대조함.

게임 근거: research/sp-v4-whole-ui-grammar.md 2절 — 2단 머리(설정 · 단서판 · 일정 · 캐릭터 · 의뢰 5곳) · 괘선 사이 알림(토스트 · 「Connecting」 ·
근접 안내 · 조사 프롬프트 4곳) · 큰 가는 세리프 숫자(7곳) · ◆ 글머리(조사 목록 · 일정 · 확률 창 · 의뢰 4곳) · 양 끝 뾰족한 육각 알약(5곳) · 바늘 ✕(3곳 이상).
I는 이 가운데 글자와 선만 쓴다(알약은 테만). 게임 캡처는 넣지 않는다(© Elementa Games).
"""
import html as _h

from base import phone
from vg_parts import _MI, _BRAND, _STAT, LABELS   # 앱 아이콘 그림 자료(앱 그대로) — 아래 docstring 참고

USES_DM = False
K = 0.79   # 380dp → 300px


def px(dp):
    v = dp * K
    return f"{v:.0f}" if abs(v - round(v)) < .05 else f"{v:.1f}"


# ═════════════════════════════ 색 — 앱 테마 파일 값 ═════════════════════════════
DARK = {"bg": "#111111", "sf": "#191919", "sfc": "#222222", "t1": "#eeeeee", "t2": "#b4b4b4", "t3": "#ADB0B7", "ol": "#606060", "hl": "#3a3a3a",
        "pr": "#eeeeee", "onpr": "#111111", "acc": "#C4B8F4", "onacc": "#1E1A36", "accc": "#251F3D", "link": "#8FB2F2", "linkc": "#283152",
        "sub": "#BDB6CF", "subc": "#24212E", "mark": "#C2AE98", "markl": "#A08F7C", "glow": "#8F72E6", "err": "#F2B8B5",
        "band": "#eeeeee", "onband": "#111111", "bsel": "#D7D5E4", "accb": "#4B3AA6", "subb": "#6E6491", "markb": "#76685A"}
LIGHT = {"bg": "#f9f9f9", "sf": "#fcfcfc", "sfc": "#f0f0f0", "t1": "#202020", "t2": "#646464", "t3": "#6F727A", "ol": "#bbbbbb", "hl": "#d9d9d9",
         "pr": "#202020", "onpr": "#fcfcfc", "acc": "#4B3AA6", "onacc": "#fcfcfc", "accc": "#F1EEFB", "link": "#3A4A8C", "linkc": "#ECEEF7",
         "sub": "#6E6491", "subc": "#EFECF6", "mark": "#76685A", "markl": "#A08F7C", "glow": "#6C46C4", "err": "#B3261E",
         "band": "#202020", "onband": "#fcfcfc", "bsel": "#3A3842", "accb": "#C4B8F4", "subb": "#BDB6CF", "markb": "#C2AE98"}


def _lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


def cr(a, b):
    la, lb = _lum(a), _lum(b)
    return (max(la, lb) + .05) / (min(la, lb) + .05)


def crs(k, on="bg"):
    """「어둡게 a:1 / 밝게 b:1」."""
    return f"{cr(DARK[k], DARK[on]):.1f} / {cr(LIGHT[k], LIGHT[on]):.1f}"


def code2(k):
    return f"<code>{DARK[k]}</code> / <code>{LIGHT[k]}</code>"


# ═════════════════════════════ 아이콘 — 앱 그대로(Material 채움) ═════════════════════════════
_EO = ' fill-rule="evenodd"'


def mi(name, size=19, cls="", style=""):
    ps = "".join(f'<path d="{d}"{_EO if eo else ""}/>' for d, eo in _MI[name])
    st = f' style="{style}"' if style else ""
    return (f'<svg class="vi-p-i{" " + cls if cls else ""}"{st} aria-hidden="true" width="{size}" height="{size}" '
            f'viewBox="0 0 24 24" fill="currentColor">{ps}</svg>')


S = {"menu": "Outlined.Menu", "back": "AutoMirrored.Outlined.ArrowBack", "add": "Outlined.Add", "close": "Outlined.Close",
     "search": "Outlined.Search", "more": "Outlined.MoreVert", "check": "Outlined.Check", "chev": "Outlined.ChevronRight",
     "chevr": "AutoMirrored.Outlined.KeyboardArrowRight", "star_o": "Outlined.StarOutline", "star_f": "Filled.Star",
     "cloud": "Outlined.CloudDone", "sync": "Outlined.Sync", "error": "Outlined.ErrorOutline", "send_f": "AutoMirrored.Filled.Send",
     "library": "Outlined.AutoStories", "gear": "Outlined.Settings", "hour": "Outlined.HourglassEmpty", "dash": "Outlined.Dashboard",
     "manus": "Outlined.EditNote", "board": "Outlined.AccountTree", "wiki": "Outlined.Article", "notes": "AutoMirrored.Outlined.LibraryBooks",
     "lock": "Outlined.Lock", "tune": "Outlined.Tune", "person": "Outlined.Person", "flag": "Outlined.Flag", "shield": "Outlined.Shield",
     "place": "Outlined.Place", "edit": "Outlined.Edit", "share": "Outlined.IosShare", "archive": "Outlined.Archive",
     "unarchive": "Outlined.Unarchive", "delete_f": "Outlined.DeleteForever", "drag": "Outlined.DragIndicator", "up": "Outlined.ArrowUpward",
     "down": "Outlined.ArrowDownward", "fileopen": "Outlined.FileOpen", "category": "Outlined.Category", "eye": "Outlined.Visibility",
     "image": "Outlined.Image", "copy": "Outlined.ContentCopy", "book": "Outlined.AutoStories", "palette": "Outlined.Palette"}


def si(short, size=19, cls="", style=""):
    return mi(S.get(short, short), size, cls, style)


# 바늘 ✕ — I가 앱 Close(✕) 자리에 쓰는 유일한 새 그림(게임 「모든 창의 닫기」). 아이콘 구역에서는 앱 Close와 나란히만 보인다.
NEEDLE = ('<path d="M4 4L12.9 11.1 20 20 11.1 12.9z"/><path d="M20 4L12.9 12.9 4 20 11.1 11.1z"/>'
          '<path d="M12 8.3l.8 2.9 2.9.8-2.9.8-.8 2.9-.8-2.9-2.9-.8 2.9-.8z"/>')


def needle(size=19):
    return (f'<svg class="vi-p-i" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" '
            f'fill="currentColor">{NEEDLE}</svg>')


# ═════════════════════════════ CSS ═════════════════════════════
EASE_D = "cubic-bezier(.05,.7,.1,1)"    # CvMotion.EmphasizedDecelerate
EASE_A = "cubic-bezier(.3,0,.8,.15)"    # CvMotion.EmphasizedAccelerate
EASE_S = "cubic-bezier(.2,0,0,1)"       # CvMotion.Standard


def _vars(d):
    return ";".join(f"--{k}:{v}" for k, v in d.items())


CSS = r"""
/* ═════ 변형 I · 부품(vi-p-) ═════ 앱 lilac-raven 값 그대로. 키트(v4-*) 겉모양은 쓰지 않는다 */
.vi-p-v{%DARK%;--u:var(--bg);--sr:'Noto Serif KR','Gowun Batang',serif;--sv:'Silvernia Display','Noto Serif KR',serif;
  font-family:var(--fs);color:var(--t1);font-size:11px;line-height:1.45;-webkit-user-select:none;user-select:none;font-synthesis:none}
.vi-p-v.lt,.ph.lt .vi-p-v{%LIGHT%}
:where(.vi-p-v) button{font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;cursor:pointer;outline:none;-webkit-tap-highlight-color:transparent}
.vi-p-v .vi-p-i{display:block;flex:none}
/* 상태 덮개(M3 state layer): 눌림 · 포커스 = 글자색 10%. 앱처럼 포커스 고리는 없다 */
.vi-p-sl{position:absolute;inset:0;background:currentColor;opacity:0;pointer-events:none;transition:opacity .15s cubic-bezier(.2,0,0,1)}
.vi-p-v .is-pr>.vi-p-sl,.vi-p-v .is-fo>.vi-p-sl,.vi-p-v .is-pr>.f>.vi-p-sl,.vi-p-v .is-fo>.f>.vi-p-sl{opacity:.10}
.vi-p-v .is-off{opacity:.38;pointer-events:none}

/* ── 판(휴대폰 밖 견본) ── */
.vi-p-fig{margin:0;display:flex;flex-direction:column;gap:10px}
.vi-p-pl{display:flex;border-radius:6px;overflow:hidden;box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent)}
.vi-p-hf{flex:1 1 0;min-width:0;position:relative;padding:28px 16px 18px;box-sizing:border-box;background:var(--bg)}
.vi-p-md{position:absolute;left:12px;top:8px;font:500 10px/1 var(--fs);letter-spacing:.08em;color:var(--t3)}
.vi-p-cap{font-size:12.5px;line-height:1.55;max-width:100%}
.vi-p-cap>b{display:flex;align-items:center;gap:8px;font-size:13.5px;margin-bottom:2px}
.vi-p-cap>span{display:block;color:var(--ink2)}
.vi-p-tag{font:500 10.5px/1 var(--fs);padding:3px 6px;border:1px solid var(--ln);border-radius:3px;color:var(--ink2)}
.vi-p-tag.i{border-color:var(--ink);color:var(--ink)}
.vi-p-press{margin:6px 0 0;padding:6px 10px;border-left:2px solid var(--ink);font-size:12.5px;line-height:1.55;color:var(--ink)}
.vi-p-press b{margin-right:6px}
table.vi-p-spec{border-collapse:collapse;width:100%;font-size:12px;margin-top:8px}
table.vi-p-spec td,table.vi-p-spec th{border-top:1px solid var(--ln);padding:4px 6px;text-align:left;vertical-align:top}
table.vi-p-spec th{font-weight:600;color:var(--ink2);font-size:11px}
table.vi-p-spec td.i{font-weight:600}
table.vi-p-spec td.i::before{content:"I ";color:var(--ink2);font-weight:500}
table.vi-p-spec code,table.vi-p-tk code{font-size:11px}
.vi-p-stack{display:flex;flex-direction:column;gap:10px;max-width:300px}
.vi-p-cmp>div{max-width:300px;min-width:0}
.vi-p-rowx{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.vi-p-case{font:600 10px/1.3 var(--fs);letter-spacing:.04em;color:var(--t2);margin:12px 0 4px}
.vi-p-case:first-child{margin-top:0}
.vi-p-case em{font-style:normal;font-weight:400;color:var(--t3);margin-left:6px}
.vi-p-cmp{display:grid;grid-template-columns:18px 1fr;gap:6px 6px;align-items:center}
.vi-p-cmp>.k{font:600 9.5px/1 var(--fs);color:var(--t3);letter-spacing:.06em}
.vi-p-cmp>.k.i{color:var(--t1)}
.vi-p-grid{display:grid;grid-template-columns:54px repeat(var(--c),minmax(0,1fr));gap:10px 8px;align-items:center}
.vi-p-ch{font:600 9.5px/1.25 var(--fs);color:var(--t2)}
.vi-p-rh{font:500 9.5px/1.2 var(--fs);color:var(--t3)}
.vi-p-na{font-size:9.5px;color:var(--t3)}
.vi-p-sw{display:flex;flex-direction:column;align-items:flex-start;gap:4px}
.vi-p-sw>i{font:400 9.5px/1 var(--fs);font-style:normal;color:var(--t3)}
.vi-p-replay{font:500 10.5px/1 var(--fs);border:1px solid var(--ln);background:var(--sf2);color:var(--ink);padding:5px 9px;border-radius:3px;cursor:pointer}

/* ── 괘선(1dp hairline) — I의 선. 그어짐 = 가운데에서 양쪽으로 300ms 표준(새 움직임) ── */
.vi-p-rule{display:block;height:1px;background:var(--hl);transform-origin:50% 50%}
.vi-p-draw .vi-p-rule,.vi-p-draw.vi-p-rule{animation:vi-p-rule .3s cubic-bezier(.2,0,0,1) both}
@keyframes vi-p-rule{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.vi-p-draw .vi-p-fade{animation:vi-p-fade .15s linear .15s both}
@keyframes vi-p-fade{from{opacity:0}to{opacity:1}}
body.rm .vi-p-draw .vi-p-rule,body.rm .vi-p-draw.vi-p-rule,body.rm .vi-p-draw .vi-p-fade{animation:none}
body.rm .vi-p-v *,body.rm .vi-p-v *::before,body.rm .vi-p-v *::after,body.rm .ph .vi-p-scr *::before,body.rm .ph .vi-p-scr *::after{transition-duration:1ms!important}
body.rm .vi-p-spin svg{animation:none}
@media (prefers-reduced-motion:reduce){.vi-p-draw .vi-p-rule,.vi-p-draw.vi-p-rule,.vi-p-draw .vi-p-fade{animation:none}}

/* ── 위 막대 ── 앱: 면 surface · 제목 titleLarge · 아래 부제 / I: 면 = 바탕(걷음) · 2단 머리 · 스크롤되면 아래 괘선 */
.vi-p-top{position:relative;display:flex;align-items:center;min-height:51px;padding:0 3px;gap:0;background:var(--u)}
.vi-p-top.app{background:var(--sf)}
.vi-p-top .ld{position:relative;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;overflow:hidden;flex:none;color:var(--t1)}
.vi-p-top .sp{width:9.5px;flex:none}
.vi-p-top .tt{flex:1;min-width:0;padding:0 3px;display:flex;flex-direction:column}
.vi-p-top .tt b{font:700 15.8px/1.4 var(--sr);color:var(--t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-p-top .tt i{font:400 9.5px/1.3 var(--fs);font-style:normal;letter-spacing:.033em;color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-p-top .tt small{font:500 9.5px/1.3 var(--sr);letter-spacing:.08em;color:var(--t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:1px}
.vi-p-top .rt{display:flex;align-items:center;flex:none}
.vi-p-top.sc::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--hl)}
.vi-p-save{display:inline-flex;align-items:center;gap:3px;padding:0 6.3px;font:500 8.7px/1 var(--fs);letter-spacing:.04em;color:var(--t2)}
.vi-p-save.err{color:var(--err)}

/* ── 아이콘 단추(48dp 원 · 그림 24dp) ── */
.vi-p-ib{position:relative;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;overflow:hidden;color:var(--t1);flex:none}
.vi-p-ib.t2{color:var(--t2)}.vi-p-ib.gd{color:var(--mark)}
.vi-p-send{position:relative;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;overflow:hidden;background:var(--acc);color:var(--onacc)}
.vi-p-send.off{background:var(--sfc);color:var(--t2)}

/* ── 앱 단추(비교용 — M3 Button · OutlinedButton · TextButton) ── */
.vi-p-ab{position:relative;display:inline-flex;align-items:center;justify-content:center;gap:6px;height:38px;padding:0 19px;border-radius:999px;overflow:hidden;
  font:600 11px/1 var(--fs);letter-spacing:.007em;box-sizing:border-box;white-space:nowrap}
.vi-p-ab.fill{background:var(--pr);color:var(--onpr)}
.vi-p-ab.line{border:1px solid var(--ol);color:var(--t1)}
.vi-p-ab.text{height:31.6px;padding:0 9.5px;color:var(--pr)}
.vi-p-ab.text.dg{color:var(--err)}.vi-p-ab.text.acc{color:var(--acc)}
.vi-p-ab.wd{flex:1}
.vi-p-afab{position:relative;display:inline-flex;align-items:center;gap:6.3px;height:44px;padding:0 12.6px;border-radius:14.2px;overflow:hidden;font:600 11px/1 var(--fs)}
.vi-p-afab.ink{background:var(--pr);color:var(--onpr);box-shadow:0 2px 5px rgba(0,0,0,.3)}
.vi-p-afab.cv{width:44px;padding:0;justify-content:center;border-radius:12.6px;background:var(--sf);color:var(--t1);box-shadow:0 0 0 1px var(--hl),0 1.5px 4px rgba(0,0,0,.28)}

/* ── I 육각 알약 — 테만 1dp. 안쪽 = 놓인 면(--u)이라 떠 있어도 뒤가 비치지 않는다. 높이 48dp = 38px, 끝 14dp = 11px ── */
.vi-p-hx{--b:var(--t2);--tc:var(--t1);--wt:600;position:relative;display:inline-block;background:var(--b);padding:1px;flex:none;vertical-align:middle;
  clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 50%,calc(100% - 11px) 100%,11px 100%,0 50%)}
.vi-p-hx>.f{position:relative;display:flex;align-items:center;justify-content:center;gap:6px;height:36px;padding:0 22px;box-sizing:border-box;
  background:var(--u);color:var(--tc);font:var(--wt) 11px/1 var(--fs);letter-spacing:.007em;white-space:nowrap;
  clip-path:polygon(10.5px 0,calc(100% - 10.5px) 0,100% 50%,calc(100% - 10.5px) 100%,10.5px 100%,0 50%)}
.vi-p-hx.pr{--b:var(--t1);--wt:700}
.vi-p-hx.dg{--b:var(--err);--tc:var(--err);--wt:700}
.vi-p-hx.dis{--b:color-mix(in srgb,var(--t1) 12%,var(--u));--tc:color-mix(in srgb,var(--t1) 38%,var(--u));pointer-events:none}
.vi-p-hx.wd{display:block;flex:1}.vi-p-hx.wd>.f{width:100%}
.vi-p-hx.vfab{clip-path:polygon(14px 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,14px 100%,0 50%)}
.vi-p-hx.vfab>.f{height:42px;padding:0 26px 0 22px;clip-path:polygon(13.5px 0,calc(100% - 13.5px) 0,100% 50%,calc(100% - 13.5px) 100%,13.5px 100%,0 50%)}
.vi-p-hx.vfab.sq>.f{width:42px;padding:0}

/* ── 칩 · 종류 칸 · 고르기 막대 ── */
.vi-p-chips{display:flex;gap:4.7px;overflow:hidden}
.vi-p-chip{position:relative;display:inline-flex;align-items:center;gap:6px;height:25.3px;padding:0 12.6px;box-sizing:border-box;overflow:hidden;white-space:nowrap;
  border:1px solid var(--hl);color:var(--t2);font:500 11px/1 var(--fs);letter-spacing:.007em;flex:none}
.vi-p-chip.ic{padding-left:6.3px}
.vi-p-chip.on{background:var(--subc);border-color:var(--sub);color:var(--sub);font-weight:700}
.vi-p-chip.app{border-radius:6.3px;font-weight:600}
.vi-p-chip.app.on{font-weight:600}
.vi-p-tap{position:relative;display:inline-flex;align-items:center;min-height:38px}
/* 앱 종류 칸 · 고르기 막대(홈 + 고른 칸) */
.vi-p-kapp{display:flex;gap:1.6px;padding:2.4px;border-radius:999px;background:var(--sfc)}
.vi-p-kapp>span{flex:1;height:31.6px;display:grid;place-items:center;border-radius:999px;font:600 10.3px/1 var(--fs);color:var(--t2);white-space:nowrap}
.vi-p-kapp>span.on{background:var(--sf);color:var(--t1);box-shadow:inset 0 0 0 1px var(--ol)}
.vi-p-kapp.vsg>span{height:33.2px;font-size:11px;font-weight:500}
.vi-p-kapp.vsg>span.on{font-weight:600;box-shadow:inset 0 0 0 1px var(--hl),0 1px 1.5px rgba(0,0,0,.25)}
/* I 종류 칸 · 고르기 막대 — 홈 면을 걷고 바깥 1dp 괘선 틀 + 고른 칸 = 글 700 + 아래 2dp 밑줄(1단 글색) */
.vi-p-kind{display:flex;border:1px solid var(--hl);box-sizing:border-box}
.vi-p-kind>button{position:relative;flex:1;height:31.6px;display:grid;place-items:center;overflow:hidden;font:500 10.3px/1 var(--fs);color:var(--t2);white-space:nowrap}
.vi-p-kind>button.on{color:var(--t1);font-weight:700}
.vi-p-kind>button::after{content:"";position:absolute;left:50%;bottom:3px;width:0;height:1.6px;background:var(--t1);transform:translateX(-50%);
  transition:width .15s cubic-bezier(.2,0,0,1)}
.vi-p-kind>button.on::after{width:calc(100% - 9px)}
.vi-p-kind.vsg>button{height:33.2px;font-size:11px}
.vi-p-kind.off{opacity:.38;pointer-events:none}

/* ── 목록 · 묶음 머리 · 카드 ── */
.vi-p-gh{position:relative;padding:15.8px 12.6px 4.7px}
.vi-p-gh>.vi-p-rule{position:absolute;left:12.6px;right:12.6px;top:5px}
.vi-p-gh b{display:flex;align-items:center;gap:6.3px;font:600 11px/15.8px var(--fs);letter-spacing:.007em;color:var(--t2)}
.vi-p-gh b::before{content:"";width:4px;height:4px;background:var(--t3);transform:rotate(45deg);flex:none}
.vi-p-secl{padding:15.8px 12.6px 4.7px;font:600 11px/1.3 var(--fs);letter-spacing:.007em;color:var(--t2)}
.vi-p-lr{position:relative;display:flex;align-items:center;gap:11px;min-height:44.2px;padding:7.9px 12.6px;overflow:hidden;box-sizing:border-box}
.vi-p-lr .tx{flex:1;min-width:0;display:flex;flex-direction:column}
.vi-p-lr .tx b{font:600 12.6px/1.5 var(--fs);letter-spacing:.012em}
.vi-p-lr .tx i{font:400 11px/1.5 var(--fs);font-style:normal;color:var(--t2);letter-spacing:.016em}
.vi-p-lr>.vi-p-i{color:var(--t2)}
.vi-p-hlb{border-bottom:1px solid var(--hl)}
/* 설정 줄: 앱 = 36dp 칸(surfaceContainerHigh · 10dp) / I = 칸 면 걷음(그림 자리는 그대로) */
.vi-p-st{position:relative;display:flex;align-items:center;gap:11px;min-height:44.2px;padding:4.7px 3.2px;overflow:hidden;border-bottom:1px solid var(--hl);box-sizing:border-box}
.vi-p-st .bx{width:28.4px;height:28.4px;display:grid;place-items:center;flex:none}
.vi-p-st.app .bx{background:var(--sfc);border-radius:7.9px}
.vi-p-st .tx{flex:1;min-width:0}
.vi-p-st .tx b{display:block;font:600 11.9px/1.4 var(--fs);letter-spacing:.02em}
.vi-p-st .tx i{display:block;font:400 9.5px/1.35 var(--fs);font-style:normal;color:var(--t2)}
.vi-p-st>.vi-p-i{color:var(--t2)}
.vi-p-st.dg{color:var(--err)}
.vi-p-st.off .tx b,.vi-p-st.off .bx{color:var(--t2)}
/* 프로젝트 줄 · 표지 */
.vi-p-prow{position:relative;display:flex;align-items:center;gap:11px;padding:7.9px 3.2px;border-bottom:1px solid var(--hl);overflow:hidden}
.vi-p-prow .tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:1.6px}
.vi-p-prow .tx b{font:700 12.6px/1.4 var(--sr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-p-prow .tx i{font:400 9.5px/1.3 var(--fs);font-style:normal;color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-p-prow .tx s{font:400 9.5px/1.3 var(--fs);text-decoration:none;color:var(--t3)}
.vi-p-cov{position:relative;width:38px;height:50.6px;padding:2.4px;box-sizing:border-box;border:1px solid var(--hl);background:var(--u);flex:none;border-radius:0}
.vi-p-cov.app{border-color:var(--markl);border-radius:4.7px;box-shadow:0 .8px 1.5px rgba(0,0,0,.3);background:var(--sf)}
.vi-p-cov>span{display:grid;place-items:center;width:100%;height:100%;background:var(--sfc);color:var(--t2);font:700 13px/1 var(--sr)}
.vi-p-cov.app>span{border-radius:2.4px}
.vi-p-cov.sm{width:31.6px;height:42.7px}
/* 카드: 앱 = 면 + 테 + 그림자 + 16dp / I = 괘선 사이 줄 */
.vi-p-card{position:relative;padding:12.6px;overflow:hidden}
.vi-p-card.app{background:var(--sf);border:1px solid var(--hl);border-radius:12.6px;box-shadow:0 .8px 1.5px rgba(0,0,0,.25)}
.vi-p-card.i{border-top:1px solid var(--hl);border-bottom:1px solid var(--hl);padding:12.6px 3.2px}
.vi-p-card b{display:block;font:700 12.6px/1.4 var(--sr)}
.vi-p-card p{margin:3px 0 0;font:400 11px/1.5 var(--fs);color:var(--t2)}
/* 정리 줄 */
.vi-p-ar{position:relative;display:flex;align-items:center;gap:7.9px;height:56px;padding-right:3.2px;overflow:hidden;box-sizing:border-box}
.vi-p-ar.app{background:var(--sfc);border:1px solid var(--hl);border-radius:11px}
.vi-p-ar.app.lft{background:var(--sf);border:1.2px solid var(--t1);box-shadow:0 4px 9px rgba(0,0,0,.4)}
.vi-p-ar.i{border-bottom:1px solid var(--hl)}
.vi-p-ar.i.lft{background:var(--u);border:1.2px solid var(--t1)}
.vi-p-ar .gp{width:34.8px;height:100%;display:grid;place-items:center;color:var(--t2);flex:none}
.vi-p-ar .tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:1.6px}
.vi-p-ar .tx b{font:700 12.6px/1.3 var(--sr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-p-ar .tx i{font:400 9.5px/1.3 var(--fs);font-style:normal;color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* 빈 이어 쓰기 칸 */
.vi-p-ehero{padding:14.2px;border:1px solid var(--hl);border-radius:14.2px}
.vi-p-ehero.i{border-width:1px 0;border-radius:0;padding:14.2px 3.2px}
.vi-p-ehero b{display:block;font:600 12.6px/1.5 var(--fs)}
.vi-p-ehero p{margin:4.7px 0 0;font:400 11px/1.5 var(--fs);color:var(--t2)}

/* ── 큰 가는 세리프 숫자 · 셈 ── */
.vi-p-num{font:400 22px/1 var(--sr);color:var(--t1);font-variant-numeric:lining-nums tabular-nums;letter-spacing:0}
.vi-p-cnt{display:flex;align-items:baseline;gap:4.7px;font:400 9.5px/1.3 var(--fs);color:var(--t2)}
.vi-p-cnt+.vi-p-cnt{margin-left:11px}
.vi-p-meta{font:400 9.5px/1.3 var(--fs);letter-spacing:.033em;color:var(--t3)}
.vi-p-big{font:700 23.7px/1.2 var(--sr)}

/* ── 입력칸 · 찾기 칸 ── 앱: OutlinedTextField 4dp · 찾기 999dp / I: 모서리 0 */
.vi-p-in{position:relative;display:flex;align-items:center;min-height:44.2px;padding:0 12.6px;border:1px solid var(--ol);font:400 12.6px/1 var(--fs);letter-spacing:.04em;color:var(--t1);box-sizing:border-box}
.vi-p-in.app{border-radius:3.2px}
.vi-p-pick{display:flex;align-items:center;min-height:44.2px;padding:6.3px 6.3px 6.3px 12.6px;border:1px solid var(--ol);background:var(--sf);box-sizing:border-box;gap:6px}
.vi-p-pick.app{border-radius:3.2px}
.vi-p-pick>span{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}
.vi-p-pick small{font:500 9.5px/12.6px var(--fs);letter-spacing:.04em;color:var(--t2)}
.vi-p-pick b{font:400 12.6px/19.7px var(--fs);letter-spacing:.04em;color:var(--t2)}
.vi-p-pick b.v{color:var(--t1)}
.vi-p-sld{display:flex;flex-direction:column;gap:2px}
.vi-p-sld .h{display:flex;font:600 11px/15.8px var(--fs);letter-spacing:.007em;color:var(--t1);padding:0 3.2px}
.vi-p-sld .h i{margin-left:auto;font-style:normal;color:var(--t2)}
.vi-p-sld .tr{position:relative;height:34.8px;display:flex;align-items:center;gap:4.7px}
.vi-p-sld .a{height:12.6px;background:var(--pr);border-radius:12.6px 2px 2px 12.6px}
.vi-p-sld .k{width:3.2px;height:34.8px;background:var(--pr);border-radius:2px;flex:none}
.vi-p-sld .r{flex:1;height:12.6px;background:var(--subc);border-radius:2px 12.6px 12.6px 2px}
.vi-p-swr{display:flex;gap:9.5px;align-items:center}
.vi-p-sw36{position:relative;width:38px;height:38px;display:grid;place-items:center;border-radius:50%}
.vi-p-sw36>i{width:28.4px;height:28.4px;border-radius:50%;box-shadow:inset 0 0 0 .8px rgba(0,0,0,.18)}
.vi-p-sw36.on>i{box-shadow:0 0 0 1.6px var(--sf),0 0 0 3.2px var(--t1)}
.vi-p-sw36.on>svg{position:absolute;color:#111111}
.vi-p-in .lb{position:absolute;left:8.5px;top:-6px;padding:0 3.2px;font:400 9.5px/12px var(--fs);letter-spacing:.033em;color:var(--t2);background:var(--u)}
.vi-p-in .ph0{color:var(--t2)}
.vi-p-in .cur{display:inline-block;width:1.2px;height:14px;background:var(--acc);vertical-align:-3px;margin-left:1px}
.vi-p-in.fa{border:1.6px solid var(--acc);padding-left:12px}.vi-p-in.fa .lb{color:var(--acc)}
.vi-p-in.fp{border:1.6px solid var(--pr);padding-left:12px}.vi-p-in.fp .lb{color:var(--pr)}.vi-p-in.fp .cur{background:var(--pr)}
.vi-p-in.er{border-color:var(--err)}.vi-p-in.er .lb{color:var(--err)}.vi-p-in.er .cur{background:var(--err)}
.vi-p-in.mono{font-family:ui-monospace,Menlo,monospace;font-size:11.9px}
.vi-p-in.empty .lb{top:50%;transform:translateY(-50%);font-size:12.6px;background:none}
.vi-p-help{margin:3px 0 0 12.6px;font:400 9.5px/1.35 var(--fs);letter-spacing:.033em;color:var(--t2)}
.vi-p-help.err{color:var(--err)}
.vi-p-sf{position:relative;display:flex;align-items:center;gap:12.6px;height:44.2px;padding:0 3.2px 0 12.6px;background:var(--sfc);font:400 12.6px/1 var(--fs);color:var(--t2)}
.vi-p-sf.app{border-radius:999px}
.vi-p-sf .vl{flex:1;color:var(--t1)}
.vi-p-sf .cur{display:inline-block;width:1.2px;height:14px;background:var(--pr);vertical-align:-3px;margin-left:1px}

/* ── 스위치 · 체크 · 라디오 · 라디오 줄 (앱 그대로) ── */
.vi-p-swc{position:relative;width:41px;height:25.3px;border-radius:999px;box-sizing:border-box;border:1.6px solid var(--ol);background:var(--sfc);flex:none;transition:background .15s,border-color .15s}
.vi-p-swc::after{content:"";position:absolute;top:50%;left:4.7px;width:12.6px;height:12.6px;border-radius:50%;background:var(--ol);transform:translateY(-50%);transition:all .15s cubic-bezier(.2,0,0,1)}
.vi-p-swc.on{background:var(--pr);border-color:var(--pr)}
.vi-p-swc.on::after{left:calc(100% - 23px);width:19px;height:19px;background:var(--onpr)}
.vi-p-swc.is-pr::after{width:22px;height:22px;left:1.6px}.vi-p-swc.on.is-pr::after{left:calc(100% - 24.5px)}
.vi-p-swc.off{opacity:.38}
.vi-p-srow{position:relative;display:flex;align-items:center;gap:9.5px;min-height:44.2px;padding:6.3px 12.6px;overflow:hidden;cursor:pointer}
.vi-p-srow .tx{flex:1;min-width:0}
.vi-p-srow .tx b{display:block;font:600 12.6px/1.45 var(--fs)}
.vi-p-srow .tx i{display:block;font:400 9.5px/1.3 var(--fs);font-style:normal;color:var(--t2)}
.vi-p-ctl{position:relative;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;overflow:hidden;flex:none}
.vi-p-chk{width:14.2px;height:14.2px;border:1.6px solid var(--t2);border-radius:1.6px;box-sizing:border-box;display:grid;place-items:center}
.vi-p-chk svg{width:11px;height:11px;stroke:var(--onacc);stroke-width:2;fill:none;opacity:0}
.vi-p-chk.on{background:var(--acc);border-color:var(--acc)}.vi-p-chk.on svg{opacity:1}
.vi-p-rad{width:15.8px;height:15.8px;border-radius:50%;border:1.6px solid var(--t2);box-sizing:border-box;display:grid;place-items:center}
.vi-p-rad.on{border-color:var(--pr)}.vi-p-rad.on::after{content:"";width:7.9px;height:7.9px;border-radius:50%;background:var(--pr)}
.vi-p-rad.acc.on{border-color:var(--acc)}.vi-p-rad.acc.on::after{background:var(--acc)}
.vi-p-rr{position:relative;display:flex;gap:6.3px;padding:6.3px;cursor:pointer;overflow:hidden;box-sizing:border-box}
.vi-p-rr+.vi-p-rr{margin-top:6.3px}
.vi-p-rr.app{border-radius:11px;background:var(--sf)}
.vi-p-rr.on{background:var(--accc);box-shadow:inset 0 0 0 1.6px var(--acc)}
.vi-p-rr .vi-p-rad{margin:1.6px 3.2px 0}
.vi-p-rr .tx b{display:block;font:700 11px/1.45 var(--fs)}
.vi-p-rr .tx span{display:block;font:400 9.5px/1.35 var(--fs);color:var(--t2)}
.vi-p-rr .tx s{display:block;font:400 9.5px/1.35 var(--fs);color:var(--t3);text-decoration:none}

/* ── 아바타 · 첫 글자 표 · 진행 · 빈 화면 ── */
.vi-p-av{width:28.4px;height:28.4px;border-radius:50%;display:grid;place-items:center;box-sizing:border-box;background:var(--sfc);box-shadow:inset 0 0 0 1px var(--hl);
  font:400 12px/1 var(--sr);color:var(--t1);flex:none}
.vi-p-av.on{box-shadow:inset 0 0 0 1.6px var(--pr)}
.vi-p-av.spk{box-shadow:0 0 0 2.4px var(--u),0 0 0 4px var(--acc),inset 0 0 0 1px var(--hl)}
.vi-p-mono{width:31.6px;height:31.6px;display:grid;place-items:center;box-sizing:border-box;background:var(--sfc);box-shadow:inset 0 0 0 1px var(--hl);
  font:400 12.6px/1 var(--sr);color:var(--t2);flex:none}
.vi-p-mono.pg{border-radius:7.9px}.vi-p-mono.ps{border-radius:50%}.vi-p-mono.ch{width:25.3px;border-radius:2.4px}
.vi-p-mono.i{background:none}.vi-p-mono.i.pg,.vi-p-mono.i.ch{border-radius:0}
.vi-p-spin{width:38px;height:38px;color:var(--pr);display:grid;place-items:center}
.vi-p-spin svg{width:30px;height:30px;animation:vi-p-spin 1.2s linear infinite}
@keyframes vi-p-spin{to{transform:rotate(360deg)}}
.vi-p-empty{padding:31.6px 25.3px;text-align:center;display:flex;flex-direction:column;gap:6.3px}
.vi-p-empty b{font:700 15.8px/1.4 var(--sr)}
.vi-p-empty p{margin:0;font:400 11px/1.5 var(--fs);color:var(--t2)}
.vi-p-link{color:var(--link);text-decoration:underline;text-underline-offset:2px}
.vi-p-orb{width:9.5px;height:9.5px;border-radius:50%;background:var(--glow);box-shadow:0 0 0 1.2px var(--markl);flex:none}

/* ── 알림 ── 앱: surfaceContainer + 14dp / I: 면 = 바탕(걷음) + 위아래 괘선 */
.vi-p-snk{position:relative;display:flex;align-items:center;gap:6.3px;min-height:38px;padding:4.7px 6.3px 4.7px 12.6px;box-sizing:border-box;font:400 11px/1.45 var(--fs);color:var(--t1)}
.vi-p-snk.app{background:var(--sfc);border-radius:11px}
.vi-p-snk>b{flex:1;font-weight:400}
.vi-p-snk.i{background:var(--u)}
.vi-p-snk.i>.vi-p-rule{position:absolute;left:0;right:0}
.vi-p-snk.i>.vi-p-rule.t{top:0}.vi-p-snk.i>.vi-p-rule.b{bottom:0}
.vi-p-snk.i>.dm{position:absolute;left:50%;width:4px;height:4px;margin-left:-2px;background:var(--t3);transform:rotate(45deg)}
.vi-p-snk.i>.dm.t{top:-1.5px}.vi-p-snk.i>.dm.b{bottom:-1.5px}
.vi-p-draw>.dm{animation:vi-p-fade .15s linear .15s both}
body.rm .vi-p-draw>.dm{animation:none}

/* ── 패널(반대 색 띠 — 앱 그대로, 묶음 이름 · 장 번호만 I) ── */
.vi-p-band{background:var(--band);color:var(--onband);padding:9.5px 0 6.3px;width:236px;box-sizing:border-box}
.vi-p-band .pt{font:700 15.8px/1.35 var(--sr);padding:0 12.6px 0 19px}
.vi-p-band .pt::after{content:"";display:block;width:38px;height:1px;background:var(--markb);margin:6.3px 0 11px}
.vi-p-pi{position:relative;display:flex;align-items:center;gap:11px;min-height:38px;margin:1.6px 7.9px;padding:0 11px;border-radius:9.5px;overflow:hidden}
.vi-p-pi>.vi-p-i{color:var(--subb)}
.vi-p-pi .tx{flex:1;font:600 12.6px/1.4 var(--fs)}
.vi-p-pi .tr{font:600 9.5px/1 var(--fs);color:color-mix(in srgb,var(--onband) 68%,transparent)}
.vi-p-pi.on{background:var(--bsel)}.vi-p-pi.on .tx{font-weight:700}.vi-p-pi.on>.vi-p-i{color:var(--accb)}
.vi-p-pi.on::before{content:"";position:absolute;left:0;top:7.9px;bottom:7.9px;width:2.4px;border-radius:2px;background:var(--accb)}
.vi-p-plab{padding:11px 12.6px 3.2px 19px;font:500 9.5px/1.3 var(--fs);letter-spacing:.04em;color:var(--subb)}
.vi-p-plab.i{display:flex;align-items:center;gap:6.3px;font-weight:600;letter-spacing:.08em}
.vi-p-plab.i::before{content:"";width:4px;height:4px;background:var(--subb);transform:rotate(45deg)}
.vi-p-pdoc{display:flex;align-items:center;min-height:31.6px;padding:0 12.6px 0 19px;font:400 11px/1.4 var(--fs);color:color-mix(in srgb,var(--onband) 68%,transparent)}
.vi-p-pdoc .n{width:20.5px;flex:none;font:600 9.5px/1 var(--sr);color:var(--markb)}
.vi-p-pdoc.i .n{font:400 12.6px/1 var(--sr);color:var(--onband)}
.vi-p-pdoc.on{color:var(--onband)}
.vi-p-pdoc .vi-p-orb{margin-left:6.3px}

/* ── 겹친 판 — 확인 창 · 시트 · 메뉴 ── */
.vi-p-dim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:4}
.vi-p-dlg{position:absolute;left:19px;right:19px;z-index:5;background:var(--sfc);--u:var(--sfc);padding:19px 19px 14px;box-sizing:border-box}
.vi-p-dlg.app{border-radius:22px}
.vi-p-dlg h4{margin:0;font:700 17.4px/1.45 var(--sr);color:var(--t1)}
.vi-p-dlg p{margin:12.6px 0 0;font:400 11px/1.5 var(--fs);color:var(--t2);white-space:pre-line;letter-spacing:.014em}
.vi-p-acts{display:flex;justify-content:flex-end;gap:6.3px;margin-top:19px}
.vi-p-sheet{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--sf);--u:var(--sf);padding:0 15.8px 15.8px;box-sizing:border-box}
.vi-p-sheet.app{border-radius:22px 22px 0 0}
.vi-p-sheet .hdl{display:block;width:25.3px;height:3.2px;border-radius:2px;background:color-mix(in srgb,var(--t2) 40%,transparent);margin:17.4px auto 17.4px}
.vi-p-sheet.i .hdl{height:1.6px;border-radius:0;background:var(--t2);opacity:.6}
.vi-p-sheet h4{margin:0;font:700 15.8px/1.4 var(--sr)}
.vi-p-sheet .hr{margin:7.9px 0 0}
.vi-p-sheet .bd{display:flex;flex-direction:column;gap:12.6px;margin-top:12.6px}
.vi-p-menu{position:absolute;z-index:5;min-width:142px;padding:6.3px 0;background:var(--sfc);--u:var(--sfc)}
.vi-p-menu.app{border-radius:3.2px;box-shadow:0 2px 6px rgba(0,0,0,.35)}
.vi-p-menu.i{box-shadow:inset 0 0 0 1px var(--ol)}
.vi-p-mi{position:relative;display:flex;align-items:center;gap:9.5px;height:38px;padding:0 12.6px;overflow:hidden;font:600 11px/1 var(--fs);letter-spacing:.007em;white-space:nowrap}
.vi-p-mi>.vi-p-i{color:var(--t2)}
.vi-p-mi.off{opacity:.38}
.vi-p-mi.dg,.vi-p-mi.dg>.vi-p-i{color:var(--err)}
.vi-p-mhr{height:1px;background:var(--hl);margin:6.3px 0}

/* ── 휴대폰 틀(키트 v4 바탕을 쓰지 않고 앱 바탕으로) ── */
.pf.vi-p-pf .ph{background-image:none!important}
.pf.vi-p-pf .ph.dk{background:#111111!important;color:#eeeeee}
.pf.vi-p-pf .ph.lt{background:#f9f9f9!important;color:#202020}
.pf.vi-p-pf .ph::after{box-shadow:inset 0 0 0 1px rgba(255,255,255,.05)!important}
.pf.vi-p-pf .ph.lt::after{box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)!important}
.vi-p-scr{position:absolute;left:0;right:0;top:24px;bottom:0;display:flex;flex-direction:column}

/* ── 아이콘 구역 ── */
.vi-p-icg{display:grid;grid-template-columns:repeat(auto-fill,minmax(176px,1fr));gap:0;border-top:1px solid var(--ln)}
.vi-p-icc{display:grid;grid-template-columns:auto 1fr;gap:4px 10px;align-items:center;padding:8px 8px 8px 0;border-bottom:1px solid var(--ln);font-size:11px;line-height:1.35}
.vi-p-icc .sw2{display:flex;gap:0;grid-row:span 3}
.vi-p-icc .sw2>span{width:34px;height:34px;display:grid;place-items:center}
.vi-p-icc .sw2>span.d{background:#111111;color:#eeeeee}.vi-p-icc .sw2>span.l{background:#f9f9f9;color:#202020;box-shadow:inset 0 0 0 1px #e4e4e4}
.vi-p-icc b{font-weight:600;font-size:11.5px}
.vi-p-icc code{font-size:9.5px;color:var(--ink2);background:none;padding:0;word-break:break-all}
.vi-p-icc i{font-style:normal;color:var(--ink2);font-size:10px}
.vi-p-brand{display:flex;flex-wrap:wrap;gap:16px;margin-top:10px}
.vi-p-brand figure{margin:0;display:flex;flex-direction:column;gap:5px;width:96px;font-size:11px;line-height:1.35}
.vi-p-brand svg{width:72px;height:72px;border-radius:50%}
.vi-p-brand code{font-size:9.5px;color:var(--ink2);background:none;padding:0}
/* 활자 표식 판 */
.vi-p-mk{display:grid;grid-template-columns:150px 1fr 1fr;gap:0;border-top:1px solid var(--ln);font-size:12px}
.vi-p-mk>div{padding:12px 12px;border-bottom:1px solid var(--ln)}
.vi-p-mk>div.h{font-weight:600;font-size:12.5px;padding-left:0}
.vi-p-mk>div.h span{display:block;font-weight:400;color:var(--ink2);font-size:11.5px;margin-top:3px}
.vi-p-mk>div.d{background:#111111}.vi-p-mk>div.l{background:#f9f9f9}

/* ── 토큰 구역 ── */
table.vi-p-tk{border-collapse:collapse;width:100%;font-size:12px;margin:8px 0 18px}
table.vi-p-tk td,table.vi-p-tk th{border-top:1px solid var(--ln);padding:5px 7px;text-align:left;vertical-align:middle}
table.vi-p-tk th{font-size:11px;color:var(--ink2);font-weight:600;white-space:nowrap}
table.vi-p-tk tr.ch td:first-child{box-shadow:inset 3px 0 0 var(--ink)}
table.vi-p-tk tr.ch td.iv{font-weight:600}
table.vi-p-tk td.sp{padding:0}
table.vi-p-tk .spd,table.vi-p-tk .spl{display:block;padding:6px 9px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:260px}
table.vi-p-tk .spd{background:#111111;color:#eeeeee}.table.vi-p-tk .spl,table.vi-p-tk .spl{background:#f9f9f9;color:#202020}
.vi-p-chip2{display:inline-block;width:13px;height:13px;vertical-align:-2px;margin-right:4px;box-shadow:0 0 0 1px rgba(128,128,128,.4)}
.vi-p-ease{width:76px;height:40px}
.vi-p-ease path{fill:none;stroke:currentColor;stroke-width:1.5}
.vi-p-ease .ax{stroke:var(--ln);stroke-width:1}
""".replace("%DARK%", _vars(DARK)).replace("%LIGHT%", _vars(LIGHT))


# ═════════════════════════════ 작은 함수 ═════════════════════════════
def sl():
    return '<i class="vi-p-sl"></i>'


def hx(label, kind="", icon=None, st="", cls="", attrs="", isize=15):
    """I 육각 알약 — kind: pr(주 · 테 1단 글색 + 글 700) · ""(보조 · 테 2단 글색 + 글 600) · dg(위험 · error) · dis(끔)."""
    i = si(icon, isize) if icon else ""
    c = " ".join(x for x in ("vi-p-hx", kind, st, cls) if x)
    return f'<button class="{c}" {attrs}><span class="f">{sl()}{i}{label}</span></button>'


def ab(label, kind="fill", st="", cls=""):
    """앱 단추(비교용) — fill · line · text · text dg · text acc."""
    c = " ".join(x for x in ("vi-p-ab", kind, st, cls) if x)
    return f'<span class="{c}">{sl()}{label}</span>'


def ib(icon, st="", label="", cls="", size=19):
    c = " ".join(x for x in ("vi-p-ib", st, cls) if x)
    g = needle(size) if icon == "needle" else si(icon, size)
    return f'<button class="{c}" aria-label="{label}">{sl()}{g}</button>'


def save(state):
    i, lb, c = {"ok": ("cloud", "저장됨", ""), "ing": ("sync", "저장 중", ""), "err": ("error", "저장 실패", " err")}[state]
    return f'<span class="vi-p-save{c}">{si(i, 12.6)}{lb}</span>'


def top(title, small="", sub="", lead="menu", right="", app=False, sc=False, lead_st=""):
    """위 막대. app=True면 앱 모양(면 surface · 부제 아래). I는 small = 2단 위 줄(앱에 이미 있는 글만)."""
    if lead:
        g = needle(19) if lead == "needle" else si(lead, 19)
        ld = f'<span class="ld {lead_st}">{sl()}{g}</span>'
    else:
        ld = '<span class="sp"></span>'
    sm = f"<small>{small}</small>" if small else ""
    sb = f"<i>{sub}</i>" if sub else ""
    c = "vi-p-top" + (" app" if app else "") + (" sc" if sc else "")
    return f'<div class="{c}">{ld}<span class="tt">{sm}<b>{title}</b>{sb}</span><span class="rt">{right}</span></div>'


def rule(cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<i class="vi-p-rule{" " + cls if cls else ""}"{st}></i>'


def gh(label):
    """I 묶음 머리 — 위 괘선 + ◆(3단 글색) + 자간 .08em 글."""
    return f'<div class="vi-p-gh">{rule()}<b>{label}</b></div>'


def sw(inner, label):
    return f'<div class="vi-p-sw">{inner}<i>{label}</i></div>'


def NA(t="앱에 없음"):
    return f'<span class="vi-p-na">{t}</span>'


def spec(rows):
    h = "<tr><th>항목</th><th>값 (dp · sp · ms)</th><th>300 틀 px</th><th>색 · 토큰 (어둡게 / 밝게)</th><th>앱 파일:줄</th></tr>"
    out = ""
    for r in rows:
        i = r[0].startswith("I ")
        cells = [r[0][2:] if i else r[0]] + list(r[1:])
        out += "<tr>" + "".join(f'<td{" class=i" if (i and n == 0) else ""}>{c}</td>' for n, c in enumerate(cells)) + "</tr>"
    return '<table class="vi-p-spec">' + h + out + "</table>"


def plate(title, body, rows=None, desc="", tag="app", press="", w=720, cls="", tools=""):
    """같은 body(dark)를 어둡게 · 밝게 두 번 찍는다. tag: app(앱 그대로) · i(앱 → I)."""
    tg = '<span class="vi-p-tag i">앱 → I</span>' if tag == "i" else '<span class="vi-p-tag">앱 그대로</span>'
    pr = f'<p class="vi-p-press"><b>누를 수 있음이 보이는가</b>{press}</p>' if press else ""
    sp = spec(rows) if rows else ""
    return (f'<figure class="vi-p-fig {cls}" style="width:{w}px;max-width:100%">{tools}<div class="vi-p-pl">'
            f'<div class="vi-p-hf vi-p-v"><span class="vi-p-md">어둡게 · #111111</span>{body(True)}</div>'
            f'<div class="vi-p-hf vi-p-v lt"><span class="vi-p-md">밝게 · #f9f9f9</span>{body(False)}</div></div>'
            f'<figcaption class="vi-p-cap"><b>{tg}{title}</b>{f"<span>{desc}</span>" if desc else ""}{pr}{sp}</figcaption></figure>')


def grid(cols, rows):
    h = '<span></span>' + "".join(f'<span class="vi-p-ch">{x}</span>' for x in cols)
    b = "".join(f'<span class="vi-p-rh">{r}</span>' + "".join(f'<span>{x}</span>' for x in xs) for r, xs in rows)
    return f'<div class="vi-p-grid" style="--c:{len(cols)}">{h}{b}</div>'


def cmp(case, app, i, note=""):
    n = f"<em>{note}</em>" if note else ""
    return (f'<div class="vi-p-case">{case}{n}</div><div class="vi-p-cmp"><span class="k">앱</span><div>{app}</div>'
            f'<span class="k i">I</span><div>{i}</div></div>')


def cover(ch="은", app=False, sm=False):
    return f'<span class="vi-p-cov{" app" if app else ""}{" sm" if sm else ""}"><span>{ch}</span></span>'


CHK = '<svg viewBox="0 0 12 12"><path d="M2 6.3l2.6 2.6L10 3.4"/></svg>'


# ═════════════════════════════ 컴포넌트 ═════════════════════════════
def p_topbar():
    def b(dark):
        star = ib("star_o", label="즐겨찾기에 추가", cls="gd") + ib("more", label="문서 메뉴", cls="t2")
        return ('<div class="vi-p-stack" style="gap:0">'
                + cmp("부제가 위 이름(상위 화면)", top("표지", sub="프로젝트 설정", lead="back", app=True), top("표지", "프로젝트 설정", lead="back"),
                      "같은 글을 위 줄로 — CoverSettings.kt:75")
                + cmp("부제가 「위키 · 분류」", top("엘레나 브로슈", sub="위키 · 인물", lead="back", right=star, app=True),
                      top("엘레나 브로슈", "위키 · 인물", lead="back", right=star), "PageDetailScreen.kt:374–376")
                + cmp("부제가 프로젝트 이름", top("모래시계 색", sub="은빛 궁전의 밤", lead="back", app=True), top("모래시계 색", "은빛 궁전의 밤", lead="back"),
                      "HourglassColors.kt:127")
                + cmp("부제가 개수 — 위로 올리지 않음", top("즐겨찾기", sub="즐겨찾기한 프로젝트 2", app=True), top("즐겨찾기", sub="즐겨찾기한 프로젝트 2"),
                      "앱 그대로 · 세 줄 금지")
                + cmp("부제 없음 · 닫기 ✕", top("화면 효과", lead="back", app=True) + top("사무소 정리", sub="즐겨찾기 3개", lead="close", app=True),
                      top("화면 효과", lead="back") + top("사무소 정리", sub="즐겨찾기 3개", lead="needle"), "✕ → 바늘 ✕")
                + '<div class="vi-p-case">I 상태 — 앞 칸 눌림 · 포커스 · 스크롤됨(아래 괘선)</div>'
                + top("표지", "프로젝트 설정", lead="back", lead_st="is-pr") + top("표지", "프로젝트 설정", lead="back", lead_st="is-fo")
                + top("표지", "프로젝트 설정", lead="back", sc=True)
                + '<div class="vi-p-case">저장 상태(앱 그대로) — 저장됨 · 저장 중 · 저장 실패</div><div class="vi-p-rowx">'
                + save("ok") + save("ing") + save("err") + '</div></div>')
    rows = [
        ("높이 · 좌우", "64dp 이상 · 좌우 4dp", f"{px(64)} · 3", "—", "Components.kt:133–134"),
        ("I 면", "surface → 바탕(면을 걷음). 스크롤되면 아래 괘선 1dp가 150ms 투명도로 나타남(M3의 「스크롤 때 면 색 바뀜」 자리)",
         "1", f"앱 surface {code2('sf')} → 바탕 {code2('bg')} · 괘선 hairline {code2('hl')}", "Components.kt:128 · Theme.kt surfaceMap"),
        ("앞 칸 ≡ · ← · ✕", "48dp 원 · 그림 24dp · ✕는 I 바늘", f"{px(48)} · {px(24)}", f"onSurface {code2('t1')}", "Components.kt:148–155 · HomeArrange.kt:157"),
        ("제목", "titleLarge 20sp 명조 Bold · 줄 28 · 자간 0 · 한 줄 말줄임", px(20), "onSurface", "Components.kt:139 · Theme.kt:158"),
        ("I 위 줄(2단 머리)", "12sp 명조 500 · 줄 16 · 자간 .08em · 제목 위 1dp · 앱 부제가 「위 이름」일 때만", "9.5", f"3단 글 meta {code2('t3')} · 바탕 대비 {crs('t3')}", "새 — 앱 subtitle(140)을 옮김"),
        ("앱 부제(아래 줄)", "bodySmall 12sp · 줄 16 · 자간 .4sp — 개수 · 설명이면 그대로", "9.5", f"onSurfaceVariant {code2('t2')}", "Components.kt:140"),
        ("저장 상태", "그림 16dp + 4dp + labelSmall 11sp Medium 자간 .5sp", "12.6 · 8.7(주의 — 앱 값)", "onSurfaceVariant · 실패 = error", "Components.kt:312–323"),
        ("눌림 · 포커스", "글자색 10% 원(M3 state layer) — 포커스 고리 없음(앱 그대로)", "38", "—", "M3 IconButton"),
    ]
    return plate("① 위 막대 — 2단 머리 (앱 CvTopBar · SaveStatus)", b, rows,
                 "I가 바꾸는 것: 막대 면을 걷어 바탕과 같게, 「위 이름」 성격의 부제만 제목 위 작은 줄로(자간 .08em), 닫기 ✕ = 바늘. "
                 "새 글은 없다 — 부제가 개수 · 설명이면 앱처럼 아래에 둔다. 제목 굵기 · 크기 · 오른쪽 동작 · 저장 상태는 앱 그대로.",
                 tag="i", press=f"앞 칸 · 오른쪽 아이콘은 앱과 같은 48dp 원 단추(면 없음은 앱도 같음). 막대 면을 걷어도 누르는 것은 그림뿐이라 바뀌는 것 없음 → <b>보임</b>.")


def p_buttons():
    def b(dark):
        g = (cmp("시트 「취소 | 만들기」(48dp · 칸 나눔)", f'<div class="vi-p-rowx" style="flex-wrap:nowrap">{ab("취소", "line wd")}{ab("만들기", "fill wd")}</div>',
                 f'<div class="vi-p-rowx" style="flex-wrap:nowrap">{hx("취소", cls="wd")}{hx("만들기", "pr", cls="wd")}</div>', "NewDocSheet.kt:324–327")
             + cmp("확인 창 — 되돌릴 수 없음", f'<div class="vi-p-rowx" style="justify-content:flex-end">{ab("취소", "text")}{ab("영구 삭제", "text dg")}</div>',
                   f'<div class="vi-p-rowx" style="justify-content:flex-end">{hx("취소")}{hx("영구 삭제", "dg")}</div>', "Common.kt:91–97 · 앱 40dp 글 단추")
             + cmp("확인 창 — 되돌릴 수 있음(inkButton)", f'<div class="vi-p-rowx" style="justify-content:flex-end">{ab("취소", "text")}{ab("기밀로 숨기기", "fill")}</div>',
                   f'<div class="vi-p-rowx" style="justify-content:flex-end">{hx("취소")}{hx("기밀로 숨기기", "pr")}</div>', "ProjectSettings.kt:186–195")
             + cmp("떠 있는 단추", f'<div class="vi-p-rowx"><span class="vi-p-afab ink">{sl()}{si("add", 19)}새 프로젝트</span><span class="vi-p-afab cv">{sl()}{si("add", 19)}</span></div>',
                   f'<div class="vi-p-rowx">{hx("새 프로젝트", "pr", "add", cls="vfab", isize=19)}{hx("", "pr", "add", cls="vfab sq", attrs="aria-label=새&nbsp;문서", isize=19)}</div>',
                   "LibraryShelf.kt:415–427 · Components.kt:160–176"))
        st = '<div class="vi-p-case" style="margin-top:14px">I 상태</div>' + grid(
            ["보조 「취소」", "주 「만들기」", "위험 「영구 삭제」", "떠 있는 「+」"], [
                ("기본", [hx("취소"), hx("만들기", "pr"), hx("영구 삭제", "dg"), hx("", "pr", "add", cls="vfab sq", isize=19)]),
                ("눌림", [hx("취소", st="is-pr"), hx("만들기", "pr", st="is-pr"), hx("영구 삭제", "dg", st="is-pr"), hx("", "pr", "add", st="is-pr", cls="vfab sq", isize=19)]),
                ("포커스", [hx("취소", st="is-fo"), hx("만들기", "pr", st="is-fo"), hx("영구 삭제", "dg", st="is-fo"), hx("", "pr", "add", st="is-fo", cls="vfab sq", isize=19)]),
                ("끔", [NA(), hx("만들기", "dis"), NA(), NA()]),
                ("불러오는 중", [NA(), NA(), NA(), NA()]),
            ])
        return g + st
    rows = [
        ("I 모양", "양 끝 뾰족한 육각 — 끝 가로 14dp(떠 있는 단추 18dp) · 위아래 변 곧게 · 안쪽 마름모 점 없음", "11 · 14", "앱 모서리 999 · 16 · 18dp를 대신함", "새 — GenericShape(코드)"),
        ("I 테 · 면", "테 1dp만, 칠하지 않음. 안쪽 = 놓인 면 색(바탕 · 시트 surface · 확인 창 surfaceContainer) — 떠 있는 단추도 뒤가 비치지 않게", "1",
         f"주 = onSurface {code2('t1')}(바탕 대비 {crs('t1')}) · 보조 = onSurfaceVariant {code2('t2')}({crs('t2')}) · 위험 = error {code2('err')}({crs('err')})", "새"),
        ("I 글", "labelLarge 14sp · 자간 .1sp — 주 · 위험 700 · 보조 600(앱 SemiBold 그대로)", "11", "주 · 보조 onSurface · 위험 error", "Theme.kt:164"),
        ("높이", "48dp(시트 · 확인 창) · 떠 있는 단추 56dp. 확인 창은 앱 40dp 글 단추를 48dp 알약으로(그림 커짐, 자리 · 순서 같음)", f"{px(48)} · {px(56)}", "—", "NewDocSheet.kt:325–326 · Common.kt:91–97"),
        ("자리 · 순서", "앱 그대로 — 시트 = 취소 왼쪽 | 만들기 오른쪽(칸 나눔 10dp) · 확인 창 = 오른쪽 맞춤 취소 · 확인(8dp)", "7.9 · 6.3", "—", "NewDocSheet.kt:324 · M3 AlertDialog"),
        ("눌림 · 포커스", "안쪽에 글자색 10% 덮개 · 150ms 표준", "—", "cubic-bezier(.2,0,0,1)", "CvMotion.Short"),
        ("끔", "테 = 글자색 12% · 글 38%", "—", "M3 disabled", "NewDocSheet.kt:234 canCreate"),
    ]
    return plate("② 단추 — 테만 있는 육각 알약 (앱 Button · OutlinedButton · TextButton · InkFab · CvFab)", b, rows,
                 "주 단추도 칠하지 않는다. 주 · 보조는 테 색(1단 글 / 2단 글)과 글 굵기(700 / 600)로 가른다. outline 테 단계는 대비 3:1 미달이라 쓰지 않는다(조정자 결정). 위험은 앱처럼 error 글, 테도 error. "
                 "떠 있는 단추 둘(먹 채움 InkFab · 흰 종이 CvFab)은 둘 다 주 알약이 된다 — 앱의 「먹 = 서재 주 동작, 종이 = 그 밖」 구분은 사라짐(정해 주실 것).",
                 tag="i", w=1060, press=(f"주 · 위험 = 테 대비 {crs('t1')} / {crs('err')} + 글 700 → <b>보임</b>. 보조 = 테 2단 글 {crs('t2')} + 글 600 → <b>보임</b>(3:1 넘음). "
                                  f"주 · 보조 차이는 테 밝기와 글 굵기 둘로 남. "
                                  "떠 있는 단추는 칠한 면이 빠져 앱보다 가볍게 보인다 → <b>주의</b>(목록 위에서는 테와 놓인 면만으로 구분)."))


def p_iconbtn():
    def b(dark):
        s = NA("—")
        send = lambda st="", off=False: f'<span class="vi-p-send{" off" if off else ""} {st}">{sl()}{si("send_f", 19)}</span>'
        return grid(["더 보기 ⋮", "즐겨찾기(금)", "닫기 — 앱 ✕", "닫기 — I 바늘", "보내기(보라 원)"], [
            ("기본", [ib("more", label="메뉴", cls="t2"), ib("star_o", label="즐겨찾기에 추가", cls="gd"), ib("close", label="닫기"), ib("needle", label="닫기"), send()]),
            ("눌림", [ib("more", "is-pr", cls="t2"), ib("star_o", "is-pr", cls="gd"), ib("close", "is-pr"), ib("needle", "is-pr"), send("is-pr")]),
            ("켬", [s, ib("star_f", label="즐겨찾기 해제", cls="gd"), s, s, s]),
            ("포커스", [ib("more", "is-fo", cls="t2"), ib("star_o", "is-fo", cls="gd"), ib("close", "is-fo"), ib("needle", "is-fo"), send("is-fo")]),
            ("끔", [ib("more", "is-off", cls="t2"), NA(), NA(), NA(), send(off=True)]),
        ])
    rows = [
        ("누르는 칸 · 그림", "48dp 원 · 24dp", f"{px(48)} · {px(24)}", "둘레 글자색", "M3 IconButton"),
        ("I 닫기", "Close(✕) → 바늘 ✕(두 바늘 + 가운데 작은 별빛) — 같은 24dp 칸, 같은 이름(「닫기」 · 「검색어 삭제」)", px(24), "onSurface", "Components.kt:95 · 282"),
        ("즐겨찾기", "빈 별 · 찬 별 모두 앱 금", "—", f"mark {code2('mark')}", "Library.kt:461–464 · LibraryLists.kt:168"),
        ("보내기", "FilledIconButton 48dp 원 · 끔 = surfaceContainer + 2단 글", px(48), f"accent 면 + onAccent(대비 {cr(DARK['onacc'], DARK['acc']):.1f} / {cr(LIGHT['onacc'], LIGHT['acc']):.1f})", "Composer.kt:81 · 215–224"),
        ("끔", "0.38", "—", "—", "M3"),
    ]
    return plate("③ 아이콘 단추 — 앱 IconButton · FilledIconButton (닫기만 바늘 ✕)", b, rows, "", tag="i", w=760)


def p_chips():
    def b(dark):
        def chip(lbl, icon=None, on=False, st="", app=False, live=True):
            i = si(icon, 14.2) if icon else ""
            c = " ".join(x for x in ("vi-p-chip", "ic" if icon else "", "on" if on else "", st, "app" if app else "") if x)
            return f'<button class="vi-p-tap"{" data-vi-chip" if live else ""}><span class="{c}">{sl()}{i}{lbl}</span></button>'
        row = lambda app: ('<div class="vi-p-chips"' + ("" if app else " data-vi-chips") + '>' + chip("전체 12", on=True, app=app, live=not app)
                           + chip("인물 4", "person", app=app, live=not app) + chip("국가 2", "flag", app=app, live=not app)
                           + chip("세력 1", "shield", app=app, live=not app) + '</div>')
        kinds = ("장", "인물", "국가", "세력", "장소", "용어", "사건")
        kapp = '<div class="vi-p-kapp">' + "".join(f'<span class="{"on" if i == 0 else ""}">{t}</span>' for i, t in enumerate(kinds)) + '</div>'
        ki = '<div class="vi-p-kind" data-vi-seg>' + "".join(f'<button class="{"on" if i == 0 else ""}">{sl()}{t}</button>' for i, t in enumerate(kinds)) + '</div>'
        segs = ("얇게", "보통", "굵게")
        sapp = '<div class="vi-p-kapp vsg">' + "".join(f'<span class="{"on" if i == 1 else ""}">{t}</span>' for i, t in enumerate(segs)) + '</div>'
        si_ = '<div class="vi-p-kind vsg" data-vi-seg>' + "".join(f'<button class="{"on" if i == 1 else ""}">{sl()}{t}</button>' for i, t in enumerate(segs)) + '</div>'
        soff = '<div class="vi-p-kind vsg off">' + "".join(f'<button class="{"on" if i == 1 else ""}">{t}</button>' for i, t in enumerate(("강하게", "적당히", "약하게"))) + '</div>'
        sts = ('<div class="vi-p-case">I 칩 상태</div><div class="vi-p-rowx" style="gap:8px">'
               + sw(chip("인물 4", "person", live=False), "기본") + sw(chip("인물 4", "person", True, live=False), "고름")
               + sw(chip("인물 4", "person", st="is-pr", live=False), "눌림") + sw(chip("인물 4", "person", st="is-fo", live=False), "포커스") + sw(NA(), "끔") + '</div>')
        return ('<div class="vi-p-stack" style="gap:0">'
                + cmp("위키 분류 칩(눌러 보기 — I 줄)", row(True), row(False), "WikiListScreen.kt:123–139")
                + sts
                + cmp("새 문서 종류 칸(눌러 보기)", kapp, ki, "NewDocSheet.kt:363–389")
                + cmp("고르기 막대(눌러 보기) · 아래 = 끔", sapp, si_ + '<div style="height:6px"></div>' + soff, "Segmented.kt:39–85")
                + '</div>')
    rows = [
        ("분류 칩", "32dp · 좌우 16dp(그림 있으면 8) · 그림 18dp · 사이 6dp · labelLarge 14sp", "25.3(누르는 자리 = M3 칩 최소 48dp 터치 → 38) · 12.6 · 14.2 · 4.7", f"테 hairline {code2('hl')}", "WikiListScreen.kt:124–138"),
        ("I 칩 모양 · 글", "모서리 8dp → 0 · 글 안 고름 500 / 고름 700(굵기로도 고름을 알림)", "—", "—", "새"),
        ("칩 고름", "앱 그대로 — subtleContainer 면 + subtle 1dp 테 + subtle 글", "1",
         f"면 {code2('subc')} · 글 {code2('sub')}(면 대비 {cr(DARK['sub'], DARK['subc']):.1f} / {cr(LIGHT['sub'], LIGHT['subc']):.1f})", "AccentColors.kt:41–61"),
        ("I 종류 칸", "홈 면(surfaceContainer · 999dp)을 걷고 바깥 1dp 괘선 틀 · 칸 40dp · 고른 칸 = 글 700 + 아래 2dp 밑줄 · 안 고름 500", "31.6(주의 — 앱 값) · 1.6",
         f"틀 hairline {code2('hl')} · 밑줄 onSurface {code2('t1')}({crs('t1')}) · 안 고름 글 {code2('t2')}", "NewDocSheet.kt:366–388"),
        ("I 고르기 막대", "같은 규칙 · 칸 42dp(앱 홈 3dp 포함 48dp) · 고른 칸 그림자 · 면 없음", "33.2(주의 — 앱 값, 홈 포함 48dp = 38)", "보라 없음(앱 그대로)", "Segmented.kt:50–82"),
        ("바뀜", "밑줄 폭 150ms 표준 · 글 굵기 즉시", "—", "—", "CvMotion.Short"),
        ("끔", "통째로 .38", "—", "—", "Segmented.kt:52"),
    ]
    return plate("④ 칩 · 종류 칸 · 고르기 막대 — 앱 FilterChip · KindCapsule · CvSegmented", b, rows,
                 "칩 고름은 앱 라일락 그대로(상태 색), 모서리만 0. 종류 칸 · 고르기 막대는 앱도 색 없이 「흰 면 + 테」로 고름을 보이므로, I는 그 면을 밑줄 + 굵기로 바꾼다.",
                 tag="i", press=(f"종류 칸 · 고르기 막대: 홈 면이 빠져도 바깥 괘선 틀이 「한 묶음의 칸」을 보이고, 고름은 밑줄 {crs('t1')} + 700으로 앱(밝게 고른 칸 테 {crs('ol', 'sfc')})보다 또렷 → <b>보임</b>. "
                                  f"다만 틀 hairline은 {crs('hl')}로 장식선 수준 → 안 고른 칸이 「누를 수 있는 칸」으로 읽히는지는 <b>주의</b>(탭 줄 관례에 기댐)."))


def p_lists():
    def b(dark):
        lr = lambda st="": (f'<div class="vi-p-lr {st}">{sl()}{si("eye", 19)}<span class="tx"><b>화면 효과</b><i>어둡게만 · 큰 연출 켬</i></span>{si("chevr", 19)}</div>')
        stg = lambda app, cls="", icon="share", t="파일로 내보내기", s="": (
            f'<div class="vi-p-st{" app" if app else ""} {cls}">{sl()}<span class="bx">{si(icon, 14.2)}</span><span class="tx"><b>{t}</b>{f"<i>{s}</i>" if s else ""}</span>{si("chev", 14.2)}</div>')
        prow = lambda app: (f'<div class="vi-p-prow">{cover("은", app)}<span class="tx"><b>은빛 궁전의 밤</b><i>왕궁 연회 다음 날의 추리극</i><s>오늘 9:41</s></span>'
                            f'{ib("star_f", label="즐겨찾기 해제", cls="gd")}</div>')
        ar = lambda app, lft=False: (f'<div class="vi-p-ar {"app" if app else "i"}{" lft" if lft else ""}"><span class="gp">{si("drag", 15.8)}</span>{cover("은", app, sm=True)}'
                                     f'<span class="tx"><b>은빛 궁전의 밤</b><i>왕궁 연회 다음 날의 추리극 · 오늘 9:41</i></span>{ib("more", cls="t2")}</div>')
        card = lambda c: f'<div class="vi-p-card {c}"><b>사건</b><p>날짜를 적으면 연표에 차례로 놓여요.</p></div>'
        eh = lambda c="": (f'<div class="vi-p-ehero {c}"><b>이어 쓸 프로젝트가 없어요</b><p>「새 프로젝트」를 시작하거나 「보관」에서 되돌려요.</p></div>')
        return ('<div class="vi-p-stack" style="gap:0">'
                + cmp("묶음 머리", '<div class="vi-p-secl">화면</div>', gh("화면"), "Components.kt:238–243")
                + '<div class="vi-p-case">목록 줄(ListRow) — 앱 그대로 · 기본 · 눌림 · 포커스</div>' + lr() + lr("is-pr") + lr("is-fo")
                + cmp("설정 줄 — 그림 칸 면", stg(True), stg(False), "ProjectSettings.kt:245–248")
                + '<div class="vi-p-case">I 설정 줄 — 위험 · 끔(읽기 전용)</div>'
                + stg(False, "dg", "delete_f", "영구 삭제", "되돌릴 수 없어요") + stg(False, "off", "category", "분류", "추가 · 이름 · 아이콘")
                + cmp("프로젝트 줄 — 표지 액자", prow(True), prow(False), "LibraryLists.kt:103–129 · LibraryShelf.kt:164–186")
                + cmp("카드", card("app"), card("i"), "Components.kt:250–265")
                + cmp("사무소 정리 줄 · 들림(끄는 중)", ar(True) + '<div style="height:6px"></div>' + ar(True, True),
                      ar(False) + '<div style="height:6px"></div>' + ar(False, True), "HomeArrange.kt:314–333")
                + cmp("빈 이어 쓰기 칸", eh(), eh("i"), "LibraryShelf.kt:400–411")
                + '</div>')
    rows = [
        ("I 묶음 머리", "위 괘선 1dp(좌우 16dp 들임) · ◆ 5dp · 글은 앱 그대로 labelLarge 14sp 600 · 자간 .1sp · 위 20 아래 6dp(앱 여백 그대로)", "11 · 4 · 15.8 / 4.7",
         f"괘선 {code2('hl')} · ◆ meta {code2('t3')} · 글 {code2('t2')}({crs('t2')})", "Components.kt:238–243(labelLarge 14sp 600)"),
        ("목록 줄", "56dp · 좌우 16 위아래 10 · 사이 14 · 그림 24dp · 제목 titleMedium 16sp 600 · 보조 bodyMedium 14sp — 앱 그대로", f"{px(56)} · 12.6 · 7.9 · 11", "그림 onSurfaceVariant", "Components.kt:203–234"),
        ("I 설정 줄", "36dp 그림 칸의 면(surfaceContainerHigh · 10dp)을 걷음 — 그림 18dp는 같은 자리 · 줄 사이 hairline은 앱 그대로", "28.4 · 14.2",
         "위험 = error · 끔 = onSurfaceVariant", "ProjectSettings.kt:224–256"),
        ("I 표지 액자", "금 머리카락 액자(markLine 1dp · 6dp · 그림자 1dp) → hairline 1dp · 모서리 0 · 그림자 없음(앱 색 바꿈)", "1",
         f"앱 markLine <code>#A08F7C</code> → hairline {code2('hl')}", "LibraryShelf.kt:168–174"),
        ("I 카드", "면 · 테 · 그림자 · 16dp를 걷고 위아래 괘선 사이 줄로(안쪽 16dp · 누르는 자리 그대로). 카드가 이어지면 괘선 하나를 함께 씀", "12.6",
         f"괘선 {code2('hl')}", "Components.kt:250–265"),
        ("I 정리 줄", "면 · 테 · 14dp를 걷고 아래 괘선 · 들림 = 놓인 면 + 1.5dp onSurface 테(그림자 6dp 없음)", "56 · 1.2", f"들림 테 {code2('t1')}", "HomeArrange.kt:317–321"),
        ("I 빈 이어 쓰기 칸", "hairline 테 · 18dp → 위아래 괘선", "—", "—", "LibraryShelf.kt:402–405"),
        ("눌림 · 포커스", "글자색 10% 덮개(줄 전체)", "—", "—", "M3 clickable"),
        ("불러오는 중", "목록 줄 자체엔 없음 — 화면이 진행 원(⑩)", "—", "—", "NodesScreen.kt:470"),
    ]
    return plate("⑤ 목록 · 묶음 머리 · 카드 — 앱 SectionLabel · ListRow · SettingRow · ProjectRow · CvCard · 정리 줄", b, rows,
                 "I의 중심: 면 · 테 · 그림자를 걷고 괘선 사이 줄로, 위계는 ◆ 묶음 머리(작고 자간 넓게) — 줄 제목(16sp 600) — 보조(14sp) 세 단으로. 줄 사이 hairline은 앱에 있던 곳에만(새로 긋지 않음).",
                 tag="i", press=("목록 · 설정 줄은 앱도 면이 없고 끝 ›가 있어 그대로 → <b>보임</b>. 카드 · 빈 이어 쓰기 칸 · 정리 줄은 면이 빠져 「한 덩어리로 누르는 곳」 신호가 "
                                 "괘선 둘과 굵은 명조 제목뿐 → <b>주의</b>(누르면 줄 전체 덮개가 뜨지만 누르기 전엔 덜 보임). 정리 줄은 손잡이 ⠿와 ⋮가 남아 끌기 · 메뉴는 보임."))


def p_fields():
    def b(dark):
        def f(app, cls, inner):
            return f'<div class="vi-p-in{" app" if app else ""} {cls}">{inner}</div>'
        return ('<div class="vi-p-stack" style="gap:0">'
                + cmp("새 문서 「이름」 포커스 = 앱 보라(accentTextFieldColors)", f(True, "fa", '<span class="lb">이름</span><span class="cur"></span><span class="ph0">인물 이름</span>'),
                      f(False, "fa", '<span class="lb">이름</span><span class="cur"></span><span class="ph0">인물 이름</span>'), "NewDocSheet.kt:276–286")
                + cmp("찾기 칸 — 글 있음(✕ = 검색어 삭제)", f'<div class="vi-p-sf app">{si("search", 19)}<span class="vl">엘레나<span class="cur"></span></span>{ib("close", label="검색어 삭제")}</div>',
                      f'<div class="vi-p-sf">{si("search", 19)}<span class="vl">엘레나<span class="cur"></span></span>{ib("needle", label="검색어 삭제")}</div>', "Components.kt:269–293")
                + '<div class="vi-p-case">I 입력칸 상태</div>'
                + f(False, "fp", '<span class="lb">제목</span>은빛 궁전의 밤<span class="cur"></span>') + '<p class="vi-p-help">포커스 = M3 기본 먹(새 프로젝트 시트 · Library.kt:509–515)</p>'
                + '<div style="height:10px"></div>' + f(False, "empty", '<span class="lb">한 줄 소개 (나중에 써도 돼요)</span>')
                + '<div style="height:14px"></div>' + f(False, "", '<span class="lb">한 줄 설명 (선택)</span>견습 항해사')
                + '<div style="height:14px"></div>' + f(False, "mono er fp", '<span class="lb">헥스</span>#C4B8F<span class="cur"></span>')
                + '<p class="vi-p-help err">0–9 · A–F 여섯 자리로 적어 주세요. 그 전까지는 앞 색 그대로예요.</p>'
                + '<div style="height:10px"></div>' + f'<div class="vi-p-sf">{si("search", 19)}<span>이름 · 본문 검색</span></div>'
                + '</div>')
    rows = [
        ("OutlinedTextField", "56dp · 테 1dp(포커스 2dp) · 글 bodyLarge 16sp · 자간 .5sp · 라벨 bodySmall 12sp", f"{px(56)} · 1 / 1.6 · 12.6 · 9.5", f"테 outline {code2('ol')}({crs('ol')})", "M3 · NewDocSheet.kt:276"),
        ("I 모서리", "입력칸 extraSmall 4dp → 0 · 헥스 칸 12dp → 0 · 찾기 칸 999dp → 0. 면 · 테 · 색은 앱 그대로(입력칸 면 없음, 찾기 칸 surfaceContainer)", "0",
         f"찾기 칸 면 {code2('sfc')}", "Theme.kt:213 · ColorPicker.kt:505 · Components.kt:284"),
        ("포커스 색", "새 문서 · 위키 = accent · 새 프로젝트 · 헥스 = primary(먹) · 찾기 칸 = 커서만 primary", "—", f"보라 {code2('acc')} · 먹 {code2('pr')}", "NewDocSheet.kt:110–120 · Library.kt:509 · ColorPicker.kt:506"),
        ("오류", "테 · 라벨 error + 아래 bodySmall 안내(화면 읽기 polite)", "9.5", f"error {code2('err')}({crs('err')})", "ColorPicker.kt:500 · 518–524"),
        ("I 찾기 칸 ✕", "검색어 삭제 = 바늘 ✕(같은 48dp 칸)", "38", "—", "Components.kt:282"),
        ("끔 · 불러오는 중", "앱 입력칸에 없음", "—", "—", "—"),
    ]
    return plate("⑥ 입력칸 · 찾기 칸 — 앱 OutlinedTextField · SearchField (모서리만)", b, rows,
                 "입력은 앱이 이미 「테만」이라 I는 모서리만 0으로 맞춘다. 칸 면(surfaceContainer)은 찾기 칸에만 — 앱 그대로.", tag="i",
                 press=f"입력칸 테 outline {crs('ol')} — 밝게 {cr(LIGHT['ol'], LIGHT['bg']):.1f}:1은 앱 값 그대로 <b>주의</b>(라벨 · 자리표시가 함께 있어 칸임은 읽힘). 찾기 칸은 면이 그대로라 <b>보임</b>.", w=720)


def p_controls():
    def b(dark):
        swr = lambda on, lbl, sub, st="": (f'<div class="vi-p-srow" data-vi-tg>{sl()}<span class="tx"><b>{lbl}</b><i>{sub}</i></span>'
                                           f'<span class="vi-p-swc {"on" if on else ""} {st}"></span></div>')
        chk = lambda on: (f'<div class="vi-p-rowx" style="gap:3px" data-vi-tg><span class="vi-p-ctl"><span class="vi-p-chk {"on" if on else ""}">{CHK}</span></span>'
                          '<span style="font-size:12.6px">~경</span></div>')
        rr = lambda on, t, s, h, app=False: (f'<div class="vi-p-rr{" app" if app else ""}{" on" if on else ""}" data-vi-r>{sl()}<span class="vi-p-rad{" on" if on else ""}"></span>'
                                             f'<span class="tx"><b>{t}</b><span>{s}</span><s>{h}</s></span></div>')
        rad = lambda on, acc=False: f'<span class="vi-p-ctl"><span class="vi-p-rad{" acc" if acc else ""}{" on" if on else ""}"></span></span>'
        return ('<div class="vi-p-stack" style="gap:0">'
                + '<div class="vi-p-case">스위치 줄(눌러 보기, 앱 그대로) — 켬 · 끔</div>'
                + swr(True, "큰 연출", "봉인 · 모래시계 · 금 리본 · 액체 은") + swr(False, "자동 해상도 조절", "끊기거나 뜨거워지면 해상도를 낮춤")
                + '<div class="vi-p-rowx" style="gap:12px;padding:4px 12.6px">' + sw('<span class="vi-p-swc on is-pr"></span>', "켬 눌림")
                + sw('<span class="vi-p-swc is-pr"></span>', "끔 눌림") + sw('<span class="vi-p-swc on off"></span>', "끔 · 켬") + sw('<span class="vi-p-swc off"></span>', "끔 · 끔") + '</div>'
                + '<div class="vi-p-case">체크 「~경」(눌러 보기) — 앱 보라</div><div class="vi-p-rowx" style="gap:18px">' + chk(True) + chk(False) + '</div>'
                + '<div class="vi-p-case">라디오 — 설정 = 먹 · 위키 분류 = 보라</div><div class="vi-p-rowx" style="gap:6px">'
                + sw(rad(True), "먹 고름") + sw(rad(False), "안 고름") + sw(rad(True, True), "보라 고름") + '</div>'
                + cmp("라디오 줄 — 안 고른 줄 면 · 모서리(I 줄 눌러 보기)",
                      rr(True, "어둡게만", "흐림 없이 뒤 화면을 어둡게 해요", "처음 값 · 가장 가벼워요", True) + rr(False, "배경 블러", "뒤 화면만 흐리게, 앞 면은 종이 그대로", "글자가 늘 또렷해요", True),
                      '<div data-vi-rg>' + rr(True, "어둡게만", "흐림 없이 뒤 화면을 어둡게 해요", "처음 값 · 가장 가벼워요")
                      + rr(False, "배경 블러", "뒤 화면만 흐리게, 앞 면은 종이 그대로", "글자가 늘 또렷해요") + '</div>', "EffectsContent.kt:226–247")
                + '</div>')
    rows = [
        ("스위치", "M3 기본 52×32dp · 손잡이 16 / 24 / 28dp(끔 · 켬 · 눌림) — 앱 그대로", "41×25.3(누르는 자리 = 줄 전체 · 38 이상)", "켬 = primary 홈 + onPrimary 손잡이 · 끔 = 테 outline", "EffectsContent.kt:295 · ProjectSettings.kt:286"),
        ("체크", "18dp · 2dp 테 · 누르는 줄 48dp — 앱 그대로", "14.2(누르는 자리 = 줄 48dp → 38)", f"켬 = accent {code2('acc')}", "Events.kt:132–142"),
        ("라디오", "20dp · 2dp 고리 · 안 점 10dp — 앱 그대로", "15.8(누르는 자리 = M3 48dp → 38 · 줄 전체)", "설정 = primary · 위키 분류 = accent", "EffectsContent.kt:240 · wiki Dialogs.kt"),
        ("I 라디오 줄", "모서리 14dp → 0 · 안 고른 줄 surface 면 → 없음 · 고른 줄 = 앱 그대로(accentContainer + accent 2dp)", "1.6",
         f"고름 면 {code2('accc')}", "EffectsContent.kt:229–237"),
        ("스위치 줄", "56dp · 좌우 16 · 줄 전체 누름 · 제목 titleMedium · 보조 bodySmall", "44.2", "—", "EffectsContent.kt:280–297"),
        ("바뀜", "M3 기본 움직임(약 150ms)", "—", "—", "M3"),
    ]
    return plate("⑦ 스위치 · 체크 · 라디오 · 라디오 줄 — 앱 Switch · Checkbox · RadioButton · RadioRow", b, rows,
                 "켜고 끄는 부품은 모양 자체가 「누르는 것」이라 앱 그대로 둔다. 라디오 줄만 안 고른 줄의 면과 둥근 모서리를 걷는다.",
                 tag="i", press="라디오 줄: 안 고른 줄은 면이 없어도 앞 라디오 고리(○)가 남아 → <b>보임</b>. 스위치 · 체크는 앱 그대로.", w=720)


def p_numbers():
    def b(dark):
        app_head = (f'<div class="vi-p-big">서재</div><div class="vi-p-meta" style="font-size:9.5px">진행 중 4 · 보관 2</div>')
        i_head = (f'<div class="vi-p-big">서재</div><div class="vi-p-rowx" style="gap:0;margin-top:3px"><span class="vi-p-cnt"><span class="vi-p-num">4</span>진행 중</span>'
                  f'<span class="vi-p-cnt"><span class="vi-p-num">2</span>보관</span></div>')
        pdoc = lambda i: ('<div class="vi-p-band" style="width:100%;padding:4px 0">'
                          f'<div class="vi-p-plab{" i" if i else ""}">장</div>'
                          f'<div class="vi-p-pdoc{" i" if i else ""}"><span class="n">1</span>연회 다음 날</div>'
                          f'<div class="vi-p-pdoc on{" i" if i else ""}"><span class="n">2</span>동쪽 회랑의 편지<span class="vi-p-orb"></span></div></div>')
        return ('<div class="vi-p-stack" style="gap:0">'
                + cmp("화면 머리 셈(서재)", app_head, i_head, "LibraryShelf.kt:103–113")
                + cmp("패널 장 번호 · 묶음 이름", pdoc(False), pdoc(True), "ProjectPanel.kt:334–388")
                + '<div class="vi-p-case">I 숫자 상태 — 0 · 두 자리 · 바뀜(값이 바뀌는 순간 투명도 150, 앱 그대로)</div><div class="vi-p-rowx" style="gap:16px">'
                + '<span class="vi-p-cnt"><span class="vi-p-num">0</span>보관</span><span class="vi-p-cnt"><span class="vi-p-num">12</span>진행 중</span>'
                + '<span class="vi-p-cnt"><span class="vi-p-num">108</span>진행 중</span></div>'
                + '</div>')
    rows = [
        ("I 셈 숫자", "명조 400 · 28sp · 줄 32 · 자간 0 · 고정폭 숫자(tnum) · 숫자 뒤 이름 12sp(2단 글)", "22 · 9.5", f"1단 글 {code2('t1')}({crs('t1')})", "새 — MetaText(12sp meta) 자리"),
        ("쓰는 곳", "앱에 이미 있는 수만: 서재 「진행 중 N · 보관 M」 · 패널 장 번호. 위 막대 부제 「즐겨찾기한 프로젝트 2」 · 패널 끝 개수는 글 그대로", "—", "—", "LibraryShelf.kt:112 · ProjectPanel.kt:361–367"),
        ("I 장 번호(패널)", "명조 SemiBold 12sp 금 → 명조 400 16sp 띠 글색(앱 색 바꿈) · 칸 26dp 그대로", "12.6 · 20.5", f"앱 markOnBand {code2('markb')} → onBand {code2('onband')}", "ProjectPanel.kt:361–367"),
        ("I 패널 묶음 이름", "labelMedium 500 · 자간 .5sp → 600 · 자간 .08em + ◆(subtleOnBand)", "9.5 · 4", f"subtleOnBand {code2('subb')}", "ProjectPanel.kt:335–336"),
        ("0 · 비어 있음", "앱은 둘 다 0이면 셈 줄을 숨김(그대로)", "—", "—", "LibraryShelf.kt:112"),
    ]
    return plate("⑧ 큰 가는 숫자 · 셈 — 앱 MetaText · PanelDoc 번호 (I 새 활자)", b, rows,
                 "게임 7곳의 「큰 가는 세리프 숫자」를 앱에 이미 있는 셈에만. 굵은 명조 제목(700) 옆의 가는 숫자(400)가 위계를 만든다. 숫자 글꼴은 정해 주실 것(토큰 구역에 실버니아 숫자와 나란히).",
                 tag="i", press="셈 숫자는 누르는 것이 아님(앱도 글). 패널 장 줄은 앱 그대로 줄 전체가 눌림 → <b>바뀜 없음</b>.", w=720)


def p_toast():
    def b(dark):
        u = ab("되돌리기", "text acc")
        sn = lambda cls, t, act="": (f'<div class="vi-p-snk {cls}"{" data-vi-draw" if cls == "i" else ""}>' + (rule("t") + rule("b") + '<i class="dm t"></i><i class="dm b"></i>' if cls == "i" else "") + f'<b{" class=vi-p-fade" if cls == "i" else ""}>{t}</b>{act}</div>')
        return ('<div class="vi-p-stack vi-p-tst" style="gap:0">'
                + cmp("글만", sn("app", "파일로 내보냈어요"), sn("i", "파일로 내보냈어요"))
                + cmp("동작 포함 — 되돌리기 = 앱 보라 글 단추", sn("app", "「은빛 궁전의 밤」을 보관했어요", u), sn("i", "「은빛 궁전의 밤」을 보관했어요", u), "Library.kt:192")
                + cmp("긴 글", sn("app", "내보내지 못했어요. 다른 곳에 저장해 보세요."), sn("i", "내보내지 못했어요. 다른 곳에 저장해 보세요."), "Library.kt:185")
                + '</div>')
    rows = [
        ("I 면", "surfaceContainer · 14dp → 놓인 면(바탕) · 모서리 0 — 칸 면은 입력 · 찾기 · 시트에만", "0", f"앱 {code2('sfc')} → {code2('bg')}", "Common.kt:60 · 65"),
        ("I 괘선 · ◆", "위 · 아래 1dp, 알림 폭 전체 · 괘선 가운데 ◆ 5dp(4px) 3단 글색(게임 Connecting · 화면 모듈과 같음)", "1 · 4", f"hairline {code2('hl')} · ◆ meta {code2('t3')}", "새"),
        ("글", "bodyMedium 14sp · 줄 20 · 두 줄까지(앱 그대로)", "11", "onSurface", "Common.kt:61 · M3 Snackbar"),
        ("되돌리기", "글 단추 · 오른쪽 끝(앱 자리)", "11", f"accent {code2('acc')}({crs('acc')})", "Common.kt:62 · Library.kt:192"),
        ("높이 · 자리", "48dp 이상 · 아래 12dp 띄움", f"{px(48)} · 9.5", "—", "M3 Snackbar"),
        ("I 나타남(새 움직임)", "괘선 둘이 가운데에서 양쪽으로 300ms 표준 → 글 · ◆ 투명도 150(150 늦게)", "—", "동작 줄이기 = 앱에서는 투명도 150만(시안 페이지는 즉시)", "새 · CvMotion.Medium"),
        ("머묾 · 사라짐", "짧게 4초 · 되돌리기 있으면 길게 10초 · 투명도 150", "—", "—", "M3 · Library.kt:192 Long"),
    ]
    tools = '<div style="margin-bottom:6px"><button class="vi-p-replay" data-vi-replay>괘선 그어짐 다시 보기</button></div>'
    return plate("⑨ 알림 — 괘선 알림 (앱 CvSnackbarHost)", b, rows,
                 "게임 토스트 · 「Connecting」 · 근접 안내 · 조사 프롬프트(4곳)의 괘선 두 줄. 면 · 둥근 모서리를 걷고 위아래 괘선으로 범위를 가른다. 글 · 되돌리기 자리는 앱 그대로.",
                 tag="i", tools=tools, w=720,
                 press=f"되돌리기는 보라 글({crs('acc')})로 앱과 같음 → <b>보임</b>. 알림 범위 괘선은 {crs('hl')}로 약하지만 놓인 면이 뒤 내용을 가려 글이 섞이지 않음.")


def p_misc():
    def b(dark):
        spin = ('<span class="vi-p-spin"><svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="16" fill="none" stroke="currentColor" stroke-width="3.2" '
                'stroke-linecap="round" stroke-dasharray="70 100"/></svg></span>')
        mono = lambda i: ''.join(f'<span class="vi-p-mono {k}{" i" if i else ""}">{c}</span>' for k, c in (("ps", "엘"), ("pg", "북"), ("ch", "1")))
        return ('<div class="vi-p-stack" style="gap:0">'
                + '<div class="vi-p-case">아바타(앱 그대로) — 기본 · 고름(먹 2dp) · 지금 화자(보라 바깥 고리)</div><div class="vi-p-rowx" style="gap:16px">'
                + '<span class="vi-p-av">엘</span><span class="vi-p-av on">엘</span><span class="vi-p-av spk">엘</span></div>'
                + cmp("첫 글자 표 — 인물 · 문서 · 장", f'<div class="vi-p-rowx">{mono(False)}</div>', f'<div class="vi-p-rowx">{mono(True)}</div>', "Common.kt:106–128")
                + '<div class="vi-p-case">불러오는 중(앱 그대로) · 링크 · 쓰는 중 점</div><div class="vi-p-rowx" style="gap:16px">' + spin
                + '<span style="font-size:12.6px"><span class="vi-p-link">하늬</span>와 만난 곳</span><span class="vi-p-orb"></span></div>'
                + '<div class="vi-p-case">빈 화면(앱 그대로 — 제목 + 안내, 그림 없음)</div>'
                + '<div class="vi-p-empty"><b>즐겨찾기한 프로젝트가 없어요</b><p>서재에서 표지 아래 ⋮ › 「즐겨찾기에 추가」를 누르면 여기에 모여요. 서재 책장에서도 맨 앞에 놓여요.</p></div>'
                + '</div>')
    rows = [
        ("아바타", "36dp · surfaceContainer · 1dp hairline · 고름 2dp primary · 명조 첫 글자", px(36), "고름 = 먹(보라 아님)", "Components.kt:181–198"),
        ("지금 화자", "2dp 보라 고리, 원 밖 3dp", "1.6 · 2.4", f"accent {code2('acc')}", "Portraits.kt:47–50"),
        ("I 첫 글자 표", "surfaceContainer 면을 걷고 hairline 테만 · 인물 = 원, 문서 · 장 = 모서리 0(앱 10 · 3dp)", "31.6", f"글 onSurfaceVariant {code2('t2')}", "Common.kt:109–119"),
        ("진행 원", "M3 기본 48dp · 4dp · primary · 불러오는 동안만 돎", "38", "primary", "NodesScreen.kt:470 · ImageCropDialog.kt:96"),
        ("링크", "link 글 + 밑줄(누르는 동안 linkContainer 면)", "—", f"link {code2('link')}({crs('link')})", "wiki AccentColors.kt:63–66"),
        ("쓰는 중 점", "12dp · 1.5dp markLine 테 + glow 점", "9.5", "금 테(앱 그대로)", "LibraryShelf.kt:146–157"),
        ("빈 화면", "좌우 32 · 위아래 40 · 제목 titleLarge · 글 bodyMedium · 사이 8dp", "25.3 · 31.6 · 6.3", "그림 없음", "Components.kt:297–307 · LibraryLists.kt:150–158"),
    ]
    return plate("⑩ 아바타 · 첫 글자 표 · 진행 · 링크 · 빈 화면", b, rows,
                 "그림 성격의 면(첫 글자 표)만 걷고, 상태를 알리는 것(지금 화자 고리 · 쓰는 중 점 · 링크 · 진행 원)은 앱 그대로.", tag="i", w=720,
                 press="첫 글자 표는 줄 안의 그림일 뿐 따로 누르지 않음 → <b>바뀜 없음</b>.")


def p_more():
    def b(dark):
        pick = lambda app, v=None: (f'<div class="vi-p-pick{" app" if app else ""}"><span><small>소속 (선택)</small>'
                                    f'<b class="{"v" if v else ""}">{v or "없음"}</b></span>{mi("Outlined.ArrowDropDown", 19)}</div>')
        sld = ('<div class="vi-p-sld"><div class="h">확대<i>140%</i></div><div class="tr"><span class="a" style="width:38%"></span>'
               '<span class="k"></span><span class="r"></span></div></div>')
        achip = lambda app: (f'<span class="vi-p-chip ic{" app" if app else ""}" style="color:var(--t1);border-color:var(--ol)">'
                             f'{mi("Outlined.Edit", 14.2)}기본 정보 · 인포박스</span>')
        sw = ('<div class="vi-p-swr">' + "".join(
            f'<span class="vi-p-sw36{" on" if n == 1 else ""}"><i style="background:{c}"></i>{mi("Outlined.Check", 14.2) if n == 1 else ""}</span>'
            for n, c in enumerate(("#C4B8F4", "#C2AE98", "#8FB2F2", "#BDB6CF", "#F2B8B5"))) + '</div>')
        return ('<div class="vi-p-stack">'
                + cmp("고르는 칸(▾) — 소속 · 시간 · 상위 사건", pick(True), pick(False), "NewDocSheet.kt:127–153 · Events.kt:172–197")
                + cmp("도움 칩(AssistChip)", achip(True), achip(False), "PageDetailScreen.kt:785–790")
                + '<div class="vi-p-case">밀대(앱 그대로) — 사진 자르기 「확대」<em>CropScreen.kt:341–347 · 392–406</em></div>' + sld
                + '<div class="vi-p-case">색 고르기 칩(앱 그대로) — 고른 칩 = 먹 고리 + 종이 틈 + 체크<em>ColorPicker.kt:428–455</em></div>' + sw
                + '</div>')
    rows = [
        ("고르는 칸", "Surface · 모서리 4dp · 테 1dp outline · 면 surface · 56dp 이상 · 좌우 16 위아래 8 · 라벨 labelMedium · 값 bodyLarge · ▾ 24dp", "44.2 · 3.2",
         f"테 {code2('ol')} · 라벨 · 빈 값 onSurfaceVariant", "NewDocSheet.kt:133–153"),
        ("I 고르는 칸", "모서리 4dp → 0(입력칸과 같음). 그 밖 앱 그대로", "0", "—", "—"),
        ("도움 칩", "M3 AssistChip 32dp · 모서리 8dp · 테 1dp outline · 그림 18dp", "25.3(누르는 자리 = M3 48dp → 38)", f"테 {code2('ol')}", "PageDetailScreen.kt:785"),
        ("I 도움 칩", "모서리 0(분류 칩과 같음)", "0", "—", "—"),
        ("밀대", "M3 Slider(material3 1.5 기본 — 그림은 근사) · 위 줄 labelLarge 이름 + 값", "높이 34.8 · 손잡이 3.2", "primary · 남은 길 secondaryContainer(근사)", "CropScreen.kt:392–406"),
        ("색 고르기 칩", "보이기 36dp · 누르는 자리 48dp · 고름 = 종이 틈 2dp + 먹 고리 2dp + 체크 18dp", "28.4 · 38", "체크 = 칩이 밝으면 먹 · 어두우면 흰색", "ColorPicker.kt:424–455"),
        ("세로 · 가로 나눔선", "HorizontalDivider · VerticalDivider = hairline 1dp — I 괘선과 같은 선", "1", f"hairline {code2('hl')}", "Category.kt:323 · Notes.kt:295 · Editor.kt:142"),
    ]
    return plate("⑫ 고르는 칸 · 도움 칩 · 밀대 · 색 고르기 칩 · 나눔선", b, rows,
                 "남은 기본 부품. I가 바꾸는 것은 모서리(고르는 칸 · 도움 칩 → 0)뿐 — 면 · 테는 입력과 같은 자리라 그대로 둔다.", tag="i", w=720,
                 press=f"고르는 칸은 테 {crs('ol')} + ▾ 그림으로 「고르는 곳」 → 밝게 테는 앱 값 그대로 <b>주의</b>(▾가 대신 알림). 도움 칩 · 밀대 · 색 칩은 <b>바뀜 없음</b>.")


def p_panel():
    def b(dark):
        return ('<div class="vi-p-band">'
                + '<div class="pt">은빛 궁전의 밤</div>'
                + f'<div class="vi-p-pi">{sl()}{si("dash", 17.4)}<span class="tx">개요</span></div>'
                + f'<div class="vi-p-pi on">{sl()}{si("manus", 17.4)}<span class="tx">원고</span></div>'
                + f'<div class="vi-p-pi is-pr">{sl()}{si("board", 17.4)}<span class="tx">추리 보드</span></div>'
                + f'<div class="vi-p-pi">{sl()}{si("wiki", 17.4)}<span class="tx">위키</span></div>'
                + f'<div class="vi-p-pi">{sl()}{si("star_o", 17.4)}<span class="tx">즐겨찾기</span><span class="tr">3</span></div>'
                + '<div class="vi-p-plab i">장</div>'
                + '<div class="vi-p-pdoc i"><span class="n">1</span>연회 다음 날</div>'
                + '<div class="vi-p-pdoc on i"><span class="n">2</span>동쪽 회랑의 편지<span class="vi-p-orb"></span></div>'
                + '</div>')
    rows = [
        ("띠", "반대 색(inverseSurface) — 앱 그대로", "—", f"{code2('band')} 위 {code2('onband')}", "ProjectPanel.kt:123"),
        ("머리 · 금 선", "titleLarge 명조 Bold · 48×1dp 금 선 — 앱 그대로", "38 × 1", f"markOnBand {code2('markb')}", "ProjectPanel.kt:126–131"),
        ("줄", "48dp · 좌우 10 + 14dp · 12dp · 그림 22dp · titleMedium 600(지금 700)", "38 · 17.4", f"그림 subtleOnBand {code2('subb')}", "ProjectPanel.kt:294–330"),
        ("지금 항목", "bandSelection 면 + 3dp accentOnBand 막대(위아래 10dp 띄움) · 그림 보라 — 앱 그대로", "2.4", f"{code2('bsel')} · {code2('accb')}", "ProjectPanel.kt:291–320"),
        ("I 묶음 이름 · 장 번호", "⑧ 참고 — ◆ + 자간 .08em, 장 번호 명조 400 16sp 띠 글색", "9.5 · 12.6", "—", "ProjectPanel.kt:334–367"),
    ]
    return plate("⑪ 패널 — 앱 ProjectPanel · PanelItem · PanelDoc (반대 색 띠)", b, rows,
                 "패널은 앱 그대로(반대 색 띠 · 보라 막대 지금 항목 · 금 선). I는 묶음 이름의 ◆ · 자간과 장 번호 활자만 바꾼다. 눌림(세 번째 줄) = 띠 글자색 10% 덮개.",
                 tag="i", w=640, press="줄 · 지금 항목은 앱 그대로 → <b>바뀜 없음</b>.")


# ── 휴대폰 — 메뉴 · 시트 · 확인 창 ──
def _ph(inner, dark, label, sub=""):
    return phone(f'<div class="vi-p-v{"" if dark else " lt"} vi-p-scr">{inner}</div>', dark=dark, cls="vi-p-pf", label=label, sub=sub)


def _arr_rows(n=3):
    items = [("은빛 궁전의 밤", "왕궁 연회 다음 날의 추리극 · 오늘 9:41"), ("동쪽 회랑의 편지", "12월 14일"), ("유리등 항로", "어제 23:40")][:n]
    return "".join(f'<div class="vi-p-ar i" style="margin:0 12.6px"><span class="gp">{si("drag", 15.8)}</span>{cover(t[0], sm=True)}'
                   f'<span class="tx"><b>{t}</b><i>{s}</i></span>{ib("more", cls="t2")}</div>' for t, s in items)


def ph_menu(dark):
    m = ('<div class="vi-p-menu i" style="right:12.6px;top:98px">'
         + f'<div class="vi-p-mi off">{sl()}{si("up", 19)}앞으로 옮기기</div>'
         + f'<div class="vi-p-mi">{sl()}{si("down", 19)}뒤로 옮기기</div>'
         + f'<div class="vi-p-mi is-pr">{sl()}{si("book", 19)}서재에서 보기</div>'
         + '<div class="vi-p-mhr"></div>'
         + f'<div class="vi-p-mi">{sl()}{si("star_o", 19)}즐겨찾기에서 빼기</div></div>')
    body = top("사무소 정리", sub="즐겨찾기 3개", lead="needle") + _arr_rows() + '<div class="vi-p-dim" style="background:none"></div>' + m
    return _ph(body, dark, f"메뉴 — 사무소 정리 줄 ⋮ · {'어둡게' if dark else '밝게'}",
               "HomeArrange.kt:343–349. 첫 줄은 「앞으로 옮기기」 끔(.38), 셋째 줄 눌림. I: 그림자 없이 outline 1dp 테 · 모서리 0 · 면 surfaceContainer(앱 그대로).")


def ph_sheet(dark):
    kinds = ("장", "인물", "국가", "세력", "장소", "용어", "사건")
    ki = '<div class="vi-p-kind">' + "".join(f'<button class="{"on" if i == 0 else ""}">{t}</button>' for i, t in enumerate(kinds)) + '</div>'
    sh = ('<div class="vi-p-sheet i" data-vi-draw><span class="hdl"></span><h4>새 문서</h4>' + rule("hr")
          + '<div class="bd">' + ki
          + '<div class="vi-p-in fa" style="margin-top:4px"><span class="lb">장 제목</span><span class="cur"></span><span class="ph0">비워 두면 「4장」</span></div>'
          + f'<div class="vi-p-rowx" style="flex-wrap:nowrap;gap:7.9px;margin-top:4px">{hx("취소", cls="wd")}{hx("만들기", "pr", cls="wd")}</div></div></div>')
    body = (top("원고", "은빛 궁전의 밤", right=save("ok")) + gh("장") + '<div style="padding:0 12.6px;opacity:.9">'
            + "".join(f'<div class="vi-p-lr" style="padding-left:0"><span class="vi-p-num" style="font-size:17px;width:22px">{n}</span><span class="tx"><b>{t}</b></span></div>'
                      for n, t in ((1, "연회 다음 날"), (2, "동쪽 회랑의 편지"), (3, "잠긴 서고"))) + '</div>'
            + '<div class="vi-p-dim"></div>' + sh)
    return _ph(body, dark, f"시트 — 새 문서(장) · {'어둡게' if dark else '밝게'}",
               "NewDocSheet.kt:248–329. I: 면 surface(앱) · 모서리 0 · 손잡이 32×2dp 선 · 제목 아래 괘선(가운데에서 그어짐) · 종류 칸 = 밑줄 · 취소 | 만들기 = 테만 알약. 덮개 .32. 뒤 원고 위 막대의 위 줄 = 프로젝트 이름(패널 머리에 이미 있는 글).")


def ph_dialog(dark):
    d = ('<div class="vi-p-dlg" style="top:170px"><h4>「은빛 궁전의 밤」을 삭제할까요?</h4>'
         '<p>프로젝트 안의 원고와 위키 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.\n남겨 두려면 먼저 표지를 길게 눌러 「파일로 내보내기」로 저장하세요.</p>'
         f'<div class="vi-p-acts">{hx("취소")}{hx("영구 삭제", "dg")}</div></div>')
    body = (top("", lead="menu", right=ib("fileopen", label="파일 열기")) + '<div style="padding:4px 19px">' + '<div class="vi-p-big" style="font-size:23.7px">서재</div>'
            + '<div class="vi-p-rowx" style="gap:0;margin-top:3px"><span class="vi-p-cnt"><span class="vi-p-num">4</span>진행 중</span>'
            + '<span class="vi-p-cnt"><span class="vi-p-num">2</span>보관</span></div></div>'
            + '<div class="vi-p-dim"></div>' + d)
    return _ph(body, dark, f"확인 창 — 영구 삭제 · {'어둡게' if dark else '밝게'}",
               "Library.kt:395–402 · Common.kt:72–99. I: 면 surfaceContainer(앱 M3 그대로) · 모서리 28dp → 0 · 제목 headlineSmall 22sp 명조 Bold · 글 단추 둘 → 알약(보조 · 위험).")


def components_items():
    return [p_topbar(), p_buttons(), p_iconbtn(), p_chips(), p_lists(), p_fields(), p_controls(), p_numbers(), p_toast(), p_misc(), p_more(), p_panel(),
            ph_menu(True), ph_menu(False), ph_sheet(True), ph_sheet(False), ph_dialog(True), ph_dialog(False)]


# ═════════════════════════════ 아이콘 ═════════════════════════════
# LABELS 가운데 탐정 말투 · 기본 말투가 갈리는 이름만 둘 다 적는다(AppCopy.kt:64–66).
_LBL_FIX = {"Outlined.Info": "비망록(메모) 칸 · 버전", "Outlined.HelpOutline": "미확인(미정) 칸", "Outlined.ErrorOutline": "저장 실패(error) · 주의 칸"}


def icon_grid():
    out = []
    for k in LABELS:
        name, ref, _c = LABELS[k]
        name = _LBL_FIX.get(k, name)
        out.append(f'<div class="vi-p-icc"><span class="sw2"><span class="d">{mi(k, 24)}</span><span class="l">{mi(k, 24)}</span></span>'
                   f'<b>{_h.escape(name)}</b><code>{k}</code><i>{ref}</i></div>')
    return '<div class="vi-p-icg">' + "".join(out) + '</div>'


def _argb(c):
    return "#" + c[3:] if len(c) == 9 else c


def brand_row():
    figs = []
    for fn, nm, bg, paths in _BRAND:
        ps = "".join(f'<path fill="{_argb(c)}" d="{d}"/>' for c, d in paths)
        figs.append(f'<figure><svg viewBox="0 0 108 108"><rect width="108" height="108" fill="{_argb(bg)}"/>{ps}</svg>'
                    f'<span>{nm}</span><code>{fn}</code></figure>')
    stat = (f'<figure><svg viewBox="0 0 24 24" style="border-radius:0;background:#111111;padding:12px;box-sizing:border-box">'
            f'<path fill="#eeeeee" d="{_STAT}"/></svg><span>알림 막대(웹 연결)</span><code>ic_stat_web_link</code></figure>')
    return '<div class="vi-p-brand">' + "".join(figs) + stat + '</div>'


def _mk_cell(dark, inner):
    return f'<div class="{"d" if dark else "l"}"><div class="vi-p-v{"" if dark else " lt"}">{inner}</div></div>'


def marks_plate():
    rows = []

    def add(h, sub, fn):
        rows.append(f'<div class="h">{h}<span>{sub}</span></div>' + _mk_cell(True, fn(True)) + _mk_cell(False, fn(False)))

    add("괘선", "1dp hairline · 모서리 없음 · 끝 흐림 없음. 그어짐 = 가운데 → 양쪽 300ms 표준(눌러 보기)",
        lambda d: f'<div data-vi-draw style="padding:8px 0;cursor:pointer" data-vi-redraw>{rule()}</div>'
                  f'<div style="font-size:9.5px;color:var(--t3);margin-top:6px">hairline {DARK["hl"] if d else LIGHT["hl"]} · 바탕 대비 {cr(DARK["hl"], DARK["bg"]) if d else cr(LIGHT["hl"], LIGHT["bg"]):.1f}:1(장식선)</div>')
    add("묶음 머리 ◆", "◆ 5dp(4px) 45° 정사각 · 3단 글색 · 글과 8dp · 위 괘선",
        lambda d: f'<div style="margin:0 -12.6px">{gh("최근 위키 문서")}</div>')
    add("큰 가는 숫자 — Noto Serif KR 400", "앱 heading 글꼴(시스템 명조). 고정폭 숫자 · 28sp(22px)",
        lambda d: '<span class="vi-p-num" style="font-size:22px;letter-spacing:.02em">0 1 2 3 4 5 6 7 8 9</span>'
                  '<div style="margin-top:6px"><span class="vi-p-num">3</span><span class="vi-p-num" style="font-size:13px;color:var(--t3)"> / 12</span></div>')
    add("큰 가는 숫자 — 실버니아(견줌)", "표지 글꼴. 「라틴 표지에만」 규칙상 I는 쓰지 않음 — 정해 주실 것",
        lambda d: '<span class="vi-p-num" style="font-family:var(--sv);font-size:22px;letter-spacing:.02em">0 1 2 3 4 5 6 7 8 9</span>'
                  '<div style="margin-top:6px"><span class="vi-p-num" style="font-family:var(--sv)">3</span><span class="vi-p-num" style="font-family:var(--sv);font-size:13px;color:var(--t3)"> / 12</span></div>')
    add("바늘 ✕", "앱 Close(왼쪽) → I 바늘(오른쪽). 24dp 칸 · 두 바늘 + 가운데 별빛 · 채움",
        lambda d: f'<div class="vi-p-rowx" style="gap:18px">{mi("Outlined.Close", 24)}<span style="color:var(--t3)">→</span>{needle(24)}{needle(19)}{needle(15)}</div>')
    add("테만 있는 육각 알약", "높이 48dp · 끝 14dp · 테 1dp · 안쪽 = 놓인 면. 주 / 보조 / 위험 / 끔",
        lambda d: f'<div class="vi-p-rowx" style="gap:6px">{hx("만들기", "pr")}{hx("취소")}{hx("삭제", "dg")}{hx("만들기", "dis")}</div>')
    add("글자표 「CIVILIGHT」", "앱 Wordmark — 명조 SemiBold 11sp 자간 3sp 금 → I 실버니아(라틴 표지) 같은 크기 · 자간 · 금",
        lambda d: '<div class="vi-p-rowx" style="gap:18px"><span style="font:600 11px/1 var(--sr);letter-spacing:2.4px;color:var(--mark)">CIVILIGHT</span>'
                  '<span style="color:var(--t3)">→</span><span style="font:400 11px/1 var(--sv);letter-spacing:2.4px;color:var(--mark)">CIVILIGHT</span></div>')
    return ('<div class="vi-p-mk"><div class="h">표식</div><div class="h">어둡게 · #111111</div><div class="h">밝게 · #f9f9f9</div>'
            + "".join(rows) + '</div>')


# ═════════════════════════════ 토큰 ═════════════════════════════
# (역할 · 쓰는 곳, 앱 값, I 값 또는 None(같음), 300 틀 px, 견본 CSS, 견본 글, 바뀜?)
TYPE = [
    ("서재 큰 제목", "명조 Bold 30 / 36 · 자간 0", None, "23.7", "700 23.7px/1.2 var(--sr)", "서재", "LibraryShelf.kt:109"),
    ("확인 창 제목 — headlineSmall", "명조 Bold 22 / 32 · 자간 0", None, "17.4", "700 17.4px/1.45 var(--sr)", "「은빛 궁전의 밤」을 삭제할까요?", "Theme.kt:157"),
    ("위 막대 · 시트 · 빈 화면 제목 — titleLarge", "명조 Bold 20 / 28 · 자간 0", None, "15.8", "700 15.8px/1.4 var(--sr)", "새 문서", "Theme.kt:158"),
    ("I 셈 숫자(새)", "— (앱은 MetaText 12sp 글 안의 숫자)", "명조 400 28 / 32 · 자간 0 · 고정폭 숫자 · 1단 글색", "22", "400 22px/1 var(--sr)", "4 · 12 · 108", "LibraryShelf.kt:112"),
    ("I 장 번호(패널)", "명조 SemiBold 12 / 16 · 자간 .5sp · 금", "명조 400 16 / 20 · 자간 0 · 띠 글색", "12.6", "400 12.6px/1.25 var(--sr)", "1  2  3", "ProjectPanel.kt:361–367"),
    ("I 2단 머리 위 줄(새 자리)", "부제 bodySmall 고딕 400 12 / 16 · 자간 .4sp · 2단 글 — 제목 아래", "명조 500 12 / 16 · 자간 .08em(.96sp) · 3단 글 — 제목 위", "9.5", "500 9.5px/1.3 var(--sr);letter-spacing:.08em", "프로젝트 설정", "Components.kt:140"),
    ("I 묶음 머리 — SectionLabel", "labelLarge 고딕 600 14 / 20 · 자간 .1sp · 2단 글", "글 앱 그대로 + 앞 ◆ 3단 글 + 위 괘선", "11", "600 11px/1.43 var(--fs);letter-spacing:.007em", "◆ 최근 위키 문서", "Components.kt:238–243"),
    ("I 패널 묶음 이름 — PanelLabel", "labelMedium 고딕 500 12 / 16 · 자간 .5sp", "고딕 600 12 / 16 · 자간 .08em + ◆", "9.5", "600 9.5px/1.3 var(--fs);letter-spacing:.08em", "◆ 장", "ProjectPanel.kt:336"),
    ("목록 줄 제목 — titleMedium", "고딕 600 16 / 24 · 자간 .2sp", None, "12.6", "600 12.6px/1.5 var(--fs);letter-spacing:.012em", "화면 효과", "Theme.kt:159"),
    ("프로젝트 제목", "명조 Bold 16 / 24 · 자간 .2sp", None, "12.6", "700 12.6px/1.5 var(--sr)", "은빛 궁전의 밤", "LibraryLists.kt:117"),
    ("설정 줄 제목", "bodyLarge 고딕 600 15 / 25 · 자간 .5sp", None, "11.9", "600 11.9px/1.6 var(--fs);letter-spacing:.033em", "파일로 내보내기", "ProjectSettings.kt:250"),
    ("본문 · 보조 — bodyMedium", "고딕 400 14 / 21 · 자간 .2sp", None, "11", "400 11px/1.5 var(--fs);letter-spacing:.014em", "날짜를 적으면 연표에 차례로 놓여요.", "Theme.kt:162"),
    ("입력 글 · 대사 — bodyLarge · ScriptText", "고딕 400 16 / 25 · 자간 .5sp", None, "12.6", "400 12.6px/1.55 var(--fs);letter-spacing:.04em", "견습 항해사", "Theme.kt:161 · 170"),
    ("장면 블록 — ScriptText.scene", "명조 600 16 / 24", None, "12.6", "600 12.6px/1.5 var(--sr)", "왕궁 동쪽 회랑, 새벽", "Theme.kt:172"),
    ("I 주 단추 글 — labelLarge", "고딕 600 14 / 20 · 자간 .1sp", "고딕 700 14 / 20 · 자간 .1sp", "11", "700 11px/1 var(--fs)", "만들기", "Theme.kt:164"),
    ("보조 단추 글", "고딕 600 14 / 20 · 자간 .1sp", None, "11", "600 11px/1 var(--fs)", "취소", "Theme.kt:164"),
    ("I 칩 · 종류 칸 · 고르기 글", "칩 600 14 · 종류 칸 600 13 · 고르기 고름 600 / 안 고름 500", "고름 700 / 안 고름 500(크기 그대로)", "11 · 10.3", "700 11px/1 var(--fs)", "인물 4", "NewDocSheet.kt:385 · Segmented.kt:78"),
    ("메타(고친 때) — MetaText", "bodySmall 고딕 400 12 / 16 · 자간 .4sp · meta", None, "9.5", "400 9.5px/1.3 var(--fs);letter-spacing:.033em", "오늘 9:41", "LibraryShelf.kt:117–119"),
    ("저장 상태 — labelSmall", "고딕 500 11 / 16 · 자간 .5sp", None, "8.7(주의 — 앱 값)", "500 8.7px/1.3 var(--fs);letter-spacing:.045em", "저장됨", "Components.kt:321"),
    ("I 글자표 「CIVILIGHT」", "명조 SemiBold 11 · 자간 3sp · 금", "실버니아 400 11 · 자간 3sp · 금(라틴 표지)", "8.7(주의 — 앱 값)", "400 8.7px/1 var(--sv);letter-spacing:2.4px", "CIVILIGHT", "LibraryShelf.kt:84–94"),
]


def type_table():
    h = ("<tr><th>단계 · 쓰는 곳</th><th>앱 (글꼴 · 굵기 · 크기 / 줄 · 자간)</th><th>I</th><th>300 틀 px</th><th>견본 — 어둡게</th><th>견본 — 밝게</th><th>앱 파일:줄</th></tr>")
    out = ""
    for nm, app, iv, p, font, smp, ref in TYPE:
        ch = iv is not None
        nm2 = nm[2:] if nm.startswith("I ") else nm
        k = ("mark" if "CIVILIGHT" in smp else "t3" if ("위 줄" in nm or "메타" in nm) else "t2" if ("SectionLabel" in nm or "본문" in nm) else "t1")
        color, colorl = f"color:{DARK[k]}", f"color:{LIGHT[k]}"
        out += (f'<tr class="{"ch" if ch else ""}"><td>{nm2}</td><td>{app}</td><td class="iv">{iv if ch else "같음"}</td><td>{p}</td>'
                f'<td class="sp"><span class="spd vi-p-v" style="font:{font};{color}">{smp}</span></td>'
                f'<td class="sp"><span class="spl vi-p-v lt" style="font:{font};{colorl}">{smp}</span></td><td>{ref}</td></tr>')
    return '<table class="vi-p-tk">' + h + out + '</table>'


SPACE = [("2dp", "1.6", "칩 · 고르기 칸 사이 · 패널 줄 위아래 · 숫자 아래 이름 사이(I)", "같음"),
         ("4dp", "3.2", "위 막대 좌우 · 저장 상태 그림과 글", "같음"),
         ("6dp", "4.7", "칩 사이 · 묶음 머리 아래 · I ◆ 크기(5dp)", "같음"),
         ("8dp", "6.3", "빈 화면 사이 · 확인 창 단추 사이 · I ◆와 글 사이", "같음"),
         ("10 · 14dp", "7.9 · 11", "시트 단추 칸 나눔 · 목록 줄 그림과 글", "같음"),
         ("16dp", "12.6", "화면 좌우 · I 괘선 좌우 들임(글 줄과 같은 선)", "I: 괘선이 글 시작선에 맞춰 들어감"),
         ("20dp", "15.8", "묶음 머리 위(앱 SectionLabel) — I 괘선은 이 여백 맨 위(5dp)에 놓여 위 묶음과 15dp 띄움", "I: 같은 20dp 안에 괘선"),
         ("I 괘선 ↔ 글", "4 · 11.8", "괘선 아래 글까지 15dp(묶음 머리) · 알림은 괘선 안쪽 6dp", "새")]

RULES = [("묶음 머리 괘선", "1dp · hairline", "글 시작선 ~ 끝선(좌우 16dp 들임)", "화면에 들어올 때 한 번 그어짐 300", "묶음 수만큼(보통 2–3)"),
         ("목록 줄 사이", "1dp · hairline", "앱에 있던 곳만(설정 줄 · 프로젝트 줄)", "없음", "앱 그대로"),
         ("카드 → 괘선 사이", "1dp · hairline", "카드 폭, 이어지면 하나를 함께", "없음", "카드 수 + 1"),
         ("알림 위 · 아래", "1dp · hairline", "알림 폭", "나타날 때 300", "2"),
         ("시트 머리 아래", "1dp · hairline", "시트 안쪽 폭", "시트가 열린 뒤 300", "1"),
         ("위 막대 아래", "1dp · hairline", "화면 폭", "스크롤될 때만 투명도 150", "0–1"),
         ("종류 칸 · 고르기 틀", "1dp · hairline 틀 + 고른 칸 밑줄 2dp onSurface", "막대 폭", "밑줄 폭 150", "틀 1"),
         ("패널 머리 금 선", "1dp · markOnBand · 48dp", "앱 그대로", "없음", "1")]

CORNER = [("확인 창", "extraLarge 28dp(M3 AlertDialog)", "0"), ("시트 위", "28dp(M3 sheet)", "0"), ("메뉴 · 입력칸", "extraSmall 4dp", "0"),
          ("카드", "medium 16dp", "없음(면을 걷음)"), ("칩", "8dp", "0"), ("찾기 칸 · 종류 칸 · 고르기", "999dp", "0"), ("알림", "14dp", "0(괘선)"),
          ("라디오 줄 · 정리 줄", "14dp", "0"), ("단추 · 떠 있는 단추", "999 · 16 · 18dp", "육각(끝 14 · 18dp)"),
          ("표지 액자", "6dp", "0"), ("아바타 · 스위치 · 라디오 · 보내기 · 진행 원", "원", "같음"), ("패널 줄 · 네모 단추", "12dp", "같음(앱 패널 그대로)")]

MOTION = [("CvMotion.Short", "150ms", "표준 (.2,0,0,1)", "눌림 덮개 · 고름 · 밑줄 폭 · 위 막대 괘선 나타남 · 알림 사라짐", "같음", "즉시"),
          ("CvMotion.Medium", "300ms", "강조 감속 (.05,.7,.1,1)", "화면 들어옴 1/8 밀어 넣기 + 투명도 · 패널 들어옴", "같음", "즉시"),
          ("나감 · 뒤로", "150 / 200ms", "강조 가속 (.3,0,.8,.15)", "화면 나감 투명도 150 · 뒤로 200 · 패널 나감 200", "같음", "즉시"),
          ("CvMotion.Long", "450ms", "—", "앱 효과 몇 곳", "같음", "즉시"),
          ("CvMotion.Moment", "900ms", "표준 감속", "화자 바뀜 고리 · 저장 물결 · 연결 은 줄(LINK 900) · 해결 — I에서도 앱 그대로", "같음", "끝 그림 투명도 150"),
          ("덮개(Backdrop)", "열기 200 · 닫기 150", "표준", "확인 창 · 시트 · 메뉴 뒤 덮개 .32", "같음", "즉시"),
          ("시트 · 확인 창 · 메뉴", "M3 기본(근사 — 시트 약 300 · 확인 창 약 150)", "M3", "열림 · 닫힘", "같음(근사)", "즉시"),
          ("I vi.rule 괘선 그어짐(새)", "300ms", "표준 (.2,0,0,1) · scaleX 0 → 1 가운데 기준", "시트 머리(열린 뒤) · 알림 나타남 · 화면 들어올 때 묶음 머리(한꺼번에, 차례 없음)",
           "새 하나", "그어지지 않고 그대로 있음(앱: 투명도 150)"),
          ("I 알림 글", "150ms · 150 늦게", "선형 투명도", "괘선 뒤에 글", "새(괘선에 딸림)", "투명도 150"),
          ("스플래시", "1600 + 교차 페이드 350", "앱 SilverSplash", "I는 끝에 「Civilight」 아래 괘선 한 줄(vi_motion 모듈)", "앱 + 괘선", "끝 그림 150")]


def _ease(c):
    x1, y1, x2, y2 = c
    return (f'<svg class="vi-p-ease" viewBox="0 0 76 40"><path class="ax" d="M2 38H74M2 38V2"/>'
            f'<path d="M2 38C{2 + 72 * x1:.1f} {38 - 36 * y1:.1f} {2 + 72 * x2:.1f} {38 - 36 * y2:.1f} 74 2"/></svg>')


COLORS = [  # 역할, 앱 토큰, 키, I 쓰는 곳, 대비 기준(바탕 키) 또는 None, I 바꿈?
    ("바탕", "background", "bg", "화면 · 위 막대(I: 막대 면을 걷어 바탕) · 알림 면(I) · 알약 안쪽", None, "위 막대 · 알림에서 쓰는 자리 늘어남"),
    ("판", "surface", "sf", "시트 · 알약 안쪽(시트 위)", None, ""),
    ("칸 면", "surfaceContainer", "sfc", "입력 · 찾기 칸 · 확인 창 · 메뉴 · 보내기 끔", None, "카드 · 정리 줄 · 첫 글자 표 · 종류 칸 홈 · 알림에서 빠짐"),
    ("1단 글", "onSurface", "t1", "제목 · 목록 제목 · 셈 숫자 · 주 알약 테 · 고른 칸 밑줄", "bg", "주 알약 테 · 밑줄에도"),
    ("2단 글", "onSurfaceVariant", "t2", "보조 글 · 묶음 머리 글 · 안 고른 칸 · 보조 알약 테(I)", "bg", "보조 알약 테에도"),
    ("3단 글", "meta", "t3", "고친 때 · 2단 머리 위 줄 · ◆", "bg", "위 줄 · ◆에도"),
    ("테", "outline", "ol", "입력칸 테 · 메뉴 테(I) — 알약에는 안 씀(3:1 미달)", "bg", "메뉴 테(그림자 대신)"),
    ("가는 선(괘선)", "outlineVariant", "hl", "괘선 전부 · 칩 테 · 표지 액자(I)", "bg", "표지 액자(금 → 가는 선)"),
    ("보라", "accent", "acc", "체크 · 분류 라디오 · 입력 포커스 · 보내기 · 지금 화자 · 알림 동작 글", "bg", ""),
    ("링크", "link", "link", "링크 글 + 밑줄", "bg", ""),
    ("라일락", "subtle / subtleContainer", "sub", "칩 고름 글 · 테(면 subtleContainer)", "subc", ""),
    ("금", "tertiary(mark) / markLine", "mark", "즐겨찾기 별 · 쓰는 중 점 테 · 인포박스 금 선 · 패널 금 선 · 글자표", "bg", "표지 액자 · 패널 장 번호에서 빠짐"),
    ("위험", "error(M3 기본)", "err", "위험 알약 테 · 글 · 저장 실패 · 입력 오류", "bg", "위험 알약 테"),
    ("반대 색 띠", "inverseSurface / inverseOnSurface", "band", "패널(앱 그대로)", None, ""),
]


def tokens_html():
    sp = ('<h3>간격</h3><table class="vi-p-tk"><tr><th>값</th><th>300 틀 px</th><th>쓰는 곳</th><th>I</th></tr>'
          + "".join(f'<tr class="{"ch" if r[3] != "같음" else ""}"><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td class="iv">{r[3]}</td></tr>' for r in SPACE) + '</table>')
    ru = ('<h3>괘선</h3><p class="d">괘선은 모두 1dp outlineVariant(hairline). 굵기 · 색 · 끝 모양은 하나뿐이고, 뜻은 놓인 자리로 갈린다. 한 화면 괘선 수는 아래 「한 화면 수」의 합 — 화면 모듈 검토 표에서 센다.</p>'
          '<table class="vi-p-tk"><tr><th>괘선</th><th>두께 · 색</th><th>길이 · 자리</th><th>움직임</th><th>한 화면 수</th></tr>'
          + "".join(f'<tr class="ch"><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a, b, c, d, e in RULES) + '</table>')
    co = ('<h3>모서리</h3><table class="vi-p-tk"><tr><th>부품</th><th>앱</th><th>I</th></tr>'
          + "".join(f'<tr class="{"" if i.startswith("같음") else "ch"}"><td>{a}</td><td>{b}</td><td class="iv">{i}</td></tr>' for a, b, i in CORNER) + '</table>')
    eases = {"표준 (.2,0,0,1)": (.2, 0, 0, 1), "강조 감속 (.05,.7,.1,1)": (.05, .7, .1, 1), "강조 가속 (.3,0,.8,.15)": (.3, 0, .8, .15)}
    mo = ('<h3>움직임</h3><p class="d">앱 CvMotion(Components.kt:79–88) · Backdrop.kt:58–65 · Root.kt:371–417 · Moments.kt:54–64 그대로. I가 더하는 것은 괘선 그어짐 하나(+ 거기에 딸린 알림 글 · ◆ 투명도). 앱 효과(저장 물결 · 연결 은 줄 · 해결 · 단서 · 화자 바뀜 고리)는 I에서도 앱 그대로 두고, 새 큰 효과는 더하지 않는다. 늘 도는 것 없음. '
          '「동작 줄이기」 열은 앱에서의 모습(시스템 애니메이터 배율 0 → CvMotion 0 · Components.kt:78, 순간 연출은 150ms 교차 페이드 · core/effects Motion.kt:10)이고, 이 시안 페이지는 공통 규칙상 모든 CSS 전환이 1ms로 바뀐다.</p>'
          '<table class="vi-p-tk"><tr><th>토큰</th><th>길이</th><th>이징</th><th>쓰는 곳</th><th>I</th><th>동작 줄이기</th></tr>'
          + "".join(f'<tr class="{"" if r[4].startswith("같음") else "ch"}"><td>{r[0]}</td><td>{r[1]}</td><td>{_ease(eases[r[2]]) if r[2] in eases else ""}{r[2]}</td><td>{r[3]}</td><td class="iv">{r[4]}</td><td>{r[5]}</td></tr>' for r in MOTION)
          + '</table>')
    rows = ""
    for nm, tok, k, use, on, chg in COLORS:
        def sq(c):
            return f'<span class="vi-p-chip2" style="background:{c}"></span><code>{c}</code>'
        if on:
            c1 = f"{cr(DARK[k], DARK[on]):.1f}:1 / {cr(LIGHT[k], LIGHT[on]):.1f}:1"
            base = {"bg": "바탕", "subc": "subtleContainer"}[on]
            need = 4.5 if k in ("t1", "t2", "t3", "acc", "link", "sub", "err", "mark") else 3.0
            low = cr(DARK[k], DARK[on]) < need or cr(LIGHT[k], LIGHT[on]) < need
            if k == "hl":
                note = "장식선(기준 없음)"
            elif low:
                note = f"주의 — {need}:1 미달(앱 값, 고치지 않음)"
            else:
                note = f"{need}:1 넘음"
            cc = f"{c1} — {base} 위 · {note}"
        else:
            cc = "—"
        extra = ""
        if k == "t3":
            extra = f"<br>판 위 {cr(DARK['t3'], DARK['sf']):.1f} / {cr(LIGHT['t3'], LIGHT['sf']):.1f} · 칸 면 위 {cr(DARK['t3'], DARK['sfc']):.1f} / {cr(LIGHT['t3'], LIGHT['sfc']):.1f}"
        if k == "t2":
            extra = f"<br>칸 면 위 {cr(DARK['t2'], DARK['sfc']):.1f} / {cr(LIGHT['t2'], LIGHT['sfc']):.1f}"
        rows += (f'<tr class="{"ch" if chg else ""}"><td>{nm}</td><td>{tok}</td><td>{sq(DARK[k])}</td><td>{sq(LIGHT[k])}</td>'
                 f'<td>{use}</td><td>{cc}{extra}</td><td class="iv">{chg or "같음"}</td></tr>')
    col = ('<h3>색 — 앱 lilac-raven 그대로 · 대비</h3><p class="d">색 값은 하나도 바꾸지 않는다(테마 파일 core/data/…/lilac-raven.theme.json). I가 바꾸는 것은 「어느 자리에 쓰나」뿐 — 그 줄만 표시. '
           '대비 = WCAG 2.x 상대 휘도, 생성할 때 계산.</p>'
           '<table class="vi-p-tk"><tr><th>역할</th><th>앱 토큰</th><th>어둡게</th><th>밝게</th><th>I에서 쓰는 곳</th><th>대비(어둡게 / 밝게)</th><th>I</th></tr>' + rows + '</table>')
    ty = ('<h3>글꼴 단계 — 크기 · 굵기 · 자간 (이 변형의 핵심)</h3>'
          '<p class="d">앱 값 = Theme.kt:152–166 CvTypography + 화면별 덮어쓰기. CvTypography는 copy()로 글꼴 · 굵기 · 크기만 바꾸므로 줄 높이 · 자간은 '
          'Material 3 기본값(androidx.compose.material3 1.5.0 TypeScaleTokens: titleLarge 0 · titleMedium .2 · titleSmall .1 · bodyLarge .5 · bodyMedium .2 · bodySmall .4 · labelLarge .1 · labelMedium · labelSmall .5sp)이 그대로 남는다. '
          'I는 크기를 거의 그대로 두고 <b>굵기 대비</b>(명조 700 제목 ↔ 명조 400 숫자, 단추 700 ↔ 600)와 <b>넓은 자간 .08em</b>(2단 머리 위 줄 · 패널 묶음 이름 — 작은 대문자 느낌. 묶음 머리 글은 앱 값 그대로)으로 위계를 만든다. '
          '머리 · 숫자 = Noto Serif KR(앱 heading), 본문 = 고딕(앱 Pretendard — 시안은 Noto Sans KR로 그림). 실버니아는 글자표에만. 견본은 300 틀 크기.</p>' + type_table())
    return ty + sp + ru + co + mo + col


# ═════════════════════════════ 눌러 보기 ═════════════════════════════
JS = r"""<script>(()=>{
const R=document.querySelectorAll('.vi-p-v');if(!R.length)return;
document.querySelectorAll('[data-vi-chips]').forEach(g=>g.querySelectorAll('[data-vi-chip]').forEach(b=>b.addEventListener('click',()=>{
  g.querySelectorAll('.vi-p-chip').forEach(c=>c.classList.remove('on'));b.querySelector('.vi-p-chip').classList.add('on');})));
document.querySelectorAll('[data-vi-seg]').forEach(g=>g.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{
  g.querySelectorAll('button').forEach(x=>x.classList.remove('on'));b.classList.add('on');})));
document.querySelectorAll('[data-vi-tg]').forEach(r=>r.addEventListener('click',()=>{const s=r.querySelector('.vi-p-swc,.vi-p-chk');if(s)s.classList.toggle('on')}));
document.querySelectorAll('[data-vi-rg]').forEach(g=>g.querySelectorAll('[data-vi-r]').forEach(r=>r.addEventListener('click',()=>{
  g.querySelectorAll('[data-vi-r]').forEach(x=>{x.classList.remove('on');x.querySelector('.vi-p-rad').classList.remove('on')});
  r.classList.add('on');r.querySelector('.vi-p-rad').classList.add('on');})));
const draw=el=>{el.classList.remove('vi-p-draw');void el.offsetWidth;el.classList.add('vi-p-draw')};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){draw(e.target);io.unobserve(e.target)}}),{threshold:.6});
document.querySelectorAll('[data-vi-draw]').forEach(el=>io.observe(el));
document.querySelectorAll('[data-vi-redraw]').forEach(el=>el.addEventListener('click',()=>draw(el)));
document.querySelectorAll('[data-vi-replay]').forEach(b=>b.addEventListener('click',()=>{
  b.closest('figure').querySelectorAll('[data-vi-draw]').forEach(draw)}));
})();</script>"""


MAP = [("위 막대", "① 2단 머리 · 면 걷음 · 바늘 ✕"), ("단추", "② 테만 있는 육각 알약"), ("아이콘 단추", "③ 닫기만 바늘"), ("칩 · 종류 칸 · 고르기", "④ 밑줄 + 굵기"),
       ("목록 · 카드", "⑤ ◆ 묶음 머리 · 괘선 사이 줄"), ("입력 · 찾기", "⑥ 모서리 0"), ("켜고 끄기", "⑦ 앱 그대로(라디오 줄만)"), ("숫자", "⑧ 큰 가는 명조 숫자"),
       ("알림", "⑨ 괘선 알림"), ("그 밖", "⑩ 첫 글자 표 면만"), ("고르는 칸 · 밀대 · 색 칩", "⑫ 모서리 0만"), ("패널", "⑪ ◆ · 장 번호만"), ("겹친 판", "메뉴 · 시트 · 확인 창(휴대폰 6)")]


def map_table():
    return ('<table class="vi-p-tk" style="max-width:760px"><tr><th>부품</th><th>I가 하는 일</th></tr>'
            + "".join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in MAP) + '</table>')


SECTIONS = [
    {"id": "vi-components", "nav": "I · 컴포넌트", "title": "컴포넌트 — 면을 걷고 글자와 선으로",
     "lede": "앱이 쓰는 부품 전부. 판마다 왼쪽 어둡게(#111111) · 오른쪽 밝게(#f9f9f9), 바뀐 부품은 「앱 → I」 위아래 비교. "
             "면을 걷은 판에는 「누를 수 있음이 보이는가」를 잰 대비 값으로 한 줄씩. 크기는 300 틀(380dp → 300px, ×0.79) — 그림은 앱 값 그대로, 누르는 자리는 사양 표에.",
     "pre": map_table(),
     "items": components_items(),
     "notes": JS},
    {"id": "vi-icons", "nav": "I · 아이콘", "title": f"아이콘 — 앱 그대로 {len(LABELS)} + 알림 1 + 런처 8, 그리고 I의 활자 표식",
     "lede": "I는 아이콘 그림을 바꾸지 않는다(닫기 ✕만 바늘). 칸마다 어둡게 · 밝게 24dp, 앱 이름 · Material 이름 · 쓰는 곳(앱 파일:줄). "
             "그림 경로는 앱이 쓰는 material-icons 1.7.8 ImageVector 그대로(Apache-2.0).",
     "items": [f'<div style="width:100%">{marks_plate()}</div>', f'<div style="width:100%">{icon_grid()}</div>',
               f'<div style="width:100%"><h3 style="margin-top:8px">런처 아이콘 8 · 알림 막대 1 (core/brand · app res — 앱 그대로)</h3>{brand_row()}</div>'],
     "notes": ""},
    {"id": "vi-tokens", "nav": "I · 토큰", "title": "토큰 — 글꼴 단계 · 간격 · 괘선 · 모서리 · 움직임 · 색",
     "lede": "칸마다 앱 값과 I 값을 나누고, I가 바꾼 줄만 왼쪽 굵은 막대로 표시. 색 값은 하나도 바꾸지 않는다.",
     "items": [f'<div style="width:100%;max-width:1180px">{tokens_html()}</div>'],
     "notes": ""},
]
