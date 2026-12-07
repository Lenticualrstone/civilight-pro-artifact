# 리서치 · OC Wiki 레퍼런스 + 나무위키 문서 구조

조사일: 2026-12-07. 목적: 위키형 페이지(카드 + 세부사항)의 구조·데이터 모델 참고.

## 라이선스 (중요)
- **dane0627/-OC-Wiki-**: 라이선스 없음 (GitHub API `license: null`) → 저작권 기본 보유. **아이디어·구조만 참고, 코드·데모 이미지는 가져오지 않는다.**
- **나무위키**: 본문 CC BY-NC-SA 2.0 KR → 문서 구조(패턴)만 참고, 본문 텍스트는 쓰지 않는다.

## 1. OC Wiki ("자캐위키") 개요
- 단일 `index.html` 바닐라 JS SPA. 데이터는 브라우저 localStorage + IndexedDB, 선택적으로 Supabase(공개 위키·댓글).
- 해시 라우트: `home`, `doc/:id`, `edit/:id`, `create/:title`(빨간 링크), `new/:type`, `all`, `type/:type`, `tag/:tag`, `search/:q`, `recent`, `history/:id`, `manage`, `public/…`, `snapshot/:token`.
- 분류(type) 고정 목록: 캐릭터 · 세계관 · 종족 · 장소 · 사건 · 단체 · 기타.
- 레이아웃: 상단 바(전체 문서·최근 변경·랜덤·작성·검색·테마) + 본문 + 오른쪽 사이드바(최근 변경·분류·관리).
- 문서 화면 순서: 경로 → 제목 + 동작 버튼 → 최근 수정 → 분류 바 → (스포일러 경고) → (배너) → **오른쪽 인포박스 / 왼쪽 번호 목차** → 번호 섹션(접기 ⌄, 섹션별 [편집]) → 자동 **관계도** → 이미지 갤러리 → **각주**.
- 카드 타일: 이미지(130px, contain) + 제목 + "분류 · 별칭".

### 데이터 모델 (실제 키)
```
doc = { id, title, alias, type, tags[], image,
  fields:[{k,v}],                 // 인포박스 행. 캐릭터 기본: 본명·나이·성별·종족·생일·신장·소속·직업·능력·상징
  sections:[{title, body, level(1-4)}],
  relations:[{target(문서 제목), kind, note}],
  gallery:[{src, caption}], created, updated,
  decor:{bg, fg, border, spoiler}, // 문서별 인포박스 색 + 스포일러
  graph:{nodes[{id,name,doc,x,y,shape,…}], edges[{from,to,label,kind,arrow,…}]},
  stats:[{title, kind(hexagon|bar…), max, axes[{name,value}]}] }
```
분류별 섹션 템플릿:
- 캐릭터: 개요, 외형, 성격, 능력 및 특징, 작중 행적, 인간관계, 어록, 여담
- 세계관: 개요, 역사, 사회 및 문화, 규칙 및 설정, 관련 인물, 여담
- 종족: 개요, 외형, 특징, 능력, 관련 인물 / 장소: 개요, 지리, 특징, 관련 사건
- 사건: 개요, 배경, 전개, 결과 / 단체: 개요, 구성원, 역사, 목적 / 기타: 개요, 상세, 여담

마크업은 나무위키식: `[[제목|표시]]` 링크(없으면 빨간 링크), `[* 각주]` 인라인 각주(렌더 시 수집), `:::fold` 접기 상자, `:::grid` 인물 그리드 등.

### 시각
- 실제 적용 테마는 흑백(상단 바 `#111`, 버튼 `#141414`), 종이 `#fff`, 배경 `#f5f5f5`, 선 `#d8d8d8`, 모서리 3px, 그림자 없음. 다크 모드 있음.
- 인포박스: 2px 테두리(문서별 색), 머리 칸에 제목+별칭, 초상, 어두운 th / 흰 td.
- 상호작용: 섹션 접기, 목차·각주 앵커 스크롤, 레이더/막대 능력치 카드(SVG), 드래그 관계도 + PNG 내보내기.

## 2. 나무위키 게임 문서 구조 (게임 3개 문서 샘플)
- 머리: 제목, 최근 수정, "~에서 넘어옴", 분류, "관련 문서:" 줄.
- **틀(내비 박스)**: 본문 앞(작품 내비·인물 목록·소속 그리드)과 끝("둘러보기").
- **인포박스**: 접기 가능한 색 프로필 표 (이름·다국어명, 이명, 소속, 나이, 생일, 키, 취미, 일러스트, 성우…). 값 안에도 각주.
- 섹션: 번호 목차(중첩 3.1…). 개요는 한 문장 ("X의 등장인물/용어/배경").
  - 인물: 개요, 인물 소개(인용+초상), 게임 내 정보, 작중 행적, 인간관계, 캐릭터성, 기타/여담, 둘러보기
  - 배경·장소: 개요, 명칭(언어별 표), 지리, 경제·정치…, 생활·문화, 여담
  - 용어: 개요, 설정(하위 질문별 소제목), 기타
- 각주: 인라인 [n], 맨 아래 목록. 목차 항목은 아님.

## 3. Civilight Pro 페이지 스키마 제안 (둘을 합침)
```
Page { id, type: character|term|setting|place|faction|event|item|other,
  title, altNames[{lang,text}], aliases[], epithet,
  summary,               // 카드 한 줄 = 개요 첫 문장
  cover, thumbnail, accent{bg,fg,border},
  categories[], tags[], spoiler,
  infobox{ enabled, title, image, groups[{label, collapsed, rows[{key, value}]}] },
  sections[{id, title, level 1-4, body, collapsed, spoiler}],
  relations[{targetId, label, note}],   // 관계의 단일 원천. 마인드맵 배치는 따로 저장
  seeAlso[pageId], media[{kind,src,caption}], created, updated }
```
- 링크는 **제목이 아니라 id 기반** (`[[page:id|표시]]`) → 이름을 바꿔도 깨지지 않음.
- 각주는 본문 인라인 `[* …]`에서 파생 (별도 저장 안 함).
- 카드: 썸네일, 제목, 이명, 분류 칩, 요약 첫 문장, 태그 최대 3개.
- 분류별 섹션 프리셋은 `page-template` 플러그인으로 제공.

## 읽은 자료
- `gh api repos/dane0627/-OC-Wiki-` (메타, 트리, 커밋, 라이선스 404)
- raw `index.html` 전체
- https://dane0627.github.io/-OC-Wiki-/ (데모 문서 렌더링)
- 나무위키 게임 문서 3건 (인물·장소·용어)
