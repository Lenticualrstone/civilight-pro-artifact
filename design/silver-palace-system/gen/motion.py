"""8절 — 모션 토큰과 살아 있는 데모.

근거: research/sp-motion-vfx.md 0 · 6 · 7 · 8절(성격별 스프링 토큰, 효과 E1–E19, 규칙 충돌 표),
      research/victorian-nouveau-steampunk-ornament.md(탈진기 틱 200ms, 바늘 ζ0.7, 13:8),
      research/sp-launch-ui-screens.md 0 · 6 · 7 · 10 · 16절(관찰 · 단서판 안착/되돌림 · 실린더).
"""
import math
from base import ic, star4, medal, vine, cylinder, quill, astrolabe, jar

# ───────── 스프링 → CSS linear() ─────────

def spring(z, k, n=48):
    """질량 1, 감쇠비 z, 강성 k인 스프링의 0→1 응답을 CSS linear()로. (값, 안착 ms, 오버슈트 %)"""
    w0 = math.sqrt(k)
    dt = 0.0005
    x, v, t = 0.0, 0.0, 0.0
    pts = []
    peak = 0.0
    settled_at = None
    while t < 3:
        a = -2 * z * w0 * v - k * (x - 1)
        v += a * dt
        x += v * dt
        t += dt
        pts.append((t, x))
        peak = max(peak, x)
        if abs(x - 1) < 0.008 and abs(v) < 0.08:
            if settled_at is None:
                settled_at = t
            if t - settled_at > 0.02:
                break
        else:
            settled_at = None
    T = pts[-1][0]
    step = max(1, len(pts) // n)
    samp = pts[::step]
    if samp[-1] != pts[-1]:
        samp.append(pts[-1])
    s = ", ".join(f"{p[1]:.3f} {100 * p[0] / T:.1f}%" for p in samp)
    return f"linear(0, {s})", round(T * 1000), round(max(0, peak - 1) * 100, 1)


TOKENS = [
    # 성격, 이름, 종류, ζ, k, ms, 쓰임, 동작 줄이기
    ("기계", "mech.tick", "spring", 0.6, 2500, None, "초 틱 · 칸 걸림 한 칸", "즉시"),
    ("기계", "mech.detent", "spring", 0.7, 1500, None, "슬롯 맞물림 · 다이얼 한 칸", "즉시"),
    ("기계", "mech.cylinder", "spring", 0.55, 800, None, "실린더 60° 회전(홈 넘기기)", "즉시"),
    ("기계", "mech.gauge", "spring", 0.8, 300, None, "바늘 · 값 표시", "즉시"),
    ("액체", "liquid.merge", "spring", 0.8, 380, None, "방울 합쳐짐 · 선택 표시 이동(M3 Expressive 기본)", "투명도"),
    ("액체", "liquid.spread", "tween", None, None, 450, "번짐 마스크 · 탈색", "교차 페이드 150"),
    ("액체", "liquid.flood", "tween", None, None, 900, "먹 · 은이 화면을 덮는 장 전환", "교차 페이드 150"),
    ("종이", "paper.flip", "spring", 0.85, 400, None, "카드 뒤집기 · 확인 창 펼침", "교차 페이드 150"),
    ("종이", "paper.draw", "tween", None, None, 900, "덩굴 · 괘선 그리기(길이 비례 600–1200)", "다 그린 상태"),
    ("종이", "paper.develop", "tween", None, None, 900, "사진 현상 · 잉크 번짐", "투명도 300"),
    ("무대", "stage.curtain.open", "tween", None, None, 900, "막이 걷힘(프로젝트 열기)", "교차 페이드 150"),
    ("무대", "stage.curtain.close", "tween", None, None, 450, "막이 닫힘", "교차 페이드 150"),
    ("무대", "stage.hold", "hold", None, None, 120, "공개 직전 한 박", "그대로"),
    ("무대", "stage.stagger", "hold", None, None, 50, "목록 등장 간격(최대 6개)", "간격 0"),
]

SP = {}
rows = []
for kind, name, typ, z, k, ms, use_, rm in TOKENS:
    if typ == "spring":
        lin, T, ov = spring(z, k)
        SP[name] = (lin, T)
        val = f"ζ {z} · k {k} → <b>{T}ms</b> · 넘침 {ov}%"
        curve = f'<span class="mo-crv" style="--e:{lin};--d:{T}ms"><i></i></span>'
    elif typ == "tween":
        e = {"liquid.spread": "dec", "liquid.flood": "dec", "paper.draw": "std", "paper.develop": "dec",
             "stage.curtain.open": "stage", "stage.curtain.close": "acc"}[name]
        val = f"<b>{ms}ms</b> · <code>--e-{e}</code>"
        curve = f'<span class="mo-crv" style="--e:var(--e-{e});--d:{ms}ms"><i></i></span>'
    else:
        val = f"<b>{ms}ms</b>"
        curve = ""
    rows.append(f"<tr><td>{kind}</td><td><code>{name}</code></td><td>{val}</td><td>{curve}</td><td>{use_}</td><td>{rm}</td></tr>")


def L(name):
    return SP[name][0]


def D(name):
    return SP[name][1]


CSS = f"""
.mo-crv{{display:inline-block;width:90px;height:12px;position:relative;border-bottom:1px solid var(--hl)}}
.mo-crv i{{position:absolute;left:0;top:2px;width:8px;height:8px;border-radius:50%;background:var(--ink)}}
tr:hover .mo-crv i{{animation:mo-crv var(--d) var(--e) both}}
@keyframes mo-crv{{from{{left:0}}to{{left:82px}}}}

/* M1 금 괘선 + 메달 */
.mo-m1{{width:240px;text-align:center}}
.mo-m1 .h{{font-family:var(--fd);font-size:22px;margin-bottom:6px}}
.mo-m1 .ln{{display:flex;align-items:center;gap:6px;color:var(--mk)}}
.mo-m1 .ln i{{flex:1;height:1px;background:var(--mk);transform-origin:right}}
.mo-m1 .ln i+span+i{{transform-origin:left}}
.mv.go .mo-m1 .ln i{{animation:mo-scx 450ms var(--e-dec) both}}
.mv.go .mo-m1 .ln span{{animation:mo-pop 300ms 300ms var(--e-dec) both}}
.mv.go .mo-m1 .h{{animation:mo-fade 300ms 150ms var(--e-std) both}}
@keyframes mo-scx{{from{{transform:scaleX(0)}}}}
@keyframes mo-pop{{from{{transform:scale(.2) rotate(-90deg);opacity:0}}}}
@keyframes mo-fade{{from{{opacity:0;transform:translateY(4px)}}}}

/* M2 네 갈래 별 */
.mo-m2{{position:relative;width:150px}}
.mo-m2 .card{{transform:rotate(-1deg)}}
.mo-m2 .s{{position:absolute;right:-8px;top:-9px}}
.mv.go .mo-m2 .s{{animation:mo-star {D('mech.cylinder')}ms {L('mech.cylinder')} both}}
@keyframes mo-star{{from{{transform:scale(0) rotate(45deg)}}}}

/* M3 끝 원 점선 잇기 + 방향 점 한 번 */
.mo-m3 path.d{{stroke-dasharray:3 4}}
.mo-m3 .mask{{stroke-dasharray:1;stroke-dashoffset:0}}
.mv.go .mo-m3 .mask{{animation:mo-draw 450ms var(--e-dec) both}}
.mv.go .mo-m3 .e2{{animation:mo-pop 200ms 420ms var(--e-dec) both;transform-box:fill-box;transform-origin:center}}
.mv.go .mo-m3 .run{{animation:mo-run 700ms 650ms var(--e-std) both}}
.mo-m3 .run{{offset-path:path('M40 150 C110 150 150 60 270 60');offset-rotate:0deg;opacity:0}}
@keyframes mo-draw{{from{{stroke-dashoffset:1}}}}
@keyframes mo-run{{0%{{offset-distance:0%;opacity:0}}10%{{opacity:1}}90%{{opacity:1}}100%{{offset-distance:100%;opacity:0}}}}

/* M4 슬롯 맞물림 / 안 되는 자리 되돌림 */
.mo-m4{{position:relative;width:300px;height:150px}}
.mo-m4 .slot{{position:absolute;right:20px;top:42px;width:100px;height:66px}}
.mo-m4 .card{{position:absolute;right:20px;top:42px;width:100px;height:66px;font-size:12px;display:grid;place-items:center}}
.mv.go .mo-m4 .card{{animation:mo-in {D('mech.detent')}ms {L('mech.detent')} both}}
.mv.go[data-state=no] .mo-m4 .card{{animation:mo-back 700ms both}}
.mv.go .mo-m4 .slot{{animation:mo-ring 400ms {D('mech.detent')}ms both}}
.mv.go[data-state=no] .mo-m4 .slot{{animation:none}}
@keyframes mo-in{{from{{transform:translate(-170px,30px) rotate(-6deg)}}}}
@keyframes mo-back{{0%{{transform:translate(-170px,30px) rotate(-6deg)}}45%{{transform:translate(-24px,4px) rotate(-1deg)}}100%{{transform:translate(-170px,30px) rotate(-6deg)}}}}
@keyframes mo-ring{{50%{{box-shadow:0 0 0 3px color-mix(in srgb,var(--ink) 25%,transparent)}}}}
.mo-btns{{position:absolute;left:10px;bottom:10px;display:flex;gap:6px;z-index:5}}
.mo-btns button{{font:inherit;font-size:11px;border:1px solid var(--ln);background:var(--bg);color:var(--ink);border-radius:12px;padding:2px 10px;cursor:pointer}}

/* M5 LS 흐름 빛 점 */
.mo-m5 .p{{stroke:var(--ln)}}
.mo-m5 .run{{offset-path:path('M20 110 C80 30 150 190 220 90 S300 70 320 100');opacity:0}}
.mv.go .mo-m5 .run{{animation:mo-run 1200ms var(--e-std) both}}
.mv.go .mo-m5 .tail{{animation:mo-run 1200ms 60ms var(--e-std) both}}
.mo-m5 .tail{{offset-path:path('M20 110 C80 30 150 190 220 90 S300 70 320 100');opacity:0}}

/* M6 리액터 링 — 마디가 차오름(내보내기 진행) */
.mo-m6 circle.s{{stroke-dasharray:7.2 3.27;transform:rotate(-90deg);transform-origin:center;transform-box:fill-box}}
.mo-m6 circle.f{{stroke-dasharray:var(--c) var(--c);stroke-dashoffset:0;transform:rotate(-90deg);transform-origin:center;transform-box:fill-box}}
.mv.go .mo-m6 circle.f{{animation:mo-fill 1800ms steps(12,end) both}}
@keyframes mo-fill{{from{{stroke-dashoffset:var(--c)}}}}

/* M7 천문 시계 로딩: 안쪽 고리 13 : 바깥 바늘 8 */
.mv.go .mo-m7 .ring-in{{animation:mo-rot 2600ms linear 2 both;transform-origin:center;transform-box:fill-box}}
.mv.go .mo-m7 .hand-m{{animation:mo-rotr 1600ms linear 3 both;transform-origin:110px 110px}}
.mv.go .mo-m7 .hand-h{{animation:mo-rotr 4800ms linear both;transform-origin:110px 110px}}
@keyframes mo-rot{{to{{transform:rotate(-360deg)}}}}
@keyframes mo-rotr{{to{{transform:rotate(360deg)}}}}

/* M8 막이 걷힘 */
.mo-m8{{position:relative;width:100%;height:100%;display:grid;place-items:center}}
.mo-m8 .cu{{position:absolute;top:0;bottom:0;width:50.5%;background:var(--ink);z-index:2}}
.mo-m8 .cu.l{{left:0}}.mo-m8 .cu.r{{right:0}}
.mo-m8 .cu::after{{content:"";position:absolute;top:0;bottom:0;width:1px;background:var(--mk);opacity:.7}}
.mo-m8 .cu.l::after{{right:6px}}.mo-m8 .cu.r::after{{left:6px}}
.mv.go .mo-m8 .cu.l{{animation:mo-cl 900ms 120ms var(--e-stage) both}}
.mv.go .mo-m8 .cu.r{{animation:mo-cr 900ms 120ms var(--e-stage) both}}
.mv.go .mo-m8 .tt{{animation:mo-fade 450ms 600ms var(--e-dec) both}}
@keyframes mo-cl{{from{{transform:none}}to{{transform:translateX(-101%)}}}}
@keyframes mo-cr{{from{{transform:none}}to{{transform:translateX(101%)}}}}
.mo-m8 .cu{{transform:translateX(-101%)}}.mo-m8 .cu.r{{transform:translateX(101%)}}

/* M9 관찰 — 탈색 + 금 호 */
.mo-m9{{position:relative;width:250px;height:170px}}
.mo-m9 .it{{position:absolute;font-size:11.5px;padding:4px 8px;background:var(--sf2);border-radius:4px}}
.mo-m9 .hit{{background:var(--ink);color:var(--bg)}}
.mv.go .mo-m9 .it:not(.hit){{animation:mo-dim 450ms var(--e-dec) both}}
@keyframes mo-dim{{to{{opacity:.28;filter:grayscale(1)}}}}
.mo-m9 svg{{position:absolute;left:105px;top:55px}}
.mo-m9 .arc{{stroke-dasharray:1;stroke-dashoffset:1}}
.mv.go .mo-m9 .arc{{animation:mo-draw2 800ms 200ms linear both}}
@keyframes mo-draw2{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}

/* M10 기억 금고 — 조각이 모여 카드 */
.mo-m10{{position:relative;width:120px;height:80px}}
.mo-m10 .card{{position:absolute;inset:0;display:grid;place-items:center;font-size:12px}}
.mo-m10 i{{position:absolute;width:14px;height:9px;background:var(--pp);opacity:0}}
.mv.go .mo-m10 i{{animation:mo-shard 600ms var(--e-dec) both}}
.mv.go .mo-m10 .card{{animation:mo-fade 300ms 520ms var(--e-std) both}}
@keyframes mo-shard{{0%{{opacity:0;transform:translate(var(--x),var(--y)) rotate(var(--r))}}30%{{opacity:.9}}90%{{opacity:.9}}100%{{opacity:0;transform:none}}}}

/* M11 실린더 한 칸씩 */
.mv.go .mo-m11 .cyl-r{{animation:mo-cyl {D('mech.cylinder') * 3 + 400}ms both;transform-origin:40px 40px}}
@keyframes mo-cyl{{0%{{transform:rotate(0)}}25%{{transform:rotate(68deg)}}33%{{transform:rotate(60deg)}}58%{{transform:rotate(128deg)}}66%{{transform:rotate(120deg)}}91%{{transform:rotate(188deg)}}100%{{transform:rotate(180deg)}}}}

/* M12 유리 깨짐(규칙 예외) */
.mo-m12{{position:relative;width:150px;height:110px}}
.mo-m12 i{{position:absolute;inset:0;background:linear-gradient(135deg,color-mix(in srgb,var(--mt) 50%,transparent),color-mix(in srgb,var(--pp) 70%,transparent));clip-path:var(--c)}}
.mv.go .mo-m12 i{{animation:mo-shat 900ms 250ms var(--e-acc) both}}
@keyframes mo-shat{{to{{transform:translate(var(--x),var(--y)) rotate(var(--r));opacity:0}}}}
.mo-m12 .under{{position:absolute;inset:0;display:grid;place-items:center;font-family:var(--fd);font-size:20px}}

/* M13 깃펜 필기 */
.mo-m13{{position:relative;font-family:var(--fd);font-size:30px;white-space:nowrap}}
.mo-m13 .w{{clip-path:inset(0 0 0 0)}}
.mv.go .mo-m13 .w{{animation:mo-wr 1400ms steps(7,end) both}}
.mv.go .mo-m13 .q{{animation:mo-q 1400ms steps(7,end) both}}
.mo-m13 .q{{position:absolute;top:-22px;left:100%}}
@keyframes mo-wr{{from{{clip-path:inset(0 100% 0 0)}}}}
@keyframes mo-q{{from{{left:0}}}}

/* M14 덩굴 자람 */
.mo-m14 .dr{{stroke-dasharray:1;stroke-dashoffset:0}}
.mv.go .mo-m14 .dr{{animation:mo-draw 900ms var(--e-std) both}}
.mv.go .mo-m14 .lf{{animation:mo-fade 300ms 600ms both}}

/* M15 바늘 */
.mo-m15 .nd{{transform-origin:90px 90px;transform:rotate(40deg)}}
.mv.go .mo-m15 .nd{{animation:mo-nd {D('mech.gauge')}ms {L('mech.gauge')} both}}
@keyframes mo-nd{{from{{transform:rotate(-80deg)}}to{{transform:rotate(40deg)}}}}

/* M16 종이 확인 창 펼침 */
.mo-m16{{perspective:600px;width:210px}}
.mo-m16 .a,.mo-m16 .b{{background:var(--sf);padding:10px 14px;font-size:12px;box-shadow:inset 0 0 0 1px var(--hl)}}
.mo-m16 .a{{border-radius:10px 10px 0 0;transform-origin:bottom}}
.mo-m16 .b{{border-radius:0 0 10px 10px;transform-origin:top}}
.mv.go .mo-m16 .a{{animation:mo-fa {D('paper.flip')}ms {L('paper.flip')} both}}
.mv.go .mo-m16 .b{{animation:mo-fb {D('paper.flip')}ms {L('paper.flip')} both}}
@keyframes mo-fa{{from{{transform:rotateX(80deg) translateY(30px);opacity:0}}}}
@keyframes mo-fb{{from{{transform:rotateX(-80deg) translateY(-30px);opacity:0}}}}

/* M17 액체 은 메타볼(규칙 예외) */
.mo-m17 .bl{{transform-box:fill-box;transform-origin:center}}
.mv.go .mo-m17 .b1{{animation:mo-b1 {D('liquid.merge') + 500}ms {L('liquid.merge')} both}}
.mv.go .mo-m17 .b2{{animation:mo-b2 {D('liquid.merge') + 500}ms {L('liquid.merge')} both}}
@keyframes mo-b1{{from{{transform:translateX(-70px)}}}}
@keyframes mo-b2{{from{{transform:translateX(70px) scale(.7)}}}}

/* M18 먹 번짐 장 전환(M17의 조용한 형태) */
.mo-m18{{position:absolute;inset:0}}
.mo-m18 .ink{{position:absolute;inset:0;background:var(--ink);clip-path:circle(0 at 70% 70%)}}
.mo-m18 .nx{{position:absolute;inset:0;display:grid;place-items:center;color:var(--bg);font-family:var(--fd);font-size:20px}}
.mv.go .mo-m18 .ink{{animation:mo-ink 900ms var(--e-dec) both}}
.mv.go .mo-m18 .nx{{animation:mo-fade 300ms 700ms both}}
@keyframes mo-ink{{to{{clip-path:circle(140% at 70% 70%)}}}}
.mo-m18 .pg{{position:absolute;inset:22px 30px;font-size:12px;color:var(--ink2)}}

/* M19 되감기 */
.mo-m19 .ln{{stroke-dasharray:1;stroke-dashoffset:0}}
.mv.go .mo-m19 .ln{{animation:mo-unr 600ms var(--e-acc) both}}
.mv.go .mo-m19 .c2{{animation:mo-rew 600ms 200ms var(--e-std) both}}
@keyframes mo-unr{{to{{stroke-dashoffset:-1}}}}
@keyframes mo-rew{{to{{transform:translate(-60px,40px)}}}}

/* M20 토스트 — 두 선이 가운데에서 벌어짐 */
.mo-m20{{width:260px;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:12.5px}}
.mo-m20 .tl{{display:flex;align-items:center;gap:8px;width:100%}}
.mo-m20 .tl i{{flex:1;height:1px;background:linear-gradient(90deg,transparent,var(--mk))}}
.mo-m20 .tl i:last-child{{background:linear-gradient(270deg,transparent,var(--mk))}}
.mo-m20 .tl i:first-child{{transform-origin:right}}.mo-m20 .tl i:last-child{{transform-origin:left}}
.mv.go .mo-m20 .tl i{{animation:mo-scx 300ms var(--e-dec) both}}
.mv.go .mo-m20 .tx{{animation:mo-fade 300ms 120ms both}}
.mv.go .mo-m20 .bd{{animation:mo-pop 300ms both}}

/* M21 사진 현상 */
.mo-m21{{width:120px;height:150px;background:#f4f3ef;padding:7px 7px 24px;box-shadow:0 8px 18px -12px #000}}
.mo-m21 .im{{height:100%;background:radial-gradient(circle at 40% 35%,#9c9fab,#3b3d45 60%,#1f2026);}}
.mv.go .mo-m21 .im{{animation:mo-dev 900ms var(--e-dec) both}}
@keyframes mo-dev{{from{{filter:brightness(2.4) contrast(.3) sepia(.4)}}}}

/* 동작 줄이기: 끝 상태로 */
@media (prefers-reduced-motion:reduce){{.mv .stage *{{animation-delay:0s!important}}}}
body.rm .mv .stage *{{animation-delay:0s!important}}
"""


def mv(no, title, stage, dl, extra="", dark=False, btns=""):
    meta = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in dl)
    st = " dkst r-board" if dark else ""
    return (f'<div class="mv"><div class="stage{st}">{stage}{btns}<button class="rp">다시</button></div>'
            f'<div class="meta"><h5><span class="id">{no}</span>{title}{extra}</h5><dl>{meta}</dl></div></div>')


EXC = ' <span class="tag" style="position:static;margin-left:4px">규칙 예외</span>'


def demos():
    d = []
    d.append(mv("M1", "금 괘선 + 메달", f'<div class="mo-m1"><div class="h">새 문서</div><div class="ln"><i></i><span>{medal(14)}</span><i></i></div></div>',
                [("쓰임", "시트 · 확인 창 제목 아래, 토스트"), ("길이", "선 450 강조 감속 → 메달 300(+300)"), ("근거", "게임 팝업 제목 금 괘선 · 자막 틀 메달"),
                 ("줄이면", "다 그린 상태로 바로"), ("Compose", "drawLine의 끝점 Animatable + 메달 graphicsLayer scale")]))
    d.append(mv("M2", "네 갈래 별 — 새 문서", f'<div class="mo-m2"><div class="card torn">새로 만든 문서<br><b class="ser">세인트 클레어 거리</b></div><span class="s">{star4(16)}</span></div>',
                [("쓰임", "새로 만든 문서 · 받은 메모의 표식(남보라)"), ("길이", f"mech.cylinder {D('mech.cylinder')}ms, 45°→0"), ("근거", "단서판 새 단서 별"),
                 ("줄이면", "즉시 표시"), ("Compose", "spring(0.55f, 800f) scale + rotate")]))
    d.append(mv("M3", "끝 원 점선 잇기 + 방향 점 한 번", '''<svg class="mo-m3" width="320" height="200" fill="none" stroke="var(--ink2)">
<mask id="m3m"><path class="mask" pathLength="1" d="M40 150 C110 150 150 60 270 60" stroke="#fff" stroke-width="6"/></mask>
<path class="d" d="M40 150 C110 150 150 60 270 60" mask="url(#m3m)"/><circle cx="40" cy="150" r="3.5" fill="var(--sf)"/><circle class="e2" cx="270" cy="60" r="3.5" fill="var(--sf)"/>
<circle class="run" r="3" fill="var(--lk)" stroke="none"/></svg>''',
                [("쓰임", "노드 관계선을 새로 이었을 때"), ("길이", "선 450 → 끝 원 200 → 방향 점 700 한 번"), ("근거", "단서판 점선 · Shadows of Doubt 흐름 한 번(늘 흐르지 않음)"),
                 ("줄이면", "선 · 원만 바로"), ("Compose", "PathMeasure.getSegment + 점은 같은 길이 위 위치")]))
    d.append(mv("M4", "슬롯 맞물림 · 안 되는 자리", f'<div class="mo-m4"><div class="slot fr"></div><div class="card torn">동쪽 회랑</div></div>',
                [("쓰임", "노드 카드를 놓을 때 · 자기 자신과 잇기처럼 안 되는 동작"), ("길이", f"mech.detent {D('mech.detent')}ms / 되돌림 700"),
                 ("근거", "단서판 안착 · 틀리면 저장소로 되돌아감 — 붉은 번쩍임은 빼고 미끄러짐만"), ("줄이면", "즉시 제자리"), ("Compose", "Animatable(Offset) + spring, 되돌림은 놓을 때 속도 이어받기")],
                btns='<div class="mo-btns"><button data-act="ok">놓기</button><button data-act="no">안 되는 자리</button></div>'))
    d.append(mv("M5", "LS 흐름 — 빛 점 하나", '''<svg class="mo-m5" width="340" height="200" fill="none"><path class="p" d="M20 110 C80 30 150 190 220 90 S300 70 320 100" stroke-width="1"/>
<circle class="tail" r="5" fill="var(--ls)" opacity=".3"/><circle class="run" r="2.6" fill="var(--ls)"/></svg>''',
                [("쓰임", "흐름 방향을 한 번 보여 줄 때(장 → 장, 문서 → 노드로 열기)"), ("길이", "1200 표준, 한 번"), ("근거", "LS 스트림(아르젠트 스트랜드 후보 — 미확인 대응)"),
                 ("줄이면", "보이지 않음"), ("Compose", "PathMeasure 위 점 1개 + 반투명 꼬리 1개")], extra=' <span class="dim" style="font-weight:400;font-size:11px">후보</span>'))
    c = 2 * math.pi * 52
    d.append(mv("M6", "리액터 링 — 마디로 차오름", f'''<svg class="mo-m6" width="140" height="140" fill="none" style="--c:{c:.1f}"><circle class="s" cx="70" cy="70" r="52" stroke="var(--hl)" stroke-width="7" pathLength="125.6"/>
<circle class="f" cx="70" cy="70" r="52" stroke="var(--ink)" stroke-width="7" stroke-dasharray="{c:.1f} {c:.1f}"/><circle cx="70" cy="70" r="40" stroke="var(--mk)" stroke-width=".7"/>
<text x="70" y="76" text-anchor="middle" font-family="EB Garamond" font-size="18" fill="var(--ink)" stroke="none">12</text></svg>''',
                [("쓰임", "내보내기 · 파일 열기처럼 1초 넘게 걸리는 일의 진행"), ("길이", "실제 진행, 12마디 계단"), ("근거", "리액터 · 실버드립 마디 게이지(모양만, 점수 아님)"),
                 ("줄이면", "숫자만"), ("Compose", "drawArc 12번, sweep 계단")]))
    d.append(mv("M7", "천문 시계 로딩 — 13 : 8", f'<div class="mo-m7" style="color:var(--ink)">{astrolabe(220).replace("<svg", "<svg style=\"width:170px;height:170px\"", 1)}</div>',
                [("쓰임", "오래 걸리는 로딩(1초 미만은 표시 없음)"), ("길이", "안쪽 고리 2600 · 바늘 1600, 두세 바퀴만"), ("근거", "메인 메뉴 천문 시계 문자판 · 오러리 13:8"),
                 ("줄이면", "정지 그림"), ("Compose", "rememberInfiniteTransition 대신 진행 중에만 도는 Animatable")]))
    d.append(mv("M8", "막이 걷힘 — 프로젝트 열기", '<div class="mo-m8"><div class="tt"><div class="cap" style="text-align:center">제1장</div><div class="fd" style="font-size:26px">은빛 궁전의 밤</div></div><span class="cu l"></span><span class="cu r"></span></div>',
                [("쓰임", "홈 「열기」 → 개요(지금의 모래시계 녹음 다음 단계 후보)"), ("길이", "stage.hold 120 → curtain.open 900 무대 곡선"), ("근거", "배너 「A New Curtain Rises」 · 극장 은유"),
                 ("줄이면", "교차 페이드 150"), ("Compose", "두 Box의 translationX, CubicBezierEasing(.65,0,.35,1)")]))
    d.append(mv("M9", "관찰 — 탈색 + 금 호", '''<div class="mo-m9"><span class="it" style="left:8px;top:10px">마거릿</span><span class="it hit" style="left:120px;top:20px">은 식기</span><span class="it" style="left:30px;top:70px">동쪽 회랑</span>
<span class="it" style="left:160px;top:110px">왕립 감찰원</span><span class="it" style="left:10px;top:130px">연회장</span>
<svg width="40" height="40" fill="none"><circle cx="20" cy="20" r="3" fill="var(--ink)"/><circle cx="20" cy="20" r="14" stroke="var(--hl)"/><circle class="arc" cx="20" cy="20" r="14" stroke="var(--mk)" stroke-width="2" pathLength="1" transform="rotate(-90 20 20)"/></svg></div>''',
                [("쓰임", "찾기를 열 때 — 일치 항목만 먹으로 남음"), ("길이", "탈색 450 + 호 800"), ("근거", "관찰 모드: 어두워짐 · 흐림 · 가운데 고리 · 금색 호(출시판 글 근거)"),
                 ("줄이면", "탈색만 바로"), ("Compose", "ColorMatrix saturation + drawArc sweep")]))
    shards = "".join(f'<i style="left:{x}px;top:{y}px;--x:{dx}px;--y:{dy}px;--r:{r}deg"></i>' for x, y, dx, dy, r in
                     [(10, 10, -60, -40, 40), (60, 8, 20, -70, -30), (90, 30, 70, -20, 60), (20, 50, -70, 30, -50), (70, 60, 40, 60, 20), (40, 30, -10, 70, 80), (95, 62, 80, 40, -70)])
    d.append(mv("M10", "기억 금고 — 조각이 모여 카드", f'<div class="mo-m10">{shards}<div class="card">되돌린 문서</div></div>',
                [("쓰임", "보관한 문서 되돌리기 · 조사 노트 메모를 프로젝트로 보냄"), ("길이", "600 강조 감속 → 카드 300"), ("근거", "기억 금고의 떠 있는 종이 · 은 조각"),
                 ("줄이면", "카드만 페이드"), ("Compose", "조각 6–8개 graphicsLayer, 한 번")], dark=True))
    d.append(mv("M11", "실린더 — 한 칸씩 딸깍", f'<div class="mo-m11" style="color:var(--ink)">{cylinder(80).replace("<svg", "<svg style=\"width:110px;height:110px\"", 1)}</div>',
                [("쓰임", "홈에서 프로젝트를 한 칸 넘길 때 받침 다이얼(선화)"), ("길이", f"mech.cylinder {D('mech.cylinder')}ms × 칸, 8° 넘침"), ("근거", "뽑기 시작 = 리볼버 실린더를 위로 쓸어 돌림(모양만, 뽑기는 범위 밖)"),
                 ("줄이면", "즉시 다음 칸"), ("Compose", "rotation에 spring(0.55f, 800f), 손을 떼면 속도 이어받기")]))
    gl = [("polygon(0 0,55% 0,40% 45%,0 60%)", -40, -30, -25), ("polygon(55% 0,100% 0,100% 40%,40% 45%)", 40, -35, 30), ("polygon(0 60%,40% 45%,50% 100%,0 100%)", -35, 40, 20),
          ("polygon(40% 45%,100% 40%,100% 100%,50% 100%)", 45, 35, -35)]
    glass = "".join(f'<i style="--c:{c_};--x:{x}px;--y:{y}px;--r:{r}deg"></i>' for c_, x, y, r in gl)
    d.append(mv("M12", "유리 깨짐", f'<div class="mo-m12"><div class="under">사건 해결</div>{glass}</div>',
                [("쓰임", "쓰지 않는 것을 권함 — 큰 연출 「사건 해결」 후보로만"), ("길이", "900 강조 가속"), ("근거", "뽑기 결과 공개의 유리 깨짐"),
                 ("줄이면", "없음"), ("문제", "깨짐 · 날카로움은 조사(bioshock 16.3)에서도 피하기로 분류")], extra=EXC, dark=True))
    d.append(mv("M13", "깃펜 필기 — 이름이 적힘", f'<div class="mo-m13"><span class="w">은빛 궁전의 밤</span><span class="q">{quill(28)}</span></div>',
                [("쓰임", "새 프로젝트 이름 · 장 제목이 처음 나타날 때(한 번)"), ("길이", "글자 수 × 200, 계단"), ("근거", "오프닝 동화책 깃펜 필기"),
                 ("줄이면", "다 적힌 상태"), ("Compose", "drawText clipRect 너비를 글자 단위 계단")]))
    d.append(mv("M14", "덩굴 자람", f'<div class="mo-m14">{vine(200, 90)}</div>',
                [("쓰임", "빈 화면 · 표지 모서리 장식이 처음 그려질 때"), ("길이", "paper.draw 900(길이 비례)"), ("근거", "아르누보 비대칭 S 덩굴(장식 조사)"),
                 ("줄이면", "다 그린 상태"), ("Compose", "PathMeasure.getSegment(0, len × t)")]))
    ticks = "".join(f'<path d="M{90 + 70 * math.cos(math.radians(a)):.1f} {90 + 70 * math.sin(math.radians(a)):.1f}L{90 + (64 if i % 2 else 60) * math.cos(math.radians(a)):.1f} {90 + (64 if i % 2 else 60) * math.sin(math.radians(a)):.1f}"/>'
                    for i, a in enumerate(range(-170, 11, 18)))
    d.append(mv("M15", "바늘 — 감쇠 ζ0.8", f'''<svg class="mo-m15" width="180" height="110" fill="none" stroke="var(--ink)" stroke-width="1"><path d="M20 90 A70 70 0 0 1 160 90" stroke="var(--hl)"/>{ticks}
<g class="nd"><path d="M90 90 L90 34" stroke-width="1.6"/><circle cx="90" cy="90" r="4" fill="var(--ink)"/></g></svg>''',
                [("쓰임", "값이 바뀌는 표시(글자 크기 · 연결 줄 두께 미리보기)"), ("길이", f"mech.gauge {D('mech.gauge')}ms, 넘침 약 1.5%"), ("근거", "압력계 바늘 ζ0.7–0.8(장식 조사) — 낡은 계기 흔들림은 쓰지 않음"),
                 ("줄이면", "즉시"), ("Compose", "spring(0.8f, 300f) rotation")]))
    d.append(mv("M16", "종이 확인 창 펼침", '<div class="mo-m16"><div class="a"><b>문서를 지울까요?</b></div><div class="b">「동쪽 회랑」을 지워요. 되돌릴 수 없어요.<div style="text-align:right;margin-top:8px;color:var(--cr)">지우기</div></div></div>',
                [("쓰임", "확인 창 열기"), ("길이", f"paper.flip {D('paper.flip')}ms ζ0.85"), ("근거", "리버스:1999 접힌 종이 대화 상자"),
                 ("줄이면", "교차 페이드 150"), ("Compose", "두 반쪽 graphicsLayer rotationX, cameraDistance")]))
    d.append(mv("M17", "액체 은 방울 합쳐짐", '''<svg class="mo-m17" width="300" height="180"><defs><filter id="goo"><feGaussianBlur stdDeviation="8"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 20 -9"/></filter>
<linearGradient id="slv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8e9ee"/><stop offset=".5" stop-color="#9da1ad"/><stop offset="1" stop-color="#d4d6dd"/></linearGradient></defs>
<g filter="url(#goo)" fill="url(#slv)"><circle class="bl b1" cx="130" cy="90" r="30"/><circle class="bl b2" cx="170" cy="92" r="24"/></g></svg>''',
                [("쓰임", "쓰지 않는 것을 권함 — 화면 효과 「수은 막」 전환 안에서만"), ("길이", f"liquid.merge {D('liquid.merge')}ms + 500"), ("근거", "게임스컴 트레일러: 실버리움이 깨지며 은 방울이 흩어지고 화면을 덮음"),
                 ("줄이면", "없음"), ("조용한 변형", "M18 먹 번짐 · 등고선 먹선")], extra=EXC, dark=True))
    d.append(mv("M18", "먹 번짐 — 장 넘기기", '<div class="mo-m18"><div class="pg">제1장 · 연회<br>…자물쇠는 처음부터 잠겨 있었습니다.</div><div class="ink"></div><div class="nx">제2장</div></div>',
                [("쓰임", "장 넘기기 · 프로젝트 열기(M17의 조용한 형태)"), ("길이", "liquid.flood 900 강조 감속"), ("근거", "은이 화면을 덮는 장면 전환을 먹으로 번역"),
                 ("줄이면", "교차 페이드 150"), ("Compose", "clipPath 원 반지름 Animatable — 작은 면적부터")]))
    d.append(mv("M19", "되감기 — 실행 취소", '''<svg class="mo-m19" width="300" height="190" fill="none" stroke="var(--ink2)"><path class="ln" pathLength="1" d="M70 130 L190 70" stroke-dasharray="1"/>
<rect x="30" y="112" width="80" height="40" fill="var(--pp)" stroke="none"/><g class="c2"><rect x="170" y="50" width="80" height="40" fill="var(--pp)" stroke="none"/></g></svg>''',
                [("쓰임", "실행 취소: 이은 선이 끝에서 시작점으로 감겨 들어가고 옮긴 카드가 지나온 길을 거꾸로"), ("길이", "600"), ("근거", "되감기 은유(고스트 트릭 · 오브라 딘 · 사고 공간 재현)"),
                 ("줄이면", "즉시 이전 상태"), ("Compose", "같은 Animatable을 반대로 animateTo")]))
    d.append(mv("M20", "토스트 — 두 선 사이", f'<div class="mo-m20"><div class="tl"><i></i><span class="badge-dia bd"></span><i></i></div><div class="tx">저장했어요</div></div>',
                [("쓰임", "저장 · 보냄 같은 짧은 알림(여럿이면 하나로 합침)"), ("길이", "선 300 + 글 300"), ("근거", "게임 토스트 · 「Key Deduction Complete」 띠"),
                 ("줄이면", "페이드만"), ("Compose", "scaleX 두 선 + 글 alpha")]))
    d.append(mv("M21", "사진 현상", '<div class="mo-m21"><div class="im"></div></div>',
                [("쓰임", "표지 · 프로필 사진을 고른 직후 한 번"), ("길이", "paper.develop 900"), ("근거", "단서판 흰 테 사진 카드 + 현상(효과 E17)"),
                 ("줄이면", "투명도 300"), ("Compose", "ColorMatrix 밝기 · 대비 보간")]))
    return "".join(d)


SECTIONS = [{
    "id": "motion", "nav": "모션",
    "html": f"""<section class="sec" id="motion"><h2><span class="no">08</span>모션 · 시각 효과</h2>
<p class="lede">지금 앱의 길이 사다리 150 · 300 · 450 · 900ms를 그대로 두고, <b>성격(기계 · 액체 · 종이 · 무대)마다 감쇠비만 다른</b> 스프링을 얹는다. 길이 사다리는 Compose 기본 강성과 거의 맞물린다(Medium ≈162 · MediumLow ≈314 · Low ≈444 · VeryLow ≈889ms). 늘 도는 움직임은 두지 않고, 한 화면에 큰 움직임은 하나.</p>
<div class="note"><b>원칙</b> · 누를 때 한 번 · 큰 연출은 드물게, 건너뛸 수 있게 · 밝기 깜빡임 금지(WCAG 2.3.1) — 필름 느낌은 위치 흔들림으로 · 넘침 15% 넘는 토큰은 한 화면에 하나 · 동작 줄이기면 교차 페이드나 끝 상태로. 새 곡선은 무대용 <code>cubic-bezier(.65,0,.35,1)</code> 하나만 후보.</div>
<h3>토큰</h3>
<p class="d">곡선 칸에 마우스를 올리면 그 토큰으로 점이 움직인다. 스프링 값은 이 페이지가 직접 시뮬레이션해 CSS <code>linear()</code>로 바꾼 것 — Compose <code>spring(dampingRatio, stiffness)</code>와 같은 모양. ms는 <b>목표의 ±0.8% 안에 들고 속도가 거의 0이 된 때</b>까지(꼬리 포함)라서, 조사 문서의 「안착」 값(±2% 기준, 예: mech.tick ≈153)보다 길다. 길이 칸(150 · 300 …)은 사다리 자리이고 실제 길이는 스프링이 정한다.</p>
<table class="t"><tr><th>성격</th><th>이름</th><th>값</th><th>곡선</th><th>쓰임</th><th>동작 줄이기</th></tr>{''.join(rows)}</table>
<h3>데모 21개</h3>
<p class="d">화면에 들어오면 한 번 재생, 「다시」로 되풀이. 위 막대 「동작 줄이기」를 켜면 줄인 결과를 본다. 「규칙 예외」 표시는 넓은 은빛 · 깨짐처럼 시안 A 규칙과 부딪히는 것 — 비교용으로만 둔다.</p>
<div class="mvwrap">{demos()}</div>
<h3>화면별 모션 배정(제안)</h3>
<table class="t"><tr><th>화면</th><th>평소</th><th>드문 순간</th></tr>
<tr><td>홈</td><td>M11 실린더 한 칸(넘기기) · 모래시계 모래만</td><td>M8 막이 걷힘 또는 지금의 모래시계 녹음(열기)</td></tr>
<tr><td>서재 · 개요</td><td>stage.stagger 목록 등장 · M2 새 문서 별</td><td>M10 보관에서 되돌리기</td></tr>
<tr><td>원고</td><td>글은 페이드로만(선리스 스카이) · 새 블록은 아래에서 밀어 올림</td><td>M18 먹 번짐 장 넘기기 · M13 장 제목 필기</td></tr>
<tr><td>노드</td><td>M4 맞물림 · M3 잇기 · M19 되감기</td><td>M5 흐름 점 한 번</td></tr>
<tr><td>위키</td><td>M21 사진 현상 · 링크는 오른쪽에서 들어오고 뒤로는 왼쪽으로</td><td>M14 덩굴(머리 장식이 있는 무대만)</td></tr>
<tr><td>시스템</td><td>M20 토스트 · M16 확인 창 · M9 찾기</td><td>M6 내보내기 진행 · M7 긴 로딩</td></tr></table>
</section>"""}]
