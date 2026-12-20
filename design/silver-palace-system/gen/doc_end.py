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
<h3>확인하지 못한 것</h3>
<ul class="d"><li>실버 팰리스 한국어판 화면 용어 · 설정 화면 · 지도 · 인벤토리는 직접 보지 못했다(글 자료 · 공략 캡처 설명 기준).</li>
<li>「기억의 궁전」 · LS 스트림(아르젠트 스트랜드?) · LS 생명체(실버릴리아?) 대응은 후보.</li>
<li>폴드8 120Hz에서 장미창 바탕 · 먹 번짐 전환의 실제 프레임 시간은 재지 않았다.</li>
<li>출시판 단서판이 「거의 흑백」(직접 본 영상)인지 「양피지 · 보라 · 도금」(체험 서버 기사)인지 엇갈린다 — 이 시스템은 앞쪽을 따랐다.</li></ul>
<h3>라이선스 · 출처</h3>
<ul class="d"><li>모든 그림은 이 페이지가 SVG · CSS로 새로 그렸다. 게임 이미지 · 로고 · 글꼴 파일은 저장소에 넣지 않았다.</li>
<li>실버니아 제목체 — Silvernia Archive(비공식 팬 사이트). 개인 · 비영리 팬 작품 전용, 재배포 금지. 이 아티팩트에만 별도 파일.</li>
<li>공개 글꼴: EB Garamond · Hahmlet · Song Myung · Noto Sans KR · Noto Serif KR · Gowun Batang(모두 OFL, Google Fonts).</li>
<li>모션 수치 근거: androidx Compose 스프링 상수(Apache-2.0), WCAG 2.3.1. 조사 출처 전체는 <code>research/</code> 각 문서의 출처 표.</li>
<li>《실버 팰리스》와 관련 명칭은 각 권리자의 것이며, 이 문서는 비공식 참고 시안이다.</li></ul>
</section>"""},
]
