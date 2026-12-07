"""1. 홈 / 라이브러리 / 아카이브 + 내비게이션 페이지: 구성 컴포넌트 + 세부 화면 3개.
좁은 화면 = 하단 독바(반대 색 띠), 넓은 화면 = 사이드 패널/레일(일반 면). 같은 목적지를 두 형태로.
레이아웃은 시안 A의 homeCompact·homeWide·contCard·recentList·libList·archList·projDetail·rail·dock에서 옮겼다."""
import json, re, sys
from lib import *

OUT = sys.argv[1]

# ---------- 예시 데이터 (시안 A의 PROJECTS·ARCH·최근) ----------
PROJECTS = [
    dict(id='p1', ti='유리등 항로', sm='안개 바다를 건너는 등대선 이야기', m='원고 3장 · 위키 7 · 노드 12', u='어제 23:40',
         files=[('pen', '원고', '3개'), ('wiki', '위키', '7개'), ('map', '지도', '1개 · 노드 12'), ('file', '자료', '1개')]),
    dict(id='p2', ti='겨울 정원의 계약', sm='정원사와 겨울 정령의 1년짜리 계약', m='원고 1장 · 위키 4', u='12월 2일',
         files=[('pen', '원고', '1개'), ('wiki', '위키', '4개')]),
    dict(id='p3', ti='은빛 기록관', sm='사라진 도시의 마지막 기록관', m='위키 11 · 노드 18', u='11월 19일',
         files=[('wiki', '위키', '11개'), ('map', '지도', '1개 · 노드 18')]),
]
ARCH = [dict(id='a1', t='구름 아래 우편국', s='프로젝트 · 10월 30일 보관'),
        dict(id='a2', t='2장 · 잔향 (이전 초안)', s='유리등 항로 · 12월 5일 보관'),
        dict(id='a3', t='검은 등', s='위키 · 유리등 항로 · 11월 28일 보관')]
RECENT = [('wiki', '위키 · 하늬', '인물 · 오늘 09:12 수정'), ('map', '관계 지도', '노드 12 · 어제'), ('pen', '3장 · 첫 번째 등', '초안 · 12월 5일')]
NAV = [('home', '홈', 'home'), ('library', '라이브러리', 'lib'), ('archive', '아카이브', 'arch'), ('settings', '설정', 'set')]
PROJ_NAV = [('pen', '원고'), ('map', '지도'), ('wiki', '위키')]
TITLE = {'home': '홈', 'library': '라이브러리', 'archive': '아카이브'}

# ---------- 공통 조각 ----------
GLYPH = "flex: none; width: 40px; height: 40px; border-radius: 8px; display: grid; place-items: center; background: var(--sc); color: var(--ink)"
MONO = ("flex: none; width: {w}px; height: {h}px; border-radius: 8px; display: grid; place-items: center; background: var(--sc); "
        "color: var(--ink); font: 600 {f}px/1 " + SERIF)
T1 = "font-size: 15px; font-weight: 600; color: var(--ink); white-space: nowrap; overflow: hidden; text-overflow: ellipsis"
T2 = "font-size: 13px; color: var(--ink2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis"
ROW = "width: 100%; display: flex; align-items: center; gap: 12px; padding: 12px 4px; border: 0; border-bottom: 1px solid var(--line); background: transparent; text-align: left"
BTN = "height: 44px; padding: 0 18px; border-radius: 999px; display: inline-flex; align-items: center; gap: 8px; font-size: 14px; font-weight: 600; white-space: nowrap"
B_PRI = BTN + "; border: 0; background: var(--p); color: var(--onP)"
B_GHO = BTN + "; border: 1px solid var(--line2); background: transparent; color: var(--p)"
B_TON = BTN + "; border: 0; background: var(--pc); color: var(--onPc)"
H2 = "margin: 22px 0 8px; font: 600 13px/1.3 " + SANS + "; color: var(--ink2)"
EASE = "cubic-bezier(.2,.8,.2,1)"


def iconbtn(name, label, color="var(--ink2)"):
    return f'<button type="button" aria-label="{label}" style="width: 44px; height: 44px; flex: none; border: 0; border-radius: 999px; background: transparent; color: {color}; display: grid; place-items: center">{ic(name)}</button>'


def topbar(title, acts="", border=True):
    return (f'<header style="display: flex; align-items: center; gap: 4px; padding: 6px 8px 6px 18px; min-height: 56px; box-sizing: border-box; '
            f'{"border-bottom: 1px solid var(--line); " if border else ""}background: var(--bg)">'
            f'<h1 style="flex: 1; min-width: 0; margin: 0; font: 700 18px/1.3 {SERIF}; color: var(--ink)">{title}</h1>{acts}</header>')


def search():
    return iconbtn('search', '검색')


def cont_card():
    """이어 쓰기 카드 — 마지막 두 블록을 명조로 미리보기."""
    q = (f'<blockquote style="margin: 14px 0 16px; padding: 12px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); '
         f'font: 400 15px/1.75 {SERIF}; color: var(--ink)">'
         f'<div><b style="font: 600 12.5px/1 {SANS}; color: var(--ink2); margin-right: 8px">무진</b>그러니까 더더욱 대답하지 마. 등이 꺼지면 우리도 길을 잃는다.</div>'
         f'<div style="margin-top: 6px"><b style="font: 600 12.5px/1 {SANS}; color: var(--ink2); margin-right: 8px">하늬</b>이건… 제 발자국이 아니에요.</div></blockquote>')
    return (f'<section aria-label="이어 쓰기" style="padding: 20px 20px 18px; border-radius: 24px; background: var(--surf); border: 1px solid var(--line)">'
            f'<div style="font-size: 12.5px; font-weight: 600; color: var(--p)">이어 쓰기</div>'
            f'<h2 style="margin: 6px 0 2px; font: 700 24px/1.2 {SERIF}; color: var(--ink)">2장 · 잔향</h2>'
            f'<div style="font-size: 13px; color: var(--ink2)">「유리등 항로」 · 어제 23:40 · 블록 42개</div>{q}'
            f'<div style="display: flex; gap: 8px; flex-wrap: wrap"><button type="button" style="{B_PRI}">{ic("pen", 18)}이어 쓰기</button>'
            f'<button type="button" style="{B_GHO}">관계 지도</button></div></section>')


def recent_rows(n=3):
    return "".join(f'<button type="button" style="{ROW}"><span style="{GLYPH}">{ic(i, 18)}</span>'
                   f'<span style="flex: 1; min-width: 0"><span style="display: block; {T1}">{a}</span><span style="display: block; {T2}">{b}</span></span>'
                   f'<span style="color: var(--ink2); display: grid">{ic("chevr", 18)}</span></button>' for i, a, b in RECENT[:n])


def recent_list():
    return f'<h2 style="{H2}">최근</h2><div>{recent_rows()}</div>'


def proj_row(p, sel=False, click=""):
    st = ROW + ("; background: var(--sc); border-radius: 12px; padding-left: 10px; padding-right: 10px" if sel else "")
    cur = ' aria-current="true"' if sel else ""
    return (f'<button type="button"{cur}{click} style="{st}"><span aria-hidden="true" style="{MONO.format(w=44, h=52, f=18)}">{p["ti"][0]}</span>'
            f'<span style="flex: 1; min-width: 0"><span style="display: block; {T1}">{p["ti"]}</span><span style="display: block; {T2}">{p["sm"]}</span>'
            f'<span style="display: block; {T2}">{p["m"]}</span></span></button>')


def new_btn():
    return f'<button type="button" style="{B_TON}">{ic("plus", 18)}새 세계관</button>'


def lib_list():
    return f'<div>{"".join(proj_row(p) for p in PROJECTS)}</div><div style="margin-top: 14px">{new_btn()}</div>'


def arch_tpl():
    """동작하는 아카이브 목록 — 복원을 누르면 행이 옅어지며 빠지고(0.2초) 알림."""
    return f"""<p style="margin: 0 0 6px; font-size: 13px; color: var(--ink2); line-height: 1.55">보관한 항목은 목록에서 빠지지만 지워지지 않습니다.</p>
<sc-for list="{{{{ archItems }}}}" as="a" hint-placeholder-count="3">
  <div style="display: flex; align-items: center; gap: 12px; padding: 12px 4px; border-bottom: 1px solid var(--line); transition: opacity .2s ease-out, transform .2s ease-out; {{{{ a.leaveStyle }}}}">
    <span style="{GLYPH}">{ic("arch", 18)}</span>
    <span style="flex: 1; min-width: 0"><span style="display: block; {T1}">{{{{ a.t }}}}</span><span style="display: block; {T2}">{{{{ a.s }}}}</span></span>
    <button type="button" aria-label="{{{{ a.label }}}}" onClick="{{{{ a.restore }}}}" style="flex: none; height: 40px; padding: 0 12px; border-radius: 999px; border: 1px solid var(--line2); background: transparent; color: var(--p); display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 600">{ic("restore", 16)}복원</button>
  </div>
</sc-for>
<sc-if value="{{{{ archEmpty }}}}" hint-placeholder-val="{{{{ false }}}}">
  <div style="padding: 36px 8px; text-align: center; color: var(--ink2); font-size: 13.5px; animation: cvFade .2s ease-out"><span style="display: inline-grid; color: var(--ink2)">{ic("arch", 28, 1.5)}</span><div style="margin-top: 8px; color: var(--ink); font-weight: 600">보관한 항목이 없어요</div></div>
</sc-if>"""


def toast_tpl(pos="bottom: 94px"):
    return f"""<sc-if value="{{{{ toastOn }}}}" hint-placeholder-val="{{{{ false }}}}">
  <div role="status" style="position: absolute; left: 50%; {pos}; transform: translateX(-50%); display: inline-flex; gap: 8px; align-items: center; padding: 9px 15px; border-radius: 999px; background: var(--inv); color: var(--onInv); font-size: 13px; white-space: nowrap; animation: cvFade .2s ease-out"><span style="color: var(--invP); display: grid">{ic('check', 16, 2.4)}</span>복원됨</div>
</sc-if>"""


# ---------- 독바 (반대 색 띠) ----------
# 반복되는 정적 스타일은 helmet CSS로 (선택자는 aria-label에 건다). 상태별 색만 인라인.
NAV_CSS = (
    'nav[aria-label="독바"]>button{position:relative;border:0;background:transparent;display:flex;flex-direction:column;align-items:center;gap:4px;padding:0 0 2px;min-height:54px;font-size:12px;color:var(--onInv2);transition:color .2s}'
    'nav[aria-label="독바"]>button>span{width:56px;height:32px;display:grid;place-items:center;transition:color .2s}'
    'nav[aria-label="독바"] button:focus-visible{outline-color:var(--invP)}'
    'nav[aria-label="사이드 패널"]{width:228px;height:100%;box-sizing:border-box;padding:12px;display:flex;flex-direction:column;gap:2px;animation:cvFade .2s ease-out}'
    'nav[aria-label="사이드 패널"]>button{width:100%;border:0;display:flex;align-items:center;gap:12px;height:44px;flex:none;padding:0 14px;border-radius:999px;font-size:14.5px;white-space:nowrap;text-align:left;background:transparent;transition:background .2s,color .2s}'
    'nav[aria-label="사이드 레일"]{width:84px;height:100%;box-sizing:border-box;padding:12px 4px;display:flex;flex-direction:column;align-items:center;gap:2px;animation:cvFade .2s ease-out}'
    'nav[aria-label="사이드 레일"]>button{width:76px;border:0;background:transparent;display:flex;flex-direction:column;align-items:center;gap:3px;padding:4px 0 6px;font-size:11.5px;white-space:nowrap;transition:color .2s}'
    'nav[aria-label="사이드 레일"]>button>span{width:52px;height:30px;border-radius:999px;display:grid;place-items:center;transition:background .2s,color .2s}'
    'nav[aria-label^="사이드"] header button{width:44px;height:44px;flex:none;border:0;border-radius:999px;background:transparent;display:grid;place-items:center}'
)
BAND_PANEL_CSS = 'nav[aria-label^="사이드"] button:focus-visible{outline-color:var(--invP)}nav[aria-label="사이드 패널"]{animation:none}'


def dock_tpl():
    """선택 알약은 하나뿐 — translateX로 0.2초 옮겨 간다. 아이콘·라벨 색도 0.2초. 설정은 다른 페이지(멈춘 항목)."""
    items = "".join(
        f'<button type="button" aria-current="{{{{ cur_{k} }}}}" onClick="{{{{ go_{k} }}}}" style="{{{{ dl_{k} }}}}"><span style="{{{{ di_{k} }}}}">{ic(i)}</span>{l}</button>'
        for k, l, i in NAV[:3]) + f'<button type="button"><span>{ic(NAV[3][2])}</span>{NAV[3][1]}</button>'
    return (f'<nav aria-label="독바" style="position: relative; flex: none; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); '
            f'padding: 8px 8px 14px; background: var(--inv); color: var(--onInv)">'
            f'<div aria-hidden="true" style="position: absolute; left: 8px; top: 8px; width: calc((100% - 16px) / 4); height: 32px; display: flex; justify-content: center; '
            f'transform: translateX({{{{ pillX }}}}); transition: transform .2s {EASE}"><span style="width: 56px; height: 32px; border-radius: 999px; background: var(--invP)"></span></div>'
            f'{items}</nav>')


# ---------- 사이드 패널 / 레일 (일반 면 · 비교안은 띠) ----------
def panel_colors(band):
    if band:
        return dict(bg="var(--inv)", edge="", logo="var(--onInv)", grp="var(--onInv2)", ib="var(--onInv)", sep="var(--onInv2)",
                    on="background: var(--invP); color: var(--onInvP); font-weight: 600", pill="background: var(--invP); color: var(--onInvP)",
                    lon="color: var(--onInv); font-weight: 600", off="color: var(--onInv2)")
    return dict(bg="var(--bg)", edge="border-right: 1px solid var(--line); ", logo="var(--ink)", grp="var(--ink2)", ib="var(--ink2)", sep="var(--line)",
                on="background: var(--pc); color: var(--onPc); font-weight: 600", pill="background: var(--pc); color: var(--onPc)",
                lon="color: var(--ink); font-weight: 600", off="color: var(--ink2)")


def _nav_fns(sel):
    if sel is None:
        return (lambda k: f' aria-current="{{{{ cur_{k} }}}}" onClick="{{{{ go_{k} }}}}"'), True
    return (lambda k: ' aria-current="page"' if k == sel else ''), False


def panel_full(band=False, sel=None, toggle="{{ toggleRail }}"):
    """펼친 사이드 패널 228. sel=None이면 템플릿 구멍(rf_*), 아니면 정적. 설정·원고·지도·위키는 이 페이지 밖(멈춘 항목)."""
    c = panel_colors(band)
    attrs, tpl = _nav_fns(sel)
    st = (lambda k: f"{{{{ rf_{k} }}}}") if tpl else (lambda k: c['on'] if k == sel else c['off'])
    it = lambda k, l, i: f'<button type="button"{attrs(k)} style="{st(k)}">{ic(i)}{l}</button>'
    dead = lambda i, l: f'<button type="button" style="{c["off"]}">{ic(i)}{l}</button>'
    tg = f' onClick="{toggle}"' if toggle else ""
    return f"""<nav aria-label="사이드 패널">
  <header style="display: flex; align-items: center; gap: 4px; margin: 0 0 10px -4px"><button type="button" aria-label="사이드 패널 접기" aria-expanded="true"{tg} style="color: {c['ib']}">{ic('menu')}</button><span style="font: 600 15px/1.2 {SANS}; color: {c['logo']}">Civilight</span></header>
  {''.join(it(k, l, i) for k, l, i in NAV[:3])}
  <div style="margin: 14px 14px 4px; font-size: 12px; color: {c['grp']}; white-space: nowrap">「유리등 항로」</div>
  {''.join(dead(i, l) for i, l in PROJ_NAV)}
  <div style="flex: 1"></div>
  {dead(NAV[3][2], NAV[3][1])}
</nav>"""


def panel_mini(band=False, sel=None, toggle="{{ toggleRail }}"):
    """접힌 아이콘 레일 84 — 알약 아이콘 + 작은 라벨."""
    c = panel_colors(band)
    attrs, tpl = _nav_fns(sel)
    pst = (lambda k: f"{{{{ rp_{k} }}}}") if tpl else (lambda k: c['pill'] if k == sel else '')
    lst = (lambda k: f"{{{{ rl_{k} }}}}") if tpl else (lambda k: c['lon'] if k == sel else c['off'])
    it = lambda k, l, i: f'<button type="button"{attrs(k)} style="{lst(k)}"><span style="{pst(k)}">{ic(i)}</span>{l}</button>'
    dead = lambda i, l: f'<button type="button" style="{c["off"]}"><span>{ic(i)}</span>{l}</button>'
    tg = f' onClick="{toggle}"' if toggle else ""
    return f"""<nav aria-label="사이드 레일">
  <header style="margin-bottom: 8px"><button type="button" aria-label="사이드 패널 펼치기" aria-expanded="false"{tg} style="color: {c['ib']}">{ic('menu')}</button></header>
  {''.join(it(k, l, i) for k, l, i in NAV[:3])}
  <div aria-hidden="true" style="width: 100%; height: 1px; margin: 10px 0 4px; background: {c['sep']}"></div>
  {''.join(dead(i, l) for i, l in PROJ_NAV)}
  <div style="flex: 1"></div>
  {dead(NAV[3][2], NAV[3][1])}
</nav>"""


def panel_tpl(band=False):
    c = panel_colors(band)
    return (f'<div style="flex: none; height: 100%; width: {{{{ railW }}}}; overflow: hidden; transition: width .2s {EASE}; background: {c["bg"]}; {c["edge"]}box-sizing: border-box">'
            f'<sc-if value="{{{{ railOpen }}}}" hint-placeholder-val="{{{{ true }}}}">{panel_full(band)}</sc-if>'
            f'<sc-if value="{{{{ railMini }}}}" hint-placeholder-val="{{{{ false }}}}">{panel_mini(band)}</sc-if></div>')


# ---------- 공통 JS ----------
NAV_JS = """    const NAVK = ['home', 'library', 'archive'];
    const navVals = (nav, go, band) => { const o = { pillX: (NAVK.indexOf(nav) * 100) + '%' };
      NAVK.forEach(k => { const on = nav === k;
        o['cur_' + k] = on ? 'page' : 'false';
        o['go_' + k] = () => go(k);
        o['dl_' + k] = on ? 'color: var(--onInv); font-weight: 600;' : 'color: var(--onInv2);';
        o['di_' + k] = on ? 'color: var(--onInvP);' : '';
        o['rf_' + k] = on ? (band ? 'background: var(--invP); color: var(--onInvP); font-weight: 600;' : 'background: var(--pc); color: var(--onPc); font-weight: 600;')
                          : (band ? 'background: transparent; color: var(--onInv2);' : 'background: transparent; color: var(--ink2);');
        o['rp_' + k] = on ? (band ? 'background: var(--invP); color: var(--onInvP);' : 'background: var(--pc); color: var(--onPc);') : '';
        o['rl_' + k] = on ? (band ? 'color: var(--onInv); font-weight: 600;' : 'color: var(--ink); font-weight: 600;') : (band ? 'color: var(--onInv2);' : 'color: var(--ink2);');
      }); return o; };
"""
ARCH_JS = """    const archItems = s.arch.map(a => ({ ...a, label: a.t + ' 복원',
      leaveStyle: s.leaving === a.id ? 'opacity: 0; transform: translateX(24px); pointer-events: none;' : '',
      restore: () => this.restore(a.id) }));
"""
RESTORE_M = """  restore(id) {
    if (this.state.leaving) return;
    this.setState({ leaving: id });
    setTimeout(() => this.setState({ arch: this.state.arch.filter(x => x.id !== id), leaving: null, toast: true }), 200);
    clearTimeout(this.tt); this.tt = setTimeout(() => this.setState({ toast: false }), 1800);
  }"""


def cell(title, roles, inner, span=1):
    return f"""<section style="grid-column: span {span}; background: var(--bg); border: 1px solid var(--line); border-radius: 16px; padding: 16px; display: flex; flex-direction: column; gap: 12px">
  <div><h3 style="margin: 0; font: 700 14px/1.3 {SANS}; color: var(--ink)">{title}</h3><div style="font-size: 11.5px; color: var(--ink2); margin-top: 3px; line-height: 1.45">{roles}</div></div>
  {inner}
</section>"""


def cap(t):
    return f'<div style="font-size: 11px; color: var(--ink2)">{t}</div>'


# ---------- 출력: 인라인 style의 ": " "; " 공백만 줄여서 쓴다 (값은 그대로) ----------
def emit(name, html):
    html = re.sub(r'style="([^"]*)"', lambda m: 'style="' + re.sub(r'\s*([:;,])\s*', r'\1', m.group(1)).strip() + '"', html)
    write(OUT, name, html)


# ================= 1) 구성 컴포넌트 시트 =================
def sheet():
    W, H = 1280, 1530
    frame = "border: 1px solid var(--line); border-radius: 12px; overflow: hidden"
    side_note = lambda t: f'<div style="flex: 1; padding: 14px; font-size: 12px; color: var(--ink2); line-height: 1.6">{t}</div>'
    cells = [
        cell("독바 · 반대 색 띠", "inverseSurface 띠 + onInverseSurface 라벨 · 선택 = inversePrimary 알약 하나가 0.2초 옮겨 감 · 띠 위 금색 표식 없음",
             f'<div style="{frame}">{dock_tpl()}</div>' + cap("홈·라이브러리·아카이브를 눌러 보기 · 좁은 화면(커버) 전용 · 설정은 테마 페이지")),
        cell("상단 바", "surface 면 + 아래 outlineVariant 선 · 제목 명조 · 아이콘 버튼 44 = onSurfaceVariant",
             f'<div style="{frame}">{topbar("홈", search())}</div>' + cap("목록-상세의 목록 쪽 (펼친 화면)") +
             f'<div style="{frame}">{topbar("라이브러리")}</div>'),
        cell("버튼 3종 · 「새 세계관」", "채움 = primary(이어 쓰기·열기) · 테두리 = outline + primary 글자 · 옅은 채움 = primaryContainer(새 세계관)",
             f'<div style="display: flex; gap: 8px; flex-wrap: wrap"><button type="button" style="{B_PRI}">{ic("pen", 18)}이어 쓰기</button>'
             f'<button type="button" style="{B_GHO}">{ic("arch", 18)}보관</button></div>'
             f'<div style="display: flex; gap: 8px; flex-wrap: wrap; align-items: center">{new_btn()}<span style="font-size: 11px; color: var(--ink2)">라이브러리 목록 끝</span></div>'
             + cap("모두 높이 44 알약 · 강조색은 버튼 면·글자에만")),
        cell("이어 쓰기 카드", "surface 카드 · 모서리 24 · 라벨 primary · 제목 명조 · 마지막 두 블록을 명조로 미리보기", cont_card()),
        cell("최근 항목 · 프로젝트 행", "글리프 40 / 모노그램 = 세로 사각(명조) · surfaceContainer · 행 사이 outlineVariant 선 · 선택(넓은 화면) = surfaceContainer 바탕",
             f'<div>{recent_rows(2)}</div>' + cap("프로젝트 행 · 첫 행 = 목록-상세에서 선택됨") + proj_row(PROJECTS[0], sel=True) + proj_row(PROJECTS[1])),
        cell("아카이브 행 + 복원", "surfaceContainer 글리프 + 제목·설명 · 복원 = outline 알약 + primary 글자 · 알림 = inverseSurface (작게)",
             f'<div style="position: relative">{arch_tpl()}{toast_tpl("top: 150px")}</div>' + cap("‘복원’을 눌러 보기 · 행이 0.2초 옅어지며 빠지고 알림") +
             f'<div><button type="button" onClick="{{{{ resetArch }}}}" style="border: 0; background: transparent; color: var(--p); font-weight: 600; font-size: 12.5px; padding: 8px 0; min-height: 36px">다시 채우기</button></div>'),
        cell("펼친 사이드 패널", "일반 surface 면 + 오른쪽 outlineVariant 선 · 선택 = primaryContainer 알약 · ≡ = 접기(너비 0.2초)",
             f'<div style="{frame}; height: 540px; display: flex; background: var(--sc)"><div style="flex: none; background: var(--bg); border-right: 1px solid var(--line)">'
             f'{panel_full(sel="home", toggle="")}</div>{side_note("넓은 화면 기본.<br><br>위: 홈·라이브러리·아카이브<br>가운데: 열린 세계관의 원고·지도·위키<br>아래: 설정")}</div>'),
        cell("사이드 레일 (접힘)", "일반 surface 면 · 아이콘 알약 52×30 + 라벨 · 선택 = primaryContainer 알약 · 반대 색 띠는 쓰지 않음",
             f'<div style="{frame}; height: 540px; display: flex; background: var(--sc)"><div style="flex: none; background: var(--bg); border-right: 1px solid var(--line)">'
             f'{panel_mini(sel="library", toggle="")}</div>{side_note("패널을 접었을 때.<br><br>같은 목적지 · 같은 순서.<br>독바(커버)와도 같은 아이콘.")}</div>'),
        cell("규칙 한눈에", "반대 색 띠는 장면 블록·독바 두 곳만",
             f'<div style="font-size: 13px; line-height: 1.7; color: var(--ink)">'
             f'<div><b>좁은 화면</b> — 하단 독바 (띠, 선택 알약 inversePrimary)</div>'
             f'<div><b>넓은 화면</b> — 사이드 패널 228 ↔ 레일 84 (일반 면, 선택 primaryContainer)</div>'
             f'<div><b>내용 교체</b> — 탭을 바꾸면 cvFade 0.2초</div>'
             f'<div><b>라이브러리</b> — 넓은 화면은 목록-상세 2분할</div></div>'),
    ]
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; box-sizing: border-box; background: var(--surf); color: var(--ink); font-family: {SANS}; display: flex; flex-direction: column">
{toolstrip("구성 컴포넌트 · 독바 항목과 아카이브의 ‘복원’을 눌러 보기")}
<div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 18px">
  <div><h1 style="margin: 0; font: 700 26px/1.25 {SERIF}">홈 · 라이브러리 · 아카이브 · 구성 컴포넌트</h1>
  <p style="margin: 6px 0 0; font-size: 13.5px; color: var(--ink2)">같은 목적지를 두 형태로: 좁은 화면은 하단 독바(반대 색 띠), 넓은 화면은 사이드 패널·레일(일반 면).</p></div>
  <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; align-items: start">
{chr(10).join(cells)}
  </div>
</div>
</div>"""
    init = {"nav": "home", "arch": ARCH, "leaving": None, "toast": False}
    logic = "    const s = this.state;\n" + NAV_JS + ARCH_JS + """    return { ...base, ...navVals(s.nav, (k) => this.setState({ nav: k }), false),
      archItems, archEmpty: s.arch.length === 0, toastOn: s.toast,
      resetArch: () => this.setState({ arch: """ + json.dumps(ARCH, ensure_ascii=False) + """, leaving: null }) };"""
    emit("home/Components.dc.html", page("홈 · 구성 컴포넌트", W, H + 48, body, logic, extra_css=NAV_CSS,
                                          state_init=json.dumps(init, ensure_ascii=False), methods=RESTORE_M))
    return W, H + 48


# ================= 2) 커버 화면 · 독바 =================
def cover():
    W, H = 380, 820

    def view(key, inner):
        return (f'<sc-if value="{{{{ is_{key} }}}}" hint-placeholder-val="{{{{ {"true" if key == "home" else "false"} }}}}">'
                f'<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; animation: cvFade .2s ease-out">{topbar(TITLE[key], search())}'
                f'<main style="flex: 1; overflow-y: auto; padding: 4px 18px 24px">{inner}</main></div></sc-if>')

    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("하단 독바로 홈·라이브러리·아카이브 전환 · 아카이브에서 ‘복원’")}
<div style="height: {H}px; display: flex; flex-direction: column; position: relative; overflow: hidden">
  {view('home', '<div style="height: 14px"></div>' + cont_card() + recent_list())}
  {view('library', lib_list())}
  {view('archive', '<div style="height: 14px"></div>' + arch_tpl())}
  {dock_tpl()}
  {toast_tpl()}
</div>
</div>"""
    init = {"nav": "home", "arch": ARCH, "leaving": None, "toast": False}
    logic = "    const s = this.state;\n" + NAV_JS + ARCH_JS + """    const out = { ...base, ...navVals(s.nav, (k) => this.setState({ nav: k }), false), archItems, archEmpty: s.arch.length === 0, toastOn: s.toast };
    NAVK.forEach(k => { out['is_' + k] = s.nav === k; });
    return out;"""
    emit("home/Cover.dc.html", page("홈 · 커버 화면", W, H + 48, body, logic, extra_css=NAV_CSS,
                                     state_init=json.dumps(init, ensure_ascii=False), methods=RESTORE_M))
    return W, H + 48


# ================= 3) 펼친 화면 · 사이드 패널 (+ 4) 비교안: 띠 패널, 정적) =================
def detail_tpl():
    """상세는 하나만 그리고, 바뀔 때 위에 덮은 면이 cvFade를 거꾸로(1→0) 돌며 걷힌다 → 내용이 0.2초 들어옴."""
    veil = '<div aria-hidden="true" style="position: absolute; inset: 0; background: var(--bg); opacity: 0; pointer-events: none; animation: cvFade .2s ease-out reverse"></div>'
    return f"""<div style="position: relative; padding: 20px 22px 24px">
  <div style="font-size: 13px; color: var(--ink2)">라이브러리</div>
  <h2 style="margin: 6px 0 4px; font: 700 26px/1.2 {SERIF}; color: var(--ink)">{{{{ dp.ti }}}}</h2>
  <div style="font-size: 13px; color: var(--ink2); line-height: 1.5">{{{{ dp.sm }}}} · 마지막 수정 {{{{ dp.u }}}}</div>
  <div style="display: flex; gap: 8px; margin: 16px 0 4px; flex-wrap: wrap"><button type="button" style="{B_PRI}">열기</button><button type="button" style="{B_GHO}">{ic("arch", 18)}보관</button></div>
  <h3 style="{H2}">파일 구성</h3>
  <div style="background: var(--surf); border: 1px solid var(--line); border-radius: 16px; padding: 2px 14px">
    <sc-for list="{{{{ dp.files }}}}" as="f" hint-placeholder-count="4">
      <div style="display: flex; align-items: center; gap: 12px; padding: 10px 0; {{{{ f.edge }}}}"><span style="{GLYPH}"><sc-if value="{{{{ f.isPen }}}}" hint-placeholder-val="{{{{ true }}}}">{ic("pen", 18)}</sc-if><sc-if value="{{{{ f.isWiki }}}}" hint-placeholder-val="{{{{ false }}}}">{ic("wiki", 18)}</sc-if><sc-if value="{{{{ f.isMap }}}}" hint-placeholder-val="{{{{ false }}}}">{ic("map", 18)}</sc-if><sc-if value="{{{{ f.isFile }}}}" hint-placeholder-val="{{{{ false }}}}">{ic("file", 18)}</sc-if></span>
        <span style="flex: 1; {T1}">{{{{ f.n }}}}</span><span style="{T2}">{{{{ f.c }}}}</span></div>
    </sc-for>
  </div>
  <p style="margin: 12px 0 0; font-size: 13px; color: var(--ink2); line-height: 1.55">{{{{ dp.ti }}}}.cvl — 한 파일 안에 원고·위키·지도·자료가 계층으로 묶여 있습니다.</p>
  <sc-if value="{{{{ flipA }}}}" hint-placeholder-val="{{{{ false }}}}">{veil}</sc-if><sc-if value="{{{{ flipB }}}}" hint-placeholder-val="{{{{ false }}}}">{veil}</sc-if>
</div>"""


def home_view(click=True):
    fade = '; animation: cvFade .2s ease-out' if click else ''
    cards = "".join(
        f'<button type="button"{f" onClick=\"{{{{ open_{p['id']} }}}}\"" if click else ""} style="padding: 14px; text-align: left; background: var(--surf); border: 1px solid var(--line); border-radius: 16px; display: flex; flex-direction: column; gap: 2px">'
        f'<span aria-hidden="true" style="{MONO.format(w=40, h=48, f=18)}; margin-bottom: 8px">{p["ti"][0]}</span>'
        f'<span style="{T1}">{p["ti"]}</span><span style="{T2}">{p["m"]}</span></button>' for p in PROJECTS)
    return f"""<div style="flex: 1; min-height: 0; display: flex; flex-direction: column{fade}">{topbar("홈", search())}
  <main style="flex: 1; overflow-y: auto; padding: 14px 20px 24px"><div style="display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 22px; align-items: start">
    {cont_card()}<div style="margin-top: -22px">{recent_list()}</div>
    <div style="grid-column: 1 / -1"><h2 style="{H2}; margin-top: 0">라이브러리</h2><div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px">{cards}</div></div>
  </div></main></div>"""


def wide():
    W, H = 880, 800
    rows = f"""<sc-for list="{{{{ projItems }}}}" as="p" hint-placeholder-count="3">
  <button type="button" aria-current="{{{{ p.cur }}}}" onClick="{{{{ p.pick }}}}" style="{ROW}; transition: background .2s; {{{{ p.selStyle }}}}"><span aria-hidden="true" style="{MONO.format(w=44, h=52, f=18)}">{{{{ p.mono }}}}</span>
    <span style="flex: 1; min-width: 0"><span style="display: block; {T1}">{{{{ p.ti }}}}</span><span style="display: block; {T2}">{{{{ p.sm }}}}</span><span style="display: block; {T2}">{{{{ p.m }}}}</span></span></button>
</sc-for>"""
    library = f"""<div style="flex: 1; min-height: 0; display: flex; animation: cvFade .2s ease-out">
  <div style="flex: none; width: 290px; border-right: 1px solid var(--line); display: flex; flex-direction: column; min-height: 0">{topbar("라이브러리")}
    <div style="flex: 1; overflow-y: auto; padding: 6px 12px 20px">{rows}<div style="margin-top: 14px">{new_btn()}</div></div></div>
  <section aria-label="프로젝트 상세" style="flex: 1; min-width: 0; overflow-y: auto">{detail_tpl()}</section></div>"""
    archive = f"""<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; animation: cvFade .2s ease-out">{topbar("아카이브", search())}
  <main style="flex: 1; overflow-y: auto; padding: 14px 20px 24px"><div style="max-width: 600px">{arch_tpl()}</div></main></div>"""
    views = "".join(f'<sc-if value="{{{{ is_{k} }}}}" hint-placeholder-val="{{{{ {"true" if k == "home" else "false"} }}}}">{v}</sc-if>'
                    for k, v in (("home", home_view()), ("library", library), ("archive", archive)))
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("펼친 화면 (Expanded 880×800) · 왼쪽 위 ≡ 로 패널 접기·펴기 · 라이브러리에서 행을 눌러 상세 바꾸기")}
<div style="height: {H}px; display: flex; min-height: 0; position: relative; overflow: hidden">
  {panel_tpl()}
  <div style="flex: 1; min-width: 0; display: flex; flex-direction: column; position: relative">{views}{toast_tpl("bottom: 24px")}</div>
</div>
</div>"""
    projs = [dict(id=p['id'], ti=p['ti'], sm=p['sm'], m=p['m'], u=p['u'], files=[dict(i=i, n=n, c=c) for i, n, c in p['files']]) for p in PROJECTS]
    init = {"nav": "home", "railOpen": True, "lib": "p1", "flip": 0, "arch": ARCH, "leaving": None, "toast": False}
    logic = ("    const s = this.state;\n    const PROJ = " + json.dumps(projs, ensure_ascii=False) + ";\n" + NAV_JS + ARCH_JS +
             """    const pick = (id) => { if (id !== s.lib) this.setState({ lib: id, flip: s.flip + 1 }); };
    const p = PROJ.find(x => x.id === s.lib) || PROJ[0];
    const dp = { ...p, files: p.files.map((f, i) => ({ ...f, isPen: f.i === 'pen', isWiki: f.i === 'wiki', isMap: f.i === 'map', isFile: f.i === 'file',
      edge: i < p.files.length - 1 ? 'border-bottom: 1px solid var(--line);' : '' })) };
    const projItems = PROJ.map(x => { const on = x.id === s.lib; return { ...x, mono: x.ti[0], cur: on ? 'true' : 'false',
      selStyle: on ? 'background: var(--sc); border-radius: 12px; padding-left: 10px; padding-right: 10px;' : '', pick: () => pick(x.id) }; });
    const out = { ...base, ...navVals(s.nav, (k) => this.setState({ nav: k }), false),
      railOpen: s.railOpen, railMini: !s.railOpen, railW: s.railOpen ? '228px' : '84px',
      toggleRail: () => this.setState({ railOpen: !s.railOpen }),
      projItems, dp, flipA: s.flip > 0 && s.flip % 2 === 1, flipB: s.flip > 0 && s.flip % 2 === 0,
      archItems, archEmpty: s.arch.length === 0, toastOn: s.toast };
    NAVK.forEach(k => { out['is_' + k] = s.nav === k; });
    PROJ.forEach(x => { out['open_' + x.id] = () => this.setState({ nav: 'library', lib: x.id, flip: x.id === s.lib ? s.flip : s.flip + 1 }); });
    return out;""")
    emit("home/Expanded.dc.html", page("홈 · 펼친 화면", W, H + 48, body, logic, extra_css=NAV_CSS,
                                       state_init=json.dumps(init, ensure_ascii=False), methods=RESTORE_M))
    return W, H + 48


def wide_band():
    """비교안 — 같은 펼친 홈 화면, 사이드 패널만 반대 색 띠. 정적(라이트/다크만)."""
    W, H = 880, 800
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("비교안: 사이드 패널도 반대 색 띠로 칠하면? · 기본 규칙은 독바만 띠, 넓은 화면 패널은 일반 면 (옆 보드와 비교)")}
<div style="height: {H}px; display: flex; min-height: 0">
  <div style="flex: none; height: 100%; background: var(--inv)">{panel_full(band=True, sel="home", toggle="")}</div>
  <div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{home_view(click=False)}</div>
</div>
</div>"""
    emit("home/ExpandedBand.dc.html", page("홈 · 펼친 화면 · 비교안(띠 패널)", W, H + 48, body, "    return { ...base };",
                                           extra_css=NAV_CSS + BAND_PANEL_CSS))
    return W, H + 48


if __name__ == "__main__":
    print(json.dumps({"Components": sheet(), "Cover": cover(), "Expanded": wide(), "ExpandedBand": wide_band()}))
