# 실버 팰리스 모티브 개편 — 글꼴 · 조판 조사

- 작성일: 2026-12-20 (조사 단계, 결정 아님)
- 범위: 사용자가 준 제목 글꼴 「실버니아 제목체(Silvernia Display) v1.21」의 라이선스와 쓸 수 있는 곳, 실버 팰리스 공식 서체 성격, 짝 글꼴 · 대체 제목체 후보, 빅토리아 조판 규칙을 한글 UI에 옮기는 법, 실버니아에 없는 글리프 대체 규칙.
- 표기 규칙
  - **[열람]** 원문(페이지 · 라이선스 파일 · CSS · Google Fonts 저장소 메타데이터)을 직접 읽음
  - **[검색 요약만]** 검색 결과 요약으로만 봄. 원문 미확인
  - **[막힘]** 열지 못함
  - **[추론]** 자료에서 이끌어 낸 판단 · 해석. **[제안]** 이 문서가 내는 안
- 법률 자문이 아니다. 앱에 넣기 전 각 원문 라이선스를 다시 확인한다.
- 이 저장소에 글꼴 파일 · 게임 이미지를 넣지 않는다(공개 저장소).

---

## 1. 실버니아 제목체 — 라이선스와 쓸 수 있는 곳

### 1.1 출처와 성격 [열람]
- 배포: 실버니아 서고(실버 팰리스 비공식 팬사이트) 글꼴 페이지 https://silvernia.dev/font/ (영문 https://silvernia.dev/en/font/), 사용 안내문 https://silvernia.dev/fonts/SilverniaDisplay-LICENSE.txt
- 안내문은 스스로를 **실버니아 서고가 만든 비공식 팬 글꼴**이라 부른다. 공식 게임 서체를 본떴는지, 누가 어떻게 그렸는지는 **어디에도 적혀 있지 않다.** 사이트 바닥글은 게임 이미지 · 영상의 권리를 Elementa에 돌린다.
- 페이지가 밝힌 지원 문자: 한글 11,172자, 낱자 51자, 영문 대소문자, 숫자와 문장부호. 페이지에서 미리보기 문구를 바꿔 **투명 PNG로 저장**하는 기능을 준다.
- 사이트 자체는 별도 `sans` 웹폰트를 본문에 쓰고, 제목체 TTF를 다운로드로 제공한다 [열람, HTML].

### 1.2 라이선스 전문 요지 [열람 — 안내문 원문]
| 항목 | 원문 내용 |
| --- | --- |
| 허용 | 개인 비영리 용도, **무료 비영리 팬 창작물** (예: 개인 바탕화면, 무료 공개 팬아트 · 짤, 수익 없는 팬 영상의 제목 · 자막) |
| 금지 | 상업적 이용 — 광고, 유료 상품, 판매용 굿즈, 수익을 내는 영상 · 방송 |
| 파일 | 판매 금지, **원본 · 수정본 재배포 금지**. 남에게 알릴 때는 다운로드 페이지를 알려 달라 |
| 적용 범위 | 이 글꼴에만. 게임 이미지 · 로고 · 영상 · 다른 글꼴은 포함하지 않음 |
| 앱 번들 · 웹폰트 · 저장소 · 출처 표기 | **명시 없음** |
| 문의처 | **보이는 문의처 없음.** 글꼴 페이지 · 홈 · 안내문 · 바닥글에 이메일 · 폼 · SNS 링크가 없다. `/about/`은 404, `sitemap.xml`에도 contact · about · terms · privacy 페이지 없음 [열람] |

- 파일 자체 정보(사용자가 받은 파일의 name 테이블): OS/2 `fsType = 4`(제한된 임베딩 — 미리보기 · 인쇄만). 이 값은 **문서에 글꼴을 심는 것조차 편집 불가 형태로만** 허용한다는 표시다.

### 1.3 결론 — 어디에 쓸 수 있나 [추론, 안내문 해석]
명시가 없는 항목은 「재배포 금지」 조항과 fsType 4에 비추어 **금지로 본다.** 또한 Civilight Pro는 실버 팰리스 팬 창작물이 아니라 Google Play에 배포하는 독립 앱이므로, 무료 배포여도 「무료 비영리 팬 창작물」 허락 범위 밖일 가능성이 크다.

| 쓰임 | 판단 | 이유 |
| --- | --- | --- |
| 앱(APK/AAB)에 TTF 번들 | **불가** | 파일을 사용자 기기로 복사 = 재배포. 팬 창작물도 아님 |
| 웹 버전(Pages)에 웹폰트로 올림 | **불가** | 누구나 내려받는 파일 = 재배포 |
| 앱 · 아티팩트 저장소에 커밋(두 저장소 모두 공개) | **불가** | 공개 저장소에 파일 = 재배포 |
| 시안 `index.html`에 서브셋 · base64로 심기 | **불가** | 수정본(서브셋)의 재배포 |
| 비공개 시안을 사용자 기기에서만 봄 — 설치된 글꼴을 **이름으로만** 참조(`font-family: "Silvernia Display"` / `local()`), 파일은 넣지 않음 | **가능(조건부)** | 파일이 이동하지 않는 개인 열람. 단 제품 개발 목적이라 「개인 비영리」 해석은 회색지대 → 시안 README에 「설치된 사람만 보임, 대체 글꼴로 내려감」을 적는다 |
| 회색지대 ① 실버니아로 렌더한 **스크린샷 · PNG**를 공개 저장소 · 공개 문서에 올림 | **피함** | 글꼴 파일은 아니지만 제품 홍보 · 개발물에 쓰는 셈. 상업 · 비팬 사용으로 볼 여지 |
| 회색지대 ② 글꼴을 인라인한 claude.ai 아티팩트 | **불가로 취급** | 비공개로 시작해도 공유하는 순간 파일이 배포됨 |

**허락을 구하는 길 [추론]**: 사이트에 문의 수단이 보이지 않으므로 지금은 길이 없다. 앱 사용이 꼭 필요하면 (1) 사이트에 문의처가 생기는지 지켜보고, (2) 생기면 「앱 이름 · 무료 여부 · 번들 방식(APK 안 서브셋) · 공개 저장소 제외 · 출처 표기 위치」를 적어 **서면 허락**을 받는다. 허락 전에는 아래 대체 제목체로 간다. 새 문의 경로를 추측해 만들지 않는다.

---

## 2. 실버 팰리스 공식 서체 성격

### 2.1 공식 웹사이트 CSS [열람 — 범위는 공식 웹사이트 1곳]
공식 사이트(https://silverpalace.elementagames.com/, 제목 「12/14 GLOBAL LAUNCH」)의 번들 CSS · JS에서 읽은 `@font-face`:

| 패밀리 이름(사이트 안) | 실제 글꼴 | 쓰임(추정) | 라이선스 |
| --- | --- | --- | --- |
| `tag-en` | **Cinzel Decorative Regular** | `@font-face` 선언만 확인, **적용하는 선택자는 찾지 못함** | OFL |
| `songSemi` | **Source Han Serif SC SemiBold** 서브셋(약 6KB, base64). cmap을 풀어 보니 **라틴 대문자 14자뿐**(A C D E G I L N O P R S V W) | 특정 영문 대문자 문구 1개(추정) | OFL |
| `speciel-cn` | Source Han Sans CN Bold 서브셋 | 중국어 강조 | OFL |
| (태국어) | Ekkamai Vibe Bold | 태국어 | 미확인 |
| 제목 · 메뉴 · 마일스톤 등 다수 선택자 | `Times New Roman, "Noto Serif", Georgia, "Source Han Serif SC", Songti SC, …, serif` 굵게 | **`html[data-font-mode=system]`일 때만** — 즉 시스템 글꼴 모드의 대체값. 기본 모드에서 이 선택자들이 어떤 글꼴을 쓰는지는 미확인 | 시스템 |
| `#__nuxt, body` | `med`(정의 미확인) → system-ui 계열 | 기본 UI | — |

- 읽은 것(약한 근거): 공식 사이트는 **세리프 대문자(Cinzel Decorative 선언, 송체 SemiBold 대문자 서브셋)** 와, 시스템 모드에서도 제목 · 메뉴를 **세리프 굵게** 떨어뜨리도록 짜여 있다. 기본 본문(`body`)은 산스 스택. 즉 「제목 · 메뉴는 세리프, 기본 본문은 산스」 방향으로 보인다 [추론].
- Cinzel은 여전히 로마 비문체(빅토리아 고증 아님). 공식 사이트가 이를 선언해 두었다는 것은 **참고 자료 하나**일 뿐, 고증을 뒤집는 근거는 아니다.
- `songSemi`는 중국어 간체(SC) 판의 영문 대문자 14자 서브셋이므로 **한글 본명조를 「공식 느낌」 근거로 삼지 않는다.**
- **미확인**: 게임 안 UI 서체, 로고 레터링(커스텀으로 보임), 한국어판(한글) 서체, 자막 서체. 공식 사이트 한국어 로케일의 한글 서체는 이번에 확인하지 못했다. 로고 서체를 밝힌 기사 · fontsinuse 항목 · 레딧 글은 찾지 못했다 [검색 요약만: 검색 3회, 결과 없음].

### 2.2 게임 · 세계관 쪽 근거 [열람 · 검색 요약만]
- 실버니아 서고 용어 사전(https://silvernia.dev/glossary/) [열람]: 실버니아(LS로 움직이는 도시), LS(리퀴드 실버), 리액터(캐릭터마다 응축 · 전기 등 유형), 전류세포(해파리 같은 부유체), LS 생명체, 실버 스트림(LS 기체가 중앙 탑을 거쳐 도시로 퍼짐), 기이 사건 추론(증거 · 증언을 모아 재구성), 동기 카드, 리액터 결정 등 31항목. 이름 짓기 · 라벨 어휘 참고용.
- 공식 사이트 바닥글 표기와 별개로, 게임 이미지 · 로고 · 서체 · UI는 Elementa 것(기존 조사 `research/silver-palace-ui.md`와 같은 원칙): **형태 원리만 참고, 레터링 · 로고 복제 금지.**
- 프리뷰 기사(Noisy Pixel, https://noisypixel.net/silver-palace-preview-victorian-aesthetic-combat/) [열람]: 빅토리아 건축 + 산업 기계 묘사. UI · 서체 언급 없음.

---

## 3. 짝 글꼴 후보표 (앱 번들 가능 여부 중심)

라이선스 · 한글 · 축 · Google Fonts 여부는 `github.com/google/fonts` 의 `ofl/<이름>/METADATA.pb`로 확인했다 [열람]. 404면 Google Fonts에 없음. 「어울림」은 실버니아 제목체(붓 끝 살린 고전 명조 제목체, 큰 받침, 라틴은 Baskerville 계열 트랜지셔널)와 비교한 **[추론]**.

OFL 글꼴을 앱에 넣을 때 공통 의무: 저작권 고지 + OFL 전문을 앱(오픈소스 고지 화면)에 함께 둔다. 서브셋을 만들면 수정본이 되므로 **예약 글꼴 이름(RFN)이 있는 글꼴은 서브셋 파일에 원래 이름을 쓰지 않는다**(Pretendard · Source 계열에 RFN 있음 [열람]).

### 3.1 한글 본문 · UI
| 이름 | 용도 | 라이선스 | 한글 | Google Fonts · 축 | 근거 · 어울림 | 출처 |
| --- | --- | --- | --- | --- | --- | --- |
| 프리텐다드 Pretendard | UI 고딕(기존 기본) | OFL, RFN 'Pretendard'(+Source · Inter 고지) [열람] | O | 없음(GitHub) · 9굵기 | 이미 앱 기본. 명조 제목과 대비가 커 정보 영역 담당으로 적합 | https://github.com/orioncactus/pretendard |
| Noto Sans KR | UI 고딕 대안 | OFL [열람] | O | 있음 · wght | 본고딕과 같은 뼈대. 프리텐다드보다 중립 | https://fonts.google.com/specimen/Noto+Sans+KR |
| 본명조 / Noto Serif KR | 본문 명조 · 장면 | OFL [열람] | O | Noto Serif KR 있음 · wght | 이미 앱 카탈로그에 있음. 획 대비 중간, 굵기 폭이 넓어 실버니아 아래 소제목까지 이어 받기 좋음 | https://fonts.google.com/specimen/Noto+Serif+KR |
| 함렛 Hahmlet | 소제목 · 본문 명조 | OFL [열람] | O | 있음 · **wght 가변(100–900)** | 1940년대 한국 영화 「햄릿」 포스터 레터링에서 출발한 복각, 한영 병기 권장(Google Fonts 설명 [열람]). 옛 포스터 결이 빅토리아 · 1940년대 복고와 통함. 날카롭고 붓맛은 적음 | https://github.com/hyper-type/hahmlet |
| 고운바탕 Gowun Batang | 긴 본문 · 대사 | OFL [열람] | O | 있음 · 2굵기 | 부드럽고 따뜻한 바탕. 실버니아의 붓 끝과 결이 가장 순함. 굵기가 적어 제목 위계는 실버니아/함렛이 맡음 | https://fonts.google.com/specimen/Gowun+Batang |
| 마루 부리 MaruBuri | 본문 · 소제목 | OFL 1.1 [검색 요약만](네이버 원문 [막힘]) | O | 없음 · 5굵기 | 획이 단순한 현대 명조. 차분한 본문용. 「모바일 앱 탑재 별도 허락」 문구는 공유마당 일반 안내이지 마루 부리 조건이 아님 | https://www.sandollcloud.com/free-font/16193/Maru-Buri |
| 나눔명조 | 본문 명조(기존 카탈로그) | OFL [열람] | O | 있음 · 3굵기 | 무난하나 오래된 화면 인상. 보조 | https://fonts.google.com/specimen/Nanum+Myeongjo |
| 리디바탕 | 긴 본문 | OFL 1.1 표기 [검색 요약만] | O | 없음 · 1굵기 | 전자책 본문용. 굵기 하나라 위계 부족 | https://www.sandollcloud.com/free-font/857/RIDIBatang |
| 송명 Song Myung | 짧은 제목 · 인용 | OFL [열람] | O. 라틴은 **Source Serif 4 기반으로 포함**(Google Fonts 설명 [열람]; subsets 표기는 korean뿐) | 있음 · 1굵기 | 제목용 명조(제작 JIKJI). 붓맛 · 무게는 기억에 의존한 판단 [추론, 육안 비교 안 함]. 본문엔 무거움 | https://fonts.google.com/specimen/Song+Myung |
| 교보손글씨 | (손글씨 메모) | 독자 조건: 임베딩 가능 표기지만 **재배포 · 수정 금지** [검색 요약만] | O | 없음 | **앱 번들 부적합**(파일 동봉 = 재배포 충돌). 제외 | https://www.sandollcloud.com/font/21903/Kyobo-Handwriting-2024-psw |

### 3.2 라틴 빅토리아풍 디스플레이 · 본문 (모두 한글 없음)
| 이름 | 용도 | 라이선스 · Google Fonts · 축 [열람] | 시대감 · 어울림 [추론] |
| --- | --- | --- | --- |
| **Libre Baskerville** | 라틴 소제목 · 본문 | OFL · 있음 · wght | 실버니아 라틴이 Baskerville 계열 → **가장 직접적인 짝** |
| Libre Caslon Text / Display | 본문 / 큰 제목 | OFL · 있음 · Text wght, Display 단일 | 캐슬런 부활(1840년대 영국)은 빅토리아 서적의 정통. 장식 없는 고급감 |
| EB Garamond | 본문 · 작은 대문자 | OFL · 있음 · wght | 조용하고 문학적. 빅토리아보다 이른 시대 |
| Old Standard TT | 본문 · 표 | OFL · 있음 · 3파일 | 19세기 「모던」 본문체 재현 — 시대 고증 가장 정확 |
| Bodoni Moda | 큰 제목 · 숫자 | OFL · 있음 · **opsz + wght** | 디도네 고대비. 금속 · 각인 느낌. 작은 크기엔 opsz로 보정 |
| Playfair Display | 큰 제목 | OFL · 있음 · wght | 트랜지셔널~디도네 사이 고대비. 범용 「빅토리아풍」 |
| Abril Fatface | 포스터 숫자 · 표지 | OFL · 있음 · 단일 | 팻 페이스(19세기 광고 활자). 한 화면 한 번만 |
| Rye | 간판 · 현상수배 포스터 장식 | OFL · 있음 · 단일 | 투스칸(서부 · 서커스). 과하면 장난감 느낌 → 디자인 절제 원칙상 **배지 한두 개만** |
| IM Fell English / DW Pica / French Canon / Great Primer / Double Pica | 인용 · 고문서 · 단서 카드 | OFL · 있음 · 각 2파일(정체 · 이탤릭) | 17세기 활자 복각, 거친 잉크 번짐 → 「고문서 · 증거물」 표현 |
| Cormorant / Cormorant Garamond | 우아한 제목 | OFL · 있음 · wght | 날렵한 고대비. 큰 크기 전용 |
| Spectral | 화면용 본문 | OFL · 있음 · 14파일 | 화면 가독 우선 세리프. 시대감 약함 |
| Fraunces | 장식 제목 | OFL · 있음 · **opsz · wght · SOFT · WONK** | 「옛 스타일 소프트 세리프」. 빅토리아보다 1900년대 초 광고 |
| Cinzel / Cinzel Decorative | 대문자 라벨 · 태그 | OFL · 있음 · Cinzel wght / Decorative 3굵기 | 로마 비문체(시대 고증 X). 공식 사이트 CSS에 Cinzel Decorative가 **선언**되어 있음(적용 위치 미확인, 2.1) |
| UnifrakturMaguntia | 머리글자 장식 1자 | OFL · 있음 · 단일 | 블랙레터. 고딕 리바이벌 맛. 단어 이상 쓰면 읽기 어려움 |
| Source Serif 4 | 숫자 · 표 보조 | OFL · 있음 · opsz · wght | 공식 사이트 본명조(Source Han Serif)의 라틴 뿌리 |

### 3.3 장식 딩뱃
| 이름 | 상태 | 판단 |
| --- | --- | --- |
| IM Fell Flowers 1 · 2 | Google Fonts **없음**(METADATA 404) [열람]. Font Squirrel은 OFL로, CTAN README는 「수정 금지 · 사용 시 통지」 조건으로 설명 — **출처끼리 충돌** [검색 요약만] | 라이선스 확정 전엔 번들 보류. 대신 **직접 그린 SVG 괘선 · 플러롱**(데이터 플러그인으로 교체 가능) |
| 「Fleurons」류 | 단일 신뢰 출처 미확인 | 보류 |
| 유니코드 ❦ ❧ ✦ ⁂ | 프리텐다드 · 실버니아 모두 없음(4절 확인) | 글꼴 의존 대신 SVG |

출처: https://www.fontsquirrel.com/fonts/im-fell-flowers-2 , https://ctan.org/pkg/imfellflowers

### 3.4 추천 조합 [제안]
1. **「서고」(기본 추천)** — 제목: 실버니아(시안 전용) → 앱은 대체 제목체(4절) / 소제목 · 본문 명조: **본명조(Noto Serif KR)** / UI: **프리텐다드** / 라틴: **Libre Baskerville**(소제목) + **Libre Caslon Display**(큰 영문 제목). 근거: 기존 앱 카탈로그(프리텐다드 · 본명조) 유지 + 실버니아 라틴의 Baskerville 결. 모두 OFL [열람].
2. **「단서판」** — 제목 · 소제목: **함렛**(가변 wght로 한 파일) / 본문: **고운바탕** / UI: 프리텐다드 / 라틴 라벨: **Cinzel**(넓은 자간 대문자. 공식 사이트 CSS에 선언된 것은 참고 정도) / 증거 카드 인용: **IM Fell English**. 한영 병기와 고문서 질감에 강함.
3. **「리액터」(금속 · 계기판)** — 제목: 송명(한글) + **Bodoni Moda**(라틴 · 숫자, opsz) / 본문: **고운바탕**(마루 부리는 네이버 원문 확인 후 교체 후보) / UI: 프리텐다드(숫자 표는 tabular) / 표지 숫자 하나: Abril Fatface. 계기 · 수치가 많은 화면용.

---

## 4. 실버니아 제목체 대체(앱에 넣을 수 있는 한글 제목체)

| 이름 | 성격 | 라이선스 | 판단 | 출처 |
| --- | --- | --- | --- | --- |
| **송명 Song Myung** | 제목용 명조(성격 묘사는 기억 의존 [추론]) | OFL [열람] · Google Fonts | **1순위(잠정).** 실버니아와 가까운 「제목 명조」로 판단. 라틴은 Source Serif 4 기반 포함 — 실버니아의 Baskerville 결과 다르면 Libre Baskerville로 병기 | https://fonts.google.com/specimen/Song+Myung |
| **함렛 Hahmlet** | 1940년대 영화 포스터 레터링 복각, 가변 굵기, 라틴 포함 [열람] | OFL [열람] · Google Fonts | **2순위(잠정).** 「옛 포스터 제목」이라는 출발점이 실버니아 용도와 가장 닮음. 굵기 · 한영 통일이 쉬움. Bold~Black을 제목에 | https://github.com/hyper-type/hahmlet |
| **본명조 Heavy · Black** | 표준 명조의 굵은 웨이트 | OFL [열람] | **3순위.** 이미 앱 카탈로그에 있어 추가 비용 없음. 개성은 약함 | https://github.com/adobe-fonts/source-han-serif |
| 국립박물관문화재단 클래식체 | 부리(세리프), 3굵기, 한 · 영 | 독자 조건: 무료 · 상업 가능 · **수정 금지(배포된 모양 그대로)** [검색 요약만] | 성격은 좋지만 **서브셋 = 수정**에 걸릴 수 있음. 통째로 넣으면 용량 큼. 재단 확인 후 | https://www.sandollcloud.com/free-font/16062/MuseumClassic |
| KoPub World 바탕 | 표준 바탕 | 독자 조건: 임베딩 가능, **사전 승인 없는 수정 금지** [검색 요약만] | 같은 서브셋 문제. 개성 약함 | https://www.sandollcloud.com/free-font/15811/KoPubWorldBatang |
| 조선일보명조 | 획 단순화한 현대 명조 | 조선일보 전용서체 9종 조건(무료 · 배포 허용 · 수정 판매 금지)에 **이 글꼴이 포함되는지 미확인** [검색 요약만] | 보류 | https://www.sandollcloud.com/free-font/16248/ChosunilboNM |
| 이롭게 바탕 | 바탕 본문 | OFL 표기(산돌구름) vs 재배포 불가 표기(2017 자료) **충돌** [검색 요약만] | 제작자 페이지 확인 전 보류 | https://www.sandollcloud.com/free-font/707/Iropke-Batang-OTF-Medium |
| 고운바탕 · 마루 부리 | 본문 바탕 | OFL | 제목체로는 힘이 약함 → 본문용 | 3.1 참조 |
| 정선동강 | **민부리(산스)** [열람, 산돌구름 분류] | 무료 · 상업 가능 | **제외**(명조 대체 아님) | https://www.sandollcloud.com/free-font/16235/JS-Dongkang |
| HS 새마을 · 봄바람 등 HS 계열 | 산스 · 손글씨 계열 [검색 요약만] | 대체로 무료 · 임베딩 가능, 버전별 상이 | **제외**(성격 불일치) | https://www.sandollcloud.com/free-font/16925/HSSaemaul |
| 한국기계연구원체(KIMM) | 분류 미확인 | OFL 표기 vs 공공누리 1유형 표기 [검색 요약만] | **제외**(명조 계열 근거 없음) | https://www.sandollcloud.com/font/17917/KIMM-TTF |

산돌구름 요약은 모두 같은 단서를 단다: 조건은 바뀔 수 있으니 저작권자 원문을 확인하라.

**순위는 라이선스 · 자료 설명 기준이며 실버니아와 나란히 놓고 육안 비교하지 않았다.** 시안에서 같은 문구(예: 「잿더미 신데렐라」)를 세 글꼴로 조판해 고른다.

**[제안] 운영 방식**: 앱의 글꼴 프리셋(데이터 플러그인)에 `title` 역할을 두고 기본값을 **송명**으로, 사용자가 실버니아를 자기 기기에 설치했더라도 앱이 시스템 글꼴을 고를 수는 없으므로(안드로이드 앱은 사용자 설치 글꼴을 일반적으로 못 읽음 [추론]) **실버니아는 시안 전용**으로 둔다.

---

## 5. 조판 규칙 제안 — 빅토리아 조판을 한글 UI로 [제안]

### 5.1 참고한 원칙 [검색 요약만 / 열람]
- 빅토리아 표제지는 글자가 빽빽하고 크기 · 서체를 많이 섞었다(Victorian typography 블로그 요약). 20세기 초 지침서는 대문자 표제 줄의 **글자 · 낱말 · 줄 사이 간격**을 핵심 기술로 다루고, 괘선을 「강한 문장부호」로, 넓은 줄 간격만으로도 구획이 된다고 본다. 장식 머리글자 하나가 수수한 지면의 유일한 장식일 때가 많다.
  - Bartels, *The Art of Spacing*(1926) https://www.gwern.net/doc/design/typography/1926-bartels-theartofspacing.pdf
  - Gress, *The Art & Practice of Typography* https://gutenberg.org/files/54476/old/54476-h/54476-h.htm
  - Plomer, *English Printers' Ornaments* https://gutenberg.org/cache/epub/70528/pg70528-images.html
- **디자인 절제(브리프 0절)와 충돌 주의**: 빅토리아 「빽빽함 · 여러 서체 섞기」는 가져오지 않는다. 가져올 것은 ① 넓은 자간 대문자 라틴 라벨, ② 가는 괘선 · 이중 괘선, ③ 머리글자 한 자, ④ 숫자 체계 — 네 가지만.

### 5.2 크기 스케일 (Compose `sp`, 폴드8 펼친 화면 기준)
비율 1.25(장3도) 위주, 제목 단계만 1.333. 실버니아/송명 제목은 획이 굵고 받침이 커서 **같은 크기의 고딕보다 1단계 작게** 써도 무게가 맞다 [추론].

| 역할 | 글꼴(조합 1 기준) | 크기 | 행간 | 자간 |
| --- | --- | --- | --- | --- |
| 표지 제목(한 화면 하나) | 제목체 | 40 (커버 화면 32) | 1.15 | −1% |
| 화면 제목 | 제목체 | 30 | 1.2 | −0.5% |
| 라틴 표제 라벨(병기) | Libre Caslon **Text** 대문자(작은 크기라 Display 아님) | 11–12 | 1.0 | **+12–18%** |
| 소제목 | 본명조 SemiBold | 20 | 1.35 | 0 |
| 본문(장면 · 위키) | 본명조 Regular / 고운바탕 | 16–17 | **1.7** | 0 |
| UI 본문 · 버튼 | 프리텐다드 Medium | 14–15 | 1.45 | 0 |
| 캡션 · 메타 | 프리텐다드 | 12 | 1.4 | +1% |
| 각주형 라틴 작은 대문자 | EB Garamond `smcp` 또는 대문자 축소 | 11 | 1.3 | +8% |

- 한글 명조 큰 제목은 **음(−)의 자간을 조금**(받침이 큰 글꼴일수록 −0.5~−1.5%), 한글은 절대 +자간 대문자 효과를 흉내 내지 않는다(낱자가 흩어져 보임) [추론].
- 라틴 대문자 라벨만 넓은 자간. 한글 제목 **위**에 라틴 라벨을 작게 얹는 「영문 꼬리표 + 한글 제목」 병기를 기본으로: 예) `CASE FILE · No. III` 위, 그 아래 「잿더미 신데렐라」.
- 줄 길이: 본문 한글 32–40자(펼친 화면 2분할 상세 영역 기준).

### 5.3 숫자
- **장 · 권 · 막 번호**: 로마 숫자(Ⅰ Ⅱ Ⅲ). 단 실버니아 · 프리텐다드에 로마 숫자 전용 글리프(U+2160~)가 없음(실버니아는 확인, 6절) → **라틴 대문자 I V X로 조판**(Libre Caslon 등)하고, 스크린 리더용 `contentDescription`은 아라비아 숫자로.
- **본문 속 숫자**: 오래된 스타일 숫자(`onum`)가 빅토리아 책 느낌을 낸다. 단 19세기 「모던」 본문체는 오히려 라이닝 숫자가 흔했다 [추론, 일반 지식] → 조합 1은 `onum`, 조합 3(계기판)은 라이닝 + 표 숫자(`tnum`).
- 각 글꼴의 `onum` · `smcp` · `tnum` 지원은 **이번에 확인하지 않음** — 시안 단계에서 글꼴별로 시험. Compose는 `TextStyle(fontFeatureSettings = "onum")`으로 켠다.
- 번호 표기 「No.」 — `№`(U+2116)은 실버니아 · 프리텐다드에 없음 → `No.`를 작은 대문자로.

### 5.4 괘선 · 장식
- 괘선 굵기 = 본문 획 굵기 기준: 머리카락 선 0.5dp, 기본 1dp, **이중 괘선**(1dp + 간격 2dp + 0.5dp)은 장(章) 경계에만.
- 괘선과 글자 비율: 라벨 위아래 괘선 간격 = 라벨 크기의 0.6배. 가운데 플러롱(SVG)은 라벨 x높이와 같은 높이.
- 장식 머리글자: 장 첫 단락 첫 글자 하나만, 3줄 드롭캡. 한글은 드롭캡 대신 **첫 낱말을 제목체로** 바꾸는 쪽이 자연스럽다 [제안].

---

## 6. 실버니아에 없는 글리프와 대체 규칙

### 6.1 확인 결과 [열람 — 사용자가 준 파일의 cmap을 로컬에서 읽음, 파일은 저장소에 넣지 않음]
- 총 11,333 코드포인트. ASCII 95 + 한글 11,172 + 호환 낱자 51 + 기타.
- **있음**: `… — – ‘ ’ “ ” 「 」 ☆ ★ ♡ ♥ × ÷ ~`
- **없음**: `·`(가운뎃점) `‧ •` `『 』 〈 〉 《 》 【 】 〔 〕` `※` `○ ● ◆ ◇ ■ □ ▲ △` 화살표 `→ ← ↑ ↓` 전각 `！？，．：；（）［］～` 로마 숫자 `Ⅰ–Ⅹ` 원문자 `①` `№ ℃ ° ′ ″ § ¶ † ‡` 플러롱 `❦ ❧ ✦ ⁂` 통화 `₩ € £ ¥` `© ® ™`
- 메트릭: UPM 1000, typoAscender 930 / Descender −170. OS/2 xHeight · CapHeight 값 0(미기재) → 라틴 짝 맞춤은 눈으로.

### 6.2 대체 규칙 [제안]
| 없는 문자 | 대체 |
| --- | --- |
| `·` 가운뎃점 | 제목 안에서는 **반각 공백 + 짝 글꼴(본명조)의 ·** 로 한 글자만 글꼴 교체(AnnotatedString `SpanStyle(fontFamily=…)`). 불가하면 `‧`도 없으므로 **공백으로 대체** |
| `『 』` | 있는 `「 」`로 바꾸거나, 짝 글꼴로 교체 |
| `〈 〉 《 》` | 짝 글꼴 교체 |
| 로마 숫자 `Ⅰ…` | 라틴 대문자 `I V X` |
| `№` | `No.` |
| 화살표 · 도형 | 아이콘(SVG)으로, 글자 아님 |
| 전각 문장부호 | 반각 ASCII로 정규화 |

- **Compose 주의 [추론, 시험 필요]**: 커스텀 `FontFamily` 하나에 없는 글리프는 시스템 글꼴로 떨어질 수 있지만 어느 글꼴로 갈지는 보장되지 않는다. 후보 두 가지 — ① 안드로이드 `Typeface.CustomFallbackBuilder`(API 29+)로 「제목체 → 본명조」 대체 순서를 만든 뒤 Compose `FontFamily(typeface)`로 감싸기, ② 「제목 문자열의 없는 문자를 짝 글꼴 Span으로 감싸는」 명시적 대체 함수. 어느 쪽이든 실기기 시험 필요. 웹 시안은 `font-family: "Silvernia Display", "Song Myung", "Noto Serif KR", serif`의 글자 단위 폴백으로 충분하다.
- 같은 규칙은 대체 제목체(송명 — 라틴 없음)에도 필요: 송명 제목 속 영문 · 숫자는 Libre Baskerville로 떨어지게.

---

## 7. 남은 일 · 미확인
- 게임 안 UI · 로고 · 한국어판 자막 서체(영상 · 스크린샷 확인 필요 — 이 조사는 웹 글과 공식 사이트 CSS만 봄).
- 실버니아 제작자 연락 수단(현재 없음).
- 마루 부리 네이버 원문 [막힘], 이롭게 바탕 · 조선일보명조 · IM Fell Flowers 원문 조건.
- 후보 라틴 글꼴의 `onum` · `smcp` · `tnum` 실제 지원.
- 송명 · 함렛의 APK 서브셋 용량(한글 2,350자 / 11,172자 기준) 측정.
- 대체 제목체 3종을 실버니아와 나란히 조판해 육안 비교(순위는 잠정).
- 공식 사이트 기본 모드에서 제목 · 메뉴 선택자가 실제로 쓰는 글꼴(`med` · `bold` 정의 위치), Cinzel Decorative 적용 위치.

## 출처 목록
- 실버니아 서고: https://silvernia.dev/ · https://silvernia.dev/font/ · https://silvernia.dev/en/font/ · https://silvernia.dev/fonts/SilverniaDisplay-LICENSE.txt · https://silvernia.dev/glossary/ [열람]
- 실버 팰리스 공식 사이트: https://silverpalace.elementagames.com/ (번들 CSS · JS의 `@font-face`) [열람]
- Google Fonts 저장소 메타데이터: https://github.com/google/fonts/tree/main/ofl (hahmlet, gowunbatang, songmyung, nanummyeongjo, notoserifkr, notosanskr, playfairdisplay, cormorant, cormorantgaramond, imfell*, oldstandardtt, librecaslontext, librecaslondisplay, abrilfatface, rye, cinzel, cinzeldecorative, bodonimoda, librebaskerville, spectral, fraunces, ebgaramond, unifrakturmaguntia, sourceserif4) [열람]
- Pretendard LICENSE: https://github.com/orioncactus/pretendard [열람]
- 송명 · 함렛 설명: Google Fonts 저장소 `ofl/songmyung/DESCRIPTION.en_us.html`, `ofl/hahmlet/DESCRIPTION.en_us.html` [열람]
- 산돌구름 무료 글꼴 라이선스 요약(마루 부리 · 리디바탕 · 조선일보명조 · KoPub · 박물관 클래식 · 이롭게 바탕 · 정선동강 · HS · KIMM · 교보손글씨) — 각 행의 링크 [검색 요약만, 정선동강 · 박물관 클래식은 열람]
- IM Fell Flowers: Font Squirrel · CTAN (위 3.3) [검색 요약만]
- 조판 문헌: Bartels 1926, Gress, Plomer (위 5.1) [검색 요약만]
- Noisy Pixel 프리뷰 [열람]
