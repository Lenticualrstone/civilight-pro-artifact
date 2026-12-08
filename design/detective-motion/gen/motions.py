"""모션 시트 — 효과마다 무대(같은 DOM)를 「재생」 · 「정지 칸(스토리보드)」 · 「동작 줄이기 대체」로 함께 쓴다.

정지 칸 = 같은 애니메이션을 paused + 음수 지연으로 그 시각에 멈춰 보인 것(CSS 하나로 재생과 칸이 어긋나지 않음).
기본(재생 전) 모습 = 끝 상태.
"""
from base import ic, medal, star4, av

EZ = {"std": "cubic-bezier(.2,0,0,1)", "emd": "cubic-bezier(.05,.7,.1,1)", "ema": "cubic-bezier(.3,0,.8,.15)"}
EZ_NAME = {"std": "표준 (0.2, 0, 0, 1)", "emd": "강조 감속 (0.05, 0.7, 0.1, 1)", "ema": "강조 가속 (0.3, 0, 0.8, 0.15)"}


def card(x, y, t, kind="인물", icon="person", cls="", w=92, extra=""):
    return (f'<div class="nc mini {cls}" style="left:{x}px;top:{y}px;width:{w}px">{extra}<small>{ic(icon, 11)}{kind}</small><b>{t}</b></div>')


# 각 효과: id, 이름, 한 줄, 무대 HTML, 애니메이션 [(선택자, 키프레임, 길이, 곡선, 지연)], 동작 줄이기 대상, 키프레임 CSS, 설명 행, 근거, 태그
FX = []


def fx(**k):
    FX.append(k)


fx(id="m1", name="금 자막 선", when="화면 · 문서를 처음 열 때 한 번",
   stage=('<div class="a m1-t serif" style="left:22px;top:34px;font-size:22px;font-weight:600">유리등 항로</div>'
          '<div class="a m1-l" style="left:22px;top:74px;width:176px;border-top:1px solid var(--markL);transform-origin:left"></div>'
          f'<div class="a m1-m" style="left:193px;top:68.5px">{medal(12)}</div>'
          '<div class="a m1-s" style="left:22px;top:86px;font-size:12px;color:var(--ink2)">안개해 북쪽 항로의 등대선 이야기</div>'),
   anim=[(".m1-t", "fIn", 150, "std", 0), (".m1-l", "m1l", 300, "emd", 60), (".m1-m", "m1m", 150, "std", 300), (".m1-s", "fUp", 200, "std", 200)],
   rm=[".m1-t", ".m1-l", ".m1-m", ".m1-s"],
   kf="@keyframes m1l{from{transform:scaleX(0)}}@keyframes m1m{from{transform:scale(0) rotate(-90deg);opacity:0}}",
   color="금 선 · 금 표식(`markLine`) — 표식 · 장식", compose="Animatable(0f).animateTo(1f, tween(300, easing = CvMotion.EmphasizedDecelerate)) → Modifier.drawWithContent { drawLine(start, start + (end - start) * p) }; 표식은 graphicsLayer { scaleX = s; scaleY = s; rotationZ = -90f * (1 - s) }",
   ref="실버 팰리스 공식 스크린샷의 자막 틀(꽃 문양 → 제목 → 가는 밑줄 → 원형 메달) — research I1", tag="in")

fx(id="m2", name="단서 카드 놓기", when="추리 보드에 카드를 내려놓을 때 · 단서고에서 끌어 올 때",
   stage=('<div class="dots"></div>' + card(18, 52, "무진")
          + '<div class="a m2-s slot" style="left:146px;top:48px;width:96px;height:47px;opacity:0"><span>?</span></div>'
          + card(146, 48, "하늬", cls="a m2-c", w=96)),
   anim=[(".m2-c", "m2c", 240, "std", 0), (".m2-s", "m2s", 240, "std", 0)],
   rm=[".m2-c"],
   kf=("@keyframes m2c{0%{transform:translate(-46px,-30px) rotate(-5deg) scale(1.06);box-shadow:0 10px 18px -6px color-mix(in srgb,var(--shc) 40%,transparent)}"
       "80%{transform:translate(0,1px) scale(.985)}100%{transform:none}}"
       "@keyframes m2s{0%,85%{border-color:var(--acc);background:var(--accC);opacity:1}100%{opacity:0}}"),
   color="끄는 동안 빈 자리 점선 + 옅은 면 = 보라(`accent` · `accentContainer`), 놓은 뒤 카드 = 흑백", compose="Modifier.offset { animatedOffset } + graphicsLayer { rotationZ; scaleX; scaleY; shadowElevation }, 놓는 순간 HapticFeedbackType.Confirm (API 30+, 없으면 LongPress)",
   ref="단서판의 「+」 · 「?」 가설 슬롯, 「조각이 맞물리는」 쾌감(Game8) — research I2 · J1", tag="in")

fx(id="m3", name="선 잇기 (끝 원 선)", when="두 카드를 관계로 이을 때",
   stage=(card(14, 30, "무진") + card(150, 92, "하늬")
          + '<svg class="a-svg" width="260" height="160"><line class="a m3-l" x1="106" y1="52" x2="150" y2="112" pathLength="100"/>'
            '<circle class="a m3-a" cx="106" cy="52" r="2.8"/><circle class="a m3-b" cx="150" cy="112" r="2.8"/></svg>'
          + '<span class="a m3-n elab" style="left:128px;top:82px">스승</span>'),
   anim=[(".m3-l", "m3l", 280, "std", 0), (".m3-a", "pop", 120, "std", 0), (".m3-b", "pop", 120, "std", 260), (".m3-n", "fIn", 150, "std", 300)],
   rm=[".m3-l", ".m3-a", ".m3-b", ".m3-n"],
   kf="@keyframes m3l{0%{stroke-dashoffset:100;stroke:var(--acc)}90%{stroke:var(--acc)}100%{stroke-dashoffset:0}}",
   color="긋는 동안 선 = 보라(나의 동작), 놓은 뒤 먹 회색 선, 관계 이름 = 남보라(`link`)", compose="PathMeasure().apply { setPath(path, false) }.getSegment(0f, length * p, dst) — Canvas에서 drawPath, 끝 원은 drawCircle(radius = 2.8.dp * pop)",
   ref="단서판 연결선: 양 끝에 작은 원이 달린 가는 직선(실 · 핀이 아님) — research I2", tag="in")

fx(id="m4", name="이어진 단서 밝히기", when="추리 보드에서 카드를 고를 때",
   stage=('<svg class="a-svg" width="260" height="160"><line class="a m4-e1 hot" x1="92" y1="34" x2="124" y2="84"/><circle class="a m4-e1" cx="92" cy="34" r="2.6" style="stroke:var(--acc)"/><circle class="a m4-e1" cx="124" cy="84" r="2.6" style="stroke:var(--acc)"/><line class="a m4-e2 hot" x1="92" y1="128" x2="168" y2="107"/><circle class="a m4-e2" cx="92" cy="128" r="2.6" style="stroke:var(--acc)"/><circle class="a m4-e2" cx="168" cy="107" r="2.6" style="stroke:var(--acc)"/><line class="a m4-e3 cold" x1="92" y1="24" x2="170" y2="30"/><circle class="a m4-e3" cx="92" cy="24" r="2.6" style="stroke:var(--g7);opacity:.45"/><circle class="a m4-e3" cx="170" cy="30" r="2.6" style="stroke:var(--g7);opacity:.45"/></svg>'
          + card(124, 60, "하늬", cls="a m4-sel sel", w=88) + card(10, 10, "무진", cls="a m4-hot hotc", w=82)
          + card(10, 104, "여울", cls="a m4-hot2 hotc", w=82) + card(170, 6, "북항", "국가", "flag", cls="a m4-dim dim", w=82)),
   anim=[(".m4-sel", "m4s", 300, "std", 0), (".m4-hot", "m4h", 300, "std", 60), (".m4-hot2", "m4h", 300, "std", 90),
         (".m4-dim", "m4d", 300, "std", 0), (".m4-e1", "m4e", 300, "std", 0), (".m4-e2", "m4e", 300, "std", 30), (".m4-e3", "m4d", 300, "std", 0)],
   rm=[],
   kf=("@keyframes m4s{from{box-shadow:0 0 0 0 var(--acc);background:var(--surf)}}@keyframes m4h{from{border-color:var(--line2)}}"
       "@keyframes m4d{from{opacity:1}}@keyframes m4e{from{stroke:var(--g7)}}"),
   color="고른 카드 = 보라 테 + 옅은 면(고른 것만 면), 이어진 카드 = 보라 테만, 나머지 투명도 0.45. 발광 없음", compose="animateColorAsState(borderColor, tween(300, easing = CvMotion.Standard)) + animateFloatAsState(alpha)",
   ref="2차 테스트 단서판: 맞는 단서를 넣으면 단서고의 관련 단서가 하이라이트(腾讯新闻) — research C3", tag="in")

fx(id="m5", name="주시 — 결과 드러내기", when="검색 · 분류 안 찾기에서 글자를 칠 때",
   stage=(f'<div class="srch mini" style="left:12px;top:10px;width:236px">{ic("search", 14)}<span>등불<i class="caret"></i></span></div>'
          '<div class="a m5-r" style="left:12px;top:50px;width:236px">'
          '<div class="rr"><b><mark>등불</mark>조합</b><small>세력</small></div><div class="rr"><b>하늬</b><small>인물 · 「<mark>등불</mark>조합에 들어갔다」</small></div>'
          '<div class="rr dim"><b>무진</b><small>인물</small></div><div class="rr dim"><b>북항</b><small>국가</small></div></div>'),
   anim=[(".m5-r", "m5r", 300, "emd", 0)],
   rm=[".m5-r"],
   kf="@keyframes m5r{from{clip-path:circle(0 at 26px 0)}to{clip-path:circle(330px at 26px 0)}}",
   color="맞는 글자 = 먹 굵게 + 밑줄(옅은 면 없음), 맞지 않는 행 = 투명도 0.45", compose="Modifier.drawWithContent { clipPath(Path().apply { addOval(Rect(center, r)) }) { this@drawWithContent.drawContent() } }, r = Animatable(0f).animateTo(maxR, tween(300, easing = CvMotion.EmphasizedDecelerate)) — 원은 검색 아이콘에서 퍼지는 보이지 않는 경계(테 · 렌즈 그림 없음)",
   ref="관찰: 대상을 계속 주시하면 정보가 드러남(電撃), 사고 공간의 탈색 + 한 점 강조 — research J3 · I3. 렌즈 · 돋보기 모양은 쓰지 않음", tag="in")

fx(id="m6", name="봉인", when="기밀 서고를 잠글 때 · 기밀 지정을 확인한 뒤",
   stage=('<svg class="a-svg" width="260" height="160"><circle class="a m6-c" cx="130" cy="72" r="46" pathLength="100"/>'
          '<circle class="a m6-i" cx="130" cy="72" r="39"/></svg>'
          f'<span class="a m6-k" style="left:116px;top:58px">{ic("lock", 28, 1.6)}</span>'
          '<span class="a m6-e" style="left:84px;top:26px;width:92px;height:92px"></span>'
          '<span class="a m6-t" style="left:0;right:0;top:130px;text-align:center;font-size:12px;color:var(--ink2)">기밀 서고 · 봉인됨</span>'),
   anim=[(".m6-c", "m6c", 300, "std", 0), (".m6-i", "fIn", 150, "std", 200), (".m6-k", "m6k", 150, "ema", 260), (".m6-e", "m6e", 220, "emd", 400), (".m6-t", "fIn", 150, "std", 420)],
   rm=[".m6-c", ".m6-i", ".m6-k", ".m6-t"],
   kf=("@keyframes m6c{from{stroke-dashoffset:100}}@keyframes m6k{from{transform:translateY(-10px) scale(1.25);opacity:0}}"
       "@keyframes m6e{0%{transform:scale(1);opacity:.7}100%{transform:scale(1.32);opacity:0}}"),
   color="봉인 원 = 금 선(표식), 자물쇠 = 먹, 퍼지는 테 = 먹 머리카락 선 한 번(발광 아님)", compose="Canvas { drawArc(sweepAngle = 360f * p, style = Stroke(1.2.dp)) } → 자물쇠 graphicsLayer → 테 scale · alpha. 끝에서 HapticFeedbackType.Confirm",
   ref="장르 관습: 역전재판식 「찍는」 연출 · 봉인. 실버 팰리스에서는 확인 못 함 — research 5 · 7.2", tag="genre")

fx(id="m7", name="먹 번짐 저장", when="저장 순간 (허용된 순간 효과 둘 가운데 하나)",
   stage=('<div class="mtop"><b>3장 · 첫 번째 등</b><span class="mst"><span class="a m7-ink"></span><span class="sdot"></span>'
          '<span class="a m7-a">저장 중…</span><span class="a m7-b">저장됨</span></span></div>'
          '<div class="mline" style="top:62px;width:200px"></div><div class="mline" style="top:80px;width:170px"></div><div class="mline" style="top:98px;width:186px"></div>'),
   anim=[(".m7-ink", "m7i", 900, "emd", 0), (".m7-a", "m7a", 200, "std", 0), (".m7-b", "fIn", 200, "std", 150)],
   rm=[".m7-a", ".m7-b"],
   kf=("@keyframes m7i{0%{transform:scale(0);opacity:.42}100%{transform:scale(1);opacity:0}}"
       "@keyframes m7a{0%{opacity:1}100%{opacity:0}}"),
   color="발광 보라(`glow`) 옅은 원 한 번 — 「저장」 순간 0.9초(CvMotion.Moment)만. 그 밖의 글자는 은(`meta`)", compose="Animatable 반지름 0→24dp · 알파 0.42→0, tween(900, easing = CvMotion.EmphasizedDecelerate) — 길이는 CvMotion.Moment. 동작 줄이기면 그리지 않음",
   ref="앱 스플래시 「먹 한 방울」(확정)과 같은 줄거리 + 브리프 0절 3(저장 순간 0.9초). 실버 팰리스의 액체 은 퍼짐을 금속 없이 먹으로", tag="in")

fx(id="m8", name="막 오름 — 장 넘기기", when="원고에서 다른 장으로 갈 때",
   stage=('<div class="a m8-o" style="left:18px;top:20px;width:224px"><span class="chn">2장</span><b class="serif" style="font-size:16px">여름별</b>'
          '<div class="mline s" style="width:200px"></div><div class="mline s" style="width:160px"></div></div>'
          '<div style="left:18px;top:20px;width:224px" class="m8-n"><span class="a m8-h chn">3장</span><b class="a m8-h2 serif" style="font-size:16px;display:block">첫 번째 등</b>'
          '<span class="a m8-l" style="display:block;border-top:1px solid var(--markL);width:200px;margin:6px 0 10px;transform-origin:left"></span>'
          '<div class="a m8-b1 mline s" style="width:210px"></div><div class="a m8-b2 mline s" style="width:170px"></div><div class="a m8-b3 mline s" style="width:190px"></div></div>'),
   anim=[(".m8-o", "m8o", 150, "ema", 0), (".m8-h", "fUp", 300, "emd", 150), (".m8-h2", "fUp", 300, "emd", 170), (".m8-l", "m1l", 300, "emd", 220),
         (".m8-b1", "fUp", 300, "emd", 230), (".m8-b2", "fUp", 300, "emd", 270), (".m8-b3", "fUp", 300, "emd", 310)],
   rm=[".m8-h", ".m8-h2", ".m8-l", ".m8-b1", ".m8-b2", ".m8-b3"],
   kf="@keyframes m8o{0%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-16px)}}",
   color="장 번호 = 금 글자(`tertiary`), 자막 선 = 금 선. 내용은 흑백", compose="AnimatedContent(targetState = chapter, transitionSpec = { (slideInVertically { it / 20 } + fadeIn(tween(300, 150, CvMotion.EmphasizedDecelerate))) togetherWith (slideOutVertically { -it / 30 } + fadeOut(tween(150, easing = CvMotion.EmphasizedAccelerate))) })",
   ref="실버 팰리스의 극장 은유(공연 · 개막 · 막이 오름 「大幕方启」) — research E6 · C1. 3D 책장 넘김은 참고안으로만", tag="in")

fx(id="m9", name="사건 파일 펼치기", when="위키 카드 · 조사 수첩 행 → 문서",
   stage=('<div class="flist"><div class="fl"><span class="ftb">인물</span><b>하늬</b></div><div class="fl"><span class="ftb">인물</span><b>무진</b></div></div>'
          '<div class="a m9-sh"><span class="ftb">인물 · 기록 07</span><b class="serif" style="font-size:17px">하늬</b>'
          '<div class="a m9-r1 ir2"><span>나이</span><span>17</span></div><div class="a m9-r2 ir2"><span>배</span><span>「여름별」</span></div>'
          '<div class="a m9-r3 ir2"><span>고향</span><span style="color:var(--link)">북항</span></div></div>'),
   anim=[(".m9-sh", "m9s", 300, "emd", 0), (".m9-r1", "fUp", 200, "std", 180), (".m9-r2", "fUp", 200, "std", 210), (".m9-r3", "fUp", 200, "std", 240)],
   rm=[".m9-sh"],
   kf="@keyframes m9s{from{clip-path:inset(14px 132px 104px 12px round 8px)}to{clip-path:inset(0 0 0 0 round 0)}}",
   color="서류철 탭 = 은 글자(`meta`) + 머리카락 선. 고향 링크 = 남보라", compose="SharedTransitionLayout { AnimatedContent { … Modifier.sharedBounds(rememberSharedContentState(\"doc-$id\"), this, boundsTransform = { _, _ -> tween(300, easing = CvMotion.EmphasizedDecelerate) }) } }, 행은 Modifier.animateEnterExit(fadeIn + slideInVertically)",
   ref="장르 관습: 사건 파일 · 서류철. 실버 팰리스 의뢰 분류 화면의 세로 카드 · 아래 이름 띠 — research I4", tag="genre")

fx(id="m10", name="색인 카드 빈 화면", when="빈 목록을 처음 볼 때 (조사 수첩 · 추리 보드 · 분류)",
   stage=('<div class="icx" style="left:70px;top:22px;transform:rotate(3deg)"></div><div class="icx" style="left:70px;top:22px;transform:rotate(-1.5deg)"></div>'
          f'<div class="a m10-c icx top" style="left:70px;top:22px"><span class="rl"></span><span class="rl"></span><span class="rl"></span>{star4(10)}</div>'
          '<div class="a m10-t" style="left:0;right:0;top:112px;text-align:center;font-size:13px;font-weight:600">아직 모아 둔 단서가 없어요</div>'
          '<div class="a m10-s" style="left:0;right:0;top:132px;text-align:center;font-size:11px;color:var(--ink2)">아래 「단서 적기」를 눌러 보세요</div>'),
   anim=[(".m10-c", "m10c", 240, "std", 0), (".m10-t", "m10t", 600, "steps(13,end)", 160), (".m10-s", "fIn", 200, "std", 780)],
   rm=[".m10-t", ".m10-s"],
   kf="@keyframes m10c{from{transform:none}to{transform:translate(8px,-3px) rotate(-4deg)}}@keyframes m10t{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}",
   color="카드 = 회색 선, 새 단서 별 = 금. 글자 = 먹, 커서 없음(깜빡임 금지)", compose="graphicsLayer { rotationZ = -4f * p; translationX = 8.dp.toPx() * p }, 글자는 LaunchedEffect에서 visibleChars를 24ms마다 늘림(한 번)",
   ref="장르 관습: 색인 카드 · 타자기(Obra Dinn 수첩, 셜록 비망록). 실버 팰리스 단서판의 종이 메모 카드 — research I2 · 5", tag="genre")

fx(id="m11", name="새 단서 표식", when="다른 앱에서 받은 새 메모 · 처음 보는 카드",
   stage=('<div class="nc mini" style="left:70px;top:38px;width:120px;height:70px"><small>메모</small><b>이름을 부르면 대답하면 안 되는 이유</b>'
          f'<span class="a m11-s nstar" style="top:-6px;right:-6px">{star4(14)}</span></div>'),
   anim=[(".m11-s", "m11", 240, "emd", 0)],
   rm=[".m11-s"],
   kf="@keyframes m11{from{transform:scale(0) rotate(45deg);opacity:0}}",
   color="금 네 갈래 별(표식). 열어 보면 사라짐, 반짝이지 않음", compose="graphicsLayer { scaleX = s; scaleY = s; rotationZ = 45f * (1 - s) }, animateFloatAsState(tween(240, easing = CvMotion.EmphasizedDecelerate))",
   ref="단서판 종이 메모 카드 모서리의 네 갈래 반짝 별(새 단서) — research I2", tag="in")

fx(id="m12", name="되감기", when="잇기 · 놓기를 되돌릴 때 (되돌리기 단추 · 스낵바)",
   stage=(card(14, 26, "무진") + card(150, 26, "여울", cls="a m12-c", w=92)
          + '<svg class="a-svg" width="260" height="160"><line class="a m12-l" x1="106" y1="46" x2="150" y2="46" pathLength="100" style="stroke-dashoffset:100"/></svg>'
          + f'<div class="a m12-t toastm">{ic("undo", 13)}선 잇기를 되돌렸어요</div>'),
   anim=[(".m12-l", "m12l", 200, "ema", 0), (".m12-c", "m12c", 240, "std", 120), (".m12-t", "fUp", 200, "std", 200)],
   rm=[".m12-t"],
   kf="@keyframes m12l{from{stroke-dashoffset:0}to{stroke-dashoffset:100}}@keyframes m12c{from{transform:none}to{transform:translate(0,46px) scale(.92);opacity:.5}}",
   color="선 = 먹 → 사라짐. 스낵바 = 앱의 기존 스낵바 그대로, 글자만(새 「다시」 동작은 넣지 않음 — 기능 추가라서)", compose="M3의 getSegment를 1 → 0으로 거꾸로 재생, 카드 animateOffsetAsState. 스낵바는 기존 Snackbar",
   ref="Restart Deduction(보드를 이전 노드로 되감기) — research E1 · C1", tag="in")

# ───────── 규칙을 넘는 참고안 (재생 없음, 정지 그림만) ─────────
REF = [
    ("액체 은 모핑", "공식 사이트 첫 화면: 액체 은 덩어리가 초상으로 맺힘(I6), 트레일러의 은 방울 퍼짐(E7).",
     "금속 광택 · 반사 = 브리프 0절 1 금지. 대신 M7 먹 번짐.",
     '<svg width="200" height="110" viewBox="0 0 200 110"><defs><linearGradient id="rg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--surf)"/><stop offset=".5" stop-color="var(--g9)"/><stop offset="1" stop-color="var(--ink)"/></linearGradient></defs>'
     '<path d="M70 20c30-14 66 4 70 30s-20 50-52 46-50-22-46-44 10-26 28-32z" fill="url(#rg1)"/><circle cx="150" cy="80" r="7" fill="url(#rg1)"/><circle cx="40" cy="86" r="4" fill="url(#rg1)"/></svg>'),
    ("분필 칠판 단서판", "단서판의 어두운 칠판 · 분필 긁힘 바탕(I2).", "질감 면 + 반대 색 띠 셋째 자리 = 0절 4 · 6을 넘음. 배치 시안 「추리 보드 다」.",
     '<svg width="200" height="110" viewBox="0 0 200 110"><rect width="200" height="110" rx="6" fill="var(--inv)"/><path d="M14 30l40-8M30 70l60 10M120 20l50 30M140 90l40-30" stroke="var(--g7)" stroke-width=".6"/>'
     '<rect x="20" y="40" width="54" height="34" fill="var(--surf)" transform="rotate(-3 47 57)"/><rect x="120" y="50" width="54" height="34" fill="var(--surf)" transform="rotate(2 147 67)"/>'
     '<line x1="74" y1="57" x2="120" y2="66" stroke="var(--onInv)"/></svg>'),
    ("코르크 + 붉은 실", "탐정물의 가장 흔한 관습(Shadows of Doubt). 실버 팰리스에서는 확인 안 됨.", "붉은색은 팔레트 밖, 코르크 질감 = 0절 4. 그림도 먹 선으로만 그림(원래는 붉은 실).",
     '<svg width="200" height="110" viewBox="0 0 200 110"><rect width="200" height="110" rx="6" fill="var(--sc)"/><g fill="var(--g7)">' + "".join(f'<circle cx="{(i * 37) % 200}" cy="{(i * 53) % 110}" r="1.2"/>' for i in range(40)) + '</g>'
     '<rect x="20" y="26" width="50" height="36" fill="var(--surf)"/><rect x="126" y="50" width="50" height="36" fill="var(--surf)"/><circle cx="45" cy="28" r="3.4" fill="var(--ink)"/><circle cx="151" cy="52" r="3.4" fill="var(--ink)"/>'
     '<path d="M45 28 Q100 60 151 52" stroke="var(--ink)" stroke-width="1.4" fill="none"/></svg>'),
    ("밀랍 봉인 + 광택", "기밀 서고의 「봉인」을 진짜 밀랍으로.", "밀랍의 붉은색 · 광택 하이라이트 = 0절 1 · 2. M6은 금 선 원으로만.",
     '<svg width="200" height="110" viewBox="0 0 200 110"><defs><radialGradient id="rg2" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="var(--surf)"/><stop offset=".25" stop-color="var(--g7)"/><stop offset="1" stop-color="var(--ink)"/></radialGradient></defs>'
     '<path d="M100 18c14 2 30 6 34 20s8 22-2 34-24 22-40 18-30-10-34-26 2-28 14-38 16-10 28-8z" fill="url(#rg2)"/></svg>'),
    ("돋보기 렌즈 + 굴절", "검색을 돋보기 렌즈가 지나가며 확대.", "유리 · 굴절 = 0절 6(글래스) 금지, 렌즈 테의 발광 = 0절 3. M5는 원형 마스크만.",
     '<svg width="200" height="110" viewBox="0 0 200 110"><rect x="10" y="22" width="180" height="10" rx="3" fill="var(--sc)"/><rect x="10" y="44" width="150" height="10" rx="3" fill="var(--sc)"/><rect x="10" y="66" width="170" height="10" rx="3" fill="var(--sc)"/>'
     '<circle cx="110" cy="52" r="30" fill="var(--surf)" opacity=".6" stroke="var(--g9)" stroke-width="4"/><path d="M132 74l26 26" stroke="var(--g9)" stroke-width="7" stroke-linecap="round"/></svg>'),
    ("3D 책장 넘김", "장을 바꿀 때 종이가 말려 넘어감.", "입체 질감 · 종이 결 = 0절 4 · 9(장난감 같은 표현), 120ms 넘는 큰 움직임. 대신 M8 막 오름.",
     '<svg width="200" height="110" viewBox="0 0 200 110"><rect x="20" y="14" width="80" height="84" fill="var(--surf)" stroke="var(--line2)"/><path d="M100 14 L170 20 Q150 60 176 96 L100 98 Z" fill="var(--sc)" stroke="var(--line2)"/><path d="M100 14v84" stroke="var(--g7)"/></svg>'),
    ("계속 반짝이는 새 단서", "새 단서 별이 계속 반짝이며 눈길을 끎.", "반복 애니메이션 · 상시 글로우 = 0절 3. M11은 한 번 나타나고 그대로.",
     '<svg width="200" height="110" viewBox="0 0 200 110"><rect x="50" y="26" width="100" height="58" rx="6" fill="var(--surf)" stroke="var(--line2)"/><circle cx="148" cy="28" r="16" fill="var(--glow)" opacity=".25"/><circle cx="148" cy="28" r="9" fill="var(--glow)" opacity=".35"/>'
     '<path d="M148 18l2 8 8 2-8 2-2 8-2-8-8-2 8-2z" fill="var(--mark)"/><text x="100" y="104" text-anchor="middle" font-size="10" fill="var(--ink2)">↻ 무한 반복</text></svg>'),
    ("깜빡이는 타자기 커서", "빈 화면 글자를 치는 동안과 그 뒤에도 커서가 깜빡임.", "반복 애니메이션 금지. M10은 커서 없이 한 번.",
     '<svg width="200" height="110" viewBox="0 0 200 110"><text x="30" y="60" font-size="14" fill="var(--ink)">아직 모아 둔 단서가</text><rect x="168" y="47" width="2" height="17" fill="var(--ink)"/><text x="100" y="94" text-anchor="middle" font-size="10" fill="var(--ink2)">↻ 0.5초마다 깜빡임</text></svg>'),
]
