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

### 물건 모양의 아이콘
「전구, 만년필, 깃펜 등 더 다양하게」라는 요청으로 물건 모양을 더하며, Google Play와 App Store의 미국 · 한국 검색 결과 앞쪽에서 글쓰기 · 메모 · 이야기 앱의 아이콘을 눈으로 보고 견주었다(2026-12-24). 위험은 소재가 겹치는 정도이며 상표 판단이 아니다.

| 방향 | 가까운 것 | 소재가 겹칠 위험 | 벗어난 길 |
| --- | --- | --- | --- |
| 전구 · 글씨 전구 | [Google Keep](https://play.google.com/store/apps/details?id=com.google.android.keep) · [iDeas for Writing](https://apps.apple.com/us/app/ideas-for-writing/id529876147) · [Idea Note](https://play.google.com/store/apps/details?id=com.goyourfly.bigidea) · [Solo Brainstorming](https://play.google.com/store/apps/details?id=com.solobrainstorming) | 높음 | 빛살 · 노란 채움 없음 · 말굽 필라멘트 한 줄만 빛. 글씨 전구는 기운 외곽선 속 글자(iDeas for Writing)와 달리 속이 찬 유리 안의 이어 쓴 ℓ |
| 펜촉 전구 | [Writing Prompts - A community](https://play.google.com/store/apps/details?id=com.bewtechnologies.writingprompts) · [Orange Idea Pen(로고 판매 견본)](https://www.design.com/maker/logo/light-bulb-pen-192533/details) · [Creative Pen Lightbulb(아이콘 판매 견본)](https://getillustrations.com/single-icon/creative-pen-lightbulb-tool-icon) · [Daily Prompt](https://play.google.com/store/apps/details?id=com.dailyprompt.android) | 높음 | 온전한 전구 · 펜촉은 유리 속의 빛으로만 |
| 성냥 | [Matchese](https://apps.apple.com/us/app/matchese-matchstick-puzzle/id6791406570) · [Matchstick: puzzle game](https://apps.apple.com/us/app/matchstick-puzzle-game/id1630149315) · [Matchstick Puzzle: One Move](https://play.google.com/store/apps/details?id=com.manextapps.matchstick) · [Novel Writing: Candlelight](https://apps.apple.com/us/app/novel-writing-candlelight/id6584513293) | 낮음 | 둥근 머리와 기운 대가 또렷한 성냥 · 불은 머리를 감쌈 |
| 만년필 | [Writerly](https://apps.apple.com/us/app/writerly/id1143101981) · [Inkventory](https://play.google.com/store/apps/details?id=com.inkventory.app) · [Calligraphy Master: Cursive](https://apps.apple.com/us/app/calligraphy-master-cursive/id1598691036) · [Daily AI Writer](https://play.google.com/store/apps/details?id=com.daily.aiwriter) | 높음 | 촉까지 모두 먹 · 빛은 몸통 속의 창에만 · 더 곧추선 자세 |
| 펜촉 | [Zhibi: Novel Writing Studio](https://apps.apple.com/us/app/zhibi-novel-writing-studio/id6758240521) · [WonderPen](https://apps.apple.com/us/app/wonderpen/id6476477820) · [Squid](https://play.google.com/store/apps/details?id=com.steadfastinnovation.android.projectpapyrus) · [Scribe](https://play.google.com/store/apps/details?id=com.marsrigisamus.scribe) | 높음 | 틈이 촉을 끝까지 둘로 나눔 · 반쪽만 빛 |
| 연필 (뺌) | [Apple Pages](https://apps.apple.com/kr/app/id361309726) · [블랙노트](https://play.google.com/store/apps/details?id=notepad.note.notas.notes.notizen) · [펜슬팜](https://play.google.com/store/apps/details?id=com.pencil_farm2) · [Notability](https://play.google.com/store/apps/details?id=com.gingerlabs.notability) | 높음 | 작은 크기에서 세 토막으로 보이고, 기울이면 고치기 단추와 같아져 뺌 |
| 깃펜 | [Lite Writer](https://play.google.com/store/apps/details?id=core.writer) · [하루북](https://play.google.com/store/apps/details?id=com.espressobook.doy) · [서사 - 소설 쓰기](https://apps.apple.com/kr/app/id6824164968) · [뮤블](https://play.google.com/store/apps/details?id=com.muvel) | 높음 | 곧게 선 자세 · 먹 반 빛 반 · 파낸 촉이 달린 맨 깃대 |
| 잉크병 | [Plotten: Writing App](https://apps.apple.com/us/app/plotten-writing-app/id1662500043) · [Writer Companion](https://play.google.com/store/apps/details?id=com.pandawaystudios.WritersCompanion) · [Inkwell](https://play.google.com/store/apps/details?id=com.inkwell) · [Penedex](https://apps.apple.com/us/app/penedex/id1535416271) | 중간 | 깃 없이 병 하나 · 넓은 입술과 짧은 목 · 빛은 고인 잉크의 높이로만 |
| 잉크 얼룩 | [Inkpot: Write Your Book](https://apps.apple.com/us/app/inkpot-write-your-book/id6831938413) · [Inkwell: Live Ink Wallpaper](https://play.google.com/store/apps/details?id=com.kodalibhargav.inkwell) · [Inkwell: Private Diary](https://play.google.com/store/apps/details?id=com.thirteen3.inkwell) · [Inkwell: Pen and Ink Collector](https://apps.apple.com/us/app/inkwell-pen-and-ink-collector/id6759237242) | 높음 | 방울이 아니라 떨어진 뒤의 자국 · 길이가 다른 일곱 갈래 |
| 열리는 책 | [Apple Books](https://apps.apple.com/us/app/apple-books/id364709193) · [Moon+ Reader](https://play.google.com/store/apps/details?id=com.flyersoft.moonreader) · [eBoox](https://play.google.com/store/apps/details?id=com.reader.books) · [Tale - AI 소설](https://apps.apple.com/kr/app/id6753922553) | 높음 | 비스듬히 기댄 한 권 · 한쪽만 벌어진 표지 · 빛은 그 틈에만 |
| 등불 | [Lantern VPN](https://play.google.com/store/apps/details?id=org.getlantern.lantern) · [The Lantern Project](https://apps.apple.com/us/app/the-lantern-project/id1598224256) · [Lantern Tales: Bedtime Stories](https://play.google.com/store/apps/details?id=app.lanterntales.lantern_tales) · [Pocket Lantern](https://apps.apple.com/us/app/pocket-lantern/id1510650518) | 중간 | 배부른 유리 · 살 없이 불꽃 하나 · 넓은 처마 |
| 별자리 (뺌) | [MondoWrite: Write a Novel](https://apps.apple.com/us/app/mondowrite-write-a-novel/id6825299934) · [스토리룸](https://apps.apple.com/kr/app/id6784878109) · [Lorebind: Worldbuilding Notes](https://apps.apple.com/us/app/lorebind-worldbuilding-notes/id6781080642) · [Star Walk 2](https://play.google.com/store/apps/details?id=com.vitotechnology.StarWalk2Free) | 높음 | 분자 모형으로도 읽혀 뺌 |
| 달과 글줄 | [Moon-Journal: Moon Phase Diary](https://apps.apple.com/us/app/moon-journal-moon-phase-diary/id6760418658) · [Dream Journal: Dream Diary](https://play.google.com/store/apps/details?id=com.lamprof.dreamai) · [Temenos Dream](https://play.google.com/store/apps/details?id=com.temenosDream.temenosDream) · [NoteMoon](https://play.google.com/store/apps/details?id=com.mhrex.notemoon) | 중간 | 줄은 달의 오목한 품 안에 · 두 줄뿐 · 빛은 아랫줄에만 |
| 촛대 | [Novel Writing: Candlelight](https://apps.apple.com/us/app/novel-writing-candlelight/id6584513293)(검은 원 안, 책 모양 초 위의 불꽃) | 중간 | 손잡이 달린 받침의 옆모습, 초는 먹 |
| 불 켜진 창 | [Lantern Tales](https://play.google.com/store/apps/details?id=app.lanterntales.lantern_tales)(창살 있는 금빛 아치 창). 따로 찾아보지는 않음 | 모름 | 네 칸 가운데 한 칸만 빛 |
| 지구본 | GLOBE Observer(NASA, 남색 바탕의 흰 지구와 돋보기). Google Play에서 「지구본」 · 「desk globe」 · 「worldbuilding」을 찾은 첫 화면만 봄 | 중간 | 지도 없는 빛의 공, 받침과 팔이 있는 책상 위의 물건 |

버린 것: 연필, 별자리, 고리 행성(삼성 인터넷의 고리 하나를 두른 흰 공과 같은 짜임), 글줄 든 잉크 방울(Inkpot과 같은 짜임), 타자기(모자로 읽힘), 촉이 빛나는 만년필(Writerly와 색 짜임까지 같음), 꼭지쇠 자리가 촉인 전구(지도 핀 · 열쇠 구멍으로 읽힘). 새로 바꾼 짜임(말굽 필라멘트, 이어 쓴 ℓ, 유리 속 펜촉, 잉크 창, 반쪽 빛 촉, 얼룩)은 닮은 앱을 다시 찾아보지 않았다. 갤럭시 스토어와 상표도 확인하지 않았다.

생김새에서 배운 것: 깃펜은 깃을 벗겨 낸 깃대로 쓴다([위키](https://en.wikipedia.org/wiki/Quill)) → 맨 깃대를 드러냄. 만년필 잉크병은 두꺼운 유리 속에 작은 우물이 있다([애호가 글](https://pilot-iroshizuku-fountain-pen-ink.pages.dev/)) → 우물에 고인 잉크만 빛. 전구의 필라멘트는 유리 속에 매달린 선([설명](https://antiquelampsupply.com/pages/edison-bulb-anatomy)) → 이어 쓴 글씨 한 획으로. 펜은 세워 그린 뒤 마지막에 기울인다([Bjango](https://bjango.com/articles/speedrunpen/)). 틈이 깃대가 되는 원리는 [Phosphor](https://github.com/phosphor-icons/core)(MIT)의 깃털에서 보았고 그림은 새로 그렸다.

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
