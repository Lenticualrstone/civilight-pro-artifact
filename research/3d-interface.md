# 3D · 공간형 인터페이스 — 참고안 조사

2026-12-08. 사용자 요청: 「명일방주: 엔드필드의 ESC 탭처럼 입체적이고 여러 각도에서 비출 수 있는 인터페이스」, 「리버스: 1999의 메인 · 이벤트 스토리 화면처럼 3D와 2D를 섞은 것」. 웹만 봤고, 게임 화면을 직접 보거나 실기기에서 시험하지는 않았다. 아직 **조사 단계**이고 범위 · 디자인 결정은 없다.

## 1. 사용자가 든 두 참고안

### 명일방주: 엔드필드 (Hypergryph)
- 공식 인터뷰 · 기술 강연 기사에는 메뉴 UI 이야기가 없다. 공식 발언은 「기존 명일방주 UI를 바탕으로 더 읽기 쉽고 매력 있게」 한 줄(4Gamer 인터뷰 번역). UI 담당자는 미확인.
- 화면 구조는 **팬 재현 프로젝트 두 개의 README**에서만 확인했다(게임 캡처를 프레임 단위로 재서 만들었다고 밝힘, GPL-3.0 · 원본 그림 제외 → **모양 참고만, 코드는 쓰지 않음**).
  - 원근 카메라 하나가 기울어진 평면을 내려다보고, UI 묶음들이 서로 다른 높이에 떠 있다. 다이얼 링은 원기둥처럼 겹쳐 쌓인다.
  - 포인터를 움직이면 카메라가 작은 스프링으로 흔들린다(포크는 휴대폰 동작 센서로도). 포크는 동작 줄이기면 카메라를 고정한다.
  - 열기: 배경이 어두운 월드 화면으로 바뀌고, 원판이 평평하게 커진 뒤 카메라 쪽으로 기울어 선다. 닫기는 거꾸로.
  - 카드마다 뒤판이 있어 각도에 따라 그림자가 달라진다.
- 미확인: 이 「메인 메뉴」가 ESC 메뉴와 같은 화면인지, 실제 렌더링 방식, 기울기 각도.
- 추론: 재현이 CSS `preserve-3d` + 원근 카메라만으로 이 모습을 낸다 → **진짜 3D 엔진 없이 「평면을 기울여 겹치는」 유사 3D로 대부분 된다.**

### 리버스: 1999 (Bluepoch)
- 사용자가 말한 「스토리 화면의 3D + 2D 혼용」은 글로 된 근거를 찾지 못했다(미확인) → **영상으로 직접 확인 필요**.
- 확인한 것: UI 디자이너 포트폴리오(Koi) — 이벤트 진입 화면이 반복 이벤트의 기본 틀, 메인 스토리 장 표지는 영화 포스터처럼(Photoshop). 평론(游戏研究社) — 2D 배경에 빛 효과, 화면을 바꿀 때 층이 나뉘어 보이고 책장 넘기는 소리. 홈 시스템만 3D 모델이라 이질감.
- 「주선 장은 상호작용하는 그림 두루마리, 3D 물체 움직임과 카메라 이동」이라는 평론(知乎)은 검색 요약으로만 봄(본문 403).

## 2. 다른 참고안

| 참고안 | 기법 | 배울 점 |
| --- | --- | --- |
| Dead Space (GDC 2013, Dino Ignacio) | 디제틱 UI — 정보가 세계 안의 물체(슈트에서 투사되는 홀로그램) | 정보가 세계관 속 물체일 때 몰입. 발광 홀로그램 자체는 우리 금지 규칙과 충돌 |
| Persona 5 · Metaphor (Atlus) | 3D가 아니라 양식화된 2D 모션 · 활자, 메뉴마다 형식이 다름 | 이야기와 UI를 묶는 법. 제작 비용이 크고, 감독도 처음엔 읽기 어려웠다고 함 |
| visionOS 공간 설계 (WWDC23 10078) | 크기 · 가림 · 그림자 깊이 단서를 맞춤. 큰 물체가 시야를 채우며 움직이면 자기가 움직인다고 착각(벡션) → 움직이는 것은 작고 멀게, 빠른 회전 피하기, 큰 방향 전환은 짧은 페이드 컷 | 어지럼을 피하는 규칙 |
| iOS 시차 효과 (Apple 지원 문서) | 기울이면 배경 · 아이콘이 살짝 움직임, 동작 줄이기면 꺼지고 전환은 페이드 | 켜 두되 끌 수 있는 기본값 |
| web.dev 「3D 게임 메뉴 컴포넌트」 (Adam Argyle) | CSS 원근 + `preserve-3d` 층, 시차를 `clamp()`로 제한, 동작 줄이기면 시차 없이 약한 3D만, 마크업은 평범한 버튼 목록 | **가장 직접적인 설계 본보기** — 접근성 · 가독성 지키는 법 |

## 3. Android · Compose에서

- **유사 3D 평면**: `graphicsLayer`의 `rotationX` · `rotationY` · `cameraDistance`. 화면 절반이 넘는 면을 돌릴 땐 카메라 거리를 크게(왜곡 · 그리기 오류 방지, 공식 문서). 매 프레임 값은 람다형 `graphicsLayer {}`로(재구성 없이 다시 그리기만). 엔드필드식 모습은 대부분 이것으로 된다(추론).
- **센서 시차**: `TYPE_GAME_ROTATION_VECTOR`(지자기 안 씀), onPause에서 해제.
- **진짜 3D**: Filament(Google, Apache-2.0), SceneView(Apache-2.0, Filament 기반, Compose `SceneView {}`, Composable을 3D 평면에 그리고 터치 전달). SceneView 4.x는 빌드 요구가 높음(compileSdk 37 · AGP 9.4+ · Kotlin 2.3+ · JVM 21).
- AGSL `RuntimeShader`는 API 33+ 표면 효과용, 3D 장면 도구는 아님.
- 미확인: 3D로 돌린 면 위 터치 좌표 정확도, 폴더블 성능, `cameraDistance` 기본값.

## 4. 접근성 · 사용성 위험

- WCAG 2.3.3(AAA): 사용자 동작이 일으키는 움직임은 끌 수 있어야 한다. 시차 스크롤이 어지럼의 대표 예.
- Android 「애니메이션 삭제」: 직접 API 없이 `ANIMATOR_DURATION_SCALE` = 0으로 판단. **센서 · 포인터로 움직이는 기울기는 Compose 애니메이션이 아니라 앱이 직접 꺼야 한다**(추론).
- 기울어진 면의 글자 가독성 · 터치 정확도: 근거 못 찾음(미확인). web.dev는 각도를 제한해 지킨다.

## 5. 「조용한 잉크」와 맞는 것 / 맞지 않는 것 (추론)

맞는 것
- 화면 **전환에만** 짧은 3D(장면 카드를 넘기는 `rotationY` 등).
- 정지 상태에서 문서 · 장을 **책상 위 종이처럼 낮은 각도로 겹쳐** 보여 주는 화면. 읽고 쓰는 편집 화면은 평면.
- 깊이는 **그림자 하나 + 겹침**으로만.
- 동작 줄이기면 평면 + 페이드.

맞지 않는 것
- 홀로그램 발광(Dead Space), 반투명 유리(visionOS), 계속 흔들리는 대기 카메라 · 상시 센서 시차, 화려한 색 덩어리와 메뉴마다 다른 배치(P5). 금지 규칙에 걸리고 글쓰기 집중을 해친다.

## 6. 서재 책상 화면 참고안 (2026-12-08, 사용자가 첫 시험 자리로 고름)

| 참고안 | 무엇 | 우리에게 |
| --- | --- | --- |
| Papers, Please 모바일 이식 (Lucas Pope 개발 기록, 2022) | 책상 위에 서류를 끌어 놓는 게임. 휴대폰으로 옮길 때 **서류가 너무 작고 책상이 붐벼서**, 가독성과 펼쳐 놓을 자리가 근본적으로 부딪친다고 보고 가까이 보기는 넘기기(carousel), 빠른 이동은 꽂이(rack)로 바꿈 | **커버(좁은 화면)에서는 책상을 그대로 줄이지 말 것** — 겹쳐 넘기는 더미로. 넓은 화면에서만 책상 |
| Cultist Simulator (Weather Factory, GDC 2019) | 탁자 위 카드가 게임 전체. 일부러 최소한의 UI, 탁자 자체가 몰입을 만듦. 붐비면 어수선해진다는 평 | 책상 위 물건 수를 적게(프로젝트 몇 개 + 이어 쓰기 하나) |
| Paper by FiftyThree | 일지(journal)를 실시간 3D · 그림자로 그려 열고 닫음(OpenGL ES 2) | 「묶음을 집어 들어 펼침」 전환의 선례 |
| iOS 7 Safari 탭 · Android 5 최근 앱 | 페이지 · 앱을 기울어진 카드 더미(롤로덱스)로, 카드마다 깊이 · 그림자, 넘기며 고름 | 커버 화면의 더미 넘기기 모양 |
| Cover Flow (Apple, 2006~2018) | 표지를 소실점 원근으로 늘어놓고 넘김. 원근을 빼면 효과가 약해진다는 분석. 이후 평면 격자(앨범 벽 · 갤러리)로 대체됨 | 원근은 살리되, **결국 평면 목록이 더 오래 남았다** — 평면 보기를 늘 함께 둔다 |
| Microsoft Courier (2009 콘셉트) | 두 화면 책 모양 기기, 일지 · 색인 카드 넘기기 | 펼침 화면 = 펼친 책상/일지 비유 |

정리(추론): 넓은 화면 = 낮은 각도 책상 위 원고 묶음 몇 개, 좁은 화면 = 기울어진 더미 넘기기, 언제든 평면(위에서 본) 보기로 바꿀 수 있게. 깊이는 그림자 하나 + 겹침, 나뭇결 · 조명 · 반사 같은 질감은 쓰지 않는다.

출처: https://dukope.com/devlogs/papers-please/mobile (개발자 기록) · https://www.gamedeveloper.com/design/why-the-i-cultist-simulator-i-devs-built-their-lovecraftian-game-on-a-house-of-cards (인터뷰) · https://gdcvault.com/play/1026512/-Cultist-Simulator-Designing-an (GDC) · https://en.wikipedia.org/wiki/FiftyThree · https://idsa.org/?p=6386 (디자인상 소개) · https://imore.com/ios-7-preview-safari-amps-search-tabs-sharing-reading-and-more · https://www.droid-life.com/2014/07/01/android-l-features-new-multi-tasking/ · https://en.wikipedia.org/wiki/Cover_Flow · https://learn.microsoft.com/en-us/archive/blogs/deviations/silverlight-and-cover-flow-part-ii · https://en.wikipedia.org/wiki/Microsoft_Courier · https://gizmodo.com/courier-user-interface-in-depth-5380626 — 모두 설명 · 원리만 참고, 그림 · 코드는 가져오지 않음.

## 7. 시제작 (2026-12-08, 9번 보드 `motion/Desk`)

사용자 결정: 카메라 = 흐름 따라 자동, 접힌 화면 = 기울어진 더미 넘기기(iOS 7 Safari 탭 · Android 5 최근 앱 모양), 프로젝트 = 원고 묶음. 펼친 화면은 Papers, Please · Cultist Simulator 쪽 책상(물건 수를 적게), 여는 전환은 Paper by FiftyThree의 「집어 들어 펼침」을 카메라가 내려가는 것으로 바꿈, 평면 보기를 함께 두는 것은 Cover Flow의 교훈. 아직 **시험**이고 범위 결정은 아님.

**결과(사용자 2026-12-08): 「별로」 → 미채택.** 서재는 평면 그대로 두고 보드는 git 기록(커밋 63a734a)에만 남긴다. 3D를 다른 자리에서 다시 시험할지는 정하지 않았다.

## 출처

| 출처 | 발행 | 성격 |
| --- | --- | --- |
| https://github.com/ccdr4gon/endfield_menu | 개인 | 팬 재현 README, GPL-3.0 — 참고만 |
| https://github.com/Fern-labs/Talos_Terminal | 개인 | 팬 재현 포크, GPL-3.0 — 참고만 |
| https://developer.apple.com/news/?id=cpt08xv8 | Apple | 개발사 인터뷰 |
| https://labs.invenglobal.com/articles/24006/the-know-how-behind-arknights-endfield-seamlessly-implementing-fields-and-factories-with-unity | Inven Global | Unite 강연 기사 |
| https://dotgg.gg/arknights-endfield-first-ever-interview/ | dotgg | 인터뷰 번역(2차) |
| https://koikoi.me/REVERSE-1999-UI-design · https://koikoi.me/REVERSE-1999-Main-Story-Cover | Koi | UI 디자이너 포트폴리오 |
| https://finance.sina.cn/tech/2023-04-18/detail-imyqtiwa8961603.d.html | 游戏研究社 / 新浪 | 평론 |
| https://zhuanlan.zhihu.com/p/635581293 | 知乎 | 평론, 본문 미열람 |
| https://gdcvault.com/play/1018819/Crafting-Destruction-The-Evolution-of | GDC Vault | 개발자 강연 |
| https://www.thestar.com.my/tech/tech-news/2024/10/20/exuberant-video-game-menus-designed-with-da-vinci-in-mind | NYT(The Star 전재) | 기사 |
| https://www.gamesradar.com/games/jrpg/persona-director-and-jrpg-veteran-says-the-amazing-menus-in-metaphor-refantazio-were-really-annoying-to-make-just-as-persona-5s-were-impossible-to-read-at-first | GamesRadar | 기사(제목만 확인) |
| https://developer.apple.com/videos/play/wwdc2023/10078 | Apple | 공식 세션 |
| https://support.apple.com/en-us/HT202655 | Apple | 공식 지원 문서 |
| https://web.dev/articles/building/a-3d-game-menu-component | Google web.dev | 공식 튜토리얼(코드 라이선스 미확인) |
| https://developer.android.com/reference/kotlin/androidx/compose/ui/graphics/GraphicsLayerScope | Google | 공식 API 문서 |
| https://developer.android.com/develop/ui/compose/performance/bestpractices | Google | 공식 가이드 |
| https://developer.android.com/develop/sensors-and-location/sensors/sensors_position | Google | 공식 가이드 |
| https://developer.android.com/develop/ui/views/graphics/agsl | Google | 공식 가이드 |
| https://github.com/SceneView/sceneview-android · https://github.com/google/filament | SceneView · Google | 오픈소스, Apache-2.0 |
| https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html | W3C | 표준 해설 |
| https://dev.to/eevajonnapanula/android-animations-and-reduced-motion-2em2 | DEV · 개인 글 | 커뮤니티 블로그 |

게임 화면 캡처 · 그림은 저장소에 넣지 않는다(저작권).
