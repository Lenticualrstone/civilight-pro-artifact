"""빛을 화면에 놓는 자리. 움직이는 화면은 lux.js를 그대로 싣고, 멈춘 화면은 같은 코드를 node로 돌려 만든 그림을 쓴다(식이 두 벌로 갈라지지 않게).
만든 그림은 lux_stills.json에 남겨, 값이 그대로면 다시 셈하지 않는다."""
import hashlib, json, pathlib, subprocess
D = pathlib.Path(__file__).parent; rd = lambda f: (D / f).read_text()
JS = rd("lux.js").replace("/*FIELD*/", rd("lux_field.js"))
KEY = hashlib.sha1((JS + rd("lux_still.js")).encode()).hexdigest()[:10]; F = D / "lux_stills.json"
_C = json.loads(F.read_text()) if F.exists() else {}; _C = _C if _C.get("key") == KEY else {"key": KEY}; _used = {"key"}
def still(**o):
    """값 하나의 그림 (주소, 그림의 높이)."""
    k = json.dumps(o, sort_keys=True); _used.add(k)
    if k not in _C: _C[k] = json.loads(subprocess.run(["node", str(D / "lux_still.js")], input=json.dumps([o]), capture_output=True, text=True, check=True).stdout)[0]
    return _C[k]["uri"], _C[k]["h"]
def tag(W, H, dk, y0=0, z=1, cls="", at="left: 0; bottom: 0", **o):
    """그림 한 장을 <img>로. z = 줄여 그리는 배율."""
    u, h = still(W=W, H=H, dk=int(dk), **({"y0": y0} if y0 else {}), **o); return f'<img alt="" class="lm {cls}" src="{u}" style="position: absolute; {at}; width: {W*z:g}px; height: {h*z:g}px">'
def ink(pal=0):
    """글이 놓이는 자리에 닿는 빛의 화소들(lux_ink.js)."""
    r = subprocess.run(["node", str(D / "lux_ink.js"), str(pal)], capture_output=True, text=True, check=True).stdout; return json.loads(r)
def memo(name, dep, f):
    """값이 그대로면 다시 셈하지 않는다."""
    k = name + hashlib.sha1((rd("lux_ink.js") + json.dumps(dep)).encode()).hexdigest()[:10]; _used.add(k)
    if k not in _C: _C[k] = f()
    return _C[k]
def save(): F.write_text(json.dumps({k: v for k, v in _C.items() if k in _used}, ensure_ascii=False, indent=0) + "\n")   # 다 만든 뒤 build.py가 부름
