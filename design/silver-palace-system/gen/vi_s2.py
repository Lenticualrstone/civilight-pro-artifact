"""4판 변형 I 「활자와 괘선」 — 원고 · 추리 보드 · 위키. 클래스 접두사 vi-2-.

변형 I(5차 묶음 브리프 「앱 값」 + I 절 — 바꾸지 않음):
- 게임에서 되풀이되는 문법 가운데 글자와 선만 쓴다. 칠한 면 · 그림 장식을 걷고 위계를 글자 크기 · 굵기 · 자간과 괘선으로 만든다.
- 쓰는 것: 2단 머리(위 줄 자간 .08em 3단 글 + 아래 줄 세리프 제목) · 괘선(1dp hairline — 묶음 머리 위 · 알림 위아래 · 목록 묶음 사이)
  · 큰 가는 세리프 숫자(앱에 있는 셈만, 1단 글색) · ◆(묶음 머리 앞, 3단 글색) · 테만 있는 육각 알약(주 단추도 칠하지 않음 — 글 700) · 바늘 ✕.
- 쓰지 않는 것: 붓질 띠 · 금 테 · 남청 · 짙은 반투명 행 · 그림자 · I가 새로 더하는 큰 효과.
- 앱 효과는 앱 그대로 실제로 돌린다(USES_DM = True, 탐정 모션 시안 WebGL = 앱 core/effects AGSL 원본): 저장 물결(Moments.kt SAVE 900 · Editor.kt 589–636),
  연결 은 줄(LINK 900, done .7 = 630ms에 선 + 관계 시트 · NodesScreen.kt 194–201), 장 → 장 물결(LiquidNav.kt 24–28 PageWave 960 / 거꾸로 700),
  블록 순간 발광(Blocks.kt 93–100 · glow 16% → 0, 900 표준 — 셰이더 아님). 위키의 금 리본(CaseSolvedBand)은 사건 문서 보관 때만이라 이 그림들(인물 문서)에는 없다.
  내 보기는 id · grp를 vi2로 바꾸고 freeze를 이 모듈만 쓰게 묶어, 같은 페이지 다른 모듈의 멈춤 · 재생 호출이 건드리지 못한다.
- 색 = 앱 lilac-raven 테마 파일 값 그대로(core/data assets/themes/lilac-raven.theme.json): 바탕 #111111 / #f9f9f9 · 판 #191919 / #fcfcfc · 칸 면 #222222 / #f0f0f0
  · 글 #eeeeee · #b4b4b4 · meta #ADB0B7 / #202020 · #646464 · #6F727A · 테 #606060 / #bbbbbb · 가는 선 #3a3a3a / #d9d9d9.
  상태 색 앱 그대로: 체크 · 라디오 · 입력 포커스 · 보내기 · 지금 화자 · 고른 블록 · 고른 노드 = 보라, 칩 고름 = 라일락 subtle, ★ · 쓰는 중 점 · 인포박스 금 선 = 금, 링크 = link.
- 모듈 안에서 정한 값(보고에 적음): 테만 있는 주 단추의 테 = 1단 글색(#eeeeee / #202020, 1dp) + 글 700 — 앱 outline(#bbbbbb)은 밝게 #f9f9f9 위 1.8 : 1로
  누르는 것의 경계(3 : 1)에 못 미쳐 주 단추에 쓰지 않았다. 보조 단추 테 = 2단 글색(#b4b4b4 / #646464). 큰 숫자 글꼴 = 부품 판과 같게 Noto Serif KR 400 고정폭(실버니아는 라틴 표지에만).
- 「앱 지금」 = 같은 함수를 I 꺼짐으로 그린 것(구역마다 첫 장 옆). 두 장을 견주면 I가 바꾼 곳만 보인다.
- 움직임 = 앱 CvMotion(Components.kt 79–88: 150 · 300 · 450, 표준 · 강조 감속 · 강조 가속) + 새 하나: 괘선이 가운데에서 양쪽으로 그어짐 300 표준
  (시트 머리 · 괘선 알림 · 화면 들어올 때 묶음 머리). 시트 · 창 · 메뉴 길이는 앱이 정하지 않아(M3 기본) 「근사」.
"""
import re

from base import ic, phone, wide, IC
from v4_kit import art, ref_table
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_wiki as W           # 데이터만: PAGES · INFO · CATS · CAT_NAME · CAT_IC

PREFIX = "vi-2-"
USES_DM = True

_IC = {
    "vi2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "vi2_sync": '<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 5v4h-4M5 19v-4h4"/>',
    "vi2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vi2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vi2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "vi2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vi2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vi2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "vi2_send": '<path d="M4 20l17-8L4 4l2.5 8z" fill="currentColor" stroke="none"/>',
    "vi2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "vi2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "vi2_box": '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>',
    "vi2_dash": '<rect x="4" y="4" width="7" height="9" rx="1"/><rect x="13" y="4" width="7" height="5" rx="1"/><rect x="4" y="15" width="7" height="5" rx="1"/><rect x="13" y="11" width="7" height="9" rx="1"/>',
    "vi2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vi2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vi2_hub": '<circle cx="12" cy="12" r="2.5"/><circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="12" cy="20" r="2"/><path d="M6.6 7.3l3.6 3.1M17.4 7.3l-3.6 3.1M12 14.5V18"/>',
    "vi2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    "vi2_link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "vi2_linkoff": '<path d="M9.5 14.5l-1 1a3.5 3.5 0 0 1-5-5l3-3M14.5 9.5l1-1a3.5 3.5 0 0 1 5 5l-3 3M4 4l16 16"/>',
    "vi2_branch": '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>',
    "vi2_sup": '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>',
    "vi2_trash": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>',
    "vi2_open": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "vi2_file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "vi2_check": '<path d="M5 12l5 5 9-10"/>',
    "vi2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
    "vi2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "vi2_fold": '<path d="M6 15l6-6 6 6"/>',
    "vi2_drop": '<path d="M7 10l5 5 5-5"/>',
    "vi2_edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vi2_acct": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18c1.4-2.2 3.3-3 5.5-3s4.1.8 5.5 3"/>',
    "vi2_more": '<circle cx="12" cy="5.5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="12" cy="18.5" r="1.3"/>',
    "vi2_books": '<path d="M5 4v16M9 4v16"/><path d="M13 5l4-1 3 15-4 1z"/>',
}
for _k, _v in _IC.items():
    IC.setdefault(_k, _v)

# 대비(WCAG, 앱 테마 값으로 계산 — 검토 표에 씀)
# 먹 #111111 위: #eeeeee 16.0 · #b4b4b4 9.1 · meta #ADB0B7 8.6 · outline #606060 3.0 · hairline #3a3a3a 1.6 · 보라 #C4B8F4 10.6 · link #8FB2F2 8.8 · 금 #C2AE98 8.6 · 오류 #F2B8B5 11.0
# 판 #191919 위: #eeeeee 15.0 · #b4b4b4 8.5 · meta 8.0 · outline 2.8
# 밝게 #f9f9f9 위: #202020 15.4 · #646464 5.6 · meta #6F727A 4.6 · outline #bbbbbb 1.8 · hairline #d9d9d9 1.3 · 보라 #4B3AA6 8.0 · link #3A4A8C 8.0 · 금 #76685A 5.2 · 오류 #B3261E 6.2

CSS = r"""
/* ═════ 4판 변형 I 「활자와 괘선」 · 원고 · 추리 보드 · 위키 (vi_s2) ═════ */
.pf.v4.vi-2-pg .ph.dk{background:#111111!important}
.pf.v4.vi-2-pg .ph.lt{background:#f9f9f9!important}
.pf .v4-v.vi-2-v{--i-bg:#111111;--i-sf:#191919;--i-sc:#222222;--i-t1:#eeeeee;--i-t2:#b4b4b4;--i-t3:#ADB0B7;--i-ol:#606060;--i-hl:#3a3a3a;
  --i-pr:#eeeeee;--i-onpr:#111111;--i-ac:#C4B8F4;--i-onac:#1E1A36;--i-acc:#251F3D;--i-lk:#8FB2F2;--i-lkc:#283152;--i-sub:#BDB6CF;--i-subc:#24212E;
  --i-mk:#C2AE98;--i-ml:#A08F7C;--i-mc:#262319;--i-band:#eeeeee;--i-onband:#111111;--i-bandv:rgba(17,17,17,.68);--i-acband:#4B3AA6;--i-mkband:#76685A;
  --i-subband:#6E6491;--i-bandsel:#D7D5E4;--i-lkband:#3A4A8C;--i-glow:#8F72E6;--i-err:#F2B8B5;--i-press:rgba(238,238,238,.08);--i-dis:rgba(238,238,238,.38);
  --i-sh:0 2px 6px rgba(0,0,0,.5),0 1px 3px rgba(0,0,0,.35);--vf:var(--i-bg);
  --v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#ADB0B7;color:var(--i-t1);font-family:var(--fs);font-size:11px;line-height:1.45}
.pf .ph.lt .v4-v.vi-2-v,.v4-v.vi-2-v.lt{--i-bg:#f9f9f9;--i-sf:#fcfcfc;--i-sc:#f0f0f0;--i-t1:#202020;--i-t2:#646464;--i-t3:#6F727A;--i-ol:#bbbbbb;--i-hl:#d9d9d9;
  --i-pr:#202020;--i-onpr:#fcfcfc;--i-ac:#4B3AA6;--i-onac:#fcfcfc;--i-acc:#F1EEFB;--i-lk:#3A4A8C;--i-lkc:#ECEEF7;--i-sub:#6E6491;--i-subc:#EFECF6;
  --i-mk:#76685A;--i-ml:#A08F7C;--i-mc:#F4F1EA;--i-band:#202020;--i-onband:#fcfcfc;--i-bandv:rgba(252,252,252,.68);--i-acband:#C4B8F4;--i-mkband:#C2AE98;
  --i-subband:#BDB6CF;--i-bandsel:#3A3842;--i-lkband:#8FB2F2;--i-glow:#6C46C4;--i-err:#B3261E;--i-press:rgba(32,32,32,.06);--i-dis:rgba(32,32,32,.38);
  --i-sh:0 2px 6px rgba(0,0,0,.14),0 1px 3px rgba(0,0,0,.1);
  --v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6F727A}
.vi-2-v [hidden]{display:none!important}
:where(.vi-2-v) button{font:inherit;color:inherit;border:0;background:none;cursor:pointer;padding:0;margin:0}
.vi-2-pg.mv{border:0;background:none;border-radius:0;overflow:visible}
.vi-2-pg .rp{position:static;display:inline-block;margin-top:6px}
.pf.vi-2-pg .sbar{position:relative;z-index:6}

/* ── 괘선(이 변형의 뼈대) — 1dp 가는 선. data-rl이 붙은 것만 괘선으로 센다 ── */
.vi-2-rule{display:block;height:1px;background:var(--i-hl);border:0;margin:0;transform-origin:50% 50%}
@keyframes vi2-rule{from{transform:scaleX(0)}to{transform:none}}
.vi-2-v .vi-2-draw.op,.mv.go .vi-2-draw,.vi-2-v .op .vi-2-draw{animation:vi2-rule .3s cubic-bezier(.2,0,0,1) both}

/* ── ① 위 막대 — I: 면을 걷고 아래 괘선 한 줄 · 2단 머리 / 앱: surface 면 · 제목 아래 부제 ── */
.vi-2-top{position:absolute;left:0;right:0;top:24px;height:50px;display:flex;align-items:center;padding:0 3px;z-index:3;background:var(--i-bg);box-shadow:inset 0 -1px 0 var(--i-hl)}
.vi-2-top.flat{top:0}
.vi-2-top .ld,.vi-2-top .ib{width:38px;height:38px;display:grid;place-items:center;color:var(--i-t1);flex:none;border-radius:50%;cursor:pointer}
.vi-2-top .ib.mk{color:var(--i-mk)}.vi-2-top .ib.ac{color:var(--i-ac)}
.vi-2-top .tt{flex:1;min-width:0;padding:0 4px;display:flex;flex-direction:column;justify-content:center}
.vi-2-top .tt small{display:block;font:500 9.5px/1.25 var(--fsr);letter-spacing:.08em;color:var(--i-t3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:2px}
.vi-2-top .tt b{display:block;font:700 15.8px/1.25 var(--fsr);color:var(--i-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-top .tt i{display:block;font:400 9.5px/1.35 var(--fs);font-style:normal;color:var(--i-t2);white-space:nowrap}
.vi-2-top .sv{display:inline-flex;align-items:center;gap:3px;font:500 9px/1 var(--fs);color:var(--i-t2);flex:none;padding:0 6px;white-space:nowrap}
.vi-2-app .vi-2-top{background:var(--i-sf);box-shadow:none}
.vi-2-app .vi-2-top::before{content:"";position:absolute;left:0;right:0;top:-24px;height:24px;background:var(--i-sf)}
.vi-2-app .vi-2-top.flat::before{display:none}

/* ── ② 테만 있는 육각 알약 — 칠하지 않음. 안 면 = 놓인 자리의 바탕(--vf), 주 = 1단 글색 테 + 글 700, 보조 = 2단 글색 테 ── */
.vi-2-v .vi-2-hx{--b:var(--i-t2);--t:var(--i-t1);--k:11px;--w:600;display:inline-block;background:var(--b);padding:1px;flex:none;cursor:pointer;position:relative;
  clip-path:polygon(var(--k) 0,calc(100% - var(--k)) 0,100% 50%,calc(100% - var(--k)) 100%,var(--k) 100%,0 50%)}
.vi-2-hx>span{position:relative;display:flex;align-items:center;justify-content:center;gap:6px;height:36px;padding:0 24px;box-sizing:border-box;background:var(--vf);color:var(--t);
  font:var(--w) 11.5px/1 var(--fs);white-space:nowrap;letter-spacing:.01em;
  clip-path:polygon(calc(var(--k) - .5px) 0,calc(100% - var(--k) + .5px) 0,100% 50%,calc(100% - var(--k) + .5px) 100%,calc(var(--k) - .5px) 100%,0 50%)}
.vi-2-hx>span::before,.vi-2-hx>span::after{content:"";position:absolute;top:50%;width:3.5px;height:3.5px;margin-top:-1.75px;background:var(--b);transform:rotate(45deg)}
.vi-2-hx>span::before{left:calc(var(--k) + 1px)}.vi-2-hx>span::after{right:calc(var(--k) + 1px)}
.vi-2-v .vi-2-hx.pr{--b:var(--i-t1);--w:700}
.vi-2-v .vi-2-hx.dg{--b:var(--i-err);--t:var(--i-err);--w:600}
.vi-2-v .vi-2-hx.off{--b:var(--i-hl);--t:var(--i-dis);--w:400;pointer-events:none}
.vi-2-hx.off>span::before,.vi-2-hx.off>span::after{display:none}
.vi-2-hx:active>span,.vi-2-hx.prs>span{background:linear-gradient(var(--i-press),var(--i-press)),var(--vf)}
.vi-2-hx.fo{outline:2px solid var(--i-t1);outline-offset:2px}
.vi-2-hx.wd{display:block;width:100%}.vi-2-hx.wd>span{width:100%}
/* 글자 단추(앱 TextButton — I도 그대로) */
.vi-2-v .vi-2-tb{display:inline-flex;align-items:center;justify-content:center;min-height:38px;padding:0 9.5px;font:600 11px/1 var(--fs);color:var(--i-t1);border-radius:999px;cursor:pointer;white-space:nowrap}
.vi-2-tb.ac{color:var(--i-ac)}.vi-2-tb.dg{color:var(--i-err)}
.vi-2-tb:active{background:var(--i-press)}
/* 앱 단추(「앱 지금」 그림 · 앱 그대로 둔 자리): 채운 알약 40dp · 테 단추 */
.vi-2-v .vi-2-bt,.vi-2-v .vi-2-ob{position:relative;display:inline-flex;align-items:center;justify-content:center;gap:5px;height:31.6px;padding:0 19px;border-radius:999px;font:600 11px/1 var(--fs);white-space:nowrap;cursor:pointer;box-sizing:border-box}
.vi-2-v .vi-2-bt{background:var(--i-pr);color:var(--i-onpr)}
.vi-2-v .vi-2-ob{box-shadow:inset 0 0 0 1px var(--i-ol);color:var(--i-t1)}
.vi-2-bt.off{background:rgba(127,127,127,.18);color:var(--i-dis);pointer-events:none}
.vi-2-bt::after,.vi-2-ob::after{content:"";position:absolute;left:0;right:0;top:-3.2px;bottom:-3.2px}

/* ── ③ 떠 있는 단추 — I: 육각 테만(+), 안 면은 바탕(판 위 노드를 가리게) / 앱 CvFab 16dp · surface · hairline · 그림자 2dp ── */
.vi-2-fw{position:absolute;right:13px;bottom:13px;z-index:3}
.vi-2-fw .vi-2-hx{--b:var(--i-t1);--k:13px}
.vi-2-fw .vi-2-hx>span{height:42px;width:56px;padding:0}
.vi-2-fw .vi-2-hx>span::before,.vi-2-fw .vi-2-hx>span::after{display:none}
.vi-2-v .vi-2-fab{width:44px;height:44px;border-radius:12.6px;background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-hl),var(--i-sh);display:grid;place-items:center;color:var(--i-t1);cursor:pointer}

/* ── ④ 괘선 알림 — 위아래 괘선 + 가운데 마름모, 글 가운데. 면은 바탕색(뒤 글을 가리기만, 칠한 판 아님) ── */
.vi-2-rt{position:absolute;left:9.5px;right:9.5px;bottom:9.5px;z-index:6;display:flex;align-items:center;gap:6px;min-height:40px;padding:4px 3px 4px 13px;box-sizing:border-box;background:var(--i-bg)}
.vi-2-rt .rl{position:absolute;left:0;right:0;height:1px;background:var(--i-hl);transform-origin:50% 50%}   /* 앱 Hairline 1dp — 끝 흐림 없음 */
.vi-2-rt .rl.t{top:0}.vi-2-rt .rl.b{bottom:0}
.vi-2-rt .rl::after{content:"";position:absolute;left:50%;top:50%;width:4px;height:4px;margin:-2px 0 0 -2px;background:var(--i-t3);transform:rotate(45deg)}
.vi-2-rt.ac .rl::after{background:var(--i-ac)}
.vi-2-rt b{flex:1;min-width:0;font:400 11px/1.4 var(--fs);color:var(--i-t1);text-align:center;padding:0 6px}
.vi-2-rt.top{bottom:auto;top:9.5px}
.vi-2-snk{position:absolute;left:9.5px;right:9.5px;bottom:9.5px;z-index:6;display:flex;align-items:center;gap:6px;min-height:38px;padding:3px 3px 3px 13px;box-sizing:border-box;background:var(--i-sf);border-radius:6px;box-shadow:inset 0 0 0 1px var(--i-hl),var(--i-sh)}
.vi-2-snk b{flex:1;font:400 11px/1.4 var(--fs)}
/* 앱 연결 안내(LinkBanner) */
.vi-2-lbx{position:absolute;left:9.5px;right:9.5px;top:9.5px;z-index:3;display:flex;align-items:center;padding:0 3px 0 11px;min-height:40px;border-radius:9.5px;background:var(--i-sc);box-shadow:inset 0 0 0 1px var(--i-ac);font-size:11px;line-height:1.45}
.vi-2-lbx span{flex:1}

/* ── ⑤ 메뉴 — I: 앱 면(surfaceContainer) 그대로 + 그림자 대신 1dp outline 테 · 모서리 0 / 앱 M3: surfaceContainer · 4dp · 그림자 3dp ── */
.vi-2-menu{position:absolute;z-index:6;min-width:150px;padding:4px 0;background:var(--i-sc);box-shadow:inset 0 0 0 1px var(--i-ol);transform-origin:50% 0}
.vi-2-menu.upw{transform-origin:50% 100%}
.vi-2-app .vi-2-menu{background:var(--i-sc);border-radius:3px;box-shadow:var(--i-sh)}
.vi-2-menu.sf{background:var(--i-sf)}
.vi-2-mi{display:flex;align-items:center;gap:9.5px;height:38px;padding:0 13px 0 9.5px;font:400 11px/1 var(--fs);color:var(--i-t1);cursor:pointer;white-space:nowrap}
.vi-2-mi .ico{width:19px;display:grid;place-items:center;color:var(--i-t2);flex:none}
.vi-2-mi .tx{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis}
.vi-2-mi .ck{width:19px;display:grid;place-items:center;color:var(--i-ac);flex:none}
.vi-2-mi:active,.vi-2-mi.prs{background:var(--i-press)}
.vi-2-mi.off{opacity:.38;pointer-events:none}
.vi-2-mi.dg,.vi-2-mi.dg .ico{color:var(--i-err)}
.vi-2-menu hr{border:0;height:1px;background:var(--i-hl);margin:4px 0}
/* ◆ 묶음 머리 — 3단 글 · 자간 .08em. 앱: SectionLabel(이름만) */
.vi-2-gh{display:flex;align-items:center;gap:7px;font:600 11px/1.2 var(--fs);letter-spacing:.08em;color:var(--i-t2);padding:9px 13px 5px}   /* 앱 SectionLabel labelLarge 14sp 600 · 2단 글(Components.kt 237–243) */
.vi-2-gh::before{content:"";width:5px;height:5px;background:var(--i-t3);transform:rotate(45deg);flex:none}
.vi-2-app .vi-2-gh{letter-spacing:0;font-weight:600;color:var(--i-t2)}
.vi-2-app .vi-2-gh::before{display:none}
.vi-2-gh.rl{border-top:1px solid var(--i-hl);margin-top:4px;padding-top:10px}
.vi-2-app .vi-2-gh.rl{border-top:0;margin-top:0}

/* ── ⑥ 시트 — I: surface(칸 면 쓰는 자리) · 모서리 0 · 위 1dp 테 · 제목 밑 괘선이 가운데에서 그어짐 / 앱 M3 28dp ── */
.vi-2-sheet{--vf:var(--i-sf);position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--i-sf);box-shadow:inset 0 1px 0 var(--i-ol);padding:0 0 13px;box-sizing:border-box}
.vi-2-sheet .hdl{display:block;width:25px;height:3px;border-radius:2px;background:var(--i-t2);opacity:.4;margin:11px auto 10px}
.vi-2-st{font:700 15.8px/1.3 var(--fsr);color:var(--i-t1);padding:0 16px}
.vi-2-sheet .vi-2-rule.hd{margin:9px 16px 0}
.vi-2-app .vi-2-sheet{border-radius:22px 22px 0 0;box-shadow:none}
/* I 육각은 앱 단추보다 6px 높아 폰 아래 둥근 모서리에 걸린다 — 시트 아래 여백을 I에서만 19px(≈24dp 제스처 자리)로 */
.vi-2-v:not(.vi-2-app) .vi-2-sheet{padding-bottom:19px}
.vi-2-app .vi-2-sheet .hdl{margin:13px auto}
.vi-2-sq{font-size:9.5px;line-height:1.5;color:var(--i-t2);padding:6px 16px 0}
.vi-2-pad{padding:0 16px}
/* 확인 창 — 제목 밑 괘선 */
/* 확인 창 — I: 앱 면(AlertDialog = surfaceContainerHigh → 테마에서 surfaceContainer, Theme.kt 129) 그대로 + 1dp outline 테 · 모서리 0 · 그림자 없음 */
.vi-2-dlg{--vf:var(--i-sc);position:absolute;left:24px;right:24px;top:50%;z-index:6;transform:translateY(-50%);background:var(--i-sc);box-shadow:inset 0 0 0 1px var(--i-ol);padding:18px 16px 12px;box-sizing:border-box}
.vi-2-dlg h4{margin:0;font:700 16.6px/1.3 var(--fsr);color:var(--i-t1);word-break:keep-all}
.vi-2-dlg .vi-2-rule{margin:11px 0 0}
.vi-2-dlg p{margin:10px 0 0;font-size:11px;line-height:1.6;color:var(--i-t2);white-space:pre-line}
.vi-2-dlg .acts{display:flex;justify-content:flex-end;align-items:center;gap:8px;margin-top:16px}
.vi-2-v .v4-dim{z-index:4}

/* ── 줄 · 찾기 · 빈 상태 ── */
.vi-2-sf{display:flex;align-items:center;gap:9px;height:44px;padding:0 13px;border-radius:999px;background:var(--i-sc);color:var(--i-t2);font-size:12.6px;box-sizing:border-box}
.vi-2-sf .ic{flex:none;color:var(--i-t2)}
.vi-2-cur{display:inline-block;width:1px;height:14px;background:var(--i-t1);margin-left:1px;vertical-align:-2px}
.vi-2-lr{display:flex;align-items:center;gap:11px;min-height:44px;padding:8px 16px;box-sizing:border-box;cursor:pointer}
.vi-2-lr:active{background:var(--i-press)}
.vi-2-lr>.ic{color:var(--i-t2);flex:none}
.vi-2-lr .tx{flex:1;min-width:0}
.vi-2-lr .tx b{display:block;font:600 12.6px/1.35 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-lr .tx i{display:block;font-style:normal;font-size:10px;line-height:1.5;color:var(--i-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-empty{display:flex;flex-direction:column;align-items:center;gap:6px;padding:0 25px;text-align:center}
.vi-2-empty>b{font:700 15.8px/1.35 var(--fsr);color:var(--i-t1)}
.vi-2-empty>.vi-2-rule{width:40px;margin:4px 0 3px;background:var(--i-ol)}
.vi-2-empty>p{margin:0;font-size:11px;line-height:1.6;color:var(--i-t2)}
.vi-2-empty>.act{margin-top:8px}
/* 큰 가는 숫자(앱에 있는 셈만) */
.vi-2-num{flex:none;display:flex;flex-direction:column;align-items:flex-end;min-width:28px;line-height:1;padding-left:6px}
.vi-2-num b{display:block;font:400 24px/1 var(--fsr);font-variant-numeric:lining-nums tabular-nums;color:var(--i-t1);letter-spacing:.01em}
.vi-2-num small{display:block;font-size:9px;letter-spacing:.08em;color:var(--i-t3);margin-top:3px}

/* ── 움직임 = 앱 CvMotion (+ 괘선 그어짐) ── */
@keyframes vi2-fade{from{opacity:0}to{opacity:1}}
@keyframes vi2-sheet{from{transform:translateY(100%)}to{transform:none}}
@keyframes vi2-sheetout{from{transform:none}to{transform:translateY(100%)}}
@keyframes vi2-dlg{from{opacity:0;transform:translateY(-50%) scale(.96)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vi2-out{from{opacity:1}to{opacity:0}}
@keyframes vi2-menu{from{opacity:0;transform:scaleY(.92)}to{opacity:1;transform:none}}
.vi-2-v .vi-2-up,.mv.go .vi-2-upmv{animation:vi2-sheet .45s cubic-bezier(.05,.7,.1,1) both}
.vi-2-v .vi-2-down{animation:vi2-sheetout .3s cubic-bezier(.3,0,.8,.15) both}
.vi-2-v .vi-2-dimin,.mv.go .vi-2-dimmv{animation:vi2-fade .2s linear both}
.vi-2-v .vi-2-menu.op{animation:vi2-menu .15s cubic-bezier(.2,0,0,1) both}
.vi-2-v .vi-2-dlg.op,.mv.go .vi-2-dlgmv{animation:vi2-dlg .3s cubic-bezier(.05,.7,.1,1) both}
.vi-2-v .vi-2-dlg.cl{animation:vi2-out .15s cubic-bezier(.3,0,.8,.15) both}
.vi-2-v .vi-2-rt.op,.mv.go .vi-2-rtmv{animation:vi2-fade .15s linear both}
.vi-2-v .vi-2-rt.op .rl,.mv.go .vi-2-rtmv .rl{animation:vi2-rule .3s cubic-bezier(.2,0,0,1) both}
.vi-2-v .vi-2-rt.op>b,.vi-2-v .vi-2-rt.op>button,.mv.go .vi-2-rtmv>b,.mv.go .vi-2-rtmv>button{animation:vi2-fade .15s linear .15s both}
.mv.go .vi-2-up .vi-2-draw,.vi-2-v .vi-2-up .vi-2-draw,.mv.go .vi-2-upmv .vi-2-draw{animation:vi2-rule .3s cubic-bezier(.2,0,0,1) .15s both}
body.rm .vi-2-v .vi-2-up,body.rm .mv.go .vi-2-upmv,body.rm .vi-2-v .vi-2-menu.op,body.rm .vi-2-v .vi-2-dlg.op,body.rm .mv.go .vi-2-dlgmv,body.rm .vi-2-v .vi-2-rt.op,body.rm .mv.go .vi-2-rtmv{animation:vi2-fade .15s linear both!important}
body.rm .vi-2-v .vi-2-down,body.rm .vi-2-v .vi-2-dlg.cl,body.rm .vi-2-v .vi-2-rt .rl,body.rm .mv.go .vi-2-rtmv .rl,body.rm .vi-2-v .vi-2-rt>b,body.rm .vi-2-v .vi-2-rt>button,body.rm .vi-2-v .vi-2-draw,body.rm .mv.go .vi-2-draw{animation:none!important}
@media (prefers-reduced-motion:reduce){
 .vi-2-v .vi-2-up,.mv.go .vi-2-upmv,.vi-2-v .vi-2-menu.op,.vi-2-v .vi-2-dlg.op,.mv.go .vi-2-dlgmv,.vi-2-v .vi-2-rt.op,.mv.go .vi-2-rtmv{animation:vi2-fade .15s linear both!important}
 .vi-2-v .vi-2-down,.vi-2-v .vi-2-dlg.cl,.vi-2-v .vi-2-rt .rl,.mv.go .vi-2-rtmv .rl,.vi-2-v .vi-2-draw,.mv.go .vi-2-draw{animation:none!important}}

/* ═════ 원고 — 블록 본문은 앱 그대로(장식 없음) ═════ */
.vi-2-bd{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,0px);display:flex;flex-direction:column;justify-content:flex-end;gap:6px;padding:0 13px 9.5px;overflow:hidden}
.vi-2-b{position:relative;flex:none;padding:3px;border-radius:9.5px;transition:transform .15s cubic-bezier(.2,0,0,1),box-shadow .15s cubic-bezier(.2,0,0,1)}
.vi-2-b.on{box-shadow:inset 0 0 0 1.2px var(--i-ac)}
/* 들림 — I: 그림자 대신 1dp 1단 글색 테 + 바탕 면 / 앱: 그림자 8dp */
.vi-2-b.lift{z-index:4;background:var(--i-bg);transform:scale(1.01);box-shadow:inset 0 0 0 1px var(--i-t1)}
.vi-2-app .vi-2-b.lift{box-shadow:0 5px 10px rgba(0,0,0,.45),0 2px 4px rgba(0,0,0,.3)}
.vi-2-b.drag{cursor:grabbing;transition:none}
.vi-2-b.gone{display:none}
.vi-2-dl{display:flex;gap:8px;align-items:flex-start}
.vi-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:inset 0 0 0 1px var(--i-hl);background:var(--i-sc);display:grid;place-items:center;font:600 11.8px var(--fsr);color:var(--i-t1)}
.vi-2-av svg.art{display:block;width:100%;height:100%}
.vi-2-dl .cl{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.vi-2-nm{font:600 11px/1.35 var(--fs);color:var(--i-t1)}
.vi-2-nm.no{color:var(--i-t2)}
.vi-2-tx{font-size:12.6px;line-height:19.7px;color:var(--i-t1)}
.vi-2-dri{border:1.2px dashed var(--i-ol);border-radius:11px;padding:8px 11px;font-size:11px;line-height:16.6px;color:var(--i-t2)}
.vi-2-sci{background:var(--i-band);color:var(--i-onband);padding:9.5px 11px;font:600 12.6px/19px var(--fsr)}
.vi-2-lk{color:var(--i-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vi-2-sci .vi-2-lk{color:var(--i-lkband)}
/* 입력 묶음 — 자리 · 순서 앱 그대로(Composer.kt). I: 위 괘선 · 고르기 = 괘선 틀 글자 탭(부품 판 .vi-p-kind · 고른 것 = 700 + 밑줄 1.6dp) · 입력칸만 칸 면 */
.vi-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--i-bg);box-shadow:inset 0 1px 0 var(--i-hl);padding:2px 9.5px 9.5px;display:flex;flex-direction:column;gap:4px}
.vi-2-app .vi-2-cp{background:var(--i-sf);padding-top:6px;gap:6px}
.vi-2-ctx{display:flex;align-items:center;gap:6px;min-height:38px;padding-left:4px;font:600 11px/1.3 var(--fs);color:var(--i-t1);box-shadow:inset 0 -1px 0 var(--i-hl)}
.vi-2-ctx .ic{color:var(--i-t2);flex:none}
.vi-2-ctx b{flex:1;min-width:0;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-app .vi-2-ctx{padding-left:9.5px;border-radius:6px;background:var(--i-sc);box-shadow:none}
/* I 입력 묶음 · 종류 칸 = 부품 판(vi_parts .vi-p-kind)과 같게: 홈 면을 걷고 바깥 1dp 괘선 틀 + 고른 칸 = 글 700 + 아래 1.6dp 밑줄 */
.vi-2-seg{display:flex;gap:0;width:171px;box-shadow:inset 0 0 0 1px var(--i-hl)}
.vi-2-seg span{position:relative;flex:1;height:33.2px;display:grid;place-items:center;font:400 11px/1 var(--fs);color:var(--i-t2);cursor:pointer}
.vi-2-seg span::after{content:"";position:absolute;left:50%;bottom:3px;width:0;height:1.6px;background:var(--i-t1);transform:translateX(-50%);transition:width .15s cubic-bezier(.2,0,0,1)}
.vi-2-seg span.on{color:var(--i-t1);font-weight:700}
.vi-2-seg span.on::after{width:calc(100% - 9px)}
.vi-2-app .vi-2-seg{gap:2px;padding:2.4px;border-radius:999px;background:var(--i-sc);box-sizing:border-box;box-shadow:none}
.vi-2-app .vi-2-seg span{height:28px;border-radius:999px;font-weight:500}
.vi-2-app .vi-2-seg span::after{display:none}
.vi-2-app .vi-2-seg span.on{background:var(--i-sf);font-weight:600;box-shadow:inset 0 0 0 1px var(--i-hl),0 1px 2px rgba(0,0,0,.3)}
.vi-2-ir{display:flex;align-items:flex-end}
.vi-2-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) 60ms}
.vi-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.vi-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.6px var(--i-ac)}
.vi-2-who .vi-2-av{width:31.6px;height:31.6px;box-shadow:none}
.vi-2-att{width:34px;height:34px;margin:2px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1px var(--i-t2);color:var(--i-t1);opacity:0;transform:scale(.6)}
.vi-2-cp[data-m=dr] .vi-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.vi-2-cp[data-m=dr] .vi-2-att{opacity:1;transform:none}
.vi-2-cp[data-m=sc] .vi-2-slot{width:0}
.vi-2-cp[data-m=sc] .vi-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
.vi-2-fd{flex:1;min-width:0;min-height:38px;display:flex;align-items:center;padding:6px 12.6px;box-sizing:border-box;border-radius:19px;background:var(--i-sc);
  font-size:12.6px;line-height:1.5;color:var(--i-t1);cursor:text;transition:border-radius .24s cubic-bezier(.2,0,0,1)}
.vi-2-fd .pt{color:var(--i-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-cp[data-m=dr] .vi-2-fd{background:transparent;border:1.2px dashed var(--i-t2);border-radius:11px}
.vi-2-cp[data-m=sc] .vi-2-fd{border-radius:0;font-family:var(--fsr);font-weight:600}
.vi-2-app .vi-2-fd{background:var(--i-bg);box-shadow:inset 0 0 0 1px var(--i-ol)}
.vi-2-app .vi-2-cp[data-m=dr] .vi-2-fd{box-shadow:none;border-color:var(--i-ol)}
.vi-2-app .vi-2-cp[data-m=sc] .vi-2-fd{box-shadow:inset 0 0 0 1.2px var(--i-t1)}
.vi-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:var(--i-sc);color:var(--i-t2)}
.vi-2-send.go{background:var(--i-ac);color:var(--i-onac);cursor:pointer}
.vi-2-menu .vi-2-av{width:22px;height:22px}
/* 장 목록 — 줄 사이 괘선(앱 Hairline 그대로) · I: 제목 세리프 · 블록 수 = 큰 가는 숫자 */
.vi-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding-top:3px}
.vi-2-ch{display:flex;align-items:center;min-height:50.5px;padding:8px 3px 8px 13px;box-sizing:border-box;cursor:pointer;box-shadow:inset 0 -1px 0 var(--i-hl)}
.vi-2-ch:active{background:var(--i-press)}
.vi-2-ch .tx{flex:1;min-width:0}
.vi-2-ch .tx b{display:block;font:600 13.4px/1.4 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-ch .tx i{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-style:normal;font-size:11px;line-height:1.5;color:var(--i-t2)}
.vi-2-ch .tx i.mt{color:var(--i-t3)}
.vi-2-ch .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--i-t1);cursor:pointer;border-radius:50%}
.vi-2-ch .mo:active{background:var(--i-press)}
.vi-2-ch.gone{display:none}

/* ═════ 펼친 화면 — 프로젝트 패널(앱 그대로: 반대 색 띠 · 지금 = 보라 막대 3dp + bandSelection) ═════ */
.vi-2-pp{position:absolute;left:0;top:0;bottom:0;width:213px;padding:12px 0 6px;display:flex;flex-direction:column;box-sizing:border-box;z-index:3;background:var(--i-band);color:var(--i-onband)}
.vi-2-pp .hd{padding:6px 12px 11px 18px}
.vi-2-pp .hd b{display:block;font:700 15.2px/1.3 var(--fsr)}
.vi-2-pp .hd i{display:block;width:37px;height:1px;background:var(--i-mkband);margin-top:6px}
.vi-2-pp .sq{display:flex;gap:6px;padding:0 12px 9px}
.vi-2-pp .sq span{flex:1;height:31.6px;display:grid;place-items:center;border-radius:9px;color:var(--i-onband);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--i-onband) 16%,transparent)}
.vi-2-pp .sq span.on{color:var(--i-mkband)}
.vi-2-pp .fd{display:flex;align-items:center;gap:8px;height:39.5px;margin:0 12px 8px;padding:0 11px;border-radius:11px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--i-onband) 22%,transparent);font-size:12.2px;color:var(--i-bandv)}
.vi-2-pp .fd .ic{color:var(--i-subband)}
.vi-2-pi{position:relative;display:flex;align-items:center;gap:11px;min-height:38px;margin:1px 8px;padding:0 11px;border-radius:9px;font:600 12.2px/1.2 var(--fs);cursor:pointer}
.vi-2-pi .ic{color:var(--i-subband);flex:none}
.vi-2-pi.cur{background:var(--i-bandsel);font-weight:700}
.vi-2-pi.cur::before{content:"";position:absolute;left:0;top:7.6px;bottom:7.6px;width:2.4px;border-radius:2px;background:var(--i-acband)}
.vi-2-pi.cur .ic{color:var(--i-acband)}
.vi-2-pi .t{margin-left:auto;font:600 9.5px var(--fs);color:var(--i-bandv)}
.vi-2-pl{font:500 9.5px var(--fs);color:var(--i-subband);padding:11px 18px 3px}
.vi-2-pd{display:flex;align-items:center;min-height:31.6px;padding:0 12px 0 18px;font-size:11px;color:var(--i-bandv);cursor:pointer}
.vi-2-pd.cur{color:var(--i-onband)}
.vi-2-pd em{font:600 9.5px var(--fsr);font-style:normal;color:var(--i-mkband);width:20.5px;flex:none}
.vi-2-pd span.tl{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-pd .w{margin-left:6px;width:9.5px;height:9.5px;border-radius:50%;border:1.2px solid var(--i-mkband);box-sizing:border-box;flex:none;background:var(--i-glow);background-clip:content-box;padding:1.2px}
.vi-2-pp .sc2{flex:1;min-height:0;overflow:hidden;margin-top:4px}
.vi-2-pp .ft{margin-top:auto}
.vi-2-ed{position:absolute;left:213px;right:0;top:0;bottom:0;background:var(--i-bg)}
"""

# ───────── 모드: I 켬 / 앱 지금 ─────────
_MODE = {"i": True}


def I():
    return _MODE["i"]


def appnow(fn, *a, **k):
    """같은 함수를 I 꺼짐(지금 앱)으로 그린다 — 비교용."""
    _MODE["i"] = False
    try:
        return fn(*a, **k)
    finally:
        _MODE["i"] = True


PROJECT = "은빛 궁전의 밤"
INK = "--bg:#111111;--prim:#111111;--shc:#111111"      # 앱 LiqOverlay: 잉크 · 그림자는 먹, 바탕만 테마(어둡게)
INK_LT = "--bg:#f9f9f9;--prim:#111111;--shc:#111111"   # 밝게 → 셰이더 밝은 렌더링(앱 dark = 위 막대 밝기 < .5)
SAVE = {"저장됨": "vi2_cloud", "저장 중": "vi2_sync"}


def save_html(state="저장됨"):
    return f'<span class="sv">{ic(SAVE[state], 13, 1.6)}{state}</span>'


def tbar(title, sub="", lead="menu", right=(), save=None, style="", flat=False):
    """위 막대. I: 2단 머리 — 위 줄 = 앱 부제(편집기 「원고」 · 위키 「위키 · 인물」) 또는 루트 화면이면 프로젝트 이름(앱 패널 머리에 있는 글).
    앱: CvTopBar(Components.kt 121–145) — 제목이 위, 부제는 아래 작은 고딕, 루트는 한 줄."""
    ld = f'<span class="ld">{ic(lead, 19, 1.6)}</span>' if lead else '<span style="width:9.5px"></span>'
    if I():
        tt = f'<small>{sub or PROJECT}</small><b>{title}</b>'
    else:
        tt = f'<b>{title}</b>' + (f'<i>{sub}</i>' if sub else "")
    sv = save_html(save) if save else ""
    rt = ""
    for r in right:
        r = tuple(r) if isinstance(r, tuple) else (r,)
        name, cls, attrs = r[0], (r[1] if len(r) > 1 else ""), (r[2] if len(r) > 2 else "")
        rt += f'<span class="ib{(" " + cls) if cls else ""}" {attrs}>{ic(name, 19, 1.6)}</span>'
    st = f' style="{style}"' if style else ""
    rl = ' data-rl="i"' if I() else ""
    return f'<div class="vi-2-top{" flat" if flat else ""}"{st}{rl}>{ld}<span class="tt">{tt}</span>{sv}{rt}</div>'


def hx(label, kind="", attrs="", cls="", icon=None):
    """테만 있는 육각 알약(I). kind: pr(주 — 1단 글 테 · 700) · ""(보조 — 2단 글 테) · dg(위험 — 오류 색 테 · 700) · off."""
    i = ic(icon, 15, 1.6) if icon else ""
    c = " ".join(x for x in ("vi-2-hx", kind, cls) if x)
    return f'<button class="{c}" {attrs}><span>{i}{label}</span></button>'


def btn(label, kind="pr", app="bt", attrs="", cls="", icon=None):
    """단추 하나 — I면 육각(kind), 앱이면 그 자리 앱 모양(app: bt 채운 · ob 테 · tb 글자 · tbdg 오류 글자)."""
    if I():
        return hx(label, kind, attrs, cls, icon)
    i = ic(icon, 15, 1.6) if icon else ""
    if app.startswith("tb"):
        return f'<button class="vi-2-tb{" dg" if app == "tbdg" else ""}{(" " + cls) if cls else ""}" {attrs}>{label}</button>'
    off = " off" if kind == "off" else ""
    return f'<button class="vi-2-{app}{off}{(" " + cls) if cls else ""}" {attrs}>{i}{label}</button>'


def fab(label="새 문서", attrs="", cls=""):
    """떠 있는 단추 — 앱 CvFab(+만 보이고 이름은 읽어 주기, Components.kt 160–176). I: 육각 테만."""
    i = ic("plus", 21, 1.7)
    if I():
        inner = f'<button class="vi-2-hx" aria-label="{label}" {attrs}><span>{i}</span></button>'
    else:
        inner = f'<button class="vi-2-fab" aria-label="{label}" {attrs}>{i}</button>'
    return f'<span class="vi-2-fw{(" " + cls) if cls else ""}">{inner}</span>'


def notice(text, action=None, style="", hidden=False, cls=""):
    """스낵바 자리 — I 괘선 알림(위아래 괘선 2 + 마름모). 되돌리기 = 앱 글자 단추(보라) 앱 자리."""
    st = f' style="{style}"' if style else ""
    h = " hidden" if hidden else ""
    ac = f'<button class="vi-2-tb ac" data-undo>{action}</button>' if action else ""
    if I():
        return (f'<div class="vi-2-rt{(" " + cls) if cls else ""}"{st}{h}><i class="rl t" data-rl="i"></i><i class="rl b" data-rl="i"></i>'
                f'<b>{text}</b>{ac}</div>')
    return f'<div class="vi-2-snk{(" " + cls) if cls else ""}"{st}{h}><b>{text}</b>{ac}</div>'


def fig(body, dark=True, cls="", label="", sub=""):
    now = "" if I() else " vi-2-now"
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vi-2-pg{now}{(' ' + cls) if cls else ''}", label=label, sub=sub)


def wfig(body, label, sub, h=460, dark=True, cls="", w=640):
    return wide(body, "ink", dark, label=label, sub=sub, h=h, w=w).replace(
        'class="pf wide"', f'class="pf wide v4 v4g-ink vi-2-pg{(" " + cls) if cls else ""}"', 1)


def wrap(inner, cls=""):
    app = "" if I() else " vi-2-app"
    return f'<div class="v4-v v4-s vi-2-v{app}{(" " + cls) if cls else ""}">{inner}</div>'


def mi(label, icon, cls="", attrs="", end=""):
    return (f'<div class="vi-2-mi{(" " + cls) if cls else ""}" {attrs}><span class="ico">{ic(icon, 17, 1.6)}</span>'
            f'<span class="tx">{label}</span>{end}</div>')


def gh(text, ruled=False):
    """묶음 머리. I: ◆ + 3단 글 자간 .08em(+ 위 괘선). 앱: SectionLabel 이름만."""
    rl = " rl" if ruled else ""
    d = ' data-rl="i"' if (ruled and I()) else ""
    return f'<div class="vi-2-gh{rl}"{d}>{text}</div>'


def lrow(title, sub="", icon=None, attrs="", lead=""):
    ico = lead or (ic(icon, 19, 1.6) if icon else "")
    sb = f"<i>{sub}</i>" if sub else ""
    return f'<div class="vi-2-lr" {attrs}>{ico}<span class="tx"><b>{title}</b>{sb}</span></div>'


def rule(cls="", draw=False):
    return f'<i class="vi-2-rule{(" " + cls) if cls else ""}{" vi-2-draw" if draw else ""}" data-rl="i"></i>'


def sheet_title(text):
    """시트 제목 — I: 세리프 제목 + 밑 괘선(가운데에서 그어짐 300 표준). 앱: 제목만."""
    return f'<div class="vi-2-st">{text}</div>' + (rule("hd", draw=True) if I() else "")


def dlg(title, body, ok="삭제", hidden=False, cls="", kind="dg"):
    """확인 창 — I: 앱 면(칸 면) + 1dp 테 · 제목 밑 괘선 · 취소(보조 육각) / 확인(위험 육각), 자리는 앱 그대로 오른쪽 아래."""
    h = " hidden" if hidden else ""
    return (f'<div class="vi-2-dlg{(" " + cls) if cls else ""}"{h} role="dialog"><h4>{title}</h4>{rule()}<p data-pv>{body}</p><div class="acts">'
            + hx("취소", attrs='data-a="no"') + hx(ok, kind, attrs='data-a="yes"') + '</div></div>')


def empty_(title, body, action=""):
    a = f'<div class="act">{action}</div>' if action else ""
    r = rule(draw=True) if I() else ""
    return f'<div class="vi-2-empty"><b>{title}</b>{r}<p>{body}</p>{a}</div>'


def sfield(ph, on=False, val=None, style=""):
    st = f' style="{style}"' if style else ""
    body = f'<span>{val}<span class="vi-2-cur"></span></span>' if val else f"<span>{ph}</span>"
    return f'<div class="vi-2-sf"{st}>{ic("search", 18, 1.6)}{body}</div>'


def numc(n, cap=""):
    return f'<span class="vi-2-num"><b>{n}</b>{f"<small>{cap}</small>" if cap else ""}</span>'


def replay():
    return '<button class="rp" type="button">다시 보기</button>'


def table(rows):
    return ref_table(rows, head=("항목", "I", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


def spec_table(rows):
    return ref_table(rows, head=("부품", "크기(dp · sp → 300 틀 px)", "색 · 선 · 모서리", "움직임(ms · 이징) · 상태"))


def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과(잰 값)", "비고"))


def notes(ref, sp, rv, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — I · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(ref)
            + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(sp)
            + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함(브라우저에서 잰 값)</h3>' + review_table(rv) + extra)


def panel(cur_dest="원고", cur_ch=None, cur_doc=None, scroll=0):
    """프로젝트 패널 — 앱 ProjectPanel.kt 그대로(I도 바꾸지 않음): 반대 색 띠 · 지금 = 보라 막대 + bandSelection · 장 번호 금."""
    def item(icon, label, end=""):
        c = " cur" if label == cur_dest else ""
        return f'<div class="vi-2-pi{c}">{ic(icon, 17, 1.6)}<span>{label}</span>{end}</div>'
    chs = "".join(f'<div class="vi-2-pd{" cur" if i == cur_ch else ""}" data-ch="{i}"><em>{i + 1}</em><span class="tl">{t}</span>'
                  f'{"<span class=w aria-label=\"쓰는 중\"></span>" if i == 1 else ""}</div>'
                  for i, (t, _) in enumerate(M.CHAPTERS))
    docs = "".join(f'<div class="vi-2-pd{" cur" if t == cur_doc else ""}"><span class="tl">{t}</span></div>'
                   for t in ("에드먼드 그레이", "은 식기 도난", "실버리움", "식기장", "마거릿 인"))
    return (f'<div class="vi-2-pp"><div class="hd"><b>{PROJECT}</b><i></i></div>'
            f'<div class="sq"><span>{ic("vi2_books", 16, 1.6)}</span><span>{ic("set", 16, 1.6)}</span><span class="on">{ic("vi2_starf", 15, 1.2)}</span></div>'
            f'<div class="fd">{ic("search", 16, 1.6)}<span>이 프로젝트 검색</span></div>'
            + item("vi2_dash", "개요") + item("vi2_note", "원고") + item("vi2_hub", "추리 보드") + item("wiki", "위키")
            + item("vi2_staro", "즐겨찾기", '<span class="t">2</span>')
            + f'<div class="sc2"><div style="margin-top:-{scroll}px"><div class="vi-2-pl">장</div>{chs}<div class="vi-2-pl">최근 위키 문서</div>{docs}</div></div>'
            + f'<div class="ft">{item("vi2_tune", "앱 설정")}</div></div>')


# ═════════════════════ 원고 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="vi-2-av"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="vi-2-lk">\1</span>', t)


def block(b, cls=""):
    """블록 = 앱 그대로(scenario Blocks.kt 174–199): 대사 = 초상 36dp · 이름 · 글(역할 없음) / 지침 = 점선 14dp / 장면 = 반대 색 띠. I도 손대지 않는다."""
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="vi-2-dl">{av(who)}<div class="cl"><span class="vi-2-nm">{who}</span>'
                 f'<div class="vi-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="vi-2-dri">{linked(text)}</div>'
    else:
        inner = f'<div class="vi-2-sci">{linked(text)}</div>'
    return f'<div class="vi-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def body_blocks(cb, sel=None, style="", top=74, only=None, blocks=None):
    out = [block(b, "on" if b[0] == sel else "") for b in (blocks or BLOCKS) if not only or b[0] in only]
    return f'<div class="vi-2-bd" style="--cb:{cb}px;top:{top}px;{style}">{"".join(out)}</div>'


def ed_head(title="사라진 은 식기", save="저장됨", style="", flat=False):
    return tbar(title, sub="원고", lead="back", save=save, style=style, flat=flat)


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, focus=False):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="vi-2-ctx">{ic("pen" if k == "edit" else "vi2_ins", 15, 1.6)}<b>{label}</b><button class="vi-2-tb">{act}</button></div>'
    seg = "".join(f'<span class="{"on" if m == mode else ""}" data-m="{m}" role="tab">{n}</span>' for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = (f'<span>{text}<span class="vi-2-cur"></span></span>' if text
          else (f'<span class="pt">{ph}</span>' if not focus else f'<span class="vi-2-cur"></span><span class="pt">{ph}</span>'))
    send = "vi-2-send go" if text else "vi-2-send"
    rl = ' data-rl="a"'   # 위 hairline은 앱에도 있음(Composer.kt) — 「앱에도 있는 괘선」으로 센다
    return (f'<div class="vi-2-cp" data-m="{mode}"{rl}>{c}<div class="vi-2-seg" role="tablist">{seg}</div>'
            f'<div class="vi-2-ir"><div class="vi-2-slot"><span class="vi-2-who" data-a="who" aria-label="화자 고르기">{av(who)}</span>'
            f'<span class="vi-2-att" data-a="att" aria-label="문서 연결">{ic("clip", 18, 1.6)}</span></div>'
            f'<div class="vi-2-fd" data-a="fd">{fd}</div><span class="{send}" data-a="send" aria-label="보내기">{ic("vi2_send", 17, 1.6)}</span></div></div>')


CB = 92       # 입력 묶음 높이(I: 위 2 + 글자 탭 33.2 + 4 + 입력 줄 38 + 아래 9.5 + 괘선 · 앱 그림도 같은 자리)
CBX = 134     # + 「수정 중 · 아래에 삽입 중」 줄 38 + 4


def speaker_menu(current="리안", hidden=False, style=""):
    """화자 메뉴(Pickers.kt) — 묶음 「이 장의 화자 · 최근 쓴 순」 · 「인물」 · 이름 없음 · 새 인물…, 지금 = 보라 체크."""
    def person(n):
        ck = f'<span class="ck">{ic("vi2_check", 16, 1.8)}</span>' if n == current else '<span class="ck"></span>'
        return f'<div class="vi-2-mi" data-who="{n}"><span class="ico">{av(n, 22)}</span><span class="tx">{n}</span>{ck}</div>'
    rows = (gh("이 장의 화자 · 최근 쓴 순") + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + gh("인물", ruled=True) + person("왕비 엘리너")
            + '<hr>' + mi("이름 없음", "vi2_noname", attrs='data-who=""') + mi("새 인물…", "vi2_padd"))
    st = f' style="{style}"' if style else ""
    return f'<div class="vi-2-menu vi-2-spk upw{"" if hidden else " op"}"{st}{" hidden" if hidden else ""} role="menu">{rows}</div>'


def doc_sheet(hidden=True, cls=""):
    """문서 연결 시트(Pickers.kt): 제목 · 안내 · 찾기 · 묶음 「위키」 「원고」 · ListRow. 주 단추 없음(고르면 바로 닫힘)."""
    pages = [("동쪽 회랑", "장소 · 식기장으로 이어지는 복도.", "place"),
             ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "person"),
             ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "place")]
    rows = "".join(lrow(t, s, icon=i, attrs=f'data-pick="{t}"') for t, s, i in pages)
    chs = "".join(lrow(t, s, icon="book", attrs=f'data-pick="{t}"') for t, s in (("연회의 밤", "장 · 블록 31"), ("동쪽 회랑", "장 · 블록 12")))
    h = " hidden" if hidden else ""
    return (f'<div class="vi-2-sheet vi-2-docs{(" " + cls) if cls else ""}" style="top:150px"{h}><span class="hdl"></span>'
            + sheet_title("문서 연결")
            + '<div class="vi-2-sq">선택한 문서 이름이 [[이름]]으로 들어가요. 블록에서 누르면 그 문서가 열려요.</div>'
            + sfield("문서 이름 검색", style="margin:8px 16px 0")
            + gh("위키", ruled=True) + rows + gh("원고", ruled=True) + chs + '</div>')


def save_host(top=24, light=False):
    """앱 SaveMoment(Editor.kt 589–636 · Moments.kt SAVE 900) — 「저장됨」 밑 줄에서 퍼지는 은 물결. 원본 WebGL(탐정 모션 liquid MO.save)."""
    return (f'<div class="lqm6 vi-2-svh" data-mo="save" data-grp="vi2" style="left:0;right:0;top:{top}px;height:50px;{INK_LT if light else INK}">'
            '<i data-a="line"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')


CH_BLOCKS = {   # 장 → 장 물결의 다른 장(앱 견본 장 목록 M.CHAPTERS 미리 보기 글 그대로)
    0: [("e1", "dl", "왕비 엘리너", "오늘 밤의 은 식기는 선왕께서 남기신 것이에요. 하나도 빠짐없이 돌려놓으세요.")],
    2: [("f1", "dr", None, "회랑 끝 창이 반쯤 열려 있다. 바닥에 은빛 얼룩.")],
    3: [("g1", "dl", "에드먼드 그레이", "열쇠는 밤새 제 허리춤에 있었습니다.")],
}


def ed_live():
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안")
             + speaker_menu(hidden=True, style=f"left:6px;bottom:{CB - 44}px")
             + '<div class="v4-dim vi-2-dimin" hidden></div>' + doc_sheet() + save_host())
    if I():
        return fig(b, cls="vi-2-mlive",
                   label="① 기본 — 장 편집기 (눌러 보기)",
                   sub="I가 바꾼 곳: 위 막대 면을 걷고 아래 괘선 한 줄 + 2단 머리(위 줄 「원고」 = 앱 부제, 자간 .08em · meta 글색 / 아래 줄 세리프 제목). "
                       "입력 묶음의 면을 걷고 위 괘선만, 고르기 막대(회색 홈 + 흰 알약)를 괘선 틀 글자 탭으로(부품 판과 같음) — 고른 것 = 글 700 + 밑줄 1.6dp. 입력칸만 칸 면(#222)을 남겼다. "
                       "블록 본문(대사 = 초상 · 이름 · 글, 지침 점선, 장면 반대 색 띠) · 화자 고리 · 보내기 보라는 앱 그대로. "
                       "대사 · 지침 · 장면 → 왼쪽 칸 초상 · 클립 · 없음. 초상 → 화자 메뉴(◆ 묶음 머리 · 1dp 테 · 그림자 없음). 지침의 클립 → 「문서 연결」 시트. 입력칸 → 예시 글 → 보내기 → 「저장 중」 → 「저장됨」 밑에서 앱 저장 물결(SaveMoment 900ms, 원본 WebGL — Editor.kt 589–636).")
    return fig(b, cls="vi-2-mlive",
               label="「앱 지금」 — 같은 장 편집기(비교용)",
               sub="앱 EditorTopBar · Composer 그대로: 위 막대 surface 면 · 제목 위 / 부제 「원고」 아래, 입력 묶음 surface 면 + 위 hairline, 고르기 막대 CvSegmented. 눌러 보기 똑같이 돈다.")


def ch_rows():
    out = []
    for i, (t, s) in enumerate(M.CHAPTERS):
        end = f'<span class="mo" data-a="more" aria-label="「{t}」 메뉴">{ic("vi2_more", 19, 1.6)}</span>'
        if I() and s.startswith("블록 "):
            n, rest = s[3:].split(" · ", 1)
            sub = f'<i>{rest}</i>'
            num = numc(n, "블록")
        else:
            sub = f'<i class="{"mt" if s == "비어 있음" else ""}">{s}</i>'
            num = ""
        out.append(f'<div class="vi-2-ch" data-i="{i}" data-t="{t}" data-rl="a"><span class="tx"><b>{t}</b>{sub}</span>{num}{end}</div>')
    return "".join(out)


def ms_list():
    menu = ('<div class="vi-2-menu vi-2-cm" style="width:170px" hidden>' + mi("제목 수정", "pen")
            + mi("위로 옮기기", "vi2_up", attrs='data-u') + mi("아래로 옮기기", "vi2_down", attrs='data-d') + mi("보관", "vi2_box", attrs='data-arc') + '</div>')
    b = wrap(tbar("원고", lead="menu") + f'<div class="vi-2-ls">{ch_rows()}</div>'
             + fab("새 장") + menu + notice("「연회의 밤」을 보관했어요", "되돌리기", hidden=True, style="bottom:66px"))
    return fig(b, cls="vi-2-mcl",
               label="② 메뉴 — 장 목록 ⋮ → 보관 → 괘선 알림 (눌러 보기)",
               sub="장 줄 사이 괘선은 앱 Hairline 그대로(Manuscript.kt). I: 제목 세리프 600, 「블록 N」을 줄 끝 큰 가는 숫자(명조 400 24px · 1단 글색) + 작은 「블록」으로 옮기고 아래 줄엔 마지막 줄만. "
                   "위 막대 위 줄 = 프로젝트 이름(앱 패널 머리 글). ⋮ → 메뉴(앱 면 surfaceContainer + 1dp 테, 그림자 없음): 제목 수정 · 위로 · 아래로 · 보관 — 맨 위 「위로」 · 맨 아래 「아래로」 끔. "
                   "「보관」 → 괘선 알림 + 되돌리기(앱 보라 글자 단추). 괘선이 가운데에서 양쪽으로 300ms(새 효과). 떠 있는 단추 = 육각 테만(+).")


def ed_sheet():
    sh = doc_sheet(hidden=False, cls="vi-2-upmv")
    b = wrap(ed_head() + body_blocks(CB) + composer("dr", "리안") + '<div class="v4-dim vi-2-dimmv"></div>' + sh)
    return fig(b, cls="mv",
               label="③ 시트 — 지침의 클립 → 「문서 연결」",
               sub="시트 = 칸 면을 쓰는 자리라 surface #191919는 남기고, 모서리 28dp를 걷어 네모 + 위 1dp 테. 제목 밑 괘선이 시트가 오른 뒤 가운데에서 양쪽으로 그어진다(300 표준, 150 늦게). "
                   "묶음 머리 「위키」 「원고」 = ◆ + 자간 .08em + 위 괘선. 줄(ListRow 56dp)은 면 · 선 없이 글만 — 줄마다 괘선을 넣지 않았다(줄무늬 방지). "
                   "올라옴 450 강조 감속 · 내려감 300 강조 가속(근사, M3 기본) · 덮개 .32. " + replay())


def block_menu():
    rows = (mi("수정", "pen", attrs='data-a="edit"')
            + mi("대사로 변경", "vi2_swap", "to-dl", attrs='data-a="to" data-to="dl"') + mi("지침으로 변경", "vi2_swap", "to-dr", attrs='data-a="to" data-to="dr"') + mi("장면으로 변경", "vi2_swap", "to-sc", attrs='data-a="to" data-to="sc"')
            + mi("위로 옮기기", "vi2_up", attrs='data-a="mv" data-dir="-1"') + mi("아래로 옮기기", "vi2_down", attrs='data-a="mv" data-dir="1"') + mi("아래에 삽입", "vi2_ins")
            + "<hr>" + mi("삭제", "vi2_trash", "dg", attrs='data-a="del"'))
    return f'<div class="vi-2-menu vi-2-bm" style="width:176px" hidden>{rows}</div>'


def ed_confirm():
    d = ('<div class="v4-dim vi-2-dimin" hidden></div>'
         + dlg("블록을 삭제할까요?", f"「{M.preview(BLOCKS[8])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.", hidden=True, cls="vi-2-del"))
    tst = notice("블록을 삭제했어요", "되돌리기", style=f"bottom:{CB + 9}px", hidden=True)
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안") + block_menu() + d + tst + save_host())
    return fig(b, cls="vi-2-mdm",
               label="④ 확인 창 — 길게 → 블록 메뉴 · 삭제 → 되돌리기 (눌러 보기)",
               sub="블록을 0.45초 누르면(마우스는 오른쪽 단추도) 블록이 들리고 메뉴가 그 자리에서 펴진다. 들림 = 앱 그림자 8dp 대신 1dp 1단 글색 테 + 1.01배(그림자를 쓰지 않음). "
                   "「삭제」 → 확인 창: 앱 면 surfaceContainer + 1dp 테 · 모서리 0 · 제목 밑 괘선 · 「취소」 보조 육각 / 「삭제」 오류 색 테 육각 글 700 — 자리는 앱 그대로 오른쪽 아래. "
                   "→ 괘선 알림 「블록을 삭제했어요」 + 되돌리기. 처음엔 메뉴가 열린 채 보인다. 앱 그대로: 종류 변경 · 위로 / 아래로 옮기기 · 되돌리기 → 그 블록에 순간 발광(glow 16% → 0, 900ms 표준 — Blocks.kt 93–100 · Editor.kt 314–355), 저장될 때마다 「저장됨」 밑 저장 물결.")


def ms_empty():
    em = empty_("아직 장이 없어요", "오른쪽 아래 +를 눌러 첫 장을 쓰세요. 장 제목은 나중에 언제든 수정할 수 있어요.")
    b = wrap(tbar("원고", lead="menu") + f'<div style="position:absolute;left:0;right:0;top:110px">{em}</div>' + fab("새 장"))
    return fig(b, cls="mv", label="⑤ 빈 상태 — 장이 없는 원고",
               sub="앱 EmptyState(제목 + 안내 글, 그림 없음 — Components.kt 297 · Manuscript.kt) 그대로 + I: 제목과 글 사이 짧은 괘선 40dp(outline 색, 화면에 들어올 때 가운데에서 그어짐). "
                   "읽기 전용이면 「이 프로젝트는 읽기 전용이에요.」 + 단추 없음. " + replay())


def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = wrap(ed_head(save="저장 중") + body_blocks(CBX, sel="b5")
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt))
    return fig(b, dark=False,
               label="⑥ 밝게 — 블록 메뉴 「수정」 뒤",
               sub="앱 밝게: 바탕 #f9f9f9 · 글 #202020 / #646464 · 2단 머리 위 줄 meta #6F727A(4.6 : 1). 고른 블록 = 앱 보라 1.5dp 테 #4B3AA6, 보내기 = 보라 원(「수정 내용 저장」). "
                   "「수정 중 · 취소」 줄: 앱은 칸 면(surfaceContainer)이지만 I는 면을 걷고 아래 괘선 한 줄. 장면 = 반대 색 띠 #202020(앱 그대로).")


def ed_wide():
    ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="vi-2-ed">' + ed_head(style="top:0", flat=True) + body_blocks(CBX, sel="b6", top=50, style="padding:0 18px 9.5px")
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')

    def layer(ci):
        return ('<div class="vi-2-ed">' + ed_head(M.CHAPTERS[ci][0], style="top:0", flat=True)
                + body_blocks(CB, top=50, style="padding:0 18px 9.5px", blocks=CH_BLOCKS[ci]) + composer("dl", "리안") + '</div>')
    pool = "".join(f'<template data-vi2tpl="{ci}">{layer(ci)}</template>' for ci in CH_BLOCKS)
    stage = (f'<div class="lqt vi-2-wv" data-tr="wave" style="{INK}"><div class="trL trA">{ed}</div>'
             '<div class="trL trB"></div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    return wfig(wrap(panel("원고", cur_ch=1) + f'<div class="vi-2-edw">{stage}{save_host(top=0)}{pool}</div>'), h=560, cls="vi-2-mwide",
                label="⑦ 펼친 화면 — 프로젝트 패널 + 편집기 · 840dp · 패널의 장 → 장 넘기기 물결 (눌러 보기)",
                sub="패널 280dp는 앱 그대로(반대 색 띠 · 작품 이름 + 짧은 금 선 · 지금 「원고」 = 보라 막대 + 띠 위 옅은 면 · 장 번호 금 · 2장 쓰는 중 구슬 — ProjectPanel.kt). "
                    "I가 바꾼 곳은 편집기 쪽만: 위 막대 2단 머리 + 아래 괘선, 입력 묶음 위 괘선 · 글자 탭 · 「아래에 삽입 중 · 끝내기」 줄 밑 괘선. "
                    "패널의 다른 장(1 · 3 · 4)을 누르면 편집기 칸만 앱 장 넘기기 물결(PageWave 960ms, 앞 장은 거꾸로 700ms — LiquidNav.kt 24–28)로 바뀐다 — 앱 효과 원본(WebGL) 그대로, I는 새 효과를 더하지 않음. 동작 줄이기면 투명도 150ms.")


MS_REF = [
    ("위 막대", "면을 걷고 아래 괘선 1 · 2단 머리(위 줄 「원고」 = 앱 부제 · 루트는 프로젝트 이름 = 앱 그 화면에는 없는 글)", "2단 머리 — 5(설정 · 단서판 · 일정 · 캐릭터 · 의뢰)", "← · 제목 · 저장 상태 · 64dp · 아이콘 자리(Editor.kt EditorTopBar · Components.kt 121–145)"),
    ("입력 묶음", "면을 걷고 위 괘선만 · 고르기 = 글자 탭(700 + 밑줄) · 입력칸만 칸 면", "괘선 — 4(토스트 · Connecting · 관찰 근접 · 사고 공간) · 글자 위계", "순서(고르기 → 왼쪽 칸 → 입력칸 → 보내기) · 입력칸 모양 24 / 14 / 0dp · 보내기 보라 원 · 화자 보라 고리(Composer.kt 104–344)"),
    ("장 목록", "제목 세리프 · 블록 수 = 큰 가는 숫자 · 줄 사이 괘선(앱 Hairline)", "큰 가는 세리프 숫자 — 7(평판 · 조사 3/3 · 일정 · 캐릭터 1/20 …)", "줄 64dp · ⋮ 자리 · 마지막 줄 글 · 순서(Manuscript.kt ChapterRow)"),
    ("떠 있는 단추 · 확인 창 단추", "육각 테만 — 주 = 1단 글 테 + 700, 보조 = 2단 글 테 + 600, 위험 = 오류 색 테 + 글 600", "양 끝 뾰족한 육각 알약 — 5(뽑기 · 관찰 둘 · 의뢰 · 확인 창)", "자리 · + 아이콘 · 확인 창 오른쪽 아래(Components.kt 160–176 · Editor.kt)"),
    ("알림", "괘선 알림(위아래 앱 Hairline 1dp + 가운데 ◆ meta) · 면 = 바탕색", "괘선 사이 알림 — 4", "글 · 되돌리기 보라 글자 단추 · 자리(Editor.kt · Manuscript.kt showSnackbar)"),
    ("메뉴 · 시트 · 창", "면은 앱 그대로(메뉴 · 창 surfaceContainer) · 그림자 · 둥근 모서리 걷음 → 1dp outline 테 · 시트 제목 밑 괘선 · 묶음 머리 ◆(SectionLabel 14sp 600 2단 글)", "◆ 글머리 — 4(조사 목록 · 일정 · 확률 창 · 의뢰)", "항목 · 순서 · 줄 48dp · 끔 · 보라 체크(Pickers.kt · Editor.kt 블록 메뉴)"),
    ("블록 본문", "바꾸지 않음(들림 그림자만 1dp 테로)", "—", "대사 = 초상 36dp · 이름 · 글 / 지침 점선 / 장면 반대 색 띠 · 고름 보라 1.5dp(scenario Blocks.kt 108–199)"),
    ("패널", "바꾸지 않음", "—", "반대 색 띠 · 보라 막대 · 금 장 번호 · 쓰는 중 구슬(ProjectPanel.kt)"),
]
MS_SPEC = [
    ("위 막대(2단 머리)", "64dp(50px) · 위 줄 11sp → 9px 명조 500 자간 .08em · 제목 20sp(15.8px) 명조 700 · 줄 사이 2px", "면 없음(바탕 #111111 / #f9f9f9) · 아래 괘선 1dp hairline #3a3a3a / #d9d9d9 · 위 줄 meta #ADB0B7 / #6F727A", "바뀜 없음"),
    ("글자 탭(고르기 막대 자리)", "칸 3 × 72dp(57px) · 높이 42dp(33.2px) · 바깥 1dp hairline 틀 · 글 14sp(11px) · 밑줄 칸 폭 − 11dp × 1.6dp", "고름 = 1단 글 700 + 밑줄 1단 글색 / 안 고름 = 2단 글 400", "밑줄 폭 0 → 28dp 150ms 표준"),
    ("육각 알약(테만)", "높이 48dp(38px) · 안 36px · 끝 뾰족 11px · 양 끝 마름모 3.5px · 글 14.5sp(11.5px)", "안 면 = 놓인 자리 바탕(--vf) · 주 테 1단 글 1dp + 글 700 · 보조 테 2단 글 #b4b4b4 / #646464 · 위험 테 · 글 오류 #F2B8B5 / #B3261E · 끔 테 hairline + 글 38%", "눌림 = 안 면에 8% / 6% 덧칠(앱 리플 자리)"),
    ("떠 있는 단추(육각)", "높이 56dp(44px) · 폭 74dp(58px) · 끝 13px · + 24dp", "안 면 바탕 · 테 1단 글 1dp · 그림자 없음", "—"),
    ("괘선 알림", "최소 50dp(40px) · 바깥 12dp · 글 14sp(11px) 가운데 · 괘선 1dp · 마름모 5dp(4px)", "면 = 바탕색 · 괘선 outline #606060 / #bbbbbb 양 끝 14% 옅어짐 · 마름모 meta", "면 투명도 150 + 괘선 가운데 → 양쪽 300 표준(새 효과) · 글 150 뒤 투명도 150"),
    ("메뉴", "줄 48dp(38px) · 폭 ≥ 112dp · 묶음 머리 14sp(11px) 600 2단 글 자간 .08em(앱 SectionLabel)", "앱 면 surfaceContainer #222222 / #f0f0f0 + 1dp outline 테 · 모서리 0 · 그림자 없음 · ◆ meta", "150 표준(세로 .92 → 1 + 투명도, 근사)"),
    ("시트", "손잡이 32 × 4dp · 제목 20sp 명조 700 · 제목 밑 괘선(좌우 16dp) · 줄 56dp", "surface #191919 / #fcfcfc · 모서리 0 · 위 1dp outline · 덮개 검정 .32", "오름 450 강조 감속 / 내림 300 강조 가속(근사) · 제목 괘선 300 표준 150 늦게"),
    ("확인 창", "좌우 30dp · 안 20dp · 제목 21sp 명조 700 · 제목 밑 괘선 · 단추 사이 10dp", "앱 면 surfaceContainer + 1dp outline · 모서리 0 · 그림자 없음 · 덮개 .32", "300 강조 감속 / 닫힘 150 강조 가속(근사)"),
    ("큰 가는 숫자", "30sp(24px) Noto Serif KR 400 고정폭 · 밑 꼬리표 11sp(9px) 자간 .08em", "1단 글색 · 꼬리표 meta", "바뀜 없음"),
]
MS_REVIEW = [
    ("난잡함", "괘선 수(화면에 보이는 것 — 덮개 아래 흐린 것 포함, 시트 · 창 뒤에 가린 것 뺌. 앱에도 있는 선 + I가 더한 선)", "① 편집기 「앱 지금」 1 → I 1 + 1 = 2 · ② 장 목록 5 + 1 = 6 · ③ 문서 연결 시트 1 + 3 = 4(가림 1) · ④ 확인 창 1 + 1 · ⑤ 빈 상태 0 + 2 · ⑥ 밝게 1 + 1 · ⑦ 펼친 화면 1 + 1", "I가 더한 선 = 위 막대 아래 괘선 · 시트 제목 밑 · ◆ 묶음 머리 위 · 빈 상태 짧은 선. 대신 걷은 면: 위 막대 · 입력 묶음 surface, 메뉴 · 시트 · 창 그림자"),
    ("난잡함", "한 화면 강조색", "보라 = 보내기 · 말하는 사람 테 · 포커스 · 연결 표시, 금 = 장 번호(패널)만", "앱 그대로 — I는 색을 더하지 않음"),
    ("사용성", "면을 걷은 뒤 누를 자리로 읽히나", "I가 바꾼 칸: 장 줄 300 × 67.8px(86dp, 줄 사이 괘선 + ⋮) · 메뉴 줄 38px(48dp) · 주 육각 44px(56dp) · 보조 육각 38px(48dp) · 글자 탭 57 × 33.2px(42dp — 앱 분할 단추 28px보다 큼, 부품 판과 같음)", "앱 그대로 둔 칸은 앱 값: 클립 34px(44dp) · 말하는 사람 38px. 탭 고름 = 700 + 밑줄 — 색 없이도 고른 칸이 보임"),
    ("사용성", "대비(WCAG)", "주 육각 테 #eeeeee/#111 16.3 · #202020/#f9f9f9 15.5 · 보조 육각 테 #b4b4b4/#111 9.1 · #646464/#f9f9f9 5.6 · 위 줄 meta 8.7 / 4.6", "단추 테 · 글은 3:1 · 4.5:1 넘음. 단 메뉴 · 창 · 시트 위 가장자리 테(outline)는 밝게 #bbbbbb/#f9f9f9 1.8 — 3:1 못 미침(정해 주실 것)"),
    ("사용성", "줄인 움직임", "body.rm: 괘선 그어짐 · 시트 · 메뉴 0ms, 알림 · 창 = 150ms 옅어짐(앱 REDUCED_FADE 150)", "prefers-reduced-motion도 같음"),
    ("확인", "누르기(브라우저에서 눌러 봄)", "탭 지침 · 대사 · 말하는 사람 메뉴 → 고름 · 입력칸 → 예시 글 → 보내기 = 블록 +1 · 「저장 중」 → 「저장됨」 · 클립 → 문서 연결 시트 → 고르면 [[동쪽 회랑]] → 보내기 = 링크 블록 · ⋮ → 보관 = 장 5 → 4 → 되돌리기 5 · 길게(오른쪽 단추) → 들기 + 메뉴 → 삭제 창 → 삭제 9 → 8 → 되돌리기 9 — 전체 빌드에서도 한 번씩만 돎, 콘솔 오류 0", ""),
]


JS_MS = r"""
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const CK='<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const CK2='<svg class="ic" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const reanim=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const scale=S=>S.getBoundingClientRect().width/S.offsetWidth||1;
const showNote=(n,ms,undo)=>{n.hidden=false;reanim(n,'op');clearTimeout(n._t);n._t=setTimeout(()=>{n.hidden=true;},ms);n._u=undo;};
document.querySelectorAll('.vi-2-v [data-undo]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();const n=b.closest('.vi-2-rt,.vi-2-snk');if(n._u)n._u();n.hidden=true;}));

/* 앱 효과 원본(LQ2 = 탐정 모션 liquid) — 내 보기만: id · grp를 vi2로, freeze는 이 모듈만 쓰게 묶어 다른 모듈의 멈춤 · 재생 호출이 닿지 않게 */
const VI2=(()=>{
  const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), sg=(t,a,b)=>cl((t-a)/(b-a));
  const L=()=>(typeof LQ2!=='undefined'&&LQ2)?LQ2:null;
  const own=v=>{if(!v||v.__vi2)return;v.__vi2=1;v.id='vi2:'+(v.id||'');v.grp='vi2';let fz=v.freeze;
    Object.defineProperty(v,'freeze',{get(){return fz;},set(x){if(v.__vi2o)fz=x;}});};
  const kick=()=>{const l=L();if(l)l.freeze('.vi-2-kick-none',null);};
  const at=(cv,t)=>{const l=L();const v=l&&l.views.find(x=>x.el===cv);if(!v)return false;own(v);v.__vi2o=1;v.freeze=t;v.__vi2o=0;v.an={};v.dirty=true;kick();return true;};
  const rm=()=>document.body.classList.contains('rm')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const run=(o,key,len,seek,done)=>{const k=o.__vi2k||(o.__vi2k={});cancelAnimationFrame(k[key]);const t0=performance.now();
    const tick=now=>{const t=Math.min(len,now-t0);seek(t);if(t<len)k[key]=requestAnimationFrame(tick);else if(done)done();};k[key]=requestAnimationFrame(tick);};
  const ready=cb=>{let n=300;const go=()=>{if(L()||n--<=0){cb();return;}requestAnimationFrame(go);};go();};
  ready(()=>{const l=L();if(!l)return;l.views.forEach(v=>{if(v.el&&v.el.closest&&v.el.closest('.vi-2-v'))own(v);});
    document.querySelectorAll('.vi-2-v canvas.lqo').forEach(cv=>at(cv,0));});
  return {cl,sg,at,rm,run,ready};
})();
const glow=b=>{if(!b)return;b.classList.remove('vi-2-glow');void b.offsetWidth;b.classList.add('vi-2-glow');};
/* 앱 SaveMoment — 「저장됨」 밑 줄에서 900ms. 저장 중 → 저장됨이 될 때마다 */
const saveFx=ph=>{const h=ph.querySelector('.vi-2-svh'), sv=ph.querySelector('.trA .vi-2-top .sv')||ph.querySelector('.vi-2-top .sv');if(!h||!sv||VI2.rm())return;
  const line=h.querySelector('[data-a=line]'), cv=h.querySelector('canvas.lqo'), k=scale(h), r0=h.getBoundingClientRect(), r=sv.getBoundingClientRect();
  line.style.cssText='left:'+((r.left-r0.left)/k+4)+'px;top:'+((r.bottom-r0.top)/k+1)+'px;width:'+(r.width/k-8)+'px;height:2px';
  h.classList.add('vi-2-on');VI2.at(cv,0);VI2.run(h,'save',900,t=>VI2.at(cv,t/900),()=>{h.classList.remove('vi-2-on');VI2.at(cv,0);});};
const saved=ph=>{const sv=ph.querySelector('.trA .vi-2-top .sv')||ph.querySelector('.vi-2-top .sv');if(!sv)return;sv.lastChild.textContent='저장 중';
  clearTimeout(sv._t);sv._t=setTimeout(()=>{sv.lastChild.textContent='저장됨';saveFx(ph);},600);};
const josa=(t,a,b)=>{const c=t.charCodeAt(t.length-1)-44032;return (c>=0&&c<11172&&c%28)?a:b;};
/* 원고 ① 종류 · 화자 메뉴 · 문서 연결 · 입력 → 보내기 */
document.querySelectorAll('.pf.vi-2-mlive .ph').forEach(ph=>{
  const cp=ph.querySelector('.vi-2-cp'), menu=ph.querySelector('.vi-2-spk'), fd=ph.querySelector('.vi-2-fd'), who=ph.querySelector('.vi-2-who'),
        sh=ph.querySelector('.vi-2-docs'), dim=ph.querySelector('.v4-dim'), send=ph.querySelector('.vi-2-send'), bd=ph.querySelector('.vi-2-bd'), sv=ph.querySelector('.sv');
  let cur='리안', text='';
  const SAMPLE={dl:'그럼 열쇠는 누가 마지막으로 보았습니까?',dr:'에드먼드가 허리춤의 열쇠를 꺼내 보인다.',sc:'같은 날 정오, 연회장'};
  const draw=()=>{fd.innerHTML=text?'<span>'+text+'<span class="vi-2-cur"></span></span>':'<span class="pt">'+PH[cp.dataset.m](cur)+'</span>';send.classList.toggle('go',!!text);};
  const closeSheet=()=>{if(sh.hidden)return;reanim(sh,'vi-2-down');sh.classList.remove('vi-2-up');setTimeout(()=>{sh.hidden=true;dim.hidden=true;sh.classList.remove('vi-2-down');},300);};
  ph.addEventListener('click',e=>{
    if(!sh.hidden){if(!e.target.closest('.vi-2-docs')||e.target.closest('[data-pick]')){const p=e.target.closest('[data-pick]');if(p){text=(text||'')+'[['+p.dataset.pick+']]';draw();}closeSheet();}return;}
    const m=e.target.closest('.vi-2-seg [data-m]'), w=e.target.closest('[data-who]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.vi-2-seg span').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;text='';draw();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('.ck').forEach(c=>c.innerHTML='');const ck=w.querySelector('.ck');if(ck)ck.innerHTML=CK;
      const a=w.querySelector('.vi-2-av');who.innerHTML=a?a.outerHTML.replace(/ style="[^"]*"/,''):'<span class="vi-2-av">?</span>';menu.hidden=true;draw();return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)reanim(menu,'op');return;}
    if(e.target.closest('[data-a=att]')&&cp.dataset.m==='dr'){menu.hidden=true;sh.hidden=false;dim.hidden=false;reanim(sh,'vi-2-up');reanim(dim,'vi-2-dimin');return;}
    if(e.target.closest('[data-a=fd]')){menu.hidden=true;if(!text){text=SAMPLE[cp.dataset.m];draw();}return;}
    if(e.target.closest('[data-a=send]')&&text){const t=cp.dataset.m, d=document.createElement('div');d.className='vi-2-b';
      const lk=s=>s.replace(/\[\[(.+?)\]\]/g,'<span class="vi-2-lk">$1</span>');
      if(t==='dl'){const a=who.querySelector('.vi-2-av');d.innerHTML='<div class="vi-2-dl">'+(a?a.outerHTML:'')+'<div class="cl"><span class="vi-2-nm'+(cur?'':' no')+'">'+(cur||'이름 없음')+'</span><div class="vi-2-tx">'+lk(text)+'</div></div></div>';}
      else d.innerHTML='<div class="'+(t==='dr'?'vi-2-dri':'vi-2-sci')+'">'+lk(text)+'</div>';
      bd.appendChild(d);text='';draw();
      saved(ph);return;}
    if(!e.target.closest('.vi-2-spk')) menu.hidden=true;
  });
});
/* 원고 ② 장 목록 ⋮ → 보관 → 알림 */
document.querySelectorAll('.pf.vi-2-mcl .ph').forEach(ph=>{
  const S=ph.querySelector('.vi-2-v'), menu=ph.querySelector('.vi-2-cm'), rows=[...ph.querySelectorAll('.vi-2-ch')], note=ph.querySelector('.vi-2-rt,.vi-2-snk');
  let openRow=null;
  const close=()=>{menu.hidden=true;openRow=null;};
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-arc]')&&openRow){const r=openRow;close();r.classList.add('gone');
      note.querySelector('b').textContent='「'+r.dataset.t+'」'+josa(r.dataset.t,'을','를')+' 보관했어요';
      showNote(note,6000,()=>r.classList.remove('gone'));return;}
    const mo=e.target.closest('[data-a=more]');
    if(mo){const r=mo.closest('.vi-2-ch');
      if(openRow===r){close();return;}
      openRow=r;const vis=rows.filter(x=>!x.classList.contains('gone')),i=vis.indexOf(r);
      menu.querySelector('[data-u]').classList.toggle('off',i===0);menu.querySelector('[data-d]').classList.toggle('off',i===vis.length-1);
      menu.hidden=false;const k=scale(S),s=S.getBoundingClientRect(),rr=r.getBoundingClientRect();
      let top=(rr.bottom-s.top)/k-8; if(top+menu.offsetHeight>600){top=(rr.top-s.top)/k-menu.offsetHeight+8;menu.classList.add('upw');}else menu.classList.remove('upw');
      menu.style.top=top+'px';menu.style.right='9px';reanim(menu,'op');return;}
    close();
  });
});
/* 원고 ④ 길게 = 들림 → 메뉴 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.vi-2-mdm .ph').forEach(ph=>{
  const S=ph.querySelector('.vi-2-v'), bd=ph.querySelector('.vi-2-bd'), menu=ph.querySelector('.vi-2-bm'), dim=ph.querySelector('.v4-dim'),
        dlg=ph.querySelector('.vi-2-del'), tst=ph.querySelector('.vi-2-rt,.vi-2-snk'), cp=ph.querySelector('.vi-2-cp');
  let lifted=null, timer=null, fired=false;
  const close=()=>{menu.hidden=true;if(lifted){lifted.classList.remove('lift');}};
  const shut=()=>{dlg.classList.remove('op');reanim(dlg,'cl');setTimeout(()=>{dlg.hidden=true;dim.hidden=true;dlg.classList.remove('cl');},150);};
  const openMenu=b=>{
    ['dl','dr','sc'].forEach(t=>menu.querySelector('.to-'+t).style.display=(b.dataset.t===t)?'none':'');
    menu.hidden=false;menu.classList.remove('upw');
    const k=scale(S), s=S.getBoundingClientRect(), r=b.getBoundingClientRect(), h=menu.offsetHeight, lim=620-cp.offsetHeight-6;
    let top=(r.bottom-s.top)/k+4;
    if(top+h>lim){const up=(r.top-s.top)/k-4-h; if(up>=78){top=up;menu.classList.add('upw');} else top=Math.max(78,lim-h);}
    menu.style.top=top+'px';menu.style.left='40px';reanim(menu,'op');};
  const lift=b=>{if(lifted&&lifted!==b)lifted.classList.remove('lift');lifted=b;b.classList.add('lift');openMenu(b);};
  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.vi-2-b');if(!b||e.button===2)return;fired=false;clearTimeout(timer);timer=setTimeout(()=>{fired=true;lift(b);},450);});
  ['pointerup','pointercancel','pointerleave'].forEach(t=>bd.addEventListener(t,()=>clearTimeout(timer)));
  bd.addEventListener('contextmenu',e=>{const b=e.target.closest('.vi-2-b');if(b){e.preventDefault();clearTimeout(timer);fired=true;lift(b);}});
  document.fonts.ready.then(()=>{if(!lifted)lift(bd.querySelector('[data-id=b7]'));});
  ph.addEventListener('click',e=>{
    if(fired&&e.target.closest('.vi-2-bd')){fired=false;return;}
    fired=false;
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.';menu.hidden=true;dim.hidden=false;dlg.hidden=false;reanim(dim,'vi-2-dimin');reanim(dlg,'op');return;}
    if(a&&a.dataset.a==='no'){shut();close();return;}
    if(a&&a.dataset.a==='yes'){shut();const g=lifted;close();g.classList.add('gone');saved(ph);showNote(tst,6000,()=>{g.classList.remove('gone');glow(g);saved(ph);});return;}
    if(a&&a.dataset.a==='mv'&&lifted){const g=lifted, d=+a.dataset.dir, sib=d<0?g.previousElementSibling:g.nextElementSibling;close();
      if(sib&&sib.classList.contains('vi-2-b')){if(d<0)bd.insertBefore(g,sib);else bd.insertBefore(sib,g);glow(g);saved(ph);}return;}
    if(a&&a.dataset.a==='to'&&lifted){const g=lifted, to=a.dataset.to;close();
      const tx=g.querySelector('.vi-2-tx,.vi-2-dri,.vi-2-sci'), html=tx?tx.innerHTML:'';
      if(to==='dl'){const w=cp.querySelector('.vi-2-who');g.innerHTML='<div class="vi-2-dl">'+(w?w.innerHTML:'')+'<div class="cl"><span class="vi-2-nm">리안</span><div class="vi-2-tx">'+html+'</div></div></div>';}
      else g.innerHTML='<div class="'+(to==='dr'?'vi-2-dri':'vi-2-sci')+'">'+html+'</div>';
      g.dataset.t=to;glow(g);saved(ph);return;}
    if(e.target.closest('.vi-2-dlg')||e.target.closest('.vi-2-bm'))return;
    close();
  });
});
"""

DIFF_MS = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 장면 블록의 반대 색 띠 · 패널 띠는 칠한 면이지만 앱 테마가 정한 뜻 있는 면(장면 = 띠, 패널 = 띠)이라 걷지 않았다. '
           '② 입력칸 · 찾기 칸 · 시트만 칸 면을 남겼다(브리프). 지침 입력칸은 앱처럼 점선 — 면 대신 점선이 「지침」을 알린다. '
           '③ 메뉴 · 확인 창은 앱 면(surfaceContainer)을 그대로 두고 그림자 대신 1dp outline 테 · 모서리 0, 괘선 알림만 면이 바탕색이다(뒤 글을 가리는 가림막). '
           '④ 루트 화면(원고 · 추리 보드 · 위키 목록) 2단 머리 위 줄의 프로젝트 이름 「은빛 궁전의 밤」은 <b>앱 그 화면에는 없는 글</b>이다(앱은 패널 머리 · 개요에만 보임). 2단 머리를 맞추려고 상위 화면 이름 자리에 넣었다(vi_s1 「서재」와 같은 규칙). '
           '⑤ 앱 효과는 그대로 — 저장 물결 · 장 넘기기 물결은 원본 WebGL, 블록 순간 발광은 앱처럼 glow 16% → 0.</p>')


# ═════════════════════ 추리 보드 ═════════════════════
BOARD_CSS = r"""
/* 판 · 노드 · 선 = 앱 MapCanvas 그대로(I도 손대지 않음): 점 격자 24dp · 문서 = 둥근 카드 12dp · 메모 = 칸 면 글 상자 · 관계 라일락 실선 + 화살촉 · 각주 점선 */
.vi-2-cv{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;background:var(--i-bg);
  background-image:radial-gradient(circle,var(--i-hl) .7px,transparent 1px);background-size:19px 19px;background-position:9px 9px}
.vi-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.vi-2-ln path{fill:none;stroke:var(--i-sub);stroke-width:1.2;stroke-linecap:round}
.vi-2-ln path.ft{stroke-dasharray:4 3.2}
.vi-2-ln polygon{fill:var(--i-sub);stroke:none}
.vi-2-ln .strong path{stroke-width:2}
.vi-2-ln .new{display:none}
.ph.linked .vi-2-ln .new{display:inline}
.vi-2-el{position:absolute;transform:translate(-50%,-50%);font:500 9px/1 var(--fs);color:var(--i-lk);background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-hl);padding:2px 6px 2.5px;border-radius:999px;white-space:nowrap;z-index:1;pointer-events:none}
.vi-2-el.st{font-weight:700}
.vi-2-el.new{display:none}
.ph.named .vi-2-el.new.has{display:block}
.vi-2-n{position:absolute;display:flex;align-items:center;gap:8px;padding:0 9.5px;box-sizing:border-box;border-radius:9.5px;background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-ol);cursor:pointer;z-index:1}
.vi-2-n .ic{color:var(--i-t2);flex:none}
.vi-2-n .c{min-width:0}
.vi-2-n b{display:block;font:700 11.9px/15px var(--fsr);color:var(--i-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-n i{display:block;font-style:normal;font:500 9px/1.3 var(--fs);color:var(--i-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-n.memo{display:block;padding:8px 9.5px;border-radius:6px;background:var(--i-sc);box-shadow:none;font-size:11px;line-height:16.6px;color:var(--i-t1)}
.vi-2-n.on{background:var(--i-acc);box-shadow:inset 0 0 0 1.6px var(--i-ac)}
.vi-2-n.miss{background:var(--i-sf);box-shadow:none;outline:1px dashed var(--i-ol);outline-offset:-1px}
.vi-2-n.miss b{color:var(--i-t2)}
.vi-2-n.drag{z-index:3;transform:translate(6px,-6px);box-shadow:inset 0 0 0 1.6px var(--i-ac),0 4px 10px rgba(0,0,0,.4)}
.vi-2-tr{position:absolute;left:9.5px;right:9.5px;top:6px;display:flex;align-items:center;z-index:2}
.vi-2-tr .sp{flex:1}
.vi-2-tr .vi-2-ob{padding:0 9.5px;gap:5px;background:var(--i-sf)}
/* 아래 막대 — I: 둥근 판 · 그림자 · 칸 면을 걷고 앱 면(surface) 화면 폭 + 위 1dp outline · 머리 2단(종류 / 세리프 이름) · 칸 = 아이콘 + 글, 주 칸 「연결」 = 글 700 + 밑줄
   앱 SelectionBar: surface · 모서리 18dp · hairline · 그림자 2dp · 칸 56dp 14dp 모서리 · 주 칸 primary */
.vi-2-bar{position:absolute;left:0;right:0;bottom:0;z-index:3;padding:6px 9.5px 9px;background:var(--i-sf);box-shadow:inset 0 1px 0 var(--i-ol)}   /* 앱 SelectionBar 면(surface) 그대로 + 위 1dp outline · 모서리 0 · 그림자 없음 */
.vi-2-bar .hd{padding:3px 4px 5px;line-height:1.2}
.vi-2-bar .hd small{display:block;font:500 9px/1.3 var(--fsr);letter-spacing:.08em;color:var(--i-t3)}
.vi-2-bar .hd b{display:block;font:700 13.4px/1.3 var(--fsr);color:var(--i-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-bar .rw{display:flex;gap:2px}
.vi-2-ac{position:relative;flex:1;min-height:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font:500 9.5px/1.2 var(--fs);color:var(--i-t1);cursor:pointer}
.vi-2-ac .ic{color:var(--i-t2)}
.vi-2-ac.pr{font-weight:700}.vi-2-ac.pr .ic{color:var(--i-t1)}
.vi-2-ac.pr::after{content:"";position:absolute;left:50%;bottom:3px;width:22px;height:1.5px;margin-left:-11px;background:var(--i-t1)}
.vi-2-ac.off{color:var(--i-dis);pointer-events:none}.vi-2-ac.off .ic{color:var(--i-dis)}.vi-2-ac.off::after{display:none}
.vi-2-ac:active{background:var(--i-press)}
.vi-2-app .vi-2-bar{left:9.5px;right:9.5px;bottom:9.5px;padding:6px;border-radius:14px;background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-hl),var(--i-sh)}
.vi-2-app .vi-2-bar .hd{padding:2px 5px 5px}
.vi-2-app .vi-2-bar .hd b{font:600 11px/1.3 var(--fs)}
.vi-2-app .vi-2-bar .rw{gap:3px}
.vi-2-app .vi-2-ac{border-radius:11px;background:var(--i-sc);font-size:9px;gap:2px}
.vi-2-app .vi-2-ac .ic{color:var(--i-t1)}
.vi-2-app .vi-2-ac.pr{background:var(--i-pr);color:var(--i-onpr);font-weight:500}.vi-2-app .vi-2-ac.pr .ic{color:var(--i-onpr)}
.vi-2-app .vi-2-ac.pr::after{display:none}
/* 관계 칩 · 체크 · 라디오 · 입력칸 */
.vi-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px}
.vi-2-chip{position:relative;display:inline-flex;align-items:center;gap:5px;height:25px;padding:0 12px;border-radius:6px;box-shadow:inset 0 0 0 1px var(--i-ol);font:600 11px/1 var(--fs);color:var(--i-t2);white-space:nowrap;cursor:pointer;box-sizing:border-box;margin:6.5px 0}
.vi-2-chip::after{content:"";position:absolute;left:0;right:0;top:-6.5px;bottom:-6.5px}
.vi-2-chip .ic{color:var(--i-t2)}
.vi-2-chip.on{background:var(--i-subc);box-shadow:inset 0 0 0 1px var(--i-sub);color:var(--i-sub)}
.vi-2-chip.on .ic{color:var(--i-sub)}
.vi-2-pair{display:flex;align-items:baseline;gap:8px;font:700 13.4px/1.3 var(--fsr);color:var(--i-t1);margin-top:10px}
.vi-2-pair i{font-style:normal;color:var(--i-t3);font-family:var(--fs);font-weight:400}
.vi-2-app .vi-2-pair{font:600 12.6px/1.3 var(--fs)}
.vi-2-ft{display:flex;align-items:center;justify-content:space-between;margin-top:8px}
.vi-2-ck{width:14.2px;height:14.2px;border:1.6px solid var(--i-t2);border-radius:2px;display:grid;place-items:center;flex:none;color:var(--i-onac);box-sizing:border-box;margin:0 4px}
.vi-2-ck.on{background:var(--i-ac);border-color:var(--i-ac)}
.vi-2-ck .ic{color:var(--i-onac)}
/* 입력칸 — I: 칸 면 + 아래 1dp 선(포커스 = 보라 2dp + 보라 라벨) · 라벨은 칸 위 작은 글 / 앱 OutlinedTextField 테 1dp · 모서리 4dp */
.vi-2-otf{position:relative;display:flex;align-items:center;gap:6px;min-height:44px;padding:13px 12.6px 3px;background:var(--i-sc);box-shadow:inset 0 -1px 0 var(--i-t2);font-size:12.6px;color:var(--i-t1);box-sizing:border-box;margin-top:10px}
.vi-2-otf .lb{position:absolute;left:12.6px;top:5px;font-size:9px;line-height:11px;letter-spacing:.04em;color:var(--i-t2)}
.vi-2-otf .ph0{color:var(--i-t2)}
.vi-2-otf.on{box-shadow:inset 0 -2px 0 var(--i-ac)}.vi-2-otf.on .lb{color:var(--i-ac)}
.vi-2-otf .ic{margin-left:auto;color:var(--i-t2)}
.vi-2-app .vi-2-otf{background:transparent;border-radius:3px;box-shadow:inset 0 0 0 1px var(--i-ol);padding:0 12.6px;margin-top:13px}
.vi-2-app .vi-2-otf .lb{left:9px;top:-6px;padding:0 3px;background:var(--vf);letter-spacing:0;font-size:9.5px;line-height:12px}
.vi-2-app .vi-2-otf.on{box-shadow:inset 0 0 0 1.6px var(--i-ac)}
/* 오른쪽 칸(넓은 창) — I: 면을 걷고 왼쪽 괘선 · 2단 머리 · 주 「연결」 = 육각, 나머지 = 글 줄 / 앱 SidePane: surface · 테 단추 다섯 */
.vi-2-side{--vf:var(--i-bg);position:absolute;right:0;top:50px;bottom:0;width:229px;background:var(--i-bg);box-shadow:inset 1px 0 0 var(--i-hl);box-sizing:border-box;z-index:2;overflow:hidden}
.vi-2-side .shd{display:flex;gap:9.5px;align-items:center;padding:13px 13px 10px}
.vi-2-side .shd .ic{color:var(--i-t2);flex:none}
.vi-2-side .shd small{display:block;font:500 9px/1.3 var(--fsr);letter-spacing:.08em;color:var(--i-t3)}
.vi-2-side .shd b{display:block;font:700 17.4px/1.25 var(--fsr)}
.vi-2-side .acol{display:flex;flex-direction:column;padding:0 9.5px}
.vi-2-side .acol .vi-2-hx{margin:2px 0 4px}
.vi-2-sa{display:flex;align-items:center;gap:10px;min-height:38px;padding:0 6px;font-size:11px;color:var(--i-t1);cursor:pointer}
.vi-2-sa .ic{color:var(--i-t2)}
.vi-2-sa:active{background:var(--i-press)}
.vi-2-cn{display:flex;align-items:center;min-height:38px;margin:0 3px 0 13px;font-size:11px;gap:2px}
.vi-2-cn .a{width:16px;color:var(--i-t2)}.vi-2-cn .t{flex:1;font-weight:600}.vi-2-cn .l{font-size:9.5px;color:var(--i-lk)}
.vi-2-cn .e{width:38px;height:38px;display:grid;place-items:center;color:var(--i-t1);flex:none}
"""
EFX_CSS = r"""
/* ── 앱 효과(원본 WebGL) 무대 · 블록 순간 발광 ── */
.vi-2-v .lqt{position:absolute;inset:0}
.vi-2-v .lqt .trL{overflow:hidden;isolation:isolate}
.vi-2-v .lqt .trL>.vi-2-ed{position:absolute;inset:0;left:0}
.vi-2-v .lqm6{position:absolute;pointer-events:none;z-index:7;opacity:0;transition:opacity .15s linear}
.vi-2-v .lqm6.vi-2-on{opacity:1;transition:none}
.vi-2-v .lqm6 canvas.lqo{position:absolute;inset:0;width:100%;height:100%}
.vi-2-v .lqm6 [data-a]{position:absolute}
.vi-2-v .vi-2-edw{position:absolute;left:213px;right:0;top:0;bottom:0}
.vi-2-b.vi-2-glow{animation:vi2-glow .9s cubic-bezier(.2,0,0,1) both}
@keyframes vi2-glow{from{box-shadow:inset 0 0 0 999px color-mix(in srgb,var(--i-glow) 16%,transparent)}to{box-shadow:inset 0 0 0 999px transparent}}
body.rm .vi-2-b.vi-2-glow{animation:vi2-glowrm .9s steps(1,end) both}
@keyframes vi2-glowrm{from{box-shadow:inset 0 0 0 999px color-mix(in srgb,var(--i-glow) 16%,transparent)}to{box-shadow:inset 0 0 0 999px transparent}}
@media (prefers-reduced-motion:reduce){.vi-2-b.vi-2-glow{animation:vi2-glowrm .9s steps(1,end) both}}
"""
CSS += BOARD_CSS + EFX_CSS

# 앱 노드 크기: 문서 168×56dp(133×44px) · 메모 폭 200dp(158px) — MapLogic.kt. 300 틀에 두 열이 빠듯해 엇갈려 놓음(판 좌표 = 판 top 74 기준).
NODES = [
    ("c1", "page", 12, 24, "은 식기 도난", "사건", "event"),
    ("c2", "page", 155, 84, "에드먼드 그레이", "인물", "person"),
    ("c3", "page", 12, 150, "식기장", "장소", "place"),
    ("c4", "memo", 12, 228, "자물쇠는 처음부터 잠겨 있었다.", "메모", None),
    ("c5", "page", 155, 300, "리안", "인물", "person"),
    ("c6", "page", 12, 380, "실버리움", "용어", "book"),
]
EDGES = [
    ("e1", (221.5, 84), (221.5, 50), (185, 46), (145, 46), "용의", False, "c2", "c1"),
    ("e2", (78.5, 68), (78.5, 100), (78.5, 120), (78.5, 150), "현장", False, "c1", "c3"),
    ("e3", (91, 228), (91, 212), (78.5, 212), (78.5, 194), "", True, "c4", "c3"),
    ("e4", (221.5, 300), (221.5, 240), (221.5, 190), (221.5, 128), "조사", False, "c5", "c2"),
]
PENDING = ("e5", (78.5, 380), (78.5, 340), (118, 322), (155, 322), "원인", False, "c6", "c5")
NEIGH = {"c1": ["e1", "e2"], "c2": ["e1", "e4"], "c3": ["e2", "e3"], "c4": ["e3"], "c5": ["e4"], "c6": []}


def _bz(p0, p1, p2, p3, t=.5):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


def _edge_svg(e, cls=""):
    _, p0, p1, p2, p3, lab, dashed, *_ = e
    d = f"M{p0[0]} {p0[1]}C{p1[0]} {p1[1]} {p2[0]} {p2[1]} {p3[0]} {p3[1]}"
    out = f'<path d="{d}"{" class=ft" if dashed else ""}/>'
    if not dashed:
        dx, dy = p3[0] - p2[0], p3[1] - p2[1]
        ln = (dx * dx + dy * dy) ** .5 or 1
        ux, uy = dx / ln, dy / ln
        h, w = 5.5, 5.5 * .55
        bx, by = p3[0] - ux * h, p3[1] - uy * h
        out += f'<polygon points="{p3[0]},{p3[1]} {bx - uy * w:.1f},{by + ux * w:.1f} {bx + uy * w:.1f},{by - ux * w:.1f}"/>'
    return f'<g class="{cls}" data-e="{e[0]}">{out}</g>'


def _edge_label(e, cls="", strong=False):
    _, p0, p1, p2, p3, lab, *_ = e
    if not lab and "new" not in cls:
        return ""
    x, y = _bz(p0, p1, p2, p3)
    return f'<span class="vi-2-el{" st" if strong else ""}{(" " + cls) if cls else ""}" style="left:{x:.1f}px;top:{y:.1f}px">{lab}</span>'


def node(n, cls=""):
    cid, kind, x, y, title, sub, icon = n
    if kind == "memo":
        return (f'<div class="vi-2-n memo{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="메모" data-t="{title}" '
                f'style="left:{x}px;top:{y}px;width:158px;height:57px">{title}</div>')
    if "miss" in cls:
        title, sub, icon = "없는 문서", "삭제된 문서", "vi2_linkoff"
    return (f'<div class="vi-2-n{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{sub}" data-t="{title}" style="left:{x}px;top:{y}px;width:133px;height:44px">'
            f'{ic(icon, 16, 1.6)}<span class="c"><b>{title}</b><i>{sub}</i></span></div>')


def canvas(on=None, miss=None, drag=None, stale=False, pending=True, w=300, h=546, shift=0, fit=True):
    strong = set(NEIGH.get(on, [])) if on else set()
    lines = "".join(_edge_svg(e, "strong" if e[0] in strong else "") for e in EDGES)
    labels = "".join(_edge_label(e, strong=e[0] in strong) for e in EDGES)
    if pending:
        lines += _edge_svg(PENDING, "new")
        labels += _edge_label(PENDING, "new")
    nodes = "".join(node(n, " ".join(c for c, ok in (("on", n[0] == on), ("miss", n[0] == miss), ("drag", n[0] == drag)) if ok)) for n in NODES)
    st = f'<button class="vi-2-ob">{ic("vi2_linkoff", 15, 1.6)}없는 문서 1 · 정리</button>' if stale else ""
    tr = (f'<div class="vi-2-tr">{st}<span class="sp"></span><button class="vi-2-ob">{ic("vi2_fit", 15, 1.6)}맞추기</button></div>') if fit else ""
    body = f'<svg class="vi-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{lines}</svg>' + nodes + labels
    if shift:
        body = f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;transform:translateY({shift}px)">{body}</div>'
    return body + tr


def board_top(style="", flat=False):
    return tbar("추리 보드", lead="menu", right=("list",), style=style, flat=flat)


def acts(title="실버리움", sub="용어", memo=False, hidden=False):
    cells = [("편집" if memo else "열기", "pen" if memo else "vi2_open", "", "open"), ("연결", "vi2_link", "pr", "link"),
             ("각주 달기", "vi2_sup", "", "fn"), ("분기 추가", "vi2_branch", "", "br"), ("삭제", "vi2_trash", "", "del")]
    c = "".join(f'<span class="vi-2-ac{(" " + k) if k else ""}" data-b="{a}" role="button">{ic(i, 17, 1.6)}<span>{n}</span></span>' for n, i, k, a in cells)
    if I():
        hd = f'<div class="hd"><small class="kd">{sub}</small><b class="tt">{title}</b></div>'
    else:
        hd = f'<div class="hd"><b class="tt">{title} · {sub}</b></div>'
    rl = ' data-rl="i"' if I() else ""
    return f'<div class="vi-2-bar"{" hidden" if hidden else ""}{rl}>{hd}<div class="rw">{c}</div></div>'


def link_banner(hidden=True):
    """연결 안내 — 앱 LinkBanner(NodesScreen.kt 721–737: 칸 면 · 12dp · 보라 1dp 테 · 「취소」). I: 괘선 알림 모양 · 가운데 마름모만 보라."""
    t = "「실버리움」과 연결할 노드를 누르세요"
    if I():
        return (f'<div class="vi-2-rt ac top vi-2-lb"{" hidden" if hidden else ""}><i class="rl t" data-rl="i"></i><i class="rl b" data-rl="i"></i>'
                f'<b style="text-align:left">{t}</b><button class="vi-2-tb" data-cancel>취소</button></div>')
    return f'<div class="vi-2-lbx vi-2-lb"{" hidden" if hidden else ""}><span>{t}</span><button class="vi-2-tb" data-cancel>취소</button></div>'


RELS = ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"]


def rel_sheet(a="실버리움", b="리안", hidden=False):
    chips = "".join(f'<span class="vi-2-chip" data-rel="{s}">{s}</span>' for s in RELS)
    return (f'<div class="vi-2-sheet vi-2-rels"{" hidden" if hidden else ""}><span class="hdl"></span>' + sheet_title("관계 연결")
            + f'<div class="vi-2-pad"><div class="vi-2-pair">{a}<i>→</i>{b}</div>'
            f'<div class="vi-2-sq" style="padding:4px 0 0">{a}에게 {b}은…<br>위키 문서의 「관계」에도 같이 저장돼요.</div>'
            '<div class="vi-2-otf" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="ph0" data-v>예: 스승</span></div>'
            f'<div class="vi-2-chips">{chips}</div>'
            f'<div class="vi-2-ft"><button class="vi-2-tb" data-b="bare">이름 없이 연결</button>{btn("저장", "pr", "bt", attrs="data-b=save")}</div></div></div>')


def board_live():
    host = (f'<div class="lqm6 vi-2-lkh" data-mo="link" data-grp="vi2" style="left:0;right:0;top:74px;bottom:0;{INK}">'
            '<i data-a="na"></i><i data-a="nb"></i><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = wrap(board_top() + '<div class="vi-2-cv">' + canvas() + link_banner()
                + acts(hidden=True) + '</div>' + host
                + fab("노드 추가", cls="vi-2-addb")
                + '<div class="v4-dim vi-2-dimin" hidden></div>' + rel_sheet(hidden=True))
    if I():
        return fig(body, cls="vi-2-blive",
                   label="① 기본 — 판 · 노드 · 연결 · 관계 연결 (눌러 보기)",
                   sub="판 · 노드 · 선은 앱 MapCanvas 그대로(점 격자 · 둥근 카드 · 메모 · 라일락 실선 + 화살촉 · 각주 점선 · 이름표). 단서판 종이 · 사진은 쓰지 않는다. "
                       "I는 막대 · 시트에만: 위 막대 2단 머리(위 줄 = 프로젝트 이름) + 아래 괘선, 떠 있는 단추 육각 테만. "
                       "노드를 누르면 아래 막대 — 판 · 둥근 모서리 · 그림자 · 칸 면을 걷고 위 괘선 + 2단 머리(「용어」 / 세리프 「실버리움」) + 아이콘 · 글 칸, 주 칸 「연결」 = 글 700 + 밑줄. "
                       "「실버리움」 → 「연결」 → 위 연결 안내(괘선 알림 모양, 가운데 마름모만 보라 — 앱 보라 테 자리) → 「리안」 → 앱 연결 은 줄(LinkMoment 900ms, 원본 WebGL) — 630ms(done .7)에 선이 놓이고 「관계 연결」 시트가 오른다(NodesScreen.kt 194–201) → 시트(제목 밑 괘선 · 입력칸 칸 면 + 밑선 · 칩 앱 라일락 · 「저장」 육각). 동작 줄이기면 은 줄 없이 선 · 시트 바로.")
    return fig(body, cls="vi-2-blive",
               label="「앱 지금」 — 같은 추리 보드(비교용)",
               sub="앱 NodesScreen: 위 막대 surface 한 줄 · 떠 있는 단추 둥근 네모 56dp · 아래 막대 SelectionBar(surface · 18dp · 그림자 2dp · 칸 면 · 주 칸 primary) · 연결 안내(칸 면 + 보라 테) · 「저장」 채운 알약. 눌러 보기 똑같이 돈다.")


def board_menu():
    body = wrap(board_top() + '<div class="vi-2-cv">' + canvas(on="c4", pending=False)
                + acts("자물쇠는 처음부터 잠겨 있었다.", "메모", memo=True) + '</div>')
    return fig(body, label="② 메뉴 자리 — 고른 노드(메모) + 아래 막대",
               sub="앱 추리 보드에는 드롭다운 메뉴가 없다(조사 노트 보드에만 ⋮ 「이름 변경」, NodesScreen.kt 441–450). 노드의 할 일은 아래 막대(SelectionBar 739–783). "
                   "메모를 고르면 첫 칸 「편집」(421), 고른 노드 = 앱 보라 2dp 테 + 옅은 보라 면, 이어진 선 굵게. 「노드 추가」는 막대에 자리를 내준다. "
                   "I 막대: 화면 폭 앱 면(surface) + 위 1dp outline 테 · 모서리 0 · 2단 머리 위 줄 「메모」 · 칸 다섯은 면 없이 아이콘 + 글(누르는 자리 56dp), 주 칸만 글 700 + 밑줄 1.5dp.")


def add_sheet(hidden=False, cls=""):
    rows_ = (lrow("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 4)", icon="vi2_file", attrs='data-s="docs"')
             + lrow("메모", "자유롭게 적는 글 상자", icon="vi2_note")
             + lrow("분기", "이야기가 갈라지는 자리", icon="vi2_branch"))
    return (f'<div class="vi-2-sheet vi-2-adds{(" " + cls) if cls else ""}"{" hidden" if hidden else ""}><span class="hdl"></span>' + sheet_title("노드 추가")
            + f'<div style="margin-top:6px">{rows_}</div></div>')


def pick_sheet(hidden=True):
    def pr(t, s, icon):
        return (f'<div class="vi-2-lr pk" data-ck><span class="vi-2-ck"></span>{ic(icon, 19, 1.6)}'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span></div>')
    lst = (gh("원고", ruled=True) + pr("집사의 알리바이", "장", "vi2_hist")
           + gh("인물", ruled=True) + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person") + pr("왕비 엘리너", "연회를 연 왕비.", "person")
           + gh("장소", ruled=True) + pr("동쪽 회랑", "식기장으로 이어지는 복도.", "place"))
    return ('<div class="vi-2-sheet vi-2-picks" style="top:96px"' + (" hidden" if hidden else "") + '>'
            '<span class="hdl"></span><div style="display:flex;align-items:center;padding-right:6px"><div class="vi-2-st" style="flex:1">문서 노드</div>'
            '<button class="vi-2-tb" data-all>전체 선택</button></div>' + (rule("hd", draw=True) if I() else "")
            + sfield("문서 이름 검색", style="margin:8px 16px 0") + f'<div>{lst}</div>'
            + '<div style="position:absolute;left:9.5px;right:16px;bottom:13px;display:flex;align-items:center;gap:8px">'
            + '<button class="vi-2-tb" data-b="x">취소</button><span style="flex:1"></span>'
            + btn('<span data-addl>추가</span>', "off", "bt", attrs="data-b=add", cls="vi-2-addbtn") + '</div></div>')


def board_sheet():
    body = wrap(board_top() + '<div class="vi-2-cv">' + canvas(pending=False) + '</div>' + fab("노드 추가")
                + '<div class="v4-dim vi-2-dimmv"></div>' + add_sheet(cls="vi-2-upmv") + pick_sheet())
    return fig(body, cls="mv vi-2-bsheet",
               label="③ 시트 — 노드 추가 → 문서 노드 고르기 (체크 눌러 보기)",
               sub="「노드 추가」(제목 · ListRow 셋, mindmap Dialogs.kt 199–220) → 「문서 노드」 → 큰 시트: 「전체 선택 ↔ 선택 해제」 · 찾기(칸 면) · 묶음 머리 「원고」 「인물」 「장소」 = ◆ + 위 괘선 · 체크 상자(앱 보라) · 분류 아이콘 · 제목 · 설명(252–318). "
                   "「취소」 글자 단추 왼쪽 · 「N개 추가」 = 주 육각(1단 글 테 · 700), 0개면 끔(테 hairline · 글 38%). 제목 밑 괘선은 시트가 오른 뒤 그어짐. " + replay())


def board_confirm():
    d = dlg("「식기장」 노드를 제거할까요?", "추리 보드에서만 제거돼요. 문서와 위키 관계는 그대로 남고, 다시 추가하면 관계 선도 돌아와요.", ok="제거", cls="vi-2-dlgmv")
    body = wrap(board_top() + '<div class="vi-2-cv">' + canvas(on="c3", pending=False) + '</div>' + '<div class="v4-dim vi-2-dimmv"></div>' + d)
    return fig(body, cls="mv", label="④ 확인 창 — 아래 막대 「삭제」 → 문서 노드 제거",
               sub="문서 노드는 「제거」, 메모 · 분기는 「이 메모를 삭제할까요?」 + 「삭제」(NodesScreen.kt 607–645 — 글 그대로). 창 = 앱 면(surfaceContainer) + 1dp 테 · 모서리 0 · 제목 밑 괘선 · 그림자 없음. "
                   "「취소」 보조 육각 / 「제거」 오류 색 테 육각(글 700), 자리는 앱 그대로 오른쪽 아래. 덮개 .32. " + replay())


def board_empty():
    em = empty_("빈 추리 보드예요", "문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요. 빈 곳을 길게 누르면 메모를 붙일 수 있어요.",
                action=btn("문서로 시작", "pr", "bt"))
    body = wrap(board_top() + f'<div class="vi-2-cv"><div style="position:absolute;left:0;right:0;top:140px">{em}</div></div>' + fab("노드 추가"))
    return fig(body, cls="mv", label="⑤ 빈 상태 — 문서는 있고 노드는 없음",
               sub="앱 EmptyHint(NodesScreen.kt 684–716) 글 그대로: 제목 · 글 · 「문서로 시작」(앱 채운 Button → I 주 육각 테만). 판 점 격자는 앱 그대로 — 육각 안 면을 바탕색으로 채워 격자가 비치지 않게. "
                   "문서가 없으면 「위키로 가기」(앱 테 단추 → I 보조 육각), 읽기 전용이면 글만. " + replay())


def board_light():
    body = wrap(board_top() + '<div class="vi-2-cv">' + canvas(on="c5", miss="c3", drag="c5", stale=True, pending=False, shift=38) + '</div>' + fab("노드 추가"))
    return fig(body, dark=False, label="⑥ 밝게 — 끄는 노드 · 없는 문서 1 · 정리",
               sub="판은 앱 밝게 그대로: 바탕 #f9f9f9 · 점 격자 #d9d9d9 · 노드 #fcfcfc + outline · 선 라일락 #6E6491 · 이름표 link #3A4A8C. 끄는 「리안」 = 고른 노드가 손가락을 따라감(앱 그림자 그대로 — 판 안은 I가 손대지 않음). "
                   "지워진 문서 = 「없는 문서 · 삭제된 문서」 + 끊긴 고리 + 점선 테. 위 「없는 문서 1 · 정리」 · 「맞추기」 = 앱 테 단추(판 위 떠 있는 것이라 그대로). I는 위 막대 · 떠 있는 단추만.")


def board_wide():
    if I():
        acol = ('<div class="acol">' + hx("연결", "pr", cls="wd", icon="vi2_link")
                + f'<span class="vi-2-sa">{ic("vi2_open", 16, 1.6)}열기</span>'
                + f'<span class="vi-2-sa">{ic("vi2_sup", 16, 1.6)}각주 달기</span>'
                + f'<span class="vi-2-sa">{ic("vi2_branch", 16, 1.6)}분기 추가</span>'
                + f'<span class="vi-2-sa" style="color:var(--i-err)">{ic("vi2_trash", 16, 1.6)}삭제</span></div>')
        head = '<span><small>용어</small><b>실버리움</b></span>'
    else:
        acol = '<div class="acol">'
        for n, i, k in (("열기", "vi2_open", "ob"), ("연결", "vi2_link", "bt"), ("각주 달기", "vi2_sup", "ob"), ("분기 추가", "vi2_branch", "ob"), ("삭제", "vi2_trash", "ob")):
            acol += f'<button class="vi-2-{k}" style="width:100%;margin:2px 0">{ic(i, 15, 1.6)}{n}</button>'
        acol += '</div>'
        head = '<span><b>실버리움</b><i style="display:block;font-style:normal;font-size:9.5px;color:var(--i-t2)">용어</i></span>'
    side = ('<div class="vi-2-side"><div class="shd">' + ic("book", 22, 1.6) + head + '</div>' + acol
            + gh("연결 1", ruled=True)
            + f'<div class="vi-2-cn"><span class="a">→</span><span class="t">리안</span><span class="l">원인</span><span class="e" aria-label="관계 이름 수정">{ic("vi2_edit", 15, 1.6)}</span></div></div>')
    cv = canvas(on="c6", pending=False)
    cv = cv.replace("</svg>", _edge_svg(PENDING, "strong") + "</svg>", 1) + _edge_label(PENDING, strong=True)
    body = wrap(panel("추리 보드") + board_top(style="top:0;left:213px", flat=True)
                + '<div class="vi-2-cv" style="top:50px;left:213px;right:229px">' + cv + '</div>' + side + fab("노드 추가"))
    return wfig(body, h=520, w=750, label="⑦ 펼친 화면 — 패널 + 판 + 오른쪽 칸 · 980dp",
                sub="오른쪽 칸은 판 자리가 700dp 이상일 때만(NodesScreen.kt 115 · 432), 넓은 창엔 패널 280dp가 늘 붙어 이 그림은 980dp. 패널 = 앱 반대 색 띠 · 지금 「추리 보드」 보라 막대. "
                    "I 오른쪽 칸: surface 면을 걷고 왼쪽 괘선 하나 · 2단 머리(「용어」 / 세리프 「실버리움」) · 주 「연결」 = 폭 가득 육각(1단 글 테 · 700) · 나머지 넷은 테 단추 대신 아이콘 + 글 줄 38px(삭제는 오류 색) · 「◆ 연결 1」 묶음 머리 + 위 괘선. "
                    "앱은 테 단추 넷 + 채운 단추 「연결」(SidePane 790–858).")


# ═════════════════════ 위키 ═════════════════════
WIKI_CSS = r"""
.vi-2-pg2{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:6px 13px 0}
.vi-2-chipr{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;margin:2px -13px 2px;padding:0 13px}
.vi-2-chipr::-webkit-scrollbar{display:none}
/* 카드 — I: 면 · 테 · 그림자 · 모서리를 걷고 칸마다 위 괘선(신문 두 단) / 앱 CvCard 16dp · surface · hairline · 그림자 1dp */
.vi-2-grid{display:grid;grid-template-columns:1fr 1fr;column-gap:16px;row-gap:0;padding-bottom:12px}
.vi-2-card{padding:9px 0 10px;display:flex;flex-direction:column;gap:3px;box-sizing:border-box;box-shadow:inset 0 1px 0 var(--i-hl);cursor:pointer;min-width:0}
.vi-2-card:active{background:var(--i-press)}
.vi-2-app .vi-2-grid{column-gap:8px;row-gap:8px}
.vi-2-app .vi-2-card{padding:9.5px;border-radius:12.6px;background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-hl),0 1px 1px rgba(0,0,0,.25)}
.vi-2-card .hd{display:flex;align-items:center;gap:6px;font:500 9.5px var(--fs);color:var(--i-sub);letter-spacing:.04em}
.vi-2-app .vi-2-card .hd{letter-spacing:0}
.vi-2-card .ti{display:flex;align-items:center;gap:3px;font:700 13.4px/18px var(--fsr);color:var(--i-t1);margin-top:2px}
.vi-2-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-card .ds{font-size:11px;line-height:16.6px;color:var(--i-t2);height:33.2px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vi-2-card .af{display:flex;align-items:center;gap:3px;font:500 9.5px var(--fs);color:var(--i-t2);height:16px}
.vi-2-pt{flex:none;line-height:0;border-radius:50%;overflow:hidden;box-shadow:0 0 0 1px var(--i-hl)}
.vi-2-pt svg.art{display:block}
.vi-2-bdg{flex:none;display:grid;place-items:center;border-radius:6px;box-shadow:inset 0 0 0 1px var(--i-hl);color:var(--i-t2);box-sizing:border-box}
.vi-2-fav{color:var(--i-mk);flex:none;display:inline-grid}
.vi-2-wempty{grid-column:1/-1;padding:24px 0 0}
/* 문서 */
.vi-2-dc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:13px 13px 0}
.vi-2-head{display:flex;gap:12.6px;align-items:flex-start}
.vi-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4.7px}
.vi-2-head h3{margin:0;word-break:keep-all;display:flex;align-items:center;gap:4.7px;font:700 20.5px/1.25 var(--fsr);color:var(--i-t1)}
.vi-2-sb{font-size:12.6px;line-height:1.55;color:var(--i-t2)}
.vi-2-aff{display:flex;align-items:center;gap:5px;min-height:30px;font-size:11px;color:var(--i-t2)}
.vi-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.vi-2-tag{font-size:9.5px;color:var(--i-sub);box-shadow:inset 0 0 0 1px var(--i-hl);padding:2px 8px;border-radius:6px}
/* 인포박스 — I: 괘선 표(위 2dp 금 선 = 앱 markLine 그대로 · 줄 사이 hairline · 아래 괘선 · 면 · 테 · 모서리 없음 · 이름 칸 자간 .08em)
   앱 Infobox(PageParts.kt 229–290): surface · 16dp · hairline 테 · 위 2dp 금 선 · 줄 사이 hairline(좌우 14dp) */
.vi-2-ib{position:relative;margin-top:12.6px}
.vi-2-ib .gl{display:block;height:2px;background:var(--i-ml)}
.vi-2-ib .r{display:flex;align-items:center;min-height:33px;font-size:11px;color:var(--i-t1);box-shadow:inset 0 1px 0 var(--i-hl)}
.vi-2-ib .gl+.r,.vi-2-ib .ibh+.r{box-shadow:none}
.vi-2-ib .r i{font-style:normal;font-size:9.5px;letter-spacing:.08em;color:var(--i-t3);width:70px;flex:none;padding-left:2px}
.vi-2-ib .end{display:block;height:1px;background:var(--i-hl)}
.vi-2-ibh{display:flex;align-items:center;gap:9px;padding:10px 2px 9px;box-shadow:inset 0 -1px 0 var(--i-hl)}
.vi-2-ibh small{display:block;font:600 9px/1.3 var(--fsr);letter-spacing:.08em;color:var(--i-mk)}
.vi-2-ibh b{display:block;font:700 15.8px/1.25 var(--fsr);color:var(--i-t1)}
.vi-2-ibh .vi-2-bdg{color:var(--i-mk);box-shadow:none}
.vi-2-app .vi-2-ib{overflow:hidden;border-radius:12.6px;background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-hl)}
.vi-2-app .vi-2-ib .r{margin:0 11px}
.vi-2-app .vi-2-ib .r i{letter-spacing:0;color:var(--i-t2);width:66px;padding:0}
.vi-2-app .vi-2-ib .end{display:none}
.vi-2-app .vi-2-ibh{padding:9.5px 11px;background:var(--i-mc)}
.vi-2-app .vi-2-ibh small{letter-spacing:0;margin-top:1px}
/* 섹션 — 앱: 「1.」 + 제목 titleLarge + 접기 + 아래 Hairline(Blocks.kt 270–300). I: 번호를 큰 가는 숫자로 */
.vi-2-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;box-shadow:inset 0 -1px 0 var(--i-hl);font:700 14.2px/1.3 var(--fsr);color:var(--i-t1)}
.vi-2-sec .no{margin-right:8px;color:var(--i-t1);font:400 22px/1 var(--fsr);font-variant-numeric:lining-nums tabular-nums;min-width:16px}
.vi-2-app .vi-2-sec .no{font:700 14.2px/1.3 var(--fsr);min-width:0;margin-right:6px}
.vi-2-sec .tx{flex:1}
.vi-2-sec .fo{width:38px;height:38px;display:grid;place-items:center;color:var(--i-t2);margin-right:-9px}
.vi-2-pp2{font-size:12.6px;line-height:19.7px;color:var(--i-t1);margin:8px 0 0}
.vi-2-fn{color:var(--i-lk);font-size:9px;vertical-align:super;font-weight:600}
.vi-2-h{display:flex;align-items:center;gap:7px;font:700 14.2px/1.3 var(--fsr);color:var(--i-t1);margin:16px 0 4px}
.vi-2-h::before{content:"";width:5px;height:5px;background:var(--i-t3);transform:rotate(45deg);flex:none}
.vi-2-app .vi-2-h::before{display:none}
.vi-2-h.s{font-size:12.6px;color:var(--i-t2);margin-top:10px}
.vi-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:var(--i-t1);padding:6px 0;box-shadow:inset 0 1px 0 var(--i-hl)}
.vi-2-fl b{color:var(--i-lk);font-weight:600;width:24px;flex:none}
.vi-2-rl{display:flex;align-items:center;min-height:38px;box-shadow:inset 0 1px 0 var(--i-hl);gap:10px;cursor:pointer}
.vi-2-rl .n{flex:1;font:600 11.8px var(--fs);color:var(--i-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vi-2-rl .l{font-size:11px;color:var(--i-lk)}
.vi-2-ev{display:flex;gap:8px;min-height:38px;box-shadow:inset 0 1px 0 var(--i-hl);padding:7px 0;align-items:flex-start;box-sizing:border-box}
.vi-2-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:var(--i-mk);line-height:1.4}
.vi-2-ev .n{font:600 11.8px/1.3 var(--fs);color:var(--i-t1)}
.vi-2-ev .n small{display:block;font:400 9.5px var(--fs);color:var(--i-t2);margin-top:2px}
.vi-2-wl{position:absolute;left:213px;top:50px;bottom:0;right:196px;overflow:hidden;padding:13px 16px 0 18px}
.vi-2-wr{position:absolute;right:0;top:50px;bottom:0;width:196px;padding:12px 12px 0 4px;overflow:hidden;box-sizing:border-box}
.vi-2-wr .vi-2-ib{margin-top:0}
.vi-2-wr .vi-2-h{margin:12px 0 2px}
/* 분류 변경 라디오(앱 보라) · 새 문서 종류 — I: 괘선 틀 글자 탭(부품 판 .vi-p-kind · 원고 입력 묶음과 같은 문법) / 앱 KindCapsule(홈 surfaceContainer · 고른 칸 surface + outline · 40dp) */
.vi-2-rd{display:flex;align-items:center;gap:10px;min-height:41px;font-size:12.6px;color:var(--i-t1);cursor:pointer}
.vi-2-rd .ic{color:var(--i-t2)}
.vi-2-ra{width:15.8px;height:15.8px;border-radius:50%;border:1.6px solid var(--i-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;margin:0 4px}
.vi-2-ra.on{border-color:var(--i-ac)}.vi-2-ra.on::after{content:"";width:7.9px;height:7.9px;border-radius:50%;background:var(--i-ac)}
.vi-2-kc{display:flex;box-shadow:inset 0 0 0 1px var(--i-hl)}
.vi-2-ks{position:relative;flex:1 1 0;min-width:0;height:31.6px;display:grid;place-items:center;font:400 11px/1 var(--fs);color:var(--i-t2);cursor:pointer;white-space:nowrap}
.vi-2-ks::after{content:"";position:absolute;left:50%;bottom:3px;width:0;height:1.6px;background:var(--i-t1);transform:translateX(-50%);transition:width .15s cubic-bezier(.2,0,0,1)}
.vi-2-ks.on{color:var(--i-t1);font-weight:700}.vi-2-ks.on::after{width:calc(100% - 9px)}
.vi-2-app .vi-2-kc{gap:1.6px;padding:2.4px;border-radius:999px;background:var(--i-sc);box-shadow:none}
.vi-2-app .vi-2-ks{height:31.6px;border-radius:999px;font:600 10.3px/1 var(--fs)}
.vi-2-app .vi-2-ks::after{display:none}
.vi-2-app .vi-2-ks.on{background:var(--i-sf);box-shadow:inset 0 0 0 1px var(--i-ol)}
.vi-2-btns{display:flex;gap:8px;margin-top:16px}.vi-2-btns>*{flex:1}.vi-2-v .vi-2-btns>.vi-2-hx{flex:1 1 0}.vi-2-btns>.vi-2-hx>span{width:100%}
"""
CSS += WIKI_CSS

PAGES, INFO, CATS, CAT_NAME, CAT_IC = W.PAGES, W.INFO, W.CATS, W.CAT_NAME, W.CAT_IC


def wportrait(kind, px):
    return f'<span class="vi-2-pt">{art(kind, px, px)}</span>'


def wbadge(cat, px=25, isz=14):
    return f'<span class="vi-2-bdg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.6)}</span>'


def fav(sz=12):
    return f'<span class="vi-2-fav" aria-label="즐겨찾기">{ic("vi2_starf", sz, 1.2)}</span>'


def wcard(p):
    title, cat, pic, fv, desc, aff = p
    lead = wportrait(pic, 25) if pic else wbadge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    rl = ' data-rl="i"' if I() else ""
    return (f'<div class="vi-2-card" data-k="{cat}"{rl}><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav(12) if fv else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def wchips(sel=None, zero=False):
    n = {c: (0 if zero else sum(1 for p in PAGES if p[1] == c)) for c, _ in CATS}
    out = [f'<span class="vi-2-chip{" on" if sel is None else ""}" data-c="all">전체 {0 if zero else len(PAGES)}</span>']
    for c, name in CATS:
        out.append(f'<span class="vi-2-chip{" on" if sel == c else ""}" data-c="{c}">{ic(CAT_IC[c], 14, 1.6)}{name} {n[c]}</span>')
    return '<div class="vi-2-chipr">' + "".join(out) + "</div>"


def wiki_list_body():
    cards = "".join(wcard(p) for p in PAGES)
    return wrap(tbar("위키", lead="menu")
                + '<div class="vi-2-pg2">' + sfield("이름 · 본문 검색")
                + wchips() + f'<div class="vi-2-grid">{cards}<div class="vi-2-wempty" hidden></div></div></div>'
                + fab("새 문서", attrs='data-fab'))


def wiki_list():
    if I():
        return fig(wiki_list_body(), cls="vi-2-wlist",
                   label="① 기본 — 위키 목록 · 분류 칩 (눌러 보기)",
                   sub="찾기 칸(칸 면 알약) · 분류 칩(앱 FilterChip 그대로 — 고름 = 라일락 테 + 옅은 라일락 면)은 앱 그대로. "
                       "I: 카드의 면 · 테 · 그림자 · 모서리를 걷고 칸마다 위 괘선 하나 — 두 단 신문처럼 읽힌다(자리 · 크기 · 순서 · 글은 앱 카드 그대로, 칸 전체가 누르는 자리). "
                       "위 막대 2단 머리(위 줄 = 프로젝트 이름) + 아래 괘선, 떠 있는 단추 육각. 칩을 누르면 그 분류만, 「국가 0」 → 빈 상태 글.")
    return fig(wiki_list_body(), cls="vi-2-wlist",
               label="「앱 지금」 — 같은 위키 목록(비교용)",
               sub="앱 WikiListScreen: 위 막대 surface 한 줄 · 카드 CvCard(16dp · surface · hairline · 그림자 1dp) · 떠 있는 단추 둥근 네모. 눌러 보기 똑같이 돈다.")


def doc_top(save="저장됨", hook=False, style="", flat=False):
    more = ("vi2_more", "", 'data-w="menu"') if hook else "vi2_more"
    return tbar("에드먼드 그레이", sub="위키 · 인물", lead="back", save=save,
                right=(("vi2_starf", "mk"), ("lock", "ac"), more), style=style, flat=flat)


def whead():
    return ('<div class="vi-2-head">' + wportrait("butler", 57)
            + '<div class="col"><h3>에드먼드 그레이' + fav(14) + '</h3>'
            + '<div class="vi-2-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="vi-2-aff">{ic("shield", 14, 1.6)}소속 <span class="vi-2-lk" style="font-weight:600">궁전 시종단</span></div>'
            + '<div class="vi-2-tags"><span class="vi-2-tag">#집사</span><span class="vi-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        if I():
            h = f'<div class="vi-2-ibh" data-rl="i">{wbadge("person", 24, 15)}<span><small>인물</small><b>에드먼드 그레이</b></span></div>'
        else:
            h = f'<div class="vi-2-ibh">{wbadge("person", 24, 13)}<span><b>에드먼드 그레이</b><small>인물</small></span></div>'
    r = "".join(f'<div class="r"{"" if j == 0 else chr(32) + "data-rl=" + chr(34) + "a" + chr(34)}><i>{k}</i>'
                + (f'<span class="vi-2-lk" style="font-weight:600">{v}</span>' if lk else v) + '</div>' for j, (k, v, lk) in enumerate(rows))
    end = '<i class="end" data-rl="i"></i>' if I() else ""
    return f'<div class="vi-2-ib"><i class="gl" data-rl="a"></i>{h}{r}{end}</div>'


def section(no, title):
    return (f'<div class="vi-2-sec" data-rl="a"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fo">{ic("vi2_fold", 16, 1.6)}</span></div>')


P1 = ('서른 해째 <span class="vi-2-lk">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="vi-2-fn">[1]</span>')


def doc_body_html():
    return ('<div class="vi-2-dc">' + whead() + infobox() + section(1, "개요") + f'<p class="vi-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="vi-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')


def wmenu():
    return ('<div class="vi-2-menu vi-2-wm" style="right:6px;top:66px;width:176px" hidden>'
            + mi("추리 보드에서 보기", "vi2_hub") + mi("프로필 변경", "vi2_acct") + mi("분류 변경", "vi2_cat", attrs='data-w="cat"')
            + mi("보관", "vi2_box", attrs='data-w="arc"') + mi("삭제", "vi2_trash", "dg") + '</div>')


def cat_dialog():
    rows = "".join(f'<div class="vi-2-rd" data-rc="{c}"><span class="vi-2-ra{" on" if c == "person" else ""}"></span>{ic(CAT_IC[c], 18, 1.6)}<span>{n}</span></div>'
                   for c, n in CATS)
    return (f'<div class="vi-2-dlg vi-2-catd" hidden><h4>분류 변경</h4>{rule()}<div style="padding-top:6px">{rows}</div>'
            f'<div class="acts" style="margin-top:8px"><button class="vi-2-tb" data-w="close">닫기</button></div></div>')


def doc_view():
    tst = notice("「에드먼드 그레이」를 보관했어요", "되돌리기", hidden=True)
    b = wrap(doc_top(hook=True) + doc_body_html() + wmenu() + '<div class="v4-dim vi-2-dimin" hidden></div>' + cat_dialog() + tst)
    return fig(b, cls="vi-2-wdoc",
               label="② 메뉴 — 인물 문서 ⋮ → 분류 변경 · 보관 → 괘선 알림 (눌러 보기)",
               sub="위 막대 2단 머리: 앱 부제 「위키 · 인물」(PageDetailScreen.kt 375)을 제목 위로. 머리(초상 72dp · 제목 26sp 명조 · ★ 금 · 한 줄 설명 · 소속 링크 · #태그)는 앱 그대로. "
                   "인포박스 = 괘선 표: 면 · 테 · 둥근 모서리를 걷고 위 2dp 금 선(앱 markLine 그대로) · 줄 사이 괘선 · 아래 괘선, 이름 칸 = meta 글 자간 .08em. "
                   "섹션 번호 「1.」 「2.」 = 큰 가는 숫자(앱 Blocks.kt 270–300 「1.」 글 그대로 · 글꼴만). ⋮ → 메뉴(1dp 테 · 그림자 없음): 추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제(396–425). "
                   "「분류 변경」 → 라디오 창(앱 보라 · 고르면 닫힘) · 「보관」 → 괘선 알림 + 되돌리기(앱은 M3 기본 스낵바, 307). 앱 금 리본(CaseSolvedBand)은 사건 문서를 보관할 때만 나와(304) 인물 문서인 이 그림에는 없다.")


def new_doc_sheet():
    slots = "".join(f'<span class="vi-2-ks{" on" if c == "person" else ""}" data-k="{c}" role="tab">{name}</span>' for c, name in CATS)
    return ('<div class="vi-2-sheet vi-2-nds vi-2-upmv"><span class="hdl"></span>' + sheet_title("새 문서") + '<div class="vi-2-pad" style="margin-top:8px">'
            + f'<div class="vi-2-kc" role="tablist">{slots}</div>'
            + '<div class="vi-2-otf on" style="margin-top:10px"><span class="lb">이름</span><span class="vi-2-cur" style="margin:0 1px 0 0"></span><span class="ph0" data-nm>인물 이름</span></div>'
            + '<div class="vi-2-otf"><span class="lb">한 줄 설명 (선택)</span><span class="ph0" data-sub>예: 견습 항해사</span></div>'
            + f'<div class="vi-2-otf" data-af><span class="lb" data-afl>소속 (선택)</span><span class="ph0">없음</span>{ic("vi2_drop", 18, 1.6)}</div>'
            + '<div class="vi-2-sq" style="padding:6px 0 0" data-fnote hidden>비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div>'
            + '<div class="vi-2-btns">' + btn("취소", "", "ob") + btn("만들기", "off", "bt") + '</div></div></div>')


def wiki_sheet():
    b = wrap(wiki_list_body() + '<div class="v4-dim vi-2-dimmv"></div>' + new_doc_sheet())
    return fig(b, cls="mv vi-2-wsheet",
               label="③ 시트 — 「새 문서」 (종류 눌러 보기)",
               sub="앱 NewDocSheet(core/ui NewDocSheet.kt) 순서 그대로: 제목 「새 문서」 → 종류 → 이름(포커스 = 앱 보라) · 한 줄 설명 (선택) · 소속 (선택) → 취소 / 만들기. "
                   "I: 종류 캡슐(회색 홈 + 흰 칸 40dp)을 원고 입력 묶음 · 부품 판과 같은 괘선 틀 글자 탭으로(고름 = 700 + 밑줄, 높이는 앱 그대로 40dp) · 입력칸 = 칸 면 + 아래 1dp 선(포커스 = 보라 2dp + 보라 라벨) · "
                   "「취소」 보조 육각 · 「만들기」 주 육각(이름이 비면 끔). 분류를 바꾸면 자리 글이 바뀌고 국가 · 장소 · 용어는 소속 칸이 빠지며 세력은 「속한 국가 (선택)」 + 안내 한 줄. " + replay())


def wiki_confirm():
    d = dlg("「에드먼드 그레이」를 삭제할까요?",
            "삭제하면 되돌릴 수 없어요. 다른 문서의 관계와 소속에서도 빠져요. 목록에서 치워 두기만 하려면 「보관」을 쓰세요.", cls="vi-2-dlgmv")
    b = wrap(doc_top() + doc_body_html() + '<div class="v4-dim vi-2-dimmv"></div>' + d)
    return fig(b, cls="mv", label="④ 확인 창 — ⋮ 「삭제」",
               sub="앱 글 그대로(PageDetailScreen.kt 723–735): 「보관」을 권하는 글 · 취소 / 삭제. 창 = 앱 면(surfaceContainer) + 1dp 테 · 모서리 0 · 제목 밑 괘선 · 그림자 없음. "
                   "「취소」 보조 육각 · 「삭제」 오류 색 테 육각(글 700) — 자리는 앱 그대로 오른쪽 아래. 덮개 .32. " + replay())


def wiki_empty():
    em = empty_("아직 위키 문서가 없어요", "오른쪽 아래 + 를 눌러 첫 문서를 만들어 보세요. 인물 · 국가 · 세력 · 장소 · 용어 · 사건으로 나눠 정리할 수 있어요.")
    b = wrap(tbar("위키", lead="menu") + '<div class="vi-2-pg2">' + sfield("이름 · 본문 검색")
             + wchips(zero=True) + f'<div style="padding-top:28px">{em}</div></div>' + fab("새 문서"))
    return fig(b, cls="mv", label="⑤ 빈 상태 — 문서가 없는 위키",
               sub="찾기 칸 · 칩 줄(「전체 0」 …)은 앱 그대로, 격자 자리에 EmptyState(WikiListScreen.kt): 제목 + 앱 글 — 그림 없음. I는 제목 밑 짧은 괘선 하나(들어올 때 그어짐). "
                   "분류만 비면 「아직 국가 문서가 없어요」(①에서 눌러 보기). " + replay())


def doc_lower():
    return ('<div class="vi-2-dc" style="padding-top:0;margin-top:-13px">' + infobox(INFO[3:5])
            + section(2, "연회 다음 날") + '<p class="vi-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p>'
            + '<div class="vi-2-h">각주</div><div class="vi-2-fl" data-rl="a"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="vi-2-h">관계</div>'
            + '<div class="vi-2-rl" data-rl="a"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="vi-2-rl" data-rl="a"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="vi-2-h s">이 문서를 가리키는 관계</div>'
            + '<div class="vi-2-rl" data-rl="a"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="vi-2-h">연루된 사건</div>'
            + '<div class="vi-2-ev" data-rl="a"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '</div>')


def wiki_light():
    tst = notice("「에드먼드 그레이」를 보관했어요", "되돌리기", cls="vi-2-rtmv")
    return fig(wrap(doc_top() + doc_lower() + tst), dark=False, cls="mv",
               label="⑥ 밝게 — 아래로 넘긴 본문 + 괘선 알림",
               sub="앱 밝게: 바탕 #f9f9f9 · 인포박스 끝(괘선 표: 위 2dp 금 선 #A08F7C · 아래 괘선 #d9d9d9) → 마지막 문단 → 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 PageParts.kt 445 · 513 · 540 · EventParts.kt). "
                   "I: 묶음 머리 앞 ◆(meta #6F727A), 관계 줄 38px 사이 괘선은 앱 Hairline 그대로. 각주 번호 · 관계 이름 = 앱 link #3A4A8C, 사건 때 = 앱 금 #76685A. 아래 괘선 알림(괘선 #bbbbbb · 마름모 meta · 되돌리기 보라). " + replay())


def wiki_wide():
    rows = ('<div class="vi-2-h">관계</div>'
            '<div class="vi-2-rl" data-rl="a"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="vi-2-rl" data-rl="a"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="vi-2-h">연루된 사건</div>'
            '<div class="vi-2-ev" data-rl="a"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="vi-2-wl">' + whead() + section(1, "개요") + f'<p class="vi-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<div class="vi-2-h">각주</div><div class="vi-2-fl" data-rl="a"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="vi-2-wr">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    top = doc_top(style="top:0;left:213px", flat=True)
    return wfig(wrap(panel("위키", cur_doc="에드먼드 그레이", scroll=186) + top + left + right), h=570, w=700,
                label="⑦ 펼친 화면 — 패널 + 문서 두 칸 · 920dp",
                sub="문서 칸이 600dp를 넘어야 앱이 두 칸으로 나눈다(PageDetailScreen.kt · Root.kt) — 이 그림은 920dp. 오른쪽 인포박스에서만 머리가 붙는다: "
                    "앱은 금의 옅은 면(markContainer #262319) + 금 분류 글 「인물」 + 금 배지(PageParts.kt 236–266). I는 면을 걷고 머리도 2단 — 위 줄 「인물」(금 · 자간 .08em) / 아래 세리프 이름 + 밑 괘선. "
                    "패널 = 앱 반대 색 띠, 최근 위키 문서의 지금 문서 = 띠 위 진한 글.")


JS_REST = r"""
/* 보드 ① 고르기 · 연결 · 관계 연결 시트 — 「리안」 → 앱 연결 은 줄(원본 WebGL 900ms) · 630ms에 선 + 시트 */
const NEI={c1:['e1','e2'],c2:['e1','e4'],c3:['e2','e3'],c4:['e3'],c5:['e4'],c6:[]};
document.querySelectorAll('.pf.vi-2-blive .ph').forEach(ph=>{
  const bar=ph.querySelector('.vi-2-bar'), lb=ph.querySelector('.vi-2-lb'), sheet=ph.querySelector('.vi-2-rels'), dim=ph.querySelector('.v4-dim'),
        add=ph.querySelector('.vi-2-addb'), inp=ph.querySelector('[data-in]'), val=inp.querySelector('[data-v]'), nl=ph.querySelector('.vi-2-el.new');
  let sel=null, state='';
  const host=ph.querySelector('.vi-2-lkh'), lcv=host&&host.querySelector('canvas.lqo');
  const anchor=()=>{const k=scale(host), r0=host.getBoundingClientRect();[['na','c6'],['nb','c5']].forEach(([a,id])=>{const r=ph.querySelector('.vi-2-n[data-id='+id+']').getBoundingClientRect();
    host.querySelector('[data-a='+a+']').style.cssText='left:'+((r.left-r0.left)/k)+'px;top:'+((r.top-r0.top)/k)+'px;width:'+(r.width/k)+'px;height:'+(r.height/k)+'px';});};
  const show=st=>{state=st;bar.hidden=st!=='picked';lb.hidden=st!=='linking';add.hidden=st==='picked'||st==='linking';dim.hidden=sheet.hidden=st!=='asking';
    if(st==='asking'){reanim(sheet,'vi-2-up');reanim(dim,'vi-2-dimin');} if(st==='linking')reanim(lb,'op');};
  const strong=id=>{ph.querySelectorAll('.vi-2-ln g[data-e]').forEach(g=>g.classList.remove('strong'));ph.querySelectorAll('.vi-2-el').forEach(l=>l.classList.remove('st'));
    if(!id)return;NEI[id].forEach(x=>ph.querySelector('.vi-2-ln g[data-e='+x+']').classList.add('strong'));};
  const unsel=()=>{ph.querySelectorAll('.vi-2-n').forEach(c=>c.classList.remove('on'));sel=null;strong(null);};
  const reset=()=>{ph.classList.remove('linked','named');nl.classList.remove('has');val.textContent='예: 스승';val.className='ph0';inp.classList.remove('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('on'));};
  ph.addEventListener('click',e=>{
    if(state==='moment')return;
    const a=e.target.closest('[data-b]'), c=e.target.closest('.vi-2-n'), r=e.target.closest('[data-rel]');
    if(r){val.textContent=r.dataset.rel;val.className='';inp.classList.add('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('on',x===r));return;}
    if(e.target.closest('[data-cancel]')){show('');unsel();return;}
    if(a){const v=a.dataset.b;
      if(v==='link'&&sel&&sel.dataset.id==='c6'){unsel();show('linking');return;}
      if(v==='save'||v==='bare'){const t=(v==='save'&&val.className!=='ph0')?val.textContent:'';nl.textContent=t;nl.classList.toggle('has',!!t);
        show('');ph.classList.add('named');unsel();return;}
      return;}
    if(state==='asking'){if(!e.target.closest('.vi-2-rels')){show('');reset();}return;}
    if(state==='linking'){if(c&&c.dataset.id==='c5'&&!ph.classList.contains('linked')){unsel();
        if(VI2.rm()||!lcv){ph.classList.add('linked');show('asking');return;}
        /* 앱 LinkMoment 900ms — done .7(630ms)에 선 + 관계 연결 시트 */
        c.classList.add('on');anchor();lb.hidden=true;state='moment';host.classList.add('vi-2-on');let up=false;
        VI2.run(ph,'link',950,t=>{VI2.at(lcv,VI2.sg(t,0,900));if(t>=630&&!up){up=true;ph.classList.add('linked');show('asking');}},
          ()=>{host.classList.remove('vi-2-on');VI2.at(lcv,0);c.classList.remove('on');});}return;}
    if(c){unsel();sel=c;c.classList.add('on');strong(c.dataset.id);
      const memo=c.dataset.kind==='메모', tt=bar.querySelector('.tt'), kd=bar.querySelector('.kd');
      if(kd){tt.textContent=c.dataset.t;kd.textContent=c.dataset.kind;}else tt.textContent=c.dataset.t+' · '+c.dataset.kind;
      bar.querySelector('[data-b=open] span').textContent=memo?'편집':'열기';
      bar.querySelector('[data-b=link]').classList.toggle('off',c.dataset.id!=='c6'||ph.classList.contains('named'));
      show('picked');return;}
    if(e.target.closest('.vi-2-cv')){show('');unsel();if(ph.classList.contains('named'))reset();}
  });
});
/* 보드 ③ 노드 추가 → 문서 노드 */
document.querySelectorAll('.pf.vi-2-bsheet .ph').forEach(ph=>{
  const adds=ph.querySelector('.vi-2-adds'), picks=ph.querySelector('.vi-2-picks'), lab=ph.querySelector('[data-addl]'), addb=ph.querySelector('[data-b=add]'), all=ph.querySelector('[data-all]');
  const rows=[...ph.querySelectorAll('[data-ck]')];
  const sync=()=>{const n=rows.filter(r=>r.classList.contains('on')).length;
    lab.textContent=n?n+'개 추가':'추가';addb.classList.toggle('off',!n);addb.classList.toggle('pr',!!n);all.textContent=n===rows.length?'선택 해제':'전체 선택';};
  const setRow=(r,on)=>{r.classList.toggle('on',on);const k=r.querySelector('.vi-2-ck');k.classList.toggle('on',on);k.innerHTML=on?CK2:'';};
  sync();
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-s=docs]')){adds.hidden=true;picks.hidden=false;reanim(picks,'vi-2-up');return;}
    const r=e.target.closest('[data-ck]'); if(r){setRow(r,!r.classList.contains('on'));sync();return;}
    if(e.target.closest('[data-all]')){const on=!rows.every(x=>x.classList.contains('on'));rows.forEach(x=>setRow(x,on));sync();return;}
    if(e.target.closest('[data-b=x]')||e.target.closest('[data-b=add]')){picks.hidden=true;adds.hidden=false;rows.forEach(x=>setRow(x,false));sync();reanim(adds,'vi-2-up');return;}
  });
  const f=ph.closest('figure'); if(f&&f.querySelector('.rp')) f.querySelector('.rp').addEventListener('click',()=>{picks.hidden=true;adds.hidden=false;rows.forEach(x=>setRow(x,false));sync();});
});

/* 원고 ⑦ 패널의 장 → 앱 장 넘기기 물결(PageWave 960 / 거꾸로 700) — 편집기 칸만 */
document.querySelectorAll('.pf.vi-2-mwide').forEach(f=>{
  const host=f.querySelector('.lqt.vi-2-wv'), A=host.querySelector('.trA'), Bl=host.querySelector('.trB'), cv=host.querySelector('canvas.lqo');
  const pool={};f.querySelectorAll('template[data-vi2tpl]').forEach(t=>{pool[t.dataset.vi2tpl]=t.content.firstElementChild;});pool[1]=A.firstElementChild;
  let cur=1, busy=false;
  const sync=()=>f.querySelectorAll('.vi-2-pd[data-ch]').forEach(r=>r.classList.toggle('cur',+r.dataset.ch===cur));
  const go=j=>{if(busy||j===cur||!pool[j])return;const fwd=j>cur, len=fwd?960:700;busy=true;
    if(VI2.rm()){A.replaceChildren(pool[j]);A.animate([{opacity:0},{opacity:1}],{duration:150});cur=j;busy=false;sync();return;}
    if(fwd)Bl.replaceChildren(pool[j]);else{Bl.replaceChildren(pool[cur]);A.replaceChildren(pool[j]);}
    if(!VI2.at(cv,fwd?0:1))Bl.style.clipPath=fwd?'':'none';
    VI2.run(f,'wave',len,t=>{const p=fwd?t/len:1-t/len;if(!VI2.at(cv,p))Bl.style.clipPath=p>.5?'none':'inset(100% 0 0 0)';},
      ()=>{A.replaceChildren(pool[j]);Bl.replaceChildren();VI2.at(cv,0);Bl.style.clipPath='';cur=j;busy=false;sync();});};
  f.addEventListener('click',e=>{const r=e.target.closest('.vi-2-pd[data-ch]');if(r)go(+r.dataset.ch);});
});
/* 위키 ① 칩 */
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.vi-2-wlist .ph').forEach(ph=>{
  let sel=null;
  const fb=ph.querySelector('[data-fab]'), em=ph.querySelector('.vi-2-wempty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.vi-2-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fb.setAttribute('aria-label',sel?('새 '+NAMES[sel]+' 문서'):'새 문서');
    em.hidden=!!n;
    if(!n) em.innerHTML='<div class="vi-2-empty"><b>아직 '+NAMES[sel]+' 문서가 없어요</b>'+(ph.querySelector('.vi-2-app')?'':'<i class="vi-2-rule vi-2-draw op" data-rl="i"></i>')+'<p>오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.</p></div>';
  });
});
/* 위키 ② ⋮ 메뉴 → 분류 변경 · 보관 */
document.querySelectorAll('.pf.vi-2-wdoc .ph').forEach(ph=>{
  const m=ph.querySelector('.vi-2-wm'), cd=ph.querySelector('.vi-2-catd'), dim=ph.querySelector('.v4-dim'), note=ph.querySelector('.vi-2-rt,.vi-2-snk');
  const shut=()=>{cd.classList.remove('op');reanim(cd,'cl');setTimeout(()=>{cd.hidden=true;dim.hidden=true;cd.classList.remove('cl');},150);};
  ph.addEventListener('click',e=>{
    if(!cd.hidden){const r=e.target.closest('[data-rc]');
      if(r){cd.querySelectorAll('.vi-2-ra').forEach(x=>x.classList.toggle('on',x.parentNode===r));setTimeout(shut,180);return;}
      if(e.target.closest('[data-w=close]')||!e.target.closest('.vi-2-catd'))shut();return;}
    if(e.target.closest('[data-w=cat]')){m.hidden=true;cd.hidden=false;dim.hidden=false;reanim(dim,'vi-2-dimin');reanim(cd,'op');return;}
    if(e.target.closest('[data-w=arc]')){m.hidden=true;showNote(note,4000,null);return;}
    if(e.target.closest('[data-w=menu]')){m.hidden=!m.hidden;if(!m.hidden)reanim(m,'op');return;}
    m.hidden=true;
  });
});
/* 위키 ③ 새 문서 — 종류 */
const SUB={person:'예: 견습 항해사',nation:'예: 등대로 이어진 북쪽 섬나라',faction:'예: 안개 속 항로를 파는 사람들',place:'예: 북해 연합의 큰 항구',term:'예: 안개 속에서 들리는 목소리',event:'예: 겨울 내내 항구가 막힘'};
const AFL={person:'소속 (선택)',faction:'속한 국가 (선택)',event:'상위 사건 (선택)'};
document.querySelectorAll('.pf.vi-2-wsheet .ph').forEach(ph=>{
  const nm=ph.querySelector('[data-nm]'), sub=ph.querySelector('[data-sub]'), af=ph.querySelector('[data-af]'), afl=ph.querySelector('[data-afl]'), fn=ph.querySelector('[data-fnote]');
  ph.addEventListener('click',e=>{
    const t=e.target.closest('.vi-2-nds [data-k]'); if(!t) return; const k=t.dataset.k;
    ph.querySelectorAll('.vi-2-nds [data-k]').forEach(x=>x.classList.toggle('on',x===t));
    nm.textContent=NAMES[k]+' 이름'; sub.textContent=SUB[k];
    af.hidden=!AFL[k]; if(AFL[k]) afl.textContent=AFL[k]; fn.hidden=k!=='faction';
  });
});
"""


BD_REF = [
    ("판 · 노드 · 선 · 이름표", "바꾸지 않음(브리프: 앱 보드 그대로)", "—(단서판 종이 · 사진 · 끝 원 점선은 쓰지 않음)", "점 격자 · 둥근 카드 12dp · 메모 칸 면 · 라일락 실선 + 화살촉 · 각주 점선 · 고름 보라(MapCanvas.kt)"),
    ("위 막대", "면을 걷고 아래 괘선 · 2단 머리(위 줄 = 프로젝트 이름)", "2단 머리 — 5", "≡ · 「추리 보드」 · 목록 보기 아이콘 · 자리"),
    ("아래 막대", "판 · 모서리 · 그림자 · 칸 면을 걷고 화면 폭 바탕 + 위 괘선 · 머리 2단 · 칸 = 아이콘 + 글, 주 칸 = 700 + 밑줄", "괘선 — 4 · 2단 머리 — 5", "칸 다섯 · 순서 · 글 · 끔(없는 문서) · 주 칸 = 「연결」(NodesScreen.kt 421–426 · 739–783)"),
    ("연결 안내", "괘선 알림 모양(위아래 괘선 + 보라 마름모)", "괘선 사이 알림 — 4(「Connecting」 포함)", "글 「「…」과 연결할 노드를 누르세요」 · 「취소」 · 위 자리(721–737)"),
    ("시트 · 창", "모서리 0 · 위 1dp 테 · 제목 밑 괘선 · ◆ 묶음 머리 · 「저장」 「N개 추가」 「제거」 육각 테만", "육각 알약 — 5 · ◆ — 4", "글 · 칩(앱 라일락) · 체크(앱 보라) · 끔 · 단추 자리(mindmap Dialogs.kt 128–318 · NodesScreen.kt 607–645)"),
    ("오른쪽 칸(넓은 창)", "면을 걷고 왼쪽 괘선 · 2단 머리 · 「연결」만 육각, 나머지 글 줄", "2단 머리 · 육각", "할 일 다섯 · 순서 · 「연결 1」 · 관계 이름 수정(SidePane 790–858)"),
    ("떠 있는 단추 · 빈 상태 단추", "육각 테만(안 면 바탕색)", "육각 알약 — 5", "자리 · + · 「문서로 시작」 글(684–716)"),
    ("연결 순간 은 줄", "앱 그대로(원본 WebGL) — I가 바꾸지 않음", "—", "900ms · done .7(630ms)에 선 + 관계 시트(Moments.kt 60 · 69, NodesScreen.kt 194–201)"),
]
BD_SPEC = [
    ("아래 막대", "화면 폭 · 위 6 · 좌우 12dp · 머리 2단(위 줄 11sp · 아래 17sp 명조 700) · 칸 높이 56dp(44px) · 아이콘 22dp · 글 12sp(9.5px)", "앱 면 surface #191919 / #fcfcfc · 위 1dp outline #606060 / #bbbbbb 1dp · 주 칸 밑줄 28 × 1.5dp 1단 글색 · 끔 38%", "앱처럼 고르면 바로(시안은 즉시)"),
    ("연결 안내", "최소 50dp(40px) · 바깥 12dp · 글 14sp 왼쪽 맞춤 · 「취소」 48dp", "바탕 면 · 괘선 outline · 마름모 보라 #C4B8F4 / #4B3AA6", "면 150 + 괘선 300 표준(괘선 알림과 같음)"),
    ("관계 연결 시트", "제목 20sp · 짝 「실버리움 → 리안」 17sp 명조 700 · 입력칸 56dp · 칩 32dp(25px) · 「저장」 육각 48dp", "surface · 위 1dp outline · 입력칸 칸 면 + 밑 1dp(포커스 보라 2dp) · 칩 고름 라일락 테 + 면", "오름 450 / 내림 300(근사) · 제목 괘선 300 · 150 늦게"),
    ("문서 노드 시트", "묶음 머리 14sp(11px) 600 2단 글 자간 .08em + 위 괘선 · 줄 56dp · 체크 18dp · 「N개 추가」 48dp", "체크 보라 · 끔 = 테 hairline + 글 38%", "체크 즉시"),
    ("오른쪽 칸", "폭 290dp · 머리 2단(위 11sp · 아래 22sp) · 「연결」 폭 가득 48dp · 글 줄 48dp(38px)", "바탕 면 · 왼쪽 괘선 hairline · 삭제 = 오류 색", "—"),
]
BD_REVIEW = [
    ("난잡함", "괘선 수", "① 기본 「앱 지금」 0 → I 1(위 막대 아래) · 연결 안내 뜨면 +2 · ② 막대 2 · ③ 시트 2 · ④ 확인 창 2 · ⑤ 빈 상태 2 · ⑥ 밝게 1 · ⑦ 펼친 화면 2", "판 안 선(노드 연결선)은 세지 않음 — 앱 그대로. 걷은 면: 위 막대 surface · 아래 막대 판(모서리 18dp · 그림자 2dp · 칸 면) · 떠 있는 단추 면"),
    ("사용성", "아래 막대 — 면을 걷어도 누를 자리로 읽히나", "칸 55 × 44px(56dp) · 아이콘 22dp + 글 12sp · 주 칸 「연결」 = 700 + 밑줄 · 끔 = 38%", "막대 = 화면 폭 바탕 면이 노드를 가리고 위 괘선이 경계 — 판과 섞이지 않음(②에서 확인)"),
    ("사용성", "연결 안내(열어서 잼)", "281 × 46px · 「취소」 39 × 38px(48dp) · 글 왼쪽 · 마름모 보라 1곳", "앱 보라 테 안내판(LinkBanner)과 자리 · 글 같음"),
    ("사용성", "시트 단추", "「저장」 주 육각 38px(48dp) · 「이름 없이 연결」 글 단추 38px · I 시트 아래 여백 19px(24dp) — 육각이 폰 아래 둥근 모서리에서 19px 떨어짐(스크린숏 확인)", ""),
    ("사용성", "앱 그대로 둔 칸", "「맞추기」 · 「없는 문서 · 정리」 31.6px(40dp) · 칩 25px(32dp)", "앱 값 그대로 — I가 바꾸지 않음"),
    ("사용성", "대비", "막대 위 괘선 outline #606060/#111 3.0(어둡게) · #bbbbbb/#f9f9f9 1.8(밝게 — 3:1 못 미침)", "누를 자리는 괘선이 아니라 칸 글 · 아이콘으로 읽히지만 밝게 경계는 정해 주실 것"),
    ("확인", "누르기", "실버리움 → 연결 → 리안 → 시트 → 칩 「스승」 → 저장 → 선 이름표 「스승」 · 「이름 없이 연결」 → 이름표 없이 선 · 판 누르면 되돌림 · 노드 추가 → 문서 노드 → 체크 2개 「2개 추가」 → 전체 선택 「4개 추가」 「선택 해제」 — 콘솔 오류 0", ""),
]

WK_REF = [
    ("목록 카드", "면 · 테 · 그림자 · 모서리를 걷고 칸마다 위 괘선(두 단)", "괘선 — 4 · 「읽는 것은 아이보리 종이」(4) 대신 글자 위계", "두 칸 격자 · 분류 · 제목 · ★ · 설명 2줄 · 소속 · 순서 · 누르는 자리(WikiListScreen.kt)"),
    ("위 막대", "면을 걷고 아래 괘선 · 2단 머리(문서 = 「위키 · 인물」, 목록 = 프로젝트 이름)", "2단 머리 — 5", "← · 제목 · 저장 상태 · ★ 금 · 자물쇠 · ⋮(PageDetailScreen.kt 372–425)"),
    ("인포박스", "괘선 표 — 면 · 테 · 모서리 걷음, 위 2dp 금 선 + 줄 사이 괘선 + 아래 괘선, 이름 칸 자간 .08em · 넓은 창 머리 = 2단(금 분류 / 세리프 이름)", "큰 가는 숫자 · 2단 머리", "금 선 · 줄 순서 · 링크 · 넓은 창에서만 머리(PageParts.kt 229–290)"),
    ("섹션 머리", "「1.」 번호를 큰 가는 숫자로", "큰 가는 세리프 숫자 — 7", "「1.」 글 · 제목 · 접기 · 아래 Hairline(Blocks.kt 270–300)"),
    ("각주 · 관계 · 사건 머리", "◆ + 세리프 제목", "◆ 글머리 — 4", "순서 · 줄 사이 Hairline · 링크 색 · 사건 때 금(PageParts.kt 445 · 513 · 540)"),
    ("새 문서 시트", "종류 캡슐 → 괘선 틀 글자 탭 · 입력칸 칸 면 + 밑선 · 취소 / 만들기 육각", "육각 알약 — 5", "순서 · 자리 글 · 소속 칸 규칙 · 포커스 보라(core/ui NewDocSheet.kt)"),
    ("메뉴 · 라디오 창 · 확인 창 · 알림", "1dp 테 · 그림자 · 모서리 걷음 · 제목 밑 괘선 · 괘선 알림", "괘선 알림 — 4 · 육각 — 5", "항목 · 라디오 보라 · 글 · 되돌리기(PageDetailScreen.kt 307 · 396–425 · 723–735)"),
    ("찾기 · 칩 · 머리 · 패널", "바꾸지 않음", "—", "찾기 알약 칸 면 · 칩 라일락 · 초상 · 태그 · 반대 색 띠 패널"),
]
WK_SPEC = [
    ("카드 칸(I)", "두 단 · 단 사이 20dp · 칸 위 괘선 1dp · 위 아래 안 여백 11 / 13dp · 제목 17sp 명조 700 · 설명 14sp 2줄", "면 없음 · 괘선 hairline #3a3a3a / #d9d9d9 · 분류 라일락 · ★ 금", "눌림 = 칸에 8% / 6% 덧칠"),
    ("인포박스(괘선 표)", "줄 최소 42dp(33px) · 이름 칸 88dp · 이름 12sp(9.5px) 자간 .08em · 값 14sp", "위 2dp markLine #A08F7C · 줄 사이 · 아래 hairline · 이름 meta · 링크 link", "—"),
    ("섹션 번호", "28sp(22px) Noto Serif KR 400 고정폭 · 제목 18sp 명조 700 · 줄 48dp", "1단 글색 · 아래 hairline(앱)", "—"),
    ("◆ 묶음 머리", "◆ 6dp(5px) · 머리 18sp 명조 700", "◆ meta", "—"),
    ("글자 탭(종류)", "칸 여섯 · 높이 40dp(31.6px, 앱 그대로) · 바깥 1dp hairline 틀 · 글 14sp · 밑줄 칸 폭 − 11dp × 1.6dp", "고름 1단 700 / 안 고름 2단 400", "밑줄 150 표준"),
    ("입력칸(I)", "56dp · 라벨 11sp 칸 안 위 · 값 16sp", "칸 면 #222222 / #f0f0f0 · 아래 1dp 2단 글색 · 포커스 = 보라 2dp + 보라 라벨(accentTextFieldColors 자리)", "포커스 즉시"),
]
WK_REVIEW = [
    ("난잡함", "괘선 수(덮개 아래 흐린 것 포함)", "① 목록 「앱 지금」 0 → I 9(위 막대 1 + 카드 칸 위 괘선 8) · ② 문서 앱 7 + I 2 = 9 · ③ 시트 0 + 10(덮개 아래 카드 포함) · ④ 확인 창 7 + 3 · ⑤ 빈 상태 0 + 2 · ⑥ 밝게 8 + 4 = 12 · ⑦ 펼친 화면 9 + 3 = 12", "가장 많은 화면 = ⑥ 밝게 · ⑦ 펼친 화면(12) — 대부분 앱 Hairline. 목록은 9개지만 카드 8장의 면 · 테 · 그림자 · 둥근 모서리가 사라짐. 칸 사이 세로 괘선은 일부러 안 그음"),
    ("사용성", "카드 — 면을 걷어도 누를 자리로 읽히나", "칸 129 × 122px · 위 괘선 + 분류 · 세리프 제목 700 + 설명 2줄 · 단 사이 16px", "칸 경계가 위 괘선뿐이라 아래 칸과 붙어 보일 수 있음 — 눌림 덧칠로 보완. 판단은 정해 주실 것"),
    ("사용성", "인포박스 괘선 표", "줄 33px(42dp) · 이름 9.5px(12sp) 자간 .08em meta 8.7 / 4.6 · 링크만 누름", "앱도 줄은 누르는 자리 아님(링크만)"),
    ("사용성", "종류 칸(새 문서)", "칸 45 × 31.6px(40dp) — 앱 캡슐과 같은 높이 · 바깥 1dp 괘선 틀 · 고름 = 700 + 밑줄 · 취소 / 만들기 130 × 38px(48dp) 반씩", "여섯 칸 화면 폭 안(글 넘침 없음)"),
    ("사용성", "앱 그대로 둔 칸", "분류 칩 25px(32dp) · 섹션 접기 38px(48dp) · 라디오 줄 41px", "앱 값 그대로"),
    ("사용성", "대비", "주 육각 테 16.3 / 15.5 · 보조 9.1 / 5.6 · 오류 테 #F2B8B5 11.1 · #B3261E 6.2 · 금 분류 #C2AE98 8.8 · #76685A 5.1 · 메뉴 · 창 가장자리 밝게 1.8", "마지막 하나만 3:1 못 미침"),
    ("확인", "누르기", "칩 국가 → 0장 + 「아직 국가 문서가 없어요」 · 인물 → 4장 · + 단추 이름 「새 인물 문서」 · ⋮ → 분류 변경 → 라디오 「장소」 → 닫힘 · ⋮ → 보관 → 괘선 알림 · 종류 세력 → 「속한 국가 (선택)」 + 안내 · 장소 → 소속 칸 빠짐 — 콘솔 오류 0", ""),
]


DIFF_BD = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 판 안(노드 · 선 · 이름표 · 「맞추기」 「없는 문서 · 정리」 테 단추)은 브리프대로 앱 그대로 — I 문법은 막대 · 시트 · 오른쪽 칸에만. '
           '② 아래 막대는 앱의 떠 있는 판(좌우 12dp 띄움 · 18dp 모서리 · 그림자 2dp)을 화면 폭 앱 면(surface) + 위 1dp outline으로 바꿨다 — 판을 걷으면 노드와 칸이 겹쳐 보여, 가림막 면과 괘선 하나로 경계를 만든 것. '
           '③ 연결 안내는 스낵바가 아니지만 「Connecting」 문법(괘선 사이 한 줄)에 맞아 괘선 알림 모양으로, 앱의 보라 테 자리는 가운데 마름모 하나로 남겼다. '
           '④ 앱 연결 순간 은 줄(900ms)은 원본 WebGL로 그대로 돈다 — I는 새 큰 효과를 더하지 않는다. '
           '⑤ 위 막대 위 줄 「은빛 궁전의 밤」은 앱 그 화면에는 없는 글(루트 화면 2단 머리 규칙).</p>')
DIFF_WK = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 카드 면을 걷은 뒤 칸 사이를 세로 괘선으로 나누지 않았다(괘선 수를 줄이려고) — 단 사이 20dp 빈자리가 경계. '
           '② 인포박스 위 2dp 금 선은 앱 상태 색(금)이라 그대로, 넓은 창 머리의 금 면(markContainer)만 걷었다. '
           '③ 분류 칩 · 관계 칩은 앱 FilterChip 그대로(고름 = 라일락 테 + 면 — 앱 상태 색). 테만 있는 칩이라 I 문법과 이미 맞다. '
           '④ 새 문서 종류 캡슐은 부품 판과 같은 괘선 틀 글자 탭으로 — 높이 40dp는 앱 그대로. ⑤ 위키 목록 위 줄 「은빛 궁전의 밤」은 앱 그 화면에는 없는 글(루트 화면 2단 머리 규칙).</p>')


def _section_list():
    return [
        {"id": "vi-manuscript", "nav": "원고", "title": "원고 — 글자와 괘선만, 블록 본문은 그대로",
         "lede": "장 편집기 · 장 목록 · 메뉴 · 시트 · 확인 창 · 빈 상태 · 밝게 · 펼친 화면. 화면 구성 · 글 · 누르는 순서 · 상태 색은 지금 앱 그대로. "
                 "I는 위 막대 · 입력 묶음 · 메뉴 · 시트 · 창의 면 · 그림자 · 둥근 모서리를 걷고 2단 머리 · 괘선 · ◆ · 큰 가는 숫자 · 테만 있는 육각으로 위계를 만든다. "
                 "블록 본문(대사 = 초상 · 이름 · 글, 지침, 장면)은 손대지 않는다. 둘째 장은 같은 화면의 「앱 지금」.",
         "items": [ed_live(), appnow(ed_live), ms_list(), ed_sheet(), ed_confirm(), ms_empty(), ed_light(), ed_wide()],
         "notes": notes(MS_REF, MS_SPEC, MS_REVIEW, DIFF_MS)},
        {"id": "vi-board", "nav": "추리 보드", "title": "추리 보드 — 앱 보드 그대로, 활자는 막대 · 시트 · 오른쪽 칸에만",
         "lede": "판 · 노드 · 선 · 이름표는 지금 앱 MapCanvas 그대로(단서판 종이 · 사진 없음). I 문법은 판 밖에만 — 위 막대 2단 머리 · 아래 막대(면을 걷고 괘선 + 글자 위계) · 연결 안내(괘선) · 시트 · 확인 창 · 오른쪽 칸 · 육각 테만.",
         "items": [board_live(), appnow(board_live), board_menu(), board_sheet(), board_confirm(), board_empty(), board_light(), board_wide()],
         "notes": notes(BD_REF, BD_SPEC, BD_REVIEW, DIFF_BD)},
        {"id": "vi-wiki", "nav": "위키", "title": "위키 — 카드는 괘선 사이 칸으로, 인포박스는 괘선 표로",
         "lede": "목록 · 문서 · 시트 · 확인 창의 구성 · 글 · 순서 · 상태 색은 지금 앱 위키 그대로. I: 카드 면을 걷어 두 단 괘선 칸 · 인포박스를 괘선 표로 · 섹션 번호 큰 가는 숫자 · 묶음 머리 ◆ · 2단 머리 · 육각 테만 · 괘선 알림. "
                 "★ · 인포박스 금 선 · 사건 때는 앱 금, 칩 고름은 앱 라일락, 라디오 · 포커스는 앱 보라.",
         "items": [wiki_list(), appnow(wiki_list), doc_view(), wiki_sheet(), wiki_confirm(), wiki_empty(), wiki_light(), wiki_wide()],
         "notes": notes(WK_REF, WK_SPEC, WK_REVIEW, DIFF_WK) + "<script>(()=>{" + JS_MS + JS_REST + "})();</script>"},
    ]


SECTIONS = _section_list()
