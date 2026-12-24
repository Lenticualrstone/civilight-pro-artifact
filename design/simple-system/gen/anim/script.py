"""원고: 블록 끌어 옮기기 (견본). 다른 화면도 이 모양을 따른다."""
from anim.kit import *
MORE = [lambda: s.say("하늬", "그럼 누구 거지?"), lambda: s.note("등불이 한 번 깜빡인다."), lambda: s.say("무진", "이 배에 우리 말고 누가 또 있지?"), lambda: s.say("하늬", "등을 꺼 볼게요."), lambda: s.say("무진", "안 돼. 끄면 돌아올 길이 없어.")]
def bk(x):
    w = re.search(r'say w(\d)', x); c = {"1": "vi pk vi", "2": "sk gr sk"}[w[1]] if w else "vi am sk"
    return f'<div class="bk hold" data-hue="{c}" style="flex: none">{x}</div>'
def drag_html():
    return s.main(s.cbar("1장 · 첫 번째 등", s.saved() + icon("more", "더 보기")) + scroll("".join(bk(f()) for f in s.LINES + MORE), cls="list") + s.composer(24))
DRAG = r"""
const sc = K.$('.list');
K.sort(sc, { items: '.bk', scroller: sc, skip: 'a', hue: e => e.dataset.hue.split(' '),
 onPick: () => K.say('들어 올림 · 1.02배와 그림자, 진동 한 번'),
 onMove: () => K.say('가운데를 넘으면 이웃이 비켜 줌'),
 onDrop: (el, a, b) => K.say(a === b ? '제자리로 돌아감' : '떨어진 자리의 테두리가 한 바퀴 빛남', '새 자리에 놓임'),
 onCancel: () => K.say('취소 · 모두 원래 자리로') });
"""
DRAG_DEMO = r"""
const b = K.$$('.bk');
await D.wait(300); D.say('블록을 꾹 누름'); await D.hold(b[1]); await D.move(b[3], 800); await D.wait(250); D.mark('비켜 줌'); await D.by(0, 40, 300); await D.up(); await D.wait(900);
D.say('아래 끝에 대고 있으면 스스로 스크롤'); const c = K.$$('.bk')[2]; await D.hold(c); await D.move([240, 590], 700); await D.wait(1400); D.mark('스크롤'); await D.up(); await D.wait(900);
"""
BOARDS = [("원고", [board("Block", "블록 끌어 옮기기", drag_html, DRAG, DRAG_DEMO, note="대사를 꾹 눌러 끌기 · 마우스는 바로 끌기")])]
