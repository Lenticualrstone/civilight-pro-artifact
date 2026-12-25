"""18 확인 창: 삭제 · 복원 · 숨기기 · 숨김 해제는 모두 한 번 더 묻는다. 창은 screens.dialog 하나, 색만 둘."""
from lib import *; from screens import *; import extra as x, spec as d, net as nt, more as mr, home as hm, flow as fl
CUT = "이건… 제 발자국이 아니에요."
KEEP = "휴지통에 30일 보관"
P = "유리등 항로"
W = "「1장 · 첫 번째 등」"
# (하는 일, 제목, 설명, 버튼, 뒤) — 규격 표와 화면이 같은 글을 쓴다
DEL = [("원고 블록", f"대사 「{CUT}」 삭제", KEEP, "삭제", "알림 · 되돌리기"),
       ("장", f"{W} 삭제", f"블록 24개 함께 · {KEEP}", "삭제", "알림 · 되돌리기"),
       ("페이지 · 사건 · 메모", "「하늬」 삭제", KEEP, "삭제", "목록으로 · 알림 · 되돌리기"),
       ("프로젝트", f"「{P}」 삭제", f"원고 3장 · 페이지 14 · 이미지 6 · {KEEP}", "삭제", "홈으로 · 알림 · 되돌리기"),
       ("관계도의 선", "무진 · 하늬 연결 끊기", "관계 「스승」도 함께 삭제 · 두 페이지는 그대로", "연결 끊기", "알림 · 되돌리기"),
       ("속성 · 각주 · 위키 블록", "속성 「소속」 삭제", "값 「등불조합」도 함께 · 이 페이지에서만", "삭제", "알림 · 되돌리기"),
       ("본문에 없는 각주", "각주 삭제", "본문에 없는 각주 · 이 페이지에서만", "삭제", "알림 · 되돌리기"),
       ("페이지 종류", "종류 「용어」 삭제", "페이지 3개는 「종류 없음」으로 이동", "삭제", "알림 · 되돌리기"),
       ("영구 삭제", "「겨울섬의 선장」 영구 삭제", "복원 불가", "영구 삭제", "되돌리기 없음"),
       ("휴지통 비우기", "휴지통 비우기", "2개 영구 삭제 · 복원 불가", "비우기", "되돌리기 없음")]
BACK = [("페이지", "「겨울섬의 선장」 복원", "위키 › 인물의 원래 자리로", "복원", "알림 · 열기"),
        ("원고 블록", "대사 「거기 누구야」 복원", f"{W}의 원래 자리로", "복원", "알림 · 열기"),
        ("속한 장도 휴지통에 있을 때", "대사 「거기 누구야」 복원", f"속한 장 {W}도 휴지통에 있음 · 함께 복원", "함께 복원", "알림 · 열기"),
        ("원래 자리가 없을 때", "대사 「거기 누구야」 복원", f"원래 자리 없음 · {W}의 맨 끝으로", "복원", "알림 · 열기"),
        ("보관함에서", "「겨울 우편국」 복원", "모든 프로젝트 목록으로", "복원", "알림 · 열기")]
HID = [("숨기기", f"「{P}」 숨기기", "홈 · 목록 · 검색에서 사라짐 · 지문이나 기기 잠금으로 열기", "숨기기", "줄이 「숨김 해제」로 바뀜"),
       ("숨김 해제", "「이름 없는 도시」 숨김 해제", "홈 · 목록 · 검색에 다시 보임 · 잠금 없이 열림", "숨김 해제", "그 줄만 목록에서 빠짐"),
       ("기기 잠금이 없을 때", "기기 잠금 필요", "숨긴 프로젝트는 지문이나 기기 잠금으로 열림 · 이 기기에는 아직 없음", "설정 열기", "안드로이드 설정으로")]
def of(rows, name): return next(r for r in rows if r[0] == name)[1:4]
def c_block(): return asked(c_write(), *of(DEL, "원고 블록"), back="cover/Write", go="cover/Delete")
def c_chapter(): return asked(x.c_chapters(), *of(DEL, "장"))
def c_page(): return asked(c_wiki(), *of(DEL, "페이지 · 사건 · 메모"), back="cover/Wiki")
def c_projdel(): return asked(c_project(), *of(DEL, "프로젝트"), back="cover/Project")
def c_edge(): return asked(main(mr.gbar() + mr.PLATE + nodes(475, 751, mr.PTS, EDGES, None, ("무진", "하늬")) + mr.ADD()), *of(DEL, "관계도의 선"), back="cover/Nodes")
def c_prop(): return asked(c_wiki(), *of(DEL, "속성 · 각주 · 위키 블록"), back="cover/Wiki")
def c_empty_(): return asked(x.c_trash(), *of(DEL, "휴지통 비우기"), back="cover/Trash")
def c_back(): return asked(x.c_trash(), *of(BACK, "페이지"), True, back="cover/Trash")
def c_backup(): return asked(x.c_trash(), *of(BACK, "속한 장도 휴지통에 있을 때"), True, back="cover/Trash")
def c_hide(): return asked(c_project(), *of(HID, "숨기기"), True, back="cover/Project")
def c_nolock(): return asked(c_project(), *of(HID, "기기 잠금이 없을 때"), True, back="cover/Project")
SEALED = [("이름 없는 도시", "11월 30일", "p3", "페이지 2"), ("모래 위의 등대", "10월 3일", "p3", "페이지 6")]
def hrow(n, when, c, desc, cl=""):
    """누르면 열림, 오른쪽 버튼은 숨김 해제."""
    return row(col(btn(hm.cover(n, c) + col(f'<span class="nx" style="font-size: 15px; line-height: 22px; font-weight: 500; align-self: flex-start">{n}</span>' + sub(desc), 0, "flex: 1 1 0; min-width: 0"), "width: calc(100% + 12px); min-height: 64px; margin-left: -12px; padding: 0 12px; border-radius: 16px; box-sizing: border-box; display: flex; align-items: center; gap: 12px"), 0, "flex: 1 1 0; min-width: 0") + quiet("숨김 해제", st="font-weight: 600; color: var(--on)", href="cover/AskShow", edge="right", label=f"{n} 숨김 해제"), 0, "min-height: 64px")
def c_hiddenlist(): return main(cbar("숨긴 프로젝트", "", "cover/Home") + body(para("5분 뒤 다시 잠김", "font-size: 15px; line-height: 24px; color: var(--sub)") + col("".join(hrow(*p) for p in SEALED)), 24, 12))
def c_show(): return asked(c_hiddenlist(), *of(HID, "숨김 해제"), True, back="cover/HiddenList")
def bins():
    r = lambda i, a, b_: row(I(i, 20, "sub") + col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{a}</span>' + sub(b_), 0, "flex: 1 1 0; min-width: 0") + quiet("복원", st="font-weight: 600; color: var(--on)", edge="right", label=f"{a} 복원"), 12, "min-height: 64px")
    return col(h2("휴지통", icon("more", "더 보기", 20, "sub"), "min-height: 48px") + sub("30일 뒤 영구 삭제") + col(r("user", "겨울섬의 선장", "인물 · 28일 남음") + r("pen", "대사 「거기 누구야」", "1장 · 12일 남음")), 8)
def o_trash(): return nt.rich("휴지통", bins())
def o_page(): return asked(o_wiki(), *of(DEL, "페이지 · 사건 · 메모"), w=400)
def o_back(): return asked(o_trash(), *of(BACK, "페이지"), True, w=400)
def spec():
    b = d.b; T = lambda rows: d.table(("하는 일", "제목", "설명", "버튼", "누른 뒤"), [(b(a), t, sub(s_, "font-size: 14px; line-height: 20px"), v, sub(z, "font-size: 14px; line-height: 20px")) for a, t, s_, v, z in rows], "168px minmax(0, 1.15fr) minmax(0, 1.25fr) 84px 176px")
    one = lambda t, *a, **k: col(b(t) + dialog(*a, "width: 344px; box-shadow: 0 4px 24px #0000002e; ", **k), 12)
    return d.doc("확인 창", "목록에서 사라지는 일도, 돌아오는 일도 한 번 더 확인 · 창은 하나, 색만 둘",
      d.sec("창 하나, 색 둘", row(one("삭제 · 빨강", *of(DEL, "페이지 · 사건 · 메모")) + one("복원 · 먹", *of(BACK, "페이지"), ink=True) + one("숨기기 · 먹", *of(HID, "숨김 해제"), ink=True), 20, "align-items: flex-start"), "빨강은 사라지는 일에만 · 되돌릴 수 있는지는 설명 글로"),
      d.sec("삭제", T(DEL)), d.sec("복원", T(BACK)), d.sec("숨기기와 숨김 해제", T(HID)),
      d.sec("글", d.table(("자리", "규칙"), [(b("제목"), "이름 + 하는 일 · 원고 블록은 글의 앞부분을 이름으로 · 길면 두 줄까지, 이후 말줄임"), (b("설명"), "결과만 한두 줄 · 며칠 보관, 어디로 돌아감, 어디서 안 보임"), (b("버튼"), "취소는 왼쪽, 실행은 오른쪽 · 실행의 글은 제목의 동작과 같음 · 「확인」 「예」 없음")], "168px minmax(0, 1fr)")),
      d.sec("모양", d.table(("항목", "값"), [(b("자리"), "화면 가운데 · 접은 화면은 좌우 32 띄움, 펼친 화면은 폭 400"), (b("여백"), "안쪽 24 · 제목과 설명 16 · 설명과 버튼 24 · 버튼 사이 8"), (b("움직임"), "휴지통과 설정에서는 누른 줄이 창으로 펼쳐지고, 취소하면 그 줄로 접힘 · 메뉴나 시트에서 열면 그것이 닫힌 뒤 가운데에서 나타남 · 떠 있는 것은 한 번에 하나")], "168px minmax(0, 1fr)")),
      d.sec("누르기", d.table(("상황", "규칙"), [(b("취소"), "취소 버튼 · 바깥 누르기 · 뒤로 가기 모두 같음 · 바뀌는 것 없음"), (b("연달아 누름"), "창이 뜬 뒤 0.3초 동안 실행을 받지 않음"), (b("읽어 주기 · 키보드"), "처음 초점은 취소 · 닫히면 누른 자리로, 그 줄이 사라졌으면 다음 줄로"), (b("숨긴 목록"), "들어갈 때 지문이나 기기 잠금 · 숨김 해제 창에서는 다시 묻지 않음"), (b("웹에서"), "컴퓨터에서 삭제 · 복원할 때도 같은 창")], "168px minmax(0, 1fr)")),
      d.sec("묻지 않는 둘", d.table(("하는 일", "까닭"), [(b("글자 지우기"), "입력란 안에서 쓰는 중 · 위 막대의 되돌리기로 복구"), (b("알림의 되돌리기"), "방금 확인한 일을 무르는 것")], "168px minmax(0, 1fr)"), "「다시 묻지 않기」 없음"))
def boards(SP, C, O):
    return [("규격", [SP("ask/Spec", "확인 창", spec)]),
      ("삭제", [("cover/AskBlock", "원고 블록", c_block), ("cover/AskChapter", "장", c_chapter), ("cover/AskPage", "페이지", c_page), ("cover/AskProject", "프로젝트", c_projdel), ("cover/AskEdge", "관계도의 선", c_edge), ("cover/AskProp", "속성", c_prop), ("cover/Forever", "영구 삭제", x.c_forever), ("cover/AskEmpty", "휴지통 비우기", c_empty_)]),
      ("복원", [("cover/AskBack", "페이지 복원", c_back), ("cover/AskBackUp", "속한 장도 휴지통에 있을 때", c_backup), ("dark/CoverAskBack", "페이지 복원 · 어둡게", c_back, 1)]),
      ("숨기기와 숨김 해제", [("cover/AskHide", "숨기기", c_hide), ("cover/AskNoLock", "기기 잠금이 없을 때", c_nolock), ("cover/HiddenList", "숨긴 프로젝트 · 연 뒤", c_hiddenlist), ("cover/AskShow", "숨김 해제", c_show), ("dark/CoverAskShow", "숨김 해제 · 어둡게", c_show, 1)]),
      ("펼친 화면", [("open/AskPage", "페이지 삭제", o_page), ("open/AskBack", "복원", o_back)])]
