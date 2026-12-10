# -*- coding: utf-8 -*-
"""Civilight Pro 인터페이스 — 확정과 검토 (캔버스 생성기).

    python3 design/interface/gen/build.py

design/interface/project/ 아래에 canvas.json 과 보드(*.dc.html)를 만든다.
무엇을 확정으로 보는지는 design/interface/README.md 「확정 기준」.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lib import (INK, SURF, CONT, SEL, LINE, OUT, META, VIOLET, LINK, GOLD, GOLDT, LILAC, ON_BAND,
                 page, section, shot, rowwrap, rules, ok, wait, chk, applied, off, radio, icon)
import phones as P

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "project")
W = 1600
FILES = {}

OLD_CANVAS = "https://claude.ai/artifact/GmdnWFGCktkZnQxPfj1xNc"
DETECTIVE = "https://claude.ai/artifact/E7GrSaaiRHt7fFAiwFVX3D"


def src_line(text):
    return f'<p class="mt" style="margin:0;font-size:12px">{text}</p>'


# ════════════════════════════════════════════════════════════
# 목차
# ════════════════════════════════════════════════════════════

def board_main():
    here = "Main.dc.html"
    conf = [
        ("confirmed/Base.dc.html", "확정 1 · 기조와 색", "조용한 잉크 · 하지 말 것 · 흑백 주색 · 강조 역할 · 띠 · 고르기 막대"),
        ("confirmed/Structure.dc.html", "확정 2 · 화면 구조 · 홈 · 서재", "홈(사무소) · 서재 · 두 패널 · 개요 · 새 문서 시트 · 표지 · 가린 항목"),
        ("confirmed/Editor.dc.html", "확정 3 · 원고 · 노드", "블록 셋 · 모드별 입력바 · 꾹 메뉴 · 노드 캔버스"),
        ("confirmed/Wiki.dc.html", "확정 4 · 위키 · 사건 · 조사 노트", "자물쇠 제자리 편집 · 글쇠판 위 막대 · 본문 블록 8종 · 색상 시안지 · 연표 · 메모"),
        ("confirmed/Settings.dc.html", "확정 5 · 설정", "테마 · 앱 아이콘 · 시작 장면 · 용어 · 말투 · 화면 효과"),
        ("confirmed/Motion.dc.html", "확정 6 · 모션 · 연출", "시트 · 패널 · 페이드 · 순간 효과 · 탐정 전환 셋 · 홈 녹음"),
        ("confirmed/Web.dc.html", "확정 7 · 웹 방향", "2026-12-10 방향 셋만 — 웹 서비스식 · 떠 있는 오른쪽 팝업 · 로그인 프로필"),
    ]
    rev = [
        ("review/Pick.dc.html", "검토 A · 고르기 전 후보안", "후보를 나란히 — 탐정 1판 9화면 × 3안 · 모션 어휘 · 관계 행/칩 · 프로필 원"),
        ("review/WebDetail.dc.html", "검토 B · 웹 세부 화면", "앱에 반영됨 · 사용자 확인 전 — 화면별 세부 · 로그인 · 동기화"),
        ("review/Check.dc.html", "검토 C · 확정 여부 확인 필요", "기록이 엇갈리거나 시안 없이 앱에 들어간 것"),
    ]
    def link_rows(items, dark):
        out = []
        for href, t, d in items:
            col_t = SURF if dark else INK
            col_d = ON_BAND if dark else META
            bd = "#3a3a3a" if dark else SEL
            out.append(f'<a href="{href}" style="display:flex;justify-content:space-between;gap:16px;align-items:center;'
                       f'padding:13px 0;border-bottom:1px solid {bd};text-decoration:none">'
                       f'<span><span style="display:block;font-size:16px;font-weight:700;color:{col_t}">{t}</span>'
                       f'<span style="display:block;font-size:12.5px;color:{col_d};margin-top:2px">{d}</span></span>'
                       f'{icon("arrow", 18, col_d)}</a>')
        return "".join(out)

    legend = "".join(
        f'<div style="display:flex;flex-direction:column;gap:6px;width:260px">{p}<span class="mt" style="font-size:12px">{d}</span></div>'
        for p, d in (
            (f'<span class="pill ok" style="align-self:flex-start">{icon("check", 13, SURF, 2.4)}확정</span>',
             "사용자 결정이 기록에 있다. 날짜와 근거 파일을 함께 단다."),
            (f'<span style="align-self:flex-start">{wait()}</span>', "후보가 여럿이고 아직 고르지 않았다. 점선 테 · 빈 동그라미."),
            (f'<span style="align-self:flex-start">{chk()}</span>', "기록이 엇갈리거나 결정 기록을 찾지 못했다. 사용자에게 물을 것."),
            (f'<span style="align-self:flex-start">{applied()}</span>', "앱에는 들어갔지만 사용자가 아직 보지 않았다."),
            (f'<span style="align-self:flex-start">{off()}</span>', "사용자가 쓰지 않기로 했거나 보류했다. 기록으로만."),
        ))

    body = f"""
<section style="display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:28px;align-items:start">
  <div class="band" style="border-radius:20px;padding:28px 30px">
    <div style="display:flex;justify-content:space-between;align-items:center">
      <h2 class="h2" style="color:{SURF}">확정 영역</h2>
      <span class="pill" style="background:{SURF};color:{INK}">{icon("check", 13, INK, 2.4)}7판</span>
    </div>
    <p style="margin:6px 0 10px;font-size:13px;color:{ON_BAND};line-height:1.6">사용자가 고른 것만 있다. 판마다 맨 위가 먹 띠이고, 항목마다 확정 날짜와 근거가 붙는다. 후보 · 미확정은 한 줄도 들어오지 않는다.</p>
    {link_rows(conf, True)}
  </div>
  <div style="display:flex;flex-direction:column;gap:20px">
    <div style="border:2px dashed {META};border-radius:20px;padding:26px 28px;background:{CONT}">
      <div style="display:flex;justify-content:space-between;align-items:center">
        <h2 class="h2">검토 영역</h2>{wait("고르기 전 · 확인 전")}
      </div>
      <p style="margin:6px 0 10px;font-size:13px;color:{INK};line-height:1.6">후보안을 나란히 놓은 판과, 확정인지 기록으로 가릴 수 없는 판. 여기 있는 것은 앱에 새로 넣지 않는다.</p>
      {link_rows(rev, False)}
    </div>
    <div style="border:1px solid {OUT};border-radius:20px;padding:20px 28px;background:#f4f4f4">
      <div style="display:flex;justify-content:space-between;align-items:center">
        <h2 class="h3" style="color:{META}">보관 · 쓰지 않음 · 보류</h2>{off("기록만")}
      </div>
      {link_rows([("archive/Dropped.dc.html", "보관", "쓰지 않기로 한 안 · 보류한 안 · 대체된 안")], False)}
    </div>
  </div>
</section>
{section("표식 읽는 법", "같은 표식을 모든 판에서 쓴다. 강조색은 작은 점 · 선으로만 — 보라 점 = 사용자가 답할 차례, 금 선 = 앱에 들어간 것.",
         f'<div style="display:flex;gap:24px;flex-wrap:wrap">{legend}</div>')}
{section("무엇을 확정으로 봤나", "",
f'''<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">
<div class="card"><h3 class="h3">확정</h3><ul class="ul" style="margin-top:8px">
<li>사용자의 선택 · 결정이 <b>패치 노트 · 세션 기록 · 디자인 브리프 · 범위 문서</b>에 적힌 것</li>
<li>시안 README의 「확정 요약표」에 사용자 답이 있는 것</li>
<li>사용자가 「반영해」 · 「시안 전부」라고 해서 앱에 넣은 것</li></ul></div>
<div class="dcard"><h3 class="h3">고르기 전</h3><ul class="ul" style="margin-top:8px">
<li>시안이 둘 이상이고 사용자 답이 기록에 없는 것</li>
<li>추천안만 있고 사용자가 고르지 않은 것</li></ul></div>
<div class="dcard"><h3 class="h3">확정 여부 확인 필요</h3><ul class="ul" style="margin-top:8px">
<li>문서끼리 값이 엇갈리는 것</li>
<li>시안 없이 앱에 먼저 들어간 것</li>
<li>애매하면 이쪽에 둔다 (작업 지시)</li></ul></div></div>''')}
{src_line(f'근거 파일: <code>docs/00-scope.md</code> · <code>docs/01-design-brief.md</code> · <code>notes/patch-notes.md</code> · <code>logs/sessions/*.md</code> · <code>design/*/README.md</code> · <code>design/features/project/canvas.json</code> · 생성기 <code>design/features/gen/*.py</code> (2026-12-10 기준). 원본 시안: 기능별 시안 캔버스 <a href="{OLD_CANVAS}">{OLD_CANVAS}</a>(그대로 둠) · 탐정 시안 <a href="{DETECTIVE}">{DETECTIVE}</a>. 그림은 약식 다시 그림.')}
"""
    return page(here, "Civilight Pro 인터페이스 — 확정과 검토", W, 1650, body, "index",
                "목차 · 2026-12-10 정리", "Civilight Pro 인터페이스 — 확정과 검토",
                "기존 디자인 캔버스에 쌓인 시안을 확정된 것과 아직 고르지 않은 것으로 나눴다. 확정은 왼쪽 먹 묶음, 검토는 오른쪽 점선 묶음 — 페이지도 따로다.")


# ════════════════════════════════════════════════════════════
# 확정 1 · 기조와 색
# ════════════════════════════════════════════════════════════

def board_base():
    here = "confirmed/Base.dc.html"
    roles = [
        ("#4B3AA6", "보라", "지금 · 나의 동작", "보내기 · 지금 화자 링 · 고른 노드 · 패널의 지금 항목 · 켜진 상태"),
        ("#3A4A8C", "남보라", "이어짐 · 참조", "[[링크]] · 각주 번호 · 관계 이름 (옅은 면은 누르는 동안만)"),
        ("#A08F7C", "금", "표식 · 장식", "장 번호 · 장면 띠 표제 · 표지 액자 선 · 인포박스 머리 · 즐겨찾기 별"),
        ("#6E6491", "라일락 은빛", "보조 정보", "머리말 · 분류 칩 · 띠 위 아이콘"),
        ("#6F727A", "은", "메타", "시각 · 분량"),
        ("#6C46C4", "발광 보라", "순간", "화자 전환 · 저장 0.9초 · 「쓰는 중」 구슬"),
    ]
    role_rows = "".join(
        f'<div style="display:grid;grid-template-columns:24px 110px 130px minmax(0,1fr);gap:12px;align-items:center;'
        f'padding:9px 0;border-bottom:1px solid {SEL}"><span style="width:12px;height:12px;border-radius:50%;background:{c}"></span>'
        f'<b style="font-size:13.5px">{n}</b><span style="font-size:13px">{j}</span><span class="mt" style="font-size:12.5px">{w}</span></div>'
        for c, n, j, w in roles)

    seg_demo = (f'<div style="display:flex;flex-direction:column;gap:14px">'
                f'<span class="seg" style="font-size:14px;align-self:flex-start"><span class="on" style="padding:6px 16px">진행 중</span><span style="padding:6px 16px">보관</span></span>'
                f'<span class="mt">회색 홈 위에 고른 칸만 흰 알약(머리카락 테 + 아주 옅은 그림자), 글자는 먹. Material 분할 버튼(반쪽 캡슐 + 색 틴트)은 쓰지 않는다.</span></div>')
    band_demo = (f'<div style="display:flex;gap:16px">'
                 f'<div style="flex:1;border:1px solid {LINE};border-radius:14px;overflow:hidden;background:{SURF}">'
                 f'<div style="padding:10px 14px;font-size:12px">라이트 — 흰 종이</div>'
                 f'<div class="band" style="padding:10px 14px;font-size:12px">검은 띠 ① 장면 블록</div>'
                 f'<div style="padding:10px 14px;font-size:12px;color:{META}">대사 · 지침은 종이 위</div></div>'
                 f'<div style="flex:1;border:1px solid #333;border-radius:14px;overflow:hidden;background:#111;color:#eee">'
                 f'<div style="padding:10px 14px;font-size:12px">다크 — 먹색</div>'
                 f'<div style="padding:10px 14px;font-size:12px;background:#eeeeee;color:{INK}">흰 띠 ① 장면 블록</div>'
                 f'<div style="padding:10px 14px;font-size:12px;color:#a8a8a8">② 사이드 패널도 띠</div></div></div>')
    dont = [
        ("억지 은빛 · 광택 금지 — 금속 그라디언트 · 광택 하이라이트 · 반사 표면을 장식으로 넣지 않는다. 은색은 머리카락 선 · 구분선으로만.", "2026-12-07", "브리프 §0 하지 말 것 1"),
        ("색을 과하게 쓰지 않는다 — 블록 · 카드 · 노드의 종류는 색 면이 아니라 모양으로 구분.", "2026-12-07", "§0-2"),
        ("상시 글로우 금지 — 발광은 화자 전환 · 저장 두 순간, 0.9초. 동작 줄이기면 끈다.", "2026-12-07", "§0-3"),
        ("바탕은 종이처럼 조용하게 — 그림자 · 컨테이너 최소, 콘텐츠가 주인공.", "2026-12-07", "§0-4"),
        ("흑백 먼저 — 무채색 층(mono-ink) 위에 강조 역할만 덮어쓴다. 넓은 면(바탕 · 카드 · 넓은 버튼)은 흑백.", "2026-12-07 · 12-08", "§0-5"),
        ("글래스 금지 — 서리유리 · 반투명 면은 기본으로 쓰지 않는다. (예외: 화면 효과 설정의 선택지, 아래 「규칙 예외로 확정」)", "2026-12-07", "§0-6"),
        ("흑백이 주색 — 넓은 주 버튼(이어 쓰기 · + 버튼) = 먹.", "2026-12-08", "§0-7 · 시안 11"),
        ("Material 단색 · 단면 평면 지양(「크레파스로 그린 장난감」) — 머리카락 선 · 종이 톤 층 · 옅은 그림자 · 글자 위계로 깊이.", "2026-12-08", "§0-9"),
    ]
    exceptions = [
        ("홈 전체 화면은 라이트 · 다크 모두 늘 먹 무대 (「전역이면 그냥 검은 배경이 맞지 않나?」)", "2026-12-09", "패치 노트 · 탐정 README 5-6"),
        ("서리유리는 「설정 › 화면 효과 › 뒤 배경 처리」의 선택지로만 — 처음 값은 어둡게만", "2026-12-09", "범위 문서 · 탐정 7판"),
        ("액체 은 · 금 · 유리 · 밀랍(진홍)은 순간 · 모양 · 전환에만 (토글 · 스위치 · 버튼 테에는 쓰지 않음)", "2026-12-09", "범위 문서 · 탐정 4판"),
        ("인물 대표색 — 원고 프로필 테 · 노드 점에 씀, 프로젝트 설정 「인물 대표색 보이기」 기본 꺼짐", "2026-12-09", "시안 19 설문"),
    ]
    body = f"""
{section("디자인 방향", "",
 f'''<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">
 <div class="card" style="display:flex;flex-direction:column;gap:10px"><h3 class="h3">시안 A 「조용한 잉크」</h3>
 <p style="margin:0;font-size:13px;line-height:1.6">세 시안 가운데 A. 모든 화면 · 부품 · 테마의 기준. B 밤의 빛 · C 은빛 표현은 채택하지 않음.</p>
 {ok("2026-12-07", "브리프 §0 · design/README.md")}</div>
 <div class="card" style="display:flex;flex-direction:column;gap:10px"><h3 class="h3">기본 테마 = 탐정</h3>
 <p style="margin:0;font-size:13px;line-height:1.6">먹 흑백(Radix gray) + 강조 역할. id <code>lilac-raven</code>은 그대로, 표시 이름만 「탐정」(12-08). 시빌라이트 네이비는 선택 테마.</p>
 {ok("2026-12-07 · 12-08", "범위 문서 기본 테마")}</div>
 <div class="card" style="display:flex;flex-direction:column;gap:10px"><h3 class="h3">글꼴 프리셋 <span class="sf">reading-myeongjo</span></h3>
 <p style="margin:0;font-size:13px;line-height:1.6">UI · 제목 · 대사 = 프리텐다드, <span class="sf">위키 본문 · 장면 = 명조</span>. 명조 · 프리텐다드 · 고딕 모두 OFL.</p>
 {ok("2026-12-07", "브리프 §0 · §3")}</div></div>''')}
{section("하지 말 것 · 흑백 먼저", "디자인 브리프 0절. 이 캔버스 자체도 이 규칙대로 그렸다.", rules(dont))}
{section("강조 여섯 — 색마다 한 가지 일", "시안 10 「나 · 표식 + 옅은 면」 선택. 넓은 면에는 쓰지 않고 선 · 점 · 글자 · 작은 아이콘과 고른 것의 옅은 면에만.",
 f'<div class="card">{ok("2026-12-08", "패치 노트 · 브리프 §0-7 · 시안 10 「나」")}<div style="margin-top:10px">{role_rows}</div>'
 f'<p class="mt" style="margin:10px 0 0;font-size:12px">역할은 확정. 금 · 발광 보라의 <b>정확한 색 값</b>은 기록이 엇갈려 검토 C에 따로 둔다.</p></div>')}
<section style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px">
 <div class="card" style="display:flex;flex-direction:column;gap:12px"><h3 class="h3">고르기 막대</h3>{seg_demo}{ok("2026-12-08", "브리프 §0-8 · 앱 CvSegmented")}</div>
 <div class="card" style="display:flex;flex-direction:column;gap:12px"><h3 class="h3">흰 종이 위 검은 띠, 두 곳까지</h3>{band_demo}
 <span class="mt">띠 = 장면 블록 + 내비게이션(사이드 패널). 시트 · 팝오버 · 인포박스 · 토스트는 일반 면.</span>{ok("2026-12-07", "브리프 §0-6 · 라일락 레이븐 배치 가")}</div>
</section>
{section("규칙 예외로 확정된 것", "기본 규칙을 넘지만 사용자가 직접 고른 것. 「규칙 예외」라고 늘 같이 적는다.", rules(exceptions))}
"""
    return page(here, "확정 1 · 기조와 색", W, 2100, body, "confirmed", "확정 영역 · 1 / 7",
                "확정 1 · 기조와 색", "모든 화면이 따르는 바탕 규칙. 다른 확정 판의 그림도 이 규칙으로 그렸다.")


# ════════════════════════════════════════════════════════════
# 확정 2 · 화면 구조
# ════════════════════════════════════════════════════════════

def box(title, sub, dark=False, w=230):
    if dark:
        return (f'<div class="band" style="width:{w}px;border-radius:14px;padding:14px 16px;flex:none">'
                f'<div style="font-size:15px;font-weight:700">{title}</div><div style="font-size:12px;color:{ON_BAND};margin-top:4px;line-height:1.5">{sub}</div></div>')
    return (f'<div class="card" style="width:{w}px;padding:14px 16px;flex:none"><div style="font-size:15px;font-weight:700">{title}</div>'
            f'<div class="mt" style="font-size:12px;margin-top:4px">{sub}</div></div>')


def arrow(label):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:2px;flex:none;width:110px">'
            f'<span class="mt" style="font-size:11px;text-align:center">{label}</span>{icon("arrow", 26, META, 1.5)}</div>')


def board_structure():
    here = "confirmed/Structure.dc.html"
    diagram = (f'<div class="card" style="display:flex;flex-direction:column;gap:22px;padding:26px">'
               f'<div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">'
               f'{box("홈 · 사무소", "앱 첫 화면 · 즐겨찾기만 넘겨 보기 · 먹 무대", True)}{arrow("「열기」 = 늘 개요")}'
               f'{box("프로젝트 안", "개요 · 원고 · 노드 · 위키 — 독 없이 사이드 패널 하나", False, 300)}{arrow("≡ / 넓으면 늘 보임")}'
               f'{box("프로젝트 패널", "서재로 · 프로젝트 설정 · 즐겨찾기 + 찾기 막대 · 앱 설정", True, 260)}</div>'
               f'<div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">'
               f'{box("서재 패널", "홈 · 서재 · 즐겨찾기 · 조사 노트 · 가린 항목 · 설정", True, 300)}{arrow("서재")}'
               f'{box("서재", "관리 화면 · 이어 쓰기 · 진행 중 | 보관 · 표지 책장 · + 새 프로젝트", False, 330)}{arrow("파일은 숨김")}'
               f'{box(".cvlt", "화면에 드러내지 않음 — 「파일 열기」 · 저장 상태만", False, 240)}</div>'
               f'{ok("2026-12-07 구조 · 12-08 패널 · 12-09 홈", "범위 문서 §1 · 시안 13 · 탐정 README 5-6")}</div>')
    shots = [
        shot(P.home("frame"), ok("2026-12-09 · 12-10", "범위 문서 §1 · 패치 노트 0.4.0.4"),
             "<b>홈(사무소)</b> — 먹 무대(규칙 예외), 좌우로 넘기면 빛 색 · 이름 · 소개만 바뀜. 주 단추 「열기」. 그림은 <b>현상 액자</b> 보기 — 새로 설치하면 처음 값(12-10 사용자 결정), 「모래시계」 보기는 설정에서."),
        shot(P.home("hourglass"), ok("2026-12-09", "탐정 README 5-6 확정 요약"),
             "<b>홈 · 모래시계 보기</b> — 시계 · 유리 · 액체 · 광원 네 칸 색, 표지 사진에서 만든 프리셋 넷 → 칸마다 직접. 누르면 살짝 반응만(뒤집기 없음)."),
        shot(P.library(), ok("2026-12-08 · 12-09", "시안 11 가 · 범위 문서 §1"),
             "<b>서재</b> — 관리 화면(12-09부터 첫 화면 아님). 이어 쓰기 띠 + 표지 책장(3:4), 새 프로젝트 = 먹 떠 있는 버튼. 펼친 화면 = 왼쪽 이어 쓰기 기둥 + 오른쪽 책장."),
        shot(P.band_panel("library"), ok("2026-12-08", "시안 13 · 0.2.0.0 반영(사용자 확인)"),
             "<b>서재 패널</b> — 검은 띠. 가린 항목 = 프로젝트만, 들어가면 생체 인증 · 5분 뒤 다시 잠김 · 캡처 막음."),
        shot(P.band_panel("project"), ok("2026-12-08", "시안 13 · 0.2.0.0 반영"),
             "<b>프로젝트 패널</b> — 이름 아래 같은 폭 둥근 버튼 셋(서재로 · 프로젝트 설정 · 즐겨찾기), 찾기 막대 52, 아래 끝 앱 설정."),
        shot(P.overview(), ok("2026-12-08", "범위 문서 §1 개요"),
             "<b>개요</b> — 프로젝트의 문서 목차. 설정 화면처럼 분류 목록 → 분류 페이지(소속 위계). 원고 · 노드는 그 탭으로."),
        shot(P.new_doc_sheet(), ok("2026-12-08", "시안 15 1부 · 0.2.0.0 반영"),
             "<b>새 문서 = 떠 있는 + 하나</b> → 시트 맨 위 긴 알약(장 · 인물 · 국가 · 세력 · 장소 · 용어 · 사건 · 그 밖 ▾), 이름 한 칸이면 끝. 분류 페이지에서 열면 알약 없이 그 분류로."),
    ]
    more = [
        ("홈에 뜨는 것 = 서재의 즐겨찾기만(보관 · 가린 프로젝트 제외), 순서는 길게 눌러 「홈 정리」에서 직접. 새 즐겨찾기는 맨 뒤.", "2026-12-09", "9판 보충 3 설문"),
        ("홈 끝 칸 = 빛 꺼진 회색 + 「+」 → 제목 시트 → 서재에만 들어가고 바로 열림 + 「즐겨찾기하면 홈에 떠요」 알림.", "2026-12-09", "패치 노트 연출 붙일 곳"),
        ("홈 펼친 화면 = 무대 + 옆 요약 판. 홈 배치 기본 = 전체 화면 + 투명 시스템 바, 「무대 안」은 설정 선택지.", "2026-12-09", "탐정 8판 확정 요약"),
        ("홈 ☰ · 서재 단추는 둥근 링만, 바탕 없음.", "2026-12-10", "0.4.0.1 설문(둘 다)"),
        ("홈 이름: 표준 홈 · 탐정 사무소.", "2026-12-09", "탐정 8판 「사무소로 하자」"),
        ("즐겨찾기 = 금 별 — 프로젝트는 표지 ⋮ 메뉴, 위키 문서는 위 막대 별. 책장 · 분류 목록에서 맨 앞.", "2026-12-08", "시안 12 · 0.2.0.0"),
        ("표지 자르기 두 단계 — 1/2 넓은 16:9(개요 머리) → 2/2 선반 3:4, 3:4 틀은 1의 가운데에 미리 놓임.", "2026-12-08", "시안 12 2차 · 0.2.0.0"),
        ("가리기 · 풀기는 늘 확인 창(버튼 먹) + 「앱 안 잠금일 뿐 암호화 아님 · 내보낸 파일은 그대로」.", "2026-12-08", "시안 13 3부"),
        ("화면마다 하는 일 하나와 주 버튼 하나. 과업 흐름(누르기 횟수)을 먼저 정한다 — 과업 1~6.", "2026-12-07 · 12-08", "★ 흐름 보드 승인"),
    ]
    body = f"""
{section("구조", "독 없음 · 파일 탐색기 없음 · 프로젝트 홈 = 개요. 앱 첫 화면은 2026-12-09부터 홈(사무소), 서재는 관리 화면.", diagram)}
{section("화면", "그림은 약식(커버 화면 380dp를 260px로). 원본 그림은 기능별 시안 1 · 11 · 12 · 13 · 15번과 탐정 시안 8 · 9판.", rowwrap(shots[:4]) + rowwrap(shots[4:]))}
{section("함께 확정된 규칙", "", rules(more))}
"""
    return page(here, "확정 2 · 화면 구조 · 홈 · 서재", W, 2820, body, "confirmed", "확정 영역 · 2 / 7",
                "확정 2 · 화면 구조 · 홈 · 서재", "앱을 열면 홈(사무소), 프로젝트를 열면 개요. 내비게이션은 검은 띠 사이드 패널 하나.")


# ════════════════════════════════════════════════════════════
# 확정 3 · 원고 · 노드
# ════════════════════════════════════════════════════════════

def board_editor():
    here = "confirmed/Editor.dc.html"
    shots = [
        shot(P.editor(), ok("2026-12-07 · 12-09", "범위 문서 §2 · 패치 노트(말풍선 걷어냄)"),
             "<b>원고</b> — 블록은 모두 같은 방향. 대사 = 프로필(먹 1.5 테 · 흰 바탕) + 이름 + 맨 텍스트, 말풍선 없음. 지침 = 점선 둥근 상자, 장면 = 검은 띠."),
        shot(P.block_menu(), ok("2026-12-08", "시안 12 3차 · 범위 문서 §2"),
             "<b>꾹 누르면 메뉴</b> — 수정 · 지침으로 바꾸기 · 위로 · 아래로 · 아래에 끼워 넣기 · 지우기. 누른 채 움직이면 끌기. 그냥 누르면 아무 일 없음, 밀기 · ⋮ 없음."),
        shot(P.nodes(), ok("2026-12-07 · 12-08", "기능별 시안 검토 · 범위 문서 §3"),
             "<b>노드</b> — 화면보다 큰 캔버스의 일부, 끌어 이동 · 오므려 전체. 분류는 모양으로(인물 원 · 국가 이중 테 · 세력 방패 · 용어 네모). 관계 이름 = 남보라."),
    ]
    more = [
        ("입력란 모드 셋 — 대사 / 지침 / 장면. 입력란 모양 = 보낼 블록 모양(대사 알약 · 지침 점선 · 장면 각진 사각).", "2026-12-07", "범위 문서 §2"),
        ("모드 막대는 왼쪽에 짧게(184px), 보내기 버튼 바로 위는 비움(잘못 누름 방지).", "2026-12-08", "패치 노트 입력바"),
        ("장면 모드 = 「다 · 가운데로 작아짐」 — 왼쪽 버튼이 제자리 가운데로 작아지고 입력란이 그 밑으로 넓어짐.", "2026-12-08", "기능별 시안 6번"),
        ("수정할 내용은 입력란으로 옮겨와 거기서 고침. 지우기는 늘 확인 창.", "2026-12-08", "범위 문서 §2"),
        ("마인드맵 탭 이름 = 「노드」(지도 → 노드).", "2026-12-07", "패치 노트"),
        ("문서는 개요 · 사이드 패널에서는 목록, 노드 탭에서는 관계도. 파일 내부 탐색기 없음.", "2026-12-07", "범위 문서 §3"),
    ]
    body = f"""
{section("화면", "", rowwrap(shots))}
{section("모드별 입력바", "", f'<div style="display:flex;gap:28px;flex-wrap:wrap">{"".join(P.composer_strip())}</div>' + ok("2026-12-07 · 12-08", "범위 문서 §2 · 기능별 시안 6번"))}
{section("함께 확정된 규칙", "", rules(more))}
"""
    return page(here, "확정 3 · 원고 · 노드", W, 1720, body, "confirmed", "확정 영역 · 3 / 7",
                "확정 3 · 원고 · 노드", "채팅형 시나리오 에디터와 노드 캔버스. 위키 관계 표시(행 / 칩)는 아직 고르지 않아 검토 A에 있다.")


# ════════════════════════════════════════════════════════════
# 확정 4 · 위키 · 사건 · 조사 노트
# ════════════════════════════════════════════════════════════

def board_wiki():
    here = "confirmed/Wiki.dc.html"
    shots = [
        shot(P.wiki_doc(), ok("2026-12-08", "시안 15 2 · 3 · 4부 · 0.2.0.0 반영"),
             "<b>위키 문서</b> — 연필 편집 모드 없이 <b>자물쇠</b>. 풀림(새 문서 기본) = 누른 자리에 바로 커서, 잠금 = 꾹 「이 블록 고치기」로만. 인포박스 머리 금 선, 링크 남보라."),
        shot(P.keyboard_bar(), ok("2026-12-08", "시안 15 2 · 2-1부"),
             "<b>글쇠판 위 막대</b> — 블록 · 링크 · 각주 · 바꾸기 · 내리기. <code>[[</code> = 고정 높이 3줄 추천 + 「새 문서로 만들기」. 커서는 띠 안이면 움직이지 않음."),
        shot(P.swatch_picker(), ok("2026-12-09", "시안 19 설문 · 범위 문서 §4"),
             "<b>색상 시안지 · 색 고르기</b> — 색 하나 = 블록 하나, 헥스는 칩을 누를 때만. 공용 색 고르기 「막대 | 판」(처음 막대 · 마지막 모드 기억) + 헥스 + 「사진」 스포이트(5×5 평균)."),
        shot(P.timeline(), ok("2026-12-09", "시안 16 · 「둘 다 반영」 · 0.3.0.0"),
             "<b>사건 · 연표</b> — 연표 = 사건 분류 페이지. 때(연도 + ~경 + 대신 보일 글) 순서, 같은 해 안에서만 끌기, 연도 없으면 「때 모름」."),
        shot(P.notes(), ok("2026-12-09", "시안 17 · 「둘 다 반영」 · 0.3.0.0"),
             "<b>조사 노트</b> — 고정 → 최근 순, 아래 「메모 적기…」 막대(첫 줄이 제목). 다른 앱 공유로 받기, 프로젝트로 보내기 = 복사."),
    ]
    more = [
        ("기본 분류 = 인물 · 국가 · 세력 · 장소 · 용어 · 사건. 그 밖은 「분류 추가」(데이터).", "2026-12-08 · 12-09", "범위 문서 §4"),
        ("분류 페이지는 소속으로 묶음 — 1단 국가(또는 국가급 세력), 2단 그 국가의 세력. 가나다 색인 없음.", "2026-12-08", "범위 문서 §4"),
        ("본문 블록 8종 — 문단 · 섹션 제목 · 소제목 · 인용 · 콜아웃 · 이미지 · 노드 · 색상 시안지. 「블록」 = 글쇠판 자리 4칸 타일 시트.", "2026-12-08 · 12-09", "시안 15 3부 · 시안 19"),
        ("글자 서식 = 글을 고르면 뜨는 선택 메뉴 맨 앞(굵게 · 기울임 · 취소선 · 스포일러). 밑줄 · 글자 색 · 형광 · 표 · 목록 없음.", "2026-12-08", "시안 15 4부 ①"),
        ("콜아웃 = 메모 · 주의 · 미정, 색은 왼쪽 선과 아이콘에만, 「읽을 때 접어 두기」.", "2026-12-08", "시안 15 4부"),
        ("블록 다루기 — 꾹 = 메뉴, 누른 채 움직이면 끌기(섹션 제목은 섹션 통째로). 지우기는 늘 확인.", "2026-12-08", "시안 15 5부"),
        ("대표색 — 인물 · 국가 · 세력 문서는 시안지 하나를 대표색으로(꾹 「대표색으로 정하기」), 보이기는 기본 꺼짐(규칙 예외).", "2026-12-09", "시안 19 설문"),
        ("표지 · 프로필 그림 = 사진(앱 안 자르기) 또는 아이콘 + 채도 낮은 바탕색, 둘 다 없으면 첫 글자.", "2026-12-08", "범위 문서 §4"),
        ("사건 문서 틀 = 템플릿 데이터 파일(장소 · 관련 인물 · 세력 / 개요 · 배경 · 전개 · 결과), 다른 문서 끝 「이 문서가 나오는 사건」.", "2026-12-09", "시안 16 · 범위 문서"),
        ("조사 노트 = 메모(첫 줄 제목) + 노드 노트 두 종류. 아이디어 노트는 따로 두지 않음.", "2026-12-08 · 12-09", "시안 13 답 · 시안 17"),
    ]
    body = f"""
{section("화면", "그림은 약식. 원본은 기능별 시안 15 · 16 · 17 · 19번.", rowwrap(shots))}
{section("함께 확정된 규칙", "", rules(more))}
"""
    return page(here, "확정 4 · 위키 · 사건 · 조사 노트", W, 1760, body, "confirmed", "확정 영역 · 4 / 7",
                "확정 4 · 위키 · 사건 · 조사 노트", "나무위키식 문서와 그 둘레. 사건 · 조사 노트는 캔버스 제목이 아직 「확인 대기」지만 사용자가 「둘 다 반영」을 지시해 0.3.0.0에 들어갔다.")


# ════════════════════════════════════════════════════════════
# 확정 5 · 설정
# ════════════════════════════════════════════════════════════

def board_settings():
    here = "confirmed/Settings.dc.html"
    shots = [
        shot(P.effects(), ok("2026-12-09", "범위 문서 「설정 › 화면 효과」 · 탐정 6–9판"),
             "<b>설정 › 화면 효과</b> — 뒤 배경 처리 · 서리유리 세기 · 연결 줄 두께 · 큰 연출 · 품질 · 기울기 · 홈 배치 · 홈 보기. 단추는 평범한 스위치(액체 은 없음)."),
        shot(P.terms(), ok("2026-12-09", "시안 18 확정 · 0.3.0.0"),
             "<b>설정 › 용어 · 말투</b> — 하위 화면 · 위 미리보기(배치 가). 처음 값 탐정 · 조수체(업데이트한 사용자도). 화면 글자만 바뀜."),
        shot(P.icon_grid(), ok("2026-12-08", "범위 문서 「설정 › 테마」"),
             "<b>설정 › 테마 › 앱 아이콘</b> — 추린 후보 8 중 고르기, 첫 칸 = 기본 「한 색 펜촉 불꽃」. 바꾸면 앱이 닫혀 확인 창을 거침. 그림은 약식 기호."),
    ]
    more = [
        ("모든 테마는 다크 모드에 대응. 테마는 설정에서 바꾸고 플러그인 파일로 추가.", "2026-12-07", "범위 문서 「설정 › 테마」"),
        ("아이콘은 앱에 미리 넣어 빌드(activity-alias) — 플러그인 데이터로는 추가 불가.", "2026-12-08", "범위 문서"),
        ("시작 장면 = 「먹 한 방울」, 1.6초 + 퇴장 0.25초 강제 재생, 반복 · 섬광 없음, 동작 줄이기면 장면 없이.", "2026-12-08", "기능별 시안 7번 · 범위 문서"),
        ("테마가 탐정이고 큰 연출이 켜져 있으면 시작 장면 = 액체 은 스플래시, 아니면 「먹 한 방울」.", "2026-12-09", "패치 노트 연출 붙일 곳(설문)"),
        ("화면 효과 처음 값 — 뒤 배경 어둡게만 · 서리유리 적당히 · 연결 줄 보통 · 홈 배치 전체 화면.", "2026-12-09", "탐정 7판 확정 요약"),
        ("홈 보기 처음 값 = 현상 액자 (새로 설치할 때만, 이미 쓰던 사용자는 그대로).", "2026-12-10", "패치 노트 0.4.0.4(사용자 결정)"),
        ("플렉스 모드(반쯤 접은 자세) 화면은 두지 않음 — 사용자 기기 미지원. 커버 · 펼친 화면만.", "2026-12-09", "탐정 7판"),
        ("다른 앱 공유 메뉴의 이름은 늘 「조사 노트에 담기」.", "2026-12-09", "범위 문서 용어 · 말투"),
    ]
    body = f"""
{section("화면", "", rowwrap(shots))}
{section("시작 장면 「먹 한 방울」", "아이콘마다 같은 줄거리. 그림은 기본 아이콘 기준 약식.",
         f'<div style="display:flex;gap:24px;flex-wrap:wrap;align-items:flex-start">{"".join(P.ink_drop_strip())}</div>' + ok("2026-12-08", "기능별 시안 7번 · 범위 문서"))}
{section("함께 확정된 규칙", "", rules(more))}
"""
    return page(here, "확정 5 · 설정", W, 1880, body, "confirmed", "확정 영역 · 5 / 7",
                "확정 5 · 설정", "테마 · 앱 아이콘 · 시작 장면 · 용어 · 말투 · 화면 효과. 0.4.0.2–0.4.0.4에 시안 없이 들어간 설정 줄(유리 · 자동 해상도 · 주사율)은 검토 C에 있다.")


# ════════════════════════════════════════════════════════════
# 확정 6 · 모션 · 연출
# ════════════════════════════════════════════════════════════

def board_motion():
    here = "confirmed/Motion.dc.html"
    def table(rows):
        head = (f'<div style="display:grid;grid-template-columns:200px minmax(0,1fr) 220px 260px;gap:14px;padding:8px 0;'
                f'border-bottom:1.5px solid {INK};font-size:12px;font-weight:700"><span>무엇</span><span>모양</span><span>길이</span><span>확정 · 근거</span></div>')
        body = "".join(
            f'<div style="display:grid;grid-template-columns:200px minmax(0,1fr) 220px 260px;gap:14px;padding:9px 0;'
            f'border-bottom:1px solid {SEL};font-size:13px;line-height:1.55;align-items:baseline"><b>{a}</b><span>{b}</span>'
            f'<span class="mt" style="font-size:12.5px">{c}</span><span style="display:flex;gap:6px;align-items:baseline">'
            f'<span class="pill ok" style="font-size:11px;padding:2px 8px">확정</span><span class="mt">{d}</span></span></div>'
            for a, b, c, d in rows)
        return f'<div class="card">{head}{body}</div>'
    base = [
        ("시트", "누른 + 에서 펼쳐짐", "0.2초", "12-08 · 기능별 시안 6번"),
        ("사이드 패널", "옆에서 밀어 넣기", "—", "12-08 · 기능별 시안 6번"),
        ("나타나고 사라지기", "일반 페이드(디더 디졸브 쓰지 않음)", "—", "12-08 · 패치 노트"),
        ("장면 모드 입력란", "왼쪽 버튼이 제자리 가운데로 작아지고 입력란이 넓어짐", "0.2초 안팎", "12-08 · 기능별 시안 6번"),
        ("순간 효과", "화자 전환 링 · 저장 빛 두 가지", "0.9초, 한 번", "12-07 · 브리프 §0-3"),
        ("공통", "반복 애니메이션 없음 · 밝기 깜빡임 없음 · 동작 줄이기면 끄거나 교차 페이드", "—", "12-07 · 12-09 · 범위 문서"),
    ]
    det = [
        ("화면 전환 셋", "장 넘기기 물결(가득 덮음 단계 포함) · 검은 태양 · 수은 막", "물결 앞 960 · 뒤 700ms", "12-09 · 탐정 7 · 9판"),
        ("순간 효과 넷", "스플래시 · 저장 · 사건 해결 · 연결 · 새 단서", "—", "12-09 · 탐정 6판 · 범위 문서"),
        ("사건 해결", "사건 문서를 보관(종결)하면 가운데 220dp 띠 안에서 금 리본 감김 + 은 줄기 둘 맞붙음, 누르면 닫힘", "1.8초 뒤 사라짐", "12-09 · 패치 노트(사용자 확인)"),
        ("홈 「열기」", "모래시계가 한 덩이로 녹아 화면을 덮었다 밀려 올라가며 개요", "앞 1800 · 뒤 1500ms", "12-09 · 9판 보충 3 설문"),
        ("홈 보기 바꿈", "「녹아 다시 굳음」 — 설정 미리보기에서만 보여 줌", "녹기 420 · 퍼짐 260 · 굳음 320ms", "12-09 · 9판 보충 3 설문"),
        ("홈 누르기", "살짝 반응만(모래시계 기울며 출렁 / 액자 눌림)", "340 / 320ms", "12-09 · 탐정 9판"),
        ("늘 도는 연출", "모래시계 · 리본만", "60fps", "12-09 · 탐정 7판"),
        ("연결 줄 두께", "순간 효과 부풂 몫 + 노드 쉬는 선 폭 .78 · 1 · 1.22배(보통 = 지금)", "—", "12-09 · 패치 노트"),
    ]
    body = f"""
{section("기본 모션 (모든 테마)", "곡선은 앱 CvMotion 셋(표준 · 강조 감속 · 강조 가속)만.", table(base))}
{section("탐정 연출 (탐정 테마 · 큰 연출 켬)", "앱 0.4.0.0에 「탐정 시안 전부」로 들어간 것 가운데 사용자 답이 기록된 것만. 규칙 예외 재질(액체 은 · 금 · 유리 · 밀랍)은 순간 · 모양 · 전환에만.", table(det))}
"""
    return page(here, "확정 6 · 모션 · 연출", W, 1300, body, "confirmed", "확정 영역 · 6 / 7",
                "확정 6 · 모션 · 연출", "움직임의 값. 탐정 1판 모션 어휘 M1–M12는 쓸지 정하지 않아 검토 A에 있다.")


# ════════════════════════════════════════════════════════════
# 확정 7 · 웹 방향
# ════════════════════════════════════════════════════════════

def web_schematic(label=True):
    side = (f'<div style="width:190px;border-right:1px solid {LINE};background:{CONT};padding:14px 12px;display:flex;flex-direction:column;gap:8px">'
            f'<div style="font-size:12px;font-weight:700">Civilight</div>'
            + "".join(f'<div style="height:10px;border-radius:5px;background:{SEL};width:{w}%"></div>' for w in (90, 70, 80, 60, 75, 55)) +
            f'<div style="flex:1"></div><div style="display:flex;align-items:center;gap:8px;padding-top:10px;border-top:1px solid {LINE}">'
            f'<span style="width:26px;height:26px;border-radius:50%;border:1.5px solid {INK};display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700">작</span>'
            f'<span style="font-size:11px">로그인 프로필</span></div></div>')
    center = (f'<div style="flex:1;display:flex;justify-content:center;padding:26px 20px;position:relative">'
              f'<div style="width:360px;display:flex;flex-direction:column;gap:10px">'
              + "".join(f'<div style="height:10px;border-radius:5px;background:{SEL};width:{w}%"></div>' for w in (40, 100, 92, 96, 70, 100, 85)) +
              f'</div><div style="position:absolute;right:18px;top:40px;width:180px;background:{SURF};border:1px solid {LINE};border-radius:14px;'
              f'box-shadow:0 6px 18px rgba(0,0,0,.12);padding:12px;display:flex;flex-direction:column;gap:7px">'
              f'<div style="font-size:11px;font-weight:700">떠 있는 보조 단</div>'
              + "".join(f'<div style="height:8px;border-radius:4px;background:{SEL};width:{w}%"></div>' for w in (80, 60, 70)) +
              f'</div></div>')
    return (f'<div style="border:1px solid {OUT};border-radius:16px;overflow:hidden;background:{SURF};height:340px;display:flex">'
            f'{side}{center}</div>')


def board_web():
    here = "confirmed/Web.dc.html"
    cards = [
        ("웹 서비스식 화면", "Notion 웹 · ChatGPT · Gemini처럼 — 휴대폰 화면(바닥 시트 · 큰 터치 단추)을 그대로 옮기지 않는다. 왼쪽 접는 사이드바 + 가운데 고정 폭 단."),
        ("오른쪽 보조 단 = 떠 있는 팝업", "늘 서 있는 세 번째 단이 아니라 필요할 때 떠 있는 판(비대칭). 왼쪽 사이드바와 짝을 맞추지 않는다."),
        ("로그인 프로필 관리", "로그인한 사람의 프로필을 관리하는 자리가 필요하다. 그림의 왼쪽 아래 자리는 예시 — 위치는 확정 아님."),
    ]
    c = "".join(f'<div class="card" style="display:flex;flex-direction:column;gap:10px"><h3 class="h3">{t}</h3>'
                f'<p style="margin:0;font-size:13px;line-height:1.6">{d}</p>{ok("2026-12-10", "사용자 방향 · 작업 지시")}</div>'
                for t, d in cards)
    body = f"""
{section("확정된 방향 셋", "웹 버전은 2026-12-10에 사용자가 방향만 정했다. 아래 셋만 확정이다.", f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">{c}</div>')}
{section("방향을 그림으로", "배치 개념도일 뿐 화면 시안이 아니다. 단 폭 · 메뉴 자리 · 팝업 내용은 정하지 않았다.", web_schematic())}
<div class="dcard" style="display:flex;justify-content:space-between;align-items:center;gap:20px">
<p style="margin:0;font-size:13.5px;line-height:1.6">화면별 세부(원고 · 위키 · 새 문서 창 · 단축키 · 주소 · 로그인 · 동기화)는 Mac 세션이 지금 앱에 반영 중이다. 사용자가 아직 보지 않았으므로 <b>검토 B</b>에 둔다.</p>
<a href="../review/WebDetail.dc.html" style="white-space:nowrap;font-size:13px;font-weight:700">검토 B로 →</a></div>
{src_line("근거: 작업 지시(2026-12-10 사용자 방향) · <code>research/web-interface.md</code>(브랜치 <code>claude/google-login-web-integration-f562be</code>) · 범위 결정 「웹 버전 · Google Drive 연동」(같은 브랜치 <code>docs/00-scope.md</code>).")}
"""
    return page(here, "확정 7 · 웹 방향", W, 1240, body, "confirmed", "확정 영역 · 7 / 7",
                "확정 7 · 웹 방향", "웹 버전에서 확정된 것은 방향 셋뿐이다. 세부 화면은 이 판에 넣지 않았다.")


# ════════════════════════════════════════════════════════════
# 검토 A · 고르기 전 후보안
# ════════════════════════════════════════════════════════════

def cand(title, desc, inner="", rec=False):
    r = (f'<span class="mt" style="font-size:11px">시안 쪽 추천</span>' if rec else "")
    return (f'<div class="dcard" style="flex:1;min-width:0;display:flex;flex-direction:column;gap:10px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;gap:8px"><h3 class="h3">{title}</h3>{r}</div>'
            f'{inner}<p style="margin:0;font-size:12.5px;line-height:1.6">{desc}</p>{radio()}</div>')


def group(title, why, cands, status=None):
    st = status or wait()
    return (f'<section style="display:flex;flex-direction:column;gap:14px">'
            f'<div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap"><h2 class="h2">{title}</h2>{st}</div>'
            f'<p class="mt" style="margin:-6px 0 0;font-size:13px">{why}</p>'
            f'<div style="display:flex;gap:18px;align-items:stretch">{"".join(cands)}</div></section>')


def board_pick():
    here = "review/Pick.dc.html"
    det_rows = [
        ("서재", "표지 책장 + 금 자막 선", "사건 파일 서랍 — 탭 달린 카드", "단서판 서재 — 판 위 카드"),
        ("프로젝트 개요", "사건 개요서 — 넓은 표지 + 자막 선", "색인 카드 서랍", "2열 분류 타일"),
        ("원고", "조용한 기록 — 장 머리 금 선", "진술 기록부 — 세로선 + 블록 번호", "독백 여백 — 넓은 여백"),
        ("위키 문서", "신상 기록 카드 — 금 모서리 인포박스", "사건 파일 탭 — 서류철 탭 머리", "도판 + 본문 — 큰 초상 액자"),
        ("추리 보드", "흑백 단서판 — 점 격자 · 끝 원 선 · 빈 슬롯", "보드 + 아래 접는 단서고 서랍", "먹 판 전체(규칙 예외)"),
        ("조사 수첩", "수첩 목록 — 고정 금 핀 · 줄", "색인 카드 격자", "쪽지 더미"),
        ("사건 연표", "세로 연표 + 끝 원 선 + 금 연도", "사건 일지 — 큰 연도 열", "가지 연표"),
        ("기밀 서고 잠금", "봉인 — 금 원 + 자물쇠", "서고 문 — 두 세로선 + 열쇠 구멍", "봉투 — 접힌 덮개 선"),
        ("설정", "목록 + 자막 선", "서류철 구획", "미리보기 한 장 위"),
    ]
    det = (f'<div style="display:grid;grid-template-columns:140px repeat(3,minmax(0,1fr));gap:0;border:1.5px dashed {OUT};border-radius:16px;overflow:hidden;background:{SURF}">'
           + "".join(f'<div style="padding:10px 14px;font-size:12px;font-weight:700;background:{CONT}">{h}</div>' for h in ("화면", "가 (시안 추천)", "나", "다"))
           + "".join(f'<div style="padding:9px 14px;font-size:12.5px;border-top:1px solid {SEL};{"font-weight:700" if i == 0 else ""}">{v}</div>'
                     for r in det_rows for i, v in enumerate(r))
           + '</div>')

    rel_row = (f'<div style="border:1px solid {LINE};border-radius:10px;overflow:hidden;font-size:12px">'
               + "".join(f'<div style="display:flex;justify-content:space-between;padding:7px 10px;border-top:1px solid {CONT}"><span>{a}</span>'
                         f'<span style="color:{LINK}">{b}</span></div>' for a, b in (("무진", "스승"), ("등불조합", "소속"), ("여울", "소꿉친구"))) + '</div>')
    rel_chip = ('<div style="display:flex;gap:6px;flex-wrap:wrap">'
                + "".join(f'<span style="border:1px solid {LINE};border-radius:999px;padding:3px 10px;font-size:12px">{a}</span>' for a in ("무진", "등불조합", "여울"))
                + '</div>')
    prof_a = P.avatar("하", 40)
    prof_b = (f'<span style="width:40px;height:40px;border-radius:50%;background:#EFECF6;display:flex;align-items:center;'
              f'justify-content:center;font-size:17px;font-weight:700;color:{LILAC}">하</span>')

    body = f"""
<section style="display:flex;flex-direction:column;gap:14px">
 <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap"><h2 class="h2">탐정 1판 · 화면 배치 9화면 × 3안</h2>{wait()}</div>
 <p class="mt" style="margin:-6px 0 0;font-size:13px">2026-12-09 탐정 모션 · 배치 시안 1판. 시안은 「9화면 모두 가」를 추천했지만 사용자 답은 기록에 없다(탐정 README 7절 질문 1). 0.4.0.0의 「탐정 시안 전부」 목록에도 이 배치는 없다.</p>
 {det}
</section>
<section style="display:flex;flex-direction:column;gap:14px">
 <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap"><h2 class="h2">탐정 1판 · 모션 어휘 M1–M12를 쓸지</h2>{wait()}</div>
 <p class="mt" style="margin:-6px 0 0;font-size:13px">금 자막 선(M1) · 단서 카드 놓기(M2) · 선 잇기(M3) · 이어진 단서 밝히기(M4) · 주시(M5) · 봉인(M6) · 먹 번짐 저장(M7) · 막 오름(M8) · 사건 파일 펼치기(M9) · 색인 카드 빈 화면(M10) · 새 단서 표식(M11) · 되감기(M12). 질문 3 · 4 · 6 답 없음.</p>
 <div style="display:flex;gap:18px">
 {cand("저장 순간 · 지금", "기존 저장 빛 0.9초 발광(확정 6의 순간 효과).", "", False)}
 {cand("저장 순간 · M7 먹 번짐", "발광 보라 옅은 원이 번짐 900ms 한 번. 기존 발광을 대신할지.", "")}
 {cand("금 자막 선 범위 · 넓게", "서재 · 개요 · 원고 장 머리 · 위키 머리 · 조사 수첩 · 연표 · 설정 제목.", "", True)}
 {cand("금 자막 선 범위 · 좁게", "서재와 문서 머리 둘만.", "")}
 </div>
</section>
{group("위키 관계 표시 · 행 / 칩", "2026-12-07 기능별 시안 검토에서 「행 추천 — 사용자 확인 전」, 「차이 설명 후 다시 결정」으로 남음. 지금 앱은 행.",
       [cand("행", "관계 이름이 보인다. 지금 기능별 시안 4번 · 앱이 쓰는 모양.", rel_row, True), cand("칩", "짧고 가볍지만 관계 이름이 숨는다.", rel_chip)])}
{group("원고 프로필 원", "탐정 8판에서 확정 시안 2의 테두리 원으로 맞췄고, 탐정 테마의 옅은 면 원이 더 나은지는 열어 둠(탐정 README 질문 38).",
       [cand("테두리 원 (지금 앱)", "먹 1.5 선 · 흰 바탕.", prof_a, True), cand("옅은 면 원", "탐정 테마의 라일락 옅은 면.", prof_b)])}
{group("펼친 화면 · 서재 → 개요 전환", "탐정 README 질문 32 — 답 없음.",
       [cand("기본 컨테이너 변환", "카드가 커지며 개요가 됨.", "", True), cand("수은 막", "탐정 전환 셋 가운데 하나를 여기에도.", "")])}
{group("이름 · 「추리 보드」 / 「단서판」", "실버 팰리스 보도 · 개발 표기는 「단서판」, 용어 제안서는 「추리 보드」. 지금 앱 탐정 용어는 「추리 보드」(탐정 README 질문 2 답 없음).",
       [cand("추리 보드 (지금 앱)", "용어 제안서 · 시안 18.", "", True), cand("단서판", "참고작 표기와 같음.", "")])}
"""
    return page(here, "검토 A · 고르기 전 후보안", W, 2240, body, "review", "검토 영역 · A",
                "검토 A · 고르기 전 후보안", "후보를 나란히 놓았다. 어느 칸도 고르지 않은 상태 — 빈 동그라미. 사용자가 고르면 고른 안만 확정 판으로 옮기고 나머지는 보관으로 보낸다.")


# ════════════════════════════════════════════════════════════
# 검토 B · 웹 세부 화면
# ════════════════════════════════════════════════════════════

def board_webdetail():
    here = "review/WebDetail.dc.html"
    items = [
        ("원고 화면 = 대화 화면 틀", "가운데 좁은 고정 폭 단에 블록이 쌓이고 입력란은 아래. 처음엔 가운데 → 쓰기 시작하면 아래(ChatGPT · Gemini식).", applied()),
        ("위키 문서 = Notion식 본문", "가운데 약 720px 단, 마우스를 올리면 블록 옵션, 오른쪽 떠 있는 판에 목차 · 관계.", applied()),
        ("새 문서 · 새 프로젝트", "바닥 시트 대신 가운데 작은 창 또는 그 자리 입력.", applied()),
        ("마우스 · 키보드", "줄 높이 · 단추를 마우스 크기로, 올림 상태 · 툴팁 · 오른쪽 클릭 메뉴 · 흔한 단축키 · Esc로 닫기.", applied()),
        ("주소", "화면마다 주소가 바뀌어 새로고침 · 브라우저 뒤로 · 앞으로가 됨.", applied()),
        ("웹 첫 화면", "휴대폰 「사무소」 무대 대신 할 일이 바로 보이는 화면.", applied()),
        ("사이드바 너비", "너비 조절 · 마우스를 올리면 전체 제목.", applied()),
        ("웹 전용 알림 · 「불러오는 중…」", "웹 이식 때 시안 없이 임시로 넣음(2026-12-10 세션 기록).", applied("앱에 들어감 · 시안 없음")),
        ("로그인 · 동기화 설정 · 충돌 창 · 웹 파일 열기", "Google 로그인 + Drive 연동 화면. 범위 문서에 「시안 → 확인 → 반영」으로 적힘. 시안 아직 없음.", wait("시안 전")),
    ]
    rows = "".join(
        f'<div style="display:grid;grid-template-columns:260px minmax(0,1fr) 280px;gap:16px;padding:12px 0;border-bottom:1px solid {SEL};align-items:baseline">'
        f'<b style="font-size:13.5px">{t}</b><span style="font-size:13px;line-height:1.6">{d}</span><span>{s}</span></div>'
        for t, d, s in items)
    body = f"""
<div class="dcard" style="display:flex;flex-direction:column;gap:10px">
 <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">{applied()}{chk("세부 목록은 Mac 세션 기록으로 맞출 것")}</div>
 <p style="margin:0;font-size:13.5px;line-height:1.65">아래는 <code>research/web-interface.md</code>(2026-12-10) 1 · 2절에서 나온 세부 항목이다. Mac 세션이 지금 앱에 반영 중이라 이 세션은 실제로 무엇이 들어갔는지 앱 저장소에서 확인하지 못했다. 사용자가 웹에서 보고 고르기 전까지 모두 미확정이다.</p>
</div>
{section("세부 항목", "", f'<div class="dcard">{rows}</div>')}
{section("세부 배치 그림 (참고)", "확정 7의 개념도와 같은 틀. 단 폭 · 팝업 내용 · 프로필 자리는 고르기 전.", f'<div style="border:1.5px dashed {OUT};border-radius:18px;padding:14px">{web_schematic()}</div>')}
"""
    return page(here, "검토 B · 웹 세부 화면", W, 1460, body, "review", "검토 영역 · B",
                "검토 B · 웹 세부 화면", "웹 버전의 화면별 세부. 방향 셋(확정 7)을 뺀 나머지는 여기 있다.")


# ════════════════════════════════════════════════════════════
# 검토 C · 확정 여부 확인 필요
# ════════════════════════════════════════════════════════════

def mini_lib(btn_bg, btn_fg, plus_bg, plus_fg, label):
    return (f'<div style="border:1px solid {LINE};border-radius:14px;background:{SURF};padding:10px;display:flex;flex-direction:column;gap:8px;position:relative;height:150px">'
            f'<div style="font-size:11px;font-weight:700">서재</div>'
            f'<div style="display:flex;gap:8px;align-items:center">{P.cover(28, 38)}<span style="flex:1;font-size:10px">유리등 항로</span>'
            f'<span style="padding:4px 10px;border-radius:999px;font-size:10px;font-weight:700;background:{btn_bg};color:{btn_fg}">이어 쓰기</span></div>'
            f'<div style="display:flex;gap:6px">{P.cover(28, 38)}{P.cover(28, 38)}{P.cover(28, 38)}</div>'
            f'<span style="position:absolute;right:10px;bottom:10px;width:30px;height:30px;border-radius:10px;background:{plus_bg};'
            f'border:1px solid {LINE};display:flex;align-items:center;justify-content:center">{icon("plus", 15, plus_fg, 2)}</span>'
            f'<span class="mt" style="position:absolute;left:10px;bottom:8px;font-size:9.5px">{label}</span></div>')


def board_check():
    here = "review/Check.dc.html"
    color_plan = "".join(
        f'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:8px"><b style="font-size:13px">{t}</b>{m}{radio()}</div>'
        for t, m in (
            ("가 · 0.1.0.0", mini_lib(VIOLET, SURF, VIOLET, SURF, "넓은 버튼 둘 다 보라")),
            ("나 · 0.1.1.0", mini_lib(INK, SURF, SURF, INK, "보라를 많이 뺌")),
            ("다", mini_lib(INK, SURF, INK, SURF, "넓은 버튼 둘 = 먹")),
            ("라", mini_lib(SURF, INK, INK, SURF, "다른 배분")),
        ))
    def card(title, why, inner, status=None):
        st = status or chk()
        return (f'<div class="dcard" style="display:flex;flex-direction:column;gap:12px">'
                f'<div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap"><h3 class="h3" style="font-size:17px">{title}</h3>{st}</div>'
                f'<p style="margin:0;font-size:13px;line-height:1.65">{why}</p>{inner}</div>')
    gold = (f'<div style="display:flex;gap:24px">'
            + "".join(f'<div style="display:flex;flex-direction:column;gap:6px;align-items:flex-start"><span style="width:120px;height:4px;background:{c}"></span>'
                      f'<span style="font-size:12px">{n}</span><span class="mt">{v}</span>{radio()}</div>'
                      for c, n, v in (("#B38C5F", "액자 금 (예전 값)", "#B38C5F"), ("#A08F7C", "회갈색 금 (지금 토큰 선)", "#A08F7C · 글자 #76685A"))) + '</div>')
    body = f"""
{card("색 배치 시안 9번 · 넓은 버튼과 보라의 자리", "캔버스 제목은 아직 「확인 대기」. 고른 기록은 없지만, 디자인 브리프 7번(넓은 주 버튼 = 먹)과 시안 10번 설명(「9번 시안의 「다」를 바탕으로」)이 「다」를 쓴다. 「다」로 확정해도 되는지 물을 것.",
      f'<div style="display:flex;gap:16px">{color_plan}</div>')}
{card("강조 금의 정확한 톤 · 발광 보라 값", "시안 10번 제목 「금 톤 확인 대기」. 그 뒤 탐정 테마 v1.1.0과 브리프 7번이 회갈색 금으로 바뀌었지만 금 톤을 따로 확인받은 기록은 없다. 발광 보라도 「추가 설정화를 받으면 다시 맞춤」으로 남아 있다.", gold)}
{card("시안 없이 앱에 들어간 설정 줄", "0.4.0.2 · 0.4.0.4에서 실기기 문제를 고치며 넣은 설정. 디자인 변경 절차(시안 → 컨펌 → 반영)를 거치지 않았다.",
      '<ul class="ul"><li>설정 「유리」 — 빛 머금음 · 맑게 (0.4.0.4)</li><li>「자동 해상도 조절」 끄기 (0.4.0.4)</li><li>평소 무대 / 전환 주사율 설정 · 발열 제어 (0.4.0.2, 사용자 요청으로 실기기 확인 전 릴리스)</li></ul>',
      applied())}
{card("탐정 몰입 용어의 홈 이름", "탐정 README는 「수사 본부(제안 — 답 없음)」 · 「응접실」을 열린 질문으로 두었고, 범위 문서는 「탐정 몰입 사무소」로 적었다. 어느 쪽인지 물을 것.",
      '<div style="display:flex;gap:24px">' + "".join(f'<div style="display:flex;flex-direction:column;gap:6px"><b style="font-size:14px">{n}</b><span class="mt">{d}</span>{radio()}</div>'
      for n, d in (("사무소", "범위 문서"), ("수사 본부", "탐정 README 제안"), ("응접실", "탐정 README 질문 35"))) + '</div>')}
{card("홈 빛 색의 또렷함", "모래시계 가운데 빛이 하얗게 차서 프로젝트 색이 은은하다(채도 1.9배로 올림). 더 또렷해야 하는지 답 없음(탐정 README 질문 34).", "")}
"""
    return page(here, "검토 C · 확정 여부 확인 필요", W, 1580, body, "review", "검토 영역 · C",
                "검토 C · 확정 여부 확인 필요", "기록끼리 엇갈리거나 결정 기록을 찾지 못한 것. 애매한 것은 확정 판에 넣지 않고 모두 여기 두었다.")


# ════════════════════════════════════════════════════════════
# 보관
# ════════════════════════════════════════════════════════════

def board_dropped():
    here = "archive/Dropped.dc.html"
    no = [
        ("시안 B 밤의 빛 · C 은빛 표현", "2026-12-07", "억지 은빛 · 광택, 과한 색"),
        ("라일락 레이븐 v0.3.0 검은 면 4곳 · 배치 나 · 다 · 글래스 실험 테마", "2026-12-07", "브리프 §0-6"),
        ("독바 · 파일 탐색기 시절 보드 · 5번 파일 구조 페이지", "2026-12-07", "화면 구조 다시"),
        ("3D 서재 책상", "2026-12-08", "사용자 「별로」"),
        ("디더 디졸브 · 장면 입력란 투명도 · 디더 안", "2026-12-08", "일반 페이드 · 가운데로 작아짐으로"),
        ("시작 장면 가(쓰다가 타오름) · 나(펜이 깡충) · 짧은 안 여덟", "2026-12-08", "「다 · 먹 한 방울」 고름"),
        ("말풍선 대사", "2026-12-09", "「원래 안 넣었던 것」 — 걷어냄"),
        ("액체 은 토글 · 스위치 · 버튼 테 · 검색 막대 테", "2026-12-09", "「썩 좋은 생각은 아닌 것 같네」"),
        ("전환 소용돌이 가 · 나 · 다 · 녹아 펼쳐짐", "2026-12-09", "탐정 7판"),
        ("홈 배치 가 · 나 · (ㄴ) 몰입 모드 · 밝은 무대", "2026-12-09", "탐정 8판"),
        ("홈 누르면 뒤집기 · 바뀌는 연출 1 · 2 · 4안 · 빛기둥 · 파편", "2026-12-09", "탐정 8 · 9판"),
        ("모래시계 금 먼지 · 반짝임 · 별 글린트 · 렌즈 줄기", "2026-12-09", "「상의한적 없는 것 같은데」"),
        ("플렉스 모드 화면", "2026-12-09", "기기 미지원"),
        ("색상 시안지 목록 블록 · 헥스 늘 보임 · 「다음」 이어 쓰기", "2026-12-09", "시안 19 설문 「접어 둔 것」"),
        ("연필 편집 모드 · 블록 밀기 · ⋮", "2026-12-08", "자물쇠 · 꾹 누르기로"),
        ("아이디어 노트(따로)", "2026-12-08", "조사 노트로 합침"),
    ]
    hold = [
        ("탐정 5판 재질 키트(17재질 × 23부품)", "2026-12-09", "「각 요소들이 너무 과한 느낌」"),
        ("푸른 불 · 크리스탈 바람개비 아이콘 · 스플래시", "2026-12-08", "보류 — git 기록"),
        ("앱 아이콘 설계 방법별 후보 16개", "2026-12-08", "추린 8을 고르는 데 쓴 탐색"),
        ("14번 위키 문서 입력 — 지금 모습(0.1.2.0 화면)", "2026-12-08", "고를 것 없는 기록, 15번으로 대체"),
    ]
    def lst(items, pill):
        return ('<div class="card" style="background:#fafafa">' + "".join(
            f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 120px 260px;gap:14px;padding:9px 0;border-bottom:1px solid {SEL};'
            f'align-items:baseline;color:{META}"><span style="font-size:13px;color:#4a4a4a">{t}</span>'
            f'<span>{pill}</span><span class="mt">{d} · {w}</span></div>' for t, d, w in items) + '</div>')
    body = f"""
{section("쓰지 않음", "사용자가 쓰지 않기로 했거나 다른 안으로 대체된 것. 원본은 git 기록 · 기존 캔버스 · 탐정 시안의 「쓰지 않음」 접기에 남아 있다.", lst(no, off()))}
{section("보류", "지금은 다루지 않기로 한 것. 다시 꺼내면 검토 A로 옮긴다.", lst(hold, off("보류")))}
"""
    return page(here, "보관 · 쓰지 않음 · 보류", W, 1440, body, "archive", "보관",
                "보관 · 쓰지 않음 · 보류", "확정도 검토도 아닌 기록. 앱에 넣지 않는다.")


# ════════════════════════════════════════════════════════════

BOARDS = [
    # (path, builder, page id, page name, w, h)
    ("Main.dc.html", board_main, "start", "목차 · 확정과 검토"),
    ("confirmed/Base.dc.html", board_base, "c1", "■ 확정 1 · 기조와 색"),
    ("confirmed/Structure.dc.html", board_structure, "c2", "■ 확정 2 · 화면 구조 · 홈 · 서재"),
    ("confirmed/Editor.dc.html", board_editor, "c3", "■ 확정 3 · 원고 · 노드"),
    ("confirmed/Wiki.dc.html", board_wiki, "c4", "■ 확정 4 · 위키 · 사건 · 조사 노트"),
    ("confirmed/Settings.dc.html", board_settings, "c5", "■ 확정 5 · 설정"),
    ("confirmed/Motion.dc.html", board_motion, "c6", "■ 확정 6 · 모션 · 연출"),
    ("confirmed/Web.dc.html", board_web, "c7", "■ 확정 7 · 웹 방향 (12-10)"),
    ("review/Pick.dc.html", board_pick, "rA", "□ 검토 A · 고르기 전 후보안"),
    ("review/WebDetail.dc.html", board_webdetail, "rB", "□ 검토 B · 웹 세부 (앱 반영 · 확인 전)"),
    ("review/Check.dc.html", board_check, "rC", "□ 검토 C · 확정 여부 확인 필요"),
    ("archive/Dropped.dc.html", board_dropped, "x", "— 보관 · 쓰지 않음 · 보류"),
]


def main():
    canvas = {
        "v": 3,
        "createdOnFiles": {"v": 1, "at": "2026-12-10T12:00:00Z"},
        "title": "Civilight Pro 인터페이스 — 확정과 검토",
        "launch": {"view": "canvas", "page": "start"},
        "pages": [{"id": pid, "name": name} for _, _, pid, name in BOARDS],
        "boards": {},
        "order": [],
        "notes": {},
        "designSystems": [],
    }
    import re
    for path, fn, pid, name in BOARDS:
        html = fn()
        m = re.search(r'"\$preview":\{"width":(\d+),"height":(\d+)\}', html)
        w, h = int(m.group(1)), int(m.group(2))
        full = os.path.join(OUT_DIR, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(html)
        title = re.search(r"<title>(.*?)</title>", html).group(1)
        canvas["boards"][path] = {"x": 0, "y": 0, "w": w, "h": h, "title": title, "page": pid}
        canvas["order"].append(path)
        print(f"{path}: {len(html):,} bytes, {w}×{h}")
    with open(os.path.join(OUT_DIR, "canvas.json"), "w", encoding="utf-8") as f:
        json.dump(canvas, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
