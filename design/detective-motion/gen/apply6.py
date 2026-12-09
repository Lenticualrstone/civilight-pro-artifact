"""6판 — 앱 반영안(컨펌용). 사용자가 고른 것만 모아 「앱의 어느 화면에 어떻게」를 보이고, 고칠 것 · 새로 만들 것을 함께 둔다.

사용자 답(2026-12-09, 코디네이터를 통해):
1 블러는 설정 옵션으로, 서리유리는 「너무 반투명」 → 보완
2 순간 효과 넷 다(스플래시 · 저장 · 사건 해결 · 연결 · 새 단서 도착), 연결 줄이 지나치게 두꺼워지는 것 고침
3 화면 전환 시안 더 — 은빛 액체 소용돌이, 「카드가 녹아 펼쳐짐」은 점멸처럼 보여 다시
4 큰 연출 셋 다(밀랍 봉인 · 빛나는 모래시계 · 금 액체 리본) — 실시간 렌더, 모래시계는 자이로 기울기
추가: 사용자 기기는 갤럭시 Z 폴드8 → 기본 품질 높음, 펼친 화면에서만 해상도 배율, 120Hz 예산 약 8ms.
토글 · 스위치 액체 은과 버튼 · 검색 막대 은 테는 쓰지 않음, 재질 키트 5판은 보류, 탭 선택 표시 · 즐겨찾기 별은 아직 안 고름(그대로).
조사: research/detective-apply-v6.md
"""
import html as _h

from base import ic, phone, top, sec_head, star4, cap_rule
import screens
import focus
import credits

HXB, HXE = "<!--rx:begin-->", "<!--rx:end-->"


def _e(x):
    return _h.escape(x)


# ═════════ 1. 블러 옵션 — 설정 › 화면 효과 ═════════
FX = [("dim", "어둡게만", "흐림 없이 뒤 화면을 어둡게", "가장 가벼워요"),
      ("bl", "배경 블러", "뒤 화면만 흐리게 · 앞 면은 종이", "처음 값 · 글자가 늘 또렷해요"),
      ("gls", "서리유리", "앞 면도 살짝 비쳐요", "가장 화려함 · GPU를 더 써요")]


def _radio(key, title, sub, hint, on):
    return (f'<button type="button" class="rd6{" on" if on else ""}" role="radio" aria-checked="{"true" if on else "false"}" data-fx6="{key}">'
            f'<span class="rdot"></span><span class="rtx"><b>{title}</b><small>{sub}</small><em>{hint}</em></span></button>')


def _sw(on, label):
    return f'<span class="sw6{" on" if on else ""}" role="switch" aria-checked="{"true" if on else "false"}" aria-label="{label}" tabindex="0"><i></i></span>'


def fx_preview():
    """위쪽 미리보기 — 서재 위 확인 창. 라디오를 고르면 바로 셋 중 하나로 바뀐다(실제 CSS 블러 · 서리유리)."""
    return (f'<div class="pv6 fz open bl" data-fxpv aria-live="polite"><div class="bgl"><div class="pv6s">{screens.lib_ga()}</div></div><div class="scrm"></div>'
            f'{focus.dlg_lib()}<span class="pv6cap">미리보기 · 서재 위 확인 창</span></div>')


def fx_sub():
    radios = "".join(_radio(k, t, s, h, k == "bl") for k, t, s, h in FX)
    seg_q = ('<span class="seg q6" role="radiogroup" aria-label="연출 품질">' + "".join(
        f'<span role="radio" aria-checked="{"true" if k == "hi" else "false"}" class="{"on" if k == "hi" else ""}" data-q6="{k}">{t}</span>' for k, t in (("hi", "높음"), ("mid", "보통"), ("lo", "낮음"))) + '</span>')
    body = (top("화면 효과", left="back", sub="설정") + fx_preview()
            + '<div class="pad" style="gap:4px"><span class="lab6">뒤 화면 처리 — 창 · 시트를 열 때</span>'
            + f'<div role="radiogroup" aria-label="뒤 화면 처리" class="rg6">{radios}</div>'
            + '<span class="lab6" style="margin-top:8px">큰 연출</span>'
            + f'<div class="row6"><span class="rtx"><b>큰 연출</b><small>봉인 · 모래시계 · 금 리본 · 액체 은</small></span>{_sw(True, "큰 연출")}</div>'
            + f'<div class="row6"><span class="rtx"><b>기울이면 따라 움직임</b><small>모래시계가 기울기를 따라가요</small></span>{_sw(True, "기울이면 따라 움직임")}</div>'
            + f'<div class="row6"><span class="rtx"><b>연출 품질</b><small>낮음 = 발열 · 배터리 절약</small></span>{seg_q}</div>'
            + '<p class="foot6">시스템 「애니메이션 삭제」가 켜져 있으면 끝 그림만 보여요. 절전 모드에선 어둡게만 · 품질 낮음으로 바뀌어요.</p></div>')
    return body


def fx_main():
    rows = [("palette", "테마", "탐정 · 라이트"), ("font", "글꼴", "읽기 명조"), ("quote", "용어 · 말투", "탐정 · 조수체")]
    r = "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{t}</span><small>{s}</small>{ic("chevr", 14)}</div>' for i, t, s in rows)
    hl = f'<div class="lr hl6"><span class="lic">{ic("eye", 16)}</span><span>화면 효과</span><small>배경 블러 · 큰 연출 켬</small>{ic("chevr", 14)}</div>'
    return (top("앱 설정", left="back", rule=True, serif=True) + f'<div class="pad">{sec_head("보기")}<div class="rowl">{r}{hl}</div>'
            '<p class="foot6" style="margin:0">새 줄은 「용어 · 말투」 바로 아래. 목록에는 지금 값만, 고르는 건 하위 화면에서(시안 18과 같은 틀).</p></div>')


def glass_compare():
    out = []
    for th, lab in (("lt", "라이트"), ("dk", "다크")):
        figs = ""
        for a, b, name in focus.GLASS_STEPS:
            old = a == focus.GLASS_A0
            st = f"--ga:{round(a * 100)}%;--gb:{b}px;" + ("--gs:1.6;--gl:1;--gn:0;" if old else "")
            ph = focus.fz_phone("board", screens.bd_ga, focus.sht_node, th, "na").replace('style="width:', f'style="{st}width:', 1)
            mn = focus.min_by_alpha(a)
            if not old:
                mn["meta"] = mn["ink2"]   # 6판: 서리유리 위 메타는 보조 글자색
            cr = " · ".join(f'{n} {mn[k]:.2f}{"" if mn[k] >= 4.5 else " ✕"}' for k, n in (("ink", "본문"), ("ink2", "보조"), ("meta", "메타" if old else "메타(보조색)")))
            figs += f'<figure class="fzf">{ph}<figcaption><b>{name}</b> · 흐림 {b}px{" · 채도 1.6(5판)" if old else " · 채도 1.15 · 잡음 2%"}<br>가장 낮은 대비 {cr}</figcaption></figure>'
        out.append(f'<p class="note" style="margin:10px 0 4px"><b>{lab}</b></p><div class="vrow">{figs}</div>')
    return "".join(out)


# ═════════ 2. 연결 두께 ═════════
def _nodes(lab="연결됨 · 스승"):
    return ('<div class="mfr"><small class="meta">추리 보드</small><div class="nc" data-a="na" style="left:14px;top:62px;width:84px"><small>인물</small><b>무진</b></div>'
            f'<div class="nc" data-a="nb" style="right:14px;top:62px;width:84px"><small>인물</small><b>하늬</b></div><span class="mst" style="top:132px">{lab}</span></div>')


def thick_html():
    cards = ""
    for mid, name in (("solve0", "고치기 전 — 사건 해결 · 연결 성공(5판)"), ("solve", "고친 뒤 — 같은 효과(6판)"), ("link0", "고치기 전 — 노드 연결선 수은 줄기(5판)"), ("link", "고친 뒤 — 노드 연결선(6판)")):
        cards += (f'<figure class="cmp6"><div class="lqm lt" data-mo="{mid}" data-grp="6c">{_nodes()}<canvas class="lqo" aria-hidden="true"></canvas></div>'
                  f'<figcaption>{name}</figcaption></figure>')
    return (f'<div class="btns" style="margin:0 0 10px"><button type="button" class="play main" data-lq2="mo6c:solve0,solve,link0,link">{ic("motion", 14)}넷 다 재생</button></div>'
            f'<div class="cmpg6">{cards}</div>')


THICK = [("사건 해결 · 연결 성공", "반지름 2.2 · 그려진 굵기 4.7px", "자라는 끝 반지름 7.5 + smin 9 + 맞붙는 순간 가운데 방울 반지름 9",
          "자라는 끝 반지름 3.0 + 이음매 smin 2(다 붙으면 0). 두 줄이 노드 → 가운데 한 모양으로 자라 그대로 가늘어짐(모양 바꿈 없음)", "19.4px · 4.1배", "7.3px · 1.55배"),
         ("노드 연결선 수은 줄기", "반지름 1.5 · 그려진 굵기 3.3px", "자라는 끝 4.1 · 머리 방울 5.0 · 흐르는 구슬 3.4 + smin 5",
          "자라는 끝 · 머리 2.6 · 흐르는 구슬 2.2 + smin 2", "10.0px · 3.0배", "5.3px · 1.6배")]


def thick_table(meas=None):
    rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td class="n">{e} → <b>{f}</b></td></tr>' for a, b, c, d, e, f in THICK)
    return ('<div class="scroll"><table class="mt" style="min-width:900px"><thead><tr><th>효과</th><th>쉬는 굵기</th><th>5판</th><th>6판 상한</th><th>가장 굵을 때(캔버스 픽셀로 잼, 쉬는 굵기 대비)</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


# ═════════ 3. 순간 효과 넷 — 폰 위에서 ═════════
def _mo_phone(mid, th, inner):
    return phone(inner + '<canvas class="lqo" aria-hidden="true"></canvas>', f"{th} lqm6 done").replace('<div class="ph ', f'<div data-mo="{mid}" data-grp="6" class="ph ', 1)


def mo_screens():
    ed = screens.ed_ga().replace('sub="원고 · 저장됨"', "")
    ed = ed.replace("<small>원고 · 저장됨</small>", '<small><span class="s6a">원고 · 고치는 중</span><span class="s6b">원고 · 저장됨</span></small>', 1)
    ed = ed.replace('<span class="cap" style="width:100%">', '<span class="cap" data-a="line" style="width:100%">', 1)
    bd = screens.bd_ga().replace('<div class="nc" style="left:20px;top:60px', '<div class="nc" data-a="na" style="left:20px;top:60px', 1)
    bd = bd.replace('<div class="nc sel" style="left:164px;top:150px', '<div class="nc sel" data-a="nb" style="left:164px;top:150px', 1)
    bd = bd.replace('<svg class="edge hot"', '<svg class="edge hot m6e"', 1).replace('<span class="elab"', '<span class="elab m6e"', 1)
    nt = screens.nt_ga().replace('<svg aria-hidden="true" class="star4"', '<svg aria-hidden="true" data-a="badge" class="star4"', 1)
    sp = f'<div class="spl6"><div class="spl6n">{screens.lib_ga()}</div></div>'
    return [("splash", "스플래시", sp), ("save", "저장", ed), ("solve", "사건 해결 · 연결 성공", bd), ("clue", "새 단서 도착", nt)]


MO_SPEC = [
    ("스플래시", "앱을 처음 열 때(콜드 스타트, 하루 한 번)", "1600ms + 서재로 교차 페이드 350ms", "강조 감속(모양 섞기) · 은 방울 넷이 돎",
     "물방울 → 「C」 → Civilight 글자, 끝나면 서재", "로고 정지 그림 → 서재로 150ms 교차 페이드", "Android 12+ SplashScreen 아이콘(정지) → 앱 첫 화면에서 은 글자만 정지 그림"),
    ("저장", "원고를 저장한 순간(자동 저장은 하루 첫 번째만 · 손으로 저장은 매번)", "900ms", "떨어짐 강조 가속 → 퍼짐 강조 감속",
     "장 제목 밑 금 선으로 돌아오고 「저장됨」", "「저장됨」 글자만 바뀜", "같은 그림을 Canvas 경로로(물방울 = 원 · 캡슐), 은 반사 대신 회색 그라디언트"),
    ("사건 해결 · 연결 성공", "단서를 이은 순간 · 마지막 빈 자리를 채운 순간", "900ms", "강조 감속(자람 → 맞붙음 → 가늘어짐)",
     "보드의 보통 연결선 + 이름표 「스승」", "선이 바로 그려지고 150ms 페이드", "기존 선 그리기(M4)"),
    ("새 단서 도착", "조사 수첩에 새 단서가 들어올 때(공유 받기 · 붙여 넣기)", "700ms", "넘침 뒤 안착(감쇠 6.5)",
     "그 줄 끝에 금 네 갈래 별", "별만 나타남(150ms)", "별 표식만"),
]


def mo_html():
    blocks = ""
    for mid, name, inner in mo_screens():
        phs = "".join(f'<figure style="margin:0">{_mo_phone(mid, th, inner)}<figcaption class="note" style="margin:6px 0 0">{lab}</figcaption></figure>' for th, lab in (("lt", "라이트"), ("dk", "다크")))
        blocks += (f'<div class="lqscr"><h4 class="serif" style="font-size:17px;margin:18px 0 6px">{name}</h4>'
                   f'<div class="btns" style="margin:0 0 10px"><button type="button" class="play main" data-lq2="mo6:{mid}">{ic("motion", 14)}그 순간 재생</button></div>'
                   f'<div class="lqphr">{phs}</div></div>')
    rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="n">{c}</td><td>{d}</td><td>{e}</td><td>{f}</td><td>{g}</td></tr>' for a, b, c, d, e, f, g in MO_SPEC)
    table = ('<div class="scroll" style="margin-top:14px"><table class="mt" style="min-width:1200px"><thead><tr><th>순간</th><th>트리거</th><th>길이</th><th>곡선</th><th>끝 상태</th><th>동작 줄이기</th><th>낮은 API(33 미만)</th></tr></thead>'
             f'<tbody>{rows}</tbody></table></div>')
    return blocks + table


# ═════════ 4. 화면 전환 ═════════
def _scr(n):
    if n == "ed4":
        return screens.ed_ga().replace('<span class="chn">3장</span><b class="serif">첫 번째 등</b>', '<span class="chn">4장</span><b class="serif">두 번째 등</b>').replace("3장 · 첫 번째 등", "4장 · 두 번째 등")
    s = getattr(screens, n)()
    return s.replace('<div class="hero">', '<div class="hero" data-a="card">', 1) if n == "lib_ga" else s


TR6 = [
    ("swA", "은빛 액체 소용돌이 가 — 누른 자리에서 · 화면 전체를 덮음", "lib_ga", "ov_ga", ("lt", "dk"), "1100ms · 뒤 825ms",
     "누른 카드 가운데에서 팔 다섯이 돌며 자라 화면을 덮고(0–550ms), 덮인 순간 아래 화면이 바뀐 뒤 같은 방향으로 돌며 풀림(550–1100ms)"),
    ("swB", "은빛 액체 소용돌이 나 — 화면 가운데에서 · 전체를 덮음", "lk_ga", "nt_ga", ("lt", "dk"), "1100ms · 뒤 825ms", "가운데에서 시작 — 누른 자리가 없는 전환(잠금 풀림 · 스플래시 뒤)"),
    ("swC", "은빛 액체 소용돌이 다 — 가장자리만 · 가운데는 교차 페이드", "ed_ga", "ed4", ("lt", "dk"), "900ms · 뒤 675ms", "화면 둘레로만 은이 돌고 가운데 글은 덮지 않음 — 가장 가벼움"),
    ("melt8", "누른 카드가 녹아 펼쳐짐 — 800ms", "lib_ga", "ov_ga", ("lt",), "800ms · 뒤 600ms", "녹기 0–240 · 퍼짐 210–590 · 드러남 545–800ms"),
    ("melt10", "누른 카드가 녹아 펼쳐짐 — 1000ms(추천)", "lib_ga", "ov_ga", ("lt", "dk"), "1000ms · 뒤 750ms", "녹기 0–300 · 퍼짐 260–740 · 드러남 680–1000ms"),
    ("melt12", "누른 카드가 녹아 펼쳐짐 — 1200ms", "lib_ga", "ov_ga", ("lt",), "1200ms · 뒤 900ms", "녹기 0–360 · 퍼짐 310–890 · 드러남 815–1200ms"),
    ("sweep", "수은 막이 쓸고 지나감 — 다시 점검", "lib_ga", "nt_ga", ("lt",), "760ms · 뒤 570ms(5판 500 · 400)", "막이 화면 가운데를 지날 때가 보이도록 앞뒤 대칭 곡선"),
    ("wave", "장 넘기기 — 액체 경계가 물결치며 올라감 · 다시 점검", "ed_ga", "ed4", ("lt",), "820ms · 뒤 600ms(5판 600 · 450)", "경계가 가운데를 지나는 모습이 보이도록 같은 곡선"),
    ("sun", "검은 태양 — 둥근 문이 열리고 가는 바늘이 방사 · 다시 점검", "ed_ga", "ed4", ("lt",), "900ms · 뒤 650ms(5판 700 · 500)", "문이 먼저 맺히고(0–220ms) 열린 뒤 바늘이 사라짐"),
]

TR_USE = [
    ("누른 카드가 녹아 펼쳐짐(1000ms)", "서재 → 프로젝트 개요 · 조사 수첩 카드 → 단서 · 추리 보드 노드 → 문서", "카드에서 상세로 — 누른 것이 화면이 됨", "같은 길을 거꾸로(상세가 카드로 오그라듦) 750ms"),
    ("소용돌이 가(누른 자리 · 전체)", "기밀 서고의 봉인을 푼 뒤 서고 안으로", "드문 순간 · 「비밀이 열림」 — 봉인 연출에 이어서", "거꾸로 풀렸다 감김 825ms"),
    ("소용돌이 나(가운데 · 전체)", "스플래시 → 서재(앱 첫 실행)", "누른 자리가 없음 · 하루 한 번", "뒤로 가기 없음"),
    ("소용돌이 다(가장자리만)", "프로젝트 바꾸기(서재에서 다른 프로젝트로)", "글을 덮지 않아 자주 써도 덜 피곤함", "거꾸로 675ms"),
    ("장 넘기기 물결(820ms)", "원고 다음 장 · 이전 장", "책장이 넘어가는 방향(위로)", "이전 장 = 물결이 아래로 600ms"),
    ("수은 막(760ms)", "같은 높이 화면끼리(서재 ↔ 조사 수첩 ↔ 추리 보드 아래 탭)", "공유 축 전환 대신", "반대 방향으로 570ms"),
    ("검은 태양(900ms)", "사건 해결 뒤 결말 화면(드묾)", "가장 극적인 것 하나만", "거꾸로 650ms"),
]


def tr_html():
    out = []
    for tid, name, a, b, ths, ln, note in TR6:
        inner = f'<div class="trL trA">{_scr(a)}</div><div class="trL trB">{_scr(b)}</div><canvas class="lqo" aria-hidden="true"></canvas>'
        phs = "".join(f'<figure style="margin:0">' + phone(inner, f"{th} lqt tr-{tid}").replace('<div class="ph ', f'<div data-tr="{tid}" class="ph ', 1)
                      + f'<figcaption class="note" style="margin:6px 0 0">{"라이트" if th == "lt" else "다크"}</figcaption></figure>' for th in ths)
        out.append(f'<div class="lqscr"><h4 class="serif" style="font-size:17px;margin:20px 0 4px">{name}</h4><p class="note" style="margin:0 0 8px">{ln} · {note}</p>'
                   f'<div class="btns" style="margin:0 0 6px"><button type="button" class="play main" data-lq2="tr:{tid}">{ic("motion", 14)}앞으로</button>'
                   f'<button type="button" class="play" data-lq2="trb:{tid}">{ic("back", 14)}뒤로(거꾸로)</button>'
                   f'<button type="button" class="play" data-lq2="step:{tid}">한 단계씩</button></div>'
                   f'<p class="trlab6" data-trlab="{tid}" aria-live="polite"></p><div class="lqphr">{phs}</div></div>')
    use = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in TR_USE)
    out.append('<h4 class="serif" style="font-size:17px;margin:22px 0 6px">어디에 쓰나(제안)</h4><div class="scroll"><table class="mt"><thead><tr><th>전환</th><th>화면</th><th>까닭</th><th>뒤로 가기</th></tr></thead>'
               f'<tbody>{use}</tbody></table></div>')
    return "".join(out)


# ═════════ 5. 큰 연출 — 실시간 렌더 ═════════
def _hud(code, sub, cap, tilt=False):
    return ('<div class="hud" aria-hidden="true"><span class="c c1"></span><span class="c c2"></span><span class="c c3"></span><span class="c c4"></span>'
            f'<span class="t tl"><b>CIVILIGHT</b> / {code}<br>{sub}</span>' + ('<span class="t tr tiltS"></span>' if tilt else "") + f'<span class="t br">{cap}</span></div>')


FB_HG = ('<svg viewBox="-60 -100 120 200" height="60%" aria-hidden="true"><path d="M-50-90H50L45-56 5-6V6L45 56 50 90H-50L-45 56-5 6V-6L-45-56Z" fill="none" stroke="currentColor" stroke-width="1.4" opacity=".7"/></svg>')


def big_html():
    qbtn = "".join(f'<button type="button" class="play" data-lq2="q:{k}" aria-pressed="{"true" if k == "hi" else "false"}">{t}</button>' for k, t in (("hi", "품질 높음(기본)"), ("mid", "보통"), ("lo", "낮음 · 발열 · 배터리 절약")))
    cov = (f'<figure class="st6f"><div class="lqst st6 cov6" data-st6="hg" data-bud="360000"><div class="lqfb" style="color:var(--hud,currentColor)">{FB_HG}</div>'
           '<canvas role="img" aria-label="수정 모래시계 — 끌거나 기기를 기울이면 따라 기움"></canvas>' + _hud("GL-1", "접은 화면(커버) 폭", "끌어서 기울이기", True) + '</div>'
           '<figcaption>접은 화면(커버) 폭 · 불러오기 · 기다림 — 무대를 끌거나(데스크톱) 「기울기 센서 켜기」 뒤 기기를 기울이세요</figcaption></figure>')
    wide = (f'<figure class="st6f st6w"><div class="lqst st6 wide6" data-st6="hg" data-bud="560000"><div class="lqfb" style="color:var(--hud,currentColor)">{FB_HG}</div>'
            '<canvas role="img" aria-label="펼친 화면 폭의 모래시계 무대"></canvas>' + _hud("GL-1W", "펼친 화면 폭 · 정사각형에 가까움", "해상도 배율로만 조절", True) + '</div>'
            '<figcaption>펼친 화면(안쪽 큰 화면) 폭 — 픽셀이 커버의 약 2배라 여기서만 해상도 배율이 걸림(높음 56만 px 상한)</figcaption></figure>')
    rib = ('<figure class="st6f st6w"><div class="lqst st6 rib6" data-st6="rib" data-bud="300000"><div class="lqfb"></div>'
           '<canvas role="img" aria-label="녹은 금 띠가 비틀리며 휘감는 3D 렌더"></canvas>' + _hud("AU-1", "금 액체 리본", "스플래시 · 사건 해결 그림") + '</div>'
           '<figcaption>금 액체 리본 — 스플래시 · 사건 해결 그림 · 표지(한 번 감고 머무는 동안 천천히 흐름)</figcaption></figure>')
    M6 = {"hg": ("22–31 ms · 25만 px", "29–31 ms · 25만 px", "17–20 ms · 16만 px"), "wide": ("56–59 ms · 56만 px", "44–46 ms · 39만 px", "26–29 ms · 25만 px"),
          "rib": ("23–25 ms · 30만 px", "17–20 ms · 21만 px", "15 ms · 13만 px"), "seal": ("2.4–2.8 ms · 61만 px", "2.4–2.5 ms · 44만 px", "1.8–2.1 ms · 26만 px")}   # 2026-12-09 이 데스크톱(크롬 · 1280px 창) — 21프레임 가운데값, 세 번 잰 범위
    cells = lambda k: "".join(f'<td class="n" data-c6="{q}:{k}">{M6[k][i]}</td>' for i, q in enumerate(("hi", "mid", "lo")))
    cost = ('<div class="scroll"><table class="mt" style="min-width:820px"><thead><tr><th>연출</th><th>높음(기본)</th><th>보통</th><th>낮음 · 발열 · 배터리</th><th>120Hz(8.3ms) · 60Hz 판단</th></tr></thead><tbody>'
            f'<tr><td><b>빛나는 모래시계 — 커버 폭</b></td>{cells("hg")}<td>늘 도는 연출 → <b>60fps(16.7ms)면 충분</b>. 흐름이 느려(5.2초) 120 · 60 차이가 거의 안 보임</td></tr>'
            f'<tr><td><b>빛나는 모래시계 — 펼친 화면 폭</b></td>{cells("wide")}<td>같음. 픽셀이 많아 여기서만 해상도 배율</td></tr>'
            f'<tr><td><b>금 액체 리본</b></td>{cells("rib")}<td>감기 1.8초는 120fps가 좋음(빠른 비틀림) · 머무는 동안은 60fps</td></tr>'
            f'<tr><td><b>밀랍 봉인</b></td>{cells("seal")}<td>봉인 900 · 풀기 450ms만 움직임 → 120fps 목표, 그 밖엔 정지 그림(비용 0)</td></tr>'
            '</tbody></table></div>')
    tiers = ('<div class="scroll"><table class="mt" style="min-width:820px"><thead><tr><th>단계</th><th>해상도(픽셀 상한 배율)</th><th>레이마칭 걸음</th><th>유리 안 굴절</th><th>바닥 되비침</th><th>금 먼지 · 판 반짝임</th><th>밀랍 봉인</th></tr></thead><tbody>'
             '<tr><td><b>높음 — 기본</b></td><td>1배(커버 36만 · 펼침 56만 px 상한)</td><td>100</td><td>벽 안을 걸어 두께 · 법선</td><td>켬</td><td>28개 · 12개</td><td>1배 · 그림자 표본 4</td></tr>'
             '<tr><td><b>보통</b></td><td>0.7배</td><td>80</td><td>같음</td><td>끔(환경만)</td><td>같음</td><td>0.85배 · 3</td></tr>'
             '<tr><td><b>낮음 — 발열 · 배터리 절약</b></td><td>0.45배</td><td>56</td><td>두께를 식으로(벽 안 걷기 생략)</td><td>끔</td><td>14개 · 끔</td><td>0.65배 · 2</td></tr>'
             '</tbody></table></div>')
    return f"""<div class="btns" style="margin:0 0 8px">{qbtn}<button type="button" class="play main" data-lq2="cost6:1">이 기기에서 단계마다 재기</button>
<button type="button" class="play" data-lq2="tilt:1" aria-pressed="false">기울기 센서 켜기(iOS는 권한을 물음)</button></div>
<p class="note" id="tiltSt" aria-live="polite" style="margin:0 0 10px">기울기: 무대를 끌어 보세요. 휴대폰 브라우저면 「기울기 센서 켜기」.</p>
<div class="st6row">{cov}{wide}</div>
{rib}
<p class="note" style="margin-top:10px">밀랍 봉인은 아래 「밀랍 봉인」 절의 무대가 같은 품질 단계를 따릅니다(<a href="#seal">봉인 무대로</a>). 4판 「액체 은 · 넓힘」의 금 리본 · 모래시계 무대도 함께 바뀝니다.</p>
<h4 class="serif" style="font-size:17px;margin:18px 0 6px">품질 단계</h4>
{tiers}
<h4 class="serif" style="font-size:17px;margin:18px 0 6px">한 프레임 비용 — 단계마다</h4>
{cost}
<p class="note" style="margin-top:8px"><b>이 값은 시안을 만든 데스크톱(크롬 · WebGL, 노트북 GPU)에서 잰 것입니다</b> — 「이 기기에서 단계마다 재기」를 누르면 보고 있는 기기 값으로 바뀝니다. 커버 폭 모래시계는 높음 · 보통의 픽셀 수가 같아(화면 배율이 먼저 걸림) 둘 차이는 잴 때마다 흔들리는 폭 안입니다. 이 데스크톱에서는 모래시계 · 리본이 높음에서 8ms(120Hz)는 물론 16.7ms(60Hz)도 넘습니다. 그래서 「8ms 안」은 아직 약속이 아니라 확인할 조건입니다. 그리기 + GPU가 끝날 때까지 기다린 시간(21프레임 가운데값, 세 번 잰 범위)이고, 칸 아래 「만 px」는 그 단계에서 실제로 그린 픽셀 수입니다. 폰(Z 폴드8)에서는 <b>앱에 넣은 뒤 실제 기기로 확인</b>합니다 — 같은 셰이더를 AGSL로 옮겨 Android GPU 프로파일러 · <code>FrameMetrics</code>로 잽니다.</p>"""


FOLD = [
    ("접힘(커버 화면)", "보통 폰과 같음. 세로 자연 방향 · 회전 벡터 축 = 화면 축", "무대 = 화면 폭 · 높이의 60%", "세로 기준 그대로"),
    ("반쯤 펼침 — 테이블 자세(플렉스 모드)", "아래 반쪽은 바닥에 놓이고 위 반쪽이 서 있음. 센서는 한쪽 몸체 기준이라 위 반쪽의 기울기와 다름 → 위 반쪽 각도 = 기기 자세 + 경첩 각(Jetpack WindowManager FoldingFeature · 경첩 각 센서)",
     "<b>모래시계는 위 반쪽(서 있는 화면)</b>, 조작 단추는 아래 반쪽. 위 반쪽은 거의 수직이라 기울기는 좌우(롤)만 씀", "경첩 각으로 보정한 위 반쪽의 롤만, 범위 ±20°"),
    ("반쯤 펼침 — 책 자세", "경첩이 세로. 두 반쪽이 서로 마주 봄", "모래시계는 오른쪽 반쪽 가운데", "그 반쪽의 롤"),
    ("펼침(안쪽 큰 화면)", "정사각형에 가까운 화면 · 가로로도 많이 씀 → <code>Display.getRotation()</code>마다 <code>remapCoordinateSystem</code> 축을 바꿔야 함", "무대 = 화면 가운데 정사각형, 해상도 배율 적용", "화면 회전에 맞춰 축 바꿈"),
]


def fold_html():
    rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in FOLD)
    return ('<div class="scroll"><table class="mt" style="min-width:1000px"><thead><tr><th>폴드 자세</th><th>회전 벡터 축</th><th>모래시계 자리</th><th>기울기로 쓰는 값</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


GYRO_MEMO = """// Android — 기울기(게임 회전 벡터: 자기장을 안 써서 상대 회전이 정확, research G19)
val sm = context.getSystemService(SensorManager::class.java)
val rv = sm.getDefaultSensor(Sensor.TYPE_GAME_ROTATION_VECTOR)          // 없으면 TYPE_ACCELEROMETER(중력)로 대신
sm.registerListener(listener, rv, SensorManager.SENSOR_DELAY_GAME)      // 무대가 화면에 보일 때만 등록, 사라지면 해제
override fun onSensorChanged(e: SensorEvent) {
  SensorManager.getRotationMatrixFromVector(R, e.values)
  val (ax, ay) = when (display.rotation) {                              // 펼친 화면을 가로로 쓸 때 축 바꿈
    Surface.ROTATION_90  -> SensorManager.AXIS_Y to SensorManager.AXIS_MINUS_X
    Surface.ROTATION_180 -> SensorManager.AXIS_MINUS_X to SensorManager.AXIS_MINUS_Y
    Surface.ROTATION_270 -> SensorManager.AXIS_MINUS_Y to SensorManager.AXIS_X
    else -> SensorManager.AXIS_X to SensorManager.AXIS_Y }
  SensorManager.remapCoordinateSystem(R, ax, ay, Rm); SensorManager.getOrientation(Rm, o)
  target.roll  = o[2].coerceIn(-0.61f, 0.61f)                           // 중력 ±35°(유리는 그 반 ±18°)
  target.pitch = ((o[1] + 0.79f) * 0.3f).coerceIn(-0.15f, 0.15f)        // 손에 든 45°를 0으로
}
// 매 프레임: 스프링(강성 60 · 감쇠비 0.7) → uniform. 동작 줄이기(ANIMATOR_DURATION_SCALE == 0)면 0으로 고정, 리스너도 등록 안 함
shader.setFloatUniform("uTilt", roll, pitch)                            // AGSL: 중력 각 · 앞뒤"""

AGSL_MEMO = """// AGSL(RuntimeShader, API 33+) 옮기기 — 이 시안의 GLSL과 거의 같음
// · float/vec → float2/3/4, mat2 → float2x2, texture2D → shader.eval(좌표) (아틀라스 · 인장 문양은 ImageShader로)
// · uniform 배열 uR[48] 등은 float4 배열이 안 되는 경우가 있어 float[] 로 펼쳐 setFloatUniform
// · for 문은 상수 상한 + break(이 시안과 같음) — 걸음 수 · 표본 수는 uniform으로 끊음(품질 단계)
// · 그리기: Compose Canvas + ShaderBrush(무대 크기만큼). RenderEffect.createRuntimeShaderEffect는 뷰 전체를 다시 그려 더 비쌈(G20)
// · 해상도 배율: 작은 ImageBitmap(예: 0.7배)에 그린 뒤 drawImage로 늘림 — 펼친 화면에서만
// · 프레임: withFrameNanos 루프, 120Hz 화면에서 늘 도는 연출은 Choreographer 2프레임마다 1번(60fps)
// API 33 미만: 모래시계 · 리본 = 미리 렌더한 짧은 반복 영상(WebP 애니메이션, 품질 높음으로 찍음) + 기울기는 영상 위치만 살짝 이동
//              봉인 = 단계별 프레임 열두 장(WebP) · 순간 효과 = Canvas 경로(원 · 캡슐 · 회색 그라디언트) — OpenGL ES 경로는 만들지 않음(유지 비용)"""


# ═════════ 6. 반영 계획표 ═════════
PLAN = [
    ("1", "블러 옵션 · 서리유리 보완", "설정 › 화면 효과(새 하위 화면) · 창 · 시트 공통(ui-core의 오버레이)", "「뒤 화면 처리」 셋, 처음 값 배경 블러",
     "낮음 — 블러는 API 31+ 창 블러 · RenderEffect. 서리유리는 창마다 한 번 더 흐림", "1"),
    ("2", "연결 두께 고침", "추리 보드(노드 연결선) · 순간 효과 공통", "없음", "없음", "2"),
    ("3", "순간 효과 넷(스플래시 · 저장 · 사건 해결 · 연결 · 새 단서)", "스플래시 · 원고 편집 · 추리 보드 · 조사 수첩", "「큰 연출」 켜기에 묶음",
     "낮음 — 2D 높이장 셰이더, 한 프레임 수 ms(데스크톱)", "3"),
    ("4", "화면 전환(녹아 펼쳐짐 · 소용돌이 · 물결 · 수은 막 · 검은 태양)", "내비게이션 공통(화면 전환 모듈) — 화면마다 어떤 전환인지 표로", "「큰 연출」 끄면 Material 기본 전환",
     "중간 — 전환 동안 두 화면을 함께 그림. 소용돌이 전체 덮음은 한 프레임 전체 화면 셰이더", "4 (컨펌 뒤 하나씩)"),
    ("5a", "밀랍 봉인", "기밀 서고 잠금 · 풀기", "「큰 연출」", "낮음 — 움직이는 1.4초만 셰이더, 나머지는 정지 그림", "5"),
    ("5b", "금 액체 리본", "스플래시 · 사건 해결 그림", "「큰 연출」 · 품질", "높음 — 3D 레이마칭. 실제 기기에서 8ms 안인지 확인이 조건", "6"),
    ("5c", "빛나는 모래시계 + 기울기", "불러오기 · 기다림(백업 · 내보내기)", "「큰 연출」 · 「기울이면 따라 움직임」 · 품질", "높음 — 가장 무거움(유리 굴절 · 빛 산란). 실제 기기 확인 · 발열이면 낮음으로", "7"),
]


def plan_html():
    rows = "".join(f'<tr><td class="n">{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td><td>{e}</td><td class="n">{f}</td></tr>' for a, b, c, d, e, f in PLAN)
    return ('<div class="scroll"><table class="mt" style="min-width:1100px"><thead><tr><th>#</th><th>항목</th><th>앱 화면 · 모듈</th><th>새 설정</th><th>성능 위험</th><th>순서</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>'
            '<p class="note" style="margin-top:8px">공통 조건: 모든 액체 은 · 금 · 유리 · 밀랍은 규칙 예외(0절 1 · 3 · 9). 「큰 연출」을 끄거나 시스템 동작 줄이기면 끝 그림 · Material 기본으로. 큰 연출 셋은 AGSL로 옮긴 뒤 Z 폴드8에서 커버 · 펼침 둘 다 프레임 시간을 재고, 8ms를 넘으면 늘 도는 것만 60fps로 내림 — 이 확인이 끝나야 릴리스.</p>')


def section(medal):
    return f"""<section class="blk" id="apply6"><div class="rxh"><h2 class="sh2">앱 반영안 (6판) — 컨펌용</h2><span class="rx">(규칙 예외 포함)</span></div><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">사용자가 고른 것만 모아 앱의 어느 화면에 어떻게 넣을지 보입니다. 고를 것: 블러 → <b>설정 옵션</b>, 순간 효과 <b>넷 다</b>, 큰 연출 <b>셋 다</b>(실시간). 화면 전환은 시안을 더 만들었습니다. 쓰지 않음: 토글 · 스위치 액체 은, 버튼 · 검색 막대 은 테. 보류: 재질 키트. 아직 안 고름: 탭 선택 표시 · 즐겨찾기 별(아래 절에 그대로). 목표 기기는 갤럭시 Z 폴드8(커버 · 펼친 화면). 조사: <code>research/detective-apply-v6.md</code>.</p>
{credits.line("apply6")}
{HXB}
<div class="btns" style="margin:6px 0 0"><button type="button" class="play" data-lq2="slow:1" aria-pressed="false">3배 천천히(이 페이지 전체)</button></div>
<h3 class="serif" style="font-size:20px;margin:20px 0 6px">1. 블러 옵션 — 설정 › 화면 효과</h3>
<p class="note">「용어 · 말투」와 같은 틀(위 미리보기 + 라디오 줄). 라디오를 누르면 위 미리보기가 바로 바뀝니다(라이트 · 다크 함께). <b>처음 값은 배경 블러</b> — 앞 면이 불투명 종이라 글자 대비가 테마 그대로(본문 15.9 · 보조 5.8 · 메타 4.7:1)이고, 무엇을 열었는지는 흐린 뒤 화면으로 남습니다. 서리유리는 보완해도 메타 글자가 반투명 위에서 4.5:1을 못 넘어 처음 값으로는 권하지 않습니다. 「큰 연출」 · 「연출 품질」 줄은 요청에 따른 것이고, <b>「기울이면 따라 움직임」 줄은 새로 넣자는 제안</b>입니다(빼도 되는지 확인 필요 — 빼면 「큰 연출」을 따름).</p>
<div class="lqphr fx6" data-fxg="a">
<figure style="margin:0">{phone(fx_main(), "lt")}<figcaption class="note" style="margin:6px 0 0">설정 목록 — 새 줄 「화면 효과」</figcaption></figure>
<figure style="margin:0">{phone(fx_sub(), "lt", h=760).replace('<div class="ph ', '<div data-fxph class="ph ', 1)}<figcaption class="note" style="margin:6px 0 0">하위 화면 · 라이트 — 큰 연출 줄은 <span class="rx">(규칙 예외)</span></figcaption></figure>
<figure style="margin:0">{phone(fx_sub(), "dk", h=760).replace('<div class="ph ', '<div data-fxph class="ph ', 1)}<figcaption class="note" style="margin:6px 0 0">하위 화면 · 다크</figcaption></figure>
</div>
{credits.line("블러 옵션")}
<h4 class="serif" style="font-size:17px;margin:18px 0 4px">서리유리 보완 — 네 단계 나란히 <span class="rx">(규칙 예외)</span></h4>
<p class="note">같은 「추리 보드 위 노드 시트」(뒤에 카드 · 연결선이 가장 많이 비치는 장면). 5판(종이 58% · 흐림 18px · 채도 1.6)은 뒤 목록 글자가 시트 글자와 겹쳐 읽혔습니다. <b>추천 = 종이 88% · 흐림 32px · 채도 1.15 · 밝기 1.04 · 잡음 2% · 위 가장자리 빛 1px</b> — 본문 · 보조 글자가 어느 뒤에서도 4.5:1을 넘는 가장 낮은 불투명도(88%에서 보조 4.57)입니다. 메타 글자는 불투명 종이에서도 4.69로 경계라 반투명이면 어느 값에서도 미달 → 서리유리 위에서는 메타를 보조 글자색으로 씁니다. 계산은 뒤에 넓은 단색 면(가장 나쁜 경우)이 오고 스크림 10%가 있을 때.</p>
{glass_compare()}
{credits.line("서리유리 보완")}
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">2. 연결 효과 — 줄이 지나치게 두꺼워지던 것 고침</h3>
<p class="note">5판은 두 줄이 가운데로 자랄 때 끝이 반지름 7.5까지 부풀고(smin 9로 더 붙음), 맞붙는 순간 반지름 9 방울이 생겨 가장 굵을 때 쉬는 굵기의 4배 넘게 됐습니다. 6판은 <b>상한을 쉬는 굵기의 2배 안</b>으로 두고(캔버스에서 잰 값 1.55배), 두 줄이 노드 → 가운데 한 모양으로 자라고 그대로 가늘어져(모양 바꿈 없음) 끊김 없이 이어집니다. 같은 계열 — 노드 연결선 수은 줄기도 3.0배 → 1.6배로 함께 고쳤습니다(4판 추리 보드 폰에도 반영). 점검한 다른 줄: 기밀 서고 열기의 수은 줄 셋(굵어지지 않고 가늘어지기만 함) · 새 단서 도착 꼬리(방울 → 가늘어짐) · 매달린 단서 실(0.85 고정) — 고칠 것 없음.</p>
{thick_html()}
{thick_table()}
{credits.line("연결 두께")}
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">3. 순간 효과 넷 — 앱 화면 위에서 그 순간 그대로</h3>
<p class="note">각 폰은 끝 상태(실제 앱 화면)로 쉬고 있다가 「그 순간 재생」을 누르면 그 순간만 액체 은이 지나갑니다. 끝나면 은은 사라지고 앱의 보통 표시(금 선 · 「저장됨」 · 연결선 · 별)가 남습니다.</p>
{mo_html()}
{credits.line("저장")}
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">4. 화면 전환 — 점멸처럼 보이지 않게</h3>
<p class="note"><b>왜 점멸처럼 보였나</b>: 5판은 시간 전체에 강조 감속을 씌운 뒤 안에서 또 강조 감속을 씌워, 500ms 전환의 대부분이 첫 두세 프레임(약 40ms)에 끝났습니다. 6판은 시간을 고르게 흘리고 <b>단계마다 따로 곡선</b>을 줍니다(녹기 → 퍼짐 → 드러남, 감김 → 바뀜 → 풀림). 길이는 Material 3 ExtraLong(700–1000ms) 안팎, 소용돌이만 1100ms. 「한 단계씩」은 누를 때마다 다음 단계 자리에서 멈춥니다. 「뒤로」는 같은 길을 거꾸로, 길이 75%.</p>
{tr_html()}
{credits.line("소용돌이")}
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">5. 큰 연출 셋 — 실시간 렌더 · 품질 단계 · 기울기</h3>
<p class="note">목표 기기 = 갤럭시 Z 폴드8. <b>기본은 품질 높음</b>(위 4판 무대와 같은 품질)이고, 펼친 화면처럼 픽셀이 많을 때만 해상도 상한으로 줄입니다. 「보통」은 바닥 되비침만 끄고 해상도 0.7배, 「낮음」은 발열 · 배터리 절약용입니다. 단추로 바꾸면 이 절 · 4판 무대 · 밀랍 봉인이 함께 바뀝니다.</p>
{big_html()}
{credits.line("자이로")}
<h4 class="serif" style="font-size:17px;margin:18px 0 6px">기울기 — 범위 · 감쇠 · 폴드 자세</h4>
<p class="note">중력 각 ±35°(유리는 그 반 ±18° — 매달린 그릇처럼 늦게 따라감) · 앞뒤 ±8.6°. 스프링(강성 60 · 감쇠비 0.7)으로 따라가 흔들리다 멈춥니다. 속 액체는 낮은 쪽으로 쏠리고, 목에서 떨어지는 줄기 · 매달린 실 넷 · 빛줄기의 긴 쪽이 화면의 중력 방향을 따릅니다. 동작 줄이기면 0°로 고정하고 센서도 켜지 않습니다. 웹 시안은 끌기를 늘 함께 두고, 센서 값이 2초 안에 오지 않으면 끌기만 씁니다(이 아티팩트 화면이 센서 이벤트를 받는지는 확인하지 못함 — 다른 출처의 iframe이면 권한이 있어야 옴).</p>
{fold_html()}
<pre class="cm" style="margin-top:10px">{_e(GYRO_MEMO)}</pre>
<h4 class="serif" style="font-size:17px;margin:18px 0 6px">AGSL 옮기기 · API 33 미만</h4>
<pre class="cm">{_e(AGSL_MEMO)}</pre>
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">6. 반영 계획표 — 컨펌용 요약</h3>
{plan_html()}
{HXE}
</section>"""


CSS = """
/* ─── 6판 앱 반영안 ─── */
.lab6{display:block;font-size:12px;font-weight:700;color:var(--ink2);padding:8px 2px 2px}
.rg6{display:flex;flex-direction:column;gap:2px}
.rd6{all:unset;cursor:pointer;display:flex;gap:10px;padding:8px 8px;border-radius:12px}
.rd6:focus-visible{outline:2px solid var(--acc);outline-offset:1px}
.rd6.on{background:var(--sc)}
.rd6 .rdot{flex:none;width:18px;height:18px;border-radius:50%;box-shadow:inset 0 0 0 2px var(--line2);margin-top:2px}
.rd6.on .rdot{box-shadow:inset 0 0 0 2px var(--prim),inset 0 0 0 5px var(--surf),inset 0 0 0 9px var(--prim)}
.rtx{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}
.rtx b{font-size:13.5px}.rtx small{font-size:11px;color:var(--ink2);line-height:1.4}.rtx em{font-style:normal;font-size:11px;color:var(--ink)}
.row6{display:flex;align-items:center;gap:10px;min-height:46px;border-bottom:1px solid var(--line);padding:2px 2px}
.sw6{position:relative;flex:none;width:40px;height:24px;border-radius:12px;background:var(--sc);box-shadow:inset 0 0 0 1px var(--line2);cursor:pointer}
.sw6 i{position:absolute;left:3px;top:3px;width:18px;height:18px;border-radius:50%;background:var(--ink2);transition:left .2s cubic-bezier(.2,0,0,1)}
.sw6.on{background:var(--prim);box-shadow:none}.sw6.on i{left:19px;background:var(--onPrim)}
.q6 span{cursor:pointer}
.foot6{font-size:11px;color:var(--ink2);line-height:1.5;margin:8px 2px 0}
.hl6{background:var(--sc);border-radius:10px;padding:0 6px;margin:0 -6px}
.pv6{position:relative;margin:2px 14px 4px;height:184px;border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px var(--line2);background:var(--bg);flex:none;--bl:12.6px}
.pv6 .bgl{position:absolute;inset:0}
.pv6s{width:300px;transform:scale(.9);transform-origin:0 0;display:flex;flex-direction:column}
.pv6 .fdlg{left:16px;right:16px;padding:14px 14px 10px;border-radius:18px}
.pv6 .fdlg b{font-size:13.5px}.pv6 .fdlg p{font-size:11px}
.pv6cap{position:absolute;left:10px;top:8px;font-size:10px;font-weight:600;color:var(--ink2);background:var(--surf);border-radius:999px;padding:1px 8px;box-shadow:0 0 0 1px var(--line)}
.cmpg6{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:14px;margin-bottom:12px}
.cmp6{margin:0}.cmp6 figcaption{font-size:12px;color:var(--ink2);margin-top:6px}
.lqm6 .pin{position:relative}
.lqm6 .lqo{transition:opacity .4s linear .25s}
.lqm6.lqon.done .lqo{opacity:0}
.lqm6:not(.done) .m6e{opacity:0}.lqm6 .m6e{transition:opacity .2s}
.lqm6.done .edge line,.lqm6.done .edge circle,.lqm6 .edge:not(.m6e) line,.lqm6 .edge:not(.m6e) circle{opacity:1}
.lqm6:not(.done) [data-a=badge]{opacity:0}
.lqm6 .s6b{display:none}.lqm6.done .s6b{display:inline}.lqm6.done .s6a{display:none}
.lqm6.lqon[data-mo=save] [data-a=line] i{transition:opacity .2s}.lqm6.lqon[data-mo=save]:not(.done) [data-a=line] i{opacity:0}
.spl6{position:absolute;inset:0;background:var(--bg)}
.spl6n{position:absolute;inset:0;display:flex;flex-direction:column;opacity:0;transition:opacity .35s linear}
.lqm6.done .spl6n{opacity:1}
.trlab6{font-size:12px;color:var(--ink);min-height:18px;margin:0 0 6px;font-variant-numeric:tabular-nums}
.st6row{display:flex;gap:18px;flex-wrap:wrap;align-items:flex-start}
.st6f{margin:0;flex:none;display:grid;gap:6px;max-width:100%}
.st6f figcaption{font-size:12px;color:var(--ink2);max-width:60ch}
.lqst.cov6{width:min(100%,340px);aspect-ratio:3/4;min-height:0;touch-action:pan-y;cursor:grab}
.lqst.wide6{width:min(100%,640px);aspect-ratio:1.08/1;min-height:0;touch-action:pan-y;cursor:grab}
.st6w{flex:1 1 420px}
.lqst.rib6{width:100%;aspect-ratio:16/7;min-height:260px;margin-top:14px}
"""

JS = r"""
// 6판 · 설정 › 화면 효과 — 라디오 · 스위치 · 품질(라이트 · 다크 하위 화면이 함께 바뀜)
document.addEventListener('click', (e) => {
  const r = e.target.closest('[data-fx6]');
  if (r) {
    const k = r.dataset.fx6, g = r.closest('[data-fxg]');
    g.querySelectorAll('[data-fx6]').forEach((x) => { const on = x.dataset.fx6 === k; x.classList.toggle('on', on); x.setAttribute('aria-checked', on ? 'true' : 'false'); });
    g.querySelectorAll('[data-fxpv]').forEach((p) => { p.classList.toggle('bl', k !== 'gls'); p.classList.toggle('fb', k === 'dim'); p.classList.toggle('gls', k === 'gls');
      p.classList.remove('open'); void p.offsetWidth; p.classList.add('open'); });
    const row = g.querySelector('.hl6 small'); if (row) row.textContent = { dim: '어둡게만', bl: '배경 블러', gls: '서리유리' }[k] + ' · 큰 연출 켬';
  }
  const s = e.target.closest('.sw6');
  if (s) { const on = !s.classList.contains('on'); const lab = s.getAttribute('aria-label');
    s.closest('[data-fxg]').querySelectorAll(`.sw6[aria-label="${lab}"]`).forEach((x) => { x.classList.toggle('on', on); x.setAttribute('aria-checked', on ? 'true' : 'false'); }); }
  const q = e.target.closest('[data-q6]');
  if (q) q.closest('[data-fxg]').querySelectorAll('[data-q6]').forEach((x) => { const on = x.dataset.q6 === q.dataset.q6; x.classList.toggle('on', on); x.setAttribute('aria-checked', on ? 'true' : 'false'); });
});
document.addEventListener('keydown', (e) => { const s = e.target.closest && e.target.closest('.sw6'); if (s && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); s.click(); } });
"""
