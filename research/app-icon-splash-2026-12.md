# 앱 아이콘과 스플래시 새 시안 (2026-12-24)

시안 「17 아이콘과 스플래시」의 근거. 시험 방법과 지나간 모양은 [`icon-design-methods.md`](icon-design-methods.md), 스플래시의 앞선 조사는 [`splash-motion.md`](splash-motion.md) · [`splash-motion-graphics.md`](splash-motion-graphics.md). 생각만 가져오고 그림과 코드는 새로 그렸다.

## 아이콘
| 참고안 | 본 것 | 가져온 것 |
| --- | --- | --- |
| [안드로이드 적응형 아이콘](https://developer.android.com/develop/ui/views/launch/icon_design_adaptive) | 108dp 캔버스 · 보이는 자리 72dp · 안전 원 지름 66dp · 단색 층 · 안드로이드 16 QPR 2부터는 단색 층이 없어도 자동으로 물들임 | 그림은 지름 66의 원 안. 단색은 자동에 맡기지 않고 직접 그림 |
| [iA의 아이콘 고치기](https://ia.net/topics/making-icons-fresh) | 글쓰기 앱의 아이콘을 글자의 한 부분으로 줄여 감 | 문장 부호(따옴표 · 낫표 · 괄호)와 글줄을 재료로 씀 |
| [Bear의 아이콘 이야기](https://www.macrumors.com/2017/05/26/bear-note-taking-app-sketching-voiceover-update/) | 한 색 실루엣 하나로 기억됨 | 검은 실루엣만 남겨도 읽히는지 시험 |
| [Gemini 아이콘 손질](https://9to5google.com/2026/05/15/gemini-icon-tweak/) | 여러 색이 번지는 반짝임 | 피할 것으로 봄. 네 색은 한 곳에만 쓰고, 반짝임 모양은 쓰지 않음 |
| 삼성의 새 아이콘: [안드로이드 어소리티](https://www.androidauthority.com/samsung-one-ui-8-5-3d-app-icons-update-3603367) · [샘모바일](https://www.sammobile.com/news/one-ui-8-5-visual-change-app-icon-design/) | 기본 앱에 입체 그림자 | 따르지 않음. 억지 광택 금지 |

정한 것
- 모양은 먹 한 색, 빛은 한 곳. 빛의 네 색은 메인 홈의 일렁임과 같다. 빛을 한 색으로 바꾼 판도 함께 보인다.
- 시험: 안전 원 · 원과 둥근 네모로 자르기 · 검은 실루엣 · 테마 색 넷 · 48 / 32 / 24 / 16 실제 화소 · 흐리게 보기(`gen/ic/sheet.py`).
- 조각 사이의 틈은 5.5 이상(16화소에서 1화소는 4.5). 시험지가 이것도 잰다.
- 닮은 로고가 있어 뺀 것: 괄호 속 불꽃 · 두 말풍선 · 들린 모서리 · 불 켜진 문단(¶). C와 커서를 새로 더했다.
- 그렸다가 버린 것: 커서 촛불(작게 보면 흩어짐) · 두 목소리 · 문틈 · 빛이 고인 종이(문서 앱과 닮음) · 등대(사람과 확성기처럼 보임) · 시옷(사람처럼 보임) · 막(한 색에서 펜촉이나 옷처럼 보임).

## 닮은 로고
주로 Google Play 웹에서 아이콘 그림을 눈으로 보고 견주었다. 상표 판단이 아니며, App Store · 갤럭시 스토어 · 상표 도형 검색은 하지 않았다. 고른 뒤에 따로 확인해야 한다.

| 방향 | 가까운 것 | 헷갈릴 위험 |
| --- | --- | --- |
| 따옴표 불꽃 | [Motivation](https://play.google.com/store/apps/details?id=com.hrd.motivation)(검은 바탕의 흰 겹따옴표) · [카카오스토리](https://play.google.com/store/apps/details?id=com.kakao.story)(보라 따옴표 하나) · [Tinder](https://play.google.com/store/apps/details?id=com.tinder)(불꽃 하나) | 중간 |
| 한 획 | [PyTorch](https://pytorch.org/brand-guidelines/)(선 불꽃과 점) · [Flame Connect](https://play.google.com/store/apps/details?id=com.Dimplex.Fires)(그러데이션 선 불꽃) · [Campfire](https://play.google.com/store/apps/details?id=com.campfiremobile)(소설 쓰기 앱의 불꽃) | 중간 |
| 새벽 | [Firefox](https://play.google.com/store/apps/details?id=org.mozilla.firefox) · [삼성 브라우저](https://play.google.com/store/apps/details?id=com.sec.android.app.sbrowser) | 낮음 |
| 낫표 | [Google 렌즈](https://play.google.com/store/apps/details?id=com.google.ar.lens)(끊어진 틀과 가운데 점) | 중간 |
| C와 커서 | [Essay Writer](https://play.google.com/store/apps/details?id=net.cleanapps.writer)(낱말 끝의 보라 커서) · [iA Writer](https://ia.net/topics/making-icons-fresh)(하늘색 세로 막대) · Clockify(굵은 C와 시곗바늘). 한 색에서 CI · Cl로 읽힐 수 있고, 그 글자쌍의 로고는 그림으로 확인하지 못함 | 낮음 |
| 글줄 세계 | [Descript](https://www.descript.com/)(끊긴 가로줄) · AT&T(줄무늬 공) · Spotify(둥근 줄 셋) | 낮음 |
| 뺀 것: 괄호 속 불꽃 | [freeCodeCamp](https://play.google.com/store/apps/details?id=org.freecodecamp)(괄호 사이의 불꽃, 짜임이 같음) | 높음 |
| 뺀 것: 두 말풍선 | [톡스토리](https://play.google.com/store/apps/details?id=com.hms.talkstory)(어긋난 말풍선 둘, 대화 이야기 앱) | 높음 |
| 뺀 것: 들린 모서리 | [Samsung Notes](https://play.google.com/store/apps/details?id=com.samsung.android.app.notes)(오른쪽 아래가 들린 종이) | 높음 |
| 뺀 것: 불 켜진 문단 | [PilcrowMD](https://play.google.com/store/apps/details?id=com.pilcrowmd)(검은 타일의 그러데이션 ¶) · [JotterPad](https://play.google.com/store/apps/details?id=com.jotterpad.x)(소설 · 대본 앱의 흰 ¶) | 높음 |

## 스플래시
| 참고안 | 본 것 | 가져온 것 |
| --- | --- | --- |
| [안드로이드 스플래시](https://developer.android.com/develop/ui/views/launch/splash-screen) | 움직이는 아이콘은 1초 이하 권장 · 건너뛸 수 있게 · 아이콘 둘레의 크기 규격 · 하단 이미지는 비권장 | 시스템 스플래시는 빈 바탕만, 그림은 앱의 첫 화면이 이어 그림. 길이는 앞서 정한 1–2초 강제 재생을 따르므로 권장과 다름 |
| [머티리얼의 시작 화면](https://m1.material.io/patterns/launch-screens.html) | 첫 화면의 뼈대를 먼저 보이거나, 상표를 잠깐 보임 | 끝 장면이 곧 메인 홈. 아이콘은 이름 옆에 앉고 빛은 바닥에 고임 |
| [iOS의 이어 붙이기](https://dev.to/voinkoder/animated-ios-splash-screens-the-illusion-apple-actually-allows-52ej) | 멈춘 시작 화면 뒤에 앱이 같은 그림으로 이어 그림 | 빈 바탕 → 앱의 첫 장면을 끊김 없이 |
| [UXPin의 정리](https://www.uxpin.com/studio/blog/splash-screen/) | 짧게 · 한 번만 | 반복 없음 |

정한 것
- 창 열림 → 방향마다 다른 그리기(0.6–0.8초) → 아이콘은 이름 옆으로, 빛 한 방울은 바닥으로 → 메인 홈.
- 펼친 화면은 하얀 창이 그대로 줄어들어 본문 종이가 된다.
- 동작 줄이기면 장면 없이 바로 메인 홈.

읽지 못함 · 확인 못 함: [애플의 시작 화면 지침](https://developer.apple.com/design/human-interface-guidelines/launching)(본문을 못 읽음), 「Luminous Design」이라는 말(검색 요약에만 나옴). 실제 기기에서의 끊김은 아직 재지 않았다.
