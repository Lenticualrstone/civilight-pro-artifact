"""서재 묶음 — 서재 · 서재 패널 · 조사 노트 목록 · 가린 항목 잠금 · 펼친 서재.

범위 근거: docs/00-scope.md 1절 「서재」 · 「서재 패널」 · 「즐겨찾기」 · 「가린 항목」 · 「조사 노트」 · 「표지」.
시각 근거: research/sp-visual-survey.md 「다섯 무대」(③ 기억 금고 · ① 숯빛 단서판 · ② 황동 진열장),
research/bioshock-and-victorian-game-ui.md 16.2 서재 행(이름판 라벨 · 모서리 45° 컷),
research/kindred-aesthetic-ui-survey.md 4절(Q9 은유는 겉옷 · S5 층과 등급은 모양만),
research/sp-launch-ui-screens.md 20절(타일 격자는 수를 적게).

표지 그림은 모두 이 파일에서 그린 인라인 SVG(가상의 표지 사진 자리). 그림 속 색만 고정 색을 쓴다.
"""
import math

from base import phone, wide, ic, star4, rule, medal, vine, astrolabe, use

PREFIX = "lb-"

# ───────── 예시 데이터 (빅토리아풍 추리극 서재) ─────────
# 진행 중 9권: 즐겨찾기 먼저(책장 맨 앞), 그다음 최근 고친 순. 가린 프로젝트는 어디에도 나오지 않는다.
PROJ = [
    dict(n="은빛 궁전의 밤", art="palace", docs=42, ch=3, fav=True, t="2시간 전"),
    dict(n="세인트 클레어 거리", art="street", docs=27, ch=5, fav=True, t="어제"),
    dict(n="동쪽 회랑의 안개", art="corridor", docs=9, ch=1, fav=False, t="12월 14일"),
    dict(n="밀랍 봉인 편지", art="seal", docs=15, ch=2, fav=False, t="12월 9일"),
    dict(n="시계탑 열두 시", art="clock", docs=6, ch=0, fav=False, t="12월 2일"),
    dict(n="왕립 감찰원 기록", art="icon:case:#3B4253", docs=31, ch=0, fav=False, t="11월 27일"),
    dict(n="실버리움 연구", art="icon:term:#4A4357", docs=12, ch=0, fav=False, t="11월 20일"),
    dict(n="회색 장갑", art="init:회:#5A534B", docs=4, ch=1, fav=False, t="11월 11일"),
    dict(n="가스등 아래서", art="lamp", docs=3, ch=1, fav=False, t="10월 30일"),
]
ARCH = [
    dict(n="강가의 하숙집", art="init:강:#4E5560", docs=18, t="11월 3일"),
    dict(n="첫 습작 · 안개", art="corridor", docs=7, t="9월 21일"),
    dict(n="붉은 장미 정원", art="seal", docs=11, t="8월 2일"),
]

_ART = {
    "palace": ('<rect width="60" height="80" fill="#161B2B"/><rect y="44" width="60" height="36" fill="#1E2436"/>'
               '<circle cx="43" cy="19" r="7" fill="#E4E0D4"/><circle cx="40.5" cy="17.5" r="7" fill="#161B2B" opacity=".18"/>'
               '<g fill="#E4E0D4" opacity=".7"><circle cx="9" cy="10" r=".5"/><circle cx="20" cy="22" r=".45"/><circle cx="28" cy="8" r=".5"/><circle cx="54" cy="34" r=".45"/></g>'
               '<path d="M0 80V57h5v-5h4v-9l3-6 3 6v9h5v-4h4V39l6-10 6 10v9h4v4h5v-9l3-6 3 6v9h4v5h5v23z" fill="#07080D"/>'
               '<g fill="#C9B27A" opacity=".85"><rect x="28.6" y="41" width="2.8" height="4"/><rect x="11" y="47" width="2" height="3"/>'
               '<rect x="46" y="47" width="2" height="3"/><rect x="22" y="54" width="2" height="3"/><rect x="36" y="54" width="2" height="3"/></g>'),
    "street": ('<rect width="60" height="80" fill="#2B2622"/><rect y="30" width="60" height="18" fill="#8A8072" opacity=".22"/>'
               '<path d="M0 0h16l6 60H0zM60 0H44l-6 60h22z" fill="#141210"/><path d="M22 60h16l12 20H10z" fill="#3A332C"/>'
               '<g stroke="#0B0A09" stroke-width="1"><path d="M19 62V34M41 62V34"/></g>'
               '<circle cx="19" cy="33" r="6" fill="#E3C58C" opacity=".16"/><circle cx="41" cy="33" r="6" fill="#E3C58C" opacity=".16"/>'
               '<circle cx="19" cy="33" r="1.6" fill="#E3C58C"/><circle cx="41" cy="33" r="1.6" fill="#E3C58C"/>'
               '<circle cx="30" cy="44" r="2" fill="#E3C58C" opacity=".5"/>'),
    "corridor": ('<rect width="60" height="80" fill="#CFCDC8"/>'
                 '<g fill="none" stroke="#4A4950" stroke-width=".9">'
                 '<path d="M4 80V30a26 26 0 0 1 52 0v50"/><path d="M13 80V36a17 17 0 0 1 34 0v44"/>'
                 '<path d="M20 80V42a10 10 0 0 1 20 0v38"/><path d="M25 80V47a5 5 0 0 1 10 0v33"/></g>'
                 '<rect y="50" width="60" height="30" fill="#F4F3F0" opacity=".45"/>'),
    "seal": ('<rect width="60" height="80" fill="#E8E2D4"/>'
             '<rect x="9" y="24" width="42" height="30" fill="#F4EFE4" stroke="#6B5F4E" stroke-width=".8"/>'
             '<path d="M9 24l21 17 21-17" fill="none" stroke="#6B5F4E" stroke-width=".8"/>'
             '<circle cx="30" cy="41" r="6.5" fill="#8E2A35"/><circle cx="30" cy="41" r="4" fill="none" stroke="#C4646F" stroke-width=".6"/>'
             '<path d="M8 66h30M8 70h22" stroke="#9A8F7C" stroke-width=".6"/>'),
    "clock": ('<rect width="60" height="80" fill="#1E2128"/><path d="M17 80V24l13-14 13 14v56z" fill="#0E1014"/>'
              '<circle cx="30" cy="32" r="10" fill="#D8D3C4"/><circle cx="30" cy="32" r="8.6" fill="none" stroke="#1E2128" stroke-width=".4"/>'
              '<path d="M30 32V24.6M30 32l4.2 2.4" stroke="#14161B" stroke-width=".9" stroke-linecap="round"/>'
              '<g fill="#C9B27A" opacity=".8"><rect x="27" y="52" width="2" height="4"/><rect x="31" y="52" width="2" height="4"/><rect x="27" y="62" width="2" height="4"/><rect x="31" y="62" width="2" height="4"/></g>'),
    "lamp": ('<rect width="60" height="80" fill="#24232A"/><circle cx="30" cy="26" r="16" fill="#E3C58C" opacity=".1"/>'
             '<path d="M30 80V30M24 30h12l-2-8h-8z" fill="none" stroke="#0C0C10" stroke-width="1.4"/><circle cx="30" cy="26" r="2.4" fill="#E3C58C"/>'
             '<path d="M0 72h60v8H0z" fill="#16151A"/>'),
}


def cover(art, w, cls="", style=""):
    """선반 표지(3:4). art = 사진 그림 키 · icon:아이콘:바탕색 · init:첫 글자:바탕색(사진 없을 때)."""
    st = f' style="width:{w}px;{style.rstrip(";") + ";" if style else ""}"'
    if art.startswith("icon:"):
        _, name, bg = art.split(":")
        return (f'<div class="lb-cv ico {cls}"{st[:-1]}background:{bg};color:#ECEAE4">'
                f'{ic(name, int(w*0.36), 1.2)}</div>')
    if art.startswith("init:"):
        _, ch, bg = art.split(":")
        return (f'<div class="lb-cv ico {cls}"{st[:-1]}background:{bg};color:#ECEAE4">'
                f'<span class="lb-init" style="font-size:{int(w*0.38)}px">{ch}</span></div>')
    return (f'<div class="lb-cv {cls}"{st}><svg viewBox="0 0 60 80" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'{_ART[art]}</svg></div>')


def dia(s=8, col="var(--mk)", fill=True):
    f = col if fill else "none"
    return (f'<svg width="{s}" height="{s+2}" viewBox="0 0 8 10" aria-hidden="true" style="flex:none">'
            f'<path d="M4 .5L7.5 5 4 9.5 .5 5Z" fill="{f}" stroke="{col}" stroke-width=".9"/></svg>')


def fav_mark(s=9):
    return f'<span class="lb-fav" title="즐겨찾기">{ic("star", s, 0)}</span>'


CSS = """
/* 표지 */
.lb-cv{position:relative;aspect-ratio:3/4;overflow:hidden;border-radius:2px;flex:none;
 box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 12%,transparent),0 6px 12px -9px rgba(0,0,0,.6)}
.lb-cv>svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.lb-cv.ico{display:grid;place-items:center}
.lb-init{font-family:var(--fsr);font-weight:500;line-height:1}
.lb-cv.gr{filter:grayscale(1);opacity:.72}
.lb-fav{color:var(--mk);display:inline-flex;flex:none}

/* ── 서재 · 조용한 잉크 ── */
.lb-cont{display:flex;gap:12px;align-items:center;padding:10px 12px 10px 10px;border-radius:12px;background:var(--sf2);margin:4px 0 12px}
.lb-cont .tx{flex:1;min-width:0}
.lb-cont .tx b{display:block;font-size:14px;font-weight:600;line-height:1.3;margin:1px 0 2px}
.lb-cont .tx span{display:block;font-size:11px;color:var(--ink2)}
.lb-cont .go{color:var(--ink2)}
.lb-shelf{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px 12px;padding-top:12px}
.lb-bk .nm{display:flex;gap:3px;align-items:flex-start;font-size:11.5px;font-weight:500;line-height:1.3;margin-top:6px;
 display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:keep-all}
.lb-bk .nm .lb-fav{display:inline-flex;vertical-align:1px;margin-right:2px}
.lb-bk .me{display:flex;justify-content:space-between;align-items:center;font-size:10px;color:var(--mt);margin-top:1px}
.lb-bk .me .ic{color:var(--ink2)}
.lb-tabn{font-family:var(--fl);font-size:11px;color:var(--mt);margin-left:3px}

/* ── 서재 · 기억 금고 ── */
.lb-void{position:absolute;inset:0;overflow:hidden;z-index:0}
.lb-cone{position:absolute;left:50%;top:0;width:300px;height:430px;transform:translateX(-50%);
 background:linear-gradient(180deg,color-mix(in srgb,var(--ink) 15%,transparent),color-mix(in srgb,var(--ink) 4%,transparent) 80%,transparent);
 clip-path:polygon(41% 0,59% 0,94% 100%,6% 100%);
 -webkit-mask-image:linear-gradient(90deg,transparent 4%,#000 34%,#000 66%,transparent 96%);mask-image:linear-gradient(90deg,transparent 4%,#000 34%,#000 66%,transparent 96%)}
.lb-pool{position:absolute;left:50%;top:388px;width:230px;height:46px;transform:translateX(-50%);border-radius:50%;
 background:radial-gradient(closest-side,color-mix(in srgb,var(--ink) 16%,transparent),transparent)}
.lb-frag{position:absolute;background:var(--pp);opacity:.22;box-shadow:0 4px 10px -6px #000}
.lb-shard{position:absolute;color:var(--mt);opacity:.4}
.lb-vlt{position:relative;z-index:1;flex:1;display:flex;flex-direction:column;align-items:center}
.lb-vstrip{align-self:stretch;margin:0 16px;display:flex;align-items:center;gap:8px;padding:7px 4px 7px 2px;border-bottom:1px solid var(--hl);font-size:11.5px}
.lb-vstrip .k{color:var(--ink2);font-size:10.5px;letter-spacing:.06em}
.lb-vstrip b{font-weight:500}
.lb-vtabs{display:flex;gap:16px;font-size:11.5px;color:var(--ink2);margin:10px 0 0}
.lb-vtabs .on{color:var(--ink);font-weight:500}
.lb-carousel{position:relative;width:100%;height:236px;margin-top:22px}
.lb-carousel .lb-cv{position:absolute;top:50%;transform:translate(-50%,-50%)}
.lb-carousel .side{opacity:.32;filter:saturate(.6)}
.lb-carousel .mid{box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 18%,transparent),0 26px 34px -18px #000}
.lb-pill{display:inline-flex;align-items:center;gap:9px;height:30px;padding:0 15px 0 13px;border-radius:15px;margin-top:20px;
 box-shadow:inset 0 0 0 1px var(--ln);background:color-mix(in srgb,var(--bg) 70%,transparent)}
.lb-pill .fr{font-family:var(--fl);line-height:1;display:flex;align-items:baseline;gap:1px}
.lb-pill .fr b{font-size:19px;font-weight:500}
.lb-pill .fr i{font-style:normal;font-size:12px;color:var(--ink2)}
.lb-pill .nm{font-size:13px;font-weight:500}
.lb-vmeta{font-size:11px;color:var(--ink2);margin-top:7px}
.lb-vacts{display:flex;gap:6px;align-items:center;margin-top:14px}
.lb-vfoot{align-self:stretch;margin:auto 12px 10px;display:flex;justify-content:space-between}

/* ── 서재 · 숯빛 단서판 ── */
.lb-bd{position:absolute;inset:0;overflow:hidden;z-index:0}
.lb-bd .rose{position:absolute;left:50%;top:52%;transform:translate(-50%,-50%);color:var(--ink)}
.lb-note{position:relative;z-index:1;margin:2px 0 12px;padding:10px 12px 12px}
.lb-note .k{font-size:9.5px;letter-spacing:.12em;color:color-mix(in srgb,var(--ppi) 76%,transparent);margin-bottom:2px}
.lb-note b{display:block;font-family:var(--fsr);font-size:14px;font-weight:600}
.lb-note span{font-size:11px;color:color-mix(in srgb,var(--ppi) 78%,transparent)}
.lb-tackp{position:absolute;left:50%;top:4px;width:9px;height:9px;border-radius:50%;background:var(--cr);transform:translateX(-50%);
 box-shadow:0 2px 3px rgba(0,0,0,.5);z-index:2}
.lb-photos{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px 12px;padding:14px 2px 0}
.lb-photo{position:relative;background:#F4F3EF;padding:4px 4px 0;color:#26262B;border-radius:1px;box-shadow:0 9px 14px -10px #000}
.lb-photo .lb-cv{width:100%!important;box-shadow:none;border-radius:0}
.lb-photo .cp{font-family:var(--fsr);font-size:10.5px;line-height:1.25;text-align:center;padding:5px 1px 6px;height:38px;
 display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:keep-all}
.lb-photo .lb-fav{position:absolute;right:-4px;top:-5px;color:var(--mk);filter:drop-shadow(0 1px 1px rgba(0,0,0,.5))}
.lb-addslot{aspect-ratio:3/4.3;align-self:start}
.lb-addslot .lb-al{position:absolute;bottom:8px;left:0;right:0;text-align:center;font-size:10.5px;color:var(--ink2)}
.lb-bdtabs{position:relative;z-index:1;display:flex;gap:6px}

/* ── 서재 · 황동 진열장 ── */
.lb-hd{display:flex;align-items:flex-end;gap:6px;padding:0 2px 6px}
.lb-hd .h1{font-size:30px;line-height:1}
.lb-case{position:relative;border-top:1px solid var(--mk);padding:0;margin-top:10px}
.lb-case::after{content:"";position:absolute;left:0;right:0;bottom:-5px;height:4px;border-top:1px solid var(--mk);border-bottom:1px solid color-mix(in srgb,var(--mk) 55%,transparent)}
.lb-case .row2{display:grid;grid-template-columns:1fr 1fr}
.lb-cell{padding:12px 12px 10px;display:flex;flex-direction:column;align-items:center}
.lb-cell+.lb-cell{border-left:1px solid color-mix(in srgb,var(--mk) 40%,transparent)}
.lb-cell .lb-cv{box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent),0 10px 12px -10px rgba(0,0,0,.7)}
.lb-plate{--c1:polygon(6px 0,calc(100% - 6px) 0,100% 6px,100% calc(100% - 6px),calc(100% - 6px) 100%,6px 100%,0 calc(100% - 6px),0 6px);
 position:relative;align-self:stretch;height:26px;margin-top:9px;background:var(--mk);clip-path:var(--c1)}
.lb-plate::before{content:"";position:absolute;inset:1px;background:var(--sf);
 clip-path:polygon(5.6px 0,calc(100% - 5.6px) 0,100% 5.6px,100% calc(100% - 5.6px),calc(100% - 5.6px) 100%,5.6px 100%,0 calc(100% - 5.6px),0 5.6px)}
.lb-plate::after{content:"";position:absolute;inset:3px;background:color-mix(in srgb,var(--mk) 60%,transparent);
 clip-path:polygon(4.8px 0,calc(100% - 4.8px) 0,100% 4.8px,100% calc(100% - 4.8px),calc(100% - 4.8px) 100%,4.8px 100%,0 calc(100% - 4.8px),0 4.8px)}
.lb-plate>span{position:absolute;inset:3.6px;z-index:1;background:var(--sf);display:flex;align-items:center;justify-content:center;gap:4px;
 clip-path:polygon(4.5px 0,calc(100% - 4.5px) 0,100% 4.5px,100% calc(100% - 4.5px),calc(100% - 4.5px) 100%,4.5px 100%,0 calc(100% - 4.5px),0 4.5px);
 font-family:var(--fsr);font-size:10.5px;font-weight:600;white-space:nowrap;overflow:hidden;color:var(--ink)}
.lb-cell .me{font-size:10px;color:var(--ink2);margin-top:4px}
.lb-bar{display:flex;align-items:center;gap:10px;padding:8px 10px;margin-top:8px;border-top:1px solid var(--mk);border-bottom:1px solid var(--mk);
 box-shadow:0 -3px 0 -2px color-mix(in srgb,var(--mk) 45%,transparent),0 3px 0 -2px color-mix(in srgb,var(--mk) 45%,transparent)}
.lb-bar .tx{flex:1;min-width:0}
.lb-bar .tx .k{font-size:10px;letter-spacing:.06em;color:var(--ink2)}
.lb-bar .tx b{display:block;font-family:var(--fsr);font-size:13.5px;font-weight:600;line-height:1.3}
.lb-bar .tx span{font-size:10.5px;color:var(--ink2)}

/* ── 서재 · 보관 탭 ── */
.lb-arow .lb-cv{width:36px}
.lb-info{display:flex;gap:6px;align-items:flex-start;font-size:11px;color:var(--ink2);padding:10px 0 4px;line-height:1.45}
.lb-menu{position:absolute;z-index:8;right:22px;width:178px;background:var(--sf);border-radius:10px;padding:4px 0;
 box-shadow:0 0 0 1px var(--hl),0 14px 28px -14px rgba(0,0,0,.55)}
.lb-menu div{display:flex;align-items:center;gap:10px;padding:9px 14px;font-size:12px}
.lb-menu .ic{color:var(--ink2)}
.lb-menu .cr .ic{color:var(--cr)}
.lb-mini{display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:10px;box-shadow:inset 0 0 0 1px var(--hl);margin:4px 0 10px;font-size:11.5px}
.lb-mini .lb-cv{width:22px}
.lb-mini b{font-weight:500}
.lb-mini .dim{font-size:10.5px}

/* ── 서재 패널 ── */
.lb-under{position:absolute;inset:0;display:flex;flex-direction:column}
.lb-pn .ph-h{padding:2px 8px 14px;display:flex;align-items:baseline;gap:8px}
.lb-pn .ph-h .lat{font-size:17px;letter-spacing:.02em}
.lb-pn .nav{display:flex;flex-direction:column;gap:2px}
.lb-pn .nv{display:flex;align-items:center;gap:14px;height:44px;padding:0 12px;border-radius:22px;font-size:13px;color:var(--ink)}
.lb-pn .nv .ic{color:var(--ink2)}
.lb-pn .nv .n{margin-left:auto;font-family:var(--fl);font-size:12px;color:var(--mt)}
.lb-pn .nv.on{background:var(--sf2);font-weight:600}
.lb-pn .nv.on .ic{color:var(--ac)}
.lb-pn .foot{margin-top:auto;border-top:1px solid var(--hl);padding-top:6px}

.lb-rail{position:absolute;top:0;bottom:0;left:0;width:80%;z-index:8;background:var(--bg);display:flex;flex-direction:column;padding:34px 18px 16px;
 box-shadow:1px 0 0 var(--hl),18px 0 40px -20px rgba(0,0,0,.8);overflow:hidden}
.lb-rail .spot{position:absolute;left:-40px;top:-60px;width:240px;height:300px;border-radius:50%;
 background:radial-gradient(closest-side,color-mix(in srgb,var(--ink) 9%,transparent),transparent);pointer-events:none}
.lb-rail .hd{position:relative;display:flex;align-items:center;gap:8px;margin:0 0 22px 4px}
.lb-rail .hd .lat{font-size:12px;letter-spacing:.24em;color:var(--ink2);text-transform:uppercase}
.lb-rl{position:relative;display:flex;flex-direction:column;gap:14px}
.lb-rl::before{content:"";position:absolute;left:21px;top:22px;bottom:22px;width:1px;background:var(--ln)}
.lb-ri{position:relative;display:flex;align-items:center;gap:14px}
.lb-ri .c{width:42px;height:42px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--bg);color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}
.lb-ri .t b{display:block;font-size:13px;font-weight:500;line-height:1.3}
.lb-ri .t span{font-size:10.5px;color:var(--ink2)}
.lb-ri.on .c{background:var(--ink);color:var(--bg);box-shadow:0 0 0 3px var(--bg),0 0 0 4px var(--mk)}
.lb-ri.on .t b{font-weight:600}
.lb-ri .mkd{position:absolute;left:-12px;top:50%;transform:translateY(-50%)}

.lb-cab{position:absolute;top:0;bottom:0;left:0;width:84%;z-index:8;background:var(--sf);display:flex;flex-direction:column;padding:30px 16px 14px;
 box-shadow:18px 0 40px -22px rgba(0,0,0,.7);overflow:hidden}
.lb-cab .astro{position:absolute;right:-90px;bottom:-80px;color:var(--mk);opacity:.16}
.lb-cab .hdr{position:relative;display:flex;align-items:flex-end;gap:4px}
.lb-cab .hdr .h1{font-size:32px;line-height:1}
.lb-cab .now{position:relative;font-size:10.5px;color:var(--ink2);margin:4px 0 0 2px}
.lb-tiles{position:relative;margin-top:18px;border-top:1px solid var(--mk);border-bottom:1px solid var(--mk);padding:12px 0;
 display:grid;grid-template-columns:1fr 1fr;gap:10px}
.lb-tiles::before,.lb-tiles::after{content:"";position:absolute;left:0;right:0;height:1px;background:color-mix(in srgb,var(--mk) 45%,transparent)}
.lb-tiles::before{top:2px}.lb-tiles::after{bottom:2px}
.lb-tile{aspect-ratio:1/1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9px;
 box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--mk) 55%,transparent);background:color-mix(in srgb,var(--bg) 55%,transparent);font-size:12px}
.lb-tile .n{font-family:var(--fl);font-size:11px;color:var(--ink2);margin-left:3px}
.lb-cab .foot{position:relative;margin-top:auto;display:flex;align-items:center;gap:12px;padding:10px 6px 2px;font-size:12.5px}
.lb-cab .foot .ic{color:var(--ink2)}

/* ── 조사 노트 ── */
.lb-sec{font-size:10.5px;letter-spacing:.06em;color:var(--ink2);font-weight:500;padding:10px 0 2px;display:flex;align-items:center;gap:6px}
.lb-nrow{display:flex;gap:10px;padding:10px 0;border-bottom:1px solid var(--hl)}
.lb-nrow .ri{width:28px;height:28px;flex:none;display:grid;place-items:center;color:var(--ink2);margin-top:1px}
.lb-nrow .rt{flex:1;min-width:0}
.lb-nrow .rt b{display:block;font-size:12.8px;font-weight:500;line-height:1.35}
.lb-nrow .rt p{font-size:11px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lb-nrow .rt .ln{display:flex;gap:8px;align-items:center;font-size:10.5px;color:var(--mt);margin-top:2px}
.lb-nrow .rt .ln .lk{display:inline-flex;align-items:center;gap:3px}
.lb-nrow .th{width:40px;height:40px;flex:none;border-radius:4px;overflow:hidden}
.lb-nrow .pin{color:var(--ink2);flex:none;margin-top:3px}
.lb-wbar{flex:none;display:flex;align-items:center;gap:8px;padding:8px 12px 14px;position:relative;z-index:4;background:var(--bg);box-shadow:0 -1px 0 var(--hl)}
.lb-wbar .fld{flex:1;height:38px;border-radius:19px;box-shadow:inset 0 0 0 1px var(--ln);display:flex;align-items:center;padding:0 14px;color:var(--ink2);font-size:12px;gap:8px}
.lb-wbar .nb{width:38px;height:38px;border-radius:50%;flex:none;display:grid;place-items:center;color:var(--ink);box-shadow:inset 0 0 0 1px var(--ln)}

.lb-mas{position:relative;z-index:1;display:grid;grid-template-columns:1fr 1fr;gap:12px 10px;align-items:start}
.lb-mas .col{display:flex;flex-direction:column;gap:12px}
.lb-pc{position:relative;padding:10px 11px 11px;font-size:11px;line-height:1.45;color:var(--ppi)}
.lb-pc b{display:block;font-family:var(--fsr);font-size:12.5px;font-weight:600;line-height:1.3;margin-bottom:3px}
.lb-pc .k{display:flex;align-items:center;gap:5px;font-size:9.5px;letter-spacing:.08em;color:color-mix(in srgb,var(--ppi) 76%,transparent);margin-bottom:4px}
.lb-pc .ft{margin-top:6px;font-size:10px;color:color-mix(in srgb,var(--ppi) 76%,transparent);display:flex;align-items:center;gap:4px}
.lb-pc .ft.sent{color:var(--ppi)}
.lb-pc .ft.sent .ic{color:var(--lk)}
.lb-pc .tk{position:absolute;right:8px;top:7px;color:color-mix(in srgb,var(--ppi) 70%,transparent)}
.lb-pc .mini{height:52px;position:relative;margin:4px 0 2px}
.lb-shot{background:#F4F3EF;padding:4px 4px 6px;color:#26262B;box-shadow:0 9px 14px -10px #000}
.lb-shot .im{height:62px;background:linear-gradient(160deg,#6A6458,#2E2B27);display:grid;place-items:center;color:#D9D4C8}
.lb-shot .cp{font-family:var(--fsr);font-size:10px;margin-top:4px;padding:0 2px;line-height:1.3}

/* ── 가린 항목 잠금 ── */
.lb-lock{position:relative;z-index:1;flex:1;display:flex;flex-direction:column;align-items:center;text-align:center}
.lb-dial{position:relative;width:200px;height:200px;margin-top:26px;display:grid;place-items:center}
.lb-dial>svg{position:absolute;inset:0}
.lb-dial .core{position:relative;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;color:var(--ink);
 background:var(--bg);box-shadow:inset 0 0 0 1px var(--ln)}
.lb-lock .h2{margin-top:18px}
.lb-lock p{font-size:11.5px;color:var(--ink2);margin-top:5px}
.lb-bio{position:absolute;left:10px;right:10px;bottom:10px;z-index:9;border-radius:26px;background:var(--sf2);padding:20px 20px 12px;text-align:center;
 box-shadow:0 -10px 30px -12px rgba(0,0,0,.6)}
.lb-bio .ap{display:flex;align-items:center;justify-content:center;gap:6px;font-size:10.5px;color:var(--ink2)}
.lb-bio .ap i{width:14px;height:14px;border-radius:4px;background:var(--ink);display:inline-block}
.lb-bio b{display:block;font-size:15px;font-weight:500;margin-top:8px}
.lb-bio .fp{width:54px;height:54px;border-radius:50%;margin:16px auto 6px;display:grid;place-items:center;color:var(--ac);box-shadow:inset 0 0 0 1px var(--ln)}
.lb-bio .s{font-size:11px;color:var(--ink2)}
.lb-bio .bt{display:flex;justify-content:space-between;margin-top:14px;font-size:12px;font-weight:500}
.lb-bio .bt span{padding:6px 6px;color:var(--ink)}
.lb-sysdim{position:absolute;inset:0;z-index:8;background:rgba(0,0,0,.38)}
.lb-ql{position:relative;flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 30px 60px}
.lb-ql .lc{width:64px;height:64px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 1px var(--ln);color:var(--ink)}
.lb-ql b{font-size:16px;font-weight:600;margin-top:16px}
.lb-ql p{font-size:12px;color:var(--ink2);margin-top:4px;line-height:1.5}
.lb-ql .btn{margin-top:20px}
.lb-ql .fine{font-size:10.5px;color:var(--ink2);margin-top:22px;max-width:200px}

/* ── 펼친 화면 ── */
.lb-w{position:absolute;inset:0;display:flex;flex-direction:column}
.lb-wmain{flex:1;display:flex;min-height:0}
.lb-wleft{flex:1;min-width:0;position:relative;padding:0 22px;overflow:hidden}
.lb-wleft .lb-shelf{grid-template-columns:repeat(5,minmax(0,1fr));gap:16px 16px}
.lb-wright{width:228px;flex:none;border-left:1px solid var(--hl);padding:14px 20px 16px;display:flex;flex-direction:column;position:relative;overflow:hidden}
.lb-wright .k{font-size:10.5px;letter-spacing:.06em;color:var(--ink2)}
.lb-wright .lb-cv{margin:10px auto 0}
.lb-wright .h2{margin-top:12px;font-size:19px}
.lb-wright .chp{font-family:var(--fsr);font-size:12px;margin-top:2px}
.lb-wright .ex{margin-top:10px;padding-top:9px;border-top:1px solid var(--hl);font-size:11.5px;line-height:1.5}
.lb-wright .ex p{color:var(--ink);margin-top:1px}
.lb-wright .meta{font-size:10.5px;color:var(--mt);margin-top:8px}
.lb-wright .btn{margin-top:auto;width:100%}
"""


# ───────── 조각 ─────────
def topbar(title="서재", fd=False, menu=True):
    t = f'<span class="t{" fd" if fd else ""}">{title}</span>'
    return (f'<div class="top"><span class="ib">{ic("menu")}</span>{t}'
            f'<span class="ib" title="파일 열기">{ic("folder")}</span></div>')


def book(p, w=80):
    fav = fav_mark() if p.get("fav") else ""
    return (f'<div class="lb-bk">{cover(p["art"], w)}<div class="nm">{fav}{p["n"]}</div>'
            f'<div class="me"><span>문서 {p["docs"]}</span>{ic("more", 13)}</div></div>')


def tabs_ink(on=0, n=(9, 3)):
    a = ' class="on"' if on == 0 else ""
    b = ' class="on"' if on == 1 else ""
    return (f'<div class="tabs"><span{a}>진행 중<span class="lb-tabn">{n[0]}</span></span>'
            f'<span{b}>보관<span class="lb-tabn">{n[1]}</span></span></div>')


# ───────── 1. 서재 ─────────
def lib_ink(dark=False):
    p0 = PROJ[0]
    shelf = "".join(book(p, 80) for p in PROJ[:6])
    body = f"""
{topbar()}
<div class="body">
  <div class="lb-cont">{cover(p0['art'], 50)}<div class="tx"><span>이어 쓰기</span><b>{p0['n']}</b><span>제3장 · 연회 다음 날 · {p0['t']}</span></div><span class="go">{ic('chevr', 18)}</span></div>
  {tabs_ink(0)}
  <div class="lb-shelf">{shelf}</div>
</div>
<span class="fab" title="새 프로젝트">{ic('plus', 22)}</span>"""
    return phone(body, "ink", dark, label="서재 · 조용한 잉크 · 지금 앱 그대로, 표지만 3:4 책장",
                 sub="맨 위 이어 쓰기 카드, 그 아래 진행 중 | 보관 탭과 3열 책장. 즐겨찾기는 맨 앞 + 금 별 하나. 장식 0, 주 단추는 + (새 프로젝트), 파일 열기는 위 막대 폴더.")


def lib_vault(dark=True):
    left, mid, right = PROJ[0], PROJ[1], PROJ[2]
    frags = (
        '<div class="lb-frag o2" style="left:30px;top:150px;width:22px;height:28px;transform:rotate(-14deg)"></div>'
        '<div class="lb-frag o2" style="left:250px;top:120px;width:16px;height:12px;transform:rotate(22deg)"></div>'
        '<div class="lb-frag o2" style="left:258px;top:330px;width:26px;height:18px;transform:rotate(-8deg)"></div>'
        '<svg class="lb-shard o2" style="left:44px;top:350px" width="22" height="16" viewBox="0 0 22 16" aria-hidden="true"><path d="M1 12L9 1l12 6-7 8z" fill="currentColor"/></svg>'
        '<svg class="lb-shard o2" style="left:226px;top:208px" width="12" height="14" viewBox="0 0 12 14" aria-hidden="true"><path d="M2 1l9 4-3 8-7-3z" fill="currentColor"/></svg>'
    )
    body = f"""
<div class="lb-void"><div class="lb-cone o2"></div><div class="lb-pool o2"></div>{frags}</div>
{topbar('서재', fd=True)}
<div class="lb-vlt">
  <div class="lb-vstrip"><span class="k">이어 쓰기</span><b>{left['n']}</b><span class="dim">제3장</span><span class="f1"></span>{ic('chevr', 15)}</div>
  <div class="lb-vtabs"><span class="on">진행 중</span><span>보관</span></div>
  <div class="lb-carousel">
    {cover(left['art'], 96, 'side', 'left:2%')}
    {cover(right['art'], 96, 'side', 'left:98%')}
    {cover(mid['art'], 150, 'mid', 'left:50%')}
  </div>
  <div class="lb-pill"><span class="fr"><b>2</b><i>/9</i></span>{dia(8)}<span class="nm">{mid['n']}</span></div>
  <div class="lb-vmeta">문서 {mid['docs']} · 장 {mid['ch']} · {mid['t']} 고침</div>
  <div class="lb-vacts"><span class="btn chf" style="padding:0 30px">열기</span><span class="ib">{ic('more', 18)}</span></div>
  <div class="lb-vfoot"><span class="btn tx sm">{ic('grid', 15)} 모두 보기</span><span class="btn tx sm">{ic('plus', 15)} 새 프로젝트</span></div>
</div>"""
    return phone(body, "vault", dark, tag="(흐름 변경) 책장 격자 → 한 권씩 넘기기",
                 label="서재 · 기억 금고 · 검은 허공, 조명 아래 한 권",
                 sub="게임 기억 금고의 스포트라이트 · 떠 있는 종이 조각 · 「7/57 ◆ 이름」 알약을 「2/9 ◆ 세인트 클레어 거리」로(2/9 = 진행 중 9권 가운데 둘째, 실제 개수). "
                     "좌우로 넘기고 「모두 보기」로 격자. 이어 쓰기는 맨 위 한 줄로 줄임. 조명 · 조각은 장식(o2).")


def lib_board(dark=True):
    p0 = PROJ[0]
    cells = "".join(
        f'<div class="lb-photo tilt{(i % 3) + 1}">{fav_mark(11) if p.get("fav") else ""}'
        f'{cover(p["art"], 72)}<div class="cp">{p["n"]}</div></div>'
        for i, p in enumerate(PROJ[:8]))
    add = (f'<div class="slot fr lb-addslot"><span class="plus">{ic("plus", 16)}</span>'
           f'<span class="lb-al">새 프로젝트</span></div>')
    cells = add + cells  # 새 프로젝트 빈 액자가 판 맨 앞
    body = f"""
<div class="lb-bd"><div class="rose o2">{use('sy-rose', 360, 360, style='opacity:.10')}</div></div>
{topbar('서재', fd=True)}
<div class="body">
  <div class="card torn lb-note tilt3"><span class="lb-tackp o2"></span><div class="k">이어 쓰기</div><b>{p0['n']}</b><span>제3장 · 연회 다음 날 · {p0['t']}</span></div>
  <div class="lb-bdtabs"><span class="btn sm chf">진행 중 9</span><span class="btn sm chfo">보관 3</span></div>
  <div class="lb-photos">{cells}</div>
</div>"""
    return phone(body, "board", dark, label="서재 · 숯빛 단서판 · 표지를 사진 카드로 꽂아 둔 판",
                 sub="단서판의 흰 테 사진 카드 · 찢긴 쪽지 · 액자형 「+」 칸을 그대로. 이어 쓰기는 압정 꽂은 쪽지, 탭은 끝이 깎인 알약, 새 프로젝트는 판 맨 앞 빈 액자(+ 단추 없음). 장미창 · 압정은 장식(o2).")


def lib_brass(dark=False):
    p0 = PROJ[0]

    def cell(p):
        fav = fav_mark(9) if p.get("fav") else ""
        return (f'<div class="lb-cell">{cover(p["art"], 72)}'
                f'<div class="lb-plate"><span>{fav}{p["n"]}</span></div><div class="me">문서 {p["docs"]}</div></div>')
    rows = "".join(f'<div class="lb-case"><div class="row2">{cell(a)}{cell(b)}</div></div>'
                   for a, b in ((PROJ[0], PROJ[1]), (PROJ[2], PROJ[3])))
    body = f"""
{topbar('')}
<div class="body">
  <div class="lb-hd"><span class="h1">서재</span><span class="o2" style="margin-bottom:2px">{vine(84, 30)}</span></div>
  <div class="lb-bar">{cover(p0['art'], 34)}<div class="tx"><span class="k">이어 쓰기</span><b>{p0['n']}</b><span>제3장 · 연회 다음 날</span></div>{ic('chevr', 16)}</div>
  <div class="seg" style="margin-top:12px"><span class="on">진행 중 9</span><span>보관 3</span></div>
  {rows}
</div>
<span class="fab ring" title="새 프로젝트" style="bottom:12px;right:12px">{ic('plus', 22)}</span>"""
    return phone(body, "brass", dark, label="서재 · 황동 진열장 · 진열장 칸 + 이름판",
                 sub="메인 메뉴의 진열장 막대를 선반으로: 위 금 선 · 아래 겹선 받침, 칸 사이 머리카락 선. 이름은 바이오쇼크 자판기식 이름판(겹 머리카락 선 + 모서리 45° 컷, 명조). 금은 선으로만, 면은 종이. 덩굴은 장식(o2).")


def lib_archive(dark=False):
    p0 = PROJ[0]
    rows = "".join(
        f'<div class="row lb-arow">{cover(p["art"], 36, "gr")}<div class="rt"><b>{p["n"]}</b>'
        f'<span>보관 {p["t"]} · 문서 {p["docs"]}</span></div><span class="ib" style="width:30px">{ic("more", 16)}</span></div>'
        for p in ARCH)
    menu = (f'<div class="lb-menu" style="top:318px"><div>{ic("undo", 16)}진행 중으로 되돌리기</div>'
            f'<div>{ic("share", 16)}내보내기</div><div class="cr">{ic("x", 16)}지우기…</div></div>')
    body = f"""
{topbar()}
<div class="body">
  <div class="lb-mini">{cover(p0['art'], 22)}<span class="dim">이어 쓰기</span><b>{p0['n']}</b><span class="f1"></span>{ic('chevr', 14)}</div>
  {tabs_ink(1)}
  <div class="lb-info">{ic('vault', 14)}<span>보관한 프로젝트는 홈 · 이어 쓰기 · 즐겨찾기에 나오지 않아요. 지우지 않고 넣어 둘 뿐이에요.</span></div>
  <div class="list">{rows}</div>
</div>
{menu}"""
    return phone(body, "vault", dark, label="서재 · 보관 탭 · 금고 안쪽은 흑백 목록",
                 sub="보관 = 넣어 둔 것. 표지를 흑백으로 물려 「잠든 책」으로 보이고, 책장 대신 목록(표지 · 이름 · 보관한 날). ⋮ → 되돌리기 · 내보내기 · 지우기(진홍, 늘 확인 창). 새 프로젝트 단추는 이 탭에서 숨김.")


# ───────── 2. 서재 패널 ─────────
def under_lib():
    shelf = "".join(book(p, 80) for p in PROJ[:6])
    return (f'<div class="lb-under">{topbar()}<div class="body"><div class="lb-cont">{cover(PROJ[0]["art"], 50)}'
            f'<div class="tx"><span>이어 쓰기</span><b>{PROJ[0]["n"]}</b><span>제3장</span></div></div>'
            f'{tabs_ink(0)}<div class="lb-shelf">{shelf}</div></div></div>')


NAV = [("home", "홈", ""), ("book", "서재", "9"), ("star", "즐겨찾기", "5"), ("note", "조사 노트", "12"), ("lock", "가린 항목", "")]


def panel_ink(dark=True):
    rows = "".join(
        f'<div class="nv{" on" if t == "서재" else ""}">{ic(i, 19, 0 if i == "star" else 1.6)}<span>{t}</span>'
        f'{f"<span class=n>{n}</span>" if n else ""}</div>' for i, t, n in NAV)
    body = f"""
{under_lib()}
<div class="scrim"></div>
<div class="panel lb-pn">
  <div class="ph-h"><span class="lat">Civilight</span></div>
  <div class="nav">{rows}</div>
  <div class="foot"><div class="nv">{ic('set', 19)}<span>설정</span></div></div>
</div>"""
    return phone(body, "ink", dark, label="서재 패널 · 조용한 잉크 · 다섯 줄 + 아래 설정",
                 sub="지금 앱 패널 그대로. 고른 줄은 면 한 겹 + 보라 아이콘. 숫자는 실제 개수(프로젝트 · 즐겨찾기 · 메모). 가린 항목은 개수를 보이지 않음(있다는 것도 드러내지 않게). 장식 0.")


def panel_rail(dark=True):
    sub = {"홈": "모래시계", "서재": "프로젝트 9", "즐겨찾기": "5개", "조사 노트": "메모 12", "가린 항목": "본인 확인 뒤"}
    rows = "".join(
        f'<div class="lb-ri{" on" if t == "서재" else ""}">'
        f'{f"<span class=mkd>{dia(7)}</span>" if t == "서재" else ""}'
        f'<span class="c">{ic(i, 18, 0 if i == "star" else 1.5)}</span><span class="t"><b>{t}</b><span>{sub[t]}</span></span></div>'
        for i, t, _ in NAV)
    body = f"""
{under_lib()}
<div class="scrim"></div>
<div class="lb-rail">
  <div class="spot o2"></div>
  <div class="hd"><span class="lat">Civilight</span></div>
  <div class="lb-rl">{rows}</div>
  <div class="lb-ri" style="margin-top:auto"><span class="c">{ic('set', 18, 1.5)}</span><span class="t"><b>설정</b></span></div>
</div>"""
    return phone(body, "vault", dark, label="서재 패널 · 기억 금고 · 왼쪽 원형 아이콘 줄",
                 sub="캐릭터 화면 왼쪽의 원형 아이콘 세로 줄을 패널로: 원 사이를 머리카락 선이 잇고, 고른 원만 먹 · 은 반전 + 금 고리 + 마름모. 바탕은 금고의 검은 허공, 왼쪽 위 옅은 조명은 장식(o2).")


def panel_cab(dark=True):
    tiles = [("home", "홈", ""), ("star", "즐겨찾기", "5"), ("note", "조사 노트", "12"), ("lock", "가린 항목", "")]
    th = "".join(
        f'<div class="lb-tile">{ic(i, 24, 0 if i == "star" else 1.3)}<span>{t}{f"<span class=n>{n}</span>" if n else ""}</span></div>'
        for i, t, n in tiles)
    body = f"""
{under_lib()}
<div class="scrim"></div>
<div class="lb-cab">
  <span class="o2">{astrolabe(260, hand=False)}</span>
  <div class="hdr"><span class="h1">서재</span><span class="o2" style="margin-bottom:3px">{vine(70, 26)}</span></div>
  <div class="now">지금 여기 · 프로젝트 9</div>
  <div class="lb-tiles">{th}</div>
  <div class="foot">{ic('set', 19)}<span>설정</span></div>
</div>"""
    return phone(body, "brass", dark, tag="(규칙 예외) 넓은 남색 면",
                 label="서재 패널 · 황동 진열장 · 2×2 타일 격자",
                 sub="게임 메뉴의 정사각 선 아이콘 타일을 진열장 막대(위아래 금 겹선) 안에 — 타일은 넷만(X3 「메뉴가 너무 복잡」 반면교사). 지금 있는 서재는 타일이 아니라 큰 제목으로. 천문 시계 문자판 · 덩굴은 장식(o2).")


# ───────── 3. 조사 노트 ─────────
NOTES_PIN = [
    ("note", "실버리움 설정 메모", "액체 상태의 은. 빛에 닿으면 표면부터 굳는다는 설정으로…", "12월 18일", None),
    ("nodes", "왕궁 평면도 구상", "노드 노트 · 카드 7", "12월 16일", None),
]
NOTES = [
    ("note", "가스등 시대 거리 이름", "세인트 클레어, 하이 홀본, 플릿 거리…", "2시간 전", "은빛 궁전의 밤"),
    ("clip", "빅토리아 시대 경찰 제도", "공유한 링크 · 기록 보관소 주소", "어제", None),
    ("img", "회랑 창문 사진", "공유한 사진 한 장", "12월 15일", None),
    ("note", "에드먼드 말버릇", "말끝을 흐리며 「…그렇지요」로 맺는다", "12월 14일", "은빛 궁전의 밤"),
]


def _nrow(i, t, p, when, sent, pinned=False):
    if i == "img":
        lead = '<span class="th">' + cover("corridor", 40, style="aspect-ratio:1/1;box-shadow:none;border-radius:4px") + '</span>'
    else:
        lead = f'<span class="ri">{node_ic(18) if i == "nodes" else ic(i, 18, 1.5)}</span>'
    s = f'<span class="lk">{ic("send", 11, 1.6)}{sent}에 보냄</span>' if sent else ""
    pin = f'<span class="pin">{ic("tack", 13, 1.5)}</span>' if pinned else ""
    return (f'<div class="lb-nrow">{lead}<div class="rt"><b>{t}</b><p>{p}</p>'
            f'<div class="ln"><span>{when}</span>{s}</div></div>{pin}</div>')


NODE_IC = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round">'
           '<rect x="3" y="4" width="8" height="6" rx="1"/><rect x="13" y="14" width="8" height="6" rx="1"/>'
           '<path d="M9 10l6 4" stroke-dasharray="1.6 1.8"/><circle cx="9" cy="10" r=".9" fill="currentColor"/><circle cx="15" cy="14" r=".9" fill="currentColor"/></svg>')


def node_ic(s=18):
    return NODE_IC.replace("{s}", str(s))


def wbar():
    return (f'<div class="lb-wbar">'
            f'<span class="fld">{ic("pen", 14, 1.5)}메모 적기…</span></div>')


def notes_ink(dark=False):
    pin = "".join(_nrow(*n, pinned=True) for n in NOTES_PIN)
    rest = "".join(_nrow(*n) for n in NOTES)
    body = f"""
<div class="top"><span class="ib">{ic('menu')}</span><span class="t">조사 노트</span><span class="ib">{ic('search')}</span></div>
<div class="body">
  <div class="lb-sec">{ic('tack', 12, 1.5)}고정</div>{pin}
  <div class="lb-sec" style="padding-top:14px">최근 고친 순</div>{rest}
</div>
{wbar()}"""
    return phone(body, "ink", dark, label="조사 노트 · 조용한 잉크 · 고정 → 최근 고친 순 목록",
                 sub="메모는 첫 줄이 제목, 둘째 줄은 본문 앞부분. 노드 노트 · 공유한 링크 · 사진은 앞 아이콘만 다름. 프로젝트로 보낸 메모는 남보라 「…에 보냄」. 아래 「메모 적기…」 막대 하나로 바로 적기.")


def notes_board(dark=True):
    def pc(t, body_, when, sent=None, pinned=False, kind="메모", tilt="", extra=""):
        tk = f'<span class="tk">{ic("tack", 12, 1.5)}</span>' if pinned else ""
        ft = (f'<div class="ft sent">{ic("send", 11, 1.6)}{sent}에 보냄</div>' if sent else f'<div class="ft">{when}</div>')
        return (f'<div class="card torn lb-pc {tilt}">{tk}<div class="k">{kind}</div><b>{t}</b>{extra}'
                f'{f"<div>{body_}</div>" if body_ else ""}{ft}</div>')
    mini = ('<div class="mini"><svg class="abs" style="left:0;top:0" width="100%" height="52" viewBox="0 0 110 52" preserveAspectRatio="none" aria-hidden="true" fill="none" '
            'stroke="currentColor" stroke-width=".8" stroke-dasharray="2 2.5" opacity=".7">'
            '<path d="M14 12L55 26M55 26L96 12M55 26L72 44"/></svg>'
            '<svg class="abs" style="left:0;top:0" width="100%" height="52" viewBox="0 0 110 52" preserveAspectRatio="none" aria-hidden="true">'
            '<g fill="currentColor" opacity=".85"><rect x="4" y="6" width="20" height="12" rx="1.5"/><rect x="45" y="20" width="20" height="12" rx="1.5"/>'
            '<rect x="86" y="6" width="20" height="12" rx="1.5"/><rect x="62" y="38" width="20" height="12" rx="1.5"/></g></svg></div>')
    c1 = (pc("실버리움 설정 메모", "액체 상태의 은. 빛에 닿으면 표면부터 굳는다.", "12월 18일", pinned=True, tilt="tilt1")
          + pc("가스등 시대 거리 이름", "세인트 클레어, 하이 홀본, 플릿 거리…", "2시간 전", sent="은빛 궁전의 밤", tilt="tilt2")
          + pc("빅토리아 시대 경찰 제도", "", "어제", kind="링크", tilt="tilt3",
               extra=f'<div style="display:flex;gap:4px;align-items:center;font-size:10.5px;opacity:.8">{ic("clip", 11, 1.5)}공유한 링크</div>'))
    c2 = (pc("왕궁 평면도 구상", "", "12월 16일", pinned=True, kind="노드 노트", tilt="tilt2", extra=mini)
          + f'<div class="lb-shot tilt1"><div class="im">{ic("place", 22, 1.2)}</div><div class="cp">회랑 창문 사진</div></div>'
          + pc("에드먼드 말버릇", "말끝을 흐리며 맺는다.", "12월 14일", tilt="tilt3"))
    body = f"""
<div class="lb-bd"><div class="rose o2">{use('sy-rose', 340, 340, style='opacity:.09')}</div></div>
<div class="top"><span class="ib">{ic('menu')}</span><span class="t fd">조사 노트</span><span class="ib">{ic('search')}</span></div>
<div class="body">
  <div class="lb-mas"><div class="col">{c1}</div><div class="col" style="padding-top:8px">{c2}</div></div>
</div>
{wbar()}"""
    return phone(body, "board", dark, label="조사 노트 · 숯빛 단서판 · 판에 꽂은 쪽지 두 줄",
                 sub="단서판의 찢긴 종이 카드 · 흰 테 사진을 메모 카드로. 고정은 오른쪽 위 압정 아이콘(맨 앞 두 장), 그 뒤 최근 고친 순으로 두 줄에 번갈아. 노드 노트 카드는 작은 판 그림. 장미창은 장식(o2).")


# ───────── 4. 가린 항목 잠금 ─────────
def vault_dial(s=200):
    c = s / 2
    t = []
    for i in range(100):
        a = 2 * math.pi * i / 100 - math.pi / 2
        L = 0.07 if i % 10 == 0 else (0.05 if i % 5 == 0 else 0.03)
        t.append(f'<path d="M{c+c*.86*math.cos(a):.1f} {c+c*.86*math.sin(a):.1f}L{c+c*(.86-L)*math.cos(a):.1f} {c+c*(.86-L)*math.sin(a):.1f}"'
                 f' stroke-width="{0.9 if i % 10 == 0 else .45}"/>')
    nums = "".join(
        f'<text x="{c+c*.68*math.cos(2*math.pi*k/10-math.pi/2):.1f}" y="{c+c*.68*math.sin(2*math.pi*k/10-math.pi/2)+3:.1f}">{k*10}</text>'
        for k in range(10))
    knurl = "".join(
        f'<path d="M{c+c*.47*math.cos(2*math.pi*k/48):.1f} {c+c*.47*math.sin(2*math.pi*k/48):.1f}L{c+c*.53*math.cos(2*math.pi*k/48):.1f} {c+c*.53*math.sin(2*math.pi*k/48):.1f}"/>'
        for k in range(48))
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" aria-hidden="true" fill="none" stroke="var(--ink2)" stroke-width=".7">'
            f'<circle cx="{c}" cy="{c}" r="{c*.98:.1f}" stroke="var(--ln)"/><circle cx="{c}" cy="{c}" r="{c*.9:.1f}"/>{"".join(t)}'
            f'<g fill="var(--ink2)" stroke="none" font-family="EB Garamond,serif" font-size="10" text-anchor="middle">{nums}</g>'
            f'<circle cx="{c}" cy="{c}" r="{c*.55:.1f}"/>{knurl}<circle cx="{c}" cy="{c}" r="{c*.45:.1f}"/>'
            f'<path d="M{c-5} 3L{c+5} 3L{c} 11Z" fill="var(--mk)" stroke="none"/></svg>')


def lock_vault(dark=True):
    body = f"""
<div class="lb-void"><div class="lb-cone o2" style="height:360px"></div>
 <div class="lb-frag o2" style="left:40px;top:120px;width:18px;height:24px;transform:rotate(-12deg)"></div>
 <div class="lb-frag o2" style="left:244px;top:200px;width:14px;height:11px;transform:rotate(18deg)"></div></div>
<div class="top"><span class="ib">{ic('menu')}</span><span class="t">가린 항목</span></div>
<div class="lb-lock">
  <div class="lb-dial"><span class="o2" style="position:absolute;inset:0">{vault_dial(200)}</span><span class="core">{ic('lock', 24, 1.5)}</span></div>
  <div class="h2">가린 항목</div>
  <p>본인 확인 뒤에 열려요</p>
</div>
<div class="lb-sysdim"></div>
<div class="lb-bio">
  <div class="ap"><i></i>Civilight</div>
  <b>가린 항목 열기</b>
  <div class="fp">{ic('finger', 28, 1.4)}</div>
  <div class="s">지문 센서를 만져 주세요</div>
  <div class="bt"><span>PIN 사용</span><span>취소</span></div>
</div>"""
    return phone(body, "vault", dark, label="가린 항목 잠금 · 기억 금고 · 금고 문 다이얼 뒤로 뜨는 본인 확인",
                 sub="들어가자마자 시스템 생체 인증 시트가 뜬다(모양은 안드로이드 것, 앱이 못 바꿈). 뒤 바탕만 앱이 그림: 검은 허공 + 멈춰 있는 금고 다이얼 선화(돌지 않음, 장식 o2) + 자물쇠 하나. 가린 프로젝트 이름 · 개수는 확인 전에 보이지 않음.")


def lock_quiet(dark=False):
    body = f"""
<div class="top"><span class="ib">{ic('menu')}</span><span class="t">가린 항목</span></div>
<div class="lb-ql">
  <span class="lc">{ic('lock', 26, 1.4)}</span>
  <b>잠겨 있어요</b>
  <p>본인 확인을 마치면 가린 프로젝트가 보여요.</p>
  <span class="btn">{ic('finger', 16, 1.6)} 본인 확인</span>
  <div class="fine">5분 동안 보거나 고치지 않으면 다시 잠겨요.</div>
</div>"""
    return phone(body, "ink", dark, label="가린 항목 잠금 · 조용한 잉크 · 인증을 닫았을 때",
                 sub="시스템 시트에서 「취소」를 누른 뒤 남는 화면. 자물쇠 하나 · 한 줄 · 먹 주 단추 「본인 확인」. 다시 잠기는 규칙은 작은 글 한 줄(카운트다운 · 게이지 없음). 장식 0.")


# ───────── 5. 펼친 화면 ─────────
def wide_lib(dark=False):
    p0 = PROJ[0]
    shelf = "".join(book(p, 64) for p in PROJ[:10])
    body = f"""
<div class="lb-w">
  <div class="top" style="padding:0 10px"><span class="ib">{ic('menu')}</span><span class="t fd">서재</span><span class="ib" title="파일 열기">{ic('folder')}</span></div>
  <div class="lb-wmain">
    <div class="lb-wleft">
      {tabs_ink(0)}
      <div class="lb-shelf">{shelf}</div>
      <span class="fab" title="새 프로젝트" style="right:18px">{ic('plus', 22)}</span>
    </div>
    <div class="lb-wright">
      <span class="k">이어 쓰기</span>
      {cover(p0['art'], 104)}
      <div class="h2">{p0['n']}</div>
      <div class="chp">제3장 · 연회 다음 날</div>
      <div class="ex"><span class="sub"><span class="nm">에드먼드</span> <span class="ro">| 집사</span></span><p>…자물쇠는 처음부터 잠겨 있었습니다.</p></div>
      <div class="meta">{p0['t']} 고침 · 문서 {p0['docs']}</div>
      <span class="btn">이어 쓰기</span>
    </div>
  </div>
</div>"""
    return wide(body, "ink", dark, label="펼친 화면 · 서재 + 이어 쓰기 판 · 조용한 잉크",
                sub="왼쪽 5열 책장, 오른쪽 고정 판에 이어 쓰기(3:4 표지 · 장 · 마지막 대사 한 줄 자막 문법 · 먹 주 단추). 패널은 커버와 같이 ≡로 열어 구조를 바꾸지 않음. + 는 책장 칸 안쪽 아래.")


def wide_vault(dark=True):
    p0 = PROJ[0]
    shelf = "".join(book(p, 64) for p in PROJ[:10])
    body = f"""
<div class="lb-w">
  <div class="top" style="padding:0 10px"><span class="ib">{ic('menu')}</span><span class="t fd">서재</span><span class="ib" title="파일 열기">{ic('folder')}</span></div>
  <div class="lb-wmain">
    <div class="lb-wleft">
      {tabs_ink(0)}
      <div class="lb-shelf">{shelf}</div>
      <span class="fab" title="새 프로젝트" style="right:18px">{ic('plus', 22)}</span>
    </div>
    <div class="lb-wright" style="border-left:0;background:var(--bg)">
      <div class="lb-cone o2" style="left:50%;width:240px;height:300px;top:0"></div>
      <div class="lb-pool o2" style="top:186px;width:170px"></div>
      <span class="k" style="position:relative">이어 쓰기</span>
      <span style="position:relative">{cover(p0['art'], 112, 'mid')}</span>
      <div style="position:relative;display:flex;justify-content:center"><div class="lb-pill" style="margin-top:14px">{dia(8)}<span class="nm">{p0['n']}</span></div></div>
      <div class="chp" style="position:relative;text-align:center;margin-top:8px">제3장 · 연회 다음 날 · {p0['t']}</div>
      <span class="btn chf" style="position:relative">이어 쓰기</span>
    </div>
  </div>
</div>"""
    return wide(body, "vault", dark, label="펼친 화면 · 서재 + 이어 쓰기 판 · 기억 금고",
                sub="같은 구조에 무대만 바꿈: 오른쪽 판이 검은 허공 속 조명 한 줄기, 표지 아래 「◆ 이름」 알약(넘기는 판이 아니라 분수 숫자는 뺌). 책장은 평범한 격자 그대로(은유는 겉옷). 조명은 장식(o2).")


SECTIONS = [
    {"id": "lb-library", "title": "서재",
     "lede": "프로젝트(세계관 파일)를 고르고 관리하는 화면. 맨 위 이어 쓰기 → 진행 중 | 보관 탭 → 3:4 표지 책장. 주 단추 하나 = 새 프로젝트(+), 파일 열기는 위 막대.",
     "items": [lib_ink(False), lib_vault(True), lib_board(True), lib_brass(False), lib_archive(False)],
     "notes": '<p class="d">조용한 잉크가 기본안 — 지금 앱 구조 그대로이고 표지 비율만 3:4. 기억 금고는 가장 강한 무대지만 격자를 한 권씩 넘기기로 바꾸므로 (흐름 변경)이다 — 홈의 모래시계 넘기기와 겹치는 것이 약점.</p>'
              '<p class="d">숯빛 단서판은 「새 프로젝트 = 판 위 빈 액자」라 + 단추가 따로 없다. 황동 진열장은 2열이라 한 화면에 네 권 — 이름판을 읽기 쉬운 대신 책이 적게 보인다.</p>'
              '<p class="d">보관 탭은 기억 금고의 밝은 판(옅은 회색)에 흑백 표지 목록 — 조명 · 조각 없이 「넣어 둔 것」을 색 빼기로만 말한다.</p>'},
    {"id": "lb-panel", "title": "서재 패널",
     "lede": "서재 위 막대 ≡로 여는 왼쪽 패널. 홈 · 서재 · 즐겨찾기 · 조사 노트 · 가린 항목, 아래 끝 설정. 할 일 = 다른 곳으로 가기 하나.",
     "items": [panel_ink(True), panel_rail(True), panel_cab(True)],
     "notes": '<p class="d">줄 목록(조용한 잉크)이 가장 빨리 읽힌다. 원형 아이콘 줄은 같은 다섯 줄에 게임의 레일 문법만 입힌 것 — 고른 원의 금 고리 하나가 유일한 강조.</p>'
              '<p class="d">타일 격자는 넷으로 줄였지만 「지금 어디」를 큰 제목으로 따로 말해야 해서 한 단계 더 읽힌다. 순서는 범위 문서의 최신 줄(홈 · 서재 · …)을 따라 홈을 맨 위에 넣었다.</p>'},
    {"id": "lb-notes", "title": "조사 노트 목록",
     "lede": "프로젝트에 넣기 전 자료를 모아 두는 곳. 고정 → 최근 고친 순 목록, 아래 「메모 적기…」 막대 하나로 바로 쓴다.",
     "items": [notes_ink(False), notes_board(True)],
     "notes": '<p class="d">목록형은 한 화면에 여섯 개, 판형은 다섯–여섯 장이지만 노드 노트 · 사진이 한눈에 구별된다. 두 안 모두 「…에 보냄」은 남보라 한 줄(이어짐 색).</p>'
              '<p class="d">노드 노트를 새로 만드는 자리는 범위 문서에 없어 그리지 않았다(막대는 메모만) — 개선 노트 후보.</p>'},
    {"id": "lb-lock", "title": "가린 항목 잠금",
     "lede": "가린 항목에 들어가면 생체 인증(없으면 기기 PIN)이 저절로 뜬다. 앱이 그리는 것은 그 뒤 바탕과, 취소했을 때 남는 화면뿐.",
     "items": [lock_vault(True), lock_quiet(False)],
     "notes": '<p class="d">금고 다이얼은 모양으로만 쓴 정지 선화다 — 돌리거나 번호를 맞추는 동작은 없고, 조용히 단계에서는 자물쇠 하나만 남는다.</p>'},
    {"id": "lb-wide", "title": "펼친 서재",
     "lede": "펼친 화면 = 왼쪽 책장 + 오른쪽 이어 쓰기 판. 주 단추는 판의 「이어 쓰기」, 새 프로젝트는 책장의 +.",
     "items": [wide_lib(False), wide_vault(True)],
     "notes": '<p class="d">두 안 모두 구조는 같다 — 왼쪽 5열 책장, 오른쪽 이어 쓰기 판. 잉크 안은 판에 마지막 대사 한 줄(자막 문법)까지 보여 「어디서 멈췄나」를 바로 알려 준다.</p>'
              '<p class="d">금고 안은 판을 조명 하나로 바꿔 「지금 쓰던 책」을 무대 가운데 두지만, 대사 한 줄이 빠진다. 커버 화면 기억 금고 안과 달리 책장 격자를 그대로 두어 (흐름 변경)이 아니다.</p>'},
]
