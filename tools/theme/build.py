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
    "inverseSurface", "inverseOnSurface", "inversePrimary",
]
SURFACE_PARTS = ["topBar", "navigation", "sceneBlock", "infoboxHeader", "card", "composer"]
SURFACE_VALUES = {"surface", "container", "inverse", "glass", "glassInverse"}
MODE_LABEL = {"light": "라이트", "dark": "다크", "mixed": "혼합"}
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
    ("inverseOnSurface", "inverseSurface", 4.5),
    ("inversePrimary", "inverseSurface", 3.0),
    ("accent", "surface", 3.0),  # 강조(선택 역할 — 없으면 건너뜀): 링크 · 각주 번호 · 화자 링
    ("onAccent", "accent", 4.5),
    # 탐정 강조 역할(2026-12-08) — 없는 테마는 건너뜀
    ("link", "surface", 4.5),
    ("link", "linkContainer", 4.5),
    ("subtle", "surface", 4.5),
    ("subtle", "subtleContainer", 4.5),
    ("meta", "surface", 4.5),
    ("meta", "background", 4.5),
    ("tertiary", "surface", 4.5),
    ("tertiary", "markContainer", 4.5),
    ("markLine", "surface", 3.0),
    ("accent", "accentContainer", 4.5),
    ("glow", "surface", 3.0),
    ("accentOnBand", "inverseSurface", 4.5),
    ("linkOnBand", "inverseSurface", 4.5),
    ("markOnBand", "inverseSurface", 4.5),
    ("subtleOnBand", "inverseSurface", 4.5),
    ("inverseOnSurface", "bandSelection", 4.5),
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


def rgba(hex_: str) -> tuple:
    a = int(hex_[7:9], 16) / 255 if len(hex_) == 9 else 1.0
    return tuple(int(hex_[i:i + 2], 16) for i in (1, 3, 5)) + (a,)


def over(top: str, bottom: str) -> str:
    """반투명 색(top)을 불투명 색(bottom) 위에 얹은 결과."""
    r1, g1, b1, a = rgba(top)
    r2, g2, b2, _ = rgba(bottom)
    mix = lambda x, y: round(x * a + y * (1 - a))
    return "#%02X%02X%02X" % (mix(r1, r2), mix(g1, g2), mix(b1, b2))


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
    modes = t.get("modes", ["light", "dark"])
    if sorted(modes) != ["dark", "light"]:
        if t.get("plugin", {}).get("experimental"):
            warnings.append(f"실험 테마: 모드 {modes} — 라이트·다크 대응 없음")
        else:
            errors.append(f"모드 {modes}: 라이트·다크 둘 다 필요 (실험 테마는 plugin.experimental=true)")
    for mode in modes:
        s = schemes.get(mode)
        if not s:
            errors.append(f"schemes.{mode} 없음")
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
    # 면 배치: 부분마다 surface | container | inverse
    smap = t.get("surfaceMap", {})
    for mode in modes:
        fx = t.get("effects", {}).get(mode, {})
        sc = schemes.get(mode, {})
        for part in SURFACE_PARTS:
            v = smap.get(mode, {}).get(part)
            v = v.get("$value") if isinstance(v, dict) else v
            if v not in SURFACE_VALUES:
                errors.append(f"surfaceMap.{mode}.{part} 값이 {sorted(SURFACE_VALUES)} 중 하나가 아님: {v!r}")
                continue
            if v in ("glass", "glassInverse"):
                g = (fx.get(v) or {}).get("$value")
                bd = (fx.get("backdrop") or {}).get("$value")
                if not isinstance(g, dict) or not all(k in g for k in ("tint", "border", "blur")):
                    errors.append(f"{mode}.{part}={v}: effects.{mode}.{v}에 tint·border·blur 필요")
                    continue
                if not isinstance(bd, dict) or "base" not in bd or "art" not in bd:
                    errors.append(f"{mode}.{part}={v}: effects.{mode}.backdrop(base, art) 필요")
                    continue
                text = role(sc, "onSurface" if v == "glass" else "inverseOnSurface")
                worst = min(contrast(text[:7], over(g["tint"], bd[k])) for k in ("base", "art"))
                msg = f"{mode}: {part} 글래스 위 글자 대비 {worst:.2f} (배경 최악 기준, 4.5)"
                if worst < 3.0:
                    errors.append(msg)
                elif worst < 4.5:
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
    for key, pre in (("glass", "g"), ("glassInverse", "gi")):
        g = (effects.get(key) or {}).get("$value")
        if isinstance(g, dict):
            out += [f"--{pre}-tint:{g['tint']}", f"--{pre}-border:{g['border']}", f"--{pre}-blur:{g['blur']}"]
    glow = (effects.get("glow") or {}).get("$value")
    orn = (effects.get("ornament") or {}).get("$value")
    if isinstance(glow, list):
        out.append(f"--glow:linear-gradient(120deg,{','.join(glow)})")
    out.append(f"--ornament:{orn if isinstance(orn, str) else role(scheme, 'outlineVariant')}")
    return ";".join(out)


def part_cls(t: dict, mode: str, part: str) -> str:
    v = t.get("surfaceMap", {}).get(mode, {}).get(part)
    v = v.get("$value") if isinstance(v, dict) else v
    return {"inverse": "inv", "container": "ctr", "glass": "gls", "glassInverse": "inv glsi"}.get(v, "srf")


def panel(t: dict, mode: str) -> str:
    """확정 시안 A(조용한 잉크)의 모양 언어로 그린다: 색보다 모양으로 블록 구분, 상시 광택 없음."""
    s = t["schemes"][mode]
    fx = t.get("effects", {}).get(mode, {})
    swatches = "".join(
        f'<span class="sw" style="background:{role(s, r)}" title="{r} {role(s, r)}"></span>'
        for r in ("primary", "secondary", "tertiary", "background", "surface", "surfaceContainer", "outline", "outlineVariant", "inverseSurface")
    )
    pc = lambda part: part_cls(t, mode, part)
    bd = (fx.get("backdrop") or {}).get("$value")
    backdrop = ""
    if isinstance(bd, dict):
        sh = bd.get("shapes", [])
        pos = ["18% 22%", "78% 30%", "45% 78%", "88% 85%"]
        grads = ",".join(f"radial-gradient(circle at {pos[i % 4]},{c} 0,transparent 48%)" for i, c in enumerate(sh))
        backdrop = (f'<div class="bd" style="background:{bd["base"]}"><div class="art" style="height:{bd.get("artHeight", "55%")};'
                    f'background:{grads + "," if grads else ""}{bd["art"]};border-color:{bd.get("frame", "transparent")}"></div></div>')
    return f"""
<div class="panel" style="{css_vars(s, fx, t.get('typography'))}">{backdrop}
  <div class="topbar {pc('topBar')}"><span class="tt">유리등 항로</span><span class="acc">편집</span></div>
  <div class="mode{' gls chip' if backdrop else ''}">{MODE_LABEL.get(mode, mode)} · 글꼴: {html.escape(t.get('fontPreset', {}).get('name', '-'))}</div>
  <div class="card {pc('card')}">
    <div class="cardhead {pc('infoboxHeader')}"><div class="mono">에</div><div><div class="title">에델 로웰</div>
      <div class="sub">인물 · 「밤까마귀」</div></div><span class="mark" title="tertiary: 표식">★</span></div>
    <div class="orn"></div>
    <div class="info"><span>소속</span><b>회색 등불 사무소</b><span>나이</span><b>24</b></div>
    <p class="body">비가 그치지 않는 항구 도시의 탐정. 등불이 꺼지기 전에 사건을 끝내는 것을 원칙으로 삼는다.<sup class="fn" title="primary: 각주 링크">1</sup></p>
  </div>
  <div class="blk scene {pc('sceneBlock')}"><span class="k">S#3</span>비 내리는 밤, 시계탑 아래</div>
  <div class="blk dlg"><div class="av">에</div><div><div class="nm">에델</div>
    <div>등불이 꺼지기 전에 이야기를 끝내죠.</div></div></div>
  <div class="blk dir">낮게, 지팡이 끝으로 바닥을 두 번 두드린다.</div>
  <div class="composer {pc('composer')}"><div class="speaker">에</div>
    <div class="modes"><span class="on">대사</span><span>지침</span><span>장면</span></div>
    <div class="send">↑</div></div>
  <div class="dock {pc('navigation')}"><span class="on">홈</span><span>라이브러리</span><span>아카이브</span><span>설정</span></div>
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
.cardhead .mark{margin-left:auto;color:var(--tertiary);font-size:18px}
.fn{color:var(--primary);font:700 11px/1 var(--f-ui);margin-left:2px}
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
.topbar{display:flex;justify-content:space-between;align-items:center;margin:-16px -16px 2px;padding:12px 16px;
  border-radius:20px 20px 0 0;border-bottom:1px solid var(--outlineVariant);font-weight:700;color:var(--secondary)}
.topbar .acc{font-size:12px;font-weight:600;color:var(--primary)}
.cardhead.inv,.cardhead.ctr{margin:-12px -14px 0;padding:12px 14px;border-radius:15px 15px 0 0}
.cardhead.inv .title{color:var(--inverseOnSurface)}.cardhead.inv .sub{color:var(--inverseOnSurface);opacity:.72}
.cardhead.inv .mono{background:transparent;color:var(--inverseOnSurface);box-shadow:inset 0 0 0 1px var(--inverseOnSurface)}
.scene.inv{border:0;border-radius:4px;padding:9px 12px;color:var(--inverseOnSurface)}
.scene.inv .k{color:var(--inverseOnSurface);opacity:.7}
.dock{display:flex;justify-content:space-around;border-radius:16px;padding:6px;font-size:12px;border:1px solid var(--outlineVariant);color:var(--onSurfaceVariant)}
.dock span{padding:6px 10px;border-radius:999px}.dock .on{background:var(--primaryContainer);color:var(--onPrimaryContainer);font-weight:600}
.dock.inv,.topbar.inv{border-color:transparent}
.dock.inv{color:var(--inverseOnSurface)}.dock.inv .on{background:var(--inversePrimary);color:var(--inverseSurface)}
.topbar.inv .tt{color:var(--inverseOnSurface)}.topbar.inv .acc{color:var(--inversePrimary)}
.inv{background:var(--inverseSurface);color:var(--inverseOnSurface)}
.ctr{background:var(--surfaceContainer)}.srf{background:var(--surface)}
.topbar.srf{background:transparent}
.panel{position:relative;overflow:hidden}.panel>*:not(.bd){position:relative;z-index:1}
.bd{position:absolute;inset:0;z-index:0}
.bd .art{position:absolute;left:10px;right:10px;top:10px;border:1px solid;border-radius:6px}
.gls,.glsi{backdrop-filter:blur(var(--g-blur)) saturate(1.15);-webkit-backdrop-filter:blur(var(--g-blur)) saturate(1.15)}
.gls{background:var(--g-tint)!important;border:1px solid var(--g-border)!important;color:var(--onSurface)}
.glsi{background:var(--gi-tint)!important;border:1px solid var(--gi-border)!important;
  backdrop-filter:blur(var(--gi-blur)) saturate(1.15);-webkit-backdrop-filter:blur(var(--gi-blur)) saturate(1.15)}
.card.gls .cardhead.inv{background:var(--inverseSurface)}
.composer.inv{color:var(--inverseOnSurface)}.composer.inv .modes span{color:var(--inverseOnSurface);opacity:.75}
.composer.inv .modes .on{background:var(--inversePrimary);color:var(--inverseSurface);opacity:1}
.composer.inv .speaker{background:transparent;color:var(--inverseOnSurface);box-shadow:inset 0 0 0 1.5px var(--inversePrimary)}
.composer.inv .send{background:var(--inversePrimary);color:var(--inverseSurface)}
.card.inv .title,.card.inv b,.card.inv .body{color:var(--inverseOnSurface)}
.card.inv .info span,.card.inv .sub{color:var(--inverseOnSurface);opacity:.7}
.mode.chip{align-self:flex-start;padding:3px 10px;border-radius:999px;color:var(--onSurface)}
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
    for tid, t in sorted(themes.items(), key=lambda kv: not kv[1].get("plugin", {}).get("default")):
        name = t["plugin"]["name"]
        label = name.get("ko", tid) if isinstance(name, dict) else str(name)
        if t.get("plugin", {}).get("default"):
            label += " · 기본"
        body.append(f"<h2>{html.escape(label)} <small>({tid})</small></h2><div class='row'>"
                    + "".join(panel(t, m) for m in t.get("modes", ["light", "dark"])) + "</div>")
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
        defaults = [tid for tid, t in built.items() if t.get("plugin", {}).get("default")]
        if len(defaults) != 1:
            print(f"  오류 기본 테마(plugin.default=true)는 정확히 하나여야 함: {defaults}")
            return 1
        index = {"default": defaults[0], "themes": [
            {"id": tid, "pluginId": t["plugin"]["id"], "name": t["plugin"]["name"], "modes": t.get("modes", ["light", "dark"])}
            for tid, t in built.items()]}
        (DIST / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"✓ 목록 → tokens/dist/index.json (기본: {defaults[0]})")
        (DIST / "preview.html").write_text(preview(built), encoding="utf-8")
        print("✓ 미리보기 → tokens/dist/preview.html")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
