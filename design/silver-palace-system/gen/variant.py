"""4판 변형 시안 — 변형 하나를 아티팩트 한 장(독립 페이지)으로 만든다.

python3 design/silver-palace-system/gen/variant.py <vid>      → design/silver-palace-system/variants/<vid>/index.html
python3 design/silver-palace-system/gen/variant.py --all      → var_*.py 전부
python3 design/silver-palace-system/gen/variant.py <vid> --only <모듈> → variants/<vid>/preview-<모듈>.html (v4_kit 포함, 미리보기)

변형 정의 = gen/var_<vid>.py
  META    = {"name": "…", "idea": "…(한두 줄)", "diff": ["다른 변형과 다른 점", …], "asks": ["정해 주실 것", …]}
  MODULES = ["모듈 이름", …]   # 각 모듈의 CSS · SECTIONS · USES_DM 을 순서대로 싣는다(4판 공통 부품 v4_kit 등 포함)
  REVIEW  = [("사용성" | "난잡함", "검토 항목", "결과", "비고"), …]   # 보여 주기 전 필수
"""
import html as _h
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import base  # noqa: E402
import css  # noqa: E402
import depth  # noqa: E402

OUT_DIR = HERE.parent / "variants"

PAGE_CSS = """
.vh{max-width:1240px;margin:0 auto;padding:22px 32px 6px}
.vh .ey{font-size:12.5px;letter-spacing:.08em;color:var(--ink2);margin:0 0 6px}
.vh h1{font:400 34px/1.2 var(--fd);margin:0 0 10px}
.vh .idea{font-size:15px;line-height:1.65;max-width:880px;margin:0 0 12px}
.vh .cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:1100px}
.vh .box{border:1px solid var(--ln);background:var(--sf2);padding:12px 16px;font-size:13.5px;line-height:1.6}
.vh .box b{display:block;margin-bottom:4px}
.vh .box ul{margin:0;padding-left:18px}
.vh table.rv{border-collapse:collapse;width:100%;font-size:13px;margin-top:4px}
.vh table.rv td,.vh table.rv th{border-bottom:1px solid var(--ln);padding:5px 6px;text-align:left;vertical-align:top}
.vh table.rv td:nth-child(1),.vh table.rv td:nth-child(3),.vh table.rv th{white-space:nowrap}.vh table.rv td:nth-child(2){min-width:9em}.vh table.rv td.ok{color:var(--ink)}.vh table.rv td.ng{color:var(--cr)}
.vh .warn{font-size:12.5px;color:var(--cr);margin:10px 0 0}
.vbar{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--ln);padding:8px 32px;display:flex;gap:14px;flex-wrap:wrap;font-size:13.5px}
.vbar b{font-family:var(--fd);font-weight:400;margin-right:8px}
.vbar a{color:var(--ink2);text-decoration:none}.vbar a:hover{color:var(--ink)}
@media(max-width:800px){.vh .cols{grid-template-columns:1fr}}
"""


def section_html(no, s):
    items = "".join(s.get("items", []))
    lede = f'<p class="lede">{s["lede"]}</p>' if s.get("lede") else ""
    return (f'<section class="sec" id="{s["id"]}"><h2><span class="no">{no}</span>{s["title"]}</h2>{lede}'
            f'{s.get("pre", "")}<div class="grid">{items}</div>{s.get("notes", "")}</section>')


def build(vid, only=None):
    spec = importlib.import_module(f"var_{vid}")
    meta = spec.META
    mods = [m for m in spec.MODULES if (not only or m == only or m.startswith("v4_"))]
    extra_css, secs, nav, uses_dm = [], [], [], False
    seen = set()
    for name in mods:
        try:
            m = importlib.import_module(name)
        except ModuleNotFoundError as e:
            if e.name == name:
                continue
            raise
        if name not in seen:
            extra_css.append(getattr(m, "CSS", ""))
            seen.add(name)
        uses_dm = uses_dm or getattr(m, "USES_DM", False)
        for s in m.SECTIONS:
            secs.append(section_html(f"{meta['name']} · {len(secs) + 1}", s))
            nav.append((s["id"], s.get("nav") or s["title"].split(" — ")[0]))
    extra_css.append(getattr(spec, "CSS", ""))
    dm_css = dm_js = ""
    if uses_dm:
        import dm
        dm_css, dm_js = dm.bundle()

    def li(xs):
        return "".join(f"<li>{x}</li>" for x in xs)

    rv = "".join(f'<tr><td>{k}</td><td>{a}</td><td class="{"ng" if r.startswith(("고침", "못", "아님", "주의")) else "ok"}">{r}</td><td>{n}</td></tr>'
                 for k, a, r, n in getattr(spec, "REVIEW", []))
    head = f"""<div class="vh"><p class="ey">Civilight Pro · 《실버 팰리스》 모티브 · 4판 변형 시안 · 앱에는 반영하지 않음</p>
<h1>{meta['name']}</h1><p class="idea">{meta['idea']}</p>
<div class="cols"><div class="box"><b>다른 변형과 다른 점</b><ul>{li(meta.get('diff', []))}</ul></div>
<div class="box"><b>정해 주실 것</b><ul>{li(meta.get('asks', []))}</ul></div></div>
<div class="box" style="margin-top:16px;max-width:1100px"><b>보여 드리기 전 검토 — 사용성 · 난잡함</b>
<table class="rv"><tr><th>갈래</th><th>항목</th><th>결과</th><th>비고</th></tr>{rv}</table></div>
<p class="warn">이 페이지에는 실버니아 제목체 파일이 들어 있습니다(개인 · 비영리 팬 작품 전용, 재배포 금지). 공유하지 마세요.</p></div>"""
    bar = '<nav class="vbar"><b>' + _h.escape(meta["name"]) + "</b>" + "".join(f'<a href="#{i}">{n}</a>' for i, n in nav) + "</nav>"
    page = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>{_h.escape(meta['name'])} — 은빛 궁전 4판 변형 · Civilight 시안</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
{css.FONTS_HEAD}
<style>{css.CSS}
{depth.CSS}{dm_css}
{''.join(extra_css)}
{PAGE_CSS}</style></head>
<body class="r-ink" data-lv="2" data-fd="silvernia" data-ph="">
{base.symbols()}{depth.DEFS}
{bar}{head}<main>{''.join(secs)}</main>
<script>(()=>{{
const play=mv=>{{mv.classList.remove('go');void mv.offsetWidth;mv.classList.add('go')}};
document.querySelectorAll('.mv').forEach(mv=>{{const rp=mv.querySelector('.rp'); if(rp) rp.addEventListener('click',()=>play(mv));
  mv.querySelectorAll('[data-act]').forEach(a=>a.addEventListener('click',()=>{{mv.dataset.state=a.dataset.act;play(mv)}}));}});
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{play(e.target);io.unobserve(e.target)}}}}),{{threshold:.45}});
document.querySelectorAll('.mv').forEach(mv=>io.observe(mv));
}})();</script>
<script>{depth.JS}</script>
<script>{dm_js}</script>
</body></html>"""
    out = OUT_DIR / vid / (f"preview-{only}.html" if only else "index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    fl = out.parent / "fonts"   # 로컬 미리보기용 글꼴 연결(저장소 제외 · 아티팩트에는 파일로 함께 올림)
    if not fl.exists() and not fl.is_symlink():
        fl.symlink_to("../../fonts")
    out.write_text(page, encoding="utf-8")
    print(f"variants/{vid}/{out.name}: {len(page)//1024} KB · 구역 {len(secs)}")
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        for p in sorted(HERE.glob("var_*.py")):
            build(p.stem[4:])
    elif len(sys.argv) > 1:
        build(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == "--only" else None)
    else:
        print(__doc__)
