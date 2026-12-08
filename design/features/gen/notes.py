"""17 · 조사 노트 — 서재 패널의 프로젝트 밖 노트. 메모장처럼 바로 쓰기 + 조사 자료 모으기 (확인 대기).

사용자 2026-12-08 ~ 09:
- 「아이디어 노트는 빼고 조사 노트만」 — 종류는 일반 문서(위키식 보기) · 노드 둘. 가리기는 프로젝트만.
- 「둘 다」(사건 · 연표와 함께 시안으로).
- 「조사노트는 아이디어 노트의 이명이기도 하기 때문에, 단순히 조사한 자료를 놓아두는 거에서 그치지 않고, 메모장과 같은 역할을 수행해」
참고안: research/research-notes.md
- 아래 「메모 적기」 막대 + 노드 아이콘 — Google Keep 아래 막대(누르면 바로 본문)
- 첫 줄이 제목 — Bear(본문 첫 줄), 고정 구역 + 고친 날짜순 — Samsung Notes · Apple Notes · Keep
- 공유로 받기 → 바로 새 메모(어디에 둘지 묻지 않음) — Keep, Android 「받은 내용을 쓰기 전에 확인 · 수정하게」
- 프로젝트로 보내기 = 복사(원본 남김) — Dabble Ideas
- 노드 노트에 메모를 카드로 — JSON Canvas file · link 노드, Heptabase 화이트보드
실행: design/features 에서 `python3 gen/notes.py project`
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, screen, topbar  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX  # noqa: E402
from home import CL, CD, PLAN_NA  # noqa: E402
from confirm import menu, photo, VB_WIDE  # noqa: E402
from panels import lib_panel, lib_body  # noqa: E402
from wikiblocks import (note, caret, lk, sup, capsule, keyboard, toolbar, p_block, quote_block,  # noqa: E402
                        frame, part, ERR)

IC.setdefault("pinned", '<path d="M9 4h6l-1 5 3 3v2H7v-2l3-3z"/><path d="M12 14v6"/>')
IC.setdefault("note", '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h5"/>')
IC.setdefault("share", '<circle cx="6" cy="12" r="2.2"/><circle cx="17" cy="6" r="2.2"/><circle cx="17" cy="18" r="2.2"/><path d="M8 11l7-4M8 13l7 4"/>')
IC.setdefault("send2", '<path d="M5 12h12M13 7l5 5-5 5"/><path d="M5 5v14"/>')
IC.setdefault("nodemap", '<rect x="3" y="4" width="7" height="5" rx="1.5"/><rect x="14" y="4" width="7" height="5" rx="1.5"/><rect x="8.5" y="15" width="7" height="5" rx="1.5"/><path d="M6.5 9v2.5h11V9M12 11.5V15"/>')
IC.setdefault("globe", '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 3 2.5 15 0 18M12 3c-2.5 3-2.5 15 0 18"/>')

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/Notes.dc.html"
TITLE = "17 · 조사 노트 · 메모장처럼 바로 쓰기 + 조사 자료 모으기 · 일반 문서 · 노드 (확인 대기)"

# (고정, 종류, 첫 줄 = 제목, 둘째 줄, 고친 때, 보낸 곳)
NOTES = [
    (True, "doc", "등대선 실제 구조", "등명기 · 렌즈실 · 당직실 순서. 사진 둘, 출처 각주 3", "어제", ""),
    (True, "map", "북해 세력 관계 정리", "노드 9 · 메모 카드 3", "12월 6일", ""),
    (False, "doc", "목소리가 이름을 부르면 대답하면 안 되는 이유", "옛 뱃사람 미신 — 안개 속에서 이름을 부르는 것", "방금", ""),
    (False, "doc", "프레넬 렌즈", "https://ko.wikipedia.org/wiki/프레넬_렌즈 · 계단 모양 렌즈", "오늘 14:20", ""),
    (False, "doc", "소금 공국 이름 후보", "솔레 · 하란 · 염주 — 하란이 좋다", "12월 5일", "유리등 항로 · 국가로 보냄"),
    (False, "doc", "3장 끝 대사", "「유리등이 꺼지면 우리도 길을 잃는다.」 무진 말고 하늬가?", "12월 3일", ""),
]


def kind_icon(k):
    return ic("nodemap" if k == "map" else "note", 16)


def note_row(pin, kind, title, line, when, sent="", sel=False, lifted=False):
    s = ("background: var(--tVio);" if sel else "") + ("background: var(--surf); border-radius: 14px; box-shadow: 0 8px 22px rgba(0,0,0,.18), 0 0 0 1px var(--line2);" if lifted else "")
    sent_html = f'<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 11px; color: var(--ink2)">{ic("send2", 12)}{sent}</span>' if sent else ""
    return (f'<div style="display: flex; gap: 12px; padding: 11px 8px; border-bottom: 1px solid var(--line); {s}">'
            f'<span style="flex: none; width: 28px; height: 28px; border-radius: 8px; background: var(--sc); color: var(--ink2); display: inline-flex; align-items: center; justify-content: center; margin-top: 2px">{kind_icon(kind)}</span>'
            f'<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">'
            f'<b style="font-size: 15px; line-height: 1.35; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{title}</b>'
            f'<span style="font-size: 13px; line-height: 1.45; color: var(--ink2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{line}</span>{sent_html}</span>'
            f'<span style="flex: none; font-size: 11px; color: var(--ink2); padding-top: 3px">{when}</span></div>')


def group(label):
    return f'<div style="display: flex; align-items: center; gap: 6px; padding: 12px 8px 4px; font-size: 12px; font-weight: 700; color: var(--ink2)">{label}</div>'


def notes_top(sel_mode=False):
    return topbar("조사 노트", menu=True, sub="프로젝트 밖 · 메모 · 자료", right=(("search", "조사 노트에서 찾기", None),))


def bottom_bar():
    """Keep 아래 막대처럼: 「메모 적기」 = 누르면 바로 새 메모(글쇠판), 오른쪽 = 새 노드."""
    return (f'<div style="flex: none; padding: 8px 12px 14px; background: var(--bg); border-top: 1px solid var(--line)">'
            f'<div style="display: flex; gap: 8px; align-items: center">'
            f'<span style="flex: 1; min-height: 52px; box-sizing: border-box; border-radius: 16px; padding: 0 16px; background: var(--surf); box-shadow: 0 0 0 1px var(--line2); '
            f'display: flex; align-items: center; gap: 10px; font-size: 15px; color: var(--ink2)">{ic("edit", 18)}메모 적기…</span>'
            f'<span aria-label="새 노드" style="flex: none; width: 52px; height: 52px; box-sizing: border-box; border-radius: 16px; background: var(--surf); box-shadow: 0 0 0 1px var(--line2); '
            f'display: inline-flex; align-items: center; justify-content: center; color: var(--ink)">{ic("nodemap", 22)}</span></div></div>')


def list_body(sel=None, lifted=None):
    pins = "".join(note_row(*n[:5], n[5], sel=(n[2] == sel), lifted=(n[2] == lifted)) for n in NOTES if n[0])
    rest = "".join(note_row(*n[:5], n[5], sel=(n[2] == sel), lifted=(n[2] == lifted)) for n in NOTES if not n[0])
    return (f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 0 12px">'
            f'{group(ic("pinned", 14) + "고정")}{pins}{group("최근 고친 순")}{rest}</div>')


def l_list():
    return screen(notes_top() + list_body() + bottom_bar())


def l_panel():
    import re
    pnl = re.sub(r'<div style="min-height: 44px; margin: 4px 16px; border: 1.5px dashed[^>]*>[^<]*</div>', '', lib_panel("조사"))
    return screen(lib_body() + pnl)


def l_new():
    """「메모 적기」를 누르면: 바로 빈 메모, 커서, 글쇠판. 제목 칸 없음 — 첫 줄이 제목."""
    body = (f'<div style="flex: 1; min-height: 0; padding: 8px 20px; display: flex; flex-direction: column; gap: 10px">'
            f'<span style="font-size: 12px; color: var(--ink2)">방금 · 저장됨</span>'
            f'<div style="font: 700 21px/1.4 {SERIF}">안개 속 종소리{caret()}</div>'
            f'<div style="font-size: 15px; line-height: 1.7; color: var(--ink2)">두 번째 줄부터 본문</div></div>')
    top = topbar("", back="조사 노트", right=(("morev", "메모 메뉴", None),))
    return screen(top + body + toolbar() + keyboard() + note("「메모 적기」를 누르면 종류를 묻지 않고 바로 빈 메모 · 커서 · 글쇠판. 첫 줄이 제목(굵게, 목록에 보임) — 제목 칸은 따로 없다. 저절로 저장, 비운 채 나가면 남지 않는다.", 260))


def l_menu():
    m = menu([("pinned", "맨 위에 고정", None, None), ("send2", "프로젝트로 보내기", None, None), ("x", "지우기", ERR, ERR)],
             "right: 24px; top: 380px; width: 220px")
    return screen(notes_top() + list_body(lifted="목소리가 이름을 부르면 대답하면 안 되는 이유") + bottom_bar() + m)


# ───────── 2 · 메모 쓰기 · 자료 모으기 ─────────
def doc_body_research():
    link = (f'<div style="display: flex; gap: 10px; align-items: center; padding: 10px 12px; border: 1px solid var(--line); border-radius: 12px; background: var(--surf)">'
            f'<span style="color: var(--ink2)">{ic("globe", 18)}</span><span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 1px">'
            f'<span style="font-size: 14px; font-weight: 600">프레넬 렌즈 — 위키백과</span><span style="font-size: 12px; color: var(--aInd); white-space: nowrap; overflow: hidden; text-overflow: ellipsis">ko.wikipedia.org/wiki/프레넬_렌즈</span></span></div>')
    img = (f'<figure style="margin: 0; display: flex; flex-direction: column; gap: 6px"><span style="border-radius: 10px; overflow: hidden; display: block">{photo(VB_WIDE, 340, 150)}</span>'
           f'<span style="font-size: 12px; color: var(--ink2); text-align: center">답사 사진 — 북항 등대{sup(2)}</span></figure>')
    return (f'<span style="font-size: 12px; color: var(--ink2)">어제 · 저장됨</span>'
            f'<div style="font: 700 21px/1.4 {SERIF}">등대선 실제 구조</div>'
            + p_block(f'등명기는 맨 위, 바로 아래 렌즈실. 렌즈는 계단 모양 {lk("프레넬 렌즈")}.{sup(1)}')
            + link + img
            + quote_block("등불은 밤새 한 번도 꺼뜨려서는 안 된다.", "옛 등대지기 수칙")
            + f'<div style="border-top: 1px solid var(--line); padding-top: 8px; display: flex; flex-direction: column; gap: 4px; font-size: 12px; color: var(--ink2)">'
              f'<span>[1] 『등대의 역사』 42쪽</span><span>[2] 직접 찍음, 2026년 11월</span></div>')


def r_doc():
    top = topbar("", back="조사 노트", right=(("pinned", "고정됨", None), ("morev", "메모 메뉴", None)))
    return screen(top + f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 20px 16px; display: flex; flex-direction: column; gap: 12px">{doc_body_research()}</div>'
                  + note("편집기는 위키 문서와 같다(블록 · 서식 · 각주 · 인용 · 이미지, 시안 15). 머리 · 인포박스 · 소속 · 관계 · 자물쇠는 없다. 붙여 넣은 주소는 링크 줄로, 출처는 각주나 인용의 출처 한 줄로 — 따로 「출처 칸」을 두지 않는다.", 690))


def share_sheet():
    apps = "".join(f'<span style="display: flex; flex-direction: column; align-items: center; gap: 6px; width: 72px; font-size: 11px; text-align: center; line-height: 1.3">'
                   f'<span style="width: 52px; height: 52px; border-radius: 999px; background: {bg}; display: inline-flex; align-items: center; justify-content: center; color: {fg}">{icon}</span>{t}</span>'
                   for bg, fg, icon, t in (("var(--ink)", "var(--surf)", ic("note", 24), "Civilight<br>조사 노트"), ("var(--sc)", "var(--ink2)", "", "메시지"),
                                            ("var(--sc)", "var(--ink2)", "", "메일"), ("var(--sc)", "var(--ink2)", "", "드라이브")))
    browser = (f'<div style="flex: 1; min-height: 0; padding: 16px 20px; display: flex; flex-direction: column; gap: 10px; opacity: .55">'
               f'<span style="font-size: 12px; color: var(--ink2)">ko.wikipedia.org</span><b style="font: 700 22px/1.3 {SERIF}">프레넬 렌즈</b>'
               f'<span style="font-size: 14px; line-height: 1.7">프레넬 렌즈는 큰 렌즈를 얇은 고리 모양 조각으로 나눈 렌즈로, 등대에 널리 쓰였다…</span></div>')
    sh = (f'<div style="position: absolute; left: 0; right: 0; bottom: 0; z-index: 4; background: var(--surf); border-radius: 24px 24px 0 0; padding: 12px 20px 26px; display: flex; flex-direction: column; gap: 16px; box-shadow: 0 -6px 20px rgba(0,0,0,.12)">'
          f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>'
          f'<span style="font-size: 13px; color: var(--ink2)">공유 · 프레넬 렌즈 — 위키백과</span>'
          f'<div style="display: flex; gap: 8px">{apps}</div></div>')
    return screen(topbar("브라우저", back=" ") + browser + sh + note("다른 앱(브라우저 · 갤러리)의 「공유」에 「Civilight 조사 노트」가 뜬다(시스템 공유 시트). 고르면 어디에 둘지 묻지 않는다.", 330))


def r_received():
    link = (f'<div style="display: flex; gap: 10px; align-items: center; padding: 10px 12px; border: 1px solid var(--line); border-radius: 12px; background: var(--surf)">'
            f'<span style="color: var(--ink2)">{ic("globe", 18)}</span><span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 1px">'
            f'<span style="font-size: 14px; font-weight: 600">프레넬 렌즈 — 위키백과</span><span style="font-size: 12px; color: var(--aInd)">ko.wikipedia.org/wiki/프레넬_렌즈</span></span></div>')
    body = (f'<div style="flex: 1; min-height: 0; padding: 8px 20px; display: flex; flex-direction: column; gap: 10px">'
            f'<span style="font-size: 12px; color: var(--ink2)">방금 · 공유로 받음 · 저장됨</span>'
            f'<div style="font: 700 21px/1.4 {SERIF}">프레넬 렌즈 — 위키백과</div>{link}'
            f'<div style="font-size: 15px; line-height: 1.7">{caret()}<span style="color: var(--ink2)">생각을 덧붙이기</span></div></div>')
    top = topbar("", back="조사 노트", right=(("morev", "메모 메뉴", None),))
    return screen(top + body + toolbar() + keyboard() + note("받은 글 · 주소로 새 메모가 바로 열린다(제목 = 페이지 이름, 아래 링크 줄). 커서는 그 아래 — 바로 생각을 덧붙이거나 그냥 나가면 저장. 사진을 공유하면 이미지 블록으로.", 300))


# ───────── 3 · 노드 노트 ─────────
def m_canvas():
    cards = [("등대선 실제 구조", "doc", 24, 60), ("프레넬 렌즈", "doc", 206, 210)]
    nodes = [("북해 연합", 40, 250), ("등불조합", 200, 110), ("소금 공국", 210, 380), ("밀수선단", 36, 430)]
    edges = [((112, 290), (240, 150), "후원"), ((112, 290), (250, 400), "전쟁"), ((90, 470), (250, 410), "뒷거래")]
    lines = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="var(--line2)" stroke-width="1.5"/>' for a, b, _ in edges)
    lines += '<line x1="110" y1="150" x2="230" y2="150" stroke="var(--line2)" stroke-width="1.2" stroke-dasharray="4 4"/>'
    labels = "".join(f'<span style="position: absolute; left: {(a[0] + b[0]) // 2}px; top: {(a[1] + b[1]) // 2}px; transform: translate(-50%,-50%); background: var(--surf); border: 1px solid var(--line2); border-radius: 999px; padding: 2px 8px; font-size: 11px; color: var(--ink2)">{t}</span>' for a, b, t in edges)
    nh = "".join(f'<span style="position: absolute; left: {x}px; top: {y}px; min-width: 92px; height: 40px; box-sizing: border-box; padding: 0 12px; border-radius: 12px; border: 1px solid var(--line2); background: var(--surf); display: inline-flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 600">{t}</span>' for t, x, y in nodes)
    ch = "".join(f'<span style="position: absolute; left: {x}px; top: {y}px; width: 150px; box-sizing: border-box; padding: 10px 12px; border-radius: 12px; background: var(--surf); box-shadow: 0 0 0 1px var(--line2), 0 3px 10px rgba(0,0,0,.06); display: flex; flex-direction: column; gap: 4px">'
                 f'<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 10px; color: var(--ink2)">{ic("note", 12)}메모</span><b style="font-size: 13px; line-height: 1.35">{t}</b>'
                 f'<span style="height: 5px; border-radius: 3px; background: var(--sc2); width: 90%"></span><span style="height: 5px; border-radius: 3px; background: var(--sc2); width: 70%"></span></span>' for t, _, x, y in cards)
    canvas = (f'<div style="flex: 1; min-height: 0; position: relative; overflow: hidden">'
              f'<svg width="380" height="640" style="position: absolute; inset: 0">{lines}</svg>{labels}{nh}{ch}</div>')
    top = topbar("북해 세력 관계 정리", back="조사 노트", right=(("plus", "노드 · 메모 카드 더하기", None), ("morev", "노드 메뉴", None)))
    return screen(top + canvas + note("노드 노트 = 프로젝트의 노드 화면과 같은 캔버스. 다른 점 하나: 조사 노트의 메모를 카드로 올릴 수 있다(누르면 그 메모가 열림, 메모는 한 벌 — 카드는 가리키기만). 「+」 = 빈 노드 / 메모 카드.", 690))


# ───────── 4 · 프로젝트로 보내기 ─────────
def s_sheet():
    proj = "".join(f'<div style="min-height: 48px; display: flex; align-items: center; gap: 12px; padding: 0 12px; border-radius: 12px; {"background: var(--tVio);" if on else ""}">'
                   f'<span style="width: 28px; height: 36px; border-radius: 4px; background: var(--sc2); flex: none"></span><span style="flex: 1; font-size: 15px; font-weight: 600">{t}</span>{ic("check", 18) if on else ""}</div>'
                   for t, on in (("유리등 항로", True), ("겨울 정원의 계약", False)))
    inner = (f'<div style="display: flex; flex-direction: column; gap: 4px">{proj}</div>'
             f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2)">무엇으로 넣을까요</span>'
             + capsule(["인물", "국가", "세력", "장소", "용어", "사건"], "국가")
             + f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">「소금 공국 이름 후보」가 그 프로젝트의 국가 문서로 <b style="color: var(--ink)">복사</b>돼요. 조사 노트의 메모는 그대로 남아요.</span>'
             + f'<div style="display: flex; gap: 10px"><div style="flex: 1">{btn("취소", "secondary")}</div><div style="flex: 1">{btn("보내기")}</div></div>')
    sh = (f'<div style="position: absolute; inset: 0; z-index: 4; background: var(--scrim); display: flex; flex-direction: column; justify-content: flex-end">'
          f'<div style="background: var(--surf); border-radius: 24px 24px 0 0; padding: 10px 20px 24px; display: flex; flex-direction: column; gap: 14px">'
          f'<span style="align-self: center; width: 36px; height: 4px; border-radius: 4px; background: var(--line2)"></span>'
          f'<h2 style="margin: 0; font-size: 18px">프로젝트로 보내기</h2>{inner}</div></div>')
    return screen(notes_top() + list_body() + sh)


def s_after():
    top = topbar("", back="조사 노트", right=(("morev", "메모 메뉴", None),))
    banner = (f'<div style="margin: 0 20px; padding: 10px 12px; border-radius: 12px; background: var(--sc); display: flex; gap: 10px; align-items: center; font-size: 13px">'
              f'<span style="color: var(--ink2)">{ic("send2", 16)}</span><span style="flex: 1">「유리등 항로」 국가 문서로 보냄 · 12월 5일</span><b style="color: var(--aInd)">열기</b></div>')
    body = (f'<div style="flex: 1; min-height: 0; padding: 12px 20px; display: flex; flex-direction: column; gap: 10px">'
            f'<span style="font-size: 12px; color: var(--ink2)">12월 5일 · 저장됨</span>'
            f'<div style="font: 700 21px/1.4 {SERIF}">소금 공국 이름 후보</div>'
            + p_block("솔레 · 하란 · 염주 — 하란이 좋다. 소금을 뜻하는 옛말에서.")
            + '</div>')
    return screen(top + banner + body + note("보낸 뒤 메모 위에 「어디로 보냈는지」 한 줄(누르면 그 문서). 두 벌은 따로 고쳐진다 — 서로 따라 바뀌지 않는다(Dabble Ideas 방식).", 690))


# ───────── 5 · 펼친 화면 ─────────
def w_two():
    left = (f'<div style="width: 380px; flex: none; border-right: 1px solid var(--line); display: flex; flex-direction: column">{notes_top()}'
            f'{list_body(sel="등대선 실제 구조")}{bottom_bar()}</div>')
    right = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">{topbar("", right=(("pinned", "고정됨", None), ("morev", "메모 메뉴", None)))}'
             f'<div style="flex: 1; min-height: 0; overflow: hidden; padding: 4px 32px 16px; display: flex; flex-direction: column; gap: 12px">{doc_body_research()}</div></div>')
    return screen(left + right, w=900, h=700, direction="row")


# ───────── 보드 ─────────
MODEL = [
    ("저장 자리", "어느 프로젝트에도 속하지 않는 앱 안 폴더 하나(<code>notes/</code>). 메모 = 위키 문서와 같은 블록 형식에서 머리 · 인포박스 · 소속 · 관계를 뺀 것(<code>notes/&lt;id&gt;.json</code>), 노드 노트 = JSON Canvas(<code>notes/&lt;id&gt;.canvas</code>, 메모 카드는 <code>file</code> 노드, 링크는 <code>link</code> 노드)."),
    ("제목", "따로 저장하지 않는다 — 첫 줄(첫 블록 글)이 제목. 비어 있으면 「제목 없는 메모」."),
    ("묶음", "고정(<code>pinned</code>) 하나와 찾기뿐. 폴더 · 태그 · 정렬 바꾸기 없음 — 늘 고정 → 최근 고친 순."),
    ("공유로 받기", "글 · 링크(<code>text/plain</code>)와 사진(<code>image/*</code>)만. 받으면 바로 새 메모가 열린다."),
    ("프로젝트로 보내기", "복사. 프로젝트 쪽은 고른 분류의 위키 문서가 되고(본문 블록 그대로, 메모 카드 · 링크는 글로), 메모에는 <code>sentTo</code>(프로젝트 · 문서 id · 때) 한 줄만 남는다."),
    ("내보내기 · 가리기", "조사 노트 전체를 파일 하나로 내보내기(설정 › 백업 쪽, 확인 대기). 가리기는 지금처럼 프로젝트만 — 조사 노트는 가리지 않는다."),
    ("범위 문서", "확정되면 docs/00-scope.md 「서재 패널 › 조사 노트」를 이 내용으로 고치고, 파일 형식(03)에 notes/ 폴더를 더한다."),
]


def model_table():
    rows = "".join(f'<tr><td style="padding: 10px 12px; border-top: 1px solid var(--line); font-weight: 700; white-space: nowrap; vertical-align: top; width: 160px">{k}</td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6">{v}</td></tr>' for k, v in MODEL)
    return f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1600px">{rows}</table>'


PARTS = [
    ("1", "목록 · 바로 쓰기 — 메모장처럼",
     "서재 패널 › 조사 노트. 위에서부터 고정 구역, 그 아래 최근 고친 순 — 메모와 노드가 한 목록에 섞이고 종류는 왼쪽 작은 표식으로만. "
     "화면 아래 「메모 적기…」 막대(Google Keep 아래 막대)를 누르면 종류를 묻지 않고 바로 빈 메모 · 커서 · 글쇠판. 제목 칸은 없고 첫 줄이 제목(Bear). 막대 오른쪽 아이콘 = 새 노드. "
     "꾹 누르면 메뉴: 맨 위에 고정 · 프로젝트로 보내기 · 지우기(확인).",
     "① 아래 「메모 적기」 막대 — 누르기 한 번에 쓰기 시작, ② 첫 줄이 제목(제목 칸 없음), ③ 한 목록 + 고정 구역, 폴더 · 태그 · 정렬 바꾸기 없음, ④ 노드는 막대 오른쪽 아이콘.",
     [("① 서재 패널 › 조사 노트", l_panel), ("② 조사 노트 목록", l_list), ("③ 「메모 적기」 → 바로 쓰기", l_new), ("④ 꾹 누르면 메뉴", l_menu)]),
    ("2", "자료 모으기 — 링크 · 사진 · 출처, 공유로 받기",
     "메모 편집기는 위키 문서 편집기 그대로(블록 · 서식 · 각주 · 인용 · 이미지, 시안 15)에서 머리 · 인포박스 · 소속 · 관계 · 자물쇠를 뺀 것. 주소를 붙여 넣으면 링크 줄이 되고, 출처는 각주나 인용의 출처 한 줄. "
     "다른 앱에서 「공유 › Civilight 조사 노트」를 고르면 어디에 둘지 묻지 않고 받은 것으로 새 메모가 바로 열린다(Keep 방식, Android 공식 안내대로 받은 내용을 바로 고칠 수 있게).",
     "① 메모 편집기 = 위키 편집기에서 머리 · 인포박스 · 관계를 뺀 것, ② 출처 칸 없이 각주 · 인용 출처로, ③ 공유로 받기를 첫 판에 넣기(글 · 링크 · 사진).",
     [("① 자료 메모 — 링크 · 사진 · 인용 · 각주", r_doc), ("② 다른 앱에서 공유", share_sheet), ("③ 받은 것으로 새 메모", r_received)]),
    ("3", "노드 노트 — 메모를 카드로 올리기",
     "노드 노트는 프로젝트의 노드 화면과 같은 캔버스(시안 3). 더한 것은 하나 — 조사 노트의 메모를 카드로 올릴 수 있다(JSON Canvas file 노드, Heptabase 화이트보드처럼 카드는 가리키기만 하고 메모는 한 벌).",
     "① 메모 카드를 넣을지, ② 카드는 가리키기만(지우면 카드만 빠지고 메모는 남음).",
     [("① 노드 노트", m_canvas)]),
    ("4", "프로젝트로 보내기 — 복사",
     "메모를 꾹 › 프로젝트로 보내기 → 프로젝트 고르기 → 무엇으로 넣을지(분류 캡슐) → 보내기. 그 프로젝트에 위키 문서로 복사되고 조사 노트의 메모는 남는다(Dabble Ideas). 메모 위에는 「어디로 보냈는지」 한 줄.",
     "① 옮기기가 아니라 복사(원본 남김), ② 보낸 뒤 두 벌이 따로 고쳐짐, ③ 노드 노트는 보내지 않기(메모만).",
     [("① 프로젝트로 보내기", s_sheet), ("② 보낸 뒤 메모", s_after)]),
    ("5", "펼친 화면 — 목록 + 메모 두 칸",
     "펼친 화면은 왼쪽 목록 · 오른쪽 메모(Android 목록-세부). 펼친 폰을 세로로 들었을 때도 두 칸이 나오는지는 기기에서 재서 정한다(중간 너비에서 기본은 한 칸).",
     "두 칸 배치. 고른 메모는 목록에서 옅은 보라 면.",
     [("① 펼친 화면", w_two)]),
]


def build():
    W = 1900
    H = 5806  # 미리보기에서 잰 높이
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 확인해 주실 것은 보라 띠에. 조사 노트는 프로젝트 밖이라 프로젝트 색 · 표지가 없다.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">사용자 2026-12-09: 「조사노트는 아이디어 노트의 이명이기도 하기 때문에, 단순히 조사한 자료를 놓아두는 거에서 그치지 않고, 메모장과 같은 역할을 수행해」.
  앞서 정한 것(12-08): 아이디어 노트는 따로 두지 않고 조사 노트 하나, 종류는 일반 문서(위키식 보기) · 노드. 참고안 research/research-notes.md — 묶음이 여러 겹인 도구(Apple 폴더 + 태그 + 스마트 폴더, World Anvil 노트북 + 섹션)와 적는 순간 「어디에」를 고르게 하는 공유 시트(Obsidian)를 피했다.</p></div>
  {"".join(part(*p) for p in PARTS)}
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">6 · 저장 · 범위에서 바뀌는 것</b>{model_table()}
  </section>
</div>
</div>"""
    logic = ("    const X = d ? " + json.dumps(DX | CD) + " : " + json.dumps(LX | CL) + ";\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';' };")
    write(OUT, NAME, page(TITLE, W, H, body, logic))
    return NAME, (W, H)


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    print(json.dumps(dict([build()]), ensure_ascii=False))
