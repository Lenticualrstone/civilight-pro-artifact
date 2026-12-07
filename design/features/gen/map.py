"""3. 노드 연결형 마인드맵 + 파일 탐색기 페이지: 구성 컴포넌트 + 세부 화면 3개.
레이아웃·데이터는 시안 A(nodeSVG, mapSVG, treeLayout, filesNodeSVG, filesList, viewToggle, subtabs, ftb,
mapCanvas, inspector, selCard, mapCompact, mapWide / NODES, EDGES, FILES)에서 옮기고 색만 바꿨다.
노드는 각각 따로 놓인 <button>(절대 위치), 선만 한 장의 SVG."""
import json, re, sys
from lib import *

OUT = sys.argv[1]

# ---------- 데이터 (시안 A) ----------
FILES = {'n': '유리등 항로.cvl', 'c': [
    {'n': '원고', 'c': [{'n': '1장 · 출항 전야'}, {'n': '2장 · 잔향'}, {'n': '3장 · 첫 번째 등'}]},
    {'n': '위키', 'c': [{'n': '인물', 'c': [{'n': '하늬'}, {'n': '무진'}, {'n': '여울'}]},
                      {'n': '용어', 'c': [{'n': '유리등'}, {'n': '잔향'}]},
                      {'n': '설정', 'c': [{'n': '안개해'}, {'n': '등불조합'}]}]},
    {'n': '지도', 'c': [{'n': '관계 지도'}]},
    {'n': '자료', 'c': [{'n': '항로도.png'}]}]}

# 시안 A EDGES. 4번째 값 1 = 점선 (분기 → 결과 원고, 각주 연결)
EDGES = [['ch2', 'haneui', '등장', 0], ['haneui', 'mujin', '스승', 0], ['haneui', 'yeoul', '어머니', 0],
         ['mujin', 'guild', '전 조합원', 0], ['haneui', 'lamp', '물려받음', 0], ['lamp', 'fogsea', '길잡이', 0],
         ['yeoul', 'fogsea', '사라진 곳', 0], ['ch2', 'b1', '', 0], ['b1', 'ch3a', '', 1], ['b1', 'ch3b', '', 1],
         ['yeoul', 'f1', '', 1]]

BASE_NODES = {
    'ch2': dict(k='원고', ti='2장 · 잔향'),
    'haneui': dict(k='인물', ti='하늬'), 'mujin': dict(k='인물', ti='무진'), 'yeoul': dict(k='인물', ti='여울'),
    'lamp': dict(k='용어', ti='유리등'), 'fogsea': dict(k='설정', ti='안개해'), 'guild': dict(k='설정', ti='등불조합'),
    'b1': dict(k='분기', ti='대답할까?'),
    'ch3a': dict(k='원고', sub='대답하지 않음', ti='3장 A · 첫 번째 등'),
    'ch3b': dict(k='원고', sub='대답함', ti='3장 B · 꺼진 등'),
    'f1': dict(k='각주', ti='1', note='여울의 생사는 3장까지 밝히지 않는다.'),
}
# 위키 요약(시안 A WIKI.sm) — 선택 카드·검사 패널 설명
SM = {
    'haneui': '등대선 「여름별」의 견습 항해사. 안개해의 잔향을 유난히 또렷하게 듣는다.',
    'mujin': '「여름별」의 늙은 선장이자 등지기. 등불조합을 떠난 이유를 말하지 않는다.',
    'yeoul': '하늬의 어머니. 7년 전 안개해에서 실종되었다. 그 목소리가 잔향으로 들려온다.',
    'lamp': '안개해에서 길을 비추는 등. 등지기의 기억을 연료로 태운다고 전해진다.',
    'fogsea': '항상 안개에 덮인 북쪽 바다. 나침반이 돌고, 유리등만이 방향을 알려 준다.',
    'guild': '유리등을 만들고 등지기를 기르는 조합. 북항에서 가장 오래된 단체다.',
}

# 커버(380) 배치: 시안 A 좌표를 좁은 폭에 맞게 다시 놓음 (전부 한 화면에 들어오게). (x, y, w) = 중심, 너비
COVER_POS = {'ch2': (70, 122, 112), 'b1': (190, 122, 60), 'ch3b': (302, 122, 130), 'ch3a': (290, 202, 150),
             'haneui': (140, 282, 104), 'yeoul': (310, 312, 104), 'mujin': (62, 382, 104), 'f1': (345, 382, 44),
             'lamp': (165, 462, 100), 'guild': (64, 532, 100), 'fogsea': (300, 542, 100)}
# 펼침(지도 610 폭) 배치: 시안 A 좌표 그대로에 dx -30, dy +90 (3장 A/B·각주만 안쪽으로 조금)
_A = {'ch2': (270, 40), 'haneui': (290, 190), 'mujin': (100, 130), 'yeoul': (500, 230), 'lamp': (270, 370),
      'fogsea': (520, 400), 'guild': (100, 330), 'b1': (420, 40), 'ch3a': (545, 100), 'ch3b': (560, -14), 'f1': (610, 300)}
_W = {'ch3a': 150, 'ch3b': 130, 'b1': 60, 'f1': 44}
EXP_POS = {k: (x - 30, y + 90, _W.get(k, 112)) for k, (x, y) in _A.items()}


def nodes_for(pos):
    return [dict(id=k, x=pos[k][0], y=pos[k][1], w=pos[k][2], **BASE_NODES[k]) for k in BASE_NODES]


MAP_CSS = (".mn{position:absolute;box-sizing:border-box;margin:0;padding:0;border:0;background:transparent;color:var(--ink);font-family:" + SANS + ";text-align:left}"
           ".mbx{position:absolute;inset:0;display:flex;align-items:center;gap:8px;background:var(--surf);transition:border-color .2s,box-shadow .2s}"
           ".mono{flex:none;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--sc);box-shadow:inset 0 0 0 1px var(--line2);color:var(--ink);font:600 13px/1 " + SERIF + "}"
           ".mtx{min-width:0;display:flex;flex-direction:column}"
           ".tk{font-size:11px;line-height:1.35;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
           ".tt{font-size:14px;line-height:1.35;font-weight:600;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
           ".blab{position:absolute;left:50%;bottom:100%;transform:translateX(-50%);margin-bottom:3px;padding:0 4px;background:var(--bg);font-size:11px;color:var(--ink2);white-space:nowrap}"
           ".diap{fill:var(--surf);transition:stroke .2s,stroke-width .2s}"
           ".fnc{position:absolute;left:7px;top:7px;width:30px;height:30px;box-sizing:border-box;border-radius:50%;display:grid;place-items:center;background:var(--surf);font-size:12px;font-weight:600;color:var(--ink);transition:border-color .2s}"
           ".lbl{position:absolute;transform:translate(-50%,-50%);height:22px;box-sizing:border-box;padding:0 8px;border-radius:999px;background:var(--surf);border:1px solid var(--line2);font-size:12px;line-height:20px;color:var(--ink2);white-space:nowrap}"
           ".ed{fill:none;stroke:var(--line2);stroke-width:1.4}.dash{stroke-dasharray:4 4}"
           ".tbb{width:44px;height:44px;border:0;border-radius:999px;background:transparent;color:var(--ink);display:grid;place-items:center}"
           ".segb{border:0;height:34px;padding:0 12px;border-radius:999px;display:inline-flex;align-items:center;gap:5px;font-size:13px;white-space:nowrap;transition:background .2s,color .2s}"
           ".tr{width:100%;height:42px;box-sizing:border-box;border:0;background:transparent;display:flex;align-items:center;gap:8px;border-radius:10px;padding-right:10px;text-align:left;font-size:14.5px;color:var(--ink)}"
           ".fold{flex:none;color:var(--ink2);display:inline-grid;transition:transform .2s}"
           ".ico{color:var(--ink2);display:inline-grid;flex:none}")

MAP_CSS += (".seg{display:inline-flex;gap:2px;padding:2px;border:1px solid var(--line2);border-radius:999px}"
            ".dk{border:0;background:transparent;min-width:72px;min-height:52px;display:flex;flex-direction:column;align-items:center;gap:3px;font-size:12px;color:var(--onInv2)}"
            ".dkp{width:56px;height:30px;border-radius:999px;display:grid;place-items:center}"
            ".dkon{font-weight:600;color:var(--onInv)}.dkpon{background:var(--invP);color:var(--onInvP)}"
            ".card{display:flex;align-items:center;gap:8px;padding:8px 6px 8px 14px;background:var(--surf);border:1px solid var(--line);border-radius:16px;box-shadow:0 8px 24px rgba(0,0,0,.10)}"
            ".ck{display:block;font-size:12px;color:var(--ink2)}.ct{display:block;font-size:15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
            ".pbtn{border:0;height:40px;padding:0 16px;border-radius:999px;background:var(--p);color:var(--onP);font-size:13.5px;font-weight:600;white-space:nowrap}"
            ".gbtn{border:1px solid var(--line2);height:40px;padding:0 14px;border-radius:999px;background:transparent;color:var(--ink);font-size:13.5px;display:inline-flex;align-items:center;gap:6px}"
            ".xbtn{width:40px;height:40px;flex:none;border:0;background:transparent;color:var(--ink2);display:grid;place-items:center}"
            ".tag{font-size:12px;color:var(--ink2);border:1px solid var(--line2);border-radius:999px;padding:1px 9px;white-space:nowrap}"
            ".fnd{height:34px;box-sizing:border-box;display:flex;align-items:center;gap:6px;padding:0 8px;font-size:13px;color:var(--ink);background:var(--surf);border:1.5px solid var(--line2)}"
            ".fndt{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}")
SHEET_CSS = (".cell{background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:12px}"
             ".cellh{margin:0;font:700 14px/1.3 " + SANS + ";color:var(--ink)}.roles{font-size:11.5px;line-height:1.45;color:var(--ink2);margin-top:3px}"
             ".stage{position:relative;display:flex;flex-direction:column;gap:10px}.cap{font-size:11px;color:var(--ink2)}")


def _rules(css):
    out = {}
    for name, decl in re.findall(r"\.([\w-]+)\{([^}]*)\}", css):
        out[name] = ";".join(d.strip() for d in decl.split(";") if d.strip())
    return out


def inline(html, css):
    """클래스 규칙을 각 요소의 style 속성으로 옮긴다 (런타임이 class를 지원하는지 확인되지 않아 인라인으로만 낸다)."""
    R = _rules(css)

    def tag(m):
        t = m.group(0)
        c = re.search(r' class="([^"]*)"', t)
        if not c:
            return t
        decl = ";".join(R[k] for k in c.group(1).split())
        t = t.replace(c.group(0), "", 1)
        st = re.search(r' style="([^"]*)"', t)
        if st:
            return t.replace(st.group(0), f' style="{decl}; {st.group(1)}"', 1)
        return re.sub(r"(/?>)$", f' style="{decl}"\\1', t, count=1)
    return re.sub(r"<[a-zA-Z][^<>]*?class=\"[^\"]*\"[^<>]*>", tag, html)

DIA = "M30 1.5 L58.5 26 L30 50.5 L1.5 26Z"
RAD = {'원고': 4, '인물': 12, '용어': 24, '설정': 24}


def shape_css(k, sel):
    return (f"border-radius: {RAD[k]}px; border: 1.5px solid {'var(--p)' if sel else 'var(--line2)'}; "
            f"box-shadow: {'0 0 0 1px var(--p)' if sel else '0 0 0 0 transparent'}; padding: 0 12px 0 {'8px' if k == '인물' else '14px'};")


def box_dim(k, w):
    return (60, 52) if k == '분기' else (44, 44) if k == '각주' else (w, 48)


# ---------- 정적 노드·캔버스 (구성 시트) ----------
def node_static(n, sel=False, absolute=True):
    k = n['k']
    w, h = box_dim(k, n.get('w', 112))
    pos = (f"left: {n['x'] - w / 2:g}px; top: {n['y'] - h / 2:g}px; " if absolute else "position: relative; ")
    pos += f"width: {w}px; height: {h}px"
    aria = f"{k} {n['ti']}"
    if k == '분기':
        inner = (f'<svg aria-hidden="true" width="60" height="52" viewBox="0 0 60 52" style="display: block"><path class="diap" d="{DIA}" '
                 f'style="stroke: {"var(--p)" if sel else "var(--line2)"}; stroke-width: {"2.4" if sel else "1.5"}"></path></svg>'
                 f'<span class="blab">분기 · {n["ti"]}</span>')
    elif k == '각주':
        inner = f'<span class="fnc" style="border: {"2px" if sel else "1.5px"} dashed {"var(--p)" if sel else "var(--line2)"}">※{n["ti"]}</span>'
    else:
        mono = f'<span class="mono" aria-hidden="true">{n["ti"][0]}</span>' if k == '인물' else ''
        kl = k + (' · ' + n['sub'] if n.get('sub') else '')
        inner = (f'<span class="mbx" style="{shape_css(k, sel)}">{mono}'
                 f'<span class="mtx"><span class="tk">{kl}</span><span class="tt">{n["ti"]}</span></span></span>')
    return f'<button type="button" class="mn" aria-pressed="{"true" if sel else "false"}" aria-label="{aria}" style="{pos}">{inner}</button>'


def canvas_static(nodes, edges, w, h, sel=None):
    by = {n['id']: n for n in nodes}
    solid = dash = ''
    labels = []
    for a, b, l, d in edges:
        A, B = by[a], by[b]
        seg = f"M{A['x']} {A['y']} L{B['x']} {B['y']} "
        if d:
            dash += seg
        else:
            solid += seg
        if l:
            labels.append(f'<span class="lbl" style="left: {(A["x"] + B["x"]) / 2:g}px; top: {(A["y"] + B["y"]) / 2:g}px">{l}</span>')
    svg = (f'<svg aria-hidden="true" width="{w}" height="{h}" style="position: absolute; left: 0; top: 0; overflow: visible">'
           f'<path class="ed" d="{solid or "M0 0"}"></path><path class="ed dash" d="{dash or "M0 0"}"></path></svg>')
    return (f'<div style="position: relative; width: {w}px; height: {h}px">{svg}{"".join(labels)}'
            f'{"".join(node_static(n, n["id"] == sel) for n in nodes)}</div>')


# ---------- 공통 크롬 ----------
def topbar(title, sub="", back=True):
    b = (f'<button type="button" aria-label="뒤로" style="width: 44px; height: 44px; border: 0; background: transparent; color: var(--ink); display: grid; place-items: center">{ic("back")}</button>' if back else "")
    s = f'<div style="font-size: 12px; color: var(--ink2)">{sub}</div>' if sub else ""
    return (f'<header style="flex: none; display: flex; align-items: center; gap: 4px; padding: 6px 8px; height: 56px; box-sizing: border-box; background: var(--bg)">'
            f'{b}<div style="flex: 1; min-width: 0; padding-left: {0 if back else 10}px"><h1 style="margin: 0; font: 700 17px/1.3 {SERIF}; color: var(--ink)">{title}</h1>{s}</div></header>')


ON = "background: var(--pc); color: var(--onPc); font-weight: 600"
OFF = "background: transparent; color: var(--ink2)"


def seg_static(items, on):
    return (f'<div role="group" aria-label="{items[0]}" class="seg">' +
            "".join(f'<button type="button" class="segb" aria-pressed="{"true" if i == on else "false"}" style="{ON if i == on else OFF}">{lab}</button>'
                    for i, lab in enumerate(items[1:])) + '</div>')


def subtabs_static(on, toggle=None):
    """지도 종류 탭 (+ 파일 탐색기일 때 보기 전환). toggle: None | 0(목록) | 1(노드) | 'live'(구멍)"""
    tabs = seg_static(["지도 종류", "관계 지도", "파일 탐색기"], on)
    vt = ""
    if toggle == 'live':
        vt = (f'<div role="group" aria-label="보기 방식" class="seg">'
              f'<button type="button" aria-pressed="{{{{ listPressed }}}}" onClick="{{{{ showList }}}}" class="segb" style="{{{{ listBtn }}}}">{ic("list", 16)}목록</button>'
              f'<button type="button" aria-pressed="{{{{ nodePressed }}}}" onClick="{{{{ showNode }}}}" class="segb" style="{{{{ nodeBtn }}}}">{ic("nodes", 16)}노드</button></div>')
    elif toggle is not None:
        vt = seg_static(["보기 방식", f'{ic("list", 16)}목록', f'{ic("nodes", 16)}노드'], toggle)
    return (f'<div style="flex: none; height: 52px; box-sizing: border-box; display: flex; align-items: center; gap: 6px; padding: 0 12px 10px; border-bottom: 1px solid var(--line); background: var(--bg)">'
            f'{tabs}<span style="flex: 1"></span>{vt}</div>')




def ftb(live=True, absolute=True):
    fn = 'onClick="{{ addFn }}" ' if live else ''
    br = 'onClick="{{ addBr }}" ' if live else ''
    pos = "position: absolute; left: 50%; bottom: 14px; transform: translateX(-50%); z-index: 3; " if absolute else "align-self: flex-start; "
    return (f'<div role="toolbar" aria-label="지도 도구" style="{pos}display: flex; gap: 2px; padding: 4px; border-radius: 999px; background: var(--surf); border: 1px solid var(--line2)">'
            f'<button type="button" {fn}aria-label="각주 노드 추가" title="각주" class="tbb">{ic("fnote")}</button>'
            f'<button type="button" {br}aria-label="분기점 추가" title="분기점" class="tbb">{ic("branch")}</button>'
            f'<button type="button" aria-label="관계선 잇기" title="관계선" class="tbb">{ic("link")}</button>'
            f'<span aria-hidden="true" style="width: 1px; margin: 8px 2px; background: var(--line)"></span>'
            f'<button type="button" aria-label="페이지 노드 추가" title="노드 추가" class="tbb">{ic("plus")}</button></div>')


def dock(cur="map"):
    items = [("editor", "원고", "pen"), ("map", "지도", "map"), ("wiki", "위키", "wiki")]
    out = []
    for k, l, i in items:
        on = k == cur
        out.append(f'<button type="button" class="dk{" dkon" if on else ""}"{" aria-current=\"page\"" if on else ""}><span class="dkp{" dkpon" if on else ""}">{ic(i)}</span>{l}</button>')
    return (f'<nav aria-label="독바" style="flex: none; height: 72px; box-sizing: border-box; display: flex; justify-content: space-around; align-items: flex-start; padding: 8px 8px 0; background: var(--inv); color: var(--onInv)">'
            f'{"".join(out)}</nav>')




def card_static(kind, title, open_btn=True):
    return (f'<div class="card"><span style="flex: 1; min-width: 0"><span class="ck">{kind}</span><span class="ct">{title}</span></span>'
            f'{"<button type=\"button\" class=\"pbtn\">열기</button>" if open_btn else ""}'
            f'<button type="button" aria-label="선택 해제" class="xbtn">{ic("x", 18)}</button></div>')




def tree_row_static(name, d, folder, open_=True, count=0):
    pad = 8 + d * 20
    if folder:
        return (f'<button type="button" aria-expanded="{"true" if open_ else "false"}" class="tr" style="padding-left: {pad}px; font-weight: 600">'
                f'<span class="fold" style="transform: rotate({0 if open_ else -90}deg)">{ic("chev", 16)}</span><span class="ico">{ic("folder", 18)}</span>'
                f'<span style="flex: 1">{name}</span><span style="font-size: 12.5px; font-weight: 400; color: var(--ink2)">{count}</span></button>')
    return (f'<div class="tr" style="padding-left: {pad + 24}px"><span class="ico">{ic("file", 18)}</span><span style="flex: 1">{name}</span></div>')


def fnode_static(name, folder, root=False, w=116):
    return (f'<div class="fnd" style="width: {w}px; border-radius: {10 if folder else 4}px; font-weight: {600 if folder else 400}{"; background: var(--sc); border-color: transparent" if root else ""}">'
            f'<span class="ico">{ic("folder" if folder else "file", 16)}</span><span class="fndt">{name}</span></div>')


def cell(title, roles, inner, span=1, stage_h=None):
    st = f"height: {stage_h}px; " if stage_h else ""
    return f"""<section class="cell" style="grid-column: span {span}">
  <div><h3 class="cellh">{title}</h3><div class="roles">{roles}</div></div>
  <div class="stage" style="{st}">{inner}</div>
</section>"""


def cap(t):
    return f'<div class="cap">{t}</div>'


# ================= 1) 구성 컴포넌트 시트 =================
def sheet():
    W, H = 1280, 1440
    five = [dict(id='a', k='원고', ti='2장 · 잔향', w=112), dict(id='b', k='인물', ti='하늬', w=112),
            dict(id='c', k='용어', ti='유리등', w=112), dict(id='d', k='분기', ti='대답할까?'), dict(id='e', k='각주', ti='1')]
    capt = ['원고 = 각진 사각 (4)', '인물 = 사각 (12) + 프로필 원', '용어·설정 = 알약 (24)', '분기점 = 마름모', '각주 = 점선 원']

    def row(sel):
        items = "".join(
            f'<div style="width: 200px; display: flex; flex-direction: column; align-items: center; gap: 8px; justify-content: flex-end">'
            f'{node_static(n, sel, absolute=False)}{cap(c)}</div>' for n, c in zip(five, capt))
        return (f'<div style="display: flex; align-items: flex-end; gap: 16px; padding-top: 22px"><div style="width: 56px; font-size: 12px; font-weight: 600; color: var(--ink2); padding-bottom: 28px">{"선택" if sel else "기본"}</div>{items}</div>')

    rel = canvas_static([dict(id='h', k='인물', ti='하늬', x=62, y=40, w=112), dict(id='m', k='인물', ti='무진', x=300, y=40, w=112),
                         dict(id='l', k='용어', ti='유리등', x=180, y=128, w=112)],
                        [['h', 'm', '스승', 0], ['h', 'l', '물려받음', 0]], 362, 160)
    br = canvas_static([dict(id='b', k='분기', ti='대답할까?', x=40, y=88), dict(id='x', k='원고', sub='대답함', ti='3장 B · 꺼진 등', x=280, y=34, w=130),
                        dict(id='y', k='원고', sub='대답하지 않음', ti='3장 A · 첫 번째 등', x=272, y=104, w=150),
                        dict(id='f', k='각주', ti='1', x=150, y=150), dict(id='p', k='인물', ti='여울', x=56, y=170, w=104)],
                       [['b', 'x', '', 1], ['b', 'y', '', 1], ['p', 'f', '', 1]], 362, 200)
    tool_caps = "".join(f'<div style="display: flex; align-items: center; gap: 8px; font-size: 12.5px; color: var(--ink)"><span style="color: var(--ink2); display: inline-grid">{ic(i, 16)}</span>{t}</div>'
                        for i, t in (("fnote", "각주 — 선택한 노드 옆에 점선 원으로"), ("branch", "분기점 — 선택한 노드에서 갈래 시작"),
                                     ("link", "관계선 — 두 노드를 잇고 라벨 달기"), ("plus", "노드 추가 — 파일·페이지를 노드로")))
    dock_note = '<div style="font-size: 11px; color: var(--ink2)">띠 위 강조는 inversePrimary, 금색 표식은 띠 위에 두지 않음</div>'
    insp = (f'<div style="background: var(--surf); border: 1px solid var(--line); border-radius: 12px; padding: 14px 16px">'
            f'<div style="font-size: 12px; color: var(--ink2)">인물 노드</div><div style="font: 700 18px/1.3 {SERIF}; margin-top: 2px">하늬</div>'
            f'<div style="font-size: 12px; font-weight: 600; color: var(--ink2); margin: 12px 0 2px">연결 4</div>'
            + "".join(f'<div style="display: flex; align-items: center; gap: 8px; padding: 6px 0; border-top: 1px solid var(--line); font-size: 13.5px"><span style="flex: 1">{a}</span><span class="tag">{b}</span></div>'
                      for a, b in (("무진", "스승"), ("여울", "어머니"), ("유리등", "물려받음"))) + '</div>')
    cells = [
        cell("노드 5종 · 기본 / 선택", "모양으로만 구분 · 면 surface, 테두리 outlineVariant(--line2) · 선택된 노드만 primary 테두리 (0.2초 transition) · 각 노드는 따로 놓인 버튼",
             row(False) + row(True), span=3, stage_h=210),
        cell("관계선 + 라벨 알약", "선 outlineVariant 1.4 · 라벨 = 선 가운데 surface 알약 + outlineVariant 테두리",
             rel, stage_h=200),
        cell("분기 → 결과 원고 · 점선", "분기점 → 결과 원고, 각주 연결은 점선 4·4 · 색은 같고 모양만 다름",
             br, stage_h=200),
        cell("지도 도구 막대", "일반 면 surface + outlineVariant 테두리 · 아이콘 onSurface",
             ftb(live=False, absolute=False) + tool_caps, stage_h=200),
        cell("지도 종류 탭 · 보기 전환", "선택 = primaryContainer 옅은 바탕 · 보기 전환(목록/노드)은 파일 탐색기에서만",
             cap("관계 지도") + f'<div style="margin: 0 -12px">{subtabs_static(0)}</div>' + cap("파일 탐색기 · 목록 보기") +
             f'<div style="margin: 0 -12px">{subtabs_static(1, 0)}</div>', stage_h=200),
        cell("파일 트리 행 · 노드", "폴더 = 굵게 + 접기 화살표(0.2초 회전) + 개수 · 들여쓰기 20 · 노드: 폴더 둥근 10 / 파일 각진 4",
             '<div>' + tree_row_static("위키", 0, True, True, 3) + tree_row_static("인물", 1, True, True, 3) + tree_row_static("하늬", 2, False) +
             tree_row_static("용어", 1, True, False, 2) + '</div>' +
             f'<div style="display: flex; gap: 10px">{fnode_static("유리등 항로.cvl", True, True, 132)}{fnode_static("인물", True, w=100)}{fnode_static("하늬", False, w=88)}</div>',
             stage_h=228),
        cell("선택 노드 카드", "지도 위 일반 면 카드, 0.2초 올라옴(cvUp) · 「열기」 = primary",
             card_static("인물 노드 선택됨", "하늬") + card_static("각주 노드 선택됨", "각주 1 · 여울의 생사는 3장까지 밝히지 않는다.", False), stage_h=228),
        cell("프로젝트 독바 · 반대 색 띠", "inverseSurface 띠 · 현재 = inversePrimary 알약 · 반대 색 면은 장면·독바 두 곳만",
             f'<div style="border-radius: 12px; overflow: hidden">{dock("map")}</div>' + dock_note, stage_h=220),
        cell("검사 패널 (펼친 화면)", "일반 면 · 종류·연결·관계 라벨 · 노드를 바꾸면 내용이 0.2초 교차(cvFade)",
             insp, stage_h=220),
        cell("노드 추가 순간", "새 노드가 선택한 노드 옆에 0.16초 떠오름(cvPop) · 선택이 새 노드로",
             canvas_static([dict(id='y', k='인물', ti='여울', x=70, y=60, w=104), dict(id='n', k='각주', ti='2', x=170, y=130)],
                           [['y', 'n', '', 1]], 362, 160, sel='n') + cap("새 각주는 점선으로 이어지고 곧바로 선택된다"), stage_h=220),
    ]
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; box-sizing: border-box; background: var(--surf); color: var(--ink); font-family: {SANS}; display: flex; flex-direction: column">
{toolstrip("구성 컴포넌트 · 라이트/다크를 바꿔 보기")}
<div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 18px">
  <div><h1 style="margin: 0; font: 700 26px/1.25 {SERIF}">관계 지도 · 파일 탐색기 · 구성 컴포넌트</h1>
  <p style="margin: 6px 0 0; font-size: 13.5px; color: var(--ink2)">노드 종류는 색이 아니라 모양으로 구분한다. 강조색은 선택된 노드 테두리와 버튼에만 쓴다.</p></div>
  <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">
{chr(10).join(cells)}
  </div>
</div>
</div>"""
    write(OUT, "map/Components.dc.html", page("지도 · 구성 컴포넌트", W, H + 48, inline(body, MAP_CSS + SHEET_CSS), "    return { ...base };"))
    return W, H + 48


# ================= 동적 관계 지도 (커버·펼침 공통) =================
NODE_TPL = """<sc-for list="{{ labels }}" as="l" hint-placeholder-count="4"><span class="lbl" style="{{ l.pos }}">{{ l.t }}</span></sc-for>
<sc-for list="{{ nodes }}" as="n" hint-placeholder-count="8">
  <button type="button" class="mn" aria-pressed="{{ n.pressed }}" aria-label="{{ n.aria }}" onClick="{{ n.pick }}" style="{{ n.pos }}">
    <sc-if value="{{ n.isBox }}" hint-placeholder-val="{{ true }}">
      <span class="mbx" style="{{ n.shape }}">
        <sc-if value="{{ n.isChar }}" hint-placeholder-val="{{ false }}"><span class="mono" aria-hidden="true">{{ n.mono }}</span></sc-if>
        <span class="mtx"><span class="tk">{{ n.kindLine }}</span><span class="tt">{{ n.ti }}</span></span>
      </span>
    </sc-if>
    <sc-if value="{{ n.isBranch }}" hint-placeholder-val="{{ false }}">
      <svg aria-hidden="true" width="60" height="52" viewBox="0 0 60 52" style="display: block"><path class="diap" d="%DIA%" style="{{ n.stroke }}"></path></svg>
      <span class="blab">{{ n.branchLine }}</span>
    </sc-if>
    <sc-if value="{{ n.isFn }}" hint-placeholder-val="{{ false }}"><span class="fnc" style="{{ n.ring }}">{{ n.fnLine }}</span></sc-if>
  </button>
</sc-for>""".replace("%DIA%", DIA)


def edges_svg(w, h):
    return (f'<svg aria-hidden="true" width="{w}" height="{h}" style="position: absolute; left: 0; top: 0; overflow: visible">'
            '<path class="ed" d="{{ edgeD }}"></path><path class="ed dash" d="{{ dashD }}"></path></svg>')


MAP_METHODS = """  select(id) {
    const s = this.state; if (s.sel === id) return;
    this.setState({ sel: id, selN: s.selN + 1, popId: null });
  }
  rects(nodes, edges) {
    // 노드·분기 라벨·관계 라벨이 차지하는 칸 (겹침 피하기용)
    const by = (id) => nodes.find(n => n.id === id); const R = [];
    for (const n of nodes) {
      const w = n.k === '분기' ? 60 : n.k === '각주' ? 30 : n.w, h = n.k === '분기' ? 52 : n.k === '각주' ? 30 : 48;
      R.push([n.x - w / 2, n.y - h / 2 - (n.k === '분기' ? 22 : 0), n.x + w / 2, n.y + h / 2]);
      if (n.k === '분기') R.push([n.x - 40, n.y - 48, n.x + 40, n.y - 26]);
    }
    for (const [a, b, l] of edges) { const A = by(a), B = by(b); if (!l || !A || !B) continue;
      const mx = (A.x + B.x) / 2, my = (A.y + B.y) / 2, lw = l.length * 12 + 16; R.push([mx - lw / 2, my - 11, mx + lw / 2, my + 11]); }
    return R;
  }
  addNode(kind) {
    const s = this.state; const B = BOUNDS; const fn = kind === 'fn';
    const base = s.nodes.find(n => n.id === s.sel) || s.nodes.find(n => n.id === 'haneui');
    const id = 'x' + s.nid; const R = this.rects(s.nodes, s.edges);
    // 시안 A의 자리(각주 +70,+60 / 분기 +90,-50)를 먼저, 차 있으면 둘레를 넓혀 가며 빈자리를 찾는다
    const C = [fn ? [70, 60] : [90, -50]];
    for (const r of [80, 110, 140, 175, 210]) for (let i = 0; i < 12; i++) { const t = (fn ? 0.7 : -0.5) + i * Math.PI / 6; C.push([Math.round(Math.cos(t) * r * 1.2), Math.round(Math.sin(t) * r)]); }
    const half = fn ? [22, 22, 22] : [40, 48, 26]; // 좌우(분기는 라벨 폭), 위(라벨 포함), 아래
    const minY = fn ? B.minYf : B.minYb;
    const place = ([dx, dy]) => [Math.max(B.minX + half[0], Math.min(B.maxX - half[0], base.x + dx)), Math.max(minY, Math.min(B.maxY + 22 - half[2], base.y + dy))];
    const cover = ([x, y]) => R.reduce((a, r) => a + Math.max(0, Math.min(x + half[0] + 6, r[2]) - Math.max(x - half[0] - 6, r[0])) * Math.max(0, Math.min(y + half[2] + 6, r[3]) - Math.max(y - half[1] - 6, r[1])), 0);
    // 빈자리가 없으면 가장 덜 겹치는 자리
    const pts = C.map(place); const [x, y] = pts.find(p => cover(p) === 0) || pts.reduce((m, p) => cover(p) < cover(m) ? p : m);
    let node, edge;
    if (fn) {
      const c = s.nodes.filter(n => n.k === '각주').length + 1;
      node = { id, k: '각주', ti: String(c), x, y, w: 44, note: '새 각주 — 눌러서 내용을 적습니다.' };
      edge = [base.id, id, '', 1];
    } else {
      node = { id, k: '분기', ti: '새 분기', x, y, w: 60 };
      edge = [base.id, id, '', 0];
    }
    this.setState({ nodes: [...s.nodes, node], edges: [...s.edges, edge], sel: id, selN: s.selN + 1, popId: id, nid: s.nid + 1 });
    clearTimeout(this.pt); this.pt = setTimeout(() => this.setState({ popId: null }), 260);
  }"""

MAP_LOGIC = """    const s = this.state;
    const by = (id) => s.nodes.find(n => n.id === id);
    const RAD = { '원고': 4, '인물': 12, '용어': 24, '설정': 24 };
    let edgeD = '', dashD = ''; const labels = [];
    for (const [a, b, l, dd] of s.edges) {
      const A = by(a), B = by(b); if (!A || !B) continue;
      const seg = 'M' + A.x + ' ' + A.y + ' L' + B.x + ' ' + B.y + ' ';
      if (dd) dashD += seg; else edgeD += seg;
      if (l) labels.push({ t: l, pos: 'left: ' + (A.x + B.x) / 2 + 'px; top: ' + (A.y + B.y) / 2 + 'px' });
    }
    const nodes = s.nodes.map(n => {
      const sel = s.sel === n.id;
      const w = n.k === '분기' ? 60 : n.k === '각주' ? 44 : n.w, h = n.k === '분기' ? 52 : n.k === '각주' ? 44 : 48;
      const isBox = !!RAD[n.k];
      return { ...n, isBox, isChar: n.k === '인물', isBranch: n.k === '분기', isFn: n.k === '각주',
        pressed: String(sel), aria: n.k + ' ' + n.ti + (sel ? ' (선택됨)' : ''),
        pos: 'left: ' + (n.x - w / 2) + 'px; top: ' + (n.y - h / 2) + 'px; width: ' + w + 'px; height: ' + h + 'px;' + (s.popId === n.id ? ' animation: cvPop .16s ease-out;' : ''),
        shape: isBox ? 'border-radius: ' + RAD[n.k] + 'px; border: 1.5px solid ' + (sel ? 'var(--p)' : 'var(--line2)') + '; box-shadow: ' + (sel ? '0 0 0 1px var(--p)' : '0 0 0 0 transparent') + '; padding: 0 12px 0 ' + (n.k === '인물' ? '8px' : '14px') + ';' : '',
        stroke: 'stroke: ' + (sel ? 'var(--p)' : 'var(--line2)') + '; stroke-width: ' + (sel ? '2.4' : '1.5') + ';',
        ring: 'border: ' + (sel ? '2px' : '1.5px') + ' dashed ' + (sel ? 'var(--p)' : 'var(--line2)') + ';',
        kindLine: n.k + (n.sub ? ' · ' + n.sub : ''), mono: n.ti.slice(0, 1),
        branchLine: '분기 · ' + n.ti, fnLine: '※' + n.ti,
        pick: () => this.select(n.id) };
    });
    const cur = by(s.sel);
    const SM = %SM%;
    const desc = !cur ? '' : cur.note || SM[cur.id] || (cur.k === '분기' ? (cur.id === 'b1' ? '2장의 선택: 잔향에 대답하는가. 두 갈래가 3장 A와 B로 이어진다.' : '새 분기점. 갈래가 될 원고를 이어 붙입니다.') : cur.k === '원고' ? '원고 노드. 열면 채팅형 에디터로 이동합니다.' : '');
    const rels = !cur ? [] : s.edges.filter(e => e[0] === cur.id || e[1] === cur.id).map((e, i) => {
      const o = by(e[0] === cur.id ? e[1] : e[0]); if (!o) return null;
      return { key: String(i), name: o.k === '각주' ? '각주 ' + o.ti : o.k === '분기' ? '분기 · ' + o.ti : o.ti, tag: e[2] || o.sub || '연결' };
    }).filter(Boolean);
    const openable = !!cur && (!!SM[cur.id] || cur.k === '원고');
    const odd = s.selN % 2 === 1;
    return { ...base, nodes, labels, edgeD: edgeD || 'M0 0', dashD: dashD || 'M0 0',
      hasSel: !!cur, selA: !!cur && odd, selB: !!cur && !odd,
      selKind: cur ? cur.k + ' 노드' : '', selKindLine: cur ? cur.k + ' 노드 선택됨' : '',
      selTitle: !cur ? '' : cur.k === '각주' ? '각주 ' + cur.ti : cur.k === '분기' ? '분기 · ' + cur.ti : cur.ti,
      selCardTitle: !cur ? '' : cur.k === '각주' ? '각주 ' + cur.ti + ' · ' + cur.note : cur.ti,
      selDesc: desc, rels, relCount: '연결 ' + rels.length, hasRels: rels.length > 0,
      canOpen: openable, openLabel: cur && cur.k === '원고' ? '원고 열기' : '페이지 열기',
      clearSel: () => this.setState({ sel: null, popId: null }),
      addFn: () => this.addNode('fn'), addBr: () => this.addNode('br') };"""


def map_logic(bounds):
    return MAP_LOGIC.replace("%SM%", json.dumps(SM, ensure_ascii=False)), \
        "  // 새 노드 위치 한계\n" + MAP_METHODS.replace("BOUNDS", json.dumps(bounds))


def map_init(pos, sel):
    return json.dumps({"nodes": nodes_for(pos), "edges": EDGES, "sel": sel, "selN": 1 if sel else 0, "popId": None, "nid": 1},
                      ensure_ascii=False)


# ================= 2) 커버 · 관계 지도 =================
def cover_map():
    W, H = 380, 820
    CH_ = H - 56 - 52 - 72  # 지도 캔버스 높이 640
    card = """<sc-if value="{{ %S% }}" hint-placeholder-val="{{ false }}">
      <div role="status" class="card" style="position: absolute; left: 12px; right: 12px; top: 10px; z-index: 4; animation: cvUp .2s ease-out">
        <span style="flex: 1; min-width: 0"><span class="ck">{{ selKindLine }}</span><span class="ct">{{ selCardTitle }}</span></span>
        <sc-if value="{{ canOpen }}" hint-placeholder-val="{{ true }}"><button type="button" class="pbtn">열기</button></sc-if>
        <button type="button" aria-label="선택 해제" onClick="{{ clearSel }}" class="xbtn">%X%</button>
      </div>
    </sc-if>""".replace("%X%", ic("x", 18))
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("노드를 눌러 선택 · 각주·분기점 버튼으로 노드 추가")}
<div style="height: {H}px; display: flex; flex-direction: column; overflow: hidden">
  {topbar("관계 지도", "유리등 항로")}
  {subtabs_static(0)}
  <main role="group" aria-label="관계 지도" style="height: {CH_}px; position: relative; overflow: hidden; background: var(--bg)">
    {card.replace("%S%", "selA")}
    {card.replace("%S%", "selB")}
    <div style="position: absolute; inset: 0">
      {edges_svg(W, CH_)}
      {NODE_TPL}
    </div>
    {ftb()}
  </main>
  {dock("map")}
</div>
</div>"""
    logic, methods = map_logic({"minX": 4, "maxX": 376, "minYf": 96, "minYb": 124, "maxY": 548})
    write(OUT, "map/CoverMap.dc.html", page("지도 · 커버 · 관계 지도", W, H + 48, inline(body, MAP_CSS), logic, state_init=map_init(COVER_POS, None), methods=methods))
    return W, H + 48


# ================= 3) 커버 · 파일 탐색기 =================
def cover_files():
    W, H = 380, 820
    CH_ = H - 56 - 52 - 72
    list_tpl = f"""<sc-if value="{{{{ isList }}}}" hint-placeholder-val="{{{{ true }}}}">
    <div role="tree" aria-label="파일 목록" style="height: 100%; overflow-y: auto; box-sizing: border-box; padding: 6px 12px 20px; animation: cvFade .2s ease-out">
      <sc-for list="{{{{ rows }}}}" as="r" hint-placeholder-count="10">
        <sc-if value="{{{{ r.f }}}}" hint-placeholder-val="{{{{ true }}}}">
          <button type="button" role="treeitem" aria-expanded="{{{{ r.expanded }}}}" onClick="{{{{ r.toggle }}}}" class="tr" style="font-weight: 600; {{{{ r.pad }}}}">
            <span class="fold" style="{{{{ r.chev }}}}">{ic("chev", 16)}</span><span class="ico">{ic("folder", 18)}</span>
            <span style="flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{{{ r.n }}}}</span><span style="font-size: 12.5px; font-weight: 400; color: var(--ink2)">{{{{ r.count }}}}</span>
          </button>
        </sc-if>
        <sc-if value="{{{{ r.isFile }}}}" hint-placeholder-val="{{{{ false }}}}">
          <div role="treeitem" class="tr" style="{{{{ r.pad }}}}"><span class="ico">{ic("file", 18)}</span><span style="flex: 1">{{{{ r.n }}}}</span></div>
        </sc-if>
      </sc-for>
    </div>
  </sc-if>"""
    node_tpl = f"""<sc-if value="{{{{ isNode }}}}" hint-placeholder-val="{{{{ false }}}}">
    <div role="group" aria-label="파일 탐색기 노드 보기" style="height: 100%; overflow: auto; animation: cvFade .2s ease-out">
      <div style="position: relative; {{{{ treeSize }}}}">
        <svg aria-hidden="true" style="position: absolute; left: 0; top: 0; overflow: visible; {{{{ treeSize }}}}"><path d="{{{{ treeD }}}}" style="fill: none; stroke: var(--line2); stroke-width: 1.4"></path></svg>
        <sc-for list="{{{{ tnodes }}}}" as="t" hint-placeholder-count="10">
          <div class="fnd" style="position: absolute; {{{{ t.style }}}}">
            <sc-if value="{{{{ t.f }}}}" hint-placeholder-val="{{{{ true }}}}"><span class="ico">{ic("folder", 16)}</span></sc-if>
            <sc-if value="{{{{ t.isFile }}}}" hint-placeholder-val="{{{{ false }}}}"><span class="ico">{ic("file", 16)}</span></sc-if>
            <span class="fndt">{{{{ t.n }}}}</span>
          </div>
        </sc-for>
      </div>
    </div>
  </sc-if>"""
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("목록 ↔ 노드 보기 전환 · 폴더를 눌러 접고 펴기")}
<div style="height: {H}px; display: flex; flex-direction: column; overflow: hidden">
  {topbar("파일 탐색기", "유리등 항로.cvl")}
  {subtabs_static(1, 'live')}
  <main style="height: {CH_}px; position: relative; overflow: hidden; background: var(--bg)">
  {list_tpl}
  {node_tpl}
  </main>
  {dock("map")}
</div>
</div>"""
    logic = """    const s = this.state;
    const FILES = """ + json.dumps(FILES, ensure_ascii=False) + """;
    const rows = [], tn = [], links = []; let leaf = 0;
    const toggle = (key) => () => this.setState({ closed: s.closed.includes(key) ? s.closed.filter(k => k !== key) : [...s.closed, key] });
    (function walk(n, d, key, pid) {
      const f = !!n.c; const open = f && !s.closed.includes(key);
      rows.push({ key, n: n.n, f, isFile: !f, count: f ? String(n.c.length) : '', expanded: String(open),
        pad: 'padding-left: ' + (8 + d * 20 + (f ? 0 : 24)) + 'px;', chev: 'transform: rotate(' + (open ? 0 : -90) + 'deg);', toggle: toggle(key) });
      const o = { key, n: n.n, d, f, isFile: !f }; tn.push(o); if (pid) links.push([pid, o]);
      if (open) { const ys = n.c.map((c, i) => walk(c, d + 1, key + '/' + i, o)); o.y = (ys[0] + ys[ys.length - 1]) / 2; }
      else { o.y = 24 + leaf * 46; leaf++; }
      return o.y;
    })(FILES, 0, 'r', null);
    const X = [74, 222, 370, 518], NW = (o) => o.d === 0 ? 132 : 116;
    let treeD = '';
    for (const [A, B] of links) {
      const x1 = X[A.d] + NW(A) / 2, x2 = X[B.d] - NW(B) / 2;
      treeD += 'M' + x1 + ' ' + A.y + ' C ' + (x1 + 18) + ' ' + A.y + ', ' + (x2 - 18) + ' ' + B.y + ', ' + x2 + ' ' + B.y + ' ';
    }
    const tnodes = tn.map(o => ({ ...o, style: 'left: ' + (X[o.d] - NW(o) / 2) + 'px; top: ' + (o.y - 17) + 'px; width: ' + NW(o) + 'px; border-radius: ' + (o.f ? 10 : 4) + 'px; '
      + (o.d === 0 ? 'background: var(--sc); border-color: transparent; ' : '') + 'font-weight: ' + (o.f ? 600 : 400) + ';' }));
    const isList = s.view === 'list';
    const btn = (on) => on ? '""" + ON + """;' : '""" + OFF + """;';
    return { ...base, rows, tnodes, treeD: treeD || 'M0 0', treeSize: 'width: ' + (X[3] + 74) + 'px; height: ' + (leaf * 46 + 24) + 'px;',
      isList, isNode: !isList, listPressed: String(isList), nodePressed: String(!isList), listBtn: btn(isList), nodeBtn: btn(!isList),
      showList: () => this.setState({ view: 'list' }), showNode: () => this.setState({ view: 'node' }) };"""
    write(OUT, "map/CoverFiles.dc.html", page("지도 · 커버 · 파일 탐색기", W, H + 48, inline(body, MAP_CSS), logic,
                                              state_init=json.dumps({"view": "list", "closed": ["r/2", "r/3"]}, ensure_ascii=False)))
    return W, H + 48


# ================= 4) 펼친 화면 · 관계 지도 + 검사 패널 =================
def expanded():
    W, H = 880, 800
    MW, IW = 610, 270
    CH_ = H - 56 - 52
    insp = """<sc-if value="{{ %S% }}" hint-placeholder-val="{{ %V% }}">
      <div style="padding: 18px 18px 24px; animation: cvFade .2s ease-out">
        <div style="font-size: 12.5px; color: var(--ink2)">{{ selKind }}</div>
        <h2 style="margin: 2px 0 0; font: 700 20px/1.3 %SERIF%; color: var(--ink)">{{ selTitle }}</h2>
        <p style="margin: 10px 0 14px; font-size: 14px; line-height: 1.65; color: var(--ink)">{{ selDesc }}</p>
        <div style="display: flex; gap: 8px; flex-wrap: wrap">
          <sc-if value="{{ canOpen }}" hint-placeholder-val="{{ true }}"><button type="button" class="pbtn">{{ openLabel }}</button></sc-if>
          <button type="button" onClick="{{ addFn }}" class="gbtn">%FN%각주</button>
        </div>
        <sc-if value="{{ hasRels }}" hint-placeholder-val="{{ true }}">
          <h3 style="margin: 22px 0 4px; font-size: 12.5px; font-weight: 600; color: var(--ink2)">{{ relCount }}</h3>
          <sc-for list="{{ rels }}" as="r" hint-placeholder-count="3">
            <div style="display: flex; align-items: center; gap: 10px; min-height: 42px; border-top: 1px solid var(--line); font-size: 14px">
              <span style="flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{ r.name }}</span><span class="tag">{{ r.tag }}</span>
            </div>
          </sc-for>
        </sc-if>
      </div>
    </sc-if>""".replace("%SERIF%", SERIF).replace("%FN%", ic("fnote", 16))
    empty = """<sc-if value="{{ noSel }}" hint-placeholder-val="{{ false }}"><p style="margin: 0; padding: 18px; font-size: 13.5px; color: var(--ink2); animation: cvFade .2s ease-out">노드를 누르면 종류와 연결이 여기에 보입니다.</p></sc-if>"""
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("펼친 화면 (Expanded 880×800) · 노드를 누르면 오른쪽 검사 패널이 바뀜 · 각주·분기점 버튼으로 노드 추가")}
<div style="height: {H}px; display: flex; min-height: 0">
  <div style="width: {MW}px; flex: none; display: flex; flex-direction: column">
    {topbar("관계 지도", "{{ subLine }}")}
    {subtabs_static(0)}
    <main role="group" aria-label="관계 지도" style="height: {CH_}px; position: relative; overflow: hidden; background: var(--bg)">
      <div style="position: absolute; inset: 0">
        {edges_svg(MW, CH_)}
        {NODE_TPL}
      </div>
      {ftb()}
    </main>
  </div>
  <aside aria-label="검사 패널" style="width: {IW}px; flex: none; border-left: 1px solid var(--line); background: var(--surf); overflow-y: auto">
    {insp.replace("%S%", "selA").replace("%V%", "true")}
    {insp.replace("%S%", "selB").replace("%V%", "false")}
    {empty}
  </aside>
</div>
</div>"""
    logic, methods = map_logic({"minX": 4, "maxX": 606, "minYf": 30, "minYb": 60, "maxY": 598})
    logic = logic.replace("return { ...base, nodes,", "return { ...base, subLine: '유리등 항로 · 노드 ' + s.nodes.length, noSel: !cur, nodes,")
    write(OUT, "map/Expanded.dc.html", page("지도 · 펼친 화면", W, H + 48, inline(body, MAP_CSS), logic, state_init=map_init(EXP_POS, 'haneui'), methods=methods))
    return W, H + 48


if __name__ == "__main__":
    print(json.dumps({"Components": sheet(), "CoverMap": cover_map(), "CoverFiles": cover_files(), "Expanded": expanded()}))
