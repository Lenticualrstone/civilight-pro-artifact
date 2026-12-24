"""원고 쓰는 방식 세 갈래. 가(입력 막대)는 screens.py의 본안, 여기에는 나(대본)와 다(대화)만 둔다."""
from lib import *; from screens import *; import spec as d
TXT = [("s", "", "선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다."), ("d", "무진", "대답했니?"), ("d", "하늬", "아니요. 그런데 목소리가 제 이름을 알고 있었어요."), ("d", "무진", f'그러니까 더더욱 대답하지 마. {lk("유리등")}이 꺼지면 우리도 길을 잃는다.'),
       ("n", "", "하늬, 발자국을 따라 무릎을 꿇는다."), ("d", "하늬", "이건… 제 발자국이 아니에요."), ("d", "무진", "알아. 그래서 문을 잠갔어.")]
# 나 — 대본: 이름 열 + 글. 종이에 바로 쓰고 입력 막대가 없다
def script(a=0, nw=64):
    ser = f"font-family: {SERIF}; "
    def ln(k, n, t):
        if k == "s": return para(t, ser + "font-weight: 600")
        if k == "n": return para(t, ser + f"font-size: 15px; line-height: 26px; color: var(--sub); padding-left: {nw}px")
        return row(btn(n, f"width: {nw}px; flex: none; height: 48px; margin: -10px 0; font-size: 15px; line-height: 28px; font-weight: 600", f"화자 전환: {n}") + para(t, ser + "flex: 1 1 0; min-width: 0"), 0, "align-items: flex-start")
    cur = row(btn("하늬", f"width: {nw}px; flex: none; height: 48px; margin: -10px 0; font-size: 15px; line-height: 28px; font-weight: 600; color: var(--accent)", "화자 전환: 하늬") + '<span aria-hidden="true" style="width: 2px; height: 22px; background: var(--accent); margin-right: 6px; flex: none"></span>' + f'<span style="color: var(--sub); font-size: 17px; line-height: 28px; {ser}">대사</span>', 0)
    return col("".join(ln(*x) for x in TXT[a:]) + cur, 20)
def tools(pad): return f'<footer style="flex: none; padding: 4px {pad}px 12px">' + row(d.modeline() + '<span style="flex: 1 1 0"></span>' + icon("clip", "페이지 링크") + icon("undo", "되돌리기") + icon("swap", "화자 전환"), 0) + "</footer>"
def o_script(): return side("c1") + main(bar(crumb("원고", "1장"), saved("1,284자 · 저장됨") + icon("panel", "사이드 보기", href="open/WritePeek") + icon("more", "더 보기")) + body(h1("첫 번째 등") + script(), 48, 16) + tools(36))
def c_script(): return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Chapters") + body(script(0, 56), 24, 0) + tools(12))
# 다 — 대화: 말풍선. 화자마다 자리가 갈린다
def talk(a=0, mw=400):
    def ln(k, n, t):
        if k == "s": return para(t, "font-size: 15px; line-height: 24px; font-weight: 600; text-align: center; padding: 4px 24px")
        if k == "n": return para(t, "font-size: 15px; line-height: 24px; color: var(--sub); text-align: center; padding: 0 24px")
        me = n == "하늬"
        bub = col(sub(n, "font-weight: 600; padding: 0 14px" + ("; text-align: right" if me else "")) + para(t, f"background: var(--{'p1' if me else 'fill'}); border-radius: 24px; padding: 10px 18px"), 2, f"max-width: {mw}px; {'align-items: flex-end' if me else 'align-items: flex-start'}")
        return row(bub + face(n, 36) if me else face(n, 36) + bub, 8, f"align-items: flex-end; justify-content: {'flex-end' if me else 'flex-start'}")
    return col("".join(ln(*x) for x in TXT[a:]), 12)
def o_talk(): return side("c1") + main(bar(crumb("원고", "1장"), saved("1,284자 · 저장됨") + icon("panel", "사이드 보기", href="open/WritePeek") + icon("more", "더 보기")) + body(talk(1, 380), 48, 0, "justify-content: flex-end; padding-bottom: 16px") + composer(36))
def c_talk(): return main(cbar("1장 · 첫 번째 등", saved() + icon("more", "더 보기"), "cover/Chapters") + body(talk(2, 300), 16, 0, "justify-content: flex-end; padding-bottom: 16px") + composer(12))
def compare():
    b = d.b
    return d.doc("쓰는 방식 비교", "같은 장면을 세 방식으로 놓았습니다. 하나만 고르며, 앱에 셋을 다 넣지 않습니다.", d.sec("차이", d.table(("", "가 · 입력 막대", "나 · 대본", "다 · 대화"), [
        (b("쓰는 자리"), "아래 입력란", "글 사이에 바로", "아래 입력란"), (b("화자"), "얼굴과 이름", "왼쪽 이름 열", "얼굴과 좌우 자리"), (b("글꼴"), "프리텐다드", "본명조", "프리텐다드"),
        (b("한 화면의 양"), "보통", "가장 많음", "가장 적음"), (b("잘 맞는 때"), "휴대폰으로 대사를 빠르게 이어 쓸 때", "긴 글을 키보드로 고치며 쓸 때", "두 사람의 짧은 대화"), (b("약한 점"), "중간을 고치려면 블록을 눌러야 함", "작은 화면에서 화자를 바꾸는 손이 늘어남", "세 사람부터 좌우가 헷갈리고 지침이 묻힘"),
        (b("지금 앱과의 거리"), "가까움. 입력 막대가 이미 있음", "멂. 편집기를 새로 만들어야 함", "중간. 블록 그리기만 바뀜")], "160px repeat(3, minmax(0, 1fr))")),
        d.sec("추천", para("가 방식입니다. 쓰는 동작이 지금과 같아 다시 익힐 것이 없고, 접은 화면에서도 화자를 한 번에 바꿀 수 있습니다. 나머지 화면은 모두 가 방식으로 그렸습니다.", "max-width: 760px")))
