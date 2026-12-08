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
  <사용자 분류 id>/<id>.json      # 「분류 추가」로 만든 분류 (이름 · 아이콘은 project.json categories)
scenarios/                       # 채팅형 시나리오
  <scenario-id>/
    scenario.json                # 제목, 등장 화자 목록, 블록 순서
    blocks.jsonl                 # 블록 1줄 1개 (대사/지침/장면), 추가·수정에 강함
maps/                            # 노드 마인드맵
  <map-id>.canvas                # 순수 JSON Canvas 1.0
  <map-id>.cvlt.json              # 사이드카: 노드 id별 Civilight 정보(역할, 연결 페이지 id)
thumbnail.png                    # ≤256px 미리보기 (OpenRaster 방식)
media/                           # 이미지·오디오 원본
  <sha256>.<ext>
plugins/                         # 이 프로젝트가 쓰는 데이터 플러그인 사본(선택)
  <plugin-id>.json
trash/                           # 아카이브/휴지통 (선택)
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
- **형식 1 → 2 옮기기**(`core:format` `PageMigration`): `sections[]`의 제목 → `section` 블록(접힘 유지), 본문 → 빈 줄로 나눈 `paragraph` 블록, 제목 링크 → id 링크. 읽을 때마다 돌아도 결과가 같다(이미 옮긴 문서는 그대로). 작업 폴더(압축을 푼 것)에도 manifest가 없으니 `.cvlt`를 풀 때가 아니라 **문서를 읽을 때** 옮긴다. 저장은 `blocks`만 쓰고 `sections`는 비운다.
### 프로젝트 표지 (`project.json`의 `cover`, 2026-12-08 시안 12)
```json
"cover": { "image": "media/<넓은 16:9>.webp", "shelf": "media/<선반 3:4>.webp" }
```
- 표지는 두 번 잘라 둘을 둔다: `image` = 넓은 표지(개요 머리), `shelf` = 선반 표지(서재 책장 · 이어 쓰기). `shelf`가 없으면(옛 파일) 넓은 표지의 가운데를 3:4로 보인다. 원본 사진은 두지 않는다.
- 프로젝트 `favorite`(즐겨찾기)는 `project.json`에 있다(위키 문서는 문서마다 `favorite`).
- **가리기는 파일에 넣지 않는다.** 가린 프로젝트 목록은 이 기기 앱 설정(`hiddenProjects`)에만 있고 `.cvlt`로 내보내면 가려지지 않은 그대로다 — 앱 안 잠금일 뿐 암호화가 아니다.

섹션 템플릿(개요·설정·작중 행적·관계·기타)은 **페이지 템플릿 플러그인**으로 제공해 재빌드 없이 바꿀 수 있다.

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

## 2-1. 저장 안전
- 저장은 **임시 파일에 쓴 뒤 교체** (중간에 꺼져도 원본 보존).
- 페이지·시나리오는 **항목 하나 = 파일 하나** (novelWriter 방식) → 부분 저장, 충돌 최소화.

## 4. 버전과 호환
- `manifest.formatVersion` (정수). 앱은 자기보다 높은 버전 파일을 읽기 전용으로 연다.
- 형식 2(2026-12-08): 위키 본문 블록. 형식 1만 아는 앱(0.1.2.0 이전)은 형식 2 파일을 읽기 전용으로 연다(빈 섹션으로 덮어쓰지 않게).
- 마이그레이션은 `core:format` 모듈의 `Migration(n → n+1)` 단위로 추가한다.

## 5. Android 연동
- 열기/저장: Storage Access Framework (`ACTION_OPEN_DOCUMENT`, `ACTION_CREATE_DOCUMENT`) — 권한 없이 사용자 선택 파일 접근.
- 앱 내부 작업본은 압축을 푼 폴더(빠른 편집), 저장/내보내기 때 `.cvlt`로 묶는다.
- 인텐트 필터: `content://`에서는 확장자 패턴 매칭이 동작하지 않으므로, ACTION_VIEW에 독자 MIME `application/vnd.civilight.project+zip` **와** `application/zip`, `application/octet-stream`을 함께 등록하고, 연 뒤 `mimetype` 엔트리로 판별한다.
- `ACTION_CREATE_DOCUMENT`는 덮어쓰지 않는다(같은 이름은 "name(1)"). 한 번 연 파일은 `takePersistableUriPermission`으로 기억해 그 URI에 다시 저장.
