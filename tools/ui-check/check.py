"""python3 tools/ui-check/check.py <project 폴더> [--page 쪽] [--only 이름,이름] [--png 그림.png]
캔버스(.dc.html)를 실제로 그려 여백 · 누르는 자리 · 넘침을 잰다. 하나라도 어긋나면 1로 끝난다. 맥에서만(WebKit)."""
import argparse, json, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
def tool():
    b = pathlib.Path(tempfile.gettempdir()) / "civilight-ui-check" / "snap"; b.parent.mkdir(exist_ok=True)
    s = HERE / "snap.swift"
    if not b.exists() or b.stat().st_mtime < s.stat().st_mtime: subprocess.run(["swiftc", "-O", str(s), "-o", str(b)], check=True)
    return b
def bodies(P, f):
    """화면 하나를 멈춘 모습들로 바꾼다. 움직이는 시안은 /*stills [...]*/에 적어 둔 상태마다 한 장씩."""
    s = (P / f).read_text(); css = re.search(r"<style>(.*?)</style>", s, re.S)[1]; m = re.search(r"</helmet>(.*)</x-dc>", s, re.S)[1]
    d = re.search(r'"dark": {"editor": "boolean", "default": (\w+)', s); base = {"theme": "cv-dark" if d and d[1] == "true" else "cv-light"}
    p = re.search(r"/\*stills (.*?)\*/", s, re.S); m = re.sub(r'\s(?:on[A-Z]\w+|ref)="\{\{[^}]*\}\}"', "", m)
    return css, [re.sub(r"\{\{\s*([\w.]+)\s*\}\}", lambda k: str({**base, **v}[k[1]]), m) for v in (json.loads(p[1]) if p else [{}])]
def heights(P, names):
    """규격 보드(폭 고정, 높이는 글에 따라)의 높이를 잰다."""
    P = pathlib.Path(P).resolve(); fr = css = ""
    for f in names: css, ms = bodies(P, f + ".dc.html"); m = ms[0]; fr += re.sub(r"height: \d+px; ", "", m, count=1)
    T = pathlib.Path(tempfile.mkdtemp()); h = T / "h.html"
    h.write_text(f'<!doctype html><meta charset=utf-8><style>{css}</style><body>{fr}<script>window.report=()=>[...document.body.children].filter(e=>e.tagName=="DIV").map(e=>Math.ceil(e.getBoundingClientRect().height)).join(",")</script>')
    r = subprocess.run([str(tool()), str(h), str(T / "h.png"), "1200", "800"], capture_output=True, text=True); shutil.rmtree(T)
    if r.returncode: sys.exit("재지 못함: " + r.stdout)
    return dict(zip(names, map(int, r.stdout.split("\n")[0].split(","))))
# 일부러 틀린 견본. 매번 함께 재서 하나라도 못 잡으면 검사가 고장 난 것으로 보고 멈춘다 (조용한 「0곳」을 막는다)
BAD = {
 "좌우 다름": '<button style="border:0;height:48px;padding:0 14px 0 2px;border-radius:24px;background:#eee">새 장</button>',
 "안쪽 좁음": '<button style="border:0;height:48px;padding:0 4px;border-radius:24px;background:#eee">새 장 추가</button>',
 "작은 자리": '<button style="border:0;height:30px;padding:0 16px;border-radius:15px;background:#eee">새 장</button>',
 "막대 위아래 다름": '<header style="padding:24px 12px 0;height:28px;line-height:28px">위키</header>',
 "상자 위아래 다름": '<nav style="padding:16px 8px 8px;background:#eee;border-radius:24px"><p style="margin:0">홈</p></nav>',
 "가운데 어긋남": '<div style="display:flex;align-items:center;height:48px"><span>가</span><span style="position:relative;top:6px">나</span></div>',
 "왼쪽 끝선": '<div><p style="margin:0">가</p><p style="margin:0">나</p><p style="margin:0">다</p><p style="margin:0 0 0 4px">라</p></div>',
 "높이 단계 밖": '<button style="border:0;height:50px;padding:0 20px;border-radius:25px;background:#eee">새 장</button>',
 "나란한 높이 다름": '<div style="display:flex"><button style="border:0;height:48px;padding:0 20px">취소</button><button style="border:0;height:56px;padding:0 20px">확인</button></div>',
 "둥근 면 잘림": '<div style="overflow:hidden;width:200px"><div style="width:224px;margin-left:-12px;height:48px;border-radius:16px;background:#ddd">하늬</div></div>',
 "글 겹침": '<div><p style="margin:0">대사 삭제됨</p><p style="margin:-14px 0 0">무릎을 꿇는다</p></div>',
 "면이 글을 가림": '<div style="display:flex;flex-direction:column"><p style="margin:0;line-height:24px">제 발자국이 아니에요</p><div style="position:relative;margin-top:-16px;height:48px;border-radius:16px;background:#eee"></div></div>',
 "넘침": '<button style="border:0;width:60px;height:48px;padding:0;border-radius:24px;background:#eee;white-space:nowrap;display:flex;justify-content:center;align-items:center"><span style="flex:none">새 장 추가하기</span></button>',
 "위아래 다름": '<button style="border:0;height:48px;padding:0 20px 16px;border-radius:24px;background:#eee">새 장</button>',
 "글 넘침": '<button style="border:0;width:80px;height:48px;padding:0 16px;background:#eee;white-space:nowrap;overflow:visible">새 장 추가하기 버튼</button>',
 "글 잘림": '<p style="margin:0;width:60px;overflow:hidden;white-space:nowrap">이름 부르는 목소리</p>',
 "상자 좌우 다름": '<div style="display:flex;justify-content:space-between;background:#eee;border-radius:24px;padding:12px 32px 12px 12px;width:200px;box-sizing:border-box"><span>가</span><span>나</span></div>',
 "화면 밖": '<button style="border:0;height:48px;padding:0 20px;background:#eee;margin-left:420px;white-space:nowrap">새 장</button>',
 "세로 넘침": '<main><div style="height:20px;overflow:hidden"><p style="margin:0;line-height:28px">가</p><p style="margin:0;line-height:28px">나</p></div></main>',
 "여백 먹힘": '<div style="display:flex;height:120px"><div style="padding:40px 0;box-sizing:border-box"><p style="margin:0;height:72px">위키</p></div></div>',
 "메뉴가 덮음": '<div style="position:relative;height:120px"><p data-anchor style="margin:0">이건 제 발자국이</p><div role="menu" style="position:absolute;left:0;top:8px;width:200px;height:96px;background:#eee"></div></div>',
 "장식이 덮음": '<div style="position:relative;height:48px"><button style="border:0;height:48px;padding:0 20px;background:#eee">연결</button><div data-free style="position:absolute;inset:0;pointer-events:none;background:#a592f555"></div></div>',
 "메뉴 자리 없음": '<div role="menu" style="width:200px;height:96px;background:#eee"></div>',
 "화자 다름": '<div><button aria-label="지금 화자 하늬" style="border:0;width:48px;height:48px">하</button><input placeholder="무진의 대사"></div>',
 "폭 다름": '<div style="display:flex;gap:8px;width:300px"><button style="flex:1 1 0;padding:0 20px;box-sizing:border-box;height:48px;border:0">취소</button><button style="flex:1 1 0;padding:0 24px;box-sizing:content-box;height:48px;border:0">연결</button></div>',
 "보내기 상태": '<div><input placeholder="메모 추가"><button aria-label="메모 저장" style="border:0;width:48px;height:48px;background:#111;color:#fff">↑</button></div>',
 "외톨이 줄": '<p style="margin:0;width:100px;font-size:16px;line-height:24px;word-break:keep-all">이름을 부르는 목 소</p>',
}
# 상태끼리 견주는 규칙의 견본: 고르면 넓어져 이웃을 미는 칩
SWAY = "".join(f'<div data-sway style="position:relative;width:475px;display:flex;gap:8px"><button style="border:0;height:48px;padding:0 {p}px">전체</button><button style="border:0;height:48px;padding:0 20px">원고</button></div>' for p in (20, 32))
# 옳은 견본: 규칙이 잘못 잡으면 안 되는 것. 목록 위로 넘어가 잘린 면은 위의 글을 가리지 않는다
OK = {
 "면이 글을 가림": '<div style="display:flex;flex-direction:column"><p style="margin:0;line-height:24px">1장 · 첫 번째 등</p><div style="position:relative;height:96px;overflow:hidden"><div style="position:relative;margin-top:-24px;height:48px;border-radius:16px;background:#eee"></div></div></div>',
}
BADHTML = '<div id="bad" style="position:absolute;left:-3000px;top:0;font:400 15px sans-serif">' + "".join(f'<div data-bad="{k}"><div style="position:relative;width:475px;padding:40px;box-sizing:border-box">{v}</div></div>' for k, v in BAD.items()) + "".join(f'<div data-ok="{k}"><div style="position:relative;width:475px;padding:40px;box-sizing:border-box">{v}</div></div>' for k, v in OK.items()) + SWAY + "</div>"
def scoped(css, names):
    """화면마다 스타일을 가둔다. 한 장에 모아 재면 다른 화면의 같은 이름(.t 따위)이 섞여 없는 어긋남이 나온다. body에 건 것만 모두에 둔다."""
    top = re.findall(r"(?:^|(?<=\}))\s*body\s*\{[^}]*\}", css); rest = css
    for x in top: rest = rest.replace(x, "", 1)
    return "".join(top) + "@scope (" + ",".join(f'[data-name="{n}"],[data-name^="{n}#"]' for n in names) + "){" + rest + "}\n"
def run(P, page=None, only=None, png=None, cols=8, scale=None):
    """scale(1.15 · 1.3 · 1.5 · 1.8 · 2)을 주면 큰 글자로 그려, 읽지 못하게 되는 어긋남만 고른다."""
    P = pathlib.Path(P).resolve(); c = json.loads((P / "canvas.json").read_text()); x = y = rh = n = W = 0; fr = []; css = {}
    for f in c["order"]:
        b = c["boards"][f]
        if (scale and (not b.get("is_interactive") or f.startswith(("big/", "motion/")))) or (page and b["page"] != page) or (only and f[:-8].split("/")[-1] not in only): continue
        c1, ms = bodies(P, f); css.setdefault(c1, []).append(f[:-8])
        for i, m in enumerate(ms):
            if n and n % cols == 0: x = 0; y += rh + 24; rh = 0
            fr.append(f'<div data-name="{f[:-8]}{"#" + str(i) if len(ms) > 1 else ""}" data-board style="position:absolute;left:{x}px;top:{y}px">{m}</div>'); x += b["w"] + 24; rh = max(rh, b["h"]); n += 1; W = max(W, x)
    css = "".join(scoped(k, v) for k, v in css.items()); T = pathlib.Path(tempfile.mkdtemp()); h = T / "v.html"
    h.write_text(f'<!doctype html><meta charset=utf-8><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700&family=Noto+Serif+KR:wght@400;600&display=swap"><style>{css}*{{transition:none!important;animation:none!important}}</style><body style="margin:0;background:#aaa">' + "".join(fr) + BADHTML
      + "<script>window.uiErrors=[];addEventListener('error',e=>uiErrors.push(e.message))</script><script>" + (HERE / "check.js").read_text() + f"\nwindow.report=()=>uiReport({scale or 0})</script>")
    r = subprocess.run([str(tool()), str(h), str(T / "v.png"), str(W), str(y + rh)], capture_output=True, text=True)
    if r.returncode: sys.exit("그리지 못함: " + r.stdout + r.stderr)
    if png: shutil.copy(T / "v.png", png)
    shutil.rmtree(T)
    miss = [l for l in r.stdout.split("\n") if l.startswith("견본 놓침")]
    if miss: sys.exit("검사가 고장 남\n" + "\n".join(miss))
    out = [l for l in r.stdout.split("\n") if l.strip()]
    if scale: out = [l for l in out if l.split(" | ")[1] in ("넘침", "글 넘침", "글 잘림", "글 겹침", "화면 밖", "둥근 면 잘림", "자리 흔들림", "세로 넘침", "여백 먹힘", "메뉴가 덮음")]
    return n, out
def page(f, w, h, png=None):
    """캔버스가 아닌 보통 HTML 화면 하나. 같은 폴더에 잠깐 사본을 두고(그림 · 글꼴 경로 때문에) 재고 지운다."""
    f = pathlib.Path(f).resolve(); t = f.with_name(f".ui-check-{f.stem}.html"); T = pathlib.Path(tempfile.mkdtemp())
    js = "<script>window.uiErrors=[]</script><script>" + (HERE / "check.js").read_text() + "\nwindow.report=()=>{const b=[...document.querySelectorAll('[data-bad]')].filter(e=>!uiCheck(e.firstElementChild,'견본').some(x=>x.split(' | ')[1]===e.dataset.bad)).map(e=>'견본 놓침 | '+e.dataset.bad);document.getElementById('bad').remove();return b.concat(uiCheck(document.body," + json.dumps(f.name) + ")).join('\\n')}</script>"
    try:
        t.write_text(f.read_text() + "<style>*{transition:none!important;animation:none!important}</style>" + BADHTML + js)
        r = subprocess.run([str(tool()), str(t), str(T / "v.png"), str(w), str(h)], capture_output=True, text=True)
    finally: t.unlink(missing_ok=True)
    if r.returncode: sys.exit("그리지 못함: " + r.stdout + r.stderr)
    if png: shutil.copy(T / "v.png", png)
    shutil.rmtree(T); L = [l for l in r.stdout.split("\n") if l.strip()]; miss = [l for l in L if l.startswith("견본 놓침")]
    if miss: sys.exit("검사가 고장 남\n" + "\n".join(miss))
    return 1, L
if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("project"); a.add_argument("--page"); a.add_argument("--only"); a.add_argument("--png"); a.add_argument("--cols", type=int, default=8); a.add_argument("--size", default="1200x900"); a.add_argument("--scale", type=float); a = a.parse_args()
    n, bad = page(a.project, *a.size.split("x"), a.png) if a.project.endswith((".html", ".htm")) else run(a.project, a.page, a.only and a.only.split(","), a.png, a.cols, a.scale and f"{a.scale:g}")
    print("\n".join(bad)); print(f"{n}장 · 어긋남 {len(bad)}곳"); sys.exit(1 if bad else 0)
