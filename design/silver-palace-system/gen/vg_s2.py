"""4판 변형 G 「가장 가벼운 손길」 — 원고 · 추리 보드 · 위키. 클래스 접두사 vg-2-.

변형 G(4차 묶음 브리프 G 절): 바탕 · 면 · 모서리 · 테 · 그림자 · 상태 색 = 앱 lilac-raven 그대로. 얹는 것은 셋뿐.
1. 2단 머리 — 앱 위 막대에 부제가 있는 화면만(편집기 「원고」 Editor.kt 619–620 · 위키 문서 「위키 · 분류」 PageDetailScreen.kt 376).
   앱은 제목이 위 · 부제가 아래 → G는 부제를 작은 위 줄(11sp → 9px, 자간 .06em, 명조)로 올린다. 루트 화면(장 목록 · 보드 · 위키 목록)은 앱처럼 한 줄.
2. 육각 알약 — 주 단추만: 떠 있는 단추(앱 CvFab 「+」만, Components.kt 160–176) · 시트 주 단추(만들기 · 저장 · N개 추가) · 확인 창 확인 단추.
   색은 그 자리 앱 색 그대로(FAB = surface + hairline · 시트 Button = primary / onPrimary · 삭제 = error 글). 취소 · 칩 · 고르기 막대 · 보내기 · 막대 칸은 앱 모양.
3. 괘선 알림 — 실제 스낵바만(Editor.kt 368 · Manuscript.kt 131 · PageDetailScreen.kt 307): 위아래 1px 괘선 + 가운데 마름모, 되돌리기 = 앱 글자 단추(accent) 앱 자리.
   보드에는 스낵바가 없다(NodesScreen showSnackbar 0건) — 연결 안내(LinkBanner)는 앱 그대로 둔다.
움직임 = 앱 CvMotion(150 · 300 · 450, 표준 / 강조 감속 · 가속) + 새 움직임 하나: 괘선이 가운데에서 양쪽으로 그어짐 300 표준.
각 구역 둘째 장 「앱 지금」은 같은 함수를 G 꺼짐으로 그린 것 — 둘의 차이가 곧 G.

브리프 고정값과 앱 코드가 어긋나는 곳(보고에 적음): 판 #1a1a1a(브리프) vs 앱 surface #191919, 누르는 칸 테 #8c8c8c / #7a7a7a(브리프 3:1) vs 앱 outline #606060 / #bbbbbb,
3단 글 #9a9aa3(브리프) — 앱엔 3단 역할 없음, 패널 줄 48dp · 네모 40dp(앱) = 38px · 32px.
"""
import re

from base import ic, phone, wide, IC
from v4_kit import art, ref_table
import v3_manuscript as M     # 데이터만: BLOCKS · PORTRAIT · CHAPTERS · preview
import v3_wiki as W           # 데이터만: PAGES · INFO · CATS · CAT_NAME · CAT_IC

PREFIX = "vg-2-"
USES_DM = False

_I = {
    "vg2_cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.3 9.5 4.3 4.3 0 0 0 7 18z"/><path d="M9.5 13.5l2 2 3.5-3.5"/>',
    "vg2_sync": '<path d="M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2"/><path d="M19 5v4h-4M5 19v-4h4"/>',
    "vg2_err": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5M12 16.2v.3"/>',
    "vg2_starf": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "vg2_staro": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    "vg2_swap": '<path d="M5 9h13l-4-4M19 15H6l4 4"/>',
    "vg2_up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "vg2_down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "vg2_ins": '<path d="M12 4v10M8 10l4 4 4-4M5 19h14"/>',
    "vg2_send": '<path d="M4 20l17-8L4 4l2.5 8z" fill="currentColor" stroke="none"/>',
    "vg2_noname": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6M4 4l16 16"/>',
    "vg2_padd": '<circle cx="10" cy="8.5" r="3.5"/><path d="M3 20c1-4 4-6 7-6 1.5 0 3 .5 4.2 1.4M18 13v6M15 16h6"/>',
    "vg2_box": '<path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/>',
    "vg2_dash": '<rect x="4" y="4" width="7" height="9" rx="1"/><rect x="13" y="4" width="7" height="5" rx="1"/><rect x="4" y="15" width="7" height="5" rx="1"/><rect x="13" y="11" width="7" height="9" rx="1"/>',
    "vg2_note": '<path d="M4 5h11M4 10h11M4 15h6"/><path d="M14 19l1-3 5-5 2 2-5 5z"/>',
    "vg2_tune": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
    "vg2_fit": '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/><rect x="8" y="8" width="8" height="8" rx="1"/>',
    "vg2_link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "vg2_linkoff": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/><path d="M4 4l16 16"/>',
    "vg2_branch": '<path d="M6 4v16M6 12c6 0 8-3 12-6M6 12c6 0 8 3 12 6"/>',
    "vg2_sup": '<path d="M4 18l8-10M4 8l8 10M16 4h4l-4 5h4"/>',
    "vg2_trash": '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>',
    "vg2_open": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "vg2_file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 16h6"/>',
    "vg2_check": '<path d="M5 12l5 5 9-10"/>',
    "vg2_hist": '<path d="M5 4h10l4 4v12H5z"/><path d="M8 11h8M8 14h8M8 17h5"/>',
    "vg2_cat": '<path d="M12 3l4 7H8z"/><circle cx="7" cy="17" r="3.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
    "vg2_fold": '<path d="M6 15l6-6 6 6"/>',
    "vg2_drop": '<path d="M7 10l5 5 5-5"/>',
    "vg2_edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "vg2_acct": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="10" r="3"/><path d="M6.5 18c1.4-2.2 3.3-3 5.5-3s4.1.8 5.5 3"/>',
    "vg2_hour": '<path d="M7 3h10M7 21h10M8 3c0 5 8 6 8 9s-8 4-8 9M16 3c0 5-8 6-8 9s8 4 8 9"/>',
    "vg2_label": '<path d="M4 6h11l5 6-5 6H4z"/>',
    "vg2_tree": '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>',
    "vg2_x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "vg2_more": '<circle cx="12" cy="5.5" r="1.4" fill="currentColor"/><circle cx="12" cy="12" r="1.4" fill="currentColor"/><circle cx="12" cy="18.5" r="1.4" fill="currentColor"/>',
}
for _k, _v in _I.items():
    IC.setdefault(_k, _v)

# 대비(WCAG, 계산값) — 먹 #111111 위: #eeeeee 16.0 · #b4b4b4 9.0 · #9a9aa3 6.7 · 보라 #C4B8F4 10.3 · link #8FB2F2 8.8 · 금 #C2AE98 8.7 · subtle #BDB6CF 9.4
# 판 #1a1a1a 위: #eeeeee 15.0 · #b4b4b4 8.5 · #9a9aa3 6.3 · link 8.2 / surfaceContainer #222 위: #b4b4b4 7.9 · #F2B8B5 10.1 · #9a9aa3 5.8
# 밝게 #F9F9F9 위: #202020 15.6 · #646464 5.7 · #6b6b6b 5.0 · 보라 #4B3AA6 8.2 · link #3A4A8C 8.0 · 금 #76685A 5.2 / #f0f0f0 위 #646464 5.2 · #B3261E 5.9

CSS = r"""
/* ═════ 4판 변형 G · 원고 · 추리 보드 · 위키 (vg_s2) — 앱 lilac-raven 그대로 + 셋 ═════ */
.pf.v4.vg-2-pg .ph.lt{background:#F9F9F9!important}
.pf .v4-v.vg-2-v{--g-bg:#111111;--g-sf:#1a1a1a;--g-sc:#222222;--g-t1:#eeeeee;--g-t2:#b4b4b4;--g-t3:#9a9aa3;--g-ol:#606060;--g-tap:#8c8c8c;--g-hl:#3a3a3a;
  --g-ac:#C4B8F4;--g-onac:#1E1A36;--g-acc:#251F3D;--g-lk:#8FB2F2;--g-lkc:#283152;--g-sub:#BDB6CF;--g-subc:#24212E;--g-mk:#C2AE98;--g-ml:#A08F7C;--g-mc:#262319;
  --g-band:#eeeeee;--g-onband:#111111;--g-bandv:rgba(17,17,17,.68);--g-acband:#4B3AA6;--g-mkband:#76685A;--g-subband:#6E6491;--g-bandsel:#D7D5E4;--g-glow:#8F72E6;
  --g-pr:#eeeeee;--g-onpr:#111111;--g-err:#F2B8B5;--g-press:rgba(238,238,238,.08);--g-pc:#2a2a2a;--g-dis:rgba(238,238,238,.12);--g-dist:rgba(238,238,238,.38);
  --g-sh1:0 1px 2px rgba(0,0,0,.5),0 1px 3px rgba(0,0,0,.3);--g-sh3:0 2px 6px rgba(0,0,0,.5),0 1px 3px rgba(0,0,0,.35);
  --v4-t1:#eeeeee;--v4-t2:#b4b4b4;--v4-t3:#9a9aa3;color:var(--g-t1);font-family:var(--fs);font-size:11px;line-height:1.45}
.pf .ph.lt .v4-v.vg-2-v,.v4-v.vg-2-v.lt{--g-bg:#F9F9F9;--g-sf:#FFFFFF;--g-sc:#f0f0f0;--g-t1:#202020;--g-t2:#646464;--g-t3:#6b6b6b;--g-ol:#bbbbbb;--g-tap:#7a7a7a;--g-hl:#d9d9d9;
  --g-ac:#4B3AA6;--g-onac:#fcfcfc;--g-acc:#F1EEFB;--g-lk:#3A4A8C;--g-lkc:#ECEEF7;--g-sub:#6E6491;--g-subc:#EFECF6;--g-mk:#76685A;--g-ml:#A08F7C;--g-mc:#F4F1EA;
  --g-band:#202020;--g-onband:#fcfcfc;--g-bandv:rgba(252,252,252,.68);--g-acband:#C4B8F4;--g-mkband:#C2AE98;--g-subband:#BDB6CF;--g-bandsel:#3A3842;--g-glow:#6C46C4;
  --g-pr:#202020;--g-onpr:#fcfcfc;--g-err:#B3261E;--g-press:rgba(32,32,32,.06);--g-pc:#e8e8e8;--g-dis:rgba(32,32,32,.12);--g-dist:rgba(32,32,32,.38);
  --g-sh1:0 1px 2px rgba(0,0,0,.12),0 1px 3px rgba(0,0,0,.08);--g-sh3:0 2px 6px rgba(0,0,0,.14),0 1px 3px rgba(0,0,0,.1);
  --v4-t1:#202020;--v4-t2:#646464;--v4-t3:#6b6b6b}
.vg-2-v [hidden]{display:none!important}
:where(.vg-2-v) button{font:inherit;color:inherit;border:0;background:none;cursor:pointer;padding:0}
.vg-2-pg.mv{border:0;background:none;border-radius:0;overflow:visible}
.vg-2-pg .rp{position:static;display:inline-block;margin-top:6px}
.pf .vg-2-pg .sbar,.pf.vg-2-pg .sbar{position:relative;z-index:5}

/* ── 위 막대 = 앱 CvTopBar(64dp = 50px · surface · 제목 titleLarge 명조 Bold 20sp) ── */
.vg-2-top{position:absolute;left:0;right:0;top:24px;height:50px;display:flex;align-items:center;padding:0 3px;z-index:3;background:var(--g-sf)}
.vg-2-top::before{content:"";position:absolute;left:0;right:0;top:-24px;height:24px;background:var(--g-sf)}
.vg-2-top.flat{top:0}.vg-2-top.flat::before{display:none}
.vg-2-top .ld,.vg-2-top .ib{width:38px;height:38px;display:grid;place-items:center;color:var(--g-t1);flex:none;border-radius:50%;cursor:pointer}
.vg-2-top .ib.mk{color:var(--g-mk)}.vg-2-top .ib.ac{color:var(--g-ac)}
.vg-2-top .tt{flex:1;min-width:0;padding:0 3px;display:flex;flex-direction:column;justify-content:center}
.vg-2-top .tt b{display:block;font:700 15.8px/1.25 var(--fsr);color:var(--g-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-top .tt i{display:block;font:400 9.5px/1.35 var(--fs);font-style:normal;color:var(--g-t2);white-space:nowrap}       /* 앱 부제(아래) */
.vg-2-top .tt small{display:block;font:400 9px/1.3 var(--fsr);color:var(--g-t3);letter-spacing:.06em;margin-bottom:1px;white-space:nowrap}  /* G 2단 머리 위 줄 */
.vg-2-top .sv{display:inline-flex;align-items:center;gap:3px;font:500 9px/1 var(--fs);color:var(--g-t2);flex:none;padding:0 6px;white-space:nowrap}
.vg-2-top .sv.err{color:var(--g-err)}

/* ── 단추 ── 앱 모양: 글자 단추 · 테 단추 · 채운 단추(둥근 알약) / G: 육각 알약(주 단추만) */
.vg-2-v .vg-2-tb{display:inline-flex;align-items:center;justify-content:center;min-height:38px;padding:0 9.5px;font:600 11px/1 var(--fs);color:var(--g-t1);border-radius:999px;cursor:pointer;white-space:nowrap}
.vg-2-tb.ac{color:var(--g-ac)}.vg-2-tb.dg{color:var(--g-err)}
.vg-2-tb:active{background:var(--g-press)}
.vg-2-v .vg-2-ob,.vg-2-v .vg-2-bt{display:inline-flex;align-items:center;justify-content:center;gap:5px;height:38px;padding:0 19px;border-radius:999px;font:600 11px/1 var(--fs);white-space:nowrap;cursor:pointer;box-sizing:border-box}
.vg-2-v .vg-2-ob{border:1px solid var(--g-tap);color:var(--g-t1);background:transparent}
.vg-2-ob.sf{background:var(--g-sf)}
.vg-2-v .vg-2-bt{background:var(--g-pr);color:var(--g-onpr)}
.vg-2-ob.tall,.vg-2-bt.tall{height:38px}
.vg-2-bt.off{background:var(--g-dis);color:var(--g-dist);pointer-events:none}
.vg-2-ob:active{background:var(--g-press)}
.vg-2-v .vg-2-ob,.vg-2-v .vg-2-bt{position:relative}.vg-2-v .vg-2-ob::after,.vg-2-v .vg-2-bt::after{content:"";position:absolute;left:0;right:0;top:-3px;bottom:-3px}  /* 그림 40dp(32px) · 누르는 자리 48dp(38px) — 앱 M3 그대로 */.vg-2-bt:active{filter:brightness(.92)}
/* 육각 알약(G) — 앱 그 자리 색 그대로, 모양만. 양 끝 뾰족 + 안쪽 작은 마름모 점(게임 문법) */
.vg-2-v .vg-2-hx{--b:var(--g-tap);--f:var(--g-sf);--t:var(--g-t1);--d:currentColor;--k:11px;display:inline-block;background:var(--b);padding:1px;flex:none;cursor:pointer;
  clip-path:polygon(var(--k) 0,calc(100% - var(--k)) 0,100% 50%,calc(100% - var(--k)) 100%,var(--k) 100%,0 50%)}
.vg-2-hx>span{position:relative;display:flex;align-items:center;justify-content:center;gap:6px;height:36px;padding:0 26px;box-sizing:border-box;background:var(--f);color:var(--t);font:600 11px/1 var(--fs);white-space:nowrap;
  clip-path:polygon(calc(var(--k) - .5px) 0,calc(100% - var(--k) + .5px) 0,100% 50%,calc(100% - var(--k) + .5px) 100%,calc(var(--k) - .5px) 100%,0 50%)}
.vg-2-hx>span::before,.vg-2-hx>span::after{content:"";position:absolute;top:50%;width:4px;height:4px;margin-top:-2px;background:var(--t);opacity:.42;transform:rotate(45deg)}
.vg-2-hx>span::before{left:calc(var(--k) + 1px)}.vg-2-hx>span::after{right:calc(var(--k) + 1px)}
.vg-2-hx.off>span::before,.vg-2-hx.off>span::after{display:none}
.vg-2-hx.pr{--b:var(--g-pr);--f:var(--g-pr);--t:var(--g-onpr)}
.vg-2-hx.dg{--f:var(--g-sc);--t:var(--g-err)}
.vg-2-hx.off{--b:transparent;--f:var(--g-dis);--t:var(--g-dist);pointer-events:none}
.vg-2-hx.wd{display:block;width:100%}.vg-2-hx.wd>span{width:100%}
.vg-2-hx:active>span{filter:brightness(.9)}
/* 떠 있는 단추 — 앱 CvFab 56dp(44px) · 모서리 16dp · surface + hairline · 그림자 2dp / G: 같은 색의 육각(+만, 점 없음) */
.vg-2-fw{position:absolute;right:13px;bottom:13px;z-index:3;filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.45)) drop-shadow(0 1px 3px rgba(0,0,0,.25))}
.ph.lt .vg-2-fw{filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.16)) drop-shadow(0 1px 3px rgba(0,0,0,.1))}
.vg-2-v .vg-2-fab{width:44px;height:44px;border-radius:12.6px;background:var(--g-sf);box-shadow:inset 0 0 0 1px var(--g-hl);display:grid;place-items:center;color:var(--g-t1);cursor:pointer}
.vg-2-fw .vg-2-hx{--b:var(--g-hl);--f:var(--g-sf);--k:12.6px}
.vg-2-fw .vg-2-hx>span{height:42px;width:42px;padding:0}
.vg-2-fw .vg-2-hx>span::before,.vg-2-fw .vg-2-hx>span::after{display:none}

/* ── 목록 · 찾기 · 빈 상태 ── */
.vg-2-sf{display:flex;align-items:center;gap:9px;height:44px;padding:0 13px;border-radius:999px;background:var(--g-sc);color:var(--g-t2);font-size:12.6px;box-sizing:border-box}
.vg-2-sf .ic{flex:none;color:var(--g-t2)}
.vg-2-sf.on{color:var(--g-t1)}
.vg-2-cur{display:inline-block;width:1px;height:14px;background:var(--g-t1);margin-left:1px;vertical-align:-2px}
.vg-2-sl{font:600 11px/1.3 var(--fs);color:var(--g-t2);padding:16px 13px 5px}
.vg-2-lr{display:flex;align-items:center;gap:11px;min-height:44px;padding:8px 13px;box-sizing:border-box;cursor:pointer}
.vg-2-lr:active{background:var(--g-press)}
.vg-2-lr .ic{color:var(--g-t2);flex:none}
.vg-2-lr .tx{flex:1;min-width:0}
.vg-2-lr .tx b{display:block;font:600 12.6px/1.35 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-lr .tx i{display:block;font-style:normal;font-size:11px;line-height:1.5;color:var(--g-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-lr.pk .tx b{font-weight:400}.vg-2-lr.pk .tx i{font-size:9.5px;line-height:1.4}
.vg-2-hr{height:1px;background:var(--g-hl);margin:0 13px}
.vg-2-empty{display:flex;flex-direction:column;align-items:center;gap:6px;padding:0 25px;text-align:center}
.vg-2-empty>b{font:700 15.8px/1.35 var(--fsr);color:var(--g-t1)}
.vg-2-empty>p{margin:0;font-size:11px;line-height:1.6;color:var(--g-t2)}
.vg-2-empty>.act{margin-top:6px}

/* ── 메뉴(앱 M3 DropdownMenu: 모서리 4dp · 그림자 3dp · 줄 48dp) ── */
.vg-2-menu{position:absolute;z-index:6;min-width:150px;padding:6px 0;border-radius:3px;background:var(--g-sc);box-shadow:var(--g-sh3);transform-origin:50% 0}
.vg-2-menu.sf{background:var(--g-sf)}
.vg-2-menu.upw{transform-origin:50% 100%}
.vg-2-mi{display:flex;align-items:center;gap:9.5px;height:38px;padding:0 13px 0 9.5px;font:400 11px/1 var(--fs);color:var(--g-t1);cursor:pointer;white-space:nowrap}
.vg-2-mi .ico{width:19px;display:grid;place-items:center;color:var(--g-t2);flex:none}
.vg-2-mi .tx{flex:1}
.vg-2-mi .ck{width:19px;display:grid;place-items:center;color:var(--g-ac)}
.vg-2-mi:active,.vg-2-mi.prs{background:var(--g-press)}
.vg-2-mi.off{opacity:.38;pointer-events:none}
.vg-2-mi.dg,.vg-2-mi.dg .ico{color:var(--g-err)}
.vg-2-menu .ml{font:600 9px/1 var(--fs);color:var(--g-t2);padding:8px 13px 5px}
.vg-2-menu hr{border:0;height:1px;background:var(--g-hl);margin:5px 0}

/* ── 아래 시트(앱 M3 ModalBottomSheet: 위 모서리 28dp · 손잡이 32×4dp · surface) · 확인 창(M3 AlertDialog: 28dp · surfaceContainer · 24dp 안 여백) ── */
.vg-2-sheet{position:absolute;left:0;right:0;bottom:0;z-index:5;background:var(--g-sf);border-radius:22px 22px 0 0;padding:0 0 13px;box-sizing:border-box}
.vg-2-sheet .hdl{display:block;width:25px;height:3px;border-radius:2px;background:var(--g-t2);opacity:.4;margin:13px auto 13px}
.vg-2-st{font:700 15.8px/1.3 var(--fsr);color:var(--g-t1);padding:0 16px}
.vg-2-sq{font-size:9.5px;line-height:1.5;color:var(--g-t2);padding:3px 16px 0}
.vg-2-pad{padding:0 16px}
.vg-2-dlg{position:absolute;left:27px;right:27px;top:50%;z-index:6;transform:translateY(-50%);background:var(--g-sc);border-radius:22px;padding:19px 19px 13px;box-sizing:border-box;box-shadow:var(--g-sh3)}
.vg-2-dlg h4{margin:0;font:700 17.4px/1.3 var(--fsr);color:var(--g-t1);word-break:keep-all}
.vg-2-dlg p{margin:12px 0 0;font-size:11px;line-height:1.6;color:var(--g-t2);white-space:pre-line}
.vg-2-dlg .acts{display:flex;justify-content:flex-end;align-items:center;gap:6px;margin-top:18px}
.vg-2-v .v4-dim{z-index:4}

/* ── 알림 ── 앱 CvSnackbar(surface · hairline · 모서리 8dp · 바깥 12dp) / G 괘선 알림(위아래 1px 괘선 + 가운데 마름모) */
.vg-2-snk{position:absolute;left:9.5px;right:9.5px;bottom:9.5px;z-index:6;display:flex;align-items:center;gap:6px;min-height:38px;padding:3px 3px 3px 13px;box-sizing:border-box;
  background:var(--g-sf);border-radius:6px;box-shadow:inset 0 0 0 1px var(--g-hl),var(--g-sh3)}
.vg-2-snk.inv{background:var(--g-band);color:var(--g-onband);box-shadow:var(--g-sh3)}
.vg-2-snk.inv .vg-2-tb.ac{color:var(--g-acband)}
.vg-2-snk b{flex:1;min-width:0;font:400 11px/1.4 var(--fs)}
.vg-2-rt{position:absolute;left:9.5px;right:9.5px;bottom:9.5px;z-index:6;display:flex;align-items:center;gap:6px;min-height:40px;padding:4px 3px 4px 13px;box-sizing:border-box;background:var(--g-sf)}
.vg-2-rt .rl{position:absolute;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--g-ol) 12%,var(--g-ol) 88%,transparent);transform-origin:50% 50%}
.vg-2-rt .rl.t{top:0}.vg-2-rt .rl.b{bottom:0}
.vg-2-rt .rl::after{content:"";position:absolute;left:50%;top:50%;width:4px;height:4px;margin:-2px 0 0 -2px;background:var(--g-t2);transform:rotate(45deg)}
.vg-2-rt b{flex:1;min-width:0;font:400 11px/1.4 var(--fs);color:var(--g-t1);text-align:center;padding:0 8px}

/* ── 움직임 = 앱 CvMotion(표준 .2,0,0,1 · 강조 감속 .05,.7,.1,1 · 강조 가속 .3,0,.8,.15) + 새 것 하나(괘선 그어짐) ── */
@keyframes vg2-fade{from{opacity:0}to{opacity:1}}
@keyframes vg2-sheet{from{transform:translateY(100%)}to{transform:none}}
@keyframes vg2-sheetout{from{transform:none}to{transform:translateY(100%)}}
@keyframes vg2-dlg{from{opacity:0;transform:translateY(-50%) scale(.94)}to{opacity:1;transform:translateY(-50%)}}
@keyframes vg2-dlgout{from{opacity:1}to{opacity:0}}
@keyframes vg2-menu{from{opacity:0;transform:scale(.94)}to{opacity:1;transform:none}}
@keyframes vg2-snk{from{opacity:0;transform:scale(.96)}to{opacity:1;transform:none}}
@keyframes vg2-rule{from{transform:scaleX(0)}to{transform:none}}
.vg-2-v .vg-2-up,.mv.go .vg-2-upmv{animation:vg2-sheet .45s cubic-bezier(.05,.7,.1,1) both}
.vg-2-v .vg-2-down{animation:vg2-sheetout .3s cubic-bezier(.3,0,.8,.15) both}
.vg-2-v .vg-2-dimin,.mv.go .vg-2-dimmv{animation:vg2-fade .2s linear both}
.vg-2-v .vg-2-menu.op{animation:vg2-menu .15s cubic-bezier(.2,0,0,1) both}
.vg-2-v .vg-2-dlg.op,.mv.go .vg-2-dlgmv{animation:vg2-dlg .3s cubic-bezier(.05,.7,.1,1) both}
.vg-2-v .vg-2-dlg.cl{animation:vg2-dlgout .15s cubic-bezier(.3,0,.8,.15) both}
.vg-2-v .vg-2-snk.op,.vg-2-v .vg-2-rt.op{animation:vg2-snk .15s cubic-bezier(.2,0,0,1) both}
.vg-2-v .vg-2-rt.op .rl,.mv.go .vg-2-rtmv .rl{animation:vg2-rule .3s cubic-bezier(.2,0,0,1) both}
.vg-2-v .vg-2-rt.op>b,.vg-2-v .vg-2-rt.op>button,.mv.go .vg-2-rtmv>b,.mv.go .vg-2-rtmv>button{animation:vg2-fade .15s linear .15s both}
body.rm .vg-2-v .vg-2-up,body.rm .mv.go .vg-2-upmv,body.rm .vg-2-v .vg-2-menu.op,body.rm .vg-2-v .vg-2-dlg.op,body.rm .mv.go .vg-2-dlgmv,body.rm .vg-2-v .vg-2-snk.op,body.rm .vg-2-v .vg-2-rt.op{animation:vg2-fade .15s linear both!important}
body.rm .vg-2-v .vg-2-down,body.rm .vg-2-v .vg-2-dlg.cl,body.rm .vg-2-v .vg-2-rt .rl,body.rm .mv.go .vg-2-rtmv .rl,body.rm .vg-2-v .vg-2-rt>b,body.rm .vg-2-v .vg-2-rt>button{animation:none!important}
body.rm .vg-2-v *{transition:none!important}
@media (prefers-reduced-motion:reduce){
 .vg-2-v .vg-2-up,.mv.go .vg-2-upmv,.vg-2-v .vg-2-menu.op,.vg-2-v .vg-2-dlg.op,.mv.go .vg-2-dlgmv,.vg-2-v .vg-2-snk.op,.vg-2-v .vg-2-rt.op{animation:vg2-fade .15s linear both!important}
 .vg-2-v .vg-2-down,.vg-2-v .vg-2-dlg.cl,.vg-2-v .vg-2-rt .rl,.mv.go .vg-2-rtmv .rl,.vg-2-v .vg-2-rt>b,.vg-2-v .vg-2-rt>button{animation:none!important}
 .vg-2-v *{transition:none!important}}

/* ═════ 원고 — 앱 Blocks.kt 그대로(대사 = 판 없는 맨 글 · 지침 = 점선 둥근 상자 · 장면 = 반대 색 띠) ═════ */
.vg-2-bd{position:absolute;left:0;right:0;top:74px;bottom:var(--cb,0px);display:flex;flex-direction:column;justify-content:flex-end;gap:6px;padding:0 13px 9.5px;overflow:hidden}
.vg-2-b{position:relative;flex:none;padding:3px;border-radius:9.5px;touch-action:none;transition:transform .15s cubic-bezier(.2,0,0,1),box-shadow .15s cubic-bezier(.2,0,0,1)}
.vg-2-b.on{box-shadow:inset 0 0 0 1.2px var(--g-ac)}
.vg-2-b.lift{z-index:4;background:var(--g-bg);transform:scale(1.01);box-shadow:0 5px 10px rgba(0,0,0,.45),0 2px 4px rgba(0,0,0,.3)}
.ph.lt .vg-2-b.lift{box-shadow:0 5px 10px rgba(0,0,0,.16),0 2px 4px rgba(0,0,0,.1)}
.vg-2-b.drag{cursor:grabbing;transition:none}
.vg-2-b.gone{display:none}
.vg-2-dl{display:flex;gap:8px;align-items:flex-start}
.vg-2-av{width:28px;height:28px;border-radius:50%;overflow:hidden;flex:none;box-shadow:inset 0 0 0 1px var(--g-hl);background:var(--g-sc);display:grid;place-items:center;font:600 11.8px var(--fsr);color:var(--g-t1)}
.vg-2-av svg.art{display:block;width:100%;height:100%}
.vg-2-dl .cl{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.vg-2-nm{font:600 11px/1.35 var(--fs);color:var(--g-t1)}
.vg-2-tx{font-size:12.6px;line-height:19.7px;color:var(--g-t1)}
.vg-2-dri{border:1.2px dashed var(--g-ol);border-radius:11px;padding:8px 11px;font-size:11px;line-height:16.6px;color:var(--g-t2)}
.vg-2-sci{background:var(--g-band);color:var(--g-onband);padding:9.5px 11px;font:600 12.6px/19px var(--fsr)}
.vg-2-lk{color:var(--g-lk);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
.vg-2-sci .vg-2-lk{color:var(--g-lkband,#3A4A8C)}
.ph.lt .vg-2-sci .vg-2-lk{color:#8FB2F2}
/* 입력 묶음(앱 Composer.kt: surface + hairline 위 · 12/8/12dp) */
.vg-2-cp{position:absolute;left:0;right:0;bottom:0;z-index:2;background:var(--g-sf);box-shadow:inset 0 1px 0 var(--g-hl);padding:6px 9.5px 9.5px;display:flex;flex-direction:column;gap:6px}
.vg-2-ctx{display:flex;align-items:center;gap:6px;min-height:38px;padding-left:9.5px;border-radius:6px;background:var(--g-sc);font:600 11px/1.3 var(--fs);color:var(--g-t1)}
.vg-2-ctx .ic{color:var(--g-t2);flex:none}
.vg-2-ctx b{flex:1;min-width:0;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* 고르기 막대 = 앱 CvSegmented(회색 홈 + 고른 칸만 surface 알약 + hairline + 그림자 1dp, 보라 없음) */
.vg-2-seg{display:flex;gap:2px;width:171px;padding:2.4px;border-radius:999px;background:var(--g-sc);box-sizing:border-box}
.vg-2-seg span{flex:1;height:28px;display:grid;place-items:center;border-radius:999px;font:500 11px/1 var(--fs);color:var(--g-t2);cursor:pointer;transition:background-color .15s cubic-bezier(.2,0,0,1)}
.vg-2-seg span.on{background:var(--g-sf);color:var(--g-t1);font-weight:600;box-shadow:inset 0 0 0 1px var(--g-hl),0 1px 2px rgba(0,0,0,.3)}
.vg-2-ir{display:flex;align-items:flex-end}
.vg-2-slot{width:44px;height:38px;flex:none;position:relative;transition:width .24s cubic-bezier(.2,0,0,1) 60ms}
.vg-2-slot>*{position:absolute;left:0;top:0;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .2s}
.vg-2-who{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1.6px var(--g-ac)}
.vg-2-who .vg-2-av{width:31.6px;height:31.6px;box-shadow:none}
.vg-2-att{width:34px;height:34px;margin:2px;border-radius:50%;display:grid;place-items:center;cursor:pointer;box-shadow:inset 0 0 0 1px var(--g-tap);background:var(--g-sf);color:var(--g-t1);opacity:0;transform:scale(.6)}
.vg-2-cp[data-m=dr] .vg-2-who{opacity:0;transform:scale(.6);pointer-events:none}
.vg-2-cp[data-m=dr] .vg-2-att{opacity:1;transform:none}
.vg-2-cp[data-m=sc] .vg-2-slot{width:0;transition-delay:60ms}
.vg-2-cp[data-m=sc] .vg-2-slot>*{opacity:0;transform:scale(0);pointer-events:none}
.vg-2-fd{flex:1;min-width:0;min-height:38px;display:flex;align-items:center;padding:6px 12.6px;box-sizing:border-box;border-radius:19px;border:1px solid var(--g-tap);background:var(--g-bg);
  font-size:12.6px;line-height:1.5;color:var(--g-t1);transition:border-radius .24s cubic-bezier(.2,0,0,1)}
.vg-2-fd .pt{color:var(--g-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-cp[data-m=dr] .vg-2-fd{border:1.2px dashed var(--g-tap);border-radius:11px}
.vg-2-cp[data-m=sc] .vg-2-fd{border:1.2px solid var(--g-t1);border-radius:0;font-family:var(--fsr);font-weight:600}
.vg-2-send{width:38px;height:38px;border-radius:50%;flex:none;margin-left:6px;display:grid;place-items:center;background:var(--g-sc);color:var(--g-t2)}
.vg-2-send.go{background:var(--g-ac);color:var(--g-onac);cursor:pointer}
.vg-2-menu .vg-2-av{width:22px;height:22px}
/* 장 목록(앱 ChapterRow: 줄 + Hairline · 최소 64dp · 제목 titleMedium 고딕 SemiBold) */
.vg-2-ls{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding-top:3px}
.vg-2-ch{display:flex;align-items:center;min-height:50.5px;padding:8px 3px 8px 13px;box-sizing:border-box;cursor:pointer}
.vg-2-ch:active{background:var(--g-press)}
.vg-2-ch .tx{flex:1;min-width:0}
.vg-2-ch .tx b{display:block;font:600 12.6px/1.4 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-ch .tx i{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-style:normal;font-size:11px;line-height:1.5;color:var(--g-t2)}
.vg-2-ch .mo{width:38px;height:38px;flex:none;display:grid;place-items:center;color:var(--g-t1);cursor:pointer;border-radius:50%}
.vg-2-ch .mo:active{background:var(--g-press)}
.vg-2-ch.gone,.vg-2-ch.gone+.vg-2-hr{display:none}

/* ═════ 펼친 화면 — 프로젝트 패널(앱 ProjectPanel.kt: 반대 색 띠 · 지금 = 보라 막대 3dp + bandSelection 면 · 줄 48dp) ═════ */
.vg-2-pp{position:absolute;left:0;top:0;bottom:0;width:213px;padding:12px 0 6px;display:flex;flex-direction:column;box-sizing:border-box;z-index:3;background:var(--g-band);color:var(--g-onband)}
.vg-2-pp .hd{padding:6px 12px 11px 18px}
.vg-2-pp .hd b{display:block;font:700 15.2px/1.3 var(--fsr)}
.vg-2-pp .hd i{display:block;width:37px;height:1px;background:var(--g-mkband);margin-top:6px}
.vg-2-pp .sq{display:flex;gap:6px;padding:0 12px 9px}
.vg-2-pp .sq span{flex:1;height:31.6px;display:grid;place-items:center;border-radius:9px;color:var(--g-onband);background:rgba(127,127,127,.04);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--g-onband) 16%,transparent)}
.vg-2-pp .sq span.on{color:var(--g-mkband)}
.vg-2-pp .fd{display:flex;align-items:center;gap:8px;height:39.5px;margin:0 12px 8px;padding:0 11px;border-radius:11px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--g-onband) 22%,transparent);font-size:12.2px;color:var(--g-bandv)}
.vg-2-pp .fd .ic{color:var(--g-subband)}
.vg-2-pi{position:relative;display:flex;align-items:center;gap:11px;min-height:38px;margin:1px 8px;padding:0 11px;border-radius:9px;font:600 12.2px/1.2 var(--fs);cursor:pointer}
.vg-2-pi .ic{color:var(--g-subband);flex:none}
.vg-2-pi.cur{background:var(--g-bandsel);font-weight:700}
.vg-2-pi.cur::before{content:"";position:absolute;left:0;top:7.6px;bottom:7.6px;width:2.4px;border-radius:2px;background:var(--g-acband)}
.vg-2-pi.cur .ic{color:var(--g-acband)}
.vg-2-pi .t{margin-left:auto;font:600 9.5px var(--fs);color:var(--g-bandv)}
.vg-2-pl{font:500 9.5px var(--fs);color:var(--g-subband);padding:11px 18px 3px}
.vg-2-pd{display:flex;align-items:center;min-height:31.6px;padding:0 12px 0 18px;font-size:11px;color:var(--g-bandv);cursor:pointer}
.vg-2-pd.cur{color:var(--g-onband)}
.vg-2-pd em{font:600 9.5px var(--fsr);font-style:normal;color:var(--g-mkband);width:20.5px;flex:none}
.vg-2-pd span.tl{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-pd .w{margin-left:6px;width:9.5px;height:9.5px;border-radius:50%;border:1.2px solid var(--g-mkband);box-sizing:border-box;flex:none;background:var(--g-glow);background-clip:content-box;padding:1.2px}
.vg-2-pp .sc2{flex:1;min-height:0;overflow:hidden;margin-top:4px}
.vg-2-pp .ft{margin-top:auto}
.vg-2-ed{position:absolute;left:213px;right:0;top:0;bottom:0;background:var(--g-bg)}

/* ═════ 추리 보드 — 앱 MapCanvas 그대로(점 격자 · 문서 = 둥근 카드 12dp · 메모 = 테 없는 글 상자 · 관계 실선 + 화살촉 · 각주 점선) ═════ */
.vg-2-cv{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;background:var(--g-bg);
  background-image:radial-gradient(circle,var(--g-hl) .7px,transparent 1px);background-size:19px 19px;background-position:9px 9px}
.vg-2-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.vg-2-ln path{fill:none;stroke:var(--g-sub);stroke-width:1.2;stroke-linecap:round}
.vg-2-ln path.ft{stroke-dasharray:4 3.2}
.vg-2-ln polygon{fill:var(--g-sub);stroke:none}
.vg-2-ln .strong path{stroke-width:2}
.vg-2-ln .new{clip-path:inset(0 100% 0 0);transition:clip-path .3s cubic-bezier(.2,0,0,1)}
.ph.linked .vg-2-ln .new{clip-path:inset(0 0 0 0)}
.vg-2-el{position:absolute;transform:translate(-50%,-50%);font:500 9px/1 var(--fs);color:var(--g-lk);background:var(--g-sf);box-shadow:inset 0 0 0 1px var(--g-hl);padding:2px 6px 2.5px;border-radius:999px;white-space:nowrap;z-index:1;pointer-events:none}
.vg-2-el.st{font-weight:700}
.vg-2-el.new{opacity:0;transition:opacity .15s}
.ph.named .vg-2-el.new.has{opacity:1}
.vg-2-n{position:absolute;display:flex;align-items:center;gap:8px;padding:0 9.5px;box-sizing:border-box;border-radius:9.5px;background:var(--g-sf);box-shadow:inset 0 0 0 1px var(--g-ol);cursor:pointer;z-index:1}
.vg-2-n .ic{color:var(--g-t2);flex:none}
.vg-2-n .c{min-width:0}
.vg-2-n b{display:block;font:700 11.9px/15px var(--fsr);color:var(--g-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-n i{display:block;font-style:normal;font:500 9px/1.3 var(--fs);color:var(--g-t2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-n.memo{display:block;padding:8px 9.5px;border-radius:6px;background:var(--g-sc);box-shadow:none;font-size:11px;line-height:16.6px;color:var(--g-t1)}
.vg-2-n.on{background:var(--g-acc);box-shadow:inset 0 0 0 1.6px var(--g-ac)}
.vg-2-n.miss{background:var(--g-sf);box-shadow:none;outline:1px dashed var(--g-ol);outline-offset:-1px}
.vg-2-n.miss b{color:var(--g-t2)}
.vg-2-n.drag{z-index:3;transform:translate(6px,-6px);box-shadow:inset 0 0 0 1.6px var(--g-ac),0 4px 10px rgba(0,0,0,.4)}
.vg-2-tr{position:absolute;left:9.5px;right:9.5px;top:6px;display:flex;align-items:center;z-index:2}
.vg-2-tr .sp{flex:1}
.vg-2-tr .vg-2-ob{padding:0 9.5px;gap:5px}
/* 연결 안내 = 앱 LinkBanner(surfaceContainer · 모서리 12dp · 보라 1dp 테) */
.vg-2-lb{position:absolute;left:9.5px;right:9.5px;top:9.5px;z-index:3;display:flex;align-items:center;padding:0 3px 0 11px;min-height:40px;border-radius:9.5px;background:var(--g-sc);box-shadow:inset 0 0 0 1px var(--g-ac);font-size:11px;line-height:1.45}
.vg-2-lb span{flex:1}
/* 아래 막대 = 앱 SelectionBar(surface · 모서리 18dp · hairline · 그림자 2dp · 칸 56dp 14dp 모서리 · 주 칸 primary) */
.vg-2-bar{position:absolute;left:9.5px;right:9.5px;bottom:9.5px;z-index:3;padding:6px;border-radius:14px;background:var(--g-sf);box-shadow:inset 0 0 0 1px var(--g-hl),var(--g-sh1)}
.vg-2-bar .hd{font:600 11px/1.3 var(--fs);color:var(--g-t1);padding:2px 5px 5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-bar .rw{display:flex;gap:3px}
.vg-2-ac{flex:1;min-height:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;border-radius:11px;background:var(--g-sc);font:500 9px/1.2 var(--fs);color:var(--g-t1);cursor:pointer}
.vg-2-ac.pr{background:var(--g-pr);color:var(--g-onpr)}
.vg-2-ac.off{color:var(--g-dist);pointer-events:none}
.vg-2-ac:active{filter:brightness(1.15)}
.vg-2-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}
.vg-2-chip{display:inline-flex;align-items:center;gap:5px;height:25px;padding:0 12px;border-radius:6px;box-shadow:inset 0 0 0 1px var(--g-tap);font:600 11px/1 var(--fs);color:var(--g-t2);white-space:nowrap;cursor:pointer;box-sizing:border-box;margin:6.5px 0}
.vg-2-chip{position:relative}.vg-2-chip::after{content:"";position:absolute;left:0;right:0;top:-6.5px;bottom:-6.5px}
.vg-2-chip .ic{color:var(--g-t2)}
.vg-2-chip.on{background:var(--g-subc);box-shadow:inset 0 0 0 1px var(--g-sub);color:var(--g-sub)}
.vg-2-chip.on .ic{color:var(--g-sub)}
.vg-2-pair{display:flex;align-items:center;gap:8px;font:600 12.6px/1.3 var(--fs);color:var(--g-t1);margin-top:6px}
.vg-2-pair i{font-style:normal;color:var(--g-t2)}
.vg-2-ft{display:flex;align-items:center;justify-content:space-between;margin-top:8px}
.vg-2-ck{width:14.2px;height:14.2px;border:1.6px solid var(--g-t2);border-radius:2px;display:grid;place-items:center;flex:none;color:var(--g-onac);box-sizing:border-box;margin:0 4px}
.vg-2-ck.on{background:var(--g-ac);border-color:var(--g-ac)}
.vg-2-lr .vg-2-ck .ic{color:var(--g-onac)}
.vg-2-side{position:absolute;right:0;top:50px;bottom:0;width:229px;background:var(--g-sf);box-shadow:inset 1px 0 0 var(--g-hl);box-sizing:border-box;z-index:2;overflow:hidden}
.vg-2-side .shd{display:flex;gap:9.5px;align-items:center;padding:13px}
.vg-2-side .shd .ic{color:var(--g-t2);flex:none}
.vg-2-side .shd b{display:block;font:700 17.4px/1.25 var(--fsr)}.vg-2-side .shd small{display:block;font-size:9.5px;color:var(--g-t2);margin-top:2px}
.vg-2-side .acol{display:grid;gap:5px;padding:0 9.5px}
.vg-2-side .acol>*{width:100%}
.vg-2-cn{display:flex;align-items:center;min-height:38px;margin:0 3px 0 13px;box-shadow:inset 0 1px 0 var(--g-hl);font-size:11px;gap:2px}
.vg-2-cn .a{width:16px;color:var(--g-t2)}.vg-2-cn .t{flex:1;font-weight:600}.vg-2-cn .l{font-size:9.5px;color:var(--g-lk)}
.vg-2-cn .e{width:38px;height:38px;display:grid;place-items:center;color:var(--g-t1);flex:none}

/* ═════ 위키 — 앱 WikiListScreen · PageDetailScreen 그대로 ═════ */
.vg-2-pg2{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:3px 13px 0}
.vg-2-chipr{display:flex;gap:5px;overflow-x:auto;scrollbar-width:none;margin:2px -13px 2px;padding:0 13px}
.vg-2-chipr::-webkit-scrollbar{display:none}
.vg-2-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding-bottom:12px}
.vg-2-card{padding:9.5px;display:flex;flex-direction:column;gap:3px;box-sizing:border-box;border-radius:12.6px;background:var(--g-sf);box-shadow:inset 0 0 0 1px var(--g-hl),0 1px 1px rgba(0,0,0,.25);cursor:pointer}
.ph.lt .vg-2-card{box-shadow:inset 0 0 0 1px var(--g-hl),0 1px 1px rgba(0,0,0,.06)}
.vg-2-card:active{background:var(--g-press)}
.vg-2-card .hd{display:flex;align-items:center;gap:6px;font:500 9.5px var(--fs);color:var(--g-sub)}
.vg-2-card .ti{display:flex;align-items:center;gap:3px;font:700 13.4px/18px var(--fsr);color:var(--g-t1);margin-top:2px}
.vg-2-card .ti span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-card .ds{font-size:11px;line-height:16.6px;color:var(--g-t2);height:33.2px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.vg-2-card .af{display:flex;align-items:center;gap:3px;font:500 9.5px var(--fs);color:var(--g-t2);height:16px}
.vg-2-pt{flex:none;line-height:0;border-radius:50%;overflow:hidden;box-shadow:0 0 0 1px var(--g-hl)}
.vg-2-pt svg.art{display:block}
.vg-2-bdg{flex:none;display:grid;place-items:center;border-radius:6px;box-shadow:inset 0 0 0 1px var(--g-hl);color:var(--g-t2);box-sizing:border-box}
.vg-2-fav{color:var(--g-mk);flex:none;display:inline-grid}
.vg-2-wempty{grid-column:1/-1;padding:24px 0 0}
.vg-2-dc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow:hidden;padding:13px 13px 0}
.vg-2-head{display:flex;gap:12.6px;align-items:flex-start}
.vg-2-head .col{flex:1;min-width:0;display:flex;flex-direction:column;gap:4.7px}
.vg-2-head h3{margin:0;word-break:keep-all;display:flex;align-items:center;gap:4.7px;font:700 20.5px/1.25 var(--fsr);color:var(--g-t1)}
.vg-2-sb{font-size:12.6px;line-height:1.55;color:var(--g-t2)}
.vg-2-aff{display:flex;align-items:center;gap:5px;min-height:30px;font-size:11px;color:var(--g-t2)}
.vg-2-tags{display:flex;gap:5px;flex-wrap:wrap}
.vg-2-tag{font-size:9.5px;color:var(--g-sub);box-shadow:inset 0 0 0 1px var(--g-hl);padding:2px 8px;border-radius:6px}
.vg-2-ib{position:relative;margin-top:12.6px;overflow:hidden;border-radius:12.6px;background:var(--g-sf);box-shadow:inset 0 0 0 1px var(--g-hl)}
.vg-2-ib::before{content:"";position:absolute;left:0;right:0;top:0;height:1.6px;background:var(--g-ml);z-index:1}
.vg-2-ib .r{display:flex;align-items:center;min-height:33px;margin:0 11px;box-shadow:inset 0 1px 0 var(--g-hl);font-size:11px;color:var(--g-t1)}
.vg-2-ib .r:first-of-type{box-shadow:none}
.vg-2-ib .r i{font-style:normal;font-size:9.5px;color:var(--g-t2);width:66px;flex:none}
.vg-2-ibh{display:flex;align-items:center;gap:8px;padding:9.5px 11px;background:var(--g-mc);box-shadow:inset 0 -1px 0 var(--g-hl)}
.vg-2-ibh b{display:block;font:700 15.8px/1.25 var(--fsr);color:var(--g-t1)}
.vg-2-ibh small{display:block;font:600 9.5px var(--fsr);color:var(--g-mk);margin-top:1px}
.vg-2-ibh .vg-2-bdg{color:var(--g-mk)}
.vg-2-sec{display:flex;align-items:center;min-height:38px;margin-top:12px;box-shadow:inset 0 -1px 0 var(--g-hl);font:700 14.2px/1.3 var(--fsr);color:var(--g-t1)}
.vg-2-sec .no{margin-right:6px;color:var(--g-t2)}.vg-2-sec .tx{flex:1}
.vg-2-sec .fo{width:38px;height:38px;display:grid;place-items:center;color:var(--g-t2);margin-right:-9px}
.vg-2-pp2{font-size:12.6px;line-height:19.7px;color:var(--g-t1);margin:8px 0 0}
.vg-2-fn{color:var(--g-lk);font-size:9px;vertical-align:super;font-weight:600}
.vg-2-h{font:700 14.2px/1.3 var(--fsr);color:var(--g-t1);margin:16px 0 4px}
.vg-2-h.s{font-size:12.6px;color:var(--g-t2);margin-top:10px}
.vg-2-fl{display:flex;gap:6px;font-size:11px;line-height:1.5;color:var(--g-t1);padding:6px 0;box-shadow:inset 0 1px 0 var(--g-hl)}
.vg-2-fl b{color:var(--g-lk);font-weight:600;width:24px;flex:none}
.vg-2-rl{display:flex;align-items:center;min-height:38px;box-shadow:inset 0 1px 0 var(--g-hl);gap:10px;cursor:pointer}
.vg-2-rl .n{flex:1;font:600 11.8px var(--fs);color:var(--g-t1);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vg-2-rl .l{font-size:11px;color:var(--g-lk)}
.vg-2-ev{display:flex;gap:8px;min-height:38px;box-shadow:inset 0 1px 0 var(--g-hl);padding:7px 0;align-items:flex-start;box-sizing:border-box}
.vg-2-ev .t{width:76px;flex:none;font-size:11px;font-weight:600;color:var(--g-mk);line-height:1.4}
.vg-2-ev .n{font:600 11.8px/1.3 var(--fs);color:var(--g-t1)}
.vg-2-ev .n small{display:block;font:400 9.5px var(--fs);color:var(--g-t2);margin-top:2px}
.vg-2-wl{position:absolute;left:213px;top:50px;bottom:0;right:196px;overflow:hidden;padding:13px 16px 0 18px}
.vg-2-wr{position:absolute;right:0;top:50px;bottom:0;width:196px;padding:12px 12px 0 4px;overflow:hidden;box-sizing:border-box}
.vg-2-wr .vg-2-ib{margin-top:0}
.vg-2-wr .vg-2-h{margin:12px 0 2px}
/* 분류 변경 라디오(앱 보라) · 새 문서 종류 캡슐(앱 KindCapsule: surfaceContainerHigh 홈 · 고른 칸 surface + outline · 40dp) · 입력칸(OutlinedTextField 56dp · 모서리 4dp) */
.vg-2-rd{display:flex;align-items:center;gap:10px;min-height:41px;font-size:12.6px;color:var(--g-t1);cursor:pointer}
.vg-2-rd .ic{color:var(--g-t2)}
.vg-2-ra{width:15.8px;height:15.8px;border-radius:50%;border:1.6px solid var(--g-t2);box-sizing:border-box;display:grid;place-items:center;flex:none;margin:0 4px}
.vg-2-ra.on{border-color:var(--g-ac)}.vg-2-ra.on::after{content:"";width:7.9px;height:7.9px;border-radius:50%;background:var(--g-ac)}
.vg-2-kc{display:flex;gap:1.6px;padding:2.4px;border-radius:999px;background:var(--g-sc)}
.vg-2-ks{flex:1 1 0;min-width:0;height:31.6px;display:grid;place-items:center;border-radius:999px;font:600 10.3px/1 var(--fs);color:var(--g-t2);cursor:pointer;white-space:nowrap}
.vg-2-ks.on{background:var(--g-sf);color:var(--g-t1);box-shadow:inset 0 0 0 1px var(--g-ol)}
.vg-2-otf{position:relative;display:flex;align-items:center;gap:6px;min-height:44px;padding:0 12.6px;border-radius:3px;box-shadow:inset 0 0 0 1px var(--g-tap);font-size:12.6px;color:var(--g-t1);box-sizing:border-box;margin-top:13px}
.vg-2-otf .lb{position:absolute;left:9px;top:-6px;padding:0 3px;font-size:9.5px;line-height:12px;color:var(--g-t2);background:var(--g-sf)}
.vg-2-otf .ph0{color:var(--g-t2)}
.vg-2-otf.on{box-shadow:inset 0 0 0 1.6px var(--g-ac)}.vg-2-otf.on .lb{color:var(--g-ac)}
.vg-2-otf .ic{margin-left:auto;color:var(--g-t2)}
.vg-2-btns{display:flex;gap:8px;margin-top:16px}.vg-2-btns>*{flex:1}.vg-2-btns>.vg-2-hx>span{width:100%}
.vg-2-q{font-size:9.5px;line-height:1.5;color:var(--g-t2);margin-top:6px}
"""

# ───────── 공통 ─────────
_MODE = {"g": True}


def G():
    return _MODE["g"]


def appnow(fn, *a, **k):
    """같은 함수를 G 꺼짐(앱 그대로)으로 그린다."""
    _MODE["g"] = False
    try:
        return fn(*a, **k)
    finally:
        _MODE["g"] = True


SAVE = {"저장됨": ("vg2_cloud", ""), "저장 중": ("vg2_sync", ""), "저장 실패": ("vg2_err", "err")}


def save_html(state="저장됨"):
    i, c = SAVE[state]
    return f'<span class="sv{(" " + c) if c else ""}">{ic(i, 13, 1.6)}{state}</span>'


def tbar(title, sub="", lead="menu", right=(), save="저장됨", style="", flat=False):
    """앱 CvTopBar — 부제가 있으면 앱은 제목 아래, G는 제목 위 작은 줄(2단 머리)."""
    ld = f'<span class="ld">{ic(lead, 19, 1.6)}</span>' if lead else '<span style="width:9.5px"></span>'
    if sub:
        tt = (f'<small>{sub}</small><b>{title}</b>') if G() else (f'<b>{title}</b><i>{sub}</i>')
    else:
        tt = f'<b>{title}</b>'
    sv = save_html(save) if save else ""
    rt = ""
    for r in right:
        r = tuple(r) if isinstance(r, tuple) else (r,)
        name, cls, attrs = r[0], (r[1] if len(r) > 1 else ""), (r[2] if len(r) > 2 else "")
        rt += f'<span class="ib{(" " + cls) if cls else ""}" {attrs}>{ic(name, 19, 1.6)}</span>'
    st = f' style="{style}"' if style else ""
    return f'<div class="vg-2-top{" flat" if flat else ""}"{st}>{ld}<span class="tt">{tt}</span>{sv}{rt}</div>'


def fab(label="새 문서", attrs="", cls=""):
    """앱 CvFab(+만 보임 · 이름은 읽어 주기) / G 육각(같은 색)."""
    i = ic("plus", 21, 1.7)
    if G():
        inner = f'<button class="vg-2-hx" aria-label="{label}" {attrs}><span>{i}</span></button>'
    else:
        inner = f'<button class="vg-2-fab" aria-label="{label}" {attrs}>{i}</button>'
    return f'<span class="vg-2-fw{(" " + cls) if cls else ""}">{inner}</span>'


def main_btn(label, kind="pr", attrs="", cls="", icon=None):
    """주 단추 — 앱: 채운 알약(Button) 또는 글자 단추(확인 창) / G: 같은 색의 육각."""
    i = ic(icon, 15, 1.6) if icon else ""
    if G():
        return f'<button class="vg-2-hx {kind}{(" " + cls) if cls else ""}" {attrs}><span>{i}{label}</span></button>'
    if kind == "dg":
        return f'<button class="vg-2-tb dg{(" " + cls) if cls else ""}" {attrs}>{label}</button>'
    return f'<button class="vg-2-bt tall{(" " + cls) if cls else ""}" {attrs}>{i}{label}</button>'


def notice(text, action=None, style="", hidden=False, inverse=False, cls=""):
    """스낵바 — 앱 CvSnackbar(surface + hairline · 8dp) 또는 M3 기본(위키: inverseSurface) / G 괘선 알림."""
    st = f' style="{style}"' if style else ""
    h = " hidden" if hidden else ""
    ac = f'<button class="vg-2-tb ac" data-undo>{action}</button>' if action else ""
    if G():
        return f'<div class="vg-2-rt{" act" if action else ""}{(" " + cls) if cls else ""}"{st}{h}><i class="rl t"></i><i class="rl b"></i><b>{text}</b>{ac}</div>'
    return f'<div class="vg-2-snk{" inv" if inverse else ""}{(" " + cls) if cls else ""}"{st}{h}><b>{text}</b>{ac}</div>'


def fig(body, dark=True, cls="", label="", sub=""):
    now = "" if G() else " vg-2-now"
    return phone(body, "ink", dark, cls=f"v4 v4g-ink vg-2-pg{now}{(' ' + cls) if cls else ''}", label=label, sub=sub)


def wfig(body, label, sub, h=460, dark=True, cls="", w=640):
    return wide(body, "ink", dark, label=label, sub=sub, h=h, w=w).replace(
        'class="pf wide"', f'class="pf wide v4 v4g-ink vg-2-pg{(" " + cls) if cls else ""}"', 1)


def wrap(inner, cls=""):
    return f'<div class="v4-v v4-s vg-2-v{(" " + cls) if cls else ""}">{inner}</div>'


def mi(label, icon, cls="", attrs="", end=""):
    return (f'<div class="vg-2-mi{(" " + cls) if cls else ""}" {attrs}><span class="ico">{ic(icon, 17, 1.6)}</span>'
            f'<span class="tx">{label}</span>{end}</div>')


def lrow(title, sub="", icon=None, attrs="", lead=""):
    ico = lead or (ic(icon, 19, 1.6) if icon else "")
    sb = f"<i>{sub}</i>" if sub else ""
    return f'<div class="vg-2-lr" {attrs}>{ico}<span class="tx"><b>{title}</b>{sb}</span></div>'


def dlg(title, body, ok="삭제", hidden=False, cls=""):
    h = " hidden" if hidden else ""
    return (f'<div class="vg-2-dlg{(" " + cls) if cls else ""}"{h}><h4>{title}</h4><p data-pv>{body}</p><div class="acts">'
            f'<button class="vg-2-tb" data-a="no">취소</button>{main_btn(ok, "dg", attrs="data-a=yes")}</div></div>')


def empty_(title, body, action=""):
    a = f'<div class="act">{action}</div>' if action else ""
    return f'<div class="vg-2-empty"><b>{title}</b><p>{body}</p>{a}</div>'


def sfield(ph, on=False, val=None, style=""):
    st = f' style="{style}"' if style else ""
    body = f'<span>{val}<span class="vg-2-cur"></span></span>' if val else f"<span>{ph}</span>"
    return f'<div class="vg-2-sf{" on" if on else ""}"{st}>{ic("search", 18, 1.6)}{body}</div>'


def replay():
    return '<button class="rp" type="button">다시 보기</button>'


def table(rows):
    return ref_table(rows, head=("항목", "G", "게임 근거(화면 · 횟수)", "앱에서 그대로 둔 것"))


def spec_table(rows):
    return ref_table(rows, head=("부품", "크기(dp · sp → 300 틀 px)", "색 · 선 · 모서리", "움직임(ms · 이징) · 상태"))


def review_table(rows):
    return ref_table(rows, head=("갈래", "항목", "결과", "비고"))


def notes(ref, sp, rv, extra=""):
    return ('<h3 style="margin-top:20px">항목별 — G · 게임 근거 · 앱에서 그대로 둔 것</h3>' + table(ref)
            + '<h3 style="margin-top:16px">사양 — Compose로 옮길 값</h3>' + spec_table(sp)
            + '<h3 style="margin-top:16px">검토 — 사용성 · 난잡함</h3>' + review_table(rv) + extra)


def panel(cur_dest="원고", cur_ch=None, cur_doc=None, scroll=0):
    """프로젝트 패널 — 앱 ProjectPanel.kt 104–215 그대로(G는 바꾸지 않음): 반대 색 띠, 지금 = 보라 막대 3dp + bandSelection, 장 번호 = 금 숫자."""
    def item(icon, label, end=""):
        c = " cur" if label == cur_dest else ""
        return f'<div class="vg-2-pi{c}">{ic(icon, 17, 1.6)}<span>{label}</span>{end}</div>'
    chs = "".join(f'<div class="vg-2-pd{" cur" if i == cur_ch else ""}"><em>{i + 1}</em><span class="tl">{t}</span>'
                  f'{"<span class=w aria-label=\"쓰는 중\"></span>" if i == 1 else ""}</div>'
                  for i, (t, _) in enumerate(M.CHAPTERS))
    docs = "".join(f'<div class="vg-2-pd{" cur" if t == cur_doc else ""}"><span class="tl">{t}</span></div>'
                   for t in ("에드먼드 그레이", "은 식기 도난", "실버리움", "식기장", "마거릿 인"))
    return ('<div class="vg-2-pp"><div class="hd"><b>은빛 궁전의 밤</b><i></i></div>'
            f'<div class="sq"><span>{ic("book", 16, 1.6)}</span><span>{ic("set", 16, 1.6)}</span><span class="on">{ic("vg2_starf", 15, 1.2)}</span></div>'
            f'<div class="fd">{ic("search", 16, 1.6)}<span>이 프로젝트 검색</span></div>'
            + item("vg2_dash", "개요") + item("vg2_note", "원고") + item("vg2_tree", "추리 보드") + item("wiki", "위키")
            + item("vg2_staro", "즐겨찾기", '<span class="t">2</span>')
            + f'<div class="sc2"><div style="margin-top:-{scroll}px"><div class="vg-2-pl">장</div>{chs}<div class="vg-2-pl">최근 위키 문서</div>{docs}</div></div>'
            + f'<div class="ft">{item("vg2_tune", "앱 설정")}</div></div>')


# ═════════════════════ 원고 ═════════════════════
BLOCKS = M.BLOCKS
PORTRAIT = M.PORTRAIT


def av(name, size=None):
    kind = PORTRAIT.get(name)
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    inner = art(kind, 30, 30) if kind else (name or "?")[0]
    return f'<span class="vg-2-av"{st}>{inner}</span>'


def linked(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="vg-2-lk">\1</span>', t)


def block(b, cls=""):
    bid, t, who, text = b
    pv = M.preview(b).replace('"', "&quot;")
    if t == "dl":
        inner = (f'<div class="vg-2-dl">{av(who)}<div class="cl"><span class="vg-2-nm">{who}</span>'
                 f'<div class="vg-2-tx">{linked(text)}</div></div></div>')
    elif t == "dr":
        inner = f'<div class="vg-2-dri">{linked(text)}</div>'
    else:
        inner = f'<div class="vg-2-sci">{linked(text)}</div>'
    return f'<div class="vg-2-b{(" " + cls) if cls else ""}" data-id="{bid}" data-t="{t}" data-pv="{pv}">{inner}</div>'


def body_blocks(cb, sel=None, style="", top=74, only=None):
    out = []
    for b in BLOCKS:
        if only and b[0] not in only:
            continue
        out.append(block(b, "on" if b[0] == sel else ""))
    return f'<div class="vg-2-bd" style="--cb:{cb}px;top:{top}px;{style}">{"".join(out)}</div>'


def ed_head(title="사라진 은 식기", save="저장됨", style="", flat=False):
    return tbar(title, sub="원고", lead="back", save=save, style=style, flat=flat)


PH = {"dl": "{who}의 대사", "dr": "지침 (행동·연기 지시)", "sc": "장면 (때·곳)"}


def composer(mode="dl", who="리안", ctx=None, text=None, focus=False):
    c = ""
    if ctx:
        k, label, act = ctx
        c = f'<div class="vg-2-ctx">{ic("pen" if k == "edit" else "vg2_ins", 15, 1.6)}<b>{label}</b><button class="vg-2-tb">{act}</button></div>'
    seg = "".join(f'<span class="{"on" if m == mode else ""}" data-m="{m}">{n}</span>' for m, n in (("dl", "대사"), ("dr", "지침"), ("sc", "장면")))
    ph = PH[mode].format(who=who) if who else ("대사" if mode == "dl" else PH[mode])
    fd = (f'<span>{text}<span class="vg-2-cur"></span></span>' if text
          else (f'<span class="pt">{ph}</span>' if not focus else f'<span class="vg-2-cur"></span><span class="pt">{ph}</span>'))
    send = "vg-2-send go" if text else "vg-2-send"
    return (f'<div class="vg-2-cp" data-m="{mode}">{c}<div class="vg-2-seg" role="tablist">{seg}</div>'
            f'<div class="vg-2-ir"><div class="vg-2-slot"><span class="vg-2-who" data-a="who">{av(who)}</span>'
            f'<span class="vg-2-att" data-a="att">{ic("clip", 18, 1.6)}</span></div>'
            f'<div class="vg-2-fd">{fd}</div><span class="{send}">{ic("vg2_send", 17, 1.6)}</span></div></div>')


CB = 94       # 입력 묶음 높이(위 6 + 고르기 막대 33 + 6 + 입력 줄 38 + 아래 9.5 ≈ 앱 120dp)
CBX = 138     # + 「수정 중 · 아래에 삽입 중」 줄 38 + 6


def speaker_menu(current="리안", hidden=False, style=""):
    def person(n):
        ck = f'<span class="ck">{ic("vg2_check", 16, 1.8)}</span>' if n == current else '<span class="ck"></span>'
        return (f'<div class="vg-2-mi" data-who="{n}"><span class="ico">{av(n, 22)}</span>'
                f'<span class="tx">{n}</span>{ck}</div>')
    rows = ('<div class="ml">이 장의 화자 · 최근 쓴 순</div>' + person("리안") + person("에드먼드 그레이") + person("마거릿 인")
            + '<hr><div class="ml">인물</div>' + person("왕비 엘리너")
            + '<hr>' + mi("이름 없음", "vg2_noname", attrs='data-who=""') + mi("새 인물…", "vg2_padd"))
    st = f' style="{style}"' if style else ""
    return f'<div class="vg-2-menu vg-2-spk upw{"" if hidden else " op"}"{st}{" hidden" if hidden else ""}>{rows}</div>'


def doc_sheet(hidden=True, cls=""):
    """문서 연결 시트(앱 Pickers.kt 169–209): 제목 · 안내 · 찾기 · 묶음 「위키」 「원고」 · ListRow. 주 단추 없음(고르면 바로 닫힘)."""
    pages = [("동쪽 회랑", "장소 · 식기장으로 이어지는 복도.", "place"),
             ("마거릿 인", "인물 · 식기장 열쇠를 맡은 하녀.", "person"),
             ("식기장", "장소 · 연회장 옆 은 식기 보관장.", "place"),
             ("에드먼드 그레이", "인물 · 연회장 집사. 서른 해째 은 식기를 맡았다.", "person")]
    rows = "".join(lrow(t, s, icon=i, attrs=f'data-pick="{t}"') for t, s, i in pages)
    chs = "".join(lrow(t, s, icon="book", attrs=f'data-pick="{t}"') for t, s in (("연회의 밤", "장 · 블록 31"), ("동쪽 회랑", "장 · 블록 12")))
    h = " hidden" if hidden else ""
    return (f'<div class="vg-2-sheet vg-2-docs{(" " + cls) if cls else ""}" style="top:150px"{h}><span class="hdl"></span>'
            '<div class="vg-2-st">문서 연결</div>'
            '<div class="vg-2-sq">선택한 문서 이름이 [[이름]]으로 들어가요. 블록에서 누르면 그 문서가 열려요.</div>'
            + sfield("문서 이름 검색", style="margin:6px 13px 0")
            + f'<div class="vg-2-sl">위키</div>{rows}<div class="vg-2-sl">원고</div>{chs}</div>')


def ed_live():
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안")
             + speaker_menu(hidden=True, style=f"left:6px;bottom:{CB - 44}px")
             + '<div class="v4-dim vg-2-dimin" hidden></div>' + doc_sheet())
    if G():
        return fig(b, cls="vg-2-mlive",
                   label="① 기본 — 장 편집기 (눌러 보기)",
                   sub="G가 바꾼 곳은 위 막대 하나: 앱의 부제 「원고」를 제목 위 작은 명조 줄(11sp → 9px · 자간 .06em)로 올린 2단 머리. 나머지 — 블록(대사 = 초상 · 이름 · 맨 글, 지침 = 점선 둥근 상자 14dp, 장면 = 반대 색 띠), "
                       "고르기 막대(회색 홈 + 고른 칸만 흰 알약, 보라 없음), 입력칸(대사 24dp · 지침 14dp 점선 · 장면 0dp), 보내기 보라 원 — 는 앱 그대로(Blocks.kt 172–203 · Composer.kt 147–344). "
                       "대사 · 지침 · 장면 → 왼쪽 칸 초상 → 클립 → 없음(앱 200 · 240ms). 초상 → 화자 메뉴(150ms), 지침의 클립 → 「문서 연결」 시트(450ms 강조 감속).")
    return fig(b, cls="vg-2-mlive",
               label="「앱 지금」 — 같은 장 편집기(비교용)",
               sub="앱 EditorTopBar(Editor.kt 579–628): 제목이 위 · 부제 「원고」가 아래 작은 고딕. 이 그림도 눌러 보기가 똑같이 돈다.")


def ch_rows():
    out = []
    for i, (t, s) in enumerate(M.CHAPTERS):
        end = f'<span class="mo" data-a="more" aria-label="「{t}」 메뉴">{ic("vg2_more", 19, 1.6)}</span>'
        out.append(f'<div class="vg-2-ch" data-i="{i}" data-t="{t}"><span class="tx"><b>{t}</b><i>{s}</i></span>{end}</div><div class="vg-2-hr"></div>')
    return "".join(out)


def ms_list():
    menu = ('<div class="vg-2-menu sf vg-2-cm" hidden>' + mi("제목 수정", "pen")
            + mi("위로 옮기기", "vg2_up", attrs='data-u') + mi("아래로 옮기기", "vg2_down", attrs='data-d') + mi("보관", "vg2_box", attrs='data-arc') + '</div>')
    b = wrap(tbar("원고", lead="menu") + f'<div class="vg-2-ls">{ch_rows()}</div>'
             + fab("새 장") + menu + notice("「연회의 밤」을 보관했어요", "되돌리기", hidden=True, style="bottom:66px"))
    return fig(b, cls="vg-2-mcl",
               label="② 메뉴 — 장 목록 ⋮ → 보관 → 괘선 알림 (눌러 보기)",
               sub="루트 화면이라 위 막대는 앱처럼 한 줄. 장 줄 = 앱 그대로(줄 + 머리카락 선, 최소 64dp, 제목 고딕 SemiBold 16sp · 「블록 N · 마지막 줄」 2줄 — Manuscript.kt 200–246). "
                   "⋮ → 메뉴(앱 DropdownMenu, 면 surface · 모서리 4dp · 줄 48dp): 제목 수정 · 위로 · 아래로 · 보관 — 맨 위 「위로」 · 맨 아래 「아래로」 끔 38%. "
                   "「보관」 → G 괘선 알림 「「…」을 보관했어요」 + 되돌리기(앱 글자 단추 · 보라). 괘선이 가운데에서 양쪽으로 300ms. 떠 있는 단추 = G 육각(앱 면 · 테 · 그림자 그대로, + 만).")


def ed_sheet():
    sh = doc_sheet(hidden=False, cls="vg-2-upmv")
    b = wrap(ed_head() + body_blocks(CB) + composer("dr", "리안") + '<div class="v4-dim vg-2-dimmv"></div>' + sh)
    return fig(b, cls="mv",
               label="③ 시트 — 지침의 클립 → 「문서 연결」",
               sub="시트 = 앱 그대로(M3 아래 시트: 위 모서리 28dp · 손잡이 · surface · 제목 한 줄 「문서 연결」 · 안내 · 찾기 칸 알약 · 묶음 「위키」 「원고」 · ListRow 56dp, Pickers.kt 169–209). "
                   "G는 시트 제목에 2단 머리를 붙이지 않고(앱에 없는 글), 이 시트엔 주 단추가 없어 육각도 없다. 덮개 검정 .32(앱은 흐림 되는 기기 + 뒤 흐림 16dp — 시안은 흐림 없이). "
                   "올라옴 450ms 강조 감속 · 내려감 300ms 강조 가속 · 덮개 200 / 150ms. " + replay())


def block_menu():
    rows = (mi("수정", "pen", attrs='data-a="edit"')
            + mi("대사로 변경", "vg2_swap", "to-dl") + mi("지침으로 변경", "vg2_swap", "to-dr") + mi("장면으로 변경", "vg2_swap", "to-sc")
            + mi("위로 옮기기", "vg2_up") + mi("아래로 옮기기", "vg2_down") + mi("아래에 삽입", "vg2_ins")
            + "<hr>" + mi("삭제", "vg2_trash", "dg", attrs='data-a="del"'))
    return f'<div class="vg-2-menu vg-2-bm" hidden>{rows}</div>'


def ed_confirm():
    d = ('<div class="v4-dim vg-2-dimin" hidden></div>'
         + dlg("블록을 삭제할까요?", f"「{M.preview(BLOCKS[8])}」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.", hidden=True, cls="vg-2-del"))
    tst = notice("블록을 삭제했어요", "되돌리기", style=f"bottom:{CB + 9}px", hidden=True)
    b = wrap(ed_head() + body_blocks(CB) + composer("dl", "리안") + block_menu() + d + tst)
    return fig(b, cls="vg-2-mdm",
               label="④ 확인 창 — 길게 → 블록 메뉴 · 끌기 → 삭제 → 되돌리기 (눌러 보기)",
               sub="블록을 0.45초 누르면(마우스는 오른쪽 단추도) 블록이 들리고(앱 그림자 8dp · 1.01배 · 바탕 면, Blocks.kt 108–118) 메뉴가 그 자리에서 펴진다. 들린 채 위아래로 끌면 메뉴가 닫히고 블록이 따라오며, 놓으면 그 자리에. "
                   "「삭제」 → 확인 창(앱 M3 창 28dp · surfaceContainer · 제목 명조 Bold, 붓질 띠 없음) — 확인 단추만 G 육각(창 면 + 3:1 테 + 앱 error 글), 「취소」는 앱 글자 단추, 자리는 앱 그대로 오른쪽 아래. "
                   "→ G 괘선 알림 「블록을 삭제했어요」 + 되돌리기. 처음엔 메뉴가 열린 채 보인다.")


def ms_empty():
    em = empty_("아직 장이 없어요", "오른쪽 아래 +를 눌러 첫 장을 쓰세요. 장 제목은 나중에 언제든 수정할 수 있어요.")
    b = wrap(tbar("원고", lead="menu") + f'<div style="position:absolute;left:0;right:0;top:106px">{em}</div>' + fab("새 장"))
    return fig(b, label="⑤ 빈 상태 — 장이 없는 원고",
               sub="앱 EmptyState 그대로: 제목 titleLarge 명조 Bold + 안내 글(그림 없음 — Components.kt 297, Manuscript.kt 111–114). 위 32 · 40dp 여백. "
                   "G가 바꾼 것은 떠 있는 단추의 모양뿐(육각 · 앱 surface + hairline + 그림자 2dp). 읽기 전용이면 「이 프로젝트는 읽기 전용이에요.」 + 단추 없음.")


def ed_light():
    txt = "열쇠는 밤새 제 허리춤에 있었습니다. 단 한 번도요."
    b = wrap(ed_head(save="저장 중") + body_blocks(CBX, sel="b5")
             + composer("dl", "에드먼드 그레이", ctx=("edit", "수정 중", "취소"), text=txt))
    return fig(b, dark=False,
               label="⑥ 밝게 — 블록 메뉴 「수정」 뒤",
               sub="앱 밝게: 바탕 #F9F9F9 · 면 #FFFFFF · 글 #202020 / #646464. 고른 블록 = 앱 보라 1.5dp 테 #4B3AA6(Blocks.kt 126), 「수정 중 · 취소」 줄(surfaceContainer), 보내기 = 보라 원(「수정 내용 저장」). "
                   "장면 = 반대 색 띠 #202020 + 띠 위 링크 #8FB2F2, 지침 = 점선 #bbbbbb. 위 막대 2단 머리 위 줄 = 3단 글 #6b6b6b(5.0:1) · 저장 상태 「저장 중」.")


def ed_wide():
    ins = "「" + M.preview(next(b for b in BLOCKS if b[0] == "b6")) + "」 아래에 삽입 중"
    ed = ('<div class="vg-2-ed">' + ed_head(style="top:0", flat=True) + body_blocks(CBX, sel="b6", top=50, style="padding:0 18px 9.5px")
          + composer("dr", "리안", ctx=("ins", ins, "끝내기")) + '</div>')
    return wfig(wrap(panel("원고", cur_ch=1) + ed), h=560,
                label="⑦ 펼친 화면 — 프로젝트 패널 + 편집기 · 840dp (아래에 삽입 · 지침)",
                sub="넓은 창은 프로젝트 패널 280dp가 늘 보이고 편집기가 남은 칸(장 목록 칸은 편집기 칸이 840dp 이상일 때만 — Editor.kt 124 · Root.kt 287). "
                    "패널 = 앱 그대로(반대 색 띠 · 작품 이름 + 짧은 금 선 · 네모 셋 · 찾기 · 지금 「원고」 = 보라 막대 + 띠 위 옅은 면, 장 번호 = 금 숫자, 2장 = 쓰는 중 구슬 — ProjectPanel.kt 104–375). "
                    "G가 바꾼 곳은 편집기 위 막대의 2단 머리 하나.")


MS_REF = [
    ("위 막대", "2단 머리: 부제 「원고」를 제목 위 작은 명조 줄로(9px · 자간 .06em) · 루트(장 목록)는 한 줄", "2단 머리 — 5(설정 · 단서판 · 일정 · 캐릭터 · 의뢰)", "← · 제목(누르면 이름 바꾸기) · 저장 상태 · 높이 64dp · 저장 순간 물결(Editor.kt 579–628)"),
    ("떠 있는 단추 「새 장」", "육각(+만) · 면 · 테 · 그림자는 앱 CvFab", "육각 알약 — 5(뽑기 · 관찰 둘 · 의뢰 · 확인 창)", "자리 · + 아이콘 · 이름은 읽어 주기로만(Manuscript.kt 95–102 · Components.kt 160–176)"),
    ("확인 창 「삭제」", "육각 · 창 면 + 3:1 테 + error 글", "육각 알약 — 5", "제목 · 글 · 「취소」 글자 단추 · 자리(Editor.kt 534–545)"),
    ("알림 「블록을 삭제했어요」 · 「…을 보관했어요」", "괘선 알림 — 위아래 1px 괘선 + 가운데 마름모 · 면 surface · 되돌리기 = 앱 글자 단추(보라)", "괘선 사이 알림 — 4(토스트 · Connecting · 관찰 근접 · 사고 공간)", "글 · 되돌리기 · 길게(Long) · 자리(Editor.kt 366–372 · Manuscript.kt 127–133)"),
    ("블록", "바꾸지 않음", "—", "대사 = 초상 36dp · 이름 · 맨 글 / 지침 = 점선 14dp / 장면 = 반대 색 띠 0dp · 고름 보라 1.5dp · 들림 8dp 1.01배(Blocks.kt 108–203)"),
    ("입력 묶음", "바꾸지 않음", "—", "고르기 막대 CvSegmented · 입력칸 24 / 14 / 0dp · 왼쪽 칸 · 보내기 보라 원(Composer.kt 104–344 · Segmented.kt)"),
    ("메뉴 · 시트", "바꾸지 않음(시트 제목에 2단 머리 없음 — 앱에 없는 글)", "—", "블록 메뉴 · 장 ⋮ · 화자 메뉴 · 문서 연결(Editor.kt 642 · Manuscript.kt 238–244 · Pickers.kt 55 · 169–209)"),
    ("빈 상태 · 패널", "바꾸지 않음", "—", "EmptyState(Manuscript.kt 111–114) · ProjectPanel 반대 색 띠 · 보라 막대"),
]
MS_SPEC = [
    ("위 막대(2단 머리)", "64dp(50px) · 위 줄 11sp → 9px 명조 400 자간 .06em 3단 글 #9a9aa3 / #6b6b6b(브리프 4) · 제목 20sp(15.8px) 명조 Bold · 줄 사이 1px", "면 surface #1a1a1a / #FFFFFF(앱 #191919 / #fcfcfc)", "바뀜 없음 · 저장 순간 물결 900ms(앱 효과 그대로)"),
    ("떠 있는 단추(육각)", "56dp(44px) 높이 · 폭 74dp(58px) · 끝 뾰족 13px · + 24dp", "면 surface · 테 hairline #3a3a3a / #d9d9d9 1dp · 그림자 2dp(drop-shadow)", "눌림 = 면 어둡게(앱 리플 자리) · 동작 줄이기 무관"),
    ("확인 단추(육각)", "48dp(38px) · 안 36px · 끝 11px · 글 14sp(11px) SemiBold · 안쪽 마름모 3.5px", "창 면 #222 / #f0f0f0 · 테 #8c8c8c / #7a7a7a · 글 error #F2B8B5 / #B3261E", "창 300ms 강조 감속(.94→1 + 투명도) / 닫힘 150ms 강조 가속"),
    ("괘선 알림", "최소 48dp(40px) · 바깥 12dp · 글 14sp(11px) · 괘선 1dp · 마름모 5dp(4px) · 글 가운데", "면 = 그 화면 앱 스낵바 면(원고 surface) · 괘선 outline #606060 / #bbbbbb 양 끝 12% 옅어짐 · 마름모 #b4b4b4 / #646464 · 되돌리기 accent", "면 투명도 150 + 괘선 가운데 → 양쪽 300ms 표준(새 효과) · 글 · 되돌리기 150 뒤 투명도 150 · 동작 줄이기 = 면 투명도 150만"),
    ("확인 창(앱)", "좌우 여백 34dp · 안 24dp · 모서리 28dp · 제목 22sp 명조 Bold · 글 14sp", "surfaceContainer #222 / #f0f0f0 · 덮개 검정 .32", "덮개 200 / 150ms(Backdrop.kt)"),
    ("시트(앱)", "위 모서리 28dp · 손잡이 32×4dp · 제목 20sp · ListRow 56dp", "surface · 덮개 .32", "450ms 강조 감속 / 300ms 강조 가속"),
    ("메뉴(앱)", "줄 48dp(38px) · 글 14sp · 아이콘 24dp · 모서리 4dp", "surfaceContainer(장 ⋮ = surface) · 그림자 3dp", "150ms 표준(.94 → 1 + 투명도)"),
]
MS_REVIEW = [
    ("사용성", "누르는 크기", "육각 단추 38 · 44px, 메뉴 줄 38px, ⋮ · 아이콘 38px, 장 줄 50px, 패널 줄 38px", "주의(앱 값 그대로): 고르기 막대 칸 28px(36dp) · 클립 34.8px(48dp 칸 안 2dp 여백) · 패널 장 줄 31.6px(40dp) · 패널 네모 31.6px(40dp)"),
    ("사용성", "글 · 대비", "2단 머리 위 줄 9px(11sp — 앱 부제 12sp보다 1sp 작음) 3단 글 #9a9aa3 6.3:1 · 밝게 #6b6b6b 5.0:1. 본문 · 제목 앱 그대로", "주의: 위 줄 9px는 하한 그대로"),
    ("사용성", "흐름 · 위험 단추", "앱 그대로 — 삭제 = 메뉴 맨 아래 · 창 오른쪽 아래, 되돌리기 = 알림 오른쪽", ""),
    ("사용성", "동작 줄이기", "시트 · 창 · 메뉴 · 알림 = 투명도 150ms, 괘선 그어짐 즉시", "body.rm · prefers-reduced-motion"),
    ("난잡함", "장식 종류(폰 하나)", "1–2: 2단 머리 · (알림 뜰 때) 괘선 / (창) 육각 하나. 본문 장식 0", "앱 대비 늘어난 장식 = 마름모 점 두 개 · 괘선 두 줄"),
    ("난잡함", "강조색 자리", "금 0 · 남청 1–3(링크 = 앱) · 보라 1–3(화자 고리 · 보내기 · 되돌리기) — 앱과 같음", "G가 더한 색 0"),
    ("난잡함", "은빛 궁전 느낌", "약함 — 편집기에서 보이는 차이는 위 막대 줄 순서뿐. 게임 느낌은 알림 · 창이 뜰 때만 잠깐", "솔직한 평가: 「앱 지금」과 나란히 놓아야 차이가 보임"),
]


# ═════════════════════ 추리 보드 ═════════════════════
# 앱 노드 크기: 문서 168×56dp(133×44px) · 메모 폭 200dp(158px) — MapLogic.kt 53–68. 300 틀에 두 열이 빠듯해 엇갈려 놓음(판 좌표 = 판 top 74 기준).
NODES = [
    ("c1", "page", 12, 24, "은 식기 도난", "사건", "vg2_hour"),
    ("c2", "page", 155, 84, "에드먼드 그레이", "인물", "person"),
    ("c3", "page", 12, 150, "식기장", "장소", "place"),
    ("c4", "memo", 12, 228, "자물쇠는 처음부터 잠겨 있었다.", "메모", None),
    ("c5", "page", 155, 300, "리안", "인물", "person"),
    ("c6", "page", 12, 380, "실버리움", "용어", "book"),
]
# 선: (id, 경로 점 p0 p1 p2 p3, 이름, 각주?, 보내는 노드, 받는 노드)
EDGES = [
    ("e1", (221.5, 84), (221.5, 50), (185, 46), (145, 46), "용의", False, "c2", "c1"),
    ("e2", (78.5, 68), (78.5, 100), (78.5, 120), (78.5, 150), "현장", False, "c1", "c3"),
    ("e3", (91, 228), (91, 212), (78.5, 212), (78.5, 194), "", True, "c4", "c3"),
    ("e4", (221.5, 300), (221.5, 240), (221.5, 190), (221.5, 128), "조사", False, "c5", "c2"),
]
PENDING = ("e5", (78.5, 380), (78.5, 340), (118, 322), (155, 322), "원인", False, "c6", "c5")


def _bz(p0, p1, p2, p3, t=.5):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


def _edge_svg(e, cls=""):
    _, p0, p1, p2, p3, lab, dashed, *_ = e
    d = f"M{p0[0]} {p0[1]}C{p1[0]} {p1[1]} {p2[0]} {p2[1]} {p3[0]} {p3[1]}"
    out = f'<path d="{d}"{' class="ft"' if dashed else ""}/>'
    if not dashed:     # 받는 쪽 화살촉 7dp(5.5px) · 폭 .55(MapCanvas.kt 274–289)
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
    return f'<span class="vg-2-el{" st" if strong else ""}{(" " + cls) if cls else ""}" style="left:{x:.1f}px;top:{y:.1f}px">{lab}</span>'


def node(n, cls=""):
    cid, kind, x, y, title, sub, icon = n
    if kind == "memo":
        return (f'<div class="vg-2-n memo{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="메모" data-t="{title}" '
                f'style="left:{x}px;top:{y}px;width:158px;height:57px">{title}</div>')
    if "miss" in cls:
        title, sub, icon = "없는 문서", "삭제된 문서", "vg2_linkoff"
    return (f'<div class="vg-2-n{(" " + cls) if cls else ""}" data-id="{cid}" data-kind="{sub}" data-t="{title}" style="left:{x}px;top:{y}px;width:133px;height:44px">'
            f'{ic(icon, 16, 1.6)}<span class="c"><b>{title}</b><i>{sub}</i></span></div>')


def canvas(on=None, miss=None, drag=None, stale=False, pending=True, w=300, h=546, shift=0):
    strong = {e[0] for e in EDGES if on and on in (e[7], e[8])}
    lines = "".join(_edge_svg(e, "strong" if e[0] in strong else "") for e in EDGES)
    labels = "".join(_edge_label(e, strong=e[0] in strong) for e in EDGES)
    if pending:
        lines += _edge_svg(PENDING, "new")
        labels += _edge_label(PENDING, "new")
    nodes = "".join(node(n, " ".join(c for c, ok in (("on", n[0] == on), ("miss", n[0] == miss), ("drag", n[0] == drag)) if ok)) for n in NODES)
    st = (f'<button class="vg-2-ob sf">{ic("vg2_linkoff", 15, 1.6)}없는 문서 1 · 정리</button>') if stale else ""
    tr = f'<div class="vg-2-tr">{st}<span class="sp"></span><button class="vg-2-ob sf">{ic("vg2_fit", 15, 1.6)}맞추기</button></div>'
    body = (f'<svg class="vg-2-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{lines}</svg>' + nodes + labels)
    if shift:   # 판을 끌어 내린 상태(앱 판은 움직일 수 있다) — 위 떠 있는 줄과 겹치지 않게
        body = f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;transform:translateY({shift}px)">{body}</div>'
    return body + tr


def board_top(style="", flat=False):
    return tbar("추리 보드", lead="menu", right=("list",), style=style, flat=flat)


def acts(title="실버리움", sub="용어", memo=False, hidden=False):
    cells = [("편집" if memo else "열기", "pen" if memo else "vg2_open", "", "open"), ("연결", "vg2_link", "pr", "link"),
             ("각주 달기", "vg2_sup", "", "fn"), ("분기 추가", "vg2_branch", "", "br"), ("삭제", "vg2_trash", "", "del")]
    c = "".join(f'<span class="vg-2-ac{(" " + k) if k else ""}" data-b="{a}">{ic(i, 16, 1.6)}<span>{n}</span></span>' for n, i, k, a in cells)
    return (f'<div class="vg-2-bar"{" hidden" if hidden else ""}><div class="hd"><span class="tt">{title} · {sub}</span></div>'
            f'<div class="rw">{c}</div></div>')


RELS = ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"]


def rel_sheet(a="실버리움", b="리안", hidden=False):
    chips = "".join(f'<span class="vg-2-chip" data-rel="{s}">{s}</span>' for s in RELS)
    return (f'<div class="vg-2-sheet vg-2-rels"{" hidden" if hidden else ""}><span class="hdl"></span><div class="vg-2-st">관계 연결</div>'
            f'<div class="vg-2-pad"><div class="vg-2-pair">{a}<i>→</i>{b}</div>'
            f'<div class="vg-2-q">{a}에게 {b}은…<br>위키 문서의 「관계」에도 같이 저장돼요.</div>'
            '<div class="vg-2-otf" data-in><span class="lb">관계 이름 (선 위에 보여요)</span><span class="ph0" data-v>예: 스승</span></div>'
            f'<div class="vg-2-chips">{chips}</div>'
            f'<div class="vg-2-ft"><button class="vg-2-tb" data-b="bare">이름 없이 연결</button>{main_btn("저장", attrs="data-b=save")}</div></div></div>')


def board_live():
    body = wrap(board_top() + '<div class="vg-2-cv">' + canvas()
                + f'<div class="vg-2-lb" hidden><span>「실버리움」과 연결할 노드를 누르세요</span><button class="vg-2-tb" data-cancel>취소</button></div>'
                + acts(hidden=True) + '</div>'
                + fab("노드 추가", cls="vg-2-addb")
                + '<div class="v4-dim vg-2-dimin" hidden></div>' + rel_sheet(hidden=True))
    if G():
        return fig(body, cls="vg-2-blive",
                   label="① 기본 — 판 · 노드 · 연결 · 관계 연결 (눌러 보기)",
                   sub="판은 앱 그대로 — 점 격자 24dp · 문서 노드 = 둥근 카드 12dp(분류 아이콘 · 명조 제목 · 종류) · 메모 = 테 없는 글 상자 · 관계 = 라일락 실선 1.5dp + 받는 쪽 화살촉 · 각주 = 점선 · 이름표 = 남보라 글 알약(MapCanvas.kt 216–290 · 455–541). 단서판 부품(찢긴 종이 · 사진 · 끝 원)은 쓰지 않는다. "
                       "G가 바꾼 곳은 떠 있는 단추(육각)와 「관계 연결」 시트의 「저장」(육각) 둘. 보드는 루트라 위 막대 한 줄, 스낵바가 없어 괘선 알림도 없다. "
                       "「실버리움」 → 아래 막대 「연결」 → 위 안내(앱 그대로: 보라 1dp 테 상자) → 「리안」 → 선(앱 은 줄 효과는 생략) → 시트 → 칩 · 「저장」.")
    return fig(body, cls="vg-2-blive",
               label="「앱 지금」 — 같은 추리 보드(비교용)",
               sub="앱 NodesScreen: 떠 있는 단추 = 둥근 네모 56dp(+), 「관계 연결」 「저장」 = 채운 알약 Button(Dialogs.kt 157). 눌러 보기 똑같이 돈다.")


def board_menu():
    body = wrap(board_top() + '<div class="vg-2-cv">' + canvas(on="c4", pending=False)
                + acts("자물쇠는 처음부터 잠겨 있었다.", "메모", memo=True) + '</div>')
    return fig(body, label="② 메뉴 자리 — 고른 노드(메모) + 아래 막대",
               sub="앱 추리 보드에는 드롭다운 메뉴가 없다(조사 노트 보드에만 ⋮ 「이름 변경」, NodesScreen.kt 441–450). 노드의 할 일은 아래 막대(SelectionBar 739–783 — surface · 18dp · 그림자 2dp, 칸 56dp · 14dp, 주 칸 「연결」 = primary). "
                   "메모를 고르면 첫 칸 「편집」(NodesScreen.kt 421), 고른 노드 = 보라 2dp 테 + 옅은 보라 면, 이어진 선은 2.5dp로 굵어짐. 「노드 추가」는 막대에 자리를 내준다. "
                   "막대 칸은 주 칸이어도 G 육각을 쓰지 않는다(G 육각 = 떠 있는 단추 · 시트 · 확인 창만) — 이 화면은 앱과 같다.")


def add_sheet(hidden=False, cls=""):
    rows_ = (lrow("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 4)", icon="vg2_file", attrs='data-s="docs"')
             + lrow("메모", "자유롭게 적는 글 상자", icon="vg2_note")
             + lrow("분기", "이야기가 갈라지는 자리", icon="vg2_branch"))
    return (f'<div class="vg-2-sheet vg-2-adds{(" " + cls) if cls else ""}"{" hidden" if hidden else ""}><span class="hdl"></span><div class="vg-2-st">노드 추가</div>'
            f'<div style="margin-top:6px">{rows_}</div></div>')


def pick_sheet(hidden=True):
    def pr(t, s, icon):
        return (f'<div class="vg-2-lr pk" data-ck><span class="vg-2-ck"></span>{ic(icon, 19, 1.6)}'
                f'<span class="tx"><b>{t}</b><i>{s}</i></span></div>')
    lst = ('<div class="vg-2-sl">원고</div>' + pr("집사의 알리바이", "장", "vg2_hist")
           + '<div class="vg-2-sl">인물</div>' + pr("마거릿 인", "식기장 열쇠를 맡은 하녀.", "person") + pr("왕비 엘리너", "연회를 연 왕비.", "person")
           + '<div class="vg-2-sl">장소</div>' + pr("동쪽 회랑", "식기장으로 이어지는 복도.", "place"))
    return ('<div class="vg-2-sheet vg-2-picks" style="top:96px"' + (" hidden" if hidden else "") + '>'
            '<span class="hdl"></span><div style="display:flex;align-items:center;padding-right:6px"><div class="vg-2-st" style="flex:1">문서 노드</div>'
            '<button class="vg-2-tb" data-all>전체 선택</button></div>'
            + sfield("문서 이름 검색", style="margin:6px 13px 0") + f'<div>{lst}</div>'
            + '<div style="position:absolute;left:9.5px;right:16px;bottom:13px;display:flex;align-items:center;gap:8px">'
            + '<button class="vg-2-tb" data-b="x">취소</button><span style="flex:1"></span>'
            + main_btn('<span data-addl>추가</span>', attrs="data-b=add", cls="off") + '</div></div>')


def board_sheet():
    body = wrap(board_top() + '<div class="vg-2-cv">' + canvas(pending=False) + '</div>' + fab("노드 추가")
                + '<div class="v4-dim vg-2-dimmv"></div>' + add_sheet(cls="vg-2-upmv") + pick_sheet())
    return fig(body, cls="mv vg-2-bsheet",
               label="③ 시트 — 노드 추가 → 문서 노드 고르기 (체크 눌러 보기)",
               sub="「노드 추가」 시트(앱 그대로 — 제목 한 줄 · ListRow 셋, mindmap Dialogs.kt 199–220) → 「문서 노드」 → 큰 시트: 「전체 선택 ↔ 선택 해제」 · 찾기 · 묶음 이름 · 줄마다 체크 상자 맨 앞(앱 보라) → 분류 아이콘 → 제목 · 설명(252–318). "
                   "아래 「취소」(글자 단추) 왼쪽 · 「N개 추가」 오른쪽 = G 육각(앱 primary 면), 0개면 끔(면 12% · 글 38%). 올라옴 450ms. " + replay())


def board_confirm():
    d = dlg("「식기장」 노드를 제거할까요?", "추리 보드에서만 제거돼요. 문서와 위키 관계는 그대로 남고, 다시 추가하면 관계 선도 돌아와요.", ok="제거", cls="vg-2-dlgmv")
    body = wrap(board_top() + '<div class="vg-2-cv">' + canvas(on="c3", pending=False) + '</div>' + '<div class="v4-dim vg-2-dimmv"></div>' + d)
    return fig(body, cls="mv", label="④ 확인 창 — 아래 막대 「삭제」 → 문서 노드 제거",
               sub="문서 노드는 「제거」, 메모 · 분기는 「이 메모를 삭제할까요?」 + 「삭제」(앱 NodesScreen.kt 607–645 — 글 그대로). 창 = 앱 M3(28dp · surfaceContainer · 명조 Bold 제목). "
                   "확인 단추만 G 육각(창 면 + 3:1 테 + error 글), 「취소」 글자 단추 · 오른쪽 아래 자리는 앱 그대로. 덮개 검정 .32(흐림 없이). 창 300ms 강조 감속. " + replay())


def board_empty():
    em = empty_("빈 추리 보드예요", "문서 9개를 분류별로 늘어놓고, 위키에 적어 둔 관계를 선으로 연결해 드려요. 빈 곳을 길게 누르면 메모를 붙일 수 있어요.",
                action='<button class="vg-2-bt">문서로 시작</button>')
    body = wrap(board_top() + f'<div class="vg-2-cv"><div style="position:absolute;left:0;right:0;top:150px">{em}</div></div>' + fab("노드 추가"))
    return fig(body, label="⑤ 빈 상태 — 문서는 있고 노드는 없음",
               sub="앱 EmptyHint(NodesScreen.kt 683–716): 제목 「빈 추리 보드예요」 + 글 + 「문서로 시작」(앱 Button 채운 알약 — G 육각 목록 밖이라 그대로, 정해 주실 것). 판 = 점 격자 그대로. "
                   "문서가 없으면 「위키로 가기」(테 단추), 읽기 전용이면 글만. G가 바꾼 것은 떠 있는 단추 모양뿐.")


def board_light():
    body = wrap(board_top() + '<div class="vg-2-cv">' + canvas(on="c5", miss="c3", drag="c5", stale=True, pending=False, shift=38) + '</div>' + fab("노드 추가"))
    return fig(body, dark=False, label="⑥ 밝게 — 끄는 노드 · 없는 문서 1 · 정리",
               sub="앱 밝게: 바탕 #F9F9F9 · 점 격자 #d9d9d9 · 노드 면 #FFFFFF + outline #bbbbbb · 선 라일락 #6E6491 · 이름표 남보라 #3A4A8C. 「리안」을 끄는 중 = 고른 노드(보라 2dp + 옅은 면)가 손가락을 따라감. "
                   "지워진 문서 노드 = 「없는 문서 · 삭제된 문서」 + 끊긴 고리 아이콘 + 점선 테(MapCanvas.kt 465 · MapLogic.kt 151–154). 위 왼쪽 「없는 문서 1 · 정리」 · 오른쪽 「맞추기」 = 앱 테 단추(OutlinedButton). G 육각은 떠 있는 단추 하나.")


def board_wide():
    side = ('<div class="vg-2-side"><div class="shd">' + ic("book", 22, 1.6) + '<span><b>실버리움</b><small>용어</small></span></div>'
            + '<div class="acol"><button class="vg-2-ob">' + ic("vg2_open", 15, 1.6) + '열기</button>'
            + '<button class="vg-2-bt">' + ic("vg2_link", 15, 1.6) + '연결</button>'
            + '<button class="vg-2-ob">' + ic("vg2_sup", 15, 1.6) + '각주 달기</button>'
            + '<button class="vg-2-ob">' + ic("vg2_branch", 15, 1.6) + '분기 추가</button>'
            + '<button class="vg-2-ob">' + ic("vg2_trash", 15, 1.6) + '삭제</button></div>'
            + '<div class="vg-2-sl">연결 1</div>'
            + f'<div class="vg-2-cn"><span class="a">→</span><span class="t">리안</span><span class="l">원인</span><span class="e" aria-label="관계 이름 수정">{ic("vg2_edit", 15, 1.6)}</span></div></div>')
    pend_done = (PENDING[0],) + PENDING[1:]
    cv = canvas(on="c6", pending=False)
    cv = cv.replace("</svg>", _edge_svg(pend_done, "strong") + "</svg>", 1) + _edge_label(pend_done, strong=True)
    body = wrap(panel("추리 보드") + board_top(style="top:0;left:213px", flat=True)
                + '<div class="vg-2-cv" style="top:50px;left:213px;right:229px">' + cv + '</div>' + side + fab("노드 추가"))
    return wfig(body, h=520, w=750, label="⑦ 펼친 화면 — 패널 + 판 + 오른쪽 칸 · 980dp",
                sub="오른쪽 칸은 판 자리가 700dp 이상일 때만 생기고(NodesScreen.kt 115 · 432), 넓은 창엔 패널 280dp가 늘 붙으므로(Root.kt 287 · 377) 이 그림은 폭 980dp. 840dp에서는 칸 없이 아래 막대(②). "
                    "오른쪽 칸 = 앱 그대로(surface · 아이콘 · 제목 명조 · 종류 / 할 일 다섯 = 테 단추 · 주 「연결」 채운 단추 / 「연결 1」 · 「→ 리안 원인 ✎」, SidePane 790–858). 칸의 단추는 G 육각 목록 밖이라 앱 모양. 떠 있는 단추는 넓은 창에선 노드를 골라도 남고 Scaffold 오른쪽 아래(오른쪽 칸 위)에 뜬다(NodesScreen.kt 460–464). "
                    "패널 = 앱 반대 색 띠 · 지금 「추리 보드」 보라 막대. G가 바꾼 것은 떠 있는 단추 하나.")


BD_REF = [
    ("떠 있는 단추 「노드 추가」", "육각(+만) · 앱 surface + hairline + 그림자 2dp", "육각 알약 — 5", "자리 · + · 고르면 막대에 자리를 내줌(NodesScreen.kt 463)"),
    ("관계 연결 「저장」 · 문서 노드 「N개 추가」", "육각 · 앱 primary 면 / onPrimary 글 · 0개 = 끔", "육각 알약 — 5", "「이름 없이 연결」 · 「취소」 글자 단추 · 순서 · 칩 여덟(Dialogs.kt 112–160 · 252–318)"),
    ("확인 창 「제거」 · 「삭제」", "육각 · 창 면 + 3:1 테 + error 글", "육각 알약 — 5", "제목 · 글 · 취소 자리(NodesScreen.kt 607–645)"),
    ("위 막대", "바꾸지 않음(루트 — 앱에 부제 없음)", "2단 머리 — 5(부제 있는 화면에만 씀)", "≡ · 「추리 보드」 · 저장 상태 · 목록으로 보기(NodesScreen.kt 435–450)"),
    ("판 · 노드 · 선 · 이름표", "바꾸지 않음", "—(단서판 부품은 이 변형에서 안 씀)", "점 격자 24dp · 문서 카드 12dp · 장 4dp · 메모 8dp · 각주 6dp 점선 · 분기 마름모 · 관계 실선 + 화살촉 · 각주 점선 · 라일락 · 이름표 link(MapCanvas.kt 216–541)"),
    ("아래 막대 · 연결 안내 · 오른쪽 칸", "바꾸지 않음", "—", "SelectionBar 739–783 · LinkBanner 721–736(보라 테 — 스낵바 아님) · SidePane 790–858"),
    ("알림", "없음 — 보드엔 스낵바가 없다", "괘선 사이 알림 — 4(쓸 자리 없음)", "NodesScreen showSnackbar 0건"),
    ("빈 상태", "바꾸지 않음(「문서로 시작」 = 앱 Button)", "—", "EmptyHint 네 갈래(NodesScreen.kt 683–716)"),
]
BD_SPEC = [
    ("문서 노드(앱)", "168×56dp(133×44px) · 모서리 12dp · 아이콘 20dp · 제목 15sp 명조 Bold · 종류 11sp", "surface · 테 outline 1dp / 고름 accent 2dp + accentContainer", "고름 즉시(앱) · 끌기 = 손가락 따라감"),
    ("메모(앱)", "폭 200dp(158px) · 높이 24 + 21×줄(최소 56dp) · 모서리 8dp · 글 14sp", "surfaceContainer · 테 없음", "—"),
    ("선 · 화살촉 · 이름표(앱)", "1.5dp(고르면 2.5dp) · 화살촉 7dp · 점선 5/4dp · 이름표 11sp · 2dp/8dp 안 여백", "subtle #BDB6CF / #6E6491 · 이름표 link + surface + hairline", "새 선 = 앱 은 줄 900ms(Moments.kt LINK, 그대로 — 시안에선 300ms 드러남으로 대신)"),
    ("떠 있는 단추(육각)", "56dp 높이 · 74dp 폭 · 끝 13px", "surface + hairline 1dp · 그림자 2dp", "—"),
    ("시트 주 단추(육각)", "48dp(38px) · 안 36px · 글 14sp SemiBold · 안쪽 마름모 3.5px 45%", "primary #eeeeee / #202020 · 글 onPrimary · 끔 = 12% 면 · 38% 글 · 테 없음", "시트 450 / 300ms"),
    ("확인 단추(육각)", "원고와 같음", "창 면 + 테 #8c8c8c / #7a7a7a + error", "창 300 / 150ms"),
    ("동작 줄이기", "—", "—", "시트 · 창 = 투명도 150ms, 선 드러남 즉시"),
]
BD_REVIEW = [
    ("사용성", "누르는 크기", "아래 막대 칸 44px · 육각 38 · 44px · 테 단추 32px 그림(누르는 자리 48dp = 38px, 앱 M3 그대로) · 체크 줄 44px · 오른쪽 칸 ✎ 38px", "칩 그림 25px(32dp) — 누르는 자리 48dp는 M3가 넓힘"),
    ("사용성", "흐름", "앱 그대로 — 관계 연결 = 시트 · 메모 「편집」 · 문서 고르기 = 검색 칸 · 체크 맨 앞", ""),
    ("사용성", "대비", "노드 글 #eeeeee 15:1 · 종류 #b4b4b4 8.5:1 · 이름표 link 8.2:1 · 선 라일락 #BDB6CF 9.4:1(장식선)", ""),
    ("난잡함", "장식 종류", "앱과 같음 + 육각 하나(떠 있는 단추). 시트 · 창이 열리면 육각 하나 더", "판 · 노드 장식 0"),
    ("난잡함", "강조색 자리", "보라 0–3(고른 노드 · 연결 안내 테 · 체크) · 남보라 3–4(이름표) · 금 0 — 앱과 같음", "G가 더한 색 0"),
    ("난잡함", "은빛 궁전 느낌", "거의 없음 — 보드는 앱과 차이가 육각 단추뿐. 단서판 문법을 쓰는 E와 가장 멀다", "솔직한 평가"),
]


# ═════════════════════ 위키 ═════════════════════
PAGES, CATS, CAT_NAME, CAT_IC, INFO = W.PAGES, W.CATS, W.CAT_NAME, W.CAT_IC, W.INFO


def wportrait(kind, px):
    return f'<span class="vg-2-pt">{art(kind, px, px)}</span>'


def wbadge(cat, px=25, isz=14):
    return f'<span class="vg-2-bdg" style="width:{px}px;height:{px}px">{ic(CAT_IC[cat], isz, 1.6)}</span>'


def fav(sz=12):
    return f'<span class="vg-2-fav">{ic("vg2_starf", sz, 1.2)}</span>'


def wcard(p, cls=""):
    title, cat, pic, fv, desc, aff = p
    lead = wportrait(pic, 25) if pic else wbadge(cat)
    af = (ic("shield", 11, 1.6) + aff) if aff else ""
    return (f'<div class="vg-2-card{(" " + cls) if cls else ""}" data-k="{cat}"><div class="hd">{lead}{CAT_NAME[cat]}</div>'
            f'<div class="ti"><span>{title}</span>{fav(12) if fv else ""}</div>'
            f'<div class="ds">{desc}</div><div class="af">{af}</div></div>')


def wchips(sel=None, zero=False):
    n = {c: (0 if zero else sum(1 for p in PAGES if p[1] == c)) for c, _ in CATS}
    out = [f'<span class="vg-2-chip{" on" if sel is None else ""}" data-c="all">전체 {0 if zero else len(PAGES)}</span>']
    for c, name in CATS:
        out.append(f'<span class="vg-2-chip{" on" if sel == c else ""}" data-c="{c}">{ic(CAT_IC[c], 14, 1.6)}{name} {n[c]}</span>')
    return '<div class="vg-2-chipr">' + "".join(out) + "</div>"


def wiki_list_body(sel=None):
    cards = "".join(wcard(p) for p in PAGES if sel is None or p[1] == sel)
    return wrap(tbar("위키", lead="menu")
                + '<div class="vg-2-pg2">' + sfield("이름 · 본문 검색")
                + wchips(sel) + f'<div class="vg-2-grid">{cards}<div class="vg-2-wempty" hidden></div></div></div>'
                + fab("새 문서", attrs='data-fab'))


def wiki_list():
    if G():
        return fig(wiki_list_body(), cls="vg-2-wlist",
                   label="① 기본 — 위키 목록 · 분류 칩 (눌러 보기)",
                   sub="앱 그대로: 찾기 칸(알약 · surfaceContainer) → 분류 칩 줄(M3 FilterChip 32dp · 고른 칩 = 라일락 테 + 옅은 라일락 면, AccentColors.kt 43–61) → 카드 두 칸(CvCard 16dp · hairline · 그림자 1dp · 분류 = 라일락 글 · 제목 명조 · ★ 금 · 설명 2줄 · 소속). "
                       "G가 바꾼 곳은 떠 있는 단추(육각) 하나 — 루트라 위 막대 한 줄. 칩을 누르면 그 분류만, 단추 이름(읽어 주기)이 「새 인물 문서」로, 다시 누르면 전체. 「국가 0」 → 빈 상태 글.")
    return fig(wiki_list_body(), cls="vg-2-wlist",
               label="「앱 지금」 — 같은 위키 목록(비교용)",
               sub="앱 WikiListScreen.kt 93–161: 떠 있는 단추 = 둥근 네모 56dp(+). 나머지는 ①과 같다.")


def doc_top(save="저장됨", locked=True, hook=False, style="", flat=False):
    more = ("vg2_more", "", 'data-w="menu"') if hook else "vg2_more"
    return tbar("에드먼드 그레이", sub="위키 · 인물", lead="back", save=save,
                right=(("vg2_starf", "mk"), (("lock", "ac") if locked else ("unlock",)), more), style=style, flat=flat)


def whead():
    return ('<div class="vg-2-head">' + wportrait("butler", 57)
            + '<div class="col"><h3>에드먼드 그레이' + fav(14) + '</h3>'
            + '<div class="vg-2-sb">연회장 집사. 서른 해째 은 식기를 맡았다.</div>'
            + f'<div class="vg-2-aff">{ic("shield", 14, 1.6)}소속 <span class="vg-2-lk" style="font-weight:600">궁전 시종단</span></div>'
            + '<div class="vg-2-tags"><span class="vg-2-tag">#집사</span><span class="vg-2-tag">#용의자</span></div></div></div>')


def infobox(rows=INFO, header=False):
    h = ""
    if header:
        h = (f'<div class="vg-2-ibh">{wbadge("person", 24, 13)}'
             '<span><b>에드먼드 그레이</b><small>인물</small></span></div>')
    r = "".join(f'<div class="r"><i>{k}</i>'
                + (f'<span class="vg-2-lk" style="font-weight:600">{v}</span>' if lk else v) + '</div>' for k, v, lk in rows)
    return f'<div class="vg-2-ib">{h}{r}</div>'


def section(no, title):
    return (f'<div class="vg-2-sec"><span class="no">{no}.</span><span class="tx">{title}</span>'
            f'<span class="fo">{ic("vg2_fold", 16, 1.6)}</span></div>')


P1 = ('서른 해째 <span class="vg-2-lk">식기장</span>의 은 식기를 맡아 온 집사. '
      '연회 다음 날 아침 가장 먼저 빈자리를 알아챘다.<span class="vg-2-fn">[1]</span>')


def doc_body_html():
    return ('<div class="vg-2-dc">' + whead() + infobox() + section(1, "개요") + f'<p class="vg-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<p class="vg-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p></div>')


def wmenu():
    return ('<div class="vg-2-menu vg-2-wm" style="right:6px;top:66px;width:176px" hidden>'
            + mi("추리 보드에서 보기", "vg2_tree") + mi("프로필 변경", "vg2_acct") + mi("분류 변경", "vg2_cat", attrs='data-w="cat"')
            + mi("보관", "vg2_box", attrs='data-w="arc"') + "<hr>" + mi("삭제", "vg2_trash", "dg") + '</div>')


def cat_dialog():
    rows = "".join(f'<div class="vg-2-rd" data-rc="{c}"><span class="vg-2-ra{" on" if c == "person" else ""}"></span>{ic(CAT_IC[c], 18, 1.6)}<span>{n}</span></div>'
                   for c, n in CATS)
    return (f'<div class="vg-2-dlg vg-2-catd" hidden><h4>분류 변경</h4><div style="padding-top:8px">{rows}</div>'
            f'<div class="acts" style="margin-top:8px"><button class="vg-2-tb" data-w="close">닫기</button></div></div>')


def doc_view():
    tst = notice("「에드먼드 그레이」를 보관했어요", "되돌리기", hidden=True, inverse=True)
    b = wrap(doc_top(hook=True) + doc_body_html() + wmenu() + '<div class="v4-dim vg-2-dimin" hidden></div>' + cat_dialog() + tst)
    return fig(b, cls="vg-2-wdoc",
               label="② 메뉴 — 인물 문서 ⋮ → 분류 변경 · 보관 → 괘선 알림 (눌러 보기)",
               sub="위 막대 2단 머리: 앱 부제 「위키 · 인물」(PageDetailScreen.kt 376)을 제목 위로. 문서 본문은 앱 그대로 — 머리(초상 72dp · 제목 26sp 명조 Bold · ★ 금 · 한 줄 설명 · 소속 링크 · #태그) → 인포박스(16dp · hairline · 위 2dp 금 선) → 섹션 · 문단. "
                   "⋮ → 메뉴(추리 보드에서 보기 · 프로필 변경 · 분류 변경 · 보관 · 삭제, 395–440). 「분류 변경」 → 라디오 창(앱 보라 · 고르면 닫힘). "
                   "「보관」 → G 괘선 알림 「「…」를 보관했어요」 + 되돌리기(앱은 M3 기본 스낵바 — 반대 색 면, 307).")


def new_doc_sheet():
    slots = "".join(f'<span class="vg-2-ks{" on" if c == "person" else ""}" data-k="{c}">{name}</span>' for c, name in CATS)
    return ('<div class="vg-2-sheet vg-2-nds vg-2-upmv"><span class="hdl"></span><div class="vg-2-st">새 문서</div><div class="vg-2-pad" style="margin-top:12px">'
            + f'<div class="vg-2-kc" role="tablist">{slots}</div>'
            + '<div class="vg-2-otf on" style="margin-top:16px"><span class="lb">이름</span><span class="vg-2-cur" style="margin:0 1px 0 0"></span><span class="ph0" data-nm>인물 이름</span></div>'
            + '<div class="vg-2-otf"><span class="lb">한 줄 설명 (선택)</span><span class="ph0" data-sub>예: 견습 항해사</span></div>'
            + f'<div class="vg-2-otf" data-af><span class="lb" data-afl>소속 (선택)</span><span class="ph0">없음</span>{ic("vg2_drop", 18, 1.6)}</div>'
            + '<div class="vg-2-q" data-fnote hidden>비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div>'
            + '<div class="vg-2-btns"><button class="vg-2-ob tall">취소</button>' + main_btn("만들기", cls="off") + '</div></div></div>')


def wiki_sheet():
    b = wrap(wiki_list_body() + '<div class="v4-dim vg-2-dimmv"></div>' + new_doc_sheet())
    return fig(b, cls="mv vg-2-wsheet",
               label="③ 시트 — 「새 문서」 (종류 눌러 보기)",
               sub="앱 NewDocSheet(core/ui NewDocSheet.kt 255–330) 그대로: 제목 한 줄 「새 문서」 → 종류 캡슐(회색 홈 · 고른 칸만 흰 알약 + outline, 40dp · 13sp 굵게 — 347–387) → 이름(포커스 = 앱 보라) · 한 줄 설명 (선택) · 소속 (선택) → 취소(테 단추) / 만들기. "
                   "G가 바꾼 곳은 「만들기」 하나 — 앱 Button 색(primary 면 · onPrimary 글) 그대로 육각, 이름이 비면 끔. 분류를 바꾸면 자리 글이 바뀌고 국가 · 장소 · 용어는 소속 칸이 빠지며 세력은 「속한 국가 (선택)」 + 안내 한 줄. " + replay())


def wiki_confirm():
    d = dlg("「에드먼드 그레이」를 삭제할까요?",
            "삭제하면 되돌릴 수 없어요. 다른 문서의 관계와 소속에서도 빠져요. 목록에서 치워 두기만 하려면 「보관」을 쓰세요.", cls="vg-2-dlgmv")
    b = wrap(doc_top() + doc_body_html() + '<div class="v4-dim vg-2-dimmv"></div>' + d)
    return fig(b, cls="mv", label="④ 확인 창 — ⋮ 「삭제」",
               sub="앱 글 그대로(PageDetailScreen.kt 723–735): 「보관」을 권하는 글 · 취소 / 삭제. 창은 앱 M3(28dp · surfaceContainer · 명조 Bold 제목 — 붓질 띠 없음), 확인 단추만 G 육각(error 글). "
                   "덮개 검정 .32(흐림 없이) · 창 300ms 강조 감속. 위 막대 2단 머리는 덮개 아래로 그대로 보인다. " + replay())


def wiki_empty():
    em = empty_("아직 위키 문서가 없어요", "오른쪽 아래 + 를 눌러 첫 문서를 만들어 보세요. 인물 · 국가 · 세력 · 장소 · 용어 · 사건으로 나눠 정리할 수 있어요.")
    b = wrap(tbar("위키", lead="menu") + '<div class="vg-2-pg2">' + sfield("이름 · 본문 검색")
             + wchips(zero=True) + f'<div style="padding-top:28px">{em}</div></div>' + fab("새 문서"))
    return fig(b, label="⑤ 빈 상태 — 문서가 없는 위키",
               sub="찾기 칸 · 칩 줄(「전체 0」 …)은 앱처럼 그대로, 격자 자리에 EmptyState(WikiListScreen.kt 152–158): 명조 Bold 제목 + 앱 글 한 문단 — 그림 없음. "
                   "검색 결과가 없으면 「「유리등」에 맞는 문서가 없어요」, 분류만 비면 「아직 국가 문서가 없어요」(①에서 눌러 보기). G가 바꾼 것은 떠 있는 단추 모양뿐.")


def doc_lower():
    # 앱 순서: 인포박스 → 문단들 → 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(PageDetailScreen 본문 열)
    return ('<div class="vg-2-dc" style="padding-top:0;margin-top:-13px">' + infobox(INFO[4:5])
            + section(2, "연회 다음 날") + '<p class="vg-2-pp2">식기장 자물쇠는 처음부터 잠겨 있었다고 그는 말한다.</p>'
            + '<div class="vg-2-h">각주</div><div class="vg-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div>'
            + '<div class="vg-2-h">관계</div>'
            + '<div class="vg-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            + '<div class="vg-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            + '<div class="vg-2-h s">이 문서를 가리키는 관계</div>'
            + '<div class="vg-2-rl"><span class="n">리안</span><span class="l">용의자</span></div>'
            + '<div class="vg-2-h">연루된 사건</div>'
            + '<div class="vg-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난<small>연회 다음 날 아침, 은 식기 넷이 사라졌다.</small></span></div>'
            + '</div>')


def wiki_light():
    tst = notice("「에드먼드 그레이」를 보관했어요", "되돌리기", inverse=True, cls="vg-2-rtmv")
    return fig(wrap(doc_top() + doc_lower() + tst), dark=False, cls="mv",
               label="⑥ 밝게 — 아래로 넘긴 본문 + 괘선 알림",
               sub="앱 밝게: 바탕 #F9F9F9 · 인포박스 #FFFFFF + 위 2dp 금 선 #A08F7C. 인포박스 끝 → 마지막 문단 → 각주 → 관계 → 이 문서를 가리키는 관계 → 연루된 사건(앱 순서 PageParts.kt 445 · 513 · 540 · EventParts.kt 104), 줄 48dp(38px) — 누르면 그 문서. "
                   "각주 번호 · 관계 이름 = 앱 링크 #3A4A8C, 사건 때 = 앱 금 글씨 #76685A 굵게(5.2:1). 아래 G 괘선 알림(밝게: 괘선 #bbbbbb · 마름모 #646464 · 되돌리기 보라 #4B3AA6). " + replay())


def wiki_wide():
    rows = ('<div class="vg-2-h">관계</div>'
            '<div class="vg-2-rl"><span class="n">마거릿 인</span><span class="l">부하</span></div>'
            '<div class="vg-2-rl"><span class="n">식기장</span><span class="l">관리</span></div>'
            '<div class="vg-2-h">연루된 사건</div>'
            '<div class="vg-2-ev"><span class="t">연회 다음 날 아침</span><span class="n">은 식기 도난</span></div>')
    left = ('<div class="vg-2-wl">' + whead() + section(1, "개요") + f'<p class="vg-2-pp2">{P1}</p>'
            + section(2, "연회 다음 날") + '<div class="vg-2-h">각주</div><div class="vg-2-fl"><b>[1]</b>연회 전날 밤 식기 목록에 서명했다.</div></div>')
    right = '<div class="vg-2-wr">' + infobox(INFO[1:4], header=True) + rows + '</div>'
    top = doc_top(style="top:0;left:213px", flat=True)
    return wfig(wrap(panel("위키", cur_doc="에드먼드 그레이", scroll=186) + top + left + right), h=570, w=700,
                label="⑦ 펼친 화면 — 패널 + 문서 두 칸 · 920dp",
                sub="패널 280dp가 늘 보이므로 문서 칸이 600dp를 넘어야 앱이 두 칸으로 나눈다(PageDetailScreen.kt 123 · 796, Root.kt 287 · 377) — 이 그림은 폭 920dp, 840dp에서는 한 칸. "
                    "왼쪽 머리 · 본문 · 각주, 오른쪽(min(40%, 320dp)) 인포박스 — 여기서만 머리 띠가 붙는다(markContainer #262319 + 금 분류 글 「인물」 + 금 배지, PageParts.kt 236–266). "
                    "패널 = 앱 반대 색 띠, 최근 위키 문서의 지금 문서 「에드먼드 그레이」 = 띠 위 진한 글. G가 바꾼 곳은 위 막대 2단 머리 하나.")


WK_REF = [
    ("문서 위 막대", "2단 머리: 부제 「위키 · 인물」을 제목 위 작은 명조 줄로 · 목록(루트)은 한 줄", "2단 머리 — 5", "← · 제목 · 저장 상태 · ★ 금 · 자물쇠 · ⋮ · 64dp(PageDetailScreen.kt 374–420)"),
    ("떠 있는 단추 「새 문서」", "육각(+만) · 앱 surface + hairline + 그림자", "육각 알약 — 5", "자리 · 칩에 따라 바뀌는 이름(읽어 주기)(WikiListScreen.kt 101–106)"),
    ("새 문서 「만들기」", "육각 · 앱 primary 면 · 이름이 비면 끔", "육각 알약 — 5", "「취소」 테 단추 · 종류 캡슐 · 입력칸 · 소속(NewDocSheet.kt 255–330)"),
    ("확인 창 「삭제」", "육각 · 창 면 + 3:1 테 + error 글", "육각 알약 — 5", "글 · 취소 자리(PageDetailScreen.kt 723–735)"),
    ("보관 알림", "괘선 알림 · 면 surface · 되돌리기 보라", "괘선 사이 알림 — 4", "글 · 되돌리기 · 짧게(Short)(PageDetailScreen.kt 307). 앱은 M3 기본 스낵바(반대 색 면)"),
    ("목록 · 칩 · 카드", "바꾸지 않음", "—", "찾기 알약 · FilterChip 라일락 고름 · CvCard 16dp(WikiListScreen.kt 108–230 · AccentColors.kt 43–61)"),
    ("문서 본문 · 인포박스", "바꾸지 않음", "—", "머리 · 인포박스 16dp + 2dp 금 선 · 섹션 · 각주 · 관계 · 사건(PageParts.kt 106–300)"),
    ("메뉴 · 라디오 창 · 빈 상태 · 패널", "바꾸지 않음", "—", "PageDetailScreen.kt 395–440 · wiki Dialogs.kt 163–188 · WikiListScreen.kt 147–163 · ProjectPanel"),
]
WK_SPEC = [
    ("문서 위 막대(2단 머리)", "위 줄 11sp → 9px 명조 자간 .06em · 제목 20sp 명조 Bold · 오른쪽 아이콘 48dp 셋", "★ = 앱 금 #C2AE98 / #76685A", "—"),
    ("떠 있는 단추 · 만들기 · 삭제(육각)", "원고 표와 같음", "만들기 = primary · 끔 12% / 38%", "시트 450 / 300ms · 창 300 / 150ms"),
    ("괘선 알림(보관)", "원고 표와 같음", "면 surface(앱 M3 기본은 반대 색 #eeeeee / #202020 — G는 다른 화면과 같게 surface)", "150 + 괘선 300ms"),
    ("분류 칩(앱)", "32dp(25px) 그림 · 누르는 자리 48dp · 글 14sp · 아이콘 18dp · 모서리 8dp", "테 #8c8c8c / #7a7a7a · 고름 = 라일락 #BDB6CF / #6E6491 테 + #24212E / #EFECF6 면", "고름 즉시"),
    ("카드(앱)", "최소 폭 168dp · 안 12dp · 모서리 16dp · 제목 17sp 명조 · 설명 14sp 2줄", "surface · hairline · 그림자 1dp", "눌림 = 리플(시안은 면 옅게)"),
    ("새 문서 종류 캡슐(앱)", "칸 40dp(31.6px) · 글 13sp 굵게 · 홈 안 3dp", "홈 surfaceContainer · 고른 칸 surface + outline 1dp", "고름 즉시"),
    ("동작 줄이기", "—", "—", "시트 · 창 · 메뉴 · 알림 = 투명도 150ms, 괘선 즉시"),
]
WK_REVIEW = [
    ("사용성", "누르는 크기", "육각 38 · 44px · 메뉴 줄 38px · 라디오 줄 41px · 관계 줄 38px · 아이콘 38px", "주의: 종류 칸 31.6px · 칩 그림 25px = 앱 40 · 32dp 그대로(칩 누르는 자리는 M3가 48dp로 넓힘)"),
    ("사용성", "글 · 대비", "2단 머리 위 줄 9px #9a9aa3 6.3:1 · 금 때 #C2AE98 8.7:1 · 밝게 금 5.2:1 · 칩 글 11px", ""),
    ("사용성", "흐름", "앱 그대로(칩 · 격자 · 문서 순서 · 메뉴 · 라디오 · 보관 되돌리기 · 삭제)", ""),
    ("난잡함", "장식 종류(폰 하나)", "목록 1(육각 단추) · 문서 1–2(2단 머리 · 알림 뜰 때 괘선)", "본문 장식 0"),
    ("난잡함", "강조색 자리", "금 1–4(★ · 인포박스 선 · 사건 때) · 남보라 0–4(링크) · 라일락(칩 · 분류 글) · 보라 0–1 — 앱과 같음", "G가 더한 색 0"),
    ("난잡함", "은빛 궁전 느낌", "약함 — 문서 위 막대의 작은 명조 위 줄이 가장 눈에 띄는 차이. 목록 화면은 앱과 거의 같다", "솔직한 평가"),
]


# ═════════════════════ 눌러 보기 ═════════════════════
JS = r"""<script>(()=>{
const PH={dl:w=>w?w+'의 대사':'대사',dr:()=>'지침 (행동·연기 지시)',sc:()=>'장면 (때·곳)'};
const CK='<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const CK2='<svg class="ic" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"></path></svg>';
const reanim=(el,c)=>{el.classList.remove(c);void el.offsetWidth;el.classList.add(c);};
const scale=S=>S.getBoundingClientRect().width/S.offsetWidth||1;
/* 알림(앱 스낵바 · G 괘선 알림 공통): 보이기 · 되돌리기 */
const showNote=(n,ms,undo)=>{n.hidden=false;reanim(n,'op');clearTimeout(n._t);n._t=setTimeout(()=>{n.hidden=true;},ms);n._u=undo;};
document.querySelectorAll('.vg-2-v [data-undo]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();const n=b.closest('.vg-2-rt,.vg-2-snk');if(n._u)n._u();n.hidden=true;}));
/* 원고 ① 종류 · 화자 메뉴 · 문서 연결 시트 */
document.querySelectorAll('.pf.vg-2-mlive .ph').forEach(ph=>{
  const cp=ph.querySelector('.vg-2-cp'), menu=ph.querySelector('.vg-2-spk'), pt=ph.querySelector('.vg-2-fd .pt'), who=ph.querySelector('.vg-2-who'),
        sh=ph.querySelector('.vg-2-docs'), dim=ph.querySelector('.v4-dim');
  let cur='리안';
  const setPh=()=>{pt.textContent=PH[cp.dataset.m](cur);};
  const closeSheet=()=>{if(sh.hidden)return;reanim(sh,'vg-2-down');sh.classList.remove('vg-2-up');setTimeout(()=>{sh.hidden=true;dim.hidden=true;sh.classList.remove('vg-2-down');},300);};
  ph.addEventListener('click',e=>{
    if(!sh.hidden){if(!e.target.closest('.vg-2-docs')||e.target.closest('[data-pick]'))closeSheet();return;}
    const m=e.target.closest('.vg-2-seg [data-m]'), w=e.target.closest('[data-who]');
    if(m){cp.dataset.m=m.dataset.m;cp.querySelectorAll('.vg-2-seg span').forEach(x=>x.classList.toggle('on',x===m));menu.hidden=true;setPh();return;}
    if(w){cur=w.dataset.who;menu.querySelectorAll('.ck').forEach(c=>c.innerHTML='');const ck=w.querySelector('.ck');if(ck)ck.innerHTML=CK;
      const a=w.querySelector('.vg-2-av');who.innerHTML=a?a.outerHTML.replace(/ style="[^"]*"/,''):'<span class="vg-2-av">?</span>';menu.hidden=true;setPh();return;}
    if(e.target.closest('[data-a=who]')&&cp.dataset.m==='dl'){menu.hidden=!menu.hidden;if(!menu.hidden)reanim(menu,'op');return;}
    if(e.target.closest('[data-a=att]')&&cp.dataset.m==='dr'){menu.hidden=true;sh.hidden=false;dim.hidden=false;reanim(sh,'vg-2-up');reanim(dim,'vg-2-dimin');return;}
    if(!e.target.closest('.vg-2-spk')) menu.hidden=true;
  });
});
/* 원고 ② 장 목록 ⋮ → 보관 → 알림 */
document.querySelectorAll('.pf.vg-2-mcl .ph').forEach(ph=>{
  const S=ph.querySelector('.vg-2-v'), menu=ph.querySelector('.vg-2-cm'), rows=[...ph.querySelectorAll('.vg-2-ch')], note=ph.querySelector('.vg-2-rt,.vg-2-snk');
  let openRow=null;
  const close=()=>{menu.hidden=true;openRow=null;};
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-arc]')&&openRow){const r=openRow;close();r.classList.add('gone');
      note.querySelector('b').textContent='「'+r.dataset.t+'」'+(/[가-힣]$/.test(r.dataset.t)&&((r.dataset.t.charCodeAt(r.dataset.t.length-1)-44032)%28)?'을':'를')+' 보관했어요';
      showNote(note,6000,()=>r.classList.remove('gone'));return;}
    const mo=e.target.closest('[data-a=more]');
    if(mo){const r=mo.closest('.vg-2-ch');
      if(openRow===r){close();return;}
      openRow=r;const vis=rows.filter(x=>!x.classList.contains('gone')),i=vis.indexOf(r);
      menu.querySelector('[data-u]').classList.toggle('off',i===0);menu.querySelector('[data-d]').classList.toggle('off',i===vis.length-1);
      menu.hidden=false;const k=scale(S),s=S.getBoundingClientRect(),rr=r.getBoundingClientRect();
      let top=(rr.bottom-s.top)/k-8; if(top+menu.offsetHeight>600){top=(rr.top-s.top)/k-menu.offsetHeight+8;menu.classList.add('upw');}else menu.classList.remove('upw');
      menu.style.top=top+'px';menu.style.right='9px';reanim(menu,'op');return;}
    close();
  });
});
/* 원고 ④ 길게 = 들림 → 메뉴 · 끌기 · 삭제 확인 · 되돌리기 */
document.querySelectorAll('.pf.vg-2-mdm .ph').forEach(ph=>{
  const S=ph.querySelector('.vg-2-v'), bd=ph.querySelector('.vg-2-bd'), menu=ph.querySelector('.vg-2-bm'), dim=ph.querySelector('.v4-dim'),
        dlg=ph.querySelector('.vg-2-del'), tst=ph.querySelector('.vg-2-rt,.vg-2-snk'), cp=ph.querySelector('.vg-2-cp');
  let lifted=null, timer=null, fired=false, press=null, drag=false, y0=0;
  const sink=()=>{if(lifted){lifted.classList.remove('lift','drag');lifted.style.transform='';}};
  const close=()=>{menu.hidden=true;sink();};
  const shut=()=>{dlg.classList.remove('op');reanim(dlg,'cl');setTimeout(()=>{dlg.hidden=true;dim.hidden=true;dlg.classList.remove('cl');},150);};
  const openMenu=b=>{
    ['dl','dr','sc'].forEach(t=>menu.querySelector('.to-'+t).style.display=(b.dataset.t===t)?'none':'');
    menu.hidden=false;menu.classList.remove('upw');
    const k=scale(S), s=S.getBoundingClientRect(), r=b.getBoundingClientRect(), h=menu.offsetHeight, lim=620-cp.offsetHeight-6;
    let top=(r.bottom-s.top)/k+4;
    if(top+h>lim){const up=(r.top-s.top)/k-4-h; if(up>=78){top=up;menu.classList.add('upw');} else top=Math.max(78,lim-h);}
    menu.style.top=top+'px';menu.style.left='40px';reanim(menu,'op');};
  const lift=b=>{if(lifted&&lifted!==b)sink();lifted=b;b.classList.add('lift');openMenu(b);};
  bd.addEventListener('pointerdown',e=>{const b=e.target.closest('.vg-2-b');if(!b||e.button===2)return;fired=false;drag=false;press=b;y0=e.clientY;clearTimeout(timer);
    timer=setTimeout(()=>{fired=true;lift(b);try{b.setPointerCapture(e.pointerId);}catch(_){}} ,450);});
  bd.addEventListener('pointermove',e=>{
    if(!fired||!lifted||lifted!==press)return;
    const dy=(e.clientY-y0)/scale(S);
    if(!drag&&Math.abs(dy)>6){drag=true;menu.hidden=true;lifted.classList.add('drag');}
    if(drag)lifted.style.transform='translateY('+dy+'px) scale(1.01)';});
  const up=()=>{clearTimeout(timer);
    if(drag&&lifted){const b=lifted, mid=b.getBoundingClientRect().top+b.getBoundingClientRect().height/2;
      const sib=[...bd.querySelectorAll('.vg-2-b:not(.gone)')].filter(x=>x!==b);
      let before=null;for(const x of sib){const r=x.getBoundingClientRect();if(mid<r.top+r.height/2){before=x;break;}}
      b.style.transform='';bd.insertBefore(b,before);drag=false;b.classList.remove('drag');setTimeout(()=>{b.classList.remove('lift');lifted=null;},20);}
    press=null;};
  ['pointerup','pointercancel'].forEach(t=>bd.addEventListener(t,up));
  bd.addEventListener('pointerleave',()=>{if(!fired)clearTimeout(timer);});
  document.fonts.ready.then(()=>{if(!lifted)lift(bd.querySelector('[data-id=b7]'));});
  bd.addEventListener('contextmenu',e=>{const b=e.target.closest('.vg-2-b');if(b){e.preventDefault();clearTimeout(timer);fired=true;lift(b);}});
  ph.addEventListener('click',e=>{
    if(fired&&e.target.closest('.vg-2-bd')){fired=false;return;}
    fired=false;
    const a=e.target.closest('[data-a]');
    if(a&&a.dataset.a==='del'){dlg.querySelector('[data-pv]').textContent='「'+lifted.dataset.pv+'」\n삭제한 뒤 잠깐 「되돌리기」로 되살릴 수 있어요.';menu.hidden=true;dim.hidden=false;dlg.hidden=false;reanim(dim,'vg-2-dimin');reanim(dlg,'op');return;}
    if(a&&a.dataset.a==='no'){shut();close();return;}
    if(a&&a.dataset.a==='yes'){shut();const g=lifted;close();g.classList.add('gone');showNote(tst,6000,()=>g.classList.remove('gone'));return;}
    if(e.target.closest('.vg-2-dlg'))return;
    if(e.target.closest('.vg-2-bm'))return;
    close();
  });
});
/* 보드 ① 고르기 · 연결 · 관계 연결 시트 */
document.querySelectorAll('.pf.vg-2-blive .ph').forEach(ph=>{
  const bar=ph.querySelector('.vg-2-bar'), lb=ph.querySelector('.vg-2-lb'), sheet=ph.querySelector('.vg-2-rels'), dim=ph.querySelector('.v4-dim'),
        add=ph.querySelector('.vg-2-addb'), inp=ph.querySelector('[data-in]'), val=inp.querySelector('[data-v]'), nl=ph.querySelector('.vg-2-el.new');
  let sel=null, state='';
  const show=st=>{state=st;bar.hidden=st!=='picked';lb.hidden=st!=='linking';add.hidden=st==='picked'||st==='linking';dim.hidden=sheet.hidden=st!=='asking';
    if(st==='asking'){reanim(sheet,'vg-2-up');reanim(dim,'vg-2-dimin');}};
  const strong=id=>{ph.querySelectorAll('.vg-2-ln g[data-e]').forEach(g=>g.classList.remove('strong'));ph.querySelectorAll('.vg-2-el').forEach(l=>l.classList.remove('st'));
    if(!id)return;({c1:['e1','e2'],c2:['e1','e4'],c3:['e2','e3'],c4:['e3'],c5:['e4'],c6:[]})[id].forEach(x=>ph.querySelector('.vg-2-ln g[data-e='+x+']').classList.add('strong'));};
  const unsel=()=>{ph.querySelectorAll('.vg-2-n').forEach(c=>c.classList.remove('on'));sel=null;strong(null);};
  const reset=()=>{ph.classList.remove('linked','named');nl.classList.remove('has');val.textContent='예: 스승';val.className='ph0';inp.classList.remove('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('on'));};
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-b]'), c=e.target.closest('.vg-2-n'), r=e.target.closest('[data-rel]');
    if(r){val.textContent=r.dataset.rel;val.className='';inp.classList.add('on');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('on',x===r));return;}
    if(e.target.closest('[data-cancel]')){show('');unsel();return;}
    if(a){const v=a.dataset.b;
      if(v==='link'&&sel&&sel.dataset.id==='c6'){unsel();show('linking');return;}
      if(v==='save'||v==='bare'){const t=(v==='save'&&val.className!=='ph0')?val.textContent:'';nl.textContent=t;nl.classList.toggle('has',!!t);
        show('');ph.classList.add('named');unsel();return;}
      return;}
    if(state==='asking'){if(!e.target.closest('.vg-2-rels')){show('');ph.classList.remove('linked');reset();}return;}
    if(state==='linking'){if(c&&c.dataset.id==='c5'&&!ph.classList.contains('linked')){ph.classList.add('linked');c.classList.add('on');setTimeout(()=>{unsel();show('asking');},420);}return;}
    if(c){unsel();sel=c;c.classList.add('on');strong(c.dataset.id);
      bar.querySelector('.tt').textContent=c.dataset.t+' · '+(c.dataset.kind||'');
      const f=bar.querySelector('[data-b=open]');const memo=c.dataset.kind==='메모';f.querySelector('span').textContent=memo?'편집':'열기';
      bar.querySelector('[data-b=link]').classList.toggle('off',c.dataset.id!=='c6'||ph.classList.contains('named'));
      show('picked');return;}
    if(e.target.closest('.vg-2-cv')){show('');unsel();if(ph.classList.contains('named'))reset();}
  });
});
/* 보드 ③ 노드 추가 → 문서 노드 */
document.querySelectorAll('.pf.vg-2-bsheet .ph').forEach(ph=>{
  const adds=ph.querySelector('.vg-2-adds'), picks=ph.querySelector('.vg-2-picks'), lab=ph.querySelector('[data-addl]'), addb=ph.querySelector('[data-b=add]'), all=ph.querySelector('[data-all]');
  const rows=[...ph.querySelectorAll('[data-ck]')];
  const sync=()=>{const n=rows.filter(r=>r.classList.contains('on')).length;
    lab.textContent=n?n+'개 추가':'추가';addb.classList.toggle('off',!n);all.textContent=n===rows.length?'선택 해제':'전체 선택';};
  const setRow=(r,on)=>{r.classList.toggle('on',on);const k=r.querySelector('.vg-2-ck');k.classList.toggle('on',on);k.innerHTML=on?CK2:'';};
  sync();
  ph.addEventListener('click',e=>{
    if(e.target.closest('[data-s=docs]')){adds.hidden=true;picks.hidden=false;reanim(picks,'vg-2-up');return;}
    const r=e.target.closest('[data-ck]'); if(r){setRow(r,!r.classList.contains('on'));sync();return;}
    if(e.target.closest('[data-all]')){const on=!rows.every(x=>x.classList.contains('on'));rows.forEach(x=>setRow(x,on));sync();return;}
    if(e.target.closest('[data-b=x]')||e.target.closest('[data-b=add]')){picks.hidden=true;adds.hidden=false;rows.forEach(x=>setRow(x,false));sync();reanim(adds,'vg-2-up');return;}
  });
  const fig=ph.closest('figure'); if(fig) fig.querySelector('.rp')?.addEventListener('click',()=>{picks.hidden=true;adds.hidden=false;rows.forEach(x=>setRow(x,false));sync();});
});
/* 위키 ① 칩 */
const NAMES={person:'인물',nation:'국가',faction:'세력',place:'장소',term:'용어',event:'사건'};
document.querySelectorAll('.pf.vg-2-wlist .ph').forEach(ph=>{
  let sel=null;
  const fb=ph.querySelector('[data-fab]'), em=ph.querySelector('.vg-2-wempty');
  ph.addEventListener('click',e=>{
    const c=e.target.closest('[data-c]'); if(!c) return;
    const k=c.dataset.c; sel=(k==='all'||k===sel)?null:k;
    ph.querySelectorAll('[data-c]').forEach(x=>x.classList.toggle('on',(x.dataset.c==='all'&&!sel)||x.dataset.c===sel));
    let n=0; ph.querySelectorAll('.vg-2-card').forEach(x=>{const on=!sel||x.dataset.k===sel;x.style.display=on?'':'none';if(on)n++;});
    fb.setAttribute('aria-label',sel?('새 '+NAMES[sel]+' 문서'):'새 문서');
    em.hidden=!!n;
    if(!n) em.innerHTML='<div class="vg-2-empty"><b>아직 '+NAMES[sel]+' 문서가 없어요</b><p>오른쪽 아래 + 를 누르면 '+NAMES[sel]+' 문서를 바로 만들어요.</p></div>';
  });
});
/* 위키 ② ⋮ 메뉴 → 분류 변경 · 보관 */
document.querySelectorAll('.pf.vg-2-wdoc .ph').forEach(ph=>{
  const m=ph.querySelector('.vg-2-wm'), cd=ph.querySelector('.vg-2-catd'), dim=ph.querySelector('.v4-dim'), note=ph.querySelector('.vg-2-rt,.vg-2-snk');
  const shut=()=>{cd.classList.remove('op');reanim(cd,'cl');setTimeout(()=>{cd.hidden=true;dim.hidden=true;cd.classList.remove('cl');},150);};
  ph.addEventListener('click',e=>{
    if(!cd.hidden){const r=e.target.closest('[data-rc]');
      if(r){cd.querySelectorAll('.vg-2-ra').forEach(x=>x.classList.toggle('on',x.parentNode===r));setTimeout(shut,180);return;}
      if(e.target.closest('[data-w=close]')||!e.target.closest('.vg-2-catd'))shut();return;}
    if(e.target.closest('[data-w=cat]')){m.hidden=true;cd.hidden=false;dim.hidden=false;reanim(dim,'vg-2-dimin');reanim(cd,'op');return;}
    if(e.target.closest('[data-w=arc]')){m.hidden=true;showNote(note,4000,null);return;}
    if(e.target.closest('[data-w=menu]')){m.hidden=!m.hidden;if(!m.hidden)reanim(m,'op');return;}
    m.hidden=true;
  });
});
/* 위키 ③ 새 문서 — 분류 칸 */
const SUB={person:'예: 견습 항해사',nation:'예: 등대로 이어진 북쪽 섬나라',faction:'예: 안개 속 항로를 파는 사람들',place:'예: 북해 연합의 큰 항구',term:'예: 안개 속에서 들리는 목소리',event:'예: 겨울 내내 항구가 막힘'};
const AFL={person:'소속 (선택)',faction:'속한 국가 (선택)',event:'상위 사건 (선택)'};
document.querySelectorAll('.pf.vg-2-wsheet .ph').forEach(ph=>{
  const nm=ph.querySelector('[data-nm]'), sub=ph.querySelector('[data-sub]'), af=ph.querySelector('[data-af]'), afl=ph.querySelector('[data-afl]'), fn=ph.querySelector('[data-fnote]');
  ph.addEventListener('click',e=>{
    const t=e.target.closest('.vg-2-nds [data-k]'); if(!t) return; const k=t.dataset.k;
    ph.querySelectorAll('.vg-2-nds [data-k]').forEach(x=>x.classList.toggle('on',x===t));
    nm.textContent=NAMES[k]+' 이름'; sub.textContent=SUB[k];
    af.hidden=!AFL[k]; if(AFL[k]) afl.textContent=AFL[k]; fn.hidden=k!=='faction';
  });
});
})();</script>"""


DIFF_MS = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 떠 있는 단추는 앱처럼 「+」만(다른 변형의 「새 장」 글은 앱 화면에 없는 글 — 앱은 이름을 읽어 주기로만 가진다). '
           '② 2단 머리는 앱에 부제가 있는 위 막대에만(편집기 · 위키 문서). 루트 화면 · 시트 제목에는 위 줄을 만들지 않았다(만들면 앱에 없는 글). '
           '③ 괘선 알림의 면은 surface로 깔았다(괘선만 두면 본문 글과 겹쳐 읽기 어려움 — 앱 스낵바 면 자리). ④ 블록 · 입력 묶음 · 메뉴 · 시트는 앱과 한 픽셀도 다르게 하지 않았다.</p>')
DIFF_BD = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 판 · 노드 · 선은 앱 MapCanvas 그대로(다른 변형의 찢긴 종이 · 흰 테 사진 · 끝 원 점선은 G의 「앱 그대로」와 맞지 않아 뺐다). '
           '② 연결 안내(LinkBanner)는 스낵바가 아니라서 괘선 알림으로 바꾸지 않았다. ③ 아래 막대 「연결」 · 오른쪽 칸 「연결」 · 빈 상태 「문서로 시작」은 주 동작이지만 브리프의 육각 자리(떠 있는 단추 · 시트 · 확인 창) 밖이라 앱 모양. '
           '④ 300 틀에 문서 노드(168dp) 두 열이 빠듯해 노드를 엇갈려 놓았다(크기는 앱 그대로). 연결 순간 앱 「은 줄」 효과(900ms, Moments.kt LINK)는 그대로 남기되 이 그림에서는 선이 300ms에 드러나는 것으로 대신했다.</p>')
DIFF_WK = ('<p class="note v4-ref"><b>일부러 다르게 한 것</b> · ① 위키 분류 칩 · 관계 칩 고름 = 앱 코드 그대로 라일락 subtle 테 + 옅은 면(#BDB6CF / #24212E · 밝게 #6E6491 / #EFECF6 — WikiListScreen.kt 101–163 · AccentColors.kt 43–61). 종류 캡슐 · 고르기 막대도 앱 그대로 무채(고른 칸 = surface + 테). '
           '② 위키 보관 알림은 앱이 M3 기본 스낵바(반대 색 면 #eeeeee)라 다른 화면(surface 면)과 다르다. G 괘선 알림은 세 화면 모두 surface 면으로 맞췄다. '
           '③ 브리프 판 #1a1a1a · 누르는 칸 테 #8c8c8c는 앱 토큰(#191919 · outline #606060)과 조금 다르다 — 브리프 값을 따랐다. ④ 패널 줄 · 네모는 앱 48 · 40dp(38 · 31.6px)로 그렸다(브리프 46 · 38px와 다름 — 정해 주실 것).</p>')

SECTIONS = [
    {"id": "vg-manuscript", "nav": "원고", "title": "원고 — 위 막대 한 줄만 2단 머리로, 나머지는 앱 그대로",
     "lede": "장 편집기 · 장 목록 · 메뉴 · 시트 · 확인 창 · 빈 상태 · 밝게 · 펼친 화면. 구성 · 글 · 색 · 모서리 · 테 · 그림자 · 누르는 순서는 지금 앱 그대로. "
             "G가 얹은 것은 셋: 편집기 위 막대 2단 머리(부제 「원고」를 위로) · 주 단추 육각(떠 있는 단추 · 확인 창 「삭제」) · 괘선 알림(블록 삭제 · 장 보관). "
             "둘째 장은 같은 화면의 「앱 지금」 — 두 장을 견주면 G가 바꾼 곳만 보인다.",
     "items": [ed_live(), appnow(ed_live), ms_list(), ed_sheet(), ed_confirm(), ms_empty(), ed_light(), ed_wide()],
     "notes": notes(MS_REF, MS_SPEC, MS_REVIEW, DIFF_MS)},
    {"id": "vg-board", "nav": "추리 보드", "title": "추리 보드 — 앱 보드 그대로, 주 단추만 육각",
     "lede": "판 · 노드 · 선 · 아래 막대 · 연결 안내 · 오른쪽 칸은 지금 앱 MapCanvas · NodesScreen 그대로(단서판 종이 · 사진 없음). "
             "보드는 루트 화면이라 위 막대에 부제가 없고 스낵바도 없어서, G가 닿는 곳은 육각 셋뿐 — 떠 있는 단추 · 시트 주 단추(저장 · N개 추가) · 확인 창 「제거」.",
     "items": [board_live(), appnow(board_live), board_menu(), board_sheet(), board_confirm(), board_empty(), board_light(), board_wide()],
     "notes": notes(BD_REF, BD_SPEC, BD_REVIEW, DIFF_BD)},
    {"id": "vg-wiki", "nav": "위키", "title": "위키 — 문서 위 막대 2단 머리 · 육각 · 괘선 알림",
     "lede": "목록 · 문서 · 시트 · 확인 창의 구성 · 글 · 순서 · 색은 지금 앱 위키 그대로. G가 얹은 것: 문서 위 막대 2단 머리(「위키 · 인물」을 위로) · 육각(떠 있는 단추 · 「만들기」 · 「삭제」) · 괘선 알림(보관). "
             "인포박스 금 선 · 사건 때 · ★는 앱 금, 칩 고름은 앱 라일락, 라디오 · 포커스는 앱 보라.",
     "items": [wiki_list(), appnow(wiki_list), doc_view(), wiki_sheet(), wiki_confirm(), wiki_empty(), wiki_light(), wiki_wide()],
     "notes": notes(WK_REF, WK_SPEC, WK_REVIEW, DIFF_WK) + JS},   # 눌러 보기 JS는 세 구역 DOM이 다 나온 뒤(마지막 구역)
]
