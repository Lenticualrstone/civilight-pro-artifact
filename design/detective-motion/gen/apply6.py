"""6판 — 앱 반영안(컨펌용). 사용자가 고른 것만 모아 「앱의 어느 화면에 어떻게」를 보이고, 고칠 것 · 새로 만들 것을 함께 둔다.

사용자 답(2026-12-09, 코디네이터를 통해):
1 블러는 설정 옵션으로, 서리유리는 「너무 반투명」 → 보완
2 순간 효과 넷 다(스플래시 · 저장 · 사건 해결 · 연결 · 새 단서 도착), 연결 줄이 지나치게 두꺼워지는 것 고침
3 화면 전환 시안 더 — 은빛 액체 소용돌이, 「카드가 녹아 펼쳐짐」은 점멸처럼 보여 다시
4 큰 연출 셋 다(밀랍 봉인 · 빛나는 모래시계 · 금 액체 리본) — 실시간 렌더, 모래시계는 자이로 기울기
추가: 사용자 기기는 갤럭시 Z 폴드8 → 기본 품질 높음, 펼친 화면에서만 해상도 배율, 120Hz 예산 약 8ms.
토글 · 스위치 액체 은과 버튼 · 검색 막대 은 테는 쓰지 않음, 재질 키트 5판은 보류, 탭 선택 표시 · 즐겨찾기 별은 아직 안 고름(그대로).
조사: research/detective-apply-v6.md

7판(2026-12-09) — 사용자가 항목마다 직접 고름(「추천대로 하지말고」). 맨 위 확정 요약표(DECIDED)가 기준:
뒤 배경 처리 처음 값 어둡게만 · 서리유리는 「너무 안 비치는 게 문제」 → 세기 셋(강하게 · 적당히 · 약하게, 캡슐바) · 연결 줄 두께도 옵션(캡슐바)
· 전환은 물결 · 검은 태양 · 수은 막 셋만(소용돌이 · 녹아 펼쳐짐 쓰지 않음) · 느리면 늘 도는 것만 60fps · 플렉스 모드 없음 · 기울기 줄은 따로.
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
FX = [("dim", "어둡게만", "흐림 없이 뒤 화면을 어둡게", "처음 값 · 가장 가벼워요"),
      ("bl", "배경 블러", "뒤 화면만 흐리게 · 앞 면은 종이", "글자가 늘 또렷해요"),
      ("gls", "서리유리", "앞 면 너머로 뒤가 비쳐요", "세기는 아래에서 · GPU를 더 써요")]
FX_DEF = "dim"
LK = [("thin", "얇게"), ("mid", "보통"), ("thick", "굵게")]
LK_DEF = "mid"


def _cap(attr, items, cur, label, cls=""):
    """캡슐바 — 회색 트랙 위에 떠 있는 완전한 알약(앱 규칙 · base.seg와 같은 모양). attr = 고를 때 쓰는 data 속성."""
    return (f'<span class="seg cap6 {cls}" role="radiogroup" aria-label="{label}">' + "".join(
        f'<span role="radio" tabindex="0" aria-checked="{"true" if k == cur else "false"}" class="{"on" if k == cur else ""}" {attr}="{k}">{t}</span>' for k, t in items) + '</span>')


def _radio(key, title, sub, hint, on):
    return (f'<button type="button" class="rd6{" on" if on else ""}" role="radio" aria-checked="{"true" if on else "false"}" data-fx6="{key}">'
            f'<span class="rdot"></span><span class="rtx"><b>{title}</b><small>{sub}</small><em>{hint}</em></span></button>')


def _sw(on, label):
    return f'<span class="sw6{" on" if on else ""}" role="switch" aria-checked="{"true" if on else "false"}" aria-label="{label}" tabindex="0"><i></i></span>'


def fx_preview(th="lt"):
    """위쪽 미리보기. 뒤 배경 처리 · 서리유리 세기를 고르면 「서재 위 확인 창」, 연결 줄 두께를 고르면 「추리 보드 연결」로 바뀐다(실제 CSS 블러 · 액체 은)."""
    lk = (f'<div class="pvB lqm {th}" data-mo="solve" data-grp="set">{_nodes("연결됨 · 스승")}<canvas class="lqo" aria-hidden="true"></canvas></div>')
    return (f'<div class="pv6 fz open bl fb" data-hl="full" data-gl="{focus.GLASS_DEF}" data-fxpv aria-live="polite"><div class="bgl"><div class="pv6s">{screens.lib_ga()}</div></div><div class="scrm"></div>'
            f'{focus.dlg_lib()}{lk}{_home_pv()}<span class="pv6cap"><span class="pvc1">미리보기 · 서재 위 확인 창</span><span class="pvc2">미리보기 · 추리 보드 연결</span><span class="pvc3">미리보기 · 홈 배치</span></span></div>')


def _home_pv():
    """홈 배치 미리보기 — 작은 폰 하나: 전체 화면(무대가 끝까지) / 무대 안(앱 막대 아래 먹 카드)."""
    hg = '<svg viewBox="-60 -100 120 200" aria-hidden="true"><path d="M-50-90H50L45-56 5-6V6L45 56 50 90H-50L-45 56-5 6V-6L-45-56Z" fill="none" stroke="currentColor" stroke-width="5"/></svg>'
    return (f'<div class="pvH" aria-hidden="true"><div class="hpm"><span class="hpbar"><i></i><b>홈</b></span><span class="hps"><span class="hpg"></span>{hg}</span>'
            '<span class="hpt"><i></i><i></i></span><span class="hpc"></span></div></div>')


def fx_sub(th="lt"):
    radios = "".join(_radio(k, t, s, h, k == FX_DEF) for k, t, s, h in FX)
    gls = _cap("data-gs6", [(k, n) for k, n, *_ in focus.GLASS_LV], focus.GLASS_DEF, "서리유리 세기")
    lk = _cap("data-lq2", [(f"lk:{k}", n) for k, n in LK], f"lk:{LK_DEF}", "연결 줄 두께")
    q = _cap("data-q6", [("hi", "높음"), ("mid", "보통"), ("lo", "낮음")], "hi", "연출 품질")
    hl = _cap("data-hl6", [("full", "전체 화면"), ("stage", "무대 안")], "full", "홈 배치")
    body = (top("화면 효과", left="back", sub="설정") + fx_preview(th)
            + '<div class="pad" style="gap:2px"><span class="lab6">뒤 배경 처리 — 창 · 시트를 열 때</span>'
            + f'<div role="radiogroup" aria-label="뒤 배경 처리" class="rg6">{radios}</div>'
            + f'<div class="row6 gsrow{" dis" if FX_DEF != "gls" else ""}"><span class="rtx"><b>서리유리 세기</b><small class="gsh">서리유리를 고르면 켜져요</small></span>{gls}</div>'
            + f'<div class="row6"><span class="rtx"><b>연결 줄 두께</b><small>추리 보드 · 사건 해결</small></span>{lk}</div>'
            + f'<div class="row6"><span class="rtx"><b>큰 연출</b><small>봉인 · 모래시계 · 금 리본 · 액체 은</small></span>{_sw(True, "큰 연출")}</div>'
            + f'<div class="row6"><span class="rtx"><b>연출 품질</b><small>낮음 = 발열 · 배터리 절약</small></span>{q}</div>'
            + f'<div class="row6"><span class="rtx"><b>기울이면 따라 움직임</b><small>모래시계가 기울기를 따라가요</small></span>{_sw(True, "기울이면 따라 움직임")}</div>'
            + f'<div class="row6"><span class="rtx"><b>홈 배치</b><small>무대를 끝까지 · 카드 안</small></span>{hl}</div>'
            + '<p class="foot6">시스템 「애니메이션 삭제」가 켜져 있으면 끝 그림만 보여요.</p></div>')
    return body


def fx_main():
    rows = [("palette", "테마", "탐정 · 라이트"), ("font", "글꼴", "읽기 명조"), ("quote", "용어 · 말투", "탐정 · 조수체")]
    r = "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{t}</span><small>{s}</small>{ic("chevr", 14)}</div>' for i, t, s in rows)
    hl = f'<div class="lr hl6"><span class="lic">{ic("eye", 16)}</span><span>화면 효과</span><small>어둡게만 · 큰 연출 켬</small>{ic("chevr", 14)}</div>'
    return (top("앱 설정", left="back", rule=True, serif=True) + f'<div class="pad">{sec_head("보기")}<div class="rowl">{r}{hl}</div>'
            '<p class="foot6" style="margin:0">새 줄은 「용어 · 말투」 바로 아래. 목록에는 지금 값만, 고르는 건 하위 화면에서(시안 18과 같은 틀).</p></div>')


def _crs(mn, meta_lab):
    return " · ".join(f'{n} {mn[k]:.2f}{"" if mn[k] >= 4.5 else " ✕"}' for k, n in (("ink", "본문"), ("ink2", "보조"), ("meta", meta_lab)))


def _nt_full():
    """비교용 조사 수첩 카드 — 시트 뒤까지 카드가 차 있도록 열 장(실제 앱에서도 목록은 시트 뒤로 이어짐)."""
    N = (screens.NOTES * 2)[:10]
    cards = "".join(f'<div class="icard">' + (f'<span class="pinmk">{ic("tack", 11)}</span>' if pin else "") + f'<b>{t}</b><span>{l}</span><small>{w}</small></div>' for pin, t, l, w, new in N)
    return screens.top("조사 수첩", sub="단서 · 자료", right=("search",)) + f'<div class="pad"><div class="icards">{cards}</div></div>'


def glass_compare(scene=("note", _nt_full, focus.sht_note)):
    out = []
    lv = [("old", "5판(되돌린 기준)", focus.GLASS_A0, focus.GLASS_B0, 1.6, 1.0)] + list(focus.GLASS_LV)
    for th, lab in (("lt", "라이트"), ("dk", "다크")):
        figs = ""
        for k, name, a, b, sat, bri in lv:
            old = k == "old"
            ph = focus.fz_phone(scene[0], scene[1], scene[2], th, "na")
            ph = ph.replace('<div class="ph ', '<div class="ph old58 ', 1) if old else ph.replace('<div class="ph ', f'<div data-gl="{k}" class="ph ', 1)
            if old:
                cap = f'가장 낮은 대비 {_crs(focus.min_by_alpha(a), "메타")}'
            else:
                cap = (f'글자만 {_crs(focus.min_by_alpha(a), "메타")}<br>halo + 메타 보조색 <b>{_crs(focus.min_by_alpha(a, focus.HALO, "ink2"), "메타")}</b>')
            tag = " · 처음 값 제안" if k == focus.GLASS_DEF else ""
            figs += (f'<figure class="fzf">{ph}<figcaption><b>{name}{tag}</b> · 종이 {round(a * 100)}% · 흐림 {b}px · 채도 {sat} · 밝기 {bri}'
                     + (" · 글자 halo · 잡음 2%" if not old else "") + f'<br>{cap}</figcaption></figure>')
        out.append(f'<p class="note" style="margin:10px 0 4px"><b>{lab}</b></p><div class="vrow">{figs}</div>')
    # 가장 나쁜 자리 — 시트 뒤에 먹 + 단추(넓은 먹 면)가 올 때, 가장 비치는 약하게
    worst = ""
    for th, lab in (("lt", "라이트"), ("dk", "다크")):
        ph = focus.fz_phone("board", screens.bd_ga, focus.sht_node, th, "na").replace('<div class="ph ', '<div data-gl="weak" class="ph ', 1)
        worst += f'<figure class="fzf">{ph}<figcaption><b>약하게 · {lab}</b> — 시트 오른쪽 아래 뒤에 먹 + 단추. 글자 halo가 둘레를 종이색으로 받침</figcaption></figure>'
    out.append(f'<p class="note" style="margin:14px 0 4px"><b>가장 나쁜 자리</b> — 넓은 먹 면(+ 단추)이 시트 뒤에 올 때, 가장 비치는 약하게</p><div class="vrow">{worst}</div>')
    return "".join(out)


# ═════════ 2. 연결 두께 ═════════
def _nodes(lab="연결됨 · 스승"):
    return ('<div class="mfr"><small class="meta">추리 보드</small><div class="nc" data-a="na" style="left:14px;top:62px;width:84px"><small>인물</small><b>무진</b></div>'
            f'<div class="nc" data-a="nb" style="right:14px;top:62px;width:84px"><small>인물</small><b>하늬</b></div><span class="mst" style="top:132px">{lab}</span></div>')


def thick_html():
    cards = ""
    for mid, name in (("solve0", "5판 — 사건 해결 · 연결 성공(너무 굵던 것)"), ("solve", "7판 — 같은 효과 · 고른 두께"), ("link0", "5판 — 노드 연결선 수은 줄기"), ("link", "7판 — 노드 연결선 · 고른 두께")):
        cards += (f'<figure class="cmp6"><div class="lqm lt" data-mo="{mid}" data-grp="6c">{_nodes()}<canvas class="lqo" aria-hidden="true"></canvas></div>'
                  f'<figcaption>{name}</figcaption></figure>')
    lk = _cap("data-lq2", [(f"lk:{k}", n) for k, n in LK], f"lk:{LK_DEF}", "연결 줄 두께 — 페이지 전체")
    return (f'<div class="btns" style="margin:0 0 10px;align-items:center"><span class="lt" style="display:inline-flex;align-items:center;gap:8px;font-size:13px">연결 줄 두께 {lk}</span>'
            f'<button type="button" class="play main" data-lq2="mo6c:solve0,solve,link0,link">{ic("motion", 14)}넷 다 재생</button></div>'
            f'<div class="cmpg6">{cards}</div>')


# 7판 연결 줄 두께 셋 — 가장 굵을 때(캔버스 픽셀, 불투명도 > 100)를 쉬는 굵기로 나눈 값. 5판은 19.4px(4.1배) · 10.0px(3.0배)
THICK = {"solve": ("사건 해결 · 연결 성공", "4.7px", {"thin": "1.17배 (불투명 폭 6.0px)", "mid": "1.43배 (7.3px)", "thick": "1.79배 (10.0px)"}, "19.4px · 4.1배"),
         "link": ("노드 연결선 수은 줄기", "3.3px", {"thin": "1.30배 (4.7px)", "mid": "1.49배 (6.0px)", "thick": "1.92배 (7.3px)"}, "10.0px · 3.0배")}
LK_HOW = {"thin": "부푸는 몫 0.4배 — 거의 고른 굵기로 자람", "mid": "6판 값 그대로(사건 해결: 자라는 끝 반지름 3.0 · 이음매 smin 2 / 연결선: 끝 · 머리 2.6 · 구슬 2.2 + smin 2)", "thick": "부푸는 몫 2.3배 — 맞붙을 때 통통하게"}


def thick_table():
    head = "".join(f'<th>{n}{" · 처음 값 제안" if k == LK_DEF else ""}</th>' for k, n in LK)
    rows = "".join(f'<tr><td><b>{n}</b></td><td class="n">{b}</td>' + "".join(f'<td class="n">{m[k]}</td>' for k, _ in LK) + f'<td class="n">{old}</td></tr>' for n, b, m, old in THICK.values())
    how = "<tr><td><b>어떻게</b></td><td></td>" + "".join(f'<td>{LK_HOW[k]}</td>' for k, _ in LK) + "<td>끝 반지름 7.5 + smin 9 + 방울 9</td></tr>"
    return ('<div class="scroll"><table class="mt" style="min-width:860px"><thead><tr><th>효과</th><th>쉬는 굵기(불투명 폭)</th>' + head + '<th>5판(참고)</th></tr></thead>'
            f'<tbody>{rows}{how}</tbody></table></div>'
            '<p class="note">잰 법: 1280px 화면에서 재생 중 캔버스 픽셀을 10ms마다 읽어, 두 노드 사이 세로 한 줄의 <b>불투명도 합</b>(그림자 포함)이 가장 클 때를 쉬는 때와 나눈 배율. 괄호는 불투명도 100 넘는 가장 긴 폭(캔버스 픽셀 0.67px 단위로 끊김 · 6판 표와 같은 잰 법). 5판 칸은 6판 때 잰 불투명 폭.</p>')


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


TR_ON = [
    ("wave", "장 넘기기 — 쓸고 들어와 가득 덮고, 밀려 올라가며 다음 장(9판 세 박자)", "ed_ga", "ed4", ("lt", "dk"), "960ms · 뒤 700ms", "① 쓸고 들어옴 0–345 · ② 가득 덮고 너울 345–480 · ③ 밀려 올라감 480–960ms. 거꾸로 = 위에서 밀려 내려와 덮고 → 내려가며 이전 장. 동작 줄이기 = 150ms 교차 페이드"),
    ("sun", "검은 태양 — 둥근 문이 열리고 가는 바늘이 방사", "ed_ga", "ed4", ("lt", "dk"), "900ms · 뒤 650ms", "문이 먼저 맺히고(0–220ms) 열린 뒤 바늘이 사라짐"),
    ("sweep", "수은 막이 쓸고 지나감", "lib_ga", "nt_ga", ("lt", "dk"), "760ms · 뒤 570ms", "막이 화면 가운데를 지날 때가 보이도록 앞뒤 대칭 곡선"),
]
TR_OFF = [
    ("swA", "은빛 액체 소용돌이 가 — 누른 자리에서 · 전체를 덮음", "lib_ga", "ov_ga", ("lt",), "1100ms · 뒤 825ms", "팔 다섯이 돌며 화면을 덮고, 덮인 순간 바뀐 뒤 풀림"),
    ("swB", "은빛 액체 소용돌이 나 — 가운데에서 · 전체를 덮음", "lk_ga", "nt_ga", ("lt",), "1100ms · 뒤 825ms", "누른 자리가 없는 전환용"),
    ("swC", "은빛 액체 소용돌이 다 — 가장자리만", "ed_ga", "ed4", ("lt",), "900ms · 뒤 675ms", "둘레로만 은이 돌고 가운데는 교차 페이드"),
    ("melt8", "누른 카드가 녹아 펼쳐짐 — 800ms", "lib_ga", "ov_ga", ("lt",), "800ms · 뒤 600ms", "녹기 → 퍼짐 → 드러남"),
    ("melt10", "누른 카드가 녹아 펼쳐짐 — 1000ms", "lib_ga", "ov_ga", ("lt",), "1000ms · 뒤 750ms", "녹기 → 퍼짐 → 드러남"),
    ("melt12", "누른 카드가 녹아 펼쳐짐 — 1200ms", "lib_ga", "ov_ga", ("lt",), "1200ms · 뒤 900ms", "녹기 → 퍼짐 → 드러남"),
]

TR_USE = [
    ("장 넘기기 물결(960ms · 세 박자)", "원고 다음 장 · 이전 장", "책장이 넘어가는 방향(위로)", "이전 장 = 위에서 밀려 내려와 덮고 내려가며 700ms"),
    ("검은 태양(900ms)", "기밀 서고 — 봉인을 푼 뒤 서고 안으로(한 곳만)", "드문 순간에만, 밀랍 봉인 연출에 이어서", "거꾸로(문이 닫힘) 650ms"),
    ("수은 막(760ms)", "사이드 패널에서 같은 높이 목적지를 바꿀 때 — 프로젝트 안 개요 · 원고 · 추리 보드 · 위키, 서재 패널의 서재 · 즐겨찾기 · 조사 수첩", "Material의 「건너뛰는 페이드(fade through)」 자리 — 위아래 관계가 없는 화면끼리", "반대 방향으로 570ms"),
    ("<b>홈 「열기」</b>(9판 보충 — 한 덩이로 녹아 고이고 · 퍼져 덮고 · 밀려 올라감)", "홈 → 개요(1800ms · 돌아오기 1500ms) — 홈 절 5-2", "모래시계가 한 덩이 액체로 녹아 물결 전환의 「가득 덮음」으로 이어짐(3D 무대 한 셰이더)", "거꾸로(막이 내려와 덮고 → 모여 → 천천히 굳어 모래시계)"),
    ("<b>기본 전환</b>(Material 컨테이너 변환 · 액체 없음)", "<b>서재 목록 → 프로젝트 개요</b>(예전 녹아 펼쳐짐 자리 — 홈에서 열 때는 위 「열기」) · 조사 수첩 카드 → 단서 · 추리 보드 노드 → 문서",
     "가장 잦은 이동이고 위아래(목록 → 상세) 관계라 — 누른 카드가 그대로 상세로 커지는 기본 전환을 제안(물결은 「장」, 수은 막은 「같은 높이」 뜻이라 맞지 않음)", "거꾸로(상세가 카드로)"),
    ("전환 없음", "스플래시 → 첫 화면", "스플래시 순간 효과 끝의 교차 페이드(350ms)가 이어 줌", "—"),
]


def _tr_block(tid, name, a, b, ths, ln, note, off=False):
    inner = f'<div class="trL trA">{_scr(a)}</div><div class="trL trB">{_scr(b)}</div><canvas class="lqo" aria-hidden="true"></canvas>'
    phs = "".join(f'<figure style="margin:0">' + phone(inner, f"{th} lqt tr-{tid}").replace('<div class="ph ', f'<div data-tr="{tid}" class="ph ', 1)
                  + f'<figcaption class="note" style="margin:6px 0 0">{"라이트" if th == "lt" else "다크"}</figcaption></figure>' for th in ths)
    tag = ' <span class="off6">쓰지 않음(사용자, 2026-12-09)</span>' if off else ""
    return (f'<div class="lqscr"><h4 class="serif" style="font-size:17px;margin:20px 0 4px">{name}{tag}</h4><p class="note" style="margin:0 0 8px">{ln} · {note}</p>'
            f'<div class="btns" style="margin:0 0 6px"><button type="button" class="play main" data-lq2="tr:{tid}">{ic("motion", 14)}앞으로</button>'
            f'<button type="button" class="play" data-lq2="trb:{tid}">{ic("back", 14)}뒤로(거꾸로)</button>'
            f'<button type="button" class="play" data-lq2="step:{tid}">한 단계씩</button></div>'
            f'<p class="trlab6" data-trlab="{tid}" aria-live="polite"></p><div class="lqphr">{phs}</div></div>')


def tr_html():
    out = [_tr_block(*x) for x in TR_ON]
    use = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in TR_USE)
    out.append('<h4 class="serif" style="font-size:17px;margin:22px 0 6px">어디에 쓰나</h4><div class="scroll"><table class="mt"><thead><tr><th>전환</th><th>화면 이동</th><th>까닭</th><th>뒤로 가기</th></tr></thead>'
               f'<tbody>{use}</tbody></table></div>')
    out.append('<details class="off6d"><summary><b>쓰지 않음(사용자, 2026-12-09)</b> — 소용돌이 셋 · 녹아 펼쳐짐 셋. 지우지 않고 비교용으로 남김</summary>'
               + "".join(_tr_block(*x, off=True) for x in TR_OFF) + '</details>')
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
            f'<tr><td><b>빛나는 모래시계 — 커버 폭</b></td>{cells("hg")}<td><b>60fps로 그림(7판 결정)</b> — 늘 도는 연출이라 120Hz 화면에서도 한 프레임 걸러 그림. 품질은 그대로</td></tr>'
            f'<tr><td><b>빛나는 모래시계 — 펼친 화면 폭</b></td>{cells("wide")}<td>60fps. 픽셀이 많아 여기서만 해상도 상한</td></tr>'
            f'<tr><td><b>금 액체 리본</b></td>{cells("rib")}<td><b>60fps로 그림(7판 결정)</b> · 품질 그대로</td></tr>'
            f'<tr><td><b>밀랍 봉인</b></td>{cells("seal")}<td>봉인 900 · 풀기 450ms만 움직임 → 120fps 목표, 그 밖엔 정지 그림(비용 0)</td></tr>'
            '</tbody></table></div>')
    tiers = ('<div class="scroll"><table class="mt" style="min-width:820px"><thead><tr><th>단계</th><th>해상도(픽셀 상한 배율)</th><th>레이마칭 걸음</th><th>유리 안 굴절</th><th>바닥 되비침</th><th>금 먼지 · 판 반짝임(9판: 모래시계 0 · 0)</th><th>밀랍 봉인</th></tr></thead><tbody>'
             '<tr><td><b>높음 — 기본</b></td><td>1배(커버 36만 · 펼침 56만 px 상한)</td><td>100</td><td>벽 안을 걸어 두께 · 법선</td><td>켬</td><td>모래시계 0 · 0 / 현상 액자 먼지 7개 · 깜빡임 약하게<br><span class="off6">28개 · 12개 — 쓰지 않음(사용자, 2026-12-09)</span></td><td>1배 · 그림자 표본 4</td></tr>'
             '<tr><td><b>보통</b></td><td>0.7배</td><td>80</td><td>같음</td><td>끔(환경만)</td><td>같음</td><td>0.85배 · 3</td></tr>'
             '<tr><td><b>낮음 — 발열 · 배터리 절약</b></td><td>0.45배</td><td>56</td><td>두께를 식으로(벽 안 걷기 생략)</td><td>끔</td><td>모래시계 0 · 0 / 현상 액자 먼지 7개</td><td>0.65배 · 2</td></tr>'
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
<p class="note" style="margin-top:8px"><b>이 값은 시안을 만든 데스크톱(크롬 · WebGL, 노트북 GPU)에서 잰 것입니다</b> — 「이 기기에서 단계마다 재기」를 누르면 보고 있는 기기 값으로 바뀝니다. 커버 폭 모래시계는 높음 · 보통의 픽셀 수가 같아(화면 배율이 먼저 걸림) 둘 차이는 잴 때마다 흔들리는 폭 안입니다. 이 데스크톱에서는 모래시계 · 리본이 높음에서 8ms(120Hz)는 물론 16.7ms(60Hz)도 넘습니다. 사용자 결정(7판): <b>늘 도는 모래시계 · 금 리본만 60fps로 내리고 품질은 그대로</b> — 이 페이지의 무대도 지금 60fps로 그립니다. 폰에서 16.7ms 안인지는 앱에 넣은 뒤 확인합니다. 그리기 + GPU가 끝날 때까지 기다린 시간(21프레임 가운데값, 세 번 잰 범위)이고, 칸 아래 「만 px」는 그 단계에서 실제로 그린 픽셀 수입니다. 폰(Z 폴드8)에서는 <b>앱에 넣은 뒤 실제 기기로 확인</b>합니다 — 같은 셰이더를 AGSL로 옮겨 Android GPU 프로파일러 · <code>FrameMetrics</code>로 잽니다.</p>"""


# 7판: 사용자 기기는 플렉스 모드(반쯤 펼침) 미지원 — 커버 화면과 펼친 화면만
FOLD = [
    ("접힘(커버 화면)", "보통 폰과 같음. 세로 자연 방향 · 회전 벡터 축 = 화면 축", "무대 = 화면 폭 · 높이의 60%", "세로 기준 그대로"),
    ("펼침(안쪽 큰 화면)", "정사각형에 가까운 화면 · 가로로도 많이 씀 → <code>Display.getRotation()</code>마다 <code>remapCoordinateSystem</code> 축을 바꿔야 함", "무대 = 화면 가운데 정사각형, 해상도 상한 적용", "화면 회전에 맞춰 축 바꿈"),
]


def fold_html():
    rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in FOLD)
    return ('<div class="scroll"><table class="mt" style="min-width:1000px"><thead><tr><th>화면</th><th>회전 벡터 축</th><th>모래시계 자리</th><th>기울기로 쓰는 값</th></tr></thead>'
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
    ("1", "설정 › 화면 효과(새 하위 화면)", "설정 모듈 · 창 · 시트 공통 오버레이(ui-core)", "뒤 배경 처리(처음 값 어둡게만) · 서리유리 세기 · 연결 줄 두께 · 큰 연출 · 연출 품질 · 기울이면 따라 움직임",
     "낮음 — 어둡게만이 처음 값이라 기본 비용 없음. 블러는 API 31+ 창 블러, 서리유리는 창마다 한 번 더 흐림", "1"),
    ("2", "연결 줄 두께 옵션", "추리 보드(노드 연결선) · 순간 효과 공통", "연결 줄 두께(얇게 · 보통 · 굵게)", "없음", "2"),
    ("3", "순간 효과 넷(스플래시 · 저장 · 사건 해결 · 연결 · 새 단서)", "스플래시 · 원고 편집 · 추리 보드 · 조사 수첩", "큰 연출",
     "낮음 — 2D 높이장 셰이더, 한 프레임 수 ms(데스크톱)", "3"),
    ("4", "화면 전환 셋(물결 · 검은 태양 · 수은 막)", "내비게이션 공통(화면 전환 모듈) — 「어디에 쓰나」 표대로. 나머지 이동은 Material 기본", "큰 연출(끄면 모두 기본 전환)",
     "중간 — 전환 동안 두 화면을 함께 그림", "4"),
    ("5", "밀랍 봉인", "기밀 서고 잠금 · 풀기", "큰 연출", "낮음 — 움직이는 1.4초만 셰이더, 나머지는 정지 그림", "5"),
    ("6", "금 액체 리본(60fps)", "스플래시 · 사건 해결 그림", "큰 연출 · 연출 품질", "높음 — 3D 레이마칭. 60fps(16.7ms) 안인지 실제 기기 확인", "6"),
    ("7", "빛나는 모래시계 + 기울기(60fps)", "불러오기 · 기다림 · (컨펌되면) 홈", "큰 연출 · 연출 품질 · 기울이면 따라 움직임", "높음 — 가장 무거움(유리 굴절 · 빛 산란). 60fps 안인지 실제 기기 확인 · 발열이면 낮음", "7"),
]


def plan_html():
    rows = "".join(f'<tr><td class="n">{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td><td>{e}</td><td class="n">{f}</td></tr>' for a, b, c, d, e, f in PLAN)
    return ('<div class="scroll"><table class="mt" style="min-width:1100px"><thead><tr><th>#</th><th>항목</th><th>앱 화면 · 모듈</th><th>새 설정</th><th>성능 위험</th><th>순서</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>'
            '<p class="note" style="margin-top:8px">공통 조건: 모든 액체 은 · 금 · 유리 · 밀랍은 규칙 예외(0절 1 · 3 · 9). 「큰 연출」을 끄거나 시스템 동작 줄이기면 끝 그림 · Material 기본으로. 늘 도는 모래시계 · 금 리본은 60fps(품질 그대로). AGSL로 옮긴 뒤 Z 폴드8 커버 · 펼친 화면 둘 다에서 프레임 시간을 잰 뒤 릴리스.</p>')


DECIDED = [
    ("뒤 배경 처리 — 처음 값", "「어둡게만」(배경 블러가 아님)", "<b>어둡게만</b>(흐림 없이 먹 40%). 배경 블러 · 서리유리는 고를 수 있게 남김"),
    ("서리유리", "「아니 너무 비치...는게 아니라, 너무 안비치는게 문제였는데, 뭐, 패널 이슈였을 수도 있지만. 일단 '강하게/적당히/약하게' 같은 선택식으로 두던지.(캡슐바)」",
     "6판 88% · 32px는 방향이 틀려 되돌림. <b>세기 셋(캡슐바)</b> — " + " · ".join(f"{n} 종이 {round(a * 100)}% · 흐림 {b}px" for _, n, a, b, *_ in focus.GLASS_LV)
     + ". 글자 뒤 종이색 halo + 메타는 보조색. 처음 값은 적당히 제안(사용자가 고름)"),
    ("연결 효과 두께", "「이것도 옵션으로」", "<b>캡슐바 셋</b> — 얇게 · 보통 · 굵게(잰 값은 2절 표). 처음 값은 보통 제안"),
    ("화면 전환", "장 넘기기 물결 · 검은 태양 · 수은 막 셋만", "소용돌이 셋 · 녹아 펼쳐짐 셋은 <b>쓰지 않음</b>(지우지 않고 남김). 서재 → 개요는 기본 전환 제안"),
    ("느릴 때", "「60fps로 낮춤」", "늘 도는 모래시계 · 금 리본만 60fps, 품질은 그대로(이 페이지 무대도 60fps로 그림)"),
    ("플렉스 모드", "「플렉스 미지원기기라서, 굳이 플렉스모드는 필요없어」", "테이블 · 책 자세는 뺌 — 커버 화면 · 펼친 화면만"),
    ("기울이면 따라 움직임", "줄은 따로 둠", "화면 효과 설정의 독립된 줄"),
    ("순간 효과 · 큰 연출(6판 답)", "순간 효과 넷 다 · 큰 연출 셋 다", "그대로"),
    ("홈 배치(8판)", "「(라)의 ㄱ. 그리고 (다)는 옵션으로 선택가능하게 해두면 좋을 것 같네.」", "<b>전체 화면 + 투명 시스템 바</b>가 기본, 화면 효과에 「홈 배치: 전체 화면 / 무대 안」 줄(처음 값 전체 화면). 자세히는 홈 절 확정 요약"),
    ("홈 전체 화면(라) 무대", "「근데 전역이면 그냥 검은 배경이 맞지 않나? 굳이 하얀 배경을 채택할 이유가 없는 것 같은데」", "<b>라이트 · 다크 모두 늘 먹 무대</b>(규칙 예외). 라이트에서도 상태 표시줄 · 내비게이션 아이콘은 밝은 색. 밝은 무대 ②는 <b>쓰지 않음</b>(접어 둠)"),
]


def decided_html():
    rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in DECIDED)
    return ('<div class="scroll"><table class="mt" style="min-width:900px"><thead><tr><th>항목</th><th>사용자 답</th><th>결정값</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def section(medal):
    return f"""<section class="blk" id="apply6"><div class="rxh"><h2 class="sh2">앱 반영안 (7판 확정) — 컨펌용</h2><span class="rx">(규칙 예외 포함)</span></div><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">6판 반영안의 항목을 사용자가 하나하나 직접 골랐습니다(2026-12-09, 「추천대로 하지말고」). 아래 표가 기준이고, 그 아래 절은 결정대로 고친 시안입니다. 이미 쓰지 않기로 한 것: 토글 · 스위치 액체 은, 버튼 · 검색 막대 은 테. 보류: 재질 키트. 아직 안 고름: 탭 선택 표시 · 즐겨찾기 별. 목표 기기 갤럭시 Z 폴드8(커버 · 펼친 화면). 조사: <code>research/detective-apply-v6.md</code>.</p>
<h3 class="serif" style="font-size:20px;margin:14px 0 6px">확정 요약</h3>
{decided_html()}
{credits.line("apply6")}
{HXB}
<div class="btns" style="margin:10px 0 0"><button type="button" class="play" data-lq2="slow:1" aria-pressed="false">3배 천천히(이 페이지 전체)</button></div>
<h3 class="serif" style="font-size:20px;margin:20px 0 6px">1. 설정 › 화면 효과</h3>
<p class="note">「용어 · 말투」와 같은 틀(위 미리보기 + 줄). 줄 순서: 뒤 배경 처리(라디오 셋, <b>처음 값 어둡게만</b>) · 서리유리 세기(캡슐바 — 서리유리를 골랐을 때만 켜지고, 아니면 흐리게) · 연결 줄 두께(캡슐바) · 큰 연출 · 연출 품질 · 기울이면 따라 움직임. 위 미리보기는 고르는 대로 바뀝니다 — 뒤 배경 처리 · 서리유리 세기를 누르면 「서재 위 확인 창」, 연결 줄 두께를 누르면 「추리 보드 연결」이 그 두께로 재생됩니다. 캡슐바는 회색 트랙 위에 떠 있는 완전한 알약입니다.</p>
<div class="lqphr fx6" data-fxg="a">
<figure style="margin:0">{phone(fx_main(), "lt")}<figcaption class="note" style="margin:6px 0 0">설정 목록 — 새 줄 「화면 효과」</figcaption></figure>
<figure style="margin:0">{phone(fx_sub("lt"), "lt", h=842).replace('<div class="ph ', '<div data-fxph class="ph ', 1)}<figcaption class="note" style="margin:6px 0 0">하위 화면 · 라이트 — 서리유리 · 큰 연출 줄은 <span class="rx">(규칙 예외)</span></figcaption></figure>
<figure style="margin:0">{phone(fx_sub("dk"), "dk", h=842).replace('<div class="ph ', '<div data-fxph class="ph ', 1)}<figcaption class="note" style="margin:6px 0 0">하위 화면 · 다크</figcaption></figure>
</div>
{credits.line("블러 옵션")}
<h4 class="serif" style="font-size:17px;margin:18px 0 4px">서리유리 세기 셋 — 나란히 <span class="rx">(규칙 예외)</span></h4>
<p class="note"><b>바로잡음</b>: 사용자의 처음 말은 「너무 안 비친다」였는데 6판은 거꾸로 읽어 종이를 88%로 올렸습니다. 7판은 반대로 내립니다 — 세 단계 모두 5판(58% · 흐림 18px)보다 뒤가 잘 비칩니다. 약하게는 뒤 카드 글자까지 읽히고, 강하게도 카드 · 선의 형태가 비칩니다. 대비는 <b>글자 뒤 은은한 종이색 halo</b>(text-shadow 네 겹, 먹 단추 안 글자는 제외)와 <b>메타 → 보조 글자색</b>으로 지킵니다. 캡션의 「글자만」은 halo가 없을 때, 굵은 값은 halo가 글자 둘레에 종이색 85%를 깐다고 보고 계산한 가장 낮은 대비(라이트 · 다크, 뒤 = 바탕 · 카드 면 · 칩 면 · 먹 단추 면, 스크림 10%)입니다.</p>
<p class="note"><b>「안 비쳤던」 원인 — 렌더가 아니라 값과 자리.</b> 미리보기에서 <code>backdrop-filter</code>는 제대로 걸려 있었습니다(계산된 값 확인, 시트와 뒤 화면 사이에 필터 · 투명도 · will-change 같은 「뒤 화면을 끊는」 조상 없음, 먹 + 단추는 5판에서도 흐린 얼룩으로 비침). 비치지 않은 까닭은 ① 흐림 18px가 11–13px 글자 · 1px 선을 종이색으로 뭉개고 ② 그 위를 종이 58%가 한 번 더 덮어 남는 차이가 몇 %뿐이었고 ③ 시트 · 창이 뒤 화면의 빈 곳(보드 빈 판 · 목록 아래)에 놓여 비칠 것이 적었기 때문입니다. 그래서 7판은 흐림을 4–10px로 줄이고 종이를 24–44%로 내렸습니다.</p>
{glass_compare()}
{credits.line("서리유리 보완")}
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">2. 연결 줄 두께 — 옵션 셋</h3>
<p class="note">사용자: 「이것도 옵션으로」. 캡슐바로 얇게 · 보통 · 굵게를 고릅니다(이 페이지 전체 · 설정 시안 · 4판 보드 폰이 함께 바뀜). 쉬는 굵기는 셋 다 같고, 자라며 맞붙을 때 <b>부푸는 몫</b>만 다릅니다. 처음 값은 보통을 제안합니다. 같은 계열(노드 연결선 수은 줄기)도 같은 단계를 따릅니다.</p>
{thick_html()}
{thick_table()}
{credits.line("연결 두께")}
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">3. 순간 효과 넷 — 앱 화면 위에서 그 순간 그대로</h3>
<p class="note">각 폰은 끝 상태(실제 앱 화면)로 쉬고 있다가 「그 순간 재생」을 누르면 그 순간만 액체 은이 지나갑니다. 끝나면 은은 사라지고 앱의 보통 표시(금 선 · 「저장됨」 · 연결선 · 별)가 남습니다. 사건 해결의 줄은 위 연결 줄 두께를 따릅니다.</p>
{mo_html()}
{credits.line("저장")}
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">4. 화면 전환 — 셋만</h3>
<p class="note">사용자 선택: <b>장 넘기기 물결 · 검은 태양 · 수은 막</b>. 6판에서 고친 대로 시간을 고르게 흘리고 단계마다 곡선을 줍니다(점멸처럼 보이지 않게). 「한 단계씩」은 누를 때마다 다음 단계 자리에서 멈추고, 「뒤로」는 같은 길을 거꾸로 75% 길이로. 셋에 맞지 않는 이동은 Material 기본 전환으로 둡니다(아래 표).</p>
<p class="note"><b>9판 — 물결에 「가득 덮음」 중간 단계</b>(사용자: 「화면 전환 효과에 파도처럼 액체 은이 쓸고 지나가는게 있잖아, 그거 중간단계를 하나 넣으면 어떨까? 은빛 액체가 쓸고 지나가며 화면 전역을 은빛 액체로 뒤덮고, 거기서 한번더 밀려올라가며(혹은 밀려내려가며) 다음 기능이 열리는거지.」): ① 쓸고 들어옴 345ms(물결 경계가 아래에서 위로 — 예전 물결의 앞 절반과 같은 속도) · ② <b>가득 덮고 135ms</b> 너울(넓은 출렁임으로 반사가 한 번 흐름 — 200ms를 넘기면 「멈췄다」로 읽혀 기다림이 되어 짧게) · ③ 밀려 올라감 480ms(가장 길게 — 다음 장이 주인공). 합 960ms(예전 820ms + 140ms, 늘어난 몫은 거의 덮인 시간). 거꾸로 700ms = 위에서 밀려 내려와 덮고 → 내려가며 이전 장. 동작 줄이기 = 150ms 교차 페이드. <b>확정(사용자, 2026-12-09 — 물결에만)</b>: 검은 태양 · 수은 막은 그대로. 까닭(제안 때): 검은 태양은 「문이 열린다」 비유라 가득 덮음이 문을 가려 맞지 않음 — 넣지 않음을 제안. 수은 막은 「같은 높이 화면끼리」 가벼운 이동이라 덮는 시간이 자주 쌓이면 무거움 — 넣지 않음을 제안(넣는다면 가득 덮음 80ms로 짧게).</p>
{tr_html()}
{credits.line("소용돌이")}
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">5. 큰 연출 셋 — 실시간 렌더 · 품질 단계 · 기울기</h3>
<p class="note">목표 기기 = 갤럭시 Z 폴드8. <b>기본은 품질 높음</b>이고, 펼친 화면처럼 픽셀이 많을 때만 해상도 상한으로 줄입니다. 「보통」은 바닥 되비침만 끄고 해상도 0.7배, 「낮음」은 발열 · 배터리 절약용입니다. <b>늘 도는 모래시계 · 금 리본은 60fps</b>(사용자 결정, 품질 그대로). 단추로 바꾸면 이 절 · 4판 무대 · 밀랍 봉인이 함께 바뀝니다.</p>
{big_html()}
{credits.line("자이로")}
<h4 class="serif" style="font-size:17px;margin:18px 0 6px">기울기 — 범위 · 감쇠 · 커버 · 펼친 화면</h4>
<p class="note">중력 각 ±35°(유리는 그 반 ±18° — 매달린 그릇처럼 늦게 따라감) · 앞뒤 ±8.6°. 스프링(강성 60 · 감쇠비 0.7)으로 따라가 흔들리다 멈춥니다. 속 액체는 낮은 쪽으로 쏠리고, 목에서 떨어지는 줄기 · 매달린 실 넷 · 빛줄기의 긴 쪽이 화면의 중력 방향을 따릅니다. 「기울이면 따라 움직임」을 끄거나 동작 줄이기면 0°로 고정하고 센서도 켜지 않습니다. 웹 시안은 끌기를 늘 함께 두고, 센서 값이 2초 안에 오지 않으면 끌기만 씁니다(이 아티팩트 화면이 센서 이벤트를 받는지는 확인하지 못함). 사용자 기기는 플렉스 모드 미지원이라 반쯤 펼친 자세는 다루지 않습니다.</p>
{fold_html()}
<pre class="cm" style="margin-top:10px">{_e(GYRO_MEMO)}</pre>
<h4 class="serif" style="font-size:17px;margin:18px 0 6px">AGSL 옮기기 · API 33 미만</h4>
<pre class="cm">{_e(AGSL_MEMO)}</pre>
<h3 class="serif" style="font-size:20px;margin:24px 0 6px">6. 반영 계획표 — 7판 결정대로</h3>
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
.cap6{flex:none}.cap6 span{cursor:pointer;white-space:nowrap}.cap6 span:focus-visible{outline:2px solid var(--acc);outline-offset:1px}
.gsrow.dis .cap6{opacity:.38;pointer-events:none}.gsrow:not(.dis) .gsh{display:none}.gsrow.dis .gsh{display:inline}
.pvB{position:absolute!important;inset:0;height:auto!important;border-radius:0!important;box-shadow:none!important;opacity:0;pointer-events:none;transition:opacity .2s linear}
.pv6.th .pvB{opacity:1}.pv6 .pvc2{display:none}.pv6.th .pvc2{display:inline}.pv6.th .pvc1{display:none}
.pv6 .pvc3{display:none}.pv6.hm .pvc3{display:inline}.pv6.hm .pvc1,.pv6.hm .pvc2{display:none}
.pvH{position:absolute;inset:0;background:var(--sc);display:grid;place-items:center;opacity:0;pointer-events:none;transition:opacity .2s linear}
.pv6.hm .pvH{opacity:1}.pv6.hm .pvB{opacity:0}
.hpm{position:relative;width:84px;height:138px;border-radius:14px;background:var(--bg);overflow:hidden;box-shadow:0 0 0 1px var(--line2)}
.hpbar{position:absolute;left:0;right:0;top:0;height:24px;display:flex;align-items:center;gap:6px;padding:0 8px;font-size:9px;color:var(--ink);z-index:2;transition:color .3s}
.hpbar i{width:9px;height:6px;border-top:1.5px solid currentColor;border-bottom:1.5px solid currentColor}
.hps{position:absolute;left:6px;right:6px;top:26px;height:66px;border-radius:9px;background:var(--inv);color:var(--glow);display:grid;place-items:center;overflow:hidden;transition:all .32s cubic-bezier(.2,0,0,1)}
.hps svg{height:52%;position:relative}
.hpg{position:absolute;inset:0;background:radial-gradient(closest-side,color-mix(in srgb,var(--glow) 55%,transparent),transparent 75%)}
.hpt{position:absolute;left:12px;right:12px;top:98px;display:flex;flex-direction:column;align-items:center;gap:4px;z-index:2}
.hpt i{display:block;height:5px;border-radius:3px;background:var(--line2);width:70%}.hpt i+i{width:45%}
.hpc{position:absolute;left:20px;right:20px;bottom:9px;height:10px;border-radius:6px;background:var(--ink);z-index:2}
.pv6[data-hl="full"] .hps{left:0;right:0;top:0;height:100%;border-radius:0}
.pv6[data-hl="full"] .hpbar{color:var(--onInv)}.pv6[data-hl="full"] .hpbar b{display:none}
.pv6[data-hl="full"] .hpt i{background:color-mix(in srgb,var(--onInv) 45%,transparent)}.pv6[data-hl="full"] .hpc{background:var(--onInv)}
.dk .hps{background:var(--bg);box-shadow:inset 0 0 0 1px var(--line2)}.dk .pv6[data-hl="full"] .hps{box-shadow:none}
.pvH{padding-top:30px;box-sizing:border-box}.dk .pv6[data-hl="full"] .hpbar{color:var(--ink)}
.pv6 .pvB .mfr{padding:10px 14px}.pv6 .pvB .nc{top:58px!important}.pv6 .pvB .mst{top:122px!important}
.off6{font:600 12px 'Noto Sans KR',sans-serif;color:var(--ink2);background:var(--sc);border-radius:999px;padding:2px 9px;vertical-align:middle;margin-left:4px}
details.off6d{margin-top:22px;border-top:1px solid var(--line);padding-top:10px}details.off6d>summary{cursor:pointer;font-size:14px;color:var(--ink2)}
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
    g.querySelectorAll('.gsrow').forEach((x) => x.classList.toggle('dis', k !== 'gls'));
    g.querySelectorAll('[data-fxpv]').forEach((p) => p.classList.remove('th', 'hm'));
  }
  // 8판 홈 배치(캡슐바) — 미리보기를 「홈 배치」로 바꾸고 전체 화면 / 무대 안을 바로 보여 줌
  const hl = e.target.closest('[data-hl6]');
  if (hl) { const g = hl.closest('[data-fxg]'), k = hl.dataset.hl6;
    g.querySelectorAll('[data-hl6]').forEach((x) => { const on = x.dataset.hl6 === k; x.classList.toggle('on', on); x.setAttribute('aria-checked', on ? 'true' : 'false'); });
    g.querySelectorAll('[data-fxpv]').forEach((p) => { p.dataset.hl = k; p.classList.remove('th'); p.classList.add('hm'); }); }
  // 7판 서리유리 세기(캡슐바) — 미리보기의 data-gl을 바꿈
  const gs = e.target.closest('[data-gs6]');
  if (gs) { const g = gs.closest('[data-fxg]'), k = gs.dataset.gs6;
    g.querySelectorAll('[data-gs6]').forEach((x) => { const on = x.dataset.gs6 === k; x.classList.toggle('on', on); x.setAttribute('aria-checked', on ? 'true' : 'false'); });
    g.querySelectorAll('[data-fxpv]').forEach((p) => { p.dataset.gl = k; p.classList.remove('th', 'hm'); }); }
  // 연결 줄 두께(캡슐바, 페이지 전체 상태는 LQ2가 맡음) — 설정 시안 안에서 누르면 미리보기를 「추리 보드 연결」로
  const lk = e.target.closest('[data-lq2^="lk:"]');
  if (lk && lk.closest('[data-fxg]')) lk.closest('[data-fxg]').querySelectorAll('[data-fxpv]').forEach((p) => { p.classList.add('th'); p.classList.remove('hm'); });
  const s = e.target.closest('.sw6');
  if (s) { const on = !s.classList.contains('on'); const lab = s.getAttribute('aria-label');
    s.closest('[data-fxg]').querySelectorAll(`.sw6[aria-label="${lab}"]`).forEach((x) => { x.classList.toggle('on', on); x.setAttribute('aria-checked', on ? 'true' : 'false'); }); }
  const q = e.target.closest('[data-q6]');
  if (q) q.closest('[data-fxg]').querySelectorAll('[data-q6]').forEach((x) => { const on = x.dataset.q6 === q.dataset.q6; x.classList.toggle('on', on); x.setAttribute('aria-checked', on ? 'true' : 'false'); });
});
document.addEventListener('keydown', (e) => { const s = e.target.closest && e.target.closest('.sw6, .cap6 [role=radio]'); if (s && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); s.click(); } });
"""
