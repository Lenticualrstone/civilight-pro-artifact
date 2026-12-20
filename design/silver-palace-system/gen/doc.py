"""0–7절 — 표지 · 조사 요약 · 원칙 · 세기 다이얼 · 색 · 글꼴 · 장식 · 부품."""
from base import (REG, ORDER, KEYS, ROLE_KO, phone, ic, star4, medal, rule, pips, astrolabe, vine, gear, cylinder,
                  hourglass, jar, quill, links, use, rose_window)

GH = "https://github.com/Lenticualrstone/civilight-pro-artifact/blob/claude/silverpace-interface-design-89aa55/"


def _lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


CSS = """
.dc-cover{padding:90px 0 40px;display:grid;grid-template-columns:1.2fr 1fr;gap:40px;align-items:center}
.dc-cover h1{font-family:var(--fd);font-weight:400;font-size:64px;line-height:1.08;letter-spacing:-.01em}
.dc-cover .k{font-family:var(--fl);letter-spacing:.24em;font-size:13px;color:var(--mk);text-transform:uppercase}
.dc-cover p{color:var(--ink2);max-width:620px;margin-top:14px}
.dc-cover .art{position:relative;height:420px;display:grid;place-items:center;color:var(--ink)}
.dc-cover .art>*{position:absolute}
.dc-stat{display:flex;gap:28px;margin-top:26px;flex-wrap:wrap}
.dc-stat div{display:flex;flex-direction:column}
.dc-stat b{font-family:var(--fl);font-size:34px;font-weight:400;line-height:1}
.dc-stat span{font-size:12px;color:var(--ink2)}
.dc-reg{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:18px;margin:16px 0}
.dc-rc{border:1px solid var(--hl);border-radius:12px;overflow:hidden;display:grid;grid-template-columns:150px 1fr}
.dc-rc .sw{position:relative;overflow:hidden;color-scheme:dark;background:var(--bg);color:var(--ink);display:grid;place-items:center}
.dc-rc .tx{padding:14px 16px;font-size:13px}
.dc-rc .tx h5{font-family:var(--fd);font-weight:400;font-size:19px;margin-bottom:4px}
.dc-rc .tx p{color:var(--ink2)}
.dc-rc .tx .m{margin-top:6px;font-size:12px}
.dc-pal{display:grid;grid-template-columns:repeat(auto-fill,minmax(520px,1fr));gap:22px;margin:14px 0}
.dc-pc{border:1px solid var(--hl);border-radius:12px;padding:14px 16px}
.dc-pc h5{font-family:var(--fd);font-weight:400;font-size:19px;display:flex;gap:10px;align-items:baseline}
.dc-pc h5 small{font-family:var(--fs);font-size:11.5px;color:var(--ink2)}
.dc-sw{display:grid;grid-template-columns:repeat(10,1fr);gap:3px;margin-top:8px}
.dc-sw i{height:34px;border-radius:4px;position:relative;box-shadow:inset 0 0 0 1px rgba(127,127,127,.25)}
.dc-sw i span{position:absolute;left:0;right:0;bottom:-15px;font-size:9px;text-align:center;color:var(--ink2);font-style:normal;white-space:nowrap;overflow:hidden}
.dc-swrow{display:flex;gap:10px;align-items:center;margin:4px 0 18px}
.dc-swrow>b{width:32px;font-size:11px;color:var(--ink2);font-weight:500}
.dc-swrow>.dc-sw{flex:1;margin:0}
.dc-cr{font-size:11.5px;color:var(--ink2);margin-top:4px}
.dc-cr b{font-family:var(--fl);font-weight:500;color:var(--ink)}
.dc-cr .bad{color:var(--cr)}
.dc-spec{font-family:var(--fd);line-height:1.15}
.dc-fontgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:16px;margin:16px 0}
.dc-fc{border:1px solid var(--hl);border-radius:12px;padding:16px}
.dc-fc .nm{font-size:12px;color:var(--ink2);display:flex;justify-content:space-between}
.dc-fc .s{font-size:34px;margin:6px 0;line-height:1.2}
.dc-fc .l{font-size:22px;margin-bottom:6px}
.dc-scale div{display:flex;align-items:baseline;gap:18px;border-bottom:1px solid var(--hl);padding:8px 0}
.dc-scale span{width:150px;font-size:12px;color:var(--ink2);flex:none}
.dc-orn{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px;margin:16px 0}
.dc-oc{border:1px solid var(--hl);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.dc-oc .v{height:150px;display:grid;place-items:center;color:var(--ink);background:var(--sf);position:relative;overflow:hidden}
.dc-oc .t{padding:10px 12px;font-size:12px}
.dc-oc .t b{display:block;font-size:13px;margin-bottom:2px}
.dc-oc .t span{color:var(--ink2)}
.dc-oc .lvb{float:right;font-family:var(--fl);font-size:11px;color:var(--mk)}
.dc-comp{display:grid;grid-template-columns:repeat(auto-fill,minmax(440px,1fr));gap:18px;margin:16px 0}
.dc-cb{border-radius:14px;padding:18px;background:var(--bg);color:var(--ink);box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent);font-size:12.5px}
.dc-cb.dk{color-scheme:dark}.dc-cb.lt{color-scheme:light}
.dc-cb h6{font-size:11px;font-weight:500;color:var(--ink2);margin:14px 0 8px;letter-spacing:.04em}
.dc-cb h6:first-child{margin-top:0}
.dc-cb .rw{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.dc-dial{display:flex;flex-wrap:wrap;gap:26px 20px;padding:12px 2px 6px}
.dc-lv{font-family:var(--fl);color:var(--mk);font-size:14px;letter-spacing:.1em}
.dc-lesson td:first-child{white-space:nowrap}
.dc-glyph{display:flex;gap:16px;flex-wrap:wrap;align-items:baseline;font-size:30px;margin:10px 0}
.dc-glyph span{display:inline-flex;flex-direction:column;align-items:center}
.dc-glyph small{font-family:var(--fs);font-size:10.5px;color:var(--ink2)}
"""


# ───────── 0 표지 ─────────
def cover():
    art = (f'<span style="opacity:.16">{use("sy-guil2", 400, 400)}</span>'
           f'<span style="color:var(--mk);opacity:.85">{astrolabe(300, hand=False)}</span>'
           f'<span>{hourglass(84, 132)}</span>')
    return f"""<section class="sec" id="top"><div class="dc-cover"><div>
<div class="k">Civilight Pro · interface overhaul · draft</div>
<h1>은빛 궁전 —<br>모티브 디자인 시스템</h1>
<p>《실버 팰리스》 출시판의 단서판 · 메인 메뉴 · 기억 금고 · 관찰 모드 · 동화책 오프닝에서 반복되는 시각 문법을 골라, 지금 앱의 「조용한 잉크」 위에 <b>여섯 무대</b>로 다시 짰다. 이 페이지는 <b>시안</b>이다 — 아무것도 앱에 반영하지 않았고, 확인을 받은 것만 다음 단계로 간다.</p>
<div class="dc-stat"><div><b>13</b><span>조사 문서</span></div><div><b>8</b><span>2판 정밀 구역</span></div><div><b>6</b><span>무대 팔레트</span></div><div><b>21</b><span>모션 데모</span></div><div><b id="dc-n">—</b><span>화면 시안</span></div></div>
<div class="note" style="margin-top:22px;border-left-color:var(--ac)"><b>2판에서 달라진 것</b> · 1판은 「겉보기만 가져오고 평평하며, 지금 앱보다 효과가 죽어 있었다」. 2판은 <b>지금 앱의 실제 효과(3D 유리 모래시계 · 액체 은 전환 · 밀랍 봉인 · 아크릴 액자)를 바닥</b>으로 그대로 띄우고, 화면을 <b>무대의 여섯 층</b>(바탕 판 · 무대 장식 · 빛 · 종이 · 금속 · 조작)으로 다시 쌓았다. 바로 아래 「2판 정밀 시안」이 이번 판이고, 그 아래 1판 화면들은 같은 깊이 바탕(결 · 빛 · 그림자)만 입힌 기록이다. 정밀 시안의 휴대폰은 끌어 놓기 · 눌러 재생 · 「층 펼쳐 보기」가 된다.</div>
<div class="note" style="margin-top:22px"><b>읽는 법</b> · 위 막대 「장식」으로 같은 시안의 장식 세기를 바꿔 본다(조용히 = 머리카락 선만, 기본 = 장식 한 겹, 풍부 = 재질 · 큰 연출까지). 「시안 화면」으로 모든 휴대폰을 밝게/어둡게. 「제목체」로 실버니아 대신 공개 글꼴을 비교. 붉은 꼬리표 = 규칙 예외, 남색 꼬리표 = 흐름 변경.</div>
<div class="note warn"><b>글꼴 주의</b> · 실버니아 제목체는 팬 사이트가 만든 「개인 · 비영리 팬 작품 전용, 재배포 금지」 글꼴이다. 이 시안 아티팩트에만 별도 파일로 들어 있고 저장소에는 넣지 않았다. <b>이 아티팩트를 다른 사람과 공유하면 글꼴을 재배포하는 셈</b>이고, 허락 없이 앱에 넣을 수 없다. 연락처를 찾지 못했다. 앱에는 송명 · 함렛 · 본명조(OFL) 중에서 고르는 것을 전제로 한다.</div>
</div><div class="art">{art}</div></div>
<script>document.addEventListener('DOMContentLoaded',()=>{{const n=document.querySelectorAll('.grid .pf').length;document.getElementById('dc-n').textContent=n}})</script>
</section>"""


# ───────── 1 조사 요약 ─────────
REG_ART = {
    "ink": lambda: f'<span style="opacity:.9">{hourglass(46, 72)}</span>',
    "board": lambda: f'<span style="opacity:.25">{use("sy-rose", 190, 190)}</span>{links(150, 150, [(30, 40, 100, 70), (100, 70, 70, 120)])}<span class="card torn" style="position:absolute;left:62px;top:52px;font-size:10px;padding:5px 8px">단서</span>{"<span style=position:absolute;right:30px;top:28px>" + star4(12) + "</span>"}',
    "brass": lambda: f'<span style="color:var(--mk)">{astrolabe(140, hand=True)}</span>',
    "vault": lambda: '<span style="position:absolute;inset:0;background:radial-gradient(60% 50% at 50% 30%,color-mix(in srgb,var(--ink) 22%,transparent),transparent 70%)"></span><span class="card" style="position:relative;transform:rotate(-4deg);font-size:10px">7/57 ◆ 기억</span>',
    "lilac": lambda: '<svg width="140" height="120" fill="none" stroke="var(--ln)" stroke-width=".8"><path d="M10 110V50l30-20 30 20v60M70 110V40l25-18 25 18v70M30 110V70h20v40M90 110V60h12v50"/><circle cx="96" cy="48" r="4" fill="var(--ac)" stroke="none"/></svg>',
    "book": lambda: f'<span style="width:84px;height:110px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--mk),inset 0 0 0 5px var(--sf),inset 0 0 0 6px var(--mk);display:grid;place-items:center;color:var(--mk)">{quill(30)}</span>',
}
REG_USE = {
    "ink": "지금 앱 그대로. 모든 무대의 바탕 규칙.",
    "board": "노드 · 개요 · 위키 목록 — 「모아서 잇는」 화면.",
    "brass": "홈 · 사이드 패널 · 개요 — 「고르는」 화면. 다크는 넓은 남색(규칙 예외).",
    "vault": "서재 · 보관 · 빈 화면 — 「꺼내는」 화면.",
    "lilac": "찾기 · 장면 집중 — 「주시하는」 순간.",
    "book": "시작 장면 · 표지 · 위키 머리 — 「펼치는」 순간. 다크는 넓은 남색(규칙 예외).",
}


def research():
    cards = ""
    for rid in ORDER:
        r = REG[rid]
        cards += (f'<div class="dc-rc r-{rid}"><div class="sw">{REG_ART[rid]()}</div><div class="tx"><h5>{r["name"]}</h5>'
                  f'<p>{r["src"]}</p><p class="m"><b>쓰는 곳</b> · {REG_USE[rid]}</p></div></div>')
    files = [("sp-visual-survey.md", "출시판 영상 · 사진을 직접 본 기록, 다섯 무대 · 공통 문법"),
             ("sp-launch-ui-screens.md", "출시판 화면별 정리(관찰 · 단서판 · 메뉴 · 뽑기 · 설정 …) + 옮길 원리"),
             ("sp-player-reception.md", "플레이어 반응 — 예쁘지만 느리고 복잡"),
             ("sp-typography.md", "실버니아 라이선스 · 대체 글꼴 · 짝"),
             ("sp-motion-vfx.md", "모션 토큰 · 효과 E1–E19 · 120Hz 예산 · 동작 줄이기"),
             ("sp-ls-and-mind-palace.md", "LS(실버리움) · 리액터 · 흐름 · 사고 공간 — 대응은 후보"),
             ("victorian-nouveau-steampunk-ornament.md", "선 굵기 · 아홉 조각 틀 · 덩굴 · 메달 · 기요셰 · 톱니비"),
             ("mind-palace-evidence-board-ui.md", "앨런 웨이크 2 · 섀도우 오브 다웃 · 골든 아이돌 · 장소법 원전"),
             ("bioshock-and-victorian-game-ui.md", "바이오쇼크 인피니트 · 프로스트펑크 · 선리스 스카이 · P의 거짓"),
             ("kindred-aesthetic-ui-survey.md", "메타포 · 클레르 옵스퀴르 · 명일방주 · Project Moon"),
             ("reverse1999-ui.md", "리버스:1999 — 저채도 80%, 접힌 종이 대화 상자"),
             ("sp-depth-material-light.md", "2판 — 깊이 · 재질 · 빛(겹 그림자 · 빛 웅덩이 · 먼지 · 시차 · Compose 대응)"),
             ("sp-gap-fill-browser.md", "브라우저로 메운 빈 곳 — 한국어판 화면 용어 · 서체, 타이틀 · 확인 창 · 신문 빈 상태, 리버스 · 클레르 · P의 거짓")]
    fl = "".join(f'<tr><td><a href="{GH}research/{f}">{f}</a></td><td>{d}</td></tr>' for f, d in files)
    lessons = [
        ("메뉴마다 로딩 · 깊은 메뉴", "패널 · 시트는 즉시 열림. 새 화면보다 겹(오버레이) — 명일방주"),
        ("의미 없는 빨간 점", "알림 점은 진짜 할 일이 있을 때만. 장식 점 금지"),
        ("작은 자막 · 낮은 대비", "본문 아래는 늘 평평한 면, 4.5:1. 제목체는 작은 글자에 쓰지 않음"),
        ("단서판 끌기가 헷갈림 · 빠른 끌기 안 먹힘", "탭으로도 놓기 + 넉넉한 놓을 자리 + 벌 없는 되돌리기"),
        ("큰 연출이 길고 반복", "큰 연출은 한 번, 누르면 건너뜀, 동작 줄이기면 없음"),
        ("요란한 메뉴 모션이 화면을 가림(페르소나 5)", "누를 때 한 번 · 한 화면 큰 움직임 하나"),
        ("양피지 · 톱니 그대로 = 흔함(메타포가 버린 초안)", "흔한 시대 소품 대신 이 작품의 문법(괘선 · 별 · 메달 · 점선)"),
        ("반입체 버튼 · 큰 장식 틀이 싸 보임(선리스 옛 UI)", "조작 요소는 평평한 먹 · 선. 시대 느낌은 제목 · 괘선 한 겹"),
    ]
    ls = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in lessons)
    return f"""<section class="sec" id="research"><h2><span class="no">01</span>조사 요약</h2>
<p class="lede">출시판 트레일러 · 실황 영상의 장면을 직접 멈춰 보고(V1–V7), 공략 사이트 캡처 · 인터뷰 · 플레이어 평 · 같은 계열 게임 사례를 열 갈래로 모았다. 게임 이미지는 저장소에 넣지 않았다 — 주소와 설명만 남겼다.</p>
<h3>여섯 무대</h3><p class="d">게임 화면은 다섯 분위기로 반복된다. 여기에 지금 앱의 「조용한 잉크」를 더해 여섯 무대로 정리했다. 그림은 이 페이지가 다시 그린 약화(略畫)다.</p>
<div class="dc-reg">{cards}</div>
<h3>공통 문법 — 게임에서 반복되는 부품</h3>
<ul class="d"><li>상자 없는 자막 「이름 | 역할: 대사」, 이름만 금</li><li>끝이 깎인 알약 단추, 원 「+」 칸, 어두운 「?」 칸</li><li>마름모 점 · 큰 세리프 분수(7/57)</li><li>두 머리카락 선 사이 작은 마름모의 토스트 · 금 괘선 + 네 갈래 별의 팝업 제목</li><li>박공 머리 카드 · 메달 노드 · 왼쪽 원형 아이콘 줄 · 오른쪽 어두운 반투명 선택지</li><li>새 것 = 남보라 네 갈래 별, 잇기 = 양 끝 작은 원 달린 점선, 흐름도 = 세로 줄기 + 점 마디</li></ul>
<div class="note"><b>한국어판에서 직접 본 것</b> · 대사 · 설정 · 퀘스트 · 경고 창이 거의 모두 <b>가는 명조</b>, 짧은 라벨만 고딕. 화면 표기는 「LS 조종」 「리액터 결정」 「리액터 조정」 「관찰」. 「LS 스트림」 「기억의 궁전」 「LS 리액터」 「LS 생명체」는 화면에서 보지 못했다(「사고 공간」 「단서판」은 커뮤니티 글에서만). 타이틀의 「Connecting」 띠 = 위아래 가는 선 사이 작은 마름모, 빈 상태 = 가는 선 아이콘 + 명조 한 줄 + 「+」 칸.</div>
<div class="note"><b>뺀 것</b> · 개발자가 그을음 · 거대 톱니 · 스모그를 일부러 뺐다(인터뷰). 그래서 톱니는 주 모티브가 아니다. 액체 은(실버리움) · 리액터 · LS 흐름은 <b>순간 · 전환</b>에만, 「기억의 궁전」 · LS 흐름 · LS 생명체(실버릴리아) 대응은 <b>후보</b>(확인 못 함).</div>
<h3>플레이어 반응 → 규칙</h3>
<table class="t dc-lesson"><tr><th>게임 · 같은 계열에서 나온 비판</th><th>이 시스템의 규칙</th></tr>{ls}</table>
<h3>조사 문서</h3><table class="t"><tr><th>파일</th><th>내용</th></tr>{fl}</table>
</section>"""


# ───────── 2 원칙 ─────────
def principles():
    P = [
        ("흑백이 주색, 무대는 한 겹", "넓은 면은 먹 또는 종이. 무대는 바탕의 결(장미창 · 문자판 · 스포트라이트)과 강조 표식으로만 바뀐다."),
        ("장식은 틀과 제목에만", "본문 · 입력란 · 목록 행은 장식 0. 괘선 · 별 · 메달은 머리 · 구분 · 고른 것 표시에."),
        ("모양으로 말한다", "종류는 색 대신 외곽(사진 카드 · 찢긴 종이 · 박공 · 메달)으로 — 장소법 「서로 다르게」."),
        ("새 것 = 별, 이음 = 점선, 고른 것 = 꺾쇠", "강조색은 뜻이 정해진 작은 표식에만: 남보라 별 · 끝 원 점선 · 네 모서리 금 꺾쇠 · 보라 점. 별은 <b>방금 만든 문서 · 막 받은 메모</b>에만(앱을 다시 열면 사라짐) — 「안 본 것」 기록은 새 기능이라 쓰지 않는다."),
        ("재질은 순간에만", "액체 은 · 금 · 유리 · 밀랍은 전환 · 저장 · 열기 같은 순간에 한 번. 토글 · 스위치 · 단추 테에는 없음."),
        ("제목체는 크게만", "실버니아(또는 대체 명조)는 20px 넘는 제목 · 표지 · 큰 숫자에만. 작은 글자 · 단추는 본문 고딕."),
        ("과업은 그대로", "은유는 겉옷 — 화면 구조 · 누르는 횟수 · 주 단추 하나는 지금 앱과 같다. 바꾸는 시안은 「흐름 변경」 꼬리표."),
        ("누를 때 한 번", "늘 도는 움직임 없음. 한 화면 큰 움직임 하나. 동작 줄이기면 끝 상태."),
        ("세기는 사용자가", "조용히 · 기본 · 풍부 — 같은 화면을 세 단계로 낼 수 있게 장식을 층(o2 · o3)으로 나눈다."),
        ("판정 없음", "게임의 정답 · 오답 · 게이지 · 평판은 가져오지 않는다. 안 되는 동작은 빨강 없이 제자리로 미끄러짐."),
    ]
    items = "".join(f'<div class="tile"><h5><span class="dc-lv">{i:02d}</span>{t}</h5><p>{d}</p></div>' for i, (t, d) in enumerate(P, 1))
    return f"""<section class="sec" id="principles"><h2><span class="no">02</span>원칙</h2>
<p class="lede">시안 A 「조용한 잉크」의 「하지 말 것」을 그대로 두고, 게임에서 가져오는 것의 자리를 정한다.</p>
<div class="cols">{items}</div></section>"""


# ───────── 3 세기 다이얼 ─────────
def lv_screen(lv):
    reg = "ink" if lv < 3 else ("board" if lv == 3 else "brass")
    dark = lv >= 3
    fd = " fd" if lv >= 1 else ""
    rows = [("people", "인물", "12", "리안 · 에드먼드 · 마거릿"), ("flagc", "세력", "4", "왕립 감찰원"),
            ("place", "장소", "9", "동쪽 회랑 · 연회장"), ("term", "용어", "21", "실버리움"), ("event", "사건", "6", "은 식기 도난")]
    if lv >= 2:
        star = f' {star4(10)}'
    else:
        star = ""
    rh = ""
    for i, (icn, n, c, ex) in enumerate(rows):
        mark = star if i == 2 else ""
        cnt = f'<span class="rm num" style="font-size:{15 if lv >= 2 else 11}px;color:{"var(--mk)" if lv >= 2 else "var(--mt)"}">{c}</span>'
        rh += f'<div class="row"><span class="ri">{ic(icn, 18)}</span><span class="rt"><b>{n}{mark}</b><span>{ex}</span></span>{cnt}</div>'
    head_rule = ""
    if lv == 1:
        head_rule = '<div class="hair" style="margin:10px 0 4px"></div>'
    elif lv >= 2:
        head_rule = rule("end") if lv == 2 else rule("center")
    bg = ""
    if lv == 3:
        bg = f'<div class="abs" style="right:-120px;top:40px;opacity:.10;color:var(--ink)">{use("sy-rose", 300, 300)}</div>'
    if lv == 4:
        bg = (f'<div class="abs" style="right:-110px;top:-30px;color:var(--mk);opacity:.55">{astrolabe(280, hand=False)}</div>'
              f'<div class="abs" style="left:0;right:0;bottom:0;height:160px;background:radial-gradient(80% 100% at 50% 100%,color-mix(in srgb,var(--mk) 18%,transparent),transparent)"></div>')
    title_sz = "24px" if lv >= 1 else "20px;font-weight:600"
    cardcls = ' card torn' if lv == 3 else ''
    btn = '<span class="btn sm chf" style="margin-top:12px">이어 쓰기 · 제2장</span>' if lv >= 2 else '<span class="btn sm" style="margin-top:12px">이어 쓰기 · 제2장</span>'
    body = f"""{bg}<div class="top"><span class="ib">{ic('menu')}</span><span class="t"></span><span class="ib">{ic('search')}</span><span class="ib">{ic('more')}</span></div>
<div class="body" style="position:relative;z-index:1">
<div class="capk">개요</div><div class="{fd.strip()}" style="font-size:{title_sz};line-height:1.2;margin:2px 0 4px">은빛 궁전의 밤</div>
<div class="dim" style="font-size:11.5px">왕궁 연회 다음 날 사라진 은 식기를 쫓는 추리극</div>{head_rule}{btn}
<div class="list{cardcls}" style="margin-top:14px;{'padding:4px 12px' if lv == 3 else ''}">{rh}</div></div>
<span class="fab{' dia' if lv >= 3 else ''}">{ic('plus', 22)}</span>"""
    names = ["L0 · 장식 없음(1판 기준선)", "L1 · 제목체 + 머리카락 선", "L2 · 괘선 · 별 · 깎인 알약", "L3 · 숯빛 단서판 결", "L4 · 황동 진열장 무대"]
    subs = ["탐정 테마 그대로. 비교 기준.", "제목만 제목체, 머리 아래 머리카락 선 하나. 다른 것은 그대로.",
            "금 괘선 + 메달, 새 것 별, 개수를 세리프 숫자로, 주 단추를 깎인 알약으로.",
            "바탕에 장미창 원(10%), 분류 목록을 찢긴 종이 한 장 위에. 다크 숯빛.",
            "남색 넓은 면 + 천문 시계 문자판 + 아래 금빛 고임. 게임 메인 메뉴에 가장 가깝다."]
    tag = "(규칙 예외) 넓은 남색 면 · 금빛 고임" if lv == 4 else ""
    return phone(body, reg, dark, label=names[lv], sub=subs[lv], tag=tag)


def dial():
    cells = "".join(lv_screen(i) for i in range(5))
    return f"""<section class="sec" id="dial"><h2><span class="no">03</span>세기 다이얼 — 한 화면, 다섯 단계</h2>
<p class="lede">「과하다」는 말이 어디서부터인지 고르기 위한 자. 개요 화면 하나를 L0(장식 없음)부터 L4(게임에 가장 가까움)까지. 페이지 위 「장식」 다이얼의 조용히 · 기본 · 풍부는 대략 L1 · L2 · L3에 해당한다.</p>
<div class="dc-dial">{cells}</div>
<div class="note"><b>제안</b> · 기본값은 L1–L2 사이. L3는 노드 · 서재처럼 「무대」가 의미 있는 화면에만, L4는 테마 플러그인 「은빛 궁전」의 선택지로만.</div></section>"""


# ───────── 4 색 ─────────
def colors():
    out = ""
    for rid in ORDER:
        r = REG[rid]
        rows = ""
        crs = ""
        for m in ("light", "dark"):
            p = r[m]
            sw = "".join(f'<i style="background:{p[k]}" title="{ROLE_KO[k]} {p[k]}"><span>{k}</span></i>' for k in
                         ["bg", "sf", "sf2", "hl", "ln", "ink2", "ink", "pp", "ppi", "mk"])
            sw2 = "".join(f'<i style="background:{p[k]}" title="{ROLE_KO[k]} {p[k]}"><span>{k}</span></i>' for k in
                          ["ac", "lk", "sb", "mt", "gl", "cr", "ls", "pr", "onpr"])
            rows += f'<div class="dc-swrow"><b>{"밝게" if m == "light" else "어둡게"}</b><div class="dc-sw">{sw}</div></div>'
            rows += f'<div class="dc-swrow"><b></b><div class="dc-sw">{sw2}</div></div>'
            pairs = [("글자", p["ink"], p["bg"], 4.5), ("보조", p["ink2"], p["bg"], 4.5), ("금", p["mk"], p["bg"], 3), ("보라", p["ac"], p["bg"], 3),
                     ("종이", p["ppi"], p["pp"], 4.5)]
            crs += f'<div class="dc-cr">{"밝게" if m == "light" else "어둡게"} · ' + " · ".join(
                f'{n} <b class="{"bad" if contrast(a, b) < t else ""}">{contrast(a, b):.1f}</b>' for n, a, b, t in pairs) + "</div>"
        exc = f' <span class="tag" style="position:static">다크 규칙 예외</span>' if r.get("exc_dark") else ""
        out += f'<div class="dc-pc"><h5>{r["name"]}{exc}<small>r-{rid}</small></h5>{rows}{crs}</div>'
    roles = "".join(f"<tr><td><code>--{k}</code></td><td>{ROLE_KO[k]}</td></tr>" for k in KEYS)
    return f"""<section class="sec" id="color"><h2><span class="no">04</span>색 — 무대 팔레트</h2>
<p class="lede">무대마다 같은 19개 역할을 밝게 · 어둡게 둘 다 갖는다. 강조색의 <b>뜻</b>은 무대가 바뀌어도 같다 — 보라 = 지금 · 내 동작, 남보라 = 이어짐 · 새 것, 금 = 표식 · 장식선, 라일락 = 보조, 은 = 메타, 발광 = 순간, 진홍 = 밀랍 · 위험, LS 청 = 흐름(순간에만).</p>
<div class="dc-pal">{out}</div>
<p class="d">대비 숫자: 글자 · 보조 · 종이는 4.5 이상, 금 · 보라(작은 표식 · 큰 글자)는 3 이상이 기준. 붉은 숫자는 기준 미달 — 그 색은 그 무대에서 글자로 쓰지 않는다.</p>
<details><summary class="d" style="cursor:pointer">역할 이름 표</summary><table class="t">{roles}</table></details>
<div class="note">앱 토큰(<code>tokens/themes/</code>)과의 관계: 이 무대들은 아직 <b>시안</b>이라 앱 테마 폴더에 넣지 않았다. 확인되면 「탐정」 테마의 <code>surfaces.json</code> · <code>effects.json</code> 확장 또는 새 테마 플러그인 「은빛 궁전」으로 옮긴다. 시안 값은 <code>design/silver-palace-system/tokens.draft.json</code>.</div></section>"""


# ───────── 5 글꼴 ─────────
def type_():
    faces = [("실버니아 제목체", "'Silvernia Display'", "개인 · 비영리 팬 작품 전용 · 재배포 금지", "시안에서만"),
             ("송명", "'Song Myung'", "OFL", "앱 후보 ①"), ("함렛", "'Hahmlet'", "OFL · 굵기 여럿", "앱 후보 ②"),
             ("본명조", "'Noto Serif KR'", "OFL", "앱에 이미 있음"), ("EB Garamond", "'EB Garamond'", "OFL · 라틴 · 숫자", "숫자 · 라틴 짝")]
    fc = "".join(f'<div class="dc-fc"><div class="nm"><b>{n}</b><span>{u}</span></div><div class="s" style="font-family:{f},serif">은빛 궁전의 밤</div>'
                 f'<div class="l" style="font-family:{f},serif">The Silver Palace · 1891</div><div class="dim" style="font-size:12px">{lic}</div></div>' for n, f, lic, u in faces)
    miss = "".join(f'<span><span class="fd">{g}</span><small>{d}</small></span>' for g, d in
                   [("·", "가운뎃점"), ("『』", "겹낫표"), ("〈〉", "홑화살괄호"), ("→", "화살표"), ("Ⅻ", "로마 숫자"), ("№", "번호")])
    scale = [("표지 64 · 제목체", "fd", "64px", "은빛 궁전"), ("화면 제목 24 · 제목체", "fd", "24px", "은빛 궁전의 밤"),
             ("카드 제목 18 · 제목체", "fd", "18px", "동쪽 회랑"), ("큰 숫자 · EB Garamond", "num", "34px", "7/57"),
             ("본문 16sp · 고딕(앱은 프리텐다드)", "", "16px", "연회가 끝난 뒤 은 식기를 센 건 저 혼자였습니다."),
             ("장면 · 인용 · 명조", "ser", "15px", "동쪽 회랑, 이른 아침. 창 너머로 안개."),
             ("라벨 11 · 고딕 넓은 자간", "capk", "11px", "분류 · 소속 · 사건")]
    sc = "".join(f'<div><span>{a}</span><b class="{c}" style="font-size:{s};font-weight:400">{t}</b></div>' for a, c, s, t in scale)
    return f"""<section class="sec" id="type"><h2><span class="no">05</span>글꼴</h2>
<p class="lede">실버니아 제목체는 붓끝이 살아 있는 고전 명조 한글과 배스커빌 계열 라틴을 가진 한 굵기 글꼴이다. 한글 11,172자를 모두 갖지만 가운뎃점 · 겹낫표 · 화살표가 없다. 그래서 <b>제목 · 표지 · 큰 숫자에만</b> 쓰고 빠진 글자는 다음 글꼴로 넘긴다.</p>
<div class="dc-fontgrid">{fc}</div>
<h3>빠진 글자 — 다음 글꼴로 넘어감</h3><p class="d">아래 글자는 실버니아에 없어 송명 → 본명조 순서로 대신 그려진다. 제목에 「·」를 쓰면 획 굵기가 살짝 달라 보이므로 제목에는 가운뎃점 대신 사이 띄기나 줄바꿈을 쓴다.</p>
<div class="dc-glyph">{miss}</div>
<h3>크기 사다리</h3><div class="dc-scale">{sc}</div>
<table class="t"><tr><th>짝(제안)</th><th>제목</th><th>본문</th><th>숫자 · 라틴</th><th>비고</th></tr>
<tr><td>A 기본</td><td>본명조 굵게</td><td>프리텐다드</td><td>EB Garamond</td><td>지금 앱 「읽기 명조」 프리셋에 제목만 더함</td></tr>
<tr><td>B 붓맛</td><td>송명</td><td>프리텐다드 · 본명조(장면)</td><td>EB Garamond</td><td>실버니아에 가장 가까운 공개 글꼴</td></tr>
<tr><td>C 굵기 여럿</td><td>함렛</td><td>프리텐다드</td><td>Libre Caslon</td><td>제목 굵기를 화면마다 달리할 때</td></tr></table>
<div class="note warn"><b>라이선스</b> · 실버니아: fsType 4(제한된 포함), 「개인 · 비영리 팬 작품 전용, 수정본 포함 재배포 · 상업 이용 금지」. 앱 번들 · 공개 저장소 · HTML 안 base64 모두 안 됨. 이 시안 아티팩트는 사용자 개인 확인용으로만 따로 붙였다.</div></section>"""


# ───────── 6 장식 ─────────
def ornaments():
    O = [
        ("금 괘선 + 메달", f'<div style="width:170px">{rule("end")}</div>', "자막 틀 · 머리 아래", 2),
        ("가운데 메달 괘선", f'<div style="width:170px">{rule("center")}</div>', "시트 · 확인 창 제목", 2),
        ("겹괘", f'<div style="width:170px">{rule("double", "var(--ink)")}</div>', "위키 마스트헤드", 2),
        ("네 갈래 별", star4(28), "새 문서 · 받은 메모", 1),
        ("메달", medal(48, 12), "노드 메달 · 괘선 끝", 2),
        ("마름모 점", f'<span style="transform:scale(1.6)">{pips(6, 3)}</span>', "단계 · 장 위치", 2),
        ("장미창 원", f'<span style="opacity:.5">{use("sy-rose", 140, 140)}</span>', "단서판 바탕(10%)", 3),
        ("천문 시계 문자판", f'<span style="color:var(--mk)">{astrolabe(130)}</span>', "홈 · 로딩", 3),
        ("기요셰 로제트", f'<span style="opacity:.6">{use("sy-guil", 130, 130)}</span>', "표지 · 빈 화면 바탕", 3),
        ("기요셰 둘째", f'<span style="opacity:.6">{use("sy-guil2", 130, 130)}</span>', "표지 테두리 모서리", 3),
        ("아르누보 덩굴", vine(150, 70), "표지 · 빈 화면 모서리", 2),
        ("실린더", cylinder(80), "홈 넘기기 받침(선화)", 2),
        ("모래시계", hourglass(50, 80), "홈 · 로딩", 1),
        ("실버릴리아 병", jar(56), "빈 화면 한 점", 2),
        ("깃펜", quill(46), "새 이름 · 장 제목", 2),
        ("톱니(작게)", use("sy-gear", 56, 56), "거의 안 씀 — 개발자가 뺀 모티브", 3),
        ("찢긴 종이", '<span class="card torn" style="width:120px;height:70px;display:grid;place-items:center">종이 카드</span>', "노드 카드 · 인포박스", 2),
        ("박공 머리", '<span class="card gable" style="width:120px;height:80px;display:grid;place-items:center">박공 카드</span>', "시트 · 분류 카드", 2),
        ("깎인 알약", '<span class="btn chf">이어 쓰기</span>', "주 단추(모양만)", 1),
        ("깎인 알약 테", '<span class="btn chfo">문서 놓기</span>', "보조 단추", 1),
        ("네 모서리 꺾쇠", '<span class="cnr card sf" style="padding:14px 22px">고른 것</span>', "고른 블록 · 노드", 1),
        ("액자 + 칸", '<span class="slot fr" style="width:90px;height:60px"><span class="plus">+</span></span>', "비어 있는 자리", 1),
        ("어두운 ? 칸", '<span class="slot q" style="width:80px;height:56px">?</span>', "아직 모름", 1),
        ("끝 원 점선", links(160, 80, [(20, 60, 140, 20)]), "관계선", 1),
    ]
    cells = "".join(f'<div class="dc-oc"><div class="v">{v}</div><div class="t"><span class="lvb">L{lv}</span><b>{n}</b><span>{u}</span></div></div>' for n, v, u, lv in O)
    return f"""<section class="sec" id="ornament"><h2><span class="no">06</span>모양 · 장식 문법</h2>
<p class="lede">선 굵기는 0.75 · 1 · 2dp 세 가지. 장식은 모두 <b>선</b>으로 그리고 면을 칠하지 않는다. 오른쪽 위 L 숫자는 그 장식이 처음 나오는 세기 단계.</p>
<div class="dc-orn">{cells}</div>
<ul class="d"><li>아홉 조각 틀: 모서리만 장식, 변은 머리카락 선 — 크기가 바뀌어도 모서리 장식은 그대로.</li><li>덩굴은 한 모서리에서 출발하는 비대칭 S, 끝에 열매 한 점. 네 모서리 대칭 금지(과함).</li><li>메달 꽃잎 수: 작은 것 6–8, 큰 것 12. 기요셰는 하이포트로코이드 R:r = 5:3, 7:4.</li><li>천문 시계 안쪽 고리와 바늘은 13:8로 돈다(오러리). 늘 돌지 않고 로딩 중에만.</li></ul></section>"""


# ───────── 7 부품 ─────────
def comp_board(rid, dark):
    mode = "dk" if dark else "lt"
    return f"""<div class="dc-cb r-{rid} {mode}"><div class="fx jb ai"><b class="fd" style="font-size:18px">{REG[rid]['name']}</b><span class="cap">{'dark' if dark else 'light'}</span></div>
<h6>단추</h6><div class="rw"><span class="btn">열기</span><span class="btn chf">이어 쓰기</span><span class="btn chfo">문서 놓기</span><span class="btn ol">취소</span><span class="btn tx">나중에</span></div>
<h6>칩 · 막대</h6><div class="rw"><span class="chip on">인물</span><span class="chip">세력</span><span class="chip acc">{star4(9)} 새 문서</span><span class="seg" style="width:180px"><span class="on">진행 중</span><span>보관</span></span></div>
<h6>목록 행</h6><div class="list"><div class="row"><span class="av">리</span><span class="rt"><b>리안 <span class="dot"></span></b><span>왕립 감찰원 · 탐정</span></span><span class="rm num">3</span></div></div>
<h6>자막 · 블록</h6><div class="sub"><span class="nm">에드먼드</span> <span class="ro">| 집사</span></div><p style="margin:2px 0 8px">…자물쇠는 처음부터 잠겨 있었습니다.</p><div class="dir" style="margin:0">리안은 식기장 자물쇠를 본다.</div>
<h6>토스트</h6><div class="fx ai g8" style="font-size:12px"><i style="flex:1;height:1px;background:linear-gradient(90deg,transparent,var(--mk))"></i><span class="badge-dia"></span>저장했어요<span class="badge-dia"></span><i style="flex:1;height:1px;background:linear-gradient(270deg,transparent,var(--mk))"></i></div>
<h6>카드</h6><div class="rw"><span class="card torn tilt1" style="width:120px"><span class="capk">장소</span><br><b class="ser">동쪽 회랑</b></span><span class="card gable" style="width:110px;text-align:center"><b class="fd">왕립 감찰원</b></span><span class="cnr card sf" style="width:100px">고른 블록</span></div>
</div>"""


def components():
    boards = "".join(comp_board(r, d) for r, d in [("ink", False), ("ink", True), ("board", True), ("brass", False), ("vault", True), ("book", False)])
    return f"""<section class="sec" id="comp"><h2><span class="no">07</span>부품</h2>
<p class="lede">같은 부품을 무대마다. 부품 모양은 그대로이고 무대 변수만 바뀐다 — 화면 시안은 모두 이 어휘로 그렸다.</p>
<div class="dc-comp">{boards}</div>
<table class="t"><tr><th>부품</th><th>규칙</th></tr>
<tr><td>주 단추</td><td>먹 면 하나. 깎인 알약은 모양만 — 은 테 · 광택 · 그림자 없음. 화면마다 하나.</td></tr>
<tr><td>떠 있는 +</td><td>둥근 사각(기본) · 마름모(단서판 무대) · 금 고리(황동 무대).</td></tr>
<tr><td>알림 점</td><td>보라 점 — 진짜 할 일이 있을 때만. 장식 점 금지.</td></tr>
<tr><td>토스트</td><td>두 머리카락 선 사이 마름모 + 한 줄, 여러 개면 하나로 합침.</td></tr>
<tr><td>확인 창</td><td>제목 아래 가운데 메달 괘선, 확인은 먹, 지우기는 진홍 글자.</td></tr>
<tr><td>고른 것</td><td>네 모서리 금 꺾쇠. 테두리 전체를 칠하지 않음.</td></tr></table></section>"""


SECTIONS = [
    {"id": "top", "nav": "표지", "html": cover()},
    {"id": "research", "nav": "조사", "html": research()},
    {"id": "principles", "nav": "원칙", "html": principles()},
    {"id": "dial", "nav": "세기", "html": dial()},
    {"id": "color", "nav": "색", "html": colors()},
    {"id": "type", "nav": "글꼴", "html": type_()},
    {"id": "ornament", "nav": "장식", "html": ornaments()},
    {"id": "comp", "nav": "부품", "html": components()},
]
