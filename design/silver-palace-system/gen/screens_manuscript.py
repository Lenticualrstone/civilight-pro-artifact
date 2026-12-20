"""원고(채팅형 시나리오 에디터) — 본문 · 입력란 세 모드 · 꾹 누름 메뉴 · 펼친 화면.

범위 근거: docs/00-scope.md 2절 「채팅형 시나리오 에디터」, 4절 「인물 대표색 보이기」(기본 꺼짐).
참고: research/sp-visual-survey.md 공통 문법(자막), research/mind-palace-evidence-board-ui.md 7.5,
      research/bioshock-and-victorian-game-ui.md 16.2(원고 · 사이드 패널), research/sp-launch-ui-screens.md 5 · 20절,
      research/reverse1999-ui.md 2.9(반 접힌 종이 다이얼로그).

블록 셋: 대사(프로필 + 텍스트) · 지침(텍스트, 점선) · 장면(텍스트, 각진 사각). 모두 같은 방향 정렬, 새 블록은 아래에 붙는다.
"""
import re

from base import phone, wide, ic, star4, rule, medal, quill, use

PREFIX = "ms-"

# ───────── 이 모듈 전용 작은 아이콘(메뉴용) — base.ic와 같은 선 굵기 · 모양 ─────────
_MI = {
    "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
    "ins": '<path d="M4 6h16M4 11h16"/><path d="M12 14v7M8.5 17.5h7"/>',
    "swap": '<path d="M5 6h14" stroke-dasharray="2 2.4"/><path d="M5 12h14" stroke-dasharray="2 2.4"/><path d="M5 18h9"/><path d="M17 15.5l2.5 2.5-2.5 2.5"/>',
    "trash": '<path d="M4.5 7h15M9.5 7V4.5h5V7M6.5 7l1 13h9l1-13M10 11v5.5M14 11v5.5"/>',
    "img": '<rect x="3.5" y="5" width="17" height="14" rx="1.5"/><circle cx="9" cy="10" r="1.8"/><path d="M4 17l5-4.5 4 3.5 3-2.5 4 3.5"/>',
}


def mi(name, size=16, sw=1.6):
    body = re.sub(r"<(\w+)([^<>]*?)/>", r"<\1\2></\1>", _MI[name])
    return (f'<svg class="ic" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


CSS = """
/* 대비 보정: 금 이름 · 은 메타 · 위험 글자는 무대 바탕과 섞어 4.5:1 이상을 지킨다(sp-launch 5절 X5 「흰 자막 대비」 비판) */
.ms-v{display:contents;--ms-nm:color-mix(in srgb,var(--mk) 66%,var(--ink));--ms-mt:color-mix(in srgb,var(--mt) 62%,var(--ink));--ms-dng:color-mix(in srgb,var(--cr) 74%,var(--ink))}
/* 인물 대표색(위키 문서의 색상 시안지 하나) — 「인물 대표색 보이기」를 켰을 때만 프로필 테 · 입력란 화자 원 · 화자 목록에 */
.ms-c-rian{--who:light-dark(#3A6EA5,#90B8E6)}
.ms-c-ed{--who:light-dark(#2E7D6B,#7FC8B4)}
.ms-c-mg{--who:light-dark(#A23E5E,#E58FA9)}

/* 공통: 아래에 붙는 원고 줄 */
.ms-log{height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding:6px 0 2px;-webkit-mask-image:linear-gradient(transparent,#000 28px);mask-image:linear-gradient(transparent,#000 28px)}
.ms-av{width:28px;height:28px;border-radius:50%;flex:none;display:grid;place-items:center;font-family:var(--fsr);font-size:12px;font-weight:500;
 background:var(--sf2);color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}
.ms-av.c{box-shadow:none;outline:1.5px solid var(--who);outline-offset:1.5px}
.ms-av.s{width:20px;height:20px;font-size:10px}
.ms-av.l{width:36px;height:36px;font-size:14px}
.ms-nm{color:var(--ms-nm);font-weight:500}
.ms-ro{color:var(--ms-mt);font-size:10.5px}

/* 입력란: 모드 막대(왼쪽에 짧게, 보내기 위는 비움) + 한 줄 */
.ms-cmp{flex:none;padding:6px 10px 12px;position:relative;z-index:4;background:var(--bg)}
.ms-mode{display:inline-flex;font-size:11px;margin:0 0 7px 2px;box-shadow:inset 0 0 0 1px var(--ln);border-radius:13px;padding:2px;height:24px;align-items:center}
.ms-mode span{padding:0 9px;height:20px;line-height:20px;border-radius:10px;color:var(--ink2)}
.ms-mode span.on{background:var(--ink);color:var(--bg)}
.ms-row{display:flex;align-items:center;gap:8px}
.ms-lead{width:36px;height:36px;flex:none;display:grid;place-items:center;border-radius:50%;color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}
.ms-fld{flex:1;min-width:0;height:38px;display:flex;align-items:center;padding:0 14px;color:var(--ink2);font-size:12px;white-space:nowrap;overflow:hidden}
.ms-f-line{border-radius:19px;box-shadow:inset 0 0 0 1px var(--ln)}
.ms-f-dir{border-radius:8px;border:1px dashed var(--ink2);padding:0 12px}
.ms-f-scn{border-radius:2px;box-shadow:inset 0 0 0 1.5px var(--ink);padding-left:18px;position:relative;font-family:var(--fsr)}
.ms-f-scn::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--ink)}
.ms-f-tall{height:auto;min-height:38px;flex-direction:column;align-items:stretch;justify-content:center;padding:6px 12px;gap:5px;white-space:normal}
.ms-snd{width:36px;height:36px;border-radius:50%;background:var(--pr);color:var(--onpr);display:grid;place-items:center;flex:none}
.ms-snd.off{background:var(--sf2);color:var(--ink2)}
.ms-caret{display:inline-block;width:1.5px;height:15px;background:var(--ac);vertical-align:-3px;margin-left:1px}
.ms-typed{color:var(--ink)}
.ms-att{display:inline-flex;align-items:center;gap:5px;height:22px;padding:0 8px;border-radius:4px;background:var(--sf2);font-size:10.5px;color:var(--ink);align-self:flex-start}
.ms-att .k{color:var(--ink2)}

/* ① 조용한 잉크 — 지금 앱과 가깝게 */
.ms-q .ms-b{display:flex;gap:8px;align-items:flex-start;margin:0 0 10px}
.ms-q .ms-b .who{font-size:10.5px;color:var(--ink2);margin:0 0 2px 2px}
.ms-q .ms-b .tx{background:var(--sf2);border-radius:4px 14px 14px 14px;padding:7px 11px;font-size:12.5px}
.ms-q .dir{margin-left:0}

/* ② 게임 자막 문법 — 상자 없이 「이름 | 역할」, 초상은 메달처럼 작게 */
.ms-sb .ms-b{margin:0 0 13px;position:relative}
.ms-sb .ms-b .hd{display:flex;align-items:center;gap:7px;font-size:11.5px}
.ms-sb .ms-b .hd .ms-av{width:24px;height:24px;font-size:11px}
.ms-sb .ms-b .hd i{flex:1;height:1px;background:linear-gradient(90deg,color-mix(in srgb,var(--mk) 55%,transparent),transparent 80%)}
.ms-sb .ms-b p{font-family:var(--fsr);font-size:13.5px;line-height:1.6;margin:3px 0 0 31px;color:var(--ink)}
.ms-sb .ms-b.now::before{content:"";position:absolute;left:-30px;right:-30px;top:-14px;bottom:-14px;z-index:-1;
 background:radial-gradient(60% 75% at 30% 50%,color-mix(in srgb,var(--ink) 7%,transparent),transparent 70%)}
body[data-lv="1"] .ms-sb .ms-b.now::before{display:none}
.ms-sb .ms-dir{margin:0 0 13px 31px;padding:5px 10px;border:1px dashed var(--ln);border-radius:6px;font-size:11.5px;color:var(--ink2)}
.ms-sb .ms-scn{margin:2px 0 14px;padding:7px 11px 8px;box-shadow:inset 0 0 0 1px var(--ink2);border-radius:0;font-family:var(--fsr);font-size:12px}
.ms-sb .ms-scn .k{display:block;font-family:var(--fs);font-size:9.5px;letter-spacing:.14em;color:var(--ms-nm);margin-bottom:1px}

/* ③ 동화책 무대 — 장면 = 책 장 머리 */
.ms-bk .ms-ch{position:relative;margin:2px 0 14px;padding:12px 14px 11px;text-align:center;border:1px solid var(--mk);outline:1px solid color-mix(in srgb,var(--mk) 45%,transparent);outline-offset:-5px;background:var(--sf)}
.ms-bk .ms-ch .k{font-size:9.5px;letter-spacing:.16em;color:var(--ink2)}
.ms-bk .ms-ch .pl{font-family:var(--fd);font-size:21px;line-height:1.15;margin:3px 0 1px;color:var(--ink)}
.ms-bk .ms-ch .tm{font-family:var(--fsr);font-size:11px;color:var(--ink2)}
.ms-bk .ms-ch .tx{font-family:var(--fsr);font-size:12px;margin-top:6px;text-align:left;color:var(--ink)}
.ms-bk .ms-ch .ql{position:absolute;right:6px;bottom:4px;color:var(--mk);opacity:.8}
.ms-bk .ms-ch .ms-r{margin:4px auto 0;width:70%}
.ms-bk .ms-b{display:flex;gap:9px;align-items:flex-start;margin:0 0 10px}
.ms-bk .ms-b .who{font-size:11px;margin:0 0 2px 2px;display:flex;align-items:center;gap:5px}
.ms-bk .ms-b .who .badge-dia{width:5px;height:5px}
.ms-bk .ms-b .tx{background:var(--pp);color:var(--ppi);box-shadow:inset 0 0 0 1px var(--hl);border-radius:2px 12px 12px 12px;padding:7px 11px;font-family:var(--fsr);font-size:12.5px}
.ms-bk .ms-dir{border:1px dashed var(--ln);border-radius:8px;padding:6px 10px;font-size:11.5px;color:var(--ink2);margin:0 0 10px}

/* ④ 숯빛 단서판 — 장면 = 사건 카드 */
.ms-bd .ms-rose{position:absolute;left:50%;top:40%;transform:translate(-50%,-50%);color:var(--ink);pointer-events:none}
.ms-bd .ms-case{position:relative;margin:4px 6px 16px;padding:9px 12px 12px}
.ms-bd .ms-case .k{font-size:9.5px;letter-spacing:.14em;color:color-mix(in srgb,var(--ppi) 85%,var(--pp));display:flex;gap:6px;align-items:center}
.ms-bd .ms-case b{display:block;font-family:var(--fsr);font-size:13.5px;font-weight:600;margin:2px 0 3px}
.ms-bd .ms-case .tx{font-size:12px;line-height:1.5}
.ms-bd .ms-case .pin{position:absolute;left:50%;top:-4px;width:9px;height:9px;border-radius:50%;background:var(--ink2);box-shadow:0 2px 3px -1px #000;transform:translateX(-50%)}
.ms-bd .ms-b{display:flex;gap:8px;align-items:flex-start;margin:0 0 10px;position:relative;z-index:1}
.ms-bd .ms-b .who{font-size:11px;margin:0 0 2px 2px}
.ms-bd .ms-b .tx{background:var(--sf);box-shadow:inset 0 0 0 1px var(--hl);border-radius:3px 12px 12px 12px;padding:7px 11px;font-size:12.5px}
.ms-bd .ms-dir{position:relative;margin:0 14px 12px;padding:6px 10px;border:1px dashed var(--ink2);border-radius:4px;font-size:11.5px;color:var(--ink2);background:var(--bg)}
.ms-bd .ms-dir .e{position:absolute;top:50%;width:6px;height:6px;margin-top:-3px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 1px var(--ink2)}

/* ⑤ 라일락 선화 — 지금 쓰는 장면만 또렷하게 */
.ms-li .ms-b{display:flex;gap:8px;align-items:flex-start;margin:0 0 9px}
.ms-li .ms-b .who{font-size:10.5px;color:var(--ink2);margin:0 0 2px 2px}
.ms-li .ms-b .tx{border-radius:4px 14px 14px 14px;padding:6px 11px;font-size:12.5px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--ln)}
.ms-li .past .ms-b .tx{color:var(--ink2);background:transparent;box-shadow:none;padding:1px 4px 0}
.ms-li .past .ms-dir{color:var(--ink2);border-color:var(--hl)}
.ms-li .past .ms-av{background:transparent;color:var(--ink2)}
.ms-li .past .ms-scn{box-shadow:inset 0 0 0 1px var(--ln)}
.ms-li .past{padding-bottom:4px}
.ms-li .ms-dir{border:1px dashed var(--ln);border-radius:8px;padding:5px 10px;font-size:11.5px;color:var(--ink2);margin:0 0 9px}
.ms-li .ms-scn{margin:2px 0 10px;padding:6px 11px;border-radius:1px;font-family:var(--fsr);font-size:11.5px;background:var(--sf2)}
.ms-li .ms-scn.big{position:relative;padding:0 12px 9px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--ink);font-size:12px;overflow:hidden}
.ms-li .ms-scn.big .art{display:block;width:calc(100% + 24px);margin:0 -12px 6px;height:38px;color:var(--ln)}
.ms-li .ms-scn.big .k{display:block;font-family:var(--fs);font-size:9.5px;letter-spacing:.12em;color:var(--ink2);margin-top:0}
body[data-lv="1"] .ms-li .ms-scn.big .k{margin-top:8px}
.ms-li .ms-fold{display:flex;align-items:center;gap:8px;font-size:10px;color:var(--ink2);margin:0 0 8px}
.ms-li .ms-fold i{flex:1;height:1px;background:var(--hl)}
.ms-li .ms-av.now{outline:1.5px solid var(--ac);outline-offset:1.5px;box-shadow:none}

/* ⑥ 가운데 읽기 기둥 — 상자 없이 색 · 들여쓰기 · 구분선 (선리스 스카이) */
.ms-col .ms-log{padding:6px 14px 2px}
.ms-col .ms-b{margin:0 0 11px}
.ms-col .ms-b .hd{display:flex;align-items:center;gap:6px;font-size:11px}
.ms-col .ms-b p{font-size:13px;line-height:1.62;margin:2px 0 0 26px}
.ms-col .ms-dir{margin:0 0 11px 26px;padding:4px 9px;border:1px dashed var(--ln);border-radius:5px;font-size:11.5px;color:var(--ink2)}
.ms-col .ms-scn{margin:4px 0 12px;padding:7px 10px;border-top:1.5px solid var(--ink);border-bottom:1px solid var(--ink);font-family:var(--fsr);font-size:12px;display:flex;gap:10px;align-items:baseline}
.ms-col .ms-scn .k{font-family:var(--fs);font-size:9.5px;letter-spacing:.14em;color:var(--ink2);flex:none}
.ms-col .ms-b.last{position:relative}
.ms-col .ms-b.last::before{content:"";position:absolute;left:-10px;top:3px;bottom:3px;width:2px;background:var(--ac)}
.ms-col .ms-div{display:flex;align-items:center;gap:6px;margin:0 0 10px;color:var(--mk)}
.ms-col .ms-div i{flex:1;height:1px;background:var(--hl)}

/* 꾹 누름 — 들린 블록 */
.ms-dim{position:absolute;inset:0;z-index:6;background:color-mix(in srgb,#000 38%,transparent)}
.ms-log.nm{-webkit-mask-image:none;mask-image:none}
.ms-upw{position:relative;z-index:8;margin:0 -6px 10px}
.ms-lift{display:flex;gap:8px;align-items:flex-start;padding:6px;border-radius:12px;background:var(--sf);
 box-shadow:0 14px 28px -12px rgba(0,0,0,.55),0 0 0 1px var(--ln);transform:scale(1.03)}
.ms-lift .who{font-size:10.5px;color:var(--ink2);margin:0 0 2px 2px}
.ms-lift .tx{background:var(--sf2);border-radius:4px 14px 14px 14px;padding:7px 11px;font-size:12.5px}
.ms-lift.cnr{border-radius:0;transform:none;box-shadow:0 14px 28px -12px rgba(0,0,0,.7)}
/* 조용히: 작은 메뉴 카드 */
.ms-menu{position:absolute;z-index:8;right:2px;top:calc(100% + 6px);width:178px;background:var(--sf);border-radius:12px;padding:5px 0;box-shadow:0 14px 30px -14px rgba(0,0,0,.6),0 0 0 1px var(--hl)}
.ms-menu div{display:flex;align-items:center;gap:10px;height:35px;padding:0 14px;font-size:12.5px}
.ms-menu div .ic{color:var(--ink2)}
.ms-menu hr{border:0;height:1px;background:var(--hl);margin:4px 0}
.ms-menu .dng,.ms-menu .dng .ic{color:var(--ms-dng)}
/* 실버 팰리스: 오른쪽 어두운 반투명 선택지 막대 */
.ms-chs{position:absolute;z-index:8;right:0;width:196px;display:flex;flex-direction:column;gap:5px}
.ms-upw .ms-chs{right:-10px;top:calc(100% + 10px)}
.ms-ch1{position:relative;display:flex;align-items:center;gap:9px;height:34px;padding:0 14px 0 22px;font-size:12.5px;
 background:light-dark(color-mix(in srgb,var(--ink) 88%,transparent),color-mix(in srgb,color-mix(in srgb,var(--ink) 17%,var(--bg)) 94%,transparent));color:light-dark(var(--bg),var(--ink));
 clip-path:polygon(12px 0,100% 0,100% 100%,12px 100%,0 50%)}
.ms-ch1 .ic{opacity:.75}
.ms-ch1.hi{box-shadow:inset 0 -1px 0 var(--mk)}
body[data-lv="1"] .ms-ch1.hi::after{display:none}
.ms-ch1.hi::after{content:"";position:absolute;left:10px;top:50%;width:5px;height:5px;margin-top:-2.5px;transform:rotate(45deg);background:var(--mk)}
.ms-ch1.dng{color:light-dark(color-mix(in srgb,var(--cr) 35%,var(--bg)),var(--ms-dng))}
.ms-ch1.dng .ic{opacity:1}
.ms-dim.deep{background:linear-gradient(180deg,rgba(0,0,0,.3) 0,rgba(0,0,0,.3) 30%,rgba(0,0,0,.9) 45%,rgba(0,0,0,.93) 100%)}
.ms-dim.deep~.ms-chs .ms-ch1{background:color-mix(in srgb,#fff 15%,transparent);color:#fff}
.ms-dim.deep~.ms-chs .ms-ch1.dng{color:color-mix(in srgb,var(--cr) 40%,#fff)}
/* 지우기 확인 — 조용히 */
.ms-cf{position:absolute;left:20px;right:20px;top:50%;transform:translateY(-50%);z-index:8;background:var(--sf);border-radius:16px;padding:18px 18px 10px;box-shadow:0 20px 40px -20px rgba(0,0,0,.6)}
.ms-cf b.t{display:block;font-size:15px;font-weight:600;margin-bottom:10px}
.ms-cf .qt{border-left:2px solid var(--ln);padding:1px 0 1px 10px;font-size:12px;color:var(--ink2);margin-bottom:8px}
.ms-cf .qt b{color:var(--ink);font-weight:500}
.ms-cf .nt{font-size:11.5px;color:var(--ink2)}
.ms-cf .bt{display:flex;justify-content:flex-end;gap:4px;margin-top:10px}
.ms-cf .bt span{height:36px;display:inline-flex;align-items:center;padding:0 14px;font-size:12.5px;font-weight:500}
.ms-cf .bt .dng{color:var(--ms-dng);font-weight:600}
/* 지우기 확인 — 자막 + 선택지 막대 */
.ms-sq{position:absolute;z-index:8;left:18px;right:18px}
.ms-sq .hd{display:flex;align-items:center;gap:7px;font-size:11.5px;color:#fff}
.ms-sq .hd i{flex:1;height:1px;background:linear-gradient(90deg,var(--mk),transparent 85%)}
.ms-sq p{font-family:var(--fsr);font-size:15px;color:#fff;margin:4px 0 2px}
.ms-sq .nt{font-size:11px;color:#fff;opacity:.85}
.ms-sq .qt{margin-top:9px;padding:6px 10px;border-left:2px solid var(--mk);background:color-mix(in srgb,#000 35%,transparent);font-size:11.5px;color:#fff}
.ms-sq .qt b{font-weight:500}

/* 화자 고르기 · 첨부 */
.ms-pop{position:absolute;z-index:8;left:10px;width:208px;background:var(--sf);border-radius:12px;padding:6px 0;box-shadow:0 16px 30px -14px rgba(0,0,0,.7),0 0 0 1px var(--hl)}
.ms-pop .h{font-size:10px;letter-spacing:.1em;color:var(--ink2);padding:4px 14px 4px}
.ms-pop .r{display:flex;align-items:center;gap:10px;height:44px;padding:0 14px}
.ms-pop .r b{font-weight:500;font-size:12.5px;display:block;line-height:1.2}
.ms-pop .r span.s{font-size:10.5px;color:var(--ink2)}
.ms-pop .r.on{background:color-mix(in srgb,var(--ac) 10%,transparent)}
.ms-pop .r .ck{margin-left:auto;color:var(--ac)}
.ms-pop .dt{width:8px;height:8px;border-radius:50%;background:var(--who);flex:none;margin-left:auto}
.ms-pop .r.on .dt{margin-left:0}
.ms-sht{position:absolute;left:0;right:0;bottom:0;z-index:8;background:var(--sf);border-radius:18px 18px 0 0;padding:8px 16px 16px;box-shadow:0 -12px 30px -18px rgba(0,0,0,.5)}
.ms-sht .grab{width:34px;height:4px;border-radius:2px;background:var(--ln);margin:0 auto 10px}
.ms-sht .two{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}
.ms-sht .two span{height:58px;border-radius:10px;box-shadow:inset 0 0 0 1px var(--ln);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:11.5px}
.ms-sht .two span.on{box-shadow:inset 0 0 0 1.5px var(--ink)}

/* 펼친 화면 */
.ms-w{position:absolute;inset:0;display:flex}
.ms-wp{width:206px;flex:none;background:var(--ink);color:var(--bg);display:flex;flex-direction:column;padding:16px 12px 12px}
.ms-wp .pt{font-family:var(--fd);font-size:19px;line-height:1.15;padding:0 4px}
.ms-wp .ps{font-size:10px;opacity:.75;padding:2px 4px 10px}
.ms-wp .b3{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-bottom:9px}
.ms-wp .b3 span{height:30px;font-size:10.5px;border-radius:15px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--bg) 35%,transparent);display:grid;place-items:center}
.ms-wp .sr{height:28px;border-radius:14px;background:color-mix(in srgb,var(--bg) 12%,transparent);display:flex;align-items:center;gap:7px;padding:0 10px;font-size:11px;opacity:.9;margin-bottom:8px}
.ms-wp .it{display:flex;align-items:center;gap:9px;height:28px;padding:0 8px;border-radius:6px;font-size:12px}
.ms-wp .it.on{background:color-mix(in srgb,var(--bg) 14%,transparent);font-weight:500}
.ms-wp .lb{font-size:9.5px;letter-spacing:.12em;opacity:.7;padding:8px 8px 2px}
.ms-wp .dc{height:24px;display:flex;align-items:center;gap:7px;padding:0 8px;font-size:11.5px;opacity:.88;border-radius:5px}
.ms-wp .dc.on{opacity:1;background:color-mix(in srgb,var(--bg) 10%,transparent)}
.ms-wp .dc .n{font-family:var(--fl);font-size:12px;color:color-mix(in srgb,var(--mk) 50%,var(--bg));width:14px}
.ms-wm{flex:1;min-width:0;display:flex;flex-direction:column;position:relative}
.ms-wm .top{border-bottom:1px solid var(--hl)}
.ms-wc{width:360px;margin:0 auto;flex:1;min-height:0;display:flex;flex-direction:column}
"""

# ───────── 내용 ─────────
WHO = {"리안": ("탐정", "rian"), "에드먼드": ("집사", "ed"), "마거릿": ("감찰관", "mg")}

S1 = [("scene", "동쪽 회랑 · 이른 아침", "창 너머로 안개가 낮게 깔렸다."),
      ("line", "에드먼드", "연회가 끝난 뒤 은 식기를 센 건 저 혼자였습니다."),
      ("line", "리안", "그럼 마지막으로 본 사람도 당신이겠군요."),
      ("dir", None, "리안은 대답 대신 식기장 자물쇠를 들여다본다."),
      ("line", "에드먼드", "…자물쇠는 처음부터 잠겨 있었습니다.")]
S2 = [("scene", "왕궁 연회장 · 같은 날 정오", "식탁보 위에 은 식기 자리만 비어 있다."),
      ("line", "마거릿", "왕립 감찰원에서 왔어요. 실버리움 장부부터 보여 주세요."),
      ("line", "리안", "장부라면 동쪽 회랑 금고에 있습니다.")]


def _v(body):
    return f'<div class="ms-v">{body}</div>'


def av(name, cls="", color=False):
    k = WHO[name][1]
    c = f" c ms-c-{k}" if color else ""
    return f'<span class="ms-av{c} {cls}">{name[0]}</span>'


def top(title, fd=False, right=("search", "more")):
    t = f'<span class="t{" fd" if fd else ""}">{title}</span>'
    return f'<div class="top"><span class="ib">{ic("menu")}</span>{t}' + "".join(f'<span class="ib">{ic(r)}</span>' for r in right) + "</div>"


def composer(mode="line", who="리안", color=False, typed="", extra=""):
    """입력란. mode = line(대사) · dir(지침) · scn(장면). 왼쪽: 대사 = 화자 프로필, 지침 = 첨부, 장면 = 없음."""
    on = {"line": 0, "dir": 1, "scn": 2}[mode]
    bar = '<div class="ms-mode">' + "".join(f'<span{" class=on" if i == on else ""}>{t}</span>' for i, t in enumerate(("대사", "지침", "장면"))) + "</div>"
    ph = {"line": f"{who}의 대사", "dir": "지침을 적어요", "scn": "장소 · 때 · 분위기를 적어요"}[mode]
    txt = f'<span class="ms-typed">{typed}</span><span class="ms-caret"></span>' if typed else ph
    if mode == "line":
        lead = av(who, "l", color)
        fld = f'<span class="ms-fld ms-f-line">{txt}</span>'
    elif mode == "dir":
        lead = f'<span class="ms-lead">{ic("clip", 18)}</span>'
        if extra:
            fld = f'<span class="ms-fld ms-f-dir ms-f-tall">{extra}<span>{txt}</span></span>'
        else:
            fld = f'<span class="ms-fld ms-f-dir">{txt}</span>'
    else:
        lead = ""
        fld = f'<span class="ms-fld ms-f-scn">{txt}</span>'
    snd = f'<span class="ms-snd{"" if typed else " off"}">{ic("send", 16)}</span>'
    return f'<div class="ms-cmp">{bar}<div class="ms-row">{lead}{fld}{snd}</div></div>'


# ───────── 1 · 원고 본문 ─────────
def quiet_blocks(blocks, color=False):
    out = []
    for kind, a, t in blocks:
        if kind == "scene":
            out.append(f'<div class="scene">{a}. {t}</div>')
        elif kind == "dir":
            out.append(f'<div class="dir">{t}</div>')
        else:
            out.append(f'<div class="ms-b">{av(a, "", color)}<div><div class="who">{a}</div><div class="tx">{t}</div></div></div>')
    return "".join(out)


def v_quiet():
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-q"><div class="ms-log">{quiet_blocks(S1[1:] + S2, color=True)}</div></div>
{composer("line", "리안", color=True)}"""
    return phone(_v(body), "ink", False, label="원고 · 조용한 잉크 · 지금 앱 그대로 + 대표색 테",
                 sub="지금 앱의 말풍선 · 점선 지침 · 먹 띠 장면을 그대로 두고, 「인물 대표색 보이기」를 켰을 때(기본 꺼짐) 프로필과 입력란 화자 원에만 가는 테가 생긴다. 장식 0.")


def v_subtitle():
    out = []
    for kind, a, t in S1 + S2[:2]:
        if kind == "scene":
            out.append(f'<div class="ms-scn"><span class="k">장면 · {a}</span>{t}</div>')
        elif kind == "dir":
            out.append(f'<div class="ms-dir">{t}</div>')
        else:
            ro = WHO[a][0]
            out.append(f'<div class="ms-b"><div class="hd">{av(a)}<span><span class="ms-nm">{a}</span> <span class="ms-ro">| {ro}</span></span><i class="o2"></i></div><p>{t}</p></div>')
    out[-1] = out[-1].replace('class="ms-b"', 'class="ms-b now"')
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-sb"><div class="ms-log">{''.join(out)}</div></div>
{composer("line", "리안")}"""
    return phone(_v(body), "vault", True, label="원고 · 기억 금고 · 게임 자막 문법을 원고 줄로",
                 sub="상자 없는 「이름 | 역할」 줄 + 명조 대사. 기준 화면과 달리 초상을 메달처럼 작게 살리고, 장면은 테만 있는 각진 칸. 자막 대비 비판(X5)에 따라 글자 뒤에 그림 없이 검은 바탕 · 본문 대비 15:1. 마지막 줄 뒤 아주 옅은 스포트라이트(먹 7%)는 장식 단계에서 꺼진다.")


def v_book():
    scn = S2[0]
    place, tm = scn[1].split(" · ")
    ch = (f'<div class="ms-ch"><div class="k">장면</div><div class="pl">{place}</div><div class="tm">{tm}</div>'
          f'<div class="o2">{rule("center", cls="ms-r")}</div><div class="tx">{scn[2]}</div><span class="ql o2">{quill(20, "currentColor")}</span></div>')
    out = []
    for kind, a, t in S1[2:]:
        if kind == "dir":
            out.append(f'<div class="ms-dir">{t}</div>')
        elif kind == "line":
            out.append(f'<div class="ms-b">{av(a)}<div><div class="who"><span class="badge-dia o2"></span><span>{a}</span></div><div class="tx">{t}</div></div></div>')
    for kind, a, t in S2[1:]:
        out.append(f'<div class="ms-b">{av(a)}<div><div class="who"><span class="badge-dia o2"></span><span>{a}</span></div><div class="tx">{t}</div></div></div>')
    body = f"""<div class="top"><span class="ib">{ic("menu")}</span><span class="t"><span class="capk">제2장</span>&nbsp; <span class="fd" style="font-size:16px">연회 다음 날</span></span><span class="ib">{ic("search")}</span><span class="ib">{ic("more")}</span></div>
<div class="body ms-bk"><div class="ms-log">{''.join(out[:3])}{ch}{''.join(out[3:])}</div></div>
{composer("line", "리안")}"""
    return phone(_v(body), "book", False, label="원고 · 동화책 · 장면 = 책의 장 머리",
                 sub="장면 블록이 금 겹테 각진 칸 + 장소 이름 제목체 + 때(명조)로 펼친 책의 장 머리가 된다. 깃펜 · 가운데 메달 괘선 · 이름 앞 마름모는 장식(o2). 금 글자는 대비가 모자라 이름은 먹, 금은 테와 표식에만.")


def board_blocks(blocks, color=True):
    def case(a, t, tilt="tilt3"):
        place, tm = a.split(" · ")
        return (f'<div class="card tornb {tilt} ms-case"><span class="pin o2"></span><div class="k">장면 <span>·</span> {tm}</div>'
                f'<b>{place}</b><div class="tx">{t}</div></div>')
    out = []
    for kind, a, t in blocks:
        if kind == "scene":
            out.append(case(a, t))
        elif kind == "dir":
            out.append(f'<div class="ms-dir"><span class="e o2" style="left:-4px"></span>{t}<span class="e o2" style="right:-4px"></span></div>')
        else:
            out.append(f'<div class="ms-b">{av(a, "", color)}<div><div class="who ms-nm">{a}</div><div class="tx">{t}</div></div></div>')
    return out


def col_blocks(blocks, color=False, role=False):
    out = []
    for kind, a, t in blocks:
        if kind == "scene":
            out.append(f'<div class="ms-div o2">{star4(8, fill="var(--mk)")}<i></i></div><div class="ms-scn"><span class="k">장면</span><span>{a}. {t}</span></div>')
        elif kind == "dir":
            out.append(f'<div class="ms-dir">{t}</div>')
        else:
            ro = f' <span class="ms-ro">{WHO[a][0]}</span>' if role else ""
            out.append(f'<div class="ms-b"><div class="hd">{av(a, "s", color)}<span class="ms-nm" style="color:var(--ink)">{a}</span>{ro}</div><p>{t}</p></div>')
    return out


def v_board():
    out = board_blocks(S1[1:] + S2)
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-bd"><div class="ms-rose o2">{use('sy-rose', 300, 300, style='opacity:.07')}</div><div class="ms-log">{''.join(out)}</div></div>
{composer("line", "리안", color=True)}"""
    return phone(_v(body), "board", True, label="원고 · 숯빛 단서판 · 장면 = 사건 카드",
                 sub="장면 블록이 아래가 찢긴 종이 카드(장소 굵게 · 때 라벨)가 되어 원고를 장면 단위로 끊는다. 지침 점선 양 끝의 작은 원 · 핀 · 장미창은 단서판 잇기 문법의 장식(o2). 대표색 테 켬.")


def lilac_art():
    """선화 건물 — 연회장 아치 세 개 + 샹들리에. 장식(o2)."""
    return ('<svg class="art o2" viewBox="0 0 260 40" preserveAspectRatio="xMidYMax slice" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".8">'
            '<path d="M0 39.5h260"/><path d="M40 40V22a18 18 0 0 1 36 0v18M112 40V18a18 18 0 0 1 36 0v22M184 40V22a18 18 0 0 1 36 0v18"/>'
            '<path d="M130 0v8M120 8h20M122 8l-2 6M138 8l2 6M130 8v6"/><path d="M8 40V10M252 40V10M8 10h244" stroke-dasharray="1 2.5"/></svg>')


def v_lilac():
    past = []
    for kind, a, t in S1[1:]:
        if kind == "dir":
            past.append(f'<div class="ms-dir">{t}</div>')
        else:
            past.append(f'<div class="ms-b">{av(a)}<div><div class="who">{a}</div><div class="tx">{t}</div></div></div>')
    sc = S2[0]
    cur = [f'<div class="ms-scn big">{lilac_art()}<span class="k">장면 · {sc[1]}</span>{sc[2]}</div>']
    for kind, a, t in S2[1:]:
        cls = "now" if a == "리안" else ""
        cur.append(f'<div class="ms-b">{av(a, cls)}<div><div class="who">{a}</div><div class="tx">{t}</div></div></div>')
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-li"><div class="ms-log"><div class="past">{''.join(past)}</div>
<div class="ms-fold"><i></i>지금 쓰는 장면<i></i></div>{''.join(cur)}</div></div>
{composer("line", "리안")}"""
    return phone(_v(body), "lilac", False, tag="(흐름 변경) 지난 장면을 옅게",
                 label="원고 · 라일락 선화 · 지금 쓰는 장면에 집중",
                 sub="입력란이 붙어 있는 마지막 장면만 면 · 먹 글자로 또렷하고, 그 위 장면은 테만 남은 보조 글자(4.8:1)로 물러난다. 지금 화자(입력란의 리안)만 보라 테 한 점. 장면 머리는 선화 아치(o2). 바뀌는 것: 따로 켜는 단추 없이 「지금 장면」이 저절로 정해짐 — 근거 mind-palace 7.5-2.")


def v_column():
    out = col_blocks(S1[1:] + S2)
    out[-1] = out[-1].replace('class="ms-b"', 'class="ms-b last"')
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-col"><div class="ms-log">{''.join(out)}</div></div>
{composer("line", "리안")}"""
    return phone(_v(body), "brass", False, label="원고 · 황동 · 가운데 읽기 기둥(선리스 스카이)",
                 sub="말풍선을 걷고 대사는 이름 줄 + 들여쓴 본문, 지침은 같은 들여쓰기의 점선, 장면은 위아래 먹 괘선의 각진 띠. 누를 곳 · 구분은 색 · 들여쓰기 · 선으로만(16.2). 마지막 줄 왼쪽 보라 선 = 방금 보낸 것. 장 머리 위 금 별 괘선은 장식(o2).")


# ───────── 2 · 입력란 세 모드 ─────────
SHORT = [("line", "리안", "은 식기는 모두 몇 벌이었죠?"), ("line", "에드먼드", "마흔여덟 벌입니다. 오늘 아침엔 마흔일곱이었고요."), S1[1], S1[2], S1[3], S1[4]]


def in_line():
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-q"><div class="ms-log">{quiet_blocks([S1[0]] + SHORT, True)}</div></div>
{composer("line", "리안", color=True, typed="그 열쇠는 누가 갖고 있죠")}"""
    return phone(_v(body), "ink", False, label="입력란 · 조용한 잉크 · 대사 — 왼쪽은 화자 프로필",
                 sub="입력란이 대사 블록처럼 알약. 왼쪽 프로필을 누르면 화자가 바뀐다(다음 장 ④). 모드 막대는 왼쪽에 짧게, 보내기 위는 비움. 대표색 켬이면 화자 원에 테.")


def in_dir():
    att = f'<span class="ms-att">{ic("place", 12)}<span><span class="k">장소</span> 동쪽 회랑</span>{ic("x", 11)}</span>'
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-q"><div class="ms-log">{quiet_blocks([S1[0]] + SHORT, True)}</div></div>
{composer("dir", typed="리안이 식기장 앞에 무릎을 꿇는다", extra=att)}"""
    return phone(_v(body), "ink", False, label="입력란 · 조용한 잉크 · 지침 — 왼쪽은 첨부",
                 sub="입력란이 지침 블록처럼 점선 사각. 왼쪽 클립 = 다른 문서 연결 · 이미지. 붙인 자료는 입력란 안 첫 줄에 작은 칩으로 들어가고 칸이 그만큼 커진다.")


def in_scn():
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-q"><div class="ms-log">{quiet_blocks([S1[0]] + SHORT, True)}</div></div>
{composer("scn", typed="왕궁 연회장, 같은 날 정오")}"""
    return phone(_v(body), "ink", False, label="입력란 · 조용한 잉크 · 장면 — 왼쪽 비움, 입력란이 넓어짐",
                 sub="왼쪽 버튼이 제자리 가운데로 작아져 사라지고 입력란이 그 자리까지 넓어진다(2026-12-08 확정). 모양은 장면 블록을 따라 각진 사각 + 왼쪽 먹 띠 한 줄, 글은 명조.")


def in_who():
    rows = ""
    for n in ("리안", "에드먼드", "마거릿"):
        ro, k = WHO[n]
        on = n == "에드먼드"
        rows += (f'<div class="r ms-c-{k}{" on" if on else ""}">{av(n, "", True)}<span><b>{n}</b><span class="s">{ro}</span></span>'
                 f'{"<span class=ck>" + ic("check", 16) + "</span>" if on else "<span class=dt></span>"}</div>')
    pop = f'<div class="ms-pop" style="bottom:96px"><div class="h">화자</div>{rows}</div>'
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-bd"><div class="ms-log">{''.join(board_blocks([S1[0]] + SHORT))}</div></div>
{composer("line", "에드먼드", color=True)}{pop}"""
    return phone(_v(body), "board", True, label="입력란 · 화자 바꾸기 — 숯빛 단서판",
                 sub="대사 모드에서 왼쪽 프로필을 누르면 바로 위에 이 장의 인물 목록. 대표색은 오른쪽 작은 점 하나(켬일 때만), 고른 사람은 보라 체크. 막(어둡게)은 깔지 않는다 — 원고를 보며 고르도록.")


def in_attach():
    sheet = (f'<div class="ms-sht"><div class="grab"></div><div class="two"><span class="on">{ic("wiki", 20)}문서 연결</span><span>{mi("img", 20)}이미지</span></div>'
             f'<div class="capk" style="margin:0 2px 2px">최근 문서</div><div class="list">'
             f'<div class="row"><span class="ri">{ic("place", 18)}</span><span class="rt"><b>동쪽 회랑</b><span>장소 · 왕궁 동관 2층</span></span></div>'
             f'<div class="row"><span class="ri">{ic("term", 18)}</span><span class="rt"><b>실버리움</b><span>용어 · 액체 상태 은</span></span></div>'
             f'<div class="row"><span class="ri">{ic("people", 18)}</span><span class="rt"><b>왕립 감찰원</b><span>세력</span></span></div></div></div>')
    body = f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-col"><div class="ms-log">{''.join(col_blocks([S1[0]] + SHORT))}</div></div>
{composer("dir")}<div class="scrim" style="z-index:7;background:rgba(0,0,0,.28)"></div>{sheet}"""
    return phone(_v(body), "brass", False, label="입력란 · 지침 첨부 — 황동",
                 sub="지침 모드의 클립을 누르면 아래 시트: 「문서 연결 | 이미지」 두 칸 + 최근 문서. 고르면 시트가 닫히고 입력란 첫 줄에 칩(앞 장). 장식 없음.")


# ───────── 3 · 꾹 누름 메뉴 · 지우기 확인 ─────────
MENU = [("pen", "수정", 0), ("swap", "지침으로 바꾸기", 1), ("up", "위로", 1), ("down", "아래로", 1), ("ins", "아래에 끼워 넣기", 1), ("trash", "지우기", 1)]


def _mic(n):
    return ic(n, 16) if n in ("pen",) else mi(n, 16)


def lifted(cnr=False, extra=""):
    a, t = "리안", S1[2][2]
    return (f'<div class="ms-upw"><div class="ms-lift{" cnr" if cnr else ""}">{av(a)}<div><div class="who">{a}</div><div class="tx">{t}</div></div></div>{extra}</div>')


HOLD_LOG = S1 + S2[:2]


def bg_editor(up=""):
    """원고 배경. up = 들린 블록(리안의 대사 자리에 그대로 들림)."""
    if up:
        blocks = quiet_blocks(HOLD_LOG[:2]) + up + quiet_blocks(HOLD_LOG[3:])
        log = f'<div class="ms-log nm">{blocks}</div>'
    else:
        log = f'<div class="ms-log">{quiet_blocks(HOLD_LOG)}</div>'
    return f"""{top("제2장 · 연회 다음 날")}
<div class="body ms-q">{log}</div>
{composer("line", "리안")}"""


def hold_quiet():
    menu = '<div class="ms-menu">'
    for icn, t, _ in MENU:
        if t == "지우기":
            menu += f'<hr><div class="dng">{_mic(icn)}{t}</div>'
        else:
            menu += f'<div>{_mic(icn)}{t}</div>'
    menu += "</div>"
    body = f'<div class="ms-dim" style="background:color-mix(in srgb,#000 22%,transparent)"></div>' + bg_editor(lifted(extra=menu))
    return phone(_v(body), "ink", False, label="꾹 누름 메뉴 · 조용한 잉크 · 조용히",
                 sub="꾹 누르면 블록이 제자리에서 살짝 커지며 들리고(짧은 진동) 바로 아래 작은 메뉴. 지우기만 선 아래로 떼고 진홍. 누른 채 움직이면 메뉴가 닫히고 끌기, 그냥 누르면 아무 일 없음.")


def confirm_quiet():
    a, t = "리안", S1[2][2]
    dlg = (f'<div class="ms-cf"><b class="t">블록을 지울까요?</b><div class="qt"><b>{a}</b> {t}</div>'
           f'<div class="nt">지우면 되돌릴 수 없어요.</div><div class="bt"><span>취소</span><span class="dng">지우기</span></div></div>')
    body = bg_editor() + f'<div class="scrim"></div>{dlg}'
    return phone(_v(body), "ink", True, label="지우기 확인 · 조용한 잉크 · 조용히",
                 sub="지금 앱의 확인 창 그대로. 지울 블록을 왼쪽 선 인용으로 한 번 더 보이고, 지우기 글자만 진홍(다크에서 대비 맞춘 값). 장식 0.")


def hold_choice():
    chs = '<div class="ms-chs">'
    for icn, t, _ in MENU:
        cls = " dng" if t == "지우기" else ""
        chs += f'<div class="ms-ch1{cls}">{_mic(icn)}<span>{t}</span></div>'
    chs += "</div>"
    body = '<div class="ms-dim"></div>' + bg_editor(lifted(cnr=True, extra=chs))
    return phone(_v(body), "ink", True, label="꾹 누름 메뉴 · 조용한 잉크 · 실버 팰리스 선택지 막대",
                 sub="게임의 오른쪽 어두운 반투명 선택지 막대를 그대로: 화면 오른쪽 끝에 붙은, 왼쪽 끝이 깎인 막대 여섯. 들린 블록은 네 모서리 금 꺾쇠(N23 「고른 것」). 지우기만 진홍. 라이트에서도 막대는 어둡게.")


def confirm_choice():
    a, t = "리안", S1[2][2]
    q = (f'<div class="ms-sq" style="top:306px"><div class="hd"><span>블록 지우기</span><i class="o2"></i></div>'
         f'<p>이 블록을 지울까요?</p><div class="nt">지우면 되돌릴 수 없어요.</div><div class="qt"><b>{a}</b> {t}</div></div>')
    chs = (f'<div class="ms-chs" style="top:478px"><div class="ms-ch1 dng">{mi("trash", 16)}<span>지우기</span></div>'
           f'<div class="ms-ch1 hi">{ic("x", 16)}<span>그대로 두기</span></div></div>')
    body = bg_editor() + f'<div class="ms-dim deep"></div>{q}{chs}'
    return phone(_v(body), "ink", False, label="지우기 확인 · 조용한 잉크 · 자막 질문 + 선택지 막대",
                 sub="확인 창 상자 대신 게임 대화처럼: 아래 절반을 거의 검게 덮고 질문을 자막 한 줄(흰 글자, 대비 15:1 안팎)로, 답은 오른쪽 막대 둘. 안전한 「그대로 두기」만 금 밑줄 · 마름모(장식)로 조금 더 드러낸다. 흰 글자 · 검은 막은 무대와 상관없는 고정 색.")


# ───────── 4 · 펼친 화면 ─────────
def wide_ms():
    def it(icn, t, on=False):
        return f'<div class="it{" on" if on else ""}">{ic(icn, 16)}<span>{t}</span></div>'
    def dc(n, t, on=False):
        return f'<div class="dc{" on" if on else ""}"><span class="n">{n}</span><span>{t}</span></div>'
    panel = (f'<div class="ms-wp"><div class="pt">은빛 궁전의 밤</div><div class="ps">빅토리아풍 추리극</div>'
             '<div class="b3"><span>서재로</span><span>설정</span><span>즐겨찾기</span></div>'
             f'<div class="sr">{ic("search", 13)}<span>프로젝트 찾기</span></div>'
             + it("home", "개요") + it("pen", "원고", True) + it("nodes", "노드") + it("wiki", "위키")
             + '<div class="lb">장</div>' + dc("1", "은 식기") + dc("2", "연회 다음 날", True) + dc("3", "동쪽 회랑의 금고")
             + '<div class="lb">위키</div>'
             + f'<div class="dc"><span class="n">{ic("person", 12)}</span><span>리안</span></div>'
             + f'<div class="dc"><span class="n">{ic("term", 12)}</span><span>실버리움</span></div>'
             + f'<div class="it mtop" style="opacity:.9">{ic("set", 16)}<span>앱 설정</span></div></div>')
    out = col_blocks(S1 + S2, color=True, role=True)
    out[-1] = out[-1].replace('class="ms-b"', 'class="ms-b last"')
    main = (f'<div class="ms-wm"><div class="top" style="padding-left:14px"><span class="t"><span class="capk">제2장</span>&nbsp; 연회 다음 날</span>'
            f'<span class="ib">{ic("search")}</span><span class="ib">{ic("more")}</span></div>'
            f'<div class="ms-wc ms-col"><div class="body" style="padding:0"><div class="ms-log">{"".join(out)}</div></div>'
            f'{composer("line", "리안", color=True)}</div></div>')
    body = f'<div class="ms-w">{panel}{main}</div>'
    return wide(_v(body), "ink", False, label="원고 · 펼친 화면 · 늘 보이는 사이드 패널 + 가운데 읽기 기둥",
                sub="패널(먹 띠, 지금 앱의 반대 색 띠 — 위 버튼 셋 = 서재로 · 프로젝트 설정 · 즐겨찾기)은 펼친 화면에서 늘 열려 있고, 원고는 남은 폭 가운데 360px 기둥에 — 줄 길이가 커버 화면과 비슷해 읽는 눈이 덜 움직인다. 입력란도 기둥 폭. 대표색 테 켬.")


SECTIONS = [
    {"id": "ms-body", "title": "원고 본문 — 블록 셋",
     "lede": "장을 읽고 이어 쓰는 화면. 블록 셋(대사 = 프로필 + 텍스트, 지침 = 점선, 장면 = 각진 사각)이 모두 같은 방향으로 아래에 쌓이고, 주 단추는 보내기 하나.",
     "items": [v_quiet(), v_subtitle(), v_book(), v_board(), v_lilac(), v_column()],
     "notes": '<p class="d">조용한 잉크는 지금 앱에 대표색 테만 더한 것이라 바로 넣을 수 있다. 자막 · 기둥 두 안은 말풍선 상자를 걷어 글이 넓어지지만, 대사와 지침의 구분이 「들여쓰기 + 점선」에만 기대므로 블록이 길어지면 경계가 약해진다.</p>'
              '<p class="d">동화책 · 단서판은 장면 블록이 커져서 장이 장면 단위로 또렷이 끊기는 대신 한 화면에 들어가는 줄이 2–3줄 준다. 라일락 집중은 「지금 장면」을 앱이 정하는 흐름 변경이라 확인이 필요하다.</p>'
              '<p class="d">금 이름은 밝은 무대(단서판 · 라일락 · 동화책 · 황동)에서 대비가 3.5:1 안팎이라, 이 모듈은 이름을 금+먹 섞은 값(4.5:1 이상)으로 쓰거나 먹으로 두고 금은 테 · 마름모에만 남겼다.</p>'},
    {"id": "ms-input", "title": "입력란 세 모드",
     "lede": "보낼 블록의 종류를 고르고 쓰는 곳. 모드 막대(대사 · 지침 · 장면)는 왼쪽에 짧게, 입력란 모양이 보낼 블록 모양을 따른다. 주 단추는 보내기.",
     "items": [in_line(), in_dir(), in_scn(), in_who(), in_attach()],
     "notes": '<p class="d">세 장은 같은 원고 위에서 모드만 바꾼 것 — 알약 → 점선 사각 → 먹 띠 달린 각진 사각. 장면 입력란을 먹으로 꽉 채우는 안도 있었지만 바로 옆 보내기(먹)와 한 덩이로 보여 왼쪽 먹 띠 한 줄로 줄였다.</p>'
              '<p class="d">보내기는 글이 없으면 옅은 면(누를 수 없음), 글이 있으면 먹. 모드 막대가 입력란과 같은 줄에 있지 않아 보내기 바로 위가 비고, 엄지가 보내기를 노리다 모드를 잘못 누르지 않는다.</p>'},
    {"id": "ms-hold", "title": "블록 꾹 누름 메뉴 · 지우기 확인",
     "lede": "블록 하나를 고치거나 옮기거나 지우는 곳. 꾹 누르면 들리고 메뉴, 누른 채 움직이면 끌기. 지우기는 늘 확인 창.",
     "items": [hold_quiet(), confirm_quiet(), hold_choice(), confirm_choice()],
     "notes": '<p class="d">조용히 안은 지금 앱과 같은 크기의 메뉴 카드라 엄지가 블록 바로 아래에서 고른다. 선택지 막대 안은 오른쪽 끝에 붙어 오른손 엄지에 가깝고 막대가 커서 누르기 쉽지만, 왼손으로 쥐면 멀다.</p>'
              '<p class="d">선택지 막대 확인은 「지우기」와 「그대로 두기」의 자리가 메뉴의 「지우기」와 같은 오른쪽 줄이라 같은 자리를 두 번 눌러 지울 위험이 있다. 그래서 확인의 「지우기」는 메뉴보다 위에 두고, 안전한 「그대로 두기」를 메뉴의 「지우기」 자리 가까이 두었다 — 자리 배치는 확인 필요.</p>'},
    {"id": "ms-wide", "title": "펼친 화면",
     "lede": "펼친 내부 화면의 원고. 사이드 패널은 늘 보이고, 원고는 가운데 읽기 기둥.",
     "items": [wide_ms()],
     "notes": '<p class="d">기둥 폭을 고정해 펼친 화면에서도 한 줄 길이가 커버 화면과 비슷하다. 남는 오른쪽 여백은 비워 둔다(새 기능을 채우지 않음).</p>'},
]
