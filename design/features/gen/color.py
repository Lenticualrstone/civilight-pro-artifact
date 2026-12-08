"""기능 페이지(컬러) — 라일락 레이븐 라이트/다크. 화면은 flow.py의 빌더를 그대로 쓰고 색만 바꾼다.
흐름 보드에서 확정한 구조(독 없음, 사이드 패널, 개요 = 분류 목록, 떠 있는 + 버튼, 모드별 입력란)를 따른다.
실행: design/features 에서 `python3 gen/color.py project`
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import flow as F  # noqa: E402
import appicon as A  # noqa: E402
from flow import (S, screen, topbar, scroll, card, row, btn, fab, seg, sheet, field, cell, section, avatar, block, composer,  # noqa: E402
                  doc_row, mono, wcard, find_box, cat_menu, add_sheet, new_doc_sheet, drawer, toast, node_html, overview_head)
from lib import page, toolstrip, ic, SANS, SERIF, write  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"


# ───────────── 넓은 화면 공통: 항상 보이는 사이드 패널(반대 색 띠) ─────────────
def panel_wide(active="개요", docs_open=None):
    tree = lambda t, ind=0, b=False, on=False: (f'<span style="padding: 6px 10px 6px {10 + ind * 14}px; border-radius: 10px; font-size: 13px; '
                                                 f'{"background: var(--invSel); color: var(--onInvSel); font-weight: 600" if on else ("font-weight: 700; color: var(--onInv)" if b else "color: var(--onInv2)")}">{t}</span>')
    dest = "".join(f'<span style="min-height: 44px; display: flex; align-items: center; gap: 10px; padding: 0 12px; border-radius: 14px; font-size: 14px; font-weight: 600; '
                   f'{"background: var(--invSel); color: var(--onInvSel)" if l == active else "color: var(--onInv)"}">{ic(i, 20)}{l}</span>' for l, i in F.DOCK)
    return (f'<nav aria-label="프로젝트" style="width: 248px; flex: none; background: var(--inv); color: var(--onInv); padding: 14px 10px; display: flex; flex-direction: column; gap: 4px; box-sizing: border-box">'
            f'<span style="display: flex; align-items: center; gap: 4px; font-size: 13px; color: var(--onInv2); padding: 0 6px; min-height: 36px">{ic("back", 16)}서재</span>'
            f'<b style="font: 700 18px/1.3 {SERIF}; padding: 2px 10px 10px">유리등 항로</b>'
            f'<div style="min-height: 40px; margin: 0 4px 8px; border: 1px solid var(--onInv2); border-radius: 12px; display: flex; align-items: center; gap: 8px; padding: 0 10px; font-size: 13px; color: var(--onInv2)">{ic("search", 16)}찾기</div>{dest}'
            f'<span style="height: 1px; background: var(--onInv2); opacity: .4; margin: 10px 6px"></span>'
            f'<span style="font-size: 11px; font-weight: 700; color: var(--onInv2); padding: 0 10px 4px">문서</span>'
            + tree("원고", 0, True) + tree("1장 · 여름별", 1) + tree("2장 · 잔향", 1) + tree("3장 · 첫 번째 등", 1, on=docs_open == "3장")
            + tree("위키", 0, True) + tree("인물 12 · 국가 3 · 세력 3", 1) + tree("장소 6 · 용어 9", 1, on=docs_open == "용어")
            + f'<span style="margin-top: auto; display: flex; align-items: center; gap: 10px; min-height: 40px; padding: 0 12px; font-size: 14px">{ic("set", 18)}설정</span></nav>')


def wide(main_html):
    return screen(panel_wide_cache[0] + main_html, 880, 800, 24, "row")


panel_wide_cache = [panel_wide()]


def with_panel(active, main_html, docs_open=None):
    return screen(panel_wide(active, docs_open) + f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; position: relative">{main_html}</div>', 880, 800, 24, "row")


# ───────────── 새 화면(흐름 보드에 없던 것) ─────────────
def scr_manuscript():
    rows = ""
    for n, kind, sub in F.CHAPTERS:
        pin = f'<span title="고정" style="color: var(--mark)">{ic("star", 14)}</span>' if n.startswith("3장") else ""
        r = doc_row(n, kind, sub).replace('<span style="font-size: 15px; font-weight: 600">' + n + '</span>',
                                          f'<span style="font-size: 15px; font-weight: 600; display: inline-flex; align-items: center; gap: 6px">{n}{pin}</span>')
        rows += r
    branch = (f'<div style="margin: 0 0 0 44px; padding: 6px 10px; border-left: 2px dashed var(--line2); font-size: 12px; color: var(--ink2); display: flex; align-items: center; gap: 6px">'
              f'{ic("branch", 14)}2장 분기 A · 대답하지 않는다 / B · 대답한다</div>')
    body = (topbar("원고", menu=True, right=(("more", "원고 메뉴", None),))
            + scroll(f'<div>{rows}</div>{branch}<span style="font-size: 12px; color: var(--ink2)">길게 눌러 순서 바꾸기 · ★ = 고정</span>')
            + fab("새 장"))
    return screen(body)


# 에디터 화면은 위가 비지 않도록 앞 장면을 몇 개 더 둔다(대화형이라 아래부터 쌓인다).
LONG_BLOCKS = [("scene", None, "자정 직전. 등대선 갑판에 안개가 낮게 깔린다."),
               ("line", "여울", "또 등이 흔들렸어. 이번이 세 번째야."),
               ("line", "무진", "누가 물으면 바람 탓이라고 해."),
               ("note", None, "하늬, 대답하지 않고 선실로 내려간다.")] + F.EDITOR_BLOCKS


def editor(mode="대사", text="", who="하늬", overlay="", blocks=None, chapter="3장 · 첫 번째 등"):
    content = "".join(block(*b) for b in (blocks or LONG_BLOCKS))
    body = (topbar(chapter, menu=True, sub="원고", right=(("more", "장 메뉴", None),), serif=True)
            + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 16px; display: flex; flex-direction: column; justify-content: flex-end; gap: 12px">{content}</div>'
            + composer(S(), text, who, mode=mode) + overlay)
    return body


def speaker_pop():
    people = [("하늬", True), ("무진", False), ("여울", False), ("가람", False)]
    items = "".join(f'<div style="min-height: 48px; display: flex; align-items: center; gap: 10px; padding: 0 10px; border-radius: 12px; {"background: var(--sel); color: var(--onSel)" if on else ""}">'
                    f'{avatar(n, 32)}<span style="flex: 1; font-size: 14px; font-weight: 600">{n}</span>{ic("check", 16) if on else ""}</div>' for n, on in people)
    return (f'<div style="position: absolute; left: 12px; bottom: 128px; width: 220px; background: var(--surf); border: 1px solid var(--line); border-radius: 18px; padding: 6px; '
            f'box-shadow: 0 8px 24px rgba(0,0,0,.14); z-index: 3; animation: cvPop .16s cubic-bezier(.2,0,0,1)">'
            f'<span style="display: block; font-size: 11px; font-weight: 700; color: var(--ink2); padding: 6px 10px">화자 · 최근 쓴 순</span>{items}'
            f'<div style="min-height: 44px; display: flex; align-items: center; gap: 10px; padding: 0 10px; font-size: 13px; color: var(--ink2)">{ic("plus", 16)}새 인물</div></div>')


def attach_pop():
    return (f'<div style="position: absolute; left: 12px; bottom: 128px; width: 240px; background: var(--surf); border: 1px solid var(--line); border-radius: 18px; padding: 6px; box-shadow: 0 8px 24px rgba(0,0,0,.14); z-index: 3">'
            + "".join(f'<div style="min-height: 48px; display: flex; align-items: center; gap: 12px; padding: 0 12px; font-size: 14px"><span style="color: var(--ink2)">{ic(i, 20)}</span>'
                      f'<span style="display: flex; flex-direction: column"><b style="font-size: 14px">{t}</b><span style="font-size: 12px; color: var(--ink2)">{d}</span></span></div>'
                      for i, t, d in (("link", "문서 연결", "다른 장·위키 문서를 잇는다"), ("image", "이미지", "사진·그림"), ("file", "자료 파일", "참고 자료")))
            + '</div>')


def scr_editor_wide():
    content = "".join(block(*b) for b in LONG_BLOCKS)
    main = (topbar("3장 · 첫 번째 등", sub="원고", right=(("more", "장 메뉴", None),), serif=True)
            + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 8px 48px; display: flex; flex-direction: column; justify-content: flex-end; gap: 12px">{content}</div>'
            + f'<div style="padding: 0 36px">{composer(S(), "", "하늬")}</div>')
    return with_panel("원고", main, "3장")


def scr_map_wide():
    inner = F.scr_map(selected="haneui")
    # 커버 화면의 캔버스·막대만 꺼내 쓰지 않고, 넓은 화면에서는 오른쪽에 선택한 노드의 요약을 둔다.
    summary = (f'<aside style="width: 220px; flex: none; border-left: 1px solid var(--line); background: var(--surf); padding: 16px; display: flex; flex-direction: column; gap: 10px">'
               f'<div style="display: flex; gap: 10px; align-items: center">{avatar("하늬", 40)}<b style="font: 700 17px/1.3 {SERIF}">하늬</b></div>'
               f'<span style="font-size: 13px; color: var(--ink2)">인물 · 견습 항해사 · 북해 연합 › 등불조합</span>'
               f'<div style="display: flex; flex-direction: column">' + "".join(f'<div style="display: flex; justify-content: space-between; padding: 8px 0; border-top: 1px solid var(--line); font-size: 13px"><b>{a}</b><span style="color: var(--ink2)">{b}</span></div>' for a, b in (("여울", "어머니"), ("유리등", "물려받음"), ("2장 · 잔향", "등장")))
               + f'</div>{btn("열기", "secondary", "file", h=40)}{btn("선 잇기", icon="link", h=40)}</aside>')
    canvas = inner[inner.index('<div style="flex: 1; min-height: 0; position: relative; overflow: hidden; background: var(--bg)">'):]
    canvas = canvas[:canvas.rindex('<div style="flex: none; margin: 0 12px;')]
    main = topbar("노드", right=(("search", "노드에서 찾기", None),)) + f'<div style="flex: 1; min-height: 0; display: flex">{canvas}{summary}</div>'
    return with_panel("노드", main)


def scr_wiki_wide():
    lst = "".join(f'<div style="border-bottom: 1px solid var(--line); {"background: var(--sel); border-radius: 10px" if n == "유리등" else ""}">{doc_row(n, k, sub)}</div>'
                  for n, k, sub in (("유리등", "용어", "기억을 태우는 등"), ("잔향", "용어", "대답하면 안 되는 목소리"), ("기억등", "용어", "기억을 태워 밝히는 등"), ("등심", "용어", "유리등의 심지")))
    left = (f'<div style="width: 250px; flex: none; border-right: 1px solid var(--line); padding: 0 12px; display: flex; flex-direction: column; gap: 10px">'
            f'{find_box(S(), "용어 안에서 찾기")}<div>{lst}</div></div>')
    detail = F.scr_wiki_detail()
    det = detail[detail.index('<div style="flex: 1; min-height: 0; overflow: hidden;'):detail.rindex('</div>')]
    main = topbar("용어 9", sub="위키", serif=True) + f'<div style="flex: 1; min-height: 0; display: flex">{left}<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{det}</div></div>'
    return with_panel("위키", main, "용어")


def scr_theme_wide():
    t = F.scr_theme(color=True)
    inner = t[t.index('<div style="flex: 1; min-height: 0; overflow: hidden;'):t.rindex('</div>')]
    s_ = F.scr_settings()
    rows = s_[s_.index('<div style="flex: 1; min-height: 0; overflow: hidden;'):s_.rindex('</div>')]
    left = f'<div style="width: 300px; flex: none; border-right: 1px solid var(--line); display: flex; flex-direction: column">{topbar("설정", back="서재")}{rows}</div>'
    right = f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{topbar("테마")}{inner}</div>'
    return screen(left + right, 880, 800, 24, "row")


# ───────────── 보드 틀 ─────────────
def specimen(label, html, w=None, note=""):
    ww = f"width: {w}px; " if w else ""
    return (f'<div style="{ww}display: flex; flex-direction: column; gap: 8px; flex: none">'
            f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">{label}</span>{html}'
            + (f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">{note}</span>' if note else "") + '</div>')


def col(title, sub, html, w=380):
    return (f'<div style="width: {w}px; flex: none; display: flex; flex-direction: column; gap: 12px">'
            f'<div style="display: flex; flex-direction: column; gap: 3px; min-height: 58px"><b style="font: 700 19px/1.3 {SERIF}">{title}</b>'
            f'<span style="font-size: 13px; line-height: 1.5; color: var(--ink2)">{sub}</span></div>{html}</div>')


def board(name, title, lead, comps, cols, hint):
    comp_w = sum(c[1] for c in comps) + 32 * (len(comps) - 1)
    col_w = sum(c[1] for c in cols) + 48 * (len(cols) - 1)
    W = 96 + max(comp_w, col_w)
    comp_h = max(c[2] for c in comps)
    col_h = max(c[2] for c in cols)
    H = 48 + 40 + 96 + 30 + comp_h + 56 + 30 + 70 + col_h + 56
    comps_html = "".join(c[0] for c in comps)
    cols_html = "".join(c[0] for c in cols)
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip(hint)}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 22px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{title}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1100px">{lead}</p></div>
  <h2 style="margin: 0; font-size: 15px; letter-spacing: .02em">구성 요소</h2>
  <div style="display: flex; gap: 32px; align-items: flex-start; padding: 20px; border: 1px solid var(--line); border-radius: 20px; background: var(--surf); align-self: flex-start">{comps_html}</div>
  <h2 style="margin: 12px 0 0; font-size: 15px; letter-spacing: .02em">화면</h2>
  <div style="display: flex; gap: 48px; align-items: flex-start">{cols_html}</div>
</div>
</div>"""
    write(OUT, name, page(title, W, H, body, "    return { ...base };"))
    return name, (W, H)


def C(html, w, h):
    return (html, w, h)


def cover(title, sub, html):
    return C(col(title, sub, html), 380, 58 + 12 + 820)


def widecol(title, sub, html):
    return C(col(title, sub, html, 880), 880, 58 + 12 + 800)


# ───────────── 페이지 ─────────────
def page_home():
    comps = [
        C(specimen("주 버튼 · 보조 버튼", f'<div style="width: 220px; display: flex; flex-direction: column; gap: 8px">{btn("이어 쓰기", icon="pen", h=44)}{btn("파일에서 불러오기", "secondary", "down", h=44)}</div>', 220), 220, 150),
        C(specimen("떠 있는 + (새 문서)", f'<div style="position: relative; width: 190px; height: 76px">{fab("새 문서")}</div>', 190, "어느 화면이든 오른쪽 아래 같은 자리"), 190, 150),
        C(specimen("분류 행", f'<div style="width: 320px">{row("인물", "12명 · 하늬, 무진, 여울…", "person")}{row("분류 추가", "종족·사건·물건", "plus", None)}</div>', 320), 320, 150),
        C(specimen("문서 행 · 소속 머리", f'<div style="width: 320px"><div style="display: flex; align-items: center; gap: 8px; padding: 0 2px 6px; border-bottom: 1.5px solid var(--ink)"><span style="color: var(--ink2)">{ic("flag", 16)}</span><b style="font: 700 15px/1.3 {SERIF}">북해 연합</b><span style="margin-left: auto; font-size: 12px; color: var(--ink2)">8</span></div>{doc_row("하늬", "인물", "견습 항해사")}</div>', 320), 320, 150),
        C(specimen("찾기 · 분류 막대", f'<div style="width: 340px; display: flex; flex-direction: column; gap: 10px">{find_box()}{seg(F.ADD_KINDS, "인물", h=36)}</div>', 340), 340, 150),
        C(specimen("토스트", f'<div style="position: relative; width: 320px; height: 52px">{toast("하늬를 만들었어요", "열기").replace("bottom: 98px", "bottom: 0").replace("left: 16px; right: 16px", "left: 0; right: 0")}</div>', 320, "일반 면(반대 색 띠 아님) · 동작만 바이올렛"), 320, 150),
    ]
    cols = [cover("서재", "앱 첫 화면 · 이어 쓰기가 가장 크다 · 새 프로젝트는 떠 있는 +", F.scr_library()),
            cover("개요", "프로젝트 홈 · 설정 화면처럼 분류 목록", F.scr_overview()),
            cover("새 문서 · 개요에서", "맨 위 분류 막대로 고른다", F.scr_overview(overlay=add_sheet())),
            cover("분류 페이지 · 인물", "소속으로 묶는다: 국가 › 세력", F.scr_category()),
            cover("새 문서 · 분류 페이지에서", "분류를 고르지 않고 바로", F.scr_category(overlay=new_doc_sheet("인물"))),
            cover("사이드 패널", "≡로 연다 · 반대 색 띠 · 선택만 바이올렛", F.scr_overview(overlay=drawer("개요"))),
            widecol("개요 · 펼친 화면", "사이드 패널이 항상 보이고 분류 목록은 2열", F.scr_overview_wide())]
    return board("pages/Home.dc.html", "1 · 서재 · 개요 · 분류", "서재에서 프로젝트를 고르고, 개요의 분류 목록으로 문서를 찾는다. 새 문서는 어디서든 오른쪽 아래 떠 있는 + 하나. 사이드 패널(반대 색 띠)로 개요·원고·노드·위키를 오간다.",
                 comps, cols, "라이트/다크를 바꿔 본다. 화면 구조·누르는 순서는 ★ 흐름 페이지와 같다.")


def page_editor():
    comps = [
        C(specimen("장면 블록 (반대 색 띠)", f'<div style="width: 300px">{block("scene", None, "밤. 등대선 「여름별」의 갑판.")}</div>', 300), 300, 120),
        C(specimen("대사 블록", f'<div style="width: 300px">{block("line", "무진", "안개해에선 대답하지 마라.")}</div>', 300), 300, 120),
        C(specimen("지침 블록", f'<div style="width: 300px">{block("note", None, "무진은 하늬 쪽을 보지 않는다.")}</div>', 300), 300, 120),
        C(specimen("입력란 · 대사 / 지침 / 장면", f'<div style="width: 380px; display: flex; flex-direction: column; gap: 10px">{composer(S(), mode="대사", bare=True)}{composer(S(), mode="지침", bare=True)}{composer(S(), mode="장면", bare=True)}</div>', 380,
                   "모드 막대는 왼쪽에 짧게 — 보내기 위는 비운다. 입력란 모양 = 보낼 블록 모양."), 380, 400),
    ]
    cols = [cover("원고", "장 목록 · 분기 표시 · ★ 고정(금색 표식) · 떠 있는 + 새 장", scr_manuscript()),
            cover("에디터 · 대사", "왼쪽 = 화자 프로필", screen(editor("대사", "이건… 제 발자국이"))),
            cover("화자 바꾸기", "프로필을 누르면 팝오버(0.16초)", screen(editor("대사", overlay=speaker_pop()))),
            cover("에디터 · 지침 + 첨부", "왼쪽 = 첨부: 문서 연결·이미지·자료", screen(editor("지침", overlay=attach_pop()))),
            cover("에디터 · 장면", "왼쪽 버튼 없이 넓게 · 명조", screen(editor("장면", "새벽. 소금등대가 보인다"))),
            widecol("에디터 · 펼친 화면", "사이드 패널 + 넓은 원고 폭", scr_editor_wide())]
    return board("pages/Editor.dc.html", "2 · 원고 · 채팅형 에디터", "장 목록에서 장을 열면 채팅처럼 블록을 쌓는다. 입력란은 모드마다 왼쪽 버튼이 다르다(대사 프로필 · 지침 첨부 · 장면 없음). 반대 색 띠는 장면 블록뿐.",
                 comps, cols, "라이트/다크를 바꿔 본다. 움직임은 「모션 · 전환」 페이지에서 재생한다.")


def page_map():
    nodes = "".join(f'<div style="position: relative; width: 110px; height: 50px">{node_html(k).replace("position: absolute; left: " + str(F.NODES[k][2]) + "px; top: " + str(F.NODES[k][3]) + "px;", "position: absolute; left: 0; top: 0;")}</div>'
                    for k in ("ch2", "haneui", "lamp", "fog", "guild", "b1"))
    comps = [C(specimen("노드 모양 (분류마다)", f'<div style="display: flex; gap: 14px; flex-wrap: wrap; width: 420px">{nodes}</div>', 420, "장 · 인물 · 용어 · 장소 · 세력 · 분기점"), 420, 180),
             C(specimen("관계 이름", '<span style="display: inline-block; background: var(--surf); border: 1px solid var(--focus); border-radius: 999px; padding: 2px 8px; font-size: 11px; font-weight: 700">스승</span>', 120, "선 위에 · 고른 선만 진하게"), 120, 180)]
    cols = [cover("노드", "화면보다 큰 캔버스 · 끌어 이동 · 오므려 전체", F.scr_map()),
            cover("노드 고르기", "고른 노드 = 바이올렛 테 · 선택 막대", F.scr_map(selected="haneui")),
            cover("선 잇기", "상대를 누른다", F.scr_map(selected="haneui", linking=True)),
            cover("관계 이름", "시트(0.2초)", F.scr_label_sheet(S())),
            widecol("노드 · 펼친 화면", "오른쪽에 고른 노드 요약", scr_map_wide())]
    return board("pages/Nodes.dc.html", "3 · 노드", "장·위키 문서를 노드로 보고 관계를 잇는다. 고른 것만 바이올렛, 나머지는 회색.", comps, cols, "라이트/다크를 바꿔 본다.")


def page_wiki():
    info = card("".join(f'<div style="display: flex; gap: 10px; padding: 6px 0; border-top: 1px solid var(--line); font-size: 13px"><span style="width: 56px; color: var(--ink2)">{k}</span><span>{v}</span></div>' for k, v in (("분류", "항해 도구"), ("관리", "등불조합"))), 12)
    comps = [C(specimen("위키 카드", f'<div style="width: 300px">{wcard("하늬", "인물", "견습 항해사")}</div>', 300), 300, 130),
             C(specimen("인포박스 (일반 면)", f'<div style="width: 260px">{info}</div>', 260), 260, 130),
             C(specimen("관계 행", '<div style="width: 260px; display: flex; justify-content: space-between; padding: 9px 0; border-top: 1px solid var(--line); font-size: 14px"><b>하늬</b><span style="color: var(--ink2)">물려받음</span></div>', 260, "관계 이름이 보이는 행"), 260, 130),
             C(specimen("분류 모양", f'<div style="display: flex; gap: 10px">{"".join(mono(n, k) for n, k in (("하늬", "인물"), ("북해", "국가"), ("등불", "세력"), ("안개", "장소"), ("잔향", "용어")))}</div>', 260, "인물 · 국가 · 세력 · 장소 · 용어"), 260, 130)]
    cols = [cover("위키", "찾기 · 분류 칩 · 카드 · 떠 있는 +", F.scr_wiki_list()),
            cover("위키 찾기", "이름과 본문을 함께 찾는다", F.scr_wiki_list(S(), "유리등")),
            cover("위키 세부", "인포박스 · 번호 섹션 · 관계(행)", F.scr_wiki_detail()),
            widecol("위키 · 펼친 화면", "목록과 세부를 나란히", scr_wiki_wide())]
    return board("pages/Wiki.dc.html", "4 · 위키", "분류별 카드 목록과 세부 문서. 인포박스는 일반 면(띠 아님). 관계는 이름이 보이는 행으로.", comps, cols, "라이트/다크를 바꿔 본다.")


def scr_app_icon_wide(sel=A.DEFAULT):
    """펼친 화면: 왼쪽 설정 목록, 오른쪽 앱 아이콘 격자 4열(8개 = 두 줄)."""
    s_ = F.scr_settings()
    rows = s_[s_.index('<div style="flex: 1; min-height: 0; overflow: hidden;'):s_.rindex('</div>')]
    left = f'<div style="width: 300px; flex: none; border-right: 1px solid var(--line); display: flex; flex-direction: column">{topbar("설정", back="서재")}{rows}</div>'
    right = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{topbar("앱 아이콘", back="테마")}'
             + scroll(A.picker_body(sel, 4), "4px 24px 24px", 18) + '</div>')
    return screen(left + right, 880, 800, 24, "row")


def page_theme():
    pick = A.ICONS[3]
    comps = [C(specimen("밝기", f'<div style="width: 300px">{seg(["라이트", "다크", "시스템"], "시스템", h=40)}</div>', 300), 300, 150),
             C(specimen("설정 행", f'<div style="width: 300px">{row("테마", "라일락 레이븐 · 시스템 밝기 따름", "palette")}</div>', 300), 300, 150),
             C(specimen("앱 아이콘 행", f'<div style="width: 320px">{A.theme_row()}</div>', 320, "오른쪽에 지금 아이콘(DuckDuckGo)"), 320, 150),
             C(specimen("격자 칸 · 지금 / 다른 것", f'<div style="display: flex; gap: 6px; width: 240px">{A.cell(A.ICONS[0], True)}{A.cell(pick, False)}</div>', 240,
                        "고른 것 = 바이올렛 바깥 테 · 이름 굵게"), 240, 150)]
    cols = [cover("설정", "서재 ⚙ · 사이드 패널 아래", F.scr_settings()),
            cover("테마", "밝기 · 테마 카드(고른 것 = 바이올렛 테) · 파일에서 불러오기 · 맨 아래 앱 아이콘", F.scr_theme(color=True)),
            cover("앱 아이콘", "안내 한 줄 · 8개 격자 3열 · 첫 칸 = 기본", F.scr_app_icon(color=True)),
            cover("바꾸기 확인", "시작 화면 미리보기 · 앱이 닫힌다고 알림", F.scr_app_icon(color=True, overlay=A.confirm_dialog(pick))),
            cover("바꾸지 못했을 때", "아래 알림 · 다시 시도", F.scr_app_icon(color=True, overlay=A.fail_snackbar())),
            widecol("설정 · 펼친 화면", "목록과 내용을 나란히", scr_theme_wide()),
            widecol("앱 아이콘 · 펼친 화면", "격자 4열 · 두 줄", scr_app_icon_wide())]
    return board("pages/Theme.dc.html", "5 · 설정 › 테마 · 앱 아이콘",
                 "테마는 데이터 파일로 늘린다(실행 코드 없음). 밝기는 라이트·다크·시스템. 앱 아이콘은 앱에 미리 넣은 8개 중 하나(플러그인 불가) — 참고안: 설정 행에 지금 아이콘(DuckDuckGo) · 별도 화면 격자 · 바깥 테 · 확인 대화상자(Signal · DuckDuckGo · Firefox), 근거 research/app-icon-picker.md. "
                 "첫 칸 = 기본 아이콘 「한 색 펜촉 불꽃」(사용자 결정 2026-12-08, Play 스토어 아이콘도 이것). 아이콘 색은 테마를 따르지 않는 고정 그림.",
                 comps, cols, "라이트/다크를 바꿔 본다. 시작 화면 움직임은 7 · 스플래시 보드에서 재생.")


TITLES = {"pages/Home.dc.html": "1 · 서재 · 개요 · 분류 (컬러)", "pages/Editor.dc.html": "2 · 원고 · 에디터 (컬러)",
          "pages/Nodes.dc.html": "3 · 노드 (컬러)", "pages/Wiki.dc.html": "4 · 위키 (컬러)", "pages/Theme.dc.html": "5 · 설정 › 테마 · 앱 아이콘 (컬러)"}

if __name__ == "__main__":
    sizes = dict(f() for f in (page_home, page_editor, page_map, page_wiki, page_theme))
    print(json.dumps(sizes, ensure_ascii=False))
