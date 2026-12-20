"""위키 화면 — 위키 문서(인물) · 편집 상태 · 사건 연표(사건 분류 페이지) · 본문 블록 견본.

범위 근거: docs/00-scope.md 4절 위키형 페이지(본문 블록 8종 · 제자리 편집 · 사건 · 연표 · 글자 서식).
시각 근거: research/sp-launch-ui-screens.md 20절(Unknown Info), research/mind-palace-evidence-board-ui.md 7.4(방의 문패),
research/bioshock-and-victorian-game-ui.md 16.2 위키 행(작은 라벨 + 큰 제목 + 머리카락 괘선 / 마스트헤드),
research/victorian-nouveau-steampunk-ornament.md 6.2 · 6.3(겹괘 · 첫 글자 장식은 위키 첫 문단에만 한 화면 하나).
그리지 않은 것: 문서 상태 도장, 인물 카드 뒤집기, 길게 눌러 미리 보기, 관계 상태, 「채우면 드러나는」 움직임.
"""
from base import phone, wide, ic, star4, rule, rose_window, links, medal, use, astrolabe

PREFIX = "wk-"

CSS = """
/* ── 공통: 문서 머리 · 본문 ── */
.wk-doc{padding-top:2px}
.wk-p{font-family:var(--fsr);font-size:12.6px;line-height:1.72;margin:0 0 10px}
.wk-a{text-decoration:underline;text-decoration-color:var(--lk);text-decoration-thickness:1px;text-underline-offset:3px}
.wk-fn{font-family:var(--fl);font-size:10px;color:var(--lk);vertical-align:super;line-height:0;margin-left:1px}
.wk-sh{display:flex;align-items:baseline;gap:7px;font-family:var(--fsr);font-weight:600;font-size:14.5px;margin:14px 0 8px;padding-bottom:4px;border-bottom:1px solid var(--hl)}
.wk-sh .n,.wk-ssh .n{font-family:var(--fl);color:var(--mk);font-weight:500}
.wk-ssh{display:flex;align-items:baseline;gap:6px;font-family:var(--fsr);font-weight:600;font-size:13px;margin:10px 0 6px}
.wk-lbl{display:flex;align-items:center;gap:8px;margin:16px 0 8px}
.wk-lbl i{flex:1;height:1px;background:var(--hl)}
.wk-on svg{fill:currentColor}
.wk-star{color:var(--mk)}
.wk-ib-on{color:var(--ac)}

/* 프로필 그림: 사진(그림 속 고정 색) · 이름 첫 글자 */
.wk-im{background:linear-gradient(160deg,#6a6c75,#2a2b31);color:#d9d9de;display:grid;place-items:end center;overflow:hidden}
.wk-ini{display:grid;place-items:center;background:var(--sf2);color:var(--ink);font-family:var(--fsr);font-weight:600;box-shadow:inset 0 0 0 1px var(--ln)}

/* 인포박스 — 조용한 잉크: 위아래 머리카락 선 + 두 칸 */
.wk-ib{border-top:1px solid var(--ink);border-bottom:1px solid var(--hl);padding:4px 0;margin:0 0 12px}
.wk-ib .r{display:grid;grid-template-columns:70px 1fr;gap:8px;padding:4px 0;font-size:11.8px;border-bottom:1px solid var(--hl)}
.wk-ib .r:last-child{border-bottom:0}
.wk-ib .r>span:first-child{color:var(--ink2);font-size:11px}

/* 색상 시안지(라벨지 띠) */
.wk-sw{display:flex;align-items:stretch;background:var(--sf);box-shadow:inset 0 0 0 1px var(--hl);border-radius:2px;margin:0 0 8px;min-height:44px;position:relative}
.wk-sw .chp{width:44px;flex:none;position:relative}
.wk-sw .tx{flex:1;min-width:0;padding:6px 10px;display:flex;flex-direction:column;justify-content:center;border-left:1px dashed var(--ln)}
.wk-sw .tx b{font-weight:500;font-size:12px}
.wk-sw .tx span{font-size:10.8px;color:var(--ink2);line-height:1.4}
.wk-sw .rep{position:absolute;right:8px;top:6px;display:flex;align-items:center;gap:4px;font-size:9.5px;color:var(--ink2)}
.wk-sw.sel .chp{outline:2px solid var(--ac);outline-offset:-2px}
.wk-hex{position:absolute;left:30px;top:-30px;z-index:3;background:var(--ink);color:var(--bg);font-family:var(--fl);font-size:11px;padding:3px 9px;border-radius:3px;white-space:nowrap;display:flex;gap:8px;align-items:center}
.wk-hex::after{content:"";position:absolute;left:10px;bottom:-4px;width:8px;height:8px;background:var(--ink);transform:rotate(45deg)}
.wk-hex span{font-family:var(--fs);font-size:10px;opacity:.8}

/* 인용 · 콜아웃 · 스포일러 */
.wk-q{border-left:2px solid var(--ln);padding:2px 0 2px 12px;margin:4px 0 12px}
.wk-q p{font-family:var(--fsr);font-size:13px;line-height:1.65}
.wk-q .src{font-size:10.8px;color:var(--ink2);margin-top:3px}
.wk-co{border-left:2px solid var(--c);padding:7px 10px 8px 10px;margin:0 0 9px;background:color-mix(in srgb,var(--ink) 4%,transparent);border-radius:0 3px 3px 0}
.wk-co .hd{display:flex;align-items:center;gap:6px;font-size:11.5px;font-weight:600}
.wk-co .hd .ci{color:var(--c);display:grid;place-items:center}
.wk-co .hd .k{font-weight:500;font-size:10.5px;color:var(--ink2);margin-left:auto}
.wk-co p{font-size:11.8px;line-height:1.6;margin-top:3px}
.wk-co.fold .hd .k{display:flex;align-items:center;gap:2px}
.wk-fold{display:flex;align-items:center;justify-content:space-between;font-size:11px;color:var(--ink2);margin-top:6px;padding-top:6px;border-top:1px solid var(--hl)}
.wk-tg{width:30px;height:17px;border-radius:9px;background:var(--ln);position:relative;flex:none}
.wk-tg i{position:absolute;left:2px;top:2px;width:13px;height:13px;border-radius:50%;background:var(--bg)}
.wk-tg.on{background:var(--ink)}
.wk-tg.on i{left:15px}
.wk-sp{background:var(--ink);color:transparent;border-radius:2px;padding:0 2px;-webkit-user-select:none;user-select:none}
.wk-spe{outline:1px dashed var(--ink2);outline-offset:1px;background:color-mix(in srgb,var(--ink) 7%,transparent);border-radius:2px}

/* 이미지 블록 · 노드 블록 */
.wk-img{margin:2px 0 12px}
.wk-img .fr{height:118px;border-radius:2px;overflow:hidden}
.wk-img .cp{font-size:10.8px;color:var(--ink2);margin-top:5px;text-align:center}
.wk-nd{position:relative;height:150px;border-radius:4px;background:color-mix(in srgb,var(--ink) 5%,var(--bg));box-shadow:inset 0 0 0 1px var(--hl);overflow:hidden;margin:2px 0 6px}
.wk-nd .n{position:absolute;font-size:10.5px;padding:3px 8px;border-radius:3px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--ln);white-space:nowrap;z-index:2}
.wk-nd .n.me{box-shadow:inset 0 0 0 1px var(--ink);font-weight:600}
.wk-nd .rg{position:absolute;left:8px;top:6px;font-size:9.5px;color:var(--ink2);z-index:2}
.wk-ndf{display:flex;justify-content:space-between;align-items:center;margin:0 0 14px}

/* ── 1. 조용한 잉크 머리 ── */
.wk-ih{display:flex;align-items:flex-end;gap:12px;margin:6px 0 10px}
.wk-ih .h1{font-size:27px;margin-top:3px}
.wk-ih .pr{width:56px;height:56px;border-radius:6px}

/* ── 문서 끝: 각주 · 관계 · 나오는 사건 ── */
.wk-fns{font-size:11.3px;line-height:1.55;color:var(--ink2)}
.wk-fns div{display:flex;gap:6px;margin-bottom:4px}
.wk-fns b{font-family:var(--fl);color:var(--lk);font-weight:500;flex:none}
.wk-yr{font-family:var(--fl);font-size:15px;width:44px;flex:none;color:var(--ink);font-variant-numeric:oldstyle-nums}
.wk-yr.u{font-family:var(--fs);font-size:10.5px;color:var(--ink2)}

/* ── 2. 동화책 · 왕궁 마스트헤드 ── */
.wk-mh{text-align:center;margin:2px 0 12px}
.wk-arch{width:60px;height:74px;margin:0 auto 8px;border-radius:30px 30px 2px 2px;overflow:hidden;box-shadow:0 0 0 1px var(--mk),0 0 0 3px var(--bg),0 0 0 3.6px var(--mk)}
.wk-mh .iss{display:flex;justify-content:space-between;font-size:10.3px;color:var(--ink2);padding:4px 2px;letter-spacing:.04em}
.wk-mh .nm{font-family:var(--fd);font-size:33px;line-height:1.15;padding:4px 0 6px}
.wk-ld .r{display:flex;align-items:baseline;gap:6px;font-size:11.6px;padding:2px 0}
.wk-ld .r>span:first-child{color:var(--ink2);font-size:11px}
.wk-ld .r i{flex:1;border-bottom:1px dotted var(--ln);transform:translateY(-3px)}
.wk-dc{float:left;font-family:var(--fd);font-size:44px;line-height:.9;margin:4px 7px 0 0;color:var(--ink);position:relative}
.wk-dcw{position:relative}
.wk-dcb{position:absolute;left:-3px;top:-1px;width:44px;height:44px;box-shadow:inset 0 0 0 1px var(--mk);pointer-events:none}
body[data-lv="1"] .wk-dc{float:none;font-family:inherit;font-size:inherit;line-height:inherit;margin:0}
.wk-qb{border-left-color:var(--mk)}

/* ── 3. 숯빛 단서판 ── */
.wk-bd{position:absolute;inset:0;overflow:hidden;pointer-events:none}
.wk-bd .rs{position:absolute;right:-90px;top:-40px;color:var(--ink)}
.wk-bh{display:flex;gap:10px;align-items:flex-start;margin:6px 0 14px;position:relative;z-index:1}
.wk-pc{background:#f4f3ef;padding:6px 6px 8px;color:#26262b;width:118px;flex:none;border-radius:2px;box-shadow:0 8px 18px -10px #000}
.wk-pc .cp{font-family:var(--fsr);font-weight:600;font-size:12.5px;text-align:center;margin-top:6px;line-height:1.15;white-space:nowrap}
.wk-note{flex:1;min-width:0;font-size:10.8px;padding:12px 11px 12px;margin-top:6px}
.wk-note .k{font-size:9.5px;letter-spacing:.12em;color:color-mix(in srgb,var(--ppi) 76%,transparent);margin-bottom:4px}
.wk-note .r{display:flex;flex-direction:column;padding:3px 0;border-bottom:1px dashed color-mix(in srgb,var(--ppi) 25%,transparent)}
.wk-note .r:last-child{border-bottom:0}
.wk-note .r span{font-size:9.5px;color:color-mix(in srgb,var(--ppi) 76%,transparent)}
.wk-note .r b{font-weight:500;font-size:11px}

/* ── 4. 황동 진열장 이름판(45° 모서리, 두 겹) ── */
.wk-cab{position:relative;padding:1px;background:var(--mk);clip-path:polygon(10px 0,calc(100% - 10px) 0,100% 10px,100% calc(100% - 10px),calc(100% - 10px) 100%,10px 100%,0 calc(100% - 10px),0 10px);margin:0 0 14px}
.wk-cab>.in{background:var(--sf);clip-path:polygon(9.6px 0,calc(100% - 9.6px) 0,100% 9.6px,100% calc(100% - 9.6px),calc(100% - 9.6px) 100%,9.6px 100%,0 calc(100% - 9.6px),0 9.6px);padding:10px 12px 12px}
.wk-plate{display:flex;align-items:center;gap:10px;padding-bottom:9px;margin-bottom:9px;border-bottom:1px solid var(--hl)}
.wk-plate .pr{width:52px;height:52px;border-radius:50%;flex:none;box-shadow:0 0 0 1px var(--mk),0 0 0 3px var(--sf),0 0 0 3.6px var(--hl)}
.wk-plate .nm{font-family:var(--fd);font-size:22px;line-height:1.15}
.wk-tiles{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.wk-tiles>div{display:flex;gap:7px;align-items:flex-start;padding:7px 8px;box-shadow:inset 0 0 0 1px var(--hl)}
.wk-tiles .ti{color:var(--mk);flex:none;margin-top:1px}
.wk-tiles span{display:block;font-size:9.8px;color:var(--ink2)}
.wk-tiles b{display:block;font-weight:500;font-size:11.3px;line-height:1.35}
.wk-astro{position:absolute;right:-70px;top:-74px;color:var(--mk);opacity:.32;pointer-events:none}

/* ── 5. Unknown Info: 빈 칸이 「미상」으로 남음 ── */
.wk-uk{margin:0 0 12px}
.wk-uk .r{display:grid;grid-template-columns:70px 1fr;gap:8px;align-items:center;padding:5px 0;border-bottom:1px solid var(--hl);font-size:11.8px}
.wk-uk .r>span:first-child{color:var(--ink2);font-size:11px}
.wk-unk{display:inline-flex;align-items:center;gap:6px;height:22px;padding:0 9px 0 4px;border:1px dashed var(--ln);border-radius:3px;color:var(--mt);font-size:11px;justify-self:start}
.wk-unk i{font-style:normal;font-family:var(--fl);width:14px;height:14px;border-radius:50%;display:grid;place-items:center;background:color-mix(in srgb,var(--ink) 9%,transparent);color:var(--ink);font-size:11px;font-weight:600}
.wk-spot{position:absolute;left:50%;top:40px;width:260px;height:260px;transform:translateX(-50%);border-radius:50%;
 background:radial-gradient(closest-side,color-mix(in srgb,var(--ink) 7%,transparent),transparent);pointer-events:none}

/* ── 편집: 글쇠판 · 막대 · 추천 ── */
.wk-ed{position:absolute;left:0;right:0;bottom:0;z-index:6;background:var(--bg)}
.wk-sg{border-top:1px solid var(--hl);background:var(--sf)}
.wk-sg .s{display:flex;align-items:center;gap:9px;height:34px;padding:0 14px;font-size:12px;border-bottom:1px solid var(--hl)}
.wk-sg .s:last-child{border-bottom:0}
.wk-sg .s .k{margin-left:auto;font-size:10.5px;color:var(--ink2)}
.wk-sg .s .ii{color:var(--ink2);display:grid;place-items:center}
.wk-sg .s.mk{color:var(--ink)}
.wk-sg .s.mk .ii{color:var(--ac)}
.wk-tb{display:flex;height:46px;border-top:1px solid var(--hl);background:var(--bg)}
.wk-tb>span{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;font-size:9.5px;color:var(--ink2)}
.wk-tb>span svg{color:var(--ink)}
.wk-tb>span.on,.wk-tb>span.on svg{color:var(--ac)}
.wk-tb .fnk{font-family:var(--fl);font-size:13px;line-height:18px;color:var(--ink)}
.wk-tb>span.on .fnk{color:var(--ac)}
.wk-kb{background:var(--sf2);padding:7px 3px 12px;display:flex;flex-direction:column;gap:7px}
.wk-kr{display:flex;gap:4px;justify-content:center}
.wk-kk{flex:0 0 24px;height:33px;border-radius:5px;background:var(--sf);display:grid;place-items:center;font-size:13px;color:var(--ink);box-shadow:0 1px 0 color-mix(in srgb,var(--ink) 22%,transparent)}
.wk-kk.w{flex-basis:38px;font-size:11px;color:var(--ink2)}
.wk-kk.sp{flex-basis:128px}
.wk-cur{display:inline-block;width:1.5px;height:15px;background:var(--ac);vertical-align:-3px;margin-left:1px}
.wk-typ{background:color-mix(in srgb,var(--ac) 12%,transparent);border-radius:2px;padding:0 1px}
.wk-chips{display:flex;gap:6px;margin:2px 0 6px}
.wk-fnf{display:flex;align-items:center;gap:8px;height:42px;padding:0 6px 0 14px;border-top:1px solid var(--hl);background:var(--sf);font-size:12px}
.wk-fnf b{font-family:var(--fl);color:var(--ac);font-weight:500;flex:none}
.wk-fnf .f{flex:1;min-width:0;white-space:nowrap;overflow:hidden}
.wk-fnf .ok{width:32px;height:32px;border-radius:50%;background:var(--pr);color:var(--onpr);display:grid;place-items:center;flex:none}
.wk-new{color:var(--ac);font-family:var(--fl);font-size:10px;vertical-align:super;line-height:0;box-shadow:0 0 0 1px var(--ac);border-radius:2px;padding:0 1px}

/* ── 사건 연표 ── */
.wk-tl{position:relative;padding:4px 0 80px}
.wk-tl .stem{position:absolute;left:58px;top:12px;bottom:0;width:1px;background:var(--ln)}
.wk-yg{display:flex;gap:0;position:relative;margin-bottom:12px}
.wk-yg .y{width:44px;flex:none;text-align:right;padding-right:0;font-family:var(--fl);font-size:20px;line-height:1.1;font-variant-numeric:oldstyle-nums}
.wk-yg .y small{display:block;font-family:var(--fs);font-size:9.5px;color:var(--ink2);margin-top:2px}
.wk-yg .ev{flex:1;min-width:0;padding-left:32px;display:flex;flex-direction:column;gap:7px}
.wk-evc{position:relative;font-size:11px;padding:7px 10px 8px}
.wk-evc b{display:block;font-family:var(--fsr);font-weight:600;font-size:12.3px}
.wk-evc .m{font-size:10px;color:color-mix(in srgb,var(--ppi) 76%,transparent)}
.wk-evw{position:relative}
.wk-evw .kn{position:absolute;left:-22.5px;top:11px;width:9px;height:9px;border-radius:50%;background:var(--bg);box-shadow:0 0 0 1px var(--ink2);z-index:1}
.wk-evw .kn.f{background:var(--ink2)}
.wk-evw .lnk{position:absolute;left:-14px;top:15px;width:14px;border-top:1px dashed var(--ink2)}
.wk-unk-g{margin-top:6px}
.wk-unk-g .y{font-family:var(--fs);font-size:11px;color:var(--ink2);line-height:1.3;padding-top:4px}
.wk-q2{width:9px;height:9px;transform:rotate(45deg);background:color-mix(in srgb,var(--ink) 25%,var(--bg))}
/* 천문 시계 눈금 줄기 */
.wk-rl{position:absolute;left:52px;top:6px;bottom:0;width:20px}
.wk-tick{position:absolute;left:0;height:0;border-top:1px solid var(--ink2)}
.wk-tick.big{width:20px;border-top-color:var(--ink)}
.wk-tick.mid{width:12px}
.wk-tick.sm{width:7px;opacity:.7}
.wk-bg{position:relative;padding:4px 0 90px}
.wk-row{position:relative;display:flex;align-items:flex-start;margin-bottom:8px}
.wk-row .y{width:46px;flex:none;text-align:right;font-family:var(--fd);font-size:19px;line-height:1}
.wk-row .y small{display:block;font-family:var(--fs);font-size:9.5px;color:var(--ink2);margin-top:3px}
.wk-row .e{flex:1;min-width:0;margin-left:34px}
.wk-row .e .it{padding:5px 0 7px;border-bottom:1px solid var(--hl)}
.wk-row .e .it:last-child{border-bottom:0}
.wk-row .e b{display:block;font-weight:500;font-size:12.4px}
.wk-row .e span{display:block;font-size:10.6px;color:var(--ink2)}
.wk-row .e .it.on b{color:var(--ink)}
.wk-row .e .it.on{box-shadow:inset 2px 0 0 var(--ac);padding-left:8px}
.wk-sub{padding-left:12px!important;position:relative}
.wk-sub::before{content:"";position:absolute;left:2px;top:4px;width:6px;height:10px;border-left:1px solid var(--ln);border-bottom:1px solid var(--ln)}
.wk-arc{position:absolute;right:-112px;top:-104px;color:var(--mk);opacity:.3;pointer-events:none}
/* 조용한 목록형 */
.wk-yh{display:flex;align-items:baseline;gap:8px;margin:12px 0 2px;padding-bottom:3px;border-bottom:1px solid var(--ink)}
.wk-yh .y{font-family:var(--fl);font-size:19px;font-variant-numeric:oldstyle-nums}
.wk-yh .c{font-size:10.5px;color:var(--ink2);margin-left:auto}

/* ── 넓은 화면: 연표 + 사건 문서 ── */
.wk-w{display:flex;height:100%}
.wk-wl{width:232px;flex:none;border-right:1px solid var(--hl);display:flex;flex-direction:column;position:relative}
.wk-wr{flex:1;min-width:0;display:flex;flex-direction:column}
.wk-wr .body{padding:0 26px}
.wk-tpl{display:grid;grid-template-columns:72px 1fr;gap:0 10px;font-size:11.6px;border-top:1px solid var(--ink);border-bottom:1px solid var(--hl);padding:4px 0;margin:4px 0 12px}
.wk-tpl>span{padding:4px 0;border-bottom:1px solid var(--hl)}
.wk-tpl>span:nth-last-child(-n+2){border-bottom:0}
.wk-tpl>span:nth-child(odd){color:var(--ink2);font-size:11px}
.wk-when{display:flex;gap:14px;align-items:baseline;margin:2px 0 10px;font-size:11.5px;color:var(--ink2)}
.wk-when b{font-family:var(--fl);font-size:17px;color:var(--ink);font-weight:500;font-variant-numeric:oldstyle-nums}
.wk-crumb{font-size:10.5px;color:var(--ink2);display:flex;align-items:center;gap:3px}
.wk-cols{display:grid;grid-template-columns:1fr 1fr;gap:0 22px}
"""

# ───────── 예시 데이터 ─────────
ED_P1 = ('에드먼드 그레이는 서른 해 넘게 <span class="wk-a">왕궁 연회장</span>의 은 식기를 맡아 온 집사다.'
         '<sup class="wk-fn">[1]</sup> 연회 다음 날 아침, 식기장을 마지막으로 잠근 사람으로 이름이 오른다.')
ED_INFO = [("직위", "왕궁 집사"), ("나이", "쉰여덟"), ("소속", "알비온 왕국 › 왕궁 시종부"), ("처음 나옴", "제1장 · 연회")]


def top_doc(locked=True, title="", fav=True):
    lk = (f'<span class="ib" aria-label="잠금">{ic("lock", 19)}</span>' if locked
          else f'<span class="ib wk-ib-on" aria-label="잠금 풀림">{ic("unlock", 19)}</span>')
    st = (f'<span class="ib wk-star" aria-label="즐겨찾기">{ic("star", 18)}</span>' if fav else
          '<span class="ib" aria-label="즐겨찾기"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
          'stroke-width="1.5" stroke-linejoin="round" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/></svg></span>')
    return f'<div class="top"><span class="ib">{ic("back")}</span><span class="t">{title}</span>{lk}{st}</div>'


def photo(w, h, cls="", icon=None, style=""):
    s = icon or int(min(w, h) * 0.78)
    return f'<div class="wk-im {cls}" style="width:{w}px;height:{h}px;{style}">{ic("person", s, 1.1)}</div>'


def sh(no, t):
    return f'<div class="wk-sh"><span class="n">{no}</span>{t}</div>'


def ssh(no, t):
    return f'<div class="wk-ssh"><span class="n">{no}</span>{t}</div>'


def lbl(t):
    return f'<div class="wk-lbl"><span class="capk">{t}</span><i></i></div>'


def callout(kind, title, text="", fold=False):
    col = {"메모": "var(--lk)", "주의": "var(--cr)", "미정": "var(--sb)"}[kind]
    icon = CO_ICON[kind]
    k = (f'<span class="k">펼치기 {ic("chev", 12)}</span>' if fold else f'<span class="k">{kind}</span>')
    body = "" if fold else f"<p>{text}</p>"
    return (f'<div class="wk-co{" fold" if fold else ""}" style="--c:{col}"><div class="hd"><span class="ci">{icon}</span>'
            f'{title}{k}</div>{body}</div>')


def swatch(color, name, memo, rep=False, sel=False, hexv=None):
    r = f'<span class="rep"><span class="badge-dia"></span>대표색</span>' if rep else ""
    hx = (f'<div class="wk-hex">{hexv}</div>' if hexv else "")
    return (f'<div class="wk-sw{" sel" if sel else ""}"><div class="chp" style="background:{color}">{hx}</div>'
            f'<div class="tx"><b>{name}</b><span>{memo}</span></div>{r}</div>')


def cabinet_img(h=118):
    """이미지 블록 속 그림 — 식기장(그림 속이라 고정 색)."""
    return (f'<div class="fr" style="height:{h}px;background:linear-gradient(170deg,#55575f,#22232a)">'
            f'<svg width="100%" height="100%" viewBox="0 0 268 {h}" preserveAspectRatio="xMidYMid slice" fill="none" stroke="#cfd0d6" stroke-width="1" aria-hidden="true">'
            '<path d="M84 16h100v92H84z" opacity=".85"/><path d="M134 16v92M84 50h100M84 82h100" opacity=".6"/>'
            '<path d="M96 40c4-8 12-8 16 0M150 40c4-8 12-8 16 0M100 72h14M152 72h14" opacity=".7"/>'
            '<rect x="128" y="56" width="12" height="14" rx="2" opacity=".9"/><path d="M131 56v-3a3 3 0 0 1 6 0v3"/>'
            '<path d="M0 108h268" opacity=".35"/><path d="M30 108V40M238 108V40" opacity=".22"/></svg></div>')


def node_block(h=150, ink="var(--ink2)"):
    return (f'<div class="wk-nd" style="height:{h}px"><span class="rg">이 문서 둘레</span>'
            + links(268, h, [(134, 78, 52, 40), (134, 78, 214, 44), (134, 78, 70, 124), (134, 78, 206, 120)], col=ink, r=2.2)
            + '<span class="n me" style="left:96px;top:66px">에드먼드 그레이</span>'
              '<span class="n" style="left:28px;top:30px">리안</span>'
              '<span class="n" style="left:178px;top:32px">마거릿</span>'
              '<span class="n" style="left:28px;top:114px">은 식기 도난</span>'
              '<span class="n" style="left:170px;top:110px">동쪽 회랑</span></div>')


CO_ICON = {
    "메모": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h10l4 4v12H5z"/><path d="M8 12h8M8 16h5"/></svg>',
    "주의": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.5L21 19.5H3z"/><path d="M12 10v4.5M12 17.2v.3"/></svg>',
    "미정": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.6a2.5 2.5 0 1 1 3.4 2.3c-.7.3-1 .8-1 1.5v.6M12 16.8v.3"/></svg>',
}


# ───────── 1. 위키 문서(인물) ─────────
def doc_ink():
    info = "".join(f'<div class="r"><span>{k}</span><span>{v}</span></div>' for k, v in ED_INFO)
    body = f"""
{top_doc()}
<div class="body wk-doc">
  <div class="wk-ih">
    <div class="f1"><div class="capk">인물 · 왕궁 시종부</div><div class="h1">에드먼드 그레이</div></div>
    {photo(56, 56, "pr")}
  </div>
  <div class="hair" style="margin-bottom:12px"></div>
  <div class="wk-ib">{info}</div>
  <p class="wk-p">{ED_P1}</p>
  {sh("1.", "개요")}
  <p class="wk-p">말수가 적고 열쇠 꾸러미를 늘 허리에 찬다. 식기 하나하나의 무게를 외우고 있다는 소문이 있다.</p>
  {sh("2.", "행적")}
  {ssh("2.1", "연회의 밤")}
  <p class="wk-p">연회가 끝난 뒤 혼자 남아 은 식기를 셌다. <span class="wk-a">동쪽 회랑</span>으로 난 문은 그가 잠갔다고 말한다.</p>
</div>"""
    return phone(body, "ink", False, label="위키 문서 · 조용한 잉크 · 지금과 가장 가깝게",
                 sub="머리만 작은 한글 라벨 + 큰 제목 + 머리카락 괘선 하나(바이오쇼크 16.2 위키 「조용하게」). 인포박스는 위 먹선 · 아래 머리카락 선 두 칸. 본문 · 인포박스 장식 0.")


def doc_ink_end():
    body = f"""
{top_doc(title="에드먼드 그레이")}
<div class="body wk-doc">
  <p class="wk-p">그날 밤 동쪽 회랑의 열쇠는 그의 허리춤에 있었다.<sup class="wk-fn">[2]</sup> 그러나 식기장 자물쇠에는 긁힌 자국이 없었다.</p>
  {lbl("각주")}
  <div class="wk-fns">
    <div><b>[1]</b><span>제1장 「연회」에서 처음 나온다.</span></div>
    <div><b>[2]</b><span>리안의 수첩, 3월 15일 기록.</span></div>
  </div>
  {lbl("관계")}
  <div class="list">
    <div class="row"><span class="av">리</span><div class="rt"><b>리안</b><span>그를 조사하는 탐정</span></div><span class="dim">{ic("chevr", 16)}</span></div>
    <div class="row"><span class="av">마</span><div class="rt"><b>마거릿</b><span>같은 시종부의 시녀장</span></div><span class="dim">{ic("chevr", 16)}</span></div>
    <div class="row"><span class="av sq">{ic("shield", 16)}</span><div class="rt"><b>왕립 감찰원</b><span>도난 사건을 맡은 곳</span></div><span class="dim">{ic("chevr", 16)}</span></div>
  </div>
  {lbl("이 문서가 나오는 사건")}
  <div class="list">
    <div class="row"><span class="wk-yr">1872<small style="font-size:10px">경</small></span><div class="rt"><b>왕궁에 들어옴</b><span>왕궁 시종부</span></div></div>
    <div class="row"><span class="wk-yr">1887</span><div class="rt"><b>은 식기 도난</b><span>은빛 궁전 사건 › 연회의 밤</span></div></div>
    <div class="row"><span class="wk-yr u">때 모름</span><div class="rt"><b>시종부 장부 분실</b><span>세인트 클레어 거리</span></div></div>
  </div>
</div>"""
    return phone(body, "ink", True, label="위키 문서 끝 · 조용한 잉크 · 각주 · 관계 · 나오는 사건",
                 sub="문서 맨 아래. 각주 번호는 남보라(이어짐), 관계는 상태 없이 한 줄 설명만. 「이 문서가 나오는 사건」은 저장하지 않고 사건 문서에서 모아 때 순서로 보인다.")


def doc_book():
    info = "".join(f'<div class="r"><span>{k}</span><i></i><span>{v}</span></div>' for k, v in ED_INFO)
    body = f"""
{top_doc()}
<div class="body wk-doc">
  <div class="wk-mh">
    <div class="wk-arch">{photo(60, 74)}</div>
    {rule("double")}
    <div class="iss"><span>인물</span><span>알비온 왕국 › 왕궁 시종부</span></div>
    <div class="hair"></div>
    <div class="nm">에드먼드 그레이</div>
    {rule("center", cls="o2")}
    <div class="o2v" style="height:0"></div>
  </div>
  <div class="wk-ld" style="margin:0 0 12px">{info}</div>
  <p class="wk-p wk-dcw"><span class="wk-dc">에<span class="wk-dcb o2"></span></span>드먼드 그레이는 서른 해 넘게 <span class="wk-a">왕궁 연회장</span>의 은 식기를 맡아 온 집사다.<sup class="wk-fn">[1]</sup> 연회 다음 날 아침, 식기장을 마지막으로 잠근 사람으로 이름이 오른다.</p>
  <div class="wk-q wk-qb"><p>자물쇠는 처음부터 잠겨 있었습니다.</p><div class="src">에드먼드, 제2장 「연회 다음 날」</div></div>
  {sh("1.", "개요")}
  <p class="wk-p">말수가 적고 열쇠 꾸러미를 늘 허리에 찬다.</p>
</div>"""
    return phone(body, "book", False, label="위키 문서 · 동화책 · 왕궁 · 신문 마스트헤드",
                 sub="아치 액자 프로필(금 머리카락 선 두 겹) → 굵고 가는 겹괘 → 발행 정보 줄 자리에 실제 데이터(분류 · 소속)만 → 제목체 큰 이름. 첫 글자 장식은 첫 문단 하나, 조용히에서는 보통 글자로 돌아간다. 인포박스는 점선 지시선.")


def doc_board():
    info = "".join(f'<div class="r"><span>{k}</span><b>{v}</b></div>' for k, v in ED_INFO[:3])
    body = f"""
<div class="wk-bd o2"><div class="rs">{use('sy-rose', 300, 300, style='opacity:.1')}</div></div>
{top_doc()}
<div class="body wk-doc">
  <div class="wk-bh">
    <div class="wk-pc tilt1">{photo(106, 104)}<div class="cp">에드먼드 그레이</div></div>
    <div class="card torn tilt2 wk-note"><div class="k">인물</div>{info}</div>
  </div>
  <p class="wk-p">{ED_P1}</p>
  {sh("3.", "얽힌 사람들")}
  {node_block(150)}
  <div class="wk-ndf"><span class="dim" style="font-size:10.5px">읽기 전용 창</span><span class="btn sm chfo" style="padding:0 16px">노드 화면에서 열기</span></div>
</div>"""
    return phone(body, "board", True, label="위키 문서 · 숯빛 단서판 · 머리가 사진 카드",
                 sub="머리 = 흰 테 사진 카드(이름 = 명조 캡션), 인포박스 = 찢긴 종이 쪽지(글자는 종이 위 글자 색으로). 노드 블록은 끝에 원 달린 점선 그대로 + 끝이 깎인 「노드 화면에서 열기」. 장미창 원은 장식(o2).")


def doc_brass():
    tiles = [("나이", "쉰여덟"), ("직위", "왕궁 집사"), ("소속", "왕궁 시종부"), ("처음 나옴", "제1장 · 연회")]
    tl = "".join(f'<div><div><span>{k}</span><b>{v}</b></div></div>' for k, v in tiles)
    body = f"""
{top_doc()}
<div class="body wk-doc">
  <div class="wk-astro o2">{astrolabe(220, hand=False)}</div>
  <div class="capk" style="margin:4px 0 8px;position:relative">인물 · 알비온 왕국</div>
  <div class="wk-cab"><div class="in">
    <div class="wk-plate">{photo(52, 52, "pr")}<div class="f1"><div class="nm">에드먼드 그레이</div><div class="dim" style="font-size:10.5px;margin-top:2px">왕궁 시종부 집사</div></div></div>
    <div class="wk-tiles">{tl}</div>
  </div></div>
  <div class="wk-img">{cabinet_img(112)}<div class="cp">동쪽 회랑 식기장, 연회 다음 날 아침</div></div>
  {callout("주의", "장과 맞지 않음", "제3장에서는 열쇠가 둘이라고 적었다. 하나로 맞출 것.")}
</div>"""
    return phone(body, "brass", False, label="위키 문서 · 황동 진열장 · 인포박스가 이름판",
                 sub="메인 메뉴의 진열장 막대를 인포박스로: 45° 깎은 모서리 금 테(두 겹 클립), 안은 진열장 두 줄 칸(이름 · 값만, 칸마다 아이콘은 앱 데이터에 없어 뺐다). 천문 시계 문자판은 머리 뒤 32%의 장식(o2). 이미지 블록 · 주의 콜아웃 견본.")


def doc_unknown():
    rows = [("직위", "시녀장"), ("나이", None), ("출신", None), ("소속", "알비온 왕국 › 왕궁 시종부"), ("처음 나옴", "제2장 · 연회 다음 날")]
    unk = '<span class="wk-unk"><i>?</i>미상</span>'
    rr = "".join(f'<div class="r"><span>{k}</span>{(f"<span>{v}</span>" if v else unk)}</div>' for k, v in rows)
    body = f"""
<div class="wk-spot o2"></div>
{top_doc(fav=False)}
<div class="body wk-doc">
  <div class="wk-ih">
    <div class="f1"><div class="capk">인물 · 왕궁 시종부</div><div class="h1">마거릿</div></div>
    <div class="wk-ini pr" style="font-size:22px;border-radius:50%">마</div>
  </div>
  <div class="hair" style="margin-bottom:6px"></div>
  <div class="wk-uk">{rr}</div>
  <p class="wk-p">연회 날 밤 시녀들을 지휘했다. <span class="wk-a">에드먼드 그레이</span>와는 같은 해에 왕궁에 들어왔다.</p>
  {callout("미정", "나이를 정하지 않음", "에드먼드보다 위인지 아래인지 아직 모른다.")}
  {sh("1.", "개요")}
  <p class="wk-p">아직 적지 않았다.</p>
</div>"""
    return phone(body, "vault", True, label="위키 문서 · 실버 팰리스 「Unknown Info」 · 빈 칸이 「미상」",
                 sub="인포박스에 이름만 있고 값이 빈 칸을 지우지 않고 점선 「? 미상」으로 남긴다(기능 추가 없이 빈 값 표시만, 채우는 움직임 없음). 사진이 없으니 이름 첫 글자. 기억 금고의 스포트라이트는 장식(o2).")


# ───────── 2. 편집 상태 ─────────
def keyboard():
    r1 = "ㅂㅈㄷㄱㅅㅛㅕㅑㅐㅔ"
    r2 = "ㅁㄴㅇㄹㅎㅗㅓㅏㅣ"
    r3 = "ㅋㅌㅊㅍㅠㅜㅡ"
    k = lambda s: "".join(f'<span class="wk-kk">{c}</span>' for c in s)
    return (f'<div class="wk-kb" aria-hidden="true"><div class="wk-kr">{k(r1)}</div><div class="wk-kr">{k(r2)}</div>'
            f'<div class="wk-kr"><span class="wk-kk w">⇧</span>{k(r3)}<span class="wk-kk w">⌫</span></div>'
            f'<div class="wk-kr"><span class="wk-kk w">?123</span><span class="wk-kk">,</span><span class="wk-kk sp"></span>'
            f'<span class="wk-kk">.</span><span class="wk-kk w">↵</span></div></div>')


def toolbar(on=""):
    link = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>'
    items = [("블록", ic("grid", 18, 1.5)), ("링크", link), ("각주", '<span class="fnk">[n]</span>'),
             ("바꾸기", ic("type", 18, 1.5)), ("내리기", ic("chev", 18, 1.6))]
    return '<div class="wk-tb">' + "".join(
        f'<span class="{"on" if n == on else ""}">{i}{n}</span>' for n, i in items) + "</div>"


def edit_link():
    body = f"""
{top_doc(locked=False)}
<div class="body wk-doc">
  <div class="wk-chips"><span class="chip">{ic("person", 13)}머리 · 인포박스</span></div>
  <div class="wk-ih" style="margin-top:0">
    <div class="f1"><div class="capk">인물 · 왕궁 시종부</div><div class="h1">에드먼드 그레이</div></div>
    {photo(56, 56, "pr")}
  </div>
  <div class="hair" style="margin-bottom:10px"></div>
  <p class="wk-p">연회가 끝난 뒤 혼자 남아 은 식기를 셌다. 그는 <span class="wk-typ">[[동쪽</span><span class="wk-cur"></span></p>
</div>
<div class="wk-ed">
  <div class="wk-sg">
    <div class="s"><span class="ii">{ic("place", 16)}</span>동쪽 회랑<span class="k">장소</span></div>
    <div class="s"><span class="ii">{ic("place", 16)}</span>동쪽 탑<span class="k">장소</span></div>
    <div class="s"><span class="ii">{ic("event", 16)}</span>동쪽 회랑 봉쇄<span class="k">사건</span></div>
    <div class="s mk"><span class="ii">{ic("plus", 16)}</span>「동쪽」 새 문서로 만들기</div>
  </div>
  {toolbar()}
  {keyboard()}
</div>"""
    return phone(body, "ink", False, label="편집 · 조용한 잉크 · [[ 추천 3줄 + 새 문서",
                 sub="자물쇠가 풀리면(보라 = 지금 · 내 동작) 누른 자리에 바로 커서. 머리는 읽는 모양 그대로, 고칠 때는 「머리 · 인포박스」 칩. 글쇠판 위 막대 다섯 칸, [[ 추천은 고정 높이 3줄 + 아래 「「동쪽」 새 문서로 만들기」 한 줄.")


def edit_footnote():
    body = f"""
{top_doc(locked=False)}
<div class="body wk-doc">
  <div class="wk-chips"><span class="chip">{ic("person", 13)}머리 · 인포박스</span></div>
  <div class="wk-mh" style="margin-bottom:8px">
    <div class="wk-arch">{photo(60, 74)}</div>
    {rule("double")}
    <div class="iss"><span>인물</span><span>알비온 왕국 › 왕궁 시종부</span></div>
    <div class="nm" style="font-size:28px;padding:2px 0 4px">에드먼드 그레이</div>
    <div class="hair"></div>
  </div>
  <p class="wk-p">그날 밤 동쪽 회랑의 열쇠는 그의 허리춤에 있었다.<sup class="wk-fn">[2]</sup> 장부에는 아홉 시에 문을 잠갔다고 적혀 있다.<span class="wk-new">[3]</span><span class="wk-cur"></span></p>
</div>
<div class="wk-ed">
  <div class="wk-fnf"><b>[3]</b><span class="f">시종부 장부, 1887년 3월 14일<span class="wk-cur"></span></span><span class="ok">{ic("check", 16)}</span></div>
  {toolbar("각주")}
  {keyboard()}
</div>"""
    return phone(body, "book", False, label="편집 · 동화책 · 왕궁 · 각주 한 줄 칸",
                 sub="막대의 「각주」를 누르면 커서 자리에 [3]이 들어가고 막대 위 한 줄 칸에 내용을 적는다. 마스트헤드(아치 프로필 · 겹괘 · 이름)는 읽는 모양 그대로, 장식 금 메달만 뺐다. 인포박스는 그 아래로 스크롤되어 있다.")


# ───────── 3. 사건 연표 = 사건 분류 페이지 ─────────
def tl_top(dark_title="사건"):
    return (f'<div class="top"><span class="ib">{ic("back")}</span><span class="t fd">{dark_title}</span>'
            f'<span class="ib">{ic("search")}</span></div>')


def timeline_board():
    def ev(t, m, filled=False):
        return (f'<div class="wk-evw"><span class="kn{" f" if filled else ""}"></span><span class="lnk"></span>'
                f'<div class="card torn wk-evc"><b>{t}</b><span class="m">{m}</span></div></div>')
    groups = [
        ("1872", "경", [ev("에드먼드, 왕궁에 들어옴", "왕궁 시종부")]),
        ("1887", "", [ev("연회의 밤", "은빛 궁전 사건 · 왕궁 연회장"),
                      ev("은 식기 도난", "은빛 궁전 사건 › 연회의 밤"),
                      ev("동쪽 회랑 봉쇄", "은빛 궁전 사건 · 왕립 감찰원")]),
        ("1888", "", [ev("세인트 클레어 거리 화재", "세인트 클레어 거리")]),
    ]
    g = "".join(f'<div class="wk-yg"><div class="y">{y}{f"<small>{s}</small>" if s else ""}</div><div class="ev">{e}</div></div>'
                for y, s, (e) in [(y, s, "".join(es)) for y, s, es in groups])
    unk = (f'<div class="wk-yg wk-unk-g"><div class="y">때 모름</div><div class="ev">'
           f'{ev("시종부 장부 분실", "왕궁 시종부")}{ev("실버리움 첫 발견", "용어 · 실버리움")}</div></div>')
    body = f"""
<div class="wk-bd o2"><div class="rs" style="right:-120px;top:120px">{use('sy-rose', 320, 320, style='opacity:.09')}</div></div>
{tl_top()}
<div class="body"><div class="wk-tl"><span class="stem"></span>{g}{unk}</div></div>
<span class="fab">{ic("plus", 22)}</span>"""
    return phone(body, "board", True, tag="(규칙 예외) 목록 행마다 종이 쪽지 — 본문 영역 장식", label="사건 연표 · 숯빛 단서판 · 세로 줄기 + 점 마디",
                 sub="단서판의 왼→오 나무 흐름도를 세로로: 줄기 하나, 사건마다 점 마디 + 끝에 원 달린 점선 가지 + 찢긴 종이 쪽지(마디는 모두 같은 모양, 속한 사건은 메타 줄로만). 연도는 옛 숫자, 「때 모름」은 맨 아래.")


def timeline_brass():
    # 눈금: 위치(px)와 종류. 해마다 큰 눈금, 사이는 작은 눈금(버니어 비 1 : 0.6 : 0.35)
    ticks = []
    for y0 in (14, 104, 306):
        ticks.append((y0, "big"))
    for a, b in ((14, 104), (104, 306)):
        n = 8
        for i in range(1, n):
            ticks.append((a + (b - a) * i / n, "mid" if i == n // 2 else "sm"))
    tk = "".join(f'<i class="wk-tick {k}" style="top:{y:.0f}px"></i>' for y, k in ticks)
    body = f"""
{tl_top()}
<div class="body">
  <div class="wk-arc o2">{astrolabe(200, hand=False)}</div>
  <div class="wk-bg">
    <div class="wk-rl" aria-hidden="true">{tk}</div>
    <div class="wk-row" style="margin-top:4px"><div class="y">1872<small>경</small></div><div class="e" style="min-height:82px"><div class="it"><b>에드먼드, 왕궁에 들어옴</b><span>왕궁 시종부</span></div></div></div>
    <div class="wk-row"><div class="y">1887</div><div class="e">
      <div class="it"><b>은빛 궁전 사건</b><span>왕궁 · 왕립 감찰원</span></div>
      <div class="it wk-sub"><b>연회의 밤</b><span>3월 14일 밤</span></div>
      <div class="it wk-sub"><b>은 식기 도난</b><span>연회 다음 날 아침</span></div>
      <div class="it wk-sub"><b>동쪽 회랑 봉쇄</b><span>3월 15일</span></div>
    </div></div>
    <div class="wk-row" style="margin-top:2px"><div class="y">1888</div><div class="e"><div class="it"><b>세인트 클레어 거리 화재</b><span>세인트 클레어 거리</span></div></div></div>
    <div class="wk-row" style="margin-top:10px"><div class="y" style="font-family:var(--fs);font-size:11px;color:var(--ink2)">때 모름</div><div class="e"><div class="it"><b>시종부 장부 분실</b><span>왕궁 시종부</span></div></div></div>
  </div>
</div>
<span class="fab">{ic("plus", 22)}</span>"""
    return phone(body, "brass", False, label="사건 연표 · 황동 진열장 · 천문 시계 눈금 줄기",
                 sub="문자판 눈금을 세로 자로 펼침: 해마다 큰 눈금, 사이는 중간 · 작은 눈금(1 : 0.6 : 0.35). 눈금은 위치만 알리는 장식선이라 끌거나 돌리는 손잡이처럼 보이지 않게 단추 · 그림자 없음. 연도는 제목체 큰 숫자, 속한 사건은 ㄴ자로 한 단 들여 씀.")


def timeline_quiet():
    def it(t, m, ic_="event"):
        return f'<div class="row"><span class="ri">{ic(ic_, 17)}</span><div class="rt"><b>{t}</b><span>{m}</span></div></div>'
    body = f"""
{tl_top()}
<div class="body">
  <div class="wk-yh"><span class="y">1872</span><span class="dim" style="font-size:10.5px">경</span><span class="c">1</span></div>
  <div class="list">{it("에드먼드, 왕궁에 들어옴", "왕궁 시종부")}</div>
  <div class="wk-yh"><span class="y">1887</span><span class="c">3</span></div>
  <div class="list">{it("연회의 밤", "은빛 궁전 사건 · 3월 14일 밤")}{it("은 식기 도난", "은빛 궁전 사건 › 연회의 밤")}{it("동쪽 회랑 봉쇄", "은빛 궁전 사건 · 3월 15일")}</div>
  <div class="wk-yh"><span class="y">1888</span><span class="c">1</span></div>
  <div class="list">{it("세인트 클레어 거리 화재", "세인트 클레어 거리")}</div>
  <div class="wk-yh"><span class="y" style="font-family:var(--fs);font-size:12.5px;font-weight:500">때 모름</span><span class="c">2</span></div>
  <div class="list">{it("시종부 장부 분실", "왕궁 시종부")}{it("실버리움 첫 발견", "용어 · 실버리움")}</div>
</div>
<span class="fab">{ic("plus", 22)}</span>"""
    return phone(body, "ink", True, label="사건 연표 · 조용한 잉크 · 연도 머리 + 목록",
                 sub="장식 0. 분류 페이지의 목록 행 그대로, 연도만 먹선 위 옛 숫자 머리로 묶는다(오른쪽 숫자 = 그해 사건 수, 실제 데이터). 같은 해 안 순서는 행을 꾹 눌러 끌어 바꾼다.")


def timeline_wide():
    def it(t, m, on=False, sub=False):
        c = " on" if on else ""
        s = " wk-sub" if sub else ""
        return f'<div class="it{c}{s}"><b>{t}</b><span>{m}</span></div>'
    left = f"""
<div class="top"><span class="ib">{ic("back")}</span><span class="t fd">사건</span><span class="ib">{ic("search")}</span></div>
<div class="body" style="padding:0 14px 0 6px">
  <div class="wk-bg" style="padding-bottom:20px">
    <div class="wk-row"><div class="y" style="font-family:var(--fl);font-size:17px">1872<small>경</small></div><div class="e" style="margin-left:14px">{it("에드먼드, 왕궁에 들어옴", "왕궁 시종부")}</div></div>
    <div class="wk-row"><div class="y" style="font-family:var(--fl);font-size:17px">1887</div><div class="e" style="margin-left:14px">
      {it("은빛 궁전 사건", "왕궁 · 왕립 감찰원")}{it("연회의 밤", "3월 14일 밤", sub=True)}{it("은 식기 도난", "연회 다음 날 아침", on=True, sub=True)}{it("동쪽 회랑 봉쇄", "3월 15일", sub=True)}</div></div>
    <div class="wk-row"><div class="y" style="font-family:var(--fl);font-size:17px">1888</div><div class="e" style="margin-left:14px">{it("세인트 클레어 거리 화재", "세인트 클레어 거리")}</div></div>
    <div class="wk-row"><div class="y" style="font-family:var(--fs);font-size:10.5px;color:var(--ink2)">때 모름</div><div class="e" style="margin-left:14px">{it("시종부 장부 분실", "왕궁 시종부")}</div></div>
  </div>
</div>
<span class="fab" style="width:44px;height:44px;border-radius:14px;right:14px;bottom:14px">{ic("plus", 20)}</span>"""
    right = f"""
<div class="top" style="padding-left:20px"><span class="wk-crumb">은빛 궁전 사건 {ic("chevr", 12)} 연회의 밤</span><span class="t"></span>
  <span class="ib">{ic("lock", 19)}</span><span class="ib" aria-label="즐겨찾기"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/></svg></span></div>
<div class="body wk-doc">
  <div class="capk">사건</div>
  <div class="h1" style="font-size:28px;margin:2px 0 6px">은 식기 도난</div>
  <div class="wk-when" style="margin-bottom:12px"><b>1887</b><span>연회 다음 날 아침</span></div>
  <div class="wk-cols">
    <div>
      <div class="wk-tpl"><span>장소</span><span><span class="wk-a">동쪽 회랑</span></span><span>관련 인물</span><span><span class="wk-a">에드먼드 그레이</span>, <span class="wk-a">리안</span></span><span>세력</span><span><span class="wk-a">왕립 감찰원</span></span></div>
      {sh("1.", "개요")}
      <p class="wk-p">연회 다음 날 아침, 식기장에서 은 식기 열두 벌이 사라진 것이 드러났다.</p>
    </div>
    <div>
      {sh("2.", "배경")}
      <p class="wk-p" style="margin-bottom:6px">연회장 식기는 에드먼드가 혼자 세고 잠갔다.<sup class="wk-fn">[1]</sup></p>
      {sh("3.", "전개")}
      <p class="wk-p" style="margin-bottom:6px">왕립 감찰원이 리안을 보내 동쪽 회랑을 봉쇄했다.</p>
      {sh("4.", "결과")}
      <p class="wk-p dim">아직 적지 않았다.</p>
    </div>
  </div>
</div>"""
    body = f'<div class="wk-w"><div class="wk-wl">{left}</div><div class="wk-wr">{right}</div></div>'
    return wide(body, "ink", False, label="펼친 화면 · 사건 연표 + 사건 문서 · 조용한 잉크",
                sub="왼쪽 = 사건 분류 페이지(때 순서, 고른 사건만 왼쪽 보라 선), 오른쪽 = 그 사건 문서. 머리 위 빵부스러기 = 속한 사건 두 단, 때(연도 + 대신 보일 글), 템플릿 칸(장소 · 관련 인물 · 세력 / 개요 · 배경 · 전개 · 결과). 사이드 패널은 생략하고 그렸다(아래 남은 문제).")


# ───────── 4. 본문 블록 견본 ─────────
def blocks_read():
    body = f"""
{top_doc(title="본문 블록 · 읽을 때")}
<div class="body wk-doc">
  <div class="capk" style="margin:4px 0 6px">인용</div>
  <div class="wk-q"><p>은은 거짓말을 하지 않는다. 다만 누가 닦았는지는 말해 주지 않을 뿐.</p><div class="src">리안의 수첩, 제3장</div></div>
  <div class="capk" style="margin:12px 0 6px">콜아웃</div>
  {callout("메모", "실버리움 설정", "상온에서는 액체, 손에 닿으면 체온만큼 굳는다.")}
  {callout("주의", "장과 맞지 않음", "제3장에서는 열쇠가 둘이라고 적었다.")}
  {callout("미정", "범인을 정하지 않음", fold=True)}
  <div class="capk" style="margin:12px 0 6px">스포일러</div>
  <p class="wk-p">식기를 옮긴 사람은 <span class="wk-sp">마거릿이었다</span>. 누르면 보인다.</p>
  <div class="capk" style="margin:12px 0 0">섹션 제목 · 소제목 · 문단</div>
  {sh("1.", "개요")}
  {ssh("1.1", "연회의 밤")}
  <p class="wk-p">링크는 <span class="wk-a">가는 밑줄</span>만, 각주는 번호만.<sup class="wk-fn">[1]</sup></p>
</div>"""
    return phone(body, "ink", False, label="본문 블록 견본 · 조용한 잉크 · 인용 · 콜아웃 · 스포일러 · 제목 · 문단",
                 sub="인용 = 왼쪽 선 + 명조 + 출처 한 줄. 콜아웃 메모(남보라) · 주의(진홍) · 미정(라일락) — 색은 왼쪽 선과 아이콘에만, 면은 먹 4%. 「읽을 때 접어 두기」를 켠 콜아웃은 제목 한 줄. 스포일러는 읽을 때 먹 막대.")


def blocks_swatch():
    body = f"""
{top_doc(locked=False, title="본문 블록 · 시안지 · 그림")}
<div class="body wk-doc">
  <div class="capk" style="margin:4px 0 8px">색상 시안지</div>
  {swatch("#2B3350", "시종부 제복 남색", "에드먼드의 연회복. 단추는 은.", rep=True)}
  <div style="height:30px"></div>
  {swatch("#B9BCC4", "실버리움", "액체일 때의 빛. 굳으면 한 단 어둡게.", sel=True, hexv="#B9BCC4")}
  {swatch("#7A2531", "왕궁 카펫", "연회장 바닥, 밀랍 봉인과 같은 색.")}
  <div class="capk" style="margin:12px 0 8px">이미지</div>
  <div class="wk-img">{cabinet_img(104)}<div class="cp">동쪽 회랑 식기장, 연회 다음 날 아침</div></div>
  <div class="capk" style="margin:4px 0 6px">편집 때 · 스포일러 · 콜아웃</div>
  <p class="wk-p">식기를 옮긴 사람은 <span class="wk-spe">마거릿이었다</span>.</p>
  <div class="wk-co" style="--c:var(--sb)"><div class="hd"><span class="ci">{CO_ICON["미정"]}</span>범인을 정하지 않음<span class="k">미정</span></div>
    <div class="wk-fold"><span>읽을 때 접어 두기</span><span class="wk-tg on"><i></i></span></div></div>
</div>"""
    return phone(body, "lilac", True, label="본문 블록 견본 · 라일락 선화 · 시안지 · 이미지 · 편집 때 스포일러",
                 sub="색상 시안지 = 라벨지 띠(왼쪽 정사각 칩 + 점선 절취선 + 이름 · 한 줄 메모). 헥스는 칩을 누를 때만 말풍선으로. 인물 문서는 하나를 대표색으로(금 마름모 + 「대표색」). 편집 때 스포일러는 점선 면, 콜아웃은 「읽을 때 접어 두기」 스위치. 잠금이 풀린 화면.")


SECTIONS = [
    {"id": "wk-doc", "title": "위키 문서 · 인물",
     "lede": "인물 한 사람을 읽는 화면. 머리(프로필 그림 · 이름 · 분류 · 소속) → 인포박스 → 본문 블록 → 각주 · 관계 · 「이 문서가 나오는 사건」. 위 막대는 자물쇠 · 별 두 개뿐이고 주 동작은 「읽기」(고치려면 자물쇠).",
     "items": [doc_ink(), doc_ink_end(), doc_book(), doc_board(), doc_brass(), doc_unknown()],
     "notes": '<p class="d">같은 문서를 다섯 무대로: 잉크는 라벨 + 제목 + 괘선 하나, 왕궁은 마스트헤드(겹괘 · 발행 정보 줄 · 첫 글자), 단서판은 머리를 물건(사진 카드 · 쪽지)으로, 황동은 인포박스를 진열장 이름판으로, 「Unknown Info」는 빈 칸을 지우지 않고 「미상」으로 남김.</p>'
              '<p class="d">「방의 문패」(조사 7.4-3) — 무대마다 머리가 확실히 다르고, 본문 글자는 다섯 장 모두 같은 명조 · 같은 크기. 장식은 머리 · 인포박스 틀에만 있고 조용히에서는 모두 빠져도 읽힌다.</p>'
              '<p class="d">그리지 않은 것: 문서 상태 도장(앱에 상태 기능 없음), 인물 카드 뒤집기, 길게 눌러 미리 보기, 관계의 확정 · 메모 상태, 「알게 된 칸 n/m」 같은 수치.</p>'},
    {"id": "wk-edit", "title": "위키 문서 · 편집 상태",
     "lede": "자물쇠를 풀고 제자리에서 고치는 화면. 연필 편집 모드는 없다. 주 동작은 글쇠판 위 막대(블록 · 링크 · 각주 · 바꾸기 · 내리기).",
     "items": [edit_link(), edit_footnote()],
     "notes": '<p class="d">두 장 모두 머리 · 인포박스는 읽는 모양 그대로 두고 「머리 · 인포박스」 칩으로만 연다. 막대 위 칸은 하나만 뜬다 — [[ 추천 3줄 또는 각주 한 줄.</p>'
              '<p class="d">보라는 잠금 풀림 아이콘 · 커서 · 막대의 켜진 칸 · 방금 넣은 [3]에만. 편집 화면은 입력 영역이라 장식 0(왕궁 무대도 금 메달을 뺐다).</p>'},
    {"id": "wk-time", "title": "사건 연표 = 사건 분류 페이지",
     "lede": "사건을 때 순서로 훑고 하나를 여는 화면. 따로 만드는 연표가 아니라 「사건」 분류 페이지 그 자체. 주 단추는 새 사건 문서(+).",
     "items": [timeline_board(), timeline_brass(), timeline_quiet(), timeline_wide()],
     "notes": '<p class="d">줄기 셋: 단서판 점 마디(사건 = 쪽지, 무대가 가장 강함), 천문 시계 눈금 자(연도 = 큰 눈금, 제목체 숫자), 조용한 잉크 연도 머리 목록(지금 분류 페이지와 같은 행).</p>'
              '<p class="d">「때 모름」은 셋 다 맨 아래 한 묶음. 속한 사건은 두 단까지라 들여쓰기 한 번(ㄴ자) 또는 메타 줄 「은빛 궁전 사건 › 연회의 밤」으로만 보인다. 같은 해 안의 순서 바꾸기는 꾹 눌러 끌기라 손잡이 · ⋮을 그리지 않았다.</p>'
              '<p class="d">펼친 화면: 왼쪽 연표에서 고른 사건 = 왼쪽 보라 선 하나. 오른쪽 사건 문서는 템플릿 칸(장소 · 관련 인물 · 세력 / 개요 · 배경 · 전개 · 결과)을 두 단으로.</p>'
              '<p class="d"><b>남은 문제</b>: 범위 문서는 넓은 화면에서 사이드 패널이 늘 보인다고 한다. 640px 안에 패널 + 연표 + 사건 문서 세 단은 좁아서 이 장은 패널을 빼고 그렸다. 패널을 아이콘 줄로 접을지, 연표를 패널 자리에 넣을지 결정이 필요하다.</p>'},
    {"id": "wk-blocks", "title": "본문 블록 견본",
     "lede": "본문 블록 8종의 읽는 모양과 편집 때 모양을 모은 견본(노드 블록은 숯빛 단서판 문서 화면에 있다). 주 동작은 없다 — 모양 확인용.",
     "items": [blocks_read(), blocks_swatch()],
     "notes": '<p class="d">강조색은 블록 종류를 알리는 아이콘 · 왼쪽 선 · 대표색 마름모 · 고른 칩 테에만. 면은 모두 먹 · 종이.</p>'
              '<p class="d">시안지의 색 칩 자체는 사용자 데이터라 무대 색과 무관하게 그대로 보인다. 칩을 누르기 전에는 헥스가 없다.</p>'},
]
