"""10–11절 — 적용 순서 · 열린 질문 · 출처 · 라이선스. 시안 토큰 파일(tokens.draft.json)도 여기서 쓴다."""
import json
from pathlib import Path
from base import REG, ORDER, KEYS
import motion

HERE = Path(__file__).resolve().parent


def write_tokens():
    data = {
        "id": "silver-palace-draft", "status": "시안 — 확인 대기. 앱 tokens/에 넣지 않음",
        "registers": {rid: {"name": REG[rid]["name"], "light": REG[rid]["light"], "dark": REG[rid]["dark"],
                            **({"ruleExceptionDark": REG[rid]["exc_dark"]} if REG[rid].get("exc_dark") else {})} for rid in ORDER},
        "roles": KEYS,
        "motion": {
            "easing": {"standard": [0.2, 0, 0, 1], "emphasizedDecelerate": [0.05, 0.7, 0.1, 1],
                       "emphasizedAccelerate": [0.3, 0, 0.8, 0.15], "stage(후보)": [0.65, 0, 0.35, 1]},
            "durationsMs": [150, 300, 450, 900],
            "springSettle": "목표 ±0.8% 안 · 속도 < 0.08 (조사 문서의 ±2% 안착 값보다 김)",
            "springs": {n: {"dampingRatio": z, "stiffness": k, "settleMs": motion.SP[n][1]}
                        for _, n, t, z, k, _, _, _ in motion.TOKENS if t == "spring"},
        },
        "fonts": {"display": ["Silvernia Display(시안 전용)", "Song Myung", "Hahmlet", "Noto Serif KR"],
                  "body": ["Pretendard", "Noto Sans KR"], "numeralsLatin": ["EB Garamond"]},
        "ornamentLevels": {"o1": "머리카락 선 · 별 · 꺾쇠", "o2": "괘선 · 메달 · 종이 · 덩굴", "o3": "무대 바탕 · 재질 · 큰 연출"},
    }
    (HERE.parent / "tokens.draft.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


write_tokens()

CSS = ""

SECTIONS = [
    {"id": "apply", "nav": "적용", "html": """<section class="sec" id="apply"><h2><span class="no">10</span>적용 순서 — 확인을 받은 뒤</h2>
<p class="lede">시안 → 컨펌 → 반영. 아래는 확인을 받았을 때의 순서 제안이다. 단계마다 따로 확인받는다.</p>
<table class="t"><tr><th>단계</th><th>무엇</th><th>어디에(앱 모듈 · 데이터)</th><th>되돌리기</th></tr>
<tr><td>1</td><td>제목 글꼴 프리셋(송명 · 함렛 중 고름) + 세리프 숫자</td><td>글꼴 프리셋 데이터 파일 — 재빌드 없음</td><td>프리셋 되돌림</td></tr>
<tr><td>2</td><td>L1–L2 부품: 금 괘선 · 네 갈래 별 · 꺾쇠 · 깎인 알약 · 두 선 토스트</td><td>디자인 시스템 모듈(공용 부품) — 테마 effects · ornament 값</td><td>테마 값</td></tr>
<tr><td>3</td><td>모션 토큰(성격별 스프링) — 기존 길이 사다리 유지</td><td><code>CvMotion</code> 확장</td><td>토큰만 바꿈</td></tr>
<tr><td>4</td><td>화면별 무대 — 노드(숯빛 단서판) · 서재(기억 금고) · 찾기(라일락 선화)</td><td>각 화면 모듈 안, 테마 <code>surfaces.json</code>에 무대 키</td><td>무대 = 「조용한 잉크」로</td></tr>
<tr><td>5</td><td>테마 플러그인 「은빛 궁전」(L3–L4 · 황동 · 동화책 다크)</td><td>테마 플러그인 데이터</td><td>테마 바꾸기</td></tr>
<tr><td>6</td><td>설정 › 화면 효과에 「장식 세기」(조용히 · 기본 · 풍부)</td><td>흐름 변경 — 따로 확인</td><td>—</td></tr></table>
<div class="note">실행 코드를 내려받는 플러그인은 만들지 않는다(Google Play 정책). 무대 · 장식 세기 · 글꼴은 모두 데이터로 표현한다. 앱 아이콘은 기존 방식(미리 빌드).</div>
</section>"""},
    {"id": "open", "nav": "질문", "html": """<section class="sec" id="open"><h2><span class="no">11</span>정해 주실 것 · 출처 · 라이선스</h2>
<h3>정해 주실 것</h3>
<ol class="d" style="margin-left:20px">
<li><b>세기</b> — 기본값을 L1 · L2 중 어디에? L3 · L4는 테마 플러그인으로만 둘지.</li>
<li><b>무대를 화면마다 다르게</b> 할지(노드 = 단서판, 서재 = 금고 …), 앱 전체를 한 무대로 할지.</li>
<li><b>제목 글꼴</b> — 송명 · 함렛 · 본명조 중 무엇을 앱 기본으로. 실버니아는 허락 없이는 앱에 못 넣는다.</li>
<li><b>자막 문법</b> — 원고 대사를 말풍선 대신 「이름 | 역할」 자막으로 바꾸는 시안을 쓸지.</li>
<li><b>규칙 예외</b> — 황동 · 동화책 다크의 넓은 남색, 막이 걷힘(M8), 유리 깨짐(M12), 액체 은 방울(M17) 중 살릴 것.</li>
<li><b>흐름 변경</b> 꼬리표가 붙은 화면 시안 — 하나씩 살릴지 말지. 꼬리표 없이 배치가 바뀐 것도 있다: 단서판 개요 · 분류 페이지(찾기 · +를 아래 쟁반으로), 황동 개요 · Case Overview(이어 쓰기에 장 이름 없음 · 작은 표지), 서재 보관 탭(⋮에 내보내기 · 지우기, + 숨김), 단서판 서재(+ 단추 대신 판 맨 앞 빈 액자), 위키 펼친 화면(패널 뺌), 원고 자막형 지우기 확인(아래 막 + 오른쪽 막대).</li>
<li><b>홈 황동의 진열장 막대</b>는 「독 없음」 규칙과 부딪힌다 — 살리면 규칙을 다시 정해야 한다.</li>
<li><b>장식 세기를 어디에</b> — 테마마다(설정 › 테마) 또는 앱 전체 한 값(설정 › 화면 효과).</li>
<li><b>고른 것 표시</b> — 금 꺾쇠로 하나로 맞출지, 라일락 선화 화면처럼 보라 점을 둘지.</li>
</ol>
<h3>2판에서 새로 정해 주실 것 <small>(2판 기각으로 지난 질문 — 지금 질문은 4판 탭 · 변형 아티팩트 맨 위)</small></h3>
<ul class="d">
<li><b>2판 방향 자체</b> — 「지금 앱 효과가 바닥 + 무대 여섯 층」이 바라던 「더 화려하고 입체적인」 쪽인지. 너무 나갔으면 어느 화면에서 덜어 낼지.</li>
<li><b>빛 하나 규칙의 예외</b> — 홈은 달빛 줄기 + 무대 빛 둘(하나로 합칠지 뺄지), 서재 금고 · 개요 진열장은 위 가운데 빛(그림자가 바로 아래). 이 화면들만 예외로 둘지.</li>
<li><b>다시 꺼낸 것</b> — 홈 「눌러서 액자로 뒤집기」(탐정 시안에서 설정 › 홈 보기로 옮겼던 것), 홈 「밝은 무대」(탐정 9판에서 쓰지 않음). 되살릴지.</li>
<li><b>장 넘기기</b> — 원고 ③의 벨벳 막(이 시안)으로 할지, 지금 앱의 액체 물결 전환으로 할지.</li>
<li><b>밀랍 봉인</b> — 문서 읽기/고치기 자물쇠에 붙인 해석이 맞는지, 기본 색을 지금 앱의 먹 · 금 펄로 둘지 진홍으로 할지.</li>
<li><b>서재 고르기</b> — 표지를 한 번 누르면 바로 열지 않고 「고름 → 열기」 두 단계로(흐름 변경). 열 권이 넘으면 더 먼 깊이로 보낼지, 넘겨 보기를 둘지.</li>
<li><b>섹션 바로 가기</b> — 위키의 칸막이 탭 · 원형 레일 · 옆 탭(흐름 변경)을 둘지.</li>
<li><b>전환 쪽 흐름 변경</b> — 실린더를 끌어 장 고르기, 쪽지를 길게 눌러 사고 공간(탈색) 들어가기. 새 전환 여섯(막이 걷힘 · 기억 금고 · 사고 공간 · 실린더 · 노트 펼치기 · 보관 금빛) 중 앱에 넣을 것.</li>
<li><b>새 문서 「그 밖 ▾」</b> — 지금 시안은 바로 「사건」으로 바뀐다. 사용자 분류 목록 메뉴가 있어야 하는지.</li>
<li><b>무대 장식 그림</b> — 홈 액자 뒷면이 아직 탐정 시안 표지(등대). 은빛 궁전 세계 그림을 따로 그릴지.</li>
<li><b>기기 기울기 시차</b> — 지금 앱처럼 설정에서 켤 때만(늘 켜 둔 센서 시차는 피한다는 앞선 결정). 시안의 포인터 시차는 검토용.</li>
</ul>
<h3>확인하지 못한 것</h3>
<ul class="d"><li>실버 팰리스 한국어판 화면 용어 · 설정 화면 · 지도 · 인벤토리는 직접 보지 못했다(글 자료 · 공략 캡처 설명 기준).</li>
<li>「기억의 궁전」 · LS 스트림(아르젠트 스트랜드?) · LS 생명체(실버릴리아?) 대응은 후보.</li>
<li>폴드8 120Hz에서 장미창 바탕 · 먹 번짐 전환의 실제 프레임 시간은 재지 않았다. 2판의 겹 그림자 · 먼지 · 실시간 3D 여러 대를 한 화면에 둔 비용도 재지 않았다(이 페이지는 보이는 휴대폰만 움직이게 함).</li>
<li>2판의 끌기 · 꾹 누르기는 마우스와 합성 포인터로만 시험했다. 실제 손가락 · 기기 기울기로는 보지 않았다.</li>
<li>실버 팰리스의 깊이 · 빛을 글로 적은 자료는 거의 없다 — 2판 값은 프레임 관찰 + 같은 계열 게임 + 공개 기법에서 정했다(<code>research/sp-depth-material-light.md</code>).</li>
<li>출시판 단서판이 「거의 흑백」(직접 본 영상)인지 「양피지 · 보라 · 도금」(체험 서버 기사)인지 엇갈린다 — 이 시스템은 앞쪽을 따랐다.</li></ul>
<h3>라이선스 · 출처</h3>
<ul class="d"><li>모든 그림은 이 페이지가 SVG · CSS로 새로 그렸다. 게임 이미지 · 로고 · 글꼴 파일은 저장소에 넣지 않았다.</li>
<li>실버니아 제목체 — Silvernia Archive(비공식 팬 사이트). 개인 · 비영리 팬 작품 전용, 재배포 금지. 이 아티팩트에만 별도 파일.</li>
<li>공개 글꼴: EB Garamond · Hahmlet · Song Myung · Noto Sans KR · Noto Serif KR · Gowun Batang(모두 OFL, Google Fonts).</li>
<li>모션 수치 근거: androidx Compose 스프링 상수(Apache-2.0), WCAG 2.3.1. 조사 출처 전체는 <code>research/</code> 각 문서의 출처 표.</li>
<li>《실버 팰리스》와 관련 명칭은 각 권리자의 것이며, 이 문서는 비공식 참고 시안이다.</li></ul>
</section>"""},
]
