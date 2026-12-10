"""QR 무선 연결 시안(미확정) 생성기. 실행: python3 gen.py <출력 폴더>  → <출력>/project/*.dc.html, canvas.json"""
import json, sys, os, datetime

C = dict(bg="#f9f9f9", surf="#fcfcfc", sc="#f0f0f0", sc2="#e8e8e8", ink="#202020", ink2="#646464",
         line="#d9d9d9", p="#4B3AA6", pc="#F1EEFB", onPc="#2E2075", inv="#202020", onInv="#fcfcfc", mark="#8A6A40")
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

def badge(text="미확정 시안 · 고르기 전"):
    return f'<span style="display: inline-flex; align-items: center; gap: 6px; padding: 3px 10px; border: 1px dashed {C["mark"]}; border-radius: 999px; font-size: 12px; color: {C["mark"]}; font-weight: 500">{text}</span>'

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

# ───────── 1. 흐름 · 결정할 것 ─────────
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
            mark = f'<span style="font-size: 11px; color: {C["onPc"]}; background: {C["pc"]}; border-radius: 6px; padding: 1px 6px; margin-left: 6px">추천</span>' if rec else ""
            rows.append(f'<div style="display: flex; gap: 10px; align-items: flex-start"><span style="width: 14px; height: 14px; border: 1.5px solid {C["ink2"]}; border-radius: 50%; margin-top: 4px; flex: none"></span><div><div style="font-weight: 500">{label}{mark}</div><div style="font-size: 13px; color: {C["ink2"]}">{desc}</div></div></div>')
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
<h1 style="margin: 0; font-family: {SERIF}; font-size: 40px; line-height: 1.3; font-weight: 700">QR 무선 연결: 웹에서 휴대폰 파일을 바로 고치기</h1>
<p style="margin: 0; color: {C['ink2']}; max-width: 760px">원본은 휴대폰 하나. 웹은 연결된 동안만 휴대폰 파일을 여는 창이에요. 계정도, 서버 저장도 없어요.</p>
</div>
<div style="display: flex; gap: 12px; align-items: stretch">
{flow}
</div>
<div style="display: flex; gap: 56px; align-items: flex-start">
<div style="flex: 3 1 0; min-width: 0">
<div style="font-size: 13px; color: {C['ink2']}; font-weight: 500; margin-bottom: 4px">결정할 것</div>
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
    return page("QR 무선 연결 · 흐름과 결정할 것", 1440, 1240, body)

# ───────── 웹 공통 ─────────
def web_top(right=""):
    return f'''<div style="height: 56px; display: flex; align-items: center; justify-content: space-between; padding: 0 24px; border-bottom: 1px solid {C['line']}; background: {C['surf']}">
<div style="font-family: {SERIF}; font-weight: 700; font-size: 18px">Civilight</div>
<div style="display: flex; align-items: center; gap: 12px">{right}</div>
</div>'''

def web_connect():
    body = f'''{web_top(badge())}
<div style="display: flex; justify-content: center; padding: 96px 24px">
<div style="width: 880px; display: flex; gap: 64px; align-items: center; background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 24px; padding: 56px">
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 20px">
<h1 style="margin: 0; font-family: {SERIF}; font-size: 32px; line-height: 1.3">휴대폰과 연결하기</h1>
<ol style="margin: 0; padding-left: 22px; display: flex; flex-direction: column; gap: 10px">
<li>휴대폰에서 Civilight를 열어요</li>
<li><b style="font-weight: 500">설정 › 웹에 연결</b>을 눌러요</li>
<li>오른쪽 QR을 찍어요</li>
</ol>
<div style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; color: {C['ink2']}; border-top: 1px solid {C['line']}; padding-top: 16px">
<div style="display: flex; gap: 8px; align-items: center">{ico(I_LOCK, 16)}파일은 휴대폰에만 있어요. 이 브라우저에는 남기지 않아요.</div>
<div style="display: flex; gap: 8px; align-items: center">{ico(I_LINK, 16)}같은 와이파이에 있으면 더 빨리 연결돼요.</div>
</div>
</div>
<div style="display: flex; flex-direction: column; align-items: center; gap: 14px">
<div style="padding: 16px; background: #ffffff; border: 1px solid {C['line']}; border-radius: 16px">{qr()}</div>
<div style="font-size: 13px; color: {C['ink2']}">4:52 뒤 새 코드로 바뀌어요</div>
{btn("새 코드", small=True)}
</div>
</div>
</div>'''
    return page("웹 · 연결 QR", 1280, 800, body)

def web_connected():
    projects = "".join(f'<div style="padding: 8px 12px; border-radius: 8px; {"background: " + C["sc2"] + "; font-weight: 500" if i == 0 else ""}">{t}</div>' for i, t in enumerate(["유리등 항로", "붉은 서고", "겨울 기록"]))
    body = f'''{web_top(badge())}
<div style="height: 44px; display: flex; align-items: center; justify-content: space-between; padding: 0 24px; background: {C['inv']}; color: {C['onInv']}; font-size: 13px">
<div style="display: flex; align-items: center; gap: 10px">{ico(I_PHONE, 18, C['onInv'])}<b style="font-weight: 500">Galaxy Z Fold8</b>과 연결됨 · 같은 와이파이 · 고치면 휴대폰에 바로 저장</div>
<button type="button" style="background: transparent; color: {C['onInv']}; border: 1px solid #646464; border-radius: 999px; padding: 4px 12px; font-size: 12px; min-height: 28px; cursor: pointer">연결 끊기</button>
</div>
<div style="display: flex; height: 700px">
<div style="width: 248px; flex: none; border-right: 1px solid {C['line']}; padding: 20px 16px; display: flex; flex-direction: column; gap: 4px; background: {C['sc']}">
<div style="font-size: 12px; color: {C['ink2']}; padding: 0 12px 8px">휴대폰 서재</div>
{projects}
</div>
<div style="flex: 1 1 0; min-width: 0; display: flex; justify-content: center; padding: 48px 32px">
<div style="width: 680px; display: flex; flex-direction: column; gap: 18px">
<div style="font-size: 13px; color: {C['ink2']}">유리등 항로 › 원고</div>
<h1 style="margin: 0; font-family: {SERIF}; font-size: 28px">1장 · 첫 번째 등</h1>
<div style="background: {C['sc2']}; padding: 10px 14px; border-radius: 6px">선실 복도. 젖은 발자국이 하늬의 방 앞에서 끊겨 있다.</div>
<div><b style="font-weight: 500">무진</b><br>그러니까 더더욱 대답하지 마. 유리등이 꺼지면 우리도 길을 잃는다.</div>
<div><b style="font-weight: 500">하늬</b><br>이건… 제 발자국이 아니에요.</div>
<div style="margin-top: auto; display: flex; align-items: center; gap: 8px; font-size: 13px; color: {C['ink2']}">{ico(I_CHECK, 16)}휴대폰에 저장됨 · 방금</div>
</div>
</div>
</div>'''
    return page("웹 · 연결되어 고치는 중", 1280, 800, body)

def web_lost():
    body = f'''{web_top(badge())}
<div style="display: flex; justify-content: center; padding: 160px 24px">
<div style="width: 520px; display: flex; flex-direction: column; align-items: center; gap: 16px; text-align: center">
<div style="width: 56px; height: 56px; border-radius: 50%; border: 1px solid {C['line']}; display: flex; align-items: center; justify-content: center; background: {C['surf']}">{ico(I_OFF, 26)}</div>
<h1 style="margin: 0; font-family: {SERIF}; font-size: 28px">휴대폰과 연결이 끊겼어요</h1>
<p style="margin: 0; color: {C['ink2']}">마지막으로 고친 내용까지 휴대폰에 저장됐어요. 휴대폰 화면이 꺼졌거나 와이파이가 바뀌면 끊길 수 있어요.</p>
<div style="display: flex; gap: 10px; margin-top: 8px">{btn("다시 연결", primary=True)}</div>
</div>
</div>'''
    return page("웹 · 연결 끊김", 1280, 800, body)

# ───────── 휴대폰 공통 ─────────
def phone(title, inner):
    return page(title, 390, 844, f'<div style="width: 390px; height: 844px; overflow: hidden; position: relative">{inner}</div>')

def p_top(label):
    return f'<div style="height: 64px; display: flex; align-items: center; gap: 8px; padding: 0 8px"><button type="button" aria-label="뒤로" style="width: 48px; height: 48px; border: none; background: transparent; color: {C["ink"]}; display: flex; align-items: center; justify-content: center">{ico(I_BACK, 22)}</button><div style="font-size: 20px; font-weight: 500">{label}</div></div>'

def row(t, s="", right="", dim=False):
    col = C['ink2'] if dim else C['ink']
    sub = f'<div style="font-size: 13px; color: {C["ink2"]}">{s}</div>' if s else ""
    return f'<div style="display: flex; align-items: center; gap: 12px; padding: 14px 24px; min-height: 48px; box-sizing: border-box; color: {col}"><div style="flex: 1 1 0; min-width: 0"><div>{t}</div>{sub}</div>{right}</div>'

def sect(t):
    return f'<div style="padding: 20px 24px 6px; font-size: 13px; color: {C["ink2"]}; font-weight: 500">{t}</div>'

def phone_settings():
    inner = f'''{p_top("설정")}
<div style="padding: 0 24px 8px">{badge()}</div>
{sect("연결")}
{row("<b style='font-weight:500'>웹에 연결</b>", "QR을 찍어 브라우저에서 이 휴대폰의 파일을 고쳐요", ico(I_QR, 22))}
{sect("연결된 브라우저")}
{row("Chrome · macOS", "지금 연결됨 · 같은 와이파이", btn("끊기", small=True))}
{sect("화면")}
{row("테마", "탐정 · 라일락", dim=True)}
{row("화면 효과", "", dim=True)}
{row("글자 크기", "", dim=True)}
{sect("정보")}
{row("이용 약관", "", dim=True)}'''
    return phone("휴대폰 · 설정 › 웹에 연결", inner)

def phone_confirm():
    inner = f'''<div style="position: absolute; inset: 0; background: {C['bg']}">{p_top("설정")}{sect("연결")}{row("웹에 연결", "QR을 찍어 브라우저에서 이 휴대폰의 파일을 고쳐요")}</div>
<div style="position: absolute; inset: 0; background: rgba(17,17,17,.32)"></div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; background: {C['surf']}; border-radius: 28px 28px 0 0; padding: 12px 24px 32px; display: flex; flex-direction: column; gap: 16px">
<div style="width: 32px; height: 4px; border-radius: 2px; background: {C['line']}; align-self: center"></div>
{badge()}
<h1 style="margin: 0; font-size: 22px; line-height: 1.4; font-weight: 700">이 브라우저와 연결할까요?</h1>
<div style="display: flex; align-items: center; gap: 12px; padding: 14px 16px; border: 1px solid {C['line']}; border-radius: 14px">{ico(I_LINK, 22)}<div><div style="font-weight: 500">Chrome · macOS</div><div style="font-size: 13px; color: {C['ink2']}">방금 찍은 QR · 같은 와이파이</div></div></div>
<p style="margin: 0; font-size: 14px; color: {C['ink2']}">연결하면 그 브라우저에서 이 휴대폰의 서재를 열고 고칠 수 있어요. 연결하는 동안 휴대폰에서는 읽기만 돼요. 직접 띄운 QR이 아니면 연결하지 마세요.</p>
<div style="display: flex; gap: 10px">
<div style="flex: 1 1 0; display: flex">{btn("취소").replace("padding: 12px 20px", "padding: 12px 20px; flex: 1 1 0")}</div>
<div style="flex: 1 1 0; display: flex">{btn("연결", primary=True).replace("padding: 12px 20px", "padding: 12px 20px; flex: 1 1 0")}</div>
</div>
</div>'''
    return phone("휴대폰 · 연결 확인", inner)

def phone_connected():
    inner = f'''<div style="margin: 12px; background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 18px; padding: 12px 14px; display: flex; gap: 10px; align-items: center; box-shadow: 0 2px 8px rgba(0,0,0,.06)">
{ico(I_LINK, 20)}<div style="flex: 1 1 0; min-width: 0; font-size: 13px"><div style="font-weight: 500">Civilight · 웹과 연결됨</div><div style="color: {C['ink2']}">Chrome · macOS에서 고치는 중</div></div>
<span style="font-size: 13px; color: {C['p']}; font-weight: 500">끊기</span>
</div>
<div style="padding: 0 24px">{badge()}</div>
<div style="display: flex; flex-direction: column; align-items: center; gap: 16px; text-align: center; padding: 120px 32px 0">
<div style="width: 72px; height: 72px; border-radius: 50%; border: 1px solid {C['line']}; display: flex; align-items: center; justify-content: center; background: {C['surf']}">{ico(I_LINK, 32)}</div>
<h1 style="margin: 0; font-family: {SERIF}; font-size: 26px; line-height: 1.35">웹에서 고치는 중</h1>
<div style="font-size: 14px; color: {C['ink2']}">Chrome · macOS · 같은 와이파이</div>
<p style="margin: 0; font-size: 14px; color: {C['ink2']}">연결하는 동안 휴대폰에서는 읽기만 돼요. 앱을 닫아도 알림 막대에서 연결이 이어져요.</p>
</div>
<div style="position: absolute; left: 24px; right: 24px; bottom: 40px; display: flex; flex-direction: column; gap: 10px">
{btn("읽기 전용으로 둘러보기").replace("padding: 12px 20px", "padding: 12px 20px; width: 100%")}
{btn("연결 끊기", primary=True).replace("padding: 12px 20px", "padding: 12px 20px; width: 100%")}
</div>'''
    return phone("휴대폰 · 웹에서 고치는 중", inner)

DECIDED = "정해진 방향 · 가안 · 화면은 미확정"

def phone_hidden():
    inner = f'''<div style="position: absolute; inset: 0; background: {C['bg']}">
<div style="padding: 24px 24px 8px">{badge(DECIDED)}</div>
<div style="display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center; padding: 28px 32px 20px">
<div style="width: 56px; height: 56px; border-radius: 50%; border: 1px solid {C['line']}; display: flex; align-items: center; justify-content: center; background: {C['surf']}">{ico(I_LINK, 26)}</div>
<div style="font-family: {SERIF}; font-size: 22px; font-weight: 700">웹에서 고치는 중</div>
<div style="font-size: 13px; color: {C['ink2']}">Chrome · macOS · 같은 와이파이</div>
</div>
<div style="margin: 0 20px; background: {C['surf']}; border: 1px solid {C['line']}; border-radius: 16px">
<div style="padding: 12px 16px 4px; font-size: 13px; color: {C['ink2']}; font-weight: 500">웹에 보이는 것</div>
<div style="display: flex; align-items: center; gap: 12px; padding: 12px 16px">{ico(I_CHECK, 20)}<div style="flex: 1 1 0">서재 · 즐겨찾기 · 조사 수첩</div></div>
<div style="display: flex; align-items: center; gap: 12px; padding: 12px 16px; border-top: 1px solid {C['line']}">{ico(I_LOCK, 20)}<div style="flex: 1 1 0"><div>기밀 서고</div><div style="font-size: 13px; color: {C['ink2']}">잠김 · 웹에 안 보여요</div></div>{btn("웹에서도 열기", small=True)}</div>
</div>
</div>
<div style="position: absolute; inset: 0; background: rgba(17,17,17,.32)"></div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; background: {C['surf']}; border-radius: 28px 28px 0 0; padding: 28px 24px 32px; display: flex; flex-direction: column; align-items: center; gap: 12px; text-align: center">
<h1 style="margin: 0; font-size: 20px; line-height: 1.4; font-weight: 700">웹에서도 기밀 서고를 열까요?</h1>
<p style="margin: 0; font-size: 14px; color: {C['ink2']}">인증하면 연결된 Chrome · macOS에도 기밀 서고가 보여요. 웹에서 5분 동안 쓰지 않거나 연결이 끊기면 다시 잠겨요. 웹에서는 화면 캡처를 막지 못해요.</p>
<div style="width: 64px; height: 64px; border-radius: 50%; background: {C['pc']}; color: {C['onPc']}; display: flex; align-items: center; justify-content: center; margin: 8px 0">{ico(I_FINGER, 32, C['onPc'])}</div>
<div style="font-size: 13px; color: {C['ink2']}">지문을 대거나 화면 잠금을 풀어 주세요</div>
{btn("취소", small=True)}
</div>'''
    return phone("휴대폰 · 웹에서도 기밀 서고 열기", inner)

def web_hidden():
    projects = "".join(f'<div style="padding: 8px 12px; border-radius: 8px">{t}</div>' for t in ["유리등 항로", "붉은 서고", "겨울 기록"])
    body = f'''{web_top(badge(DECIDED))}
<div style="height: 44px; display: flex; align-items: center; justify-content: space-between; padding: 0 24px; background: {C['inv']}; color: {C['onInv']}; font-size: 13px">
<div style="display: flex; align-items: center; gap: 10px">{ico(I_PHONE, 18, C['onInv'])}<b style="font-weight: 500">Galaxy Z Fold8</b>과 연결됨 · 같은 와이파이 · 고치면 휴대폰에 바로 저장</div>
<button type="button" style="background: transparent; color: {C['onInv']}; border: 1px solid #646464; border-radius: 999px; padding: 4px 12px; font-size: 12px; min-height: 28px; cursor: pointer">연결 끊기</button>
</div>
<div style="display: flex; height: 700px">
<div style="width: 248px; flex: none; border-right: 1px solid {C['line']}; padding: 20px 16px; display: flex; flex-direction: column; gap: 4px; background: {C['sc']}">
<div style="font-size: 12px; color: {C['ink2']}; padding: 0 12px 8px">휴대폰 서재</div>
{projects}
<div style="height: 1px; background: {C['line']}; margin: 12px 4px"></div>
<div style="display: flex; align-items: center; gap: 8px; padding: 0 12px 4px; font-size: 12px; color: {C['ink2']}">{ico(I_UNLOCK, 16)}<span style="flex: 1 1 0">기밀 서고 · 열림</span><span style="color: {C['mark']}; font-weight: 500">4:12</span></div>
<div style="padding: 8px 12px; border-radius: 8px; background: {C['sc2']}; font-weight: 500">검은 장부</div>
<div style="padding: 8px 12px; border-radius: 8px">이름 없는 섬</div>
<div style="margin: 8px 4px 0; padding: 10px 12px; border: 1px solid {C['line']}; border-radius: 10px; font-size: 12px; color: {C['ink2']}; background: {C['surf']}">웹에서는 화면 캡처를 막지 못해요. 4분 12초 동안 쓰지 않으면 다시 잠겨요.</div>
<button type="button" style="margin: 8px 4px 0; background: transparent; color: {C['ink']}; border: 1px solid {C['line']}; border-radius: 999px; padding: 6px 12px; font-size: 13px; min-height: 36px; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 6px">{ico(I_LOCK, 16)}지금 잠그기</button>
</div>
<div style="flex: 1 1 0; min-width: 0; display: flex; justify-content: center; padding: 48px 32px">
<div style="width: 680px; display: flex; flex-direction: column; gap: 18px">
<div style="font-size: 13px; color: {C['ink2']}">기밀 서고 › 검은 장부 › 원고</div>
<h1 style="margin: 0; font-family: {SERIF}; font-size: 28px">2장 · 장부의 빈칸</h1>
<div style="background: {C['sc2']}; padding: 10px 14px; border-radius: 6px">세관 창고. 마지막 장에만 이름이 지워져 있다.</div>
<div><b style="font-weight: 500">서윤</b><br>지운 게 아니라, 처음부터 비워 둔 거야.</div>
<div style="margin-top: auto; padding: 14px 16px; border: 1px dashed {C['line']}; border-radius: 12px; font-size: 13px; color: {C['ink2']}">다시 잠기면(시간이 다 되거나 휴대폰에서 잠그거나 연결이 끊기면) 기밀 서고가 사이드바에서 사라지고, 열려 있던 문서는 「잠겼어요 — 휴대폰에서 다시 열어 주세요」로 바뀌어요. 고친 내용은 그때까지 휴대폰에 저장돼 있어요.</div>
</div>
</div>
</div>'''
    return page("웹 · 기밀 서고가 열린 상태", 1280, 800, body)

BOARDS = [
    ("Main.dc.html", main, 0, 0, 1440, 1240, "흐름과 결정할 것"),
    ("WebConnect.dc.html", web_connect, 0, 1360, 1280, 800, "웹 · 연결 QR"),
    ("WebConnected.dc.html", web_connected, 1360, 1360, 1280, 800, "웹 · 연결되어 고치는 중"),
    ("WebLost.dc.html", web_lost, 2720, 1360, 1280, 800, "웹 · 연결 끊김"),
    ("PhoneSettings.dc.html", phone_settings, 0, 2280, 390, 844, "휴대폰 · 설정 › 웹에 연결"),
    ("PhoneConfirm.dc.html", phone_confirm, 470, 2280, 390, 844, "휴대폰 · 연결 확인"),
    ("PhoneConnected.dc.html", phone_connected, 940, 2280, 390, 844, "휴대폰 · 웹에서 고치는 중"),
    ("PhoneHidden.dc.html", phone_hidden, 1410, 2280, 390, 844, "휴대폰 · 웹에서도 기밀 서고 열기(가안)"),
    ("WebHidden.dc.html", web_hidden, 1880, 2280, 1280, 800, "웹 · 기밀 서고가 열린 상태(가안)"),
]

if __name__ == "__main__":
    root = sys.argv[1]
    os.makedirs(os.path.join(root, "project"), exist_ok=True)
    boards, order = {}, []
    for name, fn, x, y, w, h, title in BOARDS:
        open(os.path.join(root, "project", name), "w").write(fn())
        boards[name] = {"x": x, "y": y, "w": w, "h": h, "title": title}
        order.append(name)
    canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
              "title": "QR 무선 연결 시안 (미확정)", "launch": {"view": "canvas"}, "pages": [],
              "boards": boards, "order": order, "notes": {}, "designSystems": []}
    json.dump(canvas, open(os.path.join(root, "project", "canvas.json"), "w"), ensure_ascii=False, indent=1)
    print("ok", len(order))
