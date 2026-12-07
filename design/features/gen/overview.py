"""0. 개요 보드(Main.dc.html) + canvas.json 조립."""
import json, sys, datetime, os
from pathlib import Path
from lib import *

ROOT = Path(sys.argv[1])  # feat/project
FEATS = [
    ("home", "1", "홈 · 라이브러리 · 아카이브", "독바(좁은 화면) ↔ 사이드 패널(넓은 화면), 이어 쓰기, 보관·복원"),
    ("editor", "2", "채팅형 시나리오 에디터", "대사·지침·장면 3모드, 캐릭터 아이콘으로 화자 전환, 밀거나 길게 눌러 수정"),
    ("map", "3", "노드 마인드맵", "관계 라벨, 각주·분기점 노드, 파일 탐색기 목록 ↔ 노드 보기"),
    ("wiki", "4", "위키형 페이지", "카드 목록 → 세부(인포박스·번호 섹션·각주·관계)"),
    ("file", "5", "파일 구조 .cvl", "zip 컨테이너, 형식 판별, 내부 계층, 안전 저장, 읽기 전용"),
    ("theme", "6", "설정 › 테마", "라이트·다크·시스템, 테마 카드, 글꼴 프리셋, 테마 팩 추가"),
]


def main_board():
    W, H = 1280, 760
    tiles = "".join(f"""<div style="display: flex; flex-direction: column; gap: 6px; padding: 18px; border: 1px solid var(--line); border-radius: 16px; background: var(--surf); color: var(--ink); min-height: 120px">
      <span style="font: 600 12px/1 {SANS}; color: var(--ink2)">페이지 {n}</span>
      <span style="font: 700 18px/1.3 {SERIF}">{t}</span>
      <span style="font-size: 13px; line-height: 1.5; color: var(--ink2)">{d}</span>
      <span style="margin-top: auto; font-size: 13px; font-weight: 600; color: var(--ink2)">위 페이지 목록에서 「{n} · {t}」</span></div>"""
                    for fid, n, t, d in FEATS)
    sw = lambda v, label: f'<div style="display: flex; flex-direction: column; gap: 4px; align-items: center; font-size: 11px; color: var(--ink2)"><span style="width: 44px; height: 30px; border-radius: 8px; background: var({v}); border: 1px solid var(--line)"></span>{label}</div>'
    swatches = "".join(sw(v, l) for v, l in (("--bg", "바탕"), ("--surf", "표면"), ("--sc", "컨테이너"), ("--line", "머리카락 선"), ("--ink2", "보조 글자"), ("--ink", "글자"), ("--inv", "반대 색 띠"), ("--p", "주색"), ("--pc", "선택 바탕"), ("--mark", "표식(금)")))
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("모든 보드 위쪽의 이 띠에서 라이트/다크를 바꾼다 · 파란 표시가 있는 보드는 재생(Play)해서 눌러 볼 수 있다")}
<div style="padding: 32px 36px; display: flex; flex-direction: column; gap: 22px">
  <div><h1 style="margin: 0; font: 700 32px/1.2 {SERIF}">Civilight Pro · 기능별 시안</h1>
    <p style="margin: 8px 0 0; font-size: 14px; line-height: 1.6; color: var(--ink2); max-width: 820px">기본 테마 라일락 레이븐(먹 흑백 + 바이올렛·금색 강조)과 확정 시안 A의 모양 언어로 그린 핵심 기능 5가지와 설정 › 테마. 페이지마다 위에 구성 컴포넌트, 아래에 세부 화면(커버 380×820 · 펼침 880×800 · 테이블탑)이 있다. 예시 세계관 「유리등 항로」는 시안용 가상 내용.</p></div>
  <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px">{tiles}</div>
  <div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px">
    <section style="padding: 16px 18px; border: 1px solid var(--line); border-radius: 16px; background: var(--surf)">
      <h2 style="margin: 0 0 12px; font-size: 14px">색 역할 (라일락 레이븐)</h2>
      <div style="display: flex; gap: 10px; flex-wrap: wrap">{swatches}</div>
    </section>
    <section style="padding: 16px 18px; border: 1px solid var(--line); border-radius: 16px; background: var(--surf); font-size: 13px; line-height: 1.65; color: var(--ink2)">
      <h2 style="margin: 0 0 8px; font-size: 14px; color: var(--ink)">공통 규칙</h2>
      반대 색 띠는 <b style="color: var(--ink)">장면 블록과 독바 두 곳만</b> · 강조색은 작은 면·선에만(바이올렛 = 동작, 금색 = 표식) · 종류는 색이 아니라 모양으로 · 순간 효과는 화자 전환·저장 두 번, 0.9초 · 글래스·광택·상시 글로우 없음 · 동작 줄이기 설정이면 모션 끔 · 미리보기 글꼴: 프리텐다드 → Noto Sans KR 대체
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


def build_canvas(titles):
    """titles: {"editor/Cover.dc.html": "커버 · …"}; 있는 파일만 싣는다."""
    pages = [{"id": "overview", "name": "0 · 개요"}] + [{"id": f, "name": f"{n} · {t}"} for f, n, t, _ in FEATS]
    boards, order, notes = {}, [], {}
    # 화면 구조 · 과업 흐름 (단색, 2026-12-07 사용자 검토 후 새로 둔 페이지)
    import flow as _flow
    if (ROOT / "flow" / "Structure.dc.html").exists():
        pages.insert(0, {"id": "flow", "name": "★ 화면 구조 · 과업 흐름"})
        y = 0
        for name in ["Structure", "Screens", "Composer", "Task1", "Task2", "Task3", "Task4", "Task5"]:
            k = f"flow/{name}.dc.html"
            fw, fh = preview_size(ROOT / k)
            boards[k] = {"x": 0, "y": y, "w": fw, "h": fh, "title": _flow.TITLES[k], "page": "flow"}
            order.append(k)
            y += fh + 120
        for i, pg in enumerate(pages):
            if pg["id"] in ("home", "editor", "map", "wiki", "file"):
                pages[i] = {**pg, "name": pg["name"] + " (이전 시안)"}
    mw, mh = preview_size(ROOT / "Main.dc.html")
    boards["Main.dc.html"] = {"x": 0, "y": 0, "w": mw, "h": mh, "title": "개요", "page": "overview", "is_interactive": True}
    order.append("Main.dc.html")
    for fid, n, t, _ in FEATS:
        d = ROOT / fid
        if not (d / "Components.dc.html").exists() or fid in os.environ.get("SKIP", "").split(","):
            continue
        cw, ch = preview_size(d / "Components.dc.html")
        key = f"{fid}/Components.dc.html"
        boards[key] = {"x": 0, "y": 0, "w": cw, "h": ch, "title": "구성 컴포넌트", "page": fid, "is_interactive": True}
        order.append(key)
        notes[f"{fid}-title"] = {"x": 0, "y": -300, "text": f"{n} · {t}", "kind": "title1", "maxW": 2400, "page": fid}
        row_y = ch + 400
        notes[f"{fid}-screens"] = {"x": 0, "y": ch + 120, "text": "세부 화면 · 모션", "kind": "title1", "maxW": 2400, "page": fid}
        x = 0
        for f in sorted(d.glob("*.dc.html"), key=lambda p: (list(titles).index(f"{fid}/{p.name}") if f"{fid}/{p.name}" in titles else 99, p.stem)):
            if f.name == "Components.dc.html":
                continue
            w, h = preview_size(f)
            k = f"{fid}/{f.name}"
            boards[k] = {"x": x, "y": row_y, "w": w, "h": h, "title": titles.get(k, f.stem), "page": fid, "is_interactive": True}
            order.append(k)
            x += w + 80
    canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-07T10:15:00Z"}, "title": "Civilight Pro 기능별 시안 (라일락 레이븐)",
              "launch": {"view": "canvas", "page": "flow" if (ROOT / "flow" / "Structure.dc.html").exists() else "overview"}, "pages": pages, "boards": boards, "order": order, "notes": notes, "designSystems": []}
    (ROOT / "canvas.json").write_text(json.dumps(canvas, ensure_ascii=False, indent=1), encoding="utf-8")
    return canvas


if __name__ == "__main__":
    main_board()
    titles = json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv) > 2 else {}
    c = build_canvas(titles)
    print(json.dumps({k: (v["x"], v["y"], v["w"], v["h"]) for k, v in c["boards"].items()}, ensure_ascii=False))
