"""애니메이션 화면 하나를 혼자 만들어 찍는다. 다른 사람의 파일은 건드리지 않는다.
python3 try.py <모듈> [화면 id ...] [--every 250] [--calm] [--dark] [--js 파일] [--out 폴더]
결과: <폴더>/<id>.png(필름: 시연을 처음부터 끝까지 일정한 간격으로) · 콘솔 오류 · 여백 검사 · 시연이 끝난 뒤의 상태"""
import sys, pathlib, json, subprocess, argparse, tempfile, shutil, importlib
G = pathlib.Path(__file__).resolve().parents[1]; R = G.parents[2]; sys.path[:0] = [str(G), str(R / "tools/ui-check")]
a = argparse.ArgumentParser(); a.add_argument("mod"); a.add_argument("ids", nargs="*"); a.add_argument("--every", type=int, default=250); a.add_argument("--max", type=int, default=24000); a.add_argument("--calm", action="store_true"); a.add_argument("--dark", action="store_true"); a.add_argument("--js"); a.add_argument("--out", default=str(pathlib.Path(tempfile.gettempdir()) / "civilight-anim")); a.add_argument("--support", default="")
a = a.parse_args(); import lib, build_checks
pathlib.Path(a.out).mkdir(parents=True, exist_ok=True); out = pathlib.Path(tempfile.mkdtemp(prefix=a.mod + "-", dir=a.out)); P = out / "project"; P.mkdir(); lib.OUT = P   # 매번 새 폴더. 옛 결과는 지우지 않는다
m = importlib.import_module("anim." + a.mod); bs = [b for _, r in m.BOARDS for b in r if not a.ids or b[0].split("/")[1] in a.ids]
sup = pathlib.Path(a.support) if a.support else pathlib.Path(tempfile.gettempdir()) / "civilight-anim" / "support.js"
if not sup.exists(): sys.exit(f"실행기 사본이 없음: {sup}")
for p, t, f, q, (w, h) in bs: lib.page(p, t, w, h, f(), **q)
[((P / x).mkdir(exist_ok=True), shutil.copy(sup, P / x / "support.js")) for x in {b[0].split("/")[0] for b in bs}]; build_checks.html(P); build_checks.space(P)
json.dump({"boards": {f"{b[0]}.dc.html": {"x": 0, "y": 0, "w": b[4][0], "h": b[4][1], "page": "anim", "is_interactive": True} for b in bs}, "order": [f"{b[0]}.dc.html" for b in bs]}, open(P / "canvas.json", "w"))
import check as ui
if shutil.which("node"):   # 찍기 전에 자바스크립트 문법부터
    for b in bs:
        r = subprocess.run(["node", "--check", "-"], input=b[3]["js"].replace("extends DCLogic", ""), capture_output=True, text=True)
        if r.returncode: sys.exit(f"문법 오류 {b[0]}\n{r.stderr[:900]}")
n, bad = ui.run(P); print("여백 검사:", "\n".join(bad) if bad else f"{n}장 0곳")
exe = pathlib.Path(tempfile.gettempdir()) / "civilight-ui-check" / "film"; src = R / "tools/ui-check/film.swift"
if not exe.exists() or exe.stat().st_mtime < src.stat().st_mtime: exe.parent.mkdir(exist_ok=True); subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
from PIL import Image, ImageDraw
bad_ = bool(bad)
def film(b):
    p, t, f, q, (w, h) = b; d = out / p.split("/")[1]; d.mkdir()
    return subprocess.run([str(exe), str(P / f"{p}.dc.html"), str(w), str(h), str(d), str(a.every), str(a.max), ("calm " if a.calm else "") + ("dark" if a.dark else ""), a.js or "", str(R / "tools/ui-check/check.js")], capture_output=True, text=True, timeout=600)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(3) as ex: res = list(ex.map(film, bs))   # 화면마다 따로 도는 프로그램이라 셋씩 함께 찍는다
for (p, t, f, q, (w, h)), r in zip(bs, res):
    d = out / p.split("/")[1]
    print(f"── {p} · {t}\n{r.stdout.strip()}{r.stderr.strip()[-600:]}"); bad_ |= r.returncode != 0
    fs = sorted(d.glob("f*.png"))
    if fs:
        ims = [Image.open(x).convert("RGB") for x in fs]; k = 300 / ims[0].width if w < 600 else 460 / ims[0].width; iw, ih = round(ims[0].width * k), round(ims[0].height * k); c = 6 if w < 600 else 4
        sh = Image.new("RGB", (c * (iw + 8), ((len(ims) + c - 1) // c) * (ih + 8)), "#888"); dr = ImageDraw.Draw(sh)
        for i, im in enumerate(ims): x, y = i % c * (iw + 8), i // c * (ih + 8); sh.paste(im.resize((iw, ih), Image.LANCZOS), (x, y)); dr.rectangle((x, y, x + 46, y + 14), fill="#000"); dr.text((x + 4, y + 2), fs[i].stem[1:].lstrip("0") or "0", fill="#fff")
        sh.save(out / f"{d.name}.png"); print("필름:", out / f"{d.name}.png", f"{len(ims)}장, {a.every}ms 간격 · 낱장 {d}/f*.png")
sys.exit(1 if bad_ else 0)
