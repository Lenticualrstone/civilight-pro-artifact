"""설정 › 테마 › 앱 아이콘 화면 조각 (2026-12-08, 범위 결정 · research/app-icon-picker.md).

참고안: DuckDuckGo(설정 행에 지금 아이콘 · 아이콘 8개 격자) · Signal(별도 화면 · 열 수를 폭과 이름 길이로 · 아래 이름 ·
바깥 테 · 확인 대화상자 "앱이 닫힘") · Firefox(확인 버튼 「아이콘 바꾸기」 · 실패하면 스낵바). 기본 아이콘은 첫 칸, 배지 없음.
아이콘별 스플래시 미리보기는 참고안에 없는 우리 쪽 추가.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from icon_more import SHORTLIST  # noqa: E402
from lib import ic, IC, SANS, SERIF  # noqa: E402

IC.setdefault("image", '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.8"/><path d="M21 16l-5-5-8 8"/>')


def ro(name):
    """조사 「(으)로」: 받침 없음 · ㄹ받침이면 「로」."""
    j = (ord(name[-1]) - 0xAC00) % 28 if "가" <= name[-1] <= "힣" else 0
    return name + ("로" if j in (0, 8) else "으로")

ICONS = SHORTLIST                   # 순서 = 격자 순서. 첫 칸 = 기본 아이콘 「한 색 펜촉 불꽃」(사용자 결정 2026-12-08)
BY_ID = {x["id"]: x for x in ICONS}
DEFAULT = ICONS[0]["id"]


MONO_C = dict(bg="var(--sc2)", fg="var(--ink2)", mono=True)  # 단색 흐름 보드: 테마 아이콘처럼 한 색


def glyph_svg(ico, size, view="18 18 72 72", bg=True, color=True):
    c = dict(ico["c"]) if color else dict(MONO_C)
    rect = f'<rect x="0" y="0" width="108" height="108" style="fill: {c["bg"]}"></rect>' if bg else ""
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="{view}" style="display: block">'
            f'{rect}{ico["glyph"](c)}</svg>')


def round_icon(ico, size, color=True):
    """앱 안에서는 한 모양(원)으로 통일해 보여 준다(참고안 공통)."""
    return f'<span style="width: {size}px; height: {size}px; flex: none; border-radius: 50%; overflow: hidden; display: block; box-shadow: 0 0 0 1px var(--line)">{glyph_svg(ico, size, color=color)}</span>'


def placeholder(size):
    """단색 흐름 보드용: 아이콘 자리만."""
    return f'<span style="width: {size}px; height: {size}px; flex: none; border-radius: 50%; display: block; background: var(--sc2); box-shadow: 0 0 0 1px var(--line2)"></span>'


def theme_row(color=True, sel=DEFAULT):
    """설정 › 테마 안의 「앱 아이콘」 행: 오른쪽에 지금 아이콘(DuckDuckGo)."""
    ico = BY_ID[sel]
    th = round_icon(ico, 32, color)
    return (f'<button type="button" style="width: 100%; min-height: 56px; border: 0; background: transparent; display: flex; align-items: center; gap: 12px; padding: 6px 4px; text-align: left; box-sizing: border-box; color: var(--ink)">'
            f'<span style="width: 36px; height: 36px; flex: none; border-radius: 10px; background: var(--sc); display: inline-flex; align-items: center; justify-content: center; color: var(--ink2)">{ic("image", 18)}</span>'
            f'<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 600">앱 아이콘</span>'
            f'<span style="font-size: 12px; color: var(--ink2)">{ico["name"]} · 시작 화면도 함께</span></span>'
            f'{th}<span style="color: var(--ink2)">{ic("chevr", 18)}</span></button>')


def cell(ico, on, size=64, ring=True, color=True):
    """격자 한 칸: 아이콘(원) + 아래 이름. 고른 것 = 바이올렛 바깥 테(테마 카드와 같은 --focus), 이름 굵게."""
    rg = f"box-shadow: 0 0 0 3px var(--bg), 0 0 0 6px var(--focus); " if (on and ring) else ""
    return (f'<button type="button" aria-pressed="{"true" if on else "false"}" aria-label="{ico["name"]}{" · 지금 아이콘" if on else ""}" '
            f'style="border: 0; background: transparent; color: var(--ink); padding: 8px 2px 6px; display: flex; flex-direction: column; align-items: center; gap: 10px; min-height: 120px; border-radius: 16px">'
            f'<span style="border-radius: 50%; {rg}display: block">{round_icon(ico, size, color)}</span>'
            f'<span style="font-size: 13px; line-height: 1.35; text-align: center; word-break: keep-all; {"font-weight: 700" if on else "color: var(--ink2)"}">{ico["name"]}</span></button>')


def grid(sel=DEFAULT, cols=3, s=None, hl=None, color=True):
    out = ""
    for x in ICONS:
        c = cell(x, x["id"] == sel, color=color)
        if s and hl == x["id"]:
            c = s.H("icon-" + x["id"], c, 16)
        out += c
    return f'<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 8px 6px">{out}</div>'


NOTE = "홈 화면 아이콘과 앱 시작 화면이 함께 바뀌어요. 알림 아이콘은 그대로예요."


def picker_body(sel=DEFAULT, cols=3, s=None, hl=None, color=True):
    return (f'<span style="font-size: 13px; line-height: 1.55; color: var(--ink2)">{NOTE}</span>'
            + grid(sel, cols, s, hl, color))


def splash_mini(ico, w=232, h=150, color=True):
    """대화상자 안 시작 화면 미리보기(정지). 움직임은 「스플래시」 보드에서 재생."""
    return (f'<div role="img" aria-label="{ico["name"]} 시작 화면 미리보기" style="width: {w}px; height: {h}px; margin: 0 auto; border-radius: 14px; background: var(--bg); '
            f'box-shadow: 0 0 0 1px var(--line); display: flex; align-items: center; justify-content: center; position: relative">'
            f'{round_icon(ico, 76, color)}'
            f'<span style="position: absolute; right: 8px; bottom: 8px; display: inline-flex; align-items: center; gap: 4px; font-size: 11px; font-weight: 600; color: var(--ink2)">{ic("restore", 12)}한 번 더</span></div>')


APPLY = '<button type="button" style="min-height: 44px; border: 0; border-radius: 999px; background: var(--act); color: var(--onAct); padding: 0 18px; font-size: 14px; font-weight: 600">아이콘 바꾸기</button>'


def confirm_dialog(ico, s=None, color=True):
    """확인 대화상자(Signal · DuckDuckGo · Firefox 공통). 제목 = 무엇이 바뀌나, 본문 = 앱이 닫힘 · 반영 지연."""
    return (f'<div style="position: absolute; inset: 0; z-index: 6; background: var(--scrim); display: flex; align-items: center; justify-content: center; padding: 0 24px">'
            f'<div role="dialog" aria-modal="true" aria-label="앱 아이콘 바꾸기" style="width: 100%; max-width: 320px; box-sizing: border-box; background: var(--surf); border-radius: 28px; padding: 22px 22px 14px; display: flex; flex-direction: column; gap: 14px">'
            f'{splash_mini(ico, color=color)}'
            f'<h2 style="margin: 0; font: 700 19px/1.35 {SANS}">「{ico["name"]}」{ro(ico["name"])[len(ico["name"]):]} 바꿀까요?</h2>'
            f'<p style="margin: 0; font-size: 14px; line-height: 1.6; color: var(--ink2)">바꾸면 앱이 닫혀요. 다시 열면 새 아이콘과 시작 화면으로 시작해요. 홈 화면에는 몇 초 뒤에 보일 수 있어요.</p>'
            f'<div style="display: flex; justify-content: flex-end; gap: 6px; padding-top: 4px">'
            f'<button type="button" style="min-height: 44px; border: 0; border-radius: 999px; background: transparent; color: var(--ink); padding: 0 14px; font-size: 14px; font-weight: 600">취소</button>'
            + (s.H("apply", APPLY, 999, False) if s else APPLY) + '</div></div></div>')


def fail_snackbar():
    """바꾸지 못했을 때(Firefox). 토스트 자리, 다시 시도."""
    return (f'<div role="status" style="position: absolute; left: 16px; right: 16px; bottom: 24px; z-index: 5; background: var(--tst); color: var(--onTst); border-radius: 14px; padding: 12px 14px; display: flex; align-items: center; gap: 10px; font-size: 14px">'
            f'<span style="flex: 1">아이콘을 바꾸지 못했어요</span><span style="font-weight: 700; color: var(--tstAct)">다시 시도</span></div>')


def next_launch(ico, color=True):
    """결과: 다시 열면 고른 아이콘의 시작 화면(정지 장면)."""
    return (f'<div style="flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; background: var(--bg)">'
            f'{round_icon(ico, 120, color)}'
            f'<span style="font-size: 13px; color: var(--ink2)">다시 열면 · {ico["name"]} 시작 화면</span></div>')
