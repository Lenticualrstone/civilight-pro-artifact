"""3판 — 사무소(홈). 게임 Journey 화면 문법으로 겉만 바꾸고, 화면 구성 · 흐름은 지금 앱(feature/home Home.kt · HomeArrange.kt) 그대로.

지금 앱(바꾸지 않는 것):
- 기본 배치 = 전체 화면(HomeLayout.FullScreen), 기본 보기 = 현상 액자(HomeView.Frame). 무대는 어느 테마에서나 먹(StageInk).
- 위: ≡ 「사이드 패널 열기」(패널이 늘 보이지 않을 때) · 오른쪽 서재 아이콘 — 막대 · 제목 없음, 아이콘만.
- 아래: 제목(2줄까지) · 한 줄 소개 · 날짜(펼친 화면은 + 원고 N장 · 위키 N) → ‹ 열기 › → 칸 표시(점 · 끝에 +, 9칸 이상이면 「2 / 9」).
- 끝 칸: 무대 가운데 「+」, 「새 프로젝트」 · 「여기서 새 프로젝트를 시작해요」 · 「서재에 넣어 두고, 즐겨찾기하면 여기에 떠요」, 가운데 버튼 「새 프로젝트」 → 새 프로젝트 시트.
- 좌우 넘기기 · 짧게 누르기 = 무대 반응 · 길게 = 사무소 정리. 「열기」 = 녹는 전환으로 개요.
- 사무소 정리: ✕ · 「사무소 정리」(즐겨찾기 N개) · 「완료」, 줄 = 손잡이 · 표지 · 제목 · 소개 · 날짜 · ⋮, 끝에 점선 칸.
- 빈 홈: 무대 가운데 「+」, 「사무소가 비어 있어요」 + 안내 + 「서재로」(‹ › · 칸 표시 없음).
- 펼친 화면: 패널 늘 보임, 무대(58%) 아래 ‹ 칸 표시 ›, 오른쪽 요약 판.
"""
from base import ic, phone, wide, IC
from v3_kit import art, top, pill, li, ref_table

PREFIX = "v3h-"
USES_DM = False

IC.setdefault("v3h_l", '<path d="M15 6l-6 6 6 6"/>')
IC.setdefault("v3h_up", '<path d="M12 19V5M6 11l6-6 6 6"/>')
IC.setdefault("v3h_dn", '<path d="M12 5v14M6 13l6 6 6-6"/>')
IC.setdefault("v3h_star", '<path d="M12 3.5l2.6 5.5 6 .7-4.4 4.1 1.2 6L12 16.8l-5.4 3 1.2-6-4.4-4.1 6-.7z"/>')

# (제목, 한 줄 소개, 날짜, 표지, 원고 장, 위키, 바로 가기 점 색 — 앱은 표지에서 뽑은 모래시계 빛 색)
PROJ = [
    ("은빛 궁전의 밤", "연회 다음 날 아침, 은 식기 넷이 사라졌다.", "오늘 9:12", "palace", 6, 14, "#a9b4d2"),
    ("왕립 감찰원 기록", "감찰관 리안이 남긴 사건 기록들.", "어제 21:40", "archive", 3, 9, "#c4b8a6"),
    ("동쪽 회랑의 편지", "동쪽 회랑에서 주운 봉인된 편지 한 통.", "12월 14일", "letters", 2, 5, "#d3c8ae"),
    ("실버리움 연구 노트", "녹으면 틈으로 스미는 은을 다룬 노트.", "12월 2일", "lab", 1, 7, "#a8b6c6"),
]
N = len(PROJ)

CSS = r"""
/* 무대는 어느 테마에서나 먹(앱 StageInk.ground) — 판 색을 먹으로 */
.pf.v3.v3h-ink .ph{background:#0a0a0c!important}
.v3h-live .v3h-st{touch-action:pan-y}
.v3h-st{position:absolute;left:0;right:0;bottom:0;top:24px;background:#0a0a0c;color:#f3f1ec;overflow:hidden}
.v3h-st.in{top:74px}
/* 위 아이콘 줄 — 막대 · 바탕 없음(앱 그대로), ≡는 새긴 액자 */
.v3h-tp{position:absolute;left:8px;right:8px;top:6px;height:40px;display:flex;align-items:center;justify-content:space-between;z-index:3}
.v3h-tp .v3-eng{width:38px;height:38px}
.v3h-ib{width:40px;height:40px;display:grid;place-items:center;color:#f3f1ec}
/* 칸 번호 — 큰 가는 세리프 숫자(Journey) */
.v3h-no{position:absolute;left:20px;top:54px;display:flex;align-items:baseline;gap:6px;z-index:2}
.v3h-no small{font:300 11px var(--fd);color:#a9a59d;letter-spacing:.06em}
.v3h-st.in .v3h-no{top:14px}
/* 현상 액자 자리(정지 그림) — 흰 테 사진 액자 하나 */
.v3h-fr{position:absolute;left:50%;top:118px;width:var(--fw,176px);transform:translateX(-50%);background:#e8e7e4;padding:5px 5px 18px;
  filter:drop-shadow(0 10px 18px rgba(0,0,0,.6));transition:opacity .2s}
.v3h-fr svg.art{display:block;width:100%;height:auto}
.v3h-st.in .v3h-fr{top:72px;--fw:150px}
/* 끝 칸 「+」 — 64dp = 50px, 새긴 액자 */
.v3h-plus{position:absolute;left:50%;top:50%;width:50px;height:50px;transform:translate(-50%,-50%);display:none!important;z-index:2}
.v3h-st.end .v3h-plus,.v3h-st.empty .v3h-plus{display:grid!important}
.v3h-st.end .v3h-fr{opacity:0}
.v3h-st.end .v3h-no{display:none}
/* 아래 묶음: 글 → ‹ 열기 › → 칸 표시 (간격 14dp = 11px) */
.v3h-bt{position:absolute;left:16px;right:16px;bottom:12px;display:flex;flex-direction:column;align-items:center;gap:11px;z-index:2}
.v3h-tx{min-height:76px;width:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:3px}
.v3h-tx b{font:400 19px/1.28 var(--fd);color:#f3f1ec;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v3h-tx p{margin:0;font-size:11px;line-height:1.45;color:#d2cfc8;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v3h-tx i{font-style:normal;font-size:9px;color:#a9a59d}
.v3h-ctl{display:flex;align-items:center;gap:11px}
.v3h-ctl .v3-eng{width:40px;height:40px}
.v3h-ctl .v3-eng.off{opacity:.35;cursor:default}
.v3h-ctl .v3-pill.pr>span{min-width:96px;font-size:12.5px}
/* 칸 표시 — 가는 반투명 막대 조각(지금 칸만 밝게) + 끝 「+」 */
.v3h-dots{display:flex;align-items:center;gap:5px;height:11px}
.v3h-dots .v3-bar{width:16px;transition:width .2s}
.v3h-dots .v3-bar>i{right:0;opacity:0;transition:opacity .2s}
.v3h-dots .v3-bar.on{width:28px}.v3h-dots .v3-bar.on>i{opacity:1}
.v3h-dots .pl{color:rgba(243,241,236,.45);display:grid;place-items:center}
.v3h-dots .pl.on{color:#f3f1ec}
/* 밝은 테마에서도 무대 위 부품은 먹 무대 색 그대로(키트의 .ph.lt 뒤집기를 되돌림) */
.ph.lt .v3h-st .v3-eng{background:#131316;color:#d6d6da;box-shadow:inset 0 0 0 1px #85858c,inset 0 0 0 3px #131316,inset 0 0 0 3.6px #45454b}
.ph.lt .v3h-st .v3-pill.pr{--b:#e4e3df;--f:#dcdbd7;--t:#17171a}
.ph.lt .v3h-st .v3-num{color:#ececee}
.ph.lt .v3h-st .v3-bar{background:rgba(255,255,255,.18)}.ph.lt .v3h-st .v3-bar>i{background:#e6e6e8}
.ph.lt .v3h-st .v3-pn{background:#0b0b0d;color:#e6e6e8}
/* 새 프로젝트 시트 */
.v3h-sh .lb{font-size:9px}
.v3h-sh .v3-in{margin-bottom:2px}
.v3h-sh .ft{display:flex;gap:8px;margin-top:14px}
.v3h-sh .ft .v3-pill{flex:1}
/* 사무소 정리 */
.v3h-ar{position:absolute;left:0;right:0;top:24px;bottom:0;background:#141416;z-index:8}
.ph.lt .v3h-ar{background:#e9e8e4}
.v3h-ar .v3-top .v3-pill{margin-right:2px}
.v3h-ar .bd{position:absolute;left:12px;right:12px;top:50px;bottom:0;padding-top:8px}
.v3h-ar .hn{font-size:11px;color:#8b8b92;padding:0 4px 8px;line-height:1.45}
.ph.lt .v3h-ar .hn{color:#5f5f66}
.v3h-ar .v3-row{min-height:57px;padding:4px 2px 4px 0;gap:6px}
.v3h-ar .v3-top .v3-eng.lead,.pf.v3h-x .v3-top .v3-eng.lead{width:38px;height:38px}
.v3h-ar .v3-row .gr{width:38px;height:46px;display:grid;place-items:center;color:#55555c;flex:none;cursor:grab}
.v3h-cv{width:32px;height:43px;flex:none;background:#e8e7e4;padding:2px;box-shadow:0 0 0 1px rgba(0,0,0,.25)}
.v3h-cv svg.art{display:block;width:100%;height:100%}
.v3h-ar .v3-row .tx b{display:block;font:400 12.5px/1.3 var(--fsr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v3h-ar .v3-row .end{min-width:38px}
.v3h-ar .tail{height:44px;display:flex;align-items:center;gap:8px;padding:0 13px;border:1px dashed rgba(255,255,255,.28);color:rgba(220,220,224,.7);font-size:11px;margin-top:2px}
.ph.lt .v3h-ar .tail{border-color:rgba(0,0,0,.3);color:rgba(38,38,43,.7)}
.v3h-mn{position:absolute;right:16px;width:176px;padding:4px 10px;z-index:6;border:1px solid #3a3a40;box-shadow:0 14px 30px rgba(0,0,0,.6)}
.v3h-mn .v3-li{min-height:46px}
.v3h-mn .v3-li.off{opacity:.38}
.v3h-mn .v3-li{border-bottom:0}
.v3h-mn hr{margin:2px 0}
/* 빈 홈 */
.v3h-st.empty .v3h-tx{min-height:0;gap:6px}
.v3h-st.empty .v3h-tx p{-webkit-line-clamp:3}
/* 펼친 화면 */
.v3h-wd{position:absolute;inset:0;background:#0a0a0c;color:#f3f1ec}
.v3h-wd .v3h-fr{top:120px;--fw:156px;left:186px}
.v3h-wd .v3h-no{top:18px;left:22px}
.v3h-wd .wb{position:absolute;left:0;width:371px;bottom:14px;display:flex;justify-content:center;align-items:center;gap:11px}
.v3h-wd .wb .v3-eng{width:38px;height:38px}
.v3h-wd .wb .v3-eng.off{opacity:.35}
.v3h-sm{position:absolute;left:375px;right:12px;top:10px;bottom:10px;padding:8px 14px 12px;overflow:hidden;border:1px solid #3a3a40}
.v3h-sm .hd{display:flex;justify-content:flex-end;margin:-2px -8px 0 0}
.v3h-sm .v3h-tx{min-height:0;gap:3px}
.v3h-sm .v3h-tx b{font-size:18px}
.v3h-sm .lb{margin:10px 0 2px}
.v3h-sm .v3-li{min-height:38px;padding:2px}
.v3h-sm .op{display:flex;justify-content:center;margin:10px 0 2px}
.v3h-sm .sc{display:flex;align-items:center;gap:10px;min-height:38px;padding:0 4px;font-size:11px;color:#d2cfc8;border-bottom:1px solid #1d1d21}
.v3h-sm .sc i{width:6px;height:6px;border-radius:50%;flex:none}
.v3h-sm .sc.on{color:#f3f1ec;font-weight:600}
"""


def cover(kind, w, h):
    """표지(3:4) — art()는 가운데를 잘라 세로로 채운다."""
    return art(kind, w, h)


def frame(k, wpx=176):
    t = PROJ[k]
    aw = wpx - 10
    return f'<div class="v3h-fr" data-k="{k}" style="--fw:{wpx}px">{cover(t[3], aw, int(aw * 4 / 3))}</div>'


def counter(k):
    if k >= N:
        return '<div class="v3h-no"><span class="v3-num">+</span></div>'
    return f'<div class="v3h-no"><span class="v3-num">{k + 1:02d}</span><small>/ {N:02d}</small></div>'


def dots(k):
    segs = "".join(f'<span class="v3-bar{" on" if i == k else ""}"><i></i></span>' for i in range(N))
    return f'<div class="v3h-dots" aria-hidden="true">{segs}<span class="pl{" on" if k == N else ""}">{ic("plus", 10, 1.8)}</span></div>'


def texts(k, amount=False):
    if k >= N:
        return ('<div class="v3h-tx"><b>새 프로젝트</b><p>여기서 새 프로젝트를 시작해요</p>'
                '<i>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</i></div>')
    t = PROJ[k]
    meta = t[2] + (f" · 원고 {t[4]}장 · 위키 {t[5]}" if amount else "")
    return f'<div class="v3h-tx"><b>{t[0]}</b><p>{t[1]}</p><i>{meta}</i></div>'


def controls(k):
    left = f'<button class="v3-eng{" off" if k == 0 else ""}" data-h="prev" aria-label="이전 프로젝트">{ic("v3h_l", 20, 1.6)}</button>'
    right = f'<button class="v3-eng{" off" if k >= N else ""}" data-h="next" aria-label="다음 프로젝트">{ic("chevr", 20, 1.6)}</button>'
    mid = pill("열기", pr=True, icon="book", attrs='data-h="open"') if k < N else pill("새 프로젝트", pr=True, icon="plus", attrs='data-h="new"')
    return f'<div class="v3h-ctl">{left}{mid}{right}</div>'


def plus_on_stage():
    return f'<button class="v3-eng v3h-plus" data-h="new" aria-label="새 프로젝트">{ic("plus", 22, 1.5)}</button>'


def top_icons(menu=True):
    m = f'<span class="v3-eng">{ic("menu", 17, 1.5)}</span>' if menu else "<span></span>"
    return f'<div class="v3h-tp">{m}<span class="v3h-ib">{ic("book", 21, 1.5)}</span></div>'


def stage(k, inside=False, frame_w=176):
    """무대 한 장. inside = 「무대 안」 배치(위 막대 아래에만 먹 무대)."""
    cls = "v3h-st" + (" in" if inside else "") + (" end" if k >= N else "")
    fr = frame(min(k, N - 1), frame_w)
    tp = "" if inside else top_icons()
    return (f'<div class="{cls}">{tp}{counter(k)}{fr}{plus_on_stage()}'
            f'<div class="v3h-bt">{texts(k)}{controls(k)}{dots(k)}</div></div>')


def new_sheet():
    return ('<div class="v3-dim v3h-shd"></div><div class="v3-pn sheet v3h-sh">'
            '<h4>새 프로젝트</h4>'
            '<div class="lb">제목</div><div class="v3-in ph0"><span class="cur"></span>예: 유리등 항로</div>'
            '<div class="lb">한 줄 소개 (나중에 써도 돼요)</div><div class="v3-in ph0">이 이야기는…</div>'
            f'<div class="ft">{pill("취소", attrs="data-h=cancel")}{pill("만들기", pr=True)}</div></div>')


def arrange(menu_on=None):
    """사무소 정리(길게 누르기). menu_on = ⋮ 메뉴를 펼친 줄 번호."""
    done = pill("완료", pr=True, attrs='data-h="done"')
    tb = top("사무소 정리", small=f"즐겨찾기 {N}개", lead="x", right=(), top_px=0)
    tb = tb.replace('<span class="v3-eng lead">', '<span class="v3-eng lead" data-h="done">', 1)
    tb = tb[: -len("</div>")] + done + "</div>"
    rows = ""
    for i, t in enumerate(PROJ):
        rows += (f'<div class="v3-row"><span class="gr">{ic("drag", 18, 1.5)}</span>'
                 f'<span class="v3h-cv">{cover(t[3], 28, 39)}</span>'
                 f'<span class="tx"><b>{t[0]}</b><i>{t[1]} · {t[2]}</i></span>'
                 f'<span class="end">{ic("more", 18, 1.6)}</span></div>')
    tail = f'<div class="tail">{ic("plus", 15, 1.5)}새 프로젝트 칸 · 늘 맨 끝</div>'
    mn = ""
    if menu_on is not None:
        y = 50 + 8 + 24 + menu_on * 63 + 50
        mn = (f'<div class="v3-pn v3h-mn" style="top:{y}px">'
              + li("앞으로 옮기기", icon="v3h_up", cls="off" if menu_on == 0 else "")
              + li("뒤로 옮기기", icon="v3h_dn", cls="off" if menu_on == N - 1 else "")
              + li("서재에서 보기", icon="book") + "<hr>"
              + li("즐겨찾기에서 빼기", icon="v3h_star") + "</div>")
    return (f'<div class="v3h-ar">{tb}<div class="bd"><div class="hn">끌어서 순서를 바꿔요. 사무소에서 이 순서대로 넘겨요.</div>'
            f'{rows}{tail}</div>{mn}</div>')


# ── 화면 ──
def home_live():
    """① 기본 — 넘겨 보기(‹ › · 좌우 끌기), 끝 칸 「새 프로젝트」 시트, 길게 누르기 = 사무소 정리."""
    frames = "".join(frame(k) for k in range(N))
    st = (f'<div class="v3h-st">{top_icons()}<div class="v3h-cnt">{counter(0)}</div>'
          f'<div class="v3h-frs">{frames}</div>{plus_on_stage()}'
          f'<div class="v3h-bt"><div class="v3h-txw">{texts(0)}</div><div class="v3h-ctw">{controls(0)}</div><div class="v3h-dw">{dots(0)}</div></div>'
          f'{new_sheet()}</div>')
    body = '<div class="v3-s">' + st + arrange() + '</div>'
    return phone(body, "board", True, cls="v3 v3h-ink v3h-live",
                 label="① 사무소 — 기본(현상 액자, 눌러 보기)",
                 sub="‹ › 나 좌우로 끌어 넘기면 칸이 바뀌고, 끝 칸에서 「새 프로젝트」 → 시트(취소로 닫힘). 무대를 길게 누르면 사무소 정리(✕ · 완료로 돌아옴). "
                     "큰 가는 숫자 「01 / 04」 = 지금 칸(앱이 9칸 이상일 때 쓰는 「1 / 4」와 같은 정보), 아래 가는 막대 조각 = 점 줄. "
                     "무대 · 기울기 · 빛 흐림 · 넘길 때 표지 섞임 · 「열기」의 녹는 전환은 앱 효과 그대로(여기선 정지 그림).")


def home_end():
    body = '<div class="v3-s">' + stage(N) + '</div>'
    return phone(body, "board", True, cls="v3 v3h-ink",
                 label="② 끝 칸 — 새 프로젝트",
                 sub="무대 빛이 꺼지고 가운데 「+」(64dp, 새긴 액자). 큰 숫자는 비우고(가운데 「+」와 겹쳐 읽히지 않게 — 앱의 「+」 숫자와 같은 뜻), 막대 조각은 모두 흐리고 끝 「+」만 밝게. "
                     "가운데 버튼 「새 프로젝트」 → 새 프로젝트 시트(제목 · 한 줄 소개 · 취소 · 만들기, 글쇠판이 함께 뜸 — 앱 그대로). › 는 흐림.")


def home_arrange():
    body = '<div class="v3-s">' + arrange(menu_on=0) + '</div>'
    return phone(body, "board", True, cls="v3",
                 label="③ 사무소 정리 — 길게 누르면",
                 sub="위 막대 ✕ · 「사무소 정리」(즐겨찾기 4개) · 「완료」(밝은 알약). 줄 = 회백 종이 띠: 끌기 손잡이 · 흰 테 표지 · 세리프 제목 · 소개 · 날짜 · ⋮. "
                     "⋮ = 먹 판 메뉴(첫 줄은 「앞으로 옮기기」 흐림). 맨 아래 점선 칸은 옮길 수 없음. 든 줄 · 놓일 자리 점선은 앱 그대로.")


def home_light():
    tb = top("사무소", lead="menu", right=("book",))
    body = '<div class="v3-s">' + tb + stage(1, inside=True, frame_w=150) + '</div>'
    return phone(body, "board", False, cls="v3 v3h-x",
                 label="④ 밝게 — 「무대 안」 배치",
                 sub="앱은 밝은 테마에서도 무대가 먹이다(전체 화면이면 ①과 똑같이 보인다). 테마를 따르는 곳은 「무대 안」 배치의 위 막대와 사무소 정리뿐이라, "
                     "여기선 밝은 위 막대(≡ · 「사무소」 · 서재) 아래 먹 무대를 그렸다.")


def home_empty():
    st = ('<div class="v3h-st empty">' + top_icons() + plus_on_stage()
          + '<div class="v3h-bt"><div class="v3h-tx"><b>사무소가 비어 있어요</b><p>서재에서 별을 누르시면 여기에 띄워 둘게요.</p></div>'
          + pill("서재로", pr=True, icon="book") + '</div></div>')
    return phone('<div class="v3-s">' + st + '</div>', "board", True, cls="v3 v3h-ink",
                 label="⑥ 빈 사무소 — 즐겨찾기가 없을 때",
                 sub="무대 가운데 「+」(앱 그대로 — 누르면 새 프로젝트), 아래 안내 두 줄 + 「서재로」. ‹ › · 칸 표시 · 숫자는 없다.")


def home_wide():
    k = 0
    t = PROJ[k]
    recent = "".join(li(c, icon="pen") for c in ["2장 · 연회 다음 날", "3장 · 식기장 앞에서", "1장 · 은빛 궁전의 밤"])
    shortcuts = "".join(f'<div class="sc{" on" if i == k else ""}"><i style="background:{p[6]}"></i>{p[0]}</div>' for i, p in enumerate(PROJ))
    left = (f'<button class="v3-eng off" aria-label="이전 프로젝트">{ic("v3h_l", 18, 1.6)}</button>'
            + dots(k) + f'<button class="v3-eng" aria-label="다음 프로젝트">{ic("chevr", 18, 1.6)}</button>')
    side = (f'<div class="v3-pn v3h-sm"><div class="hd"><span class="v3h-ib">{ic("book", 20, 1.5)}</span></div>'
            + texts(k, amount=True)
            + f'<div class="lb">최근에 쓴 곳</div>{recent}'
            + f'<div class="op">{pill("열기", pr=True, icon="book")}</div>'
            + f'<div class="lb">프로젝트 바로 가기</div>{shortcuts}</div>')
    body = (f'<div class="v3-s"><div class="v3h-wd">{counter(k)}{frame(k, 156)}'
            f'<div class="wb">{left}</div>{side}</div></div>')
    return wide(body, "board", True, h=540, label="⑤ 펼친 화면 — 무대 + 옆 요약 판",
                sub="앱 그대로 왼쪽 패널은 늘 보여서 ≡ 가 없다(이 그림에선 생략). 무대 영역(58%) 아래엔 ‹ 칸 표시 › 만, 「열기」는 오른쪽 요약 판에. "
                    "요약 판 = 먹 판: 서재 아이콘 · 제목 · 소개 · 날짜 · 원고 N장 · 위키 N, 「최근에 쓴 곳」 장 셋(누르면 그 장으로), 「열기」, 「프로젝트 바로 가기」. "
                    "판 뒤 흐림(배경 블러 · 서리유리)은 앱 설정 그대로.").replace('class="pf wide"', 'class="pf wide v3 v3h-ink"', 1)


def _js_data():
    import json
    return json.dumps([[p[0], p[1], p[2]] for p in PROJ], ensure_ascii=False)


JS = r"""<script>(()=>{
const P=__DATA__, N=P.length;
const pad=n=>String(n).padStart(2,'0');
document.querySelectorAll('.pf.v3h-live .ph').forEach(ph=>{
  const st=ph.querySelector('.v3h-st'), ar=ph.querySelector('.v3h-ar');
  const sh=ph.querySelector('.v3h-sh'), shd=ph.querySelector('.v3h-shd');
  let k=0;
  const show=(el,on)=>{el.style.display=on?'':'none';};
  show(ar,false); show(sh,false); show(shd,false);
  const draw=()=>{
    const end=k>=N;
    st.classList.toggle('end',end);
    ph.querySelectorAll('.v3h-frs .v3h-fr').forEach((f,i)=>{f.style.opacity=(i===Math.min(k,N-1))?(end?0:1):0;});
    ph.querySelector('.v3h-cnt').innerHTML=end?'<div class="v3h-no"><span class="v3-num">+</span></div>'
      :'<div class="v3h-no"><span class="v3-num">'+pad(k+1)+'</span><small>/ '+pad(N)+'</small></div>';
    const tx=ph.querySelector('.v3h-txw .v3h-tx');
    tx.innerHTML=end?'<b>새 프로젝트</b><p>여기서 새 프로젝트를 시작해요</p><i>서재에 넣어 두고, 즐겨찾기하면 여기에 떠요</i>'
      :'<b>'+P[k][0]+'</b><p>'+P[k][1]+'</p><i>'+P[k][2]+'</i>';
    const prev=ph.querySelector('[data-h=prev]'), next=ph.querySelector('[data-h=next]');
    prev.classList.toggle('off',k===0); next.classList.toggle('off',end);
    ph.querySelector('.v3h-ctw [data-h=open]').style.display=end?'none':'';
    ph.querySelector('.v3h-ctw [data-h=new]').style.display=end?'':'none';
    ph.querySelectorAll('.v3h-dots .v3-bar').forEach((b,i)=>b.classList.toggle('on',i===k));
    ph.querySelector('.v3h-dots .pl').classList.toggle('on',end);
  };
  // 끝 칸 버튼(「새 프로젝트」)을 열기 옆에 하나 더 만들어 둔다
  const op=ph.querySelector('.v3h-ctw [data-h=open]');
  const nw=op.cloneNode(true); nw.dataset.h='new'; nw.querySelector('span').innerHTML=__NEWBTN__; op.after(nw);
  const go=d=>{const n=Math.max(0,Math.min(N,k+d)); if(n!==k){k=n;draw();}};
  draw();
  let x0=null,t0=null,lp=null,moved=false;
  st.addEventListener('pointerdown',e=>{
    if(e.target.closest('button,.v3h-sh')) return;
    x0=e.clientX;moved=false;clearTimeout(lp);
    lp=setTimeout(()=>{if(!moved){show(ar,true);x0=null;}},500);
  });
  st.addEventListener('pointermove',e=>{if(x0!==null&&Math.abs(e.clientX-x0)>8){moved=true;clearTimeout(lp);}});
  const up=e=>{clearTimeout(lp); if(x0===null) return; const dx=e.clientX-x0; x0=null; if(Math.abs(dx)>30) go(dx<0?1:-1);};
  st.addEventListener('pointerup',up); ['pointerleave','pointercancel'].forEach(t=>st.addEventListener(t,()=>{clearTimeout(lp);x0=null;}));
  ph.addEventListener('click',e=>{
    const b=e.target.closest('[data-h]'); if(!b) return;
    const h=b.dataset.h;
    if(h==='prev') go(-1); else if(h==='next') go(1);
    else if(h==='new'){show(sh,true);show(shd,true);}
    else if(h==='cancel'){show(sh,false);show(shd,false);}
    else if(h==='done') show(ar,false);
  });
  shd.addEventListener('click',()=>{show(sh,false);show(shd,false);});
});
})();</script>"""
JS = (JS.replace("__DATA__", _js_data())
        .replace("__NEWBTN__", repr(ic("plus", 14, 1.5) + "새 프로젝트")))


REF = [
    ("바탕", "무늬 없는 먹(#0a0a0c) 무대 한 장 — 어느 테마에서나", "Journey: 흑백 장면 한 장이 화면 전체", "무대(현상 액자 · 모래시계) 전체 화면, 앱 무대 색 그대로"),
    ("장면", "흰 테 사진 액자 하나(표지 3:4) — 정지 그림", "흑백 조형 장면", "현상 액자 효과 · 기울기 · 빛 흐림 · 표지 섞임(그대로)"),
    ("위", "≡ = 새긴 액자 38px, 서재 아이콘 — 막대 · 제목 없음", "Journey 위 모서리 작은 아이콘", "≡ 「사이드 패널 열기」 · 서재(아이콘만, 바탕 없음)"),
    ("칸 번호", "큰 가는 세리프 숫자 「01 / 04」, 끝 칸 「+」", "큰 가는 세리프 숫자", "점 줄 · 9칸 이상 「2 / 9」(같은 정보, 새 숫자 아님)"),
    ("칸 표시", "가는 반투명 막대 조각, 지금 칸만 밝고 길게 + 끝 「+」", "가는 반투명 진행 막대", "점(지금 = 긴 알약) + 끝 「+」"),
    ("글", "제목 세리프 19px(24sp) 2줄까지 · 소개 11px · 날짜 9px", "세리프 제목", "제목 · 한 줄 소개 · 날짜(펼친 화면은 + 원고 · 위키 수)"),
    ("단추", "‹ › = 새긴 액자 40px(48dp), 「열기」 · 「새 프로젝트」 · 「서재로」 = 밝은 알약", "밝은 모서리 깎인 알약", "‹ (첫 칸 흐림) · 흰 알약 · › (끝 칸 흐림)"),
    ("사무소 정리", "먹 위 막대 + 회백 종이 띠 57px(72dp) + 먹 판 메뉴 + 점선 칸", "단서판 서랍(종이 띠 · 먹 판)", "✕ · 제목 · 즐겨찾기 N개 · 완료, 끌기 · ⋮ 메뉴 넷, 점선 끝 칸"),
    ("펼친 화면", "무대 58% + 오른쪽 먹 판 요약", "인물 화면 오른쪽 가는 먹 칸", "옆 요약 판(최근에 쓴 곳 · 열기 · 바로 가기), 판 뒤 흐림 설정"),
    ("움직임", "새로 더한 것 없음(시안은 칸 바꿈 때 0.2초 페이드로 자리만 — 앱 넘기기 곡선이 실제)", "상시 움직임 없음", "넘기기 320ms · ‹ › 420ms · 녹는 전환 · 끝 칸 「+」 나타남"),
]


SECTIONS = [
    {"id": "v3-home", "nav": "사무소", "title": "사무소(홈) — 겉은 게임 Journey 화면, 쓰는 법은 지금 앱",
     "lede": "화면 구성 · 글 · 누르는 순서는 지금 앱 사무소(코드 기준) 그대로 두고, 겉모습만 Journey 화면 문법(장면 한 장 · 큰 가는 숫자 · 가는 막대 · 밝은 알약)으로 바꿨다. "
             "「장면 한 장」은 앱의 무대 그 자체라 새로 꾸미지 않았다 — 기본 보기(현상 액자)를 흰 테 사진 액자 하나로 자리만 보였다. 누르는 것 48dp · 글 14sp 기준(예외는 3판 맨 위).",
     "items": [home_live(), home_end(), home_arrange(), home_light(), home_wide(), home_empty()],
     "notes": '<h3 style="margin-top:20px">실물에서 가져온 것 · 앱에서 그대로 둔 것</h3>' + ref_table(REF)
              + '<p class="note v3-ref"><b>정해 주실 것</b> · ① 「밝게」: 앱은 밝은 테마에서도 사무소 무대가 먹이라 밝은 무대를 그리지 않고 「무대 안」 배치로 보였다 — 밝은 무대를 따로 원하시면 흐름 밖 새 요소라 따로 정해야 한다. '
                '② 펼친 화면 「프로젝트 바로 가기」의 작은 색 점(앱: 표지에서 뽑은 모래시계 빛 색)은 무채 규칙과 부딪힌다 — 표지 삽화 색으로 보고 남길지, 흰 점으로 바꿀지.</p>'
              + '<p class="note v3-ref"><b>출처</b> · 프레임: YouTube C0hyZBXbsv4 「COMPLETE Silver Palace Beginners Guide」 0:50 Journey 화면(캡처는 넣지 않음). '
                '앱: feature/home Home.kt(HomeContent · HomeStageScreen · PlusOnStage · HomeBottom · StageTexts · PageDots · HomeWide) · HomeArrange.kt · Library.kt(NewProjectSheet) · core/ui AppCopy.kt.</p>'
              + JS},
]
