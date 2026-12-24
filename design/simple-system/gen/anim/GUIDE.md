# 애니메이션 시안 만드는 법 (16 애니메이션)

화면 하나 = HTML(기존 부품으로 그림) + `init`(움직임) + `demo`(시연 손가락이 따라 할 순서). 견본은 `script.py`의 `Block`. 부품은 `kit.js`(움직임) · `kit.py`(틀)이고, 이 둘은 **고치지 않는다**. 부족한 것이 있으면 자기 모듈 안에서 해결하고 보고에 적는다.

## 모듈의 모양
```python
"""무엇을 다루는지 한 줄."""
from anim.kit import *          # lib · screens(s) · motion(mo) · sep · board · scroll · handle · HUE
def x_html(): return s.main(...)       # 부품: s.cbar s.say s.note s.scene s.composer item() h2() primary() second() quiet() icon() I() face() row() col() sub() para() ...
X = r"""..."""                  # init(K, root)의 몸
X_DEMO = r"""..."""             # async demo(K, D, root)의 몸
BOARDS = [("줄 제목", [board("Id", "화면 제목", x_html, X, X_DEMO, css="", size="cover", note="첫 설명 한 줄"), ...]), ...]
```
`Id`는 전체에서 하나뿐이어야 한다. `size`는 `"cover"`(475×751) 또는 `"open"`(932×704, 사이드바가 있으면 `s.side(...)` + `s.omain(...)`).

## K (움직임)
- `K.$(q)` `K.$$(q)` 화면 안에서 찾기 · `K.box(el)` 화면 좌표의 네모 `{x,y,w,h,cx,cy,r,b}`(지금 보이는 자리)
- `K.to(el, {x,y,s,sx,sy,r,o}, cfg, vel)` 스프링. 도중에 다시 불러도 지금 자리와 속도에서 이어짐. 끝나면 풀리는 약속을 돌려줌 · `K.set` 바로 놓기 · `K.get` 지금 값 · `K.vel` 지금 속도
- cfg: `fast`(.9/1400 작은 것) `base`(.9/700 보통) `slow`(.9/300 큰 면) `shift`(1/900 이웃이 비켜 줌) `drop`(.8/420 던짐 · 착지) `soft`(1/180 천천히)
- `K.tween(ms, p => ..., K.ease.std|out|in|io|lin)` · `K.wait(ms)` · `K.after(ms, f)` · `K.every(dt => ...)`(멈추는 함수를 돌려줌). `setTimeout`이나 CSS 애니메이션으로 핵심 움직임을 만들지 않는다: 느리게 · 필름 촬영이 K의 시계로만 통한다. 색 · 투명도의 짧은 CSS 전환은 괜찮다
- `K.flip(els, () => DOM을 바꿈, cfg, Map(el → {x,y} 속도))` 자리가 바뀌는 것들을 앞 자리에서 이어지게
- `K.ghost(el)` 맨 위 층(`K.over`)에 뜬 사본 · `K.rub(v, 최소, 최대, 늘어짐)` 고무줄 · `K.toss(속도)` 던져서 더 갈 거리
- `K.drag(상자, {from, hold, now, axis, skip, when, start, move, end, cancel, tap})` g = `{el, target, x, y, x0, y0, dx, dy, vx, vy, cancel()}`. `hold`: 손가락은 400ms 꾹, 마우스는 4px 움직이면 시작
- `K.sort(목록, {items, handle, scroller, skip, hue, onPick, onMove, onDrop, onCancel, ring})` (`ring: false`면 테두리 빛 없음, 객체면 pad · r을 바꿈) 세로 목록의 순서 바꾸기 전부 · `K.edge(스크롤 상자, y, dt)` 가장자리 자동 스크롤
- `K.ring(el, {p: 세기, x, y, c: ['vi','pk'], pad: [세로, 가로], r: 모서리, out: 튕기는 거리})` 내려앉은 것의 **테두리**를 따라 도는 빛. x · y(놓은 손가락)에 가까운 변에서 시작해 양쪽으로 돌고 한 번 바깥으로 튕기며 꺼짐. 색을 안 주면 `data-hue`에서 읽음 · `K.jolt(x, y, 이웃들, 세기)` 바로 옆 이웃만 살짝 밀렸다 돌아옴 · `K.power(g)` 놓은 속도 → 세기 · `K.land(el, 세기)` 착지할 때의 눌림
- `K.say(글)` 아래 설명 한 줄 · `K.buzz()` 진동 표시 · `K.on(el, 종류, 함수)` 듣기(처음으로에서 자동으로 풀림) · `K.calm` 동작 줄이기인지
- 색: `vi pk am sk gr`. 인물의 색은 `HUE["하늬"]`처럼 파이썬에서 `data-hue`로 심는다

## D (시연 손가락)
`await D.tap(a)` `D.hold(a)` `D.down(a)` `D.move(b, ms)` `D.by(dx, dy, ms)` `D.up()` `D.drag(a, b, ms, {hold, rest})` `D.go(a, ms)` `D.scroll(상자, dy, ms)` `D.wait(ms)` `D.say(글)`. a, b는 요소 · 고르는 글 · `[x, y]`(화면 좌표). 손가락은 진짜 포인터 이벤트를 쏘므로 사람이 만지는 길과 같다.

## 지키는 것
1. **직접 만져도 되고 시연도 된다.** 시연은 5–16초, 한 화면의 핵심 동작을 모두 보여 준다. 처음으로를 누르면 처음과 똑같아진다.
2. 도중에 다시 잡기 · 되돌리기 · 취소(Esc, 밖에 놓기)가 된다. 움직이는 동안에도 누를 수 있다.
3. 손가락을 1:1로 따른다. 놓으면 그 속도를 이어받는다. 던짐 · 착지에만 조금 넘친다. 나타남 · 사라짐은 넘치지 않는다.
4. **남의 자리는 건드리지 않는다.** 누른 것만 바뀐다. 사람이 끌어 옮길 때만 이웃이 비키고, 놓을 때의 흔들림은 반드시 제자리로 돌아온다. 글이 바뀌는 버튼의 폭은 고정.
5. **테두리 빛은 무엇이 「내려앉는」 순간에만 한 번.** 「이 자리에 떨어졌음」을 알리는 표시다. 끌어다 놓은 블록 · 카드, 새로 이어진 카드의 테두리에만 쓰고, 둥글게 퍼지는 물결 · 넓은 색 면은 쓰지 않는다. 누를 때마다 쓰지 않는다. 테두리의 모양 · 모서리는 그 요소의 실제 모양에 맞춘다(`pad` · `r`).
6. 바꾸는 속성은 transform과 opacity. 폭 · 높이는 정말 필요할 때만 `K.tween`으로.
7. 동작 줄이기에서는 이동 없이 결과와 색만 바뀐다(K가 대부분 처리). 결과가 똑같이 나와야 한다.
8. 들 때 그림자는 `.lifted`와 `.up` 클래스, 끌리는 것에는 `.grab`(손잡이) · `.hold`(꾹 누름) 클래스.
9. 화면 글은 한국어 명사형, 짧게. 용어: 프로젝트 · 원고 · 장 · 블록(대사 · 지침 · 장면) · 위키 · 페이지 · 관계도 · 사이드 보기 · 사이드바 · 메모 · 휴지통. 물음표 말투 · 감탄 금지.
10. 간격은 4의 배수와 2만. 버튼 여백은 부품의 것을 그대로. 누르는 자리 48. 글자 대비 4.5:1. 이모지 · 가짜 상태 막대 · 가짜 키보드 금지. 여백 검사에서 빼는 `data-free`는 글이 없는 그림에만.
11. 앱에 없는 기능을 만들지 않는다. 이미 시안에 있는 화면(`gen/screens.py` 등)의 동작만 움직인다.

## 참고 값 (조사: `research/drag-node-motion.md`)
길게 누르기 400ms, 움직임 여유 8 · 비켜남 약 200ms · 놓기 330–550ms · 다른 칸에 놓을 때는 2px 선 · 머물면 펼침 500ms · 여러 개는 겹친 묶음 + 개수 · 원본은 40% · 연결 흡착 24 · 안내선 흡착 화면 기준 8 · 밀기 56 · 뒤로 가기: 나가는 화면 100→90%, 들어오는 화면 110→100%, 35%에서 교대 · 화면 맞춤 250–400ms · 확대 0.5–2 · 떠 있는 면 200–300ms, 퇴장은 더 짧게.

## 걸리기 쉬운 것
- 자바스크립트를 한 줄에 이어 쓸 때 `//` 주석은 뒤의 괄호까지 삼킨다. `/* */`를 쓴다. 문법은 `try.py`가 먼저 본다.
- 요소는 언제나 지금 화면의 것을 다시 찾는다. 처음으로를 누르면 안쪽 HTML이 통째로 새것으로 바뀐다.
- 스크롤 상자는 `scroll(...)`로 만든다(`data-scroll`이 있어야 여백 검사가 아래로 이어지는 내용으로 본다).
- 처음에 숨겨 둘 것은 `visibility: hidden`과 `inert`로. 나타날 때 푼다.
- 필름에서 아래 설명 글이 흐리게 찍히는 것은 촬영의 탓이니 무시한다.
- 이동하는 요소가 다른 글이나 버튼 위를 지나갈 때 겹쳐 읽히지 않는지 필름을 60ms 간격으로 본다. 먼저 온 것이 자리에 닿은 뒤 나머지가 나타나게 한다.

## 확인
```
python3 design/simple-system/gen/anim/try.py <모듈> [Id ...] --out <임시 폴더> [--every 120] [--calm] [--dark] [--js 시험.js]
```
실행할 때마다 `<임시 폴더>` 안에 새 폴더를 만들고 그 자리를 끝에 알려 준다. 시연을 처음부터 끝까지 찍은 필름(`<Id>.png`), 콘솔 오류, 시연 앞뒤의 여백 어긋남이 나온다. 필름은 반드시 눈으로 본다. `--js`는 화면 안에서 돌릴 코드(`return 글`): `const K = __an; await K.test.run(500)`으로 시계를 넘기고, 직접 `PointerEvent`를 쏘아 도중 취소 · 다시 잡기 · 처음으로를 시험한다. `build.py`와 `project/`는 모으는 사람만 만진다. 예:
```js
const K = __an, z = async ms => { await K.test.run(ms); };
const F = (t, x, y) => { const r = K.stage.getBoundingClientRect(), e = document.elementFromPoint(r.left + x, r.top + y); (t === 'pointerdown' ? e : document).dispatchEvent(new PointerEvent(t, { bubbles: true, cancelable: true, composed: true, pointerId: 77, pointerType: 'touch', isPrimary: true, button: t === 'pointermove' ? -1 : 0, buttons: t === 'pointerup' ? 0 : 1, clientX: r.left + x, clientY: r.top + y })); };
const b = K.box(K.$$('.bk')[1]); F('pointerdown', b.cx, b.cy); await z(450); F('pointermove', b.cx, b.cy + 90); await z(60);
document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })); await z(800);
return K.$$('.bk').map(e => e.style.transform || '제자리').join(' ');
```
