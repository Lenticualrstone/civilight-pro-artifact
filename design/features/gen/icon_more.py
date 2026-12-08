"""앱 아이콘 · 설계 방법별 후보 (2026-12-08, 사용자: 「이미 있는 아이콘 설계 방법 자료를 찾아 여러 가지 더」).

방법과 출처는 artifact 저장소 research/icon-design-methods.md. 모두 108dp 캔버스 좌표, 안전 영역(지름 66dp 원) 안.
셀 채색: 평평한 면, 빛은 왼쪽 위 한 방향, 그늘은 또렷한 한 단. 그라디언트 · 광택 · 글로우 없음.
glyph(c): c = {bg, fg, mono?}. mono면 fg 한 색 + bg로 뚫는다(Android 13 테마 아이콘 시험).
"""
import math

NIGHT = "#16151F"
PAPER = "#fcfcfc"
PALE = "#F1EEFB"
INK = "#202020"
V_OUT, V_SHADE, BLUE, CORE = "#6A4FE0", "#4A35B5", "#3E7BF2", "#DCE9FF"
V_DEEP, V_LIGHT = "#4B3AA6", "#C4B8F4"
FACET = ("#C4B8F4", "#7B66E0", "#5B47C8", "#3B2C8C")
GOLD = "#B38C5F"

FLAME = "M54 24C60 36 75 46 75 62C75 75 65.5 83 54 83C42.5 83 33 75 33 62C33 52 39 45 43.5 39C44.5 45 46.5 49.5 50 51C49.5 41 50.5 32 54 24Z"
FLAME_SHADE = "M54 24C60 36 75 46 75 62C75 75 65.5 83 54 83C61 79 66 72 66 63C66 50 58 40 54 24Z"


def P(pts):
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + "Z"


def path(d, fill, extra=""):
    return f'<path d="{d}" style="fill: {fill}; {extra}"></path>'


def m(c, color, cut=False):
    """단색 시험이면 fg(또는 뚫는 자리는 bg), 아니면 원래 색."""
    if c.get("mono"):
        return c["bg"] if cut else c["fg"]
    return color


def pinwheel_poly(V, w):
    """볼록 다각형 V(시계 방향) 둘레에 날개(사다리꼴). 각 변을 다음 날개의 시작선까지 늘리고, 바깥 선은 변과 평행."""
    n = len(V)
    cx = sum(x for x, _ in V) / n
    cy = sum(y for _, y in V) / n
    sub = lambda p, q: (p[0] - q[0], p[1] - q[1])
    add = lambda p, q: (p[0] + q[0], p[1] + q[1])
    mul = lambda p, k: (p[0] * k, p[1] * k)
    def unit(p):
        l = math.hypot(*p)
        return (p[0] / l, p[1] / l)
    def inter(p, d, q, e):
        den = d[0] * e[1] - d[1] * e[0]
        t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den
        return add(p, mul(d, t))
    U = [unit(sub(V[(i + 1) % n], V[i])) for i in range(n)]
    N = []
    for i in range(n):
        nn = (U[i][1], -U[i][0])
        mid = mul(add(V[i], V[(i + 1) % n]), .5)
        if math.hypot(mid[0] + nn[0] - cx, mid[1] + nn[1] - cy) < math.hypot(mid[0] - cx, mid[1] - cy):
            nn = mul(nn, -1)
        N.append(nn)
    O = [add(V[i], mul(N[i], w)) for i in range(n)]
    Cs = [inter(O[i], U[i], V[i], U[i - 1]) for i in range(n)]
    Ce = [inter(O[i], U[i], O[(i + 1) % n], U[(i + 1) % n]) for i in range(n)]
    return [[V[i], Cs[(i + 1) % n], Ce[i], Cs[i]] for i in range(n)]


def seamed(pts, fill, seam):
    return f'<path d="{P(pts)}" style="fill: {fill}; stroke: {seam}; stroke-width: 1.6; stroke-linejoin: round"></path>'


# ── 1. 네거티브 스페이스: 불꽃 안의 펜촉 (쓰는 앱 + 빛)
def g_nib(c):
    f = m(c, V_OUT)
    out = path(FLAME, f)
    if not c.get("mono"):
        out += path(FLAME_SHADE, V_SHADE)
    cut = m(c, c["bg"], True) if c.get("mono") else c["bg"]
    out += path("M54 81L46 65C48.5 60.5 51 57.5 54 54.5C57 57.5 59.5 60.5 62 65Z", cut)
    out += f'<rect x="53.1" y="65" width="1.8" height="15" style="fill: {f}"></rect><circle cx="54" cy="64" r="2.4" style="fill: {f}"></circle>'
    return out


# ── 2. 단순화(축소): 두 색 불꽃 — 실루엣 하나 + 심지 구멍
def g_flame2(c):
    return path(FLAME, m(c, V_DEEP)) + path("M54.5 55C59 61 62 65 62 69.5A8 8 0 0 1 46 69.5C46 65 49.5 61 54.5 55Z", m(c, c["bg"], True))


# ── 3. 시안 A 규칙: 먹 바탕 + 옅은 바이올렛 한 색
def g_flame_ink(c):
    return path(FLAME, m(c, V_LIGHT)) + path("M54.5 55C59 61 62 65 62 69.5A8 8 0 0 1 46 69.5C46 65 49.5 61 54.5 55Z", m(c, c["bg"], True))


# ── 4. 글자 표식(모노그램): C 고리 끝에서 오르는 불꽃
def g_monogram(c):
    cx, cy, r, sw = 52, 60, 18, 10
    a0, a1 = math.radians(-50), math.radians(50)
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    ring = (f'<path d="M{x0:.2f} {y0:.2f}A{r} {r} 0 1 0 {x1:.2f} {y1:.2f}" style="fill: none; stroke: {m(c, V_DEEP)}; stroke-width: {sw}; stroke-linecap: butt"></path>')
    fx, fy = x0 + 1, y0 - 3  # 불꽃 밑동 = 고리 위 끝
    flame = path(f"M{fx:.2f} {fy - 24:.2f}C{fx + 4:.2f} {fy - 16:.2f} {fx + 9:.2f} {fy - 11:.2f} {fx + 9:.2f} {fy - 5:.2f}A9 9 0 0 1 {fx - 9:.2f} {fy - 5:.2f}"
                 f"C{fx - 9:.2f} {fy - 11:.2f} {fx - 3:.2f} {fy - 16:.2f} {fx:.2f} {fy - 24:.2f}Z", m(c, BLUE))
    core = path(f"M{fx:.2f} {fy - 12:.2f}C{fx + 2.5:.2f} {fy - 9:.2f} {fx + 4:.2f} {fy - 7:.2f} {fx + 4:.2f} {fy - 5:.2f}A4 4 0 0 1 {fx - 4:.2f} {fy - 5:.2f}"
                f"C{fx - 4:.2f} {fy - 7:.2f} {fx - 2.5:.2f} {fy - 9:.2f} {fx:.2f} {fy - 12:.2f}Z", m(c, CORE, True))
    return ring + flame + core


# ── 5. 두 모티프 결합: 크리스탈 등불 (마름모 유리 안의 푸른 불)
def g_crystal_lamp(c):
    T, R, B, L = (54, 24), (78, 54), (54, 84), (30, 54)
    C = (54, 54)
    seam = c["bg"]
    out = ""
    for pts, col in zip(([T, C, L], [T, R, C], [L, C, B], [C, R, B]), FACET):
        out += f'<path d="{P(pts)}" style="fill: {m(c, col)}; {"opacity: .35; " if c.get("mono") else ""}"></path>'
    out += f'<path d="{P([T, R, B, L])}" style="fill: none; stroke: {seam}; stroke-width: 1.6; stroke-linejoin: round"></path>'
    out += path("M54 40C58 47 64 52 64 60C64 67 59.5 71 54 71C48.5 71 44 67 44 60C44 52 50 47 54 40Z", m(c, BLUE))
    out += path("M54.3 54C57 57.5 58.5 60 58.5 62.5A4.5 4.5 0 0 1 49.5 62.5C49.5 60 51.5 57.5 54.3 54Z", m(c, CORE, True))
    return out


# ── 6. 키라인 정사각: 축에 맞춘 정사각 바람개비
SQUARE_COLS = ["#1C3A94", GOLD, "#2A2A2A", "#A7ADB8"]  # 남 · 금 · 먹 · 은회 — 사원색은 빨강·파랑·노랑·초록 네 칸 로고들과 닮아서 피함


def g_square_pin(c):
    V = [(45, 45), (63, 45), (63, 63), (45, 63)]
    seam = c["bg"]
    out = "".join(seamed(bl, m(c, col), seam) for bl, col in zip(pinwheel_poly(V, 10), SQUARE_COLS))
    T, R, B, L = V
    C = (54, 54)
    for pts, col, op in zip(([T, R, C], [R, B, C], [B, L, C], [L, T, C]), (FACET[0], FACET[1], FACET[3], FACET[2]), (".45", ".7", "1", ".8")):
        out += f'<path d="{P(pts)}" style="fill: {m(c, col)}; {"opacity: " + op + "; " if c.get("mono") else ""}"></path>'
    return out + f'<path d="{P(V)}" style="fill: none; stroke: {seam}; stroke-width: 1.6; stroke-linejoin: round"></path>'


# ── 7. 원 격자 작도: 원 하나 + 접하는 큰 호 둘로 만든 불꽃 (속불 · 심지도 같은 작도, 크기만 다름)
def circle_flame(cx, cy, r, tip_y, big):
    return f"M{cx} {tip_y}A{big} {big} 0 0 1 {cx + r} {cy}A{r} {r} 0 0 1 {cx - r} {cy}A{big} {big} 0 0 1 {cx} {tip_y}Z"


def g_geo_flame(c):
    return (path(circle_flame(54, 64, 19, 24, 40), m(c, V_OUT))
            + path(circle_flame(54, 68, 12, 42, 26), m(c, BLUE, True) if c.get("mono") else BLUE)
            + (f'<circle cx="54" cy="71" r="5.5" style="fill: {CORE}"></circle>' if not c.get("mono") else ""))


# ── 8. 3/4 시점(입체): 보석 하나, 빛은 왼쪽 위, 그늘 한 단 + 납작한 그림자
def g_gem(c):
    tl, tr, l, r, bot = (44, 36), (64, 36), (32, 48), (76, 48), (54, 80)
    out = "" if c.get("mono") else f'<ellipse cx="54" cy="82" rx="18" ry="3.5" style="fill: #D9D3F0"></ellipse>'
    faces = [([tl, tr, (58, 48), (50, 48)], FACET[0]),   # 윗면(테이블)
             ([l, tl, (50, 48)], FACET[1]), ([tr, r, (58, 48)], FACET[2]),
             ([l, (50, 48), bot], FACET[1]), ([(50, 48), (58, 48), bot], FACET[2]), ([(58, 48), r, bot], FACET[3])]
    for i, (pts, col) in enumerate(faces):
        op = (".4", ".7", ".85", ".7", ".85", "1")[i]
        out += f'<path d="{P(pts)}" style="fill: {m(c, col)}; {"opacity: " + op + "; " if c.get("mono") else ""}stroke: {c["bg"] if c.get("mono") else FACET[3]}; stroke-width: .6; stroke-linejoin: round"></path>'
    return out


# ── 9. 세 날 바람개비: 날개를 넷 → 셋으로 줄인 크리스탈(작은 크기용)
def g_tri_pin(c):
    cx, cy, r = 54, 52, 12
    # 위를 향한 삼각 + 파랑·노랑·초록은 널리 알려진 드라이브 로고와 닮아서, 아래를 향하게 하고 색도 바꿨다
    V = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (90, 210, 330)]
    seam = c["bg"]
    out = "".join(seamed(bl, m(c, col), seam) for bl, col in zip(pinwheel_poly(V, 11), ("#1C3A94", GOLD, "#5FA8E8")))
    C = (cx, cy)
    for (a, b), col, op in zip(((V[0], V[1]), (V[1], V[2]), (V[2], V[0])), (FACET[1], FACET[3], FACET[0]), (".7", "1", ".45")):
        out += f'<path d="{P([a, b, C])}" style="fill: {m(c, col)}; {"opacity: " + op + "; " if c.get("mono") else ""}"></path>'
    return out + f'<path d="{P(V)}" style="fill: none; stroke: {seam}; stroke-width: 1.6; stroke-linejoin: round"></path>'


# ── 11. 이야기 + 빛: 펼친 책에서 오르는 불꽃
def g_book(c):
    ink = m(c, INK)
    out = (f'<path d="M30 64L53 69V81L30 76Z" style="fill: {ink}"></path>'
           f'<path d="M78 64L55 69V81L78 76Z" style="fill: {m(c, "#3A3A3A")}"></path>')
    out += path("M54 26C58 34 66 40 66 50C66 58 60.5 63 54 63C47.5 63 42 58 42 50C42 44 46 40 48.5 36C49.5 40 51 42.5 53 43.5C52.5 37 52.5 31 54 26Z", m(c, V_OUT))
    out += path("M54.5 44C57.5 48 60 51 60 54.5A6 6 0 0 1 48 54.5C48 51 51 48 54.5 44Z", m(c, BLUE, True) if c.get("mono") else BLUE)
    return out



# ── 12. 두 모티프를 실루엣 하나로: 펜촉 윗부분이 불꽃
def g_nib_flame(c):
    sil = "M54 84L43.5 65C42 59 44 53 47.5 47C49 52 51 54 52.5 55C51.5 44 52 34 56 24C60 34 67 42 66 54C65.5 58 65 61 64.5 65Z"
    out = path(sil, m(c, V_OUT))
    out += path("M54 84L43.5 65H64.5Z", m(c, V_DEEP))
    if not c.get("mono"):
        out += path("M55 40C58 46 61 50 61 55A6 6 0 0 1 49 55C49 50 52 46 55 40Z", BLUE)
    out += f'<rect x="53.1" y="70" width="1.8" height="14" style="fill: {c["bg"]}"></rect><circle cx="54" cy="69" r="2.6" style="fill: {c["bg"]}"></circle>'
    return out


# ── 13. 네거티브 스페이스 + 축소: 마름모를 비워 불꽃만 남김(바깥 날개 없음)
def g_rhombus_flame(c):
    T, R, B, L = (54, 24), (77, 54), (54, 84), (31, 54)
    out = path(P([T, B, L]), m(c, V_OUT)) + path(P([T, R, B]), m(c, V_SHADE))
    return out + path("M54 37C58.5 44.5 64.5 50 64.5 59.5C64.5 67 59.5 72 54 72C48.5 72 43.5 67 43.5 59.5C43.5 50 49.5 44.5 54 37Z", m(c, c["bg"], True))


# ── 14. GNOME식 접은 앞면: 크리스탈 윗면 + 아래 어두운 턱 한 단
def g_block(c):
    T, R, B, L = (54, 27), (79, 50), (54, 73), (29, 50)
    d = 7
    out = ""
    mono = c.get("mono")
    faces = [([T, B, L], FACET[0], ".45"), ([T, R, B], FACET[1], ".7"),
             ([L, B, (54, 73 + d), (29, 50 + d)], FACET[2], ".85"), ([B, R, (79, 50 + d), (54, 73 + d)], FACET[3], "1")]
    for pts, col, op in faces:
        out += f'<path d="{P(pts)}" style="fill: {m(c, col)}; {"opacity: " + op + "; " if mono else ""}"></path>'
    return out


# ── 15. 시안 A 「조용한 잉크」와 잇기: 잉크 방울을 비워 불꽃(광학 중심을 2dp 위로)
def g_ink_drop(c):
    drop = "M54 22C62 36 74 48 74 60C74 71.5 65 80 54 80C43 80 34 71.5 34 60C34 48 46 36 54 22Z"
    out = path(drop, m(c, INK))
    out += path("M54 40C58 47 64 52 64 61C64 68 59.5 73 54 73C48.5 73 44 68 44 61C44 52 50 47 54 40Z", m(c, c["bg"], True))
    if not c.get("mono"):
        out += path("M54.3 56C57 59.5 58.5 62 58.5 64.5A4.5 4.5 0 0 1 49.5 64.5C49.5 62 51.5 59.5 54.3 56Z", V_OUT)
    return out


# ── 16. 기기 · 책 비유(가로 키라인): 펼친 두 쪽, 접힘선에서 빛 한 줄기
def g_two_pages(c):
    out = (path(P([(30, 44), (52, 50), (52, 80), (30, 74)]), m(c, INK))
           + path(P([(56, 50), (78, 44), (78, 74), (56, 80)]), m(c, "#3A3A3A")))
    return out + path(P([(54, 48), (48.5, 24), (59.5, 24)]), m(c, V_OUT))


# ── 17. 노드 셋(단색 시험에 강함): 선으로 이은 점 세 개
def g_three_nodes(c):
    a, b, d = (38, 68), (54, 38), (72, 62)
    line = m(c, "#7B66E0")
    out = f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}L{d[0]} {d[1]}" style="fill: none; stroke: {line}; stroke-width: 3.5; stroke-linecap: round; stroke-linejoin: round"></path>'
    for (x, y), r, col in ((a, 7, BLUE), (b, 9, V_LIGHT), (d, 7, GOLD)):
        out += f'<circle cx="{x}" cy="{y}" r="{r}" style="fill: {m(c, col)}"></circle>'
    return out

GALLERY_ITEMS = [
    dict(id="nib", name="불꽃 펜촉", method="★ 고름 · 네거티브 스페이스 [W2]", glyph=g_nib, c=dict(bg=NIGHT, fg=PAPER),
         note="푸른 불 안쪽을 펜촉 모양으로 비웠다. 빛 + 쓰기. 24px에서는 펜촉 틈이 뭉개질 수 있다."),
    dict(id="flame2", name="두 색 불꽃", method="★ 고름 · 단순화 · 실루엣 [P1][E1]", glyph=g_flame2, c=dict(bg=PALE, fg=INK),
         note="면 4단을 실루엣 하나 + 심지 구멍으로 줄였다. 작은 크기 · 단색 아이콘에서 가장 또렷."),
    dict(id="flame-ink", name="먹 바탕 한 색 불꽃", method="★ 고름 · 색 줄이기 · 시안 A 규칙 [G2]", glyph=g_flame_ink, c=dict(bg=INK, fg=PAPER),
         note="먹색 바탕에 옅은 바이올렛 한 색. 앱 화면 규칙(강조색 하나)과 가장 가깝다."),
    dict(id="monogram", name="C 고리 불꽃", method="글자 하나 (레터마크) [P1]", glyph=g_monogram, c=dict(bg=PAPER, fg=INK),
         note="Civilight의 C 고리 끝에서 불꽃이 오른다. 글자를 쓰지 않고 모양으로만 C."),
    dict(id="crystal-lamp", name="크리스탈 등불", method="두 모티프 결합 (자체 정리)", glyph=g_crystal_lamp, c=dict(bg=NIGHT, fg=PAPER),
         note="두 제안(푸른 불 · 크리스탈)을 하나로: 보랏빛 마름모 유리 안에 푸른 불."),
    dict(id="square-pin", name="정사각 바람개비", method="키라인 · 정사각 [M1]", glyph=g_square_pin, c=dict(bg=PAPER, fg=INK),
         note="마름모 대신 정사각 키라인에 맞춘 바람개비. 꼬임이 더 또렷하고 마스크마다 덜 잘린다."),
    dict(id="geo-flame", name="원으로 작도한 불꽃", method="원 격자 · 일정한 반경 [V1]", glyph=g_geo_flame, c=dict(bg=NIGHT, fg=PAPER),
         note="원 하나와 그에 접하는 큰 호 둘로만 그렸다. 겉불 · 속불 · 심지가 같은 작도, 크기만 다름."),
    dict(id="gem", name="3/4 시점 보석", method="한 방향 빛 · 그늘 한 단 [K2][W1]", glyph=g_gem, c=dict(bg=PALE, fg=INK),
         note="크리스탈을 비스듬히 본 보석 하나. 빛은 왼쪽 위, 그늘 한 단, 납작한 그림자."),
    dict(id="tri-pin", name="세 날 바람개비", method="부분 줄이기 · 층 2~3개 [K2]", glyph=g_tri_pin, c=dict(bg=PAPER, fg=INK),
         note="날개 넷 → 셋, 삼각 크리스탈. 색도 셋으로 줄어 24px에서 덜 복잡하다."),
    dict(id="three-nodes", name="세 점 별자리", method="은유 하나 · 단순화 [G1][G2]", glyph=g_three_nodes, c=dict(bg=NIGHT, fg=PAPER),
         note="선으로 이은 점 셋 — 세계관을 잇는 노드. 단색 · 24px에서 가장 강하다. 대신 불·크리스탈과는 멀다."),
    dict(id="book", name="책에서 오르는 불", method="★ 고름 · 은유 하나 (이야기 + 빛) [G2]", glyph=g_book, c=dict(bg=PAPER, fg=INK),
         note="펼친 책에서 푸른 불이 오른다. 뜻은 가장 쉽지만 흔한 모양(책 · 학습 앱)과 닮는다."),
    dict(id="nib-flame", name="펜촉 불꽃", method="★ 고름 · 두 모티프 → 실루엣 하나 (자체 정리)", glyph=g_nib_flame, c=dict(bg=PAPER, fg=INK),
         note="펜촉 윗부분이 그대로 불꽃이 된다. 쓰기 + 빛이 한 덩어리. 펜촉 틈은 바탕색."),
    dict(id="rhombus-flame", name="마름모 속 불꽃", method="네거티브 스페이스 · 축소 [W2][P1]", glyph=g_rhombus_flame, c=dict(bg=PAPER, fg=INK),
         note="크리스탈 마름모(빛 · 그늘 두 면)를 비워 불꽃만 남겼다. 날개를 뺀 가장 단순한 크리스탈 + 불."),
    dict(id="block", name="크리스탈 블록 · 턱", method="접은 앞면 (GNOME) [G1][G2]", glyph=g_block, c=dict(bg=PALE, fg=INK),
         note="위에서 본 마름모 면 아래에 어두운 앞면(턱)을 한 단만 붙였다. 빛은 위에서, 그늘 한 단."),
    dict(id="ink-drop", name="잉크 방울 불꽃", method="네거티브 스페이스 · 광학 중심 [W2][E1]", glyph=g_ink_drop, c=dict(bg=PAPER, fg=INK),
         note="먹 잉크 방울 안을 불꽃 모양으로 비우고 심지만 바이올렛. 아래가 무거워 2dp 위로 올렸다. 시안 A 「조용한 잉크」와 이어짐."),
    dict(id="two-pages", name="펼친 두 쪽 · 빛 줄기", method="기기 비유 · 가로 키라인 [M1]", glyph=g_two_pages, c=dict(bg=PAPER, fg=INK),
         note="폴더블(또는 펼친 책)의 두 면, 접힘선에서 바이올렛 빛 한 줄기. 이전 「펼침」 안보다 단순."),
]


# ───────── 추린 후보 (사용자가 고른 5개 다듬기 + 섞어 보기, 2026-12-08) ─────────
NIB_CUT = "M54 83L44.5 64.5C47.5 59 50.5 55.5 54 52C57.5 55.5 60.5 59 63.5 64.5Z"   # 펜촉(조금 키움)
CORE_CUT = "M54.5 55C59 61 62 65 62 69.5A8 8 0 0 1 46 69.5C46 65 49.5 61 54.5 55Z"
NIB_FLAME = "M54 86L40.5 63.5C39 56.5 41.5 49.5 46 43.5C47.5 49 50 51.5 52 52.5C50.5 41.5 52 31.5 57 22C62.5 32 69.5 40.5 68.5 53.5C68 57.5 67.5 60.5 67.5 63.5Z"


def G(a, key, inner, origin="50% 100%"):
    """스플래시용 움직임 묶음. a(요소 키 → 애니메이션 style)가 없으면 그대로(아이콘 보드 출력은 바뀌지 않음)."""
    if not a:
        return inner
    return f'<g style="transform-box: fill-box; transform-origin: {origin}; {a.get(key, "")}">{inner}</g>'


def slit(c, x_top, y_top, y_bot, r, color, a=None):
    """펜촉 틈 + 숨구멍. 24px에서 남도록 틈 2.8dp, 구멍 지름 6.4dp(처음엔 1.8 / 4.8). 스플래시: 숨구멍이 먼저, 틈은 위에서 아래로 그어짐."""
    return (G(a, "hole", f'<circle cx="54" cy="{y_top}" r="{r}" style="fill: {color}"></circle>', "50% 50%")
            + G(a, "slit", f'<rect x="{54 - 1.4}" y="{y_top}" width="2.8" height="{y_bot - y_top}" style="fill: {color}"></rect>', "50% 0%"))


def g2_nib(c, a=None, outer=V_OUT, shade=V_SHADE):
    """불꽃 펜촉 (다듬음): 펜촉 구멍을 키우고 틈 · 숨구멍을 굵게."""
    f = m(c, outer)
    fl = path(FLAME, f)
    if shade and not c.get("mono"):
        fl += path(FLAME_SHADE, shade)
    out = G(a, "flame", G(a, "flick", fl))
    out += G(a, "cut", path(NIB_CUT, m(c, c["bg"], True)), "50% 100%")
    return out + slit(c, 54, 64, 82, 3.2, f, a)


def g2_nib_ink(c, a=None):
    """섞어 봄: 먹 바탕 한 색 + 불꽃 펜촉."""
    return g2_nib(c, a, V_LIGHT, None)


def g2_flame2(c, a=None, col=V_DEEP):
    return G(a, "flame", G(a, "flick", path(FLAME, m(c, col)))) + G(a, "core", path(CORE_CUT, m(c, c["bg"], True)), "50% 100%")


def g2_flame_ink(c, a=None):
    return g2_flame2(c, a, V_LIGHT)


def g2_nib_flame(c, a=None, two_tone=True):
    """펜촉 불꽃 (다듬음): 실루엣을 넓히고(어깨 27dp) 틈 · 숨구멍을 굵게."""
    fl = path(NIB_FLAME, m(c, V_OUT if two_tone else V_DEEP))
    nib = core = ""
    if two_tone and not c.get("mono"):
        nib = path("M54 86L40.5 63.5H67.5Z", V_DEEP)
        core = path("M56 37C59.5 44 63 48.5 63 54.5A7 7 0 0 1 49 54.5C49 48.5 52.5 44 56 37Z", BLUE)
    out = G(a, "flame", G(a, "flick", fl + G(a, "core", core))) + G(a, "nib", nib, "50% 100%")
    return out + slit(c, 54, 69, 86, 3, m(c, c["bg"], True), a)


def g2_nib_flame_mono(c, a=None):
    """섞어 봄: 두 색 펜촉 불꽃 — 실루엣 하나 + 바탕색 틈."""
    return g2_nib_flame(c, a, False)


BOOK_L = "M27 61C36 58.5 46 60.5 52 66V81C46 75.5 36 73.5 27 76Z"
BOOK_R = "M81 61C72 58.5 62 60.5 56 66V81C62 75.5 72 73.5 81 76Z"
BOOK_FLAME = "M54 21C59 30 68 37.5 68 48.5C68 57.5 61.5 63.5 54 63.5C46.5 63.5 40 57.5 40 48.5C40 41.5 44.5 36.5 47.5 32C48.5 36.5 50.5 39.5 52.5 40.5C52 32.5 52.5 26.5 54 21Z"
BOOK_CORE = "M54.5 41.5C58 46.5 61 50 61 54A6.5 6.5 0 0 1 48 54C48 50 51 46.5 54.5 41.5Z"


def g2_book(c, a=None, page_l=INK, page_r="#3A3A3A", flame=V_OUT, core=BLUE):
    """책에서 오르는 불 (다듬음): 책장을 휘게(펼친 원고), 불꽃을 키워 위쪽 무게를 불꽃에. 책 · 학습 아이콘과 덜 닮게."""
    out = G(a, "pageL", path(BOOK_L, m(c, page_l)), "100% 50%") + G(a, "pageR", path(BOOK_R, m(c, page_r)), "0% 50%")
    cr = path(BOOK_CORE, m(c, c["bg"], True) if c.get("mono") or core is None else core)
    out += G(a, "flame", G(a, "flick", path(BOOK_FLAME, m(c, flame)) + G(a, "core", cr)))
    # 책장 아래 모서리가 안전 영역(지름 66dp 원) 밖으로 나가 원 마스크에서 잘려서 가운데 기준 88%로 줄임
    return f'<g transform="translate(54 54) scale(.88) translate(-54 -54)">{out}</g>'


def g2_book_ink(c, a=None):
    """섞어 봄: 먹 바탕 · 옅은 책장 · 한 색 불꽃(심지는 바탕색으로 뚫음)."""
    return g2_book(c, a, "#E6E3EF", "#C9C4D8", V_LIGHT, None)


SHORTLIST = [  # 첫 항목 = 기본 아이콘(Play 스토어 · 처음 설치 · 격자 첫 칸)
    dict(id="s-nib-flame-mono", name="한 색 펜촉 불꽃", tag="기본 아이콘 (사용자 결정 2026-12-08) · 섞어 봄 · 두 색 불꽃 + 펜촉 불꽃", glyph=g2_nib_flame_mono, c=dict(bg=PALE, fg=INK), bgName="옅은 라일락",
         accent="짙은 보라 한 색 + 바탕색 틈", intent="펜촉 불꽃을 두 색 불꽃처럼 실루엣 하나로. 속불 · 펜촉 색 나눔을 빼고 틈만 남겼다.",
         like="깃펜 · 서명 아이콘"),
    dict(id="s-nib", name="불꽃 펜촉", tag="고름 · 다듬음", glyph=g2_nib, c=dict(bg=NIGHT, fg=PAPER), bgName="밤 먹색",
         accent="보라 겉불 · 그늘 한 단 + 펜촉 모양 빈자리", intent="푸른 불 안쪽을 펜촉 모양으로 비웠다(네거티브 스페이스). 다듬음: 펜촉을 키우고 틈 2.8dp · 숨구멍 6.4dp로 굵게 — 24px에서도 남게.",
         like="잉크 · 글쓰기 앱의 펜촉 아이콘 — 불꽃 실루엣이 먼저 보여 구분"),
    dict(id="s-nib-flame", name="펜촉 불꽃", tag="고름 · 다듬음", glyph=g2_nib_flame, c=dict(bg=PAPER, fg=INK), bgName="흰 종이",
         accent="보라 불꽃 · 짙은 보라 펜촉 · 파란 속불", intent="펜촉 윗부분이 그대로 불꽃. 다듬음: 실루엣을 넓혀(어깨 27dp) 마스크 안에서 덜 가늘게, 틈 · 숨구멍을 굵게.",
         like="깃펜 · 서명 아이콘과 가까움"),
    dict(id="s-book", name="책에서 오르는 불", tag="고름 · 다듬음", glyph=g2_book, c=dict(bg=PAPER, fg=INK), bgName="흰 종이",
         accent="먹 책장 두 쪽 + 보라 불꽃 · 파란 심지", intent="펼친 원고에서 불이 오른다. 다듬음: 책장을 휘게 그리고 불꽃을 키워 무게를 위로 — 평평한 책 아이콘과 덜 닮게.",
         like="책 · 학습 앱 — 여전히 가장 흔한 쪽"),
    dict(id="s-flame2", name="두 색 불꽃", tag="고름", glyph=g2_flame2, c=dict(bg=PALE, fg=INK), bgName="옅은 라일락",
         accent="짙은 보라 한 색 + 심지 구멍", intent="불꽃 실루엣 하나와 심지 구멍. 작은 크기 · 단색 테마 아이콘에서 가장 또렷.",
         like="일반 불꽃 아이콘(핫 · 인기 표시) — 실루엣의 왼쪽 혀로 구분"),
    dict(id="s-flame-ink", name="먹 바탕 한 색 불꽃", tag="고름", glyph=g2_flame_ink, c=dict(bg=INK, fg=PAPER), bgName="먹색",
         accent="옅은 바이올렛 한 색", intent="먹색 바탕에 옅은 바이올렛 불꽃 하나. 앱 화면 규칙(흑백 + 강조색 하나)과 가장 가깝다.",
         like="위 「두 색 불꽃」과 같음"),
    dict(id="s-nib-ink", name="먹 바탕 불꽃 펜촉", tag="섞어 봄 · 먹 바탕 한 색 + 불꽃 펜촉", glyph=g2_nib_ink, c=dict(bg=INK, fg=PAPER), bgName="먹색",
         accent="옅은 바이올렛 한 색 + 펜촉 빈자리", intent="고른 것 둘을 합쳤다: 먹 바탕 한 색 불꽃에 불꽃 펜촉의 빈자리. 색은 하나, 뜻은 빛 + 쓰기.",
         like="펜촉 아이콘"),
    dict(id="s-book-ink", name="먹 바탕 책 불꽃", tag="섞어 봄 · 먹 바탕 한 색 + 책에서 오르는 불", glyph=g2_book_ink, c=dict(bg=INK, fg=PAPER), bgName="먹색",
         accent="옅은 책장 두 단 + 옅은 바이올렛 불꽃", intent="책에서 오르는 불을 먹 바탕 한 색 규칙으로. 심지는 바탕색으로 뚫었다.",
         like="책 · 학습 앱"),
]
