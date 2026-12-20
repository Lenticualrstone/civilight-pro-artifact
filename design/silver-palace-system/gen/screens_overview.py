"""프로젝트 안 — 개요 · 프로젝트 패널 · 새 문서 시트 · 분류 페이지 · 펼친 화면.

범위 근거: docs/00-scope.md 1절 「프로젝트 안」 · 「개요」 · 「새 문서」 · 「프로젝트 패널」 · 「표지」, 4절 「새 문서 시트」 · 분류 페이지.
참고: research/sp-launch-ui-screens.md 20절(Case Overview, Esc 타일 격자 — 명함은 그리지 않음),
      research/bioshock-and-victorian-game-ui.md 16.2(개요 머리 2.40:1 레터박스),
      research/kindred-aesthetic-ui-survey.md 4.1(Q4 오버레이 · Q5 전환 관계 · Q9 은유는 겉옷).
분류 목록은 원고 · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 · 노드 여덟 줄(사건 = 2026-12-09 기본 분류, 통합 때 더함).
"""
from base import phone, wide, ic, star4, rule, medal, use

PREFIX = "ov-"

CSS = """
/* ───── 표지 그림(그림 속이라 고정 색 허용) ───── */
.ov-cv{display:block;width:100%;height:100%}
.ov-fb .sbar{color:#fff}
.ov-hero{position:absolute;left:0;right:0;top:0;height:169px;z-index:0;overflow:hidden}
.ov-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,0) 48%)}
.ov-ontop .ib{color:#fff}
.ov-sp{flex:none}

/* ───── 조용한 목록 행 ───── */
.ov-hd{padding:8px 0 6px}
.ov-hd .h1{font-size:22px}
.ov-hd p{font-size:11.5px;color:var(--ink2);margin-top:2px}
.ov-cont{display:flex;align-items:center;gap:10px;height:40px;padding:0 10px 0 12px;border-radius:12px;box-shadow:inset 0 0 0 1px var(--ln);margin:4px 0 8px}
.ov-cont b{font-weight:500;font-size:12.5px;flex:none}
.ov-cont .tx{flex:1;min-width:0;font-size:11px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ov-srch{display:flex;align-items:center;gap:8px;height:32px;border-radius:16px;background:var(--sf2);padding:0 12px;color:var(--ink2);font-size:11.5px;flex:none}
.ov-rows{display:flex;flex-direction:column;margin-top:6px}
.ov-r{display:flex;align-items:center;gap:9px;height:32px;border-bottom:1px solid var(--hl)}
.ov-r .i{color:var(--ink2);display:grid;place-items:center;width:18px;flex:none}
.ov-r b{font-weight:500;font-size:12.5px;flex:none;min-width:30px}
.ov-r .ex{flex:1;min-width:0;font-size:11px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ov-r .n{font-family:var(--fl);font-size:13.5px;color:var(--ink);font-variant-numeric:oldstyle-nums}
.ov-r .cv{color:var(--ink2);display:grid;place-items:center}
.ov-foot{display:flex;gap:4px;align-items:center;height:34px;margin-left:-8px}
.ov-foot span{display:inline-flex;align-items:center;gap:5px;height:30px;padding:0 8px;border-radius:15px;font-size:11.5px;color:var(--ink)}
.ov-foot .n{font-family:var(--fl);color:var(--ink2)}

/* ───── 숯빛 단서판: 사진 카드 표지 + 왼→오 나무 흐름도 ───── */
.ov-bdrose{position:absolute;right:-90px;top:150px;color:var(--ink);z-index:0}
.ov-bdhd{display:flex;gap:10px;align-items:flex-start;position:relative;z-index:1;padding-top:2px}
.ov-ph{background:#f4f3ef;padding:5px 5px 4px;color:#26262b;border-radius:2px;box-shadow:0 8px 16px -10px #000;flex:none}
.ov-ph .im{width:160px;height:90px;overflow:hidden;background:#555}
.ov-ph .cp{font-family:var(--fd);font-size:15px;line-height:1.2;padding:5px 2px 1px;color:#1e1e22}
.ov-scrap{flex:1;min-width:0;font-size:10.5px;line-height:1.4;padding:8px 8px 9px;margin-top:10px}
.ov-scrap .k{font-size:9.5px;letter-spacing:.1em;color:color-mix(in srgb,var(--ppi) 62%,transparent);display:flex;align-items:center;gap:4px;margin-bottom:2px}
.ov-scrap b{display:block;font-family:var(--fsr);font-size:12px;font-weight:600}
.ov-intro{font-size:11.5px;color:var(--ink2);margin:8px 0 6px;position:relative;z-index:1}
.ov-tr{position:relative;padding-left:20px;z-index:1}
.ov-tr::before{content:"";position:absolute;left:5px;top:14px;bottom:13px;width:1px;background:var(--ink2);opacity:.75}
.ov-tn{position:relative;min-height:28px;display:flex;flex-direction:column;justify-content:center;margin-bottom:2px}
.ov-tn::before{content:"";position:absolute;left:-15px;top:14px;width:15px;border-top:1px dashed var(--ink2)}
.ov-tn::after{content:"";position:absolute;left:-18px;top:11px;width:7px;height:7px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 1.2px var(--ink2)}
.ov-tn.wk::before,.ov-tn.wk::after{top:9px}
.ov-tn.wk::before{top:12px}
.ov-tr2{padding-left:20px;margin-left:2px;margin-top:2px}
.ov-tr2::before{top:-4px}
.ov-tl{font-size:10.5px;letter-spacing:.08em;color:var(--ink2);height:24px;display:flex;align-items:center;gap:6px}
.ov-nc{display:flex;align-items:center;gap:8px;height:26px;padding:0 10px;font-size:11px;max-width:236px;border-radius:2px}
.ov-nc b{font-family:var(--fsr);font-weight:600;font-size:12px;flex:none}
.ov-nc .ex{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:color-mix(in srgb,var(--ppi) 68%,transparent)}
.ov-nc .n{font-family:var(--fl);font-size:13px;font-variant-numeric:oldstyle-nums}
.ov-nc .st4{margin-left:-2px}
.ov-ns{height:26px;min-height:0;display:flex;align-items:center;justify-content:flex-start;gap:7px;padding:0 10px;font-size:11px;width:150px;color:var(--ink)}
.ov-ns.q{font-family:var(--fs);font-size:11px;color:var(--ink);width:170px;justify-content:flex-start}
.ov-ns .plus{width:18px;height:18px}
.ov-tray{position:absolute;left:0;right:0;bottom:0;height:62px;background:var(--sf2);display:flex;align-items:center;gap:10px;padding:6px 14px 4px;z-index:5}
.ov-tray::before{content:"";position:absolute;left:0;right:0;top:-5px;height:6px;background:var(--sf2)}
.ov-tray .ov-srch{flex:1;background:var(--bg)}
.ov-tray .fab{position:relative;right:auto;bottom:auto;width:46px;height:40px;border-radius:0;clip-path:polygon(9px 0,calc(100% - 9px) 0,100% 50%,calc(100% - 9px) 100%,9px 100%,0 50%);box-shadow:none}

/* ───── 황동 진열장: 9칸 정사각 타일 ───── */
.ov-frm{position:relative;padding:4px;border-radius:3px}
.ov-bx{position:absolute;inset:0;pointer-events:none;border-radius:inherit;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--mk) 58%,transparent)}
.ov-frm .im{height:118px;overflow:hidden;border-radius:1px}
.ov-ttl{display:flex;align-items:baseline;gap:8px;margin:9px 0 0}
.ov-ttl .h1{font-size:23px}
.ov-ttl+.rule{margin:1px 0 0;width:62%}
.ov-act{display:flex;gap:8px;align-items:center;margin:8px 0 12px}
.ov-act .ov-srch{flex:1}
.ov-cab{position:relative;padding:8px;border-radius:4px;margin-top:14px}
.ov-arch{position:absolute;left:50%;top:-14px;transform:translateX(-50%);background:var(--bg);padding:0 6px;color:var(--mk)}
.ov-tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--hl);box-shadow:0 0 0 1px var(--hl)}
.ov-tile{background:var(--bg);height:66px;padding:7px 7px 6px;display:flex;flex-direction:column;gap:1px;position:relative;min-width:0}
.ov-tile .i{color:var(--ink2)}
.ov-tile b{font-weight:500;font-size:12px;margin-top:auto}
.ov-tile .ex{font-size:9.8px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ov-tile .n{position:absolute;right:7px;top:3px;font-family:var(--fd);font-size:19px;line-height:1.2;color:var(--ink)}
.ov-tile.add{align-items:center;justify-content:center;gap:5px;color:var(--ink)}
.ov-tile.add b{margin:0}
.ov-tile.arc{background:color-mix(in srgb,var(--ink) 7%,var(--bg))}

/* ───── 동화책: 금박 책 표지 + 목차 ───── */
.ov-bk{position:relative;background:var(--sf);border-radius:3px;padding:12px 14px 12px;text-align:center;box-shadow:0 10px 24px -16px #000}
.ov-bk .fr1{position:absolute;inset:5px;border:1px solid color-mix(in srgb,var(--mk) 70%,transparent);pointer-events:none}
.ov-bk .fr2{position:absolute;inset:8px;border:.5px solid color-mix(in srgb,var(--mk) 45%,transparent);pointer-events:none}
.ov-bk .cs{position:absolute}
.ov-lb{height:100px;background:#000;display:flex;flex-direction:column;justify-content:center;margin:2px 0 0;position:relative}
.ov-lb .im{height:100px;overflow:hidden}
.ov-bk .h1{font-size:23px;color:var(--mk);margin-top:9px}
.ov-bk p{font-family:var(--fsr);font-size:11px;color:var(--ink2);margin-top:2px}
.ov-bk .rule{width:70%;margin:5px auto 0}
.ov-qc{display:flex;align-items:center;gap:9px;height:36px;margin:10px 0 7px;padding:0 4px;border-bottom:1px solid var(--hl)}
.ov-qc b{font-weight:500;font-size:12.5px}
.ov-qc .tx{flex:1;font-size:11px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ov-tch{display:flex;align-items:center;gap:8px;margin:10px 0 2px}
.ov-tch .h2{font-size:16px}
.ov-tch i{flex:1;height:1px;background:linear-gradient(90deg,var(--mk),transparent);opacity:.7}
.ov-toc{display:flex;align-items:baseline;gap:6px;height:27px;padding-top:6px;font-size:12.5px}
.ov-toc b{font-weight:500;flex:none}
.ov-toc .ex{font-size:10.5px;color:var(--ink2);flex:none;max-width:120px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ov-toc .ld{flex:1;border-bottom:1px dotted color-mix(in srgb,var(--ink2) 70%,transparent);transform:translateY(-3px);min-width:12px}
.ov-toc .n{font-family:var(--fl);font-size:13.5px;font-variant-numeric:oldstyle-nums;color:var(--ink)}

/* ───── 라일락 선화: Case Overview ───── */
.ov-arcs{position:absolute;left:0;right:0;top:0;height:74px;overflow:hidden;color:var(--sb);z-index:0;opacity:.45}
.ov-arcs svg{position:absolute;left:0;bottom:0}
.ov-case{display:flex;gap:10px;align-items:center;position:relative;z-index:1;padding:4px 0 8px}
.ov-case .im{width:104px;height:58px;flex:none;overflow:hidden;border-radius:3px;box-shadow:0 0 0 1px var(--ln)}
.ov-case .h2{font-size:18px}
.ov-case p{font-size:11px;color:var(--ink2);line-height:1.4}
.ov-crumb{display:flex;align-items:center;gap:4px;font-size:10.5px;color:var(--ink2);margin:10px 0 3px;letter-spacing:.04em}
.ov-crumb b{color:var(--ink);font-weight:500}
.ov-ch{display:flex;align-items:center;gap:8px;height:28px;font-size:12px;border-bottom:1px solid var(--hl)}
.ov-ch .no{font-family:var(--fl);font-size:12px;color:var(--ink2);width:34px;flex:none}
.ov-ch .t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ov-ch.on .t{color:var(--ink);font-weight:500}
.ov-ch .cv{color:var(--ink2);display:grid;place-items:center}
.ov-kids{position:relative;padding:2px 0 3px 42px;border-bottom:1px solid var(--hl)}
.ov-kids::before{content:"";position:absolute;left:17px;top:0;bottom:10px;width:1px;background:var(--ln)}
.ov-kid{display:flex;align-items:center;gap:7px;height:22px;font-size:11.5px;color:var(--ink)}
.ov-kid.ov-in{padding-left:14px}
.ov-kid .i{color:var(--ink2);display:grid}
.ov-kid .k{font-size:10px;color:var(--ink2)}
.ov-new{display:inline-flex;align-items:center;gap:3px;font-size:10px;color:var(--lk);font-weight:500;margin-left:auto}
.ov-g2{display:grid;grid-template-columns:1fr 1fr;column-gap:14px}
.ov-g2 .ov-r{height:30px}

/* ───── 프로젝트 패널 ───── */
.ov-inv{color-scheme:dark;color:var(--ink)}
.ov-pn{gap:0;padding-top:30px}
.ov-pname{font-family:var(--fd);font-size:20px;line-height:1.2;padding:0 4px}
.ov-psub{font-size:10.5px;color:var(--ink2);padding:2px 4px 0}
.ov-pbs{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:12px 0 10px}
.ov-pb{height:50px;border-radius:14px;background:var(--sf2);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:10px;color:var(--ink);text-align:center;line-height:1.15}
.ov-pb .ic{color:var(--ink2)}
.ov-pd{display:flex;align-items:center;gap:11px;height:36px;padding:0 10px;border-radius:18px;font-size:12.5px;color:var(--ink)}
.ov-pd .ic{color:var(--ink2)}
.ov-pd.on{background:color-mix(in srgb,var(--ac) 14%,transparent);color:var(--ac);font-weight:500}
.ov-pd.on .ic{color:var(--ac)}
.ov-pcap{font-size:10.5px;letter-spacing:.08em;color:var(--ink2);padding:10px 10px 2px;display:flex;align-items:center;gap:6px}
.ov-pi{display:flex;align-items:center;gap:9px;height:27px;padding:0 10px;font-size:11.8px;color:var(--ink)}
.ov-pi .ic{color:var(--ink2)}
.ov-pi .no{font-family:var(--fl);font-size:11.5px;color:var(--ink2);width:22px;flex:none}
.ov-pi.on{color:var(--ac)}
.ov-pi.on .no{color:var(--ac)}
.ov-pset{margin-top:auto;border-top:1px solid var(--hl);padding-top:6px}
.ov-bdrop{position:absolute;inset:0;z-index:0}
/* 원형 아이콘 줄 */
.ov-rlw{display:flex;gap:10px;flex:1;min-height:0}
.ov-rl{width:50px;flex:none;display:flex;flex-direction:column;align-items:center;gap:9px;padding-top:4px;position:relative}
.ov-rl::after{content:"";position:absolute;right:-6px;top:4px;bottom:0;width:1px;background:var(--hl)}
.ov-rc{display:flex;flex-direction:column;align-items:center;gap:3px;font-size:10px;color:var(--ink2)}
.ov-rc i{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px var(--ln);color:var(--ink);font-style:normal}
.ov-rc.on{color:var(--ink)}
.ov-rc.on i{box-shadow:inset 0 0 0 1px var(--mk),0 0 0 3px var(--sf),0 0 0 4px color-mix(in srgb,var(--mk) 55%,transparent);color:var(--ac)}
.ov-rl .ov-rc:last-child{margin-top:auto}
.ov-spot{position:absolute;left:-40px;top:-60px;width:320px;height:260px;border-radius:50%;
 background:radial-gradient(closest-side,color-mix(in srgb,var(--ink) 9%,transparent),transparent);pointer-events:none}
/* 진열장 타일 격자 */
.ov-dt{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--hl);box-shadow:0 0 0 1px var(--hl)}
.ov-dt>div{background:var(--sf);height:46px;display:flex;align-items:center;gap:8px;padding:0 10px;font-size:12px}
.ov-dt>div .ic{color:var(--ink2)}
.ov-dt>div.on{color:var(--ac);font-weight:500}
.ov-dt>div.on .ic{color:var(--ac)}
.ov-pcab{position:relative;padding:7px;border-radius:4px;margin:16px 0 2px}
.ov-pcab .ov-arch{background:var(--sf)}

/* ───── 새 문서 시트 ───── */
.ov-sh{padding-bottom:16px}
.ov-sht{display:flex;align-items:center;gap:8px;margin:0 0 10px}
.ov-sht .h2{font-size:19px}
.ov-sht .x{margin-left:auto;color:var(--ink2);display:grid}
.ov-seg{display:flex;height:34px;border-radius:17px;box-shadow:inset 0 0 0 1px var(--ln);padding:3px;font-size:11.5px;gap:0}
.ov-seg>span{flex:auto;display:flex;align-items:center;justify-content:center;gap:1px;border-radius:14px;color:var(--ink2);padding:0 2px;white-space:nowrap}
.ov-seg>span.on{background:var(--ink);color:var(--bg);font-weight:500}
.ov-seg>span.more{flex:none;padding:0 6px 0 8px;border-left:1px solid var(--hl);border-radius:0 14px 14px 0;color:var(--ink)}
.ov-fl{margin-top:11px}
.ov-fl .capk{display:flex;justify-content:space-between}
.ov-fl .capk em{font-style:normal;color:var(--ink2);font-weight:400;letter-spacing:0}
.ov-box{height:38px;border-radius:10px;box-shadow:inset 0 0 0 1px var(--ln);display:flex;align-items:center;gap:6px;padding:0 12px;font-size:12.5px;margin-top:4px;color:var(--ink)}
.ov-box.pl{color:var(--ink2)}
.ov-box.fo{box-shadow:inset 0 0 0 1.5px var(--ink)}
.ov-car{display:inline-block;width:1.5px;height:16px;background:var(--ac);margin-left:-4px}
.ov-box .sep{color:var(--ink2);display:grid}
.ov-box .cv{margin-left:auto;color:var(--ink2);display:grid}
.ov-go{display:flex;gap:8px;margin-top:16px}
.ov-go .btn{flex:1;height:40px;font-size:13px}
.ov-ul .ov-box{border-radius:0;box-shadow:inset 0 -1px 0 var(--ln);padding:0 2px}
.ov-ul .ov-box.fo{box-shadow:inset 0 -1.5px 0 var(--ink)}
.ov-gab{clip-path:polygon(0 22px,50% 0,100% 22px,100% 100%,0 100%);padding-top:22px;border-radius:0}
.ov-gab .grab{margin-top:6px}
.ov-peak{position:absolute;left:50%;top:9px;transform:translateX(-50%);display:grid}
.ov-chfseg{display:flex;gap:4px;flex-wrap:nowrap}
.ov-fade{overflow:hidden;-webkit-mask-image:linear-gradient(90deg,#000 82%,transparent);mask-image:linear-gradient(90deg,#000 82%,transparent)}
.ov-chfseg>span{height:30px;display:inline-flex;align-items:center;justify-content:center;padding:0 9px;font-size:11.3px;flex:none;color:var(--ink)}
.ov-chfseg>span.on{background:var(--ink);color:var(--bg)}
.ov-pop{background:linear-gradient(90deg,var(--sf) 62%,color-mix(in srgb,var(--sf) 90%,var(--bg)))}
.ov-popt{display:flex;flex-direction:column;gap:2px;margin:4px 0 6px}
.ov-popt .ln{display:flex;align-items:center;gap:7px}
.ov-popt .ln i{flex:1;height:1px;background:linear-gradient(90deg,var(--mk),transparent 85%);opacity:.85}
.ov-popt .h2{font-size:20px}
.ov-popt small{font-size:11px;color:var(--ink2)}
.ov-lv{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.ov-l2{margin-top:6px;border-radius:10px;box-shadow:inset 0 0 0 1px var(--ln);overflow:hidden}
.ov-l2>div{display:flex;align-items:center;gap:8px;height:32px;padding:0 12px;font-size:12px;border-bottom:1px solid var(--hl)}
.ov-l2>div:last-child{border-bottom:0}
.ov-l2>div .ic{color:var(--ink2)}
.ov-l2>div.on{color:var(--ink);font-weight:500}
.ov-l2>div.on .ck{margin-left:auto;color:var(--ac);display:grid}
.ov-l2>div .k{margin-left:auto;font-size:10.5px;color:var(--ink2)}

/* ───── 분류 페이지 ───── */
.ov-fav{display:flex;gap:8px;margin:10px 0 4px}
.ov-fav>div{flex:1;min-width:0;display:flex;align-items:center;gap:8px;height:44px;padding:0 10px;border-radius:12px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--hl)}
.ov-fav b{font-weight:500;font-size:12px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ov-fav>div>div span{font-size:10.5px;color:var(--ink2);display:block}
.ov-fav .av{width:28px;height:28px;font-size:11px}
.ov-g1{display:flex;align-items:center;gap:7px;margin:12px 0 5px;font-size:13px;font-weight:600}
.ov-g1 .ic{color:var(--ink2)}
.ov-g1 .n{font-family:var(--fl);font-weight:400;color:var(--ink2);font-size:12.5px}
.ov-gc{background:var(--sf);border-radius:12px;box-shadow:inset 0 0 0 1px var(--hl);padding:2px 12px 4px}
.ov-g2h{display:flex;align-items:center;gap:6px;height:28px;font-size:11px;color:var(--ink2);letter-spacing:.03em;border-bottom:1px solid var(--hl)}
.ov-g2h .ic{color:var(--ink2)}
.ov-g2h .n{font-family:var(--fl);margin-left:auto}
.ov-pr{display:flex;align-items:center;gap:10px;height:42px;padding-left:12px;border-bottom:1px solid var(--hl)}
.ov-pr:last-child{border-bottom:0}
.ov-pr .av{width:28px;height:28px;font-size:11px}
.ov-pr b{font-weight:500;font-size:12.3px;display:block}
.ov-pr>div span{font-size:10.5px;color:var(--ink2);display:block}
/* 단서판 분류: 국가 = 줄기, 세력 = 가지, 인물 = 사진 카드 */
.ov-cnt{display:flex;align-items:center;gap:8px;margin:8px 0 2px;position:relative;z-index:1}
.ov-cnt .lab{padding:3px 10px;font-family:var(--fsr);font-weight:600;font-size:13px}
.ov-cnt .n{font-family:var(--fl);color:var(--ink2);font-size:12px}
.ov-br{position:relative;padding:4px 0 4px 26px;z-index:1}
.ov-br::before{content:"";position:absolute;left:9px;top:-4px;bottom:0;width:1px;background:var(--ink2);opacity:.7}
.ov-br.end::before{bottom:auto;height:22px}
.ov-bl{position:relative;font-size:10.5px;letter-spacing:.06em;color:var(--ink2);height:20px;display:flex;align-items:center;gap:5px}
.ov-bl::before{content:"";position:absolute;left:-17px;top:10px;width:13px;border-top:1px dashed var(--ink2)}
.ov-bl::after{content:"";position:absolute;left:-20px;top:7px;width:7px;height:7px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 1.2px var(--ink2)}
.ov-pcs{display:flex;gap:9px;margin-top:3px}
.ov-pc{width:74px;background:var(--pp);padding:4px 4px 5px;border-radius:2px;color:var(--ppi);box-shadow:0 6px 12px -9px rgba(0,0,0,.7),0 0 0 1px color-mix(in srgb,var(--ppi) 10%,transparent);position:relative}
.ov-pc .im{height:58px;background:linear-gradient(160deg,#8a8b93,#4a4b52);display:grid;place-items:end center;color:#e4e4e8;overflow:hidden}
.ov-pc b{display:block;font-family:var(--fsr);font-weight:600;font-size:11px;margin-top:3px;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ov-pc span{display:block;font-size:9.5px;text-align:center;color:color-mix(in srgb,var(--ppi) 66%,transparent)}
.ov-pc .new{position:absolute;right:-5px;top:-5px}
.ov-pc.slt{background:transparent;box-shadow:none;border:1px dashed var(--ln);display:grid;place-items:center;height:93px;color:var(--ink2)}

/* ───── 펼친 화면 ───── */
.ov-wd{display:flex;height:100%}
.ov-wp{width:212px;flex:none;background:var(--sf);border-right:1px solid var(--hl);display:flex;flex-direction:column;padding:18px 12px 10px}
.ov-wp .ov-pbs{margin:10px 0 8px}
.ov-wp .ov-pb{height:44px;font-size:9.8px}
.ov-wp .ov-pcab{margin:14px 0 0}
.ov-wp .ov-dt>div{height:36px;font-size:11.5px;padding:0 8px}
.ov-wp .ov-pi{height:24px;font-size:11.3px}
.ov-wp .ov-pcap{padding:8px 8px 0}
.ov-wc{flex:1;min-width:0;position:relative;padding:18px 22px 0}
.ov-wh{display:flex;gap:16px;align-items:stretch}
.ov-wh .ov-frm .im{height:101px;width:180px}
.ov-wh .txt{flex:1;min-width:0;display:flex;flex-direction:column}
.ov-wh .h1{font-size:23px;white-space:nowrap}
.ov-wh p{font-size:11.5px;color:var(--ink2);margin-top:3px}
.ov-wrow{display:flex;gap:10px;align-items:center;margin-top:12px}
.ov-wrow>*{flex:1}
.ov-wrow .ov-cont{margin:0;height:36px;flex:1.8}
.ov-wc .ov-tiles{grid-template-columns:repeat(5,1fr)}
.ov-wc .ov-tile{height:74px}
.ov-wc .ov-tile.arc{grid-column:span 2}
"""

# ───────── 예시 데이터 ─────────
PROJ = "은빛 궁전의 밤"
INTRO = "연회 다음 날 사라진 은 식기, 그리고 잠긴 식기장."
SHORT = {"원고": "제2장", "인물": "리안", "국가": "에일라 왕국", "세력": "왕립 감찰원", "장소": "동쪽 회랑", "용어": "실버리움", "사건": "은 식기 도난", "노드": "의심 · 고용"}
CATS = [  # (이름, 아이콘, 개수, 예시)
    ("원고", "scroll", "6", "제2장 연회 다음 날 · 제3장"),
    ("인물", "person", "12", "리안 · 에드먼드 · 마거릿"),
    ("국가", "flag", "3", "에일라 왕국 · 노르드 연방"),
    ("세력", "shield", "4", "왕립 감찰원 · 은세공 조합"),
    ("장소", "place", "7", "동쪽 회랑 · 왕궁 연회장"),
    ("용어", "term", "9", "실버리움 · 은빛 서약"),
    ("사건", "event", "5", "은 식기 도난 · 연회"),
    ("노드", "nodes", "31", "의심 · 고용 · 목격"),
]


_CVN = 0


def cover(tone="ink"):
    """표지 그림 — 밤의 왕궁 정면(선 · 면 몇 개). 16:9로 그리고 slice로 어떤 틀에도 맞춘다."""
    P = {
        "ink": ("#3a3a40", "#77777f", "#ecebe6", "#16161a", "#2a2a2f", "#d9d3c2", "#9a9aa2"),
        "navy": ("#0d1533", "#3b4c80", "#f1e7cc", "#0a0f25", "#18204a", "#e2c27a", "#7d8bb8"),
        "dusk": ("#b9b2cd", "#eeebf4", "#ffffff", "#4b4560", "#6e6491", "#fff6dc", "#d4cee2"),
    }[tone]
    sky0, sky1, moon, bld, bld2, win, mist = P
    global _CVN
    _CVN += 1
    gid = f"ovg{tone}{_CVN}"
    arches = "".join(
        f'<path d="M{112+i*14} 140v-16a5 5 0 0 1 10 0v16z" fill="{win}" opacity="{.18 if i % 3 else .42}"/>' for i in range(7))
    upper = "".join(f'<rect x="{116+i*20}" y="98" width="4" height="9" fill="{win}" opacity=".3"/>' for i in range(5))
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{150-y}" fill="{mist}" opacity=".35"/>'
                   for x, y, w in ((0, 124, 18), (16, 116, 14), (34, 128, 22), (54, 120, 12), (250, 118, 16), (268, 126, 22), (292, 114, 14), (306, 124, 14)))
    return (f'<svg class="ov-cv" viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky0}"/><stop offset="1" stop-color="{sky1}"/></linearGradient></defs>'
            f'<rect width="320" height="180" fill="url(#{gid})"/>'
            f'<circle cx="252" cy="40" r="15" fill="{moon}" opacity=".92"/><circle cx="246" cy="36" r="15" fill="{sky0}" opacity=".35"/>'
            f'{city}'
            f'<path d="M84 150V74l10-14 10 14v76z" fill="{bld2}"/><path d="M216 150V74l10-14 10 14v76z" fill="{bld2}"/>'
            f'<path d="M100 150V90h120v60z" fill="{bld}"/>'
            f'<path d="M126 90q34-50 68 0z" fill="{bld}"/><path d="M160 46v-14M156 36h8" stroke="{bld}" stroke-width="2"/>'
            f'<path d="M100 90h120" stroke="{win}" stroke-width=".6" opacity=".5"/>'
            f'{upper}{arches}'
            f'<rect x="0" y="150" width="320" height="30" fill="{bld}"/>'
            f'<rect x="0" y="140" width="320" height="14" fill="#fff" opacity=".07"/>'
            f'<path d="M30 160h260" stroke="{win}" stroke-width=".5" opacity=".25"/></svg>')


def arch_svg(w=46, h=14):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".9">'
            f'<path d="M2 {h-1}h{w*0.3}M{w-2} {h-1}h-{w*0.3}"/>'
            f'<path d="M{w*0.32} {h-1}V7a{w*0.18} {w*0.18} 0 0 1 {w*0.36} 0V{h-1}"/>'
            f'<circle cx="{w/2}" cy="{h-5}" r="1.3" fill="currentColor"/></svg>')


def corner_star(pos):
    x, y = pos
    return f'<span class="cs o2" style="{x};{y}">{star4(9, fill="var(--mk)")}</span>'


# ───────── 공통 조각 ─────────
def srch(txt="이름 · 본문 찾기"):
    return f'<div class="ov-srch">{ic("search", 15)}<span>{txt}</span></div>'


def cat_rows(rows=CATS, chev=True):
    out = []
    for n, i, c, ex in rows:
        cv = f'<span class="cv">{ic("chevr", 14)}</span>' if chev else ""
        out.append(f'<div class="ov-r"><span class="i">{ic(i, 16)}</span><b>{n}</b><span class="ex">{ex}</span>'
                   f'<span class="n">{c}</span>{cv}</div>')
    return '<div class="ov-rows">' + "".join(out) + "</div>"


def foot():
    return (f'<div class="ov-foot"><span>{ic("plus", 14)}분류 추가</span>'
            f'<span>{ic("folder", 14)}보관한 문서 <i class="n" style="font-style:normal">3</i></span></div>')


def quiet_body(fab=True):
    """조용한 잉크 개요 본문 — 다른 화면의 뒤 배경으로도 쓴다."""
    f = f'<span class="fab">{ic("plus", 22)}</span>' if fab else ""
    return f"""
<div class="ov-hero">{cover('ink')}</div>
<div class="top ov-ontop"><span class="ib">{ic('menu')}</span><span class="t"></span><span class="ib">{ic('more')}</span></div>
<div class="ov-sp" style="height:99px"></div>
<div class="body">
  <div class="ov-hd"><div class="h1">{PROJ}</div><p>{INTRO}</p></div>
  <div class="ov-cont"><span class="dim">{ic('pen', 16)}</span><b>이어 쓰기</b><span class="tx">제2장 · 연회 다음 날</span><span class="dim">{ic('chevr', 14)}</span></div>
  {srch()}
  {cat_rows()}
  {foot()}
</div>{f}"""


# ═════════ 1. 개요 ═════════
def ov_ink():
    return phone(quiet_body(), "ink", False, cls="ov-fb",
                 label="개요 · 조용한 잉크 · 지금 앱 그대로, 표지만 끝까지",
                 sub="16:9 표지가 상태 막대 밑까지 깔리고 ≡ · ⋮만 그 위에 흰 선으로. 분류는 설정 화면처럼 한 줄에 이름 · 예시 · 개수. 장식 0 — 게임에서 가져온 것은 없다(기준선).")


def ov_board():
    def nc(name, n, ex, new=False):
        s = f'<span class="o2">{star4(10)}</span>' if new else ""
        return f'<div class="ov-tn"><div class="ov-nc card torn"><b>{name}</b><span class="ex">{ex}</span>{s}<span class="n">{n}</span></div></div>'
    wiki = "".join(nc(n, c, ex, new=(n == "장소")) for n, _, c, ex in CATS[1:7])
    tree = f"""
<div class="ov-tr">
  {nc('원고', '6', '제2장 연회 다음 날')}
  <div class="ov-tn wk"><div class="ov-tl">위키 문서</div>
    <div class="ov-tr ov-tr2">{wiki}
      <div class="ov-tn"><div class="ov-ns slot fr"><span class="plus">{ic('plus', 12)}</span>분류 추가</div></div>
    </div>
  </div>
  {nc('노드', '31', '의심 · 고용 · 목격')}
  <div class="ov-tn"><div class="ov-ns slot q">{ic('folder', 14)}보관한 문서 <span class="num">3</span></div></div>
</div>"""
    body = f"""
<div class="top"><span class="ib">{ic('menu')}</span><span class="t">개요</span><span class="ib">{ic('more')}</span></div>
<div class="body">
  <div class="ov-bdrose o2">{use('sy-rose', 300, 300, style='opacity:.1')}</div>
  <div class="ov-bdhd">
    <div class="ov-ph tilt3"><div class="im">{cover('ink')}</div><div class="cp">{PROJ}</div></div>
    <div class="ov-scrap card torn tilt2"><div class="k">{ic('pen', 11)}이어 쓰기</div><b>제2장</b>연회 다음 날</div>
  </div>
  <div class="ov-intro">{INTRO}</div>
  {tree}
</div>
<div class="ov-tray tornb">{srch()}<span class="fab">{ic('plus', 20)}</span></div>"""
    return phone(body, "board", True,
                 label="개요 · 숯빛 단서판 · 분류가 왼→오 흐름도의 마디",
                 sub="단서판의 「세로 줄기 + 점 마디 → 종이 카드」 나무형 순서도로 원고 · 위키 문서 · 노드를 가르고, 분류 추가는 「+」 액자 칸, 보관은 어두운 칸. 표지는 흰 테 사진 카드, 찾기 · + 는 아래 쟁반에. 새로 생긴 분류 문서에만 남보라 별.")


def ov_brass():
    tiles = "".join(
        f'<div class="ov-tile"><span class="i">{ic(i, 17)}</span><span class="n">{c}</span><b>{n}</b><span class="ex">{SHORT[n]}</span></div>'
        for n, i, c, ex in CATS)
    tiles += f'<div class="ov-tile add"><span class="plus">{ic("plus", 14)}</span><b>분류 추가</b></div>'
    tiles += f'<div class="ov-tile arc"><span class="i">{ic("folder", 17)}</span><span class="n" style="color:var(--ink2)">3</span><b>보관한 문서</b><span class="ex">숨긴 장 · 문서</span></div>'
    body = f"""
<div class="top"><span class="ib">{ic('menu')}</span><span class="t"></span><span class="ib">{ic('more')}</span></div>
<div class="body">
  <div class="ov-frm"><span class="ov-bx o2"></span><div class="im">{cover('navy')}</div></div>
  <div class="ov-ttl"><span class="h1">{PROJ}</span></div>{rule('end', cls='o2')}
  <p class="dim" style="font-size:11.5px;margin-top:3px">{INTRO}</p>
  <div class="ov-act">{srch('찾기')}<span class="btn sm chf" style="padding:0 16px">{ic('pen', 14)}이어 쓰기</span></div>
  <div class="ov-cab"><span class="ov-bx o2"></span><span class="ov-arch o2">{arch_svg()}</span><div class="ov-tiles">{tiles}</div></div>
</div>
<span class="fab dia" style="bottom:22px;right:20px;width:44px;height:44px">{ic('plus', 20)}</span>"""
    return phone(body, "brass", False,
                 label="개요 · 황동 진열장 · 분류가 진열장 정사각 칸",
                 sub="메인 메뉴의 「진열장 막대 안 정사각 아이콘 칸」을 3열로 — 분류 여덟 + 분류 추가 + 보관(어두운 칸). 개수는 제목체 큰 숫자, 진열장 테와 가운데 아치만 금 선(o2). 표지 테도 금 머리카락 선 하나.")


def ov_book():
    toc = "".join(
        f'<div class="ov-toc"><b>{n}</b><span class="ex">{ex.split(" · ")[0]}</span><span class="ld"></span><span class="n">{c}</span></div>'
        for n, _, c, ex in CATS)
    body = f"""
<div class="top"><span class="ib">{ic('menu')}</span><span class="t"></span><span class="ib">{ic('search')}</span><span class="ib">{ic('more')}</span></div>
<div class="body">
  <div class="ov-bk">
    <span class="fr1 o2"></span><span class="fr2 o2"></span>
    {corner_star(('left:3px', 'top:3px'))}{corner_star(('right:3px', 'top:3px'))}{corner_star(('left:3px', 'bottom:3px'))}{corner_star(('right:3px', 'bottom:3px'))}
    <div class="ov-lb"><div class="im">{cover('navy')}</div></div>
    <div class="h1">{PROJ}</div>
    {rule('center', cls='o2')}
    <p>{INTRO}</p>
  </div>
  <div class="ov-qc"><span class="mk">{ic('quill', 16)}</span><b>이어 쓰기</b><span class="tx">제2장 · 연회 다음 날</span><span class="dim">{ic('chevr', 14)}</span></div>
  <div class="ov-tch"><span class="h2">목차</span><i class="o2"></i></div>
  {toc}
  {foot()}
</div>
<span class="fab ring" style="bottom:20px">{ic('plus', 22)}</span>"""
    return phone(body, "book", True, tag="(규칙 예외) 넓은 남색 면 · 금박 제목 / (흐름 변경) 찾기를 위 막대로",
                 label="개요 · 동화책 · 표지가 금박 책 표지, 분류는 목차",
                 sub="오프닝 동화책의 남색 표지 · 금박 테 · 별을 개요 머리에. 그림은 저장된 16:9 표지를 2.40:1 띠로 가려 보일 뿐(자르기 단계는 그대로). 분류는 점선 이음표가 있는 책 목차, 찾기는 위 막대 돋보기로 옮김.")


def ov_case():
    kids = [("event", "은 식기 도난", "사건", False), ("event", "잠긴 식기장", "속한 사건", False), ("event", "연회장 정전", "사건", True)]
    kh = "".join(
        f'<div class="ov-kid{" ov-in" if k == "속한 사건" else ""}"><span class="i">{ic(i, 13)}</span>{n}<span class="k">{k}</span>'
        f'{f"<span class=ov-new>{star4(9)}새</span>" if nw else ""}</div>' for i, n, k, nw in kids)
    wiki = "".join(
        f'<div class="ov-r"><span class="i">{ic(i, 15)}</span><b>{n}</b><span class="ex"></span><span class="n">{c}</span></div>'
        for n, i, c, ex in CATS[1:])
    body = f"""
<div class="ov-arcs o2">{arcade_svg()}</div>
<div class="top"><span class="ib">{ic('menu')}</span><span class="t"></span><span class="ib">{ic('more')}</span></div>
<div class="body">
  <div class="ov-case"><div class="im">{cover('dusk')}</div><div><div class="h2">{PROJ}</div><p>{INTRO}</p></div></div>
  <div class="ov-act" style="margin:2px 0 0">{srch('찾기')}<span class="btn sm">{ic('pen', 14)}이어 쓰기</span></div>
  <div class="ov-crumb">개요 {ic('chevr', 11)} <b>원고</b> {ic('chevr', 11)} 장 <span class="num">6</span></div>
  <div class="ov-ch"><span class="no">제1장</span><span class="t">안개 낀 도착</span><span class="cv">{ic('chevr', 13)}</span></div>
  <div class="ov-ch on"><span class="no" style="color:var(--ac)">제2장</span><span class="t">연회 다음 날</span><span class="dot"></span><span class="cv">{ic('chev', 13)}</span></div>
  <div class="ov-kids">{kh}</div>
  <div class="ov-ch"><span class="no">제3장</span><span class="t">동쪽 회랑의 밤</span><span class="ov-new" style="margin-left:0">{star4(9)}새</span><span class="cv">{ic('chevr', 13)}</span></div>
  <div class="ov-crumb" style="margin-top:12px">개요 {ic('chevr', 11)} <b>분류</b></div>
  <div class="ov-g2">{wiki}</div>
  {foot()}
</div>
<span class="fab" style="bottom:18px">{ic('plus', 22)}</span>"""
    return phone(body, "lilac", False, tag="(흐름 변경) 장을 펼쳐 그 장에 나오는 사건까지",
                 label="개요 · 라일락 선화 · 「Case Overview」 장 › 사건 계층",
                 sub="게임 단서판 머리의 「주요 사건 › 제1장 › 사건」 계층을 개요에. 장을 누르면 그 자리에서 펼쳐 그 장이 링크한 사건 문서를 보여 주고(저장 없이 모음, 속한 사건은 한 단 들여씀), 마지막으로 연 뒤 새로 생긴 것에 남보라 별 「새」. 나머지 분류는 두 줄 격자로 줄임.")


def arcade_svg(w=300, h=74):
    """라일락 선화 — 위 막대 뒤 아치 회랑 띠를 가는 선으로(장식)."""
    arcs = "".join(f'<path d="M{12+i*46} {h}V36a23 23 0 0 1 46 0V{h}"/>' for i in range(7))
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".6">'
            f'<path d="M0 6h{w}M0 9h{w}M0 {h-.5}h{w}"/>{arcs}</svg>')


# ═════════ 2. 프로젝트 패널 ═════════
def pbtns():
    return (f'<div class="ov-pbs"><div class="ov-pb">{ic("book", 17)}서재로</div>'
            f'<div class="ov-pb">{ic("set", 17)}프로젝트 설정</div>'
            f'<div class="ov-pb">{ic("star", 16)}즐겨찾기</div></div>')


DEST = [("개요", "home"), ("원고", "scroll"), ("노드", "nodes"), ("위키", "wiki")]
CHS = [("1", "안개 낀 도착"), ("2", "연회 다음 날"), ("3", "동쪽 회랑의 밤")]
WIKI = [("person", "리안"), ("person", "에드먼드 그레이"), ("place", "동쪽 회랑"), ("term", "실버리움")]


def doclist(on_ch="2", wiki=WIKI):
    ch = "".join(f'<div class="ov-pi{" on" if n == on_ch else ""}"><span class="no">{n}</span>{t}</div>' for n, t in CHS)
    wk = "".join(f'<div class="ov-pi">{ic(i, 14)}{t}</div>' for i, t in wiki)
    return f'<div class="ov-pcap">장</div>{ch}<div class="ov-pcap">위키</div>{wk}'


def backdrop():
    return f'<div class="ov-bdrop">{quiet_body(fab=False)}</div><div class="scrim"></div>'


def pn_quiet():
    dest = "".join(f'<div class="ov-pd{" on" if n == "개요" else ""}">{ic(i, 17)}{n}</div>' for n, i in DEST)
    panel = f"""
<div class="panel ov-pn ov-inv">
  <div class="ov-pname">{PROJ}</div>
  {pbtns()}
  {srch('프로젝트 찾기')}
  <div style="margin-top:8px">{dest}</div>
  <div class="hair" style="margin:6px 4px 0"></div>
  {doclist()}
  <div class="ov-pset"><div class="ov-pd">{ic('set', 17)}앱 설정</div></div>
</div>"""
    return phone(backdrop() + panel, "ink", False, cls="ov-fb",
                 label="프로젝트 패널 · 조용한 잉크 · 지금 앱의 반대 색 띠",
                 sub="지금 테마처럼 밝은 화면 위에서도 패널만 먹. 이름 아래 같은 폭 둥근 단추 셋, 찾기, 목적지 넷(지금 = 보라 옅은 면), 장 · 위키 목록, 아래 끝 앱 설정. 장식 0.")


def pn_rail():
    rail = "".join(f'<div class="ov-rc{" on" if n == "개요" else ""}"><i>{ic(i, 17)}</i>{n}</div>' for n, i in DEST)
    rail += f'<div class="ov-rc"><i>{ic("set", 17)}</i>앱 설정</div>'
    panel = f"""
<div class="panel ov-pn" style="width:86%">
  <span class="ov-spot o3"></span>
  <div class="ov-pname" style="position:relative">{PROJ}</div>
  {pbtns()}
  {srch('프로젝트 찾기')}
  <div class="ov-rlw" style="margin-top:12px">
    <div class="ov-rl">{rail}</div>
    <div class="f1" style="margin-left:4px">{doclist(wiki=WIKI + [("shield", "왕립 감찰원")])}</div>
  </div>
</div>"""
    return phone(backdrop() + panel, "vault", True, cls="ov-fb",
                 label="프로젝트 패널 · 기억 금고 · 왼쪽 원형 아이콘 줄",
                 sub="캐릭터 화면 왼쪽의 세로 원형 아이콘 줄을 목적지 넷으로 — 지금 칸만 금 이중 고리 + 보라 아이콘. 앱 설정은 줄 맨 아래 원. 오른쪽은 장 · 위키 목록. 패널 위 옅은 스포트라이트는 o3.")


def pn_tiles():
    dt = "".join(f'<div class="{"on" if n == "개요" else ""}">{ic(i, 17)}{n}</div>' for n, i in DEST)
    panel = f"""
<div class="panel ov-pn">
  <div class="ov-pname">{PROJ}</div>
  {rule('end', cls='o2')}
  {pbtns()}
  {srch('프로젝트 찾기')}
  <div class="ov-pcab"><span class="ov-bx o2"></span><span class="ov-arch o2">{arch_svg()}</span><div class="ov-dt">{dt}</div></div>
  {doclist()}
  <div class="ov-pset"><div class="ov-pd">{ic('set', 17)}앱 설정</div></div>
</div>"""
    return phone(backdrop() + panel, "brass", False, cls="ov-fb",
                 label="프로젝트 패널 · 황동 진열장 · 목적지 넷이 진열장 칸",
                 sub="Esc 메뉴의 같은 크기 타일 격자를 목적지 넷만으로 2×2(타임라인 · 톱니 칸은 넣지 않음). 진열장 테 · 아치 · 이름 밑 금 괘선만 장식(o2), 단추 셋은 둥근 면 그대로.")


# ═════════ 3. 새 문서 시트 ═════════
def seg(on="인물"):
    items = ["장", "인물", "국가", "세력", "장소", "용어"]
    s = "".join(f'<span class="{"on" if x == on else ""}">{x}</span>' for x in items)
    return f'<div class="ov-seg">{s}<span class="more">그 밖{ic("chev", 12)}</span></div>'


def sh_quiet():
    sheet = f"""
<div class="sheet ov-sh">
  <div class="grab"></div>
  <div class="ov-sht"><span class="h2">새 문서</span><span class="x">{ic('x', 18)}</span></div>
  {seg('인물')}
  <div class="ov-fl"><div class="capk">이름</div><div class="ov-box fo">클라라<span class="ov-car"></span></div></div>
  <div class="ov-fl"><div class="capk">한 줄 설명 <em>선택</em></div><div class="ov-box pl">예: 왕궁 시종단의 하녀</div></div>
  <div class="ov-fl"><div class="capk">소속 <em>선택</em></div><div class="ov-box">에일라 왕국<span class="sep">{ic('chevr', 13)}</span>왕궁 시종단<span class="cv">{ic('chev', 14)}</span></div></div>
  <div class="ov-go"><span class="btn">만들기</span></div>
</div>"""
    return phone(backdrop() + sheet, "ink", False, cls="ov-fb",
                 label="새 문서 시트 · 조용한 잉크 · 긴 알약 → 이름 → 설명 → 소속",
                 sub="개요의 + 에서 열림. 맨 위 긴 알약에서 분류를 고르고(그 밖 ▾ = 사용자 분류) 이름만 쓰면 「만들기」. 인물은 소속이 국가 › 세력 두 단. 뒤 개요는 어둡게만(Q4). 장식 0.")


def sh_gable():
    segs = "".join(f'<span class="{"on " if x == "세력" else ""}chf{"" if x == "세력" else "o"}">{x}</span>'
                   for x in ["장", "인물", "국가", "세력", "장소", "용어"])
    sheet = f"""
<div class="sheet ov-sh ov-gab ov-ul">
  <span class="ov-peak o2">{medal(13)}</span>
  <div class="ov-sht" style="justify-content:center;margin:6px 0 10px"><span class="h2">새 문서</span></div>
  <div class="fx ai g4"><div class="ov-chfseg ov-fade f1">{segs}</div><span class="chip" style="height:30px">그 밖{ic('chev', 12)}</span></div>
  <div class="ov-fl"><div class="capk">이름</div><div class="ov-box fo">은세공 조합<span class="ov-car"></span></div></div>
  <div class="ov-fl"><div class="capk">한 줄 설명 <em>선택</em></div><div class="ov-box pl">한 줄로 적어요</div></div>
  <div class="ov-fl"><div class="capk">속한 국가 <em>선택</em></div><div class="ov-box">노르드 연방<span class="cv">{ic('chev', 14)}</span></div></div>
  <div class="ov-go"><span class="btn chf">만들기</span></div>
</div>"""
    return phone(backdrop() + sheet, "book", False, cls="ov-fb",
                 label="새 문서 시트 · 동화책 · 박공 머리 시트",
                 sub="단계 계획 카드의 위가 뾰족한 박공을 시트 머리로, 꼭대기에 작은 메달(o2). 분류는 끝이 깎인 알약이라 한 줄에 다 들지 않아 옆으로 넘김(장소가 끝에서 흐려지고 용어는 넘겨야 보임), 입력칸은 밑줄만(본문 영역 장식 0). 세력을 고르면 소속 칸이 「속한 국가」 하나로 바뀜.")


def sh_popup():
    lv1 = "".join(f'<span class="chip{" on" if x == "에일라 왕국" else ""}">{x}</span>' for x in ["에일라 왕국", "노르드 연방", "없음"])
    lv2 = (f'<div>{ic("shield", 15)}왕립 감찰원<span class="k">2</span></div>'
           f'<div class="on">{ic("shield", 15)}왕궁 시종단<span class="ck">{ic("check", 16)}</span></div>'
           f'<div class="dim">{ic("x", 15)}세력 없음</div>')
    sheet = f"""
<div class="sheet ov-sh ov-pop">
  <div class="grab"></div>
  <div class="ov-popt"><div class="ln"><span class="h2">새 인물</span><i class="o2"></i><span class="o2">{star4(12)}</span></div>
    <small>인물 분류에서 열어 분류 고르기가 없어요</small></div>
  <div class="ov-fl"><div class="capk">이름</div><div class="ov-box fo">클라라<span class="ov-car"></span></div></div>
  <div class="ov-fl"><div class="capk">소속 · 1단 국가 <em>선택</em></div><div class="ov-lv">{lv1}</div></div>
  <div class="ov-fl"><div class="capk">2단 세력</div><div class="ov-l2">{lv2}</div></div>
  <div class="ov-fl"><div class="capk">한 줄 설명 <em>선택</em></div><div class="ov-box pl">예: 왕궁 시종단의 하녀</div></div>
  <div class="ov-go"><span class="btn">만들기</span></div>
</div>"""
    return phone(cat_body_board(fab=False) + '<div class="scrim"></div>' + sheet, "board", True,
                 label="새 문서 시트 · 숯빛 단서판 · 금 괘선 + 네 갈래 별 제목",
                 sub="「Effects Acquired」 팝업의 「세리프 제목 + 금 괘선 + 작은 네 갈래 별」을 시트 머리에, 판은 오른쪽으로 옅어짐. 인물 분류 페이지의 + 에서 열려 알약이 없고, 소속은 국가 칩 → 그 국가의 세력 목록 두 단이 펼쳐 보임.")


# ═════════ 4. 분류 페이지 ═════════
def cat_ink():
    def pr(a, n, r):
        return f'<div class="ov-pr"><span class="av">{a}</span><div><b>{n}</b><span>{r}</span></div></div>'
    body = f"""
<div class="top"><span class="ib">{ic('back')}</span><span class="t">인물</span><span class="ib">{ic('more')}</span></div>
<div class="body">
  {srch('인물 안에서 찾기')}
  <div class="ov-fav">
    <div><span class="mk">{ic('star', 12)}</span><div style="min-width:0"><b>리안</b><span>탐정</span></div></div>
    <div><span class="mk">{ic('star', 12)}</span><div style="min-width:0"><b>마거릿 오웰</b><span>감찰관</span></div></div>
  </div>
  <div class="ov-g1">{ic('flag', 15)}에일라 왕국<span class="n">5</span></div>
  <div class="ov-gc">
    <div class="ov-g2h">{ic('shield', 13)}왕립 감찰원<span class="n">2</span></div>
    {pr('리', '리안', '탐정')}{pr('마', '마거릿 오웰', '감찰관')}
    <div class="ov-g2h">{ic('shield', 13)}왕궁 시종단<span class="n">2</span></div>
    {pr('에', '에드먼드 그레이', '집사')}{pr('클', '클라라', '하녀')}
    <div class="ov-g2h">세력 없음<span class="n">1</span></div>
    {pr('노', '노아 벨', '마부')}
  </div>
  <div class="ov-g1">{ic('flag', 15)}노르드 연방<span class="n">1</span></div>
</div>
<span class="fab">{ic('plus', 22)}</span>"""
    return phone(body, "ink", True,
                 label="분류 페이지 · 조용한 잉크 · 소속별 카드 묶음",
                 sub="맨 위 분류 안 찾기, 즐겨찾기한 인물이 맨 앞. 1단 국가 = 굵은 머리, 2단 세력 = 카드 안 작은 머리. 가나다 색인 없음, 새 인물은 + 하나(이 분류로 바로). 장식 0.")


def cat_body_board(fab=True):
    def pc(n, r, new=False):
        s = f'<span class="new o2">{star4(12)}</span>' if new else ""
        return f'<div class="ov-pc">{s}<div class="im">{ic("person", 30, 1.1)}</div><b>{n}</b><span>{r}</span></div>'
    f = f'<span class="fab">{ic("plus", 20)}</span>' if fab else ""
    return f"""
<div class="top"><span class="ib">{ic('back')}</span><span class="t">인물</span><span class="ib">{ic('more')}</span></div>
<div class="body">
  <div class="ov-bdrose o2" style="top:60px">{use('sy-rose', 300, 300, style='opacity:.1')}</div>
  <div class="ov-cnt"><span class="lab card torn">에일라 왕국</span><span class="n">5</span></div>
  <div class="ov-br"><div class="ov-bl">왕립 감찰원</div><div class="ov-pcs">{pc('리안', '탐정')}{pc('마거릿 오웰', '감찰관')}</div></div>
  <div class="ov-br"><div class="ov-bl">왕궁 시종단</div><div class="ov-pcs">{pc('에드먼드', '집사')}{pc('클라라', '하녀', True)}</div></div>
  <div class="ov-br"><div class="ov-bl">세력 없음</div><div class="ov-pcs">{pc('노아 벨', '마부')}</div></div>
  <div class="ov-cnt" style="margin-top:4px"><span class="lab card torn">노르드 연방</span><span class="n">1</span></div>
  <div class="ov-br end"><div class="ov-bl">은세공 조합 <span class="num">1</span></div></div>
</div>
<div class="ov-tray tornb">{srch('인물 안에서 찾기')}{f}</div>"""


def cat_board():
    return phone(cat_body_board(), "board", False,
                 label="분류 페이지 · 숯빛 단서판(밝게) · 국가 줄기 › 세력 가지 › 사진 카드",
                 sub="1단 국가 = 찢긴 종이 이름표, 2단 세력 = 점 마디 가지, 인물 = 흰 테 사진 카드(그림이 없으면 실루엣). 가지 안은 옆으로 넘김. 새 문서만 남보라 별, 찾기 · + 는 아래 쟁반.")


# ═════════ 5. 펼친 화면 ═════════
def wide_brass():
    dt = "".join(f'<div class="{"on" if n == "개요" else ""}">{ic(i, 15)}{n}</div>' for n, i in DEST)
    tiles = "".join(
        f'<div class="ov-tile"><span class="i">{ic(i, 16)}</span><span class="n">{c}</span><b>{n}</b><span class="ex">{SHORT[n]}</span></div>'
        for n, i, c, ex in CATS)
    tiles += f'<div class="ov-tile add"><span class="plus">{ic("plus", 13)}</span><b>분류 추가</b></div>'
    tiles += f'<div class="ov-tile arc"><span class="i">{ic("folder", 16)}</span><span class="n" style="color:var(--ink2)">3</span><b>보관한 문서</b><span class="ex">숨긴 장 · 문서</span></div>'
    panel = f"""
<div class="ov-wp">
  <div class="ov-pname" style="font-size:18px">{PROJ}</div>
  {rule('end', cls='o2')}
  {pbtns()}
  {srch('프로젝트 찾기')}
  <div class="ov-pcab"><span class="ov-bx o2"></span><span class="ov-arch o2">{arch_svg(40, 12)}</span><div class="ov-dt">{dt}</div></div>
  {doclist(wiki=WIKI[:3])}
  <div class="ov-pset"><div class="ov-pd" style="height:30px">{ic('set', 15)}앱 설정</div></div>
</div>"""
    content = f"""
<div class="ov-wc">
  <div class="ov-wh">
    <div class="ov-frm"><span class="ov-bx o2"></span><div class="im">{cover('navy')}</div></div>
    <div class="txt"><div class="h1">{PROJ}</div>{rule('end', cls='o2')}<p>{INTRO}</p></div>
  </div>
  <div class="ov-wrow"><div class="ov-cont"><span class="dim">{ic('pen', 16)}</span><b>이어 쓰기</b><span class="tx">제2장 · 연회 다음 날</span><span class="dim">{ic('chevr', 14)}</span></div>{srch()}</div>
  <div class="ov-cab" style="margin-top:20px"><span class="ov-bx o2"></span><span class="ov-arch o2">{arch_svg()}</span><div class="ov-tiles">{tiles}</div></div>
  <span class="fab dia" style="bottom:20px;right:24px;width:42px;height:42px">{ic('plus', 19)}</span>
</div>"""
    return wide(f'<div class="ov-wd">{panel}{content}</div>', "brass", False,
                label="펼친 화면 · 황동 진열장 · 패널 늘 보임 + 개요",
                sub="넓은 화면은 ≡ 없이 패널이 왼쪽에 늘 있다. 패널은 목적지 2×2 진열장, 개요는 표지 옆에 제목 · 소개 · 이어 쓰기, 아래 분류 아홉 칸이 한 줄 다섯 칸으로 넓어짐.")


SECTIONS = [
    {"id": "ov-overview", "title": "개요 — 프로젝트의 문서 목차",
     "lede": "하는 일: 이 프로젝트에 무엇이 있는지 훑고 골라 들어가기. 주 단추 = 오른쪽 아래 + (새 문서). 이어 쓰기는 머리 바로 아래 한 줄.",
     "items": [ov_ink(), ov_board(), ov_brass(), ov_book(), ov_case()],
     "notes": '<p class="d">조용한 잉크는 지금 구조 그대로이고, 나머지 넷은 분류 목록의 「겉옷」만 바꾼다(Q9). 흐름도 · 진열장 칸 · 목차 모두 누르면 똑같이 분류 페이지로 간다.</p>'
              '<p class="d">진열장 칸은 예시를 한 줄로 줄여 개수가 먼저 읽히고, 목차는 예시를 하나만 남긴다. 예시가 중요하면 조용한 잉크 · 단서판 쪽이 낫다.</p>'
              '<p class="d">Case Overview만 흐름이 바뀐다. 장을 그 자리에서 펼치는 대신 분류 페이지로 가는 한 단계가 줄고, 「새」 표식은 「마지막으로 연 때」라는 새 기록이 필요하다.</p>'},
    {"id": "ov-panel", "title": "프로젝트 패널",
     "lede": "하는 일: 목적지 넷과 문서 사이를 옮겨 다니기. 커버 화면은 ≡로 열고 바깥을 누르면 닫힘. 주 단추 없음 — 목적지 줄이 곧 주 동작.",
     "items": [pn_quiet(), pn_rail(), pn_tiles()],
     "notes": '<p class="d">세 안 모두 순서가 같다: 이름 → 같은 폭 단추 셋 → 찾기 → 목적지 넷 → 장 · 위키 → 앱 설정. 바뀌는 것은 목적지의 모양뿐(줄 · 원형 아이콘 · 진열장 칸).</p>'
              '<p class="d">원형 아이콘 줄은 목록 칸이 좁아져 긴 문서 이름이 잘리기 쉽다. 진열장 칸은 목적지가 한눈에 들어오지만 목록이 한 화면에 덜 들어간다.</p>'},
    {"id": "ov-new", "title": "새 문서 시트",
     "lede": "하는 일: 분류를 고르고 이름 하나로 문서 만들기. 주 단추 = 「만들기」. 개요에서 열면 맨 위 긴 알약, 분류 페이지에서 열면 알약 없이 그 분류로.",
     "items": [sh_quiet(), sh_gable(), sh_popup()],
     "notes": '<p class="d">세 장은 서로 다른 상태도 함께 보인다: 인물(국가 › 세력 한 칸) · 세력(속한 국가 하나) · 분류 페이지에서 연 인물(두 단을 펼친 모습). 국가 · 장소 · 용어는 소속 칸이 없다.</p>'
              '<p class="d">박공 시트는 알약을 깎인 모양으로 바꾸며 다섯 개만 보이고 나머지는 옆으로 넘긴다. 긴 알약 한 줄에 일곱을 다 보이는 조용한 잉크 쪽이 고르기는 빠르다.</p>'},
    {"id": "ov-cat", "title": "분류 페이지 — 인물",
     "lede": "하는 일: 한 분류의 문서를 소속별로 보고 고르기. 주 단추 = + (이 분류로 바로 새 문서).",
     "items": [cat_ink(), cat_board()],
     "notes": '<p class="d">둘 다 1단 국가 → 2단 세력 순서이고, 즐겨찾기는 조용한 잉크에서만 맨 앞 줄로 보였다(단서판에서는 같은 자리에 둘지 확인 필요).</p>'},
    {"id": "ov-wide", "title": "펼친 화면 — 패널 + 개요",
     "lede": "하는 일: 커버와 같다. 넓은 화면에서는 패널이 늘 보여 ≡가 없다.",
     "items": [wide_brass()]},
]
