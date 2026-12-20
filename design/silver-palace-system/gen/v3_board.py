"""3판 — 추리 보드. 게임 단서판 실물 문법으로 겉만 바꾸고, 화면 구성 · 흐름은 지금 앱(feature/mindmap NodesScreen.kt) 그대로.

지금 앱(바꾸지 않는 것):
- 위 막대: ≡ · 「추리 보드」 · 저장 상태 · 「목록으로 보기」 아이콘 / 판 위 오른쪽 「맞추기」(없는 문서가 있으면 왼쪽 「없는 문서 N · 정리」)
- 아무것도 안 골랐을 때 「노드 추가」 단추 → 시트(문서 노드 · 메모 · 분기) → 문서 노드 = 분류별 고르기(전체 선택 · 취소 · N개 추가)
- 노드를 누름 → 아래 막대: 제목 · 종류 한 줄 + 열기 · 연결(주) · 각주 달기 · 분기 추가 · 삭제
- 연결 → 위 안내 「「…」과 연결할 노드를 누르세요」 + 취소 → 다른 노드를 누름 → 연결 순간(앱의 은 줄 900ms) → 「관계 연결」 창
- 선을 누름 = 관계 이름 고치기 · 빈 곳 길게 = 메모 · 고른 노드 끌기 = 옮기기 · 두 손가락 = 확대 · 이동
- 펼친 화면: 판 + 오른쪽 칸(고른 노드 · 할 일 · 연결 N)
1차 3판에서 넣었다가 뺀 것(앱에 없음): 확대 막대 쟁반 · 보관함 서랍 끌어 놓기 · 찾기 아이콘 · 카드 크게 보기 · 이을 후보 「+」 · 큰 세리프 완료 글.
"""
from base import ic, phone, wide
from v3_kit import (note, photo, top, pill, fab, row, hint, rose_bg, ref_table)

PREFIX = "v3b-"
USES_DM = False

CSS = r"""
.v3b-bd{position:absolute;left:0;right:0;top:74px;bottom:0;background:#1c1c1f;overflow:hidden}
.ph.lt .v3b-bd{background:#dddcd7}
.v3b-bd::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(120% 80% at 50% 45%,transparent 55%,rgba(0,0,0,.35))}
.ph.lt .v3b-bd::after{background:radial-gradient(120% 80% at 50% 45%,transparent 60%,rgba(0,0,0,.07))}
.v3b-ln{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.v3b-ln path{fill:none;stroke:#8b8b92;stroke-width:1.1;stroke-dasharray:1.6 2.4}
.v3b-ln circle{fill:#1c1c1f;stroke:#a5a5ac;stroke-width:1}
.v3b-ln text{font:9px var(--fs);fill:#9a9aa1}
.ph.lt .v3b-ln path{stroke:#6d6d74}.ph.lt .v3b-ln circle{fill:#dddcd7;stroke:#55555c}.ph.lt .v3b-ln text{fill:#55555c}
.v3b-ln .new{clip-path:inset(0 100% 0 0);transition:clip-path .45s cubic-bezier(.2,0,0,1)}
.v3b-ln .new text{opacity:0;transition:opacity .2s}
.ph.linked .v3b-ln .new{clip-path:inset(0 0 0 0)}
.ph.named .v3b-ln .new text{opacity:1}
/* 상태별 보이기 */
.v3b-live .v3-acts,.v3b-live .v3-hint,.v3b-live .v3b-dlg,.v3b-live .v3-dim{display:none}
.v3b-live .ph.picked .v3-acts{display:block}
.v3b-live .ph.picked .v3-fb.add{display:none}
.v3b-live .ph.linking .v3-hint{display:flex}
.v3b-live .ph.linking .v3-fb{display:none}
.v3b-live .ph.asking .v3b-dlg,.v3b-live .ph.asking .v3-dim{display:block}
.v3b-dlg{top:150px}
.v3b-dlg .ft{display:flex;justify-content:space-between;align-items:center;margin-top:12px}
.v3b-dlg .pair{font:400 12px var(--fsr);color:#cfcfd3;margin-top:6px}
.v3b-dlg .q{font-size:10px;color:#8b8b92;margin-top:2px}
.v3b-dlg .v3-in{margin-top:4px}
.v3b-dlg .v3-pills{margin-top:8px;gap:4px}
.v3b-ck{width:18px;height:18px;border:1px solid #55555c;display:grid;place-items:center;flex:none;color:#17171a}
.v3b-ck.on{background:#dcdbd7;border-color:#dcdbd7}
.v3b-rel{display:flex;align-items:center;gap:5px;font-size:10px;color:#9a9aa1;padding:0 4px 6px 46px;margin-top:-4px}
.v3b-rel b{font-weight:400;color:#c9c3e8}
.v3b-side{position:absolute;right:0;top:0;bottom:0;width:214px;background:#0b0b0d;border-left:1px solid #3a3a40;padding:14px 12px}
.v3b-side h4{margin:0;font:400 17px/1.25 var(--fd);color:#ececee}
.v3b-side h4 small{display:block;font:9px var(--fs);color:#85858c;margin-top:2px}
.v3b-side .acol{display:grid;gap:6px;margin:12px 0}
.v3b-side .acol .v3-pill>span{justify-content:flex-start}
"""

# 판 위 배치(판 좌표: 판 top 74 · 높이 546). 노드 폭 118~128px = 150~160dp
CARDS = [
    ("c1", "note", 14, 54, 128, 84, "사건", "연회가 끝난 다음 날 아침, 은 식기 넷이 사라졌다.", False, "사건"),
    ("c2", "photo", 166, 48, 118, "butler", "에드먼드 그레이", "인물"),
    ("c3", "photo", 14, 196, 118, "cabinet", "식기장", "장소"),
    ("c4", "note", 158, 214, 128, 74, "메모", "자물쇠는 처음부터 잠겨 있었다.", True, ""),
    ("c5", "photo", 166, 352, 118, "detective", "리안", "인물"),
    ("c6", "note", 14, 372, 128, 72, "용어", "실버리움 — 녹으면 틈으로 스미는 은.", False, ""),
]
SEGS = [(142, 96, 166, 96, "용의"), (73, 138, 73, 196, "현장"), (132, 252, 158, 252, "발견"), (222, 288, 222, 352, "조사")]
PENDING = (142, 408, 166, 408)


def links_svg(segs, pending=None, w=300, h=546):
    out = []
    for (x1, y1, x2, y2, lab) in segs:
        d = f"M{x1} {y1}" + (f"H{x2}" if y1 == y2 else (f"V{y2}" if x1 == x2 else f"H{(x1+x2)//2}V{y2}H{x2}"))
        out.append(f'<path d="{d}"/><circle cx="{x1}" cy="{y1}" r="2.8"/><circle cx="{x2}" cy="{y2}" r="2.8"/>')
        if lab:
            out.append(f'<text x="{(x1+x2)/2 + (6 if x1 == x2 else 0)}" y="{(y1+y2)/2 + (3 if x1 == x2 else -4)}" text-anchor="{"start" if x1 == x2 else "middle"}">{lab}</text>')
    if pending:
        x1, y1, x2, y2 = pending
        out.append(f'<g class="new"><path d="M{x1} {y1}H{x2}"/><circle cx="{x1}" cy="{y1}" r="2.8"/><circle cx="{x2}" cy="{y2}" r="2.8"/>'
                   f'<text class="lb" x="{(x1+x2)/2}" y="{y1-4}" text-anchor="middle">원인</text></g>')
    return f'<svg class="v3b-ln" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{"".join(out)}</svg>'


def cards_html(skip=(), on=None):
    out = []
    for c in CARDS:
        if c[0] in skip:
            continue
        if c[1] == "note":
            cid, _, x, y, w, h, k, t, new, foot = c
            h_ = note(cid, x, y, w, h, k, t, new, foot, seed=int(cid[1]) + 2)
        else:
            cid, _, x, y, w, kind, name, role = c
            h_ = photo(cid, x, y, w, kind, name, role)
        kd = c[6] if c[1] == "note" else c[7]
        h_ = h_.replace('class="v3-c', f'data-kind="{kd}" class="v3-c', 1)
        if on == cid:
            h_ = h_.replace('class="v3-c"', 'class="v3-c on"', 1)
        out.append(h_)
    return "".join(out)


def fit_btn():
    return '<span class="v3-eng v3-fb sm" style="right:10px;top:8px;filter:none">' + ic("fit", 15, 1.5) + '맞추기</span>'


def board(segs=SEGS, pending=None, skip=()):
    return '<div class="v3b-bd">' + rose_bg() + links_svg(segs, pending) + cards_html(skip) + fit_btn() + '</div>'


def topbar(list_on=False):
    return top("추리 보드", lead="menu", save="저장됨", right=(("nodes" if list_on else "list"),))


def acts(title, sub):
    cells = [("열기", "open", False, "open"), ("연결", "link", True, "link"), ("각주 달기", "sup", False, "fn"),
             ("분기 추가", "branch", False, "br"), ("삭제", "trash", False, "del")]
    c = "".join(f'<span class="v3-eng v3-ac{" pr" if p else ""}" data-v3="{a}">{ic(i, 16, 1.5)}{n}</span>' for n, i, p, a in cells)
    return f'<div class="v3-acts"><div class="hd">{title}<i>{sub}</i></div><div class="row">{c}</div></div>'


def rel_dialog(a="실버리움", b="리안"):
    chips = "".join(pill(s, cls="sm", attrs=f'data-rel="{s}"') for s in ["스승", "제자", "동료", "적", "가족", "소속", "원인", "결과"])
    return ('<div class="v3-dim"></div><div class="v3-pn dlg v3b-dlg">'
            f'<h4>관계 연결</h4><div class="pair">{a} &nbsp;→&nbsp; {b}</div><div class="q">{a}에게 {b}은…</div>'
            '<div class="lb">관계 이름 (선 위에 보여요)</div>'
            '<div class="v3-in ph0" data-v3in>예: 스승</div>'
            f'<div class="v3-pills">{chips}</div>'
            f'<div class="ft">{pill("이름 없이 연결", attrs="data-v3=bare")}{pill("저장", pr=True, attrs="data-v3=save")}</div></div>')


def board_live():
    """① 고르기 → 연결 → 관계 이름(지금 앱 흐름 그대로, 눌러 보기)."""
    body = ('<div class="v3-s">' + topbar() + board(pending=PENDING)
            + fab("노드 추가", style="right:12px;bottom:16px").replace("v3-fb", "v3-fb add", 1)
            + acts("실버리움", "용어")
            + hint("「실버리움」과 연결할 노드를 누르세요", style="top:82px")
            + rel_dialog()
            + '</div>')
    return phone(body, "board", True, cls="v3 v3b-live",
                 label="① 추리 보드 — 고르기 · 연결 · 관계 이름 (눌러 보기)",
                 sub="「실버리움」 쪽지를 누르면 금 꺾쇠와 아래 막대(열기 · 연결 · 각주 달기 · 분기 추가 · 삭제) → 「연결」 → 위 안내 + 취소 → 「리안」을 누르면 선이 그어지고 「관계 연결」 창(지금 앱 그대로: 이름 칸 · 여덟 칩 · 이름 없이 연결 · 저장). 빈 곳을 누르면 처음으로. (이 시안에선 「실버리움」 → 「리안」 한 쌍만 이어 볼 수 있다 — 다른 노드에선 「연결」이 흐림.) 앱에서는 선이 그어질 때 지금의 은 줄 순간(900ms)이 그대로 나온다.")


def board_add():
    """② 노드 추가 시트."""
    rows_ = (row("문서 노드", "위키 문서 · 장을 노드로 추가해요 (추가할 수 있는 문서 7)", icon="file")
             + row("메모", "자유롭게 적는 글 상자", icon="note")
             + row("분기", "이야기가 갈라지는 자리", icon="branch"))
    body = ('<div class="v3-s">' + topbar() + board() + '<div class="v3-dim"></div>'
            + f'<div class="v3-pn sheet"><h4>노드 추가</h4><div style="margin-top:10px">{rows_}</div></div>'
            + '</div>')
    return phone(body, "board", True, cls="v3",
                 label="② 「노드 추가」 → 시트",
                 sub="떠 있는 「노드 추가」 액자 단추(앱의 FAB 자리) → 먹 판 시트에 회백 종이 띠 셋. 글 · 순서는 앱 그대로.")


def board_pick():
    """③ 문서 노드 고르기."""
    def pr(t, s, on, kind=None, ico=None):
        ck = f'<span class="v3b-ck{" on" if on else ""}">{ic("check", 13, 2) if on else ""}</span>'
        return row(t, s, thumb=kind, icon=ico, end=ck)
    lst = ('<div class="lb">원고</div>' + pr("2장 · 연회 다음 날", "장", False, ico="quill")
           + '<div class="lb">인물</div>' + pr("마거릿 인", "하녀", True, kind="maid") + pr("왕비 엘리너", "인물", False, ico="person")
           + '<div class="lb">장소</div>' + pr("동쪽 회랑", "장소", True, kind="hall")
           + '<div class="lb">용어</div>' + pr("은 식기 목록", "용어", False, ico="term"))
    body = ('<div class="v3-s">' + topbar() + board() + '<div class="v3-dim"></div>'
            + '<div class="v3-pn sheet" style="top:96px">'
              '<div style="display:flex;align-items:center"><h4 style="flex:1">문서 노드</h4>' + pill("전체 선택", cls="sm") + '</div>'
            + f'<div style="margin-top:4px">{lst}</div>'
            + f'<div style="position:absolute;left:14px;right:14px;bottom:14px;display:flex;justify-content:space-between">{pill("취소")}{pill("2개 추가", pr=True)}</div>'
            + '</div></div>')
    return phone(body, "board", True, cls="v3",
                 label="③ 문서 노드 — 분류별로 골라 한 번에",
                 sub="원고 · 분류마다 작은 머리 + 종이 띠, 오른쪽 고름 칸. 「전체 선택」 · 「취소」 · 「N개 추가」 — 지금 앱 그대로.")


def board_list():
    """④ 목록으로 보기."""
    def node_row(t, s, kind=None, ico=None, rels=()):
        r = row(t, s, thumb=kind, icon=ico)
        r += "".join(f'<div class="v3b-rel">→ <b>{rel}</b> → {tg}</div>' for rel, tg in rels)
        return r
    lst = ('<div class="v3-pn" style="position:absolute;left:0;right:0;top:74px;bottom:0;z-index:1;padding-top:2px;background:#141416">'
           '<div class="lb">문서 4</div>'
           + node_row("에드먼드 그레이", "인물", kind="butler", rels=[("용의", "은 식기 도난")])
           + node_row("식기장", "장소", kind="cabinet", rels=[("발견", "자물쇠 메모")])
           + node_row("리안", "인물", kind="detective")
           + node_row("실버리움", "용어", kind="silver", rels=[("원인", "리안")])
           + '<div class="lb">메모 1</div>' + node_row("자물쇠는 처음부터 잠겨 있었다.", "메모", ico="note", rels=[("조사", "리안")])
           + '</div>')
    body = '<div class="v3-s">' + topbar(list_on=True) + lst + fab("노드 추가", style="right:12px;bottom:16px") + '</div>'
    return phone(body, "board", True, cls="v3",
                 label="④ 목록으로 보기 — 같은 노드 · 같은 연결",
                 sub="위 막대 오른쪽 아이콘으로 바꿈(앱 그대로). 종류별 머리 + 종이 띠, 그 아래 「→ 관계 → 상대」 줄. 관계 이름은 남보라 글(앱의 링크색 자리).")


def board_light():
    body = '<div class="v3-s">' + topbar() + board() + fab("노드 추가", style="right:12px;bottom:16px") + '</div>'
    return phone(body, "board", False, cls="v3",
                 label="⑤ 밝게 — 같은 문법, 판만 회백",
                 sub="게임 단서판에는 밝은 판이 없다. 앱의 밝은 테마를 위해 판 · 막대만 뒤집고 종이 · 사진 · 별 · 점선은 그대로.")


def wide_board():
    side = ('<div class="v3b-side"><h4>실버리움<small>용어 · 위키 문서</small></h4>'
            '<div class="acol">' + pill("열기", icon="open") + pill("연결", pr=True, icon="link") + pill("각주 달기", icon="sup")
            + pill("분기 추가", icon="branch") + pill("삭제", icon="trash") + '</div>'
            '<div class="lb" style="font-size:9px;color:#85858c;margin-bottom:5px">연결 1</div>' + row("리안", "원인 · 인물", thumb="detective") + '</div>')
    body = ('<div class="v3-s">' + top("추리 보드", lead=None, save="저장됨", right=("list",), top_px=0)
            + '<div class="v3b-bd" style="top:50px;right:214px">' + rose_bg()
            + '<div style="position:absolute;left:46px;top:-24px;transform:scale(.8);transform-origin:0 0">'
            + links_svg(SEGS + [(142, 408, 166, 408, "원인")]) + cards_html(on="c6") + '</div>'
            + fit_btn() + fab("노드 추가", style="right:12px;bottom:14px") + '</div>'
            + side + '</div>')
    return wide(body, "board", True, label="⑥ 펼친 화면 — 판 + 오른쪽 칸",
                sub="앱 그대로 왼쪽 패널은 늘 보이고(이 그림에선 생략) 고른 노드는 오른쪽 칸에: 제목 · 할 일 다섯 · 「연결 N」. 오른쪽 칸 = 게임 「Evidence Repository」 서랍 문법(먹 판 · 세리프 제목 · 종이 띠).").replace('class="pf wide"', 'class="pf wide v3"', 1)


JS = r"""<script>(()=>{
document.querySelectorAll('.pf.v3b-live .ph').forEach(ph=>{
  let sel=null;
  const set=(...c)=>{ph.classList.remove('picked','linking','asking');c.forEach(x=>ph.classList.add(x));};
  const unsel=()=>{ph.querySelectorAll('.v3-c').forEach(c=>c.classList.remove('on'));sel=null;};
  const inp=ph.querySelector('[data-v3in]'), lb=ph.querySelector('.v3b-ln .new .lb');
  ph.addEventListener('click',e=>{
    const a=e.target.closest('[data-v3]'), c=e.target.closest('.v3-c'), r=e.target.closest('[data-rel]');
    if(r){inp.textContent=r.dataset.rel;inp.classList.remove('ph0');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.toggle('on',x===r));return;}
    if(e.target.closest('.v3-hint')){set();unsel();return;}
    if(a){const v=a.dataset.v3;
      if(v==='link'&&sel&&sel.dataset.id==='c6'){set('linking');return;}
      if(v==='save'||v==='bare'){lb.textContent=(v==='save'&&!inp.classList.contains('ph0'))?inp.textContent:'';set();ph.classList.add('named');unsel();return;}
      return;}
    if(ph.classList.contains('asking')) return;
    if(c&&ph.classList.contains('linking')){
      if(c.dataset.id==='c5'&&!ph.classList.contains('linked')){ph.classList.add('linked');set();unsel();c.classList.add('on');setTimeout(()=>{unsel();set('asking');},550);}
      return;}
    if(c){unsel();sel=c;c.classList.add('on');ph.querySelector('.v3-acts .hd').firstChild.textContent=c.querySelector('.cp')?c.querySelector('.cp').firstChild.textContent:c.textContent.replace(/^(사건|메모|용어)/,'').split(' — ')[0].slice(0,14);ph.querySelector('.v3-acts .hd i').textContent=c.dataset.kind||'';ph.querySelector('.v3-acts [data-v3=link]').classList.toggle('off',c.dataset.id!=='c6');set('picked');return;}
    if(e.target.closest('.v3b-bd')){set();unsel();
      if(ph.classList.contains('named')){ph.classList.remove('linked','named');inp.textContent='예: 스승';inp.classList.add('ph0');ph.querySelectorAll('[data-rel]').forEach(x=>x.classList.remove('on'));}}
  });
});
})();</script>"""


REF = [
    ("바탕", "숯빛 한 면 + 같은 색조 장미창 무늬 5%", "단서판 전체에 아주 옅은 같은 무늬(갤러리 7 · 8)", "판 배경 한 장"),
    ("위 막대", "먹 띠 + 새긴 액자 ≡ + 세리프 「추리 보드」 + 점선 괘선 · 저장 상태 · 목록 아이콘", "「Evidence Board / Main Cases」 + 점선(7)", "≡ · 제목 · 저장 상태 · 목록으로 보기"),
    ("노드", "회백 종이(찢긴 가장자리 · 겹테) / 흰 테 사진 + 캡션, 글 11px(14sp)", "질문 종이 · 삽화 카드(8 · 9)", "문서 · 장 · 메모 · 분기 · 각주 노드, 끌어 옮기기"),
    ("새 것", "남보라 네 갈래 별", "카드 모서리 별(3 · 8)", "새로 올린 노드"),
    ("선", "직각 점선 + 양 끝 원, 관계 이름 9px", "양 끝 원 점선(7 · 8)", "선 누름 = 관계 이름 고치기"),
    ("단추", "새긴 액자 단추(노드 추가 · 맞추기) · 아래 막대 칸 46px", "확대 막대 · 「Evidence Repository」 액자(8)", "FAB 「노드 추가」 · 「맞추기」 · 아래 막대 56dp"),
    ("금", "연결 안내의 가는 금 테 + 덩굴, 고른 노드의 금 꺾쇠 — 두 군데", "튜토리얼 말풍선 · 고른 칸(2 · 3)", "연결 안내(앱은 보라 테) · 고른 노드"),
    ("창 · 시트", "먹 판 + 세리프 제목 + 종이 띠 / 양 끝 뾰족한 알약", "「Evidence Repository」 서랍 · 선택지 알약", "노드 추가 시트 · 문서 고르기 · 관계 연결 창"),
    ("움직임", "고를 때 꺾쇠 0.15초 · 선 그어짐 0.45초. 새로 더한 것 없음", "판에 상시 움직임 없음", "연결 순간 은 줄 900ms(그대로)"),
]


SECTIONS = [
    {"id": "v3-board", "nav": "추리 보드", "title": "추리 보드 — 겉은 게임 단서판, 쓰는 법은 지금 앱",
     "lede": "화면 구성과 누르는 순서는 지금 앱 추리 보드(코드 기준) 그대로 두고, 겉모습만 출시판 단서판 프레임에 있는 것으로 바꿨다. 1차 3판에 있던 것 중 앱에 없는 것(확대 막대 · 보관함 끌어 놓기 · 찾기 · 카드 크게 보기 · 이을 후보 「+」)은 뺐고, 빠져 있던 앱 기능(맞추기 · 목록으로 보기 · 각주 달기 · 분기 추가 · 관계 연결 창 · 노드 추가 시트)은 넣었다. 누르는 것 48dp · 글 14sp 기준(예외는 3판 맨 위).",
     "items": [board_live(), board_add(), board_pick(), board_list(), board_light(), wide_board()],
     "notes": '<h3 style="margin-top:20px">실물에서 가져온 것 · 앱에서 그대로 둔 것</h3>' + ref_table(REF)
              + '<p class="note v3-ref"><b>출처</b> · 프레임: allthings.how 「Silver Palace: How to Solve the Evidence Board…」(2026-12-15, 이미지 © Elementa Games) 갤러리 2 · 3 · 7 · 8 · 9. 캡처는 저장소 · 아티팩트에 넣지 않았다. 앱: feature/mindmap NodesScreen.kt · Dialogs.kt · MapCanvas.kt.</p>'
              + JS},
]
