"""공용 CSS — 페이지 틀 + 휴대폰 안 부품 어휘.

화면 모듈은 이 어휘만 쓰고, 자기 화면 전용 규칙은 자기 접두사(예: .hm- .lb-)로 각 모듈의 CSS 문자열에 둔다.
"""
from base import reg_css, torn_clip

FONTS_HEAD = """<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Hahmlet:wght@300;400;500;600&family=Noto+Sans+KR:wght@300;400;500;600;700&family=Noto+Serif+KR:wght@400;500;600;700;900&family=Song+Myung&family=Gowun+Batang:wght@400;700&display=swap" rel="stylesheet">"""

FONT_FACE = """
@font-face{font-family:'Silvernia Display';font-style:normal;font-weight:400;font-display:swap;
 src:local('Silvernia Display'),local('SilverniaDisplay-Regular'),url('fonts/SilverniaDisplay-Regular.ttf') format('truetype')}
"""

CSS = FONT_FACE + """
:root{color-scheme:light dark;
 --fs:'Noto Sans KR',system-ui,sans-serif;
 --fsr:'Noto Serif KR','Gowun Batang',serif;
 --fl:'EB Garamond','Noto Serif KR',serif;
 --fd:'Silvernia Display','Song Myung','Noto Serif KR',serif;
 --e-std:cubic-bezier(.2,0,0,1);--e-dec:cubic-bezier(.05,.7,.1,1);--e-acc:cubic-bezier(.3,0,.8,.15);--e-stage:cubic-bezier(.65,0,.35,1);
}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
body[data-fd=song]{--fd:'Song Myung','Noto Serif KR',serif}
body[data-fd=hahmlet]{--fd:'Hahmlet','Noto Serif KR',serif}
body[data-fd=noto]{--fd:'Noto Serif KR',serif}
""" + reg_css() + """
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:64px}
body{font-family:var(--fs);background:var(--bg);color:var(--ink);font-size:15px;line-height:1.6;word-break:keep-all;overflow-wrap:anywhere;-webkit-font-smoothing:antialiased;font-synthesis:none}
a{color:var(--lk)}
.fd{font-family:var(--fd);font-weight:400;font-synthesis:none}
.ser{font-family:var(--fsr)}
.lat{font-family:var(--fl)}
.num{font-family:var(--fl);font-variant-numeric:oldstyle-nums proportional-nums}
.sym{position:absolute;width:0;height:0;overflow:hidden}

/* ───────── 페이지 틀 ───────── */
.bar{position:sticky;top:0;z-index:50;display:flex;gap:14px;align-items:center;flex-wrap:wrap;padding:9px 22px;
 background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--hl);font-size:12.5px}
.bar b{font-family:var(--fd);font-size:17px;font-weight:400;margin-right:6px;white-space:nowrap}
.bar .grp{display:flex;align-items:center;gap:4px}
.bar .grp>span{color:var(--ink2);margin-right:2px}
.bar button{font:inherit;font-size:12px;border:1px solid var(--ln);background:transparent;color:var(--ink);border-radius:14px;padding:3px 10px;cursor:pointer}
.bar button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.bar nav{display:flex;gap:10px;flex-wrap:wrap;margin-left:auto}
.bar nav a{color:var(--ink2);text-decoration:none;font-size:12px}
.bar nav a:hover{color:var(--ink)}
main{max-width:1480px;margin:0 auto;padding:0 28px 120px}
section.sec{padding:64px 0 24px;border-top:1px solid var(--hl)}
section.sec:first-of-type{border-top:0}
.sec>h2{font-family:var(--fd);font-weight:400;font-size:34px;line-height:1.25;letter-spacing:-.005em;display:flex;align-items:baseline;gap:14px}
.sec>h2 .no{font-family:var(--fl);font-size:15px;color:var(--mk);letter-spacing:.14em}
.sec>.lede{max-width:820px;color:var(--ink2);margin:10px 0 26px}
.sec h3{font-family:var(--fd);font-weight:400;font-size:23px;margin:40px 0 6px;display:flex;align-items:center;gap:10px}
.sec h3 .st4{flex:none}
.sec h4{font-size:14px;font-weight:600;margin:22px 0 6px}
.sec p.d{max-width:820px;color:var(--ink2);font-size:14px;margin-bottom:14px}
.sec ul.d{max-width:860px;color:var(--ink2);font-size:14px;margin:0 0 14px 18px}
.sec ul.d li{margin:3px 0}
.note{border-left:2px solid var(--mk);padding:8px 14px;margin:14px 0;font-size:13.5px;color:var(--ink2);max-width:860px;background:color-mix(in srgb,var(--mk) 6%,transparent)}
.note b{color:var(--ink)}
.warn{border-left-color:var(--cr);background:color-mix(in srgb,var(--cr) 6%,transparent)}
.grid{display:flex;flex-wrap:wrap;gap:30px 26px;align-items:flex-start;margin:18px 0 10px}
table.t{border-collapse:collapse;font-size:13px;margin:12px 0 18px;max-width:100%}
table.t th,table.t td{border-bottom:1px solid var(--hl);padding:7px 12px 7px 0;text-align:left;vertical-align:top}
table.t th{font-weight:600;color:var(--ink2);font-size:12px;white-space:nowrap}
table.t code,.sec code{font-family:ui-monospace,Menlo,monospace;font-size:.88em;background:var(--sf2);padding:1px 4px;border-radius:4px}
.cols{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:16px 0}
.tile{border:1px solid var(--hl);border-radius:10px;padding:16px;background:var(--sf)}
.tile h5{font-size:14px;margin-bottom:6px;display:flex;gap:8px;align-items:center}
.tile p{font-size:13px;color:var(--ink2)}
.tag{position:absolute;top:-9px;left:14px;z-index:3;font-style:normal;font-size:10.5px;letter-spacing:.04em;padding:1px 8px;border-radius:9px;background:var(--cr);color:#fff}
.tag.flow{background:var(--lk)}

/* 단계 다이얼: o2 = 장식, o3 = 풍부한 재질(순간 · 강조) */
body[data-lv="1"] .o2,body[data-lv="1"] .o3,body[data-lv="2"] .o3{display:none!important}
body[data-lv="1"] .o2v,body[data-lv="1"] .o3v,body[data-lv="2"] .o3v{visibility:hidden!important}

/* 휴대폰 틀 */
figure.pf{position:relative;display:flex;flex-direction:column;gap:10px;width:min-content}
figure.pf figcaption{font-size:12.5px;max-width:var(--w,300px);width:300px;line-height:1.45}
figure.pf.wide figcaption{width:auto;max-width:640px}
figure.pf figcaption b{display:block;font-weight:600;font-size:13px}
figure.pf figcaption span{color:var(--ink2);display:block;margin-top:2px}
.ph{width:var(--w);height:var(--h);border-radius:30px;overflow:hidden;position:relative;background:var(--bg);color:var(--ink);
 box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent),0 18px 40px -28px rgba(0,0,0,.45);font-size:12.5px;line-height:1.5;
 font-family:var(--fs);isolation:isolate}
.ph.lt{color-scheme:light}.ph.dk{color-scheme:dark}
body[data-ph=lt] .ph{color-scheme:light!important}
body[data-ph=dk] .ph{color-scheme:dark!important}
.wide .ph{border-radius:18px}
.scr{position:absolute;inset:0;display:flex;flex-direction:column;overflow:hidden}
.sbar{height:24px;flex:none;display:flex;justify-content:space-between;align-items:center;padding:0 20px;font-size:10.5px;font-weight:500;position:relative;z-index:5}
.sbi{display:flex;gap:3px}.sbi i{width:4px;height:4px;border-radius:50%;background:currentColor;opacity:.7}

/* ───────── 부품 어휘 (휴대폰 안) ───────── */
.top{height:46px;flex:none;display:flex;align-items:center;gap:4px;padding:0 6px;position:relative;z-index:4}
.top .t{flex:1;font-size:14.5px;font-weight:500;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-left:4px}
.top .t.fd{font-weight:400;font-size:17px}
.ib{width:38px;height:38px;flex:none;display:grid;place-items:center;border-radius:50%;color:var(--ink)}
.ib.on{color:var(--ac)}
.body{flex:1;overflow:hidden;position:relative;padding:0 16px}
.cap{font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink2);font-weight:500}
.capk{font-size:10.5px;letter-spacing:.08em;color:var(--ink2);font-weight:500}
.mt{color:var(--mt)}.mk{color:var(--mk)}.ac{color:var(--ac)}.lk{color:var(--lk)}.sb{color:var(--sb)}.cr{color:var(--cr)}.dim{color:var(--ink2)}
.h1{font-family:var(--fd);font-size:24px;line-height:1.2;font-weight:400}
.h2{font-family:var(--fd);font-size:18px;line-height:1.25;font-weight:400}
.hair{height:1px;background:var(--hl);flex:none}
.rule{display:flex;align-items:center;gap:0;width:100%;height:12px}
.rule i{flex:1;height:1px;opacity:.9}
.rule.rc i:first-child{background:linear-gradient(90deg,transparent,currentColor)!important}
.rule.rc i:last-child{background:linear-gradient(270deg,transparent,currentColor)!important}
.rule.rc{color:var(--mk)}
.rule.re i{background:linear-gradient(90deg,transparent,var(--mk) 30%)!important}
.rule.rd{height:4px;border-top:1px solid var(--c);border-bottom:.5px solid var(--c);opacity:.9}
.pips{display:inline-flex;gap:2px;align-items:center;vertical-align:middle}
.st4{display:inline-block;vertical-align:middle;flex:none}

/* 버튼: 넓은 주 단추는 먹(pr). 끝이 깎인 알약(chf)은 게임의 문법을 모양으로만 */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:36px;padding:0 18px;border-radius:18px;background:var(--pr);color:var(--onpr);
 font-size:12.5px;font-weight:500;white-space:nowrap;border:0}
.btn.ol{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}
.btn.tx{background:transparent;color:var(--ink);padding:0 10px}
.btn.sm{height:30px;padding:0 12px;font-size:11.5px}
.chf{border-radius:0;clip-path:polygon(10px 0,calc(100% - 10px) 0,100% 50%,calc(100% - 10px) 100%,10px 100%,0 50%)}
.chfo{position:relative;border-radius:0;background:var(--ln);clip-path:polygon(10px 0,calc(100% - 10px) 0,100% 50%,calc(100% - 10px) 100%,10px 100%,0 50%);color:var(--ink)}
.chfo::before{content:"";position:absolute;inset:1px;background:var(--bg);clip-path:polygon(9.6px 0,calc(100% - 9.6px) 0,100% 50%,calc(100% - 9.6px) 100%,9.6px 100%,0 50%);z-index:-1}
.chfo{z-index:0}
.fab{position:absolute;right:16px;bottom:18px;width:50px;height:50px;border-radius:16px;background:var(--pr);color:var(--onpr);display:grid;place-items:center;z-index:6;
 box-shadow:0 8px 18px -10px rgba(0,0,0,.55)}
.fab.dia{border-radius:6px;transform:rotate(45deg)}.fab.dia>*{transform:rotate(-45deg)}
.fab.ring{border-radius:50%;background:var(--bg);color:var(--ink);box-shadow:0 0 0 1px var(--ln),0 0 0 4px var(--bg),0 0 0 5px var(--mk)}
.chip{display:inline-flex;align-items:center;gap:5px;height:26px;padding:0 10px;border-radius:13px;box-shadow:inset 0 0 0 1px var(--ln);font-size:11px;white-space:nowrap;color:var(--ink)}
.chip.on{background:var(--ink);color:var(--bg);box-shadow:none}
.chip.acc{box-shadow:inset 0 0 0 1px var(--ac);color:var(--ac)}
.seg{display:flex;gap:0;box-shadow:inset 0 0 0 1px var(--ln);border-radius:16px;height:30px;padding:2px;font-size:11.5px}
.seg>*{flex:1;display:grid;place-items:center;border-radius:14px;color:var(--ink2);padding:0 10px;white-space:nowrap}
.seg>.on{background:var(--ink);color:var(--bg)}
.tabs{display:flex;gap:18px;font-size:12.5px;border-bottom:1px solid var(--hl);padding:0 2px}
.tabs>*{padding:8px 0 7px;color:var(--ink2);position:relative}
.tabs>.on{color:var(--ink);font-weight:500}
.tabs>.on::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1.5px;background:var(--ink)}
.dot{width:6px;height:6px;border-radius:50%;background:var(--ac);display:inline-block;flex:none}
.badge-dia{width:7px;height:7px;transform:rotate(45deg);background:var(--mk);display:inline-block;flex:none}

/* 목록 행 · 설정형 목록 */
.list{display:flex;flex-direction:column}
.row{display:flex;align-items:center;gap:12px;min-height:48px;padding:6px 0;border-bottom:1px solid var(--hl)}
.row:last-child{border-bottom:0}
.row .ri{width:32px;height:32px;flex:none;display:grid;place-items:center;color:var(--ink2)}
.row .rt{flex:1;min-width:0}
.row .rt b{display:block;font-weight:500;font-size:12.8px}
.row .rt span{display:block;font-size:11px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.row .rm{font-size:11px;color:var(--mt);font-family:var(--fl)}
.av{width:32px;height:32px;border-radius:50%;flex:none;display:grid;place-items:center;font-size:12px;font-weight:500;background:var(--sf2);color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}
.av.sq{border-radius:8px}

/* 종이 카드 · 찢긴 가장자리 · 박공 · 모서리 꺾쇠 */
.card{background:var(--pp);color:var(--ppi);border-radius:4px;padding:10px 12px;box-shadow:0 1px 0 rgba(0,0,0,.06),0 6px 14px -12px rgba(0,0,0,.6)}
.card.sf{background:var(--sf);color:var(--ink);box-shadow:inset 0 0 0 1px var(--hl)}
.torn{clip-path:""" + torn_clip(26, 2.8, 5, "all") + """}
.tornb{clip-path:""" + torn_clip(24, 3.2, 9, "bottom") + """}
.gable{clip-path:polygon(0 14px,50% 0,100% 14px,100% 100%,0 100%);padding-top:20px}
.cnr{position:relative}
.cnr::before,.cnr::after{content:"";position:absolute;inset:-4px;pointer-events:none;
 background:linear-gradient(var(--mk),var(--mk)) 0 0/9px 1px,linear-gradient(var(--mk),var(--mk)) 0 0/1px 9px,
 linear-gradient(var(--mk),var(--mk)) 100% 0/9px 1px,linear-gradient(var(--mk),var(--mk)) 100% 0/1px 9px,
 linear-gradient(var(--mk),var(--mk)) 0 100%/9px 1px,linear-gradient(var(--mk),var(--mk)) 0 100%/1px 9px,
 linear-gradient(var(--mk),var(--mk)) 100% 100%/9px 1px,linear-gradient(var(--mk),var(--mk)) 100% 100%/1px 9px;background-repeat:no-repeat}
.cnr::after{display:none}
.tilt1{transform:rotate(-1.2deg)}.tilt2{transform:rotate(1deg)}.tilt3{transform:rotate(-.5deg)}
/* 액자형 슬롯(+) · 빈 슬롯(?) */
.slot{display:grid;place-items:center;background:var(--bg);border:1px dashed var(--ln);border-radius:4px;color:var(--ink2);min-height:56px;position:relative}
.slot.fr{border:1px solid var(--ln);outline:1px solid var(--hl);outline-offset:3px}
.slot.q{background:color-mix(in srgb,var(--ink) 8%,var(--bg));border-style:solid;border-color:transparent;font-family:var(--fl);font-size:20px}
.plus{width:28px;height:28px;border-radius:50%;box-shadow:inset 0 0 0 1px var(--ln);display:grid;place-items:center;color:var(--ink)}

/* 자막(이름 | 역할: 대사) — 상자 없이 */
.sub{font-size:12.5px;line-height:1.5}
.sub .nm{color:var(--mk);font-weight:500}
.sub .ro{color:var(--mt);font-size:11px}

/* 원고 블록 */
.blk{display:flex;gap:9px;align-items:flex-start;margin:0 0 11px}
.blk .tx{background:var(--sf2);border-radius:4px 14px 14px 14px;padding:7px 11px;font-size:12.5px;max-width:86%}
.blk .who{font-size:10.5px;color:var(--ink2);margin-bottom:2px}
.dir{border:1px dashed var(--ln);border-radius:8px;padding:6px 10px;font-size:11.5px;color:var(--ink2);margin:0 0 11px}
.scene{background:var(--ink);color:var(--bg);padding:8px 12px;font-family:var(--fsr);font-size:12px;margin:0 0 12px;border-radius:2px}
.inp{flex:none;display:flex;align-items:center;gap:8px;padding:8px 10px 12px;position:relative;z-index:4}
.inp .fld{flex:1;height:36px;border-radius:18px;box-shadow:inset 0 0 0 1px var(--ln);display:flex;align-items:center;padding:0 12px;color:var(--ink2);font-size:12px}
.inp .snd{width:36px;height:36px;border-radius:50%;background:var(--pr);color:var(--onpr);display:grid;place-items:center;flex:none}

/* 시트 · 막 · 토스트 · 확인 창 */
.scrim{position:absolute;inset:0;background:rgba(0,0,0,.42);z-index:7}
.scrim.blur{backdrop-filter:blur(3px)}
.sheet{position:absolute;left:0;right:0;bottom:0;z-index:8;background:var(--sf);border-radius:20px 20px 0 0;padding:8px 18px 20px;box-shadow:0 -10px 30px -18px rgba(0,0,0,.5)}
.sheet .grab{width:34px;height:4px;border-radius:2px;background:var(--ln);margin:2px auto 12px}
.dlg{position:absolute;left:22px;right:22px;top:50%;transform:translateY(-50%);z-index:8;background:var(--sf);border-radius:16px;padding:20px 20px 14px}
.toast{position:absolute;left:24px;right:24px;bottom:84px;z-index:9;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:12px;text-align:center}
.toast .tl{display:flex;align-items:center;gap:8px;width:100%}
.toast .tl i{flex:1;height:1px;background:linear-gradient(90deg,transparent,var(--mk),transparent)}
.toast .tb{padding:6px 14px;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(4px)}

/* 사이드 패널 */
.panel{position:absolute;top:0;bottom:0;left:0;width:82%;z-index:8;background:var(--sf);display:flex;flex-direction:column;padding:28px 14px 14px;box-shadow:18px 0 40px -24px rgba(0,0,0,.6)}

/* 장식 배치 도우미 */
.abs{position:absolute}.z0{z-index:0}.z1{z-index:1}
.ctr{display:grid;place-items:center}
.fx{display:flex}.fxc{display:flex;flex-direction:column}.ai{align-items:center}.jb{justify-content:space-between}.f1{flex:1;min-width:0}.g4{gap:4px}.g6{gap:6px}.g8{gap:8px}.g12{gap:12px}
.mtop{margin-top:auto}

/* ───────── 모션 데모 ───────── */
.mvwrap{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:20px;margin:18px 0}
.mv{border:1px solid var(--hl);border-radius:12px;background:var(--sf);overflow:hidden;display:flex;flex-direction:column}
.mv .stage{height:210px;position:relative;overflow:hidden;display:grid;place-items:center;border-bottom:1px solid var(--hl)}
.mv .stage.dkst{color-scheme:dark;background:var(--bg);color:var(--ink)}
.mv .meta{padding:12px 14px;font-size:12.5px;display:flex;flex-direction:column;gap:4px}
.mv .meta h5{font-size:14px;font-weight:600;display:flex;gap:8px;align-items:center}
.mv .meta h5 .id{font-family:var(--fl);color:var(--mk);font-weight:500}
.mv .meta dl{display:grid;grid-template-columns:72px 1fr;gap:2px 8px;color:var(--ink2)}
.mv .meta dt{color:var(--ink);font-weight:500}
.mv .rp{position:absolute;right:10px;bottom:10px;font:inherit;font-size:11px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:2px 10px;cursor:pointer;z-index:5}
.tk{font-family:ui-monospace,Menlo,monospace;font-size:11px}
@media (prefers-reduced-motion:reduce){
 .mv .stage *,.ph *{animation-duration:1ms!important;animation-iteration-count:1!important;transition-duration:1ms!important}
}
body.rm .mv .stage *,body.rm .ph *{animation-duration:1ms!important;animation-iteration-count:1!important;transition-duration:1ms!important}
"""
