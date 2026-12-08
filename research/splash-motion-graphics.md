# 모션그래픽 시작 장면 — 참고안과 기법

2026-12-08. 사용자 요청: 「조금 더 모션그래픽 영상 답게」, 강제 재생, 1~2초(길어도 5초 안). 예: 「펜이 글씨를 쓰다가 불타오르며 아이콘 형태가 된다」, 「픽사 오프닝처럼」. 이 문서는 [`splash-motion.md`](splash-motion.md)(짧은 안, 0.85초)를 이어 받는다. 웹만 봤고 실기기 시험은 하지 않았다.

## 1. 참고안 (실제 브랜드 · 앱)

| 참고안 | 무엇을 보나 | 우리에게 |
| --- | --- | --- |
| Netflix 시작 장면(2019) | 리본 한 줄이 스스로 그려져 N에 자리 잡고, 카메라가 다가가며 색 띠로 갈라진다. 만든 쪽 설명: 리본이 회사 이야기이자 그 안의 많은 이야기 | **선이 그려져 상징이 된다** = 「펜이 써서 아이콘이 된다」와 같은 줄기. 색 띠 확대 · 빛 줄기는 쓰지 않음(과한 색 · 빛) |
| Disney+ 앱 시작 | 앱을 열 때마다 로고 애니메이션. 이전 판: 워드마크가 먼저 보이고 별이 그 위로 휘어 날아 + 기호가 됨. 이후 판은 빛 · 먼지 효과 | **글자 → 작은 주인공이 날아와 기호가 된다** 구조. 빛 · 먼지 · 팡파르는 쓰지 않음 |
| Pixar 오프닝(Luxo Jr.) | 1986년 단편의 스탠드가 마스코트. 캐릭터가 로고와 노는 장면 | **원리만**: 물건을 캐릭터처럼(예비 동작 · 늘어남/찌그러짐 · 겹친 동작). 스탠드가 글자를 누르는 그 장면 자체는 따라 하지 않는다 |
| DisneyNOW 앱(Lottie 사례) | 움직임이 많은 어린이 앱에서도 "경험을 방해하지 않게" 균형 | 매번 보는 장면이므로 짧고 조용하게 |

로고 · 시작 장면 길이: 업체 블로그들이 대체로 짧게 권한다(소셜 스팅 0.5~1.5초, 웹 1~3초, 2초 아래 권장, 매번 보는 인트로는 길면 느리게 느껴짐). 독립 연구는 아니고 참고만.

## 2. 기법 → 채용

| 기법 | 원리 | 쓰는 안 |
| --- | --- | --- |
| 써 내려가기(write-on) | 펜 끝을 따라 글자가 드러난다(AE에서는 획 경로 + 트랙 매트). 우리는 글자 위 **잘라 드러내기(clip-path inset)** 를 펜 이동과 같은 시간에 | 가 |
| 타들어 가며 바뀜 | 펜대가 아래로 줄어들며(scaleY) 같은 자리에서 불꽃이 자람 — 경로 모양 바꾸기(morph) 대신 크기 드러내기 두 개를 겹쳐 「바뀌는 것처럼」(호환 안 되는 모양 morph는 지저분 → 겹쳐 페이드 · 작은 움직임으로 흉내 내라는 조언을 따름) | 가 |
| 예비 동작 · 늘어남/찌그러짐 · 겹친 동작 · 되튐 | Lasseter(1987) 원칙: 유연한 것은 많이, 단단한 것은 적게 찌그러짐 · 부피 유지, 동작 전 반대로 모으기. UI 해석: 따라오기 = 목표를 조금 지나쳤다 돌아옴, 겹친 동작 = 부분마다 늦게 따라옴 | 나(주인공), 가 · 다(펜 들어 올림 · 방울 착지) |
| 먹 방울 · 번짐 | 떨어질 때 늘어나고 닿으면 납작 → 바탕 원이 퍼짐 | 다 |
| 확대 통과 · 섬광 · 빛 줄기 · 파티클 | Twitter · Netflix 색 띠 · Disney+ 빛 먼지 | **채용 안 함**(「조용한 잉크」 · WCAG 2.3.1) |

구현 쪽 판단(추론): 시안은 CSS 변형 · clip-path만 쓴다. 앱에서는 Compose `Canvas` + `Animatable`이나 Lottie(After Effects 내보내기, trim paths 지원)로 같은 시간표를 옮긴다. 경로 morph는 브라우저 · Android 둘 다에서 모양 구조를 맞춰야 해서 피한다. Lottie 라이선스는 저장소에서 직접 확인 못 함(미확인).

## 3. 제약과 바뀐 결정

- **0프레임**: 별칭은 자기 스플래시 테마를 못 가진다([`app-icon-picker.md`](app-icon-picker.md)). 그래서
  - 「아이콘」 안(나): 시스템 스플래시 = 고른 아이콘 정지 화면 → 앱이 이어받음. 지금 제약 그대로 된다.
  - 「빈 바탕」 안(가 · 다): 시스템 스플래시 아이콘을 **투명**으로 두어 바탕만 보이게 하고, 앱이 빈 화면부터 그린다. 투명 아이콘이 허용 · 표시되는지 공식 문서에서 찾지 못함 → **실기기 확인**. 안 되면 정지 아이콘에서 시작하도록 바꿔야 한다.
- **강제 재생(사용자 결정)**: 누르면 건너뛰기 · 앱이 일찍 준비돼도 끊기 없음. 대가: 콜드 · 웜 스타트마다 1~2초가 더해지고 매번 같은 장면을 본다. 핫 스타트(이미 떠 있는 앱)에는 나오지 않는다.
- **동작 줄이기**는 시스템 설정이라 지킨다: `ANIMATOR_DURATION_SCALE` = 0이면 장면 없이 끝 모습 → 서재.
- **WCAG 2.2.2**: 5초 안에 끝나는 움직임은 멈춤 장치가 필요 없다. 시작 장면은 다른 내용과 함께 보이지 않아 해당이 약하다(추론). 2.3.1(1초 3번 넘는 번쩍임 금지)은 그대로 — 밝기 깜빡임 · 글로우 없이 모양 · 흔들림으로만.
- 시간: 모션 1.35~1.8초 + 퇴장 0.25초 = 1.6~2.1초. 반복 없음.

## 4. 시제작 세 안 (기본 아이콘 「한 색 펜촉 불꽃」)

| 안 | 0프레임 | 줄거리 | 시간 |
| --- | --- | --- | --- |
| 가 · 쓰다가 타오름 | 빈 바탕 | 기울어진 펜이 「Civilight」를 쓰고 → 들어 올림 → 가운데로 날아와 서며 펜대가 타들어 가 불꽃이 됨, 바탕 원이 펴짐, 글자는 가라앉음 | 1.8 + 0.25초 |
| 나 · 펜이 깡충 | 정지 아이콘 | 움츠림 → 뜀(늘어남) → 착지(찌그러짐) → 되튐, 불꽃이 한 박자 늦게 흔들림, 착지 때 바탕 원 한 번 | 1.35 + 0.25초 |
| 다 · 먹 한 방울 | 빈 바탕 | 방울이 떨어져 납작해지며 바탕 원이 번지고, 방울이 불꽃으로 솟고, 펜촉이 받치고 틈이 그어짐 | 1.6 + 0.25초 |

**결정(사용자 2026-12-08): 다 · 먹 한 방울.** 여덟 아이콘 모두 같은 줄거리로 맞췄다 — 바탕이 먹색인 아이콘은 먹 방울이 그대로 바탕 원이 되고, 옅은 바탕 아이콘은 불꽃 색 방울이 불꽃이 된다. 책 아이콘은 책장 두 쪽이 책등에서 펼쳐진 뒤 불꽃이 솟는다.

## 출처

| 출처 | 발행 | 비고 |
| --- | --- | --- |
| https://imaginaryforces.com/project/netflix · https://imaginaryforces.com/post/netflix | Imaginary Forces | 작업 소개, 원리만 |
| https://www.designrush.com/best-designs/logo/netflix-n-logo | DesignRush | 3자 해설 |
| https://about.netflix.com/news/your-new-netflix-ident-animation-cue-netflix-sound | Netflix | 공식 소식 |
| https://www.fastcompany.com/91069815/why-is-the-disney-logo-a-different-color | Fast Company | 3자 기사 |
| https://avid.wiki/Disney%2B | AVID wiki | 팬 위키, 참고만(미확인) |
| https://medium.com/disney-streaming/introducing-our-latest-ux-enhancements-for-disney-f7c93a4e38cb | Disney Streaming | 공식 블로그 |
| https://lottiefiles.com/case-studies/disneynow | LottieFiles | 사례 |
| https://www.Wikipedia.org/wiki/Luxo_Jr | Wikipedia | CC BY-SA, 사실 확인만 |
| https://www.evl.uic.edu/aej/527/papers/lasseter.pdf | J. Lasseter, SIGGRAPH 1987 | 논문, 원리만 |
| https://www.creativebloq.com/web-design/beginners-guide-designing-interface-animations-61617793 · https://dribbble.com/stories/2020/07/27/disney-principles-of-animation-ui-interactions | Creative Bloq · Dribbble | 원리 UI 해석 |
| https://www.adobe.com/learn/after-effects/web/write-on-effect | Adobe | 써 내려가기 기법 |
| https://cursa.app/en/page/shape-animation-techniques-reveals-morphs-and-trim-paths-style-motion | Cursa | 드러내기 · morph 기법 |
| https://autoae.online/blog/logo-sting · https://www.renderforest.com/blog/how-to-animate-your-logo | 업체 블로그 | 길이 참고만 |
| https://developer.android.com/develop/ui/views/launch/splash-screen · https://developer.android.com/reference/kotlin/androidx/core/splashscreen/SplashScreen | Google | 공식 문서 |
| https://github.com/airbnb/lottie-android | Airbnb | 라이선스 미확인 · 파일은 쓰지 않음 |
| https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide · https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html | W3C | W3C 문서 라이선스 |

애니메이션 파일 · 영상 프레임은 가져오지 않았다. 기법 이름과 원리만 참고.
