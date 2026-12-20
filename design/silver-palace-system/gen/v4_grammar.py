"""4판 — 문법 판. 게임 화면 세 곳 이상에서 되풀이되는 부품을 하나씩 견본으로 그리고, 아래에 나오는 게임 화면 · 횟수를 붙인다.

근거: research/sp-v4-whole-ui-grammar.md 2절 · 3절 · 4절(이미지를 직접 본 화면만). 게임 캡처 이미지는 넣지 않는다(© Elementa Games).
"""
from base import ic
from v4_kit import (top, band, pill, row, toast, num, dia, slot, empty, needle_x, guide, art)

CSS = r"""
/* ═════ 4판 · 문법 판 ═════ */
.v4g-card{width:300px;display:flex;flex-direction:column;gap:8px;margin:0}
.v4g-plate{position:relative;min-height:120px;padding:18px 16px;box-sizing:border-box;border-radius:6px;overflow:hidden;
  background:linear-gradient(180deg,#1b1c2a,#16171f);display:flex;flex-direction:column;justify-content:center;gap:10px}
.v4g-plate.ink{background:#111111}
.v4g-plate.lt{background:#F4F1EA}
.v4g-plate .v4-top{position:relative;top:auto;left:auto;right:auto;margin:0 -12px}
.v4g-cap{font-size:12.5px;line-height:1.5}
.v4g-cap b{display:block;font-size:13px;font-weight:600}
.v4g-cap .ev{display:block;color:var(--ink2);margin-top:2px}
.v4g-cap .ev em{font-style:normal;font-weight:600;color:var(--ink)}
.v4g-cap .use{display:block;color:var(--ink2);margin-top:2px}
.v4g-cap .no{display:inline-block;font-size:11px;border:1px solid var(--ln);border-radius:3px;padding:0 5px;margin-left:6px;color:var(--ink2);font-weight:400}
.v4g-sw{display:flex;gap:6px}
.v4g-sw span{flex:1;height:58px;border-radius:4px;display:flex;align-items:flex-end;padding:5px 6px;font-size:9.5px;line-height:1.3;box-sizing:border-box}
.v4g-chips{display:flex;flex-wrap:wrap;gap:12px 18px;margin:10px 0 4px}
.v4g-chip{display:flex;align-items:center;gap:8px;font-size:12.5px;line-height:1.35}
.v4g-chip i{width:34px;height:34px;border-radius:4px;flex:none;box-shadow:inset 0 0 0 1px rgba(0,0,0,.12)}
.v4g-chip small{display:block;color:var(--ink2);font-size:11.5px}
.v4g-mini{position:relative;height:150px;margin:0 -16px -18px;overflow:hidden}
"""


def card(plate, name, ev, n, use="", plate_cls="", unused=False):
    """견본 한 칸: 판 + 이름 + 「나오는 게임 화면 · 횟수」."""
    no = '<span class="no">쓰지 않음</span>' if unused else ""
    p = f'<div class="v4g-plate v4-v{" " + plate_cls if plate_cls else ""}">{plate}</div>' if plate else ""
    u = f'<span class="use">앱 자리 · {use}</span>' if use else ""
    return (f'<figure class="v4g-card">{p}<figcaption class="v4g-cap"><b>{name}{no}</b>'
            f'<span class="ev">나오는 게임 화면 · {ev} — <em>{n}</em></span>{u}</figcaption></figure>')


def items():
    out = []
    out.append(card(top("2장 · 연회 다음 날", small="은빛 궁전의 밤", lead="back", right=("more",)),
                    "2단 머리 — 작은 회색 세리프 상위 이름 위 · 흰 세리프 지금 이름 아래, 앞에 아이콘 칸",
                    "설정 · 단서판 · 일정 · 캐릭터 · 의뢰", "5곳", "모든 화면 위 막대(오른쪽 아이콘은 앱 그대로)"))
    out.append(card(band("새 프로젝트") + '<span style="font-size:11px;color:var(--v4-t2)">제목 글자 뒤를 한 번 그은 남청 띠 — 왼쪽 진하고 오른쪽으로 옅게</span>',
                    "남청 붓질 띠 제목",
                    "확인 창 · 도움말 창 · 위험 레이더 도움말 · 모티브 소제목 · 의뢰 상세 제목", "5곳", "시트 · 확인 창 · 큰 구역 제목"))
    out.append(card('<div class="v4-pills">' + pill("만들기", "pr") + pill("취소") + pill("영구 삭제", "dg") + "</div>",
                    "양 끝 뾰족한 육각 알약 — 주 아이보리(안쪽 마름모 점) · 보조 먹 가는 테 · 위험 먹 + 붉은 글",
                    "뽑기 단추 · 관찰 「Record Evidence」 · 「End Inspection」 · 의뢰 「추적 취소」 · 확인 창", "5곳", "모든 단추. 높이 38px(48dp)"))
    sel = ('<div style="display:flex;gap:12px;align-items:flex-start">'
           f'<span style="width:58px;border:1px solid var(--v4-ln)">{art("palace", 58, 77)}</span>'
           f'<span class="v4-gold" style="width:58px;border:1px solid transparent;outline:0;box-shadow:0 0 0 1px var(--v4-gold)">{art("letters", 58, 77)}</span>'
           f'<span style="width:58px;border:1px solid var(--v4-ln)">{art("archive", 58, 77)}</span></div>')
    out.append(card(sel, "고른 것 = 가는 금 테",
                    "대화 선택지 · 단서판 빈 칸 · 뽑기 지금 배너 · 캐릭터 초상 줄 · 탭 줄 지금 칸", "5곳 이상", "고른 항목 · 고른 블록(앱 mark 금 #C2AE98)"))
    cur = ('<div class="v4-rows flat">' + row("사무소", icon="hour") + row("서재", icon="book", end="진행 중 3", cls="v4-cur")
           + row("조사 수첩", icon="book") + "</div>")
    out.append(card(cur, "지금 항목 = 남청 판 + 세로 띠",
                    "의뢰 목록(▶ + 남청 띠) · 캐릭터 레일 남청 빛 꼬리 · 일정 훈련 탭 지금 칸 · 상점 지금 탭", "4곳", "패널 · 목록의 지금 항목(앱 보라 막대 자리)"))
    out.append(card(toast("「동쪽 회랑의 편지」를 보관했어요", "되돌리기", cls="static"),
                    "괘선 사이 알림 — 위 · 아래 가는 선 + 선 가운데 작은 마름모",
                    "토스트 · 「Connecting」 · 관찰 근접 안내 · 사고 공간 조사 프롬프트", "4곳", "토스트(스낵바) · 짧은 안내"))
    out.append(card(guide("표지를 길게 누르면 보관 · 내보내기 메뉴가 열려요."),
                    "금 테 안내 판 + 끝 덩굴",
                    "단서판 튜토리얼 · 뽑기 안내 · 기능 열림 알림 · 위험 레이더 도움말", "4곳", "처음 쓰는 기능 안내 한 곳에만(견본 문구는 예시)"))
    nums = ('<div style="display:flex;align-items:flex-end;gap:22px">'
            f'<span><span style="display:block;font-size:9.5px;color:var(--v4-t2);margin-bottom:4px">원고</span>{num(3)}<span style="font-size:11px;color:var(--v4-t2);margin-left:3px">장</span></span>'
            f'<span><span style="display:block;font-size:9.5px;color:var(--v4-t2);margin-bottom:4px">찾은 단서</span>{num(7, 12)}</span></div>')
    out.append(card(nums, "큰 가는 세리프 숫자 · 분수(숫자는 금)",
                    "메뉴 평판 「8」 · 조사 「3/3」 · 일정 「100」 · 부동산 「8」 · 캐릭터 「1/20」 · 기억 금고 「7/57」 · 단계 카드", "7곳", "개수 · 진행(장 수 · 블록 수 · 순번)"))
    out.append(card(dia(["원고 3장 · 위키 12", "마지막으로 쓴 곳 — 2장 · 연회 다음 날"]),
                    "◆ 마름모 글머리", "조사 목록 · 일정 「◆ Progress」 · 확률 창 · 의뢰 「◆ 할 일」", "4곳", "요약 줄 · 다음 할 일"))
    paper = ('<div class="v4-paper"><div class="hd">에드먼드 그레이</div><div class="bd">은빛 궁전의 집사. 식기장 열쇠를 늘 허리춤에 지닌다. '
             '연회 다음 날 아침 가장 먼저 식당에 들어간 사람.</div></div>')
    out.append(card(paper, "읽는 것은 아이보리 종이 — 짙은 머리 띠 + 밝은 몸",
                    "뽑기 기록 창 · 확률 창 · 상점 상품 카드 · 신문", "4곳", "위키 문서 본문 · 긴 목록 창(서재에는 쓰지 않음)"))
    rows = ('<div>' + row("글자 크기", end="보통", icon="type") + row("화면 밝기", end="기기 설정 따름", icon="sun") + "</div>")
    out.append(card(rows, "짙은 반투명 행 + 1px 회색 테, 글은 산세리프",
                    "설정 행 · 대화 선택지 · 의뢰 상세 판", "3곳", "목록 줄 · 설정 행 · 메뉴 줄"))
    out.append(card('<div style="display:flex;gap:12px;align-items:center">' + slot(58, 77)
                    + '<span style="font-size:11px;color:var(--v4-t2)">가는 선 사각 + 가운데 「+」</span></div>',
                    "빈 칸 = 가는 선 사각 · 원 + 가운데 「+」",
                    "단서판 빈 칸 · 신문 기사 자리 · 파트너 편성 · 가상 실험", "4곳", "새로 만들기 칸 · 빈 자리(서재에는 앱에 칸이 없어 쓰지 않음)"))
    tabs = ('<div class="v4-tabs"><span class="on">' + ic("book", 17, 1.4) + "</span><span>" + ic("wiki", 17, 1.4)
            + "</span><span>" + ic("people", 17, 1.4) + "</span><span>" + ic("place", 17, 1.4) + "</span></div>")
    out.append(card(tabs, "아이콘 탭 줄, 지금 = 금 고리", "설정 · 의뢰 · 캐릭터 초상 줄", "3곳", "분류 칩 줄 · 넓은 화면 레일"))
    xs = ('<div style="display:flex;align-items:center;gap:16px"><span class="v4-x">' + needle_x(24) + '</span><span class="v4-x">'
          + needle_x(18) + '</span><span style="font-size:11px;color:var(--v4-t2)">가늘고 뾰족한 두 바늘 + 가운데 작은 별빛</span></div>')
    out.append(card(xs, "바늘 ✕ — 닫기 · 취소 아이콘", "설정 기록 「모든 화면 · 창의 닫기」 — 단서판 · 저장소 패널 · 확인 창", "3곳 이상", "닫기 · 취소 아이콘"))
    dlg = ('<div class="v4-pn" style="position:relative;padding:14px 14px 10px">' + band("「실버리움 연구 노트」를<br>삭제할까요?", sm=True)
           + '<p class="d">되돌릴 수 없어요.</p><div class="v4-acts">' + pill("취소") + pill("영구 삭제", "dg") + "</div></div>")
    out.append(card(dlg, "시트 · 확인 창 판 — 남흑 판 + 1px 회색 테 + 붓질 띠 제목(위 부품들의 조합)",
                    "확인 창 · 도움말 창 · 의뢰 상세 판 — 따로 센 부품이 아니라 붓질 띠(5곳) · 남흑 판(5곳) · 알약(5곳)을 한 판에 모은 것", "조합", "바텀 시트 · 확인 창 · 메뉴 · 서랍"))
    sw = ('<div class="v4g-sw">'
          '<span style="background:linear-gradient(180deg,#1b1c2a,#16171f);color:#eee;box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)">남흑<br>#1b1c2a</span>'
          '<span style="background:#111111;color:#eee;box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)">먹<br>#111111</span>'
          '<span style="background:#F4F1EA;color:#202020;box-shadow:inset 0 0 0 1px rgba(0,0,0,.12)">밝게<br>#F4F1EA</span></div>')
    out.append(card(sw, "바탕 — 남흑(게임) / 먹(지금 앱) · 밝게는 아이보리 종이",
                    "설정 밤하늘 · 확인 창 판 · 의뢰 상세 판 · 캐릭터 · 메서드 판 · 편지 책상", "5곳", "앱 바탕 — 정해 주실 것 1", plate_cls="ink"))
    out.append(card('<div style="padding:4px 0">' + empty("book", "첫 세계를 만들어 보세요", "가는 선 아이콘 하나 + 명조 한 줄 + 다음 안내") + "</div>",
                    "빈 화면 — 가는 선 아이콘 + 명조 한 줄 + 다음 안내", "신문 「소식 없음」", "1곳(유일한 실례)", "빈 서재 · 빈 목록 — 세 곳 기준에 못 미쳐 「참고」로만"))
    out.append(card("", "붉은 점 · 「New」 꼬리표", "메뉴 · 캐릭터 · 단축 아이콘 · 일정 탭", "4곳",
                    "앱에 「새 것」 개념이 거의 없어 쓰지 않음", unused=True))
    return out


ONE_SCREEN = [
    ("숯빛 판 · 찢긴 종이 카드 · 흰 테 사진 · 양 끝 원 점선 · 장미창 무늬", "단서판", "추리 보드만"),
    ("황동 진열장 막대 · 정사각 타일 · 「MENU」 스워시 로고", "메인 메뉴", "사무소(홈) 후보 — 진열장 막대는 「독 없음」 규칙과 부딪힘"),
    ("이름 | 역할: 대사 자막(이름 금빛) · 오른쪽 세로 선택지", "대화", "원고"),
    ("라일락 단색 · 흰 윤곽 선화", "사고 공간 · 관찰", "찾기 · 집중 모드 후보(지금 범위 밖이면 안 씀)"),
    ("원형 아이콘 세로 레일 + 남청 빛 꼬리", "캐릭터", "펼친 화면 패널 후보"),
    ("체스판 · 콜라주 포스터", "도시 업무", "쓰지 않음"),
    ("톱니 반원 판 · 별자리 노드", "메서드 · 사이키", "쓰지 않음"),
    ("리볼버 · 유리 깨짐", "뽑기 · 새 파트너", "쓰지 않음"),
]

COLORS = [
    ("#283152", "#ECEEF7", "linkContainer", "남청 붓질 띠 · 지금 항목 판"),
    ("#3A4A8C", "#8FB2F2", "linkOnBand", "붓질 띠의 진한 쪽(표 4절은 link — 밝게에서 글이 묻혀 linkOnBand)"),
    ("#8FB2F2", "#3A4A8C", "link", "지금 항목 세로 막대"),
    ("#C2AE98", "#76685A", "mark", "고른 것 금 테 · 큰 숫자"),
    ("#A08F7C", "#A08F7C", "markLine", "「쓰는 중」 점 테(앱 그대로)"),
    ("#F4F1EA", "#F4F1EA", "markContainer(밝음)", "아이보리 주 단추 · 읽는 종이 · 밝게 바탕"),
    ("#C4B8F4", "#4B3AA6", "accent", "보라 — 키 아트 · 사고 공간 한 점(4판 견본에는 안 씀)"),
    ("#111111", "#f9f9f9", "background", "먹 바탕(지금 앱) — 4판 밝게는 아이보리 #F4F1EA"),
    ("#1b1c2a", "#1b1c2a", "— (토큰 없음)", "남흑 바탕(어두움만, #1b1c2a→#16171f 세로) — 정해 주실 것 1"),
]


def notes():
    t3 = ('<table class="v4-t"><tr><th>부품</th><th>게임 화면</th><th>앱 자리</th></tr>'
          + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in ONE_SCREEN) + "</table>")
    chips = '<div class="v4g-chips">' + "".join(
        f'<span class="v4g-chip"><i style="background:linear-gradient(135deg,{d} 50%,{l} 50%)"></i>'
        f'<span><b>{name}</b> {d}{" / " + l if l != d else ""}<small>{role}</small></span></span>'
        for d, l, name, role in COLORS) + "</div>"
    return ('<h3 style="margin-top:28px">한 화면 부품 — 그 기능의 앱 화면에만</h3>'
            '<p class="note v4-ref">아래는 게임에서 한 화면에만 나오는 부품이다. 앱 전체 문법에는 넣지 않고, 맞는 앱 화면 하나에만 쓰거나 쓰지 않는다. 3판은 첫 줄(단서판)을 모든 화면에 덮었다.</p>'
            + t3
            + '<h3 style="margin-top:28px">색 — 앱 토큰(새 색을 더하지 않음)</h3>'
            '<p class="note v4-ref">칩 왼쪽 위 = 어두움, 오른쪽 아래 = 밝음. 금은 「고른 것 테 · 숫자」에만, 남청은 「붓질 띠 · 지금 항목」에만 쓴다. 넓은 면은 남흑 또는 먹.</p>'
            + chips
            + '<p class="note v4-ref"><b>출처</b> · research/sp-v4-whole-ui-grammar.md(2026-12-21) — 화면 묘사는 research/sp-gap-fill-browser.md 1.1–1.18(이미지 직접 열람)과 sp-visual-survey.md 영상 프레임. '
              '캡처 이미지는 저장소 · 아티팩트에 넣지 않았다(© Elementa Games). 위험 글 색은 앱 테마에 error 토큰이 없어 Material 3 기본값(#F2B8B5 / #B3261E)을 썼다.</p>')


SECTIONS = [
    {"id": "v4-grammar", "nav": "문법 판", "title": "문법 판 — 게임 화면 세 곳 이상에서 되풀이되는 부품만",
     "lede": "4판 방법 1 · 게임 화면 18곳(설정 · 확인 창 · 일정 · 의뢰 · 캐릭터 · 대화 · 관찰 · 뽑기 · 상점 · 신문 · 단서판 …)을 대조해, 서로 다른 화면 세 곳 이상에서 되풀이되는 부품만 앱 전체의 문법으로 쓴다.<br>"
             "4판 방법 2 · 한 화면에만 나오는 부품(단서판의 찢긴 종이 · 메인 메뉴 황동 막대 …)은 그 기능의 앱 화면에만 두거나 쓰지 않는다. 견본마다 아래에 「나오는 게임 화면 · 횟수」를 붙였다.",
     "items": items(),
     "notes": notes()},
]
