# 브리프 · Civilight Pro 기능별 시안 캔버스 — 페이지 하나 만들기

모든 답변·화면 문구·주석은 **한국어**. 코드 식별자는 그대로.

## 무엇을 만드나
안드로이드 폴더블용 세계관·시나리오 앱 "Civilight Pro"의 **기능별 디자인 시안**. 디자인 캔버스(Design 타입 아티팩트)의 한 **페이지 = 기능 하나**.
페이지마다: ① **구성 컴포넌트 시트** 1장(1280 폭) — 그 기능을 이루는 컴포넌트와 상태, 쓰는 토큰 역할 ② 그 아래 **세부 화면** 3장 안팎(커버 380×820 / 펼침 880×800 / 필요하면 미디엄 720×820·테이블탑 880×800) — 모션·애니메이션 포함, 실제로 눌러 볼 수 있게.

**네가 맡은 페이지는 프롬프트에 적혀 있다.** 그 페이지의 파일만 만든다.

## 반드시 먼저 읽을 것 (이 폴더 = `design/features/`)
1. `gen/lib.py` — 공통 조각. **고치지 말 것.** `page()`, `toolstrip()`, `ic()`, `CH`, `BLOCKS`, 팔레트, 공통 CSS(키프레임 `cvPop cvFade cvUp cvIn cvSweep cvRingA cvRingB`, 동작 줄이기 대응)가 있다.
2. `gen/editor.py` — **완성된 본보기 페이지**(에디터). 구조·문체·밀도·인터랙션 방식을 그대로 따른다. 결과물은 `project/editor/*.dc.html`.
3. 저장소 문서(읽기 전용): `docs/00-scope.md`(기능 범위), `docs/03-file-format.md`(파일 형식), `design/a-quiet-ink/index.html`과 `README.md`(확정 시안 A — 화면 구성·모양 언어·예시 세계관 데이터. **레이아웃은 여기서 옮겨 오고 색만 바꾼다**), `tokens/dist/*.theme.json`(테마 값).
   - 이전 앱 저장소 `civilight`는 절대 열지 않는다. 아티팩트 목록의 "Civilight" 디자인 시스템도 쓰지 않는다.

## 형식 규칙 (어기면 조용히 깨진다)
- 파일 하나 = 보드 하나 = 완결된 `.dc.html`. `gen/lib.py`의 `page()`로만 만든다 (head의 `<script src="./support.js"></script>` 줄, 폰트 링크, data-props, DCLogic 클래스를 넣어 준다).
- 템플릿 구멍 `{{ a.b }}`는 **점 경로 조회만**. 식(`a+b`, `!x`, 함수 호출) 금지 → `renderVals()`에서 계산해 이름으로 내보낸다. 반복은 `<sc-for list="{{ items }}" as="it" hint-placeholder-count="3">`, 분기는 `<sc-if value="{{ cond }}" hint-placeholder-val="{{ false }}">`. hint 속성 필수.
- 이벤트: `onClick="{{ fn }}"` 등 JSX 카멜 표기, 값 전체가 구멍. 항목별 핸들러는 renderVals에서 항목 객체에 붙인다(본보기 참고).
- 모든 요소를 닫는다(`<path ...></path>` — `ic()`가 처리). 속성은 모두 따옴표. `tabIndex`, `aria-*`는 그대로.
- UI는 전부 마크업. `innerHTML`·`appendChild`·전역 `window.X` 금지. `<iframe>` 금지. 전역 keydown 금지(요소의 onKeyDown은 됨). 네트워크는 Google Fonts뿐.
- 아이콘은 `ic()`의 인라인 선 SVG. 이모지 금지. 필요한 아이콘이 없으면 **네 생성기 파일 안에** 같은 방식으로 정의(lib.py 수정 금지).
- 접근성: 진짜 `<button>`·`<a href>`·`<textarea>`. div에 onClick 금지. 아이콘 버튼은 `aria-label`. 글자 대비 4.5:1. 터치 영역 44px 이상(작은 칩은 최소 32~36px).

## 색·모양 (라일락 레이븐 = 앱 기본 테마)
- **모든 색은 `var(--x)`** (루트 `style="{{ vars }}; ..."`). 변수: `--bg --surf --sc --sc2 --ink --ink2 --line --line2 --p --onP --pc --onPc --inv --onInv --onInv2 --invP --onInvP --mark --g1 --g2 --scrim --tool --toolInk`. 하드코딩 hex 금지(테마 미리보기 카드처럼 *다른 테마의 색을 보여 주는* 곳만 예외).
- 화면 대부분은 회색(Radix gray). **강조색은 작은 면·선에만**: `--p` 바이올렛 = 버튼·보내기·선택·켜진 상태·링크·각주 번호·화자 링, `--pc/--onPc` = 선택 표시 옅은 바탕, `--mark` 금색 = **북마크·별표·고정 표식만**. 제목·본문·내비게이션 면은 회색.
- **반대 색 띠는 두 곳만**: 시나리오 장면 블록, **독바**(커버 화면 하단 내비게이션). 둘 다 `--inv` 바탕 + `--onInv` 글자, 띠 위 선택·강조는 `--invP`(글자 `--onInvP`). 띠 위에 금색 표식 금지. 그 밖의 새 부분(팝오버, 시트, 툴바, 인포박스 머리, 사이드 패널·레일 등)은 **일반 면**.
- 글래스·반투명·금속·광택·상시 글로우·장식 그라디언트 금지. 그림자는 팝오버·시트에만 약하게.
- 글꼴: UI·본문·대사 = `SANS`(Noto Sans KR, 프리텐다드 대체), 제목·장면·인물 모노그램 = `SERIF`(Noto Serif KR).
- 모양 언어(시안 A): 대사 = 원형 프로필 / 지침 = 점선 둥근 14 / 장면 = 각진 띠. 노드: 원고 = 각진 사각 · 인물 = 사각 + 프로필 원 · 용어·설정 = 알약 · 분기점 = 마름모 · 각주 = 점선 원. 위키 카드 모노그램: 인물 = 세로 사각 · 용어 = 원 · 설정 = 각진 사각. 모서리 8/16/24/999.

## 라이트/다크
모든 보드 맨 위에 `toolstrip(힌트)` (기기 밖 48px 띠: 라이트/다크 전환 + **무엇을 눌러 볼지** 한 줄). 보드 높이 = 기기 높이 + 48. `page()`가 `dark` 트윅도 넣어 준다.

## 모션 (정의된 것만, 반복 애니메이션 금지)
- 순간 효과 0.9초 두 가지만: 화자 전환 링(`cvRingA/B` 번갈아), 저장 시 빛 한 번 지나감(`cvSweep`).
- 그 밖: 팝오버 떠오름 `cvPop .16s`, 시트·바 올라옴 `cvUp .2s`, 화면 전환 들어옴 `cvIn .22s`, 내용 교체 `cvFade .2s`, 너비·모서리·색은 `transition .2s`. 모두 **실제 컨트롤을 눌렀을 때만** 상태로 일어난다. 애니메이션 재시작이 필요하면 본보기처럼 이름을 번갈아 바꾸거나 sc-if로 다시 마운트.

## 예시 세계관
「유리등 항로」(하늬·무진·여울, 유리등·잔향·안개해·등불조합, 원고 1~3장) — `lib.py`의 `CH`, `BLOCKS`와 시안 A `index.html`의 `WIKI`, `PROJECTS`, `ARCH`, `NODES`, `EDGES`, `FILES` 데이터를 그대로 쓴다. 새 기능·버튼을 지어내지 않는다(범위 밖 금지: 내보내기, 동기화, AI 등).

## 산출물
- 생성기: `gen/<page>.py` (본보기처럼 `python3 gen/<page>.py project` 로 `project/<page>/*.dc.html` 생성. 실행 위치는 `feat/`, `sys.path`에 `gen` 추가 필요 시 처리).
- 파일 이름: `project/<page>/Components.dc.html` + 화면들 `Cover....dc.html`, `Expanded.dc.html` 등. 경로 조각은 영문·숫자·`-`·`_`만.
- 마크업은 보드당 대략 12~25k자. 구성 컴포넌트 시트는 내용 높이에 맞게 H를 정한다(넘치면 잘림 — 셀 내용을 세어 넉넉히).
- **검사(필수, 렌더링·게시는 하지 말 것)**:
  1. 스크립트 실행 검사 — 본보기에 썼던 방식: 각 파일의 `data-dc-script` 내용을 꺼내 `class DCLogic{constructor(p){this.props=p||{}} setState(o){Object.assign(this.state,typeof o==='function'?o(this.state):o)}}` 를 앞에 붙이고 `new Component({}).renderVals()`가 오류 없이 도는지 `node`로.
  2. 태그 균형 검사 — Python `html.parser`로 열고 닫힘이 맞는지(void: meta link br img input hr).
  3. 템플릿 구멍 이름이 모두 renderVals 반환값(또는 sc-for 항목 필드)에 있는지 눈으로 대조.
- 끝나면 보고: 만든 파일 목록과 각 보드의 (w, h), 각 화면 보드 제목에 쓸 한 줄(무엇을 눌러 보는지), 남은 문제. 짧게.
- 아티팩트에 게시하거나 저장소에 커밋하지 않는다. `feat/` 밖에 쓰지 않는다.
