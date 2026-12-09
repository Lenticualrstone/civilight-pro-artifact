# 배경 블러 · 서리유리 · 액체 크롬 · 밀랍 봉인 조사 (탐정 모션 시안 3판용)

- 작성: 2026-12-09 · 시안 [`design/detective-motion/`](../design/detective-motion/) 의 새 절 「(가) 배경 블러 · 초점」 · 「(나) 서리유리 면」 · 「액체 은 모핑」 · 「밀랍 봉인」
- 요청(사용자, 2026-12-09): 「프로스트 블러효과를 활용해도 되지 않던가? 약간 블러/포커싱처리되는게 꽤 있었던걸로 기억하는데」, 「액체 은 모핑, 밀랍 봉인 + 광택…은 엉성하다」, 「밀랍봉인은 관련 자료를 더 찾아보고」, 「규칙을 무시한 것도 만들어서 (규칙 예외)라고만 알려줘」.
- 표기: **[열람]** = 페이지를 직접 열어 읽음 · **[화면 열람]** = 브라우저 화면으로 봄(저장 안 함) · **[검색 요약만]** = 열지 못하고 검색 결과만 봄 · **[막힘]** = 403/429 등.
- 이미지는 **내려받거나 아티팩트에 올리지 않았다.** 아래는 URL만. 참고 이미지를 올릴지는 사용자 확인 뒤.
- 「기법만 참고」 원칙: 수식 · 알고리즘(smin, 프레넬, 박막 간섭, 높이맵 조명)은 이해한 뒤 새로 썼다. 비상업 라이선스(Shadertoy 기본값 CC BY-NC-SA 3.0, LearnOpenGL CC BY-NC 4.0) 코드는 옮기지 않았다. 코드 조각을 그대로 쓴 곳은 IQ의 MIT 조각(smin · 사면체 법선) 수준의 몇 줄뿐이며 출처를 셰이더 주석에 남겼다.

## 1. 《실버 팰리스》의 블러 · 초점 — 확인한 것과 못 찾은 것

| 출처 | 상태 | 본 것 |
| --- | --- | --- |
| 電撃オンライン 프리뷰 방송 정리 — https://dengekionline.com/article/202612/96302 | 열람 | 사진(카메라) 모드에서 초점거리 · 조리개 · **피사계 심도** 조절. UI 블러 언급 없음 |
| 공식 사이트 — https://silverpalace.elementagames.com/en-us | 열람 · 화면 열람 | 문구 거의 없음. 이번 방문(데스크톱 · 모바일 폭)에서는 검은 화면 가운데 작은 은청색 말 로고 + 「NOW LOADING」 → 2–3초 뒤 남보라 키 비주얼. **기존 조사 I6의 「액체 은이 초상으로 맺히는 인트로」는 이번에 다시 보지 못했다**(첫 방문에만 나오는 연출인지, 바뀐 것인지 확인 못 함 — `silver-palace-ui.md` I6 옆에 기록) |
| Epic 스토어 한국어 — https://store.epicgames.com/p/silver-palace-9c18fb?lang=ko | 화면 열람 | 특징 글에 블러 · 피사계 심도 · 반투명 패널 언급 없음. 기존 조사 K1에서 본 「어두운 반투명 대화 선택지 막대」가 유일한 반투명 단서(블러 여부는 정지 이미지로 판단 불가) |
| Game8 先行プレイ — https://game8.jp/articles/569430 · https://game8.jp/articles/569938 | 열람 | 捜査ボード · マインド・パレス · 注視モード 기능 설명만, 시각 묘사 없음 |
| 腾讯新闻 · 游戏智库 — https://news.qq.com/rain/a/20260723A0B43A00 | 열람 | UI가 콘솔 게임 논리에 가깝다는 평, 단서판 관련 단서 하이라이트. 블러 언급 없음 |
| Simulation Daily · Pocket Gamer · Kaiden.gg 프리뷰 | 열람 | 전투 UI · 비주얼 칭찬. 블러 언급 없음 |
| The Games Wiki investigation-system · evidence-board | 막힘(429) | 팬 위키(비공식, 베타 기준) |
| Inven Global · 17173 · TapTap · 4Gamer | 검색 요약만 | 블러 관련 내용 못 찾음 |

**정리:** 글 자료에서 확인된 블러는 **사진 모드의 피사계 심도 하나뿐**이다. 대화 · 메뉴 · 사고 공간 · 단서판 · 주시 모드에서 뒤가 흐려지는지는 **찾지 못했다.** 기사들이 UI 생김새를 거의 묘사하지 않으므로 「블러가 없다」는 증거도 아니다 — **사용자의 기억은 반증되지 않았고, 공식 영상(예: 프리뷰 방송 https://www.youtube.com/watch?v=HzGn6Ywz0Sk )을 직접 봐야 판단할 수 있다.** UE5 게임은 엔진의 Background Blur 위젯(아래 3절)으로 메뉴 뒤 블러를 흔히 깔기 때문에 있을 법은 하지만, 추측이다.

## 2. 공식 문서 — 블러 · 스크림 · 머티리얼

| 출처 | 상태 | 핵심 수치 · 문구 |
| --- | --- | --- |
| Android `RenderEffect` — https://developer.android.com/reference/android/graphics/RenderEffect | 열람 | `createBlurEffect(radiusX, radiusY, [input,] TileMode)` (API 31) |
| Compose `Modifier.blur` — https://developer.android.com/reference/kotlin/androidx/compose/ui/draw/blur.modifier | 열람 | 「Attempts to use this Modifier on older Android versions will be ignored.」 균일 반경 = API 31+, 위치마다 다른 반경 = API 33+. 결과는 콘텐츠 경계로 잘림(`BlurredEdgeTreatment`) |
| AOSP 창 블러 — https://source.android.com/docs/core/display/window-blurs | 열람 | `FLAG_BLUR_BEHIND` + `setBlurBehindRadius` / `setBackgroundBlurRadius`. **권장 반경: 피사계 심도 느낌 ≈ 20px, 서리유리 ≈ 80px, 150px 초과 피함.** 기기 속성 `ro.surface_flinger.supports_background_blur`, 실행 중 `isCrossWindowBlurEnabled` + 리스너. **배터리 절약 · 일부 영상 재생 · 개발자 옵션에서 꺼짐.** 꺼졌을 때 예제: 배경 알파 170 → 255, dim 0.1 → 0.4 |
| Material 3 스크림 토큰 — https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ScrimTokens.kt (Apache-2.0) | 열람 | `ScrimTokens.ContainerOpacity = 0.32f`, 색 = `ColorSchemeKeyTokens.Scrim` |
| MDC Android BottomSheet — https://github.com/material-components/material-components-android/blob/master/docs/components/BottomSheet.md | 열람 | 모달 시트는 스크림 위 + 그림자. 블러 언급 없음 |
| m3.material.io 시트 · 대화상자 | 막힘(제목만) | M3가 블러를 권하는지 확인 못 함 |
| Apple HIG Materials — https://developer.apple.com/design/human-interface-guidelines/materials | 열람 | ultraThin · thin · regular · thick. 얇을수록 뒤 맥락이 보이고 대비가 떨어짐 — thin · ultraThin 위 quaternary 글자 피함. Liquid Glass Clear는 밝은 배경 위에 35% 어두운 층 |
| Apple HIG Sheets — https://developer.apple.com/design/human-interface-guidelines/sheets | 열람 | macOS · iPadOS · visionOS 시트는 뒤를 **어둡게**, watchOS만 흐리게 + 채도 낮춤 |
| Fluent Acrylic — https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic | 열람 | 배경 → 블러 → exclusion 혼합 → 틴트 → 노이즈. **투명 효과 끔 · 배터리 절약 · 저사양 · 고대비면 단색 대체.** 강조색 글자를 아크릴 위에 올리지 말 것 |
| WCAG 2.2 1.4.3 — https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html | 열람 | 본문 4.5:1, 큰 글자 3:1(18pt 또는 굵은 14pt). 배경 이미지 위 대비 부족 = 실패 F83. 반투명 배경은 「가장 나쁜 뒤 색」 기준으로 재야 함 |

## 3. 게임 · 앱 사례 · 초점 이동

| 대상 | 상태 | 본 것 |
| --- | --- | --- |
| Unreal Background Blur 위젯 — https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-background-blur-widget-in-unreal-engine | 열람 | 일시정지 메뉴 뒤 가우시안 블러, 저사양용 대체 브러시. (실버 팰리스가 쓴다는 증거는 아님) |
| 페르소나 5 · 역전재판 · Disco Elysium · Golden Idol · Obra Dinn · 단간론파 | 검색 요약만 | UI 블러 · 피사계 심도 근거 **못 찾음** |
| Sherlock Holmes Chapter One — https://www.gamepressure.com/sherlock-holmes-chapter-one/mind-palace/z2f192 | 검색 요약만 | 마인드 팰리스: 고른 단서 회색 배경, 틀린 짝 빨강. 블러 확인 못 함 |
| 원신 사진 모드 — https://www.hoyolab.com/article/11685983 | 검색 요약만(팬 글) | 사진 모드 배경 블러. 메뉴 UI 블러 아님 |
| Smashing Magazine 「Shadows and blur effects in UI」 — https://smashingmagazine.com/2017/02/shadows-blur-effects-user-interface-design | 열람 | iOS 제어 센터 · Yahoo Weather: 블러로 뒤 맥락 유지. 성능 · 배터리 · 가독성 비용 주의 |
| Webflow 「Rack focus interaction」 — https://university.webflow.com/videos/rack-focus-interaction | 열람 | 스크롤로 세 층 블러를 엇갈려 바꿈(배경 0→20px, 앞 20→0px) = 초점 이동 |
| Framer Rack Focus Scroll — https://framer.com/marketplace/components/rack-focus-scroll/ | 검색 요약만 | 하나만 선명, 나머지 흐림 |

### 시안에 쓴 값 (가 · 배경 블러 · 초점)
- 블러 반경 **16dp**(AOSP 「피사계 심도 ≈ 20px」보다 조금 약하게 — 종이가 비쳐 보이는 정도), 스크림 **먹 32%**(M3 `ScrimTokens` 0.32), 앞 면 = 불투명 `surface`.
- API 31 미만 · 배터리 절약 · 교차 창 블러 꺼짐: 흐림 없이 스크림만 **먹 40%**(AOSP 예제의 dim 0.1 → 0.4 대체를 따름).
- 동작 줄이기: 흐림 반경은 바로 끝 값, 스크림 · 면은 150ms 페이드.

### 서리유리(나)에서 생기는 대비 문제
- 반투명 면의 글자 대비는 뒤 화면 색이 바뀔 때마다 달라진다(WCAG는 가장 나쁜 뒤 색 기준). 시안의 수치는 생성기 `gen/focus.py`가 토큰 색을 알파 합성해 계산한다 — README 「서리유리 대비」 표.

## 4. 액체 크롬 · 수은 렌더링

| 출처 | 라이선스 | 상태 | 쓴 것 |
| --- | --- | --- | --- |
| Inigo Quilez 글 목록 — https://iquilezles.org/articles/ | 기술 코드 조각 **MIT**(목록 페이지 명시), 셰이더 작품은 별도 | 열람 | 아래 글들의 조각 사용 조건 |
| smooth minimum — https://iquilezles.org/articles/smin/ | 위와 같음 | 열람 | 2차 다항식 smin — 수은 방울이 붙고 떨어짐 |
| 거리 함수 — https://iquilezles.org/articles/distfunctions/ · 2D — https://iquilezles.org/articles/distfunctions2d/ | 위와 같음 | 열람 | 원환(torus) · 캡슐 · 돌출(extrusion) — 돋보기 · 마크 모양 |
| SDF 법선 — https://iquilezles.org/articles/normalsSDF/ | 위와 같음 | 열람 | 사면체 법선(4회 평가) |
| 색 팔레트 — https://iquilezles.org/articles/palettes/ | 위와 같음 | 열람 | `a + b·cos(2π(c·t + d))` 박막 무지개 근사 |
| Schlick 근사 — https://en.wikipedia.org/wiki/Schlick%27s_approximation | 수식(저작권 대상 아님) | 열람 | `F = F0 + (1−F0)(1−cosθ)^5` |
| Belcour & Barla 2017 박막 간섭 — https://belcour.github.io/blog/research/publication/2017/05/01/brdf-thin-film.html | 논문(부록 코드 라이선스 표기 없음 → 코드 안 씀) | 열람 | 광로차로 색이 도는 원리만 |
| Alan Zucconi 「The mathematics of thin-film interference」 — https://www.alanzucconi.com/2017/07/25/the-mathematics-of-thin-film-interference/ | 표기 없음(크레딧 시 사용 가능) | 열람 | OPD = 2·d·n·cosθ |
| Evan Wallace 커스틱 — https://medium.com/@evanwallace/rendering-realtime-caustics-in-webgl-2a99a29a0b2c | 글 | 검색 요약만 | 굴절 빛 면적 변화 = 밝기. 시안은 바닥에 비친 밝은 무늬를 근사로만 |
| three.js (marching cubes 메타볼 예제) — https://github.com/mrdoob/three.js | MIT | 열람 | 라이브러리는 쓰지 않음(단일 파일 · 외부 스크립트 없음) |
| Codrops 메타볼 튜토리얼 — https://tympanus.net/codrops/2025/06/09/how-to-create-interactive-droplet-like-metaballs-with-three-js-and-glsl/ · 라이선스 https://tympanus.net/codrops/licensing/ | 데모 MIT(글 재게시 금지) | 열람 | `pow(col, k)`로 하이라이트를 날카롭게 하는 요령 |
| Shadertoy 약관 — https://www.shadertoy.com/terms | 기본 **CC BY-NC-SA 3.0** | 막힘(403) · 2차 출처 https://godotshaders.com/license/ | 코드 옮기지 않음 |
| evanw/font-texture-generator — https://github.com/evanw/font-texture-generator | CC0 | 열람 | 글자 거리장(JFA) — 이번 판에서는 쓰지 않음(남은 일) |
| AIGA Eye on Design 「liquid metal」 — https://eyeondesign.aiga.org/the-futuristic-gleam-of-liquid-metal-is-everywhere-right-now-heres-why/ | 글 | 열람 | chrometype · 흐르는 금속 미감 |
| daisyUI trends 「Chrome / liquid metal」 — https://trends.daisyui.com/trend/chrome-liquid-metal/ | 글 | 열람 | 어두운 바탕 + 거울 금속 + 강한 정반사, 기술 문구는 절제된 글자, 강조색 하나 |
| MDN WebGL best practices — https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices | CC BY-SA | 열람 | 내부 버퍼만 줄여 그림, `webglcontextlost` 처리, 정밀도 분기 |
| Chromium 활성 컨텍스트 한도 — https://codereview.chromium.org/2735063006 | — | 검색 요약만 | Android 8개 → 시안은 **WebGL 컨텍스트 하나**를 두 무대가 나눠 씀 |

「Y3K」는 공신력 있는 정의를 찾지 못했다(블로그 수준 용어). 사용자가 붙인 문구는 질감 · 조명의 기준으로만 쓴다.

## 5. 밀랍 봉인

### 5.1 물리 · 제작 과정
| 출처 | 권리 | 상태 | 확인한 내용 |
| --- | --- | --- | --- |
| Wikipedia 「Sealing wax」 — https://en.wikipedia.org/wiki/Sealing_wax | CC BY-SA | 열람 | 중세: 밀랍 + 베네치아 테레빈유, 붉은색 = 버밀리언. 16세기 뒤: 셸락 · 테레빈유 · 수지 · 백악 · 안료. 인장은 밀랍이 따뜻할 때 뗌. 우편용 유연 밀랍은 따로. 1866년 무렵 금(운모) · 파랑(스몰트) · 검정(램프블랙) 밀랍 |
| Artisaire 제작 안내 — https://artisaire.com/pages/making-guide | 업체 | 열람 | 알갱이 1–2개 30–60초 녹임 → 인장보다 조금 넓게 원을 그리며 부음(**붓는 모양 = 가장자리**) → 차게 한 인장을 수평으로 5–10초 → 당겨 보고 붙으면 더 기다림 |
| Letter Seals FAQ — https://www.letterseals.com/pages/faqs | 업체 | 열람 | 유연 밀랍은 휘고 잘 안 깨짐, 전통 밀랍은 단단해 열 때 갈라짐. 금속 · 펄 밀랍은 문양 깊이에 따라 빛을 다르게 받음 |
| Nostalgic Impressions FAQ — https://nostalgicimpressions.com/pages/sealing-wax-faq | 업체 | 열람 | 전통 밀랍 = 완전히 깨지고 광택 높음. 글루건 밀랍 = 파라핀 + 안료, 탄성 · 끈적 |
| Surrey History Centre 봉인 보존 — https://www.surreycc.gov.uk/culture-and-leisure/history-centre/depositors/conservation/seals | 지방 문서보관소 | 열람 | 밀랍 → 밀랍 + 수지 → 셸락. 붙인 봉인은 갈라지고 부서지기 쉬움 |
| 미국 의회도서관 「Seal of the Realm」 — https://blogs.loc.gov/preservation/2022/06/seal-of-the-realm/ | LoC | 열람 | 대형 국새가 큰 조각 4개 + 잔조각으로 깨짐 — 깨진 모양 참고 |
| 영국 국립문서보관소 handling seals — https://www.nationalarchives.gov.uk/visit/researching-here/handling-documents/handling-seals/ | TNA | 막힘(403) | 검색 요약: 갈라짐 · 벗겨짐 · 변색 · 손실이 흔함 |
| CAMEO(보스턴 미술관) Sealing wax — https://cameo.mfa.org/wiki/Sealing_wax | MFA | 막힘(403) | — |

녹는 온도는 출처끼리 맞지 않아(셸락 ≈ 75°C, 글루건 밀랍 ≈ 70°C는 검색 요약만) 시안에 숫자를 쓰지 않았다.

### 5.2 사진 참고 (URL만, 화면으로 봄)
| URL | 라이선스 | 볼 만한 특징 |
| --- | --- | --- |
| https://commons.wikimedia.org/wiki/File:Sealing_wax_on_letters.jpg | CC BY-SA 3.0 / GFDL (Simon A. Eugster) | 인장 테가 둥글고 두껍게 솟음, 그 바깥은 얇고 불규칙한 물결 + 끌린 꼬리 하나. 하이라이트는 위 왼쪽 테에 가는 선으로만. 오목한 곳은 한 단계 어두운 같은 색. 가운데 평면에 넓은 반사 |
| https://commons.wikimedia.org/wiki/File:Seal_Impression,_Saint_Peter_MET_sf1981-534-10d1.jpg | CC0 (메트로폴리탄 미술관) | 1358년경 검정 밀랍, 광택 거의 없음, 이 빠진 깨진 가장자리 |
| https://commons.wikimedia.org/wiki/Category:Wax_seals | 사진마다 다름(MET CC0 다수) | 분류 |
| https://www.pexels.com/photo/wax-sealed-envelopes-scattered-11385660/ | Pexels 라이선스 | 금 밀랍: 거울이 아니라 새틴 반광, 두꺼운 테, 물결 가장자리 |
| https://unsplash.com/photos/a-wax-stamp-on-a-piece-of-paper-KGDVTn9lYDE | Unsplash 라이선스 | 구리 펄 밀랍, 위에서 오는 부드러운 빛, 대비 낮음 |
| https://www.pexels.com/photo/close-up-photo-of-a-stamp-on-a-paper-5425649/ | Pexels | 은 펄 밀랍(작아서 세부 확인 못 함) |

### 5.3 게임 · 앱 UI
| 사례 | 상태 | 내용 |
| --- | --- | --- |
| Mail Atelier — https://astronautfrogstudios.itch.io/mail-atelier | 열람 | 밀랍 색 고르기 → 녹여 붓기 → 인장 누르기가 조작으로 |
| Framer Bordeaux 템플릿 — https://www.framer.com/marketplace/templates/bordeaux/ | 열람 | 봉인이 깨지면 덮개가 열리고 초대장 |
| Framer Invitation Reveal — https://www.framer.com/marketplace/components/invitation-reveal/ | 열람 | 동작 줄이기면 짧은 페이드로 대체 |
| Framer Wax Seal — https://www.framer.com/marketplace/components/wax-seal/ | 열람(유료, 구현 비공개) | 붓기 → 찍기 → 가장자리가 천천히 가라앉음 3단계 |
| 21st.dev Sealed Popup Letter — https://21st.dev/@kedhareswer/components/sealed-popup-letter.md | 열람(MIT) | 누르면 봉인이 갈라지고 덮개가 들림 |
| Greenvelope — https://card.greenvelope.com/resources/animated-envelope-invitations | 열람 | 봉인 있는 디자인, 움직임 설명 없음 |
| Slowly — https://slowly.app/ | 검색 요약만 | 「seal your letter」 문구뿐 |

Sherlock Holmes · 역전재판 · Golden Idol · Hogwarts Legacy · 원신 · Pentiment에서는 봉인 UI 근거를 **찾지 못했다.**

### 5.4 웹에서 그린 사례 · 기법
| 사례 | 라이선스 | 상태 | 기법 |
| --- | --- | --- | --- |
| leospirit/doudou-wax-seal — https://github.com/leospirit/doudou-wax-seal | 라이선스 파일 없음 → 재사용 안 함 | 열람 | SVG 필터: feTurbulence · feDisplacementMap · feDiffuseLighting · feSpecularLighting. 구조만 참고 |
| colorion Wax-Seal — https://text-effects.colorion.co/effects/wax-seal-text-effect/ | MIT | 열람 | CSS 그라디언트 · 안쪽 그림자(지금 시안과 같은 수준 — 이 방식은 버림) |
| CodeFronts wax seal — https://codefronts.com/snippets/css-badges/wax-seal-authentication/ | MIT | 열람 | 누를 때 0.94 → 1.015 → 1 크기 |
| MDN SVG Filter effects — https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorial/Filter_effects | CC BY-SA | 열람 | SourceAlpha 흐림 → feSpecularLighting → feComposite로 모양 안에 가둠 |
| arla6ka emboss — https://www.ui-skills.com/skills/arla6ka/emboss | 미확인 | 열람 | WebGL 높이맵 → 기울기 → 법선 → 빛 하나 |
| christmas-cards — https://github.com/2407734521m-lgtm/christmas-cards | PolyForm Noncommercial | 열람 | Three.js 봉인 봉투(참고 안 함) |
| CodePen 라이선스 — https://blog.codepen.io/documentation/licensing/ | — | 열람 | 공개 펜은 자동 MIT |

### 5.5 색
- 금 · 파랑 · 검정 밀랍은 1866년 무렵에도 있었다(Wikipedia). 검정 = 애도 편지 관례(https://en.wikipedia.org/wiki/Mourning_stationery, 열람). 1358년 검정 밀랍 실물(MET).
- 남색 · 보라 밀랍의 역사적 용례는 찾지 못했다(현대 제품에는 있을 것으로 짐작).
- → 시안: **먹(검정) 밀랍 + 금 펄**을 첫 안으로, 진홍 밀랍은 팔레트 밖이라 따로 한 안.

### 5.6 그릴 때 넣은 시각 특징 (근거)
1. (사진) 인장 둘레의 둥글고 두꺼운 테, 위 왼쪽 테에만 가는 하이라이트
2. (사진) 테 바깥의 얇은 물결 가장자리 + 끌린 꼬리 하나
3. (사진) 오목한 문양 = 같은 색 한 단계 어둡게, 그림자는 오른쪽 아래
4. (사진) 가운데 평면에 넓고 흐린 반사 하나 — 전체 그라디언트 없음
5. (사진) 금속 · 펄 밀랍은 새틴 반광
6. (사진) 종이 위 그림자는 짧고 진하게
7. (출처) 인장을 5–10초 눌렀다 뗌 → 시안에서는 0.9초 안에 압축
8. (출처) 전통 밀랍은 풀 때 갈라져 조각, 깨진 면은 광택 없음
9. (추측) 녹은 상태는 가장자리가 더 밝고 반투명, 굳으며 불투명
