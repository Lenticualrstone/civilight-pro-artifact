"""14 · 위키 문서 입력 — 지금 모습 (0.1.2.0, 에뮬레이터 실제 화면).

사용자 2026-12-08: 「일단 위키식 문서 입력 인터페이스를 좀 수정하는 게 중요할 것 같은데, 현행 진행 방식에 대해서 좀 심층적으로
알려 줄래? 시안 페이지로 정리해서 알려 줘도 좋고. 그 안에 좀 사용성을 증대시킬 수 있는 요소들을 가미하고 싶어서」
→ 새 화면은 그리지 않는다. 지금 흐름 · 실제 화면 · 숨은 규칙 · 불편 목록을 보여 주고, 무엇부터 고칠지 고르게 한다.
화면: design/features/shots/wiki-input/*.jpg (예시 세계 「유리등 항로」, 시험 문서 「서윤」은 찍은 뒤 지움)
코드: feature/wiki/impl — PageDetailScreen · PageParts · PageDraft · Dialogs · RichBody · WikiLogic, feature/home/impl/NewDocSheet
참고안: research/wiki-input.md
실행: design/features 에서 `python3 gen/wikiinput.py project`
"""
import base64
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib import page, toolstrip, SANS, SERIF, write  # noqa: E402
from accents import LX, DX  # noqa: E402
from home import CL, CD, PLAN_NA  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/WikiInput.dc.html"
TITLE = "14 · 위키 문서 입력 — 지금 모습 (0.1.2.0 실제 화면 · 고칠 곳 고르기)"
SHOTS = Path(__file__).parent.parent / "shots" / "wiki-input"


def img(name, w=300):
    data = base64.b64encode((SHOTS / f"{name}.jpg").read_bytes()).decode()
    return (f'<img alt="" src="data:image/jpeg;base64,{data}" style="width: {w}px; height: auto; display: block; '
            f'border-radius: 18px; border: 1px solid var(--line)">')


def shot(no, name, cap, w=300):
    return (f'<figure style="margin: 0; width: {w}px; display: flex; flex-direction: column; gap: 8px">'
            f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">{no}</span>{img(name, w)}'
            f'<figcaption style="font-size: 13px; line-height: 1.55; color: var(--ink)">{cap}</figcaption></figure>')


def tag(kind):
    """재현 = 에뮬레이터에서 해 봄, 코드 = 코드에서 읽음(재현 안 함)."""
    c = "var(--aVio)" if kind == "재현" else "var(--ink2)"
    return (f'<span style="display: inline-block; font-size: 11px; font-weight: 700; padding: 2px 7px; border-radius: 999px; '
            f'border: 1px solid {c}; color: {c}; white-space: nowrap">{kind}</span>')


def bad(text):
    """불편 표시: 글 앞의 작은 보라 점 + 굵게."""
    return f'<span style="color: var(--aVio)">●</span> <b>{text}</b>'


def part(no, name, lead, shots, notes=""):
    n = f'<ul style="margin: 0; padding-left: 18px; font-size: 14px; line-height: 1.7; max-width: 1560px">{notes}</ul>' if notes else ""
    return (f'<section style="display: flex; flex-direction: column; gap: 16px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">'
            f'<div style="display: flex; flex-direction: column; gap: 6px"><b style="font: 700 22px/1.3 {SERIF}">{no} · {name}</b>'
            f'<span style="font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">{lead}</span></div>'
            f'<div style="display: flex; gap: 28px; align-items: flex-start; flex-wrap: wrap">{shots}</div>{n}</section>')


def li(t):
    return f"<li>{t}</li>"


# ───────── 흐름 지도 ─────────
FLOW = [
    ("만들기", "개요 ‘+ 새 문서’ 시트 또는 위키 목록 ‘+’ 대화상자 — 분류 · 이름(· 소속)"),
    ("읽기 모드로 열림", "본문 비어 있음 → 「아직 내용이 없습니다」 + 편집 시작"),
    ("연필 = 편집 모드", "문서 전체가 한꺼번에 입력칸으로 바뀜. 인포박스가 비었으면 분류별 기본 행을 넣음"),
    ("머리", "프로필 · 제목 · 한 줄 설명 · 태그(쉼표) · 소속(국가 · 세력)"),
    ("인포박스", "행 = 항목 칸 + 내용 칸 + 문서 연결 · 위 · 아래 · 지우기"),
    ("섹션", "섹션 제목 + 본문(평문). 본문 아래 링크 · 각주 버튼"),
    ("각주 · 관계", "문서 맨 아래. 각주 칸 · 관계(대상 + 관계 이름)"),
    ("연필 다시 = 읽기", "제목 앞뒤 공백 정리, 남은 저장. 링크 · 각주가 그려짐"),
]


def flow_strip():
    cells = []
    for i, (t, d) in enumerate(FLOW):
        arrow = '<span style="align-self: center; color: var(--ink2); font-size: 18px">→</span>' if i else ""
        cells.append(arrow + f'<div style="flex: 1; min-width: 0; padding: 12px 14px; border: 1px solid var(--line); border-radius: 14px; background: var(--surf); display: flex; flex-direction: column; gap: 4px">'
                     f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">{i + 1}</span><b style="font-size: 15px">{t}</b>'
                     f'<span style="font-size: 12px; line-height: 1.5; color: var(--ink2)">{d}</span></div>')
    return f'<div style="display: flex; gap: 8px; align-items: stretch">{"".join(cells)}</div>'


# ───────── 숨은 규칙 ─────────
RULES = [
    ("저장", "글자를 치다 0.4초 멈추면 저장, 행 추가 · 이동 · 지우기 · 접기는 바로 저장. 따로 저장 버튼 없음(위 막대 「저장됨」). <b>되돌리기(실행 취소)는 없다.</b>"),
    ("본문 링크", "<code>[[문서 이름]]</code> · <code>[[문서 이름|보이는 글]]</code>. <b>제목 글자로 찾는다</b>(대소문자 무시, 같은 제목이 여럿이면 보관 안 한 것 → 최근에 고친 것). 찾지 못하면 그냥 글."),
    ("인포박스 연결 · 관계 · 소속", "<b>문서 id로 잇는다</b> — 이름이 바뀌어도 이어져 있다. 단 인포박스의 「내용」 글자는 고를 때 한 번 채운 그대로."),
    ("각주", "<code>[^번호]</code>. 각주 버튼 = 커서 자리에 「가장 큰 번호 + 1」을 넣고 맨 아래 각주 목록에 빈 칸을 더함. 읽기에서 위첨자 [1]을 누르면 대화상자."),
    ("편집 끝낼 때", "제목 앞뒤 공백을 지우고, 비었으면 「제목 없음」. 읽기 모드는 값이 빈 인포박스 행 · 빈 각주를 숨긴다."),
    ("기본 인포박스", "인포박스가 비어 있을 때 처음 편집에 들어가면 넣음 — 인물: 나이 · 역할 / 국가: 수도 · 체제 / 세력: 근거지 · 지도자 / 장소: 위치 / 용어: 분야."),
    ("확인 창", "문서 지우기 · 본문이 있는 섹션 지우기만 묻는다. 인포박스 행 · 각주 · 관계 · 빈 섹션은 바로 사라진다."),
    ("넓은 화면", "이 화면이 받은 폭(사이드 패널을 뺀 칸)이 600dp 이상이면 두 칸(왼쪽 머리 · 섹션 · 각주 / 오른쪽 인포박스 · 관계, 편집 모드도 같음). <b>펼친 폰 크기(2208×1840, 420dpi)에서는 패널이 늘 열려 남는 폭이 600dp 미만이라 읽기 · 편집 모두 한 칸</b>(㉖ ㉗), 2560×1600(240dpi)에서는 두 칸(㉔ ㉕)."),
    ("섹션 접기", "읽기 모드에서 섹션 제목을 누르면 접힘 — 문서에 저장되어 다음에도 접힌 채."),
]


def rules_table():
    rows = "".join(f'<tr><td style="padding: 10px 12px; border-top: 1px solid var(--line); font-weight: 700; white-space: nowrap; vertical-align: top">{k}</td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6">{v}</td></tr>' for k, v in RULES)
    return f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1600px">{rows}</table>'


# ───────── 불편 목록 ─────────
# (번호, 무엇, 화면, 근거)
FRICTIONS = [
    ("A", "본문까지 멀다", "편집에 들어가면 첫 화면은 프로필 · 제목 · 한 줄 설명 · 태그 · 소속 · 인포박스 행까지. 본문 칸은 입력칸 여덟 개 아래라 내려야 보인다. 본문 한 줄 고치려 해도 문서 전체가 입력칸으로 바뀐다.", "⑤ ⑰", "재현"),
    ("B", "링크 · 각주 버튼이 글쇠판에 가려짐", "버튼이 본문 칸 아래에 있어서, 본문을 치는 중(글쇠판이 떠 있을 때)에는 화면 밖. 글쇠판을 내리거나 화면을 밀어야 누를 수 있다.", "⑦", "재현"),
    ("C", "편집 중엔 기호 그대로", "편집 모드 본문은 <code>[[북항]]</code> <code>[^1]</code>이 날 글자로 보인다. 어느 말이 이어졌는지, 그 문서가 있는지 편집 중에 알 수 없다(연필을 다시 눌러야 확인).", "⑨ ⑲", "재현"),
    ("D", "각주는 위아래를 오가며", "각주 버튼은 번호만 넣고, 각주 내용 칸은 문서 맨 아래(관계 바로 위)에 생긴다. 내려가서 쓰고 다시 올라와야 한다.", "⑨", "재현"),
    ("E", "이름을 바꾸면 본문 링크가 조용히 끊김", "북항 → 북항2로 바꾸자 하늬 본문의 「북항」은 그냥 글이 됐고(밑줄 사라짐, 알림 없음), 인포박스 「고향」은 연결은 남았지만 글자는 옛 이름 「북항」, 관계만 「북항2」. 셋이 서로 다르게 군다.", "⑳", "재현"),
    ("F", "없는 문서 링크에 표시가 없음", "<code>[[Nowhere]]</code>는 읽기 모드에서 보통 글과 똑같다. 오타인지 아직 안 만든 문서인지 알 수 없고, 거기서 바로 새 문서를 만들 길도 없다.", "㉓", "재현"),
    ("G", "지우기 확인 · 되돌리기가 제각각", "인포박스 행 · 각주의 휴지통은 누르는 즉시 사라진다(확인 · 되돌리기 없음, 재현). 관계의 휴지통도 같은 방식(코드에서 읽음). 섹션은 본문이 있을 때만 묻는다. 블록 지우기는 「반드시 확인」으로 정했으므로(시안 12) 위키도 맞출지.", "㉑", "재현"),
    ("H", "각주를 지워도 본문 번호가 남음", "각주 1을 지우면 본문의 <code>[^1]</code>은 그대로 남아 읽기에서 회색 [1]로 보인다(눌러도 반응 없음).", "㉒ ㉓", "재현"),
    ("I", "인포박스 행이 무겁다", "행 하나 = 입력칸 둘 + 「문서 연결」 + 위 · 아래 · 지우기. 행 셋이면 폰 한 화면을 다 쓴다. 넓은 화면 오른쪽 칸(320dp)에서는 「내용」 칸이 좁아 글이 잘린다.", "⑤ ⑱ ㉕", "재현"),
    ("J", "보이는 글을 다르게 하려면 손으로", "<code>[[문서 이름|보이는 글]]</code>은 직접 쳐야만 된다. 링크 버튼은 문서 이름만 넣고, 글자를 골라 둔 채 누르면 고른 글자를 덮어쓴다(그 글자를 보이는 글로 남기지 않음).", "—", "코드"),
    ("K", "만들기 입구 둘이 다르다", "개요의 시트: 장도 만들 수 있고 이름 + 소속(나라 › 세력 계층). 분류 페이지에서 열면 분류 막대 없이 그 분류로. 위키 목록의 대화상자: 장이 없고 한 줄 설명이 더 있고 소속은 평평한 목록. 만든 뒤에는 읽기 모드로 열려 연필을 한 번 더 눌러야 쓴다.", "② ③ ④", "재현"),
    ("L", "관계는 한쪽에서만 고침", "서윤에서 「하늬 · 동료」를 더하면 하늬 쪽엔 「이 문서를 가리키는 관계」로 보이지만 거기서는 고치거나 지울 수 없다. 관계 대화상자의 대상 목록은 높이가 낮아(220dp) 가나다 뒤쪽 문서는 여러 번 밀거나 찾기로.", "⑪", "재현"),
    ("M", "서식 · 소제목이 없음", "섹션 = 제목 + 평문 한 덩어리. 굵게 · 목록 · 섹션 안 소제목 · 인용이 없다(나무위키 「== ==」 하위 문단 같은 것). 늘릴지는 범위 결정 사항.", "—", "코드"),
]


def friction_table():
    head = ''.join(f'<th style="text-align: left; padding: 8px 12px; font-size: 12px; color: var(--ink2)">{h}</th>' for h in ("", "무엇이 불편한가", "어떻게 되는가", "화면", "근거"))
    rows = "".join(
        f'<tr><td style="padding: 12px; border-top: 1px solid var(--line); font: 700 18px/1 {SERIF}; color: var(--aVio); vertical-align: top">{k}</td>'
        f'<td style="padding: 12px; border-top: 1px solid var(--line); font-weight: 700; vertical-align: top; width: 240px">{t}</td>'
        f'<td style="padding: 12px; border-top: 1px solid var(--line); line-height: 1.6; vertical-align: top">{d}</td>'
        f'<td style="padding: 12px; border-top: 1px solid var(--line); white-space: nowrap; vertical-align: top; color: var(--ink2)">{s}</td>'
        f'<td style="padding: 12px; border-top: 1px solid var(--line); vertical-align: top">{tag(g)}</td></tr>'
        for k, t, d, s, g in FRICTIONS)
    return f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1640px"><tr>{head}</tr>{rows}</table>'


REFS = [
    ("위키백과 모바일 VisualEditor 도구 막대 개편(2019, 끝난 과제)", "작은 화면에서 「도구를 찾기 · 게시하는 법 · 되돌리는 법」이 어려웠다 → 도구를 한 막대에 모음. 시험 참가자 대부분은 편집 도구를 쉽게 찾았지만, 일부는 편집 모드와 읽기 모드를 헷갈렸다.", "B · C · G"),
    ("위키백과 안드로이드 앱 편집기", "글쇠판 바로 위에 내부 링크 · 틀 · 각주(출처) · 링크 미리보기 버튼 막대(이 막대가 일부 기기에서 안 뜨는 버그 보고로 확인).", "B · D"),
    ("Obsidian 모바일 1.16(2026-12-02)", "글쇠판 자리를 떠나지 않고 서식을 고친다 — 「Aa」에 제목 · 글자 서식 · 링크 · 각주 · 목록. 옆 버튼은 커서 이동 · 선택 · 줄 옮기기 판.", "B · D · M"),
    ("Notion 단축키 문서", "<code>[[</code> + 문서 이름으로 링크, 그 문서 이름을 바꾸면 링크도 따라 바뀐다(데스크톱 문서 기준, 모바일에서 같은지는 확인 못 함).", "C · E · J"),
    ("Obsidian 포럼", "이름을 바꾸면 링크를 고쳐 주는 기능이 있으나 iPad에서 두 번째 이름 바꾸기부터 안 고쳐졌다는 사용자 보고 — 이름 따라가기는 꼼꼼히 시험해야 하는 곳.", "E"),
    ("나무위키 모바일 편집", "공식 도움말에서 모바일 편집 방식(미리보기 · 문단 편집)을 찾지 못함 — 문단 문법(<code>== ==</code>, 문단 번호 ↔ 목차)만 확인.", "M"),
]


def refs_table():
    rows = "".join(f'<tr><td style="padding: 10px 12px; border-top: 1px solid var(--line); font-weight: 700; vertical-align: top; width: 300px">{a}</td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6">{b}</td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); color: var(--ink2); white-space: nowrap">{c}</td></tr>' for a, b, c in REFS)
    return f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1640px">{rows}</table>'


def build():
    W = 1762
    H = 9288  # 미리보기에서 잰 높이(9286)
    parts = [
        part("1", "만들기 — 입구 두 개",
             "개요(또는 분류 페이지)의 「+ 새 문서」는 아래에서 올라오는 시트, 위키 목록의 「+」는 가운데 대화상자. 이름만 넣으면 만들어지고 읽기 모드로 열린다.",
             shot("① 개요", "01-overview", "오른쪽 아래 「+ 새 문서」.")
             + shot("② 새 문서 시트", "02-sheet", "분류 막대(장 · 인물 · 국가 · …) + 이름 + 소속. 글쇠판이 바로 올라온다.")
             + shot("③ 위키 목록의 대화상자", "03-dialog", "장이 없고 「한 줄 설명」이 더 있다. 소속은 평평한 목록.")
             + shot("④ 만든 직후", "04-empty", "읽기 모드. 「편집 시작」 또는 위 막대 연필.")),
        part("2", "편집 모드 — 문서 전체가 입력칸으로",
             "연필 하나로 문서 전체가 편집 모드가 된다. 인포박스가 비었으면 분류별 기본 행(인물 = 나이 · 역할)이 들어간다. 섹션 · 각주 · 관계는 아래로 이어진다.",
             shot("⑤ 편집 첫 화면", "05-edit-top", "프로필 → 제목 → 한 줄 설명 → 태그 → 소속 → 인포박스. 본문은 아직 안 보인다.")
             + shot("⑥ 내려서 섹션", "06-edit-sections", "섹션 제목 + 본문 칸, 그 아래 링크 · 각주 · 위 · 아래 · 지우기. 이어서 섹션 추가 · 각주 · 관계.")
             + shot("⑦ 본문을 누르면", "07-keyboard", f"{bad('글쇠판이 링크 · 각주 버튼을 가린다.')} 자리 표시 글 「[[문서 이름]]은 링크, [^1]은 각주」가 유일한 안내.")),
        part("3", "링크 · 각주 넣기",
             "링크 버튼 → 문서 고르기(찾기 + 목록) → 커서 자리에 <code>[[이름]]</code>. 각주 버튼 → 커서 자리에 <code>[^번호]</code> + 맨 아래 빈 각주 칸.",
             shot("⑧ 링크할 문서", "08-link-picker", "분류 아이콘 · 이름 · 분류와 한 줄 설명. 만들지 않은 문서는 여기서 만들 수 없다.")
             + shot("⑨ 넣은 뒤", "09-inserted", f"본문에 <code>[[북항]][^1]</code> 그대로. {bad('각주 내용 칸은 맨 아래')}(「각주 1」).")
             + shot("⑩ 인포박스 「문서 연결」", "10-infobox-link", "같은 고르기 창 + 맨 위 「연결 없음」. 고르면 빈 「내용」 칸만 그 이름으로 채운다.")
             + shot("⑪ 관계 추가", "11-relation", "대상(라디오 목록) + 관계 이름 + 추천 칩 여섯. 목록이 낮아 아래쪽 문서는 여러 번 민다.")),
        part("4", "읽기 모드 — 결과",
             "링크는 남보라 글자 + 밑줄(누르는 동안 옅은 면), 각주는 위첨자 번호. 빈 인포박스 행 · 빈 각주는 숨긴다. 문서 메뉴는 노드에서 보기 · 프로필 · 분류 · 보관 · 지우기.",
             shot("⑫ 하늬 위쪽", "12-read-top", "머리(제목 · 한 줄 설명 · 소속 링크 · 태그) → 인포박스 → 섹션.")
             + shot("⑬ 아래쪽", "13-read-body", "섹션 · 각주 · 관계 · 「이 문서를 가리키는 관계」.")
             + shot("⑭ 각주를 누르면", "14-footnote-pop", "대화상자로 내용만. 각주 목록으로 가지는 않는다.")
             + shot("⑮ 문서 메뉴", "15-menu", "편집 연필과 따로. 분류 바꾸기는 여기서만(프로필은 편집 모드 맨 위 동그라미로도).")
             + shot("⑯ 프로필", "16-profile", "사진 / 아이콘 두 탭. 편집 모드 맨 위 동그라미로도 연다.")),
        part("5", "긴 문서를 고칠 때",
             "내용이 찬 문서(하늬)를 편집 모드로. 모든 칸이 입력칸이라 읽던 자리와 고칠 자리가 화면에서 멀어진다.",
             shot("⑰ 맨 위", "17-long-edit-1", "읽기에서 본 첫 화면과 모양이 전혀 다르다(태그는 쉼표 글, 소속은 펼침 칸).")
             + shot("⑱ 인포박스 · 섹션 1", "18-long-edit-2", "인포박스 행 셋 = 한 화면. 「연결: 북항」은 버튼 글자로만 보인다.")
             + shot("⑲ 섹션 2 · 각주", "19-long-edit-3", "본문의 기호가 날 글자. 각주 1 내용 칸은 그 아래.")),
        part("5′", "넓은 화면 — 한 칸일 때와 두 칸일 때",
             "두 칸은 이 화면이 받은 폭이 600dp 이상일 때만. 지금까지 확인해 온 펼친 폰 크기(2208×1840, 420dpi)는 프로젝트 패널이 늘 열려 있어 한 칸, 더 넓은 2560×1600(240dpi)에서 두 칸.",
             shot("㉖ 펼친 폰 크기 · 읽기(한 칸)", "26-wide-one-col-read", "패널 옆 칸이 600dp 미만 → 폰과 같은 한 줄 배치(인포박스 머리 띠 없음).", 790)
             + shot("㉗ 펼친 폰 크기 · 편집(한 칸)", "27-wide-one-col-edit", "편집도 한 칸 — 넓은 화면에서도 본문까지 멀다(A).", 790)
             + shot("㉔ 2560×1600 · 읽기(두 칸)", "24-two-pane-read", "오른쪽 칸에 인포박스 · 관계. 이때만 인포박스 머리 띠가 보인다.", 790)
             + shot("㉕ 2560×1600 · 편집(두 칸)", "25-two-pane-edit", "편집도 두 칸. 오른쪽 인포박스 「내용」 칸이 좁아 「등대선 「여름별」」이 잘린다.", 790)),
        part("6", "해 보고 확인한 문제",
             "에뮬레이터에서 직접 해 본 것. 시험용 문서 「서윤」은 찍은 뒤 지웠고, 「북항」 이름은 되돌렸다.",
             shot("⑳ 북항 → 북항2로 바꾼 뒤 하늬", "20-rename", f"{bad('본문 「북항」의 링크가 사라짐')}(그냥 글). 인포박스 「고향」은 옛 글자 「북항」, 관계는 「북항2」.")
             + shot("㉑ 인포박스 「나이」 휴지통", "21-row-deleted", f"{bad('묻지 않고 바로 사라짐')}, 되돌리기 없음.")
             + shot("㉒ 각주 1 휴지통", "22-note-deleted-edit", "각주 목록에서 사라졌지만 본문엔 <code>[^1]</code>이 남음. 본문 끝에 <code>[[Nowhere]]</code>(없는 문서)를 쳐 봄.")
             + shot("㉓ 읽기 모드", "23-note-deleted-read", f"{bad('회색 [1]')}(누를 수 없음), {bad('Nowhere는 보통 글')} — 없는 문서라는 표시 없음.")),
    ]
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("화면은 0.1.2.0 디버그 빌드를 에뮬레이터(폰 · 라이트)에서 그대로 찍은 것. 라이트/다크 단추는 보드 바탕만 바꾼다. 새 화면은 그리지 않았다.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">사용자 2026-12-08: 「위키식 문서 입력 인터페이스를 좀 수정하는 게 중요할 것 같은데, 현행 진행 방식에 대해서 좀 심층적으로 알려 줄래?」
  — 지금 문서가 어떻게 만들어지고 · 고쳐지고 · 저장되는지, 화면 뒤 규칙, 써 보며 걸리는 곳을 모았다. 맨 아래 「고르실 것」에서 먼저 고칠 곳을 골라 주시면 그것만 시안으로 그린다.
  {tag("재현")} = 에뮬레이터에서 해 봄 · {tag("코드")} = 코드에서 읽음(재현 안 함). 보라 점 {bad("")}= 불편한 곳.</p></div>
  <section style="display: flex; flex-direction: column; gap: 14px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">0 · 한눈에 — 문서 하나가 지나는 길</b>{flow_strip()}
    <span style="font-size: 13px; line-height: 1.6; color: var(--ink2)">문서 = 머리(제목 · 한 줄 설명 · 태그 · 소속 · 프로필) + 인포박스(항목 : 내용, 문서 연결 가능) + 번호 섹션(제목 + 평문 본문) + 각주 + 관계. 편집은 「읽기 ↔ 편집」 두 모드를 문서 단위로 오간다.</span>
  </section>
  {"".join(parts)}
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">7 · 화면 뒤의 규칙</b>{rules_table()}
  </section>
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">8 · 써 보며 걸리는 곳 (A–M)</b>
    <span style="font-size: 14px; color: var(--ink2)">화면 번호는 위 그림. 곁에서 본 것(위키 입력과 별개): 넓은 화면 프로젝트 패널의 「최근 위키 문서」가 길면 맨 아래 「설정」과 겹친다 — 따로 고칠 버그로 적어 둠.</span>
    {friction_table()}
  </section>
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">9 · 참고안 (방향만, 그림 없음) — research/wiki-input.md</b>{refs_table()}
  </section>
  <section style="display: flex; flex-direction: column; gap: 10px; padding: 20px 24px; border-radius: 20px; background: var(--tVio)">
    <b style="font: 700 22px/1.3 {SERIF}">고르실 것</b>
    <span style="font-size: 15px; line-height: 1.7">A–M 가운데 먼저 고칠 것을 골라 주세요(여럿 가능). 고른 것만 시안 → 확인 → 앱 순서로. 묶어 보면:
    <b>쓰는 자리</b>(A 본문까지 멀다 · B 버튼이 글쇠판에 가려짐 · D 각주 오가기 · I 인포박스 행) /
    <b>링크가 믿을 만하게</b>(C 편집 중 기호 · E 이름 바꾸면 끊김 · F 없는 문서 표시 · J 보이는 글) /
    <b>안전</b>(G 지우기 확인 · 되돌리기 · H 남는 각주 번호) /
    <b>입구 · 관계</b>(K 만들기 입구 둘 · L 관계 한쪽) /
    <b>범위 결정</b>(M 서식 · 소제목 — 기능을 늘리는 일이라 따로 묻기).</span>
  </section>
</div>
</div>"""
    logic = ("    const X = d ? " + json.dumps(DX | CD) + " : " + json.dumps(LX | CL) + ";\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';' };")
    write(OUT, NAME, page(TITLE, W, H, body, logic, extra_css="code { font-family: ui-monospace, Menlo, Consolas, monospace; font-size: .9em; letter-spacing: 0; padding: 0 2px; background: var(--sc); border-radius: 4px; }"))
    return NAME, (W, H)


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    print(json.dumps(dict([build()]), ensure_ascii=False))
