"""탐정 모션 · 배치 시안 — index.html 생성기.

실행(저장소 맨 위에서): python3 design/detective-motion/gen/build.py
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from base import L, D, vars_css, root_css, ic, medal, star4, cap_rule, phone, wide, THEME  # noqa: E402
from screens import SCREENS, WIDE  # noqa: E402
from motions import FX, REF, EZ, EZ_NAME  # noqa: E402
from refs import REFS  # noqa: E402
import focus  # noqa: E402
import gl as glx  # noqa: E402
import liquid  # noqa: E402
import credits  # noqa: E402
import material  # noqa: E402
import apply6
import home  # noqa: E402
import html as _html  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "index.html"
VER = THEME["plugin"]["version"]

CSS = """
/* VOICE  조용하고 단정한 설계 문서 — 시안을 고르는 사람을 위한 보드
   IDEA   탐정 사무소의 사건 파일철: 흑백 종이, 금 머리카락 선 자막, 끝에 원이 달린 선
   PICTURE 휴대폰 화면 자체(배치 시안 27장)와 재생되는 모션 무대 12개
   COLOUR 탐정 테마 토큰 그대로: 먹 흑백이 주색, 보라 · 남보라 · 금 · 라일락 · 은 · 발광은 작은 표식만
   TYPE   Noto Serif KR(제목 · 장면) + Noto Sans KR(UI · 본문) — 읽기 명조 프리셋의 미리보기 대체
   LAYOUT 위: 원칙 · 모션 어휘 / 가운데: 모션 시트 / 아래: 화면별 가 · 나 · 다 + 추천안 다크 · 펼침 / 끝: 참고안 · 참고자료 · 질문 */
:root{color-scheme:light;__L__}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){color-scheme:dark;__D__}}
:root[data-theme=dark]{color-scheme:dark;__D__}
/* light-dark() 대신 두 벌 — 키프레임 안 var()가 light-dark()를 다크로 풀어 버리는 문제를 피한다 */
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:64px}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 'Noto Sans KR',system-ui,sans-serif;overflow-x:clip}
.serif{font-family:'Noto Serif KR',serif}
a{color:var(--link)}
.wrap{max-width:1240px;margin:0 auto;padding:0 max(16px,3vw)}
header.pg{padding:40px 0 18px;border-bottom:1px solid var(--line)}
header.pg h1{font:600 clamp(30px,4vw,44px)/1.1 'Noto Serif KR',serif;margin:0 0 6px;letter-spacing:-.01em}
.pgcap{display:flex;align-items:center;gap:0;width:min(420px,70%);margin:6px 0 14px}
.pgcap i{flex:1;border-top:1px solid var(--markL)}
.lead2{max-width:70ch;margin:0;color:var(--ink2)}
.lead2 b{color:var(--ink)}
.nav{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;gap:6px;align-items:center;overflow-x:auto;padding-top:8px;padding-bottom:8px}
.nav a{flex:none;font-size:13px;color:var(--ink);text-decoration:none;padding:6px 10px;border-radius:999px}
.nav a:hover{background:var(--sc)}
.nav .sp2{flex:1}
.tg{flex:none;font:600 13px 'Noto Sans KR',sans-serif;min-height:36px;padding:0 12px;border-radius:999px;border:1px solid var(--line2);background:var(--surf);color:var(--ink);cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.tg[aria-pressed=true]{background:var(--prim);color:var(--onPrim);border-color:var(--prim)}
.tg:focus-visible,.play:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
section.blk{padding:40px 0 8px}
h2.sh2{font:600 clamp(24px,3vw,32px)/1.15 'Noto Serif KR',serif;margin:0 0 4px}
.sh2cap{display:flex;width:min(320px,60%);margin:6px 0 16px}.sh2cap i{flex:1;border-top:1px solid var(--markL)}
p.note{color:var(--ink2);max-width:75ch;margin:0 0 16px}
.tagin,.tagout,.taggen{display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:600;border-radius:999px;padding:2px 9px;white-space:nowrap}
.tagin{color:var(--ink);background:var(--sc);box-shadow:inset 0 0 0 1px var(--line2)}
.tagout{color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink);background:var(--surf)}
.taggen{color:var(--sub);background:var(--subC)}
.prin{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.pr{background:var(--surf);border:1px solid var(--line);border-radius:14px;padding:14px}
.pr .pic{height:88px;position:relative;border-bottom:1px solid var(--line);margin:-2px -2px 10px}
.pr b{display:block;font-size:15px}
.pr p{margin:4px 0 0;font-size:13px;color:var(--ink2)}
.scroll{overflow-x:auto}
table.mt{border-collapse:collapse;width:100%;font-size:13px;min-width:900px}
table.mt th,table.mt td{text-align:left;vertical-align:top;padding:8px;border-bottom:1px solid var(--line)}
table.mt th{font-weight:600;color:var(--ink2);white-space:nowrap}
table.mt td.n{white-space:nowrap;font-variant-numeric:tabular-nums}
/* ─── 모션 시트 ─── */
.fxg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,580px),1fr));gap:18px}
.fx{background:var(--surf);border:1px solid var(--line);border-radius:16px;padding:16px;display:grid;gap:10px}
.fxh{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}
.fxh b{font:600 18px 'Noto Serif KR',serif}
.fxh .id{font-size:12px;color:var(--meta);font-variant-numeric:tabular-nums}
.fxh small{color:var(--ink2);font-size:13px;flex-basis:100%}
.fxrow{display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap}
.livew{display:grid;gap:6px}
.st{position:relative;width:260px;height:160px;border-radius:12px;background:var(--bg);border:1px solid var(--line);overflow:hidden;flex:none;font-size:12px;color:var(--ink)}
.st>*{position:absolute}
.frames{display:flex;gap:6px;flex-wrap:wrap}
.fr{display:grid;gap:3px;justify-items:start}
.fr .st{width:260px;height:160px;transform:scale(.5);transform-origin:0 0;margin:0 -130px -80px 0}
.fr small{font-size:11px;color:var(--meta);font-variant-numeric:tabular-nums}
.btns{display:flex;gap:6px;flex-wrap:wrap}
.play{font:600 12px 'Noto Sans KR',sans-serif;min-height:34px;padding:0 11px;border-radius:999px;border:1px solid var(--line2);background:var(--surf);color:var(--ink);cursor:pointer;display:inline-flex;gap:5px;align-items:center}
.play.main{background:var(--prim);color:var(--onPrim);border-color:var(--prim)}
dl.spec{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:4px 12px;margin:0;font-size:13px}
dl.spec dt{color:var(--ink2);white-space:nowrap}
dl.spec dd{margin:0}
dl.spec code{font-size:12px;overflow-wrap:anywhere;color:var(--ink)}
/* 무대 안 부품 */
.dots{inset:0;background:radial-gradient(var(--line2) .8px,transparent .9px) 0 0/12px 12px;opacity:.7}
.a-svg{left:0;top:0;overflow:visible}
.a-svg line{stroke:var(--g9);stroke-width:1.2}
.a-svg circle{fill:var(--surf);stroke:var(--g9);stroke-width:1.2}
.a-svg line.hot{stroke:var(--acc)}.a-svg line.cold{stroke:var(--g7);opacity:.45}
.m3-l,.m12-l{stroke-dasharray:100}
.m6-c{fill:none!important;stroke:var(--markL)!important;stroke-dasharray:100}
.m6-i{fill:none!important;stroke:var(--markL)!important;stroke-width:.8!important;stroke-dasharray:2 4}
.m6-k{color:var(--ink)}
.m6-e{border-radius:50%;border:1px solid var(--ink);opacity:0}
.m7-ink{position:absolute;left:-17px;top:-17px;width:40px;height:40px;border-radius:50%;background:var(--glow);opacity:0}
.mtop{left:0;right:0;top:0;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 12px;border-bottom:1px solid var(--line);background:var(--surf)}
.mtop b{font-size:13px}
.mst{position:relative;display:inline-flex;align-items:center;gap:5px;font-size:11px;color:var(--meta);width:58px}
.sdot{width:6px;height:6px;border-radius:50%;background:var(--meta);flex:none}
.m7-a,.m7-b{position:absolute;left:11px}.m7-a{opacity:0}
.mline{position:absolute;left:16px;height:8px;border-radius:4px;background:var(--sc)}
.mline.s{position:static;height:7px;margin:5px 0}
.chn{font:600 12px 'Noto Sans KR',sans-serif;color:var(--mark);display:block}
.m8-o{opacity:0}
.flist{left:12px;top:12px;right:12px;display:grid;gap:8px}
.fl{height:46px;border:1px solid var(--line2);border-radius:8px;background:var(--surf);position:relative;padding:14px 10px 0;font-size:12px}
.ftb{position:absolute;top:-1px;left:10px;font-size:10px;color:var(--meta);border:1px solid var(--line2);border-top:0;border-radius:0 0 5px 5px;padding:0 6px;background:var(--surf);line-height:15px}
.m9-sh{inset:0;background:var(--surf);padding:22px 14px 0}
.m9-sh .ftb{left:14px}
.ir2{display:flex;justify-content:space-between;border-bottom:1px solid var(--line);padding:5px 0;font-size:12px}
.ir2 span:first-child{color:var(--ink2)}
.icx{width:120px;height:78px;border:1px solid var(--line2);border-radius:6px;background:var(--surf);padding:16px 10px 0}
.icx.top{transform:translate(8px,-3px) rotate(-4deg)}
.icx .rl{display:block;border-top:1px solid var(--line);margin:0 0 12px}
.icx .star4{position:absolute;top:6px;right:8px}
.srch.mini{height:30px;font-size:12px;padding:0 10px}
.srch.mini span{color:var(--ink)}
.caret{display:inline-block;width:1px;height:13px;background:var(--ink);vertical-align:-2px;margin-left:1px}
.rr{display:flex;justify-content:space-between;align-items:baseline;gap:8px;border-bottom:1px solid var(--line);padding:5px 2px}
.rr b{font-size:12px}.rr small{font-size:10.5px;color:var(--ink2)}
.rr.dim{opacity:.45}
mark{background:none;color:inherit;font-weight:700;text-decoration:underline;text-decoration-color:var(--ink);text-underline-offset:2px}
.toastm{left:14px;right:14px;bottom:10px;height:34px;border-radius:8px;background:var(--inv);color:var(--onInv);display:flex;align-items:center;gap:6px;padding:0 10px;font-size:11.5px}
.toastm b{margin-left:auto;color:var(--accB)}
.m12-c{transform:translate(0,46px) scale(.92);opacity:.5}
/* 애니메이션 공통 */
@keyframes fIn{from{opacity:0}}
@keyframes fUp{from{opacity:0;transform:translateY(8px)}}
@keyframes pop{from{transform:scale(0)}}
@keyframes rmf{from{opacity:0}}
.a-svg circle.a{transform-box:fill-box;transform-origin:center}
__ANIM__
@media (prefers-reduced-motion:reduce){.st.go:not(.rmv) *{animation:none!important}}
/* ─── 배치 시안 ─── */
.scr{padding:28px 0;border-top:1px solid var(--line)}
.scrh{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;margin-bottom:12px}
.scrh h3{font:600 22px 'Noto Serif KR',serif;margin:0}
.scrh small{color:var(--ink2)}
.vrow{display:flex;gap:22px;overflow-x:auto;padding:4px 2px 14px;align-items:flex-start}
.var{flex:none;width:300px;display:grid;gap:8px}
.vlab{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.vlab .k{font:700 16px 'Noto Serif KR',serif}
.vlab b{font-size:14px}
.var p{margin:0;font-size:13px;color:var(--ink2)}
.rec{color:var(--onPrim);background:var(--prim);font-size:11px;font-weight:700;border-radius:999px;padding:1px 8px}
.verdict{display:flex;gap:10px;align-items:flex-start;background:var(--surf);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:4px 0 12px;max-width:900px}
.verdict b{white-space:nowrap;flex:none}
.extra{display:flex;gap:22px;overflow-x:auto;padding:4px 2px 8px;align-items:flex-start}
.extra figure{margin:0;display:grid;gap:6px;flex:none}
.extra figcaption{font-size:12px;color:var(--ink2)}
/* ─── 휴대폰 ─── */
.lt{__L__}
.dk,body.alldark .ph{__D__}
.ph{position:relative;border-radius:26px;overflow:hidden;background:var(--bg);color:var(--ink);box-shadow:0 0 0 1px var(--line2),0 10px 24px -16px color-mix(in srgb,var(--shc) 40%,transparent);display:flex;flex-direction:column;font-size:13px;line-height:1.5;flex:none}
.ph .pin{flex:1;display:flex;flex-direction:column;position:relative;overflow:hidden}
.ph .pin.row{flex-direction:row}
.sb{height:24px;flex:none;display:flex;justify-content:space-between;align-items:center;padding:0 18px;font-size:11px;font-weight:600}
.sbi{display:flex;gap:4px}.sbi i{display:block;height:8px;border-radius:1px;background:currentColor;opacity:.8}
.gbar{position:absolute;bottom:6px;left:50%;width:90px;height:4px;border-radius:2px;background:var(--ink);opacity:.35;transform:translateX(-50%)}
.top{display:flex;align-items:flex-start;gap:2px;padding:6px 6px 6px 4px;flex:none}
.ib{width:38px;height:38px;flex:none;display:inline-flex;align-items:center;justify-content:center;color:var(--ink)}
.tt{flex:1;display:flex;flex-direction:column;padding-top:6px}
.tt b{line-height:1.2;font-weight:600}
.tt small{font-size:11px;color:var(--meta)}
.cap{display:flex;align-items:center;margin-top:6px}
.cap i{flex:1;border-top:1px solid}
.cap .medal{flex:none;margin-left:-1px}
.pad{padding:0 14px;display:flex;flex-direction:column;gap:10px;overflow:hidden}
.sub{font-size:11px;color:var(--sub);font-weight:600}
.meta{font-size:11px;color:var(--meta)}
.lead{margin:0;font-size:12.5px;color:var(--ink2)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:40px;border-radius:999px;padding:0 16px;font-weight:600;font-size:13px}
.btn.ink{background:var(--prim);color:var(--onPrim)}
.btn.sm{height:32px;font-size:12px;padding:0 12px}
.fab{position:absolute;right:14px;bottom:22px;width:52px;height:52px;border-radius:16px;background:var(--prim);color:var(--onPrim);display:flex;align-items:center;justify-content:center;box-shadow:0 6px 14px -8px color-mix(in srgb,var(--shc) 60%,transparent)}
.cover{position:relative;flex:none;border-radius:4px;background:var(--sc);display:flex;align-items:flex-end;padding:8px;overflow:hidden;box-shadow:0 0 0 1px var(--line)}
.cover .cvf{position:absolute;inset:5px;border:1px solid var(--markL);border-radius:2px}
.cover b{position:relative;font-size:11px;line-height:1.25;font-weight:600}
.cover b.big{font-size:26px}
.hero{display:flex;gap:12px;background:var(--surf);border:1px solid var(--line);border-radius:16px;padding:12px}
.hx{display:flex;flex-direction:column;gap:3px;flex:1}
.hx .btn{margin-top:auto;align-self:flex-start;height:36px}
.q{margin:2px 0 6px;font-size:12px;color:var(--ink2)}
.sh{display:flex;justify-content:space-between;align-items:center;font-size:12px;font-weight:700;color:var(--ink2);margin-top:2px}
.seg{display:inline-flex;padding:3px;gap:2px;border-radius:999px;background:var(--sc);font-size:11px;font-weight:600}
.seg span{padding:3px 10px;border-radius:999px;color:var(--ink2)}
.seg span.on{background:var(--surf);color:var(--ink);box-shadow:0 0 0 1px var(--line2),0 1px 2px color-mix(in srgb,var(--shc) 12%,transparent)}
.seg-row{display:flex;justify-content:space-between;align-items:center}
.shelf{display:flex;gap:10px}
.shelfi{display:grid;gap:4px;width:74px}.shelfi small{font-size:10.5px;line-height:1.3}
.mk{color:var(--mark);display:inline-flex}
.rowl{display:flex;flex-direction:column}
.lr{display:flex;align-items:center;gap:10px;min-height:42px;border-bottom:1px solid var(--line);font-size:13px}
.lr>span:nth-child(2){flex:none;font-weight:600}
.lr small{flex:1;text-align:right;font-size:11px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lr svg:last-child{color:var(--ink2);flex:none}
.lr.dim{color:var(--ink2)}
.lic{width:28px;height:28px;border-radius:8px;background:var(--sc);display:inline-flex;align-items:center;justify-content:center;color:var(--ink2);flex:none;font-weight:600}
.srch{display:flex;align-items:center;gap:8px;border-radius:999px;background:var(--sc);padding:0 14px;color:var(--ink2);font-size:12px;flex:none}
.fold{position:relative;margin-top:10px}
.fold .tab{position:absolute;top:-11px;left:14px;font-size:10px;color:var(--meta);background:var(--surf);border:1px solid var(--line2);border-bottom:0;border-radius:6px 6px 0 0;padding:0 8px;line-height:16px}
.fb{background:var(--surf);border:1px solid var(--line2);border-radius:4px 12px 12px 12px;padding:12px;display:flex;flex-direction:column;gap:2px}
.fb b{font-size:15px}.fb small{font-size:11px;color:var(--ink2)}
.fold.cur .fb{border-color:var(--ink)}
.fold.cur .tab{border-color:var(--ink);color:var(--ink)}
.fb .btn{align-self:flex-start;margin-top:8px}
.board{position:relative;margin:0 0;flex:none;background:radial-gradient(var(--line2) .8px,transparent .9px) 0 0/14px 14px;border-top:1px solid var(--line);overflow:hidden}
.board.invb{background:var(--inv) radial-gradient(color-mix(in srgb,var(--onInv) 30%,transparent) .8px,transparent .9px) 0 0/14px 14px}
.blines,.edge{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
.blines path,.edge line{stroke:var(--g9);stroke-width:1.2;fill:none}
.blines circle,.edge circle{fill:var(--bg);stroke:var(--g9);stroke-width:1.2}
.edge.hot line{stroke:var(--acc)}.edge.hot circle{stroke:var(--acc)}
.edge.fade{opacity:.4}
.edge.band line{stroke:var(--accB)}.edge.band circle{fill:var(--inv);stroke:var(--accB)}
.elab{position:absolute;transform:translate(-50%,-50%);background:var(--surf);color:var(--link);font-size:10.5px;font-weight:600;padding:0 6px;border-radius:999px;box-shadow:0 0 0 1px var(--line2);line-height:17px;white-space:nowrap}
.invb .elab{background:var(--inv);color:var(--linkB);box-shadow:0 0 0 1px var(--g7)}
.bcard{position:absolute;display:grid;gap:4px}
.bcard small{font-size:10px;color:var(--meta)}
.bcard.sel .cover{box-shadow:0 0 0 1.5px var(--acc)}
.nc{position:absolute;background:var(--surf);border:1px solid var(--line2);border-radius:6px;padding:7px 9px;display:flex;flex-direction:column;gap:1px;box-shadow:0 2px 4px -2px color-mix(in srgb,var(--shc) 25%,transparent)}
.nc small{display:flex;gap:4px;align-items:center;font-size:10px;color:var(--sub)}
.nc b{font-size:13px;line-height:1.3}
.nc span{font-size:10.5px;color:var(--ink2)}
.nc.sel{border-color:var(--acc);box-shadow:0 0 0 1px var(--acc);background:var(--accC)}
.nc.dim{opacity:.45}
.nc.hotc{border-color:var(--acc)}
.nc.mini{padding:6px 8px}.nc.mini b{font-size:12px}
.nstar{position:absolute;top:-5px;right:-5px;display:inline-flex}
.slot{position:absolute;border:1.5px dashed var(--line2);border-radius:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--ink2)}
.slot span{font:600 18px 'Noto Serif KR',serif;line-height:1}
.slot small{font-size:10px}
.slot.inv{border-color:var(--g7);color:var(--onInv)}
.invb .nc{background:var(--surf)}.invb .nc.sel{background:var(--accC)}
.btools{display:flex;align-items:center;gap:2px;padding:0 8px 4px;flex:none}
.zoom{margin-left:auto;font-size:11px;color:var(--meta)}
.tray{position:absolute;left:0;right:0;bottom:0;background:var(--surf);border-top:1px solid var(--line2);border-radius:18px 18px 0 0;padding:6px 14px 26px;box-shadow:0 -6px 14px -10px color-mix(in srgb,var(--shc) 40%,transparent)}
.trh{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.grip{width:32px;height:4px;border-radius:2px;background:var(--line2);flex-basis:100%;max-width:32px;margin:0 auto 4px}
.trh b{font-size:13px}
.trc{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.tc{display:inline-flex;align-items:center;gap:4px;font-size:11px;border:1px solid var(--line2);border-radius:6px;padding:4px 8px;color:var(--ink2)}
.tc b{color:var(--ink);font-weight:600}
.tc.hl{border-color:var(--acc);box-shadow:inset 0 0 0 .5px var(--acc)}
.wcover{position:relative;margin:0 14px 10px;aspect-ratio:16/9;border-radius:12px;background:var(--sc);display:flex;align-items:flex-end;padding:14px;box-shadow:0 0 0 1px var(--line);flex:none}
.wcover .cvf{position:absolute;inset:7px;border:1px solid var(--markL);border-radius:6px}
.wcover b{position:relative;font-size:20px}
.ixstack{display:flex;flex-direction:column;margin-top:6px;position:relative;z-index:0}
.ixc{position:relative}
.ixt{display:inline-block;font-size:11px;font-weight:600;background:var(--surf);border:1px solid var(--line2);border-bottom:0;border-radius:7px 7px 0 0;padding:1px 10px;position:relative;top:1px}
.ixb{background:var(--surf);border:1px solid var(--line2);border-radius:0 10px 10px 10px;height:84px;padding:10px 12px;display:flex;gap:8px;align-items:flex-start;box-shadow:0 -4px 8px -8px color-mix(in srgb,var(--shc) 40%,transparent)}
.ixb b{font-size:14px}.ixb small{font-size:11px;color:var(--ink2);margin-left:auto}
.ixc:last-child .ixb{height:104px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.tile{background:var(--surf);border:1px solid var(--line);border-radius:12px;padding:10px;display:flex;flex-direction:column;gap:3px}
.tile b{font-size:13px}.tile small{font-size:10.5px;color:var(--ink2);line-height:1.35}
.cont{background:var(--surf);border:1px solid var(--line);border-radius:14px;padding:10px 12px;display:grid;grid-template-columns:1fr auto;align-items:center;gap:0 8px}
.cont small{grid-column:1}.cont b{grid-column:1;font-size:15px}.cont .btn{grid-row:1/3;grid-column:2}
.ed{gap:8px;flex:1}
.chead{display:flex;flex-direction:column;margin:2px 0 4px}
.chead b{font-size:17px}
.scene{background:var(--inv);color:var(--onInv);padding:8px 12px;font:13px/1.55 'Noto Serif KR',serif;margin:0 -14px}
.sct{display:block;font:600 10px 'Noto Sans KR',sans-serif;color:var(--markB);margin-bottom:1px}
.noteb{border:1.2px dashed var(--line2);border-radius:14px;padding:6px 10px;font-size:12px;color:var(--ink2)}
/* 원고 — 확정 시안 2(채팅형 에디터)를 따름: 대사 = 프로필 + 이름 + 맨 텍스트(말풍선 · 테두리 · 바탕 없음) · 폰 폭 300 = 확정 시안의 0.83배 */
.ln{display:flex;gap:8px;align-items:flex-start}
.av{border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-weight:700;color:var(--ink);flex:none}
.ln>div{display:flex;flex-direction:column;gap:1px;min-width:0;flex:1}
.who{font-size:11px;color:var(--ink);font-weight:700;display:block}
.ln p{margin:0;font-size:12.5px;line-height:1.55;color:var(--ink)}
.ln .av,.cin .av{background:var(--surf)!important;border:1.5px solid var(--ink);box-sizing:border-box;font-family:'Noto Serif KR',serif;font-weight:600}   /* 확정 시안 2: 프로필은 테두리 원(먹 1.5 선 · 흰 바탕). 화자 링(box-shadow)은 그대로 */
.ln.da{flex-direction:column;gap:0}
.ln.da .who{color:var(--sub);letter-spacing:.02em}
.ln.da p{font-size:13px}
.wide-margin{padding:0 26px}
.wide-margin .scene{margin:0 -26px;padding:8px 26px}
.recs{display:flex;flex-direction:column;gap:8px;border-left:1px solid var(--line2);margin-left:10px}
.rcd{display:flex;gap:6px;align-items:flex-start;position:relative}
.rn{font-size:10px;color:var(--meta);font-variant-numeric:tabular-nums;width:22px;flex:none;margin-left:-11px;background:var(--bg);text-align:center;margin-top:4px;line-height:14px}
.rb{flex:1}.rb .scene{margin:0}
/* 입력바 — 확정 시안 2: 모드 막대(왼쪽에 짧게) 아래에 화자 프로필 버튼 · 입력란 · 보내기가 따로 떨어진 셋. 입력란 모양은 모드를 따름(대사 알약 · 지침 점선 둥근 상자 · 장면 각진 먹 선) */
.comp{flex:none;margin-top:auto;padding:7px 10px 18px;background:var(--surf);display:flex;flex-direction:column;gap:9px}
.cmpstrip{display:grid;grid-template-columns:repeat(3,300px);gap:10px}@media (max-width:1000px){.cmpstrip{grid-template-columns:300px}}
.cmpstrip .comp{margin-top:0}
.modes{display:flex}.modes .seg{width:152px}.modes .seg span{flex:1;text-align:center;padding:4px 0}
.cin{display:flex;align-items:center;gap:7px}
.cbtn{width:36px;height:36px;flex:none;display:inline-flex;align-items:center;justify-content:center;border-radius:50%}
.cbtn.att{box-shadow:inset 0 0 0 1px var(--line2);background:var(--surf);color:var(--ink)}
.cfld{flex:1;min-width:0;min-height:36px;display:flex;align-items:center;gap:1px;padding:0 12px;background:var(--bg);box-shadow:inset 0 0 0 1px var(--line2);border-radius:18px}
.cfld.note{box-shadow:none;border:1.25px dashed var(--line2);border-radius:12px}
.cfld.scn{box-shadow:inset 0 0 0 1.25px var(--ink);border-radius:3px}
.cfld i{display:inline-block;width:1.5px;height:15px;background:var(--ink)}
.cph{flex:1;color:var(--ink2);font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.send{width:36px;height:36px;flex:none;border-radius:50%;background:var(--acc);color:var(--onAcc);display:inline-flex;align-items:center;justify-content:center}
.wh{display:flex;gap:12px;align-items:center}
.wh>div,.fh>div{display:flex;flex-direction:column;min-width:0}
.portrait{display:inline-flex;align-items:center;justify-content:center;background:var(--sc);font:600 22px 'Noto Serif KR',serif;color:var(--ink2);flex:none;border-radius:8px;box-shadow:0 0 0 1px var(--line)}
.portrait.oval{border-radius:50%/42%;box-shadow:0 0 0 1px var(--line),0 0 0 4px var(--bg),0 0 0 5px var(--markL)}
.portrait.big{width:100%;height:150px;font-size:44px}
.chips{display:flex;gap:5px;flex-wrap:wrap;margin-top:5px}
.chip{font-size:10.5px;border-radius:999px;padding:1px 8px;box-shadow:inset 0 0 0 1px var(--line2);color:var(--sub)}
.chip.on{background:var(--subC);box-shadow:inset 0 0 0 1px var(--sub);font-weight:600}
.ibox{position:relative;border:1px solid var(--line2);border-radius:12px;padding:4px 12px;background:var(--surf)}
.ibox.ga{border-color:var(--markL);border-radius:4px;padding:8px 16px 6px}
.ih{text-align:center;padding:2px 0 4px;border-bottom:1px solid var(--markL);margin-bottom:2px}
.ih .sub{color:var(--mark)}
.ir{display:flex;font-size:12px;padding:5px 0;border-bottom:1px solid var(--line)}
.ir:last-child{border-bottom:0}
.ir span:first-child{width:52px;color:var(--ink2);flex:none}
.cn{position:absolute;display:inline-flex}
.lk{color:var(--link);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:2px}
h3.serif{font-size:15px;margin:4px 0 0;padding-bottom:3px;border-bottom:1px solid var(--line)}
.secn{color:var(--mark);margin-right:4px}
.wb{margin:0;font:12.5px/1.65 'Noto Serif KR',serif}
.callout{border-left:2px solid var(--sub);padding:2px 0 2px 10px;font-size:12px;color:var(--ink2)}
.callout b{display:block;color:var(--sub);font-size:11px}
.fn{color:var(--link);font-size:9px}
.filehead{margin:4px 14px 10px;border:1px solid var(--line2);border-radius:4px 12px 0 0;background:var(--surf);position:relative;padding:14px 12px 0}
.ftab{position:absolute;top:-1px;left:12px;font-size:10px;color:var(--meta);border:1px solid var(--line2);border-top:0;border-radius:0 0 6px 6px;padding:0 8px;background:var(--bg);line-height:16px}
.fh{display:flex;gap:10px;align-items:center;margin-top:4px}
.ftabs{display:flex;gap:2px;margin-top:10px;font-size:11.5px;overflow:hidden}
.ftabs span{padding:5px 8px;color:var(--ink2);border-bottom:2px solid transparent;white-space:nowrap}
.ftabs span.on{color:var(--ink);font-weight:600;border-color:var(--acc)}
.plate{position:relative;border:1px solid var(--markL);border-radius:4px;padding:16px 16px 8px;background:var(--surf);display:flex;flex-direction:column;gap:6px}
.pcap{font-size:11px;color:var(--ink2);text-align:center}
.ruled{gap:0}
.ngrp{display:flex;gap:4px;align-items:center;font-size:11px;font-weight:700;color:var(--ink2);padding:10px 0 4px}
.ngrp svg{color:var(--mark)}
.nrow{display:flex;gap:8px;padding:9px 0;border-bottom:1px solid var(--line)}
.nrow div{flex:1;display:flex;flex-direction:column}
.nrow b{font-size:13px;display:flex;gap:4px;align-items:center}
.nrow span{font-size:11.5px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nrow small{font-size:10.5px;color:var(--meta);white-space:nowrap}
.nbar{position:absolute;left:0;right:0;bottom:0;padding:8px 12px 18px;background:var(--bg);border-top:1px solid var(--line);display:flex;gap:8px}
.nin{flex:1;height:46px;border-radius:14px;background:var(--surf);box-shadow:0 0 0 1px var(--line2);display:flex;align-items:center;gap:8px;padding:0 14px;color:var(--ink2);font-size:13px}
.nbtn{width:46px;height:46px;border-radius:14px;background:var(--surf);box-shadow:0 0 0 1px var(--line2);display:flex;align-items:center;justify-content:center}
.icards{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.icard{position:relative;background:var(--surf);border:1px solid var(--line2);border-radius:6px;padding:10px;min-height:104px;display:flex;flex-direction:column;gap:3px;}
.icard b{padding-bottom:4px;border-bottom:1px solid var(--markL);margin-bottom:2px}
.icard b{font-size:12.5px;line-height:1.3}
.icard span{font-size:10.5px;color:var(--ink2);overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.icard small{margin-top:auto;font-size:10px;color:var(--meta)}
.pinmk{position:absolute;top:6px;right:6px;color:var(--mark)}
.slips{position:relative;flex:1}
.slip{position:absolute;width:150px;background:var(--surf);border:1px solid var(--line2);border-radius:3px;padding:10px;display:flex;flex-direction:column;gap:3px;box-shadow:0 3px 6px -4px color-mix(in srgb,var(--shc) 35%,transparent)}
.slip b{font-size:12.5px}.slip span{font-size:10.5px;color:var(--ink2)}
.tl{position:relative;display:flex;flex-direction:column;gap:2px}
.tev{display:grid;grid-template-columns:56px 14px 1fr;gap:6px;padding:7px 0;position:relative}
.tev::before{content:"";position:absolute;left:68px;top:0;bottom:0;border-left:1px solid var(--g7)}
.ty{font-size:13px;font-weight:600;color:var(--mark);text-align:right;white-space:nowrap}
.tdot{width:9px;height:9px;border-radius:50%;border:1.2px solid var(--g9);background:var(--bg);margin-top:5px;position:relative;z-index:1;justify-self:center}
.tev b{font-size:13px;display:block}
.tev small{display:block;font-size:11px;color:var(--ink2)}
.tsub{display:inline-block;font-size:10.5px;border:1px solid var(--line2);border-radius:999px;padding:0 7px;margin:3px 4px 0 0;color:var(--ink2)}
.tev.unk .ty{color:var(--meta);font-size:11px}
.tev.unk .tdot{border-style:dashed}
.journal{display:flex;flex-direction:column}
.jr{display:grid;grid-template-columns:84px 1fr;gap:10px;padding:10px 0;border-top:2px solid var(--ink)}
.jy{font-size:22px;line-height:1.1;color:var(--ink)}
.jy.unk{font-size:13px;color:var(--meta);padding-top:4px}
.jr b{font-size:13px;display:block}.jr small{font-size:11px;color:var(--ink2)}
.crumb{font-size:11px;color:var(--ink2)}.crumb span{color:var(--sub);font-weight:600;margin-right:4px}
.tree{position:relative;height:200px}
.tn{display:flex;gap:8px;align-items:baseline}.tn b{font-size:15px}
.tbr{position:absolute;left:0;top:30px;overflow:visible}
.tbr path{stroke:var(--g9);fill:none;stroke-width:1.2}.tbr circle{fill:var(--bg);stroke:var(--g9);stroke-width:1.2}
.tc1{position:absolute;left:70px;font-size:12.5px;font-weight:600}
.tc1 small{font-weight:400;color:var(--ink2);font-size:10.5px;margin-left:4px}
.tc1.slotline{color:var(--ink2);border:1.2px dashed var(--line2);border-radius:6px;padding:1px 8px;font-weight:400}
.tmini{display:flex;gap:10px;font-size:10.5px;color:var(--meta);border-top:1px solid var(--line);padding-top:6px}
.lockc{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:0 26px 60px;text-align:center}
.lockc p{margin:0;font-size:12.5px;color:var(--ink2)}
.sealw{position:relative;width:120px;height:120px;margin-bottom:6px}
.slk{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.doors{position:relative;width:110px;height:140px;border:1px solid var(--line2);border-radius:55px 55px 4px 4px;margin-bottom:6px}
.doors .dl,.doors .dr{position:absolute;top:30px;bottom:0;border-left:1px solid var(--line2)}
.doors .dl{left:54px}.doors .dr{left:56px}
.kh{position:absolute;left:61px;top:76px;width:8px;height:14px;border:1px solid var(--markL);border-radius:4px 4px 1px 1px}
.env{margin-bottom:-28px}
.slk2{position:relative;top:-46px;margin-bottom:6px;color:var(--mark)}
.termc{background:var(--surf);border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.termc p{margin:6px 0 0;font-size:13px}
.divider{margin-top:14px}
.dtab{display:inline-block;font-size:11px;font-weight:700;background:var(--surf);border:1px solid var(--line2);border-bottom:0;border-radius:7px 7px 0 0;padding:1px 10px;position:relative;top:1px}
.dbody{background:var(--surf);border:1px solid var(--line2);border-radius:0 10px 10px 10px;padding:0 10px}
.dbody .lr:last-child{border-bottom:0}
.pvc{background:var(--surf);border:1px solid var(--line);border-radius:14px;padding:10px;display:flex;gap:12px}
.pvp{position:relative;width:96px;height:120px;border-radius:12px;background:var(--bg);box-shadow:0 0 0 1px var(--line2);padding:12px 10px;display:flex;flex-direction:column;gap:5px;overflow:hidden;flex:none}
.pvb{position:absolute;left:0;top:0;bottom:0;width:8px;background:var(--inv)}
.pvt{font-size:11px;font-weight:600;margin-left:6px}
.pvp .cap{margin-left:6px;margin-top:0}
.pvl{height:6px;border-radius:3px;background:var(--sc);margin-left:6px}.pvl.s{width:60%}
.pvdot{position:absolute;right:10px;bottom:10px;width:14px;height:14px;border-radius:50%;background:var(--acc)}
.pvcap{display:flex;flex-direction:column;justify-content:center}.pvcap b{font-size:14px}.pvcap small{font-size:11px;color:var(--ink2)}
/* 펼친 화면 */
.ph.wide{border-radius:20px}
.wcol{display:flex;flex-direction:column;position:relative;overflow:hidden}
.sp{width:176px;flex:none;background:var(--inv);color:var(--onInv);padding:14px 10px;display:flex;flex-direction:column;gap:2px;font-size:12.5px}
.spn{color:var(--markB);font-size:15px;padding:0 6px}
.cap.band{padding:0 6px 8px;margin-top:4px}
.spsr{display:flex;gap:6px;align-items:center;height:30px;border-radius:999px;background:color-mix(in srgb,var(--onInv) 10%,var(--inv));color:var(--subB);padding:0 10px;font-size:11.5px;margin-bottom:6px}
.spi{display:flex;gap:8px;align-items:center;height:34px;padding:0 8px;border-radius:999px;color:var(--onInv)}
.spi svg{color:var(--subB)}
.spi.on{background:var(--bandSel);color:var(--onInv);font-weight:600}
.spi.on svg{color:var(--accB)}
.sph{font-size:10.5px;color:var(--subB);padding:8px 8px 2px}
.spd{font-size:11.5px;padding:4px 8px;color:var(--onInv);opacity:.85}
.spi.set{margin-top:auto}
.wl{display:flex;flex-direction:column;padding:8px;border-radius:10px;position:relative;padding-left:40px;min-height:46px;justify-content:center}
.wl .av{position:absolute;left:8px;top:10px}
.wl b{font-size:12.5px}.wl small{font-size:10.5px;color:var(--ink2)}
.wl.on{background:var(--accC)}
.wide .shelfi{width:84px}
/* 참고안 · 참고자료 */
.refg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:14px}
.rf{background:var(--surf);border:1px solid var(--line);border-radius:14px;padding:12px;display:grid;gap:6px;align-content:start}
.rf svg{width:100%;height:auto;max-height:120px;background:var(--bg);border-radius:8px}
.rf b{font-size:14px}.rf p{margin:0;font-size:12.5px;color:var(--ink2)}
.srcl{display:grid;gap:4px;margin:0;padding:0;list-style:none}
.srcl li{display:grid;grid-template-columns:52px minmax(0,1fr);gap:10px;padding:8px 0;border-bottom:1px solid var(--line);font-size:13px}
.srcl .lg{font-size:11px;font-weight:700;color:var(--sub)}
.srcl a{overflow-wrap:anywhere}
.srcl small{display:block;color:var(--ink2)}
.qs{margin:0;padding-left:20px}.qs li{margin:0 0 8px;max-width:80ch}
footer{padding:30px 0 60px;color:var(--meta);font-size:12px}
@media(max-width:600px){header.pg{padding-top:24px}.fr .st{transform:scale(.42);margin:0 -151px -93px 0}}
"""


def anim_css():
    out = []
    for f in FX:
        out.append(f["kf"])
        for sel, kf, dur, ez, delay in f["anim"]:
            e = EZ.get(ez, ez)
            out.append(f".st.go {sel}{{animation:{kf} {dur}ms {e} {delay}ms both}}")
            out.append(f".st.frz {sel}{{animation:{kf} {dur}ms {e} calc({delay}ms - var(--t)) both paused}}")
        for sel in f["rm"]:
            out.append(f".st.go.rmv {sel}{{animation:rmf 120ms linear 0ms both}}")
        rm_none = [s for s, *_ in f["anim"] if s not in f["rm"]]
        for sel in rm_none:
            out.append(f".st.go.rmv {sel}{{animation:none}}")
    return "\n".join(out)


def total(f):
    return max(d + dl for _, _, d, _, dl in f["anim"])


def fx_card(f):
    T = total(f)
    stage = f["stage"]
    pts = [0, round(T * .25), round(T * .5), round(T * .75), T]
    frames = "".join(f'<div class="fr"><div class="st frz" style="--t:{t}ms" aria-hidden="true">{stage}</div><small>{t}ms</small></div>' for t in pts)
    tag = {"in": '<span class="tagin">규칙 안</span>', "genre": '<span class="tagin">규칙 안</span> <span class="taggen">장르 관습</span>'}[f["tag"]]
    rows = "".join(f'<tr><td>{sel.strip(".")}</td><td class="n">{dur}ms</td><td class="n">{dl}ms</td><td>{EZ_NAME.get(ez, ez)}</td></tr>' for sel, _, dur, ez, dl in f["anim"])
    rm_txt = ("투명도 120ms로 나타나기만" if f["rm"] else "바로 끝 상태") + " · 이동 · 회전 · 크기 변화 없음" + (", 발광 꺼짐" if f["id"] == "m7" else "")
    return (f'<article class="fx" id="{f["id"]}"><div class="fxh"><span class="id">{f["id"].upper()}</span><b>{f["name"]}</b>{tag}<small>{f["when"]} · 전체 {T}ms</small></div>'
            f'<div class="fxrow"><div class="livew"><div class="st" data-fx="{f["id"]}">{stage}</div>'
            f'<div class="btns"><button type="button" class="play main" data-play="{f["id"]}">{ic("motion", 14)}재생</button>'
            f'<button type="button" class="play" data-play="{f["id"]}" data-rm="1">동작 줄이기로</button></div></div>'
            f'<dl class="spec"><dt>색 역할</dt><dd>{f["color"]}</dd><dt>동작 줄이기</dt><dd>{rm_txt}</dd><dt>Compose</dt><dd><code>{f["compose"]}</code></dd>'
            f'<dt>영감 · 출처</dt><dd>{_html.escape(credits.insp(f["id"]))}</dd></dl></div>'
            f'<div class="frames">{frames}</div>'
            f'<div class="scroll"><table class="mt" style="min-width:420px"><thead><tr><th>요소</th><th>길이</th><th>지연</th><th>곡선</th></tr></thead><tbody>{rows}</tbody></table></div></article>')


def principles():
    def pic(svg):
        return f'<div class="pic">{svg}</div>'
    items = [
        ("흑백 단서판", "탐정 화면일수록 색을 뺀다. 판 · 카드 · 선은 회색, 강조는 고른 것 하나.",
         '<svg width="100%" height="88" viewBox="0 0 220 88"><rect x="0" y="0" width="220" height="88" fill="var(--bg)"/><rect x="18" y="20" width="64" height="40" rx="4" fill="var(--surf)" stroke="var(--line2)"/><rect x="132" y="30" width="64" height="40" rx="4" fill="var(--accC)" stroke="var(--acc)"/><line x1="82" y1="40" x2="132" y2="50" stroke="var(--acc)" stroke-width="1.2"/><circle cx="82" cy="40" r="2.6" fill="var(--bg)" stroke="var(--acc)"/><circle cx="132" cy="50" r="2.6" fill="var(--bg)" stroke="var(--acc)"/></svg>'),
        ("금 자막 선", "제목 아래 금 머리카락 선이 작은 원형 표식에서 끝난다. 금은 선 · 표식뿐.",
         '<svg width="100%" height="88" viewBox="0 0 220 88"><text x="20" y="40" font-size="20" font-family="Noto Serif KR,serif" font-weight="600" fill="var(--ink)">유리등 항로</text><line x1="20" y1="54" x2="178" y2="54" stroke="var(--markL)"/><circle cx="183" cy="54" r="5" fill="none" stroke="var(--markL)"/><text x="20" y="74" font-size="11" fill="var(--ink2)">안개해 북쪽 항로의 이야기</text></svg>'),
        ("끝에 원이 달린 선", "관계 · 연표 · 가지의 선은 양 끝에 작은 원. 실 · 핀이 아니다.",
         '<svg width="100%" height="88" viewBox="0 0 220 88"><line x1="30" y1="30" x2="190" y2="30" stroke="var(--g9)" stroke-width="1.2"/><circle cx="30" cy="30" r="3" fill="var(--bg)" stroke="var(--g9)" stroke-width="1.2"/><circle cx="190" cy="30" r="3" fill="var(--bg)" stroke="var(--g9)" stroke-width="1.2"/><rect x="92" y="22" width="36" height="16" rx="8" fill="var(--surf)" stroke="var(--line2)"/><text x="110" y="34" font-size="10" text-anchor="middle" fill="var(--link)">스승</text><line x1="50" y1="64" x2="50" y2="84" stroke="var(--g9)"/><circle cx="50" cy="64" r="3" fill="var(--bg)" stroke="var(--g9)"/><text x="62" y="68" font-size="11" fill="var(--mark)">457</text></svg>'),
        ("빈 자리 슬롯", "아직 채우지 않은 자리는 점선 틀과 「?」. 채울 때 딸깍 맞물린다.",
         '<svg width="100%" height="88" viewBox="0 0 220 88"><rect x="22" y="22" width="70" height="44" rx="5" fill="var(--surf)" stroke="var(--line2)"/><rect x="128" y="22" width="70" height="44" rx="5" fill="none" stroke="var(--line2)" stroke-width="1.5" stroke-dasharray="4 3"/><text x="163" y="52" font-size="18" text-anchor="middle" fill="var(--ink2)" font-family="Noto Serif KR,serif">?</text></svg>'),
        ("한 점 · 한 번", "새 단서 별 · 봉인 · 먹 번짐은 한 번 나타나고 멈춘다. 반복 · 상시 발광 없음.",
         '<svg width="100%" height="88" viewBox="0 0 220 88"><rect x="60" y="22" width="100" height="48" rx="5" fill="var(--surf)" stroke="var(--line2)"/><path d="M160 14l1.6 6.4 6.4 1.6-6.4 1.6-1.6 6.4-1.6-6.4-6.4-1.6 6.4-1.6z" fill="var(--mark)"/></svg>'),
    ]
    return '<div class="prin">' + "".join(f'<div class="pr">{pic(s)}<b>{t}</b><p>{d}</p></div>' for t, d, s in items) + "</div>"


def motion_table():
    rows = ""
    for f in FX:
        T = total(f)
        ez = sorted({EZ_NAME.get(e, e).split(" (")[0] for *_, e, _ in f["anim"]})
        tag = '<span class="tagin">규칙 안</span>' + (' <span class="taggen">장르 관습</span>' if f["tag"] == "genre" else "")
        rows += (f'<tr><td class="n"><a href="#{f["id"]}">{f["id"].upper()}</a></td><td><b>{f["name"]}</b><br><small style="color:var(--ink2)">{f["when"]}</small></td>'
                 f'<td class="n">{T}ms</td><td>{" · ".join(ez)}</td><td>{f["color"]}</td><td>{tag}</td></tr>')
    return ('<div class="scroll"><table class="mt"><thead><tr><th>#</th><th>이름 · 언제</th><th>전체</th><th>곡선</th><th>색 역할</th><th>태그</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def screens_html():
    out = []
    for sid, name, lead, variants, (rec, why) in SCREENS:
        cols = ""
        rec_fn = None
        for k, title, fn, desc, badge in variants:
            if k == rec:
                rec_fn = fn
            b = ('<span class="rec">추천</span>' if badge == "추천" else
                 '<span class="rx">(규칙 예외)</span>' if badge == "규칙 예외" else
                 '<span class="taggen">참고</span>' if badge == "참고" else "")
            cols += (f'<div class="var"><div class="vlab"><span class="k">{k}</span><b>{title}</b>{b}</div>{phone(fn(), "lt")}<p>{desc}</p>{credits.line((sid, k))}</div>')
        extra = f'<figure>{phone(rec_fn(), "dk")}<figcaption>{rec} · 다크</figcaption></figure>'
        if sid in WIDE:
            extra += f'<figure>{wide(WIDE[sid](), "lt")}<figcaption>{rec} · 펼친 화면(840dp 기준을 줄여 그림) · 사이드 패널 = 반대 색 띠</figcaption></figure>'
        if sid == "editor":   # 확정 시안 2 「구성 요소」처럼 입력바 세 모드를 나란히
            import screens as _sc
            strip = "".join(f'<div class="ph {th}" style="width:300px;height:auto;border-radius:16px">{_sc.composer(m)}</div>' for th in ("lt", "dk") for m in ("대사", "지침", "장면"))
            extra += f'<figure><div class="cmpstrip">{strip}</div><figcaption>입력바 세 모드(라이트 · 다크) — 확정 시안 2: 왼쪽 버튼 대사 = 프로필 · 지침 = 첨부 · 장면 = 없음, 입력란 대사 알약 · 지침 점선 둥근 상자 · 장면 각진 먹 선</figcaption></figure>'
        out.append(f'<div class="scr" id="s-{sid}"><div class="scrh"><h3>{name}</h3><small>{lead}</small></div>'
                   f'<div class="vrow">{cols}</div><div class="verdict"><b>추천 {rec}</b><span>{why}</span></div><div class="extra">{extra}</div></div>')
    return "".join(out)


def refs_html():
    out = ""
    for lang, items in REFS:
        out += f'<h3 class="serif" style="font-size:18px;margin:18px 0 6px">{lang}</h3><ul class="srcl">'
        for lg, url, who, what in items:
            out += f'<li><span class="lg">{lg}</span><span><a href="{url}">{url}</a><small>{who}</small><small>{what}</small></span></li>'
        out += "</ul>"
    return out


QUESTIONS = [
    "추천안(모두 「가」)으로 갈까요? 화면마다 나 · 다에서 가져오고 싶은 부분(예: 추리 보드 「나」의 단서고 서랍, 원고 「나」의 진술 번호)이 있으면 알려 주세요.",
    "보도 · 개발 표기는 「단서판 / Evidence Board」이고 「추리 보드」는 확인되지 않았습니다. 용어 제안서의 「추리 보드」를 그대로 둘까요, 「단서판」으로 바꿀까요?",
    "금 자막 선(M1)을 어디까지 쓸까요? 시안은 서재 · 개요(표지) · 원고 장 머리 · 위키 문서 머리 · 조사 수첩 · 사건 연표 · 설정 제목. 너무 잦으면 서재와 문서 머리 둘로 줄입니다.",
    "봉인(M6) · 사건 파일 펼치기(M9) · 색인 카드 빈 화면(M10)은 실버 팰리스가 아니라 탐정물 일반의 관습입니다. 「실버 팰리스에 있는 것만」으로 좁힐지, 관습도 쓸지 정해 주세요.",
    "참고 이미지: 사용자가 준 A–G 일곱 장만 이 아티팩트 「출처 · 영감」에 「© Elementa · 사용자 제공 참고」로 올렸고, 공개 git 저장소에는 넣지 않았습니다. 웹에서 찾은 게임 스크린샷 · 키 아트는 지금처럼 출처 · 캡션 목록만 둘까요?",
    "먹 번짐 저장(M7)은 기존 「저장 순간 0.9초 발광」을 먹 번짐 모양으로 바꾸는 안입니다. 기존 저장 빛(가로로 쓸고 지나가는 빛)을 대신할까요, 둘 중 하나를 고를까요?",
    "배경 블러: (가) 뒤 화면 블러 · 초점(브리프 안)과 (나) 서리유리 면(규칙 예외) 가운데 어느 쪽으로 갈까요? (나)는 넓은 주 단추 면이 뒤에 오면 보조 · 메타 글자 대비가 2:1 안팎으로 떨어집니다.",
    "실버 팰리스의 블러는 글 자료로는 사진 모드 피사계 심도만 확인됐습니다. 기억하시는 장면(대화 · 메뉴 · 단서판 등)이 있으면 알려 주세요 — 공식 영상에서 그 장면을 찾아 확인하겠습니다.",
    "액체 은 모핑을 쓴다면 어느 순간에 둘까요? 시안 제안은 스플래시(1.6초)와 사건 해결(0.9초) 두 곳, 맺히는 모양은 「C」 → 돋보기입니다. 다른 모양(앱 마크 · 초상 실루엣)이 좋으면 알려 주세요.",
    "밀랍 봉인 색: 먹 · 금 펄(기본, 탐정 색만) · 금 · 보라 · 진홍(팔레트 밖) 가운데 어느 것이 좋을까요?",
    "재질 키트: 앱에 실제로 넣을 재질을 2–3개만 고른다면 어느 것일까요? 시안 제안은 벨벳(서고 패널 · 시트) · 스케치 종이(정보 상자 · 확인 창) · 땋은 실(추리 보드 연결선). 반짝이는 재질(금 · 보석 · 나비 날개)은 작은 표식에만.",
    "재질 키트: 거울 금속 위 글자는 앞 절처럼 「금속 테 + 검은 옻칠 면」으로 대비를 지켰습니다. 금속 전체가 보이는 쪽(글자 대비가 떨어짐)이 더 좋으면 알려 주세요.",
]


def focus_section():
    return f"""<section class="blk" id="focus"><h2 class="sh2">배경 블러 · 초점 — (가) 와 (나)</h2><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note"><b>(가) 배경 블러 · 초점</b> — 시트나 확인 창이 뜨면 <b>뒤 화면이 흐려지고</b> 먹 스크림이 옅게 깔리며, 앞 면은 <b>불투명한 종이</b>로 남습니다. 흐림은 뒤를 「지금 볼 것이 아님」으로 물리는 깊이 표현이라 브리프 안입니다(광택 · 글래스 없음).
<b>(나) 서리유리 면</b> <span class="rx">(규칙 예외)</span> — 패널 자체가 반투명이고 뒤가 흐리게 비칩니다. 브리프 0절 6 「글래스 금지」에 걸립니다.
같은 화면 · 같은 순간을 네 칸(가 라이트 · 다크, 나 라이트 · 다크)으로 나란히 두었고, 단추는 한 줄의 네 폰을 함께 움직입니다.</p>
<p class="note"><b>실버 팰리스에서 확인한 것:</b> 글 자료에서 확인된 블러는 사진 모드의 피사계 심도뿐입니다. 대화 · 메뉴 · 사고 공간 · 단서판에서 뒤가 흐려지는지는 찾지 못했습니다 — 기사들이 생김새를 거의 묘사하지 않아 「없다」는 증거도 아니고, 공식 영상으로 확인할 일로 남깁니다. 값은 Android 공식 수치(창 블러 피사계 심도 ≈ 20px · M3 스크림 0.32)에서 가져왔습니다.</p>
{focus.scenes_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 8px">초점 이동 (rack focus)</h3>
<p class="note">화면을 바꿀 때 초점이 옮겨 가듯 맺히는 효과. 흐림은 길이 안에서 한 번만, 반복 없음.</p>
{focus.rack_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 8px">(가) 값 — <code>CvMotion</code> 곡선만</h3>
{focus.spec_html()}
<p class="note" style="margin-top:8px">흐림 16dp는 AOSP 창 블러 지침의 「피사계 심도 ≈ 20px」보다 조금 약하게(종이가 비쳐 보이는 정도). 시안 폰은 380dp를 300px로 줄여 그려 실제 흐림은 {focus.BLUR_DP * focus.DP:.1f}px입니다. Compose <code>Modifier.blur</code>는 Android 12(API 31) 미만에서 무시되고, 창 블러는 배터리 절약 · 일부 영상 재생 중에 꺼집니다 → 위 「API 31 미만 · 배터리 절약」 단추로 대체(흐림 없이 스크림 40%)를 볼 수 있습니다. 동작 줄이기면 흐림은 바로 끝 값, 면은 150ms 페이드만.</p>
<h3 class="serif" style="font-size:20px;margin:26px 0 8px">(나) 서리유리 대비 — WCAG 1.4.3</h3>
<p class="note"><b>7판</b>: 사용자 — 5판 서리유리(종이 58% · 흐림 18px)는 「너무 안 비치는 게 문제」. 세기 셋(강하게 44% · 10px / 적당히 34% · 6px / 약하게 24% · 4px, 캡슐바)으로 바꾸고, 글자 뒤 종이색 halo와 메타 → 보조색으로 대비를 지킵니다(비교는 맨 앞 「앱 반영안」 1절). 아래 (나) 폰은 처음 값 제안인 적당히(종이 {round(focus.GLASS_A * 100)}% · 흐림 {focus.GLASS_B}px)입니다. 반투명 면의 글자 대비는 뒤에 무엇이 오느냐에 따라 바뀝니다. 블러가 뒤를 고르게 펴도 넓은 면(+ 단추 · 이어 쓰기 단추 · 반대 색 띠)이 바로 뒤에 오면 그 색이 그대로 비칩니다. 아래는 토큰 색을 합성해 계산한 값(본문 기준 4.5:1, ✕ = 미달).</p>
{focus.contrast_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 8px">Compose 구현 메모 (가)</h3>
<pre class="cm"><code>{_html.escape(focus.COMPOSE)}</code></pre>
{credits.line("focus")}
</section>"""


LQ_USE = [
    ("스플래시", "앱 첫 실행(콜드 스타트)", "1.6초 — 덩어리 → 「C」 → 돋보기, 끝 프레임에서 서재로 교차 페이드 220ms", "끝 프레임(돋보기) 정지 그림"),
    ("사건 해결", "추리 보드의 마지막 빈 자리를 채웠을 때", "0.9초(CvMotion.Moment) — 은 방울이 모여 돋보기로, 한 번", "꺼짐(「사건 해결」 글자만)"),
]


def liquid_section():
    rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in LQ_USE)
    return f"""<section class="blk" id="liquid"><div class="rxh"><h2 class="sh2">액체 은 모핑</h2><span class="rx">(규칙 예외)</span></div><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="rxwhy">걸리는 규칙: 0절 1(금속 광택 · 반사) · 3(발광) · 무지개 박막 반사는 팔레트 밖. 깊은 검정 위 수은 같은 액체 크롬이 Civilight의 「C」로 맺힌 뒤 닫히며 돋보기가 됩니다 — 박막 무지개 반사 · 바닥의 커스틱 · 정반사 하이라이트 · 넓은 여백 · 얇은 고정폭 HUD. 소리 없음.</p>
{glx.lq_html()}
<div class="scroll" style="margin-top:16px"><table class="mt" style="min-width:640px"><thead><tr><th>쓰는 순간</th><th>언제</th><th>길이</th><th>동작 줄이기</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:8px">그리는 법: WebGL 조각 셰이더 하나 — 부드러운 합집합(smin)으로 이은 덩어리 · 은 방울 · 열린 원환(「C」) · 손잡이를 레이마칭하고, 절차적 스튜디오 환경 맵(소프트박스 셋 · 점광 하나)을 슐릭 프레넬로 반사, 박막 간섭은 두께 × cosθ를 코사인 팔레트로 근사, 바닥은 거울 반사 + 커스틱 무늬. 보일 때만 그리고(IntersectionObserver), 프레임이 느리면 해상도를 낮춥니다. 앱에서는 AGSL <code>RuntimeShader</code>(API 33+)를 <code>Modifier.drawBehind {{ drawRect(ShaderBrush(shader)) }}</code>로, API 33 미만은 미리 렌더한 프레임(애니메이션 WebP) 또는 끝 프레임 정지 그림.</p>
{credits.line("liquid")}
</section>"""


SE_STEPS = [
    ("붓기", "0–540ms", "강조 감속", "녹은 밀랍이 원을 그리며 고임 — 붓는 모양이 그대로 가장자리(물결 + 끌린 꼬리 하나). 젖은 광택 · 얇은 가장자리는 밝고 반투명"),
    ("인장 내려옴", "450–615ms", "표준", "인장 그림자가 좁아지며 짙어짐"),
    ("누르기", "600–750ms", "표준", "가운데가 눌려 평평해지고 밀려난 밀랍이 둥근 테로 솟음, 문양이 양각으로"),
    ("떼기 · 굳기", "840–1500ms", "표준", "젖은 광택(날카로운 하이라이트) → 새틴 반광, 색이 한 톤 가라앉음"),
    ("풀기 — 금", "0–370ms", "표준", "중심 근처에서 금 다섯 줄이 뻗음"),
    ("풀기 — 갈라짐", "370–1100ms", "강조 감속", "조각이 바깥으로 밀려나며 살짝 돎, 깨진 면은 광택 없음, 그림자가 길어짐"),
]


def seal_section():
    rows = "".join(f'<tr><td><b>{a}</b></td><td class="n">{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in SE_STEPS)
    return f"""<section class="blk" id="seal"><div class="rxh"><h2 class="sh2">밀랍 봉인</h2><span class="rx">(규칙 예외)</span></div><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="rxwhy">걸리는 규칙: 0절 1(광택 하이라이트) · 4(질감 면 — 종이 결 · 밀랍), 진홍 안은 팔레트 밖. 기밀 서고를 잠글 때 녹은 밀랍이 고이고 인장이 찍히며, 풀 때는 금이 가 조각으로 갈라집니다. 사진 자료(테 · 물결 가장자리 · 새틴 반광 · 깨진 면)를 따라 높이장 + 조명으로 그렸습니다.</p>
{glx.se_html(glx.seal_phone)}
<div class="scroll" style="margin-top:16px"><table class="mt" style="min-width:640px"><thead><tr><th>단계</th><th>시간</th><th>곡선</th><th>보이는 것</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:8px">시간은 시안 길이(봉인 1.5초 · 풀기 1.1초)입니다. 앱에서는 봉인 900ms(<code>CvMotion.Moment</code>) · 풀기 450ms로 줄이고, 끝에서 <code>HapticFeedbackType.Confirm</code>. 동작 줄이기면 끝 상태로 150ms 교차 페이드. 그리는 법: 위에서 본 높이장(밀랍 웅덩이 · 인장 문양 텍스처 · 밀려난 테 · 금)을 유한 차분 법선으로 바꿔 점광 하나 + 넓은 새틴 반사 + 금 운모 반짝임으로 비춤, 종이 위 그림자는 짧고 진하게. 앱은 AGSL(API 33+) 또는 단계별 미리 렌더한 프레임.</p>
{credits.line("seal")}
</section>"""


def page():
    css = (CSS.replace("__L__", vars_css(L)).replace("__D__", vars_css(D))
           .replace("__ANIM__", anim_css())) + focus.css() + glx.css() + liquid.css(glx.TOK) + material.css(glx.TOK) + credits.CSS + apply6.CSS + home.CSS
    nav = "".join(f'<a href="#{h}">{t}</a>' for h, t in (("principles", "원리"), ("apply6", "앱 반영안 7판"), ("home", "홈 (새)"), ("vocab", "모션 어휘"), ("sheets", "모션 시트"), ("layouts", "배치 시안"),
                                                         ("focus", "배경 블러 · 서리유리"), ("liquid", "액체 은"), ("liquid2", "액체 은 · 넓힘"), ("seal", "밀랍 봉인"), ("kit", "재질 키트"), ("beyond", "그 밖의 규칙 예외"), ("sources", "출처 · 영감"), ("questions", "질문")))
    tog = ('<button type="button" class="tg" id="tgDark" aria-pressed="false">시안 화면 모두 다크</button>'
           '<button type="button" class="tg" id="tgRm" aria-pressed="false">동작 줄이기 미리보기</button>'
           f'<button type="button" class="tg" id="tgAll">{ic("motion", 14)}모션 모두 재생</button>')
    scr_nav = " · ".join(f'<a href="#s-{sid}">{name}</a>' for sid, name, *_ in SCREENS)
    beyond = '<div class="refg">' + "".join(f'<div class="rf">{svg}<b>{t} <span class="rx">(규칙 예외)</span></b><p>{src}</p><p><b style="font-size:12.5px">걸리는 규칙</b> {why}</p>{credits.line(t)}</div>' for t, src, why, svg in REF) + "</div>"
    focus_js = focus.JS + "\n" + apply6.JS + "\n" + home.js()
    gl_js = glx.js() + "\n" + material.js(glx.TOK)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Civilight Pro · 탐정 모션 · 배치 시안</title>
<meta name="claude:search" content="Civilight Pro 탐정 테마의 모션 · 이펙트 · 배치 시안 보드. 흑백 종이 바탕에 금 머리카락 선 자막과 끝에 원이 달린 선을 쓰는 화면 아홉 가지를 가 · 나 · 다 배치로 비교하고, 카드 놓기 · 선 잇기 · 봉인 같은 모션 열두 가지를 재생과 정지 칸으로 보여 준다. 사건 파일철 같은 설계 문서.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700&amp;family=Noto+Serif+KR:wght@500;600;700&amp;family=Nanum+Pen+Script&amp;display=swap">
<style>{css}</style>
</head>
<body>
<header class="pg"><div class="wrap">
<h1>탐정 모션 · 배치 시안</h1>
<div class="pgcap"><i></i>{medal(13)}</div>
<p class="lead2">기본 테마 「탐정」(v{VER})의 색 · 조합은 그대로 두고, <b>《실버 팰리스》(출시 전 공개 자료)</b>의 단서판 · 자막 틀 · 사고 공간에서 <b>원리만</b> 가져와 움직임과 배치를 더한 시안입니다. 게임의 그림 · 로고 · 서체 · 화면은 쓰지 않았고 모든 그림은 직접 그렸습니다. 확인 대기 — 앱에는 아직 반영하지 않습니다.</p>
</div></header>
<nav class="nav" aria-label="이 시안 안에서"><div class="wrap">{nav}<span class="sp2"></span>{tog}</div></nav>
<main class="wrap">
<section class="blk" id="principles"><h2 class="sh2">다섯 가지 원리</h2><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">실버 팰리스에서 가장 크게 가져온 것은 반짝이는 은이 아니라 <b>탐정 화면일수록 색을 빼는 태도</b>입니다 — 단서판은 거의 흑백, 사고 공간은 탈색 뒤 보라 한 점. Civilight의 「흑백 먼저, 강조는 작은 표식」과 같은 방향이라 탐정다움을 색이 아니라 선 · 표식 · 순서 · 움직임으로 냅니다.
태그: <span class="tagin">규칙 안</span> 브리프를 지킴 · <span class="taggen">장르 관습</span> 실버 팰리스가 아니라 탐정물 일반에서 · <span class="rx">(규칙 예외)</span> 브리프 0절을 넘는 안(사용자 허락, 어떤 규칙에 걸리는지 함께 적음).</p>
{principles()}</section>
{apply6.section(medal)}
{home.section(medal)}
<section class="blk" id="vocab"><h2 class="sh2">모션 어휘 열둘</h2><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">값은 앱의 <code>CvMotion</code>(표준 · 강조 감속 · 강조 가속, 150 · 300 · 450 · 900ms)만 씁니다. 모두 한 번만 움직이고 반복하지 않으며, 발광은 저장 순간(M7)과 기존 화자 전환 링뿐입니다. 시스템 「애니메이션 삭제」(동작 줄이기)면 각 효과의 대체 동작으로 — 위 「동작 줄이기 미리보기」를 켜고 재생해 보세요.</p>
{motion_table()}</section>
<section class="blk" id="sheets"><h2 class="sh2">모션 시트</h2><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">무대마다 「재생」은 실제 길이로, 아래 다섯 칸은 같은 애니메이션을 그 시각에 멈춘 것입니다(정지 칸). 재생 전 모습 = 끝 상태.</p>
<div class="fxg">{"".join(fx_card(f) for f in FX)}</div></section>
{focus_section()}
<section class="blk" id="layouts"><h2 class="sh2">배치 시안 — 화면 아홉 × 가 · 나 · 다</h2><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">커버 화면(380dp)을 300px로 줄여 그렸습니다. 화면마다 추천안의 다크와, 서재 · 위키 문서 · 추리 보드는 펼친 화면도 함께. 예시 세계관 「유리등 항로」는 시안용 가상 내용이고, 용어는 「탐정」(2-소프트)입니다. 가로로 밀어 보세요.<br>{scr_nav}</p>
{screens_html()}</section>
{liquid_section()}
{liquid.section(medal)}
{seal_section()}
{material.section(medal)}
<section class="blk" id="beyond"><h2 class="sh2">그 밖의 규칙 예외 여섯</h2><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">실버 팰리스 · 탐정물에서 눈에 띄지만 브리프 0절 「하지 말 것」에 걸리는 것들. 서리유리 · 액체 은 · 밀랍 봉인은 위 절에서 움직이는 시안으로 만들었습니다.</p>
{beyond}</section>
<section class="blk" id="sources"><h2 class="sh2">출처 · 영감</h2><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note"><b>{credits.HEAD}</b></p>
<p class="note">안마다 붙은 「영감 · 출처」 줄의 번호(I · E · J · C · U · G · T)가 아래 표의 번호입니다. 「Civilight 자체」는 우리가 낸 생각입니다. 셰이더 코드는 모두 직접 썼고, 수식 · 짧은 조각을 따른 곳(IQ smin · 거리 함수 · 팔레트, Narkowicz ACES)은 셰이더 주석에도 출처 · 라이선스를 적었습니다. 라이선스가 분명하지 않은 코드(Shadertoy 기본 CC BY-NC-SA, 라이선스 파일 없는 저장소)는 옮기지 않았습니다.</p>
{credits.table_html()}
<h3 class="serif" style="font-size:18px;margin:22px 0 6px">사용자 제공 참고 그림</h3>
<p class="note">사용자가 이 시안을 위해 준 일곱 장입니다. A · B에서는 금 리본 · 유리 속 액체 · 매달린 단서 · 빛 고리 · 금 먼지 · 검은 태양의, C–G에서는 소품의 재질 · 광학 · 배치 특징(재질 키트)의 <b>기법과 분위기만</b> 가져왔고, 그림 · 로고 · 글꼴 · 캐릭터는 옮기지 않았습니다. 이 그림은 개인 아티팩트에만 두고 공개 저장소에는 넣지 않습니다.</p>
<div class="refimg"><figure><img src="refs/silver-palace-a.jpg" alt="참고 그림 A — 《실버 팰리스》 카운트다운 티저" loading="lazy" width="1400" height="787"><figcaption>A · 《실버 팰리스》 카운트다운 티저 — © Elementa · 사용자 제공 참고 → 금 액체 리본 · 검은 태양</figcaption></figure>
<figure><img src="refs/silver-palace-b.jpg" alt="참고 그림 B — 《실버 팰리스》 테스트 서버 오픈 안내" loading="lazy" width="1400" height="787"><figcaption>B · 《실버 팰리스》 테스트 서버 오픈 안내 — © Elementa · 사용자 제공 참고 → 유리 속 액체 · 매달린 단서 · 빛 고리 · 금 먼지</figcaption></figure>
<figure><img src="refs/silver-palace-c.jpg" alt="참고 그림 C — 《실버 팰리스》 키 아트 — 벨벳 소파 · 매단 단서 · 나방" loading="lazy" width="1400" height="700"><figcaption>C · 《실버 팰리스》 키 아트 — 벨벳 소파 · 매단 단서 · 나방 — © Elementa · 사용자 제공 참고 → 벨벳 · 나비 날개 · 땋은 실</figcaption></figure>
<figure><img src="refs/silver-palace-d.jpg" alt="참고 그림 D — 《실버 팰리스》 소품 설정 — 크롬 팔 · 발광 섬유 · 회중시계" loading="lazy" width="1400" height="787"><figcaption>D · 《실버 팰리스》 소품 설정 — 크롬 팔 · 발광 섬유 · 회중시계 — © Elementa · 사용자 제공 참고 → 크롬 + 발광 섬유 · 회중시계 무브먼트 · 지시선 주석</figcaption></figure>
<figure><img src="refs/silver-palace-e.jpg" alt="참고 그림 E — 《실버 팰리스》 소품 설정 — 녹은 리본 손잡이 · 산화 칼날" loading="lazy" width="1400" height="787"><figcaption>E · 《실버 팰리스》 소품 설정 — 녹은 리본 손잡이 · 산화 칼날 — © Elementa · 사용자 제공 참고 → 녹은 리본 크롬 · 산화 크롬</figcaption></figure>
<figure><img src="refs/silver-palace-f.jpg" alt="참고 그림 F — 《실버 팰리스》 소품 설정 — 렌즈 총구 · 진주 손잡이" loading="lazy" width="1400" height="787"><figcaption>F · 《실버 팰리스》 소품 설정 — 렌즈 총구 · 진주 손잡이 — © Elementa · 사용자 제공 참고 → 렌즈 유리 · 진주 · 대리석</figcaption></figure>
<figure><img src="refs/silver-palace-g.jpg" alt="참고 그림 G — 《실버 팰리스》 디자인 스케치 시트 — 재질 메모" loading="lazy" width="1400" height="787"><figcaption>G · 《실버 팰리스》 디자인 스케치 시트 — 재질 메모 — © Elementa · 사용자 제공 참고 → 스케치 종이 · 에나멜 · 보석 · 조개 진주층 · 나비 날개 · 땋은 실</figcaption></figure></div>
<h3 class="serif" style="font-size:18px;margin:22px 0 6px">사용자 제공 참고 그림 — 홈 유리 카드(광추)</h3>
<p class="note">홈 유리 카드를 위해 사용자가 준 세 장(2026-12-09)입니다. 판의 재질 · 두께 · 어긋남 · 모서리 빛의 <b>기법만</b> 가져왔고, 카드 모서리 모양 · 안쪽 테 · 이름판 · 별 등급 · 무대 연출(빛기둥 · 파편) · 그림은 쓰지 않았습니다. L2는 계정 번호가 보이는 아래 띠를 잘라 냈습니다. 개인 아티팩트에만 두고 공개 저장소에는 넣지 않습니다.</p>
<div class="refimg"><figure><img src="refs/lightcone-1.jpg" alt="참고 그림 L1 — 붕괴: 스타레일 「광추」 카드 하나" loading="lazy" width="348" height="408"><figcaption>L1 · 붕괴: 스타레일 「광추」 카드 하나 — ©HoYoverse · 사용자 제공 참고 → 맑은 아크릴 두 장 · 어긋남 · 두께 · 모서리 빛</figcaption></figure>
<figure><img src="refs/lightcone-2.jpg" alt="참고 그림 L2 — 붕괴: 스타레일 「광추」 뽑기 결과 화면" loading="lazy" width="1400" height="798"><figcaption>L2 · 붕괴: 스타레일 「광추」 뽑기 결과 화면 — ©HoYoverse · 사용자 제공 참고 → 맑은 아크릴 두 장 · 어긋남 · 두께 · 모서리 빛</figcaption></figure>
<figure><img src="refs/lightcone-3.jpg" alt="참고 그림 L3 — 붕괴: 스타레일 「광추」 이벤트 안내 화면" loading="lazy" width="1000" height="562"><figcaption>L3 · 붕괴: 스타레일 「광추」 이벤트 안내 화면 — ©HoYoverse · 사용자 제공 참고 → 맑은 아크릴 두 장 · 어긋남 · 두께 · 모서리 빛</figcaption></figure></div>
<h3 class="serif" style="font-size:18px;margin:22px 0 6px">《실버 팰리스》 공개 자료 — 언어별</h3>
<p class="note">모두 2026-12-14 출시 전 공개 자료입니다. 게임 이미지 · 로고 · 캐릭터 · 화면은 ELEMENTA GAMES Pte. Ltd. 것이라 웹 이미지는 올리지 않고 출처와 본 것만 적었습니다. 자세한 분석은 저장소 <code>research/silver-palace-ui.md</code> · <code>research/detective-blur-chrome-seal.md</code>.</p>
{refs_html()}</section>
<section class="blk" id="questions"><h2 class="sh2">확인할 것</h2><div class="sh2cap"><i></i>{medal(11)}</div>
<ol class="qs">{"".join(f"<li>{q}</li>" for q in QUESTIONS)}</ol></section>
</main>
<footer><div class="wrap">Civilight Pro · 탐정 모션 · 배치 시안 · 2026-12-09 · 색: tokens/dist/lilac-raven.theme.json(탐정 v{VER}) · 생성기 design/detective-motion/gen/build.py</div></footer>
<script>
{{
const rmOn = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
const play = (id, rm) => {{
  const st = document.querySelector('.st[data-fx="' + id + '"]');
  if (!st) return;
  st.classList.remove('go', 'rmv');
  void st.offsetWidth;
  st.classList.add('go');
  if (rm || rmOn()) st.classList.add('rmv');
}};
document.addEventListener('click', (e) => {{
  const b = e.target.closest('[data-play]');
  if (b) play(b.dataset.play, b.dataset.rm === '1');
}});
const tg = (id, cls) => {{
  const b = document.getElementById(id);
  b.addEventListener('click', () => {{
    const on = document.body.classList.toggle(cls);
    b.setAttribute('aria-pressed', on ? 'true' : 'false');
  }});
}};
tg('tgDark', 'alldark');
tg('tgRm', 'rm');
document.getElementById('tgAll').addEventListener('click', () => {{
  document.querySelectorAll('.st[data-fx]').forEach((s) => play(s.dataset.fx, false));
}});
{focus_js}
}}
</script>
<script>
{gl_js}
</script>
</body>
</html>
"""


if __name__ == "__main__":
    OUT.write_text(page(), encoding="utf-8")
    print(OUT, OUT.stat().st_size, "bytes")
