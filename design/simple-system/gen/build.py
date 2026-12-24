"""python3 design/simple-system/gen/build.py → project/*.dc.html + canvas.json (대비 검사 포함)
규격 보드의 높이는 그려서 잰 뒤(heights.json) 달라졌으면 다시 만든다. 끝에 tools/ui-check로 모든 화면의 여백을 재고, 어긋나면 멈춘다."""
import shutil
from lib import *; import screens as s, extra as x, spec as d, ways as z, motion as mo, device as v, flow as w_, more as m_, net as n_, sep as sp, glow as gw
check()
if OUT.exists(): shutil.rmtree(OUT)
C, O, M, W = (s.CW, s.CH), (s.OW, s.OH), (v.MW, v.MH), (v.WW, v.WH)
HF = pathlib.Path(__file__).with_name("heights.json"); H = json.loads(HF.read_text()) if HF.exists() else {}
# 쪽 = 기능 하나. 줄마다 [왼쪽 제목, 보드들]. 보드 = (경로, 제목, 그리기[, 어둡게])
SP = lambda p, t, f: (p, t, f)
L = [
 ("base", "1 바탕", [("", [SP("base/Color", "색", d.color), SP("base/Type", "글자", d.typo), SP("base/Space", "간격과 모양", d.space)]), ("", [SP("base/Layout", "화면 틀", d.layout), SP("base/Icon", "아이콘", d.icons), SP("base/Terms", "용어", d.terms)])]),
 ("part", "2 부품", [("", [SP("part/Button", "버튼", d.buttons), SP("part/Field", "입력과 고르기", d.fields), SP("part/List", "목록과 얼굴", d.lists)]), ("", [SP("part/Bars", "막대와 사이드바", d.bars), SP("part/Overlay", "떠오르는 것", d.overlays)])]),
 ("motion", "3 움직임", [("", [SP("motion/Rule", "움직임의 규칙", mo.rules)]), ("눌러 보기 · ▶ 재생", [("motion/Button", "상태가 이어지는 부품", mo.buttons, dict(css=mo.BCSS + mo.TCSS, js=mo.BJS, stills=mo.BST), (mo.BW, mo.BH)), ("motion/Write", "원고 쓰기", mo.write, dict(css=mo.WCSS, js=mo.WJS, stills=mo.WST), C), ("motion/Page", "목록에서 페이지로", mo.pages, dict(css=mo.PCSS, js=mo.PJS, stills=mo.PST), C)])]),
 ("home", "4 홈", [("펼친 화면", [("open/Home", "프로젝트", s.o_home), ("open/Overview", "홈", s.o_overview), ("dark/Home", "프로젝트 · 어둡게", s.o_home, 1)]), ("접은 화면", [("cover/Home", "프로젝트", s.c_home), ("cover/Overview", "홈", s.c_over), ("cover/Drawer", "사이드바", s.c_drawer), ("cover/Project", "프로젝트 설정", s.c_project), ("dark/CoverHome", "프로젝트 · 어둡게", s.c_home, 1)]), ("상태", [("cover/First", "처음 켰을 때", s.c_first), ("cover/Hidden", "숨긴 프로젝트 · 잠김", s.c_hidden)])]),
 ("write", "5 원고", [("규격", [SP("write/Spec", "원고 블록과 입력 막대", d.blocks)]), ("펼친 화면", [("Main", "원고", s.o_write), ("open/WritePeek", "사이드 보기를 열었을 때", s.o_peek), ("dark/Write", "사이드 보기 · 어둡게", s.o_peek, 1)]),
   ("접은 화면", [("cover/Chapters", "장 목록", x.c_chapters), ("cover/Write", "대사 쓰기", s.c_write), ("cover/Direct", "지침 쓰기", x.c_direct), ("cover/Speaker", "화자 전환", x.c_speaker), ("cover/Peek", "사이드 보기", s.c_peek), ("dark/CoverWrite", "대사 쓰기 · 어둡게", s.c_write, 1)]),
   ("블록 다루기", [("cover/BlockMenu", "꾹 눌렀을 때", s.c_block), ("cover/Edit", "편집 중", s.c_edit), ("cover/Insert", "아래에 추가", x.c_insert), ("cover/Delete", "삭제 직후", s.c_delete), ("dark/CoverMenu", "블록 메뉴 · 어둡게", s.c_block, 1)]),
   ("상태", [("cover/EmptyChapter", "빈 장", s.c_empty), ("cover/SaveFail", "저장 실패", s.c_fail), ("cover/ReadOnly", "읽기 전용", x.c_readonly), ("cover/Web", "웹에서 편집 중", s.c_web)]),
   ("이어지는 동작", [("cover/ChapterMenu", "장 넘기기", w_.c_chapmenu), ("cover/Revoice", "쓴 대사의 화자 바꾸기", w_.c_revoice), ("cover/ManyVoices", "화자가 많을 때", w_.c_many), ("cover/LongLine", "긴 대사", w_.c_long), ("cover/Drag", "블록을 끌어 옮기기", w_.c_drag), ("cover/MoveBar", "눌러서 옮기기", w_.c_movebar), ("cover/Order", "장 순서 변경", w_.c_order)]),
   ("쓰는 방식 비교 · 펼친 화면", [SP("write/Compare", "쓰는 방식 비교", z.compare), ("open/WriteA", "가 · 입력 막대 (추천)", s.o_write), ("open/WriteB", "나 · 대본", z.o_script), ("open/WriteC", "다 · 대화", z.o_talk)]),
   ("쓰는 방식 비교 · 접은 화면", [("cover/WriteA", "가 · 입력 막대 (추천)", s.c_write), ("cover/WriteB", "나 · 대본", z.c_script), ("cover/WriteC", "다 · 대화", z.c_talk)])]),
 ("wiki", "6 위키", [("규격", [SP("wiki/Spec", "위키 페이지", d.wikiblocks)]), ("펼친 화면", [("open/WikiList", "인물", s.o_wikilist), ("open/Wiki", "인물 페이지", s.o_wiki), ("dark/Wiki", "인물 페이지 · 어둡게", s.o_wiki, 1)]),
   ("접은 화면", [("cover/WikiList", "인물", s.c_wikilist), ("cover/Wiki", "인물 페이지", s.c_wiki), ("cover/PageMenu", "더 보기", x.c_pagemenu), ("cover/NewWiki", "막 만든 페이지", x.c_newwiki), ("dark/CoverWiki", "인물 페이지 · 어둡게", s.c_wiki, 1)]),
   ("편집", [("cover/WikiEdit", "쓰는 중 · 페이지 링크", s.c_wikiedit), ("cover/BlockAdd", "블록 추가", x.c_blockadd), ("cover/TurnInto", "전환", x.c_turn), ("cover/SelectText", "글자 서식", m_.w_select)]), ("속성 · 각주 · 프로필", [("cover/PropAdd", "속성 추가", m_.w_propadd), ("cover/PropEdit", "속성 편집", m_.w_prop), ("cover/Footnote", "각주를 눌렀을 때", m_.w_note), ("cover/Footnotes", "각주 목록", m_.w_notes), ("cover/Profile", "프로필", m_.w_profile), ("cover/Crop", "프로필 자르기", m_.w_crop), ("cover/PageType", "페이지 종류 변경", m_.w_type)]), ("상태", [("cover/WikiLocked", "페이지 잠금", x.c_locked), ("cover/WikiEmpty", "빈 목록", x.c_wikiempty)])]),
 ("graph", "7 관계도", [("규격", [SP("graph/Spec", "카드와 선", d.graphspec)]), ("펼친 화면", [("open/Nodes", "관계도", s.o_nodes), ("open/NodesPeek", "사이드 보기로 열었을 때", m_.g_peek), ("open/Connect", "연결", m_.g_connect), ("dark/Nodes", "관계도 · 어둡게", s.o_nodes, 1)]), ("접은 화면", [("cover/Nodes", "관계도", s.c_nodes), ("cover/Connect", "연결", x.c_connect), ("cover/GraphList", "리스트로 보기", x.c_graphlist), ("cover/EdgePick", "선을 눌렀을 때", m_.g_edge), ("cover/GraphMenu", "더 보기", m_.g_menu), ("cover/GraphSorted", "자동 정렬", m_.g_sorted), ("cover/GraphEmpty", "비어 있을 때", x.c_graphempty), ("dark/CoverNodes", "관계도 · 어둡게", s.c_nodes, 1)])]),
 ("time", "8 타임라인", [("펼친 화면", [("open/Timeline", "타임라인", s.o_time), ("dark/Timeline", "타임라인 · 어둡게", s.o_time, 1)]), ("접은 화면", [("cover/Timeline", "타임라인", s.c_time), ("cover/Event", "사건 페이지", x.c_event), ("cover/NewEvent", "새 사건", x.c_newevent)])]),
 ("memo", "9 메모", [("펼친 화면", [("open/Notes", "메모", s.o_notes), ("dark/Notes", "메모 · 어둡게", s.o_notes, 1)]), ("접은 화면", [("cover/Notes", "메모 목록", s.c_notes), ("cover/Memo", "메모", x.c_memo), ("cover/MemoSend", "프로젝트로 옮기기", x.c_memosend), ("cover/MemoEmpty", "비어 있을 때", x.c_memoempty)])]),
 ("find", "10 검색 · 새 페이지", [("펼친 화면", [("open/Search", "검색", s.o_search), ("open/NewPage", "새 페이지", x.o_new), ("dark/Search", "검색 · 어둡게", s.o_search, 1)]), ("접은 화면", [("cover/SearchStart", "검색을 열었을 때", x.c_searchstart), ("cover/Search", "검색 결과", s.c_search), ("cover/SearchNone", "결과 없음", x.c_searchnone), ("cover/NewDoc", "새 페이지", s.c_new)])]),
 ("set", "11 설정", [("규격", [SP("set/Spec", "웹 연결과 설정", n_.n_spec)]), ("펼친 화면", [("open/Settings", "설정", s.o_settings), ("open/SettingsWeb", "웹 연결", n_.n_oweb), ("open/SettingsTerm", "용어", n_.n_oterm), ("dark/Settings", "설정 · 어둡게", s.o_settings, 1)]), ("접은 화면", [("cover/Settings", "설정", s.c_settings), ("cover/Font", "글꼴", x.c_font), ("cover/Theme", "테마", x.c_theme), ("cover/ThemeWarn", "테마 가져오기 · 흐린 글자", n_.n_theme), ("cover/Term", "용어", n_.n_term), ("cover/AppIcon", "앱 아이콘", n_.n_icon), ("cover/AppIconAsk", "앱 아이콘 변경 확인", n_.n_iconask), ("cover/About", "정보", n_.n_about), ("cover/License", "라이선스", n_.n_lic), ("cover/Trash", "휴지통", x.c_trash), ("cover/Forever", "영구 삭제 확인", x.c_forever), ("dark/CoverSettings", "설정 · 어둡게", s.c_settings, 1)]), ("웹 연결", [("cover/WebLink", "연결 전", n_.n_link), ("cover/WebWait", "찾는 중", n_.n_wait), ("cover/WebConfirm", "확인", n_.n_confirm), ("cover/WebOn", "연결됨", n_.n_on), ("cover/WebMobile", "연결됨 · 권한 없음", n_.n_mobile), ("cover/WebFail", "실패", n_.n_fail), ("cover/WebLost", "끊겼을 때", n_.n_lost)])]),
 ("dev", "12 기기와 글자", [("규격", [SP("device/Spec", "기기와 글자", v.spec)]), ("키보드가 올라왔을 때", [("open/Keys", "펼친 화면", v.k_open), ("cover/Keys", "접은 화면", v.k_cover)]),
   ("펼친 화면을 세로로 · 704 × 932", [(f"mid/{p}", t, f, 0, M) for p, t, f in (("Overview", "홈", v.m_over), ("Drawer", "사이드바", v.m_drawer), ("Write", "원고", v.m_write), ("Peek", "사이드 보기", v.m_peek), ("Wiki", "인물 페이지", v.m_wiki), ("Nodes", "관계도", v.m_nodes))]),
   ("접은 화면을 가로로 · 751 × 475", [("low/Write", "원고", v.w_write, 0, W), ("low/Keys", "키보드가 올라왔을 때", v.w_keys, 0, W)]),
   ("글자 200%", [(f"big/{p}", t, (lambda f=f, g=g: v.big(f(), g))) for p, t, f, g in (("Write", "원고", s.c_write, "up"), ("Overview", "홈", s.c_over, "down"), ("Wiki", "인물 페이지", s.c_wiki, "down"), ("Timeline", "타임라인", s.c_time, ""), ("Block", "블록 메뉴", s.c_block, "up"), ("Settings", "설정", s.c_settings, ""))]),
   ("긴 이름", [("long/Overview", "홈", v.l_over), ("long/Write", "원고", v.l_write), ("long/Wiki", "인물 페이지", v.l_wiki)])]),
 ("file", "13 파일", [("규격", [SP("file/Spec", "파일과 저장", w_.spec)]), ("펼친 화면", [("open/Import", "파일 가져오기", w_.o_import)]), ("가져오기 · 내보내기", [("cover/Import", "파일 가져오기", w_.c_import), ("cover/ImportSame", "이미 있는 프로젝트", w_.c_same), ("cover/ImportFail", "끊긴 파일", w_.c_badfile), ("cover/ExportFail", "내보내기 실패", w_.c_exportfail)]),
   ("읽지 못했을 때", [("cover/Unread", "일부를 못 읽음", w_.c_unread), ("cover/UnreadList", "읽지 못한 부분", w_.c_unreadlist), ("cover/Damaged", "열 수 없는 프로젝트", w_.c_damaged), ("cover/DamagedOpen", "열 수 없을 때", w_.c_damagedopen)])]),
 ("sep", "14 구분", sp.boards(SP, C, O)),
 ("glow", "15 배경 빛", gw.boards(SP, C, O)),
]
boards, order, notes, stems = {}, [], {}, set()
for pid, pname, rows in L:
    y = 0
    for ri, (label, bs) in enumerate(rows):
        X = 0; big = 0
        if label: y += 300; notes[f"{pid}-{ri}"] = {"x": 0, "y": y - 300, "text": label, "kind": "title1", "maxW": 1800, "maxH": 60, "size": 44, "page": pid}
        for b in bs:
            path, title, fn = b[:3]; live = len(b) > 4 and isinstance(b[3], dict); dark = len(b) > 3 and not live and bool(b[3]); isp = path.split("/")[0] in ("base", "part") or path.endswith(("/Spec", "/Compare", "/Rule"))
            w, h = (d.W, H.get(path, 1200)) if isp else (O if path.startswith("open/") or path in ("Main", "dark/Home", "dark/Write", "dark/Wiki", "dark/Nodes", "dark/Timeline", "dark/Notes", "dark/Search", "dark/Settings") else C)
            if len(b) > 4 and b[4]: w, h = b[4]
            page(path, title, w, h, fn(), b[3].get("dark", dark) if live else dark, **({k: q for k, q in b[3].items() if k != "dark"} if live else {}))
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

# 검사에서 빠지는 자리(data-free)는 그림뿐이어야 한다: 글 · 버튼이 숨어들면 멈춘다
for f in (OUT / "glow").rglob("*.dc.html"):
    for m in re.findall(r'<div data-free.*?</div>', f.read_text(), re.S): assert not re.search(r"<(button|a|input|p|span)\b", m) and not re.sub(r"<[^>]+>", "", m).strip(), f.name

# 간격 단계 검사: 4의 배수와 2만. 나머지는 이유가 있는 값만 받는다.
WHY = {"padding 14": "대본의 모드 이름(28)을 56 칸에", "padding 10": "모드 이름(28)의 누르는 자리를 48로", "margin 6": "누르는 자리 48 안의 얼굴 36을 본문의 얼굴 줄에 맞춤", "margin 14": "아이콘 버튼(48)의 아이콘(20)을 칸 끝에 맞춤", "margin 10": "줄 높이 28에 누르는 자리 48", "padding 3": "스위치 손잡이", "border-radius 13": "스위치", "border-radius 1": "2짜리 선", "margin-left 1": "글자 커서"}
bad = set()
for f in OUT.rglob("*.dc.html"):
    for p, v in re.findall(r"(?<![\w-])(padding(?:-\w+)?|gap|column-gap|row-gap|margin(?:-\w+)?|border-radius): ([^;\"{]+)", f.read_text().split("</helmet>")[1].split("</x-dc>")[0]):
        for n in re.findall(r"-?[\d.]+(?=px)", v):
            x = abs(float(n)); (x % 4 == 0 or x == 2 or re.sub(r"-\w+ ", " ", f"{p} {x:g}") in WHY or f"{p} {x:g}" in WHY) or bad.add(f"{p} {v}  {f.stem}")
assert not bad, "단계 밖 간격\n" + "\n".join(sorted(bad))

# 그려서 재기 (맥에서만). 여백이 어긋난 화면이 하나라도 있으면 실패다.
import sys, os; from concurrent.futures import ThreadPoolExecutor
if sys.platform != "darwin": sys.exit("여백 검사를 못 함: 맥에서 다시 돌릴 것")
sys.path.insert(0, str(ROOT / "tools/ui-check")); import check as ui
new = ui.heights(OUT, [f[:-8] for f, b in boards.items() if b["w"] == d.W and not b.get("is_interactive")])
if new != H:
    if os.environ.get("REBUILD"): sys.exit("높이가 자리 잡지 않음")
    HF.write_text(json.dumps(new, indent=1)); print("높이를 다시 재서 한 번 더 만든다"); os.environ["REBUILD"] = "1"; os.execv(sys.executable, [sys.executable, __file__])
with ThreadPoolExecutor(5) as ex: got = list(ex.map(lambda p: ui.run(OUT, p[0]), L))
errs = [e for _, e in got for e in e]
print("\n".join(errs)); print(f"여백 검사 {sum(n for n, _ in got)}장 · 어긋남 {len(errs)}곳"); sys.exit(1 if errs else 0)
