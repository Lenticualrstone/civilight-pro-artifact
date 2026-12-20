"""2판 — 깊이 체계(바닥선 · 들림 사다리 · 재질 · 빛 · 늘 도는 것). 접두사 dd-."""
from base import ic, phone, star4, medal, use, astrolabe
from depth import layer, dust, cone, pool, lsflow, xp_button
import dm

PREFIX = "dd-"
USES_DM = True

CSS = r"""
.dd .scr{background:transparent}
.dd-k{position:absolute;font:500 9.5px/1.2 var(--fs);color:var(--ink2);letter-spacing:.02em}
.dd-k b{display:block;font:400 15px/1.1 var(--fd);color:var(--ink);margin-bottom:2px}
.dd-c{position:absolute;width:112px;height:74px;padding:9px 10px;font-size:9.5px;line-height:1.35}
.dd-c b{display:block;font:600 12px/1.2 var(--fsr);margin-bottom:3px}
.dd-sw{position:absolute;width:122px;height:84px;border-radius:4px;overflow:hidden}
.dd-sw span{position:absolute;left:7px;bottom:6px;font:500 9px/1.2 var(--fs);padding:2px 6px;border-radius:7px;background:rgba(0,0,0,.55);color:#fff}

.dd-hg .cap{position:absolute;left:0;right:0;bottom:22px;text-align:center;z-index:5;color:#e8e6f0}
.dd-hg .cap b{display:block;font:400 22px/1.1 var(--fd)}
.dd-hg .cap span{display:block;font-size:9.5px;opacity:.75;padding:0 18px;letter-spacing:0}
.dd-blind{position:absolute;inset:-10% -30%;pointer-events:none;rotate:-24deg;mix-blend-mode:soft-light;filter:blur(4px);
  background:repeating-linear-gradient(0deg,rgba(255,248,226,.95) 0 13px,transparent 13px 25px);mask:linear-gradient(100deg,transparent 15%,#000 40%,#000 62%,transparent 86%)}
table.dd-t{border-collapse:collapse;font-size:12.5px;width:100%;margin-top:10px}
table.dd-t td,table.dd-t th{border-top:1px solid var(--line,#ddd);padding:6px 8px;text-align:left;vertical-align:top}
table.dd-t th{font-size:11.5px;color:var(--ink2,#666);font-weight:600}
"""


def floor():
    with dm.ctx() as m:
        stage = m["home"]._stage(cls="fb", bud=140000, arrows=False)
    body = (stage + '<div class="cap"><b>은빛 궁전의 밤</b><span>지금 앱 홈 무대 — 실시간 3D 유리 · 굴절 · 분산 · 빛 고리</span></div>')
    f = phone(body, "ink", True, cls="dd dd-hg", label="바닥선 — 지금 앱의 홈 무대(실제 렌더)",
              sub="2판의 모든 시안은 이것보다 낮게 그리지 않는다. 1판은 이 무대를 선 그림 모래시계로 바꿔 그렸다 — 그래서 「지금 앱이 더 화려하다」. 무대 · 전환 · 봉인 · 액자는 지금 앱 효과를 그대로 띄우고, 2판은 그 둘레에 층 · 재질 · 빛을 더한다.")
    return f


def ladder():
    cards = ""
    for i, (x, y, e, t, d) in enumerate([(24, 120, "e0", "e0 놓임", "판에 붙어 있음 · 그림자 1–2px"),
                                          (160, 150, "e1", "e1 핀 · 기본", "4겹 · 가장 먼 겹 14px"),
                                          (30, 300, "e2", "e2 고름", "4겹 · 36px · 1.0배"),
                                          (164, 320, "e3", "e3 끄는 중", "70px · 1.045배 · 기울기 0°")]):
        cards += (f'<div class="ppr {e} dd-c{" curl" if i == 1 else ""}" style="left:{x}px;top:{y}px;{"scale:1.045;box-shadow:var(--e3)" if e == "e3" else ""}"><b>{t}</b>{d}</div>')
    body = (layer('<div style="position:absolute;inset:0;background:var(--grain,none) 0 0/90px"></div>', 0, "z0 판")
            + layer(cone("18%", "140%", "90%", "24deg", "rgba(255,226,180,.10)"), 2, "z2 빛 — 왼쪽 위 30°")
            + layer(cards, 3, "z3 종이 네 장")
            + '<div class="dd-k" style="left:22px;top:40px"><b>들림 사다리</b>빛이 왼쪽 위에서 오므로 그림자는 모두 오른쪽 아래로(가로 : 세로 ≈ 1 : 2)</div>')
    f = phone(body, "board", True, cls="dd", label="들림 사다리 e0–e3", sub="종이가 판에서 떨어진 높이 = 그림자 겹 수 · 번짐 · 거리. 들 때 1.045배 · 기울기 0°로 펴짐, 놓을 때 스프링(넘침 6%).")
    return f.replace('class="ph ', 'class="ph live ', 1).replace('<figure class="pf dd">', f'<figure class="pf dd">{xp_button()}', 1)


def materials():
    sw = [
        ("숯빛 펠트", "background:#151518 var(--grain) 0 0/90px", 18, 70),
        ("리넨 판", "background:#E7E6E2 var(--grain) 0 0/90px", 160, 70),
        ("양피지", "background-color:#F3EBD8;background-image:linear-gradient(158deg,rgba(255,255,255,.5),transparent 42%,rgba(60,44,24,.07)),var(--fiber);box-shadow:inset 0 0 18px rgba(120,90,40,.25)", 18, 170),
        ("사진 테", "background:#FDFCF8;box-shadow:inset 0 0 0 7px #FDFCF8,inset 0 0 0 30px #2a2a30", 160, 170),
        ("음각 금속 테", "background:#1D1E22;box-shadow:inset 0 0 0 1px #B39A6B,inset 0 0 0 4px rgba(179,154,107,.12),inset 0 0 0 4.5px rgba(179,154,107,.5),inset 0 6px 14px -6px #000", 18, 270),
        ("오목한 칸", "background:rgba(0,0,0,.3);box-shadow:inset 1.5px 3px 6px rgba(0,0,0,.72),inset 0 0 0 .5px rgba(0,0,0,.55),0 .5px 0 rgba(255,255,255,.07)", 160, 270),
        ("유리 가장자리", "background:linear-gradient(160deg,rgba(255,255,255,.08),rgba(255,255,255,.01));box-shadow:inset 0 0 0 1px rgba(255,255,255,.22),inset 1px 1px 0 1px rgba(255,255,255,.06)", 18, 370),
        ("솔결 판", "background-color:#26272C;background-image:repeating-linear-gradient(90deg,transparent 0 2px,rgba(255,255,255,.035) 2px 3px)", 160, 370),
    ]
    tiles = "".join(f'<div class="dd-sw" style="left:{x}px;top:{y}px;{st}"><span>{n}</span></div>' for n, st, x, y in sw)
    body = ('<div class="dd-k" style="left:20px;top:36px"><b>재질 여덟</b>광택 그라디언트 없이 — 결 · 두께 · 안쪽 그림자 · 머리카락 선</div>' + tiles
            + '<div class="dd-k" style="left:20px;top:470px;right:20px">금속은 선 두 줄 + 안쪽 그림자로만. 유리는 가장자리 한 줄로만(서리 흐림 없음). 종이는 섬유 결 + 빛 쪽 밝음 + 아래 두께 한 줄.</div>')
    return phone(body, "board", True, cls="dd", label="재질 견본", sub="판 둘 · 종이 둘 · 금속 · 칸 · 유리 · 솔결. 결 두 장(고운 점 180px · 섬유 240px)은 페이지에 한 번 만들어 모든 휴대폰이 나눠 씀 — 앱에서는 비트맵 셰이더 한 장.")


def lights():
    a = (layer('<div style="position:absolute;inset:0;background:#0b0b0e"></div>', 0)
         + layer(cone("50%", "86%", "86%", "15deg", "rgba(225,232,255,.2)") + pool("50%", "78%", "80%", "14%", "rgba(225,232,255,.18)") + dust(36, .5, .45), 2, "z2 위 스포트라이트")
         + layer('<div class="ppr photo" style="left:104px;top:330px;width:92px;rotate:-2deg"><span class="img"></span><span class="cpt">기억 조각 3/7</span></div>', 3, "z3 떠 있는 표지")
         + '<div class="dd-k" style="left:20px;top:40px;color:#bbb"><b style="color:#eee">위 스포트라이트</b>기억 금고 · 그림자는 바로 아래</div>')
    f1 = phone(a, "vault", True, cls="dd", label="빛 ① 위 스포트라이트 + 먼지", sub="원뿔 15° · 바닥 빛 웅덩이 · 먼지 36개(원뿔 밖은 안 보임). 표지는 웅덩이 위에 떠서 그림자가 바로 아래로.")
    b = (layer('<div style="position:absolute;inset:0"></div>', 0)
         + layer('<div class="dd-blind"></div>' + dust(20, .55, .9, "255,246,220"), 2, "z2 블라인드 햇빛")
         + layer('<div class="ppr" style="left:60px;top:300px;width:180px;height:110px;padding:12px;font:400 12px/1.6 var(--fsr);rotate:-1deg">연회가 끝난 다음 날 아침, 식기장의 은 식기 넷이 사라졌다.</div>', 3, "z3 종이")
         + '<div class="dd-k" style="left:20px;top:40px"><b>블라인드 햇빛</b>밝은 무대 — 소프트 라이트로 결만 밝힘</div>')
    f2 = phone(b, "board", False, cls="dd", label="빛 ② 블라인드 햇빛(밝은 무대)", sub="게임 사진 V12 「블라인드 빛이 드는 방」. 줄무늬 13px · 간격 12px · 기울기 −24°, 가장자리 흐림 4px. 글자는 줄무늬에 덮이지 않게 종이 결만 밝게.")
    return [f1.replace('class="ph ', 'class="ph live ', 1), f2.replace('class="ph ', 'class="ph live ', 1)]


def ambient():
    body = (layer('<div style="position:absolute;inset:0"></div>', 0)
            + layer(f'<div class="slow" style="position:absolute;left:-60px;top:110px;width:420px;height:420px;opacity:.09">{use("sy-rose", 420, 420)}</div>'
                    f'<div class="slow r" style="position:absolute;left:45px;top:215px;width:210px;height:210px;color:var(--mk);opacity:.2">{astrolabe(210, hand=False)}</div>', 1, "z1 장미창 180초 · 천문 고리 240초")
            + layer(lsflow("M40 470 C 90 380, 210 420, 250 300 S 200 150, 120 120", 3.2, dots=3), 2.5, "z2.5 LS 흐름")
            + layer(dust(24, .5, .8), 2, "z2 먼지")
            + '<div class="dd-k" style="left:20px;top:40px"><b>늘 도는 셋</b>밝기는 그대로 — 위치 · 각도만 바뀜</div>')
    f = phone(body, "board", True, cls="dd", label="늘 도는 것 — 장미창 · LS 흐름 · 먼지",
              sub="화면마다 하나 이상, 모두 느리게(장미창 180초 한 바퀴 · LS 빛 점 3.2초 · 먼지 초당 6–18px). 깜빡임 · 숨쉬기 없음. 동작 줄이기면 멈춘 그림, 보이지 않는 휴대폰은 멈춤.")
    return f.replace('class="ph ', 'class="ph live ', 1)


TOK = [
    ("빛", "화면마다 하나 · 왼쪽 위 30°(금고는 위 가운데)", "감쇠 원 130%×90% · 비네팅 안쪽 70px(밝게 13% · 어둡게 55%)", "<code>Brush.radialGradient</code> 한 장 + 가장자리 <code>drawRect</code>"),
    ("결", "고운 점 180px(알파 0–15) · 섬유 240px(선 260개)", "모든 판 · 종이에 깔림", "비트맵 2장 → <code>ImageShader(REPEAT)</code>"),
    ("들림 e0–e3", "e0 1–2px · e1 4겹 14px · e2 4겹 36px · e3 70px + 1.045배", "그림자 색 = 밝게 갈색 20–30% · 어둡게 먹 55–72%", "<code>Modifier.dropShadow</code>(Compose 1.9+, 방향 있는 그림자 — <code>shadowElevation</code>은 머리 위 고정 광원이라 방향이 안 맞음), 들림은 미리 그린 e1/e2 세트의 알파만 교차"),
    ("두께", "종이 아래 1px 어둠 · 왼쪽 1px 밝음 · 모서리 들림 38%×28%", "—", "<code>drawLine</code> 두 줄 + 작은 그라디언트"),
    ("시차", "층마다 z × 1.4px(가로) · 1.1px(세로), 0.5초 표준 곡선 — 「거의 알아채지 못할 만큼」(tvOS HIG)", "z0 고정 · z5 최대 ±7px. 기기 기울기는 지금 앱처럼 <b>설정에서 켤 때만</b>(늘 켜 둔 센서 시차는 피한다는 앞선 결정). 늘 살아 있는 움직임은 시간 표류(뒤 ±4 · 앞 ±8dp, 24–40초)", "앱 <code>DeviceTilt</code>(이미 있음) → <code>graphicsLayer.translationX/Y</code>"),
    ("늘 도는 것", "장미창 180초 · 천문 240초 · LS 점 2–3초 · 먼지 6–18px/초", "밝기 변화 없음", "<code>rememberInfiniteTransition</code> · 비용 A–B"),
    ("층 펼쳐 보기", "rotateX 56° · rotateZ −30° · 층 간격 34px", "이 페이지 전용(검토용)", "—"),
]


SECTIONS = [
    {"id": "dd", "title": "깊이 체계 — 2판의 바탕",
     "lede": "1판은 지금 앱보다 평평하고 조용했다. 2판은 <b>지금 앱의 효과가 바닥</b>이고, 그 위에 무대를 여섯 층(바탕 판 · 무대 장식 · 빛 · 종이 · 금속 · 조작)으로 쌓는다. 풍부함은 무대 · 재질 · 빛 · 순간 · 전환에 두고, 단추 · 스위치 같은 조작은 깨끗한 먹으로 남긴다.",
     "items": [floor(), ladder(), materials()] + lights() + [ambient()],
     "notes": '<h3 style="margin-top:20px">깊이 토큰</h3><table class="dd-t"><tr><th>항목</th><th>값</th><th>색 · 범위</th><th>앱(Compose)</th></tr>'
              + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in TOK) + "</table>"
              + '<p class="note">근거: <code>research/sp-depth-material-light.md</code>(겹 그림자 · 빛 웅덩이 · 먼지 · 시차 값 — 실버 팰리스의 깊이를 글로 적은 자료는 거의 없어 프레임 관찰 + 같은 계열 게임 + 공개 기법에서 정함). 휴대폰 위에서 포인터를 움직이면 층이 깊이만큼 따라온다(앱에서는 이미 있는 「기울이면 따라 움직임」 설정). 「층 펼쳐 보기」 단추는 그 휴대폰의 층을 공중에 벌려 이름을 보여 준다.</p>'},
]
