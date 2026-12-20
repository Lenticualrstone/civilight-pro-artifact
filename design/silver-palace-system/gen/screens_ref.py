"""기준 화면 두 장 — 화면 모듈 작성법의 본보기.

모듈 약속
- 파일 하나 = 화면 묶음 하나. 접두사 PREFIX로 시작하는 클래스만 CSS에 정의한다.
- CSS: 이 모듈 전용 규칙 문자열. 공용 어휘(css.py)는 고치지 않고 가져다 쓴다.
- SECTIONS: [{"id", "title", "lede", "items": [phone(...)/wide(...) …], "notes": "<p class=d>…" (선택)}]
- 장식 단계: 장식 요소에 o2(장식) · o3(풍부한 재질) 클래스를 달면 페이지 위 다이얼로 숨겨진다.
"""
from base import phone, ic, star4, rule, rose_window, links, medal, pips, use

PREFIX = "rf-"

CSS = """
.rf-board{position:absolute;inset:0;overflow:hidden}
.rf-rose{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);color:var(--ink)}
.rf-c{position:absolute;width:104px;font-size:11px;line-height:1.35;z-index:2}
.rf-c b{display:block;font-family:var(--fsr);font-size:12px;font-weight:600;margin-bottom:2px}
.rf-c .k{font-size:9px;letter-spacing:.12em;color:color-mix(in srgb,var(--ppi) 55%,transparent);margin-bottom:3px;display:flex;gap:5px;align-items:center}
.rf-photo{background:#f4f3ef;padding:5px 5px 7px;color:#26262b;border-radius:2px;width:84px;box-shadow:0 6px 14px -10px #000}
.rf-photo .im{height:58px;background:linear-gradient(160deg,#5b5d66,#2a2b31);display:grid;place-items:end center;color:#d9d9de;overflow:hidden}
.rf-photo .cp{font-size:10px;text-align:center;margin-top:4px;font-family:var(--fsr)}
.rf-new{position:absolute;right:-5px;top:-6px}
.rf-lbl{position:absolute;z-index:3;font-size:9.5px;background:var(--pp);color:var(--ppi);padding:1px 6px;transform:rotate(-3deg);box-shadow:0 2px 6px -4px #000}
.rf-tray{flex:none;display:flex;align-items:center;gap:10px;padding:10px 14px 14px;position:relative;z-index:4}
.rf-zoom{flex:1;height:2px;background:var(--ln);position:relative}
.rf-zoom::after{content:"";position:absolute;left:38%;top:-5px;width:12px;height:12px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 1px var(--ink)}
.rf-ms{padding:4px 16px 0}
.rf-sub{margin:0 0 14px}
.rf-sub .ln{display:flex;align-items:center;gap:6px;margin-bottom:3px}
.rf-sub .ln i{flex:1;height:1px;background:linear-gradient(90deg,var(--mk),transparent 70%);opacity:.6}
.rf-sub p{font-size:13px;line-height:1.55}
.rf-mode{display:flex;gap:2px;padding:0 12px;font-size:11px}
.rf-mode span{padding:3px 9px;border-radius:12px;color:var(--ink2)}
.rf-mode span.on{color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}
"""


def node_board(dark=True):
    cards = f"""
<div class="rf-board">
  <div class="rf-rose o2">{use('sy-rose', 330, 330, style='opacity:.11')}</div>
  {links(300, 470, [(70, 118, 170, 150), (170, 150, 228, 92), (170, 150, 120, 262), (120, 262, 178, 300), (223, 330, 196, 366)])}
  <div class="rf-lbl" style="left:190px;top:120px">의심</div>
  <div class="rf-c tilt1" style="left:22px;top:64px"><div class="rf-photo"><div class="im">{ic('person', 34, 1.2)}</div><div class="cp">에드먼드 그레이</div></div></div>
  <div class="rf-c card torn tilt2" style="left:122px;top:128px"><div class="k">사건</div><b>은 식기 도난</b>왕궁 연회 다음 날 아침</div>
  <div class="rf-c card torn tilt3" style="left:196px;top:56px;width:92px"><div class="k">장소</div><b>동쪽 회랑</b><span class="rf-new">{star4(13)}</span></div>
  <div class="rf-c card torn tilt2" style="left:68px;top:236px"><div class="k">용어</div><b>실버리움</b>액체 상태 은</div>
  <div class="rf-c slot fr" style="left:178px;top:272px;width:90px;height:58px;position:absolute"><span class="plus">{ic('plus', 16)}</span></div>
  <div class="rf-c slot q" style="left:160px;top:366px;width:72px;height:52px;position:absolute">?</div>
</div>"""
    body = f"""
<div class="top"><span class="ib">{ic('menu')}</span><span class="t fd">추리 보드</span><span class="ib">{ic('search')}</span><span class="ib">{ic('more')}</span></div>
<div class="body" style="padding:0">{cards}</div>
<div class="rf-tray"><span class="dim">{ic('search', 14)}</span><div class="rf-zoom"></div><span class="btn sm chfo" style="padding:0 16px">문서 놓기</span></div>
<span class="fab" style="bottom:64px">{ic('plus', 22)}</span>"""
    return phone(body, "board", dark, label="노드 · 숯빛 단서판 (기준)",
                 sub="장미창 원 문양은 머리카락 선 11%. 카드는 종이 · 찢긴 가장자리 · ±1° 기울기, 끝에 원 달린 점선 잇기, 관계 라벨은 쪽지. 새 문서 = 남보라 네 갈래 별.")


def manuscript(dark=False):
    subs = [("에드먼드", "집사", "연회가 끝난 뒤 은 식기를 센 건 저 혼자였습니다."),
            ("리안", "탐정", "그럼 마지막으로 본 사람도 당신이겠군요."),
            ]
    sub_html = "".join(
        f'<div class="rf-sub"><div class="ln"><span class="sub"><span class="nm">{n}</span> <span class="ro">| {r}</span></span><i class="o2"></i></div><p>{t}</p></div>'
        for n, r, t in subs)
    body = f"""
<div class="top"><span class="ib">{ic('menu')}</span><span class="t">제2장 · 연회 다음 날</span><span class="ib">{ic('search')}</span><span class="ib">{ic('more')}</span></div>
<div class="body rf-ms">
  <div class="scene">동쪽 회랑, 이른 아침. 창 너머로 안개.</div>
  {sub_html}
  <div class="dir">리안은 대답 대신 식기장 자물쇠를 들여다본다.</div>
  <div class="rf-sub"><div class="ln"><span class="sub"><span class="nm">에드먼드</span> <span class="ro">| 집사</span></span><i class="o2"></i></div><p>…자물쇠는 처음부터 잠겨 있었습니다.</p></div>
</div>
<div class="rf-mode"><span class="on">대사</span><span>지침</span><span>장면</span></div>
<div class="inp"><span class="av">에</span><span class="fld">대사를 적어요</span><span class="snd">{ic('send', 16)}</span></div>"""
    return phone(body, "ink", dark, label="원고 · 조용한 잉크 + 자막 문법 (기준)",
                 sub="대사를 말풍선 대신 게임 자막 「이름 | 역할」로. 이름만 금, 이름 옆 금 괘선은 장식(o2). 장면 블록은 지금처럼 먹 띠.")


SECTIONS = [
    {"id": "ref", "title": "기준 화면 두 장", "lede": "모든 화면 모듈이 따르는 본보기. 같은 부품 어휘 · 같은 휴대폰 틀 · 같은 장식 단계.",
     "items": [node_board(True), node_board(False), manuscript(False), manuscript(True)]},
]
