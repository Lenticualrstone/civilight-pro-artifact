"""지금 앱의 실제 효과(탐정 모션 시안 `design/detective-motion/gen`)를 그대로 불러온다.

앱 `core/effects`의 AGSL은 이 WebGL 원본을 옮긴 것이라, 2판은 효과를 선 그림으로 흉내 내지 않고 원본 무대를 띄운다.
- 유리 모래시계 · 금 리본(3D 레이마칭 lq3) · 액체 은 순간 · 전환(2D) · 밀랍 봉인 · 아크릴 액자 · 기울기.
- 탐정 모듈도 `base`라는 이름을 쓰므로 sys.modules를 잠시 바꿔 따로 불러온 뒤 되돌린다.
"""
import importlib
import sys
from pathlib import Path

DM = Path(__file__).resolve().parents[2] / "detective-motion" / "gen"
NAMES = ["base", "screens", "credits", "card", "liquid", "liquid3d", "gl", "material", "mkshader", "home",
         "focus", "apply6", "motions", "refs"]
_M = None


_DMODS = {}


class ctx:
    """with ctx() as m: 안에서는 탐정 모듈 이름(base · liquid …)이 탐정 쪽을 가리킨다(함수 안 늦은 import 포함)."""
    def __enter__(self):
        self.saved = {k: sys.modules.pop(k) for k in NAMES if k in sys.modules}
        sys.modules.update(_DMODS)
        sys.path.insert(0, str(DM))
        return {n: importlib.import_module(n) for n in ["gl", "liquid", "liquid3d", "material", "home", "card", "focus", "apply6", "credits", "base"]}

    def __exit__(self, *a):
        sys.path.remove(str(DM))
        for k in NAMES:
            m = sys.modules.pop(k, None)
            if m is not None:
                _DMODS[k] = m
        sys.modules.update(self.saved)


def bundle():
    """(CSS, JS) — 탐정 페이지가 쓰는 효과 묶음 그대로."""
    with ctx() as m:
        g = m["gl"]
        css = g.css() + m["liquid"].css(g.TOK) + m["home"].CSS
        js = g.js() + "\n" + m["material"].js(g.TOK) + "\n" + m["home"].js()
    return css, js


if __name__ == "__main__":
    c, j = bundle()
    print(len(c), len(j))
    import base
    print(base.__file__)
