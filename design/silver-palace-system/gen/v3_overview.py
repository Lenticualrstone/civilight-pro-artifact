"""3판 — 개요(프로젝트 첫 화면) · 프로젝트 패널(왼쪽 서랍) · 새 문서 시트.
게임 「Evidence Repository」 서랍 문법(먹 판 · 세리프 제목 · 회색 한 줄 · 회백 종이 띠 줄) + 흰 테 사진 카드(표지)로 겉만 바꾸고,
화면 구성 · 글 · 순서 · 조건은 지금 앱 코드 그대로.

지금 앱(바꾸지 않는 것):
- 개요 Overview.kt: 위 막대 ≡ · 프로젝트 이름 · 저장 상태 / 머리 = 표지(16:9, 폭 112dp, 연필 표식) + 제목 · 한 줄 소개(누르면 그 자리에서 고치기)
  / 찾기 「이 프로젝트 검색 · 이름 · 본문」 / 이어 쓰기 카드(마지막 블록 1줄, 펼치면 2줄 + 단추 오른쪽)
  / 분류 목록: 원고 → 분류들(기본 여섯 + 사용자 분류) → 추리 보드 → 분류 추가(화살표 없음) → 12dp 띄우고 보관한 문서
  / FAB 「새 문서」(확장형). 찾는 중엔 이어 쓰기 · 분류 목록 대신 찾은 결과.
- 새 문서 시트 core/ui NewDocSheet.kt: 「새 문서」 · 종류(장 · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 · 기타 ▾) · 이름 · 한 줄 설명 (선택)
  · 종류에 따라 소속 / 속한 국가 / 시점 · 표시 텍스트 · 상위 사건 · 취소 / 만들기(이름이 비면 꺼짐, 장은 예외).
  「분류 추가」는 「기타 ▾」 메뉴 끝(사용자 분류가 있을 때만 그 칸이 있음).
- 프로젝트 패널 ProjectPanel.kt: 프로젝트 이름 + 짧은 선 · 정사각 단추 셋(서재 · 프로젝트 설정 · 즐겨찾기) · 「이 프로젝트 검색」
  · 개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기(개수) · 「장」(번호 · 쓰는 중) · 「최근 위키 문서」 · 아래 끝 「앱 설정」.
"""
from base import ic, phone, wide, IC
from v3_kit import (top, pill, fab, find, art, ref_table)

PREFIX = "v3o-"
USES_DM = False

# 이 모듈에서만 쓰는 아이콘(앱 아이콘 자리 그대로: Inventory2 · Dashboard · Tune · Diamond · StarOutline)
IC.setdefault("v3o-box", '<path d="M4 4h16v5H4zM5 9v11h14V9"/><path d="M10 13h4"/>')
IC.setdefault("v3o-dash", '<rect x="4" y="4" width="7" height="9"/><rect x="13" y="4" width="7" height="5"/><rect x="13" y="11" width="7" height="9"/><rect x="4" y="15" width="7" height="5"/>')
IC.setdefault("v3o-tune", '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>')
IC.setdefault("v3o-gem", '<path d="M6 4h12l3 5-9 11L3 9z"/><path d="M3 9h18M9 4l3 5 3-5M12 9v11"/>')
IC.setdefault("v3o-staro", '<path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/>')

CSS = r"""
/* 개요 — 스크롤 칸(위 막대 아래) */
.v3o-sc{position:absolute;left:0;right:0;top:74px;bottom:0;overflow-y:auto;padding:6px 13px 84px;scrollbar-width:none}
.v3o-sc::-webkit-scrollbar{display:none}
/* 머리: 표지(흰 테 사진 카드 16:9) + 제목 · 한 줄 소개 */
.v3o-hd{display:flex;gap:13px;align-items:flex-start}
.v3o-cv{position:relative;flex:none;width:88px;margin-top:5px;background:#e8e7e4;padding:3px;cursor:pointer;
  filter:drop-shadow(0 1.5px 1px rgba(0,0,0,.55)) drop-shadow(1px 4px 6px rgba(0,0,0,.35))}
.v3o-cv svg.art{display:block;width:100%;height:auto;aspect-ratio:16/9}
.v3o-cv .pen{position:absolute;right:6px;bottom:6px;width:17px;height:17px;border-radius:50%;background:#141416;border:1px solid #55555c;display:grid;place-items:center;color:#c9c9ce}
.ph.lt .v3o-cv{filter:drop-shadow(0 1px 1px rgba(0,0,0,.2)) drop-shadow(1px 3px 5px rgba(0,0,0,.14))}
.ph.lt .v3o-cv .pen{background:#f4f3f0;border-color:#9a9aa0;color:#3a3a40}
.v3o-tt{flex:1;min-width:0}
.v3o-tt .t{display:flex;align-items:center;min-height:38px;font:400 21px/1.2 var(--fd);color:#ececee;cursor:text}
.v3o-tt .l{display:flex;align-items:center;min-height:38px;font-size:12px;line-height:1.4;color:#9d9da4;cursor:text}
.ph.lt .v3o-tt .t{color:#141416}.ph.lt .v3o-tt .l{color:#5f5f66}
.v3o-sc .v3-find{margin:13px 0 9px}
/* 찾는 중의 찾기 칸: 입력한 글 + 지우기 */
.v3o-q{color:#ececee!important}
.v3o-q .cur{display:inline-block;width:1px;height:13px;background:#e6e6e8;margin-left:-6px;vertical-align:-2px}
.v3o-q .clr{margin-left:auto;width:38px;height:38px;display:grid;place-items:center;color:#a9a9b0;margin-right:-10px}
/* 이어 쓰기 — 먹 판 한 장 + 종이 한 장(마지막 블록) + 밝은 알약 */
.v3o-ct{background:#0b0b0d;border:1px solid #3a3a40;padding:9px 10px 10px;margin-bottom:12px}
.v3o-ct .k{font-size:11px;color:#9d9da4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3o-ct .v3-paper{margin:6px 0 8px;padding:8px 11px;font-size:11px;line-height:1.45}
.v3o-ct .v3-paper span{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;position:relative}
.v3o-full{display:block;width:100%}
/* 킷 알약은 .v3-s button{padding:0}에 눌려 36px — 이 화면 알약은 테 1px을 되살려 38px(48dp) */
.v3-s .v3o-ct .v3-pill,.v3-s .v3o-kinds .v3-pill,.v3-s .v3o-btns .v3-pill{padding:1px}
.v3o-ct.w{display:flex;align-items:center;gap:16px}
.v3o-ct.w .bd{flex:1;min-width:0}
.v3o-ct.w .v3-paper{margin:6px 0 0}
.v3o-ct.w .v3-paper span{white-space:normal}
.ph.lt .v3o-ct{background:#f6f5f2;border-color:#c9c8c2}.ph.lt .v3o-ct .k{color:#5f5f66}
/* 분류 줄 — 회백 종이 띠 + 왼쪽 새긴 아이콘 칸 (60dp = 48px) */
.v3o-r{position:relative;min-height:48px;margin-bottom:6px;background:linear-gradient(170deg,#d0d0d3,#c0c0c4);display:flex;align-items:center;gap:10px;padding:5px 6px;
  color:#232327;line-height:1.3;cursor:pointer;filter:drop-shadow(0 1px 1px rgba(0,0,0,.6))}
.v3o-r .v3-eng{width:32px;height:32px;flex:none}
.v3o-r .tx{flex:1;min-width:0}
.v3o-r .tx b{display:block;font:500 12.5px/1.3 var(--fs);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3o-r .tx i{display:block;font-style:normal;font-size:9.5px;color:#55555c;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3o-r .tx i.two{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.v3o-r .end{flex:none;color:#55555c;width:22px;display:grid;place-items:center}
.v3o-r .mono{font:400 14px/1 var(--fd)}
.v3o-r .v3-eng.ch{width:26px}
.v3o-gap{height:9px}
.ph.lt .v3o-r{filter:drop-shadow(0 1px 1px rgba(0,0,0,.22))}
.ph.lt .v3o-r .v3-eng{background:#131316;color:#d6d6da;box-shadow:inset 0 0 0 1px #85858c,inset 0 0 0 3px #131316,inset 0 0 0 3.6px #45454b}
.v3o-cnt{font-size:9px;color:#85858c;margin:2px 2px 6px}
/* 두 칸 격자(펼친 화면) */
.v3o-g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:18px}

/* 프로젝트 패널 — 먹 판 서랍 */
.v3o-drw{display:flex;flex-direction:column;width:237px;padding:34px 10px 8px}
.v3o-drw.perm{position:absolute;left:0;top:0;bottom:0;width:213px;z-index:4;padding-top:14px}
.v3o-drw h4{padding:0 6px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v3o-drw .ln{width:38px;height:1px;background:#6e6e75;margin:7px 6px 11px}
.ph.lt .v3o-drw .ln{background:#9a9aa0}
.v3o-sq{display:flex;gap:6px;margin:0 3px 8px}
.v3o-sq .v3-eng{flex:1;height:38px;cursor:pointer}
.v3o-drw .v3-find{margin:0 3px 6px}
.v3o-pi{position:relative;display:flex;align-items:center;gap:11px;min-height:42px;padding:0 10px;font:500 12.5px var(--fs);color:#dcdce0;cursor:pointer}
.v3o-pi .ico{width:18px;display:grid;place-items:center;color:#9d9da4;flex:none}
.v3o-pi .tx{flex:1}
.v3o-pi .tr{font-size:9.5px;color:#9d9da4}
.v3o-pi.on{background:linear-gradient(170deg,#d0d0d3,#c0c0c4);box-shadow:inset 3px 0 0 #4B3AA6;color:#17171a;font-weight:600;filter:drop-shadow(0 1px 1px rgba(0,0,0,.6))}
.v3o-pi.on .ico,.v3o-pi.on .tr{color:#3a3a40}
.v3o-pi .v3-sel{display:none}
.ph.lt .v3o-pi{color:#26262b}.ph.lt .v3o-pi .ico{color:#55555c}.ph.lt .v3o-pi.on{color:#141416}
.v3o-ps{flex:1;min-height:0;overflow:hidden;margin-top:4px;border-top:1px solid #26262b;-webkit-mask-image:linear-gradient(#000 calc(100% - 26px),transparent);mask-image:linear-gradient(#000 calc(100% - 26px),transparent)}
.ph.lt .v3o-ps{border-color:#dcdbd5}
.v3o-pl{font-size:9.5px;color:#85858c;padding:10px 10px 3px}
.v3o-pd{display:flex;align-items:center;min-height:38px;padding:0 10px;font-size:11px;color:#a9a9b0;cursor:pointer}
.v3o-pd .no{width:20px;flex:none;font:600 11px var(--fsr);color:#cfcfd3}
.v3o-pd .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.v3o-pd .t em{font:600 11px var(--fsr);font-style:normal;color:#e6e6e8}
.v3o-pd .wr{flex:none;width:9px;height:9px;border-radius:50%;margin-left:7px;border:1.5px solid #A08F7C;background:#141416;box-shadow:inset 0 0 0 1.5px #141416;background-color:#C2AE98}
.ph.lt .v3o-pd{color:#55555c}.ph.lt .v3o-pd .no,.ph.lt .v3o-pd .t em{color:#1c1c20}
.ph.lt .v3o-pd .wr{border-color:#A08F7C;background-color:#76685A;box-shadow:inset 0 0 0 1.5px #f6f5f2}
.v3o-drw .v3o-pi.foot{flex:none;margin-top:4px}

/* 새 문서 시트 */
.v3o-sh{max-height:calc(100% - 40px);overflow-y:auto;scrollbar-width:none;padding-bottom:14px}
.v3o-sh::-webkit-scrollbar{display:none}
.v3o-kinds{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:10px;position:relative}
.v3o-kinds .v3-pill{width:100%}
.v3o-kinds .v3-pill>span{padding:0 8px}
.v3o-f .lb{margin-top:10px}
.v3o-f .v3-in{gap:6px}
.v3o-f .v3-in .grow{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3o-f .v3-in .dd{flex:none;color:#a9a9b0}
.v3o-f .v3-in.ph0 .cur+span{color:#77777e}
.v3o-help{font-size:9.5px;color:#85858c;line-height:1.45;margin-top:5px}
.v3o-yr{display:flex;gap:8px;align-items:center}
.v3o-yr .v3-in{flex:1}
.v3o-yr .sfx{color:#a9a9b0}
.v3o-ck{display:flex;align-items:center;gap:6px;height:38px;padding:0 4px;cursor:pointer;font-size:12px;color:#dcdce0}
.v3o-ck i{width:15px;height:15px;border:1px solid #85858c;display:grid;place-items:center;color:#17171a}
.v3o-ck.on i{background:#dcdbd7;border-color:#dcdbd7}
.v3o-btns{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:16px}
.v3o-btns .v3-pill{width:100%}
.v3-pill.v3o-off{opacity:.38;cursor:default}
.v3o-menu{position:absolute;right:0;top:88px;width:150px;background:#0b0b0d;border:1px solid #3a3a40;padding:2px 8px;z-index:7;box-shadow:0 10px 24px rgba(0,0,0,.55);display:none}
.v3o-menu.open{display:block}
.v3o-menu .v3-li{cursor:pointer;min-height:40px}
.v3o-menu .v3-li:last-child{border-bottom:0}
.v3o-menu .v3-li .end{color:#cfcfd3}
.v3o-hide{display:none!important}

/* 펼친 화면 오른쪽 내용 칸 */
.v3o-wc{position:absolute;left:213px;right:0;top:0;bottom:0;overflow:hidden}
.v3o-wc .v3o-sc{top:50px;padding:8px 21px 80px}
.v3o-wc .v3o-cv{width:146px}
.v3o-wc .v3o-tt .t{font-size:23px}
"""

CHAPTERS = [("1장", " · 연회", False), ("2장", " · 연회 다음 날", True), ("3장", " · 동쪽 회랑", False)]
DOCS = ["실버리움", "리안", "식기장", "은 식기 도난", "에드먼드 그레이"]

# (제목, 보조 글, 아이콘, 화살표) — Overview.kt CategoryList 순서 · categorySummary 형식(「4명 · 이름, 이름, 이름…」)
CATS = [
    ("원고", "장 3 · 블록 48", "pen", True),
    ("인물", "4명 · 마거릿 인, 리안, 에드먼드 그레이…", "person", True),
    ("국가", "아직 없음", "flag", True),
    ("세력", "1개 · 왕립 감찰원", "shield", True),
    ("장소", "2곳 · 동쪽 회랑, 식기장", "pin", True),
    ("용어", "1개 · 실버리움", "book", True),
    ("사건", "1개 · 은 식기 도난", "event", True),
    ("물건", "1개 · 식기장 열쇠", "v3o-gem", True),
    ("추리 보드", "노드 6 · 연결 4", "nodes", True),
    ("분류 추가", "종족 · 물건 · 마법처럼 이 세계에 필요한 분류", "plus", False),
]
ARCH = ("보관한 문서", "2개 · 장 · 위키 문서", "v3o-box", True)


def crow(title, sub, icon, chev=True, mono=None, two=False, chap=False):
    cell = (f'<span class="v3-eng{" ch" if chap else ""}"><span class="mono">{mono}</span></span>' if mono
            else f'<span class="v3-eng">{ic(icon, 17, 1.5)}</span>')
    end = f'<span class="end">{ic("chevr", 15, 1.6)}</span>' if chev else ""
    return (f'<div class="v3o-r">{cell}<span class="tx"><b>{title}</b>'
            f'<i{" class=two" if two else ""}>{sub}</i></span>{end}</div>')


def cats_html(cols=1):
    rows = [crow(t, s, i, c) for t, s, i, c in CATS]
    arch = crow(*ARCH)
    if cols == 2:
        return f'<div class="v3o-g2">{"".join(rows)}</div><div class="v3o-gap"></div><div class="v3o-g2">{arch}<span></span></div>'
    return "".join(rows) + '<div class="v3o-gap"></div>' + arch


def header(wide_=False):
    w = 140 if wide_ else 82
    return ('<div class="v3o-hd">'
            f'<div class="v3o-cv">{art("palace", w, int(w * 9 / 16))}<span class="pen">{ic("pen", 10, 1.8)}</span></div>'
            '<div class="v3o-tt"><div class="t">은빛 궁전의 밤</div>'
            '<div class="l">연회 다음 날 아침, 은 식기 넷이 사라졌다.</div></div></div>')


def cont(wide_=False):
    if wide_:
        lines = ('<span>마거릿 인 「아침에 열어 보니 식기장이 비어 있었어요.」</span>'
                 '<span>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</span>')
        return ('<div class="v3o-ct w"><div class="bd"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
                f'<div class="v3-paper">{lines}</div></div>{pill("이어 쓰기", pr=True, icon="pen")}</div>')
    return ('<div class="v3o-ct"><div class="k">이어 쓰기 · 2장 · 연회 다음 날</div>'
            '<div class="v3-paper"><span>리안 「자물쇠는 처음부터 잠겨 있었습니다.」</span></div>'
            + pill("이어 쓰기", pr=True, icon="pen", cls="v3o-full") + '</div>')


def ov_top(lead="menu", top_px=24):
    return top("은빛 궁전의 밤", lead=lead, save="저장됨", top_px=top_px)


def ov_body(extra=""):
    return ('<div class="v3-s">' + ov_top()
            + '<div class="v3o-sc">' + header() + find("이 프로젝트 검색 · 이름 · 본문") + cont() + cats_html() + '</div>'
            + fab("새 문서", style="right:13px;bottom:16px") + extra + '</div>')


# ── ① 개요 첫 화면 ──
def ov_main():
    return phone(ov_body(), "board", True, cls="v3",
                 label="① 개요 — 첫 화면 (목록은 손가락으로 올려 볼 수 있음)",
                 sub="표지는 흰 테 사진 카드(16:9 · 연필 표식 — 누르면 표지 고르기), 제목은 세리프, 한 줄 소개는 회색(둘 다 누르면 그 자리에서 고치기). "
                     "찾기 칸 · 이어 쓰기 · 분류 목록 · 「새 문서」 순서와 글은 앱 그대로. 분류 줄 = 회백 종이 띠 + 새긴 아이콘 칸. 사무소에서 열 때 녹는 전환은 앱 효과 그대로.")


# ── ② 찾은 결과 ──
def ov_search():
    q = (f'<span class="v3-eng v3-find v3o-q">{ic("search", 15, 1.5)}실버<span class="cur"></span>'
         f'<span class="clr">{ic("x", 15, 1.6)}</span></span>')
    hits = (crow("실버리움", "위키 · 용어 · 녹으면 틈으로 스미는 은", None, False, mono="실")
            + crow("은 식기 도난", "위키 · 사건 · …식기장 문틈에 실버리움 자국이 남아 있었다…", None, False, mono="은", two=True)
            + crow("2장 · 연회 다음 날", "원고 · …실버리움은 녹으면 틈으로 스며요…", None, False, mono="2", two=True, chap=True)
            + crow("1장 · 연회", "원고 · …왕비가 실버리움 잔을 들어 올렸다…", None, False, mono="1", two=True, chap=True))
    body = ('<div class="v3-s">' + ov_top()
            + '<div class="v3o-sc">' + header() + q.replace('class="v3-eng v3-find v3o-q"', 'class="v3-eng v3-find v3o-q" style="margin:13px 0 9px"', 1)
            + hits + '</div>' + fab("새 문서", style="right:13px;bottom:16px") + '</div>')
    return phone(body, "board", True, cls="v3",
                 label="② 찾기 — 「실버」 입력",
                 sub="글자를 멈추면 0.2초 뒤에 찾고, 이어 쓰기 · 분류 목록 자리에 결과가 온다(앱 그대로). 줄 = 종이 띠, 왼쪽 칸은 앱의 첫 글자 표식(장은 좁은 칸). "
                     "보조 글 「위키 · 분류 · 찾은 곳」 / 「원고 · 찾은 곳」 두 줄까지. 패널의 「이 프로젝트 검색」을 누르면 이 칸에 커서가 온다. 글쇠판은 그림에서 뺐다.")


# ── ③ 새 문서 시트 ──
KIND_PILLS = [("ch", "장"), ("person", "인물"), ("nation", "국가"), ("faction", "세력"),
              ("place", "장소"), ("term", "용어"), ("event", "사건"), ("more", "기타 ▾")]


def field(lbl, inner, cls="", attrs="", ph0=True, dd=False):
    d = f'<span class="dd">{ic("chev", 15, 1.6)}</span>' if dd else ""
    return (f'<div class="v3o-f {cls}" {attrs}><div class="lb">{lbl}</div>'
            f'<div class="v3-in{" ph0" if ph0 else ""}"><span class="grow">{inner}</span>{d}</div></div>')


def sheet():
    pills = "".join(pill(n, cls="on" if k == "person" else "", attrs=f'data-k="{k}"') for k, n in KIND_PILLS)
    menu = ('<div class="v3o-menu">'
            f'<div class="v3-li" data-k="item"><span class="ico">{ic("v3o-gem", 16, 1.5)}</span><span class="tx">물건</span><span class="end"></span></div>'
            f'<div class="v3-li" data-k="add"><span class="ico">{ic("plus", 16, 1.5)}</span><span class="tx">분류 추가</span></div></div>')
    name = ('<div class="v3o-f" data-f="name"><div class="lb" data-t="nl">이름</div>'
            '<div class="v3-in ph0"><span class="cur"></span><span data-t="np">인물 이름</span></div></div>')
    sub = field("한 줄 설명 (선택)", '<span data-t="sp">예: 견습 항해사</span>', attrs='data-f="sub"')
    aff = ('<div data-f="aff">' + field('<span data-t="al">소속 (선택)</span>', '<span data-t="av">없음</span>', dd=True)
           + '<div class="v3o-help v3o-hide" data-f="fh">비워 두면 국가급 세력으로 분류 페이지 1단에 놓여요.</div></div>')
    ev = ('<div class="v3o-hide" data-f="ev">'
          '<div class="v3o-f"><div class="lb">시점 (선택)</div><div class="v3o-yr"><div class="v3-in ph0"><span class="grow">연도</span><span class="sfx">년</span></div>'
          f'<span class="v3o-ck" data-ck><i></i>~경</span></div></div>'
          + field("표시 텍스트 (선택)", "예: 제국력 312년 봄")
          + '<div class="v3o-help">기준(0년) 앞은 −로 적어요(예: −120 → 「전 120년」). 비워 두면 사건 연표 맨 아래 「시점 불명」에 놓여요.</div>'
          + field("상위 사건 (선택)", "없음 (단독 사건)", dd=True) + '</div>')
    btns = f'<div class="v3o-btns">{pill("취소")}{pill("만들기", pr=True, cls="v3o-off", attrs="data-mk")}</div>'
    return ('<div class="v3-dim"></div><div class="v3-pn sheet v3o-sh"><h4>새 문서</h4>'
            f'<div class="v3o-kinds">{pills}{menu}</div>' + name + sub + aff + ev + btns + '</div>')


def ov_sheet():
    body = ov_body(extra=sheet())
    return phone(body, "board", True, cls="v3 v3o-live",
                 label="③ 「새 문서」 → 시트 (종류를 눌러 보기)",
                 sub="먹 판 시트 + 세리프 「새 문서」. 종류 여덟 칸은 양 끝 뾰족한 알약 두 줄(앱은 한 줄 긴 캡슐 — 칸 너비 48dp를 지키려고 두 줄로), 고른 칸은 밝은 테. "
                     "종류에 따라 칸이 바뀐다(앱 그대로): 장 = 「장 제목」만 · 국가 · 장소 · 용어 = 소속 없음 · 세력 = 「속한 국가」 + 안내 · 사건 = 시점 · 표시 텍스트 · 상위 사건. "
                     "「기타 ▾」 = 사용자 분류(물건) + 「분류 추가」. 이름이 비면 「만들기」는 꺼져 있다(장은 켜짐).")


# ── ④ 프로젝트 패널 ──
def panel(perm=False):
    items = [("v3o-dash", "개요", True, ""), ("pen", "원고", False, ""), ("nodes", "추리 보드", False, ""),
             ("wiki", "위키", False, ""), ("v3o-staro", "즐겨찾기", False, "2")]
    it = "".join(f'<div class="v3o-pi{" on" if on else ""}"><span class="ico">{ic(i, 18, 1.5)}</span><span class="tx">{n}</span>'
                 f'{f"<span class=tr>{tr}</span>" if tr else ""}{"<span class=\"v3-sel on\"></span>" if on else ""}</div>'
                 for i, n, on, tr in items)
    ch = "".join(f'<div class="v3o-pd"><span class="no"></span><span class="t"><em>{a}</em>{b}</span>{"<span class=wr></span>" if w else ""}</div>'
                 for a, b, w in CHAPTERS)
    dc = "".join(f'<div class="v3o-pd"><span class="t">{d}</span></div>' for d in DOCS)
    sq = (f'<div class="v3o-sq"><span class="v3-eng">{ic("book", 18, 1.5)}</span><span class="v3-eng">{ic("set", 18, 1.5)}</span>'
          f'<span class="v3-eng">{ic("star", 18, 1.5)}</span></div>')
    return (f'<div class="v3-pn {"v3o-drw perm" if perm else "drw v3o-drw"}"><h4>은빛 궁전의 밤</h4><div class="ln"></div>'
            + sq + find("이 프로젝트 검색") + it
            + f'<div class="v3o-ps"><div class="v3o-pl">장</div>{ch}<div class="v3o-pl">최근 위키 문서</div>{dc}</div>'
            + f'<div class="v3o-pi foot"><span class="ico">{ic("v3o-tune", 18, 1.5)}</span><span class="tx">앱 설정</span></div></div>')


def ov_panel():
    body = ov_body(extra='<div class="v3-dim"></div>' + panel())
    return phone(body, "board", True, cls="v3",
                 label="④ ≡ → 프로젝트 패널(서랍)",
                 sub="먹 판 서랍 + 세리프 프로젝트 이름 + 짧은 회색 선. 새긴 액자 단추 셋(서재 · 프로젝트 설정 · 즐겨찾기 — 켜진 별) · 「이 프로젝트 검색」 · 개요 · 원고 · 추리 보드 · 위키 · 즐겨찾기 2 · 「장」 · 「최근 위키 문서」(그 사이만 스크롤) · 아래 끝 「앱 설정」. "
                     "지금 항목 「개요」 = 회백 종이 띠 + 왼쪽 보라 막대(앱 보라 막대 그대로, 서재 패널과 같음). 장식 금 선 · 금 장 번호는 무채로.")


# ── ⑤ 밝게 — 목록 끝까지 내린 모습 ──
def ov_light():
    rows = [crow(t, s, i, c) for t, s, i, c in CATS[3:]]
    body = ('<div class="v3-s">' + ov_top()
            + '<div class="v3o-sc" style="padding-top:0"><div style="margin-top:-22px">' + "".join(rows)
            + '<div class="v3o-gap"></div>' + crow(*ARCH) + '</div></div>'
            + fab("새 문서", style="right:13px;bottom:16px") + '</div>')
    return phone(body, "board", False, cls="v3",
                 label="⑤ 밝게 — 분류 목록 끝까지",
                 sub="개요를 끝까지 내린 모습: … 사건 · 물건(사용자 분류 — 길게 누르면 이름 변경 · 삭제) · 추리 보드 · 「분류 추가」(화살표 없음 — 누르면 분류 추가 창) · 한 칸 띄우고 「보관한 문서」. "
                     "밝은 테마는 판 · 막대만 뒤집고 종이 띠 · 새긴 칸은 그대로.")


# ── ⑥ 펼친 화면 ──
def ov_wide():
    content = ('<div class="v3o-wc">' + ov_top(lead=None, top_px=0)
               + '<div class="v3o-sc">' + header(True) + find("이 프로젝트 검색 · 이름 · 본문") + cont(True) + cats_html(2) + '</div>'
               + fab("새 문서", style="right:16px;bottom:14px") + '</div>')
    body = '<div class="v3-s">' + panel(perm=True) + content + '</div>'
    return wide(body, "board", True, h=540, label="⑥ 펼친 화면 — 패널 늘 보임 + 두 칸 격자",
                sub="앱 그대로 넓은 화면에서는 프로젝트 패널(280dp)이 늘 보이고 위 막대에 ≡가 없다. 표지는 192dp로 커지고, 이어 쓰기는 블록 두 줄 + 단추 오른쪽, 분류 목록은 두 칸 격자(「보관한 문서」는 반 칸 한 줄). "
                    "폴드8 안쪽 화면 비율에 가깝게 높이를 늘려 그렸다.").replace('class="pf wide"', 'class="pf wide v3"', 1)


JS = r"""<script>(()=>{
const K={
 ch:{nl:'장 제목',np:'비워 두면 「4장」',sub:0,aff:0,ev:0,mk:1},
 person:{nl:'이름',np:'인물 이름',sp:'예: 견습 항해사',sub:1,aff:1,al:'소속 (선택)',av:'없음'},
 nation:{nl:'이름',np:'국가 이름',sp:'예: 등대로 이어진 북쪽 섬나라',sub:1,aff:0},
 faction:{nl:'이름',np:'세력 이름',sp:'예: 안개 속 항로를 파는 사람들',sub:1,aff:1,al:'속한 국가 (선택)',av:'선택할 국가 · 세력 문서가 아직 없어요',fh:1},
 place:{nl:'이름',np:'장소 이름',sp:'예: 북해 연합의 큰 항구',sub:1,aff:0},
 term:{nl:'이름',np:'용어 이름',sp:'예: 안개 속에서 들리는 목소리',sub:1,aff:0},
 event:{nl:'이름',np:'사건 이름',sp:'예: 겨울 내내 항구가 막힘',sub:1,aff:0,ev:1},
 item:{nl:'이름',np:'물건 이름',sp:'',sub:1,aff:1,al:'소속 (선택)',av:'없음'}
};
document.querySelectorAll('.pf.v3o-live .ph').forEach(ph=>{
  const sh=ph.querySelector('.v3o-sh'), menu=sh.querySelector('.v3o-menu'), more=sh.querySelector('[data-k=more]');
  const q=s=>sh.querySelector(s), t=n=>q('[data-t='+n+']'), f=n=>q('[data-f='+n+']');
  const pick=k=>{const c=K[k];
    sh.querySelectorAll('.v3o-kinds>.v3-pill').forEach(p=>p.classList.toggle('on',p.dataset.k===k||(k==='item'&&p===more)));
    more.querySelector('span').lastChild.textContent=(k==='item'?'물건':'기타')+' ▾';
    menu.querySelector('[data-k=item] .end').innerHTML=k==='item'?'✓':'';
    t('nl').textContent=c.nl;t('np').textContent=c.np;if(c.sp!==undefined)t('sp').textContent=c.sp;
    f('sub').classList.toggle('v3o-hide',!c.sub);f('aff').classList.toggle('v3o-hide',!c.aff);f('ev').classList.toggle('v3o-hide',!c.ev);
    f('fh').classList.toggle('v3o-hide',!c.fh);if(c.al){t('al').textContent=c.al;t('av').textContent=c.av;}
    q('[data-mk]').classList.toggle('v3o-off',!c.mk);sh.scrollTop=0;};
  sh.addEventListener('click',e=>{
    const ck=e.target.closest('[data-ck]'); if(ck){ck.classList.toggle('on');ck.querySelector('i').textContent=ck.classList.contains('on')?'✓':'';return;}
    const p=e.target.closest('[data-k]'); if(!p){menu.classList.remove('open');return;}
    const k=p.dataset.k;
    if(k==='more'){menu.classList.toggle('open');return;}
    menu.classList.remove('open');
    if(k==='add'){return;}
    pick(k);
  });
});
})();</script>"""


REF = [
    ("바탕", "숯빛 한 면(무늬 없음)", "단서판 · 서랍의 평평한 먹 면", "개요 한 장, 스크롤"),
    ("위 막대", "먹 띠 + 새긴 액자 ≡ + 세리프 프로젝트 이름 + 점선 괘선 · 「저장됨」", "「Evidence Board」 막대 + 점선", "≡ · 프로젝트 이름 · 저장 상태(펼친 화면은 ≡ 없음)"),
    ("표지", "흰 테 사진 카드(16:9) + 작은 연필 표식", "흰 테 삽화 카드", "표지 112dp(펼침 192dp), 누르면 표지 고르기"),
    ("제목 · 소개", "세리프 큰 제목 + 회색 한 줄", "서랍 머리(세리프 제목 + 회색 한 줄)", "누르면 그 자리에서 고치기, 빈 소개 = 「한 줄 소개 쓰기」"),
    ("찾기", "새긴 액자 칸", "액자 단추 · 빈 칸", "「이 프로젝트 검색 · 이름 · 본문」, 0.2초 뒤 찾기, 지우기 ×"),
    ("이어 쓰기", "먹 판 한 장 + 종이 한 장(마지막 블록) + 밝은 알약", "서랍 판 + 종이 + 밝은 알약", "「이어 쓰기 · 장」 · 블록 1줄(펼침 2줄) · 「이어 쓰기」(비었으면 「첫 장 쓰기」)"),
    ("분류 목록", "회백 종이 띠 + 새긴 아이콘 칸, 줄 48px(60dp)", "「Evidence Repository」 종이 띠", "원고 · 분류들 · 추리 보드 · 분류 추가 · 보관한 문서, 펼침 2칸"),
    ("새 문서 시트", "먹 판 시트 + 세리프 제목 · 알약 종류 두 줄 · 먹 입력칸 · 취소 / 만들기 알약", "서랍 판 · 선택지 알약", "종류 캡슐 한 줄 · 종류별 칸 · 「기타 ▾」 메뉴 · 만들기 꺼짐"),
    ("패널", "먹 판 서랍 + 세리프 이름 + 회색 짧은 선 · 새긴 단추 셋 · 먹 줄", "「Evidence Repository」 서랍", "반대 색 띠 패널 300dp(펼침 280dp 늘 보임)"),
    ("지금 항목 · 상태 표식", "회백 종이 띠 + 앱 보라 막대, 「쓰는 중」 금 구슬은 앱 그대로", "서랍의 종이 띠", "장식 금(금 선 · 금 장 번호)만 무채"),
    ("움직임", "새로 더한 것 없음", "—", "사무소에서 열 때 녹는 전환 · 패널 미끄러짐(그대로)"),
]


SECTIONS = [
    {"id": "v3-overview", "nav": "개요", "title": "개요 · 프로젝트 패널 · 새 문서 — 겉은 서랍, 쓰는 법은 지금 앱",
     "lede": "프로젝트 첫 화면(개요), 왼쪽 서랍(프로젝트 패널), 「새 문서」 시트. 무엇이 어디 있는지 · 누르는 순서 · 글은 지금 앱 코드 그대로 두고, "
             "겉만 게임 「Evidence Repository」 서랍 문법(먹 판 · 세리프 제목 · 회색 한 줄 · 회백 종이 띠)과 흰 테 사진 카드(표지)로 바꿨다. "
             "누르는 것 48dp · 글 14sp 기준(예외는 3판 맨 위). 상태 표식(보라 막대 · 금 구슬)은 앱 색 그대로, 장식 금만 뺐다.",
     "items": [ov_main(), ov_search(), ov_sheet(), ov_panel(), ov_light(), ov_wide()],
     "notes": '<h3 style="margin-top:20px">실물에서 가져온 것 · 앱에서 그대로 둔 것</h3>' + ref_table(REF)
              + '<p class="note v3-ref"><b>예시 세계</b> · 사용자 분류 「물건」 하나를 둔 프로젝트로 그렸다 — 앱에서는 사용자 분류가 있어야 시트에 「기타 ▾」 칸과 그 안의 「분류 추가」가 생긴다. '
                '국가는 「아직 없음」, 세력은 「왕립 감찰원」 하나.</p>'
              + '<p class="note v3-ref"><b>출처</b> · 프레임: allthings.how 「Silver Palace: How to Solve the Evidence Board…」(2026-12-15, 이미지 © Elementa Games) 갤러리 8 · 9(서랍 · 사진 카드). '
                '캡처는 저장소 · 아티팩트에 넣지 않았다. 앱: feature/home Overview.kt(OverviewContent · ProjectHeader · OverviewContinue · SearchHitRow · CategoryList · CatRow) · Covers.kt · Common.kt(categorySummary · Monogram) · NewDocSheet.kt, '
                'core/ui NewDocSheet.kt · Events.kt, app ProjectPanel.kt · Root.kt(패널 폭).</p>'
              + JS},
]
