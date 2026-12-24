"""바탕과 부품 규격 보드. 폭 1200, 높이는 재서 정한다(heights.json)."""
from lib import *; from screens import *
W = 1200
def doc(title, desc, *secs): return f'<div style="width: 100%; box-sizing: border-box; padding: 56px 64px 64px; display: flex; flex-direction: column; gap: 44px">' + col(h1(title, 34) + para(desc, "color: var(--sub)"), 8) + "".join(secs) + "</div>"
def sec(t, inner, d=""): return col(col(f'<h2 style="margin: 0; font-size: 20px; line-height: 28px; font-weight: 700">{t}</h2>' + (sub(d, "font-size: 14px; line-height: 22px") if d else ""), 2) + inner, 16)
def table(head, rows, cols):
    g = f"display: grid; grid-template-columns: {cols}; column-gap: 24px; align-items: center; "
    h = f'<div style="{g}padding-bottom: 8px">' + "".join(sub(x, "font-weight: 600") for x in head) + "</div>"
    return col(h + "".join(f'<div style="{g}min-height: 52px; padding: 8px 0; box-sizing: border-box; border-top: 1px solid var(--line)">' + "".join(f'<div style="min-width: 0">{c}</div>' for c in r) + "</div>" for r in rows))
def cells(xs, w=200): return '<div style="display: flex; flex-wrap: wrap; gap: 24px 28px">' + "".join(col(box(x, f"min-height: 56px; display: flex; align-items: center; {'width: '+str(w)+'px' if w else ''}") + sub(t, "white-space: pre-line"), 6) for t, x in xs) + "</div>"
def b(t): return f'<b style="font-weight: 600">{t}</b>'
def off(x): return x.replace('type="button"', 'type="button" disabled').replace('style="border: 0;', 'style="opacity: .38; border: 0;')
def swatch(k, m): return f'<span style="display: block; width: 100%; height: 40px; border-radius: 14px; background: {V[k][m]}; box-shadow: inset 0 0 0 1px #8D8D8D55"></span>'
def dim(t): return f'<span style="font-size: 14px; line-height: 20px; font-variant-numeric: tabular-nums">{t}</span>'

def color():
    R = [("bg", "바탕", "background", "모든 화면의 바닥"), ("side", "옅은 바탕", "surface", "관계도 판"), ("fill", "면", "surfaceContainer", "사이드바 · 사이드 보기 · 카드 · 보조 버튼 · 칩"), ("press", "누름", "gray 5", "면을 누르는 동안"), ("sel", "선택", "primaryContainer", "목록에서 고른 줄"), ("pick", "뒤집은 선택", "새 역할", "면 위에서 고른 줄(사이드바)"), ("sheet", "시트", "새 역할", "시트 · 대화상자"), ("menu", "메뉴", "새 역할", "메뉴 · 떠 있는 막대"),
         ("line", "선", "outlineVariant", "시안의 표에만"), ("edge", "테두리", "outline", "입력란 · 관계도 카드 · 꺼진 스위치"), ("sub", "보조 글자", "onSurfaceVariant", "설명 · 날짜 · 개수 · 빈칸 안내"), ("on", "본문 글자", "onSurface · primary", "본문 · 제목 · 주 버튼 바탕"), ("inv", "반전 글자", "onPrimary", "주 버튼 위 글자")]
    A = [("accent", "보라", "accent", "지금 화자 · 커서 · 포커스 · 고른 카드"), ("link", "남색", "link", "페이지 링크 · 각주"), ("gold", "금", "tertiary", "즐겨찾기 별"), ("danger", "빨강", "error", "삭제 · 오류"),
         ("p1", "인물 1", "대표색", "얼굴 바탕"), ("p2", "인물 2", "대표색", "얼굴 바탕"), ("p3", "인물 3", "대표색", "얼굴 바탕"), ("p4", "인물 4", "대표색", "얼굴 바탕")]
    def tb(rs):
        out = []
        for k, n, tk, use in rs:
            isf = k in ("sub", "on", "accent", "link", "gold", "danger", "edge")
            f = (lambda m: f"{ratio(V[k][m], V['bg'][m]):.1f}") if isf else (lambda m: f"{ratio(V['on'][m], V[k][m]):.1f}" if k not in ("inv", "line") else "")
            out.append((b(n), swatch(k, 0), dim(V[k][0].upper()), swatch(k, 1), dim(V[k][1].upper()), dim(f(0) + (" / " + f(1) if f(0) else "")), dim(tk), use))
        return table(("이름", "밝게", "", "어둡게", "", "대비", "토큰", "쓰는 곳"), out, "92px 84px 76px 84px 76px 88px 160px minmax(0, 1fr)")
    return doc("색", "화면은 흑백, 색은 뜻이 있는 작은 곳에만", sec("흑백 열", tb(R), "대비는 밝게 / 어둡게 · 글자와 테두리는 바탕 위, 면은 본문 글자 기준"), sec("뜻이 있는 색 여덟", tb(A)),
      sec("규칙", table(("상황", "규칙"), [(b("면 위의 면"), "두 겹까지 · 면 위에서 고른 줄은 「뒤집은 선택」"), (b("색만으로 구분"), "금지 · 고른 것은 굵기나 체크, 오류는 문구와 함께"), (b("꺼진 것"), "불투명도 38% · 이유를 가까이에 표시"), (b("덮는 막"), "검정 40% · 시트와 대화상자 뒤에만")], "200px minmax(0, 1fr)")))
def typo():
    T = [("제목 크게", 28, 36, 700, "-0.02em", "headlineMedium", "페이지 제목", "첫 번째 등"), ("제목 중간", 22, 29, 700, "-0.02em", "titleLarge", "시트 · 대화상자 · 빈 화면", "새 페이지"), ("제목 작게", 16, 24, 700, "0", "titleMedium", "묶음 제목 · 접은 화면의 위 막대", "관계"),
         ("본문", 17, 28, 400, "0", "bodyLarge", "대사 · 위키 본문 · 입력란", "아니요. 그런데 목소리가 제 이름을 알고 있었어요."), ("장면", 17, 28, 600, "0", "bodyLarge 굵게", "장면 블록", "선실 복도. 젖은 발자국이 끊겨 있다."), ("지침", 15, 24, 400, "0", "bodyMedium", "지침 블록", "하늬, 발자국을 따라 무릎을 꿇는다."),
         ("목록", 15, 22, 500, "0", "labelLarge", "목록 줄 · 버튼 · 메뉴 · 칩", "등불조합"), ("설명", 13, 18, 400, "0", "bodySmall", "날짜 · 개수 · 둘째 줄", "견습 항해사")]
    rows = [(b(n), f'<span style="font-size: {s}px; line-height: {l}px; font-weight: {w}; letter-spacing: {ls}">{ex}</span>', dim(f"{s} / {l}"), dim(w), dim(tk), use) for n, s, l, w, ls, tk, use, ex in T]
    fam = lambda f, n, d: col(f'<p style="margin: 0; font-family: {f}; font-size: 17px; line-height: 28px">안개 속에서 들리는 목소리에 가장 먼저 대답하고 싶어 한다.</p>' + b(n) + sub(d), 4, "flex: 1 1 0; background: var(--fill); border-radius: 24px; padding: 20px 24px")
    return doc("글자", "여덟 단계 · 가장 작은 글자 13", sec("단계", table(("이름", "보기", "크기 / 줄", "굵기", "토큰", "쓰는 곳"), rows, "92px minmax(0, 1fr) 80px 48px 140px 200px")),
      sec("글꼴", row(fam(FONT, "기본", "프리텐다드 · 모든 글자") + fam(SERIF, "세리프", "본명조 · 대사와 본문만") + fam("'Nanum Gothic','Noto Sans KR',sans-serif", "고딕", "나눔고딕 · 모든 글자"), 16, "align-items: stretch")),
      sec("규칙", table(("상황", "규칙"), [(b("한 줄 길이"), "최대 680dp(한글 40자) · 넘으면 가운데 정렬"), (b("줄바꿈"), "어절 단위 · 양끝 맞춤 없음"), (b("크기"), "기기 글자 크기를 그대로 반영"), (b("긴 이름"), "목록은 한 줄 말줄임, 페이지 제목은 두 줄까지"), (b("굵기"), "400 · 500 · 600 · 700 · 기울임은 사용자가 고른 글에만")], "200px minmax(0, 1fr)")))
def space():
    bars = "".join(row(f'<span style="width: 40px">{b(str(n))}</span><span style="width: {n*3}px; height: 20px; border-radius: 6px; background: var(--p1)"></span>' + sub(u), 16, "min-height: 32px") for n, u in ((4, "아이콘과 붙은 글자"), (8, "버튼 사이 · 판 바깥 여백"), (12, "얼굴과 이름 사이 · 입력 막대 좌우"), (16, "블록과 블록 사이 · 시트 안 묶음"), (20, "카드 · 입력란 · 칩 안쪽"), (24, "접은 화면 좌우 · 묶음과 묶음 사이"), (32, "두 칸 사이 · 목록과 상세의 좌우"), (48, "펼친 화면 좌우 · 누르는 자리")))
    rad = "".join(col(f'<span style="width: 112px; height: 72px; border-radius: {r}px; background: var(--fill); box-shadow: inset 0 0 0 1.5px var(--edge)"></span>' + b(n) + sub(u, "white-space: pre-line"), 6, "width: 184px") for r, n, u in ((16, "16", "고른 줄 · 고른 블록\n블록 추가 칸"), (24, "24", "카드 · 메뉴 · 띠"), (28, "28", "사이드바 · 시트 · 대화상자"), (36, "끝까지", "버튼 · 칩 · 입력란\n얼굴 · 관계도 카드")))
    ele = "".join(col(f'<span style="width: 160px; height: 72px; border-radius: 24px; background: var(--bg); box-shadow: {s}"></span>' + b(n) + sub(u), 6, "width: 232px") for s, n, u in (("inset 0 0 0 1px var(--line)", "바닥", "그림자 없음"), ("0 2px 12px #0000002e", "떠 있는 막대", "관계도 선택 막대"), ("0 4px 24px #0000002e", "메뉴", "메뉴 · 링크 추천")))
    return doc("간격과 모양", "4의 배수 간격, 네 가지 둥글기", sec("간격", col(bars, 4)), sec("둥글기", row(rad, 24, "align-items: flex-start"), "안쪽은 바깥쪽보다 덜 둥글게 · 사이드바 28, 그 안의 줄 16"), sec("높이", row(ele, 24)),
      sec("누르는 자리", table(("항목", "크기"), [(b("최소"), "48 × 48dp · 그림이 작아도 같음"), (b("눈으로 맞추는 값"), "이름과 설명 사이 2 · 아이콘 버튼의 가장자리 −14 · 얼굴 글자는 지름의 40%"), (b("서로 사이"), "8dp · 자리가 48인 아이콘 버튼끼리는 0"), (b("목록 줄"), "한 줄 48 · 얼굴이나 사용자 글이 있는 한 줄 56 · 두 줄 64dp")], "200px minmax(0, 1fr)")))
def layout():
    def fr(w, h, parts, cap):
        s = .3
        ins = "".join(f'<span style="position: absolute; left: {x*s:.0f}px; top: {y*s:.0f}px; width: {pw*s:.0f}px; height: {ph*s:.0f}px; border-radius: {r}px; background: var(--{c}); display: flex; align-items: center; justify-content: center; text-align: center; font-size: 13px; line-height: 18px">{t}</span>' for x, y, pw, ph, r, c, t in parts)
        return col(f'<div style="position: relative; width: {w*s:.0f}px; height: {h*s:.0f}px; border-radius: 14px; box-shadow: 0 0 0 1px var(--edge)">{ins}</div>' + sub(cap, "white-space: pre-line"), 10)
    f = [fr(475, 751, [(0, 24, 475, 52, 0, "bg", "위 막대"), (24, 88, 427, 540, 8, "p2", "본문"), (12, 640, 451, 100, 8, "fill", "입력 막대")], "접은 화면 475 × 751\n한 칸 · 좌우 24"), fr(700, 704, [(0, 24, 700, 52, 0, "bg", "위 막대"), (36, 88, 628, 480, 8, "p2", "본문"), (24, 580, 652, 108, 8, "fill", "입력 막대")], "좁게 펼친 화면 600–839\n한 칸 · 사이드바는 접힘"),
         fr(932, 704, [(8, 8, 240, 688, 8, "fill", "사이드바\n240"), (296, 88, 588, 480, 8, "p2", "본문"), (296, 580, 588, 108, 8, "fill", "입력 막대")], "펼친 화면 932 × 704\n사이드바 240 + 본문"), fr(932, 704, [(36, 88, 508, 480, 8, "p2", "본문"), (24, 580, 540, 108, 8, "fill", "입력 막대"), (584, 8, 340, 688, 8, "fill", "사이드 보기\n340")], "사이드 보기를 열면\n사이드바가 접힘")]
    return doc("화면 틀", "모든 화면이 쓰는 네 가지 틀", sec("틀", '<div style="display: flex; flex-wrap: wrap; gap: 32px 40px; align-items: flex-end">' + "".join(f) + "</div>", "폴드8 크기는 배율 420 계산값 · 실제 기기 측정 전"),
      sec("폭에 따라 바뀌는 것", table(("부품", "600 미만", "600–839", "840 이상"), [(b("사이드바"), "≡로 열기, 폭 320", "≡로 열기, 폭 320", "늘 보임, 폭 240"), (b("사이드 보기"), "아래에서 올라오는 시트", "아래에서 올라오는 시트", "오른쪽 판 340"), (b("목록과 상세"), "한 칸씩", "한 칸씩", "목록 300 + 상세"), (b("새 페이지"), "아래 시트", "아래 시트", "가운데 대화상자 540"), (b("위 막대 제목"), "뒤로 + 제목", "뒤로 + 제목", "경로 (위키 / 인물 / 하늬)"), (b("좌우 여백"), "24", "36", "48")], "160px repeat(3, minmax(0, 1fr))")),
      sec("접고 펼 때", table(("상황", "규칙"), [(b("쓰던 글"), "글과 커서 자리 유지"), (b("열어 둔 페이지"), "열린 채로 사이드 보기 ↔ 시트"), (b("스크롤"), "보던 블록의 자리 유지")], "200px minmax(0, 1fr)")))
def icons():
    N = [("home", "홈"), ("search", "검색"), ("pen", "원고"), ("book", "위키"), ("board", "관계도"), ("time", "타임라인"), ("note", "메모"), ("gear", "설정"), ("user", "인물"), ("pin", "장소"), ("shield", "세력"), ("word", "용어"), ("menu", "사이드바"), ("panel", "사이드 보기"), ("full", "전체 페이지"), ("more", "더 보기"), ("back", "뒤로"), ("x", "닫기"), ("plus", "추가"), ("send", "보내기"), ("undo", "되돌리기"), ("open", "잠금 풀림"), ("lock", "잠금"), ("star", "즐겨찾기"), ("link", "링크"), ("clip", "페이지 링크"), ("swap", "전환"), ("trash", "삭제"), ("file", "내보내기"), ("web", "웹 연결")]
    return doc("아이콘과 움직임", "선 굵기 1.7, 둥근 끝과 모서리", sec("아이콘", '<div style="display: grid; grid-template-columns: repeat(10, minmax(0, 1fr)); gap: 24px 8px">' + "".join(col(I(n, 24) + sub(t), 8, "align-items: center") for n, t in N) + "</div>", "목록 20 · 위 막대 22 · 빈 화면 28dp · 글자 없는 아이콘에는 읽기용 이름"),
      sec("움직임", table(("일", "시간", "모양"), [(b("누름"), dim("100ms"), "면 한 단계 진하게 · 크기 그대로"), (b("메뉴 · 칩"), dim("150ms"), "투명도만"), (b("사이드바 · 시트"), dim("250ms"), "가장자리에서 들어오며 감속"), (b("페이지 이동"), dim("200ms"), "교차 투명도 · 밀기와 확대 없음"), (b("블록 옮기기"), dim("150ms"), "다른 블록이 비키는 움직임"), (b("동작 줄이기"), dim("0ms"), "모두 즉시")], "200px 100px minmax(0, 1fr)"), "상시 움직임 없음"))
def terms():
    T = [("서재 · 홈(모래시계)", "프로젝트", "앱"), ("개요", "홈", "사이드바"), ("패널", "사이드바", "사이드바"), ("찾기", "검색", "모든 곳"), ("노드 · 추리 보드", "관계도", "보기"), ("사건 분류 · 연표", "타임라인", "보기"), ("조사 노트 · 조사 수첩", "메모", "사이드바"), ("문서", "페이지", "모든 곳"), ("새 문서", "새 페이지", "추가"), ("인포박스", "속성", "위키"), ("유형 변경", "전환", "블록 메뉴"), ("문단", "텍스트", "블록"), ("섹션 제목 · 소제목", "제목 1 · 제목 2", "블록"), ("표지", "커버", "프로젝트 설정"), ("잠금(보기 모드)", "페이지 잠금", "페이지 메뉴"), ("이 문서가 나오는 곳", "백링크", "위키"), ("(없던 것)", "사이드 보기", "보기"), ("(없던 것)", "휴지통 · 복원", "설정"), ("보관", "보관함", "프로젝트"), ("새 버전 파일", "읽기 전용", "안내")]
    K = [("원고 · 장", "앱의 중심"), ("대사 · 지침 · 장면", "블록 종류의 이름"), ("위키 · 관계 · 각주", "뜻이 분명"), ("탐정 이름", "설정 › 용어에서 선택 시")]
    return doc("용어", "노션 한국어판 기준 · 한 가지에 한 이름", sec("바뀌는 말", table(("지금", "새 이름", "보이는 곳"), [(sub(a, "font-size: 15px"), b(n), c) for a, n, c in T], "minmax(0, 1fr) minmax(0, 1fr) 200px")), sec("그대로 두는 말", table(("이름", "까닭"), [(b(a), c) for a, c in K], "minmax(0, 1fr) minmax(0, 2fr)")),
      sec("문장", table(("자리", "이렇게", "보기"), [(b("버튼"), "하는 일 하나", "이어 쓰기 · 만들기 · 복원"), (b("빈 화면"), "상태 + 다음 할 일", "인물 없음"), (b("오류"), "일어난 일 + 글의 상태", "저장 실패 · 쓴 글은 화면에 그대로"), (b("확인"), "대상 이름 + 결과", "「겨울섬의 선장」 영구 삭제 · 복원 불가")], "120px minmax(0, 1fr) minmax(0, 1fr)")))

def modeline(): return modes("대사").replace("box-shadow: inset 0 -2px 0 var(--on)", "text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px")
# ── 부품 ────────────────────────────────────────────────
def buttons():
    foc = lambda x: x.replace("border: 0;", "border: 0; outline: 2px solid var(--accent); outline-offset: 2px;", 1)
    spin = '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 4a8 8 0 1 1-8 8"/></svg>'
    def states(mk, pr): return [(b("기본"), mk("")), ("누름", mk(pr)), ("포커스", foc(mk(""))), ("꺼짐", off(mk("")))]
    kinds = [("주 버튼", lambda s: primary("이어 쓰기", st=s), "opacity: .82; ", "한 화면에 하나"), ("보조 버튼", lambda s: second("가져오기", "file", s), "background: var(--press); ", "주 버튼 옆, 또는 덜 중요한 일"), ("글자 버튼", lambda s: quiet("새 장", "plus", "padding: 0 14px 0 0; " + s), "background: var(--fill); ", "목록 끝의 추가"), ("삭제 버튼", lambda s: primary("삭제", st="background: var(--danger); " + s), "opacity: .82; ", "확인 대화상자 안에서만"), ("아이콘 버튼", lambda s: icon("more", "더 보기", st=s), "background: var(--fill); ", "위 막대"), ("추가 버튼", lambda s: btn(I("plus", 24), "width: 56px; height: 56px; border-radius: 28px; background: var(--on); color: var(--inv); display: flex; align-items: center; justify-content: center; " + s, "추가"), "opacity: .82; ", "접은 화면의 관계도에만")]
    rows = [(col(b(n) + sub(u), 0), *[box(x, "display: flex") for _, x in states(mk, pr)]) for n, mk, pr, u in kinds]
    return doc("버튼", "높이 48, 끝까지 둥글게 · 진할수록 먼저", sec("종류와 상태", table(("종류", "기본", "누름", "포커스", "꺼짐"), rows, "minmax(0, 1.5fr) repeat(4, minmax(0, 1fr))")),
      sec("불러오는 중", row(btn(spin + "<span>내보내는 중</span>", "height: 48px; padding: 0 24px; border-radius: 24px; background: var(--on); color: var(--inv); font-size: 15px; font-weight: 600; display: flex; align-items: center; gap: 8px") + sub("0.3초 초과 시에만 · 폭 고정"), 20)),
      sec("치수", table(("항목", "값"), [(b("안쪽 여백"), "주 24 · 보조 20 · 글자 0 (면이 없음)"), (b("글자"), "15 · 주 버튼 600, 보조 500"), (b("아이콘"), "20, 글자와 8 띄움"), (b("두 개 나란히"), "사이 8, 같은 폭 · 주 버튼은 오른쪽")], "200px minmax(0, 1fr)")))
def fields():
    fw = lambda x: box(x, "width: 300px; display: flex")
    err = fw(field("이름", "하늬", id="f4").replace("1px solid var(--edge)", "2px solid var(--danger)"))
    seg = row(chip("전체 3", True) + chip("페이지 2") + chip("원고 1"), 8)
    return doc("입력과 고르기", "입력란은 테두리, 고르기는 면", sec("입력란", cells([("비어 있음", fw(field("이름", id="f1"))), ("입력 중 · 테두리 2, 보라", fw(field("이름", "소라", True, "f2"))), ("입력됨", fw(field("이름", "소라", id="f3"))), ("오류 · 아래에 이유", col(err + sub("같은 이름의 인물 있음", "color: var(--danger); padding-left: 20px"), 4)), ("꺼짐", box(fw(field("이름", "소라", id="f5")), "opacity: .38"))], 300), "높이 48, 안쪽 20, 글자 17 · 다섯 줄까지 늘어나고 이후 안쪽 스크롤"),
      sec("칩", cells([("하나만 고르기 · 보기 전환", seg), ("누름", btn("원고 1", "height: 48px; padding: 0 20px; border-radius: 24px; font-size: 15px; background: var(--press)")), ("꺼짐", off(chip("원고 0")))], 0), "높이 48, 안쪽 20, 사이 8 · 넘치면 가로 스크롤"),
      sec("모드", cells([("대사 · 지침 · 장면 — 고른 것은 굵게 + 아래 줄 2", modeline())], 0)),
      sec("스위치", cells([("켜짐", switch(True)), ("꺼짐", switch(False)), ("바꿀 수 없음", box(switch(True), "opacity: .38"))], 140), "44 × 26 · 줄 전체가 누르는 자리 · 즉시 저장"))
def lists():
    v = lambda x: box(x, "width: 440px")
    pr = lambda x: box(x, "width: 440px; background: var(--fill); border-radius: 16px; padding: 0 12px; margin: 0 -12px")
    return doc("목록과 얼굴", "모든 목록에 같은 줄 하나 · 선 없이 간격으로", sec("줄의 모양", cells([("한 줄 48 · 아이콘 + 이름 + 개수", v(item(I("user", 20, "sub"), "인물", "", "4", h=48))), ("두 줄 64 · 얼굴 + 이름 + 설명", v(item(face("하늬", 40), "하늬", "견습 항해사", h=64))), ("두 줄 64 · 오른쪽 날짜", v(item("", "안개 소리 자료", "링크 2 · 이미지 1", "어제", h=64))), ("관계 56 · 오른쪽 관계 이름", v(item(face("무진", 32), "무진", "", "스승"))), ("고른 줄 · 면 + 굵게", v(col(item(face("하늬", 36), b("하늬"), "견습 항해사", "", h=64, on=True)))), ("누름", pr(item(face("무진", 36), "무진", "「여름별」의 선장", h=64))), ("긴 이름 · 한 줄에서 말줄임", v(item(face("라온", 36), "라온, 북항에서 가장 오래 살아남은 밀수선의 세 번째 선장", "밀수선단", "12월 20일", h=64))), ("체크", v(item("", "기본", "프리텐다드", I("check", 20), h=64)))], 440)),
      sec("얼굴", cells([("40 · 화자", face("하늬", 40)), ("지금 화자\n테두리 2, 틈 2", face("하늬", 40, True)), ("36 · 대사", face("무진", 36)), ("32 · 관계", face("라온", 32)), ("48 · 페이지 제목", face("미르", 48)), ("색이 없는 인물", face("소라", 40)), ("이름 없음", f'<span style="width: 40px; height: 40px; border-radius: 20px; background: var(--fill); display: flex; align-items: center; justify-content: center">{I("user", 20, "sub")}</span>')], 120), "사진, 없으면 이름 첫 글자"),
      sec("줄에서 할 수 있는 일", table(("동작", "결과"), [(b("누르기"), "열기"), (b("꾹 누르기"), "메뉴 · 보관함으로 이동, 삭제 등"), (b("꾹 누르고 끌기"), "장과 즐겨찾기 목록에서만"), (b("옆으로 밀기"), "없음 · 실수로 삭제 방지")], "200px minmax(0, 1fr)")))
def overlays():
    mn = '<div style="position: relative; width: 240px; height: 260px">' + __import__("extra").menu([("pen", "편집", "sub", 0), ("text", "지침으로 전환", "sub", 0), ("plus", "아래에 추가", "sub", 0), ("swap", "옮기기", "sub", 0), ("trash", "삭제", "danger", 0)], "left: 0; top: 0;") + "</div>"
    dl = dialog("「겨울섬의 선장」 영구 삭제", "복원 불가", "영구 삭제", "width: 363px; box-shadow: 0 4px 24px #0000002e; ")
    toast1 = toast("대사 삭제됨", "되돌리기", "width: 380px; ")
    bn = lambda *a: box(banner(*a), "width: 480px")
    return doc("떠오르는 것", "메뉴, 시트, 대화상자, 알림 · 한 번에 하나", sec("메뉴와 대화상자", row(col(mn + sub("메뉴 · 폭 240, 줄 48, 삭제는 맨 아래"), 8) + col(dl + sub("대화상자 · 좌우 32 띄움, 되돌릴 수 없는 일에만"), 12), 72, "align-items: flex-start")),
      sec("알림", cells([("잠깐 뜨는 알림 · 4초, 되돌리기가 있으면 8초", toast1)], 0)), sec("띠", cells([("알려 줄 것이 계속될 때", bn("web", "웹에서 편집 중 · 여기서는 읽기 전용", "연결 끊기")), ("읽기 전용", bn("lock", "새 버전에서 만든 파일 · 읽기 전용", "자세히")), ("저장 실패 · 고칠 때까지 남음", bn("file", "저장 실패 · 쓴 글은 화면에 그대로", "다시 저장"))], 480)),
      sec("저장 상태", cells([("평소", saved("저장됨")), ("0.5초 넘게 걸릴 때", saved("저장 중")), ("실패 · 띠와 함께", sub("저장 안 됨", "color: var(--danger); font-weight: 600"))], 160)),
      sec("무엇을 쓸까", table(("하려는 일", "부품"), [(b("고르거나 짧게 적기"), "접은 화면은 시트, 펼친 화면은 대화상자"), (b("그 자리의 동작"), "메뉴"), (b("되돌릴 수 있는 삭제"), "즉시 삭제 + 알림에 되돌리기"), (b("되돌릴 수 없는 삭제"), "대화상자로 확인")], "240px minmax(0, 1fr)")))
def bars():
    fw = lambda x, w=475: box(x, f"width: {w}px; border-radius: 24px; background: var(--bg); box-shadow: 0 0 0 1px var(--line); overflow: hidden; padding-bottom: 8px")
    return doc("막대와 사이드바", "이동은 사이드바, 화면의 일은 위 막대", sec("위 막대", cells([("접은 화면 · 첫 화면: ≡", fw(cbar("관계도", icon("fit", "화면에 맞추기") + icon("more", "더 보기"), menu=True))), ("접은 화면 · 안쪽: 뒤로", fw(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기")))), ("펼친 화면 · 경로를 눌러 위로", fw(bar(crumb("위키", "인물", "하늬"), saved() + icon("undo", "되돌리기") + icon("open", "페이지 잠금") + icon("more", "더 보기")), 684))], 0), "높이 52, 안전 영역 별도 · 아이콘 셋까지, 나머지는 더 보기"),
      sec("사이드바", row(box(side("c1"), "display: flex; height: 640px") + box(side("people", wiki=True), "display: flex; height: 704px") + table(("줄", "규칙"), [(b("프로젝트 이름"), "다른 프로젝트로 전환"), (b("원고 · 위키"), "지금 있는 쪽만 펼침, 나머지는 개수만"), (b("고른 줄"), "바탕색 + 굵게"), (b("하위 페이지"), "32 들여쓰기, 한 단까지"), (b("맨 아래"), "메모와 설정은 늘 같은 자리"), (b("넘칠 때"), "가운데만 스크롤")], "120px minmax(0, 1fr)"), 32, "align-items: flex-start")))
def blocks():
    ro = lambda n, x, r: (b(n), box(x, "padding: 8px 0"), sub(r, "font-size: 14px; line-height: 22px"))
    ins = row(f'<span style="flex: 1 1 0; height: 2px; border-radius: 1px; background: var(--accent)"></span><span style="font-size: 13px; color: var(--accent); font-weight: 600">여기에 추가</span><span style="flex: 1 1 0; height: 2px; border-radius: 1px; background: var(--accent)"></span>', 8)
    cb = lambda **k: box(composer(16, **k), "width: 475px; border-radius: 28px; box-shadow: 0 0 0 1px var(--line); padding-top: 4px")
    return doc("원고 블록과 입력 막대", "얼굴, 색, 굵기로 구분하는 세 블록", sec("블록", table(("종류", "보기", "규격"), [ro("대사", say("하늬", "이건… 제 발자국이 아니에요."), "얼굴 36 + 틈 12 · 이름 13, 본문 17 / 28"), ro("지침", note("하늬, 발자국을 따라 무릎을 꿇는다."), "왼쪽 48 · 15 / 24, 보조 글자색"), ro("장면", scene("선실 복도. 젖은 발자국이 끊겨 있다.", True), "왼쪽 끝부터 · 17 / 28, 굵기 600 · 위로 20 더")], "92px minmax(0, 1fr) 360px"), "블록 사이 16"),
      sec("블록의 상태", table(("상태", "보기", "언제"), [ro("고름", say("하늬", "이건… 제 발자국이 아니에요.", True), "메뉴가 뜬 동안, 편집 중"), ro("추가할 자리", ins, "「아래에 추가」 선택 후"), ro("링크", para(f'{lk("유리등")}이 꺼지면 길을 잃는다.'), "누르면 사이드 보기 · 페이지가 없으면 점선 밑줄"), ro("같은 화자 연속", say("무진", "알아.") + para("그래서 문을 잠갔어.", "padding-left: 48px; margin-top: 4px"), "둘째 대사부터 얼굴과 이름 생략, 사이 4")], "120px minmax(0, 1fr) 320px")),
      sec("입력 막대", cells([("대사 · 지금 화자와 직전 화자", cb()), ("지침 · 왼쪽은 페이지 링크", cb(mode="지침")), ("장면 · 입력란만", cb(mode="장면")), ("편집 중 · 보내기가 완료로", cb(edit=True, val="이건… 제 발자국이 아니에요."))], 0)),
      sec("동작", table(("하는 일", "방법"), [(b("화자 전환"), "옆 얼굴 = 서로 전환 · 지금 화자 = 전체 목록"), (b("보내기"), "버튼 또는 Ctrl + Enter · 화자 유지"), (b("모드 전환"), "쓰던 글 유지"), (b("빈 입력"), "보내기 버튼 꺼짐"), (b("앱을 나갔다 올 때"), "쓰던 글, 화자, 모드 유지")], "200px minmax(0, 1fr)")))
def wikiblocks():
    ro = lambda n, x, r: (b(n), box(x, "padding: 8px 0"), sub(r, "font-size: 14px; line-height: 22px"))
    img = '<div style="height: 120px; border-radius: 24px; background: var(--fill); display: flex; align-items: center; justify-content: center">' + I("image", 28, "sub") + "</div>" + sub("여름별의 갑판")
    call = lambda i, t, x: row(I(i, 20, "sub", "margin-top: 4px; ") + col(b(t) + para(x, "font-size: 15px; line-height: 24px"), 2, "flex: 1 1 0"), 12, "align-items: flex-start; background: var(--fill); border-radius: 24px; padding: 16px 20px")
    return doc("위키 페이지", "고정 순서: 제목, 속성, 본문 블록, 관계, 백링크", sec("본문 블록", table(("종류", "보기", "규격"), [ro("텍스트", para(INTRO), "17 / 28"), ro("제목 1", f'<p style="margin: 0; font-size: 22px; line-height: 29px; font-weight: 700">여름별의 막내</p>', "22 / 29, 굵기 700 · 위로 24"), ro("제목 2", f'<p style="margin: 0; font-size: 17px; line-height: 28px; font-weight: 700">첫 항해</p>', "17 / 28, 굵기 700 · 위로 16"), ro("인용", row('<span style="width: 3px; align-self: stretch; border-radius: 2px; background: var(--on); flex: none"></span>' + col(para("등불을 낮춰. 안개가 듣는다.") + sub("무진"), 2), 14), "둥근 세로줄 3 · 출처는 선택"), ro("콜아웃", call("call", "메모", "등대선의 이름은 계절에서 딴다."), "면 + 아이콘 · 메모, 주의, 미정"), ro("이미지", img, "둥글기 24, 설명은 선택"), ro("관계도", '<div style="position: relative; height: 96px; border-radius: 24px; background: var(--side); overflow: hidden">' + nodes(420, 96, {"무진": (96, 48, "선장", ""), "하늬": (330, 48, "견습 항해사", "")}, [("무진", "하늬", "스승")], "") + "</div>", "이 페이지 둘레만 · 누르면 관계도"), ro("색상", row('<span style="width: 40px; height: 40px; border-radius: 20px; background: #C9A25A; flex: none"></span>' + col(b("등불색") + sub("유리등이 켜졌을 때"), 0), 12), "색 하나에 블록 하나 · 누르면 색 값"), ro("각주", para(f'첫 등대선은 312년에 떴다.<sup style="font-size: 13px; line-height: 0; color: var(--link)">1</sup>'), "누르면 아래 시트에 내용")], "92px minmax(0, 1fr) 320px")),
      sec("속성", table(("종류", "보기", "규격"), [ro("글", prop("역할", "견습 항해사"), "이름 폭 72, 줄 40"), ro("페이지 링크", prop("소속", lk("등불조합")), "누르면 사이드 보기"), ro("때", prop("때", "318년경"), "연도와 ~경 · 타임라인 순서 기준"), ro("비어 있음", prop("고향", '<span style="color: var(--sub)">비어 있음</span>'), "누르면 바로 입력")], "120px minmax(0, 1fr) 320px")),
      sec("페이지의 상태", table(("상태", "규칙"), [(b("편집"), "누른 자리에 커서 · 별도 편집 모드 없음"), (b("페이지 잠금"), "추가 버튼 숨김, 링크만 사용 가능"), (b("새 페이지"), "빈 속성 둘 + 안내 한 줄"), (b("되돌리기"), "이 페이지에서 한 일을 차례로")], "200px minmax(0, 1fr)")))
def graphspec():
    def nd(n, d, bd="1px solid var(--edge)", extra="", lead=None): return row((lead or face(n, 32)) + col(b(n) + sub(d, "white-space: nowrap"), 0), 10, f"width: 152px; height: 58px; box-sizing: border-box; border: {bd}; border-radius: 29px; background: var(--bg); padding: 0 12px; {extra}")
    ln = lambda t, d="", a="": row(f'<svg aria-hidden="true" width="200" height="24" viewBox="0 0 200 24" fill="none" stroke="currentColor" stroke-width="1.5" style="color: var(--{"accent" if a else "edge"})"><path d="M2 12H198" {d}/></svg>', 0)
    return doc("관계도", "카드, 선, 관계 이름", sec("카드", cells([("기본", nd("하늬", "견습 항해사")), ("고름 · 테두리 2, 보라", nd("하늬", "견습 항해사", "2px solid var(--accent)")), ("인물이 아닌 페이지", nd("북항", "장소", lead=I("pin", 20, "sub"))), ("끄는 중 · 그림자", nd("무진", "선장", extra="box-shadow: 0 4px 24px #0000002e")), ("없는 페이지", nd("??", "삭제된 페이지", "1px dashed var(--edge)", lead=I("x", 20, "sub")))], 176), "152 × 58 · 긴 이름은 말줄임"),
      sec("선", cells([("기본 · 굵기 1.5", ln("")), ("고름 · 보라", ln("", "", "a")), ("잇는 중 · 점선", ln("", 'stroke-dasharray="4 6"', "a"))], 200), "카드 가장자리에서 가장자리까지 · 이름은 선 가운데, 글자 13"),
      sec("움직이기", table(("하는 일", "방법"), [(b("보기"), "한 손가락 이동, 두 손가락 확대 · 25–200%"), (b("고르기"), "한 번 누름 · 열기, 연결, 더 보기 표시"), (b("옮기기"), "누른 채 끌기 · 미리 고를 필요 없음"), (b("연결"), "연결 → 다른 카드 · 이름은 나중에도 가능"), (b("맞추기"), "모든 카드가 보이는 크기로"), (b("다시 열 때"), "보던 자리와 확대 유지")], "160px minmax(0, 1fr)")))
