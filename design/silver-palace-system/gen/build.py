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
V3_MODULES = ["v3_board"]   # 3판 — 실물 대조 시안(하나만 먼저, 확인 뒤 넓힘)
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


def build(only=None):
    """only = 화면 모듈 이름 하나 → preview-<이름>.html 에 기준 화면 + 그 모듈만(디자이너 각자 확인용)."""
    global SCREEN_MODULES, DOC_BEFORE, MOTION, DOC_AFTER, OUT, HERO_MODULES, V3_MODULES
    if only:
        HERO_MODULES = [only] if (only.startswith("hero_") or only == "doc_depth") else []
        V3_MODULES = [only] if only.startswith("v3_") else []
        SCREEN_MODULES = ["screens_ref", only] if only.startswith("screens_") else []
        DOC_BEFORE = [only] if only in ("doc",) else []
        MOTION = [only] if only == "motion" else []
        DOC_AFTER = [only] if only == "doc_end" else []
        OUT = HERE.parent / f"preview-{only}.html"
    extra_css = []
    secs = []
    nav = []

    def add_doc(mod):
        m = load(mod)
        if not m:
            return
        extra_css.append(getattr(m, "CSS", ""))
        for s in m.SECTIONS:
            secs.append(s["html"])
            if s.get("nav"):
                nav.append((s["id"], s["nav"]))

    for mname in DOC_BEFORE:
        add_doc(mname)

    # 2판 정밀 시안 — 표지 바로 뒤에
    hero = []
    uses_dm = False
    for mname in HERO_MODULES:
        m = load(mname)
        if not m:
            continue
        extra_css.append(getattr(m, "CSS", ""))
        uses_dm = uses_dm or getattr(m, "USES_DM", False)
        for s in m.SECTIONS:
            count_h = len(s.get("items", []))
            hero.append((s, count_h))
    if hero:
        if V3_MODULES:
            hero[0][0].setdefault("pre", "")
            hero[0][0]["pre"] = ('<div class="note" style="border-left-color:var(--cr,#8E2A35)"><b>2판은 기각 — 기록으로만 둔다.</b> '
                                 '사용자 평: 「실버 팰리스 풍이 아니라 난잡한 판타지 테마」. 화면마다 장미창 · 천문 고리 · 빛 원뿔 · 먼지 · 안개 · 막 · 밀랍 · 리본 · 핀을 얹어 게임의 실제 UI 문법(흑백 판 · 가는 괘선 · 큰 세리프 숫자 · 금은 한 군데)에서 멀어졌다. '
                                 '「화면마다 늘 도는 것 하나 이상」 규칙도 거둔다.</div>' + hero[0][0]["pre"])
        hs = [section_html(f"2판 · {i}", s) for i, (s, _) in enumerate(hero, 1)]
        at = 1 if secs else 0
        secs[at:at] = hs
        nav.insert(1 if nav else 0, (hero[0][0]["id"], "2판(기각)"))
    v3 = []
    for mname in V3_MODULES:
        m = load(mname)
        if not m:
            continue
        extra_css.append(getattr(m, "CSS", ""))
        uses_dm = uses_dm or getattr(m, "USES_DM", False)
        v3 += m.SECTIONS
    if v3:
        at = 1 if secs else 0
        secs[at:at] = [section_html(f"3판 · {i}", s) for i, s in enumerate(v3, 1)]
        nav.insert(1 if nav else 0, (v3[0]["id"], "3판 시안"))
    dm_css = dm_js = ""
    if uses_dm:
        import dm
        dm_css, dm_js = dm.bundle()
    for mname in MOTION:
        add_doc(mname)

    # 9절 — 화면 시안
    screen_secs = []
    count = 0
    for mname in SCREEN_MODULES:
        m = load(mname)
        if not m:
            continue
        extra_css.append(getattr(m, "CSS", ""))
        for s in m.SECTIONS:
            count += len(s.get("items", []))
            screen_secs.append(s)
    if screen_secs:
        nav.append((screen_secs[0]["id"], "1판 화면"))
        for i, s in enumerate(screen_secs, 1):
            secs.append(section_html(f"1판 9.{i}", s))

    for mname in DOC_AFTER:
        add_doc(mname)

    navhtml = "".join(f'<a href="#{i}">{t}</a>' for i, t in nav)
    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>은빛 궁전 모티브 — Civilight 디자인 시스템 시안</title>
<meta name="claude:search" content="Civilight Pro 인터페이스 개편 시안: 《실버 팰리스》 UI를 모티브로 한 디자인 시스템 — 무대 팔레트, 실버니아 제목체, 장식 문법, 모션 토큰, 화면별 다수 시안">
<meta name="viewport" content="width=device-width,initial-scale=1">
{css.FONTS_HEAD}
<style>{css.CSS}
{depth.CSS}{dm_css}
{''.join(extra_css)}</style>
</head>
<body class="r-ink" data-lv="2" data-fd="silvernia" data-ph="">
{base.symbols()}{depth.DEFS}
<header class="bar">
 <b>은빛 궁전 시안</b>
 <div class="grp"><span>장식</span><button data-k="lv" data-v="1">조용히</button><button data-k="lv" data-v="2" aria-pressed="true">기본</button><button data-k="lv" data-v="3">풍부</button></div>
 <div class="grp"><span>시안 화면</span><button data-k="ph" data-v="" aria-pressed="true">시안대로</button><button data-k="ph" data-v="lt">모두 밝게</button><button data-k="ph" data-v="dk">모두 어둡게</button></div>
 <div class="grp"><span>제목체</span><button data-k="fd" data-v="silvernia" aria-pressed="true">실버니아</button><button data-k="fd" data-v="song">송명</button><button data-k="fd" data-v="hahmlet">함렛</button><button data-k="fd" data-v="noto">본명조</button></div>
 <div class="grp"><button id="rmb" aria-pressed="false">동작 줄이기</button><span id="fst" style="margin-left:6px"></span></div>
 <nav>{navhtml}</nav>
</header>
<main>
{''.join(secs)}
</main>
<script>
(()=>{{
const b=document.body;
document.querySelectorAll('.bar button[data-k]').forEach(el=>el.addEventListener('click',()=>{{
  const k=el.dataset.k; b.dataset[k]=el.dataset.v;
  document.querySelectorAll(`.bar button[data-k="${{k}}"]`).forEach(x=>x.setAttribute('aria-pressed',x===el));
}}));
const rmb=document.getElementById('rmb');
rmb.addEventListener('click',()=>{{const on=!b.classList.contains('rm');b.classList.toggle('rm',on);rmb.setAttribute('aria-pressed',on)}});
const fst=document.getElementById('fst');
document.fonts.load("20px 'Silvernia Display'","가").then(()=>{{
  const ok=document.fonts.check("20px 'Silvernia Display'","가");
  fst.textContent=ok?'실버니아 불러옴':'실버니아 없음 → 송명으로 대신';fst.style.color=ok?'var(--ink2)':'var(--cr)';
}});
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


if __name__ == "__main__":
    build(sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--only" else None)
