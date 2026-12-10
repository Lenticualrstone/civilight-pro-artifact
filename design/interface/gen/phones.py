# -*- coding: utf-8 -*-
"""폰 화면 약식 그림. 원본은 기능별 시안 캔버스 · 탐정 시안 아티팩트.

예시 세계관 「유리등 항로」는 기존 시안과 같은 가상 내용.
"""
from lib import (INK, SURF, CONT, SEL, LINE, OUT, META, VIOLET, LINK, GOLD, GOLDT,
                 LILAC, ON_BAND, VIOLET_BAND, GOLD_BAND, STAGE, icon)


def tb(title, left="menu", right=""):
    l = icon(left, 18) if left else ""
    r = "".join(icon(n, 17, META) for n in right.split()) if right else ""
    return (f'<div class="tb">{l}<span style="flex:1;overflow:hidden;white-space:nowrap;'
            f'text-overflow:ellipsis">{title}</span>{r}</div>')


def fab(dark=False):
    bg, fg = (SURF, INK) if dark else (INK, SURF)
    return (f'<div style="position:absolute;right:14px;bottom:14px;width:48px;height:48px;'
            f'border-radius:16px;background:{bg};color:{fg};display:flex;align-items:center;'
            f'justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.18)">{icon("plus", 22, fg, 2)}</div>')


def cover(w, h, label="", star=False):
    s = (f'<span style="position:absolute;top:4px;right:4px">{icon("star", 11, GOLD, 2)}</span>'
         if star else "")
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:6px;background:{SEL};'
            f'border:1px solid {LINE};display:flex;align-items:flex-end;padding:5px;flex:none">{s}'
            f'<span class="sf" style="font-size:9px;line-height:1.3">{label}</span></div>')


def hourglass(size=120):
    c = "#9a9a9a"
    return (f'<svg width="{size}" height="{size * 1.45:.0f}" viewBox="0 0 100 145" fill="none" '
            f'stroke="{c}" stroke-width="1.4" aria-hidden="true">'
            f'<path d="M14 10h72M18 4h64l4 6M14 135h72M18 141h64l4-6"/>'
            f'<path d="M22 12c0 30 24 44 26 60-2 16-26 30-26 61M78 12c0 30-24 44-26 60 2 16 26 30 26 61"/>'
            f'<path d="M34 112c6-7 12-10 16-10s10 3 16 10" stroke="{VIOLET_BAND}" stroke-width="1.2"/>'
            f'<path d="M50 74v26" stroke="{VIOLET_BAND}" stroke-width="1" stroke-dasharray="2 3"/></svg>')


def frame_card(w=110):
    h = w * 1.5
    k = w * 0.08
    def poly(x, y, ww, hh):
        return (f"{x+k},{y} {x+ww-k},{y} {x+ww},{y+k} {x+ww},{y+hh-k} {x+ww-k},{y+hh} "
                f"{x+k},{y+hh} {x},{y+hh-k} {x},{y+k}")
    return (f'<svg width="{w + 14}" height="{h + 14:.0f}" viewBox="0 0 {w + 14} {h + 14:.0f}" fill="none" aria-hidden="true">'
            f'<polygon points="{poly(12, 12, w, h)}" stroke="#6a6a6a" stroke-width="1"/>'
            f'<polygon points="{poly(2, 2, w, h)}" stroke="#a8a8a8" stroke-width="1.2"/>'
            f'<polygon points="{poly(9, 9, w - 14, h - 14)}" fill="#2a2a2a" stroke="none"/></svg>')


# ── 홈 · 서재 · 패널 · 개요 ────────────────────────────────

def home(view="hourglass"):
    art = hourglass(96) if view == "hourglass" else frame_card(104)
    return (f'<div class="ph" style="background:{STAGE};border-color:#333">'
            f'<div style="display:flex;align-items:center;gap:8px;padding:30px 14px 0;color:{ON_BAND};font-size:13px">'
            f'<span style="width:30px;height:30px;border-radius:50%;border:1px solid #555;display:flex;'
            f'align-items:center;justify-content:center">{icon("menu", 15, ON_BAND)}</span>'
            f'<span style="flex:1;font-weight:700">사무소</span>'
            f'<span style="width:30px;height:30px;border-radius:50%;border:1px solid #555;display:flex;'
            f'align-items:center;justify-content:center">{icon("shelf", 15, ON_BAND)}</span></div>'
            f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">{art}</div>'
            f'<div style="padding:0 20px 18px;text-align:center;color:#eeeeee">'
            f'<div class="sf" style="font-size:18px;font-weight:700">유리등 항로</div>'
            f'<div style="font-size:11px;color:#a8a8a8;margin-top:4px">안개 바다를 건너는 등대선 이야기</div>'
            f'<div style="display:flex;gap:5px;justify-content:center;margin:12px 0">'
            + "".join(f'<span style="width:{14 if i == 1 else 5}px;height:5px;border-radius:3px;'
                      f'background:{"#eeeeee" if i == 1 else "#555"}"></span>' for i in range(4)) +
            f'</div><div style="display:inline-flex;padding:9px 34px;border-radius:999px;background:#eeeeee;'
            f'color:{INK};font-size:13px;font-weight:700">열기</div></div></div>')


def library():
    covers = [("유리등 항로", True), ("겨울 정원의 계약", True), ("은빛 기록관", False),
              ("소금 공국 연대기", False), ("등불조합", False)]
    grid = "".join(f'<div style="display:flex;flex-direction:column;gap:4px">{cover(70, 93, "", s)}'
                   f'<span style="font-size:9.5px;line-height:1.3">{n}</span></div>' for n, s in covers)
    return (f'<div class="ph">{tb("서재", "menu", "search")}'
            f'<div style="padding:12px;display:flex;flex-direction:column;gap:12px">'
            f'<div style="border:1px solid {LINE};border-radius:14px;padding:10px;display:flex;gap:10px">'
            f'{cover(48, 64, "", True)}<div style="flex:1;min-width:0">'
            f'<div style="font-size:10px;color:{LILAC}">이어 쓰기</div>'
            f'<div style="font-size:12.5px;font-weight:700">유리등 항로</div>'
            f'<div class="mt" style="font-size:10px">3장 · 어제 23:40</div>'
            f'<div style="margin-top:6px;display:inline-flex;padding:5px 14px;border-radius:999px;background:{INK};'
            f'color:{SURF};font-size:11px;font-weight:700">이어 쓰기</div></div></div>'
            f'<div class="seg" style="align-self:flex-start"><span class="on">진행 중 5</span><span>보관 1</span></div>'
            f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px">{grid}</div>'
            f'</div>{fab()}</div>')


def band_panel(kind="library"):
    if kind == "library":
        items = [("home", "홈", False), ("shelf", "서재", True), ("star", "즐겨찾기", False),
                 ("note", "조사 노트", False), ("lock", "가린 항목", False)]
        top = (f'<div style="padding:30px 16px 14px;font-size:15px;font-weight:700">Civilight</div>')
        mid = ""
    else:
        items = [("home", "개요", True), ("note", "원고", False), ("eye", "노드", False), ("shelf", "위키", False)]
        btn = "".join(f'<span style="flex:1;height:36px;border-radius:10px;border:1px solid #4a4a4a;display:flex;'
                      f'align-items:center;justify-content:center">{icon(n, 15, ON_BAND)}</span>'
                      for n in ("shelf", "gear", "star"))
        top = (f'<div style="padding:30px 16px 10px"><div class="sf" style="font-size:15px;font-weight:700">유리등 항로</div>'
               f'<div style="display:flex;gap:6px;margin-top:10px">{btn}</div>'
               f'<div style="margin-top:10px;height:34px;border-radius:999px;background:#2e2e2e;display:flex;align-items:center;'
               f'gap:6px;padding:0 12px;font-size:11px;color:#a8a8a8">{icon("search", 13, "#a8a8a8")}이 프로젝트에서 찾기</div></div>')
        mid = (f'<div style="padding:10px 16px 4px;font-size:10px;color:{GOLD_BAND}">원고</div>'
               f'<div style="padding:5px 16px;font-size:12px;color:{ON_BAND}">3장 · 첫 번째 등</div>'
               f'<div style="padding:5px 16px;font-size:12px;color:{ON_BAND}">2장 · 잔향</div>')
    rows = "".join(
        f'<div style="display:flex;align-items:center;gap:10px;margin:2px 8px;padding:9px 10px;border-radius:10px;'
        f'font-size:13px;{"background:#3A3842;font-weight:700;color:#fcfcfc" if cur else "color:" + ON_BAND}">'
        f'{icon(i, 16, VIOLET_BAND if cur else ON_BAND)}{t}</div>' for i, t, cur in items)
    return (f'<div class="ph" style="flex-direction:row;background:{CONT}">'
            f'<div class="band" style="width:200px;display:flex;flex-direction:column">{top}{rows}{mid}'
            f'<div style="flex:1"></div><div style="display:flex;align-items:center;gap:10px;padding:14px 18px 20px;'
            f'font-size:12.5px;color:{ON_BAND}">{icon("gear", 16, ON_BAND)}{"설정" if kind == "library" else "앱 설정"}</div></div>'
            f'<div style="flex:1;opacity:.5"></div></div>')


def overview():
    cats = [("원고", "장 3 · 블록 117"), ("인물", "12명 · 하늬, 무진…"), ("국가", "3개"), ("세력", "3개"),
            ("장소", "6곳"), ("용어", "9개"), ("사건", "5개 · 연표"), ("노드", "노드 31")]
    rows = "".join(f'<div class="row" style="justify-content:space-between"><span style="font-weight:500">{a}</span>'
                   f'<span class="mt" style="font-size:10px">{b}</span></div>' for a, b in cats)
    return (f'<div class="ph">{tb("개요", "menu", "search")}'
            f'<div style="height:72px;background:{SEL};border-bottom:1px solid {LINE};margin:0"></div>'
            f'<div style="padding:10px 12px 6px"><div class="sf" style="font-size:15px;font-weight:700">유리등 항로</div>'
            f'<div class="mt" style="font-size:10px">안개 바다를 건너는 등대선의 견습 항해사 이야기</div></div>'
            f'{rows}<div class="row" style="color:{META}">{icon("plus", 13, META)}분류 추가</div>'
            f'<div class="row" style="color:{META}">보관한 문서 2</div>{fab()}</div>')


def new_doc_sheet():
    chips = ["장", "인물", "국가", "세력", "장소", "용어", "사건", "그 밖 ▾"]
    pills = "".join(f'<span style="padding:4px 10px;border-radius:999px;font-size:11px;white-space:nowrap;'
                    f'{"background:" + INK + ";color:" + SURF + ";font-weight:700" if c == "인물" else "border:1px solid " + LINE}">{c}</span>'
                    for c in chips)
    def field(label, val, ph=False):
        return (f'<label style="display:flex;flex-direction:column;gap:4px;font-size:10.5px;color:{META}">{label}'
                f'<span style="height:34px;border:1px solid {OUT};border-radius:10px;display:flex;align-items:center;'
                f'padding:0 10px;font-size:12px;color:{META if ph else INK}">{val}</span></label>')
    return (f'<div class="ph" style="background:#8a8a8a">'
            f'<div style="flex:1"></div><div style="background:{SURF};border-radius:20px 20px 0 0;padding:10px 14px 16px;'
            f'display:flex;flex-direction:column;gap:10px">'
            f'<span style="align-self:center;width:32px;height:4px;border-radius:2px;background:{OUT}"></span>'
            f'<div style="font-size:13px;font-weight:700">새 문서</div>'
            f'<div style="display:flex;gap:5px;flex-wrap:wrap">{pills}</div>'
            f'{field("이름", "하늬")}{field("한 줄 설명 (선택)", "견습 항해사", True)}'
            f'{field("소속 (선택)", "북해 연합 › 등불조합")}'
            f'<div style="height:38px;border-radius:999px;background:{INK};color:{SURF};font-size:13px;font-weight:700;'
            f'display:flex;align-items:center;justify-content:center">만들기</div></div></div>')


# ── 원고 · 노드 ──────────────────────────────────────────

def avatar(ch, size=26):
    return (f'<span style="width:{size}px;height:{size}px;border-radius:50%;border:1.5px solid {INK};background:{SURF};'
            f'display:flex;align-items:center;justify-content:center;font-size:{size * .42:.0f}px;font-weight:700;flex:none">{ch}</span>')


def line_block(ch, name, text):
    return (f'<div style="display:flex;gap:8px;padding:6px 12px">{avatar(ch)}<div style="min-width:0">'
            f'<div style="font-size:10.5px;font-weight:700">{name}</div>'
            f'<div style="font-size:12px;line-height:1.5">{text}</div></div></div>')


def composer(mode="대사", inner_only=False):
    segs = "".join(f'<span class="{"on" if m == mode else ""}">{m}</span>' for m in ("대사", "지침", "장면"))
    if mode == "대사":
        left = avatar("하", 30)
        box = (f'<span style="flex:1;height:34px;border:1px solid {OUT};border-radius:999px;display:flex;'
               f'align-items:center;padding:0 12px;font-size:11.5px;color:{META}">하늬의 대사</span>')
    elif mode == "지침":
        left = (f'<span style="width:30px;height:30px;border-radius:50%;border:1px solid {OUT};display:flex;'
                f'align-items:center;justify-content:center;flex:none">{icon("clip", 15, INK)}</span>')
        box = (f'<span style="flex:1;height:34px;border:1.5px dashed {OUT};border-radius:12px;display:flex;'
               f'align-items:center;padding:0 12px;font-size:11.5px;color:{META}">지침</span>')
    else:
        left = ""
        box = (f'<span style="flex:1;height:34px;border:1px solid {OUT};border-radius:2px;display:flex;'
               f'align-items:center;padding:0 12px;font-size:11.5px;color:{META}">장면 설명</span>')
    send = (f'<span style="width:32px;height:32px;border-radius:50%;background:{VIOLET};display:flex;'
            f'align-items:center;justify-content:center;flex:none">{icon("send", 15, SURF, 2.2)}</span>')
    return (f'<div style="border-top:1px solid {SEL};padding:8px 10px 12px;background:{SURF};display:flex;'
            f'flex-direction:column;gap:8px"><div class="seg" style="align-self:flex-start;width:184px;'
            f'justify-content:space-between">{segs}</div><div style="display:flex;gap:8px;align-items:center">'
            f'{left}{box}{send}</div></div>')


def editor():
    return (f'<div class="ph">{tb("3장 · 첫 번째 등", "menu")}'
            f'<div style="flex:1;display:flex;flex-direction:column;gap:2px;padding-top:6px;overflow:hidden">'
            f'<div class="band" style="padding:9px 14px;font-size:11.5px;line-height:1.5">'
            f'<div style="font-size:9.5px;color:{GOLD_BAND};margin-bottom:2px">장면</div>'
            f'선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다.</div>'
            f'{line_block("무", "무진", "그러니까 더더욱 대답하지 마. 등이 꺼지면 우리도 길을 잃는다.")}'
            f'<div style="margin:4px 12px;border:1.5px dashed {OUT};border-radius:12px;padding:7px 10px;'
            f'font-size:11.5px;color:{META}">하늬, 발자국을 따라 무릎을 꿇는다.</div>'
            f'{line_block("하", "하늬", "이건… 제 발자국이 아니에요.")}</div>{composer("대사")}</div>')


def composer_strip():
    out = []
    for m, note in (("대사", "왼쪽 = 화자 프로필(눌러 화자 바꾸기) · 알약 입력란"),
                    ("지침", "왼쪽 = 첨부(다른 문서 · 이미지) · 점선 입력란"),
                    ("장면", "왼쪽 버튼이 제자리 가운데로 작아지고 입력란이 넓어짐 · 각진 입력란")):
        out.append(f'<div style="width:300px;display:flex;flex-direction:column;gap:6px;flex:none">'
                   f'<div style="border:1px solid {OUT};border-radius:16px;overflow:hidden">{composer(m)}</div>'
                   f'<div class="mt" style="font-size:11.5px">{m} — {note}</div></div>')
    return out


def block_menu():
    items = ["수정", "지침으로 바꾸기", "위로", "아래로", "아래에 끼워 넣기", "지우기"]
    rows = "".join(f'<div style="padding:8px 14px;font-size:12px;{"border-top:1px solid " + SEL if i == 5 else ""}">{t}</div>'
                   for i, t in enumerate(items))
    return (f'<div class="ph">{tb("3장 · 첫 번째 등", "menu")}'
            f'<div style="flex:1;position:relative;padding-top:8px;background:{CONT}">'
            f'<div style="margin:0 8px;background:{SURF};border-radius:12px;box-shadow:0 6px 16px rgba(0,0,0,.16);'
            f'transform:scale(1.02)">{line_block("하", "하늬", "이건… 제 발자국이 아니에요.")}</div>'
            f'<div style="position:absolute;left:60px;top:84px;width:170px;background:{SURF};border:1px solid {LINE};'
            f'border-radius:12px;box-shadow:0 4px 12px rgba(0,0,0,.12)">{rows}</div>'
            f'<div class="mt" style="position:absolute;left:14px;right:14px;bottom:12px;font-size:10.5px">'
            f'누른 채 움직이면 메뉴가 닫히고 끌어 옮김</div></div></div>')


def nodes():
    def node(x, y, label, shape, sel=False):
        ring = f"box-shadow:0 0 0 2px {VIOLET};" if sel else ""
        if shape == "circle":
            sh = f"border-radius:50%;border:1.5px solid {INK}"
        elif shape == "double":
            sh = f"border-radius:50%;border:3px double {INK}"
        elif shape == "shield":
            sh = f"border-radius:4px 4px 16px 16px;border:1.5px solid {INK}"
        else:
            sh = f"border-radius:4px;border:1.5px solid {INK}"
        return (f'<div style="position:absolute;left:{x}px;top:{y}px;display:flex;flex-direction:column;align-items:center;gap:3px">'
                f'<span style="width:34px;height:34px;background:{SURF};{sh};{ring}"></span>'
                f'<span style="font-size:10px">{label}</span></div>')
    lines = (f'<svg width="260" height="440" style="position:absolute;left:0;top:0" aria-hidden="true">'
             f'<path d="M95 95 L180 160 M95 95 L60 230 M180 160 L150 300 M60 230 L150 300 M180 160 L270 120" '
             f'stroke="{OUT}" stroke-width="1.3" fill="none"/></svg>')
    labels = (f'<span style="position:absolute;left:120px;top:112px;font-size:9.5px;color:{LINK};background:{SURF};padding:0 3px">스승</span>'
              f'<span style="position:absolute;left:38px;top:150px;font-size:9.5px;color:{LINK};background:{SURF};padding:0 3px">소속</span>')
    dots = f"background-image:radial-gradient({LINE} 1px, transparent 1px);background-size:16px 16px"
    return (f'<div class="ph">{tb("노드", "menu", "search")}'
            f'<div style="flex:1;position:relative;{dots}">{lines}{labels}'
            f'{node(78, 78, "하늬", "circle", True)}{node(163, 143, "무진", "circle")}'
            f'{node(43, 213, "등불조합", "shield")}{node(133, 283, "북해 연합", "double")}'
            f'{node(236, 103, "잔향", "square")}</div></div>')


# ── 위키 · 사건 · 조사 노트 ───────────────────────────────

def wiki_doc():
    return (f'<div class="ph"><div class="tb">{icon("back", 18)}<span style="flex:1">하늬</span>'
            f'{icon("star", 17, GOLD, 2)}{icon("unlock", 17, META)}</div>'
            f'<div style="padding:12px;display:flex;flex-direction:column;gap:10px;overflow:hidden">'
            f'<div style="display:flex;gap:10px;align-items:center">{avatar("하", 44)}<div>'
            f'<div class="sf" style="font-size:16px;font-weight:700">하늬</div>'
            f'<div class="mt" style="font-size:10px">견습 항해사</div>'
            f'<span style="font-size:9.5px;color:{LILAC};background:#EFECF6;border-radius:999px;padding:1px 7px">북해 연합 › 등불조합</span></div></div>'
            f'<div style="border:1px solid {LINE};border-radius:12px;overflow:hidden">'
            f'<div style="height:3px;background:{GOLD}"></div>'
            + "".join(f'<div style="display:flex;padding:5px 10px;font-size:10.5px;border-top:1px solid {CONT}">'
                      f'<span style="width:52px;color:{META}">{a}</span><span>{b}</span></div>'
                      for a, b in (("나이", "열일곱"), ("출신", "북항"), ("배", "등대선 7호"))) +
            f'</div><div class="sf" style="font-size:13px;font-weight:700">1. 개요</div>'
            f'<div class="sf" style="font-size:11.5px;line-height:1.7"><span style="color:{LINK};text-decoration:underline">'
            f'유리등</span>을 지키는 견습 항해사. 안개 속에서 길을 읽는다<sup style="color:{LINK}">[1]</sup>.</div>'
            f'<div style="border-left:2px solid {OUT};padding-left:10px" class="sf">'
            f'<div style="font-size:11.5px">「등이 꺼지면 우리도 길을 잃는다.」</div><div class="mt" style="font-size:10px">— 무진</div></div>'
            f'<div style="border:1px solid {LINE};border-radius:10px;display:flex;overflow:hidden">'
            f'<span style="width:44px;background:#3E4A6B;flex:none"></span><div style="padding:6px 10px">'
            f'<div style="font-size:11.5px;font-weight:700">밤바다 남색</div><div class="mt" style="font-size:10px">하늬의 대표색</div></div></div>'
            f'</div></div>')


def keyboard_bar():
    tools = ["블록", "링크", "각주", "바꾸기", "내리기"]
    t = "".join(f'<span style="flex:1;text-align:center;font-size:11px;padding:8px 0">{x}</span>' for x in tools)
    sug = "".join(f'<div style="padding:6px 12px;font-size:11.5px;{"background:" + SEL if i == 0 else ""}">{x}</div>'
                  for i, x in enumerate(["유리등", "유리등 항로 (프로젝트)", "「유리」 새 문서로 만들기"]))
    return (f'<div class="ph"><div class="tb">{icon("back", 18)}<span style="flex:1">하늬</span>{icon("unlock", 17, META)}</div>'
            f'<div class="sf" style="padding:12px;font-size:11.5px;line-height:1.7;flex:1">'
            f'안개 속에서 길을 읽는다. [[유리<span style="border-left:1.5px solid {INK};margin-left:1px"></span></div>'
            f'<div style="border-top:1px solid {LINE};background:{SURF}">{sug}</div>'
            f'<div style="display:flex;border-top:1px solid {LINE};background:{CONT}">{t}</div>'
            f'<div style="height:150px;background:#d4d4d4;display:grid;grid-template-columns:repeat(10,minmax(0,1fr));'
            f'gap:4px;padding:8px 5px">'
            + "".join(f'<span style="background:{SURF};border-radius:4px;height:28px"></span>' for _ in range(30)) +
            f'</div></div>')


def swatch_picker():
    chips = "".join(f'<span style="width:26px;height:26px;border-radius:6px;background:{c};'
                    f'{"box-shadow:0 0 0 2px " + SURF + ",0 0 0 3.5px " + INK if i == 0 else ""}"></span>'
                    for i, c in enumerate(["#3E4A6B", "#6E6491", "#76685A", "#8A5A5A", "#4E6B5A"]))
    return (f'<div class="ph" style="background:#8a8a8a"><div style="flex:1"></div>'
            f'<div style="background:{SURF};border-radius:20px 20px 0 0;padding:10px 14px 16px;display:flex;'
            f'flex-direction:column;gap:12px"><span style="align-self:center;width:32px;height:4px;border-radius:2px;background:{OUT}"></span>'
            f'<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:13px;font-weight:700">색 고르기</span>'
            f'<span class="seg"><span class="on">막대</span><span>판</span></span></div>'
            f'<div style="display:flex;gap:8px">{chips}</div>'
            + "".join(f'<div style="display:flex;align-items:center;gap:8px;font-size:10.5px"><span style="width:28px;color:{META}">{n}</span>'
                      f'<span style="flex:1;height:8px;border-radius:4px;background:linear-gradient(90deg,{a},{b})"></span></div>'
                      for n, a, b in (("색상", "#8a5a5a", "#4e6b5a"), ("채도", "#7a7a7a", "#3E4A6B"), ("밝기", "#111", "#e8e8e8"))) +
            f'<div style="display:flex;gap:8px;align-items:center"><span style="flex:1;height:32px;border:1px solid {OUT};border-radius:10px;'
            f'display:flex;align-items:center;padding:0 10px;font-size:11.5px">#3E4A6B</span>'
            f'<span style="height:32px;border:1px solid {OUT};border-radius:10px;display:flex;align-items:center;gap:5px;padding:0 10px;font-size:11px">'
            f'{icon("eye", 14)}사진</span></div>'
            f'<div style="height:38px;border-radius:999px;background:{INK};color:{SURF};font-size:13px;font-weight:700;'
            f'display:flex;align-items:center;justify-content:center">완료</div></div></div>')


def timeline():
    ev = [("1021", "등대선 7호 출항", ""), ("1024", "안개 협약", "속한 사건 2"), ("~1030경", "북항 화재", ""),
          ("1031", "잔향 사건", "")]
    rows = "".join(f'<div style="display:flex;gap:10px;padding:9px 12px;border-bottom:1px solid {CONT};align-items:baseline">'
                   f'<span style="width:54px;font-size:11px;color:{GOLDT};font-weight:700;flex:none">{y}</span>'
                   f'<span style="font-size:12px;flex:1">{t}</span><span class="mt" style="font-size:9.5px">{s}</span></div>'
                   for y, t, s in ev)
    return (f'<div class="ph">{tb("사건", "back", "search")}'
            f'<div class="mt" style="padding:8px 12px;font-size:10px">때 순서 · 같은 해 안에서만 꾹 눌러 끌기</div>{rows}'
            f'<div style="padding:12px 12px 4px;font-size:10.5px;color:{META}">때 모름</div>'
            f'<div style="display:flex;gap:10px;padding:9px 12px;border-bottom:1px solid {CONT}">'
            f'<span style="width:54px;font-size:11px;color:{META}">—</span><span style="font-size:12px">등불조합 결성</span></div>{fab()}</div>')


def notes():
    items = [("가스등 기록 사진", "고정 · 어제", True), ("등대선 구조 메모", "고정 · 12월 2일", True),
             ("안개 속 소리 묘사 모음", "오늘 10:12", False), ("뱃사람 은어 링크", "어제", False),
             ("북항 지도 스케치", "12월 1일", False)]
    rows = "".join(f'<div class="row" style="flex-direction:column;align-items:flex-start;gap:2px;padding:9px 12px">'
                   f'<span style="display:flex;gap:5px;align-items:center;font-weight:500">'
                   f'{icon("pin", 11, GOLD, 2) if p else ""}{t}</span><span class="mt" style="font-size:10px">{m}</span></div>'
                   for t, m, p in items)
    return (f'<div class="ph">{tb("조사 노트", "menu", "search")}<div style="flex:1">{rows}</div>'
            f'<div style="margin:10px;height:40px;border:1px solid {OUT};border-radius:999px;display:flex;align-items:center;'
            f'padding:0 14px;font-size:12px;color:{META}">메모 적기…</div></div>')


# ── 설정 ────────────────────────────────────────────────

def seg(opts, on):
    return '<span class="seg">' + "".join(f'<span class="{"on" if o == on else ""}">{o}</span>' for o in opts) + "</span>"


def toggle(on=True):
    return (f'<span style="width:34px;height:20px;border-radius:999px;background:{INK if on else OUT};position:relative;flex:none">'
            f'<span style="position:absolute;top:2px;{"right" if on else "left"}:2px;width:16px;height:16px;border-radius:50%;'
            f'background:{SURF}"></span></span>')


def effects():
    def r(label, ctrl):
        return (f'<div style="padding:8px 12px;border-bottom:1px solid {CONT};display:flex;flex-direction:column;gap:5px">'
                f'<span style="font-size:11.5px">{label}</span>{ctrl}</div>')
    def t(label, on=True):
        return (f'<div style="padding:9px 12px;border-bottom:1px solid {CONT};display:flex;justify-content:space-between;'
                f'align-items:center;font-size:11.5px">{label}{toggle(on)}</div>')
    return (f'<div class="ph">{tb("화면 효과", "back")}<div style="overflow:hidden">'
            f'{r("뒤 배경 처리", seg(["어둡게만", "배경 블러", "서리유리"], "어둡게만"))}'
            f'{r("서리유리 세기", seg(["강하게", "적당히", "약하게"], "적당히"))}'
            f'{r("연결 줄 두께", seg(["얇게", "보통", "굵게"], "보통"))}'
            f'{t("큰 연출 (밀랍 봉인 · 모래시계 · 금 리본)")}'
            f'{r("연출 품질", seg(["높음", "보통", "낮음"], "보통"))}'
            f'{t("기울이면 따라 움직임")}'
            f'{r("홈 배치", seg(["전체 화면", "무대 안"], "전체 화면"))}'
            f'{r("홈 보기", seg(["모래시계", "현상 액자"], "현상 액자"))}</div></div>')


def terms():
    return (f'<div class="ph">{tb("용어 · 말투", "back")}'
            f'<div style="margin:12px;border:1px solid {LINE};border-radius:14px;padding:12px;background:{CONT}">'
            f'<div class="mt" style="font-size:10px">미리보기</div>'
            f'<div style="font-size:12.5px;font-weight:700;margin-top:4px">추리 보드 · 조사 수첩 · 기밀 서고</div>'
            f'<div style="font-size:11.5px;margin-top:4px;line-height:1.6">「새 단서를 조사 수첩에 담았어요.」</div></div>'
            f'<div style="padding:4px 12px;display:flex;flex-direction:column;gap:6px"><span style="font-size:11.5px">용어</span>'
            f'{seg(["표준", "탐정", "탐정 몰입"], "탐정")}</div>'
            f'<div style="padding:10px 12px;display:flex;flex-direction:column;gap:6px"><span style="font-size:11.5px">말투</span>'
            f'{seg(["조수체", "탐정 독백체"], "조수체")}</div>'
            f'<div class="mt" style="padding:6px 12px;font-size:10px">화면 글자만 바뀌어요. 파일에 저장된 이름은 그대로예요.</div></div>')


ICON_GLYPHS = [
    ("한 색 펜촉 불꽃", '<path d="M50 18c10 14 16 24 16 36a16 16 0 0 1-32 0c0-12 6-22 16-36z"/><path d="M50 46v24M42 76h16"/>'),
    ("불꽃 펜촉", '<path d="M50 16 66 50 50 84 34 50z"/><path d="M50 50v34"/><circle cx="50" cy="48" r="4"/>'),
    ("펜촉 불꽃", '<path d="M36 80h28L50 28z"/><path d="M50 50v30"/>'),
    ("책에서 오르는 불", '<path d="M22 72c10-6 20-6 28 0 8-6 18-6 28 0"/><path d="M50 62c8-10 10-18 0-32-10 14-8 22 0 32z"/>'),
    ("두 색 불꽃", '<path d="M50 20c12 16 18 26 18 38a18 18 0 0 1-36 0c0-12 6-22 18-38z"/><path d="M50 50c5 6 7 10 7 14a7 7 0 0 1-14 0c0-4 2-8 7-14z"/>'),
    ("먹 바탕 한 색 불꽃", '<path d="M50 24c9 13 14 22 14 32a14 14 0 0 1-28 0c0-10 5-19 14-32z"/>'),
    ("먹 바탕 불꽃 펜촉", '<path d="M50 20 64 52 50 80 36 52z"/>'),
    ("먹 바탕 책 불꽃", '<path d="M26 70c8-5 16-5 24 0 8-5 16-5 24 0"/><path d="M50 60c7-9 8-15 0-28-8 13-7 19 0 28z"/>'),
]


def icon_grid():
    cells = []
    for i, (name, path) in enumerate(ICON_GLYPHS):
        dark = name.startswith("먹 바탕")
        bg, fg = (INK, SURF) if dark else (SURF, INK)
        ring = f"box-shadow:0 0 0 2px {SURF},0 0 0 4px {VIOLET};" if i == 0 else f"border:1px solid {LINE};"
        cells.append(f'<div style="display:flex;flex-direction:column;align-items:center;gap:4px">'
                     f'<span style="width:56px;height:56px;border-radius:50%;background:{bg};{ring}display:flex;align-items:center;justify-content:center">'
                     f'<svg width="40" height="40" viewBox="0 0 100 100" fill="none" stroke="{fg}" stroke-width="5" '
                     f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg></span>'
                     f'<span style="font-size:9px;text-align:center;line-height:1.3;height:24px">{name}</span></div>')
    return (f'<div class="ph">{tb("앱 아이콘", "back")}'
            f'<div style="padding:14px 12px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 8px">{"".join(cells)}</div>'
            f'<div class="mt" style="padding:0 12px;font-size:10px">첫 칸 = 기본. 바꾸면 앱이 닫혀서 먼저 확인을 받아요.</div></div>')


def ink_drop_strip():
    frames = [
        ("0.0초 · 빈 바탕", ""),
        ("0.3초 · 방울이 떨어짐", f'<circle cx="60" cy="40" r="6" fill="{INK}"/>'),
        ("0.7초 · 바탕 원이 번짐", f'<circle cx="60" cy="60" r="34" fill="none" stroke="{INK}" stroke-width="1.5"/><circle cx="60" cy="60" r="7" fill="{INK}"/>'),
        ("1.6초 · 불꽃으로 솟아 아이콘", f'<circle cx="60" cy="60" r="38" fill="none" stroke="{INK}" stroke-width="1.5"/>'
                                     f'<path d="M60 30c10 13 15 22 15 32a15 15 0 0 1-30 0c0-10 5-19 15-32z" fill="none" stroke="{INK}" stroke-width="2.5"/>'
                                     f'<path d="M60 58v20M53 84h14" stroke="{INK}" stroke-width="2.5"/>'),
    ]
    out = []
    for cap, svg in frames:
        out.append(f'<div style="display:flex;flex-direction:column;gap:6px;align-items:center;flex:none">'
                   f'<svg width="120" height="120" viewBox="0 0 120 120" style="background:{SURF};border:1px solid {LINE};'
                   f'border-radius:14px" aria-hidden="true">{svg}</svg><span class="mt">{cap}</span></div>')
    return out
