# 03 · 파일 형식 `.cvlt`

Civilight Pro의 프로젝트(세계관) 파일. **zip 컨테이너 + 독자 확장자 + 내부 계층 구조.**
EPUB(OCF), OpenDocument, OpenRaster(.ora)처럼 "zip 안에 mimetype + manifest + 리소스"를 두는 검증된 방식을 그대로 따른다.

> 확장자: **`.cvlt`** (사용자 결정, 2026-12-07). 후보였던 `.cvl`·`.civp`는 쓰지 않는다.

## 1. 컨테이너 규칙 (OCF/ORA 방식 채용)

1. 첫 번째 엔트리는 `mimetype`, **무압축(STORED)**, 내용은 `application/vnd.civilight.project+zip` (줄바꿈 없음).
   → 파일 앞부분만 읽어도 형식을 판별할 수 있다.
2. 그 다음 `manifest.json` — 형식 버전, 프로젝트 메타, 엔트리 목록(경로·종류·해시).
3. 텍스트(JSON/Markdown)는 DEFLATE, 이미지·오디오는 이미 압축된 형식이므로 STORED.
4. 경로는 `/` 구분, UTF-8, 소문자 영숫자·`-`·`_` 권장. 사람이 읽는 이름은 JSON 안에 둔다.

## 2. 내부 계층

```
mimetype                         # STORED, 첫 엔트리
manifest.json                    # formatVersion, project, entries[]
project.json                     # 제목, 표지, 설명, 기본 테마 id, 생성/수정 시각
pages/                           # 위키형 페이지 (카드 + 세부). 폴더 이름 = 분류 id
  character/<id>.json            # 인물
  nation/<id>.json               # 국가
  faction/<id>.json              # 세력
  place/<id>.json                # 장소
  term/<id>.json                 # 용어
  event/<id>.json                # 사건 (형식 3, 2026-12-09 시안 16)
  <사용자 분류 id>/<id>.json      # 「분류 추가」로 만든 분류 (이름 · 아이콘은 project.json categories)
scenarios/                       # 채팅형 시나리오
  <scenario-id>/
    scenario.json                # 제목, 등장 화자 목록, 블록 순서
    blocks.jsonl                 # 블록 1줄 1개 (대사/지침/장면), 추가·수정에 강함
maps/                            # 노드 마인드맵
  <map-id>.canvas                # 순수 JSON Canvas 1.0
  <map-id>.cvlt.json              # 사이드카: 노드 id별 Civilight 정보(역할, 연결 페이지 id)
  main.canvas                    # 프로젝트의 노드 맵은 하나(id = main)
thumbnail.png                    # ≤256px 미리보기 (OpenRaster 방식)
media/                           # 이미지·오디오 원본
  <sha256>.<ext>
plugins/                         # 이 프로젝트가 쓰는 데이터 플러그인 사본(선택)
  <plugin-id>.json
```

작업 폴더(앱 안에서 압축을 푼 것)에만 있고 `.cvlt`에는 넣지 않는 것(2026-12-25, 1.0.0.0):

```
trash/<tid>.json                 # 휴지통 항목 하나 = 파일 하나
trashed.json                     # 있으면 프로젝트가 통째로 휴지통에 있음 { "at": 시각 }
.unread/                         # 읽지 못한 원본의 사본
```

## 3. 주요 스키마 (요약)

### 페이지 (`pages/**/<id>.json`) — 형식 2 (2026-12-08)
```json
{
  "id": "pg_…", "kind": "character", "title": "이름", "subtitle": "한 줄 설명", "tags": ["주연"],
  "affiliation": "pg_…", "portrait": { "image": "media/…webp" },
  "infobox": [ { "label": "고향", "value": "북항", "link": "pg_…" } ],
  "blocks": [
    { "id": "k1", "type": "section", "text": "개요", "folded": false },
    { "id": "k2", "type": "paragraph", "text": "[[page:pg_…]]에서 자랐다.[^1] **굵게** *기울임* ~~취소선~~ ||스포일러||" },
    { "id": "k3", "type": "subsection", "text": "어린 시절" },
    { "id": "k4", "type": "quote", "text": "…", "source": "하늬의 일기" },
    { "id": "k5", "type": "callout", "kind": "memo", "title": "설정 메모", "text": "…", "folded": true },
    { "id": "k6", "type": "image", "image": "media/<sha256>.webp", "text": "캡션" },
    { "id": "k7", "type": "node", "scope": "page", "target": null }
  ],
  "footnotes": [ { "id": "1", "body": "…" } ],
  "relations": [ { "to": "pg_…", "label": "스승" } ],
  "locked": false, "favorite": false, "archived": false, "updatedAt": 0
}
```
- **본문 = 블록 목록.** 섹션은 따로 없다: `section` 블록 + 다음 `section`까지의 블록이 한 섹션(번호 1. 2.는 화면이 센다). `subsection`은 2.1. 접힘은 섹션 제목(`section`)과 콜아웃의 `folded`.
- 블록 `type`: `paragraph` · `section` · `subsection` · `quote`(`source` 선택) · `callout`(`kind` = `memo` | `warn` | `todo`, `title` 선택, `folded`) · `image`(`image` = 미디어 경로, `text` = 캡션) · `node`(`scope` = `page` 이 문서 둘레 | `node` 다른 노드 둘레 | `view` 노드 화면 범위, `target` = 노드 id 또는 `x,y,zoom`). 모르는 `type`은 읽을 때 문단으로 보인다(앞 버전 호환).
- **링크**: `[[page:<id>]]` = 그 문서의 **지금 제목**을 보인다(이름을 바꿔도 따라감). `[[page:<id>|보이는 글]]` = 고른 글을 이름표로. 옛 `[[제목]]` · `[[제목|글]]`은 읽을 때 같은 제목 문서가 있으면 id 링크로 바꾸고, 없으면 그대로 둔다(글을 버리지 않는다).
- **글자 서식**: `**굵게**` `*기울임*` `~~취소선~~` `||스포일러||`. 각주 `[^n]`.
- `locked`: 위 막대 자물쇠(보기 모드). 새 문서는 `false`. `favorite`: 즐겨찾기.
- **사건 문서**(`kind` = `event`, 형식 3, 시안 16): `"when": { "year": 299, "approx": false, "text": "제국력 312년 봄" }` — `year`는 정수 하나(기준 앞은 음수, 없으면 「때 모름」), `approx` = ~경, `text` = 대신 보일 글(있으면 이것을 보이고 순서는 `year`로). `"order": 2` = 같은 해 안의 순서(연표에서 끌어 바꿈). **속한 사건**은 따로 두지 않고 `affiliation`(= 큰 사건 id, 두 단까지)을 쓴다. 「이 사건에 속한 사건」 · 「이 문서가 나오는 사건」은 저장하지 않고 그때그때 모은다. 사건이 아닌 문서에는 `when` · `order`를 쓰지 않는다.
- **링크 줄 블록**(`type` = `link`, 형식 3, 시안 17): `target` = 주소(http · https), `text` = 보일 이름(비면 주소). 조사 노트의 메모에서 주소만 붙여 넣거나 공유하기로 받으면 생긴다. 프로젝트로 보낼 때는 「이름 주소」 문단으로 바뀐다.
- **색상 시안지 블록**(`type` = `swatch`, 형식 4, 시안 19): `color` = `"#RRGGBB"`(알파 없음, 잘못된 글자는 「색 없음」으로 읽고 문서는 잃지 않음), `title` = 색 이름, `text` = 한 줄 메모. 빈 칸은 키를 쓰지 않는다. 형식 3까지만 아는 앱에서는 모르는 블록이라 메모만 문단으로 보인다.
- **대표색**(`accent`, 형식 4, 인물 · 국가 · 세력 문서만): 그 문서의 시안지 블록 id. 블록이 없거나 시안지가 아니면 대표색 없음. 블록을 지우면 풀린다.
- **`sentTo`**(조사 노트의 메모만): `{ "projectId": "…", "pageId": "…", "at": 0 }` — 마지막으로 보낸 곳. 「…로 보냄」 한 줄에 쓴다.
- **형식 1 → 2 옮기기**(`core:format` `PageMigration`): `sections[]`의 제목 → `section` 블록(접힘 유지), 본문 → 빈 줄로 나눈 `paragraph` 블록, 제목 링크 → id 링크. 읽을 때마다 돌아도 결과가 같다(이미 옮긴 문서는 그대로). 작업 폴더(압축을 푼 것)에도 manifest가 없으니 `.cvlt`를 풀 때가 아니라 **문서를 읽을 때** 옮긴다. 저장은 `blocks`만 쓰고 `sections`는 비운다.
### 프로젝트 표지 (`project.json`의 `cover`, 2026-12-08 시안 12)
```json
"cover": { "image": "media/<넓은 16:9>.webp", "shelf": "media/<선반 3:4>.webp" }
```
- 표지는 두 번 잘라 둘을 둔다: `image` = 넓은 표지(개요 머리), `shelf` = 선반 표지(서재 책장 · 이어 쓰기). `shelf`가 없으면(옛 파일) 넓은 표지의 가운데를 3:4로 보인다. 원본 사진은 두지 않는다.
- **모래시계 색**(`hourglass`, 형식 4, 2026-12-09 탐정 시안 홈 — 1.0.0.0부터 화면에서 쓰지 않으나 읽은 값은 그대로 다시 적음): `{ "preset": 0, "photo": { … }, "metal": "#…", "glass": null, "liquid": null, "light": null }` — `preset` = 고른 프리셋(0 한 빛 · 1 여러 빛 · 2 짙은 유리 · 3 짙은 시계), `photo` = 표지 사진에서 뽑은 색(사진을 바꿀 때 「그대로 두기」를 고르면 옛 색이 남도록 파일에 둔다), 네 칸은 `null`이면 프리셋에서 자동, 값이 있으면 직접 고른 색. 없으면(옛 파일) 표지 색으로 ① 한 빛.
- `showAccent`(형식 4): 프로젝트 설정 「인물 대표색 보이기」, 처음 `false`.
- **홈 순서는 파일에 넣지 않는다.** 이 기기 앱 설정 `homeOrder`(프로젝트 id 목록)에만 둔다.
- 프로젝트 `favorite`(즐겨찾기)는 `project.json`에 있다(위키 문서는 문서마다 `favorite`).
- **가리기는 파일에 넣지 않는다.** 가린 프로젝트 목록은 이 기기 앱 설정(`hiddenProjects`)에만 있고 `.cvlt`로 내보내면 가려지지 않은 그대로다 — 앱 안 잠금일 뿐 암호화가 아니다.

섹션 템플릿(개요·설정·작중 행적·관계·기타)은 앱 안의 **페이지 템플릿 데이터 파일**로 둔다. 바꾸면 앱을 다시 빌드해야 하고, 밖에서 불러오는 길은 없다.

### 페이지 템플릿 (`templates/<kind>.template.json`, 2026-12-09 시안 16)
앱 안 자산(`core:data` assets)의 데이터 파일. 새 문서를 만들 때 한 번 채우기만 하고 문서에 템플릿 id를 남기지 않는다(파일을 바꿔도 이미 만든 문서는 그대로).
```json
{ "format": "civilight-template/1", "id": "event", "kind": "event",
  "infobox": [ { "label": "장소" }, { "label": "관련 인물 · 세력" } ],
  "sections": [ { "heading": "개요", "hint": "무슨 일이었는지 두세 줄로." }, … ] }
```
- `infobox` = 빈 인포박스 행 이름, `sections` = 섹션 제목 블록 + 빈 문단. `hint`는 그 섹션의 빈 문단에 흐리게 보일 도움말(저장하지 않음). 잠근 사건 문서에서는 글이 없는 섹션을 숨긴다.
- 읽는 쪽(`core:plugin` `TemplateParser`)은 `format` · `id` · `kind`를 확인하고 행 · 글 길이를 자른다. 실행 코드는 없다.

### 시나리오 블록 (`blocks.jsonl`, 한 줄 = 한 블록)
```json
{"id":"b_01H…","type":"dialogue","speaker":"chr_01H…","text":"…","ts":"2026-12-07T10:00:00Z"}
{"id":"b_01H…","type":"direction","text":"(지침) 낮은 목소리로"}
{"id":"b_01H…","type":"scene","text":"#2 밤, 등대 아래"}
```
순서는 `scenario.json`의 `order` 배열이 정한다 (블록 이동 시 파일 전체를 다시 쓰지 않기 위함).

### 마인드맵 (`maps/<id>.canvas`)
[JSON Canvas 1.0](https://jsoncanvas.org) 구조(`nodes[]`, `edges[]`, 엣지 `label`)를 **그대로** 쓴다. JSON Canvas에는 확장 규칙이 없으므로 Civilight 전용 정보는 `.canvas` 안에 넣지 않고 **사이드카 `<map-id>.cvlt.json`**에 노드/엣지 id로 묶어 둔다.
- 노드 `type: "file"` → `file: "pages/characters/chr_….json"` 로 프로젝트 내부 페이지와 연결
- 사이드카 `{"nodes": {"<nodeId>": {"role": "footnote" | "branch" | "page", "pageId": "…"}}}`
- 관계 라벨: 엣지의 `label`
→ 다른 JSON Canvas 도구(예: Obsidian)에서 열어도 기본 구조는 보인다.
- 사이드카에 조사 노트의 노드 노트용 필드(시안 17): `title`(이름) · `pinned`(맨 위에 고정) · `updatedAt`(고친 때). 프로젝트의 노드 맵(`main`)에서는 쓰지 않는다(값이 없으면 파일에 적지 않음).

### 조사 노트 (앱 안 폴더, `.cvlt` 아님 — 2026-12-09 시안 17)
어느 프로젝트에도 속하지 않는 앱 안 폴더 하나(`files/notes/`). **프로젝트 폴더와 같은 계층**을 써서 저장 · 사진 · 노드 코드를 그대로 쓴다. 서재 목록에는 나오지 않는다.
```
notes/
  project.json                   # 분류 하나(「메모」 = note)만 있는 숨은 프로젝트
  pages/note/<id>.json           # 메모 = kind "note" 페이지. 첫 블록이 제목(title은 첫 줄을 따라 맞춘 사본)
  maps/<id>.canvas               # 노드 노트 하나 = 맵 하나 (+ <id>.cvlt.json 사이드카: title · pinned · updatedAt)
  media/<sha256>.webp            # 메모의 사진 · 공유로 받은 사진
```
- 메모의 「맨 위에 고정」은 `favorite`를 쓴다. 노드 노트의 선은 위키 관계와 맞추지 않는다(그냥 선). 노드 노트의 문서 노드 = 메모 카드.
- 시안 17은 `notes/<id>.json` 한 줄 목록을 그렸지만, 프로젝트 폴더 계층을 그대로 쓰는 쪽이 저장 · 사진 · 노드 코드를 새로 만들지 않아 이렇게 바꿨다. 화면에는 차이가 없다.
- 「프로젝트로 보내기」는 메모를 그 프로젝트의 새 문서로 **복사**한다: 첫 줄 = 문서 이름(본문에서는 뺌), 링크 줄 → 「이름 주소」 문단, 메모 사이 링크 `[[page:…]]` → 그 글자만, 사진은 그 프로젝트 `media/`로 복사. 읽기 전용 프로젝트에는 보내지 않는다.

## 2-1. 저장 안전
- 저장은 **임시 파일에 쓴 뒤 교체** (중간에 꺼져도 원본 보존).
- 페이지·시나리오는 **항목 하나 = 파일 하나** (novelWriter 방식) → 부분 저장, 충돌 최소화.

- 임시 파일은 디스크에 내려쓴(fsync) 뒤 원자적으로 바꿔 놓는다. 실패하면 옛 파일이 그대로 남고 화면에 「저장 안 됨」이 뜬다.
- **읽지 못한 부분은 버리지 않는다**(1.0.0.0): 파일이 통째로 깨졌으면 원본을 `.unread/`에 복사한 뒤에만 덮고, `blocks.jsonl`의 못 읽은 줄은 제자리에 그대로 다시 적는다. 사본을 만들지 못했으면 덮지 않는다. 화면에는 「읽지 못한 부분」으로 보이고 원본을 내보낼 수 있다.

### 휴지통 (작업 폴더에만, 1.0.0.0)
- 블록 · 장 · 페이지 · 메모 · 관계도 메모는 `trash/<tid>.json`에 지운 것과 있던 자리(앞뒤 이웃, 잘린 관계 · 화자 · 카드 · 선)를 함께 둔다. 원본은 이 파일이 적힌 뒤에만 빠지고, 이 파일은 되살린 글이 적힌 뒤에만 지워진다.
- 프로젝트는 폴더를 옮기지 않고 `trashed.json` 표시만 한다. 목록 · 검색에서 빠지고, 30일 뒤나 「영구 삭제」 때 폴더를 지운다.
- 파일 형식 번호는 그대로 4다. 내보낸 `.cvlt`에는 휴지통이 들어가지 않는다. 휴지통을 모르는 앱(0.5.0.0)과 옛 웹은 이 파일을 건드리지 않지만, 통째로 지운 프로젝트가 보통 프로젝트로 보인다.

### 기기에만 두는 것
`files/settings.json`(설정 · 숨긴 프로젝트), `files/session.json`(쓰던 글 · 보던 자리 · 최근 페이지). 웹 연결로도, 내보내기로도 나가지 않는다.

## 4. 버전과 호환
- `manifest.formatVersion` (정수). 앱은 자기보다 높은 버전 파일을 읽기 전용으로 연다.
- 형식 2(2026-12-08): 위키 본문 블록. 형식 1만 아는 앱(0.1.2.0 이전)은 형식 2 파일을 읽기 전용으로 연다(빈 섹션으로 덮어쓰지 않게).
- 형식 3(2026-12-09, 시안 16 · 17): 기본 분류 `event`, 페이지 `when` · `order` · `sentTo`, 블록 `link`. 형식 2만 아는 앱은 형식 3 파일을 읽기 전용으로 연다(모르는 `when`을 버리고 덮어쓰지 않게). 읽을 때 `project.json` 분류 목록에 `event`가 없으면 마지막 기본 분류 뒤에 넣는다(`ProjectMigration`, 여러 번 돌아도 같다).
- 형식 4(2026-12-09, 0.4.0.0 · 시안 19 · 탐정 시안 홈): 블록 `swatch` · `color`, 페이지 `accent`, 프로젝트 `hourglass` · `showAccent`. 형식 3만 아는 앱(0.3.0.0)은 형식 4 파일을 읽기 전용으로 열고, 시안지는 메모만 문단으로 보인다. 새 칸은 모두 없어도 열린다(0.3.0.0 파일 업그레이드 시험 `UpgradeFrom030Test`).
- 마이그레이션은 `core:format` 모듈의 `Migration(n → n+1)` 단위로 추가한다.

## 5. Android 연동
- 열기/저장: Storage Access Framework (`ACTION_OPEN_DOCUMENT`, `ACTION_CREATE_DOCUMENT`) — 권한 없이 사용자 선택 파일 접근.
- 앱 내부 작업본은 압축을 푼 폴더(빠른 편집), 저장/내보내기 때 `.cvlt`로 묶는다.
- 공유 받기(시안 17): `ACTION_SEND`의 `text/plain` · `image/*`를 받아 조사 노트의 새 메모로. 제목은 `EXTRA_SUBJECT`만, 글 안의 주소는 링크 줄, 사진은 받은 즉시 읽어 저장(`EXTRA_STREAM` 읽기 권한은 잠깐만 유효). 네트워크 · 새 권한 없음.
- 인텐트 필터: `content://`에서는 확장자 패턴 매칭이 동작하지 않으므로, ACTION_VIEW에 독자 MIME `application/vnd.civilight.project+zip` **와** `application/zip`, `application/octet-stream`을 함께 등록하고, 연 뒤 `mimetype` 엔트리로 판별한다.
- `ACTION_CREATE_DOCUMENT`는 덮어쓰지 않는다(같은 이름은 "name(1)"). 한 번 연 파일은 `takePersistableUriPermission`으로 기억해 그 URI에 다시 저장.
