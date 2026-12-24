"""앱 아이콘의 틀. 108 × 108 캔버스(안드로이드 적응형 아이콘), 그림은 가운데 지름 66의 원 안에 48–66 크기로.
한 방향의 파일이 주는 것:
  KEY NAME IDEA(뜻 한 줄) NEAR(닮은 것과 피한 방법)
  art(c)  색 있는 그림. c.ink 먹 · c.bg 바탕 · c.mid 중간 회색 · c.L 빛(그러데이션) · c.acc 한 색. 움직일 부분은 <g data-p="이름">으로 묶는다
  mono()  한 색 그림(테마 아이콘). 모두 currentColor. 투명도로 구분하지 않고 틈으로 구분한다"""
import types
from tint import smooth
LIGHT = types.SimpleNamespace(name="흰 바탕", ink="#1F1F22", bg="#FCFCFC", mid="#8C8C92", acc="#5B45C9", hues=smooth(("#35ADE0", "#7A5FF0", "#E564B0", "#FF9F45")))
DARK = types.SimpleNamespace(name="검은 바탕", ink="#F4F4F5", bg="#17171A", mid="#85858C", acc="#B9A9FF", hues=smooth(("#6CCBF2", "#A08BFA", "#F48CCB", "#FFBE7D")))
_n = [0]
def grad(id, hues, x1=26, y1=0, x2=82, y2=0): return f'<linearGradient id="{id}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{i/(len(hues)-1):.3f}" stop-color="{h}"/>' for i, h in enumerate(hues)) + "</linearGradient>"
def colors(t, one=False):
    """빛의 색이 든 색 묶음과 그 정의(defs). one이면 빛을 한 색으로."""
    _n[0] += 1; i = f"il{_n[0]}"; c = types.SimpleNamespace(**vars(t)); c.L = t.acc if one else f"url(#{i})"; c.id = i; return c
def inner(m, t, one=False):
    c = colors(t, one); body = m.art(c); g = getattr(m, "LIGHT_AXIS", (26, 0, 82, 0)); return (f"<defs>{grad(c.id, t.hues, *g)}</defs>" if c.L in body else "") + body
def tile(m, t, size=72, mask="circle", one=False, view=72, line=True):
    """런처가 자른 모습. view = 보이는 캔버스 폭(기기에서는 72)."""
    o = (108 - view) / 2; r = {"circle": "50%", "squircle": "30%", "round": "22%", "none": "0"}[mask]
    return f'<svg data-free aria-hidden="true" width="{size}" height="{size}" viewBox="{o} {o} {view} {view}" style="display: block; flex: none; border-radius: {r}; background: {t.bg}{"; box-shadow: 0 0 0 1px #0000001a" if line and t is LIGHT else "; box-shadow: 0 0 0 1px #ffffff1f" if line else ""}">{inner(m, t, one)}</svg>'
VAR = types.SimpleNamespace(name="", ink="var(--ci)", bg="var(--cb)", mid="var(--cm)", acc="var(--ca)", hues=tuple(f"var(--h{i})" for i in range(len(LIGHT.hues))))   # 밝게 · 어둡게를 따라 바뀌는 색
_v = lambda t: f"--ci:{t.ink};--cb:{t.bg};--cm:{t.mid};--ca:{t.acc};" + "".join(f"--h{i}:{h};" for i, h in enumerate(t.hues))
VCSS = f".cv-light{{{_v(LIGHT)}}}.cv-dark{{{_v(DARK)}}}\n"
def seat(m, size=44):
    """앱 이름 옆의 표식. 바탕 없이 그림만."""
    return f'<span class="seat" aria-hidden="true" style="flex: none; width: {size}px; height: {size}px; display: block"><svg data-free width="{size}" height="{size}" viewBox="18 18 72 72" style="display: block">{inner(m, VAR)}</svg></span>'
def themed(m, fg, bg, size=72, mask="circle", view=72):
    o = (108 - view) / 2; r = {"circle": "50%", "squircle": "30%", "round": "22%", "none": "0"}[mask]
    return f'<svg data-free aria-hidden="true" width="{size}" height="{size}" viewBox="{o} {o} {view} {view}" style="display: block; flex: none; border-radius: {r}; background: {bg}; color: {fg}">{m.mono()}</svg>'
TINT = [("옅은 보라", "#3B2E7E", "#DCD5FA"), ("짙은 초록", "#BFE6CF", "#1D3B2D"), ("모래", "#5A3E12", "#F3DFB8"), ("짙은 파랑", "#C3DBFF", "#152B4D")]
