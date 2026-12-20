"""2판 정밀 시안 — 전환 · 순간 효과 「무대가 바뀌는 법」 (접두사 hx-).

휴대폰 안에서 눌러 재생하는 모음. 바닥은 지금 앱의 실제 효과(탐정 모션 시안 WebGL 원본 = 앱 core/effects AGSL의 원본):
  장 넘기기 물결 PageWave · 수은 막 MercuryVeil · 검은 태양 BlackSun · 밀랍 봉인 WaxSeal · 금 리본 GoldRibbonStage
  · 순간(저장 · 연결 · 새 단서 · 스플래시 「C」 · 사건 해결).
그 위에 실버 팰리스식 깊이 층 전환 여섯(CSS · JS 직접): 막이 걷힘 · 기억 금고로 들어가기 · 사고 공간 탈색 · 리볼버 실린더 · 노트 펼치기 · 보관 금빛 한 번.

조작 방식: 모든 칸은 진행값 p(0→1) 하나로 그린다. 재생 · 거꾸로 · 한 단계씩 · 동작 줄이기(150ms 페이드)가 같은 길을 쓴다.
지금 앱 효과는 LQ2(탐정 묶음)의 보기(view)에 진행값을 freeze로 넘겨 그 셰이더가 그대로 그리게 한다(공개 단추 data-lq2는 쓰지 않음 — 다른 칸과 얽히지 않게).
밀랍 봉인은 GLX.draw('seal', …)를 이 모듈이 직접 부른다(#se 하나뿐인 id를 쓰지 않음).
근거: research/sp-motion-vfx.md 1 · 5.3 · 6 · 7절, sp-ls-and-mind-palace.md(먼지가 덩어리로 엉김), sp-launch-ui-screens.md N6(목표 줄 완료),
      앱 저장소 core/effects/liquid/Transitions.kt · Moments.kt, app LiquidNav.kt, feature/home HiddenContent, feature/wiki Solved.kt.
"""
import json
import math
import random

from base import ic, phone, wide, star4, medal, use, astrolabe, rule, REG
from depth import layer, dust, cone, pool, lsflow, xp_button, lay_table
import dm

PREFIX = "hx-"
USES_DM = True

with dm.ctx() as _m:
    _TOK = dict(_m["gl"].TOK)

# ───────────────────────── CSS ─────────────────────────
CSS = r"""
.hx .scr{background:transparent}
.hx .ph{user-select:none;-webkit-user-select:none}
.hx-fill{position:absolute;inset:0}
.hx .lyr[style*="--z:5;"]{z-index:7}
.hx .lqt .lyr[style*="--z:5;"]{z-index:auto}
.hx .lyr,.hx .hx-3d,.hx .hx-fill{pointer-events:none}
.hx .ph [data-hxp],.hx .hx-cylw,.hx .hx-hold{pointer-events:auto;cursor:pointer}
.hx .ph .hx-scrim:not(.on){pointer-events:none}
.hx-felt{position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 108%,light-dark(rgba(70,60,40,.10),rgba(0,0,0,.45)),transparent 60%),var(--grain,none) 0 0/90px 90px,var(--grain,none) 40px 30px/140px 140px}
.hx-paper0{position:absolute;inset:0;background:var(--bg);background-image:var(--key),var(--fiber,none);background-size:100% 100%,240px 240px}
.hx-rose{position:absolute;left:50%;top:46%;width:430px;height:430px;margin:-215px 0 0 -215px;color:light-dark(#3a3a44,#d8d4c8);opacity:.07;pointer-events:none}
.hx-astro{position:absolute;left:50%;top:44%;width:240px;height:240px;margin:-120px 0 0 -120px;color:var(--mk);opacity:.14;pointer-events:none}
.hx-zl{position:absolute;left:8px;top:80px;width:1px;height:1px;pointer-events:none}

/* 위 막대 */
.hx-top{position:absolute;left:0;right:0;top:24px;height:46px;display:flex;align-items:center;gap:2px;padding:0 6px;z-index:6;color:var(--ink)}
.hx-top .t{flex:1;min-width:0;font:400 18px/1.05 var(--fd);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-left:2px}
.hx-top .t small{display:block;font:500 9px/1.2 var(--fs);color:var(--ink2);letter-spacing:.04em;margin-bottom:2px}
.hx-top .ib{width:36px;height:36px;display:grid;place-items:center;flex:none;border-radius:50%;cursor:pointer}
.hx-top .ib.on{color:var(--ac)}

/* 원고 블록 */
.hx-col{position:absolute;left:14px;right:14px;display:flex;flex-direction:column;gap:9px}
.hx-chh{position:absolute;left:18px;right:18px;top:78px}
.hx-chh .k{font:500 9.5px/1 var(--fs);letter-spacing:.14em;color:var(--mk)}
.hx-chh h4{font:400 23px/1.15 var(--fd);margin:5px 0 7px;font-weight:400}
.hx-scn2{background:var(--ink);color:var(--bg);padding:8px 11px;font:400 11px/1.55 var(--fsr);border-radius:1px;box-shadow:var(--e1)}
.hx-say{display:flex;gap:8px;align-items:flex-start}
.hx-say .who{display:block;font:600 9.5px/1 var(--fs);color:var(--ink2);margin:1px 0 3px}
.hx-say p{background-color:var(--pp);color:var(--ppi);padding:7px 10px;border-radius:3px 12px 12px 12px;font:400 11.5px/1.5 var(--fsr);box-shadow:var(--e1);
  background-image:linear-gradient(158deg,var(--hi),transparent 42%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px}
.hx-av{flex:none;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font:600 11px/1 var(--fsr);color:#fff;background:var(--c,#555);
  box-shadow:0 0 0 1.5px var(--bg),0 0 0 2.2px color-mix(in srgb,var(--mk) 60%,transparent),1px 2px 3px var(--shc)}
.hx-av.sm{width:22px;height:22px;font-size:10px}
.hx-dir{border:1px dashed color-mix(in srgb,var(--ink) 32%,transparent);border-radius:9px;padding:6px 10px;font:400 10.5px/1.5 var(--fs);color:var(--ink2)}
.hx-in{position:absolute;left:10px;right:10px;bottom:12px;display:flex;flex-direction:column;gap:6px}
.hx-in .md{display:flex;gap:4px;font:500 9.5px/1 var(--fs)}
.hx-in .md span{padding:4px 9px;border-radius:9px;color:var(--ink2)}
.hx-in .md span.on{background:var(--ink);color:var(--bg)}
.hx-in .row{display:flex;align-items:center;gap:7px;height:38px;padding:0 6px 0 7px;border-radius:19px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--hl),var(--e0)}
.hx-in .fld{flex:1;font:400 11px/1 var(--fs);color:var(--ink2)}
.hx-in .snd{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--ink);color:var(--bg)}

/* 개요 · 목록 */
.hx-ov{position:absolute;left:16px;right:16px;top:76px}
.hx-ov .k{font:500 9.5px/1 var(--fs);letter-spacing:.14em;color:var(--mk)}
.hx-ov h4{font:400 25px/1.12 var(--fd);margin:6px 0 4px;font-weight:400}
.hx-ov p{font:400 11px/1.5 var(--fsr);color:var(--ink2)}
.hx-cont{position:relative;margin-top:12px;padding:10px 12px;border-radius:4px;display:flex;align-items:center;gap:10px}
.hx-cont .tx{flex:1;min-width:0}.hx-cont .tx small{display:block;font:500 9px/1.2 var(--fs);color:color-mix(in srgb,var(--ppi) 60%,transparent);letter-spacing:.06em}
.hx-cont .tx b{display:block;font:600 12.5px/1.3 var(--fsr);color:var(--ppi);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hx-cont .go{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:var(--ink);color:var(--bg);flex:none}
.hx-srch{display:flex;align-items:center;gap:7px;height:32px;margin-top:12px;padding:0 10px;border-radius:16px;font-size:10.5px;color:var(--ink2);box-shadow:inset 0 0 0 1px var(--ln)}
.hx-rows{margin-top:10px;display:flex;flex-direction:column}
.hx-rows .r{display:flex;align-items:center;gap:9px;height:33px;border-bottom:1px solid var(--hl);font-size:11.5px}
.hx-rows .r b{font-weight:500;flex:none;width:44px}.hx-rows .r span{flex:1;min-width:0;color:var(--ink2);font-size:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hx-rows .r em{font:400 12px/1 var(--fl);font-style:normal;color:var(--mk)}
.hx-fab{position:absolute;right:14px;bottom:16px;width:46px;height:46px;border-radius:15px;display:grid;place-items:center;background:var(--pr);color:var(--onpr);box-shadow:var(--e2)}

/* 지금 앱 효과 그릇(LQ2) */
.hx .lqt{position:absolute;inset:0;z-index:2}
.hx .lqt .pin{position:absolute}
.hx .trL{background:var(--bg);overflow:hidden}
.hx .lqt.hx-off{visibility:hidden}
.hx .lqm6{position:absolute}
.hx .lqm6 .lqo{z-index:4}
.hx-k4{position:absolute;inset:0;pointer-events:none}

/* ① 장 넘기기 · 수은 막 — 따로 없음 */

/* ② 기밀 서고 · 밀랍 봉인 */
.hx-lock{position:absolute;left:0;right:0;top:96px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 28px}
.hx-sealw{position:relative;width:156px;height:156px;border-radius:50%;background:var(--bg)}
.hx-sealw canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .25s}
.hx-sealw canvas.on{opacity:1}
.hx-sealw .fb{position:absolute;inset:26px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#b8404f,#6d1520 70%);box-shadow:2px 5px 8px rgba(0,0,0,.35);transition:opacity .25s}
.hx-sealw canvas.on+.fb{opacity:0}
.hx-lock b{font:400 19px/1.2 var(--fd);margin-top:14px}
.hx-lock p{font:400 10.5px/1.55 var(--fs);color:var(--ink2);margin-top:6px}
.hx-lock .btn{margin-top:16px;cursor:pointer}
.hx-vl{position:absolute;left:14px;right:14px;top:80px;display:flex;flex-direction:column;gap:10px}
.hx-vl .nt{font:400 10px/1.4 var(--fs);color:var(--ink2);display:flex;gap:6px;align-items:center}
.hx-pj{position:relative;display:flex;gap:11px;padding:9px;border-radius:4px}
.hx-pj .cv{width:54px;height:72px;flex:none;border-radius:2px;position:relative;overflow:hidden;box-shadow:var(--e1)}
.hx-pj .tx{flex:1;min-width:0;padding-top:2px}
.hx-pj .tx small{display:block;font:500 9px/1.2 var(--fs);letter-spacing:.06em;color:color-mix(in srgb,var(--ppi) 60%,transparent)}
.hx-pj .tx b{display:block;font:400 15px/1.2 var(--fd);color:var(--ppi);margin:3px 0 4px}
.hx-pj .tx span{display:block;font:400 10px/1.4 var(--fs);color:color-mix(in srgb,var(--ppi) 70%,transparent)}
.hx-cov{position:absolute;inset:0;background:radial-gradient(90% 70% at 40% 30%,var(--c1,#3a3f5c),var(--c2,#14162a))}
.hx-cov::after{content:"";position:absolute;inset:5px;border:1px solid color-mix(in srgb,var(--mk) 70%,transparent)}
.hx-cov i{position:absolute;left:50%;top:50%;translate:-50% -50%;color:color-mix(in srgb,var(--mk) 80%,#fff)}

/* ③ 순간 넷 */
.hx-strip{position:absolute;left:12px;right:12px;padding:10px 12px}
.hx-strip .meta{display:block;font:500 9px/1 var(--fs);letter-spacing:.08em;color:color-mix(in srgb,var(--ppi) 55%,transparent)}
.hx-strip .ttl{display:block;font:400 18px/1.15 var(--fd);color:var(--ppi);margin-top:7px}
.hx-mline{display:block;width:72%;height:1px;background:var(--mk);margin-top:10px}
.lqon .hx-mline{background:transparent}
.hx-mst{position:absolute;font:600 10.5px/1 var(--fs);color:var(--lk);opacity:0;transition:opacity .2s;white-space:nowrap}
.done .hx-mst,.hx-nogl .hx-mst{opacity:1}
.hx-nc{position:absolute;width:78px;padding:5px 5px 4px;background:light-dark(#FDFCF8,#E9E6DE);color:#26262b;box-shadow:var(--e1);border-radius:1px}
.hx-nc .im{display:block;height:46px;background:radial-gradient(90% 70% at 40% 30%,#4a4a52,#1e1e23);position:relative;overflow:hidden}
.hx-nc .im svg{position:absolute;left:50%;top:58%;translate:-50% -50%;color:#8f8d86}
.hx-nc small{display:block;font:500 8.5px/1.3 var(--fs);margin-top:3px;white-space:nowrap}
.hx-mrow{display:flex;align-items:center;gap:8px;height:30px;border-bottom:1px solid color-mix(in srgb,var(--ppi) 12%,transparent);font:400 11px/1 var(--fsr);color:var(--ppi)}
.hx-mrow.dim{color:color-mix(in srgb,var(--ppi) 50%,transparent)}
.hx-mrow .bd{display:inline-block;width:11px;height:11px;border-radius:50%;flex:none}
.done .hx-mrow .bd{background:var(--mk)}.lqon.done .hx-mrow .bd{background:transparent}
.hx-mrow .hx-mst{position:static;margin-left:auto}
.hx-spl{position:absolute;inset:0;z-index:12;background:#0b0b0e;opacity:0;pointer-events:none}
.hx-spl .lqo{z-index:2}
.hx-spl .wm{position:absolute;left:0;right:0;bottom:46px;text-align:center;font:500 9px/1 var(--fs);letter-spacing:.3em;color:#8d8d97}

/* ④ 사건 해결 */
.hx-doc{position:absolute;left:16px;right:16px;top:74px}
.hx-doc .k{font:500 9.5px/1 var(--fs);letter-spacing:.14em;color:var(--mk)}
.hx-doc h4{font:400 26px/1.1 var(--fd);margin:6px 0 3px;font-weight:400}
.hx-doc .when{font:400 10px/1.4 var(--fs);color:var(--ink2)}
.hx-doc .done{display:inline-flex;align-items:center;gap:5px;margin-top:6px;font:600 9.5px/1 var(--fs);color:var(--mk);letter-spacing:.06em;opacity:0}
.hx-ibx{margin-top:12px;padding:8px 11px;border-radius:3px;display:grid;grid-template-columns:58px 1fr;gap:5px 8px;font-size:10.5px}
.hx-ibx dt{color:color-mix(in srgb,var(--ppi) 55%,transparent);font-size:9.5px}.hx-ibx dd{color:var(--ppi);font-family:var(--fsr)}
.hx-doc .bodyp{font:400 11px/1.65 var(--fsr);margin-top:12px}
.hx-band{position:absolute;left:0;right:0;top:214px;height:174px;z-index:9;opacity:0;pointer-events:none;background:#111}
.hx-band .st6{position:absolute;inset:0}
.hx-band .st6 canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .2s}
.hx-band .st6.lqon canvas{opacity:1}
.hx-band .st6 .fbr{position:absolute;inset:0;display:grid;place-items:center}
.hx-band .st6.lqon .fbr{opacity:0}
.hx-band .lqm6{inset:0}
.hx-band .lqm6 i{position:absolute;top:50%;height:2px;margin-top:-1px;width:6%}
.hx-snk{position:absolute;left:14px;right:14px;bottom:16px;z-index:10;display:flex;align-items:center;gap:8px;padding:10px 14px;border-radius:10px;
  background:var(--ink);color:var(--bg);font:400 11px/1.3 var(--fs);box-shadow:var(--e2);opacity:0;pointer-events:none}
.hx-snk b{margin-left:auto;font-weight:600;color:color-mix(in srgb,var(--mk) 70%,var(--bg))}

/* ⑤ 막이 걷힘 */
.hx-curt{position:absolute;inset:0;z-index:10;pointer-events:none;overflow:hidden}
.hx-cp{position:absolute;top:0;bottom:0;width:51%;transform:translateX(-102%)}
.hx-cp.l{left:0;transform-origin:0 50%}.hx-cp.r{right:0;transform-origin:100% 50%;transform:translateX(102%)}
.hx-cp .vel{position:absolute;inset:0;background-color:#16141b;
  background-image:linear-gradient(180deg,rgba(255,236,200,.10),transparent 30%,rgba(0,0,0,.35)),
   repeating-linear-gradient(90deg,rgba(0,0,0,.55) 0,rgba(0,0,0,.15) 5px,rgba(255,240,215,.10) 9px,rgba(255,240,215,.03) 12px,rgba(0,0,0,.35) 17px,rgba(0,0,0,.55) 19px),
   var(--grain,none);background-size:100% 100%,100% 100%,90px 90px}
.hx-cp.r .vel{transform:scaleX(-1)}
.hx-cp .hem{position:absolute;left:0;right:0;bottom:0;height:16px;
  background:linear-gradient(#b39a6b,#b39a6b) 0 2px/100% 1px no-repeat,repeating-linear-gradient(90deg,color-mix(in srgb,#c9ae74 85%,transparent) 0 1px,transparent 1px 4px) 0 4px/100% 9px no-repeat}
.hx-cp.l{box-shadow:6px 0 18px -6px rgba(0,0,0,.6)}.hx-cp.r{box-shadow:-6px 0 18px -6px rgba(0,0,0,.6)}
.hx-val{position:absolute;left:0;right:0;top:0;height:64px;transform:translateY(-104%);z-index:2;background-color:#121016;
  background-image:linear-gradient(180deg,rgba(255,236,200,.08),transparent 60%),repeating-linear-gradient(90deg,rgba(0,0,0,.4) 0 6px,rgba(255,240,215,.06) 10px,rgba(0,0,0,.4) 16px),var(--grain,none);
  background-size:100% 100%,100% 100%,90px 90px;box-shadow:0 6px 14px -6px rgba(0,0,0,.7)}
.hx-val::after{content:"";position:absolute;left:0;right:0;bottom:-7px;height:9px;
  background:radial-gradient(circle at 50% 0,#b39a6b 0 3px,transparent 3.5px) 0 0/16px 9px repeat-x}
.hx-val .gl{position:absolute;left:10px;right:10px;bottom:6px;height:4px;border-top:1px solid #b39a6b;border-bottom:.5px solid #b39a6b;opacity:.9}
.hx-ttl{position:absolute;left:0;right:0;top:36px;text-align:center;opacity:0;color:#e9dcc0}
.hx-ttl b{display:block;font:400 15px/1 var(--fd);letter-spacing:.06em}
.hx-ttl span{display:inline-flex;align-items:center;gap:6px;margin-top:2px;font:500 8px/1 var(--fs);letter-spacing:.25em;color:#b39a6b}
.hx-shelf{position:absolute;left:14px;right:14px;top:210px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.hx-shelf .bk{display:flex;flex-direction:column;gap:5px}
.hx-shelf .cv{position:relative;aspect-ratio:3/4;border-radius:2px;overflow:hidden;box-shadow:var(--e1)}
.hx-shelf .nm{font:400 10px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hx-shelf .bk.on .cv{box-shadow:var(--e2),0 0 0 2px var(--bg),0 0 0 3px var(--ac)}
.hx-tabs{position:absolute;left:14px;right:14px;top:172px;display:flex;gap:16px;font-size:11.5px;border-bottom:1px solid var(--hl)}
.hx-tabs span{padding:0 0 7px;color:var(--ink2)}.hx-tabs span.on{color:var(--ink);box-shadow:inset 0 -2px 0 var(--ac)}
.hx-tie{position:absolute;top:58%;width:10px;height:10px;border-radius:50%;background:#b39a6b;box-shadow:0 0 0 1px #6a5631,2px 3px 4px rgba(0,0,0,.5);opacity:0}

/* ⑥ 기억 금고 */
.hx-tiles{position:absolute;inset:0;visibility:hidden;pointer-events:none}
.hx-tile{position:absolute;inset:0;backface-visibility:hidden}
.hx-tile>.sc{position:absolute;inset:0}
.hx-sp{position:absolute;width:3px;height:3px;margin:-1.5px;border-radius:50%;background:#e8ecff;box-shadow:0 0 5px rgba(220,226,255,.8);opacity:0;pointer-events:none}
.hx-res{position:absolute;left:12px;right:12px;top:110px;display:flex;flex-direction:column;gap:7px}
.hx-res .q{display:flex;align-items:center;gap:8px;height:34px;padding:0 12px;border-radius:17px;font-size:11.5px;box-shadow:inset 0 0 0 1px var(--ln)}
.hx-res .q b{font-weight:500}.hx-res .q i{margin-left:auto;font:normal 400 9.5px/1 var(--fs);color:var(--ink2)}
.hx-hit{position:relative;padding:8px 11px 9px;border-radius:3px}
.hx-hit small{display:block;font:500 8.5px/1 var(--fs);letter-spacing:.1em;color:color-mix(in srgb,var(--ppi) 55%,transparent)}
.hx-hit b{display:block;font:600 13px/1.25 var(--fsr);color:var(--ppi);margin-top:4px}
.hx-hit span{display:block;font:400 10px/1.4 var(--fs);color:color-mix(in srgb,var(--ppi) 70%,transparent);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hx-hit mark{background:none;color:var(--lk);font-weight:600}
.hx-hit.on{box-shadow:var(--e2),0 0 0 1.5px var(--ac)}
.hx-wk{position:absolute;left:16px;right:16px;top:76px}
.hx-wk .k{font:500 9.5px/1 var(--fs);letter-spacing:.14em;color:var(--mk)}
.hx-wk h4{font:400 27px/1.1 var(--fd);margin:6px 0 3px;font-weight:400}
.hx-wk .one{font:400 11px/1.5 var(--fsr);color:var(--ink2)}
.hx-wk .por{float:right;width:70px;height:86px;margin:0 0 6px 10px;border-radius:35px 35px 3px 3px;position:relative;overflow:hidden;
  background:radial-gradient(60% 50% at 50% 55%,#d9dbe6,#7d8090 55%,#2a2b33);box-shadow:var(--e1)}
.hx-wk p{font:400 11px/1.65 var(--fsr);margin-top:8px}
.hx-chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px}.hx-chips span{font-size:9.5px;padding:3px 8px;border-radius:10px;border:1px solid var(--ln)}

/* ⑦ 사고 공간 */
.hx-mc{position:absolute;inset:0}
.hx-ml{position:absolute;inset:0;z-index:3;clip-path:circle(0 at 50% 50%);background:light-dark(#F6F4F9,#17151C);pointer-events:none}
.hx-ml svg{position:absolute;inset:0}
.hx-ring{position:absolute;width:54px;height:54px;margin:-27px;z-index:7;pointer-events:none;opacity:0}
.hx-pdot{position:absolute;width:9px;height:9px;margin:-4.5px;border-radius:50%;background:var(--ac);z-index:8;opacity:0;
  box-shadow:0 0 0 3px color-mix(in srgb,var(--ac) 22%,transparent),0 0 10px color-mix(in srgb,var(--ac) 55%,transparent)}
.hx-blind{position:absolute;inset:-10% -30%;pointer-events:none;rotate:-24deg;mix-blend-mode:soft-light;filter:blur(5px);
  background:repeating-linear-gradient(0deg,light-dark(rgba(255,248,226,.95),rgba(255,248,226,.22)) 0 15px,transparent 15px 29px);mask:linear-gradient(100deg,transparent 18%,#000 40%,#000 62%,transparent 86%)}
.hx-bc{position:absolute}
.hx-bc .k{font-size:8.5px;letter-spacing:.06em;color:color-mix(in srgb,var(--ppi) 55%,transparent);margin-bottom:1px}
.hx-bc b{display:block;font:600 12px/1.25 var(--fsr);color:var(--ppi)}
.hx-bc small{display:block;font-size:9.5px;line-height:1.35;color:color-mix(in srgb,var(--ppi) 70%,transparent);margin-top:2px}
.hx-bc .ppr{position:relative;padding:8px 10px 9px}
.hx-bc .photo .img svg{position:absolute;left:50%;top:56%;translate:-50% -50%;color:#8f8d86}
.hx-bc .photo .img{background:radial-gradient(90% 70% at 40% 30%,#4a4a52,#1e1e23)}
.hx-hold{cursor:pointer}

/* ⑧ 실린더 */
.hx-cylw{position:absolute;left:50%;top:84px;width:150px;height:150px;margin-left:-75px;z-index:2;touch-action:none;cursor:grab}
.hx-cylw.drag{cursor:grabbing}
.hx-cyl{position:absolute;inset:0;border-radius:50%;
  background:radial-gradient(circle at 50% 50%,transparent 0 13px,#2b2c31 13.5px 15px,transparent 15.5px),
   repeating-conic-gradient(from 0deg,rgba(255,255,255,.035) 0 1deg,rgba(0,0,0,.04) 1deg 2deg),
   radial-gradient(circle at 36% 30%,#6b6e78,#3a3c44 55%,#23242a);
  box-shadow:0 0 0 1px #15161a,0 0 0 3px #4a4c55,0 0 0 3.5px #15161a,inset 0 2px 3px rgba(255,255,255,.12),inset 0 -6px 14px rgba(0,0,0,.55),4px 12px 18px -4px rgba(0,0,0,.5)}
.hx-cyl .chm{position:absolute;width:38px;height:38px;margin:-19px;border-radius:50%;display:grid;place-items:center;
  background:radial-gradient(circle at 55% 60%,#0d0d10 0 52%,#1b1c21 60%,#30323a 74%,#4d505a 100%);
  box-shadow:inset 1px 2px 3px rgba(0,0,0,.8),0 .5px 0 rgba(255,255,255,.12)}
.hx-cyl .chm b{font:500 13px/1 var(--fl);color:#c9b48a;letter-spacing:.02em}
.hx-cyl .chm.nw b{font:400 15px/1 var(--fs);color:#8f8f99}
.hx-cyl .flute{position:absolute;width:8px;height:26px;margin:-13px -4px;border-radius:4px;background:linear-gradient(90deg,rgba(0,0,0,.45),rgba(255,255,255,.08));opacity:.8}
.hx-ham{position:absolute;left:50%;top:76px;width:22px;height:16px;margin-left:-11px;z-index:3;
  background:linear-gradient(#5a5d66,#2b2c31);clip-path:polygon(0 0,100% 0,62% 100%,38% 100%);filter:drop-shadow(0 1px 1px rgba(0,0,0,.5))}
.hx-ham::after{content:"";position:absolute;left:50%;bottom:1px;width:2px;height:5px;margin-left:-1px;background:#c9b48a}
.hx-cylpl{position:absolute;left:50%;top:246px;margin-left:-70px;width:140px;text-align:center;z-index:3;padding:4px 0 5px;--er:3px;
  background:color-mix(in srgb,var(--bg) 70%,var(--sf));font:500 9.5px/1 var(--fs);color:var(--ink2)}
.hx-cylpl b{display:block;font:400 14px/1.1 var(--fd);color:var(--ink);margin-top:3px}
.hx-pg{position:absolute;left:14px;right:14px;top:292px;display:flex;flex-direction:column;gap:8px}
.hx-gui{position:absolute;left:50%;top:159px;width:250px;height:250px;margin:-125px 0 0 -125px;color:var(--mk);opacity:.22;pointer-events:none}

/* ⑨ 노트 */
.hx-scrim{position:absolute;inset:0;z-index:8;background:rgba(10,8,6,.42);opacity:0;pointer-events:none}
.hx-scrim.on{pointer-events:auto;cursor:pointer}
.hx-nbw{position:absolute;left:0;top:0;bottom:0;width:248px;z-index:9;pointer-events:none}
.hx-nb{position:absolute;inset:0;transform-origin:0 50%;transform:perspective(900px) rotateY(-118deg);transform-style:preserve-3d}
.hx-nbf,.hx-nbb{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.hx-nbf{background-color:var(--pp);color:var(--ppi);padding:34px 14px 14px;border-radius:0 6px 6px 0;
  background-image:linear-gradient(90deg,rgba(0,0,0,.10),transparent 9%),linear-gradient(158deg,var(--hi),transparent 42%,var(--lo)),var(--fiber,none);background-size:100% 100%,100% 100%,240px 240px;
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ppi) 8%,transparent)}
.hx-nbf .sh{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none;border-radius:inherit}
.hx-nbb{transform:rotateY(180deg);border-radius:6px 0 0 6px;background-color:#1d1a1f;
  background-image:radial-gradient(120% 80% at 30% 10%,rgba(255,240,220,.08),transparent 60%),var(--grain,none);background-size:100% 100%,90px 90px}
.hx-nbb::before{content:"";position:absolute;inset:12px;border:1px solid #9c8762;box-shadow:inset 0 0 0 3px #1d1a1f,inset 0 0 0 3.5px #9c8762}
.hx-nbb i{position:absolute;left:50%;top:50%;translate:-50% -50%;color:#9c8762}
.hx-nbsh{position:absolute;left:0;top:0;bottom:0;width:248px;z-index:8;pointer-events:none;transform-origin:0 50%;opacity:0;
  background:linear-gradient(90deg,rgba(0,0,0,.55),rgba(0,0,0,.25) 70%,transparent);filter:blur(8px)}
.hx-nbr{opacity:1}
.hx-nbf .pt{font:400 19px/1.15 var(--fd)}
.hx-nbf .pk{font:500 9px/1 var(--fs);letter-spacing:.14em;color:var(--mk)}
.hx-nbf .b3{display:flex;gap:6px;margin-top:10px}.hx-nbf .b3 span{flex:1;height:28px;border-radius:14px;display:grid;place-items:center;font-size:9.5px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ppi) 20%,transparent)}
.hx-nbf .sr{display:flex;align-items:center;gap:6px;height:30px;margin-top:9px;padding:0 10px;border-radius:15px;background:color-mix(in srgb,var(--ppi) 6%,transparent);font-size:10px;color:color-mix(in srgb,var(--ppi) 55%,transparent)}
.hx-nbf .dst{margin-top:10px;display:flex;flex-direction:column}
.hx-nbf .dst span{display:flex;align-items:center;gap:9px;height:31px;font-size:11.5px;padding:0 6px;border-radius:8px}
.hx-nbf .dst span.on{background:color-mix(in srgb,var(--ac) 12%,transparent);color:var(--ac);font-weight:500}
.hx-nbf .chs{margin-top:6px;padding-top:8px;border-top:1px solid color-mix(in srgb,var(--ppi) 12%,transparent);font:400 10.5px/1 var(--fsr);display:flex;flex-direction:column;gap:9px;color:color-mix(in srgb,var(--ppi) 80%,transparent)}
.hx-nbf .chs i{font-style:normal;font:400 10px/1 var(--fl);color:var(--mk);display:inline-block;width:22px}
.hx-nbf .foot{position:absolute;left:14px;right:14px;bottom:14px;display:flex;align-items:center;gap:8px;font-size:10.5px;color:color-mix(in srgb,var(--ppi) 70%,transparent)}
.hx-ribbon{position:absolute;right:26px;top:-2px;width:9px;height:64px;background:#8E2A35;clip-path:polygon(0 0,100% 0,100% 100%,50% 86%,0 100%);box-shadow:1px 2px 2px rgba(0,0,0,.3)}

/* ⑩ 보관 금빛 */
.hx-al{position:absolute;left:12px;right:12px;top:118px}
.hx-arow{position:relative;margin-bottom:9px;padding:10px 12px 10px 12px;border-radius:3px;display:flex;align-items:center;gap:11px;overflow:hidden;cursor:pointer}
.hx-arow .no{font:400 22px/1 var(--fl);color:var(--mk);width:22px;text-align:center;flex:none}
.hx-arow .tx{flex:1;min-width:0}.hx-arow .tx b{display:block;font:600 12.5px/1.25 var(--fsr);color:var(--ppi)}
.hx-arow .tx span{display:block;font:400 9.5px/1.3 var(--fs);color:color-mix(in srgb,var(--ppi) 60%,transparent);margin-top:2px}
.hx-arow .ar{flex:none;color:color-mix(in srgb,var(--ppi) 50%,transparent)}
.hx-sw{position:absolute;left:0;right:0;bottom:0;top:0;pointer-events:none;overflow:hidden}
.hx-sw i{position:absolute;top:0;bottom:0;left:0;width:90px;transform:translateX(-120px);opacity:0;
  background:linear-gradient(100deg,transparent 8%,rgba(196,160,88,.24) 34%,rgba(206,172,100,.62) 50%,rgba(196,160,88,.24) 66%,transparent 92%)}
.hx-sw b{position:absolute;bottom:0;left:0;height:2px;box-shadow:0 0 5px rgba(201,166,90,.7);width:70px;transform:translateX(-90px);opacity:0;background:linear-gradient(90deg,transparent,#b8924a 60%,#e2c88a)}
.hx-r1>.no,.hx-r1>.tx,.hx-r1>.ar{filter:grayscale(var(--g,0));opacity:calc(1 - var(--g,0) * .45)}
.hx-ck{position:absolute;right:12px;top:50%;margin-top:-8px;opacity:0;transform:scale(.3)}
.hx-ash{position:absolute;inset:0;border-radius:inherit;box-shadow:var(--e1);pointer-events:none}
.hx-arch{display:flex;align-items:center;gap:9px;height:38px;margin-top:4px;padding:0 12px;font-size:11px;color:var(--ink2);border-top:1px solid var(--hl)}
.hx-cnt{display:inline-block;position:relative;height:14px;overflow:hidden;vertical-align:-2px;margin-left:auto;font:400 13px/14px var(--fl);color:var(--mk)}
.hx-cnt span{display:block}
.hx-cnt .w{display:flex;flex-direction:column}

/* 캡션 조작 · 진행 막대 · 단계 표 */
.pf.hx>figcaption{width:300px}
.pf.wide.hx>figcaption{width:auto;max-width:640px}
.hx-ctl{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px}
.hx-ctl button{font:inherit;font-size:11px;padding:3px 10px;border-radius:11px;border:1px solid var(--ln);background:none;color:var(--ink);cursor:pointer}
.hx-ctl button.main{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.hx-ctl button[aria-pressed=true]{box-shadow:inset 0 0 0 1px var(--ac);color:var(--ac)}
.hx-ctl button.main[aria-pressed=true]{color:var(--bg)}
.hx-ctl .sep{width:100%;height:0}
.hx-tl{position:relative;display:flex;height:16px;margin-top:9px;border-radius:2px;overflow:hidden;background:var(--sf2)}
.hx-tl span{position:relative;min-width:0;border-right:1px solid var(--bg);display:flex;align-items:center;padding:0 3px;font:500 8.5px/1 var(--fs);color:var(--ink2);white-space:nowrap;overflow:hidden}
.hx-tl span:nth-child(odd){background:color-mix(in srgb,var(--mk) 14%,transparent)}
.hx-tl .pp{position:absolute;top:0;bottom:0;left:0;width:2px;margin-left:-1px;background:var(--ac);pointer-events:none}
.hx-tll{min-height:15px;margin-top:3px;font:500 10.5px/1.35 var(--fs);color:var(--ac)}
table.hx-st{border-collapse:collapse;width:100%;margin-top:4px;font-size:10.5px}
table.hx-st td{border-top:1px solid var(--hl);padding:3px 4px;vertical-align:top;color:var(--ink2)}
table.hx-st td:first-child{color:var(--ink);width:46%}
table.hx-st td.ms{font-family:var(--fl);font-size:11.5px;color:var(--ink);white-space:nowrap;width:62px}
.hx-meta{display:flex;flex-wrap:wrap;gap:4px;align-items:center;margin-top:7px;font-size:10.5px;color:var(--ink2)}
.hx-k{display:inline-block;font-style:normal;font-size:10px;padding:1px 7px;border-radius:8px;border:1px solid var(--ln);color:var(--ink)}
.hx-k.now{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.hx-k.new{border-color:var(--ac);color:var(--ac)}
.hx-k.c{font-family:var(--fl);font-weight:600}
.hx-cmp{margin-top:5px;font-size:10px;line-height:1.45;color:var(--ink2)}
.hx-cmp code{font-size:9.5px;color:var(--ink)}

/* 층 펼쳐 보기 — 3D가 이어지도록 */
.ph.xp .hx-3d{transform-style:preserve-3d}
.ph.xp .hx-3d.trL,.ph.xp .hx-3d.lqt{overflow:visible}
.ph.xp .hx-3d.hx-atB>.trA{visibility:hidden}
.ph.xp .hx-3d.lqt:not(.hx-atB)>.trB{visibility:hidden}

/* 표 */
table.hx-all{border-collapse:collapse;font-size:12px;margin-top:10px;width:100%}
table.hx-all td,table.hx-all th{border-top:1px solid var(--hl);padding:5px 7px;text-align:left;vertical-align:top}
table.hx-all th{font-size:11px;color:var(--ink2);font-weight:600}
table.hx-all td:nth-child(3){white-space:nowrap;font-family:var(--fl)}
table.hx-all code{font-size:11px}
"""


# ───────────────────────── 공통 조각 ─────────────────────────
def top(title, left="menu", right=(), small="", cls=""):
    r = "".join(f'<span class="ib {c}"{a}>{ic(n, 19)}</span>' for n, c, a in right)
    sm = f"<small>{small}</small>" if small else ""
    return (f'<div class="hx-top {cls}"><span class="ib">{ic(left, 20)}</span><span class="t">{sm}{title}</span>{r}</div>')


def av(ch, c):
    return f'<i class="hx-av" style="--c:{c}">{ch}</i>'


AVC = {"리안": "#3E4C9A", "에드먼드": "#5c5246", "마거릿": "#7a4256"}


def say(who, text):
    return f'<div class="hx-say">{av(who[0], AVC[who])}<div style="flex:1;min-width:0"><span class="who">{who}</span><p>{text}</p></div></div>'


def scene(text):
    return f'<div class="hx-scn2">{text}</div>'


def direc(text):
    return f'<div class="hx-dir">{text}</div>'


def inbar(who="리안"):
    return (f'<div class="hx-in"><div class="md"><span class="on">대사</span><span>지침</span><span>장면</span></div>'
            f'<div class="row">{av(who[0], AVC[who]).replace("hx-av", "hx-av sm")}<span class="fld">{who}(으)로 말하기…</span><span class="snd">{ic("send", 14)}</span></div></div>')


def zlab(z, label, top_px=80):
    """빈 이름표 — 캔버스처럼 ::before를 못 붙이는 층에 펼쳐 볼 때 이름만 띄움."""
    return f'<i class="hx-zl" data-z style="--z:{z};top:{top_px}px" data-zl="{label}"></i>'


def chapter_layers(no, title, blocks, warm=True, top_y=150):
    """원고 한 장 — z0 종이 · z1 장 머리 장식 · z2 스탠드 빛 · z3 블록 · z5 조작."""
    cc = "rgba(255,226,180,.11)" if warm else "rgba(230,232,255,.12)"
    deco = (f'<div class="hx-rose slow" style="top:30%">{use("sy-rose", 430, 430)}</div>')
    head = (f'<div class="hx-chh"><div class="k">제{no}장</div><h4>{title}</h4>{rule("end")}</div>')
    col = f'<div class="hx-col" style="top:{top_y}px">{"".join(blocks)}</div>'
    return (layer('<div class="hx-paper0"></div>', 0, "z0 원고 종이 + 결")
            + layer(deco, 1, "z1 장미창(180초)")
            + layer(cone("22%", "150%", "95%", "22deg", cc) + dust(20, .28, .7, "255,236,205"), 2, "z2 스탠드 빛 + 먼지")
            + layer(head + col, 3, "z3 장 머리 · 블록(종이)")
            + layer(top(f"은빛 궁전의 밤", "menu", [("more", "", "")], small="원고") + inbar(), 5, "z5 조작 · 위 막대 · 입력란"))


CH2 = [scene("왕궁 연회장. 아침 햇빛이 식탁보 위로 비스듬히 든다."),
       say("리안", "열두 벌 가운데 넷이라… 자물쇠는 멀쩡하군."),
       direc("에드먼드가 눈을 피한다."),
       say("에드먼드", "제가 마지막으로 센 것은 자정이었습니다.")]
CH3 = [scene("동쪽 회랑. 촛대 하나가 꺼져 있다."),
       say("마거릿", "어젯밤 이 복도에서 은빛이 번쩍였어요."),
       direc("리안이 바닥의 얼룩을 살핀다."),
       say("리안", "실버리움… 굳기 전의 은이다.")]


def overview_layers():
    deco = f'<div class="hx-astro slow r">{astrolabe(240, hand=False)}</div>'
    rows = [("원고", "4장 · 제2장 연회 다음 날", "4"), ("인물", "리안 · 에드먼드 그레이 · 마거릿", "6"), ("장소", "동쪽 회랑 · 왕궁 연회장", "5"),
            ("용어", "실버리움", "3"), ("세력", "왕립 감찰원", "2"), ("사건", "은 식기 도난", "1")]
    rh = "".join(f'<div class="r"><b>{a}</b><span>{b}</span><em>{c}</em></div>' for a, b, c in rows)
    body = (f'<div class="hx-ov"><div class="k">에일라 왕국 · 프로젝트</div><h4>은빛 궁전의 밤</h4><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p>'
            f'<div class="hx-cont ppr e1" style="position:relative"><div class="tx"><small>이어 쓰기</small><b>제2장 · 연회 다음 날</b></div><span class="go">{ic("pen", 14)}</span></div>'
            f'<div class="hx-srch">{ic("search", 13)}이름 · 본문 찾기</div><div class="hx-rows">{rh}</div></div>')
    return (layer('<div class="hx-paper0"></div>', 0, "z0 바탕 + 결")
            + layer(deco, 1, "z1 천문 고리(240초)")
            + layer(cone("26%", "140%", "90%", "20deg", "rgba(255,226,180,.10)") + dust(18, .3, .7, "255,236,205"), 2, "z2 빛 + 먼지")
            + layer(body, 3, "z3 이어 쓰기 카드 · 분류 목록")
            + layer(top("개요", "menu", [("search", "", ""), ("more", "", "")], small="은빛 궁전의 밤") + f'<span class="hx-fab">{ic("plus", 20)}</span>', 5, "z5 조작"))


def caption(data, buttons, kind, cost, rmtext, compose, extra=""):
    """조작 단추 · 진행 막대 · 단계 표 · 등급 · Compose 한 줄."""
    tr = data["tracks"][data.get("show", next(iter(data["tracks"])))]
    rows = "".join(f'<tr><td>{lab}</td><td class="ms">{a}–{b}</td><td>{crv}</td></tr>' for (a, b, lab, crv) in tr["tbl"])
    kk = '<i class="hx-k now">지금 앱</i>' if kind == "now" else '<i class="hx-k new">2판 새로</i>'
    return (f'<div class="hx-ctl">{buttons}<button type="button" data-hxp="slow" aria-pressed="false">3배 느리게</button></div>'
            f'<div class="hx-tl" aria-hidden="true"></div><div class="hx-tll" aria-live="polite"></div>'
            f'<table class="hx-st">{rows}</table>'
            f'<div class="hx-meta">{kk}<i class="hx-k c">비용 {cost}</i><span>동작 줄이기: {rmtext}</span></div>'
            f'<p class="hx-cmp">Compose: <code>{compose}</code></p>{extra}')


def finish(fig, fid, cls, cap):
    f = fig.replace('class="ph ', 'class="ph live ', 1)
    f = f.replace(f'<figure class="pf {cls}">', f'<figure class="pf {cls}" data-hx="{fid}">{xp_button()}', 1)
    return f.replace("</figcaption>", cap + "</figcaption>", 1)


def btn(act, text, main=False, icon=None):
    i = ic(icon, 12) if icon else ""
    return f'<button type="button" data-hxp="{act}"{" class=\"main\"" if main else ""}>{i}{text}</button>'


def segs(lst):
    """(시작ms, 끝ms, 이름, 곡선) → JS 진행 막대 조각 [ms 길이, 이름]."""
    return [[b - a, lab] for (a, b, lab, _c) in lst]


DATA = {}


# ───────────────────────── ① 지금 앱 · 장 넘기기 물결 + 수은 막 ─────────────────────────
def c1():
    wave_t = [(0, 345, "① 물결이 아래에서 쓸고 들어옴", "대칭(0.4,0,0.2,1)"), (345, 480, "② 화면 가득 덮고 너울", "선형 · 반사 흐름"),
              (480, 960, "③ 밀려 올라가며 다음 장", "대칭 · 방울 넷")]
    wave_b = [(0, 250, "③′ 위에서 밀려 내려와 덮음", "대칭"), (250, 350, "②′ 너울", "선형"), (350, 700, "①′ 내려가며 앞 장", "대칭")]
    veil_t = [(0, 91, "막이 아래에서 올라옴", "대칭"), (91, 380, "가운데 — 위 앞 화면 · 아래 다음 화면", "대칭"), (380, 669, "막이 위로 빠져나감", "대칭"), (669, 760, "끝", "—")]
    veil_b = [(0, 570, "같은 길 거꾸로(패널에서 위로)", "대칭")]
    DATA["c1"] = {"show": "wave_f", "tracks": {
        "wave_f": {"ms": 960, "tbl": wave_t, "segs": segs(wave_t), "steps": [0, .18, .36, .43, .5, .75, 1]},
        "wave_b": {"ms": 700, "tbl": wave_b, "segs": segs(wave_b)},
        "veil_f": {"ms": 760, "tbl": veil_t, "segs": segs(veil_t), "steps": [0, .12, .5, .88, 1]},
        "veil_b": {"ms": 570, "tbl": veil_b, "segs": segs(veil_b)}}}
    waveA = chapter_layers(2, "연회 다음 날", CH2)
    waveB = chapter_layers(3, "동쪽 회랑", CH3)
    veilA = overview_layers()
    veilB = chapter_layers(2, "연회 다음 날", CH2)
    hosts = (f'<div class="lqt tr-wave hx-wave hx-3d" data-tr="wave" data-hxhex><div class="trL trA hx-3d">{waveA}</div><div class="trL trB hx-3d">{waveB}</div>'
             f'<canvas class="lqo" aria-hidden="true"></canvas></div>'
             f'<div class="lqt tr-sweep hx-veil hx-off hx-3d" data-tr="sweep" data-hxhex><div class="trL trA hx-3d">{veilA}</div><div class="trL trB hx-3d">{veilB}</div>'
             f'<canvas class="lqo" aria-hidden="true"></canvas></div>'
             + zlab(4, "z4 액체 은 덮개 — 지금 앱 셰이더(LiqOverlay)", 300))
    cls = "hx hx-c1"
    fig = phone(hosts, "ink", True, cls=cls, tag="(규칙 예외) 넓은 은빛 — 지금 앱",
                label="① 장 넘기기 물결 · 수은 막 — 지금 앱 그대로",
                sub="「물결」은 원고 제2장 → 제3장, 「수은 막」은 패널로 개요 → 원고. 「앞으로」 · 「뒤로」 · 「한 단계씩」을 눌러 보세요 — 앱 셰이더 원본이 이 휴대폰 안에서 그대로 돕니다.")
    b = (btn("kind:wave", "물결 · 장 → 장") + btn("kind:veil", "수은 막 · 패널") + '<span class="sep"></span>'
         + btn("fwd", "앞으로", True) + btn("back", "뒤로") + btn("step", "한 단계씩"))
    cap = caption(DATA["c1"], b, "now", "D", "150ms 교차 페이드",
                  "LiquidTransitionHost(kind = PageWave, state) — 나가는 화면 rememberGraphicsLayer 스냅숏 + 덮개 AGSL")
    return finish(fig, "c1", cls, cap)


# ───────────────────────── ② 지금 앱 · 기밀 서고 — 밀랍 봉인 → 검은 태양 ─────────────────────────
def c2():
    open_t = [(0, 1100, "봉인 풀기 — 금이 감 · 갈라짐 · 조각이 밀려남", "선형(셰이더 안 단계)"), (1100, 1316, "검은 태양 — 문이 맺힘(은 고리 + 바늘 72)", "강조 감속"),
              (1316, 1820, "문이 열리며 커짐", "대칭"), (1820, 2000, "바늘이 사라짐 → 서고", "대칭")]
    lock_t = [(0, 650, "검은 태양 거꾸로 — 문이 닫힘", "대칭"), (650, 920, "봉인 붓기 — 녹은 밀랍이 고임", "선형"),
              (920, 1325, "누르기 — 인장 그림자 · 퍼짐", "선형"), (1325, 2150, "막 뗌 → 굳음(새틴 반광)", "선형")]
    DATA["c2"] = {"show": "open", "tracks": {"open": {"ms": 2000, "tbl": open_t, "segs": segs(open_t)},
                                             "lock": {"ms": 2150, "tbl": lock_t, "segs": segs(lock_t)}}}
    deco = f'<div class="hx-astro slow" style="top:32%">{astrolabe(240, hand=False)}</div>'
    light = cone("50%", "120%", "70%", "15deg", "rgba(255,255,255,.5)") + pool("50%", "36%", "70%", "18%") + dust(22, .5, .5, "120,120,140")
    lockui = (f'<div class="hx-lock"><div class="hx-sealw" data-z style="--z:3" data-zl="z3 밀랍 봉인 — 지금 앱 셰이더(SealShader)"><canvas class="hx-seal" aria-hidden="true"></canvas><i class="fb"></i></div>'
              f'<b>기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 봉인을 풀어요.</p>'
              f'<span class="btn hx-open" data-hxp="open">{ic("unlock", 15)}열기</span></div>')
    A = (layer('<div class="hx-paper0"></div>', 0, "z0 허공(밝은 금고)") + layer(deco, 1, "z1 천문 고리") + layer(light, 2, "z2 위 가운데 스포트라이트")
         + f'<div class="hx-3d" style="position:absolute;inset:0">{lockui}</div>'
         + layer(top("기밀 서고", "back"), 5, "z5 조작"))
    cards = ("".join(f'<div class="hx-pj ppr e1" style="position:relative"><span class="cv"><span class="hx-cov" style="--c1:{c1};--c2:{c2_}"><i>{ic(i_, 20)}</i></span></span>'
                     f'<span class="tx"><small>{k}</small><b>{t}</b><span>{d}</span></span></div>'
                     for c1, c2_, i_, k, t, d in [("#3a3f5c", "#14162a", "vault", "가린 프로젝트", "은빛 궁전의 밤 · 외전", "제1장까지 · 어제"),
                                                  ("#4a3a30", "#1c1410", "scroll", "가린 프로젝트", "에일라 왕국 연대기", "초고 B · 12월 3일")]))
    vlist = (f'<div class="hx-vl"><span class="nt">{ic("eye", 13)}5분 동안 손대지 않으면 다시 잠겨요</span>{cards}</div>')
    B = (layer('<div class="hx-paper0"></div>', 0, "z0") + layer(deco, 1) + layer(light, 2)
         + layer(vlist, 3, "z3 가린 프로젝트(종이)")
         + layer(top("기밀 서고", "back", [("lock", "hx-lockb", ' data-hxp="lock" title="지금 잠그기"')]), 5))
    host = (f'<div class="lqt tr-sun hx-sun hx-3d" data-tr="sun" data-hxhex><div class="trL trA hx-3d">{A}</div><div class="trL trB hx-3d">{B}</div>'
            f'<canvas class="lqo" aria-hidden="true"></canvas></div>' + zlab(4, "z4 검은 태양 문 — 지금 앱 셰이더", 250))
    cls = "hx hx-c2"
    fig = phone(host, "vault", False, cls=cls, label="② 기밀 서고 — 밀랍 봉인이 갈라지고 검은 태양으로 들어감",
                sub="휴대폰 안 「열기」를 눌러 보세요 — 진홍 밀랍이 금 가며 갈라지고(1100ms) 검은 태양 문(900ms)이 열려 서고가 나옵니다. 위 자물쇠 = 지금 잠그기(문이 닫히고 봉인을 다시 부음).")
    b = btn("open", "열기", True) + btn("lock", "잠그기") + btn("step", "한 단계씩")
    cap = caption(DATA["c2"], b, "now", "C + D", "끝 그림으로 150ms 페이드",
                  "WaxSeal(state = seal, paper = background) → LiquidTransitionHost(BlackSun, door)")
    return finish(fig, "c2", cls, cap)


# ───────────────────────── ③ 지금 앱 · 순간 넷 ─────────────────────────
def c3():
    tt = {"save": [(0, 378, "방울 하나가 떨어짐", "강조 가속"), (378, 900, "맺혀 금선에 번짐 · 「저장됨」", "강조 감속")],
          "link": [(0, 495, "은 줄기가 자라 상대에 닿음", "강조 감속"), (495, 900, "구슬 하나가 줄기를 타고 흐름", "강조 감속")],
          "clue": [(0, 385, "방울이 오른쪽에서 미끄러져 옴", "스프링(감쇠 7.5)"), (385, 700, "점에 맺힘 · 「새 단서」", "—")],
          "splash": [(0, 720, "물방울 → 「C」", "강조 감속"), (720, 1472, "「C」 → Civilight", "강조 감속"), (1472, 1600, "머무름", "—"), (1600, 1950, "보드로 교차 페이드", "강조 가속")]}
    ms = {"save": 900, "link": 900, "clue": 700, "splash": 1950}
    DATA["c3"] = {"show": "save", "tracks": {k: {"ms": ms[k], "tbl": v, "segs": segs(v)} for k, v in tt.items()}}
    DATA["c3"]["tracks"]["all"] = {"ms": 3000, "tbl": [], "segs": [[900, "저장"], [250, ""], [900, "연결"], [250, ""], [700, "새 단서"]]}
    deco = f'<div class="hx-rose slow">{use("sy-rose", 430, 430)}</div>'
    light = cone("24%", "150%", "92%", "22deg", "rgba(255,226,180,.12)") + dust(26, .3, .7, "255,236,205")
    s1 = (f'<div class="hx-strip ppr e1 lqm6" data-mo="save" data-grp="hx" style="top:80px;height:96px"><span class="meta">원고 · 은빛 궁전의 밤</span>'
          f'<span class="ttl">제2장 · 연회 다음 날</span><span class="hx-mline" data-a="line"></span><span class="hx-mst" style="left:12px;top:72px">저장됨</span>'
          f'<canvas class="lqo" aria-hidden="true"></canvas></div>')
    s2 = (f'<div class="hx-strip ppr e1 lqm6" data-mo="link" data-grp="hx" style="top:190px;height:124px"><span class="meta">추리 보드</span>'
          f'<div class="hx-nc" data-a="na" style="left:14px;top:26px;rotate:-2deg"><span class="im">{ic("person", 30, 1)}</span><small>리안 | 탐정</small></div>'
          f'<div class="hx-nc" data-a="nb" style="right:14px;top:22px;rotate:2deg"><span class="im">{ic("person", 30, 1)}</span><small>에드먼드 | 집사</small></div>'
          f'<span class="hx-mst" style="left:50%;top:98px;translate:-50% 0">연결됨 · 의심</span><canvas class="lqo" aria-hidden="true"></canvas></div>')
    s3 = (f'<div class="hx-strip ppr e1 lqm6" data-mo="clue" data-grp="hx" style="top:328px;height:118px"><span class="meta">조사 수첩</span>'
          f'<div style="margin-top:6px"><div class="hx-mrow"><b style="font-weight:600">식기장 자물쇠</b><span class="bd" data-a="badge"></span><span class="hx-mst">새 단서</span></div>'
          f'<div class="hx-mrow dim">연회 좌석표</div><div class="hx-mrow dim" style="border:0">실버리움의 성질</div></div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    spl = (f'<div class="hx-spl lqm6" data-mo="splash" data-grp="hx" data-zl="z5 스플래시 덮개"><canvas class="lqo" aria-hidden="true"></canvas></div>')
    foot = f'<div class="hx-chh" style="top:462px;left:22px;right:22px;font:400 10px/1.5 var(--fs);color:var(--ink2)">순간 효과는 그 화면의 한 부분에만 · 한 번만 · 소리 없이.</div>'
    body = (layer('<div class="hx-felt"></div>', 0, "z0 숯빛 판 + 결") + layer(deco, 1, "z1 장미창(180초)")
            + layer(light, 2, "z2 스탠드 빛 + 먼지")
            + f'<div class="hx-3d" data-hxhex data-z style="position:absolute;inset:0;--z:3">{s1}{s2}{s3}{foot}</div>'
            + zlab(3, "z3 종이 띠 셋 — 각 띠 위 z4 액체 은(지금 앱 LiqOverlay)", 84)
            + layer(top("순간 효과", "menu", [("more", "", "")], small="은빛 궁전의 밤"), 5, "z5 조작") + spl)
    cls = "hx hx-c3"
    fig = phone(body, "board", True, cls=cls, label="③ 순간 넷 — 저장 · 연결 · 새 단서 · 스플래시 「C」",
                sub="단추를 하나씩 눌러 보세요. 「차례로」는 저장 → 연결 → 새 단서를 이어서. 「스플래시」는 앱을 켤 때의 물방울 → 「C」 → Civilight 다음 보드로 교차 페이드.")
    b = (btn("save", "저장", True) + btn("link", "연결", True) + btn("clue", "새 단서", True) + btn("splash", "스플래시", True)
         + btn("all", "차례로") + btn("reset", "처음으로"))
    cap = caption(DATA["c3"], b, "now", "C(스플래시 D)", "끝 상태로 150ms 페이드",
                  "SaveMoment / LinkMoment / ClueMoment(state = rememberSaveMoment()) — 작은 면적 LiqOverlay")
    return finish(fig, "c3", cls, cap)


# ───────────────────────── ④ 지금 앱 · 사건 해결 — 금 리본 + 해결 ─────────────────────────
def c4():
    sv = [(0, 120, "띠가 나타남(220dp)", "선형"), (0, 900, "해결 — 양 끝 은 줄기가 자라 맞붙음", "강조 감속"),
          (0, 1800, "금 액체 리본이 감김(3D)", "강조 감속"), (1800, 2150, "띠가 사라짐", "강조 가속")]
    DATA["c4"] = {"show": "solve", "tracks": {"solve": {"ms": 2150, "tbl": sv, "segs": [[120, "띠"], [780, "해결 900"], [900, "리본 감기 1800"], [350, "사라짐"]]}}}
    deco = f'<div class="hx-rose slow" style="top:60%">{use("sy-rose", 430, 430)}</div>'
    light = cone("24%", "150%", "95%", "22deg", "rgba(255,226,180,.10)") + dust(22, .28, .7, "255,236,205")
    doc = (f'<div class="hx-doc"><div class="k">사건 · 제2장</div><h4>은 식기 도난</h4><div class="when">에일라 력 1872 · 연회 다음 날 아침</div>'
           f'<span class="done">{star4(9, fill="var(--mk)")}종결 · 보관됨</span>'
           f'<dl class="hx-ibx ppr e1" style="position:relative"><dt>장소</dt><dd>동쪽 회랑 · 왕궁 연회장</dd><dt>관련 인물</dt><dd>리안 · 에드먼드 그레이 · 마거릿</dd>'
           f'<dt>세력</dt><dd>왕립 감찰원</dd></dl>'
           f'<p class="bodyp">연회가 끝난 다음 날 아침, 식기장의 은 식기 열두 벌 가운데 넷이 사라졌다. 자물쇠는 잠겨 있었다. 집사 에드먼드가 마지막으로 셌다고 진술했다.</p>'
           f'<p class="bodyp" style="margin-top:6px;color:var(--ink2)">동쪽 회랑 바닥의 은빛 얼룩은 실버리움이었다.</p></div>')
    fb = ('<svg viewBox="0 0 300 174" width="100%" height="100%" aria-hidden="true"><path d="M20 110 C90 20 170 160 230 70 S290 60 280 96" fill="none" stroke="#c9a65a" stroke-width="7" stroke-linecap="round" opacity=".7"/></svg>')
    band = (f'<div class="hx-band" data-hxhex data-zl="z4 금 리본 띠 — 지금 앱 3D(GoldRibbonStage)"><div class="st6" data-st6="rib" data-bud="90000"><div class="fbr">{fb}</div><canvas aria-hidden="true"></canvas></div>'
            f'<div class="lqm6" data-mo="solve" data-grp="hx"><i data-a="na" style="left:14%"></i><i data-a="nb" style="left:80%"></i><canvas class="lqo" aria-hidden="true"></canvas></div></div>')
    snk = f'<div class="hx-snk">{ic("folder", 15)}「은 식기 도난」을 종결했어요<b>되돌리기</b></div>'
    body = (layer('<div class="hx-paper0"></div>', 0, "z0 바탕 + 결") + layer(deco, 1, "z1 장미창")
            + layer(light, 2, "z2 스탠드 빛 + 먼지") + layer(doc, 3, "z3 위키 문서 · 인포박스(종이)")
            + layer(top("사건", "back", [("star", "", ""), ("lock", "", ""), ("more", "", "")]), 5, "z5 조작") + band + snk)
    cls = "hx hx-c4"
    fig = phone(body, "ink", True, cls=cls, tag="(규칙 예외) 금 리본 — 지금 앱",
                label="④ 사건 해결 — 문서를 종결(보관)한 순간 한 번",
                sub="「종결」을 눌러 보세요 — 문서 가운데 220dp 띠에 금 액체 리본이 감기고(실시간 3D) 양 끝 은 줄기가 맞붙습니다. 1.8초 뒤 350ms에 사라지고 알림만 남음. 동작 줄이기면 띠 없이 알림만.")
    b = btn("solve", "종결", True) + btn("reset", "처음으로")
    cap = caption(DATA["c4"], b, "now", "D(3D 띠)", "띠 없이 알림만(앱과 같음)",
                  "CaseSolvedBand: GoldRibbonStage(windIn) + SolveMoment, graphicsLayer { alpha }")
    return finish(fig, "c4", cls, cap)


# ───────────────────────── ⑤ 2판 · 막이 걷힘 ─────────────────────────
def library_screen():
    covers = [("은빛 궁전의 밤", "#3a3f5c", "#14162a", "vault", True), ("에일라 왕국 연대기", "#4a3a30", "#1c1410", "scroll", False),
              ("동쪽 회랑 단편", "#2f3d3a", "#101716", "place", False)]
    sh = "".join(f'<span class="bk {"on" if on else ""}"{" data-hxp=open" if on else ""}><span class="cv"><span class="hx-cov" style="--c1:{a};--c2:{b}"><i>{ic(i_, 22)}</i></span></span><span class="nm">{t}</span></span>'
                 for t, a, b, i_, on in covers)
    cont = (f'<div class="hx-ov" style="top:78px"><div class="hx-cont ppr e1" style="position:relative;margin-top:0"><div class="tx"><small>이어 쓰기</small><b>은빛 궁전의 밤 · 제2장</b></div><span class="go">{ic("pen", 14)}</span></div></div>')
    tabs = '<div class="hx-tabs"><span class="on">진행 중</span><span>보관</span></div>'
    return (layer('<div class="hx-paper0"></div>', 0, "z0 서재 바탕") + layer(cone("24%", "150%", "90%", "20deg") + dust(14, .3, .7, "150,130,100"), 2, "z2 빛")
            + layer(cont + tabs + f'<div class="hx-shelf">{sh}</div>', 3, "z3 책장")
            + layer(top("서재", "menu", [("search", "", ""), ("more", "", "")]), 5, "z5 조작"))


def overview_depth():
    """막 뒤 무대 — 깊이 순서로 드러나는 개요(층마다 클래스 hx-d1 · d2 · d3 · d5)."""
    deco = f'<div class="hx-rose slow" style="top:42%">{use("sy-rose", 430, 430)}</div>'
    light = cone("50%", "110%", "80%", "16deg", "rgba(255,240,210,.55)") + pool("50%", "64%", "90%", "20%", "rgba(255,236,200,.22)") + dust(26, .5, .55, "150,120,80")
    rows = [("원고", "4장 · 제2장 연회 다음 날", "4"), ("인물", "리안 · 에드먼드 그레이 · 마거릿", "6"), ("장소", "동쪽 회랑 · 왕궁 연회장", "5"),
            ("용어", "실버리움", "3"), ("사건", "은 식기 도난", "1")]
    items = [f'<div class="k">에일라 왕국 · 프로젝트</div><h4>은빛 궁전의 밤</h4><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p>',
             f'<div class="hx-cont ppr e1" style="position:relative"><div class="tx"><small>이어 쓰기</small><b>제2장 · 연회 다음 날</b></div><span class="go">{ic("pen", 14)}</span></div>',
             f'<div class="hx-srch">{ic("search", 13)}이름 · 본문 찾기</div>'] + [f'<div class="hx-rows" style="margin-top:0"><div class="r"><b>{a}</b><span>{b}</span><em>{c}</em></div></div>' for a, b, c in rows]
    st = "".join(f'<div class="hx-d3" style="--i:{i}">{h}</div>' for i, h in enumerate(items))
    return (layer('<div class="hx-paper0"></div>', 0, "z0 무대 바닥(개요 바탕)")
            + layer(f'<div class="hx-d1 hx-fill">{deco}</div>', 1, "z1 장미창 — 처음 드러남")
            + layer(f'<div class="hx-d2 hx-fill">{light}</div>', 2, "z2 무대 빛 — 위 가운데")
            + layer(f'<div class="hx-ov" style="top:84px">{st}</div>', 3, "z3 종이 — 50ms 간격으로 떠오름")
            + layer(f'<div class="hx-d5 hx-fill">{top("개요", "menu", [("search", "", ""), ("more", "", "")], small="은빛 궁전의 밤")}<span class="hx-fab">{ic("plus", 20)}</span></div>', 5, "z5 조작 — 마지막"))


def curtain():
    return (f'<div class="hx-curt" data-z style="--z:4" data-zl="z4 먹 벨벳 막 + 금 술">'
            f'<div class="hx-cp l"><div class="vel"></div><i class="hem"></i></div><div class="hx-cp r"><div class="vel"></div><i class="hem"></i></div>'
            f'<i class="hx-tie" style="left:4px"></i><i class="hx-tie" style="right:4px"></i>'
            f'<div class="hx-val"><i class="gl"></i><div class="hx-ttl"><b>은빛 궁전의 밤</b><span>{medal(8)}제2장{medal(8)}</span></div></div></div>')


def n1():
    op = [(0, 380, "막이 닫힘 — 서재를 덮음", "강조 가속"), (380, 500, "한 박 멈춤 · 이름판", "stage.hold"),
          (500, 1175, "막이 걷힘 — 접혀 모이며 옆으로", "무대(0.65,0,0.35,1)"), (520, 900, "z1 장미창 → z2 빛", "표준"),
          (650, 1250, "z3 종이 다섯 장 50ms 간격", "강조 감속"), (1050, 1300, "z5 조작", "표준"), (1175, 1400, "막이 빠져나감", "강조 가속")]
    bk = [(0, 450, "막이 닫힘 — 개요를 덮음", "강조 가속"), (450, 530, "멈춤", "—"), (530, 1130, "막이 걷힘 → 서재", "무대")]
    DATA["n1"] = {"show": "open", "tracks": {"open": {"ms": 1400, "tbl": op, "segs": [[380, "닫힘"], [120, "멈춤"], [675, "걷힘 · 깊이 순서"], [225, "빠짐"]]},
                                             "back": {"ms": 1130, "tbl": bk, "segs": segs(bk)}}}
    A = f'<div class="hx-scA hx-fill hx-3d">{library_screen()}</div>'
    B = f'<div class="hx-scB hx-fill hx-3d" style="visibility:hidden">{overview_depth()}</div>'
    body = f'<div class="hx-fill hx-3d" data-hxhex>{A}{B}</div>' + curtain()
    cls = "hx hx-n1"
    fig = phone(body, "brass", False, cls=cls, label="⑤ 막이 걷힘 — 서재에서 프로젝트를 열 때",
                sub="「은빛 궁전의 밤」 책(또는 「열기」)을 눌러 보세요. 먹 벨벳 막이 서재를 덮고 한 박 멈춘 뒤, 접혀 모이며 옆으로 걷힙니다. 뒤 무대는 깊이 순서(장미창 → 빛 → 종이 → 조작)로 드러납니다. 「층 펼쳐 보기」로 막과 무대의 층을 확인해 보세요.")
    b = btn("open", "열기", True) + btn("back", "뒤로") + btn("step", "한 단계씩")
    cap = caption(DATA["n1"], b, "new", "A(주름 음영은 그림 한 장)", "150ms 교차 페이드",
                  "두 Box graphicsLayer { scaleX; translationX; transformOrigin } + 층마다 animateFloatAsState(지연)")
    return finish(fig, "n1", cls, cap)


# ───────────────────────── ⑥ 2판 · 기억 금고로 들어가기 ─────────────────────────
COLS, ROWS = 3, 5


def search_screen():
    hits = [("용어", "<mark>실버</mark>리움", "액체 상태로 살아 있는 은", True), ("사건", "은 식기 도난", "…열두 벌 가운데 넷이… <mark>실버</mark>리움 얼룩", False),
            ("원고 · 제2장", "연회 다음 날", "「<mark>실버</mark>리움… 굳기 전의 은이다.」", False), ("세력", "왕립 감찰원", "…<mark>실버</mark>리움을 거두어 간…", False)]
    hh = "".join(f'<div class="hx-hit ppr {"e2 on" if on else "e1"}" style="position:relative"><small>{k}</small><b>{t}</b><span>{d}</span></div>' for k, t, d, on in hits)
    return (f'<div class="hx-res"><div class="q">{ic("search", 13)}<b>실버</b><i>4건</i></div>{hh}</div>'
            + top("찾기", "back", [("x", "", "")], small="은빛 궁전의 밤"))


def wiki_screen():
    return (f'<div class="hx-wk"><span class="por"></span><div class="k">용어</div><h4>실버리움</h4><div class="one">액체 상태로 살아 있는 은. 빛을 머금으면 굳는다.</div>'
            f'<dl class="hx-ibx ppr e1" style="position:relative;clear:both"><dt>처음 나온 곳</dt><dd>제2장 · 연회 다음 날</dd><dt>관련 사건</dt><dd>은 식기 도난</dd><dt>다루는 곳</dt><dd>왕립 감찰원</dd></dl>'
            f'<p>에일라 왕국 왕실 금고에만 있다고 알려진 물질. 동쪽 회랑 바닥에서 굳기 전의 얼룩이 발견되었다.</p>'
            f'<div class="hx-chips"><span>리안 — 조사</span><span>동쪽 회랑 — 발견 장소</span></div></div>'
            + top("용어", "back", [("star", "", ""), ("lock", "", ""), ("more", "", "")]))


def tiles(html, cls):
    out = []
    for r in range(ROWS):
        for c in range(COLS):
            t, l = r * 100 / ROWS, c * 100 / COLS
            b, rr = 100 - (r + 1) * 100 / ROWS, 100 - (c + 1) * 100 / COLS
            out.append(f'<div class="hx-tile" style="clip-path:inset({t:.2f}% {rr:.2f}% {b:.2f}% {l:.2f}%);transform-origin:{l + 50 / COLS:.2f}% {t + 50 / ROWS:.2f}%">'
                       f'<div class="sc">{html}</div></div>')
    return f'<div class="hx-tiles {cls}">{"".join(out)}</div>'


def n2():
    fw = [(0, 220, "화면이 뒤로 물러남(z −90px)", "강조 가속"), (200, 600, "조각 15장으로 흩어지며 더 깊이", "강조 가속"),
          (300, 700, "은 먼지가 떠서 한곳으로 모임", "표준"), (420, 950, "다음 화면 조각이 모여 엉김", "스프링 ζ0.8 · k380")]
    bk = [(0, 380, "문서가 흩어짐", "강조 가속"), (240, 700, "찾기 결과가 모여 엉김", "스프링 ζ0.8 · k380")]
    DATA["n2"] = {"show": "fwd", "tracks": {"fwd": {"ms": 950, "tbl": fw, "segs": [[200, "물러남"], [220, "흩어짐"], [530, "먼지 → 엉김"]]},
                                            "back": {"ms": 700, "tbl": bk, "segs": [[240, "흩어짐"], [460, "엉김"]]}}}
    deco = f'<div class="hx-astro slow" style="top:40%;opacity:.12">{astrolabe(240, hand=False)}</div>'
    light = (cone("50%", "120%", "86%", "14deg", "rgba(220,226,255,.16)") + pool("50%", "88%", "80%", "10%", "rgba(220,226,255,.10)") + dust(34, .5, .5))
    A, B = search_screen(), wiki_screen()
    sp = "".join(f'<i class="hx-sp"></i>' for _ in range(16))
    body = (layer('<div class="hx-felt" style="background-color:transparent"></div>', 0, "z0 허공(검은 금고) + 결")
            + layer(deco, 1, "z1 천문 고리(240초)")
            + layer(light, 2, "z2 위 가운데 스포트라이트 + 은 먼지 34")
            + f'<div class="hx-fill" data-z style="--z:3" data-zl="z3 종이 조각 — 앞 화면 · 다음 화면 15장씩">'
              f'<div class="hx-A hx-fill">{A}</div><div class="hx-B hx-fill" style="visibility:hidden">{B}</div>{tiles(A, "a")}{tiles(B, "b")}</div>'
            + layer(sp, 4, "z4 은 먼지 덩어리(엉김)"))
    cls = "hx hx-n2"
    fig = phone(body, "vault", True, cls=cls, label="⑥ 기억 금고로 들어가기 — 찾기 결과 → 문서",
                sub="「실버리움」 결과를 눌러 보세요(또는 「들어가기」). 화면이 뒤로 물러나 조각으로 흩어지고, 빛 속 은 먼지가 모여 다음 문서의 조각들이 덩어리로 엉깁니다.")
    b = btn("fwd", "들어가기", True) + btn("back", "뒤로") + btn("step", "한 단계씩")
    cap = caption(DATA["n2"], b, "new", "A–B(조각 15 = 스냅숏 한 장)", "150ms 교차 페이드",
                  "GraphicsLayer 스냅숏 → drawLayer 조각 15 × clipRect + graphicsLayer { translationX/Y; scale; rotationZ; cameraDistance }")
    return finish(fig, "n2", cls, cap)


# ───────────────────────── ⑦ 2판 · 사고 공간 탈색 ─────────────────────────
def board_cards(line=False):
    if line:
        S = "var(--sb)"
        def R(x, y, w, h, rot=0, txt="", sub=""):
            return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{S}" stroke-width=".9"/>'
                    + (f'<text x="{x + 8}" y="{y + h / 2 + 3}" font-size="10" fill="{S}" font-family="Noto Serif KR">{txt}</text>' if txt else "")
                    + (f'<text x="{x + 8}" y="{y + h / 2 + 15}" font-size="7.5" fill="{S}" font-family="Noto Sans KR" opacity=".8">{sub}</text>' if sub else "") + "</g>")
        def P(x, y, w, rot, name):
            return (f'<g transform="rotate({rot} {x + w / 2} {y + 50})"><rect x="{x}" y="{y}" width="{w}" height="{w * 1.25}" fill="none" stroke="{S}" stroke-width=".9"/>'
                    f'<rect x="{x + 5}" y="{y + 5}" width="{w - 10}" height="{w * .95}" fill="none" stroke="{S}" stroke-width=".6"/>'
                    f'<circle cx="{x + w / 2}" cy="{y + w * .42}" r="{w * .14}" fill="none" stroke="{S}" stroke-width=".7"/>'
                    f'<path d="M{x + w * .25} {y + w * .9}c{w * .05} -{w * .2} {w * .45} -{w * .2} {w * .5} 0" fill="none" stroke="{S}" stroke-width=".7"/>'
                    f'<text x="{x + 6}" y="{y + w * 1.17}" font-size="7.5" fill="{S}" font-family="Noto Sans KR">{name}</text></g>')
        # 선화 궁전(사고 공간의 건물 선) — 아주 옅게
        pal = ('<g stroke="var(--sb)" stroke-width=".6" fill="none" opacity=".45"><path d="M20 560V470h40v-30l30-24 30 24v30h60v-30l30-24 30 24v30h40v90"/>'
               '<path d="M90 470v-30M210 470v-30M150 470v90M60 500h180M60 530h180"/><circle cx="150" cy="452" r="12"/><path d="M150 416v-20M144 400h12"/></g>')
        segs_ = '<g stroke="var(--sb)" stroke-width=".8" stroke-dasharray="2 3.5" fill="none"><path d="M59 178L136 238M232 172L182 236M128 292L74 352"/></g>'
        return (f'<svg viewBox="0 0 300 620" width="300" height="620" aria-hidden="true">{pal}{segs_}'
                + P(20, 112, 78, -3.5, "리안 | 탐정") + P(196, 100, 80, 2.5, "에드먼드 | 집사") + R(96, 214, 112, 50, -1.2, "은 식기 도난", "사건 · 제2장")
                + R(22, 344, 96, 40, 1.8, "동쪽 회랑") + R(180, 344, 96, 46, 0, "실버리움", "용어") + "</svg>")

    def photo(x, y, w, name, rot, pc="#8E2A35"):
        return (f'<div class="hx-bc" style="left:{x}px;top:{y}px;width:{w}px;rotate:{rot}deg"><i class="pin" style="left:{w / 2 - 4}px;top:-3px;--pc:{pc}"></i>'
                f'<div class="ppr photo" style="position:relative"><span class="img">{ic("person", int(w * .46), 1)}</span><span class="cpt">{name}</span></div></div>')

    def note(x, y, w, k, t, s="", rot=0, fix="pin", extra="", cls=""):
        fx = {"pin": f'<i class="pin" style="left:{w / 2 - 4}px;top:-3px"></i>', "tape": f'<i class="tape" style="left:{w / 2 - 21}px;top:-7px;rotate:{-rot * 1.5 - 4}deg"></i>',
              "clip": '<i class="clip" style="left:12px;top:-10px"></i>'}[fix]
        return (f'<div class="hx-bc sh {cls}" style="left:{x}px;top:{y}px;width:{w}px;rotate:{rot}deg"><div class="ppr torn" style="position:relative"><div class="k">{k}</div><b>{t}</b>'
                f'{f"<small>{s}</small>" if s else ""}</div>{fx}{extra}</div>')
    return (photo(20, 112, 78, "리안 | 탐정", -3.5) + photo(196, 100, 80, "에드먼드 | 집사", 2.5, "#3A4A8C")
            + note(96, 214, 112, "사건", "은 식기 도난", "왕궁 연회 다음 날 아침", -1.2, "tape", cls="hx-hold")
            + note(22, 344, 96, "장소", "동쪽 회랑", "", 1.8, "pin", extra=f'<span style="position:absolute;right:-6px;top:-7px">{star4(13)}</span>')
            + note(180, 344, 96, "용어", "실버리움", "액체 상태 은", 0, "clip"))


def n3():
    inn = [(0, 120, "누른 자리에 금 호가 참(관찰)", "선형"), (120, 570, "누른 자리부터 원으로 선화가 번짐", "강조 감속"),
           (120, 570, "아래 판은 채도 1 → 0, 옅어짐", "표준"), (570, 870, "보라 한 점만 남음 · 한 박", "stage.hold")]
    out = [(0, 150, "돌아옴 — 교차 페이드(해제는 짧게)", "표준")]
    DATA["n3"] = {"show": "in", "tracks": {"in": {"ms": 870, "tbl": inn, "segs": [[120, "호"], [450, "선화 번짐 · 탈색"], [300, "보라 한 점"]]},
                                           "out": {"ms": 150, "tbl": out, "segs": segs(out)}}}
    SEG = [(59, 178, 136, 238), (232, 172, 182, 236), (128, 292, 74, 352), (178, 262, 214, 340)]
    lines = ("".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="color-mix(in srgb,var(--ink) 55%,transparent)" stroke-dasharray="2 3.5"/>'
                     f'<circle cx="{a}" cy="{b}" r="2.4" fill="var(--bg)" stroke="var(--ink2)"/><circle cx="{c}" cy="{d}" r="2.4" fill="var(--bg)" stroke="var(--ink2)"/>' for a, b, c, d in SEG))
    lines = (f'<svg viewBox="0 0 300 620" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true"><g style="filter:drop-shadow(1px 2px 1px var(--shc))">{lines}</g></svg>'
             + lsflow("M59 178 L136 238", 2.2, dots=1, end=False) + lsflow("M178 262 L214 340", 2.6, dots=1, end=False))
    ring = ('<svg class="hx-ring" viewBox="0 0 54 54" aria-hidden="true"><circle cx="27" cy="27" r="22" fill="none" stroke="color-mix(in srgb,var(--mk) 30%,transparent)" stroke-width="1"/>'
            '<circle class="arc" cx="27" cy="27" r="22" fill="none" stroke="var(--mk)" stroke-width="2" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 27 27)"/>'
            '<circle cx="27" cy="27" r="3" fill="none" stroke="var(--mk)"/></svg>')
    mc = (layer('<div class="hx-felt"></div>', 0, "z0 리넨 판") + layer(f'<div class="hx-rose slow">{use("sy-rose", 430, 430)}</div>', 1, "z1 장미창")
          + layer('<div class="hx-blind"></div>' + dust(20, .6, .9, "255,246,220"), 2, "z2 블라인드 햇빛 + 먼지")
          + layer(lines, 2.5, "z2.5 잇기 + LS 흐름") + layer(board_cards(), 3, "z3 사진 · 쪽지"))
    body = (f'<div class="hx-mc hx-3d" data-hxhex>{mc}</div>'
            + f'<div class="hx-ml" data-z style="--z:4" data-zl="z4 사고 공간 — 라일락 선화">{board_cards(line=True)}</div>'
            + ring + '<i class="hx-pdot" style="left:152px;top:238px"></i>'
            + layer(top("추리 보드", "menu", [("list", "", ""), ("more", "", "")], small="은빛 궁전의 밤"), 5, "z5 조작"))
    cls = "hx hx-n3"
    fig = phone(body, "board", False, cls=cls, tag="(흐름 변경) 길게 눌러 사고 공간", label="⑦ 사고 공간 탈색 — 길게 누른 문서만 남기고",
                sub="「은 식기 도난」 쪽지를 눌러 보세요(앱에서는 길게 누름 · 또는 「들어가기」). 금 호가 차면 누른 자리부터 원으로 선화가 번지고, 보라 한 점만 남습니다. 아무 데나 누르면 150ms에 돌아옵니다.")
    b = btn("in", "들어가기", True) + btn("out", "돌아오기") + btn("step", "한 단계씩")
    cap = caption(DATA["n3"], b, "new", "C(색 행렬 한 장) · 원 퍼짐 B", "탈색은 즉시 · 원 퍼짐 없이(밝기 변화 아님)",
                  "RenderEffect.createColorFilterEffect(ColorMatrix(saturation)) + 선화 층 clipPath(원, 반지름 animate)")
    return finish(fig, "n3", cls, cap)


# ───────────────────────── ⑧ 2판 · 리볼버 실린더 ─────────────────────────
CHAPS = [("I", "왕궁 연회", [scene("왕궁 연회장. 샹들리에 아래 은 식기가 빛난다."), say("마거릿", "오늘 밤 식기는 열두 벌이에요.")]),
         ("II", "연회 다음 날", [scene("아침. 식탁보 위로 햇빛이 비스듬히 든다."), say("리안", "열두 벌 가운데 넷이라… 자물쇠는 멀쩡하군.")]),
         ("III", "동쪽 회랑", [scene("동쪽 회랑. 촛대 하나가 꺼져 있다."), say("마거릿", "어젯밤 이 복도에서 은빛이 번쩍였어요.")]),
         ("IV", "감찰원의 방문", [scene("왕립 감찰원의 마차가 정문에 선다."), say("에드먼드", "감찰관께서 리안 님을 찾으십니다.")]),
         ("V", "실버리움", [scene("서재. 유리병 속 은이 천천히 움직인다."), say("리안", "굳기 전의 은… 누가 이걸 옮겼지?")]),
         ("+", "새 장", [direc("빈 약실 — 누르면 새 장을 만들어요.")])]


def n4():
    nx = [(0, 60, "틀이 1.5px 뒤로 밀림(반동)", "강조 감속"), (0, 420, "실린더 60° — 한 칸 딸깍", "스프링 ζ0.55 · k800 · 넘침 12.6%"),
          (0, 150, "앞 장 글이 위로 빠짐", "강조 가속"), (120, 420, "다음 장 글이 들어옴", "강조 감속")]
    DATA["n4"] = {"show": "next", "tracks": {"next": {"ms": 420, "tbl": nx, "segs": [[60, "반동"], [240, "딸깍 · 넘침"], [120, "안착"]]},
                                             "prev": {"ms": 420, "tbl": nx, "segs": [[60, "반동"], [240, "딸깍 · 넘침"], [120, "안착"]]}}}
    R = 49
    chm = ""
    for i, (n, _t, _b) in enumerate(CHAPS):
        a = math.radians(i * 60 - 90)
        chm += f'<span class="chm{" nw" if n == "+" else ""}" style="left:{75 + R * math.cos(a):.1f}px;top:{75 + R * math.sin(a):.1f}px"><b style="rotate:{i * 60}deg">{n}</b></span>'
        a2 = math.radians(i * 60 - 60)
        chm += f'<i class="flute" style="left:{75 + 66 * math.cos(a2):.1f}px;top:{75 + 66 * math.sin(a2):.1f}px;rotate:{i * 60 + 30 + 90}deg"></i>'
    cyl = (f'<div class="hx-cylw" data-z style="--z:4" data-zl="z4 금속 실린더 — 솔결 · 음각, 광택 없음"><div class="hx-cyl">{chm}</div></div><i class="hx-ham" data-z style="--z:4.5"></i>')
    pages = "".join(f'<div class="hx-pgi" data-i="{i}" style="position:absolute;inset:0;{"" if i == 1 else "opacity:0;visibility:hidden"}">'
                    f'<div class="hx-pg" style="top:0;position:relative;left:0;right:0">{"".join(b_)}</div></div>' for i, (_n, _t, b_) in enumerate(CHAPS))
    plate = f'<div class="hx-cylpl engr brush" data-z style="--z:4">제<span class="hx-cno">2</span>장<b class="hx-cnm">연회 다음 날</b></div>'
    body = (layer('<div class="hx-paper0"></div>', 0, "z0 대리석 종이 + 결")
            + layer(f'<div class="hx-gui slow r">{use("sy-guil2", 250, 250)}</div>', 1, "z1 기요셰 장미(240초)")
            + layer(cone("20%", "150%", "90%", "22deg", "rgba(255,244,214,.6)") + pool("54%", "39%", "60%", "8%", "rgba(60,44,24,.22)") + dust(16, .3, .6, "150,120,80"), 2, "z2 스탠드 빛 · 실린더 그림자")
            + layer(f'<div style="position:absolute;left:14px;right:14px;top:292px;height:220px">{pages}</div>', 3, "z3 원고 종이")
            + cyl + plate
            + layer(top("원고", "menu", [("more", "", "")], small="은빛 궁전의 밤") + inbar("리안"), 5, "z5 조작"))
    cls = "hx hx-n4"
    fig = phone(body, "book", False, cls=cls, tag="(흐름 변경) 실린더를 끌어 장 고르기",
                label="⑧ 리볼버 실린더 — 장을 넘길 때 한 칸 딸깍",
                sub="「다음 장」 · 「앞 장」을 눌러 보세요 — 실린더가 60° 돌아 스프링으로 걸리고(넘침 12.6%), 틀이 살짝 반동합니다. 실린더를 위아래로 끌어 돌려 볼 수도 있어요(끌기는 흐름 변경 후보).")
    b = btn("next", "다음 장", True) + btn("prev", "앞 장") + btn("step", "한 단계씩")
    cap = caption(DATA["n4"], b, "new", "A", "칸 즉시 이동 + 글 150ms 페이드",
                  "Animatable(angle).animateTo(target, spring(0.55f, 800f), initialVelocity) → graphicsLayer { rotationZ }")
    return finish(fig, "n4", cls, cap)


# ───────────────────────── ⑨ 2판 · 노트 펼치기 ─────────────────────────
def n5():
    op = [(0, 450, "표지가 왼쪽 경첩으로 돌아 내려앉음 −118° → 0°", "표준"), (0, 450, "드리운 그림자가 좁고 짙어짐", "표준"),
          (0, 300, "뒤 화면 어둡게 0 → 42%", "표준"), (300, 620, "패널 줄 여섯 묶음 40ms 간격(묶음당 120)", "강조 감속")]
    cl_ = [(0, 450, "들려 올라가며 접힘 0° → −118°", "강조 가속"), (0, 450, "그림자 넓고 옅어짐 · 어둡게 풀림", "강조 가속")]
    DATA["n5"] = {"show": "open", "tracks": {"open": {"ms": 620, "tbl": op, "segs": [[300, "회전 · 그림자"], [150, "내려앉음"], [170, "줄 여섯 묶음"]]},
                                             "close": {"ms": 450, "tbl": cl_, "segs": segs(cl_[:1])}}}
    page = chapter_layers(2, "연회 다음 날", CH2[:3]).replace('<span class="ib">' + ic("menu", 20) + "</span>",
                                                            '<span class="ib" data-hxp="open" title="패널 열기">' + ic("menu", 20) + "</span>", 1)
    rows = [("home", "개요", False), ("book", "원고", True), ("nodes", "추리 보드", False), ("wiki", "위키", False)]
    dst = "".join(f'<span class="hx-nbr{" on" if on else ""}">{ic(i_, 16)}{t}</span>' for i_, t, on in rows)
    chs = "".join(f'<span class="hx-nbr"><i>{n}</i>{t}</span>' for n, t in [("I", "왕궁 연회"), ("II", "연회 다음 날"), ("III", "동쪽 회랑")])
    front = (f'<div class="hx-nbf"><i class="hx-ribbon"></i><div class="hx-nbr pk">에일라 왕국</div><div class="hx-nbr pt">은빛 궁전의 밤</div>'
             f'<div class="hx-nbr b3"><span>서재로</span><span>설정</span><span>{ic("star", 12)}</span></div>'
             f'<div class="hx-nbr sr">{ic("search", 12)}프로젝트에서 찾기</div><div class="dst">{dst}</div><div class="chs">{chs}</div>'
             f'<div class="foot">{ic("set", 15)}앱 설정</div><i class="sh"></i></div>')
    back = f'<div class="hx-nbb"><i>{medal(46)}</i></div>'
    nb = (f'<div class="hx-nbsh" data-z style="--z:4" data-zl="z4 표지가 드리운 그림자"></div>'
          f'<div class="hx-nbw" data-z style="--z:4.5" data-zl="z4.5 수사 노트 — 앞 종이 · 뒤 먹 가죽 표지"><div class="hx-nb">{front}{back}</div></div>')
    body = (f'<div class="hx-fill hx-3d" data-hxhex>{page}</div>' + '<div class="hx-scrim" data-hxp="close"></div>' + nb)
    cls = "hx hx-n5"
    fig = phone(body, "ink", False, cls=cls, label="⑨ 노트 펼치기 — 사이드 패널이 수사 노트처럼",
                sub="휴대폰 안 왼쪽 위 ≡를 눌러 보세요. 먹 가죽 표지가 왼쪽 경첩으로 돌아 내려앉으며 안쪽 종이(패널)가 드러나고, 표지가 화면에 가까워질수록 그림자가 좁고 짙어집니다. 어두운 곳을 누르면 닫힘.")
    b = btn("open", "열기", True) + btn("close", "닫기") + btn("step", "한 단계씩")
    cap = caption(DATA["n5"], b, "new", "A", "150ms 교차 페이드",
                  "graphicsLayer { rotationY; transformOrigin = TransformOrigin(0f, .5f); cameraDistance = 12f * density } + 그림자 Box scaleX · alpha")
    return finish(fig, "n5", cls, cap)


# ───────────────────────── ⑩ 2판 · 보관 금빛 한 번 ─────────────────────────
def n6():
    ar = [(0, 300, "줄이 회색으로 물러남(들림 e1 → e0)", "표준"), (120, 570, "금선이 왼쪽에서 오른쪽으로 한 번", "무대(0.65,0,0.35,1)"),
          (420, 640, "오른쪽에 금 별 표", "스프링 ζ0.6 · k2500"), (600, 900, "줄이 접혀 빠지고 아래가 올라옴", "표준"),
          (850, 1000, "「보관한 문서」 2 → 3 · 알림", "스프링 ζ0.6 · k2500")]
    un = [(0, 450, "되돌리기 — 줄이 다시 들어오고 색이 돌아옴", "표준")]
    DATA["n6"] = {"show": "arch", "tracks": {"arch": {"ms": 1000, "tbl": ar, "segs": [[120, "물러남"], [450, "금선 한 번"], [330, "접힘"], [100, "숫자"]], "steps": [0, .12, .2, .3, .42, .57, .75, .9, 1]},
                                             "undo": {"ms": 450, "tbl": un, "segs": segs(un)}}}
    deco = f'<div class="hx-astro slow" style="top:58%">{astrolabe(240, hand=False)}</div>'
    light = cone("24%", "150%", "95%", "22deg", "rgba(255,226,180,.11)") + dust(22, .3, .7, "255,236,205")
    rows = [("1", "왕궁 연회", "12쪽 · 3,120자 · 다 씀"), ("2", "연회 다음 날", "9쪽 · 2,480자"), ("3", "동쪽 회랑", "6쪽 · 1,640자"), ("4", "감찰원의 방문", "초고 · 410자")]
    r1 = (f'<div class="hx-arow ppr hx-r1" data-hxp="arch" style="position:relative"><span class="no">{rows[0][0]}</span><span class="tx"><b>{rows[0][1]}</b><span>{rows[0][2]}</span></span>'
          f'<span class="ar">{ic("folder", 16)}</span><span class="hx-ck">{star4(16, fill="var(--mk)")}</span><span class="hx-sw"><i></i><b></b></span><i class="hx-ash"></i></div>')
    rest = "".join(f'<div class="hx-arow ppr e1" style="position:relative"><span class="no">{a}</span><span class="tx"><b>{b}</b><span>{c}</span></span><span class="ar">{ic("chevr", 14)}</span></div>' for a, b, c in rows[1:])
    lst = (f'<div class="hx-al">{r1}<div class="hx-rb">{rest}<div class="hx-arch">{ic("folder", 15)}보관한 문서<span class="hx-cnt"><span class="w"><span>2</span><span>3</span></span></span></div></div></div>'
           f'<div class="hx-chh" style="top:80px;left:14px"><div class="k">개요 › 원고</div></div>'
           f'<div style="position:absolute;left:14px;top:96px;font:400 10px/1.3 var(--fs);color:var(--ink2)">다 쓴 장은 보관해 두면 목록이 가벼워져요.</div>')
    snk = f'<div class="hx-snk">{ic("folder", 15)}제1장을 보관했어요<b data-hxp="undo" style="cursor:pointer">되돌리기</b></div>'
    body = (layer('<div class="hx-felt"></div>', 0, "z0 숯빛 판 + 결") + layer(deco, 1, "z1 천문 고리") + layer(light, 2, "z2 스탠드 빛 + 먼지")
            + f'<div class="hx-fill hx-3d" data-z style="--z:3" data-zl="z3 장 카드(종이) · z4 금선은 카드 안">{lst}</div>'
            + layer(top("원고", "back", [("search", "", ""), ("more", "", "")], small="은빛 궁전의 밤"), 5, "z5 조작") + snk)
    cls = "hx hx-n6"
    fig = phone(body, "board", True, cls=cls, label="⑩ 보관 — 회색으로 물러나며 금선이 한 번",
                sub="「제1장 · 왕궁 연회」 줄을 눌러 보세요(또는 「보관」). 줄이 회색으로 물러나고 금선이 한 번 지나간 뒤 접혀 「보관한 문서」로 들어갑니다. 금선은 밝기가 아니라 위치로 지나감(깜빡임 없음). 알림의 「되돌리기」로 돌아옴.")
    b = btn("arch", "보관", True) + btn("undo", "되돌리기") + btn("step", "한 단계씩")
    cap = caption(DATA["n6"], b, "new", "A(금선 = 그라디언트 한 장 이동)", "회색 즉시 · 금선 없음 · 150ms 페이드",
                  "graphicsLayer { scale; alpha } + ColorMatrix(채도) · 금선 Box offset { x } animate · AnimatedVisibility(shrinkVertically)")
    return finish(fig, "n6", cls, cap)


# ───────────────────────── 펼친 화면 · 막이 걷힘 ─────────────────────────
def wide_curtain():
    left = (f'<div class="hx-ov" style="top:66px;left:24px;right:auto;width:250px"><div class="hx-d3" style="--i:0"><div class="k">에일라 왕국 · 프로젝트</div><h4>은빛 궁전의 밤</h4><p>연회 다음 날 아침, 은 식기 넷이 사라졌다.</p></div>'
            f'<div class="hx-d3" style="--i:1"><div class="hx-cont ppr e1" style="position:relative"><div class="tx"><small>이어 쓰기</small><b>제2장 · 연회 다음 날</b></div><span class="go">{ic("pen", 14)}</span></div></div>'
            f'<div class="hx-d3" style="--i:2"><div class="hx-srch">{ic("search", 13)}이름 · 본문 찾기</div></div></div>')
    rows = [("원고", "4장", "4"), ("인물", "리안 · 에드먼드 그레이 · 마거릿", "6"), ("장소", "동쪽 회랑 · 왕궁 연회장", "5"), ("용어", "실버리움", "3"), ("사건", "은 식기 도난", "1")]
    right = (f'<div class="hx-ov" style="top:66px;left:310px;right:24px">' + "".join(
        f'<div class="hx-d3" style="--i:{i + 3}"><div class="hx-rows" style="margin-top:0"><div class="r"><b>{a}</b><span>{b}</span><em>{c}</em></div></div></div>' for i, (a, b, c) in enumerate(rows)) + "</div>")
    B = (layer('<div class="hx-paper0"></div>', 0, "z0") + layer(f'<div class="hx-d1 hx-fill"><div class="hx-rose slow" style="left:30%">{use("sy-rose", 430, 430)}</div></div>', 1, "z1")
         + layer(f'<div class="hx-d2 hx-fill">{cone("50%", "80%", "90%", "16deg", "rgba(255,240,210,.55)")}{dust(30, .5, .4, "150,120,80")}</div>', 2, "z2")
         + layer(left + right, 3, "z3")
         + layer(f'<div class="hx-d5 hx-fill"><div class="hx-top" style="top:6px">{top("개요", "menu", [("search", "", ""), ("more", "", "")]).split(">", 1)[1]}<span class="hx-fab">{ic("plus", 20)}</span></div>', 5, "z5"))
    A = (layer('<div class="hx-paper0"></div>', 0) + layer(f'<div class="hx-ov" style="top:60px"><div class="k">서재</div><h4>진행 중 프로젝트 3</h4></div>', 3))
    body = (f'<div class="hx-fill hx-3d" data-hxhex><div class="hx-scA hx-fill">{A}</div><div class="hx-scB hx-fill" style="visibility:hidden">{B}</div></div>' + curtain())
    f = wide(body, "brass", False, label="펼친 화면 · 막이 걷힘 — 무대가 넓으면 막도 넓게",
             sub="같은 길이 · 같은 곡선. 펼친 화면에서는 왼쪽 판(이름 · 이어 쓰기)이 먼저, 오른쪽 분류 목록이 50ms씩 뒤따름. 「열기」를 눌러 보세요.")
    f = f.replace('<figure class="pf wide">', f'<figure class="pf wide hx hx-n1" data-hx="n1">', 1).replace('class="ph ', 'class="ph live ', 1)
    b = btn("open", "열기", True) + btn("back", "뒤로")
    return f.replace("</figcaption>", f'<div class="hx-ctl">{b}<button type="button" data-hxp="slow" aria-pressed="false">3배 느리게</button></div><div class="hx-tl" aria-hidden="true"></div><div class="hx-tll"></div></figcaption>', 1)


# ───────────────────────── JS ─────────────────────────
JS = r"""
(() => {
  const D = __DATA__, MARKL = __MARKL__;
  const rmOn = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sg = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, t) => a + (b - a) * t;
  const bez = (x1, y1, x2, y2) => (x) => { let t = x; for (let i = 0; i < 8; i++) { const cx = 3 * x1 * t * (1 - t) ** 2 + 3 * x2 * t * t * (1 - t) + t ** 3 - x; const d = 3 * x1 * (1 - t) ** 2 + 6 * (x2 - x1) * t * (1 - t) + 3 * (1 - x2) * t * t; if (Math.abs(d) < 1e-6) break; t -= cx / d; t = cl(t); } return 3 * y1 * t * (1 - t) ** 2 + 3 * y2 * t * t * (1 - t) + t ** 3; };
  const STD = bez(.2, 0, 0, 1), DEC = bez(.05, .7, .1, 1), ACC = bez(.3, 0, .8, .15), STG = bez(.65, 0, .35, 1);
  // 스프링(질량 1) — ms → 값(0→1), 1ms 간격 표
  const spring = (z, k) => { const w = Math.sqrt(k), xs = [0]; let x = 0, v = 0; for (let i = 1; i <= 2000; i++) { for (let j = 0; j < 4; j++) { const a = -2 * z * w * v - k * (x - 1); v += a / 4000; x += v / 4000; } xs.push(x); } return (ms) => ms <= 0 ? 0 : xs[Math.min(2000, Math.round(ms))]; };
  const SP_CYL = spring(.55, 800), SP_MRG = spring(.8, 380), SP_TCK = spring(.6, 2500);
  const hs = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const $ = (f, s) => f.querySelector(s), $$ = (f, s) => [...f.querySelectorAll(s)];

  // ── 색: 지금 앱 셰이더는 #rrggbb만 읽음 → 휴대폰 바탕(해석된 색)을 그릇에 hex로 ──
  const hex = (c) => { const m = c.match(/[\d.]+/g); if (!m) return '#111111'; return '#' + m.slice(0, 3).map((v) => (+v | 0).toString(16).padStart(2, '0')).join(''); };
  const syncHex = () => document.querySelectorAll('.hx [data-hxhex]').forEach((h) => { const ph = h.closest('.ph'); const cs = getComputedStyle(ph);
    h.style.setProperty('--bg', hex(cs.backgroundColor)); const pb = document.createElement('i'); pb.style.color = 'var(--pr)'; h.appendChild(pb); h.style.setProperty('--prim', hex(getComputedStyle(pb).color)); pb.remove(); });
  syncHex();

  // ── 지금 앱(LQ2) 보기에 진행값 넘기기 ──
  const L = () => (typeof LQ2 !== 'undefined' && LQ2) ? LQ2 : null;
  const viewOf = (el) => { const l = L(); return l && el ? l.views.find((v) => v.el === el) : null; };
  const kick = () => { const l = L(); if (l) l.freeze('.hx-kick-none', null); };
  const lqAt = (cv, t) => { const v = viewOf(cv); if (!v) return false; v.freeze = t; v.an = {}; v.dirty = true; kick(); return true; };

  // ── 밀랍 봉인(GLX 'seal' 셰이더를 직접) ──
  const seals = new Map();
  const drawSeal = (cv, t, b) => {
    seals.set(cv, [t, b]);
    if (typeof GLX === 'undefined' || !GLX || GLX.lost) return true;
    const r = cv.getBoundingClientRect(); if (r.width < 2) return true;
    const d = Math.min(devicePixelRatio || 1, 1.5), w = Math.max(2, Math.round(cv.offsetWidth * d)), h = Math.max(2, Math.round(cv.offsetHeight * d));
    const paper = hex(getComputedStyle(cv.parentElement).backgroundColor);
    const src = GLX.draw('seal', w, h, { uT: t, uB: b, uAlb: GLX.lin('#8b1e2b'), uSpec: GLX.lin(MARKL), uMet: .06, uPaper: GLX.lin(paper), uEmb: 1, uZoom: 1.42, uQs: 4 });
    if (!src) return false;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    const g = cv.getContext('2d'); g.clearRect(0, 0, w, h); g.drawImage(src, 0, src.height - h, w, h, 0, 0, w, h); cv.classList.add('on'); return true;
  };
  const sealRetry = (cv, n = 90) => { const [t, b] = seals.get(cv) || [1, 0]; if (!drawSeal(cv, t, b) && n > 0) requestAnimationFrame(() => sealRetry(cv, n - 1)); };

  // ── 공통 진행기: 칸마다 tracks[이름] = { ms, run(f, p) } ──
  const FX = {}, ST = new WeakMap();
  const st = (f) => { let s = ST.get(f); if (!s) { s = { raf: 0, track: null, step: 0, slow: 1 }; ST.set(f, s); } return s; };
  const tl = (f, name) => { const el = $(f, '.hx-tl'); if (!el) return; const tr = D[f.dataset.hx].tracks[name]; if (!tr) return;
    el.innerHTML = tr.segs.map(([ms, lab]) => `<span style="flex:${ms}" title="${lab} ${ms}ms">${lab}</span>`).join('') + '<i class="pp"></i>'; el.dataset.tr = name; };
  const pp = (f, p) => { const i = $(f, '.hx-tl .pp'); if (i) i.style.left = (p * 100).toFixed(2) + '%'; };
  const say = (f, t) => { const el = $(f, '.hx-tll'); if (el) el.textContent = t; };
  const fadeIn = (el, ms = 150) => el && el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: ms, easing: 'linear' });
  const play = (f, name) => {
    const fx = FX[f.dataset.hx], tr = fx && fx.tracks[name]; if (!tr) return; const s = st(f), dd = D[f.dataset.hx].tracks[name];
    cancelAnimationFrame(s.raf); if (s.track !== name || $(f, '.hx-tl')?.dataset.tr !== name) tl(f, name); s.track = name; s.step = 0;
    fx.before?.(f, name);
    if (rmOn()) { tr.run(f, 1, true); fx.rm ? fx.rm(f, name) : fadeIn($(f, '.scr')); pp(f, 1); say(f, `동작 줄이기 — 끝 그림으로 150ms`); fx.after?.(f, name); return; }
    const ms = dd.ms * s.slow, t0 = performance.now(); say(f, `${dd.ms}ms${s.slow > 1 ? ' × 3(느리게)' : ''}`);
    const tick = (now) => { const p = cl((now - t0) / ms); tr.run(f, p); pp(f, p); if (p < 1) s.raf = requestAnimationFrame(tick); else fx.after?.(f, name); };
    s.raf = requestAnimationFrame(tick);
  };
  // 한 단계씩: 지금 보이는 트랙(없으면 첫 트랙)의 단계 경계에서 멈춤
  const step = (f) => {
    const fx = FX[f.dataset.hx], s = st(f), name = fx.stepTrack ? fx.stepTrack(f) : (s.track && fx.tracks[s.track] ? s.track : Object.keys(fx.tracks)[0]), dd = D[f.dataset.hx].tracks[name];
    if ($(f, '.hx-tl')?.dataset.tr !== name) tl(f, name);
    let bs = dd.steps; if (!bs) { bs = [0]; let a = 0; dd.segs.forEach(([m]) => { a += m; bs.push(a / dd.ms); }); }
    cancelAnimationFrame(s.raf); if (s.track !== name) s.step = 0; s.track = name;
    s.step = (s.step + 1) % bs.length; const p = bs[s.step];
    fx.before?.(f, name, true); fx.tracks[name].run(f, p); pp(f, p);
    let lab = ''; { let a = 0; for (const [m, l] of dd.segs) { if (p * dd.ms <= a + m + .5) { lab = l; break; } a += m; } }
    say(f, `${s.step}/${bs.length - 1} · ${Math.round(p * dd.ms)}ms${lab && p < 1 && p > 0 ? ' · ' + lab : p >= 1 ? ' · 끝' : ' · 처음'}`);
  };

  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-hxp]'); if (!b) return; const f = b.closest('[data-hx]'); if (!f) return; const a = b.dataset.hxp, fx = FX[f.dataset.hx]; if (!fx) return;
    e.preventDefault();
    if (a === 'slow') { const s = st(f); s.slow = s.slow > 1 ? 1 : 3; b.setAttribute('aria-pressed', s.slow > 1 ? 'true' : 'false'); return; }
    if (a === 'step') { step(f); return; }
    if (fx.act && fx.act(f, a, b) !== false) return;
    play(f, a);
  });

  // ═════ ① 장 넘기기 물결 · 수은 막 ═════
  FX.c1 = {
    kind: (f) => f.dataset.kind || 'wave',
    host: (f) => $(f, FX.c1.kind(f) === 'wave' ? '.hx-wave' : '.hx-veil'),
    act(f, a) { if (a.startsWith('kind:')) { f.dataset.kind = a.slice(5); const w = a.endsWith('wave');
        $(f, '.hx-wave').classList.toggle('hx-off', !w); $(f, '.hx-veil').classList.toggle('hx-off', w);
        $$(f, '[data-hxp^="kind:"]').forEach((x) => x.setAttribute('aria-pressed', x === arguments[2] ? 'true' : 'false'));
        lqAt($(FX.c1.host(f), 'canvas.lqo'), 0); tl(f, (w ? 'wave' : 'veil') + '_f'); pp(f, 0); say(f, ''); st(f).track = null; return true; }
      if (a === 'fwd' || a === 'back') { play(f, (FX.c1.kind(f) === 'wave' ? 'wave' : 'veil') + (a === 'fwd' ? '_f' : '_b')); return true; } return false; },
    stepTrack: (f) => (FX.c1.kind(f) === 'wave' ? 'wave' : 'veil') + '_f',
    rm(f, name) { const h = FX.c1.host(f); fadeIn($(h, name.endsWith('_f') ? '.trB' : '.trA')); },
    tracks: {
      wave_f: { run: (f, p) => FX.c1.set(f, '.hx-wave', p) }, wave_b: { run: (f, p) => FX.c1.set(f, '.hx-wave', 1 - p) },
      veil_f: { run: (f, p) => FX.c1.set(f, '.hx-veil', p) }, veil_b: { run: (f, p) => FX.c1.set(f, '.hx-veil', 1 - p) },
    },
    set(f, sel, t) { const h = $(f, sel); h.classList.toggle('hx-atB', t >= .5); if (!lqAt($(h, 'canvas.lqo'), t)) $(h, '.trB').style.clipPath = t > .5 ? 'none' : ''; },
  };

  // ═════ ② 기밀 서고 — 봉인 → 검은 태양 ═════
  FX.c2 = {
    rm(f, name) { fadeIn($(f, name === 'open' ? '.trB' : '.trA')); },
    sun(f, t) { const h = $(f, '.hx-sun'); h.classList.toggle('hx-atB', t >= .5); if (!lqAt($(h, 'canvas.lqo'), t)) $(h, '.trB').style.clipPath = t > .5 ? 'none' : ''; },
    tracks: {
      open: { run(f, p) { const ms = p * 2000; drawSeal($(f, 'canvas.hx-seal'), 1, cl(ms / 1100)); FX.c2.sun(f, sg(ms, 1100, 2000)); } },
      lock: { run(f, p) { const ms = p * 2150; FX.c2.sun(f, 1 - sg(ms, 0, 650)); drawSeal($(f, 'canvas.hx-seal'), ms < 650 ? 0 : sg(ms, 650, 2150), 0); } },
    },
  };

  // ═════ ③ 순간 넷 ═════
  const MOD = { save: 900, link: 900, clue: 700, splash: 1600 };
  const mo = (f, id, t) => { const h = $(f, `.lqm6[data-mo="${id}"]`); if (!h) return; h.classList.remove('gone'); if (!lqAt($(h, 'canvas.lqo'), t)) h.classList.toggle('done', t > .75); };
  FX.c3 = {
    rm(f, name) { if (name === 'all') ['save', 'link', 'clue'].forEach((id) => fadeIn($(f, `.lqm6[data-mo="${id}"]`))); else if (name !== 'splash') fadeIn($(f, `.lqm6[data-mo="${name}"]`)); },
    act(f, a) { if (a === 'reset') { ['save', 'link', 'clue'].forEach((id) => mo(f, id, 0)); $(f, '.hx-spl').style.opacity = 0; pp(f, 0); say(f, ''); return true; } return false; },
    tracks: {
      save: { run: (f, p) => mo(f, 'save', p) }, link: { run: (f, p) => mo(f, 'link', p) }, clue: { run: (f, p) => mo(f, 'clue', p) },
      splash: { run(f, p) { const ms = p * 1950, s = $(f, '.hx-spl'); if (rmOn()) { s.style.opacity = 0; return; } mo(f, 'splash', cl(ms / 1600)); s.style.opacity = (1 - ACC(sg(ms, 1600, 1950))).toFixed(3); } },
      all: { run(f, p) { const ms = p * 3000; mo(f, 'save', sg(ms, 0, 900)); mo(f, 'link', sg(ms, 1150, 2050)); mo(f, 'clue', sg(ms, 2300, 3000)); } },
    },
  };

  // ═════ ④ 사건 해결 — 금 리본(3D) + 해결 ═════
  FX.c4 = {
    rib: (f) => viewOf($(f, '.st6 canvas')),
    act(f, a) { if (a === 'reset') { $(f, '.hx-band').style.opacity = 0; $(f, '.hx-snk').style.opacity = 0; $(f, '.hx-doc .done').style.opacity = 0; const v = FX.c4.rib(f); if (v) v.still = true; pp(f, 0); say(f, ''); return true; } return false; },
    rm(f) { $(f, '.hx-band').style.opacity = 0; fadeIn($(f, '.hx-snk')); fadeIn($(f, '.hx-doc .done')); },
    after(f) { const v = FX.c4.rib(f); if (v) v.still = true; },
    tracks: { solve: { run(f, p, rmj) { const ms = p * 2150, band = $(f, '.hx-band');
      $(f, '.hx-snk').style.opacity = DEC(sg(ms, 200, 420)).toFixed(3); $(f, '.hx-doc .done').style.opacity = sg(ms, 1800, 2150).toFixed(3);
      if (rmj) { band.style.opacity = 0; return; }
      band.style.opacity = (sg(ms, 0, 120) * (1 - ACC(sg(ms, 1800, 2150)))).toFixed(3);
      const v = FX.c4.rib(f); if (v) { v.still = p >= 1; v.an = { m: { t0: performance.now() - Math.min(ms, 1800), dur: 1800 } }; v.dirty = true; kick(); }
      mo(f, 'solve', sg(ms, 0, 900)); } } },
  };

  // ═════ ⑤ 막이 걷힘 ═════
  const curt = (f, closeK, gatherK, outK, valK) => {   // closeK 0 = 밖 · 1 = 가운데 닫힘 / gatherK 1 = 옆으로 접혀 모임 / outK 1 = 화면 밖
    const W = $(f, '.ph').offsetWidth;
    [['.hx-cp.l', -1], ['.hx-cp.r', 1]].forEach(([s, d]) => { const el = $(f, s); if (!el) return;
      const sx = mix(mix(.55, 1, closeK), .14, gatherK), tx = d * (mix(1.02, 0, closeK) + outK * .2) * 100;
      el.style.transform = `translateX(${tx.toFixed(2)}%) scaleX(${sx.toFixed(4)})`; });
    $(f, '.hx-val').style.transform = `translateY(${(-104 * (1 - valK)).toFixed(2)}%)`;
    $$(f, '.hx-tie').forEach((t) => { t.style.opacity = (gatherK * (1 - outK * 3)).toFixed(3); });
  };
  const depth = (f, ms, on) => {   // 막 뒤 무대 — 깊이 순서
    const k = (a, b) => on ? sg(ms, a, b) : 1;
    $$(f, '.hx-scB .hx-d1').forEach((e) => e.style.opacity = STD(k(520, 800)).toFixed(3));
    $$(f, '.hx-scB .hx-d2').forEach((e) => e.style.opacity = STD(k(600, 900)).toFixed(3));
    $$(f, '.hx-scB .hx-d3').forEach((e) => { const i = +e.style.getPropertyValue('--i'), q = DEC(k(650 + 50 * i, 1030 + 50 * i)); e.style.opacity = q.toFixed(3); e.style.transform = `translateY(${(12 * (1 - q)).toFixed(2)}px) scale(${(.985 + .015 * q).toFixed(4)})`; });
    $$(f, '.hx-scB .hx-d5').forEach((e) => e.style.opacity = STD(k(1050, 1300)).toFixed(3));
  };
  FX.n1 = {
    rm(f, name) { fadeIn($(f, name === 'open' ? '.hx-scB' : '.hx-scA')); },
    before(f) { f.querySelectorAll('.hx-scA, .hx-scB').forEach((e) => e.style.opacity = 1); },
    tracks: {
      open: { run(f, p, rmj) { const ms = p * 1400;
        if (rmj) { curt(f, 0, 0, 0, 0); $(f, '.hx-scA').style.visibility = 'hidden'; $(f, '.hx-scB').style.visibility = ''; depth(f, 1400, false); $(f, '.hx-ttl').style.opacity = 0; return; }
        const c = ACC(sg(ms, 0, 380)), g = STG(sg(ms, 500, 1175)), o = ACC(sg(ms, 1175, 1400));
        curt(f, c, g, o, mix(c, 1, 0) * (1 - o));
        $(f, '.hx-ttl').style.opacity = (sg(ms, 200, 380) * (1 - sg(ms, 560, 760))).toFixed(3);
        $(f, '.hx-scA').style.visibility = ms >= 440 ? 'hidden' : ''; $(f, '.hx-scB').style.visibility = ms >= 440 ? '' : 'hidden';
        depth(f, ms, true); } },
      back: { run(f, p, rmj) { const ms = p * 1130;
        if (rmj) { curt(f, 0, 0, 0, 0); $(f, '.hx-scA').style.visibility = ''; $(f, '.hx-scB').style.visibility = 'hidden'; return; }
        const c = ACC(sg(ms, 0, 450)), g = STG(sg(ms, 530, 1000)), o = ACC(sg(ms, 1000, 1130));
        curt(f, c, g, o, c * (1 - o)); $(f, '.hx-ttl').style.opacity = 0;
        $(f, '.hx-scA').style.visibility = ms >= 490 ? '' : 'hidden'; $(f, '.hx-scB').style.visibility = ms >= 490 ? 'hidden' : ''; depth(f, 1400, false); } },
    },
  };

  // ═════ ⑥ 기억 금고 ═════
  const tileFx = (f, set, u, out, seed) => {   // out = 흩어짐(0→1) · in = 모임(1→0)
    const ts = $$(f, `.hx-tiles.${set} .hx-tile`), px = 150, py = 170;
    ts.forEach((t, i) => { const c = i % 3, r = (i / 3) | 0, cx = 50 + c * 100, cy = 62 + r * 124, dx = cx - px + (hs(i + seed) - .5) * 60, dy = cy - py + (hs(i + seed + 7) - .5) * 60;
      const L = Math.hypot(dx, dy) || 1, k = out ? 1 : 1.6, tx = dx / L * (90 + 120 * hs(i + seed + 3)) * k, ty = dy / L * (90 + 120 * hs(i + seed + 5)) * k;
      const z = out ? -260 * u : 160 * u, rz = (hs(i + seed + 11) - .5) * 50 * u, rx = (hs(i + seed + 13) - .5) * 40 * u;
      t.style.transform = `perspective(700px) translate3d(${(tx * u).toFixed(1)}px,${(ty * u).toFixed(1)}px,${(z - (out ? 90 : 0)).toFixed(1)}px) rotateX(${rx.toFixed(1)}deg) rotateZ(${rz.toFixed(1)}deg) scale(${(1 - .35 * u).toFixed(3)})`;
      t.style.opacity = (out ? 1 - u : 1 - u).toFixed(3); });
  };
  const specks = (f, ms, a, b) => { $$(f, '.hx-sp').forEach((s, i) => { const u = STD(sg(ms, a + i * 12, b)), x0 = 30 + 240 * hs(i + 1), y0 = 120 + 380 * hs(i + 2), x1 = 40 + 220 * hs(i + 3), y1 = 90 + 330 * hs(i + 4);
      const x = mix(x0, x1, u), y = mix(y0, y1, u) - 30 * Math.sin(Math.PI * u); s.style.left = x.toFixed(1) + 'px'; s.style.top = y.toFixed(1) + 'px'; s.style.opacity = (Math.sin(Math.PI * sg(ms, a, b + 120)) * .9).toFixed(3); }); };
  const coalesce = (f, set, ms, a, seed) => { $$(f, `.hx-tiles.${set} .hx-tile`).forEach((t, i) => { const ord = (Math.abs((i % 3) - 1) + Math.abs(((i / 3) | 0) - 2)) * 22 + hs(i + seed) * 40, x = SP_MRG(ms - a - ord);
      const u = 1 - cl(x, 0, 1.2); const c = i % 3, r = (i / 3) | 0, sx = (hs(i + seed) - .5) * 260, sy = (hs(i + seed + 2) - .5) * 300 + (r - 2) * 40, sz = 120 + 80 * hs(i + seed + 4);
      const k = 1 - x;   // 넘침이 있으면 음수 — 살짝 지나쳤다 돌아옴
      t.style.transform = `perspective(700px) translate3d(${(sx * k).toFixed(1)}px,${(sy * k).toFixed(1)}px,${(sz * k).toFixed(1)}px) rotateZ(${((hs(i + seed + 6) - .5) * 70 * k).toFixed(1)}deg) scale(${(1 - .7 * k).toFixed(3)})`;
      t.style.opacity = cl(x * 2.2).toFixed(3); }); };
  FX.n2 = {
    show(f, A, B, ta, tb) { $(f, '.hx-A').style.visibility = A ? '' : 'hidden'; $(f, '.hx-B').style.visibility = B ? '' : 'hidden'; $(f, '.hx-tiles.a').style.visibility = ta ? 'visible' : 'hidden'; $(f, '.hx-tiles.b').style.visibility = tb ? 'visible' : 'hidden'; },
    rm(f, name) { fadeIn($(f, name === 'fwd' ? '.hx-B' : '.hx-A')); },
    act(f, a, b) { if (a === 'hit') { play(f, 'fwd'); return true; } return false; },
    tracks: {
      fwd: { run(f, p, rmj) { const ms = p * 950; const A = $(f, '.hx-A');
        if (rmj || p >= 1) { FX.n2.show(f, false, true, false, false); A.style.transform = ''; $$(f, '.hx-sp').forEach((s) => s.style.opacity = 0); return; }
        const r = ACC(sg(ms, 0, 220)); A.style.transform = `perspective(700px) translateZ(${(-90 * r).toFixed(1)}px)`; A.style.opacity = 1;
        FX.n2.show(f, ms < 200, false, ms >= 200, ms >= 420);
        tileFx(f, 'a', ACC(sg(ms, 200, 600)), true, 0); specks(f, ms, 300, 700); coalesce(f, 'b', ms, 420, 17); } },
      back: { run(f, p, rmj) { const ms = p * 700;
        if (rmj || p >= 1) { FX.n2.show(f, true, false, false, false); $(f, '.hx-A').style.transform = ''; $$(f, '.hx-sp').forEach((s) => s.style.opacity = 0); return; }
        FX.n2.show(f, false, false, ms >= 240, true); if (ms < 1) FX.n2.show(f, false, true, false, false);
        tileFx(f, 'b', ACC(sg(ms, 0, 380)), true, 17); specks(f, ms, 100, 500); coalesce(f, 'a', ms, 240, 3); } },
    },
  };

  // ═════ ⑦ 사고 공간 ═════
  FX.n3 = {
    pt: [152, 238],
    rm(f, name) { fadeIn($(f, name === 'in' ? '.hx-ml' : '.hx-mc')); },
    tracks: {
      in: { run(f, p, rmj) { const ms = p * 870, [x, y] = FX.n3.pt, ring = $(f, '.hx-ring'), ml = $(f, '.hx-ml'), mc = $(f, '.hx-mc'), dot = $(f, '.hx-pdot');
        ring.style.left = x + 'px'; ring.style.top = y + 'px';
        const a = rmj ? 1 : sg(ms, 0, 120), r = rmj ? 1 : DEC(sg(ms, 120, 570)), g = rmj ? 1 : STD(sg(ms, 120, 570));
        $(ring, '.arc').setAttribute('stroke-dashoffset', (1 - a).toFixed(3)); ring.style.opacity = rmj ? 0 : (Math.min(1, a * 3) * (1 - sg(ms, 300, 570))).toFixed(3);
        ml.style.opacity = 1; ml.style.clipPath = `circle(${(r * 720).toFixed(1)}px at ${x}px ${y}px)`;
        mc.style.filter = `grayscale(${g.toFixed(3)})`; mc.style.opacity = (1 - .5 * g).toFixed(3);
        dot.style.opacity = (rmj ? 1 : DEC(sg(ms, 420, 700))).toFixed(3); dot.style.transform = `scale(${(rmj ? 1 : .4 + .6 * DEC(sg(ms, 420, 700))).toFixed(3)})`;
        f.classList.toggle('hx-mind', p > .5); } },
      out: { run(f, p) { const ml = $(f, '.hx-ml'), mc = $(f, '.hx-mc'), q = STD(p);
        ml.style.opacity = (1 - q).toFixed(3); mc.style.filter = `grayscale(${(1 - q).toFixed(3)})`; mc.style.opacity = (.5 + .5 * q).toFixed(3); $(f, '.hx-pdot').style.opacity = (1 - q).toFixed(3); $(f, '.hx-ring').style.opacity = 0;
        if (p >= 1) { ml.style.clipPath = 'circle(0 at 50% 50%)'; ml.style.opacity = 1; mc.style.filter = ''; f.classList.remove('hx-mind'); } } },
    },
    rmFix: true,
  };
  // 길게 누르기(380ms) → 들어가기 / 들어가 있을 때 아무 데나 → 돌아오기
  // 시안에서는 눌러서(앱에서는 길게 눌러) 들어가기 — 누른 자리에서 원이 퍼짐. 들어가 있으면 아무 데나 눌러 돌아옴
  document.querySelectorAll('.hx-n3 .ph').forEach((ph) => { const f = ph.closest('[data-hx]'); let wasIn = false;
    ph.addEventListener('pointerdown', () => { wasIn = f.classList.contains('hx-mind'); if (wasIn) play(f, 'out'); });
    ph.addEventListener('click', (e) => { if (wasIn || f.classList.contains('hx-mind')) return; const c = e.target.closest('.hx-hold'); if (!c) return;
      const r = ph.getBoundingClientRect(), s = r.width / ph.offsetWidth; FX.n3.pt = [Math.round((e.clientX - r.left) / s), Math.round((e.clientY - r.top) / s)]; play(f, 'in'); }); });

  // ═════ ⑧ 리볼버 실린더 ═════
  const NM = __CHAPS__;
  FX.n4 = {
    ang: -60, idx: 1, from: -60,
    setA(f, a) { $(f, '.hx-cyl').style.transform = `rotate(${a.toFixed(2)}deg)`; },
    page(f, from, to, ms, rmj) { $$(f, '.hx-pgi').forEach((pg) => { const i = +pg.dataset.i; if (i !== from && i !== to) { pg.style.visibility = 'hidden'; pg.style.opacity = 0; return; }
        pg.style.visibility = ''; if (from === to) { pg.style.opacity = 1; pg.style.transform = ''; return; }
        if (i === from) { const u = rmj ? 1 : ACC(sg(ms, 0, 150)); pg.style.opacity = (1 - u).toFixed(3); pg.style.transform = `translateY(${(-14 * u).toFixed(1)}px)`; }
        else { const u = rmj ? 1 : DEC(sg(ms, 120, 420)); pg.style.opacity = u.toFixed(3); pg.style.transform = `translateY(${(14 * (1 - u)).toFixed(1)}px)`; } });
      $(f, '.hx-cno').textContent = NM[to][0] === '+' ? '새' : (to + 1); $(f, '.hx-cnm').textContent = NM[to][1]; },
    go(f, d) { const n = FX.n4, s = st(f); n.from = n.ang; n.fromI = n.idx; n.idx = (n.idx + d + 6) % 6; n.ang -= d * 60; },
    rm(f) { fadeIn($(f, `.hx-pgi[data-i="${FX.n4.idx}"]`)); },
    before(f, name, stepping) { if (!stepping || st(f).step === 1) FX.n4.go(f, name === 'prev' ? -1 : 1); },
    tracks: {},
  };
  ['next', 'prev'].forEach((k) => { FX.n4.tracks[k] = { run(f, p, rmj) { const n = FX.n4, ms = p * 420, x = rmj ? 1 : SP_CYL(ms);
    n.setA(f, mix(n.from, n.ang, x)); const rc = rmj ? 0 : Math.sin(Math.PI * sg(ms, 0, 60)) * 1.5; $(f, '.hx-cylw').style.transform = `translateY(${(-rc).toFixed(2)}px)`;
    n.page(f, n.fromI, n.idx, ms, rmj); } }; });
  // 끌어 돌리기(흐름 변경 후보): 세로로 끌면 돌고, 놓으면 속도를 이어받아 가장 가까운 칸으로 스프링
  document.querySelectorAll('.hx-n4 .hx-cylw').forEach((w) => { const f = w.closest('[data-hx]'); let on = false, y0 = 0, a0 = 0, last = [], raf = 0;
    w.addEventListener('pointerdown', (e) => { on = true; w.setPointerCapture(e.pointerId); w.classList.add('drag'); cancelAnimationFrame(st(f).raf); cancelAnimationFrame(raf); y0 = e.clientY; a0 = FX.n4.ang; last = [[performance.now(), a0]]; });
    w.addEventListener('pointermove', (e) => { if (!on) return; const s = w.getBoundingClientRect().height / w.offsetHeight, a = a0 - (e.clientY - y0) / s * 1.1; FX.n4.setA(f, a); FX.n4.cur = a; last.push([performance.now(), a]); if (last.length > 5) last.shift(); });
    const up = () => { if (!on) return; on = false; w.classList.remove('drag'); const n = FX.n4, a = n.cur ?? n.ang; const [t1, a1] = last[0], [t2, a2] = last[last.length - 1]; const vel = (a2 - a1) / Math.max(16, t2 - t1) * 1000;
      const proj = a + vel * .12, tgt = Math.round(proj / 60) * 60, fromI = n.idx; n.idx = ((Math.round(-tgt / 60) % 6) + 6) % 6; n.ang = tgt;
      if (rmOn()) { n.setA(f, tgt); n.page(f, fromI, n.idx, 420, true); return; }
      // 속도를 이어받는 스프링(ζ0.55 · k800)
      let x = a, v = vel, t0 = performance.now(), prev = t0; const k = 800, z = .55, w0 = Math.sqrt(k);
      const tick = (now) => { const dt = Math.min(.032, (now - prev) / 1000); prev = now; for (let i = 0; i < 4; i++) { const acc = -2 * z * w0 * v - k * (x - tgt); v += acc * dt / 4; x += v * dt / 4; }
        n.setA(f, x); n.page(f, fromI, n.idx, Math.min(420, now - t0), false); if (Math.abs(x - tgt) > .05 || Math.abs(v) > .5) raf = requestAnimationFrame(tick); else { n.setA(f, tgt); n.page(f, n.idx, n.idx, 420, false); } };
      raf = requestAnimationFrame(tick); say(f, `끌기 — 놓을 때 속도 ${vel.toFixed(0)}°/초를 이어받아 ${Math.round(-tgt / 60) % 6 + 1}번째 칸으로`); };
    w.addEventListener('pointerup', up); w.addEventListener('pointercancel', up); });

  // ═════ ⑨ 노트 펼치기 ═════
  FX.n5 = {
    set(f, th, scr, rows) { const s = cl((th + 118) / 118);
      $(f, '.hx-nb').style.transform = `perspective(900px) rotateY(${th.toFixed(2)}deg)`;
      $(f, '.hx-nbf .sh').style.opacity = (.42 * (1 - s)).toFixed(3);   // 빛(왼쪽 위)을 등질수록 어두움 — 단조
      const sh = $(f, '.hx-nbsh'); sh.style.opacity = (s <= .02 ? 0 : mix(.12, .55, s)).toFixed(3); sh.style.transform = `scaleX(${mix(1.55, 1.02, s).toFixed(3)})`; sh.style.filter = `blur(${mix(16, 5, s).toFixed(1)}px)`;
      const sc = $(f, '.hx-scrim'); sc.style.opacity = scr.toFixed(3); sc.classList.toggle('on', scr > .5);
      $(f, '.hx-nbw').style.pointerEvents = s > .9 ? 'auto' : 'none'; $(f, '.hx-nbw').style.visibility = s <= .002 ? 'hidden' : '';
      $$(f, '.hx-nbf .hx-nbr').forEach((r, i) => { const q = rows(i); r.style.opacity = q.toFixed(3); r.style.transform = `translateX(${(-8 * (1 - q)).toFixed(1)}px)`; }); },
    rm(f, name) { fadeIn($(f, name === 'open' ? '.hx-nbw' : '.hx-fill')); },
    tracks: {
      open: { run(f, p, rmj) { const ms = p * 620; if (rmj) { FX.n5.set(f, 0, 1, () => 1); return; }
        const n = $$(f, '.hx-nbf .hx-nbr').length;
        FX.n5.set(f, mix(-118, 0, STD(sg(ms, 0, 450))), STD(sg(ms, 0, 300)), (i) => { const g = Math.min(5, Math.floor(i * 6 / n)); return DEC(sg(ms, 300 + g * 40, 420 + g * 40)); }); } },
      close: { run(f, p, rmj) { const ms = p * 450; if (rmj) { FX.n5.set(f, -118, 0, () => 1); return; } FX.n5.set(f, mix(0, -118, ACC(sg(ms, 0, 450))), 1 - STD(sg(ms, 0, 450)), () => 1); } },
    },
  };

  // ═════ ⑩ 보관 금빛 ═════
  FX.n6 = {
    rm(f, name) { fadeIn($(f, name === 'arch' ? '.hx-rb' : '.hx-r1')); },
    act(f, a) { if (a === 'arch' && st(f).archived) return true; if (a === 'undo' && !st(f).archived) return true; return false; },
    after(f, name) { st(f).archived = name === 'arch'; },
    tracks: {
      arch: { run(f, p, rmj) { const ms = rmj ? 1000 : p * 1000, r = $(f, '.hx-r1'), H = r.offsetHeight + 9;
        const g = STD(sg(ms, 0, 300)), s = STG(sg(ms, 120, 570)), fold = STD(sg(ms, 600, 900));
        r.style.setProperty('--g', g.toFixed(3)); r.style.opacity = (1 - fold).toFixed(3); r.style.transform = `scale(${(1 - .015 * g).toFixed(4)}) scaleY(${(1 - .25 * fold).toFixed(3)})`;
        $(r, '.hx-ash').style.opacity = (1 - g).toFixed(3);
        const W = r.offsetWidth, sw = $(r, '.hx-sw i'), sl = $(r, '.hx-sw b'), on = !rmj && ms > 120 && ms < 570;
        sw.style.opacity = on ? '1' : '0'; sl.style.opacity = on ? '1' : '0'; sw.style.transform = `translateX(${mix(-100, W + 10, s).toFixed(1)}px)`; sl.style.transform = `translateX(${mix(-80, W + 10, s).toFixed(1)}px)`;
        const ck = $(r, '.hx-ck'), c = rmj ? 1 : SP_TCK(ms - 420); ck.style.opacity = cl(c * 2).toFixed(3); ck.style.transform = `scale(${(.3 + .7 * c).toFixed(3)})`;
        $(f, '.hx-rb').style.transform = `translateY(${(-H * fold).toFixed(1)}px)`;
        const n = rmj ? 1 : SP_TCK(ms - 850); $(f, '.hx-cnt .w').style.transform = `translateY(${(-14 * n).toFixed(2)}px)`;
        const sk = $(f, '.hx-snk'); sk.style.opacity = DEC(sg(ms, 880, 1000)).toFixed(3); sk.style.pointerEvents = ms > 900 ? 'auto' : 'none'; sk.style.transform = `translateY(${(10 * (1 - DEC(sg(ms, 880, 1000)))).toFixed(1)}px)`; } },
      undo: { run(f, p, rmj) { const ms = rmj ? 450 : p * 450, r = $(f, '.hx-r1'), H = r.offsetHeight + 9, q = STD(sg(ms, 0, 450)), sk = $(f, '.hx-snk');
        sk.style.opacity = (1 - q).toFixed(3); sk.style.pointerEvents = 'none';
        $(f, '.hx-rb').style.transform = `translateY(${(-H * (1 - q)).toFixed(1)}px)`; r.style.opacity = q.toFixed(3); r.style.transform = `scaleY(${(.75 + .25 * q).toFixed(3)})`;
        r.style.setProperty('--g', (1 - q).toFixed(3)); $(r, '.hx-ash').style.opacity = q.toFixed(3); $(r, '.hx-ck').style.opacity = 0;
        $(f, '.hx-cnt .w').style.transform = `translateY(${(-14 * (1 - SP_TCK(ms))).toFixed(2)}px)`; } },
    },
  };

  // ── 처음 상태 · 진행 막대 · 테마 바뀜 ──
  const init = () => {
    syncHex();
    document.querySelectorAll('.hx [data-hx], [data-hx].hx').forEach((f) => { const d = D[f.dataset.hx]; if (!d) return; tl(f, d.show); pp(f, 0); });
    document.querySelectorAll('[data-hx="c1"]').forEach((f) => { const b = $(f, '[data-hxp="kind:wave"]'); b && b.setAttribute('aria-pressed', 'true'); });
    document.querySelectorAll('[data-hx="c3"]').forEach((f) => ['save', 'link', 'clue'].forEach((id) => mo(f, id, 0)));
    document.querySelectorAll('[data-hx="c4"]').forEach((f) => { const v = FX.c4.rib(f); if (v) v.still = true; });
    document.querySelectorAll('[data-hx="n1"]').forEach((f) => curt(f, 0, 0, 0, 0));
    document.querySelectorAll('[data-hx="n4"]').forEach((f) => FX.n4.setA(f, FX.n4.ang));
    document.querySelectorAll('[data-hx="n5"]').forEach((f) => FX.n5.set(f, -118, 0, () => 1));
    document.querySelectorAll('[data-hx="n2"] .hx-hit.on').forEach((h) => { h.dataset.hxp = 'hit'; h.style.cursor = 'pointer'; });
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { sealRetry(e.target); io.unobserve(e.target); } }), { rootMargin: '200px' });
    document.querySelectorAll('.hx canvas.hx-seal').forEach((cv) => { seals.set(cv, [1, 0]); io.observe(cv); });
  };
  new MutationObserver(() => setTimeout(() => { syncHex(); window.dispatchEvent(new Event('resize')); seals.forEach((v, cv) => sealRetry(cv)); }, 40))
    .observe(document.body, { attributes: true, attributeFilter: ['data-ph', 'class'] });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
"""


def script():
    chaps = [[n, t] for n, t, _b in CHAPS]
    return ("<script>" + JS.replace("__DATA__", json.dumps(DATA, ensure_ascii=False)).replace("__MARKL__", json.dumps(_TOK["markL"]))
            .replace("__CHAPS__", json.dumps(chaps, ensure_ascii=False)) + "</script>")


RIB_GUARD = ("<script>(()=>{if(!document.getElementById('lqRib')){const d=document.createElement('div');d.id='lqRib';d.hidden=true;"
             "d.style.display='none';d.innerHTML='<canvas aria-hidden=\"true\"></canvas>';document.currentScript.after(d);}})();</script>")


# ───────────────────────── 층 명세 · 전체 표 ─────────────────────────
LAY_N1 = [
    ("z0 무대 바닥", "개요 바탕(상아 #F2EEE5) + 결 두 겹", "빛 하나 — 위 가운데 스포트라이트(막 무대라 그림자는 아래로)", "없음", "<code>Modifier.background</code> + 결 <code>ImageShader</code>"),
    ("z1 무대 장식", "장미창 430px · 7%", "판에 새긴 선", "180초 한 바퀴 · 막이 걷힐 때 520–800ms에 처음 드러남", "<code>graphicsLayer { rotationZ; alpha }</code> — A"),
    ("z2 빛", "스포트 원뿔 · 빛 웅덩이 · 먼지 26", "스크린 섞기, 6px 흐림", "먼지 상승 · 600–900ms 드러남(밝기 단조 증가만)", "<code>Brush.sweepGradient</code> · 먼지 <code>Canvas</code>"),
    ("z3 종이", "이름 · 이어 쓰기 카드 · 찾기 · 분류 줄 다섯", "들림 e1, 떠오르며 0.985 → 1배", "650ms부터 50ms 간격, 380ms 강조 감속", "항목마다 <code>animateFloatAsState(delayMillis = 50 × i)</code>"),
    ("z4 막", "먹 벨벳 두 폭(주름 = 반복 그라디언트) · 위 장식띠 · 금 술 한 줄 · 금 고리 둘", "주름 위쪽이 밝음(빛 위) · 폭 가장자리 그림자 18px", "닫힘 380 가속 → 멈춤 120 → 접혀 모임 675 무대 곡선 → 빠짐 225", "두 <code>Box</code> <code>graphicsLayer { scaleX; translationX }</code> — 주름 그림은 비트맵 한 장"),
    ("z5 조작", "위 막대 · + 단추", "장식 0", "1050–1300ms 마지막에", "그대로"),
]
LAY_N2 = [
    ("z0 허공", "검은 금고 #09090B + 결", "위 가운데 스포트라이트 — 그림자 아래로", "없음", "배경"),
    ("z1 무대 장식", "천문 고리 240px · 12%", "새긴 선", "240초 한 바퀴", "<code>rotationZ</code> — A"),
    ("z2 빛", "스포트 원뿔 · 바닥 웅덩이 · 은 먼지 34", "스크린", "먼지 상승(늘 돎)", "<code>Canvas</code> 점 34"),
    ("z3 종이 조각", "앞 화면 · 다음 화면 스냅숏을 15조각(3 × 5)으로", "조각마다 깊이(z −350 ~ +200px)에 따라 작아짐 · 투명", "물러남 220 → 흩어짐 400 가속 → 엉김 스프링 ζ0.8 · k380(약 300ms) + 가운데부터 22ms 간격", "<code>rememberGraphicsLayer()</code> → <code>drawLayer</code> × 15 + <code>clipRect</code>"),
    ("z4 은 먼지 덩어리", "은 점 16 · 4px 번짐", "발광(작은 표식)", "흩어진 자리 → 다음 화면 자리로 모임", "<code>drawCircle</code> 16"),
    ("z5 조작", "위 막대(조각과 함께 움직임)", "—", "—", "스냅숏 안"),
]


def all_table():
    rows = [
        ("① 장 넘기기 물결", "지금 앱", "960 / 700", "대칭(0.4,0,0.2,1) · 세 박자", "150 교차 페이드", "<code>LiquidTransitionHost(PageWave)</code>", "D", "규칙 예외(넓은 은빛)"),
        ("① 수은 막", "지금 앱", "760 / 570", "대칭", "150 교차 페이드", "<code>LiquidTransitionHost(MercuryVeil)</code>", "D", "규칙 예외(넓은 은빛)"),
        ("② 밀랍 봉인 → 검은 태양", "지금 앱", "1100 + 900 / 650 + 1500", "선형 · 강조 감속 · 대칭", "끝 그림 150", "<code>WaxSeal</code> → <code>BlackSun</code>", "C + D", "진홍 밀랍(정해진 색)"),
        ("③ 저장 · 연결 · 새 단서", "지금 앱", "900 · 900 · 700", "강조 가속 → 감속 / 스프링", "끝 상태 150", "<code>SaveMoment</code> · <code>LinkMoment</code> · <code>ClueMoment</code>", "C", "—"),
        ("③ 스플래시 「C」", "지금 앱", "1600 + 350", "강조 감속 · 가속", "장면 없이 서재", "<code>SplashMoment</code>", "D", "—"),
        ("④ 사건 해결(금 리본)", "지금 앱", "1800 + 350(해결 900)", "강조 감속 · 가속", "띠 없이 알림만", "<code>CaseSolvedBand</code>", "D(3D)", "규칙 예외(금 띠)"),
        ("⑤ 막이 걷힘", "2판 새로", "1400 / 1130", "가속 → 멈춤 → 무대(0.65,0,0.35,1)", "150 교차 페이드", "두 Box <code>scaleX · translationX</code>", "A", "—"),
        ("⑥ 기억 금고로 들어가기", "2판 새로", "950 / 700", "가속 → 스프링 ζ0.8 · k380", "150 교차 페이드", "스냅숏 15조각 <code>drawLayer</code>", "A–B", "—"),
        ("⑦ 사고 공간 탈색", "2판 새로", "870 / 150", "강조 감속 · 표준", "탈색 즉시(원 퍼짐 없음)", "<code>ColorMatrix</code> + 원 <code>clipPath</code>", "C", "—"),
        ("⑧ 리볼버 실린더", "2판 새로", "420(스프링)", "스프링 ζ0.55 · k800 · 넘침 12.6%", "칸 즉시 + 글 150", "<code>Animatable.animateTo(spring, initialVelocity)</code>", "A", "끌기 = 흐름 변경 후보"),
        ("⑨ 노트 펼치기", "2판 새로", "620 / 450", "표준 · 강조 가속", "150 교차 페이드", "<code>rotationY</code> + <code>cameraDistance</code>", "A", "—"),
        ("⑩ 보관 금빛 한 번", "2판 새로", "1000 / 450", "표준 · 무대 · 스프링 ζ0.6 · k2500", "회색 즉시 · 금선 없음", "<code>offset { x }</code> + <code>ColorMatrix</code>", "A", "—"),
    ]
    head = "<tr><th>효과</th><th>구분</th><th>길이 ms(앞 / 뒤)</th><th>곡선</th><th>동작 줄이기</th><th>Compose</th><th>비용</th><th>꼬리표</th></tr>"
    body = "".join("<tr>" + "".join(f"<td>{'<i class=\"hx-k now\">지금 앱</i>' if c == '지금 앱' else '<i class=\"hx-k new\">2판 새로</i>' if c == '2판 새로' else c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="hx-all">{head}{body}</table>'


ITEMS = [c1(), c2(), c3(), c4(), n1(), n2(), n3(), n4(), n5(), n6()]

NOTES = ('<div style="margin-top:22px">' + wide_curtain() + "</div>"
         + '<h3 style="margin-top:24px">전체 명세 — 지금 앱 · 2판 새로</h3>' + all_table()
         + '<p class="note">비용 등급은 research/sp-motion-vfx.md 5.3절: <b>A</b> 계층 변환(사실상 무료) · <b>B</b> 경로 다시 그리기 · <b>C</b> 작은 면적 셰이더 · <b>D</b> 전체 화면 셰이더(전환 순간 ≤ 900ms만). '
           '2판 새 여섯은 모두 A–C — 지금 앱의 D 효과(물결 · 검은 태양 · 수은 막 · 리본)는 그대로 두고, 그 사이를 계층 변환으로 채웠다. 실시간 3D 무대는 이 절에서 금 리본 하나뿐(④).</p>'
         + '<h3 style="margin-top:22px">층 명세 — ⑤ 막이 걷힘</h3>' + lay_table(LAY_N1)
         + '<h3 style="margin-top:22px">층 명세 — ⑥ 기억 금고로 들어가기</h3>' + lay_table(LAY_N2)
         + '<p class="note"><b>참고안.</b> ⑤ 무대 막 — sp-motion-vfx E14(위 장식띠는 고정, 두 폭이 갈라짐) · 토큰 <code>stage.curtain.open/close</code> · <code>stage.hold</code>(트레일러 S2 「공개 직전 한 박」). '
           '⑥ 기억 금고 — sp-ls-and-mind-palace 「Floating Silver Dust = 먼지가 덩어리로 엉김」(흩어진 점이 한곳으로 모여 카드 하나로) · 트레일러 S1 「깨짐 → 방울이 흩어짐」(E2). '
           '⑦ 사고 공간 — 실버 팰리스 사고 공간 · 진급 무대의 탈색된 흰 · 라일락 선화 + 보라 한 점(sp-visual-survey 「라일락 선화」 무대), 관찰 모드의 「길게 누르면 금 호가 참」(sp-launch-ui-screens 0절 1). '
           '⑧ 리볼버 — 뽑기 「실린더를 위로 밀어 돌리기」(S4, 뽑기 기능은 범위 밖이라 회전 · 멈춤만) · 토큰 <code>mech.cylinder</code>. '
           '⑨ 노트 — 17173 체험평 「패널을 열 때마다 수사 노트를 펼치는 느낌」(S6) · E15. '
           '⑩ 금선 — 사건 기록 목표 줄 「끝나면 회색 + 금빛 + 체크」(sp-launch-ui-screens N6). 앱에는 목표 줄이 없어 같은 동작을 <b>장 보관</b>에 씀 — 금빛은 밝기 번쩍임 대신 <b>위치로 한 번 지나가는 선</b>(WCAG 2.3.1). '
           '바탕 효과(①–④)는 탐정 모션 시안 WebGL 원본(앱 <code>core/effects</code> AGSL의 원본)을 그대로 띄웠다 — 리버스:1999의 「딱딱한 종이 관성」처럼 2판 새 전환은 종이 · 금속의 무게를 스프링 넘침으로만 낸다.</p>'
         + '<p class="note">모든 칸의 늘 도는 것: 장미창 · 천문 고리 · 기요셰(180–240초 한 바퀴) + 빛 속 먼지 · LS 흐름(⑦). 밝기 깜빡임은 없다. 동작 줄이기(위 막대 단추)면 늘 도는 것은 멈춘 그림, 재생은 끝 상태로 150ms 페이드.</p>'
         + RIB_GUARD + script())

SECTIONS = [
    {"id": "hx", "title": "전환 · 순간 효과 — 무대가 바뀌는 법, 정밀 시안",
     "lede": "휴대폰 안에서 눌러 재생한다. ①–④는 지금 앱이 가진 효과를 바닥으로 그대로 띄운 것(앱 셰이더 원본 — 물결 · 수은 막 · 밀랍 봉인 · 검은 태양 · 순간 · 금 리본), ⑤–⑩은 그 위에 실버 팰리스식 깊이 층으로 더한 2판 새 전환이다. 칸마다 단계 표 · 진행 막대(재생 위치가 보라 선으로 따라감) · 동작 줄이기 대체 · Compose 한 줄 · 비용 등급.",
     "items": ITEMS,
     "notes": NOTES},
]
