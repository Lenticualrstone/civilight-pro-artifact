# 배경 빛과 구분 (2026-12-24)

사용자 의견: 전반적으로 단순해져서 괜찮지만, 구분이 있어야 할 곳이 너무 이어져 보여 읽기 어렵고 지나치게 밋밋하다. 음성 반응 애니메이션 같은 느낌을 음성 없이 배경 요소로 쓰는 길을 찾는다.

## 참고안

| 자료 | 본 것 | 가져온 것 |
| --- | --- | --- |
| [Libraries.dev Voice](https://libraries.dev/voice) · [저장소](https://github.com/Jakubantalik/Libraries.dev) `packages/voice-glow` (MIT, Copyright (c) 2026 Jakub Antalik. 모델은 따로 LICENSE-MODEL) | 입력란 아래 끝에서 솟는 다섯 색 얼룩, 그 위의 흰 곡선 띠, 처리 중에는 좌우로 쓸고 감. 쉬는 동안 약 5초 주기로 숨 쉬듯 움직임. 밝은 바탕은 채도와 높이를 따로 줌. 동작 줄이기에서 흐름을 끔 | 얼룩 다섯 + 곡선 띠, 아래에서 솟아 가라앉음, 밝게 · 어둡게 색을 따로 둠. 첫 시안은 코드를 옮기지 않고 새로 씀(2026-12-25부터는 짜임과 색값을 옮김, 아래 「이어지는 빛」). 유료(Pro) 모양은 보지도 쓰지도 않음 |
| [Border beam](https://libraries.dev/beam.html) | 카드 · 입력란의 테두리를 도는 무지개 빛 | 웹 연결 중 화면 가장자리 |
| [Distortion waves](https://libraries.dev/waves.html) | 누른 자리에서 다음 화면으로 번지는 색 물결 | 장 이동 |
| [Google Design: Illustrating the Gemini App](https://design.google/library/gemini-ai-visual-design) | 앞은 또렷하고 꼬리는 퍼지는 그러데이션, 원에서 출발, 시작과 끝이 있는 방향, 주의를 중요한 곳으로 이끎 | 빛에는 늘 까닭과 방향이 있음(보냄 · 연결 · 이동) |
| [9to5Google](https://9to5google.com/2026/01/17/gemini-gradient-design/) | 부드러운 그러데이션의 쓰임 | 또렷한 무늬 대신 흐린 얼룩 |
| [Android Authority(유출 기사)](https://www.androidauthority.com/google-gemini-animated-gradient-backgrounds-redesign-3661003/) | 질문을 처리하는 동안 배경에 움직이는 그러데이션 | 진행 중에 쓰는 자리. 유출 정보라 근거로는 약함 |

색값 · 속도 · 가독성 · 성능은 구글 글에 없어 시안의 값은 직접 정하고 쟀다.

## 음성 대신 무엇이 움직이나
보냄(글을 보낸 순간) · 손길과 스크롤(홈) · 진행(웹 연결). 글자를 입력하는 동안에는 쓰지 않는다.

## 다시 그림 (2026-12-24, 사용자 의견)
첫 시안은 빛으로 배경 전체를 채워 시선이 흩어지고 피로했다. 사용자의 뜻은 **흰 바탕은 그대로 두고 화면 아래에서만 일렁이는 포인트**였다. 그래서:
- 홈 · 인물 페이지의 넓은 빛, 화면 테두리의 빛, 화면을 덮는 물결을 모두 뺐다.
- 빛은 한 자리(화면 맨 아래)에만 있고 상태는 넷이다: 잔잔함 · 솟음 · 훑음 · 낮게 머묾. 처리 중에 좌우로 훑는 것은 Voice의 동작에서 얻었다.
- 음성 대신 손길 · 스크롤 · 보내기 · 진행이 높이를 바꾼다. 쓰는 자리는 홈, 보낼 때, 웹 연결 셋뿐이다.
- 글이 놓이는 높이에서는 빛의 짙기에 한도를 둔다. 한도는 모든 글자색이 4.5:1을 지키는 값을 셈해서 정한다(`gen/glow.py`의 `cap`).
- 바탕이 흰색이므로 구분은 1안(선)에 말풍선만 더한 모습으로 그렸다.

## 이어지는 빛 (2026-12-25, 사용자 의견)
의견: 색이 나뉜 선분들이 저마다 산란하는 느낌이고, 준 자료는 그렇지 않다. 봉우리가 움직이거나, 여럿이라도 자연스러운 길을 찾아 달라. 자료를 그대로 가져오는 것도 함께 본다.

토막 나 보인 까닭:
1. 색마다 가로 자리가 따로 있었다.
2. 색마다 제 봉우리가 있어 같은 간격의 여섯 자리에서 저마다 솟았다(30초를 재면 봉우리 2–3개가 고른 격자로 깜빡임).
3. sRGB 투명도로 겹쳐, 맞은편 색이 만나는 사이가 탁해졌다.

자료(`packages/voice-glow`)의 짜임: 넓게 겹친 얼룩 일곱이 언덕 하나 안에서 섞이고, 그 위를 굽은 마루 한 줄이 지난다. 마루는 폭 방향으로 색이 갈린다. 색조는 천천히 돈다. 색이 가로로 얼마나 토막 나는지 재면(1이면 세로 기둥) 앞의 그림 0.99, 자료 0.86–0.90.

한 일:
- 이 짜임과 색값을 화소마다 셈하는 식으로 옮겼다(`gen/lux_field.js`, MIT 저작권 표시를 파일에 남김). 앞서 「코드는 옮기지 않음」이라고 적은 것은 이 파일부터 맞지 않는다.
- **나 · 자료 그대로**: 언덕 하나가 가운데에서 숨 쉰다.
- **가 · 흘러 다니는 봉우리**: 마루의 높이만 바꿨다. 넓이와 빠르기가 다른 봉우리 셋이 옆으로 흐른다(하나는 반대쪽으로). 제곱합의 제곱근으로 합쳐, 만나면 한 봉우리가 되고 멀어지면 갈라진다. 90초를 재면 봉우리 1개 34% · 2개 62% · 3개 3%.
- 얼룩은 빛의 세기(제곱)에서 섞고, 맞은편 색이 겹쳐 잿빛이 되는 자리는 색기를 살린다. 탁한 화소는 밝은 화면 0%, 어두운 화면 2% 안팎.
- 둘레를 탈 때는 화면 좌표를 둘레 좌표로 매끈하게 옮긴다. 모서리는 넷째 제곱의 둥근 네모로 돌아 금이 생기지 않고, 위에서 만나는 두 끝은 값이 같다.
- 네 원리(비단 · 봉우리 · 너울 · 자료)를 따로 그려 견준 뒤, 봉우리의 움직임과 자료의 색을 합쳤다.

색을 잇는 셈의 근거: [Optimizing Oklab gradients](https://aras-p.info/blog/2022/03/11/Optimizing-Oklab-gradients/), [CSS gradients look muddy](https://dev.to/alphashark/css-gradients-why-your-color-transitions-look-muddy-and-how-to-fix-them-2k7j), [Chrome: color spaces](https://developer.chrome.com/docs/css-ui/access-colors-spaces). 낮은 짙기에서 층이 보이지 않게 흩뿌리는 법: [GLSL noise and radial gradient](https://blog.frost.kiwi/GLSL-noise-and-radial-gradient/). 가장자리 빛의 다른 보기: [IntelligenceGlow](https://uithub.com/Livsy90/IntelligenceGlow), [Siri overlay](https://vp0.com/blogs/apple-intelligence-siri-overlay-clone-swiftui)(보기만 함).

## 앱에서 (확인한 것과 못 한 것)
- [RuntimeShader](https://developer.android.com/reference/android/graphics/RuntimeShader)는 API 33부터. 앱의 최소는 29라 29–32는 그러데이션 얼룩으로 대신한다.
- [AGSL 안내](https://developer.android.com/develop/ui/views/graphics/agsl/using-agsl): 시간 값을 셰이더에 넣어 움직인다. 뷰 전체를 RenderEffect로 감싸는 쪽이 직접 그리는 것보다 비싸다 → 배경 층에 직접 그린다.
- 앱에는 이미 `core/effects`에 셰이더 틀이 있다. 재사용 여부는 고른 뒤에 본다.
- 못 한 것: Z 폴드8에서의 끊김 · 배터리. 앞선 조사 [`adaptive-refresh-and-shader-cost.md`](adaptive-refresh-and-shader-cost.md) 참고.

## 구분이 약했던 까닭
선(`line`)이 시안의 표에만 쓰이고 화면에는 없었다. 대사 · 지침 · 장면은 굵기와 회색만 달랐고, 묶음은 빈칸으로만 나뉘었고, 막대와 나란한 두 칸에는 경계가 없었다. 가까운 것끼리 묶이고 테두리 안의 것이 한 무리로 읽힌다는 원리([근접](https://lawsofux.com/law-of-proximity/) · [공통 영역](https://lawsofux.com/law-of-common-region/))에 따라 두 안을 그렸다: 선으로 나누기, 면으로 묶기.
