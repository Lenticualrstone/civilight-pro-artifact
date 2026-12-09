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
import screens

_e = _h.escape

# 최근 수정순 — 보관 · 기밀 서고 프로젝트는 홈에 나오지 않음. 색 = 표지 바탕색(탐정 테마 강조 계열)
# (이름, 한 줄 소개, 메타, 라이트 점, 다크 점 = 빛 색)
HP = [("유리등 항로", "등대섬 항해사들이 꺼진 등을 쫓는 이야기", "3장 · 첫 번째 등 · 어제", "#3A4A8C", "#8FB2F2", "남보라"),
      ("소금 공국 연대기", "소금으로 세운 나라의 마지막 백 년", "위키 41 · 사건 12 · 12월 6일", "#76685A", "#C2AE98", "금"),
      ("잿빛 정원의 아이들", "온실에 남은 아이들의 한여름", "2장 · 온실 · 12월 2일", "#6E6491", "#BDB6CF", "라일락"),
      ("등대지기 노트", "조사 수첩에서 시작한 짧은 기록", "단서 9 · 11월 28일", "#6C46C4", "#8F72E6", "보라 발광")]
NEW = ("새 프로젝트", "여기서 새 사건을 시작해요", "")

NAMES = [("표준", "홈", "—", "일반 앱의 첫 화면 이름 그대로(Android · iOS 「홈」) — 확정"),
         ("탐정", "사무소", "—", "<b>확정(사용자, 2026-12-09: 「사무소로 하자.」)</b> — 사건을 받아 들고 나가는 곳. 서재(책장 · 정리)와 겹치지 않음"),
         ("탐정 몰입", "수사 본부(제안)", "응접실", "사건부(프로젝트)를 고르고 출동하는 곳. 「응접실」은 의뢰인을 맞는 방 — 더 조용한 쪽. 사용자 답 없음 → 질문")]

TASKS = [("지금 프로젝트 열기", "「열기」 단추(이름 아래 · 펼친 화면은 요약 판 안) → 녹아서 화면 가득 → 프로젝트(5-2)", "TalkBack 동작 「열기」 · Enter", "누르기는 살짝 반응만 — 열기는 단추 하나로"),
         ("다른 프로젝트로", "모래시계 · 글자 위를 좌우로 쓸기", "‹ › 단추(48dp) · 키보드 ← → · TalkBack 동작 「다음 · 이전 프로젝트」", "쓸기 영역은 화면 가장자리 24dp 안쪽(시스템 뒤로 가기와 겹치지 않게)"),
         ("표지 그림으로 보기", "설정 › 화면 효과 › 홈 보기 「현상 액자」(처음 값 모래시계) — <span class=\"off6\">누르면 뒤집기는 쓰지 않음(사용자, 2026-12-09 — 보기 옵션으로)</span>", "설정 줄(라디오 둘)", "어느 보기든 넘기기 · 끝 칸 · 색 규칙 같음"),
         ("홈에 뜨는 것", "서재에서 별(즐겨찾기)을 누른 프로젝트만 · 순서는 직접(홈 정리 — 길게 누르기)", "서재 별 단추 이름 「즐겨찾기」", "보관 · 기밀 서고는 빠짐. 하나도 없으면 끝 칸 + 안내"),
         ("몇 번째인지", "점(끝에 작은 +) · 다(무대 안)는 짧은 막대", "읽는 말 「소금 공국 연대기, 4개 가운데 2번째」", "점은 7개까지 — 넘으면 숫자로"),
         ("새 프로젝트", "끝까지 넘겨 회색 모래시계(현상 액자면 빈 아크릴) 가운데 + / 즐겨찾기가 없으면 처음부터", "+ 단추 이름 「새 프로젝트」", "서재에만 들어가고 새 프로젝트로 바로 — 알림 「서재에 넣었어요 · 즐겨찾기하면 홈에 떠요」(제안)"),
         ("서재로(전체 · 정리 · 보관)", "위 반투명 서재 단추 · 사이드 패널 「서재」", "둘 다 이름 있음", "정리 · 보관 · 기밀 서고는 서재에서만")]

MOTION = [("손가락을 따라", "글자: 나가는 이름은 처음 절반에 사라지고 들어오는 이름은 나머지 절반에 나타남(건너뛰는 페이드 · 겹치지 않음, + 4px 흐름) · 빛 색: 두 색을 밝기 1로 맞춘 RGB 선형 보간", "손가락 그대로(지연 없음)", "—"),
          ("놓은 뒤 자리 잡기", "가까운 쪽(빠르게 튕기면 다음 쪽)으로", "320ms · 강조 감속 (0.05, 0.7, 0.1, 1)", "동작 줄이기: 바로 그 쪽, 글자만 150ms 페이드"),
          ("‹ › · 키보드", "한 쪽 이동", "420ms · 표준 (0.2, 0, 0, 1)", "같음(150ms 페이드)"),
          ("빛 끄기(회색 + 칸으로)", "빛 세기 1 → 0, 빛 색 → 은회색, 다 꺼지면 모래가 멈춤. + 단추는 빛이 반쯤 꺼진 뒤 0.92배 → 1배 + 페이드", "빛 700ms · 강조 감속 / + 단추 200ms(250ms 뒤)", "바로 꺼진 그림 + 단추"),
          ("빛 켜기(+ 칸에서 돌아옴)", "빛 세기 0 → 1, 모래가 멈춘 자리에서 다시 흐름", "400ms · 표준 감속", "바로 켜진 그림"),
          ("누르면", "모래시계: 살짝 기울며 모래가 출렁 / 현상 액자: 판이 3.5% 눌렸다 돌아오며 무지개 띠 한 번", "340ms · 320ms(감쇠 진동)", "반응 없음(무지개는 멈춘 자리)"),
          ("열기(홈 → 개요)", "한 덩이로 녹아 위에서부터 처짐 → 줄기가 흘러내려 고임 → 웅덩이가 퍼지며 화면을 덮음 → 너울 → 끝이 말리며 밀려 올라가 개요", "1800ms(녹기 0–850 · 퍼짐 700–1260 · 너울 1150–1510 · 밀려 올라감 1400–1800) · 녹는 동안 누르면 남은 녹기 3배 빨리", "품질 낮음 = 물결 세 박자 960ms · 동작 줄이기 = 150ms 교차 페이드"),
          ("돌아오기(개요 → 홈)", "거꾸로 — 막이 내려와 덮고 → 웅덩이로 모이고 → 줄기가 거슬러 오르며 천천히 굳어 모래시계", "1500ms", "150ms 교차 페이드"),
          ("보기 바꾸기(확정 — 설정 미리보기)", "녹아 다시 굳음 — 모래시계 ↔ 현상 액자(실 · 번짐 · 무대는 그대로, 먼지는 현상 액자에서만, 빛 고리 · 빛줄기는 녹으며 사라짐) · 홈에 돌아와 다시 보여 주지는 않음", "앞 1000ms · 뒤 800ms(9판 보충: 녹기 0–420 · 퍼짐 420–680 · 굳음 680–1000 — 녹기를 길게)", "150ms 교차 페이드"),
          ("현상 액자에서 넘기기", "그림만 교차 페이드(색 네 칸은 위치를 따라)", "손가락 그대로", "같음"),
          ("3배 천천히", "위 시간 모두 3배(페이지 전체 한 상태 — 앱 반영안 절의 단추와 같음)", "—", "—")]


def _texts(layer_cls=""):
    out = ""
    for k, (n, intro, meta, lt, dk, _) in enumerate(HP + [NEW + ("", "", "")]):
        dot = f'<i class="hmdot" style="--pc:{lt};--pd:{dk}"></i>' if k < len(HP) else ""
        out += (f'<div class="hmt{" new" if k == len(HP) else ""}" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}">'
                f'<b class="serif">{dot}{_e(n)}</b><span>{_e(intro)}</span>' + (f'<small class="meta">{_e(meta)}</small>' if meta else "") + '</div>')
    return f'<div class="hmts {layer_cls}">{out}</div>'


def _stage(cls="", bud=110000, arrows=True, card=False):
    arr = (f'<button type="button" class="hma l" data-hm="prev" aria-label="이전 프로젝트">{ic("chev", 18, 2, "transform:rotate(90deg)")}</button>'
           f'<button type="button" class="hma r" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 2)}</button>') if arrows else ""
    return (f'<div class="lqst hm6 {cls}" data-bud="{bud}" data-lit="1" data-hue="1,1,1,0">'
            f'<div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
            '<canvas role="img" aria-label="빛나는 수정 모래시계 — 빛 색이 지금 프로젝트의 색"></canvas>' + ('<canvas class="cardcv" aria-hidden="true"></canvas>' if card else '')
            + f'<button type="button" class="hmplus" data-hm="new" aria-label="새 프로젝트" tabindex="-1">{ic("plus", 26, 2)}</button>{arr}</div>')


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
            + f'<div class="hmgo"><span class="btn ink hmcta" data-hm="open">{ic("book", 16)}열기</span></div>{_toast()}')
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
            + f'<div {_sw_attrs()}><div class="hmcard">{_bars()}{_stage("da", card=True)}{_texts("on")}'
            f'<div class="hmgo on"><span class="hmcta2" data-hm="open">열기 {ic("chevr", 14, 2)}</span></div></div></div>{_toast()}')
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


CMODE_DEF = "ga"   # 모래시계 색 네 칸 자동 배분 규칙 추천(8판 보충)


def lay_fb(th, immersive=False, bright=False, start=0, face=0, cmode=CMODE_DEF):
    """라 — 전체 화면(엣지 투 엣지). 무대만 끝까지, 글자 · 단추 · 표시는 안전 영역 안. 모래시계를 누르면 뒤집혀 유리 카드(표지 그림)."""
    bg = f' data-bgc="{PAPER}"' if bright else ""
    stage = (f'<div class="lqst hm6 fb" data-bud="160000" data-lit="1" data-hue="1,1,1,0" data-cmode="{cmode}"{bg}><div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
             '<canvas role="img" aria-label="빛나는 수정 모래시계 — 화면 끝까지 꽉 찬 무대"></canvas><canvas class="cardcv" aria-hidden="true"></canvas>'
             f'<button type="button" class="hmplus" data-hm="new" aria-label="새 프로젝트" tabindex="-1">{ic("plus", 26, 2)}</button></div>')
    ctl = (f'<div class="fbtop"><span class="fbi" role="button" tabindex="0" aria-label="메뉴">{ic("menu", 20)}</span>'
           f'<span class="fbi" role="button" tabindex="0" aria-label="서재">{ic("book", 19)}</span></div>'
           f'<div class="fbbot">{_fb_texts()}<div class="fbrow"><button type="button" class="fba" data-hm="prev" aria-label="이전 프로젝트">{ic("chev", 18, 2, "transform:rotate(90deg)")}</button>'
           f'<span class="fbcta hmgo" data-hm="open">{ic("book", 15)}열기</span>'
           f'<button type="button" class="fba" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 2)}</button></div>{_dots()}</div>')
    cls = f'fbm{" imm" if immersive else ""}{" bright" if bright else ""}'
    body = f'<div {_sw_attrs().replace("class=" + chr(34) + "hmsw" + chr(34), "class=" + chr(34) + "hmsw fbsw" + chr(34))}>{stage}</div>{_fb_sb(immersive)}{ctl}{_safe()}{_toast()}'
    return phone(body, th, sb=False).replace('<div class="ph ', f'<div data-hmp="fb" data-start="{start}" data-face="{face}" class="ph hm {cls} ', 1)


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
           f'<span class="fbcta hmgo" data-hm="open">{ic("book", 15)}열기</span><button type="button" class="fba" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 2)}</button></div>{_dots()}</div>'
           f'<div class="fbside"><div class="hmsums">{sums}</div><small class="hmsh">프로젝트 바로 가기</small><div class="hmjs">{jump}</div></div>')
    sw = _sw_attrs().replace('class="hmsw"', 'class="hmsw fbsw"')
    inner = f'<div {sw}>{stage}</div>{_fb_sb(False)}{ctl}{_safe(True)}{_toast()}'
    cls = f'fbm wfbm{" bright" if bright else ""}'
    return (f'<div data-hmp="fbw" class="ph hm wide {cls} {th}" style="width:760px;height:470px"><div class="pin">{inner}</div><div class="gbar"></div></div>')


def wide_fbs(th, start=0, face=0):
    """펼친 화면(8판 확정) — 옆 요약. 사이드 패널은 따로, 그 오른쪽은 위아래 · 좌우 끝까지 먹 무대.
    모래시계 · 빛줄기 · 고리 · 실 · 먼지는 패널과 요약 사이 「모래시계 영역」 안, 무대 바탕은 요약 뒤까지 끊김 없이 이어지고 요약은 그 위에 뜬 판."""
    items = [("hour", "홈"), ("book", "서재"), ("star", "즐겨찾기"), ("note", "조사 수첩"), ("lock", "기밀 서고")]
    rows = "".join(f'<div class="spi{" on" if t == "홈" else ""}">{ic(i, 16)}<span>{t}</span></div>' for i, t in items)
    sp = (f'<div class="sp wfsp"><b class="serif spn">Civilight</b>{cap_rule("80%", "var(--markB)", "cap band")}{rows}'
          f'<div class="spi set">{ic("set", 16)}<span>앱 설정</span></div></div>')
    sums = ""
    for k, (n, intro, meta, lt, dk, _) in enumerate(HP + [NEW + ("", "", "")]):
        last = k == len(HP)
        chs = "" if last else "".join(f'<div class="hmch">{ic("pen", 13)}<span>{c}</span></div>' for c in (("3장 · 첫 번째 등", "2장 · 여름별", "1장 · 북항") if k == 0 else ("최근 문서 · 하나", "최근 문서 · 둘")))
        sums += (f'<div class="hmsum{" new" if last else ""}" data-k="{k}" aria-hidden="{"false" if k == 0 else "true"}"><b class="serif">{_e(n)}</b><span>{_e(intro)}</span>'
                 + (f'<small>{_e(meta)}</small><small class="hmsh">최근에 쓴 곳</small>{chs}<span class="fbcta" data-hm="open">{ic("book", 15)}열기</span>' if not last
                    else f'<span class="fbcta" data-hm="new">{ic("plus", 15)}새 프로젝트</span>') + '</div>')
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i class="hmdot" style="--pc:{lt};--pd:{dk}"></i>{_e(n)}</button>' for k, (n, _, _, lt, dk, _) in enumerate(HP))
    stage = (f'<div class="lqst hm6 fb wfs" data-bud="230000" data-hs=".64" data-aw=".577" data-ax=".2885" data-cs=".6" data-lit="1" data-hue="1,1,1,0" data-cmode="{CMODE_DEF}"><div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
             '<canvas role="img" aria-label="빛나는 수정 모래시계 — 패널 오른쪽 끝까지 꽉 찬 무대"></canvas><canvas class="cardcv" aria-hidden="true"></canvas>'
             f'<button type="button" class="hmplus" data-hm="new" aria-label="새 프로젝트" tabindex="-1">{ic("plus", 26, 2)}</button></div>')
    area = (f'<div class="wfarea"><button type="button" class="fba" data-hm="prev" aria-label="이전 프로젝트">{ic("chev", 18, 2, "transform:rotate(90deg)")}</button>'
            f'{_dots()}<button type="button" class="fba" data-hm="next" aria-label="다음 프로젝트">{ic("chevr", 18, 2)}</button></div>')
    side = f'<div class="wfsum" data-sumfx="dim"><div class="hmsums">{sums}</div><small class="hmsh">프로젝트 바로 가기</small><div class="hmjs">{jump}</div></div>'
    sw = _sw_attrs().replace('class="hmsw"', 'class="hmsw fbsw wfsw"')
    inner = f'<div {sw}>{stage}{area}</div>{sp}{_fb_sb(False)}{side}{_safe(True)}{_toast()}'
    return (f'<div data-hmp="fbs" data-start="{start}" data-face="{face}" class="ph hm wide fbm wfbs {th}" style="width:760px;height:470px"><div class="pin">{inner}</div><div class="gbar"></div></div>')


# 모래시계 색 — 프리셋 넷(사용자, 2026-12-09: 「4가지를 프리셋으로 먼저 제공해주면 안되나? 갤럭시의 컬러팔레트처럼…」). 모두 표지 사진에서 만듦. 처음 값 ①
PRESETS = [("ga", "한 빛", "대표색 하나, 깊이만 다르게"), ("ra", "여러 빛", "사진의 짙은 · 은은한 · 선명한 · 밝은 색을 칸마다"),
           ("na", "짙은 유리", "유리도 진하게 · 색조 비켜"), ("da", "짙은 시계", "시계 짙게 · 액체 옅게")]
RULES = [("old", "예전 — 하늘색 고정", "비교용 · 프로젝트와 상관없이 푸른 은 금속")] + [
    (k, f"{'①②③④'[i]} {n}" + (" — 처음 값" if i == 0 else ""), d) for i, (k, n, d) in enumerate(PRESETS)]
# 사진 대표색 넷(Palette: 짙은 선명 · 은은한 · 선명 · 밝은 선명) — 프로젝트 색마다(데모)
PAL = {"#8F72E6": ("#3A4A8C", "#BDB6CF", "#8F72E6", "#C2AE98"), "#8FB2F2": ("#3A4A8C", "#ADB0B7", "#8FB2F2", "#C2AE98"),   # 밤바다 등대: 푸른 액체 + 따뜻한 등 빛
       "#C2AE98": ("#6D788C", "#ADB0B7", "#C2AE98", "#8FB2F2"), "#BDB6CF": ("#6D788C", "#BDB6CF", "#8F72E6", "#C4B8F4")}
BCOL = [("보라", "#8F72E6"), ("남", "#8FB2F2"), ("금", "#C2AE98"), ("라일락", "#BDB6CF")]


def _hue_of(hx, k=1.9):
    c = [int(hx[i:i + 2], 16) for i in (1, 3, 5)]
    l = (.299 * c[0] + .587 * c[1] + .114 * c[2]) / 255
    return ",".join(f"{1 + (x / 255 / l - 1) * k:.3f}" for x in c) + ",1"


def _rgb(hx): return [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def _hex(c): return "#" + "".join(f"{max(0, min(255, round(x * 255))):02X}" for x in c)
def _lum(c): return .299 * c[0] + .587 * c[1] + .114 * c[2]
def _desat(c, k): l = _lum(c); return [l + (x - l) * k for x in c]
def _norm(c): l = max(_lum(c), .05); return [x / l for x in c]
def _rot(c, deg):
    import math
    a = math.radians(deg); co, si, k = math.cos(a), math.sin(a), 1 / math.sqrt(3); m = sum(c) / 3; d = [x - m for x in c]
    cr = [k * (d[2] - d[1]), k * (d[0] - d[2]), k * (d[1] - d[0])]; return [m + d[i] * co + cr[i] * si for i in range(3)]


PULL_DEG, PULL_K = 90, .4   # ② 여러 빛: 대표색과 색상 차이가 90°를 넘으면 넘은 만큼의 40%를 대표색 쪽으로(liquid.js pull3 과 같음)


def _hue(c):
    import math
    x, y = 2 * c[0] - c[1] - c[2], math.sqrt(3) * (c[1] - c[2]); return math.degrees(math.atan2(y, x)), math.hypot(x, y) / 2


def _hd(a, b): return (a - b + 180) % 360 - 180


def _pull(p, c):
    hp, cp = _hue(p); hc = _hue(c)[0]; d = abs(_hd(hp, hc))
    if cp < .06 or d <= PULL_DEG: return p
    amt = (d - PULL_DEG) * PULL_K; A, B = _rot(p, amt), _rot(p, -amt)
    return A if abs(_hd(_hue(A)[0], hc)) < abs(_hd(_hue(B)[0], hc)) else B


def preset_swatch(hx, key):
    """프리셋 견본 네 칸(시계 · 유리 · 액체 · 광원)의 화면 색 — liquid.chOf 와 같은 규칙을 대략 그대로(견본용 근사)."""
    c = _rgb(hx); dv, mu, vi, lv = (_pull(_rgb(x), c) for x in PAL.get(hx, PAL["#8FB2F2"]))
    km = .73 if key == "da" else .5; kg = .85 if key == "na" else .35
    src_m = _norm(_desat(dv if key == "ra" else c, .8)); mt = [(1 + (x - 1) * km) * (1 - (.34 if key == "da" else .24) * km) for x in src_m]
    src_g = _norm(_desat(mu if key == "ra" else (_rot(c, 28) if key == "na" else c), .9 if key == "na" else .55)); gt = [1 + (x - 1) * kg for x in src_g]
    lq = _norm(_desat(c, .45)) if key == "da" else _norm(vi if key == "ra" else c); lt = _norm(lv if key == "ra" else c)
    show = lambda t, b: _hex([min(1, x * b) for x in t])
    return [show(mt, .5), show(gt, .82), show([1 + (x - 1) * 1.3 for x in lq], .62), show([1 + (x - 1) * 1.5 for x in lt], .7)]


def presets_row(hx="#8FB2F2", nophoto=False, sel="ga"):
    """「모래시계 색」 시트 맨 위 — 프리셋 견본 넷(원 하나 = 네 칸 색 4분할, One UI 색상 팔레트 견본처럼)."""
    out = ""
    for i, (k, n, d) in enumerate(PRESETS):
        off = nophoto and k == "ra"
        cs = preset_swatch(hx, "ga" if off else k)
        out += (f'<button type="button" class="lcpre{" on" if k == sel else ""}{" off" if off else ""}" data-pre="{k}" data-c="{",".join(x[1:] for x in cs)}" aria-pressed="{"true" if k == sel else "false"}"'
                + (' aria-disabled="true"' if off else "") + f' aria-label="색 조합 {i + 1}, {n}{", 사진이 있어야 해요" if off else ""}">'
                f'<!--rx:begin--><i class="lcq" style="--a:{cs[0]};--b:{cs[1]};--c:{cs[2]};--d:{cs[3]}"></i><!--rx:end-->'
                + ('<small>사진이 있어야 해요</small>' if off else "") + '</button>')   # 이름 글자 없이 견본만(사용자 확정) — 이름은 화면 읽기 설명에만
    return f'<div class="lcpres" role="group" aria-label="프리셋">{out}</div>'


def body_grid():
    """모래시계 색 네 칸 자동 배분 규칙 — 열 = 규칙, 줄 = 프로젝트 색. 정지 그림 한 장씩(같은 시각)."""
    head = "".join(f'<div class="bgh"><b>{n}</b><small>{d}</small></div>' for _, n, d in RULES)
    rows = ""
    for cn, hx in BCOL:
        rows += f'<div class="bgr"><span class="bgl"><i class="hmdot" style="--pc:{hx};--pd:{hx}"></i>{cn}</span>'
        rows += "".join(f'<div class="lqst hm6 hmb{" rec" if k == CMODE_DEF else ""}" data-bud="30000" data-hs="1.3" data-lit="1" data-hue="{_hue_of(hx)}" data-cmode="{k}" data-pal="{",".join(x[1:] for x in PAL[hx])}"><div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
                        f'<canvas role="img" aria-label="{cn} 프로젝트 · {n}"></canvas></div>' for k, n, _ in RULES)
        rows += '</div>'
    return f'<div class="bgrid"><div class="bgr bghr"><span class="bgl"></span>{head}</div>{rows}</div>'


CH = [("m", "시계 색상", "금속 — 육각 테 · 위아래 판", "#6D788C"), ("g", "유리 색상", "유리 몸 · 가장자리 빛", "#D9E3F7"),
      ("l", "액체 색상", "흐르는 모래 · 액체", "#8FB2F2"), ("x", "광원 색상", "빛줄기 · 고리 · 번짐", "#8FB2F2")]
PHOTO = ["#8FB2F2", "#C2AE98", "#BDB6CF", "#ADB0B7", "#8F72E6"]   # 표지 사진(밤바다 등대)에서 뽑은 색 — 첫 칩이 대표색


def colorpick(chips=PHOTO, val="#8FB2F2", label="사진에서 뽑은 색"):
    """색 고르기 — 시안 19 공용 부품 구조: 칩 줄 + 색상 · 채도 · 밝기 막대 + 헥스 + 자동으로 되돌리기. 단독으로도 씀."""
    ch = "".join(f'<button type="button" class="cpchip" data-hex="{c}" style="--sw:{c}" aria-label="{c}{" — 대표색" if k == 0 else ""}"></button>' for k, c in enumerate(chips))
    bar = lambda k, t: (f'<div class="cpbar b{k}"><div class="cpbt"><span>{t}</span><span class="cpbv" data-v="{k}"></span></div>'
                        f'<div class="cptr" data-bar="{k}" role="slider" tabindex="0" aria-label="{t}"><i class="cpth"></i></div></div>')
    return (f'<!--rx:begin--><div class="cpk" data-val="{val}" data-auto="{val}" role="group" aria-label="색 고르기">'
            f'<span class="lab6">{label}</span><div class="cpchips">{ch}</div>'
            '<div class="cpmode" role="group" aria-label="고르는 방식"><button type="button" data-pm="bars" aria-pressed="true">막대 셋</button><button type="button" data-pm="sq" aria-pressed="false">네모 판</button></div>'
            '<div class="cpsq" role="slider" tabindex="0" aria-label="채도 · 밝기"><i class="cpth"></i></div>'
            + bar("h", "색상") + bar("s", "채도") + bar("v", "밝기")
            + f'<div class="cprow"><span class="cpsw"></span><span class="cpv"></span><span class="cpauto" role="button" tabindex="0">{ic("back", 13)}자동으로 되돌리기</span></div></div><!--rx:end-->')


def _pv(cls="", hx="#8FB2F2", nophoto=False):
    """작은 실시간 모래시계 미리보기(진짜 무대 — 고르는 색이 바로 보임)."""
    pal = "" if nophoto else f' data-pal="{",".join(x[1:] for x in PAL[hx])}"'
    return (f'<div class="lqst hm6 hmpv{cls}" data-bud="60000" data-hs="1" data-lit="1" data-hue="{_hue_of(hx)}" data-cmode="{CMODE_DEF}"{pal}><div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
            '<canvas role="img" aria-label="모래시계 색 미리보기"></canvas></div>')


def view_settings(th, sel="hg"):
    """설정 › 화면 효과 — 「홈 보기: 모래시계 / 현상 액자」(사용자, 2026-12-09 — 뒤집기 대신 보기 옵션). 처음 값 모래시계."""
    opt = lambda k, icn, t, d: (f'<div class="lr hvopt{" on" if k == sel else ""}" role="radio" aria-checked="{"true" if k == sel else "false"}" tabindex="0">'
                                f'<span class="hvrad" aria-hidden="true"></span><span class="lic">{ic(icn, 16)}</span><span class="hvt"><b>{t}</b><small>{d}</small></span></div>')
    body = (top("화면 효과", left="back", sub="앱 설정") + '<div class="pad lc1">'
            f'<div class="lr"><span class="lic">{ic("home", 16)}</span><span>홈 배치</span><small>전체 화면</small>{ic("chevr", 14)}</div>'
            '<span class="lab6 hvlab">홈 보기</span>'
            f'<div class="lqst hm6 hvpv" data-bud="70000" data-lit="1" data-hue="{_hue_of("#8FB2F2")}" data-cmode="{CMODE_DEF}" data-ta="p0" data-tb="p0" data-tm="0" data-ka="0" data-kb="0" data-cs=".6" data-flip="{1 if sel == "fr" else 0}">'
            f'<div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div><canvas role="img" aria-label="홈 보기 미리보기"></canvas><canvas class="cardcv" aria-hidden="true"{"" if sel == "fr" else " style=\"display:none\""}></canvas>'
            '<span class="hvpvl" aria-hidden="true">미리보기</span></div>'
            '<div role="radiogroup" aria-label="홈 보기">'
            + opt("hg", "hour", "모래시계", "빛나는 수정 모래시계 · 처음 값")
            + opt("fr", "book", "현상 액자", "표지 그림을 맑은 아크릴 두 장 사이에")
            + '</div><p class="foot6">고르면 미리보기가 녹았다가 고른 모양으로 다시 굳어요. 넘기기 · 새 프로젝트 칸 · 색은 둘 다 같아요.</p></div>')
    return phone(body, th).replace('<div class="ph ', '<div class="ph lcs ', 1)


def lay_empty(th):
    """즐겨찾기가 하나도 없을 때의 홈 — 끝 칸(빛 꺼진 모래시계 + 「+」)만, 안내 한 줄(조수체 · 해요체)."""
    stage = (f'<div class="lqst hm6 fb" data-bud="160000" data-lit="0" data-hue="1,1,1,0" data-cmode="{CMODE_DEF}"><div class="lqfb" style="color:var(--hud,currentColor)">{FB}</div>'
             '<canvas role="img" aria-label="빛이 꺼진 모래시계 — 홈에 띄운 프로젝트 없음"></canvas>'
             f'<button type="button" class="hmplus on" aria-label="새 프로젝트">{ic("plus", 26, 2)}</button></div>')
    ctl = (f'<div class="fbtop"><span class="fbi" role="button" tabindex="0" aria-label="메뉴">{ic("menu", 20)}</span>'
           f'<span class="fbi" role="button" tabindex="0" aria-label="서재">{ic("book", 19)}</span></div>'
           '<div class="fbbot hmemp"><b class="serif">홈이 비어 있어요</b><span>서재에서 별을 누르시면 여기에 띄워 둘게요.</span>'
           f'<span class="fbcta" role="button" tabindex="0">{ic("book", 15)}서재로</span></div>')
    body = f'<div class="hmsw fbsw">{stage}</div>{_fb_sb(False)}{ctl}'
    return phone(body, th, sb=False).replace('<div class="ph ', '<div class="ph hm fbm hmstatic ', 1)


def new_proj_note(th):
    """홈 끝 칸에서 새 프로젝트를 만든 직후 — 새 프로젝트로 바로 들어가고, 아래 알림(제안)."""
    ov = screens.ov_ga().replace("유리등 항로", "이름 없는 사건")
    snack = ('<div class="npsnack" role="status"><span>서재에 넣었어요 · 즐겨찾기하면 홈에 떠요</span>'
             f'<span class="npact" role="button" tabindex="0">{ic("star", 14)}즐겨찾기</span></div>')
    return phone(ov + snack, th).replace('<div class="ph ', '<div class="ph npn ', 1)


GRIP = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="currentColor"><circle cx="5.5" cy="3.5" r="1.3"/><circle cx="10.5" cy="3.5" r="1.3"/><circle cx="5.5" cy="8" r="1.3"/><circle cx="10.5" cy="8" r="1.3"/><circle cx="5.5" cy="12.5" r="1.3"/><circle cx="10.5" cy="12.5" r="1.3"/></svg>'


def arrange(th, mode="drag"):
    """홈 정리 모드(9판 보충, 제안) — 홈 무대를 길게 누르면 넘기기 화면이 줄 목록으로 내려앉음. 끌어서 순서 · ⋮ 메뉴(앞으로 · 뒤로 옮기기 · 서재에서 보기 · 즐겨찾기에서 빼기)."""
    def row(k, cls=""):
        n, _i, meta, *_ = HP[k]
        acts = "앞으로 옮기기, 뒤로 옮기기, 서재에서 보기, 즐겨찾기에서 빼기"
        return (f'<div class="arr{cls}" role="listitem" aria-label="{_e(n)}, {len(HP)}개 가운데 {k + 1}번째. 동작: {acts}">'
                f'<span class="arg" aria-hidden="true">{GRIP}</span><canvas class="cvthumb" data-tex="p{k}" width="60" height="90" aria-hidden="true"></canvas>'
                f'<span class="art"><b class="serif">{_e(n)}</b><small>{_e(meta)}</small></span>'
                f'<span class="arm" role="button" tabindex="0" aria-label="{_e(n)} 메뉴">{ic("more", 18)}</span></div>')
    if mode == "drag":
        rows = row(0) + '<div class="arslot" aria-hidden="true"></div>' + row(1) + row(3) + row(2, " lift")
        live = '<p class="arlive" role="status">「잿빛 정원의 아이들」 — 2번째 자리로</p>'
        menu = ""
    else:
        rows = row(0) + row(1, " sel") + row(2) + row(3)
        live = ""
        menu = (f'<div class="armenu" role="menu" aria-label="소금 공국 연대기 메뉴">'
                f'<span role="menuitem" tabindex="0">{ic("chev", 16, 1.7, "transform:rotate(180deg)")}앞으로 옮기기</span>'
                f'<span role="menuitem" tabindex="0">{ic("chev", 16)}뒤로 옮기기</span>'
                f'<span role="menuitem" tabindex="0">{ic("book", 16)}서재에서 보기</span><i></i>'
                f'<span role="menuitem" tabindex="0">{ic("star", 16)}즐겨찾기에서 빼기</span></div>')
    end = f'<div class="arend" aria-label="새 프로젝트 칸 — 늘 맨 끝">{ic("plus", 16)}<span>새 프로젝트 칸 · 늘 맨 끝</span></div>'
    body = (top("홈 정리", left="x", right=('<span class="ardone">완료</span>',), sub=f"즐겨찾기 {len(HP)}개")
            + '<p class="arh">끌어서 순서를 바꿔요. 홈에서 이 순서대로 넘겨요.</p>'
            + f'<div class="arl" role="list" aria-label="홈 순서">{rows}</div>{end}{live}{menu}')
    return phone(body, th).replace('<div class="ph ', '<div class="ph arm6 ', 1)


OPEN_STILLS = [(.12, "무르기 시작 — 위가 처짐"), (.24, "처진 덩이가 겉을 타고 흘러내림"), (.34, "흘러내려 바닥에 고이기 시작"), (.44, "한 웅덩이로 모임"), (.58, "웅덩이가 퍼짐"), (.72, "화면을 덮음"), (.9, "밀려 올라가며 열림")]


def _open_phone(th, tid="hmopen", fix=None):
    body = lay_fb(th, start=0)
    i, j = body.index('<div class="pin">') + len('<div class="pin">'), body.rindex('</div><div class="gbar">')
    inner = f'<div class="trL trA">{body[i:j]}</div><div class="trL trB">{screens.ov_ga()}</div><canvas class="lqo" aria-hidden="true"></canvas>'
    ph = body[:i] + inner + body[j:]
    ph = ph.replace('data-hue="1,1,1,0"', f'data-hue="{_hue_of("#8FB2F2")}"', 1).replace('<div class="hmt', '<div style="opacity:1" class="hmt', 1)
    if fix is not None:
        ph = ph.replace('data-bud="160000"', 'data-bud="60000"', 1)
    fx = f' data-trfix="{fix}"' if fix is not None else ""
    ph = ph.replace('<div data-hmp="fb" ', f'<div data-tr="{tid}"{fx} ', 1).replace('class="ph hm ', f'class="ph lqt tr-hmopen hm{" trstill" if fix is not None else ""} ', 1)
    return ph


def open_block():
    """홈에서 「열기」(9판 보충) — 한 덩이 액체로 녹아 처지고 · 흘러내려 고이고 · 퍼져 덮고 → 밀려 올라가며 개요. 전환 모듈(liquid.js TR.hmopen)."""
    out = "".join(f'<figure style="margin:0">{_open_phone(th)}<figcaption class="note" style="margin:6px 0 0">{"다크" if th == "dk" else "라이트 · 무대는 먹"}</figcaption></figure>' for th in ("dk", "lt"))
    btn = (f'<div class="btns" style="margin:0 0 6px"><button type="button" class="play main" data-lq2="tr:hmopen">{ic("motion", 14)}앞으로(홈 → 개요)</button>'
           f'<button type="button" class="play" data-lq2="trb:hmopen">{ic("back", 14)}거꾸로(개요 → 홈)</button>'
           '<button type="button" class="play" data-lq2="step:hmopen">한 단계씩</button><button type="button" class="play" data-lq2="slow:1" aria-pressed="false">3배 천천히</button></div>'
           '<p class="trlab6" data-trlab="hmopen" aria-live="polite"></p>')
    stills = "".join(f'<figure class="trsf">{_open_phone("dk", "hmopenS", t)}<figcaption class="note"><b>{k + 1}</b> · {round(t * 1800)}ms<br>{c}</figcaption></figure>'
                     for k, (t, c) in enumerate(OPEN_STILLS))
    return (btn + f'<div class="lqphr hmrow">{out}</div>'
            '<p class="note" style="margin:14px 0 4px"><b>단계별 정지 그림</b> — 모두 같은 한 덩이(같은 거리장)를 시간만 멈춘 것. 새 물체가 생기거나 바뀌어 끼는 자리가 없음.</p>'
            f'<div class="trsrow">{stills}</div>')


def photo_ask(th, edited=False):
    """표지 사진을 바꾼 뒤 — 「모래시계 색도 새 사진에 맞출까요?」(사용자 확정 「물어보기」, 2026-12-09). 기본 확인 창(Material 3 basic dialog)."""
    l1, _ = light_screens(th, _ask=True)
    body = "고른 색 조합으로 새 사진의 색을 다시 칠해요." + (" 직접 바꾼 칸은 그대로예요." if edited else "")
    dlg = (f'<div class="lcscrim"></div><div class="lcdlg" role="alertdialog" aria-labelledby="lcdq"><b class="serif" id="lcdq">모래시계 색도 새 사진에 맞출까요?</b>'
           f'<p>{body}</p><div class="lcdbt"><span class="tbtn" role="button" tabindex="0">그대로 두기</span><span class="btn ink sm" role="button" tabindex="0">맞추기</span></div></div>')
    i = l1.rindex('<div class="gbar"></div>') if '<div class="gbar"></div>' in l1 else l1.rindex('</div>')
    return l1[:i] + dlg + l1[i:]


def light_screens(th, open_k=None, nophoto=False, _ask=False):
    """모래시계 색 — 프로젝트 설정 › 표지 › 「모래시계 색」. 네 칸(시계 · 유리 · 액체 · 광원), 처음 값 모두 자동."""
    hx = "#BDB6CF" if nophoto else "#8FB2F2"; auto = preset_swatch(hx, "ga")
    mini = "".join(f'<i class="lcsw" style="--sw:{c}"></i>' for c in auto)
    s1 = (top("표지", left="back", sub="프로젝트 설정") + '<div class="pad lc1">'
          '<div class="lcov"><canvas class="cvthumb" data-tex="p0" width="120" height="180" aria-label="표지 사진 — 밤바다 등대"></canvas>'
          '<div class="lcovt"><b>표지 사진</b><small>바꾸기 · 자르기 · 다듬기</small></div></div>'
          f'<div class="lr"><span class="lic">{ic("palette", 16)}</span><span>아이콘 · 바탕색</span><small>사진이 없을 때 표지</small>{ic("chevr", 14)}</div>'
          f'<div class="lr hl6"><span class="lic">{ic("hour", 16)}</span><span>모래시계 색</span><small class="lcm"><!--rx:begin-->{mini}<!--rx:end--></small>{ic("chevr", 14)}</div>'
          '<p class="foot6">홈 모래시계 · 유리 카드의 색이에요. 표지 사진으로 만든 네 가지 중에서 골라요.</p></div>')
    rows = "".join(f'<button type="button" class="lcrow" data-ch="{k}"><span class="lct"><b>{n}</b><small>{d}</small></span>'
                   f'<!--rx:begin--><i class="lcsw lg" style="--sw:{c}" data-auto="{c}"></i><!--rx:end--><em class="lcbadge"></em>{ic("chevr", 14)}</button>' for (k, n, d, _), c in zip(CH, auto))
    k0 = open_k or "g"
    n0 = next(n for k, n, _, _ in CH if k == k0); c0 = auto["mglx".index(k0)]
    sheet = (f'<div class="lcpk"><div class="lcph"><button type="button" class="lcclose" aria-label="네 칸으로 돌아가기">{ic("back", 16)}</button><b class="lcpn">{n0}</b>'
             f'<span class="btn ink sm lcdone" role="button" tabindex="0">완료</span></div>{colorpick(val=c0)}</div>')
    s2 = (top("모래시계 색", left="back", sub="잿빛 정원의 아이들" if nophoto else "유리등 항로") + f'<div class="pad lc2{" open" if open_k else ""}" data-open="{k0 if open_k else ""}">{_pv(hx=hx, nophoto=nophoto)}'
          f'{presets_row(hx, nophoto)}<div class="lclist">{rows}<span class="lcall" role="button" tabindex="0">{ic("back", 13)}프리셋으로 되돌리기</span></div>{sheet}</div>')
    ph = lambda b: phone(b, th).replace('<div class="ph ', '<div class="ph lcs ', 1)
    return ph(s1), ph(s2)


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
                 + (f'<small class="meta">{_e(meta)}</small><small class="hmsh">최근에 쓴 곳</small>{chs}<span class="btn ink hmcta" data-hm="open">{ic("book", 16)}열기</span>' if not last
                    else f'<span class="btn ink hmcta" data-hm="new">{ic("plus", 16)}새 프로젝트</span>') + '</div>')
    jump = "".join(f'<button type="button" class="hmj" data-hm="go:{k}"><i class="hmdot" style="--pc:{lt};--pd:{dk}"></i>{_e(n)}</button>' for k, (n, _, _, lt, dk, _) in enumerate(HP))
    inner = (sp + f'<div class="hmwmain"><div {_sw_attrs()}>{_stage("wd", bud=200000)}{_dots()}</div></div>'
             f'<div class="hmside"><div class="hmsums">{sums}</div><small class="hmsh">프로젝트 바로 가기</small><div class="hmjs">{jump}</div></div>{_toast()}')
    return wide(inner, th, w=760, h=470).replace('<div class="ph wide ', '<div data-hmp="wd" class="ph hm wide ', 1)


def _tbl(head, rows):
    return ('<div class="scroll"><table class="mt"><thead><tr>' + "".join(f"<th>{x}</th>" for x in head) + '</tr></thead><tbody>'
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


DECIDED_H = [
    ("홈 배치", "「(라)의 ㄱ. 그리고 (다)는 옵션으로 선택가능하게 해두면 좋을 것 같네.」", "<b>라 전체 화면 + (ㄱ) 투명 시스템 바</b>가 기본. 다(꽉 찬 먹 무대)는 「설정 › 화면 효과 › 홈 배치」에서 고르는 선택지. 가 · 나 · (ㄴ) 몰입 모드는 쓰지 않음"),
    ("전체 화면 무대 색", "「근데 전역이면 그냥 검은 배경이 맞지 않나? …」", "라이트 · 다크 모두 <b>늘 먹 무대</b>(규칙 예외). 밝은 무대 ②는 쓰지 않음"),
    ("펼친 화면", "「펼친화면 - 옆 요약 형태로 나오는게 맞을 것 같아. …」", "<b>사이드 패널 + 끝까지 찬 무대 + 무대 위에 뜬 요약 판</b>. 주 렌더 요소는 모래시계 영역 안, 무대 바탕은 요약 뒤까지 이어짐. 요약 판은 「뒤 배경 처리」를 따름(처음 값 어둡게만 = 반투명 먹)"),
    ("홈 이름", "「사무소로 하자.」", "표준 = 홈, <b>탐정 = 사무소</b>(확정), 탐정 몰입 = 수사 본부(제안 — 답 없음)"),
    ("모래시계 색", "「아니 모래 시계의 금속 색상 말이야. 그게 계속 하늘색? 금속으로 유지되고 있잖아」 · 「…시계 색상 / 유리 색상 / 액체 색상 / 광원 색상 이런 식으로 나눠서」", "<b>네 칸 — 시계(금속) · 유리 · 액체 · 광원</b>. 하늘색 고정이던 금속은 <b>중립 은</b>으로(끝 칸도 중립 은). <b>프리셋 넷</b>(「갤럭시의 컬러팔레트처럼」) — ① 한 빛(처음 값) · ② 여러 빛 · ③ 짙은 유리 · ④ 짙은 시계, 모두 표지 사진에서 만듦. 견본(원 4분할)을 고른 뒤 칸마다 직접 조정(「직접」 · 「바뀜」 점 · 「프리셋으로 되돌리기」). 금속 물들임 약 50%(「더 약하게」). 고치는 칸 숨 쉬는 강조는 둠. 색 고르기는 막대 셋 ↔ 네모 판 전환(처음 값 막대 셋). 자리: 프로젝트 설정 › 표지 › 「모래시계 색」"),
    ("누르면", "「…시계를 누르면, 시계가 뒤집어지고 …」 → 9판 「누르면 그냥 살짝 인터렉션이 발생하고」", "<b>살짝 반응만</b> — 모래시계 340ms 기울며 출렁 · 현상 액자 320ms 눌림 + 무지개 한 번. <span class=\"off6\">누르면 뒤집기 — 쓰지 않음(사용자, 2026-12-09 — 보기 옵션으로)</span>"),
    ("홈 보기", "「이 광추 같은 경우에도 그냥 홈 보기 옵션(모래 시계 / 현상 액자(광추))로 나누어서 해두는 편이 더 편할 것 같아」", "<b>설정 › 화면 효과 › 홈 보기: 모래시계(처음 값) / 현상 액자</b>. 현상 액자 = 맑은 아크릴 두 장 · 판 · 그림 모두 <b>네 꼭지점 45°</b>(판 짧은 변의 8%, 그림은 여백과 평행) · 약한 무지개 + 광원 25% · 빛 고리 · 빛줄기 없음(「둘다 빼기」) · 실은 카드 뒤로 · 카드 뒤 넓고 옅은 번짐. 넘기기 · 끝 칸(빈 아크릴 + 「+」) · 색 규칙은 두 보기 같음. 보기를 바꿀 때 「녹아 다시 굳음」(앞 1000 · 뒤 800ms) — <b>확정</b>(설정 미리보기에서, 홈에 돌아와 다시 보여 주지는 않음). 시계 색은 녹는 동안만 카드 쪽에. 바뀌는 연출 1 · 2 · 4안은 쓰지 않음(사용자, 2026-12-09 — 3안 고름)"),
    ("열기", "「'이어쓰기' 대신에 '열기'로 …」 · 「…녹아서 뭉쳐지는 오브젝트 -> 별도의 오브젝트 생성 후 확장으로 구성되어 있어서 전혀 매끄럽지도 않잖아 지금. 너무 빨리 녹아버려서 …」", "단추 <b>「열기」</b> · 열리는 곳 <b>늘 개요</b>(설문). 연출 = <b>처음부터 끝까지 한 덩이 액체</b>(거리장 하나): 위에서부터 무르게 처지고 줄기가 흘러내려 고이고(녹기 850ms) → 웅덩이가 퍼지며 화면을 덮고 → 너울 → 끝이 말리며 밀려 올라가 개요. 1800ms · 돌아오기 1500ms · 녹는 동안 누르면 빨리 감기 · 품질 낮음 = 물결 세 박자. 서재 목록에서 열 때는 기본 전환 그대로. <span class=\"off6\">9판 덩이 → 2D 원 확장(1150ms) — 쓰지 않음(사용자, 2026-12-09)</span>"),
    ("홈에 뜨는 것", "「서재에 있는 프로젝트들 중에서, 즐겨찾기에 등록된 작품들을 기준으로 하는거야…」 · 설문", "<b>즐겨찾기만</b> · <b>순서는 직접</b>(홈 무대를 길게 눌러 「홈 정리」 — 끌기 + ⋮ 「앞으로 · 뒤로 옮기기 · 서재에서 보기 · 즐겨찾기에서 빼기」, 제안) · 새 즐겨찾기는 맨 뒤(끝 칸 앞, 제안) · 순서는 하나(서재 맨 앞 즐겨찾기도 이 순서, 제안) · 보관 · 기밀 서고는 빠짐. 새 프로젝트 = 서재에만 + 바로 들어감 + 알림 「서재에 넣었어요 · 즐겨찾기하면 홈에 떠요」 「즐겨찾기」(<b>확정</b>). 즐겨찾기 없음 = 끝 칸 + 안내"),
    ("가득 덮음 · 장식", "설문 — 「가득 덮음」은 물결에만 · 상의 없던 장식은 모두 남기기", "<b>가득 덮음 = 물결 전환에만</b>(검은 태양 · 수은 막은 그대로). <b>사용자 확인(2026-12-09) — 남김</b>: 모래시계의 단서 조각 · 바닥 되비침 · 무지개 물결무늬(홈 무대에는 바닥이 없어 지금 그려지지 않음) · 푸른 번짐 · 비네트 · 빛 고리 위 밝은 점 둘 / 현상 액자의 서리 반사 · 분산 한 점 · 가장자리를 흐르는 빛 · 카드 뒤 번짐 / 물결 방울"),
    ("금 먼지 · 반짝임", "「그 반짝이는 파티클은 뭐야? 이건 상의한적 없는 것 같은데?」 · 「시계에서는 없애야지. 광추에선 보이더라도」", "<b>모래시계 보기 = 금 먼지 · 깜빡이는 반짝임 없음</b>(커버 · 펼친 화면 · 작은 칸 · 끝 칸 모두, 빛줄기 안에서 밝아지는 먼지도 없음). 실 · 고리 · 빛줄기 · 번짐은 그대로. <b>현상 액자 = 먼지 일곱 점만 천천히</b>, 깜빡임 약하게(굳는 구간에서 나타남). 품질 표의 모래시계 값 0 · 0"),
    ("꼭짓점 별 글린트", "(조정 — 네 갈래 별은 카메라 조리개 회절 모양)", "<b>판 꼭짓점 네 갈래 별 글린트 · 번갈아 반짝임 뺌</b>, 광원 한가운데 네 갈래 별 · 가로 렌즈 줄기도 같은 이유로 뺌 — 꼭짓점의 밝은 점은 금속 반사 셰이딩 그대로, 광원 가운데는 작고 둥근 밝은 점만"),
    ("카드 모양 · 무지개 · 길이", "「…네 꼭지점이 직각이등변삼각형 형태로 잘려있는 직사각형의 형태로.」 · 설문", "네 꼭지점 45°(가 · 나 · 다 비교는 쓰지 않음 — 사용자, 2026-12-09) · 무지개 약하게 + 광원 25% · 녹아 다시 굳음 1000 / 800ms · ④ 금속 73% — 모두 확정"),
    ("사진을 바꿀 때 · 프리셋 견본", "「물어보기」 · 「이름 없이 견본만」", "확인 창 「모래시계 색도 새 사진에 맞출까요?」 「그대로 두기」 / 「맞추기」(+ 「직접 바꾼 칸은 그대로예요.」) · 견본만(이름은 화면 읽기 「색 조합 1, 한 빛」) · ② 여러 빛 당김 90° 넘으면 넘은 만큼의 40%"),
]


def section(medal):
    figs_off = ""
    for key, name, fn, ck, note in [("ga", "가 — 글은 아래 · 「이어 쓰기」 단추 · 점 (카드 무대)", lay_ga, "홈 가", "모래시계 → 이름 · 한 줄 소개 · 메타 → 점 → 이어 쓰기."),
                                    ("na", "나 — 이름은 위 · 모래시계를 누르면 열림 · 숫자", lay_na, "홈 나", "누르면 열기였던 안 — 이제 누르기는 뒤집기라 맞지 않음.")]:
        figs_off += (f'<h4 class="serif" style="font-size:16px;margin:16px 0 4px">{name}</h4><p class="note" style="margin:0 0 8px">{note}</p><div class="lqphr hmrow">'
                     + "".join(f'<figure style="margin:0">{fn(th)}<figcaption class="note" style="margin:6px 0 0">{"라이트" if th == "lt" else "다크"}</figcaption></figure>' for th in ("lt", "dk"))
                     + f'</div>{credits.line(ck)}')
    names = _tbl(["용어 셋", "홈 이름", "다른 후보", "까닭"], [(a, f"<b>{b}</b>", c, d) for a, b, c, d in NAMES])
    fig = lambda x, c: f'<figure style="margin:0">{x}<figcaption class="note" style="margin:6px 0 0">{c}</figcaption></figure>'
    fbg = fig(lay_fb("lt"), "라이트 · 먹 무대 <span class=\"rx\">(규칙 예외)</span>") + fig(lay_fb("dk"), "다크")
    fcard = (fig(lay_fb("dk", start=0, face=1), "현상 액자 · 사진 표지 — 유리등 항로") + fig(lay_fb("lt", start=2, face=1), "현상 액자 · 아이콘만 — 잿빛 정원의 아이들(각인)")
             + fig(lay_fb("dk", start=len(HP), face=1), "현상 액자 · 끝 칸 — 빈 아크릴 + 「+」"))
    vs1, vs2 = view_settings("lt"), view_settings("dk", sel="fr")
    ob = open_block()
    em1, em2, npn = lay_empty("lt"), lay_empty("dk"), new_proj_note("lt")
    ar1, ar2 = arrange("dk", "drag"), arrange("lt", "menu")
    fboff = fig(lay_fb("lt", bright=True), "라이트 · 밝은 무대 ② — 쓰지 않음") + fig(wide_fb("lt", bright=True), "펼친 화면 · 밝은 무대 ② — 쓰지 않음")
    fbn = fig(lay_fb("lt", immersive=True), "라이트 · 몰입 — 쓰지 않음") + fig(lay_fb("dk", immersive=True), "다크 · 몰입 — 쓰지 않음")
    fwold = fig(wide_fb("dk"), "펼친 화면 전체 화면(패널 접음) — 쓰지 않음") + fig(wide_home("lt"), "옆 요약 처음 모양(무대 틀 안) — 쓰지 않음")
    fws = fig(wide_fbs("dk"), "다크 · 요약 판 = 어둡게만(처음 값)") + fig(wide_fbs("lt"), "라이트 · 무대는 먹(규칙 예외) · 패널은 테마대로")
    fwc = fig(wide_fbs("dk", start=0, face=1), "펼친 화면 · 현상 액자(사진 표지)")
    def cc(shape=1, frame=0, ta="p0", ka=0, v=1, hue="0.62,0.55,1,1", irid=2):
        return (f'<div class="lqst hm6 cmpc" data-bud="70000" data-flip="1" data-hue="{hue}" data-ta="{ta}" data-tb="{ta}" data-tm="0" data-ka="{ka}" data-kb="{ka}" '
                f'data-shape="{shape}" data-frame="{frame}" data-irid="{irid}" data-cardv="{v}" data-cs=".74"><canvas class="cardcv" aria-hidden="true"></canvas></div>')
    firid = (fig(cc(1, irid=0), "무지개 없음 — 맑은 아크릴만") + fig(cc(1, irid=1), "아주 약하게") + fig(cc(1, irid=2), "<b>약하게 — 확정</b>") + fig(cc(1, irid=3), "보통"))
    fframe = (fig(cc(1, 0), "<b>안쪽 테 없음 — 처음 값</b>") + fig(cc(1, 1), "흰 가는 선 + 아래 금선 — 비교만") + fig(cc(1, 0, "p2", 1), "아이콘만 — 맑은 판에 새긴 서리 선")
              + fig(cc(1, 0, v=0), "이전 안 — 참고 이미지 전(어두운 판 · 은 광택 줄무늬) — 쓰지 않음(사용자, 2026-12-09)"))
    fda = fig(lay_da("lt"), "라이트") + fig(lay_da("dk"), "다크")
    l1, l2 = light_screens("lt")
    _, d2 = light_screens("dk", open_k="g")
    _, n2 = light_screens("lt", nophoto=True)
    a1, a2 = photo_ask("lt"), photo_ask("dk", edited=True)
    edge = _e(EDGE_MEMO)
    tasks = _tbl(["할 일", "보이는 방법", "쓸기 말고(접근성)", "메모"], TASKS)
    mot = _tbl(["움직임", "무엇이", "길이 · 곡선", "동작 줄이기"], MOTION)
    dec = _tbl(["항목", "사용자 답", "결정"], DECIDED_H)
    return f"""<section class="blk" id="home"><div class="rxh"><h2 class="sh2">홈 — 프로젝트 넘기기 (8판 · 앱 반영 전 마지막 컨펌)</h2><span class="rx">(규칙 예외 포함)</span></div><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="note">사용자: 「홈(서재)에서, 좌우 슬라이드로 프로젝트를 바꿀 수 있으면 좋을 것 같은데, 저 유리시계가 떠있고, 좌우 스와이프하면 색상과 프로젝트 텍스트만 은은하게 바뀌는거야. …」 — <b>홈 = 앱의 첫 화면</b>(새로), <b>서재 = 지금 서재 그대로</b>(전체 목록 · 정리 · 보관). 순서는 최근 수정순, 보관 · 기밀 서고 프로젝트는 나오지 않습니다. 마지막 다음 칸은 빛이 꺼진 회색 모래시계 + 가운데 「+」. 조사: <code>research/home-carousel.md</code> · <code>research/home-glass-card.md</code>.</p>
<h3 class="serif" style="font-size:20px;margin:16px 0 6px">확정 요약</h3>
{dec}
{credits.line("홈")}
<div class="btns" style="margin:10px 0 0"><button type="button" class="play" data-lq2="slow:1" aria-pressed="false">3배 천천히(이 페이지 전체)</button><button type="button" class="play" data-hmall="end">모두 끝 칸(회색 +)으로</button><button type="button" class="play" data-hmall="0">모두 처음으로</button><button type="button" class="play" data-hmsafe="1" aria-pressed="false">안전 영역 보기</button></div>
<h3 class="serif" style="font-size:20px;margin:18px 0 6px">1. 꼭 되어야 하는 일 — 사용성 먼저</h3>
{tasks}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">2. 기본 — 라 전체 화면 · (ㄱ) 투명 시스템 바 <span class="rec">확정</span> <span class="rx">(규칙 예외)</span></h3>
<p class="note">무대(어둠 · 빛줄기 · 빛 고리 · 매달린 실)가 상태 표시줄 · 내비게이션 바 · 둥근 모서리까지 꽉 찹니다. <b>무대만 끝까지, 글자 · 단추 · 표시는 안전 영역 안</b>(「안전 영역 보기」). 무대가 늘 먹이라 상태 표시줄 · 제스처 막대는 라이트 · 다크 모두 밝은 색. 메뉴(☰)와 서재는 위 안전 영역 안의 반투명 작은 원 단추. 쓸기는 옆 가장자리 띠(24dp) 안쪽에서만 — 띠에서 시작한 쓸기는 시스템 뒤로 가기. <b>모래시계를 누르면 뒤집혀 표지 그림</b>(5절).</p>
<div class="lqphr hmrow">{fbg}</div>
<pre class="cm">{edge}</pre>
{credits.line("홈 라")}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">3. 모래시계 색 — 네 칸 · 프리셋 넷 <span class="rx">(규칙 예외)</span></h3>
<p class="note">사용자: 「아니 모래 시계의 금속 색상 말이야. 그게 계속 하늘색? 금속으로 유지되고 있잖아」 · 「그러니까, 저 색상을 조절하게 하는데, 시계 색상 / 유리 색상 / 액체 색상 / 광원 색상 이런 식으로 나눠서」 — 예전에는 금속(육각 테 · 위아래 판)이 환경 반사 · 뒤 빛 · 테 산란에 박힌 푸른 기운 때문에 프로젝트와 상관없이 <b>하늘색 은</b>이었습니다. 이제 바탕은 <b>중립 은</b>(무채)이고, 네 칸이 표지 대표색에서 따로 나뉩니다 — <b>시계</b> = 같은 색조 · 채도 낮게 · 어둡게(양극산화 금속), <b>유리</b> = 옅게(흡수색 · 가장자리 빛), <b>액체 · 광원</b> = 밝고 맑게. 금속은 깊고 차분하게, 빛은 밝고 맑게 — 같은 계열 안에서 구분됩니다. 넘기면 네 칸이 함께 은은하게 바뀌고, 끝 칸(빛 꺼짐)은 중립 은. <b>프리셋 넷(사용자, 2026-12-09)</b>: 「4가지를 프리셋으로 먼저 제공해주면 안되나? 갤럭시의 컬러팔레트처럼. 그 다음에 사용자가 원하는 조합을 선택하거나 직접 변경하는거지.」 — 넷 다 표지 사진에서 만듭니다. ① <b>한 빛</b>(처음 값) 대표색 하나, 깊이만 다르게 · ② <b>여러 빛</b> 사진의 짙은 · 은은한 · 선명한 · 밝은 색(Palette의 짙은 선명 · 은은함 · 선명 · 밝은 선명)을 시계 · 유리 · 액체 · 광원에 하나씩 · ③ <b>짙은 유리</b> 유리도 진하게 · 색조 28° 비킴 · ④ <b>짙은 시계</b> 시계 짙게 · 액체 옅게. 금속 물들임은 사용자 「더 약하게」로 넷 모두 75% → 50%(④는 110% → 73%). 아래는 프리셋 넷(열, 「예전 하늘색」 칸은 비교로 남김) × 프로젝트 색 넷(줄). 청록은 테마 색에 없어 라일락으로 대신했습니다.</p>
{body_grid()}
<p class="note"><b>처음 값 ① 한 빛</b> — 한 색조 안에서 깊이만 달라 모래시계가 한 물건으로 읽힙니다. ② 여러 빛은 사진 속 다른 색이 칸마다 들어가 가장 다채롭고(사진이 없으면 만들 수 없어 흐리게 「사진이 있어야 해요」), ③은 유리가 진해지고 색조가 비켜 빛과 다른 색 한 겹이 생기며(채도 낮은 라일락에서는 ①과 거의 같음), ④는 금속이 더 짙고 위 · 아래 액체 번짐이 옅어집니다. 사진이 없으면 표지 색 하나로 ① · ③ · ④를 만듭니다.</p>
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">4. 펼친 화면 — 옆 요약 <span class="rec">확정</span> <span class="rx">(규칙 예외)</span></h3>
<p class="note">사용자: 「펼친 화면에서는 '펼친화면 - 옆 요약' 형태로 나오는게 맞을 것 같아. 요약과 옆 사이드 패널의 사이 부분에 보이는 시계 영역을 상하좌우 꽉 채우고, 요약 정보가 있는 곳만 자연스럽게 색상이 이어지도록 해두면 되잖아. …」 — <b>사이드 패널은 따로</b>(테마대로, 상태 표시줄 아래부터), 그 오른쪽은 <b>위아래 · 좌우 끝까지 먹 무대</b>(상태 표시줄 아래까지 — 그래서 상태 표시줄은 한 가지 밝은 색). 모래시계 · 빛줄기 · 고리 · 실 · 먼지는 패널과 요약 사이 <b>모래시계 영역</b>(무대 폭의 58%) 가운데 — 렌즈를 옆으로 옮겨(off-axis) 원근이 비틀리지 않게. 무대 바탕은 요약 뒤까지 이음매 없이 이어지고, <b>요약은 무대 위에 뜬 판</b> — 「설정 › 화면 효과 › 뒤 배경 처리」를 따름(처음 값 어둡게만 = 반투명 먹, 서리유리면 흐림). 언더 디스플레이 카메라 자리(점선)는 요약 판 위로 비켜 둠.</p>
<div class="btns" style="margin:6px 0 0"><button type="button" class="play" data-hmsum="gls" aria-pressed="false">요약 판을 서리유리로 보기</button></div>
<div class="lqphr hmrow hmwide">{fws}</div>
<p class="note"><b>비용(이 데스크톱 · 높음 · 21프레임 가운데값)</b>: <span data-fbcost>「재기」를 누르세요</span> <button type="button" class="play" data-hmcost="1">이 기기에서 재기</button> — 폰에서는 앱에 넣은 뒤 실제 기기로. 늘 도는 연출이라 60fps(<code>cap60</code>) + 픽셀 상한(커버 16만 · 펼침 23만 px). 마지막 빌드: 커버 14–16ms · 펼침 10–13.5ms · 카드 1ms 아래(데스크톱).</p>
{credits.line("홈 펼침")}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">5. 홈 보기 — 모래시계 / 현상 액자 <span class="rec">9판</span> <span class="rx">(규칙 예외)</span></h3>
<p class="note">사용자(2026-12-09): 「음... 화면 전환 효과에 파도처럼 액체 은이 쓸고 지나가는게 있잖아, 그거 중간단계를 하나 넣으면 어떨까? … 홈화면에서 프로젝트를 열때도, 시계/광추가 녹으면서 화면 전체로 확장되고, 그 다음에 전환되는거야. (이번 시계->광추 전환효과랑 비슷) 이번에 이 광추 같은 경우에도 그냥 홈 보기 옵션(모래 시계 / 현상 액자(광추))로 나누어서 해두는 편이 더 편할 것 같아. 누르면 그냥 살짝 인터렉션이 발생하고, '이어쓰기' 대신에 '열기'로 해서 프로젝트를 바로 진행할 수 있도록 하는거지. 그리고 홈에 뜨는 것의 기준은, 서재에 있는 프로젝트들 중에서, 즐겨찾기에 등록된 작품들을 기준으로 하는거야. 홈에서 새프로젝트를 추가한건 바로 서재에만 들어가고, 즐겨찾기 표시를 하면 홈에서도 볼 수 있는거지.」 — <b>누르면 뒤집히던 동작은 쓰지 않음(사용자, 2026-12-09 — 보기 옵션으로)</b>. 대신 <b>설정 › 화면 효과 › 「홈 보기」</b>에 <b>모래시계(처음 값) / 현상 액자</b> 두 줄. 현상 액자 = 앞서 정한 광추형 카드 그대로(맑은 아크릴 두 장 · 네 꼭지점 45° · 약한 무지개 + 광원 25% · 빛 고리 · 빛줄기 없음 · 실은 뒤로). 어느 보기든 <b>넘기기 · 끝 칸(새 프로젝트) · 색 프리셋 규칙이 같음</b>. 현상 액자의 끝 칸 = 그림 없는 빈 아크릴 + 가운데 「+」, 사진 없는 프로젝트 = 아이콘 각인 판.</p>
<div class="lqphr hmrow">{fig(vs1, "설정 › 화면 효과 — 모래시계(처음 값)")}{fig(vs2, "현상 액자를 고른 모습(다크)")}</div>
<p class="note"><b>누르면 살짝 반응만</b>(200–400ms 안): <b>모래시계</b> = 340ms 동안 살짝 기울었다 돌아오며 속 모래가 출렁임(감쇠 진동 1.5번 · 최대 약 11°, 유리는 그 반만 기욺 — 기울기 입력과 같은 길). <b>현상 액자</b> = 320ms 동안 판이 3.5% 눌렸다 돌아오며 무지개 띠가 한 번 지나감. 길이 까닭: 누른 것이 확실히 보이되 넘기기 · 열기를 막지 않는 짧은 피드백(Material 누름 반응 · iOS 탭 피드백이 모두 이 범위). 동작 줄이기 = 기울기 · 눌림 없음, 무지개 띠는 멈춘 자리. 아래 폰들을 직접 눌러 보거나 단추로.</p>
<div class="btns" style="margin:6px 0 0"><button type="button" class="play" data-hmnudge="1">모두 눌러 보기</button></div>
<p class="note" style="margin:16px 0 4px"><b>현상 액자 보기</b> — 그림 · 아이콘 각인 · 끝 칸(빈 아크릴 + 「+」). 좌우로 넘겨 보세요. 아래 「앞으로 · 거꾸로」는 <b>보기를 바꿀 때의 연출(확정 — 사용자, 2026-12-09)</b>: 설정 › 화면 효과의 미리보기에서 보기를 고르면 「녹아 다시 굳음」으로 모양이 바뀜(위 설정 폰의 두 줄을 눌러 보세요). <b>홈으로 돌아왔을 때 한 번 더 보여 주지는 않음</b> — 방금 미리보기에서 본 연출을 다시 기다리게 되어서, 홈은 바로 고른 보기로 열림.</p>
<p class="note"><b>현상 액자의 출발(8판)</b> — 사용자: 「…어차피 우리 프로젝트에 이미지 넣을거잖아? 그걸 마치 '붕괴 스타레일'에 나오는 '광추'처럼 연출해보는건 어떨까? 저 시계를 누르면, 시계가 뒤집어지고 자연스럽게 홀로그램 유리패널 2장 사이에 나타나는 그림(사용자 지정)이 나타나는거야. 이것도 자이로 효과를 받고.」 — <b>기법만</b> 가져왔습니다. <b>8판(2026-12-09)</b>: 사용자 제공 스크린숏 3장을 직접 보고 다시 그림 — 지난 판은 원본을 못 보고 짐작한 「어두운 판 + 홀로그램 줄무늬」였고, 실제는 <b>거의 투명한 맑은 아크릴 판 두 장</b>(그림을 품은 앞판 + 아래 · 오른쪽으로 어긋나 조금 돈 빈 뒤판)이었습니다. 카드 틀 모서리 모양 · 이름판 · 로고 · 별 등급 · 화면 구성은 쓰지 않습니다.</p>
<p class="note"><b>보기를 바꿀 때 — 「녹아 다시 굳음」(사용자 고름, 「3번」 · 9판부터 보기 전환 · 열기의 녹기로 씀)</b>: <b>모래시계라는 물건 하나만</b> 카드로 바뀌고 주변 장식(매달린 실 · 빛 번짐 · 무대)은 끊기지 않고 그대로 움직입니다. 금 먼지는 <b>현상 액자에서만</b> 일곱 점이 천천히(굳는 구간에서 나타남 — 9판). <b>빛 고리 · 빛줄기는 카드 면에서 뺌</b>(사용자 「그 광추형태로 보기에서 굳이 빛 고리가 필요할까 싶은데, 어차피 그림 뒤로 렌더링 되는것 같기도 하고」 → 빛줄기도 「둘다 빼기」, 2026-12-09 — 커버 · 펼친 화면 모두. 렌즈 줄기 · 별 글린트도 빛줄기와 함께). ① <b>녹기 0–420ms</b>(9판 보충 — 300ms에서 늘림: 「너무 빨리 녹아」 지적을 같은 원칙으로 반영, 합 1000ms는 그대로): 유리 몸 · 판 · 속 액체가 액체 은(시계 색으로 물듦)으로 녹으며 위에서부터 처져 아래에서 자라는 덩이로 흘러듦(거리장 하나 — 9판까지의 「두 모양 거리장을 그냥 섞기」 대신) — 빛 고리 · 빛줄기도 함께 옅어져 사라짐(돌아갈 때는 마지막 구간, 다시 굳어 모래시계가 되며 나타남). ② <b>퍼짐 420–680ms</b>: 덩이가 카드 크기의 평평한 판으로 퍼지고 가장자리가 출렁임. ③ <b>굳음 680–1000ms</b>: 출렁임이 잦아들며 판이 다시 맑아지고 아크릴 두 장으로 나뉨(뒤판이 아래 · 오른쪽으로 비켜 섬) · 모서리 빛이 켜지고 깎인 모서리가 섬 · 굳는 면 아래로 그림이 비쳐 올라옴 · 마지막에 무지개 띠가 한 번 지나감 · 정면에서 쉬는 자세(약 15°)로 자리 잡음. 길이 까닭: 녹기는 무르게 시작하는 맛이 보이게(420), 퍼짐은 출렁임이 한 번 보일 만큼(260), 굳음은 그림이 떠오르는 것이 주인공(320) — 합 1000ms <b>확정</b>(사용자, 2026-12-09) 안에서 나눔만 바꿈(질문). <b>남은 이음매</b>: 다 굳을 무렵 3D 판 → 카드 그림판으로 넘어가는 320ms는 같은 크기 · 같은 자리에서 겹쳐 바뀌는 교차(카드는 다른 셰이더) — 한 셰이더로 합치는 일은 다음 판. <b>돌아가기</b>(다시 누르기 · 뒤로 가기) = 같은 길을 거꾸로 800ms(확정) — 판이 다시 녹아 모여 위로 솟으며 모래시계 모양으로 굳음. 번짐은 카드 <b>뒤</b>(카드 바로 뒤 가운데 번짐 — 빛줄기가 빠진 만큼 낮추는 양을 40% → 20%로 줄여 카드가 허공에 뜨지 않게, 그림은 그대로 읽힘), 매달린 실은 카드 <b>뒤로 지나감</b>(확정 — 판이 맑아 실이 비쳐 보임). 아래 단추로 앞으로 · 거꾸로 · 한 단계씩 · 3배 천천히. <b>재질</b>: 판은 거의 투명(뒤 무대가 그대로 비침) · 두께가 있어 <b>가장자리만 1–2px 빛 선</b>(빛 받는 변은 밝고 반대 변은 어둡게, 기울이면 빛 한 점이 변을 따라 흐름) · 한쪽 위 모서리에서 번지는 <b>옅은 서리 반사</b>(기울이면 미끄러짐) · 모서리 한 점에만 아주 작은 분산 · 앞판에 은은한 무지개 띠 하나(아래 세기 셋). 판 전체를 덮는 홀로그램 줄무늬 · 무지개 면은 없음. <b>층</b>: 뒤판(빈 판, 윤곽선만 보임 · 아래 오른쪽으로 밀리고 약 3° 돎) → 앞판(그림이 폭의 약 6% 맑은 여백 안에 꽉 참, 2:3). 두 판 사이가 실제 깊이라 기울이면 어긋남이 바뀝니다. <b>쉬는 자세</b>: 세로축 약 15° · 평면 안 약 2.5° 기울어 떠 있음. <b>무대</b>: 모래시계 무대 그대로(카드 캔버스는 바탕이 투명 — 뒤 무대가 판을 통해 비침). 빛기둥 · 파편은 없음, 그림자 거의 없음. <b>색</b>: 판은 무색에 가깝게, 모서리 빛만 광원 색(14%) · 유리 색(22%)을 옅게— <b>시계 색상은 카드에 영향 없음</b>(지난 판의 「판 테 = 시계 색」은 바꿈). <b>자이로</b>: 모래시계와 같은 기울기 입력, 「기울이면 따라 움직임」을 끄면 멈춤. 사진이 없는 프로젝트는 <b>표지 아이콘을 맑은 판에 새긴 서리 선</b>으로(아이콘 밝기를 새김 깊이로 써서 빛을 받음 — 칠한 바탕 없이 판이 그대로 비침, 기울이면 새긴 면의 빛이 움직임). <b>동작 줄이기</b>: 녹지 않고 모래시계 몸 ↔ 카드 150ms 교차 페이드(주변 장식은 그대로), 기울기 시차 없음, 무지개 띠는 멈춘 한 자리에 옅게(페이지 위 「동작 줄이기」 단추로 확인).</p>
<div class="btns" style="margin:6px 0 0"><button type="button" class="play" data-hmtilt="-1">기울기 왼쪽</button><button type="button" class="play" data-hmtilt="0">가운데</button><button type="button" class="play" data-hmtilt="1">기울기 오른쪽</button></div>
<div class="btns" style="margin:6px 0 0"><button type="button" class="play" data-mlt="fwd">앞으로(모래시계 → 카드)</button><button type="button" class="play" data-mlt="rev">거꾸로(카드 → 모래시계)</button><button type="button" class="play" data-mlt="-" aria-label="한 단계 뒤로">◀ 한 단계</button><button type="button" class="play" data-mlt="+" aria-label="한 단계 앞으로">한 단계 ▶</button><button type="button" class="play" data-lq2="slow:1" aria-pressed="false">3배 천천히</button> <span class="note" data-mltr aria-live="polite" style="margin-left:6px">진행 1.00 · 카드</span></div>
<div class="lqphr hmrow" id="hmcardrow">{fcard}</div>
<div class="lqphr hmrow hmwide">{fwc}</div>
<p class="note" style="margin:14px 0 4px"><b>모서리 — 네 꼭지점 45°(확정)</b>: 사용자 「광추의 아크릴 판, 그림의 모양을 네 꼭지점이 직각이등변삼각형 형태로 잘려있는 직사각형의 형태로.」 — 앞판 · 뒤판 · 그림 모두 네 꼭지점을 45°로 똑같이 깎은 직사각형(팔각형). 깎는 다리 길이 = 판 짧은 변의 8%, 그림은 맑은 여백(판 짧은 변의 약 6%)과 평행하도록 판 다리에서 여백 × (2 − √2)를 뺀 길이(그림 짧은 변의 약 5%) — 그래서 깎인 변의 여백도 옆 변과 같음. 모서리 빛 · 두께 선은 깎인 변을 따라 이어지고, 「녹아 다시 굳음」의 굳음 단계에서 둥근 판이 이 모양으로 섬. 사진 없는 프로젝트의 아이콘 각인 판도 같은 모양. 가 · 나(정육각형 120°) · 다 비교는 쓰지 않음(사용자, 2026-12-09 — 네 모서리 45°).</p>
<p class="note" style="margin:14px 0 4px"><b>은은한 무지개 띠 — 세기 셋</b>(사용자: 「광추...에 무지개 홀로그램 효과가 은은하게라도 들어가있으면 볼만할 것 같은데」 — 원본에는 없는, 우리가 더하는 것). 앞판에만, 판 전체가 아니라 <b>빛을 받는 각도에서만</b> 얇은 띠 하나가 비스듬히 지나갑니다(박막 간섭 근사 — 색이 위상에 따라 돎). 그림 밝은 곳 위에서는 65%까지 약해지고, 모서리 분산 점과 같은 팔레트. 위 「기울기」 단추로 띠가 옮겨 가는 것을 보세요. 기울기를 끄거나 동작 줄이기면 멈춘 한 자리에 60%로만. <b>약하게로 확정</b>(사용자, 2026-12-09) — 아주 약하게는 폰 밝기에서 거의 안 보이고, 보통은 사진 어두운 부분에서 띠가 그림보다 먼저 읽힘. <b>확정</b>: 「모래시계 색」의 광원 색을 띠에 25%만 섞음(무대 빛과 같은 집안으로).</p>
<div class="lqphr hmrow cmpr">{firid}</div>
<p class="note" style="margin:14px 0 4px"><b>그림 안쪽 테 — 없음(처음 값) / 흰 선 + 아래 금선(비교)</b>. 참고 그림 2에만 있는 장식이라 원본 테에 가장 가까운 요소 — 처음 값은 없음. 오른쪽 끝은 지난 안(참고 이미지를 보기 전 짐작으로 그린 것 — 어두운 판 전체에 은 광택 띠 + 줄무늬)을 비교용으로 남긴 칸. 새 무지개 띠는 맑은 판 위 한 줄, 빛 받는 각도에서만이라 다름.</p>
<div class="lqphr hmrow cmpr">{fframe}</div>
<p class="note"><b>조작 정리(9판)</b>: 누르기 = 살짝 반응만. 열기 = 「열기」 단추(이름 아래 · 펼친 화면은 요약 판 안) — 5-2 연출. 좌우 쓸기 = 다음 · 이전 프로젝트(현상 액자면 그림만 교차 페이드), 끝 칸 = 새 프로젝트. 키보드: 좌우 화살표 = 넘기기, Enter = 열기, Space = 누름 반응. TalkBack: 무대에 동작 「열기」 · 「다음 · 이전 프로젝트」. <span class="off6">누르면 뒤집기 · Space 뒤집기 · Esc 모래시계로 — 쓰지 않음(사용자, 2026-12-09 — 보기 옵션으로)</span></p>
{credits.line("홈 카드")}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">5-2. 「열기」 — 한 덩이로 녹아 고이고, 퍼져 덮고, 밀려 올라가며 개요 <span class="rec">9판 보충</span> <span class="rx">(규칙 예외)</span></h3>
<p class="note">사용자(2026-12-09): 「그, 모래시계가 녹아서 프로젝트 화면이 열리는 과정까지 이어지는거 있잖아? 그거, 뭔가 좀 이상하지 않아? 녹아서 뭉쳐지는 오브젝트 -> 별도의 오브젝트 생성 후 확장으로 구성되어 있어서 전혀 매끄럽지도 않잖아 지금. 너무 빨리 녹아버려서 녹아버린다는 그 부드러운 느낌도 전혀 없고 말이야」 — 9판은 3D 무대의 녹은 덩이 위에 2D 원을 새로 띄워 키웠습니다(두 물체). 다시 만든 판은 <b>처음부터 끝까지 3D 무대의 거리장 하나</b>: 모래시계 거리장의 공간을 당겨 처지게 하고(공간 변형), 흘러내리는 줄기 · 고인 웅덩이 · 덮는 막을 부드러운 합집합(smooth union)으로 같은 몸에 붙입니다. 새로 생기는 물체 · 교차 페이드 없음.</p>
<p class="note"><b>시간표(앞 1800ms)</b> ① <b>녹기 0–850ms</b> — 천천히 시작(처음 150ms는 거의 무르기만): 녹는 앞선이 위에서부터 내려오며 그 위가 무너져 앞선 자리로 내려앉고(위가 먼저), 무너진 윗덩이는 옆으로 흘러 좁아지며 아래 몸을 반죽처럼 덮음 — 둥근 등 · 넓은 바닥의 한 덩이(지붕 · 처마 · 기둥 모양 없이), 둘레는 고르지 않게 혀처럼 처짐. 아래에는 녹은 만큼 둥근 품이 자라 고임. <b>받침 면</b>: 녹기와 함께 덩이 아래에 옅은 바닥 빛 · 맞닿은 그림자 · 되비침이 나타나 웅덩이가 바닥에 놓여 보임(9판 보충 3 — 허공에 뜬 접시처럼 보이지 않게). 유리는 천천히 액체 은으로(그동안 굴절 · 반사 살아 있음), 시계 색으로 물든 은. 200ms쯤부터 처진 혀 끝에서 줄기 다섯이 <b>제각각 늦게 · 다른 빠르기로</b> 덩이 겉을 타고 흘러내림 — 위가 굵고 아래로 가늘어지며, 옆으로 조금 휘고 끝이 흔들리고, 끝에 방울이 아래로 불룩하게 맺힘. 다 흐른 줄기는 꼬리가 끊겨 방울로 떨어짐. 녹은 양만큼 웅덩이가 자람(가장자리 = 두께만큼 둥근 표면 장력 테). 빛줄기 · 빛 고리 · 속 빛은 녹는 만큼 옅어지고, 글자 · 단추는 처음 470ms에 걸쳐 옅어짐. ② <b>퍼짐 700–1260ms</b> — 남은 몸이 웅덩이로 내려앉고 웅덩이가 그대로 바깥으로 번짐(부피를 지키며 얇아짐 — 마지막엔 2px 막), 가장자리가 출렁이며 밀려감. 막의 물결은 짧은 물결 여럿이 엇갈리게(화면 전체가 한꺼번에 밝아졌다 어두워지지 않게). 같은 동안 카메라가 웅덩이를 내려다보게 돌아 막이 화면 끝에 닿고 다 덮음(매달린 실은 화면 위로 빠져나감). 색은 은으로 모임. <b>덮인 순간의 밝기</b>: 덮는 막은 노출을 낮추고 밝은 반사를 눌러 담아 짙은 음영과 흐르는 반사가 남음 — 다크 평균 밝기(sRGB 0–1, 중간 회색 ≈ .5) 고임 .10 → 퍼짐 .15 → 덮기 시작 .23 → 다 덮음 .30–.34(6초 표본 최소 .27 · 최대 .36), .8 넘는 화소 0%. ③ <b>덮인 채 너울 1150–1510ms</b>(겹쳐 시작) · ④ <b>밀려 올라감 1400–1800ms</b> — 막의 끝이 둥글게 말린 채 위로 밀려 올라가며 아래에서 개요가 드러남(물결 전환과 같은 물결선). <b>길이 까닭</b>: 「부드럽게 녹는다」가 읽히려면 녹기만 850ms(처음 150ms는 거의 움직이지 않는 무름), 퍼짐은 덮는 동작이 한 번에 보이게 560ms, 끝은 물결 전환의 밀려 올라감과 같은 400ms. <b>기다림이 되지 않게</b>: 녹는 동안 화면을 누르면 남은 녹기가 3배로 빨라져 바로 퍼짐으로(아래 폰을 재생 중에 눌러 보세요). <b>짧은 대안</b>: 연출 품질 「낮음」 = 물결 세 박자(960ms, 3D 녹음 없음) · 동작 줄이기 = 150ms 교차 페이드.</p>
<p class="note"><b>거꾸로(개요 → 홈, 1500ms)</b>: 같은 길을 되감음 — 위에서 막이 말린 끝으로 내려와 덮고 → 카메라가 물러나며 막이 웅덩이로 모이고 → 줄기가 거슬러 올라가며 몸이 천천히 일어나 모래시계로 굳음(굳기 약 670ms). <b>현상 액자 보기에서 열 때</b>: 카드가 「녹아 다시 굳음」을 거꾸로 밟아 판으로 물러진 뒤, 그 판이 같은 방식으로 처져 고이고 퍼짐 — <b>이번 시안에는 모래시계 쪽만 그림</b>(카드 쪽은 다음 판). <b>어디가 열리나 — 늘 개요(확정 — 사용자, 2026-12-09)</b>. <span class="off6">마지막으로 있던 곳(제안) — 쓰지 않음(사용자, 2026-12-09)</span> <span class="off6">9판 녹은 덩이 → 2D 원 확장 — 쓰지 않음(사용자, 2026-12-09 — 따로 만든 물체)</span></p>
<p class="note"><b>참고한 공개 기법</b>: 공간 변형 · 부드러운 합집합 · 둥근 원기둥 거리 함수(Inigo Quilez 「distance functions」 · 「smooth minimum」, MIT 기법) · 점성 유체가 처지며 흐르는 모습(Carlson 외 「Melting and Flowing」, SCA 2002 — 온도에 따라 점성이 떨어지며 형태가 무너지는 시뮬레이션) · 표면 장력 웅덩이 가장자리 · 「녹는 왁스」 거리장 셰이더 사례 — 출처 · 라이선스는 research/home-glass-card.md.</p>
{ob}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">5-3. 홈에 뜨는 프로젝트 — 서재의 즐겨찾기만 <span class="rec">9판</span></h3>
<p class="note">사용자: 「홈에 뜨는 것의 기준은, 서재에 있는 프로젝트들 중에서, 즐겨찾기에 등록된 작품들을 기준으로 하는거야. 홈에서 새프로젝트를 추가한건 바로 서재에만 들어가고, 즐겨찾기 표시를 하면 홈에서도 볼 수 있는거지.」 — 홈 넘기기에는 <b>즐겨찾기한 프로젝트만</b>, 순서는 <b>사용자가 직접 정함</b>(확정 — 아래 「홈 정리」). <span class="off6">최근 수정순 — 쓰지 않음(사용자, 2026-12-09)</span> <b>보관 · 기밀 서고 프로젝트는 즐겨찾기여도 빠짐</b>(기존 규칙 「보관 · 기밀 서고는 홈에서 빠짐」과 같게 — 기밀 서고는 잠금 화면 밖에 이름이 드러나면 안 되어서). 끝 칸에서 새 프로젝트를 만들면 <b>서재에만</b> 들어가고 <b>새 프로젝트로 바로 들어감</b>, 아래 알림 「서재에 넣었어요 · 즐겨찾기하면 홈에 떠요」 + 「즐겨찾기」 단추(<b>확정</b> — 알림은 4초, 누르면 별이 켜지고 홈 끝 칸 바로 앞에 들어감). <b>즐겨찾기가 하나도 없을 때</b>: 끝 칸(빛 꺼진 모래시계 + 「+」)만, 안내 「홈이 비어 있어요 · 서재에서 별을 누르시면 여기에 띄워 둘게요.」(조수체 · 해요체) + 「서재로」.</p>
<div class="lqphr hmrow">{fig(em1, "즐겨찾기 없음(라이트 · 무대는 먹)")}{fig(em2, "즐겨찾기 없음(다크)")}{fig(npn, "끝 칸에서 새 프로젝트를 만든 직후(확정)")}</div>
<h4 class="serif" style="font-size:17px;margin:18px 0 4px">홈 정리 — 길게 눌러 순서 · 빼기 <span class="rec">9판 보충 · 제안</span></h4>
<p class="note">사용자: 홈 순서는 <b>직접 정함</b>(설문, 2026-12-09). 넘기기 화면은 한 번에 하나만 보여 끌기가 어려워 <b>정리 모드</b>를 둡니다. <b>들어가기</b>: 홈 무대를 길게 누름(500ms, 안드로이드 기본 길게 누르기) → 누름 반응 뒤 무대가 어두워지며 프로젝트들이 <b>작은 줄 목록으로 내려앉음</b>(지금 프로젝트의 모래시계 · 카드가 줄어 첫 줄 썸네일 자리로 — 공유 요소, 아래에서 위로 350ms, 동작 줄이기 = 교차 페이드). <b>줄</b>: 왼쪽 끌기 손잡이 · 표지 썸네일 · 이름(명조) · 메타 · ⋮. <b>끌기</b>: 손잡이를 잡거나 줄을 길게 눌러 들면 줄이 먹 테로 떠오르고, 놓일 자리에 점선 칸이 열림(그림자 · 광택 없음 — 시안 A). <b>⋮ 메뉴</b>: 「앞으로 옮기기 · 뒤로 옮기기 · 서재에서 보기 · 즐겨찾기에서 빼기」 — 앞뒤 옮기기는 <b>끌기 대신 쓰는 접근성 동작</b>이기도 해서 TalkBack 동작 목록에도 같은 넷을 둠(옮기면 「n번째 자리로」 읽어 줌). 빼면 그 줄이 접히고 아래 알림 「홈에서 뺐어요」 + 「되돌리기」. <b>나오기</b>: 「완료」 · ✕ · 뒤로 가기 → 같은 길을 거꾸로, 들어오기 전 보던 프로젝트로. 끝 칸(새 프로젝트)은 목록에 흐리게 「늘 맨 끝」으로만 — 옮길 수 없음.</p>
<p class="note"><b>순서 규칙(제안)</b>: ① <b>새로 즐겨찾기한 프로젝트는 맨 뒤</b>(끝 칸 바로 앞) — 홈 넘기기에서 마지막에 나타남. ② <b>순서는 하나</b> — 홈 순서가 곧 즐겨찾기 순서. 서재의 기존 규칙 「즐겨찾기한 것은 책장 맨 앞」(범위 문서 서재 패널)은 그대로 두고, 맨 앞에 모인 즐겨찾기들이 <b>이 순서대로</b> 놓임. 서재 패널의 「즐겨찾기」 목록도 같은 순서. 서재에서는 순서를 바꾸지 않음(정리는 홈에서만 — 바꾸는 곳이 하나). ③ 보관 · 기밀 서고로 옮긴 프로젝트는 홈에서 빠지되 자리는 기억하지 않음(돌아오면 맨 뒤). ④ 순서는 프로젝트 파일이 아니라 <b>앱 설정</b>에 프로젝트 id 목록으로(파일을 다른 기기로 옮겨도 그 기기의 홈 순서와 섞이지 않게 — 파일 형식 문서는 그대로).</p>
<div class="lqphr hmrow">{fig(ar1, "정리 모드 — 끌어서 옮기는 중(다크)")}{fig(ar2, "정리 모드 — ⋮ 메뉴(라이트)")}</div>
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">6. 모래시계 색 고르기 — 네 칸 · 처음 값 자동 · 칸마다 직접 조정 <span class="rx">(규칙 예외)</span></h3>
<p class="note">사용자: 「기본으로 2를 진행하고, 거기서 세부조정으로 3도 가능하게 하면 안되나?」 + 「…시계 색상 / 유리 색상 / 액체 색상 / 광원 색상 이런 식으로 나눠서」 — 자리는 <b>프로젝트 설정 › 표지 › 「모래시계 색」</b>(표지 바로 아래). 시트 맨 위 <b>작은 실시간 모래시계</b>, 그 아래 <b>프리셋 견본 넷</b>(원 하나 = 시계 · 유리 · 액체 · 광원 네 칸 색 4분할 — One UI 「색상 팔레트」 견본처럼), 그 아래 네 줄(이름 · 지금 색 칩). 견본을 고르면 네 칸이 그 조합으로 채워지고, 줄을 누르면 그 칸의 <b>색 고르기</b>가 같은 시트에서 열립니다. 직접 바꾼 줄에는 「직접」, 고른 견본에는 「바뀜」 점. 맨 아래 「프리셋으로 되돌리기」. 사진을 바꾸면 직접 바꾸지 않은 칸만 다시 칠합니다. <b>색 고르기 — 두 방식</b>(사용자 「둘 다, 모드 전환으로.」): 「막대 셋」(색상 · 채도 · 밝기, 처음 값)과 「네모 판」(가로 채도 · 세로 밝기 판 + 색상 막대)을 위 작은 캡슐 둘로 오갑니다 — 시안 19 공용 부품도 같은 구조(다른 담당).</p>
<p class="note"><b>미리보기 강조(확정)</b>: 고치는 칸만 숨 쉬듯 은은하게 밝아짐(1.25초 주기 — 시계면 판, 유리면 몸, 액체면 속, 광원이면 빛줄기). 다른 칸을 어둡게 누르지는 않음(색 비교가 흐려져서). 아래 가운데 폰에서 줄을 눌러 보세요 — 색을 고르면 위 모래시계가 바로 바뀝니다.</p>
<div class="lqphr hmrow">{fig(l1, "프로젝트 설정 › 표지(라이트)")}{fig(l2, "모래시계 색 — 네 줄(라이트 · 눌러 보기)")}{fig(d2, "유리 색상 고르기(다크)")}{fig(n2, "사진 없는 프로젝트 — ②는 흐리게")}</div>
<p class="note"><b>표지 사진을 바꾸면 — 물어보기(확정)</b>: 사용자 「물어보기」 — 새 사진을 고른 뒤 표지 화면 위에 작은 확인 창 「모래시계 색도 새 사진에 맞출까요?」. 「맞추기」 = 고른 색 조합(프리셋)으로 새 사진에서 네 칸을 다시 만듦, 「그대로 두기」 = 지금 색 유지. 직접 바꾼 칸이 있으면 설명에 「직접 바꾼 칸은 그대로예요.」를 덧붙이고, 「맞추기」도 그 칸은 건드리지 않음. 창 밖을 누르거나 뒤로 가기 = 「그대로 두기」.</p>
<div class="lqphr hmrow">{fig(a1, "사진을 바꾼 뒤(라이트) — 직접 바꾼 칸 없음")}{fig(a2, "사진을 바꾼 뒤(다크) — 직접 바꾼 칸 있음")}</div>
<p class="note" style="margin:10px 0 4px"><b>색 고르기 — 단독 부품</b>(시안 19 위키 「색상 시안지」와 같은 부품. 칩 · 막대를 누르거나 끌어 보세요)</p>
<div class="cpkdemo">{colorpick()}</div>
{credits.line("홈 색")}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">7. 선택지 — 다 「무대 안」 (설정 › 화면 효과 › 홈 배치)</h3>
<p class="note">「(다)는 옵션으로 선택가능하게」 — 위 앱 막대 아래 큰 먹 무대 카드, 막대 표시는 위, 이름 · 이어 쓰기는 무대 아래쪽. 설정 줄은 앱 반영안 절의 「화면 효과」 시안(<b>홈 배치: 전체 화면 / 무대 안</b>, 처음 값 전체 화면, 미리보기가 바로 바뀜).</p>
<div class="lqphr hmrow">{fda}</div>
{credits.line("홈 다")}
<h4 class="serif" style="font-size:17px;margin:22px 0 4px">끝 칸 — 빛이 꺼진 모래시계 + 새 프로젝트</h4>
<p class="note">마지막 프로젝트에서 한 번 더 넘기면 빛이 700ms에 걸쳐 꺼지고(빛 색 → 은회색, 시계 · 유리는 중립 은, 빛줄기 · 먼지 없음, 속 액체는 굳은 은회색 수은), 모래가 그 자리에서 멈춥니다. 빛이 반쯤 꺼지면 가운데 + 단추. 돌아가면 멈춘 자리에서 다시 흐릅니다.</p>
{credits.line("홈 끝")}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">8. 사이드 패널 — 목록 순서</h3>
<p class="note">홈 · 서재 · 즐겨찾기 · 조사 수첩 · 기밀 서고, 아래 끝 앱 설정.</p>
<div class="lqphr hmrow">{"".join(fig(panel_phone(th), "라이트" if th == "lt" else "다크") for th in ("lt", "dk"))}</div>
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">9. 움직임</h3>
{mot}
<h3 class="serif" style="font-size:20px;margin:22px 0 6px">10. 홈의 이름 — 용어 셋마다</h3>
{names}
<details class="off6d"><summary>쓰지 않음(사용자, 2026-12-09) — 가 · 나 · (ㄴ) 몰입 모드 · 밝은 무대 ② · 지난 펼친 화면 둘</summary>
<p class="note" style="margin:8px 0 4px">「(라)의 ㄱ」 · 「전역이면 그냥 검은 배경」 · 「펼친화면 - 옆 요약」 결정으로 접음(지우지 않음).</p>
{figs_off}
<h4 class="serif" style="font-size:16px;margin:16px 0 4px">(ㄴ) 몰입 모드</h4><div class="lqphr hmrow">{fbn}</div>
<h4 class="serif" style="font-size:16px;margin:16px 0 4px">밝은 무대 ②</h4><div class="lqphr hmrow hmwide">{fboff}</div>
<h4 class="serif" style="font-size:16px;margin:16px 0 4px">지난 펼친 화면</h4><div class="lqphr hmrow hmwide">{fwold}</div>
</details>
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

/* 8판 — 유리 카드 캔버스 · 동작 줄이기 교차 페이드 */
.lqst.hm6 canvas.cardcv{position:absolute;inset:0;width:100%;height:100%;display:none;opacity:0}
.lqst.hm6.cmpc{aspect-ratio:3/4;min-height:0;border-radius:14px}.lqst.hm6.cmpc canvas.cardcv{display:block;opacity:1}
.cmpr>figure{flex:1 1 190px;max-width:250px}
.lqst.hm6.rmf canvas{transition:opacity .15s linear}
/* 8판 — 펼친 화면 옆 요약: 패널(상태 표시줄 아래부터) · 끝까지 찬 무대 · 무대 위 요약 판 */
.ph.wfbs .pin{background:var(--stBg)}
.wfbs .hmsw.wfsw{position:absolute;inset:0 0 0 150px;width:auto;height:auto}
.wfsp{position:absolute!important;left:0;top:24px;bottom:0;width:150px!important;z-index:3}
.wfarea{position:absolute;left:0;width:57.7%;bottom:16px;display:flex;align-items:center;justify-content:center;gap:16px;z-index:4}
.wfarea .hmdots{margin:0}
.wfsum{position:absolute;right:14px;top:36px;bottom:14px;width:228px;z-index:4;border-radius:18px;padding:14px 14px 12px;display:flex;flex-direction:column;gap:4px;color:var(--onSt);
  background:color-mix(in srgb,var(--stBg) 74%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--onSt) 14%,transparent);transition:background .2s,backdrop-filter .2s}
.wfsum[data-sumfx="gls"]{background:color-mix(in srgb,var(--stBg) 38%,transparent);backdrop-filter:blur(14px) saturate(1.15);-webkit-backdrop-filter:blur(14px) saturate(1.15)}
.wfsum .hmsums{position:relative;height:214px}
.wfsum .hmsum{position:absolute;inset:0;display:flex;flex-direction:column;gap:3px;opacity:0}
.wfsum .hmsum b{font-size:18px;color:var(--onSt)}.wfsum .hmsum>span:not(.fbcta),.wfsum .hmsum small{font-size:11.5px;color:var(--subSt)}
.wfsum .hmsh{color:var(--subSt);margin-top:6px}.wfsum .hmch{color:var(--onSt)}.wfsum .hmch svg{color:var(--subSt)}
.wfsum .hmsum>.fbcta{margin-top:8px;align-self:flex-start;font-size:13.5px;color:var(--stBg)}
.wfsum .hmj{color:var(--onSt)}.wfsum .hmj.on{background:color-mix(in srgb,var(--onSt) 14%,transparent)}
.lqst.hm6.wfs .hmplus{left:28.85%}
.wfbs .fbsb{z-index:5}.wfbs .fbhole{display:none}
.wfbs .fbsafe .s-udc{right:120px;top:6px}.wfbs .fbsafe .s-cut{display:none}
/* 8판 — 몸체 색 비교 */
.bgrid{display:flex;flex-direction:column;gap:8px;overflow-x:auto;max-width:100%;padding-bottom:6px}
.bgr{display:grid;grid-template-columns:64px repeat(5,150px);gap:8px;align-items:center}
.bgh{display:flex;flex-direction:column;gap:2px;font-size:11.5px;line-height:1.35}.bgh small{color:var(--ink2);font-size:10.5px}
.bgl{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600}
.lqst.hm6.hmb{width:150px;height:196px;aspect-ratio:auto;margin:0;border-radius:12px}
.lqst.hm6.hmb.rec{box-shadow:0 0 0 2px var(--prim)}
/* 8판 — 빛 색 화면 · 자유 선택 */
.lc1,.lc2{gap:6px}
.lcov{display:flex;gap:12px;align-items:center;padding:8px 4px 10px}
.cvthumb{width:72px;height:108px;border-radius:10px;box-shadow:0 0 0 1px var(--line2);flex:none;background:var(--inv)}
.lcovt{display:flex;flex-direction:column;gap:2px}.lcovt small{color:var(--ink2);font-size:11.5px}
.lcsw{display:inline-block;width:12px;height:12px;border-radius:50%;background:var(--sw);box-shadow:0 0 0 1px var(--line2);margin-right:-3px;vertical-align:-2px}
.lcsw.lg{width:22px;height:22px;margin:0;flex:none;box-shadow:0 0 0 1.5px var(--surf),0 0 0 2.5px var(--line2)}
.lcm{display:inline-flex;align-items:center;gap:6px}
.lc2{position:relative;display:flex;flex-direction:column}
.lqst.hm6.hmpv{width:100%;height:150px;aspect-ratio:auto;margin:0 0 6px;border-radius:14px;flex:none}
.lclist{display:flex;flex-direction:column}
.lcrow{display:flex;align-items:center;gap:10px;min-height:52px;padding:4px 2px;border:0;border-bottom:1px solid var(--line);background:none;color:var(--ink);text-align:left;cursor:pointer;font:inherit}
.lcrow:focus-visible{outline:2px solid var(--acc);outline-offset:-2px;border-radius:8px}
.lct{flex:1;display:flex;flex-direction:column;gap:1px}.lct b{font-size:13.5px}.lct small{font-size:11px;color:var(--ink2)}
.lcbadge{font-style:normal;font-size:10.5px;color:var(--ink2);min-width:24px}
.lcscrim{position:absolute;inset:0;background:color-mix(in srgb,var(--ink) 32%,transparent);z-index:5}
.dk .lcscrim{background:color-mix(in srgb,var(--bg) 70%,transparent)}
.lcdlg{position:absolute;left:22px;right:22px;top:50%;transform:translateY(-50%);z-index:6;background:var(--surf);border-radius:24px;padding:20px 18px 14px;display:flex;flex-direction:column;gap:8px;box-shadow:0 0 0 1px var(--line)}
.lcdlg b{font-size:15.5px;line-height:1.4;word-break:keep-all}.lcdlg p{margin:0;font-size:12.5px;line-height:1.5;color:var(--ink2);word-break:keep-all}
.lcdbt{display:flex;justify-content:flex-end;align-items:center;gap:6px;margin-top:6px}.lcdbt .tbtn{min-height:40px;display:inline-flex;align-items:center;padding:0 10px}
.tr-hmopen .trA{z-index:1}.tr-hmopen .trB{z-index:2}.tr-hmopen .lqo{z-index:30}.tr-hmopen .trA>:not(.hmsw){opacity:var(--uio,1)}
.trsrow{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px}.trsf{margin:0;flex:none;width:300px}.trsf figcaption{margin:6px 0 0;font-size:11.5px;line-height:1.4}
.hvpv{aspect-ratio:16/9;min-height:0;border-radius:12px;margin:4px 0 8px;position:relative}.hvpvl{position:absolute;left:10px;top:8px;font-size:10.5px;color:var(--onSt,currentColor);opacity:.7;z-index:3}
.arm6 .arh{font-size:12px;color:var(--ink2);margin:0 16px 10px}
.arl{display:flex;flex-direction:column;gap:8px;padding:0 14px;position:relative}
.arr{display:flex;align-items:center;gap:10px;padding:7px 4px 7px 2px;border-radius:12px;background:var(--surf);box-shadow:0 0 0 1px var(--line);min-height:56px}
.arr .arg{color:var(--ink2);display:flex;padding:8px 2px 8px 6px;cursor:grab}
.arr canvas.cvthumb{width:30px;height:45px;border-radius:5px}
.arr .art{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}.arr .art b{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.arr .art small{font-size:11px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.arr .arm{color:var(--ink2);display:flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:50%}
.arr.sel .arm{background:var(--sc);color:var(--ink)}
.arslot{height:56px;border-radius:12px;box-shadow:inset 0 0 0 1.5px var(--line2);background:repeating-linear-gradient(90deg,var(--line2) 0 6px,transparent 6px 12px) top/100% 1.5px no-repeat,repeating-linear-gradient(90deg,var(--line2) 0 6px,transparent 6px 12px) bottom/100% 1.5px no-repeat}
.arr.lift{position:absolute;left:22px;right:6px;top:52px;box-shadow:0 0 0 1.5px var(--ink);transform:rotate(-1.2deg);z-index:2}
.arend{display:flex;align-items:center;gap:8px;margin:10px 14px 0;padding:0 14px;height:44px;border-radius:12px;box-shadow:inset 0 0 0 1px var(--line);color:var(--ink2);font-size:12px;opacity:.75}
.arm6 .top .ib:last-child{width:auto;min-width:0}.ardone{white-space:nowrap;font-size:13px;font-weight:700;padding:6px 12px;border-radius:999px;background:var(--inv);color:var(--onInv)}
.arlive{margin:10px 16px 0;font-size:11.5px;color:var(--ink2)}
.armenu{position:absolute;right:16px;top:206px;width:184px;background:var(--surf);border-radius:12px;box-shadow:0 0 0 1px var(--line2);padding:6px 0;z-index:4;display:flex;flex-direction:column}
.armenu span{display:flex;align-items:center;gap:10px;min-height:44px;padding:0 14px;font-size:13px}.armenu i{display:block;height:1px;background:var(--line);margin:4px 0}
.hvlab{display:block;margin:16px 0 4px}.hvopt{min-height:56px;cursor:pointer}.hvopt .hvt{display:flex;flex-direction:column;gap:2px;flex:1}.hvopt .hvt small{font-size:11px;color:var(--ink2);margin:0;text-align:left}.hvopt .hvt b{font-size:13.5px}
.hvrad{width:18px;height:18px;border-radius:50%;box-shadow:inset 0 0 0 2px var(--ink2);flex:none}.hvopt.on .hvrad{box-shadow:inset 0 0 0 2px var(--ink),inset 0 0 0 5px var(--surf),inset 0 0 0 10px var(--ink)}
.hmstatic .hmplus.on{opacity:1}.hmemp{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}.hmemp b{font-size:20px;color:var(--onSt)}.hmemp>span:not(.fbcta){font-size:12.5px;color:color-mix(in srgb,var(--onSt) 72%,transparent);word-break:keep-all}
.npsnack{position:absolute;left:12px;right:12px;bottom:22px;min-height:48px;border-radius:10px;background:var(--inv);color:var(--onInv);display:flex;align-items:center;gap:8px;padding:4px 6px 4px 14px;font-size:12px;z-index:5}.npsnack span:first-child{flex:1;word-break:keep-all}
.npact{display:inline-flex;align-items:center;gap:4px;min-height:40px;padding:0 10px;border-radius:999px;font-weight:600;color:var(--onInv);cursor:pointer}
.lcpres{display:flex;gap:4px;justify-content:space-between;margin:10px 0 4px}
.lcpre{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;min-height:48px;padding:6px 0 4px;border:0;background:none;color:var(--ink2);font:inherit;font-size:11px;cursor:pointer;position:relative;border-radius:10px}
.lcpre:focus-visible{outline:2px solid var(--acc);outline-offset:-2px}
.lcpre.on{color:var(--ink);font-weight:600}
.lcpre .lcq{width:40px;height:40px;border-radius:50%;box-shadow:0 0 0 1px var(--line2);background:conic-gradient(var(--a) 0 25%,var(--b) 0 50%,var(--c) 0 75%,var(--d) 0)}
.lcpre.on .lcq{box-shadow:0 0 0 2px var(--surf),0 0 0 3.5px var(--ink)}
.lcpre.chg::after{content:"";position:absolute;top:5px;right:calc(50% - 24px);width:8px;height:8px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 2px var(--surf)}
.lcpre.off{opacity:.42;cursor:default}.lcpre small{font-size:9.5px;line-height:1.2;color:var(--ink2);text-align:center}
.lcrow.own .lcbadge{color:var(--ink);font-weight:600}
.lcall,.cpauto{display:inline-flex;align-items:center;gap:4px;font-size:12px;color:var(--ink2);cursor:pointer;margin-top:10px;align-self:flex-start}
.lcpk{display:none;flex-direction:column;gap:6px}
.lc2.open .lclist{display:none}.lc2.open .lcpk{display:flex}
.lcph{display:flex;align-items:center;gap:8px}.lcph b{flex:1;font-size:14px}
.lcclose{width:32px;height:32px;border-radius:50%;border:0;background:none;color:var(--ink);display:grid;place-items:center;cursor:pointer}
.lc2.open .lqst.hm6.hmpv{height:120px}
.cpk{display:flex;flex-direction:column;gap:8px;width:100%;max-width:320px}
.cpchips{display:flex;gap:2px;margin:0 -6px}
.cpchip{width:40px;height:40px;border:0;background:none;padding:0;display:grid;place-items:center;cursor:pointer}
.cpchip::before{content:"";width:30px;height:30px;border-radius:50%;background:var(--sw);box-shadow:inset 0 0 0 1px var(--line2)}
.cpchip.on::before{box-shadow:0 0 0 2px var(--surf),0 0 0 4px var(--ink)}
.cpbar{display:flex;flex-direction:column;gap:4px}
.cpbt{display:flex;font-size:11.5px;font-weight:600;color:var(--ink2)}.cpbt span:first-child{flex:1}.cpbv{font:600 11.5px ui-monospace,monospace;color:var(--ink)}
.cptr{position:relative;height:24px;border-radius:999px;cursor:pointer;touch-action:none;box-shadow:inset 0 0 0 1px var(--line2)}
.cptr:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.cpth{position:absolute;top:0;width:24px;height:24px;margin-left:-12px;border-radius:50%;box-shadow:0 0 0 2.5px var(--surf),0 0 0 3.5px var(--ink);pointer-events:none}
.cpmode{display:inline-flex;align-self:flex-start;padding:2px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--line2)}
.cpmode button{border:0;background:none;font:inherit;font-size:11.5px;color:var(--ink2);padding:0 12px;min-height:32px;border-radius:999px;cursor:pointer}
.cpmode button[aria-pressed="true"]{background:var(--ink);color:var(--surf);font-weight:600}
.cpsq{position:relative;height:132px;border-radius:12px;cursor:crosshair;touch-action:none;display:none;box-shadow:inset 0 0 0 1px var(--line2)}
.cpsq:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.cpsq .cpth{top:auto;margin:0 0 -12px -12px}
.cpk.sq .cpsq{display:block}.cpk.sq .cpbar.bs,.cpk.sq .cpbar.bv{display:none}
.cprow{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.cpsw{width:22px;height:22px;border-radius:6px;box-shadow:0 0 0 1px var(--line2)}
.cpv{font:600 12px ui-monospace,monospace;flex:1}
.cprow .cpauto{margin-top:0}
.cpkdemo{padding:14px;border-radius:16px;box-shadow:0 0 0 1px var(--line);max-width:340px;background:var(--surf)}
/*rx:begin*/
.cptr[data-bar="h"]{background:linear-gradient(to right,hsl(0 90% 55%),hsl(60 90% 55%),hsl(120 90% 50%),hsl(180 90% 50%),hsl(240 90% 60%),hsl(300 90% 55%),hsl(360 90% 55%))}
/*rx:end*/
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
  const rm = () => matchMedia('(prefers-reduced-motion: reduce)').matches || document.body.classList.contains('rm');   // 페이지 「동작 줄이기」 단추도
  const TEX = ['p0', 'p1', 'p2', 'p3', 'p4'], ICN = [0, 0, 1, 1, 1];   // 표지: 0 · 1 = 사진, 2 · 3 = 아이콘만(각인), 4 = 끝 칸(현상 액자 보기 — 그림 없는 빈 아크릴, 가운데 「+」 단추)
  const sg = (x, a, b) => Math.min(1, Math.max(0, (x - a) / (b - a)));
  const bez = (x1, y1, x2, y2) => (t) => { let a = 0, b = 1, u = t; for (let i = 0; i < 18; i++) { u = (a + b) / 2; const x = 3 * (1 - u) * (1 - u) * u * x1 + 3 * (1 - u) * u * u * x2 + u * u * u; if (x < t) a = u; else b = u; } return 3 * (1 - u) * (1 - u) * u * y1 + 3 * (1 - u) * u * u * y2 + u * u * u; };
  const EMPH = bez(.05, .7, .1, 1), STD = bez(.2, 0, 0, 1);
  const cl = (x, a, b) => Math.min(b, Math.max(a, x));
  const phones = [...document.querySelectorAll('.ph.hm:not([data-tr]):not(.hmstatic)')].map((ph) => {
    const S = { ph, pos: +(ph.dataset.start || 0), lit: 1, an: null, face: +(ph.dataset.face || 0), fl: +(ph.dataset.face || 0), fan: null, sw: ph.querySelector('.hmsw'), st: ph.querySelector('.lqst.hm6'), plus: ph.querySelector('.hmplus'),
      texts: [...ph.querySelectorAll('.hmt')], sums: [...ph.querySelectorAll('.hmsum')], dots: [...ph.querySelectorAll('.hmdots i, .hmbars i')],
      num: ph.querySelector('.hmn'), cta: [...ph.querySelectorAll('.hmgo')], js: [...ph.querySelectorAll('.hmj')], toast: ph.querySelector('.hmtoast'), last: -1 };
    S.cv = S.st && S.st.querySelector('canvas:not(.cardcv)'); S.cc = S.st && S.st.querySelector('canvas.cardcv');
    S.lit = S.pos >= N ? 0 : 1;
    return S;
  });
  const paint = (S) => {
    if (S.ph.closest('#hmcardrow')) { const r = document.querySelector('[data-mltr]'); if (r) { const f = S.fl; r.textContent = `진행 ${f.toFixed(2)} · ${f <= 0 ? '모래시계' : f < .3 ? '녹기' : f < .62 ? '퍼짐' : f < 1 ? '굳음' : '카드'}`; } }
    const p = S.pos, i0 = Math.floor(cl(p, 0, N)), f = cl(p - i0, 0, 1);
    [S.texts, S.sums].forEach((L) => L.forEach((el, k) => { const d = k - p, o = cl(1 - Math.abs(d) * 2, 0, 1); /* 건너뛰는 페이드 — 가운데에서 두 이름이 겹치지 않게 */ el.style.opacity = o.toFixed(3); el.style.transform = `translateX(${(d * 4).toFixed(1)}px)`; el.setAttribute('aria-hidden', Math.round(p) === k ? 'false' : 'true'); }));
    const a = HUE[cl(i0, 0, N)], b = HUE[cl(i0 + 1, 0, N)], h = a.map((x, j) => x + (b[j] - x) * f);
    if (S.st) { S.st.dataset.hue = `${h.map((x) => x.toFixed(3)).join(',')},1`; S.st.dataset.lit = S.lit.toFixed(3);
      // 유리 카드: 두 프로젝트 그림 사이를 교차(그림 면에서 넘길 때) · 뒤집기 진행
      const ia = cl(i0, 0, N), ib = cl(i0 + 1, 0, N); S.st.dataset.ta = TEX[ia]; S.st.dataset.tb = TEX[ib]; S.st.dataset.tm = (ib === ia ? 0 : f).toFixed(3);
      S.st.dataset.ka = ICN[ia]; S.st.dataset.kb = ICN[ib]; S.st.dataset.flip = S.fl.toFixed(3);
      if (S.cv) { S.cv.style.opacity = '1'; S.cv.style.display = 'block'; }   /* 무대(실 · 빛줄기 · 먼지)는 늘 그대로 — 모래시계 몸만 카드로 바뀜, 빛 고리는 녹으며 사라짐(liquid.js) */
      if (S.cc) { S.cc.style.opacity = sg(S.fl, .66, .92).toFixed(3); S.cc.style.display = S.fl <= .001 && !S.hold ? 'none' : 'block'; } }
    const pe = cl((1 - S.lit) * 2 - .8, 0, 1), pk = cl(((1 - S.lit) - .5) * 4, 0, 1);   // + 단추: 빛이 반쯤 꺼진 뒤
    if (S.plus) { S.plus.style.opacity = pk.toFixed(3); S.plus.style.transform = `scale(${(.92 + .08 * pk).toFixed(3)})`; S.plus.classList.toggle('on', pk > .9); S.plus.tabIndex = pk > .9 ? 0 : -1; }
    const k = Math.round(cl(p, 0, N));
    S.dots.forEach((d) => d.classList.toggle('on', +d.dataset.k === k));
    S.js.forEach((d, j) => d.classList.toggle('on', j === k));
    if (S.num) S.num.textContent = k < N ? `${k + 1} / ${N}` : '새로';
    S.cta.forEach((c) => { c.style.opacity = (1 - cl(p - (N - 1), 0, 1)).toFixed(3); c.style.pointerEvents = k < N ? '' : 'none'; });
    if (S.sw && k !== S.last) { S.last = k; S.sw.setAttribute('aria-label', k < N ? `${NAMES[k]}, 즐겨찾기 ${N}개 가운데 ${k + 1}번째. 좌우 화살표로 넘기기, Enter로 열기` : '새 프로젝트 칸. Enter로 새 프로젝트'); }
    void pe;
  };
  // 빛은 위치를 조금 늦게 따라감 — 끌 때 40ms, 꺼질 때 700ms · 켜질 때 400ms(시간 상수로 근사)
  let raf = 0, lastT = 0;
  const tick = (t) => {
    const dt = lastT ? Math.min(t - lastT, 64) : 16; lastT = t; let more = false;
    phones.forEach((S) => {
      if (S.an) { const u = cl((t - S.an.t0) / S.an.d, 0, 1); S.pos = S.an.a + (S.an.b - S.an.a) * S.an.e(u); if (u >= 1) { S.an = null; announce(S); } more = true; }
      if (S.fan) { const u = cl((t - S.fan.t0) / S.fan.d, 0, 1); S.fl = S.fan.a + (S.fan.b - S.fan.a) * u; if (u >= 1) S.fan = null; more = true; }   // 곡선은 무대 쪽(모래시계 강조 가속 · 카드 강조 감속)
      const tg = cl(N - S.pos, 0, 1), tau = (S.drag ? 40 : tg < S.lit ? 700 / 3.2 : 400 / 3.2) * slow();
      const nl = rm() ? tg : S.lit + (tg - S.lit) * (1 - Math.exp(-dt / tau));
      if (Math.abs(nl - S.lit) > .001 || S.an || S.drag) more = true; S.lit = Math.abs(tg - nl) < .002 ? tg : nl;
      paint(S);
    });
    raf = more ? requestAnimationFrame(tick) : 0; if (!raf) lastT = 0;
  };
  const kick = () => { if (!raf) raf = requestAnimationFrame(tick); };
  // 뒤집기 — 모래시계 ↔ 유리 카드. 동작 줄이기면 돌지 않고 150ms 교차 페이드(CSS)
  const flip = (S, to) => { if (!S.cc) return; if (to == null) to = S.face ? 0 : 1; if (to === S.face && !S.fan) return; if (to && Math.round(S.pos) >= N) return; S.face = to;
    if (rm()) { S.fan = null; S.fl = to; S.hold = true; S.st?.classList.add('rmf'); clearTimeout(S.ht); S.ht = setTimeout(() => { S.hold = false; S.st?.classList.remove('rmf'); paint(S); }, 180); }
    else S.fan = { a: S.fl, b: to, t0: performance.now(), d: (to ? 1000 : 800) * slow() * Math.max(.3, Math.abs(to - S.fl)) };
    const r = S.ph.querySelector('.hmlive'); if (r) r.textContent = to ? '표지 그림' : '모래시계'; kick(); };
  const nudge = (S) => { if (S.st) S.st.dataset.nudge = String(performance.now()); };   // 누르면 살짝 반응(모래시계: 기울며 출렁 340ms · 현상 액자: 눌림 + 무지개 320ms, liquid.js)
  const go = (S, b, d, e) => { b = cl(b, 0, N); if (rm()) { S.pos = b; S.an = null; announce(S); kick(); return; } S.an = { a: S.pos, b, t0: performance.now(), d: d * slow(), e }; kick(); };
  const announce = (S) => { const k = Math.round(S.pos); const r = S.ph.querySelector('.hmlive'); if (r) r.textContent = k < N ? NAMES[k] : '새 프로젝트'; };
  const toast = (S, m) => { if (!S.toast) return; S.toast.textContent = m; S.toast.classList.add('on'); clearTimeout(S.tt); S.tt = setTimeout(() => S.toast.classList.remove('on'), 1600); };
  const open = (S) => { const k = Math.round(S.pos); toast(S, k < N ? `「${NAMES[k]}」 열기 — 녹아서 화면 가득 → 열림(아래 「열기」 연출)` : '새 프로젝트 — 서재에 넣고 바로 열기'); };
  // 설정 › 화면 효과 › 홈 보기 미리보기(9판 보충 — 사용자 확정): 고르면 「녹아 다시 굳음」(앞 1000 · 뒤 800ms), 동작 줄이기면 바로 바뀜
  document.querySelectorAll('.hvpv').forEach((pv) => { const ph = pv.closest('.ph'), cc = pv.querySelector('canvas.cardcv'); let fl = +pv.dataset.flip || 0, tok = 0;
    const set = (f) => { fl = f; pv.dataset.flip = f.toFixed(3); if (cc) { cc.style.display = f <= .001 ? 'none' : 'block'; cc.style.opacity = sg(f, .66, .92).toFixed(3); } };
    set(fl);
    ph.querySelectorAll('.hvopt').forEach((o, i) => { const pick = () => {
      ph.querySelectorAll('.hvopt').forEach((x, j) => { x.classList.toggle('on', i === j); x.setAttribute('aria-checked', i === j ? 'true' : 'false'); });
      if (rm()) { set(i); return; } const a = fl, d = (i ? 1000 : 800) * slow() * Math.max(.3, Math.abs(i - a)), t0 = performance.now(), my = ++tok;
      const step = (now) => { if (my !== tok) return; const u = cl((now - t0) / d, 0, 1); set(a + (i - a) * u); if (u < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); };
      o.addEventListener('click', pick); o.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } }); }); });
  phones.forEach((S) => {
    const live = document.createElement('span'); live.className = 'hmlive sr'; live.setAttribute('aria-live', 'polite'); live.style.cssText = 'position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)'; S.ph.appendChild(live);
    const sw = S.sw; if (!sw) return;
    sw.addEventListener('pointerdown', (e) => { if (e.target.closest('button,.btn,.hmcta2')) return; S.an = null; S.drag = { x: e.clientX, p: S.pos, t: performance.now(), w: sw.clientWidth, moved: false, vx: 0, lx: e.clientX, lt: performance.now() }; sw.setPointerCapture?.(e.pointerId); sw.classList.add('drag'); kick(); });
    sw.addEventListener('pointermove', (e) => { const d = S.drag; if (!d) return; const dx = e.clientX - d.x; if (Math.abs(dx) > 6) d.moved = true;
      let p = d.p - dx / (d.w * .9); if (p < 0) p = p * .3; if (p > N) p = N + (p - N) * .3; S.pos = p;
      const now = performance.now(); if (now - d.lt > 8) { d.vx = (e.clientX - d.lx) / (now - d.lt); d.lx = e.clientX; d.lt = now; } kick(); });
    const up = (e) => { const d = S.drag; if (!d) return; S.drag = null; sw.classList.remove('drag');
      if (!d.moved) { S.pos = d.p; if (e.target.closest('.lqst, .wfarea') && !e.target.closest('button')) { if (Math.round(S.pos) < N) nudge(S); else toast(S, '새 프로젝트 — 이름 · 표지 고르기'); } kick(); return; }   // 누르기 = 살짝 반응만(뒤집기 없음 — 보기는 설정에서), 열기는 「열기」 단추
      const v = -d.vx / (d.w * .9) * 1000;   // 쪽 / 초
      let tgt = Math.round(S.pos + cl(v * .18, -.6, .6)); tgt = cl(tgt, Math.round(d.p) - 1, Math.round(d.p) + 1);
      go(S, tgt, 320, EMPH); };
    sw.addEventListener('pointerup', up); sw.addEventListener('pointercancel', up);
    sw.addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') { e.preventDefault(); go(S, Math.round(S.pos) + 1, 420, STD); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(S, Math.round(S.pos) - 1, 420, STD); }
      if (e.key === 'Enter' && e.target === sw) { e.preventDefault(); open(S); }
      if (e.key === ' ' && e.target === sw) { e.preventDefault(); nudge(S); } });
    paint(S);
  });
  document.addEventListener('click', (e) => {
    const all = e.target.closest('[data-hmall]'); if (all) { const v = all.dataset.hmall; phones.forEach((S) => { go(S, v === 'end' ? N : 0, 420, STD); }); return; }
    const mb = e.target.closest('[data-mlt]'); if (mb) { const row = document.getElementById('hmcardrow'), a = mb.dataset.mlt;   /* 녹아 다시 굳음 — 앞으로 · 거꾸로 · 한 단계씩 */
      phones.filter((S) => S.cc && row && row.contains(S.ph)).forEach((S) => {
        if (a === 'fwd') { S.fan = null; S.fl = 0; S.face = 0; flip(S, 1); } else if (a === 'rev') { S.fan = null; S.fl = 1; S.face = 1; flip(S, 0); }
        else { S.fan = null; S.fl = cl(Math.round((S.fl + (a === '+' ? .05 : -.05)) * 20) / 20, 0, 1); S.face = S.fl > .5 ? 1 : 0; paint(S); } });
      kick(); return; }
    const nb = e.target.closest('[data-hmnudge]'); if (nb) { phones.forEach((S) => Math.round(S.pos) < N && nudge(S)); return; }
    const tl = e.target.closest('[data-hmtilt]'); if (tl) { document.querySelectorAll('.lqst.hm6').forEach((x) => { x.dataset.tx = (+tl.dataset.hmtilt * .38).toFixed(2); x.dataset.ty = (Math.abs(+tl.dataset.hmtilt) * -.12).toFixed(2); }); return; }
    const sm = e.target.closest('[data-hmsum]'); if (sm) { const on = sm.getAttribute('aria-pressed') !== 'true'; sm.setAttribute('aria-pressed', on ? 'true' : 'false'); document.querySelectorAll('.wfsum').forEach((x) => { x.dataset.sumfx = on ? 'gls' : 'dim'; }); return; }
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
    const L = typeof LQ2 !== 'undefined' ? LQ2 : window.LQ2; const vis = (v) => v.el.getBoundingClientRect().width > 2, cls = (v, c) => v.onEl?.classList?.contains(c);
    const lq = (c, no) => L.views.find((v) => v.kind === 'lq3' && cls(v, c) && !(no || []).some((n) => cls(v, n)) && !v.el.closest('details:not([open])'));
    const cd = (c, no) => L.views.find((v) => v.kind === 'card' && cls(v, c) && !(no || []).some((n) => cls(v, n)) && !v.el.closest('details:not([open])'));
    const pick = { '커버 전체 화면': [lq('fb', ['wfs', 'wfb'])], '펼친 화면 옆 요약': [lq('wfs')], '유리 카드(커버)': [cd('fb', ['wfs', 'wfb'])], '유리 카드(펼침)': [cd('wfs')], '카드 면(커버 · 무대 + 카드)': [lq('fb', ['wfs', 'wfb']), cd('fb', ['wfs', 'wfb'])], '녹는 중(커버 · 퍼짐 0.45)': [lq('fb', ['wfs', 'wfb']), cd('fb', ['wfs', 'wfb'])] };
    const FL = { '카드 면(커버 · 무대 + 카드)': '1', '녹는 중(커버 · 퍼짐 0.45)': '.45' };
    const out = []; for (const k in pick) { const vs = pick[k].filter(Boolean); if (!vs.length) continue; const keep = vs.map((v) => v.el.style.display), kf = vs.map((v) => v.onEl.dataset.flip); vs.forEach((v) => { v.el.style.display = 'block'; if (FL[k]) v.onEl.dataset.flip = FL[k]; });
      const now = performance.now(); vs.forEach((v) => L.render(v, now)); GLX.sync(); const ts = [];
      for (let i = 0; i < 21; i++) { const t0 = performance.now(); vs.forEach((v) => L.render(v, now + i * 16)); GLX.sync(); ts.push(performance.now() - t0); } ts.sort((x, y) => x - y);
      vs.forEach((v, i) => { v.el.style.display = keep[i]; if (FL[k]) { if (kf[i] == null) delete v.onEl.dataset.flip; else v.onEl.dataset.flip = kf[i]; } });
      out.push(`${k} ${ts[10].toFixed(1)}ms · ${(vs.reduce((a, v) => a + v.el.width * v.el.height, 0) / 1e4).toFixed(0)}만 px`); }
    const el = document.querySelector('[data-fbcost]'); if (el) el.textContent = out.join(' / '); window.__fbcost = out;
  });  /*rx:begin*/
  // 색 고르기(시안 19 공용 부품) — 칩 줄 + 색상 · 채도 · 밝기 막대 + 헥스 + 자동으로 되돌리기. onChange(hex, isAuto)
  const hsv2hex = (h, s, v) => { const g = (n) => { const q = (n + h / 60) % 6; return v - v * s * Math.max(0, Math.min(q, 4 - q, 1)); }; return '#' + [g(5), g(3), g(1)].map((x) => Math.round(x * 255).toString(16).padStart(2, '0')).join('').toUpperCase(); };
  const hex2hsv = (x) => { const [r, g, b] = [1, 3, 5].map((i) => parseInt(x.slice(i, i + 2), 16) / 255), mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
    let h = 0; if (d) h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; return [(h * 60 + 360) % 360, mx ? d / mx : 0, mx]; };
  const picker = (k) => {
    let [h, sa, va] = hex2hsv(k.dataset.val), auto = k.dataset.auto, cb = null;
    const tr = (n) => k.querySelector(`[data-bar="${n}"]`), sw = k.querySelector('.cpsw'), tv = k.querySelector('.cpv');
    const draw = (fire, isAuto) => { const c = hsv2hex(h, sa, va); k.dataset.val = c; sw.style.background = c; tv.textContent = c;
      tr('s').style.background = `linear-gradient(to right,${hsv2hex(h, 0, va)},${hsv2hex(h, 1, va)})`; tr('v').style.background = `linear-gradient(to right,#000000,${hsv2hex(h, sa, 1)})`;
      [['h', h / 360, hsv2hex(h, 1, 1), `${Math.round(h)}°`], ['s', sa, c, `${Math.round(sa * 100)}%`], ['v', va, c, `${Math.round(va * 100)}%`]].forEach(([n, p, col, t]) => {
        const th = tr(n).querySelector('.cpth'); th.style.left = `calc(12px + ${(p * 100).toFixed(2)}% - ${(p * 24).toFixed(2)}px)`; th.style.background = col;
        tr(n).setAttribute('aria-valuetext', t); k.querySelector(`[data-v="${n}"]`).textContent = t; });
      k.querySelectorAll('.cpchip').forEach((x) => x.classList.toggle('on', x.dataset.hex === c));
      if (sq) { sq.style.background = `linear-gradient(to top,#000000,rgba(0,0,0,0)),linear-gradient(to right,#FFFFFF,${hsv2hex(h, 1, 1)})`; const t = sq.querySelector('.cpth'); t.style.left = `${(sa * 100).toFixed(2)}%`; t.style.bottom = `${(va * 100).toFixed(2)}%`; t.style.background = c; sq.setAttribute('aria-valuetext', `채도 ${Math.round(sa * 100)}% · 밝기 ${Math.round(va * 100)}%`); }
      if (fire && cb) cb(c, !!isAuto); };
    const sq = k.querySelector('.cpsq');   // 「네모 판」 모드: 가로 = 채도, 세로 = 밝기(아래 한도 35%) + 색상 막대
    if (sq) { const atq = (e) => { const r = sq.getBoundingClientRect(); sa = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)); va = Math.max(.35, Math.min(1, 1 - (e.clientY - r.top) / r.height)); draw(true); };
      sq.addEventListener('pointerdown', (e) => { try { sq.setPointerCapture(e.pointerId); } catch (_) {} atq(e); const mv = (ev) => atq(ev); sq.addEventListener('pointermove', mv); sq.addEventListener('pointerup', () => sq.removeEventListener('pointermove', mv), { once: true }); });
      sq.addEventListener('keydown', (e) => { const dx = { ArrowRight: 1, ArrowLeft: -1 }[e.key] || 0, dy = { ArrowUp: 1, ArrowDown: -1 }[e.key] || 0; if (!dx && !dy) return; e.preventDefault(); sa = Math.min(1, Math.max(0, sa + dx * .04)); va = Math.min(1, Math.max(.35, va + dy * .04)); draw(true); });
      k.querySelectorAll('[data-pm]').forEach((b) => b.addEventListener('click', () => { const m = b.dataset.pm; k.classList.toggle('sq', m === 'sq'); k.querySelectorAll('[data-pm]').forEach((x) => x.setAttribute('aria-pressed', x === b ? 'true' : 'false')); })); }
    const at = (n, e) => { const r = tr(n).getBoundingClientRect(), p = Math.min(1, Math.max(0, (e.clientX - r.left - 12) / (r.width - 24)));
      if (n === 'h') h = p * 359.9; else if (n === 's') sa = p; else va = Math.max(.35, p); draw(true); };   // 밝기 아래 한도 35%(먹 무대 위 빛)
    ['h', 's', 'v'].forEach((n) => { const el = tr(n);
      el.addEventListener('pointerdown', (e) => { try { el.setPointerCapture(e.pointerId); } catch (_) {} at(n, e); const mv = (ev) => at(n, ev); el.addEventListener('pointermove', mv); el.addEventListener('pointerup', () => el.removeEventListener('pointermove', mv), { once: true }); });
      el.addEventListener('keydown', (e) => { const d = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key]; if (!d) return; e.preventDefault();
        if (n === 'h') h = (h + d * 5 + 360) % 360; else if (n === 's') sa = Math.min(1, Math.max(0, sa + d * .04)); else va = Math.min(1, Math.max(.35, va + d * .04)); draw(true); }); });
    k.querySelectorAll('.cpchip').forEach((x) => x.addEventListener('click', () => { [h, sa, va] = hex2hsv(x.dataset.hex); draw(true); }));
    k.querySelector('.cpauto').addEventListener('click', () => { [h, sa, va] = hex2hsv(auto); draw(true, true); });
    draw(false);
    return { set: (val, au) => { auto = au; k.dataset.auto = au; [h, sa, va] = hex2hsv(val); draw(false); }, on: (f) => { cb = f; } };
  };
  document.querySelectorAll('.cpk').forEach((k) => { k.__pk = picker(k); });
  // 모래시계 색 시트 — 줄을 누르면 그 칸의 색 고르기, 고르면 위 미리보기가 바로 바뀜(data-cm/cg/cl/cx), 고치는 칸은 숨 쉬듯 강조(data-foc)
  document.querySelectorAll('.lc2').forEach((sh) => {
    const pv = sh.querySelector('.hmpv'), pk = sh.querySelector('.cpk').__pk, nm = sh.querySelector('.lcpn');
    const row = (k) => sh.querySelector(`.lcrow[data-ch="${k}"]`);
    const pres = [...sh.querySelectorAll('.lcpre')];
    const mark = () => { const ch = ['m', 'g', 'l', 'x'].some((k) => pv.dataset['c' + k]); pres.forEach((b) => b.classList.toggle('chg', ch && b.classList.contains('on'))); };   // 직접 바꾼 칸이 있으면 고른 견본에 「바뀜」 점
    const setCh = (k, hex, isAuto) => { const r = row(k), c = r.querySelector('.lcsw'); if (isAuto) { delete pv.dataset['c' + k]; c.style.setProperty('--sw', c.dataset.auto); }
      else { pv.dataset['c' + k] = hex; c.style.setProperty('--sw', hex); } r.classList.toggle('own', !isAuto); r.querySelector('.lcbadge').textContent = isAuto ? '' : '직접'; mark(); };
    pres.forEach((b) => b.addEventListener('click', () => { if (b.classList.contains('off')) return; const cs = b.dataset.c.split(',').map((x) => '#' + x);   // 프리셋 고르기 → 네 칸이 그 조합으로
      pres.forEach((x) => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); pv.dataset.cmode = b.dataset.pre;
      ['m', 'g', 'l', 'x'].forEach((k, i) => { row(k).querySelector('.lcsw').dataset.auto = cs[i]; setCh(k, null, true); }); }));
    const openCh = (k) => { const r = row(k); sh.dataset.open = k; sh.classList.add('open'); nm.textContent = r.querySelector('b').textContent; pv.dataset.foc = k;
      pk.set(pv.dataset['c' + k] || r.querySelector('.lcsw').dataset.auto, r.querySelector('.lcsw').dataset.auto); };
    const close = () => { sh.classList.remove('open'); delete pv.dataset.foc; const r = row(sh.dataset.open); r && r.focus(); };
    pk.on((hex, isAuto) => setCh(sh.dataset.open, hex, isAuto));
    sh.querySelectorAll('.lcrow').forEach((r) => r.addEventListener('click', () => openCh(r.dataset.ch)));
    sh.querySelector('.lcclose').addEventListener('click', close); sh.querySelector('.lcdone').addEventListener('click', close);
    sh.querySelector('.lcall').addEventListener('click', () => ['m', 'g', 'l', 'x'].forEach((k) => setCh(k, null, true)));
    if (sh.classList.contains('open')) openCh(sh.dataset.open);
  });
  /*rx:end*/
})();
"""


def js():
    return JS.replace("__NAMES__", ", ".join(f"'{n}'" for n, *_ in HP))
