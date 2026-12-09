"""홈 — 프로젝트 넘기기(새 화면 · 컨펌용 시안, 2026-12-09).

사용자(코디네이터를 통해): 「홈(서재)에서, 좌우 슬라이드로 프로젝트를 바꿀 수 있으면 좋을 것 같은데, 저 유리시계가 떠있고,
좌우 스와이프하면 색상과 프로젝트 텍스트만 은은하게 바뀌는거야. 끝까지 넘겼는데도 안나오면, 그건 회색빛(빛나지 않음)이 되어
가운데 + 버튼을 띄우는거지. 뭐, 프로젝트가 많아지면 관리하기 힘들 수 있으니까, 지금의 서재 항목을 '서재'로 빼고, 새로 구축할걸 '홈'으로 만들면 되겠네.」

가운데 모래시계 = 6판 빛나는 수정 모래시계(liquid.py hgBuild, 실시간 · 기울기). 홈 무대는 liquid.py의 `.hm6` 등록(hgHome)이
host의 data-hue · data-lit을 읽어 빛 색 · 켜짐만 바꾼다(셰이더 uHue · TN()). 조사: research/home-carousel.md
"""
import html as _h

from base import ic, phone, wide, top, cap_rule
import credits

_e = _h.escape

# 최근 수정순 — 보관 · 기밀 서고 프로젝트는 홈에 나오지 않음. 색 = 표지 바탕색(탐정 테마 강조 계열)
# (이름, 한 줄 소개, 메타, 라이트 점, 다크 점 = 빛 색)
HP = [("유리등 항로", "등대섬 항해사들이 꺼진 등을 쫓는 이야기", "3장 · 첫 번째 등 · 어제", "#3A4A8C", "#8FB2F2", "남보라"),
      ("소금 공국 연대기", "소금으로 세운 나라의 마지막 백 년", "위키 41 · 사건 12 · 12월 6일", "#76685A", "#C2AE98", "금"),
      ("잿빛 정원의 아이들", "온실에 남은 아이들의 한여름", "2장 · 온실 · 12월 2일", "#6E6491", "#BDB6CF", "라일락"),
      ("등대지기 노트", "조사 수첩에서 시작한 짧은 기록", "단서 9 · 11월 28일", "#6C46C4", "#8F72E6", "보라 발광")]
NEW = ("새 프로젝트", "여기서 새 사건을 시작해요", "")

NAMES = [("표준", "홈", "—", "일반 앱의 첫 화면 이름 그대로(Android · iOS 「홈」)"),
         ("탐정", "사무소", "책상", "베이커가 탐정 「사무소」 — 사건을 받아 들고 나가는 곳. 서재(책장 · 정리)와 겹치지 않음. 두 글자 「책상」도 후보"),
         ("탐정 몰입", "수사 본부", "응접실", "사건부(프로젝트)를 고르고 출동하는 곳. 「응접실」은 의뢰인을 맞는 방 — 더 조용한 쪽")]

TASKS = [("지금 프로젝트 열기", "가 · 다: 「이어 쓰기」 단추(이름 아래) / 나: 모래시계 누르기", "TalkBack 동작 「열기」 · 두 번 누르기", "모래시계 누르기는 가 · 다에서도 열림(덤) — 주 경로는 글자 단추"),
         ("다른 프로젝트로", "모래시계 · 글자 위를 좌우로 쓸기", "‹ › 단추(48dp) · 키보드 ← → · TalkBack 동작 「다음 · 이전 프로젝트」", "쓸기 영역은 화면 가장자리 24dp 안쪽(시스템 뒤로 가기와 겹치지 않게)"),
         ("몇 번째인지", "가: 점(끝에 작은 +) / 나: 「2 / 4」 숫자 / 다: 짧은 막대", "읽는 말 「소금 공국 연대기, 4개 가운데 2번째」", "점은 7개까지 — 넘으면 숫자로"),
         ("새 프로젝트", "끝까지 넘겨 회색 모래시계 가운데 + / 프로젝트가 없으면 처음부터", "+ 단추 이름 「새 프로젝트」", "서재의 + 와 같은 흐름(이름 · 표지)"),
         ("서재로(전체 · 정리 · 보관)", "사이드 패널 「서재」 · 홈 안의 서재 단추 하나", "패널 · 단추 둘 다 이름 있음", "정리 · 보관 · 기밀 서고는 서재에서만")]

MOTION = [("손가락을 따라", "글자: 나가는 이름은 처음 절반에 사라지고 들어오는 이름은 나머지 절반에 나타남(건너뛰는 페이드 · 겹치지 않음, + 4px 흐름) · 빛 색: 두 색을 밝기 1로 맞춘 RGB 선형 보간", "손가락 그대로(지연 없음)", "—"),
          ("놓은 뒤 자리 잡기", "가까운 쪽(빠르게 튕기면 다음 쪽)으로", "320ms · 강조 감속 (0.05, 0.7, 0.1, 1)", "동작 줄이기: 바로 그 쪽, 글자만 150ms 페이드"),
          ("‹ › · 키보드", "한 쪽 이동", "420ms · 표준 (0.2, 0, 0, 1)", "같음(150ms 페이드)"),
          ("빛 끄기(회색 + 칸으로)", "빛 세기 1 → 0, 빛 색 → 은회색, 다 꺼지면 모래가 멈춤. + 단추는 빛이 반쯤 꺼진 뒤 0.92배 → 1배 + 페이드", "빛 700ms · 강조 감속 / + 단추 200ms(250ms 뒤)", "바로 꺼진 그림 + 단추"),
          ("빛 켜기(+ 칸에서 돌아옴)", "빛 세기 0 → 1, 모래가 멈춘 자리에서 다시 흐름", "400ms · 표준 감속", "바로 켜진 그림"),
          ("3배 천천히", "위 시간 모두 3배(페이지 전체 한 상태 — 앱 반영안 절의 단추와 같음)", "—", "—")]


def _texts(layer_cls=""):
    out = ""
    for k, (n, intro, meta, lt, dk, _) in enumerate(HP + [NEW + ("", "", "")]):
        dot = f'<i class="hmdot" style="--pc:{lt};--pd:{dk}"></i>' if k < len(HP) else ""
        out += (f'<div class="hmt{" new" if k == len(HP) else ""}" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}">'
                f'<b class="serif">{dot}{_e(n)}</b><span>{_e(intro)}</span>' + (f'<small class="meta">{_e(meta)}</small>' if meta else "") + '</div>')
    return f'<div class="hmts {layer_cls}">{out}</div>'


def _stage(cls="", bud=110000, arrows=True):
    arr = (f'<button type="button" class="hma l" data-hm="prev" aria-label="이전 프로젝트">{ic("chev", 18, 2, "transform:rotate(90deg)")}</button>'
           f'<button type="button" class="hma r" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 2)}</button>') if arrows else ""
    return (f'<div class="lqst hm6 {cls}" data-bud="{bud}" data-lit="1" data-hue="1,1,1,0">'
            f'<div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>'
            f'<button type="button" class="hmplus" data-hm="new" aria-label="새 프로젝트" tabindex="-1">{ic("plus", 26, 2)}</button>{arr}</div>')


FB = ('<svg viewBox="-60 -100 120 200" height="56%" aria-hidden="true"><path d="M-50-90H50L45-56 5-6V6L45 56 50 90H-50L-45 56-5 6V-6L-45-56Z" fill="none" stroke="currentColor" stroke-width="1.4" opacity=".7"/></svg>')


def _dots():
    return ('<div class="hmdots" aria-hidden="true">' + "".join(f'<i data-k="{k}"></i>' for k in range(len(HP)))
            + f'<i class="pl" data-k="{len(HP)}">{ic("plus", 8, 2.6)}</i></div>')


def _bars():
    return '<div class="hmbars" aria-hidden="true">' + "".join(f'<i data-k="{k}"></i>' for k in range(len(HP) + 1)) + '</div>'


def _toast():
    return '<div class="hmtoast" aria-live="polite"></div>'


def _sw_attrs():
    return ('class="hmsw" tabindex="0" role="group" aria-roledescription="프로젝트 넘기기" '
            f'aria-label="{_e(HP[0][0])}, {len(HP)}개 가운데 1번째. 좌우 화살표로 넘기기, Enter로 열기"')


def lay_ga(th):
    """가 — 글은 아래 · 이어 쓰기 줄 · 점."""
    body = (top("홈", right=(f'<span class="hmlib">{ic("book", 18)}서재</span>',), serif=True, size=20)
            + f'<div {_sw_attrs()}>{_stage("ga")}{_texts()}{_dots()}</div>'
            + f'<div class="hmgo"><span class="btn ink hmcta" data-hm="open">{ic("pen", 16)}이어 쓰기</span></div>{_toast()}')
    return phone(body, th).replace('<div class="ph ', '<div data-hmp="ga" class="ph hm ', 1)


def lay_na(th):
    """나 — 이름은 위 · 모래시계를 누르면 열림 · 숫자."""
    body = (top("홈", right=("book",), serif=True, size=20)
            + f'<div {_sw_attrs()}>{_texts("up")}{_stage("na", arrows=False)}<small class="hmhint">모래시계를 눌러 열기</small></div>'
            + f'<div class="hmnum"><button type="button" class="hma2" data-hm="prev" aria-label="이전 프로젝트">{ic("chev", 18, 2, "transform:rotate(90deg)")}</button>'
            f'<b class="hmn">1 / {len(HP)}</b><button type="button" class="hma2" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 2)}</button></div>{_toast()}')
    return phone(body, th).replace('<div class="ph ', '<div data-hmp="na" class="ph hm ', 1)


def lay_da(th):
    """다 — 꽉 찬 먹 무대 · 글은 무대 안 · 막대."""
    body = (top("홈", right=("book",), serif=True, size=20)
            + f'<div {_sw_attrs()}><div class="hmcard">{_bars()}{_stage("da")}{_texts("on")}'
            f'<div class="hmgo on"><span class="hmcta2" data-hm="open">이어 쓰기 {ic("chevr", 14, 2)}</span></div></div></div>{_toast()}')
    return phone(body, th).replace('<div class="ph ', '<div data-hmp="da" class="ph hm ', 1)


PAPER = "#F4F1EA"   # 밝은 무대 = 금 옅은 면(gold.tintLight) — 종이빛 실내


def _fb_texts():
    out = ""
    for k, (n, intro, meta, lt, dk, _) in enumerate(HP + [NEW + ("", "", "")]):
        out += (f'<div class="hmt{" new" if k == len(HP) else ""}" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}">'
                f'<b class="serif">{_e(n)}</b><span>{_e(intro)}</span>' + (f'<small>{_e(meta)}</small>' if meta else "") + '</div>')
    return f'<div class="hmts fbt">{out}</div>'


def _fb_sb(immersive):
    """시스템 바 — (ㄱ) 투명 · 글자는 무대 밝기에 맞춤 / (ㄴ) 몰입 모드로 숨김. 커버 화면 펀치홀은 둘 다(하드웨어)."""
    hole = '<i class="fbhole" aria-hidden="true"></i>'
    if immersive:
        return hole + '<span class="fbpeek" aria-hidden="true">가장자리에서 쓸면 잠깐 보임</span>'
    return hole + ('<div class="sb fbsb"><span>9:41</span><span class="sbi"><i style="width:12px"></i><i style="width:9px"></i>'
                   '<i style="width:16px;border-radius:2px"></i></span></div>')


def _safe(wide_=False):
    """안전 영역 보기 — 상태 표시줄 · 카메라 구멍 · 옆 제스처 · 아래 제스처 띠(점선)."""
    return ('<div class="fbsafe" aria-hidden="true"><i class="s-top"></i><i class="s-cut"></i><i class="s-l"></i><i class="s-r"></i><i class="s-bot"></i>'
            + ('<i class="s-udc"></i>' if wide_ else "") + '</div>')


def lay_fb(th, immersive=False, bright=False):
    """라 — 전체 화면(엣지 투 엣지). 무대만 끝까지, 글자 · 단추 · 표시는 안전 영역 안."""
    bg = f' data-bgc="{PAPER}"' if bright else ""
    stage = (f'<div class="lqst hm6 fb" data-bud="160000" data-lit="1" data-hue="1,1,1,0"{bg}><div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
             '<canvas role="img" aria-label="빛나는 수정 모래시계 — 화면 끝까지 꽉 찬 무대"></canvas>'
             f'<button type="button" class="hmplus" data-hm="new" aria-label="새 프로젝트" tabindex="-1">{ic("plus", 26, 2)}</button></div>')
    ctl = (f'<div class="fbtop"><span class="fbi" role="button" tabindex="0" aria-label="메뉴">{ic("menu", 20)}</span>'
           f'<span class="fbi" role="button" tabindex="0" aria-label="서재">{ic("book", 19)}</span></div>'
           f'<div class="fbbot">{_fb_texts()}<div class="fbrow"><button type="button" class="fba" data-hm="prev" aria-label="이전 프로젝트">{ic("chev", 18, 2, "transform:rotate(90deg)")}</button>'
           f'<span class="fbcta hmgo" data-hm="open">{ic("pen", 15)}이어 쓰기</span>'
           f'<button type="button" class="fba" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 2)}</button></div>{_dots()}</div>')
    cls = f'fbm{" imm" if immersive else ""}{" bright" if bright else ""}'
    body = f'<div {_sw_attrs().replace("class=" + chr(34) + "hmsw" + chr(34), "class=" + chr(34) + "hmsw fbsw" + chr(34))}>{stage}</div>{_fb_sb(immersive)}{ctl}{_safe()}{_toast()}'
    return phone(body, th, sb=False).replace('<div class="ph ', f'<div data-hmp="fb" class="ph hm {cls} ', 1)


def wide_fb(th, bright=False):
    """펼친 화면 전체 화면 — 무대가 넓어 빛줄기 · 매달린 실이 폭을 따라 넓게. 글자는 왼쪽 아래, 요약은 오른쪽(둘 다 안전 영역 안)."""
    bg = f' data-bgc="{PAPER}"' if bright else ""
    stage = (f'<div class="lqst hm6 fb wfb" data-bud="230000" data-hs=".5" data-lit="1" data-hue="1,1,1,0"{bg}><div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
             '<canvas role="img" aria-label="펼친 화면 끝까지 꽉 찬 모래시계 무대"></canvas>'
             f'<button type="button" class="hmplus" data-hm="new" aria-label="새 프로젝트" tabindex="-1">{ic("plus", 26, 2)}</button></div>')
    sums = ""
    for k, (n, intro, meta, lt, dk, _) in enumerate(HP + [NEW + ("", "", "")]):
        last = k == len(HP)
        chs = "" if last else "".join(f'<div class="hmch">{ic("pen", 13)}<span>{c}</span></div>' for c in (("3장 · 첫 번째 등", "2장 · 여름별") if k == 0 else ("최근 문서 · 하나", "최근 문서 · 둘")))
        sums += (f'<div class="hmsum{" new" if last else ""}" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><small class="hmsh">최근에 쓴 곳</small>{chs}</div>') if not last else f'<div class="hmsum new" data-k="{k}" aria-hidden="true"></div>'
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i class="hmdot" style="--pc:{lt};--pd:{dk}"></i>{_e(n)}</button>' for k, (n, _, _, lt, dk, _) in enumerate(HP))
    ctl = (f'<div class="fbtop"><span class="fbi" role="button" tabindex="0" aria-label="메뉴">{ic("menu", 20)}</span>'
           f'<span class="fbi" role="button" tabindex="0" aria-label="서재">{ic("book", 19)}</span></div>'
           f'<div class="fbbot wl">{_fb_texts()}<div class="fbrow"><button type="button" class="fba" data-hm="prev" aria-label="이전 프로젝트">{ic("chev", 18, 2, "transform:rotate(90deg)")}</button>'
           f'<span class="fbcta hmgo" data-hm="open">{ic("pen", 15)}이어 쓰기</span><button type="button" class="fba" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 2)}</button></div>{_dots()}</div>'
           f'<div class="fbside"><div class="hmsums">{sums}</div><small class="hmsh">프로젝트 바로 가기</small><div class="hmjs">{jump}</div></div>')
    sw = _sw_attrs().replace('class="hmsw"', 'class="hmsw fbsw"')
    inner = f'<div {sw}>{stage}</div>{_fb_sb(False)}{ctl}{_safe(True)}{_toast()}'
    cls = f'fbm wfbm{" bright" if bright else ""}'
    return (f'<div data-hmp="fbw" class="ph hm wide {cls} {th}" style="width:760px;height:470px"><div class="pin">{inner}</div><div class="gbar"></div></div>')


def panel_phone(th):
    items = [("hour", "홈"), ("book", "서재"), ("star", "즐겨찾기"), ("note", "조사 수첩"), ("lock", "기밀 서고")]
    rows = "".join(f'<div class="spi{" on" if t == "홈" else ""}">{ic(i, 16)}<span>{t}</span></div>' for i, t in items)
    sp = (f'<div class="sp hmsp"><b class="serif spn">Civilight</b>{cap_rule("80%", "var(--markB)", "cap band")}{rows}'
          f'<div class="spi set">{ic("set", 16)}<span>앱 설정</span></div></div>')
    return phone(f'<div class="hmback">{top("홈", serif=True, size=20)}</div><div class="hmscrim"></div>{sp}', th)


def wide_home(th):
    """펼친 화면 — 패널(늘 보임) · 무대 · 옆 요약."""
    items = [("hour", "홈"), ("book", "서재"), ("star", "즐겨찾기"), ("note", "조사 수첩"), ("lock", "기밀 서고")]
    rows = "".join(f'<div class="spi{" on" if t == "홈" else ""}">{ic(i, 16)}<span>{t}</span></div>' for i, t in items)
    sp = (f'<div class="sp" style="width:150px"><b class="serif spn">Civilight</b>{cap_rule("80%", "var(--markB)", "cap band")}{rows}'
          f'<div class="spi set">{ic("set", 16)}<span>앱 설정</span></div></div>')
    sums = ""
    for k, (n, intro, meta, lt, dk, _) in enumerate(HP + [NEW + ("", "", "")]):
        last = k == len(HP)
        chs = "" if last else "".join(f'<div class="hmch">{ic("pen", 13)}<span>{c}</span></div>' for c in (("3장 · 첫 번째 등", "2장 · 여름별", "1장 · 북항") if k == 0 else ("최근 문서 · 하나", "최근 문서 · 둘")))
        sums += (f'<div class="hmsum{" new" if last else ""}" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}">'
                 + (f'<b class="serif">{_e(n)}</b><span>{_e(intro)}</span>' if not last else f'<b class="serif">{_e(n)}</b><span>{_e(intro)}</span>')
                 + (f'<small class="meta">{_e(meta)}</small><small class="hmsh">최근에 쓴 곳</small>{chs}<span class="btn ink hmcta" data-hm="open">{ic("pen", 16)}이어 쓰기</span>' if not last
                    else f'<span class="btn ink hmcta" data-hm="new">{ic("plus", 16)}새 프로젝트</span>') + '</div>')
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i class="hmdot" style="--pc:{lt};--pd:{dk}"></i>{_e(n)}</button>' for k, (n, _, _, lt, dk, _) in enumerate(HP))
    inner = (sp + f'<div class="hmwmain"><div {_sw_attrs()}>{_stage("wd", bud=200000)}{_dots()}</div></div>'
             f'<div class="hmside"><div class="hmsums">{sums}</div><small class="hmsh">프로젝트 바로 가기</small><div class="hmjs">{jump}</div></div>{_toast()}')
    return wide(inner, th, w=760, h=470).replace('<div class="ph wide ', '<div data-hmp="wd" class="ph hm wide ', 1)


def _tbl(head, rows):
    return ('<div class="scroll"><table class="mt"><thead><tr>' + "".join(f"<th>{x}</th>" for x in head) + '</tr></thead><tbody>'
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def section(medal):
    lays = [("ga", "가 — 글은 아래 · 「이어 쓰기」 단추 · 점", lay_ga, "홈 가",
             "모래시계 → 이름 · 한 줄 소개 · 메타 → 점(끝에 작은 +) → 이어 쓰기. 위 막대 오른쪽 「서재」 글자 단추. 가장 익숙한 순서(날씨 앱처럼 넘기기 + 목록 단추). 규칙 안에서는 이 안이 좋음 — 글 순서 · 단추는 라가 그대로 이어받음"),
            ("na", "나 — 이름은 위 · 모래시계를 누르면 열림 · 숫자", lay_na, "홈 나",
             "이름을 먼저 읽고 아래 큰 모래시계를 누르면 열림. 이어 쓰기 단추가 없어 가장 조용함. 위치는 「‹ 2 / 4 ›」 한 줄 — 누르는 게 열기라는 걸 처음엔 알기 어려워 작은 안내 글자를 둠"),
            ("da", "다 — 꽉 찬 먹 무대 · 글은 무대 안 · 막대", lay_da, "홈 다",
             "화면 대부분이 먹 무대(넓은 면 먹) — 모래시계 빛이 가장 크게 보임. 막대 표시는 위에, 이름 · 이어 쓰기는 무대 아래쪽에 흰 글자. ‹ › 는 무대 양옆")]
    figs = ""
    for key, name, fn, ck, note in lays:
        figs += (f'<h4 class="serif" style="font-size:17px;margin:22px 0 4px">{name}</h4><p class="note" style="margin:0 0 8px">{note}</p>'
                 f'<div class="lqphr hmrow">'
                 + "".join(f'<figure style="margin:0">{fn(th)}<figcaption class="note" style="margin:6px 0 0">{"흰 종이(라이트)" if th == "lt" else "먹(다크)"}</figcaption></figure>' for th in ("lt", "dk"))
                 + f'</div>{credits.line(ck)}')
    names = _tbl(["용어 셋", "홈 이름(제안)", "다른 후보", "까닭"], [(a, f"<b>{b}</b>", c, d) for a, b, c, d in NAMES])
    fbg = "".join(f'<figure style="margin:0">{x}<figcaption class="note" style="margin:6px 0 0">{c}</figcaption></figure>' for x, c in (
        (lay_fb("lt"), "라이트 · 먹 무대(확정) <span class=\"rx\">(규칙 예외)</span>"), (lay_fb("dk"), "다크 · 먹 무대(확정)")))
    fboff = "".join(f'<figure style="margin:0">{x}<figcaption class="note" style="margin:6px 0 0">{c}</figcaption></figure>' for x, c in (
        (lay_fb("lt", bright=True), "라이트 · 밝은 무대 ② — 쓰지 않음"), (wide_fb("lt", bright=True), "펼친 화면 · 밝은 무대 ② — 쓰지 않음")))
    fbn = "".join(f'<figure style="margin:0">{x}<figcaption class="note" style="margin:6px 0 0">{c}</figcaption></figure>' for x, c in (
        (lay_fb("lt", immersive=True), "라이트 · 먹 무대 · 몰입"), (lay_fb("dk", immersive=True), "다크 · 몰입")))
    fbw = "".join(f'<figure style="margin:0">{x}<figcaption class="note" style="margin:6px 0 0">{c}</figcaption></figure>' for x, c in (
        (wide_fb("dk"), "다크 · (ㄱ) 투명 시스템 바"), (wide_fb("lt"), "라이트 · 먹 무대(확정)")))
    edge = _e(EDGE_MEMO)
    tasks = _tbl(["할 일", "보이는 방법", "쓸기 말고(접근성)", "메모"], TASKS)
    mot = _tbl(["움직임", "무엇이", "길이 · 곡선", "동작 줄이기"], MOTION)
    return f"""<section class="blk" id="home"><div class="rxh"><h2 class="sh2">홈 — 프로젝트 넘기기 (새 화면 · 컨펌용)</h2><span class="rx">(규칙 예외 포함)</span></div><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">사용자: 「홈(서재)에서, 좌우 슬라이드로 프로젝트를 바꿀 수 있으면 좋을 것 같은데, 저 유리시계가 떠있고, 좌우 스와이프하면 색상과 프로젝트 텍스트만 은은하게 바뀌는거야. 끝까지 넘겼는데도 안나오면, 그건 회색빛(빛나지 않음)이 되어 가운데 + 버튼을 띄우는거지. 뭐, 프로젝트가 많아지면 관리하기 힘들 수 있으니까, 지금의 서재 항목을 '서재'로 빼고, 새로 구축할걸 '홈'으로 만들면 되겠네.」</p>
<p class="note">그래서: <b>홈 = 앱의 첫 화면</b>(새로), <b>서재 = 지금 서재 그대로</b>(전체 목록 · 정리 · 보관). 가운데 6판 모래시계는 제자리에서 실시간으로 돌고(기울기 따라감), 넘기면 <b>빛 색과 이름 · 한 줄 소개만</b> 바뀝니다 — 쪽이 옆으로 밀리지 않습니다. 순서는 최근 수정순, 보관 · 기밀 서고 프로젝트는 나오지 않습니다. 빛 색 = 표지 바탕색(탐정 테마 강조 계열 — 남보라 · 금 · 라일락 · 보라 발광 · 은). 마지막 다음 칸은 빛이 꺼진 회색 모래시계 + 가운데 「+」. 각 폰은 <b>모래시계 · 글자 위를 끌어</b> 넘기거나 ‹ › · 키보드 ← → 로 넘길 수 있습니다. 조사: <code>research/home-carousel.md</code>.</p>
{credits.line("홈")}
<div class="btns" style="margin:10px 0 0"><button type="button" class="play" data-lq2="slow:1" aria-pressed="false">3배 천천히(이 페이지 전체)</button><button type="button" class="play" data-hmall="end">모두 끝 칸(회색 +)으로</button><button type="button" class="play" data-hmall="0">모두 처음으로</button></div>
<h3 class="serif" style="font-size:20px;margin:18px 0 6px">1. 꼭 되어야 하는 일 — 사용성 먼저</h3>
{tasks}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">2. 배치 셋 — 커버 화면 · 라이트 · 다크 <span class="rx">(규칙 예외)</span></h3>
<p class="note">셋 다 같은 모래시계 · 같은 넘기기. 다른 것은 글자 자리 · 「이어 쓰기」 단추 · 위치 표시입니다. 라이트에서는 흰 종이 위 먹 무대(넓은 면 먹), 다크에서는 먹 위 무대. 규칙 예외: 모래시계의 유리 · 발광 · 빛줄기(0절 1 · 3 · 6) — 6판 큰 연출과 같음.</p>
{figs}
<h4 class="serif" style="font-size:17px;margin:26px 0 4px">라 — 전체 화면(엣지 투 엣지) · 무대가 화면 끝까지 <span class="rec">추천</span> <span class="rx">(규칙 예외)</span></h4>
<p class="note"><b>추천 라 = 가의 글 순서 · 단추를 그대로 두고 무대만 화면 끝까지.</b> 사용자가 고른 방향(「그래도 멋있을 것 같은데」). 규칙을 지켜야 하면 가.</p>
<p class="note">사용자: 「그 홈화면 말인데, 세이브마진 없이 전역으로 확장해도 안되려나? 그래도 멋있을 것 같은데.」 — 모래시계 무대(어둠 · 빛줄기 · 빛 고리 · 금 먼지 · 매달린 실)가 상태 표시줄 · 내비게이션 바 · 둥근 모서리까지 꽉 찹니다. 여백 · 카드 틀 · 위 앱 막대 면이 없습니다. <b>무대만 끝까지, 글자 · 단추 · 표시는 안전 영역 안</b> — 위 「안전 영역 보기」를 누르면 점선으로 보입니다(상태 표시줄 · 카메라 구멍 · 옆 뒤로 가기 제스처 띠 · 아래 제스처 띠). 쓸기는 화면 어디서나 되지만 옆 가장자리 띠(24dp)에서 시작한 쓸기는 시스템 뒤로 가기에 양보합니다. 메뉴(☰)와 서재는 위 안전 영역 안의 반투명 작은 단추.</p>
<div class="btns" style="margin:6px 0 0"><button type="button" class="play" data-hmsafe="1" aria-pressed="false">안전 영역 보기</button></div>
<p class="note" style="margin:10px 0 4px"><b>(ㄱ) 시스템 바는 보이되 투명</b> — 무대가 늘 먹이라 상태 표시줄 글자 · 아이콘과 아래 제스처 막대는 라이트 · 다크 모두 밝은 색.</p>
<div class="lqphr hmrow">{fbg}</div>
<p class="note" style="margin:14px 0 4px"><b>(ㄴ) 몰입 모드 — 시스템 바를 숨김</b>, 위 · 아래 가장자리에서 쓸면 잠깐 나왔다가 사라집니다(투명 · 겹쳐서). 아래 제스처 띠가 비어 글자 · 단추를 조금 더 내릴 수 있지만, 시계 · 배터리가 안 보여 「앱 첫 화면」으로는 낯섭니다 — 그래서 (ㄱ)을 추천.</p>
<div class="lqphr hmrow">{fbn}</div>
<p class="note" style="margin:14px 0 4px"><b>확정(사용자, 2026-12-09): 전체 화면 홈은 라이트 · 다크 모두 늘 먹 무대</b> <span class="rx">(규칙 예외 — 라이트에서 화면 전체가 먹이라 「반대 색 면 두 곳까지」에 걸림)</span>. 사용자: 「근데 전역이면 그냥 검은 배경이 맞지 않나? 굳이 하얀 배경을 채택할 이유가 없는 것 같은데」. 라이트 테마에서도 상태 표시줄 · 내비게이션 아이콘은 밝은 색.</p>
<details class="off6d"><summary>밝은 무대 ② — 쓰지 않음(사용자, 2026-12-09)</summary>
<p class="note" style="margin:8px 0 4px"><b>(비교했던 글)</b> ① <b>홈만 늘 먹 무대</b>(위 (ㄱ) 첫 폰): 빛이 가장 잘 보임. 라이트에서 화면 전체가 먹이 되므로 탐정 테마 「반대 색 면은 장면 블록 · 내비게이션 두 곳까지」 규칙에 걸림 → <span class="rx">(규칙 예외)</span>. ② <b>밝은 무대</b>(위 (ㄱ) 둘째 폰 — 종이빛 실내, 금 옅은 면 <code>#F4F1EA</code>): 규칙 안. 다만 밝은 바탕에서는 빛줄기 · 빛 고리가 거의 안 보이고 유리가 차갑게 떠 보여 「빛나는 모래시계」 느낌이 약합니다. 추천 ①.</p>
<div class="lqphr hmrow hmwide">{fboff}</div>
</details>
<h4 class="serif" style="font-size:17px;margin:22px 0 4px">라 · 펼친 화면 — 전체 화면 <span class="rx">(규칙 예외)</span></h4>
<p class="note">무대가 펼친 화면 끝까지. 넓어진 무대에 맞춰 매달린 실 넷은 화면 폭을 따라 양쪽으로 넓게 벌어지고(폭 비율 자리), 빛줄기는 화면 대각선까지 뻗습니다. 이름 · 이어 쓰기는 왼쪽 아래, 최근에 쓴 곳 · 프로젝트 바로 가기는 오른쪽 — 둘 다 안전 영역 안. 언더 디스플레이 카메라 자리(오른쪽 위, 점선)는 글자를 비워 둡니다. 펼친 화면의 사이드 패널은 홈에서만 접고 ☰로 엽니다(다른 화면은 늘 보임 — 범위 문서와 다름, 질문). 해상도는 픽셀 상한(23만 px) · 60fps.</p>
<div class="lqphr hmrow hmwide">{fbw}</div>
<p class="note"><b>비용(이 데스크톱 · 높음 · 21프레임 가운데값)</b>: <span data-fbcost>2026-12-09에 잰 값 — 커버 전체 화면 8.8ms(16만 px) · 펼친 화면 전체 화면 9.5ms(23만 px) · 카드 무대(가) 8.4ms(11만 px). 모두 60fps 한 프레임(16.7ms) 안</span> <button type="button" class="play" data-hmcost="1">이 기기에서 재기</button> — 폰에서는 앱에 넣은 뒤 실제 기기로 확인. 전체 화면은 그리는 픽셀이 카드 무대(가, 11만 px)보다 커버 약 1.45배(16만) · 펼침 약 2.1배(23만)라 픽셀 상한으로 묶고, 늘 도는 연출이라 60fps.</p>
<pre class="cm">{edge}</pre>
{credits.line("홈 라")}
<h4 class="serif" style="font-size:17px;margin:22px 0 4px">끝 칸 — 빛이 꺼진 모래시계 + 새 프로젝트</h4>
<p class="note">마지막 프로젝트에서 한 번 더 넘기면 빛이 700ms에 걸쳐 꺼지고(빛 색 → 은회색, 빛줄기 · 먼지 · 반짝임 없음, 속 액체는 굳은 은회색 수은), 모래가 그 자리에서 멈춥니다. 빛이 반쯤 꺼지면 가운데 + 단추가 떠오릅니다. 돌아가면 멈춘 자리에서 다시 흐릅니다. 위 「모두 끝 칸으로」로 한꺼번에 볼 수 있습니다. 같은 렌더 품질(6판 높음) — 꺼진 유리도 굴절 · 분산 · 겉 반사는 그대로입니다.</p>
{credits.line("홈 끝")}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">3. 펼친 화면 — 옆 요약</h3>
<p class="note">넓은 화면은 사이드 패널이 늘 보이고(범위 문서), 가운데 무대 오른쪽에 <b>지금 프로젝트 요약</b> — 이름 · 소개 · 메타 · 최근에 쓴 곳 셋 · 이어 쓰기. 아래 「프로젝트 바로 가기」는 홈에 나오는 프로젝트 이름 목록(누르면 그 프로젝트로 넘어감 — 쓸기 없이도 바로). 무대 해상도는 펼친 화면 상한(6판)을 따릅니다.</p>
<div class="lqphr hmrow hmwide">{"".join(f'<figure style="margin:0">{wide_home(th)}<figcaption class="note" style="margin:6px 0 0">{"라이트" if th == "lt" else "다크"}</figcaption></figure>' for th in ("lt", "dk"))}</div>
{credits.line("홈 펼침")}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">4. 사이드 패널 — 목록 순서</h3>
<p class="note">홈 · 서재 · 즐겨찾기 · 조사 수첩 · 기밀 서고, 아래 끝 앱 설정. 지금 서재 패널(시안 13)의 맨 위에 「홈」 한 줄이 늘어난 것.</p>
<div class="lqphr hmrow">{"".join(f'<figure style="margin:0">{panel_phone(th)}<figcaption class="note" style="margin:6px 0 0">{"라이트" if th == "lt" else "다크"}</figcaption></figure>' for th in ("lt", "dk"))}</div>
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">5. 움직임 — 넘기기 · 빛 끄기</h3>
{mot}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">6. 홈의 이름 — 용어 셋마다(제안 · 고르기)</h3>
<p class="note">서재는 세 셋 모두 「서재」. 홈은 셋마다 다르게 부를 수 있습니다 — 아래는 제안이고, 고르는 것은 사용자입니다.</p>
{names}
</section>"""


CSS = """
/*rx:begin*/
.hm .pin{display:flex;flex-direction:column}
.ph.hm.lt{--onSt:var(--onInv);--subSt:var(--subB);--stBg:var(--inv)}.ph.hm.dk{--onSt:var(--ink);--subSt:var(--ink2);--stBg:var(--bg)}   /* 무대(먹) 위 글자 — 테마와 상관없이 밝게 */
.hmsw{position:relative;display:flex;flex-direction:column;align-items:center;touch-action:pan-y;user-select:none;-webkit-user-select:none;cursor:grab;outline:none;flex:1;min-height:0}
.hmsw:focus-visible{box-shadow:inset 0 0 0 2px var(--acc);border-radius:14px}
.hmsw.drag{cursor:grabbing}
.lqst.hm6{width:calc(100% - 28px);aspect-ratio:1/1;min-height:0;border-radius:20px;flex:none;margin:6px 14px 0}
.lqst.hm6.ga{aspect-ratio:1/1.14}
.lqst.hm6.na{aspect-ratio:1/1.16;margin-top:10px}
.lqst.hm6.da{width:100%;margin:0;border-radius:0;aspect-ratio:auto;flex:1}
.lqst.hm6.wd{width:min(100%,300px);margin:10px auto 0}
.hmplus{position:absolute;left:50%;top:47%;width:56px;height:56px;margin:-28px 0 0 -28px;border-radius:50%;border:0;background:var(--surf);color:var(--ink);display:grid;place-items:center;
  box-shadow:0 6px 18px color-mix(in srgb,var(--shc) 40%,transparent);opacity:0;transform:scale(.92);pointer-events:none;z-index:3;cursor:pointer}
.hmplus.on{pointer-events:auto}
.hma{position:absolute;top:50%;margin-top:-20px;width:40px;height:40px;border-radius:50%;border:0;display:grid;place-items:center;cursor:pointer;z-index:2;
  background:color-mix(in srgb,var(--stBg) 55%,transparent);color:var(--onSt);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--onSt) 22%,transparent)}
.hma.l{left:6px}.hma.r{right:6px}
.hma:focus-visible,.hma2:focus-visible,.hmplus:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
/*rx:end*/
.hmts{position:relative;width:100%;height:84px;margin-top:12px}
.hmts.up{margin:6px 0 0;height:80px}
.hmt{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;text-align:center;gap:3px;padding:0 18px;opacity:0;will-change:opacity,transform}
.hmt b{font-size:20px;display:inline-flex;align-items:center;gap:8px;color:var(--ink)}
.hmt span{font-size:12.5px;color:var(--ink2)}
.hmt small{font-size:11.5px}
.hmdot{width:8px;height:8px;border-radius:50%;background:var(--pc);flex:none;display:inline-block}
.dk .hmdot{background:var(--pd)}
.hmdots{display:flex;gap:7px;align-items:center;justify-content:center;height:14px;margin-top:2px}
.hmdots i{width:6px;height:6px;border-radius:50%;background:var(--line);transition:width .2s,background .2s}
.hmdots i.on{background:var(--ink);width:16px;border-radius:3px}
.hmdots i.pl{width:10px;height:10px;background:none;color:var(--meta);display:grid;place-items:center}
.hmdots i.pl.on{color:var(--ink);width:10px}
.hmgo{padding:10px 18px 16px;display:flex;justify-content:center}
.hmgo .btn{width:100%;justify-content:center;transition:opacity .2s}
.top .ib:has(.hmlib){width:auto;padding:0 6px}
.hmlib{white-space:nowrap;display:inline-flex;align-items:center;gap:4px;font-size:13px;font-weight:600;color:var(--ink)}
.hmhint{font-size:11px;color:var(--meta);margin-top:6px}
.hmnum{display:flex;align-items:center;justify-content:center;gap:14px;padding:8px 0 18px}
.hma2{width:48px;height:48px;border-radius:50%;border:1px solid var(--line);background:var(--surf);color:var(--ink);display:grid;place-items:center;cursor:pointer}
.hmn{font-size:14px;min-width:54px;text-align:center;font-variant-numeric:tabular-nums}
.hmcard{position:relative;margin:4px 10px 14px;border-radius:22px;overflow:hidden;display:flex;flex-direction:column;flex:1;width:calc(100% - 20px);background:var(--stBg)}
.hmcard::after{content:"";position:absolute;left:0;right:0;bottom:0;height:44%;background:linear-gradient(transparent,color-mix(in srgb,var(--stBg) 88%,transparent) 55%);pointer-events:none;z-index:1}
.hmcard .hmts.on{position:absolute;left:0;right:0;bottom:62px;height:80px;margin:0;z-index:2}
.hmts.on .hmt b{color:var(--onSt)}.hmts.on .hmt span{color:var(--subSt)}.hmts.on .hmt small{color:var(--subSt)}
.hmgo.on{position:absolute;left:0;right:0;bottom:12px;padding:0;z-index:2}
.hmcta2{display:inline-flex;align-items:center;gap:4px;height:38px;padding:0 16px;border-radius:999px;background:color-mix(in srgb,var(--onSt) 14%,transparent);color:var(--onSt);font-size:13px;font-weight:600;cursor:pointer}
.hmbars{position:absolute;top:10px;left:14px;right:14px;display:flex;gap:4px;z-index:2}
.hmbars i{flex:1;height:3px;border-radius:2px;background:color-mix(in srgb,var(--onSt) 22%,transparent)}
.hmbars i:last-child{flex:.35}
.hmbars i.on{background:var(--onSt)}
.lqst.hm6.da .hma{top:42%}
.hmtoast{position:absolute;left:14px;right:14px;bottom:18px;height:36px;border-radius:10px;background:var(--inv);color:var(--onInv);display:flex;align-items:center;padding:0 12px;font-size:12px;opacity:0;transform:translateY(6px);transition:opacity .2s,transform .2s;pointer-events:none;z-index:5}
.hmtoast.on{opacity:1;transform:none}
.hmrow{gap:22px}
/* 라 — 전체 화면 */
.ph.fbm .pin{position:relative}
.hmsw.fbsw{position:absolute;inset:0;flex:none}
.lqst.hm6.fb{position:absolute;inset:0;width:auto;height:auto;margin:0;border-radius:0;aspect-ratio:auto}
.ph.fbm{--fbOn:var(--onSt);--fbSub:var(--subSt)}
.ph.fbm.bright{--fbOn:var(--ink);--fbSub:var(--ink2);--stBg:#F4F1EA}
.ph.fbm.bright .lqst.hm6.fb{background:var(--stBg)}
.fbsb{position:absolute;top:0;left:0;right:0;color:var(--fbOn);z-index:4;pointer-events:none}
.fbhole{position:absolute;top:6px;left:50%;width:11px;height:11px;margin-left:-5.5px;border-radius:50%;background:var(--shc);z-index:5;box-shadow:0 0 0 1px color-mix(in srgb,var(--fbOn) 18%,transparent)}
.wfbm .fbhole{display:none}
.fbpeek{position:absolute;top:22px;left:0;right:0;text-align:center;font-size:10px;color:var(--fbSub);opacity:.7;z-index:4;pointer-events:none}
.fbtop{position:absolute;top:30px;left:16px;right:16px;display:flex;justify-content:space-between;z-index:4;pointer-events:none}
.imm .fbtop{top:26px}
.fbi{pointer-events:auto;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;color:var(--fbOn);background:color-mix(in srgb,var(--stBg) 35%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--fbOn) 16%,transparent);cursor:pointer}
.fbbot{position:absolute;left:16px;right:16px;bottom:34px;display:flex;flex-direction:column;align-items:center;gap:8px;z-index:4}
.imm .fbbot{bottom:18px}
.fbbot .hmts.fbt{height:78px;margin:0}
.fbt .hmt b{color:var(--fbOn)}.fbt .hmt span,.fbt .hmt small{color:var(--fbSub)}
.fbrow{display:flex;align-items:center;gap:10px}
.fba{width:44px;height:44px;border-radius:50%;border:0;display:grid;place-items:center;cursor:pointer;color:var(--fbOn);background:color-mix(in srgb,var(--stBg) 40%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--fbOn) 20%,transparent)}
.fbcta{white-space:nowrap;display:inline-flex;align-items:center;gap:6px;height:44px;padding:0 20px;border-radius:999px;background:var(--fbOn);color:var(--stBg);font-weight:600;font-size:13.5px;cursor:pointer}
.fbm .hmdots i{background:color-mix(in srgb,var(--fbOn) 30%,transparent)}.fbm .hmdots i.on{background:var(--fbOn)}.fbm .hmdots i.pl{background:none;color:var(--fbSub)}.fbm .hmdots i.pl.on{color:var(--fbOn)}
.fbm .gbar{background:var(--fbOn);opacity:.55;z-index:5}
.fbm.imm .gbar{display:none}
.fbm .fbbot::before{content:"";position:absolute;left:-16px;right:-16px;bottom:-40px;height:230px;background:linear-gradient(transparent,color-mix(in srgb,var(--stBg) 70%,transparent) 60%);z-index:-1;pointer-events:none}
.wfbm .fbbot.wl{left:24px;right:auto;width:300px;bottom:30px;align-items:flex-start}
.wfbm .fbbot.wl .hmt{align-items:flex-start;text-align:left;padding:0}
.wfbm .fbbot.wl::before{left:-24px;right:-40px}
.fbside{position:absolute;right:16px;top:64px;width:200px;padding:10px;border-radius:16px;background:color-mix(in srgb,var(--stBg) 62%,transparent);z-index:4;display:flex;flex-direction:column;gap:4px;color:var(--fbOn)}
.fbside .hmsums{height:96px}
.fbside .hmsh{color:var(--fbSub)}.fbside .hmch{color:var(--fbOn)}.fbside .hmch svg{color:var(--fbSub)}
.fbside .hmj{color:var(--fbOn)}.fbside .hmj.on{background:color-mix(in srgb,var(--fbOn) 14%,transparent)}
.fbsafe{position:absolute;inset:0;z-index:6;pointer-events:none;opacity:0;transition:opacity .2s}
.hmsafe-on .fbsafe{opacity:1}
.fbsafe i{position:absolute;border:1.5px dashed var(--acc);background:color-mix(in srgb,var(--acc) 10%,transparent)}
.fbsafe .s-top{top:0;left:0;right:0;height:24px}
.fbsafe .s-cut{top:2px;left:50%;width:22px;height:22px;margin-left:-11px;border-radius:50%}
.fbsafe .s-l{top:24px;bottom:24px;left:0;width:20px}.fbsafe .s-r{top:24px;bottom:24px;right:0;width:20px}
.fbsafe .s-bot{bottom:0;left:0;right:0;height:24px}
.fbsafe .s-udc{top:10px;right:30%;width:26px;height:26px;border-radius:50%}
.wfbm .fbsafe .s-cut{display:none}
.hmwide{flex-wrap:nowrap;overflow-x:auto;max-width:100%;padding-bottom:6px}.hmwide figure{flex:none}
.hmback{opacity:.5}
.hmscrim{position:absolute;inset:0;background:color-mix(in srgb,var(--shc) 32%,transparent)}
.hmsp{position:absolute;left:0;top:0;bottom:0;width:220px;padding-top:44px;z-index:2}
.hmwmain{flex:1;display:flex;flex-direction:column;min-width:0;border-right:1px solid var(--line)}
.hmwmain .hmsw{justify-content:center}
.hmside{width:250px;flex:none;padding:16px 16px 12px;display:flex;flex-direction:column;gap:6px;position:relative}
.hmsums{position:relative;height:250px}
.hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:4px;opacity:0}
.hmsum b{font-size:19px}.hmsum>span{font-size:12.5px;color:var(--ink2)}
.hmsum .btn{margin-top:auto;justify-content:center}
.hmsh{font-size:11px;color:var(--meta);margin-top:8px}
.hmch{display:flex;gap:6px;align-items:center;font-size:12px;color:var(--ink);height:26px}
.hmch svg{color:var(--meta)}
.hmjs{display:flex;flex-direction:column;gap:2px}
.hmj{display:flex;align-items:center;gap:8px;height:30px;border:0;background:none;color:var(--ink);font:inherit;font-size:12.5px;text-align:left;border-radius:8px;padding:0 6px;cursor:pointer}
.hmj.on{background:var(--sc);font-weight:600}
"""

EDGE_MEMO = """// 전체 화면 홈 — Compose 메모(제안)
// 1) 엣지 투 엣지: Activity.onCreate에서
enableEdgeToEdge(
    statusBarStyle = SystemBarStyle.dark(Color.TRANSPARENT),       // 먹 무대: 밝은 아이콘((ㄱ)) · 밝은 무대면 SystemBarStyle.light(...)
    navigationBarStyle = SystemBarStyle.dark(Color.TRANSPARENT))
// 2) 무대만 끝까지 — 인셋을 적용하지 않음
Box(Modifier.fillMaxSize()) {
    HourglassStage(Modifier.fillMaxSize())                         // AGSL 무대(60fps · 픽셀 상한)
    // 3) 글자 · 단추 · 표시는 안전 영역 안: safeContent = safeDrawing(시스템 바 · 카메라 구멍) + safeGestures(제스처 띠)
    //    둥근 모서리는 인셋에 없음 → 최소 여백 16dp를 따로 둠(모서리 반지름보다 안쪽)
    Column(Modifier.fillMaxSize().windowInsetsPadding(WindowInsets.safeContent).padding(horizontal = 16.dp)) { TopIcons(); Spacer(Modifier.weight(1f)); NameAndControls() }
}
// 펀치홀(커버) · 언더 디스플레이 카메라(펼침)는 WindowInsets.displayCutout(safeDrawing · safeContent에 포함)
// 옆 가장자리 뒤로 가기와 겹치지 않게: 넘기기 쓸기 영역은 WindowInsets.safeGestures 만큼 안쪽(문서: 캐러셀 · 시트처럼 손동작이 있는 내용에 씀)
// Android 15(API 35)를 대상으로 하면 엣지 투 엣지가 강제 — 다른 화면도 인셋 처리가 필요
// 4) (ㄴ) 몰입 모드 — Android 문서 「Hide system bars for immersive mode」
val c = WindowCompat.getInsetsController(window, window.decorView)
c.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE   // 가장자리 쓸기로 잠깐 나옴
c.hide(WindowInsetsCompat.Type.systemBars())                       // 홈을 떠나면 c.show(...)로 되돌림
"""


JS = r"""
// 홈 — 프로젝트 넘기기. 위치 pos(실수, 0 … N, N = 회색 + 칸)를 손가락 · 단추가 바꾸고, 글자 투명도 · 빛 색 · 켜짐을 그 값으로 그림
(() => {
  const HUE = [[0x8F, 0xB2, 0xF2], [0xC2, 0xAE, 0x98], [0xBD, 0xB6, 0xCF], [0x8F, 0x72, 0xE6], [0xB4, 0xB6, 0xBC]].map((c, i, A) => { const l = (.299 * c[0] + .587 * c[1] + .114 * c[2]) / 255, k = i < A.length - 1 ? 1.9 : 1; return c.map((x) => 1 + (x / 255 / l - 1) * k); });   // 밝기 1로 맞추고 채도를 1.9배(빛은 HDR이라 옅게 보임) · 마지막 = 꺼진 은회색
  const NAMES = [__NAMES__];
  const N = NAMES.length;
  const slow = () => (document.querySelector('[data-lq2="slow:1"][aria-pressed="true"]') ? 3 : 1);
  const rm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const bez = (x1, y1, x2, y2) => (t) => { let a = 0, b = 1, u = t; for (let i = 0; i < 18; i++) { u = (a + b) / 2; const x = 3 * (1 - u) * (1 - u) * u * x1 + 3 * (1 - u) * u * u * x2 + u * u * u; if (x < t) a = u; else b = u; } return 3 * (1 - u) * (1 - u) * u * y1 + 3 * (1 - u) * u * u * y2 + u * u * u; };
  const EMPH = bez(.05, .7, .1, 1), STD = bez(.2, 0, 0, 1);
  const cl = (x, a, b) => Math.min(b, Math.max(a, x));
  const phones = [...document.querySelectorAll('.ph.hm')].map((ph) => {
    const S = { ph, pos: 0, lit: 1, an: null, sw: ph.querySelector('.hmsw'), st: ph.querySelector('.lqst.hm6'), plus: ph.querySelector('.hmplus'),
      texts: [...ph.querySelectorAll('.hmt')], sums: [...ph.querySelectorAll('.hmsum')], dots: [...ph.querySelectorAll('.hmdots i, .hmbars i')],
      num: ph.querySelector('.hmn'), cta: [...ph.querySelectorAll('.hmgo')], js: [...ph.querySelectorAll('.hmj')], toast: ph.querySelector('.hmtoast'), last: -1 };
    return S;
  });
  const paint = (S) => {
    const p = S.pos, i0 = Math.floor(cl(p, 0, N)), f = cl(p - i0, 0, 1);
    [S.texts, S.sums].forEach((L) => L.forEach((el, k) => { const d = k - p, o = cl(1 - Math.abs(d) * 2, 0, 1); /* 건너뛰는 페이드 — 가운데에서 두 이름이 겹치지 않게 */ el.style.opacity = o.toFixed(3); el.style.transform = `translateX(${(d * 4).toFixed(1)}px)`; el.setAttribute('aria-hidden', Math.round(p) === k ? 'false' : 'true'); }));
    const a = HUE[cl(i0, 0, N)], b = HUE[cl(i0 + 1, 0, N)], h = a.map((x, j) => x + (b[j] - x) * f);
    if (S.st) { S.st.dataset.hue = `${h.map((x) => x.toFixed(3)).join(',')},1`; S.st.dataset.lit = S.lit.toFixed(3); }
    const pe = cl((1 - S.lit) * 2 - .8, 0, 1), pk = cl(((1 - S.lit) - .5) * 4, 0, 1);   // + 단추: 빛이 반쯤 꺼진 뒤
    if (S.plus) { S.plus.style.opacity = pk.toFixed(3); S.plus.style.transform = `scale(${(.92 + .08 * pk).toFixed(3)})`; S.plus.classList.toggle('on', pk > .9); S.plus.tabIndex = pk > .9 ? 0 : -1; }
    const k = Math.round(cl(p, 0, N));
    S.dots.forEach((d) => d.classList.toggle('on', +d.dataset.k === k));
    S.js.forEach((d, j) => d.classList.toggle('on', j === k));
    if (S.num) S.num.textContent = k < N ? `${k + 1} / ${N}` : '새로';
    S.cta.forEach((c) => { c.style.opacity = (1 - cl(p - (N - 1), 0, 1)).toFixed(3); c.style.pointerEvents = k < N ? '' : 'none'; });
    if (S.sw && k !== S.last) { S.last = k; S.sw.setAttribute('aria-label', k < N ? `${NAMES[k]}, ${N}개 가운데 ${k + 1}번째. 좌우 화살표로 넘기기, Enter로 열기` : '새 프로젝트 칸. Enter로 새 프로젝트'); }
    void pe;
  };
  // 빛은 위치를 조금 늦게 따라감 — 끌 때 40ms, 꺼질 때 700ms · 켜질 때 400ms(시간 상수로 근사)
  let raf = 0, lastT = 0;
  const tick = (t) => {
    const dt = lastT ? Math.min(t - lastT, 64) : 16; lastT = t; let more = false;
    phones.forEach((S) => {
      if (S.an) { const u = cl((t - S.an.t0) / S.an.d, 0, 1); S.pos = S.an.a + (S.an.b - S.an.a) * S.an.e(u); if (u >= 1) { S.an = null; announce(S); } more = true; }
      const tg = cl(N - S.pos, 0, 1), tau = (S.drag ? 40 : tg < S.lit ? 700 / 3.2 : 400 / 3.2) * slow();
      const nl = rm() ? tg : S.lit + (tg - S.lit) * (1 - Math.exp(-dt / tau));
      if (Math.abs(nl - S.lit) > .001 || S.an || S.drag) more = true; S.lit = Math.abs(tg - nl) < .002 ? tg : nl;
      paint(S);
    });
    raf = more ? requestAnimationFrame(tick) : 0; if (!raf) lastT = 0;
  };
  const kick = () => { if (!raf) raf = requestAnimationFrame(tick); };
  const go = (S, b, d, e) => { b = cl(b, 0, N); if (rm()) { S.pos = b; S.an = null; announce(S); kick(); return; } S.an = { a: S.pos, b, t0: performance.now(), d: d * slow(), e }; kick(); };
  const announce = (S) => { const k = Math.round(S.pos); const r = S.ph.querySelector('.hmlive'); if (r) r.textContent = k < N ? NAMES[k] : '새 프로젝트'; };
  const toast = (S, m) => { if (!S.toast) return; S.toast.textContent = m; S.toast.classList.add('on'); clearTimeout(S.tt); S.tt = setTimeout(() => S.toast.classList.remove('on'), 1600); };
  const open = (S) => { const k = Math.round(S.pos); toast(S, k < N ? `「${NAMES[k]}」 열기 → 프로젝트 개요(기본 전환)` : '새 프로젝트 — 이름 · 표지 고르기'); };
  phones.forEach((S) => {
    const live = document.createElement('span'); live.className = 'hmlive sr'; live.setAttribute('aria-live', 'polite'); live.style.cssText = 'position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)'; S.ph.appendChild(live);
    const sw = S.sw; if (!sw) return;
    sw.addEventListener('pointerdown', (e) => { if (e.target.closest('button,.btn,.hmcta2')) return; S.an = null; S.drag = { x: e.clientX, p: S.pos, t: performance.now(), w: sw.clientWidth, moved: false, vx: 0, lx: e.clientX, lt: performance.now() }; sw.setPointerCapture?.(e.pointerId); sw.classList.add('drag'); kick(); });
    sw.addEventListener('pointermove', (e) => { const d = S.drag; if (!d) return; const dx = e.clientX - d.x; if (Math.abs(dx) > 6) d.moved = true;
      let p = d.p - dx / (d.w * .9); if (p < 0) p = p * .3; if (p > N) p = N + (p - N) * .3; S.pos = p;
      const now = performance.now(); if (now - d.lt > 8) { d.vx = (e.clientX - d.lx) / (now - d.lt); d.lx = e.clientX; d.lt = now; } kick(); });
    const up = (e) => { const d = S.drag; if (!d) return; S.drag = null; sw.classList.remove('drag');
      if (!d.moved) { if (e.target.closest('.lqst')) { if (Math.round(S.pos) < N) open(S); } S.pos = d.p; kick(); return; }
      const v = -d.vx / (d.w * .9) * 1000;   // 쪽 / 초
      let tgt = Math.round(S.pos + cl(v * .18, -.6, .6)); tgt = cl(tgt, Math.round(d.p) - 1, Math.round(d.p) + 1);
      go(S, tgt, 320, EMPH); };
    sw.addEventListener('pointerup', up); sw.addEventListener('pointercancel', up);
    sw.addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') { e.preventDefault(); go(S, Math.round(S.pos) + 1, 420, STD); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(S, Math.round(S.pos) - 1, 420, STD); }
      if (e.key === 'Enter' && e.target === sw) { e.preventDefault(); open(S); } });
    paint(S);
  });
  document.addEventListener('click', (e) => {
    const all = e.target.closest('[data-hmall]'); if (all) { const v = all.dataset.hmall; phones.forEach((S) => go(S, v === 'end' ? N : 0, 420, STD)); return; }
    const b = e.target.closest('[data-hm]'); if (!b) return; const S = phones.find((x) => x.ph.contains(b)); if (!S) return; const a = b.dataset.hm;
    if (a === 'next') go(S, Math.round(S.pos) + 1, 420, STD);
    if (a === 'prev') go(S, Math.round(S.pos) - 1, 420, STD);
    if (a === 'open') open(S);
    if (a === 'new') toast(S, '새 프로젝트 — 이름 · 표지 고르기');
    if (a.startsWith('go:')) go(S, +a.slice(3), 420, STD);
  });
  document.addEventListener('click', (e) => {
    const sf = e.target.closest('[data-hmsafe]'); if (sf) { const on = sf.getAttribute('aria-pressed') !== 'true'; sf.setAttribute('aria-pressed', on ? 'true' : 'false'); document.querySelectorAll('.ph.fbm').forEach((p) => p.classList.toggle('hmsafe-on', on)); }
    const cb = e.target.closest('[data-hmcost]'); if (!cb || !window.LQ2 && typeof LQ2 === 'undefined') return;
    const L = typeof LQ2 !== 'undefined' ? LQ2 : window.LQ2; const pick = { '커버 전체 화면': L.views.find((v) => v.onEl?.classList?.contains('fb') && !v.onEl.classList.contains('wfb')), '펼친 화면 전체 화면': L.views.find((v) => v.onEl?.classList?.contains('wfb')), '카드 무대(가)': L.views.find((v) => v.onEl?.classList?.contains('ga')) };
    const out = []; for (const k in pick) { const v = pick[k]; if (!v) continue; const now = performance.now(); L.render(v, now); GLX.sync(); const ts = [];
      for (let i = 0; i < 21; i++) { const t0 = performance.now(); L.render(v, now + i * 16); GLX.sync(); ts.push(performance.now() - t0); } ts.sort((x, y) => x - y);
      out.push(`${k} ${ts[10].toFixed(1)}ms · ${(v.el.width * v.el.height / 1e4).toFixed(0)}만 px`); }
    const el = document.querySelector('[data-fbcost]'); if (el) el.textContent = out.join(' / '); window.__fbcost = out;
  });
})();
"""


def js():
    return JS.replace("__NAMES__", ", ".join(f"'{n}'" for n, *_ in HP))
