"""9 · 서재 책상 (3D 시험, 2026-12-08 사용자 요청).

근거: research/3d-interface.md(6절 서재 책상 참고안). 사용자 결정(2026-12-08):
  카메라 = 흐름 따라 자동(평소 낮은 각도로 내려다봄 → 원고를 누르면 다가가 정면 → 평면 개요),
  커버 = 기울어진 더미 넘기기(Papers, Please 모바일 이식 · iOS 7 탭 더미), 물건 = 원고 묶음.
유사 3D만 쓴다(CSS perspective · rotateX = 앱에서는 Compose graphicsLayer rotationX · cameraDistance).
깊이는 그림자 하나 + 겹침. 나뭇결 · 조명 · 반사 · 글로우 없음. 위 띠 · 「이어 쓰기」 · + 는 평면(2D) 그대로 위에 얹는다.
"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import page, ic, SANS, SERIF, write  # noqa: E402
from flow import topbar, fab, btn, scr_overview_wide, scr_overview, scr_library, PROJECTS, S  # noqa: E402
from motion import (H, sc_if, frame, layer, bare, head, tail, link, replay_btn, EZ, MOTION_CSS, RUN_METHODS,  # noqa: E402
                    to_static)

TILT = 40          # 평소 카메라: 책상을 40° 내려다봄
SHADOW = "0 16px 26px -14px rgba(0,0,0,.35)"   # 그림자 하나
OPEN_T, BACK_T = .5, .36
LINES = ("무진 「그러니까 더더욱 대답하지 마.」", "하늬 「이건… 제 발자국이 아니에요.」")


def sheets(n, w, h, r=6):
    """원고 두께: 아래 종이를 앞쪽으로 2px씩 비켜 쌓아 앞 모서리에 종이 결이 보이게."""
    return "".join(f'<div aria-hidden="true" style="position: absolute; left: 0; top: {(n - i) * 2}px; width: {w}px; height: {h}px; border-radius: {r}px; '
                   f'background: var(--surf); box-shadow: 0 0 0 1px var(--line){", " + SHADOW if i == 0 else ""}"></div>' for i in range(n))


def bundle(title, sub, meta, w, h, n=4, open_=False):
    """원고 묶음 하나(표지 + 종이 두께). open_ = 이어 쓰기 묶음(펼친 원고, 마지막 두 줄)."""
    if open_:
        face = (f'<span style="font-size: 12px; font-weight: 700; color: var(--ink2)">이어 쓰기 · {title}</span>'
                f'<span style="font: 600 22px/1.25 {SERIF}">3장 · 첫 번째 등</span>'
                f'<span style="font-size: 15px; line-height: 1.6; color: var(--ink2)">{LINES[0]}<br>{LINES[1]}</span>')
    else:
        face = (f'<span style="font: 700 21px/1.25 {SERIF}">{title}</span>'
                f'<span style="font-size: 13px; line-height: 1.5; color: var(--ink2)">{sub}</span>'
                f'<span style="margin-top: auto; font-size: 12px; color: var(--ink2)">{meta}</span>')
    cover = (f'<div style="position: absolute; left: 0; top: 0; width: {w}px; height: {h}px; box-sizing: border-box; border-radius: 6px; background: var(--surf); '
             f'box-shadow: 0 0 0 1px var(--line2); padding: 16px 18px; display: flex; flex-direction: column; gap: 8px; color: var(--ink)">{face}</div>')
    return sheets(n, w, h) + cover


PEN = (f'<svg aria-hidden="true" width="150" height="16" viewBox="0 0 150 16" style="display: block">'
       f'<rect x="0" y="4" width="118" height="8" rx="4" style="fill: var(--ink)"></rect>'
       f'<path d="M118 3L146 8L118 13Z" style="fill: var(--ink2)"></path></svg>')


def box(w=150, h=110, d=34):
    """보관 상자: 뚜껑(윗면) + 앞면. 앞면은 책상에서 세워(rotateX -90°) 높이를 보인다."""
    return (f'<div style="position: absolute; left: 0; top: {h}px; width: {w}px; height: {d}px; transform-origin: 50% 0%; transform: translateZ({d}px) rotateX(-90deg); '
            f'background: var(--sc2); box-shadow: 0 0 0 1px var(--line2)"></div>'
            f'<div style="position: absolute; left: 0; top: 0; width: {w}px; height: {h}px; transform: translateZ({d}px); box-sizing: border-box; border-radius: 4px; '
            f'background: var(--sc2); box-shadow: 0 0 0 1px var(--line2), {SHADOW}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; color: var(--ink)">'
            f'{ic("arch", 22)}<b style="font-size: 15px">보관 1</b></div>')


def on_desk(x, y, w, h, inner, rz=0, z=0, extra="", key=None):
    st = f'position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; transform-style: preserve-3d; transform: translateZ({z}px) rotateZ({rz}deg); {extra}'
    if key:
        st += H(key)
    return f'<div style="{st}">{inner}</div>'


# ───────── 펼친 화면(넓은 화면): 책상 ─────────
WW, WH = 880, 800
PW, PH = 800, 600   # 책상 판
FRONT = (230, 330, 340, 230)   # 이어 쓰기 묶음(책상 판 좌표)


def desk_plane():
    x, y, w, h = FRONT
    items = (on_desk(80, 70, 250, 170, bundle(*PROJECTS[1], 250, 170, 3), -5)
             + on_desk(430, 56, 250, 170, bundle(*PROJECTS[2], 250, 170, 5), 4)
             + on_desk(610, 300, 150, 110, box(), 0, 0, "transform-style: preserve-3d;")
             + on_desk(x, y, w, h, bundle(*PROJECTS[0], w, h, 6, True), 0, 0, "", "dk.lift")
             + on_desk(x + 120, y + 182, 150, 16, PEN, -18, 14, "", "dk.lift"))
    return (f'<div style="position: absolute; left: {(WW - PW) // 2}px; top: 26px; width: {PW}px; height: {PH}px; transform-origin: 50% 100%; transform-style: preserve-3d; '
            f'border-radius: 22px; background: var(--sc); box-shadow: inset 0 0 0 1px var(--line); {H("dk.cam")}">{items}</div>')


def wide_desk():
    top = topbar("서재", right=(("down", "파일 열기", None), ("set", "설정", None)))
    scene = (f'<div style="position: absolute; left: 0; right: 0; top: 56px; bottom: 0; perspective: 1500px; perspective-origin: 50% 0%; overflow: hidden">{desk_plane()}</div>')
    flat = (f'<div style="position: absolute; left: 0; right: 0; bottom: 30px; display: flex; justify-content: center; z-index: 3; {H("dk.ui")}">'
            f'<div style="width: 240px">{btn("이어 쓰기", icon="pen")}</div></div>'
            f'<div style="{H("dk.ui")}">{fab("새 프로젝트")}</div>')
    ov = layer(bare(scr_overview_wide()), "background: var(--bg); " + H("dk.ov"), 6, "dk.ovHid")
    return frame(f'<div style="position: absolute; left: 0; top: 0; right: 0; z-index: 4; background: var(--bg); {H("dk.ui")}">{top}</div>' + scene + flat + ov, WW, WH, 24)


# ───────── 커버(좁은 화면): 기울어진 더미 넘기기 ─────────
CW, CH = 380, 820
STACK = [  # 앞 → 뒤
    ("p0", lambda: bundle(*PROJECTS[0], 316, 200, 6, True)),
    ("p1", lambda: bundle(*PROJECTS[1], 316, 200, 3)),
    ("p2", lambda: bundle(*PROJECTS[2], 316, 200, 5)),
    ("p3", lambda: (f'<div style="position: absolute; inset: 0; border-radius: 6px; background: var(--sc2); box-shadow: 0 0 0 1px var(--line2), {SHADOW}; '
                    f'display: flex; align-items: center; justify-content: center; gap: 8px; color: var(--ink)">{ic("arch", 22)}<b style="font-size: 16px">보관 1</b></div>')),
]


def slot(i):
    """더미 안 i번째 자리(0 = 맨 앞). 앞일수록 덜 기울어 읽히고, 뒤로 갈수록 눕고 작아진다. -1 = 앞으로 빠져나감."""
    if i < 0:
        return "transform: translateY(150px) rotateX(-8deg) scale(1.02); opacity: 0; z-index: 9; pointer-events: none;"
    top = 400 - 118 * i
    a = 18 if i == 0 else 50
    sc = 1 - .05 * i
    return f"transform: translateY({top}px) rotateX({a}deg) scale({sc}); opacity: {1 if i < 4 else 0}; z-index: {8 - i};"


def cover_stack():
    cards = "".join(f'<div style="position: absolute; left: 32px; top: 0; width: 316px; height: 200px; transform-origin: 50% 100%; transform-style: preserve-3d; {H("cv." + k)}">{f()}</div>'
                    for k, f in STACK)
    top = topbar("서재", right=(("down", "파일 열기", None), ("set", "설정", None)))
    scene = f'<div style="position: absolute; left: 0; right: 0; top: 56px; height: 680px; perspective: 1000px; perspective-origin: 50% 20%">{cards}</div>'
    flat = (f'<div style="position: absolute; left: 32px; right: 32px; bottom: 84px; z-index: 12">{btn(H("cv.label"), icon="pen")}</div>'
            + fab("새 프로젝트"))
    hint = f'<span style="position: absolute; left: 0; right: 0; bottom: 140px; z-index: 12; text-align: center; font-size: 12px; color: var(--ink2)">위아래로 넘겨 고르기</span>'
    return frame(f'<div style="position: relative; z-index: 12; background: var(--bg)">{top}</div>' + scene + hint + flat, CW, CH)


# ───────── 보드 ─────────
def card_wrap(title, meta, desc, play, step, inner, w):
    return (f'<section aria-label="{title}" style="width: {w}px; flex: none; display: flex; flex-direction: column; gap: 14px">'
            f'<div style="height: 150px; box-sizing: border-box; display: flex; flex-direction: column; gap: 6px">'
            f'<h2 style="margin: 0; font: 700 21px/1.3 {SERIF}">{title}</h2>'
            f'<span style="font-size: 12px; font-weight: 600; color: var(--ink2); font-variant-numeric: tabular-nums">{meta}</span>'
            f'<p style="margin: 0; font-size: 13px; line-height: 1.55; color: var(--ink2); max-width: {w - 20}px">{desc}</p>'
            f'<div style="display: flex; align-items: center; gap: 12px; margin-top: auto">{replay_btn(play, title)}'
            f'<span role="status" style="font-size: 13px; color: var(--ink2)">{H(step)}</span></div></div>{inner}</section>')


def mini_flat():
    sc = .5
    return (f'<div style="width: {int(380 * sc)}px; height: {int(820 * sc)}px; overflow: hidden; flex: none; border-radius: 14px">'
            f'<div style="width: 380px; height: 820px; transform: scale({sc}); transform-origin: 0 0">{scr_library()}</div></div>')


def desk_board():
    spec_w = 400
    rules = [
        f"카메라는 흐름 따라 자동(사용자 결정). 평소 책상을 {TILT}° 내려다보고, 원고를 누르면 다가가 정면(0°) → 평면 개요. 손가락 · 기기 기울기로 카메라가 흔들리지 않는다(상시 시차 없음).",
        "책상 위 물건은 적게: 이어 쓰기 묶음 하나(맨 앞, 가장 큼) + 다른 프로젝트 묶음 + 보관 상자. 묶음 두께 = 문서 양(얇음 · 보통 · 두꺼움 세 단계).",
        "깊이 = 그림자 하나 + 겹침. 나뭇결 · 조명 · 반사 · 글로우 · 유리 없음. 책상 판은 면 색(--sc) 하나.",
        "평면(2D)으로 남는 것: 위 띠(서재 · 파일 열기 · 설정), 「이어 쓰기」 버튼, + 새 프로젝트. 누르는 곳은 모두 평면이라 터치가 정확하다(기울인 면 터치는 실기기 확인 전).",
        "기울인 면 위 글자: 제목 21px 이상 명조, 40°에서 세로가 약 0.77배 — 앞 묶음은 덜 기울여(커버 18°) 읽힌다.",
        "커버(좁은 화면)는 책상을 줄이지 않고 기울어진 더미로(Papers, Please 모바일 이식의 교훈). 위아래로 넘겨 고르고, 맨 앞만 덜 기울어 읽힌다.",
        "동작 줄이기(애니메이션 삭제)면 3D 없이 지금의 평면 서재(아래 작은 그림) + 페이드.",
        "TalkBack 순서는 평면 서재와 같다: 이어 쓰기 → 프로젝트 목록 → 보관 → 새 프로젝트.",
        f"전환: 열기 {OPEN_T}초 강조 감속(카메라가 다가가며 정면, 묶음이 들림, 개요가 0.3초 뒤 나타남) · 뒤로 {BACK_T}초 강조 가속. 넘기기 0.32초 표준.",
        "앱에서는 Compose graphicsLayer(rotationX · cameraDistance)로 — 진짜 3D 엔진(SceneView 등)은 쓰지 않는다.",
    ]
    aside = (f'<aside style="width: {spec_w}px; flex: none; box-sizing: border-box; border: 1px solid var(--line); border-radius: 24px; background: var(--surf); padding: 24px 26px; '
             f'display: flex; flex-direction: column; gap: 16px; align-self: flex-start">'
             f'<h2 style="margin: 0; font: 700 21px/1.3 {SERIF}">규칙 · 시험안</h2>'
             f'<ul style="margin: 0; padding-left: 18px; font-size: 13px; line-height: 1.65">{"".join(f"<li>{t}</li>" for t in rules)}</ul>'
             f'<h3 style="margin: 0; font-size: 15px">동작 줄이기 · 평면 서재</h3>{mini_flat()}'
             f'<span style="font-size: 12px; line-height: 1.6; color: var(--ink2)">참고안: Papers, Please 모바일 이식(작은 화면 → 넘기기) · iOS 7 Safari 탭 · Android 5 최근 앱(기울어진 더미) · Paper by FiftyThree(일지를 3D로 열기) · Cover Flow(원근, 결국 평면 보기와 함께) · '
             f'web.dev 3D 메뉴(각도 제한 · 동작 줄이기). 근거: research/3d-interface.md 6절. '
             f'{link("https://developer.android.com/reference/kotlin/androidx/compose/ui/graphics/GraphicsLayerScope", "GraphicsLayerScope")}</span></aside>')
    wide = card_wrap("펼친 화면 · 책상", f"카메라 {TILT}° → 열기 0° · {OPEN_T}초 / 뒤로 {BACK_T}초",
                     "책상을 낮은 각도로 내려다본다. 맨 앞 펼친 원고가 이어 쓰기, 뒤로 다른 원고 묶음, 오른쪽에 보관 상자. 「다시 보기」 = 「유리등 항로」를 눌러 카메라가 다가가 개요가 열리고, 뒤로 하면 책상으로 돌아온다.",
                     "dkPlay", "dk.step", wide_desk(), WW + 2)
    cover = card_wrap("접은 화면 · 기울어진 더미", "맨 앞 18° · 뒤 50° · 넘기기 0.32초",
                      "원고 묶음이 비스듬히 겹쳐 쌓여 있다. 맨 앞이 이어 쓰기. 「다시 보기」 = 한 장 넘겨 다음 원고가 앞으로 오고, 다시 돌아온다.",
                      "cvPlay", "cv.step", cover_stack(), CW + 2)
    W = 48 * 2 + (WW + 2) + 40 + (CW + 2) + 40 + spec_w
    Hh = 1300
    body = (head("서재 책상 · 3D 시험",
                 "사용자 요청(2026-12-08): 엔드필드 메뉴 · 리버스: 1999 스토리 화면처럼 입체적인 인터페이스를 서재에서 먼저 시험. 결정 — 카메라는 흐름 따라 자동, 커버는 기울어진 더미, 프로젝트는 원고 묶음. "
                 "유사 3D(평면을 기울여 겹침)만 쓰고, 누르는 곳은 평면으로 남긴다. 기능은 지금 서재와 같다(이어 쓰기 · 프로젝트 · 보관 · 파일 열기 · 설정 · 새 프로젝트).",
                 "카드마다 「다시 보기」 · 라이트/다크로 바꿔 보세요", W, Hh)
            + f'<div style="display: flex; gap: 40px; align-items: flex-start">{wide}{cover}{aside}</div>' + tail())
    slots = {k: {str(n): slot(i - n) for n in (0, 1)} for i, (k, _) in enumerate(STACK)}
    ez = lambda k: EZ[k]
    logic = f"""    const s = this.state;
    const SLOTS = {json.dumps(slots, ensure_ascii=False)};
    const camRest = 'transform: rotateX({TILT}deg);', camOpen = 'transform: translateY(95px) scale(2.3) rotateX(0deg);';
    const dk = {{ step: s.dkStep }};
    if (s.dk === 'open') {{
      dk.cam = camOpen + 'transition: transform {OPEN_T}s {ez("emDec")};';
      dk.lift = 'transition: transform {OPEN_T}s {ez("emDec")};';
      dk.ui = 'opacity: 0; pointer-events: none; transition: opacity .15s linear;';
      dk.ov = 'opacity: 1; transition: opacity .2s linear .3s;'; dk.ovHid = 'false';
    }} else {{
      dk.cam = camRest + (s.dk === 'back' ? 'transition: transform {BACK_T}s {ez("emAcc")};' : '');
      dk.lift = '';
      dk.ui = 'opacity: 1;' + (s.dk === 'back' ? 'transition: opacity .2s linear .2s;' : '');
      dk.ov = 'opacity: 0; pointer-events: none;' + (s.dk === 'back' ? 'transition: opacity .12s linear;' : ''); dk.ovHid = 'true';
    }}
    const cv = {{ step: s.cvStep, label: s.cv ? '열기' : '이어 쓰기' }};
    Object.keys(SLOTS).forEach((k) => {{ cv[k] = SLOTS[k][String(s.cv)] + 'transition: transform .32s {ez("std")}, opacity .32s {ez("std")};'; }});
    return {{ ...base, dk, cv,
      dkPlay: () => this.run('dk', [[0, {{ dk: 'rest', dkStep: '책상' }}], [60, {{ dk: 'open', dkStep: '유리등 항로 → 다가가 열림' }}], [1900, {{ dk: 'back', dkStep: '뒤로 → 책상' }}], [2400, {{ dkStep: '책상' }}]]),
      cvPlay: () => this.run('cv', [[0, {{ cv: 0, cvStep: '맨 앞 · 유리등 항로' }}], [60, {{ cv: 1, cvStep: '넘김 → 겨울 정원의 계약' }}], [1500, {{ cv: 0, cvStep: '되돌림 → 유리등 항로' }}]])
    }};"""
    init = dict(dk="rest", dkStep="책상", cv=0, cvStep="맨 앞 · 유리등 항로")
    html = page("서재 책상 · 3D 시험", W, Hh, body, logic, extra_css=MOTION_CSS, state_init=json.dumps(init, ensure_ascii=False), methods=RUN_METHODS)
    return ("motion/Desk.dc.html", html, (W, Hh), init)


TITLES = {"motion/Desk.dc.html": "서재 책상 · 3D 시험 · 펼침 책상 · 커버 더미 · 열기 전환"}
PREVIEWS = [("", {}), ("-open", {"dk": "open", "cv": 1}), ("-dark", {"dark": True})]

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = args[0] if args else "project"
    name, html, wh, _ = desk_board()
    assert "infinite" not in html
    write(root, name, html)
    if "--preview" in sys.argv:
        pv = Path(__file__).resolve().parent.parent / ".preview"
        for tag, ov in PREVIEWS:
            write(pv, name.replace(".dc.html", tag + ".html"), to_static(html, ov))
    print(json.dumps({name: list(wh)}, ensure_ascii=False))
