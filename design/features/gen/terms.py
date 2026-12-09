"""18 · 설정 › 용어 · 말투 — 배치 · 처음 기본값 · 남은 용어 고르기 (확인 대기).

사용자 2026-12-09: antigravity 제안(notes/terminology-proposal.md) 확정 방향 — ① 화면 문구만 바꿈(저장 값 그대로)
② 낫표 「…」 유지 ③ 용어 1안(표준) · 2-소프트(탐정) · 2-풀(탐정 몰입) × 말투 조수체 · 탐정 독백체를 모두 설정으로.
「설정 화면 배치 시안이랑 최초 기본값 확인한 다음 반영」.
참고안: research/terminology-settings.md
- 여럿 중 하나는 목록에 라디오를 늘어놓지 않고 하위 화면으로, 목록 행에는 지금 값 — Android 설정 패턴 · AOSP 설정 가이드
- 고르는 즉시 위쪽 미리보기가 바뀜 — Apple Books 테마 및 설정, Discord 모양(차이가 큰 문장으로 보이기)
- 재미용 말투를 깊이 숨기지 않고 지금 값이 늘 보이게 — Facebook 해적 영어 사례
미리보기 문장은 아래 TERMS × TONES를 조합해 만든다(앱의 LocalAppCopy 설계와 같은 방식 — 조사 「이/가 · 을/를 · 와/과 · 으로/로」도 함께).
실행: design/features 에서 `python3 gen/terms.py project`
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from flow import btn, screen, topbar, seg  # noqa: E402
from lib import page, toolstrip, ic, IC, SANS, SERIF, write  # noqa: E402
from accents import LX, DX  # noqa: E402
from home import CL, CD, PLAN_NA  # noqa: E402
from panels import lib_panel, lib_body  # noqa: E402
from wikiblocks import note, part  # noqa: E402

IC.setdefault("note", '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h5"/>')
IC.setdefault("quote", '<path d="M5 6h14v10H9l-4 4z"/><path d="M9 10h6M9 13h4"/>')
IC.setdefault("appicon", '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M9 15l3-7 3 7"/>')

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"
NAME = "pages/Terms.dc.html"
TITLE = "18 · 설정 › 용어 · 말투 · 배치 두 안 · 처음 기본값 · 남은 용어 고르기 (확정 · 가 · 탐정 · 조수체)"

# ───────── 용어 사전(화면에만 쓰는 이름). 조작어(검색 · 삭제 · 편집 · 키보드)는 셋 다 같다 ─────────
TERMS = {
    "std": dict(name="표준", project="프로젝트", ms="원고", wiki="위키", nodes="노드", notes="조사 노트", noteMap="노드 노트",
                memo="메모", hidden="숨긴 항목", fav="즐겨찾기", archive="보관", when="시기", timeline="연표", related="관련 사건",
                callout="메모 · 주의 · 미정"),
    "soft": dict(name="탐정", project="프로젝트", ms="원고", wiki="위키", nodes="추리 보드", notes="조사 수첩", noteMap="단서 보드",
                 memo="단서", hidden="기밀 서고", fav="즐겨찾기", archive="보관", when="시점", timeline="사건 연표", related="연루된 사건",
                 callout="비망록 · 주의 · 미확인"),
    "full": dict(name="탐정 몰입", project="사건부", ms="사건 기록", wiki="자료실", nodes="추리 보드", notes="조사 수첩", noteMap="단서 보드",
                 memo="단서", hidden="기밀 서고", fav="핵심 표시", archive="종결", when="시점", timeline="사건 연표", related="연루된 사건",
                 callout="비망록 · 주의 · 미확인"),
}
TONE_NAME = {"a": "조수체", "m": "탐정 독백체"}

# 말투별 문장 틀. {키} = 용어, {키|이} = 용어 + 맞는 조사(이/가 · 을/를 · 은/는 · 와/과 · 으로/로).
TONES = {
    "a": dict(emptyT="아직 모아 둔 {memo|이} 없어요",
              emptyB="{project|로} 넣기 전의 자료를 적어 두는 곳이에요. 아래 「{memo} 적기」를 누르거나 다른 앱에서 공유해 보세요.",
              delT="「유리등 항로」를 삭제할까요?",
              delB="{project} 안의 {ms|와} {wiki} 문서가 모두 영구 삭제돼요. 되돌릴 수 없어요.",
              lock="{hidden|이} 잠겨 있어요. 지문 · 얼굴이나 기기 PIN으로 열어요.",
              snack="「하늬」를 {archive}했어요"),
    "m": dict(emptyT="{notes|이} 아직 비어 있군.",
              emptyB="{project|로} 넣기 전의 자료를 잠시 적어 두는 곳. 아래 「{memo} 적기」를 누르거나 다른 앱에서 넘겨 보자.",
              delT="「유리등 항로」를 삭제할까?",
              delB="{project} 안의 {ms|와} {wiki} 문서가 모두 사라진다. 되돌릴 수 없다.",
              lock="{hidden|이} 잠겨 있다. 지문 · 얼굴이나 기기 PIN으로 풀자.",
              snack="「하늬」를 {archive}했다."),
}
JOSA = {"이": ("이", "가"), "을": ("을", "를"), "은": ("은", "는"), "와": ("과", "와"), "로": ("으로", "로")}


def batchim(word):
    c = ord(word[-1]) - 0xAC00
    return -1 if not 0 <= c <= 11171 else c % 28   # 0 = 받침 없음, 8 = ㄹ


def fill(tpl, t):
    def rep(m):
        w = t[m.group(1)]
        j = m.group(2)
        if not j:
            return w
        b = batchim(w)
        has = b > 0 and not (j == "로" and b == 8)
        return w + JOSA[j][0 if has else 1]
    return re.sub(r"\{(\w+)(?:\|(\S))?\}", rep, tpl)


def copy(term, tone):
    t = TERMS[term]
    return {k: fill(v, t) for k, v in TONES[tone].items()} | {
        "label": f'{t["name"]} · {TONE_NAME[tone]}',
        "crumb": f'{t["project"]} 개요 › {t["wiki"]} › 사건 › {t["timeline"]}',
        **{k: t[k] for k in ("notes", "hidden", "fav", "nodes", "memo", "when", "callout")}}


ALL = {f"{a}_{b}": copy(a, b) for a in TERMS for b in TONES}
# 파이썬 · JS가 같은 결과를 내는지 한 번 봐 둔다.
assert ALL["soft_a"]["emptyT"] == "아직 모아 둔 단서가 없어요"
assert ALL["soft_m"]["emptyT"] == "조사 수첩이 아직 비어 있군."
assert ALL["std_a"]["emptyB"].startswith("프로젝트로 ") and ALL["full_a"]["emptyB"].startswith("사건부로 ")
assert ALL["full_a"]["delB"].startswith("사건부 안의 사건 기록과 자료실")


def H(path):
    return "{{ " + path + " }}"


# ───────── 공통 조각 ─────────
def sec_label(t):
    return f'<span style="display: block; padding: 18px 20px 6px; font-size: 13px; font-weight: 700; color: var(--aVio)">{t}</span>'


def hair(pad="0 20px"):
    return f'<div style="margin: 6px 0; padding: {pad}"><div style="height: 1px; background: var(--line)"></div></div>'


def list_row(icon, title, sub, chevron=True, hl=False, sub_bind=None):
    s = "background: var(--tVio); box-shadow: inset 0 0 0 2px var(--aVio);" if hl else ""
    sb = H(sub_bind) if sub_bind else sub
    return (f'<div style="min-height: 64px; display: flex; align-items: center; gap: 16px; padding: 8px 20px; {s}">'
            f'<span style="color: var(--ink2); display: inline-flex">{ic(icon, 22)}</span>'
            f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 16px">{title}</span>'
            f'<span style="font-size: 13px; color: var(--ink2)">{sb}</span></span>'
            + (f'<span style="color: var(--ink2)">{ic("chevr", 20)}</span>' if chevron else "") + '</div>')


def theme_grid():
    cards = "".join(f'<span style="flex: 1; display: flex; flex-direction: column; gap: 6px; padding: 8px; border-radius: 14px; '
                    f'{"background: var(--tVio); box-shadow: inset 0 0 0 2px var(--aVio);" if on else "box-shadow: inset 0 0 0 1px var(--line);"}">'
                    f'<span style="height: 44px; border-radius: 8px; background: {bg}; display: flex; align-items: flex-end; padding: 6px; box-sizing: border-box; gap: 4px">'
                    f'<span style="width: 14px; height: 14px; border-radius: 999px; background: {a}"></span><span style="flex: 1; height: 6px; border-radius: 3px; background: {b}"></span></span>'
                    f'<span style="font-size: 12px; font-weight: 600">{t}</span></span>'
                    for t, bg, a, b, on in (("라일락 레이븐", "var(--swLrBg)", "var(--swLrAct)", "var(--swLrBand)", True),
                                            ("남빛 밤", "var(--swNvBg)", "var(--swNvAct)", "var(--swNvBand)", False),
                                            ("먹", "var(--swMiBg)", "var(--swMiAct)", "var(--swMiBand)", False)))
    return f'<div style="display: flex; gap: 8px; padding: 4px 20px">{cards}</div>'


def settings_head():
    return (topbar("설정", back="서재")
            + sec_label("밝기") + f'<div style="padding: 0 20px">{seg(["시스템 따라", "라이트", "다크"], "시스템 따라", h=40)}</div>'
            + sec_label("테마") + theme_grid()
            + f'<span style="display: block; padding: 8px 20px; font-size: 14px; font-weight: 600; color: var(--aVio)">파일에서 테마 불러오기</span>')


def info_tail():
    return (hair() + sec_label("정보") + list_row("fnote", "Civilight Pro", "버전 0.3.0.0", chevron=False))


# ───────── 1 · 배치 ─────────
def a_main():
    """가: 테마 아래 한 줄 → 하위 화면. 보조 글 = 지금 값(하위 화면에서 고르면 같이 바뀜)."""
    body = (settings_head() + hair()
            + list_row("appicon", "앱 아이콘", "펜촉 불꽃 · 단색")
            + list_row("quote", "용어 · 말투", "", hl=True, sub_bind="cur.label")
            + info_tail())
    return screen(f'<div style="flex: 1; min-height: 0; overflow: hidden">{body}</div>')


def b_inline():
    """나: 설정 목록 안에서 바로 두 줄 고르기 + 한 줄 예시."""
    box = (f'<div style="padding: 4px 20px 8px; display: flex; flex-direction: column; gap: 10px">'
           f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2)">용어</span>{seg(["표준", "탐정", "탐정 몰입"], "탐정", h=40)}'
           f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2)">말투</span>{seg(["조수체", "탐정 독백체"], "조수체", h=40)}'
           f'<span style="padding: 10px 12px; border-radius: 12px; background: var(--sc); font-size: 13px; line-height: 1.5; color: var(--ink2)">'
           f'예: <b style="color: var(--ink)">{ALL["soft_a"]["emptyT"]}</b> · 서재 패널 「{ALL["soft_a"]["notes"]}」 「{ALL["soft_a"]["hidden"]}」</span></div>')
    body = (settings_head() + hair() + list_row("appicon", "앱 아이콘", "펜촉 불꽃 · 단색") + hair()
            + sec_label("용어 · 말투") + box + info_tail())
    return screen(f'<div style="flex: 1; min-height: 0; overflow: hidden">{body}</div>'
                  + note("나: 고르기는 한 번에 되지만 「탐정」이 무엇을 바꾸는지 보이지 않는다. 예시 한 줄로는 차이가 작아 보임(Discord 사용자 의견과 같은 문제).", 690))


# ───────── 2 · 하위 화면(눌러 볼 수 있음) ─────────
def preview_card():
    panel_names = "".join(f'<span style="padding: 4px 10px; border-radius: 999px; background: rgba(255,255,255,.08); font-size: 12px">{H(k)}</span>'
                          for k in ("'서재'", "cur.fav", "cur.notes", "cur.hidden"))
    panel_names = panel_names.replace(H("'서재'"), "서재")
    return (f'<div aria-live="polite" style="margin: 4px 16px 0; border-radius: 18px; border: 1px solid var(--line); background: var(--surf); overflow: hidden">'
            # 서재 패널 줄(반대 색 띠)
            f'<div style="background: var(--inv); color: var(--onInv); padding: 10px 12px; display: flex; flex-direction: column; gap: 6px">'
            f'<span style="font: 600 10px/1 {SERIF}; letter-spacing: .24em; color: var(--aGoldB)">서재 패널</span>'
            f'<div style="display: flex; flex-wrap: wrap; gap: 6px">{panel_names}</div></div>'
            # 빈 화면
            f'<div style="padding: 12px 14px 10px; display: flex; flex-direction: column; gap: 4px; border-bottom: 1px solid var(--line)">'
            f'<b style="font: 700 15px/1.4 {SERIF}">{H("cur.emptyT")}</b>'
            f'<span style="font-size: 12px; line-height: 1.55; color: var(--ink2)">{H("cur.emptyB")}</span></div>'
            # 확인 창
            f'<div style="padding: 10px 14px; display: flex; flex-direction: column; gap: 4px; border-bottom: 1px solid var(--line)">'
            f'<b style="font-size: 14px">{H("cur.delT")}</b><span style="font-size: 12px; line-height: 1.55; color: var(--ink2)">{H("cur.delB")}</span>'
            f'<span style="align-self: flex-end; display: flex; gap: 16px; font-size: 13px; font-weight: 600"><span>취소</span><span style="color: var(--err, #B3261E)">삭제</span></span></div>'
            # 길 표시 + 스낵바
            f'<div style="padding: 8px 14px 12px; display: flex; flex-direction: column; gap: 8px">'
            f'<span style="font-size: 11px; color: var(--ink2)">{H("cur.crumb")}</span>'
            f'<span style="padding: 8px 12px; border-radius: 8px; background: var(--inv); color: var(--onInv); font-size: 12px">{H("cur.snack")}</span></div></div>')


def radio(key, title, sub, sample, group):
    dot = (f'<span style="flex: none; width: 20px; height: 20px; border-radius: 999px; box-sizing: border-box; margin-top: 2px; {H("rd." + key)}"></span>')
    return (f'<button type="button" role="radio" aria-checked="{H("ck." + key)}" onClick="{H("pick_" + key)}" '
            f'style="width: 100%; text-align: left; border: 0; border-radius: 14px; padding: 10px 12px; display: flex; gap: 12px; {H("bg." + key)}">'
            f'{dot}<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">'
            f'<span style="font-size: 15px; font-weight: 700">{title}</span>'
            f'<span style="font-size: 12px; color: var(--ink2)">{sub}</span>'
            f'<span style="font-size: 12px; color: var(--ink)">{sample}</span></span></button>')


def sub_screen():
    t = TERMS
    terms = (radio("std", "표준", "누구나 아는 앱 말", f'{t["std"]["nodes"]} · {t["std"]["notes"]} · {t["std"]["hidden"]} · {t["std"]["when"]}', "t")
             + radio("soft", "탐정", "공간 · 기록 이름만 탐정물처럼", f'{t["soft"]["nodes"]} · {t["soft"]["notes"]} · {t["soft"]["hidden"]} · {t["soft"]["when"]}', "t")
             + radio("full", "탐정 몰입", "프로젝트 · 원고 · 위키 이름까지", f'{t["full"]["project"]} · {t["full"]["ms"]} · {t["full"]["wiki"]} · {t["full"]["archive"]}', "t"))
    tones = (radio("a", "조수체", "~해요 · 곁에서 돕는 말투", "「아직 모아 둔 단서가 없어요」", "v")
             + radio("m", "탐정 독백체", "~할까? · ~해 보자 · 담백한 혼잣말", "「조사 수첩이 아직 비어 있군.」", "v"))
    body = (topbar("용어 · 말투", back="설정") + preview_card()
            + f'<div role="radiogroup" aria-label="용어" style="padding: 0 12px">{sec_label("용어").replace("padding: 18px 20px 6px", "padding: 14px 8px 4px")}{terms}</div>'
            + f'<div role="radiogroup" aria-label="말투" style="padding: 0 12px">{sec_label("말투").replace("padding: 18px 20px 6px", "padding: 10px 8px 4px")}{tones}</div>'
            + f'<span style="display: block; padding: 10px 20px 0; font-size: 12px; line-height: 1.55; color: var(--ink2)">버튼 이름(검색 · 삭제 · 편집 · 취소)은 어느 쪽이든 같아요. '
              f'바꿔도 프로젝트 파일과 저장된 이름은 그대로 — 화면 글자만 바뀌어요.</span>')
    return screen(f'<div style="flex: 1; min-height: 0; overflow: hidden; display: flex; flex-direction: column">{body}</div>', h=980)


def legend():
    rows = "".join(f'<tr><td style="padding: 6px 10px; border-top: 1px solid var(--line); color: var(--ink2); white-space: nowrap">{lb}</td>'
                   + "".join(f'<td style="padding: 6px 10px; border-top: 1px solid var(--line)">{TERMS[k][key]}</td>' for k in TERMS) + '</tr>'
                   for lb, key in (("프로젝트", "project"), ("원고", "ms"), ("위키", "wiki"), ("노드", "nodes"), ("조사 노트", "notes"), ("노드 노트", "noteMap"),
                                   ("메모(조사 노트)", "memo"), ("가린 항목", "hidden"), ("즐겨찾기", "fav"), ("보관", "archive"), ("때", "when"),
                                   ("연표", "timeline"), ("이 문서가 나오는 사건", "related"), ("콜아웃", "callout")))
    head = "".join(f'<th style="padding: 6px 10px; text-align: left">{TERMS[k]["name"]}</th>' for k in TERMS)
    return (f'<div style="display: flex; flex-direction: column; gap: 8px; width: 560px">'
            f'<table style="border-collapse: collapse; font-size: 13px; background: var(--surf); border-radius: 12px; overflow: hidden">'
            f'<tr><th style="padding: 6px 10px; text-align: left; color: var(--ink2)">지금</th>{head}</tr>{rows}</table>'
            f'<span style="font-size: 12px; line-height: 1.55; color: var(--ink2)">조작어는 셋 다 표준: 글쇠판 → 키보드, 찾기 → 검색, 지우기 → 삭제, 고치기 · 바꾸기 → 편집 · 수정 · 변경, 그 밖 → 기타 등(제안서 1안 표). '
            f'공통 정비(말투 섞임 · 남은 「지도」 · 이중 부정 · 분류 안내에 빠진 사건)는 고른 값과 상관없이 모두 고친다.</span></div>')


# ───────── 3 · 처음 기본값 ─────────
def panel_as(term):
    t = TERMS[term]
    out = re.sub(r'<div style="min-height: 44px; margin: 4px 16px; border: 1.5px dashed[^>]*>[^<]*</div>', '', lib_panel("서재"))
    out = out.replace(">조사 노트<", f">{t['notes']}<").replace(">가린 항목<", f">{t['hidden']}<").replace(">즐겨찾기<", f">{t['fav']}<")
    out = out.replace("문서 · 노드", f"{t['memo']} · {t['noteMap']}")
    return out


def d_panel(term):
    return lambda: screen(lib_body() + panel_as(term))


def d_empty(term, tone="a"):
    c = ALL[f"{term}_{tone}"]
    t = TERMS[term]

    def f():
        body = (f'<div style="flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; padding: 0 36px; text-align: center">'
                f'<span style="color: var(--ink2)">{ic("note", 40, 1.4)}</span><b style="font: 700 18px/1.4 {SERIF}">{c["emptyT"]}</b>'
                f'<span style="font-size: 14px; line-height: 1.6; color: var(--ink2)">{c["emptyB"]}</span></div>'
                f'<div style="flex: none; padding: 8px 12px 14px; border-top: 1px solid var(--line)"><span style="display: flex; align-items: center; gap: 10px; min-height: 52px; padding: 0 16px; border-radius: 16px; '
                f'background: var(--surf); box-shadow: 0 0 0 1px var(--line2); font-size: 15px; color: var(--ink2)">{ic("edit", 18)}{t["memo"]} 적기…</span></div>')
        return screen(topbar(t["notes"], menu=True, right=(("search", "검색", None),)) + body)
    return f


# ───────── 4 · 남은 용어 고르기 ─────────
PICKS = [
    ("설정 줄 이름", "「용어 · 말투」 / 「표현 · 말투」", "「용어 · 말투」", "무엇이 바뀌는지 이름에서 바로 보인다."),
    ("탐정 · 조사 노트", "「조사 수첩」 / 「조사 노트」 그대로", "「조사 수첩」", "탐정에서만. 표준은 「조사 노트」."),
    ("탐정 · 메모", "「단서」 / 「단서 메모」", "「단서」", "「단서 적기…」 막대가 짧게 읽힌다."),
    ("탐정 · 보관", "「보관」 그대로 / 「서고」", "「보관」 그대로", "보관은 조작에 가깝다(되돌리기와 짝). 서재와도 이미 어울림."),
    ("탐정 · 가리기", "「기밀로 숨기기」 / 「기밀 지정」", "「기밀로 숨기기」 · 「기밀 해제」", "무슨 일이 일어나는지(숨김) 동사가 남는다."),
    ("탐정 · 나오는 사건", "「연루된 사건」 / 「관련 사건」", "「연루된 사건」", "표준은 「관련 사건」."),
    ("탐정 몰입 · 「사건」 겹침", "사건부 · 사건 기록 · 사건(분류) · 사건 연표가 한 화면에 함께 나온다(위 미리보기의 길 표시)",
     "확정: 제안서대로 「사건 기록」", "(추천은 「원고」 유지였음) 분류 「사건」은 저장 값이라 그대로 — 몰입을 고른 사람만 겹침을 본다."),
    ("탐정 몰입 · 보관", "「종결」 — 인물 문서에도 「「하늬」를 종결했어요」", "확정: 제안서대로 「종결」", "(추천은 「보관」 유지였음) 사용자 결정 2026-12-09."),
    ("공유 메뉴 이름", "다른 앱의 공유 목록에 뜨는 이름", "늘 「조사 노트에 담기」", "안드로이드가 앱 설정과 상관없이 고정 이름만 읽는다 — 탐정이어도 바뀌지 않는다."),
]


def picks_table():
    rows = "".join(f'<tr><td style="padding: 10px 12px; border-top: 1px solid var(--line); font-weight: 700; white-space: nowrap; vertical-align: top">{a}</td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6">{b}</td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6; white-space: nowrap"><b style="color: var(--aVio)">{c}</b></td>'
                   f'<td style="padding: 10px 12px; border-top: 1px solid var(--line); line-height: 1.6; color: var(--ink2)">{d}</td></tr>' for a, b, c, d in PICKS)
    return (f'<table style="border-collapse: collapse; font-size: 14px; width: 100%; max-width: 1700px">'
            f'<tr><th style="padding: 8px 12px; text-align: left">자리</th><th style="padding: 8px 12px; text-align: left">고를 것</th><th style="padding: 8px 12px; text-align: left">추천</th><th style="padding: 8px 12px; text-align: left">이유</th></tr>{rows}</table>')


PARTS = [
    ("1", "설정에서 어디에 두나 — 가 · 하위 화면 / 나 · 목록 안에서 바로",
     "가: 테마 · 앱 아이콘 아래에 「용어 · 말투」 한 줄, 보조 글에 지금 값(「탐정 · 조수체」). 누르면 하위 화면(2부). 안드로이드 설정 안내대로 여럿 중 하나는 목록에 늘어놓지 않고 하위 화면으로. "
     "나: 목록 안에 「용어」 · 「말투」 둘을 바로 고르는 막대 + 예시 한 줄. 한 번 덜 누르지만 무엇이 바뀌는지 보기 어렵다.",
     "① 가(추천) / 나, ② 자리 — 앱 아이콘 아래(추천) / 테마 위.",
     [("가 · 설정 첫 화면 (보라 테 = 새 줄)", a_main), ("나 · 목록 안에서 바로", b_inline)]),
    ("2", "하위 화면 — 고르면 위 미리보기가 바로 바뀜 (눌러 보세요)",
     "맨 위 미리보기는 차이가 큰 곳만: 서재 패널 이름 · 빈 화면 문장 · 삭제 확인 창 · 길 표시 · 스낵바. 아래 용어 셋 · 말투 둘(둘은 따로 고름 — 여섯 조합). 저장 버튼 없이 고르는 즉시 적용(테마 카드와 같음). "
     "왼쪽 1부 「가」 화면의 보조 글도 같이 바뀐다. 미리보기 문장은 용어 사전 × 말투 틀로 만든 것 — 앱도 같은 방식(조사 「이/가」 · 「으로/로」까지 맞춤).",
     "① 미리보기 다섯 가지면 충분한지, ② 용어 · 말투 따로 고르기(제안서대로).",
     [("하위 화면 · 설정 › 용어 · 말투", sub_screen), ("용어 사전 · 지금 → 셋", legend)]),
    ("3", "처음 기본값 — 표준 · 조수체 / 탐정 · 조수체",
     "새로 깐 사람과 이 판으로 업데이트한 사람이 처음 보는 값(설정이 새로 생기므로 둘 다 같음). 업데이트한 사람은 서재 패널 이름이 바로 바뀐다 — 파일 · 내용은 그대로, 설정에서 언제든 되돌림. "
     "A 표준 · 조수체: 처음 보는 사람도 바로 안다. 탐정은 고르는 사람만. B 탐정 · 조수체: 기본 테마 「탐정」과 결이 맞고, 프로젝트 · 원고 · 위키는 그대로라 길을 잃지 않는다. 말투는 둘 다 조수체(~해요) — 독백체는 고르는 사람만.",
     "① A / B 어느 쪽을 처음 값으로, ② 업데이트한 사람에게 「용어가 바뀌었어요」 안내를 따로 띄우지 않기(기능을 늘리지 않음).",
     [("A · 표준 — 서재 패널", d_panel("std")), ("A · 표준 — 조사 노트 빈 화면", d_empty("std")),
      ("B · 탐정 — 서재 패널", d_panel("soft")), ("B · 탐정 — 조사 수첩 빈 화면", d_empty("soft"))]),
]


def build():
    W = 1900
    H_ = 4340  # 미리보기에서 잰 높이
    init = {"term": "soft", "tone": "a"}
    body = f"""<div style="{{{{ vars }}}}; {PLAN_NA}; width: {W}px; min-height: {H_}px; background: var(--bg); color: var(--ink); font-family: {SANS}">
{toolstrip("라이트/다크를 바꿔 본다. 2부 하위 화면의 용어 · 말투 칸을 눌러 보면 미리보기와 1부 「가」의 보조 글이 바뀐다.")}
<div style="padding: 36px 48px 48px; display: flex; flex-direction: column; gap: 28px">
  <div><h1 style="margin: 0; font: 700 30px/1.25 {SERIF}">{TITLE}</h1>
  <p style="margin: 6px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 1560px">사용자 2026-12-09 확정: ① 화면 문구만 바꾼다(프로젝트 파일 · 저장 값 · 분류 이름 그대로) ② 낫표 「…」 유지 ③ 용어 표준 · 탐정 · 탐정 몰입 × 말투 조수체 · 탐정 독백체를 모두 설정으로.
  이 시안은 설정 화면 배치 · 처음 기본값 · 제안서에 「또는」으로 남은 이름을 정한다. 용어 근거 research/terminology-detective-and-ui.md, 배치 참고안 research/terminology-settings.md(Android 설정 패턴 · Apple Books · Discord).</p></div>
  {"".join(part(*p) for p in PARTS_FLAT())}
  <section style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg)">
    <b style="font: 700 22px/1.3 {SERIF}">4 · 제안서에 「또는」으로 남은 것 — 추천</b>{picks_table()}
    <span style="align-self: flex-start; font-size: 14px; line-height: 1.5; padding: 8px 12px; border-radius: 10px; background: var(--tVio)"><b>확인해 주실 것</b> — 추천대로 갈지, 바꿀 줄이 있는지.</span>
  </section>
  <section style="display: flex; flex-direction: column; gap: 8px; padding: 24px; border: 1px solid var(--line); border-radius: 20px; background: var(--bg); font-size: 14px; line-height: 1.7">
    <b style="font: 700 22px/1.3 {SERIF}">5 · 저장 · 범위에서 바뀌는 것</b>
    <span>기기 설정(<code>settings.json</code>)에 두 칸만 더한다: <code>terminology</code>(standard · detective · detectiveFull) · <code>voiceTone</code>(assistant · monologue). 프로젝트 파일(<code>.cvlt</code>) · 분류 이름 · 사건 템플릿 · 조사 노트 폴더 이름은 건드리지 않는다.</span>
    <span>화면 글은 한 곳(<code>LocalAppCopy</code>)에서 용어 사전 × 말투 틀로 만들어 각 기능 모듈이 읽는다. 확정되면 docs/00-scope.md 설정 항목에 「용어 · 말투」를 더한다.</span>
  </section>
</div>
</div>"""
    choose = {"std": "term", "soft": "term", "full": "term", "a": "tone", "m": "tone"}
    logic = ("    const X = d ? " + json.dumps(DX | CD) + " : " + json.dumps(LX | CL) + ";\n"
             "    const ALL = " + json.dumps(ALL, ensure_ascii=False) + ";\n"
             "    const s = this.state;\n"
             "    const KEYS = " + json.dumps(choose) + ";\n"
             "    const pick = {}, ck = {}, bg = {}, rd = {};\n"
             "    Object.entries(KEYS).forEach(([k, g]) => {\n"
             "      const on = s[g] === k;\n"
             "      pick['pick_' + k] = () => this.setState({ [g]: k });\n"
             "      ck[k] = on ? 'true' : 'false';\n"
             "      bg[k] = on ? 'background: var(--tVio); box-shadow: inset 0 0 0 2px var(--aVio); color: var(--ink);' : 'background: transparent; color: var(--ink);';\n"
             "      rd[k] = on ? 'border: 6px solid var(--aVio);' : 'border: 2px solid var(--line2);';\n"
             "    });\n"
             "    const cur = ALL[s.term + '_' + s.tone];\n"
             "    return { ...base, vars: base.vars + Object.entries(X).map(([k, v]) => '--' + k + ':' + v).join(';') + ';', cur, ...pick, ck, bg, rd };")
    write(OUT, NAME, page(TITLE, W, H_, body, logic, state_init=json.dumps(init)))
    return NAME, (W, H_)


def PARTS_FLAT():
    out = []
    for p in PARTS:
        extra = ""
        if len(p) > 5:
            extra = p[5]
        out.append((p[0], p[1], p[2], p[3], p[4], extra))
    return out


TITLES = {NAME: TITLE}

if __name__ == "__main__":
    print(json.dumps(dict([build()]), ensure_ascii=False))
