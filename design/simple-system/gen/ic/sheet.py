"""아이콘 시험지. python3 ic/sheet.py [방향 …] --out 그림.png
한 방향에 한 줄: 큰 그림(안전 원) · 검은 바탕 · 한 색 빛 · 마스크 셋 · 검은 실루엣 · 테마 색 넷 · 48/32/24/16 실제 화소(네 배로 키워 보임) · 흐리게.
크기 검사: 안전 원(지름 66) 밖으로 나가면, 48보다 작으면, 조각 사이의 틈이 5.5보다 좁으면 알린다."""
import sys, pathlib, tempfile, subprocess, argparse
G = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(G), str(G.parents[2] / "tools/ui-check")]
import ic, check as ui; from ic.base import *; from PIL import Image, ImageDraw, ImageFilter; import numpy as np; from scipy import ndimage as nd
a = argparse.ArgumentParser(); a.add_argument("keys", nargs="*"); a.add_argument("--out", required=True); a = a.parse_args()
ms = [ic.load(k) for k in (a.keys or ic.ORDER)]; T = pathlib.Path(tempfile.mkdtemp())
def shot(html, w, h, png):
    p = T / "s.html"; p.write_text(f'<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{background:#fff;font:600 13px Pretendard,sans-serif}}svg{{position:absolute}}</style>{html}<script>window.report=()=>""</script>')
    r = subprocess.run([str(ui.tool()), str(p), str(png), str(w), str(h)], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stdout + r.stderr)
    return Image.open(png).convert("RGB")
at = lambda s, x, y: f'<div style="position:absolute;left:{x}px;top:{y}px">{s}</div>'
RH, W = 232, 1880; h = ""; warn = []
for i, m in enumerate(ms):
    y = i * RH + 16; ring = '<svg width="216" height="216" viewBox="0 0 108 108" style="pointer-events:none"><circle cx="54" cy="54" r="33" fill="none" stroke="#f33" stroke-width=".4"/><circle cx="54" cy="54" r="36" fill="none" stroke="#39f" stroke-width=".4"/></svg>'
    h += at(tile(m, LIGHT, 200, "none", view=100, line=False), 0, y) + at(ring.replace("216", "200").replace("0 0 108 108", "4 4 100 100"), 0, y) + at(tile(m, DARK, 200, "none", view=100), 208, y)
    h += at(tile(m, LIGHT, 96, "circle"), 424, y) + at(tile(m, DARK, 96, "squircle"), 528, y) + at(tile(m, LIGHT, 96, "round", one=True), 424, y + 104) + at(tile(m, DARK, 96, "round", one=True), 528, y + 104)
    h += at(themed(m, "#000", "#fff", 200, "none", 100), 640, y) + "".join(at(themed(m, f, b, 96), 856 + (k % 2) * 104, y + (k // 2) * 104) for k, (_, f, b) in enumerate(TINT))
    h += at(f'<div style="white-space:nowrap">{m.NAME}</div>', 1760, y)
im = shot(h, W, RH * len(ms) + 16, T / "a.png"); sm = Image.new("RGB", (W, RH * len(ms) + 16), "#9a9a9a")   # 작은 크기는 실제 화소로 따로 그려 네 배로 키운다
x = ""; SZ = (48, 32, 24, 16)
for i, m in enumerate(ms):
    for r, f in enumerate((lambda s: tile(m, LIGHT, s, line=False), lambda s: tile(m, DARK, s, line=False), lambda s: themed(m, "#3B2E7E", "#DCD5FA", s))):
        X = 0
        for s_ in SZ: x += at(f(s_), X, i * 160 + r * 52); X += s_ + 4
tiny = shot(x, 160, 160 * len(ms), T / "b.png")
for i, m in enumerate(ms):
    y = i * RH + 16
    for r in range(3):
        c = tiny.crop((0, i * 160 + r * 52, 136, i * 160 + r * 52 + 48)); im.paste(c.resize((136 * 3, 48 * 3), Image.NEAREST).resize((204 * 1, 72)) if 0 else c, (1080, y + r * 56))
    z = Image.new("RGB", (24 + 16 + 4, 24), "#fff"); X = 0
    for r in range(3): im.paste(tiny.crop((88, i * 160 + r * 52, 88 + 44, i * 160 + r * 52 + 24)).resize((264, 144), Image.NEAREST).resize((132 * 2, 72 * 2), Image.NEAREST).crop((0, 0, 264, 144)).resize((198, 108), Image.BOX).crop((0, 0, 198, 72)), (1230, y + r * 74))
    big = im.crop((640, y, 840, y + 200)); im.paste(big.filter(ImageFilter.GaussianBlur(7)), (1450, y))
    im_l = shot(at(themed(m, "#000", "#fff", 864, "none", 108), 0, 0), 864, 864, T / "c.png").convert("L"); bb = im_l.point(lambda v: 255 if v < 128 else 0).getbbox(); px = im_l.load(); u = [v / 8 for v in bb]
    far = max((((X + .5) / 8 - 54) ** 2 + ((Y + .5) / 8 - 54) ** 2) ** .5 for Y in range(bb[1], bb[3], 2) for X in range(bb[0], bb[2], 2) if px[X, Y] < 128)
    area = sum(1 for Y in range(0, 864, 4) for X in range(0, 864, 4) if px[X, Y] < 128) / 216 ** 2 * 108 ** 2 / 4071.5
    lab, n = nd.label(np.array(im_l) < 128); gap = min((nd.distance_transform_edt(lab != k)[(lab > 0) & (lab != k)].min() / 8 for k in range(1, n + 1)), default=99) if n > 1 else 99   # 16화소에서 1화소 = 4.5
    msg = f"{m.KEY:8} {u[2]-u[0]:.1f} × {u[3]-u[1]:.1f}  가운데 어긋남 {(u[0]+u[2])/2-54:+.1f}, {(u[1]+u[3])/2-54:+.1f}  가장 먼 곳 {far:.1f}/33(보이는 원 36)  채움 {area*100:.0f}%  좁은 틈 {"없음" if gap == 99 else f"{gap:.1f}"}"
    bad = [t for t, q in (("안전 원 밖", far > 33.2), ("틈 5.5 미만", gap < 5.4), ("48보다 작음", max(u[2]-u[0], u[3]-u[1]) < 48)) if q]; print(msg, "✗ " + " · ".join(bad) if bad else "✓"); warn += bad
im.save(a.out); print("그림", a.out, im.size); sys.exit(1 if warn else 0)
