#!/usr/bin/env python3
"""테마 모듈 병합 · 검증 · 미리보기 생성기 (의존성 없음, Python 3.9+)

사용:
    python3 tools/theme/build.py            # 모든 테마 병합·검증 → tokens/dist/
    python3 tools/theme/build.py lilac-raven  # 특정 테마만

입력:
    tokens/themes/<id>/theme.json   모듈형 테마 (extends + modules)
    tokens/themes/<id>.json         단일 파일 테마 (예전 형식, 그대로 허용)
출력:
    tokens/dist/<id>.theme.json     앱·플러그인(.cvlx)이 읽는 병합본 (참조 해석 완료)
    tokens/dist/preview.html        모든 테마의 라이트/다크 미리보기
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
THEMES = ROOT / "tokens" / "themes"
DIST = ROOT / "tokens" / "dist"

REQUIRED_ROLES = [
    "primary", "onPrimary", "primaryContainer", "onPrimaryContainer",
    "secondary", "onSecondary", "tertiary", "onTertiary",
    "background", "onBackground", "surface", "surfaceContainer",
    "onSurface", "onSurfaceVariant", "outline", "outlineVariant",
]
# (글자, 바탕, 최소 대비). 4.5 = WCAG AA 본문
CONTRAST_PAIRS = [
    ("onPrimary", "primary", 4.5),
    ("onPrimaryContainer", "primaryContainer", 4.5),
    ("onSecondary", "secondary", 4.5),
    ("onTertiary", "tertiary", 4.5),
    ("onBackground", "background", 4.5),
    ("onSurface", "surface", 4.5),
    ("onSurface", "surfaceContainer", 4.5),
    ("onSurfaceVariant", "surface", 4.5),
    ("primary", "surface", 3.0),  # 아이콘·강조선
]
FONT_ROLES = ["ui", "heading", "body", "script", "scene"]
FONT_CATALOG = ROOT / "tokens" / "fonts" / "catalog.json"
HEX = re.compile(r"^#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?$")
REF = re.compile(r"^\{([A-Za-z0-9_.\-]+)\}$")


class ThemeError(Exception):
    pass


def deep_merge(a: dict, b: dict) -> dict:
    out = dict(a)
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict) and "$value" not in v:
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_json(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ThemeError(f"{p.relative_to(ROOT)}: JSON 오류 {e}") from e


def load_theme(theme_id: str, seen: tuple = ()) -> dict:
    if theme_id in seen:
        raise ThemeError(f"extends 순환: {' → '.join(seen + (theme_id,))}")
    folder = THEMES / theme_id
    flat = THEMES / f"{theme_id}.json"
    if (folder / "theme.json").exists():
        manifest = load_json(folder / "theme.json")
        merged: dict = {}
        if manifest.get("extends"):
            merged = load_theme(manifest["extends"], seen + (theme_id,))
            merged.pop("abstract", None)
        for name, rel in manifest.get("modules", {}).items():
            # "@fonts/presets/x.json" 처럼 @로 시작하면 tokens/ 기준 공용 모듈
            mp = (ROOT / "tokens" / rel[1:]) if rel.startswith("@") else folder / rel
            if not mp.exists():
                raise ThemeError(f"{theme_id}: 모듈 '{name}' 파일 없음 ({rel})")
            merged = deep_merge(merged, load_json(mp))
        head = {k: v for k, v in manifest.items() if k not in ("modules", "extends")}
        return deep_merge(merged, head)
    if flat.exists():
        # 단일 파일 테마는 _base(모양·글꼴)를 자동으로 물려받는다
        base = load_theme("_base", seen + (theme_id,))
        base.pop("abstract", None)
        base.pop("plugin", None)
        return deep_merge(base, load_json(flat))
    raise ThemeError(f"테마 '{theme_id}'를 찾을 수 없음")


def lookup(tree: dict, path: str):
    node = tree
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            raise ThemeError(f"참조 '{{{path}}}'를 찾을 수 없음")
        node = node[part]
    return node["$value"] if isinstance(node, dict) and "$value" in node else node


def resolve(value, tree: dict, stack: tuple = ()):
    if isinstance(value, str):
        m = REF.match(value)
        if not m:
            return value
        path = m.group(1)
        if path in stack:
            raise ThemeError(f"참조 순환: {' → '.join(stack + (path,))}")
        return resolve(lookup(tree, path), tree, stack + (path,))
    if isinstance(value, list):
        return [resolve(v, tree, stack) for v in value]
    if isinstance(value, dict):
        return {k: resolve(v, tree, stack) for k, v in value.items()}
    return value


def luminance(hex_: str) -> float:
    r, g, b = (int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def role(scheme: dict, name: str) -> str:
    v = scheme.get(name)
    return v["$value"] if isinstance(v, dict) else v


def validate(theme_id: str, t: dict) -> tuple[list, list]:
    errors, warnings = [], []
    plugin = t.get("plugin", {})
    if not plugin.get("id"):
        errors.append("plugin.id 없음")
    if not plugin.get("name"):
        errors.append("plugin.name 없음")
    schemes = t.get("schemes", {})
    for mode in ("light", "dark"):
        s = schemes.get(mode)
        if not s:
            errors.append(f"schemes.{mode} 없음 (모든 테마는 라이트·다크 둘 다 필요)")
            continue
        for r in REQUIRED_ROLES:
            v = role(s, r)
            if v is None:
                errors.append(f"{mode}.{r} 없음")
            elif not isinstance(v, str) or not HEX.match(v):
                errors.append(f"{mode}.{r} 값이 hex가 아님: {v!r}")
        for fg, bg, need in CONTRAST_PAIRS:
            a, b = role(s, fg), role(s, bg)
            if not (isinstance(a, str) and isinstance(b, str) and HEX.match(a) and HEX.match(b)):
                continue
            c = contrast(a[:7], b[:7])
            msg = f"{mode}: {fg} on {bg} 대비 {c:.2f} (기준 {need})"
            if c < min(need, 3.0):
                errors.append(msg)
            elif c < need:
                warnings.append(msg)
    # 글꼴: 역할 5개가 모두 있고, 첫 글꼴은 카탈로그에 있어야 한다
    catalog = load_json(FONT_CATALOG)
    known = {f["family"] for f in catalog["fonts"].values()} | set(catalog["generic"])
    roles = t.get("typography", {}).get("roles", {})
    for r in FONT_ROLES:
        v = roles.get(r)
        stack = v.get("$value") if isinstance(v, dict) else v
        if not isinstance(stack, list) or not stack:
            errors.append(f"typography.roles.{r} 없음 (글꼴 프리셋을 modules에 넣었는지 확인)")
            continue
        if stack[0] not in known:
            errors.append(f"typography.roles.{r}: '{stack[0]}'는 tokens/fonts/catalog.json에 없음")
        for fam in stack[1:]:
            if fam not in known:
                warnings.append(f"typography.roles.{r}: 대체 글꼴 '{fam}'가 카탈로그에 없음")
    return errors, warnings


def discover() -> list[str]:
    ids = []
    for p in sorted(THEMES.iterdir()):
        if p.is_dir() and (p / "theme.json").exists():
            if not load_json(p / "theme.json").get("abstract"):
                ids.append(p.name)
        elif p.suffix == ".json":
            ids.append(p.stem)
    return ids


# ---------- 미리보기 ----------

def font_css(stack) -> str:
    return ",".join(f if f in ("sans-serif", "serif", "monospace") else f"'{f}'" for f in stack)


def css_vars(scheme: dict, effects: dict, typo: dict | None = None) -> str:
    out = [f"--{k}:{role(scheme, k)}" for k in REQUIRED_ROLES]
    for r, v in (typo or {}).get("roles", {}).items():
        out.append(f"--f-{r}:{font_css(v['$value'] if isinstance(v, dict) else v)}")
    glow = (effects.get("glow") or {}).get("$value")
    orn = (effects.get("ornament") or {}).get("$value")
    if isinstance(glow, list):
        out.append(f"--glow:linear-gradient(120deg,{','.join(glow)})")
    out.append(f"--ornament:{orn if isinstance(orn, str) else role(scheme, 'outlineVariant')}")
    return ";".join(out)


def panel(t: dict, mode: str) -> str:
    """확정 시안 A(조용한 잉크)의 모양 언어로 그린다: 색보다 모양으로 블록 구분, 상시 광택 없음."""
    s = t["schemes"][mode]
    fx = t.get("effects", {}).get(mode, {})
    swatches = "".join(
        f'<span class="sw" style="background:{role(s, r)}" title="{r} {role(s, r)}"></span>'
        for r in ("primary", "secondary", "tertiary", "background", "surface", "surfaceContainer", "outline", "outlineVariant")
    )
    return f"""
<div class="panel" style="{css_vars(s, fx, t.get('typography'))}">
  <div class="mode">{'라이트' if mode == 'light' else '다크'} · 글꼴: {html.escape(t.get('fontPreset', {}).get('name', '-'))}</div>
  <div class="card">
    <div class="cardhead"><div class="mono">에</div><div><div class="title">에델 로웰</div>
      <div class="sub">인물 · 「밤까마귀」</div></div></div>
    <div class="orn"></div>
    <div class="info"><span>소속</span><b>회색 등불 사무소</b><span>나이</span><b>24</b></div>
    <p class="body">비가 그치지 않는 항구 도시의 탐정. 등불이 꺼지기 전에 사건을 끝내는 것을 원칙으로 삼는다.</p>
  </div>
  <div class="blk scene"><span class="k">S#3</span>비 내리는 밤, 시계탑 아래</div>
  <div class="blk dlg"><div class="av">에</div><div><div class="nm">에델</div>
    <div>등불이 꺼지기 전에 이야기를 끝내죠.</div></div></div>
  <div class="blk dir">낮게, 지팡이 끝으로 바닥을 두 번 두드린다.</div>
  <div class="composer"><div class="speaker">에</div>
    <div class="modes"><span class="on">대사</span><span>지침</span><span>장면</span></div>
    <div class="send">↑</div></div>
  <div class="moment"><span class="glowbar"></span><small>순간 효과(화자 전환·저장, 0.9초)</small></div>
  <div class="sws">{swatches}</div>
</div>"""


PREVIEW_CSS = """
body{margin:0;font-family:Pretendard,system-ui,sans-serif;background:#8a8a90;color:#111}
.fonts{background:#fff;margin:0 16px;border-radius:16px;padding:12px 16px}
.fonts div{display:grid;grid-template-columns:200px 1fr;gap:12px;padding:6px 0;border-bottom:1px solid #eee;align-items:baseline}
.fonts small{color:#666}
h2{font-size:15px;margin:24px 16px 8px;color:#fff}
.row{display:flex;flex-wrap:wrap;gap:12px;padding:0 16px}
.panel{width:340px;background:var(--background);color:var(--onBackground);border-radius:20px;padding:16px;
  display:flex;flex-direction:column;gap:8px;box-sizing:border-box;font-family:var(--f-ui)}
.mode{font-size:12px;color:var(--onSurfaceVariant)}
.card{background:var(--surface);color:var(--onSurface);border-radius:16px;padding:12px 14px;border:1px solid var(--outlineVariant)}
.cardhead{display:flex;gap:12px;align-items:center}
.mono{width:40px;height:50px;border-radius:10px;display:grid;place-items:center;background:var(--surfaceContainer);
  color:var(--secondary);font:600 20px/1 var(--f-scene)}
.title{font:700 17px/1.2 var(--f-heading);color:var(--secondary)}.sub{font-size:12px;color:var(--onSurfaceVariant)}
.orn{height:1px;background:var(--ornament);margin:10px 0}
.info{display:grid;grid-template-columns:auto 1fr;gap:4px 10px;font-size:13px}
.info span{color:var(--onSurfaceVariant)}
.body{font:400 14px/1.8 var(--f-body);margin:8px 0 0}
.blk{font-size:14px;line-height:1.55}
.scene{display:flex;gap:10px;padding:9px 2px;border-top:1px solid var(--outline);border-bottom:1px solid var(--outline);
  font:600 14px/1.6 var(--f-scene);color:var(--secondary)}
.scene .k{font:600 11px/2 var(--f-ui);color:var(--onSurfaceVariant)}
.dlg{display:flex;gap:10px;padding:4px 0;font-family:var(--f-script)}
.av{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--surface);
  box-shadow:inset 0 0 0 1.5px var(--primary);color:var(--secondary);font:600 14px/1 var(--f-scene)}
.nm{font-weight:700;font-size:13px;color:var(--onSurface)}
.dir{margin-left:44px;padding:8px 12px;border:1px dashed var(--outline);border-radius:14px;
  color:var(--onSurfaceVariant);font:13px/1.5 var(--f-script)}
.composer{display:flex;align-items:center;gap:8px;background:var(--surface);border:1px solid var(--outline);border-radius:999px;padding:5px}
.speaker{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:var(--surface);
  box-shadow:inset 0 0 0 1.5px var(--primary);color:var(--secondary);font:600 13px/1 var(--f-scene)}
.modes{display:flex;gap:2px;flex:1}.modes span{font-size:12px;padding:5px 10px;border-radius:999px;color:var(--onSurfaceVariant)}
.modes .on{background:var(--primaryContainer);color:var(--onPrimaryContainer);font-weight:600}
.send{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:var(--primary);color:var(--onPrimary);font-weight:700}
.moment{display:flex;align-items:center;gap:8px}.moment small{font-size:11px;color:var(--onSurfaceVariant)}
.glowbar{width:72px;height:4px;border-radius:999px;background:var(--glow,var(--primary))}
.sws{display:flex;gap:4px}.sw{width:28px;height:18px;border-radius:5px;border:1px solid rgba(127,127,127,.4)}
"""


FONT_LINKS = (
    "<link rel='stylesheet' href='https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css'>"
    "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Google+Sans+Flex:wght@400;700&family=Gowun+Batang:wght@400;700"
    "&family=Nanum+Gothic:wght@400;700&family=Nanum+Myeongjo:wght@400;700"
    "&family=Noto+Sans+KR:wght@400;700&family=Noto+Serif+KR:wght@400;700&display=swap'>"
)
SAMPLE = "밤까마귀는 등불이 꺼지기 전에 돌아온다. Detective 0123"


def font_specimen() -> str:
    catalog = load_json(FONT_CATALOG)
    rows = []
    for f in catalog["fonts"].values():
        rows.append(f"<div><small>{html.escape(f['nameKo'])} · {html.escape(f['license'].split(' ')[0])}</small>"
                    f"<span style=\"font-family:'{f['family']}'\">{SAMPLE}</span></div>")
    return "<h2>글꼴 카탈로그 (tokens/fonts/catalog.json)</h2><div class='fonts'>" + "".join(rows) + "</div>"


def preview(themes: dict) -> str:
    body = [font_specimen()]
    for tid, t in themes.items():
        name = t["plugin"]["name"]
        label = name.get("ko", tid) if isinstance(name, dict) else str(name)
        body.append(f"<h2>{html.escape(label)} <small>({tid})</small></h2><div class='row'>"
                    + panel(t, "light") + panel(t, "dark") + "</div>")
    return ("<!DOCTYPE html><html lang='ko'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>Civilight Pro 테마 미리보기</title>" + FONT_LINKS +
            f"<style>{PREVIEW_CSS}</style></head><body>{''.join(body)}<div style='height:24px'></div></body></html>")


def main(argv: list[str]) -> int:
    ids = argv or discover()
    DIST.mkdir(parents=True, exist_ok=True)
    built, failed = {}, False
    for tid in ids:
        try:
            raw = load_theme(tid)
            t = resolve(raw, raw)
            t.pop("abstract", None)
            errors, warnings = validate(tid, t)
        except ThemeError as e:
            errors, warnings = [str(e)], []
        for w in warnings:
            print(f"  경고 [{tid}] {w}")
        if errors:
            failed = True
            for e in errors:
                print(f"  오류 [{tid}] {e}")
            print(f"✗ {tid}")
            continue
        t["format"] = "civilight-theme/2"
        (DIST / f"{tid}.theme.json").write_text(json.dumps(t, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        built[tid] = t
        print(f"✓ {tid} → tokens/dist/{tid}.theme.json")
    if built and not argv:
        (DIST / "preview.html").write_text(preview(built), encoding="utf-8")
        print("✓ 미리보기 → tokens/dist/preview.html")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
