# 웹 버전 화면 구조 — 참고안 조사 (2026-12-10)

계기: 첫 배포 뒤 사용자 「인터페이스를 그냥 어거지로 가져온 느낌 … Notion 웹버전이나 ChatGPT, Gemini 같은 웹에 최적화된 인터페이스를 가져가는게 맞지」. 지금 웹은 휴대폰 화면(바닥 시트 · 큰 터치 단추 · 휴대폰식 뒤로)을 그대로 옮긴 상태.

## 1. 참고안에서 가져올 것

### Notion (웹) — 문서 · 위키 쪽
- 왼쪽 사이드바에 작업 공간 전환 + 페이지 나무(접고 펴기), 맨 위 검색 · 새 페이지. 새 사이드바는 홈 · AI · 받은편지함 · 검색 탭(선택 기능).
  - https://www.notion.com/help/sidebar
- 블록은 같은 동작 묶음을 공유: 눌러 고르기 · 끌어 순서 바꾸기 · `/`로 바꾸기 · **마우스를 올리면 옵션이 보임**. 툴바 없이 `/` 메뉴가 입력하는 대로 좁혀짐.
  - https://www.925studios.co/blog/notion-design-breakdown
  - https://blakecrosley.com/blog/design-study-notion
- 본문은 가운데 좁은 단(약 720px, 읽기 좋은 줄 길이 — 공식 값 아님).

### ChatGPT · Gemini (웹) — 원고 쪽
- 왼쪽 접는 사이드바(대화 목록, 설정은 사이드바 아래), 가운데 좁은 고정 폭 대화 단, **입력란은 처음엔 화면 가운데 → 대화가 시작되면 아래**. 입력란 옆 `+` 하나에 도구를 모음.
  - https://www.techradar.com/ai-platforms-assistants/chatgpt/how-chatgpt-works-a-guide-to-its-interface-on-mobile-and-web
  - https://bgr.com/tech/chatgpt-got-a-makeover-but-all-of-your-ai-tools-are-still-there
  - https://9to5google.com/2026/05/03/gemini-full-redesign/ · https://9to5google.com/2026/03/24/gemini-plus-menu-redesign-early-2026/ · https://9to5google.com/2025/12/03/gemini-web-redesign-dec-2025/
- 사용자 불만에서 배울 것: 사이드바가 너무 좁아 제목이 잘림(→ 너비 조절 · 마우스 올리면 전체 제목), 큰 화면에서 단이 너무 좁음(→ 폭 고르기 여지).
  - https://community.openai.com/t/feature-request-show-full-chat-titles-on-mouse-hover/1393671
  - https://community.openai.com/t/feature-request-better-use-of-large-screen-space-in-chatgpt-chats/1388551
- 원고 화면(화자 + 글 블록이 쌓이고 아래 입력란)은 구조가 대화 화면과 거의 같다 → 이 틀이 가장 잘 맞음.

### Obsidian Publish — 오른쪽 보조 단
- 왼쪽 = 사이트 탐색, 오른쪽 = 목차(문서 제목들) · 관계 그래프. 목차를 누르면 그 제목으로 이동.
  - https://docs.obsidian.md/Reference/CSS+variables/Publish/Site+sidebars · https://obsidian.md/help/publish/customize

### 데스크톱 · 웹 입력 지침
- 마우스 올림 상태 · 툴팁 · 펼침 메뉴, 오른쪽 클릭 메뉴, 흔한 단축키(Ctrl/⌘+C · Z), Esc로 임시 화면 닫기, 단축키는 메뉴 옆 글자로 알려 주기.
  - https://developer.android.com/design/ui/desktop/guides/interaction/pointer-interactions
  - https://developer.android.com/design/ui/desktop/guides/interaction/keyboard
  - https://developer.android.com/docs/quality-guidelines/adaptive-app-quality/experiences/desktop
  - https://xd.adobe.com/ideas/principles/app-design/optimizing-your-desktop-app-design
- 화면 폭 등급: Material 3에 Large(1200–1599) · Extra-large(≥1600) 추가 — 늘리기만 하지 말고 칸을 더(셋 · 넷) 쓰라고 권함.
  - https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes
  - https://developer.android.com/blog/posts/jetpack-window-manager-1-5-is-stable

## 2. 지금 웹이 어색한 곳
- 새 문서 · 새 프로젝트가 **바닥 시트**(휴대폰 관례) — 웹은 가운데 작은 창이나 그 자리 입력.
- 줄 높이 · 단추가 손가락 크기(48dp) — 마우스엔 너무 큼, 정보가 적게 보임.
- 마우스를 올려도 반응 없음, 오른쪽 클릭 없음, 단축키는 Esc뿐.
- 주소가 화면마다 안 바뀜 → 새로고침하면 첫 화면, 브라우저 뒤로 · 앞으로 안 됨.
- 첫 화면 「사무소」(모래시계 무대)는 휴대폰 첫 화면 연출 — 웹 첫 화면으로는 할 일이 바로 안 보임.

## 3. 반영한 것 (2026-12-10, PR #4)
사용자가 이번 한 번 「시안은 알아서 작업해서 릴리즈까지 해둬. 웹 버전에 걸맞게만 해주면 그만이야」라고 맡겨, 컨펌 단계 없이 반영 · 배포함. 사용자가 정한 방향: 웹 서비스식(Notion · ChatGPT · Gemini), 오른쪽 보조 단은 떠 있는 창(「굳이 대칭적 구조를 가져갈 필요도 없으니까」), 로그인 프로필 관리.

| 참고안 | 반영 |
| --- | --- |
| Notion 사이드바(늘 보임, 접기 ⌘\\, 아래 계정 자리) | 앱 패널 · 프로젝트 패널을 어디서나 늘 보이게, ⌘\\ 접기, 아래 계정 자리 |
| ChatGPT · Gemini 가운데 단 + 아래 입력란 | 읽고 쓰는 화면 760dp 가운데 단(원고 입력란은 원래 아래에 있음), 목록 · 설정 1040dp |
| Obsidian Publish 오른쪽 목차 | 떠 있는 보조 창: 장 목차 · 인물(이미 있는 자료만) |
| 데스크톱 입력 지침 | 바닥 시트 → 가운데 창, Esc 닫기, ⌘K 찾기, 누르는 자리 최소 36dp |
| M3 Expanded(≥840dp) | 이 너비부터 웹 화면, 그보다 좁으면 휴대폰 화면 그대로 |

**안 한 것(다음):** 화면마다 주소 · 브라우저 뒤로 앞으로, 마우스 올림 반응 · 오른쪽 클릭 메뉴, 사이드바 너비 조절, ⌘K 전용 찾기 창(지금은 개요의 찾기 칸으로 이동).

### 로그인 · 계정 자리
- Google 로그인 단추 규정: 공식 SDK 단추 권장, 직접 만들면 표준 색 「G」 · 「Google 계정으로 로그인 / 계속하기」 문구, 다른 로그인보다 눈에 덜 띄게 두지 않음. 앱 인증(verification)에 필요.
  - https://developers.google.com/identity/branding-guidelines
- 계정 메뉴 위치: Notion은 사이드바 위 작업 공간 이름 메뉴에 「로그아웃 · 다른 계정 추가」(지역판 도움말은 아래로 안내) — ChatGPT도 사이드바 아래 계정 메뉴. 우리는 아래에 둠(위는 프로젝트 이름 자리).
  - https://www.notion.com/help/intro-to-workspaces · https://www.notion.com/en-gb/help/navigate-with-the-sidebar
- 지금은 로그인 전 상태만: 저장 위치(이 브라우저) · 동기화 꺼짐 · 설정. 로그인 단추는 사용자가 OAuth 클라이언트를 만든 뒤에(누를 수 없는 단추를 두지 않음).
