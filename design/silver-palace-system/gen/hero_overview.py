"""2판 정밀 시안 — 개요 · 프로젝트 패널 · 새 문서 시트 「진열장」 (접두사 ho-).

모티브: 실버 팰리스 메인 메뉴(남색 · 금 물결 그림 위 진열장 막대 · 정사각 아이콘 칸 · 천문 시계 문자판),
박물관 진열장(벽에 건 액자 그림 + 액자등), 도서관 카드 목록 서랍(색인 카드).
- 개요: 표지 = 액자등이 비추는 벽의 그림, 분류 = 카드 목록 서랍(누르면 실제로 앞으로 빠지며 안쪽 색인 카드가 보임).
- 이어 쓰기 = 지금 앱의 「수은 막이 쓸고 지나감」(액체 은, WebGL 원본)으로 원고가 열림(쓰는 자리는 제안).
- 패널: 노트 한 장이 왼쪽 경첩으로 돌며 펼쳐짐(sp-motion-vfx.md S6 · E15).
- 새 문서: 색인 카드 서랍에서 카드 한 장이 올라옴. 분류 알약을 누르면 카드 탭 자리 · 이름 · 소속이 바뀜.
범위: docs/00-scope.md 1절(개요 · 새 문서 · 프로젝트 패널) · 4절(새 문서 시트). 새 기능 없음.
"""
import math
import random

from base import ic, phone, wide, star4, medal, rule, astrolabe
from depth import layer, dust, xp_button, lay_table

PREFIX = "ho-"
USES_DM = True

# ───────── 예시 데이터 ─────────
PROJ = "은빛 궁전의 밤"
INTRO = "연회 다음 날 사라진 은 식기, 그리고 잠긴 식기장."
# (키, 이름, 아이콘, 개수, 예시, 서랍 속 색인 카드)
CATS = [
    ("won", "원고", "scroll", 6, "제1장 · 제2장 · 제3장", ["제3장 동쪽 회랑의 밤", "제2장 연회 다음 날", "제1장 안개 낀 도착"]),
    ("ps", "인물", "person", 12, "리안 · 에드먼드 · 마거릿", ["리안", "에드먼드 그레이", "마거릿"]),
    ("na", "국가", "flag", 3, "에일라 왕국 · 노르드 연방", ["에일라 왕국", "노르드 연방", "솔렌 공국"]),
    ("fa", "세력", "shield", 4, "왕립 감찰원 · 은세공 조합", ["왕립 감찰원", "은세공 조합", "왕궁 시종단"]),
    ("pl", "장소", "place", 7, "동쪽 회랑 · 왕궁 연회장", ["동쪽 회랑", "왕궁 연회장", "식기장"]),
    ("te", "용어", "term", 9, "실버리움 · 은빛 서약", ["실버리움", "은빛 서약", "연회 명부"]),
    ("ev", "사건", "event", 5, "은 식기 도난 · 왕궁 연회", ["은 식기 도난", "왕궁 연회", "열쇠 분실"]),
    ("nd", "노드", "nodes", 31, "의심 · 고용 · 목격", ["의심", "고용", "목격"]),
]
# 새 문서 알약: (키, 이름, 카드 탭 자리 %, 서랍 분류 키)
KINDS = [("ch", "장", 4, "won"), ("ps", "인물", 18, "ps"), ("na", "국가", 32, "na"), ("fa", "세력", 46, "fa"),
         ("pl", "장소", 60, "pl"), ("te", "용어", 74, "te"), ("ev", "사건", 74, "ev")]
NEWNAME = {"ch": "제4장 은의 행방", "ps": "클라라", "na": "솔렌 공국", "fa": "왕궁 시종단", "pl": "식기장", "te": "연회 명부", "ev": "열쇠 분실"}
DEST = [("개요", "home"), ("원고", "scroll"), ("추리 보드", "nodes"), ("위키", "wiki")]
CHS = [("1", "안개 낀 도착"), ("2", "연회 다음 날"), ("3", "동쪽 회랑의 밤")]
WIKI = [("person", "리안"), ("person", "에드먼드 그레이"), ("place", "동쪽 회랑"), ("term", "실버리움")]

SPRING = "linear(0,0.18 7%,0.55 17%,0.86 28%,1.02 39%,1.06 47%,1.04 56%,1 70%,0.995 80%,1)"

CSS = r"""
.ho .scr{background:transparent}
.ph.ho{--key:radial-gradient(70% 46% at 50% 6%,light-dark(rgba(255,246,226,.85),rgba(255,214,150,.07)),transparent 70%);
  /* 빛이 위 가운데(액자등)라 겹 그림자는 x 0 — 바로 아래로 */
  --e0:0 .5px 0 var(--shd),0 1px 2px var(--shc);
  --e1:0 .5px 0 var(--shd),0 1px 2px var(--shc),0 3px 6px -1px var(--shc),0 7px 14px -4px var(--shc);
  --e2:0 .5px 0 var(--shd),0 3px 6px -1px var(--shc),0 10px 18px -4px var(--shc),0 22px 36px -10px var(--shd);
  --e3:0 .5px 0 var(--shd),0 10px 18px -4px var(--shc),0 28px 44px -10px var(--shd),0 48px 70px -24px var(--shd)}
.ho .sbar{z-index:40}
/* z0 벽 */
.ho-wall{position:absolute;inset:0;background:
  radial-gradient(70% 38% at 50% 22%,light-dark(rgba(255,250,236,.9),rgba(64,76,130,.30)),transparent 72%),
  linear-gradient(light-dark(#EFE9DC,#0F1428),light-dark(#E7DFCE,#0B1022) 92%)}
.ho-wall .dado{position:absolute;left:0;right:0;top:var(--dado,330px);height:5px;
  border-top:1px solid color-mix(in srgb,var(--mk) 45%,transparent);border-bottom:.5px solid color-mix(in srgb,var(--mk) 25%,transparent);
  box-shadow:0 2px 3px -1px var(--shc)}
.ho-wall .floor{position:absolute;left:0;right:0;bottom:0;top:var(--floor,566px);
  background:linear-gradient(light-dark(#D9D0BE,#070A17),light-dark(#E4DCCB,#0A0E1F));box-shadow:0 -1px 0 color-mix(in srgb,var(--mk) 40%,transparent)}
.ho-wall .floor::before{content:"";position:absolute;left:12%;right:12%;top:-2px;height:16px;border-radius:50%;background:radial-gradient(closest-side,var(--shd),transparent);filter:blur(2px)}
/* z1 금 물결 판화 · 천문 시계 */
.ho-waves{position:absolute;left:0;right:0;top:var(--wt,34px);height:var(--wh,330px);color:light-dark(color-mix(in srgb,color-mix(in srgb,var(--mk) 70%,var(--ink)) 46%,transparent),color-mix(in srgb,var(--mk) 40%,transparent));
  -webkit-mask:linear-gradient(transparent,#000 16%,#000 70%,transparent);mask:linear-gradient(transparent,#000 16%,#000 70%,transparent)}
.ho-waves svg{display:block;width:100%;height:100%;overflow:hidden}
.ho-waves .drift{animation:ho-drift 48s linear infinite}
.ho-waves .drift.b{animation-duration:66s}
@keyframes ho-drift{to{transform:translateX(-56px)}}
.ho-astro{position:absolute;width:var(--as,300px);height:var(--as,300px);left:var(--ax,0);top:var(--ay,0);color:light-dark(color-mix(in srgb,color-mix(in srgb,var(--mk) 70%,var(--ink)) 36%,transparent),color-mix(in srgb,var(--mk) 32%,transparent))}
.ho-astro>div{width:100%;height:100%}
.ho-astro svg{width:100%;height:100%;display:block}
.ho-astro .ring-in{transform-box:fill-box;transform-origin:center;animation:ho-spin 90s linear infinite reverse}
@keyframes ho-spin{to{rotate:360deg}}
/* z2 액자등 빛 */
.ho-spill{position:absolute;left:0;right:0;top:var(--lt,62px);height:280px;pointer-events:none;
  background:radial-gradient(56% 62% at 50% 0%,light-dark(rgba(255,240,210,.8),rgba(255,210,140,.22)),transparent 74%)}
.ho-spill::before{content:"";position:absolute;left:22%;right:22%;top:-34px;height:46px;border-radius:50%;
  background:radial-gradient(closest-side,light-dark(rgba(255,236,200,.9),rgba(255,214,150,.30)),transparent);filter:blur(3px)}
.ho-beam{position:absolute;left:var(--bl,18px);right:var(--bl,18px);top:var(--lt,62px);height:var(--bh,178px);pointer-events:none;
  clip-path:polygon(33% 0,67% 0,100% 100%,0 100%);filter:blur(5px);
  background:linear-gradient(light-dark(rgba(255,238,200,.7),rgba(255,222,160,.26)),transparent 92%)}
.ho-dustbox{position:absolute;left:0;right:0;top:var(--lt,62px);height:var(--bh,178px);pointer-events:none}
/* z3 액자 */
.ho-fw{position:absolute;left:0;right:0;margin:0 auto;width:var(--fw,218px);top:var(--ft,76px)}
.ho-fm{position:relative;padding:9px;border-radius:2px;
  background-color:color-mix(in srgb,var(--mk) 58%,#1c140a);
  background-image:repeating-linear-gradient(90deg,rgba(0,0,0,.06) 0 1px,transparent 1px 3px),var(--fiber,none);
  box-shadow:0 0 0 .5px rgba(0,0,0,.7),inset 0 1.5px 0 rgba(255,238,196,.32),inset 1px 0 0 rgba(255,238,196,.12),inset 0 -2px 3px rgba(0,0,0,.5),inset -1px 0 0 rgba(0,0,0,.3),
    0 4px 6px -2px var(--shc),0 18px 24px -12px var(--shd)}
.ho-fm::before{content:"";position:absolute;inset:3.5px;border:1px dotted color-mix(in srgb,var(--mk) 35%,#000);border-radius:1px;pointer-events:none}
.ho-fm::after{content:"";position:absolute;inset:6.5px;box-shadow:0 0 0 .6px color-mix(in srgb,var(--mk) 70%,#fff 10%);pointer-events:none}
.ho-fm .rs{position:absolute;width:12px;height:12px;display:grid;place-items:center;z-index:2}
.ho-fm .rs svg{display:block}
.ho-mat{padding:2.5px;background:#090b14;box-shadow:inset 0 0 0 .5px color-mix(in srgb,var(--mk) 55%,transparent)}
.ho-pic{position:relative;aspect-ratio:16/9;overflow:hidden;background:#0b1029}
.ho-pic>svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.ho-pic::before{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;mix-blend-mode:screen;
  background:radial-gradient(80% 80% at 50% -14%,rgba(255,222,160,.34),rgba(255,222,160,.08) 48%,transparent 70%)}
.ho-pic::after{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;background:var(--grain,none) 0 0/120px 120px;opacity:.9;
  box-shadow:inset 0 7px 9px -5px rgba(0,0,0,.75),inset 0 0 16px rgba(0,0,0,.45)}
.ho-lamp{position:absolute;left:0;right:0;margin:0 auto;top:-13px;width:46%;height:7px;border-radius:4px;z-index:3;
  background-color:color-mix(in srgb,var(--mk) 50%,#18110a);background-image:repeating-linear-gradient(90deg,rgba(0,0,0,.08) 0 1px,transparent 1px 3px);
  box-shadow:inset 0 1px 0 rgba(255,238,196,.38),inset 0 -1px 1px rgba(0,0,0,.5),0 2px 3px rgba(0,0,0,.45)}
.ho-lamp::before,.ho-lamp::after{content:"";position:absolute;top:6px;width:1.5px;height:9px;background:color-mix(in srgb,var(--mk) 50%,#18110a);box-shadow:1px 1px 1px rgba(0,0,0,.4)}
.ho-lamp::before{left:24%}.ho-lamp::after{right:24%}
.ho-lamp i{position:absolute;left:10%;right:10%;bottom:-1px;height:1.5px;border-radius:1px;background:rgba(255,232,186,.95);filter:blur(.6px);box-shadow:0 1px 4px rgba(255,214,150,.8)}
/* 이름판 · 소개 */
.ho-plate{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:var(--pt,214px);padding:3px 14px 4px;display:flex;align-items:center;gap:7px;white-space:nowrap;
  background-color:color-mix(in srgb,var(--mk) 22%,var(--bg));--er:2px;font:400 16px/1.15 var(--fd);color:var(--ink);text-shadow:0 1px 0 var(--hi)}
.ho-intro{position:absolute;left:24px;right:24px;top:var(--it,241px);text-align:center;font:400 10.5px/1.45 var(--fsr);color:var(--ink2);text-shadow:0 0 3px var(--bg),0 0 7px var(--bg),0 0 7px var(--bg)}
/* 이어 쓰기 = 색인 카드 */
.ho-cont{left:16px;right:16px;top:var(--ct,261px);height:36px;padding:4px 10px 0 24px;display:flex;align-items:center;gap:8px;
  background-color:light-dark(#FFFDF7,#CFC6AE)!important;color:#1B1E30!important;border-radius:3px}
.ho-cont .tx{flex:1;min-width:0}
.ho-cont .k{display:block;font:500 8.5px/1.2 var(--fs);letter-spacing:.06em;color:#5d5a66}
.ho-cont b{display:block;font:600 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ho-cont .hd{position:absolute;left:0;right:0;top:3px;height:0;border-top:.5px solid rgba(138,106,53,.55)}
.ho-cont .cv{color:#5d5a66;display:grid}
.ho-rbn{position:absolute;left:9px;top:-3px;width:7px;height:26px;background:var(--ac);clip-path:polygon(0 0,100% 0,100% 100%,50% 80%,0 100%);
  filter:drop-shadow(1px 1px 0 rgba(0,0,0,.3))}
.ho-cont[data-ho-melt]{cursor:pointer}.ho-cont[data-ho-melt]:active{scale:.985}
/* 찾기 */
.ho-srch{position:absolute;left:16px;right:16px;top:var(--st,303px);height:28px;border-radius:14px;display:flex;align-items:center;gap:8px;padding:0 12px;
  font-size:11px;color:var(--ink2);background:color-mix(in srgb,var(--bg) 55%,var(--sf2));box-shadow:inset 0 0 0 1px var(--ln),inset 0 1px 2px var(--shc);pointer-events:auto}
/* 진열장 = 카드 목록 서랍장 */
.ho-cab{position:absolute;left:var(--kl,12px);right:var(--kr,12px);top:var(--kb,350px);height:var(--kh,213px);border-radius:3px 3px 2px 2px;
  background-color:light-dark(#6E6555,#070A18);background-image:var(--grain,none);background-size:120px 120px;
  box-shadow:inset 0 0 0 .5px rgba(0,0,0,.5),0 3px 4px var(--shc),0 20px 26px -16px var(--shd)}
.ho-corn{position:absolute;left:-5px;right:-5px;top:-8px;height:9px;border-radius:2px 2px 0 0;
  background-color:light-dark(#8A806C,#121834);border-bottom:1px solid color-mix(in srgb,var(--mk) 60%,transparent);
  box-shadow:inset 0 1px 0 var(--hi),0 2px 3px var(--shc)}
.ho-arch{position:absolute;left:0;right:0;margin:0 auto;top:-10px;width:54px;height:14px;color:var(--mk)}
.ho-plin{position:absolute;left:-4px;right:-4px;bottom:-6px;height:7px;border-radius:0 0 2px 2px;background-color:light-dark(#7C7360,#0C1126);
  border-top:.5px solid color-mix(in srgb,var(--mk) 45%,transparent);box-shadow:0 3px 4px var(--shd)}
.ho-grid{position:absolute;left:5px;right:5px;top:6px;bottom:6px;display:grid;grid-template-columns:var(--cols,1fr 1fr);grid-auto-rows:var(--rowh,37px);gap:4px}
.ho-dw{position:relative;border:0;padding:0;margin:0;background:none;font:inherit;color:inherit;cursor:pointer;text-align:left;
  box-shadow:inset 0 2px 4px rgba(0,0,0,.65);border-radius:2px}
.ho-fr{position:absolute;inset:0;border-radius:2px;display:flex;flex-direction:column;align-items:center;padding:3px 6px 0;transform-origin:50% 0;
  background-color:light-dark(#E6DDCB,#19203E);background-image:linear-gradient(172deg,var(--hi),transparent 45%,var(--lo));
  box-shadow:inset 0 1px 0 var(--hi),inset 0 -1.5px 0 rgba(0,0,0,.32),0 0 0 .5px rgba(0,0,0,.5),0 1.5px 1px -.5px rgba(0,0,0,.55);
  transition:transform .46s """ + SPRING + """,box-shadow .3s var(--e-std),filter .3s var(--e-std)}
.ho-fr::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:var(--fiber,none) 0 0/240px 240px;mix-blend-mode:multiply}
.ho-fr::after{content:"";position:absolute;inset:2.5px;border-radius:1px;pointer-events:none;
  box-shadow:inset 1px 1px 0 light-dark(rgba(0,0,0,.10),rgba(0,0,0,.45)),1px 1px 0 var(--hi),inset 0 0 0 .5px color-mix(in srgb,var(--mk) 22%,transparent)}
.ho-fr>*{position:relative;z-index:1}
.ho-dw:active .ho-fr{transform:translateY(.6px) scale(.992)}
.ho-lh{width:100%;height:23px;padding:1.5px;border-radius:1.5px;flex:none;
  background:color-mix(in srgb,var(--mk) 68%,#1a1208);box-shadow:0 0 0 .5px rgba(0,0,0,.55),0 1px 1px rgba(0,0,0,.35),inset 0 .5px 0 rgba(255,238,196,.35)}
.ho-lc{height:100%;display:grid;grid-template-columns:auto 1fr auto;grid-template-rows:11px 8.5px;column-gap:4px;align-items:center;padding:0 5px;
  background:light-dark(#FFFDF7,#D3CAB3);color:#1B1E30;box-shadow:inset 0 1px 2px rgba(0,0,0,.35)}
.ho-lc .i{display:grid;color:#4a4a58}
.ho-lc b{font:600 10.5px/1 var(--fsr);white-space:nowrap}
.ho-lc .n{font:500 12.5px/1 var(--fl);font-variant-numeric:oldstyle-nums;color:#1B1E30;position:relative;display:flex;align-items:center;gap:2px}
.ho-lc .n i{font-style:normal}
.ho-lc .n .n1,.ho-dw.add .ho-lc .n .n0{display:none}.ho-dw.add .ho-lc .n .n1{display:inline}
.ho-lc .n .st4{display:none}.ho-dw.add .ho-lc .n .st4{display:inline-block}
.ho-lc .ex{grid-column:1/-1;font:400 8px/1 var(--fs);color:#5d5a66;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ho-pull{margin-top:3px;display:block;color:var(--mk)}
/* 서랍 속 — 빠지면 보이는 우물 · 색인 카드 */
.ho-well{position:absolute;left:-9.5px;right:-9.5px;top:0;height:0;overflow:hidden;pointer-events:none;
  clip-path:polygon(6.4% 0,93.6% 0,100% 100%,0 100%);transition:height .46s """ + SPRING + """;
  background:linear-gradient(90deg,light-dark(#8C8068,#1B2246) 0 6.4%,rgba(0,0,0,.5) 6.5%,transparent 16%,transparent 84%,rgba(0,0,0,.5) 93.5%,light-dark(#8C8068,#1B2246) 93.6%),
    linear-gradient(light-dark(#2E281D,#020309),light-dark(#5A5040,#0E1430))}
.ho-well::after{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:rgba(0,0,0,.7);filter:blur(1px)}
.ho-ix{position:absolute;z-index:calc(10 - var(--i));left:calc(6% + var(--i) * 2.6%);right:calc(6% + var(--i) * 2.6%);bottom:calc(2px + var(--i) * 12px);height:13px;
  background:light-dark(#FFFDF7,#D8CFB8);box-shadow:0 -.5px 0 rgba(0,0,0,.25),0 3px 4px rgba(0,0,0,.6);filter:brightness(calc(1 - var(--i) * .13))}
.ho-ix b{position:absolute;top:-10px;height:11px;min-width:30%;max-width:calc(97% - var(--tx));left:var(--tx);border-radius:3px 3px 0 0;background:inherit;padding:1px 4px 0;
  font:600 7.8px/10px var(--fsr);color:#1B1E30;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ho-ix.g{background:light-dark(#2B2F45,#3A4170)}
.ho-ix.g b{background:light-dark(#2B2F45,#3A4170);color:#F2EBDC;font:500 7.5px/10px var(--fs)}
.ho-dw.on{z-index:12}
.ho-dw.on .ho-fr{transform:translateY(var(--pull,60px)) scale(1.145);box-shadow:inset 0 1px 0 var(--hi),inset 0 -1.5px 0 rgba(0,0,0,.32),0 0 0 .5px rgba(0,0,0,.5),var(--e3)}
.ho-dw.on .ho-well{height:calc(var(--pull,60px) + 1px)}
.ph.ho-dopen .ho-dw:not(.on) .ho-fr{filter:brightness(.6) saturate(.7)}
.ph.ho-dopen .ho-dimx{filter:brightness(.62) saturate(.8);transition:filter .3s}
.ho-dimx{transition:filter .3s}
.ho-dw.add .ho-fr{animation:ho-bump .5s var(--e-std)}
@keyframes ho-bump{30%{transform:translateY(-1.5px) scale(1.01)}60%{transform:translateY(.8px)}}
.ho-dw.empty{cursor:default}
.ho-dw.empty .ho-fr::after,.ho-dw.empty .ho-fr::before{display:none}
.ho-dw.empty .ho-fr{background:light-dark(rgba(0,0,0,.28),rgba(0,0,0,.35));box-shadow:inset 0 2px 5px rgba(0,0,0,.55),inset 0 0 0 .5px rgba(0,0,0,.4);justify-content:center;flex-direction:row;gap:5px;
  font-size:10px;color:light-dark(#F2EEE5,var(--ink2))}
.ho-dw.empty .pl{width:18px;height:18px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ink2) 70%,transparent);border:0}
.ho-seal{width:9px;height:9px;border-radius:50%;background:radial-gradient(circle at 38% 32%,color-mix(in srgb,var(--cr) 70%,#fff) 0 14%,var(--cr) 40%,color-mix(in srgb,var(--cr) 60%,#000));
  box-shadow:0 0 0 1px color-mix(in srgb,var(--cr) 70%,#000),1px 1.5px 1.5px rgba(0,0,0,.45);display:inline-block;flex:none}
/* z4 진열장 유리 — 가장자리 선만 */
.ho-glass{position:absolute;left:calc(var(--kl,12px) + 2px);right:calc(var(--kr,12px) + 2px);top:calc(var(--kb,350px) + 2px);height:calc(var(--kh,213px) - 4px);pointer-events:none;border-radius:2px;
  background:light-dark(rgba(255,255,255,.04),rgba(200,210,255,.018));
  box-shadow:inset 1px 1px 0 light-dark(rgba(255,255,255,.75),rgba(255,255,255,.16)),inset -1px -1px 0 light-dark(rgba(0,0,0,.12),rgba(0,0,0,.45)),inset 0 0 0 2px light-dark(rgba(255,255,255,.12),rgba(255,255,255,.025))}
.ho-glass i{position:absolute;width:7px;height:7px;border-color:color-mix(in srgb,var(--mk) 80%,transparent);border-style:solid;border-width:0}
.ho-glass i:nth-child(1){left:-1px;top:-1px;border-left-width:1.5px;border-top-width:1.5px}.ho-glass i:nth-child(2){right:-1px;top:-1px;border-right-width:1.5px;border-top-width:1.5px}
.ho-glass i:nth-child(3){left:-1px;bottom:-1px;border-left-width:1.5px;border-bottom-width:1.5px}.ho-glass i:nth-child(4){right:-1px;bottom:-1px;border-right-width:1.5px;border-bottom-width:1.5px}
.ph.ho-dopen .ho-glass{opacity:.35;transition:opacity .3s}
/* z5 조작 */
.ho-top{position:absolute;left:0;right:0;top:24px;height:42px;display:flex;align-items:center;justify-content:space-between;padding:0 6px;pointer-events:auto}
.ho-top .ib{cursor:pointer;color:var(--ink);background:none;border:0}
.ho .fab{pointer-events:auto;cursor:pointer;border:0;right:16px;bottom:12px;width:46px;height:46px;border-radius:14px}
.ho-c5{pointer-events:none}
.ho-dw,.ho-cont{pointer-events:auto}
.ho-c5>*{pointer-events:auto}
/* 이어 쓰기 → 원고(액체 은 전환의 다음 화면) */
.ph.ho .trA,.ph.ho .trB{background:transparent}
.ph.ho .trA{z-index:0}
.ph.ho.xp .trA{transform-style:preserve-3d;overflow:visible}
.ho-ms{position:absolute;inset:0;background-color:var(--bg);background-image:var(--key),var(--grain,none);background-size:100% 100%,180px 180px;padding:24px 0 0}
.ho-ms .mbar{height:46px;display:flex;align-items:center;gap:4px;padding:0 6px}
.ho-ms .mbar .ib{cursor:pointer;border:0;background:none;color:var(--ink)}
.ho-ms .mbar .t{flex:1;min-width:0}
.ho-ms .mbar .t small{display:block;font-size:9.5px;color:var(--ink2);letter-spacing:.04em}
.ho-ms .mbar .t b{display:block;font:400 17px/1.15 var(--fd)}
.ho-ms .pg{position:absolute;left:14px;right:14px;top:80px;bottom:-8px;padding:16px 16px;border-radius:3px 3px 0 0;background-color:var(--pp);color:var(--ppi);
  background-image:linear-gradient(158deg,var(--hi),transparent 42%,var(--lo)),repeating-linear-gradient(transparent 0 19px,color-mix(in srgb,var(--ppi) 6%,transparent) 19px 20px);box-shadow:var(--e2)}
.ho-ms .sc{font:500 11px/1.6 var(--fsr);padding:6px 10px;margin:0 0 12px;background:color-mix(in srgb,var(--ppi) 88%,transparent);color:var(--pp);border-radius:2px}
.ho-ms .ln{font:400 11.5px/1.75 var(--fsr);margin:0 0 10px}
.ho-ms .ln .w{display:block;font:600 9.5px/1.4 var(--fs);color:var(--mk);letter-spacing:.04em}
.ho-ms .car{display:inline-block;width:1.5px;height:13px;background:var(--ac);vertical-align:-2px;margin-left:1px;animation:ho-car 1.1s steps(2) infinite}
@keyframes ho-car{50%{opacity:0}}
/* 패널 — 노트 한 장, 왼쪽 경첩 */
.ho-shade{position:absolute;inset:0;opacity:0;pointer-events:none;transition:opacity .45s var(--e-std);
  background:linear-gradient(90deg,rgba(3,5,14,.72),rgba(3,5,14,.46) 70%,rgba(3,5,14,.40))}
.ph.ho-pn-on .ho-shade.pn,.ph.ho-sh-on .ho-shade.sh{opacity:1;pointer-events:auto;cursor:pointer}
.ho-pnw{position:absolute;left:0;top:0;bottom:0;width:var(--pnw,250px);perspective:720px;perspective-origin:0 50%;pointer-events:none}
.ho-pn{position:absolute;inset:0;transform-origin:0 50%;transform:rotateY(84deg);visibility:hidden;pointer-events:none;
  background-color:var(--pp);color:var(--ink);background-image:linear-gradient(90deg,rgba(0,0,0,.24),transparent 26px),linear-gradient(170deg,var(--hi),transparent 40%);
  box-shadow:1px 0 0 color-mix(in srgb,var(--pp) 80%,#000),2px 0 0 light-dark(#E9E3D6,#2A3157),3px 0 0 color-mix(in srgb,var(--pp) 70%,#000),4px 0 0 light-dark(#E4DDCF,#262D52),
    5px 0 0 color-mix(in srgb,var(--mk) 40%,#000),18px 0 34px -12px rgba(0,0,0,.8),7px 0 10px -5px rgba(0,0,0,.6);
  transition:transform .34s var(--e-acc),visibility 0s .34s;padding:38px 14px 0 24px;display:flex;flex-direction:column}
.ho-pn::before,.ho-card::before{content:"";position:absolute;inset:0;pointer-events:none;background:var(--fiber,none) 0 0/240px 240px;mix-blend-mode:multiply;border-radius:inherit}
.ho-pn>*,.ho-card>*{position:relative}
.ho-pn>.ho-spine,.ho-pn>.ho-prb,.ho-pn>.ho-pwm,.ho-card>.ho-tab{position:absolute}
.ho-pwm{right:-58px;bottom:34px;width:190px;height:190px;pointer-events:none;color:color-mix(in srgb,var(--mk) 22%,transparent)}
.ho-pwm>div,.ho-pwm svg{width:100%;height:100%;display:block}
.ho-pn::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(0,0,0,.15),rgba(0,0,0,.7));opacity:1;transition:opacity .34s var(--e-acc)}
.ph.ho-pn-on .ho-pn,.ho-pn.static{transform:none;visibility:visible;pointer-events:auto;transition:transform .66s """ + SPRING + """,visibility 0s}
.ph.ho-pn-on .ho-pn::after,.ho-pn.static::after{opacity:0;transition:opacity .5s var(--e-dec)}
.ho-spine{position:absolute;left:0;top:0;bottom:0;width:12px;background-color:light-dark(#2A2F4A,#070A19);
  background-image:linear-gradient(90deg,rgba(255,255,255,.06),transparent 40%,rgba(0,0,0,.35)),var(--grain,none);background-size:100% 100%,90px 90px;
  box-shadow:inset -1px 0 0 color-mix(in srgb,var(--mk) 50%,transparent)}
.ho-spine::after{content:"";position:absolute;left:5.5px;top:6px;bottom:6px;width:1px;background:repeating-linear-gradient(transparent 0 3px,color-mix(in srgb,var(--mk) 80%,transparent) 3px 7px)}
.ho-prb{position:absolute;right:12px;top:-2px;width:8px;height:62px;background:var(--mk);clip-path:polygon(0 0,100% 0,100% 100%,50% 84%,0 100%);filter:drop-shadow(1px 2px 1px rgba(0,0,0,.4))}
.ho-pname{font:400 20px/1.2 var(--fd);margin:0 16px 2px 0}
.ho-pn .rule{margin:2px 26px 10px 0;width:auto}
.ho-pbs{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.ho-pb{height:44px;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:9.5px;color:var(--ink);white-space:nowrap;
  box-shadow:inset 0 0 0 1px var(--ln);cursor:pointer}
.ho-pn .ho-srch{position:relative;left:auto;right:auto;top:auto;margin:9px 0 10px}
.ho-dest{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.ho-dc{aspect-ratio:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:9.5px;white-space:nowrap;color:var(--ink);border-radius:3px;cursor:pointer;
  box-shadow:inset 0 0 0 .6px color-mix(in srgb,var(--mk) 75%,transparent),inset 0 0 0 2.6px color-mix(in srgb,var(--mk) 8%,transparent),inset 0 0 0 3.1px color-mix(in srgb,var(--mk) 40%,transparent),inset 0 3px 6px -2px var(--shc)}
.ho-dc.on{color:var(--ac);background:color-mix(in srgb,var(--ac) 12%,transparent);font-weight:500}
.ho-pcap{font:500 9.5px/1 var(--fs);letter-spacing:.1em;color:var(--ink2);margin:12px 0 3px;display:flex;align-items:center;gap:6px}
.ho-pcap::after{content:"";flex:1;height:1px;background:var(--hl)}
.ho-pi{height:25px;display:flex;align-items:center;gap:8px;font-size:11.5px;color:var(--ink);cursor:pointer;position:relative}
.ho-pi .no{width:14px;font:500 12px/1 var(--fl);color:var(--ink2);text-align:center}
.ho-pi .i{width:14px;display:grid;color:var(--ink2)}
.ho-pi.cur::before{content:"";position:absolute;left:-10px;top:7px;width:3px;height:11px;border-radius:1px;background:var(--ac)}
.ho-pset{margin-top:auto;border-top:1px solid var(--hl);height:44px;display:flex;align-items:center;gap:9px;font-size:11.5px;margin-bottom:6px;cursor:pointer}
/* 새 문서 — 색인 카드 서랍에서 카드 한 장 */
.ho-shw{position:absolute;inset:0;pointer-events:none}
.ho-card{position:absolute;left:8px;right:8px;top:var(--sct,238px);bottom:28px;padding:10px 14px 0;border-radius:4px 4px 0 0;pointer-events:auto;
  background-color:light-dark(#FFFDF7,#1D2446);color:var(--ink);
  background-image:linear-gradient(170deg,var(--hi),transparent 40%,var(--lo)),repeating-linear-gradient(transparent 0 25px,color-mix(in srgb,var(--ls) 9%,transparent) 25px 26px);background-position:0 0,0 60px;
  box-shadow:0 -.5px 0 rgba(0,0,0,.2),0 -10px 26px -10px var(--shd),inset 0 1px 0 var(--hi);
  transform:translateY(115%);visibility:hidden;transition:transform .3s var(--e-acc),visibility 0s .3s}
.ph.ho-sh-on .ho-card{transform:none;visibility:visible;transition:transform .62s """ + SPRING + """ .12s,visibility 0s}
.ph.ho-filing .ho-card{transform:translateY(115%);transition:transform .38s var(--e-acc)}
.ho-tab{position:absolute;top:-15px;left:var(--tab,17%);width:20%;height:16px;border-radius:4px 4px 0 0;background:inherit;background-color:light-dark(#FFFDF7,#1D2446);
  box-shadow:0 -1px 0 rgba(0,0,0,.12),inset 0 1px 0 var(--hi);font:600 9.5px/16px var(--fsr);text-align:center;color:var(--ink);transition:left .42s """ + SPRING + """}
.ho-card .hd{display:flex;align-items:center;justify-content:space-between}
.ho-card .hd b{font:400 18px/1.2 var(--fd)}
.ho-card .hd .x{width:30px;height:30px;display:grid;place-items:center;cursor:pointer;color:var(--ink2);margin-right:-6px}
.ho-card .rl{height:3px;margin:5px 0 10px;border-top:1px solid color-mix(in srgb,var(--mk) 75%,transparent);border-bottom:.5px solid color-mix(in srgb,var(--mk) 55%,transparent)}
.ho-seg{display:flex;height:30px;border-radius:15px;padding:2px;box-shadow:inset 0 0 0 1px var(--ln);font-size:10.5px}
.ho-seg button{flex:1 1 auto;border:0;background:none;color:var(--ink2);font:inherit;border-radius:13px;padding:0 6px;white-space:nowrap;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:1px;
  transition:background .2s var(--e-std),color .2s}
.ho-seg button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.ho-seg .more{flex:none;padding:0 7px 0 8px}
.ho-seg .more .ev{display:none}.ph[data-hok=ev] .ho-seg .more .ev{display:inline}.ph[data-hok=ev] .ho-seg .more .ot{display:none}
.ho-seg .more[aria-pressed=true] svg{color:var(--bg)}
.ho-fl{margin-top:11px}
.ho-fl .lb{font:500 9.5px/1 var(--fs);letter-spacing:.06em;color:var(--ink2);margin-bottom:4px;display:flex;gap:5px}
.ho-fl .lb em{font-style:normal;color:color-mix(in srgb,var(--ink2) 70%,transparent)}
.ho-in{height:28px;display:flex;align-items:center;gap:6px;border-bottom:1px solid var(--ln);font:400 13px/1 var(--fsr);color:var(--ink)}
.ho-in.ph0{color:color-mix(in srgb,var(--ink2) 75%,transparent);font-size:11.5px}
.ho-in .car{width:1.5px;height:15px;background:var(--ac);animation:ho-car 1.1s steps(2) infinite}
.ho-in .cp{height:22px;flex:none;white-space:nowrap;padding:0 9px;border-radius:11px;display:inline-flex;align-items:center;font:400 11px/1 var(--fs);box-shadow:inset 0 0 0 1px var(--ln)}
.ho-in .hsep{color:var(--ink2);display:grid}
.ho-in .cv{margin-left:auto;color:var(--ink2);display:grid}
.ho-in.no{border-bottom-style:dashed;font:400 10.5px/1 var(--fs);color:var(--ink2)}
.ho-v{display:none}
.ph[data-hok=ch] .ho-v[data-for~=ch],.ph[data-hok=ps] .ho-v[data-for~=ps],.ph[data-hok=na] .ho-v[data-for~=na],.ph[data-hok=fa] .ho-v[data-for~=fa],
.ph[data-hok=pl] .ho-v[data-for~=pl],.ph[data-hok=te] .ho-v[data-for~=te],.ph[data-hok=ev] .ho-v[data-for~=ev]{display:flex}
.ho-go{display:flex;justify-content:flex-end;margin-top:14px}
.ho-go .btn{cursor:pointer;border:0}
.ho-dfr{position:absolute;left:4px;right:4px;bottom:-4px;height:62px;border-radius:3px 3px 0 0;display:flex;flex-direction:column;align-items:center;padding-top:8px;pointer-events:auto;
  background-color:light-dark(#F6F1E4,#19203E);background-image:linear-gradient(170deg,var(--hi),transparent 45%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px;
  box-shadow:inset 0 1px 0 var(--hi),0 0 0 .5px rgba(0,0,0,.5),0 -6px 14px -6px var(--shd);
  transform:translateY(80px);visibility:hidden;transition:transform .3s var(--e-acc) .1s,visibility 0s .4s}
.ph.ho-sh-on .ho-dfr{transform:none;visibility:visible;transition:transform .36s var(--e-dec),visibility 0s}
.ph.ho-filing .ho-dfr{transform:translateY(80px);transition:transform .3s var(--e-acc) .26s}
.ho-dfr .ho-lh{width:132px}
.ho-dfr .ho-lc{grid-template-rows:20px;justify-items:center;grid-template-columns:1fr}
.ho-dfr .ho-lc b{font-size:11px}
.ho-dfr::before{content:"";position:absolute;left:0;right:0;top:-1px;height:6px;background:linear-gradient(rgba(0,0,0,.35),transparent);pointer-events:none}
.ho-replay{font-size:11px;margin:6px 6px 0 0;padding:2px 10px;border-radius:10px;border:1px solid var(--line,#ccc);background:none;cursor:pointer;color:inherit}
/* 펼친 화면 */
.ho-wd .ho-pn{width:200px;right:auto}
.ho-wd .ho-pname{font-size:18px}
.ho-wd .ho-pn{padding-top:26px}
.ho-wd .ho-pwm{width:120px;height:120px;right:-44px;bottom:50px}
.ho-wd .ho-dest{grid-template-columns:1fr 1fr}
.ho-wd .ho-dc{aspect-ratio:auto;height:30px;flex-direction:row;justify-content:flex-start;gap:7px;padding-left:9px}
.ho-wd .ho-pi{height:23px}
.ho-wd .ho-pcap{margin-top:9px}
.ho-wd .ho-grid .ho-dw:nth-last-child(-n+2){grid-column:span 2}
.ho-wd .ho-side{position:absolute;left:446px;right:18px;top:36px}
.ho-wd .ho-side .ho-plate{position:relative;top:auto;margin:0;font-size:18px}
.ho-wd .ho-side .ho-intro{position:relative;left:auto;right:auto;top:auto;text-align:left;margin:8px 0 12px}
.ho-wd .ho-side .ho-cont{position:relative;left:auto;right:auto;top:auto}
.ho-wd .ho-side .ho-srch{position:relative;left:auto;right:auto;top:auto;margin-top:12px}
@media (prefers-reduced-motion:reduce){.ho-waves .drift,.ho-astro .ring-in,.ho-in .car,.ho-ms .car{animation:none}}
body.rm .ho-waves .drift,body.rm .ho-astro .ring-in,body.rm .ho-in .car,body.rm .ho-ms .car{animation:none}
"""

# ───────── 그림 · 장식 ─────────
_UID = [0]


def _uid():
    _UID[0] += 1
    return _UID[0]


def painting():
    """표지 그림 — 달밤의 에일라 왕궁과 동쪽 회랑, 물에 비친 불빛. 16:9(320×180), 그림 속이라 고정 색."""
    u = _uid()
    rnd = random.Random(7)
    stars = "".join(f'<circle cx="{rnd.uniform(0, 320):.1f}" cy="{rnd.uniform(4, 88):.1f}" r="{rnd.uniform(.3, .9):.2f}" fill="#f4ecd6" opacity="{rnd.uniform(.35, .95):.2f}"/>' for _ in range(48))
    win = "#f2c46d"
    wins = ""
    for r_, y in enumerate((96, 116)):
        for i in range(9):
            x = 116 + i * 10.5
            lit = (i * 7 + r_ * 3) % 5 != 0
            wins += f'<path d="M{x} {y + 12}v-9a2.2 2.2 0 0 1 4.4 0v9z" fill="{win if lit else "#26305a"}" opacity="{.92 if lit else 1}"/>'
    arches = "".join(f'<path d="M{226 + i * 11} 136v-14a4 4 0 0 1 8 0v14z" fill="#e9b765" opacity="{.85 if i % 3 else .55}"/>' for i in range(7))
    west = "".join(f'<rect x="{46 + i * 10}" y="116" width="3.5" height="7" fill="{win}" opacity="{.7 if i % 2 else .35}"/>' for i in range(5))
    palace = (f'<path d="M40 140V108h58v32z"/><path d="M222 140V104h84v36z"/>'
              f'<path d="M94 140V72l10-22 10 22v68z"/><path d="M206 140V72l10-22 10 22v68z"/>'
              f'<path d="M110 140V88h100v52z"/><path d="M134 88q26-46 52 0z"/><path d="M158.6 52h2.8v-16h-2.8z"/><circle cx="160" cy="34" r="2.4"/>'
              f'<path d="M110 88h100v2.5H110z" fill="#1c2550"/>')
    refl_streaks = "".join(f'<rect x="{x}" y="{146 + k * 4.5}" width="{w - k * .8:.1f}" height="1.1" fill="{win}" opacity="{.45 - k * .07:.2f}"/>'
                           for x, w in ((117, 6), (138, 5), (159, 6), (180, 5), (201, 5), (230, 8), (252, 7), (274, 8)) for k in range(5))
    trees = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#050816"/>' for x, y, r in
                    ((4, 140, 16), (20, 134, 13), (34, 142, 11), (304, 136, 15), (318, 128, 14), (290, 144, 10)))
    return (f'<svg viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'<defs><linearGradient id="hos{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1029"/><stop offset=".55" stop-color="#1b2552"/>'
            f'<stop offset=".82" stop-color="#3b4372"/><stop offset="1" stop-color="#5b5272"/></linearGradient>'
            f'<radialGradient id="hom{u}"><stop offset="0" stop-color="#f4e9c8" stop-opacity=".42"/><stop offset="1" stop-color="#f4e9c8" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="how{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121a3c"/><stop offset="1" stop-color="#05081a"/></linearGradient>'
            f'<filter id="hob{u}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter>'
            f'<filter id="hob2{u}" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="3.5"/></filter></defs>'
            f'<rect width="320" height="180" fill="url(#hos{u})"/>{stars}'
            f'<circle cx="252" cy="38" r="34" fill="url(#hom{u})"/><circle cx="252" cy="38" r="10.5" fill="#f2e8cb"/>'
            f'<circle cx="249" cy="35" r="2.2" fill="#d8cdaa" opacity=".6"/><circle cx="255.5" cy="41" r="1.6" fill="#d8cdaa" opacity=".5"/>'
            f'<path d="M0 118C40 104 70 112 100 106S170 98 210 108 280 100 320 110V180H0Z" fill="#161e42"/>'
            f'<g fill="#0b1127">{palace}</g>'
            f'<g filter="url(#hob{u})" opacity=".8">{arches}{wins}</g>{arches}{wins}{west}'
            f'<rect x="0" y="140" width="320" height="40" fill="url(#how{u})"/>'
            f'<g transform="translate(0 280) scale(1 -1)" opacity=".22" fill="#0b1127">{palace}</g>{refl_streaks}'
            f'<rect x="0" y="139.5" width="320" height="1" fill="#8d93b8" opacity=".25"/>'
            f'<rect x="0" y="126" width="320" height="18" fill="#c9cbe0" opacity=".09" filter="url(#hob2{u})"/>{trees}</svg>')


def gold_waves(w=300, h=330, L=56):
    """금 물결 판화 — 아르누보 · 우키요에풍 너울 줄 + 끝이 말린 물마루 + 판화 결(평행 선 셋) + 새 떼. 한 주기(L)만큼 흘러 끊김 없이 돈다."""
    def f(t):
        return math.sin(t) + .38 * math.sin(2 * t - .8)
    tc = max((i / 400 * 2 * math.pi for i in range(400)), key=f)
    rows_a, rows_b = "", ""
    for i in range(int(h / 34) + 1):
        y0, ph, A = 20 + i * 34, i * 1.15, 7.5 + (i % 2) * 2.2
        def path(dy=0.0):
            pts = []
            x = -L
            while x <= w + 2 * L:
                t = 2 * math.pi * x / L + ph
                pts.append(f"{x:.1f} {y0 + dy - A * f(t):.1f}")
                x += 3
            return "M" + "L".join(pts)
        g = f'<path d="{path()}" stroke-width=".9"/>'
        for k, op in ((1, .55), (2, .34), (3, .2)):
            g += f'<path d="{path(3.3 * k)}" stroke-width=".55" opacity="{op}"{" stroke-dasharray=\"1.2 1.8\"" if k == 3 else ""}/>'
        # 물마루 — 앞으로 말리는 소용돌이
        k0 = math.floor((-L * 2 * math.pi / L + ph - tc) / (2 * math.pi))
        for k in range(k0, k0 + int((w + 3 * L) / L) + 2):
            xc = (tc - ph + 2 * math.pi * k) * L / (2 * math.pi)
            if xc < -L or xc > w + 2 * L:
                continue
            yc = y0 - A * f(tc)
            r0, sp = 4.6, []
            for s in range(0, 31):
                q = s / 30
                r = r0 * (1 - .78 * q)
                a = -math.pi / 2 + q * 3 * math.pi
                sp.append(f"{xc + r * math.cos(a):.1f} {yc + r0 + r * math.sin(a):.1f}")
            g += f'<path d="M{"L".join(sp)}" stroke-width=".8"/>'
            g += f'<circle cx="{xc + 8:.1f}" cy="{yc - 2:.1f}" r=".7" fill="currentColor" stroke="none"/><circle cx="{xc + 11:.1f}" cy="{yc + 1:.1f}" r=".5" fill="currentColor" stroke="none"/>'
        if i % 2:
            rows_b += g
        else:
            rows_a += g
    birds = "".join(f'<path d="M{x} {y}q2.2-2 4.4 0q2.2-2 4.4 0" stroke-width=".7"/>' for x, y in ((28, 10), (40, 6), (52, 12), (238, 8), (250, 14)))
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round">'
            f'<g class="drift">{rows_a}</g><g class="drift b">{rows_b}</g>{birds}</svg>')


def pull_svg(w=30):
    return (f'<svg class="ho-pull" width="{w}" height="6" viewBox="0 0 30 6" aria-hidden="true">'
            '<path d="M1 .8H29" stroke="currentColor" stroke-width="1.1"/><path d="M4.5 1Q15 7.4 25.5 1" fill="rgba(0,0,0,.45)" stroke="currentColor" stroke-width=".9"/>'
            '<circle cx="2.6" cy="1" r=".9" fill="currentColor"/><circle cx="27.4" cy="1" r=".9" fill="currentColor"/></svg>')


def arch_svg():
    return ('<svg class="ho-arch" viewBox="0 0 54 14" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".8">'
            '<path d="M2 13.5h14M38 13.5h14M18 13.5V8a9 9 0 0 1 18 0v5.5"/><path d="M21 13.5V8.5a6 6 0 0 1 12 0v5" stroke-width=".5"/>'
            '<circle cx="27" cy="6.4" r="1.3" fill="currentColor"/></svg>')


# ───────── 조각 ─────────
def frame_html(cover_w=200, top=76, pos=""):
    fw = cover_w + 18 + 5
    rs = "".join(f'<span class="rs" style="{p}">{medal(10)}</span>' for p in ("left:-1px;top:-1px", "right:-1px;top:-1px", "left:-1px;bottom:-1px", "right:-1px;bottom:-1px"))
    return (f'<div class="ho-fw" style="--fw:{fw}px;--ft:{top}px;{pos}"><span class="ho-lamp"><i></i></span>'
            f'<div class="ho-fm">{rs}<div class="ho-mat"><div class="ho-pic">{painting()}</div></div></div></div>')


def cont_card(style="", melt=False):
    act = ' role="button" tabindex="0" data-ho-melt="f"' if melt else ""
    return (f'<div class="ppr ho-cont"{act} style="{style}"><i class="hd"></i><i class="ho-rbn"></i>'
            f'<span class="tx"><span class="k">이어 쓰기 · 어제</span><b>제2장 · 연회 다음 날</b></span><span class="cv">{ic("chevr", 15)}</span></div>')


def srch(txt="이름 · 본문 찾기", style=""):
    return f'<div class="ho-srch" style="{style}">{ic("search", 14)}<span>{txt}</span></div>'


def drawer(c, interactive=True, add=False):
    key, name, icon, n, ex, docs = c
    tabs = ["2%", "26%", "50%"]
    ix = "".join(f'<span class="ho-ix" style="--i:{i}"><b style="--tx:{tabs[i % 3]}">{d}</b></span>' for i, d in enumerate(docs))
    ix += f'<span class="ho-ix g" style="--i:3"><b style="--tx:72%">{name} {n}</b></span>'
    attrs = ' data-ho-dw=""' if interactive else ""
    return (f'<button type="button" class="ho-dw{" add" if add else ""}" data-ho-cat="{key}"{attrs} aria-label="{name} {n}개">'
            f'<span class="ho-well" aria-hidden="true">{ix}</span>'
            f'<span class="ho-fr"><span class="ho-lh"><span class="ho-lc"><span class="i">{ic(icon, 10, 1.7)}</span><b>{name}</b>'
            f'<span class="n"><i class="n0">{n}</i><i class="n1">{n + 1}</i>{star4(8)}</span><span class="ex">{ex}</span></span></span>{pull_svg()}</span></button>')


def cabinet(style="", interactive=True):
    cells = "".join(drawer(c, interactive) for c in CATS)
    cells += (f'<span class="ho-dw empty"><span class="ho-fr"><span class="pl">{ic("plus", 11)}</span>분류 추가</span></span>'
              f'<button type="button" class="ho-dw" data-ho-cat="arc" aria-label="보관한 문서 3개"><span class="ho-fr"><span class="ho-lh"><span class="ho-lc">'
              f'<span class="i"><i class="ho-seal"></i></span><b>보관한 문서</b><span class="n"><i class="n0">3</i></span>'
              f'<span class="ex">숨긴 장 · 위키 문서</span></span></span>{pull_svg()}</span></button>')
    return (f'<div class="ho-cab" style="{style}"><span class="ho-corn"></span>{arch_svg()}<div class="ho-grid">{cells}</div><span class="ho-plin"></span></div>')


def wall(dado=332, floor=572):
    return layer(f'<div class="ho-wall" style="--dado:{dado}px;--floor:{floor}px"><i class="dado"></i><i class="floor"></i></div>', 0, "z0 남색 벽 · 결 · 징두리 금 선 · 바닥")


def deco(ax=0, ay=0, size=300, wt=34, wh=330):
    return layer(f'<div class="ho-waves" style="--wt:{wt}px;--wh:{wh}px">{gold_waves(300 if wh < 400 else 640, wh)}</div>'
                 f'<div class="ho-astro" style="--ax:{ax}px;--ay:{ay}px;--as:{size}px"><div class="slow">{astrolabe(220, hand=False)}</div></div>',
                 1, "z1 금 물결 판화(48 · 66초 흐름) · 천문 시계(180초 한 바퀴)", style="pointer-events:none")


def light(lt=62, bh=178, bl=18):
    return layer(f'<div class="ho-spill" style="--lt:{lt}px"></div><div class="ho-beam" style="--lt:{lt}px;--bh:{bh}px;--bl:{bl}px"></div>',
                 2, "z2 그림 조명 · 액자등 빛 원뿔 + 벽에 번진 빛", style="pointer-events:none")


def dustl(lt=62, bh=178, cx=.5):
    return layer(f'<div class="ho-dustbox" style="--lt:{lt}px;--bh:{bh}px">{dust(22, cx, .62, "255,232,196")}</div>', 3.6, "z3.5 빛 속 먼지 22", style="pointer-events:none")


def glass(style=""):
    return layer(f'<div class="ho-glass" style="{style}"><i></i><i></i><i></i><i></i></div>', 4, "z4 진열장 유리 한 장 — 가장자리 선 · 금 꺾쇠만", style="pointer-events:none")


def topbar(pn=False):
    a = ' data-ho-pn=""' if pn else ""
    return (f'<div class="ho-top"><button type="button" class="ib" aria-label="프로젝트 패널"{a}>{ic("menu")}</button>'
            f'<button type="button" class="ib" aria-label="더 보기">{ic("more")}</button></div>')


def overview_layers(pn=False, sh=False, open_cat=None, melt=False, add=None):
    """개요 한 화면(휴대폰) — 층 z0‥z5."""
    paper = (frame_html()
             + '<div class="ho-plate engr brush">' + medal(9) + PROJ + medal(9) + '</div>'
             + f'<div class="ho-intro">{INTRO}</div>'
             + cont_card(melt=melt))
    cab = cabinet()
    if open_cat:
        cab = cab.replace(f'class="ho-dw" data-ho-cat="{open_cat}"', f'class="ho-dw on" data-ho-cat="{open_cat}"', 1)
    if add:
        cab = cab.replace(f'class="ho-dw" data-ho-cat="{add}"', f'class="ho-dw add" data-ho-cat="{add}"', 1)
    fab = (f'<button type="button" class="fab" aria-label="새 문서"{" data-ho-sh=\"\"" if sh else ""}>{ic("plus", 22)}</button>')
    return (wall() + deco(-20 + 20, -4, 300)
            + light()
            + layer(f'<div class="ho-dimx" style="position:absolute;inset:0">{paper}</div>{cab}', 3, "z3 액자 그림 · 이름판 · 색인 카드 · 서랍장", style="pointer-events:none")
            + dustl()
            + glass()
            + layer(topbar(pn) + srch() + fab, 5, "z5 조작 · 위 막대 · 찾기 · +", cls="ho-c5"))


def _live(f, cls, extra_ph="", reset=""):
    f = f.replace('class="ph ', f'class="ph live ho {extra_ph} ', 1).replace(f'<figure class="pf {cls}">', f'<figure class="pf {cls}">{xp_button()}', 1)
    if reset:
        f = f.replace("</figcaption>", reset + "</figcaption>", 1)
    return f


def manuscript():
    return (f'<div class="ho-ms"><div class="mbar"><button type="button" class="ib" data-ho-melt="b" aria-label="개요로">{ic("back")}</button>'
            f'<span class="t"><small>{PROJ} · 원고</small><b>제2장 연회 다음 날</b></span><span class="ib">{ic("more")}</span></div>'
            f'<div class="pg"><div class="sc">아침. 왕궁 식기장 앞. 자물쇠는 잠긴 그대로다.</div>'
            f'<p class="ln"><span class="w">리안</span>열두 벌 가운데 넷. 언제 마지막으로 세셨죠?</p>'
            f'<p class="ln"><span class="w">에드먼드 그레이</span>어젯밤 연회가 끝나고 제가 직접 셌습니다.</p>'
            f'<p class="ln"><span class="w">마거릿</span>동쪽 회랑에 불이 켜져 있었어요<span class="car"></span></p></div></div>')


# ═════════ 1. 개요 · 어둡게 — 이어 쓰기 = 액체 은 수은 막 전환 ═════════
def ov_dark():
    inner = (f'<div class="trL trA">{overview_layers(melt=True)}</div><div class="trL trB">{manuscript()}</div>'
             '<canvas class="lqo" aria-hidden="true"></canvas>')
    f = phone(inner, "brass", True, cls="ho-f1", label="개요 · 어둡게 — 액자등이 비추는 남색 벽, 카드 목록 서랍장",
              sub="「이어 쓰기」 색인 카드를 눌러 보세요 — 지금 앱의 액체 은 전환 「수은 막이 쓸고 지나감」(같은 높이 화면끼리, WebGL 원본)으로 제2장 원고가 열리고, 원고의 ← 로 거꾸로 돌아옵니다. 서랍을 누르면 앞으로 빠집니다. 포인터를 움직이면 층이 깊이만큼 따라옵니다(앱: 기울기).")
    f = f.replace('class="ph ', 'data-tr="sweep" class="ph lqt tr-sweep ', 1)
    return _live(f, "ho-f1")


# ═════════ 2. 개요 · 밝게 ═════════
def ov_light():
    f = phone(overview_layers(add="ps"), "brass", False, cls="ho-f2", label="개요 · 밝게 — 회반죽 벽 · 금 · 먹 물결 판화",
              sub="밝은 무대는 남색 대신 회반죽 벽, 물결 판화는 금과 먹을 섞은 선. 액자등 빛은 따뜻한 흰빛으로 벽에 번지고 그림자는 바로 아래로. 인물 서랍 = 방금 새 카드가 들어간 상태(개수 12 → 13, 남보라 별).")
    return _live(f, "ho-f2")


# ═════════ 3. 서랍 연 상태 ═════════
def ov_drawer():
    f = phone(overview_layers(open_cat="ps"), "brass", True, cls="ho-f3", label="서랍 연 상태 — 인물 서랍이 앞으로 빠짐",
              sub="아무 서랍이나 눌러 보세요 — 서랍이 스프링으로 앞으로 빠지며(1.145배 · 아래로 60) 안쪽 우물과 색인 카드 넷(맨 뒤는 먹 안내 카드)이 보이고, 나머지는 어두워집니다. 다시 누르거나 빈 곳을 누르면 들어갑니다. 앱에서는 이 0.46초 뒤 그대로 분류 페이지로 이어짐(흐름 그대로).")
    return _live(f, "ho-f3", "ho-dopen")


# ═════════ 4. 프로젝트 패널 ═════════
def panel_html(static=False, cur="개요"):
    dest = "".join(f'<div class="ho-dc{" on" if n == cur else ""}">{ic(i, 18)}<span>{n}</span></div>' for n, i in DEST)
    ch = "".join(f'<div class="ho-pi{" cur" if n == "2" else ""}"><span class="no">{n}</span>{t}</div>' for n, t in CHS)
    wk = "".join(f'<div class="ho-pi"><span class="i">{ic(i, 13)}</span>{t}</div>' for i, t in WIKI)
    return (f'<div class="ho-pn{" static" if static else ""}"><span class="ho-spine"></span><span class="ho-prb"></span>'
            f'<div class="ho-pname">{PROJ}</div>{rule("end")}'
            f'<div class="ho-pbs"><div class="ho-pb">{ic("book", 16)}서재로</div><div class="ho-pb">{ic("set", 16)}프로젝트 설정</div><div class="ho-pb">{ic("star", 16)}즐겨찾기</div></div>'
            f'{srch("프로젝트 찾기")}<div class="ho-dest">{dest}</div>'
            f'<div class="ho-pcap">장</div>{ch}<div class="ho-pcap">위키</div>{wk}'
            f'<div class="ho-pwm" aria-hidden="true"><div class="slow r">{astrolabe(190, hand=False)}</div></div>'
            f'<div class="ho-pset">{ic("set", 16)}앱 설정</div></div>')


def ov_panel():
    body = (overview_layers(pn=True)
            + layer('<div class="ho-shade pn" data-ho-pnx=""></div>', 4.5, "z4.5 그늘(흐림 없음) — 패널 쪽이 더 짙음", style="pointer-events:none")
            + layer(f'<div class="ho-pnw">{panel_html()}</div>', 5, "z5 패널 · 노트 한 장(왼쪽 경첩)", style="pointer-events:none"))
    f = phone(body, "brass", True, cls="ho-f4", label="프로젝트 패널 — 노트를 펼치듯 왼쪽 경첩으로",
              sub="그늘을 눌러 닫고 ≡ 를 눌러 다시 열어 보세요 — 노트 한 장이 84°에서 스프링(0.66초)으로 펼쳐지고 펼쳐질수록 종이의 그늘이 걷힙니다. 목적지 넷은 메인 메뉴의 정사각 칸(지금 = 보라), 지금 쓰는 장에는 보라 책갈피 선.")
    return _live(f, "ho-f4", "ho-pn-on", '<button type="button" class="ho-replay" data-ho-replay="pn">다시 열기</button>')


# ═════════ 5. 새 문서 시트 ═════════
def sheet_html():
    seg = "".join(f'<button type="button" data-ho-k="{k}" aria-pressed="{"true" if k == "ps" else "false"}">{n}</button>' for k, n, _, _ in KINDS[:6])
    seg += f'<button type="button" class="more" data-ho-k="ev" aria-pressed="false"><span class="ot">그 밖</span><span class="ev">사건</span>{ic("chev", 11)}</button>'
    names = "".join(f'<div class="ho-in ho-v" data-for="{k}">{NEWNAME[k]}<span class="car"></span></div>' for k, *_ in KINDS)
    aff = (f'<div class="ho-fl ho-v" data-for="ps" style="flex-direction:column"><div class="lb">소속<em>선택</em></div>'
           f'<div class="ho-in"><span class="cp">에일라 왕국</span><span class="hsep">{ic("chevr", 12)}</span><span class="cp">왕립 감찰원</span><span class="cv">{ic("chev", 13)}</span></div></div>'
           f'<div class="ho-fl ho-v" data-for="fa" style="flex-direction:column"><div class="lb">속한 국가<em>선택</em></div>'
           f'<div class="ho-in"><span class="cp">에일라 왕국</span><span class="cv">{ic("chev", 13)}</span></div></div>'
           f'<div class="ho-fl ho-v" data-for="ev" style="flex-direction:column"><div class="lb">속한 사건<em>선택</em></div>'
           f'<div class="ho-in"><span class="cp">왕궁 연회</span><span class="cv">{ic("chev", 13)}</span></div></div>'
           f'<div class="ho-fl ho-v" data-for="ch na pl te" style="flex-direction:column"><div class="lb">소속</div>'
           f'<div class="ho-in no">이 분류는 소속이 없어요</div></div>')
    card = (f'<div class="ho-card"><span class="ho-tab">인물</span>'
            f'<div class="hd"><b>새 문서</b><span class="x" data-ho-shx="" role="button" aria-label="닫기">{ic("x", 17)}</span></div><div class="rl"></div>'
            f'<div class="ho-seg" role="group" aria-label="분류">{seg}</div>'
            f'<div class="ho-fl"><div class="lb">이름</div>{names}</div>'
            f'<div class="ho-fl"><div class="lb">한 줄 설명<em>선택</em></div><div class="ho-in ph0">한 줄로 적어요</div></div>'
            f'{aff}<div class="ho-go"><button type="button" class="btn" data-ho-go="">{ic("check", 15)}만들기</button></div></div>')
    front = (f'<div class="ho-dfr"><span class="ho-lh"><span class="ho-lc"><b>새 문서</b></span></span>{pull_svg(36)}</div>')
    return f'<div class="ho-shw">{card}{front}</div>'


def ov_sheet():
    body = (overview_layers(sh=True)
            + layer('<div class="ho-shade sh" data-ho-shx=""></div>', 4.5, "z4.5 그늘(흐림 없음)", style="pointer-events:none")
            + layer(sheet_html(), 5, "z5 색인 카드 서랍 · 새 문서 카드", style="pointer-events:none"))
    f = phone(body, "brass", False, cls="ho-f5", label="새 문서 시트 — 색인 카드 서랍에서 카드 한 장",
              sub="분류 알약을 눌러 보세요 — 카드 위 탭이 그 분류의 자리로 미끄러지고 이름 · 소속 칸이 바뀝니다(인물 = 국가 › 세력, 세력 = 속한 국가, 국가 · 장소 · 용어 · 장 = 소속 없음, 그 밖 ▾ = 사건). 「만들기」를 누르면 카드가 서랍으로 내려가고 뒤 개요의 그 분류 서랍에 카드가 들어갑니다. + 로 다시 열기.")
    f = f.replace('class="ph ', 'data-hok="ps" class="ph ', 1)
    return _live(f, "ho-f5", "ho-sh-on", '<button type="button" class="ho-replay" data-ho-replay="sh">다시 열기</button>')


# ═════════ 6. 펼친 화면 ═════════
def ov_wide():
    paper = (frame_html(180, 50, "left:220px;right:auto;margin:0")
             + '<div class="ho-side"><div class="ho-plate engr brush">' + medal(9) + PROJ + medal(9) + '</div>'
             + f'<div class="ho-intro">{INTRO}</div>{cont_card()}{srch()}</div>')
    cabst = "--kl:214px;--kr:16px;--kb:232px;--kh:142px;--cols:repeat(4,1fr)"
    cab = cabinet(cabst)
    body = (layer('<div class="ho-wall" style="--dado:216px;--floor:392px"><i class="dado"></i><i class="floor"></i></div>', 0, "z0 남색 벽")
            + layer(f'<div class="ho-waves" style="--wt:0px;--wh:300px;left:200px">{gold_waves(440, 300)}</div>'
                    f'<div class="ho-astro" style="--ax:200px;--ay:-60px;--as:300px"><div class="slow">{astrolabe(220, hand=False)}</div></div>', 1, "z1 금 물결 · 천문 시계", style="pointer-events:none")
            + layer('<div class="ho-spill" style="--lt:36px;left:180px;right:auto;width:260px"></div><div class="ho-beam" style="--lt:36px;--bh:150px;left:200px;right:auto;width:220px"></div>', 2, "z2 액자등 빛", style="pointer-events:none")
            + layer(paper + cab, 3, "z3 액자 · 서랍장", style="pointer-events:none")
            + layer(f'<div class="ho-dustbox" style="--lt:36px;--bh:150px;left:200px;right:auto;width:240px">{dust(18, .5, .6, "255,232,196")}</div>', 3.6, "z3.5 먼지", style="pointer-events:none")
            + glass(cabst)
            + layer(panel_html(static=True), 4.6, "z4.6 패널(늘 보임)", style="pointer-events:none")
            + layer(f'<div class="ho-top" style="left:200px;top:0"><span></span><button type="button" class="ib" aria-label="더 보기">{ic("more")}</button></div>'
                    f'<button type="button" class="fab" aria-label="새 문서">{ic("plus", 22)}</button>', 5, "z5 조작", cls="ho-c5"))
    f = wide(body, "brass", True, label="펼친 화면 — 패널이 늘 보이고, 벽 · 액자 · 서랍장이 넓게",
             sub="펼친 화면(840dp)은 노트 한 장(패널)이 왼쪽에 늘 펼쳐져 있다(경첩 움직임 없음). 오른쪽 벽에 액자와 이름판 · 이어 쓰기 · 찾기, 아래 서랍장은 4열 — 분류 여덟 + 분류 추가 + 보관한 문서. 서랍은 여기서도 눌러 빠집니다.")
    return f.replace('class="ph ', 'class="ph live ho ho-wd ', 1).replace('<figure class="pf wide">', f'<figure class="pf wide">{xp_button()}', 1)


LAYERS = [
    ("z0 벽", "남색 벽(밝게: 회반죽) + 결 + 징두리 금 선 한 줄 + 바닥", "액자등 하나 — 위 가운데. 벽 위쪽이 밝고 아래로 감쇠, 바닥 띠에 서랍장 그림자", "없음",
     "<code>Modifier.background(Brush.verticalGradient)</code> + 결 <code>ImageShader</code>"),
    ("z1 무대 장식", "금 물결 판화(너울 줄 + 말린 물마루 + 평행 선 셋 + 새 떼, 금 30%) · 천문 시계(금 26%)", "판에 새긴 선, 그림자 없음", "물결 48 · 66초에 한 주기 흐름(두 겹 시차) · 시계 180초 한 바퀴 · 안쪽 고리 90초 거꾸로",
     "<code>Canvas drawPath</code> 미리 그린 비트맵 + <code>graphicsLayer { translationX; rotationZ }</code> — 비용 A"),
    ("z2 그림 조명", "액자등 원뿔(따뜻한 흰빛 20%) + 벽에 번진 빛", "따뜻한 흰빛 — 어두운 벽 16–26%, 밝은 벽 70%, 5px 흐림", "없음(밝기 고정 — 깜빡임 없음)", "<code>Brush.radialGradient</code> + 사다리꼴 <code>Path</code> 채우기"),
    ("z3 액자 · 종이 · 서랍", "도금 액자(평면 금 + 솔결 + 구슬 점선 + 안쪽 머리카락 선) · 그림 = 달밤 왕궁 · 이름판(음각) · 색인 카드 · 서랍 앞판 + 황동 라벨 틀 + 컵 손잡이", "위에서 빛 → 액자 윗변 밝음 · 아랫변 어둠, 그림 윗부분에 액자 그림자 7px, 벽에 아래로 그림자 18px · 서랍 빠지면 e3",
     "서랍: 스프링 0.46초(넘침 6%) 아래로 60 · 1.145배, 우물 높이 함께. 카드 반동 0.5초",
     "<code>graphicsLayer { translationY; scaleX/Y; shadowElevation }</code> + <code>spring(0.55, 700)</code>, 우물 = <code>clipPath</code> 사다리꼴"),
    ("z3.5 먼지", "빛 원뿔 안 먼지 22", "원뿔 밖은 안 보임", "위로 6–18px/초", "<code>Canvas</code> 점 22개(비용 A)"),
    ("z4 유리", "진열장 유리 한 장 — 왼 · 위 밝은 선 1px, 오른 · 아래 어두운 선, 금 꺾쇠 넷", "반사 · 광택 없음", "서랍 열면 35%로 옅어짐", "<code>drawRect</code> 선 두 줄"),
    ("z4.5 그늘", "먹 그늘(패널 쪽 72% → 반대쪽 40%), 흐림 없음", "—", "0.45초 들어옴", "<code>Modifier.background(Brush.horizontalGradient)</code>"),
    ("z5 패널 · 시트 · 조작", "패널 = 노트 한 장(먹 책등 + 금실 바느질 + 금 책갈피) · 새 문서 = 색인 카드 + 서랍 앞판 · 단추 · 찾기 · +", "패널 그림자 오른쪽 18px, 펼쳐질수록 종이 그늘 걷힘", "패널: 84° → 0° 스프링 0.66초 · 시트: 앞판 0.36초 → 카드 0.62초(0.12초 늦게) · 탭 0.42초",
     "패널 <code>graphicsLayer { rotationY; transformOrigin = TransformOrigin(0f, .5f); cameraDistance = 12f * density }</code>(E15) · 시트 <code>animateFloatAsState(spring)</code>"),
    ("실제 효과", "이어 쓰기 → 원고: 「수은 막이 쓸고 지나감」(지금 앱 <code>core/effects</code> 액체 은 AGSL의 WebGL 원본). 개요 → 원고는 같은 높이 화면끼리라 이 전환을 골랐다(제안 — 「누른 카드가 녹아 펼쳐짐」은 앱에서 쓰지 않음)", "물결 띠 + 매달린 방울", "앞 0.76초 · 뒤 0.57초", "그대로 — 지금 앱 효과(쓰는 자리만 제안)"),
]

SCRIPT = r"""<script>
(() => {
  const KN = { ch: '장', ps: '인물', na: '국가', fa: '세력', pl: '장소', te: '용어', ev: '사건' };
  const TAB = { ch: '2%', ps: '17%', na: '32%', fa: '47%', pl: '62%', te: '77%', ev: '77%' };
  const CAT = { ch: 'won', ps: 'ps', na: 'na', fa: 'fa', pl: 'pl', te: 'te', ev: 'ev' };
  const rm = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const closeDw = (ph) => { ph.querySelectorAll('.ho-dw.on').forEach((x) => x.classList.remove('on')); ph.classList.remove('ho-dopen'); };
  const melt = (ph, back) => {
    const L = typeof LQ2 !== 'undefined' ? LQ2 : null, v = L && L.views.find((x) => x.host === ph && x.id);
    if (!v) { ph.classList.toggle('bshow', !back); return; }
    const at = v.t || 0; if (back ? at < .5 : at > .5) return;
    v.freeze = null; v.an = { m: rm() ? { t0: -1e9, dur: 1, rev: back } : { t0: performance.now(), dur: back ? 570 : 760, rev: back } }; v.dirty = true; L.freeze('.ho-none', 0);
  };
  const setK = (ph, k) => { ph.dataset.hok = k; ph.querySelectorAll('[data-ho-k]').forEach((x) => x.setAttribute('aria-pressed', x.dataset.hoK === k ? 'true' : 'false'));
    const t = ph.querySelector('.ho-tab'); if (t) { t.textContent = KN[k]; t.style.left = TAB[k]; } };
  document.addEventListener('click', (e) => {
    const t = e.target, rp = t.closest('[data-ho-replay]');
    if (rp) { const ph = rp.closest('.pf').querySelector('.ph'), c = rp.dataset.hoReplay === 'pn' ? 'ho-pn-on' : 'ho-sh-on';
      ph.classList.remove(c, 'ho-filing'); void ph.offsetWidth; setTimeout(() => ph.classList.add(c), rm() ? 0 : 380); return; }
    const ph = t.closest('.ph.ho'); if (!ph) return; let b;
    if ((b = t.closest('[data-ho-dw]'))) { const on = b.classList.contains('on'); closeDw(ph); if (!on) { b.classList.add('on'); ph.classList.add('ho-dopen'); } return; }
    if (ph.classList.contains('ho-dopen')) { closeDw(ph); return; }
    if ((b = t.closest('[data-ho-melt]'))) { melt(ph, b.dataset.hoMelt === 'b'); return; }
    if (t.closest('[data-ho-pn]')) { ph.classList.add('ho-pn-on'); return; }
    if (t.closest('[data-ho-pnx]')) { ph.classList.remove('ho-pn-on'); return; }
    if (t.closest('[data-ho-sh]')) { ph.classList.remove('ho-filing'); ph.classList.add('ho-sh-on'); return; }
    if (t.closest('[data-ho-shx]')) { ph.classList.remove('ho-sh-on'); return; }
    if ((b = t.closest('[data-ho-k]'))) { setK(ph, b.dataset.hoK); return; }
    if (t.closest('[data-ho-go]')) { const k = ph.dataset.hok; ph.classList.add('ho-filing');
      setTimeout(() => { ph.classList.remove('ho-sh-on'); const d = ph.querySelector(`.ho-dw[data-ho-cat="${CAT[k]}"]`);
        if (d) { d.classList.remove('add'); void d.offsetWidth; d.classList.add('add'); } }, rm() ? 0 : 560); return; }
  });
})();
</script>"""

SECTIONS = [
    {"id": "ho", "title": "개요 · 패널 · 새 문서 — 진열장, 정밀 시안",
     "lede": "1판의 평평한 목록을 박물관 벽과 카드 목록 서랍장으로 다시 쌓았다. 표지는 액자등이 비추는 벽의 그림, 분류는 눌러서 정말 앞으로 빠지는 서랍, 이어 쓰기는 지금 앱의 액체 은 전환(수은 막)으로 원고가 열린다. 패널은 노트 한 장이 왼쪽 경첩으로 펼쳐지고, 새 문서는 색인 카드 서랍에서 카드 한 장이 올라온다. 뒤 벽에서는 금 물결 판화가 천천히 흐르고 천문 시계가 돈다.",
     "items": [ov_dark(), ov_drawer(), ov_light(), ov_panel(), ov_sheet()],
     "notes": '<div style="margin-top:18px">' + ov_wide() + "</div>"
              + '<h3 style="margin-top:22px">층 명세</h3>' + lay_table(LAYERS)
              + '<p class="note">빛은 화면마다 하나 — 액자 위 액자등(위 가운데)이라 그림자는 모두 바로 아래로 진다(액자 · 서랍장 · 열린 서랍). 늘 움직이는 것은 금 물결 흐름 · 천문 시계 · 빛 속 먼지 셋이고 밝기는 바뀌지 않는다. 동작 줄이기면 모두 멈추고 서랍 · 패널 · 시트는 바로 바뀐다. 그림 위에 빛 반사 줄은 없다(광택 금지) — 깊이는 액자 그림자 · 그림 위 7px 그늘로만.</p>'
              + '<p class="note"><b>참고안</b> — 실버 팰리스 메인 메뉴(남색 · 금 아르누보 물결 그림 위 황동 진열장 막대 · 가운데 아치 · 정사각 아이콘 칸 · 두 번째 쪽 빈 칸 · 위 천문 시계 문자판: research/sp-visual-survey.md V2 · sp-launch-ui-screens.md 3절), 17173 체험 리뷰 「패널을 열 때마다 수사 노트를 펼치는 느낌」(sp-motion-vfx.md S6 · E15 노트 펼치기), 바이오쇼크 · 빅토리아풍 게임 UI의 황동 라벨 틀 · 음각 금속(bioshock-and-victorian-game-ui.md), 리버스:1999 「딱딱한 종이 관성」(reverse1999-ui.md) — 서랍 · 카드 스프링. 도서관 카드 목록(라벨 틀 + 컵 손잡이 + 안내 카드)은 일반 가구 형태만 따랐다.</p>'
              + SCRIPT},
]
