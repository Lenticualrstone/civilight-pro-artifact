"""2판 정밀 시안 — 원고 「무대 위 대본」 (접두사 hs-).

원고(채팅형 대본)를 무대의 여섯 층으로 다시 쌓는다. 블록 셋(대사 · 지침 · 장면)과 입력란 구조(모드 막대 · 화자 프로필 · 입력칸 · 보내기)는
1판 `screens_manuscript.py`와 지금 앱 그대로 — 바뀌는 것은 재질 · 빛 · 깊이 · 순간 · 전환뿐이다.

참고안: 실버 팰리스 대사 자막 「이름 | 역할: 대사」(이름 금빛 · 판 없음 · 아주 옅은 그림자 — sp-visual-survey V6 · 82행),
극장 은유(업적 탭 극작 용어 · 배너 막 — sp-launch-ui-screens 366행), 무대 막 토큰(열림 900 강조 감속 · 닫힘 450 강조 가속 — sp-motion-vfx 118 · 264–265행),
동화책 오프닝의 깃펜 필기(sp-visual-survey 57행), 출시판 「빛나는 흰 사건 파일」(sp-launch-ui-screens N6),
리버스:1999 「딱딱한 종이 관성」(reverse1999-ui), 흰 자막 대비 비판(sp-launch-ui-screens X5).
"""
import random

from base import ic, phone, wide, medal, quill
from depth import layer, dust, pool, xp_button, lay_table

PREFIX = "hs-"
USES_DM = True   # 저장 순간 = 지금 앱의 액체 은 순간(탐정 시안 liquid.py MOMENTS 「save」)을 그대로 띄움


def _f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def deckle(n=26, amp=1.7, seed=7):
    """데클 가장자리 — 네 변 모두 고르지 않은 손 뜬 종이 테(clip-path polygon)."""
    rnd = random.Random(seed)
    p = [f"{_f(100 * i / n)}% {_f(rnd.uniform(0, amp))}px" for i in range(n + 1)]
    p += [f"calc(100% - {_f(rnd.uniform(0, amp))}px) {_f(100 * i / n)}%" for i in range(1, n)]
    p += [f"{_f(100 * i / n)}% calc(100% - {_f(rnd.uniform(0, amp))}px)" for i in range(n, -1, -1)]
    p += [f"{_f(rnd.uniform(0, amp))}px {_f(100 * i / n)}%" for i in range(n - 1, 0, -1)]
    return "polygon(" + ",".join(p) + ")"


DK1, DK2, DK3 = deckle(30, 1.8, 7), deckle(30, 1.6, 11), deckle(14, 1.4, 5)

CSS = r"""
.hs .scr{background:transparent}
.hs .ph,.ph.hs{--hs-nm:color-mix(in srgb,var(--mk) 66%,var(--ink));--hs-mt:color-mix(in srgb,var(--mt) 62%,var(--ink));
  --hs-pnm:color-mix(in srgb,var(--mk) 62%,var(--ppi));--hs-pmt:color-mix(in srgb,var(--mt) 55%,var(--ppi));
  --hs-v0:color-mix(in srgb,var(--cr) 11%,#0b0b0d);--hs-v1:color-mix(in srgb,var(--cr) 17%,#1f1b1e);--hs-v2:#040405;
  --hs-band:light-dark(#1c1c21,#060608);--hs-bandi:#EFEBE2}

/* ── z0 책상: 먹 펠트 / 밝은 서재 + 가죽 압지(금 박 테 두 줄) ── */
.hs-desk{position:absolute;inset:0;background:
  radial-gradient(130% 80% at 50% 112%,light-dark(rgba(60,50,30,.10),rgba(0,0,0,.55)),transparent 60%),
  radial-gradient(42% 30% at 18% 34%,light-dark(rgba(80,60,30,.045),rgba(0,0,0,.22)),transparent),
  radial-gradient(38% 26% at 78% 70%,light-dark(rgba(80,60,30,.04),rgba(0,0,0,.2)),transparent),
  var(--grain,none) 0 0/90px 90px,var(--grain,none) 30px 50px/150px 150px}
.hs-mat{position:absolute;left:7px;right:7px;top:66px;bottom:-24px;border-radius:7px;
  background:linear-gradient(158deg,var(--hi),transparent 40%,var(--lo)),var(--grain,none) 0 0/120px 120px,
  light-dark(color-mix(in srgb,var(--ink) 9%,var(--bg)),color-mix(in srgb,#000 42%,var(--bg)));
  --m:light-dark(color-mix(in srgb,var(--ink) 9%,var(--bg)),color-mix(in srgb,#000 42%,var(--bg)));
  box-shadow:inset 0 0 0 5px var(--m),inset 0 0 0 5.6px color-mix(in srgb,var(--mk) 55%,transparent),inset 0 0 0 8px var(--m),inset 0 0 0 8.5px color-mix(in srgb,var(--mk) 30%,transparent),
    inset 0 1px 0 var(--hi),0 .5px 0 var(--shd),1px 3px 8px -2px var(--shc)}
.hs-mat .fl{position:absolute;width:9px;height:9px;color:var(--mk);opacity:.6}
.hs-mat .fl svg{display:block}

/* ── z1 무대 장식: 프로시니엄 아치 선 · 커튼 가장자리(묶인 휘장) ── */
.hs-arch{position:absolute;left:0;top:22px;width:100%;height:calc(100% - 22px);color:var(--mk);opacity:.26;pointer-events:none}
.ph.dk .hs-arch{opacity:.3}
.hs-drp{position:absolute;top:24px;bottom:0;width:15px;opacity:.6;pointer-events:none;
  background:linear-gradient(light-dark(color-mix(in srgb,var(--bg) 62%,transparent),transparent),light-dark(color-mix(in srgb,var(--bg) 62%,transparent),transparent)),linear-gradient(180deg,rgba(0,0,0,.3),transparent 20%,transparent 80%,rgba(0,0,0,.4)),repeating-linear-gradient(90deg,var(--hs-v0) 0,var(--hs-v1) 2.5px,var(--hs-v2) 5px,var(--hs-v0) 7px)}
.hs-drp.l{left:0;clip-path:polygon(0 0,100% 0,62% 46%,30% 58%,70% 72%,105% 100%,0 100%)}
.hs-drp.r{right:0;clip-path:polygon(0 0,100% 0,100% 100%,-5% 100%,30% 72%,70% 58%,38% 46%)}
.hs-tie{position:absolute;top:57%;width:9px;height:5px;border:1px solid color-mix(in srgb,var(--mk) 70%,transparent);border-radius:50%;opacity:.7}
.hs-tie.l{left:2px}.hs-tie.r{right:2px}

/* ── z2 빛 ── */
.hs-win{position:absolute;left:-30%;top:-14%;width:120%;height:90%;pointer-events:none;mix-blend-mode:soft-light;filter:blur(5px);transform:rotate(-26deg) skewX(-14deg);
  background:radial-gradient(70% 80% at 50% 40%,light-dark(rgba(255,248,228,.95),rgba(255,248,228,.3)),rgba(255,248,228,0) 75%);
  -webkit-mask:repeating-linear-gradient(0deg,#000 0 40px,rgba(0,0,0,.35) 40px 43px),repeating-linear-gradient(90deg,#000 0 32px,rgba(0,0,0,.35) 32px 35px);-webkit-mask-composite:source-in;
  mask:repeating-linear-gradient(0deg,#000 0 40px,rgba(0,0,0,.35) 40px 43px),repeating-linear-gradient(90deg,#000 0 32px,rgba(0,0,0,.35) 32px 35px);mask-composite:intersect}
.hs-beam{position:absolute;left:50%;top:-30px;width:360px;margin-left:-180px;height:var(--bh,520px);transform-origin:50% 0;rotate:var(--br,0deg);pointer-events:none;
  background:conic-gradient(from 0deg at 50% 0,transparent 163deg,var(--bc,rgba(226,231,255,.30)) 180deg,transparent 197deg);filter:blur(5px);mix-blend-mode:screen;
  -webkit-mask:linear-gradient(#000 55%,transparent);mask:linear-gradient(#000 55%,transparent);transition:rotate .75s var(--e-std),height .75s var(--e-std)}
.ph.lt .hs-beam{mix-blend-mode:soft-light;--bc:rgba(255,255,255,.7)}
.hs-glow{position:absolute;width:250px;height:70px;margin:-35px 0 0 -125px;left:var(--gx,150px);top:var(--gy,400px);pointer-events:none;border-radius:50%;
  background:radial-gradient(closest-side,var(--gc,rgba(226,231,255,.2)),transparent);transition:left .75s var(--e-std),top .75s var(--e-std)}
.ph.lt .hs-glow{--gc:rgba(255,250,235,.55)}
.hs-lamp{position:absolute;left:50%;top:14px;width:90px;height:30px;margin-left:-45px;border-radius:50%;pointer-events:none;background:radial-gradient(closest-side,rgba(240,242,255,.35),transparent);filter:blur(3px)}

/* 무대 조명 원뿔 — 꼭짓점이 위, 아래로 퍼짐(conic 0deg 기준) */
.hs-cone{position:absolute;pointer-events:none;left:var(--cx,50%);top:-6%;width:var(--cw,70%);height:var(--ch,78%);margin-left:calc(var(--cw,70%) / -2);
  background:conic-gradient(from 0deg at 50% 0,transparent calc(180deg - var(--ca,16deg)),var(--cc,rgba(232,236,255,.13)) 180deg,transparent calc(180deg + var(--ca,16deg)));
  transform-origin:50% 0;filter:blur(6px);mix-blend-mode:screen;-webkit-mask:linear-gradient(#000 25%,transparent 100%);mask:linear-gradient(#000 25%,transparent 100%)}
.ph.lt .hs-cone{mix-blend-mode:soft-light;--cc:rgba(255,255,255,.75)}
/* ── z3 양피지 쪽: 데클 + 오른쪽에 쌓인 쪽 두께 줄 + 섬유 결 ── */
.hs-pgw{position:absolute;left:18px;right:24px;top:80px;bottom:-14px}
.hs-pgw.sh{filter:drop-shadow(0 .5px 0 var(--shd)) drop-shadow(2px 5px 6px var(--shc)) drop-shadow(5px 14px 18px var(--shc))}
.hs-stk{position:absolute;inset:0;background:color-mix(in srgb,var(--pp) 86%,#8a7a5a);clip-path:__DK2__}
.hs-stk.k1{translate:2px 1.5px;filter:brightness(.97)}.hs-stk.k2{translate:4px 3px;filter:brightness(.93)}.hs-stk.k3{translate:6px 4.5px;filter:brightness(.88)}
.ph.dk .hs-stk{background:color-mix(in srgb,var(--pp) 80%,#000)}
.hs-pg{position:absolute;inset:0;clip-path:__DK1__;color:var(--ppi);overflow:hidden;
  background-color:light-dark(color-mix(in srgb,var(--pp) 86%,#EADBB8),var(--pp));
  background-image:linear-gradient(158deg,var(--hi),transparent 42%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px;
  box-shadow:inset 0 0 34px light-dark(rgba(150,110,50,.16),rgba(0,0,0,.35)),inset -3px 0 0 light-dark(rgba(0,0,0,.05),rgba(0,0,0,.25))}
.hs-in{position:absolute;inset:0;padding:12px 14px 0 16px;display:flex;flex-direction:column}
/* 종이에 떨어지는 빛(같은 빛 하나) — 글자 아래, 종이와 같은 쌓임 안 */
.hs-lit{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.hs-lit.tl{background:radial-gradient(90% 62% at 4% -6%,light-dark(rgba(255,252,240,.6),rgba(255,240,215,.08)),transparent 62%),
  radial-gradient(160% 125% at 0 0,transparent 40%,light-dark(rgba(110,80,40,.15),rgba(0,0,0,.45)) 100%)}
.hs-lit.tc{background:radial-gradient(75% 50% at 50% -6%,light-dark(rgba(255,252,240,.5),rgba(255,236,205,.12)),transparent 72%),
  radial-gradient(130% 105% at 50% 0,transparent 42%,light-dark(rgba(110,80,40,.13),rgba(0,0,0,.5)) 100%)}
.hs-lit .ml{position:absolute;left:-45%;top:-28%;width:150%;height:105%;transform:rotate(-26deg) skewX(-14deg);filter:blur(2.2px);
  background:repeating-linear-gradient(0deg,transparent 0 40px,light-dark(rgba(90,62,28,.11),rgba(0,0,0,.3)) 40px 44px),repeating-linear-gradient(90deg,transparent 0 32px,light-dark(rgba(90,62,28,.11),rgba(0,0,0,.3)) 32px 36px);
  -webkit-mask:radial-gradient(55% 55% at 42% 34%,#000,transparent 78%);mask:radial-gradient(55% 55% at 42% 34%,#000,transparent 78%)}
.hs-lit .hs-cone{mix-blend-mode:normal}
.hs-lit .pool{filter:blur(6px)}
.hs-in.bot{justify-content:flex-end;padding-bottom:120px;-webkit-mask:linear-gradient(transparent,#000 40px);mask:linear-gradient(transparent,#000 40px)}

/* 장 머리 */
.hs-chd{text-align:center;padding:22px 6px 0;position:relative}
.hs-chd .k{font:500 9px/1 var(--fs);letter-spacing:.26em;color:var(--hs-pmt)}
.hs-chd .t{display:block;font:400 22px/1.15 var(--fd);margin:6px 0 7px;color:var(--ppi)}
.hs-chd .w{font:400 10.5px/1.3 var(--fsr);color:var(--hs-pmt)}
.hs-rl{display:flex;align-items:center;gap:6px;margin:8px 18px 10px;color:var(--mk)}
.hs-rl i{flex:1;height:1px;background:linear-gradient(90deg,transparent,color-mix(in srgb,var(--mk) 70%,transparent))}
.hs-rl i:last-child{background:linear-gradient(270deg,transparent,color-mix(in srgb,var(--mk) 70%,transparent))}
.hs-rl b{width:5px;height:5px;rotate:45deg;background:var(--mk);flex:none}

/* 블록 ① 장면 = 먹 띠(붓 끝) */
.hs-sc{position:relative;margin:2px -14px 13px -16px;padding:7px 18px 8px 16px;color:var(--hs-bandi);background:var(--hs-band);
  background-image:linear-gradient(172deg,rgba(255,255,255,.13),transparent 46%),var(--grain,none);background-size:100% 100%,90px 90px;
  box-shadow:inset 0 -1px 0 light-dark(transparent,color-mix(in srgb,var(--mk) 40%,transparent));
  clip-path:polygon(0 0,95.5% 0,97.5% 18%,96.4% 40%,99.6% 63%,97% 82%,98.2% 100%,0 100%)}
.hs-sc::after{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:linear-gradient(90deg,transparent,color-mix(in srgb,var(--mk) 70%,transparent) 30%,transparent 90%)}
.hs-sc .k{display:inline-block;font:500 8.5px/1 var(--fs);letter-spacing:.22em;color:color-mix(in srgb,var(--mk) 75%,#fff);margin-right:7px;vertical-align:1px}
.hs-sc b{font:600 12.5px/1.4 var(--fsr)}
.hs-sc span.x{display:block;font:400 11.5px/1.5 var(--fsr);opacity:.86;margin-top:1px}
/* 블록 ② 대사 = 프로필 + 이름 | 역할 + 맨 글(말풍선 없음) */
.hs-ln{display:flex;gap:8px;align-items:flex-start;margin:0 0 11px;position:relative}
.hs-av{width:24px;height:24px;border-radius:50%;flex:none;display:grid;place-items:end center;overflow:hidden;color:#a7a59c;position:relative;
  background:radial-gradient(90% 80% at 38% 28%,#5a5a63,#1c1c21);box-shadow:0 0 0 .8px color-mix(in srgb,var(--mk) 75%,transparent),0 0 0 2.4px light-dark(rgba(255,255,255,.55),rgba(0,0,0,.25)),0 0 0 3px color-mix(in srgb,var(--mk) 30%,transparent),1px 2px 3px var(--shc)}
.hs-av svg{margin-bottom:-3px}
.hs-av::after{content:"";position:absolute;inset:0;border-radius:50%;background:linear-gradient(155deg,rgba(255,255,255,.18),transparent 45%)}
.hs-ln .hd{font:500 10.5px/1.3 var(--fs);display:flex;align-items:baseline;gap:5px;margin-top:1px}
.hs-ln .nm{color:var(--hs-pnm);letter-spacing:.02em}
.hs-ln .sp{color:var(--hs-pmt);opacity:.55}
.hs-ln .ro{color:var(--hs-pmt);font-size:10px}
.hs-ln p{font:400 12.5px/1.62 var(--fsr);margin-top:1px}
.hs-ln.now .hs-av{box-shadow:0 0 0 1.3px var(--ac),0 0 0 3px light-dark(rgba(255,255,255,.6),rgba(0,0,0,.3)),0 0 0 3.5px color-mix(in srgb,var(--ac) 35%,transparent),1px 2px 3px var(--shc)}
.hs-ln.now::before{content:"";position:absolute;left:-10px;top:5px;width:2px;height:14px;background:var(--ac);border-radius:1px}
/* 블록 ③ 지침 = 지문(들여쓰기 · 점선 · 깃펜 표식) */
.hs-dr{position:relative;margin:-2px 0 12px 32px;padding:1px 0 1px 11px;font:400 11.5px/1.55 var(--fsr);color:color-mix(in srgb,var(--ppi) 64%,transparent);
  background:linear-gradient(color-mix(in srgb,var(--ppi) 40%,transparent) 50%,transparent 0) 0 0/1px 4px repeat-y}
.hs-dr .q{position:absolute;left:-15px;top:2px;color:color-mix(in srgb,var(--mk) 80%,var(--ppi));opacity:.85}

/* ── z4 금 괘선 · 장 번호 메달 ── */
.hs-med{position:absolute;left:50%;top:62px;width:36px;height:36px;margin-left:-21px;border-radius:50%;display:grid;place-items:center;
  background:radial-gradient(circle at 50% 50%,color-mix(in srgb,var(--mk) 10%,var(--pp)),color-mix(in srgb,var(--mk) 18%,var(--pp)));
  box-shadow:0 0 0 .6px color-mix(in srgb,var(--mk) 90%,#000),0 0 0 2.6px color-mix(in srgb,var(--mk) 12%,var(--pp)),0 0 0 3.2px color-mix(in srgb,var(--mk) 60%,transparent),
    inset 0 1px 0 var(--hi),inset 0 -1px 2px rgba(0,0,0,.3),var(--e2)}
.hs-med svg{position:absolute;inset:3px;width:30px;height:30px;opacity:.55}
.hs-med b{position:relative;font:500 14px/1 var(--fl);color:color-mix(in srgb,var(--mk) 80%,var(--ppi));letter-spacing:.02em}
.hs-mrg{position:absolute;left:28px;top:96px;bottom:0;width:4px;border-left:.8px solid color-mix(in srgb,var(--mk) 45%,transparent);border-right:.5px solid color-mix(in srgb,var(--mk) 25%,transparent);pointer-events:none}

/* ── z5 조작: 윗막대 · 입력 막대(깨끗하게) ── */
.hs-top{position:absolute;left:0;right:0;top:24px;height:48px;display:flex;align-items:center;gap:2px;padding:0 6px;z-index:20;
  background:linear-gradient(var(--bg) 55%,color-mix(in srgb,var(--bg) 0%,transparent))}
.hs-top .ib{width:38px;height:38px;display:grid;place-items:center;color:var(--ink)}
.hs-top .t{flex:1;min-width:0;padding-left:2px;line-height:1.1}
.hs-top .t small{display:block;font:500 9px/1.2 var(--fs);letter-spacing:.14em;color:var(--ink2)}
.hs-top .t b{display:block;font:400 17px/1.15 var(--fd);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hs-cmp{position:absolute;left:0;right:0;bottom:0;z-index:20;padding:8px 12px 14px;background:var(--bg);
  box-shadow:0 -1px 0 var(--hl),0 -16px 26px -18px var(--shd)}
.hs-mode{position:relative;display:inline-flex;height:26px;padding:2px;border-radius:13px;box-shadow:inset 0 0 0 1px var(--ln);margin:0 0 8px 2px}
.hs-mode button{all:unset;cursor:pointer;position:relative;z-index:1;width:42px;height:22px;text-align:center;font:500 11px/22px var(--fs);color:var(--ink2);transition:color .25s}
.hs-mode .pill{position:absolute;left:2px;top:2px;width:42px;height:22px;border-radius:11px;background:var(--ink);transition:transform .34s var(--e-dec)}
.hs-cmp[data-m=dir] .pill{transform:translateX(42px)}.hs-cmp[data-m=scn] .pill{transform:translateX(84px)}
.hs-cmp[data-m=line] [data-m=line],.hs-cmp[data-m=dir] [data-m=dir],.hs-cmp[data-m=scn] [data-m=scn]{color:var(--bg)}
.hs-row{display:flex;align-items:center;gap:8px}
.hs-lead{flex:none;width:36px;height:36px;display:grid;place-items:center;transition:width .3s var(--e-std),opacity .2s;overflow:hidden}
.hs-lead .hs-av{width:32px;height:32px}
.hs-lead .cl{display:none;width:36px;height:36px;border-radius:50%;place-items:center;color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}
.hs-cmp[data-m=dir] .hs-lead .hs-av{display:none}.hs-cmp[data-m=dir] .hs-lead .cl{display:grid}
.hs-cmp[data-m=scn] .hs-lead{width:0;opacity:0;margin-right:-8px}
.hs-fld{flex:1;min-width:0;height:38px;display:flex;align-items:center;padding:0 14px;font-size:12px;color:var(--ink2);white-space:nowrap;overflow:hidden;position:relative;
  border-radius:19px;box-shadow:inset 0 0 0 1px var(--ln);transition:border-radius .3s var(--e-std),box-shadow .3s,padding .3s}
.hs-fld [data-p]{display:none}
.hs-cmp[data-m=line] [data-p=line],.hs-cmp[data-m=dir] [data-p=dir],.hs-cmp[data-m=scn] [data-p=scn]{display:inline}
.hs-cmp[data-m=dir] .hs-fld{border-radius:8px;box-shadow:none;background:linear-gradient(90deg,var(--ink2) 50%,transparent 0) 0 0/6px 1px repeat-x,linear-gradient(90deg,var(--ink2) 50%,transparent 0) 0 100%/6px 1px repeat-x,
  linear-gradient(var(--ink2) 50%,transparent 0) 0 0/1px 6px repeat-y,linear-gradient(var(--ink2) 50%,transparent 0) 100% 0/1px 6px repeat-y}
.hs-cmp[data-m=scn] .hs-fld{border-radius:2px;box-shadow:inset 0 0 0 1.5px var(--ink);padding-left:20px;font-family:var(--fsr)}
.hs-fld::before{content:"";position:absolute;left:0;top:0;bottom:0;width:0;background:var(--ink);transition:width .3s var(--e-std)}
.hs-cmp[data-m=scn] .hs-fld::before{width:6px}
.hs-fld .ty{color:var(--ink)}
.hs-fld .cr{display:inline-block;width:1.5px;height:15px;background:var(--ac);vertical-align:-3px;margin-left:1px}
.hs-snd{all:unset;cursor:pointer;width:36px;height:36px;flex:none;border-radius:50%;background:var(--pr);color:var(--onpr);display:grid;place-items:center;box-shadow:var(--e1)}
.hs-snd.off{background:var(--sf2);color:var(--ink2);box-shadow:none}

/* ② 어두운 무대 자막 — 판 없는 글자 + 아주 옅은 그림자 */
.hs-stage{position:absolute;left:0;right:0;top:78px;bottom:96px;padding:0 22px 0 24px;display:flex;flex-direction:column;justify-content:flex-end;
  -webkit-mask:linear-gradient(transparent,#000 46px);mask:linear-gradient(transparent,#000 46px)}
.hs-sub{display:flex;gap:9px;align-items:flex-start;margin:0 0 13px;cursor:pointer}
.hs-sub .tx{transition:color .5s var(--e-std)}
.hs-sub:not(.on) .tx{color:color-mix(in srgb,var(--ink) 70%,var(--bg))}
.hs-sub:not(.on) .hs-av{filter:brightness(.8)}
.hs-sub .hs-av{width:22px;height:22px;margin-top:1px}
.hs-sub .tx{font:400 13px/1.6 var(--fsr);color:var(--ink);text-shadow:0 1px 2px light-dark(rgba(255,255,255,.7),rgba(0,0,0,.75)),0 0 1px light-dark(rgba(255,255,255,.5),rgba(0,0,0,.5))}
.hs-sub .tx .nm{font:500 11.5px var(--fs);color:var(--hs-nm);letter-spacing:.02em}
.hs-sub .tx .ro{font:400 11px var(--fs);color:var(--hs-mt)}
.hs-sub .tx .sp{color:var(--hs-mt);opacity:.6;margin:0 3px;font-family:var(--fs)}
.hs-sub.on .hs-av{box-shadow:0 0 0 1.3px var(--ac),0 0 0 3px rgba(0,0,0,.35),0 0 0 3.5px color-mix(in srgb,var(--ac) 35%,transparent)}
.hs-sub .rl{display:block;height:1px;width:64%;margin:3px 0 0;background:linear-gradient(90deg,color-mix(in srgb,var(--mk) 60%,transparent),transparent)}
.hs-sdir{margin:-4px 0 13px 31px;font:400 11.5px/1.55 var(--fsr);color:var(--ink2);text-shadow:0 1px 2px light-dark(rgba(255,255,255,.6),rgba(0,0,0,.7));opacity:.8}
.hs-sdir::before{content:"— "}
.hs-ssc{position:relative;margin:0 -24px 16px;padding:9px 24px 10px;text-align:center;color:var(--hs-bandi);background:var(--hs-band);
  background-image:radial-gradient(60% 140% at 50% 0,rgba(255,255,255,.10),transparent 70%),var(--grain,none);background-size:100% 100%,90px 90px;
  box-shadow:inset 0 1px 0 color-mix(in srgb,var(--mk) 55%,transparent),inset 0 -1px 0 color-mix(in srgb,var(--mk) 35%,transparent)}
.hs-ssc .k{display:block;font:500 8.5px/1 var(--fs);letter-spacing:.3em;color:color-mix(in srgb,var(--mk) 75%,#fff);margin-bottom:4px}
.hs-ssc b{font:400 15px/1.2 var(--fd)}
.hs-ssc span.x{display:block;font:400 11px/1.5 var(--fsr);opacity:.8;margin-top:3px}
.hs-floor{position:absolute;left:-10%;right:-10%;bottom:0;height:46%;pointer-events:none;opacity:.85;
  background:repeating-linear-gradient(90deg,transparent 0 28px,light-dark(rgba(0,0,0,.05),rgba(255,255,255,.035)) 28px 29px);
  transform:perspective(220px) rotateX(58deg);transform-origin:50% 100%;-webkit-mask:linear-gradient(transparent,#000 70%);mask:linear-gradient(transparent,#000 70%)}

/* ③ 장 넘기기 — 막이 걷힘 */
.hs-cur{position:absolute;top:24px;bottom:96px;width:calc(53% + 8px);pointer-events:none;will-change:transform;transition:transform .9s cubic-bezier(.5,0,.12,1);
  background:linear-gradient(180deg,rgba(0,0,0,.5),transparent 16%,transparent 78%,rgba(0,0,0,.45)),
    repeating-linear-gradient(90deg,rgba(0,0,0,.28) 0,transparent 13px,rgba(255,255,255,.035) 24px,transparent 31px,rgba(0,0,0,.2) 43px),
    repeating-linear-gradient(90deg,var(--hs-v0) 0,var(--hs-v1) 5px,var(--hs-v0) 9px,var(--hs-v2) 14px,var(--hs-v0) 19px)}
.hs-cur.l{left:-8px;transform-origin:0 50%;transform:scaleX(.11)}
.hs-cur.r{right:-8px;transform-origin:100% 50%;transform:scaleX(.11)}
.hs-cur.l::before{content:"";position:absolute;inset:0;background:radial-gradient(80% 60% at 100% 30%,rgba(255,236,205,.13),transparent 70%)}
.hs-cur.r::before{content:"";position:absolute;inset:0;background:radial-gradient(90% 50% at 0 18%,rgba(255,236,205,.07),transparent 70%)}
.hs-cur::after{content:"";position:absolute;top:0;bottom:0;width:3px;background:repeating-linear-gradient(180deg,var(--mk) 0 1.2px,transparent 1.2px 3px);opacity:.75}
.hs-cur.l::after{right:0}.hs-cur.r::after{left:0}
.hs-cur .hem{position:absolute;left:0;right:0;bottom:0;height:9px;border-top:1px solid color-mix(in srgb,var(--mk) 80%,transparent);
  background:repeating-linear-gradient(90deg,color-mix(in srgb,var(--mk) 55%,transparent) 0 1px,transparent 1px 3px)}
.ph.hs-cl .hs-cur{transform:scaleX(1);transition:transform .45s cubic-bezier(.3,0,.8,.15)}
.hs-cmed{position:absolute;left:0;right:0;top:36%;text-align:center;opacity:0;transition:opacity .3s;color:#EFE6D2}
.ph.hs-mid .hs-cmed{opacity:1}
.hs-cmed .mm{position:relative;width:58px;height:58px;margin:0 auto 10px;display:grid;place-items:center;border-radius:50%;
  box-shadow:0 0 0 .7px color-mix(in srgb,var(--mk) 90%,#000),0 0 0 3px rgba(0,0,0,.3),0 0 0 3.6px color-mix(in srgb,var(--mk) 60%,transparent),0 8px 20px -6px #000}
.hs-cmed .mm svg{position:absolute;inset:4px;width:50px;height:50px;opacity:.6}
.hs-cmed .mm b{font:500 22px/1 var(--fl);color:var(--mk)}
.hs-cmed small{display:block;font:500 9.5px/1 var(--fs);letter-spacing:.3em;color:color-mix(in srgb,var(--mk) 70%,#fff)}
.hs-cmed strong{display:block;font:400 24px/1.2 var(--fd);margin-top:6px;text-shadow:0 2px 6px #000}
.hs-slit{position:absolute;left:50%;top:24px;bottom:0;width:4px;margin-left:-2px;opacity:0;pointer-events:none;
  background:linear-gradient(transparent,rgba(255,240,212,.75) 25%,rgba(255,240,212,.35) 80%,transparent);filter:blur(2px)}
.ph.hs-op .hs-slit{animation:hs-slit .9s cubic-bezier(.05,.7,.1,1)}
@keyframes hs-slit{0%{opacity:.9;transform:scaleX(1)}100%{opacity:0;transform:scaleX(46)}}
.ph.hs-topk{--key:radial-gradient(70% 55% at 50% -4%,light-dark(rgba(255,255,255,.8),rgba(255,236,205,.10)),transparent 70%)}
.ph.hs-topk .hs-pgw.sh{filter:drop-shadow(0 .5px 0 var(--shd)) drop-shadow(0 5px 6px var(--shc)) drop-shadow(0 14px 18px var(--shc))}
.hs-B,.hs-c3 .hs-A{display:none!important}
.hs-c3 .hs-B{display:flex!important}
.hs-med .hs-B,.hs-c3 .hs-med .hs-B,.hs-top .hs-B,.hs-c3 .hs-top .hs-B{display:none!important}
.hs-c3 .hs-med b.hs-B,.hs-c3 .hs-top b.hs-B{display:block!important}
.hs-c3 .hs-med b.hs-A,.hs-c3 .hs-top b.hs-A{display:none!important}
.hs-c3 .hs-B .hs-st{animation:hs-in .55s cubic-bezier(.05,.7,.1,1) both;animation-delay:calc(var(--i) * 95ms + 380ms)}
@keyframes hs-in{from{opacity:0;transform:translateY(10px)}}
.ph.hs-rm .hs-st,.ph.hs-rm .hs-new p,.ph.hs-rm .hs-new .qn{animation:none!important}.ph.hs-rm .hs-new p{clip-path:none}
.hs-end{display:flex;align-items:center;gap:8px;margin:6px 0 0;font:500 9.5px/1 var(--fs);letter-spacing:.2em;color:var(--hs-pmt)}
.hs-end i{flex:1;height:1px;background:color-mix(in srgb,var(--mk) 45%,transparent)}
.hs-next{all:unset;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:6px;margin:12px auto 0;height:30px;padding:0 16px;border-radius:15px;
  font:500 11.5px/1 var(--fs);color:var(--ppi);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ppi) 30%,transparent)}

/* ④ 저장 순간 — 지금 앱의 액체 은 방울(탐정 시안 MOMENTS save)이 제목 아래 선에 떨어져 맺힘 */
.hs-save.lqm{position:absolute;left:52px;right:14px;top:20px;height:62px;border-radius:0;overflow:hidden;background:none;box-shadow:none;z-index:21;pointer-events:none}
.hs-save .hs-sline{position:absolute;left:0;right:66px;top:52px;height:1px;background:linear-gradient(90deg,color-mix(in srgb,var(--mk) 75%,transparent),color-mix(in srgb,var(--mk) 20%,transparent))}
.hs-save.lqon .hs-sline{background:transparent}
.hs-save .hs-svd{position:absolute;right:0;top:45px;font:500 9.5px/1 var(--fs);color:var(--ink2);opacity:0;transition:opacity .25s;white-space:nowrap}
.hs-save.done .hs-svd{opacity:1}
.hs-save .hs-svd b{color:var(--lk);font-weight:500}
.hs-new{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s cubic-bezier(.2,0,0,1)}
.hs-new>div{overflow:hidden;min-height:0}
.ph.hs-sent .hs-new{grid-template-rows:1fr}
.hs-new .hs-ln{opacity:0;transition:opacity .3s .1s}
.ph.hs-sent .hs-new .hs-ln{opacity:1}
.hs-new p{position:relative;clip-path:inset(0 100% 0 0)}
.ph.hs-sent .hs-new p{animation:hs-write 1s .25s steps(18,end) forwards}
@keyframes hs-write{to{clip-path:inset(0 0 0 0)}}
.hs-new .qn{position:absolute;top:-10px;left:0;color:color-mix(in srgb,var(--mk) 70%,var(--ppi));opacity:0}
.ph.hs-sent .hs-new .qn{animation:hs-quill 1s .25s linear forwards}
@keyframes hs-quill{0%{opacity:1;left:0}92%{opacity:1}100%{opacity:0;left:92%}}
.hs-cmp .hs-sentf{display:none}
.ph.hs-sent .hs-cmp .hs-typed{display:none}.ph.hs-sent .hs-cmp .hs-sentf{display:inline}
.ph.hs-sent .hs-snd{background:var(--sf2);color:var(--ink2);box-shadow:none}

/* ⑤ 꾹 눌러 들기 · 메뉴 */
.hs-hold{position:relative;cursor:pointer;touch-action:none;user-select:none;-webkit-user-select:none;transition:opacity .3s,filter .3s}
.hs-hold>.in{position:relative;transition:scale .28s var(--e-std),rotate .3s var(--e-std),translate .3s var(--e-std),filter .28s}
.hs-hold.press>.in{scale:.985}
.hs-hold::before{content:"";position:absolute;inset:-4px -8px -2px -10px;border-radius:2px;opacity:0;transition:opacity .25s;
  box-shadow:inset 1px 2px 5px light-dark(rgba(60,40,10,.22),rgba(0,0,0,.5)),inset 0 0 0 .5px light-dark(rgba(60,40,10,.15),rgba(0,0,0,.4))}
.hs-hold.up{z-index:7}
.hs-hold.up::before{opacity:1}
.hs-hold.up>.in{scale:1.04;rotate:-1.1deg;translate:-3px -7px;filter:drop-shadow(0 .5px 0 var(--shd)) drop-shadow(6px 16px 14px var(--shd))}
.hs-hold>.in>.pp{position:relative}
.hs-hold.up>.in>.pp{margin:-6px -10px -4px -12px;padding:6px 10px 4px 12px;clip-path:__DK3__;background-color:light-dark(color-mix(in srgb,var(--pp) 86%,#EADBB8),var(--pp));
  background-image:linear-gradient(150deg,var(--hi),transparent 50%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px}
.hs-hold.up>.in>.pp::after{content:"";position:absolute;right:0;bottom:0;width:26%;height:40%;background:linear-gradient(135deg,transparent 55%,rgba(0,0,0,.12) 100%)}
.hs-dim{position:absolute;inset:0;z-index:6;opacity:0;pointer-events:none;transition:opacity .3s;
  background:linear-gradient(180deg,rgba(14,14,18,.30),rgba(14,14,18,.55))}
.ph.hs-held .hs-dim{opacity:1}
.hs-menu{position:absolute;right:4px;width:174px;z-index:8;display:flex;flex-direction:column;gap:5px;opacity:0;pointer-events:none;transition:opacity .2s}
.ph.hs-held .hs-menu{opacity:1;pointer-events:auto}
.hs-menu span{position:relative;display:flex;align-items:center;gap:9px;height:33px;padding:0 14px 0 24px;font:400 12px/1 var(--fs);cursor:pointer;
  background:color-mix(in srgb,#141418 88%,transparent);color:#F1EEE6;clip-path:polygon(12px 0,100% 0,100% 100%,12px 100%,0 50%);
  translate:14px 0;opacity:0;transition:translate .32s var(--e-dec),opacity .25s}
.ph.hs-held .hs-menu span{translate:0 0;opacity:1}
.ph.hs-held .hs-menu span:nth-child(2){transition-delay:.03s}.ph.hs-held .hs-menu span:nth-child(3){transition-delay:.06s}
.ph.hs-held .hs-menu span:nth-child(4){transition-delay:.09s}.ph.hs-held .hs-menu span:nth-child(5){transition-delay:.12s}
.hs-menu span .ic{opacity:.75}
.hs-menu span.hi{box-shadow:inset 0 -1px 0 var(--mk)}
.hs-menu span.hi::after{content:"";position:absolute;left:11px;top:50%;width:5px;height:5px;margin-top:-2.5px;rotate:45deg;background:var(--mk)}
.hs-menu span.dg{color:color-mix(in srgb,var(--cr) 45%,#fff)}

/* 펼친 화면 */
.hs-case{position:absolute;left:14px;top:44px;bottom:-10px;width:186px}
.hs-case .tab{position:absolute;left:14px;top:-13px;height:16px;padding:0 12px;font:500 8.5px/16px var(--fs);letter-spacing:.2em;color:var(--hs-pmt);
  background-color:var(--pp);border-radius:5px 5px 0 0;box-shadow:0 -.5px 0 var(--shc)}
.hs-case .ppr{inset:0;padding:13px 12px 10px;border-radius:3px}
.hs-case h5{font:400 18px/1.15 var(--fd);color:var(--ppi)}
.hs-case .s{font:400 9.5px/1.4 var(--fs);color:var(--hs-pmt);margin:1px 0 8px}
.hs-case .b3{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;margin-bottom:6px}
.hs-case .b3 span{height:22px;display:grid;place-items:center;font:400 9.5px/1 var(--fs);color:var(--ppi);border-radius:11px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ppi) 22%,transparent)}
.hs-case .sr{height:22px;display:flex;align-items:center;gap:6px;padding:0 9px;margin-bottom:4px;border-radius:11px;font:400 9.5px/1 var(--fs);color:var(--hs-pmt);background:color-mix(in srgb,var(--ppi) 6%,transparent)}
.hs-case .it{display:flex;align-items:center;gap:8px;height:23px;padding:0 6px;font:400 11px/1 var(--fs);color:var(--ppi);border-radius:3px}
.hs-case .it .ic{color:var(--hs-pmt)}
.hs-case .it.on{background:color-mix(in srgb,var(--ppi) 7%,transparent);box-shadow:inset 2px 0 0 var(--ac);font-weight:500}
.hs-case .lb{font:500 8px/1 var(--fs);letter-spacing:.2em;color:var(--hs-pmt);margin:7px 0 3px 6px}
.hs-case .ch{display:flex;align-items:center;gap:7px;height:22px;padding:0 6px;font:400 11px/1 var(--fsr);color:var(--ppi);border-radius:3px}
.hs-case .ch i{font:500 11.5px/1 var(--fl);font-style:normal;color:var(--hs-pnm);width:16px;display:grid;place-items:center}
.hs-case .ch.on{background:color-mix(in srgb,var(--ppi) 7%,transparent);box-shadow:inset 2px 0 0 var(--ac)}
.hs-case .pp{display:flex;align-items:center;gap:8px;height:30px;padding:0 4px;font:400 11.5px/1 var(--fs);color:var(--ppi)}
.hs-case .pp small{color:var(--hs-pmt);font-size:10px}
.hs-case .pp .hs-av{width:20px;height:20px}
.hs-rb{font:inherit;font-size:11px;margin-top:6px;padding:2px 10px;border-radius:10px;border:1px solid var(--ln,#ccc);background:none;color:inherit;cursor:pointer}
"""
CSS = CSS.replace("__DK1__", DK1).replace("__DK2__", DK2).replace("__DK3__", DK3)


# ───────── 내용 ─────────
WHO = {"리안": "탐정", "에드먼드": "집사", "마거릿": "감찰관"}
CH2 = [("scene", "동쪽 회랑 · 이른 아침", "창 너머로 안개가 낮게 깔렸다."),
       ("line", "에드먼드", "연회가 끝난 뒤 은 식기를 센 건 저 혼자였습니다."),
       ("line", "리안", "그럼 마지막으로 본 사람도 당신이겠군요."),
       ("dir", None, "리안은 대답 대신 식기장 자물쇠를 들여다본다."),
       ("line", "에드먼드", "…자물쇠는 처음부터 잠겨 있었습니다."),
       ("line", "리안", "잠긴 자물쇠가 가장 많은 걸 말해 주죠.")]
CH3 = [("scene", "왕궁 연회장 · 같은 날 정오", "식탁보 위에 은 식기 자리만 비어 있다."),
       ("line", "마거릿", "왕립 감찰원에서 왔어요. 실버리움 장부부터 보여 주세요."),
       ("dir", None, "에드먼드가 장부를 내밀며 눈을 피한다."),
       ("line", "리안", "장부라면 동쪽 회랑 금고에 있었습니다.")]

_MI = {
    "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "ins": '<path d="M4 6h16M4 11h16"/><path d="M12 14v7M8.5 17.5h7"/>',
    "swap": '<path d="M5 6h14" stroke-dasharray="2 2.4"/><path d="M5 12h14" stroke-dasharray="2 2.4"/><path d="M5 18h9"/><path d="M17 15.5l2.5 2.5-2.5 2.5"/>',
    "trash": '<path d="M4.5 7h15M9.5 7V4.5h5V7M6.5 7l1 13h9l1-13M10 11v5.5M14 11v5.5"/>',
}


def mi(name, size=15):
    import re
    body = re.sub(r"<(\w+)([^<>]*?)/>", r"<\1\2></\1>", _MI[name])
    return (f'<svg class="ic" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


def av(size=None):
    return f'<span class="hs-av">{ic("person", 18 if not size else size, 1.3)}</span>'


def blk(kind, a, t, now=False, st=None, hold=False):
    """원고 블록 하나(종이 위). st = 차례로 나타나는 순번(장 넘기기)."""
    sa = f' hs-st" style="--i:{st}' if st is not None else ""
    if kind == "scene":
        h = f'<div class="hs-sc{sa}"><span class="k">장면</span><b>{a}</b><span class="x">{t}</span></div>'
    elif kind == "dir":
        h = f'<div class="hs-dr{sa}"><span class="q">{quill(11)}</span>{t}</div>'
    else:
        h = (f'<div class="hs-ln{" now" if now else ""}{sa}">{av()}<div><div class="hd"><span class="nm">{a}</span><span class="sp">|</span>'
             f'<span class="ro">{WHO[a]}</span></div><p>{t}</p></div></div>')
    if hold:
        return f'<div class="hs-hold"><div class="in"><div class="pp">{h}</div></div></div>'
    return h


def blocks(lst, now_last=True, st0=None, hold=False):
    out = []
    for i, (k, a, t) in enumerate(lst):
        out.append(blk(k, a, t, now=(now_last and i == len(lst) - 1 and k == "line"), st=(None if st0 is None else st0 + i), hold=hold))
    return "".join(out)


def chead(no, title, when, st=None):
    sa = f' hs-st" style="--i:{st}' if st is not None else ""
    return (f'<div class="hs-chd{sa}"><span class="k">{no}</span><b class="t">{title}</b><span class="w">{when}</span>'
            f'<div class="hs-rl"><i></i><b></b><i></i></div></div>')


def arch_svg(w=300, h=596):
    """프로시니엄 아치 — 금 머리카락 선 두 줄 + 쐐기돌 메달 + 기둥 머리 + 아치 띠의 짧은 눈금."""
    import math
    x0, x1, y0, ry = 6, w - 6, 70, 46
    rx = (x1 - x0) / 2
    o = f"M{x0} {h}V{y0}A{_f(rx)} {ry} 0 0 1 {x1} {y0}V{h}"
    i = f"M{x0 + 5} {h}V{y0 + 2}A{_f(rx - 5)} {ry - 5} 0 0 1 {x1 - 5} {y0 + 2}V{h}"
    ticks = []
    for k in range(1, 18):
        a = math.pi * k / 18
        cx, cy = w / 2 - rx * math.cos(a), y0 - ry * math.sin(a)
        cx2, cy2 = w / 2 - (rx - 5) * math.cos(a), y0 + 2 - (ry - 5) * math.sin(a)
        ticks.append(f"M{_f(cx)} {_f(cy)}L{_f(cx2)} {_f(cy2)}")
    cap = f"M{x0 - 2} {y0 + 6}h13M{x0 - 2} {y0 + 9}h13M{x1 + 2} {y0 + 6}h-13M{x1 + 2} {y0 + 9}h-13"
    key = medal(16, 8)
    return (f'<svg class="hs-arch" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".8">'
            f'<path d="{o}"/><path d="{i}" stroke-width=".5"/><path d="{"".join(ticks)}" stroke-width=".5"/><path d="{cap}" stroke-width=".6"/>'
            f'<g transform="translate({_f(w / 2 - 8)} {y0 - ry - 9})">{key[key.index(">") + 1:key.rindex("</svg>")]}</g></svg>')


def mat():
    from base import star4
    fl = f'<span class="fl">{star4(9, fill="currentColor")}</span>'
    pos = ["left:11px;top:11px", "right:11px;top:11px"]
    return '<div class="hs-mat">' + "".join(fl.replace('class="fl"', f'class="fl" style="{p}"') for p in pos) + "</div>"


def desk(with_mat=True):
    return layer('<div class="hs-desk"></div>' + (mat() if with_mat else ""), 0, "z0 책상 · 먹 펠트 결 + 가죽 압지(금 박 테 두 줄)")


def deco(drapes=True, w=300, h=596):
    d = ('<i class="hs-drp l"></i><i class="hs-drp r"></i><i class="hs-tie l"></i><i class="hs-tie r"></i>' if drapes else "")
    return layer(arch_svg(w, h) + d, 1, "z1 무대 장식 · 프로시니엄 아치 선 + 묶인 휘장 가장자리")


PDUST = "150,116,66"    # 밝은 종이 위 먼지 — 빛 속 티끌이 종이 결 위에 따뜻한 점으로


def page(inner, cls="", style="", extra="", lit="tl", glow=""):
    """양피지 쪽. lit = 종이에 떨어지는 빛(tl 왼쪽 위 · tc 위 가운데), glow = 종이 위 빛 웅덩이 · 먼지 · 창살 그늘."""
    st = f' style="{style}"' if style else ""
    return (f'<div class="hs-pgw sh {cls}"{st}><i class="hs-stk k3"></i><i class="hs-stk k2"></i><i class="hs-stk k1"></i>'
            f'<div class="hs-pg ppr"><div class="hs-lit {lit}" data-zl="z2 빛 · 종이에 떨어진 빛">{glow}</div>{inner}</div>{extra}</div>')


def top(kick, title, right=("search", "more"), extra_title=""):
    return (f'<div class="hs-top" data-z style="--z:5"><span class="ib">{ic("menu")}</span><span class="t"><small>{kick}</small>{extra_title or f"<b>{title}</b>"}</span>'
            + "".join(f'<span class="ib">{ic(r, 19)}</span>' for r in right) + "</div>")


def composer(mode="line", typed="", sent="", live_modes=True):
    ph = {"line": "리안의 대사", "dir": "지침을 적어요", "scn": "장소 · 때 · 분위기"}
    if typed:
        fld = (f'<span class="hs-typed"><span class="ty">{typed}</span><span class="cr"></span></span>'
               f'<span class="hs-sentf">{ph["line"]}</span>')
    else:
        fld = "".join(f'<span data-p="{k}">{v}</span>' for k, v in ph.items())
    bar = ('<div class="hs-mode" role="tablist"><i class="pill"></i>'
           + "".join(f'<button type="button" role="tab" data-m="{k}">{t}</button>' for k, t in (("line", "대사"), ("dir", "지침"), ("scn", "장면")))
           + "</div>")
    snd = f'<button type="button" class="hs-snd{"" if typed else " off"}"{" data-hs-send" if typed else ""} aria-label="보내기">{ic("send", 16)}</button>'
    return (f'<div class="hs-cmp" data-m="{mode}" data-z style="--z:5" data-zl="z5 입력 막대 · 모드 막대 + 화자 + 입력칸 + 보내기">{bar}'
            f'<div class="hs-row"><span class="hs-lead">{av(22)}<span class="cl">{ic("clip", 17)}</span></span>'
            f'<span class="hs-fld">{fld}</span>{snd}</div></div>')


def live(fig, cls):
    return (fig.replace('class="ph ', 'class="ph live ', 1)
            .replace(f'<figure class="pf {cls}">', f'<figure class="pf {cls}">{xp_button()}', 1))


def hs_cone(cx="50%", cw="70%", ch="80%", ca="16deg", cc="", rot=0):
    c = f";--cc:{cc}" if cc else ""
    r = f";rotate:{rot}deg" if rot else ""
    return f'<i class="hs-cone" aria-hidden="true" style="--cx:{cx};--cw:{cw};--ch:{ch};--ca:{ca}{c}{r}"></i>'


def reset_btn(label="처음으로", extra=""):
    return f'{extra}<button type="button" class="hs-rb" data-hs-reset>{label}</button>'


def cap_btn(act, label):
    return f'<button type="button" class="hs-rb" data-hs-do="{act}">{label}</button>'


def with_btns(fig, btns):
    return fig.replace("</figcaption>", f'<span class="hs-btns" style="display:flex;gap:6px;flex-wrap:wrap">{btns}</span></figcaption>', 1)


# ───────── ① 밝게 기본 — 종이 쪽 위 대본 ─────────
def v_light():
    light = ('<div class="hs-win"></div>' + pool("62%", "70%", "120%", "16%", "rgba(255,250,232,.45)")
             + dust(24, .38, .8, "255,246,222"))
    inner = f'<div class="hs-in">{chead("제2장", "연회 다음 날", "왕궁 · 동쪽 회랑")}{blocks([CH2[0], CH2[1], CH2[3], CH2[4], CH2[5]])}</div>'
    z4 = (f'<div class="hs-med" data-z style="--z:4" data-zl="z4 금속 · 장 번호 메달">{medal(30, 12)}<b>Ⅱ</b></div>'
          f'<div class="hs-mrg" data-z style="--z:4" data-zl="z4 금 괘선 · 여백 두 줄"></div>')
    body = (desk() + deco()
            + layer(light, 2, "z2 빛 · 아치 창 햇빛(소프트 라이트) + 먼지 24 + 화자 빛 웅덩이")
            + layer(page(inner, glow='<i class="ml"></i>' + pool("40%", "91%", "120%", "18%", "rgba(255,250,232,.7)") + dust(22, .32, .9, PDUST)), 3, "z3 양피지 쪽 · 데클 + 쌓인 쪽 셋 + 섬유 결")
            + z4 + top("원고", "은빛 궁전의 밤") + composer("line"))
    f = phone(body, "book", False, cls="hs", label="① 밝게 기본 — 양피지 쪽 위 대본",
              sub="가죽 압지 위에 데클 가장자리 양피지, 오른쪽에 쌓인 쪽 세 장의 두께. 아치 창 햇빛이 왼쪽 위에서 비스듬히 들고 먼지가 그 안에서만 오른다. 대사는 말풍선 없이 「이름 | 역할」 + 명조 맨 글. 입력란 모드 막대(대사 · 지침 · 장면)를 눌러 보세요 — 선택 면이 미끄러지고 입력칸 모양이 바뀝니다.")
    return live(f, "hs")


# ───────── ② 어둡게 — 무대 위 자막 ─────────
def v_dark():
    beam = ('<i class="hs-lamp"></i><i class="hs-beam" style="--br:4deg;--bh:560px"></i><i class="hs-glow" style="--gx:170px;--gy:452px"></i>'
            + dust(30, .5, .42, "236,238,255"))
    lines = [("scene", "동쪽 회랑 · 이른 아침", "창 너머로 안개가 낮게 깔렸다.")] + CH2[1:]
    out = []
    for i, (k, a, t) in enumerate(lines):
        if k == "scene":
            out.append(f'<div class="hs-ssc"><span class="k">장면</span><b>{a}</b><span class="x">{t}</span></div>')
        elif k == "dir":
            out.append(f'<div class="hs-sdir">{t}</div>')
        else:
            on = " on" if i == len(lines) - 1 else ""
            out.append(f'<div class="hs-sub{on}" data-spot>{av(16)}<div class="tx"><span class="nm">{a}</span><span class="sp">|</span><span class="ro">{WHO[a]}</span>'
                       f'<span class="sp" style="margin-left:0">:</span> {t}<i class="rl"></i></div></div>')
    stage = f'<div class="hs-stage hs-sp">{"".join(out)}</div>'
    body = (layer('<div class="hs-desk"></div><div class="hs-floor"></div>', 0, "z0 무대 바닥 · 먹 펠트 + 원근 널 선")
            + deco()
            + layer(beam, 2, "z2 빛 · 위 가운데 스포트라이트 + 화자 빛 웅덩이 + 먼지 30")
            + layer(stage, 3, "z3 자막 · 판 없는 글자 + 아주 옅은 그림자")
            + f'<div class="hs-med" data-z style="--z:4;top:66px" data-zl="z4 금속 · 장 번호 메달">{medal(30, 12)}<b>Ⅱ</b></div>'
            + top("원고 · 제2장", "연회 다음 날") + composer("line"))
    f = phone(body, "vault", True, cls="hs hs-dk", label="② 어둡게 — 무대 위 자막",
              sub="종이를 걷고 무대만 남겼다. 대사는 실버 팰리스 자막 그대로 「이름 | 역할: 대사」(이름 금빛 · 판 없음 · 옅은 그림자), 장면은 무대 막 앞 먹 띠. 대사 줄을 눌러 보세요 — 스포트라이트가 그 화자에게 기울고 그 줄만 또렷해집니다(누르기는 시안에서 보여 주려는 것, 앱에서는 지금 쓰는 마지막 화자에 자동).")
    return live(f, "hs hs-dk")


# ───────── ③ 장 머리 + 장 넘기기 — 막이 걷힘 ─────────
def v_turn():
    light = hs_cone("50%", "100%", "86%", "16deg", "rgba(255,236,205,.17)") + '<i class="hs-lamp" style="top:16px"></i>' + dust(26, .5, .5, "255,236,205")
    a = (f'<div class="hs-in bot hs-A">{blocks(CH2[2:])}<div class="hs-end"><i></i>제2장 끝<i></i></div>'
         f'<button type="button" class="hs-next" data-hs-turn>다음 장 {ic("chevr", 14)}</button></div>')
    b = (f'<div class="hs-in hs-B">{chead("제3장", "감찰원의 장부", "왕궁 연회장 · 정오", st=0)}{blocks(CH3, st0=1)}</div>')
    curtain = ('<div class="hs-cur l"><i class="hem"></i></div><div class="hs-cur r"><i class="hem"></i></div><i class="hs-slit"></i>'
               f'<div class="hs-cmed"><div class="mm">{medal(50, 16)}<b>Ⅲ</b></div><small>제3장</small><strong>감찰원의 장부</strong></div>')
    z4 = (f'<div class="hs-med" data-z style="--z:4" data-zl="z4 금속 · 장 번호 메달">{medal(30, 12)}<b class="hs-A">Ⅱ</b><b class="hs-B">Ⅲ</b></div>'
          f'<div class="hs-mrg" data-z style="--z:4"></div>')
    title = '<b class="hs-A">연회 다음 날</b><b class="hs-B">감찰원의 장부</b>'
    body = (desk() + deco(drapes=False)
            + layer(light, 2, "z2 빛 · 위 가운데 무대 조명 + 먼지 26")
            + layer(page(a + b, lit="tc", glow=hs_cone("50%", "110%", "95%", "17deg", "rgba(255,236,205,.09)") + dust(24, .5, .55, "255,236,205")), 3, "z3 어두운 종이 쪽 · 데클 + 쌓인 쪽")
            + z4
            + layer(curtain, 4.5, "z4.5 막 · 먹 벨벳 주름 + 금 술 · 단(걷히면 양옆에 모여 섬)")
            + top("원고", "", extra_title=title) + composer("line"))
    f = phone(body, "ink", True, cls="hs hs-turn", label="③ 장 넘기기 — 막이 걷힘",
              sub="「다음 장」을 눌러 보세요. 양옆에 모여 있던 막이 닫히고(450ms 강조 가속) 막 위에 장 번호 메달이 떠오른 뒤, 가운데 빛줄기와 함께 막이 무겁게 걷히며(900ms) 제3장 머리 · 블록이 차례로 들어옵니다. 막은 넓은 면이라 먹 벨벳, 진홍은 주름 그늘에 20% · 금은 술 · 단에만.")
    f = f.replace('class="ph ', 'class="ph hs-topk ', 1)
    return with_btns(live(f, "hs hs-turn"), cap_btn("turn", "장 넘기기 재생") + reset_btn())


# ───────── ④ 저장 순간 — 지금 앱의 액체 은 ─────────
def v_save():
    light = hs_cone("16%", "150%", "110%", "20deg", rot=-20) + pool("56%", "78%", "120%", "16%", "rgba(255,255,255,.5)") + dust(22, .34, .7, "250,248,240")
    newb = (f'<div class="hs-new"><div><div class="hs-ln now">{av()}<div><div class="hd"><span class="nm">리안</span><span class="sp">|</span><span class="ro">탐정</span></div>'
            f'<p>그럼 장부는 누가 마지막으로 봤죠?<span class="qn">{quill(14)}</span></p></div></div></div></div>')
    old = CH2
    inner = f'<div class="hs-in bot">{blocks(old, now_last=False)}{newb}</div>'
    host = ('<div class="lqm hs-save" data-mo="save" data-grp="hs" data-zl="z5 순간 · 액체 은 방울(지금 앱 효과)">'
            '<span class="hs-sline" data-a="line"></span><span class="hs-svd"><b>저장됨</b> · 방금</span><canvas class="lqo" aria-hidden="true"></canvas></div>')
    body = (desk() + deco()
            + layer(light, 2, "z2 빛 · 왼쪽 위 스탠드(소프트 라이트) + 먼지 22")
            + layer(page(inner, style="top:76px", glow=pool("40%", "80%", "120%", "16%", "rgba(255,252,240,.8)") + dust(20, .3, .9, PDUST)), 3, "z3 양피지 쪽 · 데클 + 쌓인 쪽")
            + '<div class="hs-mrg" data-z style="--z:4;top:76px"></div>'
            + top("원고 · 제2장", "연회 다음 날", right=("more",)) + host
            + composer("line", typed="그럼 장부는 누가 마지막으로 봤죠?"))
    f = phone(body, "ink", False, cls="hs hs-save-f", label="④ 저장 순간 — 지금 앱의 액체 은 방울",
              sub="보내기를 눌러 보세요. 새 대사가 깃펜 끝을 따라 적히고, 곧 제목 아래 선에 액체 은 방울이 떨어져 맺히며 양쪽으로 갈라집니다(지금 앱 저장 순간 · 900ms, 실시간 WebGL). 그림은 쉬는 끝 상태라 처음부터 「저장됨」입니다.")
    return with_btns(live(f, "hs hs-save-f"), cap_btn("save", "저장 재생") + reset_btn())


# ───────── ⑤ 블록 꾹 눌러 들기 · 메뉴 ─────────
def v_hold():
    light = hs_cone("14%", "150%", "110%", "21deg", "rgba(255,226,180,.12)", rot=-20) + pool("38%", "52%", "110%", "30%", "rgba(255,226,180,.05)") + dust(28, .3, .7, "255,236,205")
    lst = CH2[1:]
    items = []
    for i, (k, a, t) in enumerate(lst):
        h = blk(k, a, t, now=False, hold=True)
        if i == 1:
            h = h.replace('class="hs-hold"', 'class="hs-hold up"', 1)
        items.append(h)
    menu = ('<div class="hs-menu" style="top:262px">'
            f'<span class="hi">{mi("up")}위로 옮기기</span><span>{mi("down")}아래로 옮기기</span><span>{mi("ins")}사이에 넣기</span>'
            f'<span>{mi("swap")}지침으로 바꾸기</span><span class="dg">{mi("trash")}지우기</span></div>')
    inner = f'<div class="hs-in bot" style="-webkit-mask:none;mask:none">{blk(*CH2[0])}{"".join(items)}</div><div class="hs-dim"></div>{menu}'
    body = (desk() + deco()
            + layer(light, 2, "z2 빛 · 왼쪽 위 스탠드 원뿔 + 먼지 28")
            + layer(page(inner, cls="hs-lp", glow=dust(22, .3, .9, PDUST)), 3, "z3 양피지 쪽 · 들린 블록은 종이 띠로 잘려 떠오름(e3)")
            + '<div class="hs-mrg" data-z style="--z:4"></div>'
            + top("원고 · 제2장", "연회 다음 날") + composer("line"))
    f = phone(body, "board", True, cls="hs hs-hold-f", label="⑤ 블록 꾹 눌러 들기 · 선택지 막대",
              sub="블록을 꾹 눌러 보세요. 그 블록이 데클 종이 띠로 잘려 들리고(1.04배 · −1.1° · 그림자 e3), 쪽에는 눌린 자국이 남고, 오른쪽에 실버 팰리스 선택지 막대가 차례로 미끄러져 들어옵니다. 빈 곳을 누르면 내려놓습니다.")
    f = f.replace('class="ph ', 'class="ph hs-held ', 1)
    return live(f, "hs hs-hold-f")


# ───────── ⑥ 펼친 화면 ─────────
def v_wide():
    light = ('<div class="hs-win" style="left:-20%;width:90%"></div>' + pool("58%", "74%", "60%", "16%", "rgba(255,250,232,.45)")
             + dust(30, .36, .6, "255,246,222"))
    def it(icn, t, on=False):
        return f'<div class="it{" on" if on else ""}">{ic(icn, 15)}<span>{t}</span></div>'
    case = ('<div class="hs-case sh"><span class="tab">사건 파일</span><div class="ppr paper">'
            '<h5>은빛 궁전의 밤</h5><div class="s">빅토리아풍 추리극</div>'
            '<div class="b3"><span>서재로</span><span>설정</span><span>즐겨찾기</span></div>'
            f'<div class="sr">{ic("search", 12)}<span>프로젝트 찾기</span></div>'
            + it("home", "개요") + it("pen", "원고", True) + it("nodes", "노드") + it("wiki", "위키")
            + '<div class="lb">장</div>'
            '<div class="ch"><i>Ⅰ</i>은 식기</div><div class="ch on"><i>Ⅱ</i>연회 다음 날</div><div class="ch"><i>Ⅲ</i>감찰원의 장부</div>'
            '<div class="lb">위키</div>'
            f'<div class="ch"><i>{ic("person", 12)}</i>리안</div><div class="ch"><i>{ic("term", 12)}</i>실버리움</div>'
            f'<div class="it" style="margin-top:4px">{ic("set", 15)}<span>앱 설정</span></div>'
            + "</div></div>")
    inner = f'<div class="hs-in">{chead("제2장", "연회 다음 날", "왕궁 · 동쪽 회랑")}{blocks(CH2)}</div>'
    pg = page(inner, style="left:236px;right:66px;top:40px", glow='<i class="ml"></i>' + dust(24, .3, .9, PDUST))
    z4 = (f'<div class="hs-med" data-z style="--z:4;top:22px;left:calc(236px + (100% - 302px) / 2);margin-left:-18px">{medal(30, 12)}<b>Ⅱ</b></div>'
          '<div class="hs-mrg" data-z style="--z:4;left:248px;top:60px"></div>')
    tb = ('<div class="hs-top" data-z style="--z:5;top:0;left:216px;right:0;height:40px;background:none"><span class="t"></span>'
          f'<span class="ib">{ic("search", 19)}</span><span class="ib">{ic("more", 19)}</span></div>')
    cmp = composer("line").replace('class="hs-cmp"', 'class="hs-cmp" style="left:236px;right:66px;border-radius:12px 12px 0 0"', 1)
    body = (layer('<div class="hs-desk"></div><div class="hs-mat" style="top:12px"></div>', 0, "z0 책상 · 가죽 압지")
            + layer(arch_svg(400, 460).replace('class="hs-arch"', 'class="hs-arch" style="left:206px;width:400px;top:0;height:100%"', 1)
                    + '<i class="hs-drp r" style="right:0;top:0"></i>', 1, "z1 아치 · 휘장")
            + layer(light, 2, "z2 창 햇빛 + 먼지")
            + layer(case + pg, 3, "z3 사건 파일 · 양피지 쪽")
            + z4 + tb + cmp)
    f = wide(body, "book", False, label="⑥ 펼친 화면 — 사건 파일 + 무대 위 대본",
             sub="왼쪽 늘 열린 사이드 패널(1판 · 지금 앱과 같은 항목: 서재로 · 설정 · 즐겨찾기 · 찾기 · 개요 · 원고 · 노드 · 위키 · 장 · 위키 문서 · 앱 설정)을 출시판 「흰 사건 파일」 폴더 재질로, 가운데는 아치 아래 양피지 쪽과 입력 막대. 구조는 1판 그대로, 재질 · 빛만 바꿈. 지금 위치는 보라 한 줄.")
    return f.replace('class="ph ', 'class="ph live hs ', 1)


LAYERS = [
    ("z0 책상", "먹 펠트(어둡게) / 밝은 서재 바탕 + 결 두 겹 · 가죽 압지(먹 9%) + 금 박 테 두 줄 · 모서리 별 둘", "빛 하나의 감쇠 · 비네팅 70px", "없음",
     "<code>Modifier.background</code> + 결 <code>ImageShader(REPEAT)</code>, 압지 = <code>drawRoundRect</code> + 금 선 두 줄"),
    ("z1 무대 장식", "프로시니엄 아치(금 머리카락 선 두 줄 · 눈금 17 · 기둥 머리 · 쐐기돌 메달) 26% · 묶인 휘장 가장자리 15px", "선만, 그림자 없음", "시차만(깊이 1)",
     "<code>Canvas</code> 경로 한 번 그려 <code>drawWithCache</code>"),
    ("z2 빛", "밝게: 아치 창 햇빛(창살 무늬, 소프트 라이트) · 어둡게: 위 가운데 스포트라이트 + 화자 빛 웅덩이 · 먼지 22–30", "빛은 화면마다 하나, 화자 빛은 같은 빛의 웅덩이", "먼지 6–18px/초 · 스포트라이트가 고른 화자로 0.75초에 기울어짐",
     "원뿔 = <code>Brush.sweepGradient</code> + <code>graphicsLayer{ rotationZ }</code>, 먼지 = <code>Canvas</code> 점(비용 A–B)"),
    ("z3 양피지 쪽", "데클 가장자리(네 변 30점) · 오른쪽 쌓인 쪽 셋(2 · 4 · 6px 어긋남, 점점 어둡게) · 섬유 결 두 겹 · 가장자리 그을음", "겹 그림자 세 겹(0.5 · 5 · 14px), 들리면 e3", "들기 0.28초 · 내려놓기 0.3초(표준)",
     "쪽 = <code>GenericShape</code>(데클) + <code>shadow</code>, 쌓인 쪽 = 같은 모양 셋 <code>offset</code>"),
    ("블록", "장면 = 먹 띠(붓 끝 · 위 금 선) · 대사 = 초상 메달 + 「이름 | 역할」 + 명조 맨 글 · 지침 = 들여쓰기 + 점선 + 깃펜 표식", "먹 띠 위쪽만 빛을 받음", "새 블록: 깃펜이 따라가며 적힘 1초", "그대로 Compose Text · 띠 = <code>clip</code>"),
    ("z4 금속 · 금", "장 번호 메달(음각 테 · 꽃잎 12 · 라틴 숫자) · 여백 금 괘선 두 줄 · 장 머리 괘선 + 마름모", "광택 그라디언트 없음 — 선 두 줄 + 안쪽 그림자", "없음", "<code>drawCircle</code> 고리 셋 + <code>inset</code> 그림자"),
    ("z4.5 막(③)", "먹 벨벳 주름(진홍 20–30% 섞음) · 안쪽 끝 금 술 · 아래 금 단 · 걷히면 양옆에 11% 폭으로 모여 섬", "막 안쪽 위에 무대 빛 반사 · 열릴 때 가운데 빛줄기", "닫힘 450ms 강조 가속 · 열림 900ms 무겁게 시작해 부드럽게 끝(0.5, 0, 0.12, 1) · 블록 차례로 95ms",
     "<code>graphicsLayer{ scaleX; transformOrigin }</code> 판 둘 + 주름은 작은 사인 음영 AGSL(선택)"),
    ("z5 조작", "윗막대 · 입력 막대(먹, 장식 0) · 모드 막대 선택 면 미끄러짐", "입력 막대 위 그림자 한 겹", "선택 면 0.34초 강조 감속", "그대로"),
    ("순간(④)", "지금 앱 액체 은 저장 순간 — 방울이 떨어져 선에 맺히고 양쪽 구슬로 갈라짐", "자체 반사", "900ms(떨어짐 강조 가속 → 퍼짐 강조 감속)", "지금 앱 <code>CvMotion.Moment</code> AGSL 그대로"),
]

SCRIPT = r"""<script>
(() => {
  const rm = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hex = (c) => { const m = (c || '').match(/[\d.]+/g); return m ? '#' + m.slice(0, 3).map((x) => Math.round(+x).toString(16).padStart(2, '0')).join('') : null; };
  // 액체 은 셰이더는 --bg를 #rrggbb로 읽는다 — light-dark() 무대에서 지금 색을 풀어 넣어 줌
  const tone = (host) => { const cs = getComputedStyle(host.closest('.ph')); const b = hex(cs.backgroundColor), i = hex(cs.color);
    if (b) host.style.setProperty('--bg', b); if (i) host.style.setProperty('--prim', i); };
  const hosts = () => document.querySelectorAll('.hs-save.lqm');
  hosts().forEach(tone);
  requestAnimationFrame(() => document.querySelectorAll('.hs-sp .hs-sub.on').forEach((el) => aim(el)));
  const LQ = () => { try { return typeof LQ2 !== 'undefined' && LQ2 ? LQ2 : null; } catch (e) { return null; } };
  const playSave = (ph) => { const host = ph.querySelector('.hs-save'); if (!host) return; tone(host);
    const L = LQ(), v = L && L.views.find((x) => x.host === host);
    host.classList.remove('done');
    if (!v) { setTimeout(() => host.classList.add('done'), rm() ? 0 : 700); return; }
    if (rm()) { v.an.m = { t0: -1e9, dur: 1 }; v.dirty = true; L.render(v, performance.now()); host.classList.add('done'); return; }
    const t0 = performance.now(); v.an.m = { t0, dur: 900 }; v.dirty = true;
    const step = (now) => { L.render(v, now); if (now - t0 < 980) requestAnimationFrame(step); }; requestAnimationFrame(step); };
  const send = (ph) => { ph.classList.toggle('hs-rm', rm()); if (!ph.classList.contains('hs-sent')) { ph.classList.add('hs-sent'); setTimeout(() => playSave(ph), rm() ? 0 : 900); } else playSave(ph); };
  // 장 넘기기 — 막이 닫히고(450) · 메달 · 막이 걷힘(900)
  const turn = (ph) => { if (ph.dataset.busy) return; ph.dataset.busy = 1; const q = rm() ? 0 : 1; ph.classList.toggle('hs-rm', !q);
    ph.classList.add('hs-cl'); setTimeout(() => ph.classList.add('hs-mid'), 300 * q);
    setTimeout(() => { ph.classList.toggle('hs-c3'); ph.classList.remove('hs-cl', 'hs-mid'); ph.classList.add('hs-op'); }, 1120 * q);
    setTimeout(() => { ph.classList.remove('hs-op'); delete ph.dataset.busy; }, 2100 * q + 20); };
  // 스포트라이트가 고른 화자로 기울어짐
  const aim = (el) => { const ph = el.closest('.ph'), lay = ph.querySelector('.hs-beam'); if (!lay) return;
    ph.querySelectorAll('[data-spot].on').forEach((x) => x.classList.remove('on')); el.classList.add('on');
    const pr = ph.getBoundingClientRect(), s = pr.width / ph.offsetWidth, r = el.getBoundingClientRect();
    const tx = (r.left - pr.left) / s + 90, ty = (r.top - pr.top + r.height / 2) / s;
    const dx = tx - 150, dy = ty + 30, ang = -Math.atan2(dx, dy) * 180 / Math.PI;
    lay.style.setProperty('--br', ang.toFixed(1) + 'deg'); lay.style.setProperty('--bh', Math.round(Math.hypot(dx, dy) + 110) + 'px');
    const g = ph.querySelector('.hs-glow'); if (g) { g.style.setProperty('--gx', tx + 'px'); g.style.setProperty('--gy', ty + 'px'); } };
  // 꾹 눌러 들기
  let T = 0, pressed = null;
  const hold = (b) => { const ph = b.closest('.ph'), pg = b.closest('.hs-pgw');
    ph.querySelectorAll('.hs-hold.up').forEach((x) => x.classList.remove('up')); b.classList.add('up'); ph.classList.add('hs-held');
    const m = pg.querySelector('.hs-menu'); if (m) { const pr = pg.getBoundingClientRect(), s = pr.height / pg.offsetHeight, r = b.getBoundingClientRect();
      let top = (r.bottom - pr.top) / s + 10; if (top + 190 > pg.offsetHeight - 110) top = (r.top - pr.top) / s - 196; m.style.top = Math.max(8, top) + 'px'; } };
  const drop = (ph) => { ph.classList.remove('hs-held'); ph.querySelectorAll('.hs-hold.up').forEach((x) => x.classList.remove('up')); };
  document.addEventListener('pointerdown', (e) => { const b = e.target.closest('.hs-hold'); if (!b || b.classList.contains('up')) return;
    pressed = b; b.classList.add('press'); clearTimeout(T); T = setTimeout(() => { b.classList.remove('press'); hold(b); pressed = null; }, 420); });
  const cancel = () => { clearTimeout(T); if (pressed) { pressed.classList.remove('press'); pressed = null; } };
  document.addEventListener('pointerup', cancel); document.addEventListener('pointercancel', cancel);
  document.addEventListener('click', (e) => {
    const t = e.target;
    if (t.closest('.bar button[data-k="ph"]')) { setTimeout(() => { hosts().forEach(tone); window.dispatchEvent(new Event('resize')); }, 60); return; }
    const m = t.closest('.hs-mode button[data-m]'); if (m) { m.closest('.hs-cmp').dataset.m = m.dataset.m; return; }
    const s = t.closest('[data-hs-send]'); if (s) { send(s.closest('.ph')); return; }
    const n = t.closest('[data-hs-turn]'); if (n) { turn(n.closest('.ph')); return; }
    const sp = t.closest('.hs-sp [data-spot]'); if (sp) { aim(sp); return; }
    const d = t.closest('[data-hs-do]'); if (d) { const ph = d.closest('.pf').querySelector('.ph'); if (d.dataset.hsDo === 'turn') { if (ph.dataset.busy) return; ph.classList.remove('hs-c3'); requestAnimationFrame(() => turn(ph)); } else send(ph); return; }
    const r = t.closest('[data-hs-reset]'); if (r) { const ph = r.closest('.pf').querySelector('.ph'); if (ph.dataset.busy) return;
      ph.classList.remove('hs-sent', 'hs-c3', 'hs-cl', 'hs-op', 'hs-mid'); const h = ph.querySelector('.hs-save'); if (h) h.classList.add('done'); return; }
    const ph = t.closest('.ph.hs-held'); if (ph && !t.closest('.hs-hold.up')) drop(ph);
  });
})();
</script>"""

SECTIONS = [
    {"id": "hs", "title": "원고 — 무대 위 대본, 정밀 시안",
     "lede": "원고를 「대본이 놓인 무대」로 쌓았다. 가죽 압지 위 양피지 쪽(두께 · 데클), 그 위 금 괘선과 장 번호 메달, 뒤로는 아치와 휘장, 빛 하나와 그 속에서 오르는 먼지. 블록 셋 · 입력란 구조는 지금 앱 그대로이고, 장 넘기기는 막이 걷히는 전환, 저장은 지금 앱의 액체 은 순간을 실제로 띄웠다.",
     "items": [v_light(), v_dark(), v_turn(), v_save(), v_hold()],
     "notes": '<div style="margin-top:18px">' + v_wide() + "</div>"
              + '<h3 style="margin-top:22px">층 명세</h3>' + lay_table(LAYERS)
              + '<p class="note"><b>참고안</b> — 실버 팰리스 모바일 대화 자막 「이름 | 역할: 대사」(이름 금빛 · 판 없음, <code>research/sp-visual-survey.md</code> V6 · 82행) · 출시판 「빛나는 흰 사건 파일」(<code>sp-launch-ui-screens.md</code> N6) · 극작 어휘 · 막(같은 문서 366행) · 무대 막 토큰 열림 900 · 닫힘 450 강조 가속(<code>sp-motion-vfx.md</code> 264–265행) — 열림 곡선은 같은 문서 118행 「처음엔 무겁고 끝은 부드럽게」를 따라 강조 감속 대신 (0.5, 0, 0.12, 1) · 동화책 오프닝의 깃펜 필기(<code>sp-visual-survey.md</code> 57행) · 리버스:1999 「딱딱한 종이 관성」(들린 블록) · 흰 자막 대비 비판 X5(자막에 옅은 그림자 + 금 · 먹 섞은 이름색).</p>'
              + '<p class="note">빛은 화면마다 하나 — ①④⑥ 왼쪽 위 창 · 스탠드(그림자 오른쪽 아래), ②③ 위 가운데 무대 조명(그림자 아래). 화자의 은은한 빛은 같은 빛의 웅덩이. 늘 움직이는 것은 먼지뿐이고 밝기는 바뀌지 않는다. 동작 줄이기면 먼지 · 막 · 깃펜이 멈추고 장 넘기기 · 저장은 끝 상태로 바로 바뀐다.</p>'
              + '<p class="note warn"><b>열린 질문</b> — 지금 앱의 장 넘기기는 액체 은 물결(9판 「쓸고 들어와 가득 덮고 밀려 올라감」)이다. ③의 「막이 걷힘」을 그 자리에 바꿔 넣을지, 물결은 그대로 두고 막은 장 머리에만 쓸지 정해 주세요.</p>'
              + SCRIPT},
]
