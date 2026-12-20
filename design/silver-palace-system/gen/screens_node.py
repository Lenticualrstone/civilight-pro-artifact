"""노드(탐정 용어 「추리 보드」) 화면 시안 — 캔버스 · 고른 상태 · 잇는 중 · 노드 노트(단서 보드) · 본문 블록 「노드」 · 펼친 화면.

범위 근거: docs/00-scope.md 3절(노드 전부), 1절 조사 노트의 「노드 노트」, 4절 본문 블록 「노드」 읽기 전용 창.
지금 앱의 노드 종류(문서 · 장 · 각주 · 분기 · 메모)와 고른 노드 동작(열기 · 연결 · 각주 달기 · 제거), 연결 방식(「연결」 → 이을 노드를 누름)을 그대로 둔다.
참고: research/mind-palace-evidence-board-ui.md 7.1–7.3, research/sp-launch-ui-screens.md 7 · 20절,
research/sp-visual-survey.md 「숯빛 단서판」, research/bioshock-and-victorian-game-ui.md 16.2 노드 행.
하지 않는 것: 판정 · 정답 · 붉은 번쩍임 · 가설 카드 자동 생성 · 「손패」 줄 · 관계 확정/메모 상태 · 붉은 실 · 핀.
"""
import math

from base import phone, wide, ic, star4, rule, use, astrolabe

PREFIX = "nd-"

CSS = """
/* 판 · 선 · 라벨 */
.nd-bd{position:absolute;inset:0;overflow:hidden;--bd:var(--bg)}
.nd-bd.sf{background:var(--sf);--bd:var(--sf)}
.nd-grid{position:absolute;inset:0;pointer-events:none;
 background-image:radial-gradient(circle,color-mix(in srgb,var(--mk) 55%,transparent) .9px,transparent 1.2px);background-size:60px 60px;background-position:30px 30px;opacity:.55}
.nd-ed{position:absolute;left:0;top:0;z-index:0;overflow:visible}
.nd-ed path{fill:none;stroke:var(--ink2);stroke-width:1}
.nd-ed circle{stroke:var(--ink2);stroke-width:1;fill:var(--bd)}
.nd-ed .dim{opacity:.22}
.nd-ed .str path,.nd-ed path.str{stroke:var(--ink);stroke-width:1.4}
.nd-ed .str circle{stroke:var(--ink)}
.nd-ed .dash path,.nd-ed path.dash{stroke-dasharray:2 3}
.nd-ed .hint path{stroke:var(--ln)}
.nd-ed .hint circle{stroke:var(--ln)}
.nd-n{position:absolute;z-index:2}
.nd-n.dim{opacity:.32}
.nd-lb{position:absolute;z-index:3;transform:translate(-50%,-50%) rotate(-3deg);font-size:9.5px;line-height:1.3;background:var(--pp);color:var(--ppi);padding:1px 6px;white-space:nowrap;box-shadow:0 2px 5px -3px rgba(0,0,0,.6),0 0 0 .5px color-mix(in srgb,var(--ppi) 22%,transparent)}
.nd-lb.dim{opacity:.3}
.nd-lp{position:absolute;z-index:3;transform:translate(-50%,-50%);font-size:9.5px;line-height:1.3;background:var(--sf);color:var(--ink);padding:1px 7px;border-radius:9px;white-space:nowrap;box-shadow:inset 0 0 0 1px var(--hl)}
.nd-lp.dim{opacity:.3}
.nd-meta{position:absolute;left:14px;bottom:14px;z-index:4;font-size:10.5px;color:var(--ink2)}

/* 종이 카드 — 종류마다 외곽 모양이 다르다(색으로 가르지 않음) */
.nd-o{width:100%;height:100%;filter:drop-shadow(0 0 .5px color-mix(in srgb,var(--ppi) 60%,transparent)) drop-shadow(0 5px 6px rgba(0,0,0,.14))}
.nd-pp{width:100%;height:100%;background:var(--pp);color:var(--ppi);padding:6px 8px;font-size:10px;line-height:1.3;overflow:hidden}
.nd-pp b{display:block;font-family:var(--fsr);font-size:12px;font-weight:600;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nd-pp .k{display:block;font-size:9px;letter-spacing:.1em;color:color-mix(in srgb,var(--ppi) 72%,var(--pp));margin-bottom:1px}
.nd-pp .s{display:block;font-size:9.5px;color:color-mix(in srgb,var(--ppi) 72%,var(--pp));white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nd-ph{display:flex;gap:6px;align-items:stretch;padding:4px 7px 4px 4px;border-radius:2px}
.nd-ph .pic{width:30px;flex:none;background:linear-gradient(160deg,#5b5d66,#2a2b31);color:#d9d9de;display:grid;place-items:end center;overflow:hidden}
.nd-ph>div{min-width:0;display:flex;flex-direction:column;justify-content:center}
.nd-gb{clip-path:polygon(0 11px,50% 0,100% 11px,100% 100%,0 100%);padding-top:13px;text-align:center}
.nd-ear{clip-path:polygon(0 0,calc(100% - 12px) 0,100% 12px,100% 100%,0 100%)}
.nd-chp{display:flex;align-items:center;gap:8px;padding:0 8px 0 0;border-radius:1px}
.nd-chp .no{width:26px;align-self:stretch;flex:none;display:grid;place-items:center;background:var(--ppi);color:var(--pp);font-family:var(--fl);font-size:14px}
.nd-chp>div{min-width:0}
.nd-dia{position:absolute;inset:0}
.nd-dia svg{display:block}
.nd-dia .q{position:absolute;inset:0;display:grid;place-items:center;font-family:var(--fl);font-size:15px;color:var(--ppi)}
.nd-bl{position:absolute;left:50%;top:100%;transform:translateX(-50%);margin-top:3px;font-size:10px;white-space:nowrap;color:var(--ink);font-family:var(--fsr)}
.nd-ft{width:100%;height:100%;border:1px dashed color-mix(in srgb,var(--ppi) 55%,transparent);background:var(--pp);color:var(--ppi);border-radius:3px;font-size:9.5px;line-height:1.3;padding:3px 7px;display:flex;align-items:center;gap:5px;overflow:hidden}
.nd-ft .n{font-family:var(--fl);font-size:11px;flex:none}
.nd-nt{width:100%;height:100%;background:var(--pp);color:var(--ppi);padding:5px 8px;font-size:10px;line-height:1.35}
.nd-new{position:absolute;right:-5px;top:-6px;z-index:3}

/* 조용한 잉크 — 지금 앱 모양 */
.nd-q{width:100%;height:100%;background:var(--sf);color:var(--ink);border-radius:12px;box-shadow:inset 0 0 0 1px var(--ln);padding:6px 10px;display:flex;align-items:center;gap:7px;overflow:hidden}
.nd-q .ri{color:var(--ink2);flex:none;display:grid}
.nd-q>div{min-width:0}
.nd-q b{display:block;font-size:11.5px;font-weight:500;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nd-q span.s{display:block;font-size:9.5px;color:var(--ink2);line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nd-q.ch{border-radius:4px}
.nd-q.ft{border-radius:6px;box-shadow:none;border:1px dashed var(--ln);font-size:10px;color:var(--ink2);padding:4px 8px}
.nd-q.nt{border-radius:8px;box-shadow:none;background:var(--sf2);font-size:10px;line-height:1.35;align-items:flex-start}
.nd-q.sel{box-shadow:inset 0 0 0 2px var(--ink)}

/* 메달 노드 — 스킬 트리 문법 */
.nd-m{width:100%;height:100%;display:flex;flex-direction:column;align-items:center}
.nd-m .c{position:relative;width:44px;height:44px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--sf);color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}
.nd-m .c .ring{position:absolute;inset:-6px;border-radius:50%;border:1px dotted color-mix(in srgb,var(--mk) 70%,transparent)}
.nd-m .c .rn{font-family:var(--fl);font-size:16px}
.nd-m b{position:relative;z-index:1;background:var(--bg);padding:0 3px;margin-top:5px;font-family:var(--fsr);font-size:11px;font-weight:500;line-height:1.2;white-space:nowrap}
.nd-m>span:last-child{position:relative;background:var(--bg);padding:0 3px;font-size:9px;color:var(--ink2);letter-spacing:.06em}
.nd-m.sm .c{width:30px;height:30px}
.nd-spot{position:absolute;left:50%;top:44%;width:420px;height:420px;transform:translate(-50%,-50%);border-radius:50%;
 background:radial-gradient(closest-side,color-mix(in srgb,var(--ink) 9%,transparent),transparent);pointer-events:none}
.nd-lm{position:absolute;z-index:3;transform:translate(-50%,-50%);font-size:9.5px;color:var(--ink2);background:var(--bg);padding:0 4px;white-space:nowrap;line-height:1.3}

/* 라일락 선화 — 탈색, 보라 한 점 */
.nd-l{width:100%;height:100%;border:1px solid var(--ln);background:var(--bg);padding:5px 9px;color:var(--ink2);font-size:9.5px;line-height:1.3;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.nd-l b{display:block;font-family:var(--fsr);font-size:11.5px;font-weight:500;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nd-l.pk{border-color:var(--ink2);color:var(--ink)}
.nd-l.pk b{color:var(--ink);display:flex;align-items:center;gap:5px}
.nd-l.pk b i{width:7px;height:7px;border-radius:50%;background:var(--ac);flex:none}
.nd-l.ch{border-style:solid;border-width:1px 1px 1px 3px}
.nd-l.ft{border-style:dashed}
.nd-arch{position:absolute;left:0;right:0;bottom:0;color:var(--ln);pointer-events:none}
.nd-ll{position:absolute;z-index:3;transform:translate(-50%,-50%);font-size:9.5px;color:var(--ink2);background:var(--bg);padding:0 3px;white-space:nowrap;font-style:italic;font-family:var(--fsr)}

/* 나무 흐름도 */
.nd-tr{position:absolute;inset:0}
.nd-tr .lane{position:absolute;display:flex;gap:8px;align-items:center}
.nd-tr .dt{position:absolute;width:11px;height:11px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 1.5px var(--ink);transform:translate(-50%,-50%);z-index:2}
.nd-tr .dt.f{background:var(--ink)}
.nd-tr .ct{position:absolute;transform:translateY(-50%);font-size:10.5px;color:var(--ink);font-family:var(--fsr);white-space:nowrap;z-index:2}
.nd-tr .ct .num{color:var(--ink2);margin-right:4px}
.nd-tc{width:74px;font-size:10px}
.nd-tc .nd-pp{padding:5px 7px}
.nd-tc .nd-pp b{font-size:11px;white-space:normal;word-break:keep-all}

/* 천문 시계 궤도 */
.nd-orb{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);border-radius:50%;border:1px solid var(--ln);pointer-events:none}
.nd-orb.d2{border-style:dashed;border-color:color-mix(in srgb,var(--ln) 80%,transparent)}
.nd-dial{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);color:var(--mk);opacity:.45;pointer-events:none}
.nd-hub{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:96px;height:96px;border-radius:50%;background:var(--sf);box-shadow:inset 0 0 0 1px var(--mk),0 0 0 5px var(--bg),0 0 0 6px var(--ln);
 display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;z-index:3}
.nd-hub b{font-family:var(--fsr);font-size:12.5px;font-weight:600;line-height:1.2}
.nd-hub span{font-size:9.5px;color:var(--ink2)}
.nd-sat{position:absolute;transform:translate(-50%,-50%);z-index:3;background:var(--sf);color:var(--ink);border-radius:13px;padding:3px 10px;font-size:10.5px;white-space:nowrap;box-shadow:inset 0 0 0 1px var(--ln);display:flex;gap:5px;align-items:center}
.nd-sat .ri{color:var(--ink2);display:grid}
.nd-sat.far{background:var(--bg);color:var(--ink2);font-size:10px}

/* 고른 상태 · 잇는 중 */
.nd-act{flex:none;position:relative;z-index:6;background:var(--sf);border-top:1px solid var(--hl);padding:10px 12px 12px}
.nd-act .hd{display:flex;align-items:baseline;gap:8px;margin-bottom:8px;padding:0 4px}
.nd-act .hd b{font-family:var(--fsr);font-size:14px;font-weight:600}
.nd-act .hd span{font-size:10.5px;color:var(--ink2)}
.nd-act .hd .r{margin-left:auto}
.nd-acts{display:flex;gap:6px}
.nd-acts>span{flex:1;height:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:10px;color:var(--ink);border-radius:10px}
.nd-acts>span.pr{background:var(--pr);color:var(--onpr)}
.nd-bn{position:absolute;left:12px;right:12px;top:8px;z-index:6;display:flex;align-items:center;gap:8px;background:var(--sf);border-radius:10px;padding:8px 6px 8px 12px;font-size:11px;box-shadow:inset 0 0 0 1px var(--ln),0 8px 18px -12px rgba(0,0,0,.5)}
.nd-bn .f1{line-height:1.35}
.nd-bn .x{font-size:11px;padding:4px 8px;color:var(--ink)}
.nd-tg{position:absolute;z-index:4;transform:translateX(-50%);font-size:9px;color:var(--ink2);white-space:nowrap;background:var(--bd);padding:0 3px}
.nd-cand{position:absolute;z-index:3;width:15px;height:15px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 1px var(--ink2);display:grid;place-items:center;color:var(--ink);transform:translate(-50%,-50%)}
.nd-touch{position:absolute;z-index:5;width:34px;height:34px;border-radius:50%;transform:translate(-50%,-50%);background:color-mix(in srgb,var(--ink) 14%,transparent);box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 40%,transparent)}
.nd-hov{position:absolute;z-index:1;border-radius:3px;box-shadow:0 0 0 1.5px var(--lk),0 0 0 5px color-mix(in srgb,var(--lk) 14%,transparent)}

/* 관계 라벨 쪽지 편집 */
.nd-slip{position:absolute;z-index:8;left:10px;right:10px;background:var(--pp);color:var(--ppi);padding:12px 14px 12px;box-shadow:0 14px 30px -16px rgba(0,0,0,.7),0 0 0 .5px color-mix(in srgb,var(--ppi) 25%,transparent);transform:rotate(-.6deg)}
.nd-slip .hd{font-size:10.5px;color:color-mix(in srgb,var(--ppi) 72%,var(--pp));display:flex;align-items:center;gap:6px}
.nd-slip .fld{margin:8px 0 10px;font-family:var(--fsr);font-size:17px;font-weight:600;border-bottom:1px solid var(--ppi);padding:2px 0 4px;display:flex;align-items:center}
.nd-slip .fld i{width:1.5px;height:18px;background:var(--ac);margin-left:2px}
.nd-slip .chips{display:flex;flex-wrap:wrap;gap:5px}
.nd-slip .chips span{font-size:10.5px;padding:2px 9px;border-radius:11px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ppi) 35%,transparent)}
.nd-slip .nt{font-size:10px;margin-top:9px;color:color-mix(in srgb,var(--ppi) 72%,var(--pp))}
.nd-slip .bt{display:flex;justify-content:space-between;align-items:center;margin-top:10px}
.nd-slip .bt .tx{font-size:11.5px;padding:0 4px}
.nd-slip .bt .sv{height:32px;padding:0 18px;border-radius:16px;background:var(--ppi);color:var(--pp);display:grid;place-items:center;font-size:11.5px;font-weight:500}
.nd-kb{flex:none;height:150px;background:var(--sf2);position:relative;z-index:6;display:grid;grid-template-rows:repeat(4,1fr);gap:6px;padding:8px 6px 10px}
.nd-kb>div{display:flex;gap:4px}
.nd-kb i{flex:1;border-radius:5px;background:var(--sf);box-shadow:0 1px 0 var(--hl)}

/* 노드 노트(단서 보드) */
.nd-crumb{flex:none;padding:0 16px 6px;font-size:10.5px;color:var(--ink2);display:flex;gap:6px;align-items:center}
.nd-mc{width:100%;height:100%;background:var(--pp);color:var(--ppi);padding:7px 9px;font-size:10px;line-height:1.4;overflow:hidden;box-shadow:0 0 0 1px var(--hl),0 6px 12px -10px rgba(0,0,0,.5);border-radius:3px}
.nd-mc b{display:block;font-size:11px;font-weight:600;margin-bottom:2px}
.nd-mc .s{color:color-mix(in srgb,var(--ppi) 74%,var(--pp))}
.nd-mc .im{height:46px;margin:-3px -5px 5px;background:linear-gradient(170deg,#7d7f88,#3b3c44);position:relative;overflow:hidden}
.nd-mc .im::after{content:"";position:absolute;left:18%;right:18%;top:22%;bottom:0;border:1px solid rgba(255,255,255,.35);border-bottom:0;border-radius:40px 40px 0 0}
.nd-mc.fl{box-shadow:0 14px 22px -14px #000,0 0 0 .5px color-mix(in srgb,var(--ppi) 25%,transparent);border-radius:1px}

/* 본문 블록 「노드」 */
.nd-wh{display:flex;gap:12px;align-items:center;padding:4px 0 10px}
.nd-wh .av{width:46px;height:46px;font-family:var(--fsr);font-size:18px}
.nd-wh b{display:block;font-family:var(--fsr);font-size:17px;font-weight:600;line-height:1.25}
.nd-wh span{font-size:11px;color:var(--ink2)}
.nd-p{font-size:12.3px;line-height:1.65;margin:0 0 10px}
.nd-p a{color:var(--lk);text-decoration:none;border-bottom:1px solid color-mix(in srgb,var(--lk) 45%,transparent)}
.nd-blk{border-radius:12px;box-shadow:inset 0 0 0 1px var(--hl);background:var(--sf);margin:2px 0 12px;overflow:hidden}
.nd-blk .hd{display:flex;align-items:center;gap:6px;padding:8px 12px 2px;font-size:10.5px;color:var(--ink2)}
.nd-blk .mm{height:170px;position:relative;margin:4px 8px}
.nd-blk .op{height:42px;border-top:1px solid var(--hl);display:flex;align-items:center;justify-content:center;gap:6px;font-size:11.5px;font-weight:500;color:var(--ink)}
.nd-mn{position:absolute;transform:translate(-50%,-50%);z-index:2;font-size:10px;padding:3px 9px;border-radius:9px;background:var(--bg);box-shadow:inset 0 0 0 1px var(--ln);white-space:nowrap;color:var(--ink)}
.nd-mn.me{background:var(--ink);color:var(--bg);box-shadow:none;font-weight:500;padding:4px 11px}
.nd-mn.ch{border-radius:3px}
.nd-ml{position:absolute;transform:translate(-50%,-50%);z-index:2;font-size:9px;color:var(--ink2);background:var(--sf);padding:0 3px;white-space:nowrap}

/* 펼친 화면 */
.nd-w{position:absolute;inset:0;display:flex}
.nd-pan{width:150px;flex:none;background:var(--sf);border-right:1px solid var(--hl);padding:16px 10px;display:flex;flex-direction:column;gap:2px;font-size:11.5px}
.nd-pan .pj{font-family:var(--fd);font-size:16px;line-height:1.2;padding:0 6px 10px}
.nd-pan .ds{display:flex;align-items:center;gap:8px;padding:7px 8px;border-radius:8px;color:var(--ink2)}
.nd-pan .ds.on{background:var(--sf2);color:var(--ink);font-weight:500}
.nd-pan .cp{margin:12px 8px 4px;font-size:10px;color:var(--ink2);letter-spacing:.08em}
.nd-pan .dc{padding:4px 8px;color:var(--ink);font-size:11px}
.nd-mid{flex:1;position:relative;display:flex;flex-direction:column;min-width:0}
.nd-mid .bdw{flex:1;position:relative;overflow:hidden}
.nd-mid .sc{position:absolute;left:50%;top:6px;width:300px;height:500px;transform:translateX(-56%) scale(.76);transform-origin:50% 0}
.nd-side{width:200px;flex:none;border-left:1px solid var(--hl);padding:16px 14px;display:flex;flex-direction:column;gap:6px;background:var(--bg)}
.nd-side .k{font-size:10px;color:var(--ink2);letter-spacing:.08em}
.nd-side h4{font-family:var(--fsr);font-size:17px;font-weight:600;line-height:1.25}
.nd-side p{font-size:11.5px;color:var(--ink2);line-height:1.55}
.nd-side .row{min-height:38px;gap:8px}
.nd-side .row .rt b{font-size:11.5px}
.nd-side .rl{font-size:10px;color:var(--ink);padding:0 6px;box-shadow:inset 0 0 0 1px var(--hl);border-radius:8px;white-space:nowrap}
"""

# ───────── 예시 프로젝트 「은빛 궁전의 밤」 ─────────
# kind: person · event · place · term · faction · chapter · branch · foot · note
DOC = {
    "li": ("person", "인물", "리안", "탐정", "person"),
    "ed": ("person", "인물", "에드먼드 그레이", "왕궁 집사", "person"),
    "ev": ("event", "사건", "은 식기 도난", "연회 다음 날 아침", "event"),
    "pl": ("place", "장소", "동쪽 회랑", "왕궁 2층", "place"),
    "tm": ("term", "용어", "실버리움", "액체 상태 은", "term"),
    "ft": ("foot", "각주", "3장에서 다시 나온다", "", "note"),
    "ch": ("chapter", "장", "연회 다음 날", "제2장", "scroll"),
    "br": ("branch", "분기", "자백할까?", "", "chess"),
    "fa": ("faction", "세력", "왕립 감찰원", "", "people"),
    "ma": ("person", "인물", "마거릿", "연회 손님", "person"),
}

# 공통 배치(휴대폰 판 300 × 약 490). (가운데 x, 가운데 y, 폭, 높이, 외곽 r/d/c)
N0 = {
    "li": (64, 62, 100, 46, "r"),
    "ed": (220, 86, 138, 46, "r"),
    "ev": (150, 192, 108, 52, "r"),
    "pl": (66, 294, 100, 54, "r"),
    "tm": (234, 292, 100, 48, "r"),
    "ft": (232, 362, 120, 28, "r"),
    "ch": (122, 404, 116, 40, "r"),
    "br": (238, 432, 40, 40, "d"),
}
E0 = [("li", "ed", "의심"), ("ed", "ev", "목격"), ("ev", "pl", "현장"), ("ev", "tm", "증거물"),
      ("ch", "ev", "등장"), ("ch", "br", None), ("tm", "ft", None, "dash")]
NEAR_EV = {"ev", "ed", "pl", "tm", "ch"}


def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _clip(n, dx, dy, pad=0):
    x, y, w, h, sh = n
    if dx == 0 and dy == 0:
        return x, y
    if sh == "d":
        t = 1 / (abs(dx) / (w / 2 + pad) + abs(dy) / (h / 2 + pad))
    elif sh == "c":
        t = (w / 2 + pad) / math.hypot(dx, dy)
    else:
        tx = (w / 2 + pad) / abs(dx) if dx else 1e9
        ty = (h / 2 + pad) / abs(dy) if dy else 1e9
        t = min(tx, ty)
    return x + dx * t, y + dy * t


def seg(N, a, b, pad=0):
    ax, ay = N[a][:2]
    bx, by = N[b][:2]
    p1 = _clip(N[a], bx - ax, by - ay, pad)
    p2 = _clip(N[b], ax - bx, ay - by, pad)
    return p1, p2


def edges_svg(N, E, W=300, H=520, ends=True, cls=None, pad=0, r=2.6):
    """끝에 작은 원이 달린 선. cls(e) → 'str' | 'dim' | 'dash' 조합."""
    out = []
    for e in E:
        a, b = e[0], e[1]
        c = " ".join(x for x in ((cls(e) if cls else ""), (e[3] if len(e) > 3 else "")) if x)
        (x1, y1), (x2, y2) = seg(N, a, b, pad)
        dots = (f'<circle cx="{_f(x1)}" cy="{_f(y1)}" r="{r}"/><circle cx="{_f(x2)}" cy="{_f(y2)}" r="{r}"/>') if ends else ""
        out.append(f'<g class="{c}"><path d="M{_f(x1)} {_f(y1)}L{_f(x2)} {_f(y2)}"/>{dots}</g>')
    return f'<svg class="nd-ed" width="{W}" height="{H}" aria-hidden="true">{"".join(out)}</svg>'


def labels(N, E, kind="nd-lb", cls=None, off=None):
    out = []
    off = off or {}
    for e in E:
        if len(e) < 3 or not e[2]:
            continue
        (x1, y1), (x2, y2) = seg(N, e[0], e[1])
        dx, dy = off.get((e[0], e[1]), (0, 0))
        c = cls(e) if cls else ""
        out.append(f'<span class="{kind} {c}" style="left:{_f((x1+x2)/2+dx)}px;top:{_f((y1+y2)/2+dy)}px">{e[2]}</span>')
    return "".join(out)


def _box(N, k, inner, cls="", extra=""):
    x, y, w, h, _ = N[k]
    return (f'<div class="nd-n {cls}" style="left:{_f(x-w/2)}px;top:{_f(y-h/2)}px;width:{w}px;height:{h}px">'
            f'{inner}{extra}</div>')


def _dia(w, fill="var(--pp)", stroke="var(--ppi)", sw=1):
    h = w / 2
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 {w} {w}" aria-hidden="true"><path d="M{h} 1L{w-1} {h} {h} {w-1} 1 {h}Z" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/></svg>')


# ───────── 노드 그리기: 종이(외곽 모양으로 종류 구분) ─────────
def paper(N, k, cls="", new=False, extra=""):
    kind, cat, name, sub, icn = DOC[k]
    st = f'<span class="nd-new">{star4(12)}</span>' if new else ""
    if kind == "person":
        inner = (f'<div class="nd-o"><div class="nd-pp nd-ph"><i class="pic">{ic("person", 26, 1.2)}</i>'
                 f'<div><b>{name}</b><span class="s">{sub}</span></div></div></div>')
    elif kind == "event":
        inner = f'<div class="nd-o"><div class="nd-pp torn"><span class="k">{cat}</span><b>{name}</b><span class="s">{sub}</span></div></div>'
    elif kind == "place":
        inner = f'<div class="nd-o"><div class="nd-pp nd-gb"><b>{name}</b><span class="s">{sub}</span></div></div>'
    elif kind == "term":
        inner = f'<div class="nd-o"><div class="nd-pp nd-ear"><span class="k">{cat}</span><b>{name}</b></div></div>'
    elif kind == "faction":
        inner = f'<div class="nd-o"><div class="nd-pp" style="border-radius:0 0 14px 14px"><span class="k">{cat}</span><b>{name}</b></div></div>'
    elif kind == "chapter":
        inner = (f'<div class="nd-o"><div class="nd-pp nd-chp"><span class="no">2</span>'
                 f'<div><span class="k">{sub}</span><b>{name}</b></div></div></div>')
    elif kind == "branch":
        w = N[k][2]
        inner = f'<div class="nd-dia nd-o" style="filter:none">{_dia(w)}<span class="q">?</span></div><span class="nd-bl">{name}</span>'
    elif kind == "foot":
        inner = f'<div class="nd-ft"><span class="n">*</span><span>{name}</span></div>'
    else:
        inner = f'<div class="nd-o"><div class="nd-nt tornb">{name}</div></div>'
    return _box(N, k, inner + st, cls, extra)


# ───────── 노드 그리기: 조용한 잉크(지금 앱) ─────────
def quiet(N, k, cls="", sel=False):
    kind, cat, name, sub, icn = DOC[k]
    s = " sel" if sel else ""
    if kind == "branch":
        w = N[k][2]
        inner = f'<div class="nd-dia">{_dia(w, "var(--sf)", "var(--ink2)", 1.3)}</div><span class="nd-bl">{name}</span>'
    elif kind == "foot":
        inner = f'<div class="nd-q ft">* {name}</div>'
    elif kind == "chapter":
        inner = f'<div class="nd-q ch{s}"><span class="ri">{ic(icn, 14)}</span><div><b>{name}</b><span class="s">장 · {sub}</span></div></div>'
    else:
        inner = (f'<div class="nd-q{s}"><span class="ri">{ic(icn, 14)}</span><div><b>{name}</b>'
                 f'<span class="s">{cat}{" · " + sub if sub else ""}</span></div></div>')
    return _box(N, k, inner, cls)


def top(title="추리 보드", fd=True, left="menu", right=("list", "more")):
    rr = "".join(f'<span class="ib">{ic(r)}</span>' for r in right)
    return (f'<div class="top"><span class="ib">{ic(left)}</span><span class="t{" fd" if fd else ""}">{title}</span>{rr}</div>')


# ═══════════════ 1. 노드 캔버스 ═══════════════
def c_paper():
    """흰 종이 판 — 장소법 「한적함」."""
    nodes = "".join(paper(N0, k, new=(k == "tm")) for k in N0)
    bd = f"""<div class="nd-bd sf">
  <div class="nd-grid o2"></div>
  {edges_svg(N0, E0)}{labels(N0, E0)}{nodes}
  <span class="nd-meta">노드 8 · 연결 7</span>
</div>"""
    body = f"""{top()}<div class="body" style="padding:0">{bd}</div>
<span class="fab">{ic('plus', 22)}</span>"""
    return phone(body, "board", False, label="추리 보드 · 숯빛 단서판 밝게 · 흰 종이 판, 모양으로 종류 구분",
                 sub="판을 비우고(장소법 「한적함」) 종류는 카드 외곽으로: 인물 = 흰 테 사진, 사건 = 찢긴 종이, 장소 = 박공, 용어 = 접힌 귀, 장 = 먹 번호 띠, 분기 = 마름모, 각주 = 점선 쪽지. 5칸마다 금 점 하나(o2), 새 문서는 남보라 별.")


def c_tree():
    """왼→오 나무 흐름도 — 세로 줄기 + 점 마디."""
    X0 = 30
    rows = [  # (y, 장 번호, 장 이름, [노드 키], 관계 라벨들)
        (56, "1", "초대장", ["li", "ma"]),
        (160, "2", "연회 다음 날", ["ed", "ev", "pl"]),
    ]
    out = []
    svg = []
    # 줄기
    svg.append(f'<path class="str" d="M{X0} 34L{X0} 300"/>')
    for y, no, nm, ks in rows:
        out.append(f'<span class="dt f" style="left:{X0}px;top:{y}px"></span>')
        out.append(f'<span class="ct" style="left:{X0+12}px;top:{y-16}px"><span class="num">제{no}장</span>{nm}</span>')
        x = X0 + 16
        svg.append(f'<path d="M{X0} {y}L{X0+14} {y}L{X0+14} {y+30}"/>')
        for i, k in enumerate(ks):
            cx = x + i * 82
            out.append(f'<div class="nd-n nd-tc" style="left:{cx}px;top:{y+10}px">{_tcard(k)}</div>')
        # 가지 선: 첫 카드 → 이웃 카드
        for i in range(len(ks) - 1):
            ax = x + i * 82 + 74
            svg.append(f'<path d="M{ax} {y+34}L{ax+8} {y+34}"/>')
    # 줄기 라벨(관계)
    out.append('<span class="nd-lb" style="left:124px;top:66px">초대</span>')
    out.append('<span class="nd-lb" style="left:124px;top:170px">목격</span>')
    out.append('<span class="nd-lb" style="left:206px;top:170px">현장</span>')
    # 분기점
    by = 300
    svg.append(f'<path d="M{X0} {by}L{X0} {by+12}M{X0} {by+12}L{X0} 450M{X0} {by+12}C{X0} {by+40} {X0+40} {by+40} {X0+40} {by+60}L{X0+40} 360" class="str"/>')
    out.append(f'<div class="nd-n" style="left:{X0-13}px;top:{by-13}px;width:26px;height:26px">{_dia(26, "var(--bg)", "var(--ink)", 1.4)}</div>')
    out.append(f'<span class="ct" style="left:{X0+20}px;top:{by}px">에드먼드가 자백할까?</span>')
    # 두 갈래
    for lx, y, nm, ks in ((X0, 428, "자백", ["fa"]), (X0 + 40, 360, "침묵", ["tm"])):
        out.append(f'<span class="dt f" style="left:{lx}px;top:{y}px"></span>')
    out.append(f'<span class="ct" style="left:{X0+52}px;top:360px"><span class="num">제3장</span>침묵</span>')
    out.append(f'<div class="nd-n nd-tc" style="left:{X0+150}px;top:346px">{_tcard("tm")}</div>')
    svg.append(f'<path d="M{X0+118} 360L{X0+150} 360"/>')
    out.append(f'<span class="ct" style="left:{X0+12}px;top:428px"><span class="num">제3장</span>자백</span>')
    out.append(f'<div class="nd-n nd-tc" style="left:{X0+150}px;top:414px">{_tcard("fa")}</div>')
    svg.append(f'<path d="M{X0+88} 428L{X0+150} 428"/>')
    svgh = f'<svg class="nd-ed" width="300" height="520" aria-hidden="true">{"".join(svg)}</svg>'
    bd = f"""<div class="nd-bd">
  <div class="abs o2" style="left:50%;top:46%;transform:translate(-50%,-50%);color:var(--ink)">{use('sy-rose', 330, 330, style='opacity:.09')}</div>
  <div class="nd-tr">{svgh}{''.join(out)}</div>
</div>"""
    body = f"""{top()}<div class="body" style="padding:0">{bd}</div>
<span class="fab">{ic('plus', 22)}</span>"""
    return phone(body, "board", True, tag="(흐름 변경) 장 줄기 자동 배치",
                 label="추리 보드 · 숯빛 단서판 · 왼→오 나무 흐름도",
                 sub="게임 「Key Deduction」 흐름도의 세로 줄기 + 점 마디. 장 · 분기 노드가 줄기가 되고, 장에 이어진 문서가 오른쪽 가지로 붙는다. 지금은 노드를 손으로 놓으므로, 이 보기는 자동 배치가 생긴다는 뜻이다(분기 갈래도 줄기로 갈라짐).")


def _tcard(k):
    kind, cat, name, sub, icn = DOC[k]
    return f'<div class="nd-o"><div class="nd-pp{" torn" if kind == "event" else ""}"><span class="k">{cat}</span><b>{name}</b></div></div>'


def c_medal():
    """메달 노드 — 원형 메달 + 이름."""
    N = {
        "li": (70, 66, 80, 76, "c"), "ed": (218, 84, 90, 76, "c"), "ev": (150, 196, 90, 76, "c"),
        "pl": (60, 300, 80, 76, "c"), "tm": (236, 296, 80, 76, "c"), "ch": (116, 410, 90, 76, "c"),
        "br": (230, 424, 30, 30, "d"),
    }
    # 원 중심이 위쪽(메달 원)에 있도록 선은 원 둘레에서 끝
    C = {k: (v[0], v[1] - 12, 44, 44, "c") if v[4] == "c" else v for k, v in N.items()}
    E = [e for e in E0 if e[1] != "ft"]
    out = []
    for k, (x, y, w, h, sh) in N.items():
        kind, cat, name, sub, icn = DOC[k]
        if kind == "branch":
            out.append(f'<div class="nd-n" style="left:{x-15}px;top:{y-15}px;width:30px;height:30px">{_dia(30, "var(--sf)", "var(--ink2)", 1)}'
                       f'<span class="nd-bl" style="font-size:10px">{name}</span></div>')
            continue
        mid = f'<span class="rn">II</span>' if kind == "chapter" else ic(icn, 18, 1.4)
        nm = f"{sub} · {name}" if kind == "chapter" else name
        cc = "장" if kind == "chapter" else cat
        out.append(f'<div class="nd-n" style="left:{x-w/2}px;top:{y-12-22}px;width:{w}px;height:{h}px"><div class="nd-m"><span class="c">'
                   f'<i class="ring o2"></i>{mid}</span><b>{nm}</b><span>{cc}</span></div></div>')
    bd = f"""<div class="nd-bd">
  <div class="nd-spot o2"></div>
  {edges_svg(C, E, ends=False, pad=7)}{labels(C, E, "nd-lm", off={("ed", "ev"): (-14, 12), ("ev", "pl"): (-12, 12), ("ev", "tm"): (12, 12)})}{''.join(out)}
  <span class="nd-meta">노드 7 · 연결 6</span>
</div>"""
    body = f"""{top()}<div class="body" style="padding:0">{bd}</div>
<span class="fab ring">{ic('plus', 22)}</span>"""
    return phone(body, "vault", True, label="추리 보드 · 기억 금고 · 메달 노드",
                 sub="스킬 트리의 「원형 메달 + 이름」을 노드로. 종류는 메달 안 선 아이콘, 장은 로마 숫자. 메달 둘레 금 점선 고리 · 스포트라이트는 장식(o2). 잠김 · 단계 · 빛남 상태는 두지 않는다.")


def c_lilac():
    """라일락 선화 — 지금 고른 노드만 보라 한 점."""
    out = []
    for k in N0:
        kind, cat, name, sub, icn = DOC[k]
        pk = " pk" if k == "ed" else ""
        if kind == "branch":
            w = N0[k][2]
            out.append(_box(N0, k, f'<div class="nd-dia">{_dia(w, "var(--bg)", "var(--ln)", 1)}</div><span class="nd-bl" style="color:var(--ink2)">{name}</span>'))
            continue
        cl = " ch" if kind == "chapter" else (" ft" if kind == "foot" else "")
        nm = f'<i></i>{name}' if pk else name
        t = f'<b>{nm}</b>{cat}{" · " + sub if sub else ""}' if kind != "foot" else f"* {name}"
        if kind == "chapter":
            t = f'<b>{name}</b>장 · {sub}'
        out.append(_box(N0, k, f'<div class="nd-l{pk}{cl}">{t}</div>'))
    arch = ('<svg class="nd-arch o2" width="300" height="200" viewBox="0 0 300 200" style="opacity:.55" fill="none" stroke="currentColor" stroke-width=".8" aria-hidden="true">'
            + "".join(f'<path d="M{x} 200V96a30 30 0 0 1 60 0V200"/><path d="M{x+8} 200V100a22 22 0 0 1 44 0V200" opacity=".6"/>' for x in (-10, 70, 150, 230))
            + '<path d="M0 60H300M0 66H300" opacity=".7"/></svg>')
    bd = f"""<div class="nd-bd">
  {arch}
  {edges_svg(N0, E0, ends=False, cls=lambda e: "str" if "ed" in e[:2] else "")}{labels(N0, E0, "nd-ll")}{''.join(out)}
</div>"""
    body = f"""{top()}<div class="body" style="padding:0">{bd}</div>"""
    return phone(body, "lilac", False, label="추리 보드 · 라일락 선화 · 탈색 선화 위 보라 한 점",
                 sub="사고 공간처럼 카드도 선만 남기고 색을 뺀다. 지금 고른 노드(에드먼드 그레이)만 테가 짙어지고 이름 앞 보라 점 하나. 뒤 회랑 아치 선화는 장식(o2). 관계 라벨은 쪽지 대신 기울인 명조 글자.")


def c_orbit():
    """황동 · 천문 시계 — 가운데 문서 둘레 동심원 궤도."""
    cx, cy = 150, 250
    r1, r2 = 88, 128
    sats1 = [("li", -140, "의심"), ("ev", -40, "목격"), ("fa", 90, "소속"), ("ch", 180, "등장")]
    sats2 = [("pl", -62, "ev"), ("tm", 42, "ev"), ("ma", 140, "ch")]
    out, svg = [], []
    for k, a, lb in sats1:
        x, y = cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a))
        kind, cat, name, sub, icn = DOC[k]
        nm = sub if kind == "chapter" else name
        out.append(f'<span class="nd-sat" style="left:{_f(x)}px;top:{_f(y)}px"><span class="ri">{ic(icn, 12)}</span>{nm}</span>')
        sx, sy = cx + 50 * math.cos(math.radians(a)), cy + 50 * math.sin(math.radians(a))
        ex, ey = cx + (r1 - 14) * math.cos(math.radians(a)), cy + (r1 - 14) * math.sin(math.radians(a))
        svg.append(f'<path d="M{_f(sx)} {_f(sy)}L{_f(ex)} {_f(ey)}"/>')
        sa = math.sin(math.radians(a))
        lx, ly = cx + 64 * math.cos(math.radians(a)), cy + 64 * sa - (14 if abs(sa) < .3 else 0)
        out.append(f'<span class="nd-lm" style="left:{_f(lx)}px;top:{_f(ly)}px">{lb}</span>')
    for k, a, via in sats2:
        x, y = cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a))
        kind, cat, name, sub, icn = DOC[k]
        out.append(f'<span class="nd-sat far" style="left:{_f(x)}px;top:{_f(y)}px">{name}</span>')
    bd = f"""<div class="nd-bd">
  <div class="nd-dial o2" style="top:{cy}px">{astrolabe(284, hand=False)}</div>
  <div class="nd-orb" style="top:{cy}px;width:{2*r1}px;height:{2*r1}px"></div>
  <div class="nd-orb d2" style="top:{cy}px;width:{2*r2}px;height:{2*r2}px"></div>
  <svg class="nd-ed" width="300" height="520" aria-hidden="true">{''.join(svg)}</svg>
  <div class="nd-hub" style="top:{cy}px"><span>인물</span><b>에드먼드<br>그레이</b><span>이웃 4 · 두 칸 3</span></div>
  {''.join(out)}
</div>"""
    body = f"""{top()}
<div class="fx ai jb" style="padding:0 16px 4px;position:relative;z-index:4"><div class="seg" style="width:180px"><span class="on">이 문서 둘레</span><span>전체</span></div><span class="dim" style="font-size:10.5px">누르면 가운데로</span></div>
<div class="body" style="padding:0">{bd}</div>"""
    return phone(body, "brass", True, tag="(규칙 예외) 넓은 남색 면 · (흐름 변경) 「이 문서 둘레」 보기",
                 label="추리 보드 · 황동 진열장 · 천문 시계 궤도",
                 sub="메인 메뉴의 천문 시계 문자판을 보기로. 가운데 문서 둘레 첫 궤도 = 바로 이어진 문서(관계 라벨은 바퀴살 위), 둘째 점선 궤도 = 두 칸 떨어진 문서. 눈금 문자판은 장식(o2). 본문 블록의 「이 문서 둘레」 범위를 판에도 여는 셈이라 보기 전환이 하나 늘어난다.")


def c_quiet():
    """조용한 잉크 — 지금 앱에 가장 가깝게."""
    nodes = "".join(quiet(N0, k) for k in N0)
    bd = f"""<div class="nd-bd">
  {edges_svg(N0, E0, ends=False)}{labels(N0, E0, "nd-lp")}{nodes}
  <span class="nd-meta">노드 8 · 연결 7</span>
</div>"""
    body = f"""{top(fd=False)}<div class="body" style="padding:0">{bd}</div>
<span class="fab">{ic('plus', 22)}</span>"""
    return phone(body, "ink", False, label="추리 보드 · 조용한 잉크 · 지금 앱 그대로",
                 sub="장식 0. 문서 = 둥근 카드 + 분류 아이콘, 장 = 덜 둥근 모서리, 분기 = 마름모, 각주 = 점선, 관계 라벨 = 머리카락 선 알약. 게임에서 가져온 것은 없고, 다른 변형과 견주는 기준.")


# ═══════════════ 2. 고른 상태 · 잇는 중 ═══════════════
def _near(e):
    return "str" if "ev" in e[:2] else "dim"


def s_selected():
    nodes = "".join(quiet(N0, k, cls=("cnr" if k == "ev" else ("" if k in NEAR_EV else "dim")), sel=(k == "ev")) for k in N0)
    bd = f"""<div class="nd-bd">
  {edges_svg(N0, E0, ends=False, cls=_near)}{labels(N0, E0, "nd-lp", cls=lambda e: "" if "ev" in e[:2] else "dim")}{nodes}
</div>"""
    acts = [("wiki", "열기", ""), ("nodes", "연결", "pr"), ("note", "각주 달기", ""), ("x", "제거", "")]
    ah = "".join(f'<span class="{c}">{ic(i, 17)}{t}</span>' for i, t, c in acts)
    body = f"""{top(fd=False)}<div class="body" style="padding:0">{bd}</div>
<div class="nd-act"><div class="hd"><b>은 식기 도난</b><span>사건</span><span class="r">연결 4</span></div><div class="nd-acts">{ah}</div></div>"""
    return phone(body, "ink", True, label="고른 상태 · 조용한 잉크 어둡게 · 이어진 가지만 진하게",
                 sub="노드를 고르면 이어진 선 · 노드만 남고 나머지는 32%로 물러난다(빅토리아 게임 조사 16.2). 고른 노드는 네 모서리 금 꺾쇠. 아래 막대는 지금 앱 그대로 — 열기 · 연결(주) · 각주 달기 · 제거.")


def s_link_tap():
    N = N0
    connected = {"ed", "pl", "tm", "ch"}
    nodes = []
    for k in N:
        if k == "ev":
            nodes.append(paper(N, k, cls="cnr"))
        else:
            nodes.append(paper(N, k))
    tags = []
    for k in connected:
        x, y, w, h, _ = N[k]
        tags.append(f'<span class="nd-tg" style="left:{x}px;top:{y+h/2+3}px">연결됨</span>')
    cands = []
    for k in ("li", "br", "ft"):
        x, y, w, h, _ = N[k]
        cands.append(f'<span class="nd-cand" style="left:{_f(x+w/2)}px;top:{_f(y-h/2)}px">{ic("plus", 10, 2)}</span>')
    bd = f"""<div class="nd-bd sf">
  <div class="abs" style="inset:0;transform:translateY(36px)">{edges_svg(N, E0)}{labels(N, E0)}{''.join(nodes)}{''.join(tags)}{''.join(cands)}</div>
  <div class="nd-bn"><span class="f1">「은 식기 도난」과 이을 노드를 누르세요</span><span class="x">취소</span></div>
</div>"""
    body = f"""{top(fd=False)}<div class="body" style="padding:0">{bd}</div>"""
    return phone(body, "board", False, label="잇는 중 · 숯빛 단서판 밝게 · 누르고 누르기(지금 흐름)",
                 sub="「연결」을 누른 뒤 위 띠가 무엇과 잇는지 말하고, 이을 수 있는 노드 모서리에 원 「+」(게임의 빈 자리 문법)가 붙는다. 이미 이은 노드는 아래 「연결됨」. 판정 · 붉은 번쩍임 없음, 빈 곳을 누르면 취소.")


def s_link_drag():
    N = N0
    nodes = []
    for k in N:
        cl = "cnr" if k == "ev" else ("" if k in ("li",) else "dim")
        nodes.append(paper(N, k, cls=cl))
    # 고른 사건에서 손가락까지 점선
    (sx, sy), _ = seg(N, "ev", "li")
    fx, fy = 92, 82
    x, y, w, h, _ = N["li"]
    drag = (f'<svg class="nd-ed" width="300" height="520" aria-hidden="true"><g class="str dash"><path d="M{_f(sx)} {_f(sy)}L{fx} {fy}"/>'
            f'<circle cx="{_f(sx)}" cy="{_f(sy)}" r="2.6"/><circle cx="{fx}" cy="{fy}" r="3.4"/></g></svg>')
    hov = f'<span class="nd-hov" style="left:{x-w/2-3}px;top:{y-h/2-3}px;width:{w+6}px;height:{h+6}px"></span>'
    bd = f"""<div class="nd-bd">
  <div class="abs o2" style="left:50%;top:44%;transform:translate(-50%,-50%);color:var(--ink)">{use('sy-rose', 330, 330, style='opacity:.08')}</div>
  {edges_svg(N, E0, cls=lambda e: "dim")}{labels(N, E0, cls=lambda e: "dim")}{hov}{''.join(nodes)}{drag}
  <span class="nd-touch" style="left:{fx}px;top:{fy}px"></span>
  <div class="nd-bn" style="top:auto;bottom:12px"><span class="f1">놓을 노드 위에서 손을 떼세요</span><span class="x">취소</span></div>
</div>"""
    body = f"""{top(fd=False)}<div class="body" style="padding:0">{bd}</div>"""
    return phone(body, "board", True, tag="(흐름 변경) 끌어서 잇기",
                 label="잇는 중 · 숯빛 단서판 · 점선 끝이 손가락을 따라감",
                 sub="고른 노드 가장자리에서 끌면 끝에 원 달린 점선이 손가락을 따라가고, 손 밑 노드는 남보라 테(이어짐)로 「여기 놓임」을 알린다. 지금 앱은 「연결」 → 누르기라, 끌기를 더하면 흐름이 바뀐다. 빈 곳에 놓으면 선이 감겨 돌아감.")


def s_label():
    N = N0
    nodes = "".join(paper(N, k, cls=("" if k in ("li", "ed") else "dim")) for k in N)
    bd = f"""<div class="nd-bd">
  {edges_svg(N, E0, cls=lambda e: "str" if e[:2] == ("li", "ed") else "dim")}{labels(N, E0, cls=lambda e: "dim")}{nodes}
  <div class="nd-slip tornb" style="top:150px">
    <div class="hd">{ic('nodes', 13)}리안 → 에드먼드 그레이</div>
    <div class="fld">의심<i></i></div>
    <div class="chips"><span>스승</span><span>동료</span><span>가족</span><span>적</span><span>소속</span><span>원인</span></div>
    <div class="nt">위키 문서의 「관계」에도 같이 저장돼요.</div>
    <div class="bt"><span class="tx">선 삭제</span><span class="sv">저장</span></div>
  </div>
</div>"""
    kb = '<div class="nd-kb" aria-hidden="true">' + "".join(
        "<div>" + "<i></i>" * n + "</div>" for n in (10, 9, 9, 5)) + "</div>"
    body = f"""{top(fd=False)}<div class="body" style="padding:0">{bd}</div>{kb}"""
    return phone(body, "vault", False, label="관계 라벨 쪽지 · 기억 금고 밝게 · 선을 눌러 이름 고치기",
                 sub="선을 누르면 그 선만 남고 라벨 쪽지가 커져 그 자리에서 고친다(종이 · 아래 찢긴 가장자리). 입력 칸은 밑줄 하나 · 장식 0, 지금 앱의 추천 관계와 「선 삭제」(확인 창으로) 그대로.")


# ═══════════════ 3. 노드 노트(단서 보드) ═══════════════
MEMO = {
    "a": (92, 70, 140, 62, "r", "연회장 샹들리에", "은 장식 마흔여덟 개. 하나가 비어 있었다."),
    "b": (226, 168, 118, 54, "r", "에드먼드의 장갑", "왼쪽만 새것."),
    "c": (84, 214, 130, 100, "r", "회랑 창틀", "IMG"),
    "d": (208, 312, 140, 62, "r", "실버리움", "빛에 닿으면 굳는다는 말 — 출처 확인"),
    "e": (96, 396, 140, 62, "r", "세인트 클레어 거리 전당포", "주인은 왼손잡이."),
}
ME = [("a", "b"), ("a", "c"), ("c", "d"), ("b", "d"), ("d", "e")]


def _memo(k, cls="", fl=False):
    x, y, w, h, sh, t, s = MEMO[k]
    if s == "IMG":
        inner = f'<div class="nd-mc{" fl" if fl else ""}"><div class="im"></div><b>{t}</b><span class="s">공유받은 사진</span></div>'
    else:
        inner = f'<div class="nd-mc{" fl" if fl else ""}"><b>{t}</b><span class="s">{s}</span></div>'
    N = {kk: v[:5] for kk, v in MEMO.items()}
    return _box(N, k, inner, cls)


def n_quiet():
    N = {k: v[:5] for k, v in MEMO.items()}
    bd = f"""<div class="nd-bd">{edges_svg(N, ME, ends=False)}{''.join(_memo(k) for k in MEMO)}</div>"""
    body = f"""{top("왕궁 답사", fd=False, left="back", right=("list", "more"))}
<div class="nd-crumb">{ic('note', 12)}조사 수첩 · 단서 보드 · 카드 5</div>
<div class="body" style="padding:0">{bd}</div>
<span class="fab">{ic('plus', 22)}</span>"""
    return phone(body, "ink", False, label="단서 보드(노드 노트) · 조용한 잉크 · 메모 카드와 그냥 선",
                 sub="조사 수첩 안의 노드 캔버스. 카드는 메모(첫 줄이 제목), 선은 라벨 · 끝 장식 없는 머리카락 선 — 프로젝트 추리 보드와 한눈에 갈린다. 공유받은 사진 한 장도 카드가 된다.")


def n_vault():
    N = {k: v[:5] for k, v in MEMO.items()}
    tilt = {"a": "tilt1", "b": "tilt2", "c": "tilt3", "d": "tilt2", "e": "tilt1"}
    bd = f"""<div class="nd-bd">
  <div class="nd-spot o2" style="top:40%"></div>
  {edges_svg(N, ME, ends=False)}{''.join(_memo(k, tilt[k], fl=True) for k in MEMO)}
</div>"""
    body = f"""{top("왕궁 답사", fd=True, left="back", right=("more",))}
<div class="nd-crumb">조사 수첩 · 단서 보드</div>
<div class="body" style="padding:0">{bd}</div>
<span class="fab ring">{ic('plus', 22)}</span>"""
    return phone(body, "vault", True, label="단서 보드(노드 노트) · 기억 금고 · 허공에 뜬 종이",
                 sub="기억 금고의 검은 허공 + 스포트라이트(o2)에 메모 카드가 ±1° 기울어 떠 있다. 선은 그대로 가는 선. 판 전체가 먹이라 규칙 안(넓은 면 = 먹).")


# ═══════════════ 4. 본문 블록 「노드」 ═══════════════
def b_block():
    mn = [("me", 126, 84, "에드먼드 그레이", "me"), ("li", 36, 30, "리안", ""), ("ev", 202, 30, "은 식기 도난", ""),
          ("fa", 52, 142, "왕립 감찰원", ""), ("ch", 212, 142, "제2장", "ch")]
    lines = [(126, 84, 36, 30, "의심", 76, 50), (126, 84, 202, 30, "목격", 170, 50), (126, 84, 52, 142, "소속", 82, 118), (126, 84, 212, 142, "등장", 172, 118)]
    svg = "".join(f'<path d="M{a} {b}L{c} {d}"/>' for a, b, c, d, *_ in lines)
    lb = "".join(f'<span class="nd-ml" style="left:{x}px;top:{y}px">{t}</span>' for *_, t, x, y in lines if t)
    nds = "".join(f'<span class="nd-mn {c}" style="left:{x}px;top:{y}px">{t}</span>' for _, x, y, t, c in mn)
    blk = f"""<div class="nd-blk">
  <div class="hd">{ic('nodes', 14)}추리 보드 · 이 문서 둘레</div>
  <div class="mm"><svg class="nd-ed" width="252" height="170" aria-hidden="true">{svg}</svg>{lb}{nds}</div>
  <div class="op">{ic('share', 15)}추리 보드에서 열기</div>
</div>"""
    body = f"""<div class="top"><span class="ib">{ic('back')}</span><span class="t"></span><span class="ib">{ic('star')}</span><span class="ib">{ic('lock')}</span><span class="ib">{ic('more')}</span></div>
<div class="body">
  <div class="nd-wh"><span class="av">에</span><div><b>에드먼드 그레이</b><span>인물 · 왕립 감찰원 › 왕궁 집사</span></div></div>
  <div style="margin:-2px 0 12px">{rule('end', cls='o2')}</div>
  <p class="nd-p">왕궁에서 서른 해를 일한 집사. 연회가 끝난 밤 마지막으로 <a>은 식기</a>를 센 사람이다.</p>
  {blk}
  <p class="nd-p">감찰원 조사관 <a>리안</a>은 그의 말이 너무 가지런하다고 적었다.</p>
</div>"""
    return phone(body, "book", False, label="본문 블록 「노드」 · 동화책 · 왕궁 밝게 · 읽기 전용 창",
                 sub="위키 문서 안 작은 창(이 문서 둘레). 이 문서만 먹으로 채우고 이웃은 머리카락 선 알약, 관계 라벨은 작게. 장식은 문서 머리 금 괘선(o2)뿐, 창은 장식 0. 창을 눌러도 맵은 바뀌지 않고 아래 「추리 보드에서 열기」로만 간다.")


# ═══════════════ 5. 펼친 화면 ═══════════════
def w_board():
    nodes = []
    for k in N0:
        if k == "ev":
            nodes.append(paper(N0, k, cls="cnr"))
        else:
            nodes.append(paper(N0, k, cls=("" if k in NEAR_EV else "dim"), new=(k == "tm")))
    board = f"""<div class="sc">{edges_svg(N0, E0, cls=_near)}{labels(N0, E0, cls=lambda e: "" if "ev" in e[:2] else "dim")}{''.join(nodes)}</div>"""
    dests = [("home", "개요", ""), ("pen", "원고", ""), ("nodes", "추리 보드", "on"), ("wiki", "위키", "")]
    pan = "".join(f'<span class="ds {c}">{ic(i, 15)}{t}</span>' for i, t, c in dests)
    docs = "".join(f'<span class="dc">{t}</span>' for t in ("제1장 · 초대장", "제2장 · 연회 다음 날", "에드먼드 그레이", "은 식기 도난"))
    rel = [("person", "에드먼드 그레이", "인물", "목격"), ("place", "동쪽 회랑", "장소", "현장"), ("term", "실버리움", "용어", "증거물"), ("scroll", "연회 다음 날", "제2장", "등장")]
    rows = "".join(f'<div class="row"><span class="ri" style="width:22px">{ic(i, 15)}</span><div class="rt"><b>{n}</b><span>{c}</span></div>'
                   f'<span class="rl">{r}</span></div>' for i, n, c, r in rel)
    body = f"""<div class="nd-w">
  <div class="nd-pan"><div class="pj">은빛 궁전의 밤</div>{pan}<div class="cp">문서</div>{docs}</div>
  <div class="nd-mid">{top(fd=True, left="search", right=("list", "more"))}<div class="bdw nd-bd sf" style="position:relative">{board}</div>
    <span class="fab" style="right:14px;bottom:14px;width:44px;height:44px">{ic('plus', 20)}</span></div>
  <div class="nd-side"><span class="k">사건 · 연회 다음 날 아침</span><h4>은 식기 도난</h4>
    <p>왕궁 연회 다음 날 아침, 식기장의 은 식기 한 벌이 비어 있었다.</p>
    <div class="fx ai jb" style="margin-top:6px"><span class="capk">연결 4</span></div>
    <div class="list">{rows}</div>
    <span class="btn mtop" style="width:100%">열기</span>
  </div>
</div>"""
    return wide(body, "board", False, label="펼친 화면 · 숯빛 단서판 밝게 · 넓은 판 + 오른쪽 고른 문서 요약",
                sub="왼쪽 사이드 패널은 늘 보이고, 가운데 흰 종이 판, 오른쪽에 고른 문서의 분류 · 한 줄 소개 · 연결 목록(관계 라벨 알약)과 주 단추 「열기」. 지금 앱의 「노드를 누르면 여기에 제목과 연결이 보여요」 칸을 종이 판 문법으로.")


SECTIONS = [
    {"id": "nd-canvas", "title": "추리 보드 — 노드 캔버스",
     "lede": "프로젝트의 장 · 위키 문서를 관계도로 본다. 하는 일 = 문서 사이 관계를 보고 잇기, 주 단추 = 오른쪽 아래 + 「노드 추가」.",
     "items": [c_quiet(), c_paper(), c_tree(), c_medal(), c_lilac(), c_orbit()],
     "notes": """<p class="d">조용한 잉크가 지금 앱의 기준이고, 흰 종이 판이 조사(장소법 「한적함」 · 「서로 다르게」)를 가장 곧게 옮긴 안이다 — 종류를 색이 아니라 외곽 모양으로 가른다.</p>
<p class="d">나무 흐름도와 천문 시계는 <b>보기 방식</b>이 바뀐다(자동 배치 · 「이 문서 둘레」 보기). 마음에 들면 화면을 늘리는 대신 하나만 골라 기존 「목록으로 보기」 자리를 대신하게 할지 정해야 한다.</p>
<p class="d">메달 노드는 작은 화면에서 실루엣이 가장 굵게 읽히지만(Ghost Trick 원리) 글이 메달 밖으로 나가 판이 넓어진다. 라일락 선화는 고른 표시가 금 꺾쇠 대신 보라 점이라 다른 화면과 규칙이 갈린다.</p>"""},
    {"id": "nd-state", "title": "고른 상태 · 잇는 중",
     "lede": "노드를 골라 열거나 잇는다. 주 단추 = 「연결」. 판정 없이, 자리를 알려 주는 모양만.",
     "items": [s_selected(), s_link_tap(), s_link_drag(), s_label()],
     "notes": """<p class="d">고른 노드 = 네 모서리 금 꺾쇠, 이어진 가지만 진하게 · 나머지 32%. 꺾쇠는 잘린 종이(찢김 · 박공) 바깥 틀에 달아 모양을 가리지 않는다.</p>
<p class="d">잇기는 지금 흐름(누르고 누르기)에 원 「+」만 더한 안과, 끌어서 잇는 안(흐름 변경)을 나란히 둔다. 둘 다 빨강 · 흔들림 · 소리 없음. 끌기 안은 손 밑 노드만 남보라 테.</p>
<p class="d">관계 라벨은 쪽지가 커져 그 자리에서 고친다. 관계에 「확정 / 메모」 같은 상태는 두지 않는다 — 선 종류는 한 판 안에서 하나(점선은 잇는 중 · 각주에만).</p>"""},
    {"id": "nd-notes", "title": "단서 보드 — 조사 수첩의 노드 노트",
     "lede": "프로젝트에 넣기 전 메모를 카드로 놓고 그냥 선으로 묶는다. 주 단추 = + 「메모 카드 올리기」.",
     "items": [n_quiet(), n_vault()],
     "notes": """<p class="d">프로젝트 추리 보드와 섞이지 않게 선에 라벨 · 끝 원을 달지 않고, 카드는 모두 같은 메모 모양(첫 줄이 제목)이다.</p>"""},
    {"id": "nd-block", "title": "본문 블록 「노드」 — 위키 문서 안 읽기 전용 창",
     "lede": "위키 문서 안에서 이 문서 둘레 관계를 본다. 주 단추 = 「추리 보드에서 열기」.",
     "items": [b_block()],
     "notes": """<p class="d">창 안은 보기만 한다(누르거나 끌어도 맵은 그대로). 범위 이름(이 문서 둘레 · 다른 노드 둘레 · 추리 보드 전체)은 머리 한 줄에.</p>"""},
    {"id": "nd-wide", "title": "추리 보드 — 펼친 화면",
     "lede": "넓은 판에서 고르고, 오른쪽에서 고른 문서를 읽는다. 주 단추 = 「열기」.",
     "items": [w_board()]},
]
