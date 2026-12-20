"""2판 정밀 시안 — 추리 보드 「단서판」 (접두사 hb-).

본보기 화면: 깊이 부품(depth.py)을 모두 쓴다. 다른 정밀 시안 모듈이 이 수준을 따른다.
참고안: 실버 팰리스 출시판 단서판(숯빛 판 · 장미창 · 흰 테 사진 · 찢긴 쪽지 · 끝 원 점선 · 「+」 액자 칸 · 「?」 칸),
게임뷰 사진 V12(블라인드 빛이 드는 방), 17173 평 「양피지 질감 · 금속 조각 테두리」, 리버스:1999 「딱딱한 종이 관성」.
"""
from base import ic, phone, wide, star4, medal, use, rose_window, astrolabe
from depth import layer, dust, cone, pool, lsflow, xp_button, lay_table

PREFIX = "hb-"

CSS = r"""
.hb .scr{background:transparent}
.hb-felt{background:radial-gradient(120% 70% at 50% 108%,light-dark(rgba(70,60,40,.10),rgba(0,0,0,.45)),transparent 60%),
  var(--grain,none) 0 0/90px 90px,var(--grain,none) 40px 30px/140px 140px}
.hb-rose{position:absolute;left:50%;top:47%;width:430px;height:430px;margin:-215px 0 0 -215px;color:light-dark(#3a3a44,#d8d4c8);opacity:.075}
.lt .hb-rose{opacity:.11}
.hb-astro{position:absolute;left:50%;top:47%;width:210px;height:210px;margin:-105px 0 0 -105px;color:var(--mk);opacity:.16}
.hb-c{position:absolute}
.hb-c .k{font-size:8.5px;letter-spacing:.06em;color:color-mix(in srgb,var(--ppi) 55%,transparent);margin-bottom:1px}
.hb-c b{display:block;font:600 12.5px/1.25 var(--fsr);color:var(--ppi)}
.hb-c small{display:block;font-size:9.5px;line-height:1.35;color:color-mix(in srgb,var(--ppi) 70%,transparent);margin-top:2px}
.hb-c .ppr{position:relative;padding:8px 10px 9px}
.hb-ph .img svg{position:absolute;left:50%;top:56%;translate:-50% -50%;color:#8f8d86}
.hb-ph .img{background:radial-gradient(90% 70% at 40% 30%,#4a4a52,#1e1e23)}
.hb-ph .img::after{content:"";position:absolute;inset:0;background:linear-gradient(160deg,rgba(255,255,255,.14),transparent 40%)}
.hb-lbl{position:absolute;font:500 9px/1 var(--fs);padding:3px 6px 3px;background:var(--pp);color:var(--ppi);box-shadow:var(--e0);rotate:-3deg;z-index:2}
.hb-new{position:absolute;right:-6px;top:-7px;filter:drop-shadow(0 0 3px color-mix(in srgb,var(--lk) 60%,transparent))}
.hb-slot{position:absolute;border-radius:3px;display:grid;place-items:center;color:var(--ink2);font-size:10px;
  background:light-dark(rgba(0,0,0,.035),rgba(0,0,0,.28));box-shadow:inset 1.5px 3px 6px var(--shd),inset 0 0 0 .5px var(--shc),0 .5px 0 var(--hi)}
.hb-slot.fr::before{content:"";position:absolute;inset:-5px;border:1px solid color-mix(in srgb,var(--mk) 60%,transparent);border-radius:4px;
  box-shadow:0 0 0 2.5px color-mix(in srgb,var(--mk) 10%,transparent),0 0 0 3px color-mix(in srgb,var(--mk) 35%,transparent)}
.hb-slot.fr .pl{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;border:1px dashed color-mix(in srgb,var(--ink2) 70%,transparent)}
.hb-slot.q{font:400 24px/1 var(--fl);color:color-mix(in srgb,var(--ink) 45%,transparent)}
.hb-top{position:absolute;left:0;right:0;top:24px;height:46px;display:flex;align-items:center;gap:4px;padding:0 6px;z-index:20;
  background:linear-gradient(var(--bg) 30%,color-mix(in srgb,var(--bg) 0%,transparent))}
.hb-top .t{flex:1;font:400 19px/1 var(--fd);letter-spacing:.01em}
.hb-top .ib{width:38px;height:38px;display:grid;place-items:center}
.hb-plate{position:absolute;left:0;right:0;width:max-content;margin:0 auto;top:76px;z-index:4;padding:4px 14px 5px;display:flex;align-items:center;gap:7px;white-space:nowrap;
  font:500 10px/1 var(--fs);color:var(--ink2);background:color-mix(in srgb,var(--bg) 70%,var(--sf));--er:3px}
.hb-plate b{font:400 12px/1 var(--fd);color:var(--ink);letter-spacing:.02em}
.hb-tray{position:absolute;left:0;right:0;bottom:0;height:112px;z-index:18;padding:10px 12px 0;
  background:linear-gradient(light-dark(rgba(255,255,255,.4),rgba(255,255,255,.04)),transparent 30%),color-mix(in srgb,var(--bg) 82%,#000);
  box-shadow:0 -1px 0 color-mix(in srgb,var(--mk) 45%,transparent),0 -2px 0 light-dark(rgba(0,0,0,.05),rgba(0,0,0,.6)),0 -18px 26px -16px var(--shd)}
.hb-tray .lip{position:absolute;left:0;right:0;top:0;height:5px;background:repeating-linear-gradient(90deg,transparent 0 2px,rgba(255,255,255,.035) 2px 3px)}
.hb-tray .row{display:flex;align-items:center;gap:8px;height:28px;font-size:10px;color:var(--ink2)}
.hb-tray .zoom{flex:1;height:2px;background:var(--ln);position:relative;border-radius:1px}
.hb-tray .zoom i{position:absolute;left:44%;top:50%;width:11px;height:11px;margin:-5.5px;border-radius:50%;background:var(--bg);box-shadow:0 0 0 1px var(--ink2),0 2px 3px var(--shd)}
.hb-tray .drop{height:26px;padding:0 13px;display:inline-flex;align-items:center;font-size:10.5px;color:var(--ink);border:1px solid var(--ln);
  clip-path:polygon(7px 0,calc(100% - 7px) 0,100% 50%,calc(100% - 7px) 100%,7px 100%,0 50%)}
.hb-tray .cards{position:relative;height:56px}
.hb-tray .hint{position:absolute;right:4px;top:30px;font-size:9.5px;color:var(--ink2)}
.hb .fab{bottom:124px;right:14px}
.hb-tray .cards .hb-c .ppr{padding:6px 9px 7px}
.hb-ok{position:absolute;opacity:0;scale:.4;rotate:-45deg;transition:opacity .24s var(--e-dec),scale .24s var(--e-dec),rotate .24s var(--e-dec);z-index:6}
.ph.solved .hb-ok{opacity:1;scale:1;rotate:0deg}
.hb-pend{opacity:1;transition:opacity .3s}.ph.solved .hb-pend{opacity:0}
.hb-lsnew{opacity:0;transition:opacity .5s .1s}.ph.solved .hb-lsnew{opacity:1}
.hb .sh.lift.up{filter:drop-shadow(0 .5px 0 var(--shd)) drop-shadow(8px 22px 16px var(--shd))}
/* 햇빛 블라인드(밝은 판) */
.hb-blind{position:absolute;inset:-10% -30%;pointer-events:none;rotate:-24deg;mix-blend-mode:soft-light;filter:blur(5px);
  background:repeating-linear-gradient(0deg,rgba(255,248,226,.95) 0 15px,transparent 15px 29px);
  mask:linear-gradient(100deg,transparent 18%,#000 40%,#000 62%,transparent 86%)}
/* 고른 상태: 사고 공간식 탈색 */
.hb-sel .dim{filter:grayscale(1) brightness(light-dark(1.06,.55)) contrast(.85);opacity:.55;transition:filter .3s,opacity .3s}
.hb-brk{position:absolute;inset:-7px;pointer-events:none}
.hb-brk i{position:absolute;width:9px;height:9px;border:1.5px solid var(--mk)}
.hb-brk i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0}.hb-brk i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0}
.hb-brk i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0}.hb-brk i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0}
.hb-peek{position:absolute;left:8px;right:8px;bottom:8px;z-index:19;border-radius:14px 14px 10px 10px;padding:12px 14px 12px;background-color:var(--pp);color:var(--ppi);box-shadow:var(--e3)}
.hb-peek .ttl{display:flex;align-items:baseline;gap:6px}.hb-peek .ttl b{font:400 17px/1.1 var(--fd)}.hb-peek .ttl span{font-size:10px;color:color-mix(in srgb,var(--ppi) 60%,transparent)}
.hb-peek .rl{height:1px;margin:7px 0 8px;background:linear-gradient(90deg,var(--mk),color-mix(in srgb,var(--mk) 0%,transparent))}
.hb-peek .rels{display:flex;flex-wrap:wrap;gap:5px}.hb-peek .rels span{font-size:9.5px;padding:3px 8px;border-radius:10px;border:1px solid color-mix(in srgb,var(--ppi) 18%,transparent)}
.hb-peek .acts{display:flex;justify-content:space-between;margin-top:10px;font-size:10px}
.hb-peek .acts span{display:flex;flex-direction:column;align-items:center;gap:3px;width:25%}
.hb-peek .grab{width:30px;height:3px;border-radius:2px;margin:-4px auto 8px;background:color-mix(in srgb,var(--ppi) 25%,transparent)}
.hb-reset{font-size:11px;margin-top:6px;padding:2px 10px;border-radius:10px;border:1px solid var(--line,#ccc);background:none;cursor:pointer}
/* 펼친 화면 */
.hb-doc{position:absolute;right:0;top:0;bottom:0;width:236px;z-index:12;padding:44px 18px 16px;background-color:var(--pp);color:var(--ppi);
  box-shadow:-1px 0 0 color-mix(in srgb,var(--mk) 40%,transparent),-14px 0 30px -18px var(--shd)}
.hb-doc .k{font-size:9px;letter-spacing:.08em;color:color-mix(in srgb,var(--ppi) 55%,transparent)}
.hb-doc h4{margin:2px 0 6px;font:400 22px/1.15 var(--fd)}
.hb-doc p{font:400 11px/1.65 var(--fsr);margin:0 0 8px}
.hb-doc .por{float:right;width:62px;height:76px;margin:0 0 6px 10px;border-radius:31px 31px 4px 4px;background:radial-gradient(80% 60% at 40% 30%,#55555e,#1e1e23);position:relative}
"""


# ───────── 조각 ─────────
def photo(x, y, w, name, rot=0, pin="#8E2A35", z=3, extra="", cls="", attrs=""):
    return (f'<div class="hb-c hb-ph {cls}" style="left:{x}px;top:{y}px;width:{w}px;rotate:{rot}deg" {attrs}>'
            f'<i class="pin" style="left:{w / 2 - 4}px;top:-3px;--pc:{pin}"></i>'
            f'<div class="ppr photo" style="position:relative"><span class="img">{ic("person", int(w * .46), 1)}</span><span class="cpt">{name}</span></div>{extra}</div>')


def note(x, y, w, kind, title, small="", rot=0, fix="pin", z=3, extra="", cls="", attrs=""):
    fx = {"pin": f'<i class="pin" style="left:{w / 2 - 4}px;top:-3px"></i>',
          "tape": f'<i class="tape" style="left:{w / 2 - 21}px;top:-7px;rotate:{-rot * 1.5 - 4}deg"></i>',
          "clip": f'<i class="clip" style="left:12px;top:-10px"></i>', "": ""}[fix]
    return (f'<div class="hb-c sh {cls}" style="left:{x}px;top:{y}px;width:{w}px;rotate:{rot}deg" {attrs}>'
            f'<div class="ppr torn" style="position:relative"><div class="k">{kind}</div><b>{title}</b>{f"<small>{small}</small>" if small else ""}</div>{fx}{extra}</div>')


def links_svg(segs, w=300, h=620, col="color-mix(in srgb,var(--ink) 55%,transparent)", dash="2 3.5"):
    out = ""
    for (x1, y1, x2, y2) in segs:
        out += (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1" stroke-dasharray="{dash}"/>'
                f'<circle cx="{x1}" cy="{y1}" r="2.4" fill="var(--bg)" stroke="{col}"/><circle cx="{x2}" cy="{y2}" r="2.4" fill="var(--bg)" stroke="{col}"/>')
    return (f'<svg viewBox="0 0 {w} {h}" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible" aria-hidden="true">'
            f'<g style="filter:drop-shadow(1px 2px 1px var(--shc))">{out}</g></svg>')


def top(title="추리 보드"):
    return (f'<div class="hb-top" data-z style="--z:5"><span class="ib">{ic("menu")}</span><span class="t">{title}</span>'
            f'<span class="ib">{ic("list", 19)}</span><span class="ib">{ic("more")}</span></div>')


def tray(cards=""):
    return (f'<div class="hb-tray" data-z style="--z:5" data-zl="z5 조작 · 단서 쟁반"><i class="lip"></i>'
            f'<div class="row">{ic("search", 13)}<div class="zoom"><i></i></div><span class="drop">문서 놓기</span></div>'
            f'<div class="cards">{cards}</div></div>')


SEGS = [(59, 178, 136, 238), (232, 172, 182, 236), (128, 292, 74, 352)]


def board_dark():
    deco = (f'<div class="hb-rose slow">{use("sy-rose", 430, 430)}</div>'
            f'<div class="hb-astro slow r">{astrolabe(210, hand=False)}</div>')
    light = cone("24%", "150%", "92%", "22deg", "rgba(255,226,180,.12)") + pool("40%", "60%", "110%", "40%", "rgba(255,226,180,.05)") + dust(30, .3, .7, "255,236,205")
    cards = (photo(20, 112, 78, "리안 | 탐정", -3.5)
             + photo(196, 100, 80, "에드먼드 | 집사", 2.5, pin="#3A4A8C")
             + note(96, 214, 112, "사건", "은 식기 도난", "왕궁 연회 다음 날 아침", -1.2, "tape")
             + note(22, 344, 96, "장소", "동쪽 회랑", "", 1.8, "pin", extra=f'<span class="hb-new">{star4(13)}</span>')
             + f'<div class="hb-lbl" style="left:182px;top:196px">의심</div>'
             + f'<div class="hb-slot fr" data-slot="s1" style="left:178px;top:344px;width:98px;height:62px"><span class="pl">{ic("plus", 13)}</span></div>'
             + f'<span class="hb-ok" style="left:262px;top:334px">{star4(16, fill="var(--mk)")}</span>'
             + '<div class="hb-slot q" style="left:120px;top:446px;width:66px;height:46px">?</div>')
    lines = (links_svg(SEGS) + lsflow("M59 178 L136 238", 2.2, dots=1, end=False) + lsflow("M232 172 L182 236", 2.6, dots=1, end=False)
             + f'<div class="hb-pend">{links_svg([(178, 262, 214, 340)], dash="1.5 4")}</div>'
             + f'<div class="hb-lsnew">{lsflow("M178 262 L224 352", 1.8, dots=2, end=False)}</div>')
    tray_cards = (note(14, 2, 92, "용어", "실버리움", "액체 상태 은", -2.5, "", cls="lift", attrs='data-drag data-ok="s1"')
                  + note(116, 8, 84, "단서", "식기장 자물쇠", "", 3, "", cls="lift dim2", attrs="data-drag"))
    plate = f'<div class="hb-plate engr brush" data-z style="--z:4" data-zl="z4 금속 · 음각 이름판">{medal(10)}<b>제2장</b><span>연회 다음 날</span>{medal(10)}</div>'
    body = (layer('<div class="hb-felt" style="position:absolute;inset:0"></div>', 0, "z0 바탕 판 · 숯빛 펠트 + 결")
            + layer(deco, 1, "z1 무대 장식 · 장미창 · 천문 고리(180초 한 바퀴)")
            + layer(light, 2, "z2 빛 · 스탠드 원뿔 + 먼지 30")
            + layer(lines, 2.5, "z2.5 잇기 · 끝 원 점선 + LS 흐름")
            + layer(cards, 3, "z3 종이 · 사진 · 쪽지 · 핀 · 테이프")
            + plate + top() + tray(tray_cards)
            + f'<span class="fab" data-z style="--z:5">{ic("plus", 22)}</span>')
    f = phone(body, "board", True, cls="hb", label="추리 보드 · 숯빛 단서판 — 정밀 시안",
              sub="쟁반의 「실버리움」을 「+」 액자 칸으로 끌어 놓아 보세요 — 스프링으로 맞물리고 LS 흐름이 새 선을 따라 흐릅니다. 휴대폰 위에서 포인터를 움직이면 층이 깊이만큼 따라옵니다(앱: 기기 기울기).")
    return f.replace('class="ph ', 'class="ph live ', 1).replace('<figure class="pf hb">', f'<figure class="pf hb">{xp_button()}', 1).replace("</figcaption>", '<button type="button" class="hb-reset" data-reset>처음으로</button></figcaption>', 1)


def board_light():
    deco = f'<div class="hb-rose slow">{use("sy-rose", 430, 430)}</div>'
    light = '<div class="hb-blind"></div>' + dust(22, .6, .9, "255,246,220")
    cards = (photo(20, 112, 78, "리안 | 탐정", -3.5)
             + photo(196, 100, 80, "에드먼드 | 집사", 2.5, pin="#3A4A8C")
             + note(96, 214, 112, "사건", "은 식기 도난", "왕궁 연회 다음 날 아침", -1.2, "tape")
             + note(22, 344, 96, "장소", "동쪽 회랑", "", 1.8, "pin", extra=f'<span class="hb-new">{star4(13)}</span>')
             + f'<div class="hb-lbl" style="left:182px;top:196px">의심</div>'
             + note(180, 344, 96, "용어", "실버리움", "액체 상태 은", 0, "clip")
             + '<div class="hb-slot q" style="left:120px;top:446px;width:66px;height:46px">?</div>')
    lines = links_svg(SEGS + [(178, 262, 214, 340)]) + lsflow("M178 262 L214 340", 2.2, dots=1, end=False)
    plate = f'<div class="hb-plate engr brush" data-z style="--z:4">{medal(10)}<b>제2장</b><span>연회 다음 날</span>{medal(10)}</div>'
    body = (layer('<div class="hb-felt" style="position:absolute;inset:0"></div>', 0, "z0 리넨 판")
            + layer(deco, 1, "z1 장미창") + layer(light, 2, "z2 블라인드 햇빛 + 먼지")
            + layer(lines, 2.5, "z2.5 잇기") + layer(cards, 3, "z3 종이")
            + plate + top() + tray("") + f'<span class="fab" data-z style="--z:5">{ic("plus", 22)}</span>')
    f = phone(body, "board", False, cls="hb", label="추리 보드 · 밝은 리넨 판 · 블라인드 햇빛",
              sub="밝은 테마는 숯빛 대신 리넨 판. 빛은 창 블라인드 줄무늬(게임 사진 V12)가 판 위로 비스듬히 — 소프트 라이트로 종이 결만 밝힘. 먼지는 햇빛 줄 안에서만.")
    return f.replace('class="ph ', 'class="ph live ', 1).replace('<figure class="pf hb">', f'<figure class="pf hb">{xp_button()}', 1)


def board_select():
    brk = '<span class="hb-brk"><i></i><i></i><i></i><i></i></span>'
    deco = f'<div class="hb-rose slow">{use("sy-rose", 430, 430)}</div>'
    light = cone("50%", "90%", "70%", "14deg", "rgba(220,226,255,.16)") + dust(24, .5, .5)
    cards = (photo(20, 112, 78, "리안 | 탐정", -3.5)
             + photo(196, 100, 80, "에드먼드 | 집사", 2.5, pin="#3A4A8C")
             + note(96, 210, 112, "사건", "은 식기 도난", "왕궁 연회 다음 날 아침", 0, "tape", cls="e2", extra=brk)
             + note(22, 344, 96, "장소", "동쪽 회랑", "", 1.8, "pin", cls="dim")
             + f'<div class="hb-lbl" style="left:182px;top:196px">의심</div>'
             + '<div class="hb-slot q dim" style="left:150px;top:300px;width:66px;height:46px">?</div>')
    lines = (f'<div class="dim">{links_svg([SEGS[2]])}</div>' + links_svg(SEGS[:2])
             + lsflow("M59 178 L136 238", 1.6, dots=2, end=False) + lsflow("M232 172 L182 236", 1.9, dots=2, end=False))
    peek = (f'<div class="hb-peek paper" data-z style="--z:5" data-zl="z5 문서 요약 쪽지"><div class="grab"></div><div class="ttl"><b>은 식기 도난</b><span>사건 · 연결 3</span></div><div class="rl"></div>'
            f'<div class="rels"><span>리안 — 조사</span><span>에드먼드 — 의심</span><span>동쪽 회랑 — 현장</span></div>'
            f'<div class="acts"><span>{ic("book", 16)}열기</span><span>{ic("nodes", 16)}연결</span><span>{ic("pen", 16)}각주 달기</span><span>{ic("x", 16)}제거</span></div></div>')
    body = (layer('<div class="hb-felt" style="position:absolute;inset:0"></div>', 0)
            + layer(deco, 1) + layer(light, 2) + layer(lines, 2.5) + layer(cards, 3) + top() + peek)
    f = phone(body, "board", True, cls="hb hb-sel", label="고른 상태 · 사고 공간식 탈색 + 이어진 선만 LS 흐름",
              sub="고른 문서는 들림 e2 + 네 모서리 금 꺾쇠, 위에서 스포트라이트. 이어진 문서는 그대로, 나머지는 탈색 · 55%. 이어진 선에만 LS 빛 점이 두 개씩 흐름. 아래 쪽지 = 요약 · 주 동작 넷.")
    return f.replace('class="ph ', 'class="ph live ', 1).replace('<figure class="pf hb hb-sel">', f'<figure class="pf hb hb-sel">{xp_button()}', 1)


def board_wide():
    deco = f'<div class="hb-rose slow" style="left:36%;top:52%">{use("sy-rose", 430, 430)}</div>'
    light = cone("30%", "80%", "100%", "20deg", "rgba(255,226,180,.12)") + dust(30, .3, .5, "255,236,205")
    cards = (photo(40, 70, 78, "리안 | 탐정", -3.5)
             + photo(250, 60, 80, "에드먼드 | 집사", 2.5, pin="#3A4A8C")
             + note(130, 170, 112, "사건", "은 식기 도난", "왕궁 연회 다음 날 아침", -1.2, "tape", cls="e2")
             + note(40, 300, 96, "장소", "동쪽 회랑", "", 1.8, "pin")
             + note(250, 296, 96, "용어", "실버리움", "액체 상태 은", -1, "clip"))
    lines = (links_svg([(79, 136, 170, 196), (290, 132, 220, 194), (150, 246, 88, 306), (210, 246, 296, 302)], 640, 460)
             + lsflow("M79 136 L170 196", 2.2, 640, 460, end=False) + lsflow("M210 246 L296 302", 2.4, 640, 460, end=False))
    doc = (f'<aside class="hb-doc paper" data-z style="--z:4" data-zl="z4 문서 판(양피지)"><div class="k">사건 · 제2장</div><h4>은 식기 도난</h4>'
           f'<div style="height:1px;background:linear-gradient(90deg,var(--mk),transparent);margin:0 0 10px"></div><span class="por"></span>'
           f'<p>연회가 끝난 다음 날 아침, 식기장의 은 식기 열두 벌 가운데 넷이 사라졌다. 자물쇠는 잠겨 있었다.</p>'
           f'<p>집사 에드먼드가 마지막으로 셌다고 진술했다.</p></aside>')
    body = (layer('<div class="hb-felt" style="position:absolute;inset:0"></div>', 0) + layer(deco, 1) + layer(light, 2)
            + f'<div style="position:absolute;left:0;top:0;bottom:0;right:236px">{layer(lines, 2.5)}{layer(cards, 3)}</div>' + doc
            + f'<div class="hb-top" style="top:0;right:236px"><span class="ib">{ic("menu")}</span><span class="t">추리 보드</span><span class="ib">{ic("more")}</span></div>')
    f = wide(body, "board", True, label="펼친 화면 · 판 + 오른쪽 양피지 문서",
             sub="판은 왼쪽에서 그대로 돌고, 고른 문서가 오른쪽 양피지 판에 열림. 문서 판은 판보다 한 층 위(z4) — 왼쪽 가장자리에 금 선 한 줄과 판 쪽으로 드리우는 그림자.")
    return f.replace('class="ph ', 'class="ph live hb ', 1)


LAYERS = [
    ("z0 바탕 판", "숯빛 펠트 #151518 + 결 두 겹(90 · 140px, 15/255)", "빛 하나 — 왼쪽 위 30°, 감쇠 원 · 가장자리 비네팅 70px", "없음", "<code>Modifier.background</code> + 결 비트맵 <code>ShaderBrush(ImageShader, REPEAT)</code>"),
    ("z1 무대 장식", "장미창 430px(9%) · 천문 고리(금 16%)", "판에 새긴 선(위 밝음 · 아래 어둠 1px)", "180초 · 240초에 한 바퀴(거꾸로)", "<code>graphicsLayer { rotationZ }</code> — 비용 A"),
    ("z2 빛", "스탠드 원뿔(따뜻한 흰 12%) · 빛 웅덩이 · 먼지 30", "스크린 섞기, 6px 흐림", "먼지 위로 6–18px/초, 원뿔 밖은 안 보임", "원뿔 = <code>Brush.sweepGradient</code> · 먼지 = <code>Canvas</code> 점 30개(비용 A–B)"),
    ("z2.5 잇기", "끝 원 점선 1px · LS 청", "선도 그림자 1px", "LS 빛 점 1개 / 2.2초, 고르면 2개", "<code>PathMeasure.getPosition</code> + <code>drawCircle</code>, 번짐은 <code>BlurMaskFilter</code>"),
    ("z3 종이", "사진(흰 테 6/18px) · 찢긴 쪽지 · 핀 · 테이프 · 클립, 섬유 결", "들림 e1(4겹) · 들면 e3 + 1.045배 · 두께 아래 1px", "놓을 때 스프링 0.42초(넘침 6%)", "<code>graphicsLayer { shadowElevation; scaleX/Y; rotationZ }</code> + <code>spring(0.55, 800)</code>"),
    ("z4 금속", "음각 이름판 — 금 머리카락 선 두 줄 + 안쪽 그림자 + 솔결", "광택 그라디언트 없음", "없음", "<code>drawRoundRect</code> 선 두 줄 + <code>inset</code> 그림자"),
    ("z5 조작", "단추 · 글자 · 쟁반(먹)", "쟁반 위 금 선 한 줄 · 그림자 위로", "누르면 들림만", "그대로(장식 0)"),
]


SECTIONS = [
    {"id": "hb", "title": "추리 보드 — 단서판, 정밀 시안",
     "lede": "1판의 평평한 판을 무대의 여섯 층으로 다시 쌓았다. 「층 펼쳐 보기」를 누르면 층이 공중에 벌어지고 이름이 붙는다. 판은 정말 돌고(장미창 180초), 빛 속에서 먼지가 오르고, 이어진 선 위로 LS 빛 점이 흐른다.",
     "items": [board_dark(), board_select(), board_light()],
     "notes": '<div style="margin-top:18px">' + board_wide() + "</div>"
              + '<h3 style="margin-top:22px">층 명세</h3>' + lay_table(LAYERS)
              + '<p class="note">빛은 화면마다 하나(왼쪽 위 30°)라 그림자는 모두 오른쪽 아래로 같은 비율로 진다. 늘 움직이는 것은 장미창 회전 · 먼지 · LS 빛 점 셋이고 밝기는 바뀌지 않는다(깜빡임 없음). 동작 줄이기면 셋 다 멈춘 그림.</p>'},
]
