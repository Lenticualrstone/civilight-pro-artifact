"""만든 HTML의 정적 검사. build.py와 anim/try.py가 함께 쓴다."""
import re
from html.parser import HTMLParser
class N(HTMLParser):
    d = 0
    def handle_starttag(s, t, a):
        assert not any(k.endswith(";") or k.endswith(":") for k, _ in a), (s.f, t, a)
        if t in ("a", "button"): assert not s.d, (s.f, a); s.d += 1
    def handle_endtag(s, t):
        if t in ("a", "button"): s.d -= 1
def html(OUT):
    """버튼 안의 버튼 · 따옴표 빠진 속성. 검사에서 빠지는 자리(data-free)는 그림뿐이어야 한다."""
    for f in OUT.rglob("*.dc.html"): p = N(); p.f = f.name; p.feed(f.read_text())
    for f in [*(OUT / "glow").rglob("*.dc.html"), *(OUT / "anim").rglob("*.dc.html")]:
        for m in re.findall(r'<div data-free.*?</div>', f.read_text(), re.S): assert not re.search(r"<(button|a|input|p|span)\b", m) and not re.sub(r"<[^>]+>", "", m).strip(), f.name
# 간격 단계: 4의 배수와 2만. 나머지는 이유가 있는 값만 받는다.
WHY = {"padding 14": "대본의 모드 이름(28)을 56 칸에", "padding 10": "모드 이름(28)의 누르는 자리를 48로", "margin 6": "누르는 자리 48 안의 얼굴 36을 본문의 얼굴 줄에 맞춤", "margin 14": "아이콘 버튼(48)의 아이콘(20)을 칸 끝에 맞춤", "margin 10": "줄 높이 28에 누르는 자리 48", "padding 3": "스위치 손잡이", "border-radius 13": "스위치", "border-radius 1": "2짜리 선", "margin-left 1": "글자 커서"}
def space(OUT):
    bad = set()
    for f in OUT.rglob("*.dc.html"):
        for p, v in re.findall(r"(?<![\w-])(padding(?:-\w+)?|gap|column-gap|row-gap|margin(?:-\w+)?|border-radius): ([^;\"{]+)", f.read_text().split("</helmet>")[1].split("</x-dc>")[0]):
            for n in re.findall(r"-?[\d.]+(?=px)", v):
                x = abs(float(n)); (x % 4 == 0 or x == 2 or re.sub(r"-\w+ ", " ", f"{p} {x:g}") in WHY or f"{p} {x:g}" in WHY) or bad.add(f"{p} {v}  {f.stem}")
    assert not bad, "단계 밖 간격\n" + "\n".join(sorted(bad))
