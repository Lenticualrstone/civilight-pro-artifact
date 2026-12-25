"""원고의 이어지는 동작과 13 파일: 화자 바꾸기 · 옮기기 · 장 넘기기 · 긴 입력 · 가져오기 · 못 읽은 것."""
from lib import *; from screens import *; import extra as x, spec as d
class _Late:   # home은 sep · glow를 부르고 sep은 이 파일을 부른다. 서로 맞물리지 않게 쓸 때 불러온다
    def __getattr__(self, n): import home; return getattr(home, n)
hm = _Late()
END = "justify-content: flex-end; padding-bottom: 16px"
def top(right=None): return cbar("1장 · 첫 번째 등", right or (saved() + icon("more", "더 보기")), "cover/Overview")
CUR = lambda: say("하늬", "이건… 제 발자국이 아니에요.", True)
def panel(rows, w=240): return f'<div role="menu" style="position: absolute; width: {w}px; background: var(--menu); border-radius: 24px; padding: 8px 0; box-shadow: 0 4px 24px #0000002e">{rows}</div>'
def mrow(lead, t, on=False, h=48): return btn(lead + f'<span style="flex: 1 1 0">{t}</span>' + (I("check", 20) if on else ""), f"display: flex; align-items: center; gap: 12px; min-height: {h}px; padding: 0 20px; width: 100%; box-sizing: border-box; font-size: 15px")
# ── 원고
def c_revoice():
    m = panel("".join(mrow(face(n, 32), n, n == "하늬", 56) for n in ("하늬", "무진", "라온")) + mrow('<span style="width: 32px; height: 32px; border-radius: 50%; background: var(--fill); display: flex; align-items: center; justify-content: center; flex: none">' + I("user", 20, "sub") + "</span>", "다른 인물", h=56))
    return main(top() + body(col(lines(2, 5) + over(CUR(), m, 0) + lines(6), 16), 24, st=END) + composer(24))
def c_revoicemore(): return main(top() + body(col(lines(3, 4) + say("하늬", "이건… 제 발자국이 아니에요.") + over(more_say("제 발은 이것보다 작아요.", True), blockmenu(True), off=24) + lines(6), 16), 24, st=END, go="up") + composer(24))
KIM = {"무진": "김무진", "하늬": "김하늬"}
def c_sameinitial():
    w = lambda n, t: say(n, t, full=KIM[n])
    return main(top() + body(col(w("하늬", "등을 켜 둘까요?") + w("무진", "아니. 어두운 편이 낫다.") + note("김하늬, 등을 내려놓는다.") + w("하늬", "그럼 제가 앞을 볼게요.") + w("무진", "조용히.") + say("라온", "둘 다 들려요."), 16), 24, st=END) + composer(24, people=("하늬", "무진"), full=KIM).replace(face("무진", 36, t="무진") + "</button></div>", face("무진", 36, t="무진") + "</button>" + btn(face("라온", 36), "width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; flex: none", "화자를 라온으로 전환") + "</div>"))
def c_insertaway(): return main(top() + body(col(lines(2), 16), 24, st=END) + composer(24, mode="지침") + floating("추가할 자리", "toup", "left: 24px; bottom: 128px; ", "추가할 자리 해제"))
def c_editdrop(): return c_write() + toast("고친 글 버림", "되돌리기", "position: absolute; left: 24px; right: 24px; bottom: 128px; ")
def c_newdochome(): return c_new(hm.c_main(), "유리등 항로")
def c_trashmenu(): return x.c_trash(True)
def c_drag():
    ghost = box(say("하늬", "이건… 제 발자국이 아니에요."), "position: absolute; left: 20px; right: 4px; top: 388px; z-index: 1; background: var(--menu); border-radius: 16px; padding: 8px 12px; box-shadow: 0 4px 24px #0000002e", extra=" data-free")
    return main(top() + body(col(lines(2, 3) + line("여기로") + lines(3, 5) + box(say("하늬", "이건… 제 발자국이 아니에요."), "opacity: .38") + lines(6), 16), 24, st=END) + composer(24)) + ghost
def c_movebar():
    bar_ = f'<footer style="flex: none; height: 116px; box-sizing: border-box; padding: 0 24px; display: flex; align-items: center; justify-content: space-between">' + row(icon("up", "위로", st="background: var(--fill)") + icon("down", "아래로", st="background: var(--fill)"), 8) + row(second("취소") + primary("여기로 옮기기"), 8) + "</footer>"
    return main(top() + body(col(lines(2, 3) + line("여기로") + lines(3, 5) + CUR() + lines(6), 16), 24, st=END) + bar_)
def c_many(): return main(top() + body(col(lines(2, 5) + say("라온", "발자국 주인을 알아.") + lines(6), 16), 24, st=END) + composer(24, people=("하늬", "무진", "라온", "미르"), more=2))
LONGT = "아니요, 들었어요. 분명히 제 이름이었어요. 그런데 목소리가 물속에서 올라오는 것 같았고, 두 번째로 부를 때는 선장님 목소리였어요."
def c_long(): return main(top(saved("저장 중") + icon("more", "더 보기")) + body(col(lines(3), 16), 24, st=END, go="up") + composer(24, val=LONGT, area=3))
def c_chapmenu():
    m = panel("".join(mrow(I("pen", 20, "sub"), f"{a}", i == 0) for i, (a, b, c) in enumerate(CHAP)) + mrow(I("plus", 20, "sub"), "새 장"), 280)
    return main(top().replace('aria-label="장 목록"', 'aria-label="장 목록" aria-expanded="true" data-anchor') + body(col(lines(2), 16), 24, st=END) + composer(24)) + m.replace("position: absolute;", "position: absolute; left: 56px; top: 64px;", 1)
def c_order():
    r = lambda a, b, st="": row(col(f'<span style="font-size: 15px; line-height: 22px; font-weight: 500">{a}</span>' + sub(b), 0, "flex: 1 1 0; min-width: 0") + btn(I("drag", 20, "sub"), "width: 48px; height: 48px; margin-right: -14px; display: flex; align-items: center; justify-content: center; flex: none", f"{a} 옮기기"), 12, "min-height: 64px; " + st)
    C = [(a, b) for a, b, _ in CHAP]
    ghost = box(r(*C[2]), "position: absolute; left: 20px; right: 4px; top: 212px; z-index: 1; background: var(--menu); border-radius: 16px; padding: 0 16px; box-shadow: 0 4px 24px #0000002e", extra=" data-free")
    return main(cbar("", quiet("완료", st="font-weight: 600; color: var(--on)"), "cover/Chapters") + body(h1("순서 변경") + col(r(*C[0]) + line("여기로", 0) + r(*C[1]) + r(*C[2], "opacity: .38")), 24, 12)) + ghost
# ── 파일
def ask(t, desc, *acts): return '<div style="position: absolute; inset: 0; background: #00000066"></div>' + f'<section role="dialog" aria-label="{t}" style="position: absolute; left: 32px; right: 32px; top: 252px; box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px; display: flex; flex-direction: column; gap: 16px">' + h1(t, 22) + para(desc, "font-size: 15px; line-height: 24px; color: var(--sub)") + row("".join(acts), 8, "margin-top: 8px") + "</section>"
INFO = lambda: col(prop("프로젝트", "유리등 항로") + prop("내용", "원고 3장 · 페이지 14 · 이미지 6") + prop("마지막 편집", "12월 20일"))
W100 = "width: 100%; box-sizing: border-box"
def c_import(): return x.sheet("파일 가져오기", INFO() + primary("가져오기", st=W100), hm.c_main())
def c_same(): return x.sheet("이미 있는 프로젝트", para("같은 프로젝트가 기기에 있음 · 기기 쪽이 더 최근", "font-size: 15px; line-height: 24px; color: var(--sub)") + col(prop("기기", "오늘 · 원고 3장 · 페이지 14") + prop("파일", "12월 20일 · 원고 2장 · 페이지 11")) + col(primary("사본으로 추가", st=W100) + second("취소", st=W100), 8), hm.c_main())
def c_badfile(): return hm.c_main() + ask("가져올 수 없는 파일", "파일이 중간에서 끊김 · 기기의 프로젝트는 그대로", second("닫기", st="flex: 1 1 0"), primary("다른 파일 선택", st="flex: 1 1 0"))
def c_damaged():
    P = [(hm.cover(a, c), a, d, sub(b), "") for a, b, c, d in hm.PROJ[:5]]; P[1] = (f'<span style="width: 36px; height: 36px; border-radius: 12px; background: var(--fill); display: flex; align-items: center; justify-content: center; flex: none">{I("alert", 20, "danger")}</span>', "겨울 우편국", "열 수 없음 · 파일은 그대로 보관", "", "bad")
    return main(cbar("모든 프로젝트", icon("search", "검색", href="cover/Search") + icon("plus", "새 프로젝트") + icon("more", "더 보기"), "cover/Home") + body(col("".join(item(l, a, b, r, "cover/DamagedOpen" if k else "cover/Overview", 64, last=n == 4) for n, (l, a, b, r, k) in enumerate(P))), 24, 8))
def c_damagedopen(): return x.sheet("「겨울 우편국」 열 수 없음", para("프로젝트 정보 파일이 손상됨 · 원고와 페이지는 남아 있음", "font-size: 15px; line-height: 24px; color: var(--sub)") + col(primary("읽히는 부분만 사본으로 열기", st=W100) + second("원본 파일 내보내기", st=W100), 8), c_damaged())
def c_unread(): return main(cbar("", icon("search", "검색", href="cover/Search") + icon("staron", "즐겨찾기 끄기", c="gold") + icon("more", "더 보기"), menu=True) + banner("alert", "읽지 못한 부분 3곳 · 원본 보관됨", "보기") + body(h1("유리등 항로") + primary("1장 이어 쓰기", href="cover/Write") + col(h2("원고", icon("plus", "새 장", 20, "sub")) + "".join(item("", a, "", c or "비어 있음", None, 48) for a, b, c in CHAP)) + col(h2("위키", icon("plus", "새 페이지", 20, "sub", "cover/NewDoc")) + "".join(item(I(i, 20, "sub"), a, "", n, None, 48) for i, a, _, n in CATS[:3])), 24, 16))
def c_unreadlist(): return main(cbar("", icon("more", "더 보기"), "cover/Unread") + body(col(h1("읽지 못한 부분") + para("새로 저장해도 원본은 지워지지 않음", "font-size: 15px; line-height: 24px; color: var(--sub)"), 8) + col(item(I("pen", 20, "sub"), "2장 · 젖은 발자국", "대사 1개 · 14번째 자리", h=64) + item(face("하늬", 32), "하늬", "블록 2개 · 소개 아래", h=64)) + second("원본 파일 내보내기", "file", "align-self: flex-start"), 24, 20))
def c_exportfail(): return c_over() + toast("내보내기 실패 · 저장 위치에 쓸 수 없음", "다른 위치", "position: absolute; left: 24px; right: 24px; bottom: 24px; ")
def o_import():
    return hm.ground(hm.o_main()) + '<div style="position: absolute; inset: 0; background: #00000066"></div><section role="dialog" aria-label="파일 가져오기" style="position: absolute; left: 196px; top: 208px; width: 540px; box-sizing: border-box; background: var(--sheet); border-radius: 28px; padding: 24px">' + col(row(h1("파일 가져오기", 22) + box(icon("x", "닫기"), "margin: 0 -14px 0 auto"), 0) + INFO() + primary("가져오기", st="align-self: flex-end"), 16) + "</section>"
def spec():
    b = d.b
    return d.doc("파일과 저장", "쓴 글은 어떤 경우에도 화면이나 파일에 남음", d.sec("쓰는 동안", d.table(("상황", "보이는 것", "남는 것"), [(b("입력 중"), "변화 없음", "쓰던 글, 화자, 모드를 바로 기기에 저장"), (b("접고 펼 때"), "글과 커서 그대로", "같은 화면을 옮겨 그림 · 다시 만들지 않음"), (b("앱이 꺼졌다 켜질 때"), "마지막 페이지의 마지막 자리", "입력란의 글, 편집 중이던 블록"), (b("편집 중 뒤로 · 다른 블록"), "고친 글로 저장", "되돌리기로 이전 글"), (b("저장 실패"), "띠 · 「저장 안 됨」", "성공할 때까지 표시 유지 · 다른 저장이 덮지 않음"), (b("웹에서 편집 중"), "읽기 전용 띠", "공유받은 글과 새 메모는 기기에 따로 보관")], "220px 1fr 1fr")),
      d.sec("여는 동안", d.table(("상황", "보이는 것", "하는 일"), [(b("일부를 못 읽음"), "홈 위의 띠 · 못 읽은 자리 목록", "원본을 먼저 따로 보관한 뒤 저장"), (b("정보 파일 손상"), "목록에 그대로 · 「열 수 없음」", "읽히는 부분만 사본으로 · 원본 내보내기"), (b("새 버전의 파일"), "읽기 전용 띠", "저장하지 않음 · 이름과 보관도 바꾸지 않음"), (b("설정 파일 손상"), "숨긴 프로젝트는 계속 잠김", "모르면 잠근 쪽으로")], "220px 1fr 1fr")),
      d.sec("가져오기 · 내보내기", d.table(("상황", "보이는 것", "하는 일"), [(b("파일을 열 때"), "이름, 개수, 마지막 편집 · 한 번 확인", "끝까지 읽어 온전한지 본 뒤 추가"), (b("같은 프로젝트가 있음"), "두 쪽의 날짜와 개수", "사본으로 추가 · 덮어쓰기 없음"), (b("끊긴 파일"), "이유 한 줄", "추가하지 않음"), (b("내보낸 뒤"), "알림", "실패하면 다른 위치 선택")], "220px 1fr 1fr")))
