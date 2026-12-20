"""2판 정밀 시안 — 위키 문서 「신상 기록철」 (접두사 hw-).

화면: 위키 문서(인물 · 장소). 머리(프로필 그림 · 이름 · 분류 · 소속) → 인포박스 → 본문 블록 → 각주 · 관계 · 「이 문서가 나오는 사건」.
위 막대 = 자물쇠(잠금 = 읽기, 풀면 고치기) · 별(즐겨찾기).
층: z0 책상(흰 대리석) / 서류철 · z1 뒤에 겹친 칸막이 종이 · z2 위 조명 · z3 신상 기록 카드(음각 타원 액자 · 클립 · 메모 쪽지)
    · z4 인포박스(박물관 이름표 카드) · 관계 끈 · 밀랍 봉인 · z5 막대.
지금 앱의 실제 효과: 밀랍 봉인(탐정 시안 gl.py SEAL 셰이더) — 「#se canvas」 하나가 재생, 나머지는 정지 그림(canvas[data-ses]).
참고안: 실버 팰리스 캐릭터 상세(검은 바탕 · 원형 아이콘 레일 · 큰 세리프 숫자), 사건 파일(N6 「Unknown Info」),
동화책 · 왕궁(흰 대리석 + 금 + 진홍), 바이오쇼크 인피니트 포스터 · 자판기 이름판(이중 머리카락 선), 리버스:1999 「딱딱한 종이 관성」.
"""
import math
import random

from base import ic, phone, wide, star4, medal, use, astrolabe, guilloche, torn_clip
from depth import layer, dust, cone, pool, lsflow, xp_button, lay_table

PREFIX = "hw-"
USES_DM = True     # 밀랍 봉인 셰이더(지금 앱)


# ───────── 칸막이 넘기기 CSS(라디오 상태마다 생성) ─────────
def _flip_css(pid, n, axis="x"):
    out = []
    for k in range(n):
        sel = f".ph:has(#{pid}-t{k}:checked)"
        out.append(f"{sel} .hw-tab[for={pid}-t{k}]{{background-color:var(--pp);color:var(--ppi);z-index:6;height:25px;box-shadow:0 -1px 0 var(--hi),-1px 0 0 var(--shc),1px 0 0 var(--shc)}}")
        out.append(f"{sel} .hw-tab[for={pid}-t{k}] .n{{color:color-mix(in srgb,var(--mk) 55%,var(--ppi))}}")
        for i in range(n):
            s = f"{sel} .{pid}-s{i}"
            if i < k:
                tf = "perspective(760px) rotateX(-80deg)" if axis == "x" else "perspective(900px) rotateY(-92deg)"
                inst = "transition:none!important;" if i < k - 1 else ""
                out.append(f"{s}{{transform:{tf};opacity:0;z-index:5;{inst}}}{s},{s} *{{pointer-events:none!important}}")
            elif i == k:
                out.append(f"{s}{{transform:none;opacity:1;z-index:4}}")
            else:
                d = i - k
                tf = f"translateY({-4 * d}px) rotate({.5 * d * (1 if i % 2 else -1)}deg)" if axis == "x" else f"translateX({4 * d}px)"
                out.append(f"{s}{{transform:{tf};opacity:1;z-index:{3 - d};filter:brightness({1 - .05 * d})}}{s},{s} *{{pointer-events:none!important}}{s}>*{{visibility:hidden}}")
    return "\n".join(out)


CSS = r"""
.hw .scr{background:transparent}
.hw .lyr,.hw .lyr *{pointer-events:none}
.hw .hw-tab,.hw .lift,.hw .hw-red,.hw .hw-plus,.hw label,.hw button,.hw [data-gl]{pointer-events:auto}
.hw-rad{position:absolute;left:0;top:0;opacity:0;width:0;height:0;margin:0;pointer-events:none}

/* z0 책상 — 흰 대리석(결 + 맥) */
.hw-desk{position:absolute;inset:0;background:radial-gradient(120% 80% at 18% 0%,light-dark(rgba(255,255,255,.7),rgba(255,255,255,.03)),transparent 60%),
  radial-gradient(90% 60% at 80% 110%,light-dark(rgba(120,100,70,.10),rgba(0,0,0,.5)),transparent 70%),var(--grain,none) 0 0/120px 120px}
.hw-vein{position:absolute;inset:0;width:100%;height:100%;color:light-dark(rgba(112,98,76,.55),rgba(210,205,190,.22))}
.hw-vein.soft{filter:blur(2.2px);opacity:.55}

/* 서류철(z0 위) — 두께 · 금 인쇄 테두리 · 아래 기관 이름 */
.hw-fold{position:absolute;left:8px;right:8px;top:76px;bottom:-30px;border-radius:7px 7px 0 0;
  background-color:light-dark(#EDE6D4,#1B2246);background-image:linear-gradient(160deg,var(--hi),transparent 40%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px;
  box-shadow:0 .5px 0 var(--shd),1px 3px 6px -1px var(--shc),4px 16px 30px -10px var(--shd),inset 0 1px 0 var(--hi)}
.hw-fold::before{content:"";position:absolute;inset:7px 7px 0;border:1px solid color-mix(in srgb,var(--mk) 55%,transparent);border-bottom:0;border-radius:4px 4px 0 0;
  box-shadow:inset 0 0 0 2.5px color-mix(in srgb,var(--mk) 8%,transparent),inset 0 0 0 3px color-mix(in srgb,var(--mk) 35%,transparent)}
.hw-fold .edge{position:absolute;left:3px;right:-3px;top:4px;bottom:0;border-radius:7px 7px 0 0;z-index:-1;background:light-dark(#E2D9C3,#141a38);
  box-shadow:1px 2px 0 light-dark(#d6ccb3,#0e1330),2px 4px 0 light-dark(#cfc4aa,#0b0f28),3px 6px 8px -2px var(--shd)}

/* 칸막이 묶음 — 탭 · 종이 */
.hw-stack{position:absolute;left:18px;right:18px;top:110px;bottom:-14px}
.hw-tabs{position:absolute;left:0;right:0;top:-23px;height:25px;z-index:5}
.hw-tab{position:absolute;bottom:0;height:22px;min-width:54px;padding:0 10px;display:flex;align-items:center;justify-content:center;gap:4px;white-space:nowrap;cursor:pointer;
  font:500 10px/1 var(--fs);letter-spacing:.04em;color:var(--ink2);border-radius:7px 7px 0 0;z-index:1;
  background-color:light-dark(#E6DDC6,#232a55);background-image:linear-gradient(var(--hi),transparent 70%),var(--fiber,none);
  box-shadow:0 -1px 0 var(--hi),inset 0 -3px 4px -3px var(--shc);transition:height .25s var(--e-std),background-color .25s}
.hw-tab .n{font:500 10px/1 var(--fl);color:color-mix(in srgb,var(--ink2) 70%,transparent)}
.hw-tab:hover{color:var(--ink)}
.ph.live .hw-stack .hw-sht{transition:transform .62s cubic-bezier(.3,.7,.2,1),opacity .45s linear,filter .3s,translate .5s cubic-bezier(.2,0,0,1)}
.hw-sht{position:absolute;inset:0;transform-origin:50% 100%;border-radius:2px 2px 0 0;padding:14px 14px 0;overflow:hidden;
  background-color:var(--pp);color:var(--ppi);background-image:linear-gradient(158deg,var(--hi),transparent 42%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px;
  box-shadow:0 -.5px 0 var(--hi),0 .5px 0 var(--shd),.35px 1px 2px var(--shc),1px 3px 6px -1px var(--shc),2.5px 9px 16px -4px var(--shc)}
.hw-sht::after{content:"";position:absolute;inset:0;pointer-events:none;box-shadow:inset 0 1px 0 var(--hi),inset -1px 0 0 light-dark(rgba(0,0,0,.05),rgba(0,0,0,.3))}
.hw-under{position:absolute;inset:0;border-radius:2px;background-color:light-dark(#F6F1E4,#1a1f3f);background-image:var(--fiber,none);
  box-shadow:0 .5px 0 var(--shd),1px 2px 4px var(--shc),inset 0 1px 0 var(--hi)}

/* 신상 기록 — 머리 */
.hw-k{font:500 8.5px/1 var(--fs);letter-spacing:.14em;color:color-mix(in srgb,var(--ppi) 55%,transparent);display:flex;align-items:center;gap:5px;white-space:nowrap}
.hw-k b{font:500 9.5px/1 var(--fl);letter-spacing:.06em;color:color-mix(in srgb,var(--mk) 60%,var(--ppi))}
.hw-rec{position:absolute;border-radius:50%;
  background:radial-gradient(closest-side,color-mix(in srgb,var(--pp) 93%,#000),color-mix(in srgb,var(--pp) 84%,#000));
  box-shadow:inset 2px 5px 8px var(--shd),inset -1px -1.5px 0 var(--hi),0 1px 0 var(--hi)}
.hw-rec::before,.hw-rec::after{content:"";position:absolute;border-radius:50%;pointer-events:none;border:.8px solid color-mix(in srgb,var(--mk) 85%,transparent);
  filter:drop-shadow(0 .7px 0 var(--hi)) drop-shadow(0 -.5px 0 var(--lo))}
.hw-rec::before{inset:-5px}.hw-rec::after{inset:-9px;border-width:.6px;opacity:.75}
.hw-rec .gh{position:absolute;inset:0;display:grid;place-items:center;font:400 26px/1 var(--fd);color:color-mix(in srgb,var(--ppi) 18%,transparent)}
.hw-pic{position:absolute;border-radius:50%;cursor:grab;
  background:radial-gradient(75% 60% at 42% 24%,#8b867b,#4a4740 55%,#22211f);box-shadow:0 0 0 2.2px light-dark(#fbf8f1,#e6e1d6),var(--e1)}
.hw-pic .bust{position:absolute;inset:0;width:100%;height:100%;border-radius:50%;overflow:hidden}
.hw-pic .bust::after{content:"";position:absolute;inset:0;border-radius:50%;box-shadow:inset 0 0 16px rgba(0,0,0,.55);
  background:linear-gradient(150deg,rgba(255,244,220,.16),transparent 45%),repeating-linear-gradient(0deg,rgba(0,0,0,.05) 0 1px,transparent 1px 3px)}
.hw-pic.lift.up{box-shadow:0 0 0 2.2px light-dark(#fbf8f1,#e6e1d6),var(--e3)!important;rotate:-2deg!important}
.hw-clip{position:absolute;width:13px;height:32px;z-index:3;color:light-dark(#7f828b,#aeb1ba);filter:drop-shadow(1px 2px 1px rgba(0,0,0,.35))}
.hw-nm{position:absolute}
.hw-nm h4{font:400 25px/1.08 var(--fd);margin:5px 0 4px;color:var(--ppi);letter-spacing:.005em}
.hw-nm .ro{font:500 11px/1.3 var(--fsr);color:color-mix(in srgb,var(--ppi) 75%,transparent)}
.hw-nm .rl{height:9px;margin-top:7px;display:flex;align-items:center}
.hw-nm .rl i{flex:1;height:1px;background:linear-gradient(90deg,color-mix(in srgb,var(--mk) 80%,transparent),transparent)}
.hw-nm .rl .medal{margin-left:-2px}
.hw-memo{position:absolute}
.hw-memo .ppr{position:relative;padding:8px 9px 9px;font:400 10.5px/1.45 var(--fsr);color:var(--ppi);background-color:light-dark(#FBF6E3,#2a2f55)}
.hw-memo small{display:block;font:500 8px/1 var(--fs);letter-spacing:.12em;color:color-mix(in srgb,var(--ppi) 50%,transparent);margin-bottom:4px}

/* 리본 · 밀랍 */
.hw-rib{position:absolute;height:22px;transform-origin:0 50%;z-index:2;
  background-color:var(--cr);background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 1px,transparent 1px 2.5px),
  linear-gradient(rgba(255,255,255,.14),transparent 30%,transparent 70%,rgba(0,0,0,.25));
  box-shadow:0 0 0 .5px rgba(0,0,0,.25),1px 3px 4px -1px var(--shd)}
.hw-rib::before,.hw-rib::after{content:"";position:absolute;left:0;right:0;height:1px;background:rgba(255,255,255,.22)}
.hw-rib::before{top:3px}.hw-rib::after{bottom:3px;background:rgba(0,0,0,.22)}
.hw-rib.tail{height:18px;clip-path:polygon(0 0,100% 0,calc(100% - 8px) 50%,100% 100%,0 100%)}
.hw-wax{position:absolute;z-index:3}
.hw-wax canvas{position:absolute;inset:0;width:100%;height:100%;display:block;--hwpp:#FFFFFF;mix-blend-mode:multiply;
  -webkit-mask:radial-gradient(closest-side,#000 86%,transparent 99%);mask:radial-gradient(closest-side,#000 86%,transparent 99%)}
.ph.dk .hw-wax canvas{--hwpp:var(--hwdk,#18204A);mix-blend-mode:normal}
body[data-ph=lt] .ph .hw-wax canvas{--hwpp:#FFFFFF;mix-blend-mode:multiply}
body[data-ph=dk] .ph .hw-wax canvas{--hwpp:var(--hwdk,#18204A);mix-blend-mode:normal}
.hw-wax:not(:has(canvas.on))::after{content:"";position:absolute;inset:14%;border-radius:47% 53% 50% 50%;background:radial-gradient(circle at 42% 38%,#3b3a40,#151518 70%);
  box-shadow:inset 0 0 0 5px rgba(0,0,0,.25),inset 0 0 0 7px rgba(194,174,152,.25),2px 4px 6px -2px var(--shd)}
.ph .hw-wax.solid canvas,body[data-ph] .ph .hw-wax.solid canvas{--hwpp:var(--hwso);mix-blend-mode:normal}
.nogl .hw-wax::before{content:"";position:absolute;inset:18%;border-radius:50%;background:radial-gradient(circle at 40% 35%,#3a3a44,#121216);box-shadow:inset 0 0 0 4px rgba(0,0,0,.3)}

/* 인포박스 — 박물관 이름표 카드 */
.hw-lab{position:absolute;padding:13px 12px 9px;--er:3px;color:var(--ink);--lb:color-mix(in srgb,var(--sf) 93%,var(--mk));
  background-color:var(--lb);background-image:linear-gradient(170deg,var(--hi),transparent 50%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px}
.hw-lab .cap{position:absolute;left:0;right:0;top:-6px;display:flex;justify-content:center}
.hw-lab .cap span{display:flex;align-items:center;gap:5px;padding:0 7px;background:var(--lb);font:500 8px/12px var(--fs);letter-spacing:.18em;color:color-mix(in srgb,var(--mk) 60%,var(--ink))}
.hw-lab .g{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}
.hw-lab .r{padding:4px 0 5px;border-bottom:1px solid color-mix(in srgb,var(--ink) 10%,transparent);min-width:0}
.hw-lab .r:nth-last-child(-n+2){border-bottom:0}
.hw-lab .r span{display:block;font:500 8px/1.2 var(--fs);letter-spacing:.08em;color:color-mix(in srgb,var(--ink) 55%,transparent)}
.hw-lab .r b{display:flex;align-items:center;gap:5px;font:500 11.5px/1.35 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hw-lab .sw{width:10px;height:10px;border-radius:1px;flex:none;box-shadow:inset 0 0 0 .5px rgba(0,0,0,.3)}
.hw-lab .rv{position:absolute;width:5px;height:5px;border-radius:50%;background:color-mix(in srgb,var(--mk) 75%,#000);box-shadow:0 .5px 0 var(--hi),inset 0 .5px 1px rgba(0,0,0,.5)}

/* 본문 블록 */
.hw-body{position:absolute;left:14px;right:14px}
.hw-sh{display:flex;align-items:baseline;gap:7px;font:600 13px/1.2 var(--fsr);margin:0 0 7px;padding-bottom:5px;border-bottom:1px solid color-mix(in srgb,var(--ppi) 12%,transparent);position:relative}
.hw-sh::after{content:"";position:absolute;left:0;bottom:-1px;width:38px;height:1px;background:var(--mk)}
.hw-sh .n{font:500 14px/1 var(--fl);color:color-mix(in srgb,var(--mk) 70%,var(--ppi))}
.hw-p{font:400 11.4px/1.72 var(--fsr);margin:0 0 12px;color:var(--ppi)}
.hw-dc{float:left;font:400 39px/.86 var(--fd);margin:3px 6px 0 0;color:color-mix(in srgb,var(--mk) 62%,var(--ppi));
  padding:3px 4px 2px;box-shadow:inset 0 0 0 .6px color-mix(in srgb,var(--mk) 60%,transparent),0 0 0 2px color-mix(in srgb,var(--pp) 100%,transparent),0 0 0 2.6px color-mix(in srgb,var(--mk) 40%,transparent)}
.hw-a{text-decoration:underline;text-decoration-color:var(--lk);text-decoration-thickness:1px;text-underline-offset:3px}
.hw-fn{font:500 9px/0 var(--fl);color:var(--lk);vertical-align:super;margin-left:1px}
.hw-red{background:var(--ppi);color:transparent;border-radius:1px;padding:0 2px;cursor:pointer;box-shadow:0 .5px 0 var(--hi);transition:background-color .2s,color .2s;outline:none}
.hw-red:focus,.hw-red:hover{background:color-mix(in srgb,var(--ppi) 8%,transparent);color:var(--ppi);box-shadow:inset 0 -1px 0 var(--ac)}

/* z5 막대 */
.hw-top{position:absolute;left:0;right:0;top:24px;height:46px;display:flex;align-items:center;gap:2px;padding:0 6px;z-index:20;
  background:linear-gradient(var(--bg) 45%,color-mix(in srgb,var(--bg) 0%,transparent))}
.hw-top .t{flex:1;min-width:0;padding-left:2px}
.hw-top .t b{display:block;font:400 15.5px/1.15 var(--fd);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hw-top .t span{display:flex;align-items:center;gap:4px;font-size:9.5px;line-height:1.3;color:var(--ink2)}
.hw-top .ib{width:36px;height:38px;display:grid;place-items:center;color:var(--ink);border-radius:50%;cursor:pointer;position:relative}
.hw-top .fav svg path{fill:color-mix(in srgb,var(--mk) 80%,var(--ink));stroke:color-mix(in srgb,var(--mk) 80%,var(--ink))}
.hw-top .on{color:var(--ac)}
.hw-top .ib::after{content:"";position:absolute;inset:5px;border-radius:50%;transition:background .2s}
.hw-top .ib:hover::after{background:color-mix(in srgb,var(--ink) 7%,transparent)}
.hw-dot{width:5px;height:5px;border-radius:50%;background:var(--ac);display:inline-block}

/* ① 관계 칸막이 */
.hw-cnt{position:absolute;right:14px;top:8px;display:flex;align-items:baseline;gap:4px;color:color-mix(in srgb,var(--ppi) 60%,transparent);font-size:9px;letter-spacing:.08em}
.hw-cnt b{font:400 40px/1 var(--fl);color:color-mix(in srgb,var(--mk) 62%,var(--ppi));letter-spacing:-.02em}
.hw-ttl{font:400 20px/1.2 var(--fd);color:var(--ppi)}
.hw-mini{position:absolute;border-radius:50%;background:radial-gradient(75% 60% at 42% 24%,#8b867b,#4a4740 55%,#22211f);
  box-shadow:0 0 0 2px light-dark(#fbf8f1,#e6e1d6),0 0 0 2.8px color-mix(in srgb,var(--mk) 60%,transparent),var(--e1);overflow:hidden}
.hw-pol{position:absolute}
.hw-pol .ppr{position:relative}
.hw-pol .img{background:radial-gradient(90% 70% at 40% 30%,#59565e,#1e1e23)}
.hw-pol .img svg{position:absolute;left:0;right:0;margin:auto;bottom:0;color:#a29f97}
.hw-thr{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.hw-thr path{fill:none;stroke:var(--cr);stroke-width:1.3;stroke-linecap:round;filter:drop-shadow(1px 2.5px 1.2px var(--shc))}
.hw-tg{position:absolute;font:500 9px/1 var(--fs);padding:3px 6px;background:var(--pp);color:var(--ppi);box-shadow:var(--e0),inset 0 0 0 .5px color-mix(in srgb,var(--cr) 50%,transparent);white-space:nowrap}
.hw-rel{position:absolute;left:14px;right:14px}
.hw-rel .r{display:flex;align-items:center;gap:9px;height:35px;border-bottom:1px solid color-mix(in srgb,var(--ppi) 9%,transparent);font-size:11px}
.hw-rel .r:last-child{border-bottom:0}
.hw-rel .av{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;flex:none;color:color-mix(in srgb,var(--ppi) 70%,transparent);box-shadow:inset 0 0 0 .8px color-mix(in srgb,var(--mk) 70%,transparent)}
.hw-rel .r b{font:500 11.5px/1.2 var(--fsr)}
.hw-rel .r small{flex:1;color:color-mix(in srgb,var(--ppi) 55%,transparent);font-size:9.5px}
.hw-rel .r em{font-style:normal;font-size:9.5px;color:var(--cr)}
/* ① 사건 칸막이 — 사건 파일철 */
.hw-case{position:absolute;left:4px;right:4px;height:100px}
.hw-case .ln{margin:7px 36px 0 0;padding-top:6px;border-top:1px dashed color-mix(in srgb,var(--ppi) 18%,transparent);font:400 10.5px/1.4 var(--fsr);color:color-mix(in srgb,var(--ppi) 80%,transparent)}
.hw-case .f{position:absolute;inset:0;border-radius:0 4px 3px 3px;padding:12px 12px 0 14px;
  background-color:light-dark(#E9DFC6,#273063);background-image:linear-gradient(165deg,var(--hi),transparent 45%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px;box-shadow:var(--e1)}
.hw-case .t{position:absolute;left:0;top:-13px;height:14px;padding:0 9px;border-radius:4px 4px 0 0;display:flex;align-items:center;font:500 9px/1 var(--fl);letter-spacing:.08em;
  background-color:light-dark(#E9DFC6,#273063);color:color-mix(in srgb,var(--ppi) 65%,transparent);box-shadow:0 -1px 0 var(--hi)}
.hw-case b{display:block;font:400 16px/1.2 var(--fd);color:var(--ppi)}
.hw-case small{display:block;font-size:9.5px;color:color-mix(in srgb,var(--ppi) 60%,transparent);margin-top:3px}
.hw-case .role{position:absolute;right:12px;top:12px;font:500 9px/1 var(--fs);padding:3px 7px;border-radius:9px;box-shadow:inset 0 0 0 .8px color-mix(in srgb,var(--ppi) 25%,transparent);color:color-mix(in srgb,var(--ppi) 70%,transparent)}
.hw-case .role.k{box-shadow:inset 0 0 0 .8px var(--cr);color:var(--cr)}
.hw-case .str{position:absolute;right:16px;bottom:12px;width:28px;height:28px}
/* ① 각주 칸막이 — 줄 친 색인 카드 */
.hw-idx{position:absolute;left:4px;right:4px;top:52px;height:300px;padding:6px 12px 0 34px;
  background-color:light-dark(#FFFEFA,#232a55);background-image:linear-gradient(90deg,transparent 25px,color-mix(in srgb,var(--cr) 60%,transparent) 25px 26px,transparent 26px),
  repeating-linear-gradient(transparent 0 23px,light-dark(rgba(60,90,160,.22),rgba(140,170,240,.18)) 23px 24px),var(--fiber,none);box-shadow:var(--e1)}
.hw-idx p{font:400 10.8px/24px var(--fsr);margin:0;color:var(--ppi)}
.hw-idx p .n{font:500 10px/1 var(--fl);color:var(--lk);margin-right:6px}

/* ② 어둡게 — 캐릭터 상세식 */
.hw-num{position:absolute;right:-14px;top:40px;font:400 220px/1 var(--fd);color:var(--ink);opacity:.05;white-space:nowrap}
.hw-astro{position:absolute;left:58px;top:58px;width:250px;height:250px;color:var(--mk);opacity:.22}
.hw-rail{position:absolute;left:10px;top:96px;width:38px;display:flex;flex-direction:column;align-items:center;gap:13px;z-index:19}
.hw-rail::before{content:"";position:absolute;left:50%;top:6px;bottom:6px;width:1px;background:linear-gradient(transparent,color-mix(in srgb,var(--mk) 45%,transparent) 15%,color-mix(in srgb,var(--mk) 45%,transparent) 85%,transparent)}
.hw-rail i{position:relative;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;color:var(--ink2);background:var(--bg);box-shadow:inset 0 0 0 .8px color-mix(in srgb,var(--ink) 22%,transparent)}
.hw-rail i.on{color:var(--ink);box-shadow:inset 0 0 0 1px var(--ac),0 0 0 3px var(--bg),0 0 0 3.6px color-mix(in srgb,var(--ac) 55%,transparent),0 0 16px 2px color-mix(in srgb,var(--ac) 35%,transparent)}
.hw-oval{position:absolute;border-radius:50%;overflow:hidden;
  background:radial-gradient(60% 45% at 50% 18%,#77736b,#38352f 55%,#141312);box-shadow:inset 0 0 0 1px rgba(0,0,0,.5),inset 0 -30px 40px -10px rgba(0,0,0,.7)}
.hw-ofr{position:absolute;border-radius:50%;pointer-events:none;box-shadow:0 0 0 1px color-mix(in srgb,var(--mk) 90%,transparent),0 0 0 4.5px color-mix(in srgb,var(--mk) 7%,transparent),0 0 0 5.2px color-mix(in srgb,var(--mk) 55%,transparent),0 18px 40px -12px #000}
.hw-dn{position:absolute;left:58px;right:12px}
.hw-dn .k{font:500 9px/1 var(--fs);letter-spacing:.18em;color:var(--ink2);display:flex;gap:6px;align-items:center}
.hw-dn h4{font:400 30px/1.05 var(--fd);margin:6px 0 2px;color:var(--ink)}
.hw-dn .ro{font:400 11px/1.3 var(--fsr);color:var(--ink2)}
.hw-stat{position:absolute;left:58px;right:12px;display:flex}
.hw-stat div{flex:1;padding:0 10px;border-left:1px solid color-mix(in srgb,var(--mk) 35%,transparent)}
.hw-stat div:first-child{padding-left:0;border-left:0}
.hw-stat b{display:block;font:400 38px/1 var(--fl);color:var(--ink);letter-spacing:-.02em}
.hw-stat b sub{font-size:13px;vertical-align:baseline;color:var(--ink2);margin-left:2px;letter-spacing:0}
.hw-stat span{font-size:9.5px;color:var(--ink2);letter-spacing:.06em}
.hw-por{position:absolute;left:58px;right:12px;display:flex;gap:10px}
.hw-por div{width:52px;display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center}
.hw-por .c{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:#a9a6a0;
  background:radial-gradient(70% 60% at 45% 30%,#4c4a47,#1a1918);box-shadow:0 0 0 1px color-mix(in srgb,var(--mk) 70%,transparent),0 0 0 3px var(--bg),0 0 0 3.5px color-mix(in srgb,var(--ink) 18%,transparent);overflow:hidden}
.hw-por .c.e{background:none;color:var(--ink2);box-shadow:inset 0 0 0 1px dashed}
.hw-por b{font:500 10.5px/1.2 var(--fsr);color:var(--ink);white-space:nowrap}
.hw-por small{font-size:8.5px;color:color-mix(in srgb,var(--mk) 85%,var(--ink));letter-spacing:.04em;white-space:nowrap}
.hw-ev{position:absolute;left:58px;right:12px}
.hw-ev .h{font:500 9px/1 var(--fs);letter-spacing:.16em;color:var(--ink2);margin-bottom:6px;display:flex;align-items:center;gap:6px}
.hw-ev .h i{flex:1;height:1px;background:linear-gradient(90deg,color-mix(in srgb,var(--mk) 50%,transparent),transparent)}
.hw-ev .r{display:flex;align-items:center;gap:10px;height:31px;border-bottom:1px solid color-mix(in srgb,var(--ink) 9%,transparent)}
.hw-ev .r:last-child{border-bottom:0}
.hw-ev .r .rn{width:26px;font:400 19px/1 var(--fl);color:color-mix(in srgb,var(--mk) 90%,var(--ink));text-align:center}
.hw-ev .r b{flex:1;font:500 12px/1.2 var(--fsr);color:var(--ink)}
.hw-ev .r small{font-size:9.5px;color:var(--ink2)}

/* ③ 봉인 재생 — 상태 */
.hw-lkst{position:absolute;display:flex;align-items:center;gap:6px;padding:5px 10px 5px 8px;font:500 10px/1 var(--fs);white-space:nowrap;color:var(--ppi);
  border-radius:3px;background:color-mix(in srgb,var(--pp) 70%,var(--sf2));box-shadow:inset 0 0 0 .6px color-mix(in srgb,var(--mk) 70%,transparent),inset 0 0 0 2.5px color-mix(in srgb,var(--mk) 8%,transparent),inset 0 0 0 3px color-mix(in srgb,var(--mk) 35%,transparent)}
.hw-lkst .u,.ph:has(.hw-lk:not(:checked)) .hw-lkst .l{display:none}
.ph:has(.hw-lk:not(:checked)) .hw-lkst .u{display:inline-flex;align-items:center;gap:6px;color:var(--ac)}
.hw-lkon,.ph:has(.hw-lk:not(:checked)) .hw-lkoff{display:none!important}
.ph:has(.hw-lk:not(:checked)) .hw-lkon{display:grid!important}
.hw .hw-rib.go{transition:translate .6s cubic-bezier(.4,0,.2,1) .05s,opacity .4s .05s}
.ph:has(.hw-lk:not(:checked)) .hw-rib.go{translate:110px 0;opacity:0;transition:translate .7s cubic-bezier(.4,0,.6,1) .95s,opacity .5s 1.05s}
.hw-rule{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .5s .9s;
  background:linear-gradient(90deg,transparent 9px,color-mix(in srgb,var(--cr) 55%,transparent) 9px 10px,transparent 10px),repeating-linear-gradient(transparent 0 19px,light-dark(rgba(60,90,160,.16),rgba(140,170,240,.14)) 19px 20px)}
.ph:has(.hw-lk:not(:checked)) .hw-rule{opacity:1}
.hw-caret{display:inline-block;width:1.5px;height:13px;margin:0 1px -2px;background:var(--ac);opacity:0;transition:opacity .3s 1s}
.ph:has(.hw-lk:not(:checked)) .hw-caret{opacity:1}
.ph:has(.hw-lk:not(:checked)) .hw-sht .hw-red{background:transparent;color:var(--ppi);box-shadow:inset 0 0 0 .8px var(--ac);background-image:repeating-linear-gradient(135deg,color-mix(in srgb,var(--ac) 14%,transparent) 0 2px,transparent 2px 5px)}
.hw-chips{display:flex;gap:5px;flex-wrap:wrap;margin-top:6px}
.hw-chips button{font:inherit;font-size:11px;padding:2px 10px;border-radius:10px;border:1px solid var(--ln);background:none;color:inherit;cursor:pointer;display:inline-flex;align-items:center;gap:5px}
.hw-chips button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.hw-chips i{width:9px;height:9px;border-radius:50%;display:inline-block}

/* ④ 편집 — 블록 사이 「+」 · 블록 타일 */
.hw-draft{background-image:linear-gradient(90deg,transparent 7px,color-mix(in srgb,var(--cr) 50%,transparent) 7px 8px,transparent 8px),
  repeating-linear-gradient(transparent 0 19px,light-dark(rgba(80,70,160,.13),rgba(170,160,240,.12)) 19px 20px),linear-gradient(158deg,var(--hi),transparent 42%,var(--lo)),var(--fiber,none)!important}
.hw-ins{position:relative;height:18px;margin:-3px 0 5px;display:flex;align-items:center}
.hw-ins::before{content:"";position:absolute;left:22px;right:0;top:50%;border-top:1px dashed color-mix(in srgb,var(--ac) 35%,transparent)}
.hw-plus{position:relative;width:18px;height:18px;border-radius:50%;display:grid;place-items:center;cursor:pointer;color:var(--ac);background:var(--pp);
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ac) 70%,transparent),0 1px 2px var(--shc)}
.ph:has(.hw-tl:checked) .hw-plus.act{background:var(--ac);color:var(--pp);rotate:45deg}
.hw-plus{transition:rotate .25s var(--e-std),background .2s}
.hw-tiles{position:absolute;left:30px;z-index:8;width:214px;padding:8px;display:grid;grid-template-columns:repeat(4,1fr);gap:5px;border-radius:10px;
  background-color:var(--pp);background-image:var(--fiber,none);box-shadow:var(--e3),inset 0 0 0 .6px color-mix(in srgb,var(--ac) 40%,transparent);
  opacity:0;scale:.92;transform-origin:0 0;transition:opacity .2s,scale .26s var(--e-dec);pointer-events:none!important}
.hw-tiles *{pointer-events:none!important}
.ph:has(.hw-tl:checked) .hw-tiles{opacity:1;scale:1}
.hw-tiles span{display:flex;flex-direction:column;align-items:center;gap:3px;padding:6px 0 5px;border-radius:6px;font-size:9px;color:var(--ppi);box-shadow:inset 0 0 0 .6px color-mix(in srgb,var(--ppi) 14%,transparent)}
.hw-tiles span.on{box-shadow:inset 0 0 0 1px var(--ac);color:var(--ac)}
.hw-blk{position:relative}
.hw-blk.up{background:var(--pp);margin:0 -8px;padding:6px 8px;border-radius:4px;box-shadow:var(--e2);rotate:-.6deg}
.hw-qt{border-left:2px solid color-mix(in srgb,var(--mk) 70%,transparent);padding:2px 0 2px 10px;font:400 11.4px/1.7 var(--fsr);color:color-mix(in srgb,var(--ppi) 85%,transparent)}
.hw-qt small{display:block;font:500 9px/1.4 var(--fs);color:color-mix(in srgb,var(--ppi) 50%,transparent);margin-top:2px}
.hw-co{display:flex;gap:8px;padding:7px 10px;border-radius:3px;background:color-mix(in srgb,var(--ppi) 4%,transparent);box-shadow:inset 2px 0 0 var(--sb);font:400 11px/1.6 var(--fsr)}
.hw-co svg{color:var(--sb);flex:none;margin-top:2px}
.hw-edc{position:absolute;display:flex;align-items:center;gap:5px;height:24px;padding:0 10px;border-radius:12px;font-size:10px;white-space:nowrap;
  color:var(--ac);background:var(--pp);box-shadow:inset 0 0 0 .8px color-mix(in srgb,var(--ac) 60%,transparent),var(--e0)}
.hw-bar{position:absolute;left:0;right:0;bottom:0;height:46px;z-index:19;display:flex;align-items:center;justify-content:space-around;padding:0 6px 4px;font-size:9.5px;color:var(--ink2);
  background:color-mix(in srgb,var(--bg) 92%,#000);box-shadow:0 -1px 0 color-mix(in srgb,var(--ac) 35%,transparent),0 -14px 22px -14px var(--shd)}
.hw-bar span{display:flex;flex-direction:column;align-items:center;gap:2px}
.hw-bar span.on{color:var(--ac)}

/* ⑤ 장소 — 판화 그림 띠 */
.hw-band{position:absolute;left:0;right:0;top:66px;height:200px}
.hw-band .pl{position:absolute;inset:0;overflow:hidden;background-color:var(--pp);background-image:var(--fiber,none),radial-gradient(90% 80% at 50% 40%,transparent 50%,rgba(60,50,30,.18));clip-path:""" + torn_clip(30, 3.4, 11, "bottom") + r"""}
.hw-band .pl svg{position:absolute;left:-10px;top:-8px;width:320px;height:216px;color:var(--ppi)}
.hw-band .shaft{position:absolute;pointer-events:none;mix-blend-mode:soft-light;filter:blur(4px);
  background:linear-gradient(180deg,rgba(255,250,230,.95),rgba(255,250,230,0));clip-path:polygon(18% 0,30% 0,72% 100%,44% 100%)}
.hw-band .cpt{position:absolute;right:10px;bottom:9px;font:italic 400 9.5px/1 var(--fl);color:color-mix(in srgb,var(--ppi) 70%,transparent);letter-spacing:.04em;z-index:3}
.hw-band .shd{position:absolute;inset:0;filter:drop-shadow(0 .5px 0 var(--shd)) drop-shadow(1.5px 6px 8px var(--shd))}
.hw-plc{position:absolute;left:14px;right:14px}
.hw-plc .k{font:500 9px/1 var(--fs);letter-spacing:.16em;color:var(--ink2);display:flex;gap:6px;align-items:center}
.hw-plc h4{font:400 30px/1.1 var(--fd);margin:6px 0 2px;color:var(--ink)}
.hw-plc .ro{font:400 11px/1.4 var(--fsr);color:var(--ink2)}
.hw-plc .hw-p{color:var(--ink)}
.hw-plc .hw-sh{border-bottom-color:var(--hl);color:var(--ink)}

/* ⑥ 펼친 화면 */
.hw-pnl{position:absolute;left:0;top:0;bottom:0;width:150px;z-index:19;padding:14px 10px;background:var(--sf);box-shadow:1px 0 0 var(--hl),8px 0 24px -16px var(--shd);font-size:10.5px}
.hw-pnl .pj{font:400 14px/1.2 var(--fd);margin:2px 0 10px}
.hw-pnl .d{display:flex;align-items:center;gap:7px;height:28px;padding:0 6px;border-radius:14px;color:var(--ink2)}
.hw-pnl .d.on{color:var(--ink);background:color-mix(in srgb,var(--ac) 10%,transparent)}
.hw-pnl .sub{margin:10px 0 4px;font-size:8.5px;letter-spacing:.14em;color:var(--ink2)}
.hw-pnl .w{display:flex;align-items:center;gap:6px;height:24px;padding-left:6px;color:var(--ink2);font-size:10px}
.hw-pnl .w.on{color:var(--ink);box-shadow:inset 2px 0 0 var(--ac)}
.hw-vt{position:absolute;z-index:5;right:-24px;width:24px;height:58px;display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;cursor:pointer;
  font:500 9.5px/1 var(--fs);letter-spacing:.1em;color:var(--ink2);border-radius:0 6px 6px 0;background-color:light-dark(#E6DDC6,#232a55);background-image:linear-gradient(90deg,transparent,var(--hi)),var(--fiber,none);box-shadow:1px 0 0 var(--hi),inset 3px 0 4px -3px var(--shc)}
"""
CSS += _flip_css("hw1", 4) + "\n" + _flip_css("hw6", 3, axis="y")
CSS += r"""
.ph:has(#hw6-t0:checked) .hw-vt[for=hw6-t0],.ph:has(#hw6-t1:checked) .hw-vt[for=hw6-t1],.ph:has(#hw6-t2:checked) .hw-vt[for=hw6-t2]{background-color:var(--pp);color:var(--ppi);width:27px;right:-27px}
.ph:has(#hw6-t0:checked) .hw-vt[for=hw6-t0] ,.ph:has(#hw6-t1:checked) .hw-vt[for=hw6-t1],.ph:has(#hw6-t2:checked) .hw-vt[for=hw6-t2]{z-index:6}
.ph.xp .hw-stack,.ph.xp .hw-band{transform-style:preserve-3d}
@media (prefers-reduced-motion:reduce){.hw .hw-sht{transition:opacity .15s linear!important}}
body.rm .hw .hw-sht{transition:opacity .15s linear!important}
"""


# ───────── 조각 ─────────
def veins(w=300, h=620, seed=4, n=7):
    """흰 대리석 맥 — 비스듬한 마구 걷기 곡선, 굵기 따로."""
    rnd = random.Random(seed)
    out_s, out_h = [], []
    for i in range(n):
        x, y = rnd.uniform(-60, w * .7), rnd.uniform(-40, h)
        ang = rnd.uniform(.35, .75)
        d = f"M{x:.0f} {y:.0f}"
        for _ in range(7):
            ang += rnd.uniform(-.5, .5)
            L = rnd.uniform(40, 90)
            cx, cy = x + math.cos(ang) * L * .5 + rnd.uniform(-18, 18), y + math.sin(ang) * L * .5 + rnd.uniform(-18, 18)
            x, y = x + math.cos(ang) * L, y + math.sin(ang) * L
            d += f"Q{cx:.0f} {cy:.0f} {x:.0f} {y:.0f}"
        sw = rnd.uniform(.4, 1.1)
        out_h.append(f'<path d="{d}" stroke-width="{sw:.2f}"/>')
        out_s.append(f'<path d="{d}" stroke-width="{sw * 7:.1f}"/>')
    svg = lambda body, cls: (f'<svg class="hw-vein {cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" fill="none" stroke="currentColor" '
                             f'stroke-linecap="round">{body}</svg>')
    return svg("".join(out_s), "soft") + svg("".join(out_h), "")


def bust(w=88, h=114, lit="#bdb6a6"):
    """초상 실루엣(사진 속 고정 색 — 그림 파일 없이). 머리 · 어깨 · 깃 · 위 가장자리 빛."""
    return (f'<svg class="bust" viewBox="0 0 88 114" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'<ellipse cx="44" cy="44" rx="15.5" ry="19" fill="#1c1b19"/>'
            f'<path d="M30 40c1-12 9-18 14-18s13 6 14 18c-3-6-8-8-14-8s-11 2-14 8z" fill="#2c2a26"/>'
            f'<path d="M39 60h10v10H39z" fill="#1c1b19"/>'
            f'<path d="M6 114C8 86 24 70 44 69c20 1 36 17 38 45z" fill="#191816"/>'
            f'<path d="M36 70l8 15 8-15-8 4z" fill="#d9d3c4" opacity=".75"/>'
            f'<path d="M30 33c3-8 8-11 14-11" stroke="{lit}" stroke-width="1" fill="none" opacity=".55"/>'
            f'<path d="M12 96c5-14 16-22 26-25" stroke="{lit}" stroke-width=".9" fill="none" opacity=".35"/></svg>')


def clip_svg(x, y, rot=0):
    return (f'<svg class="hw-clip" style="left:{x}px;top:{y}px;rotate:{rot}deg" viewBox="0 0 13 32" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round">'
            '<path d="M3.5 8v17a3 3 0 0 0 6 0V5.5a2.2 2.2 0 0 0-4.4 0V22"/><path d="M3.5 8a5 5 0 0 1 0-1" opacity=".5"/></svg>')


def wax(x, y, s, t=1, b=0, kind="ink", live=False, dk=None, solid=None):
    """밀랍 봉인 — 지금 앱 셰이더. live=True면 #se(자물쇠로 재생), 아니면 정지 그림. solid = 사진 위처럼 바탕이 테마와 무관할 때 그 색."""
    st = f"left:{x}px;top:{y}px;width:{s}px;height:{s}px" + (f";--hwdk:{dk}" if dk else "") + (f";--hwso:{solid}" if solid else "")
    if solid:
        return f'<div class="hw-wax solid" style="{st}"><canvas data-ses="{t},{b}" data-wax="{kind}" data-paper="--hwpp" aria-hidden="true"></canvas></div>'
    if live:
        return f'<div id="se" class="hw-wax" style="{st}"><canvas role="img" aria-label="밀랍 봉인 — 자물쇠를 누르면 붓기 · 누르기 · 굳기" data-paper="--hwpp"></canvas></div>'
    return f'<div class="hw-wax" style="{st}"><canvas data-ses="{t},{b}" data-wax="{kind}" data-paper="--hwpp" aria-hidden="true"></canvas></div>'


def ribbon(x1, y1, x2, y2, cls=""):
    L = math.hypot(x2 - x1, y2 - y1)
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return f'<i class="hw-rib {cls}" style="left:{x1}px;top:{y1 - 11}px;width:{L:.0f}px;rotate:{a:.1f}deg"></i>'


def top(name, sub, locked=True, fav=True, live_lock=False):
    if live_lock:
        lk = (f'<label class="ib hw-lkoff" for="hw3-lk" data-gl="se-unlock" aria-label="잠금 풀기">{ic("lock", 19)}</label>'
              f'<label class="ib on hw-lkon" for="hw3-lk" data-gl="se-lock" aria-label="잠그기">{ic("unlock", 19)}</label>')
        lk = '<input type="checkbox" class="hw-rad hw-lk" id="hw3-lk" checked>' + lk
    else:
        lk = f'<span class="ib{"" if locked else " on"}" aria-label="{"잠금" if locked else "잠금 풀림"}">{ic("lock" if locked else "unlock", 19)}</span>'
    st = f'<span class="ib{" fav" if fav else ""}" aria-label="즐겨찾기">{ic("star", 18)}</span>'
    return (f'<div class="hw-top" data-z style="--z:5" data-zl="z5 막대 · 자물쇠 · 별"><span class="ib">{ic("menu")}</span>'
            f'<span class="t"><b>{name}</b><span>{sub}</span></span>{lk}{st}</div>')


def lab(rows, x, y, w, cap="신상 명세"):
    cells = "".join(f'<div class="r"><span>{k}</span><b>{v}</b></div>' for k, v in rows)
    rv = "".join(f'<i class="rv" style="{p}"></i>' for p in ("left:4px;top:4px", "right:4px;top:4px", "left:4px;bottom:4px", "right:4px;bottom:4px"))
    return (f'<div class="hw-lab engr" style="left:{x}px;top:{y}px;width:{w}px">'
            f'<div class="cap"><span>{medal(9)}{cap}{medal(9)}</span></div>{rv}<div class="g">{cells}</div></div>')


def fin(f, cls, reset=False):
    f = f.replace('class="ph ', 'class="ph live ', 1).replace(f'<figure class="pf {cls}">', f'<figure class="pf {cls}">{xp_button()}', 1)
    return f


EDMUND_ROWS = [("나이", "쉰둘"), ("직책", "왕궁 집사장"), ("소속", "왕궁 사람들"), ("국가", "에일라 왕국"),
               ("첫 등장", "제1장 · 연회 전야"), ("대표색", '<i class="sw" style="background:#8f9097"></i>은회색')]

P1 = ('<p class="hw-p"><span class="hw-dc">에</span>드먼드 그레이는 왕궁에서 서른 해를 일한 집사장이다. 연회 다음 날 아침 '
      '<span class="hw-a">은 식기</span>를 마지막으로 센 사람이며, 식기장 열쇠를 가진 셋 가운데 하나다.<span class="hw-fn">[1]</span> '
      '열쇠는 <span class="hw-red" tabindex="0">마거릿</span>에게 맡겼다고 말했다.</p>')
P2 = ('<p class="hw-p">그는 <span class="hw-a">동쪽 회랑</span>을 지나 식기장으로 갔다고 말한다. '
      '<span class="hw-a">리안</span>은 그 시각 회랑의 촛불이 이미 꺼져 있었다는 점을 짚는다.<span class="hw-fn">[2]</span></p>')


def _relations_sheet():
    thr = ('<svg class="hw-thr" viewBox="0 0 264 520" aria-hidden="true">'
           '<path d="M118 132Q84 160 48 176"/><path d="M146 132Q186 150 218 166"/><path d="M132 140Q136 196 136 246"/></svg>')
    pins = "".join(f'<i class="pin" style="left:{x}px;top:{y}px;--pc:#8C1D2C"></i>' for x, y in ((114, 128), (142, 128), (128, 136)))
    return (f'<div class="hw-ttl">관계</div><div class="hw-k" style="margin-top:4px">이 문서와 이어진 문서</div>'
            f'<div class="hw-cnt"><b>4</b>연결</div>'
            f'<div class="hw-mini" style="left:102px;top:56px;width:60px;height:74px">{bust()}</div>'
            + thr + pins
            + f'<div class="hw-pol" style="left:10px;top:166px;width:72px;rotate:-4deg"><i class="pin" style="left:32px;top:-3px;--pc:#8C1D2C"></i><div class="ppr photo"><span class="img">{ic("person", 34, 1)}</span><span class="cpt">리안 | 탐정</span></div></div>'
            + f'<div class="hw-pol" style="left:180px;top:156px;width:72px;rotate:3deg"><i class="pin" style="left:32px;top:-3px;--pc:#8C1D2C"></i><div class="ppr photo"><span class="img">{ic("person", 34, 1)}</span><span class="cpt">마거릿 | 하녀장</span></div></div>'
            + f'<div class="hw-pol sh" style="left:92px;top:240px;width:88px;rotate:-1deg"><div class="ppr torn" style="position:relative;padding:8px 9px 9px"><div class="hw-k">세력</div><b style="display:block;font:600 12px/1.25 var(--fsr);margin-top:3px">왕립 감찰원</b></div></div>'
            + '<span class="hw-tg" style="left:54px;top:140px;rotate:-14deg">의심받음</span><span class="hw-tg" style="left:174px;top:134px;rotate:12deg">동료</span>'
            + '<span class="hw-tg" style="left:142px;top:198px">조사 대상</span>'
            + f'<div class="hw-rel" style="top:330px">'
            + "".join(f'<div class="r"><span class="av">{ic(i, 14)}</span><b>{n}</b><small>{k}</small><em>{r}</em></div>'
                      for i, n, k, r in (("person", "리안", "인물 · 탐정", "의심받음"), ("person", "마거릿", "인물 · 하녀장", "동료"),
                                         ("flagc", "왕립 감찰원", "세력", "조사 대상"), ("event", "은 식기 도난", "사건", "용의자")))
            + "</div>")


def _cases_sheet():
    cs = [("사건 02", "은 식기 도난", "제2장 · 연회 다음 날 · 핵심", "용의자", True, -1.2, "열두 벌 가운데 넷이 사라졌다"),
          ("사건 01", "연회 전야", "제1장 · 손님 맞이", "증인", False, .8, "식기를 닦아 식기장에 넣었다"),
          ("사건 03", "동쪽 회랑의 발소리", "제3장 · 쓰는 중", "증인", False, -.4, "자정 넘어 회랑을 지난 사람")]
    out = ""
    for i, (no, t, m, r, key, rot, line) in enumerate(cs):
        star = f'<span style="position:absolute;left:-5px;top:-18px">{star4(12, fill="var(--mk)")}</span>' if key else ""
        out += (f'<div class="hw-case" style="top:{64 + i * 124}px;rotate:{rot}deg"><div class="f"><b>{t}</b><small>{m}</small><p class="ln">{line}</p>'
                f'<span class="role{" k" if key else ""}">{r}</span>'
                f'<svg class="str" viewBox="0 0 28 28" aria-hidden="true" fill="none" stroke="var(--cr)" stroke-width="1"><circle cx="14" cy="14" r="5" stroke="color-mix(in srgb,var(--ppi) 40%,transparent)"/><path d="M14 14c8-6 10 4 4 6s-10-2-14 6"/></svg></div>'
                f'<span class="t">{no}</span>{star}</div>')
    return f'<div class="hw-ttl">이 문서가 나오는 사건</div><div class="hw-cnt"><b>3</b>사건</div>' + out


def _notes_sheet():
    fn = [("[1]", "왕궁 고용 기록 — 「식기장 열쇠는 셋: 집사장 · 하녀장 · 주방장」"),
          ("[2]", "리안의 조사 수첩, 제2장 3절 — 촛불은 자정에 꺼졌다"),
          ("[3]", "에드먼드의 첫 진술은 제1장 끝에 나온다")]
    ps = "".join(f'<p><span class="n">{n}</span>{t}</p>' for n, t in fn)
    return (f'<div class="hw-ttl">각주</div><div class="hw-cnt"><b>3</b>각주</div>'
            f'<div class="hw-idx">{ps}<p style="color:color-mix(in srgb,var(--ppi) 45%,transparent);font-size:10px">누르면 본문의 그 자리로 돌아가요</p></div>')


def _dossier_head(dx=0, seal=True):
    """신상 기록 카드 머리 — 음각 타원 액자 + 사진(들기) + 이름 + 메모 + 인포박스. 칸막이(264px) 기준 좌표."""
    rib = ribbon(196, -8, 280, 76) if seal else ""
    sl = wax(204, 0, 66, 1, 0, "ink") if seal else ""
    return (f'<div class="hw-k">신상 기록 <b>인물</b></div>'
            + rib + sl
            + f'<div class="hw-rec" style="left:{14 + dx}px;top:34px;width:98px;height:124px"><span class="gh">에</span></div>'
            + f'<div class="hw-pic lift" data-drag style="left:{19 + dx}px;top:39px;width:88px;height:114px" title="사진 들기">{bust()}{clip_svg(54, -14, 8)}</div>'
            + f'<div class="hw-nm" style="left:{124 + dx}px;top:48px;width:126px"><div class="hw-k">{ic("person", 11)}인물 · 왕궁 사람들</div>'
            f'<h4>에드먼드<br>그레이</h4><div class="ro">왕궁 집사장</div><div class="rl"><i></i>{medal(9)}</div></div>'
            + f'<div class="hw-memo sh" style="left:{122 + dx}px;top:140px;width:130px;rotate:-1.4deg"><div class="ppr torn"><small>한 줄 소개</small>은 식기를 마지막으로 센 사람</div>'
              f'<i class="tape" style="left:100px;top:-6px;rotate:28deg;width:34px"></i></div>'
            + lab(EDMUND_ROWS, 10 + dx, 206, 244))


# ───────── ① 밝게 기본 — 인물 문서 · 칸막이 넘기기 ─────────
def doc_light():
    tabs = [("신상", "Ⅰ"), ("관계", "Ⅱ"), ("사건", "Ⅲ"), ("각주", "Ⅳ")]
    radios = ""
    tabh = "".join(f'<label class="hw-tab" for="hw1-t{i}" style="left:{6 + i * 62}px"><input type="radio" class="hw-rad" name="hw1" id="hw1-t{i}"{" checked" if i == 0 else ""}><span class="n">{n}</span>{t}</label>' for i, (t, n) in enumerate(tabs))
    s0 = _dossier_head() + f'<div class="hw-body" style="top:340px"><div class="hw-sh"><span class="n">1.</span>생애</div>{P1}<div class="hw-sh"><span class="n">2.</span>연회 다음 날</div>{P2}</div>'
    sheets = "".join(f'<div class="hw-sht hw1-s{i}">{c}</div>' for i, c in enumerate([s0, _relations_sheet(), _cases_sheet(), _notes_sheet()]))
    desk = '<div class="hw-desk"></div>' + veins()
    fold = '<div class="hw-fold"><i class="edge"></i></div>'
    under = (f'<div style="position:absolute;left:22px;right:14px;top:104px;bottom:-14px;rotate:.8deg"><div class="hw-under"></div></div>'
             f'<div style="position:absolute;left:14px;right:22px;top:107px;bottom:-14px;rotate:-.6deg"><div class="hw-under"></div></div>')
    deco = f'<div style="position:absolute;left:-44px;top:96px;width:180px;height:180px;color:var(--mk);opacity:.22" class="slow">{guilloche(180, op=1)}</div>'
    light = (cone("22%", "150%", "95%", "24deg", "rgba(255,246,222,.55)") + pool("34%", "30%", "90%", "34%", "rgba(255,250,236,.22)")
             + dust(26, .3, .75, "255,236,190"))
    body = (radios
            + layer(desk + fold, 0, "z0 책상 · 흰 대리석 + 서류철")
            + layer(under + deco, 1, "z1 뒤에 겹친 서류 · 칸막이 · 기요셰(돎)")
            + f'<div class="hw-stack" data-z style="--z:3" data-zl="z3 신상 기록 카드 · 칸막이 넷(탭으로 넘김)"><div class="hw-tabs">{tabh}</div>{sheets}</div>'
            + layer(light, 2, "z2 위 조명 · 왼쪽 위 원뿔 + 먼지")
            + top("에드먼드 그레이", f'<i class="hw-dot"></i>인물 · 읽는 중'))
    f = phone(body, "book", False, cls="hw", tag="(흐름 변경) 칸막이 탭 = 섹션 바로 가기",
              label="① 인물 문서 · 밝게 — 신상 기록철",
              sub="위 탭 「관계 · 사건 · 각주」를 눌러 보세요 — 앞 칸막이가 아래로 넘어가고 다음 장이 올라옵니다. 타원 액자 속 사진을 눌러 끌어 보세요 — 홈에서 들리고, 놓으면 스프링으로 제자리에 앉습니다. 먹 막대(스포일러)는 누르면 보입니다.")
    return fin(f, "hw")


# ───────── ② 어둡게 — 캐릭터 상세식(원형 레일 · 큰 세리프 숫자) ─────────
def doc_dark():
    rail = "".join(f'<i class="{"on" if k == "people" else ""}" aria-label="{n}">{ic(k, 15)}</i>'
                   for k, n in (("person", "신상"), ("book", "본문"), ("people", "관계"), ("event", "사건"), ("quote", "각주")))
    bg = '<div class="hw-desk" style="background:radial-gradient(90% 60% at 60% 8%,rgba(255,255,255,.05),transparent 60%),var(--grain,none) 0 0/120px 120px"></div>'
    deco = (f'<div class="hw-num">에</div><div class="hw-astro slow r">{astrolabe(250, hand=False)}</div>'
            f'<div style="position:absolute;left:96px;top:96px;width:180px;height:180px;color:var(--mk);opacity:.12" class="slow">{use("sy-guil2", 180)}</div>')
    light = cone("62%", "120%", "70%", "13deg", "rgba(225,228,255,.16)") + pool("62%", "48%", "70%", "10%", "rgba(225,228,255,.08)") + dust(30, .62, .55)
    por = (f'<div class="hw-oval" style="left:120px;top:84px;width:140px;height:178px">{bust()}</div>'
           f'<div class="hw-ofr" style="left:120px;top:84px;width:140px;height:178px"></div>'
           + wax(198, 190, 46, 1, 0, "ink", solid="#171614"))
    name = (f'<div class="hw-dn" style="top:250px"><div class="k">{ic("person", 11)}인물 · 왕궁 사람들</div><h4>에드먼드 그레이</h4><div class="ro">왕궁 집사장 · 에일라 왕국</div></div>')
    stat = ('<div class="hw-stat" style="top:336px"><div><b>4</b><span>관계</span></div><div><b>3</b><span>사건</span></div><div><b>3</b><span>각주</span></div></div>')
    pts = (f'<div class="hw-por" style="top:402px">'
           + "".join(f'<div><span class="c">{c}</span><b>{n}</b><small>{r}</small></div>'
                     for c, n, r in ((ic("person", 22, 1), "리안", "의심받음"), (ic("person", 22, 1), "마거릿", "동료"), (ic("flagc", 18), "감찰원", "조사 대상"), (ic("event", 18), "은 식기", "용의자")))
           + '</div>')
    thr = lsflow("M84 424 L 274 424", 3.6, dots=2, end=False)
    ev = ('<div class="hw-ev" style="top:496px"><div class="h">이 문서가 나오는 사건<i></i></div>'
          + "".join(f'<div class="r"><span class="rn">{n}</span><b>{t}</b><small>{c}</small></div>'
                    for n, t, c in (("Ⅱ", "은 식기 도난", "제2장"), ("Ⅰ", "연회 전야", "제1장"), ("Ⅲ", "동쪽 회랑의 발소리", "제3장")))
          + '</div>')
    body = (layer(bg, 0, "z0 허공 · 먹 + 결") + layer(deco, 1, "z1 큰 세리프 번호 · 천문 고리(240초)") + layer(light, 2, "z2 위 가운데 스포트라이트 + 먼지")
            + layer(thr, 2.5, "z2.5 관계 끈 · LS 흐름")
            + layer(por, 3, "z3 음각 타원 액자 + 밀랍(읽기 잠금)") + layer(name + stat + pts + ev, 4, "z4 이름 · 큰 숫자 · 원형 초상 줄")
            + f'<div class="hw-rail" data-z style="--z:5" data-zl="z5 원형 아이콘 레일">{rail}</div>'
            + top("", f'<i class="hw-dot"></i>인물 · 읽는 중'))
    f = phone(body, "vault", True, cls="hw", tag="(흐름 변경) 왼쪽 원형 레일 = 섹션 바로 가기",
              label="② 인물 문서 · 어둡게 — 캐릭터 상세식",
              sub="검은 허공 위 스포트라이트 한 줄기, 음각 타원 액자 속 초상. 왼쪽 원형 레일(지금 칸 = 보라 고리 + 빛), 큰 세리프 숫자는 관계 · 사건 · 각주 개수(있는 자료만). 관계 끈 위로 LS 빛 점이 흐릅니다.")
    return fin(f, "hw")


# ───────── ③ 기밀 봉인 재생 — 자물쇠 = 실제 밀랍 ─────────
def doc_seal():
    desk = '<div class="hw-desk"></div>' + veins(seed=9)
    fold = '<div class="hw-fold"><i class="edge"></i></div>'
    under = f'<div style="position:absolute;left:21px;right:15px;top:105px;bottom:-14px;rotate:.7deg"><div class="hw-under"></div></div>'
    light = cone("24%", "150%", "95%", "24deg", "rgba(255,246,222,.55)") + dust(22, .3, .7, "255,236,190")
    sheet = (f'<div class="hw-rule"></div><div class="hw-k">신상 기록 <b>인물</b></div>'
             + f'<div class="hw-rec" style="left:12px;top:30px;width:74px;height:94px"><span class="gh" style="font-size:20px">에</span></div>'
             + f'<div class="hw-pic lift" style="left:16px;top:34px;width:66px;height:86px">{bust()}{clip_svg(40, -13, 8)}</div>'
             + f'<div class="hw-nm" style="left:12px;top:138px;width:130px"><div class="hw-k">{ic("person", 11)}인물</div><h4 style="font-size:22px">에드먼드<br>그레이</h4><div class="ro">왕궁 집사장</div></div>'
             + ribbon(96, -8, 290, 252, "go") + ribbon(186, 124, 148, 226, "go tail") + ribbon(194, 124, 220, 232, "go tail")
             + wax(124, 52, 132, live=True)
             + '<div class="hw-lkst" style="left:12px;top:238px"><span class="l">' + ic("lock", 12) + '잠김 · 읽기만</span><span class="u">' + ic("unlock", 12) + '풀림 · 고치는 중</span></div>'
             + f'<div class="hw-body" style="top:276px"><div class="hw-sh"><span class="n">1.</span>생애</div>'
               '<p class="hw-p">에드먼드 그레이는 왕궁에서 서른 해를 일한 집사장이다.<i class="hw-caret"></i> 연회 다음 날 아침 은 식기를 마지막으로 센 사람이며, '
               '열쇠는 <span class="hw-red" tabindex="0">마거릿</span>에게 맡겼다고 말했다.</p>'
               '<div class="hw-sh"><span class="n">2.</span>연회 다음 날</div><p class="hw-p">그는 동쪽 회랑을 지나 식기장으로 갔다고 말한다.</p></div>')
    body = (layer(desk + fold, 0, "z0 책상 · 대리석 + 서류철") + layer(under, 1, "z1 뒤 칸막이")
            + f'<div class="hw-stack" data-z style="--z:3" data-zl="z3 신상 기록 카드 · z4 리본 + 밀랍(셰이더)"><div class="hw-sht" style="opacity:1">{sheet}</div></div>'
            + layer(light, 2, "z2 위 조명 + 먼지")
            + top("에드먼드 그레이", '<span class="hw-lkst-t">인물 · 위키</span>', live_lock=True))
    f = phone(body, "book", False, cls="hw hw-seal",
              label="③ 봉인 재생 — 자물쇠를 누르면 실제 밀랍이 부어져 굳어요",
              sub="위 막대의 자물쇠를 눌러 보세요. 풀 때: 밀랍에 금이 가고 조각이 밀려난 뒤 리본이 빠지고, 줄 친 종이 · 커서 · 점선 스포일러가 드러납니다(고치는 중). 다시 잠그면: 리본이 돌아오고 녹은 밀랍이 고여 · 눌리고 · 새틴 반광으로 굳습니다 — 지금 앱의 SEAL 셰이더 그대로.")
    f = fin(f, "hw hw-seal")
    chips = ('<div class="hw-chips"><button type="button" data-gl="wax-ink" aria-pressed="true"><i style="background:#202020;box-shadow:inset 0 0 0 1.5px #C2AE98"></i>먹 · 금 펄(지금 앱)</button>'
             '<button type="button" data-gl="wax-crim" aria-pressed="false"><i style="background:#8b1e2b"></i>진홍</button>'
             '<button type="button" id="seSlow" data-gl="se-slow" aria-pressed="false">3배 천천히</button></div>')
    return f.replace("</figcaption>", chips + "</figcaption>", 1)


# ───────── ④ 편집 — 자물쇠 풀림 · 블록 사이 「+」 ─────────
def doc_edit():
    desk = '<div class="hw-desk"></div>' + veins(seed=13)
    fold = '<div class="hw-fold"><i class="edge"></i></div>'
    light = cone("24%", "150%", "95%", "24deg", "rgba(250,246,255,.55)") + dust(20, .3, .7, "236,228,255")
    loose = '<div style="position:absolute;left:22px;right:14px;top:104px;bottom:-14px;rotate:.8deg"><div class="hw-under"></div></div>'
    ins = lambda act=False: (f'<div class="hw-ins"><label class="hw-plus{" act" if act else ""}"{" for=hw4-tl" if act else ""}>'
                             + ('<input type="checkbox" class="hw-rad hw-tl" id="hw4-tl">' if act else "") + f'{ic("plus", 11, 2)}</label></div>')
    tiles = ('<div class="hw-tiles" style="top:306px">'
             + "".join(f'<span class="{"on" if n == "인용" else ""}">{ic(i, 15)}{n}</span>' for i, n in (("type", "문단"), ("font", "제목"), ("quote", "인용"), ("note", "콜아웃"),
                                                                                                          ("grid", "이미지"), ("nodes", "노드"), ("palette", "시안지"), ("list", "소제목")))
             + '</div>')
    sheet = (f'<div class="hw-k">신상 기록 <b>인물</b> · 고치는 중</div>'
             + f'<div class="hw-rec" style="left:12px;top:28px;width:58px;height:74px"></div>'
             + f'<div class="hw-pic lift" style="left:15px;top:31px;width:52px;height:68px">{bust()}</div>'
             + ribbon(200, 70, 268, 52) + ribbon(214, 40, 250, 96) + wax(190, -2, 78, 1, 1, "ink", dk="#24212B")
             + f'<div class="hw-nm" style="left:84px;top:28px;width:112px"><div class="hw-k">{ic("person", 11)}인물</div><h4 style="font-size:21px;margin-top:4px">에드먼드<br>그레이</h4><div class="ro">왕궁 집사장</div></div>'
             + f'<span class="hw-edc" style="left:12px;top:112px">{ic("pen", 11)}머리 · 인포박스 고치기</span>'
             + '<div class="hw-body" style="top:146px">'
             + ins() + '<div class="hw-blk"><div class="hw-sh"><span class="n">1.</span>생애</div></div>' + ins()
             + '<div class="hw-blk"><p class="hw-p" style="margin-bottom:6px">에드먼드 그레이는 왕궁에서 서른 해를 일한 집사장이다. 연회 다음 날 아침 은 식기를 마지막으로 센 사람이다.<i class="hw-caret" style="opacity:1"></i></p></div>'
             + ins(True)
             + '<div class="hw-blk up"><div class="hw-qt">「식기장 열쇠는 늘 제 허리춤에 있었습니다.」<small>— 에드먼드, 제1장</small></div></div>'
             + ins()
             + f'<div class="hw-blk"><div class="hw-co">{ic("note", 13)}<span><b style="font-weight:600">미정</b> · 열쇠를 맡긴 시각을 3장에서 정할 것</span></div></div>'
             + ins() + '</div>' + tiles)
    bar = ('<div class="hw-bar" data-z style="--z:5" data-zl="z5 글쇠판 위 막대">'
           + "".join(f'<span class="{"on" if n == "블록" else ""}">{ic(i, 16)}{n}</span>' for i, n in (("grid", "블록"), ("share", "링크"), ("quote", "각주"), ("undo", "바꾸기"), ("chev", "내리기")))
           + '</div>')
    body = (layer(desk + fold, 0, "z0 책상 · 서류철") + layer(loose, 1, "z1 뒤 칸막이")
            + f'<div class="hw-stack" data-z style="--z:3" data-zl="z3 초안 종이(줄 · 여백 선) · 들린 블록 e2"><div class="hw-sht hw-draft" style="opacity:1;right:0">{sheet}</div></div>'
            + layer(light, 2, "z2 위 조명(라일락 흰빛)")
            + top("에드먼드 그레이", '<i class="hw-dot"></i>고치는 중', locked=False) + bar)
    f = phone(body, "lilac", False, cls="hw", tag="(흐름 변경) 블록 사이 「+」",
              label="④ 편집 — 자물쇠 풀림 · 줄 친 초안 종이",
              sub="자물쇠를 풀면 기록 카드가 줄 친 초안 종이로 바뀌고, 모서리에는 깨진 밀랍 조각과 풀린 리본만 남습니다(셰이더 정지 그림). 블록 사이 「+」를 눌러 보세요 — 블록 타일이 열리고 닫힙니다. 꾹 눌러 들린 인용 블록은 e2 그림자.")
    return fin(f, "hw")


# ───────── ⑤ 장소 — 판화 그림 띠 ─────────
def engraving():
    """동쪽 회랑 — 한 점 투시 판화(선만). 깊이별로 세 장(먼 · 가운데 · 가까운)으로 나눠 시차."""
    vx, vy = 160, 96
    groups = {1: [], 2: [], 3: []}
    ss = [1.0, .74, .55, .41, .30, .22, .16]
    for k, s in enumerate(ss):
        g = 3 if k < 2 else (2 if k < 4 else 1)
        L, R = vx - 150 * s, vx + 150 * s
        sp, fl = vy - 28 * s, vy + 112 * s
        sw = .5 + .9 * s
        groups[g].append(f'<path d="M{L:.1f} {fl:.1f}V{sp:.1f}A{150 * s:.1f} {74 * s:.1f} 0 0 1 {R:.1f} {sp:.1f}V{fl:.1f}" stroke-width="{sw:.2f}"/>')
        groups[g].append(f'<path d="M{L - 9 * s:.1f} {fl:.1f}V{sp:.1f}A{159 * s:.1f} {81 * s:.1f} 0 0 1 {R + 9 * s:.1f} {sp:.1f}V{fl:.1f}" stroke-width="{sw * .6:.2f}"/>')
        if k + 1 < len(ss):
            s2 = ss[k + 1]
            L2, R2 = vx - 150 * s2, vx + 150 * s2
            n = int(22 * s) + 4
            for j in range(n):   # 기둥 사이 벽 — 세로 빗금(왼쪽 짙게, 오른쪽 옅게)
                t = j / n
                x = L - 9 * s + (L2 - L + 9 * s) * t
                y1 = vy - 28 * s + (28 * s - 28 * s2) * t
                y2 = vy + 112 * s + (112 * s2 - 112 * s) * t
                groups[g].append(f'<path d="M{x:.1f} {y1:.1f}V{y2:.1f}" stroke-width=".35" opacity=".8"/>')
                if j % 2 == 0:
                    xr = R + 9 * s + (R2 - R - 9 * s) * t
                    groups[g].append(f'<path d="M{xr:.1f} {y1:.1f}V{y2:.1f}" stroke-width=".3" opacity=".45"/>')
            # 왼쪽 창 — 빛이 드는 칸(빗금 없음)
            wx1, wx2 = L - 9 * s + (L2 - L) * .3, L - 9 * s + (L2 - L) * .62
            groups[g].append(f'<path d="M{wx1:.1f} {vy - 10 * s:.1f}h{wx2 - wx1:.1f}v{60 * s:.1f}h{-(wx2 - wx1):.1f}z" fill="var(--pp)" stroke-width=".6"/>')
    floor = []
    for i in range(-9, 10):
        floor.append(f'<path d="M{vx} {vy}L{vx + i * 44} 230" stroke-width=".4" opacity=".7"/>')
    y, s = 210, 1.0
    for s in ss:
        yy = vy + 112 * s
        floor.append(f'<path d="M0 {yy:.1f}H330" stroke-width=".35" opacity=".6"/>')
    door = (f'<path d="M{vx - 10} {vy + 18}V{vy - 6}a10 9 0 0 1 20 0V{vy + 18}z" fill="currentColor" opacity=".85"/>'
            + "".join(f'<path d="M{vx - 22} {vy - 26 + i * 3}H{vx + 22}" stroke-width=".3" opacity=".6"/>' for i in range(16)))
    sv = lambda body, z, lab: (f'<div data-z style="position:absolute;inset:0;--z:{z}" data-zl="{lab}"><svg viewBox="0 0 320 216" aria-hidden="true" fill="none" stroke="currentColor" '
                               f'stroke-linecap="round">{body}</svg></div>')
    return (sv(door + "".join(groups[1]), .6, "판화 · 먼 아치 + 끝 문") + sv("".join(floor) + "".join(groups[2]), 1.3, "판화 · 가운데 아치 + 바닥")
            + sv("".join(groups[3]), 2.2, "판화 · 가까운 아치"))


def doc_place():
    bg = '<div class="hw-desk" style="background:radial-gradient(100% 60% at 30% 0%,rgba(255,240,210,.05),transparent 60%),var(--grain,none) 0 0/120px 120px"></div>'
    deco = f'<div style="position:absolute;right:-120px;top:300px;width:330px;height:330px;color:light-dark(#3a3a44,#d8d4c8);opacity:.06" class="slow">{use("sy-rose", 330)}</div>'
    band = (f'<div class="hw-band" data-z style="--z:3" data-zl="z3 판화 그림 띠(찢긴 아래 끝)"><div class="shd"><div class="pl">{engraving()}'
            f'<i class="shaft" style="left:8%;top:0;width:44%;height:100%"></i><i class="shaft" style="left:26%;top:0;width:36%;height:100%;opacity:.7"></i>'
            f'{dust(26, .34, .4, "255,246,220")}</div></div><span class="cpt">동쪽 회랑, 왕궁 동관 2층</span></div>')
    light = cone("30%", "130%", "75%", "18deg", "rgba(255,226,180,.10)")
    info = lab([("위치", "왕궁 동관 2층"), ("국가", "에일라 왕국"), ("이어진 곳", "왕궁 연회장"), ("자주 오는 이", "에드먼드 그레이"),
                ("나오는 사건", "은 식기 도난 외 2"), ("대표색", '<i class="sw" style="background:#2c3150"></i>밤 남색')], 12, 376, 276, "장소 명세")
    head = (f'<div class="hw-plc" style="top:280px"><div class="k">{ic("place", 11)}장소 · 왕궁</div><h4>동쪽 회랑</h4>'
            f'<div class="ro">연회장에서 식기장으로 가는 단 하나의 길</div></div>')
    txt = (f'<div class="hw-plc" style="top:510px"><div class="hw-sh"><span class="n">1.</span>구조</div>'
           f'<p class="hw-p">아치 일곱 개가 이어진 긴 복도. 왼쪽 창으로 아침 해가 들고, 밤에는 촛불 열두 개가 켜진다.<span class="hw-fn">[1]</span> '
           f'연회 다음 날 자정, 촛불은 모두 꺼져 있었다 — <span class="hw-a">은 식기 도난</span>.</p></div>')
    body = (layer(bg, 0, "z0 숯빛 바탕 + 결") + layer(deco, 1, "z1 장미창(180초)") + layer(light, 2, "z2 빛")
            + band + layer(head + txt, 3.4, "z3 머리 · 본문") + lab_layer(info)
            + top("동쪽 회랑", '<i class="hw-dot"></i>장소 · 읽는 중'))
    f = phone(body, "board", True, cls="hw",
              label="⑤ 장소 문서 · 어둡게 — 판화 그림 띠 머리",
              sub="장소 문서는 초상 대신 가로 판화 띠가 머리. 판화는 먼 아치 · 가운데 · 가까운 아치 세 장으로 나뉘어 손끝(앱: 기울기)에 따라 깊이만큼 어긋납니다. 창으로 드는 빛줄기 안에서만 먼지가 보입니다.")
    return fin(f, "hw")


def lab_layer(info):
    return f'<div data-z style="position:absolute;inset:0;--z:4" data-zl="z4 인포박스 · 박물관 이름표">{info}</div>'


# ───────── ⑥ 펼친 화면 ─────────
def doc_wide():
    radios = ""
    desk = '<div class="hw-desk"></div>' + veins(640, 460, seed=21, n=9)
    pnl = (f'<div class="hw-pnl" data-z style="--z:5" data-zl="z5 사이드 패널"><div class="hw-k">프로젝트</div><div class="pj">은빛 궁전의 밤</div>'
           + "".join(f'<div class="d{" on" if n == "위키" else ""}">{ic(i, 14)}{n}</div>' for i, n in (("home", "개요"), ("pen", "원고"), ("nodes", "추리 보드"), ("wiki", "위키")))
           + '<div class="sub">인물</div>'
           + "".join(f'<div class="w{" on" if n == "에드먼드 그레이" else ""}">{ic("person", 12)}{n}</div>' for n in ("리안", "에드먼드 그레이", "마거릿"))
           + '<div class="sub">장소</div>' + "".join(f'<div class="w">{ic("place", 12)}{n}</div>' for n in ("동쪽 회랑", "왕궁 연회장")) + '</div>')
    fold = '<div class="hw-fold" style="left:160px;right:12px;top:52px;bottom:-30px"><i class="edge"></i></div>'
    left = (f'<div class="hw-stack" data-z style="--z:3;left:170px;right:auto;width:204px;top:66px" data-zl="z3 왼쪽 장 · 신상 기록">'
            f'<div class="hw-sht" style="opacity:1">'
            + f'<div class="hw-k">신상 기록 <b>인물</b></div>' + ribbon(136, -8, 220, 76) + wax(146, 0, 58, 1, 0, "ink")
            + f'<div class="hw-rec" style="left:12px;top:30px;width:84px;height:106px"></div><div class="hw-pic lift" style="left:16px;top:34px;width:76px;height:98px">{bust()}{clip_svg(46, -13, 8)}</div>'
            + f'<div class="hw-nm" style="left:102px;top:62px;width:96px"><div class="hw-k">{ic("person", 11)}인물</div><h4 style="font-size:21px">에드먼드<br>그레이</h4><div class="ro">왕궁 집사장</div></div>'
            + lab(EDMUND_ROWS[:4] + [("첫 등장", "제1장"), EDMUND_ROWS[5]], 8, 158, 176) + '</div></div>')
    vt = "".join(f'<label class="hw-vt" for="hw6-t{i}" style="top:{14 + i * 62}px"><input type="radio" class="hw-rad" name="hw6" id="hw6-t{i}"{" checked" if i == 0 else ""}>{t}</label>' for i, t in enumerate(("본문", "관계", "사건")))
    r0 = f'<div class="hw-body" style="top:14px"><div class="hw-sh"><span class="n">1.</span>생애</div>{P1}<div class="hw-sh"><span class="n">2.</span>연회 다음 날</div>{P2}</div>'
    sc = lambda c: f'<div style="position:absolute;left:0;top:0;width:264px;height:520px;padding:14px 14px 0;transform:scale(.81);transform-origin:0 0">{c}</div>'
    r1 = sc(_relations_sheet())
    r2 = sc(_cases_sheet())
    right = (f'<div class="hw-stack" data-z style="--z:3.2;left:380px;right:46px;top:66px" data-zl="z3 오른쪽 장 · 칸막이 셋(옆 탭)">'
             + "".join(f'<div class="hw-sht hw6-s{i}" style="transform-origin:0 50%">{c}</div>' for i, c in enumerate([r0, r1, r2]))
             + vt + '</div>')
    light = cone("40%", "120%", "100%", "22deg", "rgba(255,246,222,.5)") + dust(28, .45, .6, "255,236,190")
    topb = (f'<div class="hw-top" style="left:150px;top:0;--z:5" data-z><span class="t" style="padding-left:12px"><b>에드먼드 그레이</b><span><i class="hw-dot"></i>인물 · 읽는 중</span></span>'
            f'<span class="ib">{ic("lock", 19)}</span><span class="ib fav">{ic("star", 18)}</span><span class="ib">{ic("more")}</span></div>')
    body = (radios + layer(desk + fold, 0, "z0 대리석 책상 + 펼친 서류철") + left + right + layer(light, 2, "z2 조명") + pnl + topb)
    f = wide(body, "book", False, tag="(흐름 변경) 옆 탭 = 섹션 바로 가기", label="⑥ 펼친 화면 — 서류철을 펼쳐 두 장으로",
             sub="왼쪽 장 = 신상 기록(머리 · 인포박스, 늘 보임), 오른쪽 장 = 본문 · 관계 · 사건 칸막이. 오른쪽 가장자리 탭을 눌러 보세요 — 장이 책장처럼 왼쪽으로 넘어갑니다. 사이드 패널은 펼친 화면에서 늘 보임.")
    return f.replace('class="ph ', 'class="ph live hw ', 1)


LAYERS = [
    ("z0 책상 · 서류철", "흰 대리석(맥 두 겹: 흐린 7px + 선명 0.4–1.1px) · 서류철 크림 판 + 금 인쇄 테두리 두 줄 · 뒤 표지 두께 3겹",
     "빛 하나 — 왼쪽 위 30°, 비네팅 70px", "없음", "<code>Canvas</code> 대리석은 미리 구운 비트맵 1장(테마별) · 서류철 = <code>drawRoundRect</code> + 테두리 선 2"),
    ("z1 뒤에 겹친 서류", "칸막이 종이 2장(±0.7° 어긋남) · 기요셰 장미(금 22%)", "종이마다 그림자 e1", "기요셰 180초 한 바퀴", "<code>graphicsLayer { rotationZ }</code>"),
    ("z2 위 조명", "원뿔(따뜻한 흰) · 빛 웅덩이 · 먼지 20–30", "밝은 판 = 소프트 라이트, 어두운 판 = 스크린", "먼지 위로 6–18px/초", "<code>Brush.sweepGradient</code> + <code>Canvas</code> 점"),
    ("z3 신상 기록 카드", "섬유 결 종이 · 음각 타원 홈(안쪽 그림자 + 금 머리카락 선 둘) · 타원 사진(흰 테 2px) · 클립 · 찢긴 메모", "카드 e1, 사진 들면 e3 + 1.045배 · −2°", "칸막이 넘김 620ms(아래 끝 축 −80°) · 사진 들기 스프링", "<code>graphicsLayer { rotationX; cameraDistance; transformOrigin = (0.5, 1) }</code> · <code>Modifier.pointerInput</code> 길게 누르기"),
    ("z4 인포박스 · 끈 · 밀랍", "박물관 이름표(음각 테 두 줄 + 네 모서리 금 점) · 진홍 리본(골지 결) · 밀랍 봉인", "이름표 e1 · 리본 1px 그림자 · 밀랍은 셰이더가 그림자까지", "봉인: 붓기 → 누르기 → 굳기 1500ms / 금 → 조각 1100ms", "밀랍 = 지금 앱 <code>core/effects</code> SEAL AGSL(RuntimeShader) 그대로, API 32 이하 정지 그림"),
    ("z5 막대", "먹 글자 · 선 아이콘, 장식 0", "바탕 → 투명 그라디언트", "자물쇠 누르면 봉인 재생 · 별은 채움만", "그대로"),
]


SECTIONS = [
    {"id": "hw", "title": "위키 문서 — 신상 기록철, 정밀 시안",
     "lede": "1판의 한 장짜리 위키 문서를 책상 위 서류철로 다시 쌓았다. 흰 대리석 책상 → 서류철 → 탭 달린 칸막이 → 신상 기록 카드 → 박물관 이름표 인포박스 → 진홍 리본과 밀랍. "
             "자물쇠는 지금 앱의 밀랍 봉인 셰이더를 휴대폰 안에서 실제로 재생한다(잠금 = 읽기, 풀면 고치기).",
     "items": [doc_light(), doc_seal(), doc_dark(), doc_edit(), doc_place()],
     "notes": '<div style="margin-top:18px">' + doc_wide() + "</div>"
              + '<h3 style="margin-top:22px">층 명세</h3>' + lay_table(LAYERS)
              + '<p class="note">참고안: 실버 팰리스 캐릭터 상세(검은 바탕 · 원형 아이콘 레일 · 큰 세리프 숫자 — sp-visual-survey.md), 사건 파일 「Unknown Info」(sp-launch-ui-screens.md N6), '
                '오프닝 동화책 · 왕궁(흰 대리석 + 금 + 진홍), 바이오쇼크 인피니트 자판기 이름판 · 포스터 테의 이중 머리카락 선(bioshock-and-victorian-game-ui.md), '
                '리버스:1999 「딱딱한 종이 관성」(reverse1999-ui.md), 지금 앱 밀랍 봉인(design/detective-motion · gl.py SEAL).</p>'
              + '<p class="note">빛은 화면마다 하나 — 밝은 판은 왼쪽 위 30°(그림자 오른쪽 아래), 어두운 인물 판은 위 가운데 스포트라이트(그림자 아래). '
                '늘 움직이는 것: 먼지 · 기요셰/천문 고리/장미창 회전 · LS 빛 점. 밝기 깜빡임 없음, 동작 줄이기면 멈춘 그림이고 봉인은 150ms 페이드로 바뀐다.</p>'
              + '<script>document.querySelectorAll(\'.bar [data-k="ph"]\').forEach(function(b){b.addEventListener("click",function(){setTimeout(function(){if(window.SEALQ)SEALQ.redraw()},60)})});</script>'},
]
