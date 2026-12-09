"""0. 개요 보드(Main.dc.html) + canvas.json 조립.

페이지 순서: ★ 화면 구조 · 과업 흐름(단색) → 0 · 개요 → 1~5 기능(컬러) → 6~8 모션·스플래시·앱 아이콘.
이전 시안(독바·파일 탐색기 시절의 home/editor/map/wiki/file/theme 보드)은 2026-12-08에 지웠다. git 기록에 남아 있다.
"""
import json, sys, importlib
from pathlib import Path
from lib import *

ROOT = Path(sys.argv[1])  # design/features/project

# (보드 파일, 페이지 id, 번호, 이름, 한 줄 설명)
FEATS = [
    ("pages/Home.dc.html", "home", "1", "서재 · 개요 · 분류", "서재(이어 쓰기·프로젝트), 개요 = 분류 목록, 분류 페이지(소속 위계), 새 문서 시트, 사이드 패널"),
    ("pages/Editor.dc.html", "editor", "2", "원고 · 채팅형 에디터", "장 목록, 대사·지침·장면 블록, 모드별 입력란(화자 프로필·첨부·넓게)"),
    ("pages/Nodes.dc.html", "nodes", "3", "노드", "화면보다 큰 캔버스, 노드 고르기·선 잇기·관계 이름"),
    ("pages/Wiki.dc.html", "wiki", "4", "위키", "찾기·분류 칩·카드 목록 → 세부(인포박스·번호 섹션·관계)"),
    ("pages/Theme.dc.html", "theme", "5", "설정 › 테마 · 앱 아이콘", "밝기, 테마 카드(고르는 즉시 바뀜), 파일에서 테마 불러오기, 앱 아이콘 8개 격자 · 바꾸기 확인"),
    ("motion/Transitions.dc.html", "motion", "6", "화면 전환 · 모션", "화면 이동·시트·팝오버·내용 교체의 시간과 곡선, 동작 줄이기"),
    ("motion/Splash.dc.html", "splash", "7", "스플래시 · 앱 시작", "먹 한 방울 · 아이콘마다 · 1~2초 강제 재생 · 반복 없음"),
    ("motion/Icon.dc.html", "icon", "8", "앱 아이콘", "적응형 아이콘(배경·전경·단색) 후보"),
    ("pages/ColorPlan.dc.html", "colorplan", "9", "색 배치 시안 (확인 대기)", "넓은 버튼(이어 쓰기 · 새로 추가)과 보라의 자리 — 네 안 비교"),
    ("pages/Accents.dc.html", "accents", "10", "강조색 역할 분담 (나 선택)", "캐릭터 색 여섯(보라 · 남보라 · 금 · 라일락 · 은 · 발광)에 한 가지 일씩 — 나: 고른 것에 옅은 면, 링크는 누를 때만"),
    ("pages/HomePlan.dc.html", "home-plan", "11", "서재를 메인 홈답게 (가 + 펼침 2 선택)", "가 표지 책장(새 프로젝트 = 오른쪽 아래 떠 있는 버튼) · 나 원고 한 장 · 다 작품 격자"),
    ("pages/Confirm.dc.html", "confirm", "12", "확인할 것 넷 (0.2.0.0 반영)", "선반 표지 3:4 따로 맞추기 · 즐겨찾기 금 별 · 표지 ⋮ 메뉴 · 원고 블록은 꾹 눌러 메뉴 · 끌기(밀기 뺌) · 다크의 링크 누름 면"),
    ("pages/Panels.dc.html", "panels", "13", "사이드 패널 두 개 (0.2.0.0 반영)", "서재 패널(서재 · 즐겨찾기 · 조사 노트 · 가린 항목 · 설정) · 프로젝트 패널(홈 · 프로젝트 설정 · 즐겨찾기 버튼 + 찾기 막대) · 가리기 · 풀기 확인 창"),
    ("pages/WikiInput.dc.html", "wiki-input", "14", "위키 문서 입력 — 지금 모습", "0.1.2.0 실제 화면으로 본 만들기 · 편집 · 링크 · 각주 · 관계, 화면 뒤 규칙, 걸리는 곳 A–M(고칠 곳 고르기)"),
    ("pages/WikiBlocks.dc.html", "wiki-blocks", "15", "위키 문서 입력 2안 (0.2.0.0 반영)", "새 문서 시트 하나(긴 캡슐 · 소속 위계) · 자물쇠 보기 모드 · 글쇠판 위 도구 막대(링크 · 각주) · 블록 본문(인용 · 콜아웃 · 이미지 · 노드) · 글자 서식(굵게 · 기울임 · 취소선 · 스포일러) · 꾹 눌러 메뉴 · 끌기"),
    ("pages/Timeline.dc.html", "timeline", "16", "사건 · 연표 (확인 대기)", "사건 = 여섯째 기본 분류, 「때」 한 칸(연도 · ~경 · 대신 보일 글), 속한 사건 = 소속, 연표 = 사건 분류 페이지의 때 순서 목록, 「이 문서가 나오는 사건」"),
    ("pages/Notes.dc.html", "notes", "17", "조사 노트 (확인 대기)", "서재 패널의 프로젝트 밖 노트 — 메모장처럼 바로 쓰기 + 조사 자료 모으기, 일반 문서 · 노드"),
    ("pages/Terms.dc.html", "terms", "18", "설정 › 용어 · 말투 (확정 · 반영)", "용어 표준 · 탐정 · 탐정 몰입 × 말투 조수체 · 탐정 독백체 — 설정 배치 두 안, 처음 기본값, 남은 이름 고르기"),
    ("pages/Swatch.dc.html", "swatch", "19", "위키 「색상 시안지」 블록 (결정 반영 · 컨펌 대기)", "본문 블록 여덟째 — 색 하나 = 블록 하나, 헥스는 칩을 누를 때만, 색 고르기 공용 부품(막대 | 판 전환 · 사진에서 고르기), 조사 노트 메모에도, 대표색(규칙 예외 · 기본 꺼짐)"),
]


def main_board():
    W, H = 1280, 820
    tiles = "".join(f"""<div style="display: flex; flex-direction: column; gap: 6px; padding: 18px; border: 1px solid var(--line); border-radius: 16px; background: var(--surf); color: var(--ink); min-height: 112px">
      <span style="font: 600 12px/1 {SANS}; color: var(--ink2)">페이지 {n}</span>
      <span style="font: 700 18px/1.3 {SERIF}">{t}</span>
      <span style="font-size: 13px; line-height: 1.5; color: var(--ink2)">{d}</span></div>"""
                    for f, pid, n, t, d in FEATS if (ROOT / f).exists())
    sw = lambda v, label: f'<div style="display: flex; flex-direction: column; gap: 4px; align-items: center; font-size: 11px; color: var(--ink2)"><span style="width: 44px; height: 30px; border-radius: 8px; background: var({v}); border: 1px solid var(--line)"></span>{label}</div>'
    swatches = "".join(sw(v, l) for v, l in (("--bg", "바탕"), ("--surf", "표면"), ("--sc", "컨테이너"), ("--line", "머리카락 선"), ("--ink2", "보조 글자"), ("--ink", "글자"),
                                             ("--inv", "반대 색 띠"), ("--act", "동작"), ("--sel", "선택 바탕"), ("--mark", "표식(금)")))
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("모든 보드 위쪽의 이 띠에서 라이트/다크를 바꾼다 · 재생(Play)하면 눌러 볼 수 있는 보드가 있다")}
<div style="padding: 32px 36px; display: flex; flex-direction: column; gap: 22px">
  <div><h1 style="margin: 0; font: 700 32px/1.2 {SERIF}">Civilight Pro · 기능별 시안</h1>
    <p style="margin: 8px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 860px">먼저 「★ 화면 구조 · 과업 흐름」(단색)에서 화면 구조와 누르는 순서를 정했고, 같은 화면을 기본 테마 라일락 레이븐으로 칠한 것이 1~5번이다. 6~8번은 모션·스플래시·앱 아이콘. 예시 세계관 「유리등 항로」는 시안용 가상 내용.</p></div>
  <div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px">{tiles}</div>
  <div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px">
    <section style="padding: 16px 18px; border: 1px solid var(--line); border-radius: 16px; background: var(--surf)">
      <h2 style="margin: 0 0 12px; font-size: 14px">색 역할 (라일락 레이븐)</h2>
      <div style="display: flex; gap: 10px; flex-wrap: wrap">{swatches}</div>
    </section>
    <section style="padding: 16px 18px; border: 1px solid var(--line); border-radius: 16px; background: var(--surf); font-size: 13px; line-height: 1.65; color: var(--ink2)">
      <h2 style="margin: 0 0 8px; font-size: 14px; color: var(--ink)">공통 규칙</h2>
      반대 색 띠는 <b style="color: var(--ink)">장면 블록과 사이드 패널 두 곳만</b> · 바이올렛 = 동작·선택, 금색 = 표식만 · 종류는 색이 아니라 모양으로 · 새 문서는 어디서든 오른쪽 아래 떠 있는 + · 순간 효과는 화자 전환·저장 두 번 · 글래스·광택·상시 글로우·반복 애니메이션 없음 · 동작 줄이기 설정이면 모션 끔 · 미리보기 글꼴: 프리텐다드 → Noto Sans KR 대체
    </section>
  </div>
</div>
</div>"""
    (ROOT / "Main.dc.html").write_text(page("기능별 시안 · 개요", W, H + 48, body, "    return { ...base };"), encoding="utf-8")
    return W, H + 48


def preview_size(path):
    s = path.read_text(encoding="utf-8")
    i = s.index('"$preview"')
    j = s.index("}", i)
    d = json.loads("{" + s[i:j + 1] + "}")["$preview"]
    return d["width"], d["height"]


def titles_of(module):
    try:
        return importlib.import_module(module).TITLES
    except Exception:
        return {}


def build_canvas():
    pages, boards, order, notes = [], {}, [], {}
    flow_t = titles_of("flow")
    if (ROOT / "flow" / "Structure.dc.html").exists():
        pages.append({"id": "flow", "name": "★ 화면 구조 · 과업 흐름 (단색)"})
        y = 0
        for name in ["Structure", "Screens", "Composer", "Task1", "Task2", "Task3", "Task4", "Task5", "Task6"]:
            k = f"flow/{name}.dc.html"
            fw, fh = preview_size(ROOT / k)
            boards[k] = {"x": 0, "y": y, "w": fw, "h": fh, "title": flow_t.get(k, name), "page": "flow"}
            order.append(k)
            y += fh + 120
    pages.append({"id": "overview", "name": "0 · 개요"})
    mw, mh = preview_size(ROOT / "Main.dc.html")
    boards["Main.dc.html"] = {"x": 0, "y": 0, "w": mw, "h": mh, "title": "개요", "page": "overview", "is_interactive": True}
    order.append("Main.dc.html")
    titles = {**titles_of("color"), **titles_of("motion"), **titles_of("colorplan"), **titles_of("accents"), **titles_of("home"), **titles_of("confirm"), **titles_of("panels"), **titles_of("wikiinput"), **titles_of("wikiblocks"), **titles_of("timeline"), **titles_of("notes"), **titles_of("terms"), **titles_of("swatch")}
    for f, pid, n, t, _ in FEATS:
        if not (ROOT / f).exists():
            continue
        pages.append({"id": pid, "name": f"{n} · {t}"})
        w, h = preview_size(ROOT / f)
        boards[f] = {"x": 0, "y": 0, "w": w, "h": h, "title": titles.get(f, f"{n} · {t}"), "page": pid, "is_interactive": True}
        order.append(f)
    canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-07T10:15:00Z"}, "title": "Civilight Pro 기능별 시안 (라일락 레이븐)",
              "launch": {"view": "canvas", "page": "flow" if (ROOT / "flow" / "Structure.dc.html").exists() else "overview"},
              "pages": pages, "boards": boards, "order": order, "notes": notes, "designSystems": []}
    (ROOT / "canvas.json").write_text(json.dumps(canvas, ensure_ascii=False, indent=1), encoding="utf-8")
    return canvas


if __name__ == "__main__":
    main_board()
    c = build_canvas()
    print(json.dumps({k: (v["page"], v["w"], v["h"]) for k, v in c["boards"].items()}, ensure_ascii=False))
