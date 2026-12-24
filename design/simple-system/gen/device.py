"""12 기기와 글자: 키보드 · 돌린 화면 · 낮은 화면 · 큰 글자 · 긴 이름. 화면은 앞 쪽들의 부품 그대로, 틀만 바뀐다."""
import re
from lib import *; from screens import *; import extra as x, spec as d
MW, MH, WW, WH = 704, 932, 751, 475   # 펼친 화면을 세로로, 접은 화면을 가로로
KC, KO, KW = 300, 300, 220            # 키보드 높이: 그림을 위한 가정값
def keys(h, st=""): return f'<div data-free style="flex: none; height: {h}px; background: var(--fill); display: flex; align-items: center; justify-content: center; {st}">' + sub("키보드 자리 · 높이는 기기에서") + "</div>"
def stack(inner): return f'<div style="flex: 1 1 0; min-width: 0; height: 100%; display: flex; flex-direction: column">{inner}</div>'
END = "justify-content: flex-end; padding-bottom: 16px"
# ── 키보드
def k_cover(): return stack(f'<div style="flex: 1 1 0; min-height: 0; display: flex">{main(cbar("1장 · 첫 번째 등", saved("저장 중") + icon("more", "더 보기"), "cover/Overview") + body(col(lines(), 16), 24, st=END, go="up") + composer(24, val="그럼 누구 거지?", focus=True))}</div>' + keys(KC))
def k_open():
    return side("c1") + omain(bar(crumb("원고", "1장"), saved("1,292자 · 저장 중") + icon("panel", "사이드 보기", href="open/WritePeek") + icon("more", "더 보기")) + body(col(lines(), 16), 48, st=END, go="up") + composer(48, val="그럼 누구 거지?", focus=True) + f'<div style="flex: none; height: {KO}px"></div>') + keys(KO, "position: absolute; left: 0; right: 0; bottom: 0; ")
# ── 낮은 화면: 입력 막대를 한 줄로
def low(pad=24, val="", focus=False):
    return f'<footer style="flex: none; padding: 8px {pad}px">' + row(modes("대사").replace("box-shadow: inset 0 -2px 0 var(--on)", "text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px") + row(btn(face("하늬", 36, True), "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none", "지금 화자 하늬") + btn(face("무진", 36), "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none", "화자를 무진으로 전환"), 0, "flex: none") + field("하늬의 대사", val, focus) + btn(I("send", 22), "width: 48px; height: 48px; border-radius: 24px; background: var(--on); color: var(--inv); display: flex; align-items: center; justify-content: center; flex: none", "보내기"), 8) + "</footer>"
def w_write(): return main(cbar("1장 · 첫 번째 등", saved("1,284자 · 저장됨") + icon("more", "더 보기"), "cover/Overview") + body(col(lines(), 16), 24, st=END, go="up") + low())
def w_keys(): return stack(f'<div style="flex: 1 1 0; min-height: 0; display: flex">{main(cbar("1장 · 첫 번째 등", saved("저장 중") + icon("more", "더 보기"), "cover/Overview") + body(col(lines(), 16), 24, st=END, go="up") + low(val="그럼 누구 거지?", focus=True))}</div>' + keys(KW))
# ── 세로로 돌린 펼친 화면
def mbar(t, right, back="open/Overview", menu=False): return cbar(t, right, back, menu)
def m_write(): return main(mbar("1장 · 첫 번째 등", saved("1,284자 · 저장됨") + icon("panel", "사이드 보기", href="mid/Peek") + icon("more", "더 보기")) + write_body(36) + composer(36))
def msheet(inner, title): return f'<div style="position: absolute; inset: 0; background: #00000066"></div><section aria-label="{title}" style="position: absolute; left: 32px; right: 32px; bottom: 0; box-sizing: border-box; background: var(--sheet); border-radius: 28px 28px 0 0; padding: 8px 24px 24px; display: flex; flex-direction: column"><div style="width: 36px; height: 4px; border-radius: 2px; background: var(--edge); margin: 0 auto 12px; flex: none"></div>{inner}</section>'
def m_peek(): return m_write() + msheet(row(person(22, 48) + '<span style="flex: 1 1 0"></span>' + box(icon("full", "전체 페이지 보기", href="mid/Wiki"), "margin-right: -14px"), 0) + row(col(props(3) + para(INTRO, "font-size: 15px; line-height: 24px; margin-top: 8px"), 0, "flex: 1 1 0; min-width: 0") + col(h2("관계", st="min-height: 40px") + rels(), 0, "flex: 1 1 0; min-width: 0"), 32, "align-items: flex-start; margin-top: 8px"), "하늬")
def m_over():
    left = col(h2("원고", icon("plus", "새 장", 20, "sub")) + "".join(item("", a, b_, c, "mid/Write" if i == 0 else None, 56) for i, (a, b_, c) in enumerate(CHAP)), 0, "flex: 1 1 0; min-width: 0")
    right = col(h2("위키", icon("plus", "새 페이지", 20, "sub", "cover/NewDoc")) + "".join(item(I(i, 20, "sub"), a, "", n, "open/WikiList" if a == "인물" else None, 48) for i, a, _, n in CATS), 0, "flex: 1 1 0; min-width: 0")
    return main(mbar("", icon("search", "검색", href="cover/Search") + icon("staron", "즐겨찾기 끄기", c="gold") + icon("more", "더 보기"), menu=True) + body(col(h1("유리등 항로") + para("안개 바다를 건너는 등대선의 견습 항해사 이야기.", "color: var(--sub)"), 8) + resume() + row(left + right, 32, "align-items: flex-start"), 36, 24))
def m_drawer(): return m_over() + '<div style="position: absolute; inset: 0; background: #00000066"></div><div style="position: absolute; left: 0; top: 0; bottom: 0; display: flex">' + side("over", 320) + "</div>"
def m_wiki(): return main(mbar("", saved() + icon("undo", "되돌리기") + icon("open", "페이지 잠금") + icon("more", "더 보기")) + body(person() + props() + col(h2("소개") + para(INTRO)) + col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + rels()) + col(h2("백링크") + seen()) + quiet("블록 추가", "plus", edge="left"), 36, 16))
def m_nodes():
    pts = {"무진": (170, 280, "선장", ""), "하늬": (352, 450, "견습 항해사", ""), "라온": (534, 280, "밀수선 선장", ""), "북항": (170, 640, "장소", "pin"), "미르": (534, 640, "안개 목소리", "")}
    return main(mbar("관계도", saved() + icon("undo", "되돌리기") + icon("fit", "화면에 맞추기") + icon("word", "리스트로 보기") + icon("more", "더 보기"), menu=True) + '<div style="position: absolute; left: 12px; right: 12px; top: 64px; bottom: 12px; border-radius: 28px; background: var(--side)"></div>' + nodes(MW, MH, pts, EDGES) + pick("left: 28px; bottom: 28px") + primary("페이지 추가", "plus", "position: absolute; right: 28px; bottom: 28px"))
# ── 큰 글자: 안드로이드 200% 표(androidx FontScaleConverterFactory, Apache-2.0)
F, T = (8, 10, 12, 14, 18, 20, 24, 30, 100), (16, 20, 24, 26, 30, 34, 36, 38, 100)
def f2(v):
    i = max(1, next(i for i, a in enumerate(F) if a >= v)); return T[i-1] + (v - F[i-1]) / (F[i] - F[i-1]) * (T[i] - T[i-1])
def big(html, go=""):
    def one(m):
        s = m[1]; q = re.findall(r"font-size: ([\d.]+)px", s); a = float(q[-1]) if q else None   # 덧쓴 값이 있으면 마지막 것이 이긴다
        s = re.sub(r"font-size: ([\d.]+)px", lambda k: f"font-size: {f2(float(k[1])):.1f}px", s)
        return 'style="' + re.sub(r"line-height: ([\d.]+)px", lambda k: f"line-height: {float(k[1]) * f2(a or 17) / (a or 17):.0f}px", s) + '"'
    # 글 옆 아이콘만 키운다. 아이콘뿐인 버튼(48)은 그대로 두어 끝선이 어긋나지 않는다
    html = re.sub(r'(?<!flex: none; ">)(<svg aria-hidden="true" viewBox="0 0 24 24" )width="20" height="20"', r'\1width="28" height="28"', html)
    if go: html = html.replace('<div style="flex: 1 1 0; min-height: 0; overflow: hidden;', f'<div data-scroll="{go}" style="flex: 1 1 0; min-height: 0; overflow: hidden;', 1)
    return f'<div data-big style="display: contents; font-size: {f2(15):.1f}px; line-height: 40px">' + re.sub(r'style="([^"]*)"', one, html) + "</div>"
# ── 긴 이름
LONG = ("1장 · 등대선이 마지막으로 항구를 떠나던 날 아무도 배웅하지 않았다", "알렉산드라 표도로브나 베르시닌스카야", "유리등이 꺼진 바다를 건너는 마지막 항로의 기록")
def l_write():
    t = LONG[1]; s1 = say(t, "배웅은 필요 없어요. 돌아올 테니까."); s2 = say("하늬", "그럼 등은 켜 둘게요.")
    return main(cbar(LONG[0], saved() + icon("more", "더 보기"), "cover/Overview") + body(col(s1 + s2 + note("하늬, 부두 끝까지 뛰어간다."), 16), 24, st=END, go="up") + composer(24).replace("하늬의 대사", f"{t}의 대사").replace(face("무진", 36), "@2").replace(face("하늬", 36, True), face(t, 36, True)).replace("@2", face("하늬", 36)).replace("지금 화자 하늬", f"지금 화자 {t}").replace("무진으로", "하늬로"))
def l_over():
    return main(cbar("", icon("search", "검색", href="cover/Search") + icon("staron", "즐겨찾기 끄기", c="gold") + icon("more", "더 보기"), menu=True) + body(h1(LONG[2]) + primary("1장 이어 쓰기", href="cover/Write") + col(h2("원고", icon("plus", "새 장", 20, "sub")) + item("", LONG[0], "", "오늘", h=48) + item("", "2장 · 젖은 발자국", "", "어제", h=48)) + col(h2("인물") + item(face(LONG[1], 32), LONG[1], "", "등불조합", h=56) + item(face("하늬", 32), "하늬", "", "등불조합", h=56)), 24, 16))
def l_wiki(): return main(cbar("", saved() + icon("undo", "되돌리기") + icon("open", "페이지 잠금") + icon("more", "더 보기"), "cover/WikiList") + body(row(face(LONG[1], 48) + col(h1(LONG[1]) + sub("인물"), 0, "min-width: 0"), 16, "align-items: flex-start") + col(prop("역할", "사라진 등대선 「늦봄」의 마지막 선장") + prop("소속", lk("북쪽 바다 유리등 관리 조합")) + prop("다른 이름", "사샤, 늦봄의 선장")) + col(h2("소개") + para("항해 일지에 이름을 다 적지 못해 늘 「사샤」라고만 서명한 사람.")), 24, 12))
def spec():
    b = d.b
    return d.doc("기기와 글자", "틀은 창의 폭과 높이로, 글자는 기기 설정으로 정해짐", d.sec("창의 크기", d.table(("창", "보기", "틀"), [
        (b("폭 600 미만"), "접은 화면 · 화면을 반으로 나눴을 때", "한 칸 · 좌우 24 · 아래 시트"), (b("폭 600–839"), "펼친 화면을 세로로", "한 칸 · 좌우 36 · 시트는 가운데 640까지"), (b("폭 840 이상"), "펼친 화면", "사이드바 240 + 본문 · 좌우 48"), (b("높이 480 미만"), "접은 화면을 가로로", "입력 막대를 한 줄로 · 높이 64")], "160px 1fr 1fr"), "기기 이름이 아니라 앱이 받은 창으로 판단 · 접고 펴고 돌리고 나눌 때마다 다시"),
      d.sec("키보드", d.table(("상황", "규칙"), [(b("올라올 때"), "입력 막대가 키보드와 함께 올라옴 · 보던 마지막 블록도 같이"), (b("위로 넘겨 읽던 중"), "읽던 자리 그대로 · 맨 아래로 끌고 가지 않음"), (b("편집 중인 블록"), "입력 막대 바로 위에 보이게"), (b("사이드바"), "움직이지 않음 · 키보드가 아래를 덮음"), (b("보낸 뒤"), "키보드 그대로 · 이어서 입력"), (b("내릴 때"), "뒤로 한 번 · 쓰던 글 유지")], "200px minmax(0, 1fr)")),
      d.sec("큰 글자", d.table(("부품", "커질 때"), [(b("확대"), "기기 설정을 그대로 · 200%까지 · 큰 글자일수록 덜 커짐"), (b("줄 · 메뉴 · 관계도 카드"), "높이가 글을 따라 늘어남 · 48과 56은 가장 작은 값"), (b("메뉴 자리"), "누른 블록을 덮지 않음 · 위에 자리가 없으면 아래로"), (b("이름 옆 칸"), "속성 이름, 연도의 폭도 글자와 같이"), (b("아이콘"), "글 옆 아이콘은 28까지 · 누르는 자리는 48 그대로"), (b("위 막대"), "제목은 한 줄, 말줄임 · 글자 수는 숨기고 저장 상태만"), (b("두 칸"), "150%부터 속성은 본문 위로")], "200px minmax(0, 1fr)"), "앱 안의 글자 크기 설정은 따로 두지 않음"),
      d.sec("긴 이름", d.table(("자리", "규칙"), [(b("페이지 제목"), "줄이지 않음 · 여러 줄"), (b("위 막대 · 사이드바 · 목록"), "한 줄, 끝을 말줄임 · 오른쪽 값은 그대로"), (b("원고의 화자"), "한 줄, 말줄임"), (b("관계도 카드"), "폭 200까지, 말줄임"), (b("속성 값"), "여러 줄")], "240px minmax(0, 1fr)")))
