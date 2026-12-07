"""2. 채팅형 시나리오 에디터 페이지: 구성 컴포넌트 + 세부 화면 3개."""
import json, sys
from lib import *

OUT = sys.argv[1]
AV = ("flex: none; width: {s}px; height: {s}px; border-radius: 50%; display: grid; place-items: center; "
      "background: var(--surf); box-shadow: inset 0 0 0 1.5px {ring}; color: var(--ink); font: 700 {f}px/1 " + SERIF)


def av(w, s=34, ring="var(--line2)"):
    return f'<span aria-hidden="true" style="{AV.format(s=s, ring=ring, f=round(s*0.4))}">{CH[w][1]}</span>'


# ---------- 정적 블록 조각 (시트·펼침·테이블탑) ----------
def b_scene(t, n, extra=""):
    return (f'<div style="display: flex; gap: 10px; align-items: baseline; padding: 10px 14px; background: var(--inv); color: var(--onInv); border-radius: 4px{extra}">'
            f'<span style="font: 600 11px/1.4 {SANS}; color: var(--onInv2)">S#{n}</span>'
            f'<span style="font: 600 15px/1.75 {SERIF}">{t}</span></div>')


def b_line(w, t, ring="var(--line2)", extra=""):
    return (f'<div style="display: flex; gap: 10px; padding: 2px 0{extra}">{av(w, 34, ring)}'
            f'<div style="min-width: 0"><div style="font-weight: 700; font-size: 13px; color: var(--ink)">{CH[w][0]}</div>'
            f'<div style="font-size: 14.5px; line-height: 1.6; color: var(--ink)">{t}</div></div></div>')


def b_note(t, extra=""):
    return (f'<div style="margin-left: 44px; padding: 9px 13px; border: 1px dashed var(--line2); border-radius: 14px; '
            f'color: var(--ink2); font-size: 13px; line-height: 1.55{extra}">{t}</div>')


def blocks_static(rows):
    out, n = [], 0
    for k, w, t in rows:
        if k == 'scene':
            n += 1
            out.append(b_scene(t, n))
        elif k == 'line':
            out.append(b_line(w, t))
        else:
            out.append(b_note(t))
    return "\n".join(out)


def composer_static(mode="line", w="haneui", text="", placeholder="하늬의 대사", sel_style=True):
    shape = {"line": "border-radius: 999px; border: 1.5px solid var(--line2)",
             "note": "border-radius: 14px; border: 1.5px dashed var(--line2)",
             "scene": "border-radius: 2px; border: 1.5px solid var(--ink)"}[mode]
    chips = "".join(
        f'<button type="button" aria-pressed="{"true" if m == mode else "false"}" style="border: 0; border-radius: 999px; padding: 7px 11px; font-size: 13px; '
        f'{"font-weight: 600; background: var(--pc); color: var(--onPc)" if m == mode else "background: transparent; color: var(--ink2)"}">{l}</button>'
        for m, l in (("line", "대사"), ("note", "지침"), ("scene", "장면")))
    body = (f'<span style="flex: 1; min-width: 0; font-size: 14px; color: {"var(--ink)" if text else "var(--ink2)"}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{text or placeholder}</span>')
    return f"""<div style="display: flex; flex-direction: column; gap: 6px">
  <div role="group" aria-label="입력 모드" style="display: flex; gap: 2px">{chips}</div>
  <div style="display: flex; align-items: center; gap: 8px; background: var(--surf); padding: 5px; {shape}">
    <button type="button" aria-label="화자 바꾸기: {CH[w][0]}" style="{AV.format(s=40, ring='var(--p)', f=15)}; border: 0">{CH[w][1]}</button>
    {body}
    <button type="button" aria-label="보내기" style="width: 40px; height: 40px; border-radius: 50%; border: 0; display: grid; place-items: center; background: var(--p); color: var(--onP)">{ic('send', 18, 2.4)}</button>
  </div>
</div>"""


def topbar(title, sub="", back=True, acts=""):
    b = (f'<button type="button" aria-label="뒤로" style="width: 44px; height: 44px; border: 0; background: transparent; color: var(--ink); display: grid; place-items: center">{ic("back")}</button>' if back else "")
    s = f'<div style="font-size: 12px; color: var(--ink2); font-weight: 400">{sub}</div>' if sub else ""
    return (f'<header style="display: flex; align-items: center; gap: 4px; padding: 6px 8px; min-height: 56px; box-sizing: border-box; border-bottom: 1px solid var(--line); background: var(--bg)">'
            f'{b}<div style="flex: 1; min-width: 0; padding-left: {0 if back else 10}px"><h1 style="margin: 0; font: 700 17px/1.3 {SERIF}; color: var(--ink)">{title}</h1>{s}</div>{acts}</header>')


def iconbtn(name, label):
    return f'<button type="button" aria-label="{label}" style="width: 44px; height: 44px; border: 0; background: transparent; color: var(--ink2); display: grid; place-items: center">{ic(name)}</button>'


def cell(title, roles, inner, span=1):
    return f"""<section style="grid-column: span {span}; background: var(--bg); border: 1px solid var(--line); border-radius: 16px; padding: 16px; display: flex; flex-direction: column; gap: 12px">
  <div><h3 style="margin: 0; font: 700 14px/1.3 {SANS}; color: var(--ink)">{title}</h3><div style="font-size: 11.5px; color: var(--ink2); margin-top: 3px">{roles}</div></div>
  {inner}
</section>"""


# ================= 1) 구성 컴포넌트 시트 =================
def sheet():
    W, H = 1280, 1060
    picker = "".join(
        f'<div style="display: flex; align-items: center; gap: 10px; padding: 8px 10px; border-radius: 12px; {"background: var(--sc)" if k == "haneui" else ""}">{av(k, 32, "var(--p)" if k == "haneui" else "var(--line2)")}'
        f'<span style="flex: 1; font-size: 14px; color: var(--ink)">{v[0]}<span style="display: block; font-size: 11.5px; color: var(--ink2)">{v[2]}</span></span>'
        f'{"<span style=\"color: var(--p)\">" + ic("check", 18) + "</span>" if k == "haneui" else ""}</div>'
        for k, v in CH.items())
    cells = [
        cell("대사 블록", "프로필 원(outline·primary 링) + 이름 + 텍스트, 배경 없음 · onSurface",
             b_line('haneui', '선장님, 방금… 누가 제 이름을 불렀어요.') +
             '<div style="font-size: 11px; color: var(--ink2)">밀기 중 (56dp 넘으면 수정)</div>' +
             '<div style="position: relative; border-radius: 12px; background: var(--sc); overflow: hidden">'
             f'<div style="position: absolute; left: 12px; top: 50%; transform: translateY(-50%); color: var(--p); display: flex; gap: 6px; align-items: center; font-size: 12px; font-weight: 600">{ic("edit", 16)}수정</div>'
             f'<div style="transform: translateX(72px); background: var(--bg); padding: 6px 8px">{b_line("mujin", "안개해에선 대답하지 마라.")}</div></div>'),
        cell("지침 블록", "점선 둥근 상자 14dp, 들여쓰기 44dp · outline · onSurfaceVariant",
             b_note('무진은 하늬 쪽을 보지 않는다. 유리등의 심지만 천천히 돌린다.') +
             '<div style="font-size: 11px; color: var(--ink2)">수정 중 (입력란으로 옮겨진 블록)</div>' +
             b_note('잠깐의 정적. 유리등이 한 번 깜박인다.', "; border-color: var(--p); border-style: solid; background: var(--pc); color: var(--onPc)")),
        cell("장면 블록 · 반대 색 띠", "inverseSurface 띠, S#번호 · 명조 · 반대 색 면은 장면·독바 두 곳만",
             b_scene('밤. 등대선 「여름별」의 갑판. 안개가 난간 높이까지 차올라 있다.', 1) +
             '<div style="font-size: 11px; color: var(--ink2)">띠 위 강조는 inversePrimary, 금색 표식은 띠 위에 두지 않음</div>'),
        cell("입력란 · 모드 3가지", "모드에 따라 테두리 모양이 바뀜 (0.2초) · 대사 = 알약 / 지침 = 점선 둥근 / 장면 = 각진",
             composer_static("line") + composer_static("note", placeholder="지침 (행동·연기 지시)") +
             composer_static("scene", placeholder="장면 (때·곳)"), span=2),
        cell("화자 선택 팝오버", "첨부 자리의 캐릭터 아이콘 → 팝오버 (0.16초 떠오름) · surface · 선택 = surfaceContainer",
             f'<div style="background: var(--surf); border: 1px solid var(--line); border-radius: 18px; padding: 8px; box-shadow: 0 8px 24px rgba(0,0,0,.10)">'
             f'<div style="font-size: 12px; color: var(--ink2); padding: 4px 10px 6px">누가 말하나요?</div>{picker}'
             f'<div style="display: flex; align-items: center; gap: 10px; padding: 8px 10px; color: var(--ink2); font-size: 14px"><span style="{AV.format(s=32, ring="var(--line2)", f=13)}">{ic("plus", 16)}</span>인물 추가</div></div>'),
        cell("수정 중 바 · 저장 알림", "primaryContainer 바 + 취소/저장 · 저장 알림은 inverseSurface (작고 일시적)",
             f'<div style="display: flex; align-items: center; gap: 8px; padding: 8px 8px 8px 14px; border-radius: 12px; background: var(--pc); color: var(--onPc); font-size: 13px">'
             f'{ic("edit", 16)}<span style="flex: 1">수정 중 · 무진의 대사</span>'
             f'<button type="button" style="border: 0; background: transparent; color: var(--onPc); font-weight: 600; padding: 8px 10px; min-height: 36px">취소</button></div>'
             f'<div style="align-self: center; display: inline-flex; gap: 8px; align-items: center; padding: 10px 16px; border-radius: 999px; background: var(--inv); color: var(--onInv); font-size: 13px">'
             f'<span style="color: var(--invP)">{ic("check", 16, 2.4)}</span>저장됨</div>'),
        cell("순간 효과 2가지 (0.9초)", "glow: 앞은 선명, 꼬리는 부드럽게 · 상시 글로우 없음 · 동작 줄이기 설정이면 끔",
             f"""<div style="display: flex; gap: 14px; align-items: center">
  <button type="button" onClick="{{{{ playRing }}}}" aria-label="화자 전환 링 재생" style="{AV.format(s=44, ring='var(--p)', f=17)}; border: 0; animation: {{{{ ringAnim }}}}">하</button>
  <div style="font-size: 12.5px; color: var(--ink2); line-height: 1.5">① 화자 전환: 프로필 링이 한 번 퍼진다<br><button type="button" onClick="{{{{ playRing }}}}" style="border: 0; background: transparent; color: var(--p); font-weight: 600; padding: 6px 0">재생</button></div>
</div>
<div style="position: relative; overflow: hidden; border-radius: 10px; padding: 6px 8px; background: var(--bg)">
  {b_line('haneui', '이건… 제 발자국이 아니에요.')}
  <sc-if value="{{{{ sweepOn }}}}" hint-placeholder-val="{{{{ false }}}}"><div aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none; background: linear-gradient(90deg, transparent 0%, var(--g2) 60%, var(--g1) 72%, transparent 74%); opacity: .35; animation: cvSweep .9s cubic-bezier(.2,.8,.2,1) forwards"></div></sc-if>
</div>
<div style="font-size: 12.5px; color: var(--ink2)">② 저장: 블록 위로 빛이 한 번 지나간다 <button type="button" onClick="{{{{ playSweep }}}}" style="border: 0; background: transparent; color: var(--p); font-weight: 600; padding: 6px 0">재생</button></div>"""),
    ]
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; box-sizing: border-box; background: var(--surf); color: var(--ink); font-family: {SANS}; display: flex; flex-direction: column">
{toolstrip("구성 컴포넌트 · 순간 효과의 ‘재생’을 눌러 보기")}
<div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 18px">
  <div><h1 style="margin: 0; font: 700 26px/1.25 {SERIF}">채팅형 시나리오 에디터 · 구성 컴포넌트</h1>
  <p style="margin: 6px 0 0; font-size: 13.5px; color: var(--ink2)">모든 블록은 같은 쪽 정렬. 종류는 색이 아니라 모양으로 구분한다 (대사 = 원형 프로필, 지침 = 점선 상자, 장면 = 반대 색 띠).</p></div>
  <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">
{chr(10).join(cells)}
  </div>
</div>
</div>"""
    logic = """    const s = this.state;
    return { ...base,
      ringAnim: s.ring ? (s.ring % 2 ? 'cvRingA' : 'cvRingB') + ' .9s ease-out' : 'none',
      playRing: () => this.setState({ ring: (s.ring || 0) + 1 }),
      sweepOn: !!s.sweep,
      playSweep: () => { this.setState({ sweep: false }); setTimeout(() => this.setState({ sweep: true }), 30); setTimeout(() => this.setState({ sweep: false }), 1000); }
    };"""
    write(OUT, "editor/Components.dc.html", page("에디터 · 구성 컴포넌트", W, H + 48, body, logic, state_init="{ ring: 0, sweep: false }"))
    return W, H + 48


# ================= 2) 커버 화면 · 동작하는 에디터 =================
def cover():
    W, H = 380, 820
    init = {"blocks": [{"id": i + 1, "k": k, "w": w, "t": t} for i, (k, w, t) in enumerate(BLOCKS)],
            "mode": "line", "speaker": "haneui", "picker": False, "editing": None, "draft": "", "glow": None,
            "toast": False, "ring": 0, "dragId": None, "dragX": 0, "nextId": 100}
    block_tpl = f"""<sc-for list="{{{{ items }}}}" as="b" hint-placeholder-count="6">
  <div style="position: relative; border-radius: 12px; overflow: hidden">
    <div aria-hidden="true" style="position: absolute; inset: 0; display: flex; align-items: center; padding-left: 14px; gap: 6px; color: var(--p); font-size: 12px; font-weight: 600; background: var(--sc); opacity: {{{{ b.hintOpacity }}}}">{ic('edit', 16)}수정</div>
    <article tabIndex="0" aria-label="{{{{ b.aria }}}}" onPointerDown="{{{{ b.down }}}}" onPointerMove="{{{{ b.drag }}}}" onPointerUp="{{{{ b.up }}}}" onPointerCancel="{{{{ b.up }}}}" onKeyDown="{{{{ b.key }}}}" style="position: relative; touch-action: pan-y; user-select: none; background: var(--bg); padding: 4px 2px; {{{{ b.moveStyle }}}}">
      <sc-if value="{{{{ b.isScene }}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="display: flex; gap: 10px; align-items: baseline; padding: 10px 14px; background: var(--inv); color: var(--onInv); border-radius: 4px; {{{{ b.editStyle }}}}">
          <span style="font: 600 11px/1.4 {SANS}; color: var(--onInv2)">{{{{ b.sno }}}}</span><span style="font: 600 15px/1.75 {SERIF}">{{{{ b.t }}}}</span></div>
      </sc-if>
      <sc-if value="{{{{ b.isLine }}}}" hint-placeholder-val="{{{{ true }}}}">
        <div style="display: flex; gap: 10px; border-radius: 12px; {{{{ b.editStyle }}}}">
          <span aria-hidden="true" style="{AV.format(s=34, ring='var(--line2)', f=14)}">{{{{ b.mono }}}}</span>
          <div style="min-width: 0"><div style="font-weight: 700; font-size: 13px">{{{{ b.name }}}}</div><div style="font-size: 14.5px; line-height: 1.6">{{{{ b.t }}}}</div></div>
        </div>
      </sc-if>
      <sc-if value="{{{{ b.isNote }}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="margin-left: 44px; padding: 9px 13px; border: 1px dashed var(--line2); border-radius: 14px; color: var(--ink2); font-size: 13px; line-height: 1.55; {{{{ b.editStyle }}}}">{{{{ b.t }}}}</div>
      </sc-if>
      <sc-if value="{{{{ b.glowOn }}}}" hint-placeholder-val="{{{{ false }}}}"><div aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none; background: linear-gradient(90deg, transparent 0%, var(--g2) 60%, var(--g1) 72%, transparent 74%); opacity: .35; animation: cvSweep .9s cubic-bezier(.2,.8,.2,1) forwards"></div></sc-if>
    </article>
  </div>
</sc-for>"""
    chips = "".join(f"""<button type="button" aria-pressed="{{{{ {m}Pressed }}}}" onClick="{{{{ set_{m} }}}}" style="border: 0; border-radius: 999px; padding: 7px 12px; font-size: 13px; min-height: 34px; transition: background .2s, color .2s; {{{{ {m}Chip }}}}">{l}</button>"""
                    for m, l in (("line", "대사"), ("note", "지침"), ("scene", "장면")))
    picker_rows = "".join(f"""<button type="button" onClick="{{{{ pick_{k} }}}}" style="width: 100%; border: 0; display: flex; align-items: center; gap: 10px; padding: 8px 10px; border-radius: 12px; text-align: left; {{{{ pickRow_{k} }}}}">
      <span aria-hidden="true" style="{AV.format(s=32, ring='var(--line2)', f=13)}">{v[1]}</span>
      <span style="flex: 1; font-size: 14px; color: var(--ink)">{v[0]}<span style="display: block; font-size: 11.5px; color: var(--ink2)">{v[2]}</span></span></button>"""
                          for k, v in CH.items())
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("블록을 오른쪽으로 밀거나 길게 눌러 수정 · 모드·화자 바꾸기 · 보내기")}
<div style="height: {H}px; display: flex; flex-direction: column; position: relative; overflow: hidden">
  {topbar("2장 · 잔향", "유리등 항로", True, iconbtn("map", "관계 지도") + iconbtn("wiki", "위키"))}
  <main ref="{{{{ scrollRef }}}}" style="flex: 1; overflow-y: auto; padding: 14px 14px 10px; display: flex; flex-direction: column; gap: 10px">
    {block_tpl}
    <p style="margin: 6px 0 0; text-align: center; font-size: 11.5px; color: var(--ink2)">블록을 옆으로 밀거나 길게 누르면 입력란으로 옮겨 고칩니다</p>
  </main>
  <div style="padding: 8px 12px 14px; border-top: 1px solid var(--line); background: var(--bg); display: flex; flex-direction: column; gap: 8px; position: relative">
    <sc-if value="{{{{ editingOn }}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="display: flex; align-items: center; gap: 8px; padding: 4px 4px 4px 12px; border-radius: 12px; background: var(--pc); color: var(--onPc); font-size: 13px; animation: cvUp .2s ease-out">
        {ic('edit', 16)}<span style="flex: 1">{{{{ editLabel }}}}</span>
        <button type="button" onClick="{{{{ cancel }}}}" style="border: 0; background: transparent; color: var(--onPc); font-weight: 600; padding: 8px 10px; min-height: 40px">취소</button>
      </div>
    </sc-if>
    <div role="group" aria-label="입력 모드" style="display: flex; gap: 2px">{chips}</div>
    <div style="display: flex; align-items: center; gap: 8px; background: var(--surf); padding: 5px; transition: border-radius .2s ease; {{{{ compShape }}}}">
      <button type="button" aria-label="{{{{ speakerLabel }}}}" aria-expanded="{{{{ pickerExpanded }}}}" onClick="{{{{ togglePicker }}}}" style="{AV.format(s=40, ring='var(--p)', f=15)}; border: 0; animation: {{{{ ringAnim }}}}; {{{{ speakerDim }}}}">{{{{ speakerMono }}}}</button>
      <textarea aria-label="{{{{ placeholder }}}}" rows="1" placeholder="{{{{ placeholder }}}}" value="{{{{ draft }}}}" onChange="{{{{ onDraft }}}}" onKeyDown="{{{{ onKey }}}}" style="flex: 1; min-width: 0; border: 0; outline: 0; resize: none; background: transparent; font-size: 14px; line-height: 1.5; padding: 9px 2px; max-height: 96px"></textarea>
      <button type="button" aria-label="{{{{ sendLabel }}}}" onClick="{{{{ send }}}}" style="width: 40px; height: 40px; flex: none; border-radius: 50%; border: 0; display: grid; place-items: center; background: var(--p); color: var(--onP)">
        <sc-if value="{{{{ editingOn }}}}" hint-placeholder-val="{{{{ false }}}}">{ic('check', 18, 2.4)}</sc-if>
        <sc-if value="{{{{ notEditing }}}}" hint-placeholder-val="{{{{ true }}}}">{ic('send', 18, 2.4)}</sc-if>
      </button>
    </div>
    <sc-if value="{{{{ pickerOpen }}}}" hint-placeholder-val="{{{{ false }}}}">
      <div role="dialog" aria-label="화자 선택" style="position: absolute; left: 12px; bottom: 76px; width: 230px; background: var(--surf); border: 1px solid var(--line); border-radius: 18px; padding: 8px; box-shadow: 0 10px 28px rgba(0,0,0,.16); transform-origin: 20px 100%; animation: cvPop .16s ease-out">
        <div style="font-size: 12px; color: var(--ink2); padding: 4px 10px 6px">누가 말하나요?</div>
        {picker_rows}
      </div>
    </sc-if>
  </div>
  <sc-if value="{{{{ toastOn }}}}" hint-placeholder-val="{{{{ false }}}}">
    <div role="status" style="position: absolute; left: 50%; top: 66px; transform: translateX(-50%); display: inline-flex; gap: 8px; align-items: center; padding: 10px 16px; border-radius: 999px; background: var(--inv); color: var(--onInv); font-size: 13px; animation: cvFade .2s ease-out"><span style="color: var(--invP)">{ic('check', 16, 2.4)}</span>저장됨</div>
  </sc-if>
</div>
</div>"""
    methods = """  componentDidUpdate() {
    if (this.toBottom && this.sc) { this.sc.scrollTop = this.sc.scrollHeight; this.toBottom = false; }
  }
  startEdit(id) {
    const b = this.state.blocks.find(x => x.id === id); if (!b) return;
    clearTimeout(this.lp);
    this.setState({ editing: id, draft: b.t, mode: b.k, speaker: b.w || this.state.speaker, picker: false, dragId: null, dragX: 0 });
  }
  flash(id) {
    this.setState({ glow: id });
    clearTimeout(this.gt); this.gt = setTimeout(() => this.setState({ glow: null }), 950);
  }
  doSend() {
    const s = this.state; const t = (s.draft || '').trim(); if (!t) return;
    if (s.editing) {
      const blocks = s.blocks.map(b => b.id === s.editing ? { ...b, t, k: s.mode, w: s.mode === 'line' ? s.speaker : null } : b);
      const id = s.editing;
      this.setState({ blocks, editing: null, draft: '', toast: true }); this.flash(id);
      clearTimeout(this.tt); this.tt = setTimeout(() => this.setState({ toast: false }), 1400);
    } else {
      const id = s.nextId;
      this.toBottom = true;
      this.setState({ blocks: [...s.blocks, { id, k: s.mode, w: s.mode === 'line' ? s.speaker : null, t }], draft: '', nextId: id + 1 });
      this.flash(id);
    }
  }"""
    logic = """    const s = this.state;
    const CH = """ + json.dumps({k: list(v) for k, v in CH.items()}, ensure_ascii=False) + """;
    let sno = 0;
    const items = s.blocks.map(b => {
      if (b.k === 'scene') sno++;
      const dragging = s.dragId === b.id; const dx = dragging ? s.dragX : 0;
      const kind = b.k === 'scene' ? '장면' : b.k === 'note' ? '지침' : (CH[b.w] ? CH[b.w][0] + '의 대사' : '대사');
      return { ...b, isScene: b.k === 'scene', isLine: b.k === 'line', isNote: b.k === 'note', sno: 'S#' + sno,
        name: b.w ? CH[b.w][0] : '', mono: b.w ? CH[b.w][1] : '', aria: kind + ': ' + b.t + ' (Enter로 수정)',
        hintOpacity: String(Math.min(1, dx / 56)),
        moveStyle: 'transform: translateX(' + dx + 'px);' + (dragging ? '' : ' transition: transform .22s ease-out;'),
        editStyle: s.editing === b.id ? 'outline: 2px solid var(--p); outline-offset: 3px;' : '',
        glowOn: s.glow === b.id,
        down: (e) => { this.px = e.clientX; this.moved = false; try { e.currentTarget.setPointerCapture(e.pointerId); } catch (_) {}
          clearTimeout(this.lp); this.lp = setTimeout(() => { if (!this.moved) this.startEdit(b.id); }, 480);
          this.setState({ dragId: b.id, dragX: 0 }); },
        drag: (e) => { if (this.state.dragId !== b.id) return; const d = Math.max(0, e.clientX - this.px);
          if (Math.abs(e.clientX - this.px) > 8) { this.moved = true; clearTimeout(this.lp); }
          this.setState({ dragX: Math.min(d, 96) }); },
        up: () => { clearTimeout(this.lp); const go = this.state.dragId === b.id && this.state.dragX >= 56;
          this.setState({ dragId: null, dragX: 0 }); if (go) this.startEdit(b.id); },
        key: (e) => { if (e.key === 'Enter' || e.key === 'F2') { e.preventDefault(); this.startEdit(b.id); } }
      };
    });
    const sp = CH[s.speaker];
    const chip = (m) => s.mode === m ? 'font-weight: 600; background: var(--pc); color: var(--onPc);' : 'background: transparent; color: var(--ink2);';
    const shape = { line: 'border-radius: 999px; border: 1.5px solid var(--line2);', note: 'border-radius: 14px; border: 1.5px dashed var(--line2);', scene: 'border-radius: 2px; border: 1.5px solid var(--ink);' }[s.mode];
    const ph = { line: sp[0] + '의 대사', note: '지침 (행동·연기 지시)', scene: '장면 (때·곳)' }[s.mode];
    const eb = s.editing ? s.blocks.find(b => b.id === s.editing) : null;
    const pick = (k) => () => this.setState({ speaker: k, picker: false, mode: 'line', ring: s.ring + 1 });
    const out = { ...base, items, draft: s.draft, placeholder: ph,
      scrollRef: (el) => { this.sc = el; },
      onDraft: (e) => this.setState({ draft: e.target.value }),
      onKey: (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); this.doSend(); } if (e.key === 'Escape' && s.editing) this.setState({ editing: null, draft: '' }); },
      send: () => this.doSend(),
      cancel: () => this.setState({ editing: null, draft: '' }),
      editingOn: !!s.editing, notEditing: !s.editing,
      editLabel: eb ? '수정 중 · ' + (eb.k === 'line' ? CH[eb.w][0] + '의 대사' : eb.k === 'note' ? '지침' : '장면') : '',
      sendLabel: s.editing ? '저장' : '보내기',
      compShape: shape,
      linePressed: String(s.mode === 'line'), notePressed: String(s.mode === 'note'), scenePressed: String(s.mode === 'scene'),
      lineChip: chip('line'), noteChip: chip('note'), sceneChip: chip('scene'),
      set_line: () => this.setState({ mode: 'line' }), set_note: () => this.setState({ mode: 'note' }), set_scene: () => this.setState({ mode: 'scene' }),
      speakerMono: sp[1], speakerLabel: '화자 바꾸기: ' + sp[0],
      speakerDim: s.mode === 'line' ? '' : 'opacity: .45;',
      ringAnim: s.ring ? (s.ring % 2 ? 'cvRingA' : 'cvRingB') + ' .9s ease-out' : 'none',
      pickerOpen: s.picker, pickerExpanded: String(!!s.picker),
      togglePicker: () => this.setState({ picker: !s.picker }),
      toastOn: s.toast };
    for (const k of Object.keys(CH)) { out['pick_' + k] = pick(k); out['pickRow_' + k] = s.speaker === k ? 'background: var(--sc);' : 'background: transparent;'; }
    return out;"""
    write(OUT, "editor/Cover.dc.html", page("에디터 · 커버 화면", W, H + 48, body, logic, state_init=json.dumps(init, ensure_ascii=False), methods=methods))
    return W, H + 48


# ================= 3) 펼친 화면 · Expanded =================
def expanded():
    W, H = 880, 800
    scenes = [("1장", "출항 전야", "블록 36"), ("2장", "잔향", "블록 42 · 지금 쓰는 중"), ("3장", "첫 번째 등", "초안 · 블록 9")]
    srows = "".join(
        f'<button type="button" {"aria-current=\"true\" " if i == 1 else ""}style="width: 100%; border: 0; text-align: left; padding: 10px 12px; border-radius: 12px; {"background: var(--sc)" if i == 1 else "background: transparent"}">'
        f'<div style="font-size: 14px; font-weight: {600 if i == 1 else 500}; color: var(--ink)">{n} · {t}</div><div style="font-size: 12px; color: var(--ink2)">{m}</div></button>'
        for i, (n, t, m) in enumerate(scenes))
    people = "".join(f'<div style="display: flex; align-items: center; gap: 10px; padding: 6px 12px">{av(k, 30)}<div><div style="font-size: 13.5px">{v[0]}</div><div style="font-size: 11.5px; color: var(--ink2)">{v[2]}</div></div></div>' for k, v in CH.items())
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("펼친 화면 (Expanded 880×800) · 장 목록 + 등장인물 패널, 원고 폭 680")}
<div style="height: {H}px; display: flex; min-height: 0">
  <nav aria-label="원고 목록" style="width: 250px; flex: none; border-right: 1px solid var(--line); display: flex; flex-direction: column">
    {topbar("원고", "", False, iconbtn("plus", "장 추가"))}
    <div style="padding: 10px; display: flex; flex-direction: column; gap: 2px; overflow: auto">{srows}
      <h2 style="margin: 16px 12px 6px; font-size: 12px; font-weight: 600; color: var(--ink2)">등장인물</h2>{people}</div>
  </nav>
  <div style="flex: 1; min-width: 0; display: flex; flex-direction: column">
    {topbar("2장 · 잔향", "유리등 항로", False, iconbtn("map", "관계 지도") + iconbtn("wiki", "위키") + iconbtn("more", "더보기"))}
    <main style="flex: 1; overflow: auto; padding: 18px 20px"><div style="max-width: 560px; margin: 0 auto; display: flex; flex-direction: column; gap: 10px">
{blocks_static(BLOCKS[:9])}
    </div></main>
    <div style="padding: 10px 20px 16px; border-top: 1px solid var(--line)"><div style="max-width: 584px; margin: 0 auto">{composer_static("line", "mujin", placeholder="무진의 대사")}</div></div>
  </div>
</div>
</div>"""
    write(OUT, "editor/Expanded.dc.html", page("에디터 · 펼친 화면", W, H + 48, body, "    return { ...base };"))
    return W, H + 48


# ================= 4) 반 접힘 · 테이블탑 =================
def tabletop():
    W, H = 880, 800
    spk = "".join(f"""<button type="button" aria-pressed="{{{{ on_{k} }}}}" onClick="{{{{ pick_{k} }}}}" style="border: 0; background: transparent; display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 6px 10px; min-width: 72px; color: var(--ink)">
      <span aria-hidden="true" style="{AV.format(s=52, ring='var(--line2)', f=20)}; {{{{ ring_{k} }}}}">{v[1]}</span><span style="font-size: 13px; {{{{ name_{k} }}}}">{v[0]}</span></button>"""
                  for k, v in CH.items())
    body = f"""<div style="{{{{ vars }}}}; width: {W}px; height: {H + 48}px; display: flex; flex-direction: column; font-family: {SANS}; color: var(--ink); background: var(--bg)">
{toolstrip("반 접힘 · 테이블탑 (가로 힌지) · 아래쪽 화자를 눌러 바꾸기")}
<div style="height: {H}px; display: flex; flex-direction: column">
  <div style="height: 396px; display: flex; flex-direction: column; min-height: 0">
    {topbar("2장 · 잔향", "유리등 항로 · 위쪽 = 원고", True, iconbtn("more", "더보기"))}
    <main style="flex: 1; overflow: hidden; padding: 12px 24px; display: flex; flex-direction: column; justify-content: flex-end; gap: 10px"><div style="max-width: 620px; width: 100%; margin: 0 auto; display: flex; flex-direction: column; gap: 10px">
{blocks_static(BLOCKS[5:10])}
    </div></main>
  </div>
  <div role="separator" aria-label="힌지" style="height: 8px; background: var(--sc); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line)"></div>
  <div style="flex: 1; padding: 14px 24px 18px; display: flex; flex-direction: column; gap: 12px">
    <div style="font-size: 12px; color: var(--ink2)">아래쪽 = 입력 · 화자 줄은 항상 펼쳐져 있다</div>
    <div role="group" aria-label="화자" style="display: flex; gap: 6px">{spk}
      <button type="button" style="border: 0; background: transparent; display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 6px 10px; min-width: 72px; color: var(--ink2)"><span aria-hidden="true" style="{AV.format(s=52, ring='var(--line2)', f=20)}; border: 0">{ic('plus', 20)}</span><span style="font-size: 13px">인물 추가</span></button>
    </div>
    <div style="max-width: 620px; width: 100%">{composer_static("line", "haneui", placeholder="대사를 입력")}</div>
  </div>
</div>
</div>"""
    logic = """    const s = this.state; const out = { ...base };
    for (const k of """ + json.dumps(list(CH)) + """) {
      const on = s.speaker === k;
      out['on_' + k] = String(on);
      out['pick_' + k] = () => this.setState({ speaker: k, ring: (s.ring || 0) + 1 });
      out['ring_' + k] = on ? 'box-shadow: inset 0 0 0 2px var(--p); animation: ' + ((s.ring || 0) % 2 ? 'cvRingA' : 'cvRingB') + ' .9s ease-out;' : '';
      out['name_' + k] = on ? 'font-weight: 700; color: var(--p);' : 'color: var(--ink);';
    }
    return out;"""
    write(OUT, "editor/Tabletop.dc.html", page("에디터 · 테이블탑", W, H + 48, body, logic, state_init="{ speaker: 'haneui', ring: 0 }"))
    return W, H + 48


if __name__ == "__main__":
    print(json.dumps({"Components": sheet(), "Cover": cover(), "Expanded": expanded(), "Tabletop": tabletop()}))
