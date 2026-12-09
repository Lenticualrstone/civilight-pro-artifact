"""(가) 배경 블러 · 초점(규칙 안)과 (나) 서리유리 면(규칙 예외)을 같은 화면 · 같은 상황으로 나란히.

- 장면 셋: 서재 위 확인 창 · 조사 수첩 위 시트 · 추리 보드 위 노드 시트. 휴대폰마다 같은 뒤 화면(screens.py의 「가」).
- (가): 뒤 화면 전체가 흐려지고(16dp) 먹 스크림 32%(M3 ScrimTokens.ContainerOpacity), 앞 면은 불투명 종이(surface).
  API 31 미만 · 배터리 절약 · 교차 창 블러 꺼짐이면 흐림 없이 스크림 40%(AOSP window-blurs 예제의 dim 0.1 → 0.4 대체).
- (나): 뒤 화면은 선명, 패널이 반투명(surface 58%) + backdrop-filter. 브리프 0절 6(글래스 금지)을 넘는다 → (규칙 예외).
- 대비(WCAG)는 토큰 색을 알파 합성해 여기서 계산한다(가장 나쁜 뒤 색 기준).
"""
from base import L, D, ic, phone, star4
from screens import lib_ga, nt_ga, bd_ga, ov_ga

# 시안 폰은 380dp를 300px로 줄여 그린다 → 1dp = 0.79px
DP = 300 / 380
BLUR_DP = 16
GLASS_A0, GLASS_B0 = 0.58, 18  # 5판 서리유리 — 사용자(2026-12-09): 「너무 안 비치는 게 문제」(6판은 이 말을 거꾸로 읽어 88%로 올렸다가 7판에서 되돌림)
# 7판 서리유리 세기 셋(캡슐바) — (키, 이름, 종이 비율, 흐림 px, 채도, 밝기). 글자 대비는 글자 뒤 종이색 halo로 지킨다(HALO)
GLASS_LV = [("strong", "강하게", 0.44, 10, 1.2, 1.04), ("mid", "적당히", 0.34, 6, 1.15, 1.02), ("weak", "약하게", 0.24, 4, 1.1, 1.0)]
GLASS_DEF = "mid"   # 처음 값 제안(사용자가 고름)
GLASS_A, GLASS_B = 0.34, 6    # = 적당히(CSS 기본값)
HALO = 0.85   # 글자 둘레에 종이색이 85% 깔린 것으로 계산(text-shadow 네 겹의 근사)

EZ_STD, EZ_EMD, EZ_EMA = "cubic-bezier(.2,0,0,1)", "cubic-bezier(.05,.7,.1,1)", "cubic-bezier(.3,0,.8,.15)"


# ───────── 앞 면(창 · 시트) ─────────
def dlg_lib():
    return ('<div class="fdlg" role="presentation"><b class="serif">「유리등 항로」를 보관할까요?</b>'
            '<p>보관한 프로젝트는 「보관」 탭에서 다시 꺼낼 수 있어요.</p>'
            '<div class="fbt"><span class="tbtn">취소</span><span class="btn ink sm">보관</span></div></div>')


def sht_note():
    return ('<div class="fsht" style="height:318px"><span class="grip"></span><div class="fsh-h"><b>단서 적기</b><small class="meta">조사 수첩</small></div>'
            '<div class="ffld"><small>제목</small><b>등대선의 두 번째 렌즈</b></div>'
            '<div class="ffld tall"><small>내용</small><span>렌즈실 아래에 작은 렌즈가 하나 더 있다. 「여름별」 설계도에는 없는 자리.</span></div>'
            f'<div class="fbt"><span class="tbtn">{ic("nodes", 15)}추리 보드에 올리기</span><span class="btn ink sm">저장</span></div></div>')


def sht_node():
    rows = "".join(f'<div class="flr"><span class="lic">{ic("person", 14)}</span><span>{n}</span><small style="color:var(--link)">{r}</small></div>'
                   for n, r in (("무진", "스승"), ("여울", "어머니")))
    return ('<div class="fsht" style="height:290px"><span class="grip"></span>'
            f'<div class="fsh-h"><small class="sub">{ic("person", 12)} 인물</small></div><b class="serif" style="font-size:19px;display:block">하늬</b>'
            '<small class="meta" style="display:block;margin-bottom:6px">견습 항해사 · 「여름별」</small>'
            f'<div class="ngrp" style="padding-top:4px">이어진 단서 2</div>{rows}'
            f'<div class="fbt"><span class="tbtn">{ic("undo", 15)}선 되돌리기</span><span class="btn ink sm">문서 열기</span></div></div>')


SCENES = [
    ("lib", "서재 위 확인 창", "프로젝트를 보관할 때 — 창(dialog)", lib_ga, dlg_lib,
     "창은 가운데에서 0.94배 → 1배 + 페이드. 뒤 서재 전체가 흐려져 「지금은 이 질문만」이 된다."),
    ("note", "조사 수첩 위 시트", "단서를 새로 적을 때 — 아래 시트", nt_ga, sht_note,
     "시트가 아래에서 올라오고 뒤 수첩 목록이 흐려진다. 흐린 목록은 「어디서 열었는지」만 남긴다."),
    ("board", "추리 보드 위 노드 시트", "노드를 눌렀을 때 — 아래 시트", bd_ga, sht_node,
     "고른 노드 「하늬」의 시트. 뒤 보드의 선 · 카드는 흐린 형태로만 보인다."),
]


def fz_phone(sid, base, front, theme, kind):
    """kind: ga(배경 블러) · na(서리유리)."""
    cls = f"{theme} fz open sc-{sid} {'gls' if kind == 'na' else 'bl'}"
    inner = f'<div class="bgl">{base()}</div><div class="scrm"></div>{front()}'
    return phone(inner, cls)


def scenes_html():
    out = []
    for sid, name, when, base, front, note in SCENES:
        cols = ""
        for kind, theme, lab in (("ga", "lt", "(가) 배경 블러 · 라이트"), ("ga", "dk", "(가) 배경 블러 · 다크"),
                                 ("na", "lt", "(나) 서리유리 면 · 라이트"), ("na", "dk", "(나) 서리유리 면 · 다크")):
            rx = ' <span class="rx">(규칙 예외)</span>' if kind == "na" else ""
            cols += f'<figure class="fzf">{fz_phone(sid, base, front, theme, kind)}<figcaption>{lab}{rx}</figcaption></figure>'
        btns = (f'<button type="button" class="play main" data-fz="{sid}" data-act="replay">{ic("motion", 14)}다시 열기</button>'
                f'<button type="button" class="play" data-fz="{sid}" data-act="toggle">닫기 / 열기</button>'
                f'<button type="button" class="play" data-fz="{sid}" data-act="fb" aria-pressed="false">(가) API 31 미만 · 배터리 절약</button>')
        out.append(f'<div class="scr fzs" id="f-{sid}"><div class="scrh"><h3>{name}</h3><small>{when}</small></div>'
                   f'<div class="btns" style="margin-bottom:10px">{btns}</div><div class="vrow">{cols}</div><p class="note" style="margin:6px 0 0">{note}</p></div>')
    return "".join(out)


# ───────── 초점 이동(rack focus) 데모 둘 ─────────
def rack_html():
    a = phone(f'<div class="rkA">{lib_ga()}</div><div class="rkB">{ov_ga()}</div>', "lt rk")
    b_inner = f'<div class="bgl">{bd_ga()}</div>'
    b = phone(b_inner, "lt fcs")
    return (f'<div class="extra" style="gap:28px">'
            f'<figure><div class="btns" style="margin-bottom:8px"><button type="button" class="play main" data-rk="1">{ic("motion", 14)}서재 → 개요로</button></div>{a}'
            '<figcaption>화면 전환의 초점 맞춤 — 나가는 서재가 흐려지며 사라지고(110ms 강조 가속), 들어오는 개요가 흐림 6dp → 0으로 맺힘(220ms 강조 감속, 지연 60)</figcaption></figure>'
            f'<figure><div class="btns" style="margin-bottom:8px"><button type="button" class="play main" data-fc="1">{ic("motion", 14)}고른 카드에 초점</button></div>{b}'
            '<figcaption>추리 보드 — 고른 「하늬」만 선명, 나머지 카드는 2dp 흐림(300ms 표준). M4 「이어진 단서 밝히기」에 겹쳐 쓸 수 있는 선택지</figcaption></figure></div>')


# ───────── 값 표 ─────────
SPEC = [
    ("뒤 화면 흐림", f"0 → {BLUR_DP}dp", "200ms · 표준", "150ms · 표준", "바로 끝 값(움직이지 않음)", "흐림 없음"),
    ("스크림(먹 `scrim`)", "0 → 32%", "200ms · 표준", "150ms · 표준", "150ms 페이드", "0 → 40%"),
    ("시트", "아래 → 제자리", "200ms · 강조 감속", "150ms · 강조 가속", "150ms 페이드(이동 없음)", "같음"),
    ("창", "0.94배 → 1배 + 페이드", "200ms · 강조 감속", "150ms · 강조 가속", "150ms 페이드(크기 변화 없음)", "같음"),
    ("앞 면", "불투명 종이 `surface`", "—", "—", "—", "같음"),
    ("화면 전환 초점", "나감 0 → 6dp · 들어옴 6dp → 0", "들어옴 220ms · 강조 감속(지연 60)", "나감 110ms · 강조 가속", "150ms 교차 페이드", "흐림 없이 교차 페이드"),
]


def spec_html():
    rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="n">{c}</td><td class="n">{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in SPEC)
    return ('<div class="scroll"><table class="mt"><thead><tr><th>요소</th><th>값</th><th>열 때</th><th>닫을 때</th><th>동작 줄이기</th><th>API 31 미만 · 배터리 절약</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


COMPOSE = """// 뒤 화면 — Modifier.blur는 API 31 미만에서 무시된다(공식 문서) → 그때는 스크림을 40%로
val canBlur = Build.VERSION.SDK_INT >= 31 && crossWindowBlurOn   // WindowManager.isCrossWindowBlurEnabled + 리스너
val p by animateFloatAsState(if (open) 1f else 0f,
    if (open) tween(200, easing = CvMotion.Standard) else tween(150, easing = CvMotion.Standard))
Box(Modifier.fillMaxSize()
    .graphicsLayer { if (canBlur && p > 0f) renderEffect = BlurEffect(16.dp.toPx() * p, 16.dp.toPx() * p, TileMode.Decal) }) {
    LibraryScreen()
}
Box(Modifier.fillMaxSize().drawBehind { drawRect(scrim, alpha = (if (canBlur) .32f else .40f) * p) })
// 시트 · 창은 따로 스크림을 그리지 않는다
ModalBottomSheet(onDismissRequest = …, scrimColor = Color.Transparent, containerColor = MaterialTheme.colorScheme.surface) { … }
// 창(Dialog)은 별도 창이라 창 블러가 더 가볍다: window.setBackgroundBlurRadius / attributes.blurBehindRadius (API 31, FLAG_BLUR_BEHIND)
// 동작 줄이기(ANIMATOR_DURATION_SCALE == 0): p를 바로 1로, 시트 · 창은 fadeIn(tween(150))만"""


# ───────── 서리유리 대비(WCAG) ─────────
def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def _mix(a, b, t):
    """a를 t, b를 1-t로 섞은 sRGB 색(브라우저 color-mix(in srgb)와 같은 방식)."""
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * t + int(b[i:i + 2], 16) * (1 - t)):02x}" for i in (0, 2, 4))


def _cr(x, y):
    l1, l2 = sorted((_lum(x), _lum(y)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


BACKS = [("bg", "바탕"), ("surf", "카드 면"), ("sc", "표지 · 칩 면"), ("prim", "넓은 주 단추 면(+ · 이어 쓰기)")]
TEXTS = [("ink", "제목 · 본문"), ("ink2", "보조 글자"), ("meta", "메타")]


def contrast_rows():
    """패널 색 = 종이 A + (뒤 색 위 스크림 10%) (1−A). 흐림은 평균 색을 거의 바꾸지 않으므로 넓은 단색 뒤를 가장 나쁜 경우로 본다."""
    rows = []
    for mode, m in (("라이트", L), ("다크", D)):
        ref = {t: _cr(m[t], m["surf"]) for t, _ in TEXTS}
        rows.append((mode, "(가) 불투명 종이", m["surf"], ref))
        sets = [(GLASS_A0, "5판 58%", "meta", 0)] + [(a, f"7판 {n} {round(a * 100)}% · 글자 halo · 메타는 보조색", "ink2", HALO) for _, n, a, *_ in GLASS_LV]
        for a, lab, mt, h in sets:
            for k, name in BACKS:
                panel = _mix(m["surf"], _mix(m["shc"], m[k], .10), a)
                near = _mix(m["surf"], panel, h)   # 글자 바로 뒤(halo가 있으면 종이색 쪽으로)
                rows.append((mode, f"(나) {lab} · 뒤 = {name}", panel, {t: _cr(m[mt if t == "meta" else t], near) for t, _ in TEXTS}))
    return rows


def min_by_alpha(a, halo=0.0, meta_as="meta"):
    """알파 하나에서 글자 역할마다 가장 낮은 대비(라이트 · 다크 · 모든 뒤). halo = 글자 둘레 종이색 비율, meta_as = 메타 자리에 쓰는 색."""
    def near(m, k):
        p = _mix(m["surf"], _mix(m["shc"], m[k], .10), a)
        return _mix(m["surf"], p, halo)
    return {t: min(_cr(m[meta_as if t == "meta" else t], near(m, k)) for m in (L, D) for k, _ in BACKS) for t, _ in TEXTS}


def contrast_html():
    body = ""
    for mode, where, panel, cr in contrast_rows():
        cells = "".join(f'<td class="n{" bad" if v < 4.5 else ""}">{v:.2f}{" ✕" if v < 4.5 else ""}</td>' for v in cr.values())
        body += f'<tr><td>{mode}</td><td>{where}</td><td class="n"><span class="sw" style="background:{panel}"></span>{panel}</td>{cells}</tr>'
    head = "".join(f"<th>{n}</th>" for _, n in TEXTS)
    # 합성한 패널 색(토큰 밖 값)을 보여 주는 표라 규칙 예외 블록으로 감싼다
    return ('<!--rx:begin--><div class="scroll"><table class="mt" style="min-width:640px"><thead><tr><th>테마</th><th>패널 뒤</th><th>패널 색(합성)</th>'
            f'{head}</tr></thead><tbody>{body}</tbody></table></div><!--rx:end-->')


def contrast_md():
    """README용 표."""
    out = ["| 테마 | 패널 뒤 | 패널 색(합성) | 제목 · 본문 | 보조 글자 | 메타 |", "| --- | --- | --- | --- | --- | --- |"]
    for mode, where, panel, cr in contrast_rows():
        out.append(f"| {mode} | {where} | `{panel}` | " + " | ".join(f"{v:.2f}" + (" ✕" if v < 4.5 else "") for v in cr.values()) + " |")
    return "\n".join(out)


CSS = """
/* ─── (가) 배경 블러 · (나) 서리유리 ─── */
.fzf{margin:0;display:grid;gap:6px;flex:none}
.fzf figcaption,.extra figcaption{font-size:12.5px;color:var(--ink2);max-width:300px}
.rx{font-size:12px;font-weight:600;color:var(--ink2);white-space:nowrap}
.ph.fz{--bl:__BL__px}
.fz .bgl,.rk .rkA,.rk .rkB,.fcs .bgl{position:absolute;inset:0;display:flex;flex-direction:column}
.fz .bgl{transition:filter 150ms __STD__}
.fz.bl.open .bgl{filter:blur(var(--bl));transition:filter 200ms __STD__}
.fz .scrm{position:absolute;inset:0;pointer-events:none;background:color-mix(in srgb,var(--shc) 32%,transparent);opacity:0;transition:opacity 150ms __STD__}
.fz.open .scrm{opacity:1;transition:opacity 200ms __STD__}
.fz.fb .bgl{filter:none!important}
.fz.fb .scrm{background:color-mix(in srgb,var(--shc) 40%,transparent)}
.fz.gls .scrm{background:color-mix(in srgb,var(--shc) 10%,transparent)}
.fz.gls .meta,.fz.gls small.meta{color:var(--ink2)}   /* 서리유리 위 메타 글자는 보조 글자색 — 반투명이면 메타는 어느 알파에서도 4.5 미달 */
/* 7판: 서리유리 세기 셋 — 종이 비율 · 흐림 · 채도 · 밝기 */
.fz[data-gl=strong]{--ga:44%;--gb:10px;--gs:1.2;--gl:1.04}
.fz[data-gl=mid]{--ga:34%;--gb:6px;--gs:1.15;--gl:1.02}
.fz[data-gl=weak]{--ga:24%;--gb:4px;--gs:1.1;--gl:1}
/* 7판: 글자 뒤 은은한 종이색 halo — 면에 걸면 모든 글자가 물려받음. 뒤가 비쳐도 글자 둘레만 종이색으로 받쳐 대비를 지킴(먹 단추 안 글자는 제외) */
.fz.gls .fsht,.fz.gls .fdlg{text-shadow:0 0 1px var(--surf),0 0 2px var(--surf),0 0 4px var(--surf),0 0 8px color-mix(in srgb,var(--surf) 70%,transparent)}
.fz.gls .btn,.fz.gls .btn *,.fz.gls .on,.fz.gls .on *{text-shadow:none!important}
.fsht{position:absolute;left:0;right:0;bottom:0;background:var(--surf);border-radius:22px 22px 0 0;padding:6px 18px 22px;display:flex;flex-direction:column;gap:8px;
 box-shadow:0 0 0 1px color-mix(in srgb,var(--line) 70%,transparent),0 -8px 20px -14px color-mix(in srgb,var(--shc) 50%,transparent);transform:translateY(106%);transition:transform 150ms __EMA__}
.fz.open .fsht{transform:none;transition:transform 200ms __EMD__}
.fsht .grip{margin:2px auto 6px;flex:none;height:4px}
.fsh-h{display:flex;justify-content:space-between;align-items:baseline}
.fsh-h b{font-size:15px}
.fsht .sub{display:inline-flex;gap:4px;align-items:center}
.ffld{border:1px solid var(--line2);border-radius:12px;padding:6px 12px;display:flex;flex-direction:column;gap:1px}
.ffld small{font-size:10.5px;color:var(--ink2)}
.ffld b{font-size:13.5px}
.ffld span{font-size:12.5px;line-height:1.5}
.ffld.tall{min-height:82px}
.fbt{display:flex;justify-content:flex-end;align-items:center;gap:6px;margin-top:auto}
.tbtn{display:inline-flex;align-items:center;gap:5px;height:32px;padding:0 10px;border-radius:999px;font-size:12px;font-weight:600;color:var(--ink)}
.flr{display:flex;align-items:center;gap:10px;min-height:40px;border-bottom:1px solid var(--line);font-size:13px}
.flr small{margin-left:auto;font-size:12px}
.fdlg{position:absolute;left:22px;right:22px;top:50%;background:var(--surf);border-radius:24px;padding:20px 18px 14px;display:flex;flex-direction:column;gap:8px;
 box-shadow:0 0 0 1px color-mix(in srgb,var(--line) 70%,transparent),0 12px 28px -16px color-mix(in srgb,var(--shc) 55%,transparent);opacity:0;transform:translateY(-50%) scale(.94);transition:opacity 150ms __EMA__,transform 150ms __EMA__}
.fz.open .fdlg{opacity:1;transform:translateY(-50%);transition:opacity 200ms __EMD__,transform 200ms __EMD__}
.fdlg b{font-size:15.5px;line-height:1.4;word-break:keep-all}
.fdlg p{margin:0;font-size:12.5px;color:var(--ink2)}
.fdlg .fbt{margin-top:8px}
/* (나) 서리유리 면 — (규칙 예외: 브리프 0절 6 글래스 금지) */
.fz.gls .fsht,.fz.gls .fdlg{background:color-mix(in srgb,var(--surf) var(--ga,__GA__%),transparent);-webkit-backdrop-filter:blur(var(--gb,__GB__px)) saturate(var(--gs,1.15)) brightness(var(--gl,1.04));backdrop-filter:blur(var(--gb,__GB__px)) saturate(var(--gs,1.15)) brightness(var(--gl,1.04));
 box-shadow:inset 0 1px 0 var(--ghl,color-mix(in srgb,var(--surf) 90%,transparent)),inset 0 0 0 1px color-mix(in srgb,var(--surf) 35%,transparent),0 12px 28px -16px color-mix(in srgb,var(--shc) 45%,transparent)}
/* 다크: 위 가장자리 빛은 글자색을 옅게 */
.dk .fz.gls,.dk.fz.gls{--ghl:color-mix(in srgb,var(--ink) 24%,transparent)}
/* 잡음 2%(Fluent Acrylic 레시피) — 넓은 반투명 면의 띠 무늬를 가림 */
.fz.gls .fsht::after,.fz.gls .fdlg::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:var(--gn,.02);
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)'/%3E%3C/svg%3E")}
.fz.gls .ffld{background:color-mix(in srgb,var(--surf) 30%,transparent)}
.fz.old58{--ga:58%;--gb:18px;--gs:1.6;--gl:1;--gn:0}
.fz.old58 .fsht,.fz.old58 .fdlg{text-shadow:none}
.fz.old58 .meta{color:var(--meta)}
/* 화면 전환 초점 */
.rk .rkB{opacity:0}
.rk.go .rkA{animation:rkOut 110ms __EMA__ both}
.rk.go .rkB{animation:rkIn 220ms __EMD__ 60ms both}
@keyframes rkOut{to{opacity:0;filter:blur(__RB__px)}}
@keyframes rkIn{from{opacity:0;filter:blur(__RB__px)}to{opacity:1;filter:none}}
.fcs .board .nc,.fcs .board .slot{transition:filter 300ms __STD__,opacity 300ms __STD__}
.fcs.on .board .nc:not(.sel),.fcs.on .board .slot{filter:blur(__FB__px)}
.fcs.on .board .nc.dim{opacity:.35}
/* 동작 줄이기: 흐림은 바로, 면은 150ms 페이드만 */
body.rm .fz .bgl,body.rm .fz.bl.open .bgl{transition:none}
body.rm .fz .fsht,body.rm .fz.open .fsht{transform:none;opacity:0;transition:opacity 150ms linear}
body.rm .fz.open .fsht{opacity:1}
body.rm .fz .fdlg,body.rm .fz.open .fdlg{transform:translateY(-50%);transition:opacity 150ms linear}
body.rm .rk.go .rkA{animation:rkOutR 150ms linear both}body.rm .rk.go .rkB{animation:rkInR 150ms linear both}
body.rm .fcs .board .nc,body.rm .fcs .board .slot{transition:none}
@keyframes rkOutR{to{opacity:0}}@keyframes rkInR{from{opacity:0}to{opacity:1}}
@media (prefers-reduced-motion:reduce){.fz .bgl,.fz.bl.open .bgl{transition:none}.fz .fsht,.fz.open .fsht{transform:none;opacity:0;transition:opacity 150ms linear}.fz.open .fsht{opacity:1}
 .fz .fdlg,.fz.open .fdlg{transform:translateY(-50%);transition:opacity 150ms linear}.rk.go .rkA{animation:rkOutR 150ms linear both}.rk.go .rkB{animation:rkInR 150ms linear both}}
td.bad{color:var(--ink);font-weight:700;text-decoration:underline;text-decoration-color:var(--acc);text-underline-offset:3px}
.sw{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:6px;box-shadow:0 0 0 1px var(--line2)}
pre.cm{background:var(--surf);border:1px solid var(--line);border-radius:12px;padding:12px 14px;font-size:12px;line-height:1.55;overflow-x:auto;margin:0}
"""


def css():
    return (CSS.replace("__BL__", f"{BLUR_DP * DP:.1f}").replace("__RB__", f"{6 * DP:.1f}").replace("__FB__", f"{2 * DP:.1f}")
            .replace("__GA__", str(round(GLASS_A * 100))).replace("__GB__", str(GLASS_B))
            .replace("__STD__", EZ_STD).replace("__EMD__", EZ_EMD).replace("__EMA__", EZ_EMA))


JS = """
const fzAll = (sid) => document.querySelectorAll('.ph.fz.sc-' + sid);
document.addEventListener('click', (e) => {
  const b = e.target.closest('[data-fz]');
  if (b) {
    const ps = fzAll(b.dataset.fz);
    if (b.dataset.act === 'toggle') ps.forEach((p) => p.classList.toggle('open'));
    if (b.dataset.act === 'replay') {
      ps.forEach((p) => p.classList.remove('open'));
      setTimeout(() => ps.forEach((p) => p.classList.add('open')), 420);
    }
    if (b.dataset.act === 'fb') {
      const on = b.getAttribute('aria-pressed') !== 'true';
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      ps.forEach((p) => { if (p.classList.contains('bl')) p.classList.toggle('fb', on); });
    }
  }
  const r = e.target.closest('[data-rk]');
  if (r) {
    const p = r.parentElement.parentElement.querySelector('.ph.rk');
    p.classList.remove('go'); void p.offsetWidth; p.classList.add('go');
  }
  const f = e.target.closest('[data-fc]');
  if (f) f.parentElement.parentElement.querySelector('.ph.fcs').classList.toggle('on');
});
"""
