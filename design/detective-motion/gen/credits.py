"""출처 · 영감 — 안마다 「영감 · 출처」 한 줄과 페이지 끝 · README · research가 함께 쓰는 표.

번호는 research 문서 번호를 그대로 쓴다(I · E · J · C = research/silver-palace-ui.md, 그 밖 = research/detective-blur-chrome-seal.md 절 번호).
U- 로 시작하는 것은 사용자가 직접 준 자료, T- 는 셰이더 · 그리기 기법, G- 는 장르 관습 · 비교 사례.
"""
import html as _h

EL = "ELEMENTA GAMES (© Elementa)"
SP = "《실버 팰리스》"

# (번호, 작품 · 자료, 회사 · 작성자, URL, 라이선스 · 권리, 어디에 썼나)
SRC = [
    # ── 사용자 제공 ──
    ("U-A", f"{SP} 카운트다운 티저 「단서가 공개되기까지 48:00:00」", EL, "사용자 제공 이미지 A(URL 없음)", "© Elementa · 사용자 제공 참고", "금 액체 리본 · 검은 태양(방사선)"),
    ("U-B", f"{SP} 「동일률 테스트 서버 오픈 안내」", EL, "사용자 제공 이미지 B(URL 없음)", "© Elementa · 사용자 제공 참고", "유리 속 액체(수정 모래시계) · 빛 고리 · 금 먼지 · 매달린 단서"),
    ("U-C", f"{SP} 키 아트 — 남보라 단추 벨벳 소파 · 실에 매달린 단서 쪽지 · 나방", EL, "사용자 제공 이미지 C(URL 없음)", "© Elementa · 사용자 제공 참고", "재질 키트 벨벳 · 나비 날개 · 땋은 실(매단 실), 조합 예 「서고」 「추리 보드」"),
    ("U-D", f"{SP} 소품 설정 — 거울 크롬 팔 · 발광 섬유 · 회중시계 무브먼트", EL, "사용자 제공 이미지 D(URL 없음)", "© Elementa · 사용자 제공 참고", "재질 키트 크롬 + 발광 섬유 · 회중시계 무브먼트(금), 무대의 지시선 주석 배치"),
    ("U-E", f"{SP} 소품 설정 — 녹은 리본 손잡이 · 산화 얼룩 칼날 셋", EL, "사용자 제공 이미지 E(URL 없음)", "© Elementa · 사용자 제공 참고", "재질 키트 녹은 리본 크롬 · 산화 크롬"),
    ("U-F", f"{SP} 소품 설정 — 팔각 총구 렌즈 · 흰 진주 · 대리석 손잡이", EL, "사용자 제공 이미지 F(URL 없음)", "© Elementa · 사용자 제공 참고", "재질 키트 렌즈 유리 · 진주 · 대리석, 조합 예 「확인 창」"),
    ("U-G", f"{SP} 디자인 스케치 시트 — 모눈 · 재질 메모(조개 · 보석 · 에나멜 가죽 · 나비 날개 · 땋은 실)", EL, "사용자 제공 이미지 G(URL 없음)", "© Elementa · 사용자 제공 참고", "재질 키트 스케치 종이 · 에나멜 · 보석 · 조개 진주층 · 나비 날개 · 땋은 실, 조합 예 「스케치 정보 상자」"),
    ("U-L", "붕괴: 스타레일 「광추」 스크린숏 셋 — 투명 판 카드 하나 · 뽑기 결과 화면 · 이벤트 안내 화면", "©HoYoverse(Cognosphere)", "사용자 제공 이미지 L1–L3(URL 없음)", "©HoYoverse · 사용자 제공 참고", "홈 유리 카드 8판 다시: 맑은 아크릴 두 장 · 어긋남 · 두께 · 모서리 빛 · 서리 반사(기법만)"),
    ("U-Y", "Y3K 액체 크롬 스타일 문구", "사용자 제공 스타일 문구(원작자 미상)", "—", "원작자 미상", "액체 은 · 금 · 유리 렌더의 품질 기준"),
    # ── 실버 팰리스 공개 자료 (research/silver-palace-ui.md) ──
    ("I1", f"{SP} 공식 스크린샷 · 키 아트(Epic 스토어)", EL, "https://store.epicgames.com/p/silver-palace-9c18fb?lang=ko", "© Elementa · 이미지는 쓰지 않음", "M1 금 자막 선 · 메달 · 개요 표지 액자"),
    ("I2", f"{SP} 단서판 화면(공식 프리뷰 방송 캡처, ZDNet 기사)", f"{EL} · ZDNet Korea", "https://zdnet.co.kr/view?no=20261205225100", "© Elementa · 이미지는 쓰지 않음", "M2 · M3 · M10 · M11, 추리 보드 가, 분필 칠판(규칙 예외)"),
    ("I3", f"{SP} 사고 공간(같은 기사)", EL, "https://zdnet.co.kr/view?no=20261205225100", "© Elementa", "M5 주시 · 「흑백 + 한 점 강조」 원리"),
    ("I4", f"{SP} 의뢰 분류 화면(같은 기사)", EL, "https://zdnet.co.kr/view?no=20261205225100", "© Elementa", "M9 사건 파일 펼치기"),
    ("I5", f"{SP} 캐릭터 소개 판(4Gamer PR)", EL, "https://www.4gamer.net/games/908/G090896/20260713019/", "© Elementa", "위키 가 · 모서리 금 말림 선"),
    ("I6", f"{SP} 공식 사이트 인트로의 액체 은", EL, "https://silverpalace.elementagames.com/en-us", "© Elementa", "액체 은 모핑 · 액체 은 넓힘 전체"),
    ("E7", f"{SP} 게임스컴 트레일러 — 은 방울이 방에 퍼짐", "RPG Site 기사", "https://www.rpgsite.net/news/21206", "기사", "액체 은 · 삭제(흩어져 증발) · M7 먹 번짐"),
    ("J7", f"{SP} 은 건틀릿이 액체처럼 변형", "4Gamer 기사", "https://www.4gamer.net/games/908/G090896/20260711004/", "기사", "액체 은 모양 모핑"),
    ("E1", f"{SP} Restart Deduction(공식 개발 글 요약)", "Kaiden.gg", "https://www.kaiden.gg/blog/silver-palace-the-science-of-all-things-curious-deductions-edition/", "기사", "M12 되감기"),
    ("J1", f"{SP} 捜査ボード 「조각이 맞물리는」 쾌감", "Game8", "https://game8.jp/articles/569430", "기사", "M2 단서 카드 놓기"),
    ("J3", f"{SP} 플로차트 도표 · 계속 주시하면 정보", "電撃オンライン", "https://dengekionline.com/article/202602/64962", "기사", "M5 주시"),
    ("C1", f"{SP} 「大幕方启」 극장 은유 · 线索板", "机核", "https://www.gcores.com/articles/223185", "기사", "M8 막 오름 · M12"),
    ("C3", f"{SP} 맞는 단서를 넣으면 관련 단서 하이라이트", "腾讯新闻 · 游戏智库", "https://news.qq.com/rain/a/20260723A0B43A00", "기사", "M4 이어진 단서 밝히기 · 추리 보드 나"),
    # ── 장르 관습 · 비교 사례 ──
    ("G1", "역전재판 「이의 있음!」 — 찍히는 말풍선(도장 관습)", "Capcom · 팬 위키", "https://aceattorney.fandom.com/wiki/Objection!", "© Capcom · 관습만", "M6 봉인 · 밀랍 봉인"),
    ("G2", "Shadows of Doubt 코르크보드 + 실", "ColePowered Games 개발 블로그", "https://www.moddb.com/news/shadows-of-doubt-devblog-4-case-folders-cork-boards", "관습만", "코르크 + 붉은 실(규칙 예외)"),
    ("G3", "Return of the Obra Dinn 수첩 빈칸", "Lucas Pope · Game Developer 기사", "https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems", "관습만", "M10 색인 카드 · 조사 수첩"),
    ("G4", "Telegram 「Thanos Snap」 삭제 효과", "Telegram 공식 블로그", "https://telegram.org/blog/calls-and-bots", "관습만", "삭제 — 흩어져 증발"),
    ("G5", "Apple Liquid Glass · GlassEffectContainer", "Apple 문서", "https://developer.apple.com/documentation/swiftui/glasseffectcontainer", "문서", "액체 부품(가까워지면 섞임, 조작하는 동안만 바뀜)"),
    ("G6", "Cuberto liquid-swipe", "Cuberto", "https://github.com/Cuberto/liquid-swipe-android", "MIT", "수은 막 전환(코드 안 옮김)"),
    ("G7", "Material container transform 기본값(500 · 400ms)", "Google · MDC-Android", "https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md", "Apache-2.0", "카드가 녹아 펼쳐짐 길이"),
    ("G8", "FluidBar · GooeyTabbar · D000L/Gooey — 액체 선택 표시", "Kiolk · KittenYang · D000L", "https://github.com/Kiolk/FluidBar", "MIT · MIT · Apache-2.0", "선택 표시 앞 · 뒤 가장자리 타이밍(코드 안 옮김)"),
    ("G9", "Apple HIG Materials · Fluent Acrylic · AOSP 창 블러", "Apple · Microsoft · Google", "https://source.android.com/docs/core/display/window-blurs", "문서", "배경 블러 (가) · 서리유리 (나) 값"),
    ("G10", "Material 3 스크림 토큰(0.32)", "Google · androidx", "https://github.com/androidx/androidx", "Apache-2.0", "블러 위 스크림 먹 32%"),
    ("G11", "Webflow 「Rack focus interaction」", "Webflow University", "https://university.webflow.com/videos/rack-focus-interaction", "글", "초점 이동(rack focus) 데모"),
    ("G12", "밀랍 봉인 제작 · 보존 자료(Artisaire · Letter Seals · Surrey History Centre · 미국 의회도서관)", "업체 · 기관", "https://artisaire.com/pages/making-guide", "글 · 사진은 보기만", "밀랍 붓기 → 찍기 → 굳기 · 갈라짐 순서"),
    ("G13", "Mail Atelier · Framer Wax Seal — 봉인 연출 사례", "Astronaut Frog Studios · Framer", "https://astronautfrogstudios.itch.io/mail-atelier", "관습만", "밀랍 봉인 단계"),
    ("G14", "AIGA Eye on Design · daisyUI trends — 액체 금속 미감", "AIGA · daisyUI", "https://eyeondesign.aiga.org/the-futuristic-gleam-of-liquid-metal-is-everywhere-right-now-heres-why/", "글", "검은 무대 + 거울 금속 + 절제된 HUD 글자"),
    ("G15", "Lightmap · Fstoppers · KeyShot — 크롬 조명", "각 글 작성자", "https://fstoppers.com/education/lighting-chrome-golf-clubs-harder-it-looks-905024", "글", "밝은 종이 위 크롬 환경(흰 벽 + 먹 수평선 띠)"),
    ("G16", "Material 3 길이 · 곡선 토큰(Long 450–600 · ExtraLong 700–1000ms, 강조 감속 · 가속)", "Google · androidx MotionTokens.kt", "https://github.com/androidx/androidx/blob/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/MotionTokens.kt", "Apache-2.0(값만)", "6판 화면 전환 · 순간 효과 길이"),
    ("G17", "Fluent Acrylic 재료 — 흐림 · 명도 보정 · 색 덧칠 · 잡음, 배터리 절약이면 단색", "Microsoft Learn", "https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic", "문서(방식만)", "6판 서리유리 보완 · 블러 옵션의 낮은 성능 대체"),
    ("G18", "DeviceOrientationEvent · requestPermission", "MDN 기여자", "https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent", "CC BY-SA(글)", "6판 모래시계 자이로 기울기(웹 시안)"),
    ("G19", "Android 위치 센서 — 게임 회전 벡터 · remapCoordinateSystem · getOrientation", "Google · Android 개발자 문서", "https://developer.android.com/develop/sensors-and-location/sensors/sensors_position", "문서(방식만)", "6판 자이로 구현 메모"),
    ("G20", "AGSL 쓰기 — RuntimeShader(API 33+) · ShaderBrush · RenderEffect", "Google · Android 개발자 문서", "https://developer.android.com/develop/ui/views/graphics/agsl/using-agsl", "문서(방식만)", "6판 큰 연출 실시간 렌더 포팅 메모"),
    ("G21", "gl-transitions 「Swirl」 — 소용돌이 화면 전환 관습", "gl-transitions 기여자", "https://github.com/gl-transitions/gl-transitions", "MIT · 관습만, 코드 안 옮김", "6판 은빛 액체 소용돌이 전환"),
    ("G22", "iPhone 날씨 — 다른 위치의 날씨 보기(좌우로 쓸기 · 즐겨찾는 위치 목록)", "Apple · iPhone 사용 설명서(iOS 16)", "https://support.apple.com/guide/iphone/check-the-weather-in-other-locations-ipha39110aad/16.0/ios/16.0", "도움말(설명만)", "홈: 넘기기는 홈 · 관리는 서재로 나눔"),
    ("G23", "iOS 16 새 잠금 화면 만들기 — 끝까지 쓸어 「새로 추가」", "MacRumors", "https://www.macrumors.com/how-to/create-a-new-lock-screen-ios/", "기사(설명만)", "홈: 마지막 다음 칸 = 회색 + 칸"),
    ("G24", "YouTube Music — 앨범 그림을 쓸어 곡 바꾸기", "Android Police", "https://www.androidpolice.com/2020/06/24/youtube-music-now-lets-you-swipe-on-album-artwork-to-change-songs/", "기사(설명만)", "홈: 가운데 그림은 두고 그 위를 쓸어 항목만 바꿈"),
    ("G25", "Compose HorizontalPager — 실수 위치(currentPageOffsetFraction) · 점 표시", "Google · Android 개발자 문서", "https://developer.android.com/develop/ui/compose/layouts/pager", "문서 CC BY 4.0 · 코드 Apache-2.0", "홈: 쪽은 밀지 않고 실수 위치로 글자 · 빛 색만 섞음"),
    ("G26", "WCAG 2.2 이해 문서 2.5.1 포인터 제스처 · Compose Semantics(customActions)", "W3C · Google", "https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html", "W3C 문서 라이선스 · 문서 CC BY 4.0", "홈: ‹ › 단추 · TalkBack 동작(다음 · 이전 · 열기)"),
    ("G27", "Material Components Android 「Carousel」 — 꽉 찬 화면(한 장) 배치", "Google · material-components-android", "https://github.com/material-components/material-components-android/blob/master/docs/components/Carousel.md", "Apache-2.0", "홈: 한 번에 한 장 · 옆 장을 보이지 않음"),
    ("G28", "Compose 「Window insets」 — 엣지 투 엣지 · safeDrawing · safeGestures(캐러셀) · safeContent · displayCutout", "Google · Android 개발자 문서", "https://developer.android.com/develop/ui/compose/system/insets", "문서 CC BY 4.0 · 코드 Apache-2.0", "홈 라: 무대만 끝까지 · 글자 · 단추는 safeContent 안 · 넘기기는 safeGestures 안쪽"),
    ("G29", "「Hide system bars for immersive mode」 — WindowInsetsControllerCompat.hide · BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE(가장자리 쓸기로 잠깐 나오고 겹쳐 보였다가 사라짐)", "Google · Android 개발자 문서", "https://developer.android.com/develop/ui/views/layout/immersive", "문서 CC BY 4.0 · 코드 Apache-2.0", "홈 라 (ㄴ) 몰입 모드 — 문서도 「화면을 넓게 쓰는 것 이상의 이득이 있을 때만」이라 해서 추천 안 함"),
    ("G30", "붕괴: 스타레일 「광추」 — 겹친 투명 판 사이의 그림 · 기울이면 층마다 어긋나는 시차 · 앞판 광택(기법만)", "©HoYoverse(Cognosphere) · 게임 위키", "https://honkai-star-rail.fandom.com/wiki/Light_Cone", "게임 저작물 — 그림 · 틀 · 로고는 쓰지 않음", "홈 유리 카드: 겹친 판 · 시차(원본 모습은 U-L로 확인)"),
    ("G31", "pokemon-cards-css — 포인터(기울기) 자리에 따라 움직이는 포일 광택", "simeydotme", "https://github.com/simeydotme/pokemon-cards-css", "GPL-3.0 — 코드 안 씀, 생각만", "앞판 광택 띠 자리 = 기울기 각도(무지개 없음)"),
    ("G32", "tvOS 겹친 이미지 — 층 2–5장 · 층 간격이 깊이", "Apple Human Interface Guidelines · Images", "https://developer.apple.com/design/human-interface-guidelines/images", "문서 인용 · 참고", "앞판 · 그림 · 뒤판을 실제 3D 깊이로"),
    ("G33", "회전 벡터 센서 · AGSL RuntimeShader", "Google · Android 개발자 문서", "https://developer.android.com/develop/sensors-and-location/sensors/sensors_motion", "문서 CC BY 4.0 · 코드 Apache-2.0", "카드 기울기 입력 · 앱 셰이더 경로"),
    ("G34", "Palette — 그림에서 대표색(선명 · 차분 여섯 갈래)", "Google · Android 개발자 문서", "https://developer.android.com/training/material/palette-colors", "문서 CC BY 4.0 · 코드 Apache-2.0", "빛 색 처음 값 = 표지 사진에서 자동"),
    ("G35", "MeshPhysicalMaterial.iridescence — 얇은 막 무지개(보는 각에 따라 색이 도는 광택)", "three.js", "https://threejs.org/docs/#api/en/materials/MeshPhysicalMaterial.iridescence", "MIT — 코드 안 씀, 생각만", "앞판 무지개 띠 — 빛 받는 각에서만 · 얇게 · 옅게"),
    ("G36", "코사인 팔레트 — a + b·cos(2π(c·t + d)) 한 줄로 무지개", "Inigo Quilez · 글 「palettes」", "https://iquilezles.org/articles/palettes/", "글 인용 · 공식 한 줄(MIT 표기 예제)", "무지개 띠 색(irid)"),
    ("G37", "갤럭시 One UI 「색상 팔레트」 — 배경화면 색으로 만든 조합 여럿 + 기본 색, 위에 미리보기", "Samsung 고객지원", "https://www.samsung.com/us/support/answer/ANS10001905/", "문서 인용 · 화면 구성 참고만", "모래시계 색 프리셋 넷 · 원 4분할 견본 · 맨 위 미리보기"),
    ("G38", "동적 색 — 배경화면에서 원천 색 뽑기(getSeedColors) · Material Color Utilities", "Google · AOSP · Material", "https://source.android.com/docs/core/display/dynamic-color", "문서 CC BY 4.0 · 코드 Apache-2.0", "프리셋을 표지 사진 한 장에서 만들기(① 한 빛 = 원천 색 하나 · ② 여러 빛 = 대표색 여럿)"),
    # ── 셰이더 · 그리기 기법 ──
    ("T1", "smooth minimum(2차 다항식 smin)", "Inigo Quilez", "https://iquilezles.org/articles/smin/", "MIT(기술 코드 조각)", "모든 액체 · 방울이 붙고 떨어짐 — 셰이더 주석에 표기"),
    ("T2", "거리 함수 2D · 3D(둥근 상자 · 선분 · 별 · 열린 원환 · 캡슐 · 돌출 · 타원체)", "Inigo Quilez", "https://iquilezles.org/articles/distfunctions2d/", "MIT(기술 코드 조각)", "부품 모양 · 「C」 · 돋보기 — 셰이더 주석에 표기"),
    ("T3", "SDF 사면체 법선", "Inigo Quilez", "https://iquilezles.org/articles/normalsSDF/", "MIT(기술 코드 조각)", "3D 무대 법선"),
    ("T4", "코사인 팔레트 — 박막 무지개 근사", "Inigo Quilez", "https://iquilezles.org/articles/palettes/", "MIT(기술 코드 조각)", "박막 간섭 · 바닥 커스틱 색"),
    ("T5", "박막 간섭 광로차(OPD = 2·d·n·cosθ)", "Alan Zucconi · Belcour & Barla 2017", "https://www.alanzucconi.com/2017/07/25/the-mathematics-of-thin-film-interference/", "수식만(코드 안 옮김)", "박막 두께 · 각도에 따른 색 이동"),
    ("T6", "Schlick 프레넬 근사", "Christophe Schlick(1994)", "https://en.wikipedia.org/wiki/Schlick%27s_approximation", "수식", "금속 · 유리 반사율"),
    ("T7", "ACES 필름 톤 매핑 근사", "Krzysztof Narkowicz", "https://knarkowicz.wordpress.com/2016/01/06/aces-filmic-tone-mapping-curve/", "공개 글의 수식", "모든 WebGL 무대 · 부품의 톤"),
    ("T8", "거리 변환(Distance Transforms of Sampled Functions)", "Felzenszwalb & Huttenlocher", "https://theoryofcomputing.org/articles/v008a019/", "논문(오픈 액세스) · 직접 구현", "모양 · 글자 거리장 아틀라스"),
    ("T9", "TinySDF — 안티앨리어싱 가장자리로 거리 초기값", "Mapbox", "https://github.com/mapbox/tiny-sdf", "BSD-2-Clause · 방식만, 코드 안 옮김", "아틀라스 가장자리"),
    ("T10", "Creative Gooey Effects(흐림 + 알파 대비)", "Lucas Bebber · Codrops", "https://tympanus.net/codrops/2015/03/10/creative-gooey-effects/", "글 · 코드 안 옮김", "구이(gooey) 개념 · 낮은 API 대체"),
    ("T11", "Paper Shaders 「Liquid Metal」", "Paper Design", "https://github.com/paper-design/shaders", "Apache-2.0 · 구조 참고만", "크롬 반사 띠 구성"),
    ("T12", "실시간 커스틱(굴절 빛 면적 변화 = 밝기)", "Evan Wallace", "https://medium.com/@evanwallace/rendering-realtime-caustics-in-webgl-2a99a29a0b2c", "글 · 근사로만", "바닥 커스틱 무늬"),
    ("T13", "MDN WebGL best practices", "MDN 기여자", "https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices", "CC BY-SA(글)", "맥락 하나 공유 · 맥락 손실 처리 · 해상도 배율"),
    ("T14", "MDN SVG Filter effects(밀랍 하이라이트)", "MDN 기여자", "https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorial/Filter_effects", "CC BY-SA(글)", "밀랍 봉인 정지 그림 · 대체"),
    ("T15", "GPU Gems 3 「Volumetric Light Scattering as a Post-Process」(화면 공간 방사 빛줄기)", "Kenny Mitchell · GPU Gems 3(NVIDIA)", "https://developer.nvidia.com/gpugems/gpugems3/part-ii-light-and-shadows/chapter-13-volumetric-light-scattering-post-process", "글 · 원리만(한 패스 해석식으로 직접 씀)", "모래시계 빛줄기"),
    ("T16", "점광 매질 산란의 닫힌 적분(∫ 1/(d²+e²) dt = atan 꼴)", "일반 수식(특정 출처 없음)", "—", "수식", "모래시계 둘레 블룸 · 빛무리"),
    ("T17", "Charlie sheen 분포 — 「Production Friendly Microfacet Sheen BRDF」", "Alejandro Conty Estevez · Christopher Kulla(Sony Pictures Imageworks, 2017)", "https://blog.selfshadow.com/publications/s2017-shading-course/imageworks/s2017_pbs_imageworks_sheen.pdf", "논문(수식만)", "벨벳 가장자리 · 역광 광택"),
    ("T18", "천 가림 항 1/(4(NoL+NoV−NoL·NoV)) — 「Crafting a Next-Gen Material Pipeline for The Order: 1886」", "David Neubelt · Matt Pettineo(Ready at Dawn, 2013)", "https://blog.selfshadow.com/publications/s2013-shading-course/rad/s2013_pbs_rad_notes.pdf", "강연 노트(수식만)", "벨벳"),
    ("T19", "Filament 물리 기반 렌더링 문서 — 천(cloth) · 투명 코팅(clear coat) · 감싼 확산", "Google Filament 팀", "https://google.github.io/filament/Filament.md.html", "Apache-2.0(문서 · 코드) · 설명을 읽고 직접 씀", "벨벳 감싼 확산 · 에나멜 코팅 · 진주 · 대리석"),
    ("T20", "Kajiya–Kay 머리카락 · 섬유 하이라이트 — 「Rendering Fur with Three Dimensional Textures」", "James T. Kajiya · Timothy L. Kay(SIGGRAPH 1989)", "https://doi.org/10.1145/74334.74361", "논문(수식만) · DOI 자동 접속은 403", "발광 섬유 · 땋은 실 줄 하이라이트"),
    ("T21", "영역 비틀기(domain warping) fbm", "Inigo Quilez", "https://iquilezles.org/articles/warp/", "글(기법) · 코드는 직접 씀", "대리석 맥 · 산화 얼룩 · 녹은 리본 결"),
    ("T22", "구조색(Structural coloration) — 모르포 나비 날개", "Wikipedia 기여자", "https://en.wikipedia.org/wiki/Structural_coloration", "CC BY-SA(글) · 설명만", "나비 날개 색 범위(파랑 → 보라)"),
    ("T23", "진주층(Nacre) — 층 간섭 무지개", "Wikipedia 기여자", "https://en.wikipedia.org/wiki/Nacre", "CC BY-SA(글) · 설명만", "진주 · 조개 진주층"),
    ("T24", "분산(Dispersion) — 파장마다 다른 굴절률", "Wikipedia 기여자", "https://en.wikipedia.org/wiki/Dispersion_(optics)", "CC BY-SA(글) · 설명만", "보석 불(굴절률 셋)"),
    ("T25", "Nanum Pen Script 글꼴", "Sandoll · NAVER(Google Fonts 배포)", "https://fonts.google.com/specimen/Nanum+Pen+Script", "SIL Open Font License 1.1", "무대 · 스케치 정보 상자의 손글씨 주석"),
    ("T26", "벨벳(Velvet) — 세운 결(파일) 직물", "Wikipedia 기여자", "https://en.wikipedia.org/wiki/Velvet", "CC BY-SA(글) · 설명만", "벨벳 결 방향 · 눌린 결"),
    ("T27", "라운드 브릴리언트 컷 — 테이블 · 크라운 · 거들 면", "Wikipedia 기여자", "https://en.wikipedia.org/wiki/Brilliant_(diamond_cut)", "CC BY-SA(글) · 설명만", "보석 면 배치(극좌표 16면 근사)"),
    ("T28", "제네바 줄무늬(Côtes de Genève) — 시계 무브먼트 마감", "Wikipedia 기여자", "https://en.wikipedia.org/wiki/C%C3%B4tes_de_Gen%C3%A8ve", "CC BY-SA(글) · 설명만", "회중시계 무브먼트 줄무늬 반사"),
]
SID = {r[0]: r for r in SRC}

# 안마다 영감 · 출처 (Civilight 자체 = 우리 아이디어)
INSP = {
    # 모션 M1–M12 — 모션 시트 카드의 「근거」를 이 줄로 바꾼다
    "m1": "I1 — 실버 팰리스 공식 스크린샷의 자막 틀(꽃 문양 → 제목 → 가는 밑줄 → 원형 메달)",
    "m2": "I2 · J1 — 단서판의 「+」 · 「?」 가설 슬롯, 「조각이 맞물리는」 쾌감",
    "m3": "I2 — 단서판 연결선: 양 끝에 작은 원이 달린 가는 직선",
    "m4": "C3 — 맞는 단서를 넣으면 관련 단서가 하이라이트",
    "m5": "J3 · I3 — 계속 주시하면 드러남, 사고 공간의 탈색 + 한 점 강조",
    "m6": "G1 — 역전재판의 도장 관습(실버 팰리스에서는 확인 못 함)",
    "m7": "Civilight 자체(앱 스플래시 「먹 한 방울」) + E7 — 액체 은 퍼짐을 금속 없이 먹으로",
    "m8": "C1 — 실버 팰리스의 극장 은유(막이 오름)",
    "m9": "I4 + 장르 관습(사건 파일 · 서류철)",
    "m10": "G3 · I2 — Obra Dinn 수첩 · 단서판 종이 메모 카드",
    "m11": "I2 — 종이 메모 카드 모서리의 네 갈래 반짝 별",
    "m12": "E1 · C1 — Restart Deduction(보드를 이전 노드로)",
    # 배치 시안 9화면 — (화면, 안)
    ("library", "가"): "Civilight 자체(시안 11 가) + I1 금 자막 선", ("library", "나"): "장르 관습(사건 파일 서류철) · Civilight 자체", ("library", "다"): "I2 단서판",
    ("overview", "가"): "I1 · I5 — 금 액자 선", ("overview", "나"): "G3 장르 관습(색인 카드)", ("overview", "다"): "Civilight 자체(Material 타일 비교안)",
    ("editor", "가"): "Civilight 자체(지금 원고 블록) + C1 막 오름", ("editor", "나"): "장르 관습(진술 기록부) · Civilight 자체", ("editor", "다"): "장르 관습(탐정 독백체) · Civilight 자체",
    ("wiki", "가"): "I5 · I1 — 모서리 금 말림 선 · 메달", ("wiki", "나"): "장르 관습(사건 파일 탭)", ("wiki", "다"): "I5 — 금 모서리 도판",
    ("board", "가"): "I2 — 흑백 단서판 · 끝 원 선 · 빈 슬롯", ("board", "나"): "C3 — 관련 단서 하이라이트 + 단서고", ("board", "다"): "I2 · E3 — 칠판(chalkboard)",
    ("notes", "가"): "Civilight 자체(지금 수첩) + I2 새 단서 별", ("notes", "나"): "G3 색인 카드", ("notes", "다"): "장르 관습(흩어진 쪽지)",
    ("timeline", "가"): "Civilight 자체(시안 16) + I2 끝 원 선", ("timeline", "나"): "장르 관습(사건 일지)", ("timeline", "다"): "Civilight 자체(사건 › 하위 사건)",
    ("lock", "가"): "G1 도장 관습 · M6", ("lock", "나"): "Civilight 자체(기밀 서고 = 문)", ("lock", "다"): "장르 관습(봉투 · 봉인)",
    ("settings", "가"): "Civilight 자체(지금 설정 + 용어 제안서)", ("settings", "나"): "장르 관습(서류철 칸막이)", ("settings", "다"): "Civilight 자체(테마 미리보기)",
    # 그 밖
    "focus": "G9 · G10 · G11 — Apple Materials · Fluent Acrylic · AOSP 창 블러 · M3 스크림 · rack focus. (나) 서리유리는 G9 Materials 계열. 실버 팰리스에서 블러 근거는 못 찾음(research 1절)",
    "liquid": "I6 · E7 · J7 — 실버 팰리스 공식 사이트 인트로의 액체 은 · 트레일러의 은 방울 / 품질 기준 U-Y / 기법 T1 · T2 · T3 · T4 · T6 · T7 · T12",
    "seal": "G1 · G12 · G13 — 도장 관습 · 밀랍 제작 · 보존 자료 · 봉인 연출 사례 / 기법 T14(정지 그림) · 셰이더 높이장",
    "분필 칠판 단서판": "I2 · E3", "코르크 + 붉은 실": "G2 장르 관습", "돋보기 렌즈 + 굴절": "장르 관습(탐정 = 돋보기) · Civilight 자체",
    "3D 책장 넘김": "장르 관습(책) · C1", "계속 반짝이는 새 단서": "I2 새 단서 별", "깜빡이는 타자기 커서": "G3 장르 관습(타자기)",
    # 액체 은 넓힘(4판) — ITEMS 이름 앞부분
    "모양 모핑": "I6 · J7 · Civilight 자체(「C」 · 펜촉 불꽃 마크 · 탐정 소품은 직접 그림) / 기법 T1 · T2 · T8 · T9",
    "액체 은 버튼": "I6 + G5 / 기법 T1 · T2", "선택 표시": "G8 · G5", "검색 막대": "G5 · Civilight 자체", "토글": "G8(구이 토글) · G5", "진행": "Civilight 자체 · T10",
    "노드 연결선": "I2 끝 원 선 + I6 액체 은", "즐겨찾기 별": "Civilight 자체 · T2(IQ sdStar)",
    "저장": "E7 · Civilight 자체(M7 먹 한 방울)", "사건 해결 · 연결": "I2 · I6", "새 단서 도착": "I2 새 단서 별", "기밀 서고 열기": "Civilight 자체(열쇠 구멍) · G1",
    "삭제": "G4 Telegram · E7", "스플래시": "I6 · Civilight 자체(「C」 · 글자)",
    "수은 막": "G6 Cuberto liquid-swipe", "누른 카드": "G7 container transform", "장 넘기기": "C1 · Civilight 자체",
    "apply6": "G16 · G17 · G18 · G19 · G20 · G21 + 앞 판의 출처 — 설정 하위 화면 틀은 시안 18(용어 · 말투)",
    "서리유리 보완": "G17 Fluent Acrylic · G9 Apple Materials", "블러 옵션": "G9 · G17 · 시안 18 하위 화면 틀",
    "소용돌이": "G21 gl-transitions Swirl(관습) · I6 액체 은 · Civilight 자체", "자이로": "G18 · G19 · U-B 매달린 실",
    "연결 두께": "I2 끝 원 선 · I6",
    "홈": "G22 · G23 · G24 · G25 · G26 · G27 + 6판 모래시계(U-B · G18 · G19) — 조사 research/home-carousel.md",
    "홈 가": "G22 날씨(넘기기 + 목록 단추) · G25 점 표시 · Civilight 자체(이어 쓰기 줄)",
    "홈 나": "G24 앨범 그림 위 쓸기(그림이 주인공 · 이름은 위) · G26 숫자 위치 · Civilight 자체",
    "홈 다": "G27 꽉 찬 화면 한 장 · 넓은 면 먹(시안 10 「나」) · Civilight 자체(막대 표시)",
    "홈 끝": "G23 끝까지 쓸어 새로 추가 · Civilight 자체(빛이 꺼진 모래시계)",
    "홈 펼침": "Android 정규 레이아웃 목록-상세(앞 조사 research/home-screen.md) · 사용자 지시(옆 요약 · 무대가 요약 뒤까지) · Civilight 자체",
    "홈 카드": "U-L · G30 붕괴: 스타레일 「광추」(©HoYoverse, 사용자 제공 스크린숏 3장으로 확인 — 기법만: 맑은 아크릴 두 장 · 어긋남 · 두께 · 모서리 빛 · 서리 반사. 모서리 모양 · 안쪽 테 · 이름판 · 별 · 화면 구성은 안 씀) · G31 포일 카드 기울기 광택(아이디어만, GPL 코드 안 씀) · G35 three.js 얇은 막 무지개 · G36 IQ 코사인 팔레트(앞판의 은은한 무지개 띠 — 우리 것) · G32 Apple 겹친 이미지 시차 · G33 Android 회전 벡터 · AGSL · Civilight 자체",
    "홈 색": "G37 갤럭시 One UI 색상 팔레트(프리셋 견본 · 미리보기) · G38 Android 동적 색 · Material Color Utilities · G34 Android Palette(사진에서 대표색) · 사용자 지시(프리셋 넷 + 칸마다 직접 조정) · Civilight 자체(자유 선택 부품 · 두 방식)",
    "홈 라": "G28 Compose 인셋 · G29 몰입 모드(엣지 투 엣지 · safeDrawing · safeGestures · displayCutout) · 6판 모래시계 · 사용자 요청(전체 화면) · Civilight 자체",
    "kit": "U-C · U-D · U-E · U-F · U-G — 재질 · 광학 · 배치 특징만 / 기법 T17–T28",
    "금 액체 리본": "U-A — 《실버 팰리스》(Elementa) 카운트다운 티저의 금 리본 / 기법 T2 · T3 · T6 · T7", "유리 속 액체": "U-B — 《실버 팰리스》(Elementa) 테스트 서버 안내의 빛이 쏟아지는 수정 모래시계 · 빛 고리 · 금 먼지 · 매달린 실 / 기법 T3 · T6 · T7 · T15 · T16, 굴절 · 분산 · 빛 산란식은 직접 씀",
    "매달린 단서": "U-B — 위에서 실로 매달린 단서 물건", "사건 해결 — 금": "U-B 빛 고리 · 금 먼지 + U-A 금", "검은 태양": "U-A — 티저 오른쪽의 가는 선이 방사하는 검은 태양",
}


def insp(key):
    v = INSP.get(key)
    if v is None and isinstance(key, str):
        v = next((x for k, x in INSP.items() if isinstance(k, str) and key.startswith(k)), None)
    return v or "Civilight 자체"


def line(key, cls="insp"):
    return f'<p class="{cls}"><b>영감 · 출처</b> {_h.escape(insp(key))}</p>'


def table_html():
    rows = "".join(
        f'<tr><td class="n">{i}</td><td><b>{_h.escape(w)}</b></td><td>{_h.escape(a)}</td>'
        f'<td>{("<a href=" + chr(34) + _h.escape(u) + chr(34) + ">" + _h.escape(u) + "</a>") if u.startswith("http") else _h.escape(u)}</td>'
        f'<td>{_h.escape(lc)}</td><td>{_h.escape(use)}</td></tr>' for i, w, a, u, lc, use in SRC)
    return ('<div class="scroll"><table class="mt" style="min-width:1100px"><thead><tr><th>번호</th><th>작품 · 자료</th><th>회사 · 작성자</th><th>URL</th><th>라이선스 · 권리</th><th>어디에 썼나</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def table_md():
    out = ["| 번호 | 작품 · 자료 | 회사 · 작성자 | URL | 라이선스 · 권리 | 어디에 썼나 |", "| --- | --- | --- | --- | --- | --- |"]
    for i, w, a, u, lc, use in SRC:
        out.append(f"| {i} | {w} | {a} | {u} | {lc} | {use} |")
    return "\n".join(out)


HEAD = "이 시안의 모티브는 아래 작품 · 자료에서 왔습니다. 개인 작업용이며 원작의 그림 · 로고 · 글꼴은 쓰지 않았습니다."

CSS = """.insp{font-size:12.5px;color:var(--ink2);margin:6px 0 0;line-height:1.5}.insp b{font-weight:600;color:var(--ink);margin-right:4px}
.refimg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,420px),1fr));gap:16px;margin:12px 0 4px}.refimg figure{margin:0}.refimg img{width:100%;height:auto;border-radius:10px;display:block}
.refimg figcaption{font-size:12.5px;color:var(--ink2);margin-top:6px}"""
