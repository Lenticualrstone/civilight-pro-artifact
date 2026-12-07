"""4. 위키형 페이지 (카드 + 세부사항): 구성 컴포넌트 + 세부 화면 3개.
레이아웃·데이터는 시안 A의 wikiCards / wikiDetail / wikiCompact / wikiWide, WIKI에서 옮기고 색만 라일락 레이븐 토큰으로 바꿨다.
- 인포박스 머리는 일반 면(반대 색 띠 아님). 반대 색 띠는 독바만.
- 각주 번호·목차 번호·섹션 번호 = --p, 북마크 별표 = --mark(일반 면 위에만).
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import *

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"

# 꺼진 별표(선). lib.py는 고치지 않고 여기서만 추가한다.
IC['staro'] = '<path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/>'


def T(s, **kw):
    """템플릿 문자열의 [[NAME]]을 바꾼다. {{ hole }}은 그대로 둔다(f-string 중괄호 피하기)."""
    kw.setdefault('SANS', SANS)
    kw.setdefault('SERIF', SERIF)
    return re.sub(r'\[\[(\w+)\]\]', lambda m: str(kw[m.group(1)]) if m.group(1) in kw else m.group(0), s)


# ---------- 예시 세계관 위키 (시안 A WIKI에서 HTML만 벗겨 옮김; 각주는 [텍스트, 각주 번호]) ----------
WIKI = [
    dict(id='haneui', k='인물', c='char', ti='하늬', al='윤하늬 · 견습 항해사', ep='안개를 듣는 아이',
         sm='등대선 「여름별」의 견습 항해사. 안개해의 잔향을 유난히 또렷하게 듣는다.', tg=['주인공', '여름별'],
         info=[['본명', '윤하늬', 0], ['나이', '17세', 0], ['소속', '등대선 「여름별」', 0], ['직책', '견습 항해사', 0], ['특징', '잔향을 듣는다', 1]],
         sec=[['개요', '「유리등 항로」의 주인공. 북항 단애에서 자랐고, 열다섯 살에 등대선 「여름별」에 올랐다. 안개해를 건너는 배에서 가장 어린 선원이다.', 0],
              ['외형', '짧게 자른 검은 머리, 소금기에 바랜 남색 외투. 오른손 손등에 유리등 심지를 갈다 생긴 작은 화상 자국이 있다.', 0],
              ['성격', '겁이 많지만 묻는 것을 멈추지 않는다. 규칙보다 이유를 먼저 알고 싶어 해서 무진과 자주 부딪힌다.', 0],
              ['작중 행적', '2장 「잔향」에서 안개 속 어머니의 목소리를 듣는다. 무진의 경고에도 대답할지 망설이는 장면이 이야기의 첫 분기점이다.', 2]],
         fns=['본인은 자각하지 못한다. 2장에서 처음 드러난다.', '분기 A(대답하지 않는다)와 B(대답한다)는 관계 지도의 분기점 노드로 관리한다.'],
         rel=[['mujin', '스승'], ['yeoul', '어머니 · 실종'], ['lamp', '물려받은 등']]),
    dict(id='mujin', k='인물', c='char', ti='무진', al='「여름별」 선장 · 등지기', ep='꺼진 등을 기억하는 사람',
         sm='「여름별」의 늙은 선장이자 등지기. 등불조합을 떠난 이유를 말하지 않는다.', tg=['조력자', '등불조합'],
         info=[['나이', '61세', 0], ['소속', '등대선 「여름별」', 0], ['이전 소속', '등불조합', 0], ['직책', '선장 · 등지기', 0]],
         sec=[['개요', '안개해를 서른 번 넘게 건넌 선장. 말수가 적고, 규칙을 어긴 선원은 다음 항구에 내려 버린다.', 0],
              ['과거', '등불조합의 수석 등지기였으나 어느 겨울 조합을 떠났다.', 1]],
         fns=['떠난 이유는 3장 B 분기에서만 밝혀진다.'], rel=[['haneui', '제자'], ['guild', '전 조합원']]),
    dict(id='yeoul', k='인물', c='char', ti='여울', al='윤여울', ep='안개 속의 목소리',
         sm='하늬의 어머니. 7년 전 안개해에서 실종되었다. 그 목소리가 잔향으로 들려온다.', tg=['수수께끼'],
         info=[['본명', '윤여울', 0], ['상태', '실종 (7년 전)', 0], ['관계', '하늬의 어머니', 0]],
         sec=[['개요', '북항의 항로 측량사였다. 마지막 항해 기록은 「유리등이 스스로 꺼졌다」는 한 줄로 끝난다.', 0]],
         fns=[], rel=[['haneui', '딸'], ['fogsea', '사라진 곳']]),
    dict(id='lamp', k='용어', c='term', ti='유리등', al='琉璃燈', ep='기억을 태우는 등',
         sm='안개해에서 길을 비추는 등. 등지기의 기억을 연료로 태운다고 전해진다.', tg=['도구', '핵심 설정'],
         info=[['분류', '항해 도구', 0], ['연료', '등지기의 기억', 0], ['관리', '등불조합', 0]],
         sec=[['개요', '안개해를 건너는 유일한 길잡이. 불이 밝을수록 등지기는 무언가를 하나씩 잊는다.', 0],
              ['설정', '꺼진 유리등은 다시 켤 수 없다. 그래서 등지기는 대개 한 번에 한 척의 배만 맡는다.', 0]],
         fns=[], rel=[['fogsea', '길잡이'], ['guild', '관리 단체']]),
    dict(id='echo', k='용어', c='term', ti='잔향', al='안개 메아리', ep='대답하면 안 되는 목소리',
         sm='안개가 사람의 목소리를 흉내 내는 현상. 대답한 사람은 안개 쪽으로 걸어간다.', tg=['현상'],
         info=[['분류', '자연 현상', 0], ['발생', '안개해 전역', 0]],
         sec=[['개요', '잔향은 듣는 사람이 가장 그리워하는 목소리로 들린다.', 0]], fns=[], rel=[['fogsea', '발생지']]),
    dict(id='fogsea', k='설정', c='set', ti='안개해', al='북쪽 바다', ep='지도가 통하지 않는 바다',
         sm='항상 안개에 덮인 북쪽 바다. 나침반이 돌고, 유리등만이 방향을 알려 준다.', tg=['장소'],
         info=[['종류', '바다', 0], ['위치', '북항 단애 북쪽', 0], ['특징', '나침반 무효', 0]],
         sec=[['개요', '북항과 소금등대 사이의 바다. 항해는 반드시 등대선 한 척과 유리등 하나로 이루어진다.', 0]],
         fns=[], rel=[['lamp', '유일한 길잡이'], ['echo', '현상']]),
    dict(id='guild', k='설정', c='set', ti='등불조합', al='등지기 조합', ep='등을 지키는 사람들',
         sm='유리등을 만들고 등지기를 기르는 조합. 북항에서 가장 오래된 단체다.', tg=['단체'],
         info=[['종류', '단체', 0], ['본부', '북항 단애', 0], ['수장', '미정', 0]],
         sec=[['개요', '등지기 견습은 조합에서 5년을 보낸 뒤에야 등을 받는다.', 0]],
         fns=[], rel=[['mujin', '전 조합원'], ['lamp', '관리']]),
]
WP = {p['id']: p for p in WIKI}
FILTERS = [('all', '전체'), ('인물', '인물'), ('용어', '용어'), ('설정', '설정')]

# ---------- 공통 스타일 (정적 조각과 템플릿이 같은 값을 쓴다) ----------
MONO = {'char': 'width: 52px; height: 64px; border-radius: 10px;',      # 인물 = 세로 사각
        'term': 'width: 56px; height: 56px; border-radius: 50%;',        # 용어 = 원
        'set': 'width: 56px; height: 56px; border-radius: 4px;'}         # 설정 = 각진 사각
SMALL = {'char': 'border-radius: 50%; background: var(--surf); box-shadow: inset 0 0 0 1.5px var(--line2);',  # 인물 = 프로필 원
         'term': 'border-radius: 50%; background: var(--sc);',
         'set': 'border-radius: 4px; background: var(--sc);'}
MONOBASE = f"flex: none; display: grid; place-items: center; background: var(--sc); color: var(--ink); font: 600 22px/1 {SERIF};"
SMALLBASE = f"flex: none; width: 32px; height: 32px; display: grid; place-items: center; color: var(--ink); font: 600 13px/1 {SERIF};"
CARD = ("width: 100%; box-sizing: border-box; display: flex; gap: 12px; align-items: flex-start; padding: 14px; text-align: left; "
        "background: var(--surf); border: 1px solid var(--line); border-radius: 16px; color: var(--ink); transition: border-color .2s, box-shadow .2s;")
CARD_ON = "border-color: var(--p); box-shadow: inset 0 0 0 1px var(--p);"
TAG = "font-size: 12px; color: var(--ink2); border: 1px solid var(--line); border-radius: 6px; padding: 1px 7px; white-space: nowrap;"
CHIP = "display: inline-flex; align-items: center; min-height: 36px; padding: 0 14px; border-radius: 8px; font-size: 13.5px; transition: background .2s, color .2s, border-color .2s;"
CHIP_ON = "border: 1px solid transparent; background: var(--pc); color: var(--onPc); font-weight: 600;"
CHIP_OFF = "border: 1px solid var(--line2); background: transparent; color: var(--ink2); font-weight: 400;"
FNB = (f"border: 0; background: transparent; color: var(--p); font: 600 11px/1 {SANS}; vertical-align: super; "
       "padding: 10px 9px; margin: -10px -7px; position: relative;")  # 글줄을 밀지 않고 누를 자리만 넓힌다
SECH = "width: 100%; display: flex; align-items: center; gap: 8px; padding: 12px 0 8px; min-height: 48px; border: 0; background: transparent; text-align: left; color: var(--ink);"
SEC_NO = f"color: var(--p); font: 600 15px/1.3 {SANS};"
SEC_T = f"flex: 1; font: 600 17px/1.3 {SERIF}; color: var(--ink);"
SECB = "font-size: 15px; line-height: 1.75; color: var(--ink); padding-bottom: 10px; margin: 0;"
IBOX = "border: 1px solid var(--line2); border-radius: 14px; overflow: hidden; background: var(--surf);"
IHEAD = f"padding: 10px 14px; background: var(--surf); border-bottom: 1px solid var(--line); color: var(--ink); font: 600 15px/1.35 {SERIF};"
POR = f"display: grid; place-items: center; background: var(--sc); font: 600 44px/1 {SERIF}; color: var(--ink); border-bottom: 1px solid var(--line);"
DROW = "display: grid; grid-template-columns: 76px 1fr; border-bottom: 1px solid var(--line); font-size: 13.5px;"
DT = "padding: 7px 12px; color: var(--ink2); white-space: nowrap;"
DD = "margin: 0; padding: 7px 12px 7px 0; color: var(--ink);"
TOC = "border: 1px solid var(--line); border-radius: 12px; padding: 8px 8px 8px 12px; margin: 4px 0 8px; display: inline-block; min-width: 200px; box-sizing: border-box;"
TOCB = "display: flex; gap: 6px; align-items: center; width: 100%; min-height: 32px; padding: 2px 6px; border: 0; border-radius: 8px; background: transparent; color: var(--ink); font-size: 14px; text-align: left;"
REL = "width: 100%; display: flex; align-items: center; gap: 10px; min-height: 48px; padding: 6px 0; border: 0; border-bottom: 1px solid var(--line); background: transparent; color: var(--ink); font-size: 14.5px; text-align: left;"
CRUMB = "border: 0; background: transparent; color: var(--ink2); font-size: 13px; padding: 6px 2px; min-height: 32px;"
GHOST = "display: inline-flex; align-items: center; gap: 8px; height: 44px; padding: 0 18px; border-radius: 999px; border: 1px solid var(--line2); background: transparent; color: var(--p); font-weight: 600; font-size: 14px; margin-top: 12px;"
IB = "width: 44px; height: 44px; flex: none; border: 0; border-radius: 999px; background: transparent; display: grid; place-items: center;"
DOCK = "flex: none; display: flex; justify-content: space-around; padding: 6px 8px 14px; background: var(--inv);"
DOCKB = "border: 0; background: transparent; display: flex; flex-direction: column; align-items: center; gap: 3px; min-width: 72px; min-height: 52px; padding-top: 4px; font-size: 12px;"
PILL = "width: 56px; height: 30px; border-radius: 999px; display: grid; place-items: center;"


def iconbtn(name, label, color="var(--ink2)"):
    return f'<button type="button" aria-label="{label}" style="{IB} color: {color}">{ic(name)}</button>'


def topbar_static(title, sub="", back=False, acts=""):
    b = f'<button type="button" aria-label="뒤로" style="{IB} color: var(--ink)">{ic("back")}</button>' if back else ""
    s = f'<div style="font-size: 12px; color: var(--ink2)">{sub}</div>' if sub else ""
    return (f'<header style="display: flex; align-items: center; gap: 4px; padding: 6px 8px; min-height: 56px; box-sizing: border-box; border-bottom: 1px solid var(--line); background: var(--bg)">'
            f'{b}<div style="flex: 1; min-width: 0; padding-left: {0 if back else 10}px"><h1 style="margin: 0; font: 700 17px/1.3 {SERIF}; color: var(--ink)">{title}</h1>{s}</div>{acts}</header>')


def dock():
    """프로젝트 독바 = 반대 색 띠. 띠 위 선택은 --invP, 금색 표식은 두지 않는다."""
    out = []
    for k, l, i in (('editor', '원고', 'pen'), ('map', '지도', 'map'), ('wiki', '위키', 'wiki')):
        on = k == 'wiki'
        out.append(f'<button type="button" {"aria-current=\"page\" " if on else ""}style="{DOCKB} color: {"var(--onInv); font-weight: 600" if on else "var(--onInv2)"}">'
                   f'<span style="{PILL} {"background: var(--invP); color: var(--onInvP)" if on else "color: var(--onInv2)"}">{ic(i)}</span>{l}</button>')
    return f'<nav aria-label="독바" style="{DOCK}">{"".join(out)}</nav>'


# ================= 정적 조각 (구성 컴포넌트 시트) =================
def card_static(p, on=False, star=False):
    tags = "".join(f'<span style="{TAG}">{t}</span>' for t in p['tg'][:3])
    st = f'<span role="img" aria-label="북마크" style="color: var(--mark); display: inline-flex">{ic("star", 14)}</span>' if star else ""
    return (f'<button type="button" {"aria-current=\"true\" " if on else ""}style="{CARD} {CARD_ON if on else ""}">'
            f'<span aria-hidden="true" style="{MONOBASE} {MONO[p["c"]]}">{p["ti"][0]}</span>'
            f'<span style="flex: 1; min-width: 0; display: block"><span style="display: flex; align-items: center; gap: 6px"><span style="font-weight: 650; font-size: 16px">{p["ti"]}</span>{st}</span>'
            f'<span style="display: block; font-size: 13px; color: var(--ink2)">{p["k"]} · {p["ep"]}</span>'
            f'<span style="display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; font-size: 13.5px; line-height: 1.5; margin: 6px 0 8px">{p["sm"]}</span>'
            f'<span style="display: flex; gap: 4px; flex-wrap: wrap">{tags}</span></span></button>')


def chip(l, on):
    return f'<button type="button" aria-pressed="{"true" if on else "false"}" style="{CHIP} {CHIP_ON if on else CHIP_OFF}">{l}</button>'


def fnb(n):
    return f'<button type="button" aria-label="각주 {n}로 이동" style="{FNB}">[{n}]</button>'


def infobox_static(p, por_h=110):
    rows = "".join(f'<div style="{DROW}"><dt style="{DT}">{k}</dt><dd style="{DD}">{v}{fnb(n) if n else ""}</dd></div>' for k, v, n in p['info'])
    return (f'<aside aria-label="인포박스" style="{IBOX}"><div style="{IHEAD}">{p["ti"]}<small style="display: block; font: 400 12px/1.4 {SANS}; color: var(--ink2)">{p["al"]}</small></div>'
            f'<div aria-hidden="true" style="{POR} height: {por_h}px">{p["ti"][0]}</div><dl style="margin: 0">{rows}</dl></aside>')


def sech_static(no, t, open_):
    return (f'<button type="button" aria-expanded="{"true" if open_ else "false"}" style="{SECH}"><span style="{SEC_NO}">{no}.</span>'
            f'<span style="{SEC_T}">{t}</span><span style="color: var(--ink2); display: inline-flex; {"" if open_ else "transform: rotate(-90deg)"}">{ic("chev", 18)}</span></button>')


def toc_static(p):
    items = [t for t, _, _ in p['sec']] + ['관계']
    li = "".join(f'<li><button type="button" style="{TOCB}"><span style="color: var(--p)">{i + 1}.</span>{t}</button></li>' for i, t in enumerate(items))
    return f'<nav aria-label="목차" style="{TOC}"><b style="font-size: 13px; color: var(--ink2); font-weight: 600; padding-left: 6px">목차</b><ol style="margin: 4px 0 0; padding: 0; list-style: none">{li}</ol></nav>'


def fns_static(p, hi=0):
    li = "".join(f'<li style="padding: 6px 8px; border-radius: 8px; {"background: var(--pc); color: var(--onPc)" if i + 1 == hi else ""}"><b style="color: var(--p); margin-right: 6px">[{i + 1}]</b>{t}</li>'
                 for i, t in enumerate(p['fns']))
    return (f'<div style="font-size: 13px; color: var(--ink2); margin-bottom: 4px">각주</div>'
            f'<ol style="font-size: 13px; line-height: 1.55; color: var(--ink2); padding: 0; margin: 0 -8px; list-style: none">{li}</ol>')


def rel_static(rid, label):
    q = WP[rid]
    return (f'<button type="button" style="{REL}"><span aria-hidden="true" style="{SMALLBASE} {SMALL[q["c"]]}">{q["ti"][0]}</span>'
            f'<span>{q["ti"]}</span><span style="margin-left: auto; color: var(--ink2); font-size: 13px">{label}</span>'
            f'<span style="color: var(--ink2); display: inline-flex">{ic("chevr", 18)}</span></button>')


def star_static(on):
    return (f'<button type="button" aria-pressed="{"true" if on else "false"}" aria-label="북마크" style="{IB} color: {"var(--mark)" if on else "var(--ink2)"}">'
            f'{ic("star" if on else "staro")}</button>')


def cell(title, roles, inner, span=1):
    return f"""<section style="grid-column: span {span}; background: var(--bg); border: 1px solid var(--line); border-radius: 16px; padding: 16px; display: flex; flex-direction: column; gap: 12px">
  <div><h3 style="margin: 0; font: 700 14px/1.3 {SANS}; color: var(--ink)">{title}</h3><div style="font-size: 11.5px; color: var(--ink2); margin-top: 3px">{roles}</div></div>
  {inner}
</section>"""


def cap(t):
    return f'<div style="font-size: 11px; color: var(--ink2)">{t}</div>'


# ================= 1) 구성 컴포넌트 시트 =================
def sheet():
    W, H = 1280, 1700
    h = WP['haneui']
    cards = "".join(f'<div style="display: flex; flex-direction: column; gap: 6px">{card_static(WP[i], on, st)}{cap(c)}</div>'
                    for i, on, st, c in (('haneui', True, False, '인물 · 모노그램 세로 사각 52×64 (모서리 10) · 선택됨 = primary 테두리'),
                                         ('lamp', False, True, '용어 · 모노그램 원 56 · 북마크한 문서는 이름 옆 금색 별'),
                                         ('fogsea', False, False, '설정 · 모노그램 각진 사각 56 (모서리 4)')))
    fold_demo = T("""<div style="border-top: 1px solid var(--line)">
  <button type="button" aria-expanded="{{ demoExpanded }}" aria-controls="demo-body" onClick="{{ toggleDemo }}" style="[[SECH]]"><span style="[[SEC_NO]]">3.</span><span style="[[SEC_T]]">성격</span><span style="color: var(--ink2); display: inline-flex; transition: transform .2s; {{ demoChev }}">[[CHEV]]</span></button>
  <div id="demo-body" style="display: grid; transition: grid-template-rows .2s ease; {{ demoRows }}"><div style="min-height: 0; overflow: hidden; {{ demoInner }}"><p style="[[SECB]]">겁이 많지만 묻는 것을 멈추지 않는다.</p></div></div>
</div>""", SECH=SECH, SEC_NO=SEC_NO, SEC_T=SEC_T, SECB=SECB, CHEV=ic('chev', 18))
    head = (f'<div><div style="display: flex; align-items: center; gap: 2px"><button type="button" style="{CRUMB}">위키</button><span aria-hidden="true" style="color: var(--ink2)">›</span><button type="button" style="{CRUMB}">인물</button></div>'
            f'<h2 style="margin: 2px 0 2px; font: 700 26px/1.2 {SERIF}; color: var(--ink)">하늬</h2>'
            f'<div style="font-size: 14px; color: var(--ink2)">윤하늬 · 견습 항해사 · 안개를 듣는 아이</div>'
            f'<div style="font-size: 12.5px; color: var(--ink2); margin-top: 8px; padding-bottom: 12px; border-bottom: 1px solid var(--line); display: flex; gap: 4px; flex-wrap: wrap; align-items: center">최근 수정 오늘 09:12 · 분류 <span style="{TAG}">인물</span><span style="{TAG}">주인공</span><span style="{TAG}">여름별</span></div></div>')
    cells = [
        cell("위키 카드 3종", "surface 카드 + 모노그램(surfaceContainer · 명조) · 이름 onSurface · 분류·이명 onSurfaceVariant · 요약 2줄 · 태그 outline",
             f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">{cards}</div>', span=3),
        cell("분류 칩", "선택 = primaryContainer / onPrimaryContainer · 기본 = outline 테두리 + onSurfaceVariant · 높이 36",
             f'<div role="group" aria-label="분류" style="display: flex; gap: 6px; flex-wrap: wrap">{"".join(chip(l, k == "인물") for k, l in FILTERS)}</div>'
             + cap('누르면 카드 목록이 바뀌고 0.2초 cvFade로 나타난다')),
        cell("경로 · 제목 머리", "경로 onSurfaceVariant(누르면 목록으로) · 제목 명조 onSurface · 별칭·최근 수정 onSurfaceVariant · 분류·태그 = 태그",
             head),
        cell("북마크 별표 버튼", "켜짐 = tertiary(금색) 채운 별 · 꺼짐 = onSurfaceVariant 선 별 · 일반 면 위에만, 띠 위 금지",
             f'<div style="display: flex; gap: 24px; align-items: center">'
             f'<div style="display: flex; flex-direction: column; align-items: center; gap: 4px">{star_static(True)}{cap("켜짐")}</div>'
             f'<div style="display: flex; flex-direction: column; align-items: center; gap: 4px">{star_static(False)}{cap("꺼짐")}</div></div>'
             + cap('문서 머리(상단 바)의 44 버튼 · aria-pressed로 상태를 알린다')),
        cell("인포박스", "머리 = 일반 면 surface + 명조 이름 (반대 색 띠 아님) · 초상 surfaceContainer · 항목 outlineVariant 줄",
             infobox_static(h) + cap('넓으면 본문 오른쪽 216, 좁으면 제목 아래 전체 폭')),
        cell("섹션 머리 · 펼침 / 접힘", "번호 primary · 제목 명조 onSurface · 화살표 onSurfaceVariant · 높이 전환 0.2초 (grid-template-rows 0fr↔1fr)",
             f'<div style="border-top: 1px solid var(--line)">{sech_static(1, "개요", True)}<p style="{SECB}">「유리등 항로」의 주인공. 북항 단애에서 자랐다.</p></div>'
             + cap('아래는 접힌 상태 · 눌러서 펴고 접기') + fold_demo),
        cell("목차", "outlineVariant 상자 · 번호 primary · 항목 버튼(높이 32)은 누르면 그 섹션으로 스크롤, 접힌 섹션은 펼친다",
             toc_static(h)),
        cell("각주 · 본문 번호와 목록", "본문 번호 [n] = primary 위첨자 버튼 · 목록 onSurfaceVariant · 누른 각주 = primaryContainer 강조",
             f'<p style="{SECB}">무진의 경고에도 대답할지 망설이는 장면이 이야기의 첫 분기점이다.{fnb(2)}</p>'
             f'<div style="border-top: 1px solid var(--line); padding-top: 10px">{fns_static(h, 2)}</div>'),
        cell("관계", "줄 단위 버튼 · 인물 = 프로필 원, 용어 = 원, 설정 = 각진 사각 (32) · 관계 이름 onSurfaceVariant · 누르면 그 문서로",
             f'<div>{"".join(rel_static(i, l) for i, l in (("mujin", "스승"), ("lamp", "물려받은 등"), ("fogsea", "사라진 곳")))}</div>'
             f'<button type="button" style="{GHOST}; align-self: flex-start">{ic("map", 18)}관계 지도에서 보기</button>'),
        cell("프로젝트 독바 · 반대 색 띠", "inverseSurface 띠 + inverseOnSurface 글자 · 선택 알약 = inversePrimary · 띠 위 금색 표식 금지 · 커버 화면 하단",
             f'<div style="border-radius: 12px; overflow: hidden; max-width: 380px">{dock()}</div>'
             + cap('위키에 있을 때: 위키 알약만 inversePrimary, 나머지는 inverseOnSurface 흐린 값')),
    ]
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; box-sizing: border-box; background: var(--surf); color: var(--ink); font-family: {SANS}; display: flex; flex-direction: column">
{toolstrip("구성 컴포넌트 · ‘섹션 머리’ 칸의 아래 머리를 눌러 접기·펴기")}
<div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 18px">
  <div><h1 style="margin: 0; font: 700 26px/1.25 {SERIF}">위키형 페이지 · 구성 컴포넌트</h1>
  <p style="margin: 6px 0 0; font-size: 13.5px; color: var(--ink2)">목록은 카드, 열면 세부(경로 → 제목 → 별칭 → 최근 수정·분류 → 인포박스 → 목차 → 번호 섹션 → 관계 → 각주). 분류는 색이 아니라 모노그램 모양으로 구분한다.</p></div>
  <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; align-items: start">
{chr(10).join(cells)}
  </div>
</div>
</div>"""
    logic = """    const s = this.state; const open = !s.demoCol;
    return { ...base,
      demoExpanded: String(open),
      toggleDemo: () => this.setState({ demoCol: open }),
      demoRows: open ? 'grid-template-rows: 1fr;' : 'grid-template-rows: 0fr;',
      demoInner: open ? 'visibility: visible;' : 'visibility: hidden; transition: visibility 0s linear .2s;',
      demoChev: open ? '' : 'transform: rotate(-90deg);'
    };"""
    write(OUT, "wiki/Components.dc.html", page("위키 · 구성 컴포넌트", W, H + 48, body, logic, state_init="{ demoCol: true }"))
    return W, H + 48


# ================= 템플릿 조각 (동작하는 화면들) =================
CHIPS_T = T("""<div role="group" aria-label="분류" style="display: flex; gap: 6px; flex-wrap: wrap; margin: 2px 0 14px">
  <sc-for list="{{ filters }}" as="f" hint-placeholder-count="4"><button type="button" aria-pressed="{{ f.pressed }}" onClick="{{ f.pick }}" style="[[CHIP]] {{ f.st }}">{{ f.l }}</button></sc-for>
</div>""", CHIP=CHIP)

CARDS_T = T("""<div style="display: flex; flex-direction: column; gap: 12px; {{ cardsAnim }}">
  <sc-for list="{{ cards }}" as="c" hint-placeholder-count="5">
    <button type="button" onClick="{{ c.open }}" aria-current="{{ c.cur }}" style="[[CARD]] {{ c.cardStyle }}">
      <span aria-hidden="true" style="[[MONOBASE]] {{ c.monoStyle }}">{{ c.mono }}</span>
      <span style="flex: 1; min-width: 0; display: block">
        <span style="display: flex; align-items: center; gap: 6px"><span style="font-weight: 650; font-size: 16px">{{ c.ti }}</span><sc-if value="{{ c.isStar }}" hint-placeholder-val="{{ false }}"><span role="img" aria-label="북마크" style="color: var(--mark); display: inline-flex">[[STAR]]</span></sc-if></span>
        <span style="display: block; font-size: 13px; color: var(--ink2)">{{ c.ep }}</span>
        <span style="display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; font-size: 13.5px; line-height: 1.5; margin: 6px 0 8px">{{ c.sm }}</span>
        <span style="display: flex; gap: 4px; flex-wrap: wrap"><span style="[[TAG]]">{{ c.tag1 }}</span><sc-if value="{{ c.hasTag2 }}" hint-placeholder-val="{{ true }}"><span style="[[TAG]]">{{ c.tag2 }}</span></sc-if></span>
      </span>
    </button>
  </sc-for>
</div>""", CARD=CARD, MONOBASE=MONOBASE, TAG=TAG, STAR=ic('star', 14))

STAR_T = T("""<button type="button" aria-pressed="{{ starPressed }}" aria-label="북마크" onClick="{{ toggleStar }}" style="[[IB]] transition: color .2s; {{ starColor }}">
  <sc-if value="{{ starOn }}" hint-placeholder-val="{{ false }}">[[STAR]]</sc-if><sc-if value="{{ starOff }}" hint-placeholder-val="{{ true }}">[[STARO]]</sc-if>
</button>""", IB=IB, STAR=ic('star'), STARO=ic('staro'))

INFOBOX_T = T("""<aside aria-label="인포박스" style="[[IBOX]] [[EXTRA]]">
  <div style="[[IHEAD]]">{{ dTitle }}<small style="display: block; font: 400 12px/1.4 [[SANS]]; color: var(--ink2)">{{ dAl }}</small></div>
  <div aria-hidden="true" style="[[POR]] height: [[PORH]]px">{{ dMono }}</div>
  <dl style="margin: 0"><sc-for list="{{ dInfo }}" as="r" hint-placeholder-count="4"><div style="[[DROW]]"><dt style="[[DT]]">{{ r.k }}</dt><dd style="[[DD]]">{{ r.v }}<sc-if value="{{ r.hasFn }}" hint-placeholder-val="{{ false }}"><button type="button" aria-label="{{ r.fnAria }}" onClick="{{ r.onFn }}" style="[[FNB]]">{{ r.fnLabel }}</button></sc-if></dd></div></sc-for></dl>
</aside>""", IBOX=IBOX, IHEAD=IHEAD, POR=POR, DROW=DROW, DT=DT, DD=DD, FNB=FNB)

TEXT_T = T("""<nav aria-label="목차" style="[[TOC]]"><b style="font-size: 13px; color: var(--ink2); font-weight: 600; padding-left: 6px">목차</b>
  <ol style="margin: 4px 0 0; padding: 0; list-style: none"><sc-for list="{{ dToc }}" as="o" hint-placeholder-count="5"><li><button type="button" onClick="{{ o.go }}" style="[[TOCB]]"><span style="color: var(--p)">{{ o.no }}</span>{{ o.t }}</button></li></sc-for></ol>
</nav>
<sc-for list="{{ dSecs }}" as="x" hint-placeholder-count="4">
  <section id="{{ x.sid }}" style="border-top: 1px solid var(--line); margin-top: 6px">
    <h3 style="margin: 0"><button type="button" aria-expanded="{{ x.expanded }}" aria-controls="{{ x.bid }}" onClick="{{ x.toggle }}" style="[[SECH]]"><span style="[[SEC_NO]]">{{ x.no }}</span><span style="[[SEC_T]]">{{ x.t }}</span><span style="color: var(--ink2); display: inline-flex; transition: transform .2s; {{ x.chevStyle }}">[[CHEV]]</span></button></h3>
    <div id="{{ x.bid }}" style="display: grid; transition: grid-template-rows .2s ease; {{ x.rowsStyle }}"><div style="min-height: 0; overflow: hidden; {{ x.innerStyle }}">
      <p style="[[SECB]]">{{ x.body }}<sc-if value="{{ x.hasFn }}" hint-placeholder-val="{{ false }}"><button type="button" aria-label="{{ x.fnAria }}" onClick="{{ x.onFn }}" style="[[FNB]]">{{ x.fnLabel }}</button></sc-if></p>
    </div></div>
  </section>
</sc-for>
<section id="w-rel" style="border-top: 1px solid var(--line); margin-top: 6px">
  <h3 style="margin: 0; display: flex; align-items: center; gap: 8px; padding: 12px 0 8px; min-height: 48px; box-sizing: border-box"><span style="[[SEC_NO]]">{{ relNo }}</span><span style="[[SEC_T]]">관계</span></h3>
  <div><sc-for list="{{ dRels }}" as="r" hint-placeholder-count="3"><button type="button" onClick="{{ r.go }}" aria-label="{{ r.aria }}" style="[[REL]]"><span aria-hidden="true" style="[[SMALLBASE]] {{ r.monoStyle }}">{{ r.mono }}</span><span>{{ r.name }}</span><span style="margin-left: auto; color: var(--ink2); font-size: 13px">{{ r.label }}</span><span style="color: var(--ink2); display: inline-flex">[[CHEVR]]</span></button></sc-for></div>
  <button type="button" style="[[GHOST]]">[[MAP]]관계 지도에서 보기</button>
</section>
<sc-if value="{{ hasFns }}" hint-placeholder-val="{{ true }}">
  <section id="w-fns" aria-label="각주" style="border-top: 1px solid var(--line); margin-top: 18px; padding-top: 10px">
    <div style="font-size: 13px; color: var(--ink2); margin-bottom: 4px">각주</div>
    <ol style="font-size: 13px; line-height: 1.55; color: var(--ink2); padding: 0; margin: 0 -8px; list-style: none"><sc-for list="{{ dFns }}" as="n" hint-placeholder-count="2"><li style="padding: 6px 8px; border-radius: 8px; transition: background .2s, color .2s; {{ n.liStyle }}"><b style="color: var(--p); margin-right: 6px">{{ n.n }}</b>{{ n.t }}</li></sc-for></ol>
  </section>
</sc-if>""", TOC=TOC, TOCB=TOCB, SECH=SECH, SEC_NO=SEC_NO, SEC_T=SEC_T, CHEV=ic('chev', 18), SECB=SECB, FNB=FNB,
           REL=REL, SMALLBASE=SMALLBASE, CHEVR=ic('chevr', 18), GHOST=GHOST, MAP=ic('map', 18))

HEAD_T = T("""<div style="display: flex; align-items: center; gap: 2px"><button type="button" onClick="{{ crumbAll }}" style="[[CRUMB]]">위키</button><span aria-hidden="true" style="color: var(--ink2)">›</span><button type="button" onClick="{{ crumbKind }}" style="[[CRUMB]]">{{ dKind }}</button></div>
<h2 style="margin: 2px 0 2px; font: 700 [[TS]]px/1.2 [[SERIF]]; color: var(--ink)">{{ dTitle }}</h2>
<div style="font-size: 14px; color: var(--ink2)">{{ dAlias }}</div>
<div style="font-size: 12.5px; color: var(--ink2); margin: 8px 0 14px; padding-bottom: 12px; border-bottom: 1px solid var(--line); display: flex; gap: 4px; flex-wrap: wrap; align-items: center">최근 수정 오늘 09:12 · 분류 <span style="[[TAG]]">{{ dKind }}</span><sc-for list="{{ dTags }}" as="g" hint-placeholder-count="2"><span style="[[TAG]]">{{ g.t }}</span></sc-for></div>""",
           CRUMB=CRUMB, TAG=TAG, TS=26)


def detail_t(wide):
    if wide:
        return (f'<article style="padding: 4px 22px 40px; {{{{ detAnim }}}}">{HEAD_T}'
                f'<div style="display: flex; gap: 20px; align-items: flex-start"><div style="flex: 1; min-width: 0">{TEXT_T}</div>'
                f'<div style="flex: none; width: 216px">{T(INFOBOX_T, EXTRA="", PORH=110)}</div></div></article>')
    return (f'<article style="padding: 4px 18px 32px; {{{{ detAnim }}}}">{HEAD_T}'
            f'{T(INFOBOX_T, EXTRA="margin-bottom: 14px;", PORH=96)}{TEXT_T}</article>')


# 세 화면이 함께 쓰는 renderVals 앞부분 (목록 거르기·세부 내용·접기·목차·각주·별표·관계 이동)
def shared_js():
    data = [{k: p[k] for k in ('id', 'k', 'c', 'ti', 'al', 'ep', 'sm', 'tg', 'info', 'sec', 'fns', 'rel')} for p in WIKI]
    return ("""    const s = this.state;
    const WIKI = """ + json.dumps(data, ensure_ascii=False) + """;
    const P = (id) => WIKI.find(p => p.id === id);
    const MONO = """ + json.dumps(MONO) + """;
    const SMALL = """ + json.dumps(SMALL) + """;
    const FIL = """ + json.dumps(FILTERS, ensure_ascii=False) + """;
    const fadeStyle = (v) => v === 0 ? 'opacity: 0;' : v === 1 ? 'animation: cvFade .2s ease-out;' : '';
    const fadeTo = (key, patch) => { this.setState({ ...patch, [key]: 0 }); clearTimeout(this['ft' + key]); this['ft' + key] = setTimeout(() => this.setState({ [key]: 1 }), 20); };
    const setFilter = (k) => { if (k !== s.wf) fadeTo('cardFade', { wf: k }); };
    const filters = FIL.map(([k, l]) => ({ l, pressed: String(s.wf === k), st: s.wf === k ? '""" + CHIP_ON + """' : '""" + CHIP_OFF + """', pick: () => setFilter(k) }));
    const list = WIKI.filter(p => s.wf === 'all' || p.k === s.wf);
    const p = P(s.sel); const stars = s.stars || {}; const col = s.col || {};
    const fn = (n) => ({ hasFn: !!n, fnLabel: n ? '[' + n + ']' : '', fnAria: n ? '각주 ' + n + '로 이동' : '',
      onFn: () => { this.pending = 'w-fns'; this.setState({ fnHi: n, tick: (s.tick || 0) + 1 }); } });
    const dSecs = p.sec.map(([t, b, n], i) => { const key = p.id + '-' + i; const open = !col[key];
      return { no: (i + 1) + '.', t, body: b, ...fn(n), bid: 'sec-' + key, expanded: String(open),
        toggle: () => this.setState({ col: { ...col, [key]: open } }),
        rowsStyle: open ? 'grid-template-rows: 1fr;' : 'grid-template-rows: 0fr;',
        innerStyle: open ? 'visibility: visible;' : 'visibility: hidden; transition: visibility 0s linear .2s;',
        chevStyle: open ? '' : 'transform: rotate(-90deg);', sid: 'w-' + key }; });
    const dToc = [...p.sec.map(([t], i) => ({ no: (i + 1) + '.', t,
        go: () => { this.pending = 'w-' + p.id + '-' + i; this.setState({ col: { ...col, [p.id + '-' + i]: false }, tick: (s.tick || 0) + 1 }); } })),
      { no: (p.sec.length + 1) + '.', t: '관계', go: () => { this.pending = 'w-rel'; this.setState({ tick: (s.tick || 0) + 1 }); } }];
    const goPage = (id) => { if (id === s.sel) return; this.pending = 'top'; fadeTo('detFade', { sel: id, fnHi: 0 }); };
    const dRels = p.rel.map(([id, l]) => { const q = P(id);
      return { mono: q.ti[0], monoStyle: SMALL[q.c], name: q.ti, label: l, aria: q.ti + ' (' + l + ') 문서 열기', go: () => goPage(id) }; });
    const starOn = !!stars[p.id];
    const detail = {
      dKind: p.k, dTitle: p.ti, dAl: p.al, dAlias: p.al + ' · ' + p.ep, dMono: p.ti[0],
      dTags: p.tg.map(t => ({ t })),
      dInfo: p.info.map(([k, v, n]) => ({ k, v, ...fn(n) })),
      dSecs, dToc, dRels, relNo: (p.sec.length + 1) + '.',
      hasFns: p.fns.length > 0,
      dFns: p.fns.map((t, i) => ({ n: '[' + (i + 1) + ']', t, liStyle: s.fnHi === i + 1 ? 'background: var(--pc); color: var(--onPc);' : 'background: transparent;' })),
      mainRef: (el) => { this.sc = el; },
      starOn, starOff: !starOn, starPressed: String(starOn),
      starColor: starOn ? 'color: var(--mark);' : 'color: var(--ink2);',
      toggleStar: () => this.setState({ stars: { ...stars, [p.id]: !starOn } }),
      detAnim: fadeStyle(s.detFade), cardsAnim: fadeStyle(s.cardFade), filters
    };
""")


METHODS = """  componentDidUpdate() {
    const t = this.pending; const m = this.sc; if (!t || !m) return; this.pending = null;
    if (t === 'top') { m.scrollTo({ top: 0, behavior: 'instant' }); return; }
    const el = m.querySelector('#' + t); if (!el) return;
    m.scrollTop = Math.max(0, el.offsetTop - 8);
  }"""
SCROLL_CSS = "main{scroll-behavior:smooth}\n@media (prefers-reduced-motion:reduce){main{scroll-behavior:auto}}"


# ================= 2) 3) 커버 화면 (목록 ↔ 세부) =================
def cover(name, title, hint, init):
    W, H = 380, 820
    body = T("""<div style="{{ vars }}; width: [[W]]px; height: [[HT]]px; display: flex; flex-direction: column; font-family: [[SANS]]; color: var(--ink); background: var(--bg)">
[[TOOL]]
<div style="height: [[H]]px; display: flex; flex-direction: column; position: relative; overflow: hidden">
  <sc-if value="{{ listOn }}" hint-placeholder-val="{{ [[LISTHINT]] }}">
    <div style="flex: 1; min-height: 0; display: flex; flex-direction: column; {{ listAnim }}">
      [[LISTBAR]]
      <main style="flex: 1; overflow-y: auto; padding: 8px 18px 24px">[[CHIPS]][[CARDS]]</main>
    </div>
  </sc-if>
  <sc-if value="{{ detailOn }}" hint-placeholder-val="{{ [[DETHINT]] }}">
    <div style="flex: 1; min-height: 0; display: flex; flex-direction: column; {{ detIn }}">
      <header style="display: flex; align-items: center; gap: 4px; padding: 6px 8px; min-height: 56px; box-sizing: border-box; border-bottom: 1px solid var(--line); background: var(--bg)">
        <button type="button" aria-label="위키 목록으로" onClick="{{ back }}" style="[[IB]] color: var(--ink)">[[BACK]]</button>
        <div style="flex: 1; min-width: 0"><h1 style="margin: 0; font: 700 17px/1.3 [[SERIF]]; color: var(--ink)">{{ dTitle }}</h1><div style="font-size: 12px; color: var(--ink2)">위키 · {{ dKind }}</div></div>
        [[STAR]][[EDIT]]
      </header>
      <main ref="{{ mainRef }}" style="flex: 1; overflow-y: auto; position: relative">[[DETAIL]]</main>
    </div>
  </sc-if>
  [[DOCK]]
</div>
</div>""", W=W, H=H, HT=H + 48, TOOL=toolstrip(hint), LISTHINT='false' if init['open'] else 'true', DETHINT='true' if init['open'] else 'false',
             LISTBAR=topbar_static("위키", "유리등 항로 · 7개 문서", False, iconbtn("search", "검색")), CHIPS=CHIPS_T, CARDS=CARDS_T,
             IB=IB, BACK=ic('back'), STAR=STAR_T, EDIT=iconbtn('edit', '편집'), DETAIL=detail_t(False), DOCK=dock())
    logic = shared_js() + """    const open = (id) => { this.pending = null; this.setState({ sel: id, open: true, fnHi: 0, detFade: null, detIn: true }); };
    const toList = (k) => this.setState({ open: false, listBack: true, wf: k, cardFade: null });
    const cards = list.map(q => ({ mono: q.ti[0], monoStyle: MONO[q.c], ti: q.ti, ep: q.k + ' · ' + q.ep, sm: q.sm,
      tag1: q.tg[0], hasTag2: q.tg.length > 1, tag2: q.tg[1] || '', isStar: !!stars[q.id], cur: 'false', cardStyle: '', open: () => open(q.id) }));
    return { ...base, ...detail, cards,
      listOn: !s.open, detailOn: !!s.open, detIn: s.detIn ? 'animation: cvIn .22s ease-out;' : '',
      listAnim: s.listBack ? 'animation: cvFade .2s ease-out;' : '',
      back: () => toList(s.wf), crumbAll: () => toList('all'), crumbKind: () => toList(p.k) };"""
    write(OUT, f"wiki/{name}.dc.html", page(title, W, H + 48, body, logic, extra_css=SCROLL_CSS,
                                            state_init=json.dumps(init, ensure_ascii=False), methods=METHODS))
    return W, H + 48


# ================= 4) 펼친 화면 · 목록-상세 2분할 =================
def expanded():
    W, H = 880, 800
    body = T("""<div style="{{ vars }}; width: [[W]]px; height: [[HT]]px; display: flex; flex-direction: column; font-family: [[SANS]]; color: var(--ink); background: var(--bg)">
[[TOOL]]
<div style="height: [[H]]px; display: flex; min-height: 0">
  <nav aria-label="위키 문서 목록" style="width: 290px; flex: none; border-right: 1px solid var(--line); display: flex; flex-direction: column; min-height: 0">
    [[LISTBAR]]
    <div style="flex: 1; overflow-y: auto; padding: 8px 16px 24px">[[CHIPS]][[CARDS]]</div>
  </nav>
  <div style="flex: 1; min-width: 0; display: flex; flex-direction: column">
    <header style="display: flex; align-items: center; justify-content: flex-end; gap: 4px; padding: 6px 8px; min-height: 56px; box-sizing: border-box; border-bottom: 1px solid var(--line); background: var(--bg)">
      <span style="flex: 1"></span>[[STAR]][[EDIT]][[MORE]]
    </header>
    <main ref="{{ mainRef }}" style="flex: 1; overflow-y: auto; position: relative">[[DETAIL]]</main>
  </div>
</div>
</div>""", W=W, H=H, HT=H + 48, TOOL=toolstrip("펼친 화면 (Expanded 880×800) · 왼쪽 카드를 골라 오른쪽 세부 바꾸기 · 분류 칩 · 별표 · 섹션 접기"),
             LISTBAR=topbar_static("위키", "유리등 항로 · 7개 문서", False, iconbtn("search", "검색")), CHIPS=CHIPS_T, CARDS=CARDS_T,
             STAR=STAR_T, EDIT=iconbtn('edit', '편집'), MORE=iconbtn('more', '더보기'), DETAIL=detail_t(True))
    logic = shared_js() + """    const cards = list.map(q => ({ mono: q.ti[0], monoStyle: MONO[q.c], ti: q.ti, ep: q.k + ' · ' + q.ep, sm: q.sm,
      tag1: q.tg[0], hasTag2: q.tg.length > 1, tag2: q.tg[1] || '', isStar: !!stars[q.id],
      cur: String(q.id === s.sel), cardStyle: q.id === s.sel ? '""" + CARD_ON + """' : '', open: () => goPage(q.id) }));
    return { ...base, ...detail, cards, crumbAll: () => setFilter('all'), crumbKind: () => setFilter(p.k) };"""
    init = {"wf": "all", "sel": "haneui", "stars": {"lamp": True}, "col": {}, "fnHi": 0, "detFade": None, "cardFade": None}
    write(OUT, "wiki/Expanded.dc.html", page("위키 · 펼친 화면", W, H + 48, body, logic, extra_css=SCROLL_CSS,
                                             state_init=json.dumps(init, ensure_ascii=False), methods=METHODS))
    return W, H + 48


if __name__ == "__main__":
    base_init = {"wf": "all", "sel": "haneui", "stars": {"lamp": True}, "col": {}, "fnHi": 0,
                 "detFade": None, "cardFade": None, "listBack": False}
    print(json.dumps({
        "Components": sheet(),
        "CoverList": cover("CoverList", "위키 · 커버 · 목록", "분류 칩 거르기 · 카드 눌러 열기 · 별표 · 뒤로",
                           {**base_init, "open": False}),
        "CoverDetail": cover("CoverDetail", "위키 · 커버 · 세부", "섹션 머리 접기 · 목차 이동 · [1]·[2] 각주 강조",
                             {**base_init, "open": True, "col": {"haneui-1": True}}),
        "Expanded": expanded(),
    }))
