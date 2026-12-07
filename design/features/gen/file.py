"""5. 독자적인 파일 구조 (.cvl 컨테이너) 페이지: 구성 컴포넌트 + 세부 화면 3개.
근거: docs/03-file-format.md 만. 내보내기·동기화·공유는 범위 밖이라 그리지 않는다."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import *

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
IC['img'] = '<rect x="4" y="5" width="16" height="14" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="M5 18l5-5 3 3 2-2 4 4"/>'
J = lambda o: json.dumps(o, ensure_ascii=False)


def T(s):
    """마크업 안의 [[ x ]] 를 템플릿 구멍 {{ x }} 로."""
    return s.replace('[[', '{{').replace(']]', '}}')


APP_FV = 1
MIME = 'application/vnd.civilight.project+zip'

# ---------------- 예시 데이터: 「유리등 항로.cvl」 내부 (문서 2절 계층 그대로) ----------------
SHAPE = {'char': ('인물', 'character'), 'term': ('용어', 'term'), 'set': ('설정', 'setting')}
PAGES = {  # 폴더 → [(id, 제목, 모양, 한 줄, 요약, 태그, (인포박스, 섹션, 관계), 크기)]
    'characters': [
        ('haneui', '하늬', 'char', '안개를 듣는 아이', '등대선 「여름별」의 견습 항해사. 안개해의 잔향을 유난히 또렷하게 듣는다.', ['주인공', '여름별'], (5, 4, 3), '2.4 KB'),
        ('mujin', '무진', 'char', '꺼진 등을 기억하는 사람', '「여름별」의 늙은 선장이자 등지기. 등불조합을 떠난 이유를 말하지 않는다.', ['조력자', '등불조합'], (4, 2, 2), '1.3 KB'),
        ('yeoul', '여울', 'char', '안개 속의 목소리', '하늬의 어머니. 7년 전 안개해에서 실종되었다. 그 목소리가 잔향으로 들려온다.', ['수수께끼'], (3, 1, 2), '0.9 KB')],
    'terms': [
        ('lamp', '유리등', 'term', '기억을 태우는 등', '안개해에서 길을 비추는 등. 등지기의 기억을 연료로 태운다고 전해진다.', ['도구', '핵심 설정'], (3, 2, 2), '1.0 KB'),
        ('echo', '잔향', 'term', '대답하면 안 되는 목소리', '안개가 사람의 목소리를 흉내 내는 현상. 대답한 사람은 안개 쪽으로 걸어간다.', ['현상'], (2, 1, 1), '0.6 KB')],
    'settings': [
        ('fogsea', '안개해', 'set', '지도가 통하지 않는 바다', '항상 안개에 덮인 북쪽 바다. 나침반이 돌고, 유리등만이 방향을 알려 준다.', ['장소'], (3, 1, 2), '0.7 KB'),
        ('guild', '등불조합', 'set', '등을 지키는 사람들', '유리등을 만들고 등지기를 기르는 조합. 북항에서 가장 오래된 단체다.', ['단체'], (3, 1, 2), '0.6 KB')],
}
PAGE_DIR_H = {'characters': '인물', 'terms': '용어', 'settings': '설정'}
SCN = [('ch1', '1장 · 출항 전야', 36, '0.4 KB', '6.8 KB'), ('ch2', '2장 · 잔향', 42, '0.5 KB', '7.9 KB'), ('ch3', '3장 · 첫 번째 등', 9, '0.3 KB', '1.7 KB')]


def F(n, h, k, z, s, icon='file', pv=None):
    return dict(n=n, h=h, k=k, z=z, s=s, ic=icon, pv=pv or {})


def D(n, h, c):
    return dict(n=n, h=h, k='폴더', z='—', s='', ic='folder', c=c)


def rows(*pairs):
    return [dict(l=a, v=b) for a, b in pairs]


def page_entry(pid, ti, sh, ep, sm, tg, cnt, size):
    code = "\n".join([
        '{',
        f'  "id": "{pid}",',
        *([f'  "kind": "character",'] if sh == 'char' else []),
        f'  "title": "{ti}",',
        f'  "card": {{ "subtitle": "{ep}", "tags": [{", ".join(J(t) for t in tg)}] }},',
        f'  "infobox": [ … {cnt[0]}개 ],',
        f'  "sections": [ … {cnt[1]}개 ],',
        f'  "relations": [ … {cnt[2]}개 ]',
        '}'])
    return F(f'{pid}.json', ti, f'위키 페이지 · {SHAPE[sh][0]}', 'DEFLATE', size,
             pv=dict(t='card', shape=sh, kl=SHAPE[sh][0], ti=ti, ep=ep, sm=sm, tg=tg, code=code))


B2 = "\n".join([
    '{"id":"b_01","type":"scene","text":"밤. 등대선 「여름별」의 갑판. …"}',
    '{"id":"b_02","type":"dialogue","speaker":"haneui","text":"선장님, 방금… 누가 제 이름을 불렀어요."}',
    '{"id":"b_03","type":"dialogue","speaker":"mujin","text":"안개해에선 대답하지 마라. …"}',
    '{"id":"b_04","type":"direction","text":"무진은 하늬 쪽을 보지 않는다. …"}'])
SIDE = "\n".join(['{', '  "nodes": {', '    "b1": { "role": "branch" },', '    "f1": { "role": "footnote" },',
                  '    "haneui": { "role": "page", "pageId": "haneui" }', '  }', '}'])


def scenario_dir(sid, ti, n, s1, s2):
    sj = rows(('제목', ti), ('등장 화자', '하늬 · 무진 · 여울'), ('블록 순서 (order)', f'{n}개')) if sid == 'ch2' else rows(('제목', ti), ('블록 순서 (order)', f'{n}개'))
    bj = (dict(t='code', code=B2, note='한 줄 = 블록 하나. 순서는 scenario.json의 order가 정합니다.') if sid == 'ch2'
          else dict(t='rows', rows=rows(('블록', f'{n}개'), ('형식', '한 줄 = 블록 하나')), note='순서는 scenario.json의 order가 정합니다.'))
    return D(sid, ti, [F('scenario.json', '', '시나리오 정보', 'DEFLATE', s1, pv=dict(t='rows', rows=sj, note='블록을 옮겨도 이 파일의 order만 다시 씁니다.')),
                       F('blocks.jsonl', f'블록 {n}개', '시나리오 블록', 'DEFLATE', s2, pv=bj)])


TREE = [
    F('mimetype', '', '형식 표시', 'STORED', '37 B', pv=dict(t='text', code=MIME, note='첫 엔트리 · 무압축 · 줄바꿈 없음. 파일 앞부분만 읽어도 형식을 알 수 있습니다.')),
    F('manifest.json', '', '매니페스트', 'DEFLATE', '3.1 KB', pv=dict(t='rows', rows=rows(('formatVersion', '1'), ('project', '유리등 항로'), ('entries', '23개 · 경로 · 종류 · 해시')),
                                                                 note='이 앱은 형식 1까지 고칠 수 있습니다. 더 높은 형식은 읽기 전용으로 엽니다.')),
    F('project.json', '유리등 항로', '프로젝트 정보', 'DEFLATE', '0.6 KB', pv=dict(t='rows', rows=rows(('제목', '유리등 항로'), ('설명', '안개 바다를 건너는 등대선 이야기'), ('기본 테마', 'lilac-raven'), ('수정', '어제 23:40')), note='')),
    D('pages', '위키', [D(d, PAGE_DIR_H[d], [page_entry(*p) for p in PAGES[d]]) for d in ('characters', 'terms', 'settings')]),
    D('scenarios', '원고', [scenario_dir(*x) for x in SCN]),
    D('maps', '지도', [
        F('relations.canvas', '관계 지도', '지도 · JSON Canvas 1.0', 'DEFLATE', '2.2 KB',
          pv=dict(t='rows', rows=rows(('형식', 'JSON Canvas 1.0'), ('nodes', '12개'), ('edges', '11개 · 관계 라벨은 label')), note='다른 JSON Canvas 도구에서 열어도 기본 구조가 보입니다.')),
        F('relations.cvl.json', '사이드카', '지도 사이드카', 'DEFLATE', '0.5 KB', pv=dict(t='code', code=SIDE, note='Civilight 전용 정보는 .canvas 밖, 이 파일에 노드 id로 묶어 둡니다.'))]),
    F('thumbnail.png', '미리보기', '미리보기 이미지', 'STORED', '18 KB', icon='img', pv=dict(t='img', mono='유', note='256px 이하 미리보기 이미지.')),
    D('media', '자료', [F('3f9a…c1e7.png', '항로도.png', '미디어 · 이미지', 'STORED', '142 KB', icon='img',
                          pv=dict(t='img', mono='', note='경로는 내용의 sha256. 사람이 읽는 이름은 JSON 안에 둡니다.'))]),
    D('plugins', '플러그인', [F('lilac-raven.json', '라일락 레이븐', '플러그인 사본 · 테마', 'DEFLATE', '1.9 KB',
                              pv=dict(t='rows', rows=rows(('종류', '테마 (데이터만)'), ('쓰는 곳', '이 프로젝트의 기본 테마')), note='이 프로젝트가 쓰는 데이터 플러그인의 사본입니다.'))]),
    F('trash/', '보관 2개', '아카이브 · 휴지통', '—', '—', icon='folder',
      pv=dict(t='rows', rows=rows(('항목', '2개'), ('보관한 것', '검은 등 · 2장 · 잔향 (이전 초안)')), note='보관한 항목은 목록에서 빠지지만 지워지지 않습니다.')),
]


def count_leaves(lst):
    return sum(count_leaves(x['c']) if 'c' in x else (2 if x['n'] == 'trash/' else 1) for x in lst)


N_ENTRIES = count_leaves(TREE)  # trash 안 2개 포함
assert N_ENTRIES == 23, N_ENTRIES

LIB = [
    dict(id='p1', name='유리등 항로.cvl', ti='유리등 항로', sm='안개 바다를 건너는 등대선 이야기', size='176 KB', u='어제 23:40', fv=1, n=23,
         comp=[['원고', '3개'], ['위키', '7개'], ['지도', '1개 · 노드 12'], ['자료', '1개']]),
    dict(id='p2', name='겨울 정원의 계약.cvl', ti='겨울 정원의 계약', sm='정원사와 겨울 정령의 1년짜리 계약', size='48 KB', u='12월 2일', fv=1, n=10,
         comp=[['원고', '1개'], ['위키', '4개']]),
    dict(id='p3', name='은빛 기록관.cvl', ti='은빛 기록관', sm='사라진 도시의 마지막 기록관', size='231 KB', u='11월 19일', fv=2, n=19,
         comp=[['위키', '11개'], ['지도', '1개 · 노드 18']]),
]

# ---------------- 공통 조각 ----------------
ROW = "display: flex; align-items: center; gap: 12px; padding: 10px 4px; border-bottom: 1px solid var(--line); text-align: left; width: 100%"
GLYPH = "width: 40px; height: 40px; border-radius: 10px; display: grid; place-items: center; color: var(--ink); background: var(--sc); flex: none"
TAG = "font-size: 12px; color: var(--ink2); border: 1px solid var(--line); border-radius: 6px; padding: 1px 7px; white-space: nowrap"
H2 = "margin: 18px 0 8px; font: 600 13px/1.3 " + SANS + "; color: var(--ink2)"
BTN = "height: 44px; padding: 0 18px; border-radius: 999px; border: 0; font-weight: 600; font-size: 14px; display: inline-flex; align-items: center; gap: 8px; white-space: nowrap"
BTN_P = BTN + "; background: var(--p); color: var(--onP)"
BTN_T = BTN + "; background: var(--pc); color: var(--onPc)"
CARD = "background: var(--surf); border: 1px solid var(--line); border-radius: 16px"
CODE = ("margin: 0; padding: 12px 14px; border-radius: 12px; background: var(--sc); color: var(--ink); font: 400 12px/1.65 " + SANS +
        "; white-space: pre-wrap; word-break: break-all")
TR = "width: 100%; border: 0; display: flex; align-items: center; gap: 8px; min-height: 44px; border-radius: 10px; padding-right: 10px; text-align: left; font-size: 14px"
MONO = {'char': "width: 52px; height: 64px; border-radius: 10px", 'term': "width: 56px; height: 56px; border-radius: 999px",
        'set': "width: 52px; height: 64px; border-radius: 4px"}
MONO_BASE = "flex: none; display: grid; place-items: center; font: 600 22px/1 " + SERIF + "; color: var(--ink); background: var(--sc)"


def topbar(title, sub="", back=None, acts=""):
    b = ""
    if back is not None:
        oc = f' onClick="{back}"' if back else ""
        b = f'<button type="button" aria-label="뒤로"{oc} style="width: 44px; height: 44px; border: 0; background: transparent; color: var(--ink); display: grid; place-items: center">{ic("back")}</button>'
    s = f'<div style="font-size: 12px; color: var(--ink2); font-weight: 400; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{sub}</div>' if sub else ""
    return (f'<header style="display: flex; align-items: center; gap: 4px; padding: 6px 8px; min-height: 56px; box-sizing: border-box; border-bottom: 1px solid var(--line); background: var(--bg); flex: none">'
            f'{b}<div style="flex: 1; min-width: 0; padding-left: {0 if back is not None else 10}px"><h1 style="margin: 0; font: 700 17px/1.3 {SERIF}; color: var(--ink); white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{title}</h1>{s}</div>{acts}</header>')


def dock(items, cur=None):
    """독바 = 반대 색 띠 (커버 하단 내비게이션). 선택은 inversePrimary."""
    out = []
    for k, l, i in items:
        on = k == cur
        pill = "background: var(--invP); color: var(--onInvP)" if on else "color: var(--onInv2)"
        out.append(f'<button type="button"{" aria-current=\"page\"" if on else ""} style="border: 0; background: transparent; display: flex; flex-direction: column; align-items: center; gap: 3px; min-width: 64px; padding-top: 4px; font-size: 12px; color: {"var(--onInv)" if on else "var(--onInv2)"}; font-weight: {600 if on else 400}">'
                   f'<span style="width: 56px; height: 30px; border-radius: 999px; display: grid; place-items: center; {pill}">{ic(i)}</span>{l}</button>')
    return f'<nav aria-label="독바" style="flex: none; display: flex; justify-content: space-around; padding: 6px 8px 14px; background: var(--inv)">{"".join(out)}</nav>'


SHELF = [('home', '홈', 'home'), ('library', '라이브러리', 'lib'), ('archive', '아카이브', 'arch'), ('theme', '설정', 'set')]
PROJ = [('editor', '원고', 'pen'), ('map', '지도', 'map'), ('wiki', '위키', 'wiki')]


def cell(title, roles, inner, span=1):
    return f"""<section style="grid-column: span {span}; background: var(--bg); border: 1px solid var(--line); border-radius: 16px; padding: 16px; display: flex; flex-direction: column; gap: 12px">
  <div><h3 style="margin: 0; font: 700 14px/1.3 {SANS}; color: var(--ink)">{title}</h3><div style="font-size: 11.5px; color: var(--ink2); margin-top: 3px; line-height: 1.45">{roles}</div></div>
  {inner}
</section>"""


def cap(t):
    return f'<div style="font-size: 11.5px; color: var(--ink2); line-height: 1.5">{t}</div>'


def file_row(p, bg=""):
    lock = f'{ic("lock", 12, 2)} ' if p['fv'] > APP_FV else ""
    return (f'<div style="{ROW}; {bg}"><span style="{GLYPH}">{ic("zip", 20)}</span>'
            f'<span style="flex: 1; min-width: 0"><span style="display: block; font-weight: 600; font-size: 14.5px; color: var(--ink)">{p["name"]}</span>'
            f'<span style="display: block; font-size: 12.5px; color: var(--ink2)">{p["size"]} · {p["u"]}</span></span>'
            f'<span style="{TAG}; display: inline-flex; align-items: center; gap: 3px">{lock}형식 {p["fv"]}</span></div>')


def step_static(label, detail, st):
    icon = {"done": f'<span style="width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center; background: var(--p); color: var(--onP); flex: none">{ic("check", 14, 2.6)}</span>',
            "act": '<span style="width: 24px; height: 24px; border-radius: 50%; box-sizing: border-box; border: 2px solid var(--p); flex: none"></span>',
            "wait": '<span style="width: 24px; height: 24px; border-radius: 50%; box-sizing: border-box; border: 1.5px solid var(--line2); flex: none"></span>'}[st]
    return (f'<div style="display: flex; gap: 12px; align-items: flex-start">{icon}<div style="min-width: 0"><div style="font-size: 14px; font-weight: 600; color: {"var(--ink2)" if st == "wait" else "var(--ink)"}">{label}</div>'
            f'<div style="font-size: 12px; color: var(--ink2); word-break: break-all">{detail}</div></div></div>')


def bar_static(pct):
    return (f'<div style="height: 4px; border-radius: 999px; background: var(--sc2); overflow: hidden"><div style="height: 100%; width: {pct}%; background: var(--p); border-radius: 999px"></div></div>')


def banner(fv):
    return (f'<div role="status" style="display: flex; gap: 10px; align-items: flex-start; padding: 12px 14px; border-radius: 12px; background: var(--sc); border: 1px solid var(--line)">'
            f'<span style="color: var(--ink2); flex: none; margin-top: 1px">{ic("lock", 18)}</span>'
            f'<div style="font-size: 13px; line-height: 1.5; color: var(--ink)"><b style="font-weight: 700">읽기 전용</b><br>'
            f'<span style="color: var(--ink2)">이 파일은 형식 {fv}입니다. 이 앱은 형식 {APP_FV}까지 고칠 수 있어요.</span></div></div>')


def tree_row_static(name, human, d, kind, sel=False, open_=True, cnt=""):
    pad = 8 + d * 18
    chev = (f'<span style="display: grid; color: var(--ink2); transform: rotate({0 if open_ else -90}deg)">{ic("chev", 16)}</span>' if kind == "dir"
            else '<span style="width: 16px; flex: none"></span>')
    icn = ic("folder" if kind == "dir" else ("img" if kind == "img" else "file"), 18)
    st = "background: var(--pc); color: var(--onPc)" if sel else "background: transparent; color: var(--ink)"
    return (f'<div style="{TR}; padding-left: {pad}px; {st}">{chev}<span style="display: grid; color: {"var(--onPc)" if sel else "var(--ink2)"}">{icn}</span>'
            f'<span style="font-weight: {600 if kind == "dir" else 400}">{name}</span>'
            f'<span style="font-size: 12px; color: {"var(--onPc)" if sel else "var(--ink2)"}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{human}</span>'
            f'<span style="margin-left: auto; font-size: 12.5px; color: var(--ink2)">{cnt}</span></div>')


def info_static(pairs):
    return "".join(f'<div style="display: flex; gap: 12px; padding: 8px 0; border-bottom: 1px solid var(--line); font-size: 13px"><span style="width: 52px; flex: none; color: var(--ink2)">{a}</span>'
                   f'<span style="color: var(--ink); word-break: break-all">{b}</span></div>' for a, b in pairs)


SAVE_CSS = """@keyframes cvFadeB{from{opacity:0}to{opacity:1}}"""


# ================= 1) 구성 컴포넌트 시트 =================
def sheet():
    W, H = 1280, 1400
    lib_rows = file_row(LIB[0]) + file_row(LIB[1], "background: var(--sc); border-radius: 12px; padding-inline: 10px") + file_row(LIB[2])
    steps = (bar_static(67) + '<div style="display: flex; flex-direction: column; gap: 12px; margin-top: 4px">' +
             step_static('mimetype 확인', MIME, 'done') + step_static('manifest 읽기', 'formatVersion 1 · 엔트리 23개', 'done') +
             step_static('여는 중', '작업본을 푸는 중', 'act') + '</div>' +
             '<div style="display: flex; gap: 14px; font-size: 11.5px; color: var(--ink2); margin-top: 2px">'
             '<span>● 완료 = primary</span><span>○ 진행 = primary 테두리</span><span>○ 대기 = outlineVariant</span></div>')
    tree = (tree_row_static('pages', '위키', 0, 'dir', cnt='3') + tree_row_static('characters', '인물', 1, 'dir', cnt='3') +
            tree_row_static('haneui.json', '하늬', 2, 'file', sel=True) + tree_row_static('mujin.json', '무진', 2, 'file') +
            tree_row_static('terms', '용어', 1, 'dir', open_=False, cnt='2') + tree_row_static('thumbnail.png', '미리보기', 0, 'img'))
    info = (f'<div style="display: flex; align-items: center; gap: 10px"><span style="{GLYPH}; width: 36px; height: 36px">{ic("file", 18)}</span>'
            f'<div><div style="font-weight: 600; font-size: 15px">haneui.json</div><div style="font-size: 12px; color: var(--ink2)">하늬</div></div></div>'
            '<div>' + info_static([('경로', 'pages/characters/haneui.json'), ('종류', '위키 페이지 · 인물'), ('압축', f'<span style="{TAG}">DEFLATE</span>'), ('크기', '2.4 KB')]) + '</div>' +
            '<div style="display: flex; flex-direction: column; gap: 6px">' + "".join(
                f'<div style="display: flex; align-items: center; gap: 8px; font-size: 13px"><span style="flex: 1">{a}</span><span style="{TAG}">{b}</span><span style="width: 52px; text-align: right; color: var(--ink2)">{c}</span></div>'
                for a, b, c in (('mimetype', 'STORED', '37 B'), ('manifest.json', 'DEFLATE', '3.1 KB'), ('thumbnail.png', 'STORED', '18 KB'))) + '</div>' +
            cap('텍스트(JSON·Markdown) = DEFLATE · 이미지·오디오 = STORED. 압축 방식은 색이 아니라 글자 태그로.'))
    save_states = (
        f'<div style="display: flex; align-items: center; gap: 10px; font-size: 13px"><span style="width: 60px; color: var(--ink2)">평소</span><span style="flex: 1; color: var(--ink2)">마지막 저장 어제 23:40</span><span style="{BTN}; height: 40px; padding: 0 14px; background: transparent; color: var(--p); border: 1px solid var(--line2)">저장</span></div>'
        f'<div style="display: flex; align-items: center; gap: 10px; font-size: 13px"><span style="width: 60px; color: var(--ink2)">저장 중</span><span style="width: 14px; height: 14px; border-radius: 50%; border: 1.5px solid var(--line2); box-sizing: border-box"></span><span style="flex: 1">임시 파일에 쓰는 중</span></div>'
        f'<div style="display: flex; align-items: center; gap: 10px; font-size: 13px"><span style="width: 60px; color: var(--ink2)">저장 중</span><span style="width: 14px; height: 14px; border-radius: 50%; border: 1.5px solid var(--line2); box-sizing: border-box"></span><span style="flex: 1">원본과 교체하는 중</span></div>'
        f'<div style="display: flex; align-items: center; gap: 10px; font-size: 13px"><span style="width: 60px; color: var(--ink2)">저장됨</span><span style="color: var(--p); display: grid">{ic("check", 16, 2.4)}</span><span style="flex: 1">저장됨</span></div>'
        + T(f"""<div style="display: flex; align-items: center; gap: 10px; padding: 10px 12px; border-radius: 12px; background: var(--surf); border: 1px solid var(--line)">
  <span role="status" style="flex: 1; display: flex; align-items: center; gap: 8px; font-size: 13px; min-height: 20px">
    <sc-if value="[[ saving ]]" hint-placeholder-val="[[ false ]]"><span style="width: 14px; height: 14px; border-radius: 50%; border: 1.5px solid var(--line2); box-sizing: border-box; flex: none"></span></sc-if>
    <sc-if value="[[ saved ]]" hint-placeholder-val="[[ false ]]"><span style="color: var(--p); display: grid">{ic("check", 16, 2.4)}</span></sc-if>
    <span style="animation: [[ msgAnim ]]">[[ saveMsg ]]</span></span>
  <button type="button" onClick="[[ doSave ]]" aria-disabled="[[ saving ]]" style="{BTN}; height: 40px; padding: 0 14px; background: transparent; color: var(--p); border: 1px solid var(--line2); [[ saveDim ]]">저장</button>
</div>""") + cap('임시 파일에 다 쓴 뒤 원본과 바꿔 끼운다 → 중간에 꺼져도 원본은 그대로. 페이지·시나리오는 항목 하나 = 파일 하나라 고친 것만 다시 쓴다.'))
    order = [('mimetype', 'STORED', True), ('manifest.json', 'DEFLATE', False), ('project.json', 'DEFLATE', False), ('pages/…', 'DEFLATE', False),
             ('scenarios/…', 'DEFLATE', False), ('maps/…', 'DEFLATE', False), ('thumbnail.png', 'STORED', False), ('media/…', 'STORED', False)]
    strip = ('<div style="display: flex; gap: 6px; flex-wrap: wrap; align-items: stretch">' + "".join(
        f'<div style="padding: 8px 10px; border-radius: 4px; border: {"1.5px solid var(--ink)" if first else "1px solid var(--line2)"}; background: var(--surf); min-width: 84px">'
        f'<div style="font-size: 11px; color: var(--ink2)">{i + 1}{" · 첫 엔트리" if first else ""}</div><div style="font-size: 13px; font-weight: 600">{n}</div><div style="font-size: 11px; color: var(--ink2)">{z}</div></div>'
        for i, (n, z, first) in enumerate(order)) + '</div>')
    container = (strip + f'<div style="display: flex; gap: 12px; align-items: center"><span style="font-size: 12px; color: var(--ink2); flex: none">mimetype 내용</span><pre style="{CODE}; flex: 1">{MIME}</pre></div>' +
                 cap('시스템이 넘겨주는 content:// 주소에선 확장자로 거를 수 없다. 독자 MIME · application/zip · application/octet-stream을 함께 받고, 연 뒤 mimetype 엔트리로 판별한다.'))
    btns = (f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="{BTN_P}; align-self: flex-start">{ic("folder", 18)}기기에서 열기</span>{cap("시스템 파일 선택기 · 권한 요청 없이 고른 파일만")}</div>'
            f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="{BTN_T}; align-self: flex-start">{ic("plus", 18)}새 세계관 파일 만들기</span>{cap("저장 위치는 시스템 선택기 · 같은 이름이 있으면 ‘이름(1)’로 만듦")}</div>'
            f'<div style="border-radius: 12px; overflow: hidden; border: 1px solid var(--line)">{dock(SHELF, "library")}</div>')
    cells = [
        cell(".cvl 파일 행", "surface · 아이콘 칸 surfaceContainer · 형식 버전 = outline 태그 · 누름 = surfaceContainer",
             lib_rows + cap('최근 목록 = 한 번 연 파일의 주소를 기억한 것(takePersistableUriPermission). 다시 고르지 않아도 같은 파일에 저장된다.')),
        cell("형식 판별 단계", "진행 막대 primary(너비 0.2초) · 단계는 차례로 cvFade · 모두 일반 면", steps),
        cell("읽기 전용 배너", "surfaceContainer + outline · 자물쇠 onSurfaceVariant · 금색·반대 색 쓰지 않음",
             banner(2) + cap('manifest.formatVersion이 앱(형식 1)보다 높을 때만. 고칠 수는 없고 읽기만 한다.')),
        cell("내부 트리 행", "들여쓰기 18dp/단계 · 폴더 = 굵게 + 개수 · 선택 = primaryContainer · 펼침 화살표 0.2초 회전",
             f'<div>{tree}</div>' + cap('이름은 실제 경로 조각(소문자·영숫자·-·_), 옆의 회색 글자는 JSON 안의 사람이 읽는 이름.')),
        cell("엔트리 정보 행", "라벨 onSurfaceVariant · 값 onSurface · 압축 방식 = outline 태그", info),
        cell("저장 상태", "저장 = primary 글자 버튼 · 진행 = 멈춘 outlineVariant 원 · 저장됨 = primary 작은 체크 · 순간 효과 없음", save_states),
        cell("컨테이너 · 엔트리 순서", "각진 상자 = 엔트리 · 첫 엔트리만 onSurface 테두리 · mimetype 내용은 surfaceContainer 코드 칸",
             container, span=2),
        cell("열기 · 만들기 · 독바", "열기 = primary 채움 · 만들기 = primaryContainer · 독바만 반대 색 띠(inverseSurface), 선택 = inversePrimary", btns),
    ]
    body = f"""<div style="[[ vars ]]; width: {W}px; height: {H + 48}px; box-sizing: border-box; background: var(--surf); color: var(--ink); font-family: {SANS}; display: flex; flex-direction: column">
{toolstrip("구성 컴포넌트 · ‘저장’ 칸의 저장 버튼을 눌러 보기")}
<div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 18px">
  <div><h1 style="margin: 0; font: 700 26px/1.25 {SERIF}">독자적인 파일 구조 · 구성 컴포넌트</h1>
  <p style="margin: 6px 0 0; font-size: 13.5px; color: var(--ink2)">세계관 하나 = .cvl 파일 하나. zip 컨테이너 안에 mimetype → manifest.json → 계층 폴더. 판별·저장 상태는 작게, 강조는 버튼·선택·체크에만.</p></div>
  <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; align-items: start">
{chr(10).join(cells)}
  </div>
</div>
</div>"""
    logic = """    const s = this.state;
    const msg = { idle: '마지막 저장 어제 23:40', write: '임시 파일에 쓰는 중', swap: '원본과 교체하는 중', done: '저장됨' }[s.save];
    return { ...base,
      saveMsg: msg, saving: s.save === 'write' || s.save === 'swap', saved: s.save === 'done',
      msgAnim: s.k ? (s.k % 2 ? 'cvFade' : 'cvFadeB') + ' .2s ease-out' : 'none',
      saveDim: (s.save === 'write' || s.save === 'swap') ? 'opacity: .45;' : '',
      doSave: () => this.runSave()
    };"""
    methods = """  runSave() {
    if (this.state.save === 'write' || this.state.save === 'swap') return;
    clearTimeout(this.t1); clearTimeout(this.t2);
    this.setState({ save: 'write', k: this.state.k + 1 });
    this.t1 = setTimeout(() => this.setState({ save: 'swap', k: this.state.k + 1 }), 700);
    this.t2 = setTimeout(() => this.setState({ save: 'done', k: this.state.k + 1 }), 1150);
  }"""
    write(OUT, "file/Components.dc.html", page("파일 구조 · 구성 컴포넌트", W, H + 48, T(body), logic, extra_css=SAVE_CSS,
                                              state_init="{ save: 'idle', k: 0 }", methods=methods))
    return W, H + 48


# ================= 2) 커버 화면 · 열기 흐름 =================
def cover_open():
    W, H = 380, 820
    rows_tpl = T(f"""<sc-for list="[[ files ]]" as="f" hint-placeholder-count="3">
      <button type="button" onClick="[[ f.open ]]" aria-label="[[ f.aria ]]" style="{ROW}; border-left: 0; border-right: 0; border-top: 0; background: transparent; color: var(--ink); min-height: 64px">
        <span style="{GLYPH}">{ic("zip", 20)}</span>
        <span style="flex: 1; min-width: 0"><span style="display: block; font-weight: 600; font-size: 14.5px">[[ f.name ]]</span><span style="display: block; font-size: 12.5px; color: var(--ink2)">[[ f.meta ]]</span></span>
        <span style="{TAG}; display: inline-flex; align-items: center; gap: 3px"><sc-if value="[[ f.ro ]]" hint-placeholder-val="[[ false ]]">{ic("lock", 12, 2)}</sc-if>[[ f.fvl ]]</span>
      </button>
    </sc-for>""")
    note_tpl = T(f"""<sc-if value="[[ noteOn ]]" hint-placeholder-val="[[ false ]]">
      <div role="status" style="margin-top: 12px; display: flex; gap: 10px; align-items: flex-start; padding: 8px 4px 8px 14px; border-radius: 12px; background: var(--sc); animation: [[ noteAnim ]]">
        <span style="color: var(--ink2); flex: none; margin-top: 1px">{ic("sys", 18)}</span>
        <div style="flex: 1; font-size: 13px; line-height: 1.5"><b style="font-weight: 600">[[ noteT ]]</b><br><span style="color: var(--ink2)">[[ noteD ]]</span></div>
        <button type="button" aria-label="알림 닫기" onClick="[[ closeNote ]]" style="width: 44px; height: 44px; border: 0; background: transparent; color: var(--ink2); display: grid; place-items: center; flex: none">{ic("x", 16)}</button>
      </div>
    </sc-if>""")
    sheet_tpl = T(f"""<sc-if value="[[ sheetOn ]]" hint-placeholder-val="[[ false ]]"><div style="position: absolute; inset: 0">
    <div aria-hidden="true" style="position: absolute; inset: 0; background: var(--scrim); animation: cvFade .2s ease-out"></div>
    <div role="dialog" aria-label="[[ sheetTitle ]]" style="position: absolute; left: 0; right: 0; bottom: 0; background: var(--surf); border-radius: 24px 24px 0 0; padding: 10px 20px 22px; box-shadow: 0 -6px 24px rgba(0,0,0,.12); animation: cvUp .2s ease-out; display: flex; flex-direction: column; gap: 14px">
      <div aria-hidden="true" style="align-self: center; width: 32px; height: 4px; border-radius: 999px; background: var(--line2)"></div>
      <div><div style="font: 700 16px/1.35 {SERIF}">[[ sheetTitle ]]</div><div style="font-size: 12px; color: var(--ink2)">[[ sheetSub ]]</div></div>
      <div role="progressbar" aria-label="여는 중" aria-valuemin="0" aria-valuemax="3" aria-valuenow="[[ step ]]" style="height: 4px; border-radius: 999px; background: var(--sc2); overflow: hidden">
        <div style="height: 100%; background: var(--p); border-radius: 999px; transition: width .2s ease-out; width: [[ barW ]]"></div></div>
      <ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 12px; min-height: 152px">
        <sc-for list="[[ steps ]]" as="st" hint-placeholder-count="3">
          <li style="display: flex; gap: 12px; align-items: flex-start; animation: cvFade .2s ease-out">
            <sc-if value="[[ st.done ]]" hint-placeholder-val="[[ true ]]"><span style="width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center; background: var(--p); color: var(--onP); flex: none">{ic("check", 14, 2.6)}</span></sc-if>
            <sc-if value="[[ st.act ]]" hint-placeholder-val="[[ false ]]"><span style="width: 24px; height: 24px; border-radius: 50%; box-sizing: border-box; border: 2px solid var(--p); flex: none"></span></sc-if>
            <div style="min-width: 0"><div style="font-size: 14px; font-weight: 600">[[ st.label ]]</div><div style="font-size: 12px; color: var(--ink2); word-break: break-all">[[ st.detail ]]</div></div>
          </li>
        </sc-for>
      </ol>
      <button type="button" onClick="[[ cancel ]]" style="{BTN}; align-self: flex-end; height: 44px; background: transparent; color: var(--p)">취소</button>
    </div>
  </div></sc-if>""")
    proj_tpl = T(f"""<sc-if value="[[ projOn ]]" hint-placeholder-val="[[ false ]]">
  <div style="position: absolute; inset: 0; display: flex; flex-direction: column; background: var(--bg); animation: cvIn .22s ease-out">
    {topbar("[[ pTitle ]]", "[[ pSub ]]", "[[ back ]]")}
    <main style="flex: 1; overflow-y: auto; padding: 14px 16px">
      <sc-if value="[[ pRo ]]" hint-placeholder-val="[[ false ]]">{banner(2).replace('형식 2', '형식 [[ pFv ]]')}</sc-if>
      <p style="margin: 14px 0 2px; font-size: 14.5px; line-height: 1.6">[[ pSm ]]</p>
      <div style="font-size: 12.5px; color: var(--ink2)">[[ pMeta ]]</div>
      <h2 style="{H2}">파일 구성</h2>
      <div style="{CARD}; padding: 2px 14px">
        <sc-for list="[[ pComp ]]" as="c" hint-placeholder-count="4">
          <div style="display: flex; justify-content: space-between; padding: 12px 0; border-bottom: 1px solid var(--line); font-size: 14px"><span style="font-weight: 600">[[ c.l ]]</span><span style="color: var(--ink2)">[[ c.v ]]</span></div>
        </sc-for>
      </div>
      <p style="margin: 12px 0 0; font-size: 12.5px; line-height: 1.55; color: var(--ink2)">[[ pName ]] — 파일 하나 안에 원고·위키·지도·자료가 계층으로 묶여 있습니다.</p>
    </main>
    {dock(PROJ)}
  </div>
</sc-if>""")
    body = f"""<div style="[[ vars ]]; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("파일을 눌러 열기 · 「은빛 기록관」은 형식 2라 읽기 전용 · 「기기에서 열기」")}
<div style="height: {H}px; display: flex; flex-direction: column; position: relative; overflow: hidden">
  {topbar("라이브러리")}
  <main style="flex: 1; overflow-y: auto; padding: 4px 16px 16px">
    <h2 style="{H2}">최근 연 파일</h2>
    {rows_tpl}
    <p style="margin: 10px 0 16px; font-size: 12.5px; color: var(--ink2); line-height: 1.5">한 번 연 파일은 다시 고르지 않아도 여기서 열립니다.</p>
    <div style="display: flex; flex-direction: column; gap: 8px; align-items: flex-start">
      <button type="button" onClick="[[ pickOpen ]]" style="{BTN_P}">{ic("folder", 18)}기기에서 열기</button>
      <button type="button" onClick="[[ pickNew ]]" style="{BTN_T}">{ic("plus", 18)}새 세계관 파일 만들기</button>
    </div>
    {note_tpl}
  </main>
  {dock(SHELF, "library")}
  {sheet_tpl}
  {proj_tpl}
</div>
</div>"""
    methods = """  clearT() { (this.ts || []).forEach(clearTimeout); this.ts = []; }
  openFile(id) {
    this.clearT();
    this.setState({ sheet: true, cur: id, step: 0, note: null });
    const at = (ms, fn) => this.ts.push(setTimeout(fn, ms));
    at(550, () => this.setState({ step: 1 }));
    at(1100, () => this.setState({ step: 2 }));
    at(1550, () => this.setState({ step: 3 }));
    at(1950, () => this.setState({ sheet: false, screen: 'proj' }));
  }"""
    logic = """    const s = this.state;
    const LIB = """ + J(LIB) + """;
    const files = LIB.map(f => ({ name: f.name, meta: f.size + ' · ' + f.u, fvl: '형식 ' + f.fv, ro: f.fv > 1,
      aria: f.name + ', ' + f.size + ', ' + f.u + ', 형식 ' + f.fv + (f.fv > 1 ? ', 읽기 전용' : '') + ' — 열기',
      open: () => this.openFile(f.id) }));
    const f = LIB.find(x => x.id === s.cur) || LIB[0];
    const ro = f.fv > 1;
    const D = [['mimetype 확인', '""" + MIME + """'],
      ['manifest 읽기', 'formatVersion ' + f.fv + ' · 엔트리 ' + f.n + '개' + (ro ? ' · 앱은 형식 1까지 → 읽기 전용' : '')],
      [ro ? '열림 · 읽기 전용' : '열림', '압축을 푼 작업본으로 엽니다']];
    const ACT = [['mimetype 확인', '첫 엔트리를 읽는 중'], ['manifest 읽기', '형식 버전을 확인하는 중'], ['여는 중', '작업본을 푸는 중']];
    const steps = D.slice(0, Math.min(s.step + 1, 3)).map((d, i) => { const done = i < s.step;
      return { label: done ? d[0] : ACT[i][0], done, act: !done, detail: done ? d[1] : ACT[i][1] }; });
    const NOTES = { open: ['시스템 파일 선택기가 열립니다', '권한을 따로 묻지 않고, 고른 파일만 엽니다.'],
      new: ['저장할 곳을 시스템 선택기에서 고릅니다', '같은 이름이 있으면 ‘이름(1)’로 새로 만듭니다.'] };
    const n = NOTES[s.note] || ['', ''];
    return { ...base, files,
      pickOpen: () => this.setState({ note: 'open', nk: s.nk + 1 }), pickNew: () => this.setState({ note: 'new', nk: s.nk + 1 }),
      closeNote: () => this.setState({ note: null }),
      noteOn: !!s.note, noteT: n[0], noteD: n[1], noteAnim: (s.nk % 2 ? 'cvFade' : 'cvFadeB') + ' .2s ease-out',
      sheetOn: s.sheet, sheetTitle: '「' + f.name + '」 여는 중', sheetSub: f.size + ' · 이 앱은 형식 1',
      step: String(s.step), barW: Math.round(s.step / 3 * 100) + '%', steps,
      cancel: () => { this.clearT(); this.setState({ sheet: false, step: 0 }); },
      projOn: s.screen === 'proj', pTitle: f.ti, pSub: f.name + ' · 형식 ' + f.fv, pRo: ro, pFv: String(f.fv),
      pSm: f.sm, pMeta: '마지막 수정 ' + f.u + ' · ' + f.size, pComp: f.comp.map(c => ({ l: c[0], v: c[1] })), pName: f.name,
      back: () => { this.clearT(); this.setState({ screen: 'lib', step: 0 }); }
    };"""
    write(OUT, "file/CoverOpen.dc.html", page("파일 구조 · 커버 · 열기", W, H + 48, T(body), logic, extra_css=SAVE_CSS,
                                             state_init="{ screen: 'lib', sheet: false, cur: null, step: 0, note: null, nk: 0 }", methods=methods))
    return W, H + 48


# ---------------- 트리 평탄화 (커버 트리·펼침 공용) ----------------
def slim(lst):
    """커버 트리용: 미리보기 내용은 빼고 note만 남긴다."""
    return [dict({k: v for k, v in x.items() if k not in ('pv', 'c')}, **({'c': slim(x['c'])} if 'c' in x else {}),
                 **({'pv': {'note': x['pv'].get('note', '')}} if x.get('pv') else {})) for x in lst]


TREE_JS = """    const TREE = """ + J(TREE) + """;
    const flat = [];
    const walk = (list, base, d) => { for (const x of list) { const dir = !!x.c; const p = base + x.n + (dir ? '/' : '');
      flat.push({ x, p, d, dir }); if (dir && s.open[p]) walk(x.c, p, d + 1); } };
    walk(TREE, '', 0);
    const info = (x, p) => [['경로', p], ...(x.h ? [['이름', x.h]] : []), ['종류', x.k], ['압축', x.z], ['크기', x.s]].map(r => ({ l: r[0], v: r[1] }));
"""


def tree_tpl(sel_field=False):
    """sc-for 트리 행. 폴더 = 펼치기 버튼(aria-expanded), 파일 = 고르기 버튼."""
    return T(f"""<sc-for list="[[ rows ]]" as="r" hint-placeholder-count="10"><div>
      <sc-if value="[[ r.dir ]]" hint-placeholder-val="[[ true ]]">
        <button type="button" aria-expanded="[[ r.exp ]]" onClick="[[ r.tap ]]" style="{TR}; background: transparent; color: var(--ink); [[ r.pad ]]">
          <span style="display: grid; color: var(--ink2); transition: transform .2s ease; [[ r.rot ]]">{ic("chev", 16)}</span>
          <span style="display: grid; color: var(--ink2)">{ic("folder", 18)}</span>
          <span style="font-weight: 600">[[ r.name ]]</span><span style="font-size: 12px; color: var(--ink2); white-space: nowrap">[[ r.h ]]</span>
          <span style="margin-left: auto; font-size: 12.5px; color: var(--ink2)">[[ r.cnt ]]</span>
        </button>
      </sc-if>
      <sc-if value="[[ r.leaf ]]" hint-placeholder-val="[[ false ]]">
        <button type="button" aria-label="[[ r.aria ]]" {'aria-current="[[ r.cur ]]" ' if sel_field else ''}onClick="[[ r.tap ]]" style="{TR}; transition: background .2s; [[ r.sel ]]; [[ r.pad ]]">
          <span style="width: 16px; flex: none"></span>
          <sc-if value="[[ r.icFile ]]" hint-placeholder-val="[[ true ]]"><span style="display: grid; [[ r.icCol ]]">{ic("file", 18)}</span></sc-if>
          <sc-if value="[[ r.icImg ]]" hint-placeholder-val="[[ false ]]"><span style="display: grid; [[ r.icCol ]]">{ic("img", 18)}</span></sc-if>
          <sc-if value="[[ r.icDir ]]" hint-placeholder-val="[[ false ]]"><span style="display: grid; [[ r.icCol ]]">{ic("folder", 18)}</span></sc-if>
          <span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis; flex: none; max-width: 60%">[[ r.name ]]</span><span style="font-size: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; [[ r.icCol ]]">[[ r.h ]]</span>
        </button>
      </sc-if>
    </div></sc-for>""")


ROWS_JS = """    const rows = flat.map(({ x, p, d, dir }) => { const on = !dir && sel === p;
      return { name: x.n + (dir ? '/' : ''), h: x.h || '', dir, leaf: !dir, cnt: dir ? String(x.c.length) : '',
        exp: String(!!s.open[p]), rot: 'transform: rotate(' + (s.open[p] ? 0 : -90) + 'deg);', pad: 'padding-left: ' + (8 + d * 18) + 'px;',
        icFile: x.ic === 'file', icImg: x.ic === 'img', icDir: !dir && x.ic === 'folder', cur: on ? 'true' : 'false',
        sel: on ? 'background: var(--pc); color: var(--onPc);' : 'background: transparent; color: var(--ink);',
        icCol: on ? 'color: var(--onPc);' : 'color: var(--ink2);',
        aria: p + (x.h ? ' (' + x.h + ')' : '') + ' — 엔트리 정보',
        tap: dir ? () => this.setState({ open: { ...s.open, [p]: !s.open[p] } }) : () => this.pick(p) }; });
"""


# ================= 3) 커버 화면 · 내부 트리 + 엔트리 시트 + 저장 =================
def cover_tree():
    W, H = 380, 820
    seg = (f'<div role="group" aria-label="지도 종류" style="display: inline-flex; border: 1px solid var(--line2); border-radius: 999px; padding: 2px">'
           f'<button type="button" aria-pressed="false" style="border: 0; height: 36px; padding: 0 14px; border-radius: 999px; font-size: 13.5px; background: transparent; color: var(--ink2)">관계 지도</button>'
           f'<button type="button" aria-pressed="true" style="border: 0; height: 36px; padding: 0 14px; border-radius: 999px; font-size: 13.5px; font-weight: 600; background: var(--pc); color: var(--onPc)">파일 탐색기</button></div>')
    save_btn = T(f'<button type="button" onClick="[[ doSave ]]" aria-disabled="[[ savingS ]]" style="{BTN}; height: 40px; padding: 0 14px; margin-right: 4px; background: transparent; color: var(--p); border: 1px solid var(--line2); transition: opacity .2s; [[ saveDim ]]">저장</button>')
    sheet = T(f"""<sc-if value="[[ sheetOn ]]" hint-placeholder-val="[[ false ]]"><div style="position: absolute; inset: 0">
    <button type="button" aria-label="엔트리 정보 닫기" onClick="[[ close ]]" style="position: absolute; inset: 0; border: 0; padding: 0; background: var(--scrim); animation: cvFade .2s ease-out"></button>
    <div role="dialog" aria-label="엔트리 정보" style="position: absolute; left: 0; right: 0; bottom: 0; background: var(--surf); border-radius: 24px 24px 0 0; padding: 10px 16px 20px 20px; box-shadow: 0 -6px 24px rgba(0,0,0,.12); animation: cvUp .2s ease-out">
      <div aria-hidden="true" style="width: 32px; height: 4px; border-radius: 999px; background: var(--line2); margin: 0 auto 10px"></div>
      <div style="display: flex; align-items: center; gap: 10px">
        <span style="{GLYPH}; width: 36px; height: 36px">
          <sc-if value="[[ eImg ]]" hint-placeholder-val="[[ false ]]">{ic("img", 18)}</sc-if><sc-if value="[[ eFile ]]" hint-placeholder-val="[[ true ]]">{ic("file", 18)}</sc-if><sc-if value="[[ eDir ]]" hint-placeholder-val="[[ false ]]">{ic("folder", 18)}</sc-if></span>
        <div style="flex: 1; min-width: 0"><div style="font-weight: 600; font-size: 15.5px; word-break: break-all">[[ eName ]]</div><div style="font-size: 12px; color: var(--ink2)">[[ eH ]]</div></div>
        <button type="button" aria-label="닫기" onClick="[[ close ]]" style="width: 44px; height: 44px; border: 0; background: transparent; color: var(--ink2); display: grid; place-items: center">{ic("x", 18)}</button>
      </div>
      <div style="margin-top: 8px">
        <sc-for list="[[ eInfo ]]" as="i" hint-placeholder-count="4">
          <div style="display: flex; gap: 12px; padding: 9px 0; border-bottom: 1px solid var(--line); font-size: 13.5px"><span style="width: 44px; flex: none; color: var(--ink2)">[[ i.l ]]</span><span style="word-break: break-all">[[ i.v ]]</span></div>
        </sc-for>
      </div>
      <p style="margin: 10px 0 0; font-size: 12.5px; line-height: 1.5; color: var(--ink2)">[[ eNote ]]</p>
    </div>
  </div></sc-if>""")
    body = f"""<div style="[[ vars ]]; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("폴더를 눌러 접고 펴기 · 파일을 눌러 엔트리 정보 · 오른쪽 위 「저장」")}
<div style="height: {H}px; display: flex; flex-direction: column; position: relative; overflow: hidden">
  {topbar("파일 탐색기", "유리등 항로.cvl · 형식 1 · 176 KB", "", save_btn)}
  {T(f'''<div role="status" style="flex: none; display: flex; align-items: center; gap: 8px; padding: 8px 18px; min-height: 36px; box-sizing: border-box; font-size: 12.5px; color: var(--ink2); border-bottom: 1px solid var(--line)">
    <sc-if value="[[ savingS ]]" hint-placeholder-val="[[ false ]]"><span style="width: 14px; height: 14px; border-radius: 50%; border: 1.5px solid var(--line2); box-sizing: border-box; flex: none"></span></sc-if>
    <sc-if value="[[ savedS ]]" hint-placeholder-val="[[ false ]]"><span style="color: var(--p); display: grid">{ic("check", 16, 2.4)}</span></sc-if>
    <span style="animation: [[ msgAnim ]]; [[ msgCol ]]">[[ saveMsg ]]</span></div>''')}
  <div style="flex: none; padding: 10px 16px 6px">{seg}</div>
  <main style="flex: 1; overflow-y: auto; padding: 2px 8px 12px">
    {tree_tpl()}
  </main>
  {dock(PROJ, "map")}
  {sheet}
</div>
</div>"""
    methods = """  pick(p) { this.setState({ sheet: p }); }
  runSave() {
    if (this.state.save === 'write' || this.state.save === 'swap') return;
    (this.ts || []).forEach(clearTimeout); this.ts = [];
    this.setState({ save: 'write', k: this.state.k + 1 });
    this.ts.push(setTimeout(() => this.setState({ save: 'swap', k: this.state.k + 1 }), 700));
    this.ts.push(setTimeout(() => this.setState({ save: 'done', k: this.state.k + 1 }), 1150));
  }"""
    logic = "    const s = this.state; const sel = s.sheet;\n" + TREE_JS.replace(J(TREE), J(slim(TREE))) + ROWS_JS + """    const hit = flat.find(r => r.p === s.sheet);
    const e = hit ? hit.x : null;
    const saving = s.save === 'write' || s.save === 'swap';
    const msg = { idle: '어제 23:40 저장 · 임시 파일에 쓴 뒤 교체', write: '임시 파일에 쓰는 중…', swap: '원본과 교체하는 중…', done: '저장됨 · 임시 파일에 다 쓴 뒤 원본과 교체' }[s.save];
    return { ...base, rows,
      sheetOn: !!e, eName: e ? e.n : '', eH: e ? (e.h || '') : '', eInfo: e ? info(e, hit.p) : [], eNote: e && e.pv ? (e.pv.note || '') : '',
      eImg: !!e && e.ic === 'img', eFile: !!e && e.ic === 'file', eDir: !!e && e.ic === 'folder',
      close: () => this.setState({ sheet: null }),
      doSave: () => this.runSave(), savingS: saving, savedS: s.save === 'done', saveDim: saving ? 'opacity: .45;' : '',
      saveMsg: msg, msgCol: s.save === 'idle' ? '' : 'color: var(--ink);',
      msgAnim: s.k ? (s.k % 2 ? 'cvFade' : 'cvFadeB') + ' .2s ease-out' : 'none'
    };"""
    init = {"open": {"pages/": True, "pages/characters/": True}, "sheet": None, "save": "idle", "k": 0}
    write(OUT, "file/CoverTree.dc.html", page("파일 구조 · 커버 · 내부 트리", W, H + 48, T(body), logic, extra_css=SAVE_CSS,
                                             state_init=J(init), methods=methods))
    return W, H + 48


# ================= 4) 펼친 화면 · 트리 + 미리보기 =================
def expanded():
    W, H = 880, 800
    pv = T(f"""<div style="animation: [[ pvAnim ]]; display: flex; flex-direction: column; gap: 4px">
      <sc-if value="[[ isCard ]]" hint-placeholder-val="[[ true ]]"><div>
        <h2 style="{H2}; margin-top: 0">카드 미리보기</h2>
        <div style="{CARD}; display: flex; gap: 12px; padding: 14px; align-items: flex-start; max-width: 420px">
          <span aria-hidden="true" style="{MONO_BASE}; [[ monoShape ]]">[[ cMono ]]</span>
          <span style="flex: 1; min-width: 0"><span style="display: block; font-weight: 650; font-size: 16px">[[ cTi ]]</span>
            <span style="display: block; font-size: 13px; color: var(--ink2)">[[ cEp ]]</span>
            <span style="display: block; font-size: 13.5px; line-height: 1.5; margin: 6px 0 8px">[[ cSm ]]</span>
            <span style="display: flex; gap: 4px; flex-wrap: wrap"><sc-for list="[[ cTags ]]" as="t" hint-placeholder-count="2"><span style="{TAG}">[[ t.v ]]</span></sc-for></span></span>
        </div>
      </div></sc-if>
      <sc-if value="[[ isImg ]]" hint-placeholder-val="[[ false ]]"><div>
        <h2 style="{H2}; margin-top: 0">이미지</h2>
        <div aria-hidden="true" style="width: 160px; height: 160px; border-radius: 12px; background: var(--sc); border: 1px solid var(--line); display: grid; place-items: center; font: 600 44px/1 {SERIF}; color: var(--ink2)">
          <sc-if value="[[ hasMono ]]" hint-placeholder-val="[[ true ]]"><span>[[ iMono ]]</span></sc-if><sc-if value="[[ noMono ]]" hint-placeholder-val="[[ false ]]">{ic("map", 44, 1.4)}</sc-if></div>
      </div></sc-if>
      <sc-if value="[[ isRows ]]" hint-placeholder-val="[[ false ]]"><div>
        <h2 style="{H2}; margin-top: 0">내용</h2>
        <div style="{CARD}; padding: 2px 14px">
          <sc-for list="[[ pRows ]]" as="r" hint-placeholder-count="3">
            <div style="display: flex; gap: 14px; padding: 10px 0; border-bottom: 1px solid var(--line); font-size: 13.5px"><span style="width: 132px; flex: none; color: var(--ink2)">[[ r.l ]]</span><span>[[ r.v ]]</span></div>
          </sc-for>
        </div>
      </div></sc-if>
      <sc-if value="[[ hasCode ]]" hint-placeholder-val="[[ true ]]"><div>
        <h2 style="{H2}">[[ codeHead ]]</h2>
        <pre style="{CODE}">[[ code ]]</pre>
      </div></sc-if>
      <p style="margin: 8px 0 0; font-size: 12.5px; line-height: 1.55; color: var(--ink2)">[[ note ]]</p>
      <h2 style="{H2}">엔트리 정보</h2>
      <div style="{CARD}; padding: 2px 14px">
        <sc-for list="[[ eInfo ]]" as="i" hint-placeholder-count="5">
          <div style="display: flex; gap: 14px; padding: 10px 0; border-bottom: 1px solid var(--line); font-size: 13.5px"><span style="width: 132px; flex: none; color: var(--ink2)">[[ i.l ]]</span><span style="word-break: break-all">[[ i.v ]]</span></div>
        </sc-for>
      </div>
    </div>""")
    body = f"""<div style="[[ vars ]]; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("펼친 화면 (Expanded 880×800) · 왼쪽 트리에서 파일을 고르면 오른쪽 미리보기가 바뀐다")}
<div style="height: {H}px; display: flex; min-height: 0">
  <nav aria-label="파일 트리" style="width: 330px; flex: none; border-right: 1px solid var(--line); display: flex; flex-direction: column; min-height: 0">
    {topbar("파일 탐색기", "유리등 항로.cvl · 형식 1")}
    <div style="flex: none; display: flex; align-items: center; gap: 10px; margin: 10px 12px 6px; padding: 10px 12px; border-radius: 12px; background: var(--sc)">
      <span style="display: grid; color: var(--ink2)">{ic("zip", 20)}</span>
      <div style="flex: 1; min-width: 0; font-size: 13px"><div style="font-weight: 600">유리등 항로.cvl</div><div style="color: var(--ink2); font-size: 12px">176 KB · 엔트리 {N_ENTRIES}개 · 어제 23:40</div></div>
    </div>
    <div style="flex: 1; overflow-y: auto; padding: 2px 8px 12px">
      {tree_tpl(True)}
    </div>
  </nav>
  <div style="flex: 1; min-width: 0; display: flex; flex-direction: column">
    {T(topbar("[[ eName ]]", "[[ ePath ]]"))}
    <main style="flex: 1; overflow-y: auto; padding: 18px 24px 24px">
      {pv}
    </main>
  </div>
</div>
</div>"""
    methods = """  pick(p) { this.setState({ sel: p, k: this.state.k + 1 }); }"""
    logic = "    const s = this.state; const sel = s.sel;\n" + TREE_JS + ROWS_JS + """    const all = []; const walkAll = (list, base) => { for (const x of list) { const p = base + x.n + (x.c ? '/' : ''); all.push({ x, p }); if (x.c) walkAll(x.c, p); } };
    walkAll(TREE, '');
    const hit = all.find(r => r.p === sel) || all[0]; const e = hit.x; const v = e.pv || {};
    const SH = """ + J(MONO) + """;
    return { ...base, rows,
      eName: e.n, ePath: hit.p, eInfo: info(e, hit.p),
      pvAnim: s.k ? (s.k % 2 ? 'cvFade' : 'cvFadeB') + ' .2s ease-out' : 'none',
      isCard: v.t === 'card', isImg: v.t === 'img', isRows: v.t === 'rows', hasCode: !!v.code,
      monoShape: SH[v.shape] || '', cMono: v.ti ? v.ti[0] : '', cTi: v.ti || '', cEp: (v.kl || '') + ' · ' + (v.ep || ''), cSm: v.sm || '',
      cTags: (v.tg || []).map(t => ({ v: t })),
      hasMono: !!v.mono, noMono: v.t === 'img' && !v.mono, iMono: v.mono || '',
      pRows: (v.rows || []), code: v.code || '', codeHead: v.t === 'card' ? '내용 (일부)' : v.t === 'text' ? '내용' : '내용 (일부)',
      note: v.note || ''
    };"""
    init = {"open": {"pages/": True, "pages/characters/": True, "scenarios/": True, "scenarios/ch2/": True}, "sel": "pages/characters/haneui.json", "k": 0}
    write(OUT, "file/Expanded.dc.html", page("파일 구조 · 펼친 화면", W, H + 48, T(body), logic, extra_css=SAVE_CSS,
                                            state_init=J(init), methods=methods))
    return W, H + 48


if __name__ == "__main__":
    print(json.dumps({"Components": sheet(), "CoverOpen": cover_open(), "CoverTree": cover_tree(), "Expanded": expanded()}))
