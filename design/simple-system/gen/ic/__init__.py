"""앱 아이콘 시안. 방향 하나 = 파일 하나. 순서는 여기서 정한다."""
import importlib
ORDER = ["mark", "stroke", "dawn", "quote", "para", "caret", "globe"]
def load(k): return importlib.import_module("ic." + k)
def all(): return [load(k) for k in ORDER]
