"""QR 무선 연결 시안(확정 2026-12-10) 생성기. 실행: python3 gen.py <출력 폴더>  → <출력>/project/*.dc.html, canvas.json"""
import json, sys, os, datetime

# 탐정 테마(라일락 레이븐 · 밝게): 흰 종이 + 검은 띠, 강조 여섯은 한 가지 일씩 — tokens/themes/lilac-raven/accent-roles.json
C = dict(bg="#f9f9f9", surf="#fcfcfc", sc="#f0f0f0", sc2="#e8e8e8", ink="#202020", ink2="#646464",
         line="#d9d9d9", inv="#202020", onInv="#fcfcfc",
         p="#4B3AA6", pc="#F1EEFB", onPc="#2E2075",            # 보라 = 지금 · 나의 동작
         link="#3A4A8C", linkC="#ECEEF7",                     # 남보라 = 이어짐 · 연결
         subtle="#6E6491", meta="#6F727A",                    # 라일락 = 보조, 은 = 메타
         glow="#6C46C4",                                      # 발광 = 순간 · 쓰는 중(연결 중)
         gold="#76685A", goldLine="#A08F7C", goldC="#F4F1EA", # 금 = 표식 · 장식
         band="#202020", onBand="#fcfcfc", subBand="#BDB6CF", goldBand="#C2AE98", accBand="#C4B8F4", linkBand="#8FB2F2", selBand="#3A3842",
         mark="#6F727A")
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&amp;family=Noto+Serif+KR:wght@600;700&amp;display=swap">'
SANS = "'Noto Sans KR', system-ui, sans-serif"
SERIF = "'Noto Serif KR', serif"

def page(title, w, h, body):
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
a{{color:{C['p']}}}a:hover{{color:{C['onPc']}}}
button{{font-family:inherit}}
</style>
</helmet>
<div style="width: {w}px; min-height: {h}px; box-sizing: border-box; background: {C['bg']}; color: {C['ink']}; font-family: {SANS}; font-size: 15px; line-height: 1.6; position: relative">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

def badge(text="확정 시안 · 2026-12-10", on_band=False):
    col = C["subBand"] if on_band else C["meta"]
    return f'<span style="display: inline-flex; align-self: flex-start; align-items: center; gap: 6px; padding: 3px 10px; border: 1px dashed {col}; border-radius: 999px; font-size: 12px; color: {col}; font-weight: 500">{text}</span>'

def hair(w=48, color=None, top=8):
    """제목 밑 짧은 금 머리카락 선(탐정 테마 표식)."""
    return f'<div style="width: {w}px; height: 1px; background: {color or C["goldLine"]}; margin-top: {top}px"></div>'

def title(text, size=28, hair_w=48):
    return f'<div><h1 style="margin: 0; font-family: {SERIF}; font-size: {size}px; line-height: 1.3; font-weight: 700">{text}</h1>{hair(hair_w)}</div>'

def live_dot(color=None):
    c = color or C["glow"]
    return f'<span style="width: 8px; height: 8px; border-radius: 50%; background: {c}; box-shadow: 0 0 0 3px {c}33, 0 0 10px {c}88; flex: none" aria-hidden="true"></span>'

def ico(path, size=20, color=None):
    col = color or "currentColor"
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'

I_PHONE = '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>'
I_QR = '<rect x="3.5" y="3.5" width="6" height="6" rx="1"/><rect x="14.5" y="3.5" width="6" height="6" rx="1"/><rect x="3.5" y="14.5" width="6" height="6" rx="1"/><path d="M14.5 14.5h2v2M20.5 14.5v.01M18.5 18.5h2v2M14.5 20.5h2"/>'
I_LINK = '<path d="M10 14a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1 1"/><path d="M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1-1"/>'
I_CHECK = '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
I_CHEV = '<path d="M9 6l6 6-6 6"/>'
I_BACK = '<path d="M15 6l-6 6 6 6"/>'
I_OFF = '<path d="M4 4l16 16"/><path d="M10 14a4 4 0 0 0 4.2.9M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66"/><path d="M15.66 14l3-3a4 4 0 0 0-5.66-5.66l-1 1"/>'
I_UNLOCK = '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 7.5-1.9"/>'
I_FINGER = '<path d="M12 11v3.5a6 6 0 0 1-1.2 3.6"/><path d="M8.5 10.5a3.5 3.5 0 0 1 7 0v2.5"/><path d="M6 9.5a6 6 0 0 1 12 0v3a10 10 0 0 1-.8 3.9"/><path d="M15.5 16.5a8 8 0 0 1-1.4 3"/><path d="M5.5 14.5v-1"/>'
I_LOCK = '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>'

def qr(size=216, n=25):
    m = size / n
    cells = []
    def finder(x0, y0):
        out = []
        for y in range(7):
            for x in range(7):
                if x in (0, 6) or y in (0, 6) or (2 <= x <= 4 and 2 <= y <= 4):
                    out.append((x0 + x, y0 + y))
        return out
    fixed = set(finder(0, 0) + finder(n - 7, 0) + finder(0, n - 7))
    reserved = {(x, y) for x in range(8) for y in range(8)} | {(x, y) for x in range(n - 8, n) for y in range(8)} | {(x, y) for x in range(8) for y in range(n - 8, n)}
    seed = 7
    for y in range(n):
        for x in range(n):
            if (x, y) in fixed:
                cells.append((x, y)); continue
            if (x, y) in reserved:
                continue
            seed = (seed * 1103515245 + 12345) & 0x7fffffff
            if (seed >> 16) % 100 < 46:
                cells.append((x, y))
    rects = "".join(f'<rect x="{x*m:.2f}" y="{y*m:.2f}" width="{m+0.3:.2f}" height="{m+0.3:.2f}"/>' for x, y in cells)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" role="img" aria-label="연결용 QR 코드(예시)"><g fill="{C["ink"]}">{rects}</g></svg>'

def btn(label, primary=False, small=False):
    pad = "8px 14px" if small else "12px 20px"
    if primary:
        st = f"background: {C['inv']}; color: {C['onInv']}; border: 1px solid {C['inv']}"
    else:
        st = f"background: transparent; color: {C['ink']}; border: 1px solid {C['line']}"
    return f'<button type="button" style="{st}; border-radius: 999px; padding: {pad}; font-size: {13 if small else 15}px; font-weight: 500; min-height: {36 if small else 44}px; cursor: pointer">{label}</button>'

# ───────── 1. 흐름 · 정한 것 ─────────
def main():
    steps = [
        ("웹", "QR을 띄워요", "일회용 · 5분 뒤 새 코드. 파일은 이 브라우저에 남기지 않아요.", I_QR),
        ("휴대폰", "설정 › 웹에 연결", "Google 코드 스캐너로 QR을 찍어요(앱에 카메라 권한 불필요).", I_PHONE),
        ("휴대폰", "「이 브라우저와 연결할까요?」", "브라우저 이름을 보고 한 번 더 확인 — 남의 QR 찍기 방지.", I_LOCK),
        ("웹", "휴대폰 서재가 열려요", "고치면 바로 휴대폰에 저장. 그동안 휴대폰은 읽기만.", I_LINK),
        ("둘 중 어디서든", "연결 끊기", "끊기면 웹은 다시 QR 화면, 내용은 휴대폰에 그대로.", I_OFF),
    ]
    cards = []
    for i, (who, t, d, icon) in enumerate(steps):
        cards.append(f'''<div style="flex: 1 1 0; min-width: 0; background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 16px; padding: 20px; display: flex; flex-direction: column; gap: 10px">
<div style="display: flex; align-items: center; gap: 10px; color: {C['ink2']}">{ico(icon, 22, C['ink'])}<span style="font-size: 12px; font-weight: 500; letter-spacing: .02em">{i+1} · {who}</span></div>
<div style="font-weight: 700; font-size: 17px; line-height: 1.4">{t}</div>
<div style="font-size: 13px; color: {C['ink2']}">{d}</div>
</div>''')
        if i < len(steps) - 1:
            cards.append(f'<div style="align-self: center; color: {C["ink2"]}" aria-hidden="true">{ico(I_CHEV, 20)}</div>')
    flow = "\n".join(cards)

    def decision(no, q, opts):
        rows = []
        for label, desc, rec in opts:
            mark = f'<span style="font-size: 11px; color: {C["onPc"]}; background: {C["pc"]}; border-radius: 6px; padding: 1px 6px; margin-left: 6px">확정</span>' if rec else ""
            dot = (f'<span style="width: 14px; height: 14px; border: 1.5px solid {C["p"]}; border-radius: 50%; margin-top: 4px; flex: none; display: inline-flex; align-items: center; justify-content: center"><span style="width: 6px; height: 6px; border-radius: 50%; background: {C["p"]}"></span></span>'
                   if rec else f'<span style="width: 14px; height: 14px; border: 1.5px solid {C["line"]}; border-radius: 50%; margin-top: 4px; flex: none"></span>')
            fade = "" if rec else f"; color: {C['meta']}"
            rows.append(f'<div style="display: flex; gap: 10px; align-items: flex-start{fade}">{dot}<div><div style="font-weight: 500">{label}{mark}</div><div style="font-size: 13px; color: {C["ink2"] if rec else C["meta"]}">{desc}</div></div></div>')
        return f'''<div style="display: flex; flex-direction: column; gap: 10px; padding: 18px 0; border-top: 1px solid {C['line']}">
<div style="font-weight: 700">{no}. {q}</div>
{''.join(rows)}
</div>'''

    decisions = (
        decision(1, "웹의 브라우저 저장(지금 웹 서재)을 남길까요?", [
            ("연결 전용", "웹은 휴대폰과 연결됐을 때만 파일을 열어요. 원본이 하나라 엇갈림이 없어요.", True),
            ("둘 다 남김", "브라우저 서재도 계속 쓰고, 연결하면 휴대폰 서재가 따로 보여요. 어느 쪽 파일인지 늘 구분해야 해요.", False),
        ]) +
        decision(2, "연결 방식", [
            ("공개 중계로 서로 찾고 WebRTC로 직접 연결", "우리 서버 없음 · 파일은 중계를 지나지 않아요. 같은 와이파이는 거의 확실, 다른 망은 가끔 실패.", True),
            ("같은 와이파이 안에서 휴대폰에 직접 접속", "중계도 없지만 Chrome 계열만, 휴대폰 주소를 따로 알려 줘야 해요.", False),
        ]) +
        decision(3, "휴대폰의 입구", [
            ("설정 › 웹에 연결 + 앱 패널 바로 가기", "WhatsApp 「연결된 기기」 자리를 따르고, 자주 쓰면 패널에서 바로.", True),
            ("설정 › 웹에 연결만", "앱 패널은 그대로 두고 설정 안에만.", False),
        ])
    )

    body = f'''<div style="padding: 64px 72px; display: flex; flex-direction: column; gap: 36px">
<div style="display: flex; flex-direction: column; gap: 12px">
{badge()}
<div><h1 style="margin: 0; font-family: {SERIF}; font-size: 40px; line-height: 1.3; font-weight: 700">QR 무선 연결: 웹에서 휴대폰 파일을 바로 고치기</h1>{hair(64)}</div>
<p style="margin: 0; color: {C['ink2']}; max-width: 760px">원본은 휴대폰 하나. 웹은 연결된 동안만 휴대폰 파일을 여는 창이에요. 계정도, 서버 저장도 없어요.</p>
</div>
<div style="display: flex; gap: 12px; align-items: stretch">
{flow}
</div>
<div style="display: flex; gap: 56px; align-items: flex-start">
<div style="flex: 3 1 0; min-width: 0">
<div style="font-size: 13px; color: {C['ink2']}; font-weight: 500; margin-bottom: 4px">정한 것 · 2026-12-10 사용자 확정</div>
{decisions}
</div>
<div style="flex: 2 1 0; min-width: 0; display: flex; flex-direction: column; gap: 14px">
<div style="font-size: 13px; color: {C['ink2']}; font-weight: 500">참고한 사례</div>
<div style="background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 14px; padding: 16px 18px"><div style="font-weight: 700">WhatsApp 연결된 기기</div><div style="font-size: 13px; color: {C['ink2']}">새 기기가 QR을 띄우고 휴대폰이 설정 › 연결된 기기에서 찍어요. 휴대폰에서 연결 목록을 보고 끊을 수 있어요.</div></div>
<div style="background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 14px; padding: 16px 18px"><div style="font-weight: 700">AirDroid 웹</div><div style="font-size: 13px; color: {C['ink2']}">웹 QR을 앱이 찍으면 연결. 같은 와이파이인지 원격인지 화면에 표시해요.</div></div>
<div style="font-size: 13px; color: {C['ink2']}">기술 · 출처: <span style="font-family: ui-monospace, monospace; font-size: 12px">research/qr-wireless-edit.md</span></div>
</div>
</div>
</div>'''
    return page("QR 무선 연결 · 흐름과 정한 것", 1440, 1240, body)

# ───────── 웹 공통(탐정 테마: 왼쪽 검은 띠 + 흰 종이) ─────────
def band_brand(sub=""):
    return f'''<div style="padding: 8px 12px 18px"><div style="font-family: {SERIF}; font-weight: 700; font-size: 22px; color: {C['onBand']}">Civilight</div>{hair(48, C['goldBand'], 6)}{f'<div style="margin-top: 10px">{sub}</div>' if sub else ''}</div>'''

def band_item(label, icon=None, selected=False, trail="", dim=False):
    bar = f'<span style="position: absolute; left: 0; top: 8px; bottom: 8px; width: 3px; border-radius: 2px; background: {C["accBand"]}"></span>' if selected else ""
    bg = f"background: {C['selBand']};" if selected else ""
    col = C['subBand'] if dim else C['onBand']
    ic_ = f'<span style="color: {C["accBand"] if selected else C["subBand"]}; display: flex">{ico(icon, 18)}</span>' if icon else ""
    tr = f'<span style="font-size: 12px; color: {C["subBand"]}">{trail}</span>' if trail else ""
    return f'<div style="position: relative; display: flex; align-items: center; gap: 10px; padding: 9px 12px 9px 14px; border-radius: 10px; {bg} color: {col}">{bar}{ic_}<span style="flex: 1 1 0; min-width: 0">{label}</span>{tr}</div>'

def band_label(t):
    return f'<div style="font-size: 12px; color: {C["subBand"]}; padding: 14px 14px 6px">{t}</div>'

def conn_corner(state="connected"):
    if state == "connected":
        return f'''<div style="margin-top: auto; border-top: 1px solid #3a3a3a; padding: 14px 12px 4px; display: flex; align-items: center; gap: 10px; color: {C['onBand']}">
{live_dot(C['linkBand'])}<div style="flex: 1 1 0; min-width: 0"><div style="font-size: 14px">Galaxy Z Fold8</div><div style="font-size: 12px; color: {C['subBand']}">같은 와이파이 · 연결됨</div></div>
<button type="button" style="background: transparent; color: {C['onBand']}; border: 1px solid #4a4a4a; border-radius: 999px; padding: 4px 12px; font-size: 12px; min-height: 30px; cursor: pointer">끊기</button>
</div>'''
    return ""

ICON_PROJ = '<path d="M5 4h11l3 3v13H5z"/><path d="M8 9h8M8 13h8M8 17h5"/>'
ICON_NOTE = '<path d="M6 3h12v18H6z"/><path d="M9 7h6M9 11h6"/>'
ICON_STAR = '<path d="M12 3.5l2.6 5.4 5.9.7-4.4 4 1.2 5.9L12 16.6l-5.3 2.9 1.2-5.9-4.4-4 5.9-.7z"/>'

def web_shell(sidebar, main, top_badge=True):
    return f'''<div style="display: flex; height: 800px">
<div style="width: 264px; flex: none; background: {C['band']}; color: {C['onBand']}; padding: 20px 12px 16px; box-sizing: border-box; display: flex; flex-direction: column; gap: 2px">
{sidebar}
</div>
<div style="flex: 1 1 0; min-width: 0; position: relative">
{f'<div style="position: absolute; top: 16px; right: 20px">{badge()}</div>' if top_badge else ''}
{main}
</div>
</div>'''

def phone_sidebar(extra=""):
    return (band_brand() + band_label("휴대폰 서재")
            + band_item("유리등 항로", ICON_PROJ, selected=True)
            + band_item("붉은 서고", ICON_PROJ)
            + band_item("겨울 기록", ICON_PROJ)
            + band_item("조사 수첩", ICON_NOTE)
            + extra + conn_corner())

def web_connect():
    main = f'''<div style="height: 800px; display: flex; align-items: center; justify-content: center; background: {C['bg']}">
<div style="width: 860px; display: flex; gap: 56px; align-items: center; background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 20px; padding: 52px">
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 22px">
{title("휴대폰과 연결하기", 30)}
<ol style="margin: 0; padding-left: 22px; display: flex; flex-direction: column; gap: 10px">
<li>휴대폰에서 Civilight를 열어요</li>
<li><b style="font-weight: 500">설정 › 웹에 연결</b>을 눌러요</li>
<li>오른쪽 QR을 찍어요</li>
</ol>
<div style="display: flex; flex-direction: column; gap: 8px; font-size: 13px; color: {C['meta']}; border-top: 1px solid {C['line']}; padding-top: 16px">
<div style="display: flex; gap: 8px; align-items: center">{ico(I_LOCK, 16)}파일은 휴대폰에만 있어요. 이 브라우저에는 남기지 않아요.</div>
<div style="display: flex; gap: 8px; align-items: center">{ico(I_LINK, 16, C['link'])}<span>같은 와이파이에 있으면 더 빨리 연결돼요.</span></div>
</div>
</div>
<div style="display: flex; flex-direction: column; align-items: center; gap: 14px">
<div style="position: relative; padding: 18px; background: #ffffff; border: 1px solid {C['line']}; border-radius: 14px">
<span style="position: absolute; left: -1px; top: -1px; width: 22px; height: 22px; border-left: 1.5px solid {C['goldLine']}; border-top: 1.5px solid {C['goldLine']}; border-top-left-radius: 14px"></span>
<span style="position: absolute; right: -1px; bottom: -1px; width: 22px; height: 22px; border-right: 1.5px solid {C['goldLine']}; border-bottom: 1.5px solid {C['goldLine']}; border-bottom-right-radius: 14px"></span>
{qr()}
</div>
<div style="font-size: 13px; color: {C['meta']}">4:52 뒤 새 코드로 바뀌어요</div>
{btn("새 코드", small=True)}
</div>
</div>
</div>'''
    side = band_brand() + band_label("연결 전") + f'<div style="padding: 4px 14px; font-size: 13px; color: {C["subBand"]}">휴대폰과 연결하면 여기에 휴대폰 서재가 나타나요.</div>' + f'''<div style="margin-top: auto; border-top: 1px solid #3a3a3a; padding: 14px 12px 4px; display: flex; align-items: center; gap: 10px; color: {C['subBand']}; font-size: 13px">{ico(I_PHONE, 18)}연결된 휴대폰 없음</div>'''
    return page("웹 · 연결 QR", 1280, 800, web_shell(side, main))

def doc_main(crumb, head, blocks, foot):
    return f'''<div style="height: 800px; overflow: hidden; display: flex; justify-content: center; padding: 64px 32px; box-sizing: border-box; background: {C['bg']}">
<div style="width: 680px; display: flex; flex-direction: column; gap: 18px">
<div style="font-size: 13px; color: {C['meta']}">{crumb}</div>
{title(head, 28)}
{blocks}
<div style="margin-top: auto">{foot}</div>
</div>
</div>'''

def saved_foot(text="휴대폰에 저장됨 · 방금"):
    return f'<div style="display: flex; align-items: center; gap: 8px; font-size: 13px; color: {C["meta"]}">{ico(I_CHECK, 16)}{text}</div>'

def speaker(name, initial, line):
    return f'''<div style="display: flex; gap: 12px; align-items: flex-start"><span style="width: 32px; height: 32px; border-radius: 50%; border: 1.5px solid {C['p']}; display: flex; align-items: center; justify-content: center; font-size: 13px; flex: none">{initial}</span><div><div style="font-weight: 500; font-size: 14px">{name}</div><div>{line}</div></div></div>'''

def scene(text):
    return f'<div style="background: {C["inv"]}; color: {C["onInv"]}; padding: 12px 16px; border-radius: 4px">{text}</div>'

def web_connected():
    blocks = scene("선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다.") + speaker("무진", "무", "그러니까 더더욱 대답하지 마. 유리등이 꺼지면 우리도 길을 잃는다.") + speaker("하늬", "하", "이건… 제 발자국이 아니에요.")
    main = doc_main("유리등 항로 › 원고", "1장 · 첫 번째 등", blocks, saved_foot())
    return page("웹 · 연결되어 고치는 중", 1280, 800, web_shell(phone_sidebar(), main))

def web_lost():
    main = f'''<div style="height: 800px; display: flex; align-items: center; justify-content: center; background: {C['bg']}">
<div style="width: 520px; display: flex; flex-direction: column; align-items: center; gap: 16px; text-align: center">
<div style="width: 56px; height: 56px; border-radius: 50%; border: 1px solid {C['line']}; display: flex; align-items: center; justify-content: center; background: {C['surf']}; color: {C['meta']}">{ico(I_OFF, 26)}</div>
<div style="display: flex; flex-direction: column; align-items: center"><h1 style="margin: 0; font-family: {SERIF}; font-size: 28px">휴대폰과 연결이 끊겼어요</h1>{hair(48)}</div>
<p style="margin: 0; color: {C['ink2']}">휴대폰이 받았다고 알려 온 내용까지 저장됐어요. 끊기기 직전에 고친 한 줄이 휴대폰에 닿지 않았다면 아래에 남겨 둘게요.</p>
<div style="width: 100%; box-sizing: border-box; text-align: left; border: 1px dashed {C['goldLine']}; background: {C['goldC']}; border-radius: 12px; padding: 12px 14px; font-size: 13px"><div style="color: {C['gold']}; font-weight: 500; margin-bottom: 4px">휴대폰에 닿지 않은 내용 1건</div>하늬 — 「이건… 제 발자국이 아니에요.」<div style="color: {C['meta']}; margin-top: 4px">다시 연결하면 이어서 보내요.</div></div>
<div style="display: flex; gap: 10px; margin-top: 8px">{btn("다시 연결", primary=True)}</div>
</div>
</div>'''
    side = band_brand() + band_label("휴대폰 서재") + f'<div style="padding: 4px 14px; font-size: 13px; color: {C["subBand"]}">연결이 끊겨 닫혔어요.</div>' + f'''<div style="margin-top: auto; border-top: 1px solid #3a3a3a; padding: 14px 12px 4px; display: flex; align-items: center; gap: 10px; color: {C['subBand']}; font-size: 13px">{ico(I_OFF, 18)}끊김 · Galaxy Z Fold8</div>'''
    return page("웹 · 연결 끊김", 1280, 800, web_shell(side, main))

# ───────── 휴대폰(탐정 테마: 흰 종이, 제목 금 선) ─────────
def phone(title_, inner):
    return page(title_, 390, 844, f'<div style="width: 390px; height: 844px; overflow: hidden; position: relative; background: {C["bg"]}">{inner}</div>')

def p_top(label):
    return f'''<div style="padding: 8px 8px 4px; display: flex; align-items: center; gap: 4px"><button type="button" aria-label="뒤로" style="width: 48px; height: 48px; border: none; background: transparent; color: {C["ink"]}; display: flex; align-items: center; justify-content: center">{ico(I_BACK, 22)}</button><div><div style="font-family: {SERIF}; font-size: 22px; font-weight: 700">{label}</div>{hair(36, top=4)}</div></div>'''

def row(t, s="", right="", dim=False, icon=None, icon_col=None):
    col = C['meta'] if dim else C['ink']
    sub = f'<div style="font-size: 13px; color: {C["meta"]}">{s}</div>' if s else ""
    ic_ = f'<span style="color: {icon_col or C["subtle"]}; display: flex">{ico(icon, 22)}</span>' if icon else ""
    return f'<div style="display: flex; align-items: center; gap: 14px; padding: 14px 24px; min-height: 48px; box-sizing: border-box; color: {col}">{ic_}<div style="flex: 1 1 0; min-width: 0"><div>{t}</div>{sub}</div>{right}</div>'

def sect(t):
    return f'<div style="padding: 20px 24px 6px; font-size: 13px; color: {C["subtle"]}; font-weight: 500">{t}</div>'

def phone_settings():
    inner = f'''{p_top("설정")}
<div style="padding: 8px 24px 4px">{badge()}</div>
{sect("연결")}
{row("<b style='font-weight:500'>웹에 연결</b>", "QR을 찍어 브라우저에서 이 휴대폰의 파일을 고쳐요", ico(I_CHEV, 20), icon=I_QR, icon_col=C['p'])}
{sect("연결된 브라우저")}
{row("Chrome · macOS", "지금 연결됨 · 같은 와이파이", btn("끊기", small=True), icon=I_LINK, icon_col=C['link'])}
{sect("화면")}
{row("테마", "탐정 · 라일락 레이븐", dim=True)}
{row("화면 효과", "", dim=True)}
{row("말투", "", dim=True)}
{sect("정보")}
{row("이용 약관", "", dim=True)}'''
    return phone("휴대폰 · 설정 › 웹에 연결", inner)

def sheet(content):
    return f'''<div style="position: absolute; inset: 0; background: rgba(17,17,17,.32)"></div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; background: {C['surf']}; border-radius: 28px 28px 0 0; padding: 12px 24px 32px; display: flex; flex-direction: column; gap: 16px">
<div style="width: 32px; height: 4px; border-radius: 2px; background: {C['line']}; align-self: center"></div>
{content}
</div>'''

def wide(b):
    return b.replace("padding: 12px 20px", "padding: 12px 20px; flex: 1 1 0; width: 100%")

def phone_confirm():
    under = f'<div style="position: absolute; inset: 0">{p_top("설정")}{sect("연결")}{row("웹에 연결", "QR을 찍어 브라우저에서 이 휴대폰의 파일을 고쳐요", icon=I_QR, icon_col=C["p"])}</div>'
    content = f'''{badge()}
<div><h1 style="margin: 0; font-family: {SERIF}; font-size: 22px; line-height: 1.4; font-weight: 700">이 브라우저와 연결할까요?</h1>{hair(36, top=6)}</div>
<div style="display: flex; align-items: center; gap: 12px; padding: 14px 16px; border: 1px solid {C['line']}; border-radius: 14px; background: {C['linkC']}"><span style="color: {C['link']}; display: flex">{ico(I_LINK, 22)}</span><div><div style="font-weight: 500">Chrome · macOS</div><div style="font-size: 13px; color: {C['meta']}">방금 찍은 QR · 같은 와이파이</div></div></div>
<p style="margin: 0; font-size: 14px; color: {C['ink2']}">연결하면 그 브라우저에서 이 휴대폰의 서재를 열고 고칠 수 있어요. 연결하는 동안 휴대폰에서는 읽기만 돼요. 직접 띄운 QR이 아니면 연결하지 마세요.</p>
<div style="display: flex; gap: 10px">{wide(btn("취소"))}{wide(btn("연결", primary=True))}</div>'''
    return phone("휴대폰 · 연결 확인", under + sheet(content))

def notif():
    return f'''<div style="margin: 12px; background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 18px; padding: 12px 14px; display: flex; gap: 10px; align-items: center; box-shadow: 0 2px 8px rgba(0,0,0,.06)">
{live_dot(C['link'])}<div style="flex: 1 1 0; min-width: 0; font-size: 13px"><div style="font-weight: 500">Civilight · 웹과 연결됨</div><div style="color: {C['meta']}">Chrome · macOS에서 고치는 중</div></div>
<span style="font-size: 13px; color: {C['p']}; font-weight: 500">끊기</span>
</div>'''

def connected_head():
    return f'''<div style="display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center; padding: 36px 32px 20px">
<div style="width: 64px; height: 64px; border-radius: 50%; border: 1px solid {C['line']}; display: flex; align-items: center; justify-content: center; background: {C['linkC']}; color: {C['link']}">{ico(I_LINK, 28)}</div>
<div style="display: flex; flex-direction: column; align-items: center"><div style="font-family: {SERIF}; font-size: 24px; font-weight: 700">웹에서 고치는 중</div>{hair(36, top=6)}</div>
<div style="font-size: 13px; color: {C['meta']}">Chrome · macOS · 같은 와이파이</div>
</div>'''

def phone_connected():
    inner = f'''{notif()}
<div style="padding: 0 24px">{badge()}</div>
{connected_head()}
<p style="margin: 0 32px; text-align: center; font-size: 14px; color: {C['ink2']}">연결하는 동안 휴대폰에서는 읽기만 돼요. 앱을 닫아도 알림 막대에서 연결이 이어져요.</p>
<div style="position: absolute; left: 24px; right: 24px; bottom: 40px; display: flex; flex-direction: column; gap: 10px">
{btn("읽기 전용으로 둘러보기").replace("padding: 12px 20px", "padding: 12px 20px; width: 100%")}
{btn("연결 끊기", primary=True).replace("padding: 12px 20px", "padding: 12px 20px; width: 100%")}
</div>'''
    return phone("휴대폰 · 웹에서 고치는 중", inner)

DECIDED = "확정 시안 · 2026-12-10"

def phone_hidden():
    card = f'''<div style="margin: 0 20px; background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 16px">
<div style="padding: 12px 16px 4px; font-size: 13px; color: {C['subtle']}; font-weight: 500">웹에 보이는 것</div>
<div style="display: flex; align-items: center; gap: 12px; padding: 12px 16px"><span style="color: {C['link']}; display: flex">{ico(I_CHECK, 20)}</span><div style="flex: 1 1 0">서재 · 즐겨찾기 · 조사 수첩</div></div>
<div style="display: flex; align-items: center; gap: 12px; padding: 12px 16px; border-top: 1px solid {C['line']}"><span style="color: {C['gold']}; display: flex">{ico(I_LOCK, 20)}</span><div style="flex: 1 1 0"><div>기밀 서고</div><div style="font-size: 13px; color: {C['meta']}">잠김 · 웹에 안 보여요</div></div>{btn("웹에서도 열기", small=True)}</div>
</div>'''
    under = f'<div style="position: absolute; inset: 0">{notif()}<div style="padding: 0 24px">{badge(DECIDED)}</div>{connected_head()}{card}</div>'
    content = f'''<div style="display: flex; flex-direction: column; align-items: center; gap: 12px; text-align: center">
<div style="display: flex; flex-direction: column; align-items: center"><h1 style="margin: 0; font-family: {SERIF}; font-size: 20px; line-height: 1.4; font-weight: 700">웹에서도 기밀 서고를 열까요?</h1>{hair(36, top=6)}</div>
<p style="margin: 0; font-size: 14px; color: {C['ink2']}">인증하면 연결된 Chrome · macOS에도 기밀 서고가 보여요. 웹에서 5분 동안 쓰지 않거나, 휴대폰에서 잠그거나, 연결이 끊기면 다시 잠겨요. 웹에서는 화면 캡처를 막지 못해요.</p>
<div style="width: 64px; height: 64px; border-radius: 50%; background: {C['pc']}; color: {C['p']}; display: flex; align-items: center; justify-content: center; margin: 6px 0">{ico(I_FINGER, 32, C['p'])}</div>
<div style="font-size: 13px; color: {C['meta']}">지문을 대거나 화면 잠금을 풀어 주세요</div>
{btn("취소", small=True)}
</div>'''
    return phone("휴대폰 · 웹에서도 기밀 서고 열기", under + sheet(content))

def web_hidden():
    vault = (f'<div style="height: 1px; background: #3a3a3a; margin: 12px 6px"></div>'
             + f'<div style="display: flex; align-items: center; gap: 8px; padding: 0 14px 6px; font-size: 12px; color: {C["goldBand"]}">{ico(I_UNLOCK, 16, C["goldBand"])}<span style="flex: 1 1 0">기밀 서고 · 열림</span><span style="font-weight: 500">4:12</span></div>'
             + band_item("검은 장부", ICON_PROJ)
             + band_item("이름 없는 섬", ICON_PROJ)
             + f'<div style="margin: 8px 6px 0; padding: 10px 12px; border: 1px solid #3a3a3a; border-radius: 10px; font-size: 12px; color: {C["subBand"]}">웹에서는 화면 캡처를 막지 못해요. 4분 12초 동안 쓰지 않으면 다시 잠겨요.</div>'
             + f'<button type="button" style="margin: 8px 6px 0; background: transparent; color: {C["onBand"]}; border: 1px solid #4a4a4a; border-radius: 999px; padding: 6px 12px; font-size: 13px; min-height: 36px; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 6px">{ico(I_LOCK, 16)}지금 잠그기</button>')
    side = (band_brand() + band_label("휴대폰 서재")
            + band_item("유리등 항로", ICON_PROJ) + band_item("붉은 서고", ICON_PROJ) + band_item("겨울 기록", ICON_PROJ)
            + vault + conn_corner())
    side = side.replace(band_item("검은 장부", ICON_PROJ), band_item("검은 장부", ICON_PROJ, selected=True))
    blocks = scene("세관 창고. 마지막 장에만 이름이 지워져 있다.") + speaker("서윤", "서", "지운 게 아니라, 처음부터 비워 둔 거야.")
    foot = f'<div style="padding: 14px 16px; border: 1px dashed {C["line"]}; border-radius: 12px; font-size: 13px; color: {C["meta"]}">다시 잠기면(시간이 다 되거나, 휴대폰에서 잠그거나, 연결이 끊기면) 기밀 서고가 사이드바에서 사라지고, 열려 있던 문서는 「잠겼어요 — 휴대폰에서 다시 열어 주세요」로 바뀌어요.</div>'
    main = doc_main("기밀 서고 › 검은 장부 › 원고", "2장 · 장부의 빈칸", blocks, foot)
    body = web_shell(side, main, top_badge=False).replace('<div style="flex: 1 1 0; min-width: 0; position: relative">', f'<div style="flex: 1 1 0; min-width: 0; position: relative"><div style="position: absolute; top: 16px; right: 20px">{badge(DECIDED)}</div>', 1)
    return page("웹 · 기밀 서고가 열린 상태", 1280, 800, body)

BOARDS = [
    ("Main.dc.html", main, 0, 0, 1440, 1240, "흐름과 정한 것"),
    ("WebConnect.dc.html", web_connect, 0, 1360, 1280, 800, "웹 · 연결 QR"),
    ("WebConnected.dc.html", web_connected, 1360, 1360, 1280, 800, "웹 · 연결되어 고치는 중"),
    ("WebLost.dc.html", web_lost, 2720, 1360, 1280, 800, "웹 · 연결 끊김"),
    ("PhoneSettings.dc.html", phone_settings, 0, 2280, 390, 844, "휴대폰 · 설정 › 웹에 연결"),
    ("PhoneConfirm.dc.html", phone_confirm, 470, 2280, 390, 844, "휴대폰 · 연결 확인"),
    ("PhoneConnected.dc.html", phone_connected, 940, 2280, 390, 844, "휴대폰 · 웹에서 고치는 중"),
    ("PhoneHidden.dc.html", phone_hidden, 1410, 2280, 390, 844, "휴대폰 · 웹에서도 기밀 서고 열기"),
    ("WebHidden.dc.html", web_hidden, 1880, 2280, 1280, 800, "웹 · 기밀 서고가 열린 상태"),
]

if __name__ == "__main__":
    root = sys.argv[1]
    os.makedirs(os.path.join(root, "project"), exist_ok=True)
    boards, order = {}, []
    for name, fn, x, y, w, h, btitle in BOARDS:
        open(os.path.join(root, "project", name), "w").write(fn())
        boards[name] = {"x": x, "y": y, "w": w, "h": h, "title": btitle}
        order.append(name)
    canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
              "title": "QR 무선 연결 시안 (확정)", "launch": {"view": "canvas"}, "pages": [],
              "boards": boards, "order": order, "notes": {}, "designSystems": []}
    json.dump(canvas, open(os.path.join(root, "project", "canvas.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", len(order))
