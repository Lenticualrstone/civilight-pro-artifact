"""실버 팰리스 모티브 디자인 시스템 시안 — 단일 index.html 생성.

python3 design/silver-palace-system/gen/build.py
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import base  # noqa: E402
import css  # noqa: E402
import depth  # noqa: E402

OUT = HERE.parent / "index.html"

# 화면 모듈(있는 것만). 순서 = 페이지 순서
SCREEN_MODULES = ["screens_ref", "screens_home", "screens_library", "screens_overview", "screens_manuscript",
                  "screens_node", "screens_wiki", "screens_system", "screens_wide"]
V3_MODULES = ["v3_kit", "v3_home", "v3_library", "v3_overview", "v3_manuscript", "v3_board", "v3_wiki"]   # 3판 — 실물 대조 시안(하나만 먼저, 확인 뒤 넓힘)
HERO_MODULES = ["doc_depth", "hero_board", "hero_home", "hero_library", "hero_manuscript", "hero_wiki", "hero_overview", "hero_motion"]   # 2판 정밀 시안(있는 것만)
DOC_BEFORE = ["doc"]      # 0–7절 (표지 · 조사 · 원칙 · 다이얼 · 색 · 글꼴 · 장식 · 부품)
MOTION = ["motion"]       # 8절
DOC_AFTER = ["doc_end"]   # 10–11절


def load(name):
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name == name:
            return None
        raise


def section_html(no, s):
    items = "".join(s.get("items", []))
    notes = s.get("notes", "")
    lede = f'<p class="lede">{s["lede"]}</p>' if s.get("lede") else ""
    return (f'<section class="sec" id="{s["id"]}"><h2><span class="no">{no}</span>{s["title"]}</h2>{lede}'
            f'{s.get("pre", "")}<div class="grid">{items}</div>{notes}</section>')


VIEWS = [  # (해시 이름, 머리 탭, 상태 꼬리표)
    ("v3", "3판 · 지금 확인", "확인 대기"),
    ("v2", "2판", "기각"),
    ("v1", "1판", "기록"),
    ("base", "바탕 자료", "1판 때 정함"),
]

VIEW_BANNER = {
    "v3": ('<div class="vbn"><b>3판 — 확인 대기.</b> 화면 구성 · 요소 · 누르는 순서 · 글은 지금 앱 코드를 따랐고(화면마다 표 오른쪽 칸), 겉모습만 게임 실물 프레임에 있는 것으로 바꿨다(표 가운데 칸). 앱에 없는 기능은 넣지 않았고 새 움직임도 없다. 근거: research/sp-v3-frame-map.md</div>'
           '<div class="vbn v3sum"><b>앱과 다르게 그린 곳</b><ul>'
           '<li>개요 「새 문서」 종류 고르기 — 앱은 한 줄 칩, 시안은 알약 두 줄(흐름 변경)</li>'
           '<li>위 막대 — 작은 글(구역 이름)이 위, 제목이 아래(원고 · 위키 문서는 앱과 순서가 바뀜)</li>'
           '<li>사무소 — 큰 가는 숫자 「01 / 04」(앱은 9칸 이상일 때만 「1 / 4」) · 무대는 정지 그림(아래 「아직 안 한 것」)</li>'
           '<li>서재 「이어 쓰기」 인용 — 두 줄로 자름</li>'
           '<li>크기 — 대부분 48dp · 14sp를 지켰지만, 작은 알약(취소 · 되돌리기 · 관계 칩) 34px≈43dp, 펼친 화면 패널 줄 38–42px(앱 48dp와 같은 비율), 보조 글 9px(11sp)는 하한 아래</li>'
           '<li>색 — 앱의 상태 표식(즐겨찾기 별 · 「쓰는 중」 점 · 보내기 · 지금 화자 · 패널 지금 항목)은 앱 색(옅은 금 · 보라) 그대로, 장식 금(인포박스 금 선 · 글자표 · 인용 선 등)만 무채로. 새로 넣은 금은 추리 보드 두 군데(안내 말풍선 · 고른 것 꺾쇠)</li></ul>'
           '<b>아직 안 한 것</b><ul><li>앱 효과(모래시계 무대 · 현상 액자 · 녹는 전환 · 저장 물결 · 밀랍 봉인 · 금 리본 · 연결 은 줄)는 3판 화면 안에서 아직 정지 그림 — 실제 움직임과 겹쳐 보기는 다음 차례(2판 탭에 움직이는 것이 있음)</li>'
           '<li>실제 손가락 · 폴드8 화면에서 확인하지 않음</li></ul>'
           '<b>정해 주실 것</b><ul><li>개요 종류 알약 두 줄로 바꿔도 되는지</li><li>위 막대 글 순서(작은 글 위)를 원고 · 위키에도 쓸지</li>'
           '<li>밝은 테마 사무소에서 무대를 먹으로 둘지(앱은 밝은 무대)</li><li>원고 고른 블록 테 — 3판 금 꺾쇠 / 앱 보라 테</li><li>위키 카드 제목 13.5px(앱 17sp 비율) 그대로 둘지</li></ul></div>'),
    "v2": ('<div class="vbn bad"><b>2판 — 기각.</b> 사용자 평 「실버 팰리스 풍이 아니라 난잡한 판타지 테마」. '
           '「더 화려하게」를 화면마다 무대 소품(장미창 · 천문 고리 · 빛 원뿔 · 먼지 · 안개 · 막 · 밀랍 · 리본 · 핀 · 실린더)으로 풀어 게임의 실제 UI에서 멀어졌다. '
           '다시 쓰지 않는 기록이다. 지금 앱 효과를 띄운 부분(3D 모래시계 · 액체 은 · 밀랍 봉인)만 참고로 남는다.</div>'),
    "v1": ('<div class="vbn"><b>1판 — 기록.</b> 사용자 평 「겉보기만 가져온 느낌 · 지나치게 평면 · 이펙트가 죽어 단조로운 미니멀리즘 · 지금 앱이 더 화려하다」. '
           '화면 구성(무엇이 어디 있는가)은 지금 앱 흐름을 따른 것이라 3판에서도 참고한다. 겉모습은 참고하지 않는다.</div>'),
    "base": ('<div class="vbn"><b>바탕 자료 — 1판 때 정한 것.</b> 조사 · 원칙 · 색 · 글꼴 · 장식 · 부품 · 모션 · 적용 순서 · 정해 주실 것. '
             '조사(출처)는 그대로 유효하다. 원칙 · 장식 목록은 1판 기준이라 3판이 확정되면 다시 쓴다 — 지금 이 페이지의 시안 판정 기준은 3판 쪽 「실물에서 가져온 것」 표다.</div>'),
}


def build(only=None):
    """only = 모듈 하나 → preview-<이름>.html(디자이너 각자 확인용)."""
    global SCREEN_MODULES, DOC_BEFORE, MOTION, DOC_AFTER, OUT, HERO_MODULES, V3_MODULES
    if only:
        HERO_MODULES = [only] if (only.startswith("hero_") or only == "doc_depth") else []
        V3_MODULES = ["v3_kit", only] if only.startswith("v3_") else []
        SCREEN_MODULES = ["screens_ref", only] if only.startswith("screens_") else []
        DOC_BEFORE = [only] if only in ("doc",) else []
        MOTION = [only] if only == "motion" else []
        DOC_AFTER = [only] if only == "doc_end" else []
        OUT = HERE.parent / f"preview-{only}.html"
    extra_css = []
    views = {k: {"secs": [], "nav": [], "n": 0} for k, _, _ in VIEWS}
    uses_dm = False

    def add_doc(mod):
        m = load(mod)
        if not m:
            return
        extra_css.append(getattr(m, "CSS", ""))
        for s in m.SECTIONS:
            if s["id"] == "top":
                continue   # 옛 표지 — 안내판이 대신함
            views["base"]["secs"].append(s["html"])
            if s.get("nav"):
                views["base"]["nav"].append((s["id"], s["nav"]))

    def add_modules(names, key, label):
        nonlocal uses_dm
        out = []
        for mname in names:
            m = load(mname)
            if not m:
                continue
            extra_css.append(getattr(m, "CSS", ""))
            uses_dm = uses_dm or getattr(m, "USES_DM", False)
            out += m.SECTIONS
        v = views[key]
        for i, s in enumerate(out, 1):
            v["secs"].append(section_html(f"{label} · {i}", s))
            v["nav"].append((s["id"], s.get("nav") or s["title"].split(" — ")[0].split(",")[0]))
            v["n"] += len(s.get("items", []))

    add_modules(V3_MODULES, "v3", "3판")
    add_modules(HERO_MODULES, "v2", "2판")
    add_modules(SCREEN_MODULES, "v1", "1판")
    for mname in DOC_BEFORE + MOTION + DOC_AFTER:
        add_doc(mname)

    dm_css = dm_js = ""
    if uses_dm:
        import dm
        dm_css, dm_js = dm.bundle()

    # ── 안내판(첫 화면) ──
    hub = ""
    if not only:
        import v3_board
        prev = v3_board.board_live().replace('class="pf v3 v3b-live"', 'class="pf v3 v3b-live hubph"', 1)
        tl = [("v1", "1판", "기록", "무대 여섯 · 장식 24 · 모션 데모 21을 정하고 화면을 선 그림으로", "「겉보기만 · 평면 · 이펙트가 죽음 · 지금 앱이 더 화려함」", views["v1"]["n"]),
              ("v2", "2판", "기각", "지금 앱 효과를 바닥으로 깔고 화면마다 무대 층 · 빛 · 먼지 · 소품을 쌓음", "「실버 팰리스 풍이 아니라 난잡한 판타지 테마」", views["v2"]["n"]),
              ("v3", "3판", "확인 대기", "겉모습은 게임 실물 프레임에 있는 것만, 화면 구성 · 누르는 순서는 지금 앱 코드 그대로 — 화면 여섯", "「기존 앱의 사용성을 잃지 않는 방향으로」(추리 보드 견본 승인 뒤)", views["v3"]["n"])]
        tlh = "".join(f'<a class="tl {k}" href="#{k}"><span class="tg">{t}</span><b>{n}</b><p>{d}</p><q>{q}</q><small>화면 {c}장 보기 →</small></a>'
                      for k, n, t, d, q, c in tl)
        hub = f"""<div class="view" data-view="start">
<section class="hub">
 <div class="hl"><p class="ey">Civilight Pro · 인터페이스 개편 시안 · 《실버 팰리스》 모티브</p>
  <h1>3판 — 겉은 게임,<br>쓰는 법은 지금 앱</h1>
  <p class="ld">사무소 · 서재 · 개요 · 원고 · 추리 보드 · 위키를 다시 그렸습니다. 화면마다 있는 것 · 위치 · 누르는 순서 · 글은 지금 앱 코드를 따랐고(다르게 그린 몇 곳은 3판 탭 맨 위에 모아 둠), 겉모습만 게임 화면에 실제로 보이는 것(먹 막대 · 세리프 제목 · 새긴 액자 단추 · 뾰족한 알약 · 회백 종이 · 흰 테 사진)으로 바꿨습니다. 누르는 것 48dp · 글 14sp를 기준으로 했습니다. 처음 그린 3판 추리 보드는 「앱 흐름 그대로」라고 했지만 게임에만 있는 것이 섞여 있어, 앱 코드와 대조해 다시 그렸습니다. 옆 휴대폰은 눌러 볼 수 있습니다 — 「실버리움」 → 「연결」 → 「리안」.</p>
  <p class="ask"><b>여쭙는 것</b> · 쓰기 불편해진 곳이 없는지, 겉모습이 실버 팰리스답게 맞는지. 확인되면 앱에 옮길 순서를 정합니다.</p>
  <a class="go" href="#v3">3판 시안 전체 보기 — 화면 {views["v3"]["n"]}장 →</a></div>
 <div class="hr">{prev}</div>
</section>
<section class="hub2"><h2>지금까지의 판</h2><div class="tls">{tlh}</div></section>
<section class="hub2"><h2>바탕 자료</h2>
 <a class="tl base" href="#base"><span class="tg">1판 때 정함</span><b>조사 · 원칙 · 색 · 글꼴 · 장식 · 부품 · 모션 · 정해 주실 것</b><p>조사 문서 13개(출처 · 라이선스)는 그대로 유효. 원칙 · 장식 목록은 1판 기준이라 3판이 확정되면 다시 씁니다.</p><small>바탕 자료 보기 →</small></a>
 <p class="warn">이 아티팩트에는 실버니아 제목체 파일이 들어 있습니다(개인 · 비영리 팬 작품 전용, 재배포 금지). 공유하지 마세요 — 공유가 필요하면 글꼴을 뺀 판을 따로 만듭니다.</p>
</section></div>"""

    tabs = "".join(f'<a href="#{k}" data-tab="{k}">{t}<i>{st}</i></a>' for k, t, st in VIEWS if views[k]["secs"])
    body_views = ""
    for k, t, st in VIEWS:
        v = views[k]
        if not v["secs"]:
            continue
        sub = "".join(f'<a href="#{i}">{n}</a>' for i, n in v["nav"])
        body_views += (f'<div class="view" data-view="{k}"><nav class="sub">{sub}</nav>{VIEW_BANNER.get(k, "")}'
                       f'{"".join(v["secs"])}</div>')
    count = sum(v["n"] for v in views.values())
    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>은빛 궁전 모티브 — Civilight 디자인 시스템 시안</title>
<meta name="claude:search" content="Civilight Pro 인터페이스 개편 시안: 《실버 팰리스》 UI를 모티브로 한 시안을 판별(3판 확인 대기 · 2판 기각 · 1판 기록)로 나누어 보여 준다. 첫 화면 안내판에서 지금 확인할 추리 보드 시안을 바로 눌러 볼 수 있고, 지난 판과 조사 · 색 · 글꼴 · 모션 같은 바탕 자료는 탭으로 따로 연다.">
<meta name="viewport" content="width=device-width,initial-scale=1">
{css.FONTS_HEAD}
<style>{css.CSS}
{depth.CSS}{dm_css}
{''.join(extra_css)}
{VIEW_CSS}</style>
</head>
<body class="r-ink" data-lv="2" data-fd="silvernia" data-ph="">
{base.symbols()}{depth.DEFS}
<header class="bar">
 <a class="home" href="#start"><b>은빛 궁전 시안</b></a>
 <nav class="tabs"><a href="#start" data-tab="start">안내판</a>{tabs}</nav>
 <details class="opt"><summary>보기 설정</summary><div class="optp">
 <div class="grp"><span>장식</span><button data-k="lv" data-v="1">조용히</button><button data-k="lv" data-v="2" aria-pressed="true">기본</button><button data-k="lv" data-v="3">풍부</button></div>
 <div class="grp"><span>휴대폰</span><button data-k="ph" data-v="" aria-pressed="true">시안대로</button><button data-k="ph" data-v="lt">모두 밝게</button><button data-k="ph" data-v="dk">모두 어둡게</button></div>
 <div class="grp"><span>제목체</span><button data-k="fd" data-v="silvernia" aria-pressed="true">실버니아</button><button data-k="fd" data-v="song">송명</button><button data-k="fd" data-v="hahmlet">함렛</button><button data-k="fd" data-v="noto">본명조</button></div>
 <div class="grp"><button id="rmb" aria-pressed="false">동작 줄이기</button><span id="fst" style="margin-left:6px"></span></div>
 </div></details>
</header>
<main>
{hub}{body_views}
</main>
<script>
(()=>{{
const b=document.body;
document.querySelectorAll('.bar button[data-k]').forEach(el=>el.addEventListener('click',()=>{{
  const k=el.dataset.k; b.dataset[k]=el.dataset.v;
  document.querySelectorAll(`.bar button[data-k="${{k}}"]`).forEach(x=>x.setAttribute('aria-pressed',x===el));
  if(k==='ph') document.querySelectorAll('.pf.v3 .ph').forEach(p=>{{
    if(p.dataset.lt0===undefined) p.dataset.lt0=p.classList.contains('lt')?'1':'';
    p.classList.toggle('lt',el.dataset.v==='lt'||(el.dataset.v===''&&p.dataset.lt0==='1'));
  }});
}}));
const rmb=document.getElementById('rmb');
rmb.addEventListener('click',()=>{{const on=!b.classList.contains('rm');b.classList.toggle('rm',on);rmb.setAttribute('aria-pressed',on)}});
const fst=document.getElementById('fst');
document.fonts.load("20px 'Silvernia Display'","가").then(()=>{{
  const ok=document.fonts.check("20px 'Silvernia Display'","가");
  fst.textContent=ok?'실버니아 불러옴':'실버니아 없음 → 송명으로 대신';fst.style.color=ok?'var(--ink2)':'var(--cr)';
}});
// 보기 나누기 — #start(안내판) · #v3 · #v2 · #v1 · #base, 또는 구역 id(#hb 등)면 그 구역이 든 보기를 연다
const views=[...document.querySelectorAll('.view')];
const show=()=>{{
  const h=decodeURIComponent(location.hash.slice(1));
  let v=views.find(x=>x.dataset.view===h), target=null;
  if(!v&&h){{target=document.getElementById(h);v=target&&target.closest('.view');}}
  v=v||views.find(x=>x.dataset.view==='start')||views[0];
  views.forEach(x=>x.classList.toggle('on',x===v));
  document.querySelectorAll('.tabs a').forEach(a=>a.setAttribute('aria-current',a.dataset.tab===v.dataset.view?'page':'false'));
  document.title=(v.dataset.view==='start'?'':(document.querySelector(`.tabs a[data-tab="${{v.dataset.view}}"]`)?.firstChild.textContent+' — '))+'은빛 궁전 모티브 — Civilight 시안';
  requestAnimationFrame(()=>{{ if(target) target.scrollIntoView(); else window.scrollTo(0,0); window.dispatchEvent(new Event('resize')); }});
}};
addEventListener('hashchange',show); show();
// 모션 데모: 화면에 들어오면 한 번, 「다시」로 되풀이
const play=mv=>{{mv.classList.remove('go');void mv.offsetWidth;mv.classList.add('go')}};
document.querySelectorAll('.mv').forEach(mv=>{{
  const rp=mv.querySelector('.rp'); if(rp) rp.addEventListener('click',()=>play(mv));
  mv.querySelectorAll('[data-act]').forEach(a=>a.addEventListener('click',()=>{{mv.dataset.state=a.dataset.act;play(mv)}}));
}});
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{play(e.target);io.unobserve(e.target)}}}}),{{threshold:.45}});
document.querySelectorAll('.mv').forEach(mv=>io.observe(mv));
}})();
</script>
<script>{depth.JS}</script>
<script>{dm_js}</script>
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"{OUT.name}: {len(html)//1024} KB · 화면 {count}장")


VIEW_CSS = r"""
.view{display:none}.view.on{display:block}
.bar .home{text-decoration:none;color:inherit}
.bar .tabs{display:flex;gap:4px;flex-wrap:wrap;margin-left:4px}
.bar .tabs a{color:var(--ink2);text-decoration:none;font-size:13px;padding:5px 11px;border-radius:15px;display:flex;gap:6px;align-items:baseline}
.bar .tabs a i{font-style:normal;font-size:10.5px;opacity:.7}
.bar .tabs a[aria-current=page]{background:var(--ink);color:var(--bg)}
.bar .tabs a[data-tab=v3] i{color:var(--ac)}.bar .tabs a[data-tab=v3][aria-current=page] i{color:inherit}
.bar .tabs a[data-tab=v2] i{color:var(--cr)}
.bar details.opt{margin-left:auto;position:relative}
.bar details.opt summary{cursor:pointer;color:var(--ink2);font-size:12.5px;list-style:none;padding:4px 10px;border:1px solid var(--ln);border-radius:14px}
.bar details.opt summary::-webkit-details-marker{display:none}
.bar .optp{position:absolute;right:0;top:34px;background:var(--bg);border:1px solid var(--ln);border-radius:10px;padding:12px;display:grid;gap:9px;box-shadow:0 12px 30px -12px rgba(0,0,0,.4);white-space:nowrap}
nav.sub{display:flex;gap:6px 14px;flex-wrap:wrap;padding:18px 0 0;font-size:13px}
nav.sub a{color:var(--ink2);text-decoration:none;border-bottom:1px solid var(--hl)}
nav.sub a:hover{color:var(--ink)}
.vbn{margin:16px 0 0;padding:12px 16px;border-left:3px solid var(--mk);background:var(--sf2);font-size:14px;line-height:1.6;max-width:980px;color:var(--ink2)}
.vbn.v3sum{margin-top:10px}.vbn.v3sum ul{margin:2px 0 8px;padding-left:20px}.vbn.v3sum li{margin:1px 0}.vbn.v3sum b{color:var(--ink)}
.vbn b{color:var(--ink)}.vbn.bad{border-left-color:var(--cr)}
.view>section.sec:first-of-type{padding-top:40px}
/* 안내판 */
.hub{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:40px;align-items:center;padding:54px 0 30px}
.hub .ey{font-size:13px;color:var(--ink2);margin:0 0 10px}
.hub h1{font:400 clamp(32px,4.4vw,52px)/1.12 var(--fd);margin:0 0 18px}
.hub .ld{font-size:16.5px;line-height:1.65;color:var(--ink2);max-width:600px;margin:0 0 14px}
.hub .ask{font-size:15px;line-height:1.6;max-width:600px;padding:10px 14px;border-left:3px solid var(--ac);background:var(--sf2);margin:0 0 20px}
.hub .go{display:inline-block;background:var(--ink);color:var(--bg);text-decoration:none;padding:12px 20px;border-radius:24px;font-size:15px}
.hub .hr{display:flex;justify-content:center}
.hub .hr figure{margin:0}.hub .hr figcaption{max-width:300px}
.hub2{padding:30px 0 10px;border-top:1px solid var(--hl)}
.hub2 h2{font:400 26px/1.2 var(--fd);margin:0 0 16px}
.tls{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.tl{display:block;text-decoration:none;color:inherit;padding:16px 18px;border:1px solid var(--ln);border-radius:12px;background:var(--sf)}
.tl:hover{border-color:var(--ink2)}
.tl .tg{display:inline-block;font-size:11.5px;padding:2px 9px;border-radius:10px;background:var(--sf2);color:var(--ink2)}
.tl.v2 .tg{color:var(--cr)}.tl.v3{border-color:var(--ac)}.tl.v3 .tg{background:var(--ac);color:var(--bg)}
.tl b{display:block;font:400 24px/1.2 var(--fd);margin:8px 0 4px}
.tl.base b{font:500 16px/1.4 var(--fs)}
.tl p{font-size:14px;color:var(--ink2);margin:0 0 6px;line-height:1.55}
.tl q{display:block;font-size:13.5px;color:var(--ink);margin-bottom:8px}
.tl small{font-size:12.5px;color:var(--ink2)}
.hub2 .warn{font-size:13px;color:var(--cr);margin:14px 0 0}
@media(max-width:900px){.hub{grid-template-columns:1fr}.tls{grid-template-columns:1fr}}
@media(max-width:600px){.bar{position:static}}
"""


if __name__ == "__main__":
    build(sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--only" else None)
