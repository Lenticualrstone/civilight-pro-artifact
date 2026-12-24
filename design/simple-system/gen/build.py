"""python3 design/simple-system/gen/build.py → project/*.dc.html + canvas.json (대비 검사 포함)
규격 보드는 높이가 내용에 따라 달라 heights.json에 재어 둔 값을 쓴다."""
import shutil
from lib import *; import screens as s, extra as x, spec as d, ways as z
check()
if OUT.exists(): shutil.rmtree(OUT)
C, O = (s.CW, s.CH), (s.OW, s.OH)
HF = pathlib.Path(__file__).with_name("heights.json"); H = json.loads(HF.read_text()) if HF.exists() else {}
# 쪽 = 기능 하나. 줄마다 [왼쪽 제목, 보드들]. 보드 = (경로, 제목, 그리기[, 어둡게])
SP = lambda p, t, f: (p, t, f)
L = [
 ("base", "1 바탕", [("", [SP("base/Color", "색", d.color), SP("base/Type", "글자", d.typo), SP("base/Space", "간격과 모양", d.space)]), ("", [SP("base/Layout", "화면 틀", d.layout), SP("base/Icon", "아이콘과 움직임", d.icons), SP("base/Terms", "용어", d.terms)])]),
 ("part", "2 부품", [("", [SP("part/Button", "버튼", d.buttons), SP("part/Field", "입력과 고르기", d.fields), SP("part/List", "목록과 얼굴", d.lists)]), ("", [SP("part/Bars", "막대와 사이드바", d.bars), SP("part/Overlay", "떠오르는 것", d.overlays)])]),
 ("home", "3 홈", [("펼친 화면", [("open/Home", "프로젝트", s.o_home), ("open/Overview", "홈", s.o_overview), ("dark/Home", "프로젝트 · 어둡게", s.o_home, 1)]), ("접은 화면", [("cover/Home", "프로젝트", s.c_home), ("cover/Overview", "홈", s.c_over), ("cover/Drawer", "사이드바", s.c_drawer), ("cover/Project", "프로젝트 설정", s.c_project), ("dark/CoverHome", "프로젝트 · 어둡게", s.c_home, 1)]), ("상태", [("cover/First", "처음 켰을 때", s.c_first), ("cover/Hidden", "숨긴 프로젝트 · 잠김", s.c_hidden)])]),
 ("write", "4 원고", [("규격", [SP("write/Spec", "원고 블록과 입력 막대", d.blocks)]), ("펼친 화면", [("Main", "원고", s.o_write), ("open/WritePeek", "사이드 보기를 열었을 때", s.o_peek), ("dark/Write", "사이드 보기 · 어둡게", s.o_peek, 1)]),
   ("접은 화면", [("cover/Chapters", "장 목록", x.c_chapters), ("cover/Write", "대사 쓰기", s.c_write), ("cover/Direct", "지침 쓰기", x.c_direct), ("cover/Speaker", "화자 전환", x.c_speaker), ("cover/Peek", "사이드 보기", s.c_peek), ("dark/CoverWrite", "대사 쓰기 · 어둡게", s.c_write, 1)]),
   ("블록 다루기", [("cover/BlockMenu", "꾹 눌렀을 때", s.c_block), ("cover/Edit", "편집 중", s.c_edit), ("cover/Insert", "아래에 추가", x.c_insert), ("cover/Delete", "삭제 직후", s.c_delete), ("dark/CoverMenu", "블록 메뉴 · 어둡게", s.c_block, 1)]),
   ("상태", [("cover/EmptyChapter", "빈 장", s.c_empty), ("cover/SaveFail", "저장 실패", s.c_fail), ("cover/ReadOnly", "읽기 전용", x.c_readonly), ("cover/Web", "웹에서 편집 중", s.c_web)]),
   ("쓰는 방식 비교 · 펼친 화면", [SP("write/Compare", "쓰는 방식 비교", z.compare), ("open/WriteA", "가 · 입력 막대 (추천)", s.o_write), ("open/WriteB", "나 · 대본", z.o_script), ("open/WriteC", "다 · 대화", z.o_talk)]),
   ("쓰는 방식 비교 · 접은 화면", [("cover/WriteA", "가 · 입력 막대 (추천)", s.c_write), ("cover/WriteB", "나 · 대본", z.c_script), ("cover/WriteC", "다 · 대화", z.c_talk)])]),
 ("wiki", "5 위키", [("규격", [SP("wiki/Spec", "위키 페이지", d.wikiblocks)]), ("펼친 화면", [("open/WikiList", "인물", s.o_wikilist), ("open/Wiki", "인물 페이지", s.o_wiki), ("dark/Wiki", "인물 페이지 · 어둡게", s.o_wiki, 1)]),
   ("접은 화면", [("cover/WikiList", "인물", s.c_wikilist), ("cover/Wiki", "인물 페이지", s.c_wiki), ("cover/PageMenu", "더 보기", x.c_pagemenu), ("cover/NewWiki", "막 만든 페이지", x.c_newwiki), ("dark/CoverWiki", "인물 페이지 · 어둡게", s.c_wiki, 1)]),
   ("편집", [("cover/WikiEdit", "쓰는 중 · 페이지 링크", s.c_wikiedit), ("cover/BlockAdd", "블록 추가", x.c_blockadd), ("cover/TurnInto", "전환", x.c_turn)]), ("상태", [("cover/WikiLocked", "페이지 잠금", x.c_locked), ("cover/WikiEmpty", "빈 목록", x.c_wikiempty)])]),
 ("graph", "6 관계도", [("규격", [SP("graph/Spec", "카드와 선", d.graphspec)]), ("펼친 화면", [("open/Nodes", "관계도", s.o_nodes), ("dark/Nodes", "관계도 · 어둡게", s.o_nodes, 1)]), ("접은 화면", [("cover/Nodes", "관계도", s.c_nodes), ("cover/Connect", "연결", x.c_connect), ("cover/GraphList", "리스트로 보기", x.c_graphlist), ("cover/GraphEmpty", "비어 있을 때", x.c_graphempty), ("dark/CoverNodes", "관계도 · 어둡게", s.c_nodes, 1)])]),
 ("time", "7 타임라인", [("펼친 화면", [("open/Timeline", "타임라인", s.o_time), ("dark/Timeline", "타임라인 · 어둡게", s.o_time, 1)]), ("접은 화면", [("cover/Timeline", "타임라인", s.c_time), ("cover/Event", "사건 페이지", x.c_event), ("cover/NewEvent", "새 사건", x.c_newevent)])]),
 ("memo", "8 메모", [("펼친 화면", [("open/Notes", "메모", s.o_notes), ("dark/Notes", "메모 · 어둡게", s.o_notes, 1)]), ("접은 화면", [("cover/Notes", "메모 목록", s.c_notes), ("cover/Memo", "메모", x.c_memo), ("cover/MemoSend", "프로젝트로 옮기기", x.c_memosend), ("cover/MemoEmpty", "비어 있을 때", x.c_memoempty)])]),
 ("find", "9 검색 · 새 페이지", [("펼친 화면", [("open/Search", "검색", s.o_search), ("open/NewPage", "새 페이지", x.o_new), ("dark/Search", "검색 · 어둡게", s.o_search, 1)]), ("접은 화면", [("cover/SearchStart", "검색을 열었을 때", x.c_searchstart), ("cover/Search", "검색 결과", s.c_search), ("cover/SearchNone", "결과 없음", x.c_searchnone), ("cover/NewDoc", "새 페이지", s.c_new)])]),
 ("set", "10 설정", [("펼친 화면", [("open/Settings", "설정", s.o_settings), ("dark/Settings", "설정 · 어둡게", s.o_settings, 1)]), ("접은 화면", [("cover/Settings", "설정", s.c_settings), ("cover/Font", "글꼴", x.c_font), ("cover/Theme", "테마", x.c_theme), ("cover/Trash", "휴지통", x.c_trash), ("cover/Forever", "영구 삭제 확인", x.c_forever), ("dark/CoverSettings", "설정 · 어둡게", s.c_settings, 1)]), ("웹 연결", [("cover/WebLink", "연결 전", x.c_weblink), ("cover/WebOn", "연결됨", x.c_webon)])]),
]
boards, order, notes, stems = {}, [], {}, set()
for pid, pname, rows in L:
    y = 0
    for ri, (label, bs) in enumerate(rows):
        X = 0; big = 0
        if label: y += 150; notes[f"{pid}-{ri}"] = {"x": 0, "y": y - 150, "text": label, "kind": "title1", "maxW": 1800, "maxH": 60, "size": 44, "page": pid}
        for b in bs:
            path, title, fn = b[:3]; dark = len(b) > 3; isp = path.split("/")[0] in ("base", "part") or path.endswith(("/Spec", "/Compare"))
            w, h = (d.W, H.get(path, 1200)) if isp else (O if path.startswith("open/") or path in ("Main", "dark/Home", "dark/Write", "dark/Wiki", "dark/Nodes", "dark/Timeline", "dark/Notes", "dark/Search", "dark/Settings") else C)
            page(path, title, w, h, fn(), dark)
            e = {"x": X, "y": y, "w": w, "h": h, "title": title, "page": pid, "radius": 28 if not isp else 24}
            if not isp: e["is_interactive"] = True
            boards[f"{path}.dc.html"] = e; order.append(f"{path}.dc.html"); X += w + 80; big = max(big, h)
        y += big + 120
order.sort(key=lambda p: p != "Main.dc.html")
json.dump({"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-24T06:00:00Z"}, "title": "Civilight Pro 단순한 디자인 시스템 시안", "launch": {"view": "canvas", "page": "base"},
           "pages": [{"id": a, "name": n} for a, n, _ in L], "boards": boards, "order": order, "notes": notes, "designSystems": []}, open(OUT / "canvas.json", "w"), ensure_ascii=False, indent=1)
# 끊긴 링크 검사
import re
for f in OUT.rglob("*.dc.html"):
    for t in re.findall(r'href="/?([\w/]+\.dc\.html)"', f.read_text()): assert (OUT / t).exists(), f"{f.name} → {t}"
print(len(boards), "장")

# 버튼 안의 버튼 · 따옴표 빠진 속성 검사
from html.parser import HTMLParser
class N(HTMLParser):
    d = 0
    def handle_starttag(s, t, a):
        assert not any(k.endswith(";") or k.endswith(":") for k, _ in a), (s.f, t, a)
        if t in ("a", "button"): assert not s.d, (s.f, a); s.d += 1
    def handle_endtag(s, t):
        if t in ("a", "button"): s.d -= 1
for f in OUT.rglob("*.dc.html"): p = N(); p.f = f.name; p.feed(f.read_text())
