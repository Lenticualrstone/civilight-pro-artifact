"""2판 정밀 시안 — 홈 「사무소」 (접두사 hh-).

바닥 = 지금 앱 홈(탐정 시안 `home.py lay_fb` · `wide_fbs`): 화면 끝까지 실시간 3D 유리 모래시계 무대(.lqst.hm6.fb),
좌우로 넘기면 빛 색 · 이름이 바뀌고, 「열기」 → 한 덩이로 녹아 화면을 덮고 밀려 올라가며 프로젝트(TR.hmopen),
끝 칸 = 빛 꺼진 은회색 + 「+」. 넘기기 · 열기 · 뒤집기는 탐정 묶음의 home.js · liquid.js가 그대로 돈다.

그 위에 얹은 것 = 실버 팰리스 무대 세트:
- 궁전 벽 기둥 · 아치 창(달빛 유리) · 장미창 후광(180초 한 바퀴) · 안개 판 셋(시차 깊이 다름 · 가로로 흐름) · 대리석 바닥 원근선
- 달빛 줄기 하나(왼쪽 위 30°) + 그 안에서만 보이는 먼지
- 앞쪽 음각 액자 테(극장 앞무대 틀)
- 이름 = 극장 제목판(실버니아 제목 + 금 괘선 + 프로젝트 빛 색 메달 + 소개 · 메타, 네 모서리 금 꺾쇠)
- 넘김 표시 = 리볼버 실린더(다섯 약실, 지금 칸 금 · 한 칸 72° 딸깍) + 천문 시계 눈금 고리

3D 캔버스는 불투명이라, 「뒤」 장식은 캔버스 위에 스크린 섞기(밝은 무대는 곱하기)로 얹고 모래시계 자리에 구멍 마스크를 뚫었다.
앱에서는 셰이더의 바탕 패스(uBg) 앞에 같은 층을 그리면 진짜로 뒤에 놓인다(층 명세표 참고).

참고안: 실버 팰리스 메인 메뉴(천문 시계 문자판 · 남색 · 금, research/sp-visual-survey.md ②), 사무소 아치 창가(sp-launch-ui-screens.md N11),
왕궁(흰 대리석 + 금 아치, sp-visual-survey.md ⑤), 뽑기 리볼버 실린더 「한 칸씩 걸리는 회전」(sp-motion-vfx.md S4 · E5 · mech.cylinder),
기억 금고 스포트라이트 · 먼지(sp-visual-survey.md ④), 프롤로그 「Prologue · The Peak」 제목 카드(sp-launch-ui-screens.md N8).
"""
import math

from base import ic, phone, wide, medal, star4, use, astrolabe
from depth import layer, dust, cone, xp_button, lay_table
import dm

PREFIX = "hh-"
USES_DM = True

with dm.ctx() as _m:
    _H = _m["home"]
    FB = _H.FB
    HUE0 = _H._hue_of("#8FB2F2")
    OPEN_STILLS = _H.OPEN_STILLS

# 즐겨찾기 넷(home.js 빛 색 순서: 남 · 금 · 라일락 · 보라) + 끝 칸
# (이름, 소개, 메타, 다크 메달 색, 라이트 메달 색)
P = [("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기가 사라졌다", "2장 · 연회 다음 날 · 어제", "#8FB2F2", "#3A4A8C"),
     ("왕립 감찰원 기록", "감찰원 서고에 남은 미결 사건 파일", "위키 41 · 사건 12 · 12월 16일", "#C2AE98", "#76685A"),
     ("동쪽 회랑의 편지", "마거릿이 남긴 편지 일곱 통", "1장 · 회랑 · 11월 30일", "#BDB6CF", "#6E6491"),
     ("실버리움 연구 노트", "액체 상태 은을 다루는 법에 대한 기록", "위키 9 · 12월 2일", "#8F72E6", "#6C46C4")]
NEW = ("새 프로젝트", "여기서 새 사건을 시작해요")
CHAP = [[("Ⅰ", "왕궁 연회", "장면 12", ""), ("Ⅱ", "연회 다음 날", "장면 7 · 지금", " now"), ("Ⅲ", "동쪽 회랑", "비어 있음", "")],
        [("Ⅰ", "미결 서랍", "사건 5", ""), ("Ⅱ", "감찰관의 장부", "사건 7 · 지금", " now"), ("Ⅲ", "왕국 연표", "위키 41", "")],
        [("Ⅰ", "회랑", "편지 3 · 지금", " now"), ("Ⅱ", "창틀 아래", "편지 4", ""), ("Ⅲ", "답장", "비어 있음", "")],
        [("Ⅰ", "녹는점", "위키 4 · 지금", " now"), ("Ⅱ", "은 식기 시험", "위키 5", ""), ("Ⅲ", "실험 기록", "비어 있음", "")]]
QUOTE = ["에드먼드 그레이는 식기장 열쇠를 두 번 세었다고 말했다.", "감찰원 서고의 세 번째 서랍은 늘 잠겨 있었다.", "넷째 편지는 동쪽 회랑의 창틀 아래에서 나왔다.", "실버리움은 손바닥 온도에서 천천히 녹는다."]
RECENT = [("2장 · 연회 다음 날", "위키 · 에드먼드 그레이", "추리 보드 · 은 식기 도난"),
          ("사건 12 · 왕립 감찰원", "위키 · 에일라 왕국"), ("1장 · 회랑", "편지 · 넷째 통"), ("위키 · 실버리움", "조사 수첩 · 녹는점")]
N = len(P)

CX, CY = 150, 282          # 커버 화면 모래시계 가운데(무대 좌표)


# ═════════ CSS ═════════
CSS = r"""
/* ── 바닥: 지금 앱 무대를 휴대폰 끝까지 ── */
.pf.hh .scr{background:#0b0f1f}
.pf.hh .hmsw{position:absolute;inset:0;z-index:0}
.pf.hh .lqst.hm6{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto;min-height:0}
.pf.hh .hmplus{background:color-mix(in srgb,#EEE7D6 92%,transparent);color:#0F1428;box-shadow:0 0 0 1px rgba(203,170,107,.55),0 0 0 4px rgba(203,170,107,.10),0 8px 22px rgba(0,0,0,.5)}
.hh-dk .scr,.hh-stagecs,.hh-wst{color-scheme:dark}
.pf.hh.hh-wd .scr{background:#0b0f1f}
.hh-br .scr{color-scheme:light}
.pf.hh.hh-br .scr,.pf.hh.hh-br .lqst.hm6{background:#F4F1EA}
.pf.hh .ph{--hh-glow:#8FB2F2;--hh-lit:1;--on:#EEE7D6;--sub:#B9B3A0;--gd:#CBAA6B}
.pf.hh.hh-br .ph{--on:#1B2142;--sub:#5B5E73;--gd:#8A6A35}
.pf.hh .trL{background:#0b0f1f}
.hh-np{pointer-events:none}
.pf.hh .tr-hmopen .trA>.hh-keep{opacity:calc(.35 + .65 * var(--uio,1))}
/* 시차 층 — 섞기는 층 자체에(층의 translate가 쌓임 맥락을 만들어 안쪽 섞기는 무대에 닿지 않음) */
.hh-scr{mix-blend-mode:screen}
.hh-br .hh-scr{mix-blend-mode:multiply}
.hh-br .hh-nrm{mix-blend-mode:normal}
.hh-hole{-webkit-mask:radial-gradient(76px 124px at 150px 282px,transparent 62%,#000 100%);mask:radial-gradient(76px 124px at 150px 282px,transparent 62%,#000 100%)}
.ph.hh-card .hh-hole{-webkit-mask:radial-gradient(112px 150px at 150px 282px,transparent 70%,#000 100%);mask:radial-gradient(112px 150px at 150px 282px,transparent 70%,#000 100%)}
.hh-wide .hh-hole{-webkit-mask:radial-gradient(66px 112px at 176px 214px,transparent 62%,#000 100%);mask:radial-gradient(66px 112px at 176px 214px,transparent 62%,#000 100%)}
.hh-set{position:absolute;inset:0;width:100%;height:100%;overflow:visible}

/* z0 벽 · 기둥 */
.hh-pil{fill:rgba(6,9,22,.62)}.hh-br .hh-pil{fill:rgba(255,253,247,.72)}
.hh-pilv{stroke:rgba(203,170,107,.16);stroke-width:.6;fill:none}.hh-br .hh-pilv{stroke:rgba(138,106,53,.22)}
.hh-pilg{stroke:rgba(203,170,107,.42);stroke-width:.7;fill:none}.hh-br .hh-pilg{stroke:rgba(138,106,53,.5)}
.hh-shd{fill:url(#hh-shade)}
/* z1 아치 창 */
.hh-arch path,.hh-arch line,.hh-arch circle{fill:none;stroke:rgba(203,170,107,.34);stroke-width:.7}
.hh-arch .b{stroke-width:1.3;stroke:rgba(203,170,107,.42)}
.hh-arch .pn{stroke:none}
.hh-br .hh-arch path,.hh-br .hh-arch line,.hh-br .hh-arch circle{stroke:rgba(138,106,53,.55)}
.hh-br .hh-arch .pn{stroke:none}
/* z1 장미창 후광 */
.hh-rose{position:absolute;left:0;top:0;width:330px;height:330px;margin:117px 0 0 -15px;color:var(--gd);opacity:.2}
.hh-br .hh-rose{opacity:.3}
.hh-halo{position:absolute;left:0;top:0;width:300px;height:300px;margin:132px 0 0 0;border-radius:50%;
  background:radial-gradient(closest-side,color-mix(in srgb,var(--hh-glow) calc(var(--hh-lit) * 26%),transparent),color-mix(in srgb,var(--hh-glow) calc(var(--hh-lit) * 8%),transparent) 55%,transparent);
  transition:background .4s}
.hh-br .hh-halo{background:radial-gradient(closest-side,color-mix(in srgb,var(--hh-glow) calc(var(--hh-lit) * 22%),transparent),transparent)}
/* 안개 — 가로로만 흐름(밝기 변화 없음) */
.hh-fog{position:absolute;left:0;right:0;overflow:hidden}
.hh-fog i{position:absolute;left:0;top:0;bottom:0;width:calc(100% + 320px);filter:blur(7px);animation:hh-drift var(--d,80s) linear infinite;
  background:radial-gradient(48% 46% at 26% 55%,var(--fc),transparent 72%) 0 0/320px 100% repeat-x,radial-gradient(40% 40% at 78% 40%,var(--fc2,var(--fc)),transparent 70%) 0 0/320px 100% repeat-x}
.hh-fog.hh-rv i{animation-direction:reverse}
@keyframes hh-drift{to{transform:translateX(-320px)}}
.hh-fog.hh-f1{top:300px;height:150px;--fc:rgba(120,140,215,.22);--d:70s;-webkit-mask:linear-gradient(transparent,#000 30%,#000 70%,transparent);mask:linear-gradient(transparent,#000 30%,#000 70%,transparent)}
.hh-fog.hh-f2{top:395px;height:150px;--fc:rgba(160,172,225,.20);--fc2:rgba(120,135,200,.16);--d:95s;-webkit-mask:linear-gradient(transparent,#000 35%,#000 70%,transparent);mask:linear-gradient(transparent,#000 35%,#000 70%,transparent)}
.hh-fog.hh-f3{top:470px;height:160px;--fc:rgba(190,196,230,.14);--d:120s;-webkit-mask:linear-gradient(transparent,#000 40%);mask:linear-gradient(transparent,#000 40%)}
.hh-br .hh-fog.hh-f1{--fc:rgba(255,255,255,.75)}.hh-br .hh-fog.hh-f2{--fc:rgba(255,253,246,.8);--fc2:rgba(255,255,255,.6)}.hh-br .hh-fog.hh-f3{--fc:rgba(255,253,246,.85)}
/* 바닥 원근선 */
.hh-floor line{stroke:rgba(203,170,107,.30);stroke-width:.6}
.hh-br .hh-floor line{stroke:rgba(138,106,53,.30)}
.hh-floorw{-webkit-mask:linear-gradient(transparent 445px,#000 470px,rgba(0,0,0,.4) 560px,transparent 620px);mask:linear-gradient(transparent 445px,#000 470px,rgba(0,0,0,.4) 560px,transparent 620px)}
/* z2 달빛 줄기 */
.hh-beam{position:absolute;left:-34%;top:-12%;width:110%;height:122%;rotate:-26deg;transform-origin:50% 0}
.hh-br .hh-beam .cone{mix-blend-mode:normal;filter:blur(8px)}

/* z4 제목판 */
.hh-plate{position:absolute;left:0;right:0;top:382px;height:126px}
.hh-plate .bk{position:absolute;left:18px;right:18px;top:0;bottom:0;background:radial-gradient(70% 62% at 50% 50%,rgba(6,9,22,.62),rgba(6,9,22,.25) 70%,transparent)}
.hh-br .hh-plate .bk{background:radial-gradient(70% 62% at 50% 50%,rgba(250,247,238,.85),rgba(250,247,238,.4) 70%,transparent)}
.hh-plate .cn{position:absolute;width:12px;height:12px;border:0 solid var(--gd);opacity:.8}
.hh-plate .cn.hh-ca{left:30px;top:6px;border-width:1px 0 0 1px}.hh-plate .cn.hh-cb{right:30px;top:6px;border-width:1px 1px 0 0}
.hh-plate .cn.hh-cc{left:30px;bottom:6px;border-width:0 0 1px 1px}.hh-plate .cn.hh-cd{right:30px;bottom:6px;border-width:0 1px 1px 0}
.hh-plate .cn::after{content:"";position:absolute;width:3px;height:3px;background:var(--gd);rotate:45deg}
.hh-plate .cn.hh-ca::after{left:2px;top:2px}.hh-plate .cn.hh-cb::after{right:2px;top:2px}.hh-plate .cn.hh-cc::after{left:2px;bottom:2px}.hh-plate .cn.hh-cd::after{right:2px;bottom:2px}
.pf.hh .hmts{position:absolute;inset:0;height:auto;margin:0}
.pf.hh .hmt{justify-content:center;gap:0;padding:0 36px;pointer-events:none}
.pf.hh .hmt .hh-n{font:400 25px/1.12 var(--fd);letter-spacing:.015em;color:var(--on);white-space:nowrap;display:block;
  text-shadow:0 1px 0 rgba(0,0,0,.35),0 0 18px color-mix(in srgb,var(--hh-glow) 22%,transparent)}
.hh-br .hmt .hh-n{text-shadow:0 1px 0 rgba(255,255,255,.7)}
.hh-rl{display:flex;align-items:center;width:178px;height:14px;margin:6px auto 5px;color:var(--gd)}
.hh-rl i{flex:1;height:1px}
.hh-rl i:first-child{background:linear-gradient(90deg,transparent,currentColor)}.hh-rl i:last-child{background:linear-gradient(270deg,transparent,currentColor)}
.hh-rl .medal{margin:0 6px;flex:none}
.hh-rl .mp{fill:var(--mc)!important;stroke:var(--mc)}
.pf.hh .hmt .hh-i{font:400 12px/1.45 var(--fsr);color:color-mix(in srgb,var(--on) 86%,transparent);white-space:nowrap}
.pf.hh .hmt .hh-m{font:500 10px/1 var(--fs);letter-spacing:.04em;color:var(--sub);margin-top:6px;white-space:nowrap;display:flex;gap:6px;align-items:center}
.hh-m .hh-sep{width:3px;height:3px;background:var(--gd);rotate:45deg;opacity:.8}
/* z4 앞무대 액자 테(음각, 아주 옅게) */
.hh-frame{position:absolute;inset:7px;border-radius:24px;pointer-events:none;
  box-shadow:inset 0 0 0 .5px rgba(203,170,107,.32),inset 0 0 0 3px rgba(203,170,107,.05),inset 0 0 0 3.5px rgba(203,170,107,.18),inset 0 1px 0 4px rgba(0,0,0,.25),inset 0 10px 26px -14px rgba(0,0,0,.6)}
.hh-br .hh-frame{box-shadow:inset 0 0 0 .5px rgba(138,106,53,.42),inset 0 0 0 3px rgba(138,106,53,.05),inset 0 0 0 3.5px rgba(138,106,53,.24),inset 0 1px 0 4px rgba(255,255,255,.5),inset 0 10px 26px -14px rgba(90,70,40,.25)}
.hh-frame .kn{position:absolute;color:var(--gd);opacity:.7}
.hh-frame .kn.t{left:50%;top:-5px;margin-left:-5px}
.hh-wide .hh-frame{inset:6px 6px 6px 156px;border-radius:16px}

/* z5 조작 — 깨끗한 먹(장식 0) */
.hh-ctl{position:absolute;inset:0;pointer-events:none;z-index:6}
.hh-ctl>*{pointer-events:auto}
.hh-top{position:absolute;left:12px;right:12px;top:28px;height:40px;display:flex;align-items:center;gap:8px}
.hh-top .hh-t{flex:1;display:flex;flex-direction:column;gap:3px;font:400 19px/1 var(--fd);color:var(--on);letter-spacing:.02em}
.hh-top .hh-t i{display:block;width:64px;height:1px;background:linear-gradient(90deg,var(--gd),transparent)}
.hh-ib{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--on);cursor:pointer;border:0;
  background:color-mix(in srgb,#05070F 34%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--on) 16%,transparent)}
.hh-br .hh-ib{background:color-mix(in srgb,#fff 55%,transparent)}
.hh-row{position:absolute;left:0;right:0;top:514px;display:flex;justify-content:center;align-items:center;gap:14px}
.hh-open{height:42px;padding:0 22px;border-radius:21px;border:0;display:inline-flex;align-items:center;gap:7px;cursor:pointer;
  font:600 13.5px/1 var(--fs);background:var(--on);color:#0F1428;box-shadow:0 6px 16px -6px rgba(0,0,0,.6)}
.hh-br .hh-open{color:#F7F4EC}
.hh-arw{width:40px;height:40px}
/* 넘김 표시 — 리볼버 실린더 + 천문 눈금 고리 */
.pf.hh .hh-cyl{position:absolute;left:50%;top:565px;width:46px;height:46px;margin-left:-23px;display:block;gap:0;pointer-events:none}
.hh-cyl .hh-ring{position:absolute;inset:0;color:var(--gd);opacity:.55}
.hh-cyl .ham{position:absolute;left:50%;top:-5px;margin-left:-3px;width:0;height:0;border:3px solid transparent;border-top:4px solid var(--gd)}
.hh-cylr{position:absolute;inset:7px;border-radius:50%;transition:rotate .42s linear(0,0.18 7%,0.55 17%,0.86 28%,1.02 39%,1.06 47%,1.04 56%,1 70%,0.995 80%,1);
  background:radial-gradient(circle,color-mix(in srgb,var(--on) 10%,transparent) 0 2px,transparent 2.5px),radial-gradient(circle at 40% 35%,color-mix(in srgb,var(--on) 8%,transparent),transparent 70%);
  box-shadow:inset 0 0 0 .8px color-mix(in srgb,var(--gd) 70%,transparent),inset 0 -1px 3px rgba(0,0,0,.4)}
.pf.hh .hh-cyl i{position:absolute;left:50%;top:50%;width:8px;height:8px;margin:-4px;border-radius:50%;background:color-mix(in srgb,#05070F 50%,transparent);
  box-shadow:inset 0 0 0 .8px color-mix(in srgb,var(--on) 45%,transparent);transform:rotate(var(--a)) translateY(-11px) rotate(calc(var(--a) * -1));transition:background .2s,box-shadow .2s;display:grid;place-items:center;color:var(--sub)}
.pf.hh .hh-cyl i.on{background:var(--gd);box-shadow:0 0 6px color-mix(in srgb,var(--gd) 70%,transparent),inset 0 0 0 .8px color-mix(in srgb,var(--gd) 80%,#fff)}
.pf.hh .hh-cyl i.pl.on{color:#0F1428}
.pf.hh .hh-cyl i svg{width:6px;height:6px}
.hh-cyl:has(i[data-k="1"].on) .hh-cylr{rotate:-72deg}.hh-cyl:has(i[data-k="2"].on) .hh-cylr{rotate:-144deg}
.hh-cyl:has(i[data-k="3"].on) .hh-cylr{rotate:-216deg}.hh-cyl:has(i[data-k="4"].on) .hh-cylr{rotate:-288deg}
.hh-cyl:has(i[data-k="1"].on) .hh-cylr i{--r:72deg}
.hh-cyln{position:absolute;left:50%;top:578px;margin-left:30px;font:500 10px/32px var(--fl);color:var(--sub);letter-spacing:.06em;font-variant-numeric:oldstyle-nums}

/* 끝 칸(빛 꺼짐) · 정지 그림 */
.ph.hh-endp .hmplus.on{opacity:1;transform:none}
.ph.hh-endp .hh-n{color:color-mix(in srgb,var(--on) 70%,transparent)!important}
.pf.hh .lqst.hm6.hmb{width:auto;height:auto}
.hh-st .hmt{opacity:1}
.hh-trlab{font:500 11.5px/1.4 var(--fs);color:var(--ink2);min-height:16px;margin:4px 0 0}
.hh-btns{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
.hh-btns button{font:500 11px/1 var(--fs);padding:5px 10px;border-radius:12px;border:1px solid var(--line,#ccc);background:none;cursor:pointer;color:inherit}
.hh-btns button.main{background:var(--ink,#222);color:var(--bg,#fff);border-color:transparent}

/* 열린 프로젝트(개요) — 녹아 덮은 뒤 밀려 올라옴 */
.hh-ov{position:absolute;inset:0;padding:24px 0 0;color:var(--ink);background:radial-gradient(120% 60% at 20% -10%,rgba(143,178,242,.10),transparent 60%),#0F1428}
.hh-ov .hh-tb{display:flex;align-items:center;gap:6px;height:46px;padding:0 8px}
.hh-ov .hh-tb .hh-t{flex:1;font:400 16px/1 var(--fd);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hh-ov .hd{padding:10px 22px 4px;text-align:center}
.hh-ov .hd small{font:500 10px/1 var(--fs);letter-spacing:.12em;color:var(--mt)}
.hh-ov .hd b{display:block;font:400 27px/1.15 var(--fd);margin:6px 0 2px}
.hh-ov .hd p{margin:0;font:400 12px/1.5 var(--fsr);color:var(--ink2)}
.hh-ov .cont{margin:14px 16px 0;padding:12px 14px;border-radius:3px;position:relative;color-scheme:light;box-shadow:var(--e2)}
.hh-ov .cont .k{font:500 9.5px/1 var(--fs);letter-spacing:.08em;color:color-mix(in srgb,var(--ppi) 60%,transparent)}
.hh-ov .cont b{display:block;font:400 16px/1.3 var(--fd);margin:5px 0 4px;color:var(--ppi)}
.hh-ov .cont q{display:block;font:400 11.5px/1.55 var(--fsr);color:color-mix(in srgb,var(--ppi) 80%,transparent);quotes:"「" "」"}
.hh-ov .cont .go{display:inline-flex;align-items:center;gap:5px;margin-top:9px;height:30px;padding:0 13px;border-radius:15px;background:var(--ppi);color:var(--pp);font:600 11.5px/1 var(--fs)}
.hh-ov .chs{margin:14px 16px 0}
.hh-ov .chs h5{margin:0 0 4px;font:500 10px/1 var(--fs);letter-spacing:.1em;color:var(--mt)}
.hh-ov .ch{display:flex;align-items:center;gap:10px;height:44px;border-bottom:1px solid color-mix(in srgb,var(--ink) 9%,transparent)}
.hh-ov .ch .hh-no{font:400 15px/1 var(--fl);color:var(--mk);width:22px;text-align:center;font-variant-numeric:oldstyle-nums}
.hh-ov .ch b{flex:1;font:400 14px/1.2 var(--fsr)}
.hh-ov .ch small{font-size:10px;color:var(--ink2)}
.hh-ov .ch.now b::after{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--ac);margin-left:7px;vertical-align:2px}
.hh-ov .tiles{display:flex;gap:8px;margin:14px 16px 0}
.hh-ov .tiles span{flex:1;height:58px;border-radius:4px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;font-size:11px;color:var(--ink);
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--mk) 30%,transparent);background:color-mix(in srgb,var(--sf) 70%,transparent)}
.hh-ov .tiles svg{color:var(--mk)}

/* 정리 */
.hh-arr .scr{background:#0b0f1f}
.hh-dim{position:absolute;inset:0;background:radial-gradient(60% 34% at 50% 40%,color-mix(in srgb,#8FB2F2 18%,transparent),transparent 70%),linear-gradient(#141b38,#070a16)}
.hh-sheet{position:absolute;left:12px;right:12px;top:100px;bottom:92px;padding:12px 12px 10px;border-radius:4px;color-scheme:light;background-color:var(--bg)!important;color:var(--ppi)}
.pf.hh.hh-arr .hh-cyl{top:540px}
.hh-arr .hh-cyll{position:absolute;left:0;right:0;top:598px;text-align:center;font:500 9.5px/1 var(--fs);letter-spacing:.06em;color:#B9B3A0}
.hh-sheet .hint{font:400 11px/1.4 var(--fsr);color:color-mix(in srgb,var(--ppi) 70%,transparent);margin:0 2px 8px}
.hh-r{position:relative;display:flex;align-items:center;gap:9px;height:52px;padding:0 10px 0 6px;border-radius:4px;margin-bottom:6px;color:var(--ppi);background-color:var(--pp)}
.hh-r .g{color:color-mix(in srgb,var(--ppi) 40%,transparent);display:grid}
.hh-r .tt{flex:1;min-width:0}
.hh-r .tt b{display:block;font:400 15px/1.2 var(--fd);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hh-r .tt small{display:block;font-size:9.5px;color:color-mix(in srgb,var(--ppi) 60%,transparent);margin-top:2px}
.hh-r .hh-no{font:400 13px/1 var(--fl);color:var(--mk);width:14px;text-align:center}
.hh-r.ppr{position:relative;box-shadow:var(--e0)}
.hh-r.lift{position:absolute;left:28px;right:0;top:322px;rotate:-2.5deg;box-shadow:var(--e3);z-index:5}
.hh-slot{height:52px;margin-bottom:6px;border-radius:4px;display:grid;place-items:center;font:500 10px/1 var(--fs);color:color-mix(in srgb,var(--ppi) 45%,transparent);
  box-shadow:inset 1px 2px 5px var(--shc),inset 0 0 0 1px color-mix(in srgb,var(--mk) 45%,transparent);background:light-dark(rgba(0,0,0,.035),rgba(0,0,0,.22))}
.ph.solved .hh-slot span{opacity:0}
.hh-end{display:flex;align-items:center;gap:8px;height:46px;margin-top:10px;padding:0 12px;border-radius:4px;font:500 11px/1 var(--fs);color:color-mix(in srgb,var(--ppi) 60%,transparent);
  border:1px dashed color-mix(in srgb,var(--ppi) 30%,transparent)}
.hh-end .hh-lk{margin-left:auto;display:grid}
.hh-live{position:absolute;left:24px;right:24px;bottom:14px;text-align:center;font:500 11px/1.4 var(--fs);color:var(--ppi);opacity:0;transition:opacity .3s}
.ph.solved .hh-live{opacity:1}
.hh-atop{position:absolute;left:10px;right:10px;top:30px;height:44px;display:flex;align-items:center;gap:6px;color:#EEE7D6}
.hh-atop .hh-t{flex:1;font:400 19px/1 var(--fd)}.hh-atop .hh-t small{display:block;font:500 10px/1 var(--fs);color:#B9B3A0;margin-top:4px;letter-spacing:.04em}
.hh-atop .dn{font:600 12.5px/1 var(--fs);padding:9px 14px;border-radius:16px;background:#EEE7D6;color:#0F1428}
.hh-reset{font-size:11px;margin-top:6px;padding:2px 10px;border-radius:10px;border:1px solid var(--line,#ccc);background:none;cursor:pointer;color:inherit}

/* 펼친 화면 */
.hh-wsp{position:absolute;left:0;top:0;bottom:0;width:150px;z-index:7;padding:30px 10px 12px;background-color:var(--sf);color:var(--ink);
  box-shadow:1px 0 0 color-mix(in srgb,var(--mk) 40%,transparent),10px 0 24px -14px rgba(0,0,0,.6)}
.hh-wsp .wm{font:400 19px/1 var(--fd);padding:0 8px}
.hh-wsp .wr{height:1px;margin:9px 8px 10px;background:linear-gradient(90deg,var(--mk),transparent)}
.hh-wsp .it{display:flex;align-items:center;gap:9px;height:34px;padding:0 8px;border-radius:17px;font-size:12px;color:var(--ink2)}
.hh-wsp .it.on{color:var(--ink);background:color-mix(in srgb,var(--ac) 16%,transparent)}
.hh-wsp .it.on svg{color:var(--ac)}
.hh-wsp .it.set{position:absolute;left:10px;right:10px;bottom:12px}
.hh-wst{position:absolute;left:150px;top:0;right:0;bottom:0;overflow:hidden;pointer-events:none}
.hh-wsum{position:absolute;right:16px;top:30px;bottom:16px;width:232px;z-index:7;padding:16px 16px 12px;border-radius:6px;color:#EEE7D6;
  background:linear-gradient(158deg,rgba(255,255,255,.05),transparent 40%),rgba(10,14,32,.74);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);
  box-shadow:0 0 0 .5px rgba(203,170,107,.55),0 0 0 3px rgba(203,170,107,.06),0 0 0 3.5px rgba(203,170,107,.28),inset 0 1px 0 rgba(255,255,255,.06),-10px 18px 30px -12px rgba(0,0,0,.7)}
.pf.hh .hh-wsum .hmsums{position:relative;height:250px}
.pf.hh .hh-wsum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:0;opacity:0}
.hh-wsum .hmsum .k{font:500 9.5px/1 var(--fs);letter-spacing:.12em;color:#A7ABB8}
.hh-wsum .hmsum b{font:400 22px/1.15 var(--fd);color:#EEE7D6;margin-top:6px;white-space:nowrap}
.hh-wsum .hh-rl{margin:7px 0 6px;width:100%}
.hh-wsum .hmsum .i{font:400 11.5px/1.45 var(--fsr);color:rgba(238,231,214,.86)}
.hh-wsum .hmsum .m{font:500 9.5px/1 var(--fs);color:#B9B3A0;margin-top:5px;display:flex;gap:5px;align-items:center}
.hh-wsum .hh-sh{font:500 9.5px/1 var(--fs);letter-spacing:.08em;color:#A7ABB8;margin:12px 0 4px}
.hh-wsum .hc{display:flex;align-items:center;gap:7px;height:24px;font-size:11px;color:#EEE7D6}
.hh-wsum .hc svg{color:#CBAA6B}
.hh-wsum .hmsum .hh-open{margin-top:auto;align-self:flex-start;height:34px;font-size:12.5px;padding:0 16px}
.hh-wsum .jh{font:500 9.5px/1 var(--fs);letter-spacing:.08em;color:#A7ABB8;margin:12px 0 4px;padding-top:10px;border-top:1px solid rgba(203,170,107,.22)}
.pf.hh .hh-wsum .hmj{color:#EEE7D6;height:27px;font-size:11.5px;gap:7px}
.pf.hh .hh-wsum .hmj.on{background:rgba(238,231,214,.10);font-weight:600}
.hh-wsum .hmj .medal{flex:none}
.hh-warea{position:absolute;left:150px;width:352px;bottom:10px;display:flex;align-items:center;justify-content:center;gap:14px;z-index:7}
.pf.hh .hh-warea .hh-cyl{position:relative;left:auto;top:auto;margin:0}

@media (prefers-reduced-motion:reduce){.hh-fog i,.hh-cylr{animation:none;transition:none}}
body.rm .hh-fog i{animation:none}body.rm .hh-cylr{transition:none}
.pf.hh .ph.xp .hh-lqt,.pf.hh .ph.xp .trA,.pf.hh .ph.xp .hh-wst,.pf.hh .ph.xp .hh-stagecs{transform-style:preserve-3d;overflow:visible!important}
/* 섞기는 3D 펼침을 납작하게 만든다 — 펼쳐 볼 때만 보통 섞기 */
.pf.hh .ph.xp .hh-scr,.pf.hh .ph.xp .hh-nrm{mix-blend-mode:normal}
"""


# ═════════ 무대 세트 SVG ═════════
def _f(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def wall_svg(cx=CX, w=300, h=620, uid="a"):
    """z0 — 기둥 둘 · 위 처마 띠 · 아래 그늘."""
    def pil(x0, x1, flip):
        ci = x1 if not flip else x0
        flutes = "".join(f'<line class="hh-pilv" x1="{_f(x)}" y1="140" x2="{_f(x)}" y2="448"/>' for x in ([x0 + 7, x0 + 14, x0 + 21] if not flip else [x1 - 7, x1 - 14, x1 - 21]))
        cap = (f'<path class="hh-pilg" d="M{_f(x0)} 128H{_f(x1 + (6 if not flip else 0))}M{_f(x0 - (0 if not flip else 6))} 128"/>'
               f'<path class="hh-pilg" d="M{_f(x0)} 134H{_f(x1)}M{_f(x0)} 448H{_f(x1)}M{_f(x0)} 454H{_f(x1 + (5 if not flip else 0) - (0 if not flip else 0))}"/>'
               f'<path class="hh-pilg" d="M{_f(ci)} 134V448"/>')
        vol = (f'<path class="hh-pilg" d="M{_f(ci)} 128c{_f(6 if not flip else -6)} -2 {_f(9 if not flip else -9)} -8 {_f(4 if not flip else -4)} -12s{_f(-7 if not flip else 7)} 2 {_f(-4 if not flip else 4)} 6"/>')
        return f'<rect class="hh-pil" x="{_f(x0)}" y="0" width="{_f(x1 - x0)}" height="{h}"/>{flutes}{cap}{vol}'
    frieze = (f'<path class="hh-pilg" d="M0 44H{w}M0 48H{w}"/>'
              + "".join(f'<circle class="hh-pilv" cx="{_f(x)}" cy="46" r="1.4"/>' for x in range(36, w - 30, 19)))
    return (f'<svg class="hh-set" viewBox="0 0 {w} {h}" aria-hidden="true" preserveAspectRatio="none">'
            f'{pil(-2, 26, False)}{pil(w - 26, w + 2, True)}{frieze}</svg>')


def arch_svg(cx=CX, w=300, h=620, uid="a", r=95, spring=150, bottom=440):
    """z1 — 아치 창: 바깥 · 안쪽 아치, 첨두 세 칸, 위 장미 원, 가로대, 달빛 유리."""
    x0, x1 = cx - r, cx + r
    ri = r - 7
    pane = (f'<path class="pn" fill="url(#hh-pane-{uid})" d="M{_f(x0 + 7)} {bottom}V{spring}A{ri} {ri} 0 0 1 {_f(x1 - 7)} {spring}V{bottom}Z"/>')
    outer = f'<path class="b" d="M{_f(x0)} {bottom + 4}V{spring}A{r} {r} 0 0 1 {_f(x1)} {spring}V{bottom + 4}"/>'
    inner = f'<path d="M{_f(x0 + 7)} {bottom}V{spring}A{ri} {ri} 0 0 1 {_f(x1 - 7)} {spring}V{bottom}"/>'
    m1, m2 = cx - 32, cx + 32
    ys = spring + 40
    mull = f'<line x1="{m1}" y1="{ys}" x2="{m1}" y2="{bottom}"/><line x1="{m2}" y1="{ys}" x2="{m2}" y2="{bottom}"/>'

    def lancet(a, b):
        wd = b - a
        return f'<path d="M{_f(a)} {ys}A{_f(wd)} {_f(wd)} 0 0 1 {_f(a + wd / 2)} {_f(ys - .866 * wd)}A{_f(wd)} {_f(wd)} 0 0 1 {_f(b)} {ys}"/>'
    lanc = lancet(x0 + 7, m1) + lancet(m1, m2) + lancet(m2, x1 - 7)
    rc, rr = spring - 50, 22
    rose = (f'<circle cx="{cx}" cy="{rc}" r="{rr}"/><circle cx="{cx}" cy="{rc}" r="{rr * .34:.1f}"/>'
            + "".join(f'<circle cx="{_f(cx + rr * .62 * math.cos(a))}" cy="{_f(rc + rr * .62 * math.sin(a))}" r="{_f(rr * .3)}"/>' for a in [k * math.pi / 4 for k in range(8)]))
    trans = f'<line x1="{_f(x0 + 7)}" y1="{bottom - 122}" x2="{_f(x1 - 7)}" y2="{bottom - 122}"/>'
    sill = f'<path class="b" d="M{_f(x0 - 12)} {bottom + 4}H{_f(x1 + 12)}M{_f(x0 - 8)} {bottom + 8}H{_f(x1 + 8)}"/>'
    kst = f'<path class="b" d="M{_f(cx - 6)} {spring - r - 1}L{cx} {spring - r - 9}L{_f(cx + 6)} {spring - r - 1}"/>'
    grad = (f'<defs><linearGradient id="hh-pane-{uid}" x1="0" y1="0" x2=".3" y2="1">'
            f'<stop offset="0" stop-color="var(--pn1)"/><stop offset=".55" stop-color="var(--pn2)"/><stop offset="1" stop-color="var(--pn3)"/></linearGradient></defs>')
    return (f'<svg class="hh-set hh-arch" viewBox="0 0 {w} {h}" aria-hidden="true">{grad}{pane}{outer}{inner}{mull}{lanc}{rose}{trans}{sill}{kst}</svg>')


def floor_svg(cx=CX, w=300, h=620, vy=300, hz=446):
    out = []
    for xb in range(-600, w + 601, 70):
        x_at = cx + (xb - cx) * (hz - vy) / (h - vy)
        out.append(f'<line x1="{_f(x_at)}" y1="{hz}" x2="{_f(xb)}" y2="{h}"/>')
    for y in (hz, hz + 10, hz + 24, hz + 44, hz + 74, hz + 118):
        out.append(f'<line x1="-20" y1="{y}" x2="{w + 20}" y2="{y}"/>')
    return f'<svg class="hh-set hh-floor" viewBox="0 0 {w} {h}" aria-hidden="true">{"".join(out)}</svg>'


def fog(cls):
    return f'<div class="hh-fog {cls}"><i></i></div>'


def set_layers(uid, bright=False, cx=CX, w=300, h=620):
    """무대 세트 층(z0 – z3) — 모두 손가락을 막지 않음."""
    beam = ('<div class="hh-beam">' + cone("50%", "70%", "100%", "13deg", "rgba(255,246,220,.85)" if bright else "rgba(196,210,255,.16)")
            + dust(30, .5, .42, "150,118,60" if bright else "228,234,255") + '</div>')
    return (layer(wall_svg(cx, w, h, uid), .4, "z0 궁전 벽 · 기둥 · 처마 띠", cls="hh-keep hh-np hh-nrm")
            + layer(arch_svg(cx, w, h, uid), .7, "z1 아치 창 · 달빛 유리(모래시계 자리는 구멍)", cls="hh-keep hh-np hh-scr hh-hole")
            + layer(f'<div class="hh-halo"></div><div class="hh-rose slow">{use("sy-rose", 330, 330)}</div>', 1, "z1 장미창 후광 · 180초 한 바퀴 · 빛 색은 프로젝트", cls="hh-keep hh-np hh-scr hh-hole")
            + layer(fog("hh-f1"), 1.25, "z1 안개 판 ① 뒤 · 70초", cls="hh-keep hh-np hh-scr")
            + layer(f'<div class="hh-floorw" style="position:absolute;inset:0">{floor_svg(cx, w, h)}</div>', 1.4, "z1 대리석 바닥 원근선", cls="hh-keep hh-np hh-scr")
            + layer(fog("hh-f2 hh-rv"), 1.8, "z1 안개 판 ② 가운데 · 95초 거꾸로", cls="hh-keep hh-np hh-scr")
            + layer(beam, 2, "z2 달빛 줄기(왼쪽 위 30°) + 먼지 30", cls="hh-keep hh-np hh-scr" + (" hh-nrm" if bright else ""))
            + layer(fog("hh-f3"), 3.4, "z3 안개 판 ③ 앞 · 120초", cls="hh-keep hh-np hh-scr"))


# ═════════ 제목판 · 실린더 · 조작 ═════════
def _meta(m):
    parts = m.split(" · ")
    return '<span class="hh-sep"></span>'.join(f"<span>{p}</span>" for p in parts)


def title_card(k, bright=False, active=False, static=False):
    if k < N:
        n, intro, meta, cd, cl = P[k]
        mc = cl if bright else cd
    else:
        n, intro = NEW
        meta, mc = "", "#8A8D96"
    md = medal(14, 8, "currentColor").replace('<circle cx="7" cy="7" r="1.12"', '<circle class="mp" cx="7" cy="7" r="2.2"')
    rl = f'<span class="hh-rl" style="--mc:{mc}"><i></i>{md}<i></i></span>'
    st = ' style="opacity:1"' if static else ""
    dat = f' data-rc="{RECENT[k][0]}" data-q="{QUOTE[k]}"' if k < N else ""
    return (f'<div class="hmt{" new" if k == N else ""}" data-k="{k}" aria-hidden="{"false" if active else "true"}"{dat}{st}>'
            f'<b class="hh-n">{n}</b>{rl}<span class="hh-i">{intro}</span>'
            + (f'<small class="hh-m">{_meta(meta)}</small>' if meta else "") + '</div>')


def plate(bright=False, only=None):
    """z4 제목판 — 네 모서리 금 꺾쇠 + 어둠 받침. only = 정지 그림(한 칸만)."""
    if only is None:
        cards = "".join(title_card(k, bright, active=(k == 0)) for k in range(N + 1))
    else:
        cards = title_card(only, bright, active=True, static=True)
    return (f'<div class="hh-plate" data-z style="--z:4" data-zl="z4 극장 제목판 · 실버니아 + 금 괘선 + 메달">'
            f'<i class="bk"></i><i class="cn hh-ca"></i><i class="cn hh-cb"></i><i class="cn hh-cc"></i><i class="cn hh-cd"></i>'
            f'<div class="hmts">{cards}</div></div>')


def cylinder(on=None, n=N + 1):
    ticks = astrolabe(46, hand=False).replace('class="astro"', 'class="hh-ring"')
    ch = "".join(f'<i data-k="{k}" class="{"pl" if k == N else ""}{" on" if on == k else ""}" style="--a:{k * 72}deg">'
                 + (ic("plus", 6, 3) if k == N else "") + '</i>' for k in range(n))
    return (f'<div class="hmdots hh-cyl" aria-hidden="true">{ticks}<span class="ham"></span><div class="hh-cylr">{ch}</div></div>')


def frame():
    return (f'<div class="hh-frame" data-z style="--z:4.5" data-zl="z4 앞무대 액자 테(음각)">'
            f'<span class="kn t">{medal(10, 6, "currentColor")}</span></div>')


def controls(live=True, end=False):
    """z5 — 위: 메뉴 · 「사무소」 · 서재 / 아래: ‹ 열기 › + 실린더."""
    a = (lambda v: f' data-hm="{v}"') if live else (lambda v: "")
    top = (f'<div class="hh-top"><span class="hh-ib" role="button" tabindex="0" aria-label="메뉴">{ic("menu", 19)}</span>'
           f'<span class="hh-t">사무소<i></i></span><span class="hh-ib" role="button" tabindex="0" aria-label="서재">{ic("book", 18)}</span></div>')
    dis = ' disabled style="opacity:.35"' if end else ""
    opn = "" if end else f'<button type="button" class="hh-open hmgo"{a("open")}>{ic("book", 15)}열기</button>'
    row = (f'<div class="hh-row"><button type="button" class="hh-ib hh-arw"{a("prev")} aria-label="이전 프로젝트">{ic("chev", 18, 1.8, "transform:rotate(90deg)")}</button>'
           f'{opn}<button type="button" class="hh-ib hh-arw"{a("next")} aria-label="다음 프로젝트"{dis}>{ic("chevr", 18, 1.8)}</button></div>')
    return f'<div class="hh-ctl" data-z style="--z:5" data-zl="z5 조작 · 먹(장식 0)">{top}{row}{cylinder(N if end else (None if live else 0))}</div>'


def stage(bright=False, lit=1, hue="1,1,1,0", static=False, card=True, extra=""):
    bg = ' data-bgc="#F4F1EA"' if bright else ""
    cls = "lqst hm6 fb" + (" hmb" if static else "")
    plus = f'<button type="button" class="hmplus{" on" if static and lit == 0 else ""}" data-hm="new" aria-label="새 프로젝트" tabindex="-1">{ic("plus", 26, 2)}</button>'
    return (f'<div class="{cls}" data-bud="{60000 if static else 160000}" data-lit="{lit}" data-hue="{hue}" data-cmode="ga"{bg}{extra}>'
            f'<div class="lqfb" style="color:#8FB2F2">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            + ('<canvas class="cardcv" aria-hidden="true"></canvas>' if card else "") + plus + '</div>')


def sw_attrs(cls="hmsw fbsw"):
    return (f'class="{cls}" tabindex="0" role="group" aria-roledescription="프로젝트 넘기기" '
            f'aria-label="{P[0][0]}, 즐겨찾기 {N}개 가운데 1번째. 좌우 화살표로 넘기기, Enter로 열기"')


# ═════════ 열린 프로젝트(개요) ═════════
def overview(back_tr="hmopen"):
    back = f'<button type="button" class="hh-ib" data-lq2="trb:{back_tr}" aria-label="홈으로 돌아가기">{ic("back", 18)}</button>' if back_tr else f'<span class="hh-ib">{ic("back", 18)}</span>'
    rows = "".join(f'<div class="hh-chk" data-k="{k}"{"" if k == 0 else " hidden"}>'
                   + "".join(f'<div class="ch{c}"><span class="hh-no">{no}</span><b>{t}</b><small>{sb}</small></div>' for no, t, sb, c in CHAP[k]) + '</div>'
                   for k in range(N))
    tiles = "".join(f'<span>{ic(i, 18)}{t}</span>' for i, t in (("quill", "원고"), ("wiki", "위키"), ("nodes", "추리 보드")))
    return (f'<div class="hh-ov r-brass">'
            f'<div class="hh-tb">{back}<span class="hh-t hh-ovn">{P[0][0]}</span><span class="hh-ib" style="background:none;box-shadow:none">{ic("more", 18)}</span></div>'
            f'<div class="hd"><small>프로젝트 개요</small><b class="hh-ovn">{P[0][0]}</b>'
            f'<span class="hh-rl" style="--mc:#8FB2F2;margin:6px auto 7px"><i></i>{medal(14, 8, "currentColor")}<i></i></span><p class="hh-ovi">{P[0][1]}</p></div>'
            f'<div class="cont card ppr" style="background-color:var(--pp)"><div class="k">이어 쓰기</div><b class="hh-ovc">{RECENT[0][0]}</b>'
            f'<q class="hh-ovq">{QUOTE[0]}</q><span class="go">{ic("pen", 13)}이어 쓰기</span></div>'
            f'<div class="chs"><h5>장</h5>{rows}</div><div class="tiles">{tiles}</div></div>')


# ═════════ 화면 ═════════
def _live(f, figcls):
    return f.replace('class="ph ', 'class="ph live ', 1).replace(f'<figure class="pf {figcls}">', f'<figure class="pf {figcls}">{xp_button()}', 1)


def home_dark():
    """① 어둡게 기본 — 실시간 무대 · 넘기기 · 눌러 뒤집기 · 열기(녹아 덮음 → 개요) · 돌아오기."""
    trA = (f'<div {sw_attrs()}>{stage(hue=HUE0)}</div>' + set_layers("d")
           + plate() + frame() + controls())
    body = (f'<div class="hh-lqt lqt tr-hmopen" data-tr="hmopen" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{overview()}</div><canvas class="lqo" aria-hidden="true"></canvas></div>'
            '<button type="button" hidden data-mlt="fwd"></button><button type="button" hidden data-mlt="rev"></button>'
            '<button type="button" hidden class="hh-play" data-lq2="tr:hmopen"></button>')
    f = phone(body, "brass", True, cls="hh hh-dk", tag="(규칙 예외) 남색 면 · (흐름 변경) 눌러 뒤집기",
              label="① 사무소 · 남색 무대 — 기본",
              sub="좌우로 끌거나 ‹ ›를 눌러 넘겨 보세요 — 빛 색 · 장미창 후광 · 메달 색이 함께 바뀌고 실린더가 한 칸씩 딸깍 돕니다. 모래시계를 누르면 아크릴 액자로 뒤집히고, 「열기」를 누르면 녹아서 화면을 덮은 뒤 프로젝트가 열립니다(왼쪽 위 ‹로 돌아오기). 포인터를 움직이면 기둥 · 창 · 안개 · 제목판이 깊이만큼 따라옵니다.")
    f = f.replace('class="ph ', f'data-hmp="fb" data-start="0" data-face="0" class="ph hm hh-ph ', 1)
    return '<div id="hmcardrow" style="display:contents">' + _live(f, "hh hh-dk") + '</div>'


def home_bright():
    """② 밝은 종이빛 실내 — 흰 대리석 · 금 아치 · 낮빛."""
    trA = (f'<div {sw_attrs()}>{stage(bright=True, hue=HUE0, card=False)}</div>' + set_layers("b", bright=True)
           + plate(bright=True) + frame() + controls())
    f = phone(trA, "book", False, cls="hh hh-br", tag="(흐름 변경) 밝은 무대 다시 제안",
              label="② 밝은 종이빛 실내 — 왕궁 대리석 · 낮빛",
              sub="무대 바탕 = 종이빛(#F4F1EA, 앱 data-bgc 그대로). 장식 선은 곱하기라 금박 선처럼, 창 유리 · 안개는 흰빛. 빛은 같은 자리(왼쪽 위 30°) 햇빛 줄기 + 금빛 먼지. 넘겨 보세요 — 끝 칸에서 빛이 꺼집니다. 「열기」 연출은 ①에서.")
    f = f.replace('class="ph ', 'data-hmp="fb" data-start="1" data-face="0" class="ph hm hh-ph ', 1)
    return _live(f, "hh hh-br")


def home_stills():
    """③ 「열기」 연출 — 녹음 단계를 한 칸씩 멈춰 보기 · 실시간 재생(TR.hmopenS = TR.hmopen)."""
    trA = (f'<div class="hmsw fbsw">{stage(hue=HUE0, card=False)}</div>' + set_layers("s")
           + plate(only=0) + frame() + controls(live=False))
    body = (f'<div class="hh-lqt lqt tr-hmopen" data-tr="hmopenS" data-trfix=".44" style="position:absolute;inset:0">'
            f'<div class="trL trA">{trA}</div><div class="trL trB">{overview(back_tr=None)}</div><canvas class="lqo" aria-hidden="true"></canvas></div>')
    marks = " · ".join(f"{round(t * 1800)}ms {c.split(' — ')[0]}" for t, c in OPEN_STILLS)
    f = phone(body, "brass", True, cls="hh hh-dk hh-st", label="③ 「열기」 — 녹아 덮는 중간 정지 그림",
              sub=f"처음엔 0.44(한 웅덩이로 모임, 792ms)에 멈춘 그림. 「한 단계씩」을 눌러 녹음 단계를 하나씩 넘겨 보세요 — 값은 지금 앱 녹음 그대로(TR.hmopen). 장식 층은 녹기와 함께 옅어지고(글자 · 단추 0.02–0.26), 무대 세트 대신 웅덩이가 빛을 받습니다.")
    f = f.replace("</figcaption>", '<div class="hh-btns"><button type="button" class="main" data-lq2="step:hmopenS">한 단계씩</button>'
                  '<button type="button" data-lq2="tr:hmopenS">재생(1.8초)</button><button type="button" data-lq2="trb:hmopenS">거꾸로</button>'
                  '<button type="button" data-lq2="slow:1" aria-pressed="false">3배 천천히</button></div>'
                  f'<p class="hh-trlab" data-trlab="hmopenS" aria-live="polite"></p><span style="font-size:11px">기록된 칸: {marks}</span></figcaption>', 1)
    return _live(f, "hh hh-dk hh-st")


def home_end():
    """④ 끝 칸 — 빛 꺼진 은회색 모래시계 + 「+」 새 프로젝트(정지 그림 한 장)."""
    trA = (f'<div class="hmsw fbsw">{stage(lit=0, static=True, card=False)}</div>' + set_layers("e")
           + plate(only=N) + frame() + controls(live=False, end=True))
    f = phone(trA, "brass", True, cls="hh hh-dk", label="④ 즐겨찾기 끝 칸 — 새 프로젝트",
              sub="끝까지 넘기면 빛이 꺼져 은회색(모래가 멈춤), 「열기」는 사라지고 모래시계 자리에 「+」. 실린더는 마지막 약실(+)에 걸림. 장미창 후광도 빛 색을 잃고 금 선만 남음. 3D 무대는 한 번만 그린 정지 그림(실시간 무대 수를 아끼려고).")
    f = f.replace('class="ph ', 'class="ph hh-endp ', 1).replace('style="--w:300px', 'style="--hh-lit:0;--w:300px', 1)
    return _live(f, "hh hh-dk")


GRIP = ('<svg aria-hidden="true" width="14" height="14" viewBox="0 0 16 16" fill="currentColor"><circle cx="5.5" cy="3.5" r="1.3"/><circle cx="10.5" cy="3.5" r="1.3"/>'
        '<circle cx="5.5" cy="8" r="1.3"/><circle cx="10.5" cy="8" r="1.3"/><circle cx="5.5" cy="12.5" r="1.3"/><circle cx="10.5" cy="12.5" r="1.3"/></svg>')


def home_arrange():
    """④ 정리 — 길게 누르면 무대가 뒤로 물러나고 즐겨찾기가 공연 안내지처럼 내려앉음. 끌어서 순서."""
    def row(k, no, cls="", attrs=""):
        n, _i, meta, cd, cl = P[k]
        return (f'<div class="hh-r ppr {cls}" {attrs}><span class="g">{GRIP}</span><span class="hh-no">{no}</span>'
                f'<span style="display:grid">{medal(14, 8, cl)}</span><span class="tt"><b>{n}</b><small>{meta}</small></span>'
                f'<span class="g">{ic("more", 16)}</span></div>')
    sheet = (f'<div class="hh-sheet paper ppr" style="position:absolute;box-shadow:var(--e2)">'
             f'<p class="hint">끌어서 순서를 바꿔요. 홈에서 이 순서대로 넘겨요.</p>'
             + row(0, "Ⅰ") + '<div class="hh-slot" data-slot="s2"><span>여기에 놓기</span></div>' + row(1, "Ⅲ") + row(2, "Ⅳ")
             + f'<div class="hh-end">{ic("plus", 15)}새 프로젝트 칸 · 늘 맨 끝<span class="hh-lk">{ic("lock", 13)}</span></div>'
             + row(3, "Ⅱ", "lift", 'data-drag data-ok="s2"')
             + '<p class="hh-live" role="status">「실버리움 연구 노트」 — 2번째 자리로</p></div>')
    back = (f'<div class="hh-dim"></div><div style="position:absolute;inset:0;filter:blur(1.5px);opacity:.55">{wall_svg(uid="r")}</div>'
            f'<div style="position:absolute;inset:0;opacity:.35;filter:blur(1px)" class="hh-scr">{arch_svg(uid="r")}</div>')
    body = (layer(back, 0, "z0 물러난 무대(흐림 · 55%)", cls="hh-np")
            + layer(f'<div class="hh-rose slow" style="opacity:.18">{use("sy-rose", 330, 330)}</div>', 1, "z1 장미창(옅게)", cls="hh-np hh-scr")
            + layer(cone("50%", "90%", "60%", "18deg", "rgba(220,226,255,.14)") + dust(18, .5, .6), 2, "z2 위 가운데 빛 + 먼지", cls="hh-np hh-scr")
            + layer(sheet, 3, "z3 공연 안내지(종이) · 줄 카드")
            + f'<div class="hh-atop" data-z style="--z:5" data-zl="z5 조작"><span class="hh-ib">{ic("x", 18)}</span>'
              f'<span class="hh-t">홈 정리<small>즐겨찾기 {N}개</small></span><span class="dn">완료</span></div>'
            + f'<div class="hh-ctl" data-z style="--z:5" data-zl="z5 넘김 순서(실린더)">{cylinder(0)}<span class="hh-cyll">이 순서대로 실린더가 돕니다</span></div>')
    f = phone(body, "brass", True, cls="hh hh-dk hh-arr", label="④ 홈 정리 — 즐겨찾기 순서",
              sub="떠 있는 「실버리움 연구 노트」를 두 번째 빈 자리로 끌어 놓아 보세요 — 스프링으로 맞물림. 무대는 흐려져 뒤로 물러나고(z0), 줄은 종이 카드(z3). 새 프로젝트 칸은 늘 맨 끝(옮길 수 없음).")
    f = f.replace("</figcaption>", '<button type="button" class="hh-reset" data-reset>처음으로</button></figcaption>', 1)
    return _live(f, "hh hh-dk hh-arr")


def home_wide():
    """⑤ 펼친 화면 — 패널 · 무대(모래시계 영역) · 오른쪽 제목판 요약(wide_fbs 구조)."""
    items = [("hour", "홈"), ("book", "서재"), ("star", "즐겨찾기"), ("note", "조사 수첩"), ("lock", "기밀 서고")]
    rows = "".join(f'<div class="it{" on" if t == "홈" else ""}">{ic(i, 16)}<span>{t}</span></div>' for i, t in items)
    sp = (f'<div class="hh-wsp" data-zl="z5 사이드 패널(테마를 따름)"><b class="wm">Civilight</b><div class="wr"></div>{rows}'
          f'<div class="it set">{ic("set", 16)}<span>앱 설정</span></div></div>')
    sums = ""
    for k in range(N + 1):
        if k < N:
            n, intro, meta, cd, cl = P[k]
            rl = f'<span class="hh-rl" style="--mc:{cd}"><i></i>{medal(14, 8, "currentColor")}<i></i></span>'
            rec = "".join(f'<div class="hc">{ic("pen", 12)}<span>{c}</span></div>' for c in RECENT[k])
            sums += (f'<div class="hmsum" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><span class="k">즐겨찾기 {k + 1} / {N}</span><b>{n}</b>{rl}'
                     f'<span class="i">{intro}</span><span class="m hh-m">{_meta(meta)}</span><span class="hh-sh">최근에 쓴 곳</span>{rec}'
                     f'<button type="button" class="hh-open" data-hm="open">{ic("book", 14)}열기</button></div>')
        else:
            sums += (f'<div class="hmsum new" data-k="{k}" aria-hidden="true"><span class="k">끝 칸</span><b>{NEW[0]}</b>'
                     f'<span class="hh-rl" style="--mc:#8A8D96"><i></i>{medal(14, 8, "currentColor")}<i></i></span><span class="i">{NEW[1]}</span>'
                     f'<button type="button" class="hh-open" data-hm="new">{ic("plus", 14)}새 프로젝트</button></div>')
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}">{medal(12, 8, P[k][3])}{P[k][0]}</button>' for k in range(N))
    summ = (f'<div class="hh-wsum" data-z style="--z:4" data-zl="z4 제목판 요약(음각 금 테 · 먹 유리)"><div class="hmsums">{sums}</div>'
            f'<div class="jh">프로젝트 바로 가기</div><div class="hmjs">{jump}</div></div>')
    st = (f'<div class="lqst hm6 fb hh-ws" data-bud="230000" data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6" data-lit="1" data-hue="{HUE0}" data-cmode="ga">'
          f'<div class="lqfb" style="color:#8FB2F2">{FB}</div><canvas role="img" aria-label="빛나는 수정 모래시계 — 패널 오른쪽 끝까지 꽉 찬 무대"></canvas>'
          f'<button type="button" class="hmplus" data-hm="new" aria-label="새 프로젝트" tabindex="-1" style="left:28.85%">{ic("plus", 26, 2)}</button></div>')
    wcx = 176
    sets = (f'<div class="hh-wst">'
            + layer(wall_svg(wcx, 610, 470, "w").replace('viewBox="0 0 610 470"', 'viewBox="0 0 610 470"'), .4, "z0 벽 · 기둥", cls="hh-np hh-nrm")
            + layer(arch_svg(wcx, 610, 470, "w", r=88, spring=120, bottom=360), .7, "z1 아치 창", cls="hh-np hh-scr hh-hole")
            + layer(f'<div class="hh-halo" style="margin:64px 0 0 26px"></div><div class="hh-rose slow" style="margin:49px 0 0 11px">{use("sy-rose", 330, 330)}</div>', 1, "z1 장미창 후광", cls="hh-np hh-scr hh-hole")
            + layer(f'<div class="hh-fog hh-f1" style="top:230px"><i></i></div>', 1.25, "z1 안개 ①", cls="hh-np hh-scr")
            + layer(f'<div class="hh-fog hh-f2 hh-rv" style="top:320px;height:150px"><i></i></div>', 1.8, "z1 안개 ②", cls="hh-np hh-scr")
            + layer('<div class="hh-beam" style="left:-6%;width:60%">' + cone("50%", "70%", "100%", "13deg", "rgba(196,210,255,.16)") + dust(30, .5, .42, "228,234,255") + '</div>', 2, "z2 달빛 줄기 + 먼지", cls="hh-np hh-scr")
            + '</div>')
    area = (f'<div class="hh-warea" data-z style="--z:5"><button type="button" class="hh-ib hh-arw" data-hm="prev" aria-label="이전 프로젝트">{ic("chev", 18, 1.8, "transform:rotate(90deg)")}</button>'
            f'{cylinder()}<button type="button" class="hh-ib hh-arw" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 1.8)}</button></div>')
    sbar = '<div class="sbar" style="position:absolute;top:0;left:150px;right:0;color:#EEE7D6;z-index:8"><span>9:41</span><span class="sbi"><i></i><i></i><i></i></span></div>'
    inner = (f'<div {sw_attrs("hmsw fbsw")} style="left:150px">{st}</div>{sets}'
             f'<div class="hh-stagecs">{summ}{area}{sbar}</div>{sp}{frame()}')
    f = wide(inner, "brass", True, w=760, h=470, label="⑤ 펼친 화면 — 패널 · 무대 · 오른쪽 제목판 요약",
             sub="지금 앱 8판 확정 구조(옆 요약) 그대로. 무대 세트는 모래시계 영역(패널과 요약 사이)에만, 바탕은 요약 뒤까지 끊김 없이 이어짐. 요약 판 = 음각 금 테 + 먹 유리(z4). 넘겨 보거나 「프로젝트 바로 가기」를 눌러 보세요 — 실린더 · 제목판 · 빛 색이 함께 바뀝니다(「열기」 연출은 ①에서).")
    f = f.replace('class="ph ', 'data-hmp="fbs" data-start="0" data-face="0" class="ph live hm hh-ph hh-wide ', 1).replace('<figure class="pf wide">', f'<figure class="pf wide hh hh-wd">{xp_button()}', 1)
    return f


# ═════════ 이음(JS) — 탐정 묶음 위에 얹는 작은 접착 ═════════
GLUE = r"""<script>
document.addEventListener('DOMContentLoaded', () => {
  // home.js는 탐정 시안의 프로젝트 이름을 읽는 말에 씀 → 이 시안의 이름으로
  const MAP = { '유리등 항로': '은빛 궁전의 밤', '소금 공국 연대기': '왕립 감찰원 기록', '잿빛 정원의 아이들': '동쪽 회랑의 편지', '등대지기 노트': '실버리움 연구 노트' };
  const fix = (s) => { let o = s || ''; for (const k in MAP) o = o.split(k).join(MAP[k]); return o; };
  const glow = (ph, st) => { const h = (st.dataset.hue || '1,1,1,1').split(',').map(Number), m = Math.max(h[0], h[1], h[2], .01);
    ph.style.setProperty('--hh-glow', `rgb(${h.slice(0, 3).map((x) => Math.round(Math.max(0, x / m) * 255)).join(',')})`); ph.style.setProperty('--hh-lit', (+st.dataset.lit || 0).toFixed(3)); };
  document.querySelectorAll('.ph.hh-ph').forEach((ph) => {
    const sw = ph.querySelector('.hmsw'), st = ph.querySelector('.lqst.hm6'), lv = ph.querySelector('.hmlive');
    const tidy = () => { if (sw) { const a = sw.getAttribute('aria-label'), b = fix(a); if (a !== b) sw.setAttribute('aria-label', b); } if (lv) { const t = fix(lv.textContent); if (t !== lv.textContent) lv.textContent = t; } };
    const mo = new MutationObserver(tidy); if (sw) mo.observe(sw, { attributes: true, attributeFilter: ['aria-label'] }); if (lv) mo.observe(lv, { childList: true, characterData: true, subtree: true }); tidy();
    if (st) { glow(ph, st); new MutationObserver(() => { glow(ph, st); ph.classList.toggle('hh-card', +(st.dataset.flip || 0) > .5); }).observe(st, { attributes: true, attributeFilter: ['data-hue', 'data-lit', 'data-flip'] }); }
  });
  // ① 모래시계를 누르면 아크릴 액자로(home.js의 뒤집기 — #hmcardrow 단추 길), 다시 누르면 모래시계로
  const row = document.getElementById('hmcardrow');
  if (row) {
    const ph = row.querySelector('.ph.hm'), sw = ph.querySelector('.hmsw'), st = ph.querySelector('.lqst.hm6'); let d = null;
    sw.addEventListener('pointerdown', (e) => { d = e.target.closest('button') || !e.target.closest('.lqst') ? null : { x: e.clientX, y: e.clientY }; });
    sw.addEventListener('pointerup', (e) => { if (!d) return; const m = Math.hypot(e.clientX - d.x, e.clientY - d.y); d = null; if (m > 6) return;
      row.querySelector(+(st.dataset.flip || 0) > .5 ? '[data-mlt="rev"]' : '[data-mlt="fwd"]').click(); });
    // 「열기」 — 액자 면이면 먼저 모래시계로 굳고 → 녹아 덮음. 열린 화면 이름은 지금 칸
    ph.querySelectorAll('.hh-open').forEach((b) => b.addEventListener('click', () => {
      const cur = ph.querySelector('.hmt[aria-hidden="false"]'); if (!cur || cur.classList.contains('new')) return;
      const k = +cur.dataset.k, nm = cur.querySelector('.hh-n').textContent, intro = cur.querySelector('.hh-i').textContent;
      ph.querySelectorAll('.hh-ovn').forEach((x) => { x.textContent = nm; }); ph.querySelectorAll('.hh-ovi').forEach((x) => { x.textContent = intro; });
      ph.querySelectorAll('.hh-ovc').forEach((x) => { x.textContent = cur.dataset.rc; }); ph.querySelectorAll('.hh-chk').forEach((x) => { x.hidden = +x.dataset.k !== k; }); ph.querySelectorAll('.hh-ovq').forEach((x) => { x.textContent = cur.dataset.q; });
      const go = () => row.querySelector('.hh-play').click();
      if (+(st.dataset.flip || 0) > .5) { row.querySelector('[data-mlt="rev"]').click(); setTimeout(go, 860); } else go();
    }));
  }
});
</script>"""


LAYERS = [
    ("바닥 · 3D 무대", "지금 앱 유리 모래시계(.lqst.hm6.fb) — 실시간 레이마칭, 빛 고리 · 빛줄기 · 매달린 실", "모래시계 자체 발광(프로젝트 빛 색), 바닥 되비침", "모래 흐름 · 기울기 · 넘기면 빛 색 보간", "그대로(<code>core/effects</code> AGSL)"),
    ("z0 벽 · 기둥", "남색 먹 기둥 둘(세로 홈 셋 · 주두 소용돌이) + 처마 띠 점 줄 — 밝은 무대는 흰 대리석", "금 머리카락 선 .42 · 기둥 안쪽 면만", "시차 0.4", "셰이더 바탕 패스 앞 <code>drawPath</code> 한 장(비트맵 캐시)"),
    ("z1 아치 창", "반원 아치 겹선 · 첨두 세 칸 · 장미 원 · 가로대 · 창턱 · 쐐기돌 / 달빛 유리(남 → 투명)", "스크린 섞기(밝은 무대는 곱하기), 모래시계 자리 구멍 마스크", "시차 0.7", "같은 그림을 <code>uBg</code> 위에 먼저 그리면 진짜 뒤(마스크 불필요)"),
    ("z1 장미창 후광", "장미창 330px 금 .20 + 둥근 빛(프로젝트 빛 색 × 켜짐)", "스크린, 구멍 마스크", "180초 한 바퀴 · 빛 색은 넘기는 손가락 그대로 · 끝 칸에서 꺼짐", "<code>graphicsLayer { rotationZ }</code> + <code>Brush.radialGradient(hue)</code>"),
    ("z1 안개 판 ① ② · z3 ③", "흐린 타원 덩이 반복(320px) — 뒤 · 가운데 · 앞 세 겹, 알파 .22 / .20 / .14", "스크린(밝은 무대는 흰빛 보통 섞기)", "가로로만 70 · 95(거꾸로) · 120초, 시차 1.25 · 1.8 · 3.4 — 밝기 변화 없음", "<code>ShaderBrush</code> 잡음 한 장을 <code>translationX</code>로 · 비용 A"),
    ("z1 바닥 원근선", "소실점(150, 300)으로 모이는 대리석 줄눈", "금 .30, 아래로 옅어짐", "시차 1.4", "<code>drawLine</code> 14개"),
    ("z2 빛", "달빛 줄기 하나 — 왼쪽 위 30°(-26° 기울인 원뿔) + 먼지 30", "스크린, 6px 흐림", "먼지 위로 6–18px/초, 줄기 밖은 안 보임", "<code>Brush.sweepGradient</code> + <code>Canvas</code> 점(비용 A–B)"),
    ("z4 극장 제목판", "실버니아 25 · 금 괘선 178px + 8잎 메달(가운데 점 = 프로젝트 색) · 명조 소개 · 고딕 메타(금 마름모 구분) · 네 모서리 금 꺾쇠", "먹 받침(가장자리 흐림) · 제목 글자 빛 번짐(프로젝트 색 22%)", "건너뛰는 페이드(지금 앱 그대로)", "<code>Text</code> + <code>drawBehind</code> 꺾쇠"),
    ("z4 앞무대 액자 테", "음각 금 겹선(.5 · 3.5px) + 위 가운데 작은 메달", "안쪽 그림자 — 광택 없음", "시차 4.5", "<code>drawRoundRect</code> 두 줄 + inset 그림자"),
    ("z5 조작", "메뉴 · 「사무소」 · 서재 / ‹ 열기 › / 실린더(다섯 약실 + 60눈금 고리)", "먹 · 머리카락 선만", "실린더 한 칸 72°, 스프링 0.42초(넘침 6%)", "<code>Animatable.animateTo(spring(0.55, 800))</code> · <code>rotationZ</code>"),
]


SECTIONS = [
    {"id": "hh", "title": "홈 — 사무소, 정밀 시안",
     "lede": "지금 앱 홈(실시간 3D 유리 모래시계 · 녹아 덮으며 열기 · 아크릴 액자)이 바닥이고, 그 위에 은빛 궁전 무대 세트를 층으로 쌓았다 — 기둥 · 아치 창 · 장미창 후광 · 안개 세 겹 · 대리석 바닥 · 달빛 줄기 속 먼지 · 앞무대 액자 테. 이름은 극장 제목판으로, 넘김 표시는 리볼버 실린더로. 넘기기 · 뒤집기 · 열기는 모두 실제로 돈다.",
     "items": [home_dark(), home_bright(), home_stills(), home_end(), home_arrange()],
     "notes": '<div style="margin-top:18px">' + home_wide() + "</div>"
              + '<h3 style="margin-top:22px">층 명세</h3>' + lay_table(LAYERS)
              + '<p class="note">빛은 화면마다 하나 — 아치 창으로 드는 달빛(왼쪽 위 30°)이고, 모래시계는 스스로 빛나는 주인공이다. 그림자는 오른쪽 아래. '
                '늘 움직이는 것: 모래 · 장미창 회전 · 안개 흐름 · 먼지 — 밝기는 바뀌지 않는다. 동작 줄이기면 안개 · 장미창 · 실린더 스프링이 멈추고 무대는 멈춘 그림.</p>'
              + '<p class="note"><b>참고안</b> — 실버 팰리스 메인 메뉴의 천문 시계 문자판 · 남색 · 금(research/sp-visual-survey.md ②), 사무소 아치 창가 책상(sp-launch-ui-screens.md N11), '
                '왕궁 흰 대리석 + 금 아치(⑤), 뽑기 「실린더를 한 칸씩 돌림」(sp-motion-vfx.md S4 · E5 mech.cylinder), 기억 금고 스포트라이트 · 먼지(④), 프롤로그 제목 카드(N8). '
                '안개 겹 시차는 리버스:1999 무대 원근(reverse1999-ui.md), 음각 액자 테는 빅토리아 판화 테(victorian-nouveau-steampunk-ornament.md).</p>'
              + GLUE},
]
