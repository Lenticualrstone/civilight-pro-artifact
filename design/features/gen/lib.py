"""기능별 시안 캔버스 공통 조각. 각 페이지 생성기가 import 한다.

규칙 요약 (모든 페이지 공통)
- 색: 라일락 레이븐(기본 테마) 토큰. 모든 색은 CSS 변수 var(--x)로만 쓴다. 루트에 style="{{vars}}".
- 라이트/다크: 보드 맨 위 '시안 도구' 띠(기기 밖)의 라이트/다크 버튼 + data-props 'dark' 트윅.
- 반대 색 띠: 장면 블록·사이드 패널 두 곳만 var(--inv)/var(--onInv), 그 위 강조는 var(--invP). (2026-12-08 시안 10부터 띠 위 금 글자 허용 — 원본 그림처럼.)
- 모션: 정의된 것만, 반복 애니메이션 금지, prefers-reduced-motion이면 끔.
"""
import json, re
from pathlib import Path

LIGHT = dict(bg="#f9f9f9", surf="#fcfcfc", sc="#f0f0f0", sc2="#e8e8e8", ink="#202020", ink2="#646464",
             line="#d9d9d9", line2="#bbbbbb", p="#4B3AA6", onP="#fcfcfc", pc="#F1EEFB", onPc="#2E2075",
             inv="#202020", onInv="#fcfcfc", onInv2="#bbbbbb", invP="#C4B8F4", onInvP="#202020", mark="#B38C5F",
             g1="#4B3AA6", g2="#6B64BE", scrim="rgba(17,17,17,.32)", tool="#e8e8e8", toolInk="#646464",
             act="#4B3AA6", onAct="#fcfcfc", sel="#F1EEFB", onSel="#2E2075", tst="#e8e8e8", onTst="#202020", tstAct="#4B3AA6",
             invSel="#C4B8F4", onInvSel="#202020", ann="#4B3AA6", focus="#4B3AA6",
             # 테마 카드 견본(tokens/dist 각 테마의 background · inverseSurface · primary)
             swLrBg="#f9f9f9", swLrBand="#202020", swLrAct="#4B3AA6", swNvBg="#F4F2FA", swNvBand="#031C35", swNvAct="#1C3A94", swMiBg="#f9f9f9", swMiBand="#202020", swMiAct="#202020")
DARK = dict(bg="#111111", surf="#191919", sc="#222222", sc2="#2a2a2a", ink="#eeeeee", ink2="#b4b4b4",
            line="#3a3a3a", line2="#606060", p="#C4B8F4", onP="#1E1A36", pc="#251F3D", onPc="#E6E0FF",
            inv="#eeeeee", onInv="#111111", onInv2="#606060", invP="#4B3AA6", onInvP="#fcfcfc", mark="#D8BC8E",
            g1="#E6E0FF", g2="#6B64BE", scrim="rgba(0,0,0,.5)", tool="#2a2a2a", toolInk="#b4b4b4",
            act="#C4B8F4", onAct="#1E1A36", sel="#251F3D", onSel="#E6E0FF", tst="#2a2a2a", onTst="#eeeeee", tstAct="#C4B8F4",
            invSel="#4B3AA6", onInvSel="#fcfcfc", ann="#C4B8F4", focus="#C4B8F4",
            swLrBg="#111111", swLrBand="#eeeeee", swLrAct="#C4B8F4", swNvBg="#020E1C", swNvBand="#E4E9FF", swNvAct="#AFC0FF", swMiBg="#111111", swMiBand="#eeeeee", swMiAct="#eeeeee")

FONT_LINK = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700'
             '&amp;family=Noto+Serif+KR:wght@500;600;700&amp;display=swap">')
SANS = "'Noto Sans KR', sans-serif"
SERIF = "'Noto Serif KR', serif"

BASE_CSS = """body{margin:0}
button,input,textarea{font:inherit;color:inherit}
button{cursor:pointer}
button:focus-visible,a:focus-visible,textarea:focus-visible{outline:2px solid var(--p);outline-offset:2px}
@keyframes cvPop{from{opacity:0;transform:translateY(6px) scale(.96)}to{opacity:1;transform:none}}
@keyframes cvFade{from{opacity:0}to{opacity:1}}
@keyframes cvUp{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes cvIn{from{opacity:0;transform:translateX(24px)}to{opacity:1;transform:none}}
@keyframes cvSweep{from{transform:translateX(-100%)}to{transform:translateX(110%)}}
@keyframes cvRingA{0%{box-shadow:0 0 0 0 var(--g2)}100%{box-shadow:0 0 0 10px transparent}}
@keyframes cvRingB{0%{box-shadow:0 0 0 0 var(--g2)}100%{box-shadow:0 0 0 10px transparent}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}"""

# 시안 A의 아이콘(직접 그린 선 아이콘)
IC = {
 'home': '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
 'lib': '<path d="M5 4h4v16H5zM10 4h4v16h-4zM15.5 5l3.5 1-3.5 14-3-1"/>',
 'arch': '<path d="M3 5h18v4H3zM5 9v11h14V9M10 13h4"/>',
 'set': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
 'pen': '<path d="M4 20l1-4L16 5l3 3L8 19z"/>',
 'map': '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="8" r="2.5"/><circle cx="10" cy="18" r="2.5"/><path d="M8.3 7l7.4.6M7 8.3l2.2 7.4M16.6 10l-5 6"/>',
 'wiki': '<path d="M4 5h7v15H4zM13 5h7v15h-7M6.5 9h2M15.5 9h2M15.5 12h2"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'back': '<path d="M15 5l-7 7 7 7"/>',
 'send': '<path d="M12 19V5M5 12l7-7 7 7"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'x': '<path d="M6 6l12 12M18 6L6 18"/>',
 'more': '<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
 'moon': '<path d="M19 14.5A7.5 7.5 0 0 1 9.5 5a7.5 7.5 0 1 0 9.5 9.5z"/>',
 'chev': '<path d="M6 9l6 6 6-6"/>',
 'chevr': '<path d="M9 6l6 6-6 6"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'search': '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 'edit': '<path d="M4 20l1-4L16 5l3 3L8 19z"/>',
 'fnote': '<circle cx="12" cy="12" r="7"/><path d="M12 8.5v4M12 15.5h.01"/>',
 'branch': '<path d="M12 3l6 6-6 6-6-6z"/><path d="M12 15v6"/>',
 'link': '<path d="M10 14l4-4M8.5 16.5a3 3 0 0 1-4.2-4.2l3-3M15.5 7.5a3 3 0 0 1 4.2 4.2l-3 3"/>',
 'folder': '<path d="M3 6.5h6l2 2h10V19H3z"/>',
 'file': '<path d="M6 3h8l4 4v14H6zM14 3v4h4"/>',
 'person': '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6"/>',
 'restore': '<path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4h4"/>',
 'sys': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'list': '<path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/>',
 'nodes': '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.3 11l7.4-4M8.3 13l7.4 4"/>',
 'star': '<path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z" fill="currentColor" stroke="none"/>',
 'lock': '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
 'down': '<path d="M12 4v12M7 11l5 5 5-5M4 20h16"/>',
 'up': '<path d="M12 20V8M7 13l5-5 5 5M4 4h16"/>',
 'zip': '<path d="M6 3h8l4 4v14H6zM14 3v4h4M10 6h2M10 9h2M10 12h2M10 15h2v3h-2z"/>',
 'font': '<path d="M5 19L11 5h2l6 14M8 14h8"/>',
 'palette': '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.9 1.4-2-.5-1.4.4-2.5 1.8-2.5H18a3 3 0 0 0 3-3A8.6 8.6 0 0 0 12 3z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
}


def ic(name, size=20, sw=1.8, extra=""):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{extra}>{re.sub(r'<(\w+)([^<>]*?)/>', r'<\1\2></\1>', IC[name])}</svg>')


# 예시 세계관 (시안 A에서 새로 지은 가상의 내용)
CH = {'haneui': ('하늬', '하', '견습 항해사'), 'mujin': ('무진', '무', '늙은 등지기'), 'yeoul': ('여울', '여', '안개 속의 목소리')}
BLOCKS = [
    ('scene', None, '밤. 등대선 「여름별」의 갑판. 안개가 난간 높이까지 차올라 있다.'),
    ('line', 'haneui', '선장님, 방금… 누가 제 이름을 불렀어요.'),
    ('line', 'mujin', '안개해에선 대답하지 마라. 저건 사람이 아니라 잔향이야.'),
    ('note', None, '무진은 하늬 쪽을 보지 않는다. 유리등의 심지만 천천히 돌린다. 목소리는 낮게.'),
    ('line', 'yeoul', '하늬야, 거기 있니? 춥지 않니?'),
    ('line', 'haneui', '…엄마 목소리예요.'),
    ('note', None, '잠깐의 정적. 유리등이 한 번 깜박인다.'),
    ('line', 'mujin', '그러니까 더더욱 대답하지 마. 등이 꺼지면 우리도 길을 잃는다.'),
    ('scene', None, '선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다.'),
    ('line', 'haneui', '이건… 제 발자국이 아니에요.'),
]

PALETTE_JS = ("const PAL = { light: " + json.dumps(LIGHT) + ", dark: " + json.dumps(DARK) + " };\n"
              "const VARS = (d) => Object.entries(PAL[d ? 'dark' : 'light']).map(([k, v]) => '--' + k + ':' + v).join(';') + ';';\n")


def page(title, w, h, body, logic_body, props_extra=None, extra_css="", state_init="{}", lang="ko", methods=""):
    """한 보드의 전체 .dc.html. body 안에서 {{vars}}·{{toggleLight}}·{{toggleDark}}·{{lightPressed}}·{{darkPressed}} 사용 가능.
    logic_body: renderVals 안에서 `const d = ...` 다음에 이어질 JS. 반드시 `return { ...base, ... }` 로 끝낼 것."""
    props = {"dark": {"editor": "boolean", "default": False, "section": "보기"}, "$preview": {"width": w, "height": h}}
    if props_extra:
        props.update(props_extra)
    props_attr = json.dumps(props, ensure_ascii=False).replace("&", "&amp;").replace("'", "&#39;")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONT_LINK}
<style>
{BASE_CSS}
{extra_css}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props_attr}'>
{PALETTE_JS}
class Component extends DCLogic {{
  constructor(props) {{ super(props); this.state = {state_init}; }}
{methods}
  renderVals() {{
    const d = this.state.dark ?? (this.props.dark ?? false);
    const base = {{
      vars: VARS(d), isDark: d, isLight: !d,
      toggleLight: () => this.setState({{ dark: false }}),
      toggleDark: () => this.setState({{ dark: true }}),
      lightPressed: d ? 'false' : 'true', darkPressed: d ? 'true' : 'false'
    }};
{logic_body}
  }}
}}
</script>
</body>
</html>
"""


def toolstrip(hint):
    """보드 맨 위 '시안 도구' 띠 (기기 밖). 라이트/다크 전환 + 무엇을 눌러 볼지."""
    seg = ("display: inline-flex; padding: 3px; gap: 2px; border-radius: 999px; background: var(--tool)")
    btn = ("border: 0; border-radius: 999px; padding: 6px 12px; display: inline-flex; gap: 6px; align-items: center; "
           "font-size: 12px; font-weight: 600; min-height: 32px")
    return f"""<div style="height: 48px; box-sizing: border-box; display: flex; align-items: center; gap: 10px; padding: 0 12px; background: var(--sc); color: var(--toolInk); border-bottom: 1px solid var(--line); font-family: {SANS}">
  <div role="group" aria-label="밝기" style="{seg}">
    <sc-if value="{{{{ isLight }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" aria-pressed="true" onClick="{{{{ toggleLight }}}}" style="{btn}; background: var(--surf); color: var(--ink)">{ic('sun', 14)}라이트</button></sc-if>
    <sc-if value="{{{{ isDark }}}}" hint-placeholder-val="{{{{ false }}}}"><button type="button" aria-pressed="false" onClick="{{{{ toggleLight }}}}" style="{btn}; background: transparent; color: var(--ink2)">{ic('sun', 14)}라이트</button></sc-if>
    <sc-if value="{{{{ isDark }}}}" hint-placeholder-val="{{{{ false }}}}"><button type="button" aria-pressed="true" onClick="{{{{ toggleDark }}}}" style="{btn}; background: var(--surf); color: var(--ink)">{ic('moon', 14)}다크</button></sc-if>
    <sc-if value="{{{{ isLight }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" aria-pressed="false" onClick="{{{{ toggleDark }}}}" style="{btn}; background: transparent; color: var(--ink2)">{ic('moon', 14)}다크</button></sc-if>
  </div>
  <span style="font-size: 12px; line-height: 1.3; flex: 1; min-width: 0">{hint}</span>
</div>"""


def write(root, name, text):
    p = Path(root) / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p
