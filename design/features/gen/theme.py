"""6. 설정 › 테마 페이지: 구성 컴포넌트 + 세부 화면 3개 (커버 · 커버 글꼴 · 펼침).

이 페이지가 앱의 진짜 라이트/다크 전환 자리다. 밝기 세그먼트와 툴스트립은 같은 state.dark를 쓴다.
테마 카드를 고르면 화면 전체가 그 테마 색으로 바뀐다 (lib의 LIGHT/DARK와 같은 변수 이름의 팔레트).
마크업 안의 [[x]] 는 템플릿 구멍 {{ x }} 로 바뀐다 (f-string 중괄호 충돌을 피하려고).
"""
import json, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from lib import *

OUT = sys.argv[1] if len(sys.argv) > 1 else "project"


def T(s):
    return s.replace("[[", "{{ ").replace("]]", " }}")


# ---------- 테마 값 ----------
# tokens/dist/<id>.theme.json 의 schemes(M3 색 역할)를 lib 변수 이름으로 옮긴 값 (스크립트로 추출, 손으로 옮겨 적지 않음).
# 매핑: bg=background surf=surface sc=surfaceContainer ink=onSurface ink2=onSurfaceVariant line=outlineVariant
#       line2=outline p=primary onP=onPrimary pc=primaryContainer onPc=onPrimaryContainer inv=inverseSurface
#       onInv=inverseOnSurface invP=inversePrimary mark=tertiary glow=effects.<mode>.glow
TOKENS = {
 'lilac': {"light": {"bg": "#f9f9f9", "surf": "#fcfcfc", "sc": "#f0f0f0", "ink": "#202020", "ink2": "#646464", "line": "#d9d9d9", "line2": "#bbbbbb", "p": "#4B3AA6", "onP": "#fcfcfc", "pc": "#F1EEFB", "onPc": "#2E2075", "inv": "#202020", "onInv": "#fcfcfc", "invP": "#C4B8F4", "mark": "#B38C5F", "glow": ["#4B3AA6", "#6B64BE", "#f9f9f9"]}, "dark": {"bg": "#111111", "surf": "#191919", "sc": "#222222", "ink": "#eeeeee", "ink2": "#b4b4b4", "line": "#3a3a3a", "line2": "#606060", "p": "#C4B8F4", "onP": "#1E1A36", "pc": "#251F3D", "onPc": "#E6E0FF", "inv": "#eeeeee", "onInv": "#111111", "invP": "#4B3AA6", "mark": "#D8BC8E", "glow": ["#E6E0FF", "#6B64BE", "#111111"]}, "nav": "inverse", "scene": "inverse", "font": "myeongjo-heading", "ver": "1.0.0",
           "sc2": ("#e8e8e8", "#2a2a2a")},
 'navy': {"light": {"bg": "#F4F2FA", "surf": "#FFFFFF", "sc": "#ECE9F6", "ink": "#0B0D12", "ink2": "#4A5063", "line": "#DDE0E8", "line2": "#C3C8D2", "p": "#1C3A94", "onP": "#FFFFFF", "pc": "#DFE4F8", "onPc": "#031C35", "inv": "#031C35", "onInv": "#EEF0F6", "invP": "#AFC0FF", "mark": "#5E6678", "glow": ["#1C3A94", "#5B4FC7", "#F4F2FA"]}, "dark": {"bg": "#020E1C", "surf": "#031C35", "sc": "#0A2747", "ink": "#EEF0F6", "ink2": "#A9B1C4", "line": "#16304F", "line2": "#3A4A66", "p": "#AFC0FF", "onP": "#031C35", "pc": "#1C3A94", "onPc": "#E6EAFF", "inv": "#E4E9FF", "onInv": "#031C35", "invP": "#1C3A94", "mark": "#B1A6FF", "glow": ["#7F95FF", "#B1A6FF", "#020E1C"]}, "nav": "surface", "scene": "surface", "font": "reading-myeongjo", "ver": "0.4.0"},
 'mono': {"light": {"bg": "#f9f9f9", "surf": "#fcfcfc", "sc": "#f0f0f0", "ink": "#202020", "ink2": "#646464", "line": "#d9d9d9", "line2": "#bbbbbb", "p": "#202020", "onP": "#fcfcfc", "pc": "#e8e8e8", "onPc": "#202020", "inv": "#202020", "onInv": "#fcfcfc", "invP": "#cecece", "mark": "#646464", "glow": ["#202020", "#8d8d8d", "#f0f0f0"]}, "dark": {"bg": "#111111", "surf": "#191919", "sc": "#222222", "ink": "#eeeeee", "ink2": "#b4b4b4", "line": "#3a3a3a", "line2": "#606060", "p": "#eeeeee", "onP": "#111111", "pc": "#2a2a2a", "onPc": "#eeeeee", "inv": "#eeeeee", "onInv": "#111111", "invP": "#606060", "mark": "#b4b4b4", "glow": ["#eeeeee", "#6e6e6e", "#111111"]}, "nav": "surface", "scene": "surface", "font": "reading-myeongjo", "ver": "0.1.0",
          "sc2": ("#e8e8e8", "#2a2a2a")},
 # 시안 A의 예시 테마 팩 「새벽 청자」(THEMES.cel). 토큰 파일은 없다 — 설치 흐름 시연용. 면 배치는 기본(전부 surface).
 'celadon': {"light": {"bg": "#F1F5F3", "surf": "#FFFFFF", "sc": "#E3ECE8", "ink": "#0C1211", "ink2": "#46524F", "line": "#D9E2DF", "line2": "#B9C7C2", "p": "#1F5E57", "onP": "#FFFFFF", "pc": "#D3E8E2", "onPc": "#0F2E2A", "inv": "#0F2E2A", "onInv": "#F1F5F3", "invP": "#8FD3C4", "mark": "#3E8C7F", "glow": ["#1F5E57", "#3E8C7F", "#F1F5F3"]}, "dark": {"bg": "#07110F", "surf": "#0D1F1C", "sc": "#15302B", "ink": "#E9F1EE", "ink2": "#A3B5AF", "line": "#1A322D", "line2": "#355650", "p": "#8FD3C4", "onP": "#06201B", "pc": "#1F5E57", "onPc": "#D7EEE7", "inv": "#D7EEE7", "onInv": "#07110F", "invP": "#1F5E57", "mark": "#9BE0D2", "glow": ["#5FBFAE", "#9BE0D2", "#07110F"]}, "nav": "surface", "scene": "surface", "font": "reading-myeongjo", "ver": "1.0.0"},
}
NAMES = {'lilac': ('라일락 레이븐', '기본 제공'), 'navy': ('시빌라이트 네이비', '기본 제공'),
         'mono': ('먹 흑백', '기본 제공'), 'celadon': ('새벽 청자', '테마 팩 · 방금 설치')}


def _rgb(h):
    h = h.lstrip('#'); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _hex(c):
    return '#' + ''.join(f'{max(0, min(255, round(v))):02x}' for v in c)


def _mix(a, b, t):
    return _hex([x * (1 - t) + y * t for x, y in zip(_rgb(a), _rgb(b))])


def _lum(h):
    def ch(v):
        v /= 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in _rgb(h)); return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)


def palette(k):
    """토큰 → lib 변수 이름. 토큰에 없는 보조값은 파생:
    sc2 = 회색 4단계(흑백 층) 또는 sc에 ink 5% 섞기 · onInv2 = outline · onInvP = 라이트 surface/ink 중 대비 큰 것
    tool = sc2 · toolInk = ink2 · g1/g2 = glow 앞 두 색 · scrim = lib 값."""
    t = TOKENS[k]; out = {}
    for i, m in enumerate(('light', 'dark')):
        c = dict(t[m]); g = c.pop('glow')
        sc2 = t['sc2'][i] if 'sc2' in t else _mix(c['sc'], c['ink'], 0.05)
        cand = (t['light']['surf'], t['light']['ink'])
        onInvP = max(cand, key=lambda x: contrast(x, c['invP']))
        v = dict(bg=c['bg'], surf=c['surf'], sc=c['sc'], sc2=sc2, ink=c['ink'], ink2=c['ink2'], line=c['line'], line2=c['line2'],
                 p=c['p'], onP=c['onP'], pc=c['pc'], onPc=c['onPc'], inv=c['inv'], onInv=c['onInv'], onInv2=c['line2'],
                 invP=c['invP'], onInvP=onInvP, mark=c['mark'], g1=g[0], g2=g[1], scrim=(LIGHT if m == 'light' else DARK)['scrim'],
                 tool=sc2, toolInk=c['ink2'])
        assert set(v) == set(LIGHT), (k, m, set(v) ^ set(LIGHT))
        out[m] = v
    return out


PAL = {k: palette(k) for k in TOKENS}
# 라일락 레이븐은 lib의 기본 팔레트와 같아야 한다 (같은 규칙으로 파생했는지 확인)
for m, ref in (('light', LIGHT), ('dark', DARK)):
    diff = {x: (PAL['lilac'][m][x], ref[x]) for x in ref if PAL['lilac'][m][x].lower() != ref[x].lower()}
    assert not diff, diff

# 대비 검사 (본문 4.5:1)
PAIRS = [('ink', 'bg'), ('ink', 'surf'), ('ink', 'sc'), ('ink2', 'bg'), ('ink2', 'surf'), ('ink2', 'sc'), ('p', 'surf'), ('p', 'bg'),
         ('onP', 'p'), ('onPc', 'pc'), ('onInv', 'inv'), ('onInv2', 'inv'), ('onInvP', 'invP'), ('toolInk', 'tool'), ('ink', 'pc')]
LOW = []
for k in PAL:
    for m in ('light', 'dark'):
        for a, b in PAIRS:
            r = contrast(PAL[k][m][a], PAL[k][m][b])
            if r < 4.5:
                LOW.append(f'{k}.{m} {a}/{b} {r:.2f}')

THEMES_JS = {k: {"name": NAMES[k][0], "src": NAMES[k][1], "ver": TOKENS[k]['ver'], "nav": TOKENS[k]['nav'],
                 "scene": TOKENS[k]['scene'], "font": TOKENS[k]['font'], "def": k == 'lilac',
                 "light": PAL[k]['light'], "dark": PAL[k]['dark']} for k in TOKENS}

# ---------- 글꼴 프리셋 6종 (tokens/fonts/presets) ----------
STACK = {'p': ('프리텐다드', SANS), 'g': ('고딕', SANS), 'm': ('명조', SERIF), 'ms': ('고운바탕', SERIF)}
PRESETS = [  # id, 이름, (ui, heading, body, script, scene)
    ('reading-myeongjo', '읽기 명조', ('p', 'p', 'm', 'p', 'm')),
    ('pretendard', '프리텐다드', ('p', 'p', 'p', 'p', 'p')),
    ('gothic', '고딕', ('g', 'g', 'g', 'g', 'g')),
    ('myeongjo', '명조', ('p', 'm', 'm', 'm', 'm')),
    ('myeongjo-heading', '명조 제목 + 프리텐다드 본문', ('p', 'm', 'p', 'p', 'm')),
    ('batang-body', '고운바탕 본문', ('p', 'm', 'ms', 'ms', 'm')),
]


def roles_line(r):
    _, h, b, s, _ = r
    if len(set(r)) == 1:
        return '모두 ' + STACK[h][0]
    return f'제목 {STACK[h][0]} · 본문 {STACK[b][0]} · 대사 {STACK[s][0]}'


PRESETS_JS = [{"id": i, "name": n, "roles": roles_line(r), "ui": STACK[r[0]][1], "heading": STACK[r[1]][1],
               "body": STACK[r[2]][1], "script": STACK[r[3]][1], "scene": STACK[r[4]][1]} for i, n, r in PRESETS]

# ---------- 공통 JS (renderVals 앞부분) ----------
SHARED_JS = """    const s = this.state;
    const TH = """ + json.dumps(THEMES_JS, ensure_ascii=False) + """;
    const PRE = """ + json.dumps(PRESETS_JS, ensure_ascii=False) + """;
    const pref = (s.sys && d) ? 'system' : (d ? 'dark' : 'light');
    const tk = TH[s.theme] ? s.theme : 'lilac';
    const md = d ? 'dark' : 'light';
    const vars = Object.entries(TH[tk][md]).map(([k, v]) => '--' + k + ':' + v).join(';') + ';';
    const segOn = 'background: var(--pc); color: var(--onPc); font-weight: 600; box-shadow: inset 0 0 0 1.5px var(--p);';
    const segOff = 'background: transparent; color: var(--ink2); font-weight: 500;';
    const pv = (k) => { const c = TH[k][md]; const inv = TH[k].scene === 'inverse';
      return '--tbg:' + c.bg + ';--tsurf:' + c.surf + ';--tink:' + c.ink + ';--tline:' + c.line + ';--tline2:' + c.line2 + ';--tp:' + c.p +
        ';--tscBg:' + (inv ? c.inv : 'transparent') + ';--tscInk:' + (inv ? c.onInv : c.ink) + ';--tscLine:' + (inv ? c.inv : c.line2) + ';'; };
    const order = s.installed ? ['lilac', 'navy', 'mono', 'celadon'] : ['lilac', 'navy', 'mono'];
    const themes = order.map(k => ({ k, name: TH[k].name, src: TH[k].src, pv: pv(k), on: k === tk, pressed: String(k === tk), isDef: !!TH[k].def,
      card: k === tk ? 'box-shadow: inset 0 0 0 2px var(--p);' : 'box-shadow: inset 0 0 0 1px var(--line);',
      nm: k === tk ? 'font-weight: 700;' : 'font-weight: 600;', enter: k === 'celadon' ? 'animation: cvPop .16s ease-out;' : '',
      pick: () => this.setState({ theme: k }) }));
    const navInv = TH[tk].nav === 'inverse';
    const fk = PRE.find(p => p.id === s.font) ? s.font : TH[tk].font;
    const fp = PRE.find(p => p.id === fk);
    const presets = PRE.map(p => ({ ...p, on: p.id === fk, pressed: String(p.id === fk), isThemeDef: p.id === TH[tk].font,
      row: p.id === fk ? 'background: var(--sc); box-shadow: inset 0 0 0 1.5px var(--p);' : 'background: transparent; box-shadow: inset 0 0 0 1px var(--line);',
      nm: p.id === fk ? 'font-weight: 700;' : 'font-weight: 600;',
      bodyFont: 'font-family: ' + p.body + ';',
      pick: () => this.setState({ font: p.id, fk: (s.fk || 0) + 1 }) }));
    const common = { ...base, vars, themes, presets, themeName: TH[tk].name,
      toggleLight: () => this.setState({ dark: false, sys: false }),
      toggleDark: () => this.setState({ dark: true, sys: false }),
      setLight: () => this.setState({ dark: false, sys: false }),
      setDark: () => this.setState({ dark: true, sys: false }),
      setSys: () => this.setState({ dark: true, sys: true }),
      segLight: pref === 'light' ? segOn : segOff, segDark: pref === 'dark' ? segOn : segOff, segSys: pref === 'system' ? segOn : segOff,
      pLight: String(pref === 'light'), pDark: String(pref === 'dark'), pSys: String(pref === 'system'),
      sysOn: pref === 'system', prefLabel: { light: '라이트', dark: '다크', system: '시스템' }[pref],
      prefNote: pref === 'system' ? '기기 설정을 따름 · 지금 다크' : (d ? '어두운 곳에서 쓰기 좋게' : '밝은 곳에서 쓰기 좋게'),
      dockBar: navInv ? 'background: var(--inv); color: var(--onInv2);' : 'background: var(--surf); color: var(--ink2); box-shadow: inset 0 1px 0 var(--line);',
      dockPill: navInv ? 'background: var(--invP); color: var(--onInvP);' : 'background: var(--pc); color: var(--onPc);',
      dockLbl: navInv ? 'color: var(--onInv); font-weight: 600;' : 'color: var(--ink); font-weight: 600;',
      dockNote: navInv ? '독바 = 반대 색 띠' : '독바 = 일반 면 (이 테마의 면 배치)',
      fontName: fp.name, fUi: fp.ui, fHeading: fp.heading, fBody: fp.body, fScript: fp.script, fScene: fp.scene, fRoles: fp.roles,
      fadeA: !((s.fk || 0) % 2), fadeB: !!((s.fk || 0) % 2),
      cePv: pv('celadon'), installLabel: s.installed ? '다시 설치' : '설치',
      sheetOn: !!s.sheet, sheetSrc: s.sheet === 'file' ? '파일 · celadon.cvlx' : (s.url || ''),
      openFile: () => this.setState({ sheet: 'file' }),
      toggleDl: () => { this.toEnd = !s.dl; this.setState({ dl: !s.dl }); },
      dlOn: !!s.dl, dlExpanded: String(!!s.dl), url: s.url || '',
      onUrl: (e) => this.setState({ url: e.target.value }),
      fetchUrl: () => { if ((s.url || '').trim()) this.setState({ sheet: 'url' }); },
      urlKey: (e) => { if (e.key === 'Enter') { e.preventDefault(); if ((s.url || '').trim()) this.setState({ sheet: 'url' }); } },
      closeSheet: () => this.setState({ sheet: null }),
      install: () => { this.toEnd = true; this.setState({ installed: true, sheet: null, dl: false, done: true }); },
      sheetKey: (e) => { if (e.key === 'Escape') this.setState({ sheet: null }); },
      doneOn: !!s.done, packCount: s.installed ? '테마 4개 · 팩 1개 설치' : '테마 3개 · 기본 제공' };
"""
METHODS = """  componentDidUpdate() {
    if (this.toEnd && this.sc) { this.sc.scrollTop = this.sc.scrollHeight; this.toEnd = false; }
  }"""
INIT = {"theme": "lilac", "sys": False, "font": None, "fk": 0, "dl": False, "url": "https://themes.example/celadon.cvlx",
        "sheet": None, "installed": False, "done": False}
INIT_JS = json.dumps(INIT, ensure_ascii=False)
CSS = """sc-for{display: contents}
body *{transition: background-color .2s, color .2s, border-color .2s}
input:focus-visible{outline: 2px solid var(--p); outline-offset: 2px}
input::placeholder{color: var(--ink2)}"""


# ---------- 조각 ----------
def h2(t, top=20):
    return f'<h2 style="margin: {top}px 0 8px; font: 600 13px/1.3 {SANS}; color: var(--ink2)">{t}</h2>'


def topbar(title, sub="", back=True, acts=""):
    b = (f'<button type="button" aria-label="뒤로" style="width: 44px; height: 44px; border: 0; border-radius: 999px; background: transparent; color: var(--ink2); display: grid; place-items: center; flex: none">{ic("back")}</button>' if back else "")
    s = f'<small style="display: block; font: 400 12.5px/1.2 {SANS}; color: var(--ink2)">{sub}</small>' if sub else ""
    return (f'<header style="height: 56px; flex: none; box-sizing: border-box; display: flex; align-items: center; gap: 4px; padding: 0 8px 0 {6 if back else 18}px; background: var(--bg); border-bottom: 1px solid var(--line)">'
            f'{b}<h1 style="margin: 0; flex: 1; min-width: 0; font: 600 18px/1.25 {SANS}; color: var(--ink)">{title}{s}</h1>{acts}</header>')


def seg():
    b = ("border: 0; border-radius: 999px; height: 38px; padding: 0 14px; display: inline-flex; align-items: center; gap: 6px; "
         "font-size: 13.5px; white-space: nowrap; transition: background-color .2s, color .2s, box-shadow .2s")
    items = (("Light", "라이트", "sun"), ("Dark", "다크", "moon"), ("Sys", "시스템", "sys"))
    btns = "".join(f'<button type="button" aria-pressed="[[p{k}]]" onClick="[[set{k}]]" style="{b}; [[seg{k}]]">{ic(i, 16)}{l}</button>' for k, l, i in items)
    return T(f"""<div role="group" aria-label="밝기" style="display: inline-flex; gap: 2px; padding: 3px; border-radius: 999px; background: var(--surf); box-shadow: inset 0 0 0 1px var(--line2)">{btns}</div>
<div role="status" style="display: flex; align-items: center; gap: 6px; margin-top: 8px; font-size: 12.5px; color: var(--ink2)"><sc-if value="[[sysOn]]" hint-placeholder-val="[[false]]"><span style="display: flex; color: var(--p)">{ic('sys', 14)}</span></sc-if>[[prefNote]]</div>""")


PREVIEW = """<div aria-hidden="true" style="[[t.pv]] height: {h}px; box-sizing: border-box; border-radius: 10px; padding: 8px; display: flex; flex-direction: column; gap: 5px; background: var(--tbg); box-shadow: inset 0 0 0 1px var(--tline)">
  <span style="display: flex; align-items: center; height: 13px; padding: 0 6px; border-radius: 2px; background: var(--tscBg); box-shadow: inset 0 1px 0 var(--tscLine), inset 0 -1px 0 var(--tscLine)"><span style="display: block; height: 4px; width: 58%; border-radius: 2px; background: var(--tscInk); opacity: .85"></span></span>
  <span style="display: flex; gap: 5px; align-items: center"><span style="width: 14px; height: 14px; flex: none; border-radius: 50%; background: var(--tsurf); box-shadow: inset 0 0 0 1.5px var(--tp)"></span><span style="display: block; height: 6px; width: 52%; border-radius: 3px; background: var(--tink); opacity: .75"></span></span>
  <span style="display: block; height: 6px; width: 78%; margin-left: 19px; border-radius: 3px; background: var(--tink); opacity: .35"></span>
  <span style="display: block; height: 12px; margin-left: 19px; border: 1px dashed var(--tline2); border-radius: 6px"></span>
  <span style="display: block; margin-top: auto; height: 10px; width: 38%; border-radius: 999px; background: var(--tp)"></span>
</div>"""


def tcards(cols=2, h=92, count=3):
    prev = PREVIEW.format(h=h)
    return T(f"""<div role="group" aria-label="테마" style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 10px">
<sc-for list="[[themes]]" as="t" hint-placeholder-count="{count}">
  <button type="button" aria-pressed="[[t.pressed]]" onClick="[[t.pick]]" style="border: 0; text-align: left; padding: 8px 8px 10px; border-radius: 16px; background: var(--surf); display: flex; flex-direction: column; transition: box-shadow .2s, background-color .2s, color .2s; [[t.card]] [[t.enter]]">
    {prev}
    <span style="display: flex; align-items: center; gap: 4px; margin-top: 8px; font-size: 13.5px; line-height: 1.3; color: var(--ink); [[t.nm]]"><span style="flex: 1; min-width: 0">[[t.name]]</span><sc-if value="[[t.on]]" hint-placeholder-val="[[false]]"><span style="display: flex; color: var(--p)">{ic('check', 18, 2.4)}</span></sc-if></span>
    <span style="display: flex; align-items: center; gap: 6px; margin-top: 2px; font-size: 11.5px; color: var(--ink2)"><sc-if value="[[t.isDef]]" hint-placeholder-val="[[false]]"><span style="padding: 1px 7px; border-radius: 999px; background: var(--sc); color: var(--ink); font-weight: 600">기본</span></sc-if>[[t.src]]</span>
  </button>
</sc-for></div>""")


def font_rows(compact=False, cols=1):
    sample = '' if compact else '<span style="display: block; margin-top: 3px; font-size: 14.5px; line-height: 1.5; color: var(--ink); [[f.bodyFont]]">안개해를 건너는 유일한 길잡이.</span>'
    return T(f"""<div role="group" aria-label="글꼴 프리셋" style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 6px">
<sc-for list="[[presets]]" as="f" hint-placeholder-count="6">
  <button type="button" aria-pressed="[[f.pressed]]" onClick="[[f.pick]]" style="border: 0; width: 100%; min-height: 48px; text-align: left; display: flex; align-items: center; gap: 10px; padding: {8 if compact else 10}px 12px; border-radius: 12px; transition: box-shadow .2s, background-color .2s, color .2s; [[f.row]]">
    <span style="flex: 1; min-width: 0">
      <span style="display: flex; align-items: center; gap: 6px; font-size: 13.5px; color: var(--ink); [[f.nm]]">[[f.name]]<sc-if value="[[f.isThemeDef]]" hint-placeholder-val="[[false]]"><span style="padding: 1px 7px; border-radius: 999px; background: transparent; box-shadow: inset 0 0 0 1px var(--line2); color: var(--ink2); font-size: 11px; font-weight: 600">테마 기본</span></sc-if></span>
      {sample}
      <span style="display: block; margin-top: 2px; font-size: 11.5px; line-height: 1.4; color: var(--ink2)">[[f.roles]]</span>
    </span>
    <sc-if value="[[f.on]]" hint-placeholder-val="[[false]]"><span style="display: flex; flex: none; color: var(--p)">{ic('check', 20, 2.4)}</span></sc-if>
  </button>
</sc-for></div>""")


BTN = "height: 44px; padding: 0 18px; border-radius: 999px; border: 0; display: inline-flex; align-items: center; gap: 8px; font-size: 14px; font-weight: 600; white-space: nowrap"
B_FILL = BTN + "; background: var(--p); color: var(--onP)"
B_TONAL = BTN + "; background: var(--pc); color: var(--onPc)"
B_GHOST = BTN + "; background: transparent; color: var(--p); box-shadow: inset 0 0 0 1px var(--line2)"
DATA_NOTE = "테마 팩에는 색·모양·글꼴 데이터만 들어 있습니다. 실행 코드는 받지 않습니다."


def plugin_block(live=True):
    """테마 추가: 파일에서 불러오기 · 다운로드 → 주소 입력 → 받기 → 설치 확인 시트."""
    if not live:
        return f'<div style="display: flex; gap: 8px; flex-wrap: wrap"><button type="button" style="{B_TONAL}">{ic("up", 18)}파일에서 불러오기</button><button type="button" style="{B_GHOST}">{ic("down", 18)}다운로드</button></div>'
    return T(f"""<div style="display: flex; gap: 8px; flex-wrap: wrap">
  <button type="button" onClick="[[openFile]]" style="{B_TONAL}">{ic('up', 18)}파일에서 불러오기</button>
  <button type="button" aria-expanded="[[dlExpanded]]" onClick="[[toggleDl]]" style="{B_GHOST}">{ic('down', 18)}다운로드</button>
</div>
<sc-if value="[[dlOn]]" hint-placeholder-val="[[false]]">
  <div style="margin-top: 12px; display: flex; flex-direction: column; gap: 6px; animation: cvUp .2s ease-out">
    <span aria-hidden="true" style="font-size: 12.5px; color: var(--ink2)">테마 팩 주소 (.cvlx 또는 .json)</span>
    <div style="display: flex; gap: 8px">
      <input type="url" inputMode="url" aria-label="테마 팩 주소" placeholder="https://…/theme.cvlx" value="[[url]]" onChange="[[onUrl]]" onKeyDown="[[urlKey]]" style="flex: 1; min-width: 0; height: 44px; box-sizing: border-box; border-radius: 12px; border: 1px solid var(--line2); background: var(--surf); color: var(--ink); font-size: 14px; padding: 0 12px">
      <button type="button" onClick="[[fetchUrl]]" style="{B_FILL}; padding: 0 16px">받기</button>
    </div>
  </div>
</sc-if>
<sc-if value="[[doneOn]]" hint-placeholder-val="[[false]]">
  <div role="status" style="margin-top: 12px; display: flex; align-items: center; gap: 8px; font-size: 13px; color: var(--ink); animation: cvFade .2s ease-out"><span style="display: flex; color: var(--p)">{ic('check', 18, 2.4)}</span>새벽 청자를 설치했습니다. 위 목록에서 고르세요.</div>
</sc-if>""")


SHEET_ROWS = [("라이트", "대응", True), ("다크", "대응", True), ("글꼴 프리셋", "읽기 명조", False), ("버전", "1.0.0", False)]


def sheet_inner(live=True):
    rows = "".join(
        f'<div style="display: flex; align-items: center; gap: 8px; padding: 9px 0; border-bottom: 1px solid var(--line); font-size: 13.5px">'
        f'<span style="flex: 1; color: var(--ink2)">{a}</span>'
        f'{"<span style=\"display: flex; color: var(--p)\">" + ic("check", 16, 2.4) + "</span>" if ok else ""}<span style="color: var(--ink); font-weight: 600">{b}</span></div>'
        for a, b, ok in SHEET_ROWS)
    src = "[[sheetSrc]]" if live else "https://themes.example/celadon.cvlx"
    prev = PREVIEW.replace("[[t.pv]]", "[[cePv]]").format(h=92).replace("padding: 8px;", "padding: 7px; width: 72px; flex: none;")
    cancel = 'onClick="[[closeSheet]]" ' if live else ''
    inst = 'onClick="[[install]]" ' if live else ''
    lbl = "[[installLabel]]" if live else "설치"
    return T(f"""<span aria-hidden="true" style="display: block; width: 36px; height: 4px; border-radius: 2px; background: var(--line2); margin: 0 auto 14px"></span>
  <div style="display: flex; gap: 12px; align-items: center">
    {prev}
    <div style="min-width: 0"><div style="font-size: 12px; color: var(--ink2)">테마 팩 설치</div><h2 style="margin: 2px 0 0; font: 700 19px/1.3 {SERIF}; color: var(--ink)">새벽 청자</h2><div style="font-size: 12px; color: var(--ink2); word-break: break-all">{src}</div></div>
  </div>
  <div style="margin-top: 10px">{rows}</div>
  <p style="margin: 12px 0 0; display: flex; gap: 8px; font-size: 12.5px; line-height: 1.55; color: var(--ink2)"><span style="display: flex; flex: none; padding-top: 1px">{ic('lock', 16)}</span>데이터 전용 플러그인 — 색·모양·글꼴만 담겨 있고 실행 코드는 없습니다.</p>
  <div style="display: flex; gap: 8px; margin-top: 16px">
    <button type="button" {cancel}style="{B_GHOST}; flex: 1; justify-content: center">취소</button>
    <button type="button" {inst}style="{B_FILL}; flex: 1; justify-content: center">{lbl}</button>
  </div>""")


def sheet_overlay(dialog_style):
    return T(f"""<sc-if value="[[sheetOn]]" hint-placeholder-val="[[false]]">
  <button type="button" aria-label="설치 시트 닫기" onClick="[[closeSheet]]" style="position: absolute; inset: 0; border: 0; padding: 0; background: var(--scrim); animation: cvFade .2s ease-out"></button>
  <div role="dialog" aria-modal="true" aria-label="테마 팩 설치 확인" onKeyDown="[[sheetKey]]" style="position: absolute; box-sizing: border-box; background: var(--surf); box-shadow: 0 -6px 24px rgba(0,0,0,.14); animation: cvUp .2s ease-out; {dialog_style}">
  {sheet_inner()}
  </div>
</sc-if>""")


DOCK_ITEMS = (("home", "홈"), ("lib", "라이브러리"), ("arch", "아카이브"), ("set", "설정"))


def dock():
    its = []
    for i, l in DOCK_ITEMS:
        on = i == "set"
        pill = "width: 56px; height: 30px; border-radius: 999px; display: grid; place-items: center"
        its.append(f'<button type="button" {"aria-current=\"page\" " if on else ""}style="border: 0; background: transparent; color: inherit; display: flex; flex-direction: column; align-items: center; gap: 3px; min-width: 64px; padding: 4px 0 0; font-size: 12px; {"[[dockLbl]]" if on else ""}">'
                   f'<span style="{pill}; {"[[dockPill]]" if on else ""}">{ic(i)}</span>{l}</button>')
    return T(f'<nav aria-label="독바" style="flex: none; display: flex; justify-content: space-around; padding: 8px 8px 14px; [[dockBar]]">{"".join(its)}</nav>')


def root(W, H, hint, inner, extra=""):
    return T(f"""<div style="[[vars]] width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg); transition: background .2s, color .2s{extra}">
{toolstrip(hint)}
{inner}
</div>""")


def cell(title, roles, inner, span=1):
    return f"""<section style="grid-column: span {span}; background: var(--bg); border: 1px solid var(--line); border-radius: 16px; padding: 16px; display: flex; flex-direction: column; gap: 12px">
  <div><h3 style="margin: 0; font: 700 14px/1.3 {SANS}; color: var(--ink)">{title}</h3><div style="font-size: 11.5px; color: var(--ink2); margin-top: 3px">{roles}</div></div>
  {inner}
</section>"""


def cap(t):
    return f'<div style="font-size: 11px; color: var(--ink2)">{t}</div>'


LOGIC_END = "    return common;"


# ================= 1) 구성 컴포넌트 시트 =================
def sheet():
    W, H = 1280, 1280
    fsel = PRESETS[4]; fnorm = PRESETS[0]

    def frow(p, on, tag=False, sample=True):
        _, n, r = p
        return (f'<div style="display: flex; align-items: center; gap: 10px; padding: 10px 12px; border-radius: 12px; '
                f'{"background: var(--sc); box-shadow: inset 0 0 0 1.5px var(--p)" if on else "box-shadow: inset 0 0 0 1px var(--line)"}">'
                f'<span style="flex: 1; min-width: 0"><span style="display: flex; align-items: center; gap: 6px; font-size: 13.5px; font-weight: {700 if on else 600}; color: var(--ink)">{n}'
                f'{"<span style=\"padding: 1px 7px; border-radius: 999px; background: transparent; box-shadow: inset 0 0 0 1px var(--line2); color: var(--ink2); font-size: 11px; font-weight: 600\">테마 기본</span>" if tag else ""}</span>'
                f'<span style="display: block; margin-top: 3px; font: 400 14.5px/1.5 {STACK[r[2]][1]}; color: var(--ink)">안개해를 건너는 유일한 길잡이.</span>'
                f'<span style="display: block; margin-top: 2px; font-size: 11.5px; color: var(--ink2)">{roles_line(r)}</span></span>'
                f'{"<span style=\"display: flex; color: var(--p)\">" + ic("check", 20, 2.4) + "</span>" if on else ""}</div>')

    def lrow(icn, t, sub, on=False):
        return (f'<div style="display: flex; align-items: center; gap: 12px; min-height: 56px; padding: 6px 12px; border-radius: 14px; {"background: var(--pc); color: var(--onPc)" if on else "color: var(--ink)"}">'
                f'<span style="display: flex; color: {"var(--onPc)" if on else "var(--ink2)"}">{ic(icn)}</span>'
                f'<span style="flex: 1; min-width: 0"><span style="display: block; font-size: 14.5px; font-weight: {600 if on else 500}">{t}</span>'
                f'<span style="display: block; font-size: 12px; color: {"var(--onPc)" if on else "var(--ink2)"}">{sub}</span></span>{ic("chevr", 18)}</div>')

    input_st = ("flex: 1; min-width: 0; height: 44px; box-sizing: border-box; border-radius: 12px; background: var(--surf); "
                "font-size: 14px; display: flex; align-items: center; padding: 0 12px")
    cells = [
        cell("테마 카드 · 선택 / 기본", "surface 카드 · 선택 = primary 2dp 테두리 + 체크 + 굵게 · 미리보기는 그 테마의 색 (하드코딩 예외) · 눌러 보면 시트 전체가 바뀜",
             tcards(cols=3, h=104) + cap("미리보기 맨 위 띠 = 장면 블록. 라일락 레이븐만 반대 색 띠, 네이비·먹 흑백은 위아래 선 (각 테마의 면 배치)"), span=2),
        cell("밝기 세그먼트", "surface 트랙 + outline · 선택 = primaryContainer + primary 테두리 · 시스템 = 기기 설정을 따름",
             seg() + cap("이 페이지가 앱의 라이트/다크 전환 자리. 위 시안 도구 띠와 같은 상태를 쓴다. 색은 0.2초에 걸쳐 바뀜")),
        cell("글꼴 프리셋 행", "이름 · 견본 문장(그 프리셋의 본문 글꼴) · 역할 요약 · 선택 = surfaceContainer + primary 테두리 + 체크",
             frow(fsel, True, tag=True) + frow(fnorm, False) +
             cap("‘테마 기본’ = 지금 테마가 정한 프리셋. 견본 글꼴은 미리보기 대체 글꼴(Noto Sans KR / Noto Serif KR)")),
        cell("테마 추가 버튼 · 주소 입력란", "불러오기 = primaryContainer(tonal) · 다운로드 = 테두리 버튼 · 받기 = primary · 입력란 = surface + outline",
             plugin_block(live=False) +
             f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12.5px; color: var(--ink2)">테마 팩 주소 (.cvlx 또는 .json) · 입력 중</span>'
             f'<div style="display: flex; gap: 8px"><span style="{input_st}; border: 1px solid var(--line2); outline: 2px solid var(--p); outline-offset: 2px; color: var(--ink)">https://themes.example/celadon.cvlx</span><span style="{B_FILL}; padding: 0 16px">받기</span></div></div>' +
             f'<p style="margin: 0; font-size: 12.5px; line-height: 1.55; color: var(--ink2)">{DATA_NOTE}</p>'),
        cell("설치 확인 시트", "surface 시트 · 위로 올라옴 0.2초 · 이름·버전·라이트/다크 대응·출처 · 설치 = primary",
             f'<div style="background: var(--surf); border-radius: 24px; padding: 10px 18px 18px; box-shadow: 0 6px 24px rgba(0,0,0,.10); border: 1px solid var(--line)">{sheet_inner(live=False)}</div>'),
        cell("설정 목록 행", "펼친 화면의 왼쪽 목록 · 일반 면 · 선택 = primaryContainer",
             lrow("palette", "테마", "라일락 레이븐 · 라이트", True) + lrow("font", "글꼴", "명조 제목 + 프리텐다드 본문") + lrow("zip", "플러그인", "테마 3개 · 기본 제공")),
        cell("독바 · 반대 색 띠", "커버 하단 · inverseSurface 띠 · 선택 = inversePrimary 알약 · 띠 위에 금색 표식 없음",
             T('<div style="border-radius: 14px; overflow: hidden">') + dock() + '</div>' +
             T(cap("[[dockNote]] — 테마의 면 배치(surfaceMap.navigation)를 따른다"))),
        cell("설치 결과", "알림은 일반 면 위의 한 줄 · 성공 = primary 체크 · 거부 = 회색 x와 이유",
             f'<div style="display: flex; align-items: center; gap: 8px; font-size: 13px"><span style="display: flex; color: var(--p)">{ic("check", 18, 2.4)}</span>새벽 청자를 설치했습니다.</div>'
             f'<div style="display: flex; align-items: center; gap: 8px; font-size: 13px"><span style="display: flex; color: var(--ink2)">{ic("x", 18, 2.2)}</span>다크가 없는 테마 팩이라 설치하지 않았습니다.</div>'
             + cap("라이트와 다크가 모두 있어야 설치된다. 깨진 팩은 거부하고 지금 테마를 유지")),
    ]
    inner = f"""<div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 18px; background: var(--surf); flex: 1">
  <div><h1 style="margin: 0; font: 700 26px/1.25 {SERIF}">설정 › 테마 · 구성 컴포넌트</h1>
  <p style="margin: 6px 0 0; font-size: 13.5px; color: var(--ink2)">테마·밝기·글꼴 프리셋을 고르고, 테마 팩(.cvlx)을 파일이나 주소로 더한다. 테마 팩은 데이터만 담는다.</p></div>
  <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; align-items: start">
{chr(10).join(cells)}
  </div>
</div>"""
    body = root(W, H, "구성 컴포넌트 · 테마 카드와 밝기 세그먼트를 눌러 보기 (시트 전체 색이 바뀜)", inner)
    write(OUT, "theme/Components.dc.html", page("설정 › 테마 · 구성 컴포넌트", W, H + 48, body, SHARED_JS + LOGIC_END,
                                                 extra_css=CSS, state_init=INIT_JS, methods=METHODS))
    return W, H + 48


# ================= 2) 커버 · 동작하는 설정 › 테마 =================
def cover():
    W, H = 380, 820
    inner = T(f"""<div style="height: {H}px; display: flex; flex-direction: column; position: relative; overflow: hidden">
  {topbar("테마", "설정")}
  <main ref="[[scrollRef]]" style="flex: 1; overflow-y: auto; padding: 4px 16px 24px">
    {h2("밝기", 14)}
    {seg()}
    {h2("테마")}
    {tcards(cols=2, h=92)}
    {h2("글꼴")}
    <button type="button" style="width: 100%; border: 0; text-align: left; display: flex; align-items: center; gap: 12px; min-height: 56px; padding: 6px 12px; border-radius: 14px; background: var(--surf); box-shadow: inset 0 0 0 1px var(--line); color: var(--ink)">
      <span style="display: flex; color: var(--ink2)">{ic('font')}</span><span style="flex: 1; min-width: 0"><span style="display: block; font-size: 14.5px; font-weight: 500">글꼴 프리셋</span><span style="display: block; font-size: 12px; color: var(--ink2)">[[fontName]]</span></span><span style="display: flex; color: var(--ink2)">{ic('chevr', 18)}</span></button>
    {h2("테마 추가")}
    {plugin_block()}
    <p style="margin: 14px 0 0; font-size: 12.5px; line-height: 1.55; color: var(--ink2)">{DATA_NOTE} 라이트와 다크가 모두 있어야 설치됩니다.</p>
  </main>
  {dock()}
  {sheet_overlay("left: 0; right: 0; bottom: 0; border-radius: 24px 24px 0 0; padding: 10px 18px 20px")}
</div>""")
    body = root(W, H, "밝기 · 테마 카드를 눌러 화면 전체 바꾸기 · 다운로드 → 받기 → 설치", inner)
    logic = SHARED_JS + "    return { ...common, scrollRef: (el) => { this.sc = el; } };"
    write(OUT, "theme/Cover.dc.html", page("설정 › 테마 · 커버 화면", W, H + 48, body, logic, extra_css=CSS, state_init=INIT_JS, methods=METHODS))
    return W, H + 48


# ================= 3) 커버 · 글꼴 프리셋 고르기 =================
def sample_block():
    return T(f"""<div style="display: flex; flex-direction: column; gap: 10px; animation: cvFade .2s ease-out">
  <div style="display: flex; gap: 10px; align-items: baseline; padding: 9px 12px; background: var(--inv); color: var(--onInv); border-radius: 4px">
    <span style="font: 600 11px/1.4 {SANS}; color: var(--onInv2)">S#1</span><span style="font-size: 14.5px; font-weight: 600; line-height: 1.7; font-family: [[fScene]]">밤. 등대선 「여름별」의 갑판.</span></div>
  <div style="display: flex; gap: 10px"><span aria-hidden="true" style="flex: none; width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center; background: var(--surf); box-shadow: inset 0 0 0 1.5px var(--line2); font: 700 13px/1 {SERIF}">무</span>
    <div style="min-width: 0"><div style="font-weight: 700; font-size: 13px">무진</div><div style="font-size: 14.5px; line-height: 1.6; font-family: [[fScript]]">안개해에선 대답하지 마라. 저건 사람이 아니라 잔향이야.</div></div></div>
  <div style="border-top: 1px solid var(--line); padding-top: 10px">
    <div style="font-size: 17px; font-weight: 700; line-height: 1.3; font-family: [[fHeading]]">유리등</div>
    <div style="font-size: 12px; color: var(--ink2); margin-top: 2px">용어 · 기억을 태우는 등</div>
    <p style="margin: 6px 0 0; font-size: 14.5px; line-height: 1.8; font-family: [[fBody]]">안개해를 건너는 유일한 길잡이. 불이 밝을수록 등지기는 무언가를 하나씩 잊는다.</p></div>
</div>""")


def cover_fonts():
    W, H = 380, 820
    inner = T(f"""<div style="height: {H}px; display: flex; flex-direction: column; position: relative; overflow: hidden">
  {topbar("글꼴", "설정 › 테마")}
  <section aria-label="미리보기" style="flex: none; margin: 12px 16px 0; background: var(--surf); border: 1px solid var(--line); border-radius: 16px; padding: 12px">
      <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 10px"><span style="flex: 1; font-size: 12.5px; font-weight: 600; color: var(--ink2)">미리보기 · [[fontName]]</span><span style="padding: 2px 8px; border-radius: 999px; background: var(--sc); color: var(--ink2); font-size: 11px">미리보기 대체 글꼴</span></div>
      <sc-if value="[[fadeA]]" hint-placeholder-val="[[true]]">{sample_block()}</sc-if>
      <sc-if value="[[fadeB]]" hint-placeholder-val="[[false]]">{sample_block()}</sc-if>
  </section>
  <main style="flex: 1; overflow-y: auto; padding: 0 16px 20px">
    {h2("글꼴 프리셋", 16)}
    {font_rows(compact=False)}
    <p style="margin: 12px 0 0; font-size: 12px; line-height: 1.55; color: var(--ink2)">버튼·탭 같은 UI 글자는 작은 크기에서도 읽히도록 프리텐다드로 둡니다. 미리보기는 프리텐다드·고딕 → Noto Sans KR, 명조·고운바탕 → Noto Serif KR로 대신 보여 줍니다.</p>
  </main>
  {dock()}
</div>""")
    body = root(W, H, "글꼴 프리셋을 눌러 위쪽 견본(장면·대사·위키 본문) 글꼴 바꾸기", inner)
    write(OUT, "theme/CoverFonts.dc.html", page("설정 › 테마 · 커버 글꼴 프리셋", W, H + 48, body, SHARED_JS + LOGIC_END, extra_css=CSS, state_init=INIT_JS, methods=METHODS))
    return W, H + 48


# ================= 4) 펼친 화면 · Expanded =================
def expanded():
    W, H = 880, 800
    rail_items = "".join(
        f'<button type="button" {"aria-current=\"page\" " if i == "set" else ""}style="border: 0; background: transparent; width: 72px; display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 4px 0 6px; font-size: 11.5px; color: {"var(--ink); font-weight: 600" if i == "set" else "var(--ink2)"}">'
        f'<span style="width: 52px; height: 30px; border-radius: 999px; display: grid; place-items: center; {"background: var(--pc); color: var(--onPc)" if i == "set" else ""}">{ic(i)}</span>{l}</button>'
        for i, l in DOCK_ITEMS[:3])
    set_btn = (f'<button type="button" aria-current="page" style="border: 0; background: transparent; width: 72px; display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 4px 0 6px; font-size: 11.5px; color: var(--ink); font-weight: 600">'
               f'<span style="width: 52px; height: 30px; border-radius: 999px; display: grid; place-items: center; background: var(--pc); color: var(--onPc)">{ic("set")}</span>설정</button>')
    rows = (("theme", "palette", "테마", "[[listTheme]]"), ("font", "font", "글꼴", "[[fontName]]"), ("plug", "zip", "플러그인", "[[packCount]]"))
    lrows = "".join(
        f'<button type="button" aria-current="[[cur_{k}]]" onClick="[[go_{k}]]" style="width: 100%; border: 0; text-align: left; display: flex; align-items: center; gap: 12px; min-height: 56px; padding: 6px 12px; border-radius: 14px; transition: background-color .2s, color .2s; [[row_{k}]]">'
        f'<span style="display: flex; [[ico_{k}]]">{ic(icn)}</span><span style="flex: 1; min-width: 0"><span style="display: block; font-size: 14.5px">{t}</span>'
        f'<span style="display: block; font-size: 12px; [[sub_{k}]]">{sub}</span></span></button>'
        for k, icn, t, sub in rows)
    inner = T(f"""<div style="height: {H}px; display: flex; min-height: 0; position: relative; overflow: hidden">
  <nav aria-label="사이드 패널" style="width: 84px; flex: none; box-sizing: border-box; border-right: 1px solid var(--line); display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 10px 6px 14px; background: var(--bg)">
    <button type="button" aria-label="사이드 패널 펼치기" style="width: 44px; height: 44px; border: 0; border-radius: 999px; background: transparent; color: var(--ink2); display: grid; place-items: center; margin-bottom: 8px">{ic('menu')}</button>
    {rail_items}
    <span style="flex: 1"></span>
    {set_btn}
  </nav>
  <nav aria-label="설정 목록" style="width: 250px; flex: none; box-sizing: border-box; border-right: 1px solid var(--line); display: flex; flex-direction: column; background: var(--bg)">
    {topbar("설정", "", False)}
    <div style="padding: 10px; display: flex; flex-direction: column; gap: 4px">{lrows}</div>
  </nav>
  <div style="flex: 1; min-width: 0; display: flex; flex-direction: column">
    {topbar("설정 › 테마", "", False)}
    <main ref="[[scrollRef]]" style="flex: 1; overflow-y: auto; position: relative; padding: 4px 24px 28px">
      <section ref="[[ref_theme]]">
        {h2("밝기", 16)}
        {seg()}
        {h2("테마")}
        {tcards(cols=3, h=100)}
      </section>
      <section ref="[[ref_font]]">
        {h2("글꼴 프리셋", 24)}
        {font_rows(compact=True, cols=2)}
      </section>
      <section ref="[[ref_plug]]">
        {h2("테마 추가", 24)}
        {plugin_block(live=False)}
        <p style="margin: 14px 0 0; font-size: 12.5px; line-height: 1.55; color: var(--ink2)">{DATA_NOTE} 라이트와 다크가 모두 있어야 설치됩니다.</p>
      </section>
    </main>
  </div>
</div>""")
    logic = SHARED_JS + """    const sec = 'theme';  // 오른쪽은 한 페이지(설정 › 테마). 글꼴·플러그인 행은 그 구역으로 스크롤만 한다
    const out = { ...common, scrollRef: (el) => { this.sc = el; },
      listTheme: TH[tk].name + ' · ' + common.prefLabel };
    for (const k of ['theme', 'font', 'plug']) {
      const on = sec === k;
      out['cur_' + k] = on ? 'true' : 'false';
      out['row_' + k] = on ? 'background: var(--pc); color: var(--onPc); font-weight: 600;' : 'background: transparent; color: var(--ink); font-weight: 500;';
      out['ico_' + k] = on ? 'color: var(--onPc);' : 'color: var(--ink2);';
      out['sub_' + k] = on ? 'color: var(--onPc); font-weight: 400;' : 'color: var(--ink2); font-weight: 400;';
      out['ref_' + k] = (el) => { this['sec_' + k] = el; };
      out['go_' + k] = () => { const el = this['sec_' + k]; if (el && this.sc) this.sc.scrollTo({ top: k === 'theme' ? 0 : el.offsetTop - 8, behavior: 'smooth' }); };
    }
    return out;"""
    body = root(W, H, "펼친 화면 (Expanded 880×800) · 밝기 · 테마 카드 · 글꼴 프리셋 눌러 보기", inner)
    write(OUT, "theme/Expanded.dc.html", page("설정 › 테마 · 펼친 화면", W, H + 48, body, logic, extra_css=CSS, state_init=INIT_JS, methods=METHODS))
    return W, H + 48


if __name__ == "__main__":
    res = {"Components": sheet(), "Cover": cover(), "CoverFonts": cover_fonts(), "Expanded": expanded()}
    print(json.dumps(res))
    if LOW:
        print("대비 4.5 미만:", *LOW, sep="\n  ")
