"""4판 변형 J 「또렷한 판」 — 원고 · 추리 보드 · 위키. 클래스 접두사 vj-2-.

변형 J(5차 묶음 브리프 「앱 값」 + J 절 — 바꾸지 않음):
- 4판 공통 문법(2단 머리 · 육각 알약 · 괘선 알림 · ◆ · 확인 창 제목만 남청 붓질 띠)을 잘 보이고 잘 눌리는 쪽으로.
- 글 = 앱 sp의 115%(안드로이드 글꼴 배율 한 단계 1.15와 같음), 최소 10px. 줄 높이 · 목록 줄 높이도 같은 배율로 늘린다.
  모든 글 크기 · 줄 높이 · 목록 줄은 변수 --vj-fs 하나를 거친다(1 = 앱, 1.15 = J, 1.495 = J 위에 시스템 글꼴 130%).
- 대비: 1 · 2단 글 7 : 1 이상, 3단 4.5 : 1 이상, 누르는 것의 테 · 경계 3 : 1 이상 — 앱 값이 못 미치는 곳만 J에서 올림(표에 앱 / J 나란히).
  어둡게: 2단 #b4b4b4 그대로(surfaceContainer #222 위 7.67) · 3단 meta #ADB0B7 그대로 · 누르는 테 #606060 → #8c8c8c(#222 위 4.73 · #191919 위 5.23)
  밝게: 2단 #646464 → #4d4d4d(#f0f0f0 위 7.42) · 3단 #6F727A → #62656d(#f0f0f0 위 5.12) · 누르는 테 #bbbbbb → #7a7a7a(#f0f0f0 위 3.77)
  상태 색 글(라일락 칩 글 #6E6491 = #EFECF6 위 4.62 · 금 #76685A = 5.25)은 앱 토큰 그대로 두고 「주의」(후보 #4E4573 = 7.43).
- 누르는 크기: 그림부터 48dp(38px). 앱 40dp 단추 · 32dp 칩 · 40dp 종류 칸 · 36dp 고르기 막대 칸 → 48dp(앱보다 커짐). 단추 사이 8dp 이상.
- 고름 = 색 + 모양: 칩 = 라일락 + ✓ · 노드 = 보라 + 굵은 테(2 → 3dp) · 패널 지금 = 막대 + 굵게 · 링크 = 색 + 밑줄(앱 그대로) · 오류 = 색 + 아이콘 + 글.
- 포커스 고리 2dp + 2dp 띄움(1단 글색 — 고름 색 보라와 헷갈리지 않게), 육각 알약은 모양을 따라 그린 육각 고리.
- 움직임 = 앱 CvMotion 그대로, 새 효과 없음. 앱 큰 효과는 앱 셰이더 원본(dm.py 묶음 — 탐정 모션 시안 WebGL = 앱 core/effects AGSL의 원본)으로 실제로 돌린다(USES_DM = True):
  원고 저장 물결(Moments.kt SAVE 900) · 장 넘기기 물결(Transitions.kt 960 / 700), 보드 연결 은 줄(LINK 900, 630ms에 선 + 관계 시트) · 사건 해결 금 리본(Solved.kt 1800 + 350),
  기밀 서고 밀랍 봉인(WaxSeal.kt 풀기 1100 · 붓기 1500) + 검은 태양(900 / 650). 구역마다 「동작 줄이기」 그림(효과의 끝 그림)을 하나씩 둔다.
- 효과 보기는 이 모듈 것만 묶는다(VJ2.own): 보기 id · grp를 「vj2」로 바꾸고 freeze 값은 이 모듈만 쓰게 해, 같은 페이지 다른 모듈의 LQ2.freeze · data-lq2 단추가 건드리지 못한다.

지금 앱에서 확인한 것(파일:줄, 읽기만):
- 테마 core/data/src/main/assets/themes/lilac-raven.theme.json(색 · 모서리), designsystem Theme.kt 128–172(surfaceContainerHigh = surfaceContainer · 글꼴 크기 · ScriptText),
  Components.kt 79–88(CvMotion) · 121–146(CvTopBar 64dp · titleLarge · 부제 bodySmall) · 160–176(CvFab = + 만) · 203–246(ListRow 56dp · SectionLabel · Hairline) · 250–293(CvCard · SearchField 56dp) · 297–307(EmptyState),
  Segmented.kt 40–86(고르기 막대: 홈 + 고른 칸 surface · hairline · SemiBold).
- 원고 Composer.kt 81–82(칸 48dp · 8dp) · 117–151(수정 중 · 삽입 줄 · 고르기 막대 216dp × 36dp) · 177–186(칸 0.2 · 0.24초) · 215–224(보내기 = accent 원) · 233–265(화자 고리 2dp 틈 + 2dp · 전환 퍼짐 900) · 269–281(문서 연결 클립) · 285–343(입력칸 모양 · 자리 글),
  Blocks.kt 93–128(저장 순간 900 · 들림 1.01배 + 8dp 그림자 · 고른 블록 accent 1.5dp) · 174–199(대사 초상 36dp · labelLarge 이름 · 글 16/25, 지침 점선 14dp, 장면 반대 색 띠) · 207–232(링크 = link + 밑줄),
  Editor.kt 367–368(삭제 알림 · 되돌리기) · 534–544(삭제 확인) · 579–636(위 막대 · 저장 물결) · 642–669(블록 메뉴) · 672–699(빈 장), Pickers.kt 55–106(화자 메뉴) · 153–211(문서 연결 시트).
- 추리 보드 mindmap MapLogic.kt 53–68(문서 168×56dp · 메모 폭 200dp) · MapCanvas.kt 120–131(각주 · 분기 선 = 점선) · 216–290(점 격자 · 선 1.5 / 2.5dp · 점선 5/4 · 화살촉 7dp · 라일락) · 459–545(노드 모양 · 고름 accent 2dp + accentContainer · 이름표),
  NodesScreen.kt 115 · 432(오른쪽 칸 700dp) · 417–428(할 일 다섯) · 434–465(위 막대 · 떠 있는 단추) · 507–537(맞추기 · 정리) · 606–645(확인 창) · 683–716(빈 상태) · 721–736(연결 안내 보라 테) · 739–784(아래 막대 칸 56dp · 4dp),
  Dialogs.kt 112–160(관계 연결 시트 · 칩 여덟) · 196–220(노드 추가 시트) · 229–322(문서 노드 고르기) · 325–336(확인 창).
- 위키 WikiListScreen.kt 93–165(위 막대 · 찾기 · 칩 줄 6dp · 빈 상태 셋 · 카드 168dp 격자) · 197–240(카드), AccentColors.kt 43–62(칩 고름 = 라일락 면 · 글 · 1dp 테),
  PageDetailScreen.kt 374–430(문서 위 막대 · ⋮ 메뉴) · 723–738(문서 삭제 확인), core/ui NewDocSheet.kt 112–125(accentTextFieldColors) · 206–331(새 문서 시트) · 347–389(종류 칸 40dp · 13sp · 한 줄).
- 패널 app ProjectPanel.kt 100–207(반대 색 띠 · 네모 40dp · 찾기 52dp) · 256–334(줄 48dp · 지금 = bandSelection + accentOnBand 3dp 막대 + Bold).
"""
import json
import re

from base import ic, phone, wide, IC
from v4_kit import art, ref_table, BAND_D, BAND_L
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_wiki as W           # 데이터만: PAGES · CATS · CAT_NAME · CAT_IC
import dm

PREFIX = "vj-2-"
USES_DM = True

with dm.ctx() as _m:
    _MARKL = dict(_m["gl"].TOK)["markL"]

INK = "--bg:#111111;--prim:#111111;--shc:#111111"      # 앱 LiqOverlay uInk · uShc = 먹
INK_LT = "--bg:#F9F9F9;--prim:#111111;--shc:#111111"   # 밝게: 바탕만 앱 #F9F9F9
K = .789   # 380dp → 300px

_I = {
    "vj2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "vj2_err": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.3"/>',
    "vj2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vj2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vj2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "vj2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vj2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vj2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "vj2_send": '<path d="M4 20l17-8L4 4l2.5 8z" fill="currentColor" stroke="none"/>',
    "vj2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "vj2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "vj2_dash": '<rect x="4" y="4" width="7" height="9" rx="1"/><rect x="13" y="4" width="7" height="5" rx="1"/><rect x="4" y="15" width="7" height="5" rx="1"/><rect x="13" y="11" width="7" height="9" rx="1"/>',
    "vj2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vj2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vj2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/><rect x="8" y="8" width="8" height="8" rx="1"/>',
    "vj2_linkoff": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/><path d="M4 4l16 16"/>',
    "vj2_tree": '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>',
    "vj2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
    "vj2_desc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "vj2_sticky": '<path d="M4 4h16v10l-6 6H4z"/><path d="M14 20v-6h6"/>',
    "vj2_check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "vj2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "vj2_edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vj2_acct": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18c1.4-2.2 3.3-3 5.5-3s4.1.8 5.5 3"/>',
    "vj2_more": '<circle cx="12" cy="5.5" r="1.4" fill="currentColor"/><circle cx="12" cy="12" r="1.4" fill="currentColor"/><circle cx="12" cy="18.5" r="1.4" fill="currentColor"/>',
    "vj2_archive": '<rect x="3.5" y="5" width="17" height="4" rx="1"/><path d="M5 9v10h14V9M10 13h4"/>',
    "vj2_delf": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11l4 4M14 11l-4 4"/>',
    "vj2_hub": '<circle cx="12" cy="12" r="2.5"/><circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="12" cy="20" r="2"/><path d="M6.6 7.3l3.6 3.1M17.4 7.3l-3.6 3.1M12 14.5V18"/>',
    "vj2_viewlist": '<path d="M4 6h2M4 12h2M4 18h2M9 6h11M9 12h11M9 18h11"/>',
    "vj2_hour": '<path d="M7 3h10M7 21h10M8 3c0 5 8 6 8 9s-8 4-8 9M16 3c0 5-8 6-8 9s8 4 8 9"/>',
    "vj2_drop": '<path d="M7 10l5 5 5-5" fill="currentColor"/>',
    "vj2_lock": '<rect x="5" y="11" width="14" height="9" rx="1.5"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/>',
    "vj2_rename": '<path d="M4 18h4L17 9l-4-4-9 9z"/><path d="M14 20h6"/>',
}
for _k, _v in _I.items():
    IC.setdefault(_k, _v)


def _f(m):
    """%F16/25% → 글 크기 · 줄 높이(앱 sp × 0.789px × --vj-fs, 최소 10px)."""
    sp = float(m.group(1))
    out = f"font-size:max(10px,calc(var(--vj-fs) * {sp * K:.2f}px))"
    if m.group(2):
        out += f";line-height:calc(var(--vj-fs) * {float(m.group(2)) * K:.2f}px)"
    return out


def _r(m):
    """%R56% → 줄 최소 높이(앱 dp × --vj-fs, 38px 밑으로 내려가지 않음)."""
    return f"max(38px,calc(var(--vj-fs) * {float(m.group(1)) * K:.2f}px))"


CSS = r"""
/* ═════ 4판 변형 J · 원고 · 추리 보드 · 위키 (vj_s2) — 또렷한 판 ═════ */
/* J 색 — 앱보다 올린 값은 이 두 줄에만. 부품 모듈(vj_parts J["dk"] · J["lt"])과 같은 값이고, 하나로 합칠 때 여기만 바꾼다.
   2단 글 · 3단 글 · 누르는 칸 테(입력칸 · 칩 · 노드 · 카드 · 고르기 막대 · 괘선). 어둡게 2 · 3단은 앱 값 그대로. */
.vj-2-v{--vj-t2:#b4b4b4;--vj-t3:#ADB0B7;--vj-tap:#8c8c8c}
.ph.lt .vj-2-v{--vj-t2:#4d4d4d;--vj-t3:#62656d;--vj-tap:#7a7a7a}
.pf.v4.vj-2-pg .ph.lt{background:#f9f9f9!important}
.pf.v4.vj-2-pg .ph.dk{background:#111111!important}
.vj-2-v{--vj-fs:1.15;
  --bg:#111111;--sf:#191919;--sc:#222222;--t1:#eeeeee;--t2:var(--vj-t2);--t3:var(--vj-t3);--ol:#606060;--tap:var(--vj-tap);--hl:#3a3a3a;
  --ac:#C4B8F4;--onac:#1E1A36;--acc:#251F3D;--lk:#8FB2F2;--lkc:#283152;--lkband:#3A4A8C;--sub:#BDB6CF;--subc:#24212E;--mk:#C2AE98;--mkband:#76685A;
  --err:#F2B8B5;--band:#eeeeee;--onband:#111111;--onbandv:rgba(17,17,17,.70);--subband:#6E6491;--bandsel:#D7D5E4;--acband:#4B3AA6;
  --pr:#eeeeee;--onpr:#111111;--fr:#eeeeee;--glow:#8F72E6;--under:var(--bg);--brush:%BAND_D%;--sh:rgba(0,0,0,.55);
  position:absolute;inset:0;display:flex;flex-direction:column;padding-top:24px;box-sizing:border-box;
  font-family:var(--fs);color:var(--t1);-webkit-user-select:none;user-select:none;%F14/20%}
.ph.lt .vj-2-v{--bg:#f9f9f9;--sf:#fcfcfc;--sc:#f0f0f0;--t1:#202020;--t2:var(--vj-t2);--t3:var(--vj-t3);--ol:#bbbbbb;--tap:var(--vj-tap);--hl:#d9d9d9;
  --ac:#4B3AA6;--onac:#fcfcfc;--acc:#F1EEFB;--lk:#3A4A8C;--lkc:#ECEEF7;--lkband:#8FB2F2;--sub:#6E6491;--subc:#EFECF6;--mk:#76685A;--mkband:#C2AE98;
  --err:#B3261E;--band:#202020;--onband:#fcfcfc;--onbandv:rgba(252,252,252,.72);--subband:#BDB6CF;--bandsel:#3A3842;--acband:#C4B8F4;
  --pr:#202020;--onpr:#fcfcfc;--fr:#202020;--glow:#6C46C4;--brush:%BAND_L%;--sh:rgba(0,0,0,.16)}
.vj-2-v.f130{--vj-fs:1.495}
.vj-2-v.wd{padding-top:0}
.vj-2-v *{box-sizing:border-box}
.vj-2-v :where(button){font:inherit;color:inherit;border:0;background:none;padding:0;margin:0;cursor:pointer;text-align:inherit}
.vj-2-v .ic{flex:none}
.vj-2-v [hidden]{display:none!important}
/* 포커스 고리 — 2dp 선 + 2dp 띄움, 1단 글색(고름 보라와 다른 표식) */
.vj-2-v :is(button,[tabindex]):focus-visible,.vj-2-v .kf{outline:1.6px solid var(--fr);outline-offset:1.6px}
.vj-2-v .vj-2-hx:focus-visible,.vj-2-v .vj-2-hx.kf{outline:none}

/* ① 위 막대 — 64dp, 2단 머리(부제가 있는 화면만: 작은 명조 위 줄 + 명조 제목) */
.vj-2-top{flex:none;display:flex;align-items:center;min-height:50.5px;padding:0 3px;background:var(--bg);position:relative;z-index:2}
.vj-2-top .vj-2-ib{width:38px;height:38px;display:grid;place-items:center;color:var(--t1);flex:none;border-radius:50%}
.vj-2-top .tt{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center;min-height:38px;padding:0 3px;border-radius:6.3px}
.vj-2-top .tt small{display:block;font-family:var(--fsr);%F12/16%;letter-spacing:.06em;color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-top .tt b{display:block;font-family:var(--fsr);font-weight:700;%F20/28%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-sv{display:flex;align-items:center;gap:3px;padding:0 6.3px;%F12/16%;color:var(--t2);white-space:nowrap;flex:none}
.vj-2-sv.err{color:var(--err)}
.vj-2-main{position:relative;flex:1;min-height:0;overflow:hidden}

/* ② 육각 알약 — 그림부터 48dp(38px). 주 = primary 면 · 보조 = 3:1 테 · 위험 = 테 + error 글 · 강조 = 테 + accent 글 */
.vj-2-hx{position:relative;display:inline-flex;flex:none;vertical-align:middle;--hb:var(--tap);--hf:var(--under);--ht:var(--t1);--hd:rgba(128,128,128,.55);--tip:11px}
.vj-2-hx>span{position:relative;z-index:2;display:flex;flex:1;padding:1px;background:var(--hb);
  clip-path:polygon(var(--tip) 0,calc(100% - var(--tip)) 0,100% 50%,calc(100% - var(--tip)) 100%,var(--tip) 100%,0 50%)}
.vj-2-hx>span>b{position:relative;flex:1;display:flex;align-items:center;justify-content:center;gap:5px;min-height:36px;padding:3px 23px;background:var(--hf);color:var(--ht);
  font-weight:600;%F14/20%;white-space:nowrap;
  clip-path:polygon(calc(var(--tip) - .5px) 0,calc(100% - var(--tip) + .5px) 0,100% 50%,calc(100% - var(--tip) + .5px) 100%,calc(var(--tip) - .5px) 100%,0 50%)}
.vj-2-hx>span>b::before,.vj-2-hx>span>b::after{content:"";position:absolute;top:50%;width:3.5px;height:3.5px;margin-top:-1.75px;background:var(--hd);transform:rotate(45deg)}
.vj-2-hx>span>b::before{left:10px}.vj-2-hx>span>b::after{right:10px}
.vj-2-hx.pr{--hb:var(--pr);--hf:var(--pr);--ht:var(--onpr);--hd:color-mix(in srgb,var(--onpr) 45%,transparent)}
.vj-2-hx.dg{--ht:var(--err)}
.vj-2-hx.vj-2-hac{--ht:var(--ac)}
.vj-2-hx.off,.vj-2-hx[disabled]{--hb:color-mix(in srgb,var(--t1) 12%,var(--under));--hf:color-mix(in srgb,var(--t1) 12%,var(--under));--ht:color-mix(in srgb,var(--t1) 38%,var(--under));--hd:transparent;cursor:default}
.vj-2-hx.wd,.vj-2-hx.wd>span{width:100%}
.vj-2-hx.vj-2-fab{--tip:13px}.vj-2-hx.vj-2-fab>span>b{min-height:42px;padding:0 21px}.vj-2-hx.vj-2-fab>span>b::before,.vj-2-hx.vj-2-fab>span>b::after{display:none}
/* 육각 포커스 고리 — 모양을 따라: 바깥 육각(고리 색) · 안 육각(바탕 색) · 단추 */
.vj-2-hx::before,.vj-2-hx::after{content:"";position:absolute;display:none;z-index:0}
.vj-2-hx::before{inset:-3.2px;background:var(--fr);clip-path:polygon(calc(var(--tip) + 1px) 0,calc(100% - var(--tip) - 1px) 0,100% 50%,calc(100% - var(--tip) - 1px) 100%,calc(var(--tip) + 1px) 100%,0 50%)}
.vj-2-hx::after{inset:-1.6px;z-index:1;background:var(--under);clip-path:polygon(calc(var(--tip) + .5px) 0,calc(100% - var(--tip) - .5px) 0,100% 50%,calc(100% - var(--tip) - .5px) 100%,calc(var(--tip) + .5px) 100%,0 50%)}
.vj-2-hx:focus-visible::before,.vj-2-hx:focus-visible::after,.vj-2-hx.kf::before,.vj-2-hx.kf::after{display:block}
.vj-2-hx:active>span>b{background:color-mix(in srgb,var(--ht) 10%,var(--hf))}

/* ③ 괘선 사이 알림(앱 스낵바 자리) — 위아래 1px 괘선 + 가운데 마름모 */
.vj-2-rt{position:absolute;left:9.5px;right:9.5px;bottom:9.5px;z-index:7;display:flex;align-items:center;gap:6.3px;padding:6.3px 4.7px 6.3px 12.6px;background:var(--sf);--under:var(--sf)}
.vj-2-rt .rl{position:absolute;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--tap) 12%,var(--tap) 88%,transparent)}
.vj-2-rt .rl.t{top:0}.vj-2-rt .rl.b{bottom:0}
.vj-2-rt .rl::after{content:"";position:absolute;left:50%;top:50%;width:5px;height:5px;margin:-2.5px 0 0 -2.5px;background:var(--t2);transform:rotate(45deg)}
.vj-2-rt>b{flex:1;min-width:0;font-weight:500;%F14/20%}

/* ④ 덮개 · 시트 · 확인 창 · 메뉴 */
.vj-2-dim{position:absolute;inset:0;background:rgba(0,0,0,.32);z-index:5}
.vj-2-sheet{position:absolute;left:0;right:0;bottom:0;z-index:6;background:var(--sf);border-radius:22px 22px 0 0;padding:0 0 9.5px;--under:var(--sf);
  box-shadow:0 -1px 0 var(--hl),0 -6px 18px var(--sh);display:flex;flex-direction:column;max-height:calc(100% - 50px)}
.vj-2-sheet .hdl{display:block;flex:none;width:25.2px;height:3.2px;border-radius:2px;background:var(--t2);opacity:.45;margin:12.6px auto 9.5px}
.vj-2-sheet .scroll{flex:1;min-height:0;overflow:hidden}
.vj-2-st{font-family:var(--fsr);font-weight:700;%F20/28%;padding:0 15.8px}
.vj-2-sq{%F12/16%;color:var(--t2);padding:3px 15.8px 0}
.vj-2-sl{display:flex;align-items:center;gap:7px;padding:12.6px 12.6px 3.2px;%F14/20%;font-weight:600;color:var(--t2)}
.vj-2-sl::before{content:"";width:5px;height:5px;background:var(--t3);transform:rotate(45deg);flex:none}
.vj-2-dlg{position:absolute;left:18.9px;right:18.9px;z-index:6;background:var(--sc);border-radius:22px;padding:18.9px 18.9px 14px;--under:var(--sc);box-shadow:0 12px 32px var(--sh)}
.vj-2-dlg h4{margin:0;font-family:var(--fsr);font-weight:700;%F22/30%}
.vj-2-dlg h4 span{padding:1px 18px 2px 5px;margin-left:-5px;background:var(--brush) 0 80%/100% 74% no-repeat;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.vj-2-dlg p{margin:11px 0 0;%F14/21%;color:var(--t2);white-space:pre-line}
.vj-2-dlg .acts{display:flex;justify-content:flex-end;flex-wrap:wrap;gap:6.3px;margin-top:15.8px}
.vj-2-menu{position:absolute;z-index:6;min-width:150px;background:var(--sf);border-radius:18.9px;padding:6.3px 0;box-shadow:0 3px 10px var(--sh),0 0 0 1px rgba(128,128,128,.10)}
.vj-2-menu.m3{background:var(--sc);border-radius:3.2px}
.vj-2-menu hr{border:0;height:1px;background:var(--hl);margin:3.2px 0}
.vj-2-menu .ml{padding:6.3px 12.6px 3.2px;%F12/16%;color:var(--t2);font-weight:500}
.vj-2-mi{display:flex;align-items:center;gap:9.5px;width:100%;min-height:%R48%;padding:0 12.6px;%F14/20%;font-weight:500;cursor:pointer}
.vj-2-mi .ico{color:var(--t2);display:grid;place-items:center;flex:none}
.vj-2-mi .tx{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-mi .ck{width:19px;display:grid;place-items:center;color:var(--ac);flex:none}
.vj-2-mi.on .tx{font-weight:700}
.vj-2-mi.dg,.vj-2-mi.dg .ico{color:var(--err)}
.vj-2-mi.off{opacity:.38;cursor:default}
.vj-2-mi:active{background:color-mix(in srgb,var(--t1) 8%,transparent)}

/* ⑤ 줄 · 찾기 · 입력칸 · 칩 · 체크 */
.vj-2-lr{display:flex;align-items:center;gap:11px;width:100%;min-height:%R56%;padding:6.3px 12.6px;cursor:pointer}
.vj-2-lr>.ic{color:var(--t2)}
.vj-2-lr .tx{flex:1;min-width:0}
.vj-2-lr .tx b{display:block;%F16/24%;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-lr .tx i{display:block;font-style:normal;%F14/20%;color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-lr:active{background:color-mix(in srgb,var(--t1) 8%,transparent)}
.vj-2-sf{display:flex;align-items:center;gap:9.5px;min-height:44px;border-radius:999px;background:var(--sc);padding:0 12.6px;%F16/24%;color:var(--t2);flex:none}
.vj-2-sf .ic{color:var(--t1)}
.vj-2-sf span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-of{position:relative;display:flex;align-items:center;min-height:44px;border:1px solid var(--tap);border-radius:3.2px;padding:6px 12.6px;%F16/24%;background:var(--under)}
.vj-2-of .lb{position:absolute;left:8px;top:0;transform:translateY(-50%);padding:0 4px;background:var(--under);%F12/16%;color:var(--t2);white-space:nowrap}
.vj-2-of .ph0{color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-of.on{border:1.6px solid var(--ac);padding:5.4px 12px}
.vj-2-of.on .lb{color:var(--ac)}
.vj-2-of .dd{margin-left:auto;color:var(--t1)}
.vj-2-of .stk{display:flex;flex-direction:column;min-width:0;flex:1}
.vj-2-of .stk small{%F12/16%;color:var(--t2)}
.vj-2-cur{display:inline-block;width:1.5px;height:1.05em;background:var(--ac);vertical-align:-.15em;margin:0 1px}
.vj-2-cur.ink{background:var(--t1)}
.vj-2-chips{display:flex;gap:6.3px;flex-wrap:wrap}
.vj-2-chips.vj-2-one{flex-wrap:nowrap;overflow:hidden}
.vj-2-chip{display:inline-flex;align-items:center;gap:5px;flex:none;min-height:38px;padding:0 12.6px;border:1px solid var(--tap);border-radius:6.3px;%F14/20%;font-weight:500;color:var(--t2);white-space:nowrap}
.vj-2-chip .ic{color:var(--t2)}
.vj-2-chip.on{background:var(--subc);border-color:var(--sub);color:var(--sub);font-weight:700;padding-left:9.5px}
.vj-2-chip.on .ic{color:var(--sub)}
.vj-2-ck{width:14.2px;height:14.2px;border:1.6px solid var(--t2);border-radius:2px;display:grid;place-items:center;flex:none;color:var(--onac)}
.vj-2-ck.on{background:var(--ac);border-color:var(--ac)}
.vj-2-ckw{width:38px;height:38px;display:grid;place-items:center;flex:none;margin:0 -6px 0 -9px}

/* ⑥ 고르기 막대(CvSegmented) — 홈 + 고른 칸만 떠 있는 알약. J: 칸 36 → 48dp, 고른 칸 테 3:1 + 굵게 */
.vj-2-seg{display:flex;width:170.4px;background:var(--sc);border-radius:999px;padding:2.4px;gap:1.6px;flex:none}
.vj-2-seg>button{flex:1;min-width:0;min-height:38px;border-radius:999px;border:1px solid transparent;display:grid;place-items:center;%F14/20%;font-weight:500;color:var(--t2);white-space:nowrap;padding:0 6.3px;overflow:hidden;text-overflow:ellipsis}
.vj-2-seg>button.on{background:var(--sf);border-color:var(--tap);color:var(--t1);font-weight:700;box-shadow:0 1px 1.5px rgba(0,0,0,.35)}
.vj-2-seg.full{width:100%}

/* ⑦ 떠 있는 단추 · 아바타 */
.vj-2-fw{position:absolute;right:12.6px;bottom:12.6px;z-index:4;filter:drop-shadow(0 2px 3px var(--sh))}
.vj-2-fw .vj-2-hx{--hf:var(--sf);--under:var(--bg)}
.vj-2-av{width:28.4px;height:28.4px;border-radius:50%;overflow:hidden;flex:none;background:var(--sc);display:grid;place-items:center;box-shadow:0 0 0 1px var(--hl);
  font-family:var(--fsr);font-weight:600;color:var(--t1);font-size:12px}
.vj-2-av svg.art{display:block;width:140%;height:140%;margin:-20% 0 0 -20%}

/* ═══ 원고 ═══ */
.vj-2-bd{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:flex-end;gap:6.3px;padding:0 9.5px 9.5px}
.vj-2-b{position:relative;flex:none;padding:3.2px;border-radius:9.5px}
.vj-2-b.on{box-shadow:inset 0 0 0 1.6px var(--ac)}
.vj-2-b.lift{background:var(--bg);transform:scale(1.01);box-shadow:0 6px 14px var(--sh),0 0 0 1px var(--hl);z-index:4}
.vj-2-b.gone{display:none}
.vj-2-dl{display:flex;gap:7.9px;align-items:flex-start}
.vj-2-dl .cl{flex:1;min-width:0}
.vj-2-nm{display:block;%F14/20%;font-weight:600;margin-bottom:2.4px}
.vj-2-tx{%F16/25%}
.vj-2-dri{border:1.2px dashed var(--ol);border-radius:11px;padding:7.9px 11px;%F14/21%;color:var(--t2)}
.vj-2-sci{background:var(--band);color:var(--onband);padding:9.5px 11px;font-family:var(--fsr);font-weight:600;%F16/24%}
.vj-2-lk{color:var(--lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vj-2-sci .vj-2-lk{color:var(--lkband)}
.vj-2-cp{flex:none;position:relative;z-index:3;border-top:1px solid var(--hl);background:var(--bg);padding:6.3px 9.5px 9.5px;display:flex;flex-direction:column;gap:6.3px}
.vj-2-ctx{display:flex;align-items:center;gap:6.3px;background:var(--sc);border-radius:6.3px;padding:3px 3px 3px 9.5px;--under:var(--sc)}
.vj-2-ctx>.ic{color:var(--t2)}
.vj-2-ctx>b{flex:1;min-width:0;%F14/20%;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-ir{display:flex;align-items:flex-end}
.vj-2-slot{width:44.3px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) .06s}
.vj-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.vj-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center}
.vj-2-who .vj-2-av{width:31.6px;height:31.6px;box-shadow:0 0 0 1.6px var(--bg),0 0 0 3.2px var(--ac)}
.vj-2-att{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;opacity:0;transform:scale(.6);pointer-events:none}
.vj-2-att i{width:34.8px;height:34.8px;border-radius:50%;display:grid;place-items:center;border:1px solid var(--tap);background:var(--sf)}
.vj-2-cp[data-m=dr] .vj-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.vj-2-cp[data-m=dr] .vj-2-att{opacity:1;transform:none;pointer-events:auto}
.vj-2-cp[data-m=sc] .vj-2-slot{width:0;transition-delay:.06s}
.vj-2-cp[data-m=sc] .vj-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
.vj-2-fd{flex:1;min-width:0;min-height:38px;border:1px solid var(--tap);border-radius:19px;background:var(--bg);padding:6px 12.6px;display:flex;align-items:center;%F16/25%;transition:border-radius .24s cubic-bezier(.2,0,0,1)}
.vj-2-fd>span{min-width:0}
.vj-2-fd .pt{display:block;color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-cp[data-m=dr] .vj-2-fd{border:1.2px dashed var(--tap);border-radius:11px}
.vj-2-cp[data-m=sc] .vj-2-fd{border:1.2px solid var(--t1);border-radius:0;font-family:var(--fsr);font-weight:600}
.vj-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6.3px;display:grid;place-items:center;background:var(--sc);color:var(--t2)}
.vj-2-send.go{background:var(--ac);color:var(--onac)}
.vj-2-spk{left:6.3px;bottom:calc(100% - 50px);width:208px}
.vj-2-spk .vj-2-av{width:25.2px;height:25.2px}
.vj-2-spk .vj-2-mi.on .vj-2-av{box-shadow:0 0 0 1.6px var(--sf),0 0 0 3.2px var(--ac)}
.vj-2-empty{position:absolute;left:0;right:0;top:0;padding:31.6px 25.2px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:6.3px}
.vj-2-empty b{font-family:var(--fsr);font-weight:700;%F20/28%}
.vj-2-empty p{margin:0;%F14/21%;color:var(--t2);white-space:pre-line}
.vj-2-empty .act{margin-top:6.3px}

/* 패널(펼친 화면) — 앱 반대 색 띠 280dp */
.vj-2-pp{position:relative;flex:none;width:221px;height:100%;background:var(--band);color:var(--onband);display:flex;flex-direction:column;padding:6.3px 0;--under:var(--band)}
.vj-2-pp .hd{padding:6.3px 12.6px 11px 19px}
.vj-2-pp .hd b{display:block;font-family:var(--fsr);font-weight:700;%F20/28%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-pp .hd i{display:block;width:38px;height:1px;background:var(--mkband);margin-top:6.3px}
.vj-2-pp .sq{display:flex;gap:6.3px;padding:0 12.6px 9.5px}
.vj-2-pp .sq span{flex:1;height:38px;border-radius:9.5px;display:grid;place-items:center;border:1px solid color-mix(in srgb,var(--onband) 50%,var(--band));background:color-mix(in srgb,var(--onband) 4%,var(--band))}
.vj-2-pp .sq span.on{color:var(--mkband)}
.vj-2-pp .vj-2-pfd{display:flex;align-items:center;gap:7.9px;margin:0 12.6px 6.3px;min-height:41px;border-radius:11px;border:1px solid color-mix(in srgb,var(--onband) 50%,var(--band));padding:0 11px;%F16/24%;color:var(--onbandv)}
.vj-2-pp .vj-2-pfd .ic{color:var(--subband)}
.vj-2-pi{position:relative;display:flex;align-items:center;gap:11px;margin:1.6px 7.9px;min-height:%R48%;padding:0 11px;border-radius:9.5px;%F16/24%;font-weight:600}
.vj-2-pi .ic{color:var(--subband)}
.vj-2-pi .t{margin-left:auto;%F12/16%;font-weight:600;color:var(--onbandv)}
.vj-2-pi.cur{background:var(--bandsel);font-weight:800}
.vj-2-pi.cur::before{content:"";position:absolute;left:0;top:7.9px;bottom:7.9px;width:2.4px;border-radius:2px;background:var(--acband)}
.vj-2-pi.cur .ic{color:var(--acband)}
.vj-2-pl{%F12/16%;color:var(--onbandv);padding:9.5px 19px 3px}
.vj-2-pd{position:relative;display:flex;align-items:center;gap:9.5px;margin:0 7.9px;min-height:38px;padding:0 11px;border-radius:9.5px;%F14/20%;font-weight:500}
.vj-2-pd em{font-style:normal;font-family:var(--fsr);font-weight:700;color:var(--mkband);width:12px;text-align:right;flex:none}
.vj-2-pd .tl{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-pd .w{width:7px;height:7px;border-radius:50%;background:var(--glow);box-shadow:0 0 0 1.5px var(--mkband);flex:none}
.vj-2-pd.cur{background:var(--bandsel);font-weight:800}
.vj-2-pd.cur::before{content:"";position:absolute;left:0;top:7px;bottom:7px;width:2.4px;border-radius:2px;background:var(--acband)}
.vj-2-pp .sc2{flex:1;min-height:0;overflow:hidden}
.vj-2-pp .ft{border-top:1px solid color-mix(in srgb,var(--onband) 18%,var(--band));padding-top:3px}
.vj-2-wrow{display:flex;height:100%}
.vj-2-wcol{position:relative;flex:1;min-width:0;display:flex;flex-direction:column}

/* ═══ 추리 보드 ═══ */
.vj-2-cv{position:absolute;inset:0;background-color:var(--bg);background-image:radial-gradient(circle,var(--hl) .9px,transparent 1.1px);background-size:18.9px 18.9px;background-position:9px 9px;overflow:hidden}
.vj-2-ln{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
.vj-2-ln path{fill:none;stroke:var(--sub);stroke-width:1.6;stroke-linecap:round}
.vj-2-ln polygon{fill:var(--sub)}
.vj-2-ln .ft path{stroke-dasharray:3.9 3.2}
.vj-2-ln .strong path{stroke-width:2.4}
.vj-2-ln .new{opacity:0}
.vj-2-ln .new.on{opacity:1;transition:opacity .15s linear}
.vj-2-n{position:absolute;display:flex;align-items:center;gap:7.9px;padding:0 9.5px;border-radius:9.5px;background:var(--sf);border:1px solid var(--tap);cursor:pointer;z-index:1}
.vj-2-n>.ic{color:var(--t2)}
.vj-2-n .c{min-width:0;flex:1;line-height:1}
.vj-2-n .c b{display:block;font-family:var(--fsr);font-weight:700;%F15/19%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-n .c i{display:block;font-style:normal;%F11/16%;color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-n.memo{display:block;padding:6.3px 9.5px;border-radius:6.3px;background:var(--sc);%F14/21%;overflow:hidden}
.vj-2-n.on{border:2.4px solid var(--ac);background:var(--acc);padding:0 8.3px}
.vj-2-n.memo.on{padding:5.1px 8.3px}
.vj-2-n.foot{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;padding:3.5px 7.9px;border-radius:4.7px;background:var(--sf);border:1px dashed var(--tap);%F12/16%;overflow:hidden;text-align:left}
.vj-2-n.foot.on{border:2.4px dashed var(--ac);background:var(--acc);padding:2.1px 6.5px}
.vj-2-n.miss{border:1px dashed var(--tap);background:var(--sf)}
.vj-2-n.miss .c b{color:var(--t2)}
.vj-2-n.drag{box-shadow:0 8px 16px var(--sh);transform:translateY(-2px)}
.vj-2-el{position:absolute;z-index:2;transform:translate(-50%,-50%);background:var(--sf);border:1px solid var(--hl);border-radius:999px;padding:1px 6.3px;color:var(--lk);%F11/16%;font-weight:500;white-space:nowrap;pointer-events:none}
.vj-2-el.st{font-weight:700}
.vj-2-el.new{opacity:0}.vj-2-el.new.on{opacity:1;transition:opacity .15s linear}
.vj-2-tr{position:absolute;left:9.5px;right:9.5px;top:6.3px;display:flex;align-items:center;gap:6.3px;z-index:2}
.vj-2-tr .sp{flex:1}
.vj-2-tr .vj-2-hx>span>b{padding:3px 16px 3px 18px}
.vj-2-tr .vj-2-hx>span>b::before,.vj-2-tr .vj-2-hx>span>b::after{display:none}
.vj-2-bar{position:absolute;left:9.5px;right:9.5px;bottom:9.5px;z-index:4;background:var(--sf);border:1px solid var(--hl);border-radius:14.2px;padding:6.3px;box-shadow:0 2px 6px var(--sh)}
.vj-2-bar .hd{%F14/20%;font-weight:600;padding:1.6px 4.7px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-bar .rw{display:flex;gap:6.3px;margin-top:4.7px}
.vj-2-ac{flex:1;min-width:0;min-height:%R56%;border-radius:11px;background:var(--sc);border:1px solid var(--tap);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1.6px;padding:3px 1px;cursor:pointer}
.vj-2-ac span{max-width:100%;%F11/16%;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-ac.pr{background:var(--pr);border-color:var(--pr);color:var(--onpr)}
.vj-2-ac.off{color:color-mix(in srgb,var(--t2) 38%,var(--sc));border-color:color-mix(in srgb,var(--tap) 38%,var(--sc));cursor:default}
.vj-2-lb{position:absolute;left:9.5px;right:9.5px;top:9.5px;z-index:3;display:flex;align-items:center;gap:4.7px;background:var(--sc);border:1.6px solid var(--ac);border-radius:9.5px;padding:3px 3px 3px 11px;--under:var(--sc)}
.vj-2-lb>span{flex:1;min-width:0;%F14/21%;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.vj-2-pair{display:flex;align-items:center;gap:6.3px;padding:9.5px 15.8px 0;%F16/24%;font-weight:600}
.vj-2-pair span{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-pair i{font-style:normal;color:var(--t2);font-weight:400}
.vj-2-q{padding:6.3px 15.8px 0;%F14/21%;color:var(--t2)}
.vj-2-pad{padding:0 15.8px}
.vj-2-ft{display:flex;align-items:center;gap:6.3px;padding:11px 12.6px 0}
.vj-2-ft .sp{flex:1}
.vj-2-side{position:relative;flex:none;width:181px;height:100%;background:var(--sf);border-left:1px solid var(--hl);padding:12.6px 11px;display:flex;flex-direction:column;gap:6.3px;--under:var(--sf)}
.vj-2-side .shd{display:flex;align-items:center;gap:7.9px;padding-bottom:4.7px}
.vj-2-side .shd .ic{color:var(--t2)}
.vj-2-side .shd b{display:block;font-family:var(--fsr);font-weight:700;%F20/28%}
.vj-2-side .shd small{display:block;%F12/16%;color:var(--t2)}
.vj-2-side .vj-2-sl{padding:9.5px 0 0}
.vj-2-cn{display:flex;align-items:center;gap:6.3px;min-height:38px;%F14/20%}
.vj-2-cn .t{flex:1;min-width:0;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-cn .l{color:var(--lk);text-decoration:underline;text-underline-offset:2px}
.vj-2-cn .e{width:38px;height:38px;display:grid;place-items:center;color:var(--t2);border-radius:50%;flex:none}

/* ═══ 위키 ═══ */
.vj-2-wl{position:absolute;inset:0;padding:3px 12.6px 0;display:flex;flex-direction:column;gap:7.9px;overflow:hidden}
.vj-2-wl>*{flex:none}
.vj-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:7.9px}
.vj-2-grid.c3{grid-template-columns:1fr 1fr 1fr}
.vj-2-card{background:var(--sf);border:1px solid var(--tap);border-radius:12.6px;padding:9.5px;display:flex;flex-direction:column;gap:3.2px;box-shadow:0 1px 1px var(--sh);cursor:pointer;min-width:0}
.vj-2-card .hd{display:flex;align-items:center;gap:6.3px;min-width:0}
.vj-2-card .hd span{%F12/16%;font-weight:500;color:var(--sub);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-card .ti{display:flex;align-items:center;gap:3px;margin-top:1.6px;min-width:0}
.vj-2-card .ti b{font-family:var(--fsr);font-weight:700;%F17/23%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-card .ti .ic{color:var(--mk)}
.vj-2-card .ds{%F14/20%;color:var(--t2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:calc(var(--vj-fs) * 31.6px)}
.vj-2-card .af{display:flex;align-items:center;gap:3px;height:15.8px;%F12/16%;color:var(--t2);white-space:nowrap;overflow:hidden}
.vj-2-pt{width:25.2px;height:25.2px;border-radius:50%;overflow:hidden;flex:none;background:var(--sc)}
.vj-2-pt svg.art{display:block;width:140%;height:140%;margin:-20% 0 0 -20%}
.vj-2-bdg{width:25.2px;height:25.2px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--sc);color:var(--t2)}
.vj-2-wl .vj-2-empty{position:relative;padding:18.9px 12.6px}
.vj-2-dh{display:flex;gap:11px;align-items:flex-start;padding:6.3px 12.6px}
.vj-2-dh .big{width:56.8px;height:56.8px;border-radius:50%;overflow:hidden;flex:none;background:var(--sc)}
.vj-2-dh .big svg.art{display:block;width:140%;height:140%;margin:-20% 0 0 -20%}
.vj-2-dh .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
.vj-2-dh h3{margin:0;font-family:var(--fsr);font-weight:700;%F26/34%;display:flex;align-items:center;gap:4px}
.vj-2-dh h3 .ic{color:var(--mk)}
.vj-2-dh .s{%F16/24%;color:var(--t2)}
.vj-2-dh .a{display:flex;align-items:center;gap:5px;min-height:38px;%F14/20%;color:var(--t2)}
.vj-2-dh .a .vj-2-lk{font-weight:600}
.vj-2-kc{display:flex;background:var(--sc);border-radius:999px;padding:2.4px;gap:1.6px}
.vj-2-kc>button{flex:1;min-width:0;min-height:38px;border-radius:999px;border:1px solid transparent;display:grid;place-items:center;%F13/18%;font-weight:600;color:var(--t2);white-space:nowrap;overflow:hidden;text-overflow:clip}
.vj-2-kc>button.on{background:var(--sf);border-color:var(--tap);color:var(--t1);font-weight:800}
.vj-2-form{display:flex;flex-direction:column;gap:12.6px;padding:9.5px 15.8px 0}
.vj-2-btns{display:flex;gap:7.9px}
.vj-2-btns .vj-2-hx{flex:1}
.vj-2-btns .vj-2-hx>span{width:100%}
.vj-2-kb{flex:none;height:150px;background:var(--sc);border-top:1px solid var(--hl);display:grid;place-items:center;%F12/16%;color:var(--t2)}

/* 움직임 — 앱 CvMotion. 시트 오름 450 강조 감속(M3 기본 시트는 앱이 길이를 정하지 않음 — 근사) · 덮개 200 / 150(Backdrop.kt) · 창 300 · 메뉴 150 */
.vj-2-pg .vj-2-dim.in{animation:vj2fade .2s linear both}
.vj-2-pg .vj-2-sheet.in{animation:vj2up .45s cubic-bezier(.05,.7,.1,1) both}
.vj-2-pg .vj-2-dlg.in{animation:vj2pop .3s cubic-bezier(.05,.7,.1,1) both}
.vj-2-pg .vj-2-menu.in{animation:vj2fade .15s cubic-bezier(.2,0,0,1) both}
.vj-2-pg .vj-2-rt.in{animation:vj2fade .15s linear both}
.vj-2-pg .vj-2-rt.in .rl{animation:vj2rule .3s cubic-bezier(.2,0,0,1) both}
@keyframes vj2fade{from{opacity:0}to{opacity:1}}
@keyframes vj2up{from{transform:translateY(100%)}to{transform:none}}
@keyframes vj2pop{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:none}}
@keyframes vj2rule{from{clip-path:inset(0 50%)}to{clip-path:inset(0 0)}}
/* 동작 줄이기(앱 Cv.reducedMotion) = 투명도 150만, 칸 줄어듦 · 화자 고리 퍼짐 없음 */
.vj-2-pg.vj-2-rm .vj-2-sheet.in,.vj-2-pg.vj-2-rm .vj-2-dlg.in{animation:vj2fade .15s linear both}
.vj-2-pg.vj-2-rm .vj-2-rt.in .rl{animation:none}
.vj-2-pg.vj-2-rm .vj-2-slot,.vj-2-pg.vj-2-rm .vj-2-slot>*,.vj-2-pg.vj-2-rm .vj-2-fd{transition:none}
@media (prefers-reduced-motion:reduce){.vj-2-pg .vj-2-sheet.in,.vj-2-pg .vj-2-dlg.in{animation:vj2fade .15s linear both}.vj-2-pg .vj-2-slot,.vj-2-pg .vj-2-slot>*,.vj-2-pg .vj-2-fd{transition:none}}
/* 그림 밑 조작 단추 */
.vj-2-ctl{display:flex;gap:8px;flex-wrap:wrap;margin-top:6px}
.vj-2-ctl button{font:12px var(--fs);border:1px solid var(--ln,#999);background:none;color:inherit;padding:4px 10px;border-radius:14px;cursor:pointer}
.vj-2-ctl button[aria-pressed=true]{background:var(--ink,#222);color:var(--bg,#fff)}
/* ── 큰 효과 무대(앱 셰이더 원본 · dm 묶음) — 덮개는 평소 투명, 재생 중에만 ── */
.vj-2-v .lqt{position:absolute;inset:0}
.vj-2-v .lqt .trL{overflow:hidden;isolation:isolate}
.vj-2-v .lqt .vj-2-ed{position:absolute;inset:0;display:flex;flex-direction:column;background:var(--bg)}
.vj-2-v .lqt.vj-2-wv .trB{clip-path:inset(100% 0 0 0)}
.vj-2-v .lqm6{position:absolute;pointer-events:none;z-index:4;opacity:0;transition:opacity .15s linear}
.vj-2-v .lqm6.vj-2-on{opacity:1;transition:none}
.vj-2-v .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%}
.vj-2-v .lqm6 [data-a]{position:absolute}
/* 사건 해결 띠(앱 CaseSolvedBand 220dp, 문서 칸 가운데) */
.vj-2-band{position:absolute;left:0;right:0;top:50%;height:173.6px;margin-top:-86.8px;z-index:6;opacity:0;pointer-events:none;background:#111111}
.vj-2-band.live{pointer-events:auto;cursor:pointer}
.vj-2-band .st6{position:absolute;inset:0}
.vj-2-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%}
.vj-2-band .lqm6{opacity:1;inset:0}
/* 기밀 서고(앱 LibraryLists.kt 265–345) */
.vj-2-vlk{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;background:var(--bg)}
.vj-2-seal{width:138.9px;height:138.9px;display:block;flex:none}
.vj-2-seal:not(.on){background:radial-gradient(circle,#8b1e2b 0 56%,transparent 58%)}
.vj-2-vlk .vj-2-empty{position:relative;padding:6.3px 25.2px 40px}
.vj-2-vls{position:absolute;inset:0;background:var(--bg)}
.vj-2-vn{display:flex;gap:7.9px;margin:3.2px 12.6px 6.3px;padding:7.9px 9.5px;border-radius:9.5px;background:var(--acc);%F13/19%}
.vj-2-vn .ic{color:var(--ac);flex:none;margin-top:1px}
.vj-2-prow{display:flex;align-items:center;gap:11px;margin:0 12.6px;padding:7.9px 3.2px}
.vj-2-prow .cov{width:37.9px;height:50.5px;flex:none;border-radius:3px;background:var(--sc);box-shadow:inset 0 0 0 1px var(--ol)}
.vj-2-prow .tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:1.6px}
.vj-2-prow b{font-family:var(--fsr);font-weight:700;%F16/22%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vj-2-prow i{font-style:normal;%F12/16%;color:var(--t2)}
.vj-2-prow .vj-2-ib{width:38px;height:38px;display:grid;place-items:center;color:var(--t1);flex:none;border-radius:50%}
.vj-2-prow small{%F12/16%;color:var(--t3)}
"""
CSS = re.sub(r"%F(\d+(?:\.\d+)?)(?:/(\d+(?:\.\d+)?))?%", _f, CSS)
CSS = re.sub(r"%R(\d+(?:\.\d+)?)%", _r, CSS)
CSS = CSS.replace("%BAND_D%", BAND_D).replace("%BAND_L%", BAND_L)


# ═════════════════════ 공통 부품 ═════════════════════
def fig(body, dark=True, cls="", label="", sub="", ctl=False, runs=None):
    f = phone(body, "ink", dark, cls=f"v4 v4g-ink vj-2-pg{(' ' + cls) if cls else ''}", label=label, sub=sub)
    if ctl:
        f = f.replace("</figcaption>", ctl_html(ctl, runs) + "</figcaption>", 1)
    return f


def wfig(body, label, sub, h=500, w=750, dark=True, cls="", ctl=False):
    f = wide(body, "ink", dark, label=label, sub=sub, h=h, w=w).replace(
        'class="pf wide"', f'class="pf wide v4 v4g-ink vj-2-pg{(" " + cls) if cls else ""}"', 1)
    if ctl:
        f = f.replace("</figcaption>", ctl_html(ctl) + "</figcaption>", 1)
    return f


def ctl_html(kind, runs=None):
    b = '<button type="button" data-vj2="rm" aria-pressed="false">동작 줄이기</button>'
    for k, lab in (runs or ()):
        b += f'<button type="button" data-vj2run="{k}">{lab}</button>'
    if kind == "reset":
        b += '<button type="button" data-vj2="reset">처음으로</button>'
    return f'<div class="vj-2-ctl">{b}</div>'


def wrap(inner, cls=""):
    return f'<div class="vj-2-v{(" " + cls) if cls else ""}">{inner}</div>'


IC.setdefault("vj2_sync", '<path d="M19 12a7 7 0 0 1-12 4.9M5 12a7 7 0 0 1 12-4.9"/><path d="M17 3.5v3.6h-3.6M7 20.5v-3.6h3.6"/>')
SAVE = {"저장됨": ("vj2_cloud", ""), "저장 중": ("vj2_sync", ""), "저장 실패": ("vj2_err", "err")}


def save_html(state="저장됨"):
    i, c = SAVE[state]
    return f'<span class="vj-2-sv{(" " + c) if c else ""}">{ic(i, 13, 1.6)}{state}</span>'


def tbar(title, sub="", lead="menu", right=(), save="저장됨", rename=False):
    """앱 CvTopBar — J 2단 머리: 부제(앱은 제목 아래)를 작은 명조 위 줄로. 루트 화면은 한 줄."""
    ld = f'<button class="vj-2-ib" aria-label="{"뒤로" if lead == "back" else "사이드 패널 열기"}">{ic(lead, 19, 1.6)}</button>' if lead else '<span style="width:9.5px;flex:none"></span>'
    tt = (f"<small>{sub}</small>" if sub else "") + f"<b>{title}</b>"
    tag = 'button aria-label="장 제목 수정"' if rename else "span"
    rt = ""
    for r in right:
        name, cls, lab = (r + ("", ""))[:3] if isinstance(r, tuple) else (r, "", "")
        rt += f'<button class="vj-2-ib{(" " + cls) if cls else ""}" aria-label="{lab}">{ic(name, 19, 1.6)}</button>'
    return f'<div class="vj-2-top">{ld}<{tag} class="tt">{tt}</{tag.split()[0]}>{save_html(save) if save else ""}{rt}</div>'


def hx(label, kind="", icon=None, attrs="", cls=""):
    i = ic(icon, 16, 1.7) if icon else ""
    c = " ".join(x for x in ("vj-2-hx", kind, cls) if x)
    return f'<button class="{c}" {attrs}><span><b>{i}{label}</b></span></button>'


def fab(label):
    """앱 CvFab — + 만 보이고 이름은 읽어 주기. J = 육각 56dp(3:1 테)."""
    return f'<span class="vj-2-fw"><button class="vj-2-hx vj-2-fab" aria-label="{label}"><span><b>{ic("plus", 20, 1.8)}</b></span></button></span>'


def notice(text, action="되돌리기", style="", hidden=False, cls=""):
    st = f' style="{style}"' if style else ""
    ac = hx(action, "vj-2-hac", attrs="data-undo") if action else ""
    return (f'<div class="vj-2-rt{(" " + cls) if cls else ""}"{st}{" hidden" if hidden else ""} role="status">'
            f'<i class="rl t"></i><i class="rl b"></i><b>{text}</b>{ac}</div>')


def mi(label, icon, cls="", attrs="", end=""):
    return (f'<button class="vj-2-mi{(" " + cls) if cls else ""}" {attrs}><span class="ico">{ic(icon, 19, 1.6)}</span>'
            f'<span class="tx">{label}</span>{end}</button>')


def lrow(title, sub="", icon=None, attrs="", lead=""):
    ico = lead or (ic(icon, 19, 1.6) if icon else "")
    sb = f"<i>{sub}</i>" if sub else ""
    return f'<button class="vj-2-lr" {attrs}>{ico}<span class="tx"><b>{title}</b>{sb}</span></button>'


def sfield(ph, style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="vj-2-sf"{st}>{ic("search", 19, 1.6)}<span>{ph}</span></div>'


def dlg(title, body, ok="삭제", top=150, hidden=False, cls="", kf=False):
    h = " hidden" if hidden else ""
    return (f'<div class="vj-2-dlg{(" " + cls) if cls else ""}" role="alertdialog" style="top:{top}px"{h}><h4><span>{title}</span></h4><p data-pv>{body}</p>'
            f'<div class="acts">{hx("취소", attrs="data-a=no", cls="kf" if kf else "")}{hx(ok, "dg", attrs="data-a=yes")}</div></div>')


def empty_(title, body, action=""):
    a = f'<div class="act">{action}</div>' if action else ""
    return f'<div class="vj-2-empty"><b>{title}</b><p>{body}</p>{a}</div>'


def chip(label, on=False, icon=None, attrs=""):
    lead = ic("vj2_check", 17, 2) if on else (ic(icon, 17, 1.6) if icon else "")
    return f'<button class="vj-2-chip{" on" if on else ""}" aria-pressed="{"true" if on else "false"}" {attrs}>{lead}{label}</button>'


def table(rows):
    return ref_table(rows, head=("항목", "J", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


def spec_table(rows):
    return ref_table(rows, head=("부품", "크기 dp · sp(→ 300 틀 px, J 115%)", "색 · 대비(앱 / J)", "움직임 · 상태"))


def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과(잰 값)", "비고"))


def notes(ref, sp, rv, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — J · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(ref)
            + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(sp)
            + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함</h3>' + review_table(rv) + extra)


def panel(cur_dest="원고", cur_ch=None, cur_doc=None):
    """앱 ProjectPanel — 반대 색 띠 · 지금 = bandSelection + accentOnBand 3dp 막대 + 굵게(앱 그대로). J: 네모 40 → 48dp, 글 115%."""
    def item(icon, label, end=""):
        c = " cur" if label == cur_dest else ""
        return f'<button class="vj-2-pi{c}" role="tab" aria-selected="{"true" if c else "false"}">{ic(icon, 17, 1.6)}<span>{label}</span>{end}</button>'
    chs = "".join(f'<button class="vj-2-pd{" cur" if i == cur_ch else ""}" data-vj2ch="{i}"><em>{i + 1}</em><span class="tl">{t}</span>'
                  f'{"<span class=w aria-label=쓰는&nbsp;중></span>" if i == 1 else ""}</button>'
                  for i, (t, _) in enumerate(M.CHAPTERS))
    docs = "".join(f'<button class="vj-2-pd{" cur" if t == cur_doc else ""}"><span class="tl">{t}</span></button>'
                   for t in ("에드먼드 그레이", "은 식기 도난", "실버리움"))
    return ('<div class="vj-2-pp"><div class="hd"><b>은빛 궁전의 밤</b><i></i></div>'
            f'<div class="sq"><span>{ic("book", 17, 1.6)}</span><span>{ic("set", 17, 1.6)}</span><span class="on">{ic("vj2_starf", 16, 1.2)}</span></div>'
            f'<div class="vj-2-pfd">{ic("search", 17, 1.6)}<span>이 프로젝트 검색</span></div>'
            + item("vj2_dash", "개요") + item("vj2_note", "원고") + item("vj2_tree", "추리 보드") + item("wiki", "위키")
            + item("vj2_staro", "즐겨찾기", '<span class="t">2</span>')
            + f'<div class="sc2"><div class="vj-2-pl">장</div>{chs}<div class="vj-2-pl">최근 위키 문서</div>{docs}</div>'
            + f'<div class="ft">{item("vj2_tune", "앱 설정")}</div></div>')


# ═════════════════════ 원고 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="vj-2-av"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="vj-2-lk">\1</span>', t)


def block(b, cls=""):
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="vj-2-dl">{av(who)}<div class="cl"><span class="vj-2-nm">{who}</span>'
                 f'<div class="vj-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="vj-2-dri">{linked(text)}</div>'
    else:
        inner = f'<div class="vj-2-sci">{linked(text)}</div>'
    return f'<div class="vj-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def blocks(sel=None, lift=None, extra=""):
    out = []
    for b in BLOCKS:
        c = " ".join(x for x, ok in (("on", b[0] == sel), ("lift", b[0] == lift)) if ok)
        out.append(block(b, c))
    return f'<div class="vj-2-bd">{"".join(out)}{extra}</div>'


def save_host(top=24, dark=True):
    """앱 SaveMoment 덮개(Editor.kt 625–636) — 위 막대 위, 밑선 = 「저장됨」 아래 2dp(자리는 JS가 잼)."""
    return (f'<div class="lqm6 vj-2-svh" data-mo="save" data-grp="vj2" style="left:0;right:0;top:{top}px;height:51px;{INK if dark else INK_LT}">'
            '<i data-a="line"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')


def ed_head(save="저장됨"):
    return tbar("사라진 은 식기", sub="원고", lead="back", save=save, rename=True)


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, spk="", kf=None):
    c = ""
    if ctx:
        k, label, act = ctx
        c = (f'<div class="vj-2-ctx">{ic("pen" if k == "edit" else "vj2_ins", 16, 1.6)}<b>{label}</b>'
             f'{hx(act, cls="kf" if kf == "ctx" else "")}</div>')
    seg = "".join(f'<button role="tab" aria-selected="{"true" if m == mode else "false"}" class="{"on" if m == mode else ""}{" kf" if kf == m else ""}" data-m="{m}">{n}</button>'
                  for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = (f'<span>{text}<span class="vj-2-cur ink"></span></span>' if text else f'<span class="pt">{ph}</span>')
    send = "vj-2-send go" if text else "vj-2-send"
    lab = "수정 내용 저장" if (ctx and ctx[0] == "edit") else "보내기"
    return (f'<div class="vj-2-cp" data-m="{mode}">{spk}{c}<div class="vj-2-seg" role="tablist">{seg}</div>'
            f'<div class="vj-2-ir"><div class="vj-2-slot"><button class="vj-2-who" data-a="who" aria-label="화자 변경 (지금 {who})">{av(who)}</button>'
            f'<button class="vj-2-att" data-a="att" aria-label="문서 연결"><i>{ic("clip", 18, 1.6)}</i></button></div>'
            f'<div class="vj-2-fd">{fd}</div><button class="{send}" aria-label="{lab}">{ic("vj2_send", 17, 1.6)}</button></div></div>')


def speaker_menu(current="리안", hidden=False):
    def person(n):
        on = n == current
        ck = f'<span class="ck">{ic("vj2_check", 17, 2)}</span>' if on else '<span class="ck"></span>'
        return (f'<button class="vj-2-mi{" on" if on else ""}" data-who="{n}"><span class="ico">{av(n)}</span>'
                f'<span class="tx">{n}</span>{ck}</button>')
    rows = ('<div class="ml">이 장의 화자 · 최근 쓴 순</div>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<hr><div class="ml">인물</div>' + person("왕비 엘리너")
            + '<hr>' + mi("이름 없음", "vj2_noname", attrs='data-who=""') + mi("새 인물…", "vj2_padd"))
    return f'<div class="vj-2-menu vj-2-spk"{" hidden" if hidden else ""}>{rows}</div>'


def doc_sheet(hidden=True, cls=""):
    pages = [("동쪽 회랑", "장소 · 식기장으로 이어지는 복도.", "place"),
             ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "person"),
             ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "place"),
             ("실버리움", "용어 · 녹으면 틈으로 스미는 은.", "book")]
    rows = "".join(lrow(t, s, icon=i, attrs=f'data-pick="{t}"') for t, s, i in pages)
    chs = lrow("연회의 밤", "장 · 블록 31", icon="book", attrs='data-pick="연회의 밤"')
    return (f'<div class="vj-2-sheet{(" " + cls) if cls else ""}" style="top:150px" role="dialog"{" hidden" if hidden else ""}><span class="hdl"></span>'
            '<div class="vj-2-st">문서 연결</div>'
            '<div class="vj-2-sq">선택한 문서 이름이 [[이름]]으로 들어가요. 블록에서 누르면 그 문서가 열려요.</div>'
            + sfield("문서 이름 검색", style="margin:6.3px 12.6px 0")
            + f'<div class="scroll"><div class="vj-2-sl">위키</div>{rows}<div class="vj-2-sl">원고</div>{chs}</div></div>')


def block_menu():
    return ('<div class="vj-2-menu vj-2-bm in" style="left:44px;bottom:14px;width:196px">'
            + mi("수정", "pen") + mi("지침으로 변경", "vj2_swap") + mi("장면으로 변경", "vj2_swap")
            + mi("위로 옮기기", "vj2_up") + mi("아래로 옮기기", "vj2_down") + mi("아래에 삽입", "vj2_ins")
            + "<hr>" + mi("삭제", "trash", "dg") + "</div>")


def ed_live():
    b = wrap(ed_head() + '<div class="vj-2-main">' + blocks() + '</div>'
             + composer("dl", "리안", spk=speaker_menu(hidden=True))
             + '<div class="vj-2-dim" hidden></div>' + doc_sheet() + save_host())
    return fig(b, cls="vj-2-mlive", ctl="reset", runs=(("send", "보내기 → 저장 물결"),),
               label="① 기본 — 장 편집기 · 보내기 → 저장 물결 (눌러 보기)",
               sub="구성 · 순서는 앱 그대로(Blocks.kt 174–199 · Composer.kt 117–343). J가 바꾼 것: 글 115%(대사 16 → 18.4sp), 고르기 막대 칸 36 → 48dp, 입력칸 · 클립 테 3 : 1, 위 막대 2단 머리(「원고」를 위 줄로). "
                   "링크 = 남청 글 + 밑줄(앱 그대로 — 색만으로 구분하지 않음). 대사 · 지침 · 장면을 누르면 왼쪽 칸이 초상 → 클립 → 없음(앱 200 · 240ms, 동작 줄이기면 즉시). "
                   "초상 → 화자 메뉴(지금 화자 = 보라 ✓ + 굵게 + 보라 고리), 지침의 클립 → 「문서 연결」 시트 → 줄을 누르면 [[이름]]이 입력칸에. Tab 키로 옮기면 포커스 고리(2dp + 2dp 띄움). "
                   "입력칸을 누르면 예시 글이 들어가고, 보내기 → 블록이 붙음 → 「저장 중」 → 「저장됨」 밑선에 은 방울이 떨어져 퍼짐(앱 저장 물결 900ms, 셰이더 원본 — Editor.kt 588–636 · Moments.kt 58). "
                   "이 화면의 큰 효과는 이것 하나. 「동작 줄이기」를 켜면 물결 없이 「저장됨」 글자만(앱 fx.live 아님, 끝 그림 ⑨).")


def ed_menu():
    # 앱 DropdownMenu는 창 위에 뜨는 팝업 — 블록 아래 자리가 모자라면 입력 묶음 위까지 덮는다
    b = wrap(ed_head() + '<div class="vj-2-main">' + blocks(lift="b4") + '</div>' + composer("dl", "리안") + block_menu())
    return fig(b, label="② 메뉴 — 블록을 길게 → 블록 메뉴",
               sub="길게 누른 블록이 1.01배 들리고(앱 그림자 8dp) 그 아래에 메뉴: 수정 · (지금 종류 빼고) 지침으로 · 장면으로 변경 · 위로 · 아래로 옮기기 · 아래에 삽입 · 괘선 · 삭제(Editor.kt 642–669). "
                   "줄 48dp → J 55dp(글 115%만큼), 아이콘 24dp. 삭제 = 붉은 글 + 붉은 아이콘 + 「삭제」 글(색만으로 구분하지 않음 — 앱 그대로). 메뉴 150ms 투명도(근사). "
                   "누름 = 1단 글색 8% 면. 메뉴 면 = surface · 모서리 24dp · 그림자(앱 Editor.kt 653 · 테 없음) — 메뉴 줄은 테가 없는 목록이라 3 : 1 테 규칙 밖.")


def ed_sheet():
    b = wrap(ed_head() + '<div class="vj-2-main">' + blocks() + '</div>' + composer("dr", "리안")
             + '<div class="vj-2-dim in"></div>' + doc_sheet(hidden=False, cls="in").replace('style="top:150px"', 'style="top:120px"', 1))
    return fig(b, label="③ 시트 — 지침 → 클립 → 「문서 연결」",
               sub="앱 Pickers.kt 153–211 그대로: 제목 · 안내 한 줄 · 찾기 칸(56dp, 둥근 surfaceContainer) · 묶음 「위키」 「원고」 · ListRow(56dp → J 64dp, 아이콘 · 제목 16sp · 설명 14sp). 주 단추 없음(고르면 바로 닫힘). "
                   "J: 묶음 머리 앞 ◆(3단 글색), 설명 글 #b4b4b4(#191919 위 8.48). 시트 오름 450ms 강조 감속(M3 기본 — 앱이 길이를 정하지 않음, 근사), 덮개 검정 .32 · 200ms. 동작 줄이기면 투명도 150.")


def ed_confirm():
    p = M.preview(BLOCKS[8])
    d = dlg("블록을 삭제할까요?", f"「{p}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.", top=190, cls="in")
    b = wrap(ed_head() + '<div class="vj-2-main">' + blocks() + '</div>' + composer("dl", "리안")
             + '<div class="vj-2-dim in" data-dim></div>' + d
             + notice("블록을 삭제했어요", style="bottom:122px", hidden=True))
    return fig(b, cls="vj-2-mconf", ctl="reset",
               label="④ 확인 창 — 블록 메뉴 「삭제」 → 확인 → 괘선 알림 (눌러 보기)",
               sub="글은 앱 그대로(Editor.kt 534–544). J: 제목 뒤 남청 붓질 띠(4판 문법 — 이 변형에서 띠는 확인 창 제목 한 곳), 단추 = 육각 48dp(앱 글자 단추 40dp → 커짐), 「취소」 왼쪽 · 「삭제」 오른쪽 자리 그대로. "
                   "「삭제」 → 블록이 빠지고 아래 괘선 알림 「블록을 삭제했어요 · 되돌리기」(앱 스낵바 자리, 367–368) → 「되돌리기」 → 블록이 돌아옴. 창 300ms 강조 감속 · 알림 괘선 300ms 표준(앱 스낵바 기본, 근사).")


def ed_empty():
    em = empty_("첫 블록을 써 보세요", "아래 입력란에 쓰고 보내기를 누르세요.\n프로필을 누르면 화자를 변경할 수 있어요.")
    b = wrap(tbar("왕비의 편지", sub="원고", lead="back") + f'<div class="vj-2-main">{em}</div>' + composer("dl", "리안"))
    return fig(b, label="⑤ 빈 상태 — 블록이 없는 장",
               sub="앱 EmptyEditor(Editor.kt 672–699): 제목 titleLarge + 안내 두 줄(인물이 여럿일 때 글). 그림 · 아이콘 없음(앱 EmptyState). "
                   "J: 제목 20 → 23sp, 안내 14 → 16sp · 2단 글 #b4b4b4(9.11). 입력 묶음은 앱처럼 바로 쓸 수 있게 열려 있고 보내기는 글이 없어 끔(surfaceContainer 면).")


def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = wrap(ed_head() + '<div class="vj-2-main">' + blocks(sel="b5") + '</div>'
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt, kf="ctx"))
    return fig(b, dark=False, label="⑥ 밝게 — 블록 메뉴 「수정」 뒤(수정 중) · 포커스 고리",
               sub="고친 블록 = 보라 테(앱 1.5 → J 2dp), 입력 묶음 위 「수정 중 · 취소」, 보내기 = 「수정 내용 저장」(보라 원). 「취소」에 키보드 포커스 — 육각 모양을 따라 2dp 고리 + 2dp 띄움(1단 글색 #202020). "
                   "J 밝게 값: 2단 #646464 → #4d4d4d(#f9f9f9 위 8.03), 입력칸 테 #bbbbbb → #7a7a7a(4.08), 장면 띠 = 반대 색 #202020 · 링크 #8FB2F2 + 밑줄.")


def _ch_block(ci):
    """장 목록 데이터(v3_manuscript.CHAPTERS)의 마지막 블록 한 줄 — 「이름: 글」이면 대사, 아니면 지침. 빈 장은 None."""
    m = re.match(r"블록 \d+ · (.*)", M.CHAPTERS[ci][1])
    if not m:
        return None
    who, sep, text = m.group(1).partition(": ")
    return (f"x{ci}", "dl", who, text) if sep else (f"x{ci}", "dr", None, m.group(1))


def ch_layer(ci):
    """물결 무대의 한 칸 = 장 하나의 편집기(위 막대 · 블록 · 입력 묶음). 2장은 지금 상태(아래에 삽입 · 지침)."""
    head = tbar(M.CHAPTERS[ci][0], sub="원고", lead="back", rename=True)
    pad = 'class="vj-2-bd" style="padding:0 12.6px 9.5px"'
    if ci == 1:
        ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
        main = '<div class="vj-2-main">' + blocks(sel="b6").replace('class="vj-2-bd"', pad, 1) + '</div>'
        cp = composer("dr", "리안", ctx=("ins", ins, "끝내기"))
    else:
        b = _ch_block(ci)
        main = (f'<div class="vj-2-main"><div {pad}>{block(b)}</div></div>' if b else
                '<div class="vj-2-main">' + empty_("첫 블록을 써 보세요", "아래 입력란에 쓰고 보내기를 누르세요.\n프로필을 누르면 화자를 변경할 수 있어요.") + '</div>')
        cp = composer("dl", "리안")
    return f'<div class="vj-2-ed" data-ch="{ci}">{head}{main}{cp}</div>'


def ed_wide():
    pool = "".join(f'<template data-vj2tpl="{i}">{ch_layer(i)}</template>' for i in range(len(M.CHAPTERS)) if i != 1)
    stage = (f'<div class="lqt vj-2-wv" data-tr="wave" style="{INK}"><div class="trL trA">{ch_layer(1)}</div>'
             '<div class="trL trB"></div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    b = wrap('<div class="vj-2-wrow">' + panel("원고", cur_ch=1) + f'<div class="vj-2-wcol">{stage}{pool}</div></div>', cls="wd")
    return wfig(b, h=700, cls="vj-2-mwide", ctl="rm",
                label="⑦ 펼친 화면 — 프로젝트 패널 + 편집기 · 950dp · 패널의 장 → 장 넘기기 물결 (눌러 보기)",
                sub="넓은 창은 패널(280dp)이 늘 보인다(Root.kt). 편집기 칸 670dp < 840dp라 장 목록 칸은 없다(Editor.kt 120). 패널 = 앱 반대 색 띠, 지금 = 옅은 면 + 왼쪽 3dp 보라 막대 + 굵게(앱 그대로 — 색 + 모양), 장 번호 = 금 명조, 「쓰는 중」 구슬. "
                    "J: 패널 네모 40 → 48dp, 줄 48 → 55dp, 글 115%. 편집기 = 블록 메뉴 「아래에 삽입」 뒤 — 기준 블록 보라 테 · 「「…」 아래에 삽입 중 · 끝내기」 · 지침이라 왼쪽 칸 = 문서 연결 클립. "
                    "패널의 다른 장을 누르면 편집기 칸만 앱 물결로 넘어감(뒤 장 = 960ms, 앞 장 = 거꾸로 700ms — LiquidNav.kt 63–69 · Transitions.kt 38–46, 셰이더 원본). 패널은 덮지 않음. "
                    "동작 줄이기면 물결 없이 바로(앱 fx.live 아님 → 기본 전환 0ms). 다른 장은 장 목록의 마지막 블록만 보임(시안 데이터).")


def ed_130():
    ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    b = wrap(ed_head() + '<div class="vj-2-main">' + blocks(sel="b6") + '</div>'
             + composer("dl", "리안", ctx=("ins", ins, "끝내기"), kf="dl"), cls="f130")
    return fig(b, label="⑧ 글꼴 130% — 시스템 글꼴 크게(J 115% × 1.3 = 앱의 150%)",
               sub="J 기본(115%) 위에 사용자가 시스템 글꼴을 130%로 올린 경우. 위 막대 제목 · 위 줄 · 「저장됨」은 한 줄 + 말줄임(앱 maxLines 1), 삽입 줄은 한 줄 말줄임, 고르기 막대 칸은 216dp 폭 그대로 한 줄. "
                   "대사 글 16sp → 23.9sp. 보이는 블록이 줄어든다(잰 값은 아래 검토 표). 「대사」 칸에 키보드 포커스 고리.")


def ed_rm():
    sent = ("x9", "dl", "리안", "그럼 열쇠는 누가 마지막으로 보았습니까?")
    b = wrap(ed_head() + '<div class="vj-2-main">' + blocks(extra=block(sent)) + '</div>' + composer("dl", "리안"))
    return fig(b, cls="vj-2-rmfig", label="⑨ 동작 줄이기 — 보낸 뒤 끝 그림(저장 물결 · 장 넘기기 물결 없음)",
               sub="시스템 「애니메이션 삭제」나 앱 설정 「큰 연출」 끔이면 앱은 큰 효과를 부르지 않는다(fx.live = 큰 연출 && !동작 줄이기, Fx.kt). "
                   "보내기 → 블록이 바로 붙고 「저장 중」 → 「저장됨」 글자만(은 방울 없음, Editor.kt 590–597). 패널의 장을 누르면 물결 없이 앱 기본 전환(LiquidNav.kt canRun = fx.live) — 동작 줄이기면 0ms로 바로, 큰 연출만 끈 경우는 1/8 밀림 + 나타남 300ms(Root.kt 403–418). "
                   "작은 움직임(칸 줄어듦 · 메뉴 · 시트)은 앱 CvMotion 그대로 0ms.")


MS_REF = [
    ("위 막대", "2단 머리 — 작은 명조 위 줄 「원고」(12sp, 자간 .06em) + 명조 제목, 제목 칸 누르면 「장 제목 수정」", "2단 머리 — 5", "← · 장 제목 · 「원고」 · 저장 상태 · 저장 물결(Editor.kt 579–636). (자리) 앱은 부제가 제목 아래"),
    ("블록", "글만 115% · 대사 = 초상 36dp · 이름 · 글(「역할」 없음) · 지침 점선 · 장면 띠", "— (판 없는 자막은 앱이 이미 그렇다)", "모양 · 색 · 순서 · 길게 = 메뉴 · 끌기(Blocks.kt 72–199)"),
    ("링크", "남청 글 + 밑줄(앱과 같음 — J 규칙 「색 + 밑줄」을 이미 만족)", "—", "누르는 동안만 옅은 남청 면(Blocks.kt 207–232)"),
    ("고르기 막대 · 입력 줄", "칸 36 → 48dp · 고른 칸 테 hairline → 3 : 1 + 굵게 · 입력칸 · 클립 테 3 : 1", "—", "대사 · 지침 · 장면, 216dp 폭, 왼쪽 칸 초상 → 클립 → 없음, 입력칸 모양(Composer.kt 145–343)"),
    ("단추(취소 · 끝내기 · 확인 창)", "육각 알약 48dp(보조 = 3 : 1 테, 위험 = error 글, 되돌리기 = accent 글)", "육각 알약 — 5", "자리 · 글 · 순서"),
    ("확인 창 제목", "남청 붓질 띠(이 변형에서 띠는 여기 한 곳)", "남색 붓질 띠 — 5", "제목 · 본문 글(Editor.kt 534–544)"),
    ("알림", "괘선 사이 알림(위아래 괘선 + 가운데 마름모)", "괘선 알림 — 4", "「블록을 삭제했어요」 · 되돌리기 · 오래(Long)"),
    ("묶음 머리(시트 · 메뉴)", "◆ + 2단 글색", "◆ 마름모 글머리 — 4", "「위키」 「원고」 · 「이 장의 화자 · 최근 쓴 순」 글"),
    ("지금 화자 · 보내기 · 고른 블록", "앱 보라 그대로 + 모양(✓ · 고리 · 원 · 테 2dp)", "—", "보라(Composer.kt 219–252 · Pickers.kt 77)"),
    ("움직임", "새 효과 없음", "—", "저장 물결 900 · 저장 순간 900 · 화자 고리 퍼짐 900 · 칸 줄어듦 200/240 — 앱 그대로, 동작 줄이기면 글자만 · 즉시"),
]
MS_SPEC = [
    ("대사 블록", "초상 36dp(28.4px) · 이름 14sp → 16.1sp(12.7px) SemiBold · 글 16/25sp → 18.4/28.8sp(14.5/22.7px)", "글 #eeeeee / #202020(16.3 / 15.5)", "길게 450ms → 들림 1.01배 · 저장 순간 발광 보라 16% → 0, 900ms 표준"),
    ("지침 · 장면", "점선 1.5dp · 모서리 14dp · 글 14/21sp → 16.1/24.2sp / 띠 0dp · 명조 SemiBold 16/24sp → 18.4/27.6sp", "지침 글 2단 #b4b4b4 / #4d4d4d(9.11 / 8.03) · 장면 = 반대 색 띠(16.3)", "—"),
    ("링크", "밑줄 1dp · 2dp 띄움", "#8FB2F2 / #3A4A8C(8.83 / 7.86) · 띠 위 #3A4A8C / #8FB2F2", "누르는 동안 linkContainer 면"),
    ("고르기 막대", "폭 216dp · 칸 36 → 48dp(앱보다 커짐) · 홈 3dp · 칸 사이 2dp · 14sp → 16.1sp", "홈 surfaceContainer · 고른 칸 surface + 1dp #8c8c8c / #7a7a7a(앱 hairline) · 굵게 700", "즉시(앱 그대로)"),
    ("입력 줄", "칸 48dp · 8dp · 입력칸 최소 48dp · 모서리 24 / 14 / 0dp · 보내기 48dp 원", "입력칸 테 #606060 → #8c8c8c(#111 위 5.62) / #bbbbbb → #7a7a7a(4.08) · 보내기 accent / onAccent(9.16 / 8.34)", "칸 줄어듦 버튼 200 · 칸 240(60 늦게) 표준 · 동작 줄이기 즉시"),
    ("화자 메뉴 · 블록 메뉴", "줄 48dp → 55dp · 아바타 32dp · 아이콘 24dp · 모서리 24dp(앱 shapes.large)", "surface + 그림자(테 없음) · 삭제 error #F2B8B5 / #B3261E(10.30 / 6.37) · ✓ accent", "150ms 투명도(근사) · 누름 8%"),
    ("확인 창", "모서리 28dp · 제목 명조 22sp → 25.3sp · 본문 14 → 16.1sp · 단추 육각 48dp, 사이 8dp", "surfaceContainer · 띠 #3A4A8C→#283152 위 #eeeeee(7.13) / #8FB2F2→#ECEEF7 위 #202020(7.62)", "300 강조 감속 / 150 · 덮개 .32 200 / 150"),
    ("괘선 알림", "괘선 1px · 마름모 5px · 글 14sp → 16.1sp · 되돌리기 육각 48dp", "괘선 #8c8c8c / #7a7a7a · 되돌리기 accent 글", "괘선 가운데에서 양쪽으로 300 표준 · 동작 줄이기 = 투명도 150"),
    ("포커스 고리", "2dp 선 + 2dp 띄움, 육각은 모양을 따라", "1단 글색 #eeeeee / #202020", "키보드 · 스위치 접근일 때만"),
    ('저장 물결(①)', '「저장됨」 밑 2dp 선 · 덮개 = 위 막대 전체', '은(셰이더 원본 — 먹 바탕 · 밝게는 바탕만 #F9F9F9)', '보내기 → 「저장 중」 → 「저장됨」 + 은 방울 900ms(done .8) · 동작 줄이기 = 글자만'),
    ('장 넘기기 물결(⑦)', '편집기 칸 전체(패널 제외)', '은 물결(셰이더 원본)', '뒤 장 960ms · 앞 장 거꾸로 700ms · 동작 줄이기 = 바로'),
]


# ═════════════════════ 추리 보드 ═════════════════════
# 노드: 문서 168×56dp(133×44px) · 메모 폭 200dp(158px)(MapLogic.kt 53–68). 판 좌표 = 판 위 끝 기준
NODES = [
    ("c1", "page", 12, 50, "은 식기 도난", "사건", "vj2_hour"),
    ("c2", "page", 155, 110, "에드먼드 그레이", "인물", "person"),
    ("c3", "page", 12, 176, "식기장", "장소", "place"),
    ("c4", "memo", 12, 252, "자물쇠는 처음부터 잠겨 있었다.", "메모", None),
    ("c5", "page", 155, 312, "리안", "인물", "person"),
    ("c6", "page", 12, 390, "실버리움", "용어", "book"),
    ("c7", "foot", 161.5, 404, "2장 회랑 장면과 이어진다", "각주", None),   # 각주 152×48dp(120×38px)
]
EDGES = [
    ("e1", (221.5, 110), (221.5, 76), (185, 72), (145, 72), "용의", False, "c2", "c1"),
    ("e2", (78.5, 94), (78.5, 126), (78.5, 146), (78.5, 176), "현장", False, "c1", "c3"),
    ("e4", (221.5, 312), (221.5, 252), (221.5, 216), (221.5, 154), "조사", False, "c5", "c2"),
    ("e6", (221.5, 356), (221.5, 376), (221.5, 384), (221.5, 404), "", True, "c5", "c7"),   # 각주 선 = 점선 · 화살촉 없음
]
PENDING = ("e5", (78.5, 390), (78.5, 352), (118, 334), (155, 334), "원인", False, "c6", "c5")


def _bz(p0, p1, p2, p3, t=.5):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


def _edge_svg(e, cls=""):
    _, p0, p1, p2, p3, lab, dashed, *_ = e
    d = f"M{p0[0]} {p0[1]}C{p1[0]} {p1[1]} {p2[0]} {p2[1]} {p3[0]} {p3[1]}"
    out = f'<path d="{d}"/>'
    if not dashed:     # 받는 쪽 화살촉 7dp(5.5px) · 폭 .55(MapCanvas.kt 273–289)
        dx, dy = p3[0] - p2[0], p3[1] - p2[1]
        ln = (dx * dx + dy * dy) ** .5 or 1
        ux, uy = dx / ln, dy / ln
        h, w = 6.3, 6.3 * .55
        bx, by = p3[0] - ux * h, p3[1] - uy * h
        out += f'<polygon points="{p3[0]},{p3[1]} {bx - uy * w:.1f},{by + ux * w:.1f} {bx + uy * w:.1f},{by - ux * w:.1f}"/>'
    c = " ".join(x for x in (("ft" if dashed else ""), cls) if x)
    return f'<g class="{c}" data-e="{e[0]}">{out}</g>'


def _edge_label(e, cls="", strong=False):
    _, p0, p1, p2, p3, lab, *_ = e
    if not lab:
        return ""
    x, y = _bz(p0, p1, p2, p3)
    return f'<span class="vj-2-el{" st" if strong else ""}{(" " + cls) if cls else ""}" style="left:{x:.1f}px;top:{y:.1f}px">{lab}</span>'


def node(n, cls=""):
    cid, kind, x, y, title, sub, icon = n
    if kind == "foot":
        return (f'<button class="vj-2-n foot{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="각주" data-t="{title}" '
                f'style="left:{x}px;top:{y}px;width:120px;height:38px">{title}</button>')
    if kind == "memo":
        return (f'<button class="vj-2-n memo{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="메모" data-t="{title}" '
                f'style="left:{x}px;top:{y}px;width:158px;min-height:44px">{title}</button>')
    if "miss" in cls:
        title, sub, icon = "없는 문서", "삭제된 문서", "vj2_linkoff"
    return (f'<button class="vj-2-n{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{sub}" data-t="{title}" style="left:{x}px;top:{y}px;width:133px;height:44px">'
            f'{ic(icon, 16, 1.6)}<span class="c"><b>{title}</b><i>{sub}</i></span></button>')


def canvas(on=None, miss=None, drag=None, stale=False, pending=True, done=False, w=300, h=560, dx=0, extra="", dy=0):
    strong = {e[0] for e in EDGES + [PENDING] if on and on in (e[7], e[8])}
    lines = "".join(_edge_svg(e, "strong" if e[0] in strong else "") for e in EDGES)
    labels = "".join(_edge_label(e, strong=e[0] in strong) for e in EDGES)
    if pending or done:
        lines += _edge_svg(PENDING, ("new on" if done else "new") + (" strong" if PENDING[0] in strong else ""))
        labels += _edge_label(PENDING, "new on" if done else "new", strong=PENDING[0] in strong)
    nodes = "".join(node(n, " ".join(c for c, ok in (("on", n[0] == on), ("miss", n[0] == miss), ("drag", n[0] == drag)) if ok)) for n in NODES)
    st = hx("없는 문서 1 · 정리", icon="vj2_linkoff") if stale else ""
    tr = f'<div class="vj-2-tr">{st}<span class="sp"></span>{hx("맞추기", icon="vj2_fit")}</div>'
    inner = f'<svg class="vj-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{lines}</svg>' + nodes + labels + extra
    if dx or dy:
        inner = f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;transform:translate({dx}px,{dy}px)">{inner}</div>'
    return f'<div class="vj-2-cv">{inner}</div>' + tr


def board_top():
    return tbar("추리 보드", lead="menu", right=(("vj2_viewlist", "", "목록으로 보기"),))


def acts(title="실버리움", sub="용어", memo=False, hidden=False, kf=None):
    cells = [("편집" if memo else "열기", "pen" if memo else "open", "", "open"), ("연결", "link", "pr", "link"),
             ("각주 달기", "sup", "", "fn"), ("분기 추가", "branch", "", "br"), ("삭제", "trash", "", "del")]
    c = "".join(f'<button class="vj-2-ac{(" " + k) if k else ""}{" kf" if kf == a else ""}" data-b="{a}">{ic(i, 17, 1.6)}<span>{n}</span></button>' for n, i, k, a in cells)
    hd = f"{title} · {sub}"   # 앱: 제목 · 종류(메모는 「… · 메모」), 한 줄 말줄임
    return (f'<div class="vj-2-bar"{" hidden" if hidden else ""}><div class="hd">{hd}</div>'
            f'<div class="rw">{c}</div></div>')


RELS = ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"]


def rel_sheet(a="실버리움", b="리안", hidden=False, pick=None):
    chips = "".join(chip(s, on=(s == pick), attrs=f'data-rel="{s}"') for s in RELS)
    val = f'<span>{pick}</span>' if pick else '<span class="ph0" data-v>예: 스승</span>'
    return (f'<div class="vj-2-sheet vj-2-rels" role="dialog"{" hidden" if hidden else ""}><span class="hdl"></span><div class="vj-2-st">관계 연결</div>'
            f'<div class="vj-2-pair"><span>{a}</span><i>→</i><span>{b}</span></div>'
            f'<div class="vj-2-q">{a}에게 {b}은…<br>위키 문서의 「관계」에도 같이 저장돼요.</div>'
            f'<div class="vj-2-pad" style="margin-top:12.6px"><div class="vj-2-of" data-in><span class="lb">관계 이름 (선 위에 보여요)</span>{val}</div>'
            f'<div class="vj-2-chips" style="margin-top:9.5px">{chips}</div></div>'
            f'<div class="vj-2-ft">{hx("이름 없이 연결", attrs="data-b=bare")}<span class="sp"></span>{hx("저장", "pr", attrs="data-b=save")}</div></div>')


def link_host():
    """앱 LinkMoment 덮개(NodesScreen.kt 494–505) — 선 양 끝(p0 · p3)에서 은 줄. 끝 자리는 JS가 고른 두 노드로 옮김."""
    _, p0, _, _, p3, *_ = PENDING
    return (f'<div class="lqm6 vj-2-lkh" data-mo="link" data-grp="vj2" style="inset:0;{INK}">'
            f'<i data-a="na" style="left:{p0[0]}px;top:{p0[1]}px;width:1px;height:1px"></i>'
            f'<i data-a="nb" style="left:{p3[0]}px;top:{p3[1]}px;width:1px;height:1px"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')


def board_live():
    body = wrap(board_top() + '<div class="vj-2-main">' + canvas(extra=link_host())
                + f'<div class="vj-2-lb" hidden><span>「실버리움」과 연결할 노드를 누르세요</span>{hx("취소", attrs="data-cancel")}</div>'
                + acts(hidden=True) + fab("노드 추가") + '</div>'
                + '<div class="vj-2-dim" hidden></div>' + rel_sheet(hidden=True))
    return fig(body, cls="vj-2-blive", ctl="reset",
               label="① 기본 — 판 · 노드 고르기 · 연결 · 관계 연결 (눌러 보기)",
               sub="판 · 노드 · 선은 앱 그대로(MapCanvas.kt 216–545): 점 격자 24dp, 문서 = 둥근 카드(분류 아이콘 · 명조 제목 · 종류), 메모 = 글 상자, "
                   "선 종류는 이미 모양이 다르다 — 관계 = 실선 + 받는 쪽 화살촉, 각주 · 분기 = 점선(화살촉 없음). J는 새 선 모양 · 범례를 더하지 않고 굵기만 1.5 → 2dp(고른 노드에 붙은 선 2.5 → 3dp). "
                   "노드를 누르면 고름 = 보라 + 굵은 테(앱 2 → J 3dp) + 옅은 보라 면, 아래 막대가 떠 있는 단추 자리를 대신함. 「실버리움」 → 「연결」 → 위 안내(보라 테 1 → 2dp) → 「리안」 → 선 → 「관계 연결」 시트(칩 고름 = 라일락 + ✓) → 「저장」. "
                   "받을 노드를 누르면 두 노드 사이에 은 줄 900ms(앱 LinkMoment, 셰이더 원본) — 630ms(done .7)에 선이 보이고 「관계 연결」 시트가 뜸(NodesScreen.kt 192–201 · 301–308). "
                   "동작 줄이기면 은 줄 없이 선 · 시트가 바로(끝 그림 ⑩).")


def board_menu():
    body = wrap(board_top() + '<div class="vj-2-main">' + canvas(on="c4", pending=False)
                + acts("자물쇠는 처음부터 잠겨 있었다.", "메모", memo=True, kf="link") + '</div>')
    return fig(body, label="② 메뉴 자리 — 고른 메모 + 아래 막대(할 일 다섯)",
               sub="앱 추리 보드에는 떠 있는 메뉴가 없다(조사 노트 보드에만 ⋮ 「이름 변경」, NodesScreen.kt 441–450). 노드의 할 일은 아래 막대(739–784): 편집(메모) · 연결(주) · 각주 달기 · 분기 추가 · 삭제. "
                   "J: 칸 사이 4 → 8dp, 칸 56 → 64dp, 보조 칸에 3 : 1 테(앱은 surfaceContainer 면만 — #191919 위 1.1 : 1이라 칸 경계가 안 보임), 칸 글 11 → 12.7sp. 「연결」에 키보드 포커스 고리. "
                   "메모 노드에도 3 : 1 테를 둘렀다(앱은 테 없음 — 바탕과 1.19 : 1).")


def pick_sheet(cls=""):
    def pr(t, s, icon, on=False):
        return (f'<button class="vj-2-lr" data-ck role="checkbox" aria-checked="{"true" if on else "false"}"><span class="vj-2-ckw"><span class="vj-2-ck{" on" if on else ""}">{ic("vj2_check", 13, 2.4) if on else ""}</span></span>{ic(icon, 19, 1.6)}'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span></button>')
    lst = ('<div class="vj-2-sl">원고</div>' + pr("집사의 알리바이", "장", "vj2_hist")
           + '<div class="vj-2-sl">인물</div>' + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person", True) + pr("왕비 엘리너", "연회를 연 왕비.", "person")
           + '<div class="vj-2-sl">장소</div>' + pr("동쪽 회랑", "식기장으로 이어지는 복도.", "place", True))
    return (f'<div class="vj-2-sheet vj-2-picks{(" " + cls) if cls else ""}" role="dialog" style="top:90px">'
            '<span class="hdl"></span><div style="display:flex;align-items:center;padding-right:9.5px"><div class="vj-2-st" style="flex:1">문서 노드</div>'
            + hx("전체 선택", attrs="data-all") + '</div>'
            + sfield("문서 이름 검색", style="margin:6.3px 12.6px 0") + f'<div class="scroll">{lst}</div>'
            + '<div class="vj-2-ft" style="padding-top:6.3px">' + hx("취소") + '<span class="sp"></span>'
            + hx('<span data-addl>2개 추가</span>', "pr", attrs="data-add") + '</div></div>')


def board_sheet():
    body = wrap(board_top() + '<div class="vj-2-main">' + canvas(pending=False) + fab("노드 추가") + '</div>'
                + '<div class="vj-2-dim in"></div>' + pick_sheet(cls="in"))
    return fig(body, cls="vj-2-bsheet",
               label="③ 시트 — 노드 추가 → 「문서 노드」 고르기 (체크 눌러 보기)",
               sub="떠 있는 단추 → 「노드 추가」 시트(문서 노드 · 메모 · 분기, Dialogs.kt 196–220) → 「문서 노드」 → 이 시트(229–322): 「전체 선택 ↔ 선택 해제」 · 찾기 · 묶음 · 줄 맨 앞 체크(앱 보라 — 체크 표시라 색 + 모양) · 아이콘 · 제목 · 설명. "
                   "아래 「취소」 왼쪽 · 「N개 추가」 오른쪽(0개면 끔 + 「추가」). J: 「전체 선택」 · 「취소」 글자 단추 40dp → 육각 48dp, 줄 56 → 64dp, ◆ 묶음 머리. 줄을 누르면 체크 · 개수가 바뀐다.")


def board_confirm():
    d = dlg("「식기장」 노드를 제거할까요?", "추리 보드에서만 제거돼요. 문서와 위키 관계는 그대로 남고, 다시 추가하면 관계 선도 돌아와요.", ok="제거", top=170, cls="in")
    body = wrap(board_top() + '<div class="vj-2-main">' + canvas(on="c3", pending=False) + '</div>' + '<div class="vj-2-dim in"></div>' + d)
    return fig(body, label="④ 확인 창 — 아래 막대 「삭제」 → 문서 노드 제거",
               sub="글 · 단추 이름은 앱 그대로(NodesScreen.kt 619–645): 문서 노드는 「제거」, 메모 · 분기는 「이 메모를 삭제할까요?」 + 「삭제」, 선은 「선을 삭제할까요?」. "
                   "J: 제목 뒤 남청 붓질 띠 · 육각 48dp · 「취소」 왼쪽 · 「제거」 오른쪽(error 글 + 테 — 앱 자리 그대로). 덮개 검정 .32.")


def board_empty():
    em = empty_("빈 추리 보드예요", "문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요. 빈 곳을 길게 누르면 메모를 붙일 수 있어요.",
                action=hx("문서로 시작", "pr"))
    body = wrap(board_top() + f'<div class="vj-2-main"><div class="vj-2-cv"></div><div style="position:absolute;left:0;right:0;top:110px">{em}</div>' + fab("노드 추가") + '</div>')
    return fig(body, label="⑤ 빈 상태 — 문서는 있고 노드는 없음",
               sub="앱 EmptyHint(NodesScreen.kt 683–716): 제목 「빈 추리 보드예요」 + 안내 + 「문서로 시작」(앱 채운 Button 40dp → J 육각 주 단추 48dp). 그림 없음, 판 점 격자 그대로. "
                   "문서가 없으면 「위키로 가기」(테 단추 → J 육각 보조), 읽기 전용이면 글만. 맞추기 줄은 노드가 없으면 숨음(앱 그대로).")


def board_light():
    body = wrap(board_top() + '<div class="vj-2-main">' + canvas(on="c5", miss="c3", drag="c5", stale=True, pending=False) + fab("노드 추가") + '</div>')
    return fig(body, dark=False, label="⑥ 밝게 — 끄는 노드 · 없는 문서 · 정리",
               sub="앱 밝게: 바탕 #f9f9f9 · 점 격자 #d9d9d9 · 노드 면 #fcfcfc · 선 라일락 #6E6491(5.12) · 이름표 남청 #3A4A8C(8.06). 「리안」을 끄는 중 = 보라 3dp 테 + 옅은 보라 면 + 들림. "
                   "지워진 문서 = 「없는 문서 · 삭제된 문서」 + 끊긴 고리 아이콘 + 점선 테(MapCanvas.kt 467 — 색이 아니라 글 · 아이콘 · 점선으로 구분). J: 노드 테 #bbbbbb → #7a7a7a, 「없는 문서 1 · 정리」 · 「맞추기」 = 육각 48dp(앱 테 단추 40dp).")


def board_wide():
    side = ('<div class="vj-2-side"><div class="shd">' + ic("book", 22, 1.6) + '<span><b>실버리움</b><small>용어</small></span></div>'
            + hx("열기", icon="open", cls="wd") + hx("연결", "pr", icon="link", cls="wd") + hx("각주 달기", icon="sup", cls="wd")
            + hx("분기 추가", icon="branch", cls="wd") + hx("삭제", "dg", icon="trash", cls="wd")
            + '<div class="vj-2-sl">연결 1</div>'
            + f'<div class="vj-2-cn"><span>→</span><span class="t">리안</span><span class="l">원인</span><button class="e" aria-label="관계 이름 수정">{ic("vj2_edit", 16, 1.6)}</button></div></div>')
    cv = canvas(on="c6", pending=False, done=True, dx=40)
    col = ('<div class="vj-2-wcol">' + board_top() + '<div class="vj-2-main">' + cv + fab("노드 추가") + '</div></div>')
    b = wrap('<div class="vj-2-wrow">' + panel("추리 보드") + col + side + '</div>', cls="wd")
    return wfig(b, h=700, w=780, label="⑦ 펼친 화면 — 패널 + 판 + 오른쪽 칸 · 990dp",
                sub="판 자리가 700dp 이상이면 오른쪽 칸(NodesScreen.kt 115 · 432): 아이콘 · 제목 · 종류 / 할 일 다섯 / 「연결 1」 · 「→ 리안 원인 ✎」(SidePane 787–858). "
                    "J: 할 일 = 육각 48dp 세로(주 「연결」 = primary, 「삭제」 = error 글), 관계 이름 = 남청 + 밑줄(누르면 이름 고치기 — 색만으로 구분하지 않음), ✎ 48dp. 패널 지금 「추리 보드」 = 막대 + 면 + 굵게.")


def board_130():
    body = wrap(board_top() + '<div class="vj-2-main">' + canvas(on="c5", pending=False) + acts("리안", "인물") + '</div>', cls="f130")
    return fig(body, label="⑧ 글꼴 130% — 고른 노드 + 아래 막대(J 115% × 1.3)",
               sub="노드 크기는 앱 168×56dp 고정이라 제목 · 종류가 커지면 말줄임(앱 maxLines 1). 아래 막대 다섯 칸(칸 폭 61dp)은 「각주 달기」 「분기 추가」가 한 줄을 넘어 말줄임 — 잰 값은 검토 표. "
                   "맞추기 단추 · 이름표도 함께 커진다. 위 막대 「추리 보드」는 한 줄.")


def ev_head():
    """사건 문서 머리 — 앱 PageHeader: 초상 없으면 그리지 않음(PageParts.kt 107–152), 명조 제목 + 금 별 · 한 줄 설명."""
    title, _, _, fav, desc, _ = next(p for p in PAGES if p[0] == "은 식기 도난")
    st = ic("vj2_starf", 14, 1.2) if fav else ""
    return f'<div class="vj-2-dh"><div class="col"><h3>{title}{st}</h3><div class="s">{desc}</div></div></div>'


def board_solve():
    band = ('<div class="vj-2-band"><div class="st6" data-st6="rib" data-bud="90000"><canvas aria-hidden="true"></canvas></div>'
            f'<div class="lqm6" data-mo="solve" data-grp="vj2" style="{INK}"><i data-a="na" style="left:20%;top:50%;width:1px;height:1px"></i>'
            '<i data-a="nb" style="left:80%;top:50%;width:1px;height:1px"></i><canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    b = wrap(doc_top("은 식기 도난", "위키 · 사건") + '<div class="vj-2-main">' + ev_head() + band + '</div>'
             + wmenu('data-vj2run="archive"') + notice("「은 식기 도난」을 보관했어요", hidden=True))
    return fig(b, cls="vj-2-bsolve", ctl="reset",
               label="⑨ 사건 해결 — 노드 「열기」로 간 사건 문서 ⋮ › 보관 → 금 리본 (눌러 보기)",
               sub="앱에서 금 리본은 보드 단추가 아니라 사건 분류 문서를 보관한 순간 한 번(PageDetailScreen.kt 300–311 · 525, Solved.kt 33–80) — 보드에 「해결」 단추를 새로 짓지 않고, 보드 「은 식기 도난」 노드 「열기」로 간 문서에서 보임. "
                   "「보관」 → 문서 가운데 220dp 먹 띠에 금 액체 리본이 감기고(1800ms) 띠 가운데 은 줄기 둘이 맞붙음(900ms) → 350ms 사라짐, 띠를 누르면 바로 닫힘. 아래 괘선 알림 「「은 식기 도난」을 보관했어요」 + 되돌리기(앱은 알림이 끝나면 보드로 돌아감). "
                   "이 화면의 큰 효과는 이 하나. 동작 줄이기면 띠를 부르지 않고 알림만(앱 그대로).")


def board_rm():
    cv = canvas(done=True, dy=-235).replace('class="vj-2-el new on"', 'class="vj-2-el new"', 1)
    body = wrap(board_top() + '<div class="vj-2-main">' + cv + '</div>' + '<div class="vj-2-dim"></div>' + rel_sheet())
    return fig(body, cls="vj-2-rmfig", label="⑩ 동작 줄이기 — 연결 끝 그림(은 줄 없이 선 + 「관계 연결」 시트)",
               sub="동작 줄이기 · 큰 연출 끔이면 받을 노드를 누르는 즉시 「실버리움 → 리안」 선이 그려지고 이름 시트가 뜬다(은 줄 없음 — NodesScreen.kt 301–308, fx.live 아님). 선이 시트 위로 보이게 판을 위로 옮겨 둔 모습. "
                   "선 이름은 아직 없음(시트에서 고르면 선 위에). 사건 해결 금 리본도 부르지 않고 「보관했어요」 알림만(⑨에서 「동작 줄이기」를 켜면 그대로 보임).")


BD_REF = [
    ("판 · 점 격자 · 노드 모양", "바꾸지 않음(단서판 찢긴 종이 · 사진 · 끝 원 점선은 쓰지 않음)", "— (한 화면 부품은 E 변형 몫)", "점 격자 24dp · 문서 12dp 카드 · 장 4dp · 메모 8dp · 각주 6dp 점선 · 분기 마름모(MapCanvas.kt 459–530)"),
    ("노드 고름", "보라 + 굵은 테(2 → 3dp) + 옅은 보라 면", "고른 것 테 — 5(금 대신 앱 보라)", "앱 accent + accentContainer"),
    ("선 종류", "굵기만 1.5 → 2dp · 고르면 2.5 → 3dp. 모양 구분은 앱 그대로(실선 + 화살촉 / 점선)", "—", "라일락 · 화살촉 7dp · 점선 5/4dp(MapCanvas.kt 248–289)"),
    ("노드 · 메모 테", "3 : 1 테(#8c8c8c / #7a7a7a) — 메모는 앱에 테 없음", "—", "면 · 모서리 · 크기"),
    ("아래 막대", "칸 사이 4 → 8dp · 칸 56 → 64dp · 보조 칸 3 : 1 테", "—", "할 일 다섯 · 주 칸 「연결」 primary · 글 · 순서(739–784)"),
    ("단추(맞추기 · 정리 · 취소 · 전체 선택 · 저장 · N개 추가 · 문서로 시작)", "육각 알약 48dp", "육각 알약 — 5", "자리 · 글 · 끔 조건"),
    ("떠 있는 단추", "육각 56dp · + 만", "육각 알약 — 5", "자리 · 「노드 추가」 읽어 주기 · 고르면 막대에 자리를 내줌(NodesScreen.kt 460–464)"),
    ("관계 칩 여덟", "32 → 48dp · 고름 = 라일락 + ✓ · 칩 사이 6 → 8dp", "—", "라일락 면 · 테 · 글(Dialogs.kt 149–155)"),
    ("확인 창 제목", "남청 붓질 띠", "남색 붓질 띠 — 5", "글 · 단추 이름(제거 / 삭제)"),
    ("연결 안내", "보라 테 1 → 2dp · 취소 = 육각", "—", "글 · 자리(721–736)"),
    ("알림", "없음 — 보드엔 스낵바가 없다", "괘선 알림 — 쓸 자리 없음", "NodesScreen showSnackbar 0건"),
    ("움직임", "새 효과 없음", "—", "연결 은 줄 900ms · done .7에 선 + 시트(앱 그대로) — 동작 줄이기면 선이 바로"),
]
BD_SPEC = [
    ("문서 노드", "168×56dp(133×44px) · 모서리 12dp · 아이콘 20dp · 제목 명조 Bold 15 → 17.3sp · 종류 11 → 12.7sp", "면 surface · 테 #606060 → #8c8c8c / #bbbbbb → #7a7a7a · 고름 accent 3dp + accentContainer", "고름 즉시 · 끌기 = 손가락 따라감 + 8dp 격자"),
    ("메모", "폭 200dp · 높이 24 + 21×줄(최소 56dp) · 모서리 8dp · 14 → 16.1sp", "surfaceContainer · J 테 3 : 1(앱 없음)", "—"),
    ("선 · 화살촉 · 이름표", "2dp(고르면 3dp) · 화살촉 8dp · 점선 5/4dp · 이름표 11 → 12.7sp", "라일락 #BDB6CF / #6E6491(9.67 / 5.12) · 이름표 link + surface + hairline", "새 선 = 앱 은 줄 900ms(그대로)"),
    ("아래 막대", "모서리 18dp · 안 여백 8dp · 칸 56 → 64dp · 칸 사이 8dp · 아이콘 20dp", "surface + hairline + 그림자 2dp · 칸 surfaceContainer + 테 3 : 1 · 주 칸 primary", "고르면 나타남(앱 즉시)"),
    ("관계 칩", "48dp(그림) · 모서리 8dp · 14 → 16.1sp · ✓ 18dp", "고름 subtleContainer + subtle 테 · 글(라일락 #BDB6CF / #24212E 8.07 · #6E6491 / #EFECF6 4.62 — 밝게 주의)", "즉시"),
    ("연결 안내", "모서리 12dp · 테 2dp · 14 → 16.1sp 두 줄", "surfaceContainer + accent 2dp", "—"),
    ("시트", "모서리 28dp · 손잡이 32×4dp · 줄 56 → 64dp · 체크 18dp(누르는 자리 48dp)", "surface · 체크 accent / onAccent", "450 강조 감속(근사) · 덮개 200 / 150"),
    ('연결 은 줄(①)', '두 노드의 선 양 끝 사이 · 판 위 덮개', '은(셰이더 원본)', '900ms · 630ms(done .7)에 선 + 「관계 연결」 시트 · 동작 줄이기 = 바로'),
    ('사건 해결 띠(⑨)', '문서 칸 가운데 220dp(173.6px) 먹 띠 · 은 줄기 = 띠 폭 20–80%', '금 액체 리본 + 은 줄기(셰이더 원본)', '리본 1800ms · 줄기 900ms · 1800ms 뒤 350ms 강조 가속 사라짐 · 누르면 175ms · 동작 줄이기 = 알림만'),
]


# ═════════════════════ 위키 ═════════════════════
PAGES, CATS, CAT_NAME, CAT_IC = W.PAGES, W.CATS, W.CAT_NAME, W.CAT_IC


def wportrait(kind, px=25.2):
    return f'<span class="vj-2-pt" style="width:{px}px;height:{px}px">{art(kind, 30, 30)}</span>'


def wbadge(cat):
    return f'<span class="vj-2-bdg">{ic(CAT_IC[cat], 15, 1.6)}</span>'


def wcard(p):
    title, cat, pic, fav, desc, aff = p
    lead = wportrait(pic) if pic else wbadge(cat)
    star = ic("vj2_starf", 13, 1.2) if fav else ""
    af = (ic("shield", 12, 1.6) + f"<span>{aff}</span>") if aff else ""
    return (f'<button class="vj-2-card" data-k="{cat}"><span class="hd">{lead}<span>{CAT_NAME[cat]}</span></span>'
            f'<span class="ti"><b>{title}</b>{star}</span><span class="ds">{desc}</span><span class="af">{af}</span></button>')


def wchips(sel=None):
    n = {c: sum(1 for p in PAGES if p[1] == c) for c, _ in CATS}
    out = [chip(f"전체 {len(PAGES)}", on=sel is None, attrs='data-c="all"')]
    for c, name in CATS:
        out.append(chip(f"{name} {n[c]}", on=sel == c, icon=CAT_IC[c], attrs=f'data-c="{c}"'))
    return '<div class="vj-2-chips vj-2-one">' + "".join(out) + "</div>"


def wiki_list_inner(sel=None, cols=2):
    cards = "".join(wcard(p) for p in PAGES if sel is None or p[1] == sel)
    em = ""
    if sel and not cards:
        em = empty_(f"아직 {CAT_NAME[sel]} 문서가 없어요", f"오른쪽 아래 + 를 누르면 {CAT_NAME[sel]} 문서를 바로 만들어요.")
    g = " c3" if cols == 3 else ""
    return (sfield("이름 · 본문 검색") + wchips(sel)
            + f'<div class="vj-2-grid{g}">{cards}</div>{em}<div class="vj-2-wem" hidden></div>')


def wiki_top():
    return tbar("위키", lead="menu")


def wiki_live():
    b = wrap(wiki_top() + '<div class="vj-2-main"><div class="vj-2-wl">' + wiki_list_inner() + '</div>' + fab("새 문서") + '</div>')
    return fig(b, cls="vj-2-wlive", label="① 기본 — 위키 목록 · 분류 칩으로 거르기 (눌러 보기)",
               sub="구성 · 글 · 정렬은 앱 그대로(WikiListScreen.kt 93–235): 찾기 칸 → 분류 칩 줄(가로 넘김) → 카드 두 칸(즐겨찾기 먼저) → 떠 있는 + . "
                   "칩 고름 = 앱 라일락 면 · 글 · 1dp 테 + J ✓(맨 앞 아이콘 자리 — M3 FilterChip 표준과 같은 자리). 칩 32 → 48dp, 사이 6 → 8dp. "
                   "칩을 누르면 그 분류만 남고 + 의 읽어 주기 이름이 「새 인물 문서」로, 고른 칩을 다시 누르면 「전체」. 「국가 0」은 빈 상태 글. "
                   "카드 테 hairline → 3 : 1(누르는 것), 분류 이름 라일락 글(앱 그대로), 즐겨찾기 금 별.")


def doc_top(title="에드먼드 그레이", sub="위키 · 인물", locked=True):
    return tbar(title, sub=sub, lead="back",
                right=(("vj2_starf", "fav", "즐겨찾기 해제"), ("vj2_lock" if locked else "unlock", "lock", "잠김 · 보기 모드"), ("vj2_more", "", "문서 메뉴")))


def doc_head():
    """앱 PageHeader(PageParts.kt 107–152): 초상 72dp · 명조 제목 26sp + 금 별 18dp · 한 줄 설명 bodyLarge · 소속(분류 아이콘 18dp · 「소속 」 · 남청 굵은 밑줄). 아래 인포박스는 그리지 않음."""
    return ('<div class="vj-2-dh"><span class="big">' + art("butler", 64, 64) + '</span><div class="col">'
            f'<h3>에드먼드 그레이{ic("vj2_starf", 14, 1.2)}</h3><div class="s">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            f'<div class="a">{ic("shield", 14, 1.6)}소속 <span class="vj-2-lk">궁전 시종단</span></div></div></div>')


def wmenu(arch=""):
    return ('<div class="vj-2-menu m3 in" style="right:4.7px;top:66px;width:196px">'
            + mi("추리 보드에서 보기", "vj2_hub") + mi("프로필 변경", "vj2_acct") + mi("분류 변경", "vj2_cat")
            + mi("보관", "vj2_archive", attrs=arch) + mi("삭제", "vj2_delf", "dg") + '</div>')


def doc_menu():
    b = wrap(doc_top() + '<div class="vj-2-main">' + doc_head() + '</div>' + wmenu())
    b = b.replace('<span class="vj-2-sv">', '<span class="vj-2-sv">', 1)
    return fig(b, label="② 메뉴 — 문서 ⋮ 메뉴",
               sub="문서 위 막대 = ← · 2단 머리(위 줄 「위키 · 인물」 + 제목) · 저장됨 · ★(켜짐 = 금 채움) · 자물쇠(잠김 = 보라) · ⋮(PageDetailScreen.kt 374–430). "
                   "⋮ → 추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(붉은 글 + 아이콘). J: 줄 48 → 55dp · 글 115%. "
                   "아이콘 넷 + 저장 상태가 오른쪽을 차지해 제목 칸이 좁다 — 115%에서 「에드먼…」으로 말줄임(앱 100%도 「에드먼드…」로 말줄임, 검토 표). 아래 본문 머리(초상 · 제목 · 설명 · 소속)는 앱 PageHeader 그대로, 인포박스는 생략.")


def new_doc_sheet(name=None, focus=True, kind="person"):
    slots = "".join(f'<button role="tab" aria-selected="{"true" if c == kind else "false"}" class="{"on" if c == kind else ""}">{n}</button>' for c, n in CATS)
    if name:
        f1 = f'<div class="vj-2-of{" on" if focus else ""}"><span class="lb">이름</span><span>{name}<span class="vj-2-cur"></span></span></div>'
    else:
        f1 = f'<div class="vj-2-of on"><span class="lb">이름</span><span class="vj-2-cur"></span><span class="ph0">인물 이름</span></div>'
    f2 = '<div class="vj-2-of"><span class="ph0">한 줄 설명 (선택)</span></div>'
    f3 = (f'<div class="vj-2-of" style="min-height:44px"><span class="stk"><small>소속 (선택)</small><span>없음</span></span>'
          f'<span class="dd">{ic("vj2_drop", 18, 1.2)}</span></div>')
    make = hx("만들기", "pr") if name else hx("만들기", "pr", cls="off", attrs="disabled")
    return ('<div class="vj-2-sheet in" role="dialog" style="top:auto"><span class="hdl"></span><div class="vj-2-st">새 문서</div>'
            f'<div class="vj-2-form"><div class="vj-2-kc" role="tablist">{slots}</div>{f1}{f2}{f3}'
            f'<div class="vj-2-btns">{hx("취소")}{make}</div></div></div>')


def wiki_sheet():
    b = wrap(wiki_top() + '<div class="vj-2-main"><div class="vj-2-wl">' + wiki_list_inner() + '</div></div>'
             + '<div class="vj-2-dim in"></div>' + new_doc_sheet())
    return fig(b, label="③ 시트 — + → 「새 문서」",
               sub="칩을 안 고른 채 + 를 누르면(앱 NewDocSheet.kt 206–331): 제목 「새 문서」 → 종류 칸(인물 · 국가 · 세력 · 장소 · 용어 · 사건) → 이름(포커스 = 보라 2dp 테 · 라벨 · 커서) → 한 줄 설명 → 소속 → 취소 · 만들기. 이름이 비면 「만들기」 끔. "
                   "J: 종류 칸 40 → 48dp(고른 칸 = 떠 있는 알약 + 3 : 1 테 + 굵게 — 색 + 모양), 입력칸 테 3 : 1, 단추 육각 48dp. 앱은 시트가 뜨면 글쇠판이 바로 올라온다(이 그림은 글쇠판 생략). 칩을 고른 뒤 + 면 종류 칸 없이 「새 인물」.")


def wiki_confirm():
    d = dlg("「에드먼드 그레이」를 삭제할까요?", "삭제하면 되돌릴 수 없어요. 다른 문서의 관계와 소속에서도 빠져요. 목록에서 치워 두기만 하려면 「보관」을 쓰세요.", top=150, cls="in", kf=True)
    b = wrap(doc_top() + '<div class="vj-2-main">' + doc_head() + '</div>' + '<div class="vj-2-dim in"></div>' + d)
    return fig(b, label="④ 확인 창 — ⋮ 「삭제」 → 문서 삭제",
               sub="글은 앱 그대로(PageDetailScreen.kt 723–738). 되돌릴 수 없는 삭제라 본문이 「보관」으로 안내한다. J: 붓질 띠 제목(두 줄이면 줄마다 띠), 육각 48dp, 「취소」에 키보드 포커스(창이 열리면 첫 단추) — 육각 고리. "
                   "「삭제」 = error 글 #F2B8B5(surfaceContainer 위 9.32) + 테.")


def wiki_empty():
    b = wrap(wiki_top() + '<div class="vj-2-main"><div class="vj-2-wl">' + wiki_list_inner("nation") + '</div>' + fab("새 국가 문서") + '</div>')
    return fig(b, label="⑤ 빈 상태 — 「국가 0」 칩을 고름",
               sub="앱 EmptyState(WikiListScreen.kt 147–165) 세 갈래 중 「분류가 비었음」: 「아직 국가 문서가 없어요」 + 「오른쪽 아래 + 를 누르면 국가 문서를 바로 만들어요.」 그림 없음. "
                   "칩 줄은 고른 「국가 0」이 ✓ + 라일락. 가로로 넘친 칩은 앱처럼 잘린 채 옆으로 넘김(LazyRow) — J는 칩이 커져 한 화면에 셋 반.")


def wiki_light():
    b = wrap(wiki_top() + '<div class="vj-2-main"><div class="vj-2-wl">' + wiki_list_inner("person") + '</div>' + fab("새 인물 문서") + '</div>')
    return fig(b, dark=False, label="⑥ 밝게 — 「인물」 칩을 고른 목록",
               sub="밝게: 칩 고름 = #EFECF6 면 + #6E6491 테 · 글 + ✓. 라일락 글은 면 위 4.62 : 1 — 4.5는 넘지만 J의 「2단 글 7 : 1」에는 못 미쳐 주의(앱 토큰 그대로 둠, 후보 #4E4573 = 7.43 — 정해 주실 것). "
                   "카드 테 #bbbbbb → #7a7a7a, 설명 글 #646464 → #4d4d4d(8.24). 즐겨찾기 금 별 #76685A(아이콘 3 : 1 기준 5.25).")


def wiki_wide():
    col = ('<div class="vj-2-wcol">' + wiki_top() + '<div class="vj-2-main"><div class="vj-2-wl" style="padding:3px 15.8px 0">' + wiki_list_inner("person", cols=3)
           + '</div>' + fab("새 인물 문서") + '</div></div>')
    b = wrap('<div class="vj-2-wrow">' + panel("위키") + col + '</div>', cls="wd")
    return wfig(b, h=700, label="⑦ 펼친 화면 — 패널 + 위키 목록 · 950dp(카드 세 칸)",
                sub="카드 칸 수 = 폭 ÷ 168dp(1–4칸, WikiListScreen.kt 61) — 패널 280dp를 뺀 670dp라 세 칸. 칩 줄도 넓어져 고른 「인물」 ✓ 뒤로 다섯 칩이 보인다. "
                    "패널 지금 「위키」 = 막대 + 면 + 굵게. J: 카드 테 3 : 1 · 글 115% · 칩 48dp.")


def wiki_130():
    b = wrap(wiki_top() + '<div class="vj-2-main"><div class="vj-2-wl">' + wiki_list_inner() + '</div></div>'
             + '<div class="vj-2-dim"></div>' + new_doc_sheet(name="마거릿 인", focus=True), cls="f130")
    return fig(b, label="⑧ 글꼴 130% — 「새 문서」 시트(종류 칸 · 입력칸 · 단추)",
               sub="종류 칸 여섯은 앱처럼 한 줄 · 줄바꿈 없음(softWrap = false, 13sp → 19.4sp) — 칸 폭 약 56dp에 두 글자가 들어간다(잰 값은 검토 표). 입력칸은 글과 함께 높아지고, 라벨은 테 위에 그대로. "
                   "「만들기」 켜짐(이름 있음). 시트 제목 · 단추는 한 줄.")


def vault_top():
    t = tbar("기밀 서고", lead="menu", save="", right=(("vj2_lock", "", "지금 잠그기"),))
    return t.replace('aria-label="지금 잠그기"', 'aria-label="지금 잠그기" data-vj2run="lock" hidden', 1)


def vault_locked(cvcls="vj-2-seal"):
    """앱 lockedView(LibraryLists.kt 265–287): 진홍 밀랍 봉인 176dp(종이 = 화면 바탕) + EmptyState + 「열기」 48dp."""
    return (f'<div class="vj-2-vlk"><canvas class="{cvcls}" aria-hidden="true"></canvas>'
            '<div class="vj-2-empty"><b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 잠금을 풀어요.</p>'
            f'<div class="act">{hx("열기", "pr", icon="unlock", attrs="data-vj2run=open")}</div></div></div>')


def vault_list():
    """앱 listView(LibraryLists.kt 288–345): 보라 면 알림(자물쇠 = accent · 13/19sp) + 프로젝트 줄(표지 48×64dp · 명조 굵게 16sp · 소개 · 고친 때 · ⋮)."""
    note = (f'<div class="vj-2-vn">{ic("vj2_lock", 18, 1.6)}<span>잠금이 풀려 있어요. 5분 동안 보거나 편집하지 않으면 다시 잠겨요. '
            '이 화면과 기밀 프로젝트는 화면 캡처 · 최근 앱 미리보기에 나오지 않아요.</span></div>')
    row = ('<div class="vj-2-prow"><span class="cov"></span><span class="tx"><b>은빛 궁전의 밤 · 외전</b><i>왕비의 편지가 닿기 전날 밤.</i><small>어제</small></span>'
           f'<button class="vj-2-ib" aria-label="「은빛 궁전의 밤 · 외전」 메뉴">{ic("vj2_more", 19, 1.6)}</button></div>')
    return f'<div class="vj-2-vls">{note}{row}</div>'


def vault():
    door = (f'<div class="lqt tr-sun vj-2-sun" data-tr="sun" style="{INK}"><div class="trL trA">{vault_locked()}</div>'
            f'<div class="trL trB">{vault_list()}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    b = wrap(vault_top() + f'<div class="vj-2-main">{door}</div>')
    return fig(b, cls="vj-2-vault", ctl="rm",
               label="⑨ 기밀 서고 — 「열기」 → 밀랍 봉인이 갈라지고 검은 태양 문 (눌러 보기)",
               sub="앱에서 기밀 서고는 위키가 아니라 서재 패널의 자리(LibraryLists.kt 222–362) — 화면은 앱 그대로 그리고 브리프대로 이 구역에 둠. 잠긴 화면: 진홍 밀랍 봉인 176dp + 「기밀 서고가 잠겨 있어요」 + 안내 + 「열기」(J 육각 48dp). "
                   "「열기」 → (기기 인증 창은 생략) → 봉인이 갈라져 조각이 밀려남 1100ms → 검은 태양 문이 열리며 서고 안 900ms(WaxSeal.kt 72–73 · Transitions.kt, 셰이더 원본). 문은 위 막대 아래 칸만 덮음(앱 그대로). "
                   "안: 보라 면 알림 + 프로젝트 줄, 위 막대에 자물쇠(지금 잠그기) → 목록이 바로 빈 바탕 → 문 닫힘 650ms → 봉인을 다시 부음 1500ms. 이 화면의 큰 효과는 이 둘(차례로). 동작 줄이기면 문 없이 바로 · 봉인은 끝 그림(⑩). 큰 연출만 끄면 봉인 없이 글 · 단추만(앱 fx.bigEffects).")


def wiki_rm():
    b = wrap(vault_top() + '<div class="vj-2-main"><div class="vj-2-sun">' + vault_locked("vj-2-seal vj-2-sealr") + '</div></div>')
    return fig(b, cls="vj-2-rmfig", label="⑩ 동작 줄이기 — 기밀 서고 잠금 끝 그림(굳은 봉인)",
               sub="동작 줄이기면 봉인은 붓는 과정 없이 끝 그림(WaxSeal reducedMotion — 굳은 진홍 봉인), 「열기」 → 인증 뒤 문 없이 바로 서고 안(LibraryLists.kt 344–357: fx.live 아니면 LiquidTransition 없이 바꿈). "
                   "봉인은 그대로 앱 셰이더로 한 번 그린 그림. 이 구역에서 돌린 큰 효과는 봉인 · 문뿐(패널로 위키에 들어올 때의 수은 막 — LiquidNav.kt 70–78 — 은 움직임 모듈 몫, 보관 → 금 리본은 사건 문서만 — 보드 ⑨).")


WK_REF = [
    ("분류 칩 · 관계 칩", "32 → 48dp · 사이 6 → 8dp · 고름 = 라일락 + ✓(맨 앞)", "아이콘 탭 줄, 지금 = 고리 — 3(고리 대신 앱 라일락 + ✓)", "라일락 면 · 글 · 1dp 테(AccentColors.kt 43–62) · 「전체 N」 · 다시 누르면 전체"),
    ("카드", "테 hairline → 3 : 1 · 글 115%", "짙은 반투명 행 + 1px 테 — 3(행 대신 앱 카드)", "격자 168dp · 초상 32dp / 분류 배지 · 분류 이름 라일락 · 명조 제목 17sp · ★ · 설명 2줄 · 소속(WikiListScreen.kt 197–240)"),
    ("위 막대", "목록 = 한 줄 「위키」 / 문서 = 2단 머리(「위키 · 인물」 위 줄)", "2단 머리 — 5", "≡ / ← · 저장 상태 · ★ · 자물쇠 · ⋮(PageDetailScreen.kt 374–430)"),
    ("새 문서 시트", "종류 칸 40 → 48dp · 고른 칸 3 : 1 테 + 굵게 · 입력칸 테 3 : 1 · 육각 단추", "육각 알약 — 5", "순서 · 글 · 자리 글 · 포커스 보라(accentTextFieldColors) · 만들기 끔 조건(NewDocSheet.kt 206–389)"),
    ("문서 메뉴", "줄 48 → 55dp · 삭제 = 붉은 글 + 아이콘", "—", "다섯 항목 · 순서"),
    ("확인 창", "남청 붓질 띠 제목 · 육각", "남색 붓질 띠 — 5", "글 · 「보관」 안내"),
    ("빈 상태", "글만 115%", "빈 화면 = 명조 한 줄 + 다음 안내 — 1", "세 갈래 글 · 그림 없음"),
    ("떠 있는 단추", "육각 56dp · + 만", "육각 알약 — 5", "칩을 고르면 읽어 주기 이름이 「새 <분류> 문서」"),
    ("금", "즐겨찾기 별 · 패널 금 선 · 장 번호(앱에 있는 금만)", "고른 것 금 테 — 쓰지 않음(앱 라일락 · 보라)", "mark #C2AE98 / #76685A"),
]
WK_SPEC = [
    ("분류 칩", "48dp(그림, 앱 32dp) · 모서리 8dp · 아이콘 · ✓ 18dp · 14 → 16.1sp · 사이 8dp", "안 고름 = #8c8c8c / #7a7a7a 테 · 2단 글 / 고름 = subtleContainer + subtle 테 · 글(8.07 / 4.62 — 밝게 주의)", "즉시(앱 그대로)"),
    ("카드", "최소 168dp 폭 · 안 여백 12dp · 모서리 16dp · 초상 32dp · 제목 명조 17/23 → 19.6/26.5sp · 설명 14 → 16.1sp 2줄", "surface + 테 3 : 1 + 그림자 1dp · 분류 이름 subtle", "누름 = 물결(M3)"),
    ("종류 칸", "48dp(앱 40dp) · 홈 3dp · 칸 사이 2dp · 13sp → 15sp SemiBold, 한 줄", "홈 surfaceContainer · 고른 칸 surface + 3 : 1 테 + 800", "즉시"),
    ("입력칸", "56dp · 모서리 4dp · 라벨 12sp → 13.8sp · 글 16sp → 18.4sp", "테 #8c8c8c / #7a7a7a · 포커스 accent 2dp", "포커스 즉시"),
    ("문서 메뉴", "줄 48 → 55dp · 아이콘 24dp · 모서리 4dp(M3 메뉴 기본) · 폭 약 248dp", "surfaceContainer + 그림자 · 삭제 error + DeleteForever 아이콘", "150 투명도(근사)"),
    ("떠 있는 단추", "56dp 높이 · 끝 13px · + 24dp", "surface + 3 : 1 테 · 그림자 2dp", "—"),
    ('기밀 서고 봉인 · 문(⑨)', '봉인 176dp(138.9px) · 문 = 위 막대 아래 칸 전체', '진홍 밀랍 #8b1e2b · 종이 = 화면 바탕 · 검은 태양 은 고리(셰이더 원본)', '풀기 1100 → 문 열림 900 / 문 닫힘 650 → 붓기 1500 · 동작 줄이기 = 끝 그림 · 바로'),
]


JS = r"""<script>(()=>{
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const SAMPLE={dl:'그럼 열쇠는 누가 마지막으로 보았습니까?',dr:'에드먼드가 허리춤의 열쇠를 꺼내 보인다.',sc:'같은 날 정오, 연회장'};
const CK='<svg class="ic" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>';
const replay=(el,cls='in')=>{if(!el)return;el.classList.remove(cls);void el.offsetWidth;el.classList.add(cls);};
/* 그림 밑 「동작 줄이기」 · 「처음으로」 */
document.querySelectorAll('.pf.vj-2-pg').forEach(f=>{
  f.querySelectorAll('[data-vj2=rm]').forEach(b=>b.addEventListener('click',()=>{const on=!f.classList.contains('vj-2-rm');f.classList.toggle('vj-2-rm',on);b.setAttribute('aria-pressed',on);}));
});
/* 원고 ① — 고르기 막대 · 화자 메뉴 · 문서 연결 */
document.querySelectorAll('.pf.vj-2-mlive').forEach(f=>{
  const ph=f.querySelector('.ph'),cp=ph.querySelector('.vj-2-cp'),menu=ph.querySelector('.vj-2-spk'),dim=ph.querySelector('.vj-2-dim'),sh=ph.querySelector('.vj-2-sheet'),fd=ph.querySelector('.vj-2-fd'),who=ph.querySelector('.vj-2-who'),send=ph.querySelector('.vj-2-send');
  let cur='리안';
  const setPh=()=>{if(!fd.dataset.txt)fd.innerHTML='<span class="pt">'+PH[cp.dataset.m](cur)+'</span>';};
  const bd=ph.querySelector('.vj-2-bd');
  const reset=()=>{cp.dataset.m='dl';cp.querySelectorAll('.vj-2-seg button').forEach(x=>{const on=x.dataset.m==='dl';x.classList.toggle('on',on);x.setAttribute('aria-selected',on)});menu.hidden=true;dim.hidden=true;sh.hidden=true;delete fd.dataset.txt;cur='리안';send.classList.remove('go');setPh();
    bd.querySelectorAll('[data-new]').forEach(x=>x.remove());if(f.__vj2unsave)f.__vj2unsave();};
  const fill=()=>{fd.dataset.txt=1;fd.innerHTML='<span>'+SAMPLE[cp.dataset.m]+'<span class="vj-2-cur ink"></span></span>';send.classList.add('go');};
  const sendIt=()=>{if(!fd.dataset.txt)fill();const t=cp.dataset.m,lk=fd.textContent.replace(/\[\[(.+?)\]\]/g,'<span class="vj-2-lk">$1</span>');
    const b=document.createElement('div');b.className='vj-2-b';b.dataset.t=t;b.dataset.new=1;
    b.innerHTML=t==='dl'?'<div class="vj-2-dl">'+who.innerHTML+'<div class="cl"><span class="vj-2-nm">'+(cur||'이름 없음')+'</span><div class="vj-2-tx">'+lk+'</div></div></div>':'<div class="vj-2-'+(t==='dr'?'dri':'sci')+'">'+lk+'</div>';
    bd.appendChild(b);delete fd.dataset.txt;send.classList.remove('go');setPh();menu.hidden=true;if(f.__vj2save)f.__vj2save();};
  f.querySelector('[data-vj2=reset]').addEventListener('click',reset);
  f.querySelector('[data-vj2run=send]').addEventListener('click',sendIt);
  ph.addEventListener('click',e=>{
    const m=e.target.closest('.vj-2-seg [data-m]'),w=e.target.closest('[data-who]'),pk=e.target.closest('[data-pick]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.vj-2-seg button').forEach(x=>{const on=x===m;x.classList.toggle('on',on);x.setAttribute('aria-selected',on)});menu.hidden=true;setPh();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('[data-who]').forEach(x=>{const on=x===w;x.classList.toggle('on',on);const c=x.querySelector('.ck');if(c)c.innerHTML=on?CK:'';});
      const a=w.querySelector('.vj-2-av');who.innerHTML=a?a.outerHTML:'<span class="vj-2-av">?</span>';menu.hidden=true;setPh();return;}
    if(pk){fd.dataset.txt=1;fd.innerHTML='<span>[['+pk.dataset.pick+']]<span class="vj-2-cur ink"></span></span>';send.classList.add('go');sh.hidden=true;dim.hidden=true;return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)replay(menu);return;}
    if(e.target.closest('.vj-2-send')){if(fd.dataset.txt)sendIt();return;}
    if(e.target.closest('.vj-2-fd')){if(!fd.dataset.txt)fill();menu.hidden=true;return;}
    if(e.target.closest('[data-a=att]')&&cp.dataset.m==='dr'){dim.hidden=false;sh.hidden=false;replay(dim);replay(sh);return;}
    if(e.target.closest('.vj-2-dim')){sh.hidden=true;dim.hidden=true;return;}
    if(!e.target.closest('.vj-2-spk'))menu.hidden=true;
  });
});
/* 원고 ④ — 삭제 확인 · 괘선 알림 · 되돌리기 */
document.querySelectorAll('.pf.vj-2-mconf').forEach(f=>{
  const ph=f.querySelector('.ph'),dim=ph.querySelector('[data-dim]'),d=ph.querySelector('.vj-2-dlg'),t=ph.querySelector('.vj-2-rt'),b=ph.querySelector('.vj-2-b[data-id=b7]');
  const reset=()=>{b.classList.remove('gone');t.hidden=true;dim.hidden=false;d.hidden=false;replay(dim);replay(d);};
  f.querySelector('[data-vj2=reset]').addEventListener('click',reset);
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='no'){dim.hidden=true;d.hidden=true;return;}
    if(a&&a.dataset.a==='yes'){dim.hidden=true;d.hidden=true;b.classList.add('gone');t.hidden=false;replay(t);return;}
    if(e.target.closest('[data-undo]')){b.classList.remove('gone');t.hidden=true;return;}
  });
});
/* 추리 보드 ① — 고르기 · 연결 · 관계 연결 */
document.querySelectorAll('.pf.vj-2-blive').forEach(f=>{
  const ph=f.querySelector('.ph'),bar=ph.querySelector('.vj-2-bar'),lb=ph.querySelector('.vj-2-lb'),fab=ph.querySelector('.vj-2-fw'),dim=ph.querySelector('.vj-2-dim'),sh=ph.querySelector('.vj-2-rels'),
        ln=ph.querySelector('.vj-2-ln [data-e=e5]'),el=ph.querySelector('.vj-2-el.new'),inp=sh.querySelector('[data-in]');
  let st='idle',sel=null;
  const E={e1:['c2','c1'],e2:['c1','c3'],e4:['c5','c2'],e5:['c6','c5'],e6:['c5','c7']};
  const strong=()=>{ph.querySelectorAll('.vj-2-ln g').forEach(g=>{const p=E[g.dataset.e];g.classList.toggle('strong',!!sel&&p&&p.includes(sel.dataset.id));});
    ph.querySelectorAll('.vj-2-el').forEach(x=>x.classList.remove('st'));};
  const show=s=>{st=s;bar.hidden=s!=='picked';lb.hidden=s!=='linking';fab.hidden=s==='picked'||s==='linking';dim.hidden=sh.hidden=s!=='naming';if(s==='naming'){replay(dim);replay(sh);}};
  const unsel=()=>{ph.querySelectorAll('.vj-2-n').forEach(n=>n.classList.remove('on'));sel=null;strong();};
  let from=null;
  const pick=n=>{unsel();sel=n;n.classList.add('on');strong();bar.querySelector('.hd').textContent=n.dataset.t+' · '+n.dataset.kind;
    bar.querySelector('[data-b=open] span').textContent=['메모','각주','분기'].includes(n.dataset.kind)?'편집':'열기';show('picked');};
  const josa=t=>{const c=t.charCodeAt(t.length-1)-44032;return c>=0&&c<11172&&c%28?'과':'와';};
  const josa2=t=>{const c=t.charCodeAt(t.length-1)-44032;return c>=0&&c<11172&&c%28?'은':'는';};
  const setChip=c=>{sh.querySelectorAll('[data-rel]').forEach(x=>{const on=x===c;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on);const i=x.querySelector('svg');
      if(on){x.insertAdjacentHTML('afterbegin',CK);}else if(i&&x.classList.contains('vj-2-chip')&&i.innerHTML.includes('M5 12.5')){i.remove();}});
    inp.innerHTML='<span class="lb">관계 이름 (선 위에 보여요)</span>'+(c?'<span>'+c.dataset.rel+'</span>':'<span class="ph0">예: 스승</span>');};
  const reset=()=>{if(window.VJ2&&VJ2.unlink)VJ2.unlink(f);unsel();ln.classList.remove('on');el.classList.remove('on');el.textContent='원인';setChip(null);show('idle');};
  f.querySelector('[data-vj2=reset]').addEventListener('click',reset);
  ph.addEventListener('click',e=>{
    const n=e.target.closest('.vj-2-n'),b=e.target.closest('[data-b]'),r=e.target.closest('[data-rel]');
    if(st==='moment')return;
    if(st==='naming'){
      if(r){setChip(r.classList.contains('on')?null:r);return;}
      if(b&&(b.dataset.b==='save'||b.dataset.b==='bare')){const c=sh.querySelector('[data-rel].on');if(sh.dataset.nw){el.textContent=(b.dataset.b==='save'&&c)?c.dataset.rel:'';el.classList.toggle('on',!!el.textContent);}unsel();show('idle');}
      return;}
    if(e.target.closest('[data-cancel]')){unsel();show('idle');return;}
    if(b){if(b.dataset.b==='link'&&sel){from=sel;lb.querySelector('span').textContent='「'+sel.dataset.t+'」'+josa(sel.dataset.t)+' 연결할 노드를 누르세요';show('linking');}return;}
    if(st==='linking'){if(n&&n!==from){n.classList.add('on');const nw=from.dataset.id==='c6'&&n.dataset.id==='c5';
        const A=from.dataset.t,B=n.dataset.t,ps=sh.querySelectorAll('.vj-2-pair span');ps[0].textContent=A;ps[1].textContent=B;
        sh.querySelector('.vj-2-q').innerHTML=A+'에게 '+B+josa2(B)+'…<br>위키 문서의 「관계」에도 같이 저장돼요.';sh.dataset.nw=nw?1:'';
        const go=()=>{if(nw)ln.classList.add('on');unsel();show('naming');};lb.hidden=true;st='moment';
        if(window.VJ2&&VJ2.link)VJ2.link(f,from,n,go);else go();}return;}
    if(n){pick(n);return;}
    if(e.target.closest('.vj-2-cv')){unsel();show('idle');}
  });
});
/* 추리 보드 ③ — 체크 · 개수 */
document.querySelectorAll('.pf.vj-2-bsheet').forEach(f=>{
  const ph=f.querySelector('.ph'),add=ph.querySelector('[data-add]'),lab=ph.querySelector('[data-addl]'),all=ph.querySelector('[data-all] b');
  const count=()=>{const rows=[...ph.querySelectorAll('[data-ck]')],n=rows.filter(r=>r.getAttribute('aria-checked')==='true').length;
    lab.textContent=n?n+'개 추가':'추가';add.classList.toggle('off',!n);add.disabled=!n;all.textContent=n===rows.length?'선택 해제':'전체 선택';};
  const set=(r,on)=>{r.setAttribute('aria-checked',on);const c=r.querySelector('.vj-2-ck');c.classList.toggle('on',on);c.innerHTML=on?'<svg class="ic" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>':'';};
  ph.addEventListener('click',e=>{const r=e.target.closest('[data-ck]');
    if(r){set(r,r.getAttribute('aria-checked')!=='true');count();return;}
    if(e.target.closest('[data-all]')){const rows=[...ph.querySelectorAll('[data-ck]')],every=rows.every(x=>x.getAttribute('aria-checked')==='true');rows.forEach(x=>set(x,!every));count();}});
});
/* 위키 ① — 분류 칩 */
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.vj-2-wlive').forEach(f=>{
  const ph=f.querySelector('.ph'),em=ph.querySelector('.vj-2-wem'),fb=ph.querySelector('.vj-2-fw button');
  const ICO={};ph.querySelectorAll('[data-c]').forEach(c=>{ICO[c.dataset.c]=c.querySelector('svg')?c.querySelector('svg').outerHTML:'';});
  let sel=null;
  ph.addEventListener('click',e=>{const c=e.target.closest('[data-c]');if(!c)return;
    const k=c.dataset.c;sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>{const on=(x.dataset.c==='all'&&!sel)||x.dataset.c===sel;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on);
      const s=x.querySelector('svg');if(s)s.remove();const ico=on?CK:(x.dataset.c==='all'?'':ICO[x.dataset.c]);if(ico)x.insertAdjacentHTML('afterbegin',ico);});
    let n=0;ph.querySelectorAll('.vj-2-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fb.setAttribute('aria-label',sel?'새 '+NAMES[sel]+' 문서':'새 문서');
    em.hidden=!!n;em.innerHTML=n?'':'<div class="vj-2-empty"><b>아직 '+NAMES[sel]+' 문서가 없어요</b><p>오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.</p></div>';
  });
});
})();</script>"""


JS_CORE = r"""
window.VJ2 = window.VJ2 || (() => {
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a));
  const bez = (x1, y1, x2, y2) => (x) => { x = cl(x); let lo = 0, hi = 1, t = .5; for (let i = 0; i < 28; i++) { t = (lo + hi) / 2; const bx = 3 * (1 - t) * (1 - t) * t * x1 + 3 * (1 - t) * t * t * x2 + t * t * t; if (bx < x) lo = t; else hi = t; }
    return 3 * (1 - t) * (1 - t) * t * y1 + 3 * (1 - t) * t * t * y2 + t * t * t; };
  const E = { emd: bez(.05, .7, .1, 1), ema: bez(.3, 0, .8, .15), std: bez(.2, 0, 0, 1) };
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.vj-2-kick-none', null); };
  // 내 보기로 묶기: id · grp를 「vj2」로 바꿔 다른 모듈의 data-lq2 「tr:… · mo:…」 단추가 찾지 못하게, freeze는 이 모듈만 쓰게
  const own = (v) => { if (!v || v.__vj2) return; v.__vj2 = 1; v.id = 'vj2:' + (v.id || ''); v.grp = 'vj2'; let fz = v.freeze;
    Object.defineProperty(v, 'freeze', { configurable: true, get() { return fz; }, set(x) { if (v.__vj2o) fz = x; } }); };
  const mine = () => { const l = L(); if (!l) return 0; let n = 0; l.views.forEach((v) => { if (v.el && v.el.closest && v.el.closest('.vj-2-v')) { own(v); n++; } }); return n; };
  const at = (cv, t) => { const v = viewOf(cv); if (!v) return false; own(v); v.__vj2o = 1; v.freeze = t; v.__vj2o = 0; v.an = {}; v.dirty = true; kick(); return true; };
  const rm = (f) => document.body.classList.contains('rm') || (f && f.classList.contains('vj-2-rm')) || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const run = (f, key, len, seek, done) => { const k = f.__vj2k || (f.__vj2k = {}); cancelAnimationFrame(k[key]); const t0 = performance.now();
    const tick = (now) => { const t = Math.min(len, now - t0); seek(t); if (t < len) k[key] = requestAnimationFrame(tick); else if (done) done(); };
    k[key] = requestAnimationFrame(tick); };
  const stop = (f, key) => { const k = f.__vj2k; if (k) cancelAnimationFrame(k[key]); };
  const ready = (cb) => { const go = (n = 150) => { if (L() || n <= 0) { mine(); cb(); return; } requestAnimationFrame(() => go(n - 1)); };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => go()); else go(); };
  const drawSeal = (cv, t, b, paper) => {
    if (typeof GLX === 'undefined' || !GLX || GLX.lost) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return false;
    const d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(__MARKL__), uMet: .06, uPaper: GLX.lin(paper || '#111111'), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); cv.classList.add('on'); return true;
  };
  return { cl, sg, E, L, viewOf, kick, own, mine, at, rm, run, stop, ready, drawSeal };
})();
"""

JS_FX = r"""
(() => {
  const V = VJ2;
  const SV = { '저장 중': __SYNC__, '저장됨': __CLOUD__ };
  // 원고 ① 보내기 → 「저장 중」 → 「저장됨」 + 저장 물결(앱 SaveMoment 900, Editor.kt 588–636)
  document.querySelectorAll('.pf.vj-2-mlive').forEach((f) => {
    const sh = f.querySelector('.lqm6.vj-2-svh'), cv = sh.querySelector('canvas.lqo'), line = sh.querySelector('[data-a=line]'), sv = f.querySelector('.vj-2-top .vj-2-sv');
    const place = () => { const r0 = sh.getBoundingClientRect(), r = sv.getBoundingClientRect(), k = r0.width / (sh.offsetWidth || 1);
      line.style.cssText = `left:${((r.left - r0.left) / k + 6.3).toFixed(1)}px;top:${((r.bottom - r0.top) / k + 1.6).toFixed(1)}px;width:${(r.width / k - 12.6).toFixed(1)}px;height:1.6px`; };
    const setS = (s) => { sv.innerHTML = SV[s] + s; };
    f.__vj2save = () => { V.stop(f, 'save'); clearTimeout(f.__vj2t); sh.classList.remove('vj-2-on'); setS('저장 중');
      f.__vj2t = setTimeout(() => { setS('저장됨'); if (V.rm(f)) return; place(); sh.classList.add('vj-2-on'); V.at(cv, 0);
        V.run(f, 'save', 900, (t) => V.at(cv, t / 900), () => { sh.classList.remove('vj-2-on'); V.at(cv, 0); }); }, 300); };
    f.__vj2unsave = () => { V.stop(f, 'save'); clearTimeout(f.__vj2t); sh.classList.remove('vj-2-on'); setS('저장됨'); };
    V.ready(() => { V.at(cv, 0); place(); });
  });

  // 원고 ⑦ 패널의 장 → 장 넘기기 물결(앱 PageWave 960 · 거꾸로 700, LiquidNav.kt 63–69)
  document.querySelectorAll('.pf.vj-2-mwide').forEach((f) => {
    const host = f.querySelector('.lqt.vj-2-wv'), A = host.querySelector('.trA'), Bl = host.querySelector('.trB'), cv = host.querySelector(':scope > canvas.lqo');
    const pool = {}; f.querySelectorAll('template[data-vj2tpl]').forEach((t) => { pool[t.dataset.vj2tpl] = t.content.firstElementChild; }); pool[1] = A.firstElementChild;
    let cur = 1, busy = false;
    const sync = () => f.querySelectorAll('[data-vj2ch]').forEach((r) => r.classList.toggle('cur', +r.dataset.vj2ch === cur));
    const seek = (p) => { if (!V.at(cv, p)) Bl.style.clipPath = p > .5 ? 'none' : 'inset(100% 0 0 0)'; };
    const go = (j) => { if (busy || j === cur || !pool[j]) return; const fwd = j > cur, len = fwd ? 960 : 700;
      if (V.rm(f)) { A.replaceChildren(pool[j]); cur = j; sync(); return; }
      busy = true; cur = j; sync();
      if (fwd) Bl.replaceChildren(pool[j]); else { Bl.replaceChildren(A.firstElementChild); A.replaceChildren(pool[j]); }
      seek(fwd ? 0 : 1);
      V.run(f, 'wave', len, (t) => seek(fwd ? t / len : 1 - t / len), () => { A.replaceChildren(pool[j]); Bl.replaceChildren(); seek(0); Bl.style.clipPath = 'inset(100% 0 0 0)'; busy = false; }); };
    f.addEventListener('click', (e) => { const r = e.target.closest('[data-vj2ch]'); if (r) go(+r.dataset.vj2ch); });
    f.__vj2go = go;
    V.ready(() => seek(0));
  });

  // 추리 보드 ① 연결 은 줄(앱 LinkMoment 900, done .7 = 630ms에 선 + 관계 시트)
  V.link = (f, a, b, done) => {
    const host = f.querySelector('.lqm6.vj-2-lkh'); if (!host || V.rm(f)) { done(); return; }
    const cv = host.querySelector('canvas.lqo'), na = host.querySelector('[data-a=na]'), nb = host.querySelector('[data-a=nb]');
    if (!host.__d) host.__d = [na.style.cssText, nb.style.cssText];
    if (a.dataset.id === 'c6' && b.dataset.id === 'c5') { na.style.cssText = host.__d[0]; nb.style.cssText = host.__d[1]; }
    else {   // 다른 두 노드: 가운데를 잇는 선이 노드 테와 만나는 점
      const r0 = host.getBoundingClientRect(), k = r0.width / (host.offsetWidth || 1);
      const box = (el) => { const r = el.getBoundingClientRect(); return { x: (r.left - r0.left) / k, y: (r.top - r0.top) / k, w: r.width / k, h: r.height / k }; };
      const A = box(a), B = box(b), ca = [A.x + A.w / 2, A.y + A.h / 2], cb = [B.x + B.w / 2, B.y + B.h / 2];
      const edge = (R, c, o) => { const dx = o[0] - c[0], dy = o[1] - c[1], s = Math.min(Math.abs(R.w / 2 / (dx || 1e-6)), Math.abs(R.h / 2 / (dy || 1e-6))); return [c[0] + dx * s, c[1] + dy * s]; };
      const pa = edge(A, ca, cb), pb = edge(B, cb, ca);
      na.style.cssText = `left:${pa[0].toFixed(1)}px;top:${pa[1].toFixed(1)}px;width:1px;height:1px`; nb.style.cssText = `left:${pb[0].toFixed(1)}px;top:${pb[1].toFixed(1)}px;width:1px;height:1px`; }
    let shown = false; host.classList.add('vj-2-on'); V.at(cv, 0);
    V.run(f, 'link', 900, (t) => { V.at(cv, t / 900); if (t >= 630 && !shown) { shown = true; done(); } },
      () => { host.classList.remove('vj-2-on'); V.at(cv, 0); if (!shown) done(); });
  };
  V.unlink = (f) => { V.stop(f, 'link'); const host = f.querySelector('.lqm6.vj-2-lkh'); if (host) { host.classList.remove('vj-2-on'); V.at(host.querySelector('canvas.lqo'), 0); } };
  document.querySelectorAll('.pf.vj-2-blive').forEach((f) => V.ready(() => { const h = f.querySelector('.lqm6.vj-2-lkh'); if (h) V.at(h.querySelector('canvas.lqo'), 0); }));

  // 추리 보드 ⑨ 사건 문서 ⋮ › 보관 → 금 리본(앱 CaseSolvedBand: 리본 1800 · 은 줄기 900 · 1800ms 뒤 350 강조 가속으로 사라짐)
  document.querySelectorAll('.pf.vj-2-bsolve').forEach((f) => {
    const ph = f.querySelector('.ph'), band = ph.querySelector('.vj-2-band'), tst = ph.querySelector('.vj-2-rt'), menu = ph.querySelector('.vj-2-menu'),
          mcv = band.querySelector('.lqm6 canvas.lqo'), rcv = band.querySelector('.st6 canvas');
    const rib = () => V.viewOf(rcv);
    const seek = (ms, playing) => { band.style.opacity = (1 - V.E.ema(V.sg(ms, 1800, 2150))).toFixed(3);
      const v = rib(); if (v) { V.own(v); v.still = !playing; v.an = { m: { t0: performance.now() - Math.min(ms, 1800), dur: 1800 } }; v.dirty = true; V.kick(); }
      V.at(mcv, V.sg(ms, 0, 900)); };
    const still = () => { const v = rib(); if (v) { V.own(v); v.still = true; } };
    const stop = () => { V.stop(f, 'solve'); band.classList.remove('live'); band.style.opacity = 0; still(); };
    const toastOn = () => { tst.hidden = false; tst.classList.remove('in'); void tst.offsetWidth; tst.classList.add('in'); clearTimeout(f.__vj2t); f.__vj2t = setTimeout(() => { tst.hidden = true; }, 4000); };
    const archive = () => { menu.hidden = true; stop(); toastOn();
      if (V.rm(f)) return;
      band.classList.add('live');
      V.run(f, 'solve', 2150, (t) => seek(t, true), () => { band.classList.remove('live'); still(); }); };
    const reset = () => { stop(); clearTimeout(f.__vj2t); tst.hidden = true; menu.hidden = false; };
    f.addEventListener('click', (e) => {
      if (e.target.closest('[data-vj2=reset]')) { reset(); return; }
      if (!e.target.closest('.ph')) return;
      if (e.target.closest('[data-vj2run=archive]')) { archive(); return; }
      if (e.target.closest('.vj-2-band.live')) { V.stop(f, 'solve'); const o = +band.style.opacity || 1;
        band.animate([{ opacity: o }, { opacity: 0 }], { duration: 175 }); setTimeout(stop, 170); return; }
      if (e.target.closest('[aria-label="문서 메뉴"]')) { menu.hidden = !menu.hidden; return; }
      if (e.target.closest('[data-undo]')) { tst.hidden = true; return; }
      if (!e.target.closest('.vj-2-menu')) menu.hidden = true;
    });
    f.__vj2 = { seek, archive, reset };
    V.ready(() => { still(); band.style.opacity = 0; V.at(mcv, 0); });
  });

  // 위키 ⑨ 기밀 서고 — 봉인 풀림 1100 → 검은 태양 900 / 닫힘 650 → 봉인 다시 부음 1500(LibraryLists.kt 230–242)
  document.querySelectorAll('.pf.vj-2-vault').forEach((f) => {
    const host = f.querySelector('.lqt.vj-2-sun'), cv = host.querySelector(':scope > canvas.lqo'), Bl = host.querySelector('.trB'), sc = f.querySelector('canvas.vj-2-seal'),
          lst = f.querySelector('.vj-2-vls'), lock = f.querySelector('[data-vj2run=lock]');
    let inside = false, busy = false;
    // 끝 자리(0 · 1)는 GL이 그리지 못하는 때(화면 밖 · 숨은 창)에도 맞게 직접 둔다 — GL이 그리면 같은 값으로 덮어씀
    const sun = (t) => { if (!V.at(cv, t) || t >= 1 || t <= 0) Bl.style.clipPath = t >= 1 ? 'none' : `circle(${(t * 75).toFixed(1)}% at 50% 46%)`; };
    const seal = (t, b) => V.drawSeal(sc, t, b, '#111111');
    const go = (a) => { if (busy || (a === 'open') === inside) return; busy = true;
      if (V.rm(f)) { if (a === 'open') { seal(1, 1); sun(1); inside = true; lock.hidden = false; } else { lst.hidden = false; sun(0); seal(1, 0); inside = false; lock.hidden = true; } busy = false; return; }
      if (a === 'open') { lst.hidden = false;
        V.run(f, 'vault', 2000, (t) => { seal(1, V.cl(t / 1100)); sun(V.sg(t, 1100, 2000)); }, () => { inside = true; busy = false; lock.hidden = false; }); }
      else { lock.hidden = true; lst.hidden = true;
        V.run(f, 'vault', 2150, (t) => { sun(1 - V.sg(t, 0, 650)); if (t < 650) seal(1, 1); else seal(V.sg(t, 650, 2150), 0); }, () => { lst.hidden = false; inside = false; busy = false; }); } };
    f.addEventListener('click', (e) => { const r = e.target.closest('[data-vj2run]'); if (!r) return; const a = r.dataset.vj2run; if (a === 'open' || a === 'lock') go(a); });
    f.__vj2go = go;
    V.ready(() => { sun(0); let n = 120; const tryS = () => { if (!seal(1, 0) && n-- > 0) requestAnimationFrame(tryS); }; tryS(); });
  });
  // 위키 ⑩ 동작 줄이기 — 굳은 봉인 끝 그림
  document.querySelectorAll('canvas.vj-2-sealr').forEach((c) => V.ready(() => { let n = 120; const tryS = () => { if (!V.drawSeal(c, 1, 0, '#111111') && n-- > 0) requestAnimationFrame(tryS); }; tryS(); }));
})();
"""

RIB_GUARD = ("<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
             "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")



def _diff(items):
    return ('<h3 style="margin-top:16px">앱보다 커진 곳 · 일부러 다르게 한 곳</h3><ul style="margin:6px 0 0;padding-left:18px;font-size:13px;line-height:1.6">'
            + "".join(f"<li>{x}</li>" for x in items) + "</ul>")


# 잰 값: WebKit에서 이 페이지를 그려 --vj-fs를 1 · 1.15 · 1.495로 바꿔 가며 잼(300px 틀 = 380dp)
MS_REVIEW = [
    ("사용성", "보이는 블록(편집기 ①, 입력 묶음 제외)", "앱 100% 7개 → J 6개 → 130% 4개", "블록 높이 합이 앱 대비 약 1.2배 · 1.7배. 긴 대사는 130%에서 3–4줄"),
    ("사용성", "누르는 것 최소", "보이는 단추 · 칸 · 메뉴 줄 모두 38px(48dp) 이상", "숨은 칸(줄어든 초상 · 클립, 크기 0.6배 · 투명)은 누를 수 없음"),
    ("사용성", "앱에서 그대로 둔 예외", "위 막대 아이콘 단추끼리 사이 0(48dp 칸이 맞붙음) · 고르기 막대 칸 사이 2dp(한 덩어리 조작) · 찾기 칸은 테 없이 면만(#222 / #191919 = 1.11 : 1)", "찾기 칸은 돋보기 · 자리 글로 알아봄 — 3 : 1 테를 더할지 정해 주실 것"),
    ("사용성", "누르는 것 사이", "확인 창 단추 6.3px(8dp) · 수정 줄 「취소」와 글 8dp 이상", "앱 확인 창 글자 단추 사이 8dp와 같음"),
    ("사용성", "가장 작은 글", "10.9px(「원고」 위 줄 · 「저장됨」 12sp × 1.15) — 10px 아래 없음", "130%에서는 14.2px"),
    ("사용성", "130% 줄바꿈 · 잘림", "위 막대 제목 · 위 줄 · 「저장됨」 한 줄 그대로, 고르기 막대 「대사 · 지침 · 장면」 안 잘림, 삽입 줄 「「리안이 자물쇠를 들여다보…」」 말줄임(앱 100%에서도 말줄임)", "삽입 줄은 앱도 maxLines 1 — 어느 블록인지는 보라 테로 따로 보임"),
    ("사용성", "화자 메뉴 · 블록 메뉴", "화자 메뉴 줄 6개 · 블록 메뉴 줄 7개 — 100% · 115% · 130% 모두 화면 안(화자 메뉴 높이 300 → 337 → 424px)", "화자 메뉴가 고르기 막대를 덮음(앱 팝업도 초상 위로 뜸)"),
    ("사용성", "문서 연결 시트", "보이는 줄 앱 5 → J 5 → 130% 4", "찾기 칸이 맨 위라 줄이 적어도 찾아 고를 수 있음"),
    ("난잡함", "더한 것", "육각 단추의 양 끝 작은 마름모 · 묶음 머리 ◆ · 확인 창 붓질 띠 · 괘선 알림 — 원고 한 화면에 육각 단추 0–2개", "붓질 띠는 확인 창 제목 한 곳뿐이라 눈에 띄는 장식이 한 번에 하나"),
    ("난잡함", "색", "보라(고른 것) · 남청(링크) · 라일락 없음 · 붉은색(삭제 한 줄)", "흑백이 대부분 — 앱과 같은 비율"),
    ("난잡함", "답답함", "대사 한 줄 글자 수 앱 약 19자 → J 16자 → 130% 13자 — 115%는 줄바꿈이 조금 늘 뿐 빽빽해지지 않음, 130%는 블록마다 줄바꿈", "위 막대는 2단 머리여도 51 → 52px(64 → 66dp)로 거의 그대로"),
    ('난잡함', '큰 효과', '한 화면에 하나 — ① 저장 물결, ⑦ 장 넘기기 물결(위 막대 작은 은 방울 · 편집기 칸 전체 물결)', '물결이 도는 동안에도 패널은 그대로라 어디로 가는지 보임'),
]
BD_REVIEW = [
    ("사용성", "노드 제목 말줄임", "앱 100% 없음 → J 「에드먼드 그레이」 말줄임 → 130% 「은 식기 도난」도", "노드 크기는 앱 168×56dp 고정(MapLogic). 글만 커져 이름이 잘림 — 정해 주실 것"),
    ("사용성", "아래 막대 칸 글", "100% · 115% 다섯 칸 모두 한 줄, 130% 「각주 달기」 「분기 추가」 말줄임(칸 폭 약 48px)", "앱은 maxLines 1 + 잘림(Clip) — J는 말줄임 「…」으로 잘린 것을 알림"),
    ("사용성", "누르는 것 최소 · 사이", "칸 48 × 51px(앱 100% 48 × 44) · 사이 6.3px(8dp, 앱 4dp) · 맞추기 · 정리 38px 높이", "노드는 133 × 44px(앱 그대로)"),
    ("사용성", "가장 작은 글", "10.0px(노드 종류 · 이름표 11sp × 1.15 = 9.98 → 최소 10px로 올림)", "앱 100%는 8.7px"),
    ("사용성", "문서 노드 시트", "보이는 줄 앱 4 → J 4 → 130% 3", "체크는 18dp 그림 · 줄 전체가 누르는 자리"),
    ("사용성", "선 구분", "관계 = 실선 + 화살촉, 각주 · 분기 = 점선 — 색이 같아도 모양으로 구분(앱 그대로)", "범례 없음(앱에 없음)"),
    ("난잡함", "더한 것", "칸 · 메모 · 노드 테(3 : 1)가 판 위 선이 늘어난 느낌 — 노드 여섯에 테 여섯", "점 격자와 겹쳐 조금 바빠 보임. 테를 hairline으로 두고 고른 노드만 굵게 하는 쪽도 가능"),
    ("난잡함", "펼친 화면 ⑦", "육각 단추가 한 화면에 일곱(오른쪽 칸 할 일 다섯 + 맞추기 + 떠 있는 단추) — 오른쪽 칸 세로 육각 더미가 가장 바쁨", "앱도 단추 다섯을 세로로 쌓는다(채운 「연결」 + 테 단추 넷, NodesScreen.kt 835–836). 보조 넷은 앱 둥근 테 단추로 두고 주 「연결」만 육각으로 할지 정해 주실 것"),
    ("난잡함", "답답함", "판은 그대로라 답답함 없음. 아래 막대 높이 앱 81px → J 90px(+11%) → 130% 111px — 판 아래쪽을 더 가림", "130% 그림은 고른 노드가 막대 뒤로 숨지 않게 「리안」을 골랐음"),
    ('난잡함', '큰 효과', '① 은 줄 900ms 하나 · ⑨ 금 리본 띠 하나(2.15초) — 겹치지 않음', '리본 띠는 문서 가운데를 덮지만 누르면 바로 닫히고, 알림 글은 그 아래에 따로'),
    ('사용성', '⑩ 동작 줄이기', '이름 시트가 판 아래 절반을 덮어 새 선이 가려짐 — 그림은 판을 위로 옮겨 둠', '앱도 같은 시트(관계 연결) — 선이 보이게 판을 옮기는 건 사용자 몫'),
]
WK_REVIEW = [
    ("사용성", "보이는 카드(목록 ①)", "다 보이는 카드 앱 6 → J 6 → 130% 4", "칩 줄 · 찾기 칸이 커져 첫 줄이 약간 내려감"),
    ("사용성", "카드 제목 말줄임", "앱 100% 없음 → J 「에드먼드 그레이」 말줄임 → 130% 「은 식기 도난」도", "두 칸 격자(168dp)라 글이 커지면 이름이 잘림 — 설명은 앱처럼 두 줄 말줄임"),
    ("사용성", "칩 줄 한 화면", "다 보이는 칩 앱 3 → J 3 → 130% 2(나머지는 옆으로 넘김)", "앱 칩 32dp → J 48dp라 칩 하나가 넓어짐"),
    ("사용성", "문서 위 막대 제목", "보이는 폭 / 글 폭: 앱 80/111px → J 77/127 → 130% 68/165 — 셋 다 말줄임", "아이콘 셋 + 저장 상태 때문 — 앱부터 「에드먼…」. 본문 머리에 이름이 크게 다시 나옴"),
    ("사용성", "종류 칸(130%)", "여섯 칸 모두 41px 폭에 두 글자 다 들어감(잘림 없음)", "앱 softWrap = false 그대로"),
    ("사용성", "누르는 것 최소 · 사이", "칩 38px 높이 · 사이 6.3px(8dp, 앱 6dp) · 시트 단추 사이 7.9px", "—"),
    ("난잡함", "더한 것", "칩 ✓ · 카드 테 3 : 1 — 카드 여섯 장에 진한 테가 생겨 목록이 격자처럼 보임", "카드 그림자는 앱 1dp 그대로"),
    ("난잡함", "색", "라일락(칩 · 분류 이름) · 금(별 · 인포박스 선) · 남청(소속 링크) — 앱에 있는 자리만", "새 색 없음"),
    ('난잡함', '큰 효과', '⑨ 봉인 → 문, 문 → 봉인이 차례로(동시에 둘 없음) · 다음 누름은 2초 뒤부터', '목록 · 문서 화면에는 큰 효과 없음'),
]

DIFF_MS = _diff([
    "고르기 막대 칸 36 → 48dp · 고른 칸 테 hairline → 3 : 1 + 굵게 700(앱 SemiBold)",
    "확인 창 · 수정 줄 · 삽입 줄 글자 단추 40dp → 육각 48dp",
    "고른 블록 보라 테 1.5 → 2dp",
    "메뉴 줄 · 목록 줄은 글과 함께 높아짐(48 → 55dp, 56 → 64dp)",
    "밝게: 2단 글 #646464 → #4d4d4d, 입력칸 테 #bbbbbb → #7a7a7a / 어둡게: 입력칸 테 #606060 → #8c8c8c",
    "위 막대 부제를 제목 아래 → 위 줄(2단 머리)로 — 글은 같음",
])
DIFF_BD = [
    "노드 고름 테 2 → 3dp · 선 1.5 → 2dp(고르면 2.5 → 3dp) · 화살촉 7 → 8dp",
    "메모 노드에 3 : 1 테(앱 테 없음) · 노드 테 #606060 → #8c8c8c(밝게 #bbbbbb → #7a7a7a)",
    "아래 막대 칸 사이 4 → 8dp, 칸 56 → 64dp, 보조 칸 3 : 1 테(앱 면만)",
    "관계 칩 32 → 48dp + ✓, 연결 안내 보라 테 1 → 2dp",
    "맞추기 · 정리 · 문서로 시작 · 전체 선택 · 저장 · N개 추가 → 육각 48dp, 떠 있는 단추 → 육각 56dp",
    "아래 막대 칸 글이 넘치면 말줄임(앱은 잘림)",
]
DIFF_BD = _diff(DIFF_BD)
DIFF_WK = _diff([
    "분류 · 관계 칩 32 → 48dp, 칩 사이 6 → 8dp, 고른 칩에 ✓(맨 앞 아이콘 자리 — 앱은 고른 칩도 분류 아이콘)",
    "카드 테 hairline → 3 : 1",
    "새 문서 종류 칸 40 → 48dp · 고른 칸 3 : 1 테 + 800",
    "시트 · 확인 창 단추 40 → 육각 48dp",
    "문서 위 막대 2단 머리(「위키 · 인물」 위 줄)",
])


def _sections():
    return [
        {"id": "vj-manuscript", "nav": "원고", "title": "원고 — 블록 · 입력 묶음 · 화자 · 고르기 막대를 크고 또렷하게",
         "lede": "장 편집기의 구성 · 글 · 누르는 순서는 앱 그대로 두고, 글 115% · 대비 7 : 1 · 누르는 것 48dp · 고름 = 색 + 모양 · 포커스 고리만 더했다. "
                 "글 크기는 하나의 배율 변수(앱 1 · J 1.15 · 글꼴 130% 1.495)를 거친다 — 130% 그림은 J 기본 위에 시스템 글꼴 배율 1.3을 더 얹은 것(앱의 약 150%). 원고 대사는 초상 · 이름 · 글(「역할」 없음). 큰 효과(저장 물결 ① · 장 넘기기 물결 ⑦)는 앱 셰이더 원본으로 돌고, ⑨는 동작 줄이기 끝 그림.",
         "items": [ed_live(), ed_menu(), ed_sheet(), ed_confirm(), ed_empty(), ed_light(), ed_wide(), ed_130(), ed_rm()],
         "notes": notes(MS_REF, MS_SPEC, MS_REVIEW, DIFF_MS)},
        {"id": "vj-board", "nav": "추리 보드", "title": "추리 보드 — 앱 보드 그대로, 고름은 색 + 굵은 테",
         "lede": "판 · 노드 · 선 모양은 앱 MapCanvas 그대로(단서판 부품 없음). 선 종류는 앱이 이미 모양으로 나눈다(관계 = 실선 + 화살촉, 각주 · 분기 = 점선) — J는 새 모양을 더하지 않고 굵기만 키웠다. "
                 "고른 노드 = 보라 + 3dp 테 + 옅은 보라 면, 아래 막대 칸 사이 8dp · 3 : 1 테, 단추는 육각 48dp. 큰 효과(연결 은 줄 ① · 사건 해결 금 리본 ⑨)는 앱 셰이더 원본, ⑩은 동작 줄이기 끝 그림.",
         "items": [board_live(), board_menu(), board_sheet(), board_confirm(), board_empty(), board_light(), board_wide(), board_130(), board_solve(), board_rm()],
         "notes": notes(BD_REF, BD_SPEC, BD_REVIEW, DIFF_BD)},
        {"id": "vj-wiki", "nav": "위키", "title": "위키 — 칩 고름은 라일락 + ✓, 카드 · 칩 · 종류 칸을 48dp로",
         "lede": "목록 · 문서 메뉴 · 새 문서 시트 · 삭제 확인. 칩 고름은 앱 라일락(면 · 글 · 테)에 ✓를 더했고, 칩 · 종류 칸은 32 · 40dp → 48dp, 카드 · 칩 테는 3 : 1로 올렸다. 기밀 서고 밀랍 봉인 · 검은 태양(⑨, 앱 자리는 서재)은 앱 셰이더 원본, ⑩은 동작 줄이기 끝 그림.",
         "items": [wiki_live(), doc_menu(), wiki_sheet(), wiki_confirm(), wiki_empty(), wiki_light(), wiki_wide(), wiki_130(), vault(), wiki_rm()],
         "notes": notes(WK_REF, WK_SPEC, WK_REVIEW, DIFF_WK) + RIB_GUARD + "<script>" + JS_CORE.replace("__MARKL__", json.dumps(_MARKL)) + "</script>"
                  + JS + "<script>" + JS_FX.replace("__SYNC__", json.dumps(ic("vj2_sync", 13, 1.6))).replace("__CLOUD__", json.dumps(ic("vj2_cloud", 13, 1.6))) + "</script>"},
    ]


SECTIONS = _sections()
