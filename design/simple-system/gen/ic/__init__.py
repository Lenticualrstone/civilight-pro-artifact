"""앱 아이콘 시안. 방향 하나 = 파일 하나. 순서는 여기서 정한다. 기본 아이콘(BASE)은 사용자가 고른 「열리는 책」. 몇 개만 볼 때는 IC="bulb quill" python3 …"""
import importlib, os
BASE = "book"
GROUPS = [("기본 아이콘", [BASE]),
          ("전구와 불", ["letter", "bulb", "bulbnib", "match", "candle", "lantern", "window"]),
          ("쓰는 도구", ["pen", "nib", "quill", "inkwell", "blot"]),
          ("책과 세계", ["desk", "moon"]),
          ("글자와 빛", ["mark", "stroke", "dawn", "caret", "quote", "globe"])]
if os.environ.get("IC"): GROUPS = [("고른 것", os.environ["IC"].split())]
ORDER = [k for _, ks in GROUPS for k in ks]
def load(k): return importlib.import_module("ic." + k)
def all(): return [load(k) for k in ORDER]
